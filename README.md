# Job Application Kit (Claude skill)

**Download the skill:** [job-application-kit.zip](https://github.com/Unnatich/job-application-kit/raw/main/job-application-kit.zip)

---


A "skill" is a set of instructions Claude follows for a specific job. Once installed, you paste a job ad and Claude gives you: your fit score and interview odds, a one-page resume tailored to that job, a "why this version is better" note, 2-3 build ideas for that company, and a pre-apply checklist.

## Before you start: your master work list

The skill only writes resume points from your own list of real work. Open `master-work-list.md` (inside the zip, in the `references` folder) and fill it in, or ask Claude to help you fill it in from your old resumes and notes. Keep it private.

## Option A: claude.ai (website or app)

1. Go to claude.ai and open **Settings** (click your name, bottom left).
2. Go to **Capabilities**. Make sure **Code execution and file creation** is turned on (the skill needs it to make the resume file).
3. In the **Skills** section, click **Upload skill**.
4. Choose the file `job-application-kit.zip`. Do not unzip it first.
5. Turn the skill on if it isn't already.
6. Start a new chat. Attach your filled-in master work list (or put it in a Claude Project), then paste the job ad and say "Use my job application kit for this job".

To update the skill later (for example after filling in the master work list inside the zip), delete the old one in Settings and upload the new zip.

## Option B: Claude Code (in the terminal)

1. Unzip `job-application-kit.zip`. You get a folder called `job-application-kit`.
2. Move that folder into `~/.claude/skills/` (the `.claude` folder in your home folder; create the `skills` folder if it doesn't exist). The final path should be `~/.claude/skills/job-application-kit/SKILL.md`.
3. Put your filled-in master work list at `~/.claude/skills/job-application-kit/references/master-work-list.md`.
4. Start Claude Code and paste the job ad.

## Tips

- One job ad per chat works best.
- If a resume comes out longer than one page, or a line in the "why" note doesn't match the resume, just say so. The skill is told to fix both.
- Before applying, export the resume to PDF and check it is exactly one page.
