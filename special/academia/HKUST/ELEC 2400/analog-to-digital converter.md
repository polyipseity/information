---
aliases:
  - ADC
  - ELEC 2400 analog-to-digital converter
  - ELEC2400 analog-to-digital converter
  - HKUST ELEC 2400 analog-to-digital converter
  - HKUST ELEC2400 analog-to-digital converter
  - analog-to-digital converter
tags:
  - flashcard/active/special/academia/HKUST/ELEC_2400/analog-to-digital_converter
  - language/in/English
---

# analog-to-digital converter

An analog-to-digital converter (ADC) stamps a varying voltage with a binary word, and a [digital-to-analog converter](digital-to-analog%20converter.md) turns the word back into a voltage. Two limits come before any circuit is chosen: the word can only land on a fixed set of levels, and it is refreshed once per sample interval.

---

Flashcards for this section are as follows:

- an analog-to-digital converter (ADC) stamps a varying voltage with a binary word; which two limits apply to that word before any circuit is chosen? ::@:: It can only land on a fixed set of levels, and it is refreshed once per sample interval.

## digitizing an analog signal

Voice and temperature vary continuously with time, so they are analog signals. Computers work on numbers, so the signal is digitized for processing (analog-to-digital conversion, A/D conversion) and turned back into a voltage at the output (digital-to-analog conversion, D/A conversion). The A/D circuit is the analog-to-digital converter (ADC); the D/A circuit is the digital-to-analog converter (DAC). A digital signal processor (DSP) takes the ADC's output and feeds the DAC's input.

A 3-bit digitization quantizes $V_{in}(t)$ against eight levels stepped by $\frac{V_{ref}}{8}$: $0\text{ V}$, $\frac{V_{ref}}{8}$, $\frac{V_{ref}}{4}$, $\frac{3V_{ref}}{8}$, $\frac{V_{ref}}{2}$, $\frac{5V_{ref}}{8}$, $\frac{3V_{ref}}{4}$, $\frac{7V_{ref}}{8}$ and $V_{ref}$, each level carrying its 3-bit word from $000$ up to $111$. Sampling at frequency $f_s$ stamps the waveform with one word per sample interval, so the digital signal carries no component above $\frac{f_s}{2}$.

---

Flashcards for this section are as follows:

- a digital signal processing chain sits between an analog input and an analog output; which converters face the analog input and the analog output? ::@:: An analog-to-digital converter (ADC) digitizes the analog input for processing, and a digital-to-analog converter (DAC) turns the processed numbers back into a voltage.
- an analog signal $V_{in}(t)$ is digitized to 3-bit resolution across the range from $0\text{ V}$ to a reference $V_{ref}$ in steps of $\frac{V_{ref}}{8}$; which 3-bit word labels the level at $\frac{5V_{ref}}{8}$? ::@:: $101$: the words count up from $000$ at $0\text{ V}$, so the sixth level carries $101$.
- an analog signal is sampled at frequency $f_s$ before digitization; what is the highest-frequency component the resulting digital signal can carry? ::@:: $\frac{f_s}{2}$, the Nyquist frequency: no component above half the sampling frequency survives the conversion.

## flash analog-to-digital converter

A 2-bit flash analog-to-digital converter (ADC) turns an input $V_{in}$ into the word $b_1b_0$ by comparing it with three references tapped from a reference voltage $V_{ref}$: $V_{in} < \frac{1}{4}V_{ref}$ gives $00$, $\frac{1}{4}V_{ref} < V_{in} < \frac{1}{2}V_{ref}$ gives $01$, $\frac{1}{2}V_{ref} < V_{in} < \frac{3}{4}V_{ref}$ gives $10$, and $\frac{3}{4}V_{ref} < V_{in}$ gives $11$.

Three comparators, each an operational amplifier run in open loop, make those comparisons and write their outputs $A$, $B$ and $C$ from the lowest reference up. Each turns on when $V_{in}$ passes its reference. A higher reference can only be passed after every lower one, so as $V_{in}$ climbs the trio reads $000$, then $001$, then $011$, then $111$. The encoder only has to find how far that run of ones has climbed. Its truth table leaves the rest as "don't care", which reduces the logic to an inverter on $B$, an OR gate pairing it with $A$, and an AND gate with $C$: $b_1 = B$ and $b_0 = (A+\bar{B})C$.

The circuit behind those comparisons is a chain of four equal resistances $R$ across $V_{ref}$. Adjacent taps sit one step of $\frac{V_{ref}}{4}$ apart and give the three references. Each comparator takes $V_{in}$ on its plus input and one tap on its minus input.

All three comparators decide at one instant, so a conversion takes one clock cycle. The price is the comparator count: $3 = 2^2-1$ comparators for two bits, $2^n-1$ for $n$ bits, and every extra bit roughly doubles it.

![flash analog-to-digital converter circuit: a chain of four equal resistors divides V ref into the three references, three comparators take V in on the plus input and one reference on the minus input, and their outputs A, B and C enter a binary encoder that prints b 1 and b 0](attachments/flash_adc.svg)

---

Flashcards for this section are as follows:

- a 2-bit flash analog-to-digital converter (ADC) divides a reference voltage $V_{ref}$ into the three references $\frac{1}{4}V_{ref}$, $\frac{1}{2}V_{ref}$ and $\frac{3}{4}V_{ref}$ and compares an input $V_{in}$ with them; which 2-bit word $b_1b_0$ does each range of $V_{in}$ produce? ::@:: $V_{in} < \frac{1}{4}V_{ref}$ gives $00$, $\frac{1}{4}V_{ref} < V_{in} < \frac{1}{2}V_{ref}$ gives $01$, $\frac{1}{2}V_{ref} < V_{in} < \frac{3}{4}V_{ref}$ gives $10$, and $\frac{3}{4}V_{ref} < V_{in}$ gives $11$.
- a flash analog-to-digital converter (ADC) compares an input $V_{in}$ with a fixed reference tap; how is each comparator built and connected? ::@:: An operational amplifier run in open loop, taking $V_{in}$ on the plus input and the reference tap on the minus input.
- as the input $V_{in}$ of a 2-bit flash analog-to-digital converter (ADC) climbs past its three reference taps, which patterns do the comparator outputs $A$, $B$ and $C$ take? ::@:: $000$, then $001$, then $011$, then $111$: one more comparator on at each step, because a higher tap can only turn on after every tap below it has.
- the binary encoder of a 2-bit flash analog-to-digital converter (ADC) takes the comparator outputs $A$, $B$ and $C$; what do its outputs $b_1$ and $b_0$ reduce to once the "don't care" entries are dropped? ::@:: $b_1 = B$ and $b_0 = (A+\bar{B})C$: an inverter on $B$, an OR gate pairing it with $A$, and an AND gate with $C$.
- how many comparators does an $n$-bit flash analog-to-digital converter (ADC) need? ::@:: $2^n - 1$, so a 2-bit converter needs $3 = 2^2-1$ and every extra bit roughly doubles that.
- in a flash analog-to-digital converter, all comparators decide at one instant with no clocking sequence between them; how long does a conversion take? ::@:: One clock cycle.
- a 2-bit flash analog-to-digital converter (ADC) with an input $V_{in}$ and a reference voltage $V_{ref}$: ![flash analog-to-digital converter circuit: a chain of four equal resistors divides V ref into the three references, three comparators take V in on the plus input and one reference on the minus input, and their outputs A, B and C enter a binary encoder that prints b 1 and b 0](attachments/flash_adc.svg) ::@:: A resistance chain sets three taps, three comparators compare $V_{in}$ with them, and a binary encoder turns the comparator outputs $A$, $B$ and $C$ into the word $b_1b_0$.
- how is a 2-bit flash analog-to-digital converter (ADC) wired to compare an input $V_{in}$ against a reference voltage $V_{ref}$? ::@:: A chain of four equal resistances $R$ across $V_{ref}$ gives three taps one step of $\frac{V_{ref}}{4}$ apart; each comparator takes $V_{in}$ on its plus input and one tap on its minus input, and a binary encoder turns their outputs $A$, $B$ and $C$ into the word $b_1b_0$. <p> ![flash analog-to-digital converter circuit: a chain of four equal resistors divides V ref into the three references, three comparators take V in on the plus input and one reference on the minus input, and their outputs A, B and C enter a binary encoder that prints b 1 and b 0](attachments/flash_adc.svg)
