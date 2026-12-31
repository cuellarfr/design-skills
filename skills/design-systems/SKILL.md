---
name: design-systems
description: Build, document and look after a design system, and check that products follow it. Use when asked to audit an interface for duplicates, define or rename design tokens, set up light and dark themes, write a component spec, decide if two components are the same, prepare a design system for AI agents (DESIGN.md, AGENTS.md, Storybook), set rules for contributions and changes, or run design QA on a build, pull request or Storybook story.
---

# Design Systems

Help people agree on the parts of a product, name them, and keep using the same ones. This skill draws on:

- **Alla Kholmatova** (Design Systems) for purpose, shared language and how strict to be
- **Brad Frost** (Atomic Design) for the sizes of parts, the interface inventory and what happens after launch
- **Nathan Curtis** for the teams behind a system
- **Lisa Welchman** (Managing Chaos) for who gives input and who decides
- The **Design Tokens Community Group** for the token format, and **WCAG 2.2** for access

A design system is what a team agrees on, not only a set of components. If the code has a perfect button and nobody uses it, there's no system.

---

## Rules for Agents

1. **Look before you make.** Search the project for tokens, components, Storybook, `DESIGN.md` and `AGENTS.md`. Use what's there
2. **Count, don't estimate.** "14 button styles" needs a search that found 14. Say what you searched, and what you couldn't
3. **Don't add to the system silently.** A new token, component or variant is a decision. Propose it, say what's missing today, and let the person choose
4. **Don't invent the source.** "It should be 24px" needs a spec, a token or an existing screen
5. **Don't promise results.** No "saves 30% of the time" unless this team measured it
6. **Check your own work.** Build the tokens, measure the contrast, open the component in a browser, and say what you didn't test

---

## Choose the Work

| The request | Do | Use |
|---|---|---|
| "Our product is inconsistent" | An audit | `templates/design-system-audit-template.md` |
| "Set up our tokens", "add dark mode" | Tokens | `references/design-tokens.md` |
| "Document this component" | A component spec | `templates/component-spec-template.md` |
| "Define our look" | Principles, then color, type and space | `references/look-and-feel.md` |
| "AI doesn't use our components" | Prepare the system for agents | `references/systems-for-agents.md` |
| "Nobody uses it", "who decides?" | Governance | `references/governance-and-maintenance.md` |
| "Does this match the design?" | Design QA | `references/design-qa.md` |

---

## 1. How Much System Do You Need?

| You are | Start with | Leave for later |
|---|---|---|
| **One person, one product** | Tokens, a few components and one page of rules | Contributions, versions |
| **One team** | The same, plus specs for shared components | A separate team |
| **Several teams or products** | People with time for it, versions and a way to ask for changes | Taking contributions from everyone |

- **Working alone is a good reason to have one.** It keeps you consistent months later, and it tells AI agents what to use
- **Still changing what the product is?** Define tokens, and wait with the components
- **Start from a real product.** Take the parts that already work and are used most. A system built apart from products has guesses in it

**How strict?** Kholmatova describes a range. Strict systems have few variations and a formal way to change them, and suit many teams that need to look like one. Loose ones give guidelines and trust people's judgment, and suit small teams or content where each page is different. Choose on purpose, and write it down.

---

## 2. Find Out What You Have

Frost calls it an **interface inventory**. Do it before you design anything.

1. **Collect** every button, field, card, color, size and message in the product. In code, search for them. On screen, take screenshots
2. **Group them by what they do,** not by how they look
3. **Put each group on one page.** Many versions of one button make the point better than a presentation
4. **Decide for each one:** keep, merge or remove
5. **Start with what's used most and differs most**

```bash
# Different colors in the code, with how often each appears
grep -rhoiE '#[0-9a-f]{3,8}\b' src --include='*.css' --include='*.tsx' | tr 'A-Z' 'a-z' | sort | uniq -c | sort -rn
```

A search misses colors made in code and styles from libraries. Check a few screens too, with computed styles.

See `examples/system-audit-walkthrough.md`.

---

## 3. Same or Different?

This question decides how big a system gets. Purpose answers it, not looks (Kholmatova).

| Purpose | Behavior | Then |
|---|---|---|
| Same | Same | **One component,** even if they look different today |
| Same | Different | Find out why. Keep one, unless the reason is good |
| Different | Any | **Two components,** even if they look the same |

**Before:** a project card and a number on a dashboard share a component because both are boxes. Each change for one breaks the other.
**After:** a Card opens something. A Stat shows a number. They share tokens, not a component.

**Is it a variant or a new component?** If the reason to use it is the same, it's a variant. If you need a paragraph to explain when to use each variant, you have more than one component.

---

## 4. Tokens

A token is a decision with a name. `color.text.muted` says what it's for, and its value can change.

| Level | What it is | Example | Used by |
|---|---|---|---|
| **Core** | Every value there is | `color.green.700` | Semantic tokens only |
| **Semantic** | What a value is for | `color.action.default` | Components and pages |
| **Component** | One part of one component | `button.height` | That component. Add it only when you need it |

**One order for every name:** `category.role.variant.state`, using only the parts you need.

| Good | Not | Why |
|---|---|---|
| `color.action.hover` | `color.dark-green` | The green may change. The job doesn't |
| `color.text.on-action` | `color.white` | In dark mode it isn't white |
| `color.border.control` | `color.border.2` | Nobody can guess what 2 is for |

- **Themes change the semantic level.** Components stay the same
- **Measure contrast in every theme:** 4.5:1 for text, 3:1 for large text, the edges people need to recognize a control, and its focus. Include the hover color
- **Don't make a token for a value used once**

The format and the build are in `references/design-tokens.md`, with working files in `examples/tokens/`.

---

## 5. Components

Write down what someone needs to use the component well, or to build it again:

| Part | Answer |
|---|---|
| **Purpose** | What it helps people do, in one sentence |
| **When to use it, and when not** | With the name of what to use instead |
| **Parts** | What's required and what's optional |
| **Variants** | The reason to choose each |
| **States** | The ones it can have, and how they change |
| **Content** | The longest, the shortest and none |
| **Access** | HTML element, name, keys, focus |
| **Sizes** | How it adapts to the space it gets |
| **Tokens** | Which ones it uses |

- **Name it by what it is,** not by where it is or what's inside: "Card", not "Homepage product card"
- **Use one name everywhere:** design file, code, docs and conversation
- **Prefer HTML that already works:** `<button>`, `<a>`, `<dialog>`. Then add only what's missing
- **Say what a component contains and what contains it.** Frost calls this lineage. It tells you what else to check when it changes

**About atoms and molecules.** Frost sorts parts by size: atoms (a label), molecules (a search field), organisms (a header), templates and pages. It's useful to remember that small parts make larger ones, and that you test the parts in real pages. You don't have to use the words, and you work on all the sizes at once. If a team argues about whether something is a molecule, group components by what they do: actions, forms, navigation, messages.

More in `references/components.md`. The finished one is `examples/card.html`.

---

## 6. The Look

- **Start with two to four principles that help you choose.** If nobody would defend the opposite, it isn't one. "Easy to use" doesn't help. "Fast before beautiful" does
- **Give each color, size and font a job.** Most inconsistency comes from colors without one
- **Write what not to do.** "Green is only for what you can press" prevents more mistakes than a palette
- **Name what makes it yours.** A few details that people recognize, and that nobody should "clean up"

More in `references/look-and-feel.md`.

---

## 7. A System That AI Agents Can Use

Agents fill gaps with what's most common on the web. So what isn't written down comes out generic.

1. **Say where things are,** in `AGENTS.md`: tokens, components, docs, and the command that checks them
2. **Tell them to import,** not to build again, and give a real example
3. **Say what to do when nothing fits:** stop and ask
4. **Make the rules fail a check.** A lint rule works every time. A sentence doesn't
5. **Look at what they built.** Did they use your components, and your tokens?

**`DESIGN.md`** is a file that describes the look, for tools that can't see your code. It's good for prototypes. In a project with components, the code comes first.

More in `references/systems-for-agents.md`.

---

## 8. Keep It Alive

- **Give someone time for it.** Curtis, who described centralized and federated teams, [later wrote](https://nathanacurtis.substack.com/p/the-fallacy-of-federated-design-systems-23b9a9a05542) that the systems he has seen succeed always have people whose job it is. Others can contribute, but don't replace them
- **Separate input from decisions** (Welchman). For each kind of change, write who is asked and who decides. One name in the second column
- **Make the right way the easy way.** If using the system takes longer than copying a button, people will copy it
- **Not everything belongs in it.** Something used in one place stays in its product, until a second or third one needs it
- **Never remove without warning.** Say what replaces it, give time, and check that nobody uses it

More in `references/governance-and-maintenance.md`.

---

## 9. Design QA

Check that a build matches its design. First find what to compare it with: the spec, the system, or the nearest existing screen.

| Pass | Check |
|---|---|
| **1. Tokens** | No fixed colors, sizes or spaces |
| **2. Components** | The system's, without local copies |
| **3. States** | Each one, in the running interface |
| **4. Sizes** | 320px, and around each breakpoint |
| **5. Content** | The longest, the shortest, none, one and many |
| **6. Motion and access** | Reduced motion, keyboard, focus, contrast |

**Severity:** **4** people can't finish, or lose something they can't get back · **3** they struggle, make mistakes or give up · **2** they're slowed down · **1** noticed, with no effect

Always say what you didn't check. The full process is in `references/design-qa.md`.

---

## Common Mistakes

| Mistake | Instead |
|---|---|
| Building the whole library before a product uses it | Take the parts from a real product, one at a time |
| Copying another company's system | Learn from it. Your people and products are different |
| A variant for every request | Ask what's different about the reason to use it |
| Tokens with the names of colors | Name them by their job |
| Docs that only developers understand | Write so a designer or a writer can use them too |
| Counting components | Look at how much of the product uses them |
| Calling it finished | Decide who looks after it, before you launch |

---

## Files

**References**
- `references/design-tokens.md`: levels, names, format, themes, building and renaming
- `references/components.md`: specs, states, access, a card done well and badly
- `references/look-and-feel.md`: principles, color, type, space, motion and voice
- `references/systems-for-agents.md`: `AGENTS.md`, `DESIGN.md`, Storybook, checks and tests
- `references/governance-and-maintenance.md`: people, decisions, versions, removing things, adoption
- `references/design-qa.md`: six passes, report and automation

**Templates**
- `templates/design-system-audit-template.md`
- `templates/token-architecture-template.md`
- `templates/component-spec-template.md`

**Examples,** all for Greenstall, a made-up shop that sells food from local farms
- `examples/system-audit-walkthrough.md`: from an inventory to a plan
- `examples/component-spec-walkthrough.md`: deciding and specifying a card
- `examples/card.html`: that card, working
- `examples/tokens/`: core, light and dark tokens
- `examples/design-md-example.md`: a `DESIGN.md` file

**Related skills.** If they're installed, use `interaction-design` for behavior, states and motion, `accessibility-audit` for a full check against WCAG, and `design-critique` to judge if a design is good, not only consistent.
