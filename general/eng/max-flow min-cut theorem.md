---
aliases:
  - max-flow min-cut theorem
tags:
  - flashcard/active/general/eng/max-flow_min-cut_theorem
  - language/in/English
---

# max-flow min-cut theorem

In {@{[computer science](computer%20science.md) and [optimization theory](optimization%20(mathematics).md)}@}, {@{the __max-flow min-cut theorem__}@} states that in {@{a [flow network](flow%20network.md), the maximum amount of flow passing from the [_source_](glossary%20of%20graph%20theory.md#direction) to the [_sink_](glossary%20of%20graph%20theory.md#direction)}@} is {@{equal to the total weight of the edges in a [minimum cut](minimum%20cut.md)}@}, i.e., {@{the smallest total weight of the edges which if removed would disconnect the source from the sink}@}.

For example, imagine {@{a network of pipes}@} carrying {@{water from a reservoir \(the source\) to a city \(the sink\)}@}. Each pipe has {@{a capacity representing the maximum amount of water}@} that can {@{flow through it per unit of time}@}. {@{The max-flow min-cut theorem}@} tells us that {@{the maximum amount of water that can reach the city}@} is limited by {@{the smallest total capacity of any set of pipes}@} that, {@{if cut, would completely isolate the reservoir from the city}@}. {@{This smallest total capacity}@} is {@{the min-cut}@}. So, if there's {@{a bottleneck in the pipe network, represented by a small min-cut}@}, that bottleneck will {@{determine the overall maximum flow of water to the city}@}.

This is a special case of {@{the [duality theorem](dual%20problem.md#dual%20problem) for [linear programs](linear%20program.md)}@} and can be used to derive {@{[Menger's theorem](Menger's%20theorem.md) and the [Kőnig–Egerváry theorem](Kőnig's%20theorem%20(graph%20theory).md)}@}.<sup>[\[1\]](#^ref-1)</sup>

## definitions and statement

The theorem equates {@{two quantities: the maximum flow through a network}@}, and {@{the minimum capacity of a cut of the network}@}. To {@{state the theorem}@}, each of {@{these notions must first be defined}@}.

### network

{@{A __network__}@} consists of (annotation: 3 items: {@{a finite directed graph, a source and a sink, a capacity function}@})

- a finite [directed graph](directed%20graph.md) ::@:: _G_ = \(_V_, _E_\), where _V_ denotes the [finite set](finite%20set.md) of vertices and _E_ ⊆ _V_<!-- markdown separator -->×<!-- markdown separator -->_V_ is the set of directed edges; (annotation: $E \subseteq V \times V$ allows self-loops $(v, v)$ and antiparallel pairs $(u, v), (v, u)$ unless excluded, though flow models often omit self-loops.)
- a __source__ _s_ ∈ _V_ ::@:: and a __sink__ _t_ ∈ _V_; (annotation: Any $v \in V$ can be $s$ or $t$, though standard setups usually require $s \neq t$.)
- a __capacity__ function, ::@:: which is a mapping $c:E\to\R^+$ denoted by _c<sub>uv</sub>_ or _c_\(_u_, _v_\) for \(_u_,_v_\) ∈ _E_. It represents the maximum amount of flow that can pass through an edge. (annotation: Antiparallel edges $(u, v)$ and $(v, u)$ in $E$ do not require $c(u, v) = c(v, u)$ because $c$ maps each ordered pair in $E$ independently to $\mathbb{R}_+$.)

### flows

{@{A __flow__ through a network}@} is {@{a mapping $f:E\to\R^+$ denoted by $f_{uv}$ or $f(u, v)$}@}, subject to {@{the following two constraints}@}: (annotation: 2 items: {@{capacity constraint, conservation of flows}@})

1. __Capacity Constraint__: ::@:: For every edge $(u, v) \in E$, $f_{uv} \le c_{uv}$.
2. __Conservation of Flows__: ::@:: For each vertex $v$ apart from $s$ and $t$ \(i.e. the source and sink, respectively\), the following equality holds:
$\sum\nolimits_{\{ u : (u,v)\in E\} } f_{uv} = \sum\nolimits_{\{w : (v,w)\in E\} } f_{vw}$.

{@{A flow can be visualized}@} as {@{a physical flow of a fluid through the network}@}, following {@{the direction of each edge}@}. {@{The capacity constraint}@} then says that {@{the volume flowing through each edge per unit time is less than or equal to the maximum capacity of the edge}@}, and {@{the conservation constraint}@} says that {@{the amount that flows into each vertex equals the amount flowing out of each vertex}@}, apart from {@{the source and sink vertices}@}.

{@{The __value__ of a flow}@} is defined by {@{$$|f| = \sum\nolimits_{\{v : (s,v)\in E\} } f_{sv}=\sum\nolimits_{\{v : (v,t)\in E\} } f_{vt},$$}@} where as above {@{$s$ is the source and $t$ is the sink of the network}@}. In {@{the fluid analogy}@}, it represents {@{the amount of fluid entering the network at the source}@}. Because of {@{the conservation axiom for flows}@}, this is {@{the same as the amount of flow leaving the network at the sink}@}.

{@{The maximum flow problem}@} asks for {@{the largest flow on a given network}@}.

&nbsp;&nbsp;&nbsp;&nbsp; {@{__[Maximum Flow Problem.](maximum%20flow%20problem.md)__}@} {@{Maximize $|f|$}@}, that is, to {@{route as much flow as possible from $s$ to $t$}@}.

### cuts

{@{The other half of the max-flow min-cut theorem}@} refers to {@{a different aspect of a network}@}: {@{the collection of cuts}@}. {@{An __s-t cut__ _C_ = \(_S_, _T_\)}@} is {@{a partition of _V_ such that _s_ ∈ _S_ and _t_ ∈ _T_}@}. That is, {@{an _s_-_t_ cut}@} is {@{a division of the vertices of the network into two parts}@}, with {@{the source in one part and the sink in the other}@}. (annotation: Although {@{a cut}@} is often {@{pictured as two neat regions}@}, {@{$S$ and $T$}@} need not {@{be connected or geometrically tidy}@} because any {@{disjoint split $V = S \sqcup T$ with $s \in S$ and $t \in T$ is valid}@}, even with {@{scattered or isolated vertices on either side}@}.) {@{The __cut-set__ $X_C$ of a cut _C_}@} is {@{the set of edges that connect the source part of the cut to the sink part}@}: {@{$$X_C := \{ (u, v) \in E \ : \ u \in S, v \in T \} = (S\times T) \cap E.$$}@} Thus, if {@{all the edges in the cut-set of _C_ are removed}@}, then {@{no positive flow is possible}@}, because there is no {@{path in the resulting graph from the source to the sink}@}. (annotation: Watch that {@{$X_C = (S \times T) \cap E$}@} filters {@{specifically for directed edges $(u, v) \in E$ with $u \in S$ and $v \in T$}@} rather than {@{undirected or reverse edges $(v, u) \in (T \times S) \cap E$}@}. $X_C$ {@{itself can be messy}@}, {@{scattered across non-adjacent branches, disconnected}@}, {@{irregular, or completely empty}@} when {@{$S$ and $T$ split vertices arbitrarily}@}.)

{@{The __capacity__ of an _s-t cut_}@} is {@{the sum of the capacities of the edges in its cut-set}@}, {@{$$c(S,T) = \sum\nolimits_{(u,v) \in X_C} c_{uv} = \sum\nolimits_{(i,j) \in E } c_{ij}d_{ij},$$}@} where {@{$d_{ij} = 1$ if $i \in S$ and $j \in T$, $0$ otherwise}@}.

There are {@{typically many cuts in a graph}@}, but {@{cuts with smaller weights are often more difficult to find}@}.

&nbsp;&nbsp;&nbsp;&nbsp; {@{__Minimum s-t Cut Problem.__}@} {@{Minimize _c_\(_S_, _T_\)}@}, that is, determine {@{_S_ and _T_ such that the capacity of the s-t cut is minimal}@}.

### main theorem

In {@{the above situation}@}, one can prove that {@{the value of any flow through a network}@} is {@{less than or equal to the capacity of any _s-t_ cut}@}, and that furthermore {@{a flow with maximal value and a cut with minimal capacity exist}@}. {@{The main theorem}@} links {@{the maximum flow value with the minimum cut capacity of the network}@}.

&nbsp;&nbsp;&nbsp;&nbsp; {@{__Max-flow min-cut theorem.__}@} {@{The maximum value of an s-t flow}@} is {@{equal to the minimum capacity over all s-t cuts}@}.

## example

> {@{![An example of a flow network with a maximum flow. The source is s, and the sink t. The numbers denote flow and capacity.](../../archives/Wikimedia%20Commons/Max%20flow.svg)}@}
>
> {@{A maximal flow in a network}@}. {@{Each edge}@} is {@{labeled with _f/c_}@}, where {@{_f_ is the flow over the edge and _c_ is the edge's capacity}@}. {@{The flow value}@} is {@{5}@}. There are {@{several minimal _s_-_t_ cuts with capacity 5}@}; one is {@{_S_={_s_,_p_} and _T_={_o_, _q_, _r_, _t_}<!-- flashcard separator -->}@}.

{@{The figure on the right}@} shows {@{a flow in a network}@}. {@{The numerical annotation on each arrow}@}, in {@{the form _f_<!-- markdown separator -->/<!-- markdown separator -->_c_}@}, indicates {@{the flow \(_f_\) and the capacity \(_c_\) of the arrow}@}. {@{The flows emanating from the source}@} total {@{five \(2+3=5\), as do the flows into the sink \(2+3=5\)}@}, establishing that {@{the flow's value is 5}@}.

{@{One _s_-_t_ cut with value 5}@} is given by {@{_S_={_s_,_p_} and _T_={_o_, _q_, _r_, _t_}<!-- flashcard separator -->}@}. {@{The capacities of the edges that cross this cut}@} are {@{3 and 2, giving a cut capacity of 3+2=5}@}. \({@{The arrow from _o_ to _p_}@} is {@{not considered, as it points from _T_ back to _S_}@}.\)

{@{The value of the flow}@} is equal to {@{the capacity of the cut}@}, showing that {@{the flow is a maximal flow and the cut is a minimal cut}@}.

Note that {@{the flow through each of the two arrows that connect _S_ to _T_}@} is {@{at full capacity; this is always the case}@}: {@{a minimal cut represents a 'bottleneck' of the system}@}.

## linear program formulation

{@{The max-flow problem and min-cut problem}@} can be formulated as {@{two [primal-dual](dual%20linear%20program.md) [linear programs](linear%20programming.md)}@}.<sup>[\[2\]](#^ref-2)</sup>

|                      | Max-flow \(Primal\)                                                                                                                                                                                                                 | Min-cut \(Dual\)                                                                                                                                                                                                                                                                                                |
| -------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| __variables__        | $f_{uv}\ \forall (u,v)\in E$ _\[two variables per edge, one in each direction\]_                                                                                                                                                    | $d_{uv}\ \forall (u,v)\in E$ _\[a variable per edge\]_ <br/> $z_{v}\ \forall v\in V\setminus \{s,t\}$ _\[a variable per non-terminal node\]_                                                                                                                                                                    |
| __objective__        | maximize $\sum\nolimits_{v: (s,v)\in E} f_{sv}$ <br/> _\[max total flow from source\]_                                                                                                                                              | minimize $\sum\nolimits_{(u,v) \in E } c_{uv}d_{uv}$ <br/> _\[min total capacity of edges in cut\]_                                                                                                                                                                                                             |
| __constraints__      | subject to $$\begin{aligned} f_{uv} & \leq c_{uv} && \forall (u, v) \in E \\ \sum_{u} f_{uv} - \sum_{w} f_{vw} & = 0 && v \in V\setminus \{s,t\} \end{aligned}$$ _\[a constraint per edge and a constraint per non-terminal node\]_ | subject to $$\begin{aligned} d_{uv} - z_u + z_v & \geq 0 && \forall (u, v) \in E, u\neq s, v\neq t \\ d_{sv} + z_v & \geq 1 && \forall (s, v) \in E, v\neq t \\ d_{ut} - z_u & \geq 0 && \forall (u, t) \in E,u\neq s \\ d_{st} & \geq 1 && \text{if } (s, t) \in E \end{aligned}$$ _\[a constraint per edge\]_ |
| __sign constraints__ | $$\begin{aligned} f_{uv} & \geq 0 && \forall (u, v) \in E\\ \end{aligned}$$                                                                                                                                                         | $$\begin{aligned} d_{uv} & \geq 0 && \forall (u, v) \in E \\ z_v & \in \R && \forall v \in V\setminus \{s,t\} \end{aligned}$$                                                                                                                                                                                   |

> __flashcards__
>
> - __variables__
>     - __variables__ / Max-flow \(Primal\) ::@:: $f_{uv}\ \forall (u,v)\in E$ _\[two variables per edge, one in each direction\]_
>     - __variables__ / Min-cut \(Dual\) ::@:: $d_{uv}\ \forall (u,v)\in E$ _\[a variable per edge\]_ <br/> $z_{v}\ \forall v\in V\setminus \{s,t\}$ _\[a variable per non-terminal node\]_
> - __objective__
>     - __objective__ / Max-flow \(Primal\) ::@:: maximize $\sum\nolimits_{v: (s,v)\in E} f_{sv}$ <br/> _\[max totalflow from source\]_
>     - __objective__ / Min-cut \(Dual\) ::@:: minimize $\sum\nolimits_{(u,v) \in E} c_{uv}d_{uv}$ <br/> _\[min total capacity of edges in cut\]_
> - __constraints__
>     - __constraints__ / Max-flow \(Primal\) ::@:: subject to $$\begin{aligned} f_{uv} & \leq c_{uv} && \forall (u, v) \in E \\ \sum_{u}f_{uv} - \sum_{w} f_{vw} &= 0 && v \in V\setminus \{s,t\} \end{aligned}$$ _\[a constraint per edge and a constraint per non-terminal node\]_
>     - __constraints__ / Min-cut \(Dual\) ::@:: subjectto $$\begin{aligned} d_{uv} - z_u + z_v & \geq 0 && \forall (u, v) \in E, u\neq s, v\neq t \\ d_{sv} + z_v & \geq 1 && \forall (s, v) \in E, v\neq t \\ d_{ut} - z_u & \geq 0 && \forall (u,t) \in E,u\neq s \\ d_{st}& \geq 1 && \text{if } (s,t) \in E \end{aligned}$$ _\[a constraint per edge\]_
> - __sign constraints__
>     - __sign constraints__ / Max-flow \(Primal\) ::@::$$\begin{aligned} f_{uv} &\geq 0 && \forall (u, v) \in E\\ \end{aligned}$$
>     - __sign constraints__ / Min-cut \(Dual\) ::@:: $$\begin{aligned} d_{uv} & \geq 0 && \forall (u, v) \in E \\ z_v & \in \R && \forall v \in V\setminus \{s,t\} \end{aligned}$$

<!-- markdownlint MD028 -->

> __annotations__
>
> {@{__Constraints to dual variables:__}@} Each {@{primal constraint maps to a dual variable}@}, with its {@{right-hand side becoming that variable's coefficient in the dual objective}@}. {@{An inequality constraint}@} produces {@{a sign-restricted dual variable ($\ge 0$ or $\le 0$)}@}: view it as {@{a penalty pushing back against the bound}@}, so {@{maximizing against a $\le$ bound or minimizing against a $\ge$ bound}@} gives {@{a non-negative penalty ($\ge 0$)}@}, while {@{the reverse pairing gives a non-positive penalty ($\le 0$)}@}. Thus {@{$f_{uv} \le c_{uv}$ yields $d_{uv} \ge 0$}@} with {@{objective weight $c_{uv}$ in $\sum_{(u,v) \in E} c_{uv} d_{uv}$}@}. Each {@{conservation equality $\sum_u f_{uv} - \sum_w f_{vw} = 0$ at $v \in V \setminus \{s, t\}$}@} maps to {@{an unrestricted variable $z_v \in \mathbb{R}$ with zero objective weight}@}, following the mnemonic that {@{a stricter constraint (an equality) is dual to a looser variable (unrestricted sign)}@}.
>
> {@{__Dual inequalities via transpose and coefficient collection:__}@} Represent the primal as {@{an interaction matrix between flow variables $f_{uv}$ and constraints}@}; taking {@{the dual swaps variables with constraints and transposes that matrix}@}. Because every {@{primal variable satisfies $f_{uv} \ge 0$}@} (requiring {@{a positive penalty in the dual minimization}@}, hence {@{a $\ge$ inequality}@}), each {@{$(u, v) \in E$ generates one dual $\ge$ constraint}@} formed by collecting {@{$f_{uv}$'s coefficients across all primal constraints and multiplying by the corresponding dual variables}@}: $f_{uv}$ appears {@{with coefficient $1$ in its own capacity bound $f_{uv} \le c_{uv}$}@} (giving {@{$+d_{uv}$}@}), with {@{coefficient $+1$ as incoming flow in node $v$'s conservation equation}@} (giving {@{$+z_v$, omitted when $v = t$ since $t$ has no conservation equation}@}), and with {@{coefficient $-1$ as outgoing flow in node $u$'s conservation equation}@} (giving {@{$-z_u$, omitted when $u = s$ since $s$ has no conservation equation}@}). {@{The right-hand side of each dual inequality}@} is {@{$f_{uv}$'s primal objective coefficient}@}, which equals {@{$1$ when $u = s$ and $0$ otherwise}@}, producing {@{the four edge constraints directly}@}.

{@{The max-flow LP}@} is {@{straightforward}@}. {@{The dual LP is obtained}@} using {@{the algorithm described in [dual linear program](dual%20linear%20program.md)}@}: {@{the variables and sign constraints of the dual}@} correspond to {@{the constraints of the primal}@}, and {@{the constraints of the dual}@} correspond to {@{the variables and sign constraints of the primal}@}. {@{The resulting LP}@} requires {@{some explanation}@}. {@{The interpretation of the variables in the min-cut LP}@} is: {@{$$d_{uv} = \begin{cases} 1, & \text{if }u \in S \text{ and } v \in T \text{ (the edge } uv \text{ is in the cut) } \\ 0, & \text{otherwise} \end{cases}$$}@} {@{$$z_{v} = \begin{cases} 1, & \text{if } v \in S \\ 0, & \text{otherwise} \end{cases}$$}@} {@{The minimization objective}@} sums {@{the capacity over all the edges that are contained in the cut}@}.

{@{The constraints guarantee}@} that {@{the variables indeed represent a legal cut}@}:<sup>[\[3\]](#^ref-3)</sup>

- The constraints $d_{uv} - z_u + z_v \geq 0$\(equivalent to $d_{uv} \geq z_u - z_v$\) ::@:: guarantee that, for non-terminal nodes _u,v_, if _u_ is in _S_ and _v_ is in _T_, then the edge \(_u_,_v_\) is counted in the cut \($d_{uv} \geq 1$\).
- The constraints $d_{sv} + z_v \geq 1$\(equivalent to $d_{sv} \geq 1 - z_v$\) ::@:: guarantee that, if _v_ is in _T_, then the edge _\(s,v\)_ is counted in the cut \(since _s_ is by definition in _S_\).
- The constraints $d_{ut} - z_u \geq 0$\(equivalent to $d_{ut} \geq z_u$\) ::@:: guarantee that, if _u_ is in _S_, then the edge _\(u,t\)_ is counted in the cut \(since _t_ is by definition in _T_\).

Note that, since this is {@{a minimization problem}@}, we do not have to {@{guarantee that an edge is _not_ in the cut}@} - we only have to guarantee that each {@{edge that should be in the cut, is summed in the objective function}@}.

{@{The equality in the __max-flow min-cut theorem__}@} follows from {@{the [strong duality theorem in linear programming](dual%20linear%20program.md)}@}, which states that if {@{the primal program has an optimal solution, _x_\*}@}, then {@{the dual program also has an optimal solution, _y_\*}@}, such that {@{the optimal values formed by the two solutions are equal}@}.

## application

### Cederbaum's maximum flow theorem

- See also: ::@:: [Cederbaum's maximum flow theorem](Cederbaum's%20maximum%20flow%20theorem.md)

{@{The maximum flow problem}@} can be formulated as {@{the maximization of the electrical current}@} through {@{a network composed of nonlinear resistive elements}@}.<sup>[\[4\]](#^ref-4)</sup> In {@{this formulation}@}, {@{the limit of the current _I_<sub>in</sub>between the input terminals}@} of {@{the [electrical network](electrical%20network.md) as the input voltage _V_<sub>in</sub> approaches $\infty$}@}, is equal to {@{the weight of the minimum-weight cut set}@}. {@{$$\lim_{V_{\text{in} } \to \infty} (I_{in})= \min_{X_C}\sum_{(u,v) \in X_C}c_{uv}$$}@} (annotation: Each {@{directed edge $e = (u, v) \in E$}@} represents {@{a nonlinear resistive branch whose capacity $c_{uv}$ caps its asymptotic current}@}, while {@{source $s$ and sink $t$}@} act as {@{the terminal nodes between which voltage $V_{\text{in} }$ drives current $I_{\text{in} }$}@}.)

### generalized max-flow min-cut theorem

In {@{addition to edge capacity}@}, consider there is {@{capacity at each vertex}@}, that is, {@{a mapping $c:V\to\R^+$ denoted by _c_\(_v_\)}@}, such that {@{the flow _f_}@} has to satisfy {@{not only the capacity constraint and the conservation of flows, but also the vertex capacity constraint}@} {@{$$\forall v \in V \setminus \{s,t\} : \qquad \sum\nolimits_{\{u\in V\mid (u,v)\in E\} } f_{uv} \le c(v).$$}@} In other words, {@{the amount of _flow_ passing through a vertex}@} cannot {@{exceed its capacity}@}. Define {@{an _s-t cut_ to be the set of vertices and edges}@} such that {@{for any path from _s_ to _t_, the path contains a member of the cut}@}. In this case, {@{the _capacity of the cut_}@} is {@{the sum of the capacity of each edge and vertex in it}@}.

In {@{this new definition, the __generalized max-flow min-cut theorem__}@} states that {@{the maximum value of an s-t flow}@} is equal to {@{the minimum capacity of an s-t cut in the new sense}@}. (annotation: Split {@{each non-terminal vertex $v \in V \setminus \{s, t\}$}@} into {@{$v_{\text{in} }$ and $v_{\text{out} }$ linked by a directed edge $(v_{\text{in} }, v_{\text{out} })$ of capacity $c(v)$}@}, routing {@{incoming edges $(u, v)$ to $(u, v_{\text{in} })$ and outgoing edges $(v, w)$ from $(v_{\text{out} }, w)$ with original capacities}@}. {@{Conservation at $v_{\text{in} }$ and $v_{\text{out} }$}@} equates {@{flow on $(v_{\text{in} }, v_{\text{out} })$ to incoming flow $\sum_u f_{uv}$}@}, so {@{standard edge-capacitated flows on the split graph}@} match {@{vertex-and-edge-capacitated flows on the original graph}@}. Likewise, {@{any cut-set in the split graph}@} maps to {@{a vertex-and-edge cut in the original graph}@} by sending {@{$(v_{\text{in} }, v_{\text{out} })$ to $v$ and every other edge to itself}@}, so applying {@{the standard max-flow min-cut theorem to the split graph gives the generalized theorem directly}@}.)

### Menger's theorem

- See also: ::@:: [Menger's Theorem](Menger's%20Theorem.md)

In {@{the undirected edge-disjoint paths problem}@}, we are given {@{an undirected graph _G_ = \(_V_, _E_\) and two vertices _s_ and _t_}@}, and we have to find {@{the maximum number of edge-disjoint s-t paths in _G_}@}.

{@{__Menger's theorem__}@} states that {@{the maximum number of edge-disjoint s-t paths in an undirected graph}@} is {@{equal to the minimum number of edges in an s-t cut-set}@}. (annotation: Replace {@{each undirected edge $\{u, v\} \in E$}@} with {@{antiparallel directed arcs $(u, v)$ and $(v, u)$ of capacity $1$ in a flow network from $s$ to $t$}@}: {@{integral flow value $k$}@} decomposes into {@{$k$ edge-disjoint $s$-$t$ paths (at most one direction per pair)}@}, while {@{minimum directional cut-set capacity counts the undirected cut edges}@}.)

### project selection problem

> {@{![Network formulation of the project selection problem.](../../archives/Wikimedia%20Commons/Max-flow%20min-cut%20project-selection.svg)}@}
>
> {@{A network formulation}@} of {@{the project selection problem with the optimal solution}@} (annotation: {@{The cut edges adjacent to the source}@} correspond to {@{the projects _not_ selected}@}, while {@{those adjacent to the sink}@} correspond to {@{the required machines}@}.)

In {@{the project selection problem}@}, there are {@{_n_ projects and _m_ machines}@}. Each {@{project _p<sub>i</sub>_ yields revenue _r_\(_p<sub>i</sub>_\)}@} and each {@{machine _q<sub>j</sub>_ costs _c_\(_q<sub>j</sub>_\) to purchase}@}. We want to {@{select a subset of the project, and purchase a subset of the machines}@}, to {@{maximize the total profit \(revenue of the selected projects minus cost of the purchased machines\)}@}. We must {@{obey the following constraint}@}: each {@{project specifies a set of machines which must be purchased if the project is selected}@}. \(Each {@{machine, once purchased}@}, can be {@{used by any selected project}@}.\)

To {@{solve the problem}@}, let _P_ be {@{the set of projects _not_ selected}@} and _Q_ be {@{the set of machines purchased}@}, then {@{the problem can be formulated}@} as, {@{$$\max \{g\} = \sum_{i} r(p_i) - \sum_{p_i \in P} r(p_i) - \sum_{q_j \in Q} c(q_j).$$}@} Since {@{the first term does not depend on the choice of _P_ and _Q_}@}, this {@{maximization problem can be formulated as a minimization problem instead}@}, that is, {@{$$\min \{g'\} = \sum_{p_i \in P} r(p_i) + \sum_{q_j \in Q} c(q_j).$$}@} (annotation: The intuition is to make {@{the "selection" of the projects or machines have the same direction on the objective function}@}, making it {@{either a minimization or maximization problem}@}.) {@{The above minimization problem}@} can then be formulated as {@{a minimum-cut problem by constructing a network}@}, where the source is {@{connected to the projects with capacity _r_\(_p<sub>i</sub>_\)}@}, and the sink is {@{connected by the machines with capacity _c_\(_q<sub>j</sub>_\)}@}. {@{An edge \(_p<sub>i</sub>_, _q<sub>j</sub>_\) with _infinite_ capacity}@} is {@{added if project _p<sub>i</sub>_ requires machine _q<sub>j</sub>_}@}. {@{The s-t cut-set}@} represents {@{the projects and machines in _P_ and _Q_ respectively}@}. By {@{the max-flow min-cut theorem}@}, one can solve {@{the problem as a [maximum flow problem](maximum%20flow%20problem.md)}@}. (annotation: {@{Any finite $s$-$t$ cut-set $X_C$}@} never picks {@{an infinite-capacity dependency arc $(p_i, q_j)$}@}, so it only cuts {@{source arcs $(s, p_i)$ (placing $p_i \in P$, i.e., skipping $p_i$ at cost $r(p_i)$)}@} or {@{sink arcs $(q_j, t)$ (placing $q_j \in Q$, i.e., buying $q_j$ at cost $c(q_j)$)}@}. {@{Every dependency path $s \to p_i \to q_j \to t$}@} must {@{contain at least one cut arc}@}, so whenever {@{$p_i$ is selected ($(s, p_i) \notin X_C$), every required machine $q_j$ must be purchased ($(q_j, t) \in X_C$)}@}. Conversely, because {@{minimizing $g'$ omits unnecessary cuts}@}, no {@{machine $q_j$ is bought unless required by at least one selected project}@}, so {@{cut capacity equals $g'$}@}.)

The figure on the right gives a network formulation of the following project selection problem:

|       | Project _r_\(_p<sub>i</sub>_\) | Machine _c_\(_q<sub>j</sub>_\) |                                      |
| :---: | :----------------------------: | :----------------------------: | :----------------------------------: |
| __1__ |              100               |              200               | Project 1 requires machines 1 and 2. |
| __2__ |              200               |              100               |    Project 2 requires machine 2.     |
| __3__ |              150               |               50               |    Project 3 requires machine 3.     |

{@{The minimum capacity of an s-t cut}@} is {@{250}@} and {@{the sum of the revenue of each project}@} is {@{450}@}; therefore {@{the maximum profit _g_}@} is {@{450 − 250 = 200}@}, by selecting {@{projects _p_<sub>2</sub> and _p_<sub>3</sub>}@}.

{@{The idea here}@} is to {@{'flow' each project's profits through the 'pipes' of its machines}@}. If we cannot {@{fill the pipe from a machine}@}, {@{the machine's return is less than its cost}@}, and {@{the min cut algorithm}@} will find it {@{cheaper to cut the project's profit edge instead of the machine's cost edge}@}.

### image segmentation problem

- See also: ::@:: [Maximum flow problem](maximum%20flow%20problem.md)

> {@{![Each black node denotes a pixel.](../../archives/Wikimedia%20Commons/Image%20segmentation.jpg)}@}
>
> {@{Each black node}@} denotes {@{a pixel}@}.

In {@{the [image segmentation](image%20segmentation.md) problem}@}, there are {@{_n_ pixels}@}. Each {@{pixel _i_}@} can be assigned {@{a foreground value _f<sub>i</sub>_ or a background value _b<sub>i</sub>_}@}. There is {@{a penalty of _p<sub>ij</sub>_ if pixels _i, j_ are adjacent and have different assignments}@}. {@{The problem}@} is to {@{assign pixels to foreground or background such that the sum of their values minus the penalties is maximum}@}.

Let _P_ be {@{the set of pixels assigned to foreground}@} and _Q_ be {@{the set of points assigned to background}@}, then {@{the problem can be formulated}@} as, {@{$$\max \{g\} = \sum_{i \in P} f_i + \sum_{i \in Q} b_i - \sum_{i \in P,j \in Q \lor j \in P,i \in Q } p_{ij}.$$}@} {@{This maximization problem}@} can be formulated as {@{a minimization problem instead}@}, that is, {@{$$\min \{g'\} = \sum_{i \in Q} f_i + \sum_{i \in P} b_i +\sum_{i \in P,j \in Q \lor j \in P,i \in Q } p_{ij}.$$}@} {@{The above minimization problem}@} can be formulated as {@{a minimum-cut problem by constructing a network}@} where {@{the source \(orange node\) is connected to all the pixels with capacity _f<sub>i</sub>_}@}, and {@{the sink \(purple node\) is connected by all the pixels with capacity _b<sub>i</sub>_}@}. {@{Two edges \(_i, j_\) and \(_j, i_\) with _p<sub>ij</sub>_ capacity}@} are {@{added between two adjacent pixels}@}. {@{The s-t cut-set}@} then represents {@{the pixels assigned to the foreground in _P_ and pixels assigned to background in _Q_}@}. (annotation: Combine {@{two views of any $s$-$t$ cut $(S, T)$ with $s \in S$ and $t \in T$}@}: every {@{pixel $i$ lies in either $S$ (foreground $P$) or $T$ (background $Q$)}@}, and every {@{$s$-$t$ path must cross the cut-set $X_C = (S \times T) \cap E$}@}. On each {@{two-edge path $s \to i \to t$}@}, partitioning into {@{$S \sqcup T$ enforces an exact single choice per pixel}@}: {@{$i \in S$ ($i \in P$)}@} leaves {@{$(s, i) \in S \times S$ uncut and cuts $(i, t) \in S \times T$ at cost $b_i$}@}, while {@{$i \in T$ ($i \in Q$)}@} cuts {@{$(s, i) \in S \times T$ at cost $f_i$ and leaves $(i, t) \in T \times T$ uncut}@}. For {@{adjacent pixels $i$ and $j$}@}, check {@{the three-edge paths $s \to i \to j \to t$ and $s \to j \to i \to t$ via $(S, T)$ membership}@}: when {@{$i, j \in S$ or $i, j \in T$}@}, both {@{pixel arcs lie inside $S \times S$ or $T \times T$ and neither $(i, j)$ nor $(j, i)$ enters $X_C$}@}; when {@{$i \in S$ ($P$) and $j \in T$ ($Q$)}@}, {@{$(i, j) \in S \times T$ enters $X_C$ with cost $p_{ij}$ while $(j, i) \in T \times S$ is uncut}@} (and {@{symmetrically $(j, i) \in X_C$ with cost $p_{ji}$ when $j \in S$ and $i \in T$}@}), so {@{total cut capacity}@} equals {@{$\sum_{i \in Q} f_i + \sum_{i \in P} b_i + \sum_{i \in P, j \in Q} p_{ij} + \sum_{j \in P, i \in Q} p_{ji}$}@}.)

## history

{@{An account of the discovery of the theorem}@} was given by {@{[Ford](L.%20R.%20Ford%20Jr..md) and [Fulkerson](D.%20R.%20Fulkerson.md) in 1962}@}:<sup>[\[5\]](#^ref-5)</sup>

"Determining {@{a maximal steady state flow from one point to another in a network}@} subject to {@{capacity limitations on arcs}@} ... was {@{posed to the authors in the spring of 1955 by T.E. Harris}@}, who, in conjunction with {@{General F. S. Ross \(Ret.\) had formulated a simplified model of railway traffic flow}@}, and pinpointed this {@{particular problem as the central one suggested by the model}@}. It was not {@{long after this until the main result, Theorem 5.1}@}, which we call {@{the max-flow min-cut theorem, was conjectured and established}@}.<sup>[\[6\]](#^ref-6)</sup> {@{A number of proofs}@} have since appeared."<sup>[\[7\]](#^ref-7)</sup><sup>[\[8\]](#^ref-8)</sup><sup>[\[9\]](#^ref-9)</sup>

## proof

Let {@{_G_ = \(_V_, _E_\) be a network \(directed graph\)}@} with {@{_s_ and _t_ being the source and the sink of _G_ respectively}@}.

Consider {@{the flow _f_ computed for _G_ by [Ford–Fulkerson algorithm](Ford–Fulkerson%20algorithm.md)}@}. In {@{the residual graph \(_G<sub>f</sub>_ \) obtained for _G_}@} \(after {@{the final flow assignment by [Ford–Fulkerson algorithm](Ford–Fulkerson%20algorithm.md)}@}\), (annotation: {@{The residual graph $G_f = (V, E_f)$}@} captures {@{remaining flow leeway under $f$}@} with {@{forward arcs $(u, v)$ of residual capacity $c_{uv} - f_{uv} > 0$ (extra push room)}@} and {@{backward arcs $(v, u)$ of residual capacity $f_{uv} > 0$ (undo or reroute room)}@}, with any {@{antiparallel edges in $G$ handled beforehand via graph transformation}@}. {@{Reachable set $A$}@} collects {@{nodes $s$ can still reach along positive-capacity residual paths}@}, while {@{$A_c = V \setminus A$}@} holds {@{nodes past that bottleneck}@}.) define {@{two subsets of vertices}@} as follows: (annotation: 2 items: {@{_A_, reachable vertices in residual graph; _A<sup>c</sup>_, remaining vertices}@})

1. _A_: ::@:: the set of vertices reachable from _s_ in _G<sub>f</sub>_
2. _A<sup>c</sup>_: ::@:: the set of remaining vertices i.e. _V − A_

__Claim.__ {@{value\( _f_ \) = _c_\(_A_, _A<sup>c</sup>_\)}@}, where {@{the __capacity__ of an _s-t cut_}@} is defined by <p> &nbsp;&nbsp;&nbsp;&nbsp; {@{$$c(S,T) = \sum\nolimits_{(u,v) \in S \times T} c_{uv}\,.$$}@} <p> Now, we know, {@{$value(f) = f_{out}(A) - f_{in}(A)$}@} for {@{any subset of vertices, _A_}@}. (annotation: {@{Cut capacity $c(S, T) = \sum_{(u,v) \in S \times T} c_{uv}$}@} sums {@{forward edge capacities from $S$ to $T$ (with $c_{uv} = 0$ if $(u,v) \notin E$)}@}. For any {@{subset $S \subseteq V \setminus \{t\}$ with $s \in S$ and $T = V \setminus S$}@}, define {@{outgoing flow $f_{\text{out} }(S) = \sum_{(u,v) \in S \times T} f_{uv}$}@} and {@{incoming flow $f_{\text{in} }(S) = \sum_{(v,u) \in T \times S} f_{vu}$}@}; since {@{$\text{value}(f) = \sum_{(s,w) \in E} f_{sw} - \sum_{(u,s) \in E} f_{us}$}@} and {@{intermediate vertices $v \in S \setminus \{s\}$ have zero net flow}@}, summing {@{net flow over $v \in S$ cancels internal edges in $S \times S$}@} and leaves {@{$\text{value}(f) = f_{\text{out} }(S) - f_{\text{in} }(S)$}@}. Setting {@{$S = A$ and $T = A_c$ is valid}@} because after {@{Ford-Fulkerson terminates on $G_f$}@}, the reachable set $A$ {@{contains $s$ and excludes $t$ (no augmenting path exists)}@}, yielding {@{$\text{value}(f) = f_{\text{out} }(A) - f_{\text{in} }(A) \le c(A, A_c)$}@} via {@{$f_{\text{out} }(A) \le c(A, A_c)$ and $f_{\text{in} }(A) \ge 0$}@}, so {@{equality $\text{value}(f) = c(A, A_c)$ holds}@} iff {@{$f_{uv} = c_{uv}$ on $A \times A_c$ and $f_{vu} = 0$ on $A_c \times A$}@}.) Therefore, for {@{value\( _f_ \) = _c_\(_A_, _A<sup>c</sup>_\) we need}@}: (annotation: 2 items: {@{saturation of outgoing edges, zero flow on incoming edges}@})

- All _outgoing edges_ from the cut ::@:: must be __fully saturated__.
- All _incoming edges_ to the cut ::@:: must have __zero flow__.

To prove the above claim we consider two cases:

- In _G_, there exists {@{an _outgoing edge_ $(x,y), x \in A, y \in A^c$ such that it is not saturated}@}, i.e.,  {@{_f_ \(_x_, _y_\) \< _c<sub>xy</sub>_}@}. This implies, that there {@{exists a __forward edge__ from _x_ to _y_ in _G<sub>f</sub>_}@}, therefore there exists {@{a path from _s_ to _y_ in _G<sub>f</sub>_}@}, which is {@{a contradiction (annotation: because this implies $y \in A$)}@}. Hence, any {@{outgoing edge \(_x_, _y_\) is fully saturated}@}.

- In _G_, there exists {@{an _incoming edge_ $(y,x), x \in A, y \in A^c$ such that it carries some non-zero flow}@}, i.e.,  {@{_f_ \(_y_, _x_\) \> 0}@}. This implies, that there {@{exists a __backward edge__ from _x_ to _y_ in _G<sub>f</sub>_}@}, therefore there exists {@{a path from _s_ to _y_ in _G<sub>f</sub>_}@}, which is {@{again a contradiction (annotation: because this implies $y \in A$)}@}. Hence, any {@{incoming edge \(_y_, _x_\) must have zero flow}@}.

{@{Both of the above statements}@} prove that {@{the capacity of cut obtained in the above described manner}@} is {@{equal to the flow obtained in the network}@}. Also, the flow was {@{obtained by [Ford-Fulkerson algorithm](Ford-Fulkerson%20algorithm.md)}@}, so it is {@{the [max-flow](max-flow.md) of the network as well}@}. (annotation: This shows {@{the flow of the max-flow}@} equals {@{the cut capacity of the cut induced by the residual graph after the max-flow}@}.)

Also, since {@{any flow in the network}@} is {@{always less than or equal to capacity of every cut possible in a network}@}, {@{the above described cut}@} is also {@{the [min-cut](min-cut.md) which obtains the [max-flow](max-flow.md)}@}. (annotation: This further shows {@{the cut induced by the residual graph after max-flow is indeed a minimum cut}@} as {@{the existence of the max-flow shows no cut can have smaller capacity}@}.)

{@{A corollary from this proof}@} is that {@{the maximum flow through any set of edges in a cut of a graph}@} is equal to {@{the minimum capacity of all previous cuts}@}. (annotation: {@{Here "all previous cuts" loosely}@} means {@{all $s$-$t$ cuts $(S, T)$ in the graph}@}, so the statement simply asserts {@{the max-flow min-cut equality $\max_{f} \text{value}(f) = \min_{(S, T)} c(S, T)$}@}.)

## see also

- [Approximate max-flow min-cut theorem](approximate%20max-flow%20min-cut%20theorem.md)
- [Edmonds–Karp algorithm](Edmonds–Karp%20algorithm.md)
- [Flow network](flow%20network.md)
- [Ford–Fulkerson algorithm](Ford–Fulkerson%20algorithm.md)
- [GNRS conjecture](GNRS%20conjecture.md)
- [Linear programming](linear%20programming.md)
- [Maximum flow](maximum%20flow.md)
- [Menger's theorem](Menger's%20theorem.md)
- [Minimum cut](minimum%20cut.md)

## references

This text incorporates [content](https://en.wikipedia.org/wiki/max-flow_min-cut_theorem) from [Wikipedia](Wikipedia.md) available under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license.

1. <a id="CITEREFDantzigFulkerson1964"></a> Dantzig, G.B.; Fulkerson, D.R. \(9 September 1964\). ["On the max-flow min-cut theorem of networks"](https://web.archive.org/web/20180505093256/http://www.dtic.mil/dtic/tr/fulltext/u2/605014.pdf) \(PDF\). _RAND Corporation_: 13. Archived from [the original](http://www.dtic.mil/dtic/tr/fulltext/u2/605014.pdf) \(PDF\) on 5 May 2018. <a id="^ref-1"></a>^ref-1
2. <a id="CITEREFTrevisan"></a> Trevisan, Luca. ["Lecture 15 from CS261: Optimization"](http://theory.stanford.edu/~trevisan/cs261/lecture15.pdf) \(PDF\). <a id="^ref-2"></a>^ref-2
3. <a id="CITEREFKeller"></a> Keller, Orgad. ["LP min-cut max-flow presentation"](http://u.cs.biu.ac.il/~rosenfa5/Alg2/LP.ppt). <a id="^ref-3"></a>^ref-3
4. <a id="CITEREFCederbaum1962"></a> Cederbaum, I. \(August 1962\). "On the optimal operation of communication nets". _Journal of the Franklin Institute_. __274__ \(2\): 130–141. [doi](doi%20(identifier).md):[10.1016/0016-0032\(62\)90401-5](https://doi.org/10.1016%2F0016-0032%2862%2990401-5). <a id="^ref-4"></a>^ref-4
5. [L. R. Ford Jr.](L.%20R.%20Ford%20Jr..md) & [D. R. Fulkerson](D.%20R.%20Fulkerson.md) \(1962\) _Flows in Networks_, page 1, [Princeton University Press](Princeton%20University%20Press.md) [MR](MR%20(identifier).md) [0159700](https://mathscinet.ams.org/mathscinet-getitem?mr=0159700) <a id="^ref-5"></a>^ref-5
6. L. R. Ford Jr. and D. R. Fulkerson \(1956\) "Maximal flow through a network", [Canadian Journal of Mathematics](Canadian%20Journal%20of%20Mathematics.md) 8: 399–404 <a id="^ref-6"></a>^ref-6
7. P. Elias, A. Feinstein, and C. E. Shannon \(1956\) "A note on the maximum flow through a network", IRE. Transactions on Information Theory, 2\(4\): 117–119 <a id="^ref-7"></a>^ref-7
8. [George Dantzig](George%20Dantzig.md) and D. R. Fulkerson \(1956\) "On the Max-Flow MinCut Theorem of Networks", in _Linear Inequalities_, Ann. Math. Studies, no. 38, Princeton, New Jersey <a id="^ref-8"></a>^ref-8
9. L. R. Ford & D. R. Fulkerson \(1957\) "A simple algorithm for finding the maximum network flows and an application to the Hitchcock problem", _Canadian Journal of Mathematics_ 9: 210–18 <a id="^ref-9"></a>^ref-9

- <a id="CITEREFEugene Lawler2001"></a> [Eugene Lawler](Eugene%20Lawler.md) \(2001\). "4.5. Combinatorial Implications of Max-Flow Min-Cut Theorem, 4.6. Linear Programming Interpretation of Max-Flow Min-Cut Theorem". _Combinatorial Optimization: Networks and Matroids_. Dover. pp. 117–120. [ISBN](ISBN%20(identifier).md) [0-486-41453-1](https://en.wikipedia.org/wiki/Special:BookSources/0-486-41453-1).
- <a id="CITEREFChristos H. Papadimitriou, Kenneth Steiglitz1998"></a> [Christos H. Papadimitriou](Christos%20H.%20Papadimitriou.md), [Kenneth Steiglitz](Kenneth%20Steiglitz.md) \(1998\). "6.1 The Max-Flow, Min-Cut Theorem". _Combinatorial Optimization: Algorithms and Complexity_. Dover. pp. 120–128. [ISBN](ISBN%20(identifier).md) [0-486-40258-4](https://en.wikipedia.org/wiki/Special:BookSources/0-486-40258-4).
- <a id="CITEREFVijay V. Vazirani2004"></a> [Vijay V. Vazirani](Vijay%20Vazirani.md) \(2004\). "12. Introduction to LP-Duality". _Approximation Algorithms_. Springer. pp. 93–100. [ISBN](ISBN%20(identifier).md) [3-540-65367-8](https://en.wikipedia.org/wiki/Special:BookSources/3-540-65367-8).

> [Categories](https://en.wikipedia.org/wiki/Help:Category):
>
> - [Combinatorial optimization](https://en.wikipedia.org/wiki/Category:Combinatorial%20optimization)
> - [Theorems in graph theory](https://en.wikipedia.org/wiki/Category:Theorems%20in%20graph%20theory)
> - [Network flow problem](https://en.wikipedia.org/wiki/Category:Network%20flow%20problem)
