---
aliases:
  - Bioche rule
  - Bioche rules
  - Bioche's rule
  - Bioche's rules
tags:
   - flashcard/active/general/eng/Bioche_s_rules
   - language/in/English
---

# Bioche's rules

```Python
# pytextgen generate module
# import ../../scripts/utility.py.md
```

<!-- | ![](../../archives/Wikimedia%20Commons/Text%20document%20with%20red%20question%20mark.svg) | This article includes a [list of references](https://en.wikipedia.org/wiki/Wikipedia:Citing%20sources), [related reading](https://en.wikipedia.org/wiki/Wikipedia:Further%20reading), or [external links](https://en.wikipedia.org/wiki/Wikipedia:External%20links), __but its sources remain unclear because it lacks [inline citations](https://en.wikipedia.org/wiki/Wikipedia:Citing%20sources#Inline_citations)__. Please help [improve](https://en.wikipedia.org/wiki/Wikipedia:WikiProject%20Reliability) this article by [introducing](https://en.wikipedia.org/wiki/Wikipedia:When%20to%20cite) more precise citations. _\(June 2022\)__\([Learn how and when to remove this message](https://en.wikipedia.org/wiki/Help:Maintenance%20template%20removal)\)_ | -->

{@{__Bioche's rules__}@}, formulated by {@{the French mathematician [Charles Bioche](Charles%20Bioche.md)}@} \[[fr](../fra/Charles%20Bioche.md)\] \(1859–1949\), are {@{rules to aid in the computation of certain [indefinite integrals](indefinite%20integral.md)}@} in which {@{the [integrand](integrand.md#terminology%20and%20notation) contains [sines](sine.md) and [cosines](cosine.md)}@}. <!--SR:!fsrs,2032-01-11T00:00:00.000Z,1876,1876.43734387,1,2,10,0,0,2026-11-22T00:00:00.000Z!fsrs,2031-08-27T00:00:00.000Z,1770,1769.67181508,1,2,10,0,0,2026-10-22T00:00:00.000Z!fsrs,2032-02-13T00:00:00.000Z,1901,1900.94917056,1,2,10,0,0,2026-11-30T00:00:00.000Z!fsrs,2031-07-15T00:00:00.000Z,1737,1736.63440415,1,2,10,0,0,2026-10-12T00:00:00.000Z-->

In the following, $f(t)$ is {@{a [rational expression](rational%20function.md) in $\sin t$ and $\cos t$}@}. In order to {@{calculate $\int f(t)\,dt$}@}, consider {@{the integrand $\omega (t)=f(t)\,dt$}@}. We consider {@{the behavior of this entire integrand, including the $dt$}@}, under {@{translation and reflections of the _t_ axis}@}. {@{The translations and reflections}@} are ones that {@{correspond to the symmetries and periodicities of the basic trigonometric functions}@}. <!--SR:!fsrs,2034-04-25T00:00:00.000Z,2677,2676.97452973,1,2,10,0,0,2026-12-26T00:00:00.000Z!2028-08-09,1165,350!fsrs,2031-08-13T00:00:00.000Z,1761,1761.42098268,1,2,10,0,0,2026-10-17T00:00:00.000Z!fsrs,2031-10-13T00:00:00.000Z,1807,1806.73211285,1,2,10,0,0,2026-11-01T00:00:00.000Z!fsrs,2032-04-10T00:00:00.000Z,1946,1945.7695314,1,2,10,0,0,2026-12-12T00:00:00.000Z!fsrs,2031-12-05T00:00:00.000Z,1848,1847.78150396,1,2,10,0,0,2026-11-13T00:00:00.000Z!fsrs,2032-03-05T00:00:00.000Z,1917,1917.26505392,1,2,10,0,0,2026-12-05T00:00:00.000Z-->

Bioche's rules state that:

```Python
# pytextgen generate data
return await memorize_seq(
  __env__.cwf_sects("0362", "ca84"),
  R"""
If $\omega (-t)=\omega (t)$ \(annotation: even symmetry around $x = 0$\), a good change of variables is $u=\cos t$.
If $\omega (\pi -t)=\omega (t)$ \(annotation: even symmetry around $x = \frac \pi 2$\), a good change of variables is $u=\sin t$.
If $\omega (\pi +t)=\omega (t)$ \(annotation: $\pi$-periodic\), a good change of variables is $u=\tan t$.
If two of the preceding relations both hold, a good change of variables is $u=\cos 2t$.
In all other cases, use $u=\tan(t/2)$ \(annotation: tangent half-angle substitution\).
""".strip().splitlines(),
)
```

<!--pytextgen generate section="0362"--><!-- The following content is generated at 2025-07-05T20:07:58.018509+08:00. Any edits will be overridden! -->

> 1. If $\omega (-t)=\omega (t)$ \(annotation: even symmetry around $x = 0$\), a good change of variables is $u=\cos t$.
> 2. If $\omega (\pi -t)=\omega (t)$ \(annotation: even symmetry around $x = \frac \pi 2$\), a good change of variables is $u=\sin t$.
> 3. If $\omega (\pi +t)=\omega (t)$ \(annotation: $\pi$-periodic\), a good change of variables is $u=\tan t$.
> 4. If two of the preceding relations both hold, a good change of variables is $u=\cos 2t$.
> 5. In all other cases, use $u=\tan(t/2)$ \(annotation: tangent half-angle substitution\).

<!--/pytextgen-->

<!--pytextgen generate section="ca84"--><!-- The following content is generated at 2025-07-05T20:07:58.075023+08:00. Any edits will be overridden! -->

- _(begin)_→::@::←If $\omega (-t)=\omega (t)$ \(annotation: even symmetry around $x = 0$\), a good change of variables is $u=\cos t$. <!--SR:!2030-04-03,1485,290!2029-01-30,1295,350-->
- If $\omega (-t)=\omega (t)$ \(annotation: even symmetry around $x = 0$\), a good change of variables is $u=\cos t$.→::@::←If $\omega (\pi -t)=\omega (t)$ \(annotation: even symmetry around $x = \frac \pi 2$\), a good change of variables is $u=\sin t$. <!--SR:!2027-02-13,677,290!2027-08-18,846,310-->
- If $\omega (\pi -t)=\omega (t)$ \(annotation: even symmetry around $x = \frac \pi 2$\), a good change of variables is $u=\sin t$.→::@::←If $\omega (\pi +t)=\omega (t)$ \(annotation: $\pi$-periodic\), a good change of variables is $u=\tan t$. <!--SR:!fsrs,2032-12-28T00:00:00.000Z,2221,2221.48493651,1,2,10,0,0,2026-11-29T00:00:00.000Z!2028-05-13,899,310-->
- If $\omega (\pi +t)=\omega (t)$ \(annotation: $\pi$-periodic\), a good change of variables is $u=\tan t$.→::@::←If two of the preceding relations both hold, a good change of variables is $u=\cos 2t$. <!--SR:!2029-10-03,1394,310!2029-02-18,1311,350-->
- If two of the preceding relations both hold, a good change of variables is $u=\cos 2t$.→::@::←In all other cases, use $u=\tan(t/2)$ \(annotation: tangent half-angle substitution\). <!--SR:!2027-10-18,902,330!2029-11-05,1418,310-->
- In all other cases, use $u=\tan(t/2)$ \(annotation: tangent half-angle substitution\).→::@::←_(end)_ <!--SR:!2027-09-14,892,330!fsrs,2033-01-06T00:00:00.000Z,2241,2240.93723058,1,2,10,0,0,2026-11-18T00:00:00.000Z-->

<!--/pytextgen-->

Because {@{rules 1 and 2 involve flipping the _t_ axis}@}, they {@{flip the sign of _dt_}@}, and therefore {@{the behavior of _ω_ under these transformations differs from that of _ƒ_ by a sign}@}. Although {@{the rules could be stated in terms of _ƒ_}@}, stating them {@{in terms of _ω_ has a mnemonic advantage}@}, which is that we {@{choose the change of variables _u_\(_t_\) that has the same symmetry as _ω_}@}. <!--SR:!fsrs,2032-01-01T00:00:00.000Z,1868,1868.2564436,1,2,10,0,0,2026-11-20T00:00:00.000Z!fsrs,2030-01-24T00:00:00.000Z,1284,1284.47843307,1,2,9,0,0,2026-07-20T00:00:00.000Z!fsrs,2031-07-03T00:00:00.000Z,1728,1728.36081865,1,2,10,0,0,2026-10-09T00:00:00.000Z!fsrs,2032-02-07T00:00:00.000Z,1897,1896.86703638,1,2,10,0,0,2026-11-28T00:00:00.000Z!fsrs,2032-01-10T00:00:00.000Z,1875,1874.99379138,1,2,10,0,0,2026-11-22T00:00:00.000Z!fsrs,2032-03-20T00:00:00.000Z,1929,1929.48869319,1,2,10,0,0,2026-12-08T00:00:00.000Z-->

These rules can be, in fact, stated as {@{a [theorem](theorem.md)}@}: one shows<sup>[\[1\]](#^ref-1)</sup> that {@{the proposed change of variable reduces}@} \(if {@{the rule applies and if _f_ is actually of the form $f(t)={\frac {P(\sin t,\cos t)}{Q(\sin t,\cos t)} }$}@}\) to {@{the integration of a [rational function](rational%20function.md) in a new variable}@}, which can be calculated by {@{[partial fraction decomposition](partial%20fraction%20decomposition.md)}@}. <!--SR:!fsrs,2032-01-17T00:00:00.000Z,1881,1880.52588324,1,2,10,0,0,2026-11-23T00:00:00.000Z!fsrs,2031-09-01T00:00:00.000Z,1774,1773.7950768,1,2,10,0,0,2026-10-23T00:00:00.000Z!fsrs,2029-09-24T00:00:00.000Z,1084,1083.5126482,1.03169087,2,9,0,0,2026-10-06T00:00:00.000Z!fsrs,2031-12-27T00:00:00.000Z,1864,1864.16407439,1,2,10,0,0,2026-11-19T00:00:00.000Z!fsrs,2032-02-02T00:00:00.000Z,1893,1892.78375296,1,2,10,0,0,2026-11-27T00:00:00.000Z-->

## case of polynomials

To {@{calculate the integral $\int \sin ^{p}(t)\cos ^{q}(t)dt$}@}, {@{Bioche's rules apply}@} as well. <!--SR:!fsrs,2032-02-12T00:00:00.000Z,1901,1900.94917056,1,2,10,0,0,2026-11-29T00:00:00.000Z!fsrs,2031-12-27T00:00:00.000Z,1864,1864.16407439,1,2,10,0,0,2026-11-19T00:00:00.000Z-->

- If _p_ \(annotation: $\sin$\) and _q_ \(annotation: $\cos$\) are odd, ::@:: one uses $u=\cos(2t)$; <!--SR:!fsrs,2030-04-21T00:00:00.000Z,1349,1348.82166006,1,2,9,0,0,2026-08-11T00:00:00.000Z!fsrs,2031-07-28T00:00:00.000Z,1749,1749.03403835,1,2,10,0,0,2026-10-13T00:00:00.000Z-->
- If _p_ \(annotation: $\sin$\) is odd and _q_ \(annotation: $\cos$\) even, ::@:: one uses $u=\cos(t)$; <!--SR:!fsrs,2031-12-31T00:00:00.000Z,1868,1868.2564436,1,2,10,0,0,2026-11-19T00:00:00.000Z!fsrs,2032-02-08T00:00:00.000Z,1897,1896.86703638,1,2,10,0,0,2026-11-29T00:00:00.000Z-->
- If _p_ \(annotation: $\sin$\) is even and _q_ \(annotation: $\cos$\) odd, ::@:: one uses $u=\sin(t)$; <!--SR:!fsrs,2031-09-16T00:00:00.000Z,1786,1786.15688267,1,2,10,0,0,2026-10-26T00:00:00.000Z!fsrs,2031-07-04T00:00:00.000Z,1728,1728.36081865,1,2,10,0,0,2026-10-10T00:00:00.000Z-->
- If not, ::@:: one is reduced to [linearization](linearization.md). \(annotation: Apply product-to-sum formulas.\) <!--SR:!fsrs,2032-03-05T00:00:00.000Z,1917,1917.26505392,1,2,10,0,0,2026-12-05T00:00:00.000Z!fsrs,2031-09-11T00:00:00.000Z,1782,1782.03760558,1,2,10,0,0,2026-10-25T00:00:00.000Z-->

## another version for hyperbolic functions

Suppose one is {@{calculating $\int g(\cosh t,\sinh t)dt$}@}. <!--SR:!fsrs,2032-02-02T00:00:00.000Z,1893,1892.78375296,1,2,10,0,0,2026-11-27T00:00:00.000Z-->

If {@{Bioche's rules suggest calculating $\int g(\cos t,\sin t)dt$}@} by {@{$u=\cos(t)$ \(respectively, $\sin t,\tan t,\cos(2t),\tan(t/2)$\)}@}, in the case of {@{hyperbolic sine and cosine}@}, a good change of variable is {@{$u=\cosh(t)$ \(respectively, $\sinh(t),\tanh(t),\cosh(2t),\tanh(t/2)$\)}@}. \(annotation: In short, {@{drop the "h"s, apply the rules, and then add back the "h"s}@}.\) In {@{every case}@}, {@{the change of variable $u=e^{t}$}@} allows {@{one to reduce to a rational function}@}, this last change of variable being {@{most interesting in the fourth case \($u=\tanh(t/2)$\)}@}. <!--SR:!fsrs,2032-02-07T00:00:00.000Z,1897,1896.86703638,1,2,10,0,0,2026-11-28T00:00:00.000Z!fsrs,2032-02-23T00:00:00.000Z,1909,1909.10969764,1,2,10,0,0,2026-12-02T00:00:00.000Z!fsrs,2032-01-22T00:00:00.000Z,1885,1884.61310289,1,2,10,0,0,2026-11-24T00:00:00.000Z!fsrs,2031-12-05T00:00:00.000Z,1848,1847.78150396,1,2,10,0,0,2026-11-13T00:00:00.000Z!fsrs,2032-01-28T00:00:00.000Z,1889,1888.6990066,1,2,10,0,0,2026-11-26T00:00:00.000Z!fsrs,2031-11-26T00:00:00.000Z,1840,1839.58227476,1,2,10,0,0,2026-11-12T00:00:00.000Z!fsrs,2032-03-20T00:00:00.000Z,1929,1929.48869319,1,2,10,0,0,2026-12-08T00:00:00.000Z!fsrs,2031-07-09T00:00:00.000Z,1732,1732.4983499,1,2,10,0,0,2026-10-11T00:00:00.000Z!fsrs,2031-08-05T00:00:00.000Z,1753,1753.16437533,1,2,10,0,0,2026-10-17T00:00:00.000Z-->

## examples

### example 1

As {@{a trivial example}@}, consider {@{$$\int \sin t\,dt.$$}@} Then {@{$f(t)=\sin t$ is an odd function}@}, but under {@{a reflection of the _t_ axis about the origin}@}, ω {@{stays the same}@}. That is, ω {@{acts like an even function}@}. This is the same as {@{the symmetry of the cosine, which is an even function}@}, so the mnemonic tells us to {@{use the substitution $u=\cos t$ \(rule 1\)}@}. Under {@{this substitution}@}, the integral becomes {@{$-\int du$}@}. {@{The integrand involving transcendental functions}@} has been {@{reduced to one involving a rational function \(a constant\)}@}. The result is {@{$-u+c=-\cos t+c$}@}, which is of course {@{elementary and could have been done without Bioche's rules}@}. <!--SR:!fsrs,2031-12-31T00:00:00.000Z,1868,1868.2564436,1,2,10,0,0,2026-11-19T00:00:00.000Z!fsrs,2031-12-31T00:00:00.000Z,1868,1868.2564436,1,2,10,0,0,2026-11-19T00:00:00.000Z!fsrs,2032-03-15T00:00:00.000Z,1925,1925.41542587,1,2,10,0,0,2026-12-07T00:00:00.000Z!fsrs,2031-12-05T00:00:00.000Z,1848,1847.78150396,1,2,10,0,0,2026-11-13T00:00:00.000Z!fsrs,2031-11-30T00:00:00.000Z,1844,1843.68256738,1,2,10,0,0,2026-11-12T00:00:00.000Z!fsrs,2031-12-22T00:00:00.000Z,1860,1860.07036946,1,2,10,0,0,2026-11-18T00:00:00.000Z!fsrs,2031-08-26T00:00:00.000Z,1770,1769.67181508,1,2,10,0,0,2026-10-21T00:00:00.000Z!fsrs,2031-10-13T00:00:00.000Z,1807,1806.73211285,1,2,10,0,0,2026-11-01T00:00:00.000Z!fsrs,2032-03-15T00:00:00.000Z,1925,1925.41542587,1,2,10,0,0,2026-12-07T00:00:00.000Z!fsrs,2032-02-18T00:00:00.000Z,1905,1905.03000438,1,2,10,0,0,2026-12-01T00:00:00.000Z!fsrs,2031-06-23T00:00:00.000Z,1720,1720.08158893,1,2,9,0,0,2026-10-07T00:00:00.000Z!fsrs,2031-07-30T00:00:00.000Z,1749,1749.03403835,1,2,10,0,0,2026-10-15T00:00:00.000Z!fsrs,2032-03-10T00:00:00.000Z,1921,1921.34088064,1,2,10,0,0,2026-12-06T00:00:00.000Z!fsrs,2032-02-28T00:00:00.000Z,1913,1913.18794208,1,2,10,0,0,2026-12-03T00:00:00.000Z-->

### example 2

The integrand in {@{$$\int {\frac {dt}{\sin t} }$$}@} has {@{the same symmetries as the one in example 1}@}, so we use {@{the same substitution $u=\cos t$}@}. So {@{$${\frac {dt}{\sin t} }=-{\frac {du}{\sin ^{2}t} }=-{\frac {du}{\ 1-\cos ^{2}t} }.$$}@} This transforms the integral into {@{$$\int -{\frac {du}{1-u^{2} } },$$}@} which can be {@{integrated using partial fractions}@}, since {@{${\frac {1}{1-u^{2} } }={\frac {1}{2} }\left({\frac {1}{1+u} }+{\frac {1}{1-u} }\right)$}@}. The result is that {@{$$\int {\frac {dt}{\sin t} }=-{\frac {1}{2} }\ln {\frac {1+\cos t}{1-\cos t} }+c.$$}@} <!--SR:!fsrs,2032-01-28T00:00:00.000Z,1889,1888.6990066,1,2,10,0,0,2026-11-26T00:00:00.000Z!fsrs,2032-03-04T00:00:00.000Z,1917,1917.26505392,1,2,10,0,0,2026-12-04T00:00:00.000Z!fsrs,2029-11-05T00:00:00.000Z,1113,1112.92326482,1.03169087,2,10,0,0,2026-10-19T00:00:00.000Z!fsrs,2029-12-10T00:00:00.000Z,1252,1252.13338894,1,2,9,0,0,2026-07-07T00:00:00.000Z!fsrs,2030-02-25T00:00:00.000Z,1309,1308.66035919,1,2,9,0,0,2026-07-27T00:00:00.000Z!fsrs,2031-11-04T00:00:00.000Z,1823,1823.16791178,1,2,10,0,0,2026-11-07T00:00:00.000Z!fsrs,2031-08-10T00:00:00.000Z,1757,1757.29340311,1,2,10,0,0,2026-10-18T00:00:00.000Z!fsrs,2030-03-24T00:00:00.000Z,1329,1328.76280435,1,2,9,0,0,2026-08-03T00:00:00.000Z-->

### example 3

Consider {@{$$\int {\frac {dt}{1+\beta \cos t} },$$}@} where {@{$\beta ^{2}<1$}@}. Although {@{the function _f_ is even}@}, {@{the integrand as a whole ω is odd}@}, so {@{it does not fall under rule 1}@}. It also {@{lacks the symmetries described in rules 2 and 3}@}, so we fall back to {@{the last-resort substitution $u=\tan(t/2)$}@}. <!--SR:!fsrs,2030-04-08T00:00:00.000Z,1219,1219.12778358,1.03169087,2,10,0,0,2026-12-06T00:00:00.000Z!fsrs,2032-03-09T00:00:00.000Z,1921,1921.34088064,1,2,10,0,0,2026-12-05T00:00:00.000Z!fsrs,2032-02-17T00:00:00.000Z,1905,1905.03000438,1,2,10,0,0,2026-11-30T00:00:00.000Z!fsrs,2032-04-05T00:00:00.000Z,1942,1941.7011806,1,2,10,0,0,2026-12-11T00:00:00.000Z!fsrs,2031-10-13T00:00:00.000Z,1807,1806.73211285,1,2,10,0,0,2026-11-01T00:00:00.000Z!fsrs,2031-11-08T00:00:00.000Z,1827,1827.27352001,1,2,10,0,0,2026-11-07T00:00:00.000Z!fsrs,2031-11-08T00:00:00.000Z,1827,1827.27352001,1,2,10,0,0,2026-11-07T00:00:00.000Z-->

Using {@{$\cos t={\frac {1-\tan ^{2}(t/2)}{1+\tan ^{2}(t/2)} }$}@} and {@{a second substitution $v={\sqrt {\frac {1-\beta }{1+\beta } } }u$}@} leads to the result {@{$$\begin{aligned} \int {\frac {\mathrm {d} t}{1+\beta \cos t} } & = \int \frac 1 {1 + \beta \frac {1 - u^2} {1 + u^2} } \frac {2 \, \mathrm du} {1 + u^2} \\ & = \int \frac {2 \,\mathrm du} {(1 + \beta) + (1 - \beta) u^2} \\ & = \frac 2 {1 + \beta} \int \frac {\mathrm du} {1 + \left(\sqrt{\frac {1 - \beta} {1 + \beta} } u\right)^2} \\ & = \frac 2 {1 + \beta } \sqrt{\frac {1 + \beta} {1 - \beta} } \int \frac {\mathrm dv} {1 + v^2} \\ & ={\frac {2}{\sqrt {1-\beta ^{2} } } }\arctan \left[{\sqrt {\frac {1-\beta }{1+\beta } } }\tan {\frac {t}{2} }\right]+c \,. \end{aligned}$$}@} <!--SR:!fsrs,2030-04-10T00:00:00.000Z,1341,1340.80330866,1,2,9,0,0,2026-08-08T00:00:00.000Z!2028-03-10,755,349!2028-01-24,696,329-->

## references

This text incorporates [content](https://en.wikipedia.org/wiki/Bioche's_rules) from [Wikipedia](Wikipedia.md) available under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license.

> ![Wikiversity logo](../../archives/Wikimedia%20Commons/Wikiversity%20logo%202017.svg) Wikiversity has learning resources about ___[Bioche's rules](https://en.wikiversity.org/wiki/Bioche%27s%20rules)___

1. <a id="CITEREFVidiani1976"></a> Vidiani, L.G. \(October 1976\). ["Règles de Bioche"](https://web.archive.org/web/20220718014842/http://www.georges-vidiani.com/wp-content/uploads/2016/09/Bioche-MP-Octobre-19760001.pdf) \[Bioche's rules\] \(PDF\). _Revue de mathématiques et de sciences physiques_ \(in French\): 1–2. Archived from the original on 18 July 2022. Retrieved 10 June 2022. <a id="^ref-1"></a>^ref-1

- Zwillinger, _Handbook of Integration_, p. 108
- Stewart, _How to Integrate It: A practical guide to finding elementary integrals_, pp. 190−197.

> [Categories](https://en.wikipedia.org/wiki/Help:Category):
>
> - [Integral calculus](https://en.wikipedia.org/wiki/Category:Integral%20calculus)
> - [Theorems in calculus](https://en.wikipedia.org/wiki/Category:Theorems%20in%20calculus)
