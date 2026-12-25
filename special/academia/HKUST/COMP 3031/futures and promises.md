---
aliases:
  - COMP 3031 Scala futures and promises
  - COMP3031 Scala futures and promises
  - HKUST COMP 3031 Scala futures and promises
  - HKUST COMP3031 Scala futures and promises
  - Scala futures and promises
tags:
  - flashcard/active/special/academia/HKUST/COMP_3031/futures_and_promises
  - language/in/English
---

# Scala futures and promises

- HKUST COMP 3031

---

- see: [general/futures and promises](../../../../general/futures%20and%20promises.md)

{@{_Asynchronous programming_}@} lets a program start {@{a long‑running task on another thread and continue immediately}@}. In Scala this is expressed by {@{the __`Future`__ abstraction}@}, which represents {@{a value that may become available later, together with its eventual result or failure}@}. <!--SR:!fsrs,2029-11-27T00:00:00.000Z,1103,1103.2172026,1,2,9,0,0,2026-11-20T00:00:00.000Z!fsrs,2030-01-16T00:00:00.000Z,1134,1133.95119242,1,2,9,0,0,2026-12-09T00:00:00.000Z!fsrs,2029-09-17T00:00:00.000Z,1049,1049.13725568,1,2,9,0,0,2026-11-03T00:00:00.000Z!2027-01-23,293,330-->

## motivation

When a function has to wait {@{for an I/O operation or a remote service}@}, {@{blocking the current thread}@} would {@{waste resources and stall other work}@}. Futures allow the calling code to {@{proceed while the computation runs in parallel}@}, improving {@{responsiveness and throughput on multi‑core machines}@}. They also make it easier to express {@{concurrent workflows without explicit thread management}@}. <!--SR:!fsrs,2030-02-11T00:00:00.000Z,1153,1153.10014712,1,2,9,0,0,2026-12-16T00:00:00.000Z!fsrs,2029-11-22T00:00:00.000Z,1099,1099.36699517,1,2,9,0,0,2026-11-19T00:00:00.000Z!fsrs,2030-01-05T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-12-06T00:00:00.000Z!fsrs,2029-10-18T00:00:00.000Z,1072,1072.36160804,1,2,9,0,0,2026-11-11T00:00:00.000Z!fsrs,2029-09-27T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-11-05T00:00:00.000Z!fsrs,2029-10-08T00:00:00.000Z,1065,1064.62815785,1,2,9,0,0,2026-11-08T00:00:00.000Z-->

### continuation-passing style

A common early pattern is {@{_continuation-passing style_ (CPS), or more commonly known as _callback style_}@}. Instead of {@{returning a value}@}, a function takes {@{an extra argument – the continuation that consumes the result once it becomes available}@}. This transforms {@{the call chain into nested callbacks}@}: <!--SR:!fsrs,2029-10-12T00:00:00.000Z,1068,1068.495917,1,2,9,0,0,2026-11-09T00:00:00.000Z!fsrs,2029-12-07T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2029-10-03T00:00:00.000Z,1061,1060.7584061,1,2,9,0,0,2026-11-07T00:00:00.000Z!fsrs,2030-01-26T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-11T00:00:00.000Z-->

> [!example] __callback nesting__
>
> Instead of {@{returning a value}@}, a function takes {@{an extra argument – the continuation that consumes the result once it becomes available}@}. This transforms {@{the call chain into nested callbacks}@}:
>
> ```Scala
> def makeCoffee(done: Coffee => Unit): Unit = …
> def coffeeBreak(): Unit =
>   makeCoffee { c1 =>
>     drink(c1)
>     chatWithColleagues()
>   }
> ```
>
> The continuation {@{`c1 => ...` is invoked}@} when {@{the coffee is ready}@}. As {@{more asynchronous steps are added}@}, the code quickly becomes {@{hard to read and reason about}@}, causing {@{_callback hell_}@}. <!--SR:!2027-01-21,291,330!2026-12-28,272,330!fsrs,2028-11-06T00:00:00.000Z,713,712.65274453,2.49272837,2,9,0,0,2026-11-24T00:00:00.000Z!fsrs,2030-01-12T00:00:00.000Z,1130,1130.11601442,1,2,9,0,0,2026-12-09T00:00:00.000Z!2027-01-01,276,330!fsrs,2029-12-27T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-11-27T00:00:00.000Z!fsrs,2029-12-22T00:00:00.000Z,1122,1122.43990816,1,2,9,0,0,2026-11-26T00:00:00.000Z!fsrs,2028-10-22T00:00:00.000Z,703,702.57151752,2.49272837,2,9,0,0,2026-11-19T00:00:00.000Z-->

### drawbacks of CPS

Apart from being ugly to {@{compose asynchronous steps (_callback hell_)}@}, CPS inflates {@{type signatures}@}: {@{every function that participates in an async flow}@} must accept {@{a callback, turning simple `A => B` into `A => (B => Unit)`}@}. Callbacks also hide {@{the thread on which they run}@}; if a callback mutates {@{shared state without proper synchronization}@}, {@{race conditions can arise}@}. For example: <!--SR:!fsrs,2029-12-06T00:00:00.000Z,1110,1109.50126871,1,2,9,0,0,2026-11-22T00:00:00.000Z!2027-01-02,276,330!2027-01-24,294,330!fsrs,2030-03-15T00:00:00.000Z,1177,1177.01902368,1,2,9,0,0,2026-12-24T00:00:00.000Z!2027-01-01,275,330!fsrs,2030-03-15T00:00:00.000Z,1177,1177.01902368,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2030-01-17T00:00:00.000Z,1134,1133.95119242,1,2,9,0,0,2026-12-10T00:00:00.000Z-->

> [!example] __race condition in CPS__
>
> Callbacks also hide {@{the thread on which they run}@}; if a callback mutates {@{shared state without proper synchronization}@}, {@{race conditions can arise}@}. For example:
>
> ```Scala
> def makeCoffee(done: Coffee => Unit): Unit = …
>
> // two concurrent coffees that share mutable state
> var firstCoffee: Option[Coffee] = None
> val k = (c: Coffee) =>
>   firstCoffee match {
>     case None    => firstCoffee = Some(c)
>     case Some(other) => coffeesDone(c, other)
>   }
> makeCoffee(k); makeCoffee(k)          // race if the callbacks run on different threads
> ```
>
> Because `k` is executed {@{concurrently by two invocations of `makeCoffee`}@}, {@{the shared variable `firstCoffee`}@} can be {@{updated in any order}@}. <!--SR:!2027-01-22,293,330!fsrs,2030-02-21T00:00:00.000Z,1161,1160.74715681,1,2,9,0,0,2026-12-18T00:00:00.000Z!fsrs,2029-11-22T00:00:00.000Z,1099,1099.36699517,1,2,9,0,0,2026-11-19T00:00:00.000Z!fsrs,2029-12-16T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-12-01T00:00:00.000Z!2027-01-19,289,330!2027-01-01,275,330-->

Because `k` is executed {@{concurrently by two invocations of `makeCoffee`}@}, {@{the shared variable `firstCoffee`}@} can be {@{updated in any order}@}. Without synchronization, {@{the resulting read—write pairs}@} may be {@{inconsistent or even lost}@}, illustrating why {@{CPS code that mutates external state is fragile when run asynchronously}@}. <!--SR:!fsrs,2030-02-15T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-12-16T00:00:00.000Z!fsrs,2029-10-18T00:00:00.000Z,1072,1072.36160804,1,2,9,0,0,2026-11-11T00:00:00.000Z!fsrs,2030-01-26T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-11T00:00:00.000Z!2027-01-23,293,330!2027-01-23,294,330!2027-01-13,285,330-->

Moreover, {@{exceptions thrown inside callbacks}@} are not {@{caught by surrounding `try/catch` blocks unless explicitly handled inside the callback}@}. <!--SR:!fsrs,2030-01-26T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-11T00:00:00.000Z!2027-01-01,275,330-->

### CPS to direct style

{@{A `Future[T]`}@} can be seen as {@{a _direct_ representation of an asynchronous computation}@} that will {@{eventually produce a value of type `T`}@}. We can transform {@{a CPS function into one that returns a `Future`}@}. <!--SR:!2027-01-04,277,330!fsrs,2030-03-19T00:00:00.000Z,1181,1180.83166378,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2030-03-19T00:00:00.000Z,1181,1180.83166378,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2029-12-18T00:00:00.000Z,1119,1118.59914239,1,2,9,0,0,2026-11-25T00:00:00.000Z-->

> [!example] __CPS to `Future`__
>
> We start with {@{the CPS form}@}:
>
> ```Scala
> def program(a: A, k: B => Unit): Unit = …
> ```
>
> {@{Currying the continuation}@} gives:
>
> ```Scala
> def program(a: A): (B => Unit) => Unit = …
> ```
>
> By {@{introducing a type alias}@} we obtain:
>
> ```Scala
> type Future[+T] = (T => Unit) => Unit
> def program(a: A): Future[B] = …
> ```
>
> This is how one may obtain {@{`Future` in its most basic form}@}. <!--SR:!2027-04-03,344,350!2027-03-31,341,350!2027-04-04,345,350!2027-03-29,339,350-->

<!-- markdownlint MD028 -->

> [!example] __`Future` with error handling__
>
> And using {@{`Try[T]` instead of `T` as the future result}@}, {@{error handling}@} is built-in:
>
> ```Scala
> type Future[+T] = (Try[T] => Unit) => Unit
> def program(a: A): Future[B] = …
> ```
>
> Our `Future` can be further {@{improved in other ways}@}. In practice Scala provides {@{the `Future` trait}@}. <!--SR:!2027-04-06,347,351!2027-03-30,340,351!2027-04-07,348,351!2027-04-02,343,350-->

In practice Scala provides {@{the `Future` trait}@}, which extends {@{a function that accepts a callback}@} and offers {@{convenient combinators}@}. <!--SR:!2027-04-08,349,350!2027-04-01,342,350!2027-04-05,346,350-->

> [!example] __Scala Future API__
>
> In practice Scala provides {@{the `Future` trait}@}, which extends {@{a function that accepts a callback}@} and offers {@{convenient combinators}@}.
>
> ```Scala
> import scala.concurrent.{Future, ExecutionContext}
> implicit val ec: ExecutionContext = ExecutionContext.global
> def program(a: A): Future[B] =
>   Future { /* compute */ }
> ```
>
> {@{The `Future.apply` helper}@} hides {@{the CPS details}@}; {@{code written with `Future`}@} looks like {@{ordinary synchronous code but runs asynchronously}@}. <!--SR:!2027-01-24,294,330!fsrs,2030-01-22T00:00:00.000Z,1138,1137.78464757,1,2,9,0,0,2026-12-11T00:00:00.000Z!fsrs,2030-02-01T00:00:00.000Z,1145,1145.44606232,1,2,9,0,0,2026-12-14T00:00:00.000Z!fsrs,2029-09-06T00:00:00.000Z,1040,1039.96344033,1,2,9,0,0,2026-11-01T00:00:00.000Z!fsrs,2029-11-27T00:00:00.000Z,1103,1103.2172026,1,2,9,0,0,2026-11-20T00:00:00.000Z!fsrs,2029-11-12T00:00:00.000Z,1092,1091.66087084,1,2,9,0,0,2026-11-16T00:00:00.000Z!fsrs,2030-03-18T00:00:00.000Z,1180,1179.83367202,1,2,9,0,0,2026-12-24T00:00:00.000Z-->

Using {@{a `Future`}@} also gives {@{built‑in failure handling via `Try[T]`}@}, and combinators such as {@{`map`, `flatMap` and `onComplete`}@}. These facilities allow {@{composing several asynchronous steps without nesting callbacks or ugly error handling}@}, turning {@{the callback chain into fluent, readable pipelines}@}. <!--SR:!fsrs,2029-12-22T00:00:00.000Z,1122,1122.43990816,1,2,9,0,0,2026-11-26T00:00:00.000Z!2027-01-22,292,330!fsrs,2029-09-07T00:00:00.000Z,1041,1041.37962848,1,2,9,0,0,2026-11-01T00:00:00.000Z!2026-12-31,274,330!fsrs,2029-08-29T00:00:00.000Z,1034,1033.61384781,1,2,9,0,0,2026-10-30T00:00:00.000Z-->

## future

{@{A `Future[T]`}@} holds {@{a computation that will produce a value of type _T_ (or an exception)}@}. The library schedules {@{the task on an execution context}@} and the caller can register {@{callbacks that run when the future completes}@}. Because {@{the completion is asynchronous}@}, {@{`Future` offers combinators}@} such as {@{`map`, `flatMap`, and `zip`}@} to compose {@{independent computations without blocking}@}, and {@{`recover` and `recoverWith`}@} to {@{handle errors}@}. <!--SR:!2027-01-23,294,330!2027-01-15,286,330!2027-01-20,290,330!2027-01-01,276,330!2027-01-16,287,330!fsrs,2030-02-16T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-12-17T00:00:00.000Z!fsrs,2029-12-08T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-23T00:00:00.000Z!2026-12-27,271,330!fsrs,2029-12-08T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-23T00:00:00.000Z!fsrs,2030-01-05T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-12-06T00:00:00.000Z-->

> [!example] __Creating a Future__
>
> The following code creates {@{a future}@} that computes {@{the factorial of _n_ concurrently}@} (and actually {@{also in parallel using `ec`}@}):
>
> ```Scala
> import scala.concurrent._
> implicit val ec = ExecutionContext.global
> val fact: Future[Int] = Future { (1 to 10).product }
> ```
>
> The result can be {@{manipulated with `fact.map(_ + 1)`}@} or {@{awaited with `Await.result(fact, 5.seconds)`}@}. <!--SR:!fsrs,2029-12-18T00:00:00.000Z,1119,1118.59914239,1,2,9,0,0,2026-11-25T00:00:00.000Z!2027-01-19,290,330!2027-01-17,288,330!2027-01-02,276,330!fsrs,2029-10-28T00:00:00.000Z,1080,1080.08717202,1,2,9,0,0,2026-11-13T00:00:00.000Z-->

{@{The type signature of a non-concurrent pure function}@} is {@{`A => B`}@}. Returning {@{a future `Future[B]` instead of a plain value `B`}@} lifts the call into {@{asynchronous style}@}. <!--SR:!fsrs,2029-11-02T00:00:00.000Z,1084,1083.94697941,1,2,9,0,0,2026-11-14T00:00:00.000Z!fsrs,2029-10-12T00:00:00.000Z,1068,1068.495917,1,2,9,0,0,2026-11-09T00:00:00.000Z!fsrs,2030-02-05T00:00:00.000Z,1149,1149.27403969,1,2,9,0,0,2026-12-14T00:00:00.000Z!fsrs,2029-08-19T00:00:00.000Z,1026,1025.83973773,1,2,9,0,0,2026-10-28T00:00:00.000Z-->

## promise

{@{A `Promise[T]`}@} is {@{a writable container that can be completed once}@}. {@{The owning code}@} creates {@{a promise}@} and hands {@{its `Future` obtained from `Promise.future` to callers}@}; {@{another part of the program}@} completes {@{the promise, which automatically completes all awaiting futures}@}. This pattern decouples {@{the producer from the consumer}@} and makes it easy to {@{bridge legacy APIs}@}. <!--SR:!2027-01-19,289,330!2027-01-19,289,330!2027-01-20,291,330!2027-01-18,289,330!fsrs,2029-10-08T00:00:00.000Z,1065,1064.62815785,1,2,9,0,0,2026-11-08T00:00:00.000Z!2027-01-05,278,330!2027-01-21,292,330!2027-01-17,287,330!fsrs,2029-09-06T00:00:00.000Z,1040,1039.96344033,1,2,9,0,0,2026-11-01T00:00:00.000Z-->

> [!example] __`Promise` usage__
>
> {@{The owning code}@} creates {@{a promise}@} and hands {@{its `Future` obtained from `Promise.future` to callers}@}; {@{another part of the program}@} completes {@{the promise, which automatically completes all awaiting futures}@}.
>
> ```Scala
> def asyncAdd(x: Int, y: Int): Future[Int] =
>   val p: Promise[Int] = Promise()
>   asyncAddLegacy(x, y, result => p.success(x + y))
>   p.future
> ```
>
> {@{The promise}@} is completed {@{after `asyncAddLegacy` calls the provided callback}@}; {@{any future that has been obtained from `p`}@} will {@{receive the result}@}. <!--SR:!2027-01-22,293,330!2026-12-27,271,330!fsrs,2029-09-28T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-11-06T00:00:00.000Z!fsrs,2029-09-28T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-11-06T00:00:00.000Z!fsrs,2030-03-24T00:00:00.000Z,1184,1183.64577796,1,2,9,0,0,2026-12-26T00:00:00.000Z!2027-01-21,292,330!fsrs,2029-09-18T00:00:00.000Z,1049,1049.13725568,1,2,9,0,0,2026-11-04T00:00:00.000Z!fsrs,2030-01-27T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-12T00:00:00.000Z!2027-01-18,288,330-->

## transformations

`Future` offers {@{a small but expressive set of combinators}@} that lift {@{ordinary functions into the asynchronous world and compose several futures together}@}. The API is intentionally analogous to {@{the standard collection operations}@}, which makes reasoning {@{about pipelines straightforward}@}. These transformation operators let developers write {@{clear, linear‑looking code while still exploiting concurrency}@} (and {@{parallelism if the execution context is parallel}@}) and {@{failure handling}@} that `Future` provides. <!--SR:!fsrs,2029-12-16T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-12-01T00:00:00.000Z!fsrs,2029-10-17T00:00:00.000Z,1072,1072.36160804,1,2,9,0,0,2026-11-10T00:00:00.000Z!fsrs,2029-12-18T00:00:00.000Z,1119,1118.59914239,1,2,9,0,0,2026-11-25T00:00:00.000Z!2027-01-23,293,330!fsrs,2030-01-05T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-12-06T00:00:00.000Z!2027-01-22,293,330!fsrs,2029-08-29T00:00:00.000Z,1034,1033.61384781,1,2,9,0,0,2026-10-30T00:00:00.000Z-->

{@{`map`}@} applies {@{a pure function to the value produced by a `Future`}@}. If {@{the original future fails}@}, the resulting one {@{propagates the failure unchanged}@}. <!--SR:!fsrs,2030-02-06T00:00:00.000Z,1149,1149.27403969,1,2,9,0,0,2026-12-15T00:00:00.000Z!2027-01-13,285,330!2027-01-12,284,330!fsrs,2029-10-18T00:00:00.000Z,1072,1072.36160804,1,2,9,0,0,2026-11-11T00:00:00.000Z-->

> [!example] __`Future.map`__
>
> {@{`map`}@} applies {@{a pure function to the value produced by a `Future`}@}. If {@{the original future fails}@}, the resulting one {@{propagates the failure unchanged}@}.
>
> ```Scala
> def makeCoffee(): Future[Coffee] =
>   grindBeans().map(b => brew(b))
> ```
>
> {@{The `b` in the lambda}@} is supplied only after {@{the first future completes _successfully_}@}, and {@{any exception from `grindBeans` is automatically forwarded}@}. <!--SR:!2027-01-08,281,330!fsrs,2029-11-07T00:00:00.000Z,1088,1087.80493378,1,2,9,0,0,2026-11-15T00:00:00.000Z!fsrs,2030-02-15T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-12-16T00:00:00.000Z!2027-01-17,287,330!2027-01-01,276,330!2027-01-20,291,330!2027-01-12,284,330-->

When {@{the next step itself returns a `Future`}@}, {@{`flatMap`}@} chains {@{them without nesting callbacks}@}. It keeps {@{the overall result type flat: `Future[B]`}@}. {@{Failure}@} still propagates {@{through every stage of the chain}@}. <!--SR:!2027-01-01,276,330!2027-01-23,294,330!fsrs,2029-10-28T00:00:00.000Z,1080,1080.08717202,1,2,9,0,0,2026-11-13T00:00:00.000Z!fsrs,2030-01-28T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-13T00:00:00.000Z!2026-12-30,273,330!fsrs,2029-08-14T00:00:00.000Z,1022,1021.94953015,1,2,9,0,0,2026-10-27T00:00:00.000Z-->

> [!example] __`Future.flatMap`__
>
> When {@{the next step itself returns a `Future`}@}, {@{`flatMap`}@} chains {@{them without nesting callbacks}@}. It keeps {@{the overall result type flat: `Future[B]`}@}. {@{Failure}@} still propagates {@{through every stage of the chain}@}.
>
> ```Scala
> def makeCoffee(): Future[Coffee] =
>   grindBeans().flatMap(b => brew(b))
> ```
>
> {@{The call to `brew`}@} is performed only when {@{`grindBeans` succeeds}@}; otherwise {@{the failure is passed on}@}. <!--SR:!2027-01-18,288,330!2027-01-07,280,330!fsrs,2029-10-03T00:00:00.000Z,1061,1060.7584061,1,2,9,0,0,2026-11-07T00:00:00.000Z!2027-01-21,291,330!2027-01-02,276,330!2027-01-22,293,330!2027-01-23,293,330!fsrs,2029-12-22T00:00:00.000Z,1122,1122.43990816,1,2,9,0,0,2026-11-26T00:00:00.000Z!fsrs,2029-10-23T00:00:00.000Z,1076,1076.22532725,1,2,9,0,0,2026-11-12T00:00:00.000Z-->

{@{`zip`}@} combines {@{two independent futures, yielding a future of a tuple}@}. It does _not_ {@{introduce any dependency between them}@} – both run {@{concurrently (and in parallel if the execution context supports parallelism)}@}. If {@{either operand fails}@}, {@{the combined future fails as well}@}. <!--SR:!2027-01-21,292,330!2027-01-19,290,330!fsrs,2029-12-07T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-22T00:00:00.000Z!2027-01-17,288,330!fsrs,2029-09-07T00:00:00.000Z,1041,1041.37962848,1,2,9,0,0,2026-11-01T00:00:00.000Z!2027-01-21,291,330-->

> [!example] __`Future.zip`__
>
> {@{`zip`}@} combines {@{two independent futures, yielding a future of a tuple}@}. It does _not_ {@{introduce any dependency between them}@} – both run {@{concurrently (and in parallel if the execution context supports parallelism)}@}. If {@{either operand fails}@}, {@{the combined future fails as well}@}.
>
> ```Scala
> def makeTwoCoffees(): Future[(Coffee, Coffee)] =
>   grindBeans().zip(grindBeans())
> ```
>
> {@{The two coffees}@} may be {@{prepared concurrently}@}; {@{the result is available only}@} when {@{both futures finish successfully}@}. <!--SR:!2027-01-06,279,330!fsrs,2029-11-02T00:00:00.000Z,1084,1083.94697941,1,2,9,0,0,2026-11-14T00:00:00.000Z!2027-01-22,292,330!fsrs,2029-09-28T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-11-06T00:00:00.000Z!fsrs,2029-11-02T00:00:00.000Z,1084,1083.94697941,1,2,9,0,0,2026-11-14T00:00:00.000Z!2026-12-28,272,330!2027-01-24,294,330!2027-01-01,275,330!fsrs,2029-10-28T00:00:00.000Z,1080,1080.08717202,1,2,9,0,0,2026-11-13T00:00:00.000Z!fsrs,2029-08-09T00:00:00.000Z,1018,1018.05728725,1,2,9,0,0,2026-10-26T00:00:00.000Z-->

{@{`recover`}@} turns {@{a failed future into a successful one by supplying an alternative value}@}. {@{`recoverWith`}@} allows supplying {@{another asynchronous computation as the recovery path}@}, which is essentially {@{the flat version of `recover`}@}. <!--SR:!fsrs,2030-02-16T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-12-17T00:00:00.000Z!2027-01-18,289,330!fsrs,2029-10-03T00:00:00.000Z,1061,1060.7584061,1,2,9,0,0,2026-11-07T00:00:00.000Z!fsrs,2029-10-17T00:00:00.000Z,1072,1072.36160804,1,2,9,0,0,2026-11-10T00:00:00.000Z!fsrs,2030-03-12T00:00:00.000Z,1174,1174.19039405,1,2,9,0,0,2026-12-24T00:00:00.000Z-->

> [!example] __`Future.recover`__
>
> {@{`recover`}@} turns {@{a failed future into a successful one by supplying an alternative value}@}.
>
> ```Scala
> val coffeeOrSoda: Future[Coffee] =
>   makeCoffee().recover { case _: java.io.IOException => defaultCoffee }
> ```
<!--SR:!fsrs,2029-09-13T00:00:00.000Z,1045,1045.2595081,1,2,9,0,0,2026-11-03T00:00:00.000Z!2027-01-02,276,330-->

### for-comprehensions

Because {@{`Future` implements `map`, `flatMap`, and `withFilter`}@}, it can be used in {@{a for‑comprehension}@}, which reads {@{naturally as a sequence of steps}@}. <!--SR:!2027-01-15,286,330!fsrs,2029-12-06T00:00:00.000Z,1110,1109.50126871,1,2,9,0,0,2026-11-22T00:00:00.000Z!2027-01-21,292,330-->

> [!example] __for-comprehension with `Future`__
>
> Because {@{`Future` implements `map`, `flatMap`, and `withFilter`}@}, it can be used in {@{a for‑comprehension}@}, which reads {@{naturally as a sequence of steps}@}.
>
> ```Scala
> val recipe: Future[Coffee] =
>   for {
>     beans <- grindBeans()
>     brew  <- coffee(beans)
>     cup   <- addSugar(brew)
>   } yield cup
> ```
<!--SR:!2027-01-21,291,330!fsrs,2030-02-22T00:00:00.000Z,1161,1160.74715681,1,2,9,0,0,2026-12-19T00:00:00.000Z!fsrs,2030-01-05T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-12-06T00:00:00.000Z-->

## dataflow programming

{@{_Dataflow programming_}@} views a program as {@{a network of independent computations that communicate by passing values along edges}@}. Each node executes when {@{all its input values are available}@}, and the result is then {@{propagated to downstream nodes}@}. Scala’s {@{`Future` and `Promise`}@} naturally fit this model: {@{a `Future`}@} represents {@{an edge whose value will be supplied later}@}, while {@{a `Promise`}@} acts as {@{a writable sink that can be completed by any thread}@}. <!--SR:!fsrs,2029-12-07T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2030-02-16T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-12-17T00:00:00.000Z!2027-01-24,294,330!2027-01-18,289,330!fsrs,2029-09-23T00:00:00.000Z,1053,1053.01305103,1,2,9,0,0,2026-11-05T00:00:00.000Z!fsrs,2029-09-23T00:00:00.000Z,1053,1053.01305103,1,2,9,0,0,2026-11-05T00:00:00.000Z!fsrs,2029-12-13T00:00:00.000Z,1115,1114.75652523,1,2,9,0,0,2026-11-24T00:00:00.000Z!fsrs,2030-03-26T00:00:00.000Z,1186,1186.0509745,1,2,9,0,0,2026-12-26T00:00:00.000Z!2027-01-24,294,330-->

In {@{a dataflow graph}@}, a node may have {@{several inputs}@}; in code this is expressed with {@{the combinators `map`, `flatMap`, or `zip`}@}. When {@{all required futures finish}@}, {@{the next step}@} runs. Because the language guarantees that {@{each future is evaluated at most once}@}, the graph remains {@{acyclic and free of race conditions}@}, provided {@{the underlying execution context}@} respects {@{the promises’ completion semantics}@}. <!--SR:!fsrs,2029-11-13T00:00:00.000Z,1092,1091.66087084,1,2,9,0,0,2026-11-17T00:00:00.000Z!2027-01-22,293,330!fsrs,2029-10-23T00:00:00.000Z,1076,1076.22532725,1,2,9,0,0,2026-11-12T00:00:00.000Z!fsrs,2030-03-16T00:00:00.000Z,1178,1178.42810815,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2029-11-07T00:00:00.000Z,1088,1087.80493378,1,2,9,0,0,2026-11-15T00:00:00.000Z!2027-01-24,294,330!2027-01-21,292,330!2027-01-24,294,330!2027-01-23,294,330-->

> [!example] __`Future` dataflow example__
>
> The following snippet builds {@{a small pipeline}@} where {@{three independent stages run in parallel}@}:
>
> ```Scala
> val beans  = Future { grindBeans() }          // node 1
> val water = Future { heatWater() }            // node 2
> val brew  = for {
>   b <- beans
>   w <- water
> } yield makeCoffee(b, w)                       // node 3 depends on 1 and 2
> ```
>
> {@{The `for`‑comprehension}@} expands to {@{`beans.flatMap { ... }.zip(water).map{…}`}@}, which is {@{a concise dataflow representation}@}. When {@{either `beans` or `water` fails}@}, {@{the whole pipeline fails immediately}@}; if {@{both succeed}@}, `brew` starts only {@{after the two inputs arrive}@}. <!--SR:!fsrs,2030-01-17T00:00:00.000Z,1134,1133.95119242,1,2,9,0,0,2026-12-10T00:00:00.000Z!2027-01-01,275,330!fsrs,2029-12-08T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-23T00:00:00.000Z!fsrs,2029-12-27T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-11-27T00:00:00.000Z!2027-01-16,286,330!fsrs,2030-03-14T00:00:00.000Z,1176,1175.60646788,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2030-02-16T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-12-17T00:00:00.000Z!2027-01-22,292,330!fsrs,2029-08-24T00:00:00.000Z,1030,1029.72783972,1,2,9,0,0,2026-10-29T00:00:00.000Z-->

{@{A `Promise`}@} can be used when {@{an external event must feed into the graph}@}. The producer {@{completes the promise}@}, which triggers {@{all dependent futures}@}: <!--SR:!fsrs,2030-03-27T00:00:00.000Z,1187,1187.45608877,1,2,9,0,0,2026-12-26T00:00:00.000Z!fsrs,2029-08-09T00:00:00.000Z,1018,1018.05728725,1,2,9,0,0,2026-10-26T00:00:00.000Z!fsrs,2029-11-13T00:00:00.000Z,1092,1091.66087084,1,2,9,0,0,2026-11-17T00:00:00.000Z!2027-01-24,294,330-->

> [!example] __using a `Promise` as a data‑sink__
>
> {@{A `Promise`}@} can be used when {@{an external event must feed into the graph}@}. The producer {@{completes the promise}@}, which triggers {@{all dependent futures}@}:
>
> ```Scala
> val p = Promise[Int]()
> // later, possibly on another thread
> p.success(42)
>
> // downstream computation waits for the value
> val answer: Future[Int] = p.future
> ```
>
> {@{The promise’s `future` field}@} is a {@{normal `Future`}@}, so it can be {@{composed with other futures in the same dataflow network}@}. <!--SR:!fsrs,2030-01-31T00:00:00.000Z,1145,1145.44606232,1,2,9,0,0,2026-12-13T00:00:00.000Z!fsrs,2028-11-06T00:00:00.000Z,713,712.65274453,2.49272837,2,9,0,0,2026-11-24T00:00:00.000Z!fsrs,2030-02-10T00:00:00.000Z,1153,1153.10014712,1,2,9,0,0,2026-12-15T00:00:00.000Z!fsrs,2030-02-26T00:00:00.000Z,1165,1164.5679841,1,2,9,0,0,2026-12-19T00:00:00.000Z!fsrs,2029-09-12T00:00:00.000Z,1045,1045.2595081,1,2,9,0,0,2026-11-02T00:00:00.000Z!2027-01-24,294,330!2027-01-22,293,330-->

{@{_Lenient evaluation_}@}, which evaluates {@{an expression as soon as it becomes available but only once}@}, is essentially the same idea as {@{dataflow}@}: each node {@{runs when its inputs are ready}@}. {@{`Futures`}@} provide {@{a convenient runtime for this pattern}@} without {@{explicit scheduling or graph construction}@}; {@{the Scala compiler and the execution context}@} take care of {@{wiring the edges behind the scenes}@}. <!--SR:!fsrs,2030-01-26T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-11T00:00:00.000Z!2027-01-16,286,330!2027-01-20,291,330!2027-01-20,290,330!fsrs,2029-12-16T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-12-01T00:00:00.000Z!fsrs,2029-09-27T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-11-05T00:00:00.000Z!fsrs,2030-02-22T00:00:00.000Z,1161,1160.74715681,1,2,9,0,0,2026-12-19T00:00:00.000Z!fsrs,2029-11-18T00:00:00.000Z,1096,1095.51488793,1,2,9,0,0,2026-11-18T00:00:00.000Z!2027-01-21,292,330-->

## execution context

{@{A `Future`}@} does not {@{decide by itself where its continuation runs}@}. {@{The _execution context_}@} is {@{a runtime object that owns a thread pool or a scheduler}@} and decides on {@{which worker a callback will be invoked}@}. By importing {@{an implicit `ExecutionContext`}@}, {@{every `Future`}@} automatically {@{submits its work to the same pool}@}, making it trivial to switch from {@{a single‑threaded environment to a fixed‑size thread pool or even a custom executor}@}. <!--SR:!fsrs,2030-01-27T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-12T00:00:00.000Z!fsrs,2030-01-27T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-12T00:00:00.000Z!2027-01-18,288,330!fsrs,2030-03-11T00:00:00.000Z,1173,1173.20463084,1,2,9,0,0,2026-12-24T00:00:00.000Z!2027-01-23,294,330!fsrs,2030-03-14T00:00:00.000Z,1176,1176.0199518,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2030-03-16T00:00:00.000Z,1178,1178.42810815,1,2,9,0,0,2026-12-24T00:00:00.000Z!2027-01-19,290,330!2027-01-24,294,330-->

> [!example] __implicit execution context__
>
> {@{The default global execution context}@} uses {@{a cached thread pool that grows with demand and shrinks when idle}@}:
>
> ```Scala
> import scala.concurrent.ExecutionContext.Implicits.global
> val f = Future { heavyComputation() }   // runs on the implicit EC
> ```
>
> To use {@{a custom pool}@}, you can provide {@{your own `ExecutionContext`}@}:
>
> ```Scala
> import java.util.concurrent.Executors
> val ec: ExecutionContext =
>   ExecutionContext.fromExecutor(Executors.newFixedThreadPool(4))
> Future { /* … */ }(ec)                     // explicitly pass the EC
> ```
<!--SR:!2027-01-16,287,330!fsrs,2030-01-22T00:00:00.000Z,1138,1137.78464757,1,2,9,0,0,2026-12-11T00:00:00.000Z!2027-01-15,286,330!fsrs,2030-02-16T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-12-17T00:00:00.000Z-->

{@{The execution context}@} is also used when {@{chaining futures with `map`, `flatMap` or `onComplete`}@}; each callback uses {@{the implicit context from the surrounding code}@}. <!--SR:!fsrs,2030-03-22T00:00:00.000Z,1182,1182.2404257,1,2,9,0,0,2026-12-26T00:00:00.000Z!fsrs,2029-12-16T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-12-01T00:00:00.000Z!2027-01-17,288,330-->

## API mitigation

When {@{an existing library}@} offers {@{a callback‑based asynchronous method}@}, converting it to {@{a `Future`}@} keeps {@{the original API while giving you the full power of Scala’s concurrent collections}@}. The usual pattern is to create {@{a `Promise`, hand it to the callback}@}, and expose {@{its `future` field}@}. <!--SR:!2026-12-31,274,330!fsrs,2029-12-27T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-11-27T00:00:00.000Z!fsrs,2030-03-19T00:00:00.000Z,1181,1180.83166378,1,2,9,0,0,2026-12-24T00:00:00.000Z!2027-01-22,292,330!fsrs,2029-11-18T00:00:00.000Z,1096,1095.51488793,1,2,9,0,0,2026-11-18T00:00:00.000Z!2027-01-23,294,330-->

> [!example] __Lifting callbacks to Future__
>
> {@{A typical callback signature}@} as follows
>
> ```Scala
> def makeCoffee(
>   coffeeDone: Coffee => Unit,
>   onFailure: Exception => Unit): Unit = …
> ```
>
> can be {@{lifted into a `Future`}@} by wrapping {@{the two callbacks in a single `Promise`}@}:
>
> ```Scala
> import scala.concurrent.{Future, Promise}
>
> def makeCoffee2(): Future[Coffee] =
>   val p = Promise[Coffee]()
>   makeCoffee(
>     coffee => p.trySuccess(coffee),
>     e    => p.tryFailure(e))
>   p.future
> ```
>
> Assuming {@{_no exceptions_ are thrown before returning `p.future`}@}, the `Promise` is {@{completed exactly once}@}; subsequent calls to {@{`trySuccess` or `tryFailure` are ignored}@} after {@{the first call to either `trySuccess` or `tryFailure`}@}, guaranteeing {@{a single result}@}; note {@{the similar methods `success` and `failure`}@} {@{_throws_ for subsequent calls}@} instead. <!--SR:!fsrs,2030-01-05T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-12-06T00:00:00.000Z!fsrs,2029-12-13T00:00:00.000Z,1115,1114.75652523,1,2,9,0,0,2026-11-24T00:00:00.000Z!fsrs,2029-10-23T00:00:00.000Z,1076,1076.22532725,1,2,9,0,0,2026-11-12T00:00:00.000Z!fsrs,2029-12-16T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-12-01T00:00:00.000Z!2027-01-23,294,330!fsrs,2029-11-12T00:00:00.000Z,1092,1091.66087084,1,2,9,0,0,2026-11-16T00:00:00.000Z!fsrs,2030-02-15T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-12-16T00:00:00.000Z!2027-06-19,407,377!2027-06-19,407,377!2027-06-21,409,377-->

Assuming {@{_no exceptions_ are thrown before returning `p.future`}@}, the `Promise` is {@{completed exactly once}@}; subsequent calls to {@{`trySuccess` or `tryFailure` are ignored}@} after {@{the first call to either `trySuccess` or `tryFailure`}@}, guaranteeing {@{a single result}@}; note {@{the similar methods `success` and `failure`}@} {@{_throws_ for subsequent calls}@} instead. <!--SR:!2027-01-24,294,330!fsrs,2030-01-26T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-11T00:00:00.000Z!fsrs,2030-03-14T00:00:00.000Z,1176,1175.60646788,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2029-12-06T00:00:00.000Z,1110,1109.50126871,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2029-09-22T00:00:00.000Z,1053,1053.01305103,1,2,9,0,0,2026-11-04T00:00:00.000Z!fsrs,2029-11-27T00:00:00.000Z,1103,1103.2172026,1,2,9,0,0,2026-11-20T00:00:00.000Z!2027-06-20,408,377-->
