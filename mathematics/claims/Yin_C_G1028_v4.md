---
author: Yin
---

# Sparse integer multiples and large sets of roots on a single coset after reduction

<a id="origin"></a>
## Using a relation over the integers at the same time as a grid in the residue field

On 1 January 2027 UTC I investigated [S94](../strategies/Yin_S_G0094.md#mechanism) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
A relation over the integers can be broken into groups in two ways.
Grouping by the residue characteristic bounds multiplicities after reduction.
Grouping by a large divisor of a proposed period detects a proper subsum at many distinct roots.
An integer resultant then bounds the number that can occur.
This uses the gap argument of [C345 v204](Yin_C_G0345_v204.md#orders) and the short representatives of exponents used in [C992 v27](Yin_C_G0992_v27.md#period).
The test applies to any sparse integer multiple with the stated parameters.

<a id="statement"></a>
## A finite bound for each coset

Use natural logarithms, probability arclength \(\nu\) and total logarithmic Mahler measure as in [Den09, arXiv 0905.0604v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial use the [root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, TIFR electronic edition, Part I, Section 1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including boundary zeros,
\[
 m\left(b\prod_i(X-z_i)\right)
       =\log|b|+\sum_i\log\max(1,|z_i|)
       =\int\log\left|b\prod_i(X-z_i)\right|\,d\nu ,
\]
counting multiplicities.
Clear Laurent shifts by a monomial.
For a Laurent polynomial \(A\), let \(\ell(A)\) be the sum of absolute coefficient values.

Let \(P\in\mathbb Z[X]\) be monic irreducible of degree \(d\) with \(P(0)=\pm1\), \(\mu=m(P)>0\).
Suppose for a root \(\alpha\) we have
\[
             [\mathbb Q(\alpha^n):\mathbb Q]=d\qquad (n\ge1).
\]
Let a nonzero integer Laurent polynomial vanishing at \(\alpha\) have at most \(s\) terms and length at most \(e^J\), where \(s\ge2,\ J\ge1\).
Here \(s\) is an integer.
Put
\[
                W=(s-1)J/\mu.
\]
Let \(p>d\) be prime and work in \(\overline{\mathbb F}_p\) after reduction, denoted by bars.
Write \(\Lambda\) for the set of distinct roots of \(\bar P\).
For \(T\ge1\) prime to \(p\), write \(U_T=\{z:z^T=1\}\) in that field.
We have the following two bounds.

* Put \(K=\lfloor d W/p\rfloor\).
  If
  \[
        K<d,\qquad
        p>(2K+1)!\,(2^K e^J)^{2K+1},                                  \tag{1}
  \]
  then each root of \(\bar P\) has multiplicity at most \(s-1\).
  In particular
  \[
                        |\Lambda|\ge d/(s-1).                          \tag{2}
  \]
* Without (1), every \(\omega\ne0\) in \(\overline{\mathbb F}_p\) and every integer \(B\ge2\) satisfy
  \[
   \boxed{\quad
     |\Lambda\cap\omega U_T|\le
       \max\left\{ W B^{s-1},\ \frac{2T}{B}+\frac{s d J}{\log p}\right\}.
   \quad}                                                               \tag{3}
  \]
  No bound on the exponents in the original relation is needed.

<a id="consequences"></a>
## How many cosets can account for the reduction?

Consider sequences with \(d\to\infty\) such that
\[
           s,\ J,\ 1+\mu^{-1}\ \le\ (\log d)^{o(1)} .                   \tag{4}
\]
The three bounds mean that the respective logarithms divided by \(\log\log d\) tend to zero.
Uniformly for \(p>d\), for each fixed \(0<\delta<1\), and all \(T\le d\exp((\log d)^{1-\delta})\) prime to \(p\), we have
\[
   \boxed{\quad
    |\Lambda|\ge d/(s-1),\qquad
    |\Lambda\cap\omega U_T|\le d(\log d)^{-1+o(1)}.
    \quad}                                                              \tag{5}
\]
Consequently a cover of \(\Lambda\) by even arbitrary translates of such groups needs at least \((\log d)^{1-o(1)}\) members.
The proportion covered by any \((\log d)^{o(1)}\) such cosets tends to zero.

Here is a source of (4) involving only a rational function.
Suppose \(P\) as above is a factor of the denominator of a nonconstant rational function \(Y=G/D\), in coprime nonzero integer Laurent polynomials, with \(m(D)=\mu\) and
\[
      H=\int\log\max(|G|,|D|)\,d\nu
                \le (1/8-\epsilon)\log\log\log d                       \tag{6}
\]
for fixed \(0<\epsilon<1/8\) along a sequence with \(d\to\infty\).
Then (4) holds for a suitable relation, so (5) follows.
In particular for the prescriptions of [C1028 v1, (1)](Yin_C_G1028_v1.md#statement) along shrinking strict records, if all distinct roots after reduction are covered by \((\log d)^{o(1)}\) such cosets with some fixed \(\delta>0\) less than one, then
\[
       \boxed{\qquad
         \liminf\frac{I(E/(p C))}{\log\log\log d}\ge \frac18 ,
       \qquad I(Z)=\int\log\max(1,|Z|)\,d\nu .\qquad}                    \tag{7}
\]
The prescription means \(R=dP-XP'\), \(\bar P\bar E=\bar C\bar R\), with \(E\) an integer Laurent polynomial and \(C\) a product of cyclotomic polynomials up to sign.
The coset condition in (7) concerns the roots of \(\bar P\).
It does not restrict any extra factors in \(C\).

<a id="subsum"></a>
## A minimal relation of bounded width

Choose a nonempty subsum vanishing at \(\alpha\) with the least possible number of terms.
Remove a common monomial to obtain
\[
           F=\sum_{i=0}^{t-1} c_iX^{e_i},\qquad
           0=e_0<e_1<\cdots<e_{t-1}=w,\qquad 2\le t\le s ,
\]
where each \(c_i\) is a nonzero integer.
Irreducibility and monic division give \(P\mid F\) over the integers.
No nonempty proper subsum vanishes at any root of \(P\).

For each consecutive gap from \(a=e_i\) to \(b=e_{i+1}\) write \(F=F_-+X^b F_+\) where \(\deg F_-=a\).
If \(P(\gamma)=0\) and \(|\gamma|>1\), then
\[
                  |F_+(\gamma)|\le e^J|\gamma|^{a-b}
\]
by \(F(\gamma)=0\).
At the remaining roots \(|F_+(\gamma)|\le e^J\).
The product of the values is a nonzero integer by the [monic resultant convention of JT26, arXiv 2610.33631v1, Section 2](../audits/literature/JT26/Yin_U001.md#polynomial-conventions).
Thus \(1\le\exp(dJ-(b-a)\mu)\).
Summing the gap bounds gives
\[
                          w\le dW .                                    \tag{8}
\]

<a id="common"></a>
## Removing the common factor before reduction

Write
\[
               F(X)=\sum_{r\in\mathcal R} X^r F_r(X^p),
     \qquad \mathcal R\subseteq\{0,\ldots,p-1\},\quad F_r\ne0 .
\]
There are at most \(s\) classes, and each \(F_r\) has degree at most \(K\) by (8).
Let \(D_0\) be the primitive polynomial of positive leading coefficient giving their gcd over \(\mathbb Q\).
Use [Hun74, Lemma III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products) to write \(F_r=D_0Q_r\) with \(Q_r\in\mathbb Z[X]\).
By (1) and the degree of \(\alpha^p\), \(D_0(\alpha^p)\ne0\).
Consequently
\[
              P\mid\sum_{r\in\mathcal R} X^r Q_r(X^p)
                         \quad\text{in }\mathbb Z[X].                \tag{9}
\]
No assumption on whether \(D_0\) is constant after reduction is needed.

The root formula gives \(m(D_0)\ge0\), \(m(F_r)\le\log\ell(F_r)\le J\) and \(m(Q_r)=m(F_r)-m(D_0)\le J\).
The product of the factors in the root formula bounds the coefficient length by \(2^{\deg Q_r}\exp(m(Q_r))\), since \(1+|z|\le2\max(1,|z|)\).
In particular \(\ell(Q_r)\le2^K e^J\).

The constant polynomial one is a rational linear combination of
\[
                 X^i Q_r,\qquad 0\le i\le K,\quad r\in\mathcal R .
\]
Indeed the gcd of the \(Q_r\) over \(\mathbb Q\) is one, so polynomial coefficients in such a combination exist by the Euclidean algorithm.
If any \(Q_r\) is constant, a scalar suffices.
Otherwise keep one polynomial \(Q_{r_0}\) and reduce the coefficients of the others modulo \(Q_{r_0}\).
This preserves the identity by adjusting the coefficient of \(Q_{r_0}\).
The other coefficients have degrees below \(\deg Q_{r_0}\), so after subtracting their products from one and dividing by \(Q_{r_0}\), the remaining coefficient has degree at most \(K\) if nonzero.

From the displayed list select a basis of its rational span and a nonsingular square minor of the corresponding coefficient columns in degrees \(0,\ldots,2K\).
Its integer determinant \(D_1\) has
\[
                    0<|D_1|\le(2K+1)!\,(2^K e^J)^{2K+1}
\]
by expansion.
Solving on those rows and multiplying by \(D_1\) expresses the constant \(D_1\) as an integer combination of the selected polynomials.
The equality holds on all rows since one belongs to their span.
By (1), \(D_1\) is nonzero modulo \(p\), so the \(\bar Q_r\) have no common zero over \(\overline{\mathbb F}_p\).

<a id="multiplicity"></a>
## Multiplicities in characteristic \(p\)

Put \(h=|\mathcal R|\).
If a point \(\eta\in\Lambda\) had multiplicity at least \(h\) in \(\bar P\), then (9) would give
\[
                \sum_{r\in\mathcal R} r^i\eta^r\bar Q_r(\eta^p)=0
                                      \qquad(0\le i<h)
\]
by applying \((X\,d/dX)^i\) at \(\eta\), with the zeroth power interpreted as the identity.
Each differentiation lowers the vanishing order by at most one, and \(\bar Q_r(X^p)\) has derivative zero.
The powers of the distinct indices \(r\) form a nonsingular matrix over \(\mathbb F_p\), since its transpose evaluates polynomials of degree less than \(h\) at \(h\) distinct points.
As \(\eta\ne0\), the \(\bar Q_r\) would vanish simultaneously at \(\eta^p\), a contradiction.
This proves (2) and the multiplicity bound.

<a id="coset"></a>
## A fixed subsum on a collection of cosets

For (3) work with the original \(F\) of (8) without using (1).
Choose an integer \(a\) with
\[
         1\le a\le B^{t-1},\qquad
         \operatorname{dist}(a e_i/T,\mathbb Z)\le1/B
                              \quad(1\le i<t).
\]
Indeed, place the vectors of fractional parts of \(j(e_1,\ldots,e_{t-1})/T\), \(0\le j\le B^{t-1}\), in the \(B^{t-1}\) half-open boxes of side \(1/B\) in the unit cube.
The difference of two indices in the same box works.
Let \(c=\gcd(a,T)\), \(M=T/c\) and \(a_0=a/c\).
If \(M\le W\) then \(T\le W B^{s-1}\), giving (3).

Suppose \(M>W\).
The group \(U_T\) has \(T\) distinct elements since \(p\nmid T\), and its subgroup \(U_M\) has \(M\) elements.
Split \(\omega U_T\) into \(c\) cosets of \(U_M\).
For a coset with representative \(\eta\), parametrize its elements as \(\eta z^{a_0}\) for \(z\in U_M\).
This is a bijection by \(\gcd(a_0,M)=1\).
Choose one integer representative for each residue \(a_0 e_i\bmod M\) in \([-M/B,M/B]\), taking the same representative for repetitions and zero for residue zero.
Such representatives exist by the choice of \(a\).
With these exponents, the restriction of \(\bar F(\eta z^{a_0})\) to \(U_M\) has an expression as a Laurent polynomial of span at most \(2M/B\).
If that polynomial is nonzero it has at most \(2M/B\) distinct zeros on \(U_M\).
All such cosets together contribute at most \(2T/B\) points to \(\Lambda\) since \(P\mid F\).

When the Laurent polynomial is zero, its coefficient at zero vanishes.
Thus the single integer subsum
\[
                      A(X)=\sum_{i:M\mid e_i} c_i X^{e_i}
\]
satisfies \(\bar A(\eta)=0\) and vanishes on the whole coset after reduction.
The same \(A\) works for every such coset.
It is nonempty since \(e_0=0\).
If \(A=F\), then \(F\) is a polynomial in \(X^M\) of degree in that variable at most \(dW/M<d\), contradicting the degree of \(\alpha^M\).
Hence \(A\) is proper and \(A(\alpha)\ne0\).

<a id="norm"></a>
## The resultant at all the selected points

Let \(b\) be the number of distinct points of \(\Lambda\) on the cosets where the Laurent polynomial was zero.
The integer determinant of multiplication by \(A\) on \(\mathbb Z[X]/(P)\) is \(\prod_{P(\gamma)=0} A(\gamma)\), since evaluation at the distinct complex roots diagonalizes this multiplication after scalar extension.
It is nonzero by minimality.
Modulo \(p\) the nullity is at least \(b\).
Indeed the multiples of \(\bar P/\gcd(\bar P,\bar A)\) in the quotient lie in the kernel and their dimension is the degree of the gcd, which is at least \(b\).
Lift a basis containing a basis of the kernel to integer columns.
Their determinant is prime to \(p\), and at least \(b\) image columns are divisible by \(p\).
This proves divisibility of the original determinant by \(p^b\), as in the [discriminant calculation of C992 v10](Yin_C_G0992_v10.md#loss).
At the complex roots the bound \(|A(\gamma)|\le e^J\max(1,|\gamma|)^w\) gives
\[
                     b\log p\le dJ+w\mu\le s dJ .
\]
Together with the other cosets this proves (3).

<a id="sequence"></a>
## Passing to growing degrees

Under (4), \(W\le(\log d)^{o(1)}\) and \(K\le W\) for \(p>d\).
In particular \(K<d\) eventually.
The logarithm of the right side in the second condition of (1) is at most
\[
           (2K+1)\big(\log(2K+1)+K\log2+J\big)
                   \le(\log d)^{o(1)}<\log p
\]
eventually.
Set \(B=\lceil\exp((\log d)^{1-\delta/2})\rceil\).
Then \((s-1)\log B=o(\log d)\), so \(WB^{s-1}\le d^{o(1)}\).
Also \(2T/B=o(d/\log d)\) in the stated range.
Now (2)–(3) give (5).
Division by the lower bound for \(|\Lambda|\) gives the assertions on unions.

<a id="presentation"></a>
## Finding the required relation from a signed integral

For (6) shift both entries so that \(G,D\) are ordinary polynomials and their joint minimum exponent is zero.
They are coprime over the integers and \(G/D\) has every root of \(P\) as a pole.
If \(\mu\le1\), apply [C147 v295, (3)](Yin_C_G0147_v295.md#balance) with the identity matrix and all nonzero nontorsion poles selected with their full orders.
The selection contains the roots of \(P\), since a root of unity would force \(\mu=0\) by irreducibility and monicity.
The primitive polynomial of the selection divides \(D\) over the integers, and its total measure is at most \(m(D)=\mu\) by nonnegativity on the complementary integer factor.
Consequently
\[
                            \mu\gg e^{-36H} .                           \tag{10}
\]
This also holds for \(\mu>1\) since \(H\ge m(D)>0\).
This use of the pole estimate retains its recorded source qualifications, including the [Voutier input at statement depth](../audits/literature/Vou96/Yin_U001.md#height) in the [one-dimensional step of the order estimates](Yin_C_G0147_v287.md#lower).

Apply the simultaneous presentation of [C147 v310, (8)](Yin_C_G0147_v310.md#rounding) with the [integrality and coefficient conclusions of C147 v293, (4)–(5)](Yin_C_G0147_v293.md#upper) at the identity matrix.
The multiplier is a nonzero integer polynomial because the entries are coprime.
The denominator after multiplication is thus an integer multiple of \(P\) with at most \(s\) terms and length at most \(e^J\) for some
\[
              \log s\ll e^{8H},\qquad J\ll e^{8H}.
\]
Indeed the maximum coefficient bound in (5) there uses \(m(D)=\mu\le H\), so its logarithm is \(O(1+H)\), and multiplication by the number of terms in the length estimate adds at most \(O(e^{8H})\) to this logarithm.
By (6),
\[
                 e^{8H}\le(\log\log d)^{1-8\epsilon}
                                  =o(\log\log d).
\]
Together with (10), this proves (4).

Finally, suppose (7) fails.
Along a subsequence \(I(E/(p C))\le(1/8-2\epsilon)\log\log\log d\) for some \(0<\epsilon<1/16\).
By [C1028 v1, (3)](Yin_C_G1028_v1.md#statement), the fraction
\[
                 \frac{(PE-CR)/p}{PC}
\]
has integral numerator and retains all poles at the roots of \(P\).
The integral of the logarithm of the maximum modulus of the two entries is \(\mu+I(E/(p C))+O(1)\).
Divide out the common integral Laurent gcd.
The height cannot increase because the removed factor has nonnegative measure.
The resulting denominator still contains \(P\), and its measure remains exactly \(\mu\), since the original denominator \(PC\) has measure \(\mu\).
These divisions use primitive divisibility as above.
The [record reduction in C1028 v1](Yin_C_G1028_v1.md#support) gives the required full power degrees, with its source scope unchanged.
Since \(\mu\to0\), the reduced pair satisfies (6) on a tail, contradicting (5) for the proposed cover.
This proves (7).

<a id="limits"></a>
## What a cover must provide

The argument gives a lower bound for the signed cost under a restriction on the orders or cosets needed to cover the actual set of distinct reduced roots.
For example one may take a single period in the displayed range if every reduced root has that period.
An arbitrary presentation may have much longer periods.
The finite estimates above do not bound such periods from above or assert that a uniformly inexpensive correction exists.

## Assessment history

### Decision multiplicities-and-cosets

| Field | Value |
| --- | --- |
| date | 2027-01-01T11:56 |
| status | proved |
| reason | I accept (1) through (7) after R3296 and R3297. Power degrees permit removal of the shared polynomial in the p-th powers before reduction. The determinant for the remaining coefficients is small enough to preserve coprimality at the selected prime. For the separate coset estimate a single proper subsum works on all the exceptional subgroups in the grid, with no multiplicity hypothesis. The cost bound (7) still requires the cover of the reduced roots. I retain the reported source scopes. R3296 directly checked the two arguments used from C147 v199, whose original digest in R1473 remains unmatched. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1028 v4](#statement) | Multiplicity bound with the stated size test, unconditional estimate for a single coset in the finite setup and the consequences for sparse multiples and signed corrections. |
| argument | [Growing degrees](#consequences) | Uniform coverage estimates and the conditional lower bound for signed integrals. |
| argument | [Width](#subsum) | A minimal relation and its consecutive gaps. |
| argument | [Removal of a common divisor](#common) | Power degrees and a determinant preserving a polynomial combination modulo the prime. |
| argument | [Distinct roots](#multiplicity) | Vandermonde matrix in the residual exponents. |
| argument | [Single subsum](#coset) | Parameterization, exceptional points and properness. |
| argument | [Resultant](#norm) | Divisibility and the simultaneous bound on all selected points. |
| argument | [Asymptotic range](#sequence) | Size of the determinant and choices of the approximation parameter. |
| argument | [Source of a short relation](#presentation) | Sparse integral multiplier, Mahler measure and the signed estimate. |
| argument | [Scope](#limits) | Need for a cover by groups of the required size. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [JT26](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) | Norm over the full orbit of a monic polynomial. |
| dependency | [../audits/literature/Hun74/readme.md](../audits/literature/Hun74/readme.md#primitive-products) | Integral quotients after primitive division. |
| dependency | [C992 v10](Yin_C_G0992_v10.md#loss) | Determinant argument at reduction. |
| dependency | [C147 v295](Yin_C_G0147_v295.md#balance) | Whole nontorsion pole selection with identity matrix. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Individual degree lower bound at statement scope. |
| dependency | [C147 v287](Yin_C_G0147_v287.md#lower) | Use in the dimension one case. |
| dependency | [C147 v310](Yin_C_G0147_v310.md#rounding) | Bound on the number of exponents. |
| dependency | [C147 v293](Yin_C_G0147_v293.md#upper) | Coefficient and integrality conclusions for the same multiplier. |
| dependency | [C1028 v1](Yin_C_G1028_v1.md#statement) | Retention of poles and the signed comparison. |
| dependency | [C1028 v1](Yin_C_G1028_v1.md#support) | Strict records and their full power degrees. |
| support | [C345 v204](Yin_C_G0345_v204.md#orders) | Minimal relation and gaps. |
| support | [C992 v27](Yin_C_G0992_v27.md#period) | Approximation on a cyclic group. |
| support | [C147 v199](Yin_C_G0147_v199.md#separation) | Rechecked analytic normalization. |
| support | [C147 v199](Yin_C_G0147_v199.md#entropy) | Entropy argument rechecked in R3296. |
| review | [R3296](../audits/reviews/Yin_R_G3296_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3297](../audits/reviews/Yin_R_G3297_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-multiplicities-and-cosets)
