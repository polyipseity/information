---
aliases:
  - hierarchical cluster
  - hierarchical clustering
  - hierarchical clusters
tags:
  - flashcard/active/general/eng/hierarchical_clustering
  - language/in/English
---

# hierarchical clustering

```Python
# pytextgen generate module
# import ../../scripts/utility.py.md
```

In [data mining](data%20mining.md) and [statistics](statistics.md), __hierarchical clustering__ is {@{a method of [cluster analysis](cluster%20analysis.md) that builds a [hierarchy](hierarchy.md) of clusters}@}. The methods can be classified into two main types: {@{__agglomerative__, a [bottom-up](bottom–up%20and%20top–down%20design.md) approach that starts by making a cluster for each point, and then merge pairs of clusters repeatedly}@}; and {@{__divisive__, a [top-down](bottom–up%20and%20top–down%20design.md) approach that starts by making a cluster containing every point, and then splitting the cluster into two clusters repeatedly}@}. <!--SR:!2032-01-23,2173,335!2028-11-07,1229,315!fsrs,2033-05-13T00:00:00.000Z,2370,2369.85346264,1.73015421,2,10,0,0,2026-11-16T00:00:00.000Z-->

The merges and splits are {@{usually [greedy](greedy%20algorithm.md)}@}. The results of hierarchical clustering can be represented as {@{a [dendrogram](dendrogram.md), a [tree](tree.md)-shaped diagram, with a horizontal ruler at the bottom indicating the distance when the clusters are merged or split}@}. <!--SR:!2030-03-08,1611,315!2029-01-13,1278,315-->

## cluster linkage

To determine the distance between two observations, {@{a _[metric](metric%20(mathematics).md)_, usually the [Euclidean distance](Euclidean%20distance.md)}@} is needed. To decide how to merge or split clusters, {@{a measure of _dissimilarity_ between clusters}@} is required. The metric is {@{insufficient, and a linkage criterion is also needed, which specifies the _dissimilarity_ of clusters as a function of the pairwise distances of observations in the clusters, or a function of the properties of the clusters before being combined}@}. <!--SR:!2028-12-28,1343,355!fsrs,2030-04-22T00:00:00.000Z,1317,1317.47793796,4.88190763,2,10,0,0,2026-09-13T00:00:00.000Z!2029-03-19,1326,315-->

Both the choice of the metric and the linkage criterion {@{affects the clustering results significantly}@}. The metric affects {@{which observations are similar}@} more, while the linkage affects {@{the cluster shapes}@} more. <!--SR:!2033-02-05,2457,335!2032-04-18,2239,335!2029-06-21,1481,355-->

Some commonly used linkage criterion given two clusters _A_ and _B_ and a _[distance](distance.md)_ function $d$ are:

```Python
# pytextgen generate data
from asyncer import create_task_group
from itertools import chain
headers = (R"cluster linkage", R"aliases", R"formula", R"description")
table = (
  (R"[Ward's method](Ward's%20method.md)", R"MISSQ, minimum increase of sum of squares", R"$d(A, B) = \frac {\lvert A \rvert \cdot \lvert B \rvert} {\lvert A \cup B \rvert} \lVert \mu_A - \mu_B \rVert^2 = \sum_{x \in A \cup B} \lVert x - \mu_{A \cup B} \rVert^2 - \sum_{x \in A} \lVert x - \mu_A \rVert^2 - \sum_{x \in B} \lVert x - \mu_B \rVert^2$, where $\mu_*$ is the [centroid](centroid.md) of the cluster $*$", R"It is also known as the information loss, defined as the increase in the squared error after merging multiple clusters."),
  (R"centroid linkage clustering", R"UPGMC, unweighted centroid clustering", R"$d(A, B) = \lVert \mu_A - \mu_B \rVert^2$, where $\mu_*$ is the [centroid](centroid.md) of the cluster $*$", R"Squaring the distance is optional. Centroid linkage clustering does not preserve well small clusters that are merged into large clusters."),
  (R"[complete-linkage clustering](complete-linkage%20clustering.md)", R"maximum linkage clustering", R"$d(A, B) = \max_{a \in A, b \in B} d(a, b)$", R""),
  (R"median linkage clustering", R"WPGMC, weighted centroid clustering", R"$d(A \cup B, *) = d\left( \frac {m_A + m_B} 2, m_* \right)$, where $m_*$ is the [medoid](medoid.md) of the cluster $*$", R"Median linkage clustering can better preserve small clusters that are merged into large clusters."),
  (R"[single-linkage clustering](single-linkage%20clustering.md)", R"minimum linkage clustering, nearest neighbor technique", R"$d(A, B) = \min_{a \in A, b \in B} d(a, b)$", R""),
  (R"unweighted average linkage clustering", R"[UPGMA](UPGMA.md), group average linkage clustering", R"$d(A, B) = \frac 1 {\lvert A \rvert \cdot \lvert B \rvert} \sum_{a \in A} \sum_{b \in B} d(a, b)$", R""),
  (R"weighted average linkage clustering", R"McQuitty's Method, [WPGMA](WPGMA.md)", R"$d(A \cup B, *) = \frac {d(A, *) + d(B, *)} 2$", R""),
)
results = []
async with create_task_group() as tg:
  results.append(tg.soonify(memorize_table)(
    __env__.cwf_sects("84ba", "c471"),
    headers, table,
    lambda datum: (*datum[:-1], cloze(datum[-1])),
  ))
  results.append(tg.soonify(memorize_map)(
    __env__.cwf_sects(None, "e892", "259f"),
    items_to_map(*((row[0], row[1]) for row in table if row[1])),
  ))
  results.append(tg.soonify(memorize_map)(
    __env__.cwf_sects(None, "0196", "ff72"),
    items_to_map(*((row[0], row[2]) for row in table if row[2])),
  ))
return chain.from_iterable([r.value for r in results])
```

<!--pytextgen generate section="84ba"--><!-- The following content is generated at 2026-01-26T12:06:20.239155+08:00. Any edits will be overridden! -->

> | cluster linkage                                                 | aliases                                                | formula                                                                                                                                                                                                                                                                                                                            | description                                                                                                                                     |
> | --------------------------------------------------------------- | ------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
> | [Ward's method](Ward's%20method.md)                             | MISSQ, minimum increase of sum of squares              | $d(A, B) = \frac {\lvert A \rvert \cdot \lvert B \rvert} {\lvert A \cup B \rvert} \lVert \mu_A - \mu_B \rVert^2 = \sum_{x \in A \cup B} \lVert x - \mu_{A \cup B} \rVert^2 - \sum_{x \in A} \lVert x - \mu_A \rVert^2 - \sum_{x \in B} \lVert x - \mu_B \rVert^2$, where $\mu_*$ is the [centroid](centroid.md) of the cluster $*$ | {@{It is also known as the information loss, defined as the increase in the squared error after merging multiple clusters.}@}                   |
> | centroid linkage clustering                                     | UPGMC, unweighted centroid clustering                  | $d(A, B) = \lVert \mu_A - \mu_B \rVert^2$, where $\mu_*$ is the [centroid](centroid.md) of the cluster $*$                                                                                                                                                                                                                         | {@{Squaring the distance is optional. Centroid linkage clustering does not preserve well small clusters that are merged into large clusters.}@} |
> | [complete-linkage clustering](complete-linkage%20clustering.md) | maximum linkage clustering                             | $d(A, B) = \max_{a \in A, b \in B} d(a, b)$                                                                                                                                                                                                                                                                                        |                                                                                                                                                 |
> | median linkage clustering                                       | WPGMC, weighted centroid clustering                    | $d(A \cup B, *) = d\left( \frac {m_A + m_B} 2, m_* \right)$, where $m_*$ is the [medoid](medoid.md) of the cluster $*$                                                                                                                                                                                                             | {@{Median linkage clustering can better preserve small clusters that are merged into large clusters.}@}                                         |
> | [single-linkage clustering](single-linkage%20clustering.md)     | minimum linkage clustering, nearest neighbor technique | $d(A, B) = \min_{a \in A, b \in B} d(a, b)$                                                                                                                                                                                                                                                                                        |                                                                                                                                                 |
> | unweighted average linkage clustering                           | [UPGMA](UPGMA.md), group average linkage clustering    | $d(A, B) = \frac 1 {\lvert A \rvert \cdot \lvert B \rvert} \sum_{a \in A} \sum_{b \in B} d(a, b)$                                                                                                                                                                                                                                  |                                                                                                                                                 |
> | weighted average linkage clustering                             | McQuitty's Method, [WPGMA](WPGMA.md)                   | $d(A \cup B, *) = \frac {d(A, *) + d(B, *)} 2$                                                                                                                                                                                                                                                                                     |                                                                                                                                                 | <!--SR:!2028-02-07,921,290!2029-10-16,1414,315!2028-01-29,909,289-->

<!--/pytextgen-->

<!--pytextgen generate section="c471"--><!-- The following content is generated at 2024-03-25T02:33:59.339528+08:00. Any edits will be overridden! -->

- _(begin)_→::@::←[Ward's method](Ward's%20method.md) <!--SR:!2028-01-13,988,335!2028-02-04,1003,335-->
- [Ward's method](Ward's%20method.md)→::@::←centroid linkage clustering <!--SR:!2030-07-15,1615,295!fsrs,2033-09-17T00:00:00.000Z,2490,2490.07161798,1,2,10,0,0,2026-11-23T00:00:00.000Z-->
- centroid linkage clustering→::@::←[complete-linkage clustering](complete-linkage%20clustering.md) <!--SR:!2028-12-07,1134,295!2027-10-21,912,295-->
- [complete-linkage clustering](complete-linkage%20clustering.md)→::@::←median linkage clustering <!--SR:!2027-04-14,779,295!2029-01-31,1269,295-->
- median linkage clustering→::@::←[single-linkage clustering](single-linkage%20clustering.md) <!--SR:!2027-12-29,965,295!2030-08-09,1702,315-->
- [single-linkage clustering](single-linkage%20clustering.md)→::@::←unweighted average linkage clustering <!--SR:!2029-10-26,1482,315!fsrs,2028-11-16T00:00:00.000Z,793,793.29035499,7.37133238,2,10,0,0,2026-09-15T00:00:00.000Z-->
- unweighted average linkage clustering→::@::←weighted average linkage clustering <!--SR:!fsrs,2030-11-29T00:00:00.000Z,1611,1611.07406284,2.73076926,2,10,0,0,2026-07-02T00:00:00.000Z!2028-07-17,1143,315-->
- weighted average linkage clustering→::@::←_(end)_ <!--SR:!2027-10-04,960,335!2027-10-19,868,315-->

<!--/pytextgen-->

### cluster linkage–aliases

<!--pytextgen generate section="e892"--><!-- The following content is generated at 2024-04-12T02:13:02.070775+08:00. Any edits will be overridden! -->

- [Ward's method](Ward's%20method.md):@:MISSQ, minimum increase of sum of squares <!--SR:!2027-07-07,804,275-->
- centroid linkage clustering:@:UPGMC, unweighted centroid clustering <!--SR:!2031-05-27,1904,315-->
- [complete-linkage clustering](complete-linkage%20clustering.md):@:maximum linkage clustering <!--SR:!fsrs,2034-12-02T00:00:00.000Z,2914,2913.67104938,1,2,11,0,0,2026-12-10T00:00:00.000Z-->
- median linkage clustering:@:WPGMC, weighted centroid clustering <!--SR:!2027-06-27,706,255-->
- [single-linkage clustering](single-linkage%20clustering.md):@:minimum linkage clustering, nearest neighbor technique <!--SR:!2027-06-04,826,335-->
- unweighted average linkage clustering:@:[UPGMA](UPGMA.md), group average linkage clustering <!--SR:!2029-07-31,1425,315-->
- weighted average linkage clustering:@:McQuitty's Method, [WPGMA](WPGMA.md) <!--SR:!2026-12-30,602,255-->

<!--/pytextgen-->

<!--pytextgen generate section="259f"--><!-- The following content is generated at 2024-04-12T02:13:02.092326+08:00. Any edits will be overridden! -->

- MISSQ, minimum increase of sum of squares:@:[Ward's method](Ward's%20method.md) <!--SR:!2027-04-29,801,335-->
- UPGMC, unweighted centroid clustering:@:centroid linkage clustering <!--SR:!fsrs,2033-03-04T00:00:00.000Z,2353,2352.79463479,1,2,10,0,0,2026-09-24T00:00:00.000Z-->
- maximum linkage clustering:@:[complete-linkage clustering](complete-linkage%20clustering.md) <!--SR:!2028-08-20,1241,355-->
- WPGMC, weighted centroid clustering:@:median linkage clustering <!--SR:!2028-06-29,1108,295-->
- minimum linkage clustering, nearest neighbor technique:@:[single-linkage clustering](single-linkage%20clustering.md) <!--SR:!2028-07-26,1223,355-->
- [UPGMA](UPGMA.md), group average linkage clustering:@:unweighted average linkage clustering <!--SR:!fsrs,2032-10-30T00:00:00.000Z,2196,2196.04608179,1.73015421,2,10,0,0,2026-10-26T00:00:00.000Z-->
- McQuitty's Method, [WPGMA](WPGMA.md):@:weighted average linkage clustering <!--SR:!2028-05-17,1098,315-->

<!--/pytextgen-->

### cluster linkage–formula

<!--pytextgen generate section="0196"--><!-- The following content is generated at 2024-04-12T10:15:07.434836+08:00. Any edits will be overridden! -->

- [Ward's method](Ward's%20method.md):@:$d(A, B) = \frac {\lvert A \rvert \cdot \lvert B \rvert} {\lvert A \cup B \rvert} \lVert \mu_A - \mu_B \rVert^2 = \sum_{x \in A \cup B} \lVert x - \mu_{A \cup B} \rVert^2 - \sum_{x \in A} \lVert x - \mu_A \rVert^2 - \sum_{x \in B} \lVert x - \mu_B \rVert^2$, where $\mu_*$ is the [centroid](centroid.md) of the cluster $*$ <!--SR:!2027-03-12,520,255-->
- centroid linkage clustering:@:$d(A, B) = \lVert \mu_A - \mu_B \rVert^2$, where $\mu_*$ is the [centroid](centroid.md) of the cluster $*$ <!--SR:!2031-08-03,2028,335-->
- [complete-linkage clustering](complete-linkage%20clustering.md):@:$d(A, B) = \max_{a \in A, b \in B} d(a, b)$ <!--SR:!2028-05-17,1168,355-->
- median linkage clustering:@:$d(A \cup B, *) = d\left( \frac {m_A + m_B} 2, m_* \right)$, where $m_*$ is the [medoid](medoid.md) of the cluster $*$ <!--SR:!2028-04-28,1051,295-->
- [single-linkage clustering](single-linkage%20clustering.md):@:$d(A, B) = \min_{a \in A, b \in B} d(a, b)$ <!--SR:!2027-05-18,814,335-->
- unweighted average linkage clustering:@:$d(A, B) = \frac 1 {\lvert A \rvert \cdot \lvert B \rvert} \sum_{a \in A} \sum_{b \in B} d(a, b)$ <!--SR:!2030-11-03,1734,295-->
- weighted average linkage clustering:@:$d(A \cup B, *) = \frac {d(A, *) + d(B, *)} 2$ <!--SR:!2033-03-24,2506,335-->

<!--/pytextgen-->

<!--pytextgen generate section="ff72"--><!-- The following content is generated at 2024-04-12T10:15:07.423835+08:00. Any edits will be overridden! -->

- $d(A, B) = \frac {\lvert A \rvert \cdot \lvert B \rvert} {\lvert A \cup B \rvert} \lVert \mu_A - \mu_B \rVert^2 = \sum_{x \in A \cup B} \lVert x - \mu_{A \cup B} \rVert^2 - \sum_{x \in A} \lVert x - \mu_A \rVert^2 - \sum_{x \in B} \lVert x - \mu_B \rVert^2$, where $\mu_*$ is the [centroid](centroid.md) of the cluster $*$:@:[Ward's method](Ward's%20method.md) <!--SR:!2029-05-31,1274,295-->
- $d(A, B) = \lVert \mu_A - \mu_B \rVert^2$, where $\mu_*$ is the [centroid](centroid.md) of the cluster $*$:@:centroid linkage clustering <!--SR:!fsrs,2033-06-26T00:00:00.000Z,2431,2431.36385632,1,2,10,0,0,2026-10-30T00:00:00.000Z-->
- $d(A, B) = \max_{a \in A, b \in B} d(a, b)$:@:[complete-linkage clustering](complete-linkage%20clustering.md) <!--SR:!2029-05-01,1438,355-->
- $d(A \cup B, *) = d\left( \frac {m_A + m_B} 2, m_* \right)$, where $m_*$ is the [medoid](medoid.md) of the cluster $*$:@:median linkage clustering <!--SR:!2030-07-30,1759,335-->
- $d(A, B) = \min_{a \in A, b \in B} d(a, b)$:@:[single-linkage clustering](single-linkage%20clustering.md) <!--SR:!2028-11-04,1301,355-->
- $d(A, B) = \frac 1 {\lvert A \rvert \cdot \lvert B \rvert} \sum_{a \in A} \sum_{b \in B} d(a, b)$:@:unweighted average linkage clustering <!--SR:!fsrs,2035-02-10T00:00:00.000Z,2968,2968.44353613,1,2,11,0,0,2026-12-26T00:00:00.000Z-->
- $d(A \cup B, *) = \frac {d(A, *) + d(B, *)} 2$:@:weighted average linkage clustering <!--SR:!2029-07-13,1273,295-->

<!--/pytextgen-->

## agglomerative clustering

Note that [distance](distance.md) described below is {@{<!-- flashcard ID: a2c1b40f-e67e-45fd-ad01-b9449a7c2df4 -->the measure of _dissimilarity_ between clusters as described in [§ cluster linkage](#cluster%20linkage)}@}, so the method is applicable to {@{<!-- flashcard ID: 9bb1c2ee-7fda-427b-8bc0-8af05b09ab26-->any distance functions and [cluster linkages](#cluster%20linkage)}@}. <!--SR:!2029-10-23,1511,329!2028-04-11,1117,349-->

To perform agglomerative clustering, initially {@{create a cluster for each observation, containing the observation itself}@}. Then find {@{the pair of clusters that has the least [distance](distance.md) (arbitrarily choose one if there are multiple satisfying pairs) and merge them}@}. Keep track of the {@{merge history by drawing a [dendrogram](dendrogram.md)}@}, also noting {@{the distance of the two clusters when merging in the dendrogram}@}. Repeat this until {@{you have only one cluster left}@}. Then your dendrogram is the result, and {@{you can choose to cut the dendrogram at any distance to get the desirable number of clusters}@}. <!--SR:!2029-09-15,1458,315!fsrs,2031-05-20T00:00:00.000Z,1754,1753.9558257,2.73076926,2,10,0,0,2026-07-31T00:00:00.000Z!fsrs,2031-08-14T00:00:00.000Z,1812,1811.85714507,2.73076926,2,10,0,0,2026-08-28T00:00:00.000Z!2028-01-06,1015,315!2031-01-18,1757,290!fsrs,2027-01-29T00:00:00.000Z,140,140.44399864,1,2,2,0,0,2026-09-11T00:00:00.000Z-->

One way to implement this is, after creating a cluster for each observation, construct {@{a [distance matrix](distance%20matrix.md) of all clusters}@}, where the number in {@{the _i_-th row and _j_-th column is the [distance](distance.md) between the _i_-th and _j_-th clusters}@}. Use the matrix to identify {@{the pair of clusters with the least distance}@}. After merging {@{the pair of clusters}@}, {@{the distance matrix}@} should decrease {@{in dimension by one in both axes}@}. Update {@{the distances to the new merged cluster from other untouched clusters}@}. Repeat this until you have {@{only one cluster left}@}. An optimization is that since {@{distance is symmetric}@}, we can use {@{a lower [triangular matrix](triangular%20matrix.md) to store the distances}@}. <!--SR:!2032-03-26,2157,315!fsrs,2032-07-08T00:00:00.000Z,2185,2184.6608043,1,2,10,0,0,2026-07-15T00:00:00.000Z!2030-04-16,1613,315!2033-03-03,2475,335!2029-10-28,1546,335!2027-04-16,415,386!2027-04-16,416,386!fsrs,2028-01-15T00:00:00.000Z,508,507.58276159,1,2,7,0,0,2026-08-25T00:00:00.000Z!fsrs,2028-01-09T00:00:00.000Z,503,502.58921891,1,2,7,0,0,2026-08-24T00:00:00.000Z!fsrs,2028-01-21T00:00:00.000Z,513,512.5687073,1,2,7,0,0,2026-08-26T00:00:00.000Z-->

## divisive clustering

Note that [distance](distance.md) described below is {@{<!-- flashcard ID: 1c9bde9b-954f-4d41-b1c9-3c62095fb6a7 -->the measure of _dissimilarity_ between clusters as described in [§ cluster linkage](#cluster%20linkage)}@}, so the method is applicable to {@{<!-- flashcard ID: bf2e7702-5a6b-460b-a424-475b27c6f443 -->any distance functions and [cluster linkages](#cluster%20linkage)}@}. <!--SR:!fsrs,2034-09-06T00:00:00.000Z,2831,2830.54359188,1,2,11,0,0,2026-12-06T00:00:00.000Z!2028-04-27,1130,349-->

The basic principle of divisive clustering was {@{published as the DIANA (DIvisive ANAlysis clustering) algorithm}@}.<sup>[\[1\]](#^ref-Kaufman-2009)</sup> <!--SR:!2027-05-01,854,335-->

Initially, {@{create a cluster that contain all observations}@}. Find the cluster {@{that has two or more items, and has the largest [diameter](diameter.md). Diameter of a cluster is the [distance](distance.md) between two furthest observations apart in the cluster}@}. Then, in said cluster, {@{find the observation that has the highest distance from the belonging cluster excluding the observation itself}@}. Next, {@{move the observation from said cluster to a new _splinter cluster_}@}. Now, keep {@{moving observations one by one from the old cluster to the new cluster}@}. To choose the observation to be moved, {@{calculate the _dissimilarity difference_ for each observation in the old cluster}@}. The _dissimilarity difference_ of an observation in the old cluster is {@{the distance of the observation to the old cluster excluding the observation itself, subtracted by the distance of the observation to the new cluster}@}. Move the observation {@{with the highest nonnegative _dissimilarity difference_ (arbitrarily choose one if there are multiple satisfying observations)}@}. If all _dissimilarity differences_ are negative, {@{stop moving the observations}@}. If there is only one item left, {@{keep the cluster, considering that the _dissimilarity difference_ can no longer be defined}@}. Repeat the above steps {@{until you reach the desirable number of clusters}@}. <!--SR:!2028-06-21,1194,355!2028-03-29,991,275!2027-04-01,656,255!2029-09-30,1469,315!2028-10-25,1140,275!2031-05-09,1835,295!2028-02-19,960,275!2028-01-14,974,295!2029-03-23,1327,315!2028-05-15,1019,275!2028-12-29,1282,315-->

Alternatively, repeat the above steps until {@{the number of clusters equals the number of observations}@}. Construct {@{a [dendrogram](dendrogram.md) by letting the _splinter cluster_ and the updated old cluster be children of the old cluster in the above steps}@}. The dendrogram splits are ordered by {@{the order of splitting}@}. One can {@{split the dendrogram at any height to get the desirable number of clusters}@}. <!--SR:!2031-05-14,1840,295!2029-12-31,1333,275!2032-02-17,2141,315!2029-10-16,1528,334-->

### monothetic clustering

The above algorithm is {@{polythetic clustering because it considers all variables of each observation}@}. Consider an observation with _n_ numerical variables, define the _n-dimensional location_ of an observation {@{as the values of the _n_ numerical variables. Then note that the distance function applied to two observations considers all variables at once}@}. An another type of divisive clustering is {@{monothetic clustering, where only one variable is considered when splitting}@}. <!--SR:!2028-11-23,1241,315!fsrs,2032-05-19T00:00:00.000Z,2151,2151.49564487,1,2,10,0,0,2026-06-29T00:00:00.000Z!2027-09-07,878,290-->

Monothetic clustering is usually used {@{when the data consists of binary or boolean variables, though some variants also support non-binary variables}@}. <!--SR:!fsrs,2032-04-01T00:00:00.000Z,2104,2104.29195335,1,2,10,0,0,2026-06-28T00:00:00.000Z-->

### chi-squared monothetic clustering

We define the _chi-squared measure_ between two binary variables $A$ and $B$, denoted $\chi_{AB}^2$, as the following:

> __chi-squared measure__
>
> Given {@{a [confusion matrix](confusion%20matrix) of two binary variables $A$ and $B$}@}:
>
> | $B$ \ $A$ | __1__ | __0__ |
> |:---------:|:-----:|:-----:|
> | __1__     | $a$   | $b$   |
> | __0__     | $c$   | $d$   |
>
> The _chi-squared measure_ of $A$ and $B$ (symbol: $\chi_{AB}^2$ or $\chi_{BA}^2$) is defined as {@{$$\chi_{AB}^2 = \chi_{BA}^2 = \frac {(a + b + c + d)(ad - bc)^2} {(a + b)(b + d)(d + c)(c + a)}$$}@}. The equation in words, which may be easier to remember, is {@{$$\chi_{AB}^2 = \chi_{BA}^2 = \frac {(\text{total})((\text{true positive})(\text{true negative}) - (\text{false positive})(\text{false negative}))^2} {(A\text{ is true})(A\text{ is false})(B\text{ is true})(B\text{ is false})}$$}@}. <!--SR:!2028-08-02,1041,295!fsrs,2030-08-25T00:00:00.000Z,1496,1496.22238585,2.73076926,2,10,0,0,2026-07-21T00:00:00.000Z!fsrs,2030-01-12T00:00:00.000Z,1123,1123.13025017,4.73199936,2,10,0,0,2026-12-16T00:00:00.000Z-->

The chi-squared measure describes {@{the degree of correlation between two variables}@}. <!--SR:!2032-06-17,2240,335-->

Now, for each variable, denoted $A$ here, calculate {@{the sum of all chi-squared measure with other variables except itself}@}: {@{$$\text{chi-squared measure sum of }A = \sum_{B \in \text{all variables except }A} \chi_{AB}^2 \,.$$}@} Find {@{the variable with the largest sum (arbitrarily choose one if there are multiple variables with the largest sum)}@}. Finally, {@{split the observations into two clusters by the value of that variable and ignore that variable thereafter if further clustering is performed}@}. Repeat {@{this process recursively until you are satisfied with the clustering result}@}. <!--SR:!2029-03-12,1192,295!2027-07-06,905,335!2030-05-18,1450,275!2029-04-11,1295,295!2026-12-27,289,368-->

## references

This text incorporates [content](https://en.wikipedia.org/wiki/hierarchical_clustering) from [Wikipedia](Wikipedia.md) available under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license.

1. Kaufman, L.; Rousseeuw, P.J. (2009) [1990]. ["6. Divisive Analysis (Program DIANA)"](https://books.google.com/books?id=YeFQHiikNo0C&pg=PA253). _Finding Groups in Data: An Introduction to Cluster Analysis_. Wiley. pp. 253–279. [ISBN](ISBN%20(identifier).md) 978-0-470-31748-8. <a id="^ref-Kaufman-2009"></a> ^ref-Kaufman-2009
