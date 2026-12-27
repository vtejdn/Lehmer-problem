---
author: Yin
---

# Zero counts and logarithmic sums on a closed nonarchimedean disc

<a id="origin"></a>
## Source and purpose

The question in S19 and S4 is how to recover the finite-place estimate (3.11) in Khai-Hoan Nguyen-Dang, *Schinzel's factorization conjecture*, [Hexagon 2612.05226v1](../audits/literature/ND26/readme.md#edition), §3.5, printed and PDF p. 16.
The contraction argument arose in the 2026-12-27 UTC supplement to the [source inspection of this step](../audits/literature/ND26/Yin_U002.md#nd26-u002-finite).
The division estimate follows the method of William Cherry, *Lectures on Non-Archimedean Function Theory*, [arXiv:0909.4509v1](../audits/literature/Che09b/Yin_U001.md#replacement), Lemma 2.4.1, printed and PDF pp. 21–22.
Cherry's Theorem 2.4.4 on printed and PDF p. 25 states the closed-disc zero count.
His Theorem 2.5.1 on printed and PDF p. 26 states the logarithmic identity for a nonconstant series analytic on a larger open disc.
We prove the division estimate and derive both conclusions directly by converting the series into a monic polynomial times a unit.

<a id="statement"></a>
## Closed-disc formula and local estimate

Let \(\ell\) be a rational prime and let \(\mathbb C_\ell\) be the completion of \(\overline{\mathbb Q_\ell}\) with \(|\ell|_\ell=\ell^{-1}\).
Write \(|\cdot|=|\cdot|_\ell\), \(v(x)=-\log|x|\) for \(x\ne0\), and \(v(0)=+\infty\), using natural logarithms.
For \(\tau\in\mathbb C_\ell^\times\) put \(r=|\tau|\).
Suppose
\[
 g(w)=\sum_{j\ge0}\gamma_jw^j,\qquad \gamma_j\in\mathbb C_\ell,\qquad
 \gamma_0\ne0,\qquad |\gamma_j|r^j\longrightarrow0.
\]
Define the Gauss norm and the largest index attaining it by
\[
 \|g\|_r=\max_{j\ge0}|\gamma_j|r^j,\qquad
 m=\max\{j\ge0\mid |\gamma_j|r^j=\|g\|_r\}.
\]
Both maxima exist since the constant term has positive modulus and the weighted coefficients tend to zero.
Then \(g\) has exactly \(m\) zeros in \(|w|\le r\), counting each zero with its order of vanishing, and
\[
 \sum_{\substack{g(w)=0\\ |w|\le r}}\log\frac{r}{|w|}
 =\log\|g\|_r-\log|g(0)|.
 \tag{1}
\]
Boundary zeros count with full multiplicity and contribute zero to the sum.
For \(m=0\) the sum is empty.

For the application in ND26, §3.5, printed and PDF p. 16, consider a series \(g(w)=\phi'(w)=\sum_{j\ge0}\gamma_jw^j\) over \(\mathbb C_\ell\) under the following local assumptions.
Let \(t\ge2\) be an integer and let \(E,C,C_\lambda\) be nonnegative real numbers.
Suppose \(v(\gamma_j)\ge0\) for every \(j\) and
\[
 \begin{gathered}
 v(\gamma_{j_0})\le CE\quad\text{for some }j_0\in\{0,\ldots,t-2\},\\
 g(0)=-a\lambda R(\beta)\ne0,\qquad v(a)\ge0,\quad |v(\lambda)|\le C_\lambda E.
 \end{gathered}
 \tag{2}
\]
Here \(a,\lambda,R(\beta)\) are scalars in \(\mathbb C_\ell\).
For every real \(\Lambda>C\), the zeros with \(v(w)>\Lambda E\) have total multiplicity at most \(t-2\), and
\[
 v(R(\beta))
 \le \big(C_\lambda+C+(t-2)\Lambda\big)E
   +\sum_{\substack{\phi'(w)=0\\v(w)>\Lambda E}}v(w).
 \tag{3}
\]
Every zero sum in this argument includes multiplicities.

<a id="gauss"></a>
## Reduction to the unit disc

Let \(A\) be the algebra of series \(u(X)=\sum_{j\ge0}u_jX^j\) over \(\mathbb C_\ell\) with \(u_j\to0\), equipped with \(\|u\|=\sup_j|u_j|\).
The norm satisfies the ultrametric triangle inequality, and the coefficient formula for a product gives \(\|u f\|\le\|u\|\|f\|\) for \(u,f\in A\).
The product coefficients tend to zero because in every summand of degree \(n\) at least one index is at least \(n/2\) and both coefficient sequences are bounded.
A Cauchy sequence in \(A\) has coefficientwise limits by completeness of \(\mathbb C_\ell\).
The uniform Cauchy bound passes to the limits, so convergence is uniform in the coefficient index and the limiting coefficients still tend to zero.
Thus \(A\) is complete, and polynomials are dense by truncation.

For \(|x|\le1\), evaluation at \(x\) has absolute value bounded by the norm.
Translation \(X\mapsto x+Y\) has operator norm at most one on polynomials by the binomial theorem and hence extends to \(A\).
Its inverse is translation by \(-x\).
The order of a nonzero series at \(x\) is the lowest index with nonzero coefficient after this translation.
The first nonzero coefficients of two translated series multiply to give the first nonzero coefficient of their product, so orders add.

Scale the variable and normalize by setting
\[
 h(X)=\frac{g(\tau X)}{\gamma_m\tau^m}=P(X)+T(X),
 \qquad P(X)=\sum_{j=0}^m\frac{\gamma_j\tau^j}{\gamma_m\tau^m}X^j.
\]
The polynomial \(P\) is monic of degree \(m\) and its coefficients have modulus at most one.
The choice of the largest maximizing index and convergence of the tail give \(\theta=\|T\|<1\).
The substitution \(w=\tau X\) identifies the two closed discs and preserves orders, since a local increment \(Y\) at \(x\) becomes \(\tau Y\) at \(\tau x\).
If \(m=0\), then \(P=1\) and \(|h(x)|=1\) throughout \(|x|\le1\).
Thus \(g\) has no zeros in \(|w|\le r\) and \(\|g\|_r=|\gamma_0|\), proving (1).
Assume henceforth that \(m\ge1\) in the proof of (1).

<a id="division"></a>
## Division by the monic truncation

For a polynomial \(u\), write its Euclidean division as
\[
 u=P Q(u)+B(u),\qquad \deg B(u)<m,
\]
allowing the zero remainder.
When the current leading term is \(dX^n\) with \(n\ge m\), subtracting \(dX^{n-m}P\) cancels that term and cannot increase the norm.
The recorded quotient terms have distinct degrees and each coefficient has modulus at most \(\|u\|\).
Consequently
\[
 \|Q(u)\|\le\|u\|,\qquad \|B(u)\|\le\|u\|.
\]
Uniqueness of polynomial division gives linearity of both operators.
The bounds extend them by continuity to \(A\), preserving the division identity because multiplication by \(P\) is continuous.
The remainder still has degree below \(m\) since all its higher coefficients vanish in every polynomial approximation.

<a id="contraction"></a>
## Removing the tail by contraction

We seek a series \(q\) such that \(X^m-hq\) is a polynomial of degree below \(m\).
Since \(Q(X^m)=1\), the map
\[
 \Psi(q)=Q(X^m-Tq)=1-Q(Tq)
\]
sends the closed unit ball of \(A\) into itself and satisfies
\[
 \|\Psi(q)-1\|\le\theta,\qquad
 \|\Psi(q)-\Psi(q')\|\le\theta\|q-q'\|
\]
on that ball.
Starting with \(q_0=1\) and iterating \(q_{n+1}=\Psi(q_n)\) gives \(\|q_{n+1}-q_n\|\le\theta^{n+1}\).
The ultrametric inequality bounds every later difference \(\|q_k-q_n\|\) for \(k>n\) by the same quantity.
Completeness and continuity therefore give a fixed point \(q\) with \(\|q-1\|\le\theta<1\).
In particular \(|q(x)|=1\) for every \(|x|\le1\), and the geometric series in \(1-q\) gives the inverse of \(q\) in \(A\).

Let \(S=B(X^m-Tq)\) be the remainder on division by \(P\).
The fixed point equation makes \(q\) the quotient, so
\[
 X^m-Tq=Pq+S,\qquad hq=X^m-S,\qquad
 \deg S<m,\quad \|S\|\le1.
 \tag{4}
\]
The bound on \(S\) follows from \(\|X^m-Tq\|\le1\).

<a id="roots"></a>
## Polynomial roots and the logarithmic identity

The polynomial \(X^m-S\) in (4) is monic of degree \(m\) with coefficients of modulus at most one.
It has no root of modulus greater than one, since there its leading term strictly dominates every lower term.

For completeness, the splitting needed here can be seen directly from the definition of \(\mathbb C_\ell\).
Approximate any such monic polynomial of positive degree \(d\) in coefficient norm by monic polynomials \(P_n\) of degree \(d\) over \(\overline{\mathbb Q_\ell}\) with coefficients of modulus at most one.
All their roots lie in the closed unit disc by the same dominance argument.
Choose a root \(y_1\) of \(P_1\) and then recursively a root \(y_{n+1}\) of \(P_{n+1}\) nearest to \(y_n\).
Factoring \(P_{n+1}\) gives
\[
 |y_{n+1}-y_n|^d\le |P_{n+1}(y_n)|
 \le\|P_{n+1}-P_n\|\longrightarrow0.
\]
Thus the chosen roots form a Cauchy sequence by the ultrametric inequality.
Uniform convergence on the disc and continuity of the limiting polynomial make their limit a root of that polynomial.
Division by the corresponding monic linear factor preserves the coefficient bound by the polynomial division argument above.
Induction on the degree gives splitting with multiplicities.

Write \(X^m-S=\prod_{i=1}^m(X-x_i)\).
Since \(q\) has order zero at every point of the disc, (4) gives exactly the zeros \(w_i=\tau x_i\) of \(g\) there with the indicated multiplicities.
None is zero because \(g(0)\ne0\).
Taking absolute values at \(X=0\) in (4) gives
\[
 \frac{|g(0)|}{\|g\|_r}=|h(0)q(0)|
 =\prod_{i=1}^m |x_i|=\prod_{i=1}^m\frac{|w_i|}{r}.
\]
Taking negative logarithms gives (1), including every factor with \(|w_i|=r\).

<a id="application"></a>
## The finite-place estimate in ND26

In (2), \(t\) is the number of terms of the fixed Laurent polynomial \(F\), \(E=E_v(\alpha)\) is the local quantity in (3.6) of ND26, printed and PDF p. 15, and \(R(\beta)=D_uF(\alpha^u)\) is the directional derivative at the chosen point.
Here \(D_u=\sum_i u_i X_i\partial_{X_i}\) and \(\alpha^u=(\alpha^{u_i})_i\).
On printed and PDF p. 16, after selecting a transverse direction for \(v(R(\beta))>E\), ND26 takes \(a=f_Y(0,0)\) for its normalized local equation \(f\) and \(\lambda\) reciprocal to a monomial of largest modulus at \(\beta\).
The bounds in (2) use constants \(C,C_\lambda\) depending only on \(F\).
The proof of (3) starts with (2) and the integrality of all \(\gamma_j\).

Choose \(b>\Lambda E\) with \(r=e^{-b}\in|\mathbb C_\ell^\times|\).
Then \(b>0\), so \(|\gamma_j|r^j\le e^{-jb}\to0\).
For the Gauss norm at this radius we have
\[
 \mu_b=-\log\|g\|_r
 =\min_{j\ge0}\big(v(\gamma_j)+jb\big)
 \le CE+(t-2)b.
\]
For \(j\ge t-1\) the weight is at least \((t-1)b>CE+(t-2)b\), since \(b>\Lambda E\ge CE\).
Thus the largest minimizing index is at most \(t-2\).
The closed-disc count gives at most \(t-2\) zeros with \(v(w)\ge b\), and (1) becomes
\[
 v(g(0))-\mu_b
 =\sum_{\substack{g(w)=0\\v(w)\ge b}}\big(v(w)-b\big).
 \tag{5}
\]
The weak inequality includes zeros with valuation exactly \(b\), each with zero summand.

Take a sequence of such \(b\) decreasing strictly to \(\Lambda E\).
For integers \(i\) and \(n>0\), any \(n\)-th root of \(\ell^i\) in \(\overline{\mathbb Q_\ell}\) has valuation \((i/n)\log\ell\), so the available valuations are dense.
The closed discs increase to the set \(v(w)>\Lambda E\).
The multiplicity of a zero is independent of the chosen disc containing it, since its translated coefficients are limits of the same translated polynomial truncations.
The union has at most \(t-2\) zeros counted with multiplicity, since any finite collection of zeros in it lies in one of these discs.
All these zeros have positive finite valuation.
Using \(v(g(0))=v(a)+v(\lambda)+v(R(\beta))\) and (5) now gives
\[
 \begin{aligned}
 v(R(\beta))
 &\le v(g(0))+C_\lambda E\\
 &\le (C+C_\lambda)E+(t-2)b
     +\sum_{\substack{g(w)=0\\v(w)>\Lambda E}}v(w).
 \end{aligned}
\]
The sum on the last line is fixed and finite, so letting \(b\downarrow\Lambda E\) proves (3).
In particular, for \(E=0\) one has \(0\le\mu_b\le(t-2)b\to0\), and only discs of radius strictly below one have been used.
For a fixed \(\Lambda>C\) depending only on \(F\), (3) is precisely the bound
\[
 v(R(\beta))\le O_F(E)+\sum_{\substack{\phi'(w)=0\\v(w)>\Lambda E}}v(w)
 \tag{3.11}
\]
of ND26.

<a id="scope"></a>
## Range of the argument

The closed-disc formula assumes a positive radius in the value group and a nonzero constant term.
For (3.11), integral coefficients ensure convergence on every closed disc of radius less than one, with no hypothesis of convergence on the unit circle.
The argument takes the local series, its low-order coefficient bound and its value at zero as inputs.
The construction of that series and the subsequent ramification and discriminant estimates are separate steps of ND26.

## Assessment history

### Decision closed-disc-formula

| Field | Value |
| --- | --- |
| date | 2026-12-27T17:01 |
| status | proved |
| reason | I accept (1) and the application (3) after R2336 and direct inspection. The monic division operators are contractions in the weak sense. The strictly smaller tail makes the fixed point map a strict contraction. Polynomial splitting and comparison at zero give both assertions with multiplicities, including the boundary. The argument for (3.11) also treats \(E=0\). This result assumes the local coefficient and value conditions in (2). It needs no assertion about the next critical radius. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C940 v1](#statement) | Closed-disc formulas and the finite-place consequence at the stated hypotheses. |
| argument | [Scaling](#gauss) | Completeness, orders of zeros and the constant case. |
| argument | [Division](#division) | Operator bounds on polynomials and passage to the completion. |
| argument | [Fixed point](#contraction) | Removal of the strict tail with a unit. |
| argument | [Zero count](#roots) | Splitting by approximation, multiplicities and evaluation at zero. |
| argument | [Finite-place bound](#application) | Gauss minimum, nested discs and passage to the open threshold. |
| argument | [Limits](#scope) | The construction of the input series is separate. |
| support | [Che09b](../audits/literature/Che09b/Yin_U001.md#replacement) | Origin of the division argument and scope of the direct substitute. |
| support | [ND26 U002](../audits/literature/ND26/Yin_U002.md#nd26-u002-finite) | Local assumptions and the use on p. 16. |
| support | [ND26](../audits/literature/ND26/readme.md#edition) | Edition of the formula (3.11) checked in R2336. |
| review | [R2336](../audits/reviews/Yin_R_G2336_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-closed-disc-formula)
