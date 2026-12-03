---
aliases:
  - ELEC 2400 oscilloscope
  - ELEC2400 oscilloscope
  - HKUST ELEC 2400 oscilloscope
  - HKUST ELEC2400 oscilloscope
  - oscilloscope
  - scope
tags:
  - flashcard/active/special/academia/HKUST/ELEC_2400/oscilloscope
  - language/in/English
---

# oscilloscope

An oscilloscope shows voltage against time. It reads voltage and nothing else, so any other quantity must first become a voltage before the display can show it. Each channel has its own node, the waveforms share one time axis, and the display does not lose accuracy far above the frequencies a digital multimeter (DMM) can follow.

---

Flashcards for this section are as follows:

- what the display shows: what does an oscilloscope show, and against what? ::@:: Voltage against time.
- voltage only: what must happen to any other quantity before an oscilloscope can show it? ::@:: It must become a voltage, because the oscilloscope reads voltage and nothing else.
- shared axis: several channels probe their own nodes on one display; what do their waveforms share? ::@:: One time axis for every channel's waveform.

## probes

Each channel reaches its node through a probe. A ×10 probe divides the signal by ten before the input, and the same ×10 setting on the oscilloscope puts the reading back to its true value. The probe also multiplies the input resistance by ten, so the channel loads the circuit less than a ×1 probe does.

---

Flashcards for this section are as follows:

- probe pair: a channel probes a node through a ×10 probe, with the ×10 setting on the oscilloscope; what does the pair do to the signal? ::@:: The probe divides the signal by ten, and the setting multiplies that by ten again.
- loading through a probe: how does a ×10 probe change the input resistance a channel brings to its node? ::@:: It multiplies that resistance by ten, so the channel pulls less current from the node.
- direct probe: which channel loads its node more, one behind a ×1 probe or one behind a ×10 probe with the same oscilloscope setting? ::@:: The ×1-probe channel, whose input resistance is one part in ten of the ×10 probe's.

## X-Y display

In an X-Y display, two channels place one dot: channel A's voltage is the horizontal coordinate and channel B's voltage the vertical one. Two sinusoids of equal frequency, a phase offset apart, trace an ellipse as the dot moves.

Two readings off that ellipse give the offset: $a$, where the ellipse and the vertical axis meet, and $b$, the top of the ellipse above the horizontal axis, with $\sin\theta = a/b$.

---

Flashcards for this section are as follows:

- coordinates: in an X-Y display, which channel places the dot on which coordinate? ::@:: Channel A's voltage is the horizontal coordinate and channel B's voltage the vertical one.
- trace shape: two sinusoids of equal frequency, a phase offset apart, drive an X-Y display; what shape does the dot trace? ::@:: An ellipse, drawn one point at a time.
- phase from the ellipse: an X-Y display traces an ellipse that meets the vertical axis at height $a$ and whose top is $b$ above the horizontal axis; what is the phase offset? ::@:: $\sin\theta = a/b$, so the offset is the arcsine of that ratio.

## math mode

Math mode combines the channels point by point. A constant level added to a periodic waveform moves it up by that amount and does not stretch it in time, so its rate does not change.

---

Flashcards for this section are as follows:

- adding a constant: channel A carries a periodic waveform and channel B a flat level; what does the A + B trace show? ::@:: The same waveform, moved up by that level and still repeating at the same rate.
- period under a sum: a constant offset is added to a periodic waveform point by point; what does it do to the period? ::@:: Nothing: it moves the waveform up and the period does not change.
