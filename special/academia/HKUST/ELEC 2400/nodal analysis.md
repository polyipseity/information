---
aliases:
  - ELEC 2400 nodal analysis
  - ELEC2400 nodal analysis
  - HKUST ELEC 2400 nodal analysis
  - HKUST ELEC2400 nodal analysis
  - nodal analysis
  - node-voltage analysis
tags:
  - flashcard/active/special/academia/HKUST/ELEC_2400/nodal_analysis
  - language/in/English
---

# nodal analysis

Nodal analysis solves a circuit by taking the node voltages as the unknowns and writing one Kirchhoff current law equation per node. It replaces the guesswork of combining resistors with a fixed procedure that works on any circuit, and it produces simultaneous equations rather than a chain of simplifications. A circuit as ordinary as a car's rear-window defroster has too many interconnected branches for series-parallel reduction, which is what the method is for.

For a circuit of $N$ nodes the unknowns are the $N - 1$ node voltages other than ground, and each voltage source adds one unknown or removes one equation. It is the method inside circuit simulators.

---

Flashcards for this section are as follows:

- the method: what are the unknowns, and what is written at each node? ::@:: Nodal analysis takes the node voltages as unknowns and writes a current law equation at each node, producing $N - 1$ simultaneous equations for a circuit of $N$ nodes. <!-- check: ignore-line[two_sided_calc_warning]: conceptual --> <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->

## procedure

For a circuit with $N$ nodes the procedure runs in order. Pick a ground node and assign unknown voltages $V_a, V_b, \dots$ to the other $N - 1$ nodes, assign a reference direction to every branch, and handle the $K$ voltage sources. Then write the current law equation at every node and supernode, and collect $N - 1 + K$ equations together with the node-voltage differences the sources impose.

The final steps are a check and a solve: confirm that equations and unknowns match in number, solve the linear system, which is matrix inversion in practice, and only then compute branch currents from the node voltages if they are wanted.

Only the first step is a choice; everything after it is forced by the circuit.

A two-node circuit with a $2\text{ A}$ source entering node $V_a$, a $1\text{ A}$ source leaving node $V_b$, resistors of $3\ \Omega$ and $2\ \Omega$ about $V_a$, and $1\ \Omega$ about $V_b$ gives $2 = \frac{V_a}{3} + \frac{V_a - V_b}{2}$, that is $5V_a - 3V_b = 12$, and $\frac{V_a - V_b}{2} = \frac{V_b}{1} + 1$, that is $V_a - 3V_b = 2$. Subtracting the second from the first leaves $4V_a = 10$, so $V_a = \frac{5}{2}\text{ V}$ and $V_b = \frac{1}{6}\text{ V}$, with $I_1 = \frac{1}{6}\text{ A}$, $I_2 = \frac{7}{6}\text{ A}$, and $I_3 = \frac{5}{6}\text{ A}$.

Circuit lines in these notes follow one notation: `(X)` names a node, with `(GND)` the zero-volt ground node; `[...]` holds one element, its value and marks spelled out in words; `—` is a wire joining consecutive items; and `A ∥ B` puts two elements in parallel between the same pair of nodes. The line `(A) — [2 Ω] — (B)` reads node $A$ feeding a $2\ \Omega$ resistor that reaches node $B$.

`(GND) — [2 A source, up] — (Va) — [3 Ω] — (GND)`, `(Va) — [2 Ω] — (Vb) — [1 Ω] — (GND)`, and `(Vb) — [1 A source, down] — (GND)`

---

Flashcards for this section are as follows:

- procedure: what are the steps, in order, from choosing the reference node to reading branch currents? ::@:: The procedure is to ground one node, assign unknown voltages to the rest, write a current law equation per node, check that equations and unknowns agree, solve, then compute branch currents if needed. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- unknown count: how many unknown node voltages does a circuit of $N$ nodes have? ::@:: $N - 1$: one node is grounded at $0\text{ V}$ and every other node takes an unknown. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- order of work: at which point in the procedure are branch currents computed? ::@:: Last, and only if wanted: the current law is written in node voltages, and currents follow from them once the voltages are known. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- consistency check: why check the number of equations against the number of unknowns before solving? ::@:: A mismatch means a node or a source was skipped, and the linear system would be under- or over-determined. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- non-listed step: how much of the procedure is a matter of choice? ::@:: Only the choice of reference node; the remaining equations are dictated by the circuit. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- two-node solve: a $2\text{ A}$ source enters node $V_a$, a $3\ \Omega$ resistor joins $V_a$ to ground, a $2\ \Omega$ resistor joins $V_a$ to node $V_b$, a $1\ \Omega$ resistor joins $V_b$ to ground, and a $1\text{ A}$ source leaves $V_b$; write the two node equations. ::@:: $2 = \frac{V_a}{3} + \frac{V_a - V_b}{2}$, giving $5V_a - 3V_b = 12$, and $\frac{V_a - V_b}{2} = \frac{V_b}{1} + 1$, giving $V_a - 3V_b = 2$. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- two-node solution: the equations $5V_a - 3V_b = 12$ and $V_a - 3V_b = 2$ come from a two-node circuit whose $3\ \Omega$ resistor joins $V_a$ to ground, whose $2\ \Omega$ resistor joins $V_a$ to $V_b$, and whose $1\ \Omega$ resistor joins $V_b$ to ground; find the node voltages and the current in each of those three resistors. ::@:: Subtracting the equations gives $4V_a = 10$, so $V_a = \frac{5}{2}\text{ V}$ and $V_b = \frac{1}{6}\text{ V}$, with $I_1 = \frac{1}{6}\text{ A}$ through the $1\ \Omega$, $I_2 = \frac{7}{6}\text{ A}$ through the $2\ \Omega$, and $I_3 = \frac{5}{6}\text{ A}$ through the $3\ \Omega$. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- reading a circuit line: in the notation `(X) — [elements] — (Y)`, what do the parentheses, the brackets, the dash, and `∥` mean? ::@:: `(X)` names a node, with `(GND)` the zero-volt ground node; `[...]` holds one element with its value and marks spelled out; `—` is a wire joining consecutive items; and `A ∥ B` puts A and B in parallel between the same pair of nodes. <!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

## node and source handling

### reference node

The reference node is called ground and set to $0\text{ V}$. It is commonly the node of lowest voltage, which makes the remaining node voltages positive and the arithmetic easier.

The choice does not change the circuit's behaviour; it renumbers the other nodes, as choosing sea level renumbers heights.

---

Flashcards for this section are as follows:

- the reference node: what value is it set to, and which node is usually chosen for it? ::@:: One node is chosen as ground, set to $0\text{ V}$, and commonly taken as the node of lowest voltage so that the other node voltages come out positive. <!-- check: ignore-line[two_sided_calc_warning]: conceptual --> <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- freedom of choice: does moving the ground node change the circuit? ::@:: No: it renumbers the node voltages, since each is measured from the new reference, leaving every voltage difference unchanged. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->

### voltage sources in the nodal method

A voltage source connected to ground is no trouble: the node on its far side has a known voltage, so it drops out of the unknowns and one equation disappears.

A voltage source floating between two unknown nodes is harder, because the current law cannot express the current through it in node voltages. Two remedies exist. The recommended one labels that current as a new unknown $I_x, I_y, \dots$, which adds one unknown and keeps the simple current law at each node; the alternative groups the two terminals into a single supernode.

A source tied to ground solves in one equation. A $2\text{ A}$ source injecting at a node that carries a $4\ \Omega$ resistor to ground and a $4\ \Omega$ resistor to a $4\text{ V}$ source gives $2 = \frac{V_a}{4} + \frac{V_a - 4}{4}$, so $2V_a - 4 = 8$, $V_a = 6\text{ V}$, and $I_1 = 1.5\text{ A}$ in the branch carrying the current.

---

Flashcards for this section are as follows:

- grounded against floating voltage source: what does each do to the unknowns and the equations? ::@:: A voltage source tied to ground fixes a node voltage and removes an unknown; a floating voltage source is handled either by labelling its current a new unknown or by forming a supernode. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- why the extra unknown: why can the current through a floating voltage source not be written from the node voltages? ::@:: The current depends on the source's internal behaviour rather than on the node voltages across the surrounding resistors, so it is introduced as a separate unknown. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- grounded source: a voltage source sits between ground and one other node; what does that do to the unknowns and the equations? ::@:: The node takes the source's voltage as a known quantity, so the unknowns fall by one and one equation is dropped. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- one-node solve: a $2\text{ A}$ source injects at node $V_a$, which carries a $4\ \Omega$ resistor to ground and a $4\ \Omega$ resistor to a $4\text{ V}$ source; write the current-law equation and solve. ::@:: $2 = \frac{V_a}{4} + \frac{V_a - 4}{4}$, so $2V_a - 4 = 8$, $V_a = 6\text{ V}$, and the branch current is $I_1 = 1.5\text{ A}$. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->

### supernode

A supernode is the region formed by grouping the two terminals of a voltage source into one node. The current law is applied to the whole region, summing the currents entering and leaving it, while the source supplies one equation, the difference between the two node voltages it joins.

In a circuit of a $6\text{ V}$ source, a $2\text{ k}\Omega$ resistor, a $12\text{ V}$ source, a second $2\text{ k}\Omega$ resistor, and a $-4\text{ V}$ source, with $1\text{ k}\Omega$ and $2\text{ k}\Omega$ resistors to ground, the current $I_x$ through the $12\text{ V}$ source cannot be written in terms of $V_a$ and $V_b$. Grouping the source's terminals gives $I_1 = I_2 + I_x = I_2 + I_o + I_3$ and hence $\frac{6 - V_a}{2\text{ k}} = \frac{V_a}{1\text{ k}} + \frac{V_a + 12}{2\text{ k}} + \frac{V_a + 12 - (-4)}{2\text{ k}}$, so $V_a = -\frac{22}{5}\text{ V}$ and $I_o = \frac{V_a + 12}{2\text{ k}} = 3.8\text{ mA}$.

`(GND) — [6 V source, + up] — [2 kΩ] — (Va) — [1 kΩ] — (GND)`, `(Va) — [12 V source, + at (Vb)] — (Vb) — [2 kΩ] — (GND)`, and `(Vb) — [−4 V source, + at (Vb)] — [2 kΩ] — (GND)`

---

Flashcards for this section are as follows:

- supernode: what is it, and how is the current law applied to it? ::@:: A supernode is the region enclosing a voltage source's two terminals, treated as one node for the current law while the source itself supplies the relation between the two node voltages. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- why a supernode: what problem does grouping a voltage source's terminals solve? ::@:: The current through the floating source is unknown, so the current law is applied to the enclosing region instead, where every remaining current is a resistor current expressible in node voltages. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- supernode equation: what equation does the voltage source still contribute once its terminals form a supernode? ::@:: The difference between the two node voltages, fixed by the source's value. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- worked supernode: `(GND) — [6 V source, + up] — [2 kΩ] — (Va) — [1 kΩ] — (GND)`, `(Va) — [12 V source, + at (Vb)] — (Vb) — [2 kΩ] — (GND)`, and `(Vb) — [−4 V source, + at (Vb)] — [2 kΩ] — (GND)`, with $I_o$ the current down the $2\text{ k}\Omega$ resistor from $V_b$ to ground; what is $V_a$ and what is $I_o$? ::@:: $\frac{6 - V_a}{2\text{ k}} = \frac{V_a}{1\text{ k}} + \frac{V_a + 12}{2\text{ k}} + \frac{V_a + 12 - (-4)}{2\text{ k}}$ gives $V_a = -\frac{22}{5}\text{ V}$ and $I_o = \frac{V_a + 12}{2\text{ k}\Omega} = 3.8\text{ mA}$. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->

## dependent sources

A dependent source adds no new difficulty, since the current law is still written in node voltages: the controlling quantity must be expressed in node voltages first, and the source's value then becomes part of an equation.

In the circuit of a $10\text{ V}$ source feeding a $2\ \Omega$ resistor that carries $I_1$ to node $V_a$, where a $3\text{ A}$ source injects, a $1\ \Omega$ resistor returns to ground, and a dependent source $2I_1$ sits in the returning branch, the current law at the node reads $I_1 + 3 = \frac{V_a - 2I_1}{1}$. Substituting $I_1 = \frac{10 - V_a}{2}$ gives $10 - V_a + 6 = 4V_a - 20$, so $V_a = 7.2\text{ V}$ and $I_1 = 1.4\text{ A}$.

`[10 V source, + up] — [2 Ω carrying I₁] — (Va)`, `(Va) — [3 A source, up] — (GND)`, and `(Va) — [1 Ω] — (node held at 2I₁ by a dependent voltage source) — (GND)`

---

Flashcards for this section are as follows:

- dependent source: what does it add to the node equations? ::@:: A dependent source enters the node equations as an extra unknown that must be rewritten in node voltages, after which the system solves as before. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- controlling quantity first: why must the controlling quantity of a dependent source be written in node voltages before solving? ::@:: The controlling quantity is itself a function of the node voltages, so the equations hold more unknowns than they can determine until it is expressed that way. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- dependent source in a node equation: `[10 V source, + up] — [2 Ω carrying I₁] — (Va)`, `(Va) — [3 A source, up] — (GND)`, and `(Va) — [1 Ω] — (node held at 2I₁ by a dependent voltage source) — (GND)`; with $I_1$ the current through the $2\ \Omega$ resistor and the dependent source holding its far node at $2I_1$, write the current law and solve. ::@:: $I_1 + 3 = \frac{V_a - 2I_1}{1}$ with $I_1 = \frac{10 - V_a}{2}$ gives $10 - V_a + 6 = 4V_a - 20$, so $V_a = 7.2\text{ V}$ and $I_1 = 1.4\text{ A}$. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->

## equation count and simulation

### counting the equations

With the current-variable remedy the count is $N - 1 + K$: one equation per node, one extra unknown per voltage source, and one equation per source expressing a node-voltage difference. With the supernode remedy it is $N - 1 - K$: each source merges two nodes and removes one equation, adding no unknown.

Either way the count must match the number of unknowns before the system is solved. The supernode route is shorter when a circuit holds many voltage sources.

---

Flashcards for this section are as follows:

- equation count: what do the current-variable route and the supernode route each give, for a given number of nodes and voltage sources? ::@:: The current-variable route yields $N - 1 + K$ equations for $N$ nodes and $K$ voltage sources, while the supernode route yields $N - 1 - K$. <!-- check: ignore-line[two_sided_calc_warning]: conceptual --> <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- equation count with current variables: a circuit has $N = 5$ nodes and $K = 2$ voltage sources; how many equations does the current-variable route give? ::@:: $N - 1 + K = 5 - 1 + 2 = 6$ equations, one unknown current added per source. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- equation count with supernodes: a circuit of $N = 5$ nodes holds $K = 2$ voltage sources; how many equations does the supernode route give? ::@:: $N - 1 - K = 5 - 1 - 2 = 2$: each source merges two nodes and removes an equation, adding no unknown. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- choosing between the routes: which route is shorter when a circuit holds many voltage sources? ::@:: The supernode route, which drops one equation per source instead of adding an unknown and an equation. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->

### nodal analysis in circuit simulation

SPICE, the Simulation Program with Integrated Circuit Emphasis, performs its simulations by nodal analysis. It was written in 1973 at the University of California, Berkeley by Laurence Nagel under Donald Pederson, and it computes node voltages, branch currents, and power for circuits of resistors, capacitors, inductors, operational amplifiers, diodes, and transistors.

Simulation lets an engineer study a circuit without building it. A commercial descendant, PSPICE, from Cadence Design Systems, is the variant used in laboratory work.

---

Flashcards for this section are as follows:

- SPICE: which quantities does a simulation compute, and what does that let an engineer avoid? ::@:: SPICE, the Simulation Program with Integrated Circuit Emphasis, simulates circuits by nodal analysis, computing node voltages, branch currents, and power without the circuit being built. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- acronym: what does SPICE stand for? ::@:: Simulation Program with Integrated Circuit Emphasis. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- origin: where, when, and by whom was the Simulation Program with Integrated Circuit Emphasis (SPICE) developed? ::@:: In 1973 at the University of California, Berkeley by Laurence Nagel with his research advisor Donald Pederson. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- method inside the Simulation Program with Integrated Circuit Emphasis (SPICE): which analysis technique do SPICE simulations use? ::@:: Nodal analysis. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- commercial variant: which commercial descendant of the Simulation Program with Integrated Circuit Emphasis (SPICE) is used in laboratory work? ::@:: PSPICE, from Cadence Design Systems. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
