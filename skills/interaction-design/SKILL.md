---
name: interaction-design
description: Decide and specify how a product behaves, before or after it's built. Use when asked to write a feature spec, draw a user flow, list states and edge cases, choose between undo and confirmation, design loading, empty and error states, forms, filters, tables or bulk actions, design AI features such as chat, copilots and agents, plan motion and microinteractions, or find out why an interface feels clunky.
---

# Interaction Design

Help people decide what happens when someone uses a product: what they can do, what it answers, and what happens when things go wrong. This skill draws on:

- **Alan Cooper** and his coauthors (About Face) for how much attention a product asks for, and the extra work it creates
- **Dan Saffer** (Microinteractions) for small interactions
- **Jeff Johnson** (conceptual models) and **Sophia Prater** (object-oriented UX) for starting with objects and actions
- **Josh Clark and Veronika Kindred** (Sentient Design) and **Christopher Noessel** (Designing Agentive Technology) for AI
- **Vitaly Friedman** for complex screens, and **Val Head** (Designing Interface Animation) for motion
- **Donna Lichaw** (The User's Journey) for experiences as stories, **Jesse James Garrett** for flow diagrams, and **David Harel** for statecharts

A screen shows one moment. Most problems are in the moments between: waiting, failing, coming back, changing your mind.

---

## Rules for Agents

1. **Use it before you judge it.** Open the interface, press things, and record what happens. If you only have a picture or the code, say so
2. **Cause the bad moments.** Slow the network, make a request fail, click twice, use no data and very long text, press only keys, go back. If it updates by itself, scroll down and wait for it. Then make that update fail
3. **Say how you know.** Label each finding:
   - **Tested:** you did it and saw it
   - **Read in code:** the code shows it, but you haven't run it
   - **Assumed:** you're guessing how people work. Someone has to confirm it
4. **Don't invent numbers.** No "saves 8 seconds" or "used 12 times a day" unless someone measured it. Counting steps is fine
5. **Don't fill gaps silently.** If a spec doesn't say what happens when saving fails, propose an answer and mark it as a decision
6. **Look at what exists first.** Use the product's own components, words and patterns

---

## Choose the Work

| The request | Do | Use |
|---|---|---|
| "Design this feature" | Objects and actions, flow, then spec | `templates/feature-spec-template.md` |
| "It feels clunky" | An audit | `examples/interaction-audit-walkthrough.md` |
| "What states are missing?" | A state inventory | `templates/state-inventory-template.md` |
| One control or a small moment | A microinteraction spec | `templates/microinteraction-spec-template.md` |
| Several screens with choices | A user flow | `references/user-flows.md` |
| Anything that uses AI | Choose its role first | `references/ai-interfaces.md` |
| Filters, tables, bulk actions | Start with the task | `references/complex-screens.md` |

---

## 1. Objects and Actions First

Before drawing a screen, list what people work with. It takes ten minutes, and prevents screens that don't agree with each other.

| Object | What it has | What people do with it | Connected to |
|---|---|---|---|
| Task | Title, date, person, done or not | Add, edit, finish, delete | A list, a person |
| List | Name, members | Create, share, archive | Tasks, people |

- **Use people's words,** not the database's. If they never say "entity", it isn't an object
- **Keep the list short.** Before adding a new object, check if it's a detail of one you have
- **One name for each thing,** everywhere. "Task" on one screen and "to-do" on the next look like two things
- **Use the same action in the same way.** If "archive" can be undone for tasks, it should be for lists
- **Put actions next to their object,** and link it to the ones it's connected to

---

## 2. How Much Attention It Gets

Cooper calls this **posture**. It decides how dense and how obvious the design should be.

| Type | People | Design it to be |
|---|---|---|
| **Main tool** (sovereign) | Stay for hours | Dense and calm, with keyboard shortcuts |
| **Quick visit** (transient) | Come for one thing and leave | Obvious, with few options. Remembers last time |
| **Background** (daemonic) | Don't look at it | Silent when it works, clear when it needs help |

Look at each part too. Adding a task is a quick visit inside a main tool, so it shouldn't take over the screen.

**Most regular users are in the middle:** no longer beginners, not experts either. Give frequent actions the best places. Show the shortcut next to the menu item, so people can learn it if they want.

---

## 3. Remove Extra Work

Cooper calls it **excise**: work that serves the product, not the person's goal.

| Kind | Example | Instead |
|---|---|---|
| **Getting around** | Opening a page to change one date | Edit it where it's shown |
| **Remembering** | Typing the address again | Remember it |
| **Working it out** | Colored dots without a key | Say it in words |
| **Searching with your eyes** | Twelve buttons that look the same | Make the frequent ones stand out |
| **Being interrupted** | "Are you sure?" every time | Offer undo |

**For each step, ask if it helps people get what they came for.** If it doesn't, remove it, do it for them, or move it out of the way. A step that prevents a serious mistake is worth keeping.

More in `references/product-behavior.md`.

---

## 4. Small Interactions

Saffer divides them into four parts. If one is missing, the interaction will feel wrong.

| Part | Question | Example: marking a favorite |
|---|---|---|
| **Trigger** | How does it start? | A button that shows if it's on |
| **Rules** | What happens, and what can't? | It changes at once, and saves in the background |
| **Feedback** | How do people know? | The heart fills. If saving fails, it goes back and says so |
| **Loops and modes** | What changes over time? | The first time, it says where favorites are |

- **Show information on the trigger:** "Filters (3)" saves opening it
- **Use the smallest signal that works**
- **Avoid modes,** where the same action does different things. If you need one, make it obvious and easy to leave

More in `references/microinteractions.md`.

---

## 5. States

**For each element:** default, hover, focus, pressed, disabled, loading, error, selected.

**For each screen:**

| State | What people need |
|---|---|
| **First use** | What this is for, and one thing to do |
| **Loading** | A sign that it's working |
| **Empty** | Why there's nothing, and what to do next |
| **No results** | What they searched for, and how to widen it |
| **Some of it failed** | What works, what doesn't, and a way to try again |
| **Offline** | What still works, and what will be saved |
| **Out of date** | When it's from, and a way to update it |
| **No permission** | Why, and who can help |

**When states depend on each other,** draw them:

```mermaid
stateDiagram-v2
  [*] --> Editing
  Editing --> Saving: Save
  Saving --> Saved: It worked
  Saving --> Failed: It didn't
  Failed --> Saving: Try again
  Failed --> Editing: Change something
```

Then ask what happens to every action in every state. What if someone presses Save while it's saving?

More in `references/state-and-transitions.md`.

---

## 6. Waiting

These limits come from [Jakob Nielsen](https://www.nngroup.com/articles/response-times-3-important-limits/):

| Time | People feel | Show |
|---|---|---|
| **Up to 0.1 s** | It's instant | The result |
| **Up to 1 s** | A small delay | That the press worked. No loading indicator |
| **1 to 10 s** | It's slow | A spinner or a skeleton |
| **Over 10 s** | They want to do something else | Progress, a way to cancel, and the option to leave and come back |

**Change the screen before the server answers** only if the action is small, almost always works, and can be reversed. If it fails, say so and keep what people entered. Never do it for payments.

### Updates People Didn't Ask For

- **Don't move what someone is using.** Keep their place, their focus and what they've typed. If new items would push the rest, say "New messages" and let people choose when to see them
- **Keep the old content until the new one is ready.** Don't replace a full page with a spinner
- **Never let old data look current.** If an update fails, keep what's there, say when it's from, and offer to try again

More in `references/state-and-transitions.md`.

---

## 7. Mistakes

1. **Make it impossible,** if that doesn't block something valid
2. **Accept what people type.** "(415) 555 0132" and "4155550132" are the same number
3. **Show problems at the right time.** Check a field when people leave it, not while they're typing. Once it has an error, check on every key so it goes away as soon as it's right
4. **Make it easy to go back**
5. **Explain what happened** and what to do now

### Undo or Confirm?

| The action | Do |
|---|---|
| Is easy to repeat or reverse (a filter, a favorite) | Just do it |
| Removes or changes something you can bring back | Do it, and offer undo |
| Affects other people, or costs money | Confirm, and say what will happen. Offer undo too, if you can |
| Can't be brought back, and is serious | Confirm with extra effort, such as typing the name. Consider a waiting period |

**Before:** "Are you sure?" · OK · Cancel
**After:** "Delete 'Kitchen' and its 23 photos? You can't get them back." · Delete photos · Keep them

**Undo has to last.** A message that disappears after five seconds isn't enough for someone who reads slowly, uses magnification or looked away. Keep it until people close it, or add a trash or a history.

More in `references/error-prevention.md`.

---

## 8. Every Way of Using It

| Never only | Also |
|---|---|
| Hover | Focus, tap, or always visible |
| Dragging | Buttons, or a menu with "Move to". Arrow keys alone don't help people who use a mouse but can't drag |
| Swiping, pinching or a long press | A visible button |
| Color, sound or vibration | Text |
| A mouse | A keyboard, in an order that makes sense |

**Hidden, disabled or read-only?** Hide what someone will never be able to use. Show as read-only what they can see but not change. Disable only what will be available soon, and say why next to it. Don't disable the main button of a form: let people press it, and show what's missing.

---

## 9. AI Features

Start by asking who does the work:

| Role | People | Good for |
|---|---|---|
| **Tool** | Use it | One clear task, such as "Make it shorter" |
| **Chat** | Talk with it | Open questions, when nobody knows the steps |
| **Copilot** | Work, while it helps | Suggestions they can take or ignore |
| **Agent** | Give it a job | Work with several steps that they'd rather not do |

- **Don't start with chat.** A button is often faster
- **It will be wrong sometimes.** Show where answers come from, say when it isn't sure, and make correcting it easy
- **The more serious the action, the more control people need:** see the plan, approve, stop, undo

More in `references/ai-interfaces.md`.

---

## 10. Motion

Use it to show that something worked, where something went, or what changed. If you can't say which, remove it.

- **Most take 100 to 500 ms.** Shorter for small and frequent things
- **Never make people wait for it.** They can act before it ends
- **Respect "reduce motion"**

More in `references/motion-principles.md`.

---

## 11. The Whole Experience

Lichaw suggests planning an experience as a story, with the person as its main character. It's useful for onboarding, or for a flow that works but nobody cares about:

1. **Start:** where are they, and what do they want?
2. **Problem:** what's in the way?
3. **Progress:** does each step bring them closer?
4. **Doubt:** where might they give up? "Another account?"
5. **High point:** when do they get what they came for? If you can't name it, begin here
6. **Ending:** what do they leave with?

People remember the strongest moments and the end best. Daniel Kahneman and his colleagues called this the peak-end rule. So don't finish with a blank screen, and fix the worst moment before you decorate the best one.

**Don't add obstacles to make it more exciting.** People who want to pay a bill don't need a plot.

---

## Auditing What Exists

1. **Choose a task** and do it, as people would
2. **Write down every step,** and mark the ones that are extra work
3. **Go through the states** and cause the bad moments
4. **Write each finding:** what happens, who it affects, how you know, and what to do
5. **Rate it**

| Score | Meaning |
|---|---|
| **4** | People can't finish, or lose data or money they can't get back |
| **3** | They struggle, make mistakes or give up |
| **2** | They're slowed down but manage |
| **1** | Noticed, with no effect |

This is the same scale as in `design-critique`, `ux-research` and `accessibility-audit`.

---

## Common Mistakes

| Mistake | Instead |
|---|---|
| Specifying only what happens when it works | Write what happens when it fails first |
| Asking "Are you sure?" | Offer undo |
| Saying "Something went wrong" | Say what, and what to do |
| Showing an error in a message that disappears | Put it next to the problem, and keep it there |
| Gray buttons that don't explain | Let people press, then tell them what's missing |
| Adding a chat to everything | Put the help where people work |
| Animating because you can | Give each animation a job |

---

## Files

**References**
- `references/user-flows.md`: when to draw a flow, Garrett's symbols, and how to write one in Mermaid
- `references/product-behavior.md`: attention, levels of experience, extra work, and products that behave with consideration
- `references/microinteractions.md`: triggers, rules, feedback, loops and modes
- `references/state-and-transitions.md`: state machines, keyboard, touch, dragging, and small screens
- `references/error-prevention.md`: validation, messages, undo, empty and loading states, recovery
- `references/complex-screens.md`: filters, search, tables, bulk actions, long forms and dialogs
- `references/ai-interfaces.md`: tools, chat, copilots and agents, uncertainty, and handing over control
- `references/motion-principles.md`: purpose, timing, easing, and reduced motion

**Templates**
- `templates/feature-spec-template.md`: how a screen or a flow behaves
- `templates/microinteraction-spec-template.md`: one small interaction
- `templates/state-inventory-template.md`: which states exist and which are missing

**Examples**
- `examples/interaction-audit-walkthrough.md`: auditing a task list, and choosing a better way to add tasks
- `examples/feature-spec-walkthrough.md`: editing in place, from a vague draft to a spec
- `examples/microinteraction-walkthrough.md`: a favorites button, from idea to test
- `examples/favorite-button.html`: the working button, with a slow and a failing connection to try

## Related Skills

If they're installed, use `design-critique` to evaluate a design, `accessibility-audit` to check it against WCAG, `design-systems` for shared components and tokens, and `journey-mapping` for what happens outside the product.
