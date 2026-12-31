# Analysis and Synthesis

How to go from raw notes to findings. It covers preparing the data, grouping it, writing findings, and describing groups of people. The path from observations to patterns to recommendations follows Erika Hall (Just Enough Research). Other methods name their authors below.

## Prepare the Data

1. **Give everyone an ID** and remove personal details. Keep the list of names somewhere else
2. **Collect everything:** transcripts, notes, summaries, photos, task results
3. **Check the transcripts.** Automatic ones get names, numbers and "can" or "can't" wrong. Listen again to any part you plan to quote
4. **Write down what the study can't show** before you see the patterns. For example, who isn't in it

## Observations, Meaning, Action

Keep these separate from the first note to the final report.

| | What it is | Example |
|---|---|---|
| **Observation** | What someone did or said | P5 closed the page when asked to choose Kanban, Scrum or Waterfall |
| **Meaning** | What you think explains it | The question asks for knowledge that new users don't have |
| **Action** | What to do | Ask what they want to do, and choose the setup for them |

If someone disagrees with a finding, this shows where: with what happened, with what it means, or with the fix.

## Affinity Mapping

Grouping notes from the bottom up. It's based on a method by the anthropologist Jiro Kawakita, and works for most studies of up to about 15 people.

1. **Write one observation per note,** with the participant ID. Expect 20 to 50 from an hour
2. **Read them all** before moving any
3. **Put together the ones that seem related.** Don't name groups yet. If you work as a team, do this part in silence, so the first person to speak doesn't decide the categories
4. **Split large groups** and leave odd notes alone. You don't have to place them all
5. **Name each group with a full sentence** that someone could disagree with
6. **Count the people** in each group, not the notes
7. **Look for people who don't fit,** and add them next to the group

| Weak name | Better |
|---|---|
| "Navigation" | "People use search because the menu names mean nothing to them" |
| "Trust issues" | "People check totals by hand before sending a report" |
| "Users like templates" | "People who started from a template invited their team on the first day" |

**How to tell a group is real:** it has observations from several people, you can name someone who doesn't fit, and it would change a decision.

## Thematic Analysis

A slower and more traceable way, for larger studies or ones that others will examine closely. It follows the six phases described by Virginia Braun and Victoria Clarke.

1. **Get to know the data.** Read it all twice, with notes
2. **Label it.** Mark each relevant passage with a short code, such as `checks by hand`
3. **Look for themes** among the codes
4. **Check the themes** against the passages, and then against all the data
5. **Define each theme** in two or three sentences, with what it doesn't include
6. **Write it up** with quotes

Keep a list of codes with a definition and an example for each. If two people label the data, have both do the same transcript first, and discuss where they differ.

## Analyzing With an Agent

Agents are fast at labeling and finding passages. They also smooth over differences, make patterns look tidier than they are, and sometimes quote things nobody said.

**Go one participant at a time:**

1. Read the whole transcript
2. Write observations in a table: ID, observation, exact quote, and where it is
3. Save it, then move on to the next person
4. Group only after every transcript is done
5. For each group, search all the transcripts for people who contradict it
6. **Search the source for every quote.** Remove any that isn't there word for word
7. **Recount every number** from the table

**What a person should do:**
- Read at least two full transcripts, and compare their own notes with the table
- Question the groups. "What would you leave out?" is a good start
- Decide what it means for the product

Say in the report that an agent helped, and what a person checked.

## Write Findings

> **[What people do, in one sentence]**
> **Evidence:** who, how many, and one or two quotes
> **Meaning:** why it probably happens
> **Doesn't fit:** who was different
> **Recommendation:** what to do, or what to find out next
> **Confidence:** high, medium or low, and why

**Before:** "Users are overwhelmed by onboarding (65%)."

**After:**
> **The question about methods stops people who don't know the terms.**
> **Evidence:** 4 of 8 people (P1, P5, P6, P8). Three of them never came back. "I didn't know what Scrum was." (P5)
> **Meaning:** setup asks for a decision people can't make yet
> **Doesn't fit:** P2 has used similar tools and had no trouble
> **Recommendation:** ask what they want to do, and set up the board for them
> **Confidence:** medium. The pattern is clear, but it's eight people

**How confident?**

| Level | When |
|---|---|
| **High** | Several people, no one contradicts it, and another source agrees, such as analytics |
| **Medium** | Several people, from one kind of data |
| **Low** | One or two people, or the evidence is mixed. Present it as a question |

## Describe Groups of People

### Personas

A persona is a short description of a group of people who behave alike. The idea comes from Alan Cooper. Use `templates/persona-template.md`.

1. **List what varies** in the data: how often they do the task, who they do it for, how much they know, what they're afraid of
2. **Place each participant** on each line
3. **Find people who are close together** on several lines
4. **Write one persona for each cluster,** using real behavior and quotes
5. **Check the differences.** If two personas would need the same design, join them

Two to four are usually enough. Leave out age, gender, photos and hobbies unless they change how someone uses the product, because they invite stereotypes. Say how many people each one comes from, and the date.

**Without research,** you can write down what the team believes, but call it an assumption-based persona and list what to check.

### Thinking Styles

Indi Young groups people by how they think while pursuing a purpose, not by who they are. The same person can change style depending on the situation.

- **Based on:** the reasoning, reactions and principles from deep listening
- **Names:** describe the thinking, such as "Wants proof before starting", not "Enterprise buyer"
- **Use them for:** deciding who to support, and seeing who your product ignores

Use personas for designing a flow, and thinking styles for choosing a direction. Don't try to do both in one document.

### Mental Model Diagrams

Another of Young's methods (Mental Models). It shows what people think and do above a line, and what your product offers below it.

1. Collect short summaries of what people do and think
2. Group them into towers, and the towers into larger areas
3. Under each tower, list the features and content that support it
4. Look for towers with nothing below them, and features with nothing above them

The first are opportunities. The second may not be needed.

### Journeys

If the data follows people through stages, a journey map may show it better. Use the `journey-mapping` skill if it's installed.

## Check Before Sharing

- [ ] Every finding names the participants it comes from
- [ ] Every quote matches the source
- [ ] No percentages from small samples
- [ ] Each finding says who doesn't fit, or that nobody did
- [ ] Observation, meaning and action are separate
- [ ] Nothing identifies a participant
- [ ] You say what the study can't show
