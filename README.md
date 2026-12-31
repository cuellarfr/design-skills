# Design Skills for AI Agents

Seven skills for the design work before and after the screen: deciding what to build, understanding the people it's for, and checking if it works.

They work with [Claude Code](https://code.claude.com/docs/en/overview), [Codex](https://openai.com/codex/), [Grok Build](https://grok.com/product/build) (formerly Cursor) and many other AI agents. Each one gives your agent methods from established books and frameworks, with the authors credited, and rules to show its evidence instead of making things up.

Each skill has a main `SKILL.md` file that works alone, plus `references/`, `templates/` and `examples/` that the agent opens when it needs them.

Made by [Carlos Cuellar](https://cuellar.fr/about), a lead product designer. See them at [skills.cuellar.fr](https://skills.cuellar.fr).

## Skills

### UX Research
Choose the right method, write the plan and materials, and turn real transcripts and test results into findings a team can act on.

Built for agents, which can't interview anyone. It never invents participants or quotes, traces every finding back to the people behind it, and reports who doesn't fit. Also covers consent, privacy, and including disabled people in every study. Draws on Erika Hall, Steve Krug, Teresa Torres, Indi Young, Steve Portigal, Caroline Jarrett, Tomer Sharon, Donna Spencer and the LUMA Institute.

**Key references:** 15 research methods with what each one can't tell you, interviewing and deep listening, usability testing with SUS scoring, surveys, tests of demand before building, affinity mapping and thematic analysis, personas, weekly customer interviews, and short workshops for making sense of findings.

`17 files` · `~2,400 lines`

### Design Critique & Evaluation
Review a screen, flow, mockup or live page, and get prioritized findings with evidence and a specific fix for each.

A six-step process built for agents: set the context, take a first look, try the main task, go through six passes, check the evidence, and report the three to five findings that matter most. It separates what was seen from what was inferred, and says what couldn't be checked. Grounded in Nielsen's 10 heuristics, Lidwell, Holden and Butler's Universal Principles of Design, Krug's Don't Make Me Think, and Rosenfeld, Morville and Arango's information architecture.

**Key references:** Heuristics and 28 UX laws with signs that each one is broken, information architecture review (organization, labeling, navigation, search), 46 interaction patterns with when to use them and when not to, deceptive patterns, visual design principles (hierarchy, typography, color, spacing).

`9 files` · `~1,800 lines`

### Accessibility Audit
Find and fix what stops disabled people from using a page, component or flow, and check it against WCAG 2.2.

Tests in five layers: scan, keyboard, names and states, look, and the whole task. Agents say how they know each thing, keep WCAG failures apart from good practice, and never claim that a page "passes". The report ends with what a person still has to test. Grounded in WCAG and WebAIM, and in the work of Horton and Quesenbery, Kalbag, Byrne-Haber, and Friedman.

**Key references:** All 55 level A and AA criteria grouped by task, what isn't a WCAG failure, 14 common problems with code before and after, tests with axe and Playwright, screen reader commands, good practice beyond WCAG, rules for coding agents, a checkout page to audit, broken and fixed, with real test results.

`11 files` · `~1,500 lines`

### Journey Mapping
Turn research into journey maps and service blueprints, and help a team act on them.

Starts from what the team has to decide, then picks the map that fits. Every cell has a source, guesses are marked, and gaps stay empty instead of being filled with something plausible. Agents build a table first, then a web page you can share or print. Grounded in the work of Kalbach, Polaine, Løvlie and Reason, Shostack, Gray, and Young.

**Key references:** Journey maps (stages, rows, feelings with evidence, future maps), service blueprints (lanes, finding causes, testing and measuring), experience maps, empathy maps, mental model diagrams and ecosystem maps, building maps in Markdown, HTML and Mermaid, a two-hour workshop plan, a full example from six interviews to three changes.

`13 files` · `~1,500 lines`

### Design Systems
Build, document and look after a design system, and check that products and AI agents follow it.

Starts by counting what a product has, then groups it by purpose to decide what to keep, merge or remove. Agents search before they build, propose new parts instead of adding them silently, and measure contrast instead of assuming it. Grounded in the work of Kholmatova, Frost, Curtis, Welchman, and the Design Tokens Community Group.

**Key references:** Design tokens (levels, names, the 2025.10 format, themes, build), component specs, a working card with an accessible link and button, principles, color and type, systems for AI agents (AGENTS.md, DESIGN.md, Storybook, lint rules, how to test them), who gives input and who decides, versions and removals, design QA in six passes.

`17 files` · `~2,000 lines`

### UX Strategy
Decide what to build and why, and connect design work to business results.

Starts from the decision the team has to make, then uses only the frameworks that help. It labels each claim as known, assumed or unknown, looks up competitor facts instead of guessing them, and ends with a recommendation that includes what not to do. Grounded in the work of Torres, Kalbach, Ulwick, Levy, Gothelf and Seiden, Patton, and Papanek.

**Key references:** Outcomes and Opportunity Solution Trees, Jobs to Be Done (job maps, desired outcomes, switch interviews), competitive analysis (comparison matrix, value innovation, positioning maps), value proposition design (canvas, ten types of tests, business models), metrics (HEART, North Star, funnels), story maps, ethical strategy (harm, access and incentives).

`14 files` · `~2,500 lines`

### Interaction Design
Decide and specify how a product behaves, before or after it's built.

Starts with objects and actions, then covers flows, states, waiting, mistakes, and every way of using a product, including AI features. Agents use the interface and break it on purpose before they judge it, and say what they tested and what they assumed. Grounded in the work of Cooper, Saffer, Johnson, Prater, Clark and Kindred, Noessel, Friedman, Head, Lichaw, Garrett, and Harel.

**Key references:** User flows (with Garrett's symbols, in Mermaid), state machines, keyboard, touch and dragging, undo or confirm, validation and error messages, loading and recovery, filters, tables and bulk actions, AI tools, chat, copilots and agents, motion and reduced motion, feature specs (template and worked example), a working favorites button to try with a slow or failing connection.

`16 files` · `~2,000 lines`

### Looking for UX writing?
This collection used to include a copy of the [UX Writing Skill](https://github.com/content-designer/ux-writing-skill) by content-designer. The original is actively maintained, so install it from there:

```bash
npx skills add content-designer/ux-writing-skill
```

## Installation

### Any agent — `npx skills`

```bash
npx skills add cuellarfr/design-skills
```

This works with Claude Code, Codex, Grok Build, OpenCode and [more than 70 other agents](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). It finds the agents you have, and lets you choose which skills to install.

```bash
# List available skills before installing
npx skills add cuellarfr/design-skills --list

# Install a specific skill
npx skills add cuellarfr/design-skills --skill design-critique

# Install globally (available across all projects)
npx skills add cuellarfr/design-skills -g

# Install to a specific agent
npx skills add cuellarfr/design-skills -a claude-code
```

### Claude Code — as a plugin

All seven skills also ship as a single Claude Code plugin, which keeps them updatable through `/plugin` and namespaces them under `design-skills:`.

```
/plugin marketplace add cuellarfr/design-skills
/plugin install design-skills@design-skills
```

Claude loads the right skill for what you're working on. You can also call one directly:

```
/design-skills:accessibility-audit
```

## Skill Architecture

Each skill lives under `skills/` and follows a consistent structure:

```
skills/skill-name/
├── SKILL.md              # Main skill file (200-350 lines)
│                          # Standalone — works without reference files
│                          # Contains frameworks, tables, checklists, quick references
│
├── references/            # Deep reference material (loaded on demand)
│   ├── topic-a.md         # Detailed coverage of a specific area
│   └── topic-b.md         # Each file is self-contained
│
├── templates/             # Fillable templates for deliverables
│   ├── report-template.md
│   └── checklist-template.md
│
└── examples/              # End-to-end walkthroughs
    ├── walkthrough.md      # Full worked example with fictional product
    └── scenarios.md        # Decision scenarios with rationale
```

**Design principles for these skills:**
- **Opinionated defaults** — Specific numbers, benchmarks, and rubrics rather than "consider..." language
- **Actionable over theoretical** — Every principle includes a concrete recommendation
- **Before/after examples** — Show what bad and good look like, with scoring
- **Progressive depth** — Main file is comprehensive standalone; reference files go deeper
- **Grounded in sources** — Built from established books and frameworks, not invented heuristics

## Author

Design Skills is a personal project by [Carlos Cuellar](https://cuellar.fr/about). There's more work and writing at [cuellar.fr](https://cuellar.fr).

## License

[MIT](LICENSE)
