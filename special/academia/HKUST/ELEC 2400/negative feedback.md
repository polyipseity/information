---
aliases:
  - ELEC 2400 negative feedback
  - ELEC2400 negative feedback
  - HKUST ELEC 2400 negative feedback
  - HKUST ELEC2400 negative feedback
  - feedback
  - negative feedback
  - negative-feedback amplifier
tags:
  - flashcard/active/special/academia/HKUST/ELEC_2400/negative_feedback
  - language/in/English
---

# negative feedback

Negative feedback returns part of an amplifier's output to its input with the opposite sign, so the output settles where the input sets it. Positive feedback returns it in the same sign, and any deviation grows until a supply rail stops it.

---

Flashcards for this section are as follows:

- an amplifier whose output is returned to its input: what does the sign of that feedback decide when a disturbance moves the output off its set value? ::@:: Negative feedback subtracts a share of the output from the input and brings the output back to what the input sets; positive feedback adds that share and drives the output further until it pins at a supply rail.

## positive and negative feedback

Feedback routes part of the output back to a summing point, where it joins the input. The loop has three parts: that summing point, a forward gain, and a feedback gain that sets how much of the output returns. A circuit without that path runs open-loop, with it closed-loop; only the sign at the summing point differs.

An integrated circuit (IC) offers no precise resistance, capacitance or gain value, and what it does make drifts with temperature and varies from batch to batch, though two devices on one chip match each other well. A fixed on-chip gain would be hard to make precise, costly, and inflexible anyway. So the chip carries a very high but inaccurate gain, and the resistors and capacitors that set the gain sit outside it, where they can be as accurate as needed.

![feedback loop: the input into a summing junction, the forward gain block to the output, and the feedback gain block returning from the output into the junction](attachments/feedback_loop.svg)

---

Flashcards for this section are as follows:

- an amplifier under feedback: which parts carry the signal from input to output, and how does the output reach the input again? ::@:: A summing point combines the input with the output's returned share, a forward gain block amplifies that sum, and a feedback gain block in the return path sets that share. <p> ![feedback loop: the input into a summing junction, the forward gain block to the output, and the feedback gain block returning from the output into the junction](attachments/feedback_loop.svg)
- negative feedback and positive feedback: how do the two signs differ in effect? ::@:: Negative feedback drives the output toward the value the input sets, while positive feedback reinforces it until it pins at a supply rail.
- an amplifier with no path from its output back to its input: what is that called, and what is the same amplifier with such a path called? ::@:: Open-loop without the path, closed-loop with it.
- an operational amplifier on an integrated circuit (IC): why use a very high but inaccurate open-loop gain with feedback instead of a precise fixed gain on the chip? ::@:: The IC gives no precise resistance, capacitance or gain and varies from batch to batch, so a precise on-chip gain is costly and inflexible; one very high gain set by accurate external parts gives the gain that matters.

## feedback stability under disturbance

The feedback connection decides the differential input $V_+ - V_-$, the voltage between the non-inverting and inverting terminals. With the input $V_{\text{in}}$ at the non-inverting terminal, returning the output $V_o$ to the inverting one gives $V_+ - V_- = V_{\text{in}} - V_o$, and returning it to the non-inverting terminal gives $V_+ - V_- = V_{\text{in}} + V_o$.

Break the loop at the output and raise $V_o$ a little. Under positive feedback the amplifier amplifies the raised value, so $V_o$ rises again and again until it pins at the highest or lowest voltage the supplies allow, $V_{dd}$ or $-V_{ss}$. Under negative feedback the raised value comes back decreased, and $V_o$ falls back to the value $V_{\text{in}}$ sets.

The values $V_o$ can settle at are the crossings on a graph of the amplifier's own characteristic. Plotted against the differential input $V_+ - V_-$, that characteristic runs steeply through the origin with slope $A$ and lies flat at $V_{dd}$ and at $-V_{ss}$ beyond a narrow span. The drawings widen that span so the crossings stay visible; in a real amplifier it covers tens of microvolts.

Both signs seem to give a [unity-gain buffer](buffer%20amplifier.md), because that derivation never uses the complete input-output characteristic. On the complete characteristic the counts differ: negative feedback has one solution and it is stable, positive feedback three, two stable and one unstable.

Feedback draws a straight line on the same axes. Under negative feedback $V_+ - V_- = V_{\text{in}} - V_o$, a line of slope $-1$ through $V_{\text{in}}$ on the input axis, running down to the right. It crosses the steep middle once. Raise $V_o$ from that crossing and $V_{\text{in}} - V_o$ falls, so the amplifier drives the output back down and it settles there again. The single solution is stable.

![negative feedback on the transfer characteristic: the characteristic is flat at V dd and at minus V ss with a steep middle through the origin, and a line of slope minus one through V in crosses that middle once, the crossing marked one solution and stable](attachments/feedback_one_solution.svg)

Under positive feedback $V_+ - V_- = V_{\text{in}} + V_o$ and the line runs up to the right with slope $+1$. It also crosses the steep middle once, but a raised $V_o$ now raises $V_+ - V_-$, the steep middle turns that into a larger output, and the output leaves. That crossing is unstable. The other two crossings sit on the flat rails, where a raised $V_+ - V_-$ changes nothing, so the output stays there and those solutions are stable.

![positive feedback on the same characteristic: a line of slope plus one crosses the steep middle once between two crossings of the flat rails, the middle crossing hollow and marked unstable while the two rail crossings are filled and marked stable](attachments/feedback_three_solutions.svg)

The sign of the feedback is the sign of the line's slope.

---

Flashcards for this section are as follows:

- positive feedback and a raised output: an operational amplifier returns its output $V_o$ to the non-inverting terminal, and a disturbance raises $V_o$ a little; what does the amplifier do, and where does $V_o$ stop? ::@:: It amplifies the raised value, so $V_o$ keeps rising until it pins at the highest supply voltage $V_{dd}$ or at the lowest, $-V_{ss}$.
- negative feedback and a raised output: an operational amplifier has its input $V_{\text{in}}$ at the non-inverting terminal and its output $V_o$ returned to the inverting terminal, and a disturbance raises $V_o$ a little; what does the amplifier do? ::@:: It drives $V_o$ back to the value $V_{\text{in}}$ sets, because the raised share comes back decreased.
- a complete amplifier characteristic, plotted as $V_o$ against the differential input $V_+ - V_-$: how many values can $V_o$ settle at under negative feedback, and how many under positive feedback? ::@:: One under negative feedback, and it is stable; three under positive feedback, two on the flat rails that are stable and one on the steep middle that is unstable.
- an operational amplifier with its input $V_{\text{in}}$ at the non-inverting terminal and its output $V_o$ returned to the inverting terminal: what line does that connection draw on the characteristic of $V_o$ against $V_+ - V_-$? ::@:: A line of slope $-1$ through $V_{\text{in}}$ on the input axis, because $V_+ - V_- = V_{\text{in}} - V_o$. <p> ![negative feedback on the transfer characteristic: the characteristic is flat at V dd and at minus V ss with a steep middle through the origin, and a line of slope minus one through V in crosses that middle once, the crossing marked one solution and stable](attachments/feedback_one_solution.svg)
- under negative feedback at the crossing of the steep middle: the output $V_o$ rises a little, so the differential input $V_+ - V_- = V_{\text{in}} - V_o$ falls; what does the amplifier do? ::@:: It drives the output back down, so it returns to that crossing.
- an operational amplifier with its input $V_{\text{in}}$ at the non-inverting terminal and its output $V_o$ returned to the non-inverting terminal as well: what line does that connection draw on the characteristic of $V_o$ against $V_+ - V_-$? ::@:: A line of slope $+1$ through $V_{\text{in}}$ on the input axis, because $V_+ - V_- = V_{\text{in}} + V_o$.
- positive feedback's line on a characteristic with a steep middle and flat rails at $V_{dd}$ and $-V_{ss}$: why does the middle crossing run away while the two rail crossings stay? ::@:: A raised $V_o$ raises $V_+ - V_-$, the steep middle turns that into a larger output and the output runs to a rail, while on a flat rail a raised $V_+ - V_-$ changes nothing. <p> ![positive feedback on the same characteristic: a line of slope plus one crosses the steep middle once between two crossings of the flat rails, the middle crossing hollow and marked unstable while the two rail crossings are filled and marked stable](attachments/feedback_three_solutions.svg)
