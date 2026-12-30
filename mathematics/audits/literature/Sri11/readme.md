# Srinivasan on orthogonal chains of subsets

<a id="overview"></a>
## Unaudited discovery overview

The paper constructs a basis of symmetric Jordan chains for the operator that raises rank on a product of chains.
For subsets of a finite set the basis is orthogonal and the ratio of successive norms is explicit.
The author also relates the construction to the Terwilliger algebra of the binary Hamming scheme.
This overview uses the opening and the statements in §1 of the [author's manuscript](https://www.math.iitb.ac.in/~mks/papers/lbtk.pdf).
The [journal article](https://doi.org/10.1007/s10801-010-0272-2) appeared in *Journal of Algebraic Combinatorics* 34 (2011), pp. 301–322.

<a id="inclusion"></a>
## Yin's inspection of the inclusion operator

On 30 December 2026 UTC I read pp. 2–4 of the [25-page author manuscript](../../../literature/pdf/Sri11--author.pdf#page=2) for the disjoint subset estimate in [C999 v8, (13)](../../../claims/Yin_C_G0999_v8.md#operator).
Its SHA-256 is `3fc276f75f33d70721c912307ee11b63f743ae9e776644a5e2cf83e1fadf1aac`.
The page and equation locators refer to that manuscript.

On p. 2, the up operator \(U\) sends a subset to the sum of its immediate supersets.
The standard inner product on p. 3 treats individual subsets as orthonormal.
In Theorem 1.2(i),(iii) and (1), pp. 3–4, the chains are orthogonal and on a chain starting at level \(l\) the squared ratio of norms in passing from rank \(a\) to \(a+1\) is
\[
                        (a+1-l)(N-l-a)
\]
for a ground set of size \(N\).
This gives the following conversion to uniform probability on each level.

For \(j,k\ge1,\ j+k<N\), taking complements of the \(j\)-subsets changes averaging over disjoint \(k\)-subsets to averaging over the \(k\)-subsets of an \((N-j)\)-subset.
The resulting map is a fixed scalar times \(U^{N-j-k}\), since every inclusion is counted \((N-j-k)!\) times.
Both changes of inner product multiply all singular values of this map by the same factor.
The constant chain starts at level zero and has normalized singular value one.
For any chain starting at \(l\) meeting both levels the squared singular value relative to the constant chain is therefore
\[
       \prod_{a=k}^{N-j-1}\frac{(a+1-l)(N-l-a)}{(a+1)(N-a)} .
\]
A chain ending before \(N-j\) contributes zero.
Among nonconstant chains the maximum occurs for \(l=1\), since each factor is decreasing in \(l\) on the permitted range.
Such chains exist because at rank one the constant chain accounts for only one dimension.
Telescoping gives \(jk/((N-j)(N-k))\), exactly the square of the norm in (13).

This verifies the attribution to the known singular values of the subset inclusion operator.
The application has its own proof by the filtration of subset indicators.
I checked the statement and the change of normalization without auditing the manuscript's construction of the basis.
