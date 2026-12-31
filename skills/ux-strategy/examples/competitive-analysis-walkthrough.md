# Competitive Analysis Walkthrough

A full competitive analysis, from the list of competitors to a recommendation. The market, companies, quotes and numbers are all fictional.

---

## Context

**Product:** NoteStack, a knowledge tool for product teams of 5 to 20 people
**Main job:** "Organize and find team knowledge, so the right information is there when decisions are made"
**Decision to make:** How should NoteStack position itself before its next release?

---

## Step 1: Build the Competitor List

**Where the team looked:** web searches for the category, two review sites, and 10 customer interviews ("What did you use before?" and "What else did you consider?").

| Type | Alternatives |
|---|---|
| **Direct** | Blocksmith, Corpwiki, Clearnote, Askwell |
| **Indirect** | Shared documents, team chat |
| **Different product, same job** | A spreadsheet of decisions, old email threads |
| **Doing nothing** | Asking the person who's been there longest |

In the interviews, asking a colleague came up more often than any product.

---

## Step 2: Research Each One

### Facts

Each fact has a source and a date. Two examples from the full list:

| Fact | Source | Checked |
|---|---|---|
| Clearnote costs $8 per person each month | Its pricing page | May 6 |
| Corpwiki's reviews complain most about speed | 40 newest reviews on one review site | May 7 |

| | Blocksmith | Corpwiki | Clearnote | Askwell |
|---|---|---|---|---|
| **Price per person each month** | $8 | $6 | $8 | Not found (sales call only) |
| **Free plan** | Yes | Up to 10 people | Up to 50 documents | No |
| **Setup, from signup to first page** | 14 steps | 19 steps | 9 steps | 11 steps |
| **Most common praise** | Flexible | Works with other company tools | Simple | Answers questions |
| **Most common complaint** | Overwhelming | Slow | Hard to organize | Few features |

### Ratings

Two people on the team tried each product with the same five tasks, then scored it together from 1 to 5. These are judgments, not facts.

| Step of the job | Blocksmith | Corpwiki | Clearnote | Askwell | Shared documents | Team chat |
|---|---|---|---|---|---|---|
| **Define** what to write down | 3 | 3 | 4 | 4 | 2 | 1 |
| **Locate** existing information | 3 | 2 | 4 | 5 | 2 | 3 |
| **Prepare** and organize it | 5 | 4 | 4 | 3 | 4 | 1 |
| **Confirm** it's accurate | 2 | 3 | 3 | 3 | 2 | 1 |
| **Execute:** share it | 4 | 3 | 4 | 4 | 3 | 5 |
| **Monitor** whether it's current | 2 | 2 | 3 | 4 | 1 | 1 |
| **Modify** what's outdated | 3 | 3 | 3 | 3 | 3 | 1 |
| **Conclude:** archive it | 2 | 3 | 2 | 2 | 1 | 1 |

**What stands out:** nobody scores above 3 for confirming that information is accurate, or for archiving it. Only Askwell scores above 3 for keeping it current. Writing and sharing are well covered.

---

## Step 3: Sort the Findings

**Expected (everyone has it):** text editor, folders, search, permissions.

**Differentiators:**
- **Blocksmith** can be turned into almost anything. That's also its main complaint
- **Askwell** answers questions from a team's documents and shows its sources
- **Clearnote** marks documents nobody has opened in a while

**Gaps:**

| Gap | Evidence | What exists today |
|---|---|---|
| **Nobody knows if a page is still true** | 6 of 10 people interviewed. "I found the process, but I don't know if it's still the process" (interview 4) | A "last edited" date |
| **Knowledge stays in people's heads** | 4 of 10. "The real answers are in one person's head" (interview 7) | Every product waits for someone to write |

**Overbuilt:** template libraries. Blocksmith promotes hundreds. The people interviewed remembered using two or three.

---

## Step 4: Draw the Positioning Map

The two dimensions came from what people talked about when comparing products: effort to get started, and trust in what they find.

```
Stays          │
current        │   ★ open spot
               │                      Askwell
               │            Clearnote
               │
               │
               │                               Corpwiki
Goes           │   Shared documents       Blocksmith
out of date    │   Team chat
               └──────────────────────────────────────────
                Easy to start               Hard to start
```

**The open spot is top left:** easy to start, and stays current. The products that keep information current take more work to set up.

**Is it empty for a good reason?** Possibly. People may complain about outdated pages without being willing to pay to fix them. That's the first thing to test.

---

## Step 5: Decide What to Give Up

| Action | What | Why |
|---|---|---|
| **Eliminate** | The template library, except for five | People use two or three |
| **Reduce** | Formatting options | Hardly anyone mentioned them, and they slow down setup |
| **Raise** | Search | Finding things is half the job |
| **Create** | An owner and a "still true?" check for important pages | Nobody does this well |

---

## Step 6: The Recommendation

**Position NoteStack as the knowledge tool people can trust, and stop competing on editing features.**

> For small product teams who can't tell which pages are still true, NoteStack is a knowledge tool that asks the right person to confirm them. Unlike Blocksmith and Corpwiki, it doesn't need someone to look after it.

**Why:**
1. 6 of 10 people described this problem without being asked. *Known*
2. No product scored above 3 for confirming accuracy. *Known, but it's the team's own rating*
3. Teams will choose a product for this reason. *Assumed*

**What we're not doing:** new templates, more formatting, or features for companies with over 50 people.

**Biggest risk:** people buy tools to write things down, not to maintain them.

**The test:** a page that offers a free check of a team's outdated documents. The pass mark is 30 sign-ups from the 600 visitors expected in two weeks. If it fails, keep the feature and look for another position.

**What we don't know:**
- Askwell's price
- Whether page owners will answer the "still true?" question, or ignore it
- How soon a new team has enough pages to need this

---

## Why This Analysis Works

- **It started from a decision,** so the team knew when to stop researching
- **Facts have sources, and ratings have names behind them.** Anyone can check or argue with them
- **A gap in the research is shown as a gap.** Askwell's price says "not found" instead of a guess
- **It questions its own best idea.** The open spot is something to test, not a conclusion
- **It gives things up**
