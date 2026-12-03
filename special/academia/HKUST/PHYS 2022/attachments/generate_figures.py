#!/usr/bin/env python
"""Draw the SVG figures this course's notes use, one builder per figure.

Each file is written beside this script, so a run from any working directory
rewrites the committed SVGs, and a byte-identical run restores a lost one.

Commons was searched before every drawing that redraws a published apparatus or
construction, and the verdicts stay here so the search is not repeated. Each
line names the closest file and what it lacks:

* ``grating_scattering_geometry``: apparatus files such as Davisson-Germer, and
  Bragg lattice drawings; none fixes phi, theta, alpha, d and D together.
* ``box_state_wave_functions``, ``box_state_probability_densities``: every file
  puts both forms on one panel, so a card cannot show one without the other.
  ``File:Infinite well2.svg`` also clips its n = 1 level at the frame.
* ``geiger_marsden_apparatus``: two unlabelled CGI mock-ups, plus book scans.
* ``franck_hertz_tube``: candidates label parts as U_H, C, A, or in Spanish,
  Portuguese or Catalan; the Catalan file was later downloaded and embedded, and
  this drawing is kept beside it.
* ``internucleon_potential_curves``: every candidate bottoms out at -75 to -100
  MeV on an axis ending at 2.5 fm, and the force plots are not potentials.
* ``zeeman_normal_triplet``: candidates draw the anomalous effect or l = 2 to
  l = 1, never 2p to 1s with three equally spaced lines.
* ``rectangular_barrier_regions``, ``finite_well_regions``: candidates label V or
  the walls, never x = 0, x = L, V0, E and the regions in one drawing.
* ``stern_gerlach_apparatus``: drawn to replace ``File:Stern-Gerlach
  experiment.svg``, whose parts are numerals 1 to 5 with no legend.
* ``compton_scattering_geometry``: candidates mark theta without momentum
  vectors, or draw a Feynman diagram rather than the momentum triangle.
* ``rbs_spectrum``, ``pyrometer_readings``: only report scans and instrument
  photographs, no drawing of the spectrum either reads.
* ``wien_displacement_curves``: candidates plot peak wavelength against
  temperature, are too small to read, or label the wrong curve. None carries the
  note's 1800 K and 900 K curves with peaks at 1.6 and 3.2 micrometres.
* ``pet_coincidence_geometry``: none draws three pairs' lines crossing where the
  tracer sits.
* ``atomic_force_microscope_detection``: none labels laser, cantilever, tip and
  detector while also tying the beam through a splitter.
* ``single_slit_broadening``: candidates are lettered in German, or plot
  intensity against d sin(theta)/lambda with no wall, slit or screen.
* ``photoemission_levels``: the one file of the right kind, ``File:XPS - Energy
  levels (schematic) DE.svg``, labels every level in German and has no English
  version.

``nucleus_notation_isotopes``, ``deuteron_square_well``, ``valley_of_stability``
and ``decay_curve_half_life`` were drawn without a search: each carries a
quantity these notes fix, not a published apparatus.
"""

import math
from pathlib import Path

HERE = Path(__file__).resolve().parent

_LEVELS = (1, 2, 3)
_PANEL_X = (0, 260, 520)
_WALL_OFFSET = 72
_BOX_WIDTH = 156
_WALL_TOP = 34
_AXIS_Y = 186
_ZERO_PSI = 100
_AMPLITUDE = 56
_ZERO_DENSITY = 156
_DENSITY_HEIGHT = 56
_SAMPLES = (
    120  # divisible by 6, so every node and peak of n = 1, 2, 3 is sampled exactly
)


def _box_curve(left: int, n: int, base: int, scale: int, squared: bool) -> str:
    """Return polyline points for one level across one panel of the box."""
    points = []
    for k in range(_SAMPLES + 1):
        sine = math.sin(n * math.pi * k / _SAMPLES)
        value = sine * sine if squared else sine
        x = left + _BOX_WIDTH * k / _SAMPLES
        points.append(f"{x:.1f},{base - scale * value:.1f}")
    return " ".join(points)


def rutherford_scattering_geometry_svg() -> str:
    """An alpha particle past a nucleus on a hyperbolic path, with b, r and theta."""
    return """<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 400" font-family="Georgia, 'Times New Roman', serif" font-size="16">
  <defs>
    <marker id="arr" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
      <path d="M0,0 L6,3 L0,6 Z" fill="#000"/>
    </marker>
  </defs>

  <!-- trajectory: hyperbolic path bending away from the scatterer -->
  <path d="M 40 250 L 195 245 L 276 241 L 320 238 L 349 234 L 391 223 L 430 204 L 491 164 L 555 114 L 601 75"
        fill="none" stroke="#000" stroke-width="2" marker-end="url(#arr)"/>
  <path d="M 85 244 L 105 249 L 85 254 Z" fill="#000"/>

  <!-- incoming-direction reference (dashed) and scatterer level (solid) -->
  <line x1="40" y1="250" x2="630" y2="250" stroke="#000" stroke-width="1" stroke-dasharray="7,5"/>
  <line x1="240" y1="330" x2="630" y2="330" stroke="#000" stroke-width="1"/>

  <!-- impact parameter b -->
  <line x1="270" y1="250" x2="270" y2="330" stroke="#000" stroke-width="1" marker-start="url(#arr)" marker-end="url(#arr)"/>
  <text x="256" y="295" text-anchor="end" font-style="italic">b</text>

  <!-- scatterer -->
  <circle cx="430" cy="330" r="7" fill="#000"/>
  <text x="398" y="358"><tspan font-style="italic">Z</tspan><tspan font-size="11" dy="3">2</tspan><tspan dy="-3" font-style="italic">e</tspan></text>
  <text x="395" y="376" font-size="13">scatterer</text>

  <!-- radius r from scatterer to a point on the trajectory -->
  <line x1="430" y1="330" x2="349" y2="234" stroke="#000" stroke-width="1"/>
  <text x="378" y="290" text-anchor="end" font-style="italic">r</text>

  <!-- scattering angle theta between the incoming direction and the outgoing asymptote -->
  <path d="M 435 250 A 34 34 0 0 0 427 228" fill="none" stroke="#000" stroke-width="1"/>
  <text x="417" y="247" text-anchor="middle" font-style="italic">θ</text>

  <!-- incident particle labels -->
  <text x="36" y="232"><tspan font-style="italic">Z</tspan><tspan font-size="11" dy="3">1</tspan><tspan dy="-3">, </tspan><tspan font-style="italic">v</tspan><tspan font-size="11" dy="3">0</tspan></text>
</svg>
"""


def bragg_reflection_geometry_svg() -> str:
    """Two rows of atoms, their reflected rays, and the 2d sin theta difference."""
    return """<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 320" font-family="Georgia, 'Times New Roman', serif" font-size="15">
  <defs>
    <marker id="arr" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
      <path d="M0,0 L6,3 L0,6 Z" fill="#000"/>
    </marker>
  </defs>

  <!-- two rows of atoms, spacing d -->
  <g fill="#000">
    <circle cx="140" cy="150" r="5"/><circle cx="200" cy="150" r="5"/><circle cx="260" cy="150" r="5"/>
    <circle cx="320" cy="150" r="5"/><circle cx="380" cy="150" r="5"/><circle cx="440" cy="150" r="5"/>
    <circle cx="500" cy="150" r="5"/>
    <circle cx="140" cy="230" r="5"/><circle cx="200" cy="230" r="5"/><circle cx="260" cy="230" r="5"/>
    <circle cx="320" cy="230" r="5"/><circle cx="380" cy="230" r="5"/><circle cx="440" cy="230" r="5"/>
    <circle cx="500" cy="230" r="5"/>
  </g>

  <!-- incident and reflected rays: upper ray strikes a, lower ray strikes b -->
  <line x1="140" y1="80" x2="313.9" y2="147.8" stroke="#000" stroke-width="2" marker-end="url(#arr)"/>
  <line x1="320" y1="150" x2="486" y2="85" stroke="#000" stroke-width="2" marker-end="url(#arr)"/>
  <line x1="140" y1="160" x2="313.9" y2="227.8" stroke="#000" stroke-width="2" marker-end="url(#arr)"/>
  <line x1="320" y1="230" x2="486" y2="165" stroke="#000" stroke-width="2" marker-end="url(#arr)"/>

  <!-- dashed plane through a, and perpendiculars from a onto the lower ray -->
  <line x1="250" y1="150" x2="560" y2="150" stroke="#000" stroke-width="1" stroke-dasharray="7,5"/>
  <line x1="320" y1="150" x2="293" y2="220" stroke="#000" stroke-width="1" stroke-dasharray="5,4"/>
  <line x1="320" y1="150" x2="347" y2="220" stroke="#000" stroke-width="1" stroke-dasharray="5,4"/>

  <!-- plane spacing d -->
  <line x1="200" y1="150" x2="200" y2="230" stroke="#000" stroke-width="1" marker-start="url(#arr)" marker-end="url(#arr)"/>
  <text x="186" y="195" text-anchor="end" font-style="italic">d</text>

  <!-- glancing angles at a -->
  <path d="M 298 150 A 22 22 0 0 1 299.5 142" fill="none" stroke="#000" stroke-width="1"/>
  <path d="M 342 150 A 22 22 0 0 0 340.5 142" fill="none" stroke="#000" stroke-width="1"/>
  <text x="287" y="148" text-anchor="end" font-style="italic" font-size="13" stroke="#FFF" stroke-width="3.5" paint-order="stroke">θ</text>
  <text x="356" y="149" font-style="italic" font-size="13" stroke="#FFF" stroke-width="3.5" paint-order="stroke">θ</text>

  <!-- atom labels -->
  <text x="324" y="138" font-style="italic" stroke="#FFF" stroke-width="3.5" paint-order="stroke">a</text>
  <text x="286" y="228" text-anchor="end" font-style="italic" stroke="#FFF" stroke-width="3.5" paint-order="stroke">b</text>

  <!-- path-difference segments on the lower ray -->
  <text x="291" y="214" text-anchor="end" stroke="#FFF" stroke-width="3.5" paint-order="stroke"><tspan font-style="italic">d</tspan> sin <tspan font-style="italic">θ</tspan></text>
  <text x="349" y="214" stroke="#FFF" stroke-width="3.5" paint-order="stroke"><tspan font-style="italic">d</tspan> sin <tspan font-style="italic">θ</tspan></text>
  <path d="M 293 252 Q 320 266 347 252" fill="none" stroke="#000" stroke-width="1"/>
  <text x="320" y="292" text-anchor="middle"><tspan font-size="16" font-style="italic">2</tspan><tspan font-style="italic">d</tspan> sin <tspan font-style="italic">θ</tspan></text>

  <!-- beam labels -->
  <text x="133" y="66" text-anchor="end" font-size="13">incident beam</text>
  <text x="505" y="58" font-size="13">reflected beam</text>
</svg>
"""


def bragg_transmission_geometry_svg() -> str:
    """The beams transmitted through the sample and the rings on the detector plate."""
    return """<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" font-family="Georgia, 'Times New Roman', serif" font-size="15">
  <defs>
    <marker id="arr" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
      <path d="M0,0 L6,3 L0,6 Z" fill="#000"/>
    </marker>
  </defs>

  <!-- (a) side view -->
  <text x="40" y="44" font-size="14">(a) side view</text>

  <!-- beam axis (dashed) -->
  <line x1="40" y1="170" x2="345" y2="170" stroke="#000" stroke-width="1" stroke-dasharray="7,5"/>

  <!-- incident beam -->
  <line x1="42" y1="170" x2="168" y2="170" stroke="#000" stroke-width="2" marker-end="url(#arr)"/>
  <text x="42" y="156" font-size="13">incident beam</text>

  <!-- sample slab -->
  <rect x="170" y="135" width="8" height="70" fill="#000"/>
  <text x="174" y="126" text-anchor="middle" font-size="13" stroke="#FFF" stroke-width="3.5" paint-order="stroke">sample</text>

  <!-- direct beam to the plate -->
  <line x1="178" y1="170" x2="344" y2="170" stroke="#000" stroke-width="2" marker-end="url(#arr)"/>
  <text x="262" y="187" text-anchor="middle" font-size="13" stroke="#FFF" stroke-width="3.5" paint-order="stroke">direct beam</text>

  <!-- diffracted cone, edge-on: two rays at 2θ around the axis -->
  <line x1="178" y1="170" x2="346" y2="127" stroke="#000" stroke-width="2" marker-end="url(#arr)"/>
  <line x1="178" y1="170" x2="346" y2="213" stroke="#000" stroke-width="2" marker-end="url(#arr)"/>
  <text x="206" y="110" font-size="13" stroke="#FFF" stroke-width="3.5" paint-order="stroke">diffracted rays</text>

  <!-- 2θ mark between axis and upper ray -->
  <path d="M 212 170 A 34 34 0 0 0 220.7 161.4" fill="none" stroke="#000" stroke-width="1"/>
  <text x="222" y="159" font-size="13" font-style="italic" stroke="#FFF" stroke-width="3.5" paint-order="stroke">2θ</text>

  <!-- detector plate, edge-on, with the ring intersections marked -->
  <line x1="350" y1="100" x2="350" y2="240" stroke="#000" stroke-width="3"/>
  <circle cx="350" cy="127" r="3.5" fill="#000"/>
  <circle cx="350" cy="213" r="3.5" fill="#000"/>
  <text x="358" y="118" font-size="13" stroke="#FFF" stroke-width="3.5" paint-order="stroke">ring, edge-on</text>
  <text x="350" y="258" text-anchor="middle" font-size="13" stroke="#FFF" stroke-width="3.5" paint-order="stroke">detector plate</text>

  <!-- (b) detector face -->
  <text x="490" y="44" font-size="14">(b) detector face</text>

  <!-- plate outline -->
  <rect x="490" y="90" width="160" height="160" fill="none" stroke="#000" stroke-width="3"/>

  <!-- rings and the direct-beam spot -->
  <circle cx="570" cy="170" r="38" fill="none" stroke="#000" stroke-width="1.5"/>
  <circle cx="570" cy="170" r="62" fill="none" stroke="#000" stroke-width="1.5"/>
  <circle cx="570" cy="170" r="4" fill="#000"/>
  <text x="570" y="200" text-anchor="middle" font-size="13" stroke="#FFF" stroke-width="3.5" paint-order="stroke">direct beam</text>

  <!-- ring labels with leaders -->
  <line x1="597" y1="143" x2="618" y2="122" stroke="#000" stroke-width="1"/>
  <text x="622" y="120" font-size="13" stroke="#FFF" stroke-width="3.5" paint-order="stroke">ring (200)</text>
  <line x1="614" y1="126" x2="638" y2="104" stroke="#000" stroke-width="1"/>
  <text x="642" y="102" font-size="13" stroke="#FFF" stroke-width="3.5" paint-order="stroke">ring (400)</text>
</svg>
"""


def grating_scattering_geometry_svg() -> str:
    """Lattice planes, the incident and scattered beams, and the angles between them."""
    return """<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 500" font-family="Georgia, 'Times New Roman', serif" font-size="15">
  <defs>
    <marker id="arr" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
      <path d="M0,0 L6,3 L0,6 Z" fill="#000"/>
    </marker>
  </defs>

  <!-- lattice planes, slope 1/2 through real atoms: d = D sin alpha exactly (alpha = arctan 1/2) -->
  <g stroke="#000" stroke-width="1" stroke-dasharray="7,5">
    <line x1="170" y1="30" x2="700" y2="295"/>
    <line x1="110" y1="60" x2="700" y2="355"/>
    <line x1="130" y1="130" x2="700" y2="415"/>
    <line x1="40" y1="145" x2="610" y2="430"/>
    <line x1="40" y1="205" x2="490" y2="430"/>
  </g>

  <!-- atoms: columns D = 120 apart, rows 60 apart -->
  <g fill="#000">
    <circle cx="70" cy="160" r="6"/><circle cx="190" cy="160" r="6"/><circle cx="310" cy="160" r="6"/><circle cx="430" cy="160" r="6"/><circle cx="550" cy="160" r="6"/><circle cx="670" cy="160" r="6"/>
    <circle cx="70" cy="220" r="6"/><circle cx="190" cy="220" r="6"/><circle cx="310" cy="220" r="6"/><circle cx="430" cy="220" r="6"/><circle cx="550" cy="220" r="6"/><circle cx="670" cy="220" r="6"/>
    <circle cx="70" cy="280" r="6"/><circle cx="190" cy="280" r="6"/><circle cx="310" cy="280" r="6"/><circle cx="430" cy="280" r="6"/><circle cx="550" cy="280" r="6"/><circle cx="670" cy="280" r="6"/>
    <circle cx="70" cy="340" r="6"/><circle cx="190" cy="340" r="6"/><circle cx="310" cy="340" r="6"/><circle cx="430" cy="340" r="6"/><circle cx="550" cy="340" r="6"/><circle cx="670" cy="340" r="6"/>
    <circle cx="70" cy="400" r="6"/><circle cx="190" cy="400" r="6"/><circle cx="310" cy="400" r="6"/><circle cx="430" cy="400" r="6"/><circle cx="550" cy="400" r="6"/><circle cx="670" cy="400" r="6"/>
  </g>

  <!-- row spacing D between two atoms of one row, and the perpendicular d from the second atom down to the first atom's plane -->
  <g stroke="#000" stroke-width="1.5">
    <line x1="430" y1="340" x2="550" y2="340"/>
    <line x1="550" y1="340" x2="526" y2="388"/>
  </g>
  <path d="M 534 392 L 526 388 L 530 380 L 538 384 Z" fill="none" stroke="#000" stroke-width="1"/>
  <line x1="430" y1="420" x2="430" y2="460" stroke="#000" stroke-width="1"/>
  <line x1="550" y1="420" x2="550" y2="460" stroke="#000" stroke-width="1"/>
  <line x1="430" y1="440" x2="550" y2="440" stroke="#000" stroke-width="1" marker-start="url(#arr)" marker-end="url(#arr)"/>
  <text x="490" y="468" text-anchor="middle" font-style="italic">D</text>
  <text x="550" y="370" text-anchor="middle" font-style="italic" stroke="#FFF" stroke-width="3.5" paint-order="stroke">d</text>
  <path d="M 466 340 A 36 36 0 0 1 462.2 356.1" fill="none" stroke="#000" stroke-width="1"/>
  <text x="481" y="356" text-anchor="middle" font-style="italic" stroke="#FFF" stroke-width="3.5" paint-order="stroke">α</text>

  <!-- plane normal from the scattering atom, bisecting the beams -->
  <line x1="310" y1="160" x2="368" y2="44" stroke="#000" stroke-width="1"/>

  <!-- incident beam striking the atom at (310,160), scattered beam along the exact reflection direction -->
  <line x1="310" y1="56" x2="310" y2="154" stroke="#000" stroke-width="2" marker-end="url(#arr)"/>
  <line x1="310" y1="160" x2="462" y2="46" stroke="#000" stroke-width="2" marker-end="url(#arr)"/>

  <!-- angles at the scattering atom: phi = 53.13 deg between the beams, alpha on each side of the normal, theta = 63.43 deg from beam to plane -->
  <path d="M 310 60 A 100 100 0 0 1 390 100" fill="none" stroke="#000" stroke-width="1"/>
  <path d="M 310 98 A 62 62 0 0 1 337.7 104.6" fill="none" stroke="#000" stroke-width="1"/>
  <path d="M 337.7 104.6 A 62 62 0 0 1 359.6 122.8" fill="none" stroke="#000" stroke-width="1"/>
  <path d="M 310 72 A 88 88 0 0 0 231.3 120.7" fill="none" stroke="#000" stroke-width="1"/>

  <!-- forward continuation of the incident beam (dashed), and 2 theta = 126.87 deg measured from that continuation to the scattered beam: the two arcs share the scattered beam and the straight incident line, so phi + 2 theta = 180 deg reads off the drawing -->
  <line x1="310" y1="166" x2="310" y2="300" stroke="#000" stroke-width="1" stroke-dasharray="7,5"/>
  <path d="M 310 260 A 100 100 0 0 0 390 100" fill="none" stroke="#000" stroke-width="1"/>

  <!-- labels -->
  <text x="330" y="52" text-anchor="middle" font-style="italic" stroke="#FFF" stroke-width="3.5" paint-order="stroke">φ</text>
  <text x="393" y="243" text-anchor="middle" font-style="italic" stroke="#FFF" stroke-width="3.5" paint-order="stroke">2θ</text>
  <text x="328" y="86" text-anchor="middle" font-style="italic" stroke="#FFF" stroke-width="3.5" paint-order="stroke">α</text>
  <text x="361" y="102" text-anchor="middle" font-style="italic" stroke="#FFF" stroke-width="3.5" paint-order="stroke">α</text>
  <text x="272" y="102" text-anchor="middle" font-style="italic" stroke="#FFF" stroke-width="3.5" paint-order="stroke">θ</text>
  <text x="300" y="64" text-anchor="end" font-size="14" stroke="#FFF" stroke-width="3.5" paint-order="stroke">Incident beam</text>
  <text x="472" y="50" font-size="14">Scattered beam</text>
</svg>
"""


def box_state_wave_functions_svg() -> str:
    """The first three box states in their panels, with the interior nodes marked."""
    panels = []
    for i, n in enumerate(_LEVELS):
        left = _PANEL_X[i] + _WALL_OFFSET
        nodes = "".join(
            f'\n  <circle cx="{left + _BOX_WIDTH * k / n}" cy="{_ZERO_PSI}" r="3.5" fill="#000"/>'
            for k in range(1, n)
        )
        panels.append(
            f"""
  <!-- psi {n}: zero line at y = {_ZERO_PSI}, {n - 1} interior node(s) marked -->
  <line x1="{left}" y1="{_WALL_TOP}" x2="{left}" y2="{_AXIS_Y}" stroke="#000" stroke-width="2"/>
  <line x1="{left + _BOX_WIDTH}" y1="{_WALL_TOP}" x2="{left + _BOX_WIDTH}" y2="{_AXIS_Y}" stroke="#000" stroke-width="2"/>
  <line x1="{left}" y1="{_ZERO_PSI}" x2="{left + _BOX_WIDTH}" y2="{_ZERO_PSI}" stroke="#000" stroke-width="1" stroke-dasharray="7,5"/>{nodes}
  <polyline points="{_box_curve(left, n, _ZERO_PSI, _AMPLITUDE, squared=False)}" fill="none" stroke="#000" stroke-width="2"/>
  <text x="{left - 10}" y="{_ZERO_PSI + 5}" text-anchor="end"><tspan font-style="italic">ψ</tspan><tspan font-size="11" dy="3">{n}</tspan></text>
  <line x1="{left}" y1="{_AXIS_Y}" x2="{left + _BOX_WIDTH}" y2="{_AXIS_Y}" stroke="#000" stroke-width="1" marker-end="url(#arr)"/>
  <text x="{left}" y="{_AXIS_Y + 20}" text-anchor="middle">0</text>
  <text x="{left + _BOX_WIDTH}" y="{_AXIS_Y + 20}" text-anchor="middle" font-style="italic">L</text>
  <text x="{left + _BOX_WIDTH // 2}" y="{_AXIS_Y + 20}" text-anchor="middle" font-style="italic">x</text>"""
        )
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 24 780 196" font-family="Georgia, 'Times New Roman', serif" font-size="15">
  <defs>
    <marker id="arr" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
      <path d="M0,0 L6,3 L0,6 Z" fill="#000"/>
    </marker>
  </defs>{"".join(panels)}
</svg>
"""


def box_state_probability_densities_svg() -> str:
    """The same three states squared, one panel each, with n humps."""
    panels = []
    for i, n in enumerate(_LEVELS):
        left = _PANEL_X[i] + _WALL_OFFSET
        panels.append(
            f"""
  <!-- psi {n} squared: baseline at y = {_ZERO_DENSITY}, {n} humps -->
  <line x1="{left}" y1="{_WALL_TOP}" x2="{left}" y2="{_AXIS_Y}" stroke="#000" stroke-width="2"/>
  <line x1="{left + _BOX_WIDTH}" y1="{_WALL_TOP}" x2="{left + _BOX_WIDTH}" y2="{_AXIS_Y}" stroke="#000" stroke-width="2"/>
  <line x1="{left}" y1="{_ZERO_DENSITY}" x2="{left + _BOX_WIDTH}" y2="{_ZERO_DENSITY}" stroke="#000" stroke-width="1" stroke-dasharray="7,5"/>
  <polyline points="{_box_curve(left, n, _ZERO_DENSITY, _DENSITY_HEIGHT, squared=True)}" fill="none" stroke="#000" stroke-width="2"/>
  <text x="{left - 10}" y="{_ZERO_DENSITY + 5}" text-anchor="end"><tspan>|</tspan><tspan font-style="italic">ψ</tspan><tspan font-size="11" dy="3">{n}</tspan><tspan dy="-3">|²</tspan></text>
  <line x1="{left}" y1="{_AXIS_Y}" x2="{left + _BOX_WIDTH}" y2="{_AXIS_Y}" stroke="#000" stroke-width="1" marker-end="url(#arr)"/>
  <text x="{left}" y="{_AXIS_Y + 20}" text-anchor="middle">0</text>
  <text x="{left + _BOX_WIDTH}" y="{_AXIS_Y + 20}" text-anchor="middle" font-style="italic">L</text>
  <text x="{left + _BOX_WIDTH // 2}" y="{_AXIS_Y + 20}" text-anchor="middle" font-style="italic">x</text>"""
        )
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 24 780 196" font-family="Georgia, 'Times New Roman', serif" font-size="15">
  <defs>
    <marker id="arr" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
      <path d="M0,0 L6,3 L0,6 Z" fill="#000"/>
    </marker>
  </defs>{"".join(panels)}
</svg>
"""


def franck_hertz_tube_svg() -> str:
    """The tube with its filament, grid, collector and both supplies."""
    return """<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 90 840 440" font-family="Georgia, 'Times New Roman', serif" font-size="15">
  <defs>
    <marker id="arrb" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
      <path d="M0,0 L6,3 L0,6 Z" fill="#00ADEF"/>
    </marker>
  </defs>

  <!-- filament power supply: positive plate on top, negative below -->
  <text x="20" y="110">Filament</text>
  <text x="20" y="130">power</text>
  <text x="20" y="150">supply</text>
  <text x="66" y="180" text-anchor="middle">+</text>
  <line x1="36" y1="190" x2="96" y2="190" stroke="#00ADEF" stroke-width="2"/>
  <line x1="48" y1="210" x2="84" y2="210" stroke="#00ADEF" stroke-width="3"/>
  <text x="66" y="234" text-anchor="middle">−</text>

  <!-- tube: filament, mercury vapor, grid, collector -->
  <rect x="220" y="150" width="440" height="100" rx="50" ry="50" fill="#E6E6E6" stroke="#000" stroke-width="1.5"/>

  <!-- filament leads and the return that drops to the circuit -->
  <line x1="96" y1="190" x2="271" y2="190" stroke="#000" stroke-width="1.5"/>
  <line x1="84" y1="210" x2="271" y2="210" stroke="#000" stroke-width="1.5"/>
  <circle cx="170" cy="210" r="3.5" fill="#000"/>
  <line x1="170" y1="210" x2="170" y2="430" stroke="#000" stroke-width="1.5"/>
  <circle cx="275" cy="200" r="11" fill="#FFF" stroke="#000" stroke-width="1.5"/>
  <circle cx="297" cy="200" r="11" fill="#FFF" stroke="#000" stroke-width="1.5"/>
  <text x="286" y="240" text-anchor="middle">Filament</text>

  <!-- electrons crossing the mercury vapor -->
  <line x1="330" y1="182" x2="392" y2="182" stroke="#00ADEF" stroke-width="2.5" marker-end="url(#arrb)"/>
  <line x1="330" y1="200" x2="392" y2="200" stroke="#00ADEF" stroke-width="2.5" marker-end="url(#arrb)"/>
  <line x1="330" y1="218" x2="392" y2="218" stroke="#00ADEF" stroke-width="2.5" marker-end="url(#arrb)"/>
  <text x="404" y="207"><tspan font-style="italic">e</tspan><tspan font-size="11" dy="-6">−</tspan></text>
  <text x="430" y="170" text-anchor="middle">Hg vapor</text>

  <!-- grid, its lead down to the accelerating supply -->
  <line x1="530" y1="160" x2="530" y2="240" stroke="#000" stroke-width="1.5" stroke-dasharray="7,5"/>
  <text x="520" y="236" text-anchor="end">Grid</text>
  <line x1="530" y1="240" x2="530" y2="430" stroke="#000" stroke-width="1.5"/>
  <circle cx="530" cy="350" r="3.5" fill="#000"/>
  <circle cx="530" cy="430" r="3.5" fill="#000"/>

  <!-- collector and its wire out to the electrometer -->
  <line x1="575" y1="175" x2="575" y2="225" stroke="#000" stroke-width="6"/>
  <text x="614" y="116">Collector</text>
  <line x1="622" y1="126" x2="580" y2="172" stroke="#000" stroke-width="1"/>
  <line x1="578" y1="200" x2="700" y2="200" stroke="#000" stroke-width="1.5"/>
  <line x1="700" y1="200" x2="700" y2="300" stroke="#000" stroke-width="1.5"/>
  <circle cx="700" cy="318" r="18" fill="#FFF" stroke="#000" stroke-width="1.5"/>
  <text x="700" y="324" text-anchor="middle" font-size="17">A</text>
  <text x="726" y="324">Electrometer</text>

  <!-- 1.5 V retarding bias, negative side toward the collector -->
  <line x1="700" y1="336" x2="700" y2="352" stroke="#000" stroke-width="1.5"/>
  <line x1="688" y1="352" x2="712" y2="352" stroke="#00ADEF" stroke-width="3"/>
  <line x1="680" y1="364" x2="720" y2="364" stroke="#00ADEF" stroke-width="1.5"/>
  <line x1="700" y1="364" x2="700" y2="430" stroke="#000" stroke-width="1.5"/>
  <text x="730" y="356">−</text>
  <text x="730" y="376">+</text>
  <text x="752" y="368">1.5 V</text>

  <!-- voltmeter across filament and grid -->
  <line x1="170" y1="350" x2="332" y2="350" stroke="#000" stroke-width="1.5"/>
  <line x1="368" y1="350" x2="530" y2="350" stroke="#000" stroke-width="1.5"/>
  <circle cx="170" cy="350" r="3.5" fill="#000"/>
  <circle cx="350" cy="350" r="18" fill="#FFF" stroke="#000" stroke-width="1.5"/>
  <text x="350" y="356" text-anchor="middle" font-size="17">V</text>
  <text x="350" y="396" text-anchor="middle">Voltmeter</text>

  <!-- 0-45 V accelerating supply between filament and grid -->
  <line x1="170" y1="430" x2="420" y2="430" stroke="#000" stroke-width="1.5"/>
  <line x1="432" y1="430" x2="700" y2="430" stroke="#000" stroke-width="1.5"/>
  <line x1="420" y1="418" x2="420" y2="442" stroke="#00ADEF" stroke-width="3"/>
  <line x1="432" y1="410" x2="432" y2="450" stroke="#00ADEF" stroke-width="1.5"/>
  <text x="406" y="436" text-anchor="end">−</text>
  <text x="446" y="436">+</text>
  <text x="426" y="478" text-anchor="middle">0 – 45 V</text>
  <text x="426" y="502" text-anchor="middle">Accelerating power supply</text>
</svg>
"""


def geiger_marsden_apparatus_svg() -> str:
    """The evacuated chamber, the gold foil, and the microscope on its arm."""
    return """<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 460" font-family="Georgia, 'Times New Roman', serif" font-size="15">
  <defs>
    <marker id="arr" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
      <path d="M0,0 L6,3 L0,6 Z" fill="#000"/>
    </marker>
  </defs>

  <!-- evacuated chamber: the source, the foil and the detector all sit inside it -->
  <rect x="30" y="40" width="640" height="380" rx="30" ry="30" fill="none" stroke="#000" stroke-width="1.5" stroke-dasharray="9,6"/>
  <text x="48" y="404" font-size="14">evacuated chamber</text>

  <!-- alpha source: body with a conical nose pointing at the slit -->
  <rect x="70" y="126" width="80" height="48" rx="8" ry="8" fill="#E6E6E6" stroke="#000" stroke-width="1.5"/>
  <path d="M 150 136 L 190 150 L 150 164 Z" fill="#E6E6E6" stroke="#000" stroke-width="1.5"/>
  <text x="70" y="112" font-size="14">α-particle source</text>

  <!-- lead plate in two pieces, the gap between them is the slit the beam passes -->
  <g fill="#666" stroke="#000" stroke-width="1">
    <rect x="255" y="55" width="30" height="85"/>
    <rect x="255" y="160" width="30" height="100"/>
  </g>
  <text x="295" y="90" font-size="14">lead plate</text>

  <!-- incident beam: from the source, through the slit, onto the foil -->
  <line x1="192" y1="150" x2="464" y2="150" stroke="#000" stroke-width="2" marker-end="url(#arr)"/>

  <!-- gold foil -->
  <line x1="470" y1="85" x2="470" y2="340" stroke="#000" stroke-width="2"/>
  <text x="480" y="100" font-size="14">gold foil</text>

  <!-- direction the beam would take with no scattering -->
  <line x1="476" y1="150" x2="640" y2="150" stroke="#000" stroke-width="1" stroke-dasharray="7,5"/>

  <!-- scattered beam, back on the side the beam came from -->
  <line x1="470" y1="150" x2="441.6" y2="272.8" stroke="#000" stroke-width="2" marker-end="url(#arr)"/>

  <!-- scattering angle theta between the unscattered direction and the scattered beam -->
  <path d="M 530 150 A 60 60 0 0 1 456.5 208.5" fill="none" stroke="#000" stroke-width="1"/>
  <text x="517" y="214" text-anchor="middle" font-style="italic">θ</text>

  <!-- the arm swings the screen and microscope around the foil -->
  <path d="M 453.3 309.6 A 160 160 0 0 0 561.8 281" fill="none" stroke="#000" stroke-width="1" stroke-dasharray="7,5" marker-end="url(#arr)"/>
  <text x="533" y="336" text-anchor="middle" font-size="14">swinging arm</text>

  <!-- scintillating screen across the scattered beam -->
  <line x1="416.6" y1="272.6" x2="463.4" y2="283.4" stroke="#000" stroke-width="3"/>
  <text x="410" y="285" text-anchor="end" font-size="14">screen</text>

  <!-- microscope behind the screen, pointed at it -->
  <polygon points="446.8,290.3 432.4,379.4 403.2,372.6 429.2,286.3" fill="#E6E6E6" stroke="#000" stroke-width="1.5"/>
  <text x="395" y="345" text-anchor="end" font-size="14">microscope</text>
</svg>
"""


def band_formation_svg() -> str:
    """Levels of isolated atoms fanning out into bands as the atoms close in."""
    return """<svg xmlns="http://www.w3.org/2000/svg" width="620" height="380" viewBox="0 0 620 380">
  <defs>
    <marker id="arr" markerWidth="9" markerHeight="7" refX="9" refY="3.5" orient="auto">
      <polygon points="0,0 9,3.5 0,7" fill="#000"/>
    </marker>
  </defs>
  <text x="8" y="18" font-size="14">energy</text>

  <!-- 2s band: many lines at wide separation, a wide band at small separation -->
  <polygon points="110,96 520,58 520,120 110,96" fill="#DCE6F1" stroke="#000" stroke-width="1.5"/>
  <text x="300" y="50" text-anchor="middle" font-size="14">2s band</text>

  <!-- 1s band -->
  <polygon points="110,232 520,196 520,258 110,232" fill="#DCE6F1" stroke="#000" stroke-width="1.5"/>
  <text x="300" y="278" text-anchor="middle" font-size="14">1s band</text>

  <!-- the same atomic level at the far-separated end, still degenerate -->
  <line x1="110" y1="96" x2="150" y2="96" stroke="#000" stroke-width="2"/>
  <line x1="110" y1="232" x2="150" y2="232" stroke="#000" stroke-width="2"/>

  <!-- the gap between the two bands -->
  <path d="M 520 122 L 520 194" stroke="#000" stroke-width="1" marker-start="url(#arr)" marker-end="url(#arr)"/>
  <text x="528" y="163" font-size="14">energy gap</text>

  <!-- separation axis, decreasing to the right -->
  <line x1="30" y1="330" x2="560" y2="330" stroke="#000" stroke-width="1.5" marker-end="url(#arr)"/>
  <text x="30" y="352" font-size="14">large separation</text>
  <text x="560" y="352" text-anchor="end" font-size="14">small separation</text>
  <text x="250" y="352" font-size="14">separation of atoms</text>
</svg>
"""


def donor_acceptor_levels_svg() -> str:
    """Donor levels below the conduction band, acceptors above the valence band."""
    return """<svg xmlns="http://www.w3.org/2000/svg" width="820" height="340" viewBox="0 0 820 340">
  <defs>
    <marker id="arr" markerWidth="9" markerHeight="7" refX="9" refY="3.5" orient="auto">
      <polygon points="0,0 9,3.5 0,7" fill="#000"/>
    </marker>
  </defs>

  <!-- p-type panel, with its acceptor level just above the valence band -->
  <text x="190" y="24" text-anchor="middle" font-size="15">p-type</text>
  <rect x="90" y="40" width="200" height="52" fill="#FFF" stroke="#000" stroke-width="1.5"/>
  <text x="190" y="72" text-anchor="middle" font-size="14">conduction band</text>
  <rect x="90" y="220" width="200" height="52" fill="#D9D9D9" stroke="#000" stroke-width="1.5"/>
  <text x="190" y="252" text-anchor="middle" font-size="14">valence band</text>
  <line x1="110" y1="176" x2="270" y2="176" stroke="#C00000" stroke-width="4" stroke-dasharray="12,5"/>
  <circle cx="190" cy="176" r="5" fill="none" stroke="#000" stroke-width="1.5"/>
  <text x="190" y="164" text-anchor="middle" font-size="13">acceptor level</text>
  <path d="M 76 220 L 76 176" stroke="#000" stroke-width="1" marker-start="url(#arr)" marker-end="url(#arr)"/>
  <text x="68" y="204" text-anchor="end" font-size="13">0.05 eV</text>

  <!-- n-type panel, with its donor level just below the conduction band -->
  <text x="560" y="24" text-anchor="middle" font-size="15">n-type</text>
  <rect x="460" y="40" width="200" height="52" fill="#FFF" stroke="#000" stroke-width="1.5"/>
  <text x="560" y="72" text-anchor="middle" font-size="14">conduction band</text>
  <rect x="460" y="220" width="200" height="52" fill="#D9D9D9" stroke="#000" stroke-width="1.5"/>
  <text x="560" y="252" text-anchor="middle" font-size="14">valence band</text>
  <line x1="480" y1="134" x2="640" y2="134" stroke="#C00000" stroke-width="4" stroke-dasharray="12,5"/>
  <circle cx="560" cy="134" r="4" fill="#000"/>
  <text x="560" y="122" text-anchor="middle" font-size="13">donor level</text>
  <path d="M 672 92 L 672 134" stroke="#000" stroke-width="1" marker-start="url(#arr)" marker-end="url(#arr)"/>
  <text x="682" y="118" font-size="13">0.05 eV</text>

  <!-- the gap, marked once between the two band edges -->
  <path d="M 700 92 L 700 220" stroke="#000" stroke-width="1" stroke-dasharray="4,4" marker-start="url(#arr)" marker-end="url(#arr)"/>
  <text x="712" y="160" font-size="13">gap 1.1 eV</text>

  <text x="90" y="316" font-size="13">filled valence band, empty conduction band above, one dopant level inside the gap</text>
</svg>
"""


def pn_junction_depletion_svg() -> str:
    """A p-n junction in cross-section with its depletion region and built-in field."""
    return """<svg xmlns="http://www.w3.org/2000/svg" width="660" height="400" viewBox="0 0 660 400">
  <defs>
    <marker id="arrF" markerWidth="9" markerHeight="7" refX="9" refY="3.5" orient="auto">
      <polygon points="0,0 9,3.5 0,7" fill="#000"/>
    </marker>
  </defs>

  <!-- the two blocks -->
  <rect x="60" y="60" width="230" height="120" fill="#FFF" stroke="#000" stroke-width="1.5"/>
  <text x="175" y="44" text-anchor="middle" font-size="15">p-type</text>
  <rect x="370" y="60" width="230" height="120" fill="#FFF" stroke="#000" stroke-width="1.5"/>
  <text x="485" y="44" text-anchor="middle" font-size="15">n-type</text>

  <!-- mobile holes on the p side, mobile electrons on the n side -->
  <g fill="none" stroke="#000" stroke-width="1.5" font-size="15">
    <circle cx="95" cy="92" r="9"/><text x="95" y="97" text-anchor="middle" stroke="none" fill="#000">+</text>
    <circle cx="145" cy="120" r="9"/><text x="145" y="125" text-anchor="middle" stroke="none" fill="#000">+</text>
    <circle cx="110" cy="152" r="9"/><text x="110" y="157" text-anchor="middle" stroke="none" fill="#000">+</text>
    <circle cx="530" cy="92" r="9"/><text x="530" y="97" text-anchor="middle" stroke="none" fill="#000">&#8722;</text>
    <circle cx="480" cy="120" r="9"/><text x="480" y="125" text-anchor="middle" stroke="none" fill="#000">&#8722;</text>
    <circle cx="545" cy="152" r="9"/><text x="545" y="157" text-anchor="middle" stroke="none" fill="#000">&#8722;</text>
  </g>

  <!-- depletion region -->
  <rect x="290" y="60" width="80" height="120" fill="#F2F2F2" stroke="#000" stroke-width="1.5"/>
  <text x="330" y="200" text-anchor="middle" font-size="13">depletion region</text>

  <!-- fixed acceptor ions on the p side, fixed donor ions on the n side -->
  <g font-size="15" fill="#C00000">
    <text x="310" y="92" text-anchor="middle">&#8722;</text>
    <text x="310" y="122" text-anchor="middle">&#8722;</text>
    <text x="310" y="152" text-anchor="middle">&#8722;</text>
    <text x="350" y="92" text-anchor="middle">+</text>
    <text x="350" y="122" text-anchor="middle">+</text>
    <text x="350" y="152" text-anchor="middle">+</text>
  </g>

  <!-- built-in field, from n to p -->
  <line x1="420" y1="215" x2="240" y2="215" stroke="#000" stroke-width="2" marker-end="url(#arrF)"/>
  <text x="330" y="238" text-anchor="middle" font-size="14">built-in field <tspan font-style="italic">E</tspan></text>

  <!-- potential step -->
  <line x1="60" y1="290" x2="290" y2="290" stroke="#000" stroke-width="2"/>
  <line x1="290" y1="290" x2="290" y2="270" stroke="#000" stroke-width="1" stroke-dasharray="4,4"/>
  <line x1="290" y1="270" x2="370" y2="270" stroke="#000" stroke-width="2"/>
  <line x1="370" y1="270" x2="370" y2="290" stroke="#000" stroke-width="1" stroke-dasharray="4,4"/>
  <line x1="370" y1="290" x2="600" y2="290" stroke="#000" stroke-width="2"/>
  <text x="330" y="262" text-anchor="middle" font-size="14">V<tspan baseline-shift="sub" font-size="10">0</tspan></text>
  <text x="600" y="310" text-anchor="end" font-size="13">potential across the junction</text>

  <text x="60" y="360" font-size="13">fixed ions in the depletion region, mobile carriers outside it</text>
</svg>
"""


def diode_characteristic_svg() -> str:
    """The I-V curve of a pn-junction diode."""
    return """<svg xmlns="http://www.w3.org/2000/svg" width="620" height="400" viewBox="0 0 620 400">
  <defs>
    <marker id="arrA" markerWidth="9" markerHeight="7" refX="9" refY="3.5" orient="auto">
      <polygon points="0,0 9,3.5 0,7" fill="#000"/>
    </marker>
  </defs>

  <!-- axes -->
  <line x1="60" y1="200" x2="580" y2="200" stroke="#000" stroke-width="1.5" marker-end="url(#arrA)"/>
  <line x1="300" y1="370" x2="300" y2="30" stroke="#000" stroke-width="1.5" marker-end="url(#arrA)"/>
  <text x="560" y="192" font-size="15"><tspan font-style="italic">V</tspan></text>
  <text x="308" y="40" font-size="15"><tspan font-style="italic">I</tspan></text>
  <text x="120" y="192" font-size="14">reverse</text>
  <text x="500" y="192" text-anchor="end" font-size="14">forward</text>

  <!-- forward branch: flat near zero, then steeply up past the knee -->
  <path d="M 300 200 L 380 200 Q 400 199 412 194 Q 420 188 424 160 Q 428 120 432 60"
        fill="none" stroke="#000" stroke-width="2.5"/>
  <text x="440" y="90" font-size="13">knee near 0.6 V</text>

  <!-- reverse branch: small nearly constant negative current -->
  <path d="M 300 200 L 200 206 L 80 207" fill="none" stroke="#000" stroke-width="2.5"/>
  <text x="80" y="228" font-size="13">small, nearly flat</text>

  <text x="60" y="380" font-size="13">I = I<tspan baseline-shift="sub" font-size="10">0</tspan>(exp(eV/kT) &#8722; 1)</text>
</svg>
"""


def kronig_penney_allowed_bands_svg() -> str:
    """Kronig-Penney left side against ka, with the allowed window between -1 and 1."""

    def left_side(ka: float) -> float:
        return 1.5 * math.pi * math.sin(ka) / ka + math.cos(ka)

    left, right = 70.0, 590.0
    base, scale = 175.0, 55.0
    ka_min, ka_max = 0.25, 6.0 * math.pi
    steps = 1400
    points = []
    for i in range(steps + 1):
        ka = ka_min + (ka_max - ka_min) * i / steps
        x = left + (right - left) * (ka - ka_min) / (ka_max - ka_min)
        y = base - scale * left_side(ka)
        points.append(f"{x:.1f},{y:.1f}")
    curve = " ".join(points)

    out = []
    out.append(
        '<svg xmlns="http://www.w3.org/2000/svg" width="680" height="420" viewBox="0 0 680 420">'
    )
    out.append("  <defs>")
    out.append(
        '    <marker id="ar" markerWidth="9" markerHeight="7" refX="9" refY="3.5" orient="auto">'
    )
    out.append('      <polygon points="0,0 9,3.5 0,7" fill="#000"/>')
    out.append("    </marker>")
    out.append(
        '    <clipPath id="plot"><rect x="65" y="25" width="530" height="265"/></clipPath>'
    )
    out.append("  </defs>")
    # the window between -1 and 1
    out.append(
        f'  <rect x="{left}" y="{base - scale}" width="{right - left}" height="{2 * scale}" fill="#ECECEC"/>'
    )
    out.append(
        f'  <line x1="{left}" y1="{base - scale}" x2="{right}" y2="{base - scale}" stroke="#000" stroke-width="1" stroke-dasharray="6,4"/>'
    )
    out.append(
        f'  <line x1="{left}" y1="{base + scale}" x2="{right}" y2="{base + scale}" stroke="#000" stroke-width="1" stroke-dasharray="6,4"/>'
    )
    out.append(
        f'  <text x="{right + 6}" y="{base - scale + 4}" font-size="13">+1</text>'
    )
    out.append(
        f'  <text x="{right + 6}" y="{base + scale + 4}" font-size="13">&#8722;1</text>'
    )
    # axes
    out.append(
        f'  <line x1="{left}" y1="{base}" x2="{right + 40}" y2="{base}" stroke="#000" stroke-width="1.5" marker-end="url(#ar)"/>'
    )
    out.append(f'  <text x="{right + 30}" y="{base + 26}" font-size="14">ka</text>')
    for n in (1, 2, 3, 4, 5, 6):
        x = left + (right - left) * (n * math.pi - ka_min) / (ka_max - ka_min)
        out.append(
            f'  <line x1="{x:.1f}" y1="{base - 4}" x2="{x:.1f}" y2="{base + 4}" stroke="#000" stroke-width="1"/>'
        )
        out.append(
            f'  <text x="{x:.1f}" y="{base + 22}" text-anchor="middle" font-size="12">{n}&#960;</text>'
        )
    # the curve
    out.append(
        f'  <polyline points="{curve}" fill="none" stroke="#000" stroke-width="2" clip-path="url(#plot)"/>'
    )
    # notes below the plot
    out.append(
        f'  <text x="{left}" y="{base + 120}" font-size="14">where the curve leaves the shaded window, |left side| &gt; 1</text>'
    )
    out.append(
        f'  <text x="{left}" y="{base + 142}" font-size="14">and no ka satisfies the condition: those energies are forbidden</text>'
    )
    out.append("</svg>")
    out.append("")
    return "\n".join(out)


def nucleus_notation_isotopes_svg() -> str:
    """The nuclidic symbol written out beside the three hydrogen isotopes."""
    return """<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 450" font-family="Georgia, 'Times New Roman', serif" font-size="16">
  <!-- the nuclidic symbol, written out -->
  <text x="128" y="118" font-size="24" text-anchor="end">A</text>
  <text x="128" y="188" font-size="24" text-anchor="end">Z</text>
  <text x="166" y="160" font-size="54" text-anchor="middle">X</text>
  <text x="204" y="188" font-size="24">N</text>

  <!-- what each script means -->
  <line x1="216" y1="112" x2="268" y2="112" stroke="#000" stroke-width="0.8"/>
  <text x="276" y="117">A = mass number, the nucleon count</text>
  <line x1="216" y1="182" x2="268" y2="182" stroke="#000" stroke-width="0.8"/>
  <text x="276" y="187">Z = atomic number, the proton count</text>
  <line x1="216" y1="196" x2="268" y2="196" stroke="#000" stroke-width="0.8"/>
  <text x="276" y="207">N = neutron count, with A = Z + N</text>

  <line x1="40" y1="232" x2="690" y2="232" stroke="#000" stroke-width="0.8"/>

  <!-- the three hydrogen isotopes -->
  <circle cx="120" cy="300" r="15" fill="none" stroke="#000" stroke-width="2"/>
  <text x="120" y="306" text-anchor="middle">p</text>
  <text x="120" y="348" text-anchor="middle"><tspan font-size="20">1</tspan><tspan font-size="13" dy="-10">1</tspan><tspan dy="10">H</tspan></text>
  <text x="120" y="376" text-anchor="middle" font-size="14">Z = 1, N = 0</text>

  <circle cx="300" cy="300" r="15" fill="none" stroke="#000" stroke-width="2"/>
  <text x="300" y="306" text-anchor="middle">p</text>
  <circle cx="340" cy="300" r="15" fill="none" stroke="#000" stroke-width="2" stroke-dasharray="4,3"/>
  <text x="340" y="306" text-anchor="middle">n</text>
  <text x="320" y="348" text-anchor="middle"><tspan font-size="20">2</tspan><tspan font-size="13" dy="-10">1</tspan><tspan dy="10">H</tspan></text>
  <text x="320" y="376" text-anchor="middle" font-size="14">Z = 1, N = 1: deuterium</text>
  <text x="320" y="398" text-anchor="middle" font-size="14">(nucleus: deuteron)</text>

  <circle cx="520" cy="300" r="15" fill="none" stroke="#000" stroke-width="2"/>
  <text x="520" y="306" text-anchor="middle">p</text>
  <circle cx="560" cy="300" r="15" fill="none" stroke="#000" stroke-width="2" stroke-dasharray="4,3"/>
  <text x="560" y="306" text-anchor="middle">n</text>
  <circle cx="600" cy="300" r="15" fill="none" stroke="#000" stroke-width="2" stroke-dasharray="4,3"/>
  <text x="600" y="306" text-anchor="middle">n</text>
  <text x="560" y="348" text-anchor="middle"><tspan font-size="20">3</tspan><tspan font-size="13" dy="-10">1</tspan><tspan dy="10">H</tspan></text>
  <text x="560" y="376" text-anchor="middle" font-size="14">Z = 1, N = 2: tritium</text>
  <text x="560" y="398" text-anchor="middle" font-size="14">(nucleus: triton)</text>

  <text x="40" y="428" font-size="14">Same Z, different A: the three are isotopes, chemically identical</text>
</svg>
"""


def deuteron_square_well_svg() -> str:
    """The deuteron's one bound level in a 36 MeV well about 2 fm wide."""
    return """<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 500" font-family="Georgia, 'Times New Roman', serif" font-size="16">
  <defs>
    <marker id="arw" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
      <path d="M0,0 L6,3 L0,6 Z" fill="#000"/>
    </marker>
  </defs>

  <!-- axes -->
  <line x1="110" y1="380" x2="110" y2="90" stroke="#000" stroke-width="1.5" marker-end="url(#arw)"/>
  <line x1="110" y1="380" x2="590" y2="380" stroke="#000" stroke-width="1.5" marker-end="url(#arw)"/>
  <text x="92" y="92" font-style="italic">V</text>
  <text x="596" y="386" font-style="italic">r</text>

  <!-- zero of the potential -->
  <line x1="110" y1="120" x2="560" y2="120" stroke="#000" stroke-width="0.8" stroke-dasharray="6,4"/>
  <text x="96" y="125" text-anchor="end">0</text>

  <!-- the square well, depth V0 out to r = a -->
  <path d="M110,120 L110,340 L210,340 L210,120" fill="none" stroke="#000" stroke-width="2.5"/>
  <line x1="110" y1="134" x2="210" y2="134" stroke="#000" stroke-width="2"/>
  <text x="220" y="128" font-size="15">one bound level, <tspan font-style="italic">E</tspan> = &#8722;2.224 MeV</text>

  <!-- depth of the well -->
  <line x1="210" y1="340" x2="330" y2="340" stroke="#000" stroke-width="0.8" stroke-dasharray="5,4"/>
  <line x1="320" y1="120" x2="320" y2="340" stroke="#000" stroke-width="1" marker-start="url(#arw)" marker-end="url(#arw)"/>
  <text x="312" y="240" transform="rotate(-90 312 240)" text-anchor="middle" font-size="15"><tspan font-style="italic">V</tspan><tspan font-size="11" dy="4">0</tspan><tspan dy="-4"> &#8776; 36 MeV</tspan></text>

  <!-- radius of the well -->
  <line x1="110" y1="404" x2="210" y2="404" stroke="#000" stroke-width="1" marker-start="url(#arw)" marker-end="url(#arw)"/>
  <text x="160" y="424" text-anchor="middle" font-size="15"><tspan font-style="italic">a</tspan> &#8776; 2 fm</text>

  <!-- reach of the wave function outside the well -->
  <line x1="210" y1="404" x2="325" y2="404" stroke="#000" stroke-width="1" marker-start="url(#arw)" marker-end="url(#arw)"/>
  <text x="268" y="424" text-anchor="middle" font-size="15">1/&#954; &#8776; 4.3 fm</text>
  <line x1="325" y1="404" x2="325" y2="200" stroke="#000" stroke-width="0.8" stroke-dasharray="5,4"/>
  <text x="332" y="196" font-size="14">the tail falls off over 1/&#954;, longer than the well</text>
</svg>
"""


def internucleon_potential_curves_svg() -> str:
    """The internucleon potential against separation, with the hard core marked."""
    depth, steep, r_min = 40.0, 2.0, 1.0  # Morse well: 40 MeV deep at 1 fm
    x0, per_fm, y0, per_mev = 90.0, 96.0, 200.0, 1.8
    points = []
    for k in range(301):
        r = 0.505 + (5.15 - 0.505) * k / 300
        v = depth * ((1 - math.exp(-steep * (r - r_min))) ** 2 - 1)
        points.append(f"{x0 + per_fm * r:.1f},{y0 - per_mev * v:.1f}")
    out = []
    out.append('<?xml version="1.0" encoding="UTF-8"?>')
    out.append(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 440" font-family="Georgia, \'Times New Roman\', serif" font-size="16">'
    )
    out.append("  <defs>")
    out.append(
        '    <marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">'
    )
    out.append('      <path d="M0,0 L6,3 L0,6 Z" fill="#000"/>')
    out.append("    </marker>")
    out.append("  </defs>")
    out.append(
        '  <line x1="90" y1="300" x2="90" y2="44" stroke="#000" stroke-width="1.5" marker-end="url(#ar)"/>'
    )
    out.append(
        '  <line x1="90" y1="200" x2="592" y2="200" stroke="#000" stroke-width="1.5" marker-end="url(#ar)"/>'
    )
    out.append(
        '  <text x="34" y="150" transform="rotate(-90 34 150)" text-anchor="middle" font-size="15"><tspan font-style="italic">V</tspan> (MeV)</text>'
    )
    out.append(
        '  <text x="556" y="188" font-size="15" text-anchor="end"><tspan font-style="italic">r</tspan> (fm)</text>'
    )
    for label, v in (("+40", 40.0), ("&#8722;40", -40.0)):
        y = y0 - per_mev * v
        out.append(
            f'  <line x1="84" y1="{y:.1f}" x2="90" y2="{y:.1f}" stroke="#000" stroke-width="1.5"/>'
        )
        out.append(
            f'  <text x="80" y="{y + 5:.1f}" text-anchor="end" font-size="15">{label}</text>'
        )
    for r in range(1, 5):
        x = x0 + per_fm * r
        out.append(
            f'  <line x1="{x:.1f}" y1="200" x2="{x:.1f}" y2="206" stroke="#000" stroke-width="1.5"/>'
        )
        out.append(
            f'  <text x="{x:.1f}" y="224" text-anchor="middle" font-size="15">{r}</text>'
        )
    out.append('  <text x="90" y="224" text-anchor="middle" font-size="15">0</text>')
    out.append(
        f'  <line x1="90" y1="{y0 + per_mev * depth:.1f}" x2="{x0 + per_fm * r_min:.1f}" y2="{y0 + per_mev * depth:.1f}" stroke="#000" stroke-width="0.8" stroke-dasharray="5,4"/>'
    )
    out.append(
        f'  <circle cx="{x0 + per_fm * r_min:.1f}" cy="{y0 + per_mev * depth:.1f}" r="3.5" fill="#000"/>'
    )
    out.append(
        f'  <polyline points="{" ".join(points)}" fill="none" stroke="#000" stroke-width="2.5"/>'
    )
    out.append(
        '  <line x1="166" y1="90" x2="144" y2="106" stroke="#000" stroke-width="1"/>'
    )
    out.append('  <text x="172" y="86" font-size="15">the hard core</text>')
    out.append(
        '  <text x="90" y="424" font-size="14">about 40 MeV deep at 1 fm, and essentially zero beyond 3 fm</text>'
    )
    out.append("</svg>")
    out.append("")
    return "\n".join(out)


def rectangular_barrier_regions_svg() -> str:
    """The rectangular barrier, its three regions, and the wave decaying inside it."""
    axis_x, base, top, level = 80.0, 130.0, 70.0, 98.0
    bx0, bx1, right = 250.0, 400.0, 600.0
    zero, amp_in, amp_out = 310.0, 44.0, 9.0
    span_out = (
        right - bx1 - 8.0
    )  # stop the transmitted wave short of the axis arrowhead
    points = []
    for k in range(141):
        x = axis_x + (bx0 - axis_x) * k / 140
        points.append(
            f"{x:.1f},{zero - amp_in * math.cos(2 * math.pi * 4 * (x - axis_x) / (bx0 - axis_x)):.1f}"
        )
    for k in range(1, 101):
        x = bx0 + (bx1 - bx0) * k / 100
        points.append(
            f"{x:.1f},{zero - amp_in * math.exp(-1.587 * (x - bx0) / (bx1 - bx0)):.1f}"
        )
    for k in range(1, 161):
        x = bx1 + span_out * k / 160
        points.append(
            f"{x:.1f},{zero - amp_out * math.cos(2 * math.pi * 4.75 * (x - bx1) / span_out):.1f}"
        )
    out = []
    out.append('<?xml version="1.0" encoding="UTF-8"?>')
    out.append(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 376" font-family="Georgia, \'Times New Roman\', serif" font-size="16">'
    )
    out.append('  <rect x="0" y="0" width="660" height="376" fill="#FFF"/>')
    out.append("  <defs>")
    out.append(
        '    <marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">'
    )
    out.append('      <path d="M0,0 L6,3 L0,6 Z" fill="#000"/>')
    out.append("    </marker>")
    out.append("  </defs>")
    # potential axis, with zero, the particle energy and the barrier height marked on it
    out.append(
        f'  <line x1="{axis_x}" y1="136" x2="{axis_x}" y2="46" stroke="#000" stroke-width="1.5" marker-end="url(#ar)"/>'
    )
    out.append(
        f'  <text x="{axis_x - 17}" y="56" text-anchor="end" font-style="italic">V</text>'
    )
    for label, y in (
        ("0", base),
        ("<tspan font-style='italic'>E</tspan>", level),
        (
            "<tspan font-style='italic'>V</tspan><tspan font-size='11' dy='4'>0</tspan>",
            top,
        ),
    ):
        out.append(
            f'  <line x1="{axis_x - 6}" y1="{y}" x2="{axis_x}" y2="{y}" stroke="#000" stroke-width="1.5"/>'
        )
        out.append(
            f'  <text x="{axis_x - 11}" y="{y + 5}" text-anchor="end">{label}</text>'
        )
    # the barrier itself, its height carried across from the axis
    out.append(
        f'  <line x1="{axis_x}" y1="{top}" x2="{bx0}" y2="{top}" stroke="#666" stroke-width="0.9" stroke-dasharray="3,4"/>'
    )
    out.append(
        f'  <path d="M{axis_x},{base} H{bx0} V{top} H{bx1} V{base} H{right}" fill="none" stroke="#000" stroke-width="2.5"/>'
    )
    out.append(
        f'  <line x1="{axis_x}" y1="{level}" x2="{right}" y2="{level}" stroke="#000" stroke-width="1" stroke-dasharray="6,4"/>'
    )
    # the barrier width, measured above it
    out.append(
        f'  <line x1="{bx0}" y1="{top}" x2="{bx0}" y2="54" stroke="#000" stroke-width="0.9"/>'
    )
    out.append(
        f'  <line x1="{bx1}" y1="{top}" x2="{bx1}" y2="54" stroke="#000" stroke-width="0.9"/>'
    )
    out.append(
        f'  <line x1="{bx0}" y1="48" x2="{bx1}" y2="48" stroke="#000" stroke-width="1" marker-start="url(#ar)" marker-end="url(#ar)"/>'
    )
    out.append(
        '  <text x="325" y="40" text-anchor="middle" font-style="italic">L</text>'
    )
    # the three regions, and the two edges the wave is matched at
    out.append('  <text x="165" y="176" text-anchor="middle">I</text>')
    out.append('  <text x="325" y="176" text-anchor="middle">II</text>')
    out.append('  <text x="500" y="176" text-anchor="middle">III</text>')
    for x, label in ((bx0, "0"), (bx1, "L")):
        out.append(
            f'  <line x1="{x}" y1="{base}" x2="{x}" y2="208" stroke="#666" stroke-width="0.9" stroke-dasharray="5,4"/>'
        )
        out.append(
            f'  <text x="{x}" y="228" text-anchor="middle" font-size="15"><tspan font-style="italic">x</tspan> = <tspan font-style="italic">{label}</tspan></text>'
        )
    # the wave: oscillation, decay through the barrier, oscillation again
    out.append(
        f'  <line x1="{axis_x}" y1="{zero}" x2="{right + 8}" y2="{zero}" stroke="#666" stroke-width="0.9" marker-end="url(#ar)"/>'
    )
    out.append(
        f'  <text x="{right + 14}" y="{zero + 5}" font-style="italic">&#968;</text>'
    )
    for x in (bx0, bx1):
        out.append(
            f'  <line x1="{x}" y1="{zero - 6}" x2="{x}" y2="{zero + 6}" stroke="#000" stroke-width="1"/>'
        )
    out.append(
        f'  <polyline points="{" ".join(points)}" fill="none" stroke="#000" stroke-width="2.2"/>'
    )
    out.append("</svg>")
    out.append("")
    return "\n".join(out)


def finite_well_regions_svg() -> str:
    """The finite well with its level and the wave that leaks into the walls."""
    axis_x, top, base, level = 80.0, 70.0, 130.0, 98.0
    bx0, bx1, right = 250.0, 400.0, 600.0
    zero, amp = 310.0, 44.0
    mid, half = (bx0 + bx1) / 2, (bx1 - bx0) / 2
    turn = (
        0.75 * math.pi / 2
    )  # the cosine stops short of a quarter turn, so psi is nonzero at the wall
    # decay length from the cosine's slope at the wall, so psi and psi' stay continuous
    tau = half * math.cos(turn) / (turn * math.sin(turn))
    edge = amp * math.cos(turn)
    points = []
    for k in range(111):
        x = axis_x + (bx0 - axis_x) * k / 110
        points.append(f"{x:.1f},{zero - edge * math.exp((x - bx0) / tau):.1f}")
    for k in range(1, 151):
        x = bx0 + (bx1 - bx0) * k / 150
        points.append(f"{x:.1f},{zero - amp * math.cos(turn * (x - mid) / half):.1f}")
    for k in range(1, 151):
        x = bx1 + (right - 8 - bx1) * k / 150
        points.append(f"{x:.1f},{zero - edge * math.exp(-(x - bx1) / tau):.1f}")
    out = []
    out.append('<?xml version="1.0" encoding="UTF-8"?>')
    out.append(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 380" font-family="Georgia, \'Times New Roman\', serif" font-size="16">'
    )
    out.append('  <rect x="0" y="0" width="660" height="380" fill="#FFF"/>')
    out.append("  <defs>")
    out.append(
        '    <marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">'
    )
    out.append('      <path d="M0,0 L6,3 L0,6 Z" fill="#000"/>')
    out.append("    </marker>")
    out.append("  </defs>")
    # potential axis, with zero, the level and the depth of the well marked on it
    out.append(
        f'  <line x1="{axis_x}" y1="136" x2="{axis_x}" y2="46" stroke="#000" stroke-width="1.5" marker-end="url(#ar)"/>'
    )
    out.append(
        f'  <text x="{axis_x - 17}" y="56" text-anchor="end" font-style="italic">V</text>'
    )
    for label, y in (
        ("0", base),
        ("<tspan font-style='italic'>E</tspan>", level),
        (
            "<tspan font-style='italic'>V</tspan><tspan font-size='11' dy='4'>0</tspan>",
            top,
        ),
    ):
        out.append(
            f'  <line x1="{axis_x - 6}" y1="{y}" x2="{axis_x}" y2="{y}" stroke="#000" stroke-width="1.5"/>'
        )
        out.append(
            f'  <text x="{axis_x - 11}" y="{y + 5}" text-anchor="end">{label}</text>'
        )
    # the well: the walls at V0, the floor at zero between x = 0 and x = L
    out.append(
        f'  <path d="M{axis_x},{top} H{bx0} V{base} H{bx1} V{top} H{right}" fill="none" stroke="#000" stroke-width="2.5"/>'
    )
    out.append(
        f'  <line x1="{axis_x}" y1="{level}" x2="{right}" y2="{level}" stroke="#000" stroke-width="1" stroke-dasharray="6,4"/>'
    )
    # the well width, measured above it
    out.append(
        f'  <line x1="{bx0}" y1="{top}" x2="{bx0}" y2="54" stroke="#000" stroke-width="0.9"/>'
    )
    out.append(
        f'  <line x1="{bx1}" y1="{top}" x2="{bx1}" y2="54" stroke="#000" stroke-width="0.9"/>'
    )
    out.append(
        f'  <line x1="{bx0}" y1="48" x2="{bx1}" y2="48" stroke="#000" stroke-width="1" marker-start="url(#ar)" marker-end="url(#ar)"/>'
    )
    out.append(
        '  <text x="325" y="40" text-anchor="middle" font-style="italic">L</text>'
    )
    # the three regions, and the two walls the wave is matched at
    out.append('  <text x="165" y="176" text-anchor="middle">I</text>')
    out.append('  <text x="325" y="176" text-anchor="middle">II</text>')
    out.append('  <text x="500" y="176" text-anchor="middle">III</text>')
    for x, label in ((bx0, "0"), (bx1, "<tspan font-style='italic'>L</tspan>")):
        out.append(
            f'  <line x1="{x}" y1="{base}" x2="{x}" y2="208" stroke="#666" stroke-width="0.9" stroke-dasharray="5,4"/>'
        )
        out.append(
            f'  <text x="{x}" y="228" text-anchor="middle" font-size="15" xml:space="preserve"><tspan font-style="italic">x</tspan> = {label}</text>'
        )
    # the wave: decay in the left wall, oscillation inside, decay in the right wall
    out.append(
        f'  <line x1="{axis_x}" y1="{zero}" x2="{right + 8}" y2="{zero}" stroke="#666" stroke-width="0.9" marker-end="url(#ar)"/>'
    )
    out.append(
        f'  <text x="{right + 14}" y="{zero + 5}" font-style="italic">&#968;</text>'
    )
    for x in (bx0, bx1):
        out.append(
            f'  <line x1="{x}" y1="{zero - 6}" x2="{x}" y2="{zero + 6}" stroke="#000" stroke-width="1"/>'
        )
    out.append(
        f'  <polyline points="{" ".join(points)}" fill="none" stroke="#000" stroke-width="2.2"/>'
    )
    # the form of the wave in each region, under the column it belongs to
    out.append(
        '  <text x="165" y="344" text-anchor="middle" font-size="15" xml:space="preserve"><tspan font-style="italic">&#968;</tspan><tspan font-size="11" dy="3">I</tspan><tspan dy="-3"> = </tspan><tspan font-style="italic">Ae</tspan><tspan font-size="11" dy="-6" font-style="italic">&#945;x</tspan></text>'
    )
    out.append(
        '  <text x="325" y="344" text-anchor="middle" font-size="15" xml:space="preserve"><tspan font-style="italic">&#968;</tspan><tspan font-size="11" dy="3">II</tspan><tspan dy="-3"> = </tspan><tspan font-style="italic">Ce</tspan><tspan font-size="11" dy="-6" font-style="italic">ikx</tspan><tspan dy="6"> + </tspan><tspan font-style="italic">De</tspan><tspan font-size="11" dy="-6" font-style="italic">&#8722;ikx</tspan></text>'
    )
    out.append(
        '  <text x="500" y="344" text-anchor="middle" font-size="15" xml:space="preserve"><tspan font-style="italic">&#968;</tspan><tspan font-size="11" dy="3">III</tspan><tspan dy="-3"> = </tspan><tspan font-style="italic">Be</tspan><tspan font-size="11" dy="-6" font-style="italic">&#8722;&#945;x</tspan></text>'
    )
    out.append("</svg>")
    out.append("")
    return "\n".join(out)


def valley_of_stability_svg() -> str:
    """The band of stable nuclides in the N against Z plane, with each decay arrow."""
    return """<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 460" font-family="Georgia, 'Times New Roman', serif" font-size="16">
  <defs>
    <marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
      <path d="M0,0 L6,3 L0,6 Z" fill="#000"/>
    </marker>
  </defs>

  <!-- axes: Z across, N up -->
  <line x1="70" y1="380" x2="70" y2="50" stroke="#000" stroke-width="1.5" marker-end="url(#ar)"/>
  <line x1="70" y1="380" x2="560" y2="380" stroke="#000" stroke-width="1.5" marker-end="url(#ar)"/>
  <text x="42" y="46" font-style="italic">N</text>
  <text x="566" y="386" font-style="italic">Z</text>
  <text x="70" y="400" text-anchor="middle" font-size="14">0</text>

  <!-- the N = Z diagonal -->
  <line x1="70" y1="380" x2="521" y2="160" stroke="#000" stroke-width="0.8" stroke-dasharray="6,4"/>
  <text x="486" y="216" font-size="15"><tspan font-style="italic">N</tspan> = <tspan font-style="italic">Z</tspan></text>

  <!-- the valley of stability: a band, drawn as two flanks around the line of stability -->
  <path d="M70,380 L111,360 L152,340 L234,290 L316,240 L410,128 L410,150 L316,265 L234,320 L152,372 L135,380 L70,380 Z"
        fill="#000" fill-opacity="0.10" stroke="none"/>
  <path d="M70,380 L111,360 L152,340 L234,290 L316,240 L410,128" fill="none" stroke="#000" stroke-width="2.5"/>
  <text x="196" y="266" font-size="15" transform="rotate(-31 196 266)">line of stability</text>

  <!-- nothing beyond Z = 83 -->
  <line x1="410" y1="380" x2="410" y2="90" stroke="#000" stroke-width="0.8" stroke-dasharray="4,4"/>
  <text x="416" y="74" font-size="14">no stable nuclide beyond <tspan font-style="italic">Z</tspan> = 83</text>
  <circle cx="410" cy="128" r="4" fill="#000"/>
  <text x="404" y="112" text-anchor="end" font-size="14">209 Bi</text>

  <!-- beta-minus moves a neutron-rich nuclide down and right -->
  <line x1="350" y1="168" x2="392" y2="186" stroke="#000" stroke-width="1.5" marker-end="url(#ar)"/>
  <text x="348" y="158" font-size="15">&#946;&#8315;</text>

  <!-- positron emission and electron capture move a proton-rich nuclide up and left -->
  <line x1="300" y1="292" x2="258" y2="274" stroke="#000" stroke-width="1.5" marker-end="url(#ar)"/>
  <text x="306" y="306" font-size="15">&#946;&#8314;, EC</text>

  <!-- alpha decay drops both counts by two -->
  <line x1="486" y1="120" x2="446" y2="138" stroke="#000" stroke-width="1.5" marker-end="url(#ar)"/>
  <text x="492" y="130" font-size="15">&#945;</text>
  <text x="492" y="152" font-size="13"><tspan font-style="italic">Z</tspan> &#8722; 2, <tspan font-style="italic">N</tspan> &#8722; 2</text>

  <text x="70" y="436" font-size="14">Decays move a nuclide towards the line; the unstable ones fill the valley on either side</text>
</svg>
"""


def decay_curve_half_life_svg() -> str:
    """One decay curve with its half-lives and its mean lifetime marked."""
    halves = 4.2
    x0, per_half = 90.0, 110.0
    y0, per_unit = 80.0, 240.0
    points = []
    for k in range(61):
        t = halves * k / 60
        x = x0 + per_half * t
        y = y0 + per_unit * (1 - math.exp(-math.log(2) * t))
        points.append(f"{x:.1f},{y:.1f}")
    out = []
    out.append('<?xml version="1.0" encoding="UTF-8"?>')
    out.append(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 440" font-family="Georgia, \'Times New Roman\', serif" font-size="16">'
    )
    out.append("  <defs>")
    out.append(
        '    <marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">'
    )
    out.append('      <path d="M0,0 L6,3 L0,6 Z" fill="#000"/>')
    out.append("    </marker>")
    out.append("  </defs>")
    out.append(
        '  <line x1="90" y1="350" x2="90" y2="50" stroke="#000" stroke-width="1.5" marker-end="url(#ar)"/>'
    )
    out.append(
        '  <line x1="90" y1="350" x2="590" y2="350" stroke="#000" stroke-width="1.5" marker-end="url(#ar)"/>'
    )
    out.append('  <text x="66" y="44" font-style="italic">N</text>')
    out.append('  <text x="596" y="356" font-style="italic">t</text>')
    for j, label in enumerate(("N&#8320;", "N&#8320;/2", "N&#8320;/4")):
        y = y0 + per_unit * (1 - 0.5**j)
        out.append(
            f'  <line x1="84" y1="{y:.1f}" x2="88" y2="{y:.1f}" stroke="#000" stroke-width="1.5"/>'
        )
        out.append(
            f'  <text x="80" y="{y + 5:.1f}" text-anchor="end" font-size="15">{label}</text>'
        )
    for j, label in enumerate(("t&#189;", "2t&#189;", "3t&#189;")):
        x = x0 + per_half * (j + 1)
        y = y0 + per_unit * (1 - 0.5 ** (j + 1))
        out.append(
            f'  <line x1="{x:.1f}" y1="{y:.1f}" x2="{x:.1f}" y2="350" stroke="#000" stroke-width="0.8" stroke-dasharray="5,4"/>'
        )
        out.append(
            f'  <line x1="86" y1="{y:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="#000" stroke-width="0.8" stroke-dasharray="5,4"/>'
        )
        out.append(
            f'  <text x="{x:.1f}" y="370" text-anchor="middle" font-size="15">{label}</text>'
        )
    tau = x0 + per_half / math.log(2)
    tau_y = y0 + per_unit * (1 - math.exp(-1))
    out.append(
        f'  <line x1="{tau:.1f}" y1="{tau_y:.1f}" x2="{tau:.1f}" y2="350" stroke="#000" stroke-width="0.8" stroke-dasharray="2,3"/>'
    )
    out.append(
        f'  <line x1="86" y1="{tau_y:.1f}" x2="{tau:.1f}" y2="{tau_y:.1f}" stroke="#000" stroke-width="0.8" stroke-dasharray="2,3"/>'
    )
    out.append(f'  <circle cx="{tau:.1f}" cy="{tau_y:.1f}" r="3.5" fill="#000"/>')
    out.append(
        f'  <text x="{tau:.1f}" y="370" text-anchor="middle" font-size="15" font-style="italic">&#964;</text>'
    )
    out.append(
        f'  <polyline points="{" ".join(points)}" fill="none" stroke="#000" stroke-width="2.5"/>'
    )
    out.append(
        '  <text x="300" y="418" font-size="14">each half-life halves what is left; the mean lifetime &#964; is where N has fallen to N&#8320;/e</text>'
    )
    out.append("</svg>")
    out.append("")
    return "\n".join(out)


def standard_model_generations_svg() -> str:
    """The three generations of quarks and leptons, one row each."""
    out = []
    out.append('<?xml version="1.0" encoding="UTF-8"?>')
    out.append(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 400" font-family="Georgia, \'Times New Roman\', serif" font-size="16">'
    )
    out.append(
        '  <rect x="0" y="0" width="100%" height="100%" fill="#fff" stroke="none"/>'
    )
    out.append(
        '  <text x="320" y="34" text-anchor="middle" font-size="17">three generations of fundamental fermions</text>'
    )
    out.append("  <!-- the first generation, which holds all visible matter -->")
    out.append(
        '  <rect x="146" y="56" width="132" height="268" fill="#000" fill-opacity="0.07" stroke="none"/>'
    )
    for x, label in ((212, "I"), (344, "II"), (476, "III")):
        out.append(
            f'  <text x="{x}" y="78" text-anchor="middle" font-size="17" font-style="italic">{label}</text>'
        )
    cells = (
        ("u", "up", 0, 0, "+2e/3"),
        ("c", "charm", 1, 0, "+2e/3"),
        ("t", "top", 2, 0, "+2e/3"),
        ("d", "down", 0, 1, "&#8722;e/3"),
        ("s", "strange", 1, 1, "&#8722;e/3"),
        ("b", "bottom", 2, 1, "&#8722;e/3"),
        ('&#957;<tspan dy="5" font-size="12">e</tspan>', "neutrino", 0, 2, "0"),
        ('&#957;<tspan dy="5" font-size="12">&#956;</tspan>', "neutrino", 1, 2, "0"),
        ('&#957;<tspan dy="5" font-size="12">&#964;</tspan>', "neutrino", 2, 2, "0"),
        ("e", "electron", 0, 3, "&#8722;e"),
        ("&#956;", "muon", 1, 3, "&#8722;e"),
        ("&#964;", "tau", 2, 3, "&#8722;e"),
    )
    for symbol, name, col, row, charge in cells:
        x = 154 + col * 132
        y = 92 + row * 58 + (12 if row >= 2 else 0)
        out.append(
            f'  <rect x="{x}" y="{y}" width="124" height="48" rx="6" fill="#fff" stroke="#000" stroke-width="1.2"/>'
        )
        out.append(
            f'  <text x="{x + 24}" y="{y + 32}" font-size="20" font-style="italic">{symbol}</text>'
        )
        out.append(f'  <text x="{x + 58}" y="{y + 20}" font-size="13">{name}</text>')
        out.append(f'  <text x="{x + 58}" y="{y + 38}" font-size="13">{charge}</text>')
    out.append(
        '  <text x="66" y="146" text-anchor="middle" font-size="14" font-style="italic">quarks</text>'
    )
    out.append(
        '  <text x="66" y="290" text-anchor="middle" font-size="14" font-style="italic">leptons</text>'
    )
    out.append(
        '  <line x1="40" y1="368" x2="600" y2="368" stroke="#000" stroke-width="0.8"/>'
    )
    out.append(
        '  <text x="320" y="388" text-anchor="middle" font-size="14">each generation repeats the pattern: two quarks above, one charged lepton and its neutrino below</text>'
    )
    out.append("</svg>")
    out.append("")
    return "\n".join(out)


def quark_content_nucleon_svg() -> str:
    """The quark content of the proton and the neutron."""
    out = []
    out.append('<?xml version="1.0" encoding="UTF-8"?>')
    out.append(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 320" font-family="Georgia, \'Times New Roman\', serif" font-size="16">'
    )
    out.append(
        '  <rect x="0" y="0" width="100%" height="100%" fill="#fff" stroke="none"/>'
    )
    for base, title, quarks, total in (
        (40, "proton", (("u", "+2e/3"), ("u", "+2e/3"), ("d", "&#8722;e/3")), "+e"),
        (
            350,
            "neutron",
            (("u", "+2e/3"), ("d", "&#8722;e/3"), ("d", "&#8722;e/3")),
            "0",
        ),
    ):
        out.append(
            f'  <text x="{base + 125}" y="40" text-anchor="middle" font-size="18">{title}</text>'
        )
        out.append(
            f'  <circle cx="{base + 125}" cy="150" r="112" fill="none" stroke="#000" stroke-width="1.2" stroke-dasharray="6,4"/>'
        )
        positions = ((base + 125, 92), (base + 68, 194), (base + 182, 194))
        for (symbol, charge), (cx, cy) in zip(quarks, positions):
            out.append(
                f'  <circle cx="{cx}" cy="{cy}" r="34" fill="#fff" stroke="#000" stroke-width="1.5"/>'
            )
            out.append(
                f'  <text x="{cx}" y="{cy + 2}" text-anchor="middle" font-size="22" font-style="italic">{symbol}</text>'
            )
            out.append(
                f'  <text x="{cx}" y="{cy + 20}" text-anchor="middle" font-size="12">{charge}</text>'
            )
        out.append(
            f'  <text x="{base + 125}" y="292" text-anchor="middle" font-size="16">{" + ".join(q[1] for q in quarks)} = {total}</text>'
        )
    out.append(
        '  <line x1="320" y1="40" x2="320" y2="300" stroke="#000" stroke-width="0.6" stroke-dasharray="4,4"/>'
    )
    out.append("</svg>")
    out.append("")
    return "\n".join(out)


def zeeman_normal_triplet_svg() -> str:
    """The 2p level of hydrogen splitting into three in a field, and the three lines."""
    mlabel = (
        '<tspan baseline-shift="sub" font-size="10" font-style="italic">&#8467;</tspan>'
    )
    return """<svg xmlns="http://www.w3.org/2000/svg" width="880" height="460" viewBox="0 0 880 460">
  <rect x="0" y="0" width="880" height="460" fill="#FFF" stroke="none"/>
  <defs>
    <marker id="arrZ" markerWidth="9" markerHeight="7" refX="9" refY="3.5" orient="auto">
      <polygon points="0,0 9,3.5 0,7" fill="#000"/>
    </marker>
  </defs>

  <!-- field-free levels on the left, the field on the right -->
  <text x="95" y="40" text-anchor="middle" font-size="15"><tspan font-style="italic">B</tspan> = 0</text>
  <text x="270" y="40" text-anchor="middle" font-size="15"><tspan font-style="italic">B</tspan> &#62; 0</text>
  <line x1="60" y1="120" x2="130" y2="120" stroke="#000" stroke-width="2.5"/>
  <text x="52" y="126" text-anchor="end" font-size="15">2p</text>
  <line x1="60" y1="390" x2="130" y2="390" stroke="#000" stroke-width="2.5"/>
  <text x="52" y="396" text-anchor="end" font-size="15">1s</text>

  <!-- the 2p level fanning into its three projections, the 1s level staying put -->
  <g stroke="#000" stroke-width="1" stroke-dasharray="5,4">
    <line x1="130" y1="120" x2="160" y2="96"/>
    <line x1="130" y1="120" x2="160" y2="140"/>
    <line x1="130" y1="120" x2="160" y2="184"/>
    <line x1="130" y1="390" x2="160" y2="390"/>
  </g>

  <!-- the split 2p sublevels, each shorter than the one above it so the arrows clear them -->
  <line x1="160" y1="96" x2="400" y2="96" stroke="#000" stroke-width="2.5"/>
  <line x1="160" y1="140" x2="360" y2="140" stroke="#000" stroke-width="2.5"/>
  <line x1="160" y1="184" x2="320" y2="184" stroke="#000" stroke-width="2.5"/>
  <line x1="160" y1="390" x2="400" y2="390" stroke="#000" stroke-width="2.5"/>
  <g font-size="14">
    <text x="166" y="90">m@@ML@@ = +1</text>
    <text x="166" y="134">m@@ML@@ = 0</text>
    <text x="166" y="178">m@@ML@@ = &#8722;1</text>
    <text x="166" y="378">1s, m@@ML@@ = 0</text>
  </g>

  <!-- the three allowed transitions down to the 1s level -->
  <g stroke="#000" stroke-width="1.5" marker-end="url(#arrZ)">
    <line x1="390" y1="96" x2="390" y2="386"/>
    <line x1="350" y1="140" x2="350" y2="386"/>
    <line x1="310" y1="184" x2="310" y2="386"/>
  </g>

  <!-- the three lines the transitions produce -->
  <text x="695" y="60" text-anchor="middle" font-size="15">resulting lines</text>
  <g stroke="#000" stroke-width="2.5">
    <line x1="600" y1="190" x2="600" y2="296"/>
    <line x1="690" y1="190" x2="690" y2="296"/>
    <line x1="780" y1="190" x2="780" y2="296"/>
  </g>
  <g font-size="13" text-anchor="middle">
    <text x="600" y="182"><tspan font-style="italic">E</tspan> across <tspan font-style="italic">B</tspan></text>
    <text x="690" y="182"><tspan font-style="italic">E</tspan> along <tspan font-style="italic">B</tspan></text>
    <text x="780" y="182"><tspan font-style="italic">E</tspan> across <tspan font-style="italic">B</tspan></text>
  </g>
  <line x1="550" y1="300" x2="850" y2="300" stroke="#000" stroke-width="1.5" marker-end="url(#arrZ)"/>
  <text x="700" y="372" text-anchor="middle" font-size="14">photon frequency</text>
  <g text-anchor="middle">
    <g font-size="13">
      <text x="600" y="322">m@@ML@@ = &#8722;1</text>
      <text x="690" y="322">m@@ML@@ = 0</text>
      <text x="780" y="322">m@@ML@@ = +1</text>
    </g>
    <g font-size="12">
      <text x="600" y="346"><tspan font-style="italic">h</tspan><tspan font-style="italic">&#957;</tspan><tspan baseline-shift="sub" font-size="9">0</tspan> &#8722; &#956;<tspan baseline-shift="sub" font-size="9">B</tspan><tspan font-style="italic">B</tspan></text>
      <text x="690" y="346"><tspan font-style="italic">h</tspan><tspan font-style="italic">&#957;</tspan><tspan baseline-shift="sub" font-size="9">0</tspan></text>
      <text x="780" y="346"><tspan font-style="italic">h</tspan><tspan font-style="italic">&#957;</tspan><tspan baseline-shift="sub" font-size="9">0</tspan> + &#956;<tspan baseline-shift="sub" font-size="9">B</tspan><tspan font-style="italic">B</tspan></text>
    </g>
  </g>

  <text x="60" y="440" font-size="13">the level splitting is drawn wider than it is; neighbouring lines differ by &#956;@@SUB@@<tspan font-style="italic">B</tspan>/<tspan font-style="italic">h</tspan></text>
</svg>
""".replace("@@ML@@", mlabel).replace(
        "@@SUB@@", '<tspan baseline-shift="sub" font-size="10">B</tspan>'
    )


def stern_gerlach_apparatus_svg() -> str:
    """The Stern-Gerlach apparatus with every part named in words."""
    return """<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 440" font-family="Georgia, 'Times New Roman', serif" font-size="14">
  <defs>
    <marker id="arr" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
      <path d="M0,0 L6,3 L0,6 Z" fill="#000"/>
    </marker>
    <linearGradient id="band" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="0.5" stop-color="#555555"/>
      <stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
  </defs>

  <rect x="0" y="0" width="980" height="440" fill="#FFFFFF"/>

  <!-- the field between the wedged faces: the gap narrows from left to right -->
  <polygon points="300,170 620,190 620,270 300,290" fill="#DCE6F1"/>
  <text x="400" y="205" text-anchor="middle">field wedge</text>

  <!-- pole pieces, the upper marked N and the lower marked S -->
  <polygon points="300,110 620,110 620,190 300,170" fill="#E6E6E6" stroke="#000" stroke-width="1.5"/>
  <polygon points="300,290 620,270 620,350 300,350" fill="#E6E6E6" stroke="#000" stroke-width="1.5"/>
  <text x="450" y="158" text-anchor="middle" font-size="24">N</text>
  <text x="450" y="336" text-anchor="middle" font-size="24">S</text>
  <text x="440" y="95" text-anchor="middle">pole piece (N)</text>
  <text x="440" y="380" text-anchor="middle">pole piece (S)</text>

  <!-- the silver-atom oven and the aperture the atoms leave through -->
  <rect x="24" y="180" width="96" height="100" rx="6" ry="6" fill="#E6E6E6" stroke="#000" stroke-width="1.5"/>
  <rect x="112" y="223" width="10" height="14" fill="#000"/>
  <text x="68" y="166" text-anchor="middle">silver-atom oven</text>

  <!-- the spray leaving the aperture, narrowed to a beam by the collimator slits -->
  <line x1="122" y1="230" x2="156" y2="211" stroke="#999" stroke-width="1"/>
  <line x1="122" y1="230" x2="156" y2="249" stroke="#999" stroke-width="1"/>
  <g fill="#666" stroke="#000" stroke-width="1">
    <rect x="158" y="178" width="12" height="40"/>
    <rect x="158" y="242" width="12" height="40"/>
    <rect x="196" y="178" width="12" height="40"/>
    <rect x="196" y="242" width="12" height="40"/>
  </g>
  <text x="200" y="166" text-anchor="middle">collimator slits</text>

  <!-- the beam, one line through the field and two after it -->
  <line x1="122" y1="230" x2="620" y2="230" stroke="#000" stroke-width="2"/>
  <line x1="620" y1="230" x2="776" y2="180" stroke="#000" stroke-width="2"/>
  <line x1="620" y1="230" x2="776" y2="280" stroke="#000" stroke-width="2"/>

  <!-- the plate that caught the beam as two spots -->
  <rect x="762" y="100" width="28" height="270" fill="#E6E6E6" stroke="#000" stroke-width="1.5"/>
  <circle cx="776" cy="180" r="7" fill="#000"/>
  <circle cx="776" cy="280" r="7" fill="#000"/>
  <text x="776" y="88" text-anchor="middle">plate</text>
  <text x="840" y="230" text-anchor="middle">two spots</text>

  <!-- what a classical magnetic moment would leave: a continuous band -->
  <rect x="880" y="100" width="28" height="270" fill="#F2F2F2" stroke="#000" stroke-width="1.5"/>
  <rect x="886" y="150" width="16" height="160" fill="url(#band)"/>
  <text x="894" y="88" text-anchor="middle">classical prediction</text>
  <text x="894" y="392" text-anchor="middle">continuous band</text>

  <text x="40" y="428" font-size="13">the faces are wedged, so the field is stronger toward the narrow end of the gap and runs from N to S</text>
</svg>
"""


def compton_scattering_geometry_svg() -> str:
    """The Compton collision and the momentum triangle it leaves."""
    gamma = '<tspan baseline-shift="sub" font-size="10">&#947;</tspan>'
    electron = '<tspan baseline-shift="sub" font-size="10">e</tspan>'
    prime = "&#8242;"
    out = []
    out.append(
        '<svg xmlns="http://www.w3.org/2000/svg" width="760" height="420" viewBox="0 0 760 420">'
    )
    out.append(
        '  <rect x="0" y="0" width="760" height="420" fill="#FFF" stroke="none"/>'
    )
    out.append("  <defs>")
    out.append(
        '    <marker id="arrC" markerWidth="9" markerHeight="7" refX="9" refY="3.5" orient="auto">'
    )
    out.append('      <polygon points="0,0 9,3.5 0,7" fill="#000"/>')
    out.append("    </marker>")
    out.append("  </defs>")
    out.append(
        '  <text x="215" y="40" text-anchor="middle" font-size="15">the collision</text>'
    )
    out.append(
        '  <text x="600" y="40" text-anchor="middle" font-size="15">the momenta</text>'
    )
    # the incident photon, the target at rest, and the two outgoing directions
    out.append(
        '  <line x1="40" y1="250" x2="235" y2="250" stroke="#000" stroke-width="2" marker-end="url(#arrC)"/>'
    )
    out.append(
        '  <line x1="262" y1="250" x2="430" y2="250" stroke="#000" stroke-width="1" stroke-dasharray="7,5"/>'
    )
    out.append('  <circle cx="250" cy="250" r="8" fill="#000"/>')
    out.append(
        '  <line x1="258" y1="244" x2="422.6" y2="149" stroke="#000" stroke-width="2" marker-end="url(#arrC)"/>'
    )
    out.append(
        '  <line x1="256" y1="258" x2="316" y2="362" stroke="#000" stroke-width="2" marker-end="url(#arrC)"/>'
    )
    # theta between the incident direction and the scattered photon
    out.append(
        '  <path d="M 324 250 A 72 72 0 0 0 314.4 214" fill="none" stroke="#000" stroke-width="1"/>'
    )
    out.append(
        '  <text x="312" y="242" text-anchor="middle" font-size="15" font-style="italic">&#952;</text>'
    )
    out.append('  <text x="40" y="214" font-size="13">incident photon</text>')
    out.append(
        '  <text x="40" y="234" font-size="15"><tspan font-style="italic">&#955;</tspan>, '
        '<tspan font-style="italic">E</tspan>'
        + gamma
        + ', <tspan font-style="italic">p</tspan>'
        + gamma
        + "</text>"
    )
    out.append(
        '  <text x="238" y="226" text-anchor="end" font-size="13">electron at rest</text>'
    )
    out.append('  <text x="432" y="132" font-size="13">scattered photon</text>')
    out.append(
        '  <text x="432" y="152" font-size="15"><tspan font-style="italic">&#955;</tspan>'
        + prime
        + ", "
        '<tspan font-style="italic">E</tspan>'
        + gamma
        + prime
        + ', <tspan font-style="italic">p</tspan>'
        + gamma
        + prime
        + "</text>"
    )
    out.append(
        '  <text x="326" y="368" font-size="15">recoil electron, <tspan font-style="italic">p</tspan>'
        + electron
        + ', <tspan font-style="italic">E</tspan>'
        + electron
        + "</text>"
    )
    # the same three momenta closed into a triangle, theta between the two photon ones
    out.append(
        '  <line x1="500" y1="300" x2="700" y2="300" stroke="#000" stroke-width="2" marker-end="url(#arrC)"/>'
    )
    out.append(
        '  <line x1="500" y1="300" x2="656" y2="210" stroke="#000" stroke-width="2" marker-end="url(#arrC)"/>'
    )
    out.append(
        '  <line x1="656" y1="210" x2="695" y2="290" stroke="#000" stroke-width="2" marker-end="url(#arrC)"/>'
    )
    out.append(
        '  <path d="M 560 300 A 60 60 0 0 0 552 270" fill="none" stroke="#000" stroke-width="1"/>'
    )
    out.append(
        '  <text x="546" y="288" text-anchor="middle" font-size="15" font-style="italic">&#952;</text>'
    )
    out.append(
        '  <text x="590" y="322" text-anchor="middle" font-size="15"><tspan font-style="italic">p</tspan>'
        + gamma
        + "</text>"
    )
    out.append(
        '  <text x="568" y="232" text-anchor="middle" font-size="15"><tspan font-style="italic">p</tspan>'
        + gamma
        + prime
        + "</text>"
    )
    out.append(
        '  <text x="686" y="252" font-size="15"><tspan font-style="italic">p</tspan>'
        + electron
        + "</text>"
    )
    out.append(
        '  <text x="600" y="356" text-anchor="middle" font-size="15"><tspan font-style="italic">p</tspan>'
        + gamma
        + ' = <tspan font-style="italic">p</tspan>'
        + gamma
        + prime
        + ' + <tspan font-style="italic">p</tspan>'
        + electron
        + "</text>"
    )
    out.append(
        '  <text x="40" y="400" font-size="13">the scattered photon leaves at &#952; from the incident direction, so the cosine of that angle enters the momentum sum</text>'
    )
    out.append("</svg>")
    out.append("")
    return "\n".join(out)


def rbs_spectrum_svg() -> str:
    """A Rutherford backscattering spectrum of a gold film on a silicon substrate."""

    def x_of(energy: float) -> float:
        return 95.0 + (energy - 0.4) * 525.0 / 1.7

    def y_of(counts: float) -> float:
        return 350.0 - 1.2 * counts

    def silicon(energy: float) -> float:
        if energy > 1.13:
            return 0.0
        return 55.0 * (0.45 + 0.55 * (energy - 0.4) / 0.73)

    def gold(energy: float) -> float:
        return 190.0 * math.exp(-(((energy - 1.85) / 0.045) ** 2))

    samples = 700
    points = []
    for i in range(samples + 1):
        energy = 0.4 + 1.76 * i / samples
        points.append(
            f"{x_of(energy):.1f},{y_of(silicon(energy) + gold(energy) + 9.0):.1f}"
        )

    out = []
    out.append('<?xml version="1.0" encoding="UTF-8"?>')
    out.append(
        '<svg xmlns="http://www.w3.org/2000/svg" width="700" height="430" viewBox="0 0 700 430">'
    )
    out.append(
        '  <rect x="0" y="0" width="700" height="430" fill="#FFF" stroke="none"/>'
    )
    out.append("  <defs>")
    out.append(
        '    <marker id="arrR" markerWidth="9" markerHeight="7" refX="9" refY="3.5" orient="auto">'
    )
    out.append('      <polygon points="0,0 9,3.5 0,7" fill="#000"/>')
    out.append("    </marker>")
    out.append("  </defs>")
    out.append(
        '  <line x1="90" y1="350" x2="90" y2="70" stroke="#000" stroke-width="1.5" marker-end="url(#arrR)"/>'
    )
    out.append(
        '  <line x1="90" y1="350" x2="640" y2="350" stroke="#000" stroke-width="1.5" marker-end="url(#arrR)"/>'
    )
    out.append(
        '  <text x="62" y="196" text-anchor="middle" font-size="14" transform="rotate(-90 62 196)">counts per channel</text>'
    )
    out.append(
        '  <text x="365" y="414" text-anchor="middle" font-size="14">backscattered alpha energy (MeV)</text>'
    )
    for energy, label in ((0.5, "0.5"), (1.0, "1.0"), (1.5, "1.5"), (2.0, "2.0")):
        x = x_of(energy)
        out.append(
            f'  <line x1="{x:.1f}" y1="350" x2="{x:.1f}" y2="356" stroke="#000" stroke-width="1.5"/>'
        )
        out.append(
            f'  <text x="{x:.1f}" y="372" text-anchor="middle" font-size="14">{label}</text>'
        )
    out.append(
        f'  <polyline points="{" ".join(points)}" fill="none" stroke="#000" stroke-width="2"/>'
    )
    out.append(
        '  <line x1="542.8" y1="350" x2="542.8" y2="122" stroke="#000" stroke-width="0.8" stroke-dasharray="5,4"/>'
    )
    out.append(
        '  <text x="518" y="92" text-anchor="end" font-size="13">gold film at the surface</text>'
    )
    out.append(
        '  <text x="518" y="110" text-anchor="end" font-size="13"><tspan font-style="italic">K</tspan><tspan font-style="italic">E</tspan>'
        '<tspan baseline-shift="sub" font-size="10">0</tspan> = 1.85 MeV</text>'
    )
    out.append(
        '  <line x1="320.4" y1="350" x2="320.4" y2="284" stroke="#000" stroke-width="0.8" stroke-dasharray="5,4"/>'
    )
    out.append(
        '  <text x="312" y="248" text-anchor="end" font-size="13">silicon substrate at the surface</text>'
    )
    out.append(
        '  <text x="312" y="266" text-anchor="end" font-size="13"><tspan font-style="italic">K</tspan><tspan font-style="italic">E</tspan>'
        '<tspan baseline-shift="sub" font-size="10">0</tspan> = 1.13 MeV</text>'
    )
    out.append(
        '  <line x1="320" y1="390" x2="200" y2="390" stroke="#000" stroke-width="1" marker-end="url(#arrR)"/>'
    )
    out.append('  <text x="330" y="395" font-size="13">deeper into the sample</text>')
    out.append("</svg>")
    out.append("")
    return "\n".join(out)


def wien_displacement_curves_svg() -> str:
    """The black-body spectrum at 1800 K and at half that temperature, peaks marked."""
    planck = 6.62607015e-34
    light = 2.99792458e8
    boltzmann = 1.380649e-23
    x_left, x_right = 110.0, 620.0
    y_base, y_top = 380.0, 70.0
    lambda_span = 12.0
    floor = 1e3
    decades = 3.0

    def x_of(lambda_um: float) -> float:
        return x_left + (x_right - x_left) * lambda_um / lambda_span

    def y_of(value: float) -> float:
        decades_above_floor = math.log10(value) - math.log10(floor)
        return y_base - decades_above_floor * (y_base - y_top) / decades

    def spectral_exitance(lambda_um: float, temperature: float) -> float:
        wavelength = lambda_um * 1e-6
        exponent = planck * light / (wavelength * boltzmann * temperature)
        radiance = 2 * planck * light**2 / wavelength**5 / math.expm1(exponent)
        return math.pi * radiance / 1e6

    out = []
    out.append('<?xml version="1.0" encoding="UTF-8"?>')
    out.append(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 486" '
        'font-family="Georgia, \'Times New Roman\', serif" font-size="16">'
    )
    out.append(
        '  <rect x="0" y="0" width="660" height="486" fill="#FFF" stroke="none"/>'
    )
    out.append("  <defs>")
    out.append(
        '    <marker id="wa" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">'
    )
    out.append('      <path d="M0,0 L6,3 L0,6 Z" fill="#000"/>')
    out.append("    </marker>")
    out.append("  </defs>")
    for value, exponent in ((1e3, "3"), (1e4, "4"), (1e5, "5"), (1e6, "6")):
        y = y_of(value)
        out.append(
            f'  <line x1="{x_left:.1f}" y1="{y:.1f}" x2="{x_right:.1f}" y2="{y:.1f}" '
            'stroke="#CCC" stroke-width="1"/>'
        )
        out.append(
            f'  <text x="{x_left - 10:.1f}" y="{y + 5:.1f}" text-anchor="end" font-size="14">10'
            f'<tspan baseline-shift="super" font-size="10">{exponent}</tspan></text>'
        )
    out.append(
        f'  <line x1="{x_left:.1f}" y1="{y_base:.1f}" x2="{x_right + 16:.1f}" y2="{y_base:.1f}" '
        'stroke="#000" stroke-width="1.5" marker-end="url(#wa)"/>'
    )
    out.append(
        f'  <line x1="{x_left:.1f}" y1="{y_base:.1f}" x2="{x_left:.1f}" y2="{y_top - 14:.1f}" '
        'stroke="#000" stroke-width="1.5" marker-end="url(#wa)"/>'
    )
    out.append(
        f'  <text x="{(x_left + x_right) / 2:.1f}" y="456" text-anchor="middle" font-size="16">wavelength (&#956;m)</text>'
    )
    out.append(
        '  <text x="58" y="225" text-anchor="middle" font-size="16" transform="rotate(-90 58 225)">'
        'I<tspan baseline-shift="sub" font-size="10">&#955;</tspan>'
        ' (W m<tspan baseline-shift="super" font-size="10">&#8722;2</tspan>'
        ' &#956;m<tspan baseline-shift="super" font-size="10">&#8722;1</tspan>)</text>'
    )
    for lambda_um in (0, 4, 8, 12):
        x = x_of(lambda_um)
        out.append(
            f'  <line x1="{x:.1f}" y1="{y_base:.1f}" x2="{x:.1f}" y2="{y_base + 6:.1f}" '
            'stroke="#000" stroke-width="1.5"/>'
        )
        out.append(
            f'  <text x="{x:.1f}" y="{y_base + 22:.1f}" text-anchor="middle" font-size="15">{lambda_um}</text>'
        )
    for temperature, dash in ((1800.0, ""), (900.0, ' stroke-dasharray="7,5"')):
        segment: list[str] = []
        segments: list[str] = []
        for i in range(1201):
            lambda_um = 0.05 + (lambda_span - 0.05) * i / 1200
            value = spectral_exitance(lambda_um, temperature)
            if value < floor:
                if segment:
                    segments.append(" ".join(segment))
                    segment = []
                continue
            segment.append(f"{x_of(lambda_um):.1f},{y_of(value):.1f}")
        if segment:
            segments.append(" ".join(segment))
        for points in segments:
            out.append(
                f'  <polyline points="{points}" fill="none" stroke="#000" stroke-width="2.2"{dash}/>'
            )
    for temperature in (1800.0, 900.0):
        lambda_peak = 2897.771955 / temperature
        value = spectral_exitance(lambda_peak, temperature)
        x, y = x_of(lambda_peak), y_of(value)
        out.append(
            f'  <line x1="{x:.1f}" y1="{y_base:.1f}" x2="{x:.1f}" y2="{y:.1f}" '
            'stroke="#000" stroke-width="1" stroke-dasharray="3,4"/>'
        )
        out.append(
            f'  <line x1="{x:.1f}" y1="{y_base:.1f}" x2="{x:.1f}" y2="{y_base + 6:.1f}" '
            'stroke="#000" stroke-width="1.5"/>'
        )
        out.append(
            f'  <text x="{x:.1f}" y="{y_base + 40:.1f}" text-anchor="middle" font-size="14">'
            f"{lambda_peak:.1f} &#956;m</text>"
        )
        out.append(
            f'  <text x="{x + 10:.1f}" y="{y - 12:.1f}" font-size="15">{temperature:.0f} K</text>'
        )
    out.append(
        '  <text x="330" y="478" text-anchor="middle" font-size="14">'
        "halving the temperature doubles the peak wavelength and cuts the peak height to 1/32</text>"
    )
    out.append("</svg>")
    out.append("")
    return "\n".join(out)


def pet_coincidence_geometry_svg() -> str:
    """The detector ring, one annihilation point, and one line per photon pair."""
    cx, cy = 300.0, 240.0
    r_out, r_in = 168.0, 138.0
    sx, sy = 40.0, 28.0  # the annihilation point, off centre inside the patient
    reach = math.hypot(sx, sy)

    def hits(angle_deg: float) -> list[tuple[float, float]]:
        """Where the chord through the source at that angle meets the detectors."""
        ux, uy = math.cos(math.radians(angle_deg)), math.sin(math.radians(angle_deg))
        along = sx * ux + sy * uy
        offset = math.sqrt(along * along - (reach * reach - r_in * r_in))
        return [
            (
                cx + sx + (-along + sign * offset) * ux,
                cy + sy + (-along + sign * offset) * uy,
            )
            for sign in (-1.0, 1.0)
        ]

    out: list[str] = []
    out.append('<?xml version="1.0" encoding="UTF-8"?>')
    out.append(
        '<svg xmlns="http://www.w3.org/2000/svg" width="760" height="470" viewBox="0 0 760 470"'
        ' font-family="Georgia, \'Times New Roman\', serif" font-size="15">'
    )
    out.append(
        '  <rect x="0" y="0" width="760" height="470" fill="#FFF" stroke="none"/>'
    )
    out.append("  <defs>")
    out.append(
        '    <marker id="arrP" markerWidth="9" markerHeight="7" refX="9" refY="3.5" orient="auto">'
    )
    out.append('      <polygon points="0,0 9,3.5 0,7" fill="#000"/>')
    out.append("    </marker>")
    out.append("  </defs>")
    out.append(
        f'  <circle cx="{cx}" cy="{cy}" r="104" fill="#F4F4F4" stroke="#AAA" stroke-width="1"/>'
    )
    out.append(
        f'  <circle cx="{cx}" cy="{cy}" r="{r_out}" fill="none" stroke="#000" stroke-width="1.4"/>'
    )
    out.append(
        f'  <circle cx="{cx}" cy="{cy}" r="{r_in}" fill="none" stroke="#000" stroke-width="1.4"/>'
    )
    for k in range(24):
        phi = math.radians(k * 15)
        out.append(
            f'  <line x1="{cx + r_in * math.cos(phi):.1f}" y1="{cy + r_in * math.sin(phi):.1f}"'
            f' x2="{cx + r_out * math.cos(phi):.1f}" y2="{cy + r_out * math.sin(phi):.1f}"'
            ' stroke="#000" stroke-width="0.8"/>'
        )
    for angle in (18.0, 104.0, 158.0):
        for point in hits(angle):
            out.append(
                f'  <line x1="{cx + sx:.1f}" y1="{cy + sy:.1f}" x2="{point[0]:.1f}"'
                f' y2="{point[1]:.1f}" stroke="#000" stroke-width="1.6" marker-end="url(#arrP)"/>'
            )
    out.append(f'  <circle cx="{cx + sx:.1f}" cy="{cy + sy:.1f}" r="5" fill="#000"/>')
    out.append(f'  <text x="{cx}" y="44" text-anchor="middle">detector ring</text>')
    out.append(f'  <text x="{cx - 52}" y="188" font-size="14">patient</text>')
    out.append(
        f'  <line x1="452" y1="374" x2="{cx + sx + 9:.1f}" y2="{cy + sy + 9:.1f}"'
        ' stroke="#000" stroke-width="0.9" stroke-dasharray="3,3"/>'
    )
    out.append('  <text x="458" y="378">annihilation point</text>')
    out.append(
        '  <text x="380" y="448" text-anchor="middle" font-size="13">'
        "each detected pair gives one line through its annihilation, and the lines from many pairs cross where the tracer is</text>"
    )
    out.append("</svg>")
    out.append("")
    return "\n".join(out)


def atomic_force_microscope_detection_svg() -> str:
    """The atomic force microscope's optical lever, with the parts named."""

    def unit(vx: float, vy: float) -> tuple[float, float]:
        """Return the direction of the vector, scaled to length one."""
        length = math.hypot(vx, vy)
        return vx / length, vy / length

    def reflect(dx: float, dy: float, nx: float, ny: float) -> tuple[float, float]:
        """Return the direction of a ray mirrored about the surface normal."""
        dot = dx * nx + dy * ny
        return dx - 2 * dot * nx, dy - 2 * dot * ny

    mount = (210.0, 325.0)  # the fixed end of the cantilever's top surface
    free_end = 574.0
    hit = (510.0, 325.0)  # where the laser beam meets the cantilever's back
    aperture = (720.0, 228.0)  # the laser's output
    face_x = 300.0  # the photodiode face stands on this vertical line
    tilt = math.radians(1.5)  # how far the bent cantilever tilts

    dx, dy = unit(hit[0] - aperture[0], mount[1] - aperture[1])
    rx, ry = reflect(dx, dy, 0.0, -1.0)
    span = (face_x - hit[0]) / rx
    centre = (face_x, mount[1] + span * ry)
    along = (-ry, rx)  # up the face, from its lower end to its upper end
    top = (centre[0] + 55 * along[0], centre[1] + 55 * along[1])
    bottom = (centre[0] - 55 * along[0], centre[1] - 55 * along[1])
    behind = 46.0
    top_back = (top[0] + behind * rx, top[1] + behind * ry)
    bottom_back = (bottom[0] + behind * rx, bottom[1] + behind * ry)
    centre_back = (centre[0] + behind * rx, centre[1] + behind * ry)

    slope = -math.tan(tilt)
    rise = free_end - mount[0]
    reach = (mount[1] + slope * aperture[0] - slope * mount[0] - aperture[1]) / (
        dy - slope * dx
    )
    bent_hit = (aperture[0] + reach * dx, aperture[1] + reach * dy)
    reflected = reflect(dx, dy, math.sin(tilt), -math.cos(tilt))
    # where the turned beam meets the face, whose plane the rest beam crosses at C
    back = ((centre[0] - bent_hit[0]) * rx + (centre[1] - bent_hit[1]) * ry) / (
        reflected[0] * rx + reflected[1] * ry
    )
    bent_spot = (bent_hit[0] + back * reflected[0], bent_hit[1] + back * reflected[1])
    # the two marks that stand for the spot sit just inside the plate's face
    inset = 11.0
    spot = (centre[0] + inset * rx, centre[1] + inset * ry)
    bent_mark = (bent_spot[0] + inset * rx, bent_spot[1] + inset * ry)

    out: list[str] = []
    out.append('<?xml version="1.0" encoding="UTF-8"?>')
    out.append(
        '<svg xmlns="http://www.w3.org/2000/svg" width="900" height="404" viewBox="0 120 900 404"'
        ' font-family="Georgia, \'Times New Roman\', serif" font-size="15">'
    )
    out.append(
        '  <rect x="0" y="0" width="900" height="540" fill="#FFF" stroke="none"/>'
    )
    out.append("  <defs>")
    out.append(
        '    <marker id="arrB" markerWidth="9" markerHeight="7" refX="9" refY="3.5" orient="auto">'
    )
    out.append('      <polygon points="0,0 9,3.5 0,7" fill="#000"/>')
    out.append("    </marker>")
    out.append("  </defs>")

    # bench, fixed support, cantilever, tip, sample, scanner
    out.append(
        '  <line x1="140" y1="450" x2="860" y2="450" stroke="#000" stroke-width="3"/>'
    )
    out.append(
        '  <rect x="168" y="298" width="44" height="152" fill="#E6E6E6" stroke="#000" stroke-width="1.5"/>'
    )
    out.append('  <text x="162" y="318" text-anchor="end">fixed support</text>')
    out.append(
        '  <rect x="210" y="325" width="364" height="6" fill="#C9D6E8" stroke="#000" stroke-width="1.2"/>'
    )
    out.append(
        '  <polygon points="548,331 572,331 560,354" fill="#C9D6E8" stroke="#000" stroke-width="1.2"/>'
    )
    out.append('  <text x="586" y="346">tip</text>')
    out.append(
        '  <rect x="340" y="368" width="380" height="26" fill="#E6E6E6" stroke="#000" stroke-width="1.5"/>'
    )
    out.append('  <text x="735" y="388">sample</text>')
    out.append(
        '  <rect x="400" y="394" width="160" height="56" fill="#E6E6E6" stroke="#000" stroke-width="1.5"/>'
    )
    out.append(
        '  <line x1="430" y1="408" x2="430" y2="440" stroke="#000" stroke-width="1.4"'
        ' marker-start="url(#arrB)" marker-end="url(#arrB)"/>'
    )
    out.append(
        '  <text x="500" y="436" text-anchor="middle" font-size="14">z scanner</text>'
    )

    # the laser and the beam onto the back of the cantilever
    out.append(
        '  <rect x="720" y="214" width="120" height="32" rx="4" ry="4" fill="#F2E2B8" stroke="#000" stroke-width="1.5"/>'
    )
    out.append('  <text x="780" y="204" text-anchor="middle">laser</text>')
    out.append(
        f'  <line x1="720" y1="228" x2="{hit[0]:.1f}" y2="{hit[1]:.1f}"'
        ' stroke="#000" stroke-width="1.8" marker-end="url(#arrB)"/>'
    )

    # the two segments of the photodiode face, split along the beam direction
    out.append(
        f'  <polygon points="{top_back[0]:.1f},{top_back[1]:.1f} {top[0]:.1f},{top[1]:.1f}'
        f' {centre[0]:.1f},{centre[1]:.1f} {centre_back[0]:.1f},{centre_back[1]:.1f}"'
        ' fill="#FFFFFF" stroke="#000" stroke-width="1.5"/>'
    )
    out.append(
        f'  <polygon points="{centre_back[0]:.1f},{centre_back[1]:.1f} {centre[0]:.1f},{centre[1]:.1f}'
        f' {bottom[0]:.1f},{bottom[1]:.1f} {bottom_back[0]:.1f},{bottom_back[1]:.1f}"'
        ' fill="#D9D9D9" stroke="#000" stroke-width="1.5"/>'
    )
    out.append(
        f'  <line x1="{centre[0]:.1f}" y1="{centre[1]:.1f}" x2="{centre_back[0]:.1f}"'
        f' y2="{centre_back[1]:.1f}" stroke="#000" stroke-width="1.6"/>'
    )

    # the bent cantilever and the beam it turns, both dashed, with the spot they give
    out.append(
        f'  <line x1="210" y1="325" x2="{free_end:.1f}" y2="{mount[1] + slope * rise:.1f}"'
        ' stroke="#000" stroke-width="1.4" stroke-dasharray="7,5"/>'
    )
    stop = 8.0
    out.append(
        f'  <line x1="{bent_hit[0]:.1f}" y1="{bent_hit[1]:.1f}"'
        f' x2="{bent_mark[0] + stop * reflected[0]:.1f}" y2="{bent_mark[1] + stop * reflected[1]:.1f}"'
        ' stroke="#000" stroke-width="1.4" stroke-dasharray="7,5"/>'
    )
    out.append(
        f'  <circle cx="{bent_mark[0]:.1f}" cy="{bent_mark[1]:.1f}" r="5.5"'
        ' fill="#FFF" stroke="#000" stroke-width="1.8"/>'
    )

    # the beam on its way back, ending in the spot it leaves on the divider
    out.append(
        f'  <line x1="{hit[0]:.1f}" y1="{hit[1]:.1f}" x2="{spot[0]:.1f}" y2="{spot[1]:.1f}"'
        ' stroke="#000" stroke-width="1.8"/>'
    )
    out.append(f'  <circle cx="{spot[0]:.1f}" cy="{spot[1]:.1f}" r="4.5" fill="#000"/>')
    out.append(
        '  <text x="300" y="140" text-anchor="middle">position-sensitive detector</text>'
    )

    out.append('  <text x="275" y="354" text-anchor="middle">cantilever</text>')
    out.append(
        '  <text x="450" y="494" text-anchor="middle" font-size="13">'
        "a cantilever tilted by one angle turns the reflected beam by twice that angle, so the spot leaves the divider</text>"
    )
    out.append(
        '  <text x="450" y="512" text-anchor="middle" font-size="13">'
        "the bend is drawn far larger than it is on a working microscope</text>"
    )
    out.append("</svg>")
    out.append("")
    return "\n".join(out)


def single_slit_broadening_svg() -> str:
    """The beam through a slit of width a, the band it spreads to, and the angles."""
    axis_y, x_slit, x_screen = 236.0, 250.0, 640.0
    half_a, half_band = 18.0, 130.0
    out = []
    out.append('<?xml version="1.0" encoding="UTF-8"?>')
    out.append(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 480" '
        'font-family="Georgia, \'Times New Roman\', serif" font-size="16">'
    )
    out.append('  <rect x="0" y="0" width="780" height="480" fill="#FFF"/>')
    out.append("  <defs>")
    out.append(
        '    <marker id="ss" markerWidth="9" markerHeight="8" refX="7" refY="3.2" orient="auto">'
    )
    out.append('      <path d="M0,0 L7,3.2 L0,6.4 Z" fill="#000"/>')
    out.append("    </marker>")
    out.append("  </defs>")

    # the diffracted beam, shaded between its two edges
    out.append(
        f'  <polygon points="{x_slit},{axis_y - half_a} {x_slit},{axis_y + half_a}'
        f' {x_screen},{axis_y + half_band} {x_screen},{axis_y - half_band}"'
        ' fill="#EDEDED" stroke="none"/>'
    )
    # the incident beam: plane wavefronts and the direction they travel
    for x in (60, 90, 120, 150):
        out.append(
            f'  <line x1="{x}" y1="{axis_y - 118}" x2="{x}" y2="{axis_y + 118}"'
            ' stroke="#000" stroke-width="1.6"/>'
        )
    out.append(
        f'  <line x1="44" y1="{axis_y}" x2="{x_slit - 46}" y2="{axis_y}"'
        ' stroke="#000" stroke-width="2" marker-end="url(#ss)"/>'
    )
    out.append('  <text x="105" y="382" text-anchor="middle">electrons</text>')
    # the wall that holds the slit, in two blocks
    for y0, y1 in ((70.0, axis_y - half_a), (axis_y + half_a, 402.0)):
        out.append(
            f'  <rect x="{x_slit - 6}" y="{y0}" width="12" height="{y1 - y0}"'
            ' fill="#D9D9D9" stroke="#000" stroke-width="1.2"/>'
        )
    # the slit width, measured on the incident side of the wall
    out.append(
        f'  <line x1="{x_slit - 24}" y1="{axis_y - half_a}" x2="{x_slit - 24}" y2="{axis_y + half_a}"'
        ' stroke="#000" stroke-width="1.1" marker-start="url(#ss)" marker-end="url(#ss)"/>'
    )
    out.append(
        f'  <text x="{x_slit - 24}" y="{axis_y - half_a - 12}" text-anchor="middle"'
        ' font-style="italic">a</text>'
    )
    # the axis and the two rays to the edges of the band
    out.append(
        f'  <line x1="{x_slit}" y1="{axis_y}" x2="{x_screen}" y2="{axis_y}"'
        ' stroke="#000" stroke-width="1" stroke-dasharray="7,5"/>'
    )
    for sign in (-1.0, 1.0):
        out.append(
            f'  <line x1="{x_slit}" y1="{axis_y}" x2="{x_screen}" y2="{axis_y + sign * half_band}"'
            ' stroke="#000" stroke-width="1.8"/>'
        )
    # the diffraction angle, between the axis and the upper ray
    angle = math.atan2(half_band, x_screen - x_slit)
    radius = 96.0
    arc_end = (x_slit + radius * math.cos(angle), axis_y - radius * math.sin(angle))
    out.append(
        f'  <path d="M{x_slit + radius},{axis_y} A{radius},{radius} 0 0 0'
        f' {arc_end[0]:.1f},{arc_end[1]:.1f}" fill="none" stroke="#000" stroke-width="1.2"/>'
    )
    out.append(
        f'  <text x="{x_slit + 112 * math.cos(angle / 2):.1f}"'
        f' y="{axis_y - 112 * math.sin(angle / 2) + 6:.1f}"'
        ' text-anchor="middle" font-style="italic">&#952;</text>'
    )
    # the screen
    out.append(
        f'  <rect x="{x_screen - 6}" y="70" width="12" height="332"'
        ' fill="#D9D9D9" stroke="#000" stroke-width="1.2"/>'
    )
    out.append(f'  <text x="{x_screen + 16}" y="92">screen</text>')
    # the width of the band on the screen
    out.append(
        f'  <line x1="{x_screen - 40}" y1="{axis_y - half_band}"'
        f' x2="{x_screen - 40}" y2="{axis_y + half_band}"'
        ' stroke="#000" stroke-width="1.1" marker-start="url(#ss)" marker-end="url(#ss)"/>'
    )
    out.append(
        f'  <text x="{x_screen - 50}" y="{axis_y - 12}" text-anchor="end"'
        ' stroke="#FFF" stroke-width="3.5" paint-order="stroke" font-size="17">'
        '&#916;<tspan font-style="italic">y</tspan></text>'
    )
    # the slit-to-screen distance
    for x in (x_slit, x_screen):
        out.append(
            f'  <line x1="{x}" y1="402" x2="{x}" y2="446" stroke="#666" stroke-width="0.9" stroke-dasharray="5,4"/>'
        )
    out.append(
        f'  <line x1="{x_slit}" y1="440" x2="{x_screen}" y2="440"'
        ' stroke="#000" stroke-width="1.1" marker-start="url(#ss)" marker-end="url(#ss)"/>'
    )
    out.append(
        '  <text x="445" y="432" text-anchor="middle" font-style="italic">L</text>'
    )
    out.append(
        '  <text x="390" y="468" text-anchor="middle" font-size="14">'
        'a narrower slit widens the band: &#952; &#8776; &#955;/<tspan font-style="italic">a</tspan>,'
        ' so &#916;<tspan font-style="italic">y</tspan> &#8776; &#955;<tspan font-style="italic">L</tspan>/<tspan font-style="italic">a</tspan></text>'
    )
    out.append("</svg>")
    out.append("")
    return "\n".join(out)


def photoemission_levels_svg() -> str:
    """The levels a photoemission spectrum reads, and the peak each one gives."""
    ebind = 'E<tspan baseline-shift="sub" font-size="11">b</tspan>'
    return """<svg xmlns="http://www.w3.org/2000/svg" width="940" height="560" viewBox="0 0 940 560" font-family="Georgia, 'Times New Roman', serif" font-size="14">
  <rect x="0" y="0" width="940" height="560" fill="#FFF" stroke="none"/>
  <defs>
    <marker id="arrP" markerWidth="9" markerHeight="7" refX="9" refY="3.5" orient="auto">
      <polygon points="0,0 9,3.5 0,7" fill="#000"/>
    </marker>
    <marker id="arrPS" markerWidth="9" markerHeight="7" refX="1" refY="3.5" orient="auto">
      <polygon points="9,0 0,3.5 9,7" fill="#000"/>
    </marker>
  </defs>

  <!-- the levels of the solid, from the vacuum level down to the core levels -->
  <line x1="180" y1="110" x2="430" y2="110" stroke="#000" stroke-width="1.2" stroke-dasharray="8,5"/>
  <line x1="180" y1="170" x2="430" y2="170" stroke="#000" stroke-width="2"/>
  <rect x="180" y="200" width="150" height="52" fill="#E9E9E9" stroke="#000" stroke-width="1.2"/>
  <g fill="#000">
    <circle cx="192" cy="226" r="4"/>
    <circle cx="208" cy="214" r="4"/>
    <circle cx="208" cy="238" r="4"/>
  </g>
  <line x1="180" y1="330" x2="430" y2="330" stroke="#000" stroke-width="2.5"/>
  <line x1="180" y1="410" x2="430" y2="410" stroke="#000" stroke-width="2.5"/>
  <g fill="#000">
    <circle cx="250" cy="330" r="5"/>
    <circle cx="320" cy="330" r="5"/>
    <circle cx="415" cy="330" r="5"/>
    <circle cx="250" cy="410" r="5"/>
    <circle cx="320" cy="410" r="5"/>
  </g>
  <g font-size="13" text-anchor="end">
    <text x="172" y="114">vacuum level</text>
    <text x="172" y="174">Fermi level</text>
    <text x="172" y="335">core level</text>
    <text x="172" y="415">core level</text>
  </g>
  <text x="222" y="232" font-size="13">valence band</text>

  <!-- the photon in, freeing one of the core electrons -->
  <line x1="96" y1="250" x2="196" y2="324" stroke="#000" stroke-width="1.5" marker-end="url(#arrP)"/>
  <text x="62" y="242" font-size="15"><tspan font-style="italic">hf</tspan></text>

  <!-- the electron out, carrying the kinetic energy that gets measured -->
  <line x1="426" y1="316" x2="500" y2="70" stroke="#000" stroke-width="1.5" marker-end="url(#arrP)"/>
  <text x="508" y="64" font-size="15"><tspan font-style="italic">K</tspan></text>

  <!-- the binding energy of that level, measured down from the Fermi level -->
  <line x1="380" y1="173" x2="380" y2="327" stroke="#000" stroke-width="1.1" marker-start="url(#arrPS)" marker-end="url(#arrP)"/>
  <text x="390" y="254" font-size="16">@@EB@@</text>

  <!-- the spectrum: one peak per level, at the depth that level sits -->
  <line x1="610" y1="110" x2="610" y2="470" stroke="#000" stroke-width="1.2"/>
  <line x1="610" y1="96" x2="870" y2="96" stroke="#000" stroke-width="1.2" marker-end="url(#arrP)"/>
  <text x="740" y="86" text-anchor="middle" font-size="14">counts</text>
  <g fill="#D9D9D9" stroke="#000" stroke-width="1.1">
    <path d="M 610 196 C 652 196, 684 226, 610 256 Z"/>
    <path d="M 610 312 C 686 312, 736 330, 610 348 Z"/>
    <path d="M 610 392 C 676 392, 718 410, 610 428 Z"/>
  </g>
  <line x1="610" y1="470" x2="610" y2="500" stroke="#000" stroke-width="1.2" marker-end="url(#arrP)"/>
  <text x="622" y="496" font-size="14">binding energy</text>

  <!-- each level picks out the peak at its own depth -->
  <g stroke="#888" stroke-width="1" stroke-dasharray="5,4">
    <line x1="528" y1="226" x2="610" y2="226"/>
    <line x1="528" y1="330" x2="610" y2="330"/>
    <line x1="528" y1="410" x2="610" y2="410"/>
  </g>
</svg>
""".replace("@@EB@@", ebind)


def pyrometer_readings_svg() -> str:
    """One spectrum, and the three parts of it a pyrometer can read."""
    planck = 6.62607015e-34
    light = 2.99792458e8
    boltzmann = 1.380649e-23
    x_left, x_right = 110.0, 600.0
    y_base, y_top = 380.0, 80.0
    lambda_span = 8.0
    temperature = 1000.0
    reading_lambda = 4.0

    def spectral_exitance(lambda_um: float, kelvin: float) -> float:
        wavelength = lambda_um * 1e-6
        exponent = planck * light / (wavelength * boltzmann * kelvin)
        radiance = 2 * planck * light**2 / wavelength**5 / math.expm1(exponent)
        return math.pi * radiance

    lambda_peak = 2897.771955 / temperature
    ceiling = 1.15 * spectral_exitance(lambda_peak, temperature)

    def x_of(lambda_um: float) -> float:
        return x_left + (x_right - x_left) * lambda_um / lambda_span

    def y_of(value: float) -> float:
        return y_base - (y_base - y_top) * value / ceiling

    points = [
        f"{x_of(lambda_um):.1f},{y_of(spectral_exitance(lambda_um, temperature)):.1f}"
        for lambda_um in (0.05 + (lambda_span - 0.05) * i / 900 for i in range(901))
    ]
    curve = " ".join(points)
    area_path = (
        f"M {x_left:.1f} {y_base:.1f} L {curve.replace(' ', ' L ')} "
        f"L {x_right:.1f} {y_base:.1f} Z"
    )
    out = []
    out.append('<?xml version="1.0" encoding="UTF-8"?>')
    out.append(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 486" '
        'font-family="Georgia, \'Times New Roman\', serif" font-size="16">'
    )
    out.append(
        '  <rect x="0" y="0" width="660" height="486" fill="#FFF" stroke="none"/>'
    )
    out.append("  <defs>")
    out.append(
        '    <marker id="pa" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">'
    )
    out.append('      <path d="M0,0 L6,3 L0,6 Z" fill="#000"/>')
    out.append("    </marker>")
    out.append('    <clipPath id="pc">')
    out.append(f'      <path d="{area_path}"/>')
    out.append("    </clipPath>")
    out.append("  </defs>")
    # the whole spectrum is the area a total-radiation pyrometer collects
    out.append(f'  <path d="{area_path}" fill="#EDEDED" stroke="none"/>')
    # one wavelength is the slice a brightness pyrometer reads
    reading_y = y_of(spectral_exitance(reading_lambda, temperature))
    out.append(
        f'  <rect x="{x_of(reading_lambda) - 4:.1f}" y="{reading_y:.1f}" width="8" '
        f'height="{y_base - reading_y:.1f}" fill="#555" stroke="none" clip-path="url(#pc)"/>'
    )
    out.append(
        f'  <polyline points="{curve}" fill="none" stroke="#000" stroke-width="2.2"/>'
    )
    # the peak is where a peak-reading instrument stops
    x_peak = x_of(lambda_peak)
    out.append(
        f'  <line x1="{x_peak:.1f}" y1="{y_of(ceiling / 1.15):.1f}" x2="{x_peak:.1f}" '
        f'y2="{y_base:.1f}" stroke="#000" stroke-width="1" stroke-dasharray="3,4"/>'
    )
    out.append(
        f'  <line x1="{x_left:.1f}" y1="{y_base:.1f}" x2="{x_right + 16:.1f}" y2="{y_base:.1f}" '
        'stroke="#000" stroke-width="1.5" marker-end="url(#pa)"/>'
    )
    out.append(
        f'  <line x1="{x_left:.1f}" y1="{y_base:.1f}" x2="{x_left:.1f}" y2="{y_top - 14:.1f}" '
        'stroke="#000" stroke-width="1.5" marker-end="url(#pa)"/>'
    )
    out.append(
        f'  <text x="{(x_left + x_right) / 2:.1f}" y="452" text-anchor="middle" font-size="16">'
        "wavelength (&#956;m)</text>"
    )
    out.append(
        '  <text x="58" y="225" text-anchor="middle" font-size="16" transform="rotate(-90 58 225)">'
    )
    out.append(
        '    <tspan font-style="italic">B</tspan><tspan baseline-shift="sub" font-size="11">&#955;</tspan></text>'
    )
    for lambda_um in (0, 2, 4, 6, 8):
        x = x_of(lambda_um)
        out.append(
            f'  <line x1="{x:.1f}" y1="{y_base:.1f}" x2="{x:.1f}" y2="{y_base + 6:.1f}" '
            'stroke="#000" stroke-width="1.5"/>'
        )
        out.append(
            f'  <text x="{x:.1f}" y="{y_base + 22:.1f}" text-anchor="middle" font-size="15">{lambda_um}</text>'
        )
    out.append(
        f'  <text x="{x_peak:.1f}" y="{y_base + 44:.1f}" text-anchor="middle" font-size="14">'
    )
    out.append(
        '    &#955;<tspan baseline-shift="sub" font-size="10">max</tspan> = '
        f"{lambda_peak:.1f} &#956;m</text>"
    )
    out.append(
        f'  <text x="{x_of(reading_lambda) + 12:.1f}" y="{reading_y - 20:.1f}" font-size="14">'
        'one wavelength: <tspan font-style="italic">B</tspan>'
        '<tspan baseline-shift="sub" font-size="10">&#955;</tspan></text>'
    )
    out.append(
        '  <text x="498" y="360" text-anchor="middle" font-size="15">'
        'area = <tspan font-style="italic">R</tspan> = &#963;<tspan font-style="italic">T</tspan>'
        '<tspan baseline-shift="super" font-size="10">4</tspan></text>'
    )
    out.append(
        '  <text x="330" y="478" text-anchor="middle" font-size="13">'
        "one spectrum at 1000 K, and the part of it each instrument reads</text>"
    )
    out.append("</svg>")
    out.append("")
    return "\n".join(out)


def _normalise_trailing_newline(path: Path) -> None:
    """Finish the file with the single trailing newline the repository requires."""
    path.write_bytes(path.read_bytes().rstrip() + b"\n")


def main() -> None:
    """Write every figure this script knows into HERE."""
    figures = {
        "rutherford_scattering_geometry.svg": rutherford_scattering_geometry_svg(),
        "geiger_marsden_apparatus.svg": geiger_marsden_apparatus_svg(),
        "bragg_reflection_geometry.svg": bragg_reflection_geometry_svg(),
        "bragg_transmission_geometry.svg": bragg_transmission_geometry_svg(),
        "grating_scattering_geometry.svg": grating_scattering_geometry_svg(),
        "box_state_wave_functions.svg": box_state_wave_functions_svg(),
        "box_state_probability_densities.svg": box_state_probability_densities_svg(),
        "franck_hertz_tube.svg": franck_hertz_tube_svg(),
        "band_formation.svg": band_formation_svg(),
        "donor_acceptor_levels.svg": donor_acceptor_levels_svg(),
        "pn_junction_depletion.svg": pn_junction_depletion_svg(),
        "diode_characteristic.svg": diode_characteristic_svg(),
        "kronig_penney_allowed_bands.svg": kronig_penney_allowed_bands_svg(),
        "nucleus_notation_isotopes.svg": nucleus_notation_isotopes_svg(),
        "deuteron_square_well.svg": deuteron_square_well_svg(),
        "internucleon_potential_curves.svg": internucleon_potential_curves_svg(),
        "rectangular_barrier_regions.svg": rectangular_barrier_regions_svg(),
        "finite_well_regions.svg": finite_well_regions_svg(),
        "valley_of_stability.svg": valley_of_stability_svg(),
        "decay_curve_half_life.svg": decay_curve_half_life_svg(),
        "standard_model_generations.svg": standard_model_generations_svg(),
        "quark_content_nucleon.svg": quark_content_nucleon_svg(),
        "zeeman_normal_triplet.svg": zeeman_normal_triplet_svg(),
        "stern_gerlach_apparatus.svg": stern_gerlach_apparatus_svg(),
        "compton_scattering_geometry.svg": compton_scattering_geometry_svg(),
        "rbs_spectrum.svg": rbs_spectrum_svg(),
        "wien_displacement_curves.svg": wien_displacement_curves_svg(),
        "pet_coincidence_geometry.svg": pet_coincidence_geometry_svg(),
        "atomic_force_microscope_detection.svg": atomic_force_microscope_detection_svg(),
        "single_slit_broadening.svg": single_slit_broadening_svg(),
        "photoemission_levels.svg": photoemission_levels_svg(),
        "pyrometer_readings.svg": pyrometer_readings_svg(),
    }
    for name, content in figures.items():
        path = HERE / name
        path.write_text(content, encoding="utf-8")
        _normalise_trailing_newline(path)
        print(f"wrote {path.name} ({len(content)} bytes)")


if __name__ == "__main__":
    main()
