---
aliases:
  - PES
  - photoelectron spectroscopy
  - photoemission spectroscopy
tags:
  - flashcard/active/special/academia/HKUST/PHYS_2022/photoemission_spectroscopy
  - language/in/English
---

# photoemission spectroscopy

Photoemission spectroscopy (PES) shines light on a material and measures the kinetic energy of each electron the light frees. The photon energy is known from the source, so subtracting the measured kinetic energy from it gives the binding energy that held the electron in the material. The technique is the [photoelectric effect](photoelectric%20effect.md) turned into a measurement, and photoemission is one family of [spectroscopy](spectroscopy.md).

---

Flashcards for this section are as follows:

- overview: what photoemission spectroscopy measures ::@:: The kinetic energy of each electron light frees from a material, taken against the known photon energy.
- what the photon energy minus the measured kinetic energy gives ::@:: The binding energy that held the electron in the material.
- the effect photoemission spectroscopy turns into a measurement ::@:: The photoelectric effect.

## binding energies

The balance behind one point of the spectrum is $E_b = hf - K$: the binding energy of the level is the photon energy minus the kinetic energy the electron arrives with. The work-function offset between sample and spectrometer is calibrated out against a known line, so the axis comes out in binding energies. Each level of each element sits at its own binding energy, so counts plotted against binding energy come out as a peak per level. The peaks name the elements present.

The electron has to escape to be counted. One born deeper than a few nanometres scatters on its way out and arrives with less kinetic energy than its binding energy predicts, so its peak moves or it never arrives at all. Only the near-surface layers of a solid contribute clean peaks, so its photoemission spectrum is a surface reading.

![the levels of a solid from the vacuum level down through the Fermi level and the valence band to two core levels, with a photon hf freeing one core electron that leaves with kinetic energy K, the binding energy measured down from the Fermi level to that level, and a spectrum beside it carrying one peak per level at the depth that level sits](attachments/photoemission_levels.svg)

---

Flashcards for this section are as follows:

- how a photoemission spectrum of a solid is built ::@:: Counts of emitted electrons against binding energy. Each electronic level gives one peak, so the peaks name the elements present.
- ![the levels of a solid from the vacuum level down through the Fermi level and the valence band to two core levels, with a photon hf freeing one core electron that leaves with kinetic energy K, the binding energy measured down from the Fermi level to that level, and a spectrum beside it carrying one peak per level at the depth that level sits](attachments/photoemission_levels.svg) ::@:: A photon of energy $hf$ frees an electron from a core level, and the electron leaves with kinetic energy $K$. The level's binding energy $E_b$ is measured from the Fermi level down to it, and the valence band and the two core levels each give one peak, at the depth that level sits. <!-- check: ignore-line[two_sided_calc_warning]: conceptual -->
- draw the levels a photoemission spectrum reads, with the photon in, the photoelectron out and one peak per level ::@:: The vacuum level above the Fermi level, a valence band below it, and core levels deeper still. A photon arrow $hf$ frees a core electron, which leaves with kinetic $K$, while $E_b$ spans the Fermi level down to that core level. The spectrum beside it carries one peak per level, at the same depth. <p> ![the levels of a solid from the vacuum level down through the Fermi level and the valence band to two core levels, with a photon hf freeing one core electron that leaves with kinetic energy K, the binding energy measured down from the Fermi level to that level, and a spectrum beside it carrying one peak per level at the depth that level sits](attachments/photoemission_levels.svg) <!-- check: ignore-line[two_sided_calc_warning]: conceptual -->
- the binding energy $E_b$ of a level, from photon energy $hf$ and measured kinetic energy $K$ ::@:: $E_b = hf - K$, with the work-function offset between sample and spectrometer calibrated out against a known line.
- why only the near-surface layers give clean peaks ::@:: Electrons born deeper than a few nanometres scatter on the way out and lose energy. Their peaks shift, or they never arrive.

## photon sources

The source decides which levels are reachable. Ultraviolet light frees valence electrons, and counting them maps the valence bands that take part in bonding: ultraviolet photoelectron spectroscopy. X-ray photons reach the tightly bound core levels, where each element has its own set. That type is [X-ray photoelectron spectroscopy](X-ray%20photoelectron%20spectroscopy.md).

---

Flashcards for this section are as follows:

- what the photon source decides ::@:: Which levels are reachable. Ultraviolet light frees valence electrons. X-rays reach the tightly bound core levels.
- what ultraviolet photoelectron spectroscopy reads ::@:: The valence bands of a material, from the electrons ultraviolet light frees.
- which photoemission type reads the tightly bound core levels ::@:: X-ray photoelectron spectroscopy (XPS), which irradiates the material with X-ray photons.
