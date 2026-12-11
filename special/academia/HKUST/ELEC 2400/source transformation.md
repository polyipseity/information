---
aliases:
  - ELEC 2400 source transformation
  - ELEC2400 source transformation
  - HKUST ELEC 2400 source transformation
  - HKUST ELEC2400 source transformation
  - source conversion
  - source transformation
tags:
  - flashcard/active/special/academia/HKUST/ELEC_2400/source_transformation
  - language/in/English
---

# source transformation

Source transformation converts between the two forms of a linear network's equivalent, trading a voltage source in series with a resistor for a current source in parallel with the same resistor, and back. An ideal source on its own cannot be converted; the pair with its resistor can.

It is a statement about the terminals: the voltage and current seen from outside are preserved, and the quantities inside the replaced part are not.

---

Flashcards for this section are as follows:

- source transformation: what trade does it make between the series form and the parallel form, and what stays the same at the terminals? ::@:: Source transformation converts a voltage source $V$ in series with $R$ into a current source $\frac{V}{R}$ in parallel with $R$, and back, preserving the terminal voltage and current. <!-- check: ignore-line[two_sided_calc_warning]: conceptual --> <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->

## two forms

A linear network can be described by either its Thévenin or its Norton equivalent, and the validity of one proves the other. From the series form the parallel form follows by shorting the terminals, which drives $I_{sc} = \frac{V_{oc}}{R_{\text{eq}}}$ through the short. From the parallel form the series form follows by opening the terminals, where all of $I_{sc}$ passes through $R_{\text{eq}}$ and gives $V_{oc} = I_{sc}R_{\text{eq}}$.

Only the arrangement changes, series one way and parallel the other; the resistance stays the same.

---

Flashcards for this section are as follows:

- the two forms: how are the series and the parallel equivalents of a linear network related? ::@:: The two equivalent forms are interchangeable: series becomes parallel with $I_{sc} = \frac{V_{oc}}{R_{\text{eq}}}$, and parallel becomes series with $V_{oc} = I_{sc}R_{\text{eq}}$. <!-- check: ignore-line[two_sided_calc_warning]: conceptual --> <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- from series to parallel: how is the parallel form obtained from $V_{oc}$ in series with $R_{\text{eq}}$? ::@:: Short the terminals: the current that flows is $I_{sc} = \frac{V_{oc}}{R_{\text{eq}}}$, giving that current source in parallel with $R_{\text{eq}}$. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- from parallel to series: how is the series form obtained from $I_{sc}$ in parallel with $R_{\text{eq}}$? ::@:: Open the terminals: the whole $I_{sc}$ passes through $R_{\text{eq}}$, giving $V_{oc} = I_{sc}R_{\text{eq}}$ in series with $R_{\text{eq}}$. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- what is preserved: which quantity survives a source transformation? ::@:: The equivalent resistance, and with it the terminal voltage and current; only the arrangement of source and resistor changes. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->

## external quantities only

A transformation may be used only to compute voltages and currents external to the equivalent circuits. Quantities inside the network being replaced are not preserved, since the conversion rearranges exactly the elements whose currents and voltages are in question.

A $9\text{ A}$ source in parallel with a $3\ \Omega$ resistor, with a $6\ \Omega$ resistor across the same pair, converts to a $27\text{ V}$ source in series with the $3\ \Omega$ resistor; the $6\ \Omega$ resistor is the external element whose current $I_o$ is asked for. The current divider gives $I_{3\Omega} = 6\text{ A}$ and $I_o = 3\text{ A}$ in the original circuit. The transformed circuit still gives $I_o = 3\text{ A}$, but the $3\ \Omega$ resistor now carries $3\text{ A}$ rather than $6\text{ A}$: the transformation moved the very branch whose current was in question.

Circuit lines in these notes follow one notation: `(X)` names a node, with `(GND)` the zero-volt ground node; `[...]` holds one element, its value and marks spelled out in words; `—` is a wire joining consecutive items; and `A ∥ B` puts two elements in parallel between the same pair of nodes. The line `(A) — [2 Ω] — (B)` reads node $A$ feeding a $2\ \Omega$ resistor that reaches node $B$.

---

Flashcards for this section are as follows:

- external quantities only: which quantities survive a source transformation, and which are lost? ::@:: A source transformation is valid only for voltages and currents external to the equivalent circuits; quantities inside the transformed part are not preserved. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- worked conversion: a $9\text{ A}$ source in parallel with $3\ \Omega$, drawn `(Va) — [9 A source, up ∥ 3 Ω] — (GND)`, is transformed; what is the resulting series form? ::@:: A $27\text{ V}$ source in series with $3\ \Omega$, since $V_{oc} = 9\text{ A} \times 3\ \Omega = 27\text{ V}$. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- lost quantity: after that conversion the external $I_o = 3\text{ A}$ is unchanged while the $3\ \Omega$ resistor no longer carries $6\text{ A}$; why? ::@:: The transformation rearranges the elements whose internal current was asked for, so only external quantities survive it. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- reading a circuit line: in the notation `(X) — [elements] — (Y)`, what do the parentheses, the brackets, the dash, and `∥` mean? ::@:: `(X)` names a node, with `(GND)` the zero-volt ground node; `[...]` holds one element with its value and marks spelled out; `—` is a wire joining consecutive items; and `A ∥ B` puts A and B in parallel between the same pair of nodes. <!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

## reducing a circuit by transformation

Repeated transformation replaces simultaneous equations: each source-resistor pair is converted into whichever form makes the surrounding network reducible, and the series and parallel rules take over.

A circuit of a $2\text{ A}$ source across $4\ \Omega$ with a $4\text{ V}$ source and $4\ \Omega$ resistor alongside is solved in two moves. Turning the $4\text{ V}$ source and its resistor into a $1\text{ A}$ source across $4\ \Omega$ puts the two current sources in parallel and the two resistors in parallel, so $V_a = 3\text{ A} \times (4\ \Omega \| 4\ \Omega) = 6\text{ V}$. Converting the other branch instead gives the same answer by loop: $I = \frac{8\text{ V} - 4\text{ V}}{4\ \Omega + 4\ \Omega} = 0.5\text{ A}$ and $V_a = 8\text{ V} - 0.5\text{ A} \times 4\ \Omega = 6\text{ V}$.

A longer chain follows the same pattern, and the polarity of each reduced source has to be carried into the next step. A $40\text{ V}$ source across a $20\ \Omega$ and $30\ \Omega$ series pair, drawn `(A) — [20 Ω] — (T) — [30 Ω] — (GND)`, with `[40 V source, + up]` across `(A)` and `(GND)`, and `(T) — [5 A source, up ∥ 8 Ω] — (GND)`, reduces at the tap to $40 \times \frac{30}{20 + 30} = 24\text{ V}$ with $20\parallel 30 = 12\ \Omega$ across it. That result stands in parallel with the $5\text{ A}$ source and its $8\ \Omega$, which is a $5\text{ A} \times 8\ \Omega = 40\text{ V}$ source in series with $8\ \Omega$. The $\frac{40 - 24}{12 + 8} = 0.8\text{ A}$ circulating between the two leaves $24\text{ V} + 0.8\text{ A} \times 12\ \Omega = 33.6\text{ V}$ at the terminals, with $12\parallel 8 = 4.8\ \Omega$ across them.

---

Flashcards for this section are as follows:

- reducing a circuit by transformation: what does each successive conversion make possible for the surrounding network? ::@:: Repeated transformation converts source-resistor pairs into whichever form lets the surrounding network be reduced by series and parallel rules, avoiding simultaneous equations. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- why transform: what does transforming sources in turn replace? ::@:: The need to solve simultaneous equations: each conversion leaves the neighbouring network reducible by series and parallel rules. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- worked conversion and reduction: the circuit is `(Va) — [2 A source, up ∥ 4 Ω] — (GND)` and `(Va) — [4 V source, + up] — [4 Ω] — (GND)`; what does converting the voltage source give, and what is $V_a$? ::@:: The $4\text{ V}$ source and its resistor become a $1\text{ A}$ source across $4\ \Omega$, so the currents add and the resistors combine: $V_a = 3\text{ A} \times (4\ \Omega \| 4\ \Omega) = 6\text{ V}$. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- same answer by loop: the circuit is `(Va) — [2 A source, up ∥ 4 Ω] — (GND)` and `(Va) — [4 V source, + up] — [4 Ω] — (GND)`; converting the $2\text{ A}$ branch into its series form instead, what current runs and what is $V_a$? ::@:: $I = \frac{8\text{ V} - 4\text{ V}}{4\ \Omega + 4\ \Omega} = 0.5\text{ A}$ and $V_a = 8\text{ V} - 0.5\text{ A} \times 4\ \Omega = 6\text{ V}$. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
