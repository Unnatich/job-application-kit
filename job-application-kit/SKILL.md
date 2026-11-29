---
name: job-application-kit
description: This skill should be used when a job seeker pastes or links a job ad (job description, JD) and wants help applying - an honest fit score with interview odds, a one-page resume tailored to that JD, a "Why this version is better" comparison, company-specific build ideas to stand out, and a pre-apply checklist. Triggers on phrases like "here is a JD", "tailor my resume", "should I apply", "how well do I fit this role", "what should I build for this company".
---

# Job Application Kit

Turn one job ad into a complete, honest application kit for the person using this skill (address them as "you" in everything you write).

The kit has 5 parts, always in this order:
1. Fit score and interview odds
2. One-page tailored resume
3. "Why this version is better" (kept separate from the resume)
4. 2-3 build ideas for this company
5. Pre-apply checklist

Write in simple, plain English. Short sentences. Explain any jargon or acronym the first time it appears (for example "ATS (applicant tracking system, the software that scans resumes before a human sees them)").

## The one rule above all others: never invent work

Every resume bullet must come from the user's **master work list** (their source of truth). Do not add projects, tools, numbers, titles or results they have not written down. If the JD wants something they lack (for example hands-on AI work), say so as a risk and suggest a build idea - do not write it into the resume. If unsure whether something is true, ask.

## Step 0: Find the master work list

Look, in this order, for:
1. A file the user attached or has in their Claude Project named like "master work list", "work done", "career notes".
2. `references/master-work-list.md` inside this skill, if it has been filled in (it ships as an empty template).

If only the empty template exists, stop. Show them `references/master-work-list.md`, explain in two lines why it matters (every bullet will come from it, so nothing invented ends up on the resume), and ask them to fill it in or paste their notes and old resumes so it can be built together.

Also check the master list for **number conflicts**: the same result written with different numbers in different places (for example "24%" in notes but "34%" on an old resume). Never pick one silently. Mark it `[CONFIRM: 24% or 34%?]` and list it in the checklist. A wrong number found in an interview damages trust in every other number.

## Step 1: Read the JD and clarify (one message)

Read the full JD. Pull out: job title and level, company and team, must-have skills, nice-to-haves, the core problem the team owns, and any extra asks (supporting statement, cover letter, right to work, location).

Before writing anything, ask **up to 3 short questions in one message**, only where the answer changes the kit. Good questions:
- "The JD asks for X. Have you done anything like that? If yes, roughly what?"
- "Your list has two numbers for Y. Which is right?"
- "Do you want this as a .docx file, or text to paste into Google Docs?"

Skip questions if the user says "just do it", and use clear `[CONFIRM]` placeholders instead.

## Step 2: Fit score and interview odds

Follow `references/fit-scoring.md`. Output:
- A table: each JD requirement -> the evidence from the master list -> Full / Partial / Missing.
- **Match %** (share of requirements met) and **interview odds %** as a range (for example "45-55%"), plus how confident the estimate is.
- **2-4 risks**, each with what to do about it. Always check the seniority/title risks in the reference file (bank grades like "VP", "Product Owner" titles reading junior, missing senior-stakeholder proof, sector gaps).
- **Biggest lever**: the one thing that would raise the odds most.

Be honest. If the fit is weak, say so and say why. Do not inflate odds to be kind.

## Step 3: One-page tailored resume

Follow `references/resume-rules.md` for structure, bullet style and layout. The short version:
- One page. ~4 bullets for the 2 most recent roles, 1-2 for older ones. Merge roles at the same company. 2-line summary, 2-line skills, education + certifications in 2 lines.
- Every bullet keeps **problem -> what you did -> result**. To make room, cut weaker bullets or older roles. **Never strip the "how".**
- Tailor by **choosing and ordering** bullets from the master list, and by using the JD's own words where they truthfully describe the same work. Not by adding new claims.
- Summary: 2-3 numbers maximum, the ones that match this JD.
- Layout: ~10pt Calibri (or similar), ~1.3cm margins, small bold headings, tight spacing.

**Check it actually fits one page.** If code execution is available, run `scripts/build_resume_docx.py` (see the script's header for the input format); it builds the .docx and reports the page count when LibreOffice is available. If the page count cannot be checked, say so and give your confidence as a %, and tell the user to export to PDF and look. If it spills over, cut the weakest bullet and check again.

## Step 4: "Why this version is better" (separate section)

Follow `references/comparison-rules.md`. This is a separate section, tab or file, **never on the resume page**. It quotes the old line and the new line **word for word**, one row per changed bullet, with one line on why the new one is stronger for this JD.

**After every edit to the resume, re-sync this section.** Re-copy every "new line" from the resume as it stands now and check each one matches exactly. Stale or paraphrased quotes are the most common mistake here.

## Step 5: Build ideas for this company

Follow `references/build-ideas.md`. Give 2-3 new ideas specific to this company's JD, worked out from first principles: what core question does their product answer, what is slow or costly about it today, and what small thing could be built in a weekend to prove the point. Each idea names one number to quote and the JD line it proves. Write them as plain paragraphs (no tables, no markdown symbols) inside one code block, so they can be pasted straight into a Google Doc.

## Step 6: Pre-apply checklist

Use `references/pre-apply-checklist.md`. Fill in the items for this JD (open `[CONFIRM]` flags, page check, extra documents the JD asks for) and leave it as a tick list.

## Output format

- If the user wants files and code execution is available: resume as `.docx` (and PDF if possible), comparison as a separate `.docx` or `.md`, everything else in the chat.
- Otherwise: put the resume, the comparison and the build ideas each in its own clearly separated block, so the resume can be copied alone.
- Name files like `Resume - <Company> - <Role>.docx`.

## When the user pushes back

If they say "this is 2 pages", "we lost the depth", or "this line isn't in the resume": acknowledge in one line, fix it, re-check the one-page fit, and re-sync the comparison section. No long apologies.
