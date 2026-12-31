# Heuristics and UX Laws: Detailed Reference

## Part 1: Nielsen's 10 Heuristics — Expanded

The ten names are Jakob Nielsen's. The explanations are ours. For the originals, see [10 Usability Heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/). Many of the laws in the other parts are covered in Universal Principles of Design, by William Lidwell, Kritina Holden and Jill Butler.

### H1: Visibility of System Status

People can tell what the product is doing, and whether their last action worked.

**What to look for:**
- After every user action, is there visual feedback?
- Do loading states show progress (determinate) or activity (indeterminate)?
- Is the currently selected/active item highlighted?
- Do forms show which step the user is on?
- After submission, is there a clear success or failure message?
- Does the system show when it's processing?

**Common violations:**
- Button clicked but nothing visible happens for 2+ seconds
- Form submitted but no confirmation
- Active navigation item not highlighted
- File uploading with no progress indicator
- Background task running with no notification

**Benchmark (Doherty Threshold):** System feedback should appear within 400ms. If an action takes longer, show a loading state immediately.

---

### H2: Match Between System and Real World

The product uses the words and order its users would use, not the ones the team or the database uses.

**What to look for:**
- Does the interface use words users would use?
- Are icons recognizable without labels?
- Is content ordered in a logical, natural way?
- Do metaphors match real-world equivalents?
- Are dates, currencies, and formats localized?

**Common violations:**
- Technical jargon: "Null reference exception" instead of "We couldn't open this file"
- Internal terminology: "SKU" when users say "product"
- Alphabetical ordering when users think in categories
- Unfamiliar icons without text labels
- Developer-facing field names: "fname" instead of "First name"

**Test:** Show labels to 5 users and ask what they'd expect to find. If 3+ guess wrong, rename it.

---

### H3: User Control and Freedom

People press the wrong thing. They can get out, go back or undo it without starting over.

**What to look for:**
- Can users undo their last action?
- Can users cancel mid-flow and return to where they were?
- Can users go back to the previous step?
- Can users close/dismiss overlays and modals?
- Can users edit what they've already submitted?

**Common violations:**
- No undo after deleting an item
- Wizard with no "Back" button
- Modal with no close button or Escape support
- Confirmation step with no "Edit" option
- Auto-advancing carousel with no manual control

---

### H4: Consistency and Standards

The same thing looks, reads and works the same everywhere, and matches what people know from other products.

**What to look for:**

**Internal consistency (within the product):**
- Same action, same label everywhere ("Delete" not sometimes "Remove")
- Same component, same behavior everywhere
- Same visual treatment for same element type
- Same placement for recurring elements (search, profile, notifications)

**External consistency (with the ecosystem):**
- Standard icons (gear = settings, magnifying glass = search)
- Standard patterns (logo top-left links to home, swipe to delete on mobile)
- Platform conventions (iOS back button top-left, Android bottom navigation)
- Web conventions (blue underlined text = link, asterisk = required)

**Common violations:**
- "Save" in one place, "Submit" in another for the same action
- Different icon styles mixed on the same page
- Non-standard gesture for a standard action
- Primary button placement changing between screens

---

### H5: Error Prevention

The best error message is the one nobody needs. Make the mistake hard to make.

**Two types of errors to prevent:**

**Slips** (unintentional actions):
- Undo for anything that can be reversed (Gmail's "Undo Send")
- Confirmation only for permanent actions, naming what will be lost ("Delete 3 files permanently?")
- A submit button that stays active and points to what's missing. A disabled one doesn't say why
- Smart defaults that pre-fill likely values
- Physical separation of destructive and constructive actions

**Mistakes** (wrong mental model):
- Constraints that make wrong input impossible (date picker vs. text field)
- Inline validation before submission
- Clear labels that prevent misunderstanding
- Examples showing expected format
- Preview before committing

---

### H6: Recognition Rather Than Recall

People can see what they need when they need it, without having to remember it from another screen.

**What to look for:**
- Are all available options visible (or easily accessible)?
- Does the system show previously entered data when editing?
- Are recently used items available for quick access?
- Are instructions visible at the point of need?
- Does the interface carry forward context from previous steps?

**Common violations:**
- Requiring users to remember a code or ID from a previous screen
- Filter settings that reset when returning to a list
- "Refer to the documentation" instead of inline help
- Search without recent/suggested queries
- Form that doesn't remember user's previous entries

---

### H7: Flexibility and Efficiency of Use

Beginners can follow the obvious path, and people who use it every day have a faster one.

**What to look for:**
- Are keyboard shortcuts available for frequent actions?
- Can users customize or personalize their workspace?
- Are there shortcuts for power users (bulk actions, quick filters)?
- Is there a balance between guided flow (novice) and direct access (expert)?
- Can users set defaults and preferences?

**Implementation spectrum:**
- **Novice:** Step-by-step wizards, tooltips, guided flows
- **Intermediate:** Shortcuts visible, direct navigation, saved preferences
- **Expert:** Keyboard shortcuts, command palette, customizable workflows, API access

---

### H8: Aesthetic and Minimalist Design

Everything on the screen helps with the task. Each extra item makes the important ones harder to see.

**What to look for:**
- Does every element serve a purpose?
- Is information density appropriate for the context?
- Is the visual design supporting or competing with the content?
- Are decorative elements adding value or just noise?
- Is the most important information the most visually prominent?

**The Krug test:** For every element, ask "Can I remove this?" If the answer is yes, remove it. Then ask again.

**Red flags:**
- So many text sizes that the levels can't be told apart
- Several accent colors with no clear meaning
- Competing calls to action (multiple buttons vying for attention)
- Marketing copy in task-oriented flows
- Decorative images that don't convey information

---

### H9: Help Users Recognize, Diagnose, and Recover from Errors

When something fails, people learn what happened and what to do next, in words they understand.

**Good error message formula:**
1. **What happened** — in plain language
2. **Why** — if it helps the user understand
3. **How to fix it** — specific action to take
4. **One-click recovery** — button/link to fix it directly

**Examples:**

| Bad | Good |
|---|---|
| "Error 500" | "We couldn't load your orders. The problem is on our side. Try again in a few minutes." |
| "Invalid input" | "Email address needs an @ symbol — for example, name@company.com" |
| "Forbidden" | "You don't have permission to view this page. Contact your admin to request access." |
| "Network error" | "Couldn't save — check your internet connection and try again." |

---

### H10: Help and Documentation

The best products don't need instructions. When people do need help, they can find it where they're stuck, and it gives them short steps for the task they're doing.

**What to look for:**
- Is contextual help available at the point of need?
- Is the help searchable?
- Is it task-oriented (not feature-oriented)?
- Are there concrete examples?
- Is it accessible without leaving the current flow?

**Hierarchy of help:**
1. **Self-evident design** — no help needed (best)
2. **Inline hints** — tooltips, placeholder examples, helper text
3. **Contextual help** — ? icon that expands relevant help
4. **Guided tour** — step-by-step onboarding for new users
5. **Documentation** — searchable knowledge base (last resort)

---

## Part 2: 28 UX Laws — Organized by Design Domain

### Perception and Visual Processing

| Law | Core principle | Design application | Sign it's broken |
|---|---|---|---|
| **Law of Proximity** | Near things are grouped | Space related items close; separate unrelated items | Related elements are far apart; unrelated elements are close |
| **Law of Similarity** | Similar things are grouped | Style same-function elements identically | Same-function elements styled differently; different-function elements styled the same |
| **Law of Common Region** | Bordered things are grouped | Use containers, cards, backgrounds for grouping | No visual containers for related content; ambiguous grouping |
| **Law of Uniform Connectedness** | Connected things are related | Lines, arrows, shared color show relationship | Lines or shared color join things that aren't related |
| **Law of Prägnanz** | Simple interpretation wins | Reduce ambiguity; make the simplest reading the correct one | Unnecessary complexity; users can't grasp the layout quickly |
| **Selective Attention** | We filter out irrelevant stimuli | Guide attention; avoid banner-blindness zones; highlight changes | Critical elements lost in noise; banner-blindness-prone placement |

### Cognition and Memory

| Law | Core principle | Design application | Sign it's broken |
|---|---|---|---|
| **Cognitive Load** | Mental capacity is finite | Reduce extraneous load; chunk information; provide defaults | People stop to work out the interface instead of the task |
| **Miller's Law** | Working memory holds only a few items | Group what people must remember into small chunks. This doesn't limit lists they can see | People must hold many separate items in mind, such as a long code to copy |
| **Working Memory** | Fades in 20-30 seconds | Don't require cross-screen memorization; carry data forward | Info from one screen needed on another without carry-over |
| **Mental Model** | Users expect what they already know | Match structure to user expectations, not org chart | Organization follows internal structure, not user logic |
| **Cognitive Bias** | Decisions are not rational | Account for anchoring, framing, confirmation bias in design | Framing or a preset choice steers people against their interest |

### Decision Making

| Law | Core principle | Design application | Sign it's broken |
|---|---|---|---|
| **Hick's Law** | More options = slower decisions | Limit visible choices; use progressive disclosure | Many options with equal weight at the moment of decision |
| **Choice Overload** | Too many options paralyzes | Filter and sort first; recommend defaults; enable comparison | Options presented without ability to compare or filter |
| **Occam's Razor** | Simplest solution wins | Remove until you can remove no more | Two controls do the job of one |
| **Paradox of Active User** | Users skip instructions | Design to be self-evident; provide guidance in-context | Design depends on users reading docs before using |

### Interaction and Timing

| Law | Core principle | Design application | Sign it's broken |
|---|---|---|---|
| **Fitts's Law** | Size and distance affect targeting | Large targets, close to cursor; corners/edges on desktop | Small click targets; important buttons far from current focus area |
| **Doherty Threshold** | Feedback within 400ms keeps people engaged | Show immediate feedback; use skeleton screens; optimistic UI | Actions without visible feedback within 400ms |
| **Parkinson's Law** | Tasks expand to fill time | Set expectations; autofill; reduce form length | An open-ended task with no sense of how long it takes |
| **Postel's Law** | Accept variable input | Forgive formatting; accept synonyms; handle edge cases | Rigid format requirements; no graceful handling of variations |
| **Tesler's Law** | Complexity must live somewhere | Push complexity to the system; automate where possible | Users doing work the system could do (formatting, calculations, remembering) |

### Motivation and Behavior

| Law | Core principle | Design application | Sign it's broken |
|---|---|---|---|
| **Goal-Gradient Effect** | Motivation increases near completion | Show progress; give head start; indicate remaining steps | No progress indicators in multi-step flows |
| **Zeigarnik Effect** | Incomplete tasks are remembered | Show what's incomplete; use progress indicators | No indication of how much is done vs. remaining |
| **Peak-End Rule** | Peaks and endings define memory | Design highlights and strong finishes; avoid frustrating endings | Weak confirmation, no celebration, abrupt endings |
| **Flow** | Balance challenge and skill | Match difficulty to user level; minimize interruptions | Dialogs and alerts interrupt focused work |
| **Aesthetic-Usability Effect** | Beauty = perceived usability | Invest in visual quality — but still test usability | Beautiful design that tests poorly; polished but confusing |

### Familiarity and Recall

| Law | Core principle | Design application | Sign it's broken |
|---|---|---|---|
| **Jakob's Law** | Users prefer what they know | Use conventions; innovate only with evidence | Non-standard patterns without clear benefit |
| **Von Restorff Effect** | Different things are remembered | Make the key element visually distinct | Nothing stands out, or too many things compete for attention |
| **Serial Position Effect** | First and last items are remembered | Place important items at start and end of lists | Important options buried in the middle of a list |

---

## Conducting a Heuristic Evaluation

### Process

1. **Set the persona, scenario and task.** The same screen gets different findings for a first visit and for daily use
2. **Go through twice.** The first pass is to learn the interface, the second to evaluate it
3. **Write down evidence as you go:** the screen, the element, and what happened
4. **Score each finding** with the 0–4 scale in SKILL.md
5. **Look for patterns.** Five consistency findings point to one cause, so report the cause
6. **Rank by severity** and lead with the top three to five

### More Than One Evaluator

One evaluator misses a lot, however careful. Nielsen's research found that three to five people working separately find most of the problems. Several passes by the same agent don't replace that, because they share the same blind spots. Say so in the report when the decision is an important one.

When combining results, merge duplicates, note how many people found each issue, and use the median score. If two scores are far apart, find out why before averaging.

### Output

Use `templates/heuristic-evaluation-template.md` for the scorecard.
