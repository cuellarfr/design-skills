# From Interviews to Findings

How eight interviews become three findings, with every number traceable. TaskFlow, the people and the quotes are all made up for this example. In real work, every line has to come from a real person.

## 1. The Study

**The situation:** TaskFlow is a project tracker. Analytics show that 55% of new users don't finish onboarding. The team will choose what to fix next month.

**The question:** what stops people from finishing?

**First plan:** interview eight people who signed up last month and are using the product.

**What was wrong with it:** those people finished. They can't explain why others left. So the team changed the plan to four who finished and four who left.

| ID | Situation | Finished? |
|---|---|---|
| P1 | Marketing manager, first tool of this kind | Yes, after a break |
| P2 | Team lead, has used similar tools | Yes |
| P3 | Freelance designer, works alone | Yes |
| P4 | Operations coordinator, team of 12 | Yes |
| P5 | Teacher, plans school events | No |
| P6 | Event planner, works alone | No |
| P7 | Freelance translator, works alone | No |
| P8 | Shop owner, two employees | No |

Each person was asked: "Tell me about the day you signed up. Start with what made you look for a tool."

## 2. What They Said

> **P1:** "It asked me Kanban, Scrum or Waterfall. I just wanted a to-do list, so I closed the tab. I came back because my boss wanted us all on it by Friday."

> **P2:** "Setup was easy, I've used tools like this for years. But it took me ages to find where to invite people. My team was waiting for the link."

> **P3:** "It asked for a company name. I don't have one, so I typed my own name and carried on."

> **P4:** "I looked for invites in settings, then in project settings. We had a deadline, so I kept looking."

> **P5:** "I didn't know what Scrum was. I thought, this is for software people, and went back to my spreadsheet."

> **P6:** "Team name, team size, how does your team work. It's just me. And then the Kanban question. I stopped there."

> **P7:** "It wanted me to invite three people before I'd seen anything. I work alone, so I thought it wasn't for me."

> **P8:** "I picked one of the three at random and got a board full of words I didn't know. I never opened it again."

## 3. Observations

One per line, without explanations.

| # | Who | What happened |
|---|---|---|
| 1 | P1 | Closed the tab at the question about methods |
| 2 | P1 | Came back because of the boss's deadline |
| 3 | P2 | Had no trouble with setup |
| 4 | P2 | Took a long time to find how to invite people |
| 5 | P2 | Had a team waiting for the link |
| 6 | P3 | Typed their own name as the company |
| 7 | P4 | Looked for invites in two wrong places |
| 8 | P4 | Kept going because of a deadline |
| 9 | P5 | Didn't know the word "Scrum", and left |
| 10 | P5 | Decided the product was for software people |
| 11 | P6 | Was asked about a team they don't have |
| 12 | P6 | Stopped at the question about methods |
| 13 | P7 | Was asked to invite people, and works alone |
| 14 | P7 | Decided the product wasn't for them |
| 15 | P8 | Chose a method at random |
| 16 | P8 | Didn't understand the board, and never came back |

## 4. Groups

| Group | Observations | People | Finished | Left |
|---|---|---|---|---|
| Asked to choose a method they don't know | 1, 9, 10, 12, 15, 16 | P1, P5, P6, P8 (4 of 8) | P1 | P5, P6, P8 |
| Asked about a team they don't have | 6, 11, 13, 14 | P3, P6, P7 (3 of 8) | P3 | P6, P7 |
| Continued because someone was waiting | 2, 5, 8 | P1, P2, P4 (3 of 8) | P1, P2, P4 | — |
| Couldn't find how to invite people | 4, 7 | P2, P4 (2 of 8) | P2, P4 | — |

Observation 3 doesn't fit the first group, so it's kept as a counterexample.

**What the table shows:** everyone who left is in one of the first two groups. The two people who couldn't find invites both finished. It's a real problem, but it isn't why people leave.

With the first plan, it would have looked like one of the main reasons.

## 5. Findings

### 1. The question about methods stops people who don't know the terms

- **Evidence:** 4 of 8 people (P1, P5, P6, P8). Three of them never came back. "I didn't know what Scrum was." (P5)
- **Meaning:** setup asks for a decision people can't make yet, and suggests the product is for someone else
- **Doesn't fit:** P2 knew the terms and had no trouble
- **Recommendation:** ask what they want to do, and set up the board for them. Let people change it later
- **Confidence:** medium. The pattern is clear, but it's eight people

### 2. Setup tells people who work alone that it isn't for them

- **Evidence:** 3 of 8 people (P3, P6, P7). Two of them left. "I work alone, so I thought it wasn't for me." (P7)
- **Meaning:** three steps assume a team: the company name, the team questions and the invitations
- **Doesn't fit:** P3 works alone too, but found a way around it
- **Recommendation:** first ask if they work alone or with others, and skip the team steps for people who work alone
- **Confidence:** medium. All three people who work alone ran into it

### 3. People who got past the problems had someone waiting

- **Evidence:** 3 of the 4 who finished (P1, P2, P4). "I came back because my boss wanted us all on it by Friday." (P1)
- **Meaning:** finishing may depend more on outside pressure than on a good setup
- **Doesn't fit:** P3 finished without anyone waiting
- **Recommendation:** don't treat finishing as proof that setup works. Compare people who were invited with people who came on their own
- **Confidence:** low. Nobody who left mentioned it, but they weren't asked

**Smaller finding:** P2 and P4 had trouble finding invitations. Fix it, but don't expect it to change how many people finish.

## 6. What the Team Can't Say

- **How many people each problem affects.** "Half of our users don't know the terms" would be wrong. It was 4 of these 8
- **What disabled people experience.** Nobody in this study used assistive technology. The next round has to include them
- **That the fixes will work.** They haven't been tested

## 7. Next Steps

| What | Why | Time |
|---|---|---|
| Check in analytics how many people stop at the question about methods | To find out how common it is | 1 day |
| Test a prototype without that question, with 5 new people. Include some who work alone | To see if the fix works | 1 week |
| Compare invited people with people who signed up on their own | To check finding 3 | 1 day |

To compare these with other opportunities, use the `ux-strategy` skill if it's installed.

## 8. Before and After

**Before:** "Users are overwhelmed by onboarding. 50% found it confusing and 25% couldn't find key features. We recommend simplifying the flow and adding tooltips."

**After:** "People leave when setup asks them to choose a method they don't know, or about a team they don't have. Everyone who left had one of these two problems. Remove the question about methods, and ask first if they work alone. Test it with five people before building it."

The second one says who, why and what to do. It can be checked, and it doesn't turn eight people into percentages.
