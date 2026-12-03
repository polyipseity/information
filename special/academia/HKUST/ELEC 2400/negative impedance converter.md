---
aliases:
  - ELEC 2400 negative impedance converter
  - ELEC2400 negative impedance converter
  - HKUST ELEC 2400 negative impedance converter
  - HKUST ELEC2400 negative impedance converter
  - NIC
  - negative impedance converter
  - negative resistance converter
tags:
  - flashcard/active/special/academia/HKUST/ELEC_2400/negative_impedance_converter
  - language/in/English
---

# negative impedance converter

A negative impedance converter (NIC) is a one-port circuit whose port presents a negative resistance. Its terminal voltage and current have opposite signs, so the port delivers power instead of absorbing it. One [operational amplifier](operational%20amplifier.md) and three resistors build it.

![negative resistance converter: the source holds the non-inverting input, the resistor R bridges the input node to the output, and the inverting input taps the divider of R 2 over R 1 hung from the output, so the resistance looking into the input is minus R 1 over R 2 times R](attachments/negative_impedance_converter.svg)

---

Flashcards for this section are as follows:

- the negative resistance converter: $V_s$ holds the non-inverting terminal of an operational amplifier, $R_1$ runs from the inverting terminal to ground, $R_2$ returns from the output to that terminal, and $R$ bridges the input node to the output; what resistance $R_i$ does the port present, and what sets its value? ::@:: $R_i = -\frac{R R_1}{R_2}$, a negative resistance set by the three resistors $R$, $R_1$ and $R_2$.
- a negative resistance converter is a one-port: what do its terminal voltage and current do, and which way does energy flow? ::@:: They carry opposite signs, so the port delivers power rather than absorbing it.

## negative resistance

$V_s$ holds the non-inverting terminal, so the virtual short puts the inverting terminal at $V_s$ as well. That terminal is the tap of the $R_2$ over $R_1$ divider hanging from the output. A tap always sits below the output it hangs from. Setting the tap to $V_s$ gives $V_o\frac{R_1}{R_1+R_2} = V_s$, which solves to $V_o = V_s\left(1+\frac{R_2}{R_1}\right)$, placing the output above the input.

$R$ spans the input node at $V_s$ and the output above it, so its drop points from the output back towards the input. A current driven by the port enters the port against its own voltage drop, $I_i = \frac{V_s-V_o}{R} = -\frac{V_s R_2}{R_1 R}$. Dividing the terminal voltage by that current gives the port resistance $R_i = \frac{V_s}{I_i} = -\frac{R R_1}{R_2}$.

Writing the magnitude as $R_\text{mag} = \frac{R R_1}{R_2}$ keeps the sign in one place: $R_i = -R_\text{mag}$. $R$ scales the magnitude directly, and the divider ratio $\frac{R_1}{R_2}$ scales it again.

The loop stays under negative feedback: $V_s$ pins the non-inverting terminal, so a deviation at the inverting terminal is opposed rather than reinforced.

---

Flashcards for this section are as follows:

- in a negative resistance converter, $V_s$ holds the non-inverting terminal and the $R_2$ over $R_1$ divider taps the inverting terminal off the output; why must the output sit above $V_s$? ::@:: The tap always sits below the output it hangs from, and the virtual short holds that tap at $V_s$, so $V_o\frac{R_1}{R_1+R_2} = V_s$ forces $V_o = V_s\left(1+\frac{R_2}{R_1}\right)$ above the input.
- in a negative resistance converter, $V_o = V_s\left(1+\frac{R_2}{R_1}\right)$, so $R$ bridges the input node at $V_s$ to a higher output; why does the current through $R$ enter the port rather than leave it? ::@:: Its drop points from the output back towards the input, so a current driven by the port runs against its own voltage: $I_i = \frac{V_s-V_o}{R} = -\frac{V_s R_2}{R_1 R}$, negative for a positive terminal voltage.
- the negative resistance magnitude: with $R$ bridging the port and the $R_2$ over $R_1$ divider tapping the inverting terminal, which resistors set $R_\text{mag}$ of the converter's port, and how does each enter? ::@:: $R_\text{mag} = \frac{R R_1}{R_2}$: the bridging resistor $R$ scales it directly, and the divider ratio $\frac{R_1}{R_2}$ scales it again.
- feedback in the negative resistance converter: $V_s$ holds the non-inverting terminal, yet the port presents $-R_\text{mag}$; why does the loop stay under negative feedback? ::@:: $V_s$ holds the non-inverting terminal fixed, so a deviation at the inverting terminal is opposed rather than reinforced.

## source resistance in series

Replace the whole converter by the single element it presents, $-R_\text{mag}$, and the circuit needs no amplifier analysis at all: a source drives two resistances in series. A real source brings its own resistance $R_s$ into that series path, so the loop is $V_s$, $R_s$, and $-R_\text{mag}$.

![source resistance in series with the negative resistance: the source drives R s into the port, the negative resistance minus R mag drawn as a resistor closes the loop, and the loop current I is marked](attachments/negative_impedance_converter_source_loop.svg)

Two series resistances add, so the loop resistance is $R_s - R_\text{mag}$ and the current is $I = \frac{V_s}{R_s - R_\text{mag}}$. The sign of that sum decides the direction, and it is the only thing that does.

With $R_s > R_\text{mag}$ the sum is positive, so $I$ runs from the source into the port, the ordinary direction, and stays below $\frac{V_s}{R_s}$.

With $R_s = R_\text{mag}$ the sum vanishes, and the loop equation reduces to $V_s = 0 \cdot I$. No finite current satisfies that, so the loop has no bounded solution: the current grows instead of settling. The pair acts as a source with no series resistance, holding its terminal voltage whatever current flows. A real amplifier cannot supply that current, so it clips at its supply rails, which bound the current.

With $R_s < R_\text{mag}$ the sum is negative, so $I$ reverses and runs back through $R_s$ towards the source, with magnitude $I = \frac{V_s}{R_\text{mag} - R_s}$. The closer the two resistances come, the larger that current grows.

---

Flashcards for this section are as follows:

- a source $V_s$ drives a negative resistance converter's port through a series resistor $R_s$, and the port presents $-R_\text{mag}$; what is the loop current $I$, and what fixes its direction? ::@:: $I = \frac{V_s}{R_s-R_\text{mag}}$, the two series resistances adding, with the sign of $R_s-R_\text{mag}$ deciding the direction: positive runs into the port, negative runs back towards the source.
- a source $V_s$ drives a negative resistance converter through $R_s = R_\text{mag}$; why is there no bounded loop current, and what does the pair behave like? ::@:: The loop equation collapses to $V_s = 0 \cdot I$, which no finite current satisfies; the pair behaves like a source with no series resistance, and the amplifier's rails bound the current.
- a source $V_s$ drives a negative resistance converter through $R_s < R_\text{mag}$; which way does the loop current run, and how large is it? ::@:: It reverses and runs back through $R_s$ towards the source, with magnitude $I = \frac{V_s}{R_\text{mag}-R_s}$, which grows as the two resistances approach each other.

## as a voltage-to-current converter

A real source is not ideal. A battery carries an internal resistance in series with its cell, and that resistance sits directly beside the source in the loop above, so a battery driving a load delivers $\frac{V_s}{R_s + R_L}$ rather than a current of its own choosing: the current falls as the load changes.

A negative resistance of the same magnitude cancels it. Put $-R_s$ in series with the battery's $R_s$ and the two add to zero, so the pair looks like an ideal source with no internal resistance at all. This is the $R_s = R_\text{mag}$ case, and the case that had no bounded solution now has one, because the load is what limits the current.

To use it, set $R_1 = R_2$, which makes the port present exactly $-R$, the negative of the feeding resistor $R$. The node $V_1$ is where three branches meet: the resistor $R$ arriving from the source $V_s$, the grounded load $R_L$, and the port.

Replace the converter by the $-R$ it presents. The node then hangs between two equal and opposite resistances, $R$ to the source and $-R$ to nothing but ground through the converter, and the load hangs from the same node to ground, in parallel with the negative resistance.

![load in parallel with the negative resistance: R arrives from the source at the node V 1, the load R L and the negative resistance minus R both drop from that node to the grounded rail, and the load current I L is marked](attachments/negative_impedance_converter_load_in_parallel.svg)

The current law at that node reads $\frac{V_1-V_s}{R} + \frac{V_1}{R_L} - \frac{V_1}{R} = 0$. The first and last terms cancel, leaving $\frac{V_1}{R_L} = \frac{V_s}{R}$, so the load draws $I_L = \frac{V_s}{R}$ whatever $R_L$ is. The cancellation is the whole mechanism: the two $R$ terms are the internal resistance and its negative, and they leave the node with nothing to obey but the source and the load.

The same equation rearranges to $V_1 = \frac{V_s R_L}{R}$, so a heavier load lifts $V_1$. The port then sources $V_1/R$ into the node instead of more of the feeding current. The feeding resistor's current does change with the load. The load current is what holds.

With $R_1 = R_2$ the amplifier output sits at $V_o = V_1\left(1+\frac{R_2}{R_1}\right) = 2V_1$.

The converter reaches a grounded load. The [operational amplifier current source](operational%20amplifier.md#operational%20amplifier%20current%20source) also fixes a load current, but its load must float, because that load carries the feedback current itself.

![voltage-to-current converter: the source feeds the node through R, the grounded load hangs from that node carrying I L, and the negative resistance converter presenting minus R at the node cancels the feeding resistor, with the node at V 1 and the output at twice V 1](attachments/voltage_to_current_converter.svg)

---

Flashcards for this section are as follows:

- a voltage-to-current converter puts a converter port presenting $-R$ at the node $V_1$, where a resistor $R$ arrives from $V_s$ and a load $R_L$ drops to ground; which balance at that node sets the load current, and what is $I_L$? ::@:: The current law $\frac{V_1-V_s}{R}+\frac{V_1}{R_L}-\frac{V_1}{R}=0$ cancels the two $R$ terms, leaving $\frac{V_1}{R_L} = \frac{V_s}{R}$, so $I_L = \frac{V_s}{R}$ whatever $R_L$ is.
- a voltage-to-current converter holds $I_L = \frac{V_s}{R}$ as the load $R_L$ changes; what happens to the node voltage $V_1$ and to the feeding current? ::@:: $V_1 = \frac{V_s R_L}{R}$ rises with the load and the port sources $V_1/R$ into the node, so the feeding current $(V_s-V_1)/R$ falls: the load current holds, the feeding current does not.
- a load must sit on ground: why does that call for a negative resistance converter rather than the operational amplifier current source? ::@:: The operational amplifier current source carries its feedback current through the load, so that load must float, while the converter port takes the place of the load's other end and leaves the load on ground.
- a battery $V_s$ drives a voltage-to-current converter's port through its internal resistance $R_s$, and the port presents $-R_s$; what current does the grounded load $R_L$ draw? ::@:: $I_L = \frac{V_s}{R}$, whatever $R_L$ is: the two series resistances add to zero, so the pair looks like an ideal source with no internal resistance and the load alone limits the current.
- a voltage-to-current converter has $R_1 = R_2$ and a node at $V_1$; what is its converter output $V_o$? ::@:: $V_o = V_1\left(1+\frac{R_2}{R_1}\right) = 2V_1$, since $R_1 = R_2$ makes the converter's gain 2.
