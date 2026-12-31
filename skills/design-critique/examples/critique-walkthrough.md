# Design Critique Walkthrough

A critique of the home dashboard of MetricsPro, a fictional analytics product for marketing teams. It shows the process first, then the report that came out of it.

---

## The Request

> "Can you review this dashboard before I hand it over? It's a high-fidelity mockup."

**The mockup shows:**
- **Top bar:** logo, search, notifications, profile picture
- **Left sidebar:** 8 icons with no labels
- **Main area:** 6 KPI cards of the same size (Sessions, Users, Bounce Rate, Conversions, Revenue, CAC), a line chart of sessions over 30 days, a Top Campaigns table, and a Recent Activity feed
- **Style:** dark mode with a purple accent

---

## 1. Context

| Question | Answer | Source |
|---|---|---|
| Who? | Jordan, a marketing manager. Comfortable with the numbers, not technical | Given |
| What for? | Check how campaigns are doing and spot what needs attention | Given |
| When? | Every morning, for a few minutes | Assumed from "daily check" in the brief |
| Limits? | None mentioned | Asked in the report |

**Working from a mockup** means hierarchy, layout, labels and contrast can be judged. Focus, keyboard use, speed and missing states can't, so those become questions.

---

## 2. First Look

- **What is this?** An analytics dashboard. Clear at once
- **What should I do first?** Unclear. Six cards have the same weight, and nothing says whether today is good or bad
- **What draws the eye?** The sessions chart, which isn't what Jordan came for

---

## 3. The Main Task

Checking whether any campaign needs attention:

1. Read the first card: "Sessions: 14,832". Is that good? Jordan has to remember yesterday's number
2. Repeat for five more cards
3. Look at the chart. Sessions are steady, which says nothing about campaigns
4. Find Top Campaigns below the chart. This is the first useful answer, and it only shows the best ones. **A campaign that's failing isn't on the screen**

Step 4 is the most important discovery, and a checklist alone wouldn't have found it.

---

## 4. Sorting the Notes

The passes gave 11 notes. This is how some of them were handled:

| Note | Label | Decision |
|---|---|---|
| Failing campaigns aren't shown | Seen | Finding, 3 |
| KPI cards have no comparison | Seen | Finding, 3 |
| Sidebar icons have no labels | Seen | Finding, 3 |
| Gray and purple text is hard to read | Seen, measured | Finding, 3 |
| All six cards have equal weight | Seen | Finding, 2 |
| Activity feed takes half the row | Seen | Finding, 2 |
| No loading, empty or error state | Can't tell | Question |
| No focus style | Can't tell | Question |
| "I'd use a lighter gray for the cards" | Preference | Dropped |

---

## 5. The Report

### Verdict

The dashboard is well organized, but it shows numbers without saying what they mean. Jordan can't tell from it which campaign needs attention, and that's the reason to open it. I'd fix the first two findings before handing it over.

### Top Findings

**1. Campaigns in trouble don't appear**
Severity 3, Major · Seen · Top Campaigns table · Visibility of system status (H1)

The table lists the best campaigns. Jordan opens the page to find problems, and a campaign that is losing money is only visible after leaving the dashboard.

**Fix:** Change the table to "Needs attention" first, then "Top campaigns". Sort by the largest drop against target.

**2. The KPI cards don't say if a number is good**
Severity 3, Major · Seen · KPI cards · Recognition rather than recall (H6)

"Sessions: 14,832" and "Bounce Rate: 47.3%" have no trend or target. Jordan has to remember earlier numbers for all six.

**Fix:** Add the change and the period to each card: "14,832, up 12% from last week". Pair the color with an arrow and a word, since a higher bounce rate is bad and a higher conversion rate is good.

**3. Some text is too faint to read**
Severity 3, Major · Seen, measured · Whole page · WCAG 1.4.3

| Text on `#1F2937` | Now | Change to | Result |
|---|---|---|---|
| Purple `#8B5CF6` | 3.5:1 | `#A78BFA` | 5.4:1 |
| Gray `#6B7280` | 3.0:1 | `#9CA3AF` | 5.8:1 |

Normal text needs 4.5:1. The gray is used for dates and units, which are needed to read the numbers.

**4. The sidebar has to be memorized**
Severity 3, Major · Seen · Sidebar · Recognition rather than recall (H6)

Eight icons have no labels. Audiences, Integrations and What's New have no widely understood icon, so new people will click to find out.

**Fix:** Show labels by default and let people collapse the sidebar once they know it.

### Smaller Findings

| Finding | Severity | Fix |
|---|---|---|
| All six cards have the same weight | 2 | Make Conversions and Revenue larger, or let people choose their first three |
| Recent Activity takes half the row and doesn't help with the main task | 2 | Move it to its own page and give campaigns the full width |

### What Works

- **Everything for the daily check is on one page.** Keep it that way when adding comparisons
- **Three clear zones,** in the order people expect from a dashboard
- **The chart is easy to read,** with one line and a labeled period

### Questions for the Designer

- What does a new customer see before they have any campaigns?
- What happens when one data source fails? One failed card shouldn't take down the page
- Are hover and focus styles defined in the design system?
- Is dark mode the only theme?

### Not Checked

- Keyboard and screen reader use, which need a working version
- Phone and tablet widths, which aren't in the mockup

### Next Steps

1. Redesign the campaigns table around problems, and add comparisons to the cards
2. Change the two text colors
3. Ask five marketing managers to "find what needs your attention today" and time it, before and after

---

## Why This Report Works

- **It leads with a finding that only came from trying the task.** The faint text was easier to spot, but matters less
- **It has four main findings, and 11 notes behind them.** The designer knows where to start
- **It doesn't fault the mockup for what mockups don't show.** Missing states are questions
- **Every number was calculated,** and the one assumption about the audience is written down
