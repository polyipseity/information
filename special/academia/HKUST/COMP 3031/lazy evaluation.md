---
aliases:
  - COMP 3031 Scala lazy evaluation
  - COMP 3031 Scala lazy evaluations
  - COMP3031 Scala lazy evaluation
  - COMP3031 Scala lazy evaluations
  - HKUST COMP 3031 Scala lazy evaluation
  - HKUST COMP 3031 Scala lazy evaluations
  - HKUST COMP3031 Scala lazy evaluation
  - HKUST COMP3031 Scala lazy evaluations
  - Scala lazy evaluation
  - Scala lazy evaluations
tags:
  - flashcard/active/special/academia/HKUST/COMP_3031/lazy_evaluation
  - language/in/English
---

# Scala lazy evaluation

- HKUST COMP 3031

## motivation

In {@{many search problems}@} one only needs {@{a small fragment of a potentially huge or infinite space}@}.  {@{Lazy evaluation}@} enable {@{algorithms such as breadth-first search or prime generation}@} to generate {@{successors on demand}@} without {@{allocating the entire search tree}@}.  This leads to {@{substantial savings in both time and memory}@}, as illustrated by {@{the prime example below}@}: {@{only the first few numbers are inspected}@} until {@{the second prime is found}@}. <!--SR:!fsrs,2030-09-01T00:00:00.000Z,1371,1371.11609951,1,2,9,0,0,2026-11-30T00:00:00.000Z!2027-01-16,339,345!fsrs,2030-07-22T00:00:00.000Z,1338,1338.10218951,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2030-07-22T00:00:00.000Z,1338,1338.10218951,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2030-12-09T00:00:00.000Z,1446,1445.72871363,1,2,9,0,0,2026-12-24T00:00:00.000Z!2026-12-30,325,345!fsrs,2030-07-28T00:00:00.000Z,1343,1343.48217174,1,2,9,0,0,2026-11-23T00:00:00.000Z!fsrs,2030-09-03T00:00:00.000Z,1371,1371.11609951,1,2,9,0,0,2026-12-02T00:00:00.000Z!fsrs,2030-04-21T00:00:00.000Z,1267,1266.62765366,1,2,9,0,0,2026-11-01T00:00:00.000Z!2027-01-09,333,345-->

## lazy list

In Scala {@{a _lazy list_}@} ({@{`scala.collection.immutable.LazyList`}@}, formerly {@{`Stream`}@}) is {@{an immutable, potentially infinite sequence}@} whose elements are {@{evaluated only when they are required}@}. The concept was introduced to support {@{combinatorial search and other problems}@} where constructing {@{the entire collection would be wasteful or impossible}@}. <!--SR:!fsrs,2030-06-21T00:00:00.000Z,1316,1315.76672047,1,2,9,0,0,2026-11-13T00:00:00.000Z!fsrs,2030-03-15T00:00:00.000Z,1225,1225.46601476,1,2,9,0,0,2026-11-06T00:00:00.000Z!2027-01-05,330,345!fsrs,2030-05-12T00:00:00.000Z,1284,1283.98912067,1,2,9,0,0,2026-11-05T00:00:00.000Z!fsrs,2030-06-01T00:00:00.000Z,1300,1299.89180509,1,2,9,0,0,2026-11-09T00:00:00.000Z!fsrs,2030-07-24T00:00:00.000Z,1340,1339.52785678,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2030-08-07T00:00:00.000Z,1351,1351.38586304,1,2,9,0,0,2026-11-25T00:00:00.000Z-->

### lazy list properties

{@{A lazy list}@} behaves like {@{a normal Scala `Seq`}@} with respect to {@{most operations}@}: {@{mapping, filtering, folding, etc.}@}  However, {@{all of these operations}@} are {@{_lazy_}@} – they produce {@{new lazy lists whose tails are computed only on demand}@}.  Because {@{the tail is not evaluated}@} until {@{it is accessed}@} (via {@{`head`, `tail`, or an operation that forces evaluation}@}), a lazy list can represent {@{infinite sequences}@} such as {@{the natural numbers or prime numbers}@} without ever allocating {@{more than the required portion of the sequence}@}. <!--SR:!2027-01-08,332,345!fsrs,2030-08-28T00:00:00.000Z,1367,1367.17336032,1,2,9,0,0,2026-11-30T00:00:00.000Z!fsrs,2030-05-07T00:00:00.000Z,1280,1280.00907103,1,2,9,0,0,2026-11-04T00:00:00.000Z!fsrs,2030-10-23T00:00:00.000Z,1410,1410.45608937,1,2,9,0,0,2026-12-13T00:00:00.000Z!2026-12-29,325,345!2027-01-17,339,345!2027-01-09,333,345!2026-12-29,325,345!fsrs,2030-03-03T00:00:00.000Z,1228,1228.10386024,1,2,9,0,0,2026-10-22T00:00:00.000Z!fsrs,2030-03-30T00:00:00.000Z,1237,1236.83645167,1,2,9,0,0,2026-11-09T00:00:00.000Z!fsrs,2030-09-07T00:00:00.000Z,1375,1375.05727587,1,2,9,0,0,2026-12-02T00:00:00.000Z!fsrs,2030-05-07T00:00:00.000Z,1280,1280.00907103,1,2,9,0,0,2026-11-04T00:00:00.000Z!fsrs,2030-05-02T00:00:00.000Z,1276,1276.02718127,1,2,9,0,0,2026-11-03T00:00:00.000Z-->

{@{A lazy list}@} is defined by {@{two core fields}@}: {@{`LazyList.head` and `LazyList.tail`}@}. <!--SR:!2027-01-07,331,345!fsrs,2030-05-22T00:00:00.000Z,1292,1291.94404398,1,2,9,0,0,2026-11-07T00:00:00.000Z!fsrs,2030-07-24T00:00:00.000Z,1340,1339.52785678,1,2,9,0,0,2026-11-22T00:00:00.000Z-->

- `LazyList.head` ::@:: The first element, which may be computed lazily. <!--SR:!fsrs,2030-08-29T00:00:00.000Z,1367,1367.17336032,1,2,9,0,0,2026-12-01T00:00:00.000Z!fsrs,2030-11-03T00:00:00.000Z,1418,1418.305204,1,2,9,0,0,2026-12-16T00:00:00.000Z-->
- `LazyList.tail` ::@:: A _by-name_ parameter that represents the rest of the list; it is evaluated only when needed and its result is memoised so that subsequent accesses reuse the same value. <!--SR:!fsrs,2030-03-28T00:00:00.000Z,1248,1248.10391817,1,2,9,0,0,2026-10-27T00:00:00.000Z!fsrs,2030-09-06T00:00:00.000Z,1375,1375.05727587,1,2,9,0,0,2026-12-01T00:00:00.000Z-->

{@{The standard implementation}@} in Scala keeps {@{a lazy `state` field}@} that holds either {@{an empty state or a cons cell with head and tail}@}.  {@{This state}@} is computed {@{on first access, cached, and never recomputed}@}. <!--SR:!fsrs,2030-12-06T00:00:00.000Z,1443,1442.88748209,1,2,9,0,0,2026-12-24T00:00:00.000Z!2027-01-08,332,345!2026-12-29,325,345!2027-01-03,328,345!fsrs,2030-10-19T00:00:00.000Z,1407,1406.52923463,1,2,9,0,0,2026-12-12T00:00:00.000Z-->

### lazy list construction

{@{Lazy lists}@} can be {@{built explicitly}@} using {@{`LazyList.cons`}@}, in which {@{both parameters are by-name \(lazy\)}@}: <!--SR:!2026-12-30,325,345!2027-01-19,341,345!fsrs,2030-09-13T00:00:00.000Z,1379,1378.99689662,1,2,9,0,0,2026-12-04T00:00:00.000Z!2026-12-29,325,345-->

> [!example] __`LazyList.cons`__
>
> {@{Lazy lists}@} can be {@{built explicitly}@} using {@{`LazyList.cons`}@}, in which {@{both parameters are by-name \(lazy\)}@}:
>
> ```Scala
> val xs = LazyList.cons(1, LazyList.cons(2, LazyList.empty))
> ```
<!--SR:!fsrs,2030-10-19T00:00:00.000Z,1407,1406.52923463,1,2,9,0,0,2026-12-12T00:00:00.000Z!fsrs,2030-12-03T00:00:00.000Z,1440,1440.03430107,1,2,9,0,0,2026-12-24T00:00:00.000Z!2027-01-12,335,345!fsrs,2030-07-01T00:00:00.000Z,1324,1323.69389251,1,2,9,0,0,2026-11-15T00:00:00.000Z-->

or {@{more conveniently}@} via {@{the factory syntax}@}, in which {@{parameters are by-value \(eager\)}@}: <!--SR:!fsrs,2029-12-17T00:00:00.000Z,1165,1164.5679841,1,2,9,0,0,2026-10-09T00:00:00.000Z!fsrs,2030-07-09T00:00:00.000Z,1328,1327.65494695,1,2,9,0,0,2026-11-19T00:00:00.000Z!2026-12-29,325,345-->

> [!example] __`LazyList.apply`__
>
> or {@{more conveniently}@} via {@{the factory syntax}@}, in which {@{parameters are by-value \(eager\)}@}:
>
> ```Scala
> val ys = LazyList(1, 2, 3)
> ```
<!--SR:!fsrs,2030-02-26T00:00:00.000Z,1224,1224.09821834,1,2,9,0,0,2026-10-21T00:00:00.000Z!fsrs,2030-05-12T00:00:00.000Z,1284,1283.98912067,1,2,9,0,0,2026-11-05T00:00:00.000Z!2027-01-16,339,345-->

{@{The operator corresponding to `::` for `LazyList`}@} is {@{the `#::` operator}@}, which prepends {@{a head element to a tail}@} that is {@{itself a lazy list}@}: <!--SR:!fsrs,2030-08-27T00:00:00.000Z,1367,1367.17336032,1,2,9,0,0,2026-11-29T00:00:00.000Z!fsrs,2030-11-13T00:00:00.000Z,1426,1426.14815829,1,2,9,0,0,2026-12-18T00:00:00.000Z!2027-01-09,333,345!fsrs,2030-04-12T00:00:00.000Z,1260,1260.08188809,1,2,9,0,0,2026-10-30T00:00:00.000Z-->

> [!example] __`#::`__
>
> {@{The operator corresponding to `::` for `LazyList`}@} is {@{the `#::` operator}@}, which prepends {@{a head element to a tail}@} that is {@{itself a lazy list}@}:
>
> ```Scala
> val xs1 = ??? #:: LazyList.empty          // a single-element list (head unspecified)
> val xs2 = 1 #:: (??? : LazyList[Int])     // head is 1, tail unspecified
> ```
<!--SR:!fsrs,2030-08-17T00:00:00.000Z,1359,1359.28283414,1,2,9,0,0,2026-11-27T00:00:00.000Z!fsrs,2030-04-13T00:00:00.000Z,1248,1248.19227538,1,2,9,0,0,2026-11-12T00:00:00.000Z!2027-01-15,338,345!fsrs,2030-04-07T00:00:00.000Z,1256,1256.09108905,1,2,9,0,0,2026-10-29T00:00:00.000Z-->

{@{The companion object}@} also offers {@{a range constructor}@} that is {@{lazy by default}@}: <!--SR:!fsrs,2030-10-25T00:00:00.000Z,1410,1410.45608937,1,2,9,0,0,2026-12-15T00:00:00.000Z!fsrs,2030-08-02T00:00:00.000Z,1347,1347.43487446,1,2,9,0,0,2026-11-24T00:00:00.000Z!fsrs,2030-04-21T00:00:00.000Z,1267,1266.62765366,1,2,9,0,0,2026-11-01T00:00:00.000Z-->

> [!example] __`LazyList.range`__
>
> {@{The companion object}@} also offers {@{a range constructor}@} that is {@{lazy by default}@}:
>
> ```Scala
> LazyList.range(1000, 10000)   // equivalent to (1000 until 10000).to(LazyList)
> ```
<!--SR:!fsrs,2030-11-14T00:00:00.000Z,1426,1426.14815829,1,2,9,0,0,2026-12-19T00:00:00.000Z!fsrs,2030-01-20T00:00:00.000Z,1191,1191.26470738,1,2,9,0,0,2026-10-17T00:00:00.000Z!fsrs,2030-10-29T00:00:00.000Z,1414,1414.38144845,1,2,9,0,0,2026-12-15T00:00:00.000Z-->

{@{A hand-rolled recursive function}@} illustrates {@{the laziness}@}: <!--SR:!fsrs,2030-12-04T00:00:00.000Z,1441,1441.46247952,1,2,9,0,0,2026-12-24T00:00:00.000Z!2026-12-30,325,345-->

> [!example] __lazy construction__
>
> {@{A hand-rolled recursive function}@} illustrates {@{the laziness}@}:
>
> ```Scala
> def lazyRange(lo: Int, hi: Int): LazyList[Int] =
>   if (lo >= hi) LazyList.empty
>   else LazyList.cons(lo, lazyRange(lo + 1, hi))  // the second argument is evaluated when needed
> def listRange(lo: Int, hi: Int): List[Int] =
>   if lo >= hi then Nil
>   else lo :: listRange(lo + 1, hi)
> ```
>
> Unlike {@{the similar `listRange`}@} that {@{returns a strict `List`}@}, {@{the recursive call in `lazyRange`}@} is wrapped {@{in a by-name parameter}@} and therefore {@{not evaluated}@} until {@{the tail of the resulting list is needed}@}. <!--SR:!2027-03-09,385,370!2027-03-15,389,370!2027-03-27,399,370!2027-03-16,389,370!2027-03-14,390,370!2027-03-26,398,370!2027-02-28,377,368!2027-02-26,375,368-->

### lazy list operations

{@{Most standard collection methods}@} are {@{available on lazy lists}@}.  For example, to find {@{the second prime number}@} between {@{1000 and 10&nbsp;000}@} one can write: <!--SR:!fsrs,2030-07-28T00:00:00.000Z,1343,1343.48217174,1,2,9,0,0,2026-11-23T00:00:00.000Z!fsrs,2030-06-21T00:00:00.000Z,1316,1315.76672047,1,2,9,0,0,2026-11-13T00:00:00.000Z!fsrs,2030-04-27T00:00:00.000Z,1272,1272.04354713,1,2,9,0,0,2026-11-02T00:00:00.000Z!2026-12-29,325,345-->

> [!example] __lazily finding prime numbers__
>
> {@{Most standard collection methods}@} are {@{available on lazy lists}@}.  For example, to find {@{the second prime number}@} between {@{1000 and 10&nbsp;000}@} one can write:
>
> ```Scala
> LazyList.range(1000, 10000).filter(isPrime)(1)
> ```
>
> Here {@{`filter`}@} is {@{lazily evaluated}@}; when {@{the second element is accessed}@}, it {@{filters until the second element is found}@}. <!--SR:!2027-04-05,407,370!2027-03-20,393,370!2027-04-10,411,370!2027-03-10,386,370!2027-03-15,391,370!2027-04-06,408,370!2027-03-08,383,368!2027-02-27,376,368-->

Here {@{`filter`}@} is {@{lazily evaluated}@}; when {@{the second element is accessed}@}, it {@{filters until the second element is found}@}. Because {@{only the necessary portion of the list}@} is evaluated, this code does not build {@{a full list of all primes in that interval}@}. <!--SR:!2027-03-09,386,370!2027-02-14,367,370!2027-04-02,405,370!2027-03-07,383,370!2027-03-13,388,370!2027-03-18,392,370-->

{@{Most `LazyList` operations}@} are implemented by mirroring {@{the corresponding `List` methods}@} but deferring {@{all recursive calls to the tail}@} so that they are {@{performed only when that part of the sequence is required}@}. For instance, {@{a strict `List.filter(p)`}@} builds {@{a new list in one pass}@}: it examines {@{every element}@} and appends {@{those satisfying `p`}@}, forcing {@{evaluation of the entire input list}@}. In contrast, {@{`LazyList.filter(p)`}@} constructs {@{a lazy cons cell}@} whose head is {@{the first matching element}@} and whose tail is {@{itself a lazily-filtered sublist}@}: <!--SR:!fsrs,2030-08-02T00:00:00.000Z,1347,1347.43487446,1,2,9,0,0,2026-11-24T00:00:00.000Z!2027-01-16,339,345!fsrs,2030-09-18T00:00:00.000Z,1383,1382.93485703,1,2,9,0,0,2026-12-05T00:00:00.000Z!fsrs,2030-08-17T00:00:00.000Z,1359,1359.28283414,1,2,9,0,0,2026-11-27T00:00:00.000Z!2026-12-30,325,345!2027-01-05,330,345!fsrs,2030-10-21T00:00:00.000Z,1407,1406.52923463,1,2,9,0,0,2026-12-14T00:00:00.000Z!2026-12-29,325,345!fsrs,2030-11-08T00:00:00.000Z,1422,1422.22747679,1,2,9,0,0,2026-12-17T00:00:00.000Z!fsrs,2030-06-01T00:00:00.000Z,1300,1299.89180509,1,2,9,0,0,2026-11-09T00:00:00.000Z!2027-01-05,330,345!2026-12-29,325,345!2027-01-03,328,345-->

> [!example] __`LazyList.filter`__
>
> For instance, {@{a strict `List.filter(p)`}@} builds {@{a new list in one pass}@}: it examines {@{every element}@} and appends {@{those satisfying `p`}@}, forcing {@{evaluation of the entire input list}@}. In contrast, {@{`LazyList.filter(p)`}@} constructs {@{a lazy cons cell}@} whose head is {@{the first matching element}@} and whose tail is {@{itself a lazily-filtered sublist}@}:
>
> ```Scala
> def filter(p: A => Boolean): LazyList[A] =
>   if (isEmpty) this
>   else if (p(head)) LazyList.cons(head, tail.filter(p))
>   else tail.filter(p)
> ```
>
> Because {@{the recursive call `tail.filter(p)`}@} is wrapped in {@{a by-name parameter and memoised}@}, only {@{as many elements as needed are examined}@}—e.g., retrieving {@{the first prime from a huge range}@} requires evaluating {@{just enough of the list to find that prime}@}, leaving {@{the rest unevaluated}@}. <!--SR:!2027-04-07,409,371!2027-03-11,387,371!2027-03-12,388,371!2027-03-29,401,371!2027-03-23,396,371!2027-04-12,413,371!2027-04-09,410,371!2027-04-06,408,371!2027-04-03,405,371!2027-03-30,402,371!2027-03-11,386,371!2027-04-08,409,371!2027-03-15,390,371!2027-04-01,404,371!2027-03-28,400,371-->

{@{A noteworthy exception}@} is {@{the cons operator `::`}@}.  When used with {@{a lazy list}@}, {@{`x :: xs`}@} always {@{produces a strict `List`, not a lazy one}@}. Scala provides {@{`#::` as an alternative}@} that {@{preserves laziness}@}: <!--SR:!2027-01-13,336,345!fsrs,2030-07-24T00:00:00.000Z,1340,1339.52785678,1,2,9,0,0,2026-11-22T00:00:00.000Z!2027-01-10,334,345!fsrs,2030-06-16T00:00:00.000Z,1312,1311.80058773,1,2,9,0,0,2026-11-12T00:00:00.000Z!2026-12-30,325,345!2027-01-20,342,345!fsrs,2030-09-24T00:00:00.000Z,1387,1386.87116332,1,2,9,0,0,2026-12-07T00:00:00.000Z-->

> [!example] __`#::` preserves laziness__
>
> Scala provides {@{`#::` as an alternative}@} that {@{preserves laziness}@}:
>
> ```Scala
> val lazyX = LazyList.cons(1, LazyList.empty)
> val lazyY = 2 #:: lazyX   // still a LazyList
> ```
<!--SR:!fsrs,2030-03-13T00:00:00.000Z,1236,1236.10950743,1,2,9,0,0,2026-10-24T00:00:00.000Z!fsrs,2030-05-12T00:00:00.000Z,1284,1283.98912067,1,2,9,0,0,2026-11-05T00:00:00.000Z-->

### lazy list implementation

{@{A `LazyList` implementation}@} the list is defined by {@{a trait that exposes three members}@}—{@{`isEmpty`, `head`, and `tail`}@}.  {@{The companion object}@} supplies {@{a constructor `cons(hd, tl)`}@} where {@{the tail argument is passed _by-name_ (`=> TailLazyList[T]`)}@}.  Because this parameter is {@{evaluated each time `tail` is accessed}@}, {@{repeated calls to `tail`}@} will {@{recompute the entire sublist from scratch}@}.  For instance: <!--SR:!2027-01-13,336,345!fsrs,2030-10-29T00:00:00.000Z,1414,1414.38144845,1,2,9,0,0,2026-12-15T00:00:00.000Z!fsrs,2030-07-01T00:00:00.000Z,1324,1323.69389251,1,2,9,0,0,2026-11-15T00:00:00.000Z!fsrs,2030-10-14T00:00:00.000Z,1403,1402.60076395,1,2,9,0,0,2026-12-11T00:00:00.000Z!fsrs,2030-08-24T00:00:00.000Z,1363,1363.22894066,1,2,9,0,0,2026-11-30T00:00:00.000Z!2027-01-14,337,345!2026-12-29,325,345!2027-01-05,330,345!2027-01-04,329,345-->

> [!example] __naive `LazyList` implementation__
>
> {@{A `LazyList` implementation}@} the list is defined by {@{a trait that exposes three members}@}—{@{`isEmpty`, `head`, and `tail`}@}.  {@{The companion object}@} supplies {@{a constructor `cons(hd, tl)`}@} where {@{the tail argument is passed _by-name_ (`=> TailLazyList[T]`)}@}.  Because this parameter is {@{evaluated each time `tail` is accessed}@}, {@{repeated calls to `tail`}@} will {@{recompute the entire sublist from scratch}@}.  For instance:
>
> ```Scala
> object TailLazyList {
>   def cons[T](hd: T, tl: => TailLazyList[T]) =
>     new TailLazyList[T] {          // tail is a by-name parameter
>       def isEmpty = false
>       def head   = hd
>       def tail   = tl              // recomputed on every access
>     }
>   val empty = ???                  // omitted
> }
> ```
<!--SR:!2027-01-10,334,345!fsrs,2030-08-07T00:00:00.000Z,1351,1351.38586304,1,2,9,0,0,2026-11-25T00:00:00.000Z!fsrs,2030-08-12T00:00:00.000Z,1355,1355.33514407,1,2,9,0,0,2026-11-26T00:00:00.000Z!fsrs,2030-10-11T00:00:00.000Z,1399,1398.67078452,1,2,9,0,0,2026-12-12T00:00:00.000Z!2027-01-04,329,345!fsrs,2030-05-02T00:00:00.000Z,1276,1276.02718127,1,2,9,0,0,2026-11-03T00:00:00.000Z!fsrs,2030-09-08T00:00:00.000Z,1375,1375.05727587,1,2,9,0,0,2026-12-03T00:00:00.000Z!fsrs,2030-03-28T00:00:00.000Z,1248,1248.10391817,1,2,9,0,0,2026-10-27T00:00:00.000Z!fsrs,2030-11-04T00:00:00.000Z,1418,1418.305204,1,2,9,0,0,2026-12-17T00:00:00.000Z-->

Using {@{this naive construction}@}, {@{`lazyRange(1, 10).take(3)`}@} would trigger {@{the creation of `tail` two times (or three times depending on the `take` implementation)}@}—once for {@{each element taken except for the first element}@}—leading to {@{unnecessary work and potential performance degradation if repeatedly called}@}. This issue is resolved by {@{memoising the first evaluation of the tail}@} so that {@{subsequent calls reuse the stored result}@}—{@{an optimisation justified in pure functional languages}@} where {@{expressions are deterministic}@}. This approach exemplifies {@{_lazy evaluation_}@} (as opposed to {@{plain _by-name_ evaluation}@}, which {@{recomputes on every call}@}, or {@{strict evaluation}@} used for {@{ordinary parameters and `val`s}@}). <!--SR:!fsrs,2030-09-06T00:00:00.000Z,1375,1375.05727587,1,2,9,0,0,2026-12-01T00:00:00.000Z!fsrs,2030-03-15T00:00:00.000Z,1225,1225.46601476,1,2,9,0,0,2026-11-06T00:00:00.000Z!fsrs,2030-09-23T00:00:00.000Z,1387,1386.87116332,1,2,9,0,0,2026-12-06T00:00:00.000Z!2026-12-29,325,345!2027-01-20,342,345!fsrs,2030-02-19T00:00:00.000Z,1206,1206.48213635,1,2,9,0,0,2026-11-01T00:00:00.000Z!fsrs,2030-07-14T00:00:00.000Z,1332,1331.61425176,1,2,9,0,0,2026-11-20T00:00:00.000Z!fsrs,2030-04-02T00:00:00.000Z,1252,1252.09840125,1,2,9,0,0,2026-10-28T00:00:00.000Z!fsrs,2030-06-11T00:00:00.000Z,1308,1307.83267627,1,2,9,0,0,2026-11-11T00:00:00.000Z!fsrs,2030-03-23T00:00:00.000Z,1244,1244.10763092,1,2,9,0,0,2026-10-26T00:00:00.000Z!fsrs,2030-04-12T00:00:00.000Z,1260,1260.08188809,1,2,9,0,0,2026-10-30T00:00:00.000Z!fsrs,2030-06-06T00:00:00.000Z,1304,1303.8631905,1,2,9,0,0,2026-11-10T00:00:00.000Z!fsrs,2030-07-04T00:00:00.000Z,1324,1323.69389251,1,2,9,0,0,2026-11-18T00:00:00.000Z!2027-01-11,334,345-->

{@{The above simplified `LazyList`}@} was {@{only lazy in its tail}@}, leaving {@{`head` and `isEmpty` strict}@}; {@{the production-grade implementation}@} fixes this by making {@{every part of the list lazily evaluated}@}.  It does so by storing {@{a single `state` field}@} that is {@{computed on first use}@}: <!--SR:!2027-03-18,392,371!2027-03-26,399,371!2027-04-08,409,371!2027-03-14,389,371!2027-04-04,406,371!2027-03-16,390,371!2027-03-17,391,371-->

> [!example] __`LazyList.state`__
>
> {@{The above simplified `LazyList`}@} was {@{only lazy in its tail}@}, leaving {@{`head` and `isEmpty` strict}@}; {@{the production-grade implementation}@} fixes this by making {@{every part of the list lazily evaluated}@}.  It does so by storing {@{a single `state` field}@} that is {@{computed on first use}@}:
>
> ```Scala
> class LazyList[+T](init: => State[T]) {
>   lazy val state: State[T] = init          // evaluated once, then cached
> }
> ```
>
> ... where {@{`State`}@} is {@{an enum of either `Empty` or `Cons(hd, tl)`}@}; {@{the latter's tail (`tl`)}@} is {@{a fully lazy `LazyList`}@}. <!--SR:!fsrs,2030-04-27T00:00:00.000Z,1272,1272.04354713,1,2,9,0,0,2026-11-02T00:00:00.000Z!fsrs,2030-08-12T00:00:00.000Z,1355,1355.33514407,1,2,9,0,0,2026-11-26T00:00:00.000Z!fsrs,2030-03-08T00:00:00.000Z,1232,1232.10755353,1,2,9,0,0,2026-10-23T00:00:00.000Z!2027-01-21,343,345!fsrs,2030-07-22T00:00:00.000Z,1338,1338.10218951,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2030-07-28T00:00:00.000Z,1343,1343.48217174,1,2,9,0,0,2026-11-23T00:00:00.000Z!2027-01-10,334,345!fsrs,2030-06-01T00:00:00.000Z,1300,1299.89180509,1,2,9,0,0,2026-11-09T00:00:00.000Z!fsrs,2030-04-07T00:00:00.000Z,1256,1256.09108905,1,2,9,0,0,2026-10-29T00:00:00.000Z!fsrs,2030-10-04T00:00:00.000Z,1395,1394.7391766,1,2,9,0,0,2026-12-09T00:00:00.000Z!2027-03-31,403,370-->

... where {@{`State`}@} is {@{an enum of either `Empty` or `Cons(hd, tl)`}@}; {@{the latter's tail (`tl`)}@} is {@{a fully lazy `LazyList`}@}. In {@{Scala 3's standard library}@} this pattern appears as {@{a private `lazyState` function}@} that yields {@{a `State[A]` object containing `head` and `tail`}@}; thus {@{the list's structure (whether it's empty or a cons cell)}@} is {@{computed lazily}@}, but {@{individual `head` elements themselves}@} are {@{not lazy}@}—only {@{the overall shape of the sequence}@} is {@{deferred}@}. <!--SR:!fsrs,2030-08-19T00:00:00.000Z,1359,1359.28283414,1,2,9,0,0,2026-11-29T00:00:00.000Z!fsrs,2030-04-07T00:00:00.000Z,1256,1256.09108905,1,2,9,0,0,2026-10-29T00:00:00.000Z!2027-01-14,337,345!fsrs,2029-12-07T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-10-07T00:00:00.000Z!fsrs,2030-06-01T00:00:00.000Z,1300,1299.89180509,1,2,9,0,0,2026-11-09T00:00:00.000Z!fsrs,2030-08-07T00:00:00.000Z,1351,1351.38586304,1,2,9,0,0,2026-11-25T00:00:00.000Z!fsrs,2028-08-08T00:00:00.000Z,692,692.47401324,2.49272837,2,9,0,0,2026-09-16T00:00:00.000Z!2027-01-04,329,345!fsrs,2030-10-29T00:00:00.000Z,1414,1414.38144845,1,2,9,0,0,2026-12-15T00:00:00.000Z!fsrs,2029-01-25T00:00:00.000Z,904,904.19353564,1,2,9,0,0,2026-08-05T00:00:00.000Z!fsrs,2030-10-19T00:00:00.000Z,1407,1406.52923463,1,2,9,0,0,2026-12-12T00:00:00.000Z!fsrs,2030-10-09T00:00:00.000Z,1399,1398.67078452,1,2,9,0,0,2026-12-10T00:00:00.000Z!2027-03-19,393,370-->

## lazy evaluation

Scala is {@{strict by default}@}. Compare to {@{Haskell}@}, which performs {@{lazy evaluation by default}@}. Scala offers {@{several mechanisms for deferring computation}@}: \(annotation: 2 items: {@{by-name parameters, `lazy val`}@}\) <!--SR:!fsrs,2030-05-12T00:00:00.000Z,1284,1283.98912067,1,2,9,0,0,2026-11-05T00:00:00.000Z!fsrs,2030-06-11T00:00:00.000Z,1308,1307.83267627,1,2,9,0,0,2026-11-11T00:00:00.000Z!fsrs,2030-06-01T00:00:00.000Z,1300,1299.89180509,1,2,9,0,0,2026-11-09T00:00:00.000Z!fsrs,2030-08-27T00:00:00.000Z,1367,1367.17336032,1,2,9,0,0,2026-11-29T00:00:00.000Z!2027-01-21,343,345-->

- __By-name parameters__ (`=> T`) ::@:: – used in `LazyList.cons` to delay evaluation of the tail. <!--SR:!fsrs,2030-04-21T00:00:00.000Z,1267,1266.62765366,1,2,9,0,0,2026-11-01T00:00:00.000Z!2027-01-08,332,345-->
- __`lazy val`__ ::@:: – a value that is evaluated at most once, on first use. <!--SR:!fsrs,2030-11-13T00:00:00.000Z,1426,1426.14815829,1,2,9,0,0,2026-12-18T00:00:00.000Z!fsrs,2030-10-24T00:00:00.000Z,1410,1410.45608937,1,2,9,0,0,2026-12-14T00:00:00.000Z-->

For {@{an example}@} of {@{`lazy val`}@}: <!--SR:!fsrs,2030-11-13T00:00:00.000Z,1426,1426.14815829,1,2,9,0,0,2026-12-18T00:00:00.000Z!fsrs,2030-10-23T00:00:00.000Z,1410,1410.45608937,1,2,9,0,0,2026-12-13T00:00:00.000Z-->

> [!example] __`lazy val`__
>
> For {@{an example}@} of {@{`lazy val`}@}:
>
> ```Scala
> val x = { println("x"); 1 }          // strict; prints immediately
> lazy val y = { println("y"); 2 }     // lazy; prints only when `y` is used
> def z() = { println("z"); 3 }        // function, evaluated each call
> ```
>
> When evaluating {@{an expression that mixes these constructs}@}, {@{the side-effects occur}@} in the order {@{the values are first required}@}. <!--SR:!2027-03-11,387,370!2027-04-14,415,370!2027-03-20,394,370!2027-03-06,382,368!2027-03-13,389,368-->

When evaluating {@{an expression that mixes `val`, `lazy val`, and `def`}@}, {@{the side-effects occur}@} in the order {@{the values are first required}@}. <!--SR:!2027-03-25,398,370!2027-03-19,392,370!2027-03-10,387,370-->

## infinite sequences

Because {@{the tail of a lazy list}@} is {@{lazily evaluated}@}, it can {@{represent sequences having infinite elements}@}: <!--SR:!fsrs,2030-02-19T00:00:00.000Z,1206,1206.48213635,1,2,9,0,0,2026-11-01T00:00:00.000Z!2027-01-17,339,345!fsrs,2030-07-24T00:00:00.000Z,1340,1339.52785678,1,2,9,0,0,2026-11-22T00:00:00.000Z-->

> [!example] __`LazyList` of all natural numbers__
>
> Because {@{the tail of a lazy list}@} is {@{lazily evaluated}@}, it can {@{represent sequences having infinite elements}@}:
>
> ```Scala
> def from(n: Int): LazyList[Int] = n #:: from(n + 1)
> val nats   = from(0)                    // all natural numbers
> ```
<!--SR:!fsrs,2030-08-02T00:00:00.000Z,1347,1347.43487446,1,2,9,0,0,2026-11-24T00:00:00.000Z!fsrs,2030-04-23T00:00:00.000Z,1256,1255.75476993,1,2,9,0,0,2026-11-14T00:00:00.000Z!fsrs,2030-06-01T00:00:00.000Z,1300,1299.89180509,1,2,9,0,0,2026-11-09T00:00:00.000Z-->

### infinite sequence operations

{@{Other infinite sequences}@} may be obtained by {@{mapping or filtering an infinite sequence}@}. For example, {@{the list of multiples of four}@} is expressed as: <!--SR:!fsrs,2030-08-22T00:00:00.000Z,1363,1363.22894066,1,2,9,0,0,2026-11-28T00:00:00.000Z!fsrs,2030-08-02T00:00:00.000Z,1347,1347.43487446,1,2,9,0,0,2026-11-24T00:00:00.000Z!2027-01-15,338,345-->

> [!example] __deriving infinite sequences__
>
> {@{Other infinite sequences}@} may be obtained by {@{mapping or filtering an infinite sequence}@}. For example, {@{the list of multiples of four}@} is expressed as:
>
> ```Scala
> nats.map(_ * 4)
> ```
>
> or
>
> ```Scala
> nats.filter(_ % 4 == 0)
> ```
>
> {@{Both approaches \(`nats.map`, `nats.filter`\)}@} generate {@{each multiple of 4 on demand}@}; however, {@{the `map` version}@} typically {@{produces values faster}@} because it {@{evaluates less elements and avoids the extra filtering step}@}. <!--SR:!2027-03-10,386,371!2027-04-09,410,371!2027-03-15,390,371!2027-03-14,389,371!2027-04-04,407,371!2027-03-17,391,371!2027-03-15,390,371!2027-03-22,395,371-->

{@{Many standard operations}@} {@{terminate only}@} when they {@{encounter a finite amount of data}@}. Evaluating {@{`nats.size` or `nats.toList`}@} requires {@{evaluating all elements}@}, which is {@{infinite}@}, so it {@{diverges–never terminates}@}. Compare to {@{`nats.drop(1).take(10).toList`}@}, which {@{converges, i.e. terminates, and returns `List(1, 2, ..., 10)`}@}. Therefore, only {@{operations that request a finite prefix of the list}@} {@{terminate}@}. <!--SR:!2026-12-30,325,345!fsrs,2030-09-07T00:00:00.000Z,1375,1375.05727587,1,2,9,0,0,2026-12-02T00:00:00.000Z!2026-12-30,325,345!fsrs,2030-09-28T00:00:00.000Z,1391,1390.80593416,1,2,9,0,0,2026-12-07T00:00:00.000Z!fsrs,2030-07-09T00:00:00.000Z,1328,1327.65494695,1,2,9,0,0,2026-11-19T00:00:00.000Z!fsrs,2030-05-17T00:00:00.000Z,1275,1274.63302429,1,2,9,0,0,2026-11-19T00:00:00.000Z!fsrs,2030-04-21T00:00:00.000Z,1267,1266.62765366,1,2,9,0,0,2026-11-01T00:00:00.000Z!2026-12-30,325,345!fsrs,2030-06-01T00:00:00.000Z,1300,1299.89180509,1,2,9,0,0,2026-11-09T00:00:00.000Z!fsrs,2030-06-21T00:00:00.000Z,1316,1315.76672047,1,2,9,0,0,2026-11-13T00:00:00.000Z!2027-01-15,338,345-->

### infinite sequence examples

{@{The classic algorithm for generating primes}@}, {@{sieve of Eratosthenes}@}, can be expressed {@{succinctly with lazy lists}@}: <!--SR:!fsrs,2030-06-01T00:00:00.000Z,1300,1299.89180509,1,2,9,0,0,2026-11-09T00:00:00.000Z!2027-01-06,330,345!fsrs,2030-07-28T00:00:00.000Z,1343,1343.48217174,1,2,9,0,0,2026-11-23T00:00:00.000Z-->

> [!example] __sieve of Eratosthenes__
>
> {@{The classic algorithm for generating primes}@}, {@{sieve of Eratosthenes}@}, can be expressed {@{succinctly with lazy lists}@}:
>
> ```Scala
> def sieve(s: LazyList[Int]): LazyList[Int] =
>   s.head #:: sieve(s.tail.filter(_ % s.head != 0))
>
> val primes = sieve(from(2))
> ```
>
> {@{`primes.take(N).toList`}@} yields {@{the first `N` prime numbers}@}. {@{Each step of the sieve}@} removes {@{multiples of the current head}@}, and because {@{the list is lazy}@}, only {@{as many sieves \(primes\) as needed}@} are {@{used to eliminate \(`.filter`\) composites}@}. <!--SR:!2027-03-09,384,370!2027-03-08,384,370!2027-03-10,385,370!2027-04-09,411,370!2027-03-21,395,370!2027-04-11,412,370!2027-04-05,407,370!2027-03-01,378,368!fsrs,2030-04-19T00:00:00.000Z,1268,1268.29497843,1,2,9,0,0,2026-10-29T00:00:00.000Z!2027-03-08,385,368-->

{@{Lazy lists}@} can also model {@{mathematical convergent sequences}@} without {@{explicit termination conditions}@}: <!--SR:!2026-12-29,325,345!fsrs,2030-08-12T00:00:00.000Z,1355,1355.33514407,1,2,9,0,0,2026-11-26T00:00:00.000Z!fsrs,2029-10-18T00:00:00.000Z,1119,1118.59914239,1,2,9,0,0,2026-09-25T00:00:00.000Z-->

> [!example] __lazy fixed iteration__
>
> {@{Lazy lists}@} can also model {@{mathematical convergent sequences}@} without {@{explicit termination conditions}@}:
>
> ```Scala
> def sqrtSeq(x: Double): LazyList[Double] = {
>   def improve(guess: Double) = (guess + x / guess) / 2
>   lazy val guesses: LazyList[Double] = 1 #:: guesses.map(improve)
>   guesses
> }
> ```
<!--SR:!2027-01-06,330,345!2026-12-30,325,345!fsrs,2030-04-04T00:00:00.000Z,1241,1240.62340626,1,2,9,0,0,2026-11-10T00:00:00.000Z-->

{@{A predicate}@} can then {@{filter for a sufficiently accurate approximation}@}: <!--SR:!2027-01-12,335,345!fsrs,2030-04-27T00:00:00.000Z,1272,1272.04354713,1,2,9,0,0,2026-11-02T00:00:00.000Z-->

> [!example] __lazy fixed iteration extraction__
>
> {@{A predicate}@} can then {@{filter for a sufficiently accurate approximation}@}:
>
> ```Scala
> def isGoodEnough(guess: Double, x: Double): Boolean =
>   ((guess * guess - x) / x).abs < 0.0001
>
> sqrtSeq(2).filter(isGoodEnough(_, 2))
> ```
>
> {@{The first square root approximation \(element\) that satisfies `isGoodEnough`}@} is {@{the desired square root}@}. <!--SR:!2027-04-08,410,370!2027-03-21,394,370!2027-03-31,402,368!2027-02-25,374,368-->

{@{A combinatorial search problem}@}, such as {@{filling glasses to a target volume}@}, can be encoded with {@{lazy lists of state transitions}@}: <!--SR:!fsrs,2030-04-12T00:00:00.000Z,1260,1260.08188809,1,2,9,0,0,2026-10-30T00:00:00.000Z!2027-01-21,343,345!2026-12-30,325,345-->

> [!example] __water pouring problem__
>
> {@{A combinatorial search problem}@}, such as {@{filling glasses to a target volume}@}, can be encoded with {@{lazy lists of state transitions}@}:
>
> ```Scala
> type Glass = Int
> type State = Vector[Int]
>
> enum Move:
>   case Empty(glass: Glass)
>   case Fill(glass: Glass)
>   case Pour(from: Glass, to: Glass)
>
> class Pouring(capacity: Vector[Int]):
>   extension(move: Move)
>     def change(prev: State): State =
>       move match
>         case Move.Empty(g) => prev.updated(g, 0)
>         case Move.Fill(g)  => prev.updated(g, capacity(g))
>         case Move.Pour(f, t) =>
>           val amount = math.min(prev(f), capacity(t) - prev(t))
>           prev.updated(f, prev(f) - amount).updated(t, prev(t) + amount)
>   // more ...
> ```
> <!--SR:!fsrs,2029-12-22T00:00:00.000Z,1168,1168.38706892,1,2,9,0,0,2026-10-11T00:00:00.000Z!fsrs,2030-08-23T00:00:00.000Z,1363,1363.22894066,1,2,9,0,0,2026-11-29T00:00:00.000Z!2027-01-07,331,345-->

Under {@{the class `Pouring`}@}, {@{all glasses and possible moves}@} are {@{generated}@}: <!--SR:!fsrs,2030-06-26T00:00:00.000Z,1320,1319.73118852,1,2,9,0,0,2026-11-14T00:00:00.000Z!fsrs,2030-06-01T00:00:00.000Z,1300,1299.89180509,1,2,9,0,0,2026-11-09T00:00:00.000Z!fsrs,2030-04-02T00:00:00.000Z,1252,1252.09840125,1,2,9,0,0,2026-10-28T00:00:00.000Z-->

> [!example] __water pouring problem encoding__
>
> Under {@{the class `Pouring`}@}, {@{all glasses and possible moves}@} are {@{generated}@}:
>
> ```Scala
> val glasses: List[Glass] = (0 until capacity.length).toList // all glasses
> val actions: List[Move] = // all possible moves
>   ( for glass <- glasses yield Empty(glass) ) ++
>   ( for glass <- glasses yield Fill(glass) ) ++
>   ( for from <- glasses; to <- glasses if from != to yield Pour(from, to) )
> ```
<!--SR:!fsrs,2030-07-22T00:00:00.000Z,1338,1338.10218951,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2030-08-14T00:00:00.000Z,1355,1355.33514407,1,2,9,0,0,2026-11-28T00:00:00.000Z!fsrs,2030-08-22T00:00:00.000Z,1363,1363.22894066,1,2,9,0,0,2026-11-28T00:00:00.000Z-->

{@{The search space}@} of {@{the water pouring problem}@} is {@{explored lazily}@}: <!--SR:!2027-01-11,334,345!fsrs,2029-11-13T00:00:00.000Z,1138,1137.78464757,1,2,9,0,0,2026-10-02T00:00:00.000Z!fsrs,2030-09-02T00:00:00.000Z,1371,1371.11609951,1,2,9,0,0,2026-12-01T00:00:00.000Z-->

> [!example] __water pouring problem search__
>
> {@{The search space}@} of {@{the water pouring problem}@} is {@{explored lazily}@}:
>
> ```Scala
> class Path(history: List[Move], val endState: State):
>   def extend(action: Move) =
>     Path(action :: history, action.change(endState))
>
> def from(current: Set[Path], explored: Set[State]): LazyList[Set[Path]] =
>   if current.isEmpty then LazyList.empty
>   else {
>     val more: Set[Path] =
>       for
>         start <- current
>         next  <- actions.map(start.extend)
>         if !explored.contains(next.endState)
>       yield next
>     current #:: from(more, explored ++ more.map(_.endState))
>   }
> ```
<!--SR:!fsrs,2030-03-23T00:00:00.000Z,1244,1244.10763092,1,2,9,0,0,2026-10-26T00:00:00.000Z!fsrs,2030-07-24T00:00:00.000Z,1340,1339.52785678,1,2,9,0,0,2026-11-22T00:00:00.000Z!2027-01-03,328,345-->

{@{A sequence of solution paths}@} is obtained by {@{filtering paths that reach the target amount}@}: <!--SR:!2027-01-18,340,345!fsrs,2030-12-07T00:00:00.000Z,1444,1444.30964273,1,2,9,0,0,2026-12-24T00:00:00.000Z-->

> [!example] __water pouring problem solution__
>
> {@{A sequence of solution paths}@} is obtained by {@{filtering paths that reach the target amount}@}:
>
> ```Scala
> val initialState = capacity.map(_ => 0)
> val initialPath = Path(Nil, initialState)
> lazy val pathSets = from(Set(initialPath), Set(initialState))
>
> def solutions(target: Int): LazyList[Path] =
>   for
>     paths <- pathSets
>     p     <- paths if p.endState.contains(target)
>   yield p
> ```
<!--SR:!fsrs,2030-11-09T00:00:00.000Z,1422,1422.22747679,1,2,9,0,0,2026-12-18T00:00:00.000Z!2027-01-05,330,345-->

## lazy evaluation in other languages

In {@{many functional languages}@}, {@{laziness}@} is {@{built into the core language}@} rather than {@{added as a library feature}@}. <!--SR:!2027-01-19,341,345!fsrs,2030-08-27T00:00:00.000Z,1367,1367.17336032,1,2,9,0,0,2026-11-29T00:00:00.000Z!fsrs,2030-09-28T00:00:00.000Z,1391,1390.80593416,1,2,9,0,0,2026-12-07T00:00:00.000Z!fsrs,2030-10-23T00:00:00.000Z,1410,1410.45608937,1,2,9,0,0,2026-12-13T00:00:00.000Z-->

{@{Haskell}@} exemplifies {@{this approach}@}: {@{its list type}@} is {@{inherently lazy}@}, so values are {@{computed only when they are needed}@}. {@{A classic illustration}@} is {@{an infinite stream of guesses for a square root}@} defined with {@{the cons operator `::`}@}. <!--SR:!fsrs,2030-04-21T00:00:00.000Z,1267,1266.62765366,1,2,9,0,0,2026-11-01T00:00:00.000Z!2027-01-18,340,345!2026-12-30,325,345!2027-01-19,341,345!fsrs,2030-02-19T00:00:00.000Z,1206,1206.48213635,1,2,9,0,0,2026-11-01T00:00:00.000Z!fsrs,2030-04-12T00:00:00.000Z,1260,1260.08188809,1,2,9,0,0,2026-10-30T00:00:00.000Z!fsrs,2030-05-07T00:00:00.000Z,1280,1280.00907103,1,2,9,0,0,2026-11-04T00:00:00.000Z!fsrs,2030-10-19T00:00:00.000Z,1407,1406.52923463,1,2,9,0,0,2026-12-12T00:00:00.000Z-->

> [!example] __Haskell lazy evaluation example__
>
> {@{A classic illustration}@} is {@{an infinite stream of guesses for a square root}@} defined with {@{the cons operator `::`}@}.
>
> ```Haskell
> let guesses = 1 : map improve guesses
> ```
>
> Here {@{each new element}@} is produced by applying {@{`improve` to the previous one}@}, and {@{no evaluation occurs}@} until {@{a particular element is demanded}@}. <!--SR:!2027-03-12,387,371!2027-03-27,400,371!2027-04-03,406,371!2027-03-16,391,371!2027-03-12,387,371!2027-03-24,397,371!2027-04-13,414,371-->

{@{OCaml}@} takes {@{a different stance}@}. By default it {@{evaluates eagerly}@}, but it still permits {@{cyclic data structures}@} through {@{recursive definitions}@}: <!--SR:!2027-01-20,342,345!fsrs,2030-10-23T00:00:00.000Z,1410,1410.45608937,1,2,9,0,0,2026-12-13T00:00:00.000Z!2027-01-04,329,345!fsrs,2030-10-30T00:00:00.000Z,1414,1414.38144845,1,2,9,0,0,2026-12-16T00:00:00.000Z!fsrs,2030-06-01T00:00:00.000Z,1300,1299.89180509,1,2,9,0,0,2026-11-09T00:00:00.000Z-->

> [!example] __OCaml cyclic data structure example__
>
> {@{OCaml}@} takes {@{a different stance}@}. By default it {@{evaluates eagerly}@}, but it still permits {@{cyclic data structures}@} through {@{recursive definitions}@}:
>
> ```Ocaml
> let rec alternate = 0 :: 1 :: alternate
> ```
<!--SR:!fsrs,2028-08-12T00:00:00.000Z,695,694.99996464,2.49272837,2,9,0,0,2026-09-17T00:00:00.000Z!fsrs,2030-04-21T00:00:00.000Z,1267,1266.62765366,1,2,9,0,0,2026-11-01T00:00:00.000Z!fsrs,2030-09-01T00:00:00.000Z,1371,1371.11609951,1,2,9,0,0,2026-11-30T00:00:00.000Z!fsrs,2030-05-17T00:00:00.000Z,1275,1274.63302429,1,2,9,0,0,2026-11-19T00:00:00.000Z!fsrs,2030-02-19T00:00:00.000Z,1206,1206.48213635,1,2,9,0,0,2026-11-01T00:00:00.000Z-->

However, to obtain {@{true laziness in OCaml}@} one must explicitly {@{wrap the deferred parts in functions}@}—known as {@{thunks}@}—using {@{the `Stream` module}@}. {@{An example of a lazy list of guesses in OCaml}@} would be: <!--SR:!fsrs,2030-10-24T00:00:00.000Z,1410,1410.45608937,1,2,9,0,0,2026-12-14T00:00:00.000Z!fsrs,2030-04-21T00:00:00.000Z,1267,1266.62765366,1,2,9,0,0,2026-11-01T00:00:00.000Z!fsrs,2030-06-26T00:00:00.000Z,1320,1319.73118852,1,2,9,0,0,2026-11-14T00:00:00.000Z!2027-01-18,340,345!2026-12-30,325,345-->

> [!example] __OCaml lazy evaluation example__
>
> However, to obtain {@{true laziness in OCaml}@} one must explicitly {@{wrap the deferred parts in functions}@}—known as {@{thunks}@}—using {@{the `Stream` module}@}. {@{An example of a lazy list of guesses in OCaml}@} would be:
>
> ```Ocaml
> let rec guesses = Stream.cons (fun () -> (1, Stream.map improve guesses))
> ```
<!--SR:!fsrs,2030-09-07T00:00:00.000Z,1375,1375.05727587,1,2,9,0,0,2026-12-02T00:00:00.000Z!2027-01-04,329,345!fsrs,2029-04-22T00:00:00.000Z,873,872.83458781,1.93079087,2,9,0,0,2026-12-01T00:00:00.000Z!fsrs,2030-10-16T00:00:00.000Z,1403,1402.60076395,1,2,9,0,0,2026-12-13T00:00:00.000Z!fsrs,2030-03-18T00:00:00.000Z,1240,1240.10942973,1,2,9,0,0,2026-10-25T00:00:00.000Z-->

Thus, while Haskell relies on {@{implicit laziness for all lists}@}, OCaml requires {@{explicit constructs to defer computation}@}. {@{Scala's `LazyList`}@} is {@{similar in spirit to Haskell lists}@} but requires {@{explicit construction like OCaml}@}. <!--SR:!fsrs,2030-11-03T00:00:00.000Z,1418,1418.305204,1,2,9,0,0,2026-12-16T00:00:00.000Z!fsrs,2030-11-08T00:00:00.000Z,1422,1422.22747679,1,2,9,0,0,2026-12-17T00:00:00.000Z!2026-12-29,325,345!2026-12-29,325,345!fsrs,2030-08-17T00:00:00.000Z,1359,1359.28283414,1,2,9,0,0,2026-11-27T00:00:00.000Z-->
