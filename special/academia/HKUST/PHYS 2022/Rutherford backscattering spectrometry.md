---
aliases:
  - Rutherford backscattering spectrometry
tags:
  - flashcard/active/special/academia/HKUST/PHYS_2022/Rutherford_backscattering_spectrometry
  - language/in/English
---

# Rutherford backscattering spectrometry

Rutherford backscattering spectrometry aims an alpha beam into a sample and counts the particles that bounce back out. It takes its place in the ion-beam analysis family, running the large-angle alpha backscattering of the gold-foil experiment as a compositional tool. Each run reads two independent pieces of information: how many alphas come back, and with what energy each one comes back. The count tells how much of what material sits in the beam's path. The energy tells which element scattered each alpha and how deep the scattering happened.

The count grows with $Z_2^2$ through the [scattering equation](Rutherford%20scattering%20experiments.md#rutherford%20scattering%20equation), so heavy-element layers stand out sharply against light ones. The count also grows with the number of atoms the beam crosses, so a thicker layer of the same material returns more particles. Turning counts into amounts runs through calibration against standards of known composition. The beam never damages the sample, so the measurement is non-destructive.

Each backscattered alpha keeps a fixed fraction of its incident energy. That fraction is the kinematic factor $K = E_{\text{out}}/E_{\text{in}}$. The kinematic factor is set by the masses of the alpha and the target nucleus and by the scattering angle. A heavier target nucleus gives a larger $K$, so it bounces the alpha back with more energy. Alphas scattered at the very surface arrive with the largest energy each element allows, so the high-energy edge of the spectrum identifies the element at the surface. An alpha scattered deeper travels further out through the material and loses energy along the way through the stopping power $dE/dx$. It arrives with less energy than a surface scatter of the same element. The energy axis below the high-energy edge doubles as a depth scale.

![a backscattering spectrum of a gold film on a silicon substrate: counts rising to a narrow peak at 1.85 MeV where alphas strike gold at the surface and to a step at 1.13 MeV where they strike silicon at the surface, with the silicon yield falling away below that step as the scattering depth grows](attachments/rbs_spectrum.svg)

---

Flashcards for this section are as follows:

- overview: what Rutherford backscattering spectrometry does ::@:: It aims an alpha beam into a sample and counts the particles that bounce back out.
- the two independent pieces of information that a Rutherford backscattering measurement reads ::@:: How many alphas come back, which tells how much of what material sits in the beam's path, and with what energy each one comes back, which tells which element scattered each alpha and how deep.
- why heavy-element layers of atomic number $Z_2$ stand out in a Rutherford backscattering measurement ::@:: The count grows with the square of $Z_2$.
- what the backscattered count says about how much material lies in the beam's path ::@:: It grows in proportion to the number of atoms the beam crosses, so a thicker layer of the same material returns more particles.
- the kinematic factor $K$ of a backscattered alpha: how is it defined, and what sets its value? ::@:: $K = E_{\text{out}}/E_{\text{in}}$, the fixed fraction of its incident energy the alpha keeps, set by the masses of the alpha and the target nucleus and by the scattering angle.
- an alpha scattered below the sample surface: how does its exit path through the stopping power $dE/dx$ change the energy it arrives with? ::@:: It travels further out through the material and loses energy along the way through $dE/dx$, so it arrives with less energy than a surface scatter of the same element.
- ![a backscattering spectrum of a gold film on a silicon substrate: counts rising to a narrow peak at 1.85 MeV where alphas strike gold at the surface and to a step at 1.13 MeV where they strike silicon at the surface, with the silicon yield falling away below that step as the scattering depth grows](attachments/rbs_spectrum.svg) ::@:: A spectrum of counts against the energy of the returning alpha, with one sharp edge per element at its $KE_0$: gold at 1.85 MeV and silicon at 1.13 MeV. The gold film is thin, so it gives a narrow peak. The silicon is thick, so its edge opens onto a plateau that falls away as the energy drops, that is, as the scattering happens deeper. <!-- check: ignore-line[two_sided_calc_warning]: conceptual -->
- draw a backscattering spectrum of a heavy film on a light substrate, marking where $KE_0$ puts each element's surface edge and what the axis below that edge measures ::@:: A narrow peak at the heavy element's $KE_0$, standing above a step at the light element's $KE_0$, with the light element's yield sloping down towards lower energies. Each edge fixes an element at the surface, and the distance below an edge fixes the depth the alpha came from. <p> ![a backscattering spectrum of a gold film on a silicon substrate: counts rising to a narrow peak at 1.85 MeV where alphas strike gold at the surface and to a step at 1.13 MeV where they strike silicon at the surface, with the silicon yield falling away below that step as the scattering depth grows](attachments/rbs_spectrum.svg)
