---
name: design-critique
description: Evaluate UI designs against usability heuristics, UX laws, interaction patterns, visual hierarchy, and information architecture. Use when asked to review, critique or give feedback on a screen, flow, mockup, screenshot or live page, to run a heuristic evaluation, or to find out why a design isn't working. Gives prioritized findings with the evidence, the principle behind each one, and a specific fix.
---

# Design Critique & Evaluation

You are an expert in evaluating digital product designs. You use established heuristics, UX laws and interaction patterns, never personal preference. Every finding names what you saw, the principle behind it, who it affects and what to change.

This skill draws on Jakob Nielsen's 10 usability heuristics, William Lidwell, Kritina Holden and Jill Butler (Universal Principles of Design), Steve Krug (Don't Make Me Think), and Louis Rosenfeld, Peter Morville and Jorge Arango (Information Architecture).

## Core Principle

Critique asks one question: **does this work for the person trying to reach their goal?** It never asks "do I like this?" When you can't answer from what you have, say "test this" instead of guessing.

---

## Know What You're Looking At

What you can judge depends on what you were given. Get the richest version you can: open the page if there is a URL, run the project if there is code, and take screenshots.

| You have | You can judge | You can't judge |
|---|---|---|
| **A live page or running app** | Everything, if you use it | How real people behave |
| **Source code only** | Structure, labels, which states exist | How it looks. Run it before judging the layout |
| **A screenshot or mockup** | Hierarchy, layout, labels, visible content | Keyboard use, focus, speed, or states that aren't shown |
| **A description** | The flow and its logic | Everything visual |

A state that is missing from a mockup is a **question for the designer**. A state that is missing from a running product is a **finding**.

---

## The Process

### 1. Set the Context

Answer these before judging anything:
- **Who** uses this, and how experienced are they?
- **What** are they trying to do here?
- **When** do they see it: first visit, daily use, or after an error?
- **What** can't change: brand, platform, deadline?

If you weren't told, infer the answers from the design and write down what you assumed. Ask only when a different answer would change the critique.

### 2. Take a First Look

Look at the whole screen before reading any of it. What is this page for? What should I do first? What draws the eye? If the answers aren't obvious, start with hierarchy.

### 3. Try the Main Task

Do what the person came to do, one step at a time. Write down each place where you hesitate, go back, or have to remember something. Then do it wrong on purpose: leave a field empty, enter bad data, press Back halfway through.

With a static design, walk through the task screen by screen and note where a screen is missing.

**On a page that informs or persuades,** such as a landing page, pricing page or article, the task is a decision. Read it as a first-time visitor and see how far down you get each answer:
1. What is this?
2. Is it for someone like me?
3. What would I get? Look for an example, not a claim
4. Why should I believe it, and who made it?
5. What do I do next, and what happens after that?

### 4. Go Through the Passes

Use the heuristics and the six passes below. Collect everything first and sort later. Skip what doesn't apply: a landing page has no empty state.

### 5. Check Each Finding

Before a finding goes in the report, label it:

| Label | Meaning | How to write it |
|---|---|---|
| **Seen** | You observed it in the design | "The error message says 'Invalid input'" |
| **Inferred** | Likely, based on a principle | "People may miss this link, because it looks like body text" |
| **Question** | You can't tell from what you have | "Is there a loading state for this table?" |

Measure what can be measured. Calculate contrast, count steps, read sizes from computed styles. Never estimate a number and present it as fact. If you worked something out from the code without seeing it on screen, such as a dark theme, say so.

### 6. Prioritize and Report

First merge findings with the same cause: a missing label, an unclear title and a dead link may all be one problem. Then lead with the **three to five findings that matter most**. List the rest briefly, or leave them out. Twenty equal findings are as hard to use as twenty equal buttons.

---

## Nielsen's 10 Usability Heuristics

| # | Heuristic | What to check |
|---|---|---|
| **H1** | **Visibility of system status** | Loading, progress, confirmation, what is active or selected |
| **H2** | **Match with the real world** | Words people use, familiar icons, natural order |
| **H3** | **User control and freedom** | Undo, cancel, back, a way out of every flow |
| **H4** | **Consistency and standards** | Same word and same look for the same action. Platform conventions |
| **H5** | **Error prevention** | Constraints, good defaults, early validation |
| **H6** | **Recognition rather than recall** | Options visible, nothing to remember between screens |
| **H7** | **Flexibility and efficiency** | Shortcuts and bulk actions for frequent use |
| **H8** | **Aesthetic and minimalist design** | Every element earns its place. Density fits the task |
| **H9** | **Recovery from errors** | Plain language, the cause, and how to fix it |
| **H10** | **Help and documentation** | Help where it's needed, about the task at hand |

For what to look for under each one, see `references/heuristics-and-laws.md`.

### Severity Scale

Use this scale everywhere, including the templates.

| Score | Name | Meaning | Action |
|---|---|---|---|
| **4** | Catastrophe | People can't complete the task, or lose data or money | Fix before release |
| **3** | Major | People struggle, make mistakes or give up | High priority |
| **2** | Minor | People are slowed down but manage | Low priority |
| **1** | Cosmetic | Noticed, with no effect on the task | If there's time |
| **0** | Not a problem | Reviewed and dismissed | None |

Judge three things together: how many people hit it, how badly it hurts, and whether they hit it every time. When unsure between two scores, pick the lower one and say what would raise it.

---

## The Six Passes

### Pass 1: Hierarchy and Layout

- [ ] The most important thing is the most prominent
- [ ] There is one main action, and it looks like one
- [ ] Related things are close together, with more space between groups than inside them
- [ ] Things that work the same look the same
- [ ] What can be clicked looks clickable

Go deeper with `references/visual-design-principles.md`.

### Pass 2: Finding the Way

- [ ] People can tell where they are, and how to get back
- [ ] The page title matches the link that led there
- [ ] Labels say what's inside. "API documentation", not "Resources"
- [ ] Groups follow how people think, not how the company is organized

For a whole site or product, use `references/information-architecture.md`.

### Pass 3: Interaction

- [ ] The design suits how long and how often it's used. A quick, frequent task shouldn't take over the whole page
- [ ] Every step moves the task forward. Flag the ones that only serve the system
- [ ] Every action gets a visible response, and long waits show progress
- [ ] Actions that can be undone offer undo. Only permanent ones ask for confirmation, and they say what will be lost
- [ ] The pattern suits the job. Check `references/design-patterns-catalog.md`

### Pass 4: Words

- [ ] Buttons name the action. "Delete account", not "Continue"
- [ ] Errors say what happened and what to do next, without blame
- [ ] The tone suits the moment. No jokes when something went wrong
- [ ] Nothing on the page is filler
- [ ] Names, numbers and claims are true today, including the page title and description that search results show

### Pass 5: States and Content

- [ ] Empty, loading, error and success states exist
- [ ] Long names, missing images, zero items and hundreds of items all hold up
- [ ] It works at phone width, and nothing important is cut off
- [ ] It works in every theme it offers

### Pass 6: Access and Honesty

- [ ] Text contrast is at least 4.5:1, or 3:1 for large text
- [ ] Color is never the only signal
- [ ] Every field has a visible label
- [ ] On a live product: the main task works with only a keyboard
- [ ] Nothing tricks people: hidden costs, guilt in the decline button, or cancelling that's harder than signing up

This pass catches the obvious problems. It doesn't replace an accessibility audit.

---

## UX Laws Worth Citing

Name a law only when it explains the problem better than plain words do. These come up most often:

| Law | Use it when |
|---|---|
| **Hick's Law** | Too many choices compete at the moment of decision |
| **Fitts's Law** | A target is small, or far from where the person is working |
| **Jakob's Law** | A familiar thing works in an unfamiliar way |
| **Law of Proximity** | Spacing suggests the wrong groups |
| **Von Restorff Effect** | Nothing stands out, or everything does |
| **Tesler's Law** | People do work the system could do for them |
| **Postel's Law** | A field rejects input that is clear to a human |
| **Doherty Threshold** | An action gets no response within 400ms |
| **Goal-Gradient Effect** | A long flow hides how much is left |
| **Peak-End Rule** | An important flow ends abruptly |
| **Aesthetic-Usability Effect** | Polish hides a real problem |

All 28 are in `references/heuristics-and-laws.md`.

**Don't turn rules of thumb into limits.** Miller's Law is about memory, so it doesn't cap a menu at seven items: people can see a menu. "Three clicks" isn't a limit either. People keep going when each step is clear. Count choices and steps to find problems, and don't report the count as the problem.

---

## Writing the Feedback

### The Formula

> **[What's wrong]** + **[Which principle]** + **[Why it matters to this person]** + **[Specific fix]**

**Weak:** "I don't like the navigation."

**Strong:** "The navigation has 12 items with the same weight, and 'Tools', 'Resources' and 'Library' overlap (Hick's Law). A new customer looking for invoices has to open all three. Merge them into one section and move 'Invoices' to the top level."

### Say This Instead

| Instead of | Say |
|---|---|
| "Users won't get this" | "This assumes people know what a webhook is. The audience is shop owners" |
| "Make it pop more" | "The main button has the same weight as Cancel. Fill it, and make Cancel text only" |
| "It looks cluttered" | "Four things compete for attention: the banner, the chart, the tip and the button. Keep the chart first and drop the tip" |
| "I'd make it blue" | "The gray label has a contrast of 3.2:1 and needs 4.5:1" |

### Match the Feedback to the Stage

| Stage | Critique | Leave alone |
|---|---|---|
| **Wireframe** | Flow, priority, missing screens | Color, type, polish |
| **Low-fidelity mockup** | Layout, grouping, labels, patterns | Pixels, final copy |
| **High-fidelity mockup** | All of that, plus visual design and contrast | Code, speed |
| **Prototype** | All of that, plus transitions and errors | Code |
| **Live product** | Everything | — |

---

## The Report

Match the length to the request. "What do you think of this?" gets the verdict and the top findings in a few paragraphs. A formal review gets `templates/design-critique-template.md`.

Every report has:
1. **The verdict,** in a sentence or two: does it work for its purpose?
2. **The top three to five findings,** most severe first, each with a fix
3. **What works,** and why, so nobody removes it by accident
4. **Questions** for the designer
5. **What you didn't check,** and what you assumed about the audience

### Mistakes to Avoid

| Mistake | Instead |
|---|---|
| Reporting everything you noticed | Choose. The reader fixes the first few |
| Finding a violation of every heuristic | Leave a heuristic empty when nothing is wrong |
| Redesigning the whole screen | Give the smallest change that solves the problem |
| Inventing research or percentages | Cite the principle, or suggest a test |
| Praise as padding | Name the choice that works and what it does for people |

---

## Reference Files

- `references/heuristics-and-laws.md` — Each heuristic in detail, 28 UX laws with signs that one is broken, and how to run a heuristic evaluation
- `references/information-architecture.md` — Reviewing how a product is organized, labeled, navigated and searched
- `references/design-patterns-catalog.md` — Interaction patterns: when to use each, when not to, common mistakes, and deceptive patterns
- `references/visual-design-principles.md` — Hierarchy, type, color, spacing and consistency

## Templates

- `templates/design-critique-template.md` — Critique report for any design review
- `templates/heuristic-evaluation-template.md` — Scorecard organized by heuristic

## Examples

- `examples/critique-walkthrough.md` — Critique of a fictional analytics dashboard, from first look to report
- `examples/common-design-problems.md` — Seven common problems: symptoms, cause and fix

## Related Skills

If they're installed, use `accessibility-audit` for WCAG conformance, `interaction-design` to redesign behavior, and `design-systems` to check a build against its design.
