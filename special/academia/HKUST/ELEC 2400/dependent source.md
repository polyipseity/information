---
aliases:
  - ELEC 2400 dependent source
  - ELEC2400 dependent source
  - HKUST ELEC 2400 dependent source
  - HKUST ELEC2400 dependent source
  - controlled source
  - dependent source
tags:
  - flashcard/active/special/academia/HKUST/ELEC_2400/dependent_source
  - language/in/English
---

# dependent source

An independent source fixes its own value, so its voltage or current can be read off the element. A dependent source, also called a controlled source, has a value that depends on, or is controlled by, a voltage or current at another location of the circuit. Its law is an expression in another circuit variable rather than a number, so the controlling quantity has to be found elsewhere before the element's voltage or current is known.

Dependent sources are high-level models of amplifiers: one rhombus with a gain replaces the amplifier's internal devices. The rhombus is the circuit symbol, and the source value is printed beside it as an expression in the controlling quantity, for example $\mu V_1$, $\beta I_1$, $g_m V_1$, or $r_m I_1$. The name of a type gives its pair directly: the first word names what controls the source, the second names what the source delivers. The controlling quantity takes subscript 1, and the controlled quantity at the output port takes subscript 2.

---

Flashcards for this section are as follows:

- definition, for a source that does not fix its own value ::@:: A dependent source has a value that depends on, or is controlled by, a voltage or current at another location of the circuit. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- difference from an independent source, for an expression in $V_1$ or $I_1$ ::@:: An independent source fixes its own value. A dependent source is given by an expression in a voltage or current elsewhere in the circuit. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- role as a model, with a gain such as $\mu$ or $g_m$ ::@:: One rhombus with a gain replaces the amplifier's internal devices. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- the four type names with their outputs $\mu V_1$, $\beta I_1$, $g_m V_1$, and $r_m I_1$ ::@:: voltage-controlled voltage source (VCVS) $\mu V_1$, current-controlled current source (CCCS) $\beta I_1$, voltage-controlled current source (VCCS) $g_m V_1$, current-controlled voltage source (CCVS) $r_m I_1$. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- the two voltage-delivering types, outputs $\mu V_1$ and $r_m I_1$ ::@:: The voltage-controlled voltage source (VCVS) $\mu V_1$ and the current-controlled voltage source (CCVS) $r_m I_1$. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- the two current-delivering types, outputs $\beta I_1$ and $g_m V_1$ ::@:: The current-controlled current source (CCCS) $\beta I_1$ and the voltage-controlled current source (VCCS) $g_m V_1$. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- subscript convention for the controlling $V_1$ or $I_1$ and the controlled $V_2$ or $I_2$ ::@:: The controlling quantity takes subscript 1; the controlled quantity at the output port takes subscript 2. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->

## types of dependent source

A voltage-controlled current source takes a controlling voltage and delivers a current. A current-controlled voltage source takes a controlling current and delivers a voltage.

The voltage-controlled voltage source (VCVS) and the voltage-controlled current source (VCCS) are driven by a voltage $V_1$; the current-controlled current source (CCCS) and the current-controlled voltage source (CCVS) by a current $I_1$.

A controlled voltage, such as $\mu V_1$ or $r_m I_1$, is drawn with $+$ and $-$ marks at the rhombus. A controlled current, such as $\beta I_1$ or $g_m V_1$, is drawn with an arrow. The two converting types take the prefix trans in their gain names: the current $I_2 = g_m V_1$ comes from a voltage $V_1$ elsewhere in the circuit, and the voltage $r_m I_1$ from a current $I_1$.

---

Flashcards for this section are as follows:

- the four kinds of dependent source, and what distinguishes them ::@:: A controlling quantity crossed with a controlled quantity, each a voltage or a current, gives the four types: voltage-controlled voltage source (VCVS), current-controlled current source (CCCS), voltage-controlled current source (VCCS), and current-controlled voltage source (CCVS). <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- reading a name, for a voltage-controlled current source with output $I_2 = g_m V_1$ ::@:: The first word names the controlling quantity, the second the controlled quantity. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- the voltage-controlled family, driven by $V_1$ ::@:: The voltage-controlled voltage source (VCVS) and the voltage-controlled current source (VCCS), with the controlling voltage taken at another location of the circuit. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- the current-controlled family, driven by $I_1$ ::@:: The current-controlled current source (CCCS) and the current-controlled voltage source (CCVS), with the controlling current taken in another branch of the circuit. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- rhombus mark for a controlled voltage such as $\mu V_1$ or $r_m I_1$ ::@:: The rhombus carries a $+$ and a $-$ mark, which give the polarity of the delivered voltage. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- rhombus mark for a controlled current such as $\beta I_1$ or $g_m V_1$ ::@:: The rhombus carries an arrow, which fixes the reference direction of the delivered current. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- origin of the prefix trans for $g_m V_1$ and $r_m I_1$ ::@:: Each controlled quantity is generated by a quantity elsewhere in the circuit, hence the prefix trans: $I_2 = g_m V_1$ comes from a voltage $V_1$, and $r_m I_1$ from a current $I_1$. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- two ways to draw the controlling branch when the value is $\mu V_1$ ::@:: The controlling branch may be drawn as a separate loop or with its lower terminal on the rail shared with the output branch. The printed control law is the same in both drawings. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->

### voltage-controlled voltage source

The controlling quantity is a voltage $V_1$ across a branch at another location of the circuit, and the output is a voltage source of value $\mu V_1$ with terminal voltage $V_2$. The element is also called a voltage amplifier, since the gain $\mu$ is dimensionless and maps a voltage onto a voltage. Its rhombus carries $+$ and $-$ marks, and $V_1$ is measured across its own branch, with its own $+$ and $-$ marks.

---

Flashcards for this section are as follows:

- voltage-controlled voltage source / definition, for a controlling $V_1$ and an output $V_2$ ::@:: A voltage source of value $\mu V_1$ controlled by the voltage $V_1$ across another part of the circuit, with terminal voltage $V_2$ at its output port. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- voltage-controlled voltage source / meaning of $\mu$ in the output value $\mu V_1$ ::@:: The gain $\mu$ is dimensionless, multiplying $V_1$ into the controlled voltage $\mu V_1$; both quantities are voltages, hence the name voltage amplifier. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- voltage-controlled voltage source / rhombus symbol for $\mu V_1$, with $V_1$ and the $+$/$-$ marks ::@:: The rhombus marks a dependent voltage source. Its $+$ and $-$ marks give the polarity of the controlled voltage $\mu V_1$, and $V_1$ is drawn across its own branch with its own marks. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->

### current-controlled current source

The controlling quantity is a current $I_1$ in a branch at another location of the circuit, and the output is a current source of value $\beta I_1$ delivered as $I_2$. The gain $\beta$ is dimensionless, mapping a current onto a current, so the element is also called a current amplifier. Its rhombus carries an arrow, and the controlling branch carries its own arrow labelled $I_1$.

---

Flashcards for this section are as follows:

- current-controlled current source / definition, for a controlling $I_1$ and an output $I_2$ ::@:: A current source of value $\beta I_1$ controlled by the current $I_1$ in another branch of the circuit, delivering $I_2$ at its output port. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- current-controlled current source / meaning of $\beta$ in the output value $\beta I_1$ ::@:: The gain $\beta$ is dimensionless, multiplying $I_1$ into the controlled current $\beta I_1$; both quantities are currents, hence the name current amplifier. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- current-controlled current source / rhombus symbol for $\beta I_1$, with the controlling arrow $I_1$ ::@:: The rhombus carries an arrow, since the controlled quantity is a current. The controlling branch carries its own arrow fixing the reference direction of $I_1$. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->

### voltage-controlled current source

The controlling quantity is a voltage and the controlled quantity is a current. The rhombus of value $g_m V_1$ carries an arrow and delivers the current $I_2 = g_m V_1$. The gain $g_m$ is a transconductance, in units of current per voltage. The current $I_2$ comes from a voltage elsewhere in the circuit, so the gain carries the prefix trans. The element is also called a transconductance amplifier.

---

Flashcards for this section are as follows:

- voltage-controlled current source / definition, from the controlling $V_1$ to the output current $I_2 = g_m V_1$ ::@:: A current source of value $g_m V_1$ controlled by the voltage $V_1$ across another part of the circuit, delivering $I_2$. Its rhombus carries an arrow. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- voltage-controlled current source / gain $g_m$ in the output value $g_m V_1$ ::@:: The gain $g_m$ is a transconductance, in units of current per voltage such as $1\text{ A/V}$, mapping $V_1$ into the controlled current $g_m V_1$; the element is also called a transconductance amplifier. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->

### current-controlled voltage source

The controlling quantity is a current $I_1$ and the controlled quantity is a voltage. The rhombus of value $r_m I_1$ carries $+$ and $-$ marks and provides the voltage $V_2$. The gain $r_m$ is a transresistance, in units of voltage per current. The prefix trans has the same origin as for $g_m$: the voltage $r_m I_1$ comes from a current elsewhere in the circuit, so the element is also called a transresistance amplifier.

---

Flashcards for this section are as follows:

- current-controlled voltage source / definition, from the controlling $I_1$ to the output voltage $r_m I_1$ ::@:: A voltage source of value $r_m I_1$ controlled by the current $I_1$ in another branch of the circuit, with terminal voltage $V_2$ at its output port. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- current-controlled voltage source / gain $r_m$ in the output value $r_m I_1$ ::@:: The gain $r_m$ is a transresistance, in units of voltage per current such as $1\text{ V/A}$, mapping $I_1$ into the controlled voltage $r_m I_1$; the element is also called a transresistance amplifier. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- current-controlled voltage source / rhombus symbol for $r_m I_1$ with $V_2$ marked ::@:: The rhombus carries $+$ and $-$ marks, since the controlled quantity is a voltage. The output voltage $V_2$ is marked across it. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->

## loop with a dependent voltage source

A dependent voltage source enters the loop equation like any other element; only its value is an expression rather than a number. A loop holding a $24\text{ V}$ source, a $6\ \Omega$ resistor, a $2\ \Omega$ resistor, and a dependent source of value $3V_3$, where $V_3$ is the voltage marked across the $2\ \Omega$ and $I_1$ runs through both resistors, reads $\{3V_3 - 0\} + (-I_1)(6) + (-I_1)(2) = 0$.

The controlling quantity is fixed by the same current that runs the loop, $V_3 = (-I_1)(2)$. Substituting it into the loop equation leaves one equation in the single unknown $I_1$.

---

Flashcards for this section are as follows:

- loop equation with a dependent source: a loop holds a $24\text{ V}$ source, a $6\ \Omega$ resistor, a $2\ \Omega$ resistor, and a dependent voltage source of value $3V_3$ with $V_3$ marked across the $2\ \Omega$, all carrying $I_1$; write the voltage law round the loop. ::@:: $\{3V_3 - 0\} + (-I_1)(6) + (-I_1)(2) = 0$. <!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->
- controlling relation: in that loop, what is $V_3$ in terms of $I_1$, and what does substituting it achieve? ::@:: $V_3 = (-I_1)(2)$, and substituting it leaves the loop equation with $I_1$ as its only unknown. <!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

## phasor-domain dependent sources

A dependent source keeps its controlling relation in the phasor domain once the circuit is driven at one sinusoidal frequency: a current-controlled voltage source reads $\mathbf{V} = r\,\mathbf{I}_1$ with the controlling current as a phasor, and nodal or mesh analysis solves the network with complex algebra as before. The equivalent circuits built around such a source hold at that single frequency alone ([electrical impedance](electrical%20impedance.md)).

---

Flashcards for this section are follows:

- phasor-domain controlling relation: a circuit driven at one sinusoidal frequency holds a current-controlled voltage source whose controlling current is the phasor $\mathbf{I}_1$; what does the source's value become, and what algebra solves the network? ::@:: The value becomes the phasor expression $\mathbf{V} = r\,\mathbf{I}_1$, and nodal or mesh analysis solves the network with complex algebra as before. <!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->
- single-frequency scope: on what does the phasor-domain equivalent of a dependent source hold? ::@:: It holds at that single driving frequency alone. <!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->
