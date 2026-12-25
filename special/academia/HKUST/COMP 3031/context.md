---
aliases:
  - COMP 3031 Scala context
  - COMP 3031 Scala contexts
  - COMP3031 Scala context
  - COMP3031 Scala contexts
  - HKUST COMP 3031 Scala context
  - HKUST COMP 3031 Scala contexts
  - HKUST COMP3031 Scala context
  - HKUST COMP3031 Scala contexts
  - Scala context
  - Scala contexts
tags:
  - flashcard/active/special/academia/HKUST/COMP_3031/context
  - language/in/English
---

# Scala context

- HKUST COMP 3031

Normally in Scala, {@{values \(terms\) and types}@} infer {@{types}@}, e.g. {@{inferring type parameters}@}. Sometimes you want {@{types to infer values}@} instead, called {@{_type-directed programming_}@}. This is helpful for abstracting {@{context based on types}@}. <!--SR:!fsrs,2030-12-26T00:00:00.000Z,1463,1462.91890579,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2030-07-18T00:00:00.000Z,1337,1336.79156682,1,2,9,0,0,2026-11-19T00:00:00.000Z!fsrs,2030-08-12T00:00:00.000Z,1357,1356.83314545,1,2,9,0,0,2026-11-24T00:00:00.000Z!2027-01-26,347,349!2027-01-25,346,349!2026-12-30,326,349-->

## motivation

We want to write {@{code that is _modular_}@} by {@{abstracting over the "context" in which it will run}@}. {@{Context}@} can be {@{the current configuration, security level}@}, or even {@{a user on whose behalf an operation executes}@}.  In practice this means making {@{functions and classes independent of global state \(dependent on "context"\)}@} so they can be {@{reused safely across modules}@}. There are several {@{common approaches}@}: \(annotation: 5 items: {@{globals, mutable globals, monkey patch}@}, {@{dependency injection, functional context}@}\) <!--SR:!2027-01-17,338,349!fsrs,2030-11-22T00:00:00.000Z,1437,1436.5833591,1,2,9,0,0,2026-12-16T00:00:00.000Z!2026-12-27,324,349!fsrs,2030-08-07T00:00:00.000Z,1353,1352.82828482,1,2,9,0,0,2026-11-23T00:00:00.000Z!2027-01-28,349,349!2027-01-26,347,349!fsrs,2029-10-17T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-10-02T00:00:00.000Z!fsrs,2028-08-08T00:00:00.000Z,685,684.89001444,2.49272837,2,9,0,0,2026-09-23T00:00:00.000Z!fsrs,2030-08-08T00:00:00.000Z,1357,1356.83314545,1,2,9,0,0,2026-11-20T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

- globals ::@:: Simple to use. Rigid, hard to change per module. <!--SR:!fsrs,2030-10-11T00:00:00.000Z,1405,1404.76144464,1,2,9,0,0,2026-12-06T00:00:00.000Z!fsrs,2030-12-06T00:00:00.000Z,1448,1448.49055385,1,2,9,0,0,2026-12-19T00:00:00.000Z-->
- mutable globals ::@:: Flexible but unsafe. Risk of interference \(e.g. race conditions\). <!--SR:!fsrs,2030-12-26T00:00:00.000Z,1463,1462.5831822,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2030-07-23T00:00:00.000Z,1341,1340.80330866,1,2,9,0,0,2026-11-20T00:00:00.000Z-->
- monkey patch ::@:: Powerful and dynamic. Can break code and debugging. <!--SR:!2027-01-28,349,349!fsrs,2030-08-17T00:00:00.000Z,1361,1360.83635942,1,2,9,0,0,2026-11-25T00:00:00.000Z-->
- dependency injection ::@:: Encapsulates configuration. Relies on bytecode rewriting and opaque. Frameworks include Guice, Spring, etc. <!--SR:!fsrs,2030-08-07T00:00:00.000Z,1353,1352.82828482,1,2,9,0,0,2026-11-23T00:00:00.000Z!fsrs,2030-08-03T00:00:00.000Z,1353,1352.82828482,1,2,9,0,0,2026-11-19T00:00:00.000Z-->
- functional context ::@:: Normally, values and types infer types but not values, e.g. inferring type parameters. With `using`, types are used to infer values. Those values provide "context". <!--SR:!2027-01-24,345,349!fsrs,2030-06-13T00:00:00.000Z,1309,1308.66035919,1,2,9,0,0,2026-11-12T00:00:00.000Z-->

### higher-order functions

When {@{a method}@} needs to {@{operate over arbitrary types}@} – for example, {@{a generic `sort`}@} – {@{the natural solution}@} is to {@{type parameterise it}@}: <!--SR:!2027-01-23,344,349!2027-01-28,349,349!fsrs,2030-08-22T00:00:00.000Z,1365,1364.83793445,1,2,9,0,0,2026-11-26T00:00:00.000Z!fsrs,2030-10-16T00:00:00.000Z,1409,1408.744791,1,2,9,0,0,2026-12-07T00:00:00.000Z!fsrs,2030-10-01T00:00:00.000Z,1397,1396.7899487,1,2,9,0,0,2026-12-04T00:00:00.000Z-->

> [!example] __parameterized sort__
>
> When {@{a method}@} needs to {@{operate over arbitrary types}@} – for example, {@{a generic `sort`}@} – {@{the natural solution}@} is to {@{type parameterise it}@}:
>
> ```Scala
> def sort[T](xs: List[T]): List[T] = ???
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

However, {@{sorting}@} requires {@{an ordering relation `<`}@}, which {@{does not exist for all types}@}.  {@{The resolution}@} is to {@{_parameterise with an ordering_ rather than just a type}@}. <!--SR:!fsrs,2029-10-13T00:00:00.000Z,1107,1107.06552019,1,2,9,0,0,2026-10-02T00:00:00.000Z!fsrs,2030-12-27T00:00:00.000Z,1464,1464.34491303,1,2,9,0,0,2026-12-24T00:00:00.000Z!2026-12-27,324,349!fsrs,2030-10-21T00:00:00.000Z,1413,1412.72658366,1,2,9,0,0,2026-12-08T00:00:00.000Z!2027-01-02,329,349-->

> [!example] __parameterized sort with ordering__
>
> However, {@{sorting}@} requires {@{an ordering relation `<`}@}, which {@{does not exist for all types}@}.  {@{The resolution}@} is to {@{_parameterise with an ordering_ rather than just a type}@}.
>
> ```Scala
> def sort[T](xs: List[T])(lessThan: (T,T) => Boolean): List[T] = ...
> ```
>
> {@{Example usage}@}:
>
> ```Scala
> val ints    = List(-5, 6, 3, 2, 7)
> val strings = List("apple", "pear", "orange", "pineapple")
> sort(ints)((x, y) => x < y)
> sort(strings)((s1, s2) => s1.compareTo(s2) < 0)
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

Scala provides {@{the `scala.math.Ordering` trait}@} to {@{represent the sorting function}@}: <!--SR:!fsrs,2030-12-28T00:00:00.000Z,1465,1465.45009169,1,2,9,0,0,2026-12-24T00:00:00.000Z!2027-01-22,343,349-->

> [!example] __parameterized sort with ordering using `Ordering`__
>
> Scala provides {@{the `scala.math.Ordering` trait}@} to {@{represent the sorting function}@}:
>
> ```Scala
> import scala.math.Ordering
> def sort[T](xs: List[T])(ord: Ordering[T]): List[T] = {
>   // use ord.compare(x, y)
> }
> ```
>
> {@{Calling it}@} becomes {@{simpler}@}:
>
> ```Scala
> val ints    = List(-5, 6, 3, 2, 7)
> val strings = List("apple", "pear", "orange", "pineapple")
> sort(ints)(Ordering.Int)
> sort(strings)(Ordering.String)
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

## `using`

To {@{reduce boilerplate}@} {@{the `ord` argument}@} can be declared {@{_implicit_ via a `using` clause}@}: <!--SR:!fsrs,2030-10-06T00:00:00.000Z,1401,1400.77653742,1,2,9,0,0,2026-12-05T00:00:00.000Z!fsrs,2030-06-29T00:00:00.000Z,1325,1324.74576884,1,2,9,0,0,2026-11-12T00:00:00.000Z!fsrs,2030-11-22T00:00:00.000Z,1437,1436.5833591,1,2,9,0,0,2026-12-16T00:00:00.000Z-->

> [!example] __parameterized sort with implicit ordering__
>
> To {@{reduce boilerplate}@} {@{the `ord` argument}@} can be declared {@{_implicit_ via a `using` clause}@}:
>
> ```Scala
> def sort[T](xs: List[T])(using ord: Ordering[T]): List[T] = ...
> ```
>
> Now {@{callers}@} need not {@{supply it explicitly \(though it could if it chooses to\)}@}; {@{the compiler}@} searches for {@{an implicit `Ordering[T]` in scope}@} and {@{supplies it automatically}@}. <!--SR:!2026-12-30,326,349!2027-01-25,346,349!fsrs,2030-11-17T00:00:00.000Z,1433,1432.61121036,1,2,9,0,0,2026-12-15T00:00:00.000Z!2027-03-03,380,368!2027-03-02,379,368!2027-03-09,385,368!2027-03-19,392,368!2027-03-14,388,368-->

Now {@{callers}@} need not {@{supply it explicitly \(though it could if it chooses to\)}@}; {@{the compiler}@} searches for {@{an implicit `Ordering[T]` in scope}@} and {@{supplies it automatically}@}. {@{Calling it}@} becomes {@{simpler}@}: <!--SR:!fsrs,2029-09-19T00:00:00.000Z,1088,1087.80493378,1,2,9,0,0,2026-09-27T00:00:00.000Z!fsrs,2029-10-03T00:00:00.000Z,1099,1099.36699517,1,2,9,0,0,2026-09-30T00:00:00.000Z!2027-01-30,351,349!fsrs,2030-06-14T00:00:00.000Z,1313,1312.68438221,1,2,9,0,0,2026-11-09T00:00:00.000Z!fsrs,2030-12-26T00:00:00.000Z,1463,1462.5831822,1,2,9,0,0,2026-12-24T00:00:00.000Z!2027-01-31,352,349!fsrs,2030-08-04T00:00:00.000Z,1351,1351.39526865,1,2,9,0,0,2026-11-22T00:00:00.000Z-->

> [!example] __using parameterized sort with implicit ordering__
>
> Now {@{callers}@} need not {@{supply it explicitly \(though it could if it chooses to\)}@}; {@{the compiler}@} searches for {@{an implicit `Ordering[T]` in scope}@} and {@{supplies it automatically}@}. {@{Calling it}@} becomes {@{simpler}@}:
>
> ```Scala
> val ints    = List(-5, 6, 3, 2, 7)
> val strings = List("apple", "pear", "orange", "pineapple")
> sort(ints)     // `sort(ints)(using Ordering.Int)`
> sort(strings)  // `sort(strings)(using Ordering.String)`
> ```
>
> The compiler also infers {@{the type argument `T` from the argument list}@}. If {@{a single obvious value exists for a type}@}, the compiler may even infer {@{that _term_ itself (e.g., `Ordering.Int`)}@}. <!--SR:!2027-03-13,388,367!2027-03-08,384,367!2027-03-17,390,367!fsrs,2030-12-02T00:00:00.000Z,1445,1444.52302436,1,2,9,0,0,2026-12-18T00:00:00.000Z!fsrs,2030-12-26T00:00:00.000Z,1463,1462.91890579,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2030-12-26T00:00:00.000Z,1463,1462.91890579,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2030-12-27T00:00:00.000Z,1464,1464.01820948,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2030-10-16T00:00:00.000Z,1409,1408.744791,1,2,9,0,0,2026-12-07T00:00:00.000Z!fsrs,2030-07-24T00:00:00.000Z,1345,1344.81337366,1,2,9,0,0,2026-11-17T00:00:00.000Z!fsrs,2028-08-01T00:00:00.000Z,680,679.82874571,2.49272837,2,9,0,0,2026-09-21T00:00:00.000Z-->

The compiler also infers {@{the type argument `T` from the argument list}@}. If {@{a single obvious value exists for a type}@}, the compiler may even infer {@{that _term_ itself (e.g., `Ordering.Int`)}@}, as in the above example. <!--SR:!2027-03-06,381,368!2027-03-14,389,368!2027-03-21,395,368-->

### `using` syntax

In Scala, {@{an implicit parameter}@} is introduced through {@{a `using` clause in the method signature}@}: <!--SR:!fsrs,2030-08-27T00:00:00.000Z,1369,1368.83776698,1,2,9,0,0,2026-11-27T00:00:00.000Z!fsrs,2030-06-18T00:00:00.000Z,1313,1312.68438221,1,2,9,0,0,2026-11-13T00:00:00.000Z-->

> [!example] __`using` in method__
>
> In Scala, {@{an implicit parameter}@} is introduced through {@{a `using` clause in the method signature}@}:
>
> ```Scala
> def sort[T](xs: List[T])(using ord: Ordering[T]): List[T] = …
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

When calling {@{such a method}@}, you may {@{supply the argument explicitly}@} via {@{another `using` clause}@}: <!--SR:!2027-01-28,349,349!fsrs,2030-10-21T00:00:00.000Z,1413,1412.72658366,1,2,9,0,0,2026-12-08T00:00:00.000Z!fsrs,2030-10-31T00:00:00.000Z,1421,1420.68519039,1,2,9,0,0,2026-12-10T00:00:00.000Z-->

> [!example] __`using` in method call__
>
> When calling {@{such a method}@}, you may {@{supply the argument explicitly}@} via {@{another `using` clause}@}:
>
> ```Scala
> sort(strings)(using Ordering.String)
> sort(strings)  // compiler finds `Ordering.String`
> ```
>
> However, {@{explicit passing}@} is {@{usually unnecessary}@}. <!--SR:!2027-03-07,383,368!2027-01-24,350,368!2027-04-01,403,369!2027-03-19,393,368!2027-03-03,380,368-->

However, {@{explicit passing}@} is {@{usually unnecessary}@}. If the caller {@{omits the `using` argument}@}, the compiler {@{automatically searches for an appropriate instance of `Ordering[T]`}@} and {@{supplies it implicitly}@}, as in the second line above. <!--SR:!2027-02-24,375,368!2027-03-02,379,368!2027-03-03,380,368!2027-01-25,351,368!2027-03-31,403,368-->

{@{The syntax for `using` clauses}@} is {@{flexible}@}. {@{A single clause}@} may contain {@{multiple parameters}@}: <!--SR:!fsrs,2029-10-17T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-10-02T00:00:00.000Z!fsrs,2030-12-06T00:00:00.000Z,1448,1448.49055385,1,2,9,0,0,2026-12-19T00:00:00.000Z!fsrs,2030-09-26T00:00:00.000Z,1393,1392.80167216,1,2,9,0,0,2026-12-03T00:00:00.000Z!2027-01-28,349,349-->

> [!example] __`using` multiple parameters__
>
> {@{The syntax for `using` clauses}@} is {@{flexible}@}. {@{A single clause}@} may contain {@{multiple parameters}@}:
>
> ```Scala
> def f(x: Int)(using a: A, b: B) = ...
> f(10)(using a, b)
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

Alternatively, {@{separate `using` clauses}@} can be {@{chained}@}. {@{`using` clauses}@} can also be {@{interleaved with ordinary parameter lists}@}, allowing {@{a mix of implicit and explicit arguments}@}: <!--SR:!2027-01-02,329,349!fsrs,2030-08-08T00:00:00.000Z,1357,1356.83314545,1,2,9,0,0,2026-11-20T00:00:00.000Z!fsrs,2030-09-01T00:00:00.000Z,1373,1372.8358637,1,2,9,0,0,2026-11-28T00:00:00.000Z!fsrs,2030-10-31T00:00:00.000Z,1421,1420.68519039,1,2,9,0,0,2026-12-10T00:00:00.000Z!2027-01-29,350,349-->

> [!example] __`using` in multiple parameter lists__
>
> Alternatively, {@{separate `using` clauses}@} can be {@{chained}@}. {@{`using` clauses}@} can also be {@{interleaved with ordinary parameter lists}@}, allowing {@{a mix of implicit and explicit arguments}@}:
>
> ```Scala
> def f(x: Int)(using a: A)(using b: B) = ...
> def g(x: Int)(using a: A)(y: Boolean)(using b: B) = ...
>
> f(10)(using a)(using b)
> f(10)(using a)(true)(using b)
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{Anonymous `using` clauses}@} let a method declare {@{an implicit parameter without naming it}@}; the compiler will still {@{supply and forward that instance to other methods automatically}@}. For example, <!--SR:!2027-01-17,338,349!fsrs,2030-07-31T00:00:00.000Z,1347,1347.38838875,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2030-08-23T00:00:00.000Z,1369,1368.83776698,1,2,9,0,0,2026-11-23T00:00:00.000Z-->

> [!example] __anonymous `using` clauses__
>
> {@{Anonymous `using` clauses}@} let a method declare {@{an implicit parameter without naming it}@}; the compiler will still {@{supply and forward that instance to other methods automatically}@}. For example,
>
> ```Scala
> def sort[T](xs: List[T])(using Ordering[T]): List[T] =
>   ...  // omitted
>   merge(sort(fst), sort(snd))
>   ...  // omitted
> ```
>
> can be written with {@{an unnamed `Ordering[T]`}@}, yet internally {@{each `merge` and `sort` implicitly receives the same ordering}@}. <!--SR:!fsrs,2028-07-28T00:00:00.000Z,677,677.29649533,2.49272837,2,9,0,0,2026-09-20T00:00:00.000Z!2027-01-01,328,349!2027-01-20,341,349!2027-01-23,344,349!fsrs,2028-01-21T00:00:00.000Z,493,492.57579613,5.00637887,2,9,0,0,2026-09-15T00:00:00.000Z-->

{@{Writing `(using Ordering[T])` inside a parameter list}@} is equivalent to explicitly {@{passing a named `ord` through every call that needs an `Ordering` implicitly}@}, but keeps the body of `sort` {@{free from boilerplate}@} and shows that {@{the implicit context can propagate transparently}@} even when the method itself {@{never directly references the parameter}@}. <!--SR:!fsrs,2029-10-17T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-10-02T00:00:00.000Z!fsrs,2030-12-27T00:00:00.000Z,1464,1464.01820948,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2029-10-31T00:00:00.000Z,1122,1122.43990816,1,2,9,0,0,2026-10-05T00:00:00.000Z!fsrs,2030-10-26T00:00:00.000Z,1417,1416.70671475,1,2,9,0,0,2026-12-09T00:00:00.000Z!2028-01-18,627,411-->

### context bound

{@{A shorthand}@} for declaring {@{an implicit parameter}@} is {@{the _context bound_}@}, which {@{expands to a `using` clause under the hood}@}: <!--SR:!2027-01-01,328,349!fsrs,2030-10-01T00:00:00.000Z,1397,1396.7899487,1,2,9,0,0,2026-12-04T00:00:00.000Z!fsrs,2030-10-21T00:00:00.000Z,1413,1412.72658366,1,2,9,0,0,2026-12-08T00:00:00.000Z!fsrs,2030-09-01T00:00:00.000Z,1373,1372.8358637,1,2,9,0,0,2026-11-28T00:00:00.000Z-->

> [!example] __context bound__
>
> {@{A shorthand}@} for declaring {@{an implicit parameter}@} is {@{the _context bound_}@}, which {@{expands to a `using` clause under the hood}@}:
>
> ```Scala
> def printSorted[T: Ordering](xs: List[T]) =
>   println(sort(xs))
> ```
>
> Intuitively, this may be interpreted as {@{`T` "satisfying" the trait `Ordering`}@}, i.e. having {@{a defined ordering}@}. <!--SR:!2027-03-05,381,368!2027-04-05,406,369!2027-03-13,387,367!2027-02-27,376,367!2027-01-26,347,349!2027-01-31,352,349-->

Intuitively, {@{a context bound `T : U`}@} may be interpreted as {@{the type parameter `T` "satisfying" the "trait" `U`}@}. <!--SR:!2027-03-05,381,368!2027-03-30,401,368-->

More generally, {@{any definition `def f[T : {U1, ..., Un}](ps) : R`}@} \({@{_deprecated_ syntax}@}: {@{`def f[T : U1 : ... : Un](ps) : R`}@}\) is expanded to {@{`def f[T](ps)(using U1[T], ..., Un[T]) : R`}@}. {@{This transformation}@} makes {@{context bounds a convenient shorthand}@} for {@{implicit parameters without altering the generated code}@}. <!--SR:!fsrs,2030-08-12T00:00:00.000Z,1357,1356.83314545,1,2,9,0,0,2026-11-24T00:00:00.000Z!fsrs,2029-10-27T00:00:00.000Z,1119,1118.59914239,1,2,9,0,0,2026-10-04T00:00:00.000Z!2027-01-25,346,349!fsrs,2030-07-13T00:00:00.000Z,1333,1332.77803171,1,2,9,0,0,2026-11-18T00:00:00.000Z!fsrs,2030-09-16T00:00:00.000Z,1385,1384.82036767,1,2,9,0,0,2026-12-01T00:00:00.000Z!2027-03-07,382,368!2027-02-24,375,368-->

## `given`

Scala 3 introduces {@{_`given` instances_}@} – {@{values}@} that can be {@{automatically supplied for implicit parameters}@}. The following {@{creates a new instance of `Ordering[Int]`}@}: <!--SR:!2027-01-23,344,349!2026-12-27,324,349!2027-01-31,352,349!fsrs,2028-04-02T05:18:44.249Z,667,667.09117179,1,2,8,0,0,2026-06-05T05:18:44.249Z-->

> [!example] __`Ordering.Int`__
>
> Scala 3 introduces {@{_`given` instances_}@} – {@{values}@} that can be {@{automatically supplied for implicit parameters}@}. The following {@{creates a new instance of `Ordering[Int]`}@}:
>
> ```Scala
> object Ordering:
>   given Int: Ordering[Int] with
>     def compare(x: Int, y: Int): Int =
>       if (x < y) -1 else if (x > y) 1 else 0
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{Anonymous instances}@} can be {@{declared without a name}@}; the compiler will {@{create a new instance and generate a name}@}: <!--SR:!fsrs,2030-10-06T00:00:00.000Z,1401,1400.77653742,1,2,9,0,0,2026-12-05T00:00:00.000Z!fsrs,2030-10-31T00:00:00.000Z,1421,1420.68519039,1,2,9,0,0,2026-12-10T00:00:00.000Z!2027-01-20,341,349-->

> [!example] __`Ordering[Double]`__
>
> {@{Anonymous instances}@} can be {@{declared without a name}@}; the compiler will {@{create a new instance and generate a name}@}:
>
> ```Scala
> given Ordering[Double] with
>   def compare(x: Double, y: Double): Int = ...
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

To {@{assign an already existing instance to `given`}@}, use {@{the assignment operator `=`}@}: <!--SR:!fsrs,2028-04-08T05:15:59.173Z,673,673.49403934,1,2,8,0,0,2026-06-05T05:15:59.173Z!fsrs,2028-04-18T05:15:53.248Z,683,682.91786624,1,2,8,0,0,2026-06-05T05:15:53.248Z-->

> [!example] __assigning to `given`__
>
> To {@{assign an already existing instance to `given`}@}, use {@{the assignment operator `=`}@}:
>
> ```Scala
> given Type = instance        // unnamed
> given name: Type = instance  // named: `name`
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

### `summon`

To refer to {@{an instance directly without using `using`}@}, you may {@{use `summon`}@}: <!--SR:!fsrs,2028-07-25T00:00:00.000Z,675,674.76322068,2.49272837,2,9,0,0,2026-09-19T00:00:00.000Z!fsrs,2029-11-05T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-10-06T00:00:00.000Z-->

> [!example] __`summon`__
>
> To refer to {@{an instance directly without using `using`}@}, you may {@{use `summon`}@}:
>
> ```Scala
> val intOrd = summon[Ordering[Int]]      // expands to Ordering.Int
> val dblOrd = summon[Ordering[Double]]   // anonymous name
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{`summon`}@} simply uses {@{`using` in its implementation}@}; it is {@{defined as}@}: <!--SR:!2027-01-30,351,349!fsrs,2030-10-01T00:00:00.000Z,1397,1396.7899487,1,2,9,0,0,2026-12-04T00:00:00.000Z!2027-01-27,348,349-->

> [!example] __`summon` implementation__
>
> {@{`summon`}@} simply uses {@{`using` in its implementation}@}; it is {@{defined as an identity function on the implicit argument}@}:
>
> ```Scala
> def summon[T](using x: T): T = x
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

### importing `given`s

There are {@{three forms of import}@} to {@{import `given`s}@}: \(annotation: 3 items: {@{by name, by type, by wildcard}@}\) <!--SR:!fsrs,2030-06-18T00:00:00.000Z,1313,1312.68438221,1,2,9,0,0,2026-11-13T00:00:00.000Z!fsrs,2031-01-05T00:00:00.000Z,1471,1470.83733083,1,2,9,0,0,2026-12-26T00:00:00.000Z!2027-01-27,348,349-->

- by name ::@:: `import scala.math.Ordering.Int` <!--SR:!fsrs,2029-10-17T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-10-02T00:00:00.000Z!2027-01-26,347,349-->
- by type ::@:: using the `given` keyword, e.g., `import scala.math.Ordering.{given Ordering[Int]}`, `import scala.math.Ordering.{given Ordering[?]}` <!--SR:!fsrs,2030-07-13T00:00:00.000Z,1333,1332.77803171,1,2,9,0,0,2026-11-18T00:00:00.000Z!fsrs,2030-10-21T00:00:00.000Z,1413,1412.72658366,1,2,9,0,0,2026-12-08T00:00:00.000Z-->
- by wildcard ::@:: via a blanket wildcard, e.g. `import scala.math.given` <!--SR:!fsrs,2030-09-11T00:00:00.000Z,1381,1380.82721279,1,2,9,0,0,2026-11-30T00:00:00.000Z!2027-01-23,344,349-->

Since {@{the actual names of `given` instances}@} are {@{irrelevant to resolution}@}, {@{importing by type}@} is {@{preferred}@} because it explicitly {@{states which implicit instance you intend to use}@}. <!--SR:!fsrs,2030-12-28T00:00:00.000Z,1465,1465.45009169,1,2,9,0,0,2026-12-24T00:00:00.000Z!2027-01-02,329,349!2027-01-01,328,349!fsrs,2030-09-06T00:00:00.000Z,1377,1376.83234312,1,2,9,0,0,2026-11-29T00:00:00.000Z!fsrs,2030-07-18T00:00:00.000Z,1337,1336.79156682,1,2,9,0,0,2026-11-19T00:00:00.000Z-->

### conditional `given`

{@{A `given` instance}@} may itself {@{require an implicit argument}@}, making it {@{_conditional_ on if the implicit argument can be provided}@}. For example {@{a give instance that order lists}@} yields: <!--SR:!fsrs,2030-09-21T00:00:00.000Z,1389,1388.81181426,1,2,9,0,0,2026-12-02T00:00:00.000Z!fsrs,2030-06-28T00:00:00.000Z,1321,1320.72713296,1,2,9,0,0,2026-11-15T00:00:00.000Z!fsrs,2030-08-02T00:00:00.000Z,1349,1348.82166006,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2030-08-12T00:00:00.000Z,1357,1356.83314545,1,2,9,0,0,2026-11-24T00:00:00.000Z-->

> [!example] __conditional `given`__
>
> {@{A `given` instance}@} may itself {@{require an implicit argument}@}, making it {@{_conditional_ on if the implicit argument can be provided}@}. For example {@{a give instance that order lists}@} yields:
>
> ```Scala
> given listOrdering[A](using ord: Ordering[A]): Ordering[List[A]] with
>   def compare(xs: List[A], ys: List[A]) =
>     (xs, ys) match {
>       case (Nil, Nil)     => 0
>       case (Nil, _)       => -1
>       case (_, Nil)       => 1
>       case (x :: xs1, y :: ys1) =>
>         val c = ord.compare(x, y)
>         if c != 0 then c else compare(xs1, ys1)
>     }
> ```
>
> {@{An `Ordering[List[A]]` exists}@} only when {@{an `Ordering[A]` is available}@}. <!--SR:!2027-03-20,393,370!2027-04-01,404,370!2027-03-20,394,368!2027-03-01,378,368!2027-03-05,380,367!2027-03-07,384,367-->

In {@{some sense}@}, {@{conditional `given`}@} {@{pattern matches on types and their type parameters}@}. In the example above, {@{`listOrdering[A]`}@} pattern matches on {@{`T` in `Ordering[T]`}@} for {@{the pattern `List[A]` in `Ordering[List[A]]`}@}. <!--SR:!fsrs,2030-10-06T00:00:00.000Z,1401,1400.77653742,1,2,9,0,0,2026-12-05T00:00:00.000Z!2027-01-25,346,349!fsrs,2029-10-27T00:00:00.000Z,1119,1118.59914239,1,2,9,0,0,2026-10-04T00:00:00.000Z!fsrs,2030-06-13T00:00:00.000Z,1309,1308.66035919,1,2,9,0,0,2026-11-12T00:00:00.000Z!fsrs,2030-10-11T00:00:00.000Z,1405,1404.76144464,1,2,9,0,0,2026-12-06T00:00:00.000Z!fsrs,2030-10-21T00:00:00.000Z,1413,1412.72658366,1,2,9,0,0,2026-12-08T00:00:00.000Z-->

### recursive `given` resolution

When {@{a method}@} requires {@{an instance that depends on another instance}@}, {@{the compiler}@} {@{resolves them recursively}@}. For example: <!--SR:!2027-01-24,345,349!2027-01-23,344,349!fsrs,2030-09-26T00:00:00.000Z,1393,1392.80167216,1,2,9,0,0,2026-12-03T00:00:00.000Z!fsrs,2031-01-05T00:00:00.000Z,1471,1470.83733083,1,2,9,0,0,2026-12-26T00:00:00.000Z-->

> [!example] __`listOrdering`__
>
> When {@{a method}@} requires {@{an instance that depends on another instance}@}, {@{the compiler}@} {@{resolves them recursively}@}. For example:
>
> ```Scala
> def sortListOfLists(xs: List[List[Int]]) =
>   sort(xs)  // uses `listOrdering[List[Int]]`, then uses `Ordering.Int` inside `listOrdering`
> ```
>
> {@{The compiler}@} first finds {@{`Ordering[List[Int]]`}@}, then finds {@{`Ordering[Int]`}@}, and finally {@{builds them in reverse order}@} and {@{supplies it to `sort`}@}. <!--SR:!2027-02-28,377,367!2027-03-18,391,367!2027-03-01,379,367!2027-03-04,381,367!fsrs,2031-01-05T00:00:00.000Z,1471,1470.83733083,1,2,9,0,0,2026-12-26T00:00:00.000Z!2027-01-27,348,349!2027-01-01,328,349!fsrs,2030-07-29T00:00:00.000Z,1349,1348.82166006,1,2,9,0,0,2026-11-18T00:00:00.000Z!2027-03-06,382,368-->

For {@{another example}@} of {@{recursive `given` resolution}@}, {@{pairs}@} can be {@{ordered lexicographically}@} if {@{both components are orderable}@}: <!--SR:!fsrs,2030-12-26T00:00:00.000Z,1463,1462.5831822,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2030-06-14T00:00:00.000Z,1313,1312.68438221,1,2,9,0,0,2026-11-09T00:00:00.000Z!fsrs,2029-10-17T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-10-02T00:00:00.000Z!2027-01-19,340,349!fsrs,2030-08-27T00:00:00.000Z,1369,1368.83776698,1,2,9,0,0,2026-11-27T00:00:00.000Z-->

> [!example] __`pairOrdering`__
>
> For {@{another example}@} of {@{recursive `given` resolution}@}, {@{pairs}@} can be {@{ordered lexicographically}@} if {@{both components are orderable}@}:
>
> ```Scala
> given pairOrdering[A, B](using oa: Ordering[A], ob: Ordering[B]): Ordering[(A, B)] with
>   def compare(x: (A, B), y: (A, B)) =
>     val c = oa.compare(x._1, y._1)
>     if c != 0 then c else ob.compare(x._2, y._2)
> ```
>
> This enables {@{sorting of address records}@} represented as {@{`(Int, String)`}@} by {@{zip code and street name}@}. <!--SR:!2027-03-04,380,367!2027-03-29,400,367!2027-03-12,386,367!2027-01-02,329,349!fsrs,2030-09-01T00:00:00.000Z,1373,1372.8358637,1,2,9,0,0,2026-11-28T00:00:00.000Z!fsrs,2030-08-27T00:00:00.000Z,1369,1368.83776698,1,2,9,0,0,2026-11-27T00:00:00.000Z!2027-01-26,351,368!2027-03-14,388,368-->

## context inference

When a method expects {@{an implicit of type `T` \(e.g. `Ordering[Int]` in the above example\)}@}, the compiler looks for {@{a _`given` instance_ that}@}: \(annotation: 2 items: {@{compatible, visible}@}\) <!--SR:!fsrs,2030-09-16T00:00:00.000Z,1385,1384.82036767,1,2,9,0,0,2026-12-01T00:00:00.000Z!2027-01-30,351,349!2027-01-01,328,349-->

- compatible ::@:: Has a compatible type. <!--SR:!fsrs,2030-10-01T00:00:00.000Z,1397,1396.7899487,1,2,9,0,0,2026-12-04T00:00:00.000Z!fsrs,2030-06-08T00:00:00.000Z,1305,1304.63448952,1,2,9,0,0,2026-11-11T00:00:00.000Z-->
- visibility ::@:: Is visible in the current scope (lexical, imports, parameters) or defined in a companion object associated with `T`. <!--SR:!fsrs,2029-10-31T00:00:00.000Z,1122,1122.43990816,1,2,9,0,0,2026-10-05T00:00:00.000Z!2027-01-26,347,349-->

If {@{exactly one suitable instance exists}@} it is {@{used}@}; otherwise {@{compilation fails}@} due to {@{no instance found}@} or {@{ambiguity}@} if {@{there is more than one _most specific_ instance}@}. It will {@{search in \(in no particular order\)}@}: \(annotation: 3 items: {@{lexical scope, companion objects, enclosing objects}@}\) <!--SR:!fsrs,2029-10-22T00:00:00.000Z,1115,1114.75652523,1,2,9,0,0,2026-10-03T00:00:00.000Z!2027-01-01,328,349!fsrs,2030-08-17T00:00:00.000Z,1361,1360.83635942,1,2,9,0,0,2026-11-25T00:00:00.000Z!fsrs,2030-12-06T00:00:00.000Z,1448,1448.49055385,1,2,9,0,0,2026-12-19T00:00:00.000Z!2027-01-21,342,349!2027-01-19,340,349!2027-01-02,329,349!fsrs,2030-11-05T00:00:00.000Z,1425,1424.6621323,1,2,9,0,0,2026-12-11T00:00:00.000Z-->

- lexical scope ::@:: Visible `given` instances in the lexical scope, including inherited, imported and defined instances. <!--SR:!fsrs,2030-06-09T00:00:00.000Z,1309,1308.66035919,1,2,9,0,0,2026-11-08T00:00:00.000Z!2027-01-29,350,349-->
- companion objects ::@:: Companion objects of `T`, its super-classes, its type arguments, super-classes of its type arguments, etc. <!--SR:!fsrs,2030-11-27T00:00:00.000Z,1441,1440.55400055,1,2,9,0,0,2026-12-17T00:00:00.000Z!fsrs,2029-10-31T00:00:00.000Z,1122,1122.43990816,1,2,9,0,0,2026-10-05T00:00:00.000Z-->
- enclosing objects ::@:: For inner classes, outer enclosing objects. <!--SR:!2027-01-30,351,349!fsrs,2030-09-01T00:00:00.000Z,1373,1372.8358637,1,2,9,0,0,2026-11-28T00:00:00.000Z-->

{@{This mechanism}@} allows {@{libraries}@} to provide {@{default behaviours}@} that can be {@{overridden locally without changing every call site}@}. <!--SR:!fsrs,2030-12-27T00:00:00.000Z,1464,1464.01820948,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2031-01-06T00:00:00.000Z,1472,1472.26293449,1,2,9,0,0,2026-12-26T00:00:00.000Z!fsrs,2030-06-28T00:00:00.000Z,1321,1320.72713296,1,2,9,0,0,2026-11-15T00:00:00.000Z!fsrs,2030-07-04T00:00:00.000Z,1329,1328.76280435,1,2,9,0,0,2026-11-13T00:00:00.000Z-->

If, after {@{searching the above scopes}@}, {@{more than one candidate exists}@}, the compiler selects {@{the _most specific_ one}@}. {@{A candidate is _more specific_ than another}@} when {@{at least one of the following 4 items hold}@}: \(annotation: 4 items: {@{lexical scope, hierarchy, subtyping, generic instance}@}\) <!--SR:!2026-12-27,324,349!fsrs,2029-09-04T00:00:00.000Z,1076,1076.22532725,1,2,9,0,0,2026-09-24T00:00:00.000Z!fsrs,2029-04-03T00:00:00.000Z,960,960.02764612,1,2,9,0,0,2026-08-17T00:00:00.000Z!2027-01-02,329,349!2027-06-04,457,391!2027-05-31,454,391-->

- specificity: lexical scope ::@:: A definition that is in a closer lexical scope is more specific; or <!--SR:!fsrs,2030-11-12T00:00:00.000Z,1429,1428.63743154,1,2,9,0,0,2026-12-14T00:00:00.000Z!fsrs,2030-06-18T00:00:00.000Z,1313,1312.68438221,1,2,9,0,0,2026-11-13T00:00:00.000Z-->
- specificity: hierarchy ::@:: A definition that is in a subclass is more specific than one that in a superclass. <!--SR:!fsrs,2028-07-21T00:00:00.000Z,672,672.22887022,2.49272837,2,9,0,0,2026-09-18T00:00:00.000Z!2027-01-29,350,349-->
- specificity: subtyping ::@:: A definition that has a type that is a subclass of the type of the other definition is more specific. <!--SR:!2027-01-02,329,349!2027-01-25,346,349-->
- specificity: generic instance ::@:: A definition that has a type that is a generic instance \(e.g. `Type[Int]`\) of the type of the other definition \(e.g. `Type[T]` where `T` is generic\) is more specific. <!--SR:!fsrs,2028-08-04T00:00:00.000Z,682,682.35993219,2.49272837,2,9,0,0,2026-09-22T00:00:00.000Z!2026-12-31,327,349-->

Thus you can provide {@{multiple `given`s}@} and rely on Scala's rules to pick {@{the appropriate one automatically}@}. <!--SR:!fsrs,2030-08-17T00:00:00.000Z,1361,1360.83635942,1,2,9,0,0,2026-11-25T00:00:00.000Z!2026-12-30,326,349-->

## type class

In Scala {@{a _type class_}@} is {@{a generic trait}@} that declares {@{operations for a type `A`}@} and is instantiated by {@{`given` definitions for particular types}@}. {@{The pattern}@} is inspired by {@{Haskell's type-class mechanism}@} but expressed in Scala through {@{contextual parameters (`using`) and implicit resolution}@}. <!--SR:!fsrs,2028-09-25T00:00:00.000Z,720,720.2031195,2.49272837,2,9,0,0,2026-10-06T00:00:00.000Z!fsrs,2030-08-22T00:00:00.000Z,1365,1364.83793445,1,2,9,0,0,2026-11-26T00:00:00.000Z!fsrs,2030-07-03T00:00:00.000Z,1325,1324.74576884,1,2,9,0,0,2026-11-16T00:00:00.000Z!fsrs,2028-07-28T00:00:00.000Z,677,677.29649533,2.49272837,2,9,0,0,2026-09-20T00:00:00.000Z!fsrs,2030-10-11T00:00:00.000Z,1405,1404.76144464,1,2,9,0,0,2026-12-06T00:00:00.000Z!2026-12-31,327,349!fsrs,2030-12-26T00:00:00.000Z,1463,1462.91890579,1,2,9,0,0,2026-12-24T00:00:00.000Z-->

{@{Type classes}@} turn {@{a type into a value}@} by providing {@{a trait and concrete instances}@}. They enable {@{_ad-hoc polymorphism_}@}: {@{different implementations}@} for {@{different types}@}. <!--SR:!fsrs,2030-07-08T00:00:00.000Z,1329,1328.76280435,1,2,9,0,0,2026-11-17T00:00:00.000Z!fsrs,2030-11-05T00:00:00.000Z,1425,1424.6621323,1,2,9,0,0,2026-12-11T00:00:00.000Z!2027-01-18,339,349!fsrs,2030-08-27T00:00:00.000Z,1369,1368.83776698,1,2,9,0,0,2026-11-27T00:00:00.000Z!2027-01-21,342,349!fsrs,2030-08-27T00:00:00.000Z,1369,1368.83776698,1,2,9,0,0,2026-11-27T00:00:00.000Z-->

{@{Other languages}@} adopt {@{similar concepts}@}: {@{Haskell}@}'s {@{built-in type classes}@}, {@{Rust}@}'s {@{traits}@}, and {@{emerging features}@} in {@{Agda, Lean, and OCaml}@}. In {@{Scala}@} {@{the mechanism is realized}@} through {@{contextual parameters (`using`) and implicit resolution}@}, giving programmers {@{fine-grained control over polymorphic behaviour}@}. <!--SR:!fsrs,2030-06-08T00:00:00.000Z,1305,1304.63448952,1,2,9,0,0,2026-11-11T00:00:00.000Z!fsrs,2030-08-02T00:00:00.000Z,1349,1348.82166006,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2030-12-27T00:00:00.000Z,1464,1464.01820948,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2030-09-26T00:00:00.000Z,1393,1392.80167216,1,2,9,0,0,2026-12-03T00:00:00.000Z!fsrs,2030-06-04T00:00:00.000Z,1305,1304.63448952,1,2,9,0,0,2026-11-07T00:00:00.000Z!fsrs,2030-06-28T00:00:00.000Z,1321,1320.72713296,1,2,9,0,0,2026-11-15T00:00:00.000Z!2027-01-24,345,349!fsrs,2030-10-11T00:00:00.000Z,1405,1404.76144464,1,2,9,0,0,2026-12-06T00:00:00.000Z!2026-12-28,325,349!2027-01-24,345,349!2027-01-22,343,349!2027-01-31,352,349-->

### type class pattern

To {@{declare a "type class"}@} in Scala, use {@{`trait`}@}: <!--SR:!fsrs,2030-10-26T00:00:00.000Z,1417,1416.70671475,1,2,9,0,0,2026-12-09T00:00:00.000Z!fsrs,2030-09-21T00:00:00.000Z,1389,1388.81181426,1,2,9,0,0,2026-12-02T00:00:00.000Z-->

> [!example] __type class definition__
>
> To {@{declare a "type class"}@} in Scala, use {@{`trait`}@}:
>
> ```Scala
> trait Ordering[A]:
>   def compare(x: A, y: A): Int
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{A `given` instance}@} supplies {@{the implementation for a concrete type}@}: <!--SR:!fsrs,2030-11-27T00:00:00.000Z,1441,1440.55400055,1,2,9,0,0,2026-12-17T00:00:00.000Z!fsrs,2030-06-19T00:00:00.000Z,1317,1316.706566,1,2,9,0,0,2026-11-10T00:00:00.000Z-->

> [!example] __type class implementation__
>
> {@{A `given` instance}@} supplies {@{the implementation for a concrete type}@}:
>
> ```Scala
> given orderingInt: Ordering[Int] with
>   def compare(x: Int, y: Int) =
>     if x < y then -1 else if x > y then 1 else 0
> given orderingString: Ordering[String] with
>   def compare(s: String, t: String) = s.compareTo(t)
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

With {@{such `given` instances}@} in scope {@{a polymorphic method}@} can be written: <!--SR:!2027-01-01,328,349!2026-12-28,325,349-->

> [!example] __type class implementation__
>
> With {@{such `given` instances}@} in scope {@{a polymorphic method}@} can be written:
>
> ```Scala
> def sort[A](xs: List[A])(using ord: Ordering[A]): List[A] =
>   xs.sorted // uses `ord` for comparison
> ```
>
> {@{The compiler}@} resolves {@{the appropriate `Ordering[A]` at compile time}@}. <!--SR:!2026-12-31,327,349!fsrs,2029-10-08T00:00:00.000Z,1103,1103.2172026,1,2,9,0,0,2026-10-01T00:00:00.000Z!fsrs,2030-12-28T00:00:00.000Z,1465,1465.45009169,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2030-09-11T00:00:00.000Z,1381,1380.82721279,1,2,9,0,0,2026-11-30T00:00:00.000Z-->

### retroactive extension

{@{A type class}@} can be {@{implemented for a data type}@} without {@{modifying its definition}@}. For example, {@{a rational number type}@}: <!--SR:!fsrs,2030-09-06T00:00:00.000Z,1377,1376.83234312,1,2,9,0,0,2026-11-29T00:00:00.000Z!2027-01-29,350,349!fsrs,2030-07-03T00:00:00.000Z,1325,1324.74576884,1,2,9,0,0,2026-11-16T00:00:00.000Z!fsrs,2030-06-24T00:00:00.000Z,1321,1320.72713296,1,2,9,0,0,2026-11-11T00:00:00.000Z-->

> [!example] __retroactively extending `Rational`__
>
> {@{A type class}@} can be {@{implemented for a data type}@} without {@{modifying its definition}@}. For example, {@{a rational number type}@}:
>
> ```Scala
> case class Rational(num: Int, denom: Int)
>
> given rationalOrdering: Ordering[Rational] with
>   def compare(x: Rational, y: Rational) =
>     val xn = x.num * y.denom
>     val yn = y.num * x.denom
>     if xn < yn then -1 else if xn > yn then 1 else 0
> ```
>
> Now {@{`Rational` values}@} can be {@{sorted or compared using the same generic machinery \(e.g. `sort`\)}@}. Note {@{the definition of `Rational`}@} does not {@{need to be modified}@}. <!--SR:!2027-04-04,406,370!2027-04-06,408,370!2027-04-04,405,370!2027-04-02,405,370!2027-03-09,384,368!2027-03-25,397,368!2027-02-08,362,368!2027-02-06,361,368-->

### extension methods

{@{A type-class trait}@} may declare {@{_extension methods_}@} that become {@{available when an instance is in scope}@}: <!--SR:!fsrs,2030-09-21T00:00:00.000Z,1389,1388.81181426,1,2,9,0,0,2026-12-02T00:00:00.000Z!fsrs,2030-08-02T00:00:00.000Z,1349,1348.82166006,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2031-01-05T00:00:00.000Z,1471,1470.83733083,1,2,9,0,0,2026-12-26T00:00:00.000Z-->

> [!example] __type class extension methods__
>
> {@{A type-class trait}@} may declare {@{_extension methods_}@} that become {@{available when an instance is in scope}@}:
>
> ```Scala
> trait Ordering[A]:
>   def compare(x: A, y: A): Int
>   extension (x: A)
>     def <(y: A)   = compare(x, y) < 0
>     def <=(y: A)  = compare(x, y) <= 0
>     def >(y: A)   = compare(x, y) > 0
>     def >=(y: A)  = compare(x, y) >= 0
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2027-01-25T00:00:00.000Z,32,32.01322223,1,2,2,0,0,2026-12-24T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

With {@{an `Ordering[T]` in scope}@} one can {@{write}@}: <!--SR:!fsrs,2029-10-22T00:00:00.000Z,1115,1114.75652523,1,2,9,0,0,2026-10-03T00:00:00.000Z!fsrs,2030-12-27T00:00:00.000Z,1464,1464.34491303,1,2,9,0,0,2026-12-24T00:00:00.000Z-->

> [!example] __type class extension methods usage__
>
> With {@{an `Ordering[T]` in scope}@} one can {@{write}@}:
>
> ```Scala
> def merge[T](xs: List[T], ys: List[T])(using ord: Ordering[T]): List[T] =
>   (xs, ys) match {
>     case (Nil, _) => ys
>     case (_, Nil) => xs
>     case (x :: xs1, y :: ys1) =>
>       if x < y then x :: merge(xs1, ys)
>       else y :: merge(xs, ys1)
>   }
> ```
>
> No {@{explicit import of the instance `Ordering[T]`}@} is {@{required}@}; {@{the extension method `<`}@} is resolved {@{via the implicit `Ordering[T]`}@}. <!--SR:!2027-04-03,406,370!2027-04-05,407,370!2027-04-06,407,370!2027-04-11,412,370!2027-02-24,373,368!2027-03-08,383,368-->

### type class in other languages

{@{Haskell}@} treats {@{type classes}@} as {@{a first-class feature of the language}@}.  {@{The standard library}@} defines {@{an `Ordering` data type}@} ({@{`data Ordering = LT | EQ | GT`}@}) and declares {@{the class}@} <!--SR:!2027-01-27,348,349!2027-01-02,329,349!2027-01-27,348,349!fsrs,2030-09-11T00:00:00.000Z,1381,1380.82721279,1,2,9,0,0,2026-11-30T00:00:00.000Z!2027-01-28,349,349!fsrs,2030-12-06T00:00:00.000Z,1448,1448.49055385,1,2,9,0,0,2026-12-19T00:00:00.000Z!fsrs,2028-01-21T00:00:00.000Z,493,492.57579613,5.00637887,2,9,0,0,2026-09-15T00:00:00.000Z-->

> [!example] __type class in Haskell__
>
> {@{The standard library}@} defines {@{an `Ordering` data type}@} ({@{`data Ordering = LT | EQ | GT`}@}) and declares {@{the class}@}
>
> ```Haskell
> class Ord a where
>     compare :: a -> a -> Int
> ```
>
> {@{`class Ord`}@} specifies {@{how values of any type `a` can be compared}@}. <!--SR:!2027-04-07,408,370!2027-03-12,388,370!2027-03-27,399,370!2027-03-25,397,370!2027-03-21,394,370!2027-03-11,387,370-->

{@{`class Ord`}@} specifies {@{how values of any type `a` can be compared}@}. Because {@{the mechanism is built-in}@}, Haskell's {@{type-class system}@} is {@{simpler to reason about}@} than Scala's {@{more general contextual parameters}@}. <!--SR:!2027-04-02,404,371!2027-03-22,395,371!2027-04-12,413,371!fsrs,2030-10-25T00:00:00.000Z,1401,1401.37558726,1,2,9,0,0,2026-12-24T00:00:00.000Z!2027-04-10,411,371!2027-03-23,396,371-->

{@{Modern systems such as Rust}@} have adopted {@{an analogous construct}@}: the language offers {@{_traits_}@}, which are {@{essentially type classes}@}. {@{A typical Rust trait}@} that {@{mirrors `Ord`}@} looks like: <!--SR:!fsrs,2030-12-27T00:00:00.000Z,1464,1464.34491303,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2030-09-06T00:00:00.000Z,1377,1376.83234312,1,2,9,0,0,2026-11-29T00:00:00.000Z!fsrs,2028-08-03T00:00:00.000Z,756,756.20650093,1,2,8,0,0,2026-07-09T00:00:00.000Z!2027-01-29,350,349!fsrs,2030-07-29T00:00:00.000Z,1349,1348.82166006,1,2,9,0,0,2026-11-18T00:00:00.000Z!2027-01-22,343,349-->

> [!example] __type class in Rust__
>
> {@{A typical Rust trait}@} that {@{mirrors `Ord`}@} looks like:
>
> ```Rust
> pub trait Ord: Eq + PartialOrd {
>     fn cmp(&self, other: &Self) -> Ordering;
> }
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{The syntax in Rust}@} is {@{slightly different}@} but {@{the concept remains the same}@}—defining {@{a set of operations}@} that can be {@{implemented for many distinct types}@}. <!--SR:!2027-01-02,329,349!fsrs,2028-07-18T00:00:00.000Z,670,669.69339296,2.49272837,2,9,0,0,2026-09-17T00:00:00.000Z!fsrs,2029-10-17T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-10-02T00:00:00.000Z!fsrs,2030-10-26T00:00:00.000Z,1417,1416.70671475,1,2,9,0,0,2026-12-09T00:00:00.000Z!2027-01-25,346,349-->

{@{Other functional and dependently-typed languages}@} are moving {@{toward a similar approach}@}.  {@{Agda, Lean, and soon OCaml}@} provide {@{general _contextual parameters_ or equivalent mechanisms}@} that allow {@{programmers to encode type-class-like behaviour}@} in a manner analogous to {@{Scala's `given` instances}@}.  {@{These systems}@} combine the expressiveness of {@{Haskell's type classes with Scala-style contextual resolution}@}, enabling {@{conditional polymorphism across a wide range of types}@}. <!--SR:!fsrs,2030-09-11T00:00:00.000Z,1381,1380.82721279,1,2,9,0,0,2026-11-30T00:00:00.000Z!2027-01-31,352,349!fsrs,2029-10-17T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-10-02T00:00:00.000Z!fsrs,2028-09-25T00:00:00.000Z,720,720.2031195,2.49272837,2,9,0,0,2026-10-06T00:00:00.000Z!2027-01-27,348,349!2027-01-29,350,349!fsrs,2030-06-09T00:00:00.000Z,1309,1308.66035919,1,2,9,0,0,2026-11-08T00:00:00.000Z!2027-01-30,351,349!fsrs,2030-10-05T00:00:00.000Z,1401,1400.77653742,1,2,9,0,0,2026-12-04T00:00:00.000Z-->

## monoid example

{@{Monoids extend semigroups}@} by adding {@{a neutral element _unit_}@}. A simple {@{Scala definition}@} is <!--SR:!fsrs,2028-05-30T09:59:03.591Z,716,716.27385924,1,2,8,0,0,2026-06-14T09:59:03.591Z!fsrs,2028-04-07T05:19:00.100Z,672,671.91009258,1,2,8,0,0,2026-06-05T05:19:00.100Z!fsrs,2028-04-10T05:18:10.400Z,675,675.06725437,1,2,8,0,0,2026-06-05T05:18:10.400Z-->

> [!example] __monoid trait__
>
> {@{The monoid interface}@} extends {@{the semigroup}@} and declares {@{an abstract `unit`}@}.
>
> ```Scala
> trait Monoid[T] extends SemiGroup[T]:
>   def unit: T
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{The standard list reduction `reduce`}@} can be rewritten using {@{a monoid instance}@}, making use of {@{the neutral element `unit`}@}: <!--SR:!fsrs,2028-04-12T05:15:39.095Z,677,676.62994752,1,2,8,0,0,2026-06-05T05:15:39.095Z!fsrs,2028-04-13T05:15:41.006Z,678,678.1822466,1,2,8,0,0,2026-06-05T05:15:41.006Z!fsrs,2028-05-29T09:59:00.359Z,715,714.69996373,1,2,8,0,0,2026-06-14T09:59:00.359Z-->

> [!example] __monoid‑aware reduce__
>
> Uses {@{the monoid’s `unit`}@} as {@{initial value}@}, so {@{empty lists are handled}@}.
>
> ```Scala
> def reduce[T: Monoid](xs: List[T]): T =
>   xs.reduceLeft(Monoid[T].unit)(_.combine(_))
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

With {@{a _context bound_ (`T: Monoid`)}@} and {@{the companion object}@} we avoid passing {@{the instance (`Monoid[T]`) explicitly}@}. <!--SR:!fsrs,2028-05-29T09:58:26.971Z,715,714.69996373,1,2,8,0,0,2026-06-14T09:58:26.971Z!fsrs,2028-05-26T09:59:05.873Z,712,711.52185524,1,2,8,0,0,2026-06-14T09:59:05.873Z!fsrs,2028-04-08T05:13:44.553Z,673,673.49403934,1,2,8,0,0,2026-06-05T05:13:44.553Z-->

A type may have {@{several monoid instances}@}, e.g. {@{`Int`}@} with {@{addition or multiplication}@}: <!--SR:!fsrs,2028-04-13T05:19:14.739Z,678,678.1822466,1,2,8,0,0,2026-06-05T05:19:14.739Z!fsrs,2028-04-13T05:18:41.452Z,678,678.1822466,1,2,8,0,0,2026-06-05T05:18:41.452Z!fsrs,2028-04-12T05:19:21.236Z,677,676.62994752,1,2,8,0,0,2026-06-05T05:19:21.236Z-->

> [!example] __integer monoids__
>
> {@{Two given instances for `Int`}@}: one for {@{sum, one for product}@}.
>
> ```Scala
> given sumMonoid: Monoid[Int] with
>   extension (x: Int) def combine(y: Int): Int = x + y
>   def unit: Int = 0
> given prodMonoid: Monoid[Int] with
>   extension (x: Int) def combine(y: Int): Int = x * y
>   def unit: Int = 1
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

Using these, {@{`sum` and `product`}@} are defined by supplying {@{the appropriate instance to `reduce`}@}: <!--SR:!fsrs,2028-04-07T05:19:08.236Z,672,671.91009258,1,2,8,0,0,2026-06-05T05:19:08.236Z!fsrs,2028-04-13T05:18:51.775Z,678,678.1822466,1,2,8,0,0,2026-06-05T05:18:51.775Z-->

> [!example] __sum and product__
>
> {@{Calls `reduce`}@} with {@{the chosen monoid}@} to implement {@{`sum` and `product`}@}.
>
> ```Scala
> def sum(xs: List[Int]): Int   = reduce(xs)(using sumMonoid)
> def product(xs: List[Int]): Int = reduce(xs)(using prodMonoid)
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{Omitting the `using` clause}@} leads to {@{an _ambiguity_ error}@} because {@{both instances (`sumMonoid` and `prodMonoid`) are in scope}@}. The expression {@{`reduce(xs)(using sumMonoid)`}@} showcases {@{_context_—the implicit search that supplies the correct monoid}@}. If {@{no instance is found or multiple exist}@}, {@{compilation fails}@}, enforcing the rule that each type has {@{at most one lawful monoid per program fragment}@}. <!--SR:!fsrs,2028-04-10T05:14:24.056Z,675,675.06725437,1,2,8,0,0,2026-06-05T05:14:24.056Z!fsrs,2028-04-29T05:18:48.789Z,694,694.12578032,1,2,8,0,0,2026-06-05T05:18:48.789Z!fsrs,2028-04-02T05:19:26.441Z,667,667.09117179,1,2,8,0,0,2026-06-05T05:19:26.441Z!fsrs,2028-04-25T08:12:33.684Z,688,687.7179261,1,2,8,0,0,2026-06-07T08:12:33.684Z!fsrs,2028-05-27T09:59:02.787Z,713,713.11608358,1,2,8,0,0,2026-06-14T09:59:02.787Z!fsrs,2028-04-13T05:18:53.682Z,678,678.1822466,1,2,8,0,0,2026-06-05T05:18:53.682Z!fsrs,2028-04-19T01:15:16.707Z,683,682.95260147,1,2,8,0,0,2026-06-06T01:15:16.707Z!fsrs,2028-04-28T05:19:09.552Z,693,692.55677493,1,2,8,0,0,2026-06-05T05:19:09.552Z-->

{@{A monoid}@} must satisfy {@{the associativity law `x.combine(y).combine(z) == x.combine(y.combine(z))` and the identity laws `unit.combine(x) == x  &&  x.combine(unit) == x`}@}. These laws guarantee that {@{`reduce` behaves consistently}@}, e.g. for {@{empty lists}@} it returns {@{the neutral element}@} and for {@{non‑empty lists}@} it equals {@{the left fold using the monoid’s combine}@}. {@{The same pattern applies}@} to other algebraic structures such as {@{_groups_ or _monads_}@}, where a type class encodes {@{the operations and their laws}@}. <!--SR:!fsrs,2028-05-26T09:59:08.607Z,712,711.52185524,1,2,8,0,0,2026-06-14T09:59:08.607Z!fsrs,2028-04-19T01:15:16.122Z,683,682.95260147,1,2,8,0,0,2026-06-06T01:15:16.122Z!fsrs,2028-04-08T05:22:17.786Z,673,673.49403934,1,2,8,0,0,2026-06-05T05:22:17.786Z!fsrs,2028-05-02T05:19:19.825Z,697,697.23354019,1,2,8,0,0,2026-06-05T05:19:19.825Z!fsrs,2028-04-08T05:19:16.667Z,673,673.49403934,1,2,8,0,0,2026-06-05T05:19:16.667Z!fsrs,2028-05-27T09:58:26.243Z,713,713.11608358,1,2,8,0,0,2026-06-14T09:58:26.243Z!fsrs,2028-04-26T05:19:20.473Z,691,690.97745078,1,2,8,0,0,2026-06-05T05:19:20.473Z!fsrs,2028-04-04T05:15:59.868Z,669,668.70887473,1,2,8,0,0,2026-06-05T05:15:59.868Z!fsrs,2028-05-29T09:58:19.829Z,715,714.69996373,1,2,8,0,0,2026-06-14T09:58:19.829Z!fsrs,2028-04-05T05:18:56.066Z,670,670.31506812,1,2,8,0,0,2026-06-05T05:18:56.066Z-->

## context management

{@{There are two major ways}@} to use {@{Scala context}@}: {@{type classes and providing execution context}@}. Above, we have focused on {@{type classes}@}, which are about {@{_type_ instances of generic traits}@}. To use an instance, {@{a contextual parameter}@} is required: <!--SR:!fsrs,2028-05-02T05:18:52.822Z,697,697.23354019,1,2,8,0,0,2026-06-05T05:18:52.822Z!fsrs,2028-04-02T05:19:22.463Z,667,667.09117179,1,2,8,0,0,2026-06-05T05:19:22.463Z!fsrs,2028-04-08T05:15:58.246Z,673,673.49403934,1,2,8,0,0,2026-06-05T05:15:58.246Z!fsrs,2028-04-19T01:15:14.947Z,683,682.95260147,1,2,8,0,0,2026-06-06T01:15:14.947Z!fsrs,2028-05-02T05:18:11.443Z,697,697.23354019,1,2,8,0,0,2026-06-05T05:18:11.443Z!fsrs,2028-05-29T09:59:07.467Z,715,714.69996373,1,2,8,0,0,2026-06-14T09:59:07.467Z-->

> [!example] __using a contextual parameter__
>
> {@{Type classes}@} are about {@{_type_ instances of generic traits}@}. To use an instance, {@{a contextual parameter}@} is required:
>
> ```Scala
> def foo[T](x: T)(using ev: TC[T]) = …
> ```
>
> Here `ev` supplies {@{the concrete implementation of the type class `TC`}@}. {@{Contextual parameters}@} are {@{values, not types}@}; they are looked up at {@{call site}@}. <!--SR:!fsrs,2028-04-05T05:18:46.305Z,670,670.31506812,1,2,8,0,0,2026-06-05T05:18:46.305Z!fsrs,2028-05-26T09:58:09.758Z,712,711.52185524,1,2,8,0,0,2026-06-14T09:58:09.758Z!fsrs,2028-03-31T05:22:24.198Z,665,665.4617586,1,2,8,0,0,2026-06-05T05:22:24.198Z!fsrs,2028-05-27T09:58:18.023Z,713,713.11608358,1,2,8,0,0,2026-06-14T09:58:18.023Z!fsrs,2028-05-02T05:23:00.301Z,697,697.23354019,1,2,8,0,0,2026-06-05T05:23:00.301Z!fsrs,2028-04-05T05:18:50.426Z,670,670.31506812,1,2,8,0,0,2026-06-05T05:18:50.426Z!fsrs,2028-04-05T05:19:17.993Z,670,670.31506812,1,2,8,0,0,2026-06-05T05:19:17.993Z-->

In contrast, {@{an execution context}@} usually abstracts over {@{a simple type}@}, and provides information needed to {@{execute the current code}@}. Intuitively, {@{_type classes_, implemented using Scala contexts}@}, provide {@{_type-level_ information}@}, while {@{_execution contexts_, also implemented using Scala contexts}@}, provide {@{_runtime-level_ information}@}. <!--SR:!fsrs,2028-04-25T08:12:32.607Z,688,687.7179261,1,2,8,0,0,2026-06-07T08:12:32.607Z!fsrs,2028-05-27T09:59:09.174Z,713,713.11608358,1,2,8,0,0,2026-06-14T09:59:09.174Z!fsrs,2028-04-07T05:13:45.615Z,672,671.91009258,1,2,8,0,0,2026-06-05T05:13:45.615Z!fsrs,2028-04-28T05:14:25.174Z,693,692.55677493,1,2,8,0,0,2026-06-05T05:14:25.174Z!fsrs,2028-05-26T09:58:10.918Z,712,711.52185524,1,2,8,0,0,2026-06-14T09:58:10.918Z!fsrs,2028-04-12T05:19:15.687Z,677,676.62994752,1,2,8,0,0,2026-06-05T05:19:15.687Z!fsrs,2028-04-25T08:12:31.731Z,688,687.7179261,1,2,8,0,0,2026-06-07T08:12:31.731Z-->

### execution contexts

An example where {@{execution contexts become useful}@} is {@{parallel runtimes}@}. Parallel runtimes need {@{schedulers}@}. {@{A scheduler}@} is represented by {@{the type `ExecutionContext`}@}. {@{A default instance}@} is usually declared as <!--SR:!fsrs,2028-04-28T05:14:27.823Z,693,692.55677493,1,2,8,0,0,2026-06-05T05:14:27.823Z!fsrs,2028-04-13T05:14:15.937Z,678,678.1822466,1,2,8,0,0,2026-06-05T05:14:15.937Z!fsrs,2028-05-26T09:58:52.519Z,712,711.52185524,1,2,8,0,0,2026-06-14T09:58:52.519Z!fsrs,2028-05-30T09:59:08.003Z,716,716.27385924,1,2,8,0,0,2026-06-14T09:59:08.003Z!fsrs,2028-04-13T05:19:23.049Z,678,678.1822466,1,2,8,0,0,2026-06-05T05:19:23.049Z!fsrs,2028-04-08T05:19:25.499Z,673,673.49403934,1,2,8,0,0,2026-06-05T05:19:25.499Z-->

> [!example] __default execution context__
>
> Parallel runtimes need {@{schedulers}@}. {@{A scheduler}@} is represented by {@{the type `ExecutionContext`}@}. {@{A default instance}@} is usually declared as
>
> ```Scala
> given global: ExecutionContext = ForkJoinPool.commonPool()
> ```
>
> {@{The scheduler pool}@} is {@{lazily initialised on first use}@}. <!--SR:!fsrs,2028-05-01T05:22:59.115Z,696,695.68464888,1,2,8,0,0,2026-06-05T05:22:59.115Z!fsrs,2028-04-19T01:15:18.770Z,683,682.95260147,1,2,8,0,0,2026-06-06T01:15:18.770Z!fsrs,2028-04-05T05:19:10.971Z,670,670.31506812,1,2,8,0,0,2026-06-05T05:19:10.971Z!fsrs,2028-05-01T05:18:09.479Z,696,695.68464888,1,2,8,0,0,2026-06-05T05:18:09.479Z!fsrs,2028-04-29T05:19:18.999Z,694,694.12578032,1,2,8,0,0,2026-06-05T05:19:18.999Z!fsrs,2028-05-01T05:18:59.100Z,696,695.68464888,1,2,8,0,0,2026-06-05T05:18:59.100Z-->

{@{Functions that run asynchronous code}@} take it as {@{a contextual parameter}@}: <!--SR:!fsrs,2028-04-10T05:14:16.844Z,675,675.06725437,1,2,8,0,0,2026-06-05T05:14:16.844Z!fsrs,2028-04-07T05:19:24.686Z,672,671.91009258,1,2,8,0,0,2026-06-05T05:19:24.686Z-->

> [!example] __passing an execution context__
>
> {@{Functions that run asynchronous code}@} take it as {@{a contextual parameter}@}:
>
> ```Scala
> def processItems(items: List[Int])(using ec: ExecutionContext): Unit = ...
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{The same mechanism}@} propagates {@{the context through a call chain without having to thread the value explicitly}@}. When {@{specific code needs to use a specialized `ExecutionContext`}@}, {@{declaring another `given` instance}@} can be used to override {@{the `global` instance}@}. <!--SR:!fsrs,2028-05-27T09:58:08.762Z,713,713.11608358,1,2,8,0,0,2026-06-14T09:58:08.762Z!fsrs,2028-05-30T09:58:53.255Z,716,716.27385924,1,2,8,0,0,2026-06-14T09:58:53.255Z!fsrs,2028-05-27T09:58:25.317Z,713,713.11608358,1,2,8,0,0,2026-06-14T09:58:25.317Z!fsrs,2028-05-27T09:57:41.836Z,713,713.11608358,1,2,8,0,0,2026-06-14T09:57:41.836Z!fsrs,2028-05-26T09:59:05.101Z,712,711.52185524,1,2,8,0,0,2026-06-14T09:59:05.101Z-->

Another example is {@{an expression language}@} carrying {@{its own _environment_ as a contextual value}@}. <!--SR:!fsrs,2028-04-23T05:14:19.828Z,688,687.78683449,1,2,8,0,0,2026-06-05T05:14:19.828Z!fsrs,2028-05-30T09:58:22.833Z,716,716.27385924,1,2,8,0,0,2026-06-14T09:58:22.833Z-->

> [!example] __expression language environment__
>
> Another example is {@{an expression language}@} carrying {@{its own _environment_ as a contextual value}@}.
>
> ```Scala
> enum Expr:
>   case Number(n: Int)
>   case Sum(x, y: Expr)
>   case Prod(x, y: Expr)
>   case Var(name: String)
>   case Let(name: String, rhs: Expr, body: Expr)
>
> def eval(e: Expr): Int =
>   def recur(e: Expr)(using env: Map[String, Int]): Int = e match
>     case Number(n)            => n
>     case Sum(x, y)             => recur(x) + recur(y)
>     case Prod(x, y)            => recur(x) * recur(y)
>     case Var(name)             => env(name)
>     case Let(name, rhs, body)  =>
>       recur(body)(using env + (name -> recur(rhs)))
>   recur(e)(using Map.empty)
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{The `env` contextual parameter}@} is {@{implicitly supplied at each recursive call}@}; it represents {@{the current bindings of variables}@}. This pattern demonstrates how {@{contextual parameters can model mutable state that is scoped to a computation}@}, without {@{leaking it into the surrounding code}@}. <!--SR:!fsrs,2028-04-19T01:15:20.160Z,683,682.95260147,1,2,8,0,0,2026-06-06T01:15:20.160Z!fsrs,2028-05-30T09:59:11.794Z,716,716.27385924,1,2,8,0,0,2026-06-14T09:59:11.794Z!fsrs,2028-04-25T08:12:36.746Z,688,687.7179261,1,2,8,0,0,2026-06-07T08:12:36.746Z!fsrs,2028-04-12T05:18:55.066Z,677,676.62994752,1,2,8,0,0,2026-06-05T05:18:55.066Z!fsrs,2028-04-12T05:18:06.417Z,677,676.62994752,1,2,8,0,0,2026-06-05T05:18:06.417Z-->

### opaque type aliases for safety

{@{Using common types such as `Int` or `String`}@} as {@{global given instances}@} is {@{error‑prone}@}. Instead, {@{opaque types}@} hide {@{the underlying representation}@}: <!--SR:!fsrs,2028-04-25T08:12:34.395Z,688,687.7179261,1,2,8,0,0,2026-06-07T08:12:34.395Z!fsrs,2028-04-25T08:12:37.880Z,688,687.7179261,1,2,8,0,0,2026-06-07T08:12:37.880Z!fsrs,2028-04-07T05:18:12.531Z,672,671.91009258,1,2,8,0,0,2026-06-05T05:18:12.531Z!fsrs,2028-04-05T05:18:40.591Z,670,670.31506812,1,2,8,0,0,2026-06-05T05:18:40.591Z!fsrs,2028-05-26T09:58:28.435Z,712,711.52185524,1,2,8,0,0,2026-06-14T09:58:28.435Z-->

> [!example] __opaque type alias__
>
> {@{Using common types such as `Int` or `String`}@} as {@{global given instances}@} is {@{error‑prone}@}. Instead, {@{opaque types}@} hide {@{the underlying representation}@}:
>
> ```Scala
> object Conf:
>   opaque type Viewers = Set[String]
>   def create(v: Person*): Viewers = v.map(_.name).toSet
> ```
>
> Outside {@{the current scope (`Conf`)}@}, the alias is {@{an abstract type}@}; two different modules can declare {@{their own `Viewers` without clash}@}. <!--SR:!fsrs,2028-03-31T05:18:58.016Z,665,665.4617586,1,2,8,0,0,2026-06-05T05:18:58.016Z!fsrs,2028-04-23T05:14:18.878Z,688,687.78683449,1,2,8,0,0,2026-06-05T05:14:18.878Z!fsrs,2028-04-19T01:15:15.609Z,683,682.95260147,1,2,8,0,0,2026-06-06T01:15:15.609Z!fsrs,2028-04-25T08:12:35.449Z,688,687.7179261,1,2,8,0,0,2026-06-07T08:12:35.449Z!fsrs,2028-05-29T09:58:23.579Z,715,714.69996373,1,2,8,0,0,2026-06-14T09:58:23.579Z!fsrs,2028-04-08T05:22:00.970Z,673,673.49403934,1,2,8,0,0,2026-06-05T05:22:00.970Z!fsrs,2028-04-02T05:18:57.000Z,667,667.09117179,1,2,8,0,0,2026-06-05T05:18:57.000Z!fsrs,2028-04-24T05:22:19.286Z,689,689.38748874,1,2,8,0,0,2026-06-05T05:22:19.286Z-->

Outside {@{the current scope (`Conf`)}@}, the alias is {@{an abstract type}@}; two different modules can declare {@{their own `Viewers` without clash}@}. When {@{a function requires this context}@}, it declares {@{a contextual parameter}@}: <!--SR:!fsrs,2028-04-10T05:14:21.753Z,675,675.06725437,1,2,8,0,0,2026-06-05T05:14:21.753Z!fsrs,2028-05-08T01:15:21.395Z,702,701.98388208,1,2,8,0,0,2026-06-06T01:15:21.395Z!fsrs,2028-05-02T05:22:22.249Z,697,697.23354019,1,2,8,0,0,2026-06-05T05:22:22.249Z!fsrs,2028-05-08T01:15:19.416Z,702,701.98388208,1,2,8,0,0,2026-06-06T01:15:19.416Z!fsrs,2028-04-08T05:14:20.776Z,673,673.49403934,1,2,8,0,0,2026-06-05T05:14:20.776Z-->

> [!example] __contextual parameter with opaque type__
>
> When {@{a function requires this context}@}, it declares {@{a contextual parameter}@}:
>
> ```Scala
> def task(x: Int)(using v: Conf.Viewers): Boolean =
>   summon[Conf.Viewers].contains("Alice")
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

## implicit function types

{@{Scala's _using_ clauses}@} can be lifted into {@{first‑class values}@} by turning them into {@{implicit function types (`A ?=> B`)}@} <!--SR:!fsrs,2028-04-23T05:18:08.476Z,688,687.78683449,1,2,8,0,0,2026-06-05T05:18:08.476Z!fsrs,2028-04-05T05:19:12.916Z,670,670.31506812,1,2,8,0,0,2026-06-05T05:19:12.916Z!fsrs,2028-05-02T05:14:13.626Z,697,697.23354019,1,2,8,0,0,2026-06-05T05:14:13.626Z-->

A method that previously {@{required an explicit `using Viewers` argument}@} can now be written as {@{a method returning a value of type `Viewers ?=> List[Paper]`}@}. The compiler infers {@{the `using` argument automatically}@}, so callers still {@{need not pass it explicitly just as before}@}. <!--SR:!fsrs,2028-04-13T05:23:03.481Z,678,678.1822466,1,2,8,0,0,2026-06-05T05:23:03.481Z!fsrs,2028-05-01T05:15:56.473Z,696,695.68464888,1,2,8,0,0,2026-06-05T05:15:56.473Z!fsrs,2028-03-31T05:18:47.292Z,665,665.4617586,1,2,8,0,0,2026-06-05T05:18:47.292Z!fsrs,2028-04-04T05:16:00.502Z,669,668.70887473,1,2,8,0,0,2026-06-05T05:16:00.502Z-->

> [!example] __implicit function type__
>
> A method that previously {@{required an explicit `using Viewers` argument}@} can now be written as {@{a method returning a value of type `Viewers ?=> List[Paper]`}@}. The compiler infers {@{the `using` argument automatically}@}, so callers still {@{need not pass it explicitly just as before}@}.
>
> ```Scala
> def rankings: Viewers ?=> List[Paper]
> ```
>
> The expression `rankings` expands to {@{`rankings(using viewers)`}@}; {@{the implicit argument}@} is supplied by {@{the compiler}@}. <!--SR:!fsrs,2028-04-20T05:15:54.170Z,685,684.55219625,1,2,8,0,0,2026-06-05T05:15:54.170Z!fsrs,2028-04-10T05:18:07.736Z,675,675.06725437,1,2,8,0,0,2026-06-05T05:18:07.736Z!fsrs,2028-04-10T05:19:07.283Z,675,675.06725437,1,2,8,0,0,2026-06-05T05:19:07.283Z!fsrs,2028-04-13T05:22:27.948Z,678,678.1822466,1,2,8,0,0,2026-06-05T05:22:27.948Z!fsrs,2028-05-29T09:58:22.047Z,715,714.69996373,1,2,8,0,0,2026-06-14T09:58:22.047Z!fsrs,2028-04-04T05:19:27.428Z,669,668.70887473,1,2,8,0,0,2026-06-05T05:19:27.428Z!fsrs,2028-05-08T01:15:17.404Z,702,701.98388208,1,2,8,0,0,2026-06-06T01:15:17.404Z-->

Replacing {@{a method signature ending in `/* ... */ (using Viewers): T`}@} with {@{`/* ... */ : Viewed[T]` (where `type Viewed[T] = Viewers ?=> T`)}@} shortens {@{the syntax and keeps the same semantics}@}. <!--SR:!fsrs,2028-04-07T05:15:55.117Z,672,671.91009258,1,2,8,0,0,2026-06-05T05:15:55.117Z!fsrs,2028-05-27T09:59:06.627Z,713,713.11608358,1,2,8,0,0,2026-06-14T09:59:06.627Z!fsrs,2028-04-12T05:19:21.844Z,677,676.62994752,1,2,8,0,0,2026-06-05T05:19:21.844Z-->

> [!example] __type alias for context abstraction__
>
> Replacing {@{a method signature ending in `/* ... */ (using Viewers): T`}@} with {@{`/* ... */ : Viewed[T]` (where `type Viewed[T] = Viewers ?=> T`)}@} shortens {@{the syntax and keeps the same semantics}@}.
>
> ```Scala
> type Viewed[T] = Viewers ?=> T
> def rankings: Viewed[List[Paper]]
> ```
<!--SR:!fsrs,2027-01-25T00:00:00.000Z,32,32.01322223,1,2,2,0,0,2026-12-24T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

It trades {@{a term for a type}@}. Originally, the developer writes {@{the required implicit _type_ (`Viewers`)}@}, and {@{the compiler supplies the actual value}@}. Now with {@{implicit function types}@}, the developer writes {@{the _return type_ (`Viewed[List[Paper]]`)}@}, and the compiler {@{_additionally_ infers implicit function parameters before inferring its actual value}@}. <!--SR:!fsrs,2028-05-26T09:58:24.414Z,712,711.52185524,1,2,8,0,0,2026-06-14T09:58:24.414Z!fsrs,2028-04-29T05:18:42.229Z,694,694.12578032,1,2,8,0,0,2026-06-05T05:18:42.229Z!fsrs,2028-04-02T05:14:26.923Z,667,667.09117179,1,2,8,0,0,2026-06-05T05:14:26.923Z!fsrs,2028-04-21T05:22:20.239Z,686,686.17512362,1,2,8,0,0,2026-06-05T05:22:20.239Z!fsrs,2028-04-08T05:22:27.064Z,673,673.49403934,1,2,8,0,0,2026-06-05T05:22:27.064Z!fsrs,2028-04-23T05:14:23.042Z,688,687.78683449,1,2,8,0,0,2026-06-05T05:14:23.042Z-->
