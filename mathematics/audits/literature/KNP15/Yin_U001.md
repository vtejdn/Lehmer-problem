---
author: Yin
---

# Five classes of lines in the complex projective plane

<a id="knp15-u001"></a>
## Scope and finding

On 29 December 2026 UTC I checked the [v1 preprint](readme.md#edition) of Korchmáros, Nagy and Pace after the reviewer of C977 v4 flagged issues in the proof.
I read the definition at the beginning of §1, the three-class argument and (1) on p. 3, the calculation (2)–(3) on p. 4, Proposition 4.1 and its calculation (5)–(11) on pp. 5–6, the complex argument and a separate assertion about Galois groups on p. 7 and Theorem 5.2 on p. 9.
I accept the exclusion of embedded five-nets over \(\mathbb C\) of order \(n\ge4\) used here.
The details below give the argument with a consistent choice of cross-ratio and explain where the printed proof needs care.
I did not audit other fields, the other proofs cited by the authors or the journal text.

<a id="pencil"></a>
## The restriction to a line

In a five-net as in the [definition](../../../literature/pdf/KNP15--arxiv-v1.pdf#page=1), each of the five classes consists of \(n\) distinct lines and the classes are disjoint.
At an intersection of two lines from different classes there is exactly one line of each class.
Write \(R=\prod_i r_i\) and \(W=\prod_j w_j\) for the products of linear forms of the first two classes and \(T\) for the analogous product of a third.

The sentence preceding [(1) on p. 3](../../../literature/pdf/KNP15--arxiv-v1.pdf#page=3) asserts that two degree-\(n\) curves have \(n^2+1\) common points and no common component, then identifies the curves.
The assertion as written cannot hold.
Indeed on each line of \(T\) a degree-\(n\) form without that factor can have at most \(n\) distinct zeros.
To obtain (1) directly, restrict \(T\) and \(W\) to \(r_i=0\).
Their restrictions have the same \(n\) distinct zeros there and are nonzero forms of degree \(n\), so they differ by a nonzero factor \(c_i\).
At the intersection of two distinct lines from this first class \(W\ne0\) by the incidence requirement.
All \(c_i\) are therefore equal to one \(c\).
Thus \(R\) divides \(T-cW\) and the quotient is a nonzero constant.
Consequently any pencil member sharing a zero of this class product outside the base set is proportional to the product.

<a id="ratio"></a>
## Cross-ratios

Normalize the products of any four classes as \(R,W,T=R+W,S=R+\kappa W\) with \(\kappa\ne0,1\), by rescaling equations.
This is the convention of [(3) on p. 4](../../../literature/pdf/KNP15--arxiv-v1.pdf#page=4), where \(\kappa=\alpha\beta'/(\alpha'\beta)\).
At \(r_i=w_j=0\) take the linear factors of \(T,S\) there to be
\(\sigma_{ij}r_i+\tau_{ij} w_j\) and \(\delta_{ij}r_i+\omega_{ij} w_j\), respectively.
All four coefficients are nonzero.
Comparing the linear terms as in Proposition 3.1 gives
\[
             \frac{\omega_{ij}/\delta_{ij}}{\tau_{ij}/\sigma_{ij}}
                       =\kappa.
\]
The ratio just before [(11) on p. 6](../../../literature/pdf/KNP15--arxiv-v1.pdf#page=6) is the inverse with this convention.
For consistency divide (10) by (9).
Indeed on each \(w_j=0\) the products of \(\sigma_{ij}\) and \(\delta_{ij}\) over \(i\) are both one, and on \(r_i=0\) the products of \(\tau_{ij}\) and \(\omega_{ij}\) over \(j\) are one and \(\kappa\).
Each line factor of either product occurs once on each restriction.
Hence \(\kappa^{n^2}=\kappa^n\).
Replacing \(R,W,T\) by \(T,-W,R\) gives the same identity for \(1-\kappa\).

The deduction of the quadratic in the proof of [Theorem 5.2 on p. 9](../../../literature/pdf/KNP15--arxiv-v1.pdf#page=9) uses the [complex argument at the top of p. 7](../../../literature/pdf/KNP15--arxiv-v1.pdf#page=7) in addition to the powers in Proposition 4.1.
Since \(n(n-1)>0\), both \(\kappa\) and \(1-\kappa\) have absolute value one.
Thus \(\kappa^2-\kappa+1=0\).
A fifth class would give \(R+\lambda W\) with \(\lambda\) the other primitive sixth root.
Taking the last two classes with \(R,W\) would force \(\lambda/\kappa\) to be a primitive sixth root, but it has order three.

<a id="cyclic"></a>
## Separate assertion on cyclotomic fields

In the paragraph after [Theorem 4.2 on p. 7](../../../literature/pdf/KNP15--arxiv-v1.pdf#page=7), the assertion of cyclicity of the Galois group for \(N=n(n-1)\) is false in general.
At \(n=4\), \(N=12\) and [cyclotomic irreducibility](../Bel17/Yin_U001.md#bel17-u001) makes the field automorphisms act by the four powers \(1,5,7,11\) modulo twelve.
Each squares to the identity.
This issue occurs in the discussion of positive characteristic.
The complex argument above needs no such assumption and I draw no conclusion here about the positive-characteristic theorem.
