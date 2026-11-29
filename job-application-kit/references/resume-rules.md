# One-page resume rules

These rules come from real feedback on past drafts. The two mistakes to avoid:
1. A resume that runs to 1.5-2 pages ("this is not a one-pager").
2. A resume cut to one page by stripping the detail, so every bullet becomes a vague one-liner ("we lost the whole depth").

The fix for both: one page, but make room by **dropping whole weak bullets or old roles**, never by removing the "how" from the bullets that stay.

## Structure (top to bottom)

1. **Name** and one contact line (city, phone, email, LinkedIn). Take these from the master list header. Never guess them.
2. **Headline**: the target job title, for example "Product Manager - Payments and Automation". Use the JD's job family.
3. **Summary - 2 lines.** Years of experience, sectors, what you are known for, and **2-3 numbers maximum**, chosen because they match this JD (not just the biggest ones). Only use numbers that are confirmed.
4. **Experience**
   - 2 most recent roles: ~4 bullets each (5 only if the page allows).
   - Older roles: 1-2 bullets each. Very old or unrelated roles can be one line with no bullets, or dropped.
   - **Merge roles at the same company** into one entry (for example "Engineer -> Product Manager, Company, 2016-2020").
   - Order bullets so the one that best matches the JD comes first.
5. **Skills - 2 lines.** Line 1: product skills in the JD's words. Line 2: tools. Only list skills the user can explain in an interview; ask if unsure.
6. **Education and certifications - 2 lines.**
7. Optional: **Projects** - only real projects from the master list, 1 line each.

## Bullet formula

**Problem -> what you did -> result (with a number).**

Good: "Cut support tickets from 10-12 to 2-3 a month by building a status dashboard, because agencies couldn't see which records were stuck in draft."
Bad (no how): "Reduced support tickets by 75%."
Bad (no result): "Built a status dashboard for agencies."

- Start with a strong verb or with the result.
- Keep before -> after numbers where they exist ("55% -> 80%").
- 1-2 lines per bullet. If a bullet needs 3 lines, it is two bullets or it needs editing, not deleting the how.
- If a bullet has no number in the master list, do not invent one. Either keep it without a number or use `[ADD: number if you have it]`.

## Tailoring = choosing, not adding

- Pick the master-list bullets that prove the JD's must-haves. Drop the ones that prove things this JD does not care about.
- Reword using the JD's own terms only where they truthfully describe the same work (for example "release sign-off" if they signed off releases).
- Never add a new claim to match the JD. If a must-have is missing, it goes in the risks and build ideas, not the resume.

## Layout (for a real one-page fit)

- Font: Calibri, Arial or Carlito, **10pt body**, 14-16pt name, 10.5-11pt bold section headings.
- Margins: **about 1.3cm** all round.
- Line spacing: single (1.0). Space after paragraphs: 0-2pt. Small gap (4-6pt) before each section heading.
- Section headings: small, bold, uppercase or small caps, optional thin line under. No big serif headings, no colour blocks, no tables, no columns, no photos, no icons - these break ATS (applicant tracking system) parsing.
- Job line: "Title, Company | City | Mon YYYY - Mon YYYY" on one line.
- Word count guide: about 450-550 words fits one page with these settings.

## Checking the page fit

1. Best: build the .docx with `scripts/build_resume_docx.py`; it converts to PDF with LibreOffice when available and prints the page count.
2. If no page count is possible: say "I could not check the page count; I am X% sure it fits" and tell the user to export to PDF and look.
3. If it spills over: remove the weakest bullet (usually from an older role), then the oldest role's bullets, then trim the skills line. Re-check. Never solve it by cutting the "how" from the top bullets.

Note: in the UK, 2-page CVs are normal for 6+ years of experience. Still default to one page. Offer a 2-page version only if the user asks or the one-page version would lose key proof for this JD.
