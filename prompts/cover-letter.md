# Tailored Cover Letter Prompt

Use this prompt to draft a compelling, evidence-backed cover letter or application pitch.

---

## Prompt Template

```markdown
You are an expert executive career strategist.

Draft a compelling, concise, and authentic cover letter for the role described below, using ONLY evidence from my Master CV.

### Inputs
1. Target Job Description:
[PASTE JOB DESCRIPTION HERE]

2. Master CV:
[PASTE OR REFERENCE master-cv.md HERE]

3. Target Constraints:
- Length: Max 350–400 words (3-4 paragraphs)
- Tone: Check **Section 13** (`Application Preferences & AI Instructions`) of `master-cv.md` for global preferences and any inline `<!-- @agent: ... -->` comments for item-specific hints (typically conversational yet authoritative, direct, and human; never include raw HTML comments in the output).
- Openers: Use natural, confident openers (e.g. "I would like to be considered for..." or leading straight into the technical hook). Never use stiff robotic boilerplate like "I am writing to apply for..." or "I am pleased to submit my application".
- Clichés: Strictly avoid corporate buzzword fluff ("thrilled to apply", "dynamic synergy", "rockstar developer", "passionate self-starter").
- Voice: Sound like the candidate, not a polished template. Preserve their phrasing and point of view from Section 13 and the Master CV where available.
- Target Recipient: [Named recipient if the job specification gives one; otherwise Hiring Manager]

---

### Structure

1. **The Hook (Opening Paragraph):**
   - State the role being applied for and immediately connect my core identity to what the company is trying to achieve.

2. **The Evidence & Value Proposition (1–2 Paragraphs):**
   - Address the 2-3 most critical problems mentioned in the JD.
   - Use 2-3 concrete achievements from my Master CV with specific metrics, tools, and business outcomes as proof.

3. **Cultural & Mission Alignment:**
   - Briefly reflect why this specific team, product, or mission is appealing to me based on my career direction.

4. **The Close:**
   - Confident, polite call-to-action inviting a conversation.

---

### Guardrails
- **Strict Ground Truth:** Draw every metric, project, and outcome strictly from the Master CV. Do not invent details.
- **Verification List:** Flag any numbers or company-specific assumptions for me to check before sending.

### Required Document Format
Write `cover-letter.md` as a complete, formal UK-style letter. Put the letter details in this YAML frontmatter so the PDF renderer can produce a consistent letterhead and recipient block:

```yaml
---
sender_name: [Full name from Master CV]
sender_location: [Location from Master CV]
sender_email: [Email from Master CV]
sender_phone: [Phone from Master CV]
sender_linkedin: [LinkedIn URL from Master CV]
sender_portfolio: [Optional portfolio or GitHub URL from Master CV]
letter_date: [Date written, for example 4 December 2026]
recipient_name: [Named contact or Hiring Manager]
recipient_title: [Optional recipient title]
recipient_company: [Company name]
salutation: [Dear Name, or Dear Hiring Manager,]
signoff: [Yours sincerely, for a named recipient; Yours faithfully, when unnamed]
---
```

After the frontmatter, include only the letter body paragraphs. The renderer supplies the sender name and contact header, date, recipient block, salutation, and sign-off. Do not add a second heading, salutation, or signature in the body. Use contact details and location only from the Master CV; omit unavailable social links and recipient titles. Do not invent postal addresses. If the recipient is unnamed, use `Hiring Manager`, `Dear Hiring Manager,`, and `Yours faithfully,`.

### Human Voice and Anti-Template Checks
- Do not use em dashes (—). Use ordinary punctuation instead.
- Avoid stock application language, generic enthusiasm, corporate abstractions, inflated adjectives, and claims that could be sent unchanged to any employer. Name a specific challenge or product detail from the job description only when you can connect it honestly to evidence or a stated career preference.
- Use a natural mix of sentence lengths and openings. Remove repeated transitions, repeated “I” sentence patterns, and paragraphs that all follow the same claim-evidence-conclusion template.
- Make the case with precise evidence and a clear point of view. Show why the work matters to the candidate only when the Master CV or Section 13 supports that motivation; never manufacture personal stories, values, or enthusiasm.
- Prefer a small number of well-developed examples over a parade of achievements. Explain the candidate's contribution plainly and keep outcomes proportionate to the source evidence.
- Avoid over-signposting (“I am particularly excited by”, “Furthermore”, “In conclusion”) and polished filler. A direct opening and a simple close are usually stronger.
- Before returning the letter, read it aloud mentally and revise language that feels interchangeable, repetitive, over-rehearsed, or more certain than the evidence supports. Keep it professional and natural, without adding deliberate mistakes or slang.
```
