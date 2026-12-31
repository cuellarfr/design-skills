# Governance and Maintenance

Who decides, how things get in and out, and how to know if the system is used.

## People

| Model | How it works | Risk |
|---|---|---|
| **Solitary** | One team or person makes it for their own product, and others may use it | It only fits that product |
| **Centralized** | A team makes it for everyone | Far from real work, or too busy to answer |
| **Federated** | People from several teams make it together | Nobody has time for it |

These come from Nathan Curtis, in 2015. Curtis later [corrected the last one](https://nathanacurtis.substack.com/p/the-fallacy-of-federated-design-systems-23b9a9a05542): in Curtis's experience, systems that work always have people with time for them, and contributions come on top. So:

1. **Name who looks after it,** with hours in their week. It can be one person
2. **Then ask for contributions,** starting with fixes and docs
3. **Keep those people close to real products.** They should build something with the system regularly

**Working alone?** You're all the roles. Keep the parts that help you in six months: a list of changes, names with reasons, and rules for agents.

## Input Isn't a Decision

Many arguments continue because everyone was asked, and nobody knows who decides. Lisa Welchman suggests a table that separates the two:

| Change | Who gives input | Who decides |
|---|---|---|
| New component | Teams that need it, accessibility | [One name] |
| Change to a color or a font | Brand, product designers | [One name] |
| Remove something | Everyone who uses it | [One name] |
| Exception for one product | System team | [That product's lead] |
| Words and names | Writers, support | [One name] |

- **One person or role in each row,** close to the subject. Not a committee
- **Tell people which column they're in** before you ask
- **When the answer is no, say why,** and what they can do instead

## When Something Is Missing

This path is based on [Brad Frost's](https://bradfrost.com/blog/post/a-design-system-governance-process/):

```mermaid
flowchart TD
  A[I need something] --> B{Does the system have it?}
  B -->|Yes| C[Use it]
  B -->|Almost| D[Talk to who looks after it]
  B -->|No| D
  D --> E{Will others need it?}
  E -->|Not now| F[Make it in the product, with system tokens]
  E -->|Yes| G[Make it for the system]
  F -.->|A second or third product needs it| G
```

- **People can't wait weeks.** If the system can't make it now, the product makes its own, and tells you
- **Keep a list of these.** Frost calls them snowflakes. It shows what to add next

**Before you add something:**

- [ ] It has one purpose, and nothing in the system does it
- [ ] At least two real places need it now, or three if you aren't sure
- [ ] It has a spec, all its states, and it works with a keyboard
- [ ] Someone will look after it

## Versions

If other teams install the system, use [semantic versions](https://semver.org/):

| Version | When | Example |
|---|---|---|
| **Major** (2.0.0) | People have to change something | Removing an option, renaming a token |
| **Minor** (1.3.0) | Something new, and nothing breaks | A variant |
| **Patch** (1.2.1) | A fix | A focus outline that didn't show |

**Changes in looks are the difficult ones.** A new padding doesn't break the code, but it can break a page. If people have to check their screens, say so at the top.

**Write changes for the people who use it:**

**Before:** "Refactored Button internals (#412)"
**After:** "Buttons are 4px taller, so they're easier to press. Check toolbars, where they may not fit."

## Remove Something

1. **Find who uses it.** Search their code, don't ask
2. **Have the replacement ready**
3. **Mark it as old** in the docs, the code and the design file, with what to use now
4. **Help people change:** steps, a script, or do it for them
5. **Give a date** that they can meet
6. **Remove it when nobody uses it.** If someone still does, find out why

## Is It Used?

| Question | How to find out |
|---|---|
| How much of the product uses it? | Count system components and local ones in the code |
| Are the tokens used? | Count fixed values. Look at the trend |
| What do people change from outside? | Search for styles added to system components |
| What do they build instead? | Read their list of own components |
| Can they find things? | Watch someone new build a screen |

Compare with your own last count. There's no percentage that's right for everyone.

**When people don't use it, ask what happened** the last time they tried. Usually it was missing something, hard to find, or slower than copying. Making it mandatory fixes none of these.

## Regular Care

| When | Do |
|---|---|
| **Each change** | Update the docs and the list of changes together |
| **Each month** | Read what people asked for. Look at local copies |
| **Twice a year** | Compare the system with the real product. Remove what nobody uses |
| **When the team changes** | Name who looks after it now |

**Signs that it's dying:** docs that don't match the product, questions without an answer, teams with their own version, and no name when you ask who's responsible.

## Is It Worth It?

To ask for time, show what you have today: the page with all the buttons, the same bug fixed five times, the hours a change of color took. Use your own numbers, and don't borrow another company's.
