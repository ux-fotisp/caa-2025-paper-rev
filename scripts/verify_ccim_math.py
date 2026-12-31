#!/usr/bin/env python3
"""Deterministic mathematical and algorithmic verifier for CCIM (Section 9 & Supplementary S1).

Verifies:
  - Eq. (1): 8-item 5-point ACUX Likert shifted normalization and all-1 uniform 1/8 fallback.
  - Rule 1 / Eq. (2): Pragmatic-cultural separation gate (PQ < 0.0 -> Δw_k^prop = 0) and
    coded micro-diary + optional 20-family GEW signed intensity mapping bounded in [-0.10, +0.10].
  - Rule 2 / Eqs. (3)-(4): Clamping to [0, 1], re-normalization, stability proof (Z >= 0.20 > 0
    for any normalized vector under Δw_k in [-0.10, +0.10]), and manual all-zero 1/8 fallback.
  - Rule 3 / Eq. (5): Tier-0 inviolable / Tier-1 ordered soft-relaxation hard filters, inner-product
    affinity S(j), tie-breaking, and deterministic top-3 diversity floor with ordered fallbacks.
  - Rule 4 / Eqs. (6)-(7): Closed-loop cumulative multi-stop route budget T(R) <= T_max via
    sequential greedy packing over the post-diversity candidate list.
  - Complete non-empirical 6-POI archaeological park worked example (Steps i-vi) and optional
    manuscript text synchronization check (--check-manuscript).
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import math
from pathlib import Path
import sys
from typing import Dict, List, Optional, Sequence, Tuple

PERSONAS: Tuple[str, ...] = ("TR", "AR", "AS", "NA", "RS", "GO", "VS", "LS")
EPS: float = 1e-6


@dataclass(frozen=True)
class POI:
    poi_id: str
    name: str
    tags: Dict[str, float]
    dominant_tag: str
    duration_min: int
    step_free: bool
    offline_ready: bool
    crowd_level: str  # "Low", "Moderate", "High"
    sheltered: bool
    max_leg_min: int
    serendipitous: bool = False


def init_weights_eq1(ratings: Dict[str, int]) -> Dict[str, float]:
    """Eq. (1): w_k^(0) = (r_k - 1) / sum_{m=1}^8 (r_m - 1), defaulting to 1/8 if all r_m = 1."""
    assert set(ratings.keys()) == set(PERSONAS), f"Missing personas in {ratings}"
    for k, r in ratings.items():
        assert r in {1, 2, 3, 4, 5}, f"Invalid Likert rating for {k}: {r}"
    shifted = {k: ratings[k] - 1 for k in PERSONAS}
    denom = sum(shifted.values())
    if denom == 0:
        return {k: 1.0 / len(PERSONAS) for k in PERSONAS}
    return {k: shifted[k] / denom for k in PERSONAS}


def gew_signed_intensity(selections: Sequence[Tuple[int, int]]) -> Optional[float]:
    """Compute g_k = (1/|M_k|) * sum_{m in M_k} v_m * (I_m / 5) in [-1, +1].

    Each entry is (valence_sign v_m in {-1, 0, +1}, radial_ring I_m in {1..5}).
    Returns None if GEW was omitted for persona k; returns 0.0 if 'None'/unmapped 'Other' (v_m=0).
    """
    if not selections:
        return None
    for v_m, i_m in selections:
        assert v_m in {-1, 0, 1}, f"Invalid valence sign: {v_m}"
        assert 0 <= i_m <= 5, f"Invalid GEW ring intensity: {i_m}"
    val = sum(v_m * (i_m / 5.0) for v_m, i_m in selections) / len(selections)
    assert -1.0 - 1e-12 <= val <= 1.0 + 1e-12
    return val


def propose_weight_updates_rule1(
    pq_mean: float,
    diary_polarity: Dict[str, int],
    gew_by_persona: Optional[Dict[str, Optional[float]]] = None,
    alpha: float = 0.10,
) -> Tuple[bool, Dict[str, float]]:
    """Rule 1 / Eq. (2): Pragmatic-cultural separation gate and bounded Δw_k^prop in [-0.10, +0.10]."""
    assert -3.0 <= pq_mean <= 3.0, f"UEQ-S PQ out of [-3, +3]: {pq_mean}"
    if pq_mean < 0.0:
        # Gate triggered: simplify interface/routing only; zero automatic persona shift
        return True, {k: 0.0 for k in PERSONAS}

    proposals: Dict[str, float] = {}
    for k in PERSONAS:
        d_k = diary_polarity.get(k, 0)
        assert d_k in {-1, 0, 1}, f"Invalid diary polarity for {k}: {d_k}"
        g_k = gew_by_persona.get(k) if gew_by_persona else None
        if g_k is not None:
            assert -1.0 - 1e-12 <= g_k <= 1.0 + 1e-12
            u_k = 0.5 * (d_k + g_k)
        else:
            u_k = float(d_k)
        delta = max(-0.10, min(0.10, alpha * u_k))
        proposals[k] = delta
    return False, proposals


def clamp_and_renormalize_rule2(
    weights: Dict[str, float],
    deltas: Dict[str, float],
) -> Tuple[Dict[str, float], float, Dict[str, float]]:
    """Rule 2 / Eqs. (3)-(4): Clamp to [0, 1], compute Z, and re-normalize (with 1/8 fallback if Z <= 1e-6)."""
    w_tilde = {k: min(1.0, max(0.0, weights[k] + deltas.get(k, 0.0))) for k in PERSONAS}
    z_sum = sum(w_tilde.values())
    if z_sum > EPS:
        w_next = {k: w_tilde[k] / z_sum for k in PERSONAS}
    else:
        w_next = {k: 1.0 / len(PERSONAS) for k in PERSONAS}
    return w_tilde, z_sum, w_next


def score_poi_eq5(weights: Dict[str, float], poi: POI) -> float:
    """Eq. (5): S(j) = sum_{k=1}^8 w_k * c_{jk}."""
    return sum(weights[k] * poi.tags.get(k, 0.0) for k in PERSONAS)


def filter_and_rank_rule3(
    pois: Sequence[POI],
    weights: Dict[str, float],
    t_max: int,
    walk_from_entrance: Dict[str, int],
    walk_to_entrance: Dict[str, int],
    require_step_free: bool = True,
    require_offline: bool = True,
    max_crowding: str = "Moderate",
    require_shelter: bool = True,
    max_leg_limit: int = 15,
) -> Tuple[List[POI], Dict[str, object]]:
    """Rule 3 / Eq. (5): Tier-0 inviolable filters, Tier-1 ordered relaxation, S(j) ranking, and top-3 diversity floor."""
    crowd_rank = {"Low": 0, "Moderate": 1, "High": 2}

    # Tier-0 inviolable check (accessibility, single-stop T_max feasibility, offline readiness)
    f0: List[POI] = []
    for p in pois:
        if require_step_free and not p.step_free:
            continue
        if require_offline and not p.offline_ready:
            continue
        min_loop = walk_from_entrance[p.poi_id] + p.duration_min + walk_to_entrance[p.poi_id]
        if min_loop > t_max:
            continue
        f0.append(p)

    meta: Dict[str, object] = {
        "f0_ids": [p.poi_id for p in f0],
        "halted_tier0": False,
        "relaxation_level": 0,
        "diversity_promoted": None,
        "diversity_slot_unfilled": False,
    }
    if not f0:
        meta["halted_tier0"] = True
        return [], meta

    # Tier-1 relaxation levels:
    # 0 = all Tier-1 active; 1 = relax crowding; 2 = relax crowding + shelter; 3 = relax crowding + shelter + leg distance
    feasible: List[POI] = []
    for level in (0, 1, 2, 3):
        cand: List[POI] = []
        for p in f0:
            if level < 1 and crowd_rank[p.crowd_level] > crowd_rank[max_crowding]:
                continue
            if level < 2 and require_shelter and not p.sheltered:
                continue
            if level < 3 and p.max_leg_min > max_leg_limit:
                continue
            cand.append(p)
        if cand:
            feasible = cand
            meta["relaxation_level"] = level
            break

    # If 1 <= |F0| < 3 and even full relaxation gave <3, return all feasible sorted without padding
    ranked = sorted(
        feasible,
        key=lambda p: (-round(score_poi_eq5(weights, p), 12), walk_from_entrance[p.poi_id], p.poi_id),
    )

    if len(ranked) >= 3:
        top3 = ranked[:3]
        p_star = top3[0].dominant_tag
        all_same_dom = all(p.dominant_tag == p_star for p in top3)
        none_serendipitous = all(not p.serendipitous for p in top3)
        if all_same_dom and none_serendipitous:
            replacement_idx = next(
                (
                    idx
                    for idx in range(3, len(ranked))
                    if ranked[idx].dominant_tag != p_star or ranked[idx].serendipitous
                ),
                None,
            )
            if replacement_idx is not None:
                promoted = ranked.pop(replacement_idx)
                ranked.insert(2, promoted)  # Slot 3 (0-indexed pos 2); former rank-3 shifts to Slot 4
                meta["diversity_promoted"] = promoted.poi_id
            else:
                meta["diversity_slot_unfilled"] = True

    return ranked, meta


def greedy_pack_route_rule4(
    candidates: Sequence[POI],
    t_max: int,
    tau: Dict[Tuple[str, str], int],
    entrance: str = "E",
) -> Tuple[List[POI], int, List[Tuple[str, int, bool, int]]]:
    """Rule 4 / Eqs. (6)-(7): Sequential greedy route packing ensuring closed-loop T(R) <= T_max."""
    route: List[POI] = []
    t_used = 0
    curr = entrance
    trace_log: List[Tuple[str, int, bool, int]] = []

    for c in candidates:
        leg_to_c = tau[(curr, c.poi_id)]
        return_to_e = tau[(c.poi_id, entrance)]
        projected_closed_loop = t_used + leg_to_c + c.duration_min + return_to_e
        if projected_closed_loop <= t_max:
            route.append(c)
            t_used += leg_to_c + c.duration_min
            curr = c.poi_id
            trace_log.append((c.poi_id, projected_closed_loop, True, t_used))
        else:
            trace_log.append((c.poi_id, projected_closed_loop, False, t_used))

    total_route_time = (t_used + tau[(curr, entrance)]) if route else 0
    # Verify Eq. (6) explicitly by summing legs + durations + final return leg
    if route:
        eq6_sum = 0
        prev = entrance
        for stop in route:
            eq6_sum += tau[(prev, stop.poi_id)] + stop.duration_min
            prev = stop.poi_id
        eq6_sum += tau[(prev, entrance)]
        assert eq6_sum == total_route_time <= t_max, f"Eq. (6) mismatch: {eq6_sum} vs {total_route_time}"

    return route, total_route_time, trace_log


def verify_all_rules_and_worked_example() -> None:
    print("=== CCIM DETERMINISTIC RULES & 6-POI WORKED EXAMPLE VERIFICATION ===")

    # 1. Edge-case check on Eq. (1): all r_m = 1 -> uniform 1/8 = 0.125
    w_fallback = init_weights_eq1({k: 1 for k in PERSONAS})
    assert all(math.isclose(v, 0.125, abs_tol=1e-12) for v in w_fallback.values())
    assert math.isclose(sum(w_fallback.values()), 1.0, abs_tol=1e-12)
    print("[PASS] Eq. (1) cold-start all-1 fallback -> uniform 1/8 = 0.125 (sum = 1.0000)")

    # 2. Worked Example Step (i): Likert ratings -> w^(0)
    ratings = {"TR": 5, "AR": 4, "AS": 3, "NA": 2, "RS": 1, "GO": 1, "VS": 1, "LS": 1}
    w0 = init_weights_eq1(ratings)
    expected_w0 = {"TR": 0.40, "AR": 0.30, "AS": 0.20, "NA": 0.10, "RS": 0.0, "GO": 0.0, "VS": 0.0, "LS": 0.0}
    for k in PERSONAS:
        assert math.isclose(w0[k], expected_w0[k], abs_tol=1e-12), f"w0[{k}] = {w0[k]} != {expected_w0[k]}"
    assert math.isclose(sum(w0.values()), 1.0, abs_tol=1e-12)
    print(f"[PASS] Step (i) Eq. (1) w^(0): TR={w0['TR']:.2f}, AR={w0['AR']:.2f}, AS={w0['AS']:.2f}, NA={w0['NA']:.2f} (sum = {sum(w0.values()):.2f})")

    # 3. Stability Proof & Edge-Case Checks for Rule 2 (Eqs. 3-4)
    # Worst-case Z across uniform vector (all 8 weights >= 0.10, i.e., 1/8 = 0.125) under Δw_k = -0.10
    uniform_w = {k: 0.125 for k in PERSONAS}
    worst_deltas = {k: -0.10 for k in PERSONAS}
    _, z_worst_uniform, w_after_worst = clamp_and_renormalize_rule2(uniform_w, worst_deltas)
    assert math.isclose(z_worst_uniform, 0.20, abs_tol=1e-12), f"Expected Z=0.20, got {z_worst_uniform}"
    assert z_worst_uniform >= 0.20 - 1e-12 and math.isclose(sum(w_after_worst.values()), 1.0, abs_tol=1e-12)

    # Worst-case Z on 1-hot simplex vertex [1, 0, ..., 0] under Δw_k = -0.10 -> Z = 0.90 >= 0.20
    one_hot = {k: (1.0 if k == "TR" else 0.0) for k in PERSONAS}
    _, z_vertex, _ = clamp_and_renormalize_rule2(one_hot, worst_deltas)
    assert math.isclose(z_vertex, 0.90, abs_tol=1e-12) and z_vertex >= 0.20

    # Manual all-zero slider override protection -> Z = 0 <= 1e-6 -> 1/8 = 0.125 fallback
    zero_sliders = {k: 0.0 for k in PERSONAS}
    _, z_zero, w_zero_fallback = clamp_and_renormalize_rule2(zero_sliders, {k: 0.0 for k in PERSONAS})
    assert z_zero == 0.0
    assert all(math.isclose(v, 0.125, abs_tol=1e-12) for v in w_zero_fallback.values())
    print(f"[PASS] Rule 2 Eqs. (3)-(4) stability bound Z_min = {z_worst_uniform:.2f} >= 0.20 > 0 and manual all-zero 1/8 fallback")

    # 4. Pragmatic-cultural separation gate test (PQ < 0.0)
    gated, zero_props = propose_weight_updates_rule1(
        pq_mean=-0.50,
        diary_polarity={"AR": 1, "TR": 1},
        gew_by_persona={"AR": 1.0, "TR": 0.8},
    )
    assert gated is True and all(v == 0.0 for v in zero_props.values())
    print("[PASS] Rule 1 Eq. (2) pragmatic-cultural separation gate (PQ < 0.0 -> all Δw_k^prop = 0.0)")

    # 5. Worked Example Steps (ii)-(iv): 6-POI candidate pool, filtering, S(j), and diversity floor
    pois = [
        POI("P1", "Shaded Artisan Workshop", {"TR": 0.90, "AR": 0.70, "AS": 0.30, "NA": 0.10}, "TR", 25, True, True, "Low", True, 7),
        POI("P2", "Conservation & Masonry Terrace", {"TR": 0.85, "AR": 0.75, "AS": 0.25, "NA": 0.20}, "TR", 20, True, True, "Moderate", True, 8),
        POI("P3", "Site Museum Introduction", {"TR": 0.80, "AR": 0.45, "AS": 0.50, "NA": 0.10}, "TR", 25, True, True, "Moderate", True, 4),
        POI("P4", "Epigraphic Gallery", {"TR": 0.50, "AR": 0.90, "AS": 0.40, "NA": 0.00}, "AR", 20, True, True, "Low", True, 6),
        POI("P5", "Monumental Agora", {"TR": 0.30, "AR": 0.60, "AS": 0.80, "NA": 0.10, "VS": 0.90}, "VS", 20, True, True, "High", False, 6),
        POI("P6", "Panoramic Acropolis Path", {"TR": 0.20, "AR": 0.40, "AS": 0.30, "NA": 0.90}, "NA", 30, False, True, "High", False, 12),
    ]
    poi_by_id = {p.poi_id: p for p in pois}

    expected_scores = {"P1": 0.640, "P2": 0.635, "P3": 0.565, "P4": 0.550, "P5": 0.470, "P6": 0.350}
    for p in pois:
        s_val = score_poi_eq5(w0, p)
        assert math.isclose(s_val, expected_scores[p.poi_id], abs_tol=1e-12), (
            f"Score mismatch for {p.poi_id}: got {s_val:.6f}, expected {expected_scores[p.poi_id]:.6f}"
        )
    print(
        "[PASS] Steps (ii)-(iii) Eq. (5) 6-POI scores: "
        + ", ".join(f"{pid}={expected_scores[pid]:.3f}" for pid in ("P1", "P2", "P3", "P4", "P5", "P6"))
    )

    walk_from_e = {"P1": 6, "P2": 8, "P3": 4, "P4": 5, "P5": 6, "P6": 10}
    walk_to_e = {"P1": 6, "P2": 8, "P3": 4, "P4": 5, "P5": 6, "P6": 10}
    post_div, meta = filter_and_rank_rule3(
        pois=pois,
        weights=w0,
        t_max=90,
        walk_from_entrance=walk_from_e,
        walk_to_entrance=walk_to_e,
        require_step_free=True,
        require_offline=True,
        max_crowding="Moderate",
        require_shelter=True,
    )
    assert meta["f0_ids"] == ["P1", "P2", "P3", "P4", "P5"], f"Unexpected Tier-0 survivors: {meta['f0_ids']}"
    assert meta["relaxation_level"] == 0
    assert meta["diversity_promoted"] == "P4"
    assert [p.poi_id for p in post_div] == ["P1", "P2", "P4", "P3"], f"Unexpected post-diversity order: {[p.poi_id for p in post_div]}"
    print("[PASS] Step (iv) Rule 3 filtering & diversity floor: F={P1,P2,P3,P4} -> post-diversity order [P1, P2, P4, P3]")

    # Verify Rule 3 edge cases: Tier-0 empty halt, homogeneous diversity_slot_unfilled, Tier-1 relaxation
    halted_list, halted_meta = filter_and_rank_rule3(
        pois=[pois[5]],  # P6 only (step_free=False)
        weights=w0,
        t_max=90,
        walk_from_entrance=walk_from_e,
        walk_to_entrance=walk_to_e,
        require_step_free=True,
    )
    assert halted_list == [] and halted_meta["halted_tier0"] is True

    homog_list, homog_meta = filter_and_rank_rule3(
        pois=pois[:3],  # P1, P2, P3 all dom=TR
        weights=w0,
        t_max=90,
        walk_from_entrance=walk_from_e,
        walk_to_entrance=walk_to_e,
    )
    assert [p.poi_id for p in homog_list] == ["P1", "P2", "P3"] and homog_meta["diversity_slot_unfilled"] is True

    relaxed_list, relaxed_meta = filter_and_rank_rule3(
        pois=[pois[4]],  # P5 only (High crowd & unsheltered -> needs relaxation level 2)
        weights=w0,
        t_max=90,
        walk_from_entrance=walk_from_e,
        walk_to_entrance=walk_to_e,
    )
    assert [p.poi_id for p in relaxed_list] == ["P5"] and relaxed_meta["relaxation_level"] == 2
    print("[PASS] Rule 3 edge cases (Tier-0 empty halt, homogeneous diversity_slot_unfilled=True, Tier-1 ordered relaxation)")

    # 6. Worked Example Step (v): Sequential greedy cumulative multi-stop route packing (Rule 4 / Eqs. 6-7)
    tau: Dict[Tuple[str, str], int] = {
        ("E", "P1"): 6,
        ("P1", "E"): 6,
        ("P1", "P2"): 7,
        ("P2", "E"): 8,
        ("P2", "P4"): 6,
        ("P4", "E"): 5,
        ("P4", "P3"): 3,
        ("P3", "E"): 4,
    }
    route, total_min, pack_trace = greedy_pack_route_rule4(post_div, t_max=90, tau=tau, entrance="E")
    assert [p.poi_id for p in route] == ["P1", "P2", "P4"], f"Unexpected route: {[p.poi_id for p in route]}"
    assert pack_trace == [
        ("P1", 37, True, 31),
        ("P2", 66, True, 58),
        ("P4", 89, True, 84),
        ("P3", 116, False, 84),
    ], f"Unexpected greedy trace: {pack_trace}"
    assert total_min == 89 <= 90
    print(f"[PASS] Step (v) Rule 4 Eqs. (6)-(7) greedy route: E -> P1 -> P2 -> P4 -> E, T(R) = {total_min} min <= 90 min")

    # 7. Worked Example Step (vi): Post-visit cycle feedback -> clamped -> re-normalized w^(1) -> next-cycle scores
    g_ar = gew_signed_intensity([(+1, 5)])  # Interest 5/5 -> +1.00
    g_tr = gew_signed_intensity([(-1, 1)])  # Disappointment 1/5 -> -0.20
    assert math.isclose(g_ar, 1.00, abs_tol=1e-12)
    assert math.isclose(g_tr, -0.20, abs_tol=1e-12)

    gated_step6, props = propose_weight_updates_rule1(
        pq_mean=1.75,
        diary_polarity={"AR": +1, "TR": -1},
        gew_by_persona={"AR": g_ar, "TR": g_tr},
    )
    assert gated_step6 is False
    assert math.isclose(props["AR"], 0.10, abs_tol=1e-12)
    assert math.isclose(props["TR"], -0.06, abs_tol=1e-12)
    assert all(math.isclose(props[k], 0.0, abs_tol=1e-12) for k in ("AS", "NA", "RS", "GO", "VS", "LS"))

    w_tilde, z_val, w1 = clamp_and_renormalize_rule2(w0, props)
    assert math.isclose(w_tilde["AR"], 0.40, abs_tol=1e-12)
    assert math.isclose(w_tilde["TR"], 0.34, abs_tol=1e-12)
    assert math.isclose(w_tilde["AS"], 0.20, abs_tol=1e-12)
    assert math.isclose(w_tilde["NA"], 0.10, abs_tol=1e-12)
    assert math.isclose(z_val, 1.04, abs_tol=1e-12)
    assert math.isclose(sum(w1.values()), 1.0, abs_tol=1e-12)

    w1_rounded = {k: round(w1[k], 4) for k in ("AR", "TR", "AS", "NA")}
    assert w1_rounded == {"AR": 0.3846, "TR": 0.3269, "AS": 0.1923, "NA": 0.0962}, f"Unexpected w^(1): {w1_rounded}"
    assert math.isclose(sum(w1_rounded.values()), 1.0000, abs_tol=1e-12)

    s1_p4 = score_poi_eq5(w1, poi_by_id["P4"])
    s1_p3 = score_poi_eq5(w1, poi_by_id["P3"])
    assert round(s1_p4, 4) == 0.5865, f"Expected P4 next-cycle score 0.5865, got {s1_p4:.6f}"
    assert round(s1_p3, 4) == 0.5404, f"Expected P3 next-cycle score 0.5404, got {s1_p3:.6f}"
    assert s1_p4 > s1_p3
    print(
        f"[PASS] Step (vi) Rules 1-2: Δw_AR=+0.10, Δw_TR=-0.06 -> Z={z_val:.2f} -> "
        f"w^(1)={w1_rounded} (sum={sum(w1_rounded.values()):.4f}); "
        f"next-cycle S(P4)={s1_p4:.4f} > S(P3)={s1_p3:.4f}"
    )


def verify_manuscript_sync(md_path: Path) -> None:
    """Confirm that working/manuscript_revised.md contains all unified stages, rules, and verified trace values."""
    text = md_path.read_text(encoding="utf-8")
    required_tokens = [
        "Stage 1",
        "Stage 2",
        "Stage 3",
        "Stage 4",
        "Rule 1",
        "Rule 2",
        "Rule 3",
        "Rule 4",
        "hypothetical",
        "0.640",
        "0.635",
        "0.565",
        "0.550",
        "0.470",
        "0.350",
        "89",
        "116",
        "0.20",
        "1.04",
        "0.3846",
        "0.3269",
        "0.1923",
        "0.0962",
        "1.0000",
        "0.5865",
        "0.5404",
    ]
    missing = [tok for tok in required_tokens if tok not in text]
    assert not missing, f"Manuscript {md_path} is missing expected Phase 3 tokens: {missing}"
    assert "Step 1: Participant Profiling" not in text, "Legacy duplicate Step 1 block still present!"
    assert "First, visitors rate eight single-item ACUX persona statements" not in text, "Legacy duplicate [P096] list still present!"
    print(f"[PASS] Manuscript sync check ({md_path}): all 4 Stages, 4 Rules, and 6-POI trace figures verified")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check-manuscript",
        type=Path,
        default=None,
        help="Optional path to revised Markdown manuscript to cross-check Section 9 values.",
    )
    args = parser.parse_args()

    verify_all_rules_and_worked_example()
    if args.check_manuscript is not None:
        verify_manuscript_sync(args.check_manuscript)
    print("ALL CCIM MATHEMATICAL & WORKED-TRACE ASSERTIONS PASSED (0 failures).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
