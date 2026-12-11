---
aliases:
  - ELEC 2400 Kirchhoff's circuit laws
  - ELEC2400 Kirchhoff's circuit laws
  - HKUST ELEC 2400 Kirchhoff's circuit laws
  - HKUST ELEC2400 Kirchhoff's circuit laws
  - KCL
  - KVL
  - Kirchhoff's circuit laws
  - Kirchhoff's current law
  - Kirchhoff's voltage law
tags:
  - flashcard/active/special/academia/HKUST/ELEC_2400/Kirchhoff_s_circuit_laws
  - language/in/English
---

# Kirchhoff's circuit laws

Kirchhoff's circuit laws are the two equalities that govern the currents and voltages of the lumped-element model. Kirchhoff's current law constrains the currents meeting at a node, Kirchhoff's voltage law the voltages taken round a loop, and both hold at every instant, so they apply to a changing circuit as well as a steady one.

Each rests on a conservation principle: the current law on charge, the voltage law on energy. Those principles also fix when each law may be used, since a circuit that breaks them breaks the law with it.

---

Flashcards for this section are as follows:

- the two laws: what does Kirchhoff's current law constrain, and what does the voltage law constrain? ::@:: Kirchhoff's circuit laws are the two instantaneous equalities of the lumped-element model: the current law constrains the currents at a node and the voltage law constrains the voltages round a loop. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- namesake ::@:: Gustav Robert Kirchhoff, who lived from 1824 to 1887. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->

<!-- check: ignore-next-line[header_style]: Kirchhoff is a proper noun -->
## Kirchhoff's current law

Kirchhoff's current law states that at any instant the algebraic sum of the currents entering a node is zero, $\sum i = 0$, a current leaving the node counting with the opposite sign. It reads more conveniently as current in equals current out, $\sum I_{\text{in}} = \sum I_{\text{out}}$.

The law follows from [conservation of charge](electric%20charge.md#conservation%20of%20charge): charge entering a node must leave it instantaneously, so the net charge does not accumulate, and $\sum q_i = 0$ gives $\frac{d}{dt}\sum q_i = 0$.

The derivation assumes something further, that the net charge inside each element does not change, so an element passes on what enters it. Writing $q_i$ for the net charge inside the $i$-th element, a different quantity from the charge that has moved through a given plane, the assumption is $\frac{dq_i}{dt} = 0$ for every element, and it makes the current the same on both sides of an element.

At a node fed by five currents it gives $I_1 - I_2 + I_3 - I_4 + I_5 = 0$ where $I_2$ and $I_4$ leave, or $I_1 + I_3 + I_5 = I_2 + I_4$ in current-in, current-out form. Where $I_1 = 5\text{ A}$ meets $I_8 = -2\text{ A}$, $I_1 = I_6 + I_8$ gives $I_6 = 7\text{ A}$; sources of $10\text{ A}$ and $5\text{ A}$ feeding one node deliver $I = 15\text{ A}$ to the branch that remains; and a node admitting $5\text{ A}$ while sending out $10\text{ A}$ admits no solution, so the circuit is invalid.

Two nodes joined by a wire alone are one node, because a wire holds no element, so the voltage between them is zero. The current through that wire is not fixed by this, though: it is whatever the rest of the circuit pushes through.

Which direction counts as positive is a free choice. With $i_1$ and $i_2$ drawn into a node and $i_3$ and $i_4$ drawn out, taking _in_ as positive gives $i_1 + i_2 + (-1)i_3 + (-1)i_4 = 0$, while taking _out_ as positive gives $(-1)i_1 + (-1)i_2 + i_3 + i_4 = 0$; the two constrain the node identically. When every branch arrow is drawn into the node the signed form reduces to the plain sum $i_1 + i_2 + i_3 + i_4 = 0$, which forces some values to be negative: currents that all run inward cannot otherwise sum to zero.

---

Flashcards for this section are as follows:

- current law at a node: what constraint does it put on the currents meeting at a node? ::@:: At any instant the algebraic sum of the currents entering a node is zero, equivalently current in equals current out. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- signed sum at a node: a node receives $I_1$, $I_3$, and $I_5$ and sends out $I_2$ and $I_4$; what equation does the current law give, in both forms? ::@:: $I_1 + I_3 + I_5 = I_2 + I_4$, or $I_1 - I_2 + I_3 - I_4 + I_5 = 0$ with $I_2$ and $I_4$ counted negative. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- conservation basis: which conservation principle does $\sum i = 0$ follow from, and through what intermediate statement? ::@:: Conservation of charge: the net charge at a node does not accumulate, so $\sum q_i = 0$ implies $\sum i = 0$. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- element assumption: what must be assumed about $\frac{dq_i}{dt}$ inside each circuit element for the current on both sides of it to be equal? ::@:: That the net charge inside each element does not change, $\frac{dq_i}{dt} = 0$. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- invalid circuit: a $10\text{ A}$ source runs from A to B while a $5\text{ A}$ source feeds A; what does the current law say at A? ::@:: $5\text{ A} \ne 10\text{ A}$, so no solution exists and the circuit is invalid. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- parallel sources feeding a node: sources of $10\text{ A}$ and $5\text{ A}$ feed one node and a single branch carries what remains; what current does that branch carry? ::@:: $I = 10\text{ A} + 5\text{ A} = 15\text{ A}$. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- unknown branch current: a node receives $I_1 = 5\text{ A}$ and sends out $I_8 = -2\text{ A}$ along one branch; what is the remaining outgoing current $I_6$? ::@:: $I_1 = I_6 + I_8$ gives $I_6 = I_1 - I_8 = 5\text{ A} - (-2\text{ A}) = 7\text{ A}$. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- wire between nodes: two nodes are joined by a wire alone; are they one node, what is $V_{AB}$, and is the wire current $I_y$ determined? ::@:: They are one node and the voltage between them is $V_{AB} = 0$, but the wire current cannot be determined from that fact. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- choosing the positive direction: a node has $i_1$ and $i_2$ drawn in and $i_3$ and $i_4$ drawn out; what do the two signed forms of the law give, and do they constrain the node in the same way? ::@:: Taking _in_ as positive gives $i_1 + i_2 + (-1)i_3 + (-1)i_4 = 0$ and taking _out_ as positive gives $(-1)i_1 + (-1)i_2 + i_3 + i_4 = 0$; they constrain it identically. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- all arrows drawn inward: four branch currents $i_1$ to $i_4$ all have their arrows drawn into the node, with values $3\text{ A}$, $2\text{ A}$, $-4\text{ A}$, and $-1\text{ A}$; what does the law give? ::@:: $i_1 + i_2 + i_3 + i_4 = 0$, satisfied as $(+3) + (+2) + (-4) + (-1) = 0$ and as $(-3) + (-2) + (+4) + (+1) = 0$. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- why some values must be negative: four branch currents all have their arrows drawn into one node; why must some of the values come out negative? ::@:: Currents that all run inward can sum to zero only if some of them in fact run outward, against their arrows. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->

<!-- check: ignore-next-line[header_style]: Kirchhoff is a proper noun -->
## Kirchhoff's voltage law

Kirchhoff's voltage law states that at any instant the algebraic sum of the branch voltages around a loop is zero, $\sum v_i = 0$, a voltage rise counting positive and a drop negative.

It holds only when the electric field is conservative, which needs no varying magnetic field through the circuit outside its elements, so that no invisible source arises from induction. Faraday's law gives the voltage round a loop as $\oint E \cdot dl = -\iint \frac{\partial B}{\partial t} \cdot dS$, which vanishes exactly when the flux term does.

Reading a loop means summing the marked voltages in one direction, and the loop need not be a walkable path. Take a mesh holding a $5\text{ V}$ source, a $10\text{ V}$ source, and an unknown $V_o$, and track it through the rises: $-5\text{ V} - 10\text{ V} + V_o = 0$, so $V_o = 15\text{ V}$. Now put the $10\text{ V}$ and $5\text{ V}$ sources in parallel instead. The same reading gives $10\text{ V} - 5\text{ V} = 5\text{ V} \ne 0$, so no solution exists, and unequal voltage sources cannot be connected in parallel.

A loop driven by a current source alone shows the same discipline from the other side. A $2\text{ A}$ source in series with a $4\text{ V}$ source and a $2\ \Omega$ resistor forces $I_R = 2\text{ A}$ through the resistor. Its marked polarity opposes the current, so the marked voltage is $V_2 = -I_R \times 2\ \Omega = -4\text{ V}$. The rest of the loop then gives $4\text{ V} + V_1 = -V_2$, so $V_1 = 0\text{ V}$ across the current source. With the $4\text{ V}$ source and the $2\ \Omega$ resistor sharing a node across a $2\text{ A}$ source instead, $I_1 = \frac{4\text{ V}}{2\ \Omega} = 2\text{ A}$, $I_2 = I_1 - 2\text{ A} = 0\text{ A}$, and $V_A = -4\text{ V}$. Grounding the same loop at its far end instead gives $V_D = 4\text{ V}$ and $V_C = V_D + 2\text{ A} \times 4\ \Omega = 12\text{ V}$.

The sign of a term is fixed by the element's marked polarity read against the direction of travel: passing from the $-$ mark to the $+$ mark is a rise and counts positive, passing from $+$ to $-$ a drop and counts negative. Marks facing opposite ways round a loop therefore always carry opposite signs, as with $V_1 + V_2 = 0$ for a source marked $+$ at the top beside a load marked $-$ at the top. Reversing both marks gives $(-1)V_1 + (-1)V_2 = 0$, which is the same $V_1 + V_2 = 0$: $V_1$ negative still goes with $V_2$ positive. A longer loop is read the same way, one element at a time, each term taking the sign of its own mark against the direction of travel.

Circuit lines in these notes follow one notation. `(X)` names a node, and `(GND)` is the zero-volt ground node. `[...]` holds one element, with its value and marks spelled out in words. The dash joining consecutive items is a wire, and `A ∥ B` puts two elements in parallel between the same pair of nodes. The line `(A) — [2 Ω] — (B)` reads node $A$ feeding a $2\ \Omega$ resistor that reaches node $B$.

---

Flashcards for this section are as follows:

- voltage law around a loop: what does it require of the branch voltages taken round a loop? ::@:: At any instant the algebraic sum of the branch voltages around a loop is zero, counting a rise as positive and a drop as negative. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- sign convention: a loop is tracked through a resistor and then through a source; which sign does a voltage rise take and which a drop? ::@:: A rise is positive and a drop is negative. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- field assumption: under what condition on the electric field does the voltage law hold? ::@:: Only when the field is conservative, which requires that no varying magnetic field links the circuit outside its elements. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- induction: Faraday's law gives the voltage round a loop as a closed line integral of $E$; what makes it zero? ::@:: The magnetic flux term $-\iint \frac{\partial B}{\partial t} \cdot dS$ vanishes when no varying magnetic field passes through the circuit. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- loop walk: a loop visits nodes $A \to B \to C \to D \to E \to A$; must that sequence be a physically walkable path? ::@:: No: it is a reading order for the branch voltages, not a route anyone travels. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- reading a loop: in which direction are a loop's marked branch voltages summed, and what fixes each one's sign? ::@:: In one chosen direction, with each voltage taking the sign its own mark gives read against that direction. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- reading a circuit line: in the notation `(X) — [elements] — (Y)`, what do the parentheses, the brackets, the dash, and `∥` mean? ::@:: `(X)` names a node, with `(GND)` the zero-volt ground node; `[...]` holds one element with its value and marks spelled out; `—` is a wire joining consecutive items; and `A ∥ B` puts A and B in parallel between the same pair of nodes. <!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->
- unknown mesh voltage: a clockwise mesh `[5 V source, + up] — [10 V source, + up] — [V_o marked, + down]` holds a $5\text{ V}$ source and a $10\text{ V}$ source in the same sense and an unknown $V_o$ opposed to them; what is $V_o$? ::@:: $-5\text{ V} - 10\text{ V} + V_o = 0$, so $V_o = 15\text{ V}$. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- unequal parallel sources: a mesh has a $10\text{ V}$ source and a $5\text{ V}$ source in parallel, `[10 V source, + up] ∥ [5 V source, + up]`; what does the voltage law give, and what follows? ::@:: $10\text{ V} - 5\text{ V} = 5\text{ V} \ne 0$, so no solution exists and the circuit is invalid: unequal voltage sources cannot be connected in parallel. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- series current source: a $2\text{ A}$ source drives one loop, `[2 A source, right] — [4 V source] — [2 Ω]`, holding a $4\text{ V}$ source and a $2\ \Omega$ resistor whose marked voltage $V_2$ puts its $+$ at the far side of the $2\ \Omega$, against the current; find $I_R$ and $V_2$. ::@:: $I_R = 2\text{ A}$ and $V_2 = -I_R \times 2\ \Omega = -4\text{ V}$, since the marked polarity is opposite to the current. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- voltage across a current source: a $2\text{ A}$ source drives one loop, `[2 A source, right] — [4 V source] — [2 Ω]`, holding a $4\text{ V}$ source and a $2\ \Omega$ resistor whose marked voltage $V_2$ puts its $+$ at the far side of the $2\ \Omega$, against the current, so $V_2 = -4\text{ V}$; what is the voltage $V_1$ across the current source? ::@:: $4\text{ V} + V_1 = -V_2 = 4\text{ V}$, so $V_1 = 0\text{ V}$. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-02-22T00:00:00.000Z,91,91.47185982,1,2,3,0,0,2026-11-23T00:00:00.000Z-->
- current source against a voltage source, node law: node (A) joins three branches to ground, a $2\ \Omega$ resistor, a $2\text{ A}$ source drawing out of (A), and a $4\text{ V}$ source with its $+$ at ground, `(A) — [2 Ω] — (GND)`, `(A) — [2 A source, down] — (GND)`, and `(A) — [4 V source, + at (GND) and − at (A)] — (GND)`; find $V_A$ and $I_1$, the current up through the $2\ \Omega$ into (A). ::@:: $V_A = 0 - 4\text{ V} = -4\text{ V}$, and $I_1 = \frac{0 - V_A}{2\ \Omega} = \frac{4\text{ V}}{2\ \Omega} = 2\text{ A}$. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- current source against a voltage source, source branch: in the worked circuit `(A) — [2 Ω] — (GND)`, `(A) — [2 A source, down] — (GND)`, and `(A) — [4 V source, + at (GND) and − at (A)] — (GND)`, $I_1 = 2\text{ A}$ enters (A) through the resistor and $I_2$ is the current in the $4\text{ V}$ source branch; what is $I_2$? ::@:: $I_2 = I_1 - 2\text{ A} = 0\text{ A}$: the $2\text{ A}$ entering through the $2\ \Omega$ leaves through the $2\text{ A}$ source, so the $4\text{ V}$ branch carries nothing. <!--SR:!fsrs,2027-01-03T00:00:00.000Z,46,46.11240801,1.26535424,2,3,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- node voltages in a loop: a $2\text{ A}$ source drives a $4\ \Omega$ resistor and a $4\text{ V}$ source in series through the loop `(GND) — [4 Ω] — (A) — [4 V source, + at (A)] — (B) — [2 A source, down] — (GND)`, the $2\text{ A}$ flowing from ground through the $4\ \Omega$ into (A), with $V_A$ between them; find $I_{R1}$, $V_A$, and $V_B$ at the source's far terminal. ::@:: $I_{R1} = 2\text{ A}$, $V_A = 0 - 2\text{ A} \times 4\ \Omega = -8\text{ V}$, and $V_B = V_A - 4\text{ V} = -12\text{ V}$. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- mirrored loop: a $2\text{ A}$ source drives a $4\text{ V}$ source and a $4\ \Omega$ resistor in series through the loop `(GND) — [2 A source, up] — (C) — [4 Ω] — (D) — [4 V source, + at (D)] — (GND)`, with the loop grounded at the $4\text{ V}$ source's far end; find $I_{R2}$, $V_D$ across the source, and $V_C$ across the resistor. ::@:: $I_{R2} = 2\text{ A}$, $V_D = 0 + 4\text{ V} = 4\text{ V}$, and $V_C = V_D + 2\text{ A} \times 4\ \Omega = 12\text{ V}$. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- sign against the marked polarity: a loop is tracked through an element; what sign does passing from its $-$ mark to its $+$ mark take, and what does passing the other way take? ::@:: A rise from $-$ to $+$ counts positive, and a drop from $+$ to $-$ counts negative. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- marks facing opposite ways: a loop holds a source with marked voltage $V_1$ beside a load $R_L$ with marked voltage $V_2$, drawn `[V₁ marked, + at top] — [R_L marked, − at top]`; what equation does the law give, and what follows? ::@:: $V_1 + V_2 = 0$, so the two always carry opposite signs. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- reversing both marks: a loop holds a source with marked voltage $V_1$ beside a load $R_L$ with marked voltage $V_2$, drawn `[V₁ marked, − at top] — [R_L marked, + at top]` with both marks the reverse of $+$ at the top on the source and $-$ at the top on the load; what equation does the law give, and what follows? ::@:: $(-1)V_1 + (-1)V_2 = 0$, which reduces to $V_1 + V_2 = 0$: reversing every mark negates every term and leaves the constraint unchanged, so the two marked voltages still carry opposite signs, $V_1$ negative going with $V_2$ positive and $V_1$ positive with $V_2$ negative. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- a longer loop: does the sign of a term depend on how many elements the loop holds? ::@:: No: each term takes the sign of its own mark read against the direction of travel, whatever the loop's length. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->

### reversing every mark in a loop

Reversing the marks on every element of a loop negates every term of its equation and leaves the solution unchanged, so the two readings of one loop are the same constraint. A $24\text{ V}$ source, a $6\ \Omega$ resistor, and a $2\ \Omega$ resistor in one loop, with the current $I_1$ running through the $6\ \Omega$ and on down through the $2\ \Omega$, reads as $V_1 + V_2 + V_3 = 0$ and so as $+(24 - 0) + (-I_1)(6) + (-I_1)(2) = 0$, which gives $24 = 8I_1$ and $I_1 = 3\text{ A}$. Reversing the marks on the source and on the $6\ \Omega$ reads as $(-V_1) + (-V_2) + V_3 = 0$ and expands to $+[-(0 - 24)] + [-(I_1)(6)] + (-I_1)(2) = 0$, giving the same $24 = 8I_1$ and the same $I_1 = 3\text{ A}$.

---

Flashcards for this section are as follows:

- reversing every mark: what does it do to a loop's equation, and what does it do to the solution? ::@:: Reversing the marks on every element of a loop negates each term of its equation and leaves the solution unchanged, so both readings state the same constraint. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- the first reading: a $24\text{ V}$ source, a $6\ \Omega$, and a $2\ \Omega$ in one loop carry $I_1$ through the $6\ \Omega$ and down through the $2\ \Omega$; what does the loop equation give? ::@:: $V_1 + V_2 + V_3 = 0$, that is $+(24 - 0) + (-I_1)(6) + (-I_1)(2) = 0$, so $24 = 8I_1$ and $I_1 = 3\text{ A}$. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- the reversed reading: a $24\text{ V}$ source, a $6\ \Omega$ resistor, and a $2\ \Omega$ resistor form one loop carrying $I_1$ down through both resistors, and the marks on the source and on the $6\ \Omega$ are reversed; what does the equation give? ::@:: $(-V_1) + (-V_2) + V_3 = 0$, that is $+[-(0 - 24)] + [-(I_1)(6)] + (-I_1)(2) = 0$, giving the same $I_1 = 3\text{ A}$. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->

## ground reference

The voltage law follows from conservation of energy, with voltage the energy per unit charge, $V = E/q$: a gain in energy between two points is a voltage rise and a loss a drop.

Voltage is relative, so one node is taken as the [ground reference](voltage.md#ground%20reference) and assigned $0\text{ V}$, drawn as stacked horizontal strokes. Ground here is a node designation, not a physical connection to earth.

With a ground node the voltage law restates as: the voltage at a node, referred to ground, is the algebraic sum of the branch voltages along any path from ground to that node, whichever path is taken. A node reached one way through $+3\text{ V}$, $+2\text{ V}$, and $-4\text{ V}$ and another way through $+5\text{ V}$, $-10\text{ V}$, and $+6\text{ V}$ has node voltage $1\text{ V}$ either way.

---

Flashcards for this section are as follows:

- ground reference: how is one node designated, and how does the voltage law then give the voltage at any other node? ::@:: One circuit node is designated ground and assigned $0\text{ V}$; <!-- check: ignore-line[two_sided_calc_warning]: conceptual --> every other node voltage is the sum of the branch voltages along any path from ground to it, and that sum does not depend on the path. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-02-14T00:00:00.000Z,91,91.47185982,1,2,3,0,0,2026-11-15T00:00:00.000Z-->
- energy basis: how does the voltage law follow from conservation of energy and $V = E/q$? ::@:: Voltage is energy per unit charge, $V = E/q$, so a gain in energy along a branch is a voltage rise and a loss is a drop, and the rises and drops round a closed loop cancel. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- path independence: a node is reached from ground by two different paths; do the two branch-voltage sums agree? ::@:: Yes: the node voltage referred to ground is the same along every path, since both sums are that node voltage. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- path sum: a node is reached from ground through branches bearing $+3\text{ V}$, $+2\text{ V}$, and $-4\text{ V}$, and by another route through $+5\text{ V}$, $-10\text{ V}$, and $+6\text{ V}$; what is the node voltage? ::@:: $+3\text{ V} + 2\text{ V} - 4\text{ V} = 1\text{ V}$, and the other route gives $+5\text{ V} - 10\text{ V} + 6\text{ V} = 1\text{ V}$ as well. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- ground symbol: how is a ground node drawn, and must it be connected to earth? ::@:: As stacked horizontal strokes at the node; it is usually only a node designation, not a physical earth connection. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->

## external ground and supply connections

A circuit connected to the outside only through a single ground connection carries no current there, $I_{GND} = 0$, since the ground is a dead end with no return path.

With several ground connections the individual currents need not vanish, but their total does, $I_{GND1} + I_{GND2} + I_{GND3} = 0$, since no charge accumulates in the circuit.

With supplies connected as well, the total current entering through the supplies equals the total leaving through the grounds, $I_{S1} + I_{S2} = I_{GND1} + I_{GND2} + I_{GND3}$.

---

Flashcards for this section are as follows:

- external ground connections: what current does a circuit carry through them, and what follows when there are several grounds and supplies as well? ::@:: A circuit with one external ground connection carries no current there; with several grounds the currents need not each vanish but sum to zero, and with supplies connected the total supply current equals the total ground current. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- single ground: a circuit has one ground connection and no other external connection; what is the ground current $I_{GND}$? ::@:: $I_{GND} = 0$: the ground is a dead end with no return path. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- several grounds: a circuit has three ground connections but no supply connection; what constrains $I_{GND1}$, $I_{GND2}$, and $I_{GND3}$? ::@:: Their total is zero, $I_{GND1} + I_{GND2} + I_{GND3} = 0$; they need not each be zero. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- supplies and grounds together: a circuit is fed by two supplies $I_{S1}$ and $I_{S2}$ and grounded at three points $I_{GND1}$ to $I_{GND3}$; how do the five currents relate? ::@:: The total supply current equals the total ground current, $I_{S1} + I_{S2} = I_{GND1} + I_{GND2} + I_{GND3}$. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->

## in the phasor domain

Both laws hold at every instant, and a phasor stands for the whole sinusoid at once, so the laws hold on the phasors themselves: $\sum\mathbf{I} = 0$ at a node and $\sum\mathbf{V} = 0$ around a loop, as complex sums. The topology is unchanged, and only the arithmetic differs, because magnitudes no longer add and a gap of a quarter cycle lets two voltages cancel entirely ([phasor](phasor.md)).

---

Flashcards for this section are as follows:

- in the phasor domain / the statement: how do Kirchhoff's current and voltage laws read when every quantity is a phasor? ::@:: As complex sums that vanish, $\sum\mathbf{I} = 0$ at a node and $\sum\mathbf{V} = 0$ around a loop, because both laws hold at every instant. <!-- check: ignore-line[two_sided_calc_warning]: conceptual --> <!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->
- in the phasor domain / what changes: what is different about applying Kirchhoff's laws to a phasor circuit? ::@:: Only the arithmetic: the sums are complex, so magnitudes do not add and two voltages a quarter cycle apart can cancel. <!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->
