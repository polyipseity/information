---
aliases:
  - activity series
  - reactivity series
tags:
  - flashcard/active/general/eng/reactivity_series
  - language/in/English
---

# reactivity series

```Python
# pytextgen generate module
# import ../../scripts/utility.py.md
```

A __reactivity series__ is {@{a progression of series of [metals](metal.md) arranged by their [reactivity](<reactivity%20(chemistry).md>)}@}. <!--SR:!fsrs,2034-06-29T00:00:00.000Z,2873,2873.04201796,1.98030797,2,11,0,0,2026-08-17T00:00:00.000Z-->

## data

```Python
# pytextgen generate data
from asyncer import create_task_group
from itertools import chain

r_water = "reacts with cold [water](water.md)"
r_mg = "reacts very slowly with cold [water](water.md), rapidly with boiling water, and very vigorously with [acids](acid.md)"
r_steam = "reacts with [steam](steam.md) and [acids](acid.md)"
r_ti = "reacts with concentrated [mineral acids](mineral%20acid.md)"
r_acid = "reacts with [acids](acid.md), poorly with [steam](steam.md)"
r_cu = "reacts slowly with [air](air.md)"
r_ox = "may react with some strong [oxidizing agents](oxidizing%20agent.md)"
e_ele = "[electrolysis](electrolysis.md)"
e_ti = "[pyrometallurgical](pyrometallurgy.md) extraction using [magnesium](magnesium.md)"
e_smelt = "[smelting](smelting.md) with [coke](coke%20(fuel).md)"
e_cr = "[aluminothermic reaction](aluminothermic%20reaction.md)"
e_phy = "heat or physical extraction"

headers = ("[metal](metal.md)", "[ion](ion.md)", "[reactivity](reactivity%20(chemistry).md)", "[extraction](extractive%20metallurgy.md)")
table = (
  ("[caesium](caesium.md)", "Cs<sup>+</sup>", r_water, e_ele,),
  ("[rubidium](rubidium.md)", "Rb<sup>+</sup>", r_water, e_ele,),
  ("[potassium](potassium.md)", "K<sup>+</sup>", r_water, e_ele,),
  ("[sodium](sodium.md)", "Na<sup>+</sup>", r_water, e_ele,),
  ("[lithium](lithium.md)", "Li<sup>+</sup>", r_water, e_ele,),
  ("[barium](barium.md)", "Ba<sup>2+</sup>", r_water, e_ele,),
  ("[strontium](strontium.md)", "Sr<sup>2+</sup>", r_water, e_ele,),
  ("[calcium](calcium.md)", "Ca<sup>2+</sup>", r_water, e_ele,),
  ("[magnesium](magnesium.md)", "Mg<sup>2+</sup>", r_mg, e_ele,),
  ("[beryllium](beryllium.md)", "Be<sup>2+</sup>", r_steam, e_ele,),
  ("[aluminium](aluminium.md)", "Al<sup>3+</sup>", r_steam, e_ele,),
  ("[titanium](titanium.md)", "Ti<sup>4+</sup>", r_ti, e_ti,),
  ("[manganese](manganese.md)", "Mn<sup>2+</sup>", r_acid, e_smelt,),
  ("[zinc](zinc.md)", "Zn<sup>2+</sup>", r_acid, e_smelt,),
  ("[chromium](chromium.md)", "Cr<sup>3+</sup>", r_acid, e_cr,),
  ("[iron](iron.md)", "Fe<sup>2+</sup>", r_acid, e_smelt,),
  ("[cadmium](cadmium.md)", "Cd<sup>2+</sup>", r_acid, e_smelt,),
  ("[cobalt](cobalt.md)", "Co<sup>2+</sup>", r_acid, e_smelt,),
  ("[nickel](nickel.md)", "Ni<sup>2+</sup>", r_acid, e_smelt,),
  ("[tin](tin.md)", "Sn<sup>2+</sup>", r_acid, e_smelt,),
  ("[lead](lead.md)", "Pb<sup>2+</sup>", r_acid, e_smelt,),
  ("[antimony](antimony.md)", "Sb<sup>3+</sup>", r_ox, e_phy,),
  ("[bismuth](bismuth.md)", "Bi<sup>3+</sup>", r_ox, e_phy,),
  ("[copper](copper.md)", "Cu<sup>2+</sup>", r_cu, e_phy,),
  ("[tungsten](tungsten.md)", "W<sup>3+</sup>", r_ox, e_phy,),
  ("[mercury](mercury%20(element).md)", "Hg<sup>2+</sup>", r_ox, e_phy,),
  ("[silver](silver.md)", "Ag<sup>+</sup>", r_ox, e_phy,),
  ("[gold](gold.md)", "Au<sup>3+</sup>", r_ox, e_phy,),
  ("[platinum](platinum.md)", "Pt<sup>4+</sup>", r_ox, e_phy,),
)

results = []
async with create_task_group() as tg:
  results.append(tg.soonify(memorize_table)(
    __env__.cwf_sects("a2994d", "299018"), headers, table,
    pretext="most reactive", posttext="least reactive",
  ))
  results.append(tg.soonify(memorize_map)(
    __env__.cwf_sects(None, "1e32", "8912",),
    items_to_map(*((entry[0], entry[1],) for entry in table if entry[1])),
  ))
  results.append(tg.soonify(memorize_map)(
    __env__.cwf_sects(None, "22ba", "671a",),
    items_to_map(*((entry[0], entry[2],) for entry in table if entry[2])),
  ))
  results.append(tg.soonify(memorize_map)(
    __env__.cwf_sects(None, "ba24", "ee23",),
    items_to_map(*((entry[0], entry[3],) for entry in table if entry[3])),
  ))
return chain.from_iterable([r.value for r in results])
```

<!--pytextgen generate section="a2994d"--><!-- The following content is generated at 2026-01-25T23:32:19.157835+08:00. Any edits will be overridden! -->

> | [metal](metal.md)                   | [ion](ion.md)   | [reactivity](<reactivity%20(chemistry).md>)                                                                           | [extraction](extractive%20metallurgy.md)                                          |
> | ----------------------------------- | --------------- | --------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- |
> | [caesium](caesium.md)               | Cs<sup>+</sup>  | reacts with cold [water](water.md)                                                                                    | [electrolysis](electrolysis.md)                                                   |
> | [rubidium](rubidium.md)             | Rb<sup>+</sup>  | reacts with cold [water](water.md)                                                                                    | [electrolysis](electrolysis.md)                                                   |
> | [potassium](potassium.md)           | K<sup>+</sup>   | reacts with cold [water](water.md)                                                                                    | [electrolysis](electrolysis.md)                                                   |
> | [sodium](sodium.md)                 | Na<sup>+</sup>  | reacts with cold [water](water.md)                                                                                    | [electrolysis](electrolysis.md)                                                   |
> | [lithium](lithium.md)               | Li<sup>+</sup>  | reacts with cold [water](water.md)                                                                                    | [electrolysis](electrolysis.md)                                                   |
> | [barium](barium.md)                 | Ba<sup>2+</sup> | reacts with cold [water](water.md)                                                                                    | [electrolysis](electrolysis.md)                                                   |
> | [strontium](strontium.md)           | Sr<sup>2+</sup> | reacts with cold [water](water.md)                                                                                    | [electrolysis](electrolysis.md)                                                   |
> | [calcium](calcium.md)               | Ca<sup>2+</sup> | reacts with cold [water](water.md)                                                                                    | [electrolysis](electrolysis.md)                                                   |
> | [magnesium](magnesium.md)           | Mg<sup>2+</sup> | reacts very slowly with cold [water](water.md), rapidly with boiling water, and very vigorously with [acids](acid.md) | [electrolysis](electrolysis.md)                                                   |
> | [beryllium](beryllium.md)           | Be<sup>2+</sup> | reacts with [steam](steam.md) and [acids](acid.md)                                                                    | [electrolysis](electrolysis.md)                                                   |
> | [aluminium](aluminium.md)           | Al<sup>3+</sup> | reacts with [steam](steam.md) and [acids](acid.md)                                                                    | [electrolysis](electrolysis.md)                                                   |
> | [titanium](titanium.md)             | Ti<sup>4+</sup> | reacts with concentrated [mineral acids](mineral%20acid.md)                                                           | [pyrometallurgical](pyrometallurgy.md) extraction using [magnesium](magnesium.md) |
> | [manganese](manganese.md)           | Mn<sup>2+</sup> | reacts with [acids](acid.md), poorly with [steam](steam.md)                                                           | [smelting](smelting.md) with [coke](<coke%20(fuel).md>)                           |
> | [zinc](zinc.md)                     | Zn<sup>2+</sup> | reacts with [acids](acid.md), poorly with [steam](steam.md)                                                           | [smelting](smelting.md) with [coke](<coke%20(fuel).md>)                           |
> | [chromium](chromium.md)             | Cr<sup>3+</sup> | reacts with [acids](acid.md), poorly with [steam](steam.md)                                                           | [aluminothermic reaction](aluminothermic%20reaction.md)                           |
> | [iron](iron.md)                     | Fe<sup>2+</sup> | reacts with [acids](acid.md), poorly with [steam](steam.md)                                                           | [smelting](smelting.md) with [coke](<coke%20(fuel).md>)                           |
> | [cadmium](cadmium.md)               | Cd<sup>2+</sup> | reacts with [acids](acid.md), poorly with [steam](steam.md)                                                           | [smelting](smelting.md) with [coke](<coke%20(fuel).md>)                           |
> | [cobalt](cobalt.md)                 | Co<sup>2+</sup> | reacts with [acids](acid.md), poorly with [steam](steam.md)                                                           | [smelting](smelting.md) with [coke](<coke%20(fuel).md>)                           |
> | [nickel](nickel.md)                 | Ni<sup>2+</sup> | reacts with [acids](acid.md), poorly with [steam](steam.md)                                                           | [smelting](smelting.md) with [coke](<coke%20(fuel).md>)                           |
> | [tin](tin.md)                       | Sn<sup>2+</sup> | reacts with [acids](acid.md), poorly with [steam](steam.md)                                                           | [smelting](smelting.md) with [coke](<coke%20(fuel).md>)                           |
> | [lead](lead.md)                     | Pb<sup>2+</sup> | reacts with [acids](acid.md), poorly with [steam](steam.md)                                                           | [smelting](smelting.md) with [coke](<coke%20(fuel).md>)                           |
> | [antimony](antimony.md)             | Sb<sup>3+</sup> | may react with some strong [oxidizing agents](oxidizing%20agent.md)                                                   | heat or physical extraction                                                       |
> | [bismuth](bismuth.md)               | Bi<sup>3+</sup> | may react with some strong [oxidizing agents](oxidizing%20agent.md)                                                   | heat or physical extraction                                                       |
> | [copper](copper.md)                 | Cu<sup>2+</sup> | reacts slowly with [air](air.md)                                                                                      | heat or physical extraction                                                       |
> | [tungsten](tungsten.md)             | W<sup>3+</sup>  | may react with some strong [oxidizing agents](oxidizing%20agent.md)                                                   | heat or physical extraction                                                       |
> | [mercury](<mercury%20(element).md>) | Hg<sup>2+</sup> | may react with some strong [oxidizing agents](oxidizing%20agent.md)                                                   | heat or physical extraction                                                       |
> | [silver](silver.md)                 | Ag<sup>+</sup>  | may react with some strong [oxidizing agents](oxidizing%20agent.md)                                                   | heat or physical extraction                                                       |
> | [gold](gold.md)                     | Au<sup>3+</sup> | may react with some strong [oxidizing agents](oxidizing%20agent.md)                                                   | heat or physical extraction                                                       |
> | [platinum](platinum.md)             | Pt<sup>4+</sup> | may react with some strong [oxidizing agents](oxidizing%20agent.md)                                                   | heat or physical extraction                                                       |

<!--/pytextgen-->

<!--pytextgen generate section="299018"--><!-- The following content is generated at 2024-02-18T15:03:20.984589+08:00. Any edits will be overridden! -->

- _(most reactive)_→::@::←[caesium](caesium.md) <!--SR:!2027-05-20,1173,350!2027-06-01,1182,350-->
- [caesium](caesium.md)→::@::←[rubidium](rubidium.md) <!--SR:!fsrs,2030-10-23T00:00:00.000Z,1487,1486.77392122,3.98153807,2,10,0,0,2026-09-27T00:00:00.000Z!fsrs,2030-05-22T00:00:00.000Z,1262,1262.41386291,4.98215312,2,10,0,0,2026-12-07T00:00:00.000Z-->
- [rubidium](rubidium.md)→::@::←[potassium](potassium.md) <!--SR:!2027-09-13,979,250!2028-09-17,1060,250-->
- [potassium](potassium.md)→::@::←[sodium](sodium.md) <!--SR:!fsrs,2034-05-04T00:00:00.000Z,2800,2800.31953583,1.98030797,2,11,0,0,2026-09-03T00:00:00.000Z!2033-07-27,2812,330-->
- [sodium](sodium.md)→::@::←[lithium](lithium.md) <!--SR:!2027-03-27,579,230!fsrs,2034-02-22T00:00:00.000Z,2733,2733.2079687,1.98030797,2,11,0,0,2026-08-30T00:00:00.000Z-->
- [lithium](lithium.md)→::@::←[barium](barium.md) <!--SR:!2028-12-02,1005,230!fsrs,2028-07-10T00:00:00.000Z,680,679.97278566,6.98822837,2,10,0,0,2026-08-30T00:00:00.000Z-->
- [barium](barium.md)→::@::←[strontium](strontium.md) <!--SR:!2029-04-18,1404,270!2028-06-04,1045,250-->
- [strontium](strontium.md)→::@::←[calcium](calcium.md) <!--SR:!fsrs,2029-02-23T00:00:00.000Z,949,948.93970883,5.98276817,2,10,0,0,2026-07-20T00:00:00.000Z!fsrs,2030-03-27T00:00:00.000Z,1357,1356.63680272,3.98153807,2,10,0,0,2026-07-09T00:00:00.000Z-->
- [calcium](calcium.md)→::@::←[magnesium](magnesium.md) <!--SR:!2027-11-09,1018,270!fsrs,2029-11-23T00:00:00.000Z,1125,1125.1322685,4.98215312,2,10,0,0,2026-10-25T00:00:00.000Z-->
- [magnesium](magnesium.md)→::@::←[beryllium](beryllium.md) <!--SR:!2028-11-15,966,270!2027-04-07,988,290-->
- [beryllium](beryllium.md)→::@::←[aluminium](aluminium.md) <!--SR:!2027-03-13,675,230!2027-02-27,434,210-->
- [aluminium](aluminium.md)→::@::←[titanium](titanium.md) <!--SR:!2027-08-18,718,230!2028-05-15,832,230-->
- [titanium](titanium.md)→::@::←[manganese](manganese.md) <!--SR:!2027-06-25,930,250!2029-05-18,1277,270-->
- [manganese](manganese.md)→::@::←[zinc](zinc.md) <!--SR:!fsrs,2029-08-05T00:00:00.000Z,980,980.18631528,6.98338322,2,10,0,0,2026-11-29T00:00:00.000Z!fsrs,2030-07-02T00:00:00.000Z,1349,1348.6184479,5.98276817,2,10,0,0,2026-10-22T00:00:00.000Z-->
- [zinc](zinc.md)→::@::←[chromium](chromium.md) <!--SR:!2028-12-27,944,230!2027-10-04,881,230-->
- [chromium](chromium.md)→::@::←[iron](iron.md) <!--SR:!fsrs,2034-01-15T00:00:00.000Z,2689,2689.32964705,1.98030797,2,11,0,0,2026-09-05T00:00:00.000Z!fsrs,2028-08-12T00:00:00.000Z,750,750.46806542,7.73747837,2,10,0,0,2026-07-24T00:00:00.000Z-->
- [iron](iron.md)→::@::←[cadmium](cadmium.md) <!--SR:!2027-09-09,1066,290!2027-01-30,391,210-->
- [cadmium](cadmium.md)→::@::←[cobalt](cobalt.md) <!--SR:!fsrs,2029-07-27T00:00:00.000Z,1127,1127.34910553,5.98276817,2,10,0,0,2026-06-26T00:00:00.000Z!fsrs,2027-10-06T00:00:00.000Z,398,397.83777691,8.98461332,2,9,0,0,2026-09-03T00:00:00.000Z-->
- [cobalt](cobalt.md)→::@::←[nickel](nickel.md) <!--SR:!2027-12-11,1164,270!fsrs,2028-06-10T00:00:00.000Z,687,687.46191962,6.98338322,2,9,0,0,2026-07-24T00:00:00.000Z-->
- [nickel](nickel.md)→::@::←[tin](tin.md) <!--SR:!2027-03-29,878,250!fsrs,2028-04-17T00:00:00.000Z,606,606.17838217,7.73747837,2,10,0,0,2026-08-20T00:00:00.000Z-->
- [tin](tin.md)→::@::←[lead](lead.md) <!--SR:!2028-01-08,1048,250!2030-09-16,1893,270-->
- [lead](lead.md)→::@::←[antimony](antimony.md) <!--SR:!2028-10-07,1054,230!2032-09-20,2342,270-->
- [antimony](antimony.md)→::@::←[bismuth](bismuth.md) <!--SR:!2028-01-26,1121,270!2032-12-12,2591,310-->
- [bismuth](bismuth.md)→::@::←[copper](copper.md) <!--SR:!2027-02-28,612,230!2027-10-15,993,250-->
- [copper](copper.md)→::@::←[tungsten](tungsten.md) <!--SR:!2031-12-06,2236,290!2027-02-25,540,250-->
- [tungsten](tungsten.md)→::@::←[mercury](<mercury%20(element).md>) <!--SR:!2028-06-21,964,250!2027-04-09,460,210-->
- [mercury](<mercury%20(element).md>)→::@::←[silver](silver.md) <!--SR:!fsrs,2035-09-06T00:00:00.000Z,3311,3311.34329187,1,2,11,0,0,2026-08-13T00:00:00.000Z!2031-06-18,1991,330-->
- [silver](silver.md)→::@::←[gold](gold.md) <!--SR:!fsrs,2035-10-19T00:00:00.000Z,3401,3400.58390811,1,2,11,0,0,2026-06-27T00:00:00.000Z!2028-04-01,1423,350-->
- [gold](gold.md)→::@::←[platinum](platinum.md) <!--SR:!2028-01-27,1369,350!2027-04-17,1146,350-->
- [platinum](platinum.md)→::@::←_(least reactive)_ <!--SR:!2027-03-09,1114,350!fsrs,2035-11-13T00:00:00.000Z,3361,3360.96010085,1,2,11,0,0,2026-08-31T00:00:00.000Z-->

<!--/pytextgen-->

### metal–ion

<!--pytextgen generate section="1e32"--><!-- The following content is generated at 2024-02-17T20:43:14.994069+08:00. Any edits will be overridden! -->

- [caesium](caesium.md):@:Cs<sup>+</sup> <!--SR:!fsrs,2038-05-06T00:00:00.000Z,4151,4151.04902746,1,2,11,0,0,2026-12-24T00:00:00.000Z-->
- [rubidium](rubidium.md):@:Rb<sup>+</sup> <!--SR:!2029-06-11,1657,310-->
- [potassium](potassium.md):@:K<sup>+</sup> <!--SR:!2027-01-16,1077,350-->
- [sodium](sodium.md):@:Na<sup>+</sup> <!--SR:!2027-02-19,1104,350-->
- [lithium](lithium.md):@:Li<sup>+</sup> <!--SR:!2027-10-03,1278,350-->
- [barium](barium.md):@:Ba<sup>2+</sup> <!--SR:!2027-06-23,1199,350-->
- [strontium](strontium.md):@:Sr<sup>2+</sup> <!--SR:!2027-04-10,1140,350-->
- [calcium](calcium.md):@:Ca<sup>2+</sup> <!--SR:!2028-05-01,1441,350-->
- [magnesium](magnesium.md):@:Mg<sup>2+</sup> <!--SR:!2027-10-12,1287,350-->
- [beryllium](beryllium.md):@:Be<sup>2+</sup> <!--SR:!2031-04-06,2190,330-->
- [aluminium](aluminium.md):@:Al<sup>3+</sup> <!--SR:!2027-08-06,1232,350-->
- [titanium](titanium.md):@:Ti<sup>4+</sup> <!--SR:!2031-01-22,2133,330-->
- [manganese](manganese.md):@:Mn<sup>2+</sup> <!--SR:!2031-11-01,2350,330-->
- [zinc](zinc.md):@:Zn<sup>2+</sup> <!--SR:!2036-11-18,3862,350-->
- [chromium](chromium.md):@:Cr<sup>3+</sup> <!--SR:!2027-03-20,1123,350-->
- [iron](iron.md):@:Fe<sup>2+</sup> <!--SR:!2036-12-12,3880,350-->
- [cadmium](cadmium.md):@:Cd<sup>2+</sup> <!--SR:!fsrs,2033-08-02T00:00:00.000Z,2564,2564.24305872,1,2,10,0,0,2026-07-26T00:00:00.000Z-->
- [cobalt](cobalt.md):@:Co<sup>2+</sup> <!--SR:!2028-03-17,1410,350-->
- [nickel](nickel.md):@:Ni<sup>2+</sup> <!--SR:!2027-06-10,1190,350-->
- [tin](tin.md):@:Sn<sup>2+</sup> <!--SR:!2028-04-27,1437,350-->
- [lead](lead.md):@:Pb<sup>2+</sup> <!--SR:!2037-03-04,3946,350-->
- [antimony](antimony.md):@:Sb<sup>3+</sup> <!--SR:!2028-07-30,993,230-->
- [bismuth](bismuth.md):@:Bi<sup>3+</sup> <!--SR:!fsrs,2033-02-25T00:00:00.000Z,2281,2281.19960709,1.98030797,2,10,0,0,2026-11-28T00:00:00.000Z-->
- [copper](copper.md):@:Cu<sup>2+</sup> <!--SR:!2031-03-12,2161,330-->
- [tungsten](tungsten.md):@:W<sup>3+</sup> <!--SR:!2032-04-12,2467,330-->
- [mercury](<mercury%20(element).md>):@:Hg<sup>2+</sup> <!--SR:!2030-10-13,1764,290-->
- [silver](silver.md):@:Ag<sup>+</sup> <!--SR:!2032-03-27,2459,330-->
- [gold](gold.md):@:Au<sup>3+</sup> <!--SR:!2031-06-27,2256,330-->
- [platinum](platinum.md):@:Pt<sup>4+</sup> <!--SR:!2029-06-25,1551,310-->

<!--/pytextgen-->

<!--pytextgen generate section="8912"--><!-- The following content is generated at 2024-02-17T20:43:15.136674+08:00. Any edits will be overridden! -->

- Cs<sup>+</sup>:@:[caesium](caesium.md) <!--SR:!2030-04-27,1801,385-->
- Rb<sup>+</sup>:@:[rubidium](rubidium.md) <!--SR:!2029-10-04,1636,385-->
- K<sup>+</sup>:@:[potassium](potassium.md) <!--SR:!2030-03-22,1773,387-->
- Na<sup>+</sup>:@:[sodium](sodium.md) <!--SR:!2031-03-13,2057,385-->
- Li<sup>+</sup>:@:[lithium](lithium.md) <!--SR:!2029-11-19,1675,387-->
- Ba<sup>2+</sup>:@:[barium](barium.md) <!--SR:!2029-12-19,1700,387-->
- Sr<sup>2+</sup>:@:[strontium](strontium.md) <!--SR:!2029-05-05,1517,385-->
- Ca<sup>2+</sup>:@:[calcium](calcium.md) <!--SR:!2030-10-21,1945,385-->
- Mg<sup>2+</sup>:@:[magnesium](magnesium.md) <!--SR:!2029-12-04,1687,385-->
- Be<sup>2+</sup>:@:[beryllium](beryllium.md) <!--SR:!2030-01-20,1726,387-->
- Al<sup>3+</sup>:@:[aluminium](aluminium.md) <!--SR:!2029-11-01,1659,385-->
- Ti<sup>4+</sup>:@:[titanium](titanium.md) <!--SR:!2030-08-06,1879,385-->
- Mn<sup>2+</sup>:@:[manganese](manganese.md) <!--SR:!2028-10-16,1319,365-->
- Zn<sup>2+</sup>:@:[zinc](zinc.md) <!--SR:!2027-09-06,744,365-->
- Cr<sup>3+</sup>:@:[chromium](chromium.md) <!--SR:!2030-12-10,1987,387-->
- Fe<sup>2+</sup>:@:[iron](iron.md) <!--SR:!2030-03-24,1770,385-->
- Cd<sup>2+</sup>:@:[cadmium](cadmium.md) <!--SR:!2030-03-23,1774,385-->
- Co<sup>2+</sup>:@:[cobalt](cobalt.md) <!--SR:!2031-02-09,2032,385-->
- Ni<sup>2+</sup>:@:[nickel](nickel.md) <!--SR:!2030-06-22,1847,385-->
- Sn<sup>2+</sup>:@:[tin](tin.md) <!--SR:!2029-10-14,1649,387-->
- Pb<sup>2+</sup>:@:[lead](lead.md) <!--SR:!2027-10-09,952,345-->
- Sb<sup>3+</sup>:@:[antimony](antimony.md) <!--SR:!2027-12-27,1007,345-->
- Bi<sup>3+</sup>:@:[bismuth](bismuth.md) <!--SR:!2031-02-15,2037,385-->
- Cu<sup>2+</sup>:@:[copper](copper.md) <!--SR:!2030-05-14,1816,387-->
- W<sup>3+</sup>:@:[tungsten](tungsten.md) <!--SR:!2030-01-11,1717,385-->
- Hg<sup>2+</sup>:@:[mercury](<mercury%20(element).md>) <!--SR:!2030-12-20,1993,385-->
- Ag<sup>+</sup>:@:[silver](silver.md) <!--SR:!2030-07-14,1867,387-->
- Au<sup>3+</sup>:@:[gold](gold.md) <!--SR:!2030-10-09,1936,387-->
- Pt<sup>4+</sup>:@:[platinum](platinum.md) <!--SR:!2031-03-11,2055,385-->

<!--/pytextgen-->

### metal–reactivity

<!--pytextgen generate section="22ba"--><!-- The following content is generated at 2024-02-17T20:43:15.064424+08:00. Any edits will be overridden! -->

- [caesium](caesium.md):@:reacts with cold [water](water.md) <!--SR:!2027-10-07,1282,350-->
- [rubidium](rubidium.md):@:reacts with cold [water](water.md) <!--SR:!2028-02-21,1389,350-->
- [potassium](potassium.md):@:reacts with cold [water](water.md) <!--SR:!2027-03-25,1127,350-->
- [sodium](sodium.md):@:reacts with cold [water](water.md) <!--SR:!2035-10-30,3517,350-->
- [lithium](lithium.md):@:reacts with cold [water](water.md) <!--SR:!2036-08-29,3781,350-->
- [barium](barium.md):@:reacts with cold [water](water.md) <!--SR:!2029-05-27,1534,310-->
- [strontium](strontium.md):@:reacts with cold [water](water.md) <!--SR:!2029-06-08,1541,310-->
- [calcium](calcium.md):@:reacts with cold [water](water.md) <!--SR:!2031-02-26,2032,290-->
- [magnesium](magnesium.md):@:reacts very slowly with cold [water](water.md), rapidly with boiling water, and very vigorously with [acids](acid.md) <!--SR:!2027-08-11,475,170-->
- [beryllium](beryllium.md):@:reacts with [steam](steam.md) and [acids](acid.md) <!--SR:!2027-02-11,471,170-->
- [aluminium](aluminium.md):@:reacts with [steam](steam.md) and [acids](acid.md) <!--SR:!2028-01-07,691,190-->
- [titanium](titanium.md):@:reacts with concentrated [mineral acids](mineral%20acid.md) <!--SR:!2028-01-01,1043,250-->
- [manganese](manganese.md):@:reacts with [acids](acid.md), poorly with [steam](steam.md) <!--SR:!fsrs,2027-11-05T00:00:00.000Z,457,456.52457953,8.98461332,2,9,0,0,2026-08-05T00:00:00.000Z-->
- [zinc](zinc.md):@:reacts with [acids](acid.md), poorly with [steam](steam.md) <!--SR:!2027-07-15,1110,290-->
- [chromium](chromium.md):@:reacts with [acids](acid.md), poorly with [steam](steam.md) <!--SR:!2027-08-30,780,250-->
- [iron](iron.md):@:reacts with [acids](acid.md), poorly with [steam](steam.md) <!--SR:!2029-05-03,1608,310-->
- [cadmium](cadmium.md):@:reacts with [acids](acid.md), poorly with [steam](steam.md) <!--SR:!2029-07-21,1572,310-->
- [cobalt](cobalt.md):@:reacts with [acids](acid.md), poorly with [steam](steam.md) <!--SR:!2029-01-01,1381,290-->
- [nickel](nickel.md):@:reacts with [acids](acid.md), poorly with [steam](steam.md) <!--SR:!2032-02-17,2428,330-->
- [tin](tin.md):@:reacts with [acids](acid.md), poorly with [steam](steam.md) <!--SR:!2027-07-02,1046,290-->
- [lead](lead.md):@:reacts with [acids](acid.md), poorly with [steam](steam.md) <!--SR:!fsrs,2033-05-05T00:00:00.000Z,2390,2390.19547886,2.49272837,2,11,0,0,2026-10-19T00:00:00.000Z-->
- [antimony](antimony.md):@:may react with some strong [oxidizing agents](oxidizing%20agent.md) <!--SR:!fsrs,2033-11-10T00:00:00.000Z,2513,2512.90575206,1.98030797,2,11,0,0,2026-12-24T00:00:00.000Z-->
- [bismuth](bismuth.md):@:may react with some strong [oxidizing agents](oxidizing%20agent.md) <!--SR:!2028-11-26,1306,310-->
- [copper](copper.md):@:reacts slowly with [air](air.md) <!--SR:!2034-12-12,3155,310-->
- [tungsten](tungsten.md):@:may react with some strong [oxidizing agents](oxidizing%20agent.md) <!--SR:!2036-09-07,3754,350-->
- [mercury](<mercury%20(element).md>):@:may react with some strong [oxidizing agents](oxidizing%20agent.md) <!--SR:!fsrs,2035-10-03T00:00:00.000Z,3331,3331.20183445,1,2,11,0,0,2026-08-20T00:00:00.000Z-->
- [silver](silver.md):@:may react with some strong [oxidizing agents](oxidizing%20agent.md) <!--SR:!2027-03-31,1132,350-->
- [gold](gold.md):@:may react with some strong [oxidizing agents](oxidizing%20agent.md) <!--SR:!2027-05-25,1177,350-->
- [platinum](platinum.md):@:may react with some strong [oxidizing agents](oxidizing%20agent.md) <!--SR:!2027-09-28,1273,350-->

<!--/pytextgen-->

<!--pytextgen generate section="671a"--><!-- The following content is generated at 2024-02-17T20:43:15.023699+08:00. Any edits will be overridden! -->

- reacts with cold [water](water.md):@:[caesium](caesium.md), [rubidium](rubidium.md), [potassium](potassium.md), [sodium](sodium.md), [lithium](lithium.md), [barium](barium.md), [strontium](strontium.md), [calcium](calcium.md) <!--SR:!2027-07-23,580,185-->
- reacts very slowly with cold [water](water.md), rapidly with boiling water, and very vigorously with [acids](acid.md):@:[magnesium](magnesium.md) <!--SR:!fsrs,2035-08-19T00:00:00.000Z,3160,3160.28144086,1,2,11,0,0,2026-12-24T00:00:00.000Z-->
- reacts with [steam](steam.md) and [acids](acid.md):@:[beryllium](beryllium.md), [aluminium](aluminium.md) <!--SR:!fsrs,2028-04-10T00:00:00.000Z,591,591.49181631,7.98399827,2,9,0,0,2026-08-28T00:00:00.000Z-->
- reacts with concentrated [mineral acids](mineral%20acid.md):@:[titanium](titanium.md) <!--SR:!2031-11-20,2146,345-->
- reacts with [acids](acid.md), poorly with [steam](steam.md):@:[manganese](manganese.md), [zinc](zinc.md), [chromium](chromium.md), [iron](iron.md), [cadmium](cadmium.md), [cobalt](cobalt.md), [nickel](nickel.md), [tin](tin.md), [lead](lead.md) <!--SR:!2027-01-19,236,150-->
- may react with some strong [oxidizing agents](oxidizing%20agent.md):@:[antimony](antimony.md), [bismuth](bismuth.md), [tungsten](tungsten.md), [mercury](<mercury%20(element).md>), [silver](silver.md), [gold](gold.md), [platinum](platinum.md) <!--SR:!fsrs,2029-12-03T00:00:00.000Z,1265,1264.73222106,4.17854087,2,10,0,0,2026-06-17T00:00:00.000Z-->
- reacts slowly with [air](air.md):@:[copper](copper.md) <!--SR:!2028-04-09,1171,365-->

<!--/pytextgen-->

### metal–extraction

<!--pytextgen generate section="ba24"--><!-- The following content is generated at 2024-02-17T20:43:15.115428+08:00. Any edits will be overridden! -->

- [caesium](caesium.md):@:[electrolysis](electrolysis.md) <!--SR:!2027-12-20,1337,350-->
- [rubidium](rubidium.md):@:[electrolysis](electrolysis.md) <!--SR:!fsrs,2036-12-03T00:00:00.000Z,3632,3631.77558124,1,2,11,0,0,2026-12-24T00:00:00.000Z-->
- [potassium](potassium.md):@:[electrolysis](electrolysis.md) <!--SR:!2036-04-21,3645,350-->
- [sodium](sodium.md):@:[electrolysis](electrolysis.md) <!--SR:!2028-07-07,1498,350-->
- [lithium](lithium.md):@:[electrolysis](electrolysis.md) <!--SR:!2035-11-01,3558,350-->
- [barium](barium.md):@:[electrolysis](electrolysis.md) <!--SR:!2027-02-27,1025,330-->
- [strontium](strontium.md):@:[electrolysis](electrolysis.md) <!--SR:!2031-08-05,2027,330-->
- [calcium](calcium.md):@:[electrolysis](electrolysis.md) <!--SR:!fsrs,2036-03-04T00:00:00.000Z,3440,3440.14683443,1,2,11,0,0,2026-10-03T00:00:00.000Z-->
- [magnesium](magnesium.md):@:[electrolysis](electrolysis.md) <!--SR:!2028-09-19,1137,270-->
- [beryllium](beryllium.md):@:[electrolysis](electrolysis.md) <!--SR:!2029-03-06,1281,310-->
- [aluminium](aluminium.md):@:[electrolysis](electrolysis.md) <!--SR:!2031-06-17,1866,250-->
- [titanium](titanium.md):@:[pyrometallurgical](pyrometallurgy.md) extraction using [magnesium](magnesium.md) <!--SR:!fsrs,2027-10-09T00:00:00.000Z,355,354.71212202,9.23597837,2,9,0,0,2026-10-19T00:00:00.000Z-->
- [manganese](manganese.md):@:[smelting](smelting.md) with [coke](<coke%20(fuel).md>) <!--SR:!2027-05-29,453,170-->
- [zinc](zinc.md):@:[smelting](smelting.md) with [coke](<coke%20(fuel).md>) <!--SR:!2029-01-20,1526,310-->
- [chromium](chromium.md):@:[aluminothermic reaction](aluminothermic%20reaction.md) <!--SR:!2029-10-27,1507,270-->
- [iron](iron.md):@:[smelting](smelting.md) with [coke](<coke%20(fuel).md>) <!--SR:!2035-07-04,3333,330-->
- [cadmium](cadmium.md):@:[smelting](smelting.md) with [coke](<coke%20(fuel).md>) <!--SR:!2032-10-21,2617,330-->
- [cobalt](cobalt.md):@:[smelting](smelting.md) with [coke](<coke%20(fuel).md>) <!--SR:!2032-04-03,2458,330-->
- [nickel](nickel.md):@:[smelting](smelting.md) with [coke](<coke%20(fuel).md>) <!--SR:!fsrs,2036-12-12T00:00:00.000Z,3639,3639.02367048,1,2,11,0,0,2026-12-26T00:00:00.000Z-->
- [tin](tin.md):@:[smelting](smelting.md) with [coke](<coke%20(fuel).md>) <!--SR:!fsrs,2033-09-28T00:00:00.000Z,2492,2492.2241549,1.98030797,2,11,0,0,2026-12-02T00:00:00.000Z-->
- [lead](lead.md):@:[smelting](smelting.md) with [coke](<coke%20(fuel).md>) <!--SR:!2027-03-23,812,290-->
- [antimony](antimony.md):@:heat or physical extraction <!--SR:!2030-03-29,1742,310-->
- [bismuth](bismuth.md):@:heat or physical extraction <!--SR:!2032-04-24,2468,330-->
- [copper](copper.md):@:heat or physical extraction <!--SR:!2033-09-09,2846,330-->
- [tungsten](tungsten.md):@:heat or physical extraction <!--SR:!2028-05-06,1446,350-->
- [mercury](<mercury%20(element).md>):@:heat or physical extraction <!--SR:!2035-09-14,3481,350-->
- [silver](silver.md):@:heat or physical extraction <!--SR:!fsrs,2036-10-07T00:00:00.000Z,3595,3594.53136312,1,2,11,0,0,2026-12-04T00:00:00.000Z-->
- [gold](gold.md):@:heat or physical extraction <!--SR:!2027-04-23,1150,350-->
- [platinum](platinum.md):@:heat or physical extraction <!--SR:!2027-05-14,1079,330-->

<!--/pytextgen-->

<!--pytextgen generate section="ee23"--><!-- The following content is generated at 2024-02-17T20:43:15.045911+08:00. Any edits will be overridden! -->

- [electrolysis](electrolysis.md):@:[caesium](caesium.md), [rubidium](rubidium.md), [potassium](potassium.md), [sodium](sodium.md), [lithium](lithium.md), [barium](barium.md), [strontium](strontium.md), [calcium](calcium.md), [magnesium](magnesium.md), [beryllium](beryllium.md), [aluminium](aluminium.md) <!--SR:!fsrs,2027-02-14T00:00:00.000Z,118,117.74854248,9.97047151,2,8,0,0,2026-10-19T00:00:00.000Z-->
- [pyrometallurgical](pyrometallurgy.md) extraction using [magnesium](magnesium.md):@:[titanium](titanium.md) <!--SR:!2028-02-06,993,287-->
- [smelting](smelting.md) with [coke](<coke%20(fuel).md>):@:[manganese](manganese.md), [zinc](zinc.md), [iron](iron.md), [cadmium](cadmium.md), [cobalt](cobalt.md), [nickel](nickel.md), [tin](tin.md), [lead](lead.md) <!--SR:!fsrs,2027-09-03T00:00:00.000Z,295,294.87177561,8.98461332,2,8,0,0,2026-11-12T00:00:00.000Z-->
- [aluminothermic reaction](aluminothermic%20reaction.md):@:[chromium](chromium.md) <!--SR:!2027-05-03,750,267-->
- heat or physical extraction:@:[antimony](antimony.md), [bismuth](bismuth.md), [copper](copper.md), [tungsten](tungsten.md), [mercury](<mercury%20(element).md>), [silver](silver.md), [gold](gold.md), [platinum](platinum.md) <!--SR:!fsrs,2031-01-03T00:00:00.000Z,1490,1490.35600793,4.17854087,2,10,0,0,2026-12-05T00:00:00.000Z-->

<!--/pytextgen-->

## reactions

### reactions between water and acids

{@{More reactive [metals](metal.md)}@} react with {@{cold [water](water.md)}@} to form {@{the metal [hydroxide](hydroxide.md) and [hydrogen](hydrogen.md)}@}. <!--SR:!2027-08-02,1066,290!fsrs,2027-03-04T00:00:00.000Z,236,236.27546921,1,2,6,0,0,2026-07-11T00:00:00.000Z!fsrs,2028-01-14T00:00:00.000Z,469,468.69043243,1,2,3,0,0,2026-10-02T00:00:00.000Z-->

{@{Moderately reactive metals}@} react with {@{[steam](steam.md) or [acids](acid.md)}@} to form {@{respectively the metal [oxide](oxide.md) or [salt](<salt%20(chemistry).md>), along with [hydrogen](hydrogen.md)}@}. <!--SR:!2032-10-23,2375,270!fsrs,2027-11-03T00:00:00.000Z,446,445.88048156,1,2,7,0,0,2026-08-14T00:00:00.000Z!fsrs,2027-11-03T00:00:00.000Z,446,445.88048156,1,2,7,0,0,2026-08-14T00:00:00.000Z-->

## references

This text incorporates [content](https://en.wikipedia.org/wiki/reactivity_series) from [Wikipedia](Wikipedia.md) available under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license.
