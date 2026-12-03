---
aliases:
  - ELEC 2400 differential amplifier
  - ELEC2400 differential amplifier
  - HKUST ELEC 2400 differential amplifier
  - HKUST ELEC2400 differential amplifier
  - difference amplifier
  - differential amplifier
tags:
  - flashcard/active/special/academia/HKUST/ELEC_2400/differential_amplifier
  - language/in/English
---

# differential amplifier

A differential amplifier amplifies the difference between its two inputs and suppresses whatever those two inputs share. Four resistors and one operational amplifier do it.

---

Flashcards for this section are as follows:

- what does a differential amplifier do with a voltage that appears equally on both of its inputs? ::@:: It suppresses that common part and amplifies only the difference.

## difference amplifier

Two matched pairs make the four resistors. One $R_1$ runs from $V_1$ to the inverting terminal, with $R_2$ returning from the output to that terminal. The other $R_1$ runs from $V_2$ to the non-inverting terminal, with $R_2$ from there to ground, so that side is a plain divider: $V_+ = \frac{R_2}{R_1+R_2}V_2$.

The output returns to the inverting terminal, so the loop is negative feedback and the virtual short holds $V_- = V_+$. Neither terminal draws current, so the same current runs through the inverting-side $R_1$ and $R_2$ and their drops follow the ratio the non-inverting divider sets: $V_o = \frac{R_2}{R_1}(V_2-V_1)$.

With $V_2$ at zero the circuit is an [inverting amplifier](inverting%20amplifier.md) that answers $V_1$ with $-\frac{R_2}{R_1}V_1$. With $V_1$ at zero instead, $V_2$ reaches the non-inverting terminal through its own $R_1$ and $R_2$, arrives scaled by $\frac{R_2}{R_1+R_2}$, and is amplified by $1+\frac{R_2}{R_1}$, which comes to $\frac{R_2}{R_1}V_2$. The two answers add to $\frac{R_2}{R_1}(V_2-V_1)$, and that sum is why the pairs must match.

With $V_1 = 1\text{ V}$, $V_2 = 2\text{ V}$, $R_1 = 2\text{ k}\Omega$ and $R_2 = 10\text{ k}\Omega$, $V_o = \frac{10\text{ k}\Omega(2\text{ V}-1\text{ V})}{2\text{ k}\Omega} = 5\text{ V}$.

Changing the gain means changing two resistors, all the $R_1$'s or all the $R_2$'s. The input resistance is low as well.

Drive the pair from one floating source tied between $V_1$ and $V_2$: the virtual short holds both amplifier terminals at one potential, so one loop closes from the source through both $R_1$ and across that short. Call its current $I_{in}$. No other loop shares the source or either $R_1$: the loop stops at the two junctions where an $R_2$ meets its terminal. So this mesh current is also the current actually flowing in the input path.

KVL round it gives $I_{in} = \frac{V_2-V_1}{2R_1}$: the pair shows $2R_1$ between its inputs, and a lower $R_1$ gains more by lowering it.

That one mesh current describes both $R_1$ only because the source floats: with nothing else attached, the current leaving one terminal returns through the other.

Ground each input at its own source and the mesh stops being the branch: the non-inverting $R_1$ also closes the divider from $V_2$ through $R_2$ to ground. Several loops then share that branch, so one mesh current is a term of the branch current rather than the whole of it. The two sides part company, $V_1$ driving $R_1$ into a node held at $V_+$ while $V_2$ sees $R_1$ in series with $R_2$ down to ground.

Mismatched source resistances unbalance the two paths further and let the common part through. The [instrumentation amplifier](instrumentation%20amplifier.md) buffers both inputs and removes all three limits.

![difference amplifier: the source V 1 reaches the inverting input through R 1 with R 2 returning from the output, and the source V 2 reaches the non-inverting input through its own matched R 1 with its own R 2 to ground](attachments/difference_amplifier.svg)

![difference amplifier input mesh: one floating source V 2 minus V 1 sits between the two matched R 1 resistors, a circular arrow marks the mesh, a dotted virtual short joins the two amplifier terminals, and the input current is the source difference over twice R 1](attachments/difference_amplifier_iin_mesh.svg)

---

Flashcards for this section are in the following format:

- a difference amplifier has $V_1$ through $R_1$ into the inverting terminal of an operational amplifier, $R_2$ from the output to that terminal, $V_2$ through its own $R_1$ into the non-inverting terminal, and $R_2$ from there to ground; what is $V_+$, and what is $V_o$? ::@:: $V_+ = \frac{R_2}{R_1+R_2}V_2$, and the matched pairs carry it to $V_o = \frac{R_2}{R_1}(V_2-V_1)$.
- a difference amplifier's non-inverting side is a divider of $R_1$ and $R_2$ from $V_2$ to ground; why does that divider matter to the inverting side? ::@:: The virtual short puts $V_-$ at $V_+$, so the divider sets the inverting side's terminal voltage, and that fixes the current through its own $R_1$ and $R_2$.
- a difference amplifier is driven by one floating source tied between $V_1$ and $V_2$; why is the loop current $I_{in}$ also the current through each $R_1$? ::@:: The virtual short holds both terminals at one potential, so the source, both $R_1$ and that short form one loop that stops where each $R_2$ meets its terminal; no other loop shares those branches, so $I_{in} = \frac{V_2-V_1}{2R_1}$ is the real input current. <p> ![difference amplifier input mesh: one floating source V 2 minus V 1 sits between the two matched R 1 resistors, a circular arrow marks the mesh, a dotted virtual short joins the two amplifier terminals, and the input current is the source difference over twice R 1](attachments/difference_amplifier_iin_mesh.svg)
- in a difference amplifier driven by one floating source, the loop current is also the current in both $R_1$; what happens to the non-inverting $R_1$ once each input has its own grounded source? ::@:: The non-inverting branch also closes the divider from $V_2$ through $R_2$ to ground, so several loops share it, and its current becomes a mixture rather than one mesh current.
- a difference amplifier's input resistance is quoted as $2R_1$; under what drive does that hold, and what changes when each input has its own grounded source? ::@:: It holds when one floating source sits between $V_1$ and $V_2$, so both $R_1$ carry the same current; with grounded sources the two currents differ, because $V_2$ also feeds its own $R_2$ down to ground.
- a difference amplifier gives $-\frac{R_2}{R_1}V_1$ for $V_1$ alone when $V_2 = 0$; what does $V_2$ alone contribute, and why must the two resistor pairs match? ::@:: $V_2$ alone arrives scaled by $\frac{R_2}{R_1+R_2}$ and is then amplified by $1+\frac{R_2}{R_1}$, giving $\frac{R_2}{R_1}V_2$; matched pairs make the two ratios equal, so the terms cancel into $\frac{R_2}{R_1}(V_2-V_1)$.
- a difference amplifier's non-inverting terminal is fed by $V_2$ through $R_1$, and its inverting terminal by $V_1$ through $R_1$ into a node held at $V_+$; what does each source see? ::@:: $V_2$ sees $R_1$ in series with $R_2$ down to ground, since nothing enters the non-inverting terminal, while $V_1$ drives $R_1$ into a node held at $V_+$. The two loads differ, so matched source resistances keep the two paths balanced.
- a difference amplifier with $R_1 = 2\text{ k}\Omega$ and $R_2 = 10\text{ k}\Omega$ takes $V_1 = 1\text{ V}$ and $V_2 = 2\text{ V}$; what is $V_o$? ::@:: $V_o = \frac{10\text{ k}\Omega(2\text{ V}-1\text{ V})}{2\text{ k}\Omega} = 5\text{ V}$.
- a difference amplifier with two $R_1$ and two $R_2$ sets its gain $\frac{R_2}{R_1}$: why does changing the ratio cost two resistor changes, and what input resistance does it present? ::@:: Every $R_1$ or every $R_2$ must change together, and the input resistance is only $2R_1$, so the pair draws $I_{in} = \frac{V_2-V_1}{2R_1}$, which grows as $R_1$ is lowered for more gain.
- a difference amplifier with $V_1$, $V_2$, $R_1$ and $R_2$: which resistor pairs share a value, and which source reaches which terminal? ::@:: $V_1$ reaches the inverting terminal through $R_1$ with $R_2$ in feedback, and $V_2$ reaches the non-inverting terminal through its own $R_1$ with its own $R_2$ to ground. <p> ![difference amplifier: the source V 1 reaches the inverting input through R 1 with R 2 returning from the output, and the source V 2 reaches the non-inverting input through its own matched R 1 with its own R 2 to ground](attachments/difference_amplifier.svg)
