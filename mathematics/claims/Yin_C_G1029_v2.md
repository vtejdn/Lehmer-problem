---
author: Yin
---

# Which numerators survive the removal of auxiliary poles by differentiation?

<a id="origin"></a>
## Allowing coefficients of arbitrary degree

On 1 January 2027 UTC I investigated [the differential construction in S95](../strategies/Yin_S_G0095.md#mechanism) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The proposed use of two derivatives requires a simultaneous choice of the auxiliary polynomial and two integral coefficients.
I determine the obstruction to obtaining a particular numerator up to a binomial multiplier when the coefficient degrees are free.
I also test the size of the first nonconstant Taylor coefficient in the second order case, where degree counting gives no obstruction at large degrees.

<a id="statement"></a>
## An inclusion in both directions and its cost

Use natural logarithms, probability arclength \(\nu\) on the circle and total logarithmic Mahler measure as in [Den09, arXiv 0905.0604v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial count roots with multiplicities in
\[
 m\left(b\prod_i(X-z_i)\right)=\log|b|+\sum_i\log\max(1,|z_i|)
           =\int\log\left|b\prod_i(X-z_i)\right|\,d\nu .
\]
This uses the [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, TIFR electronic edition, Part I, Section 1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including zeros on the circle.
A Laurent shift leaves the measure unchanged.

Let \(P\in\mathbb Z[X]\) be monic irreducible of positive degree with \(P(0)=1\) and \(m(P)>0\).
Let \(A\in\mathbb Z[X]\) be monic squarefree with \(A(0)=1\), relatively prime to \(P\) over the rationals.
Take positive integers \(h,n\) with \(m_0=nh>1\) and assume \(n\mid\theta A\) coefficientwise, where \(\theta=X\,d/dX\).
Set
\[
   Z=X^{-m_0}A/P^n,\qquad G_j=\frac{\theta^j Z}{nZ}\quad(j\ge1),
     \qquad F_1=P\frac{\theta A}{n}-(hP+\theta P)A.                       \tag{1}
\]
In particular \(F_1(0)=-h\).
Write
\[
 F_1=\pm c\prod_i Q_i^{a_i},\qquad
             \Delta_r=c\prod_i Q_i^{\max(a_i-r+1,0)}
                                  \quad(r\ge1),                         \tag{2}
\]
where \(c\) is the positive content and \(Q_i\) are the distinct primitive irreducible nonconstant factors with positive leading coefficients.
The empty product is one.

For a number field \(K\), let \(\mathcal R_K=\mathcal O_K[X,X^{-1}]\), where \(\mathcal O_K\) is the ring of algebraic integers in \(K\).
Let \(\mathcal Y_r(K)\) be the set of Laurent polynomials \(Y\) over \(K\) admitting
\[
                   Y/P^r=\sum_{j=1}^r B_j G_j,\qquad
                         B_j\in\mathcal R_K.                           \tag{3}
\]
Equivalently the sum must be regular away from zero, infinity and the roots of \(P\), since its order at each such root of \(P\) is at worst a pole of order \(r\).
There exists a positive integer \(T\), depending only on \(P,A,h,n,r\), such that for every \(K\)
\[
 \boxed{\quad
     (X^T-1)\Delta_r\mathcal R_K
             \ \subseteq\ \mathcal Y_r(K)
             \ \subseteq\ \Delta_r\mathcal R_K .\quad}                  \tag{4}
\]
At a root \(\alpha\) of \(P\), the order of the pole in (3) is exactly \(r\) if and only if \(B_r(\alpha)\ne0\).
Both \(\Delta_r\) and \(X^T-1\) are nonzero at every root of \(P\).

For integral \(Y\) write
\[
       H_r(Y)=T(Y,P^r)
          =\mathbb E_\sigma\int\log\max\{|Y^\sigma|,|P|^r\}\,d\nu ,
\]
using the [height and extension convention of C904 v313](Yin_C_G0904_v313.md#places).
This \(T(Y,P^r)\) is a height, while \(T\) in (4) is an exponent.
The average is uniform over all embeddings of \(K\) in \(\mathbb C\), with both members of each complex pair counted.
The finite contribution vanishes by integrality and monicity of \(P\).
Let \(b_r(K)\) be the infimum of \(H_r(Y)\) over \(\mathcal Y_r(K)\) with \(Y\) nonzero at every root of \(P\), and \(a_r(K)\) the corresponding infimum for \(\Delta_r\mathcal R_K\) under the same restriction.
Then
\[
 \boxed{\quad
   \max\{r\,m(P),m(\Delta_r)\}\le a_r(K)\le b_r(K)
                                    \le a_r(K)+\log 2 .\quad}          \tag{5}
\]
The three comparisons hold also on taking infima over all number fields.
They apply equally when the allowed coefficients \(B_j\) and the numerators in both infima must be ordinary polynomials of unrestricted degree.
When \(F_1\) is primitive and squarefree, \(\Delta_r=1\) for \(r\ge2\).
In that case (5) compares the differential infimum with the infimum for arbitrary integral numerators retaining all the prescribed poles.

<a id="endpoint"></a>
## The first change from the leading term at zero

For \(r=2\) write \(B=B_2,C=B_1\), and take any nonzero pair producing a Laurent polynomial \(Y\) by (3).
Let \(u\ge1\) be the first positive index of a nonzero Taylor coefficient of \(A/P^n\) at zero, and set
\[
             v=\frac un [X^u]\, (A/P^n).
\]
Such an index exists by coprimality and \(\deg P>0\).
Then \(v\) is a nonzero rational integer.
For the coefficient maximum at each embedding write \(M_{B,\sigma}=\max_i|\sigma([X^i]B)|\), using zero for the zero polynomial and likewise for \(C\).
Put
\[
   D=\mathbb E_\sigma\log\big(1+h(m_0M_{B,\sigma}+M_{C,\sigma})\big).
\]
For \(u\ne m_0\) one has the degree-free estimate
\[
  \boxed{\quad
     H_2(Y)\ \ge\
        \min\{\log h,\ \log(|u-m_0|\,|v|)-D\} .\quad}                   \tag{6}
\]
Here \(H_2\) denotes \(H_r\) at \(r=2\), with the maximum at each point.

For example, consider parameters \(N\to\infty\), \(N/2\le m_0\le N\) and \(h=m_0/n\to\infty\).
Suppose uniformly over all embeddings that
\[
    \|B^\sigma\|_2=O(nN^{3/2}),\qquad
    \|C^\sigma\|_2=O(nN^{5/2}),\qquad
    \left|\frac{[X]A}{n}-[X]P\right|\ge N^4,                          \tag{7}
\]
with Euclidean coefficient norms.
Then \(H_2(Y)\ge\log h\) for all sufficiently large \(N\), without a bound on either degree.
In the last inequality \([X]A\) and \([X]P\) denote the linear coefficients.
If \(A\equiv W^2\bmod p\) with \(W(0)=1\) modulo an odd prime \(p>N^{12}\), all but at most \(2\lfloor N^4\rfloor+1\) choices for the linear coefficient of \(W\) in \(\mathbb F_p\) force this last inequality, assuming \(p\nmid n\).
The assertion applies to every admissible lift of each such choice.
It makes no assumption that all choices are attainable.

<a id="recursion"></a>
## The common divisor of all differentiated rows

Direct differentiation gives
\[
  G_j=\frac{F_j}{P^j A},\qquad
  F_{j+1}=P\theta F_j-\big((n+j)\theta P+m_0P\big)F_j .                \tag{8}
\]
Indeed (1) gives the formula at \(j=1\).
In \(\theta G_j+n G_1G_j=G_{j+1}\) the derivative of \(1/A\) cancels the term with \(\theta A\) from \(nF_1\).
This gives (8) and integrality by induction.

For \(P(\alpha)=0\) we have
\[
  F_1(\alpha)=-\theta P(\alpha)A(\alpha)\ne0,\qquad
  F_{j+1}(\alpha)=-(n+j)\theta P(\alpha)F_j(\alpha)\ne0 .
\]
The root is nonzero and simple.
Thus at that root \(G_j\) has pole order exactly \(j\), proving the claim about \(B_r\).
At a zero \(\lambda\) of \(A\), \(F_1(\lambda)=P(\lambda)\theta A(\lambda)/n\ne0\) by squarefreeness.
In particular \(F_1\) is coprime to \(PA\) over the rationals.

We claim that the gcd of the integer polynomials
\[
                       P^{r-j}F_j,\qquad 1\le j\le r                  \tag{9}
\]
is \(\Delta_r\) up to sign, including content.
Each row has content divisible by \(c\) by (8), and the first has content \(c\) by [Hun74, Lemma III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products).
The first row restricts every possible common nonconstant factor to \(P\) or some \(Q_i\), and the last row excludes \(P\).
At every root of \(Q_i\), the order of \(F_1\) equals \(a_i\), since irreducible polynomials in characteristic zero are separable.
While that order is positive, application of (8) lowers it by exactly one.
In fact the derivative has order one less because the root is nonzero, its leading term is multiplied by a nonzero value of \(P\), and the other term has at least the old order.
Once the order reaches zero the minimum over the rows seen so far stays zero.
This proves the claim and also shows that \(\Delta_r\) is coprime to \(PA\) over \(\mathbb Q\).

<a id="necessity"></a>
## Dividing over the coefficient ring

For a representation as in (3),
\[
                 A Y=\sum_{j=1}^r B_j P^{r-j}F_j .                   \tag{10}
\]
The right side has coefficients in \(\mathcal O_K\).
Multiplying by a sufficiently large power of \(X\) makes the quotient ordinary.
Monic division by \(A\) then gives \(Y\in\mathcal R_K\).

Since \(\Delta_r\) divides each row of (9) in \(\mathbb Z[X]\), we have \(A Y=\Delta_r U\) with \(U\in\mathcal R_K\).
Coprimality over the field gives a Laurent polynomial \(H=Y/\Delta_r\) over \(K\).
In fact \(A H=U\) and again monic division gives \(H\in\mathcal R_K\).
This proves the right inclusion of (4), including divisibility by the content of \(F_1\).

<a id="finite"></a>
## A binomial in the ideal after division

Put \(\mathcal R=\mathbb Z[X,X^{-1}]\) and take the ideal \(\mathfrak a\) in \(\mathcal R\) generated by the \(r\) rows of (9) divided by \(\Delta_r\).
Its generators are relatively prime as a list in \(\mathbb Z[X]\).
By the Euclidean algorithm over the rationals and clearing denominators, \(\mathfrak a\) contains a positive integer \(D_0\).
For each prime \(p\mid D_0\), some generator is nonzero modulo \(p\) by the content calculation.
Thus \(S=\mathcal R/\mathfrak a\) has \(S/pS\) finite.
Indeed a nonzero Laurent polynomial over \(\mathbb F_p\) can be shifted to an ordinary polynomial with invertible constant term.
If that polynomial is constant the quotient is the zero ring.
Otherwise its relation expresses \(X^{-1}\) by nonnegative powers and all large powers by powers below the degree.

List the prime factors of \(D_0\) with multiplicity as \(p_1,\ldots,p_e\).
Then \(S\) is finite by the filtration
\[
           S\supseteq p_1S\supseteq\cdots\supseteq
                               p_1\cdots p_e S=0 .
\]
Each successive additive quotient is an image of \(S/p_iS\) by multiplication by the preceding product.
If \(D_0=1\) then \(S=0\) directly.
Two nonnegative powers of \(X\) therefore coincide in \(S\), so \(X^T-1\in\mathfrak a\) for some \(T>0\), by invertibility of \(X\).

For every \(H\in\mathcal R_K\), multiply the identity expressing this binomial in the divided rows by \(A H\Delta_r\).
Equation (10) holds with \(Y=(X^T-1)\Delta_r H\) and integral Laurent coefficients \(B_j\).
This proves the left inclusion of (4).
The binomial cannot vanish at a root of \(P\), since irreducibility, monicity and a torsion root would force \(m(P)=0\).
Thus the construction retains all required pole orders whenever \(H\) is nonzero at all those roots.

<a id="height"></a>
## Passing to the two infima

The choice \(H=1\) in the preceding construction makes both infima finite.
Each cost is at least \(r\,m(P)\).
For a nonzero integral Laurent multiple \(Y=\Delta_r H\), we have
\[
     H_r(Y)\ge \mathbb E_\sigma m(Y^\sigma)
          =m(\Delta_r)+\mathbb E_\sigma m(H^\sigma)\ge m(\Delta_r).
\]
Indeed the mean logarithm of the modulus of the leading coefficient of \(H\) across embeddings is nonnegative by its nonzero integral norm, and the root contributions are nonnegative.
The product formula here has the [same normalization as for the pair](Yin_C_G0904_v313.md#places).
Use (4) and \(|X^T-1|\le2\) on the circle to obtain the two remaining comparisons in (5).
For ordinary polynomial coefficients, multiply all \(B_j\) and \(Y\) in (10) by a common monomial clearing the negative exponents.
This preserves the height and all orders under consideration.
The same shift argument works for the multiples of \(\Delta_r\) since \(\Delta_r(0)\ne0\).

<a id="change"></a>
## Comparing the lowest coefficients

Normalize the nonzero pair \(B,C\) by a common Laurent shift so that the minimum exponent in their combined support is zero.
Write \(b_i,c_i\) for the resulting coefficients.
The accompanying \(Y\) is regular at zero by (1), (3) and \(P(0)=1\), and its height is unchanged.
The series of \(A/P^n\) is integral at zero.
By definition of \(u\),
\[
 \begin{aligned}
           G_1&=-h+v X^u+O(X^{u+1}),\\
           G_2&=m_0 h+(u-2m_0)v X^u+O(X^{u+1}).
 \end{aligned}
\]
The first expansion follows by logarithmic differentiation, and (8) gives integrality of its series since \(PA\) has constant term one.
The second follows from \(G_2=\theta G_1+nG_1^2\).
Here the error notation concerns formal power series.

If \(m_0 b_i-c_i\ne0\) at some \(0\le i<u\), take the first such index.
The lowest term of \(Y\) is then \(h(m_0 b_i-c_i)X^i\), since the same holds for \(Y/P^2\).
The root formula bounds the measure at each embedding below by the logarithm of the modulus of this coefficient, by applying the constant term bound after removing \(X^i\).
The integral norm of \(m_0 b_i-c_i\) is nonzero, giving \(H_2(Y)\ge\log h\).

Otherwise \(c_i=m_0 b_i\) up to \(i=u-1\).
In particular \(b_0\ne0\) by our normalization.
The coefficients of \(Y\) below \(u\) vanish, and
\[
 a_u=[X^u]Y=h(m_0 b_u-c_u)+(u-m_0)v b_0 .
\]
For each \(\sigma\),
\[
   |u-m_0|\,|v|\,|\sigma b_0|
     \le\max(1,|\sigma a_u|)
                     \big(1+h(m_0 M_{B,\sigma}+M_{C,\sigma})\big).
\]
The integral defining \(H_2\) at that embedding is at least \(\log\max(1,|\sigma a_u|)\).
For a nonzero \(a_u\) this uses both the constant term bound and \(m(P^2)\ge0\), and for \(a_u=0\) it only uses the latter.
Taking logarithms and averaging proves (6) by the nonzero integral norm of \(b_0\), even if the output vanishes identically.

Under (7), \(u=1\), \(v=([X]A)/n-[X]P\) and \(D\le\tfrac72\log N+O(1)\).
Here \(h\le N/n\) and the maximum coefficient is at most the Euclidean norm.
The second entry in the minimum of (6) is at least
\(\tfrac32\log N-O(1)\), which exceeds \(\log h\) eventually.
Finally the integer \(([X]A)/n-[X]P\), whether or not it vanishes, reduces to \(2([X]W)/n-[X]P\) at the indicated prime.
This is a bijection of \(\mathbb F_p\) in the chosen linear coefficient, and at most \(2\lfloor N^4\rfloor+1\) residues have an integer representative of modulus below \(N^4\).
This gives the last assertion of (7).

<a id="limits"></a>
## What changes with the coefficient restriction?

The exponent \(T\) and the size of the coefficients in the ideal representation are unrestricted in (4).
When \(F_1\) is primitive and squarefree the task of finding a bounded cost output at order two still requires finding an integral numerator for \(P^2\) at bounded joint height.
The estimate at zero limits the use of particular coefficient bounds, even allowing an arbitrary degree.
It leaves free choices of the auxiliary polynomial with a smaller first Taylor change.
Neither result supplies an upper bound uniform over shrinking records.

## Assessment history

### Decision possible-numerators-and-size-at-zero

| Field | Value |
| --- | --- |
| date | 2027-01-01T12:32 |
| status | proved |
| reason | I accept (4) through (7) for the stated integral coefficient choices after R3306 and R3307. The common divisor of the differentiated rows includes the content. Dividing by the monic auxiliary polynomial preserves integrality over every coefficient ring. Inverting the variable makes the remaining quotient finite, so a single binomial suffices for all numerator targets and coefficient fields. This changes the cost by at most log two while leaving all original pole orders intact for the indicated targets. The Taylor estimate remains valid without a degree bound and makes no assertion at the excluded first-change index. It does not bound the representing coefficients or settle the infimum on shrinking records. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1029 v2](#statement) | Numerators obtainable with unrestricted integral Laurent coefficients at order r, their height infimum, and a restriction on the first change in the second order case. |
| argument | [First change](#endpoint) | Conditional estimate and the exceptional linear coefficients modulo a large prime. |
| argument | [Derivative rows](#recursion) | Exact integral recursion and the gcd including content. |
| argument | [Divisibility](#necessity) | Integral quotient in the given field after common division. |
| argument | [Finite quotient](#finite) | One binomial giving the converse inclusion independently of the field. |
| argument | [Infima](#height) | Order, measure and cost under the binomial multiplication and shifts. |
| argument | [Taylor coefficients](#change) | Initial mismatch, first nonconstant term and the norm obstruction. |
| argument | [Scope](#limits) | Unrestricted degrees and the remaining coefficient problem. |
| dependency | [C904 v313](Yin_C_G0904_v313.md#places) | Height averages, finite places and the product formula. |
| dependency | [../audits/literature/Hun74/readme.md](../audits/literature/Hun74/readme.md#primitive-products) | Integral contents. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| review | [R3306](../audits/reviews/Yin_R_G3306_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3307](../audits/reviews/Yin_R_G3307_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-possible-numerators-and-size-at-zero)
