# Research Methods Catalog

Fifteen methods, with when to use each one, what it takes and what it can't tell you. Numbers of participants are starting points for one group of similar people.

## Choose a Method

| | Explains why | Counts how many |
|---|---|---|
| **What people say** | Interviews, diary studies | Surveys, experience sampling |
| **What people do** | Contextual inquiry, observation, usability tests | Analytics, A/B tests, tree tests, demand tests |

Card sorts sit in between: they show how people group things, and with enough people you can count the patterns.

**Combining two methods** is often better than doing more of one. Common pairs:
- Analytics to find where people stop, then usability tests to see why
- Interviews to learn what the problems are, then a survey to count them
- A card sort to create a structure, then a tree test to check it

---

## Learning About People

### Interviews

One-to-one conversations about what someone did and how they think about it.

- **Use it for:** needs, decisions, context, language
- **Takes:** 5–8 people per group, 45–60 minutes each
- **Can't tell you:** how common something is, or whether a design works

Full guide in `interviewing-guide.md`.

### Contextual Inquiry

You watch someone do real work where they normally do it, and ask about it as it happens. Developed by Hugh Beyer and Karen Holtzblatt (Contextual Design).

- **Use it for:** complex work, specialist tools, and anything people do without thinking about it
- **Takes:** 4–8 people, 1–2 hours each
- **Can't tell you:** how common something is. People also behave better when they're watched

**Steps:**
1. Get permission from the person and the workplace, including for photos
2. Explain that they're the expert and you're there to learn
3. Ask them to do the work they'd be doing anyway, not a demonstration
4. Ask short questions when there's a natural pause: "What was that note for?"
5. Say what you think is going on, so they can correct you
6. Write up your notes the same day

**Look for** paper notes, second screens, copying and pasting between tools, interruptions, and questions to coworkers. Each one covers for something a tool doesn't do.

Over a video call, screen sharing shows the software but hides the desk. Ask people to describe or show what's around them.

### Observation

You watch without taking part or asking questions.

- **Use it for:** public or shared places, such as a shop, a reception desk or a warehouse
- **Takes:** several visits at different times of day
- **Can't tell you:** what people were thinking

**Steps:**
1. Get permission from whoever runs the place. Put up a sign if people wouldn't expect it
2. Decide what you'll record: routes, waits, mistakes, requests for help
3. Write what you see before what you think it means
4. Go back at a busy time and at a quiet one

Don't record people who can be identified without their agreement.

### Diary Study

People record moments as they happen, for days or weeks.

- **Use it for:** habits, things that happen rarely, and experiences that change over time
- **Takes:** 8–15 people, 1–4 weeks. Invite a few extra, because some will drop out
- **Can't tell you:** what people forgot or chose not to write down

**Steps:**
1. Define what sets off an entry: "Each time you ask someone for a file"
2. Keep each entry under two minutes. Three questions and a photo work well
3. Try it yourself for two days
4. Read entries as they come in, and send a friendly reminder if someone goes quiet
5. Finish with an interview about the most interesting entries

Pay in parts, with some at the start and more at the end.

### Experience Sampling

You send people the same short question several times a day, and they answer about that moment. This section follows Tomer Sharon (Validating Product Ideas).

- **Use it for:** finding which needs come up most in daily life, before you choose what to build
- **Takes:** 25 or more people, 3 to 7 messages a day, for 3 to 7 days
- **Can't tell you:** much about things that happen once a month. Use a diary study or interviews for those

**It's different from a diary study.** In a diary, people choose what to record. Here you choose the moment, so you also hear about the small things they'd never think to write down.

**Steps:**
1. Write one question that takes less than a minute: "What was the last thing you looked for at work, and where did you find it?" Avoid yes or no, opinions and averages
2. Work out how many answers you'll get. Sharon aims for 500 to 1,000. For example, 40 people, 5 messages a day and 4 days makes 800 messages. If two thirds are answered, that's about 530
3. Tell people how many messages to expect, let them set quiet hours, and pay them for their time
4. Try it with a few people for a day
5. Group the answers, starting with a first batch. Count how many answers **and how many people** are in each group, because one person can send twenty
6. Interview a few people about the largest groups, to learn why

Don't message people while they drive, or during work where an interruption is dangerous.

---

## Testing Designs

### Usability Test

People try realistic tasks while you watch.

- **Use it for:** finding where a design confuses people
- **Takes:** 5 people per round, 45–60 minutes each
- **Can't tell you:** whether people want the product

Full guide in `usability-testing-guide.md`.

### Comparative Test

People try the same tasks with two or three designs.

- **Use it for:** choosing a direction early, or comparing with a competitor
- **Takes:** 6–10 people. Use an even number with two designs
- **Can't tell you:** which one will do better with thousands of people

Change the order for each person, because the second design always benefits from practice. Give more weight to what people did than to which one they said they liked. The best result is often to combine parts of both.

### First-Click Test

People see one screen and click where they'd start a task.

- **Use it for:** checking a homepage, a menu or a new layout quickly
- **Takes:** 20–50 people, about 5 minutes each, online
- **Can't tell you:** what happens after the first click

Decide which areas count as correct before you look at the results.

### Expert Review

One or more people check a design against known principles.

- **Use it for:** finding obvious problems before spending participants' time
- **Takes:** one to three reviewers, a few hours each
- **Can't tell you:** what real users will do. It finds some problems they don't have, and misses some they do

Use the `design-critique` skill if it's installed.

### Demand Test

You offer something before building it, and see what people do. Fake doors, waiting lists and services run by hand all work this way. This section follows Tomer Sharon (Validating Product Ideas).

- **Use it for:** finding out if people want something enough to act
- **Takes:** enough visitors for a fake door, or about 5 customers for a service run by hand
- **Can't tell you:** whether they'll keep using it, or whether your design works

| Test | What you do | What counts |
|---|---|---|
| **Fake door** | Show a button or page for something that doesn't exist yet | They click, then leave their email |
| **By hand** (concierge) | Do the job yourself for a few customers, and tell them so | They pay, or come back |
| **Signed agreement** | Ask a business to commit before you build | They sign |

**Steps:**
1. Write what you believe, and the number that would prove you wrong: "If fewer than 5 in 100 people who see it join the list, we won't build it"
2. Choose the smallest test that could show it
3. Run it with people who have the problem, not with friends
4. Compare the result with your number, and don't move the number afterwards
5. Talk to people who said yes, and to some who didn't

**Be honest.** Right after the click, say that it isn't available yet and what happens next. Never take money for something that doesn't exist, and don't leave a fake door open longer than you need. Avoid fake doors when people could be in urgent need, such as in health or money problems.

The `ux-strategy` skill has more ways to test an idea, if it's installed.

---

## Testing Structure

### Card Sort

People group topics in a way that makes sense to them. This section follows Donna Spencer (Card Sorting: Designing Usable Categories).

- **Use it for:** planning navigation, categories and labels
- **Takes:** 15 or more people per group, 20–40 minutes each
- **Can't tell you:** whether people can find things. For that, use a tree test

| Type | People | Use it when |
|---|---|---|
| **Open** | Make groups and name them | You're starting a structure |
| **Closed** | Put cards into your categories | You have categories, and need to place new content |
| **Hybrid** | Use your categories or add their own | You have a draft you're not sure about |

**Fifteen people is enough for most studies,** according to Jakob Nielsen's reading of data from Tom Tullis and Larry Wood, who recommended 20 to 30. Fewer can still be useful if you're there to hear their reasons.

**Choose the cards:**
- Use 30 to 60. With more, people get tired and stop thinking
- Keep them at one level. "Returns policy" and "Everything about shopping" don't belong together
- Cover the whole product, with several cards for each area you expect
- Avoid repeated words. If five cards start with "Billing", people will match the word
- Write them so people understand each one without an explanation

**Run it:**
1. Try it with one coworker and fix unclear cards
2. Shuffle the cards for each person
3. Tell people there's no right answer, and that they can leave out cards they don't understand
4. In an open sort, ask for group names at the end
5. Ask about the cards they hesitated on

**Read the results:**

| What you see | What it means | What to do |
|---|---|---|
| Cards that nearly everyone puts together | A natural group | Keep them together |
| A card that lands in many places | An unclear label, or it belongs in several places | Rename it, or link to it from more than one place |
| The same group with different names | People agree on the idea, not the word | Test the names |
| Two ways of grouping, such as by task or by department | People think about it differently | Choose the one that suits the main tasks, and offer the other as a filter |
| A large "Other" group | Unclear cards, or a missing category | Look at each card |

Card sorting tools show a **similarity matrix**, with how often each pair of cards ended up together, and a **dendrogram**, a tree that joins the closest cards first. Both help you see patterns, but neither one decides the structure. With fewer than 15 people, look at each person's groups instead.

### Tree Test

People look for things in a text-only version of your menu.

- **Use it for:** checking a structure before designing the screens
- **Takes:** about 50 people for reliable numbers, 10–15 minutes each, online
- **Can't tell you:** whether the visual design helps or gets in the way

**Steps:**
1. Write out the menu as a tree, without search or shortcuts
2. Write 8 to 10 tasks that don't use the words in the menu
3. Mark every correct place for each task
4. Test the current structure too, so you have something to compare
5. For each task, look at how many found it, how many went straight there, and where the others went first

The wrong first click is the most useful result. If many people choose the same wrong place, consider moving the item there.

---

## Counting

### Survey

The same questions for many people.

- **Use it for:** counting things you already understand
- **Takes:** 100 or more answers from the right people. With a random sample, 100 gives a margin of error of about ±10 points, and 400 gives about ±5
- **Can't tell you:** why, or what you didn't think to ask

**The short version:**
1. Write the one question your decision depends on
2. Interview a few people first, so the answers you offer are real ones
3. Ask about the recent past: "In the last 7 days, how many times did you...?"
4. Try the questions on three to five people while they think aloud
5. Send it to a tenth of the list, fix it, then send the rest
6. Say how many people were invited, how many answered, and who's missing. A survey inside the product misses everyone who left

Full guide in `surveys-guide.md`.

### Analytics

Data about what people do in a live product.

- **Use it for:** finding where people stop, what they use and what changed
- **Takes:** access to the data, and clear event names
- **Can't tell you:** why. A long visit can mean interest or confusion

**Steps:**
1. Write the question first: "Where do new users stop during setup?"
2. Check that the events record what their names suggest
3. Split by group: new and returning, phone and computer
4. Use the result to choose what to watch in a usability test

### A/B Test

Visitors are divided at random between two versions.

- **Use it for:** choosing between versions of something live, with enough traffic
- **Takes:** a sample size you calculate first, and at least one or two full weeks
- **Can't tell you:** why one won, or whether a third idea would beat both

**Steps:**
1. Choose one main metric, and one that would show harm, such as refunds
2. Decide the smallest improvement worth having
3. Use a calculator to get the sample size from that, your current rate and your traffic
4. If it would take months, choose another method
5. Run it until you reach that number, in full weeks
6. Report the likely range of the difference, not only the winner

**Don't stop when it first looks significant.** Checking every day and stopping at a good moment finds winners that aren't real, much more often than the 5% people expect. If you need to stop early, use a tool made for it, with "sequential testing". Evan Miller explains why in [How Not To Run an A/B Test](https://www.evanmiller.org/how-not-to-run-an-ab-test.html).

---

## Weak Evidence

These are popular, and easy to trust too much:

- **Focus groups:** people influence each other. Use one-to-one interviews instead
- **"Would you use this?"** in any form: a yes costs nothing
- **Prioritization games with users,** such as Luke Hohmann's Buy a Feature: the choices matter less than the reasons people give
- **Feature request boards:** they show what active users ask for, not what others need
- **AI-generated users:** they give plausible, generic answers. Use them to improve your questions, never as findings
- **Simulating a disability:** it teaches you about the first few minutes, not about living with one. Include disabled people instead

## Sources

- Tomer Sharon, Validating Product Ideas (Rosenfeld Media, 2016)
- Caroline Jarrett, Surveys That Work (Rosenfeld Media, 2021)
- Jakob Nielsen, [Card Sorting: How Many Users to Test](https://www.nngroup.com/articles/card-sorting-how-many-users-to-test/)
- Maze, [sample sizes for research](https://maze.co/guides/participant-recruitment/sample-size/), for the 50 people in a tree test
- Nielsen Norman Group, [Synthetic Users](https://www.nngroup.com/articles/synthetic-users/)
- GOV.UK, [Finding user research participants](https://www.gov.uk/service-manual/user-research/find-user-research-participants)
