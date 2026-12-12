---
author: Yin
---

# Review of prime-power trace differences at all precisions

<a id="finding"></a>
## The support, period and variation bounds hold

An agent for Yin independently checked all seven sections of G0147 v191 on 2026-12-11T14:02 UTC and found the stated results valid.
The reviewer took no part in developing the proof and received the fixed claim and requested scope without development discussion or a prior verdict on this version.
The review included the cited project arguments and Sanders's Theorem 1.1 at the scope described below.

The irreducible separable reduction makes the Frobenius lifts permute all \(d\) conjugates in the unramified ring.
The \(H\)-th powers of \(A\) and \(B\) differ from one at valuations \(t+1\) and \(t\), respectively, so \(A-B\) has valuation \(t\ge e\).
This gives integral divided traces at negative indices as well.
Although the two roots above one residue cannot be separated modulo \(p\), the quadratics belonging to distinct residues are comaximal modulo \(p^m\).
The resulting shift projector isolates the pair without division by \(A-B\).
Testing at zero and one gives both conditions in (1), and the divisibility of \(A^n-B^n\) by \(A-B\) gives the converse for every integer \(n\).

With level zero present, the two product values have unequal valuations \(q+t+1\) and \(q+t\).
Without it, each positive level contributes one factor of \(p\).
At the matching \(H\)-part the normalized factor is congruent to its common unit factor modulo \(p^t\), since \(V^{p-1}/p\) has valuation at least \(t\), including \(p=3,t=1\).
All other factors in that level have unit values agreeing modulo \(p^t\).
Thus in the second case the second expression in (1) has valuation exactly \(q+t\), and the first has valuation at least \(q+t\).
The recurrence criterion therefore requires \(K\) positive levels in either case.
Strictly increasing degrees select the first \(K\) uniquely at minimum cost.
The same criterion on \(X^Q-1\) forces \(Hp^K\mid Q\) for \(K>0\), and the minimal support attains that period.
The bilateral atomic reduction, empty lift for \(K=0\), and even lift with positive Ramanujan corrections cover the asserted classes of measures.

For \(L=m-2t>0\), the two shift valuations \(l,L-l-1\) make the second difference of the \(v\)-term have valuation \(m-1\) before taking trace.
The chosen power of \(\bar B\) makes its residue trace nonzero, while the \(u\)-term vanishes at that precision.
This kills the autocorrelation off the subgroup of multiples of \(p^L\).
On the subgroup, the phase differences are constant, hence form a character.
Fourier inversion with normalized counting measure gives exactly \(p^L\) Fourier magnitudes \(p^{-L/2}\) and the constant in (3).

For \(m\le2t\), expansion at the common Teichmüller root gives (4), including negative powers, with at least one unit slope by trace nondegeneracy.
The transform in the \(p^K\) coordinate separates the slope classes exactly, giving (5).
The single jump of the centered residue lift gives the nonzero Fourier magnitudes in the claim, and pairing opposite frequencies gives the harmonic-sum bound \((1+\log P)/2\).
Multiplication by a slope can merge frequencies and so preserves this upper bound.
For the exponent shift \(e\mapsto e+d\), the root of unity is fixed, and every term of degree \(i\ge2\) in the \(p^d\)-power expansion has valuation at least \(d+2t\), using \((i-2)t\ge v_p(i)\).
The rescaled slope is consequently unchanged modulo \(p^K\).

The norm product is a nonzero integer divisible by \(p^{sd}\), with absolute value at most \(2^d e^{H\mu}\).
This gives (6) for total logarithmic Mahler measure.
The two totient estimates give \(H\ll ad\log\log(3ad)\) under the support hypothesis, with small arguments absorbed in an absolute constant since \(ad\ge1\).
Exponentiating the resulting inequality twice gives the displayed degree bound with its dependence on \(a\).

For the final obstruction, \(j\) gives \(2(t+j)\ge m\) and \(K-j\ge K/2\), since \(t\ge1\).
The trace pairing supplies a progression with linear coefficient of valuation exactly \(t+j\), so its denominator is exactly \(p^{k_0}\).
An arbitrary period \(p^hQ'\) of the atomic lift can be restricted along \(Q'y\) without increasing its Fourier norm or decreasing the slope denominator.
Periodicity then forces \(h\ge k_0\).
The chosen shift gives an integer function of norm at most \(2V+1\) and total sum \(-Dp^{h-k_0}\).
I checked the Fourier normalization, integer-valued hypothesis, finite abelian group hypothesis and signed coset bound against Section 1, printed pages 1 and 2 of Sanders's arXiv v5 preprint.
The proof of that external theorem lies outside this review.
Every coset in the cyclic \(p\)-group contributes a signed power of \(p\) to this total.
A balanced carry \(c=pu+r\) has \(|u|+|r|\le |c|\), because for \(u\ne0\) one has \(2|r|\le p-1\le(p-1)|u|\).
The final carry terminates and the balanced expansion is unique by reduction modulo \(p\).
The extra \(h-k_0\) zero digits preserve the weight \(k_0(p-1)/2\), proving (7) for every exponent.
The asymptotic inversion of Sanders's bound gives the stated growth in \(K(p-1)\).
The support and variation conclusions apply under the stated local hypotheses and leave the unrestricted Lehmer question open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Support statement](../../claims/Yin_C_G0147_v191.md#support) | All exponent and precision quantifiers, minimum, period, uniqueness and reciprocal weights. |
| [Finding](#finding) | [Paired local roots](../../claims/Yin_C_G0147_v191.md#paired) | Frobenius, valuations, bilateral integrality and the integral shift projector giving (1). |
| [Finding](#finding) | [Cyclotomic layers](../../claims/Yin_C_G0147_v191.md#layers) | Both cases of the product test, normalized factors, exact support cost and period. |
| [Finding](#finding) | [Variation from curvature](../../claims/Yin_C_G0147_v191.md#variation) | Choice of progression, autocorrelation on and off its subgroup, Fourier norm and (3). |
| [Finding](#finding) | [High-exponent phase](../../claims/Yin_C_G0147_v191.md#linear) | Exact slopes, transform identity, signed lift, variation upper bound and periodicity in the exponent. |
| [Finding](#finding) | [Mahler measure](../../claims/Yin_C_G0147_v191.md#measure) | Norm valuation, archimedean inequality, period and relative-support implications for degree. |
| [Finding](#finding) | [Affine increments](../../claims/Yin_C_G0147_v191.md#increments) | Progression at every exponent, arbitrary lift periods, signed coset count, balanced digits and asymptotic lower bound. |
| [Finding](#finding) | [Atomic reduction and lift](../../claims/Yin_C_G0147_v190.md#atomic) | Passage from one-sided data to a bilateral periodic atomic correction, primitive orbits, recurrence, positivity and symmetry. |
| [Finding](#finding) | [Local trace and cyclotomic reduction](../../claims/Yin_C_G0147_v190.md#local) | Unramified valuation, nondegenerate trace and cyclotomic valuations at the residue order. |
| [Finding](#finding) | [Fourier algebra estimate](../../claims/Yin_C_G0147_v190.md#variation) | Convolution exponential estimate for phases on progressions. |
| [Finding](#finding) | [Totient ratio](../../claims/Yin_C_G0901_v511.md#average) | Lower bound for \(\varphi(H)/H\) extended to all \(H\) with an absolute constant. |
| [Finding](#finding) | [Totient square estimate](../../claims/Yin_C_G0345_v421.md#norm) | Elementary bound \(H\le2\varphi(H)^2\). |
| [Finding](#finding) | [Sanders's Theorem 1.1](../literature/San20/Yin_U001.md#san20-u001) | Primary-source theorem statement, signed multiplicities, normalization and applicability to the integer increment. |
