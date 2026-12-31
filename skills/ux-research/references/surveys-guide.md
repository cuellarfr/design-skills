# Surveys Guide

How to write a survey that leads to a decision, test it, and report the results. The approach follows Caroline Jarrett (Surveys That Work), including the Most Crucial Question, the Burning Issue and small surveys sent often.

## When to Use One

Use a survey to count something you already understand. If you don't know which answers people would give, interview a few of them first.

| You want to know | Use |
|---|---|
| How many people have a problem you've seen in interviews | A survey |
| Why they have it | Interviews |
| What they do in the product | Analytics |
| Whether they'll buy or use something new | A demand test. People can't predict it in a survey |

## 1. Find the One Question

Before you write anything, finish this sentence:

> We need to ask **[question]**, so we can decide **[decision]**.

Jarrett calls it the Most Crucial Question. A good one has a number as its answer, and the number changes what you do.

**Check each word.** "Do our customers like the reports?" leaves open who counts as a customer, which reports, and what liking means.

**Before:** "Do customers like the reports?"
**After:** "Of the people who sent a report last month, how many corrected it by hand first?" If it's more than a third, fix accuracy before adding new charts.

**Write the last slide first.** Put a made-up number in it, label it as made up, and show it to whoever decides. If they'd do the same thing whatever the number is, don't send the survey.

**Then cut.** Every other question has to help you understand that one. A short survey you can repeat next month teaches you more than a long one sent once a year.

## 2. Choose Who to Ask

Describe the group by what they've done: "sent at least one report in the last 30 days".

| Way to reach them | Good for | Who you'll miss |
|---|---|---|
| **From a list,** such as customer emails | A known group | People who aren't on the list, or whose details are old |
| **In the moment,** such as after a task | Fresh memories | People who never get that far, and people who left |
| **Through other people** | Groups that are hard to reach | Anyone outside those circles |

**The right people matter more than many people.** A larger sample doesn't fix a survey that only fans answered.

**Include one question that lets you check.** Ask something you already know about the whole group, such as plan or company size. If half your customers are on the free plan, but only 1 in 10 answers comes from them, say so and be careful with the result.

**How many answers?** With a random sample, 100 gives a margin of about ±10 points and 400 gives about ±5. That margin only covers chance. It says nothing about unclear questions or about people who didn't answer.

## 3. Write Questions People Can Answer

To answer well, a person has to understand the question, remember the answer, be willing to give it, and find it among your options. Check each question for all four.

| Problem | Before | After |
|---|---|---|
| Two questions in one | "Was setup quick and easy?" | "How easy or difficult was setup?" |
| Too far back | "How many reports did you send last year?" | "How many reports did you send in the last 7 days?" |
| About the future | "Would you use scheduled reports?" | "In the last month, did you send the same report more than once?" |
| Pushes an answer | "How much do you love the new editor?" | "How satisfied or dissatisfied are you with the new editor?" |
| Your words | "Do you use the reconciliation module?" | "Do you match payments to invoices in [product]?" |
| Vague amounts | "Often, sometimes, rarely" | "5 or more days a week, 1 to 4 days a week, less than once a week, never" |

**About the options:**
- Take them from interviews, and add "None of these" and "I don't know"
- The ranges you offer change the answers, because people take the middle as normal. Base them on real data
- Show the options instead of hiding them in a menu
- Use a full scale from one end to the other, with a label on every point
- Ask people to rate things, not to rank a long list

**Leave space for their own words.** Before writing, ask a few people what they'd most like to tell you about the topic. Jarrett calls it the Burning Issue. If you don't ask about it, people will write it in the wrong box, or stop.

**Make questions optional,** except the one you can't do without. Put personal questions last, explain why you're asking, and offer "I'd rather not say".

## 4. Test It Twice

**Test the questions with three to five people from the group,** one at a time. Ask them to read each question aloud, answer it, and tell you:
- what the question is asking, in their own words
- how they came up with the answer
- which answer they wanted and couldn't find

Fix what they misunderstood, then try it with new people.

**Then run a pilot.** Send the whole survey to about a tenth of your list, and stop there. Check that:
- [ ] The invitation, the links and the thank-you page work, including on a phone, with a keyboard and with a screen reader
- [ ] People finish, and don't all stop at the same question
- [ ] The answers fit the options, without a large "Other"
- [ ] You can write the report from these answers. Draft it now

If you change a question after the pilot, leave the pilot's answers to it out of the result.

## 5. Send It

- **Say who you are,** why you're asking, how long it takes, and what you'll do with the answers. Time it with real people
- **Use the right word.** *Anonymous* means nobody can connect an answer to a person. If the tool stores emails or IP addresses, it's *confidential* at best
- **Send one reminder,** then stop
- **Keep the wording and order** the same if you'll compare with a later survey. Small changes move the numbers
- **Tell people what you learned.** It's the best reason to answer next time

Check consent and privacy in `SKILL.md`, including what the survey tool stores and where.

## 6. Read the Answers

1. **Keep an untouched copy** of the data
2. **Remove** duplicates, tests, and answers finished too fast to have been read. Write down how many and why
3. **Compare who answered** with the whole group, using your check question
4. **Count the main question first.** Look at the rest afterwards
5. **Read every comment,** or a random sample if there are thousands. Label each one by topic, and keep its ID
6. **Report the share of each answer.** "42% said difficult or very difficult" is clearer than "average 2.9 out of 5"

**For an agent labeling comments:** write the list of topics after reading a first batch, label every comment, then check a random 20 by hand with a person. Give the count for each topic, and quote exactly. Don't rely on automatic sentiment scores or word clouds.

## 7. Report It

Put the answer in the title.

**Before:** "Report accuracy: survey results"
**After:** "4 in 10 people correct their reports by hand, so we should fix accuracy first"

Always include:
- How many were invited, and how many answered
- Who's missing or underrepresented
- The exact wording of the question
- The margin, if the sample was random. If it wasn't, say "of the people who answered"

**A difference can be real and still not matter.** With thousands of answers, one point can be statistically significant and change nothing. Ask whether it's big enough to act on.

## If You're Short of Time

| You have | Do this |
|---|---|
| **An hour** | Agree on the main question. Watch two people try to answer the survey |
| **A day** | One main question and one check question. Test with two or three people, pilot in the morning, send to under 100 after lunch |
| **A week** | Interview first, test the questions twice, run the pilot, then send it. Allow more days for answers to arrive |

## Reviewing a Survey

Stop at the first serious problem:

1. Is there one question that a decision depends on?
2. Can the people who receive it know the answer?
3. Who can't or won't answer, and does that change the result?
4. Has anyone from the group tried it while thinking aloud?
5. Could it be half as long?

## Sources

- Caroline Jarrett, Surveys That Work (Rosenfeld Media, 2021), and her [slides on small surveys](https://effortmark.co.uk/wp-content/uploads/2023/05/Surveys-Delib-2023.pdf)
