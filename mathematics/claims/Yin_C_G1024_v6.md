---
author: Yin
---

# A uniform gap for products of two points for every trinomial in the family

<a id="origin"></a>
## Accounting for all inverse images

On 1 January 2027 UTC I combined the two height arguments and the degree estimate for Sheng Yin in [S90](../strategies/Yin_S_G0090.md#mechanism) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
I include the integral polynomials for the reduced maps, since the common roots of a trinomial and its reversal can otherwise create extraneous pairs.
The short arc estimate also gives an upper bound proportional to the actual degree of each factor.

<a id="statement"></a>
## The products and their integer polynomials

For integers \(b\ge3,\ 1\le a<b,\ r\ge1\) set
\[
  B(X)=X^b-X^a-1,\qquad B^*(X)=1-X^{b-a}-X^b,\qquad N=r(2b+1)-2 .
\]
Let \(D\) be the monic gcd of \(B,B^*\) over \(\mathbb Q\), let \(A=B/D\), and use \(A^*(X)=X^{\deg A}A(1/X)\).
Put
\[
    n=b+1+\deg A,\qquad G(X)=X^{b+1}A(X)/A^*(X),\qquad f(z)=G(z^r)/z .
\]
Consider nonzero complex \(x,y,u\) satisfying
\[
      A^*(x)A^*(y)\ne0,\qquad G(x)=G(y)=u,\qquad xy=u^r.            \tag{1}
\]
The possible values of \(u\) are exactly the products \(u=zw\) for which \(f(z)=w,\ f(w)=z\) with both points finite and nonzero.
The points can coincide.

Write \(X_1,\ldots,X_n\) for the roots of \(X^{b+1}A(X)-tA^*(X)\) counted with multiplicity.
For \(\epsilon=-1\) let \(I_\epsilon\) consist of all \(i<j\) and for \(\epsilon=1\) take all \(i\le j\), with indices in \(\{1,\ldots,n\}\).
Set
\[
 \begin{split}
       m_\epsilon&=n(n+\epsilon)/2,\qquad
       d_\epsilon=(n+\epsilon)(rn-2)/2,\\
       P_\epsilon(t)&=
       t^{-(n+\epsilon)}
                \prod_{(i,j)\in I_\epsilon}(t^r-X_iX_j).
 \end{split}                                                        \tag{2}
\]
Both \(P_\epsilon\) are monic integral of degree \(d_\epsilon\), with constant term \((-1)^{m_\epsilon}\).
They satisfy
\[
       t^{d_\epsilon}P_\epsilon(1/t)=(-1)^{m_\epsilon}P_\epsilon(t).
\]
The root set of \(P_1\) is exactly the set of products in (1).
The polynomial \(P_{-1}\) requires two distinct positions in the fiber list, which can still give coincident values.

Use the [absolute logarithmic Weil height and total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), with
\[
 m(p_u)=[\mathbb Q(u):\mathbb Q]h(u),\qquad
 m\left(c\prod_i(t-u_i)\right)=\log|c|+\sum_i\log\max(1,|u_i|).
\]
Here \(p_u\) denotes the primitive integer minimal polynomial of an algebraic number \(u\) with positive leading coefficient.
We write \(P_\epsilon\) only for the two polynomials (2).
Use natural logarithms and count every root with its multiplicity.

There is an absolute constant \(c_0>0\) such that every nontorsion product in (1) is an algebraic unit of degree \(d\) with
\[
       \boxed{\quad d\ge br/800>N/2000,\qquad
                     c_0\le Nh(u)<300.\quad}                         \tag{3}
\]
In particular let \(H\) be any monic integral divisor of either polynomial (2) and let \(d_+(H)\) be the total degree of its noncyclotomic factors counted with multiplicity.
Then
\[
 \boxed{\quad
   \frac{c_0 d_+(H)}N\le m(H)\le\frac{300d_+(H)}N,\qquad
                m(H)>0\ \Longrightarrow\ m(H)>c_0/2000 .
       \quad}                                                       \tag{4}
\]
No condition on the common divisor of the exponents is imposed.

<a id="cancellation"></a>
## Removing the common polynomial

If \(s\) is a common root put \(Z=s^b,\ W=s^a\).
We have \(Z-W=1\) and \(1-Z/W-Z=0\).
Thus \(W^2+W+1=0\) and \(|s|=1\).
The roots of \(D\) are nonreal, since \(B(1),B(-1)\ne0\).
They occur in complex conjugate pairs with product one.
Consequently \(D\) has even degree and is reciprocal with constant term one, including when \(D=1\).
The monic factors \(A,D\) are integral by the [primitive product lemma](../audits/literature/Hun74/readme.md#primitive-products), since the primitive integer factors obtained by clearing denominators have product equal to \(B\) up to sign and so have leading coefficients of absolute value one.
Now \(A^*=B^*/D\) is coprime to \(A\), has constant term one and leading coefficient \(-1\).
In particular \(n=2b+1-\deg D\) is odd.

For \(t\ne0\) the polynomial defining the fiber is monic of degree \(n\), with product of roots \(t\).
All roots are nonzero and none is a pole of \(G\).
Its roots for \(1/t\) are their reciprocals with multiplicity, by the reversal formula.
Also the equations of a cycle give (1) with \(x=z^r,\ y=w^r\).
Conversely take any \(z^r=x\) and put \(w=u/z\).
Then \(w^r=y\), and both equations of the cycle hold.

<a id="integrality"></a>
## Constant, leading term and repeated positions

Write \(J_\epsilon(t)\) for the product in (2) before division.
It belongs to \(\mathbb Z[t]\) by integral symmetry in the list of roots, as in [C1024 v1](Yin_C_G1024_v1.md#fibers).
Indeed in each homogeneous part in the roots the largest lexicographic monomial has decreasing exponents in the weak sense.
Subtracting the appropriate multiple of the product of elementary symmetric polynomials with the successive differences as powers, using zero after the last exponent, removes that monomial.
The process terminates at fixed total degree.
The elementary symmetric polynomials are signed coefficients of the monic fiber polynomial.

As \(|t|\to\infty\) each root is \(O_b(|t|^{1/(b+1)})\).
For large \(|X|\) this follows directly from \(|G(X)|/|X|^{b+1}\to1\), and bounded roots satisfy the same estimate.
Thus \(X_iX_j=o(|t|^r)\), including on the diagonal, so \(J_\epsilon\) is monic of degree \(rm_\epsilon\).
Each index contributes \(n+\epsilon\) times in the product of the pair products, with an occurrence on the diagonal counted twice.
Consequently
\[
 \begin{split}
    \prod_{(i,j)\in I_\epsilon}X_iX_j&=t^{n+\epsilon},\\
    J_\epsilon(1/t)&=
       (-1)^{m_\epsilon}t^{-rm_\epsilon-(n+\epsilon)}J_\epsilon(t).
 \end{split}
\]
Comparison at infinity shows that the order at zero of \(J_\epsilon\) is exactly \(n+\epsilon\), with first coefficient \((-1)^{m_\epsilon}\).
Division gives all the assertions about (2), including the root sets by evaluating at \(t\ne0\).
Repeated positions are treated exactly as specified in \(I_\epsilon\).

<a id="uniform"></a>
## A uniform constant on the closed interval

Every product in (1) is an algebraic unit by (2), and the fiber polynomial shows that the two arguments are algebraic.
If \(D(x)=0\), then \(|\sigma x|=1\) at every embedding.
Since \(A^*(x)\ne0\), the formula for \(G\) gives \(|\sigma u|=1\) at every embedding as well.
Such a unit is torsion by the [zero measure characterization](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
The same reasoning applies to \(D(y)=0\).
Thus every nontorsion product in (1) satisfies the original equations with \(B^*(x)B^*(y)\ne0\).

For every irrational \(\rho\in(0,1)\) use the first inequality of [C1024 v3, (2)](Yin_C_G1024_v3.md#statement).
For every rational \(\rho\in[0,1]\) use the first inequality of [C1024 v4, (2)](Yin_C_G1024_v4.md#statement).
In each case \(Nh(u)\) is bounded below by a positive constant on an open neighborhood of \(\rho\) for the ratio \(a/b\), uniformly in \(r\).
The constants work also for coincident arguments.
Take a finite subcover of the closed interval and let \(c_0\) be the minimum of its finitely many constants.
Equivalently, failure of a uniform bound would give a sequence with \(Nh(u)\to0\) and a subsequence with \(a/b\) converging to a point of the closed interval, contradicting its neighborhood bound.

Now apply [C1024 v5, (2)](Yin_C_G1024_v5.md#statement) for the degree.
Its [second moment estimate](Yin_C_G1024_v5.md#degree) gives
\[
             \big(\mathbb E(\log|\sigma u|)^2\big)^{1/2}
                           \le 2\sqrt{16000}/(br)
\]
for the uniform average over embeddings.
Since \(u\) is a unit the mean logarithm is zero, so \(h(u)\) is half the mean absolute logarithm.
Cauchy–Schwarz and \(N\le(7/3)br\) give \(Nh(u)\le(7/3)\sqrt{16000}<300\).
This proves (3).
The use of the degree estimate here avoids both earlier applications of the separate house theorem to pass to total measure.

<a id="divisors"></a>
## From the products to the individual factors

All irreducible factors of the two monic polynomials have monic integral representatives and unit roots in the algebraic sense.
Their torsion roots contribute zero, and every other irreducible factor of degree \(d\) contributes \(d h(u)\) for any of its roots.
Summing (3) with the actual multiplicities proves the two bounds in (4).
If the measure is positive, at least one of these degrees exceeds \(N/2000\).
This gives the strict positive lower bound.

For \(a=1,\ b=3\) and odd \(r\), [the real cycle in C1024 v1](Yin_C_G1024_v1.md#trinomial) gives a nontorsion product from different arguments.
Indeed the above common root calculation would require \(s^3=s+1\) with \(s^3=1\) for a primitive cube root \(s\), so there is no cancellation.
At \(x=y=u=1\) equation (1) always holds and contributes a torsion root of \(P_1\).
The constant in (3) is existential.
No construction here gives a representation of an arbitrary small positive measure by the products (1) or the divisors in (4).

## Assessment history

### Decision uniform-gap-on-reduced-products

| Field | Value |
| --- | --- |
| date | 2027-01-01T10:06 |
| status | proved |
| reason | I accept (1) through (4) and the examples after R3262 and R3263. Cancellation introduces no nontorsion exceptions because every common root has modulus one at all embeddings and the product is a unit. The pair counts keep both conventions for repeated positions. The local height results give a finite cover of the closed interval. The degree bound and second moment give the lower and upper comparisons on the actual irreducible factors, without using the house theorem in that passage. The attribution raised in R3263 is supplied by the existing inspection of Milne, Theorem 5.36, also proving the integral symmetric polynomial step used in v1. This closes the tested trinomial construction at arbitrary ratios and leaves unrestricted Lehmer open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1024 v6](#statement) | Reduced integral product polynomials for the two choices of positions, uniform scaled height, lower degree and comparison of total measure with the actual noncyclotomic degree. |
| argument | [Common roots](#cancellation) | Reciprocal common polynomial, reduced map and both directions of the cycle equations. |
| argument | [Integer polynomials](#integrality) | Integral symmetric expressions, multiplicities and the two ends of the product. |
| argument | [Bounds on the closed interval](#uniform) | Canceled points, finite cover and second moment at the actual degree. |
| argument | [Total measure](#divisors) | Every noncyclotomic factor with multiplicity and two boundary tests. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height versus total measure and the zero case. |
| dependency | [../audits/literature/Hun74/readme.md](../audits/literature/Hun74/readme.md#primitive-products) | Gauss lemma over the integers. |
| dependency | [C1024 v1](Yin_C_G1024_v1.md#fibers) | Integral symmetric polynomial calculation before removing the origin. |
| dependency | [C1024 v1](Yin_C_G1024_v1.md#trinomial) | Real example with two distinct arguments. |
| dependency | [C1024 v3](Yin_C_G1024_v3.md#statement) | Scaled height on the neighborhoods of irrational interior points. |
| dependency | [C1024 v4](Yin_C_G1024_v4.md#statement) | Scaled height on the neighborhoods of rational points and both endpoints. |
| dependency | [C1024 v5](Yin_C_G1024_v5.md#statement) | Lower bound for the degree of the product. |
| dependency | [C1024 v5](Yin_C_G1024_v5.md#degree) | Uniform second moment. |
| support | [../audits/literature/Mil22/readme.md](../audits/literature/Mil22/readme.md#symmetric) | Attribution of the direct symmetric polynomial argument to Theorem 5.36 on printed page 100. |
| review | [R3262](../audits/reviews/Yin_R_G3262_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3263](../audits/reviews/Yin_R_G3263_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-uniform-gap-on-reduced-products)
