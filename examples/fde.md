# Forward Deployed Engineer practice

## One incident, different interviewers

This fictional candidate worked on an **internal** reporting tool. Several templates opened the same application. The candidate changed the usage report to use the submitted template and count each session once per template. Older sessions without a template stayed unassigned. The team could now compare recorded use. Nobody measured time saved.

| Interviewer | Practise saying | Expect a challenge |
| --- | --- | --- |
| Recruiter | “I like being able to talk to the people using a tool and then fix it myself. On one project, our team couldn’t tell which templates people actually used. I changed how we counted that.” | Why this particular customer base? |
| Hiring manager | “I left a gap in the chart. For some older visits, we knew people had opened the app, but we couldn’t tell which template they’d used. I didn’t want us guessing.” | Who needed that chart and what decision changed? |
| Engineer | “I counted each template once per session, when someone submitted it. So if you uploaded three files with the same template in one session, that still counted as one use.” | If one session uses two templates, can you sum those counts to get total sessions? |
| Executive | “We could compare usage. To decide where to invest, I’d also measure review time and errors against the current process.” | When would you stop funding the pilot? |

**Where the evidence ends** — The candidate cannot claim external delivery, time savings or a downstream investment decision from this incident. A real example from a different job may be stronger for those questions.

## Try the handover

**Manager** — “Did this save the team time?”

**First attempt** — “Usage was strong, so I think it did.”

**Probe** — “Which part of the workflow did you time?”

**Retry** — “We didn’t measure time. I fixed which template got credit for a session. I’d compare time to approval on similar reports and check whether rework increased.”

**Next drill —** A sponsor wants a wider rollout. Explain what evidence would justify spending more.

## Customer simulation

Read only the opening line before practising. In a mock, let the candidate discover the details by questioning the sponsor.

> “We need an AI report writer. I’ve promised a demo in two weeks. Can you deliver?”

<details>
<summary>Sponsor facts to reveal when asked</summary>

- **Who uses it?** Consultants draft reports. Reviewers sign them off.
- **Where is the delay?** Reviewers say checking figures in generated drafts takes longer than writing the section themselves.
- **What can we access?** One project team can provide approved PDFs and a reviewer. Other projects are restricted.
- **What counts as progress?** Quicker approval without more unsupported figures reaching sign-off.

If the candidate proposes a pilot, push back once. “I promised the board a whole report. Why are you showing me just one section?”

</details>

<details>
<summary>One possible response after discovery</summary>

“I can show the board a section that a reviewer can actually check. I’d start with the last report that was sent back. We’d time the review and see which figures caused trouble.

In week one I’d build a view that pairs each figure with the right page and source version, using the reviewer’s existing permissions. I’d flag conflicting figures and test that restricted projects stay inaccessible.

In week two I’d compare the current process, the evidence view alone and the view with generated prose on similar sections. I’d show time to approval and any unsupported figures that got through. If prose adds work, I’d keep the evidence view and defer full drafting. Before expansion I’d agree who investigates errors and how to revert.”

</details>

**Engineering follow-up** — A PDF changes and citations point at the wrong page. Trace one broken citation and describe how to preserve existing drafts.

**Handover follow-up** — A second customer uses a different document store. What would you reuse, which assumptions would you retest and who would support it?
