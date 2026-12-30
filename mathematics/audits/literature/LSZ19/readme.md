# From DNF Compression to Sunflower Theorems via Regularity

<a id="overview"></a>
## Unaudited discovery overview

Shachar Lovett, Noam Solomon and Jiapeng Zhang relate bounds for DNF compression to bounds in the sunflower conjecture.
The [abstract](../../../literature/pdf/LSZ19--proceedings.pdf#page=1) identifies regularity of set systems as part of the argument.

<a id="rows"></a>
## Yin's check of the intersecting family

I consulted the [CCC 2019 proceedings version](https://doi.org/10.4230/LIPIcs.CCC.2019.5).
In [Claim 32 on pages 5:10–5:11, PDF pages 10–11](../../../literature/pdf/LSZ19--proceedings.pdf#page=10), take \(m\) disjoint rows of size \(t\), with \(w=m+t-1\) and \(t\le w/2\).
A member takes one whole row and a single point in each other row.
Thus every two members meet.
The authors use the uniform distribution on the family and state the containment bound \(\Pr(T\subset S)\le\kappa^{-|T|}\) with \(\kappa=\min(t/2,m^{1/t})\).
A suitable choice of \(t\) gives regularity of order \(\log w/\log\log w\).
I checked the construction and the stated estimate for attribution.
I did not audit the rest of the proof or investigate priority.
