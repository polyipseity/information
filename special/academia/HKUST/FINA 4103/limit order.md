---
aliases:
  - ask order
  - bid order
  - limit buy
  - limit order
  - limit sell
  - marketable limit order
tags:
  - flashcard/active/special/academia/HKUST/FINA_4103/limit_order
  - language/in/English
---

# limit order

A _limit order_ is an order to buy or sell a security at a specified price or better. A buy limit order sets the most a buyer will pay (the bid price); a sell limit order sets the least a seller will accept (the ask price). A limit order is a commitment to trade that may never find a counterparty; it stays unfilled until the market reaches its price.

Starting from an empty book, a limit sell for 100 shares at 100 dollars places 100 shares on the ask side. A limit buy for 50 shares at 99 dollars places 50 shares on the bid side. A buy at 101 dollars instead would cross the best ask and execute immediately.

---

Flashcards for this section are as follows:

- what a limit order specifies ::@:: The most a buyer will pay (buy limit) or the least a seller will accept (sell limit). <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- what happens to an unfilled limit order ::@:: It stays on the book, waiting for a counterparty, and may never find one. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- who limit orders are for ::@:: Patient but price-sensitive traders who want to control execution price. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- what a limit buy at 101 dollars does against a best ask of 100 dollars ::@:: It crosses the spread and executes immediately. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->

## liquidity provision

Standing limit orders supply liquidity: they sit on the book and wait for incoming orders, and together they are the set of trading opportunities in the market.

---

Flashcards for this section are as follows:

- how limit orders relate to liquidity ::@:: They supply it: standing orders wait on the book for incoming orders. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- what the collection of limit orders is ::@:: The set of trading opportunities in the market. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->

### marketable limit orders

A _marketable limit order_ has a bid at or above the best ask, or an ask at or below the best bid, so it takes liquidity rather than providing it. Once fully executed it is indistinguishable from a market order, but ex ante the trader still names a price that a market order leaves open.

---

Flashcards for this section are as follows:

- what a marketable limit order is ::@:: A limit order with a bid at or above the best ask, or an ask at or below the best bid, so it takes liquidity. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- how a marketable limit order compares to a market order ::@:: Identical once fully executed, but the trader still names a price, so the unfilled part never executes beyond that bound. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->

## price-time priority

When multiple limit orders compete for execution, _price-time priority_ decides who trades: better prices first, so on a book of competing sell orders the lower ask sits higher, and among same-price orders, first come first served.

Once the liquidity at a price has been consumed, the orders queued behind it are served next. Whoever refills that price first takes the front of the queue, so a maker is racing the orders already waiting there.

Li, Ye, and Zheng (2022, _Journal of Financial Economics_ (JFE)) measure that race as a contest for front queue position. They count a non-marketable limit order as a _first responder_ when it refills the price where liquidity was consumed, within 0.1 seconds of the order that took it. Their sample averages 495 first responders a day against 1,652 trades, about one contested refill for every three trades, so the race for front position is routine. 75.6% of those first responders are [do-not-ship](do-not-ship%20order.md) limit orders against 24.4% day limit orders, so the race is fought mostly in the do-not-ship form.

---

Flashcards for this section are as follows:

- what price-time priority means ::@:: Better prices execute first, and among same-price orders, first come first served. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- why a speed race follows a liquidity consumption ::@:: The orders queued behind the price are served next, so the first to refill it takes the front of the queue. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- what a first responder is ::@:: A non-marketable limit order that refills the price where liquidity was consumed, within 0.1 seconds of the order that took it. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- average first responders per day against average trades per day ::@:: 495 against 1,652, about one contested refill for every three trades. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- share of first responders that are do-not-ship limit orders ::@:: 75.6%, against 24.4% day limit orders, so the race is fought mostly in the do-not-ship form. <!--SR:!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z!fsrs,2027-01-23T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-18T00:00:00.000Z-->
- which study counts the race for front queue position through first responders, a non-marketable limit order refilling a consumed price within 0.1 seconds? ::@:: Sida Li, Mao Ye and Miles Zheng, 2022, Journal of Financial Economics (JFE), "Refusing the best price?". <!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

## execution quality

Limit and market orders differ in two ways that push against each other: execution risk and execution price.

---

Flashcards for this section are as follows:

- two dimensions on which limit and market orders differ ::@:: Execution risk and execution price. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->

### execution risk

A limit order does not guarantee execution: the market may never reach the specified price, or the order may fill only partially. A market order executes immediately upon submission, so its trading need is almost always fulfilled.

---

Flashcards for this section are as follows:

- what execution risk a limit order carries ::@:: It may not fill at all, or may fill only partially. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- how a market order compares on execution risk ::@:: It executes immediately upon submission, so its need is almost always fulfilled. <!--SR:!fsrs,2027-08-29T00:00:00.000Z,253,252.59352738,1,2,3,0,0,2026-12-19T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- what a partial fill leaves behind ::@:: A smaller order still resting on the book. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->

### execution price

A market order is likely to execute at an inferior price, because it gives up price control. A limit order always trades at a price at least as good as the one it names.

---

Flashcards for this section are as follows:

- why a market order may execute at an inferior price ::@:: It gives up price control. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- how a limit order compares on execution price ::@:: It always trades at a price at least as good as the one it names. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
