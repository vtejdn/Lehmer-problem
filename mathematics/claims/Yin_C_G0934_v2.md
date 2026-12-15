---
author: Yin
---

# The cost of separating the trace variable in a Hermitian Laurent determinant

An integer polynomial can be placed in one entry of a two-by-two Hermitian Laurent matrix.
A monomial substitution in the associated determinant then gives exactly twice the original logarithmic Mahler measure.
With the trace variable independent, the measure has a uniform positive lower bound at every substitution exponent.
It can even grow without bound at fixed positive input measure.
For a general matrix we bound the independent measure from below by counting the crossings of two fixed spectral levels.

<a id="origin"></a>
## Question and provenance

2026-12-15T17:24 UTC.
This proof draft is a project deduction developed by the assigned research agent for Yin under [G0001](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) and its [joint Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [scalar Chebyshev proposal](Yin_C_G0934_v1.md#scalar) in the coordinating researcher's question of 15 December 2026 motivates the transfer problem.
The [specialization discussed in C934 v1](Yin_C_G0934_v1.md#scope) came from the present investigation.
The estimates below are independent of the argument and conclusions of v1.
The [scalar cancellation in L133 v7, (33)–(35)](../ledger/Yin_L_G0133_v7.md#universal-central-split-endpoint) recovers a monic reciprocal polynomial at the endpoint of a delay condition.
Here the matrix construction allows every nonzero integer polynomial and measures the loss when the two variables are separated.

<a id="statement"></a>
## Specialization and bounds for the independent variables

Use the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure)
\[
                 m(Q)=\int_{\mathbb T^r}\log |Q|\,d\nu_r
\]
for a nonzero Laurent polynomial in \(r\) variables, with natural logarithms and Haar probability measure on the product of unit circles.
There is no division by the degree or the matrix size.

Let \(n,N\ge1\) and \(D\ge0\) be integers.
Let \(H(t)\) be an \(n\)-by-\(n\) matrix over \(\mathbb Z[t^{\pm1}]\) with exponents in \([-D,D]\),
\(H(t^{-1})^{\mathsf T}=H(t)\) and \(\det H\ne0\) as a Laurent polynomial.
Put
\[
 y_N(t)=t^N+t^{-N},\qquad A_N(t)=y_N(t)I_n+H(t),\qquad
 F_N(z,t)=\det\big((1+z^2)I_n-zA_N(t)\big).
\]
Write \(L=m(F_N)\) and \(\mu=m(\det H)\).
Then
\[
 F_N(t^N,t)=(-t^N)^n\det H(t),\qquad
 m\big(F_N(t^N,t)\big)=\mu\ge0.                                      \tag{1}
\]
For
\[
           p=\frac{\arccos(7/8)}{\pi},\qquad
           c=\operatorname{arcosh}(9/8)
\]
the independent measure satisfies
\[
 \boxed{\displaystyle
 L\ \ge\ \frac{pc}{\log 8+pc}
       \left(\mu+n\log 2-\frac{4nD\log 8}{N}\right).}                 \tag{2}
\]
This holds for every \(D,N\), even when the right side is negative.
In particular, for \(N\ge24D\) the expression in parentheses is at least \(\mu+\tfrac12 n\log 2\).

<a id="polynomial"></a>
### A representation of every integer polynomial

For every \(P\in\mathbb Z[t]\setminus\{0\}\) take
\[
 H_P(t)=
 \begin{pmatrix}0&P(t)\\P(t^{-1})&0\end{pmatrix}
 \qquad\text{and write } F_{N,P}=F_N\ \text{for this choice of }H.
\]
Then for every \(N\ge1\),
\[
 \begin{aligned}
 F_{N,P}(t^N,t)&=-t^{2N}P(t)P(t^{-1}),\\
 m\big(F_{N,P}(t^N,t)\big)&=2m(P),\\
 m(F_{N,P})&\ge\frac{m(P)+\log(4/3)}{12}.
 \end{aligned}                                                        \tag{3}
\]
In particular the bound in (3) does not require \(N\) to exceed the degree of \(P\).

For \(k\ge1\) take \(P_k(t)=(2-t)(1-t)^k\) and \(N_k=k^2+1\).
Then \(N_k/\deg P_k\to\infty\) and
\[
 \begin{aligned}
 m\big(F_{N_k,P_k}(t^{N_k},t)\big)&=2\log 2,\\
 m(F_{N_k,P_k})&\ge
             \tfrac13\big(\tfrac{k}{2}\log 3-\log 2\big)
             \ \longrightarrow\ \infty .
 \end{aligned}                                                        \tag{4}
\]
Thus no absolute constant bounds the independent measure by that constant times the positive specialized measure for this construction, even along delays growing faster than the input degree.

<a id="proof"></a>
## Cancellation and the integral over the spectrum

Substituting \(z=t^N\) gives \(1+t^{2N}-t^Ny_N(t)=0\), so the entire matrix in the determinant becomes \(-t^NH(t)\).
The monomial in (1) has modulus one on the circle.
Multiplication by a suitable power of \(t\) turns \(\det H\) into a nonzero integer polynomial with leading coefficient of absolute value at least one.
The [one-variable root formula](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) therefore gives \(\mu\ge0\), including the constant case.

Use \(t=e^{2\pi i x}\) with \(x\in\mathbb R/\mathbb Z\) and write \(y=2\cos(2\pi Nx)\).
The eigenvalues \(\lambda_1(x),\dots,\lambda_n(x)\) of \(H(t)\) are real and counted with multiplicity.
They are continuous when arranged in nondecreasing order.
Indeed, changing a Hermitian matrix by operator norm at most \(\delta\) changes the quadratic form on every unit vector by at most \(\delta\).
On unit vectors in the span of the first \(j\) eigenvectors the new form is at most \(\lambda_j+\delta\).
This span meets the span of the last \(n-j+1\) new eigenvectors nontrivially, so the new \(j\)-th eigenvalue is at most \(\lambda_j+\delta\).
Interchanging the matrices bounds the absolute difference by \(\delta\), and the entries of \(H(t)\) vary continuously.

Define
\[
 g(s)=
 \begin{cases}
 0,& |s|\le2,\\
 \operatorname{arcosh}(|s|/2),& |s|>2
 \end{cases}
 \qquad(s\in\mathbb R).
\]
For each \(x\), diagonalization factors \(F_N(z,t)\) into the monic quadratics \(1-(\lambda_j(x)+y)z+z^2\).
For a real parameter \(s\) the roots of \(1-sz+z^2\) lie on the circle when \(|s|\le2\), including the double roots at the endpoints.
Otherwise their moduli are reciprocal and the larger is \((|s|+\sqrt{s^2-4})/2\).
Thus the logarithmic measure in \(z\) is \(g(s)\).
The Laurent polynomial \(F_N\) has constant term one in \(z\), so its logarithmic modulus is integrable on the two-torus by [Den09, §1](../audits/literature/Den09/Yin_U001.md#mahler-measure).
Integrating first in \(z\) and also factoring \(\det H(t)\) gives
\[
 L=\int_0^1\sum_{j=1}^n g(\lambda_j(x)+y)\,dx,\qquad
 \mu=\int_0^1\sum_{j=1}^n\log|\lambda_j(x)|\,dx .                       \tag{5}
\]
In the second integral the sum equals \(\log|\det H(t)|\) off the finite zero set of \(\det H\).
It is integrable by the one-variable formula, and the positive parts of the individual logarithms are bounded by compactness.

<a id="levels"></a>
## Two spectral levels and the determinant

For \(\sigma\in\{+1,-1\}\) put
\[
 B_\sigma(x)=\#\{j:\sigma\lambda_j(x)>1/2\},\qquad
 B=\int_0^1(B_+(x)+B_-(x))\,dx.
\]
For every nonzero real \(\lambda\) and \(|y|\le2\),
\[
 \log|\lambda|\le-\log 2+
       (\log 8)\,\mathbf 1_{\{|\lambda|>1/2\}}+g(\lambda+y).             \tag{6}
\]
For \(|\lambda|\le1/2\) this follows from \(g\ge0\).
For \(1/2<|\lambda|\le4\) the first two terms on the right sum to \(\log 4\).
For \(|\lambda|>4\), put \(u=|\lambda+y|\ge|\lambda|-2>2\).
Then
\[
 e^{g(\lambda+y)}=\frac{u+\sqrt{u^2-4}}2
            \ge\frac{|\lambda|-2}{2}>\frac{|\lambda|}{4},
\]
which proves (6) also in this case.
Summation and integration using (5) yield
\[
                 \mu\le -n\log 2+B\log 8+L.                           \tag{7}
\]

<a id="crossings"></a>
## Multiplicities and variation on the circle

For either sign the possible changes of \(B_\sigma\) occur at zeros on the circle of
\[
                     Q_\sigma(t)=\det(2\sigma H(t)-I_n).
\]
Reduction modulo two gives \(Q_\sigma\equiv1\), so this Laurent polynomial is nonzero.
The ordinary polynomial \(t^{nD}Q_\sigma(t)\) has degree at most \(2nD\).
In particular the sum of the orders of the circle zeros is at most \(2nD\).
Any zero at the origin introduced by clearing negative exponents lies outside this count.

At a circle zero \(t_0\) let \(b=\dim\ker(2\sigma H(t_0)-I_n)\).
Multiply \(2\sigma H(t)-I_n\) on the right by a constant invertible matrix whose first \(b\) columns form a basis of that kernel.
Each of the first \(b\) resulting columns vanishes at \(t_0\), so the determinant is divisible locally by \((t-t_0)^b\).
The constant determinant multiplier is nonzero, proving \(\operatorname{ord}_{t_0}Q_\sigma\ge b\).
By continuity only the \(b\) eigenvalues at the threshold can affect the difference of the one-sided counts.
Its absolute value is at most \(b\), including simultaneous crossings in either direction.

At each exceptional point replace the strict count by its right limit in the positive \(x\) direction.
This changes no integral and discards any isolated value at a tangency.
The resulting periodic step function, still denoted by \(B_\sigma\), has total variation on the circle
\[
 V_\sigma=\sum_{x\in\mathbb R/\mathbb Z}
             |B_\sigma(x+)-B_\sigma(x-)|\le 2nD.                        \tag{8}
\]
At \(x=0\) the left limit is taken from \(1\), so the endpoints contribute a single difference.
Here that difference is zero since \(Q_\sigma(1)\) is odd.
For \(D=0\) there are no jumps.

<a id="periods"></a>
## Matching the signs over each period

Set \(E_\sigma=\{x:\sigma y\ge7/4\}\).
In each half-open interval \(I_\ell=[\ell/N,(\ell+1)/N)\), \(0\le\ell<N\), the length of \(E_\sigma\cap I_\ell\) is \(p/N\) by the cosine formula.
Let \(v_{\sigma,\ell}\) be the sum of the absolute jumps of \(B_\sigma\) strictly inside \(I_\ell\).
Right continuity at its left endpoint and exclusion of its right endpoint give
\(\sup_{I_\ell}B_\sigma-\inf_{I_\ell}B_\sigma\le v_{\sigma,\ell}\).
Neither neighboring interval uses a jump at their common endpoint, and \(\sum_\ell v_{\sigma,\ell}\le V_\sigma\).
Consequently
\[
 \begin{aligned}
 \int_{I_\ell\cap E_\sigma}B_\sigma\,dx
 &\ge\frac pN\inf_{I_\ell}B_\sigma\\
 &\ge p\int_{I_\ell}B_\sigma\,dx-\frac pN v_{\sigma,\ell}.
 \end{aligned}
\]
On \(E_\sigma\) each counted eigenvalue satisfies
\(\sigma(\lambda_j+y)>1/2+7/4=9/4\) almost everywhere and contributes at least \(c\) in (5).
The two sets \(E_+\) and \(E_-\) are disjoint.
Adding over the periods and signs and using (8) gives
\[
 L\ge c\sum_\sigma\int_{E_\sigma}B_\sigma\,dx
   \ge pc\left(B-\frac{4nD}{N}\right).                                 \tag{9}
\]
Substitute \(B\ge(\mu+n\log 2-L)/\log 8\) from (7) into (9) and collect the terms in \(L\) to obtain (2).
For \(N\ge24D\), the deduction uses \(4D\log 8/N\le(\log 2)/2\).

<a id="arithmetic"></a>
## Full polynomial data and the bound at every delay

For \(H_P\) one may take \(D=\deg P\), and \(\det H_P=-P(t)P(t^{-1})\ne0\).
In fact
\[
 F_{N,P}(z,t)=\big(1+z^2-zy_N(t)\big)^2-z^2P(t)P(t^{-1}).
\]
Equation (1) and invariance of Haar measure under inversion give the first two identities in (3), with all leading coefficients, zero roots and multiplicities treated by the same root formula.
If an ordinary polynomial in \(t\) is desired, multiplication by \(t^{\max(0,\deg P-2N)}\) clears the negative exponents in the specialization without changing the measure.

The upper right entry of the matrix retains \(P\) coefficient by coefficient.
The determinant uses only \(P(t)P(t^{-1})\), which need not determine an arbitrary \(P\).
For a monic reciprocal input of fixed degree \(2d\), multiplying this product by \(t^{2d}\) gives \(P(t)^2\), whose monic square root is unique.
Thus even the product determines this entire reciprocal input, the issue raised by [C910 v16 on deficient linear observations](Yin_C_G0910_v16.md#statement).

On the circle the eigenvalues of \(H_P\) are \(\pm|P(t)|\).
The maximum of \(\big|y+|P(t)|\big|\) and \(\big|y-|P(t)|\big|\) equals \(|y|+|P(t)|\).
Put \(h=g(|y|+|P(t)|)\), so (5) gives \(m(F_{N,P})\ge\int_0^1 h\,dx\).
By the definition of \(g\), including the case \(h=0\),
\[
 |P(t)|\le 2\cosh h-|y|
         \le 2-|y|+e^h-1,
\]
where the second inequality uses \(e^{-h}\le1\).
Since \(y^2/2\le |y|\), the function
\[
 w(t)=\frac{13}{12}-\cos(4\pi Nx)
     =2-\frac{y^2}{2}+\frac1{12}
     =\frac34\left|1-\frac23t^{2N}\right|^2
     \ge\frac1{12}
\]
majorizes \(2-|y|\).
Using \(w(t)\ge 1/12\) and \(e^{12h}-1=(e^h-1)\sum_{j=0}^{11}e^{jh}\ge12(e^h-1)\) gives
\[
 |P(t)|\le w(t)+e^h-1
         \le w(t)\big(1+12(e^h-1)\big)
         \le w(t)e^{12h}.
\]
The factor \(1-\tfrac23t^{2N}\) has constant term one and all its roots outside the closed unit disk, so its logarithmic measure is zero by Jensen's formula.
Therefore \(\int_0^1\log w(t)\,dx=\log(3/4)\).
Taking logarithms almost everywhere and integrating yields \(m(P)\le\log(3/4)+12m(F_{N,P})\), proving (3).

<a id="loss"></a>
## Unbounded loss at fixed positive measure

The root formula gives \(m(2-t)=\log 2\) and \(m(1-t)=0\), hence \(m(P_k)=\log 2\).
The arc \(1/3\le x\le2/3\) has probability \(1/3\) and satisfies \(|1-t|\ge\sqrt3\).
Since \(|2-t|\ge1\), we have \(|P_k(t)|\ge3^{k/2}\) there.
For every \(s>0\), \(g(s)\ge\log(s/2)\) by the two cases in its definition.
On that arc the larger absolute eigenvalue of \(A_{N_k}\) is at least \(|P_k(t)|\), so its contribution is at least \((k/2)\log 3-\log 2\).
Every other contribution is nonnegative, giving (4) since \(\deg P_k=k+1\).
This also gives the weaker lower bound \(\tfrac13((k/2)\log 3-\log 4)\) from the initial calculation.

<a id="transfer"></a>
## What a transfer to the unrestricted problem would require

For a fixed nonzero two-variable Laurent polynomial \(Q\), [Lawton's theorem as stated in Den09, Theorem 14, p. 12](../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) gives
\(m(Q(t^N,t))\to m(Q)\), since the least sup norm of a nonzero integral relation on \((N,1)\) is \(N\).
The theorem is stated for the exponential measure, and positivity of the limit permits taking logarithms.
Here the term \(t^N+t^{-N}\) in \(A_N\) is tied to exactly the same \(N\) as the substitution.
Even for fixed \(P\), changing \(N\) changes \(F_{N,P}\).
For example, \(P=1\) gives specialized measure zero for all \(N\) and independent measure at least \(\log(4/3)/12\).
Thus the fixed-polynomial limit does not give the needed comparison.

Suppose a uniform positive gap is available for the independent measures of
\[
 \mathcal F_A(z,\mathbf x)=\det\big((1+z^2)I_n-zA(\mathbf x)\big)
\]
over all sizes and all finite numbers of base variables, with integral Laurent entries and \(A(\mathbf x^{-1})^{\mathsf T}=A(\mathbf x)\).
A sufficient transfer would start with **every** sequence \(P_i\in\mathbb Z[t]\setminus\{0\}\) with \(m(P_i)>0\) and \(m(P_i)\to0\).
For some strictly increasing indices \(i_j\) it would construct from \(P_{i_j}\) matrices \(A_j\) of the stated kind with
\[
                   0<m(\mathcal F_{A_j})\longrightarrow0.
\]
For instance, it would suffice to achieve \(0<m(\mathcal F_{A_j})\le C m(P_{i_j})+\varepsilon_j\) with \(0<C<\infty\) fixed along the subsequence and \(\varepsilon_j\to0\).
In a specialization argument it would suffice to keep the independent measure positive, realize a specialized measure at most \(C m(P_{i_j})\) and bound the independent measure above by the specialized one plus \(\varepsilon_j\).
Such outputs would contradict the supposed gap.
The construction (3) cannot supply them for any choice of \(N_j\), and (2) excludes general shifts of the stated form with \(N_j\ge24D_j\).
The example (4) disproves a uniform cost comparison at positive measure but has constant input measure.
The transfer by other representations and the unrestricted Lehmer problem remain open here.

<a id="inputs"></a>
## Proof inputs and attribution

The proof uses the [Den09 integral convention and logarithmic integrability](../audits/literature/Den09/Yin_U001.md#mahler-measure) and the [one-variable Jensen formula with multiplicities](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
The retained [centered formula in Hay59, Part I, §1.2, pp. 1–4](../audits/literature/Hay59/Yin_U001.md#hay59-u001) covers circle zeros and the zero-free factor used for \(w\).
These inputs are used at their recorded scope.
The integrability statement in Den09, pp. 1–2, is taken as stated there.
The eigenvalue comparison proved above is the application of [Tro22, Corollary 9.9, p. 76](https://www.tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=89) to the two scalar shifts by \(\pm\delta I_n\), using the [source check in R1630](../audits/reviews/Yin_R_G1630_v1.md#source-completeness-and-decision-scope).
[Boyd and Mossinghoff, §3, pp. 406–407](../audits/literature/BM05/Yin_U001.md#source-quadratic-families) give the related quadratic Jensen calculation, derived above for the eigenvalue factors.
The [fixed-input Lawton statement](../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) is used only for the comparison in the preceding section.
The retained Den09 preprint, arXiv:0905.0604v1, was checked here on pp. 1–2 and 12.
The original proof of Lawton's theorem was not inspected.
The references to C934 v1, L133 v7 and C910 v16 supply context only.

## Assessment history

### Decision separation-cost

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:39 |
| status | proved |
| reason | The variation of two spectral counts controls the error at the period endpoints. The separate estimate for a single polynomial gives a positive cost at every delay, even without any lower bound on its positive measure. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All parameters in (1)–(2) and the [specialization of an arbitrary integer polynomial](#polynomial) in (3)–(4), including the limits on transfer. |
| argument | [Polynomial statement](#polynomial) | All nonzero integer polynomials, every positive delay, fixed positive specialization and both divergences. |
| argument | [Spectral integral](#proof) | Exact cancellation, sign, nonnegativity, continuity, quadratic factors and integrability in (1) and (5). |
| argument | [Levels](#levels) | Three ranges, threshold equalities and integration in (6)–(7). |
| argument | [Crossings](#crossings) | Nonvanishing, root multiplicity, nullity, simultaneous crossings, tangency, seam and constant case in (8). |
| argument | [Periods](#periods) | Half-open intervals, both signs, variation cost, (9), elimination and the constant in (2). |
| argument | [Arithmetic](#arithmetic) | Full input, reciprocal recovery, Laurent powers, maximum, positive weight and Jensen bound in (3). |
| argument | [Loss](#loss) | Fixed specialized value, arc estimate, delay ratio and failure of a uniform multiplicative bound in (4). |
| argument | [Transfer](#transfer) | Fixed versus varying input, zero control, hypothetical gap, subsequence quantifiers, upper errors and precise exclusions. |
| argument | [Inputs](#inputs) | Source roles, inspection limits and absence of logical dependence on v1 or the contextual examples. |
| dependency | [Den09 U001](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Normalized Haar integral, Laurent monomials and integrability for nonzero Laurent polynomials. |
| dependency | [Smy08 U001](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total root formula including multiplicity, leading coefficient, zeros and constant case. |
| dependency | [Hay59 U001](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula, boundary zeros and the zero-free factor of the weight. |
| dependency | [R1630 source check](../audits/reviews/Yin_R_G1630_v1.md#source-completeness-and-decision-scope) | Tro22 Corollary 9.9, p. 76, positive order under the two scalar shifts only. |
| dependency | [R1717 source check](../audits/reviews/Yin_R_G1717_v1.md#evidence-source-completeness-and-limits) | Nat26 §1.3(iv) for an orthonormal eigenbasis of a finite Hermitian matrix only. |
| support | [Provenance](#origin) | Distinction between the earlier comparisons and the argument reviewed here. |
| support | [Den09 U002](../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14 for fixed complex Laurent input only, used for comparison. |
| support | [BM05 U001](../audits/literature/BM05/Yin_U001.md#source-quadratic-families) | Section 3, pp. 406–407, related quadratic Jensen calculation only. |
| support | [Earlier scalar proposal](Yin_C_G0934_v1.md#scalar) | Context only, with no reliance on a scalar estimate from v1. |
| support | [Earlier specialization](Yin_C_G0934_v1.md#scope) | Comparison of the displayed substitution only, with no adoption of a v1 gap. |
| support | [L133 v7](../ledger/Yin_L_G0133_v7.md#universal-central-split-endpoint) | Endpoint cancellation in (33)–(35) for comparison only. |
| support | [C910 v16](Yin_C_G0910_v16.md#statement) | Fixed-degree reciprocal observation problem for comparison only. |
| review | [R1933](../audits/reviews/Yin_R_G1933_v1.md#finding) | Independent whole-proof review of the crossing multiplicities, the integral estimates, the example and all specialization quantifiers. |

## Current assessment

[Selected decision](#decision-separation-cost)
