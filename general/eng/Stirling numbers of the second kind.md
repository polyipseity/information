---
aliases:
  - Stirling number of the second kind
  - Stirling numbers of the second kind
  - Stirling partition number
  - Stirling partition numbers
tags:
  - flashcard/active/general/eng/Stirling_numbers_of_the_second_kind
  - language/in/English
---

# Stirling numbers of the second kind

In [mathematics](mathematics.md), particularly in {@{[combinatorics](combinatorics.md)}@}, {@{a __Stirling number of the second kind__ (or __Stirling partition number__)}@} is {@{the number of ways to [partition a set](partition%20of%20a%20set.md) of _n_ objects into _k_ non-empty subsets}@} and is denoted by {@{$S(n,k)$ or $\textstyle \left\{ {n \atop k}\right\}$}@}.<sup>[\[1\]](#^ref-1)</sup> Stirling numbers of the second kind occur in {@{the field of [mathematics](mathematics.md) called [combinatorics](combinatorics.md) and the study of [partitions](integer%20partition.md)}@}. They are named {@{after [James Stirling](James%20Stirling%20(mathematician).md)}@}. <!--SR:!2029-10-16,1411,350!2029-10-17,1412,350!2029-11-19,1438,350!2029-11-06,1428,350!2028-02-26,912,330!2029-09-23,1392,350-->

{@{The Stirling numbers of the [first](Stirling%20numbers%20of%20the%20first%20kind.md) and second kind}@} can be {@{understood as inverses of one another when viewed as [triangular matrices](triangular%20matrix.md)}@}. This article is {@{devoted to specifics of Stirling numbers of the second kind}@}. {@{Identities linking the two kinds}@} appear in the article on [Stirling numbers](Stirling%20number.md). <!--SR:!2029-09-11,1384,350!2029-09-07,1381,350!2029-09-09,1383,350!2029-11-10,1432,350-->

## definition

{@{The Stirling numbers of the second kind}@}, written {@{$S(n,k)$ or $\lbrace \textstyle {n \atop k}\rbrace$ or with other notations}@}, count {@{the number of ways to [partition](partition%20of%20a%20set.md) a [set](set%20(mathematics).md) of $n$ labelled objects into $k$ nonempty unlabelled subsets}@}. Equivalently, they count {@{the number of different [equivalence relations](equivalence%20relation.md) with precisely $k$ equivalence classes that can be defined on an $n$ element set}@}. In fact, there is {@{a [bijection](bijection.md) between the set of partitions and the set of equivalence relations on a given set}@}. Obviously, <p> {@{$\left\{ {n \atop n}\right\}=1$ for _n_ ≥ 0, and $\left\{ {n \atop 1}\right\}=1$ for _n_ ≥ 1}@}, <p> as {@{the only way to partition an _n_-element set into _n_ parts}@} is to put {@{each element of the set into its own part}@}, and {@{the only way to partition a nonempty set into one part}@} is to {@{put all of the elements in the same part}@}. Unlike {@{[Stirling numbers of the first kind](Stirling%20numbers%20of%20the%20first%20kind.md)}@}, they can be {@{calculated using a one-sum formula}@}:<sup>[\[2\]](#^ref-2)</sup> {@{$$\left\{ {n \atop k}\right\}={\frac {1}{k!} }\sum _{i=0}^{k}(-1)^{k-i}{\binom {k}{i} }i^{n}=\sum _{i=0}^{k}{\frac {(-1)^{k-i}i^{n} }{(k-i)!i!} }.$$}@} <!--SR:!2029-09-20,1390,350!2029-08-14,1363,350!2029-08-01,1351,350!2029-11-18,1438,350!2029-11-24,1443,350!2029-10-01,1398,350!2029-11-15,1436,350!2028-06-16,951,330!2027-12-09,867,330!2029-05-21,1124,270!fsrs,2029-01-17T00:00:00.000Z,912,912.24178596,1,2,9,0,0,2026-07-20T00:00:00.000Z!fsrs,2028-10-20T09:21:25.876Z,859,858.73746212,1,2,8,0,0,2026-06-14T09:21:25.876Z!fsrs,2027-08-20T01:38:10.689Z,438,437.65401187,2.60511587,2,8,0,0,2026-06-08T01:38:10.689Z-->

{@{The Stirling numbers of the first kind}@} may be characterized as {@{the numbers that arise when one expresses}@} {@{powers of an indeterminate _x_ in terms of the [falling factorials](falling%20and%20rising%20factorials.md)}@}<sup>[\[3\]](#^ref-3)</sup> {@{$$(x)_{n}=x(x-1)(x-2)\cdots (x-n+1) \,.$$}@} \(In particular, {@{(_x_)<sub>0</sub> = 1}@} because it is {@{an [empty product](empty%20product.md)}@}.\) <!--SR:!2028-05-16,977,330!2029-09-01,1375,350!2029-09-22,1392,350!2027-06-15,435,392!2027-06-09,430,392!2027-07-16,449,392-->

{@{Stirling numbers of the second kind}@} satisfy {@{the relation $$\sum _{k=0}^{n}\left\{ {n \atop k}\right\}(x)_{k}=x^{n}.$$}@} <!--SR:!2029-10-31,1423,350!2028-11-24,1047,290-->

## notation

{@{Various notations}@} have been used for {@{Stirling numbers of the second kind}@}. {@{The brace notation $\textstyle \lbrace {n \atop k}\rbrace$}@} was {@{used by Imanuel Marx and Antonio Salmeri in 1962 for variants of these numbers}@}.<sup>[\[4\]](#^ref-4)</sup><sup>[\[5\]](#^ref-5)</sup> This led {@{[Knuth](Donald%20Knuth.md) to use it, as shown here, in the first volume of _[The Art of Computer Programming](The%20Art%20of%20Computer%20Programming.md)_ (1968)}@}.<sup>[\[6\]](#^ref-6)</sup><sup>[\[7\]](#^ref-7)</sup> According to the third edition of _The Art of Computer Programming_, this notation was {@{also used earlier by [Jovan Karamata](Jovan%20Karamata.md) in 1935}@}.<sup>[\[8\]](#^ref-8)</sup><sup>[\[9\]](#^ref-9)</sup> {@{The notation _S_(_n_, _k_)}@} was used by {@{[Richard Stanley](Richard%20P.%20Stanley.md) in his book _[Enumerative Combinatorics](enumerative%20combinatorics.md)_ and also, much earlier, by many other writers}@}.<sup>[\[6\]](#^ref-6)</sup> <!--SR:!2029-09-14,1385,350!2029-11-17,1437,350!2029-09-17,1388,350!2030-04-01,1466,310!2028-04-29,961,330!2029-11-09,1431,350!2029-11-26,1445,350!2027-07-26,689,310-->

The notations used on this page for Stirling numbers are {@{not universal, and may conflict with notations in other sources}@}. <!--SR:!2028-03-21,931,330-->

## relation to Bell numbers

- see: [Bell number](Bell%20number.md)

Since {@{the Stirling number $\left\{ {n \atop k}\right\}$ counts set partitions of an _n_-element set into _k_ parts}@}, {@{the sum $$B_{n}=\sum _{k=0}^{n}\left\{ {n \atop k}\right\}$$ over all values of _k_}@} is {@{the total number of partitions of a set with _n_ members}@}. This number is {@{known as the _n_-th [Bell number](Bell%20number.md)}@}. <!--SR:!2029-09-28,1397,350!2029-11-07,1430,350!2029-05-31,1301,350!2028-02-29,915,330-->

Analogously, {@{the [ordered Bell numbers](ordered%20Bell%20number.md)}@} can be computed from {@{the Stirling numbers of the second kind via $$a_{n}=\sum _{k=0}^{n}k!\left\{ {n \atop k}\right\}.$$}@}<sup>[\[10\]](#^ref-10)</sup> <!--SR:!2029-08-12,1360,350!fsrs,2032-08-19T00:00:00.000Z,2088,2087.94824281,1,2,10,0,0,2026-12-01T00:00:00.000Z-->

## table of values

Below is {@{a [triangular array](triangular%20array.md) of values for the Stirling numbers of the second kind}@} (sequence {@{[A008277](https://oeis.org/A008277)}@} in the [OEIS](On-Line%20Encyclopedia%20of%20Integer%20Sequences.md)): <!--SR:!2028-04-02,939,330!2027-09-15,656,270-->

| ___k___\\___n___ | __0__ | __1__ | __2__ | __3__ | __4__ | __5__ | __6__ | __7__ | __8__ | __9__ | __10__ |
| ----------------:| -----:| -----:| -----:| -----:| -----:| -----:| -----:| -----:| -----:| -----:| ------:|
| __0__            | 1     |       |       |       |       |       |       |       |       |       |        |
| __1__            | 0     | 1     |       |       |       |       |       |       |       |       |        |
| __2__            | 0     | 1     | 1     |       |       |       |       |       |       |       |        |
| __3__            | 0     | 1     | 3     | 1     |       |       |       |       |       |       |        |
| __4__            | 0     | 1     | 7     | 6     | 1     |       |       |       |       |       |        |
| __5__            | 0     | 1     | 15    | 25    | 10    | 1     |       |       |       |       |        |
| __6__            | 0     | 1     | 31    | 90    | 65    | 15    | 1     |       |       |       |        |
| __7__            | 0     | 1     | 63    | 301   | 350   | 140   | 21    | 1     |       |       |        |
| __8__            | 0     | 1     | 127   | 966   | 1701  | 1050  | 266   | 28    | 1     |       |        |
| __9__            | 0     | 1     | 255   | 3025  | 7770  | 6951  | 2646  | 462   | 36    | 1     |        |
| __10__           | 0     | 1     | 511   | 9330  | 34105 | 42525 | 22827 | 5880  | 750   | 45    | 1      |

As with {@{the [binomial coefficients](binomial%20coefficient.md)}@}, this table {@{could be extended to _k_ > _n_, but the entries would all be 0}@}. <!--SR:!2029-05-08,1283,350!2029-09-12,1384,350-->

## properties

### recurrence relation

Stirling numbers of the second kind {@{obey the recurrence relation $$\left\{ {n+1 \atop k}\right\}=k\left\{ {n \atop k}\right\}+\left\{ {n \atop k-1}\right\}\quad {\text{for} }\;0<k<n$$}@} with {@{initial conditions $$\left\{ {n \atop n}\right\}=1\quad {\text{ for} }\;n\geq 0\quad {\text{ and } }\quad \left\{ {n \atop 0}\right\}=\left\{ {0 \atop n}\right\}=0\quad {\text{ for } }n>0{\text{.} }$$}@} <!--SR:!fsrs,2030-05-16T00:00:00.000Z,1427,1427.28592429,1.98030797,2,10,0,0,2026-06-19T00:00:00.000Z!2029-10-24,1418,350-->

For instance, the number 25 in column _k_ = 3 and row _n_ = 5 is given by 25 = 7 + (3×6), where 7 is the number above and to the left of 25, 6 is the number above 25 and 3 is the column containing the 6.

To prove this recurrence, observe that {@{a partition of the ⁠$n+1$⁠ objects into _k_ nonempty subsets either contains the ⁠$(n+1)$⁠-th object as a singleton or it does not}@}. The number of ways that the singleton is {@{one of the subsets is given by $$\left\{ {n \atop k-1}\right\}$$ since we must partition the remaining _n_ objects into the available ⁠$k-1$⁠ subsets}@}. In the other case {@{the ⁠$(n+1)$⁠-th object belongs to a subset containing other objects}@}. The number of ways is {@{given by $$k\left\{ {n \atop k}\right\}$$}@} since we partition {@{all objects other than the ⁠$(n+1)$⁠-th into _k_ subsets}@}, and then we are {@{left with _k_ choices for inserting object ⁠$n+1$}@}⁠. {@{Summing these two values}@} gives the desired result. <!--SR:!2029-11-14,1435,350!2027-06-11,653,310!2029-11-13,1434,350!2029-08-31,1372,350!2028-08-17,996,330!2027-11-15,849,330!2027-06-23,441,392-->

Another recurrence relation is {@{given by $$\left\lbrace {\begin{matrix}n\\k\end{matrix} }\right\rbrace ={\frac {k^{n} }{k!} }-\sum _{r=0}^{k-1}{\frac {\left\lbrace {\begin{matrix}n\\r\end{matrix} }\right\rbrace }{(k-r)!} }\,,$$}@} which follows from evaluating $\sum _{r=0}^{n}\left\{ {n \atop r}\right\}(x)_{r}=x^{n}$ at $x=k$. (annotation: The details are {@{$$\begin{aligned} \sum_{r = 0}^n \begin{Bmatrix} n \\ r \end{Bmatrix} (k)_r & = k^n \\ \begin{Bmatrix} n \\ k \end{Bmatrix} (k)_k & = k^n - \sum_{r = 0}^{k - 1} \begin{Bmatrix} n \\ r \end{Bmatrix} (k)_r - \sum_{r = k + 1}^n \begin{Bmatrix} n \\ r \end{Bmatrix} (k)_r \\ \begin{Bmatrix} n \\ k \end{Bmatrix} k! & = k^n - \sum_{r = 0}^{k - 1} \begin{Bmatrix} n \\ r \end{Bmatrix} (k)_r && (k)_r = 0\text{ for }r > k \\ \begin{Bmatrix} n \\ k \end{Bmatrix} & = \frac {k^n} {k!} - \sum_{r = 0}^{k - 1} \begin{Bmatrix} n \\ r \end{Bmatrix} \frac 1 {(k - r)!} \,. \end{aligned}$$}@}) <!--SR:!2028-04-11,709,230!2027-11-17,705,270-->

### simple identities

Some simple identities include {@{$$\left\{ {n \atop n-1}\right\}={\binom {n}{2} }.$$}@} This is because {@{dividing _n_ elements into _n_ − 1 sets}@} necessarily means {@{dividing it into one set of size 2 and _n_ − 2 sets of size 1}@}. Therefore we need {@{only pick those two elements}@}; and {@{$$\left\{ {n \atop 2}\right\}=2^{n-1}-1.$$}@} To see this, first note that {@{there are 2<sup>_n_</sup> _ordered_ pairs of complementary subsets _A_ and _B_}@}. In one case, {@{_A_ is empty, and in another _B_ is empty}@}, so {@{2<sup>_n_</sup> − 2 ordered pairs of subsets remain}@}. Finally, since we want {@{_unordered_ pairs rather than _ordered_ pairs}@} we {@{divide this last number by 2}@}, giving the result above. <!--SR:!2029-05-12,1286,350!2028-07-22,977,330!2027-09-17,798,330!2027-12-04,862,330!2029-09-08,1382,350!2028-01-22,885,330!2027-07-03,476,387!2027-07-02,475,387!2027-06-27,471,387!2027-07-07,480,387-->

{@{Another explicit expansion}@} of {@{the recurrence-relation}@} gives {@{identities in the spirit of the above example}@}. <!--SR:!2027-07-01,474,387!2027-07-06,479,387!2027-06-28,472,387-->

### identities

{@{The table in section 6.1 of _Concrete Mathematics_}@} provides {@{a plethora of generalized forms of finite sums involving the Stirling numbers}@}. Several particular finite sums relevant to this article include <!--SR:!2029-09-25,1393,350!2028-03-26,935,330-->

- increment by binomial coefficient ::@:: $$\left\{ {n+1 \atop k+1}\right\}=\sum _{j=k}^{n}{n \choose j}\left\{ {j \atop k}\right\}$$ \(annotation: Choose _n_ - _j_ elements from _n_ + 1 elements to form a maybe empty partition. Add the 1 element to ensure it is nonempty. Partition the remaining _j_ elements into _k_ partitions.\) <!--SR:!2027-10-27,691,270!2027-07-16,679,310-->
- increment by combinatorial argument ::@:: $$\left\{ {n+1 \atop k+1}\right\}=\sum _{j=k}^{n}(k+1)^{n-j}\left\{ {j \atop k}\right\}$$ \(annotation: Each summation term finds the number given that the $j + 1$-th element is _not_ in a partition with any element before it _and_ elements after the $j + 1$-th are in a partition with any element before it. The uniqueness is easily seen. The completeness is seen by considering the maximum of the minimums of the partitions.\) <!--SR:!2029-02-27,1000,270!2027-11-26,710,270-->
- increment by summing up to _k_ ::@:: $$\left\{ {n+k+1 \atop k}\right\}=\sum _{j=0}^{k}j\left\{ {n+j \atop j}\right\}$$ <!--SR:!2027-11-14,702,270!2027-05-14,588,270-->
- partition then choose partitions ::@:: $$\left\{ {n \atop \ell +m}\right\}{\binom {\ell +m}{\ell } }=\sum _{k}{\binom {n}{k} }\left\{ {k \atop \ell }\right\}\left\{ {n-k \atop m}\right\}$$ (annotation: Choose _k_ elements from _n_ elements. Partition _k_ elements into the chosen _l_ partitions. Partition the remaining _n_ − _k_ elements into the unchosen _m_ partitions.) <!--SR:!fsrs,2030-09-03T00:00:00.000Z,1506,1506.33883008,1.98030797,2,10,0,0,2026-07-20T00:00:00.000Z!2028-04-25,958,330-->

### explicit formula

{@{The Stirling numbers of the second kind}@} are given by the explicit formula: {@{$$\left\{ {n \atop k}\right\}={\frac {1}{k!} }\sum _{j=0}^{k}(-1)^{k-j}{k \choose j}j^{n}=\sum _{j=0}^{k}{\frac {(-1)^{k-j}j^{n} }{(k-j)!j!} }.$$}@}
This can be derived by {@{using [inclusion-exclusion](inclusion–exclusion%20principle.md) to count the surjections from _n_ to _k_ and using the fact that the number of such surjections is $k!\left\{ {n \atop k}\right\}$}@}. <!--SR:!2027-07-12,676,310!fsrs,2029-07-22T00:00:00.000Z,1125,1124.52122551,3.98153807,2,10,0,0,2026-06-23T00:00:00.000Z!2028-03-28,935,330-->

Additionally, this formula is {@{a special case of the _k_-th [forward difference](finite%20difference.md) of the [monomial](monomial.md) $x^{n}$ evaluated at _x_ = 0}@}: {@{$$\Delta ^{k}x^{n}=\sum _{j=0}^{k}(-1)^{k-j}{k \choose j}(x+j)^{n}.$$}@} Because {@{the [Bernoulli polynomials](Bernoulli%20polynomials.md) may be written in terms of these forward differences}@}, one {@{immediately obtains a relation in the [Bernoulli numbers](Bernoulli%20number.md)}@}: {@{$$B_{m}(0) = \sum_{k = 0}^m \frac {(-1)^k} {k + 1} \left.\left(\Delta^k x^m\right)\right|_{x = 0} = \sum _{k=0}^{m}{\frac {(-1)^{k}k!}{k+1} }\left\{ {m \atop k}\right\}.$$}@} <!--SR:!2027-11-24,710,270!2029-03-18,1088,270!fsrs,2030-05-14T00:00:00.000Z,1424,1424.1121793,1.98030797,2,10,0,0,2026-06-20T00:00:00.000Z!fsrs,2032-08-21T00:00:00.000Z,2088,2087.94824281,1,2,10,0,0,2026-12-03T00:00:00.000Z!2027-02-15,389,210-->

The evaluation of {@{incomplete exponential [Bell polynomial](Bell%20polynomials.md) _B_<sub>_n_,_k_</sub>(_x_<sub>1</sub>,_x_<sub>2</sub>,...) on the sequence of ones}@} equals {@{a Stirling number of the second kind: $$\left\{ {n \atop k}\right\}=B_{n,k}(1,1,\dots ,1) \,.$$}@} <!--SR:!2028-02-10,900,330!2027-10-21,688,270-->

Another explicit formula given in {@{the _NIST Handbook of Mathematical Functions_}@} is {@{$$\left\{ {n \atop k}\right\}=\sum _{\begin{array}{c}c_{1}+\ldots +c_{k}=n-k\\c_{1},\ldots ,\ c_{k}\ \geq \ 0\end{array} }1^{c_{1} }2^{c_{2} }\cdots k^{c_{k} } \,.$$}@} <!--SR:!2029-11-26,1445,350!fsrs,2029-08-19T00:00:00.000Z,1011,1010.96780424,4.98215312,2,9,0,0,2026-11-12T00:00:00.000Z-->

### parity

{@{The [parity](parity%20(mathematics).md) of a Stirling number of the second kind}@} is {@{same as the parity of a related [binomial coefficient](binomial%20coefficient.md)}@}: <p> {@{$\left\{ {n \atop k}\right\}\equiv {\binom {z}{w} }\ {\pmod {2} },$ where $z=n-\left\lceil \displaystyle {\frac {k+1}{2} }\right\rceil ,\ w=\left\lfloor \displaystyle {\frac {k-1}{2} }\right\rfloor .$}@} This relation is specified by {@{mapping _n_ and _k_ coordinates onto the [Sierpiński triangle](Sierpiński%20triangle.md)}@}. <!--SR:!2027-10-13,820,330!2030-07-15,1544,330!2028-08-03,823,250!2027-10-12,819,330-->

More directly, let {@{two sets contain positions of 1's in binary representations of results of respective expressions}@}: {@{$${\begin{aligned}\mathbb {A} :\ \sum _{i\in \mathbb {A} }2^{i}&=n-k,\\\mathbb {B} :\ \sum _{j\in \mathbb {B} }2^{j}&=\left\lfloor {\dfrac {k-1}{2} }\right\rfloor .\\\end{aligned} }$$}@} One can {@{mimic a [bitwise AND](bitwise%20operation.md#AND) operation by intersecting these two sets: $${\begin{Bmatrix}n\\k\end{Bmatrix} }\,{\bmod {\,} }2={\begin{cases}0,&\mathbb {A} \cap \mathbb {B} \neq \emptyset ;\\1,&\mathbb {A} \cap \mathbb {B} =\emptyset ;\end{cases} }$$}@} to {@{obtain the parity of a Stirling number of the second kind in [_O_(1)](big%20O%20notation.md) time}@}. In {@{[pseudocode](pseudocode.md): $${\begin{Bmatrix}n\\k\end{Bmatrix} }\,{\bmod {\,} }2:=\left[\left(\left(n-k\right)\ \And \ \left(\left(k-1\right)\,\mathrm {div} \,2\right)\right)=0\right];$$}@} where {@{$\left[b\right]$ is the [Iverson bracket](Iverson%20bracket.md)}@}. <!--SR:!2028-08-05,913,290!2027-12-28,715,270!2028-05-10,970,330!2027-05-26,643,310!2028-06-04,791,250!2027-10-06,815,330-->

{@{The parity of a central Stirling number of the second kind $\textstyle \left\{ {2n \atop n}\right\}$ is odd}@} if and only if {@{$n$ is a [fibbinary number](fibbinary%20number.md), a number whose [binary representation](binary%20number.md) has no two consecutive 1s}@}.<sup>[\[11\]](#^ref-11)</sup> <!--SR:!fsrs,2029-04-09T00:00:00.000Z,981,981.4246032,3.98153807,2,9,0,0,2026-08-02T00:00:00.000Z!2029-08-21,1216,310-->

### generating functions

For {@{a fixed integer _n_}@}, {@{the [ordinary generating function](generating%20function.md#Ordinary%20generating%20function%20(OGF)) for Stirling numbers of the second kind $\left\{ {n \atop 0}\right\},\left\{ {n \atop 1}\right\},\ldots$}@} is {@{given by $$\sum _{k=0}^{n}\left\{ {n \atop k}\right\}x^{k}=T_{n}(x),$$}@} where {@{$T_{n}(x)$ are [Touchard polynomials](Touchard%20polynomials.md)}@}. If {@{one sums the Stirling numbers against the falling factorial instead}@}, one can show the following identities, among others: {@{$$\sum _{k=0}^{n}\left\{ {n \atop k}\right\}(x)_{k}=x^{n}$$ and $$\sum _{k=0}^n\left\{ {n+1 \atop k + 1}\right\}(x)_k=(x + 1)^{n},$$}@} which has special case {@{$$\sum _{k=0}^{n}\left\{ {n \atop k}\right\}(n)_{k}=n^{n}.$$}@} <!--SR:!2029-11-20,1440,350!2029-06-17,1317,350!2028-01-17,898,330!fsrs,2032-08-23T00:00:00.000Z,2091,2091.21832107,1,2,10,0,0,2026-12-02T00:00:00.000Z!fsrs,2032-09-13T00:00:00.000Z,2104,2104.29195335,1,2,10,0,0,2026-12-10T00:00:00.000Z!fsrs,2029-08-28T00:00:00.000Z,1138,1138.16214853,3.98153807,2,10,0,0,2026-07-17T00:00:00.000Z!2028-01-11,729,270-->

For {@{a fixed integer _k_}@}, {@{the Stirling numbers of the second kind}@} have {@{rational ordinary generating function $$\sum _{n=k}^{\infty }\left\{ {n \atop k}\right\}x^{n-k}=\prod _{r=1}^{k}{\frac {1}{1-rx} }={\frac {1}{x^{k+1}(1/x)_{k+1} } }$$}@} and have {@{an [exponential generating function](generating%20function.md#Exponential%20generating%20function%20(EGF)) given by $$\sum _{n=k}^{\infty }\left\{ {n \atop k}\right\}{\frac {x^{n} }{n!} }={\frac {(e^{x}-1)^{k} }{k!} }.$$}@} <!--SR:!2028-01-31,910,330!2030-10-02,1586,310!fsrs,2029-04-18T00:00:00.000Z,983,983.45909178,4.98215312,2,9,0,0,2026-08-09T00:00:00.000Z!2027-11-25,709,270-->

{@{A mixed bivariate generating function for the Stirling numbers of the second kind}@} is {@{$$\sum _{k=0}^{\infty }\sum _{n=k}^{\infty }\left\{ {n \atop k}\right\}{\frac {x^{n} }{n!} }y^{k} = \sum_{k = 0}^\infty \frac {\left(y\left(e^x - 1 \right)\right)^k} {k!} =e^{y(e^{x}-1)}.$$}@} <!--SR:!2027-11-28,711,270!2028-05-18,780,250-->

### lower and upper bounds

If {@{$n\geq 2$ (annotation: notice if $n < 2$ then the latter condition is unsatisfiable) and $1\leq k\leq n-1$}@}, then {@{$${\frac {1}{2} }(k^{2}+k+2)k^{n-k-1}-1\leq \left\{ {n \atop k}\right\}\leq {\frac {1}{2} }{n \choose k}k^{n-k}$$}@} <sup>[\[12\]](#^ref-12)</sup> <!--SR:!2030-02-03,1422,310!fsrs,2027-03-20T00:00:00.000Z,112,112.16371122,9.95572941,2,9,0,0,2026-11-28T00:00:00.000Z-->

### asymptotic approximation

For {@{fixed value of $k$}@}, the asymptotic value of the Stirling numbers of the second kind as $n\rightarrow \infty$ is {@{given by $$\left\{ {n \atop k}\right\}{\underset {n\to \infty }{\sim } }{\frac {k^{n} }{k!} }.$$}@} <!--SR:!fsrs,2032-04-13T00:00:00.000Z,2006,2005.97264327,1,2,10,0,0,2026-10-16T00:00:00.000Z!fsrs,2027-09-04T00:00:00.000Z,337,336.73113538,7.98399827,2,8,0,0,2026-10-02T00:00:00.000Z-->

If {@{$n=o({\sqrt {k} })$ (where _o_ denotes the [little o notation](big%20O%20notation.md#little-o%20notation))}@} then {@{$$\left\{ {n+k \atop k}\right\}{\underset {k\to \infty }{\sim } }{\frac {k^{2n} }{2^{n}n!} }.$$}@}<sup>[\[13\]](#^ref-13)</sup> <!--SR:!2027-12-01,688,270!fsrs,2027-12-25T00:00:00.000Z,477,477.1247249,4.98215312,2,8,0,0,2026-09-04T00:00:00.000Z-->

{@{A uniformly valid approximation}@} also exists: for {@{all _k_ such that 1 < _k_ < _n_}@}, one has $$\left\{ {n \atop k}\right\}\sim {\sqrt {\frac {v-1}{v(1-G)} } }\left({\frac {v-1}{v-G} }\right)^{n-k}{\frac {k^{n} }{n^{k} } }e^{k(1-G)}\left({n \atop k}\right),$$ where {@{$v=n/k$, and $G\in (0,1)$ is the unique solution to $G=ve^{G-v}$}@}.<sup>[\[14\]](#^ref-14)</sup> Relative error is {@{bounded by about $0.066/n$}@}. <!--SR:!2027-10-02,812,330!2029-09-13,1385,350!2027-07-29,527,250!fsrs,2030-07-22T00:00:00.000Z,1445,1445.30437131,2.98092302,2,10,0,0,2026-08-07T00:00:00.000Z-->

### unimodality

For {@{fixed $n$}@}, $\left\{ {n \atop k}\right\}$ is {@{unimodal, that is, the sequence increases and then decreases}@}. The maximum is {@{attained for at most two consecutive values of _k_}@}. That is, there is {@{an integer $k_{n}$ such that $$\left\{ {n \atop 1}\right\}<\left\{ {n \atop 2}\right\}<\cdots <\left\{ {n \atop k_{n} }\right\}\geq \left\{ {n \atop k_{n}+1}\right\}>\cdots >\left\{ {n \atop n}\right\}.$$}@} Looking at the table of values above, {@{the first few values for $k_{n}$}@} are {@{$0,1,1,2,2,3,3,4,4,4,5,\ldots$}@} <!--SR:!2029-09-06,1381,350!2028-05-04,965,330!2029-10-10,1406,350!2028-01-19,886,330!2028-04-18,952,330!fsrs,2030-06-09T00:00:00.000Z,1349,1348.62299509,3.98153807,2,10,0,0,2026-09-29T00:00:00.000Z-->

When {@{$n$ is large}@}, {@{$$k_{n}{\underset {n\to \infty }{\sim } }{\frac {n}{\log n} },$$}@} and {@{the maximum value of the Stirling number}@} can be {@{approximated with $$\log \left\{ {n \atop k_{n} }\right\}=n\log n-n\log \log n-n+O(n\log \log n/\log n).$$}@} <sup>[\[12\]](#^ref-12)</sup> <!--SR:!2028-03-04,918,330!2028-04-01,737,270!fsrs,2032-08-31T00:00:00.000Z,2094,2094.48771386,1,2,10,0,0,2026-12-07T00:00:00.000Z!2026-12-27,449,230-->

## applications

### moments of the Poisson distribution

If _X_ is {@{a [random variable](random%20variable.md) with a [Poisson distribution](Poisson%20distribution.md) with [expected value](expected%20value.md) λ}@}, then {@{its _n_-th [moment](moment%20(mathematics).md) is $$E(X^{n})=\sum _{k=0}^{n}\left\{ {n \atop k}\right\}\lambda ^{k}.$$}@} In particular, {@{the _n_-th moment of the Poisson distribution with expected value 1}@} is {@{precisely the number of [partitions of a set](partition%20of%20a%20set.md) of size _n_}@}, i.e., it is {@{the _n_-th [Bell number](Bell%20number.md) (this fact is [Dobiński's formula](Dobiński's%20formula.md))}@}. <!--SR:!fsrs,2032-07-18T00:00:00.000Z,2062,2061.762926,1,2,10,0,0,2026-11-25T00:00:00.000Z!2027-05-23,483,270!2027-04-07,635,290!2030-03-30,1465,310!2027-06-01,383,376-->

### moments of fixed points of random permutations

Let the random variable _X_ be {@{the number of fixed points of a [uniformly distributed](discrete%20uniform%20distribution.md) [random permutation](random%20permutation.md) of a finite set of size _m_}@}. {@{Then the _n_-th moment of _X_}@} is {@{$$E(X^{n})=\sum _{k=0}^{m}\left\{ {n \atop k}\right\}.$$}@} <p> __Note:__ {@{The upper bound of summation is _m_, not _n_.}@} <p> In other words, {@{the _n_-th moment of this [probability distribution](probability%20distribution.md)}@} is {@{the number of partitions of a set of size _n_ into no more than _m_ parts}@}. This is proved in {@{the article on [random permutation statistics](random%20permutation%20statistics.md#moments%20of%20fixed%20points)}@}, although the notation is a bit different. <!--SR:!2027-11-20,707,270!fsrs,2029-02-20T00:00:00.000Z,951,950.84287419,3.98153807,2,9,0,0,2026-07-15T00:00:00.000Z!2028-02-16,905,330!fsrs,2031-05-13T00:00:00.000Z,1641,1641.37982727,2.98092302,2,10,0,0,2026-11-14T00:00:00.000Z!fsrs,2030-09-27T00:00:00.000Z,1373,1373.3502102,1,2,9,0,0,2026-12-24T00:00:00.000Z!2027-03-21,332,376!2027-10-17,520,396-->

### rhyming schemes

{@{The Stirling numbers of the second kind}@} can represent {@{the total number of [rhyme schemes](rhyme%20scheme.md) for a poem of _n_ lines}@}. {@{$S(n,k)$}@} gives {@{the number of possible rhyming schemes for _n_ lines using _k_ unique rhyming syllables}@}. As an example, for {@{a poem of 3 lines}@}, there is {@{1 rhyme scheme using just one rhyme (aaa)}@}, {@{3 rhyme schemes using two rhymes (aab, aba, abb)}@}, and {@{1 rhyme scheme using three rhymes (abc)}@}. <!--SR:!2029-09-21,1390,350!2028-03-22,931,330!2029-10-24,1418,350!2027-08-18,704,310!2029-11-20,1439,350!2029-09-19,1390,350!2027-06-14,434,392!2027-06-19,438,392-->

## variants

### _r_-Stirling numbers of the second kind

{@{The _r_-Stirling number of the second kind $\left\{ {n \atop k}\right\}_{r}$}@} counts {@{the number of partitions of a set of _n_ objects into _k_ non-empty disjoint subsets, such that the first _r_ elements are in distinct subsets}@}.<sup>[\[15\]](#^ref-15)</sup> These numbers {@{satisfy the recurrence relation $$\left\{ {n \atop k}\right\}_{r}=k\left\{ {n-1 \atop k}\right\}_{r}+\left\{ {n-1 \atop k-1}\right\}_{r}$$}@} Some combinatorial identities and a connection between these numbers and context-free grammars can be found in <sup>[\[16\]](#^ref-16)</sup>. <!--SR:!fsrs,2030-06-14T00:00:00.000Z,1393,1392.86581538,2.98092302,2,10,0,0,2026-08-21T00:00:00.000Z!fsrs,2032-07-13T00:00:00.000Z,2058,2058.48677071,1,2,10,0,0,2026-11-24T00:00:00.000Z!fsrs,2032-06-12T00:00:00.000Z,2036,2035.53383738,1,2,10,0,0,2026-11-15T00:00:00.000Z-->

### associated Stirling numbers of the second kind

{@{An _r_-associated Stirling number of the second kind}@} is {@{the number of ways to partition a set of _n_ objects into _k_ subsets, with each subset containing at least _r_ elements}@}.<sup>[\[17\]](#^ref-17)</sup> It is denoted by {@{$S_{r}(n,k)$}@} and obeys {@{the recurrence relation $$S_{r}(n+1,k)=k\ S_{r}(n,k)+{\binom {n}{r-1} }S_{r}(n-r+1,k-1)$$}@} (annotation: The first term {@{counts the number of ways to add an element to an existing partition, while the second term counts the number of ways to create a new partition with _r_ − 1 elements and the new element}@}.) <!--SR:!2027-10-12,687,290!2028-05-09,769,270!2028-09-22,1020,330!2028-04-28,767,250!fsrs,2032-08-27T00:00:00.000Z,2091,2091.21832107,1,2,10,0,0,2026-12-06T00:00:00.000Z-->

{@{The 2-associated numbers}@} (sequence {@{[A008299](https://oeis.org/A008299)}@} in the [OEIS](On-Line%20Encyclopedia%20of%20Integer%20Sequences.md)) appear elsewhere as {@{"Ward numbers" and as the magnitudes of the coefficients of [Mahler polynomials](Mahler%20polynomial.md)}@}. <!--SR:!fsrs,2032-11-04T00:00:00.000Z,2142,2142.1257573,1,2,10,0,0,2026-12-24T00:00:00.000Z!fsrs,2030-06-26T00:00:00.000Z,1402,1401.62225581,2.98092302,2,10,0,0,2026-08-24T00:00:00.000Z!fsrs,2031-01-03T00:00:00.000Z,1486,1485.92759404,2.98092302,2,10,0,0,2026-12-09T00:00:00.000Z-->

### reduced Stirling numbers of the second kind

Denote {@{the _n_ objects to partition}@} by {@{the integers 1, 2, ..., _n_}@}. Define {@{the reduced Stirling numbers of the second kind}@}, denoted {@{$S^{d}(n,k)$}@}, to be {@{the number of ways to partition the integers 1, 2, ..., _n_ into _k_ nonempty subsets}@} such that {@{all elements in each subset have pairwise distance at least _d_}@}. That is, for {@{any integers _i_ and _j_ in a given subset}@}, it is {@{required that $|i-j|\geq d$}@}. It has been shown that these numbers {@{satisfy $$S^{d}(n,k)=S(n-d+1,k-d+1),n\geq k\geq d$$ \(hence the name "reduced"\)}@}.<sup>[\[18\]](#^ref-18)</sup> \(annotation: This can be proved by {@{proving bases cases}@} and their connections to {@{the familiar Stirling numbers numbers of the second kind}@}, {@{derive a recurrence relation}@} \(simpler than you think, if you consider {@{adding a last element _n_}@}\), and then {@{prove by induction}@}.\) Observe \(both by {@{definition and by the reduction formula}@}\), that {@{$S^{1}(n,k)=S(n,k)$, the familiar Stirling numbers of the second kind}@}. <!--SR:!2029-10-30,1422,350!2029-09-13,1383,350!2029-11-23,1442,350!2027-09-23,804,330!2029-10-28,1421,350!2029-06-01,1135,270!2027-03-25,437,310!2029-08-16,1365,350!fsrs,2029-07-16T00:00:00.000Z,1080,1079.64611261,1,2,9,0,0,2026-08-01T00:00:00.000Z!2027-03-02,414,383!2027-01-12,387,383!2027-01-13,388,383!2027-03-10,422,383!2027-04-08,451,383!2027-03-12,424,383!2027-04-18,461,383-->

## see also

- [Stirling number](Stirling%20number.md)
- [Stirling numbers of the first kind](Stirling%20numbers%20of%20the%20first%20kind.md)
- [Bell number](Bell%20number.md) – ::@:: the number of partitions of a set with _n_ members <!--SR:!2029-11-25,1444,350!2029-10-09,1405,350-->
- [Stirling polynomials](Stirling%20polynomials.md)
- [twelvefold way](twelvefold%20way.md)
- learning materials related to [partition related number triangles](https://en.wikiversity.org/wiki/partition_related_number_triangles) at Wikiversity

## references

This text incorporates [content](https://en.wikipedia.org/wiki/Stirling_numbers_of_the_second_kind) from [Wikipedia](Wikipedia.md) available under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license.

1. Ronald L. Graham, Donald E. Knuth, Oren Patashnik (1988) _[Concrete Mathematics](Concrete%20Mathematics.md)_, Addison–Wesley, Reading MA. [ISBN](ISBN.md) [0-201-14236-8](https://en.wikipedia.org/wiki/Special:BookSources/0-201-14236-8), p. 244. <a id="^ref-1"></a>^ref-1
2. ["Stirling Numbers of the Second Kind, Theorem 3.4.1"](https://discrete.openmathbooks.org/more/mdm/sec_adv-stirling.html). <a id="^ref-2"></a>^ref-2
3. Confusingly, the notation that combinatorialists use for _falling_ factorials coincides with the notation used in [special functions](special%20functions.md) for _rising_ factorials; see [Pochhammer symbol](falling%20and%20rising%20factorials.md). <a id="^ref-3"></a>^ref-3
4. Transformation of Series by a Variant of Stirling's Numbers, Imanuel Marx, _The American Mathematical Monthly_ __69__, #6 (June–July 1962), pp. 530–532, [JSTOR](JSTOR.md) [2311194](https://www.jstor.org/stable/2311194). <a id="^ref-4"></a>^ref-4
5. Antonio Salmeri, Introduzione alla teoria dei coefficienti fattoriali, _Giornale di Matematiche di Battaglini __90__ (1962), pp. 44–54._ <a id="^ref-5"></a>^ref-5
6. [Knuth, D.E.](Donald%20Knuth.md) (1992), "Two notes on notation", _Amer. Math. Monthly_, __99__ (5): 403–422, [arXiv](ArXiv.md):[math/9205211](https://arxiv.org/abs/math/9205211), [Bibcode](bibcode.md):[1992math......5211K](https://ui.adsabs.harvard.edu/abs/1992math......5211K), [doi](digital%20object%20identifier.md):[10.2307/2325085](https://doi.org/10.2307%2F2325085), [JSTOR](JSTOR.md) [2325085](https://www.jstor.org/stable/2325085), [S2CID](Semantic%20Scholar.md#S2CID) [119584305](https://api.semanticscholar.org/CorpusID:119584305) <a id="^ref-6"></a>^ref-6
7. Donald E. Knuth, _Fundamental Algorithms_, Reading, Mass.: Addison–Wesley, 1968. <a id="^ref-7"></a>^ref-7
8. p. 66, Donald E. Knuth, _Fundamental Algorithms_, 3rd ed., Reading, Mass.: Addison–Wesley, 1997. <a id="^ref-8"></a>^ref-8
9. Jovan Karamata, Théorèmes sur la sommabilité exponentielle et d'autres sommabilités s'y rattachant, _Mathematica_ (Cluj) __9__ (1935), pp, 164–178. <a id="^ref-9"></a>^ref-9
10. Sprugnoli, Renzo (1994), ["Riordan arrays and combinatorial sums"](http://dml.cz/bitstream/handle/10338.dmlcz/143149/CommentatMathUnivCarolRetro_54-2013-1_2.pdf) (PDF), _Discrete Mathematics_, __132__ (1–3): 267–290, [doi](digital%20object%20identifier.md):[10.1016/0012-365X(92)00570-H](https://doi.org/10.1016%2F0012-365X%2892%2900570-H), [MR](Mathematical%20Reviews.md) [1297386](https://mathscinet.ams.org/mathscinet-getitem?mr=1297386) <a id="^ref-10"></a>^ref-10
11. Chan, O-Yeat; Manna, Dante (2010), ["Congruences for Stirling numbers of the second kind"](http://www.oyeat.com/papers/stirling_final.pdf) (PDF), _Gems in Experimental Mathematics_, Contemporary Mathematics, vol. 517, Providence, Rhode Island: American Mathematical Society, pp. 97–111, [doi](digital%20object%20identifier.md):[10.1090/conm/517/10135](https://doi.org/10.1090%2Fconm%2F517%2F10135), [MR](Mathematical%20Reviews.md) [2731094](https://mathscinet.ams.org/mathscinet-getitem?mr=2731094) <a id="^ref-11"></a>^ref-11
12. Rennie, B.C.; Dobson, A.J. (1969). ["On stirling numbers of the second kind"](https://doi.org/10.1016%2FS0021-9800%2869%2980045-1). _[Journal of Combinatorial Theory](Journal%20of%20Combinatorial%20Theory.md)_. __7__ (2): 116–121. [doi](digital%20object%20identifier.md):[10.1016/S0021-9800(69)80045-1](https://doi.org/10.1016%2FS0021-9800%2869%2980045-1). [ISSN](ISSN.md) [0021-9800](https://search.worldcat.org/issn/0021-9800). <a id="^ref-12"></a>^ref-12
13. [L. C. Hsu](Leetsch%20C.%20Hsu.md), Note on an Asymptotic Expansion of the nth Difference of Zero, AMS Vol.19 NO.2 1948, pp. 273--277 <a id="^ref-13"></a>^ref-13
14. N. M. Temme, Asymptotic Estimates of Stirling Numbers, STUDIES IN APPLIED MATHEMATICS 89:233-243 (1993), Elsevier Science Publishing. <a id="^ref-14"></a>^ref-14
15. Broder, A. (1984). The r-Stirling numbers. Discrete Mathematics 49, 241-259 <a id="^ref-15"></a>^ref-15
16. Triana, J. (2022). r-Stirling numbers of the second kind through context-free grammars. Journal of automata, languages and combinatorics 27(4), 323-333 <a id="^ref-16"></a>^ref-16
17. L. Comtet, _Advanced Combinatorics_, Reidel, 1974, p. 222. <a id="^ref-17"></a>^ref-17
18. A. Mohr and T.D. Porter, _[Applications of Chromatic Polynomials Involving Stirling Numbers](https://web.archive.org/web/20120217060743/http://www.austinmohr.com/work/files/stirling.pdf)_, Journal of Combinatorial Mathematics and Combinatorial Computing __70__ (2009), 57–64. Archived from [the original](http://www.austinmohr.com/work/files/stirling.pdf) on 2012-02-17. <a id="^ref-18"></a>^ref-18

- Boyadzhiev, Khristo (2012). "Close encounters with the Stirling numbers of the second kind". _Mathematics Magazine_. __85__ (4): 252–266. [arXiv](ArXiv.md):[1806.09468](https://arxiv.org/abs/1806.09468). [doi](digital%20object%20identifier.md):[10.4169/math.mag.85.4.252](https://doi.org/10.4169%2Fmath.mag.85.4.252). [S2CID](Semantic%20Scholar.md#S2CID) [115176876](https://api.semanticscholar.org/CorpusID:115176876)..
- ["Stirling numbers of the second kind"](https://planetmath.org/StirlingNumbersOfTheSecondKind). _[PlanetMath](PlanetMath.md)_..
- [Weisstein, Eric W.](Eric%20W.%20Weisstein.md) ["Stirling Number of the Second Kind"](https://mathworld.wolfram.com/StirlingNumberoftheSecondKind.html). _[MathWorld](MathWorld.md)_.
- [Calculator for Stirling Numbers of the Second Kind](http://austinmohr.com/home/?page_id=431)
- [Set Partitions: Stirling Numbers](http://dlmf.nist.gov/26.8#vii)
- Jack van der Elsen (2005). _Black and white transformations_. Maastricht. [ISBN](ISBN.md) [90-423-0263-1](https://en.wikipedia.org/wiki/Special:BookSources/90-423-0263-1).
