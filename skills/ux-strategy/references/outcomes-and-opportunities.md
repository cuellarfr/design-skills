# Outcomes and Opportunities

How to set outcomes, map opportunities, choose one, and share the reasoning. Grounded in Teresa Torres's Continuous Discovery Habits and Jeff Gothelf & Josh Seiden's Lean UX.

---

## Who Decides

Outcomes and opportunities work best when a product manager, a designer and an engineer choose them together (Torres calls this the **product trio**). Each one sees different risks: whether it works for the business, whether people want it and can use it, and whether it can be built.

---

## Setting Outcomes

### The Negotiation

Outcomes should emerge from a two-way conversation between leadership and the product team:

1. **Leadership provides strategic context**: "Our Q3 priority is improving retention for enterprise accounts"
2. **Team proposes product outcomes**: "We believe reducing time-to-first-value for enterprise onboarding will improve retention"
3. **Negotiate and commit**: Both sides agree on the specific outcome and how to measure it

### Outcome Quality Checklist

A good product outcome:
- [ ] Is a **leading indicator** of a business outcome (not lagging)
- [ ] Can be **directly influenced** by the product team's work
- [ ] Is **measurable** with data the team can access
- [ ] Is **scoped** enough for one team to own
- [ ] Connects clearly to a **business outcome** leadership cares about
- [ ] Is stated as a **change in behavior**, not a feature ("Users complete onboarding within 24 hours" not "Build onboarding wizard")

### Learning Goals vs. Performance Goals

| Situation | Goal Type | Example |
|-----------|-----------|---------|
| Team knows the space well, has baseline data | **Performance goal** | "Increase 7-day retention from 40% to 55%" |
| Team is new to the outcome or space | **Learning goal** | "Discover the top 3 barriers to enterprise onboarding" |
| Outcome is ambiguous or multi-causal | **Learning goal first**, then performance goal | "Identify which onboarding steps correlate with retention, then set target" |

Learning goals are not weaker than performance goals. They're the appropriate first step when a team lacks sufficient understanding to set meaningful targets.

---

## The Opportunity Solution Tree (OST)

### Building the Tree

**Layer 1 — Outcome (root):**
State the desired product outcome at the top. One tree per outcome. If the team has two outcomes, build two trees.

**Layer 2 — Opportunities:**
What people need, struggle with or wish for, taken from interviews. Arrange them as a hierarchy:

- **Top-level branches**: Steps of the customer journey that don't overlap
- **Child opportunities**: Specific needs within each moment
- **Leaf nodes**: Specific enough to address directly

Example:
```
Outcome: Reduce time-to-first-value for enterprise users
├── When I first sign up
│   ├── I don't know where to start
│   ├── The setup requires information I don't have readily available
│   └── I can't tell if the setup is working correctly
├── When I try to use a core feature for the first time
│   ├── I can't find the feature I was promised in the sales demo
│   ├── The feature works differently than I expected
│   └── I need to configure settings before I can do anything useful
└── When I try to get my team to adopt
    ├── I can't explain the value to my team without a lot of effort
    ├── Each team member has to repeat the same setup process
    └── There's no way to share what I've already configured
```

**Layer 3 — Solutions:**
For the prioritized leaf-node opportunity, generate ideas individually, then share them (see Ideation below). Select **3 diverse solutions** for further exploration — not 1 (too narrow), not 10 (too scattered).

**Layer 4 — Assumption tests:**
For each solution, identify assumptions across all five types (desirability, viability, feasibility, usability, ethical). Test the ones with high importance and little evidence first. See `value-proposition.md` for types of tests.

### Maintaining the Tree

The OST is a **living artifact**, not a one-time deliverable:
- Update when interviews or tests teach you something new
- Add new opportunities as they emerge
- Archive opportunities that turn out to be less important than expected
- Move between branches as evidence accumulates

### Anti-patterns

| Anti-pattern | Signal | Fix |
|-------------|--------|-----|
| **Solutions in the opportunity layer** | "I need a dashboard" | Ask what it would let them do: "I find out too late that a project is behind" |
| **Feelings as opportunities** | "I feel frustrated" | Find the cause: what happened just before they felt that way? |
| **Vertical tree** (no branching) | Every opportunity has a single child | Go back to the interviews and look for other needs at the same level |
| **Flat tree** (everything at one level) | 15 opportunities with no hierarchy | Group by moments in time or themes |
| **Tree not updated in 2+ weeks** | Same tree from last month | Update it together after each round of interviews |

---

## Where Opportunities Come From

Opportunities come from stories about what customers really did, not from opinions or feature requests. Ask "Tell me about the last time you...", then "What happened next?"

For each opportunity on the tree, note **who said it and when**. An opportunity without a source is an assumption, so label it as one.

To plan interviews, recruit people and keep a weekly habit, use the `ux-research` skill if it's installed.

---

## Ideation

### Generate Alone, Share Together

Group brainstorming has well-documented problems (Torres): social loafing, group conformity, production blocking, downward norm setting. The fix:

1. Everyone lists ideas **alone** first, and keeps going after the obvious ones run out
2. Read them all out, without judging them yet
3. Go back to working alone, and combine or extend what you heard
4. **Dot-vote** to select roughly 3 diverse solutions for further exploration

### Getting Unstuck

When ideas dry up:
- **Incubation** — Take a break. Let the subconscious work
- **Other industries** — Who else has this problem? A hospital and an airport both manage waiting
- **People at the edges** — Design for someone who does this all day, then for someone doing it once
- **Impossible ideas** — Drop a real limit, such as cost or time, then see which part of the idea survives
- **Reverse the problem** — "How would we make this problem worse?" Then invert

### Why Three Solutions

Take three solutions forward. With one, the only question is yes or no, and it's easy to talk yourself into yes. With three you have to say why one is better, and you can still test them all.

---

## Co-Evolution of Problem and Solution

Torres points out that you don't finish the problem and then start on the solution. Testing a solution often shows that you misread the need, so expect to update both sides of the tree.

This means:
- Don't finish mapping all opportunities before ideating solutions
- Don't finalize solutions before exploring more opportunities
- The tree grows in all directions simultaneously
- This is expected behavior, not a process failure

---

## Showing Your Work

### Why It Matters

Leadership, sales, marketing and engineering managers all have a say in what gets built. If they first see the work at the end, they'll question all of it. Show them the tree as it changes.

### How to Show the OST

1. **Walk through the reasoning** — Don't present conclusions. Show the outcome, opportunities discovered, solutions explored, and evidence gathered
2. **When stakeholders disagree** — Ask what each side believes would have to be true, then test the belief that matters most
3. **Go one step at a time** — They haven't seen the interviews you have. Show the evidence before the conclusion

### Anti-patterns in Stakeholder Communication

| Anti-pattern | Problem | Fix |
|-------------|---------|-----|
| Telling, not showing | Stakeholders can't evaluate reasoning they can't see | Walk through the tree, not just the conclusion |
| Curse of knowledge | Forgetting that others weren't in the interviews | Begin with the outcome, then explain each level of the tree in order |
| Overwhelming with details | 47 interview findings in one meeting | Focus on 3-5 key insights that drive the recommendation |
| Arguing about ideas | Opinion-based debates with no resolution | Design an experiment to resolve the disagreement |
