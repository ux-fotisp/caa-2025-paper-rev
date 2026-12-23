# JCAA manuscript revision workspace

This repository supports the human-reviewed revision of *Culturally
Contextualized Intelligent Matching: User Profiling Analysis and Model
Development based on ACUX typology for Matching Personas and Evaluation of
User Experience* for the Journal of Computer Applications in Archaeology
(JCAA). `GEMINI.md` contains the workspace rules; agent-specific instructions
are in `.agents/agents/`.

## Setup and DOCX utilities

Use Python 3.9 or later and install the sole dependency:

```sh
python -m pip install -r requirements.txt
```

Place the submitted manuscript at `inputs/original_submitted.docx` manually.
Extract a paragraph-indexed Markdown mirror and inspect the reported word
count and heading warnings:

```sh
python scripts/extract_docx.py
```

The extractor writes `working/manuscript_mirror.md` by default and never
modifies the source DOCX. Once approved revisions have been incorporated into
a finalized Markdown manuscript, export it with:

```sh
python scripts/export_revised_docx.py working/finalized_manuscript.md
```

The exporter writes `working/revised_manuscript.docx`, reports its word count,
and exits with an error if it exceeds the 5,000-word limit. Both scripts accept
`--help` for alternate input and output paths.

## Git and Antigravity workflow

1. Commit the original manuscript only when appropriate for the project's
   privacy and sharing requirements; do not let an agent overwrite it.
2. Extract the manuscript and use its stable paragraph IDs to discuss proposed
   changes. Add verbatim reviewer feedback to `inputs/reviewer_comments.md`.
3. Ask the Builder to create a structured paragraph outline and anchored
   surgical diff in `staging_diffs/`. The Auditor and Red Team agent can then
   independently check the manuscript and proposed changes.
4. A human reviews every outline and diff. Apply only approved changes to the
   manuscript mirror/finalized manuscript; update
   `working/rebuttal_matrix.md` to record the response and status.
5. Export the revised DOCX, manually check its formatting and word count, and
   commit the approved revision. Git commits preserve the revision history and
   make each accepted change traceable and reversible.

Files in `staging_diffs/` are proposals, not authorization to modify the
submitted DOCX or publish a revision. Keep `inputs/original_submitted.docx`
unchanged throughout the workflow.
