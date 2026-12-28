---
aliases:
  - graph coloring
tags:
  - flashcard/active/general/eng/graph_coloring
  - language/in/English
---

# graph coloring

> {@{![File:Petersen graph 3-coloring.svg](../../archives/Wikimedia%20Commons/Petersen%20graph%203-coloring.svg)}@}
>
> {@{A proper vertex coloring}@} of {@{the [Petersen graph](Petersen%20graph.md) with 3 colors}@}, {@{the minimum number}@} possible.

In {@{[graph theory](graph%20theory.md), __graph coloring__}@} is {@{a methodic assignment of labels traditionally called "colors" to elements of a [graph](graph%20(discrete%20mathematics).md)}@}. {@{The assignment}@} is subject to {@{certain constraints, such as that no two adjacent elements have the same color}@}. {@{Graph coloring}@} is a special case of {@{[graph labeling](graph%20labeling.md)}@}. In its simplest form, it is a way of {@{coloring the [vertices](vertex%20(graph%20theory).md) of a graph such that no two adjacent vertices are of the same color}@}; this is called {@{a __vertex coloring__}@}. Similarly, {@{an _[edge coloring](edge%20coloring.md)_}@} assigns {@{a color to each [edge](edge%20(graph%20theory).md#edge) so that no two adjacent edges are of the same color}@}, and {@{a __face coloring__ of a [planar graph](planar%20graph.md)}@} assigns {@{a color to each [face](face%20(graph%20theory).md#face) \(or region\) so that no two faces that share a boundary have the same color}@}.

{@{Vertex coloring}@} is often used to introduce {@{graph coloring problems}@}, since other {@{coloring problems can be transformed into a vertex coloring instance}@}. For example, {@{an edge coloring of a graph}@} is just {@{a vertex coloring of its [line graph](line%20graph.md)}@}, and {@{a face coloring of a plane graph}@} is just {@{a vertex coloring of its [dual](dual%20graph.md)}@}. However, {@{non-vertex coloring problems}@} are often {@{stated and studied as-is}@}. This is partly {@{[pedagogical](pedagogy.md)}@}, and partly because some problems are {@{best studied in their non-vertex form, as in the case of edge coloring}@}.

{@{The convention of using colors}@} originates from coloring {@{the countries in a [political map](political%20map.md#map%20types%20and%20projections)}@}, where each {@{face is literally colored}@}. This was generalized to coloring {@{the faces of a graph [embedded](graph%20embedding.md) in the plane}@}. By {@{planar duality it became coloring the vertices}@}, and in this form it {@{generalizes to all graphs}@}. In {@{mathematical and computer representations}@}, it is typical to use {@{the first few positive or non-negative integers as the "colors"}@}. In general, one can use any {@{[finite set](finite%20set.md) as the "color set"}@}. {@{The nature of the coloring problem}@} depends on {@{the number of colors but not on what they are}@}.

Graph coloring enjoys many {@{practical applications as well as theoretical challenges}@}. Beside {@{the classical types of problems}@}, {@{different limitations}@} can also be set on {@{the graph, or on the way a color is assigned, or even on the color itself}@}. It has even reached {@{popularity with the general public}@} in the form of {@{the popular number puzzle [Sudoku](sudoku.md)}@}. Graph coloring is still {@{a very active field of research}@}.

- Note: {@{Many terms used in this article}@} are defined in {@{[Glossary of graph theory](glossary%20of%20graph%20theory.md)}@}.

## history

- See also: ::@:: [History of the four color theorem](history%20of%20the%20four%20color%20theorem.md#history) and [History of graph theory](history%20of%20graph%20theory.md#history)

> {@{![A map of the United States showing four colors. According to the four color theorem, only four colors are needed to complete a map containing any type of shapes provided that two touching shapes share a border of at least two points \(a line\).](../../archives/Wikimedia%20Commons/Map%20of%20United%20States%20vivid%20colors%20shown.png)}@}
>
> {@{A map of the [United States](United%20States.md)}@} using {@{colors to follow the [four color theorem](four%20color%20theorem.md)}@}.

{@{The first results about graph coloring}@} deal almost {@{exclusively with [planar graphs](planar%20graphs.md) in the form of [map coloring](map%20coloring.md)}@}. While trying to color {@{a map of the counties of England in 1852, [Francis Guthrie](Francis%20Guthrie.md)}@} postulated {@{the [four color conjecture](four%20color%20conjecture.md)}@}, noting that {@{four colors were sufficient to color the map so that no regions sharing a common border received the same color}@}.<sup>[\[1\]](#^ref-1)</sup> {@{Guthrie's brother [Frederick](Frederick%20Guthrie%20(scientist).md) passed on the question}@} to his {@{mathematics teacher [Augustus De Morgan](Augustus%20De%20Morgan.md) at [University College](University%20College%20London.md)}@}, who mentioned {@{it in a letter to [William Hamilton](William%20Rowan%20Hamilton.md) in 1852}@}. {@{[Arthur Cayley](Arthur%20Cayley.md) raised the problem}@} at a meeting of {@{the [London Mathematical Society](London%20Mathematical%20Society.md) in 1879}@}. {@{The same year, [Alfred Kempe](Alfred%20Kempe.md) published a paper}@} that {@{claimed to establish the result}@}, and for {@{a decade the four color problem was considered solved}@}. For his {@{accomplishment Kempe was elected a Fellow of the [Royal Society](Royal%20Society.md)}@} and later {@{President of the London Mathematical Society}@}.<sup>[\[2\]](#^ref-2)</sup>

In {@{1890, [Percy John Heawood](Percy%20John%20Heawood.md) pointed out}@} that {@{Kempe's argument was wrong}@}. However, in that paper he {@{proved the [five color theorem](five%20color%20theorem.md)}@}, saying that every {@{planar map can be colored with no more than _five_ colors, using ideas of Kempe}@}. In {@{the following century, a vast amount of work}@} was {@{done and theories were developed to reduce the number of colors to four}@}, until {@{the four color theorem was finally proved in 1976 by [Kenneth Appel](Kenneth%20Appel.md) and [Wolfgang Haken](Wolfgang%20Haken.md)}@}. The proof went back to {@{the ideas of Heawood and Kempe and largely disregarded the intervening developments}@}.<sup>[\[3\]](#^ref-3)</sup> {@{The proof of the four color theorem}@} is {@{noteworthy, aside from its solution of a century-old problem}@}, for being {@{the first major [computer-aided proof](computer-aided%20proof.md)}@}.

In {@{1912, [George David Birkhoff](George%20David%20Birkhoff.md) introduced the [chromatic polynomial](chromatic%20polynomial.md)}@} to study {@{the coloring problem}@}, which was {@{generalised to the [Tutte polynomial](Tutte%20polynomial.md) by [W. T. Tutte](W.%20T.%20Tutte.md)}@}, both of which are {@{important invariants in [algebraic graph theory](algebraic%20graph%20theory.md)}@}. {@{Kempe had already drawn attention}@} to {@{the general, non-planar case in 1879}@},<sup>[\[4\]](#^ref-4)</sup> and many {@{results on generalisations of planar graph coloring}@} to {@{surfaces of higher order followed in the early 20th century}@}.

In {@{1960, [Claude Berge](Claude%20Berge.md) formulated another conjecture}@} about {@{graph coloring, the _strong perfect graph conjecture_}@}, originally motivated by {@{an [information-theoretic](information%20theory.md) concept}@} called {@{the [zero-error capacity](zero-error%20capacity.md) of a graph introduced by [Shannon](Claude%20Shannon.md)}@}. The conjecture {@{remained unresolved for 40 years}@}, until it was established as {@{the celebrated [strong perfect graph theorem](strong%20perfect%20graph%20theorem.md) by [Chudnovsky](Maria%20Chudnovsky.md), [Robertson](Neil%20Robertson%20(mathematician).md), [Seymour](Paul%20Seymour%20(mathematician).md), and [Thomas](Robin%20Thomas%20(mathematician).md) in 2002}@}.

Graph coloring has been studied as {@{an algorithmic problem since the early 1970s}@}: {@{the chromatic number problem \(see section _[§ Vertex coloring](#vertex%20coloring)_ below\)}@} is one of {@{[Karp's 21 NP-complete problems](Karp's%2021%20NP-complete%20problems.md) from 1972}@}, and at {@{approximately the same time various exponential-time algorithms}@} were developed based on {@{backtracking and on the deletion-contraction recurrence of [Zykov \(1949\)](#CITEREFZykov1949)}@}. One of {@{the major applications of graph coloring}@}, {@{[register allocation](register%20allocation.md) in compilers, was introduced in 1981}@}.

## definition and terminology

> {@{![A graph with all valid three-colourings.](../../archives/Wikimedia%20Commons/Graph%20with%20all%20three-colourings%202.svg)}@}
>
> {@{This graph can be 3-colored}@} in {@{12 different ways}@}.

### vertex coloring

When {@{used without any qualification}@}, {@{a __coloring__ of a graph}@} {@{almost always refers to a _proper vertex coloring_}@}, namely {@{a labeling of the graph's vertices with colors such that no two vertices sharing the same [edge](edge%20(graph%20theory).md#edge) have the same color}@}. Since {@{a vertex with a [loop](loop%20(graph%20theory).md) \(i.e. a connection directly back to itself\) could never be properly colored}@}, it is understood that {@{graphs in this context are loopless}@}.

{@{The terminology of using _colors_ for vertex labels}@} goes {@{back to map coloring}@}. {@{Labels like _red_ and _blue_}@} are {@{only used when the number of colors is small}@}, and normally it is understood that {@{the labels are drawn from the [integers](integer.md) {1, 2, 3, ...}<!-- flashcard separator -->}@}.

<a id="chromatic number"></a> {@{A coloring using at most _k_ colors}@} is called {@{a \(proper\) ___k_-coloring__}@}. {@{The smallest number of colors needed to color a graph _G_}@} is called its {@{__chromatic number__}@}, and is often {@{denoted χ\(_G_\)}@}.<sup>[\[5\]](#^ref-5)</sup> Sometimes {@{γ\(_G_\) is used}@}, since χ\(_G_\) is also {@{used to denote the [Euler characteristic](Euler%20characteristic.md) of a graph}@}.<sup>[\[6\]](#^ref-6)</sup> {@{A graph that can be assigned a \(proper\) _k_-coloring}@} is {@{___k_-colorable__}@}, and it is {@{___k_-chromatic__ if its chromatic number is exactly _k_}@}. {@{A subset of vertices assigned to the same color}@} is called {@{a _color class_}@}; every {@{such class forms an [independent set](independent%20set%20(graph%20theory).md)}@}. Thus, {@{a _k_-coloring is the same}@} as {@{a partition of the vertex set into _k_ independent sets}@}, and the terms {@{_k-partite_ and _k-colorable_ have the same meaning}@}.

### chromatic polynomial

> {@{![All 3-vertex graphs with their chromatic polynomials](../../archives/Wikimedia%20Commons/Chromatic%20polynomial%20of%20all%203-vertex%20graphs.png)}@}
>
> {@{All non-isomorphic graphs on 3 vertices}@} and their {@{chromatic polynomials}@}. {@{The empty graph _E_<sub>3</sub> \(red\)}@} admits {@{a 1-coloring}@}; {@{the complete graph _K_<sub>3</sub> \(blue\)}@} admits {@{a 3-coloring}@}; {@{the other graphs}@} admit {@{a 2-coloring}@}.

- Main article: ::@:: [Chromatic polynomial](chromatic%20polynomial.md)

(annotation: {@{![A graph with all valid three-colourings.](../../archives/Wikimedia%20Commons/Graph%20with%20all%20three-colourings%202.svg)}@} {@{Multiply the triangle's $k(k-1)(k-2)$ colorings}@} by {@{the pendant vertex's $(k-1)$ options}@} to get {@{$k(k-1)^2(k-2)$}@}.) {@{The __chromatic polynomial__}@} counts {@{the number of ways a graph can be colored using some of a given number of colors}@}. For example, using {@{three colors, the graph in the adjacent image}@} can be {@{colored in 12 ways}@}. With only {@{two colors, it cannot be colored at all}@}. With {@{four colors, it can be colored in 24 + 4 × 12 = 72 ways}@}: using all {@{four colors, there are 4! = 24 valid colorings}@} \(_every_ {@{assignment of four colors to _any_ 4-vertex graph is a proper coloring}@}\); and for every {@{choice of three of the four colors}@}, there are {@{12 valid 3-colorings}@}. So, for {@{the graph in the example}@}, {@{a table of the number of valid colorings}@} would start like this: (annotation: 4 items: {@{available colors: number of colorings; 1: 0; 2: 0; 3: 12; 4: 72}@})

|   __Available colors__  |   1 |   2 |   3 |   4 | ... |
| :---------------------: | --: | --: | --: | --: | --: |
| __Number of colorings__ |   0 |   0 |  12 |  72 | ... |

(annotation: {@{![A graph with all valid three-colourings.](../../archives/Wikimedia%20Commons/Graph%20with%20all%20three-colourings%202.svg)}@} {@{Multiply the triangle's $k(k-1)(k-2)$ colorings}@} by {@{the pendant vertex's $(k-1)$ options}@} to get {@{$k(k-1)^2(k-2)$}@}.) {@{The chromatic polynomial}@} is {@{a function _P_\(_G_, _t_\) that counts the number of _t_-colorings of _G_}@}. As {@{the name indicates, for a given _G_}@} the function is {@{indeed a [polynomial](polynomial.md) in _t_}@}. For the example graph, {@{_P_\(_G_, _t_\) = _t_\(_t_ − 1\)<sup>2</sup>\(_t_ − 2\)}@}, and indeed {@{_P_\(_G_, 4\) = 72}@}.

{@{The chromatic polynomial}@} includes more {@{information about the colorability of _G_ than does the chromatic number}@}. Indeed, {@{_χ_ is the smallest positive integer}@} that is {@{not a zero of the chromatic polynomial χ\(_G_\) = min{_k_ : _P_\(_G_, _k_\) \> 0}<!-- flashcard separator -->}@}.

|                                                           | __Chromatic polynomials for certain graphs__                                                                                                                                                                                                                                                                                         |
| :-------------------------------------------------------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
|                __Triangle _K_<sub>3</sub>__               | _t_\(_t_ − 1\)\(_t_ − 2\)                                                                                                                                                                                                                                                                                                            |
| __[Complete graph](complete%20graph.md) _K<sub>n</sub>___ | _t_\(_t_ − 1\)\(_t_ − 2\) ... \(_t_ − \(_n_ − 1\)\)                                                                                                                                                                                                                                                                                  |
|       __[Tree](tree%20graph.md) with _n_ vertices__       | _t_\(_t_ − 1\)<sup>_n_<!-- markdown separator -->−1</sup>                                                                                                                                                                                                                                                                            |
|       __[Cycle](cycle%20graph.md) _C<sub>n</sub>___       | \(_t_ − 1\)<sup>_n_</sup> + \(−1\)<sup>_n_</sup>\(_t_ − 1\)                                                                                                                                                                                                                                                                          |
|         __[Petersen graph](Petersen%20graph.md)__         | _t_\(_t_ − 1\)\(_t_ − 2\)\(_t_<sup>7</sup> − 12<!-- markdown separator -->_t_<sup>6</sup> + 67<!-- markdown separator -->_t_<sup>5</sup> − 230<!-- markdown separator -->_t_<sup>4</sup> + 529<!-- markdown separator -->_t_<sup>3</sup> − 814<!-- markdown separator -->_t_<sup>2</sup> + 775<!-- markdown separator -->_t_ − 352\) |

> __flashcards__
>
> - __Triangle _K_<sub>3</sub>__
>     - __Triangle _K_<sub>3</sub>__ / __Chromatic polynomials for certain graphs__::@:: _t_\(_t_ − 1\)\(_t_ − 2\) (annotation: Color the three mutually adjacent vertices sequentially with $t$, $t - 1$, and $t - 2$ choices.)
> - __[Complete graph](complete%20graph.md) _K<sub>n</sub>___
>     - __[Complete graph](complete%20graph.md) _K<sub>n</sub>___ / __Chromatic polynomials for certain graphs__ ::@:: _t_\(_t_ − 1\)\(_t_ − 2\) ... \(_t_ − \(_n_ −1\)\) (annotation: Every vertex must take a distinct color from the previous ones, multiplying choices down to $t - (n - 1)$.)
> - __[Tree](tree%20graph.md) with _n_ vertices__
>     - __[Tree](tree%20graph.md) with _n_ vertices__ / __Chromatic polynomials for certain graphs__ ::@:: _t_\(_t_ − 1\)<sup>_n_<!-- markdown separator -->−1</sup> (annotation: Pick $t$ colors for the root, then $t - 1$ choices for each remaining vertex since each attaches by one edge to an already colored parent.)
> - __[Cycle](cycle%20graph.md) _C<sub>n</sub>___
>     - __[Cycle](cycle%20graph.md) _C<sub>n</sub>___ / __Chromatic polynomials for certain graphs__ ::@:: \(_t_ − 1\)<sup>_n_</sup> + \(−1\)<sup>_n_</sup>\(_t_ − 1\) (annotation: Removing one edge turns $C_n$ into a path $P_n$ with $t(t-1)^{n-1}$ colorings, and subtracting the colorings where the two endpoints accidentally match (which is equivalent to coloring $C_{n-1}$) gives the recurrence $P(C_n, t) = t(t-1)^{n-1} - P(C_{n-1}, t)$, whose closed form is $(t-1)^n + (-1)^n(t-1)$.)
> - __[Petersen graph](Petersen%20graph.md)__
>     - __[Petersen graph](Petersen%20graph.md)__ / __Chromatic polynomials for certain graphs__ ::@:: _t_\(_t_ − 1\)\(_t_ − 2\)\(_t_<sup>7</sup> − 12<!-- markdown separator -->_t_<sup>6</sup> + 67<!-- markdown separator -->_t_<sup>5</sup> − 230<!-- markdown separator -->_t_<sup>4</sup> + 529<!-- markdown separator -->_t_<sup>3</sup> − 814<!-- markdown separator -->_t_<sup>2</sup> + 775<!-- markdown separator -->_t_ − 352\) (annotation: Because its chromatic number is $3$, plugging in $t = 0, 1, 2$ gives zero colorings, guaranteeing the factor $t(t-1)(t-2)$ (equivalently, picking three distinct colors for a path of two edges or an odd-cycle vertex neighborhood), and applying the deletion-contraction recurrence $P(G, t) = P(G - e, t) - P(G / e, t)$ recursively reduces the 10-vertex, 15-edge graph to the remaining degree-$7$ polynomial.)

### edge coloring

- Main article: ::@:: [Edge coloring](edge%20coloring.md)

{@{An __edge coloring__ of a graph}@} is {@{a proper coloring of the _edges_}@}, meaning an assignment of {@{colors to edges so that no vertex is incident to two edges of the same color}@}. {@{An edge coloring with _k_ colors}@} is called {@{a _k_-edge-coloring}@} and is equivalent to the problem of {@{partitioning the edge set into _k_ [matchings](matching%20(graph%20theory).md)}@}. {@{The smallest number of colors needed for an edge coloring of a graph _G_}@} is {@{the __chromatic index__, or __edge chromatic number__, _χ′_\(_G_\)}@}. {@{A __Tait coloring__}@} is {@{a 3-edge coloring of a [cubic graph](cubic%20graph.md)}@}. {@{The [four color theorem](four%20color%20theorem.md)}@} is equivalent to the assertion that every {@{planar cubic [bridgeless](bridge%20(graph%20theory).md) graph admits a Tait coloring}@}.

### total coloring

- Main article: ::@:: [Total coloring](total%20coloring.md)

{@{__Total coloring__}@} is {@{a type of coloring on the vertices _and_ edges of a graph}@}. When {@{used without any qualification, a total coloring}@} is always assumed to be {@{proper in the sense that no adjacent vertices, no adjacent edges, and no edge and its end-vertices are assigned the same color}@}. {@{The total chromatic number _χ_″\(_G_\) of a graph _G_}@} is {@{the fewest colors needed in any total coloring of _G_}@}.

### face coloring

For {@{a graph with a strong embedding on a surface}@}, {@{the __face coloring__}@} is {@{the dual of the vertex coloring problem}@}.

### Tutte's flow theory

For {@{a graph _G_ with a strong embedding on an orientable surface, [William T. Tutte](William%20T.%20Tutte.md)}@}<sup>[\[7\]](#^ref-7)</sup><sup>[\[8\]](#^ref-8)</sup><sup>[\[9\]](#^ref-9)</sup> discovered that if {@{the graph is _k_-face-colorable then _G_ admits a nowhere-zero _k_-flow}@}. {@{The equivalence holds}@} if {@{the surface is sphere}@}.

### unlabeled coloring

{@{An __unlabeled coloring__ of a graph}@} is {@{an [orbit](group%20action%20(mathematics).md) of a coloring}@} under {@{the action of the [automorphism group](graph%20automorphism.md) of the graph}@}. {@{The colors}@} remain {@{labeled}@}; it is {@{the graph that is unlabeled}@}. There is {@{an analogue of the [chromatic polynomial](chromatic%20polynomial.md)}@} which counts {@{the number of unlabeled colorings of a graph from a given finite color set}@}. (annotation: On {@{$P_3$ with colors $1, 2, 3$}@}, {@{reflection}@} merges {@{$(1, 2, 3)$ and $(3, 2, 1)$ into a size-$2$ orbit}@} while leaving {@{$(1, 2, 1)$ in a size-$1$ orbit}@}, illustrating why {@{orbit sizes vary under Burnside's lemma rather than scaling uniformly}@}.)

If we interpret {@{a coloring of a graph on _d_ vertices as a vector in ⁠$\mathbb{Z}^d$}@}⁠, {@{the action of an automorphism}@} is {@{a [permutation](permutation.md) of the coefficients in the coloring vector}@}. (annotation: On {@{$P_3$ with colors $1, 2, 3$}@}, {@{reflection}@} merges {@{$(1, 2, 3)$ and $(3, 2, 1)$ into a size-$2$ orbit}@} while leaving {@{$(1, 2, 1)$ in a size-$1$ orbit}@}, illustrating why {@{orbit sizes vary under Burnside's lemma rather than scaling uniformly}@}.)

## properties

### upper bounds on the chromatic number

{@{Assigning distinct colors to distinct vertices}@} always yields {@{a proper coloring}@}, so {@{$$1 \le \chi(G) \le n.$$}@} {@{The only graphs that can be 1-colored}@} are {@{[edgeless graphs](edgeless%20graph.md#edgeless%20graph)}@}. {@{A [complete graph](complete%20graph.md) $K_n$ of _n_ vertices}@} requires {@{$\chi(K_n)=n$ colors}@}. In {@{an optimal coloring}@} there must be {@{at least one of the graph's _m_ edges between every pair of color classes}@} (annotation: for if {@{there were not, then said pair of color classes could have been replaced by a single color}@}), so {@{$$\chi(G)(\chi(G)-1) \le 2m.$$}@} More generally {@{a family $\mathcal{F}$ of graphs is [___χ_-bounded__](χ-bounded.md)}@} if there is {@{some function $c$ such that the graphs $G$ in $\mathcal{F}$ can be colored with at most $c(\omega(G))$ colors}@}, where {@{$\omega(G)$ is the [clique number](clique%20number.md#definitions) of $G$}@}. For {@{the family of the perfect graphs}@} this function is {@{$c(\omega(G))=\omega(G)$ (annotation: by definition)}@}.

{@{The 2-colorable graphs}@} are exactly {@{the [bipartite graphs](bipartite%20graph.md)}@}, including {@{[trees](tree%20(graph%20theory).md) and forests}@}. By {@{the four color theorem}@}, every {@{planar graph can be 4-colored}@}.

{@{A [greedy coloring](greedy%20coloring.md)}@} shows that every {@{graph can be colored with one more color than the maximum vertex [degree](degree%20(graph%20theory).md)}@}, {@{$$\chi(G) \le \Delta(G) + 1.$$}@} {@{Complete graphs}@} have {@{$\chi(G)=n$ and $\Delta(G)=n-1$}@}, and {@{[odd cycles](odd%20cycle.md#terminology)}@} have {@{$\chi(G)=3$ and $\Delta(G)=2$}@}, so for these {@{graphs this bound is best possible}@}. In all {@{other cases, the bound can be slightly improved}@}; {@{[Brooks' theorem](Brooks'%20theorem.md)}@}<sup>[\[10\]](#^ref-10)</sup> states that (annotation: {@{$\chi (G) \le \Delta (G)$ for a connected, simple graph _G_, unless _G_ is a complete graph or an odd cycle.}@})

&nbsp;&nbsp;&nbsp;&nbsp; __[Brooks' theorem](Brooks'%20theorem.md):__ ::@:: $\chi (G) \le \Delta (G)$ for a connected, simple graph _G_, unless _G_ is a complete graph or an odd cycle.

### lower bounds on the chromatic number

{@{Several lower bounds for the chromatic number}@} have been {@{discovered over the years}@}:

If {@{_G_ contains a [clique](clique%20(graph%20theory).md) of size _k_}@}, then {@{at least _k_ colors are needed to color that clique}@}; in other words, {@{the chromatic number is at least the clique number}@}: {@{$$\chi(G) \ge \omega(G).$$}@} For {@{[perfect graphs](perfect%20graph.md) this bound is tight (annotation: by definition)}@}. {@{Finding cliques}@} is known as {@{the [clique problem](clique%20problem.md)}@}.

{@{__Hoffman's bound:__}@} Let {@{$W$ be a real symmetric matrix}@} such that {@{$W_{i,j} = 0$ whenever $(i,j)$ is not an edge in $G$}@}. Define {@{$\chi_W(G) = 1 - \tfrac{\lambda_{\max}(W)}{\lambda_{\min}(W)}$}@}, where {@{$\lambda_{\max}(W), \lambda_{\min}(W)$ are the largest and smallest eigenvalues of $W$}@}. Define {@{$\chi_H(G) = \max_W \chi_W(G)$, with $W$ as above}@}. Then: {@{$$\chi_H(G)\leq \chi(G).$$}@} (annotation: In words, start with {@{a symmetric matrix whose non-edge entries are zero}@}, freely {@{adjust the nonzero edge weights}@} to push {@{$\lambda_{\max}(W)$ up and $\lambda_{\min}(W)$ further negative}@}, and maximize {@{$\chi_W(G) = 1 - \frac{\lambda_{\max}(W)}{\lambda_{\min}(W)}$ over all valid $W$}@}; {@{the resulting peak $\chi_H(G) = \max_W \chi_W(G)$}@} stays {@{a lower bound on the chromatic number, $\chi_H(G) \le \chi(G)$}@}.)

{@{__Vector chromatic number:__}@} Let {@{$W$ be a positive semi-definite matrix}@} such that {@{$W_{i,j} \le -\tfrac{1}{k-1}$ whenever $(i,j)$ is an edge in $G$}@}. Define {@{$\chi_V(G)$ to be the least k for which such a matrix $W$ exists}@}. Then {@{$$\chi_V(G)\leq \chi(G).$$}@} (annotation: {@{The above statement}@} omits {@{the unit-diagonal constraint $W_{i,i} = 1$}@}, which is {@{required for a correlation matrix rather than an unscaled positive semidefinite matrix}@}. Because {@{ordinary vertex coloring applies to undirected graphs}@}, we can {@{symmetrize without affecting the required inequalities}@}, so $W$ can be {@{taken as a Gram matrix of unit vectors}@}. Push {@{edge dot products down to $W_{i,j} \le -\frac{1}{k - 1}$}@} so adjacent {@{vertices spread apart like vertices of a $(k - 1)$-simplex}@}, and take {@{the smallest $k$ that fits}@}; that {@{minimum $\chi_V(G)$}@} stays {@{a lower bound on the chromatic number, $\chi_V(G) \le \chi(G)$}@}.)

{@{__[Lovász number](Lovász%20number.md):__}@} {@{The Lovász number of a complementary graph}@} is also {@{a lower bound on the chromatic number}@}: {@{$$\vartheta(\bar{G}) \leq \chi(G).$$}@} (annotation: The number is {@{an upper bound on the Shannon capacity of the graph}@}, here {@{the complementary graph}@}.)

{@{__[Fractional chromatic number](fractional%20chromatic%20number.md):__}@} {@{The fractional chromatic number of a graph}@} is {@{a lower bound on the chromatic number as well}@}: {@{$$\chi_f(G) \leq \chi(G).$$}@} (annotation: It is {@{a generalization of graph coloring}@} where {@{a vertex is colored by a set of colors}@}.)

{@{These bounds are ordered}@} as follows: {@{$$\chi_H(G) \leq \chi_V(G) \leq \vartheta(\bar{G}) \leq \chi_f(G) \leq \chi(G).$$}@} (annotation: in words: {@{Hoffman's bound ≤ vector chromatic number ≤ Lovász number ≤ fractional chromatic number ≤ chromatic number}@})

### graphs with high chromatic number

{@{Graphs with large [cliques](clique%20(graph%20theory).md)}@} have {@{a high chromatic number}@}, but {@{the opposite is not true}@}. {@{The [Grötzsch graph](Grötzsch%20graph.md)}@} is {@{an example of a 4-chromatic graph without a triangle}@}, and the example can be {@{generalized to the [Mycielskians](Mycielskian.md) (annotation: triangle-free graphs with arbitrarily large chromatic number)}@}. (annotation: the theorem: {@{There exist triangle-free graphs with arbitrarily high chromatic number.}@})

&nbsp;&nbsp;&nbsp;&nbsp; __Theorem__ \({@{[W. T. Tutte](W.%20T.%20Tutte.md), [1947](#CITEREFDescartes1947),<sup>[\[11\]](#^ref-11)</sup> [Alexander Zykov](Alexander%20Zykov.md) [1949](#CITEREFZykov1949), [Jan Mycielski](Jan%20Mycielski.md) [1955](#CITEREFMycielski1955)}@}\): There exist {@{triangle-free graphs with arbitrarily high chromatic number}@}.

To prove this, both, {@{Mycielski and Zykov, each gave a construction}@} of {@{an inductively defined family of [triangle-free graphs](triangle-free%20graph.md) but with arbitrarily large chromatic number}@}.<sup>[\[12\]](#^ref-12)</sup> {@{[Burling \(1965\)](#CITEREFBurling1965) constructed axis aligned boxes in $\mathbb{R}^{3}$}@} whose {@{[intersection graph](intersection%20graph.md) (annotation: a graph representing the pattern of intersections of the boxes) is triangle-free and requires arbitrarily many colors to be properly colored}@}. {@{This family of graphs}@} is then called {@{the Burling graphs}@}. {@{The same class of graphs is used for the construction}@} of {@{a family of triangle-free line segments in the plane, given by Pawlik et al. \(2014\)}@}.<sup>[\[13\]](#^ref-13)</sup> It shows that {@{the chromatic number of its intersection graph}@} is {@{arbitrarily large as well}@}. Hence, this implies that {@{axis aligned boxes in $\mathbb{R}^{3}$ as well as line segments in $\mathbb{R}^{2}$}@} are {@{not [_χ_-bounded](χ-bounded.md)}@}.<sup>[\[13\]](#^ref-13)</sup>

From {@{Brooks's theorem, graphs with high chromatic number}@} must have {@{high maximum degree}@}. But colorability is {@{not an entirely local phenomenon}@}: {@{A graph with high [girth](girth%20(graph%20theory).md)}@} looks {@{locally like a tree, because all cycles are long}@}, but its {@{chromatic number need not be 2}@}: (annotation: the theorem: {@{There exist graphs of arbitrarily high girth and chromatic number.}@})

&nbsp;&nbsp;&nbsp;&nbsp; __Theorem__ \({@{[Erdős](Paul%20Erdős.md)}@}\): There exist {@{graphs of arbitrarily high girth and chromatic number}@}.<sup>[\[14\]](#^ref-14)</sup>

### bounds on the chromatic index

{@{An edge coloring of _G_}@} is {@{a vertex coloring of its [line graph](line%20graph.md) $L(G)$}@}, and vice versa. Thus, {@{$$\chi'(G)=\chi(L(G)).$$}@} There is {@{a strong relationship}@} between {@{edge colorability and the graph's maximum degree $\Delta(G)$}@}. Since all {@{edges incident to the same vertex need their own color}@}, we have {@{$$\chi'(G) \ge \Delta(G).$$}@} Moreover, (annotation: {@{Kőnig's theorem}@}: {@{$\chi'(G) = \Delta(G)$ if _G_ is bipartite.}@})

&nbsp;&nbsp;&nbsp;&nbsp; __[Kőnig's theorem](Kőnig's%20theorem%20(graph%20theory).md):__ ::@:: $\chi'(G) = \Delta(G)$ if _G_ is bipartite.

In general, {@{the relationship is even stronger}@} than what {@{Brooks's theorem gives for vertex coloring}@}: (annotation: {@{Vizing's theorem}@}: {@{A graph of maximal degree $\Delta$ has edge-chromatic number $\Delta$ or $\Delta+1$.}@})

&nbsp;&nbsp;&nbsp;&nbsp; __[Vizing's Theorem:](Vizing's%20theorem.md)__ ::@:: A graph of maximal degree $\Delta$ has edge-chromatic number $\Delta$ or $\Delta+1$.

### other properties

{@{A graph has a _k_-coloring}@} {@{if and only if it has an [acyclic orientation](acyclic%20orientation.md) for which the [longest path](longest%20path.md) has length at most _k_}@}; this is {@{the [Gallai–Hasse–Roy–Vitaver theorem](Gallai–Hasse–Roy–Vitaver%20theorem.md) \([Nešetřil & Ossona de Mendez 2012](#CITEREFNešetřilOssona%20de%20Mendez2012)\)}@}. (annotation: Turn each {@{color class into a numbered layer}@} and orient {@{every edge from the lower number to the higher number}@}, so no {@{cycle can form and any directed chain crosses at most $k$ layers}@} (or {@{$k - 1$ steps under edge-count}@} conventions). Conversely, given {@{an acyclic orientation with longest path bounded by $k$}@}, assigning each {@{vertex its longest outgoing chain depth produces a valid $k$-coloring}@} because every {@{edge strictly drops that depth}@}.)

For {@{planar graphs}@}, {@{vertex colorings}@} are {@{essentially dual to [nowhere-zero flows](nowhere-zero%20flows.md)}@}. (annotation: In {@{a plane graph $G$}@}, its {@{dual $G^*$ has one vertex per face of $G$ (including the outer face)}@} and one {@{edge $e^*$ crossing each edge $e$ of $G$}@}. {@{A proper $k$-coloring $c$ of the vertices of $G^*$}@} (equivalently, of {@{the faces of $G$}@}) builds {@{a nowhere-zero $k$-flow on $G$ directly}@}: for each {@{edge $e$ of $G$ separating faces $u$ and $v$}@} ({@{vertices $u, v$}@} of $G^*$), orient {@{$e$ from $u$ to $v$ and set $f(e) = c(v) - c(u) \pmod k$ in $\{1, \dots, k - 1\}$}@}. Because adjacent {@{faces of $G$ have distinct colors in $G^*$}@}, $f(e)$ is {@{nonzero on every edge of $G$}@}, and walking {@{around any vertex of $G$ (a face of $G^*$) telescopes those differences to $0 \pmod k$}@}.)

About {@{infinite graphs, much less is known}@}. {@{The following are two of the few results}@} about {@{infinite graph coloring}@}: (annotation: 2 items: {@{finite $k$-colorability of every finite piece carrying over to the whole graph (assuming the axiom of choice), having a full $n$-coloring for every large enough $n$ forcing an infinite full coloring where every pair of color groups shares an edge}@})

- If all finite subgraphs of an [infinite graph](infinite%20graph.md#infinite) _G_ are _k_-colorable, ::@:: then so is _G_, under the assumption of the [axiom of choice](axiom%20of%20choice.md). This is the [de Bruijn–Erdős theorem](De%20Bruijn–Erdős%20theorem%20(graph%20theory).md) of [de Bruijn & Erdős \(1951\)](#CITEREFde%20BruijnErdős1951).
- If a graph admits a full _n_-coloring for every _n_ ≥ _n_<sub>0</sub>, ::@:: it admits an infinite full coloring \([Fawcett 1978](#CITEREFFawcett1978)\). (annotation: A full (complete) coloring requires at least one edge between every pair of distinct color classes.)

### open problems

As stated above, {@{$\omega(G) \le \chi(G) \le \Delta(G) + 1$}@}. (annotation: In words, {@{clique number ≤ chromatic number ≤ max degree + 1}@}.) {@{A conjecture of Reed from 1998 is that the value}@} is {@{essentially closer to the lower bound}@}, {@{$\chi(G) \le \left\lceil \frac{\omega(G) + \Delta(G) + 1}{2} \right\rceil$}@}.

{@{The [chromatic number of the plane](Hadwiger–Nelson%20problem.md)}@}, where {@{two points are adjacent if they have unit distance}@}, is {@{unknown, although it is one of 5, 6, or 7}@}. Other {@{[open problems](unsolved%20problems%20in%20mathematics.md) concerning the chromatic number of graphs}@} include {@{the [Hadwiger conjecture](Hadwiger%20conjecture%20(graph%20theory).md)}@} stating that every {@{graph with chromatic number _k_ has a [complete graph](complete%20graph.md) on _k_ vertices as a [minor](graph%20minor.md)}@}, {@{the [Erdős–Faber–Lovász conjecture](Erdős–Faber–Lovász%20conjecture.md)}@} bounding {@{the chromatic number of unions of complete graphs that have at most one vertex in common to each pair}@}, and {@{the [Albertson conjecture](Albertson%20conjecture.md)}@} that among {@{_k_-chromatic graphs the complete graphs are the ones with smallest [crossing number](crossing%20number%20(graph%20theory).md) (annotation: the lowest number of edge crossings of a plane drawing of the graph)}@}.

When {@{Birkhoff and Lewis introduced the chromatic polynomial in their attack}@} on {@{the [four color theorem](four%20color%20theorem.md)}@}, they conjectured that for {@{planar graphs $G$, the polynomial $P(G,t)$ has no zeros in the region $[4,\infty)$}@}. Although it is known that {@{such a chromatic polynomial has no zeros in the region $[5,\infty)$ and that $P(G,4) \neq 0$}@}, their {@{conjecture is still unresolved}@}. (annotation: {@{An counterexample}@} would have {@{$P(G,t) = 0$ for some $t \in (4, 5)$}@}.) It also remains an unsolved problem to characterize {@{graphs which have the same chromatic polynomial}@} and to determine {@{which polynomials are chromatic}@}.

## algorithms

|                       | __Graph coloring__                                                                   |
| --------------------: | :----------------------------------------------------------------------------------- |
|                       | ![A graph with a 3-coloring](../../archives/Wikimedia%20Commons/3-coloringEx.svg)    |
|          __Decision__ | __\<__                                                                               |
| --------------------: | :----------------------------------------------------------------------------------- |
|              __Name__ | Graph coloring, vertex coloring, _k_-coloring                                        |
|             __Input__ | Graph _G_ with _n_ vertices. Integer _k_                                             |
|            __Output__ | Does _G_ admit a proper vertex coloring with _k_ colors?                             |
|      __Running time__ | _O_\(2<sup>_n_</sup>_n_\)<sup>[\[15\]](#^ref-15)</sup>                               |
|        __Complexity__ | [NP-complete](NP-complete.md)                                                        |
|    __Reduction from__ | [3-Satisfiability](3SAT.md#3-satisfiability)                                         |
|     __Garey–Johnson__ | GT4                                                                                  |
|      __Optimisation__ | __\<__                                                                               |
| --------------------: | :----------------------------------------------------------------------------------- |
|              __Name__ | Chromatic number                                                                     |
|             __Input__ | Graph _G_ with _n_ vertices.                                                         |
|            __Output__ | _χ_\(_G_\)                                                                           |
|        __Complexity__ | [NP-hard](NP-hard.md)                                                                |
|   __Approximability__ | _O_\(_n_ \(log _n_\)<sup>−3</sup> \(log log _n_\)<sup>2</sup>\)                      |
| __Inapproximability__ | _O_\(_n_<sup>1−<!-- markdown separator -->_ε_</sup>\) unless [P = NP](P%20=%20NP.md) |
|  __Counting problem__ | __\<__                                                                               |
| --------------------: | :----------------------------------------------------------------------------------- |
|              __Name__ | Chromatic polynomial                                                                 |
|             __Input__ | Graph _G_ with _n_ vertices. Integer _k_                                             |
|            __Output__ | The number _P_ \(_G_, _k_\) of proper _k_-colorings of _G_                           |
|      __Running time__ | _O_\(2<sup>_n_</sup>_n_\)                                                            |
|        __Complexity__ | [♯P-complete](sharp-P-complete.md)                                                   |
|   __Approximability__ | [FPRAS](FPRAS.md) for restricted cases                                               |
| __Inapproximability__ | No [PTAS](polynomial-time%20approximation%20scheme.md) unless P = NP                 |

> __flashcards__
>
> - __Graph coloring__ ::@:: ![A graph with a 3-coloring](../../archives/Wikimedia%20Commons/3-coloringEx.svg)
> - __Decision__
>     - __Decision__ / __Name__ ::@:: Graph coloring, vertex coloring, _k_-coloring                                        |
>     - __Decision__ / __Input__ ::@:: Graph _G_ with _n_ vertices. Integer _k_                                             |
>     - __Decision__ / __Output__ ::@:: Does _G_ admit a proper vertex coloring with _k_ colors?                             |
>     - __Decision__ / __Running time__ ::@:: _O_\(2<sup>_n_</sup>_n_\)<sup>[\[15\]](#^ref-15)</sup>                               |
>     - __Decision__ / __Complexity__ ::@:: [NP-complete](NP-complete.md)                                                        |
>     - __Decision__ / __Reduction from__ ::@:: [3-Satisfiability](3SAT.md#3-satisfiability)                                         |
>     - __Decision__ / __Garey–Johnson__ ::@:: GT4                                                                                  |   - --------------------: | :----------------------------------------------------------------------------------- |
> - __Optimisation__
>     - __Optimisation__ / __Name__ ::@:: Chromatic number                                                                     |
>     - __Optimisation__ / __Input__ ::@:: Graph _G_ with _n_ vertices.                                                         |
>     - __Optimisation__ / __Output__ ::@:: _χ_\(_G_\)                                                                           |
>     - __Optimisation__ / __Complexity__ ::@:: [NP-hard](NP-hard.md)                                                                |
>     - __Optimisation__ / __Approximability__ ::@:: _O_\(_n_ \(log _n_\)<sup>−3</sup> \(log log _n_\)<sup>2</sup>\)                      |   - __Optimisation__ / __Inapproximability__ ::@:: _O_\(_n_<sup>1−<!-- markdown separator -->_ε_</sup>\) unless [P = NP](P%20=%20NP.md) |   - --------------------: | :----------------------------------------------------------------------------------- |
> - __Counting problem__
>     - __Counting problem__ / __Name__ ::@:: Chromatic polynomial                                                                 |
>     - __Counting problem__ / __Input__ ::@:: Graph _G_ with _n_ vertices. Integer _k_                                             |
>     - __Counting problem__ / __Output__ ::@:: The number _P_ \(_G_, _k_\) of proper _k_-colorings of _G_                           |
>     - __Counting problem__ / __Running time__ ::@:: _O_\(2<sup>_n_</sup>_n_\)                                                            |
>     - __Counting problem__ / __Complexity__ ::@:: [♯P-complete](sharp-P-complete.md)                                                   |
>     - __Counting problem__ / __Approximability__ ::@:: [FPRAS](FPRAS.md) for restricted cases                                               |   - __Counting problem__ / __Inapproximability__ ::@:: No [PTAS](polynomial-time%20approximation%20scheme.md) unless P = NP                 |

### polynomial time

Determining if {@{a graph can be colored with 2 colors}@} is equivalent to determining {@{whether or not the graph is [bipartite](bipartite%20graph.md)}@}, and thus {@{computable in [linear time](linear%20time.md#linear%20time) using [breadth-first search](breadth-first%20search.md) or [depth-first search](depth-first%20search.md)}@}. More generally, {@{the chromatic number and a corresponding coloring of [perfect graphs](perfect%20graph.md)}@} can be {@{computed in [polynomial time](polynomial%20time.md#polynomial%20time) using [semidefinite programming](semidefinite%20programming.md)}@}. {@{[Closed formulas](closed-form%20expression.md) for chromatic polynomials}@} are {@{known for many classes of graphs}@}, such as {@{forests, chordal graphs, cycles, wheels, and ladders}@}, so these can be {@{evaluated in polynomial time}@}.

If {@{the graph is planar and has low branch-width}@} \(or is {@{nonplanar but with a known [branch-decomposition](branch-decomposition.md)}@}\), then it can be {@{solved in polynomial time using dynamic programming}@}. In general, {@{the time required}@} is {@{polynomial in the graph size, but exponential in the branch-width}@}.

### exact algorithms

{@{[Brute-force search](brute-force%20search.md) for a _k_-coloring}@} considers each {@{of the $k^n$ assignments of _k_ colors to _n_ vertices and checks for each if it is legal}@}. To compute {@{the chromatic number and the chromatic polynomial}@}, this procedure is {@{used for every $k=1,\ldots,n-1$}@}, {@{impractical for all but the smallest input graphs}@}.

Using {@{[dynamic programming](dynamic%20programming.md) and a bound on the number of [maximal independent sets](maximal%20independent%20set.md)}@}, {@{_k_-colorability}@} can be {@{decided in time and space $O(2.4423^n)$ (annotation: $n$ is the number of vertices)}@}.<sup>[\[16\]](#^ref-16)</sup> Using {@{the principle of [inclusion–exclusion](inclusion–exclusion.md) and [Yates](Frank%20Yates.md)'s algorithm for the fast zeta transform}@}, {@{_k_-colorability}@} can be {@{decided in time $O(2^n n)$<sup>[\[15\]](#^ref-15)</sup><sup>[\[17\]](#^ref-17)</sup><sup>[\[18\]](#^ref-18)</sup><sup>[\[19\]](#^ref-19)</sup> for any _k_ (annotation: $n$ is the number of vertices)}@}. {@{Faster algorithms}@} are {@{known for 3- and 4-colorability}@}, which can be decided in {@{time $O(1.3289^n)$<sup>[\[20\]](#^ref-20)</sup> and $O(1.7272^n)$}@},<sup>[\[21\]](#^ref-21)</sup> respectively. {@{Exponentially faster algorithms}@} are also {@{known for 5- and 6-colorability}@}, as well as for {@{restricted families of graphs, including sparse graphs}@}.<sup>[\[22\]](#^ref-22)</sup>

### contraction

{@{The [contraction](contraction%20(graph%20theory).md) $G/uv$ of a graph _G_}@} is {@{the graph obtained by identifying the vertices _u_ and _v_ (annotation: making them the same vertex)}@}, and {@{removing any edges between them}@}. {@{The remaining edges originally incident to _u_ or _v_}@} are now {@{incident to their identification \(_i.e._, the new fused node _uv_\)}@}. {@{This operation}@} plays {@{a major role in the analysis of graph coloring}@}.

{@{The chromatic number}@} satisfies {@{the [recurrence relation](recurrence%20relation.md)}@}: {@{$$\chi(G) = \text{min} \{ \chi(G+uv), \chi(G/uv)\}$$ due to [Zykov \(1949\)](#CITEREFZykov1949)}@}, where {@{_u_ and _v_ are non-adjacent vertices, and $G+uv$<!-- markdown separator -->is the graph with the edge _uv_ added}@}. (annotation: Pick {@{the smaller color count needed}@} when you force {@{non-adjacent $u$ and $v$ to get different colors ($G+uv$)}@} or force {@{them to share one color by merging them ($G/uv$)}@}.) Several algorithms are {@{based on evaluating this recurrence}@} and the resulting {@{computation tree is sometimes called a Zykov tree}@}. {@{The running time}@} is based on {@{a heuristic for choosing the vertices _u_ and _v_}@}.

{@{The chromatic polynomial}@} satisfies {@{the following recurrence relation}@} {@{$$P(G-uv, k)= P(G/uv, k)+ P(G, k),$$}@} where {@{_u_ and _v_ are adjacent vertices, and $G-uv$<!-- markdown separator -->is the graph with the edge _uv_ removed}@}. {@{$P(G - uv, k)$}@} represents {@{the number of possible proper colorings of the graph}@}, where {@{the vertices may have the same or different colors}@}. Then {@{the proper colorings arise}@} from {@{two different graphs}@}. To explain, if {@{the vertices _u_ and _v_ have different colors}@}, then we might as well consider {@{a graph where _u_ and _v_ are adjacent}@}. If {@{_u_ and _v_ have the same colors}@}, we might as well consider {@{a graph where _u_ and _v_ are contracted}@}. {@{Tutte's curiosity}@} about which {@{other graph properties satisfied this recurrence}@} led him to discover {@{a bivariate generalization of the chromatic polynomial, the [Tutte polynomial](Tutte%20polynomial.md)}@}.

{@{These expressions give rise}@} to {@{a recursive procedure called the _deletion–contraction algorithm_}@}, which forms {@{the basis of many algorithms for graph coloring}@}. {@{The running time satisfies the same recurrence relation}@} as {@{the [Fibonacci numbers](Fibonacci%20numbers.md)}@}, so in {@{the worst case the algorithm runs in time within a polynomial factor}@} of {@{$\left(\tfrac{1+\sqrt{5} }2\right)^{n+m}=O(1.6180^{n+m})$ for _n_ vertices and _m_ edges}@}.<sup>[\[23\]](#^ref-23)</sup> The analysis can be {@{improved to within a polynomial factor}@} of {@{the number $t(G)$ of [spanning trees](spanning%20tree%20(mathematics).md) of the input graph}@}.<sup>[\[24\]](#^ref-24)</sup> In practice, {@{[branch and bound](branch%20and%20bound.md) strategies and [graph isomorphism](isomorphism.md) rejection}@} are employed to {@{avoid some recursive calls}@}. {@{The running time}@} depends on {@{the heuristic used to pick the vertex pair}@}.

### greedy coloring

- Main article: ::@:: [Greedy coloring](greedy%20coloring.md)

> {@{![Greedy colouring of a bipartite graph with 8 vertices](../../archives/Wikimedia%20Commons/Greedy%20colourings.svg)}@}
>
> T{@{wo greedy colorings of the same graph}@} using {@{different vertex orders}@}. {@{The left example}@} generalizes to {@{2-colorable graphs with _n_ vertices}@}, where {@{the greedy algorithm expends $n/2$ colors}@}.

{@{The [greedy algorithm](greedy%20algorithm.md)}@} considers {@{the vertices in a specific order $v_1$, ..., $v_n$}@} and assigns to {@{$v_i$ the smallest available color not used}@} by {@{$v_i$<!-- markdown separator -->'s neighbours among $v_1$, ..., $v_{i-1}$}@}, adding {@{a fresh color if needed}@}. {@{The quality of the resulting coloring}@} depends on {@{the chosen ordering}@}. There exists {@{an ordering that leads to a greedy coloring}@} with {@{the optimal number of $\chi(G)$ colors}@}. On {@{the other hand, greedy colorings}@} can be {@{arbitrarily bad}@}; for example, {@{the [crown graph](crown%20graph.md) (annotation: a balanced complete bipartite graph minus a perfect matching) on _n_ vertices}@} can be {@{2-colored}@}, but has {@{an ordering that leads to a greedy coloring with $n/2$ colors}@}.

For {@{[chordal graphs](chordal%20graph.md) (annotation: very cycle of four or more vertices has an edge cutting across it (a chord), ruling out long induced cycles), and for special cases of chordal graphs}@} such as {@{[interval graphs](interval%20graph.md) (annotation: vertices correspond to intervals on a real line, with edges connecting intervals that overlap)}@} and {@{[indifference graphs](indifference%20graph.md) (annotation: an interval graph whose vertices are equal-length (unit) intervals on a real line, with an edge between two vertices whenever their intervals overlap)}@}, {@{the greedy coloring algorithm can be used}@} to find {@{optimal colorings in polynomial time}@}, by choosing {@{the vertex ordering to be the reverse of a [perfect elimination ordering](perfect%20elimination%20ordering.md#perfect%20elimination%20and%20efficient%20recognition) for the graph}@}. (annotation: {@{A vertex ordering}@} in which, for every {@{vertex, its neighbors appearing earlier (or later, by convention)}@} are {@{all pairwise adjacent as a clique}@}, so {@{reversing that order lets greedy coloring use the minimum number of colors}@}.) {@{The [perfectly orderable graphs](perfectly%20orderable%20graph.md)}@} generalize {@{this property}@}, but it is {@{NP-hard to find a perfect ordering of these graphs}@}.

If the vertices are {@{ordered according to their [degrees](degree%20(graph%20theory).md)}@}, {@{the resulting greedy coloring}@} uses {@{at most $\text{max}_i \text{ min} \{d(x_i ) + 1, i\}$ colors}@}, at most {@{one more than the graph's maximum degree}@}. (annotation: If {@{the vertex order does not change while coloring (i.e. static ordering)}@}, {@{the optimal order}@} is {@{non-increasing (largest-degree-first) order}@}.) {@{This heuristic}@} is sometimes called {@{the Welsh–Powell algorithm}@}.<sup>[\[25\]](#^ref-25)</sup> {@{Another heuristic due to [Brélaz](Daniel%20Brélaz.md)}@} establishes {@{the ordering dynamically while the algorithm proceeds}@}, choosing next {@{the vertex adjacent to the largest number of different colors}@}.<sup>[\[26\]](#^ref-26)</sup> {@{Many other graph coloring heuristics}@} are similarly based on {@{greedy coloring for a specific static or dynamic strategy of ordering the vertices}@}, these algorithms are sometimes called {@{__sequential coloring__ algorithms}@}.

{@{The maximum \(worst\) number of colors that can be obtained by the greedy algorithm}@}, by using {@{a vertex ordering chosen to maximize this number}@}, is called {@{the [Grundy number](Grundy%20number.md) of a graph}@}.

### heuristic algorithms

{@{Two well-known polynomial-time heuristics}@} for graph colouring are {@{the [DSatur](DSatur.md)}@} and {@{[recursive largest first](recursive%20largest%20first%20algorithm.md) \(RLF\) algorithms}@}.

Similarly to {@{the [greedy colouring algorithm](greedy%20coloring.md), DSatur}@} colours {@{the [vertices](vertex%20(graph%20theory).md) of a [graph](graph%20(graph%20theory).md) one after another}@}, expending {@{a previously unused colour when needed}@}. Once {@{a new [vertex](vertex%20(graph%20theory).md) has been coloured}@}, the algorithm determines {@{which of the remaining uncoloured vertices has the highest number of different colours in its neighbourhood}@} and {@{colours this vertex next}@}. This is defined as {@{the _degree of saturation_ of a given vertex}@}.

{@{The [recursive largest first algorithm](recursive%20largest%20first%20algorithm.md)}@} operates in {@{a different fashion by constructing each color class one at a time}@}. It does this by identifying {@{a [maximal independent set](maximal%20independent%20set.md) of vertices in the graph using specialised heuristic rules}@}. It then assigns {@{these vertices to the same color and removes them from the graph}@}. {@{These actions are repeated}@} on {@{the remaining subgraph until no vertices remain}@}.

{@{The worst-case complexity}@} of {@{DSatur is $O(n^2)$}@}, where {@{$n$<!-- markdown separator -->is the number of vertices in the graph}@}. (annotation: {@{Each of the $n$ coloring steps}@} scans {@{up to $O(n)$ vertices to pick the next most saturated one}@}.) {@{The algorithm can also be implemented using a binary heap}@} to {@{store saturation degrees}@}, operating in {@{$O((n+m)\log n)$ where $m$<!-- markdown separator -->is the number of edges in the graph}@}.<sup>[\[27\]](#^ref-27)</sup> (annotation: {@{Every vertex and incident edge}@} pays {@{a $\log n$ heap update instead of scanning all vertices}@}.) {@{This produces much faster runs}@} with {@{sparse graphs}@}. {@{The overall complexity of RLF}@} is {@{slightly higher than [DSatur](DSatur.md) at $O(mn)$}@}.<sup>[\[27\]](#^ref-27)</sup> (annotation: Building each {@{color class sweeps across edges}@}, and there can be {@{up to $n$ classes in the worst case}@}.)

{@{DSatur and RLF}@} are {@{[exact](exact%20algorithm.md)}@} for {@{[bipartite](bipartite%20graph.md) (annotation: vertices split into two sets with edges only between sets)}@}, {@{[cycle](cycle%20graph.md) (annotation: vertices form a single closed loop of edges)}@}, and {@{[wheel graphs](wheel%20graph.md) (annotation: a cycle graph with one central hub vertex connected to every rim vertex)}@}.<sup>[\[27\]](#^ref-27)</sup>

### parallel and distributed algorithms

For {@{fixed integers 2 ≤ _χ_ ≤ _c_}@} and {@{a graph with [chromatic number](chromatic%20number.md#chromatic%20number) _χ_}@}, let {@{$\alpha = \left\lfloor \frac{c - 1}{\chi - 1} \right\rfloor$}@}. {@{A deterministic algorithm}@} in {@{the LOCAL model}@} can find {@{a proper _c_-coloring in $\tilde O(n^{1/\alpha})$ rounds}@}, that is, {@{$n^{1/\alpha}$ rounds up to polylogarithmic factors}@}. When {@{_c_ and _χ_ are constants}@}, this is {@{optimal up to those factors}@}: for every {@{sufficiently large _n_ there is an _n_-vertex _χ_-chromatic graph}@} on which any {@{algorithm that succeeds with constant probability needs $\Omega(n^{1/\alpha})$ rounds}@}. {@{The lower bound is proved}@} in {@{a non-signaling model}@} that covers {@{randomized algorithms and quantum distributed algorithms}@}, including those whose {@{nodes share an entangled state in advance}@}. {@{Quantum communication}@} can therefore {@{speed up this problem by at most a polylogarithmic factor}@}.<sup>[\[28\]](#^ref-28)</sup>

In {@{the field of [distributed algorithms](distributed%20algorithm.md)}@}, {@{graph coloring is closely related}@} to {@{the problem of [symmetry breaking](symmetry%20breaking.md)}@}. {@{The current state-of-the-art randomized algorithms}@} are {@{faster for sufficiently large maximum degree Δ than deterministic algorithms}@}. {@{The fastest randomized algorithms}@} employ {@{the [multi-trials technique](multi-trials%20technique.md) by Schneider and Wattenhofer}@}.<sup>[\[29\]](#^ref-29)</sup>

In {@{a [symmetric graph](symmetric%20graph.md), a [deterministic](deterministic%20algorithm.md) distributed algorithm}@} cannot {@{find a proper vertex coloring}@}. {@{Some auxiliary information is needed}@} in order to {@{break symmetry}@}. {@{A standard assumption}@} is that {@{initially each node has a _unique identifier_}@}, for example, from {@{the set {1, 2, ..., _n_}<!-- flashcard separator -->}@}. Put otherwise, we assume that {@{we are given an _n_-coloring}@}. The challenge is to {@{_reduce_ the number of colors from _n_ to, e.g., Δ + 1}@}. {@{The more colors are employed, e.g. _O_\(Δ\) instead of Δ + 1}@}, {@{the fewer communication rounds are required}@}.<sup>[\[29\]](#^ref-29)</sup>

{@{A straightforward distributed version}@} of {@{the greedy algorithm for \(Δ + 1\)-coloring}@} requires {@{Θ\(_n_\) communication rounds in the worst case}@} – information may {@{need to be propagated from one side of the network to another side}@}.

{@{The simplest interesting case}@} is {@{an _n_-[cycle](cycle%20graph.md)}@}. {@{Richard Cole and [Uzi Vishkin](Uzi%20Vishkin.md)<sup>[\[30\]](#^ref-30)</sup> show that there is a distributed algorithm}@} that reduces {@{the number of colors from _n_ to _O_\(log _n_\) in one synchronous communication step}@}. By {@{iterating the same procedure}@}, it is possible to obtain {@{a 3-coloring of an _n_-cycle}@} in {@{_O_\([log\*](iterated%20logarithm.md) _n_\) communication steps}@} \(assuming that we have {@{unique node identifiers}@}\).

{@{The function [log\*](iterated%20logarithm.md), [iterated logarithm](iterated%20logarithm.md)}@}, is {@{an extremely slowly growing function, "almost constant"}@}. Hence {@{the result by Cole and Vishkin}@} raised the question of {@{whether there is a _constant-time_ distributed algorithm for 3-coloring an _n_-cycle}@}. {@{[Linial \(1992\)](#CITEREFLinial1992) showed that this is not possible}@}: any {@{deterministic distributed algorithm requires Ω\([log\*](iterated%20logarithm.md) _n_\) communication steps}@} to reduce {@{an _n_-coloring to a 3-coloring in an _n_-cycle}@}.

{@{The technique by Cole and Vishkin}@} can be applied in {@{arbitrary bounded-degree graphs}@} as well; {@{the running time}@} is {@{poly\(Δ\) + _O_\([log\*](iterated%20logarithm.md) _n_\)}@}.<sup>[\[31\]](#^ref-31)</sup> {@{The technique was extended}@} to {@{[unit disk graphs](unit%20disk%20graph.md) by Schneider and Wattenhofer}@}.<sup>[\[32\]](#^ref-32)</sup> {@{The fastest deterministic algorithms for \(Δ + 1\)-coloring}@} for {@{small Δ are due to Leonid Barenboim, Michael Elkin and Fabian Kuhn}@}.<sup>[\[33\]](#^ref-33)</sup> {@{The algorithm by Barenboim et al. runs}@} in {@{time _O_\(Δ\) + [log\*](iterated%20logarithm.md)\(_n_\)/2}@}, which is {@{optimal in terms of _n_}@} since {@{the constant factor 1/2 cannot be improved due to Linial's lower bound}@}. {@{[Panconesi & Srinivasan \(1996\)](#CITEREFPanconesiSrinivasan1996) use network decompositions}@} to compute {@{a Δ+1 coloring}@} in {@{time $2 ^{O\left(\sqrt{\log n}\right)}$}@}.

{@{The problem of edge coloring}@} has also been {@{studied in the distributed model}@}. {@{[Panconesi & Rizzi \(2001\)](#CITEREFPanconesiRizzi2001) achieve a \(2Δ − 1\)-coloring}@} in {@{_O_\(Δ + [log\*](iterated%20logarithm.md) _n_\) time in this model}@}. {@{The lower bound for distributed vertex coloring due to [Linial \(1992\)](#CITEREFLinial1992)}@} applies to {@{the distributed edge coloring problem as well}@}.

### decentralized algorithms

{@{Decentralized algorithms}@} are ones where {@{no [message passing](message%20passing.md) is allowed}@} \(in contrast to {@{distributed algorithms where local message passing takes place}@}\), and {@{efficient decentralized algorithms exist}@} that will {@{color a graph if a proper coloring exists}@}. These assume that {@{a vertex is able to sense}@} whether {@{any of its neighbors are using the same color as the vertex}@} i.e., {@{whether a local conflict exists}@}. This is {@{a mild assumption in many applications}@} e.g. in {@{wireless channel allocation}@} it is {@{usually reasonable to assume that a station}@} will be able to {@{detect whether other interfering transmitters are using the same channel}@} \(e.g. by {@{measuring the SINR}@}\). {@{This sensing information}@} is {@{sufficient to allow algorithms based on learning automata}@} to find {@{a proper graph coloring with probability one}@}.<sup>[\[34\]](#^ref-34)</sup>

### computational complexity

Graph coloring is {@{computationally hard}@}. It is {@{[NP-complete](NP-complete.md) to decide if a given graph admits a _k_-coloring}@} for {@{a given _k_ except for the cases _k_ ∈ {0,1,2}<!-- flashcard separator -->}@}. In particular, it is {@{NP-hard to compute the chromatic number}@}.<sup>[\[35\]](#^ref-35)</sup> {@{The 3-coloring problem}@} remains {@{NP-complete even on 4-regular [planar graphs](planar%20graph.md)}@}.<sup>[\[36\]](#^ref-36)</sup> On {@{graphs with maximal degree 3 or less}@}, however, {@{[Brooks' theorem](Brooks'%20theorem.md)}@} implies that {@{the 3-coloring problem can be solved in linear time}@}. (annotation: By {@{Brooks' theorem}@}, every {@{connected graph of max degree $\le 3$ is 3-colorable unless it is $K_4$}@}, so you can decide {@{3-colorability simply by checking each connected component for a $K_4$ in linear time}@}.) Further, for every {@{_k_ \> 3, a _k_-coloring of a planar graph exists}@} by {@{the [four color theorem](four%20color%20theorem.md)}@}, and it is possible to {@{find such a coloring in polynomial time}@}. However, {@{finding the [lexicographically](lexicographic%20order.md) smallest 4-coloring}@} of {@{a planar graph is NP-complete}@}.<sup>[\[37\]](#^ref-37)</sup> (annotation: For {@{a given fixed vertex order $(v_1, \dots, v_n)$}@}, it means finding {@{the valid coloring whose color tuple $(c(v_1), \dots, c(v_n))$ comes first lexicographically}@}.)

{@{The best known [approximation algorithm](approximation%20algorithm.md)}@} computes {@{a coloring of size at most}@} within {@{a factor _O_\(_n_\(log log _n_\)<sup>2</sup>\(log n\)<sup>−3</sup>\) of the chromatic number}@}.<sup>[\[38\]](#^ref-38)</sup> For all {@{_ε_ \> 0, approximating the chromatic number}@} within {@{_n_<sup>1−<!-- markdown separator -->_ε_</sup> is [NP-hard](NP-hard.md)}@}.<sup>[\[39\]](#^ref-39)</sup>

It is also {@{NP-hard to color a 3-colorable graph}@} with {@{5 colors}@},<sup>[\[40\]](#^ref-40)</sup> {@{4-colorable graph with 7 colours}@},<sup>[\[40\]](#^ref-40)</sup> and {@{a _k_-colorable graph with $\textstyle\binom k {\lfloor k/2 \rfloor} - 1$ colors for _k_ ≥ 5}@}.<sup>[\[41\]](#^ref-41)</sup>

Computing {@{the coefficients of the chromatic polynomial}@} is {@{[\#P-hard](sharp-P-complete.md)}@}. In fact, even {@{computing the value of $\chi(G,k)$}@} is {@{\#P-hard at any [rational point](rational%20point.md) _k_ except for _k_ = 1 and _k_ = 2}@}.<sup>[\[42\]](#^ref-42)</sup> There is {@{no [FPRAS](FPRAS.md) (annotation: fully polynomial-time randomized approximation scheme)}@} for evaluating {@{the chromatic polynomial at any rational point _k_ ≥ 1.5 except for _k_ = 2}@} unless {@{[NP](NP%20(complexity).md) = [RP](RP%20(complexity).md)}@}.<sup>[\[43\]](#^ref-43)</sup>

For {@{edge coloring, the proof of Vizing's result}@} gives {@{an algorithm that uses at most Δ+1 colors}@}. However, deciding {@{between the two candidate values for the edge chromatic number is NP-complete}@}.<sup>[\[44\]](#^ref-44)</sup> In terms of {@{approximation algorithms, Vizing's algorithm}@} shows that {@{the edge chromatic number can be approximated to within 4/3}@}, and {@{the hardness result}@} shows that no {@{\(4/3 − _ε_\)-algorithm exists for any _ε \> 0_ unless [P = NP](P%20=%20NP.md)}@}. These are among {@{the oldest results in the literature of approximation algorithms}@}, even though {@{neither paper makes explicit use of that notion}@}.<sup>[\[45\]](#^ref-45)</sup>

## applications

### scheduling

{@{Vertex coloring models}@} to {@{a number of [scheduling problems](scheduling%20(computing).md)}@}.<sup>[\[46\]](#^ref-46)</sup> In {@{the cleanest form}@}, a given {@{set of jobs need to be assigned to time slots}@}, each {@{job requires one such slot}@}. Jobs can be {@{scheduled in any order}@}, but {@{pairs of jobs may be in _conflict_}@} in the sense that they {@{may not be assigned to the same time slot}@}, for example because they {@{both rely on a shared resource}@}. {@{The corresponding graph}@} contains {@{a vertex for every job and an edge for every conflicting pair of jobs}@}. {@{The chromatic number of the graph}@} is exactly {@{the minimum _makespan_}@}, {@{the optimal time to finish all jobs without conflicts}@}.

{@{Details of the scheduling problem}@} define {@{the structure of the graph}@}. For example, when assigning {@{aircraft to flights}@}, {@{the resulting conflict graph}@} is {@{an [interval graph](interval%20graph.md)}@}, (annotation: Vertices represent {@{real-line intervals}@}, with an edge {@{between two vertices whenever their intervals overlap}@}.) so {@{the coloring problem can be solved efficiently}@}. In {@{[bandwidth allocation](bandwidth%20allocation.md) to radio stations}@}, {@{the resulting conflict graph}@} is {@{a [unit disk graph](unit%20disk%20graph.md)}@}, (annotation: Vertices represent {@{points in the plane}@}, with an edge {@{between two vertices whenever they lie within unit distance (overlapping unit disks)}@}.) so {@{the coloring problem is 3-approximable}@}.

### register allocation

- Main article: ::@:: [Register allocation](register%20allocation.md)

{@{A [compiler](compiler.md)}@} is {@{a [computer program](computer%20program.md) that translates one [computer language](computer%20language.md) into another}@}. To {@{improve the execution time of the resulting code}@}, {@{one of the techniques of [compiler optimization](compiler%20optimization.md)}@} is {@{[register allocation](register%20allocation.md)}@}, where {@{the most frequently used values of the compiled program}@} are {@{kept in the fast [processor registers](processor%20register.md)}@}. Ideally, {@{values are assigned to registers}@} so that they can {@{all reside in the registers when they are used}@}.

{@{The textbook approach to this problem}@} is to model it as {@{a graph coloring problem}@}.<sup>[\[47\]](#^ref-47)</sup> The compiler {@{constructs an _interference graph_}@}, where {@{vertices are variables}@} and an edge {@{connects two vertices if they are needed at the same time}@}. If {@{the graph can be colored with _k_ colors}@} then any {@{set of variables needed at the same time can be stored in at most _k_ registers}@}.

### other applications

{@{The problem of coloring a graph}@} arises in {@{many practical areas}@} such as {@{sports scheduling,<sup>[\[48\]](#^ref-48)</sup> designing seating plans,<sup>[\[49\]](#^ref-49)</sup> exam timetabling}@},<sup>[\[50\]](#^ref-50)</sup> {@{the scheduling of taxis,<sup>[\[51\]](#^ref-51)</sup> and solving [Sudoku](sudoku.md) puzzles}@}.<sup>[\[52\]](#^ref-52)</sup>

## other colorings

### Ramsey theory

- Main article: ::@:: [Ramsey theory](Ramsey%20theory.md)

{@{An important class of _improper_ coloring problems}@} is {@{studied in [Ramsey theory](Ramsey%20theory.md)}@}, where {@{the graph's edges are assigned to colors}@}, and there is {@{no restriction on the colors of incident edges}@}. {@{A simple example}@} is {@{the [theorem on friends and strangers](theorem%20on%20friends%20and%20strangers.md)}@}, which states that in {@{any coloring (annotation: using two colors) of the edges of $K_6$, the complete graph of six vertices}@}, there will be {@{a monochromatic triangle}@}; often illustrated by saying that {@{any group of six people either has three mutual strangers or three mutual acquaintances}@}. {@{Ramsey theory}@} is concerned with {@{generalisations of this idea to seek regularity amid disorder}@}, finding {@{general conditions for the existence of monochromatic subgraphs with given structure}@}.

### modular coloring

{@{Modular coloring}@} is {@{a type of graph coloring}@} in which {@{the color of each vertex is the sum of the colors of its adjacent vertices}@}.

Let {@{$k \ge 2$ be a number of colors}@} where $\mathbb{Z}_k$ is {@{the set of integers modulo $k$ consisting of the elements \(or colors\) $0,1,2, ..., k-2, k-1$}@}. First, we color each {@{vertex in $G$ using the elements of $\mathbb{Z}_k$}@}, allowing {@{two adjacent vertices to be assigned the same color}@}. In other words, we want {@{$c$ to be a coloring such that $c : V(G) \rarr \mathbb{Z}_k$}@} where {@{adjacent vertices can be assigned the same color}@}.

For each {@{vertex $v$ in $G$, the color sum of $v$, $\sigma(v)$}@}, is {@{the sum of all of the adjacent vertices to $v$ modulo $k$}@}. {@{The color sum of $v$}@} is denoted by {@{$$\sigma(v) = \sum_{u \in N(v)} c(u),$$}@} where $u$ is {@{an arbitrary vertex in the neighborhood of $v$, $N(v)$}@}. We then color each {@{vertex with the new coloring determined by the sum of the adjacent vertices}@}. {@{The graph $G$ has a modular $k$-coloring}@} if, for every {@{pair of adjacent vertices $a$ and $b$, $\sigma(a) \ne \sigma(b)$}@}. {@{The modular chromatic number of $G$, $mc(G)$}@}, is {@{the minimum value of $k$ such that there exists a modular $k$-coloring of $G$}@}.

For example, let there be {@{a vertex $v$<!-- markdown separator -->adjacent to vertices}@} with {@{the assigned colors $0, 1, 1$, and $3 \bmod 4$\(that is, $k=4$\)}@}. {@{The color sum}@} would be {@{$\sigma(v) = (0 + 1 + 1 + 3) \bmod 4 = 5 \bmod 4 = 1 \bmod{4}$}@}. This would be {@{the new color of vertex $v$}@}. We would {@{repeat this process for every vertex in $G$}@}. If {@{none of the adjacent vertices have equal color sums}@}, {@{$G$<!-- markdown separator -->has a modulo $4$<!-- markdown separator -->coloring}@}.

<!-- markdownlint-disable-next-line MD024 -->
### other colorings

<!-- markdownlint-disable-next-line MD036 -->
__[Adjacent-vertex-distinguishing-total coloring](adjacent-vertex-distinguishing-total%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; A total coloring with the additional restriction that any two adjacent vertices have different color sets (annotation: Every adjacent pair of vertices must differ in the combined set of colors formed by each vertex's own color and its incident edges' colors.)

<!-- markdownlint-disable-next-line MD036 -->
__[Acyclic coloring](acyclic%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; Every 2-chromatic subgraph is acyclic

<!-- markdownlint-disable-next-line MD036 -->
__[B-coloring](b-coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; Each color class contains a vertex that has a neighbor in all other color classes.

<!-- markdownlint-disable-next-line MD036 -->
__Bounded coloring__

&nbsp;&nbsp;&nbsp;&nbsp; A coloring in which the number of vertices per color is bounded

<!-- markdownlint-disable-next-line MD036 -->
__[Centered coloring](centered%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; Every connected [induced subgraph](induced%20subgraph.md) has a color that is used exactly once

<!-- markdownlint-disable-next-line MD036 -->
__[Circular coloring](circular%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; Motivated by task systems in which production proceeds in a cyclic way

<!-- markdownlint-disable-next-line MD036 -->
__[Cocoloring](cocoloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; An improper vertex coloring where every color class induces an independent set or a clique

<!-- markdownlint-disable-next-line MD036 -->
__[Complete coloring](complete%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; Every pair of colors appears on at least one edge (annotation: Compare with _exact coloring_ and _harmonious coloring_.)

<!-- markdownlint-disable-next-line MD036 -->
__[Defective coloring](defective%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; An improper vertex coloring where every color class induces a bounded degree subgraph.

<!-- markdownlint-disable-next-line MD036 -->
__[Distinguishing coloring](distinguishing%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; An improper vertex coloring that destroys all the symmetries of the graph

<!-- markdownlint-disable-next-line MD036 -->
__[Equitable coloring](equitable%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; The sizes of color classes differ by at most one

<!-- markdownlint-disable-next-line MD036 -->
__[Exact coloring](exact%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; Every pair of colors appears on exactly one edge (annotation: Compare with _complete coloring_ and _harmonious coloring_.)

<!-- markdownlint-disable-next-line MD036 -->
__[Fractional coloring](fractional%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; Vertices may have multiple colors, and on each edge the sum of the color parts of each vertex is not greater than one

<!-- markdownlint-disable-next-line MD036 -->
__[Hamiltonian coloring](Hamiltonian%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; Uses the length of the longest path between two vertices, also known as the detour distance

<!-- markdownlint-disable-next-line MD036 -->
__[Harmonious coloring](harmonious%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; Every pair of colors appears on at most one edge (annotation: Compare with _complete coloring_ and _exact coloring_.)

<!-- markdownlint-disable-next-line MD036 -->
__[Incidence coloring](incidence%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; Each adjacent incidence of vertex and edge is colored with distinct colors (annotation: An _incidence_ is a vertex-edge pair $(v, e)$ where vertex $v$ is an endpoint of edge $e$, and two incidences are _adjacent_ when they share a vertex, share an edge, or the edge connecting their two distinct vertices is itself one of the two edges.)

<!-- markdownlint-disable-next-line MD036 -->
__[Inherited vertex coloring](perfect%20matching.md#connection%20to%20graph%20coloring)__

&nbsp;&nbsp;&nbsp;&nbsp; A set of vertex colorings induced by perfect matchings of [edge-colored Graphs](edge%20coloring.md). (annotation: Each vertex takes the color of its endpoint on the unique edge incident to it in a perfect matching $M$. For example, on $C_4$ with opposite edges colored red and blue (and bi-colored edges assigning each endpoint its own side's color), $M_1=\{v_1v_2,v_3v_4\}$ induces $(R,R,R,R)$ while $M_2=\{v_2v_3,v_4v_1\}$ induces $(B,B,B,B)$.)

<!-- markdownlint-disable-next-line MD036 -->
__[Interval coloring](interval%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; A partition of vertices of an [ordered graph](ordered%20graph.md) into intervals such that two adjacent vertices in the same interval (annotation: ... are not allowed)

<!-- markdownlint-disable-next-line MD036 -->
__[Interval edge coloring](interval%20edge%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; A color of edges meeting in a common vertex must be contiguous \(unrelated to the above entry (annotation: on _interval coloring_)\)

<!-- markdownlint-disable-next-line MD036 -->
__[List coloring](list%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; Each vertex chooses from a list of colors (annotation: as opposed to a global list of colors for ordinary vertex coloring)

<!-- markdownlint-disable-next-line MD036 -->
__[List edge-coloring](list%20edge-coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; Each edge chooses from a list of colors (annotation: as opposed to a global list of colors for ordinary edge coloring)

<!-- markdownlint-disable-next-line MD036 -->
__[L\(_h_, _k_\)-coloring](L(h,%20k)-coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; Difference of colors at adjacent vertices is at least _h_ and difference of colors of vertices at a distance two is at least _k_. A particular case is [L\(2,1\)-coloring](L(2,1)-coloring.md). (annotation: The ordinary vertex coloring is a L\(1,0\)-coloring.)

<!-- markdownlint-disable-next-line MD036 -->
__[Oriented coloring](oriented%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; Takes into account orientation of edges of the graph (annotation: All arcs between any two color classes must point in the same direction (no reversed arcs between the same pair of colors).)

<!-- markdownlint-disable-next-line MD036 -->
__[Packing coloring](packing%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; The distance between any two vertices with the same color must be greater than the assigned color's value (annotation: Ordinary vertex coloring is the special case where every color gets assigned 1.)

<!-- markdownlint-disable-next-line MD036 -->
__[Path coloring](path%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; Models a routing problem in graphs (annotation: Path coloring assigns colors to a given set of paths in a graph so that any two paths sharing an edge receive different colors. The goal is to minimize the number of colors.)

<!-- markdownlint-disable-next-line MD036 -->
__[Radio coloring](radio%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; Sum of the distance between the vertices and the difference of their colors is greater than _k_ + 1, where _k_ is a positive integer. (annotation: Setting $k = 1$ forces adjacent vertices to have distinct colors ($\vert{}c(u)-c(v)\vert{} \ge 1$), recovering ordinary proper vertex coloring (though radio coloring minimizes the maximum label span rather than the number of distinct colors).)

<!-- markdownlint-disable-next-line MD036 -->
__[Rank coloring](rank%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; If two vertices have the same color _i_, then every path between them contain a vertex with color greater than _i_

<!-- markdownlint-disable-next-line MD036 -->
__[Subcoloring](subcoloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; An improper vertex coloring where every color class induces a union of cliques

<!-- markdownlint-disable-next-line MD036 -->
__[Sum coloring](sum%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; The criterion of minimalization is the sum of colors (annotation: subject to no two adjacent vertices having equal color)

<!-- markdownlint-disable-next-line MD036 -->
__[Star coloring](star%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; Every 2-chromatic subgraph is a disjoint collection of [stars](star%20(graph%20theory).md)

<!-- markdownlint-disable-next-line MD036 -->
__[Strong coloring](strong%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; Every color appears in every partition of equal size exactly once

<!-- markdownlint-disable-next-line MD036 -->
__[Strong edge coloring](strong%20edge%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; Edges are colored such that each color class induces a matching \(equivalent to coloring the square of the line graph\)

<!-- markdownlint-disable-next-line MD036 -->
__[_T_-coloring](T-coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; Absolute value of the difference between two colors of adjacent vertices must not belong to fixed set _T_ (annotation: Ordinary vertex coloring is the special case of _T_ containing 0 exactly.)

<!-- markdownlint-disable-next-line MD036 -->
__[Total coloring](total%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; Vertices and edges are colored

<!-- markdownlint-disable-next-line MD036 -->
__[Triangle-free edge coloring](monochromatic%20triangle.md)__

&nbsp;&nbsp;&nbsp;&nbsp; The edges are colored so that each color class forms a [triangle-free](triangle-free%20graph.md) subgraph

<!-- markdownlint-disable-next-line MD036 -->
__[Weak coloring](weak%20coloring.md)__

&nbsp;&nbsp;&nbsp;&nbsp; An improper vertex coloring where every non-isolated node has at least one neighbor with a different color

> __flashcards__
>
> - __[Adjacent-vertex-distinguishing-total coloring](adjacent-vertex-distinguishing-total%20coloring.md)__ ::@:: A total coloring with the additional restriction that any two adjacent vertices have different color sets (annotation: Every adjacent pair of vertices must differ in the combined set of colors formed by each vertex's own color and its incident edges' colors.)
> - __[Acyclic coloring](acyclic%20coloring.md)__ ::@:: Every 2-chromatic subgraph is acyclic
> - __[B-coloring](b-coloring.md)__ ::@:: Each color class contains a vertex that has a neighbor in all other color classes.
> - __Bounded coloring__ ::@:: A coloring in which the number of vertices per color is bounded
> - __[Centered coloring](centered%20coloring.md)__ ::@:: Every connected [induced subgraph](induced%20subgraph.md) has a color that is used exactly once
> - __[Circular coloring](circular%20coloring.md)__ ::@:: Motivated by task systems in which production proceeds in a cyclic way
> - __[Cocoloring](cocoloring.md)__ ::@:: An improper vertex coloring where every color class induces an independent set or a clique
> - __[Complete coloring](complete%20coloring.md)__ ::@:: Every pair of colors appears on at least one edge (annotation: Compare with _exact coloring_ and _harmonious coloring_.)
> - __[Defective coloring](defective%20coloring.md)__ ::@:: An improper vertex coloring where every color class induces a bounded degree subgraph.
> - __[Distinguishing coloring](distinguishing%20coloring.md)__ ::@:: An improper vertex coloring that destroys all the symmetries of the graph
> - __[Equitable coloring](equitable%20coloring.md)__ ::@:: The sizes of color classes differ by at most one
> - __[Exact coloring](exact%20coloring.md)__ ::@:: Every pair of colors appears on exactly one edge (annotation: Compare with _complete coloring_ and _harmonious coloring_.)
> - __[Fractional coloring](fractional%20coloring.md)__ ::@:: Vertices may have multiple colors, and on each edge the sum of the color parts of each vertex is not greater than one
> - __[Hamiltonian coloring](Hamiltonian%20coloring.md)__ ::@:: Uses the length of the longest path between two vertices, also known as the detour distance
> - __[Harmonious coloring](harmonious%20coloring.md)__ ::@:: Every pair of colors appears on at most one edge (annotation: Compare with _complete coloring_ and _exact coloring_.)
> - __[Incidence coloring](incidence%20coloring.md)__ ::@:: Each adjacent incidence of vertex and edge is colored with distinct colors (annotation: An _incidence_ is a vertex-edge pair $(v, e)$ where vertex $v$ is an endpoint of edge $e$, and two incidences are _adjacent_ when they share a vertex, share an edge, or the edge connecting their two distinct vertices is itself one of the two edges.)
> - __[Inherited vertex coloring](perfect%20matching.md#connection%20to%20graph%20coloring)__ ::@:: A set of vertex colorings induced by perfect matchings of [edge-colored Graphs](edge%20coloring.md). (annotation: Each vertex takes the color of its endpoint on the unique edge incident to it in a perfect matching $M$. For example, on $C_4$ with opposite edges colored red and blue (and bi-colored edges assigning each endpoint its own side's color), $M_1=\{v_1v_2,v_3v_4\}$ induces $(R,R,R,R)$ while $M_2=\{v_2v_3,v_4v_1\}$ induces $(B,B,B,B)$.)
> - __[Interval coloring](interval%20coloring.md)__ ::@:: A partition of vertices of an [ordered graph](ordered%20graph.md) into intervals such that two adjacent vertices in the same interval (annotation: ... are not allowed)
> - __[Interval edge coloring](interval%20edge%20coloring.md)__ ::@:: A color of edges meeting in a common vertex must be contiguous \(unrelated to the above entry (annotation: on _interval coloring_)\)
> - __[List coloring](list%20coloring.md)__ ::@:: Each vertex chooses from a list of colors (annotation: as opposed to a global list of colors for ordinary vertex coloring)
> - __[List edge-coloring](list%20edge-coloring.md)__ ::@:: Each edge chooses from a list of colors (annotation: as opposed to a global list of colors for ordinary edge coloring)
> - __[L\(_h_, _k_\)-coloring](L(h,%20k)-coloring.md)__ ::@:: Difference of colors at adjacent vertices is at least _h_ and difference of colors of vertices at a distance two is at least _k_. A particular case is [L\(2,1\)-coloring](L(2,1)-coloring.md). (annotation: The ordinary vertex coloring is a L\(1,0\)-coloring.)
> - __[Oriented coloring](oriented%20coloring.md)__ ::@:: Takes into account orientation of edges of the graph (annotation: All arcs between any two color classes must point in the same direction (no reversed arcs between the same pair of colors).)
> - __[Packing coloring](packing%20coloring.md)__ ::@:: The distance between any two vertices with the same color must be greater than the assigned color's value (annotation: Ordinary vertex coloring is the special case where every color gets assigned 1.)
> - __[Path coloring](path%20coloring.md)__ ::@:: Models a routing problem in graphs (annotation: Path coloring assigns colors to a given set of paths in a graph so that any two paths sharing an edge receive different colors. The goal is to minimize the number of colors.)
> - __[Radio coloring](radio%20coloring.md)__ ::@:: Sum of the distance between the vertices and the difference of their colors is greater than _k_ + 1, where _k_ is a positive integer. (annotation: Setting $k = 1$ forces adjacent vertices to have distinct colors ($\vert{}c(u)-c(v)\vert{} \ge 1$), recovering ordinary proper vertex coloring (though radio coloring minimizes the maximum label span rather than the number of distinct colors).)
> - __[Rank coloring](rank%20coloring.md)__ ::@:: If two vertices have the same color _i_, then every path between them contain a vertex with color greater than _i_
> - __[Subcoloring](subcoloring.md)__ ::@:: An improper vertex coloring where every color class induces a union of cliques
> - __[Sum coloring](sum%20coloring.md)__ ::@:: The criterion of minimalization is the sum of colors (annotation: subject to no two adjacent vertices having equal color)
> - __[Star coloring](star%20coloring.md)__ ::@:: Every 2-chromatic subgraph is a disjoint collection of [stars](star%20(graph%20theory).md)
> - __[Strong coloring](strong%20coloring.md)__ ::@:: Every color appears in every partition of equal size exactly once
> - __[Strong edge coloring](strong%20edge%20coloring.md)__ ::@:: Edges are colored such that each color class induces a matching \(equivalent to coloring the square of the line graph\)
> - __[_T_-coloring](T-coloring.md)__ ::@:: Absolute value of the difference between two colors of adjacent vertices must not belong to fixed set _T_ (annotation: Ordinary vertex coloring is the special case of _T_ containing 0 exactly.)
> - __[Total coloring](total%20coloring.md)__ ::@:: Vertices and edges are colored
> - __[Triangle-free edge coloring](monochromatic%20triangle.md)__ ::@:: The edges are colored so that each color class forms a [triangle-free](triangle-free%20graph.md) subgraph
> - __[Weak coloring](weak%20coloring.md)__ ::@:: An improper vertex coloring where every non-isolated node has at least one neighbor with a different color

{@{Coloring}@} can {@{also be considered}@} for {@{[signed graphs](signed%20graph.md) (annotation: each edge has a positive or negative sign) and [gain graphs](gain%20graph.md) (annotation: a generalization of a signed graph using elements of a group instead of positive or negative sign only)}@}.

## see also

- [Colored matroid](colored%20matroid.md)
- [Critical graph](critical%20graph.md)
- [Graph coloring game](graph%20coloring%20game.md)
- [Graph homomorphism](graph%20homomorphism.md)
- [Hajós construction](Hajós%20construction.md)
- [Mathematics of Sudoku](mathematics%20of%20sudoku.md)
- [Multipartite graph](multipartite%20graph.md)
- [Uniquely colorable graph](uniquely%20colorable%20graph.md)

## notes

1. <a id="CITEREFMacKenzie2004"></a> MacKenzie, Donald \(2004\). _Mechanizing Proof: Computing, Risk, and Trust_. MIT Press. p. 103. <a id="^ref-1"></a>^ref-1
2. M. Kubale, _History of graph coloring_, in [Kubale \(2004\)](#CITEREFKubale2004). <a id="^ref-2"></a>^ref-2
3. [van Lint & Wilson \(2001\)](#CITEREFvan%20LintWilson2001), Chap. 33. <a id="^ref-3"></a>^ref-3
4. [Jensen & Toft \(1995\)](#CITEREFJensenToft1995), p. 2. <a id="^ref-4"></a>^ref-4
5. <a id="CITEREFWeisstein"></a> Weisstein, Eric W. ["Chromatic Number"](https://mathworld.wolfram.com/ChromaticNumber.html). _mathworld.wolfram.com_. Retrieved 2025-02-09. <a id="^ref-5"></a>^ref-5
6. <a id="mwCXc"></a> Weisstein, Eric W. ["Euler Characteristic"](https://mathworld.wolfram.com/EulerCharacteristic.html). _mathworld.wolfram.com_. Retrieved 2025-02-09. <a id="^ref-6"></a>^ref-6
7. [Tutte \(1949\)](#CITEREFTutte1949) <a id="^ref-7"></a>^ref-7
8. [Tutte \(1954\)](#CITEREFTutte1954) <a id="^ref-8"></a>^ref-8
9. [Zhang \(1997\)](#CITEREFZhang1997) <a id="^ref-9"></a>^ref-9
10. [Brooks \(1941\)](#CITEREFBrooks1941). <a id="^ref-10"></a>^ref-10
11. [Descartes \(1947\)](#CITEREFDescartes1947). <a id="^ref-11"></a>^ref-11
12. [Scott & Seymour \(2020\)](#CITEREFScottSeymour2020). <a id="^ref-12"></a>^ref-12
13. [Pawlik et al. \(2014\)](#CITEREFPawlikKozikKrawczykLasoń2014). <a id="^ref-13"></a>^ref-13
14. [Erdős \(1959\)](#CITEREFErdős1959). <a id="^ref-14"></a>^ref-14
15. [Björklund, Husfeldt & Koivisto \(2009\)](#CITEREFBjörklundHusfeldtKoivisto2009), p. 550. <a id="^ref-15"></a>^ref-15
16. [Lawler \(1976\)](#CITEREFLawler1976). <a id="^ref-16"></a>^ref-16
17. [Yates \(1937\)](#CITEREFYates1937), p. 66-67. <a id="^ref-17"></a>^ref-17
18. [Knuth \(1997\)](#CITEREFKnuth1997), Chapter 4.6.4, pp. 501-502. <a id="^ref-18"></a>^ref-18
19. [Koivisto \(2004\)](#CITEREFKoivisto2004), pp. 45, 96–103. <a id="^ref-19"></a>^ref-19
20. [Beigel & Eppstein \(2005\)](#CITEREFBeigelEppstein2005). <a id="^ref-20"></a>^ref-20
21. [Fomin, Gaspers & Saurabh \(2007\)](#CITEREFFominGaspersSaurabh2007). <a id="^ref-21"></a>^ref-21
22. [Zamir \(2021\)](#CITEREFZamir2021). <a id="^ref-22"></a>^ref-22
23. [Wilf \(1986\)](#CITEREFWilf1986). <a id="^ref-23"></a>^ref-23
24. [Sekine, Imai & Tani \(1995\)](#CITEREFSekineImaiTani1995). <a id="^ref-24"></a>^ref-24
25. [Welsh & Powell \(1967\)](#CITEREFWelshPowell1967). <a id="^ref-25"></a>^ref-25
26. [Brélaz \(1979\)](#CITEREFBrélaz1979). <a id="^ref-26"></a>^ref-26
27. [Lewis \(2021\)](#CITEREFLewis2021). <a id="^ref-27"></a>^ref-27
28. [Coiteux-Roy et al. \(2024\)](#CITEREFCoiteux-Royd'AmoreGajjalaKuhn2024). <a id="^ref-28"></a>^ref-28
29. [Schneider & Wattenhofer \(2010\)](#CITEREFSchneiderWattenhofer2010). <a id="^ref-29"></a>^ref-29
30. [Cole & Vishkin \(1986\)](#CITEREFColeVishkin1986), see also [Cormen, Leiserson & Rivest \(1990](#CITEREFCormenLeisersonRivest1990), Section 30.5\). <a id="^ref-30"></a>^ref-30
31. [Goldberg, Plotkin & Shannon \(1988\)](#CITEREFGoldbergPlotkinShannon1988). <a id="^ref-31"></a>^ref-31
32. [Schneider & Wattenhofer \(2008\)](#CITEREFSchneiderWattenhofer2008). <a id="^ref-32"></a>^ref-32
33. [Barenboim & Elkin \(2009\)](#CITEREFBarenboimElkin2009); [Kuhn \(2009\)](#CITEREFKuhn2009). <a id="^ref-33"></a>^ref-33
34. E.g. see [Leith & Clifford \(2006\)](#CITEREFLeithClifford2006) and [Duffy, O'Connell & Sapozhnikov \(2008\)](#CITEREFDuffyO'ConnellSapozhnikov2008). <a id="^ref-34"></a>^ref-34
35. [Garey, Johnson & Stockmeyer \(1974\)](#CITEREFGareyJohnsonStockmeyer1974); [Garey & Johnson \(1979\)](#CITEREFGareyJohnson1979). <a id="^ref-35"></a>^ref-35
36. [Dailey \(1980\)](#CITEREFDailey1980). <a id="^ref-36"></a>^ref-36
37. [Khuller & Vazirani \(1991\)](#CITEREFKhullerVazirani1991). <a id="^ref-37"></a>^ref-37
38. [Halldórsson \(1993\)](#CITEREFHalldórsson1993). <a id="^ref-38"></a>^ref-38
39. [Zuckerman \(2007\)](#CITEREFZuckerman2007). <a id="^ref-39"></a>^ref-39
40. [Bulín, Krokhin & Opršal \(2019\)](#CITEREFBulínKrokhinOpršal2019). <a id="^ref-40"></a>^ref-40
41. [Wrochna & Živný \(2020\)](#CITEREFWrochnaŽivný2020). <a id="^ref-41"></a>^ref-41
42. [Jaeger, Vertigan & Welsh \(1990\)](#CITEREFJaegerVertiganWelsh1990). <a id="^ref-42"></a>^ref-42
43. [Goldberg & Jerrum \(2008\)](#CITEREFGoldbergJerrum2008). <a id="^ref-43"></a>^ref-43
44. [Holyer \(1981\)](#CITEREFHolyer1981). <a id="^ref-44"></a>^ref-44
45. [Crescenzi & Kann \(1998\)](#CITEREFCrescenziKann1998). <a id="^ref-45"></a>^ref-45
46. [Marx \(2004\)](#CITEREFMarx2004). <a id="^ref-46"></a>^ref-46
47. [Chaitin \(1982\)](#CITEREFChaitin1982). <a id="^ref-47"></a>^ref-47
48. [Lewis \(2021\)](#CITEREFLewis2021), pp. 221–246, Chapter 8: Designing sports leagues. <a id="^ref-48"></a>^ref-48
49. [Lewis \(2021\)](#CITEREFLewis2021), pp. 203–220, Chapter 7: Designing seating plans. <a id="^ref-49"></a>^ref-49
50. [Lewis \(2021\)](#CITEREFLewis2021), pp. 247–276, Chapter 9: Designing university timetables. <a id="^ref-50"></a>^ref-50
51. [Lewis \(2021\)](#CITEREFLewis2021), pp. 5–6, Section 1.1.3: Scheduling taxis. <a id="^ref-51"></a>^ref-51
52. [Lewis \(2021\)](#CITEREFLewis2021), pp. 172–179, Section 6.4: Latin squares and sudoku puzzles. <a id="^ref-52"></a>^ref-52

## references

This text incorporates [content](https://en.wikipedia.org/wiki/graph_coloring) from [Wikipedia](Wikipedia.md) available under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license.

- <a id="CITEREFBarenboimElkin2009"></a> Barenboim, L.; Elkin, M. \(2009\), "Distributed \(Δ + 1\)-coloring in linear \(in Δ\) time", _Proceedings of the 41st [Symposium on Theory of Computing](Symposium%20on%20Theory%20of%20Computing.md)_, pp. 111–120, [arXiv](ArXiv%20(identifier).md):[0812.1379](https://arxiv.org/abs/0812.1379), [doi](doi%20(identifier).md):[10.1145/1536414.1536432](https://doi.org/10.1145%2F1536414.1536432), [ISBN](ISBN%20(identifier).md) [978-1-60558-506-2](https://en.wikipedia.org/wiki/Special:BookSources/978-1-60558-506-2), [S2CID](S2CID%20(identifier).md#S2CID) [13446345](https://api.semanticscholar.org/CorpusID:13446345)
- <a id="CITEREFBeigelEppstein2005"></a> Beigel, R.; [Eppstein, D.](David%20Eppstein.md) \(2005\), "3-coloring in time _O_\(1.3289<sup>_n_</sup>\)", _[Journal of Algorithms](Journal%20of%20Algorithms.md#resignation%20of%20editorial%20boards)_, __54__ \(2\)\): 168–204, [arXiv](ArXiv%20(identifier).md):[cs/0006046](https://arxiv.org/abs/cs/0006046), [doi](doi%20(identifier).md):[10.1016/j.jalgor.2004.06.008](https://doi.org/10.1016%2Fj.jalgor.2004.06.008), [S2CID](S2CID%20(identifier).md#S2CID) [1209067](https://api.semanticscholar.org/CorpusID:1209067)
- <a id="CITEREFBjörklundHusfeldtKoivisto2009"></a> Björklund, A.; Husfeldt, T.; Koivisto, M. \(2009\), "Set partitioning via inclusion–exclusion", _[SIAM Journal on Computing](SIAM%20Journal%20on%20Computing.md)_, __39__ \(2\): 546–563, [doi](doi%20(identifier).md):[10.1137/070683933](https://doi.org/10.1137%2F070683933)
- <a id="CITEREFBrélaz1979"></a> [Brélaz, D.](Daniel%20Brélaz.md) \(1979\), "New methods to color the vertices of a graph", _[Communications of the ACM](Communications%20of%20the%20ACM.md)_, __22__ \(4\): 251–256, [doi](doi%20(identifier).md):[10.1145/359094.359101](https://doi.org/10.1145%2F359094.359101), [S2CID](S2CID%20(identifier).md#S2CID) [14838769](https://api.semanticscholar.org/CorpusID:14838769)
- <a id="CITEREFBrooks1941"></a> [Brooks, R. L.](R.%20Leonard%20Brooks.md) \(1941\), "On colouring the nodes of a network", _[Proceedings of the Cambridge Philosophical Society](Proceedings%20of%20the%20Cambridge%20Philosophical%20Society.md)_, __37__ \(2\): 194–197, [Bibcode](bibcode%20(identifier).md):[1941PCPS...37..194B](https://scixplorer.org/abs/1941PCPS...37..194B), [doi](doi%20(identifier).md):[10.1017/S030500410002168X](https://doi.org/10.1017%2FS030500410002168X), [S2CID](S2CID%20(identifier).md#S2CID) [209835194](https://api.semanticscholar.org/CorpusID:209835194)
- <a id="CITEREFde BruijnErdős1951"></a> [de Bruijn, N. G.](Nicolaas%20Govert%20de%20Bruijn.md); [Erdős, P.](Paul%20Erdős.md) \(1951\), ["A colour problem for infinite graphs and a problem in the theory of relations"](https://web.archive.org/web/20160310003706/http://www.math-inst.hu/~p_erdos/1951-01.pdf) \(PDF\), _Nederl. Akad. Wetensch. Proc. Ser. A_, __54__: 371–373, [doi](doi%20(identifier).md):[10.1016/S1385-7258\(51\)50053-7](https://doi.org/10.1016%2FS1385-7258%2851%2950053-7), archived from [the original](http://www.math-inst.hu/~p_erdos/1951-01.pdf) \(PDF\) on 2016-03-10, retrieved 2009-05-16 \(= _Indag. Math._ __13__\)
- <a id="CITEREFBulínKrokhinOpršal2019"></a> Bulín, J.; Krokhin, A.; Opršal, J. \(2019\), "Algebraic approach to promise constraint satisfaction", _Proceedings of the 51st Annual ACM SIGACT Symposium on the Theory of Computing_, pp. 602–613, [arXiv](ArXiv%20(identifier).md):[1811.00970](https://arxiv.org/abs/1811.00970), [doi](doi%20(identifier).md):[10.1145/3313276.3316300](https://doi.org/10.1145%2F3313276.3316300), [ISBN](ISBN%20(identifier).md) [978-1-4503-6705-9](https://en.wikipedia.org/wiki/Special:BookSources/978-1-4503-6705-9)
- <a id="CITEREFBurling1965"></a> Burling, James Perkins \(1965\), _On coloring problems of families of prototypes_ \(PhD thesis\), Boulder: University of Colorado
- <a id="CITEREFByskov2004"></a> Byskov, J.M. \(2004\), "Enumerating maximal independent sets with applications to graph colouring", _Operations Research Letters_, __32__ \(6\): 547–556, [doi](doi%20(identifier).md):[10.1016/j.orl.2004.03.002](https://doi.org/10.1016%2Fj.orl.2004.03.002)
- <a id="CITEREFChaitin1982"></a> Chaitin, G. J. \(1982\), "Register allocation & spilling via graph colouring", _[Proc. 1982 SIGPLAN Symposium on Compiler Construction](SIGPLAN%20Symposium%20on%20Compiler%20Construction.md)_, pp. 98–105, [doi](doi%20(identifier).md):[10.1145/800230.806984](https://doi.org/10.1145%2F800230.806984), [ISBN](ISBN%20(identifier).md) [0-89791-074-5](https://en.wikipedia.org/wiki/Special:BookSources/0-89791-074-5), [S2CID](S2CID%20(identifier).md#S2CID) [16872867](https://api.semanticscholar.org/CorpusID:16872867)
- <a id="CITEREFCoiteux-Royd'AmoreGajjalaKuhn2024"></a> Coiteux-Roy, Xavier; d'Amore, Francesco; Gajjala, Rishikesh; Kuhn, Fabian; Le Gall, François; Lievonen, Henrik; Modanese, Augusto; Renou, Marc-Olivier; Schmid, Gustav; Suomela, Jukka \(2024\), "No distributed quantum advantage for approximate graph coloring", _Proceedings of the 56th Annual ACM Symposium on Theory of Computing \(STOC 2024\)_, Association for Computing Machinery, pp. 1901–1910, [arXiv](ArXiv%20(identifier).md):[2307.09444](https://arxiv.org/abs/2307.09444), [doi](doi%20(identifier).md):[10.1145/3618260.3649679](https://doi.org/10.1145%2F3618260.3649679), [ISBN](ISBN%20(identifier).md) [979-8-4007-0383-6](https://en.wikipedia.org/wiki/Special:BookSources/979-8-4007-0383-6)
- <a id="CITEREFColeVishkin1986"></a> Cole, R.; Vishkin, U. \(1986\), "Deterministic coin tossing with applications to optimal parallel list ranking", _[Information and Control](Information%20and%20Control.md)_, __70__ \(1\): 32–53, [doi](doi%20(identifier).md):[10.1016/S0019-9958\(86\)80023-7](https://doi.org/10.1016%2FS0019-9958%2886%2980023-7)
- <a id="CITEREFCormenLeisersonRivest1990"></a> Cormen, T. H.; Leiserson, C. E.; Rivest, R. L. \(1990\), _[Introduction to Algorithms](Introduction%20to%20Algorithms.md)_ \(1st ed.\), The MIT Press, [Bibcode](bibcode%20(identifier).md):[1990ita..book.....C](https://scixplorer.org/abs/1990ita..book.....C)
- <a id="CITEREFCrescenziKann1998"></a> Crescenzi, P.; Kann, V. \(December 1998\), "How to find the best approximation results – a follow-up to Garey and Johnson", _[ACM SIGACT News](ACM%20SIGACT%20News.md#publications)_, __29__ \(4\): 90, [doi](doi%20(identifier).md):[10.1145/306198.306210](https://doi.org/10.1145%2F306198.306210), [S2CID](S2CID%20(identifier).md#S2CID) [15748200](https://api.semanticscholar.org/CorpusID:15748200)
- <a id="CITEREFDailey1980"></a> Dailey, D. P. \(1980\), "Uniqueness of colorability and colorability of planar 4-regular graphs are NP-complete", _[Discrete Mathematics](Discrete%20Mathematics%20(journal).md)_, __30__ \(3\): 289–293, [doi](doi%20(identifier).md):[10.1016/0012-365X\(80\)90236-8](https://doi.org/10.1016%2F0012-365X%2880%2990236-8)
- <a id="CITEREFDescartes1947"></a> [Descartes, Blanche](Blanche%20Descartes.md) \(April 1947\), "A three colour problem", _Eureka_, __21__
- <a id="CITEREFDuffyO'ConnellSapozhnikov2008"></a> Duffy, K.; O'Connell, N.; Sapozhnikov, A. \(2008\), ["Complexity analysis of a decentralised graph colouring algorithm"](http://www.hamilton.ie/ken_duffy/Downloads/cfl.pdf) \(PDF\), _Information Processing Letters_, __107__ \(2\): 60–63, [doi](doi%20(identifier).md):[10.1016/j.ipl.2008.01.002](https://doi.org/10.1016%2Fj.ipl.2008.01.002)
- <a id="CITEREFErdős1959"></a> [Erdős, Paul](Paul%20Erdős.md) \(1959\), "Graph theory and probability", _Canadian Journal of Mathematics_, __11__: 34–38, [doi](doi%20(identifier).md):[10.4153/CJM-1959-003-9](https://doi.org/10.4153%2FCJM-1959-003-9), [S2CID](S2CID%20(identifier).md#S2CID) [122784453](https://api.semanticscholar.org/CorpusID:122784453)
- <a id="CITEREFFawcett1978"></a> Fawcett, B. W. \(1978\), "On infinite full colourings of graphs", _[Can. J. Math.](Canadian%20Journal%20of%20Mathematics.md)_, __30__ \(3\): 455–457, [doi](doi%20(identifier).md):[10.4153/cjm-1978-039-8](https://doi.org/10.4153%2Fcjm-1978-039-8), [S2CID](S2CID%20(identifier).md#S2CID) [123812465](https://api.semanticscholar.org/CorpusID:123812465)
- <a id="CITEREFFominGaspersSaurabh2007"></a> [Fomin, F.V.](Fedor%20Fomin.md); Gaspers, S.; Saurabh, S. \(2007\), "Improved exact algorithms for counting 3- and 4-colorings", _Proc. 13th Annual International Conference, COCOON 2007_, [Lecture Notes in Computer Science](Lecture%20Notes%20in%20Computer%20Science.md), vol. 4598, Springer, pp. 65–74, [doi](doi%20(identifier).md):[10.1007/978-3-540-73545-8\_9](https://doi.org/10.1007%2F978-3-540-73545-8_9), [ISBN](ISBN%20(identifier).md) [978-3-540-73544-1](https://en.wikipedia.org/wiki/Special:BookSources/978-3-540-73544-1)
- <a id="CITEREFGareyJohnson1979"></a> [Garey, M. R.](Michael%20R.%20Garey.md); [Johnson, D. S.](David%20S.%20Johnson.md) \(1979\), _[Computers and Intractability: A Guide to the Theory of NP-Completeness](Computers%20and%20Intractability%5F%20A%20Guide%20to%20the%20Theory%20of%20NP-Completeness.md)_, W.H. Freeman, [ISBN](ISBN%20(identifier).md) [0-7167-1045-5](https://en.wikipedia.org/wiki/Special:BookSources/0-7167-1045-5)
- <a id="CITEREFGareyJohnsonStockmeyer1974"></a> [Garey, M. R.](Michael%20R.%20Garey.md); [Johnson, D. S.](David%20S.%20Johnson.md); [Stockmeyer, L.](Larry%20Stockmeyer.md) \(1974\), ["Some simplified NP-complete problems"](http://portal.acm.org/citation.cfm?id=803884), _Proceedings of the Sixth Annual ACM Symposium on Theory of Computing_, pp. 47–63, [doi](doi%20(identifier).md):[10.1145/800119.803884](https://doi.org/10.1145%2F800119.803884), [ISBN](ISBN%20(identifier).md) [978-1-4503-7423-1](https://en.wikipedia.org/wiki/Special:BookSources/978-1-4503-7423-1), [S2CID](S2CID%20(identifier).md#S2CID) [207693360](https://api.semanticscholar.org/CorpusID:207693360)
- <a id="CITEREFGoldbergJerrum2008"></a> [Goldberg, L. A.](Leslie%20Ann%20Goldberg.md); [Jerrum, M.](Mark%20Jerrum.md) \(July 2008\), "Inapproximability of the Tutte polynomial", _[Information and Computation](Information%20and%20Computation.md)_, __206__ \(7\): 908–929, [arXiv](ArXiv%20(identifier).md):[cs/0605140](https://arxiv.org/abs/cs/0605140), [doi](doi%20(identifier).md):[10.1016/j.ic.2008.04.003](https://doi.org/10.1016%2Fj.ic.2008.04.003), [S2CID](S2CID%20(identifier).md#S2CID) [53304001](https://api.semanticscholar.org/CorpusID:53304001)
- <a id="CITEREFGoldbergPlotkinShannon1988"></a> [Goldberg, A. V.](Andrew%20V.%20Goldberg.md); Plotkin, S. A.; Shannon, G. E. \(1988\), ["Parallel symmetry-breaking in sparse graphs"](https://docs.lib.purdue.edu/cgi/viewcontent.cgi?article=1613&context=cstech), _[SIAM Journal on Discrete Mathematics](SIAM%20Journal%20on%20Discrete%20Mathematics.md)_, __1__ \(4\): 434–446, [doi](doi%20(identifier).md):[10.1137/0401044](https://doi.org/10.1137%2F0401044)
- <a id="CITEREFHalldórsson1993"></a> Halldórsson, M. M. \(1993\), "A still better performance guarantee for approximate graph coloring", _Information Processing Letters_, __45__ \(1\): 19–23, [doi](doi%20(identifier).md):[10.1016/0020-0190\(93\)90246-6](https://doi.org/10.1016%2F0020-0190%2893%2990246-6)
- <a id="CITEREFHolyer1981"></a> Holyer, I. \(1981\), "The NP-completeness of edge-coloring", _[SIAM Journal on Computing](SIAM%20Journal%20on%20Computing.md)_, __10__ \(4\): 718–720, [doi](doi%20(identifier).md):[10.1137/0210055](https://doi.org/10.1137%2F0210055), [S2CID](S2CID%20(identifier).md#S2CID) [13131049](https://api.semanticscholar.org/CorpusID:13131049)
- <a id="CITEREFJaegerVertiganWelsh1990"></a> Jaeger, F.; Vertigan, D. L.; [Welsh, D. J. A.](Dominic%20Welsh.md) \(1990\), "On the computational complexity of the Jones and Tutte polynomials", _[Mathematical Proceedings of the Cambridge Philosophical Society](Mathematical%20Proceedings%20of%20the%20Cambridge%20Philosophical%20Society.md)_, __108__ \(1\): 35–53, [Bibcode](bibcode%20(identifier).md):[1990MPCPS.108...35J](https://scixplorer.org/abs/1990MPCPS.108...35J), [doi](doi%20(identifier).md):[10.1017/S0305004100068936](https://doi.org/10.1017%2FS0305004100068936), [S2CID](S2CID%20(identifier).md#S2CID) [121454726](https://api.semanticscholar.org/CorpusID:121454726)
- <a id="CITEREFJensenToft1995"></a> Jensen, T. R.; Toft, B. \(1995\), _Graph Coloring Problems_, Wiley-Interscience, New York, [ISBN](ISBN%20(identifier).md) [0-471-02865-7](https://en.wikipedia.org/wiki/Special:BookSources/0-471-02865-7)
- <a id="CITEREFKhullerVazirani1991"></a> Khuller, Samir; Vazirani, Vijay V. \(1991-09-30\), "Planar graph coloring is not self-reducible, assuming P ≠ NP", _Theoretical Computer Science_, __88__ \(1\): 183–189, [doi](doi%20(identifier).md):[10.1016/0304-3975\(91\)90081-C](https://doi.org/10.1016%2F0304-3975%2891%2990081-C), [ISSN](ISSN%20(identifier).md) [0304-3975](https://search.worldcat.org/issn/0304-3975)
- <a id="CITEREFKnuth1997"></a> [Knuth, Donald Ervin](Donald%20Knuth.md) \(1997\), _Seminumerical Algorithms_, [The Art of Computer Programming](The%20Art%20of%20Computer%20Programming.md), vol. 2 \(3rd ed.\), Reading/MA: Addison-Wesley, [ISBN](ISBN%20(identifier).md) [0-201-89684-2](https://en.wikipedia.org/wiki/Special:BookSources/0-201-89684-2)
- <a id="CITEREFKoivisto2004"></a> Koivisto, Mikko \(Jan 2004\), [_Sum-Product Algorithms for the Analysis of Genetic Risks_](https://helda.helsinki.fi/handle/10138/21365) \(Ph.D. thesis\), Dept. CS Ser. Pub. A, vol. A-2004-1, University of Helsinki, [ISBN](ISBN%20(identifier).md) [952-10-1578-0](https://en.wikipedia.org/wiki/Special:BookSources/952-10-1578-0)
- <a id="CITEREFKubale2004"></a> Kubale, M. \(2004\), _Graph Colorings_, American Mathematical Society, [ISBN](ISBN%20(identifier).md) [0-8218-3458-4](https://en.wikipedia.org/wiki/Special:BookSources/0-8218-3458-4)
- <a id="CITEREFKuhn2009"></a> Kuhn, F. \(2009\), "Weak graph colorings: distributed algorithms and applications", _Proceedings of the 21st [Symposium on Parallelism in Algorithms and Architectures](Symposium%20on%20Parallelism%20in%20Algorithms%20and%20Architectures.md)_, pp. 138–144, [doi](doi%20(identifier).md):[10.1145/1583991.1584032](https://doi.org/10.1145%2F1583991.1584032), [ISBN](ISBN%20(identifier).md) [978-1-60558-606-9](https://en.wikipedia.org/wiki/Special:BookSources/978-1-60558-606-9), [S2CID](S2CID%20(identifier).md#S2CID) [8857534](https://api.semanticscholar.org/CorpusID:8857534)
- <a id="CITEREFLawler1976"></a> [Lawler, E.L.](Eugene%20Lawler.md) \(1976\), ["A note on the complexity of the chromatic number problem"](https://inria.hal.science/hal-04716389), _[Information Processing Letters](Information%20Processing%20Letters.md)_, __5__ \(3\): 66–67, [doi](doi%20(identifier).md):[10.1016/0020-0190\(76\)90065-X](https://doi.org/10.1016%2F0020-0190%2876%2990065-X)
- <a id="CITEREFLeithClifford2006"></a> Leith, D.J.; Clifford, P. \(2006\), ["A self-managed distributed channel selection algorithm for WLAN"](http://www.hamilton.ie/peterc/downloads/rawnet06.pdf) \(PDF\), _Proc. RAWNET 2006, Boston, MA_, retrieved 2016-03-03
- <a id="CITEREFLewis2016"></a> Lewis, R. M. R. \(2016\), [_A Guide to Graph Colouring: Algorithms and Applications_](https://www.springer.com/gb/book/9783319257280), Springer International Publishing, [ISBN](ISBN%20(identifier).md) [978-3-319-25728-0](https://en.wikipedia.org/wiki/Special:BookSources/978-3-319-25728-0)
- <a id="CITEREFLewis2021"></a> Lewis, R. M. R. \(2021\), [_Guide to Graph Colouring_](https://link.springer.com/book/10.1007/978-3-030-81054-2), Texts in Computer Science, Cham: Springer, [doi](doi%20(identifier).md):[10.1007/978-3-030-81054-2](https://doi.org/10.1007%2F978-3-030-81054-2), [ISBN](ISBN%20(identifier).md) [978-3-030-81053-5](https://en.wikipedia.org/wiki/Special:BookSources/978-3-030-81053-5), [S2CID](S2CID%20(identifier).md#S2CID) [57188465](https://api.semanticscholar.org/CorpusID:57188465)
- <a id="CITEREFLinial1992"></a> [Linial, N.](Nati%20Linial.md) \(1992\), "Locality in distributed graph algorithms", _[SIAM Journal on Computing](SIAM%20Journal%20on%20Computing.md)_, __21__ \(1\): 193–201, [doi](doi%20(identifier).md):[10.1137/0221015](https://doi.org/10.1137%2F0221015)
- <a id="CITEREFvan LintWilson2001"></a> van Lint, J. H.; Wilson, R. M. \(2001\), _A Course in Combinatorics_ \(2nd ed.\), Cambridge University Press, [ISBN](ISBN%20(identifier).md) [0-521-80340-3](https://en.wikipedia.org/wiki/Special:BookSources/0-521-80340-3)
- <a id="CITEREFMarx2004"></a> Marx, Dániel \(2004\), "Graph colouring problems and their applications in scheduling", _Periodica Polytechnica, Electrical Engineering_, vol. 48, pp. 11–16, [CiteSeerX](CiteSeerX%20(identifier).md) [10.1.1.95.4268](https://citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.95.4268) `{{[citation](https://en.wikipedia.org/wiki/Template:Citation)}}`: Cite uses deprecated parameter `|citeseerx=` \([help](https://en.wikipedia.org/wiki/Help:CS1%20errors#deprecated_params)\)
- <a id="CITEREFMycielski1955"></a> [Mycielski, J.](Jan%20Mycielski.md) \(1955\), ["Sur le coloriage des graphes"](http://matwbn.icm.edu.pl/ksiazki/cm/cm3/cm3119.pdf) \(PDF\), _Colloq. Math._, __3__ \(2\): 161–162, [doi](doi%20(identifier).md):[10.4064/cm-3-2-161-162](https://doi.org/10.4064%2Fcm-3-2-161-162)
- <a id="CITEREFNešetřilOssona de Mendez2012"></a> [Nešetřil, Jaroslav](Jaroslav%20Nešetřil.md); [Ossona de Mendez, Patrice](Patrice%20Ossona%20de%20Mendez.md) \(2012\), "Theorem 3.13", _Sparsity: Graphs, Structures, and Algorithms_, Algorithms and Combinatorics, vol. 28, Heidelberg: Springer, p. 42, [doi](doi%20(identifier).md):[10.1007/978-3-642-27875-4](https://doi.org/10.1007%2F978-3-642-27875-4), [ISBN](ISBN%20(identifier).md) [978-3-642-27874-7](https://en.wikipedia.org/wiki/Special:BookSources/978-3-642-27874-7), [MR](MR%20(identifier).md) [2920058](https://mathscinet.ams.org/mathscinet-getitem?mr=2920058)
- <a id="CITEREFPanconesiRizzi2001"></a> Panconesi, Alessandro; Rizzi, Romeo \(2001\), ["Some simple distributed algorithms for sparse networks"](http://eprints.biblio.unitn.it/119/1/39.pdf) \(PDF\), _Distributed Computing_, __14__ \(2\), Berlin, New York: [Springer-Verlag](Springer-Verlag.md#history): 97–100, [doi](doi%20(identifier).md):[10.1007/PL00008932](https://doi.org/10.1007%2FPL00008932), [hdl](hdl%20(identifier).md):[11572/358460](https://hdl.handle.net/11572%2F358460), [ISSN](ISSN%20(identifier).md) [0178-2770](https://search.worldcat.org/issn/0178-2770), [S2CID](S2CID%20(identifier).md#S2CID) [17661948](https://api.semanticscholar.org/CorpusID:17661948)
- <a id="CITEREFPanconesiSrinivasan1996"></a> Panconesi, A.; Srinivasan, A. \(1996\), "On the complexity of distributed network decomposition", _Journal of Algorithms_, vol. 20
- <a id="CITEREFPawlikKozikKrawczykLasoń2014"></a> Pawlik, A.; Kozik, J.; Krawczyk, T.; Lasoń, M.; Micek, P.; Trotter, W.; Walczak, B. \(2014\), "Triangle-free intersection graphs of line segments with large chromatic number", _[Journal of Combinatorial Theory](Journal%20of%20Combinatorial%20Theory.md)_, Series B, __105__ \(5\): 6–10, [arXiv](ArXiv%20(identifier).md):[1209.1595](https://arxiv.org/abs/1209.1595), [doi](doi%20(identifier).md):[10.1016/j.jctb.2013.11.001](https://doi.org/10.1016%2Fj.jctb.2013.11.001)
- <a id="CITEREFScottSeymour2020"></a> Scott, Alex; Seymour, Paul \(2020\), ["A survey of _χ_-boundedness"](https://ora.ox.ac.uk/objects/uuid:39373091-93a7-4c84-995d-fc130f1e4566), _Journal of Graph Theory_, __95__ \(3\): 2–3, [doi](doi%20(identifier).md):[10.1002/jgt.22601](https://doi.org/10.1002%2Fjgt.22601), [S2CID](S2CID%20(identifier).md#S2CID) [4760027](https://api.semanticscholar.org/CorpusID:4760027)
- <a id="CITEREFSekineImaiTani1995"></a> Sekine, Kyoko; Imai, Hiroshi; Tani, Seiichiro \(1995\), "Computing the Tutte polynomial of a graph of moderate size", _Proc. 6th International Symposium on Algorithms and Computation \(ISAAC 1995\)_, [Lecture Notes in Computer Science](Lecture%20Notes%20in%20Computer%20Science.md), vol. 1004, Springer, pp. 224–233, [doi](doi%20(identifier).md):[10.1007/BFb0015427](https://doi.org/10.1007%2FBFb0015427), [ISBN](ISBN%20(identifier).md) [3-540-60573-8](https://en.wikipedia.org/wiki/Special:BookSources/3-540-60573-8)
- <a id="CITEREFSchneiderWattenhofer2010"></a> Schneider, Johannes; Wattenhofer, Roger \(2010\), "A new technique for distributed symmetry breaking", in [Richa, Andréa W.](Andréa%20W.%20Richa.md); Guerraoui, Rachid \(eds.\), _Proceedings of the 29th Annual ACM Symposium on Principles of Distributed Computing, PODC 2010, Zurich, Switzerland, July 25–28, 2010_, Association for Computing Machinery, pp. 257–266, [doi](doi%20(identifier).md):[10.1145/1835698.1835760](https://doi.org/10.1145%2F1835698.1835760), [ISBN](ISBN%20(identifier).md) [978-1-60558-888-9](https://en.wikipedia.org/wiki/Special:BookSources/978-1-60558-888-9)
- <a id="CITEREFSchneiderWattenhofer2008"></a> Schneider, Johannes; Wattenhofer, Roger \(2008\), "A log-star distributed maximal independent set algorithm for growth-bounded graphs", in Bazzi, Rida A.; Patt-Shamir, Boaz \(eds.\), _Proceedings of the Twenty-Seventh Annual ACM Symposium on Principles of Distributed Computing, PODC 2008, Toronto, Canada, August 18–21, 2008_, Association for Computing Machinery, pp. 35–44, [doi](doi%20(identifier).md):[10.1145/1400751.1400758](https://doi.org/10.1145%2F1400751.1400758), [ISBN](ISBN%20(identifier).md) [978-1-59593-989-0](https://en.wikipedia.org/wiki/Special:BookSources/978-1-59593-989-0)
- <a id="CITEREFTutte1949"></a> Tutte, W.T. \(1949\), "On the imbedding of linear graphs in surfaces", _Proc. London Math. Soc._, 2,51, pp. 474–483
- <a id="CITEREFTutte1954"></a> Tutte, W.T. \(1954\), "A contribution on the theory of chromatic polynomial", _Canad. J. Math._, vol. 6, pp. 80–91
- <a id="CITEREFWelshPowell1967"></a> Welsh, D. J. A.; Powell, M. B. \(1967\), "An upper bound for the chromatic number of a graph and its application to timetabling problems", _The Computer Journal_, __10__ \(1\): 85–86, [doi](doi%20(identifier).md):[10.1093/comjnl/10.1.85](https://doi.org/10.1093%2Fcomjnl%2F10.1.85)
- <a id="CITEREFWest1996"></a> West, D. B. \(1996\), _Introduction to Graph Theory_, Prentice-Hall, [ISBN](ISBN%20(identifier).md) [0-13-227828-6](https://en.wikipedia.org/wiki/Special:BookSources/0-13-227828-6)
- <a id="CITEREFWilf1986"></a> Wilf, H. S. \(1986\), _Algorithms and Complexity_, Prentice–Hall
- <a id="CITEREFWrochnaŽivný2020"></a> Wrochna, M.; Živný, S. \(2020\), ["Improved hardness for _H_-colourings of _G_-colourable graphs"](https://dl.acm.org/doi/10.5555/3381089.3381175), _Proceedings of the Thirty-First Annual ACM-SIAM Symposium on Discrete Algorithms_, pp. 1426–1435
- <a id="CITEREFYates1937"></a> Yates, F. \(1937\), [_The design and analysis of factorial experiments_](https://repository.rothamsted.ac.uk/item/98765/the-design-and-analysis-of-factorial-experiments) \(Technical Communication\), Technical Communication No. 35, vol. 35, Harpenden, England: Commonwealth Bureau of Soils
- <a id="CITEREFZhang1997"></a> Zhang, Cun-Quan \(1997\), [_Integer Flows and Cycle Covers of Graphs_](https://archive.org/details/integerflowscycl0000zhan), CRC Press, [ISBN](ISBN%20(identifier).md) [978-0-8247-9790-4](https://en.wikipedia.org/wiki/Special:BookSources/978-0-8247-9790-4)
- <a id="CITEREFZamir2021"></a> Zamir, Or \(2021\), "Breaking the 2<sup>_n_</sup> Barrier for 5-Coloring and 6-Coloring", in Bansal, Nikhil; Merelli, Emanuela; Worrell, James \(eds.\), _[48th International Colloquium on Automata, Languages, and Programming \(ICALP\)](International%20Colloquium%20on%20Automata,%20Languages,%20and%20Programming.md)_, [Leibniz International Proceedings in Informatics](Leibniz%20International%20Proceedings%20in%20Informatics.md#publications) \(LIPIcs\), vol. 198, Schloss Dagstuhl – Leibniz-Zentrum für Informatik, pp. 113:1–113:20, [doi](doi%20(identifier).md):[10.4230/LIPIcs.ICALP.2021.113](https://doi.org/10.4230%2FLIPIcs.ICALP.2021.113), [ISBN](ISBN%20(identifier).md) [978-3-95977-195-5](https://en.wikipedia.org/wiki/Special:BookSources/978-3-95977-195-5)
- <a id="CITEREFZuckerman2007"></a> Zuckerman, D. \(2007\), "Linear degree extractors and the inapproximability of Max Clique and Chromatic Number", _[Theory of Computing](Theory%20of%20Computing%20(journal).md)_, __3__ \(1\): 103–128, [doi](doi%20(identifier).md):[10.4086/toc.2007.v003a006](https://doi.org/10.4086%2Ftoc.2007.v003a006)
- <a id="CITEREFZykov1949"></a> Zykov, A. A. \(1949\), ["О некоторых свойствах линейных комплексов"](https://mi.mathnet.ru/msb5974) \[On some properties of linear complexes\], _Mat. Sbornik_, New Series \(in Russian\), __24__ \(66\): 163–188, [MR](MR%20(identifier).md) [0035428](https://mathscinet.ams.org/mathscinet-getitem?mr=0035428). Translated into English in _Amer. Math. Soc. Translation_, 1952, [MR](MR%20(identifier).md) [0051516](https://mathscinet.ams.org/mathscinet-getitem?mr=0051516).

## external links

> ![Wikimedia Commons logo](../../archives/Wikimedia%20Commons/Commons-logo.svg) Wikimedia Commons has media related to [___Graph coloring___](https://commons.wikimedia.org/wiki/Category%3AGraph%20coloring).

- [_GCol_](https://gcol.readthedocs.io/en/latest/) An open-source python library for graph coloring.
- [_High-Performance Graph Colouring Algorithms_](http://rhydlewis.eu/gcol/) Suite of 8 different algorithms \(implemented in C++\) used in the book _[A Guide to Graph Colouring: Algorithms and Applications](https://www.springer.com/gb/book/9783319257280)_ \(Springer International Publishers, 2015\).
- [_CoLoRaTiOn_](http://vispo.com/software) by Jim Andrews and Mike Fellows is a graph coloring puzzle
- [Links to Graph Coloring source codes](http://www.adaptivebox.net/research/bookmark/gcpcodes_link.html) [Archived](https://web.archive.org/web/20080704082406/http://www.adaptivebox.net/research/bookmark/gcpcodes_link.html) 2008-07-04 at the [Wayback Machine](Wayback%20Machine.md)
- [Code for efficiently computing Tutte, Chromatic and Flow Polynomials](http://www.mcs.vuw.ac.nz/~djp/tutte/) [Archived](https://web.archive.org/web/20080416050948/http://www.mcs.vuw.ac.nz/~djp/tutte/) 2008-04-16 at the [Wayback Machine](Wayback%20Machine.md) by Gary Haggard, David J. Pearce and Gordon Royle
- [A graph coloring Web App](https://graph-coloring.appspot.com/) by Jose Antonio Martin H.

|              | [Authority control databases](https://en.wikipedia.org/wiki/Help:Authority%20control) <!-- [![Edit this at Wikidata](../../archives/Wikimedia%20Commons/OOjs%20UI%20icon%20edit-ltr-progressive.svg)](https://www.wikidata.org/wiki/Q504843#identifiers) --> |
| -----------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| __National__ | - [United States](https://id.loc.gov/authorities/sh2004000285) <br/> - [Israel](https://www.nli.org.il/en/authorities/987007539706505171)                                                                                                                    |
|    __Other__ | - [Yale LUX](https://lux.collections.yale.edu/view/concept/a02e0050-99c3-4652-a848-5f24187f58de)                                                                                                                                                             |

> [Categories](https://en.wikipedia.org/wiki/Help:Category):
>
> - [Graph coloring](https://en.wikipedia.org/wiki/Category:Graph%20coloring)
> - [Graph theory](https://en.wikipedia.org/wiki/Category:Graph%20theory)
> - [NP-complete problems](https://en.wikipedia.org/wiki/Category:NP-complete%20problems)
> - [NP-hard problems](https://en.wikipedia.org/wiki/Category:NP-hard%20problems)
> - [Computational problems in graph theory](https://en.wikipedia.org/wiki/Category:Computational%20problems%20in%20graph%20theory)
> - [Extensions and generalizations of graphs](https://en.wikipedia.org/wiki/Category:Extensions%20and%20generalizations%20of%20graphs)
