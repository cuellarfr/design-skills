---
name: ux-strategy
description: Decide what to build and why, and connect design work to business results. Use when asked to set product goals or success metrics, choose between opportunities or features, analyze competitors, define a value proposition or positioning, apply Jobs to Be Done, write a strategy brief, or test an idea before building it, or plan a first release with a story map. Covers Opportunity Solution Trees, job mapping, competitive analysis, value innovation, HEART and North Star metrics, assumption testing, and ethical risks.
---

# UX Strategy

Help teams decide what to build, for whom, and how they'll know it worked. This skill draws on Teresa Torres (Continuous Discovery Habits), Jim Kalbach and Tony Ulwick (Jobs to Be Done), Jaime Levy (UX Strategy), Jeff Gothelf and Josh Seiden (Lean UX), Jeff Patton (User Story Mapping), W. Chan Kim and Renée Mauborgne (Blue Ocean Strategy), Victor Papanek (Design for the Real World), and Google's HEART framework.

A strategy is a choice. If it doesn't say what the team **won't** do, it isn't finished.

---

## Start With the Decision

Find out which decision the work is for. Most requests need one or two parts of this skill, not all of it.

| The team is asking | Use | Deliver |
|---|---|---|
| "What should we aim for?" | Outcomes, metrics | One outcome with a baseline and target |
| "What should we work on next?" | Opportunity tree | One chosen opportunity, and what was set aside |
| "What do customers really need?" | Jobs to Be Done | A job map with the weakest steps marked |
| "How do we compare?" | Competitive analysis | A competitive brief with a recommendation |
| "Why would anyone choose us?" | Value proposition | A one-sentence statement and its riskiest assumption |
| "Will this idea work?" | Assumption testing | One small test with a pass mark |
| "What do we build first?" | Story map | A first release people can use from start to finish |
| "We need a strategy" | The full process | A strategy brief |

---

## Rules for Evidence

Strategy work invites confident guesses. These rules matter more than any framework here.

1. **Never invent evidence.** No made-up customer quotes, interview counts, survey scores, market sizes or competitor facts. If there's no research, say so
2. **Label every claim that a decision depends on:**
   - **Known:** it comes from data, research or a source you can name
   - **Assumed:** someone believes it, and nobody has checked
   - **Unknown:** nobody knows, and it matters
3. **Look up competitors, don't remember them.** Prices, features, funding and ratings change. Give the source and the date you checked. If you can't look something up, write "not checked". What a company says about itself is a claim, so write "says it..." until you've seen it
4. **Keep facts and ratings apart.** "Setup took 11 steps on March 3" is a fact. "Onboarding: 2 out of 5" is a judgment, so say who made it and why
5. **Use the team's own words and numbers first.** Look for existing research, analytics, support tickets and past briefs before asking for new ones

**No business behind it?** For an open-source project, a side project or a charity, replace the business outcome with what the owner wants from it: people helped, reputation, clients, learning. Ask, because it changes the answer.

**When there's no research at all,** still help. Write the strategy as a set of assumptions, mark the riskiest one, and propose the cheapest way to check it. Don't present it as findings.

---

## The Process

1. **Frame.** What does the business need, which customer behavior would lead to it, and what limits are fixed?
2. **Gather.** Collect what's already known and sort it into Known, Assumed and Unknown
3. **Map.** Lay out customer opportunities, and the alternatives people use today
4. **Choose.** Pick one opportunity and a position. Write down what you're not doing and why
5. **Test.** Find the riskiest assumption and run the smallest test that could prove it wrong
6. **Measure.** Compare against the baseline, then go back to the map

Ask the team only what you can't find out and what would change the answer. Usually that's the business goal, the fixed limits, and who makes the decision. Expect to loop: tests and results often send you back to step 3.

---

## 1. Outcomes

An outcome is a change in what customers do. An output is something the team ships.

| Type | Example | Who owns it |
|---|---|---|
| **Business outcome** | Revenue, renewal rate | Leadership |
| **Product outcome** | More trial teams finish setup in a day | The product team |
| **Output** (avoid as a goal) | Launch the new dashboard | Nobody should be measured on it |

**Aim for a product outcome.** The team can influence it directly, and it leads to a business outcome.

- One outcome at a time for each team
- Include the baseline, the target and the date: "from 35% to 50% by June"
- **No baseline?** Set a learning goal first: "Find the three main reasons teams abandon setup"
- Agree on it with leadership. They bring the business need, and the team proposes the behavior

**Before:** "Launch the redesigned onboarding in Q3."
**After:** "Raise the share of trial teams that finish setup within 24 hours from 35% to 50% by the end of Q3."

More in `references/outcomes-and-opportunities.md`.

---

## 2. Opportunities

An **Opportunity Solution Tree** (Torres) links the outcome to customer needs, ideas and tests:

```
Outcome
├── Opportunity: a need, pain or desire
│   ├── Smaller opportunity  ← choose one of these
│   │   ├── Solution → assumption test
│   │   ├── Solution → assumption test
│   │   └── Solution → assumption test
│   └── Smaller opportunity
└── Opportunity
```

**Write opportunities in the customer's voice, without a solution in them:**

| Solution in disguise | Opportunity |
|---|---|
| "We need a dashboard" | "I can't tell how my project is going" |
| "Users want notifications" | "I miss changes because I don't open the app daily" |
| "Add a search filter" | "I scroll past things that don't apply to me" |

**Choose one opportunity at the end of a branch.** Compare them on:
- **Reach:** how many people have it, and how often?
- **Pain:** how bad is it, and what do people do about it now?
- **Market:** does anyone solve it well already?
- **Fit:** does it suit the company's strengths and strategy?

Then explore **three different solutions**. With only one, the question becomes "yes or no" instead of "which is better".

Opportunities should come from real customer stories. To plan and run the interviews, use the `ux-research` skill if it's installed. If not, ask people to describe the last time they did the task, and never ask what they'd do in the future.

---

## 3. Jobs to Be Done

People "hire" a product to make progress on something. The job stays the same when technology changes.

| Part | Example |
|---|---|
| **Main job** | Prepare a meal for my family |
| **Related job** | Clean up after cooking |
| **Emotional job** | Feel confident I'm feeding them well |
| **Social job** | Be seen as a good host |

- **Write jobs as verb plus object,** with no product in them: "listen to music", not "use Spotify"
- **Map the job in eight steps:** define, locate, prepare, confirm, execute, monitor, modify, conclude. Mark where people struggle
- **Look for steps that matter a lot and work badly.** That's where a new product can win

**Four forces decide if someone switches.** Problems with the current product and the appeal of the new one push people forward. Worry about the change and habit hold them back. Teams tend to work on appeal and forget worry, which is often cheaper to fix: import tools, a trial, or an easy way back.

More in `references/jobs-to-be-done.md`.

---

## 4. Competition

Include every way people get the job done today:

| Type | Example for a project tracker |
|---|---|
| **Direct** | Another project tracker |
| **Indirect** | A notes app with task lists |
| **Different product, same job** | A spreadsheet, a weekly meeting |
| **Doing nothing** | Asking around when something seems late |

The last two are easy to miss, and often the real competition.

**How many?** For a quick look, compare three to five alternatives. For a full analysis, use five to eight direct ones and a few of each other type.

**Sort what you find into four groups:**
- **Expected:** everyone has it, so you need it too, but it won't win customers
- **Differentiator:** one or two have it, and customers praise it
- **Gap:** customers need it, and nobody does it well
- **Overbuilt:** everyone invests in it, and customers barely care

Then decide what to **eliminate, reduce, raise and create** (Kim and Mauborgne). A plan that only raises and creates isn't a strategy, because it doesn't give anything up.

**An empty spot on a positioning map isn't always an opportunity.** Sometimes nobody wants to be there. Check for demand first.

More in `references/competitive-analysis.md`.

---

## 5. Value Proposition

> For **[customer]** who **[need]**, **[product]** is a **[category]** that **[main benefit]**. Unlike **[what they use today]**, it **[key difference]**.

**Before:** "An innovative, all-in-one platform that empowers teams to do their best work."
**After:** "For small agencies who lose track of client work, TaskFlow is a project tracker that builds itself from your email. Unlike a spreadsheet, it stays up to date without anyone updating it."

Check that:
- It names a specific customer, not "everyone" or "teams"
- A customer would describe the need the same way
- A competitor couldn't use the same sentence
- You can deliver the difference, and show proof of it

**Then try to prove the difference wrong.** Open the two or three closest alternatives and look for the same thing. If one has it, choose another difference or say how yours is better.

More in `references/value-proposition.md`.

---

## 6. Assumption Tests

Test assumptions, not whole ideas. For each solution, list what has to be true:

| Type | Question |
|---|---|
| **Desirability** | Do people want it, more than what they have now? |
| **Usability** | Can they work out how to use it? |
| **Feasibility** | Can we build it? |
| **Viability** | Does it work for the business? |
| **Ethics** | Could it hurt someone? |

**Start with the assumption that matters most and has the least evidence.** Then:

1. Write it so it could be wrong: "At least 6 out of 10 trial users will answer five setup questions"
2. Choose the smallest test that could show that. Aim for one or two days
3. Set the pass mark **before** the test
4. Decide what you'll do if it fails
5. Run it, and update the tree

Watch what people do, instead of asking what they'd do. "Would you pay for this?" gets a polite yes. A sign-up button gets an answer.

One or two useful tests a week is a good pace for one team. The table of test types is in `references/value-proposition.md`.

---

## 7. Metrics

**HEART** (Google): Happiness, Engagement, Adoption, Retention, Task success. Choose the one or two that match your outcome. For each, write a **goal**, the **signal** that shows it, and the **metric** that counts it.

**A North Star metric** shows customers getting value, such as "teams that complete a project each week". It isn't revenue, and it shouldn't be possible to raise it without helping anyone.

- Measure the baseline before making the change
- Count people, not clicks
- Pair the main metric with one that would reveal harm, such as complaints, refunds or cancellations
- Prefer your own baseline to an industry benchmark. If you do quote a benchmark, give its source

More in `references/metrics-and-measurement.md`.

---

## 8. Ethics

Before recommending a direction, ask:

- **Harm:** who could this hurt, including people who don't use it?
- **Access:** who can't use it because of cost, disability, language or connection?
- **Incentives:** if this metric goes up for five years, what behavior does it reward?

If an answer worries you, add it to the assumptions and test it like the others. More in `references/ethical-strategy.md`.

---

## The Recommendation

Lead with the choice, and keep the framework in the background. Readers want the decision, not a tour of the canvas.

1. **Recommendation:** what to do, in one or two sentences
2. **Why:** the three strongest pieces of evidence, each labeled Known or Assumed
3. **What we're not doing,** and why. Before dropping something that exists, check how many people use it
4. **The biggest risk,** and the test for it
5. **How we'll know:** metric, baseline, target and date
6. **What we don't know yet**

---

## Common Mistakes

| Mistake | Instead |
|---|---|
| Filling in every framework | Use the one that fits the decision |
| Calling a list of features a strategy | Start from the outcome, and say no to something |
| Presenting guesses as findings | Label them Assumed, and test the riskiest |
| Quoting competitor facts from memory | Look them up, with a source and date |
| Asking customers what to build | Ask what happened last time, then design the solution |
| Comparing only similar products | Include spreadsheets, workarounds and doing nothing |
| Setting metrics after launch | Measure the baseline first |

---

## Files

**References**
- `references/outcomes-and-opportunities.md`: setting outcomes, building the opportunity tree, coming up with solutions, and sharing the reasoning
- `references/jobs-to-be-done.md`: job statements, job maps, desired outcomes, switch interviews, and personas based on jobs
- `references/competitive-analysis.md`: research steps, comparison matrix, value innovation, positioning maps, and keeping it current
- `references/value-proposition.md`: value proposition canvas, types of tests, proto-personas, business models, and two-sided markets
- `references/metrics-and-measurement.md`: HEART, North Star, funnels, metric trees, and an instrumentation checklist
- `references/story-mapping.md`: planning a first release that people can use from start to finish
- `references/ethical-strategy.md`: harm, access and incentives, designing for underserved people, and ethical tests

**Templates**
- `templates/strategy-brief-template.md`: the full strategy for a product or initiative
- `templates/opportunity-solution-tree-template.md`: a tree with room for evidence, tests and decisions
- `templates/competitive-analysis-template.md`: the working document for the research
- `templates/competitive-brief-template.md`: the short version for people making the decision

**Examples**
- `examples/strategy-walkthrough.md`: a full cycle for a fictional project tracker, from outcome to results
- `examples/competitive-analysis-walkthrough.md`: a competitive analysis of a fictional market

## Related Skills

If they're installed, use `ux-research` to plan and run interviews, `journey-mapping` to map the experience, and `interaction-design` to specify the solution.
