# Usability Testing Guide

How to plan a test, run it, and decide what to fix. The habit of small, frequent rounds follows Steve Krug (Rocket Surgery Made Easy), and so do testing for understanding and letting small detours go (Don't Make Me Think). The sections on scoring follow John Brooke, who created SUS, and Jeff Sauro and Jim Lewis (Quantifying the User Experience).

## When to Test

| Moment | Test | To learn |
|---|---|---|
| Before designing | A competitor, or your current product | Which problems to avoid |
| During design | A sketch or prototype | Whether people understand the idea |
| Before building | A detailed prototype | Whether people can finish the main tasks |
| After launch | The live product | What to improve next |

A rough prototype this week is worth more than a perfect one next month.

**Two things to test:**
- **Understanding:** show the first screen and ask what it is, who it's for and what they'd do first
- **Doing:** give a task and watch

## How Many People?

**Five people per round, in several rounds.** Three is fine for a quick check.

The well-known figure is that five people find about 85% of the problems. It comes from a model by Jakob Nielsen and Tom Landauer, and it's an average with two conditions:

- **It assumes a problem affects about 31% of people.** Rarer problems are easy to miss:

| Share of people affected | Chance of seeing it with 5 people |
|---|---|
| 50% | 97% |
| 31% | 84% |
| 20% | 67% |
| 10% | 41% |
| 5% | 23% |

- **Groups vary.** When Laura Faulkner took 100 random groups of five, the average was 85%, but one group found only 55%

So plan several rounds, test each group that behaves differently, and never say that a design has no problems because five people didn't show any.

**To measure instead of find,** you need more: at least 20 people for a rough completion rate, and more to compare two versions.

## Write the Tasks

| Rule | Before | After |
|---|---|---|
| Give a goal, not steps | "Click Settings and change your email" | "You have a new email address. Make sure your receipts go there" |
| Avoid words on the screen | "Use the filter to find shoes under $100" | "You need running shoes and have $100 to spend. Find a pair you'd buy" |
| Make the ending clear | "Look around the reports" | "Your boss wants last month's total. Find it" |
| Fit the person | "You're a hotel manager..." (to a student) | Use a situation they've been in |

- **30 minutes:** 2–3 tasks. **60 minutes:** 4–6
- Start with an easy one, then do the most important ones while people are fresh
- Include one where something goes wrong, such as a failed payment or a typo
- Decide what counts as success before the first session

## Prepare

- [ ] Do the whole session with a coworker first
- [ ] The prototype has realistic content, and works for every task
- [ ] Consent, recording and payment are ready
- [ ] You know which assistive technology the person uses, and the prototype works with it. Many prototyping tools don't work well with screen readers, so you may need a coded version
- [ ] Test accounts are ready, so nobody types real personal data

**Roles:** one person runs the session and one takes notes. The team watches from another room or call. It's better if the designer isn't the one running it, because it's hard to watch people struggle with your own work.

**Without a facilitator,** testing tools let people do tasks alone. It's faster and cheaper, but you can't ask what happened. Use it for clear tasks, and do a pilot with two people first.

## Run the Session

**Opening script:**
> "Thanks for helping. We're testing the design, not you, so you can't do anything wrong. I'll ask you to try a few things. Please say what you're thinking as you go: what you're looking at, what you expect, what surprises you. I might not answer questions while you're working, because I'd like to see what happens without me there. You can stop at any time. Is it OK if I record the screen and your voice?"

**During the tasks:**

| What happens | What to say or do |
|---|---|
| They go quiet | "What's going through your mind?" |
| "Should I click this?" | "What would you do if you were alone?" |
| They think they've finished | Let them say so. Don't confirm it |
| They're stuck | Wait. After two or three minutes, move on and record it as not completed |
| They blame themselves | "That's useful. It means the design isn't clear" |
| They suggest a feature | Write it down, then ask what they were trying to do |

If you help, record that task as "completed with help". It isn't a success.

**After each task,** ask the Single Ease Question: "Overall, how difficult or easy was this task?" from 1 (very difficult) to 7 (very easy). Then ask what made them choose that number.

**At the end,** give them SUS if you're using it, before you start discussing. Then ask what was hardest, and go back to anything you didn't understand.

## Take Notes

For each task, write down:

- **Result:** completed, completed with help, or not completed
- **Path:** where they went, especially the first click
- **Problems:** what they did, what they expected and what happened
- **Exact words,** in quotation marks
- **Whether they knew** they'd succeeded or failed. Someone who thinks they're done and isn't has a serious problem

Keep what you saw apart from what you think caused it.

## Find the Problems

Meet the same day, while everyone remembers.

1. Each person lists the most serious problems they saw
2. Join the ones that are the same
3. Count how many people had each one
4. Give each a severity score
5. Choose what to fix before the next round

### Severity

| Score | Name | Meaning | Example |
|---|---|---|---|
| **4** | Catastrophe | People can't complete the task, or lose data or money | The pay button doesn't appear on small phones |
| **3** | Major | People struggle, make mistakes or give up | People type the date in the wrong format several times |
| **2** | Minor | People are slowed down but manage | People stop to work out what a label means |
| **1** | Cosmetic | Noticed, with no effect on the task | Someone says the icon looks old |
| **0** | Not a problem | Reviewed and dismissed | A bug in the prototype itself |

When unsure between two, pick the lower one and say what would raise it.

### Priority

| Severity | One person | Two or more |
|---|---|---|
| **4** | Now | Now |
| **3** | Next | Now |
| **2** | Later | Next |
| **1** | Later | Later |

**Give counts, not percentages.** If 1 of 5 people had a problem, the real share could be anywhere from about 2% to 64%. That's why one person is enough to act on a 4.

Move something up when many people do the task, or when the fix takes minutes. Say that you moved it.

### Choose the Fix

- **Fix the cause.** If people miss a button, look at what's drawing their attention instead
- **Remove before adding.** A tooltip that explains a confusing label is usually worse than a better label
- **Let small detours go.** If people take a wrong turn, notice and recover on their own, it's probably a 1
- **Look behind requests.** "Add an export button" may mean "I can't share this with my boss"
- **Test the fix** with new people

| What you saw | Look at |
|---|---|
| People don't know what the product is for | The first heading and the first screen |
| People look in the wrong place | Labels and structure. Try a card sort or tree test |
| People don't see something that's there | Visual hierarchy, and what's competing with it |
| People don't know if it worked | Feedback after the action |
| People go back and start over | Missing information earlier in the flow |

---

## Measure

Use numbers to compare: before and after, or with a competitor. With five people, they're a hint.

| Measure | What it is | For comparison |
|---|---|---|
| **Completion rate** | People who finished without help | The average is about 78% across MeasuringU's studies |
| **Time on task** | For people who finished | Your last version. Use the median |
| **Errors** | Wrong actions per task | Your last version |
| **SEQ** | Ease of one task, 1–7 | The average is about 5.5 |
| **SUS** | Ease of the whole product, 0–100 | The average is 68 |

An average isn't a goal. For paying a bill or taking medicine, 78% completion is a failure.

Don't time people while they're thinking aloud, because talking slows them down.

## System Usability Scale (SUS)

Ten statements that people answer after using a product. John Brooke created it in 1986 at Digital Equipment Corporation. It's free to use, but name the source when you publish a score: Brooke, J. (1996), "SUS: A quick and dirty usability scale", in Usability Evaluation in Industry.

**Give it** after the last task and before the discussion. Around 12 to 14 people gives a fairly steady average. With five, treat it as a hint.

**The statements,** answered from 1 (strongly disagree) to 5 (strongly agree):

1. I think that I would like to use this system frequently
2. I found the system unnecessarily complex
3. I thought the system was easy to use
4. I think that I would need the support of a technical person to be able to use this system
5. I found the various functions in this system were well integrated
6. I thought there was too much inconsistency in this system
7. I would imagine that most people would learn to use this system very quickly
8. I found the system very cumbersome to use
9. I felt very confident using the system
10. I needed to learn a lot of things before I could get going with this system

Keep the order, because odd statements are positive and even ones are negative. You can replace "system" with the name of the product.

**Calculate it for each person:**
1. Odd statements: the answer minus 1
2. Even statements: 5 minus the answer
3. Add the ten results and multiply by 2.5

Then average the scores of all the people.

**Example:** answers of 4, 2, 5, 1, 4, 2, 5, 1, 4, 1 become 3, 3, 4, 4, 3, 3, 4, 4, 3, 4. They add up to 35, and 35 × 2.5 = **87.5**.

If someone skips a statement, count its result as 2, the middle.

**Read the score.** It isn't a percentage: 68 is average, not "68% usable". These grades are from Sauro and Lewis:

| Score | Grade | Better than about |
|---|---|---|
| 84.1–100 | A+ | 96% of products |
| 80.8–84.0 | A | 90% |
| 78.9–80.7 | A− | 85% |
| 77.2–78.8 | B+ | 80% |
| 74.1–77.1 | B | 70% |
| 72.6–74.0 | B− | 65% |
| 71.1–72.5 | C+ | 60% |
| 65.0–71.0 | C | 41% |
| 62.7–64.9 | C− | 35% |
| 51.7–62.6 | D | 15% |
| 0–51.6 | F | — |

**What it can't do:**
- **It doesn't tell you what's wrong.** You need the sessions for that
- **It doesn't split into parts.** Some guides separate "learnability" (statements 4 and 10). Later studies couldn't confirm it, and Lewis and Sauro stopped calculating it
- **Small changes may be chance.** Report the range, and don't celebrate a few points from a small group

## Other Questionnaires

| Use | When | How |
|---|---|---|
| **SEQ** | After each task | One question, 1–7 |
| **UMUX-Lite** | Surveys in a live product | Two statements, 1–7: "[Product]'s capabilities meet my requirements" and "[Product] is easy to use" |
| **NASA-TLX** | Demanding work, such as control rooms or medical tools | Six scales: mental, physical and time demand, performance, effort and frustration |
| **NPS** | Only if the company already uses it | "How likely are you to recommend us?" from 0 to 10. It measures loyalty, not usability |

**To score UMUX-Lite from 0 to 100:** average the two answers, subtract 1, and multiply by 100/6. Answers of 6 and 5 average 5.5, which gives 75. There's an older formula to make it match SUS, but newer research prefers this simpler one. Say which you used, and compare scores only when they were calculated the same way.

Choose one questionnaire for the whole product and keep it. Changing it means losing the comparison.

## Sources

- Nielsen Norman Group, [How Many Participants for a Usability Test](https://www.nngroup.com/articles/5-test-users-qual-quant/)
- Laura Faulkner, [Beyond the five-user assumption](https://pubmed.ncbi.nlm.nih.gov/14587545/)
- Jim Lewis and Jeff Sauro, [Revisiting the Factor Structure of the System Usability Scale](https://uxpajournal.org/?p=3744)
- MeasuringU, [the evolution of the SEQ](https://measuringu.com/evolution-of-seq)
