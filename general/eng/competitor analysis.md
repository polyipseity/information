---
aliases:
  - competitor analysis
tags:
  - flashcard/active/general/eng/competitor_analysis
  - language/in/English
---

# competitor analysis

```Python
# pytextgen generate module
# import ../../scripts/utility.py.md
```

## outline

This section {@{outlines how one might do competitor analysis and present it to others}@}. <!--SR:!2028-12-01,1293,354-->

### competitor classification

Depending on the 2 factors of {@{meeting the same customer needs and possessing the same capabilities to do so (such as having a similar product to solve the same problem)}@}, competitors can be classified into 4 types (we can {@{draw a 2 by 2 table}@} to represent it): <!--SR:!2029-04-20,1408,361!2028-11-14,1287,361-->

1. direct competitor ::@:: meeting the same customer needs and possessing the same capabilities to do so <!--SR:!2027-01-04,672,321!2029-05-08,1426,361-->
2. indirect competitor ::@:: meeting the same customer needs but using different capabilities to do so <!--SR:!2028-01-31,974,301!2029-05-19,1436,361-->
3. potential competitor ::@:: not meeting the same customer needs but possessing the same capabilities to do so <!--SR:!2032-09-11,2335,341!2028-12-30,1322,361-->
4. non-competitor ::@:: not meeting the same customer needs and not possessing the same capabilities to do so <!--SR:!2028-09-18,1244,361!2029-05-04,1422,361-->

Direct competitors are not {@{necessarily more important than indirect or potential competitors, and instead it depends on the market}@}. <!--SR:!2027-09-20,925,334-->

> [!example] examples
>
> If I were [Starbucks](Starbucks.md), a [coffee shop](coffeehouse.md) company, then...
>
> - an direct competitor of Starbucks ::@:: [Dunkin' Donuts](Dunkin'%20Donuts.md): serves mainly coffee to satisfy beverage need <!--SR:!fsrs,2034-07-25T00:00:00.000Z,2816,2815.73184246,1,2,10,0,0,2026-11-08T00:00:00.000Z!2029-03-10,1380,361-->
> - an indirect competitor of Starbucks ::@:: [bars](bar%20(establishment).md): does not serve coffee but [alcoholic beverages](alcoholic%20beverage.md) to satisfy beverage need <!--SR:!fsrs,2033-08-18T00:00:00.000Z,2427,2427.39865263,1.42996969,2,10,0,0,2026-12-26T00:00:00.000Z!2029-09-23,1535,361-->
> - a potential competitor of Starbucks ::@:: [McDonald's](McDonald's.md): serves mainly coffee but usually as part of a meal to satisfy food need <!--SR:!2028-02-03,1032,341!2030-01-31,1638,361-->
> - a non-competitor of Starbucks ::@:: [Walmart](Walmart.md): does not serve coffee and does not satisfy beverage need <!--SR:!2029-08-30,1516,361!2028-12-31,1323,361-->

### considerations

```Python
# pytextgen generate data
return await memorize_seq(
  __env__.cwf_sects("b823", "48ff"),
  """
compare: Identify similarities and differences between our and their products.
copy: Identify advantages and capabilities our products lack compared to others.
discover: Identify unmet needs.
how: What is our strategy?
pricing: Compare prices.
who: Who are the competitors? 3 to 5 is usually enough.
why: Why are people using competitors' products?
""".strip().splitlines(),
)
```

<!--pytextgen generate section="b823"--><!-- The following content is generated at 2024-05-03T13:31:34.731042+08:00. Any edits will be overridden! -->

> 1. compare: Identify similarities and differences between our and their products.
> 2. copy: Identify advantages and capabilities our products lack compared to others.
> 3. discover: Identify unmet needs.
> 4. how: What is our strategy?
> 5. pricing: Compare prices.
> 6. who: Who are the competitors? 3 to 5 is usually enough.
> 7. why: Why are people using competitors' products?

<!--/pytextgen-->

<!--pytextgen generate section="48ff"--><!-- The following content is generated at 2024-05-03T13:31:34.682726+08:00. Any edits will be overridden! -->

- _(begin)_→::@::←compare: Identify similarities and differences between our and their products. <!--SR:!2029-12-05,1392,281!2028-07-25,1197,354-->
- compare: Identify similarities and differences between our and their products.→::@::←copy: Identify advantages and capabilities our products lack compared to others. <!--SR:!fsrs,2031-04-22T00:00:00.000Z,1715,1715.025222,2.78080001,2,10,0,0,2026-08-11T00:00:00.000Z!2028-08-22,1173,321-->
- copy: Identify advantages and capabilities our products lack compared to others.→::@::←discover: Identify unmet needs. <!--SR:!2029-12-08,1327,261!2030-01-14,1378,261-->
- discover: Identify unmet needs.→::@::←how: What is our strategy? <!--SR:!2029-07-22,1188,241!2028-05-27,933,261-->
- how: What is our strategy?→::@::←pricing: Compare prices. <!--SR:!fsrs,2029-06-27T00:00:00.000Z,934,934.36058856,6.98338322,2,10,0,0,2026-12-06T00:00:00.000Z!fsrs,2030-01-14T00:00:00.000Z,1244,1244.42842921,4.43181484,2,10,0,0,2026-08-19T00:00:00.000Z-->
- pricing: Compare prices.→::@::←who: Who are the competitors? 3 to 5 is usually enough. <!--SR:!fsrs,2030-04-22T00:59:34.280Z,1416,1416.16971972,3.43119979,2,10,0,0,2026-06-06T00:59:34.280Z!2028-12-05,1037,281-->
- who: Who are the competitors? 3 to 5 is usually enough.→::@::←why: Why are people using competitors' products? <!--SR:!2030-09-27,1753,321!fsrs,2031-10-16T00:00:00.000Z,1818,1818.27825376,3.43119979,2,10,0,0,2026-10-24T00:00:00.000Z-->
- why: Why are people using competitors' products?→::@::←_(end)_ <!--SR:!2029-04-22,1410,361!2027-11-01,908,301-->

<!--/pytextgen-->

> [!example] examples
>
> - Early Google differentiates itself by {@{offering some of their services for free}@}. <!--SR:!2029-04-05,1399,361-->

### benefits

```Python
# pytextgen generate data
return await memorize_seq(
  __env__.cwf_sects("48ba", "948d"),
  """
differentiate: Differentiate our products to make it a hit with customers.
discover: Find holes in existing products.
know ourselves: See if our products are sticky.
know them: See how big of a threat competitors pose.
pricing: Find suitable prices catering to different market segment and economies.
""".strip().splitlines(),
)
```

<!--pytextgen generate section="48ba"--><!-- The following content is generated at 2024-05-14T00:47:53.324260+08:00. Any edits will be overridden! -->

> 1. differentiate: Differentiate our products to make it a hit with customers.
> 2. discover: Find holes in existing products.
> 3. know ourselves: See if our products are sticky.
> 4. know them: See how big of a threat competitors pose.
> 5. pricing: Find suitable prices catering to different market segment and economies.

<!--/pytextgen-->

<!--pytextgen generate section="948d"--><!-- The following content is generated at 2024-05-14T00:47:53.349895+08:00. Any edits will be overridden! -->

- _(begin)_→::@::←differentiate: Differentiate our products to make it a hit with customers. <!--SR:!2031-05-22,1890,321!fsrs,2032-07-18T00:00:00.000Z,2213,2213.30175551,1,2,10,0,0,2026-06-27T00:00:00.000Z-->
- differentiate: Differentiate our products to make it a hit with customers.→::@::←discover: Find holes in existing products. <!--SR:!2030-11-14,1695,301!2027-03-20,723,321-->
- discover: Find holes in existing products.→::@::←know ourselves: See if our products are sticky. <!--SR:!2027-07-24,641,221!2028-06-02,946,261-->
- know ourselves: See if our products are sticky.→::@::←know them: See how big of a threat competitors pose. <!--SR:!fsrs,2033-07-18T00:00:00.000Z,2472,2471.7787706,1,2,10,0,0,2026-10-11T00:00:00.000Z!fsrs,2033-02-08T00:00:00.000Z,2299,2298.81040676,1,2,10,0,0,2026-10-24T00:00:00.000Z-->
- know them: See how big of a threat competitors pose.→::@::←pricing: Find suitable prices catering to different market segment and economies. <!--SR:!fsrs,2030-09-08T00:00:00.000Z,1511,1510.91399469,3.43119979,2,10,0,0,2026-07-20T00:00:00.000Z!2029-09-27,1354,281-->
- pricing: Find suitable prices catering to different market segment and economies.→::@::←_(end)_ <!--SR:!2028-09-14,1239,361!2029-12-05,1423,301-->

<!--/pytextgen-->

> [!example] examples
>
> - In Africa, phones are {@{sold for very cheap because of Africa's less developed economies}@}. <!--SR:!2028-11-27,1300,361-->

### when to do

Competitor analysis can be done {@{anytime as needed}@}. For example, it can expose holes in existing products during {@{idea screening}@}, or determine suitable prices during {@{commercialization}@}. <!--SR:!fsrs,2034-06-27T00:00:00.000Z,2765,2765.34506881,1,2,10,0,0,2026-12-01T00:00:00.000Z!2028-07-03,1183,361!2028-06-13,1097,314-->

### comparison parameters

Common parameters used for comparison, {@{most important first}@}: <!--SR:!2027-03-19,795,334-->

```Python
# pytextgen generate data
return await memorize_seq(
  __env__.cwf_sects("9378", "a983"),
  """
price
benefit
quality
durability
service
convenience
ease of use
number of features
""".strip().splitlines(),
  pretext="most important", posttext="least important",
)
```

<!--pytextgen generate section="9378"--><!-- The following content is generated at 2024-05-03T13:49:10.593096+08:00. Any edits will be overridden! -->

> 1. price
> 2. benefit
> 3. quality
> 4. durability
> 5. service
> 6. convenience
> 7. ease of use
> 8. number of features

<!--/pytextgen-->

<!--pytextgen generate section="a983"--><!-- The following content is generated at 2024-06-04T14:02:33.625025+08:00. Any edits will be overridden! -->

- _(most important)_→::@::←price <!--SR:!2029-07-01,1469,361!2029-07-04,1470,361-->
- price→::@::←benefit <!--SR:!2030-04-03,1481,314!2028-11-05,1209,321-->
- benefit→::@::←quality <!--SR:!2027-01-21,704,294!fsrs,2032-05-15T16:36:07.630Z,2169,2169.27452025,1,2,10,0,0,2026-06-07T16:36:07.630Z-->
- quality→::@::←durability <!--SR:!2028-09-25,940,221!2030-12-02,1764,341-->
- durability→::@::←service <!--SR:!2027-06-09,604,281!2027-09-07,774,261-->
- service→::@::←convenience <!--SR:!2027-09-27,584,201!2027-02-10,599,281-->
- convenience→::@::←ease of use <!--SR:!2029-11-17,1472,301!2027-01-27,747,334-->
- ease of use→::@::←number of features <!--SR:!fsrs,2030-12-27T00:59:34.946Z,1665,1665.26124886,2.43058475,2,10,0,0,2026-06-06T00:59:34.946Z!2028-11-09,1010,254-->
- number of features→::@::←_(least important)_ <!--SR:!2029-03-09,1375,354!2029-07-30,1492,361-->

<!--/pytextgen-->

### visualization

It is very important to add {@{our own products to the visualization}@} and make it {@{obvious that the products are our own}@}. <!--SR:!2030-09-19,1644,321!fsrs,2027-12-26T00:00:00.000Z,523,522.5183221,1,2,8,0,0,2026-07-21T00:00:00.000Z-->

If we are comparing two features only, we can {@{use a _xy_-grid and plot our and competitors' products}@}. If there are more features, {@{we can use a table, with the row headers being the features and the column headers being the products}@}. {@{A mix of both}@} is possible. <!--SR:!2029-03-06,1374,361!2028-04-16,1117,354!fsrs,2031-04-28T00:00:00.000Z,1684,1683.58358162,2.49272837,2,10,0,0,2026-09-17T00:00:00.000Z-->

When listing the features, {@{use numbers}@} if possible. Do not be {@{vague}@}. Highlight {@{important features, such as the best product for each feature}@}. <!--SR:!2027-09-22,940,341!2028-12-17,1309,361!fsrs,2033-07-18T00:00:00.000Z,2488,2488.43487845,1,2,10,0,0,2026-09-25T00:00:00.000Z-->

## references

This text incorporates [content](https://en.wikipedia.org/wiki/competitor_analysis) from [Wikipedia](Wikipedia.md) available under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license.
