# Value Proposition Design

How to define, validate, and communicate the strategic promise your product makes to customers. Grounded in Jaime Levy's UX Strategy, Alexander Osterwalder's Value Proposition Canvas, Jeff Gothelf's Lean UX, and JTBD principles.

---

## What Is a Value Proposition?

A value proposition is the promise of value your product delivers to a specific customer segment. It answers: **Why should someone choose this over every alternative — including doing nothing?**

A strong value proposition has three properties:
1. **Specific** — Names the customer segment and their core need
2. **Differentiated** — States why this is better than alternatives
3. **Credible** — Can be substantiated with evidence

### Value Proposition Statement

**Template (Levy):**
> It's [type of product] for [customer segment] that [key differentiator].

**Template (Geoffrey Moore):**
> For [target customer] who [key need/job], [product name] is a [category] that [key benefit]. Unlike [primary alternative], we [primary differentiation].

**Examples:**

| Product | Statement |
|---------|-----------|
| Figma | For product teams who need to design collaboratively, Figma is a design tool that runs in the browser with real-time multiplayer. Unlike Sketch, we eliminate file versioning and enable live collaboration |
| Linear | For software teams who need to track work, Linear is a project management tool that's opinionated about speed and keyboard-first interaction. Unlike Jira, we prioritize velocity and developer experience over configurability |

### Value Proposition Quality Check

- [ ] Can you state it in one sentence?
- [ ] Does it name a specific customer segment (not "everyone")?
- [ ] Does it reference a real need (validated through research, not assumed)?
- [ ] Does it state a clear differentiator from the primary alternative?
- [ ] Would a customer recognize the need as their own?
- [ ] Is the differentiator something you can actually deliver?

---

## The Value Proposition Canvas (Osterwalder)

A visual tool for aligning your offering with customer needs.

### Customer Profile (Right Side)

| Element | Description | Source |
|---------|------------|--------|
| **Jobs** | What the customer is trying to get done (functional, emotional, social) | JTBD interviews, job mapping |
| **Pains** | What makes the job slow, risky or annoying today | Customer interviews, support data, reviews |
| **Gains** | Positive outcomes the customer desires — benefits, expectations, surprises | Desired outcome statements, switch interviews |

### Solution Profile (Left Side)

| Element | Description | Alignment |
|---------|------------|-----------|
| **Products & Services** | Your offering and its features | Must map to jobs |
| **Pain Relievers** | How your offering addresses customer pains | Each reliever should map to a specific pain |
| **Gain Creators** | How your offering creates customer gains | Each creator should map to a specific gain |

### Fit

Value proposition fit occurs when:
- Pain relievers address the **most important** pains (not all pains — the critical ones)
- Gain creators deliver the **most desired** gains
- Products & services get the **main job** done

**Lack of fit signals:**
- Pain relievers address pains customers don't have
- Gain creators deliver gains customers don't value
- The product does something well that nobody asked for
- Customer interviews reveal needs your offering doesn't address

---

## Validating the Value Proposition

### Choosing a Test

Start from the riskiest assumption, and choose the cheapest test that could prove it wrong. You don't need to go through these in order.

| Test | What you do | Good for | Usual time |
|---|---|---|---|
| **Existing data** | Check analytics, support tickets and past research | Any assumption someone may have answered already | Hours |
| **Problem interview** | Ask about the last time they did the job | Whether the problem is real and painful | Days |
| **One-question survey** | Ask about something they've done, inside the product | How common something is | Days |
| **Prototype test** | Give people a task and a sketch or mockup | Whether they understand it and can use it | Days |
| **Technical spike** | Build only the uncertain part | Whether it can be built | Days |
| **Smoke test** | Offer it on a page or button before it exists, and count who acts | Whether people want it enough to act | 1-2 weeks |
| **Concierge** | Do the work by hand, and tell customers so | Whether the result is worth having | 1-4 weeks |
| **Wizard of Oz** | It looks automatic, but a person does the work | Whether the experience works before building the technology | 1-4 weeks |
| **Small working version** | Build just enough to do the whole job | Whether people keep using it, and pay | 2-4 weeks |
| **A/B test** | Show two versions to similar groups | Which of two working versions does better, with enough traffic | 2-4 weeks |

**Be honest with people in the test.** After a smoke test, say it isn't available yet, and never take money for something that doesn't exist. In a Wizard of Oz test, don't let people share private information without knowing a person will see it.

### Problem Interviews (Levy)

Validate that the problem exists and matters before designing anything.

**Structure:**
1. **Screening questions** (5 min) — Qualify that this person is your target segment
2. **Current behavior** (10 min) — "How do you currently [get this job done]?" "What's the hardest part?"
3. **Pain exploration** (10 min) — "Tell me about the last time [pain point] happened. What did you do?"
4. **Solution pitch** (5 min) — Describe your proposed value proposition, then stay quiet. Listen for the questions they ask and what they compare it to
5. **Commitment test** (2 min) — Ask for something real: an email address, a follow-up session, or an introduction to a coworker

**Key rules:**
- Ask about past behavior, not hypothetical futures
- Listen for workarounds — they signal genuine pain
- Praise costs nothing. Count what people do or give, not what they say about the idea

### Lean Validation Loop (Gothelf & Seiden)

```
Hypothesis → Experiment → Evidence → Iterate
    ↑                                    |
    └────────────────────────────────────┘
```

**Hypothesis format:**
> We believe that [doing this] for [these people] will achieve [this outcome].
> We'll know we're right when [specific, measurable signal].

**Rules:**
- Define success criteria **before** running the experiment
- With small groups, use counts: "7 out of 10 participants", not "70%", which sounds more certain than it is
- Time-box experiments: 1-2 weeks maximum for early validation
- One hypothesis per experiment. Don't test multiple things at once

---

## Proto-Personas (Gothelf & Seiden)

When you can't do full JTBD research yet, create proto-personas to align the team on assumptions.

**Four components:**
1. **Name and snapshot** — A name and rough sketch (humanizes the discussion)
2. **Behavioral demographics** — Not age/gender but: tech savviness, frequency of need, budget, decision authority
3. **Behaviors** — How they currently get the job done, what tools they use, what workarounds they employ
4. **Needs and goals** — What they're trying to achieve (stated as jobs, not features)

**Important:** Proto-personas are **assumptions**, not research. Label them as such. Validate and update through actual customer interviews.

---

## Business Model Alignment

### Business Model Canvas (Osterwalder)

The value proposition sits within a broader business model. UX strategy must account for all nine building blocks:

| Block | Question | UX Impact |
|-------|----------|-----------|
| **Customer Segments** | Who are we serving? | Defines who we design for. Different segments may need different experiences |
| **Value Propositions** | What value do we deliver? | The core of UX strategy |
| **Channels** | How do customers find and use us? | Informs touchpoint design and distribution strategy |
| **Customer Relationships** | What relationship do customers expect? | Self-serve vs. high-touch affects the entire UX |
| **Revenue Streams** | How do we make money? | Pricing model affects feature access, upgrade flows, monetization UX |
| **Key Resources** | What do we need to deliver? | Constrains what's feasible to build |
| **Key Activities** | What must we do well? | Prioritizes which UX problems matter most |
| **Key Partnerships** | Who do we need to work with? | Integration points, data dependencies, co-branded experiences |
| **Cost Structure** | What are our costs? | Constrains solution complexity and support model |

### Revenue Model Impact on UX

| Model | UX Implication |
|-------|---------------|
| **Freemium** | Free tier must deliver enough value to hook users. Upgrade path must feel natural, not punitive. Feature gating needs careful design |
| **Subscription** | Onboarding is critical (time-to-value determines conversion). Retention is existential. Cancellation flow is strategic |
| **Marketplace** | Both sides must find value. Trust and safety UX is critical. Supply-demand balance affects the experience |
| **Transaction** | Checkout flow is the bottleneck. Cart abandonment is the key metric. Trust signals (reviews, guarantees) matter enormously |
| **Advertising** | User attention is the product. Ad experience quality affects retention. Balance monetization with user experience |

---

## Keeping Tests Small (Gothelf & Seiden)

1. **Match the effort to the proof you need.** Build only what tests the riskiest assumption
2. **Rough is fine.** At this stage, a sketch will often do
3. **Watch what people do.** "Here it is, try it" tells you more than "Would you use this?"
4. **Set a time limit.** If a first version takes more than two to four weeks, cut the scope
5. **Say what you'll learn first:** "This will tell us whether [assumption]. We'll know if [signal]"

---

## Two-Sided Markets

Products that serve two distinct user groups (Levy) require validating the value proposition for both sides:

| Side | Example (Airbnb) | Validation Need |
|------|------------------|-----------------|
| **Supply** | Hosts | Will hosts list properties? At what commission? With what support needs? |
| **Demand** | Guests | Will guests trust peer-to-peer accommodation? At what price? |
| **Platform** | Airbnb itself | Can we facilitate trust between strangers? Can we handle payments, disputes, safety? |

**Key insight:** You must solve the chicken-and-egg problem. Usually: start with one side (often supply) and use concierge or manual methods to serve the other until both sides reach critical mass.

The UX must address both sides, but it doesn't have to be equal. Start with the side that's harder to attract.
