---
author: Yin
---

# Review of the paired traces, resultants and centered power profiles

On 2026-12-10 at 21:50 UTC I independently checked the five sections of the completed G0147 version 48 candidate.
I had reviewed strict interlacing and fixed Pisot completions in separate materials, and had worked on projected-angle data and primitive interpolation bounds in other claims.
I did not develop this paired-conductor construction or its profile and union-interlacing arguments.
I received the completed candidate without the author's development dialogue or a mathematical summary of its proof.

<a id="finding"></a>
## The matching window and the diverging Haar profiles hold for the stated reducible inputs

At each fixed \(r\), the least odd prime among the \(q_i\) is eventually smaller than every \(p_i\), and all three prime pools are disjoint for large \(Y\).
The cyclotomic conductors in either input are distinct, exceed one, and are coprime to every prime divisor of \(a<Y\) except possibly two in the shifted case.
For even \(a<Y\), powering the primitive \(2n\)-th roots sends them bijectively to the primitive \(n\)-th roots when \(n=n_S,n_T\), since \(n\) is odd and coprime to \(a\).
The odd powers permute the original primitive sets.
The fixed Salem seed has no torsion conjugates, and its sole largest-modulus conjugate ensures all powers preserve degree, so neither repetitions nor additional intersections occur in the finite window.
Both inputs are squarefree monic reciprocal units of the same degree and measure \(\mu_0\).
They have the stated two cyclotomic factors in addition to the fixed seed.

The map \(\omega\mapsto\omega^H\) from the primitive \(n_U\)-th roots has full \(H\)-element fibers over the primitive \(\ell U\)-th roots, since only the already present prime \(\ell\) is deepened.
Summing powers along the fibers first gives zero unless \(H\mid k\), and then gives the factor \(Hc_\ell(k/H)\).
The two remaining Ramanujan sums cancel up to the first \(v=k/H\) divisible by a prime of \(ST\), including those \(v\) divisible by \(\ell\) alone.
At \(v=\min q_i\) their sum has absolute value \(v\) and \(c_\ell(v)=-1\).
The unshifted added trace therefore has absolute value \(K=Hv\), and the shift changes its sign at this odd index.
This proves the exact first difference \(2K\) and also the projected-angle statement since all the added roots lie on the circle.
The degree has order \(Y^{2b-2}\) at fixed \(r\) and \(K\) has order \(Y^{b+r-3}\).
Removing one entire prime-power part from either possible added conductor leaves at least a constant times \(Y^b\): removal of \(\ell\) gives this order, removal of a larger odd prime leaves exponent at least \(2b-r-3\ge b\), and removal of two retains the entire odd conductor.
The downward cyclotomic resultant formula holds also at index one and excludes all exceptions in the claimed shorter range.
The arbitrary subpower functions give \(A(d)<Y\), \(\sqrt d B(d)=o(Y^b)\), and \(A(d)\sqrt d B(d)=o(K)\) eventually for every fixed \(r\), with \(r-2>0\) in the last comparison.
Taking successive sufficiently large stages therefore preserves the joint quantifiers in (1).

For the unshifted factors squaring preserves the primitive spectra.
For the shifted factors it gives precisely their odd partners, and after the common dilation the extra log is the stated sum of cyclotomic quotients.
In the Möbius expansion the shared divisor one cancels because the two squarefree supports have opposite parities.
The other terms give twice \((2^r-1)+(2^{r+1}-1)\) distinct formal monomials, each with coefficient of absolute value one.
For every nonzero bounded integer coefficient vector the corresponding sum of formal monomials is a nonzero polynomial, of degree at most \(r+2\).
The elementary root bound for independent samples in finite sets applies with their minimum cardinality; dyadic prime intervals provide cardinality \(\gg_r Y/\log(2Y)\) by the cited prime estimate.
The box of relations in the proof has \(O_r(Y^{1/4})\) elements, so the union bound and exclusion of repeated primes leave a choice.
As \(Y\) increases through such choices, every fixed nontrivial torus character eventually integrates to zero on the associated single-circle sample.
Clipping the log ratio gives continuous tests and costs at most the number of monomials times the Haar marginal tail, so the directional first moments converge at each fixed stage.
The cosine series gives variance \(2\sum_{j\ {\rm odd}}j^{-2}=\pi^2/4\).
Symmetry absorbs the signs, and uniform integrability from the bounded second moment after normalization yields the limiting positive part \(\sqrt{\pi/8}\) per square root of the number of terms.
The fixed seed alters a directional expectation by at most its fixed absolute logarithmic-ratio mean, also after the large dilation of the added terms.
Choosing the diagonal only after the fixed-stage limits yields the asserted two-sided divergence.

For the actual and squared lists, every torsion point lies in one of two regular grids of total denominator at most \(4d\) once \(\varphi(n_U)/n_U\ge1/2\).
This bounds the multiplicity count in each half-open cell by \(4d h_j+2\).
Charging cells at most twice to their smaller-denominator endpoint gives \(\sum h_j^2\ll M^{-2}\sum_{q\le M}\varphi(q)/q^2\ll M^{-2}\log(2M)\).
The resulting sum of containing-cell widths is \(O(1+d\log(2M)/M^2)\) uniformly in the diagonal, including possible endpoint roots.
The angle-by-angle interpolation estimate is geometric and applies to torsion angles.
This supplies the width estimate directly for the present inputs, whose resultants do vanish at the orders of their own torsion factors.
The radial projection costs and the degree-bounded angular rounding and finite truncation then compare each centered test with either true directional Haar mean to the asserted bounded error on the critical window.

For the union of either pair of primitive trace spectra, strict alternation gives positive residues and the monic polynomial division gives integral moments at the trace nodes.
The reciprocal moment recurrence consequently gives an integer-valued cyclic function with positive circle mass \(2\sum v_y\).
Its evaluation at \(-2\) in the partial-fraction identity gives \(\sum v_y<4(2+c)\) since every \(2+y<4\), and the exterior trace gives \(c<e^m+e^{-m}\).
On restricting to the subgroup of order \(S\), the frequencies from its own conductor have order exactly \(S\) and those from the other conductor become trivial, since \(S,T\) are coprime and both large conductors have the same extra factor \(\ell H\), or \(2\ell H\).
The first difference kills the trivial contribution, remains nonzero by positivity of the aggregated primitive coefficients, and costs at most twice the own-spectrum mass.
Applying the same argument at \(T\) and adding gives \(\Lambda_S+\Lambda_T\le4\sum v_y<16(2+e^m+e^{-m})\).
The separated-prime estimate is applied at fixed \(r\) before choosing \(Y\), yielding \(m\ge r\log(4/\pi)-O(1)\) on the common diagonal.
This cost concerns strict interlacing with the entire torsion union.
The two profile examples are reducible and assert squarefreeness of powers only through the stated window.
I found no gap in the five sections.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Matched inputs](../../claims/Yin_C_G0147_v48.md#pair) | True integral polynomials, common degree and measure, finite power squarefreeness and scope. |
| [Finding](#finding) | [First trace and resultant exceptions](../../claims/Yin_C_G0147_v48.md#prefix) | Ramanujan cancellation, exact first difference, downward orders and subpower windows. |
| [Finding](#finding) | [Centered growth](../../claims/Yin_C_G0147_v48.md#growth) | Möbius signs, nonresonant prime choices, clipping, normal constant and diagonal. |
| [Finding](#finding) | [Finite comparison](../../claims/Yin_C_G0147_v48.md#centered) | Direct widths for torsion, actual barycentric projection and finite truncation. |
| [Finding](#finding) | [Interlacing with both spectra](../../claims/Yin_C_G0147_v48.md#interlacing) | Integral cyclic moments, separate restrictions, removal of constants, factor 16 and limiting cost. |
| [Finding](#finding) | [Fixed Salem seeds](../../claims/Yin_C_G0147_v26.md#seed) | Existence of a fixed positive-measure seed with the required full power degrees. |
| [Finding](#finding) | [Cyclotomic resultants](../literature/Lou97/Yin_U001.md#lou97-u001) | Downward prime-power exceptions including index one. |
| [Finding](#finding) | [Prime interval support](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Prime number theorem at modulus one. |
| [Finding](#finding) | [Cyclotomic Gaussian comparison](../../claims/Yin_C_G0147_v27.md#gaussian) | Gaussian directional expectation for comparison, with the present variance recomputed. |
| [Finding](#finding) | [Two-endpoint interpolation](../../claims/Yin_C_G0147_v44.md#compression) | Geometric estimate on each cell, without the torsion-free arithmetic estimate. |
| [Finding](#finding) | [Centered cell means](../../claims/Yin_C_G0147_v47.md#centered) | Signed barycentric jumps and radial projection. |
| [Finding](#finding) | [Rounded first moment](../../claims/Yin_C_G0147_v47.md#integer) | Finite truncation and uniform Haar error on the degree scale. |
| [Finding](#finding) | [Positive trace residues](../../claims/Yin_C_G0147_v35.md#salem) | Interlacing signs, leading weight and exterior trace bound. |
| [Finding](#finding) | [Separated-prime norm](../../claims/Yin_C_G0147_v40.md#limit) | Limiting minima at \(r\) and \(r+1\) prime divisors. |
