---
author: Yin
---

# Completing two prescribed integer blocks in a multiple of a polynomial

<a id="origin"></a>
## Which cost comes from the integer requirement?

On 1 January 2027 UTC I developed this comparison for Sheng Yin in [S91](../strategies/Yin_S_G0091.md#mechanism) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
Prescribing gaps after a few end coefficients is one application.
Here both blocks are arbitrary.
The two forced pieces of the quotient give integer coefficients simultaneously.
An estimate on a circle close to the unit circle bounds the cost of retaining only those two pieces.
The width of the unspecified interval does not enter the error.

<a id="statement"></a>
## Feasibility, largest coefficient and sum of coefficients

Let \(P\in\mathbb Z[X]\) be monic of degree \(d\ge2\) with \(|P(0)|=1\).
Take integers \(W\ge d,\ a,b\ge1,\ a+b\le W+1\), and put \(m=W+1-a-b\).
Prescribe
\[
  F(X)=\sum_{j=0}^W f_jX^j,\qquad
  f_i=A_i\quad(0\le i<a),\qquad f_{W-j}=B_j\quad(0\le j<b),           \tag{1}
\]
where all prescribed values are integers and at least one is nonzero.
A completion is a polynomial as in (1) divisible by \(P\).
The nominal degree \(W\) allows \(B_0=0\).
Let \(M_{p,\mathbb R}\) and \(M_{p,\mathbb Z}\) be the minima of \(\|F\|_p\) over real and integer completions, for \(p=1,\infty\), using the sum or the maximum of the absolute coefficients.

Write \(P^*(X)=X^d P(1/X)\), and let \(U,V\) be the coefficient lists of lengths \(a,b\) obtained from
\[
       U=\frac{\sum_{i<a} A_iX^i}{P(X)}\bmod X^a,\qquad
       V=\frac{\sum_{j<b} B_jX^j}{P^*(X)}\bmod X^b .                  \tag{2}
\]
Both sums start at zero.
These are integer lists.
Let \(n=W-d+1\).
On a list of length \(n\), prescribe the first \(a\) entries to be \(U\) in order, and the last \(b\) entries to be \(V\) in reverse order.
Regard any entry outside the list as zero.

* Real and integer feasibility are equivalent, and hold exactly when the two prescriptions agree on their overlap and agree with any required outside zeros.
  If \(m\ge d\) they always hold.
  If \(m\le d\) a feasible completion is unique.
* In the feasible case
  \[
       M_{\infty,\mathbb R}\le M_{\infty,\mathbb Z}
                       \le M_{\infty,\mathbb R}+\tfrac12\|P\|_1 .     \tag{3}
  \]
  There is also a canonical integer completion \(F_0\) obtained by filling all unprescribed quotient entries with zero and multiplying by \(P\).
  Its middle coefficients can be nonzero only among the first \(d\) and last \(d\) positions of the unspecified interval.

Suppose in addition that \(P\) is squarefree with total logarithmic Mahler measure \(\mu=m(P)\le1\).
Use [natural logarithms](../audits/literature/Den09/Yin_U001.md#mahler-measure) and the [one variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001), counting all complex roots with multiplicity and including the logarithm of the absolute leading coefficient.
For any feasible prescription put
\[
       L=\max(d,a,b),\qquad T=\|U\|_1+\|V\|_1 .
\]
Then with an absolute constant \(C\),
\[
 \boxed{
 \begin{aligned}
  \log M_{\infty,\mathbb Z}-\log M_{\infty,\mathbb R}
        &\le C\sqrt d\log(2d),\\
  \log T-C\sqrt d\log(2dL)
        &\le\log M_{1,\mathbb R}\le\log M_{1,\mathbb Z}\\
        &\le\log\|F_0\|_1\le\log T+C\sqrt d\log(2d).
 \end{aligned}}                                                     \tag{4}
\]
In particular a real solution of small logarithmic cost, measured using the sum of absolute coefficients, gives a simultaneous integral solution at additive cost \(O(\sqrt d\log(2dL))\) even if the free interval has unbounded length.
The result makes no assertion that the same addition would be small in total Mahler measure.

<a id="division"></a>
## The forced quotient entries

Write \(F=P Q\) with \(\deg Q\le W-d\), padding \(Q\) with zeros.
The low coefficients of \(F\) successively determine those of \(Q\) since \(P(0)=\pm1\).
The same procedure after reversal with nominal degrees \(W,d,W-d\) uses \(P^*(0)=1\).
These operations give (2) over the integers and prove necessity of the stated conditions.
Conversely agreeing prescriptions leave every other coefficient of \(Q\) free.
Choosing integer values there proves sufficiency.
There is no overlap or outside requirement when \(a+b\le n\), and no free position when \(a+b\ge n\).
These inequalities are respectively \(m\ge d\) and \(m\le d\).
In the feasible case the minima exist since the coefficient constraints and divisibility define closed sets and the norm sublevel sets are compact.

Round each free entry of any feasible real quotient to a nearest integer.
The change in each coefficient of the product is at most \(\|P\|_1/2\) by convolution, proving (3).
For \(Q_0\) obtained by filling the free positions with zero, we have \(\|Q_0\|_1\le T\), even in the overlap case.
Each nonzero entry lies in a position at most \(a-1\) or at least \(n-b\), starting with position zero.
Multiplication by \(P\) adds at most \(d\) to each position.
Thus in the middle interval \([a,W-b]\) the only possible nonzero coefficients have indices at most \(a+d-1\) or at least \(W-b+1-d\), as claimed.
In particular
\[
                     \|F_0\|_1\le \|P\|_1 T.                          \tag{5}
\]

<a id="circle"></a>
## Both sides of the modulus on one circle

For every integer \(J\ge d\) we claim there is a radius \(e^{-1/J}\le R\le1\) with
\[
           \sup_{|z|=R}\big|\log |P(z)|\big|
                      \le C_1\sqrt d\log(2dJ) .                      \tag{6}
\]
Write the roots as \(z_i\), and put \(\ell_i=\log|z_i|\).
Since \(d\) intervals of radius \(1/(4dJ)\) have total length at most \(1/(2J)\), choose \(t\in[-1/J,0]\) with \(|t-\ell_i|\ge 1/(4dJ)\) for every \(i\).
Put \(R=e^t,\ y_i=z_i/R,\ A_i'=\max(1,|y_i|),\ w_i=y_i/(A_i')^2\).
Then
\[
       |w_i|\le e^{-1/(4dJ)},\qquad
       \sum_i\log A_i'\le\mu+d/J\le2 .
\]
Apply the reflection calculation of [C904 v271](Yin_C_G0904_v271.md#phases) at this radius.
For completeness,
\[
 \frac{|z_i-z_j|}{R A_i'A_j'}\le |1-w_i\overline{w_j}|.
\]
For \(|y_i|,|y_j|\le1\) the difference of the squared right and left sides is \((1-|y_i|^2)(1-|y_j|^2)\).
When both moduli are at least one apply this calculation to \(1/\bar y_i,1/\bar y_j\).
With one on each side equality holds.

The [absolute polynomial discriminant](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) is \(\prod_{i\ne j}|z_i-z_j|\ge1\).
Indeed the signed discriminant is a nonzero integer by squarefreeness, monicity and [integral symmetry](../audits/literature/Mil22/readme.md#symmetric).
Summing over ordered pairs gives
\[
 \sum_{i\ne j}-\log|1-w_i\overline{w_j}|
 \le d(d-1)t+2(d-1)\sum_i\log A_i'\le4d .
\]
Each diagonal term is at most \(\log(4dJ)\) by \(1-e^{-x}\ge x/2\) for \(0\le x\le1\).
Consequently, using the absolutely convergent logarithm series inside the disk,
\[
              \sum_{k\ge1}\frac{|\sum_i w_i^k|^2}{k}
                         \le 4d+d\log(4dJ).                         \tag{7}
\]
The series follows by integrating the geometric series and taking real parts.

At \(z=R e^{i\theta}\) factorization now gives
\[
  \log |P(z)|=dt+\sum_i\log A_i'
             -\Re\sum_{k\ge1}\frac{e^{-ik\theta}}{k}\sum_i w_i^k.
\]
Indeed an exterior \(y_i\) contributes \(\log|y_i|+\log|1-e^{-i\theta}/\bar y_i|\), and an interior one contributes \(\log|1-e^{-i\theta}y_i|\).
Up to \(K=(4dJ)^2\) the last series has absolute value at most
\[
           \sqrt{(4d+d\log(4dJ))(1+\log K)}
\]
by (7) and Cauchy–Schwarz.
With \(M=4dJ\), the absolute tail is at most
\[
         \frac dK\sum_{k>K}e^{-k/M}\le\frac{dM}K e^{-K/M}<1
\]
by integrating the decreasing exponential from \(K\).
The remaining constant has absolute value at most three.
This proves (6).
It applies also to \(P^*\) after changing its sign if necessary, since its roots are reciprocal, it is squarefree and
\(\sum_i\ell_i=0\) gives the same measure.

<a id="cost"></a>
## Recovering the cost of the forced pieces

For any polynomial \(G\) a coefficient in position \(j\) is
\[
       R^{-j}\int_0^{2\pi} G(R e^{i\theta})e^{-ij\theta}
                                      \,\frac{d\theta}{2\pi}.
\]
This follows from integrating each power in the [circle Fourier convention](../audits/literature/Sha23/readme.md#fourier-scope).
Use (6) at \(J=d\) and this formula on \(P\).
Every coefficient has modulus at most \(\exp(1+C_1\sqrt d\log(2d^2))\).
Thus
\[
                         \log\|P\|_1\ll\sqrt d\log(2d).              \tag{8}
\]
Since \(M_{\infty,\mathbb R}\ge1\) by the prescribed nonzero integer, (3) and (8) give the first bound of (4).
Also (5) gives the last bound.

For an arbitrary real completion use (6) with \(J=L\).
On its chosen circle \(|F|\le\|F\|_1\) since \(R\le1\).
Dividing by \(P\) and using the coefficient formula up to index \(a-1\) gives
\[
                \|U\|_1\le a\exp(1+C_1\sqrt d\log(2dL))\,\|F\|_1 .
\]
This includes any forced entries outside the quotient list since those are zero.
Use a separately chosen circle for \(P^*\) and the polynomial \(X^W F(1/X)\) to obtain the same inequality for \(V\) with \(b\) in place of \(a\).
Their sum proves the lower bound in (4), absorbing \(\log(a+b)\le\log(2L)\).

<a id="scale"></a>
## Two long gaps and the remaining arithmetic requirement

For example take \(a=b=\lceil\delta W\rceil\) with \(0<\delta<1/2\), \(m\ge d\), and prescribe any two nonzero integer coefficients in each end block, all its other entries being zero.
The integral solution in (5) preserves those four coefficients, including both signs, and has at most \(2d\) other nonzero terms.
Along sequences with \(d\to\infty\), for any cost scale \(Y\) such that
\[
                        \sqrt d\log(2dW)=O(Y),
\]
the conditions
\[
       \log M_{1,\mathbb R}=O(Y),\qquad \log T=O(Y),
                       \qquad\log M_{1,\mathbb Z}=O(Y)
\]
are equivalent by (4).
For a shrinking reciprocal unit of degree \(d\) and height \(h\) with \(Y=Wh\) in this range, a real completion of logarithmic cost \(O(Wh)\) therefore suffices for the integral cost bound with these same end blocks.
No growth bound on \(W\) is needed apart from the displayed conditions.

For a check on the length dependence, take \(P=X^2-1\), let \(a=b\) be even, \(W=4a\), and prescribe the end blocks of \(X^W-1\).
Here \(T=a\) by the geometric series, while \(M_{1,\mathbb R}=M_{1,\mathbb Z}=2\).
A lower estimate of \(\log M_{1,\mathbb R}\) by \(\log T\) with error depending only on \(d\) would fail even at measure zero.
For an overlap example take \(W=4,\ a=b=2\) with the same \(P\).
Prescribing \(f_0=f_4=1,\ f_1=f_3=0\) gives the unique completion \(1-2X^2+X^4\).
Changing only \(f_3\) to one makes feasibility impossible since the odd coefficients must sum to zero.

These estimates give no upper bound for the forced lists from small Mahler measure alone.
When \(Wh\) is smaller than the error in (4), they also leave the necessary precision of an integral completion unresolved.
Thus they do not supply a positive lower bound for arbitrary nonzero total measures.

## Assessment history

### Decision cost-of-two-integer-blocks

| Field | Value |
| --- | --- |
| date | 2027-01-01T10:18 |
| status | proved |
| reason | I accept feasibility, (3), (4) and their consequences for admissible prescriptions after R3268 and R3269. A quotient entry constrained from both ends must have the same value, and entries outside its list are zero. The same near-circle bound applies to each orientation and leaves the free length out of the cost. As R3269 notes, prescribing two nonzero coefficients in each block in the last section requires each block to have at least two positions, hence the ceiling of delta times W must be at least two in that example. The asymptotic comparison retains the displayed scale restriction, and it does not produce a low-cost real completion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1025 v3](#statement) | Feasibility and real versus integer coefficient costs for two prescribed end blocks, with an explicit solution supported on two middle strips. |
| argument | [Forced quotients](#division) | Integral triangular constraints at both ends, rounding, overlap and support. |
| argument | [Circle estimate](#circle) | Choice of a radius and logarithmic energy of reflected roots. |
| argument | [Cost of the two ends](#cost) | Fourier coefficients and bounds independent of the free length. |
| argument | [Applications](#scale) | Conditions for the comparison at a given scale and the two boundary examples. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms and integral convention. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Passage to the one variable root formula. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula. |
| dependency | [C904 v271](Yin_C_G0904_v271.md#phases) | Reflection estimate with the center of the comparison rescaled. |
| dependency | [../audits/literature/Smy08/Yin_U003.md](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Absolute polynomial discriminant. |
| dependency | [../audits/literature/Mil22/readme.md](../audits/literature/Mil22/readme.md#symmetric) | Integrality of the discriminant. |
| dependency | [../audits/literature/Sha23/readme.md](../audits/literature/Sha23/readme.md#fourier-scope) | Circle Fourier convention. |
| review | [R3268](../audits/reviews/Yin_R_G3268_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3269](../audits/reviews/Yin_R_G3269_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-cost-of-two-integer-blocks)
