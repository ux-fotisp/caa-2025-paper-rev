#!/usr/bin/env python3
"""Generate crisp 300-DPI monochrome replacement diagrams for Figures 1 and 2.

Outputs to working/figures/:
  - figure1_r2.svg, figure1_r2.png, image1.jpg  (2082x1172, 2x of original 1041x586)
  - figure2_r2.svg, figure2_r2.png, image2.jpg  (2772x1558, 2x of original 1386x779)

Preserves the exact box coordinates and <a:srcRect t="15374" b="16710"/> crop
window used by inputs/original_submitted.docx so Figures 1 and 2 render 1:1
without clipping when injected by scripts/export_revised_docx.py.
"""

from pathlib import Path
import subprocess
import sys
from PIL import Image

OUT_DIR = Path(__file__).resolve().parents[1] / "working" / "figures"

FIG1_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="1041" height="586" viewBox="0 0 1041 586">
  <defs>
    <marker id="arrow" viewBox="0 0 12 12" refX="10" refY="6" markerWidth="10" markerHeight="10" orient="auto-start-reverse">
      <path d="M 1 1.5 L 11 6 L 1 10.5 z" fill="#111111"/>
    </marker>
  </defs>
  <rect x="0" y="0" width="1041" height="586" fill="#FFFFFF"/>

  <!-- Box 1: Variables -->
  <rect x="60" y="108" width="242" height="138" fill="#F2F2F2" stroke="#1A1A1A" stroke-width="1.8"/>
  <text x="181" y="160" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="23" font-weight="700" fill="#111111">Variables</text>
  <text x="181" y="187" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="16.5" fill="#222222">(e.g., preferences,</text>
  <text x="181" y="208" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="16.5" fill="#222222">cultural attributes)</text>

  <!-- Box 2: ACUX Matching -->
  <rect x="356" y="108" width="285" height="138" fill="#F2F2F2" stroke="#1A1A1A" stroke-width="1.8"/>
  <text x="498.5" y="160" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="23" font-weight="700" fill="#111111">ACUX Matching</text>
  <text x="498.5" y="187" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="16.5" fill="#222222">(persona-based</text>
  <text x="498.5" y="208" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="16.5" fill="#222222">recommendation logic)</text>

  <!-- Box 3: Feedback Loop -->
  <rect x="695" y="108" width="285" height="138" fill="#F2F2F2" stroke="#1A1A1A" stroke-width="1.8"/>
  <text x="837.5" y="160" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="23" font-weight="700" fill="#111111">Feedback Loop</text>
  <text x="837.5" y="187" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="16.5" fill="#222222">(visitor responses via</text>
  <text x="837.5" y="208" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="16.5" fill="#222222">UEQ-S / Micro-Diary)</text>

  <!-- Box 4: Refined Recommendations -->
  <rect x="303" y="358" width="403" height="118" fill="#F2F2F2" stroke="#1A1A1A" stroke-width="1.8"/>
  <text x="504.5" y="408" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="23" font-weight="700" fill="#111111">Refined Recommendations</text>
  <text x="504.5" y="438" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="17" fill="#222222">(adapted content delivery)</text>

  <!-- Solid forward arrows -->
  <line x1="302" y1="177" x2="352" y2="177" stroke="#111111" stroke-width="2.4" marker-end="url(#arrow)"/>
  <line x1="641" y1="177" x2="691" y2="177" stroke="#111111" stroke-width="2.4" marker-end="url(#arrow)"/>

  <!-- Curved arrow Box 3 bottom -> Box 4 right -->
  <path d="M 838 246 C 838 345, 785 417, 710 417" fill="none" stroke="#111111" stroke-width="2.4" marker-end="url(#arrow)"/>

  <!-- Dashed refinement arrow Box 4 left -> Box 1 bottom -->
  <path d="M 303 417 C 225 417, 181 350, 181 250" fill="none" stroke="#111111" stroke-width="2.2" stroke-dasharray="7,6" marker-end="url(#arrow)"/>

  <!-- White-backed label over dashed arrow -->
  <rect x="92" y="317" width="176" height="30" fill="#FFFFFF"/>
  <text x="180" y="338" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="16" font-weight="600" fill="#111111">Iterative Refinement</text>
</svg>
"""

FIG2_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="1386" height="779" viewBox="0 0 1386 779">
  <defs>
    <marker id="arrow" viewBox="0 0 12 12" refX="10" refY="6" markerWidth="9" markerHeight="9" orient="auto-start-reverse">
      <path d="M 1 1.5 L 11 6 L 1 10.5 z" fill="#222222"/>
    </marker>
  </defs>
  <rect x="0" y="0" width="1386" height="779" fill="#FFFFFF"/>

  <!-- Row 1 boxes (y=31..220, h=189) -->
  <rect x="50" y="31" width="282" height="189" fill="#FFFFFF" stroke="#222222" stroke-width="1.8"/>
  <text x="191" y="90" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="22" font-weight="700" fill="#111111">Pre-Visit</text>
  <text x="191" y="122" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="19" fill="#111111">Visitor rates affinity</text>
  <text x="191" y="148" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="19" fill="#111111">with ACUX personas</text>
  <text x="191" y="174" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="19" fill="#111111">via Likert scale</text>

  <rect x="404" y="31" width="282" height="189" fill="#FFFFFF" stroke="#222222" stroke-width="1.8"/>
  <text x="545" y="96" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="22" font-weight="700" fill="#111111">Pre-Visit</text>
  <text x="545" y="129" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="19" fill="#111111">Visitor records thoughts</text>
  <text x="545" y="156" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="19" fill="#111111">through Micro-Diary</text>

  <rect x="745" y="31" width="282" height="189" fill="#FFFFFF" stroke="#222222" stroke-width="1.8"/>
  <text x="886" y="90" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="22" font-weight="700" fill="#111111">Post-Visit</text>
  <text x="886" y="122" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="19" fill="#111111">Visitor completes UEQ-S</text>
  <text x="886" y="148" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="19" fill="#111111">immediately after</text>
  <text x="886" y="174" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="19" fill="#111111">the visit</text>

  <rect x="1054" y="31" width="282" height="189" fill="#FFFFFF" stroke="#222222" stroke-width="1.8"/>
  <text x="1195" y="96" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="22" font-weight="700" fill="#111111">Post-Visit</text>
  <text x="1195" y="129" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="19" fill="#111111">Visitor records thoughts</text>
  <text x="1195" y="156" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="19" fill="#111111">through Micro-Diary</text>

  <!-- Row 1 solid arrows -->
  <line x1="332" y1="125.5" x2="400" y2="125.5" stroke="#222222" stroke-width="2.4" marker-end="url(#arrow)"/>
  <line x1="686" y1="125.5" x2="741" y2="125.5" stroke="#222222" stroke-width="2.4" marker-end="url(#arrow)"/>
  <line x1="1027" y1="125.5" x2="1050" y2="125.5" stroke="#222222" stroke-width="2.4" marker-end="url(#arrow)"/>

  <!-- Dotted optional connector Row 1 -> Row 2 -->
  <polyline points="1195,220 1195,257 191,257 191,290" fill="none" stroke="#333333" stroke-width="2.2" stroke-dasharray="3,6" marker-end="url(#arrow)"/>
  <rect x="640" y="242" width="106" height="30" fill="#FFFFFF"/>
  <text x="693" y="263" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="18" fill="#222222">Optional</text>

  <!-- Row 2 boxes (y=294..484, h=190) -->
  <rect x="50" y="294" width="282" height="190" fill="#FFFFFF" stroke="#222222" stroke-width="1.8"/>
  <text x="191" y="362" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="22" font-weight="700" fill="#111111">Post-Visit</text>
  <text x="191" y="395" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="19" fill="#111111">Visitor optionally</text>
  <text x="191" y="422" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="19" fill="#111111">completes GEW</text>

  <rect x="561" y="294" width="282" height="190" fill="#FFFFFF" stroke="#222222" stroke-width="1.8"/>
  <text x="702" y="362" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="22" font-weight="700" fill="#111111">24h After Visit</text>
  <text x="702" y="395" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="19" fill="#111111">Visitor completes</text>
  <text x="702" y="422" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="19" fill="#111111">UEQ-S</text>

  <rect x="1054" y="294" width="282" height="190" fill="#FFFFFF" stroke="#222222" stroke-width="1.8"/>
  <text x="1195" y="362" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="22" font-weight="700" fill="#111111">24h After Visit</text>
  <text x="1195" y="395" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="19" fill="#111111">Visitor completes</text>
  <text x="1195" y="422" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="19" fill="#111111">24h Micro-Diary</text>

  <!-- Row 2 solid arrows -->
  <line x1="332" y1="389" x2="557" y2="389" stroke="#222222" stroke-width="2.4" marker-end="url(#arrow)"/>
  <line x1="843" y1="389" x2="1050" y2="389" stroke="#222222" stroke-width="2.4" marker-end="url(#arrow)"/>

  <!-- Dotted optional connector Row 2 -> Row 3 -->
  <polyline points="1195,484 1195,520 191,520 191,553" fill="none" stroke="#333333" stroke-width="2.2" stroke-dasharray="3,6" marker-end="url(#arrow)"/>
  <rect x="640" y="505" width="106" height="30" fill="#FFFFFF"/>
  <text x="693" y="526" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="18" fill="#222222">Optional</text>

  <!-- Row 3 boxes (y=557..747, h=190) -->
  <rect x="50" y="557" width="282" height="190" fill="#FFFFFF" stroke="#222222" stroke-width="1.8"/>
  <text x="191" y="625" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="22" font-weight="700" fill="#111111">24h After Visit</text>
  <text x="191" y="658" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="19" fill="#111111">Visitor optionally</text>
  <text x="191" y="685" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="19" fill="#111111">completes GEW</text>

  <rect x="561" y="557" width="282" height="190" fill="#FFFFFF" stroke="#222222" stroke-width="1.8"/>
  <text x="702" y="659" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="21" font-weight="600" fill="#111111">Collection and Analysis</text>

  <rect x="1054" y="557" width="282" height="190" fill="#FFFFFF" stroke="#222222" stroke-width="1.8"/>
  <text x="1195" y="631" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="20.5" fill="#111111">Adaptation to</text>
  <text x="1195" y="659" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="20.5" fill="#111111">Recommendation</text>
  <text x="1195" y="687" text-anchor="middle" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif" font-size="20.5" fill="#111111">System</text>

  <!-- Row 3 solid arrows -->
  <line x1="332" y1="652" x2="557" y2="652" stroke="#222222" stroke-width="2.4" marker-end="url(#arrow)"/>
  <line x1="843" y1="652" x2="1050" y2="652" stroke="#222222" stroke-width="2.4" marker-end="url(#arrow)"/>
</svg>
"""


def render_svg_via_chrome(svg_path: Path, png_path: Path, width: int, height: int):
    """Render SVG via headless Google Chrome at exact 2x pixel size."""
    html_path = svg_path.with_suffix(".html")
    html = (
        f"<!doctype html><html><head><meta charset='utf-8'>"
        f"<style>html,body{{margin:0;padding:0;overflow:hidden;background:#fff;}}"
        f"img,svg{{display:block;width:{width}px;height:{height}px;}}</style></head>"
        f"<body>{svg_path.read_text(encoding='utf-8').replace(f'width=\"{width//2}\" height=\"{height//2}\"', f'width=\"{width}\" height=\"{height}\"')}</body></html>"
    )
    html_path.write_text(html, encoding="utf-8")
    cmd = [
        "/usr/bin/google-chrome",
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--hide-scrollbars",
        f"--window-size={width},{height}",
        f"--screenshot={png_path}",
        f"file://{html_path}",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    html_path.unlink(missing_ok=True)
    if res.returncode != 0 or not png_path.is_file():
        raise RuntimeError(f"Chrome render failed: {res.stderr}")


def save_jpeg(png_path: Path, jpg_path: Path, target_size: tuple[int, int]):
    im = Image.open(png_path).convert("RGB")
    if im.size != target_size:
        im = im.crop((0, 0, target_size[0], target_size[1]))
    im.save(jpg_path, format="JPEG", quality=95, subsampling=0, dpi=(300, 300))
    return im.size


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    specs = [
        ("figure1_r2", FIG1_SVG, 2082, 1172, "image1.jpg"),
        ("figure2_r2", FIG2_SVG, 2772, 1558, "image2.jpg"),
    ]
    for stem, svg_content, w, h, jpg_name in specs:
        svg_path = OUT_DIR / f"{stem}.svg"
        png_path = OUT_DIR / f"{stem}.png"
        jpg_path = OUT_DIR / jpg_name
        svg_path.write_text(svg_content.strip() + "\n", encoding="utf-8")
        render_svg_via_chrome(svg_path, png_path, w, h)
        final_sz = save_jpeg(png_path, jpg_path, (w, h))
        print(f"Generated {png_path.name} & {jpg_path.name} ({final_sz[0]}x{final_sz[1]}, {jpg_path.stat().st_size:,} bytes)")

    # Verify Figure 1 ink stays strictly inside original <a:srcRect t="15374" b="16710"/> crop
    im1 = Image.open(OUT_DIR / "image1.jpg").convert("L")
    w, h = im1.size
    px = im1.load()
    ys = [y for y in range(h) for x in range(w) if px[x, y] < 200]
    y_min_frac, y_max_frac = min(ys) / h, max(ys) / h
    print(f"Figure 1 ink y-range: {y_min_frac:.3f}..{y_max_frac:.3f} (crop window: 0.154..0.833)")
    if y_min_frac < 0.155 or y_max_frac > 0.832:
        print("WARNING: Figure 1 ink approaches or exceeds DOCX srcRect crop window!", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
