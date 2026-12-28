---
author: Yin
---

# Small separations in a regular matroid

<a id="decomposition"></a>
## Consequence of the proof of Theorem (14.3)

I use [Seymour's published edition](readme.md#edition) for the following consequence.
Take a finite regular matroid \(M\) of rank \(r\).
Here *regular* means binary with neither the Fano matroid nor its dual as a minor, as on [printed p. 306](../../../literature/pdf/Sey80--published.pdf#page=2).
Suppose \(M\) is neither graphic nor cographic and is not isomorphic to \(R_{10}\).
Then its ground set admits a partition into \(X,Y\) for which
\[
        \lambda=r(X)+r(Y)-r\ \in\{0,1,2\},\qquad
                   \min(|X|,|Y|)\ge 2^\lambda .
\]
For a matrix representation, \(\lambda\) is the dimension of the intersection of the two column spans.

On [p. 308](../../../literature/pdf/Sey80--published.pdf#page=4) a separation of order \(k\) requires at least \(k\) elements on each side and \(\lambda\le k-1\).
Thus the conclusion follows at once if there is a separation of order one or two.
Otherwise \(M\) is three-connected.
By [(14.2), p. 353](../../../literature/pdf/Sey80--published.pdf#page=49), \(M\) has an \(R_{10}\) or \(R_{12}\) minor.
The [splitter definition, p. 325](../../../literature/pdf/Sey80--published.pdf#page=21), and [(7.4), p. 328](../../../literature/pdf/Sey80--published.pdf#page=24), exclude the first case since \(M\) itself is not \(R_{10}\).
The representation in Figure 1 on p. 328 has ten columns.
In the other case [(9.2), p. 337](../../../literature/pdf/Sey80--published.pdf#page=33), gives an exact separation of order three with at least four elements on each side.
This is the case distinction in the [opening proof of (14.3), p. 354](../../../literature/pdf/Sey80--published.pdf#page=50).
We need no converse or assertion about the individual summands.

I checked the definitions, dimensions, side sizes and this deduction from the published statements on 28 December 2026 UTC.
The search for corrections to this use did not identify one.
I accept (7.4), (9.2) and (14.2) at statement depth.
I have not rechecked the splitter proof, the graph arguments or the case checks in the appendix.
