---
aliases:
  - DAC
  - ELEC 2400 digital-to-analog converter
  - ELEC2400 digital-to-analog converter
  - HKUST ELEC 2400 digital-to-analog converter
  - HKUST ELEC2400 digital-to-analog converter
  - digital-to-analog converter
tags:
  - flashcard/active/special/academia/HKUST/ELEC_2400/digital-to-analog_converter
  - language/in/English
---

# digital-to-analog converter

A digital-to-analog converter (DAC) turns a binary word into a voltage. The [summing amplifier](summing%20amplifier.md) builds one: each bit closes its own switch into a weighted input branch, and the word's value appears as a sum. The reverse direction is the [analog-to-digital converter](analog-to-digital%20converter.md).

---

Flashcards for this section are as follows:

- how does a digital-to-analog converter turn a binary word into a voltage? ::@:: Each bit closes its own switch into a weighted input branch of a summing amplifier, and the word's value appears as a sum.

## 4-bit converter

A 4-bit digital-to-analog converter weights each bit by its binary place: the Most Significant Bit (MSB) $b_3$ contributes half the reference voltage $V_{ref}$, $b_2$ a quarter, $b_1$ an eighth, and the Least Significant Bit (LSB) $b_0$ a sixteenth. A summing amplifier delivers that rule through one switched branch per bit: $b_3$ enters through $2R$, $b_2$ through $4R$, $b_1$ through $8R$ and $b_0$ through $16R$, all against a feedback $R$, so a bit's share is $R$ over its branch resistance. A bit at $b_i = 0$ leaves its switch open and one at $b_i = 1$ closes it.

That summing amplifier inverts its output, so a second inverting amplifier cancels the minus sign: $R_a$ on its input and the same $R_a$ in its feedback give a gain of $-1$. The output leaves the converter with the sign of the word: $V_o = \left(\frac{b_3}{2} + \frac{b_2}{4} + \frac{b_1}{8} + \frac{b_0}{16}\right)V_{ref}$.

The arrangement costs four switches, four branch resistances and two inverting amplifiers. Take $V_{ref} = 2\text{ V}$ and the word $b_3b_2b_1b_0 = 1010$: $V_o = \left(\frac{1}{2} + \frac{1}{8}\right) \times 2\text{ V} = 1.25\text{ V}$. CD players rely on this arrangement.

![digital-to-analog converter circuit: four switched branches from V ref through 2 R, 4 R, 8 R and 16 R into the summing node of an inverting amplifier with feedback R, whose output passes through R a into a second inverting amplifier with R a in its feedback to the output V o](attachments/dac_converter.svg)

---

Flashcards for this section are as follows:

- in a 4-bit digital-to-analog converter (DAC) built from a summing amplifier, what does the bit $b_i$ do to its own switched branch? ::@:: $b_i = 0$ leaves the switch open and $b_i = 1$ closes it.
- a 4-bit digital-to-analog converter weighs the Most Significant Bit $b_3$ through $2R$, $b_2$ through $4R$, $b_1$ through $8R$ and the Least Significant Bit $b_0$ through $16R$, against feedback $R$, with reference voltage $V_{ref}$; what is its output $V_o$? ::@:: $V_o = \left(\frac{b_3}{2} + \frac{b_2}{4} + \frac{b_1}{8} + \frac{b_0}{16}\right)V_{ref}$: each bit's share is $R$ over its branch resistance.
- a 4-bit digital-to-analog converter runs at $V_{ref} = 2\text{ V}$ with the word $b_3b_2b_1b_0 = 1010$, where $b_3$ is the Most Significant Bit; what is its output $V_o$? ::@:: $V_o = \left(\frac{1}{2} + \frac{1}{8}\right) \times 2\text{ V} = 1.25\text{ V}$.
- a digital-to-analog converter whose summing amplifier has feedback $R$ leaves its output $V_o$ inverted; what stage restores the sign of the word? ::@:: A second inverting amplifier with $R_a$ on its input and the same $R_a$ in its feedback, whose gain of $-1$ flips the minus sign.
- which branch resistance weights the Most Significant Bit $b_3$ down to the Least Significant Bit $b_0$ of this 4-bit digital-to-analog converter? <p> ![digital-to-analog converter circuit: four switched branches from V ref through 2 R, 4 R, 8 R and 16 R into the summing node of an inverting amplifier with feedback R, whose output passes through R a into a second inverting amplifier with R a in its feedback to the output V o](attachments/dac_converter.svg) ::@:: $2R$ for $b_3$, $4R$ for $b_2$, $8R$ for $b_1$ and $16R$ for $b_0$, all against the feedback $R$.
- how do the four bits of a 4-bit digital-to-analog converter connect its reference voltage $V_{ref}$ to the summing node? ::@:: A switch off $V_{ref}$ for each bit, followed by that bit's own $2R$, $4R$, $8R$ or $16R$ into the summing node, with $R$ in the feedback. <p> ![digital-to-analog converter circuit: four switched branches from V ref through 2 R, 4 R, 8 R and 16 R into the summing node of an inverting amplifier with feedback R, whose output passes through R a into a second inverting amplifier with R a in its feedback to the output V o](attachments/dac_converter.svg)
