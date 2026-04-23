# Write-Up: Design Rationale
## Daily Reflection Tree

---

### Why These Specific Questions

The central design challenge was turning three psychological spectra into questions that feel like a conversation at 7pm — not a survey, not a performance review. Each question is designed to surface a signal without naming it. An employee answering "I waited for someone to step in" does not see the label "external locus of control." They answer honestly because the framing is situational, not evaluative.

**Axis 1 (Locus of Control):** The opening question — *"today in one word"* — does no psychological work itself. Its only job is to set an honest emotional frame before the branching question arrives. Employees who said "Productive" or "Surprising" get a question about *attribution* ("what made it go well?") because their guard is lower and agency-credit is the relevant probe. Employees who said "Tough" or "Frustrating" get a question about *instinct under pressure* — a more revealing probe of locus, because crisis is when the difference between internal and external thinking becomes concrete.

The deeper questions (A1_Q_INT and A1_Q_EXT) were the hardest to write. A1_Q_EXT — *"somewhere in today, even in a small way, you made a call"* — is intentionally leading, but only mildly. It assumes a choice exists and asks the employee to find it. This is informed by Dweck's work on growth mindset: the belief that agency can be developed means the reflection tool can model that belief. The option "maybe — I hadn't thought of it that way" is included specifically so an employee doesn't have to lie to move forward.

**Axis 2 (Contribution vs Entitlement):** The opening question lists four interactions with no evaluative framing. "I noticed someone getting credit for something I contributed to" is listed alongside "I offered help nobody asked for" — neither is presented as better. This was deliberate: entitlement is invisible to the person holding it. The goal is recognition, not shame. The branching to A2_Q_ENTITLE then asks *what they did with* that feeling — which is where agency re-enters. Entitlement that is named and redirected is psychologically different from entitlement that calcifies into withdrawal.

**Axis 3 (Radius of Concern):** The options on A3_OPEN move deliberately from narrow (just me) to wide (the customer), following Maslow's hierarchy of transcendence. This ordering is intentional — it invites the employee to look further without forcing them to. A3_Q_MEANING, the shared closing question for both narrow and wide tracks, is the most forward-looking question in the tree: it asks for a hypothetical improvement, which is both more generative than "what did you do wrong" and more other-oriented than "what could *you* have done better."

---

### How I Designed the Branching

The tree uses a two-signal architecture. **Answer-based routing** (A1_D1) handles the very first branch, where the employee's one-word answer determines which track they enter. **Signal-accumulation routing** (A1_D2, A1_D3, and equivalent nodes in Axes 2 and 3) handles all downstream branching, using a tally of per-option signals to determine which reflection the employee receives.

The key trade-off was **depth vs. coverage**. A tree with more axes of branching (e.g., also branching on question 3 answers) would produce more personalised paths but would explode node count and make the tree hard to maintain or verify. I chose two levels of branching per axis (a track-selection decision and a final reflection decision) because this produces meaningfully different paths — as shown in the two transcripts — without making the data structure opaque.

The three-tier reflection system per axis (strong internal / mild external / deep external; strong contribution / mild entitlement / deep entitlement; etc.) was designed to avoid binary outputs. Real humans have mixed days. An employee who answered externally on the first question but found a choice on the second gets A1_R_EXT_AWARE — a reflection that acknowledges the difficulty without ignoring the agency they located. This required the `signal_count` condition type in the routing engine, which checks whether a non-dominant signal has at least one count.

---

### Psychological Sources

- **Rotter, J.B. (1954).** *Social Learning and Clinical Psychology.* The foundational locus of control framework. Rotter's original 23-item scale informed which kinds of attributions (effort, luck, others, circumstance) to encode as options.
- **Dweck, C. (2006).** *Mindset: The New Psychology of Success.* The growth mindset framing informed A1_Q_EXT specifically — the assumption embedded in "can you find one?" models the belief that agency is findable and learnable.
- **Organ, D.W. (1988).** *Organizational Citizenship Behavior.* The distinction between in-role and extra-role behavior directly informs A2_Q_BEYOND ("did you do anything outside your job description?"), which probes OCB discretionary behavior.
- **Campbell, W.K. et al. (2004).** Psychological entitlement as a stable trait vs. situational response informed the decision to avoid moralizing: entitlement is a lens people hold, not a character flaw. The reflection text reflects this.
- **Maslow, A.H. (1969).** *The Farther Reaches of Human Nature.* The self-transcendence concept as the apex of the hierarchy, argued as distinct from self-actualization, directly structures Axis 3's progression from narrow (self-focused) to wide (customer/community-focused).
- **Batson, C.D. (2011).** *Altruism in Humans.* The distinction between perspective-taking (cognitive, structural) and empathy (affective) informed the phrasing in A3_Q_WIDE — "a specific colleague who had it harder than I did" is a perspective-taking prompt, not an empathy prompt.

---

### What I Would Improve With More Time

**More branching richness on Axis 2.** The "mixed" entitlement case — an employee who gave generously but admitted they hoped to be noticed — is psychologically interesting (it's common) but currently gets routed to A2_R_ENTITLE_MILD, which slightly undersells the ambivalence. A dedicated "mixed" reflection for this profile would be more honest.

**A fourth meta-axis.** One dimension missing from the current tree: *energy*. An employee running on empty is likely to score externally and narrowly not because of mindset but because of depletion. Adding a brief energy/capacity probe at the start ("what's your tank level right now?") would allow the reflections to qualify their insights — "at full capacity, your instinct toward agency is strong; today was a resource issue, not a mindset issue." This requires care to avoid becoming an excuse engine, but used well it would make the tool more honest.

**Longitudinal state.** The current tree produces a one-session snapshot. Saving signal tallies across sessions and surfacing trends ("over the last 5 sessions, you've skewed external on Axis 1 three times") would transform it from a reflection tool into a growth tracker. The data structure already supports this — sessions produce JSON state that could be stored and compared.

**Question A3_Q_MEANING** is the weakest link in the tree. The hypothetical framing ("what would you change?") is useful but slightly distancing. An alternative probe — "did anyone today need something from you that you couldn't give them?" — would be more concrete and more likely to produce the moment of pause the assignment aims for.
