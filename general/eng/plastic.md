---
aliases:
  - plastic
  - plastics
tags:
  - flashcard/active/general/eng/plastic
  - language/in/English
---

# plastic

```Python
# pytextgen generate module
# import ../../scripts/utility.py.md
```

__Plastics__ are {@{[synthetic](synthetic%20polymers.md) or semi-synthetic [materials](material.md) consisting of [polymers](polymer.md)}@}. <!--SR:!2031-01-12,2140,321-->

## types

```Python
# pytextgen generate data
from asyncer import create_task_group
from itertools import chain
headers = ('name', '[chemical formula](chemical%20formula.md)', '[property(s)](property.md)', 'use(s)',)
table = (
  ('[high-density polyethylene](high-density%20polyethylene.md) (HDPE)', '![polyethylene](../../archives/Wikimedia%20Commons/Polyethylene%20repeat%20unit.svg)', 'higher [melting point](melting%20point.md) than LDPE, low [density](density.md), [rigid](stiffness.md)', '[bottles](bottle.md), [boxes](boxes.md), [buckets](bucket.md)'),
  ('[low-density polyethylene](low-density%20polyethylene.md) (LDPE)', '![polyethylene](../../archives/Wikimedia%20Commons/Polyethylene%20repeat%20unit.svg)', 'flexible, low [density](density.md), [thermoplastic](thermoplastic.md)', 'flexible cold water pipes, food wrapping films, [plastic bags](plastic%20bag.md)',),
  ('[polyethylene terephthalate](polyethylene%20terephthalate.md) (PET)', '![polyethylene terephthalate](../../archives/Wikimedia%20Commons/Polyethyleneterephthalate.svg)', 'high chemical resistance, high [water](water.md) resistance, low [density](density.md), smooth, [strong](strength%20of%20materials.md), [tough](toughness.md)', '[bottles](bottle.md), [clothing](clothing.md), [fibers](fiber.md), lightweight sails',),
  ('[polymethyl methacrylate](poly(methyl%20methacrylate).md) (PMMA), Perspex', '![poly(methyl methacrylate)](../../archives/Wikimedia%20Commons/PMMA%20repeating%20unit.svg)', '[hard](hardness.md), [rigid](rigidity.md), [tough](toughness.md), [transparent](transparency%20and%20translucency.md)', '[airplane](airplane.md) windows, [goggles](goggles.md), [plastic optical fibers](plastic%20optical%20fiber.md)',),
  ('[polypropylene](polypropylene.md) (PP)', '![polypropylene](../../archives/Wikimedia%20Commons/Polypropylen.svg)', 'high chemical resistance, high [melting point](melting%20point.md), low [density](density.md)', '[fibers](fiber.md), [food containers](food%20storage%20container.md), [ropes](rope.md)',),
  ('[polystyrene](polystyrene.md) (PS)', '![polystyrene](../../archives/Wikimedia%20Commons/Polystyrene.svg)', 'expanded: very low [density](density.md), [rigid](stiffness.md), non-[toxic](toxicity.md), poor [thermal conductivity](thermal%20conductivity.md), [shock](shock%20(mechanics).md)-absorbing; solid: [brittle](brittleness.md), [hard](hardness.md), [transparent](transparency%20and%20translucency.md)', 'expanded: [construction](construction.md), [disposable](disposable%20product.md) [cutlery](cutlery.md), [packaging](packaging%20and%20labeling.md); solid: [optical disc packaging](optical%20disc%20packaging.md), [transparent](transparency%20and%20translucency.md) [containers](container.md)'),
  ('[polyvinyl chloride](polyvinyl%20chloride.md) (PVC)', '![polyvinyl chloride](../../archives/Wikimedia%20Commons/Polyvinylchlorid.svg)', '[brittle](brittleness.md), poor [electrical conductivity](electrical%20conductivity.md), [poisonous](poison.md), [rigid](stiffness.md) but can become flexible, [waterproof](waterproof.md)', '[electrical cable](electrical%20cable.md) insulation, pipes, [waterproof](waterproof.md) [clothes](textile.md)',),
)
results = []
async with create_task_group() as tg:
  results.append(tg.soonify(memorize_table)(
    __env__.cwf_sects('9403', '234a',),
    headers, table,
  ))
  results.append(tg.soonify(memorize_map)(
    __env__.cwf_sects(None, '30f9', '9283',),
    items_to_map(*(row[:2] for row in table)),
  ))
  results.append(tg.soonify(memorize_map)(
    __env__.cwf_sects(None, 'e928', None,),
    items_to_map(*((row[0], row[2]) for row in table)),
  ))
  results.append(tg.soonify(memorize_map)(
    __env__.cwf_sects(None, 'aa92', None,),
    items_to_map(*((row[0], row[3]) for row in table)),
  ))
return chain.from_iterable([r.value for r in results])
```

<!--pytextgen generate section="9403"--><!-- The following content is generated at 2026-01-25T23:32:19.043346+08:00. Any edits will be overridden! -->

> | name                                                                      | [chemical formula](chemical%20formula.md)                                                       | [property(s)](property.md)                                                                                                                                                                                                                                                                               | use(s)                                                                                                                                                                                                                                                                                             |
> | ------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
> | [high-density polyethylene](high-density%20polyethylene.md) (HDPE)        | ![polyethylene](../../archives/Wikimedia%20Commons/Polyethylene%20repeat%20unit.svg)            | higher [melting point](melting%20point.md) than LDPE, low [density](density.md), [rigid](stiffness.md)                                                                                                                                                                                                   | [bottles](bottle.md), [boxes](boxes.md), [buckets](bucket.md)                                                                                                                                                                                                                                      |
> | [low-density polyethylene](low-density%20polyethylene.md) (LDPE)          | ![polyethylene](../../archives/Wikimedia%20Commons/Polyethylene%20repeat%20unit.svg)            | flexible, low [density](density.md), [thermoplastic](thermoplastic.md)                                                                                                                                                                                                                                   | flexible cold water pipes, food wrapping films, [plastic bags](plastic%20bag.md)                                                                                                                                                                                                                   |
> | [polyethylene terephthalate](polyethylene%20terephthalate.md) (PET)       | ![polyethylene terephthalate](../../archives/Wikimedia%20Commons/Polyethyleneterephthalate.svg) | high chemical resistance, high [water](water.md) resistance, low [density](density.md), smooth, [strong](strength%20of%20materials.md), [tough](toughness.md)                                                                                                                                            | [bottles](bottle.md), [clothing](clothing.md), [fibers](fiber.md), lightweight sails                                                                                                                                                                                                               |
> | [polymethyl methacrylate](poly(methyl%20methacrylate).md) (PMMA), Perspex | ![poly(methyl methacrylate)](../../archives/Wikimedia%20Commons/PMMA%20repeating%20unit.svg)    | [hard](hardness.md), [rigid](rigidity.md), [tough](toughness.md), [transparent](transparency%20and%20translucency.md)                                                                                                                                                                                    | [airplane](airplane.md) windows, [goggles](goggles.md), [plastic optical fibers](plastic%20optical%20fiber.md)                                                                                                                                                                                     |
> | [polypropylene](polypropylene.md) (PP)                                    | ![polypropylene](../../archives/Wikimedia%20Commons/Polypropylen.svg)                           | high chemical resistance, high [melting point](melting%20point.md), low [density](density.md)                                                                                                                                                                                                            | [fibers](fiber.md), [food containers](food%20storage%20container.md), [ropes](rope.md)                                                                                                                                                                                                             |
> | [polystyrene](polystyrene.md) (PS)                                        | ![polystyrene](../../archives/Wikimedia%20Commons/Polystyrene.svg)                              | expanded: very low [density](density.md), [rigid](stiffness.md), non-[toxic](toxicity.md), poor [thermal conductivity](thermal%20conductivity.md), [shock](shock%20(mechanics).md)-absorbing; solid: [brittle](brittleness.md), [hard](hardness.md), [transparent](transparency%20and%20translucency.md) | expanded: [construction](construction.md), [disposable](disposable%20product.md) [cutlery](cutlery.md), [packaging](packaging%20and%20labeling.md); solid: [optical disc packaging](optical%20disc%20packaging.md), [transparent](transparency%20and%20translucency.md) [containers](container.md) |
> | [polyvinyl chloride](polyvinyl%20chloride.md) (PVC)                       | ![polyvinyl chloride](../../archives/Wikimedia%20Commons/Polyvinylchlorid.svg)                  | [brittle](brittleness.md), poor [electrical conductivity](electrical%20conductivity.md), [poisonous](poison.md), [rigid](stiffness.md) but can become flexible, [waterproof](waterproof.md)                                                                                                              | [electrical cable](electrical%20cable.md) insulation, pipes, [waterproof](waterproof.md) [clothes](textile.md)                                                                                                                                                                                     |

<!--/pytextgen-->

<!--pytextgen generate section="234a"--><!-- The following content is generated at 2024-01-04T20:17:52.496485+08:00. Any edits will be overridden! -->

- _(begin)_→::@::←[high-density polyethylene](high-density%20polyethylene.md) (HDPE) <!--SR:!2028-09-05,1550,354!2028-04-01,1329,341-->
- [high-density polyethylene](high-density%20polyethylene.md) (HDPE)→::@::←[low-density polyethylene](low-density%20polyethylene.md) (LDPE) <!--SR:!2028-08-25,1541,354!2028-03-27,1325,341-->
- [low-density polyethylene](low-density%20polyethylene.md) (LDPE)→::@::←[polyethylene terephthalate](polyethylene%20terephthalate.md) (PET) <!--SR:!2029-01-01,1265,254!2027-06-25,1115,334-->
- [polyethylene terephthalate](polyethylene%20terephthalate.md) (PET)→::@::←[polymethyl methacrylate](poly(methyl%20methacrylate).md) (PMMA), Perspex <!--SR:!2029-01-04,1124,269!2030-05-01,1609,269-->
- [polymethyl methacrylate](poly(methyl%20methacrylate).md) (PMMA), Perspex→::@::←[polypropylene](polypropylene.md) (PP) <!--SR:!fsrs,2028-08-29T00:00:00.000Z,714,714.42918299,8.39199653,2,10,0,0,2026-09-15T00:00:00.000Z!2030-02-08,1682,294-->
- [polypropylene](polypropylene.md) (PP)→::@::←[polystyrene](polystyrene.md) (PS) <!--SR:!2033-09-17,2695,294!fsrs,2032-02-02T00:00:00.000Z,2042,2041.59116392,2.78080001,2,10,0,0,2026-07-01T00:00:00.000Z-->
- [polystyrene](polystyrene.md) (PS)→::@::←[polyvinyl chloride](polyvinyl%20chloride.md) (PVC) <!--SR:!2027-03-25,1048,334!fsrs,2033-01-09T00:00:00.000Z,2368,2367.82944844,2.43058475,2,11,0,0,2026-07-17T00:00:00.000Z-->
- [polyvinyl chloride](polyvinyl%20chloride.md) (PVC)→::@::←_(end)_ <!--SR:!2028-05-01,1449,354!2027-07-03,1121,334-->

<!--/pytextgen-->

### name–chemical formula

<!--pytextgen generate section="30f9"--><!-- The following content is generated at 2024-01-04T20:17:52.436922+08:00. Any edits will be overridden! -->

- [high-density polyethylene](high-density%20polyethylene.md) (HDPE):@:![polyethylene](../../archives/Wikimedia%20Commons/Polyethylene%20repeat%20unit.svg) <!--SR:!fsrs,2036-12-15T00:00:00.000Z,3642,3642.29326137,1,2,11,0,0,2026-12-26T00:00:00.000Z-->
- [low-density polyethylene](low-density%20polyethylene.md) (LDPE):@:![polyethylene](../../archives/Wikimedia%20Commons/Polyethylene%20repeat%20unit.svg) <!--SR:!2028-06-07,1476,354-->
- [polyethylene terephthalate](polyethylene%20terephthalate.md) (PET):@:![polyethylene terephthalate](../../archives/Wikimedia%20Commons/Polyethyleneterephthalate.svg) <!--SR:!2027-08-14,1051,274-->
- [polymethyl methacrylate](poly(methyl%20methacrylate).md) (PMMA), Perspex:@:![poly(methyl methacrylate)](../../archives/Wikimedia%20Commons/PMMA%20repeating%20unit.svg) <!--SR:!fsrs,2027-11-21T00:00:00.000Z,345,345.40639956,8.48672837,2,9,0,0,2026-12-11T00:00:00.000Z-->
- [polypropylene](polypropylene.md) (PP):@:![polypropylene](../../archives/Wikimedia%20Commons/Polypropylen.svg) <!--SR:!2028-03-23,1322,341-->
- [polystyrene](polystyrene.md) (PS):@:![polystyrene](../../archives/Wikimedia%20Commons/Polystyrene.svg) <!--SR:!2030-02-14,1639,321-->
- [polyvinyl chloride](polyvinyl%20chloride.md) (PVC):@:![polyvinyl chloride](../../archives/Wikimedia%20Commons/Polyvinylchlorid.svg) <!--SR:!2029-06-14,1783,369-->

<!--/pytextgen-->

<!--pytextgen generate section="9283"--><!-- The following content is generated at 2024-01-04T20:17:52.533818+08:00. Any edits will be overridden! -->

- ![polyethylene](../../archives/Wikimedia%20Commons/Polyethylene%20repeat%20unit.svg):@:[high-density polyethylene](high-density%20polyethylene.md) (HDPE), [low-density polyethylene](low-density%20polyethylene.md) (LDPE) <!--SR:!2028-08-13,1531,354-->
- ![polyethylene terephthalate](../../archives/Wikimedia%20Commons/Polyethyleneterephthalate.svg):@:[polyethylene terephthalate](polyethylene%20terephthalate.md) (PET) <!--SR:!2029-08-24,1210,254-->
- ![poly(methyl methacrylate)](../../archives/Wikimedia%20Commons/PMMA%20repeating%20unit.svg):@:[polymethyl methacrylate](poly(methyl%20methacrylate).md) (PMMA), Perspex <!--SR:!2029-01-28,1407,294-->
- ![polypropylene](../../archives/Wikimedia%20Commons/Polypropylen.svg):@:[polypropylene](polypropylene.md) (PP) <!--SR:!2035-02-05,3307,341-->
- ![polystyrene](../../archives/Wikimedia%20Commons/Polystyrene.svg):@:[polystyrene](polystyrene.md) (PS) <!--SR:!2035-03-19,3311,341-->
- ![polyvinyl chloride](../../archives/Wikimedia%20Commons/Polyvinylchlorid.svg):@:[polyvinyl chloride](polyvinyl%20chloride.md) (PVC) <!--SR:!2028-02-19,1301,349-->

<!--/pytextgen-->

### name–property(s)

<!--pytextgen generate section="e928"--><!-- The following content is generated at 2024-01-04T20:17:52.406405+08:00. Any edits will be overridden! -->

- [high-density polyethylene](high-density%20polyethylene.md) (HDPE):@:higher [melting point](melting%20point.md) than LDPE, low [density](density.md), [rigid](stiffness.md) <!--SR:!2030-03-23,1492,234-->
- [low-density polyethylene](low-density%20polyethylene.md) (LDPE):@:flexible, low [density](density.md), [thermoplastic](thermoplastic.md) <!--SR:!2028-03-06,647,214-->
- [polyethylene terephthalate](polyethylene%20terephthalate.md) (PET):@:high chemical resistance, high [water](water.md) resistance, low [density](density.md), smooth, [strong](strength%20of%20materials.md), [tough](toughness.md) <!--SR:!2027-03-13,421,170-->
- [polymethyl methacrylate](poly(methyl%20methacrylate).md) (PMMA), Perspex:@:[hard](hardness.md), [rigid](rigidity.md), [tough](toughness.md), [transparent](transparency%20and%20translucency.md) <!--SR:!2031-10-08,2073,261-->
- [polypropylene](polypropylene.md) (PP):@:high chemical resistance, high [melting point](melting%20point.md), low [density](density.md) <!--SR:!2027-05-02,365,150-->
- [polystyrene](polystyrene.md) (PS):@:expanded: very low [density](density.md), [rigid](stiffness.md), non-[toxic](toxicity.md), poor [thermal conductivity](thermal%20conductivity.md), [shock](shock%20(mechanics).md)-absorbing; solid: [brittle](brittleness.md), [hard](hardness.md), [transparent](transparency%20and%20translucency.md) <!--SR:!2028-08-24,869,201-->
- [polyvinyl chloride](polyvinyl%20chloride.md) (PVC):@:[brittle](brittleness.md), poor [electrical conductivity](electrical%20conductivity.md), [poisonous](poison.md), [rigid](stiffness.md) but can become flexible, [waterproof](waterproof.md) <!--SR:!fsrs,2028-01-19T00:00:00.000Z,423,422.65148973,9.23597837,2,9,0,0,2026-11-22T00:00:00.000Z-->

<!--/pytextgen-->

### name–use(s)

<!--pytextgen generate section="aa92"--><!-- The following content is generated at 2024-01-04T20:17:52.377880+08:00. Any edits will be overridden! -->

- [high-density polyethylene](high-density%20polyethylene.md) (HDPE):@:[bottles](bottle.md), [boxes](boxes.md), [buckets](bucket.md) <!--SR:!2029-09-22,1615,274-->
- [low-density polyethylene](low-density%20polyethylene.md) (LDPE):@:flexible cold water pipes, food wrapping films, [plastic bags](plastic%20bag.md) <!--SR:!2028-10-12,1214,230-->
- [polyethylene terephthalate](polyethylene%20terephthalate.md) (PET):@:[bottles](bottle.md), [clothing](clothing.md), [fibers](fiber.md), lightweight sails <!--SR:!fsrs,2027-12-15T00:00:00.000Z,419,418.74470775,9.23597837,2,9,0,0,2026-10-22T00:00:00.000Z-->
- [polymethyl methacrylate](poly(methyl%20methacrylate).md) (PMMA), Perspex:@:[airplane](airplane.md) windows, [goggles](goggles.md), [plastic optical fibers](plastic%20optical%20fiber.md) <!--SR:!fsrs,2031-07-11T00:00:00.000Z,1692,1692.45757373,5.07764087,2,11,0,0,2026-11-22T00:00:00.000Z-->
- [polypropylene](polypropylene.md) (PP):@:[fibers](fiber.md), [food containers](food%20storage%20container.md), [ropes](rope.md) <!--SR:!2027-05-27,448,170-->
- [polystyrene](polystyrene.md) (PS):@:expanded: [construction](construction.md), [disposable](disposable%20product.md) [cutlery](cutlery.md), [packaging](packaging%20and%20labeling.md); solid: [optical disc packaging](optical%20disc%20packaging.md), [transparent](transparency%20and%20translucency.md) [containers](container.md) <!--SR:!fsrs,2030-04-27T00:00:00.000Z,1330,1329.67395655,6.43304494,2,10,0,0,2026-09-05T00:00:00.000Z-->
- [polyvinyl chloride](polyvinyl%20chloride.md) (PVC):@:[electrical cable](electrical%20cable.md) insulation, pipes, [waterproof](waterproof.md) [clothes](textile.md) <!--SR:!2030-01-14,1444,249-->

<!--/pytextgen-->

## references

This text incorporates [content](https://en.wikipedia.org/wiki/plastic) from [Wikipedia](Wikipedia.md) available under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license.
