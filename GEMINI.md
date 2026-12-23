# Antigravity workspace guardrails

These rules apply to every agent and every manuscript revision.

## Word count and JCAA style

- The complete revised manuscript must not exceed 5,000 words, including
  citations and references. Track and report word counts for each section and
  for the complete manuscript.
- Keep the abstract at or below 300 words. Every section heading must be
  shorter than 75 characters.
- Use JCAA Harvard in-text citations without a comma before the year and use
  `and`, not `&`, for author conjunctions; for example, `(McKercher and du Cros
  2003; Konstantakis et al. 2022)`.
- Present references as an alphabetical, unnumbered list.

## Contribution and prose

- Consistently describe CCIM as a **conceptual design-and-evaluation
  framework** extending the ACUX typology and ACUX-R recommender (Konstantakis
  et al. 2022, 2023) with dynamic socio-cultural matching and a low-burden
  longitudinal UX evaluation protocol (pre-visit, post-visit, +24h).
- Never claim that prior CUX literature “ignores” culture or emotion.
- Do not use telegraphic, list-like paragraphs that pack distinct topics into
  consecutive one-line sentences. Develop one core argument per paragraph in
  4–6 connected sentences, moving from claim to mechanism/citation, heritage
  implication, and boundary condition or limitation.
- Do not invent ungrounded quantitative targets such as “15%” or “20–30%”.
  Use directional, testable Research Propositions instead.

## Safe editing

- Never overwrite `inputs/original_submitted.docx`.
- Make proposed edits only as surgical diffs in `staging_diffs/`, anchored to
  paragraph IDs in `working/manuscript_mirror.md`. A human must approve changes
  before they are incorporated into a finalized manuscript or exported.
