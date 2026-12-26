---
author: Yin
---

# Coefficient rounding for a rational inner function and the terminal error

This is a working investigation for [G0001](../tasks/Yin_T_G0001_v1.md#contract) begun on 2026-12-26 at 02:37 UTC by the coordinating researcher.
The immediate target is a height-independent way to round real coefficients while keeping the entire output within the open unit cube.
The analytic separation in [C147 v199](../claims/Yin_C_G0147_v199.md#separation) applies to a pair with a controlled common denominator.
Here a single polynomial gives a small norm for the filter.
The independent numerator may have arbitrarily large height.

<a id="reduction"></a>
## Reduction before any covering estimate

Let \(P\) be a monic irreducible reciprocal integer polynomial with constant one, simple roots and positive total logarithmic measure \(\mu\).
Write \(P(X)=\prod(1-\beta X)\) over the roots, using reciprocity.
Put \(O(X)=\prod(1-u_\beta X)\), where \(u_\beta=\beta\) if \(|\beta|\le1\), and \(u_\beta=1/\bar\beta\) otherwise.
Then \(A=P/O\) has real coefficients, constant term one and constant circle modulus \(e^\mu\) after cancellation.
Its poles are strictly outside the closed disk, and the sum of squares of its positive-index Taylor coefficients is \(e^{2\mu}-1\).
Define
\[
 R(A)=\sup_{b\in\mathbb R[X]}\inf_{n\in\mathbb Z[X]}
                 \sup_{k\ge0}|[X^k]A(b-n)|.
\]
There are no restrictions on the degrees of the two polynomials and the last supremum includes the whole tail.

I get \(R(A)\ge1\).
For \(Q=X^N(1-X^M)\), \(N\ge0,M\ge1\), every \((Q-Pn)/O\) has a nonzero integer as its first nonzero coefficient, since none of the roots of \(P\) is zero or torsion.
This is a formal coefficient assertion even for poles of \(1/O\) on the circle.
For each fixed \(P\), the Taylor coefficients of \(1/O\) are the sum of a sequence tending to zero and a finite sum of constant multiples of \(\zeta^k\) for certain unit-modulus \(\zeta\).
Indeed the boundary zeros of \(O\) are simple.
Given \(\epsilon>0\), take \(M\) so that each \(\zeta^M\) is sufficiently close to one, by pigeonholing the vectors of powers in finitely many small boxes.
The limsup of the absolute coefficients of \((1-X^M)/O\) is then less than \(\epsilon\).
Truncate to a real polynomial \(T\) with error below \(\epsilon\) in the coefficient supremum.

As \(N\to\infty\), \(X^N T\) can be approximated in the same norm with arbitrarily small error by \(A b\).
In fact \(1/A\) has absolutely summable bilateral Laurent coefficients on an annulus about the circle.
Take a Laurent polynomial approximation in coefficient sum norm, multiply by \(X^N T\) with \(N\) large enough to remove negative exponents and use the finite coefficient sum norm of \(A\).
This gives a real polynomial \(b\).
For such a choice \(\sup_k |[X^k](Q/O-A b)|\le 2\epsilon\), whence the infimum in the definition is at least \(1-2\epsilon\).
Thus the reduction uses only the roots outside the circle in the filter itself.
A regularized outer denominator could also move the circle parameters to radius \(\rho<1\) at cost \((2/(1+\rho))^{\deg P}\), but it is unnecessary.

By [C933 v35](../claims/Yin_C_G0933_v35.md#records), a constant \(\delta>0\) ensuring \(R(A)<1\) for such real normalized rational inner functions whenever \(1<\|A\|_\infty<1+\delta\) would prove a degree-independent positive gap.
There is no need to make the strict margin uniform in \(A\).
The larger proposed class allows arbitrary zeros in the disk except zero.
Test the single real zero first.
Causal rounding at threshold \(1/2\) can leave a growing terminal value.
An estimate on a finite prefix does not pay for the rest.


<a id="counter"></a>
## A small forced prefix rules out the uniform covering conjecture

In fact \(R(A)\ge1\) for every analytic \(A\) with \(A(0)=1\) having a nonzero zero \(w\) in the disk, regardless of integrality.
Fix \(0<c<1\), choose \(0<\epsilon<\min(c,1-c)\), and let \(b\) be the truncation of the real Taylor series \(\epsilon/A\) through degree \(N\).
For a proposed discrepancy at most \(c\), the integer coefficients of \(n\) are forced to be zero through degree \(N\), starting with \(|\epsilon-n_0|\le c\).
Evaluation at \(w\) then gives
\[
  \epsilon\le c |w|^{N+1}/(1-|w|),
\]
a contradiction for large \(N\).
This also defeats the proposal of first choosing one of any bounded list of nonzero integer multipliers of \(b\), by taking \(\epsilon\) sufficiently small.

The input derived from the reciprocal polynomial has an additional property.
For all integer multiples and all integer polynomial combinations of shifts, the same representative has an integer first nonzero coefficient after division by \(O\), unless that combination has been canceled exactly.
A new test would have to use the whole additive set of shifts with the same denominators and exclude the forced prefix.

<a id="estimates"></a>
## Separate the diagonal from the tail

The terminal calculation of a research delegate uses [the isometric multiplication identity](../claims/Yin_C_G0475_v1.md#2-actual-compression-and-exact-defect-rank).
For \(s=e^{-\mu}\), \(B=sA\), let \(x\) denote the tail of the output from past inputs, starting at its current position.
A new input \(u\) gives current output \(s e=x_0+su\) and new tail \(x'\).
Then \(\|x'\|_2^2-\|x\|_2^2=u^2-s^2 e^2\), because \(x\) is orthogonal to the current column \(B\).
Thus nonzero integer corrections after the last input with \(|e|<1\) increase the stored energy.

A second delegate supplied the boundary example \(A_r=(1-X)/(1-rX)\), \(0<r<1\).
Here \(R(A_r)=1\).
The coefficient sum norm two gives the upper bound by nearest rounding.
Set \(G=(1-rX)^{-1}\), \(b_N=(1-N^{-1}\sum_{j=0}^{N-1} X^j)/(1-X)\).
Then \(b_N\) is a polynomial and the coefficient supremum error between \(A_r b_N\) and \(G\) is at most \(1/(N(1-r))\).
For any finite integer \(n\), \(1-(1-X)n\) does not vanish identically, giving the lower bound by its first coefficient after multiplication by \(G\).
The boundary example does not have the required nontorsion input.

A third delegate found the [Guo–Fang–Lu signing estimate](../audits/literature/GFL26/Yin_U001.md#signing).
Write \(T=A-1\), \(\kappa=3\sqrt{2\pi}\|T\|_2=3\sqrt{2\pi}\sqrt{e^{2\mu}-1}\), with coefficient two-norm.
For every finite real \(v\) we can round each entry to floor or ceiling so that \(\|T(v-n)\|_\infty\le\kappa\), in the full coefficient supremum.
For dyadic inputs successively round the odd numerators at denominator \(2^r\) up or down using the theorem on the corresponding real columns truncated to finitely many output coordinates.
The errors add at most \(\kappa\sum_{r\ge1}2^{-r}\), with the zero-norm case immediate.
Approximate real fractional parts by dyadics, keeping integer coordinates fixed.
Choose a constant subsequence of the finite set of roundings as the approximation improves and the output cutoff tends to infinity.
This gives \(R(A)\le 1+\kappa\), insufficient at the diagonal.
At any coordinate where \(v\) has distance at least \(\delta\) from the integers, the diagonal error is at most \(1-\delta\), and at integer entries the error is zero.

<a id="event"></a>
## A test on genuine integer combinations

Use a real periodic function \(h\) of period one, equal to \(t\) for \(|t|<\delta\), where \(0<2\kappa<\delta<1/4\).
For \(t\in[\delta,1-\delta]\) require \(t-h(t)\in[0,1]\).
One can take a smooth odd cutoff, vanishing on \([2\delta,1-2\delta]\).
Apply the preceding rounding to \(v=b-h(b)\) entrywise.
If \(\|T h(b)\|_\infty<\delta-\kappa\), then \(\|A(b-n)\|_\infty<1\).
Indeed the diagonal discrepancy \(b-n\) is bounded by \(1-\delta\), with the nearer integer forced at all entries within \(\delta\) of the integers.
For the input in the reduction with error \(2\epsilon\) we therefore have
\[
  \|T h(b)\|_\infty\ge\delta-\kappa-2\epsilon .
\]
This holds with the same \(b\) for every \(bL\) with \(L\) an integer polynomial not divisible by \(P\), replacing the last error by \(2\epsilon\|L\|_1\).
Here \(h\) acts on the coefficients after convolution by \(L\).

The marginal probability of a large value on a Haar-distributed recurrence is a separate issue from excluding an event at all times on one arithmetic input.
Taking a trajectory that tends to zero in the past does not suffice.
For example \(x_j=t\alpha^j\) for a real root \(\alpha>1\) gives \(A x=0\) coefficientwise even without integrality of a polynomial.
For any bounded rounding of its fractional parts agreeing with \(x_j\) at sufficiently early times, the first nonzero change by an integer forces absolute output at least one.
Thus a proof from a one-sided initial excursion alone would also have to overcome the same obstruction for every real \(\alpha>1\).
