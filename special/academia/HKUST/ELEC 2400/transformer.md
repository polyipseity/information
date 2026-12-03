---
aliases:
  - ELEC 2400 transformer
  - ELEC2400 transformer
  - HKUST ELEC 2400 transformer
  - HKUST ELEC2400 transformer
  - ideal transformer
  - transformer
tags:
  - flashcard/active/special/academia/HKUST/ELEC_2400/transformer
  - language/in/English

---

# transformer

A transformer moves electrical energy from one circuit to another without a metallic connection. Two coils, the primary and the secondary, share a ferromagnetic core: the current in the primary drives a varying magnetic flux through the core, and that flux links the secondary, where it induces a voltage. For an ideal transformer all the flux passes through both coils.

The primary and secondary voltages scale with the number of turns, $V_S/V_P = N_S/N_P$, so a secondary wound with more turns than the primary raises the voltage and one with fewer turns lowers it. The magnetomotive forces of the two coils cancel in the ideal case, giving $N_PI_P = N_SI_S$ and hence $I_S/I_P = N_P/N_S$: the current scales the other way from the voltage, and the instantaneous power balance $V_PI_P = V_SI_S$ follows.

![ideal transformer: an alternating-voltage source drives the primary winding of turns N p with current I p, the dots mark the top of both windings on the shared core, and the secondary winding of turns N s drives the load Z L with current I s](attachments/transformer_ideal.svg)

---

Flashcards for this section are as follows:

- how are the two windings and their dots arranged on an ideal transformer? ::@:: The primary of $N_p$ turns and the secondary of $N_s$ turns share one core, a dot marks the same end of each, an alternating-voltage source drives the primary current $I_p$, and the load $Z_L$ carries the secondary current $I_s$. <!-- check: ignore-line[two_sided_calc_warning]: conceptual -->
- sketch an ideal transformer between a source and a load: where do the dots sit, and what do they mark? ::@:: Two windings on one core, each with a dot at the same end, so the dots mark the terminals where the primary voltage $V_p$ and the secondary voltage $V_s$ share their sign. <p> ![ideal transformer: an alternating-voltage source drives the primary winding of turns N p with current I p, the dots mark the top of both windings on the shared core, and the secondary winding of turns N s drives the load Z L with current I s](attachments/transformer_ideal.svg) <!-- check: ignore-line[two_sided_calc_warning]: conceptual -->
- how does a transformer pass energy between circuits, and what do its two coils share? ::@:: It passes energy by induction rather than a metallic connection: a primary and a secondary coil share a ferromagnetic core, and the flux from the primary current induces the secondary voltage.
- what does an ideal transformer assume about the magnetic flux? ::@:: All of the flux passes through both coils, so none is lost.
- how do the primary and secondary voltages of an ideal transformer scale with its turns? ::@:: $V_S/V_P = N_S/N_P$: the voltage scales with the turns, so more secondary turns step the voltage up and fewer step it down. <!-- check: ignore-line[two_sided_calc_warning]: conceptual -->
- how do the primary and secondary currents of an ideal transformer scale with its turns? ::@:: $N_PI_P = N_SI_S$, so $I_S/I_P = N_P/N_S$: the current scales inversely with the turns, opposite the voltage. <!-- check: ignore-line[two_sided_calc_warning]: conceptual -->
- what power balance does an ideal transformer hold, and what does it say about energy? ::@:: $V_PI_P = V_SI_S$ at every instant: the ideal transformer neither stores nor dissipates energy. <!-- check: ignore-line[two_sided_calc_warning]: conceptual -->
