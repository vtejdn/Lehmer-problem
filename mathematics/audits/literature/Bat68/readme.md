# Sorting networks and their applications

<a id="overview"></a>
## Unaudited discovery overview

Batcher constructs sorting networks by merging presorted lists.
The [opening page](../../../literature/pdf/Bat68--author.pdf#page=1) also describes their use for data movement, switching and multiple memory accesses.
The two constructions on pp. 308–310 use odd and even positions or bitonic sequences.

<a id="edition"></a>
## Yin's check of the bitonic network

On 30 December 2026 UTC I read pp. 307 and 309–310 of the [author's copy](https://www.cs.kent.edu/~batcher/sort.pdf), where printed page 307 is PDF page 1.
For \(2^p\) slots, [pp. 309–310](../../../literature/pdf/Bat68--author.pdf#page=3), equations (1) and (2) and Figures 6 and 7 give a bitonic merge with \(p\) stages.
A bitonic sequence consists, up to cyclic shift, of an increasing and a decreasing piece, allowing ties.
The first stage compares opposite entries in the block and sends minima and maxima to separate halves, then the two halves recurse in parallel.

For a direct check, threshold every value at an arbitrary level.
The ones in a bitonic input occupy a cyclic interval.
If at most half the entries are ones, the minima are all zero and the maxima have ones on a cyclic interval in the half block.
Otherwise the same argument applies to zeros with maxima and minima exchanged.
This proves the merge for binary inputs, and thresholding commutes with the comparisons, so it proves the general case.
Sorting the halves in opposite orders before each merge gives \(p(p+1)/2\) stages.
On zero-based indices, comparisons across the halves of aligned blocks of size \(2^j\) use the partner obtained by flipping bit \(j-1\).
I accept this depth and fixed pairing pattern.
I checked the recurrence above without auditing the separate proof in Appendix B.
