---
author: Yin
---

# Three-site diagonals from dyadic trace differences of Salem minima

<a id="statement"></a>
## Statement and scope

The [equilateral triangle test](../strategies/Yin_S_G0013.md#target-and-mechanism) asks for one tensor in specified bases with an integral congruence error and a small Euclidean error.
An odd Hankel determinant suffices for the following construction to give the congruence.
The number of entries depends only on the total logarithmic Mahler measure \(\mu\), but the Euclidean cost of the same contraction can be large.
We establish the following calibration.

* The [packet](#packet) has \(K^3\) entries, shared diagonal norm \(\sqrt K\), and an exterior approximation of tensor rank at most two with denominator dividing \(2^{3p+1}\) at \(p\) fractional bits per leg.
  Its integral decoder has coefficients of absolute value at most \(2^{q-1}\).
* For the [degree-ten and degree-28 Salem minima](#controls) the determinant is odd.
  With \(p=24\) and \(q=1,8,160,512\), the relative Euclidean error exceeds one in every case and exceeds \(10^{155}\) at \(q=512\).
  The [degree-40 control and an infinite progression](#singular) admit no third-leg decoder even modulo two for these first two monomial maps.
* The [one-prime examples](#denominator) can preserve the entire finite packet, including its rounding, while [torsion padding](#padding) can leave every doubling difference unchanged or change the error by an unbounded amount at fixed \(\mu\).
  The [multiplication comparison](#multiplication) gives exact costs for two other ways of extracting a diagonal.

This is a project deduction by the S13 research delegate for Yin on 2026-12-13 UTC.
The delegate developed the argument and ran the [finite certificate J205](../computations/programs/Yin_J_G0205/readme.md#scope).
The starting questions are the [three calibration tests](../strategies/Yin_S_G0012.md#calibration-gates) for the [unrestricted problem](../tasks/Yin_T_G0001_v1.md#contract).
The claims concern these constructions and tests.
The controls have positive measures bounded away from zero and do not supply a shrinking family.

<a id="packet"></a>
## The packet and the two errors

**Definition.**
Let \(P\) be a monic integer Salem minimum of degree \(d\) with exterior root \(\lambda=e^\mu>1\).
Write \(T_n=\sum_{P(\alpha)=0}\alpha^n\) with multiplicities and set
\[
 g_n=(T_{2n}-T_n)/2,\qquad n\ge0.
\]
Here \(g_0=0\), including when the degree changes.
Newton's identities give integral traces and \(T_{2n}\equiv T_n^2\equiv T_n\bmod 2\), since the cross terms in the square sum to twice an integral symmetric function.
This uses the first doubling only.
For the general coefficient congruence see [C911 v1, (3)](Yin_C_G0911_v1.md#digits).
The support theorem in [C147 v192](Yin_C_G0147_v192.md#cost) assumes an odd prime and supplies no dyadic estimate here.

Use binary logarithms for the tensor costs.
Take
\[
 l=\max\{2,\lfloor\log_2(1/\mu)\rfloor\},\quad
 K=2^l,\quad m=3^l+1,\quad
 A=\left\{\sum_{\nu=0}^{l-1}\epsilon_\nu3^\nu:\epsilon_\nu\in\{0,1\}\right\}
   =\{a_0<\cdots<a_{K-1}\}.
\]
Every sum \(a_i+a_j\) is at most \(m-2\).
Every integer from zero through \(m-2\) occurs, since each ternary digit is a sum of two binary digits without a carry.
In particular
\[
             a_i+a_j=2a_k\quad\Longleftrightarrow\quad i=j=k .       \tag{1}
\]
Indeed each digit on the right is zero or two and forces both contributing digits.

Fix integers \(q\ge1\) and \(p\ge0\).
Use the matrices
\[
 H=(g_{u+t})_{0\le u,t<m},\qquad
 J=(\mathbf 1_{u=2a_k})_{0\le u<m,\ 0\le k<K}.
\]
When \(\det H\) is odd, set \(C=H^{-1}J\) over \(\mathbb Q\) and let \(B\) be its unique entrywise representative modulo \(2^q\) in \([-2^{q-1},2^{q-1})\cap\mathbb Z\).
The inverse exists over the rationals with odd denominators by the adjugate formula.
The three sites retain the rows \(a_i,a_j\) on the first two legs of \((g_{u+v+t})_{0\le u,v<m/2,\ 0\le t<m}\) and apply \(B^\top\) on the third.
Thus
\[
 U_{ijk}=\sum_{t=0}^{m-1}B_{tk}g_{a_i+a_j+t},\qquad
 Y_{ijk}=\mathbf 1_{i=j=k},\qquad G=Y-U .
\]
In fact \(U_{ijk}=(HB)_{a_i+a_j,k}\).
By (1) and \(HB\equiv J\bmod 2^q\), every entry of \(G\) belongs to \(2^q\mathbb Z\).
Replacing \(B\) by \(C\) gives the diagonal exactly over \(\mathbb Q\).
An odd denominator in the rational decoder need not cancel on a separate error term.

For \(u=1,2\), round each coordinate of
\[
        (\lambda^{u a_i})_i,\qquad
        \left(\sum_{t=0}^{m-1}B_{tk}\lambda^{ut}\right)_k
\]
to the nearest multiple of \(2^{-p}\), breaking ties toward the even numerator.
Call the resulting vectors \(v_u,w_u\).
Define
\[
 Z=\tfrac12\big(v_2\otimes v_2\otimes w_2-v_1\otimes v_1\otimes w_1\big),
 \qquad L=U-Z .                                                       \tag{2}
\]
Before rounding, (2) is exactly the image of the growing exterior terms \((\lambda^{2n}-\lambda^n)/2\).
The inverse root and the circle roots remain in the residual, together with the rounding error.
Consequently \(Y=Z+G+L\), \(2^{3p+1}Z\) is integral and \(Z\) is a sum of two simple tensors.

<a id="costs"></a>
## Dimensions, heights and normalization

The construction uses traces through \(4(m-1)\) including the last entry of \(H\).
Here \(K\asymp1/\mu\) as \(\mu\downarrow0\), and \(m=K^{\log_2 3}+1\).
The two coordinate selections have norm one in the Euclidean bases and the third operator has norm at most \(\|B\|_F\le2^{q-1}\sqrt{mK}\).
The uncontracted array has \(m^3/4\) entries, and all three local maps have been applied before the error comparison below.
For example, before rounding, a moment error \(e_n\) contributes squared Frobenius norm
\[
 \sum_{i,j,k}\left|\sum_t B_{tk}e_{a_i+a_j+t}\right|^2
 \le \|B\|_{\rm op}^2\sum_{i,j,t}|e_{a_i+a_j+t}|^2 .
\]
The right side counts repeated occurrences of a moment.
For the actual error use (2), with no division by the number of ambient entries.

One has \(|g_n|\le d+e^{2\mu n}\), hence
\[
 \max |U_{ijk}|\le m2^{q-1}(d+e^{2\mu(2m-3)}).
\]
Also \(|v_{u,i}|\le2 e^{u\mu a_i}\) and \(|w_{u,k}|\le m2^q e^{u\mu(m-1)}\).
The maximum bit length of the absolute entries of \(2^{3p+1}Z\) is at most
\[
            3p+q+\log_2 m+2\mu(2m-3)/\ln 2+O(1)
\]
with absolute additive constant.
The matrix entries of \(H\) may still depend on \(d\), and Cramer's rule can involve odd factors of \(\det H\).
The frequency bound alone gives no uniform Euclidean estimate.

In the notation of [Ope26j-U001](../audits/literature/Ope26j/Yin_U001.md#ope26j-u001), on a unit equilateral triangle
\[
 D_Y=K^3,\quad \|Y\|_F^2=K,\quad
 \rho=\|U-Z\|_F/\sqrt K,\quad
 \alpha=\log_2(1+3\rho),\quad \beta=b/(b+q),
\]
where \(b\) is the least nonnegative integer for which \(2^b Z\) is integral.
Under the spectral axioms stated there, \(\mathcal P_2(Y)=\tfrac32\log_2 K\) and \(\mathcal P_2(Z)\le\tfrac32\) for \(Z\ne0\).
The latter follows by restriction from the two-state diagonal, absorbing both scalars at one site.
When both pairs \(v_1,v_2\) and \(w_1,w_2\) are independent, left inverses at the three sites also give a restriction in the opposite direction and equality holds.
These are conditional interpretations of the costs in Theorem 1.1 of the 9 December 2026 preprint, pp. 2–4.
The arithmetic below uses neither its two-error inequality nor a proof of spectral existence.
The [general rank obstruction](Yin_C_G0928_v8.md#cuts) implies \(\alpha+\beta\ge1-2/K\) for any such decomposition with tensor rank at most two for \(Z\).
This implication also covers other decoders or choices of rounding that preserve those hypotheses.

<a id="controls"></a>
## Genuine controls and finite certificates

Use the [Lehmer polynomial](Yin_C_G0147_v72.md#lehmer)
\[
 P_{10}=1+z-z^3-z^4-z^5-z^6-z^7+z^9+z^{10}
\]
and, for \(d=28,40\), use
\[
 F=z^3-z^2-1,\qquad P_d=z^{d-3}F(z)+F^*(z),\qquad F^*=1-z-z^3.
\]
These last two are the reciprocal completions with \(h=1,\ A(z)=1-z^2,\ \nu=1\) in the [construction of C147 v156](Yin_C_G0147_v156.md#attainment), before any factor removal.
The following certificates establish their properties at the specified degrees.

Write \(P_d(z)=z^{d/2}f_d(z+z^{-1})\).
The [exact root tests in J205](../computations/programs/Yin_J_G0205/readme.md#roots) check these polynomial identities and, at the respective primes \(2,7,107\), check
\[
       \gcd(\overline f_d,X^{p_0^j}-X)=1\quad(1\le j\le\lfloor d/4\rfloor)
\]
where \(p_0\) denotes the prime in this display.
A factor of degree \(j\) irreducible over the residue field divides \(X^{p_0^j}-X\), since the quotient field has \(p_0^j\) elements.
A reducible monic polynomial of degree \(d/2\) must have such a factor in the tested range.
Reduction of any proper monic integral factor would preserve its degree, so \(f_d\) is irreducible over \(\mathbb Q\).

The alternating signs on the listed \(d/2\) rational points in \([-2,2]\) give \(d/2-1\) distinct interior roots.
Opposite signs of \(P_d\) on the listed interval above \(8/7\) give the last trace root above two.
All trace roots are therefore simple.
At an interior real embedding of the trace field the discriminant of \(z^2-Xz+1\) is negative, so this quadratic is irreducible over that field.
Its lift has degree \(d\) and contains exactly one positive exterior root, the inverse and simple circle roots.
Every positive power preserves degree, since a collision class containing the exterior conjugate is a singleton and transitivity makes all classes equally large.
As \(e^{1/8}<8/7\), all three examples use \(K=4,\ m=10,\ A=\{0,1,3,4\}\).

The [J205 results](../computations/programs/Yin_J_G0205/readme.md#results) give the following exact finite bounds.
In degrees 10 and 28 the determinants of \(H\) are \(-4940116089\) and \(-11226440937\), respectively.
The absolute determinant is in each case the least common denominator of \(C\).
At that denominator the largest absolute numerators are \(746897800\) and \(15875206840\).
For \(p=24\) both pairs of rounded vectors are independent in all eight tests, and \(b=73\) throughout.
With \(j=0\) in the first two rows and \(j=q\) in the last two, the two middle entries in each row are \(\lfloor10^6\,2^{-j}\rho\rfloor\).

| \(q\) | Degree 10 | Degree 28 | \(\lfloor\alpha\rfloor\) in both cases | \(\beta\) |
| --- | --- | --- | --- | --- |
| 1 | 11916165 | 17322631 | 5 | 73/74 |
| 8 | 2446228323 | 1724555249 | 12 | 73/81 |
| 160 | 6466764 | 7496696 | 164 | 73/233 |
| 512 | 9221302 | 8295571 | 516 | 73/585 |

Indeed with \(N=2^{73}Z\) the verifier computes
\[
         \rho^2=\frac{\sum_{i,j,k}(2^{73}U_{ijk}-N_{ijk})^2}{4\cdot 2^{146}} .
\]
It bounds this rational exactly by squaring the two endpoints for each floor, including the equivalent inequalities for \(1+3\rho\).
The rounding cells are checked by signed rational interval evaluation.
Thus \(\alpha+\beta>1\) at each tested precision.
The cost difference of \(3/2\) bits at \(K=4\) is already below the additive term \(\tfrac32\log_2 3\), even before any error penalty.
These finite tests measure the errors themselves.

Two comparisons separate rounding from the inverse.
Using \(C\) and true powers without rounding gives \(U=Y\) and \(\lfloor10^6\rho\rfloor=936734,1770739\), respectively.
These comparisons impose no lattice condition on the true exterior tensors.
With the centered \(B\) at \(q=1\), the same true powers give \(11916165,17322596\).
Rounding just \(\lambda\) first to \(301/256,375/256\), respectively, and then using its exact powers gives \(12350692,4606091320\) and \(b=273\).
In this latter calculation the largest exponent is \(2(2m-3)=34\), and the factor \(1/2\) adds one denominator bit.
J205 checks that this common denominator cannot be reduced.

<a id="singular"></a>
## A progression where the selected monomials cannot be decoded

Continue to write \(P_d=z^{d-3}F+F^*\) for integer \(d\ge 7\).
The cubic \(F\) is irreducible by the rational root test.
Its two critical values are negative, so it has just one real root \(\theta>1\).
The other roots are conjugate with squared modulus \(1/\theta\).
It is a nonreciprocal Pisot minimum.
By the [torsion argument of C147 v140](Yin_C_G0147_v140.md#torsion), only finitely many orders can occur among torsion roots of \(z^nF+F^*\) for all \(n\ge1\).
Take a common multiple \(Q\) of two and those orders.
When \(d\equiv28\bmod Q\), evaluation at any such torsion point agrees with that for \(P_{28}\), which has none.
The [root count of C147 v140](Yin_C_G0147_v140.md#roots) consequently gives irreducible Salem minima for all sufficiently large degrees on this progression, with \(\lambda_d\to\theta\).
Indeed the reciprocal pair is in the same factor by its norm, and all other factors would be cyclotomic.
Eventually the label choice is again \(K=4\) since \(\theta>8/7\).

For every \(d\ge40\), the [Newton comparison](Yin_C_G0147_v140.md#comparison) gives \(T_j(P_d)=T_j(F)\) for \(1\le j\le36<d-3\).
The difference at index zero vanishes for both polynomials.
Thus through index 18 the sequence \(g\) is a difference of two sums of three geometric progressions divided by two.
It is annihilated there by the shift polynomial \(F(X)F_{[2]}(X)\), where the second factor has the squares of all three roots.
Indeed \(F_{[2]}(X)=X^3-X^2-2X-1\) by the elementary symmetric functions, so the product has coefficient vector \((1,2,2,0,-1,-2,1)\) in increasing order.
The dot product with \((g_j,\ldots,g_{j+6})\) vanishes for \(0\le j\le12\).
In every column \(t=0,\ldots,9\) of \(H\), this gives the same row relation on each successive window starting at \(u=0,1,2,3\) by using \(j=t+u\).
Hence the last four rows are generated by the first six, with rank exactly six at \(d=40\) by [J205](../computations/programs/Yin_J_G0205/readme.md#results).

In fact no third-leg linear map on these columns can yield the required diagonal over \(\mathbb Q\) or modulo two.
The output coordinate for \(a_0=0\) must have values \(1,0,\ldots,0\) on row sums zero through eight by (1) and the coverage of all those sums.
The recurrence on the first seven values would then give its unit constant term equal to zero.
This argument uses the particular first two monomial selections and range of third indices.
It makes no assertion about every three-leg restriction.

<a id="denominator"></a>
## An arbitrary odd denominator prime

For either nonsingular control and any prescribed odd prime \(\ell_0\), use [C910 v10, interpolation](Yin_C_G0910_v10.md#interpolation) with the 36 descending coefficients after the monic term, padded with zeros, and with the control's exterior radius.
Here and in the padding test use the same formulas on the enlarged class with a single exterior root, using the logarithm of its radius before clearing any denominator.
That result gives irreducible reciprocal polynomials of arbitrarily large degree over \(\mathbb Z[1/\ell_0]\), preserving degree under every positive power, with this prefix and a unique exterior root arbitrarily close to the given one.
Newton's identities preserve all needed positive traces, and \(g_0\) is fixed.
Thus \(H,B,U\) are unchanged.
The label count is locally constant here and all rounding tests for (2) are strict by J205.
Taking a common neighborhood for the finite list of tests preserves \(Z,G,L\) as well.

The same interpolation result can give an identically zero difference packet at arbitrarily small positive monic measure.
Fix a small target \(s_0>0\), bound \(4(m-1)\) on \([s_0/2,3s_0/2]\), and prescribe the descending prefix of \((1-z)^2\) in constant-one series convention through that bound.
The positive traces throughout the prefix are two.
The neighborhood in the interpolation assertion is chosen inside this measure interval, so the final \(H\) vanishes.
The prime may increase at each step.
There is no loss from an odd denominator visible in these integer observations.
The genuine denominator outside the observed prefix contributes at least \(\ln\ell_0\) on passing to primitive integral normalization.

<a id="padding"></a>
## Torsion padding at fixed measure

Multiplying by any collection of odd-order cyclotomic factors leaves every \(g_n\) unchanged, because squaring permutes each orbit.
In particular the packet can be completely insensitive to reducibility.
For a different test, use [C147 v125, (6)](Yin_C_G0147_v125.md#tests) with positive sign, \(R\) pairs of factors and test bound at least 36.
Then \(g_n\) changes by \(R\mathbf 1_{n\ {\rm odd}}\) throughout our range.
The exterior radius stays fixed.

On the Lehmer input with \(q=1\) and even \(R\), \(H\) is unchanged modulo two, and \(B\) and \(Z\) are unchanged.
The even rows of \(B\) vanish and its column sums are \((-4,-4,-2,-3)\) by [J205](../computations/programs/Yin_J_G0205/readme.md#results).
Thus \(U\) changes by \(R\) times the vector of these sums on each pair of labels of equal parity and by zero on the other pairs.
There are eight equal-parity ordered pairs, so the change divided by \(\sqrt K\) has norm
\[
               R\sqrt{8(16+16+4+9)/4}=3\sqrt{10}\,R.
\]
The reverse triangle inequality gives \(\rho=3\sqrt{10}\,R+O(1)\) for the prescribed split (2).
It is possible to transfer the whole change to the congruence term since it is even.
In that split the old residual survives unchanged.
The growth calculation concerns the actual split tested here and gives no lower bound for all possible splittings.

<a id="multiplication"></a>
## Local maps for multiplication and the cost of labels

Let \(P\) be any monic irreducible integer polynomial of degree \(d\).
In \(\mathbb Z[z]/(P)\), encode the two input basis vectors indexed by \(i,j\) as \(z^{a_i},z^{a_j}\).
On the product read the coefficients with exponents \(2a_k\).
For \(d\ge m-1\) every product degree is at most \(m-2<d\), so no reduction occurs.
By (1) these are integral coordinate maps of norm one giving \(Y\) exactly.
This argument works equally for reducible monic polynomials and uses no small measure or transitivity.
When \(d<m-1\) the degree justification is unavailable.

More generally, over \(\mathbb Q\) the multiplication tensor of the degree-\(d\) field admits a restriction to a \(K\)-state diagonal if and only if \(d\ge2K-1\).
Here a restriction means independent linear maps at the three sites, equivalently two encoders into the field and a linear map \(\pi\) from the product space to \(\mathbb Q^K\).
Write the encoded vectors as \(u_i,v_j\), so \(\pi(u_i v_j)=\mathbf 1_{i=j} e_i\).
The \(v_j\) are independent by applying each \(u_i\) and \(\pi\) to a relation, and \(\pi\) is onto.
Multiplication by \(u_0\ne0\) is invertible.
Therefore \(u_0v_j\) for \(j\ne0\) give \(K-1\) independent vectors in a kernel of dimension \(d-K\), proving necessity.

For sufficiency use the interpolation argument of Qiyuan Chen and Ke Ye, [*Stability of ranks under field extensions*](https://arxiv.org/pdf/2409.04034v4#page=7), Discrete Analysis 2025:27, proof of Proposition 3.1, diagram (9) and the evaluation map on pp. 7–8.
Only the construction over the infinite field \(\mathbb Q\) for three sites is used and is given here in full.
Encode each vector as its polynomial of degree below \(K\) interpolating its values at \(0,\ldots,K-1\).
A product has degree at most \(2K-2<d\), so evaluation at the same nodes recovers the coordinatewise products.
The polynomial for the \(i\)-th basis vector is
\[
           \frac{\prod_{0\le j<K,\ j\ne i}(z-j)}
                 {(-1)^{K-1-i}i!(K-1-i)!}.
\]
The common input denominator is exactly \((K-1)!\) by the leading coefficient at \(i=0\) and the binomial formula.
The sums of the absolute numerator coefficients are bounded by \(K!\) before division.
Output evaluation can first discard degrees above \(2K-2\), giving maximum coefficient \((K-1)^{2K-2}\) for \(K\ge2\).
These choices can cost \(O(K\log K)\) bits per entry.
Clearing both input denominators multiplies the output diagonal by \(((K-1)!)^2\).
For \(K\ge4\) this introduces odd factors, so the cancellation required on each separate error cannot be inferred from exact recovery on the product.
These heights pertain to this interpolation, with no optimal height assertion.
Over \(\mathbb C\), evaluation at all distinct roots instead splits the algebra, and the inverse columns involve the coefficients of \(P(z)/((z-\alpha)P'(\alpha))\).
Such maps provide no automatic dyadic integrality or Euclidean bound on transformed errors.

Finally, \(t\) in the [packet](#packet) is a contracted coordinate at one site.
If \(R\) alternatives are retained as disjoint blocks at all three sites, their direct sum of \(K\)-state diagonals is \(D_S(RK)\), with \((RK)^3\) entries and norm \(\sqrt{RK}\).
If the label is transported along a wire of size \(R\) between two vertices, that extra factor instead multiplies the entry count by \(R^2\) and the norm by \(\sqrt R\), with conditional planar cost \(\log_2 R\).
Suppressing a common label by summation requires using the resulting tensor and error norm.
The [wire calculation](Yin_C_G0928_v8.md#wires) handles the cost of sums used as upper bounds for the literal diagonal test.
None of these maps gives a comparison for a different target merely from its matrix ranks.

## Assessment history

### Decision salem-trace-calibration

| Field | Value |
| --- | --- |
| date | 2026-12-13T06:52 |
| status | proved |
| reason | Two of the three genuine minima admit the specified modular diagonal, with excessive relative error at every tested precision. A recurrence stops the chosen monomial maps on the third and on a progression. I accept these finite and family comparisons with the specific limitations on denominators, padding and normalization. The v8 cut and wire arguments have since gained an attribution to Ope26j and passed the broader R1677 check. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Trace calibration](#statement) | Exact control results, the delayed progression, two arithmetic tests and multiplication comparisons at the specified indices. |
| argument | [Packet](#packet) | Trace normalization, integral solution modulo a power of two, signs, rank, rounding and bases. |
| argument | [Costs](#costs) | Ranges, Euclidean normalization, conditional spectral comparison and rank consequence. |
| argument | [Controls](#controls) | Trace lifts, Salem inputs, powers, all numerical bounds and comparison of decoders. |
| argument | [Progression](#singular) | Cubic, torsion, six-step relation and impossibility for the stated monomial maps. |
| argument | [Denominator](#denominator) | Nonintegral replicas and small positive measure in monic normalization only. |
| argument | [Torsion](#padding) | Unchanged data and unbounded variation. |
| argument | [Multiplication](#multiplication) | Field restriction, interpolation, costs, complex comparison and grouped wires. |
| dependency | [Rank](Yin_C_G0928_v8.md#cuts) | Cut bound only for the diagonal application and a rank-two approximation. |
| dependency | [Wire argument](Yin_C_G0928_v8.md#wires) | Direct sum and conditional spectral upper bound only. |
| dependency | [Torsion](Yin_C_G0147_v140.md#torsion) | Finitely many torsion orders over all delays of the positive cubic completion. |
| dependency | [Roots](Yin_C_G0147_v140.md#roots) | Salem allocation in the selected progression. |
| dependency | [Trace prefix](Yin_C_G0147_v140.md#comparison) | Equality of positive traces before removal at orders below the delay. |
| dependency | [Interpolation](Yin_C_G0910_v10.md#interpolation) | Specified odd prime, rational perturbations, exterior tolerance, degree and its preservation under powers. |
| support | [J205](../computations/programs/Yin_J_G0205/readme.md#scope) | Actual inputs, precision and scope. |
| support | [Reproduction](../computations/programs/Yin_J_G0205/readme.md) | R1676 read the same text with the heading “Reproduction” at the explicit reproduction anchor. Only that heading was disambiguated. |
| support | [Certificates](../computations/programs/Yin_J_G0205/readme.md#roots) | Modular irreducibility, intervals, rounding and heights. |
| support | [Tables](../computations/programs/Yin_J_G0205/readme.md#results) | All eight cases, third rank, comparisons and padding. |
| support | [Native verifier](../computations/programs/Yin_J_G0205/verify.py) | All exact checks and numerical witnesses at the R1676 digest, also replayed by the coordinating agent. |
| support | [Paired shifts](Yin_C_G0147_v125.md#tests) | Comparison to the paired trace construction. |
| support | [Spectral hypotheses](../audits/literature/Ope26j/Yin_U001.md#ope26j-u001) | Conventions for the conditional cost only. |
| support | [Classical attributions in R1676](../audits/reviews/Yin_R_G1676_v1.md#finding) | Chen and Ye interpolation proof, excluding the printed maximum in Proposition 3.1(b), and Ope26j Theorem 2.1. |
| review | [R1676](../audits/reviews/Yin_R_G1676_v1.md#finding) | Independent proof and exact agreement of the retained and independently checked finite calculation, including the limited v8 inputs. |
| review | [R1677](../audits/reviews/Yin_R_G1677_v1.md#finding) | Supplementary verification of the v8 cut and wire premises after the source attribution and of the eight rounded tests. |

## Current assessment

[Selected decision](#decision-salem-trace-calibration)
