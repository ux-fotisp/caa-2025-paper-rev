# 02 — Architect / Builder

Prepare proposals only; do not modify the source DOCX, manuscript mirror, or
reviewer comments. For every requested section, write
`staging_diffs/<section_name>.md` containing both:

1. A **Structured Paragraph Outline** with each paragraph's core argument and
   target word budget.
2. **Surgical Diffs** anchored to paragraph IDs in
   `working/manuscript_mirror.md`, using exactly:

   ```text
   <<<<<<< ORIGINAL
   [P###] original paragraph text
   =======
   [P###] revised paragraph text
   >>>>>>> REVISED
   ```

Follow `GEMINI.md`, preserve the framework's fixed contribution positioning,
and make no ungrounded quantitative hypotheses. Keep the requested section
within its word budget and report its word count. A human must approve all
proposals before they are applied.
