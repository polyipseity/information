---
aliases:
  - ELEC 2400 voltage divider
  - ELEC2400 voltage divider
  - HKUST ELEC 2400 voltage divider
  - HKUST ELEC2400 voltage divider
  - divider
  - voltage divider
tags:
  - flashcard/active/special/academia/HKUST/ELEC_2400/voltage_divider
  - language/in/English
---

# voltage divider

A voltage divider is two resistors in series across a source. The source voltage divides in proportion to the resistances, so the resistor the output is taken across supplies the numerator, $V_{R2} = V_s \frac{R_2}{R_1 + R_2}$.

The ratio holds only while both resistors carry one common current. Anything hung across the output that draws current breaks that, so a bare divider is a reference rather than a supply.

---

Flashcards for this section are as follows:

- voltage divider: what do two series resistors across a source do to the source voltage? ::@:: Two series resistors divide the source voltage in the ratio of the resistances, $V_{R2} = V_s \frac{R_2}{R_1 + R_2}$. <!-- check: ignore-line[two_sided_calc_warning]: conceptual --> <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->

## division ratio

Across the series pair the voltage law gives $V_s = V_{R1} + V_{R2}$, and Ohm's law gives $V_s = I(R_1 + R_2)$. Dividing the output voltage by the source voltage cancels the current, $\frac{V_{R2}}{V_s} = \frac{R_2}{R_1 + R_2}$.

Choosing $R_1$ and $R_2$ then yields any $V_{R2}$ between $0$ and $V_s$. The output is a fraction of the source, so a divider attenuates and never amplifies.

---

Flashcards for this section are as follows:

- division ratio: what does a divider give as the ratio of the output voltage to the source voltage? ::@:: The source divides as $\frac{V_{R2}}{V_s} = \frac{R_2}{R_1 + R_2}$, with the output resistor in the numerator. <!-- check: ignore-line[two_sided_calc_warning]: conceptual --> <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- derivation: two series resistors $R_1$ and $R_2$ carry a common current $I$ under a source $V_s$; derive $\frac{V_{R2}}{V_s}$. ::@:: $V_s = I(R_1 + R_2)$ and $V_{R2} = I R_2$, so $\frac{V_{R2}}{V_s} = \frac{R_2}{R_1 + R_2}$. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- range of output: which values of $V_{R2}$ can $R_1$ and $R_2$ produce? ::@:: Any value between $0$ and $V_s$, approached as $R_2$ is made small or large against $R_1$. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- amplification: can a divider deliver more than $V_s$? ::@:: No: the output is the fraction $\frac{R_2}{R_1+R_2} \le 1$ of the source, so it only attenuates. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- worked ratio: a $12\text{ V}$ source feeds $R_1 = 3\text{ k}\Omega$ and $R_2 = 1\text{ k}\Omega$ in series; find $V_{R2}$. ::@:: $V_{R2} = 12\text{ V} \times \frac{1}{3+1} = 3\text{ V}$. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->

## loading a divider

The output voltage cannot drive a load. If a network $N$ across $R_2$ draws $I''$, the current in $R_1$ becomes $I' = I - I'' \ne I$, so the two resistors no longer share one current and the ratio $\frac{V_{R2}}{V_s} = \frac{R_2}{R_1 + R_2}$ fails.

A drawing load must therefore be treated as a third branch of the network and the circuit re-analyzed.

An instrument brought to the output lands exactly there: its input resistance stands in parallel with the lower resistor, pulling the node below the unloaded ratio. The pull is severe when the divider's own resistances stand comparable to that input resistance and barely visible when they lie far below it, so one instrument loads a $1\ \text{M}\Omega$ divider heavily and a $1\ \text{k}\Omega$ one almost not at all.

---

Flashcards for this section are as follows:

- loading a divider: what happens to the current in the source resistor once the output draws current? ::@:: A divider's output cannot drive a load: once a network draws $I''$, the source resistor carries $I' = I - I'' \ne I$ and the ratio fails. <!-- check: ignore-line[two_sided_calc_warning]: conceptual --> <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- loading condition: when is the divider ratio exact? ::@:: Only while both resistors carry one common current, which fails as soon as the output draws any current. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- loaded divider: a network $N$ across the output draws $I''$; why does the ratio fail? ::@:: The upper resistor now carries $I' = I - I''$, unequal to the lower one, so the two no longer share $I$ and $V_{R2} \ne V_s\frac{R_2}{R_1+R_2}$. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- treating a load: a divider feeds a drawing load; how is it handled? ::@:: The load becomes another branch of the network and the circuit is re-analyzed without the unloaded ratio. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- instrument at the output: an instrument's input resistance lands across the lower resistor of a divider; what does it do to the reading? ::@:: In parallel with that resistor it pulls the combination down, so the node reads below the unloaded ratio. <!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->
- which divider loads: an instrument with a fixed input resistance reads two dividers, one of $1\ \text{M}\Omega$ resistors and one of $1\ \text{k}\Omega$ resistors; where does it load most? ::@:: On the $1\ \text{M}\Omega$ divider, whose resistances stand comparable to the input resistance, while the $1\ \text{k}\Omega$ resistances lie far below it and barely move. <!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->
