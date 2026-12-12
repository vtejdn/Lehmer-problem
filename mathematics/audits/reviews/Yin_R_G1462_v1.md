---
author: Yin
---

# Optimal exterior weights under a cap on the neutral Salem conjugates

<a id="finding"></a>
## Independent review of the trace lattice, cap bounds and quartic staircase

An independent reviewer for Sheng Yin checked the four mathematical sections of [G0914 v26](../../claims/Yin_C_G0914_v26.md#cap) at 2026-12-11T13:37 UTC.
The reviewer received the fixed argument and its references, worked outside its development, and received no proof-generation dialogue, author explanations or prior verdicts.
The four sections agree with the draft examined by the reviewer.

The monic reciprocal trace polynomials of positive index have even constant term, so integral triangular elimination, including the constant \(2\), gives exactly \(2\mathbb Z+X\mathbb Z[X]\).
Its value at \(M\) is \(I=2O+MO\), which contains \(2O\) and has index one or two as determined by \(S(0)\) modulo two.
An integer moment functional on this lattice extends rationally over \(K\), and the trace pairing and Vandermonde determinant identify its weights uniquely at all embeddings.
The [trace-dual formula](../../ledger/Yin_L_G0462_v135.md#minimum) makes \(2^m\Delta N(c)\) a positive integer on the totally positive cone, giving the attained norm minimum \(\nu\).
The neutral arithmetic mean yields the lower bound, while the half-box for a norm minimizer has volume \(\sqrt{X(b/k)^k/\nu}>\sqrt\Delta\) at each strict exterior threshold in the proof.
Two points in the same lattice coset give a nonzero difference \(h\), whose square preserves positivity and maps the minimizer back into the allowed module.
Lattice finiteness in one bounded box supplies the closed endpoint for each \(b>0\).
These arguments apply to both dual modules and give the quantitative refinement of the [earlier existence result](../../claims/Yin_C_G0147_v187.md#salem).

The [unit theorem for orders](../literature/Con26/Yin_U001.md#con26-u001) applies to the full order \(\mathbb Z[M]\) in this totally real field, and squaring doubles its full logarithmic unit lattice.
In degree two a nontrivial unit direction contracts the unique neutral coordinate.
In degree three a squared unit with equal first two embeddings generates a proper subfield and is therefore a positive rational unit, hence one.
The difference of the neutral log coordinates consequently has dense image on the rank-two lattice.
Near-zero nonzero differences then have preimages escaping to infinity, and a sign choice sends both neutral coordinates to minus infinity.
Adding them to approximants of \(\log(c^0_2/c^0_1)\) gives shrinking neutral sums and ratios tending to one at the preserved norm.
This proves the stated liminf for each module using the established unit theorem at its recorded scope.

For \(S_q\), the discriminant bounds and the negative conjugate of \(\alpha^2-4\) give quartic irreducibility and the stated Salem conjugates.
The pair \((A_j,B_j)\) belongs to the codifferent for each \(j\), is strictly positive even at \(j=q\), and the last pair is the image of the first under \(\alpha^2\).
In the integral basis \(\alpha,\alpha^2\), the coefficient \(l=x^2A+\alpha^2B\) of a proposed strict improvement lies between zero and \(1+1/\delta\), so it equals one.
The open bound \(B<B_{j-1}\) then forces the second coefficient to be at least \(j\).
This proves every half-open step, including the junctions under unit scaling.
I obtained \(1+j(q-j)\) at the left endpoints and \(1+x+j(q+1-j)\) as the right endpoint limits after multiplying by \(\delta^2\).
Their minimum and maximum give (4), with \(\nu=1/\delta^2\), and their ratio is asymptotic to \(\Delta/4\).
The trace-one witness attains the minimum positive integral trace.

For the uniform bound, the dual of the scaled codifferent is the inversely scaled order, whose nonzero vectors have coordinate product of absolute value at least one and length at least \(\sqrt m\).
Disjoint balls therefore give the stated shell count, and the Gaussian tail is bounded by \(\sum_{j\ge1}(1/4)^{mj}\le1/15\), with a strict improvement from \(5e^{-\pi}<1/4\).
Unfolding the periodization with the [Gaussian transform](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) bounds the shifted-to-unshifted theta ratio by \(8/7\).
Completing the square gives the stated two-sided coordinate-tail union bound \(3/4\) at \(r=\sqrt{\log(4m)/\pi}\).
The positive box consequently contains a lattice point after determinant-one rescaling since \(\prod_i L_i=(2r)^m\).
This checks the coefficient in (5) for the original codifferent and hence the larger admissible lattice.

All five displayed conclusions hold under the stated hypotheses.
The all-cap loss of order \(\Delta\) is relative to the positive norm minimum, and the quartic examples have \(\tau\to\infty\).
The bounds give no uniform positive lower bound for \(\log\tau\) over unbounded degrees.
The external unit theorem was used at its recorded order-level interface.
Its source proof was outside this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole argument](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole argument](#finding) | [Lattice and all caps](../../claims/Yin_C_G0914_v26.md#cap) | Complete statement and proof of the bilateral trace module, existence, and both inequalities for both modules. |
| [Whole argument](#finding) | [Small-cap liminf](../../claims/Yin_C_G0914_v26.md#small) | Complete statement and proof of sharpness along shrinking caps in trace degrees two and three. |
| [Whole argument](#finding) | [Quartic staircase](../../claims/Yin_C_G0914_v26.md#quartic) | Complete family, endpoint optimality, norm and trace minima, oscillation, discriminant loss and Lehmer scope. |
| [Whole argument](#finding) | [Simultaneous cap](../../claims/Yin_C_G0914_v26.md#uniform) | Complete lattice duality, Gaussian periodization, tail estimate and positive-box proof for the degree-dependent cap. |
| [Whole argument](#finding) | [Trace-dual formula](../../ledger/Yin_L_G0462_v135.md#minimum) | The formula \(O^\vee=S'(M)^{-1}O\) for the monogenic trace order and its use in the norm denominator and the quartic calculation. |
| [Whole argument](#finding) | [Unit theorem for orders](../literature/Con26/Yin_U001.md#con26-u001) | Applicability of the full logarithmic unit lattice theorem to the totally real order \(\mathbb Z[M]\) in the liminf argument. |
| [Whole argument](#finding) | [Gaussian transform](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | The normalized one-dimensional Gaussian Fourier transform used in computing the Fourier coefficients of the periodized Gaussian. |
| [Whole argument](#finding) | [Small neutral variation](../../claims/Yin_C_G0147_v187.md#salem) | The comparison with existence of positive reciprocal weights at every neutral cap for the conjugates of a fixed Salem number. |
