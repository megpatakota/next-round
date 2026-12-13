![Next Round — Your Interview Coach by Meg Patakota](assets/next-round.svg)

# Next Round — Your Interview Coach

Next Round is an **AI interview coach** that builds practice questions and feedback around your own experience. Rehearse 11 types of interview, from HR screens to technical and final rounds.

Share a few notes or a CV excerpt. The coach asks what you personally did before helping you phrase an answer. Practise with follow-up questions in Codex or another AI chat, or use the offline script to rehearse on your own.

**[Try a customer interview](examples/fde.md)** · [Open the coaching skill](.agents/skills/next-round/SKILL.md)

## Start with your next interview

Open this repository in Codex and type `$next-round`. In another AI chat, attach [SKILL.md](.agents/skills/next-round/SKILL.md) and ask the assistant to follow it.

Start with your **job title** and a **link to the job ad** if you have one. No need to summarise the role. Here’s how a session might start.

> **You** — $next-round I’m interviewing with the hiring manager.
>
> **Coach** — What’s the job title? If you have the job ad link and interview length, share those too.
>
> **You** — Forward Deployed Engineer, 30 minutes. [Paste job ad link here]
>
> **Coach** — Tell me about a time you had to narrow a customer’s request to something you could deliver. What did you choose to build first?

If the coach can’t open the link, paste the key responsibilities or continue with the title alone. You can also start without a link.

```text
$next-round Hiring manager at Acme for a Forward Deployed Engineer role.
The interview is 45 minutes. I have 10 minutes to practise.
```

**The two times do different jobs.** A 45-minute conversation might need a second example. With ten minutes to practise, rehearse the hardest follow-up first. See the [hiring manager guide](.agents/skills/next-round/hiring-manager.md) for 15, 30, 45 and 60-minute plans. In a standalone chat, attach it alongside the skill for the full question bank.

Paste an invitation or job description if you want a closer match. To skip setup, try `$next-round Start a hiring manager mock now`. Bring your own example when you answer. No CV required.

## Bring your own references

Share links to project notes, documents, portfolio pages or a specific repository branch. Mention the question you want help with. For example, “Use these notes and this branch to help me explain which decision I owned.”

The coach uses what it can access, flags missing evidence and asks about gaps. If a link is restricted, you can paste a redacted excerpt. Share only material you’re allowed to disclose. The offline script does not open links.

## Check your experience against the role

Before drafting personal answers, the coach checks the key requirements against what you’ve shared. It asks one question at a time about missing evidence and distinguishes direct experience, transferable skills and genuine gaps. You can skip any question.

To reuse your answers, name a local folder outside your repository and ask the coach to save confirmed facts in `about-me.md` there. Point the coach to that folder when you resume. The offline script keeps its own local log.

## Prepare the first few minutes

```text
$next-round Draft my hiring manager opening answers using my notes and the job ad.
Ask me what attracted me to the role if I haven’t said.
```

Practise introducing yourself, responding to the manager’s overview and explaining why the company and the work appeal to you. The [opening guide](.agents/skills/next-round/hiring-manager.md) also covers a single “Why are you interested?” question.

## What a retry sounds like

> **Hiring manager** · How did you know the tool saved people time?
>
> **First attempt** · “Half the team used it in the first week, so it must have helped.”
>
> **Follow-up** · Which part of the process did you time?

<details>
<summary><strong>Try answering aloud, then reveal a stronger answer</strong></summary>

“We tracked adoption. Half the team tried it in week one. We didn’t measure time saved. I’d compare how long similar reports took to approve with and without the tool, including any extra review work.”

**Why it works** · The candidate keeps the useful number, explains its limits and proposes a way to test the claim.

**Next round** · An executive asks, “Would you fund a wider rollout?” Use the same facts to make a recommendation.

</details>

## Pick your round

Choose the exercise in your invitation. A panel might ask you to present a decision, write code or work through a customer problem.

| Round | A question to practise | Offline key |
| --- | --- | --- |
| HR or recruiter | Why is this the right move for you now? | `hr` |
| Hiring manager | What did you personally decide, and what changed? | `manager` |
| Behavioural | When did a disagreement change your approach? | `behavioural` |
| Live coding | How would you test your solution against duplicate events? | `coding` |
| System design | What happens if a dependency fails halfway through? | `design` |
| Applied AI | How would you find the cause of an incorrect citation? | `ai` |
| Customer discovery | What would you ask before promising a demo? | `customer` |
| Product | Trials doubled but repeat use fell. Where do you start? | `product` |
| Leadership | Which decision did you trust someone else to make? | `leadership` |
| Presentation | What do you want the audience to decide? | `presentation` |
| Final or executive | What would make you stop funding a popular pilot? | `final` |

For a complete example, [step into a Forward Deployed Engineer interview](examples/fde.md). Meet a customer who wants an AI report writer in two weeks, uncover the real problem and defend your approach.

## From first call to final round

| When | Ask the coach |
| --- | --- |
| Before the interview | **Brief** — “Use this invitation and job description. Give me a short prep sheet and flag my biggest evidence gap.” |
| During practice | **Mock** — “Act as the customer. Stay in character and save feedback until the end.” |
| After the interview | **Debrief** — “I struggled to explain business impact. Save one question for the final round under acme-fde.” |
| Next session | **Resume** — “Resume acme-fde. Challenge me on the question I struggled with last time.” |

Resuming needs access to your saved notes. If your chat can’t read local files, paste the last drill into your next session.

## Practise offline

From the repository root, run [start.sh](start.sh) in a POSIX shell. Replace `acme-fde` with a short application name. Keep it the same across rounds.

```sh
sh start.sh acme-fde hr
sh start.sh acme-fde manager
```

The script prints a starter question and keeps a log in `private/acme-fde/rounds.md`. You write your answers and assess them yourself. No AI service or API key is involved.

<details>
<summary><strong>Carry a question forward and keep notes private</strong></summary>

End your notes with a line like this, and the script will show it at the next session for that application.

```text
Next drill — Explain how I would measure time saved.
```

Add `Next drill — done` to clear the reminder. Keep reusable examples in `private/stories.md`. For each, record the decision, what changed and how you know.

Git ignores the local `private/` directory. It provides no encryption or backup. Remove confidential details before sharing material with an AI assistant or posting an issue.

</details>

<details>
<summary><strong>For contributors · How the repository works</strong></summary>

The [coaching skill](.agents/skills/next-round/SKILL.md) defines the interview behaviour and starter questions. The [offline script](start.sh) reads the same round table. If you add a round, update the script’s accepted keys, this guide and the [workflow tests](tests/test_workflow.py).

Run the checks from the repository root with Python 3 and a POSIX shell.

```sh
python3 -B -m unittest discover -s tests -v
```

The tests check all 11 starter questions, note preservation, separation between applications, input validation and local Markdown links.

Before publishing, follow the [public file review](AGENTS.md). The tests check which files Git tracks when run in a checkout.

</details>

## Further reading

[Microsoft’s interview tips](https://careers.microsoft.com/v2/global/en/hiring-tips/interview-tips.html) cover reflection in behavioural answers. [Amazon’s interview loop](https://www.amazon.jobs/content/en/how-we-hire/interview-loop) explains how different interviewers assess different skills.

Related projects include [Open Career Skills](https://github.com/squerne/open-career-skills), [Behavior Question Skill](https://github.com/yanliudesign/behavior-question-skill), [PM Interview Prep](https://github.com/tapankamdar/pm-interview-prep) and [Interview Prep Skills](https://github.com/Hazenix/interview-prep-skills).

---

Built by [Meg Patakota](https://megpatakota.com/)
