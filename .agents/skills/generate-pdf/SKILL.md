---
name: generate-pdf
description: Compile a tailored CV or cover letter PDF from Markdown using Typst.
---

# Generate Application PDF Skill

This skill compiles a tailored CV or cover letter Markdown file to PDF using Typst and the repository's rendering engine. The output shares the input filename, so `cover-letter.md` becomes `cover-letter.pdf`.

---

## Trigger & Invocation

Activate this skill when:
- The user asks to "generate PDF", "compile PDF", or "recompile PDF" for an application subfolder or markdown file (e.g. `"Generate PDF for applications/2026-11_Blinds2Go_senior_front_end_dev/tailored-cv.md"` or `"Recompile PDF in applications/2026-11_Blinds2Go_senior_front_end_dev"`).
- The user makes manual edits to a `tailored-cv.md` or `cover-letter.md` and wants an updated PDF.

---

## Execution Steps

1. **Verify Prerequisites:**
   - Check if `typst` is installed: `which typst`.
   - If not installed, tell the user the install command for their OS (`brew install typst` on macOS, `snap install typst` on Linux, `winget install typst` on Windows) and offer to install it for them (only installing if they confirm, then proceeding with compilation).

2. **Identify Target File:**
   - Resolve the target markdown file. If only an application directory is given, compile both `tailored-cv.md` and `cover-letter.md` when present.

3. **Execute Compilation:**
   - Run the compiler script (pass `--paper us-letter`, `--lang`, or `--region` if Section 13 of `master-cv.md` specifies another paper size or locale):
     ```bash
     python3 scripts/render_application_pdf.py <path/to/tailored-cv.md-or-cover-letter.md>
     ```

4. **Verify & Report:**
   - Ensure the process exited with code 0.
   - Confirm the output path. The renderer infers the cover letter layout from the `cover-letter.md` filename; cover-letter Markdown must include the letter frontmatter defined in `prompts/cover-letter.md`.
   - Remind the user that inserting `<!-- pagebreak -->` anywhere in the Markdown allows them to adjust the page break point if needed.
