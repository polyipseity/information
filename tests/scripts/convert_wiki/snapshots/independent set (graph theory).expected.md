> ![Independent set graph illustration used in the article [w:en:Independent set \(graph theory\)](https://en.wikipedia.org/wiki/en:Independent_set_(graph_theory)) in the English Wikipedia and other Wikipedias. This image is based upon, and is an SVG replacement for [File:Independent set graph.gif](//commons.wikimedia.org/wiki/File:Independent_set_graph.gif) by [User:Rocchini](//commons.wikimedia.org/wiki/User:Rocchini).](../../archives/Wikimedia%20Commons/Independent%20set%20graph.svg)
>
> The nine blue vertices form a maximum independent set for the [Generalized Petersen graph](Generalized%20Petersen%20graph.md) GP\(12,4\).

In [graph theory](graph%20theory.md), an __independent set__, __stable set__, __coclique__ or __anticlique__ is a set of [vertices](vertex%20(graph%20theory).md) in a [graph](graph%20(discrete%20mathematics).md), no two of which are adjacent. That is, it is a set $S$ of vertices such that for every two vertices in $S$, there is no [edge](edge%20(graph%20theory).md#edge) connecting the two. Equivalently, each edge in the graph has at most one endpoint in $S$. A set is independent if and only if it is a [clique](clique%20(graph%20theory).md) in the [graph's complement](complement%20graph.md). The size of an independent set is the number of vertices it contains. Independent sets have also been called "internally stable sets", of which "stable set" is a shortening.<sup>[\[1\]](#^ref-1)</sup>

A [maximal independent set](maximal%20independent%20set.md) is an independent set that is not a [proper subset](proper%20subset.md) of any other independent set.

A __maximum independent set__ is an independent set of largest possible size for a given graph $G$. This size is called the __independence number__ of $G$ and is usually denoted by $\alpha(G)$.<sup>[\[2\]](#^ref-2)</sup> The [optimization problem](optimization%20problem.md) of finding such a set is called the __maximum independent set problem.__ It is a [strongly NP-hard](strong%20NP-completeness.md) problem.<sup>[\[3\]](#^ref-3)</sup> As such, it is unlikely that there exists an efficient algorithm for finding a maximum independent set of a graph.

Every maximum independent set also is maximal, but the converse implication does not necessarily hold.

## properties

> <!-- - [v](https://en.wikipedia.org/wiki/Template:Covering/packing-problem_pairs) - [t](https://en.wikipedia.org/wiki/Template_talk:Covering/packing-problem_pairs) - [e](https://en.wikipedia.org/wiki/Special:EditPage/Template:Covering/packing-problem_pairs) -->
>
> __[Covering/packing-problem pairs](linear%20programming.md#covering%2Fpacking%20dualities)__
>
> | __[Covering problems](covering%20problems.md)__ | <!-- markdown separator -->__[Packing problems](packing%20problems.md)__ |
> | :---------------------------------------------: | :----------------------------------------------------------------------: |
> |  [Minimum set cover](set%20cover%20problem.md)  |                 [Maximum set packing](set%20packing.md)                  |
> |      [Minimum edge cover](edge%20cover.md)      |            [Maximum matching](matching%20(graph%20theory).md)            |
> |    [Minimum vertex cover](vertex%20cover.md)    |    [Maximum independent set](independent%20set%20(graph%20theory).md)    |
> |   [Bin covering](bin%20covering%20problem.md)   |                [Bin packing](bin%20packing%20problem.md)                 |
> |    [Polygon covering](polygon%20covering.md)    |               [Rectangle packing](rectangle%20packing.md)                |

### relationship to other graph parameters

A set is independent if and only if it is a [clique](clique%20(graph%20theory).md) in the graph's [complement](complement%20graph.md), so the two concepts are complementary. In fact, sufficiently large graphs with no large cliques have large independent sets, a theme that is explored in [Ramsey theory](ramsey%20theory.md).

A set is independent if and only if its complement is a [vertex cover](vertex%20cover.md).<sup>[\[4\]](#^ref-4)</sup> Therefore, the sum of the size of the largest independent set $\alpha(G)$ and the size of a minimum vertex cover $\beta(G)$ is equal to the number of vertices in the graph.

A [vertex coloring](graph%20coloring.md) of a graph $G$ corresponds to a [partition](partition%20of%20a%20set.md) of its vertex set into independent subsets. Hence the minimal number of colors needed in a vertex coloring, the _chromatic number_ $\chi(G)$, is at least the quotient of the number of vertices in $G$ and the independence number $\alpha(G)$.

In a [bipartite graph](bipartite%20graph.md) with no isolated vertices, the number of vertices in a maximum independent set equals the number of edges in a minimum [edge covering](edge%20covering.md); this is [Kőnig's theorem](Kőnig's%20theorem%20(graph%20theory).md).

### maximal independent set

- Main article: [Maximal independent set](maximal%20independent%20set.md)

An independent set that is not a proper subset of another independent set is called _maximal_. Such sets are [dominating sets](dominating%20set.md). Every graph contains at most 3<sup>_n_<!-- markdown separator -->/3</sup> maximal independent sets,<sup>[\[5\]](#^ref-5)</sup> but many graphs have far fewer. The number of maximal independent sets in _n_-vertex [cycle graphs](cycle%20graph.md) is given by the [Perrin numbers](Perrin%20number.md), and the number of maximal independent sets in _n_-vertex [path graphs](path%20graph.md) is given by the [Padovan sequence](Padovan%20sequence.md).<sup>[\[6\]](#^ref-6)</sup> Therefore, both numbers are proportional to powers of 1.324718..., the [plastic ratio](plastic%20ratio.md).

## finding independent sets

- Further information: [Clique problem](clique%20problem.md)

In [computer science](computer%20science.md), several [computational problems](computational%20problems.md) related to independent sets have been studied.

- In the __maximum independent set__ problem, the input is an undirected graph, and the output is a maximum independent set in the graph. If there are multiple maximum independent sets, only one need be output. This problem is sometimes referred to as "__vertex packing__".
- In the __maximum-weight independent set__ problem, the input is an undirected graph with weights on its vertices and the output is an independent set with maximum total weight. The maximum independent set problem is the special case in which all weights are one.
- In the __maximal independent set listing__ problem, the input is an undirected graph, and the output is a list of all its maximal independent sets. The maximum independent set problem may be solved using as a subroutine an algorithm for the maximal independent set listing problem, because the maximum independent set must be included among all the maximal independent sets.
- In the __independent set decision__ problem, the input is an undirected graph and a number _k_, and the output is a [Boolean value](truth%20value.md): true if the graph contains an independent set of size _k_, and false otherwise.

The first three of these problems are all important in practical applications; the independent set decision problem is not, but is necessary in order to apply the theory of [NP-completeness](NP-completeness.md) to problems related to independent sets.

### maximum independent sets and maximum cliques

The independent set problem and the [clique problem](clique%20problem.md) are complementary: a clique in _G_ is an independent set in the [complement graph](complement%20graph.md) of _G_ and vice versa. Therefore, many computational results may be applied equally well to either problem. For example, the results related to the clique problem have the following corollaries:

- The independent set decision problem is [NP-complete](NP-complete.md), and hence it is not believed that there is an efficient algorithm for solving it.
- The maximum independent set problem is [NP-hard](NP-hard.md) and it is also hard to [approximate](approximation%20algorithm.md).

Despite the close relationship between maximum cliques and maximum independent sets in arbitrary graphs, the independent set and clique problems may be very different when restricted to special classes of graphs. For instance, for [sparse graphs](dense%20graph.md) \(graphs in which the number of edges is at most a constant times the number of vertices in any subgraph\), the maximum clique has bounded size and may be found exactly in linear time;<sup>[\[7\]](#^ref-7)</sup> however, for the same classes of graphs, or even for the more restricted class of bounded degree graphs, finding the maximum independent set is [MAXSNP-complete](SNP%20(complexity).md), implying that, for some constant _c_ \(depending on the degree\) it is [NP-hard](NP-hard.md) to find an approximate solution that comes within a factor of _c_ of the optimum.<sup>[\[8\]](#^ref-8)</sup>

- Further information: [Clique problem § Finding maximum cliques in arbitrary graphs](clique%20problem.md#finding%20maximum%20cliques%20in%20arbitrary%20graphs)

### exact algorithms

The maximum independent set problem is NP-hard. However, it can be solved more efficiently than the O\(_n_<sup>2</sup> 2<sup>_n_</sup>\) time that would be given by a naive [brute force algorithm](brute-force%20search.md) that examines every vertex subset and checks whether it is an independent set.

As of 2017 it can be solved in time O\(1.1996<sup>_n_</sup>\) using polynomial space.<sup>[\[9\]](#^ref-9)</sup> When restricted to graphs with maximum degree 3, it can be solved in time O\(1.0836<sup>_n_</sup>\).<sup>[\[10\]](#^ref-10)</sup>

For many classes of graphs, a maximum weight independent set may be found in polynomial time. Famous examples are [claw-free graphs](claw-free%20graph.md),<sup>[\[11\]](#^ref-11)</sup> _P_<sub>5</sub>-free graphs<sup>[\[12\]](#^ref-12)</sup> and [perfect graphs](perfect%20graph.md).<sup>[\[13\]](#^ref-13)</sup> For [chordal graphs](chordal%20graph.md), a maximum weight independent set can be found in linear time.<sup>[\[14\]](#^ref-14)</sup>

[Modular decomposition](modular%20decomposition.md) is a good tool for solving the maximum weight independent set problem; the linear time algorithm on [cographs](cograph.md) is the basic example for that. Another important tool are [clique separators](clique%20separator.md) as described by Tarjan.<sup>[\[15\]](#^ref-15)</sup>

[Kőnig's theorem](Kőnig's%20theorem%20(graph%20theory).md) implies that in a [bipartite graph](bipartite%20graph.md) the maximum independent set can be found in polynomial time using a bipartite matching algorithm.

### approximation algorithms

In general, the maximum independent set problem cannot be approximated to a constant factor in polynomial time \(unless P = NP\). In fact, Max Independent Set in general is [Poly-APX-complete](APX.md#related%20complexity%20classes), meaning it is as hard as any problem that can be approximated to a polynomial factor.<sup>[\[16\]](#^ref-16)</sup> However, there are efficient approximation algorithms for restricted classes of graphs.

#### in planar graphs

In [planar graphs](planar%20graph.md), the maximum independent set may be approximated to within any approximation ratio _c_ \< 1 in polynomial time; similar [polynomial-time approximation schemes](polynomial-time%20approximation%20scheme.md) exist in any family of graphs closed under taking [minors](minor%20(graph%20theory).md).<sup>[\[17\]](#^ref-17)</sup>

#### in bounded degree graphs

In bounded degree graphs, effective approximation algorithms are known with [approximation ratios](approximation%20ratio.md) that are constant for a fixed value of the maximum degree; for instance, a [greedy algorithm](greedy%20algorithm.md) that forms a maximal independent set by, at each step, choosing the minimum degree vertex in the graph and removing its neighbors, achieves an approximation ratio of \(Δ+2\)/3 on graphs with maximum degree Δ.<sup>[\[18\]](#^ref-18)</sup> Approximation hardness bounds for such instances were proven in [Berman & Karpinski \(1999\)](#CITEREFBermanKarpinski1999). Indeed, even Max Independent Set on 3-regular 3-edge-colorable graphs is [APX-complete](APX.md).<sup>[\[19\]](#^ref-19)</sup>

#### in interval intersection graphs

- Main article: [Interval scheduling](interval%20scheduling.md)

An [interval graph](interval%20graph.md) is a graph in which the nodes are 1-dimensional intervals \(e.g. time intervals\) and there is an edge between two intervals if and only if they intersect. An independent set in an interval graph is just a set of non-overlapping intervals. The problem of finding maximum independent sets in interval graphs has been studied, for example, in the context of [job scheduling](job%20scheduling.md): given a set of jobs that has to be executed on a computer, find a maximum set of jobs that can be executed without interfering with each other. This problem can be solved exactly in polynomial time using [earliest deadline first scheduling](earliest%20deadline%20first%20scheduling.md).

#### in geometric intersection graphs

- Main article: [Maximum disjoint set](maximum%20disjoint%20set.md)

A geometric [intersection graph](intersection%20graph.md) is a graph in which the nodes are geometric shapes and there is an edge between two shapes if and only if they intersect. An independent set in a geometric intersection graph is just a set of disjoint \(non-overlapping\) shapes. The problem of finding maximum independent sets in geometric intersection graphs has been studied, for example, in the context of [Automatic label placement](automatic%20label%20placement.md): given a set of locations in a map, find a maximum set of disjoint rectangular labels near these locations.

Finding a maximum independent set in intersection graphs is still NP-complete, but it is easier to approximate than the general maximum independent set problem. A recent survey can be found in the introduction of [Chan & Har-Peled \(2012\)](#CITEREFChanHar-Peled2012).

#### in d-claw-free graphs

A _d-claw_ in a graph is a set of _d_<!-- markdown separator -->+1 vertices, one of which \(the "center"\) is connected to the other _d_ vertices, but the other d vertices are not connected to each other. A _d_-[claw-free graph](claw-free%20graph.md) is a graph that does not have a _d_-claw subgraph. Consider the algorithm that starts with an empty set, and incrementally adds an arbitrary vertex to it as long as it is not adjacent to any existing vertex. In _d_-claw-free graphs, every added vertex invalidates at most _d_ − 1 vertices from the maximum independent set; therefore, this trivial algorithm attains a \(_d_ − 1\)-approximation algorithm for the maximum independent set. In fact, it is possible to get much better approximation ratios:

- Neuwohner<sup>[\[20\]](#^ref-20)</sup> presented a polynomial time algorithm that, for any constant ε\>0, finds a \(_d_<!-- markdown separator -->/2 − 1/63,700,992+ε\)-approximation for the maximum weight independent set in a _d_-claw free graph.
- Cygan<sup>[\[21\]](#^ref-21)</sup> presented a [quasi-polynomial time](quasi-polynomial%20time.md) algorithm that, for any ε\>0, attains a \(d+ε\)/3 approximation.

### finding maximal independent sets

- Main article: [Maximal independent set](maximal%20independent%20set.md)

The problem of finding a maximal independent set can be solved in [polynomial time](polynomial%20time.md#polynomial%20time) by a trivial parallel [greedy algorithm](greedy%20algorithm.md) .<sup>[\[22\]](#^ref-22)</sup> All maximal independent sets can be found in time O\(3<sup>_n_<!-- markdown separator -->/3</sup>\) = O\(1.4423<sup>_n_</sup>\).

### counting independent sets

> __Unsolved problem in computer science__
>
> _Is there a fully polynomial-time approximation algorithm for the number of independent sets in bipartite graphs?_
>
> [More unsolved problems in computer science](list%20of%20unsolved%20problems%20in%20computer%20science.md)

The [counting problem](counting%20problem%20(complexity).md) \#IS asks, given an undirected graph, how many independent sets it contains. This problem is intractable, namely, it is [♯P](♯P.md)-complete, already on graphs with maximal [degree](degree%20(graph%20theory).md) three.<sup>[\[23\]](#^ref-23)</sup> It is further known that, assuming that [NP](NP%20(complexity).md) is different from [RP](RP%20(complexity).md), the problem cannot be tractably [approximated](approximation%20algorithm.md) in the sense that it does not have a fully [polynomial-time approximation scheme](polynomial-time%20approximation%20scheme.md) with randomization \(FPRAS\), even on graphs with maximal degree six;<sup>[\[24\]](#^ref-24)</sup> however it does have an fully polynomial-time approximation scheme \(FPTAS\) in the case where the maximal degree is five.<sup>[\[25\]](#^ref-25)</sup> The problem \#BIS, of counting independent sets on [bipartite graphs](bipartite%20graph.md), is also [♯P](♯P.md)-complete, already on graphs with maximal [degree](degree%20(graph%20theory).md) three.<sup>[\[26\]](#^ref-26)</sup> It is not known whether \#BIS admits a FPRAS.<sup>[\[27\]](#^ref-27)</sup>

The question of [counting maximal independent sets](counting%20maximal%20independent%20sets.md#counting%20maximal%20independent%20sets) has also been studied.

## applications

The maximum independent set and its complement, the [minimum vertex cover](vertex%20cover.md) problem, is involved in proving the [computational complexity](computational%20complexity%20theory.md) of many theoretical problems.<sup>[\[28\]](#^ref-28)</sup>

## see also

- An independent set of edges is a set of edges of which no two have a vertex in common. It is usually called a [matching](matching%20(graph%20theory).md).
- A [vertex coloring](vertex%20coloring.md#vertex%20coloring) is a partition of the vertex set into independent sets.

## notes

1. [Korshunov \(1974\)](#CITEREFKorshunov1974) <a id="^ref-1"></a>^ref-1
2. [Godsil & Royle \(2001\)](#CITEREFGodsilRoyle2001), p. 3. <a id="^ref-2"></a>^ref-2
3. <a id="CITEREFGareyJohnson1978"></a> Garey, M. R.; Johnson, D. S. \(1978-07-01\). [""Strong" NP-Completeness Results: Motivation, Examples, and Implications"](https://doi.org/10.1145%2F322077.322090). _Journal of the ACM_. __25__ \(3\): 499–508. [doi](doi%20(identifier).md):[10.1145/322077.322090](https://doi.org/10.1145%2F322077.322090). [ISSN](ISSN%20(identifier).md) [0004-5411](https://search.worldcat.org/issn/0004-5411). [S2CID](S2CID%20(identifier).md#S2CID) [18371269](https://api.semanticscholar.org/CorpusID:18371269). <a id="^ref-3"></a>^ref-3
4. Proof: A set V of vertices is an independent set. if and only if every edge in the graph is adjacent to at most one member of V, if and only if every edge in the graph is adjacent to at least one member not in V, if and only if the complement of V is a vertex cover. <a id="^ref-4"></a>^ref-4
5. [Moon & Moser \(1965\)](#CITEREFMoonMoser1965). <a id="^ref-5"></a>^ref-5
6. [Füredi \(1987\)](#CITEREFFüredi1987). <a id="^ref-6"></a>^ref-6
7. [Chiba & Nishizeki \(1985\)](#CITEREFChibaNishizeki1985). <a id="^ref-7"></a>^ref-7
8. [Berman & Fujito \(1995\)](#CITEREFBermanFujito1995). <a id="^ref-8"></a>^ref-8
9. [Xiao & Nagamochi \(2017\)](#CITEREFXiaoNagamochi2017) <a id="^ref-9"></a>^ref-9
10. [Xiao & Nagamochi \(2013\)](#CITEREFXiaoNagamochi2013) <a id="^ref-10"></a>^ref-10
11. [Minty \(1980\)](#CITEREFMinty1980),[Sbihi \(1980\)](#CITEREFSbihi1980),[Nakamura & Tamura \(2001\)](#CITEREFNakamuraTamura2001),[Faenza, Oriolo & Stauffer \(2014\)](#CITEREFFaenzaOrioloStauffer2014),[Nobili & Sassano \(2015\)](#CITEREFNobiliSassano2015) <a id="^ref-11"></a>^ref-11
12. [Lokshtanov, Vatshelle & Villanger \(2014\)](#CITEREFLokshtanovVatshelleVillanger2014) <a id="^ref-12"></a>^ref-12
13. [Grötschel, Lovász & Schrijver \(1993](#CITEREFGrötschelLovászSchrijver1993), Chapter 9: Stable Sets in Graphs\) <a id="^ref-13"></a>^ref-13
14. [Frank \(1976\)](#CITEREFFrank1976) <a id="^ref-14"></a>^ref-14
15. [Tarjan \(1985\)](#CITEREFTarjan1985) <a id="^ref-15"></a>^ref-15
16. <a id="CITEREFBazganEscoffierPaschos2005"></a> [Bazgan, Cristina](Cristina%20Bazgan.md); Escoffier, Bruno; Paschos, Vangelis Th. \(2005\). ["Completeness in standard and differential approximation classes: Poly-\(D\)APX- and \(D\)PTAS-completeness"](https://basepub.dauphine.fr/handle/123456789/3724). _Theoretical Computer Science_. __339__ \(2–3\): 272–292. [doi](doi%20(identifier).md):[10.1016/j.tcs.2005.03.007](https://doi.org/10.1016%2Fj.tcs.2005.03.007). [S2CID](S2CID%20(identifier).md#S2CID) [1418848](https://api.semanticscholar.org/CorpusID:1418848). <a id="^ref-16"></a>^ref-16
17. [Baker \(1994\)](#CITEREFBaker1994); [Grohe \(2003\)](#CITEREFGrohe2003). <a id="^ref-17"></a>^ref-17
18. [Halldórsson & Radhakrishnan \(1997\)](#CITEREFHalldórssonRadhakrishnan1997). <a id="^ref-18"></a>^ref-18
19. <a id="CITEREFChlebíkChlebíková2003"></a> Chlebík, Miroslav; [Chlebíková, Janka](Janka%20Chlebíková.md) \(2003\). ["Approximation Hardness for Small Occurrence Instances of NP-Hard Problems"](https://researchportal.port.ac.uk/portal/en/publications/approximation-hardness-for-small-occurrence-instances-of-nphard-problems(fe0d8e3c-740b-4b84-9962-4a0b05cc6f6b).html). _Proceedings of the 5th International Conference on Algorithms and Complexity_. Lecture Notes in Computer Science. Vol. 2653. pp. 152–164. [doi](doi%20(identifier).md):[10.1007/3-540-44849-7\_21](https://doi.org/10.1007%2F3-540-44849-7_21). [ISBN](ISBN%20(identifier).md) [978-3-540-40176-6](https://en.wikipedia.org/wiki/Special:BookSources/978-3-540-40176-6). <a id="^ref-19"></a>^ref-19
20. <a id="CITEREFNeuwohner2021"></a> Neuwohner, Meike \(2021-06-07\), _An Improved Approximation Algorithm for the Maximum Weight Independent Set Problem in d-Claw Free Graphs_, [arXiv](ArXiv%20(identifier).md):[2106.03545](https://arxiv.org/abs/2106.03545) <a id="^ref-20"></a>^ref-20
21. <a id="CITEREFCygan2013"></a> Cygan, Marek \(October 2013\). "Improved Approximation for 3-Dimensional Matching via Bounded Pathwidth Local Search". _2013 IEEE 54th Annual Symposium on Foundations of Computer Science_. pp. 509–518. [arXiv](ArXiv%20(identifier).md):[1304.1424](https://arxiv.org/abs/1304.1424). [doi](doi%20(identifier).md):[10.1109/FOCS.2013.61](https://doi.org/10.1109%2FFOCS.2013.61). [ISBN](ISBN%20(identifier).md) [978-0-7695-5135-7](https://en.wikipedia.org/wiki/Special:BookSources/978-0-7695-5135-7). [S2CID](S2CID%20(identifier).md#S2CID) [14160646](https://api.semanticscholar.org/CorpusID:14160646). <a id="^ref-21"></a>^ref-21
22. [Luby \(1986\)](#CITEREFLuby1986). <a id="^ref-22"></a>^ref-22
23. <a id="CITEREFDyerGreenhill2000"></a> Dyer, Martin; Greenhill, Catherine \(2000-04-01\). ["On Markov Chains for Independent Sets"](https://www.sciencedirect.com/science/article/pii/S0196677499910714). _Journal of Algorithms_. __35__ \(1\): 17–49. [doi](doi%20(identifier).md):[10.1006/jagm.1999.1071](https://doi.org/10.1006%2Fjagm.1999.1071). [ISSN](ISSN%20(identifier).md) [0196-6774](https://search.worldcat.org/issn/0196-6774). <a id="^ref-23"></a>^ref-23
24. <a id="CITEREFSly2010"></a> Sly, Allan \(2010\). "Computational Transition at the Uniqueness Threshold". _2010 IEEE 51st Annual Symposium on Foundations of Computer Science_. pp. 287–296. [arXiv](ArXiv%20(identifier).md):[1005.5584](https://arxiv.org/abs/1005.5584). [doi](doi%20(identifier).md):[10.1109/FOCS.2010.34](https://doi.org/10.1109%2FFOCS.2010.34). [ISBN](ISBN%20(identifier).md) [978-1-4244-8525-3](https://en.wikipedia.org/wiki/Special:BookSources/978-1-4244-8525-3). [S2CID](S2CID%20(identifier).md#S2CID) [901126](https://api.semanticscholar.org/CorpusID:901126). <a id="^ref-24"></a>^ref-24
25. <a id="CITEREFBezákováGalanisGoldbergGuo2019"></a> Bezáková, Ivona; Galanis, Andreas; Goldberg, Leslie Ann; Guo, Heng; Štefankovič, Daniel \(2019\). ["Approximation via Correlation Decay When Strong Spatial Mixing Fails"](https://epubs.siam.org/doi/10.1137/16M1083906). _SIAM Journal on Computing_. __48__ \(2\): 279–349. [arXiv](ArXiv%20(identifier).md):[1510.09193](https://arxiv.org/abs/1510.09193). [doi](doi%20(identifier).md):[10.1137/16M1083906](https://doi.org/10.1137%2F16M1083906). [ISSN](ISSN%20(identifier).md) [0097-5397](https://search.worldcat.org/issn/0097-5397). [S2CID](S2CID%20(identifier).md#S2CID) [131975798](https://api.semanticscholar.org/CorpusID:131975798). <a id="^ref-25"></a>^ref-25
26. <a id="CITEREFXiaZhangZhao2007"></a> Xia, Mingji; Zhang, Peng; Zhao, Wenbo \(2007-09-24\). ["Computational complexity of counting problems on 3-regular planar graphs"](https://www.sciencedirect.com/science/article/pii/S0304397507004653). _Theoretical Computer Science_. Theory and Applications of Models of Computation. __384__ \(1\): 111–125. [doi](doi%20(identifier).md):[10.1016/j.tcs.2007.05.023](https://doi.org/10.1016%2Fj.tcs.2007.05.023). [ISSN](ISSN%20(identifier).md) [0304-3975](https://search.worldcat.org/issn/0304-3975)., quoted in <a id="CITEREFCurticapeanDellFominGoldberg2019"></a> Curticapean, Radu; Dell, Holger; Fomin, Fedor; Goldberg, Leslie Ann; Lapinskas, John \(2019-10-01\). ["A Fixed-Parameter Perspective on \#BIS"](https://doi.org/10.1007%2Fs00453-019-00606-4). _Algorithmica_. __81__ \(10\): 3844–3864. [arXiv](ArXiv%20(identifier).md):[1702.05543](https://arxiv.org/abs/1702.05543). [doi](doi%20(identifier).md):[10.1007/s00453-019-00606-4](https://doi.org/10.1007%2Fs00453-019-00606-4). [hdl](hdl%20(identifier).md):[1983/ecb5c34c-d6be-44ec-97ea-080f57c5e6af](https://hdl.handle.net/1983%2Fecb5c34c-d6be-44ec-97ea-080f57c5e6af). [ISSN](ISSN%20(identifier).md) [1432-0541](https://search.worldcat.org/issn/1432-0541). [S2CID](S2CID%20(identifier).md#S2CID) [3626662](https://api.semanticscholar.org/CorpusID:3626662). <a id="^ref-26"></a>^ref-26
27. <a id="CITEREFCannonPerkins2020"></a> Cannon, Sarah; Perkins, Will \(2020\). Chawla, Shuchi \(ed.\). [_Proceedings of the Fourteenth Annual ACM-SIAM Symposium on Discrete Algorithms_](https://epubs.siam.org/doi/book/10.1137/1.9781611975994). Philadelphia, PA: Society for Industrial and Applied Mathematics. [arXiv](ArXiv%20(identifier).md):[1906.01666](https://arxiv.org/abs/1906.01666). [doi](doi%20(identifier).md):[10.1137/1.9781611975994.88](https://doi.org/10.1137%2F1.9781611975994.88). [ISBN](ISBN%20(identifier).md) [978-1-61197-599-4](https://en.wikipedia.org/wiki/Special:BookSources/978-1-61197-599-4). [S2CID](S2CID%20(identifier).md#S2CID) [174799567](https://api.semanticscholar.org/CorpusID:174799567). <a id="^ref-27"></a>^ref-27
28. <a id="CITEREFSkiena, Steven S.2012"></a> Skiena, Steven S. \(2012\). _The algorithm design manual_. Springer. [ISBN](ISBN%20(identifier).md) [978-1-84800-069-8](https://en.wikipedia.org/wiki/Special:BookSources/978-1-84800-069-8). [OCLC](OCLC%20(identifier).md#identifiers%20and%20linked%20data) [820425142](https://search.worldcat.org/oclc/820425142). <a id="^ref-28"></a>^ref-28

## references

- <a id="CITEREFBaker1994"></a> [Baker, Brenda S.](Brenda%20Baker.md) \(1994\), "Approximation algorithms for NP-complete problems on planar graphs", _[Journal of the ACM](Journal%20of%20the%20ACM.md)_, __41__ \(1\): 153–180, [doi](doi%20(identifier).md):[10.1145/174644.174650](https://doi.org/10.1145%2F174644.174650), [S2CID](S2CID%20(identifier).md#S2CID) [9706753](https://api.semanticscholar.org/CorpusID:9706753).
- <a id="CITEREFBermanFujito1995"></a> Berman, Piotr; Fujito, Toshihiro \(1995\), "On approximation properties of the Independent set problem for degree 3 graphs", [_Algorithms and Data Structures_](Workshop%20on%20Algorithms%20and%20Data%20Structures.md), Lecture Notes in Computer Science, vol. 955, [Springer-Verlag](Springer-Verlag.md#history), pp. 449–460, [doi](doi%20(identifier).md):[10.1007/3-540-60220-8\_84](https://doi.org/10.1007%2F3-540-60220-8_84), [ISBN](ISBN%20(identifier).md) [978-3-540-60220-0](https://en.wikipedia.org/wiki/Special:BookSources/978-3-540-60220-0).
- <a id="CITEREFBermanKarpinski1999"></a> Berman, Piotr; Karpinski, Marek \(1999\), "On some tighter inapproximability results", _Automata, Languages and Programming, 26th International Colloquium, ICALP'99 Prague_, [Lecture Notes in Computer Science](Lecture%20Notes%20in%20Computer%20Science.md), vol. 1644, Prague: [Springer-Verlag](Springer-Verlag.md#history), pp. 200–209, [doi](doi%20(identifier).md):[10.1007/3-540-48523-6](https://doi.org/10.1007%2F3-540-48523-6), [ISBN](ISBN%20(identifier).md) [978-3-540-66224-2](https://en.wikipedia.org/wiki/Special:BookSources/978-3-540-66224-2), [S2CID](S2CID%20(identifier).md#S2CID) [23288736](https://api.semanticscholar.org/CorpusID:23288736)
- <a id="CITEREFBourgeoisEscoffierPaschosvan Rooij2010"></a> Bourgeois, Nicolas; Escoffier, Bruno; Paschos, Vangelis Th.; van Rooij, Johan M. M. \(2010\), "A bottom-up method and fast algorithms for MAX INDEPENDENT SET", [_Algorithm Theory - SWAT 2010_](SWAT%20and%20WADS%20conferences.md), Lecture Notes in Computer Science, vol. 6139, Berlin: Springer, pp. 62–73, [Bibcode](bibcode%20(identifier).md):[2010LNCS.6139...62B](https://scixplorer.org/abs/2010LNCS.6139...62B), [doi](doi%20(identifier).md):[10.1007/978-3-642-13731-0\_7](https://doi.org/10.1007%2F978-3-642-13731-0_7), [ISBN](ISBN%20(identifier).md) [978-3-642-13730-3](https://en.wikipedia.org/wiki/Special:BookSources/978-3-642-13730-3), [MR](MR%20(identifier).md) [2678485](https://mathscinet.ams.org/mathscinet-getitem?mr=2678485).
- <a id="CITEREFChan2003"></a> [Chan, T. M.](Timothy%20M.%20Chan.md) \(2003\), "Polynomial-time approximation schemes for packing and piercing fat objects", _Journal of Algorithms_, __46__ \(2\): 178–189, [doi](doi%20(identifier).md):[10.1016/s0196-6774\(02\)00294-8](https://doi.org/10.1016%2Fs0196-6774%2802%2900294-8).
- <a id="CITEREFChanHar-Peled2012"></a> [Chan, T. M.](Timothy%20M.%20Chan.md); [Har-Peled, S.](Sariel%20Har-Peled.md) \(2012\), "Approximation algorithms for maximum independent set of pseudo-disks", _[Discrete & Computational Geometry](Discrete%20&%20Computational%20Geometry.md)_, __48__ \(2\): 373, [arXiv](ArXiv%20(identifier).md):[1103.1431](https://arxiv.org/abs/1103.1431), [doi](doi%20(identifier).md):[10.1007/s00454-012-9417-5](https://doi.org/10.1007%2Fs00454-012-9417-5), [S2CID](S2CID%20(identifier).md#S2CID) [38183751](https://api.semanticscholar.org/CorpusID:38183751).
- <a id="CITEREFChibaNishizeki1985"></a> Chiba, N.; [Nishizeki, T.](Takao%20Nishizeki.md) \(1985\), "Arboricity and subgraph listing algorithms", _[SIAM Journal on Computing](SIAM%20Journal%20on%20Computing.md)_, __14__ \(1\): 210–223, [doi](doi%20(identifier).md):[10.1137/0214017](https://doi.org/10.1137%2F0214017), [S2CID](S2CID%20(identifier).md#S2CID) [207051803](https://api.semanticscholar.org/CorpusID:207051803).
- <a id="CITEREFErlebachJansenSeidel2005"></a> Erlebach, T.; Jansen, K.; Seidel, E. \(2005\), "Polynomial-Time Approximation Schemes for Geometric Intersection Graphs", _SIAM Journal on Computing_, __34__ \(6\): 1302, [doi](doi%20(identifier).md):[10.1137/s0097539702402676](https://doi.org/10.1137%2Fs0097539702402676).
- <a id="CITEREFFaenzaOrioloStauffer2014"></a> Faenza, Yuri; Oriolo, Gianpaolo; Stauffer, Gautier \(2014\), ["Solving the Weighted Stable Set Problem in Claw-Free Graphs"](http://infoscience.epfl.ch/record/202549), _Journal of the ACM_, __61__ \(4\): 1–41, [doi](doi%20(identifier).md):[10.1145/2629600](https://doi.org/10.1145%2F2629600), [S2CID](S2CID%20(identifier).md#S2CID) [1995056](https://api.semanticscholar.org/CorpusID:1995056).
- <a id="CITEREFFominGrandoniKratsch2009"></a> Fomin, Fedor V.; Grandoni, Fabrizio; Kratsch, Dieter \(2009\), "A measure & conquer approach for the analysis of exact algorithms", _Journal of the ACM_, __56__ \(5\): 1–32, [doi](doi%20(identifier).md):[10.1145/1552285.1552286](https://doi.org/10.1145%2F1552285.1552286), [S2CID](S2CID%20(identifier).md#S2CID) [1186651](https://api.semanticscholar.org/CorpusID:1186651), article no. 25,.
- <a id="CITEREFFrank1976"></a> [Frank, András](András%20Frank.md) \(1976\), "Some polynomial algorithms for certain graphs and hypergraphs", _Congressus Numerantium_, __XV__: 211–226.
- <a id="CITEREFFüredi1987"></a> [Füredi, Zoltán](Zoltán%20Füredi.md) \(1987\), "The number of maximal independent sets in connected graphs", _[Journal of Graph Theory](Journal%20of%20Graph%20Theory.md)_, __11__ \(4\): 463–470, [doi](doi%20(identifier).md):[10.1002/jgt.3190110403](https://doi.org/10.1002%2Fjgt.3190110403).
- <a id="CITEREFGodsilRoyle2001"></a> [Godsil, Chris](Chris%20Godsil.md); [Royle, Gordon](Gordon%20Royle.md) \(2001\), _Algebraic Graph Theory_, New York: [Springer](Springer%20Science+Business%20Media.md), [ISBN](ISBN%20(identifier).md) [978-0-387-95220-8](https://en.wikipedia.org/wiki/Special:BookSources/978-0-387-95220-8).
- <a id="CITEREFGrohe2003"></a> [Grohe, Martin](Martin%20Grohe.md) \(2003\), "Local tree-width, excluded minors, and approximation algorithms", _[Combinatorica](combinatorica.md)_, __23__ \(4\): 613–632, [arXiv](ArXiv%20(identifier).md):[math/0001128](https://arxiv.org/abs/math/0001128), [doi](doi%20(identifier).md):[10.1007/s00493-003-0037-9](https://doi.org/10.1007%2Fs00493-003-0037-9), [S2CID](S2CID%20(identifier).md#S2CID) [11751235](https://api.semanticscholar.org/CorpusID:11751235).
- <a id="CITEREFGrötschelLovászSchrijver1993"></a> [Grötschel, Martin](Martin%20Grötschel.md); [Lovász, László](László%20Lovász.md); [Schrijver, Alexander](Alexander%20Schrijver.md) \(1993\), [_Geometric algorithms and combinatorial optimization_](https://books.google.com/books?id=hWvmCAAAQBAJ&pg=PA281), Algorithms and Combinatorics, vol. 2 \(2nd ed.\), Springer-Verlag, Berlin, [doi](doi%20(identifier).md):[10.1007/978-3-642-78240-4](https://doi.org/10.1007%2F978-3-642-78240-4), [ISBN](ISBN%20(identifier).md) [978-3-642-78242-8](https://en.wikipedia.org/wiki/Special:BookSources/978-3-642-78242-8), [MR](MR%20(identifier).md) [1261419](https://mathscinet.ams.org/mathscinet-getitem?mr=1261419).
- <a id="CITEREFHalldórssonRadhakrishnan1997"></a> Halldórsson, M. M.; Radhakrishnan, J. \(1997\), "Greed is good: Approximating independent sets in sparse and bounded-degree graphs", _[Algorithmica](algorithmica.md)_, __18__ \(1\): 145–163, [doi](doi%20(identifier).md):[10.1007/BF02523693](https://doi.org/10.1007%2FBF02523693), [S2CID](S2CID%20(identifier).md#S2CID) [4661668](https://api.semanticscholar.org/CorpusID:4661668).
- <a id="CITEREFKorshunov1974"></a> Korshunov, A.D. \(1974\), "Coefficient of Internal Stability", _Kibernetika_ \(in Ukrainian\), __10__ \(1\): 17–28, [doi](doi%20(identifier).md):[10.1007/BF01069014](https://doi.org/10.1007%2FBF01069014), [S2CID](S2CID%20(identifier).md#S2CID) [120343511](https://api.semanticscholar.org/CorpusID:120343511).
- <a id="CITEREFLokshtanovVatshelleVillanger2014"></a> Lokshtanov, D.; Vatshelle, M.; Villanger, Y. \(2014\), "Independent sets in _P_<sub>5</sub>-free graphs in polynomial time", _[SODA \(Symposium on Discrete Algorithms\)](SODA%20(Symposium%20on%20Discrete%20Algorithms).md)_: 570–581.
- <a id="CITEREFLuby1986"></a> [Luby, Michael](Michael%20Luby.md) \(1986\), "A simple parallel algorithm for the maximal independent set problem", _[SIAM Journal on Computing](SIAM%20Journal%20on%20Computing.md)_, __15__ \(4\): 1036–1053, [doi](doi%20(identifier).md):[10.1137/0215074](https://doi.org/10.1137%2F0215074), [MR](MR%20(identifier).md) [0861369](https://mathscinet.ams.org/mathscinet-getitem?mr=0861369).
- <a id="CITEREFMinty1980"></a> Minty, G.J. \(1980\), "On maximal independent sets of vertices in claw-free graphs", _[Journal of Combinatorial Theory, Series B](Journal%20of%20Combinatorial%20Theory,%20Series%20B.md)_, __28__ \(3\): 284–304, [doi](doi%20(identifier).md):[10.1016/0095-8956\(80\)90074-x](https://doi.org/10.1016%2F0095-8956%2880%2990074-x).
- <a id="CITEREFMoonMoser1965"></a> Moon, J.W.; [Moser, Leo](Leo%20Moser.md) \(1965\), "On cliques in graphs", _[Israel Journal of Mathematics](Israel%20Journal%20of%20Mathematics.md)_, __3__ \(1\): 23–28, [doi](doi%20(identifier).md):[10.1007/BF02760024](https://doi.org/10.1007%2FBF02760024), [MR](MR%20(identifier).md) [0182577](https://mathscinet.ams.org/mathscinet-getitem?mr=0182577), [S2CID](S2CID%20(identifier).md#S2CID) [9855414](https://api.semanticscholar.org/CorpusID:9855414).
- <a id="CITEREFNakamuraTamura2001"></a> Nakamura, D.; Tamura, A. \(2001\), "A revision of Minty's algorithm for finding a maximum weight stable set in a claw-free graph", _[Journal of Operations Research Society Japan](Journal%20of%20Operations%20Research%20Society%20Japan.md)_, __44__ \(2\): 194–204, [doi](doi%20(identifier).md):[10.15807/jorsj.44.194](https://doi.org/10.15807%2Fjorsj.44.194).
- <a id="CITEREFNobiliSassano2015"></a> Nobili, P.; Sassano, A. \(2015\), _An O\(n^2 log n\) algorithm for the weighted stable set problem in claw-free graphs_, [arXiv](ArXiv%20(identifier).md):[1501.05775](https://arxiv.org/abs/1501.05775), [Bibcode](bibcode%20(identifier).md):[2015arXiv150105775N](https://scixplorer.org/abs/2015arXiv150105775N)
- <a id="CITEREFRobson1986"></a> Robson, J. M. \(1986\), "Algorithms for maximum independent sets", _Journal of Algorithms_, __7__ \(3\): 425–440, [doi](doi%20(identifier).md):[10.1016/0196-6774\(86\)90032-5](https://doi.org/10.1016%2F0196-6774%2886%2990032-5).
- <a id="CITEREFSbihi1980"></a> [Sbihi, Najiba](Najiba%20Sbihi.md) \(1980\), "Algorithme de recherche d'un stable de cardinalité maximum dans un graphe sans étoile", _Discrete Mathematics_ \(in French\), __29__ \(1\): 53–76, [doi](doi%20(identifier).md):[10.1016/0012-365X\(90\)90287-R](https://doi.org/10.1016%2F0012-365X%2890%2990287-R), [MR](MR%20(identifier).md) [0553650](https://mathscinet.ams.org/mathscinet-getitem?mr=0553650).
- <a id="CITEREFXiaoNagamochi2017"></a> Xiao, Mingyu; Nagamochi, Hiroshi \(2017\), "Exact algorithms for maximum independent set", _[Information and Computation](Information%20and%20Computation.md)_, __255__: 126–146, [arXiv](ArXiv%20(identifier).md):[1312.6260](https://arxiv.org/abs/1312.6260), [doi](doi%20(identifier).md):[10.1016/j.ic.2017.06.001](https://doi.org/10.1016%2Fj.ic.2017.06.001), [S2CID](S2CID%20(identifier).md#S2CID) [1714739](https://api.semanticscholar.org/CorpusID:1714739).
- <a id="CITEREFXiaoNagamochi2013"></a> Xiao, Mingyu; Nagamochi, Hiroshi \(2013\), "Confining sets and avoiding bottleneck cases: A simple maximum independent set algorithm in degree-3 graphs", _[Theoretical Computer Science](Theoretical%20Computer%20Science.md)_, __469__: 92–104, [doi](doi%20(identifier).md):[10.1016/j.tcs.2012.09.022](https://doi.org/10.1016%2Fj.tcs.2012.09.022).
- <a id="CITEREFTarjan1985"></a> [Tarjan, R.E.](Robert%20Endre%20Tarjan.md) \(1985\), "Decomposition by clique separators", _Discrete Mathematics_, __55__ \(2\): 221–232, [doi](doi%20(identifier).md):[10.1016/0012-365x\(85\)90051-2](https://doi.org/10.1016%2F0012-365x%2885%2990051-2).

## external links

- <a id="CITEREFWeisstein"></a> [Weisstein, Eric W.](Eric%20W.%20Weisstein.md) ["Maximal Independent Vertex Set"](https://mathworld.wolfram.com/MaximalIndependentVertexSet.html). _[MathWorld](MathWorld.md)_.
- [Challenging Benchmarks for Maximum Clique, Maximum Independent Set, Minimum Vertex Cover and Vertex Coloring](http://www.nlsde.buaa.edu.cn/~kexu/benchmarks/graph-benchmarks.htm) [Archived](https://web.archive.org/web/20130529163947/http://www.nlsde.buaa.edu.cn/~kexu/benchmarks/graph-benchmarks.htm) 2013-05-29 at the [Wayback Machine](Wayback%20Machine.md)
- [Independent Set and Vertex Cover](http://www.hananayad.com/teaching/syde423/IndependentSet.pdf), Hanan Ayad.

> [Categories](https://en.wikipedia.org/wiki/Help:Category):
>
> - [Graph theory objects](https://en.wikipedia.org/wiki/Category:Graph%20theory%20objects)
> - [NP-complete problems](https://en.wikipedia.org/wiki/Category:NP-complete%20problems)
> - [Computational problems in graph theory](https://en.wikipedia.org/wiki/Category:Computational%20problems%20in%20graph%20theory)
