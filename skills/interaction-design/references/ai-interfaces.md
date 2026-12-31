# AI Interfaces

How to design features that suggest, generate, decide or act. It draws on Sentient Design, by Josh Clark with Veronika Kindred, for the roles and for designing around mistakes, and on Christopher Noessel's Designing Agentive Technology for products that work on someone's behalf.

An ordinary button does the same thing every time. AI may not, and can sound sure when it's wrong. That's the main thing to design for.

## Does It Need AI?

1. **What's the problem,** without mentioning AI?
2. **Would a rule, a default or a search solve it?** They're faster and cheaper, and don't surprise anyone
3. **What happens when it's wrong?** If nobody can notice, or the harm is serious, don't let it act alone
4. **Can people check the answer** faster than doing the work themselves?

## Choose Its Role

| Role | Who does the work | Example | Watch out for |
|---|---|---|---|
| **Tool** | The person, with help for one step | Select text, choose "Shorten" | Hiding it behind a sparkle icon nobody understands |
| **Chat** | Both, in turns | "Help me plan a menu for six" | An empty box, and people who don't know what to ask |
| **Copilot** | The person. It suggests | Gray text that completes a sentence | Interrupting |
| **Agent** | The system. The person supervises | "Find three quotes and compare them" | Acting without permission |

**Use the least independent role that solves the problem.** You can combine them, but people should always know who's in charge.

**Before:** a chat window beside the invoice. People have to write "make the due date 30 days later".
**After:** a "Due in 30 days" button next to the date. Chat is still there for unusual requests.

## Tools and Copilots

- Put the action where the work is, and name it by what it does: "Summarize", not "AI magic"
- Show the result before it replaces anything
- Make it as easy to ignore as to accept. Keep typing, and the suggestion goes away
- Keep earlier versions, so people can go back
- Let them change one part without starting again

## Chat

- **Say what it can do, and what it can't.** Offer two or three real examples as a start
- **Ask when a request isn't clear,** if guessing would waste time. One question, not five
- **Answer in the best form.** A table, a date picker or a map is often better than a paragraph
- **Offer what comes next,** such as going deeper or using the result
- **Say what it remembers,** and let people see it and delete it
- **Don't pretend it's a person.** Don't add feelings, or small talk that delays the answer
- **Offer a way out:** to a person, or to the normal screen

## Agents

People stop doing the work and start managing it. Design each part:

| Moment | People need to |
|---|---|
| **Give the job** | Say the goal, the limits, and what a good result is. Offer defaults they can change |
| **Check the plan** | See the steps before anything risky, expensive or hard to reverse. Skip this for small jobs |
| **Watch** | See what it's doing now, what it did, and what it's waiting for. It should also continue if they leave |
| **Stop or correct** | Pause without losing the work, change direction, or stop everything |
| **Review** | See what changed, compare it with before, and accept all or part of it |
| **Adjust** | Say "not this time", "never do this" or "always do this" |

### Permission

| The action | The agent |
|---|---|
| Only reads, or can be undone | Does it, and shows it in the history |
| Changes something other people see | Shows it, and asks |
| Spends money, sends, publishes or deletes for good | Asks every time, with the exact details |

- Start with little freedom, and let people give more as they learn to trust it
- Ask for permission when it's needed, not all of it at the start
- **Don't ask so often that people stop reading.** Group small approvals
- What it reads can contain instructions from someone else. A web page or an email can't give it permission

### Handing Over

The hardest moment is when the agent can't continue. People may not have been watching, and may have forgotten how to do it.

**Before:** "I couldn't complete your request."
**After:** "I booked the train for Friday. The hotel needs a card, and I don't have permission to use yours. The room is held until 6 pm." · Add a card · Choose another hotel

Say what's done, what isn't, why, how much time there is, and what they can do. Then let them give it back, and continue from what they changed.

**Don't count on people watching for hours to catch a rare mistake.** Attention drops quickly. Stop at the important moments instead.

### Messages From a Background Agent

| Message | Send it |
|---|---|
| It finished | Quietly for routine work |
| Something may go wrong | Early, with what it's doing and what they can do |
| It needs them | Now, with everything they need to decide |
| Nothing has happened | Rarely. Let them check when they want |

## When It's Wrong

- **Show the source,** with a link to the exact place
- **Say how sure it is, in words:** "This looks like" or "I couldn't find it". People don't know what to do with "72%"
- **"I don't know" is a good answer.** Leave out what's doubtful, instead of filling the space
- **Show more than one answer** when there isn't a single right one
- **Don't rely on "AI can make mistakes"** at the bottom of the screen. Mark the part that needs checking
- **Limit it.** If there are five valid answers, let it choose among five
- **Keep corrections simple.** Editing the result says more than a thumbs down
- **Don't use it alone to decide** about someone's job, money, health or rights. A person has to be able to review it and change it

## States to Design

- [ ] First use, with examples
- [ ] Working: under a second, a few seconds, several minutes
- [ ] Text that arrives little by little. It doesn't move what people are reading, and a screen reader isn't interrupted at every word
- [ ] Stopped by the person, with what was done so far
- [ ] It doesn't know
- [ ] It isn't sure
- [ ] It's wrong, and the person corrects it
- [ ] It won't do it, and says why
- [ ] It doesn't work today. Can people still finish without it?
- [ ] Limits reached: usage, length, time

## Test It

- Use real, messy requests. Then try to break it: contradictions, other languages, something it shouldn't do
- Try the same request several times
- **Give people a wrong answer** and see if they notice. That tells you more than asking if they trust it. Explain it to them afterward
- For something that works in the background, talk to people after a few weeks, not only on the first day
