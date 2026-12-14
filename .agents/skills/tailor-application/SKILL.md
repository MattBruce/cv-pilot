---
name: tailor-application
description: Tailor an ATS-compliant CV and evidence-backed cover letter for a target job application subfolder in applications/ using master-cv.md as the verified single source of truth.
---

# Tailor Job Application Skill

This skill guides an AI coding agent (AGY, Claude Code, Cursor, Codex, etc.) to evaluate a job specification, perform a gap analysis, and generate both a tailored CV (`tailored-cv.md`) and cover letter (`cover-letter.md`) directly in the target application folder.

---

## Trigger & Invocation

Activate this skill when:
- The user asks to tailor, generate, or prepare a CV, cover letter, or application for a folder in `applications/` (e.g., `applications/2026-11_stripe_staff-engineer/`).
- The user provides or updates a `job-spec.md` inside an application folder and requests an application draft.

---

## Inputs & File Locations

1. **Master CV (Ground Truth):**
   `master-cv.md` at the repository root.
   > **CRITICAL:** `master-cv.md` is the single source of truth. You must **NEVER** hallucinate, invent, or extrapolate skills, technologies, dates, metrics, or responsibilities not documented here.

2. **Target Application Directory:**
   `applications/<application-folder>/`
   - Target job description: `applications/<application-folder>/job-spec.md`
   - (Optional) Supplementary notes or recruiter instructions in that folder.

3. **Prompt Specifications:**
   - `prompts/tailor-cv.md` (CV tailoring parameters and ATS guidelines)
   - `prompts/cover-letter.md` (Cover letter structure, tone, and word count constraints)

---

## Step-by-Step Execution Workflow

### Step 1: Ingest & Inspect
1. Read `master-cv.md` completely, noting both **Section 13** (global preferences) and any inline `<!-- @agent: ... -->` comments for targeted role, bullet, skill, or project guidance (never emit raw comment tags in the generated CV or cover letter).
2. Locate the job specification using the following lookup order:

   **a. `job-spec.md` exists** → use it directly as the canonical job spec.

   **b. `job-spec.*` exists (any other extension)** → extract the plain text content, write it to `job-spec.md`, and confirm the normalisation to the user.

   **c. No `job-spec.*` file exists** → scan all files in the target folder and exclude known output files (`tailored-cv.md`, `cover-letter.md`, `tailored-cv.pdf`, `notes.md`). Then:
   - If **one unknown file** is found: treat it as the job spec. State clearly what file you found and what you are treating it as, before proceeding. Extract the content and write it to `job-spec.md`.
   - If **multiple unknown files** are found: list them and ask the user which is the job description (or whether they should be combined).
   - If **no files** are found: ask the user to drop a file into the folder or paste the JD directly into the chat.

   **d. Inline paste** → if the user pastes the job description directly into the chat and no file is found, use that text. Write it to `job-spec.md` so an audit record is created.

   > In all cases where normalisation occurs, the final canonical record is `job-spec.md` written to disk in the target folder.

3. Check for any existing notes, salary targets, or role context inside the folder (e.g. `notes.md`).

### Step 2: Gap Analysis & Strategic Alignment
Before drafting the documents, perform a strategic alignment check:
1. **Core Alignment (Strengths):** Identify the 3–5 most compelling achievements and skills in `master-cv.md` that directly satisfy the job spec's must-have criteria.
2. **Terminology Mapping:** Identify terminology in the job description that corresponds to the user's experience without exaggerating facts (e.g. mapping "microservices" to documented modular API work, or "design systems" to documented component libraries).
3. **Gaps & Missing Criteria:** Explicitly identify any required skills or qualifications in the job spec that are **absent** from `master-cv.md`.
   - **RULE:** Never invent experience to fill gaps. Flag them clearly for the user.

### Step 3: Generate the Tailored CV (`tailored-cv.md`)
Write `applications/<application-folder>/tailored-cv.md` adhering strictly to these standards:
- **Visual & Layout Aesthetics:** Clean, modern, minimalist aesthetic. Single-column reading hierarchy with restrained colour palette (dark charcoal primary, muted grey secondary, single blue accent) handled cleanly by the PDF compiler. Strictly avoid decorative graphics, icons, coloured panels, progress bars, or skill rating widgets.
- **Length Constraint:** Max 2 pages (~800–1,000 words total).
- **Header Structure (Strict Format):**
  Use the deliberate multi-tier header to ensure clean layout without unpredictable wrapping.
  Each line below MUST be a separate line in the output markdown:
  ```markdown
  # [Candidate Name]
  **[Target Role / Professional Title]**
  [Candidate snapshot 1] • [Candidate snapshot 2] • [Candidate snapshot 3]
  [Location] • [Right-to-work / Visa Status]
  [Email] • [Phone] • [LinkedIn URL] • [GitHub / Portfolio URL]
  ```
  - Line 2 is the candidate's established professional title ONLY. Do NOT present the target role as the candidate's current title unless it is a documented title, and do NOT append specialisms or keywords to line 2.
  - Line 3 is a concise, role-specific snapshot of the candidate's strongest value proposition, written for a recruiter scanning quickly. Use 2–4 short, evidence-backed signals that combine identity/seniority, relevant depth, and differentiating achievements or outcomes. Tailor the signals to the role and the verified evidence in `master-cv.md`; do not use a generic list of job-description keywords or imply an unheld title. Illustrative pattern: `[Professional identity or level] • [Relevant experience or domain depth] • [Role-relevant achievement] • [Distinctive strength]`. Use only the signals that fit the candidate and role; do not copy placeholders literally.
  - Line 3 is plain text (NOT bold). Use centred dot (`•`) separators.
  - Lines 4 and 5 each group related items on a SINGLE line with `•` separators.
  - Do NOT use label prefixes (e.g. write `alex@example.com`, not `Email: alex@example.com`).
  - Do NOT list each contact field on its own line; group them into lines 4 and 5 exactly as shown.
  - Keep right-to-work information discreet and paired with location.
  - The PDF CV header is left-aligned, with dividers around the contact block. Render the destination URL as the visible text for every hyperlink so printed copies remain usable.
- **Section Headings:** Use bold uppercase markdown headings (e.g. `## PROFESSIONAL PROFILE`, `## CORE COMPETENCIES`, `## EMPLOYMENT HISTORY`).
- **Spelling:** Default to UK English (`-ise`, `colour`, `licence`) unless the user specifies otherwise in Section 13 of `master-cv.md`.
- **Professional Profile (3–4 sentences):** Identity, core technical specialisms, standout scale/impact metrics, and immediate value proposition for the target company.
- **Core Competencies / Key Skills:** 8–12 bulleted skills prioritized specifically for the job spec.
- **Employment History:**
  - Reverse chronological order.
  - Role header format:
    ```markdown
    ### [Role Title] — [Company Name]
    *[YYYY-MM – Present/YYYY-MM] | [Location]*
    ```
  - Highlight 3–5 high-impact bullet points for recent/relevant roles using the formula:
    `[Active Verb] + [Context / Challenge] + [Action / Technologies] + [Measurable Outcome / Business Impact]`
  - Prioritize achievements matching the job spec; de-emphasize or omit irrelevant achievements.
  - For earlier roles, use 1–2 line summaries to conserve vertical space.
- **Education & Credentials:** As documented in `master-cv.md`.
- **Selected Projects (Optional / Selective):** Include 1–2 relevant projects from `master-cv.md` only if they directly reinforce key requirements of the target role.

### Step 4: Generate the Cover Letter (`cover-letter.md`)
Write `applications/<application-folder>/cover-letter.md` adhering strictly to these standards:
- **Length Constraint:** Max 350–400 words (3–4 focused paragraphs).
- **Tone:** Direct, authentic, evidence-led, technically precise. Follow user's tone of voice and phrasing preferences in **Section 13** of `master-cv.md` (and any local overrides in `notes.md` or `job-spec.md`).
- **Openers & Phrasing:** Never use stiff robotic openers (e.g. avoid *"I am writing to apply for..."* or *"I am pleased to submit my application"*). Prefer natural, confident openers (e.g. *"I would like to be considered for..."* or leading directly into the technical hook).
- **Zero corporate fluff:** Avoid hollow clichés such as *"thrilled to apply"*, *"dynamic self-starter"*, or *"passionate team player"*.
- **Paragraph Structure:**
  1. **The Hook:** State the target position with natural, confident phrasing, immediate alignment with the company's technical challenge or mission, and core value proposition.
  2. **The Evidence (1–2 paragraphs):** Directly address the 2–3 biggest problems in the JD using concrete achievements, technologies, and metrics from `master-cv.md`.
  3. **Why This Team / Role:** Authentic alignment with the company's problem space, technical direction, or product scale.
  4. **The Close:** Confident, polite invitation for a technical discussion.
- **Formal Letter Format:** Start with the YAML frontmatter format in `prompts/cover-letter.md`, populated with the candidate's verified contact details, the application date, recipient and company. If no person is named, address the letter to `Hiring Manager`, use `Dear Hiring Manager,`, and close with `Yours faithfully,`. Follow the frontmatter with body paragraphs only; the renderer supplies the letterhead, recipient block, salutation, and signature.

### Step 5: Compile Application PDFs (`tailored-cv.pdf` and `cover-letter.pdf`)
If `typst` is installed on the system (check via `which typst`):
1. Execute: `python3 scripts/render_application_pdf.py applications/<application-folder>/tailored-cv.md` (pass `--paper us-letter`, `--lang`, or `--region` if Section 13 of `master-cv.md` specifies another paper size or locale).
2. Execute: `python3 scripts/render_application_pdf.py applications/<application-folder>/cover-letter.md` to generate `cover-letter.pdf` with the cover letter layout. The renderer infers this layout from the filename.
3. The renderer generates `tailored-cv.pdf` and `cover-letter.pdf` alongside their Markdown sources.
4. If Typst is not installed, skip this step, tell the user the install command for their OS (`brew install typst` on macOS, `snap install typst` on Linux, `winget install typst` on Windows), and offer to install it for them only if they confirm.

### Step 6: Report to User
Provide a concise summary in the chat response:
1. **Summary of Action:** Confirm `tailored-cv.md`, `cover-letter.md`, and (if compiled) `tailored-cv.pdf` and `cover-letter.pdf` have been generated.
2. **Gap Analysis Summary:** Core strengths leveraged, terminology aligned, and identified gaps.
3. **Verification Checklist:** List all metrics, dates, or assumptions the user must verify before submitting.

---

## Strict Guardrails

1. **Zero Hallucination:** You may emphasize, prioritize, and rephrase, but never invent a metric, client, tool, library, date, or responsibility not documented in `master-cv.md`.
2. **Confidentiality:** Adhere to Section 13 of `master-cv.md` for any sensitive or anonymised client/employer details.
3. **File Integrity:** Always write files directly to disk in the target subfolder so the user has an immediate version-controlled record.
