---
aliases:
  - stop order
  - stop-limit order
  - stop-market order
  - trigger price
tags:
  - flashcard/active/special/academia/HKUST/FINA_4103/stop_order
  - language/in/English
---

# stop order

A _stop order_ specifies a trigger (stop) price $P_S$ and stays dormant until the last execution price reaches that level. A buy stop triggers when the price rises to $P_S$; a sell stop triggers when it falls to $P_S$ or below. Once triggered, the order becomes either a limit order (stop-limit) or a market order (stop-market).

---

Flashcards for this section are as follows:

- what a stop order specifies ::@:: A trigger price at which the order activates. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- when a buy stop order triggers ::@:: When the last execution price rises to the stop price or above. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- when a sell stop order triggers ::@:: When the last execution price falls to the stop price or below. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- why a stop order does not execute before its trigger ::@:: It stays dormant until the last execution price reaches the trigger. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- what a sell stop does when the price prints exactly at the stop price ::@:: It activates, and the stop-limit sell is placed on the book at its ask. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->

## stop-limit and stop-market

A stop-limit sell for 100 shares at ask = 113 dollars with stop price 115 dollars holds the stock until the price reaches the stop.

If the price falls to 115 dollars, the stop-limit sell is placed on the book at 113 dollars. At 117 dollars instead, it is placed at 117, above the market, and waits for a buyer to reach it. A stop-market sell executes as a market order once the stop triggers. A limit that crosses the quotes trades at once: a trigger releasing a buy at 116 dollars against an offer of 116 dollars fills immediately, like any marketable limit order.

Exercise: with the ask at \$117, what does the limit-order book (LOB) show after the stop triggers? What if the order is a stop-market sell?

---

Flashcards for this section are as follows:

- difference between stop-limit and stop-market ::@:: A stop-limit places a limit order on the book; a stop-market executes immediately as a market order. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- what a stop-limit with a limit above the current price does when triggered ::@:: It rests on the book above the market instead of filling at once. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- why a trader uses a stop order ::@:: To hold a position while the price stays favorable and exit when it turns. <!--SR:!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z!fsrs,2027-01-15T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-11-10T00:00:00.000Z-->
- what triggering does to a stop-limit order ::@:: Places it on the book at its limit price; the book, not the trigger, decides whether it fills. <!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->
- what happens when a triggered stop-limit's limit price crosses the quotes ::@:: It trades at once, like any marketable limit order. <!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->
