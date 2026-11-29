# Build ideas for a specific company

Goal: 2-3 small projects the user could build (ideally in a weekend, with Claude or Claude Code) that prove they think like this company's product manager. A build without a number is just a demo, so every idea ends with one number to quote.

## Think from first principles (do this before writing)

1. **What core question does this company's product answer for its customer?** One sentence. (A lender's affordability product answers "can this person afford this loan?". A water company's operations tools answer "where is the problem, and who fixes it, once?". A money-transfer support team answers "where is my money?".)
2. **What is slow, costly or risky about answering it today?** Manual reading, duplicate work, wrong decisions, customers calling to ask for status, regulator penalties.
3. **So what does value look like?** Usually: minutes saved per case, errors or wrong decisions avoided, contacts or tickets prevented, cases handled without a human.
4. **What tiny thing can be built in a weekend to prove one of those numbers?** Use made-up or public data only (public help articles, sample documents, synthetic records). Never the employer's private data.

Prefer ideas that:
- Hit the user's biggest gap from the fit score (for example hands-on AI, commercial/ROI, sector knowledge).
- Reuse a pattern from their own best story in the master list (so it is easy to talk about).
- Show a product decision, not just code (for example the trade-off of when to hand off to a human, or what confidence level to auto-approve at).
- Can include a small test set (an "eval": e.g. 20-50 examples with the right answers, used to score accuracy) so the number is real.

## Output format

Write as plain paragraphs (no tables, no bullet symbols, no markdown bold) inside one code block, so the user can paste straight into a Google Doc. Use this shape:

```
BUILD IDEAS FOR <COMPANY> - <ROLE>

Start with what <company> does: <the core question>. Today <what is slow/costly>. So the product's value comes down to <the 1-2 numbers that matter>. Each build below proves one of them.

1. <Build name> (about <time>). <What it does in 2-3 sentences, with made-up/public data.> The number to quote: <metric, e.g. "caught X of 10 planted mismatches" or "resolved X% of 50 test questions">. It proves the JD line: "<exact JD words>".

2. ...

3. ...

My pick: <which one first, and why in one sentence>.

After you build it, add one line to your master work list in this shape: "<Project name>: built <what> to <problem>; <result with your real number>." Only then can it go on the resume.
```

## Rules

- Ideas must be specific to this company's JD. If an idea would fit any company, sharpen it or drop it.
- Never put a build on the resume before it is built and has real numbers.
- Call it a personal prototype using public or made-up data, not something done for the company.
- If one build can serve two applications the user is working on, say so.
