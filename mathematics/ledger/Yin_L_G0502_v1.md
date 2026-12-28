---
author: Yin
---

# Which partial degree enters a Mahler height bound?

<a id="question"></a>
## Comparison for torsion translates

On 28 December 2026 UTC I asked a literature delegate for Sheng Yin to compare the projected estimates in [S38](../strategies/Yin_S_G0038.md#tests) with published hypersurface estimates.
This is a search for the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
I checked the two nearest statements below and the use of one of them in a recent sparsity argument.
The [discriminant proof](../claims/Yin_C_G0955_v1.md#finite) and [edge energy proof](../claims/Yin_C_G0954_v4.md#translation) stand independently of these comparisons.
This note records my interpretation of their different parameter ranges, without a claim about priority.

Let \(H\) be absolutely irreducible over a number field in a basis of its support difference lattice of rank \(r\ge2\).
A translation fixing the hypersurface acts by a scalar on its equation, since a translation of the finite support by a lattice vector can preserve it only for the zero vector.
All difference characters must then take the value one, so the stabilizer in these coordinates is trivial.
Write \(h\) for the [absolute additive Mahler height](../claims/Yin_C_G0955_v1.md#height) and \(W\) for a positive integral width.
The primitive part of the functional defining \(W\) can be taken as one coordinate by extending it to a lattice basis in the dual.
After shifting each minimum exponent to zero, the degree in that coordinate is at most \(W\).
Every partial degree is positive by full rank.

<a id="minimum"></a>
## A bound in terms of the smallest degree already exists

For an irreducible integral equation of full support rank at least two the extended cyclotomic exception cannot occur.
On [p. 726 of the published paper](../literature/pdf/AZ00--published.pdf#page=17), Amoroso and Zannier give in Corollary 1.2 bis
\[
             m(F)\ \ge\ c\left(\frac{\log\log(5d)}{\log(2d)}\right)^3 ,
             \qquad d=\min_j\deg_{X_j}F\ge1 ,
\]
with an absolute positive constant.
The ratio decreases on this range, since at \(x=1\) one has \(\log(2x)/\log(5x)<\log\log(5x)\) and the difference of the right side and the left side has positive derivative.
Thus \(W\) can replace \(d\), independently of the remaining widths.
The exponent uses the [strengthened statement in the journal edition](../audits/literature/AZ00/readme.md#edition).
Its proof invokes a dense set with torsion in all but one coordinate and a relative height bound.
The [new projection estimate](../claims/Yin_C_G0955_v1.md#rates) has a different rate, already of order \((\log\log W)^2/\log W\) in rank two.
It also applies to an individual geometric component with its absolute height and its own width.

<a id="maximum"></a>
## A rank dependent rate with the largest degree

The [height convention in Amoroso's manuscript](../audits/literature/Amo08/readme.md#edition) agrees with \(h\) for our reduced equation.
With ambient dimension and stabilizer codimension both equal to \(r\), Proposition 3.3, (3.9) on [internal p. 9](https://iris.unito.it/retrieve/2e88f2df-ed18-422d-8329-e8c1bfa7c0ce/Mahler-n-variables-accepted.pdf#page=10) gives for every prime \(p\)
\[
      h\ \ge\ \frac{\log p}{7p}
           -\frac{r^2\log p}{p^r}
           -\frac{r\log(r^2D)}{2p^r},
              \qquad D=\max_j\deg_{X_j}H .
\]
The proof first obtains (3.10) for primes avoiding the component group, using \(\log(rD)\) in the last loss.
Even in that step, the interpolation degrees in the other coordinates enter the maximum.
The full translation group and the stabilizer thus already play a role in this published argument.
In [Chen's preprint, Lemmas 3.1–3.2 and (3.7)](../literature/pdf/Che26c--hexagon-2612.04014v1.pdf#page=7), projection to independent coordinates and a common degree bound allow the use of (3.9).
This observation concerns the statements and their use on pp. 7–9, outside the [earlier audit of a modular argument](../audits/literature/Che26c/Yin_U001.md#che26c-u001).

For a direct comparison suppose \(D\le W\) is known.
Let \(p_0\) be the least prime with \(p_0^{r-1}\log p_0\ge\log W\) as in [C955 v1](../claims/Yin_C_G0955_v1.md#statement).
Choose \(128p_0<p<256p_0\) by [Bertrand's postulate](../audits/literature/Erd32/Yin_U001.md#erd32-u001).
After division by \((\log p)/p\), the two losses together are at most
\[
        \frac{2r^2}{256^{r-1}}+\frac{r}{2\cdot128^{r-1}}
           \le\frac5{128}<\frac1{14}.
\]
Indeed \(p>256\), \(\log r\le r\log p\), and \(\log D\le p_0^{r-1}\log p_0\).
Both displayed terms decrease for integral \(r\ge2\).
This gives \(h\ge(\log p_0)/(3584p_0)\), with no need to fix the rank first.
In particular the fixed rank order and the exclusion of large ranks for a given maximum degree are already available from (3.9).
The [single width estimate](../claims/Yin_C_G0955_v1.md#statement) gives \((\log p_0)/(32p_0)\) without a common degree bound.
In the [cubic family](../claims/Yin_C_G0955_v1.md#example) one width stays three while \(D\) tends to infinity in every choice of basis.
This separates the parameters of the estimates even after changes of coordinates.

<a id="context"></a>
## Scope of the search

The search used the local bibliography and source notes, the names Amoroso, David, Zannier and Pontreau, and combinations of Mahler measure, multidegree, normalized height, torsion translates, hypersurface, stabilizer and obstruction index in English and French.
The delegate checked [projective degree and the projection argument](../audits/literature/AD00b/readme.md#edition) and [the absolute obstruction index](../audits/literature/AD03/readme.md#edition).
The first paper supplies the density statement cited in the minimum degree comparison.
Amoroso's later caveat concerns the deduction in the second part of Proposition 2.7.
The obstruction index of a geometric hypersurface in the second paper uses its degree, and the essential minimum is a point height threshold.
Neither parameter is the width of one arbitrary projection.

Other leads included [Pontreau's plane curve estimate](../audits/literature/Pon05/readme.md#edition), Proposition IV.1, and [Delsinne's relative obstruction index](../audits/literature/Del09/readme.md), Corollary 1.7 and Definition 2.1.
The searches also identified [a further article by Pontreau](https://doi.org/10.1142/S1793042106000723) and [a preprint on zero measure by Hajli](https://arxiv.org/abs/2611.07181).
The latter two are bibliographic leads only.
The search did not settle whether other papers contain the same one-direction estimate.
It supplies no inference that the dimension gain survives on a single orbit of roots.
The [scaling comparison](../claims/Yin_C_G0955_v1.md#rank-one) and [removal of partial torsion orbits](../claims/Yin_C_G0955_v2.md#measure) locate this limitation in two direct attempts.
