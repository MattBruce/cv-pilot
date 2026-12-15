# cv-pilot

An AI-augmented career knowledge base and application generator. Store your entire career history once in [`master-cv.md`](master-cv.md), then generate tailored, ATS-friendly CVs and cover letters for specific roles using your IDE's coding agent.

---

## How It Works

```text
master-cv.md  +  job description (file or pasted in chat)
        │
        ▼
  [Coding Agent]
        │
        ├── Gap Analysis & Alignment
        ├── Verification Checklist (claims & numbers to review)
        ├── tailored-cv.md   ──▶  tailored-cv.pdf (via Typst)
        └── cover-letter.md  ──▶  cover-letter.pdf (via Typst)
```

---

> [!IMPORTANT]
> **Privacy First:** Keep this repository (or your fork) **Private**. `master-cv.md` and `applications/` will contain your personal contact details, salary notes, and career history.

## Getting Started

### 1. Build Your Master CV

Open [`master-cv.md`](master-cv.md) and populate your career history.

- **Rough notes are fine:** Focus on accurate dates, metrics, tools, and outcomes rather than polished prose.
- **Set your preferences once:** Use **Section 13 (`Application Preferences & AI Instructions`)** for broad rules (tone, spelling, target roles, confidentiality boundaries). For occasional item-specific exceptions, add inline `<!-- @agent: ... -->` comments next to a role, bullet, skill, or project (e.g. `<!-- @agent: Always lead with this for fintech roles -->`) — use them sparingly so general rules stay clear.
- **Ask your agent to help:** You can paste an existing CV or project notes into your coding agent chat and ask it to update `master-cv.md` for you.

---

### 2. Tailor an Application

1. **Create an application folder** under `applications/` using `YYYY-MM_company_role` naming (or ask your agent to create it):
   ```bash
   mkdir -p applications/2026-11_stripe_staff-engineer
   ```
2. **Provide the job description** in whichever way is easiest:
   - **Paste it directly into the agent chat**, or
   - **Drop any file** (`jd.pdf`, `role.docx`, `spec.txt`, `job-spec.*`, etc.) into the folder.

   The agent finds the job description, saves a clean copy as `job-spec.md`, and confirms what it found before drafting. You can also add a `notes.md` file in the same folder for referral context, salary targets, or role-specific tone overrides.
3. **Ask your coding agent to tailor the application:**
   > *"Tailor an application for `applications/2026-11_stripe_staff-engineer`"*
   > *(or `/tailor-application applications/2026-11_stripe_staff-engineer` in Antigravity)*
4. **Review the outputs** created in your folder:
   - **Gap Analysis** in chat (strengths, keyword alignment, and any missing requirements).
   - **`tailored-cv.md`** and **`cover-letter.md`**.
   - **`tailored-cv.pdf`** and **`cover-letter.pdf`** (compiled automatically via Typst — if Typst isn't installed yet, the agent will offer to install it for you).
   - **Verification Checklist** of metrics and claims to double-check before submitting.

<details>
<summary>Using a web chat instead (ChatGPT, Claude.ai, Gemini)?</summary>

1. Create `applications/YYYY-MM_company_role/` and save the job description text as `job-spec.md`.
2. Copy the template from [`prompts/tailor-cv.md`](prompts/tailor-cv.md) along with `job-spec.md` and `master-cv.md` into your chat, and save the output as `tailored-cv.md`.
3. Repeat with [`prompts/cover-letter.md`](prompts/cover-letter.md) to create `cover-letter.md`.
4. *(Optional)* Run `python3 scripts/render_application_pdf.py` on both files to compile PDFs.

</details>

---

### 3. Editing & Recompiling PDFs

If you tweak `tailored-cv.md` or `cover-letter.md` by hand afterwards, you can regenerate the PDFs at any time:

- **Via your coding agent:**
  > *"Generate PDF for `applications/2026-11_stripe_staff-engineer/tailored-cv.md`"*
  > *(or `/generate-pdf applications/2026-11_stripe_staff-engineer/tailored-cv.md` in Antigravity)*
- **Via terminal:**
  ```bash
  python3 scripts/render_application_pdf.py applications/2026-11_stripe_staff-engineer/tailored-cv.md
  python3 scripts/render_application_pdf.py applications/2026-11_stripe_staff-engineer/cover-letter.md
  ```

Useful options when tuning layout:
- **Page breaks:** Insert `<!-- pagebreak -->` anywhere in `tailored-cv.md` (or `cover-letter.md`) and recompile.
- **Paper size & locale:** The renderer defaults to A4 (`en-gb`). Pass `--paper us-letter`, `--lang`, or `--region` on the CLI, or note your preference in Section 13 of `master-cv.md`.
- **Cover letter header details:** When editing `cover-letter.md` manually, keep the YAML frontmatter fields described in [`prompts/cover-letter.md`](prompts/cover-letter.md) intact.
- **Cover letter signature (optional):** Place a `signature.svg` file in the application folder (next to `cover-letter.md`) and the compiler will embed it above your typed name on `cover-letter.pdf` (never on CVs). Omit the file to skip it, or use a blank `signature.svg` if you want space to sign a printed copy by hand.

> **PDF Requirements:** PDF export uses **Python 3** and **[Typst](https://typst.app/)** (Markdown generation works without them). Your coding agent checks for Typst automatically and offers to install it; to install manually, run `brew install typst` (macOS), `snap install typst` (Linux), or `winget install typst` (Windows).

---

## Guardrails (Zero Hallucination)

`cv-pilot` enforces strict factual accuracy via [`AGENTS.md`](AGENTS.md) and `.agents/skills/`:

- **Master CV only:** The agent draws claims, dates, roles, tools, and metrics strictly from `master-cv.md`.
- **Gaps are flagged, never invented:** Missing job requirements are surfaced in the gap analysis rather than fabricated.
- **Human sign-off:** Every tailoring run ends with a Verification Checklist so you review any numbers or assumptions before sending.

---

## Project Layout

```text
.
├── master-cv.md                   # Your single source of truth (facts + Section 13 preferences)
├── applications/                  # Archive of each application (YYYY-MM_company_role/)
│   ├── README.md
│   └── YYYY-MM_company_role/
│       ├── job-spec.md            # Target job description
│       ├── notes.md               # Optional: referral context, salary targets, tone overrides
│       ├── signature.svg          # Optional: embedded on cover-letter.pdf if present
│       ├── tailored-cv.md / .pdf  # Generated CV
│       └── cover-letter.md / .pdf # Generated cover letter
├── prompts/                       # Prompt templates (used for web chat & formatting reference)
│   ├── tailor-cv.md
│   └── cover-letter.md
├── scripts/
│   └── render_application_pdf.py  # Typst PDF compiler
├── AGENTS.md                      # Agent instructions & guardrails
└── .agents/skills/                # Reusable agent skills (tailor-application, generate-pdf)
```

---

## Licence

MIT
