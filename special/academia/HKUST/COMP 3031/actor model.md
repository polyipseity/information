---
aliases:
  - COMP 3031 Scala actor model
  - COMP3031 Scala actor model
  - HKUST COMP 3031 Scala actor model
  - HKUST COMP3031 Scala actor model
  - Scala actor model
tags:
  - flashcard/active/special/academia/HKUST/COMP_3031/actor_model
  - language/in/English
---

# Scala actor model

- HKUST COMP 3031

---

- see: [general/actor model](../../../../general/actor%20model.md)

{@{The __actor model__}@} replaces {@{shared‑memory concurrency}@} with {@{isolated actors that communicate only by sending messages}@}. By treating each actor as {@{a black box that owns its own state}@}, the need for {@{locks and explicit synchronization disappears}@}, simplifying {@{reasoning about concurrent programs}@} and avoiding {@{classic pitfalls such as race conditions and deadlocks}@}. <!--SR:!2026-12-28,273,330!fsrs,2029-09-28T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-11-06T00:00:00.000Z!fsrs,2030-02-25T00:00:00.000Z,1165,1164.5679841,1,2,9,0,0,2026-12-18T00:00:00.000Z!fsrs,2029-11-18T00:00:00.000Z,1096,1095.51488793,1,2,9,0,0,2026-11-18T00:00:00.000Z!2027-01-09,281,330!fsrs,2029-11-23T00:00:00.000Z,1099,1099.36699517,1,2,9,0,0,2026-11-20T00:00:00.000Z!fsrs,2029-10-12T00:00:00.000Z,1068,1068.495917,1,2,9,0,0,2026-11-09T00:00:00.000Z-->

## motivation

In {@{modern multicore CPUs}@}, {@{parallelism}@} is achieved by {@{running many tasks simultaneously on distinct cores}@}. {@{Traditional thread‑based approaches}@} force programmers to protect {@{shared mutable data with mutexes or semaphores}@}. Such mechanisms are {@{error‑prone}@}: {@{a missing lock}@} can cause {@{data races}@}; {@{nested locks}@} can {@{lead to deadlocks}@}. Moreover, {@{the overhead of context switching and contention}@} limits {@{scalability}@}. <!--SR:!fsrs,2030-03-13T00:00:00.000Z,1175,1174.61401324,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2030-03-18T00:00:00.000Z,1178,1178.42810815,1,2,9,0,0,2026-12-26T00:00:00.000Z!fsrs,2030-01-10T00:00:00.000Z,1130,1130.11601442,1,2,9,0,0,2026-12-07T00:00:00.000Z!fsrs,2029-10-12T00:00:00.000Z,1068,1068.495917,1,2,9,0,0,2026-11-09T00:00:00.000Z!2027-01-11,285,330!2027-01-18,290,330!fsrs,2030-03-20T00:00:00.000Z,1182,1182.2404257,1,2,9,0,0,2026-12-24T00:00:00.000Z!2026-12-31,273,330!2027-01-23,292,330!fsrs,2030-02-20T00:00:00.000Z,1161,1160.74715681,1,2,9,0,0,2026-12-17T00:00:00.000Z!fsrs,2029-12-10T00:00:00.000Z,1107,1107.06552019,1,2,9,0,0,2026-11-29T00:00:00.000Z!2027-01-11,285,330-->

Actors {@{sidestep these issues}@} by enforcing {@{_encapsulation_: an actor never exposes its internal state to other actors}@}. The only interaction is through {@{immutable messages sent asynchronously}@}. This guarantees that {@{two actors cannot interfere with each other’s data}@}, so {@{no lock is required}@}. Because sending {@{a message does not block the sender}@}, the model naturally supports {@{high‑throughput, non‑blocking systems}@}. <!--SR:!fsrs,2029-09-07T00:00:00.000Z,1041,1041.37962848,1,2,9,0,0,2026-11-01T00:00:00.000Z!fsrs,2030-02-04T00:00:00.000Z,1149,1149.27403969,1,2,9,0,0,2026-12-13T00:00:00.000Z!2027-01-17,290,330!fsrs,2029-09-22T00:00:00.000Z,1053,1053.01305103,1,2,9,0,0,2026-11-04T00:00:00.000Z!2027-01-10,284,330!fsrs,2029-12-13T00:00:00.000Z,1115,1114.75652523,1,2,9,0,0,2026-11-24T00:00:00.000Z!fsrs,2029-08-24T00:00:00.000Z,1030,1029.72783972,1,2,9,0,0,2026-10-29T00:00:00.000Z-->

Actors provide {@{a clean abstraction for parallelism}@}: they eliminate {@{shared mutable state}@}, remove {@{lock‑based synchronization, and avoid deadlocks}@} while still allowing {@{many actors to run concurrently}@}. This makes Scala programs easier to {@{write, reason about, and scale on modern multicore hardware}@}. <!--SR:!fsrs,2029-12-18T00:00:00.000Z,1119,1118.59914239,1,2,9,0,0,2026-11-25T00:00:00.000Z!fsrs,2029-12-27T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-11-27T00:00:00.000Z!2027-01-02,277,330!2027-01-09,283,330!2027-01-13,286,330-->

### actor vs. thread

{@{A thread}@} is {@{a lightweight execution context}@} that shares {@{the same address space as every other thread}@}. When two threads {@{modify the same variable}@}, they must coordinate through {@{synchronization primitives}@}. In contrast, an actor has {@{its own private mailbox}@}; it processes {@{one message at a time in its own event loop}@}. {@{The cost of creating many actors}@} is {@{far lower than spawning thousands of threads}@}, and the runtime can schedule {@{them efficiently on the available cores}@}. <!--SR:!2026-12-31,276,330!2027-01-22,294,330!2027-01-18,290,330!fsrs,2030-02-17T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-12-18T00:00:00.000Z!fsrs,2030-01-18T00:00:00.000Z,1134,1133.95119242,1,2,9,0,0,2026-12-11T00:00:00.000Z!2027-01-10,284,330!2026-12-31,276,330!fsrs,2030-01-25T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-10T00:00:00.000Z!2027-01-10,284,330!fsrs,2030-03-08T00:00:00.000Z,1170,1170.37543962,1,2,9,0,0,2026-12-24T00:00:00.000Z-->

### avoiding synchronization

Consider a bank account example where {@{two concurrent deposits update a shared balance}@}. With {@{threads}@} you would guard {@{the `balance` field}@}: <!--SR:!fsrs,2029-12-27T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-11-27T00:00:00.000Z!fsrs,2029-12-06T00:00:00.000Z,1110,1109.50126871,1,2,9,0,0,2026-11-22T00:00:00.000Z!2027-01-09,283,330-->

> [!example] __`BankAccount` with `synchronized`__
>
> {@{The classic approach}@} uses {@{Java/Scala synchronization primitives}@}:
>
> ```Scala
> class BankAccount {
>   private var balance = 0
>   def deposit(amount: Int): Unit =
>     this.synchronized { if (amount > 0) balance += amount }
>   def withdraw(amount: Int): Int =
>     this.synchronized {
>       if (0 < amount && amount <= balance)
>         balance -= amount
>       else throw new Error("insufficient funds")
>     }
> }
> ```
>
> While {@{correct}@}, {@{the locks}@} can {@{serialize access and expose the program to deadlocks}@} when {@{multiple accounts are involved}@}. <!--SR:!fsrs,2030-01-30T00:00:00.000Z,1145,1145.44606232,1,2,9,0,0,2026-12-12T00:00:00.000Z!2027-01-10,284,330!fsrs,2029-09-12T00:00:00.000Z,1045,1045.2595081,1,2,9,0,0,2026-11-02T00:00:00.000Z!2027-01-05,280,330!fsrs,2029-11-13T00:00:00.000Z,1092,1091.66087084,1,2,9,0,0,2026-11-17T00:00:00.000Z!2027-01-11,285,330-->

{@{A classic deadlock}@} occurs when {@{two actors (or threads)}@} {@{lock shared resources in reverse order}@}. <!--SR:!fsrs,2029-12-03T00:00:00.000Z,1107,1107.06552019,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2029-01-27T00:00:00.000Z,763,762.82423374,2.49272837,2,9,0,0,2026-12-26T00:00:00.000Z!fsrs,2030-02-15T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-12-16T00:00:00.000Z-->

> [!example] __deadlock in nested synchronized transfer__
>
> {@{A classic deadlock}@} occurs when {@{two actors (or threads)}@} {@{lock shared resources in reverse order}@}.
>
> ```Scala
> def transfer(from: BankAccount, to: BankAccount, amount: Int): Unit =
>   from.synchronized {
>     to.synchronized {        // ← locks acquired in opposite order by another thread
>       from.withdraw(amount)
>       to.deposit(amount)
>     }
>   }
> ```
>
> If `transfer(a,b,x)` runs {@{concurrently with `transfer(b,a,y)`}@}, each thread holds {@{one lock and waits for the other}@}, causing {@{a deadlock}@}. <!--SR:!fsrs,2030-02-09T00:00:00.000Z,1153,1153.10014712,1,2,9,0,0,2026-12-14T00:00:00.000Z!fsrs,2029-12-26T00:00:00.000Z,1119,1118.59914239,1,2,9,0,0,2026-12-03T00:00:00.000Z!fsrs,2030-03-21T00:00:00.000Z,1183,1183.23052139,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2030-01-13T00:00:00.000Z,1130,1130.11601442,1,2,9,0,0,2026-12-10T00:00:00.000Z!2027-01-16,289,330!fsrs,2029-12-22T00:00:00.000Z,1122,1122.43990816,1,2,9,0,0,2026-11-26T00:00:00.000Z-->

{@{An actor version of `BankAccount`}@}, `BankActor`, removes {@{the lock}@}: <!--SR:!fsrs,2029-11-27T00:00:00.000Z,1103,1103.2172026,1,2,9,0,0,2026-11-20T00:00:00.000Z!fsrs,2030-03-22T00:00:00.000Z,1184,1183.64577796,1,2,9,0,0,2026-12-24T00:00:00.000Z-->

> [!example] __`BankAccount` actor__
>
> {@{The same logic}@} expressed as {@{an actor}@}:
>
> ```Scala
> case class Deposit(amount: Int)
> case class Withdraw(amount: Int, replyTo: ActorRef)
> case class Balance(replyTo: ActorRef)
>
> object BankActor extends Actor {
>   private var balance = 0
>   def receive: Receive = {
>     case Deposit(a)            => if (a > 0) balance += a
>     case Withdraw(a, replyTo) =>
>       if (0 < a && a <= balance) { balance -= a; replyTo ! Right(balance) }
>       else replyTo ! Left("insufficient funds")
>     case Balance(replyTo)      => replyTo ! balance
>   }
> }
> ```
>
> Here {@{each message}@} is {@{processed sequentially by the actor}@}, so {@{no explicit locks are needed}@} and concurrent deposits cannot {@{interleave in a way that corrupts `balance`}@}. <!--SR:!2027-04-16,350,351!2027-04-17,351,351!2027-04-10,344,351!2027-04-06,340,351!2027-04-19,353,350!2027-04-18,352,350-->

Actors process {@{each message _sequentially_}@}, so {@{no explicit locks are needed}@}, and concurrent messages cannot {@{interleave in a way that corrupts the actor state}@}. <!--SR:!2027-04-17,351,351!2027-04-20,354,351!2027-04-18,352,351-->

## history

{@{The concept originated}@} with {@{Hewitt et al. in 1973 as a formalism for artificial‑intelligence research}@}. In {@{1986 Gul Agha expanded the theory}@} and defined {@{common communication patterns}@}. {@{Erlang/OTP adopted actors in 1995}@}, making them {@{the backbone of telecom platforms}@}. Scala added {@{a lightweight Actor trait to its standard library in 2006}@}. Two years later {@{Akka was released as an independent Scala actor framework}@}; it has since been used by {@{large services such as WhatsApp and Fortnite}@}. <!--SR:!fsrs,2029-12-15T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-30T00:00:00.000Z!fsrs,2029-12-27T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-11-27T00:00:00.000Z!fsrs,2030-02-20T00:00:00.000Z,1161,1160.74715681,1,2,9,0,0,2026-12-17T00:00:00.000Z!fsrs,2029-12-18T00:00:00.000Z,1119,1118.59914239,1,2,9,0,0,2026-11-25T00:00:00.000Z!fsrs,2029-09-27T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-11-05T00:00:00.000Z!fsrs,2030-03-22T00:00:00.000Z,1184,1183.64577796,1,2,9,0,0,2026-12-24T00:00:00.000Z!2027-01-04,279,330!fsrs,2029-12-08T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-23T00:00:00.000Z!fsrs,2029-12-08T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-23T00:00:00.000Z-->

## actor

{@{An _actor_}@} is an object that {@{possesses identity, a behavior, and communicates only by sending messages asynchronously}@}. It does not {@{expose its internal state to other actors}@}; instead, it receives {@{messages via an `ActorRef`}@} and reacts {@{according to its own logic}@}. The model was formalised by {@{Hewitt et al. in 1973 as a universal modular framework for artificial intelligence}@}. <!--SR:!fsrs,2030-03-30T00:00:00.000Z,1190,1189.85985823,1,2,9,0,0,2026-12-26T00:00:00.000Z!fsrs,2030-03-20T00:00:00.000Z,1182,1181.81509617,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2030-02-25T00:00:00.000Z,1165,1164.5679841,1,2,9,0,0,2026-12-18T00:00:00.000Z!fsrs,2029-12-27T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-11-27T00:00:00.000Z!2027-01-03,278,330!2027-01-17,287,330-->

{@{The core of Scala’s actor implementation}@} is {@{the trait `Actor`}@}. Its {@{single abstract member `receive`}@} defines how it {@{handles incoming messages}@}: <!--SR:!2027-01-02,277,330!fsrs,2029-08-14T00:00:00.000Z,1022,1021.94953015,1,2,9,0,0,2026-10-27T00:00:00.000Z!fsrs,2030-01-23T00:00:00.000Z,1138,1137.78464757,1,2,9,0,0,2026-12-12T00:00:00.000Z!fsrs,2029-10-18T00:00:00.000Z,1072,1072.36160804,1,2,9,0,0,2026-11-11T00:00:00.000Z-->

> [!example] __Scala `Actor` trait__
>
> {@{The trait}@} declares {@{the message‑handling function `receive`}@} that actors must implement:
>
> ```Scala
> type Receive = PartialFunction[Any, Unit]
> trait Actor { def receive: Receive }
> ```
>
> {@{A concrete actor}@} supplies {@{a `receive` method}@} that {@{pattern matches on received messages}@}. <!--SR:!2027-01-08,280,330!2026-12-29,272,330!fsrs,2030-02-04T00:00:00.000Z,1149,1149.27403969,1,2,9,0,0,2026-12-13T00:00:00.000Z!2027-01-07,279,330!fsrs,2029-12-18T00:00:00.000Z,1119,1118.59914239,1,2,9,0,0,2026-11-25T00:00:00.000Z-->

{@{A minimal example}@} shows {@{an actor}@} that counts {@{how many times it has been told to increment}@}: <!--SR:!fsrs,2030-02-17T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-12-18T00:00:00.000Z!fsrs,2030-01-25T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-10T00:00:00.000Z!fsrs,2029-10-08T00:00:00.000Z,1065,1064.62815785,1,2,9,0,0,2026-11-08T00:00:00.000Z-->

> [!example] __`Counter` actor__
>
> {@{A minimal example}@} shows {@{an actor}@} that counts {@{how many times it has been told to increment}@}:
>
> ```Scala
> class Counter extends Actor {
>   private var count = 0
>   def receive: Receive =
>     case "incr" => count += 1
> }
> ```
>
> {@{The `count` field}@} is {@{internal to the actor}@}; {@{other actors can only influence it}@} by sending {@{the `"incr"` message}@}. <!--SR:!fsrs,2029-11-02T00:00:00.000Z,1084,1083.94697941,1,2,9,0,0,2026-11-14T00:00:00.000Z!2026-12-29,274,330!fsrs,2029-12-15T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-30T00:00:00.000Z!2027-01-19,291,330!fsrs,2030-02-17T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-12-18T00:00:00.000Z!fsrs,2029-11-23T00:00:00.000Z,1099,1099.36699517,1,2,9,0,0,2026-11-20T00:00:00.000Z!fsrs,2030-02-09T00:00:00.000Z,1153,1153.10014712,1,2,9,0,0,2026-12-14T00:00:00.000Z-->

### actor creation

Actors are {@{instantiated through the actor system}@}, which supplies {@{a unique reference}@}. {@{A reference (`ActorRef`)}@} is what {@{other actors use to send messages}@}: <!--SR:!fsrs,2029-09-07T00:00:00.000Z,1041,1041.37962848,1,2,9,0,0,2026-11-01T00:00:00.000Z!fsrs,2029-12-06T00:00:00.000Z,1110,1109.50126871,1,2,9,0,0,2026-11-22T00:00:00.000Z!2027-01-17,290,330!fsrs,2030-01-28T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-13T00:00:00.000Z-->

> [!example] __creating an actor__
>
> Actors are {@{instantiated through the actor system}@}, which supplies {@{a unique reference}@}. {@{A reference (`ActorRef`)}@} is what {@{other actors use to send messages}@}:
>
> ```Scala
> val counter = context.actorOf(Props[Counter], "counter")
> ```
>
> {@{The returned `ActorRef`}@} can be used to {@{post a message}@}:
>
> ```Scala
> counter ! "incr"
> ```
>
> Because {@{messages are queued}@}, the sender does not {@{wait for the receiver}@}; {@{this asynchronous, non‑blocking communication}@} is one of {@{the key advantages of the actor model}@}. <!--SR:!2027-01-06,281,330!fsrs,2029-11-12T00:00:00.000Z,1092,1091.66087084,1,2,9,0,0,2026-11-16T00:00:00.000Z!fsrs,2030-01-04T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-12-05T00:00:00.000Z!fsrs,2029-09-06T00:00:00.000Z,1040,1039.96344033,1,2,9,0,0,2026-11-01T00:00:00.000Z!fsrs,2030-03-08T00:00:00.000Z,1170,1170.37543962,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2029-11-22T00:00:00.000Z,1099,1099.36699517,1,2,9,0,0,2026-11-19T00:00:00.000Z!2027-01-20,292,330!fsrs,2029-12-22T00:00:00.000Z,1122,1122.43990816,1,2,9,0,0,2026-11-26T00:00:00.000Z!fsrs,2029-12-21T00:00:00.000Z,1115,1114.75652523,1,2,9,0,0,2026-12-02T00:00:00.000Z!2026-12-31,276,330-->

### message passing

{@{Actors}@} can {@{reply to the sender of a message}@} by using {@{`sender()`}@}: <!--SR:!fsrs,2030-01-30T00:00:00.000Z,1145,1145.44606232,1,2,9,0,0,2026-12-12T00:00:00.000Z!fsrs,2030-03-31T00:00:00.000Z,1191,1191.26470738,1,2,9,0,0,2026-12-26T00:00:00.000Z!fsrs,2029-12-07T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-22T00:00:00.000Z-->

> [!example] __`Counter` with reply__
>
> {@{Actors}@} can {@{reply to the sender of a message}@} by using {@{`sender()`}@}:
>
> ```Scala
> class Counter extends Actor {
>   private var count = 0
>   def receive: Receive =
>     case "incr" => count += 1
>     case ("get", client: ActorRef) => client ! count
> }
> ```
>
> {@{The `sender()` helper}@} obtains {@{the actor that sent the current message}@}, allowing {@{a two‑way interaction}@}. <!--SR:!fsrs,2029-09-28T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-11-06T00:00:00.000Z!fsrs,2029-11-22T00:00:00.000Z,1099,1099.36699517,1,2,9,0,0,2026-11-19T00:00:00.000Z!fsrs,2030-01-15T00:00:00.000Z,1134,1133.95119242,1,2,9,0,0,2026-12-08T00:00:00.000Z!fsrs,2029-12-22T00:00:00.000Z,1122,1122.43990816,1,2,9,0,0,2026-11-26T00:00:00.000Z!fsrs,2029-11-27T00:00:00.000Z,1103,1103.2172026,1,2,9,0,0,2026-11-20T00:00:00.000Z!fsrs,2029-12-27T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-11-27T00:00:00.000Z-->

{@{The core of communication}@} is {@{the `!` operator}@}. It queues {@{a message for the target and returns immediately}@}: <!--SR:!fsrs,2030-02-14T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-12-15T00:00:00.000Z!fsrs,2029-12-30T00:00:00.000Z,1122,1122.43990816,1,2,9,0,0,2026-12-04T00:00:00.000Z!2027-01-11,282,330-->

> [!example] __message sending__
>
> {@{The core of communication}@} is {@{the `!` operator}@}. It queues {@{a message for the target and returns immediately}@}:
>
> ```Scala
> val counter = context.actorOf(Props[Counter], "counter")
> counter ! "incr"
> ```
>
> {@{The sender’s address}@} is passed {@{automatically}@}, so {@{the recipient can reply}@}. <!--SR:!2027-01-19,291,330!fsrs,2029-10-17T00:00:00.000Z,1072,1072.36160804,1,2,9,0,0,2026-11-10T00:00:00.000Z!2027-01-12,283,330!2027-01-22,294,330!fsrs,2029-11-19T00:00:00.000Z,1096,1095.51488793,1,2,9,0,0,2026-11-19T00:00:00.000Z!fsrs,2029-09-28T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-11-06T00:00:00.000Z-->

### actor sate

Actors may alter {@{their own behaviour at runtime with `context.become`}@}. This technique keeps {@{state local to a particular behaviour}@}: <!--SR:!2026-12-31,276,330!2027-01-09,283,330-->

> [!example] __dynamic behaviour__
>
> Actors may alter {@{their own behaviour at runtime with `context.become`}@}. This technique keeps {@{state local to a particular behaviour}@}:
>
> ```Scala
> class Counter extends Actor {
>   def counter(n: Int): Receive = {
>     case "incr" => context.become(counter(n + 1))
>     case "get"  => sender() ! n
>   }
>   def receive: Receive = counter(0)
> }
> ```
<!--SR:!2027-04-18,352,351!2027-04-16,350,351-->

{@{Switching behaviour}@} is functionally equivalent to {@{mutating a field}@} but keeps {@{the state explicitly scoped}@}. <!--SR:!2027-04-20,354,351!2027-04-13,347,351!2027-04-13,347,351-->

### actor lifecycle

Actors are not {@{instantiated directly with `new`}@}. The runtime supplies {@{a unique reference (which may live on other computers!!)}@} when {@{an actor is created}@}, and {@{the creating actor (or an `ActorSystem`)}@} performs this work through {@{the `ActorContext`}@}. <!--SR:!fsrs,2030-03-22T00:00:00.000Z,1184,1183.64577796,1,2,9,0,0,2026-12-24T00:00:00.000Z!2027-01-16,289,330!fsrs,2030-03-31T00:00:00.000Z,1191,1191.26470738,1,2,9,0,0,2026-12-26T00:00:00.000Z!2027-01-22,294,330!fsrs,2029-11-02T00:00:00.000Z,1084,1083.94697941,1,2,9,0,0,2026-11-14T00:00:00.000Z-->

> [!example] __creating an actor__
>
> {@{An actor is spawned}@} by calling {@{`actorOf` on an `ActorContext`}@}:
>
> ```Scala
> val counter = context.actorOf(Props[Counter], "counter")
> ```
>
> {@{The returned value}@} is an {@{`ActorRef`}@}. Other actors use this reference to send {@{messages with the asynchronous operator `!`}@}. <!--SR:!fsrs,2029-10-23T00:00:00.000Z,1076,1076.22532725,1,2,9,0,0,2026-11-12T00:00:00.000Z!fsrs,2029-12-26T00:00:00.000Z,1119,1118.59914239,1,2,9,0,0,2026-12-03T00:00:00.000Z!fsrs,2029-11-07T00:00:00.000Z,1088,1087.80493378,1,2,9,0,0,2026-11-15T00:00:00.000Z!2027-01-16,289,330!2027-01-05,277,330-->

{@{Instantiating actors with `new`}@} would bypass {@{the actor framework’s bookkeeping}@}: the runtime would not assign {@{a unique `ActorRef`}@}, nor would it be able to schedule {@{the actor on another machine}@}. Using {@{the context’s `actorOf`}@} delegates {@{creation, life‑cycle management, and potential distribution}@} to the framework. <!--SR:!fsrs,2029-10-28T00:00:00.000Z,1080,1080.08717202,1,2,9,0,0,2026-11-13T00:00:00.000Z!fsrs,2030-01-04T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-12-05T00:00:00.000Z!fsrs,2029-10-28T00:00:00.000Z,1080,1080.08717202,1,2,9,0,0,2026-11-13T00:00:00.000Z!2026-12-29,274,330!fsrs,2029-11-12T00:00:00.000Z,1092,1091.66087084,1,2,9,0,0,2026-11-16T00:00:00.000Z!fsrs,2029-12-10T00:00:00.000Z,1107,1107.06552019,1,2,9,0,0,2026-11-29T00:00:00.000Z-->

When {@{an actor receives a message}@} it may: {@{send other messages}@}; {@{create or stop actors}@}; or {@{change its own behaviour with `context.become`}@}. These capabilities let an actor orchestrate {@{complex workflows without shared mutable data}@}. <!--SR:!fsrs,2030-03-20T00:00:00.000Z,1182,1182.2404257,1,2,9,0,0,2026-12-24T00:00:00.000Z!2027-01-03,278,330!2027-01-08,280,330!2027-01-03,278,330!fsrs,2030-02-14T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-12-15T00:00:00.000Z-->

{@{Stopping an actor}@} releases {@{its resources and removes it from the system}@}. The usual way is to call {@{`stop` on a reference}@}, often from {@{inside the actor itself via `context.stop(self)`}@}: <!--SR:!fsrs,2029-11-04T00:00:00.000Z,1084,1083.94697941,1,2,9,0,0,2026-11-16T00:00:00.000Z!fsrs,2029-12-27T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-11-27T00:00:00.000Z!fsrs,2029-12-08T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-23T00:00:00.000Z!fsrs,2029-11-19T00:00:00.000Z,1096,1095.51488793,1,2,9,0,0,2026-11-19T00:00:00.000Z-->

> [!example] __stopping an actor__
>
> {@{The same actor}@} can terminate by sending {@{a stop signal to its own reference}@}:
>
> ```Scala
> context.stop(self)
> ```
>
> After this call {@{the actor’s mailbox is drained and its resources are reclaimed}@}. Actors may also be stopped externally through {@{`system.actorOf(Props[MyActor])` followed by `system.stop(actor)`}@}. <!--SR:!fsrs,2029-12-13T00:00:00.000Z,1115,1114.75652523,1,2,9,0,0,2026-11-24T00:00:00.000Z!fsrs,2029-10-18T00:00:00.000Z,1072,1072.36160804,1,2,9,0,0,2026-11-11T00:00:00.000Z!fsrs,2029-12-27T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-11-27T00:00:00.000Z!2027-01-14,285,330-->

{@{These primitives}@} give actors {@{a well‑defined lifecycle that fits naturally into the asynchronous, message‑driven model}@}. <!--SR:!fsrs,2029-12-21T00:00:00.000Z,1115,1114.75652523,1,2,9,0,0,2026-12-02T00:00:00.000Z!2027-01-13,286,330-->

### actor encapsulation

Actors expose only {@{a _mailbox_ through an `ActorRef`}@}. {@{No external code}@} can read or modify {@{the internal state of an actor}@}; all interaction must be performed by {@{sending a message}@}. Each actor knows {@{its own address via `self`}@}, and can give that address {@{to others inside a message _implicitly_}@}: <!--SR:!2026-12-31,276,330!2027-01-21,293,330!2027-01-18,288,330!2027-01-03,276,330!fsrs,2029-10-08T00:00:00.000Z,1065,1064.62815785,1,2,9,0,0,2026-11-08T00:00:00.000Z!2027-01-11,285,330-->

> [!example] __passing `self`__
>
> {@{The current actor’s reference}@} is available as {@{`self`}@} and can be sent back to {@{the sender _implicitly_}@}:
>
> ```Scala
> case "get" => sender() ! count          // reply to the caller with `self` implicitly
> ```
>
> Because {@{messages are immutable}@}, {@{no shared data is exposed}@}. <!--SR:!fsrs,2030-03-20T00:00:00.000Z,1182,1182.2404257,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2028-10-23T00:00:00.000Z,703,702.57151752,2.49272837,2,9,0,0,2026-11-20T00:00:00.000Z!fsrs,2030-03-20T00:00:00.000Z,1182,1181.81509617,1,2,9,0,0,2026-12-24T00:00:00.000Z!2027-01-11,285,330!2027-01-13,284,330-->

{@{The encapsulation}@} guarantees that {@{two actors cannot interfere with each other’s state}@}, eliminating {@{races}@}. Actors live in {@{separate heaps}@}; they communicate only through {@{asynchronous messages}@}, so the runtime can schedule {@{them independently without global locks}@}. <!--SR:!fsrs,2029-12-07T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2030-01-18T00:00:00.000Z,1134,1133.95119242,1,2,9,0,0,2026-12-11T00:00:00.000Z!fsrs,2029-10-23T00:00:00.000Z,1076,1076.22532725,1,2,9,0,0,2026-11-12T00:00:00.000Z!fsrs,2030-01-15T00:00:00.000Z,1134,1133.95119242,1,2,9,0,0,2026-12-08T00:00:00.000Z!fsrs,2030-03-20T00:00:00.000Z,1182,1182.2404257,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2029-10-12T00:00:00.000Z,1068,1068.495917,1,2,9,0,0,2026-11-09T00:00:00.000Z-->

### message processing

An actor processes {@{its mailbox _sequentially_}@}. When {@{a message arrives}@} it is {@{dequeued and handled by the current `Receive` function}@}. {@{Changing behaviour with `context.become`}@} takes effect {@{before the next message is taken}@}, so each message is {@{an atomic unit of execution}@}. <!--SR:!fsrs,2029-12-10T00:00:00.000Z,1107,1107.06552019,1,2,9,0,0,2026-11-29T00:00:00.000Z!fsrs,2030-03-01T00:00:00.000Z,1168,1168.38706892,1,2,9,0,0,2026-12-19T00:00:00.000Z!fsrs,2029-12-21T00:00:00.000Z,1115,1114.75652523,1,2,9,0,0,2026-12-02T00:00:00.000Z!2027-01-17,290,330!2027-01-06,281,330!2027-01-24,293,330-->

> [!example] __message order__
>
> {@{An actor that counts up}@} demonstrates {@{this ordering}@}:
>
> ```Scala
> class Counter extends Actor {
>   private var n = 0
>   def receive: Receive =
>     case "inc" => n += 1          // atomic update
>     case "get" => sender() ! n
> }
> ```
>
> If two messages {@{“inc” arrive concurrently}@}, they are {@{queued and executed one after the other}@}; {@{no interleaving can corrupt `n`}@}. <!--SR:!2027-04-10,344,351!2027-04-11,345,351!2027-04-16,350,351!2027-04-19,353,351!2027-04-11,345,351-->

If two messages {@{arrive concurrently}@}, they are {@{queued and executed one after the other}@}; {@{no interleaving can corrupt the actor state}@}. The actor’s {@{single‑threaded model}@} turns {@{locking into simple sequencing}@}. <!--SR:!2027-04-12,346,351!2027-04-14,348,351!2027-04-15,349,351!2027-03-02,328,351!2027-04-17,351,351-->

## entry point

{@{A minimal program}@} that creates {@{a counter}@}, sends {@{three increment messages}@}, asks for {@{the result, prints it}@}, and then {@{stops itself}@} is written as {@{an actor}@}: <!--SR:!fsrs,2029-12-07T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2029-09-17T00:00:00.000Z,1049,1049.13725568,1,2,9,0,0,2026-11-03T00:00:00.000Z!2027-01-05,280,330!fsrs,2029-08-29T00:00:00.000Z,1034,1033.61384781,1,2,9,0,0,2026-10-30T00:00:00.000Z!fsrs,2029-12-13T00:00:00.000Z,1115,1114.75652523,1,2,9,0,0,2026-11-24T00:00:00.000Z!2027-01-14,287,330-->

> [!example] __`Main` actor__
>
> {@{This actor}@} creates {@{a `Counter`}@}, performs {@{some operations on it}@}, and {@{terminates}@}:
>
> ```Scala
> class Main extends Actor {
>   val counter = context.actorOf(Props[Counter], "counter")
>   counter ! "incr"; counter ! "incr"; counter ! "incr"
>   counter ! "get"
>
>   def receive: Receive = {
>     case count: Int =>
>       println(s"count was $count")
>       context.stop(self)
>   }
> }
> ```
>
> {@{The `!` operator}@} posts {@{a message asynchronously}@}, so {@{the main actor continues immediately after sending}@}. When {@{the counter replies with an `Int`}@}, the main actor {@{prints it and then stops itself}@}. <!--SR:!fsrs,2029-10-08T00:00:00.000Z,1065,1064.62815785,1,2,9,0,0,2026-11-08T00:00:00.000Z!2027-01-03,276,330!fsrs,2029-12-03T00:00:00.000Z,1107,1107.06552019,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2029-11-12T00:00:00.000Z,1092,1091.66087084,1,2,9,0,0,2026-11-16T00:00:00.000Z!fsrs,2029-12-26T00:00:00.000Z,1119,1118.59914239,1,2,9,0,0,2026-12-03T00:00:00.000Z!fsrs,2030-01-15T00:00:00.000Z,1134,1133.95119242,1,2,9,0,0,2026-12-08T00:00:00.000Z!2026-12-28,271,330!fsrs,2029-12-27T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-11-27T00:00:00.000Z!2027-01-06,278,330-->

### bank account example

In {@{an actor‑based design}@}, {@{a `BankAccount`}@} exposes only {@{two operations: `Deposit` and `Withdraw`}@}. The messages are declared {@{in the companion object}@} so they can be {@{imported elsewhere without leaking implementation details}@}. <!--SR:!fsrs,2029-12-18T00:00:00.000Z,1119,1118.59914239,1,2,9,0,0,2026-11-25T00:00:00.000Z!2027-01-15,288,330!2027-01-23,292,330!fsrs,2029-12-27T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-11-27T00:00:00.000Z!fsrs,2030-02-07T00:00:00.000Z,1149,1149.27403969,1,2,9,0,0,2026-12-16T00:00:00.000Z-->

> [!example] __`BankAccount` messages__
>
> {@{The messages}@} are declared {@{in the companion object}@} so they can be {@{imported elsewhere without leaking implementation details}@}.
>
> ```Scala
> object BankAccount {
>   case class Deposit(amount: BigInt) { require(amount > 0) }
>   case class Withdraw(amount: BigInt) { require(amount > 0) }
>   case object Done
>   case object Failed
> }
> ```
<!--SR:!fsrs,2029-12-07T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2029-12-13T00:00:00.000Z,1115,1114.75652523,1,2,9,0,0,2026-11-24T00:00:00.000Z!fsrs,2029-10-18T00:00:00.000Z,1072,1072.36160804,1,2,9,0,0,2026-11-11T00:00:00.000Z-->

{@{The actor itself}@} keeps {@{a mutable balance}@} and replies with {@{`Done` or `Failed`}@}. When it {@{receives a `Withdraw`}@}, the amount is checked {@{against the current balance}@}; if insufficient, it signals {@{failure}@}. <!--SR:!fsrs,2029-10-17T00:00:00.000Z,1072,1072.36160804,1,2,9,0,0,2026-11-10T00:00:00.000Z!fsrs,2029-10-03T00:00:00.000Z,1061,1060.7584061,1,2,9,0,0,2026-11-07T00:00:00.000Z!2027-01-06,278,330!2027-01-15,288,330!2027-01-03,278,330!2027-01-06,281,330-->

> [!example] __BankAccount actor__
>
> {@{The actor itself}@} keeps {@{a mutable balance}@} and replies with {@{`Done` or `Failed`}@}. When it {@{receives a `Withdraw`}@}, the amount is checked {@{against the current balance}@}; if insufficient, it signals {@{failure}@}.
>
> ```Scala
> class BankAccount extends Actor {
>   import BankAccount._
>   private var balance = BigInt(0)
>   def receive: Receive =
>     case Deposit(a)          => balance += a; sender() ! Done
>     case Withdraw(a) if a <= balance =>
>       balance -= a; sender() ! Done
>     case _                    => sender() ! Failed
> }
> ```
<!--SR:!fsrs,2030-01-25T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-10T00:00:00.000Z!fsrs,2030-03-22T00:00:00.000Z,1184,1183.64577796,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2030-03-21T00:00:00.000Z,1183,1183.23052139,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2029-09-22T00:00:00.000Z,1053,1053.01305103,1,2,9,0,0,2026-11-04T00:00:00.000Z!fsrs,2029-12-07T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-22T00:00:00.000Z!2026-12-31,276,330-->

{@{A `WireTransfer` actor}@} demonstrates how {@{two bank accounts can cooperate without shared state}@}. It first asks {@{the source account to withdraw}@}, waits for {@{its reply}@}, and only then {@{deposits into the destination}@}. <!--SR:!2027-01-12,285,330!fsrs,2029-12-18T00:00:00.000Z,1119,1118.59914239,1,2,9,0,0,2026-11-25T00:00:00.000Z!2027-01-16,286,330!fsrs,2029-09-28T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-11-06T00:00:00.000Z!2027-01-02,277,330-->

> [!example] __`WireTransfer` actor__
>
> It first asks {@{the source account to withdraw}@}, waits for {@{its reply}@}, and only then {@{deposits into the destination}@}.
>
> ```Scala
> object WireTransfer {
>   case class Transfer(from: ActorRef, to: ActorRef, amount: BigInt)
>   case object Done; case object Failed
> }
>
> class WireTransfer extends Actor {
>   import WireTransfer._
>   def receive: Receive = {
>     case Transfer(f, t, a) =>
>       f ! BankAccount.Withdraw(a)
>       context.become(awaitWithdraw(t, a, sender()))
>   }
>
>   private def awaitWithdraw(to: ActorRef,
>                             amount: BigInt,
>                             client: ActorRef): Receive = {
>     case BankAccount.Done   => to ! BankAccount.Deposit(amount); context.become(awaitDeposit(client))
>     case BankAccount.Failed => client ! Failed; context.stop(self)
>   }
>
>   private def awaitDeposit(client: ActorRef): Receive = {
>     case BankAccount.Done => client ! Done; context.stop(self)
>     case _                => client ! Failed; context.stop(self)
>   }
> }
> ```
<!--SR:!2027-01-14,285,330!2026-12-30,275,330!fsrs,2029-12-05T00:00:00.000Z,1103,1103.2172026,1,2,9,0,0,2026-11-28T00:00:00.000Z-->

{@{The actor hierarchy}@} is therefore {@{safe and composable}@}: each account owns {@{its own balance}@}, {@{the transfer logic}@} runs {@{in a separate actor}@}, and all communication proceeds {@{through immutable messages}@}. This pattern illustrates how actors avoid {@{shared‑memory pitfalls}@} while enabling {@{fine‑grained concurrent interactions}@}. <!--SR:!2027-01-06,281,330!fsrs,2030-01-10T00:00:00.000Z,1130,1130.11601442,1,2,9,0,0,2026-12-07T00:00:00.000Z!fsrs,2029-12-15T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-30T00:00:00.000Z!fsrs,2029-09-17T00:00:00.000Z,1049,1049.13725568,1,2,9,0,0,2026-11-03T00:00:00.000Z!fsrs,2030-01-10T00:00:00.000Z,1130,1130.11601442,1,2,9,0,0,2026-12-07T00:00:00.000Z!2027-01-10,284,330!fsrs,2029-10-03T00:00:00.000Z,1061,1060.7584061,1,2,9,0,0,2026-11-07T00:00:00.000Z!2026-12-31,276,330-->

## message delivery

{@{Actor communication}@} is {@{asynchronous and, by its nature, unreliable}@}. {@{A send}@} may {@{drop the packet or duplicate it}@}. {@{The three classical delivery semantics}@} are: {@{_at-most-once_, _at-least-once_, and _exactly-once_}@}. <!--SR:!fsrs,2029-11-12T00:00:00.000Z,1092,1091.66087084,1,2,9,0,0,2026-11-16T00:00:00.000Z!fsrs,2029-12-05T00:00:00.000Z,1103,1103.2172026,1,2,9,0,0,2026-11-28T00:00:00.000Z!2027-01-02,275,330!2027-01-22,294,330!fsrs,2030-03-20T00:00:00.000Z,1180,1179.83367202,1,2,9,0,0,2026-12-26T00:00:00.000Z!fsrs,2030-03-11T00:00:00.000Z,1173,1173.20463084,1,2,9,0,0,2026-12-24T00:00:00.000Z-->

- _at-most-once_: ::@:: a single send may be dropped or delivered once; the receiver must tolerate loss. <!--SR:!fsrs,2029-12-08T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-23T00:00:00.000Z!2027-01-09,283,330-->
- _at-least-once_: ::@:: the sender repeats until it receives an acknowledgment, so the message is delivered one or more times. <!--SR:!2027-01-17,290,330!2027-01-13,284,330-->
- _exactly-once_: ::@:: the system guarantees that only the first reception is processed, typically by combining at‑least‑once delivery with idempotent handlers or persistent state. <!--SR:!fsrs,2029-12-05T00:00:00.000Z,1103,1103.2172026,1,2,9,0,0,2026-11-28T00:00:00.000Z!2027-01-05,280,330-->

One may rely on {@{business logic}@} to {@{ignore duplicates}@}. {@{Akka actors}@} provide {@{persistence primitives}@} that let {@{a message be stored and replayed}@}, enabling {@{exactly‑once processing}@} when coupled with {@{unique correlation IDs}@}. <!--SR:!fsrs,2029-09-27T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-11-05T00:00:00.000Z!fsrs,2029-10-18T00:00:00.000Z,1072,1072.36160804,1,2,9,0,0,2026-11-11T00:00:00.000Z!2027-01-19,291,330!fsrs,2029-12-22T00:00:00.000Z,1122,1122.43990816,1,2,9,0,0,2026-11-26T00:00:00.000Z!fsrs,2029-09-22T00:00:00.000Z,1053,1053.01305103,1,2,9,0,0,2026-11-04T00:00:00.000Z!2027-01-19,291,330!2027-01-07,279,330-->

> [!example] __reliable transfer using IDs__
>
> {@{A simple way}@} to make {@{a `WireTransfer` reliable}@} is to {@{attach an ID and persist the operation}@}:
>
> ```Scala
> object WireTransfer {
>   case class Transfer(id: String, from: ActorRef, to: ActorRef, amount: BigInt)
> }
>
> // in WireTransfer.receive
> case WireTransfer.Transfer(id, f, t, a) =>
>   persist(Transfer(id, f, t, a)) { _ => … }   // store before sending
> ```
>
> {@{The actor}@} can later replay {@{the stored record}@} if it crashes, ensuring that {@{every transfer is processed exactly once}@}. <!--SR:!fsrs,2029-10-08T00:00:00.000Z,1065,1064.62815785,1,2,9,0,0,2026-11-08T00:00:00.000Z!fsrs,2030-03-21T00:00:00.000Z,1183,1183.23052139,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2030-03-30T00:00:00.000Z,1190,1189.85985823,1,2,9,0,0,2026-12-26T00:00:00.000Z!fsrs,2030-02-14T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-12-15T00:00:00.000Z!fsrs,2030-03-10T00:00:00.000Z,1172,1171.79175796,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2029-11-07T00:00:00.000Z,1088,1087.80493378,1,2,9,0,0,2026-11-15T00:00:00.000Z-->

When {@{several messages are sent to the same recipient}@} they keep {@{the order in which they were issued}@}; this is {@{an Akka‑specific guarantee}@}. {@{Messages to different actors}@} may arrive {@{interleaved arbitrarily}@}. {@{The lack of global ordering}@} means a system must reason about {@{partial orders when composing components}@}, but {@{the single‑threaded mailbox}@} guarantees that each message is {@{processed atomically and that no two messages can be handled simultaneously by one actor}@}. <!--SR:!fsrs,2030-02-15T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-12-16T00:00:00.000Z!fsrs,2030-03-21T00:00:00.000Z,1183,1183.23052139,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2030-02-17T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-12-18T00:00:00.000Z!fsrs,2029-12-08T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-23T00:00:00.000Z!fsrs,2029-10-12T00:00:00.000Z,1068,1068.495917,1,2,9,0,0,2026-11-09T00:00:00.000Z!fsrs,2029-12-07T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2030-03-18T00:00:00.000Z,1178,1178.42810815,1,2,9,0,0,2026-12-26T00:00:00.000Z!fsrs,2029-12-07T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2030-03-20T00:00:00.000Z,1182,1181.81509617,1,2,9,0,0,2026-12-24T00:00:00.000Z-->

## web client example

{@{The design}@} starts by decomposing {@{the crawling task into independent units that communicate only through messages}@}. Actors are considered {@{replaceable “people”}@}; {@{their interactions}@} are drawn in {@{a diagram}@}, but {@{the concrete implementation is free to change}@} as long as {@{the message protocol remains unchanged}@}. {@{A link‑checker actor system}@} follows this pattern: {@{a `Receptionist`}@} receives {@{client requests}@}, spawns {@{a `Controller` per request}@}, and the controller creates {@{`Getter` actors for each discovered link}@} until {@{a depth limit is reached}@}. <!--SR:!fsrs,2030-03-16T00:00:00.000Z,1178,1178.00364035,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2030-01-20T00:00:00.000Z,1138,1137.78464757,1,2,9,0,0,2026-12-09T00:00:00.000Z!2026-12-30,275,330!fsrs,2029-12-07T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2030-03-30T00:00:00.000Z,1190,1189.85985823,1,2,9,0,0,2026-12-26T00:00:00.000Z!2027-01-15,285,330!2027-01-10,284,330!fsrs,2029-12-06T00:00:00.000Z,1110,1109.50126871,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2030-03-01T00:00:00.000Z,1168,1168.38706892,1,2,9,0,0,2026-12-19T00:00:00.000Z!2026-12-31,276,330!fsrs,2030-01-30T00:00:00.000Z,1145,1145.44606232,1,2,9,0,0,2026-12-12T00:00:00.000Z!2027-01-14,285,330!2027-01-14,287,330-->

{@{A naive version of `WebClient.get`}@} blocks {@{the calling actor, tying up a thread}@}: <!--SR:!fsrs,2029-12-02T00:00:00.000Z,1106,1105.65458238,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2030-02-09T00:00:00.000Z,1153,1153.10014712,1,2,9,0,0,2026-12-14T00:00:00.000Z-->

> [!example] __blocking web client__
>
> {@{A naive version of `WebClient.get`}@} waits for {@{the HTTP response}@} before returning.
>
> ```Scala
> val client = new AsyncHttpClient
> def get(url: String): String =
>   val resp = client.prepareGet(url).execute().get
>   if (resp.getStatusCode < 400)
>     resp.getResponseBodyExcerpt(131072)
>   else throw BadStatus(resp.getStatusCode)
> ```
<!--SR:!2027-01-11,285,330!2026-12-30,275,330-->

{@{The non‑blocking version}@} uses {@{a `Future` and the actor’s dispatcher}@}: <!--SR:!fsrs,2029-12-30T00:00:00.000Z,1122,1122.43990816,1,2,9,0,0,2026-12-04T00:00:00.000Z!2027-01-16,289,330-->

> [!example] __non‑blocking web client__
>
> {@{The result}@} is wrapped in {@{a `Future`}@}, allowing {@{the caller to continue immediately}@}.
>
> ```Scala
> private val client = new AsyncHttpClient
> def get(url: String)(using exec: Executor): Future[String] =
>   val f = client.prepareGet(url).execute()
>   val p = Promise[String]()
>   f.addListener(new Runnable {
>     def run =
>       val r = f.get
>       if (r.getStatusCode < 400) p.success(r.getResponseBodyExcerpt(131072))
>       else p.failure(BadStatus(r.getStatusCode))
>   }, exec)
>   p.future
> ```
<!--SR:!fsrs,2030-01-25T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-10T00:00:00.000Z!2026-12-31,276,330!2027-01-22,291,330-->

{@{A `Getter` actor}@} fetches {@{a URL asynchronously}@}, extracts {@{links with Jsoup}@}, forwards them to {@{its parent controller}@}, and stops {@{itself when finished or on failure}@}. {@{The `pipeTo` helper}@} simplifies sending {@{the future result back to the actor}@}. <!--SR:!2027-01-25,294,330!2027-01-04,279,330!2027-01-18,290,330!fsrs,2029-12-22T00:00:00.000Z,1122,1122.43990816,1,2,9,0,0,2026-11-26T00:00:00.000Z!fsrs,2029-12-21T00:00:00.000Z,1115,1114.75652523,1,2,9,0,0,2026-12-02T00:00:00.000Z!2027-01-21,293,330!fsrs,2029-09-27T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-11-05T00:00:00.000Z-->

> [!example] __`Getter` actor__
>
> {@{A `Getter` actor}@} fetches {@{a URL asynchronously}@}, extracts {@{links with Jsoup}@}, forwards them to {@{its parent controller}@}, and stops {@{itself when finished or on failure}@}. {@{The `pipeTo` helper}@} simplifies sending {@{the future result back to the actor}@}.
>
> ```Scala
> class Getter(url: String, depth: Int) extends Actor:
>   given exec = context.dispatcher
>   WebClient.get(url).pipeTo(self)
>   def receive =
>     case body: String =>
>       for (link <- findLinks(body)) context.parent ! Controller.Check(link, depth-1)
>       stop()
>     case _: Status.Failure => stop()
>     case Abort => stop()
>   private def stop(): Unit =
>     context.parent ! Done
>     context.stop(self)
> ```
<!--SR:!fsrs,2030-01-20T00:00:00.000Z,1138,1137.78464757,1,2,9,0,0,2026-12-09T00:00:00.000Z!2026-12-29,272,330!fsrs,2029-08-19T00:00:00.000Z,1026,1025.83973773,1,2,9,0,0,2026-10-28T00:00:00.000Z!2027-01-09,283,330!fsrs,2029-09-17T00:00:00.000Z,1049,1049.13725568,1,2,9,0,0,2026-11-03T00:00:00.000Z!fsrs,2029-12-15T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-30T00:00:00.000Z!fsrs,2030-03-01T00:00:00.000Z,1168,1168.38706892,1,2,9,0,0,2026-12-19T00:00:00.000Z-->

{@{The `Controller`}@} keeps {@{a cache of already visited URLs}@} and {@{a set of running getters}@}. When {@{all children finish}@}, it reports {@{the collected links back to its parent}@}. <!--SR:!2027-01-19,289,330!fsrs,2029-12-10T00:00:00.000Z,1107,1107.06552019,1,2,9,0,0,2026-11-29T00:00:00.000Z!fsrs,2030-01-30T00:00:00.000Z,1145,1145.44606232,1,2,9,0,0,2026-12-12T00:00:00.000Z!fsrs,2030-02-04T00:00:00.000Z,1149,1149.27403969,1,2,9,0,0,2026-12-13T00:00:00.000Z!fsrs,2029-12-13T00:00:00.000Z,1115,1114.75652523,1,2,9,0,0,2026-11-24T00:00:00.000Z-->

> [!example] __`Controller` actor__
>
> {@{The `Controller`}@} keeps {@{a cache of already visited URLs}@} and {@{a set of running getters}@}. When {@{all children finish}@}, it reports {@{the collected links back to its parent}@}.
>
> ```Scala
> class Controller extends Actor with ActorLogging:
>   var cache = Set.empty[String]
>   var children = Set.empty[ActorRef]
>   def receive =
>     case Check(url, depth) =>
>       if (!cache(url) && depth > 0) {
>         val c = context.actorOf(Props(new Getter(url, depth-1)))
>         children += c
>       }
>       cache += url
>     case Done =>
>       children -= sender()
>       if (children.isEmpty) context.parent ! Result(cache)
> ```
<!--SR:!2026-12-31,273,330!fsrs,2029-10-28T00:00:00.000Z,1080,1080.08717202,1,2,9,0,0,2026-11-13T00:00:00.000Z!fsrs,2030-02-14T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-12-15T00:00:00.000Z!2027-01-20,292,330!2027-01-11,285,330-->

Actors can schedule {@{timeouts via the actor system’s scheduler}@}. {@{A controller}@} that aborts {@{all unfinished getters after a fixed delay}@} is shown; {@{the timeout message}@} is sent to {@{the controller itself}@}, preserving {@{encapsulation}@}. <!--SR:!fsrs,2029-12-26T00:00:00.000Z,1119,1118.59914239,1,2,9,0,0,2026-12-03T00:00:00.000Z!2026-12-30,275,330!fsrs,2030-03-14T00:00:00.000Z,1176,1176.0199518,1,2,9,0,0,2026-12-24T00:00:00.000Z!2027-01-20,290,330!fsrs,2029-12-15T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-30T00:00:00.000Z!fsrs,2030-02-15T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-12-16T00:00:00.000Z-->

> [!example] __`Controller` with overall timeout__
>
> Actors can schedule {@{timeouts via the actor system’s scheduler}@}. {@{A controller}@} that aborts {@{all unfinished getters after a fixed delay}@} is shown; {@{the timeout message}@} is sent to {@{the controller itself}@}, preserving {@{encapsulation}@}.
>
> ```Scala
> class Controller extends Actor with ActorLogging:
>   import context.dispatcher
>   var children = Set.empty[ActorRef]
>   context.system.scheduler.scheduleOnce(10.seconds, self, Timeout)
>   def receive =
>     case Timeout => children.foreach(_ ! Abort)
>     // other cases …
> ```
>
> {@{Note that `scheduleOnce`}@} also accepts {@{a runnable}@}. However, we cannot use it to {@{_directly_ run `children.foreach(_ ! Abort)`}@} as it {@{breaks encapsulation}@}. That is, the actor state is {@{accessed from outside the actor's `receive` function}@}. <!--SR:!fsrs,2029-10-17T00:00:00.000Z,1072,1072.36160804,1,2,9,0,0,2026-11-10T00:00:00.000Z!fsrs,2029-10-08T00:00:00.000Z,1065,1064.62815785,1,2,9,0,0,2026-11-08T00:00:00.000Z!2027-01-22,291,330!fsrs,2030-01-04T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-12-05T00:00:00.000Z!fsrs,2028-11-01T00:00:00.000Z,710,710.13394084,2.49272837,2,9,0,0,2026-11-22T00:00:00.000Z!2027-01-06,281,330!fsrs,2029-09-22T00:00:00.000Z,1053,1053.01305103,1,2,9,0,0,2026-11-04T00:00:00.000Z!fsrs,2030-02-12T00:00:00.000Z,1153,1153.10014712,1,2,9,0,0,2026-12-17T00:00:00.000Z!fsrs,2028-11-09T00:00:00.000Z,715,715.17050691,2.49272837,2,9,0,0,2026-11-25T00:00:00.000Z!2027-01-17,287,330!2027-01-21,293,330-->

{@{A `Cache` actor}@} may be {@{further split from the `Controller` actor}@}. <!--SR:!fsrs,2029-10-17T00:00:00.000Z,1072,1072.36160804,1,2,9,0,0,2026-11-10T00:00:00.000Z!fsrs,2029-11-09T00:00:00.000Z,1088,1087.80493378,1,2,9,0,0,2026-11-17T00:00:00.000Z-->

> [!example] __`Cache` actor with futures__
>
> {@{A `Cache` actor}@} may be {@{further split from the `Controller` actor}@}.
>
> ```Scala
> class Cache extends Actor:
>   var cache = Map.empty[String, String]
>   def receive =
>     case Get(url) =>
>       if (cache contains url) sender() ! cache(url)
>       else
>         val client = sender()
>         WebClient.get(url).map(Result(client, url, _)) pipeTo self
>     case Result(client, url, body) =>
>       cache += url -> body
>       client ! body
> ```
<!--SR:!2027-01-17,290,330!fsrs,2030-01-20T00:00:00.000Z,1138,1137.78464757,1,2,9,0,0,2026-12-09T00:00:00.000Z-->

{@{The `Receptionist`}@} {@{serialises incoming requests}@} and limits {@{the number of concurrent crawls}@}. It uses {@{`context.become`}@} to switch between {@{waiting and running states}@} while keeping state {@{local to each behavior}@}. <!--SR:!fsrs,2029-12-27T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-11-27T00:00:00.000Z!fsrs,2029-12-15T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-30T00:00:00.000Z!2027-01-11,285,330!2027-01-20,292,330!fsrs,2029-09-12T00:00:00.000Z,1045,1045.2595081,1,2,9,0,0,2026-11-02T00:00:00.000Z!fsrs,2030-03-31T00:00:00.000Z,1191,1191.26470738,1,2,9,0,0,2026-12-26T00:00:00.000Z-->

> [!example] __`Receptionist` actor__
>
> {@{The `Receptionist`}@} {@{serialises incoming requests}@} and limits {@{the number of concurrent crawls}@}. It uses {@{`context.become`}@} to switch between {@{waiting and running states}@} while keeping state {@{local to each behavior}@}.
>
> ```Scala
> class Receptionist extends Actor:
>   def receive = waiting
>   val waiting: Receive =
>     case Get(url) => context.become(runNext(Vector(Job(sender(), url))))
>   def runNext(queue: Vector[Job]): Receive =
>     case Controller.Result(links) =>
>       queue.head.client ! Result(queue.head.url, links)
>       context.stop(sender())
>       context.become(runNext(queue.tail))
>     case Get(url) => enqueueJob(queue, Job(sender(), url))
>   def enqueueJob(q: Vector[Job], job: Job): Receive =
>     if q.size > 3 then sender() ! Failed(job.url)
>     else runNext(q :+ job)
> ```
<!--SR:!fsrs,2029-11-07T00:00:00.000Z,1088,1087.80493378,1,2,9,0,0,2026-11-15T00:00:00.000Z!2026-12-30,275,330!fsrs,2029-11-18T00:00:00.000Z,1096,1095.51488793,1,2,9,0,0,2026-11-18T00:00:00.000Z!fsrs,2029-12-27T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-11-27T00:00:00.000Z!fsrs,2029-11-02T00:00:00.000Z,1084,1083.94697941,1,2,9,0,0,2026-11-14T00:00:00.000Z!fsrs,2030-01-04T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-12-05T00:00:00.000Z-->

{@{These pieces}@} together form {@{a fully non‑blocking crawler}@} that scales with {@{the number of available cores}@} and demonstrates {@{key actor‑model idioms}@}. <!--SR:!2026-12-27,272,330!fsrs,2029-12-02T00:00:00.000Z,1106,1105.65458238,1,2,9,0,0,2026-11-22T00:00:00.000Z!2027-01-21,293,330!2026-12-31,276,330-->

## actor application

{@{Actors}@} are conceived as {@{replaceable workers that communicate only through messages}@}. {@{The design of an actor application}@} starts by decomposing {@{the task into independent actors}@}, drawing {@{a diagram of their interactions}@} and then wiring them together with {@{simple message types}@}. Then, following {@{the principles below}@} to implement {@{the actor application}@}. <!--SR:!fsrs,2029-12-22T00:00:00.000Z,1122,1122.43990816,1,2,9,0,0,2026-11-26T00:00:00.000Z!2027-01-20,292,330!2026-12-30,275,330!2026-12-27,270,330!2027-01-18,290,330!fsrs,2029-12-02T00:00:00.000Z,1106,1105.65458238,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2030-01-20T00:00:00.000Z,1138,1137.78464757,1,2,9,0,0,2026-12-09T00:00:00.000Z!fsrs,2029-11-13T00:00:00.000Z,1092,1091.66087084,1,2,9,0,0,2026-11-17T00:00:00.000Z-->

Actors are {@{_event‑driven_}@}: they wait for {@{a message in their mailbox}@} and then {@{process it}@}. Because {@{sending a message is an asynchronous operation}@}, the sender continues {@{immediately without blocking}@}. This pattern keeps {@{the system responsive even under heavy load}@} and aligns with {@{reactive streams principles where data flows through event pipelines}@}. <!--SR:!fsrs,2030-03-31T00:00:00.000Z,1191,1191.26470738,1,2,9,0,0,2026-12-26T00:00:00.000Z!2027-01-17,290,330!2027-01-04,279,330!fsrs,2029-11-27T00:00:00.000Z,1103,1103.2172026,1,2,9,0,0,2026-11-20T00:00:00.000Z!2027-01-02,277,330!fsrs,2029-12-30T00:00:00.000Z,1122,1122.43990816,1,2,9,0,0,2026-12-04T00:00:00.000Z!fsrs,2030-01-25T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-10T00:00:00.000Z-->

{@{An actor’s code}@} runs on {@{a dispatcher—a thread pool that can be shared among many actors}@}. The same dispatcher often executes {@{`Future` computations as well}@}, allowing actors to {@{off‑load work without spawning extra threads}@}. {@{Choosing an appropriate dispatcher (e.g., a bounded thread pool)}@} prevents actors from exhausting {@{system resources}@}. <!--SR:!fsrs,2030-01-10T00:00:00.000Z,1130,1130.11601442,1,2,9,0,0,2026-12-07T00:00:00.000Z!fsrs,2030-01-04T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-12-05T00:00:00.000Z!2027-01-24,293,330!fsrs,2029-10-30T00:00:00.000Z,1080,1080.08717202,1,2,9,0,0,2026-11-15T00:00:00.000Z!fsrs,2029-10-23T00:00:00.000Z,1076,1076.22532725,1,2,9,0,0,2026-11-12T00:00:00.000Z!fsrs,2030-03-10T00:00:00.000Z,1172,1171.79175796,1,2,9,0,0,2026-12-24T00:00:00.000Z-->

Actors should expose only {@{immutable data to callers}@}. Inside an actor, {@{mutable fields may be used}@}, but they are never {@{shared with other code}@}. When an actor replies, it sends {@{a copy of its internal data rather than the original object}@}. Using {@{immutable snapshots}@} guarantees that {@{concurrent reads do not corrupt state}@}. <!--SR:!2027-01-16,289,330!2027-01-06,281,330!fsrs,2029-12-07T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2030-02-14T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-12-15T00:00:00.000Z!fsrs,2030-02-02T00:00:00.000Z,1145,1145.44606232,1,2,9,0,0,2026-12-15T00:00:00.000Z!fsrs,2029-12-05T00:00:00.000Z,1103,1103.2172026,1,2,9,0,0,2026-11-28T00:00:00.000Z-->

Actors often have {@{several logical states (e.g., idle, processing)}@}. The {@{`context.become` method}@} replaces {@{the current message handler with a new one and optionally keeps the old state}@}. {@{State‑specific logic is thus kept local}@}, reducing {@{accidental interaction with unrelated behaviours}@}. <!--SR:!fsrs,2030-01-13T00:00:00.000Z,1130,1130.11601442,1,2,9,0,0,2026-12-10T00:00:00.000Z!fsrs,2030-03-30T00:00:00.000Z,1190,1189.85985823,1,2,9,0,0,2026-12-26T00:00:00.000Z!fsrs,2029-10-03T00:00:00.000Z,1061,1060.7584061,1,2,9,0,0,2026-11-07T00:00:00.000Z!fsrs,2030-01-15T00:00:00.000Z,1134,1133.95119242,1,2,9,0,0,2026-12-08T00:00:00.000Z!fsrs,2029-10-03T00:00:00.000Z,1061,1060.7584061,1,2,9,0,0,2026-11-07T00:00:00.000Z-->

When an actor sends {@{a blocking message to another actor}@} or starts {@{a `Future`}@}, the original actor must not read {@{its own mutable fields until the callback completes}@}. Any required data should be {@{copied into the message}@} so that it remains {@{valid during the call}@}. <!--SR:!fsrs,2030-02-04T00:00:00.000Z,1149,1149.27403969,1,2,9,0,0,2026-12-13T00:00:00.000Z!fsrs,2029-12-15T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-30T00:00:00.000Z!2027-01-15,288,330!2027-01-09,283,330!fsrs,2029-11-14T00:00:00.000Z,1092,1091.66087084,1,2,9,0,0,2026-11-18T00:00:00.000Z-->

By following {@{these guidelines}@}, {@{Scala actors}@} can form {@{robust, scalable reactive applications}@} without {@{the pitfalls of shared‑memory synchronization}@}. <!--SR:!fsrs,2030-02-09T00:00:00.000Z,1153,1153.10014712,1,2,9,0,0,2026-12-14T00:00:00.000Z!2027-01-01,274,330!fsrs,2029-11-07T00:00:00.000Z,1088,1087.80493378,1,2,9,0,0,2026-11-15T00:00:00.000Z!fsrs,2028-02-21T00:00:00.000Z,562,562.03288223,1,2,8,0,0,2026-08-08T00:00:00.000Z-->
