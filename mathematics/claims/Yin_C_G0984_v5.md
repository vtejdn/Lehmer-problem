---
author: Yin
---

# All cyclotomic norm inequalities for every monomial on one rational orbit

<a id="statement"></a>
## Polynomial, signed group and simultaneous lower bounds

On 29 December 2026 UTC I investigated [the real norm tests on one orbit](../strategies/Yin_S_G0060.md#tests) for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [single-prime construction for one and two coordinates](Yin_C_G0910_v15.md#statement) achieves integral initial data and a polynomial bound on the denominator.
Here I allow a larger denominator and impose the tests simultaneously for monomials in unboundedly many distinct conjugates.
I also impose the full signed group and retain clusters at the angular scale of the [example with averaged inequalities](Yin_C_G0983_v3.md#statement).

Fix a prime \(p\), \(0<s<1\) and \(B\ge1\).
Use the arbitrarily large degrees \(d=2b=2nl+2\) of [the clustered list](Yin_C_G0984_v3.md#statement), so \(l=2^h\asymp\log n\).
For all sufficiently large \(n\) there is a monic reciprocal \(P\in\mathbb Z[1/p][z]\) irreducible over \(\mathbb Q\) of degree \(d\).
Its roots are the inverse pairs with representatives
\[
            x_0=\exp\sigma,\quad |\sigma-s|<1/d,
       \qquad |x_j|=1\quad(1\le j<b).
\]
Its Galois group acts by all permutations of the pairs and all independent inversions.
No nontrivial monomial in the representatives is torsion.
Each positive power of \(x_0\) has degree \(d\).
The \(nl\) circle representatives have a partition into \(n\) sets of \(l\) points, one set for each of the consecutive cells of [the list](Yin_C_G0984_v3.md#statement).
Each point lies within \(1/n\) in turns of its cell and each set can be covered by \(O(2^j)\) arcs of length \(O(3^{-j}/n)\) for \(0\le j\le h\), with absolute constants.

Use [the homogeneous and ordinary cyclotomic polynomials](Yin_C_G0975_v2.md#integer).
For \(a\in\mathbb Z^b\setminus\{0\}\) put \(Y=\prod_{i=0}^{b-1}x_i^{a_i}\).
For **every** such \(a\) and every \(m\ge1\),
\[
 \frac{\log|N_{\mathbb Q(Y)/\mathbb Q}\Phi_m(Y)|}{[\mathbb Q(Y):\mathbb Q]}
            \ge \tfrac18 H,\qquad
                   H=\frac{\sigma\varphi(m)}d\sum_i |a_i|.                           \tag{1}
\]
The left side is \((1+o(1))H\) uniformly if at least three entries of \(a\) are nonzero or \(m\|a\|_\infty>d^{40}\).
Using all the roots as generators just amounts to subtracting the two exponents on each pair.

In fact, with the [complete power products](Yin_C_G0910_v14.md#products) one has simultaneously
\[
 \begin{split}
 R_m(P)&=\log|\operatorname{Res}(P,\Phi_m)|\ge B+\tfrac s4\varphi(m),\\
 L_{u,v}(m;P)&=\frac1d\sum_{P(x)=P(y)=0}^{*}\log|\Phi_m(x^u,y^v)|\\
             &\ge B+\log(2Mm)+\tfrac s4 M\varphi(m),
        \qquad M=\max(u,v),\quad u,v,m\ge1 .
 \end{split}                                                                       \tag{2}
\]
The star removes \(x=y\) only for \(u=v,\ m=1\), and the second lower bound even holds if we sum only over roots from distinct inverse pairs.
For \(m=1\) these include the discriminants of all powers and the resultants between different powers, with room for the [prime power lower bounds](Yin_C_G0147_v225.md#proof).

The logarithmic measure \(\sigma\) of this monic rational polynomial can thus tend to zero by choosing \(s\) tending to zero and taking degrees sufficiently large at each step.
Its least common denominator is \(p^J\) with \(J=\lceil d^9\rceil\).
The primitive integer polynomial has [total logarithmic measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(J\log p+\sigma\).
The norm inequalities are real lower bounds and do not imply that these norms are integers.

<a id="approximation"></a>
## Rational approximation with local specifications

Take the [deterministic list](Yin_C_G0984_v3.md#statement) for \(s,B+1\), writing \(x_j^*\) for its representatives.
Use the [trace variable method](Yin_C_G0910_v15.md#mesh).
Form the monic real polynomial \(F_0\) with the \(b\) roots \(t_i^*=x_i^*+(x_i^*)^{-1}\).
They are distinct.
For large \(d\) they are separated from one another and from \(\pm2\) by at least \(d^{-60}\).
Indeed for circle positions (1) of the list bounds the distances involving quotients and products, including squares.
Use
\[
            x+x^{-1}-y-y^{-1}=(x-y)(1-1/(xy))
\]
and the same formula with \(y=\pm1\), or \(|x+x^{-1}\mp2|=|x\mp1|^2\) on the circle.
The real exterior pair gives \(2\cosh s>2\) at fixed positive distance.

Choose four distinct primes \(q>4b\), different from \(p\) and \(O(b)\), by [the prime interval estimate](Yin_C_G0219_v9.md#selection).
At three of them prescribe monic squarefree reductions of degree \(b\) avoiding \(\pm2\) with these lists of irreducible degrees
\[
                  (b),\qquad (b-1,1),\qquad (2,1,\ldots,1).
\]
For existence at degree \(k\ge2\), the \(q^k\) distinct roots of \(X^{q^k}-X\) in an algebraic closure form a field by the power identities.
Fewer than \(q^k\) are fixed by any of the first \(k-1\) positive powers of Frobenius, by summing \(q^i\) for \(1\le i<k\).
An orbit of length \(k\) gives the required irreducible since its orbit polynomial has coefficients fixed by Frobenius and each polynomial over the base field vanishing at one member vanishes at all.
At the fourth prime prescribe \(b\) distinct linear roots \(t\), exactly one with \(t^2-4\) a nonsquare and the rest with nonzero square discriminant.
There are \((q-3)/2\) of the latter from the pairs \(x,1/x\) in the multiplicative group excluding \(\pm1\), leaving \((q-1)/2\) of the former.

Find a monic \(F\) of degree \(b\) in \(\mathbb Z[1/p][T]\) with just these reductions by rounding each coefficient below the leading one of \(p^J F_0\) in the required residue class of the integer numerator.
Also prescribe residue one modulo \(p\) for the constant numerator.
The Chinese remainder theorem permits error \(O_p(b^4)\) before division by \(p^J\).
Set
\[
                        P(z)=z^b F(z+z^{-1}).
\]
Its least common denominator is \(p^J\) since the leading term of the nonzero reduction of \(p^JF\) modulo \(p\) contributes a unique highest power in \(p^J P\).

At distance \(\exp(-d^7)\) on either side of each trace root, \(|F_0|\ge\exp(-d^7)(d^{-61})^{b-1}\).
This exceeds the rounding error \(O_p(b^5 5^b p^{-J})\) there, since all traces have absolute value below four.
The opposite signs at the two ends of each interval thus give exactly one root in each, with the original location inside or above \([-2,2]\) preserved.
For the circle roots the angular change under this trace perturbation is at most \(O(d^{30}\exp(-d^7))\), by the derivative of \(\arccos(t/2)\).
The exterior logarithm changes by \(O_s(\exp(-d^7))\).
We can therefore label the new representatives so that their angles in turns and their log moduli differ from the old ones by at most \(\exp(-d^6)\).
In particular the covering property persists by enlarging each arc, since \(3^{-h}/n\) is much larger than this error.

<a id="group"></a>
## The action on pairs and the individual inversions

Over each of the four primes the reduction of \(P\) has distinct roots, since distinct traces avoid \(\pm2\).
They are the reductions of its roots at a prime of the splitting field above the chosen prime, by local integrality and monicity.
Use the [residue Frobenius lift](../audits/literature/The26b/Yin_U001.md#the26b-u001) in this finite Galois extension at each prime.
The lift acts on the distinct traces according to the irreducible degrees, since every finite field orbit has length the degree of its orbit polynomial.
A \(b\)-cycle gives transitivity, and a \((b-1)\)-cycle makes a point stabilizer transitive on all other points.
Double transitivity and a transposition give every transposition and thus the full symmetric group on pairs.
At the fourth prime Frobenius fixes all traces and interchanges the two roots above just one trace.
Its conjugates give every individual inversion, proving the group claim and transitivity on roots.
Hence \(P\) is irreducible.

A nonzero exponent in a torsion monomial would give a torsion power of that representative by dividing by the image under the corresponding inversion.
This is impossible by transitivity and \(x_0>1\).
Consequently no two distinct roots have torsion quotient and taking powers preserves the degree.

<a id="separation"></a>
## Separation through the change of coefficients and beyond it

For the new list we verify (1)–(2) of [the monomial estimate](Yin_C_G0984_v4.md#statement).
The frequency bound survives by the angular approximation, since \(d^{1001}\exp(-d^6)\to0\).
For a nonzero exponent vector on the circle representatives of support size \(r\) and maximum absolute entry \(A\le\exp(d^4)\), the product changes by at most \(2\pi r A\exp(-d^6)\).
This is \(o((dA)^{-10r})\) uniformly since \(r\le d\), so (1) of [the original list](Yin_C_G0984_v3.md#statement) gives the required first separation bound.

For larger \(A\), let \(Y_0\) be that monomial.
Use the [Baker–Wüstholz bound](../audits/literature/Wus02/Yin_U001.md#logarithmic-form) for ordinary complex logarithms, at the statement scope of that inspection.
As in [the two-coordinate estimate](Yin_C_G0910_v15.md#large), take the given integer combination of principal logarithms and subtract \(2k\log(-1)\), choosing \(k\) so that the result \(\Lambda\) has imaginary part in \([-\pi,\pi]\).
It is nonzero by the group argument.
There are \(j\le b\) arguments including \(-1\), the largest coefficient is \(O(dA)\), and the field degree \(D'\) is at most \(d!\).
The [absolute height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) of each root is \((J\log p+\sigma)/d=O_p(d^8)\).
Thus every modified argument height is \(O_p(d^8)\) and the modified height of the coefficient vector is \(O(\log(dA))\).
The factor
\[
           18(j+1)!\,j^{j+1}(32D')^{j+2}\log(2jD')
\]
times the product of the modified argument heights is at most \(\exp(O_p(d^2\log d))\).
It follows that
\[
          -\log|1-Y_0|\le-\log|\Lambda|+\log(\pi/2)
                          \le\exp(d^3)\log(dA)
\]
for large \(d\), by the chord bound.
This completes the verification without any fixed bound on \(j\).

<a id="norms"></a>
## Norms and large powers

The left side of (1) is the mean over the Galois group, since each embedding of \(\mathbb Q(Y)\) occurs equally often.
All signed permutations are available and occur with equal frequency.
Thus [the uniform monomial estimate](Yin_C_G0984_v4.md#statement) proves the stated asymptotic formula in the indicated ranges, giving (1) there.

For \(m>d^{40}\) apply this estimate to a single representative with exponent one.
It gives \(R_m(P)=(1+o(1))\sigma\varphi(m)\).
For \(Mm>d^{40}\), the sum in (2) over distinct labels only is
\[
  \frac{4b(b-1)}d (1+o(1))\frac{\sigma\varphi(m)}d(u+v)
              =(1-1/b)(1+o(1))\sigma(u+v)\varphi(m),
\]
using \(Y=x_0^u x_1^{-v}\) and averaging over the two ordered distinct labels and the two independent signs.
Here \(\Phi_m(x^u,y^v)=y^{v\varphi(m)}\Phi_m(x^u/y^v)\), and the power of \(y\) contributes zero to the logarithmic mean by inversion symmetry.
Thus these estimates give the respective inequalities in (2) for the large ranges, since \(\log(2Mm)=o(M\varphi(m))\) as \(Mm\to\infty\) by [the divisor bounds](Yin_C_G0910_v13.md#identities).

<a id="transfer"></a>
## Finite powers and completing each sum

For \(Mm\le d^{40}\), the sum over distinct labels in (2) changes by \(o(1)\) from the original clustered list, uniformly in the indices.
The same is true of \(R_m\) for \(m\le d^{40}\).
Here are details on the singularities in this transfer.
For the circle positions, use
\[
  \log|\Phi_m(W)|=\sum_{v'\mid m}\mu_{\rm ar}(m/v')\log|1-W^{v'}|
\]
by [Möbius inversion](Yin_C_G0910_v13.md#notation) with \(W\) a circle point or the indicated ratio of powers.
For each divisor the original distance is at least \((d^{41})^{-20}\) by (1) of [the list](Yin_C_G0984_v3.md#statement), and the change is \(O(d^{40}\exp(-d^6))\).
Thus the logarithms change by an exponentially small amount.
For terms involving a real root first normalize each distance by the larger modulus.
The log modulus term changes by \(O_s(d^{40}\exp(-d^6))\) per rotation and the ratio of the smaller to the larger modulus is bounded above by \(\exp(-s/2)\).
The normalized log distances therefore change by the same order, by the mean value bound in log modulus and angle.
There are only polynomially many terms in these ranges, as claimed.
The [original inequalities](Yin_C_G0984_v3.md#statement) with margin \(B+1\) prove the remaining distinct-label and single-root inequalities in (2).

For every \(w\ge1\),
\[
         \sum_{P(x)=0}\log|\Phi_m(x^w)|
            =\sum_{j:\,j/\gcd(j,w)=m} R_j(P)
            \ge B+\tfrac s4 w\varphi(m).                                           \tag{3}
\]
Indeed the orders come from all preimages of primitive \(m\)-th roots under the \(w\)-th power map and their totients sum to \(w\varphi(m)\).
The same sum is obtained for \(-w\) by inversion.
Thus the contributions of pairs from the same label omitted so far in (2) are nonnegative in total.
After extracting the second modulus as above, the exponents on a single root are \(u+v\) and \(u-v\).
An exponent zero is omitted for \(m=1\), and otherwise contributes \(\log|\Phi_m(1)|\ge0\), since this is the logarithm of the absolute value of a nonzero integer.
This proves (2).

Finally (3) divided by \(d\) proves (1) at support one.
At support two divide the distinct-label bound of (2) by \(4b(b-1)/d=d-2\), using the absolute exponents for \(u,v\) and \(M\ge(u+v)/2\).
To retain \(1/8\) in (1) recall that in the small range \(Mm\le d^{40}\) the transfer above in fact gives \(B+\log(2Mm)+(s/2)M\varphi(m)\) from the original stronger bound with margin \(B+1\).
Since \(\sigma<2s\) for large \(d\), this suffices.
All larger ranges have already been treated.
The construction does not bound the integer measure from above independently of the degree.

## Assessment history

### Decision orbit

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:19 |
| status | proved |
| reason | I accept the simultaneous inequalities with the single denominator prime. Versions 3 and 4 are now accepted at the scopes used here. The cost of the denominator persists in the integer normalization. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Rational orbit](#statement) | All parameters, admissible degrees, clustering, group, simultaneous bounds, uniform ranges, comparisons and measures. |
| argument | [Approximation](#approximation) | Trace gaps, four finite specifications, rounding, exact denominator, root locations and perturbation scales. |
| argument | [Group](#group) | Reduction, Frobenius lifts, signed action, irreducibility, torsion and power degrees. |
| argument | [Separation](#separation) | Angular sums, both exponent ranges, field degree and heights with growing support. |
| argument | [Norms](#norms) | Embedding multiplicities, asymptotic means, ordered-pair normalization and large ranges. |
| argument | [Transfer](#transfer) | Finite ranges, singular terms, order factorization, diagonal cases and support one and two. |
| dependency | [Clustered list](Yin_C_G0984_v3.md#statement) | Input at \(s,B+1\), degrees, separation, moments, covers and both inequalities in (3). |
| dependency | [Monomial estimate](Yin_C_G0984_v4.md#statement) | Input with both hypotheses verified on the perturbed list and all ranges of (3) used. |
| support | [Single prime](Yin_C_G0910_v15.md#statement) | Initial integral conditions and polynomial denominator comparison. |
| dependency | [Trace method](Yin_C_G0910_v15.md#mesh) | Trace substitution and coefficient approximation method only. |
| dependency | [Two-coordinate method](Yin_C_G0910_v15.md#large) | Principal angle correction and chord conversion only. |
| support | [Averaged example](Yin_C_G0983_v3.md#statement) | Expectation scope of the comparison. |
| dependency | [Ternary offsets](Yin_C_G0983_v3.md#law) | Angular scales and size of the main cells. |
| support | [Cyclotomic products](Yin_C_G0975_v2.md#integer) | Homogeneous convention and specialization only. |
| dependency | [Complete products](Yin_C_G0910_v14.md#products) | Ordered pairs, diagonal convention and log resultant normalization. |
| dependency | [Prime powers](Yin_C_G0147_v225.md#proof) | Numerical comparison with (9) after division by degree. |
| dependency | [Prime intervals](Yin_C_G0219_v9.md#selection) | Elementary interval count at \(4b\). |
| dependency | [Divisor estimates](Yin_C_G0910_v13.md#identities) | Uniform growth of the totient relative to the logarithmic margin. |
| dependency | [Circle kernels](Yin_C_G0910_v13.md#notation) | Möbius inversion away from all divisor zeros. |
| dependency | [Height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive integer measure and absolute height. |
| dependency | [Frobenius](../audits/literature/The26b/Yin_U001.md#the26b-u001) | Recorded decomposition group surjectivity at the four primes. |
| dependency | [Logarithmic forms](../audits/literature/Wus02/Yin_U001.md#logarithmic-form) | Recorded quantitative theorem, nonvanishing, arguments, modified heights and dimension dependence. |
| review | [R2710](../audits/reviews/Yin_R_G2710_v1.md#finding) | Independent check of the rational approximation, signed group, heights, separation and all uniform inequalities subject to the two now accepted inputs. |

## Current assessment

[Selected decision](#decision-orbit)
