---
aliases:
  - ELEC 2400 summing amplifier
  - ELEC2400 summing amplifier
  - HKUST ELEC 2400 summing amplifier
  - HKUST ELEC2400 summing amplifier
  - summing amplifier
tags:
  - flashcard/active/special/academia/HKUST/ELEC_2400/summing_amplifier
  - language/in/English
---

# summing amplifier

A summing amplifier adds several inputs into one output, each weighted by its own resistor. The circuit is an inverting amplifier with extra input branches: the virtual ground that sets the gain also lets the branch currents add without disturbing one another. Every input comes out inverted, and each branch costs one resistor beside the shared feedback resistor.

---

Flashcards for this section are as follows:

- a summing amplifier takes $V_{s1}$ through $R_1$ and $V_{s2}$ through $R_2$ into the inverting terminal of an operational amplifier, with $R_f$ returning from the output; what is $V_o$, and why do the branches not disturb each other? ::@:: $V_o = -\frac{R_f}{R_1}V_{s1} - \frac{R_f}{R_2}V_{s2}$; the node they share sits at $0\text{ V}$, so each branch drives its own current into it and no branch changes another's.

## summing circuit

An inverting amplifier takes its input through $R_1$ into the inverting terminal and grounds the non-inverting terminal. $R_f$ returns from the output to that terminal. A summing amplifier is that circuit with more inputs: $V_{s1}$ through $R_1$ and $V_{s2}$ through $R_2$ both reach the inverting terminal, sharing the one $R_f$.

The non-inverting terminal sits at ground, so the virtual short pins the shared node at $0\text{ V}$ as a [virtual ground](virtual%20ground.md). Because the node never moves, each branch drives ground through its own resistor, and no branch changes what another carries.

No current enters the inverting terminal, so the branch currents leave through $R_f$: $\frac{V_{s1}}{R_1} + \frac{V_{s2}}{R_2} = -\frac{V_o}{R_f}$. Solving for the output gives $V_o = -\frac{R_f}{R_1}V_{s1} - \frac{R_f}{R_2}V_{s2}$, a weighted sum of the inputs. Each branch alone gives $-\frac{R_f}{R_i}V_{si}$, so the answers add.

With $R_f = 6\text{ k}\Omega$, $V_{s1} = 1\text{ V}$ through $3\text{ k}\Omega$ and $V_{s2} = 2\text{ V}$ through $2\text{ k}\Omega$, $V_o = -\frac{6\text{ k}\Omega}{3\text{ k}\Omega}\times 1\text{ V} - \frac{6\text{ k}\Omega}{2\text{ k}\Omega}\times 2\text{ V} = -2 - 6 = -8\text{ V}$. Keeping $V_{s2}(t) = 2\sin\omega t\text{ V}$ gives $V_o(t) = -2 - 6\sin\omega t\text{ V}$, swinging between $-8\text{ V}$ and $4\text{ V}$.

An audio mixer is the same circuit with more inputs and a variable resistor in each branch to set that branch's gain. Karaoke machines, equalizers and synthesizers use it. Driving those branches with bits instead of signals makes it a [digital-to-analog converter](digital-to-analog%20converter.md).

![two-input summing amplifier: both sources reach the inverting input through their own resistor, the feedback resistor R f returns from the output to the same node, and the non-inverting input is grounded](attachments/summing_amplifier.svg)

---

Flashcards for this section are in the following format:

- the summing amplifier: three or more inputs each reach the inverting terminal of an operational amplifier through their own resistor, with one feedback resistor $R_f$ from the output; what fixes the shared node, and what does that make each branch do? ::@:: The grounded non-inverting terminal plus the virtual short pin the node at $0\text{ V}$, so each branch drives its own $\frac{V_{si}}{R_i}$ into it as if into ground.
- the summing amplifier: why can a summing amplifier with feedback $R_f$ be read as several inverting amplifiers added together? ::@:: Each branch alone gives $-\frac{R_f}{R_i}V_{si}$, and the shared node stays at $0\text{ V}$ however many branches feed it, so the separate answers add.
- a summing amplifier with feedback $R_f$: how is it built from an inverting amplifier, and which resistor do the branches share? ::@:: $R_f$ is a single feedback resistor shared by all branches, and one input resistor per extra input joins them at the same virtual-ground node.
- what a summing amplifier costs: what does a summing amplifier with the shared $R_f$ cost, compared with the inverting amplifier it is built from? ::@:: A resistor in every input branch beside $R_f$ itself, and an inverted sign on every input.
- summing amplifier with two DC sources: with $R_f = 6\text{ k}\Omega$, $V_{s1} = 1\text{ V}$ through $3\text{ k}\Omega$ and $V_{s2} = 2\text{ V}$ through $2\text{ k}\Omega$, what is $V_o$? ::@:: $V_o = -\frac{6\text{ k}\Omega}{3\text{ k}\Omega}\times 1\text{ V} - \frac{6\text{ k}\Omega}{2\text{ k}\Omega}\times 2\text{ V} = -2 - 6 = -8\text{ V}$.
- summing amplifier with an alternating input: the same circuit keeps $V_{s1} = 1\text{ V}$ while $V_{s2}(t) = 2\sin\omega t\text{ V}$; what is $V_o(t)$, and between which values does it swing? ::@:: $V_o(t) = -2 - 6\sin\omega t\text{ V}$, swinging between $-8\text{ V}$ and $4\text{ V}$.
- audio mixer: how does a summing amplifier become an audio mixer, and which applications use that arrangement? ::@:: More inputs are added, and a variable resistor in each input branch adjusts that branch's gain; karaoke machines, equalizers and synthesizers use it.
- a two-input summing amplifier with sources $V_{s1}$ and $V_{s2}$ and feedback $R_f$: where do the two branches meet, and what returns from the output? ::@:: They meet at the inverting terminal, and $R_f$ returns from the output to that node. <p> ![two-input summing amplifier: both sources reach the inverting input through their own resistor, the feedback resistor R f returns from the output to the same node, and the non-inverting input is grounded](attachments/summing_amplifier.svg)
