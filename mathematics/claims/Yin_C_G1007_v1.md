---
author: Yin
---

# Separating monomial shifts of rational functions by logarithmic differentiation

<a id="origin"></a>
## Removing one of the extreme exponents

I developed this estimate on 30 December 2026 UTC for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
In the [differential equation test](../strategies/Yin_S_G0071.md#mechanism) a shifted term can have a rational coefficient with large multiplicities at few distinct points.
The [interval comparison](Yin_C_G0345_v333.md#statement) concerns integral polynomials.
Here I bound the loss in recovering any one term of a rational sum on the circle, allowing unrelated scales for the gaps between consecutive exponents.
I differentiate after removing the extreme term farther from the chosen one.
This keeps the scale of the derivative comparable to their distance.
The inverse estimate below separates the cost of the multiplicities from the cost of the distinct points.

<a id="statement"></a>
## Estimating the loss for a single term

Use probability arclength \(\nu\) on the unit circle, natural logarithms and
\[
             I(R)=\int\log^+|R|\,d\nu,\qquad
             \log^+t=\log\max(1,t)\quad(t\ge0).
\]
Write \(\deg R\) for the larger of the numerator and denominator degrees of a nonzero complex rational function in lowest terms, and \(k(R)\) for its number of distinct finite nonzero zeros and poles.
Ignore finitely many singular points in circle integrals.
For an integer \(s\ge2\) take
\[
    F=\sum_{i=1}^{s} z^{n_i}A_i(z),\qquad
    n_1<\cdots<n_s\quad\text{integers},\qquad
    q=\min_{1\le i<s}(n_{i+1}-n_i).
\]
Suppose \(A_i\in\mathbb C(z)^\times\), \(\deg A_i\le b\) and \(k(A_i)\le K\) for all \(i\), where \(b\ge1\) and \(K\ge0\).
There are positive constants \(C_s,c_s\) such that, if \(q\ge C_s b\), then \(F\ne0\) and
\[
    \boxed{\quad I(A_j/F)\le c_s(1+bK/q)\qquad(1\le j\le s).\quad}     \tag{1}
\]
In particular
\[
   \int \log\max_i |A_i|\,d\nu
                   \le\int\log|F|\,d\nu+s c_s(1+bK/q).
\]
The exponents may be negative.
There is no bound on their largest difference or on the coefficients, and neither integrality nor reciprocity is assumed.

<a id="derivative"></a>
## A circle estimate for the Euler derivative

Write \(\theta=z\,d/dz\) and \(T_R=\theta R/R\).
A rational function of degree at most \(b\) has at most \(2b\) finite zeros and poles counted with multiplicities, and
\[
                     \nu\{|T_R|>u\}\ll b/u\qquad (u>0).              \tag{2}
\]
Here is a direct proof using the positive real part calculation in [C904 v337](Yin_C_G0904_v337.md#derivative).
For any finite list of \(m\ge1\) complex numbers \(a_i\) of modulus at most one, the function \(J(w)=\sum_i(1-a_i w)^{-1}\) has strictly positive real part on the disk and \(J(0)=m\).
The analytic function \(J/(u+J)\) is bounded by one there, and its real part is nonnegative.
Where \(|J|>u\) that real part is at least \(1/4\), since
\[
             \Re\frac{J}{u+J}=\frac{u\Re J+|J|^2}{|u+J|^2}.
\]
The circular mean of the real part is \(m/(u+m)\) at each smaller radius, by the Taylor series.
The same is true on the boundary by bounded convergence away from the finite set of possible singularities.
This bounds the measure where \(|J|>u\) by \(4m/u\).

In \(T_R\), a zero at \(\alpha\) contributes \(z/(z-\alpha)\) and a pole contributes its negative, repeated according to order.
On the circle the fraction is \(1/(1-\alpha\bar z)\) if \(|\alpha|\le1\) and \(1-1/(1-z/\alpha)\) otherwise.
Use the estimate just proved in each of the four groups distinguished by the sign and the location.
The sum of the constant terms in this decomposition has absolute value at most \(2b\).
For \(u>4b\) the union bound gives (2), and the trivial bound suffices at smaller \(u\).
By integrating (2) at \(u=b e^t\) for \(t\ge0\), we have \(I(T_R/b)\ll1\).
Also \(T_R\) is a constant plus simple fractions at the \(k(R)\) distinct nonzero points of its divisor.
Thus if nonzero its degree is at most \(k(R)\).

<a id="translations"></a>
## Estimating a difference of logarithms on the circle

For \(f(t)=\log|B(e^{it})|\) with nonzero \(B\in\mathbb C(z)\), \(\deg B\le d\), we have
\[
 \int |f(t+u)+f(t-u)-2f(t)|\,\frac{dt}{2\pi}
                     \ll d |u|\qquad(0<|u|\le1/4) .                   \tag{3}
\]
All angular integrals are over one period unless a subinterval is specified.
By the [linear factor representation](Yin_C_G0904_v334.md#smoothing) each of the at most \(2d\) factors contributes a constant and a rotation of \(\log|1-e^{it}|\) or its convolution with a Poisson probability.
The constants disappear and convolution cannot increase this integral.
For \(\kappa(t)=\log|1-e^{it}|\) and \(0<u\le1/4\), use \(\kappa(t)=\log|t|+O(1)\) near zero.
On \(|t|\le2u\), put \(t=ux\).
The terms in \(\log u\) cancel, and the absolute integrals of the three scaled logarithms of \(|x|,|x+1|,|x-1|\) on \([-2,2]\) are finite.
This part is \(O(u)\).
On \(2u\le|t|\le\pi\), the absolute second derivative between the translated arguments is \(O(1/t^2)\), since \(\kappa''(v)=-1/(4\sin^2(v/2))\).
The bound \(O(u^2/t^2)\) again gives integral \(O(u)\).
This proves (3) by addition.

<a id="inverse"></a>
## The cost of division by the changed coefficient

Take a nonzero complex rational function \(R\) of degree at most \(b\), a real number \(m\) with \(|m|\ge C b\) for a sufficiently large absolute constant \(C\), and put \(B=1+T_R/m\).
Then \(B\ne0\), \(\deg B\le k(R)\) and
\[
                        I(1/B)\ll 1+\frac{b\,k(R)}{|m|}.             \tag{4}
\]
Indeed (2) bounds the normalized measure \(\delta\) of \(\mathcal E=\{|B|<1/2\}\) by \(O(b/|m|)\), and \(C\) may be taken so large that \(8\pi\delta\le1/4\).
This also excludes \(B=0\) identically.
The degree bound follows by clearing the simple poles in \(T_R\).
Outside \(\mathcal E\) the integrand is at most \(\log 2\).
If \(\delta=0\) we are done.

For each \(t\) in \(\mathcal E\), interpreting membership in angle coordinates, choose shifts \(0\le u\le d_0=8\pi\delta\).
The length of the set of shifts with either \(t+u\) or \(t-u\) in \(\mathcal E\) is at most \(4\pi\delta\).
Thus at least half the interval gives
\[
            -f(t)\le\log 2+\tfrac12|f(t+u)+f(t-u)-2f(t)| ,
                    \qquad f(t)=\log|B(e^{it})| .
\]
Integrate over the good shifts and enlarge the integral of the absolute difference to the whole shift interval.
After division by the length of the good set, integration over \(t\in\mathcal E\) and application of (3), the resulting bound is
\[
             \int_{\mathcal E}-f(t)\,\frac{dt}{2\pi}
                   \le\delta\log2+O(k(R)d_0).
\]
This proves (4).

<a id="elimination"></a>
## Induction with the extreme term farther from the chosen one

When there is just one term the ratio of that rational coefficient to the sum has modulus one on the circle, so its integrated cost is zero.
Use induction on the number of terms.
Choose \(C_s\) large enough for \(C_s>2s\), for the uses of (4) below and, when \(s\ge3\), for \(C_s\ge5C_{s-1}\).
Clearing a common denominator of all \(A_i\) by multiplying their individual denominators gives nonzero polynomial rows of degrees at most \(sb\).
The shifted supports are disjoint, proving \(F\ne0\).

Put \(W=n_s-n_1\).
For a given \(j\) let \(i\) be an extreme index with \(|n_j-n_i|\ge W/2\).
Apply \((\theta-n_i-T_{A_i})/W\) to \(F\), obtaining
\[
   F_1=\sum_{l\ne i} z^{n_l}B_l,\qquad
   B_l=A_l\frac{n_l-n_i}{W}
                      \left(1+\frac{T_{A_l/A_i}}{n_l-n_i}\right).
\]
For \(l\ne i\), the ratio \(R=A_l/A_i\) has degree at most \(2b\) and \(k(R)\le\min(2K,4b)\).
Since \(|n_l-n_i|\ge q\), (4) gives \(B_l\ne0\).
The factor in parentheses has degree at most \(k(R)\).
Hence \(\deg B_l\le5b\) and \(k(B_l)\le5K\), using at most \(2k(R)\) distinct nonzero zeros and poles for this new factor.
The remaining exponent gaps are still at least \(q\), so induction gives \(F_1\ne0\) and
\[
                        I(B_j/F_1)\ll_s 1+bK/q.                      \tag{5}
\]
The case of a single remaining term uses only the initial observation.
For the chosen \(j\), (4) and \(|W/(n_j-n_i)|\le2\) give the same bound for \(I(A_j/B_j)\).

Finally \(z^{-n_1}F\) has degree at most \(W+sb\le2W\) as a rational function, by the common denominator calculation.
The formula
\[
        F_1/F=(T_{z^{-n_1}F}+n_1-n_i-T_{A_i})/W
\]
gives \(I(F_1/F)\ll1\) by (2), its integrated consequence and \(|n_1-n_i|\le W\).
Here \(I(\sum f_i)\le\log k+\sum I(f_i)\) for any sum of \(k\) functions and \(I(fg)\le I(f)+I(g)\).
Combining the last three estimates proves (1).
The integral inequality follows by bounding the logarithm of the maximum ratio by the sum of its individual positive logarithms.

The induction needs separation larger than the degree costs at the successive eliminations.
The proof gives no uniform assertion as the number of terms grows.
When coefficients are rational functions, a subsequent arithmetic use must also account for their denominators at every place.

## Assessment history

### Decision rational-shifts

| Field | Value |
| --- | --- |
| date | 2026-12-30T23:31 |
| status | proved |
| reason | I adopt (1)–(5) after R2983. I checked the weak estimate including poles on the circle, the size of the two allowed translates off the exceptional set, and the separate degree and distinct point bounds in the induction. The constants may depend on the number of terms. The estimate alone supplies no bound at the finite places. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1007 v1](#statement) | A bound for the integrated positive logarithm of each term relative to a separated sum with rational coefficients. |
| argument | [Logarithmic derivative](#derivative) | Distribution estimate for the Euler derivative divided by the function. |
| argument | [Second differences](#translations) | An integral bound linear in the translation length. |
| argument | [Inverse factor](#inverse) | Logarithmic loss at the new zeros. |
| argument | [Removing a term](#elimination) | Induction with the larger extreme distance. |
| dependency | [C904 v337](Yin_C_G0904_v337.md#derivative) | Positive real part calculation. |
| dependency | [C904 v334](Yin_C_G0904_v334.md#smoothing) | Linear factor logarithms. |
| support | [C345 v333](Yin_C_G0345_v333.md#statement) | Earlier interval comparison for integer polynomials. |
| review | [R2983](../audits/reviews/Yin_R_G2983_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-rational-shifts)
