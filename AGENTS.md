# Agent Instructions: cv-pilot — Master CV & Application Generator

This repository is an AI-augmented career knowledge base and deterministic application generator. It contains a verified, exhaustive single source of truth (`master-cv.md`) used to produce tailored CVs and cover letters on demand for specific job opportunities.

---

## Prerequisites

Before using this repository, ensure the following are available:

- **Python 3** — required to run the PDF compiler (`python3 --version`)
- **Typst** — required for PDF generation (`brew install typst` on macOS, or see [typst.app](https://typst.app/) for other platforms)
- **An AI coding agent** — AGY (Antigravity), Claude Code, Cursor, Codex, or any agent with filesystem access

---

## Core Rules & Guardrails

1. **Strict Ground Truth (Zero Hallucination):**
   - `master-cv.md` is the **only** source of factual truth for the user's career history, achievements, metrics, roles, dates, tools, and education.
   - **NEVER** hallucinate, extrapolate, or invent metrics, companies, titles, technologies, libraries, or responsibilities.
   - If a job specification requires a skill or experience not in `master-cv.md`, do **NOT** invent it. Explicitly flag it as a missing requirement during gap analysis.
2. **ATS-Compliant Formatting:**
   - Output clean, single-column Markdown.
   - Never use HTML tables, multi-column layouts, SVG icons, or complex CSS for CV drafts.
3. **Spelling & Tone of Voice:**
   - Default to UK English spelling (`-ise`, `colour`, `licence`, `modelling`) unless the user specifies otherwise.
   - Tone: Direct, plain English, evidence-led, active verbs, technically precise.
   - Respect the user's tone and phrasing preferences in **Section 13** (`Application Preferences & AI Instructions`) of `master-cv.md`.
   - Never use stiff robotic openers (avoid *"I am writing to apply for..."* or *"I am pleased to submit..."*); prefer natural openers like *"I would like to be considered for..."* or leading directly into the technical hook.
   - Strictly avoid corporate buzzword fluff ("thrilled to apply", "dynamic synergy", "rockstar developer", "passionate self-starter").
4. **Confidentiality:**
   - Respect any confidential client boundaries noted in **Section 13** of `master-cv.md`. Where the user has flagged a client or metric as sensitive, anonymise or approximate as instructed.

---

## Directory Architecture

```text
.
├── master-cv.md                 # Single source of truth (exhaustive, verified facts)
├── prompts/
│   ├── tailor-cv.md             # Reusable prompt & ATS constraints for CVs
│   └── cover-letter.md          # Reusable prompt & constraints for cover letters
├── applications/                # Audit archive of submitted applications
│   ├── README.md
│   └── YYYY-MM_company_role/    # Subfolder per application
│       ├── job-spec.md          # Input: target job description & notes
│       ├── tailored-cv.md       # Output: agent-generated tailored CV
│       └── cover-letter.md      # Output: agent-generated cover letter
├── .agents/
│   └── skills/
│       ├── tailor-application/  # Skill: Full application tailoring (CV + Cover Letter + PDF)
│       │   └── SKILL.md
│       └── generate-pdf/        # Skill: Standalone ATS PDF compilation from markdown
│           └── SKILL.md
├── scripts/
│   └── render_application_pdf.py # Typst PDF compiler engine
└── AGENTS.md                    # This universal instruction file
```

---

## Primary Agent Tasks

### Task 1: Tailor an Application (Preferred Workflow)
When the user instructs you to prepare, tailor, or generate an application for a folder in `applications/` (e.g. `"Tailor an application for applications/2026-11_stripe_staff-engineer"`):

1. **Read Inputs:**
   - Read `master-cv.md` (paying close attention to **Section 13** for global preferences and any inline `<!-- @agent: ... -->` comments for role-, bullet-, skill-, or project-specific guidance; never copy raw comments into generated outputs).
   - Locate the job specification in `applications/<folder>/` using the following lookup order:
     1. **`job-spec.md` exists** → use directly.
     2. **`job-spec.*` exists (any other extension)** → extract plain text, write to `job-spec.md`, confirm to user.
     3. **No `job-spec.*` file** → scan the folder and exclude known outputs (`tailored-cv.md`, `cover-letter.md`, `tailored-cv.pdf`, `notes.md`). If one unknown file is found, state what you found and treat it as the job spec; if multiple, ask the user which is the JD; if none, ask the user to provide one.
     4. **Inline paste** → if the user pastes the JD into the chat, write it to `job-spec.md` as an audit record.
   - Check for any local notes or tone overrides in `notes.md`.
   - Review guidelines in `prompts/tailor-cv.md` and `prompts/cover-letter.md`.
2. **Perform Gap Analysis:**
   - Identify top 3–5 matching strengths from `master-cv.md`.
   - Map JD terminology to authentic experience in `master-cv.md`.
   - Identify and list missing criteria or unaddressed requirements (gaps).
3. **Write `applications/<folder>/tailored-cv.md`:**
   - Target max 2 pages (~800–1,000 words).
   - Clean, modern, minimalist aesthetic. Single-column reading hierarchy with restrained styling: dark charcoal primary text, muted grey secondary text, and single blue accent.
   - Strictly avoid decorative graphics, icons, coloured panels, progress bars, or skill rating widgets.
   - Header formatting (multi-tier to prevent wrapping — each line below MUST be a separate line in the markdown):
     - Line 1: `# Candidate Name` (bold, 30–34pt equivalent)
     - Line 2: `**Professional Title**` (blue accent, 18–20pt equivalent — title ONLY, do NOT append specialisms)
     - Line 3: a concise, role-specific candidate snapshot (plain text, centred dot separators — NOT bold), using 2–4 short, evidence-backed signals that communicate the candidate's identity/seniority, relevant depth, and differentiating achievements or outcomes to a recruiter scanning quickly. Tailor it to the role and verified facts in `master-cv.md`; do not use a generic keyword list or imply an unheld title. Illustrative pattern: `[Professional identity or level] • [Relevant experience or domain depth] • [Role-relevant achievement] • [Distinctive strength]`. Use only the signals that fit the candidate and role; do not copy placeholders literally.
     - Line 4: `Location • Right-to-work / Visa status` (grouped on one line, discreetly presented)
     - Line 5: `Email • Phone • LinkedIn • GitHub/Portfolio` (grouped on one line)
     - Do NOT use label prefixes (e.g. write `alex@example.com`, not `Email: alex@example.com`).
     - Do NOT list each contact field on its own line; group them into lines 4 and 5 exactly as shown.
     - CV PDFs use a left-aligned identity block and dividers around the contact block. Render hyperlink destination URLs as visible text for printed copies.
   - Bold uppercase section headings (`## HEADING NAME`) with subtle horizontal dividers.
   - Tailor professional profile (3–4 sentences) to the target role.
   - Select 8–12 relevant skills.
   - Prioritize 3–5 high-impact bullet points per recent role (`[Active Verb] + [Context/Challenge] + [Action/Tech] + [Outcome/Impact]`).
   - Summarize older roles in 1–2 lines.
4. **Write `applications/<folder>/cover-letter.md`:**
   - Target max 350–400 words (3–4 paragraphs).
   - Follow user's tone of voice preferences from **Section 13** of `master-cv.md`.
   - Paragraph 1: The Hook & role alignment using natural phrasing (e.g. *"I would like to be considered for..."* or leading directly into the technical hook; never use robotic boilerplate like *"I am writing to apply for..."*).
   - Paragraphs 2–3: 2–3 concrete, evidence-backed achievements solving the company's stated challenges.
   - Paragraph 4: Alignment with technical mission & confident close.
   - Use the formal letter YAML frontmatter defined in `prompts/cover-letter.md` for sender contact details, date, recipient, salutation, and sign-off. Keep only the letter body after the frontmatter; the renderer supplies the letterhead and closing.
5. **Compile PDFs (Automated via Typst):**
   - Check if `typst` is installed (`which typst`).
   - If installed, run the renderer for both Markdown files:
     - `python3 scripts/render_application_pdf.py applications/<folder>/tailored-cv.md` to generate `tailored-cv.pdf`.
     - `python3 scripts/render_application_pdf.py applications/<folder>/cover-letter.md` to generate `cover-letter.pdf`.
   - The renderer infers the cover letter layout from the `cover-letter.md` filename. Pass `--paper us-letter`, `--lang`, or `--region` if Section 13 of `master-cv.md` specifies another locale or paper size.
   - If not installed, skip compilation, tell the user the install command for their OS (`brew install typst` on macOS, `snap install typst` on Linux, `winget install typst` on Windows), and offer to install it for them (only installing if they confirm, then compiling the PDF).
6. **Report to User:**
   - Summarize the gap analysis (strengths, alignment, gaps).
   - Confirm generated files (`tailored-cv.md`, `cover-letter.md`, `tailored-cv.pdf`, and `cover-letter.pdf` when Typst is available).
   - Output a **Verification Checklist** of numbers, metrics, or assumptions for the user to review before submission.

---

### Task 2: Update the Master CV
When the user asks to add new skills, projects, roles, or URLs to `master-cv.md`:
1. Place each item into its correct section and category (deduplicating existing mentions).
2. Maintain the established Markdown formatting, headings, and schema version.
3. Update `last_updated: YYYY-MM-DD` in the frontmatter.
4. Verify consistency across Overview, Employment History, Skills, and Selected Projects.

---

### Task 3: Compile / Recompile PDF on Demand
When the user asks to generate, compile, or recompile a PDF (e.g. `"Generate PDF for applications/YYYY-MM_role/tailored-cv.md"` or `cover-letter.md`):
1. Check if `typst` is installed (`which typst`). If missing, tell the user the install command for their OS (`brew install typst` on macOS, `snap install typst` on Linux, `winget install typst` on Windows) and offer to install it for them (only installing if they confirm).
2. Execute: `python3 scripts/render_application_pdf.py <path_to_markdown_file>` (pass `--paper`, `--lang`, or `--region` if Section 13 of `master-cv.md` specifies another paper size or locale). The output uses the same basename, so `cover-letter.md` produces `cover-letter.pdf`. Cover letters require the structured frontmatter defined in `prompts/cover-letter.md`.
3. Confirm compilation success and provide the output path.
4. If the user wants to adjust page breaks, remind them they can place `<!-- pagebreak -->` anywhere in the Markdown and re-run.
