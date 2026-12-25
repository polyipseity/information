---
aliases:
  - COMP 3031 Scala imperative programming
  - COMP3031 Scala imperative programming
  - HKUST COMP 3031 Scala imperative programming
  - HKUST COMP3031 Scala imperative programming
  - Scala imperative programming
tags:
  - flashcard/active/special/academia/HKUST/COMP_3031/imperative_programming
  - language/in/English
---

# Scala imperative programming

- HKUST COMP 3031

---

- see: [general/imperative programming](../../../../general/imperative%20programming.md)

Scala lets programmers write code that {@{looks like traditional _imperative_ languages}@} while still {@{benefiting from the safety and abstraction mechanisms of a modern language}@}. The core ideas are simple: {@{variables, mutable state, loops and control flow}@} can be expressed {@{directly in the language}@} or modelled with {@{higher‑order functions}@}. <!--SR:!2027-01-11,286,330!2027-01-12,287,330!2027-01-07,283,330!2027-01-04,281,330!fsrs,2029-10-08T00:00:00.000Z,1065,1064.62815785,1,2,9,0,0,2026-11-08T00:00:00.000Z-->

## loops

{@{Imperative programs}@} rely on {@{loops for repeated computation}@}. In Scala, {@{the built‑in `while` loop}@} is written as <!--SR:!fsrs,2029-08-14T00:00:00.000Z,1022,1021.94953015,1,2,9,0,0,2026-10-27T00:00:00.000Z!2027-01-16,290,330!2027-01-05,281,330-->

> [!example] __Scala `while` loop__
>
> In Scala, {@{the built‑in `while` loop}@} is written as
>
> ```Scala
> def power(x: Double, exp: Int): Double =
>   var r = 1.0
>   var i = exp
>   while i > 0 do { r = r * x; i = i - 1 }
>   r
> ```
>
> In Scala, {@{every expression}@} evaluates {@{to a value}@}. For {@{a `while` loop}@}, it always evaluates to {@{the `Unit` value `()`}@}. <!--SR:!2027-01-04,281,330!fsrs,2029-12-27T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-11-27T00:00:00.000Z!fsrs,2030-01-23T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-08T00:00:00.000Z!fsrs,2029-12-13T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-28T00:00:00.000Z!fsrs,2030-03-09T00:00:00.000Z,1176,1176.0199518,1,2,9,0,0,2026-12-19T00:00:00.000Z-->

{@{The `while` loop}@} can be implemented as {@{a function that receives the condition and the body, both by name}@}, so they are {@{re‑evaluated each iteration}@}. This function is {@{tail‑recursive and uses constant stack space}@}. <!--SR:!fsrs,2029-09-08T00:00:00.000Z,1041,1041.37962848,1,2,9,0,0,2026-11-02T00:00:00.000Z!2026-12-29,276,330!fsrs,2029-10-28T00:00:00.000Z,1080,1080.08717202,1,2,9,0,0,2026-11-13T00:00:00.000Z!fsrs,2030-03-24T00:00:00.000Z,1186,1185.62486654,1,2,9,0,0,2026-12-24T00:00:00.000Z-->

> [!example] __`whileDo` implementation__
>
> {@{The `while` loop}@} can be implemented as {@{a function that receives the condition and the body, both by name}@}, so they are {@{re‑evaluated each iteration}@}. This function is {@{tail‑recursive and uses constant stack space}@}.
>
> ```Scala
> def whileDo(cond: => Boolean)(body: => Unit): Unit =
>   if cond then { body; whileDo(cond)(body) } else ()
> ```
>
> {@{The `cond` and `body` arguments}@} are {@{_by‑name_ parameters}@}, allowing {@{the loop to re‑evaluate them each time}@}. It returns {@{the `Unit` value `()`}@} when {@{the loop ends}@}. <!--SR:!fsrs,2029-11-18T00:00:00.000Z,1096,1095.51488793,1,2,9,0,0,2026-11-18T00:00:00.000Z!fsrs,2030-03-04T00:00:00.000Z,1172,1172.20432607,1,2,9,0,0,2026-12-18T00:00:00.000Z!fsrs,2030-04-04T00:00:00.000Z,1195,1195.07164214,1,2,9,0,0,2026-12-26T00:00:00.000Z!fsrs,2029-12-13T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-28T00:00:00.000Z!fsrs,2029-12-19T00:00:00.000Z,1115,1114.75652523,1,2,9,0,0,2026-11-30T00:00:00.000Z!fsrs,2029-10-17T00:00:00.000Z,1072,1072.36160804,1,2,9,0,0,2026-11-10T00:00:00.000Z!fsrs,2029-12-07T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2030-02-18T00:00:00.000Z,1161,1160.74715681,1,2,9,0,0,2026-12-15T00:00:00.000Z!2027-01-03,280,330-->

### repeat loops

{@{The `repeatUntil` command}@} runs {@{at least once}@} and stops when {@{the condition becomes true}@}. <!--SR:!fsrs,2029-12-13T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-28T00:00:00.000Z!fsrs,2029-09-12T00:00:00.000Z,1045,1045.2595081,1,2,9,0,0,2026-11-02T00:00:00.000Z!fsrs,2030-02-07T00:00:00.000Z,1153,1153.10014712,1,2,9,0,0,2026-12-12T00:00:00.000Z-->

> [!example] __`repeatUntil` function__
>
> {@{The `repeatUntil` command}@} runs {@{at least once}@} and stops when {@{the condition becomes true}@}.
>
> ```Scala
> def repeatUntil(body: => Unit)(cond: => Boolean): Unit =
>   body; if !cond then repeatUntil(body)(cond) else ()
> ```
<!--SR:!fsrs,2029-10-29T00:00:00.000Z,1080,1080.08717202,1,2,9,0,0,2026-11-14T00:00:00.000Z!2026-12-27,274,330!fsrs,2029-11-08T00:00:00.000Z,1088,1087.80493378,1,2,9,0,0,2026-11-16T00:00:00.000Z-->

{@{A repeat–until pattern}@} can also be expressed with {@{a pair of functions that form a fluent API}@}: <!--SR:!fsrs,2029-12-24T00:00:00.000Z,1119,1118.59914239,1,2,9,0,0,2026-12-01T00:00:00.000Z!2027-01-08,284,330-->

> [!example] __`repeat`/`until` syntax__
>
> {@{A repeat–until pattern}@} can also be expressed with {@{a pair of functions that form a fluent API}@}:
>
> ```Scala
> def repeat(body: => Unit) = Repeat(body)
> class Repeat(body: => Unit):
>   infix def until(cond: => Boolean): Unit =
>     body; if !cond then until(cond)
> ```
>
> ... which may be {@{used as follows}@}:
>
> ```Scala
> repeat { /* ... */ } until cond
> ```
<!--SR:!fsrs,2030-03-25T00:00:00.000Z,1187,1187.03997961,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2028-08-18T00:00:00.000Z,722,722.30900974,1,2,8,0,0,2026-08-27T00:00:00.000Z!fsrs,2029-12-27T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-11-27T00:00:00.000Z-->

### for-loops

Scala offers a {@{concise `for` syntax}@} that is essentially {@{syntactic sugar for calls to `foreach`}@}. {@{A Java‑style loop with an index variable}@} can be written as <!--SR:!fsrs,2029-12-27T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-11-27T00:00:00.000Z!2027-01-03,280,330!fsrs,2029-10-12T00:00:00.000Z,1068,1068.495917,1,2,9,0,0,2026-11-09T00:00:00.000Z-->

> [!example] __Scala for‑loop with range__
>
> Scala offers a {@{concise `for` syntax}@} that is essentially {@{syntactic sugar for calls to `foreach`}@}. {@{A Java‑style loop with an index variable}@} can be written as
>
> ```Scala
> for i <- 1 until 3 do println(i)
> ```
<!--SR:!fsrs,2030-01-18T00:00:00.000Z,1138,1137.78464757,1,2,9,0,0,2026-12-07T00:00:00.000Z!2027-01-18,292,330!fsrs,2029-12-28T00:00:00.000Z,1122,1122.43990816,1,2,9,0,0,2026-12-02T00:00:00.000Z-->

{@{The translation of nested Java-style loops}@} is also {@{straightforward using nested `for`}@}: <!--SR:!fsrs,2029-12-27T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-11-27T00:00:00.000Z!fsrs,2030-01-02T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-12-03T00:00:00.000Z-->

> [!example] __nested for‑loops translation__
>
> {@{The translation of nested Java-style loops}@} is also {@{straightforward using nested `for`}@}:
>
> ```Scala
> for i <- 1 until 3; j <- "abc" do println(s"$i $j")
> // ... same as...
> (1 until 3).foreach { i =>
>   "abc".foreach(j => println(s"$i $j")) }
> ```
<!--SR:!fsrs,2029-11-13T00:00:00.000Z,1092,1091.66087084,1,2,9,0,0,2026-11-17T00:00:00.000Z!fsrs,2029-12-22T00:00:00.000Z,1122,1122.43990816,1,2,9,0,0,2026-11-26T00:00:00.000Z-->

## digital circuit example

Scala can be used to {@{build a simple digital‑circuit simulator}@} that demonstrates how {@{mutable state and higher‑order functions interact in a discrete‑event setting}@}. <!--SR:!fsrs,2030-01-28T00:00:00.000Z,1145,1145.44606232,1,2,9,0,0,2026-12-10T00:00:00.000Z!2027-01-15,290,330-->

### circuit description language

{@{A circuit}@} is built from {@{_wires_ carrying Boolean signals and _components_ that transform those signals}@}. {@{The basic gates—an inverter, an AND gate and an OR gate}@}—are the {@{building blocks for more complex structures such as half‑adders or full‑adders}@}. Each component has {@{a fixed delay}@}; its output is updated only {@{after that amount of simulated time}@}. <!--SR:!fsrs,2029-11-03T00:00:00.000Z,1084,1083.94697941,1,2,9,0,0,2026-11-15T00:00:00.000Z!fsrs,2030-03-04T00:00:00.000Z,1172,1172.20432607,1,2,9,0,0,2026-12-18T00:00:00.000Z!fsrs,2030-01-02T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-12-03T00:00:00.000Z!fsrs,2030-01-23T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-08T00:00:00.000Z!fsrs,2029-09-02T00:00:00.000Z,1036,1036.0812332,1,2,9,0,0,2026-11-01T00:00:00.000Z!2027-01-19,293,330-->

> [!example] __basic gates__
>
> {@{The implementation of a gate}@} registers {@{an action on its input wires}@}; when {@{the inputs change}@}, the action schedules {@{an update to the output after the component’s delay}@}.
>
> ```Scala
> def inverter(in: Wire, out: Wire): Unit = ...
> def andGate(a: Wire, b: Wire, out: Wire): Unit = ...
> def orGate(a: Wire, b: Wire, out: Wire): Unit = ...
> ```
<!--SR:!fsrs,2029-12-13T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-28T00:00:00.000Z!fsrs,2029-09-03T00:00:00.000Z,1037,1037.49777357,1,2,9,0,0,2026-11-01T00:00:00.000Z!fsrs,2029-08-19T00:00:00.000Z,1026,1025.83973773,1,2,9,0,0,2026-10-28T00:00:00.000Z!fsrs,2030-02-02T00:00:00.000Z,1149,1149.27403969,1,2,9,0,0,2026-12-11T00:00:00.000Z-->

{@{Wires}@} are {@{first‑class values}@}. They expose {@{three operations: `getSignal`, `setSignal`, and `addAction`}@}. {@{`getSignal` and `setSignal`}@} respectively {@{gets and sets the wire's current state}@}. {@{`addAction`}@} adds an action to {@{run whenever the wire state changes}@}. {@{A function}@} can assemble {@{gates into larger components}@}: <!--SR:!fsrs,2029-12-27T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-11-27T00:00:00.000Z!fsrs,2030-03-26T00:00:00.000Z,1188,1188.45162933,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2029-12-27T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-11-27T00:00:00.000Z!fsrs,2029-12-28T00:00:00.000Z,1122,1122.43990816,1,2,9,0,0,2026-12-02T00:00:00.000Z!fsrs,2029-10-18T00:00:00.000Z,1072,1072.36160804,1,2,9,0,0,2026-11-11T00:00:00.000Z!fsrs,2030-01-18T00:00:00.000Z,1138,1137.78464757,1,2,9,0,0,2026-12-07T00:00:00.000Z!fsrs,2029-10-28T00:00:00.000Z,1080,1080.08717202,1,2,9,0,0,2026-11-13T00:00:00.000Z!fsrs,2030-02-23T00:00:00.000Z,1165,1164.5679841,1,2,9,0,0,2026-12-16T00:00:00.000Z!2027-01-03,280,330-->

> [!example] __half‑adder construction__
>
> {@{A function}@} can assemble {@{gates into larger components}@}:
>
> ```Scala
> def halfAdder(a: Wire, b: Wire, s: Wire, c: Wire): Unit =
>   val d = Wire(); val e = Wire()
>   orGate(a,b,d); andGate(a,b,c)
>   inverter(c,e); andGate(d,e,s)
> ```
>
> {@{The same pattern is reused}@} to build {@{a full adder}@}. <!--SR:!2027-01-09,285,330!fsrs,2030-02-12T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-12-13T00:00:00.000Z!fsrs,2030-01-28T00:00:00.000Z,1145,1145.44606232,1,2,9,0,0,2026-12-10T00:00:00.000Z!fsrs,2030-02-27T00:00:00.000Z,1168,1168.38706892,1,2,9,0,0,2026-12-17T00:00:00.000Z-->

### simulation engine

{@{The simulation}@} is driven by {@{an agenda of delayed actions}@}. {@{The abstract `Simulation` trait}@} supplies {@{the core API}@}: <!--SR:!fsrs,2030-03-29T00:00:00.000Z,1191,1191.26470738,1,2,9,0,0,2026-12-24T00:00:00.000Z!2026-12-27,274,330!fsrs,2029-12-13T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-28T00:00:00.000Z!fsrs,2029-08-24T00:00:00.000Z,1030,1029.72783972,1,2,9,0,0,2026-10-29T00:00:00.000Z-->

> [!example] __simulation trait skeleton__
>
> {@{The simulation}@} is driven by {@{an agenda of delayed actions}@}. {@{The abstract `Simulation` trait}@} supplies {@{the core API}@}:
>
> ```Scala
> trait Simulation {
>   type Action = () => Unit
>   def currentTime: Int
>   def afterDelay(d: Int)(block: => Unit): Unit
>   def run(): Unit
> }
> ```
<!--SR:!fsrs,2029-12-13T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-28T00:00:00.000Z!2027-01-04,281,330!fsrs,2029-11-02T00:00:00.000Z,1084,1083.94697941,1,2,9,0,0,2026-11-14T00:00:00.000Z!fsrs,2030-01-18T00:00:00.000Z,1138,1137.78464757,1,2,9,0,0,2026-12-07T00:00:00.000Z-->

{@{An `afterDelay` call}@} inserts {@{an event into a sorted list}@}; {@{the `run` method}@} repeatedly executes {@{the earliest event until the agenda is empty}@}. {@{Wires react to signal changes}@} by executing {@{all attached actions}@}, which may in turn schedule {@{further events}@}, thereby producing {@{the discrete‑event dynamics of the circuit}@}. <!--SR:!2027-01-20,294,330!fsrs,2029-10-24T00:00:00.000Z,1076,1076.22532725,1,2,9,0,0,2026-11-13T00:00:00.000Z!2027-01-15,290,330!fsrs,2030-01-13T00:00:00.000Z,1134,1133.95119242,1,2,9,0,0,2026-12-06T00:00:00.000Z!2027-01-16,290,330!fsrs,2030-02-07T00:00:00.000Z,1153,1153.10014712,1,2,9,0,0,2026-12-12T00:00:00.000Z!fsrs,2030-03-28T00:00:00.000Z,1190,1189.85985823,1,2,9,0,0,2026-12-24T00:00:00.000Z!2027-01-14,289,330-->

{@{The simulator}@} also offers {@{_probes_}@} that print {@{a wire’s value whenever it changes}@}, making it easy to {@{observe a circuit’s behaviour}@}. <!--SR:!fsrs,2029-11-07T00:00:00.000Z,1088,1087.80493378,1,2,9,0,0,2026-11-15T00:00:00.000Z!2026-12-28,275,330!fsrs,2030-04-04T00:00:00.000Z,1195,1195.07164214,1,2,9,0,0,2026-12-26T00:00:00.000Z!2027-01-13,288,330-->

> [!example] __circuit probe__
>
> {@{The simulator}@} also offers {@{_probes_}@} that print {@{a wire’s value whenever it changes}@}, making it easy to {@{observe a circuit’s behaviour}@}.
>
> ```Scala
> def probe(name: String, wire: Wire): Unit =
>   def probeAction(): Unit =
>     println(s”$name $currentTime value = ${wire.getSignal()}”)
>   wire.addAction(probeAction)
> ```
<!--SR:!fsrs,2029-09-22T00:00:00.000Z,1053,1053.01305103,1,2,9,0,0,2026-11-04T00:00:00.000Z!2027-01-06,282,330!fsrs,2029-09-17T00:00:00.000Z,1049,1049.13725568,1,2,9,0,0,2026-11-03T00:00:00.000Z!fsrs,2029-11-12T00:00:00.000Z,1092,1091.66087084,1,2,9,0,0,2026-11-16T00:00:00.000Z-->

By composing {@{gates and probes}@} one can experiment with {@{more elaborate circuits, such as a full adder or a ripple‑carry adder}@}, while keeping {@{the simulation time model explicit}@}. <!--SR:!2027-01-17,291,330!fsrs,2029-10-23T00:00:00.000Z,1076,1076.22532725,1,2,9,0,0,2026-11-12T00:00:00.000Z!fsrs,2029-12-13T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-28T00:00:00.000Z-->
