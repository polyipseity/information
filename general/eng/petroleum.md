---
aliases:
  - crude oil
  - crude oils
  - oil
  - oils
  - petroleum
tags:
  - flashcard/active/general/eng/petroleum
  - language/in/English
---

# petroleum

```Python
# pytextgen generate module
# import ../../scripts/utility.py.md
```

## composition

{@{Petroleum}@} is {@{a [heterogeneous mixture](mixture.md#heterogeneous%20mixture) of many [hydrocarbons](hydrocarbon.md)}@}. {@{Larger hydrocarbons}@} have {@{higher [boiling points](boiling%20point.md), darker colors, more [viscous](viscosity.md)}@}, {@{less [volatile](volatility%20(chemistry).md), less [flammable](flammability.md), and burn less completely}@}. <!--SR:!2033-10-02,2887,334!fsrs,2032-11-20T00:00:00.000Z,2302,2301.50126333,3.78141506,2,11,0,0,2026-08-02T00:00:00.000Z!fsrs,2027-01-31T00:00:00.000Z,142,142.42562933,1,2,2,0,0,2026-09-11T00:00:00.000Z!fsrs,2027-01-31T00:00:00.000Z,142,142.42562933,1,2,2,0,0,2026-09-11T00:00:00.000Z!fsrs,2027-01-31T00:00:00.000Z,142,142.42562933,1,2,2,0,0,2026-09-11T00:00:00.000Z-->

## uses

{@{Petroleum}@} is {@{separated by [fractional distillation](fractional%20distillation.md) in [fractionating columns](fractionating%20column.md)}@}. Fractions that {@{have lower [boiling points](boiling%20point.md) are collected at the top}@}. It is used for {@{making [fuels](#fuels) and derivatives}@}. <!--SR:!2031-09-23,2077,274!2032-02-19,2300,294!2027-07-24,1019,294!fsrs,2027-01-31T00:00:00.000Z,142,142.42562933,1,2,2,0,0,2026-09-11T00:00:00.000Z-->

### fuels

```Python
# pytextgen generate data
from asyncer import create_task_group
from itertools import chain
headers = ('[fraction](fraction%20(chemistry).md)', '[boiling point](boiling%20point.md) range', 'use(s)',)
table = (
  ('[liqueified petroleum gas](liqueified%20petroleum%20gas.md)', '-40 to -1 °C', '[chemical synthesis](chemical%20synthesis.md), [fuel](fuel.md)',),
  ('[butane](butane.md)', '-12 to -1 °C', '',),
  ('[gasoline/petrol](gasoline.md)', '-1 to 110 °C', 'fuel for [motor vehicles](motor%20vehicle.md)',),
  ('[naphtha](naphtha.md)', '30 to 200 °C', 'production of [plastics](plastic.md) and [town gas](coal%20gas.md)',),
  ('[jet fuel](jet%20fuel.md)', '150 to 205 °C', 'fuel for [aeroplanes](airplane.md)',),
  ('[kerosene](kerosene.md)', '205 to 260 °C', 'fuel for domestic use',),
  ('[fuel oil](fuel%20oil.md)', '205 to 290 °C', 'fuel for [power plants](power%20station.md) and [ships](ship.md)',),
  ('[diesel fuel](diesel%20fuel.md)', '260 to 315 °C', 'fuel for [buses](bus.md) and [trucks](truck.md)',),
  ('[paraffin wax](paraffin%20wax.md)', '370 °C or above', '[candles](candle.md), [lubrication](lubrication.md)',),
  ('[bitumen](bitumen.md)', '500 °C or above', '[road construction](road%20construction.md)',),
)
results = []
async with create_task_group() as tg:
  results.append(tg.soonify(memorize_table)(
    __env__.cwf_sects('2039', 'd5f1',),
    headers, table,
  ))
  results.append(tg.soonify(memorize_map)(
    __env__.cwf_sects(None, '3984', 'e8ff',),
    items_to_map(*(row[:2] for row in table)),
  ))
  results.append(tg.soonify(memorize_map)(
    __env__.cwf_sects(None, '495a', None,),
    items_to_map(*((row[0], row[2]) for row in table if row[2])),
  ))
return chain.from_iterable([r.value for r in results])
```

[Fuels](fuel.md) by ascending [boiling point](boiling%20point.md) include:

<!--pytextgen generate section="2039"--><!-- The following content is generated at 2026-01-25T23:32:17.933347+08:00. Any edits will be overridden! -->

> | [fraction](fraction%20(chemistry).md)                       | [boiling point](boiling%20point.md) range | use(s)                                                             |
> | ----------------------------------------------------------- | ----------------------------------------- | ------------------------------------------------------------------ |
> | [liqueified petroleum gas](liqueified%20petroleum%20gas.md) | -40 to -1 °C                              | [chemical synthesis](chemical%20synthesis.md), [fuel](fuel.md)     |
> | [butane](butane.md)                                         | -12 to -1 °C                              |                                                                    |
> | [gasoline/petrol](gasoline.md)                              | -1 to 110 °C                              | fuel for [motor vehicles](motor%20vehicle.md)                      |
> | [naphtha](naphtha.md)                                       | 30 to 200 °C                              | production of [plastics](plastic.md) and [town gas](coal%20gas.md) |
> | [jet fuel](jet%20fuel.md)                                   | 150 to 205 °C                             | fuel for [aeroplanes](airplane.md)                                 |
> | [kerosene](kerosene.md)                                     | 205 to 260 °C                             | fuel for domestic use                                              |
> | [fuel oil](fuel%20oil.md)                                   | 205 to 290 °C                             | fuel for [power plants](power%20station.md) and [ships](ship.md)   |
> | [diesel fuel](diesel%20fuel.md)                             | 260 to 315 °C                             | fuel for [buses](bus.md) and [trucks](truck.md)                    |
> | [paraffin wax](paraffin%20wax.md)                           | 370 °C or above                           | [candles](candle.md), [lubrication](lubrication.md)                |
> | [bitumen](bitumen.md)                                       | 500 °C or above                           | [road construction](road%20construction.md)                        |

<!--/pytextgen-->

<!--pytextgen generate section="d5f1"--><!-- The following content is generated at 2024-01-04T20:17:52.536836+08:00. Any edits will be overridden! -->

- _(begin)_→::@::←[liqueified petroleum gas](liqueified%20petroleum%20gas.md) <!--SR:!fsrs,2036-02-14T00:00:00.000Z,3427,3426.96598419,1,2,11,0,0,2026-09-27T00:00:00.000Z!2028-06-08,1481,354-->
- [liqueified petroleum gas](liqueified%20petroleum%20gas.md)→::@::←[butane](butane.md) <!--SR:!fsrs,2036-06-03T00:00:00.000Z,3525,3524.67868492,1,2,11,0,0,2026-10-09T00:00:00.000Z!fsrs,2036-05-13T00:00:00.000Z,3511,3511.35604076,1,2,11,0,0,2026-10-02T00:00:00.000Z-->
- [butane](butane.md)→::@::←[gasoline/petrol](gasoline.md) <!--SR:!2028-02-13,1205,294!2030-01-30,1476,314-->
- [gasoline/petrol](gasoline.md)→::@::←[naphtha](naphtha.md) <!--SR:!2032-10-08,2458,294!2027-08-20,557,190-->
- [naphtha](naphtha.md)→::@::←[jet fuel](jet%20fuel.md) <!--SR:!2027-08-02,460,190!2027-10-23,876,234-->
- [jet fuel](jet%20fuel.md)→::@::←[kerosene](kerosene.md) <!--SR:!2028-05-10,1202,274!2027-04-11,728,194-->
- [kerosene](kerosene.md)→::@::←[fuel oil](fuel%20oil.md) <!--SR:!2029-03-29,1169,234!2027-05-14,365,170-->
- [fuel oil](fuel%20oil.md)→::@::←[diesel fuel](diesel%20fuel.md) <!--SR:!2028-03-11,1228,294!fsrs,2031-02-10T01:22:08.498Z,1708,1708.40029631,3.78141506,2,10,0,0,2026-06-08T01:22:08.498Z-->
- [diesel fuel](diesel%20fuel.md)→::@::←[paraffin wax](paraffin%20wax.md) <!--SR:!fsrs,2036-08-10T00:00:00.000Z,3628,3627.70498069,1,2,11,0,0,2026-09-04T00:00:00.000Z!2027-11-02,656,214-->
- [paraffin wax](paraffin%20wax.md)→::@::←[bitumen](bitumen.md) <!--SR:!2027-03-30,656,294!2029-12-17,1686,314-->
- [bitumen](bitumen.md)→::@::←_(end)_ <!--SR:!2027-05-09,1164,350!fsrs,2037-02-23T00:00:00.000Z,3712,3712.48582422,1,2,11,0,0,2026-12-26T00:00:00.000Z-->

<!--/pytextgen-->

#### fraction–boiling point range

<!--pytextgen generate section="3984"--><!-- The following content is generated at 2024-01-04T20:17:52.568538+08:00. Any edits will be overridden! -->

- [liqueified petroleum gas](liqueified%20petroleum%20gas.md):@:-40 to -1 °C <!--SR:!2029-10-09,1250,270-->
- [butane](butane.md):@:-12 to -1 °C <!--SR:!2027-01-08,963,314-->
- [gasoline/petrol](gasoline.md):@:-1 to 110 °C <!--SR:!2027-01-19,543,190-->
- [naphtha](naphtha.md):@:30 to 200 °C <!--SR:!fsrs,2029-02-06T00:00:00.000Z,858,858.18973201,6.98338322,2,10,0,0,2026-10-02T00:00:00.000Z-->
- [jet fuel](jet%20fuel.md):@:150 to 205 °C <!--SR:!2027-08-21,517,190-->
- [kerosene](kerosene.md):@:205 to 260 °C <!--SR:!fsrs,2028-09-11T00:00:00.000Z,633,632.79326303,8.48672837,2,10,0,0,2026-12-18T00:00:00.000Z-->
- [fuel oil](fuel%20oil.md):@:205 to 290 °C <!--SR:!fsrs,2028-03-08T00:00:00.000Z,461,460.90482042,8.48672837,2,9,0,0,2026-12-03T00:00:00.000Z-->
- [diesel fuel](diesel%20fuel.md):@:260 to 315 °C <!--SR:!fsrs,2028-09-21T00:00:00.000Z,674,674.43512724,7.98399827,2,9,0,0,2026-11-17T00:00:00.000Z-->
- [paraffin wax](paraffin%20wax.md):@:370 °C or above <!--SR:!fsrs,2029-03-21T00:00:00.000Z,939,939.46745463,6.78326021,2,10,0,0,2026-08-25T00:00:00.000Z-->
- [bitumen](bitumen.md):@:500 °C or above <!--SR:!fsrs,2032-06-25T00:00:00.000Z,2118,2117.50528625,1.78018496,2,10,0,0,2026-09-07T00:00:00.000Z-->

<!--/pytextgen-->

<!--pytextgen generate section="e8ff"--><!-- The following content is generated at 2024-01-04T20:17:52.452954+08:00. Any edits will be overridden! -->

- -40 to -1 °C:@:[liqueified petroleum gas](liqueified%20petroleum%20gas.md) <!--SR:!2029-10-24,1643,310-->
- -12 to -1 °C:@:[butane](butane.md) <!--SR:!fsrs,2032-12-21T00:00:00.000Z,2283,2283.01056998,2.34287837,2,11,0,0,2026-09-21T00:00:00.000Z-->
- -1 to 110 °C:@:[gasoline/petrol](gasoline.md) <!--SR:!2027-10-29,947,294-->
- 30 to 200 °C:@:[naphtha](naphtha.md) <!--SR:!2032-07-26,2416,294-->
- 150 to 205 °C:@:[jet fuel](jet%20fuel.md) <!--SR:!fsrs,2031-01-23T00:00:00.000Z,1645,1645.33513663,2.78080001,2,10,0,0,2026-07-23T00:00:00.000Z-->
- 205 to 260 °C:@:[kerosene](kerosene.md) <!--SR:!2028-04-26,1191,274-->
- 205 to 290 °C:@:[fuel oil](fuel%20oil.md) <!--SR:!2027-02-20,922,274-->
- 260 to 315 °C:@:[diesel fuel](diesel%20fuel.md) <!--SR:!2027-12-24,766,274-->
- 370 °C or above:@:[paraffin wax](paraffin%20wax.md) <!--SR:!2034-02-20,2997,334-->
- 500 °C or above:@:[bitumen](bitumen.md) <!--SR:!2028-06-03,1476,354-->

<!--/pytextgen-->

#### fraction–use(s)

<!--pytextgen generate section="495a"--><!-- The following content is generated at 2024-01-04T20:17:52.496485+08:00. Any edits will be overridden! -->

- [liqueified petroleum gas](liqueified%20petroleum%20gas.md):@:[chemical synthesis](chemical%20synthesis.md), [fuel](fuel.md) <!--SR:!2027-07-02,862,254-->
- [gasoline/petrol](gasoline.md):@:fuel for [motor vehicles](motor%20vehicle.md) <!--SR:!2027-12-30,1211,314-->
- [naphtha](naphtha.md):@:production of [plastics](plastic.md) and [town gas](coal%20gas.md) <!--SR:!2030-09-19,1760,254-->
- [jet fuel](jet%20fuel.md):@:fuel for [aeroplanes](airplane.md) <!--SR:!2027-04-11,999,294-->
- [kerosene](kerosene.md):@:fuel for domestic use <!--SR:!2032-12-10,2600,314-->
- [fuel oil](fuel%20oil.md):@:fuel for [power plants](power%20station.md) and [ships](ship.md) <!--SR:!2032-04-19,2344,294-->
- [diesel fuel](diesel%20fuel.md):@:fuel for [buses](bus.md) and [trucks](truck.md) <!--SR:!2027-12-04,896,254-->
- [paraffin wax](paraffin%20wax.md):@:[candles](candle.md), [lubrication](lubrication.md) <!--SR:!2029-08-26,1643,314-->
- [bitumen](bitumen.md):@:[road construction](road%20construction.md) <!--SR:!2028-09-16,1559,354-->

<!--/pytextgen-->

## industry

- see: [petroleum industry](petroleum%20industry.md)

## references

This text incorporates [content](https://en.wikipedia.org/wiki/petroleum) from [Wikipedia](Wikipedia.md) available under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license.
