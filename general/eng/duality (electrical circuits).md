---
aliases:
  - duality
tags:
  - flashcard/active/general/eng/duality__electrical_circuits_
  - language/in/English
---

# duality

In {@{[electrical engineering](electrical%20engineering.md)}@}, {@{electrical terms}@} are {@{associated into pairs called __duals__}@}. {@{A dual of a relationship}@} is formed by {@{interchanging [voltage](voltage.md) and [current](electric%20current.md) in an expression}@}. {@{The dual expression thus produced}@} is of {@{the same form}@}, and {@{the reason that the dual is always a valid statement}@} can be traced to {@{the [duality of electricity and magnetism](duality%20(electricity%20and%20magnetism).md)}@}.

Here is a partial list of electrical dualities:

- voltage ::@:: – current
- (annotation: circuit topology) ::@:: [parallel – series](series%20and%20parallel%20circuits.md) \(circuits\)
- [resistance](electrical%20resistance.md) ::@:: – [conductance](electrical%20conductance.md)
- [voltage division](voltage%20divider.md) ::@:: – [current division](current%20divider.md)
- [impedance](electrical%20impedance.md) ::@:: – [admittance](admittance.md)
- [capacitance](capacitance.md) ::@:: – [inductance](inductance.md)
- [reactance](reactance%20(electronics).md) ::@:: – [susceptance](susceptance.md)
- [short circuit](short%20circuit.md) ::@:: – [open circuit](https://en.wiktionary.org/wiki/open%20circuit)
- [Kirchhoff's current law](Kirchhoff's%20current%20law.md#Kirchhoff's%20current%20law) \(KCL\) ::@:: – [Kirchhoff's voltage law](Kirchhoff's%20voltage%20law.md#Kirchhoff's%20voltage%20law) \(KVL\)
- [Thévenin's theorem](Thévenin's%20theorem.md) ::@:: – [Norton's theorem](Norton's%20theorem.md)

## history

{@{The use of duality in [circuit theory](circuit%20theory.md)}@} is due to {@{Alexander Russell who published his ideas in 1904}@}.<sup>[\[1\]](#^ref-1)</sup><sup>[\[2\]](#^ref-2)</sup>

## examples

### constitutive relations

- Resistor and conductor \(Ohm's law\) ::@:: $$v=iR \iff i=vG \,$$
- Capacitor and inductor – differential form ::@:: $$i_C=C\frac{d}{dt}v_C \iff v_L=L\frac{d}{dt}i_L$$
- Capacitor and inductor – integral form ::@:: $$v_C(t) = V_0 + {1 \over C}\int_{0}^{t} i_C(\tau) \, d\tau \iff i_L(t) = I_0 + {1 \over L}\int_{0}^{t} v_L(\tau) \, d\tau$$

### voltage division — current division

(annotation: voltage division — current division) ::@:: $$v_{R_1}=v\frac{R_1}{R_1 + R_2} \iff i_{G_1}=i\frac{G_1}{G_1 + G_2}$$

### impedance and admittance

- Resistor and conductor ::@:: $$Z_R = R \iff Y_G = G$$ <br/> $$Z_G = {1 \over G } \iff Y_R = { 1 \over R }$$
- Capacitor and inductor ::@:: $$Z_C = {1 \over Cs} \iff Y_L = {1 \over Ls}$$ <br/> $$Z_L = Ls \iff Y_c = Cs$$

## see also

- [Duality \(electricity and magnetism\)](duality%20(electricity%20and%20magnetism).md)
- [Duality \(mechanical engineering\)](duality%20(mechanical%20engineering).md)
- [Dual impedance](dual%20impedance.md)
- [Dual graph](dual%20graph.md)
- [Mechanical–electrical analogies](mechanical–electrical%20analogies.md)
- [List of dualities](list%20of%20dualities.md)

## references

This text incorporates [content](https://en.wikipedia.org/wiki/duality_(electrical_circuits)) from [Wikipedia](Wikipedia.md) available under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license.

1. Belevitch, V, "Summary of the history of circuit theory", _Proceedings of the IRE_, __vol 50__, Iss 5, pp. 848–855, May 1962 [doi](doi%20(identifier).md):[10.1109/JRPROC.1962.288301](https://doi.org/10.1109%2FJRPROC.1962.288301). <a id="^ref-1"></a>^ref-1
2. Alexander Russell, _A Treatise on the Theory of Alternating Currents_, volume 1, chapter XVII, Cambridge: University Press 1904 [OCLC](OCLC%20(identifier).md#identifiers%20and%20linked%20data) [264936988](https://www.worldcat.org/oclc/264936988). <a id="^ref-2"></a>^ref-2

- Turner, Rufus P, _Transistors Theory and Practice_, Gernsback Library, Inc, New York, 1954, Chapter 6.

> [Categories](https://en.wikipedia.org/wiki/Help:Category):
>
> - [Electrical engineering](https://en.wikipedia.org/wiki/Category:Electrical%20engineering)
> - [Duality \(mathematics\)](https://en.wikipedia.org/wiki/Category:Duality%20%28mathematics%29)
