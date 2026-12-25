---
aliases:
  - cumulative gain chart
  - cumulative gain charts
  - decile-wise lift chart
  - decile-wise lift charts
  - gain chart
  - gain charts
  - lift chart
  - lift charts
tags:
  - flashcard/active/special/lift_chart
  - language/in/English
---

# lift chart

{@{A __lift chart__}@}, also called {@{__cumulative gain chart__, or just __gain chart__}@}, is {@{a chart that visualizes the effect of a predictive [classification](../general/statistical%20classification.md) model}@}. <!--SR:!fsrs,2031-06-21T00:00:00.000Z,1828,1827.99318262,2.580677,2,10,0,0,2026-06-19T00:00:00.000Z!2031-01-04,1808,318!fsrs,2027-01-03T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-10-29T00:00:00.000Z-->

A __decile-wise lift chart__ is a variant of the lift chart that {@{visualizes the [lift](../general/association%20rule%20learning.md#lift) in the ten [deciles](../general/decile.md) of the data}@}. <!--SR:!fsrs,2032-08-22T00:00:00.000Z,2202,2202.01023461,1,2,10,0,0,2026-08-12T00:00:00.000Z-->

## construction

To construct a lift chart, first select {@{an attribute as the outcome attribute to predict}@}. Then, {@{choose a possible value of that attribute as "success"}@}. The attribute is {@{usually discrete, but can be continuous if a "success" value can be defined at an endpoint of the attribute range}@}. Then, {@{choose a possible value of that attribute as "success". For continuous attributes, this means the closer a datum is to the "success" value, the more "successful" the data is}@}. Then have your model {@{predict the outcome attribute}@}. The prediction outcome is {@{usually discrete, but can be continuous if it can be ordered consistent with the discretized attribute, like the prediction outcome is a confidence of the attribute being the "success" value}@}. Now order the entire dataset {@{according to the predicted outcome, then the actual outcome, and then arbitrarily if there is still a tie. "Success" value must have the highest priority}@}. Finally, inspect the dataset {@{following the above order}@}. Plot {@{the cumulative number of observations that have the "success" value as the actual outcome (_y_-axis, labeled "cumulative")}@} against {@{the number of observations inspected (_x_-axis, labeled "# cases") using a curve graph}@}. This is {@{the _lift curve_}@}. Also plot {@{the _baseline curve_ representing the average performance of all possible classifiers}@}, which is simply {@{a line between the start of the lift curve and the end of the lift curve}@}. <!--SR:!2032-05-24,2251,330!fsrs,2031-12-22T00:00:00.000Z,2001,2000.97644738,1.98030797,2,10,0,0,2026-06-30T00:00:00.000Z!2028-07-05,1037,298!2028-10-22,1172,290!2031-08-16,2008,318!2028-06-23,1094,298!fsrs,2030-12-12T00:00:00.000Z,1636,1635.65558581,2.98092302,2,10,0,0,2026-06-20T00:00:00.000Z!fsrs,2029-02-19T00:00:00.000Z,798,797.71251496,3.48123055,2,9,0,0,2026-12-14T00:00:00.000Z!2027-04-16,782,300!fsrs,2029-03-08T00:00:00.000Z,847,847.41470985,1,2,6,0,0,2026-11-12T00:00:00.000Z!fsrs,2029-03-08T00:00:00.000Z,847,847.41470985,1,2,6,0,0,2026-11-12T00:00:00.000Z!fsrs,2029-03-08T00:00:00.000Z,847,847.41470985,1,2,6,0,0,2026-11-12T00:00:00.000Z!fsrs,2029-03-08T00:00:00.000Z,847,847.41470985,1,2,6,0,0,2026-11-12T00:00:00.000Z-->

> [!example] examples
>
> {@{A quick example}@} below.
>
> {@{![lift chart example](attachments/Pasted%20image%2020240322145601.png)}@} <!--SR:!2030-08-07,1712,310!2028-01-01,701,342-->

### decile-wise

To construct a decile-wise lift chart, {@{follow the same [instructions above](#construction) up until before plotting}@}. Then, {@{split the data}@} into {@{ten equal portions called deciles, preserving order}@}. {@{The 1st decile}@} is {@{the first 10% of the dataset, and so on}@}. If {@{a decile split is in the middle of an observation}@}, choose {@{a splitting policy that fits your scenario best}@}. One possible way is to {@{weight the sample based on the split proportion}@}. Then, calculate {@{the global mean of the _actual_ outcome for the entire dataset}@}, and {@{the decile mean of the _actual_ outcome for each decile}@}. For {@{a boolean outcome attribute}@}, you can consider {@{the "success" value as 1 and the other value as 0}@}. Next, calculate {@{the decile mean divided by the global mean for each decile}@}. Finally, {@{plot the decile mean divided by the global mean \(_y_-axis, label "decile mean/global mean"\)}@} over {@{the ten deciles \(_x_-axis, label "deciles"\) in a bar chart}@}. <!--SR:!fsrs,2031-08-17T00:00:00.000Z,1840,1839.68256205,2.580677,2,10,0,0,2026-08-03T00:00:00.000Z!2027-10-22,630,290!2027-07-31,814,270!fsrs,2030-04-11T05:23:44.067Z,1405,1405.30432575,3.98153807,2,10,0,0,2026-06-06T05:23:44.067Z!2029-10-12,1466,310!2028-12-01,1152,270!2028-07-24,814,346!fsrs,2031-11-08T00:00:00.000Z,1795,1794.70811486,1,2,10,0,0,2026-12-09T00:00:00.000Z!fsrs,2031-10-17T00:00:00.000Z,1778,1778.39666767,1,2,10,0,0,2026-12-04T00:00:00.000Z!fsrs,2032-01-15T00:00:00.000Z,1846,1846.13451085,1,2,10,0,0,2026-12-26T00:00:00.000Z!fsrs,2031-10-07T00:00:00.000Z,1770,1770.23290281,1,2,10,0,0,2026-12-02T00:00:00.000Z!2027-01-02,401,366!2027-01-09,407,366!2027-01-05,403,366!2027-01-09,407,366-->

> [!example] examples
>
> {@{A quick example}@} below, using the same data as above.
>
> {@{![decile-wise lift chart example](attachments/Pasted%20image%2020240322164126.png)}@} <!--SR:!2028-10-15,1165,290!2028-12-29,1010,362-->

## interpretation

For {@{the normal lift chart}@}, {@{the baseline curve}@} represents {@{the average lift curve of all possible classifiers}@}. Consider {@{the area enclosed between the model curve and the baseline curve}@}. Treat {@{all enclosed areas above the baseline curve as positive and below the baseline curve as negative}@}, which we will call {@{the _signed area_}@} here. Add {@{the signed areas together}@}. {@{The larger the signed area}@}, {@{the better the model at predicting the "success" value}@}, and vice versa. <!--SR:!2029-01-10,1277,318!fsrs,2033-11-26T00:00:00.000Z,2633,2632.64298746,1,2,10,0,0,2026-09-11T00:00:00.000Z!2028-04-21,966,290!2027-01-22,776,330!fsrs,2033-10-10T00:00:00.000Z,2598,2598.4733654,1,2,10,0,0,2026-08-30T00:00:00.000Z!2027-02-08,417,377!2027-08-22,475,387!fsrs,2027-01-03T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-10-29T00:00:00.000Z!fsrs,2027-01-03T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-10-29T00:00:00.000Z-->

For {@{the decile-wise lift chart}@}, the classifier is {@{ideal when the bars are maximum starting from the first decile}@}, {@{dropping off suddenly in one of the decile, and then zero for the rest of the deciles}@}. <!--SR:!fsrs,2033-03-12T00:00:00.000Z,2338,2337.82154168,1.58006195,2,10,0,0,2026-10-17T00:00:00.000Z!fsrs,2027-01-03T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-10-29T00:00:00.000Z!fsrs,2027-01-03T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-10-29T00:00:00.000Z-->
