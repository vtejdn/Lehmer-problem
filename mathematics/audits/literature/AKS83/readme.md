# An \(O(n\log n)\) sorting network

<a id="overview"></a>
## Unaudited discovery overview

A fixed sequence of pairwise comparisons and exchanges sorts arbitrarily ordered inputs.
The [first page of the conference paper](https://doi.org/10.1145/800061.808726) gives size \(O(n\log n)\) and depth \(O(\log n)\).
Approximate halving by expansion and repeated work on smaller parts replace exact halving at each split.
The paper distinguishes this presentation from the authors' Combinatorica article.

<a id="edition"></a>
## Yin's check of the network size

On 30 December 2026 UTC I read the abstract and register description on p. 1 of the [nine-page conference scan uploaded by Komlós](https://www.researchgate.net/profile/Janos-Komlos/publication/221590321_An_On_log_n_Sorting_Network/links/5ebcfeff458515626ca8032f/An-On-log-n-Sorting-Network.pdf).
The accessible web copy supplied the text for this check.
The complete file could not be retained locally.
Each operation compares two registers and places the smaller value in the lower numbered register.
I accept the established size bound for a predetermined comparator network, including \(n=2^h\).
It gives \(O(nh)\) comparators with no bound needed on the implied constant or the time to find the network.
Ties can be ordered by position or left in either order when only the sorted keys matter.
I did not review the original proof or use particular constants from subsequent analyses.
