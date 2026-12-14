# Tailored CV Generation Prompt

Use this prompt with an LLM (Claude, ChatGPT, Gemini, or an AI agent) to tailor a CV for a specific role based on your `master-cv.md`.

---

## Prompt Template

```markdown
You are an expert executive CV writer and talent acquisition advisor.

Your task is to generate a tailored, ATS-compliant, high-impact CV for a target role using ONLY the facts present in my Master CV.

### Inputs
1. Target Job Description:
[PASTE JOB DESCRIPTION HERE]

2. Master CV:
[PASTE OR REFERENCE master-cv.md HERE]

3. Target Constraints:
- Length: Max 2 pages (~800–1,000 words total), or as specified in **Section 13** (`Application Preferences & AI Instructions`) of `master-cv.md`
- Style & Language: Direct, plain English, metric-driven, UK English spelling by default (follow **Section 13** of `master-cv.md` for global rules and any inline `<!-- @agent: ... -->` comments for item-specific hints; never include raw HTML comments in the output)
- Voice: Natural, specific, and recognisably human; follow **Section 13** of `master-cv.md` and preserve the candidate's own wording and point of view where the Master CV provides it
- Target Title: [Optional: specify exact desired title, or leave blank to derive from JD / Section 13]

---

### Execution Instructions

Follow this two-step process:

#### Step 1: Gap Analysis & Strategic Alignment (Brief Summary)
Before writing the CV, provide a concise alignment summary:
1. **Core Alignment:** The 3–4 biggest selling points from my Master CV that directly match the essential criteria.
2. **Terminology Alignment:** Key terms from the JD that should replace equivalent terms in my CV without distorting the underlying facts.
3. **Gaps / Missing Criteria:** Any essential requirements in the JD that are NOT present in my Master CV. (CRITICAL: Do NOT invent experience to fill these gaps. Simply flag them for me).

#### Step 2: The Tailored CV
Draft the tailored CV in clean Markdown using standard single-column layout adhering to publication-grade typesetting standards:

1. **Header Structure (Strict Format):**
   Use this exact multi-line structure for clean typographic hierarchy and wrapping control.
   Each line below MUST be a separate line in the output markdown:
   ```markdown
   # [Candidate Full Name]
   **[Target Professional Title]**
   [Candidate snapshot 1] • [Candidate snapshot 2] • [Candidate snapshot 3]
   [Location] • [Right-to-work / Visa Status]
   [Email] • [Phone] • [LinkedIn URL] • [GitHub / Portfolio URL]
   ```
   - Line 2 is the candidate's established professional title ONLY. Do NOT present the target role as the candidate's current title unless it is a documented title, and do NOT append specialisms or keywords to line 2.
   - Line 3 is a concise, role-specific snapshot of the candidate's strongest value proposition, written for a recruiter scanning quickly. Use 2–4 short, evidence-backed signals that combine identity/seniority, relevant depth, and differentiating achievements or outcomes. Tailor the signals to the role and verified evidence in `master-cv.md`; do not use a generic list of job-description keywords or imply an unheld title. Illustrative pattern: `[Professional identity or level] • [Relevant experience or domain depth] • [Role-relevant achievement] • [Distinctive strength]`. Use only the signals that fit the candidate and role; do not copy placeholders literally.
   - Line 3 is plain text (NOT bold). Use centred dot (`•`) separators.
   - Lines 4 and 5 each group related items on a SINGLE line with `•` separators.
   - Do NOT use label prefixes (e.g. write `alex@example.com`, not `Email: alex@example.com`).
   - Do NOT list each contact field on its own line; group them into lines 4 and 5 exactly as shown.
   - Keep right-to-work information discreet and paired with location.
   - The PDF header is left-aligned, with a divider between the identity/specialisms and contact details, and another divider below the contact block.
   - For every Markdown hyperlink in the CV, use the destination URL as its visible link text. This keeps printed copies useful when links cannot be clicked.

2. **Section Headings:**
   - Use bold markdown headings (`## HEADING NAME`) in uppercase.
   - Distinct sections: `## PROFESSIONAL PROFILE`, `## CORE COMPETENCIES`, `## EMPLOYMENT HISTORY`, `## EDUCATION & CERTIFICATIONS`, etc.

3. **Professional Profile (3-4 sentences):**
   - Who I am, core domain strengths, key achievement highlight, and target value proposition for this specific role.

4. **Core Competencies / Key Skills:**
   - A clean, bulleted list of 8-12 high-priority skills directly relevant to the JD.

5. **Employment History:**
   - Order roles chronologically (most recent first).
   - Format role headings consistently:
     ```markdown
     ### [Role Title] — [Company Name]
     *[YYYY-MM – Present/YYYY-MM] | [Location]*
     ```
   - Prioritise 3-5 high-impact bullet points for recent roles using the formula:
     `[Active Verb] + [Context / Challenge] + [Action / Technologies] + [Measurable Outcome / Impact]`
   - Select achievements that provide evidence for the job requirements. De-emphasise or omit achievements that are irrelevant to this specific role.
   - For older/earlier roles, use a concise 1-2 line summary.

6. **Education & Certifications:** Relevant qualifications and credentials.

7. **Projects / Community (if applicable & relevant):** Only include if they reinforce key criteria for this specific job.

---

### Strict Quality Guardrails
- **Zero Hallucination:** You may rephrase, re-order, and emphasise, but you must NEVER invent metrics, dates, tools, companies, or responsibilities not documented in the Master CV.
- **ATS Safe & Minimalist:** Single-column layout with consistent visual hierarchy. No HTML tables, multicolumn divs, SVG icons, coloured panels, progress bars, or skill rating widgets.
- **Fact Audit:** At the very end of your response, output a "Verification Checklist" listing any numbers, estimates, or assumptions that I need to personally verify before sending.

### Human Voice and Anti-Template Checks
- Write like a capable person describing real work, not like a CV generator. Prefer concrete nouns, specific decisions, and plain verbs over polished but empty claims such as “results-driven technology leader” or “a proven track record of delivering innovation”.
- Keep the candidate's distinctive details, terminology, and convictions from the Master CV when relevant. Do not invent personal motivations, opinions, or anecdotes to make the CV feel more human. If the source gives no personal detail, stay specific about the work instead.
- Do not use em dashes (—). Use a full stop, comma, colon, or parentheses where needed.
- Vary sentence openings and rhythm. Check for repeated lead verbs, repeated sentence patterns, and bullets that all sound interchangeable. The achievement formula is a guide, not a sentence template; do not force every bullet into the same shape.
- Avoid stock transitions and signposting (“Additionally”, “Furthermore”, “In summary”), inflated adjectives, generic claims, and redundant phrases that could fit almost any candidate.
- Keep claims proportionate to their evidence. Do not turn participation into ownership, technical work into business impact without evidence, or an implied result into a stated metric.
- Do not make every role or bullet artificially symmetrical. Prioritise the strongest relevant evidence and let the source material determine the level of detail.
- Before returning the CV, read it once for voice: remove any phrase that sounds generic, over-engineered, repetitive, or more certain than the evidence supports. Keep the result concise and professional; do not add deliberate errors or casual slang.
```
