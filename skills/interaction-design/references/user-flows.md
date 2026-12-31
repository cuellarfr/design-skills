# User Flows

How to draw the path through a feature before designing its screens. The symbols come from Jesse James Garrett's [Visual Vocabulary](http://www.jjg.net/ia/visvocab/) (2002), a small set for showing structure and flow.

A user flow shows the screens and the choices between them. It doesn't show how people feel, what happens outside the product, or what staff do. For that, use the `journey-mapping` skill if it's installed.

## When to Draw One

| Situation | Draw |
|---|---|
| Several screens, with choices or errors between them | A user flow |
| One element with several states | A state diagram. See `state-and-transitions.md` |
| Where everything lives | A site map: boxes and plain lines |
| Three screens in a row, with no choices | Nothing. A list is enough |

## Steps

1. **Name the goal and both ends.** "Someone with an invite joins the team." Where do they start, and how do they know they're done?
2. **Write the shortest path that works.** Screens and actions only
3. **Add each choice.** What does the system check, and what happens for each answer?
4. **Add what goes wrong:** wrong input, no permission, expired link, no connection, leaving halfway
5. **Check every end.** Each one should be the goal, or offer a way forward
6. **Look for what to remove.** Can the system decide something it's asking people?

**Before:** Open invite → Create account → Join team
**After:** the same path, plus what happens if the link expired, if they already have an account, or if they signed up with another email. Those are the cases that turn into support tickets.

## Symbols

You can draw almost any flow with these:

| Symbol | Meaning |
|---|---|
| **Rectangle** | A page or screen. It's what people see at once, not a file or a component |
| **Arrow** | The way people usually go. They can still go back |
| **Arrow with a crossbar at the start** | There's no going back, for example after deleting something |
| **Diamond** | A decision point. After someone acts, **the system** decides what they get |
| **Dashed line** | A path that only appears if a condition is met |
| **Rounded rectangle around screens** | A group with something in common, such as a pop-up window |

**A diamond isn't a choice the person makes.** If someone can choose between two buttons, draw two arrows from the screen and label them. The diamond is for "Is the password right?"

For complicated logic, Garrett has more:

| Symbol | Meaning |
|---|---|
| **Triangle** (conditional branch) | The system shows one of several paths, before people act |
| **Trapezoid** (conditional selector) | The system shows any number of paths, such as search results |
| **Circle** (cluster) | Several paths shown together for one condition |
| **Half circle** (concurrent set) | One action with several results at once |
| **Dashed rounded rectangle** (conditional area) | Screens that need a condition, such as being signed in |
| **Rectangle with cut corners** (flow area or reference) | Steps used again elsewhere, such as signing in |
| **Square brackets** (continuation point) | The diagram goes on elsewhere |
| **Page with a folded corner** | A file, such as a PDF |
| **Stacked pages or files** | Several that work the same way |

Few people know these by heart. If you use them, add a key.

## Draw It With Mermaid

Agents can write flows as text, and many tools show them as diagrams.

```mermaid
flowchart TD
  start([Opens the invite link]) --> valid{Is the link still valid?}
  valid -->|No| expired[Link expired]
  expired -->|Asks for a new one| sent([Sees that the team was asked])
  valid -->|Yes| account{Is this email registered?}
  account -->|No| create[Create account]
  account -->|Yes| signin[Sign in]
  create -->|Submits| check{Is everything filled in correctly?}
  check -->|No| create
  check -->|Yes| team
  signin -->|Signs in| team([Team page, with a welcome])
```

| To show | Write |
|---|---|
| A screen | `id[Name]` |
| The start or an end | `id([Name])` |
| A system decision | `id{Question?}` |
| A path | `a -->\|What happens\| b` |
| A path that isn't always there | `a -.->\|Only for admins\| b` |
| A group | `subgraph Name` … `end` |

- Mermaid doesn't have all of Garrett's symbols. Use words on the arrows instead
- Put text with parentheses or quotes inside `"…"`, or it may not render
- Render it before you hand it over. If you can't, say so
- If it has more than about 15 boxes, split it

## Check It

- [ ] Every diamond is a question the system can answer, with a label on each way out
- [ ] Every screen can be reached, and has a way forward
- [ ] Errors go somewhere useful, and keep what people typed
- [ ] It includes people who come back later, or from another device
- [ ] No buttons, fields or layout. Those belong in the wireframe
- [ ] Someone who wasn't involved can follow it aloud

Then specify each screen with `templates/feature-spec-template.md`.
