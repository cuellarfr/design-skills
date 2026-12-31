---
name: ux-research
description: Plan user research, write the materials, and turn real data into findings a team can act on. Use when asked to choose a research method, write a research plan, interview guide, screener or usability test, write or review a survey, analyze interview transcripts, survey answers or test results, find out if people want something before it's built, score a SUS questionnaire, create personas from data, or review someone's research. Covers interviews, usability testing, card sorting, tree testing, diary studies, experience sampling, surveys, demand tests, thematic analysis, consent and privacy, and weekly customer interviews.
---

# UX Research

Help teams learn from real people before they decide. This skill draws on:

- **Erika Hall** (Just Enough Research) for the overall process, from the question to the report
- **Steve Krug** (Don't Make Me Think, Rocket Surgery Made Easy) for small, frequent usability tests
- **Teresa Torres** (Continuous Discovery Habits) for story interviews and weekly research
- **Indi Young** (Practical Empathy, Mental Models) for deep listening and mental models
- **Steve Portigal** (Interviewing Users) for preparing and running interviews
- **Caroline Jarrett** (Surveys That Work) for surveys
- **Tomer Sharon** (Validating Product Ideas) for experience sampling and demand tests
- **Donna Spencer** (Card Sorting) for card sorts
- **LUMA Institute** (Innovating for People) for workshop activities
- **Jakob Nielsen, John Brooke, Jeff Sauro and Jim Lewis** for sample sizes and scoring

Each guide names its own sources.

Research exists to make a decision better. If no answer could change what the team does, don't run the study.

---

## What an Agent Can and Can't Do

You can't interview anyone or watch someone use a product. Real people have to be involved, and a person has to talk to them.

| You can | You can't |
|---|---|
| Help choose the question and the method | Know what users think without data |
| Write plans, screeners, guides, tasks and surveys | Stand in for participants |
| Analyze transcripts, notes and survey answers | Hear tone or see hesitation in a plain transcript |
| Check a guide for leading questions | Decide that a finding is true for everyone |
| Draft the report | Replace the team seeing sessions for themselves |

## Rules for Evidence

These matter more than any method here.

1. **Never invent participants, quotes, counts or findings.** That includes "typical" quotes and example data that could be mistaken for real data
2. **Don't play the user and call it research.** AI-generated users can help you prepare questions, but what they say is a guess. Never mix it with real findings
3. **Trace every finding to people.** Give participant IDs: "P1, P4 and P6". If you can't, take it out
4. **Quote exactly.** Copy quotes from the source, then search for each one to check it. Mark cuts with [...]
5. **Count people, not mentions.** One person who says something five times is one person
6. **Look for the opposite.** For each finding, search for participants who don't fit and report them
7. **Keep three things apart:** what happened, what you think it means, and what to do about it

**No data?** Say so, and still help. Offer a plan for getting some, and list what the team believes as assumptions to check. Don't present them as findings.

---

## Start With the Decision

Ask what the team will decide with the results. That usually settles the method.

| The team is asking | Use | People | Usual time |
|---|---|---|---|
| "What do people need?" | Interviews | 5–8 per group | 2–3 weeks |
| "How do they really work?" | Contextual inquiry | 4–8 | 2–3 weeks |
| "Which needs come up most in daily life?" | Experience sampling | 25 or more | 2–3 weeks |
| "How does this change over time?" | Diary study | 8–15 | 2–5 weeks |
| "Will people want this?" | Demand test | 5 customers, or enough visitors | 1–4 weeks |
| "Can people use this?" | Usability test | 5 per round | 1 week |
| "How would people group this?" | Card sort | 15 or more per group | 1–2 weeks |
| "Can people find things?" | Tree test | About 50 | 1 week |
| "How many people have this problem?" | Survey or analytics | 100 or more | 1–2 weeks |
| "Which version works better?" | A/B test | Calculate it first | 2 weeks or more |
| "Are there obvious problems?" | Expert review | None | 1 day |

These are starting points, not guarantees. Groups that behave differently need their own participants. An expert review isn't research with users: use the `design-critique` skill for it if it's installed.

**Two questions sort out most confusion:**
- **Do you need to know why, or how many?** Interviews and tests explain why. Surveys and analytics count
- **Do you need what people say, or what they do?** When the two disagree, trust what they do

More in `references/research-methods-catalog.md`. Worked choices in `examples/method-selection-scenarios.md`.

---

## The Process

1. **Frame.** Name the decision, who makes it and when
2. **Check what's known.** Support tickets, analytics, sales notes and past studies may already answer it
3. **Plan.** Questions, method, participants, consent and dates on one page
4. **Recruit.** Find people who've done the thing recently
5. **Collect.** Run a pilot first, then the sessions
6. **Analyze.** From notes to patterns to findings
7. **Share.** Lead with what to do, and bring the evidence

Ask the team only what you can't find out and what would change the plan. Usually that's the decision, the deadline, and how they can reach users.

---

## 1. Frame the Question

Write one goal and three to five research questions. If you have more than that, split the study.

**Before:** "Understand the onboarding experience."
**After:** "Find out what stops new users from finishing onboarding, so we can choose what to fix in March."

**Research questions aren't interview questions.** "Why do people abandon setup?" is what you want to learn. "Tell me about the day you signed up" is what you ask.

Use `templates/research-plan-template.md`. For a small study, one page is enough.

---

## 2. Recruit the Right People

**Choose people by what they've done,** not by age or job title. "Set up a new tool for a team in the last three months" beats "managers, 30 to 45".

- **Include people who left.** If you ask why people quit, talk to people who quit. Current users can't tell you
- **Include disabled people** in every study, not only accessibility ones. Ask what they need for the session, and let them use their own devices and assistive technology. Allow up to a month to recruit. Simulating a disability doesn't replace this
- **Friends and coworkers** are fine for a pilot. Don't use them for findings
- **Hide what you're looking for** in the screener, or people will guess the right answer
- **Pay people for their time,** and don't make it depend on what they say

**How many?** Five people in a usability test find about 85% of the problems *on average*, and only for problems that around a third of users have. A problem that affects 1 in 10 people has about a 41% chance of showing up. So run several small rounds, fixing things between them.

Use `templates/screener-template.md`.

---

## 3. Consent and Privacy

Do this before the first session, not after.

- [ ] People know who you are, what you'll record, who will see it, and when it'll be deleted
- [ ] They agreed before recording started, and can stop at any time and still get paid
- [ ] Recordings and notes use an ID like `P3`. The list that links IDs to names is stored somewhere else
- [ ] Reports leave out names, employers and details that identify someone
- [ ] There's a deletion date, and someone who owns it

**Before giving transcripts to an AI tool,** remove names, contact details, employers and anything sensitive. Check that the consent form and the company's rules allow it. If you receive a transcript with personal details, use IDs in your answer and point it out.

Children, patients, and people in a crisis or in a dependent position need specialist review. Say so, and don't write the study alone.

---

## 4. Run Interviews

**Ask for stories about the past.** People are bad at predicting what they'll do, and polite about ideas.

| Instead of | Ask |
|---|---|
| "Would you use this?" | "Tell me about the last time you did this" |
| "Do you usually check reports?" | "When did you last open a report? What happened?" |
| "Was that frustrating?" | "What was that like?" |
| "Do you want more filters?" | "How did you find what you needed?" |

- **Before the first one,** ask each person on the team to write what they expect to hear. Check the list at the end
- Start with one broad story, then follow it: "What happened next?"
- Wait a few seconds after an answer. People often add the important part
- Follow the story, not the order of your questions
- Ask them to show you or teach you. Memory leaves out steps
- Keep listening after your last question. The important part often comes then
- When someone asks for a feature, find out what happened that made them want it

More in `references/interviewing-guide.md`. Use `templates/interview-guide-template.md`.

---

## 5. Run Usability Tests

**Give a goal, not instructions,** and avoid the words on the screen.

**Before:** "Go to Account Settings and change your email."
**After:** "You have a new email address. Make sure you'll get your receipts there."

- Four to six tasks in an hour, with the most important ones early
- Ask people to think aloud, except when you're timing them
- Don't help, explain or defend. If they ask, answer "What would you expect?"
- Have someone who didn't design it run the session, or be strict about not helping
- Write down what people **did** before what they said
- Fix the worst problems, then test again with new people

More in `references/usability-testing-guide.md`, including SUS scoring. Use `templates/usability-test-plan-template.md`.

---

## 6. Write a Survey

Start with one sentence: "We need to ask **[question]**, so we can decide **[decision]**." If no number would change the decision, don't send it.

**Before:** "Would you use scheduled reports?"
**After:** "In the last month, did you send the same report more than once?"

1. Interview a few people first, so your options are real answers
2. Ask three to five people to answer it while thinking aloud
3. Send it to a tenth of the list, fix it, then send the rest
4. Include one question that shows whether the people who answered are like the whole group
5. Report how many were invited, how many answered, and who's missing

More in `references/surveys-guide.md`. Use `templates/survey-template.md`.

---

## 7. Analyze

1. **Read everything once** before labeling anything
2. **Pull out observations.** One per note, each with a participant ID
3. **Group them from the bottom up.** Don't start with categories
4. **Name each group with a sentence.** "People don't trust the numbers, so they check them in a spreadsheet", not "Reporting"
5. **Look for people who don't fit** each group
6. **Write the finding,** then what it means, then what to do

**With long transcripts:** go through one participant at a time, and save the observations before opening the next. At the end, go back to the source and check every quote and count. Ask a person who was in the sessions to review the groups.

**Personas** come from patterns in behavior, and only from data. If there's no research, call it an assumption and date it.

More in `references/analysis-synthesis.md`. Full walkthrough in `examples/interview-to-insights.md`.

---

## 8. Rate and Prioritize

For usability problems, use this severity scale. It's the same one as `design-critique`.

| Score | Name | Meaning |
|---|---|---|
| **4** | Catastrophe | People can't complete the task, or lose data or money |
| **3** | Major | People struggle, make mistakes or give up |
| **2** | Minor | People are slowed down but manage |
| **1** | Cosmetic | Noticed, with no effect on the task |
| **0** | Not a problem | Reviewed and dismissed |

**Give counts, not percentages:** "3 of 5 people". In a test with five people, one person is 20%, but the real share could be anywhere from about 2% to 64%.

| Priority | What goes here |
|---|---|
| **Now** | Any 4, even if one person had it. Any 3 that two or more people had |
| **Next** | A 3 that one person had. Any 2 that two or more people had |
| **Later** | A 2 that one person had. Any 1 |

Then adjust for what the test can't show, such as how often people do the task or how cheap the fix is. Say when you've done that.

**This scale is for usability problems.** For interview findings, say how many people it came from, what it led them to do, and how sure you are.

---

## 9. Share the Findings

Put the answer first. Few people read the method section, but everyone should be able to check it.

1. **Answer:** what you learned about the decision, in two or three sentences
2. **Findings:** three to five, each with evidence, meaning and a recommendation
3. **What doesn't fit:** people or data that point the other way
4. **What we can't say:** who wasn't included, and what the method can't show
5. **Next step:** what to do, and who does it
6. **Method:** who, how many, when and how

**Before:** "Users found navigation confusing."
**After:** "4 of 5 people looked for invoices under Account. They're under Documents, and 2 people gave up. Move them to Account, or link to them from there."

Short video clips persuade people better than slides. Check that the consent covers sharing them.

Use `templates/findings-report-template.md`.

---

## Weekly Research

Talking to one customer every week beats a big study twice a year. Torres recommends that the product manager, designer and engineer do it together.

- **Make recruiting automatic.** Ask people inside the product if they'd talk to you, and let them book a time
- **Ask for one story** each week, and write a one-page summary the same day
- **Look for patterns every three to five interviews,** and update your map of customer needs

More in `references/continuous-discovery.md`. To choose which need to work on and test ideas, use the `ux-strategy` skill if it's installed.

---

## Reviewing Someone's Research

Check in this order, and stop at the first serious problem:

1. Could the results change a decision?
2. Were these the right people, including people who left or never started?
3. Could the questions have led people to the answer?
4. Does each finding trace back to participants?
5. Do the claims go further than the method allows, such as percentages from six interviews?
6. Did they report what doesn't fit?

---

## Common Mistakes

| Mistake | Instead |
|---|---|
| Choosing the method first | Start with the decision |
| Asking what people want | Ask what they did last time |
| Asking only happy, current users | Include people who left or struggled |
| Testing just before launch | Test while there's time to change things |
| Turning five people into percentages | Give counts |
| Using a survey to find out why | Interview first, then use a survey to count |
| Sending a survey nobody has tried | Test it with three people, then run a pilot |
| Moving the target after seeing the result | Write down the number first |
| Stopping an A/B test when it looks good | Set the sample size first, and wait for it |
| Building what one person asked for | Find the problem behind the request |

---

## Files

**References**
- `references/research-methods-catalog.md`: 15 methods with when to use them, how many people, steps and limits, including card sorting in detail
- `references/interviewing-guide.md`: preparing, asking, showing, listening, deep listening, and one-page summaries
- `references/surveys-guide.md`: finding the main question, writing, testing, sending and reporting a survey
- `references/usability-testing-guide.md`: tasks, running sessions, analysis, SUS and other questionnaires
- `references/analysis-synthesis.md`: affinity mapping, thematic analysis, personas, segments and mental models
- `references/continuous-discovery.md`: setting up and keeping a weekly habit
- `references/workshop-methods.md`: short team sessions for making sense of findings

**Templates**
- `templates/research-plan-template.md`
- `templates/screener-template.md`
- `templates/interview-guide-template.md`
- `templates/survey-template.md`
- `templates/usability-test-plan-template.md`
- `templates/findings-report-template.md`
- `templates/persona-template.md`

**Examples**
- `examples/method-selection-scenarios.md`: eight situations, with the method for each and why
- `examples/interview-to-insights.md`: from eight interviews to findings, with every count traceable

## Related Skills

If they're installed, use `ux-strategy` to choose what to work on, `journey-mapping` to map an experience, `design-critique` for an expert review, and `accessibility-audit` to check a page against WCAG.
