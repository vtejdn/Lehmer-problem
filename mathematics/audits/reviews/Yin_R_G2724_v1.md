---
author: Yin
---

# Independent review of shared recurrence samples and congruence restrictions

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T18:24 UTC I found the full statement and proof of [C986 v6](../../claims/Yin_C_G0986_v6.md#statement) valid at SHA-256 AF43825F519E2567A87DC81490E92A5B7B5427C1477613D396A9F15C0023AEB3.
I worked for Yin in an isolated agent context and took no part in developing the proof.
I reported my initial findings from the fixed text and the relevant mathematical inputs before consulting assessment decisions, earlier findings or source inspections.
I then checked the cited interfaces and their evidence without using strategies, drafts or development discussions.

The estimates hold for every allowed \(P\), \(N\ge d\) and prescribed zero set with \(1\le r\le d\).
Only the application of the full sample factorization needs the additional hypothesis on positive powers.
The obstruction concerns upper bounds valid on the whole comparison class.
It gives no existence assertion for a nonzero bounded integer recurrence in a prescribed coset and no conclusion on Task completion.

## Real solutions and the covariance maximum

The two unit end coefficients give unique extension even for \(N=d\), so entries beyond the chosen window in the Hankel matrix are well defined.
The first \(d\) entries recover the spectral coefficients by the invertible Vandermonde matrix.
Evaluating \(P(z)/(z-\alpha_i)\) at the roots gives \(P'(\alpha_i)\) at the selected root and zero elsewhere.
Its coefficients are integral polynomials in \(\alpha_i\), and the Hankel factorization gives \(H=|\operatorname{disc}P|\prod_i|c_i|=\prod_i|\ell_i|\).
The equations of \(E\) are rational, so it contains a nonzero rational vector.
If one form vanished at that vector, all its conjugates would vanish there, contradicting injectivity.

The covariance constraints define a compact set since the diagonal bounds control every entry by positivity.
Rank-one covariances give \(\mathcal B\ge\mathcal M>0\), so each \(w_i\) is positive at a maximizer even when the covariance is singular.
Either the real or the imaginary part of \(\ell_i(X)\) has variance at least \(w_i^2/2\), giving \(\Pr(|\ell_i(X)|\le u w_i)\le 2u/\sqrt\pi\) by the density maximum.
Integrating at \(u=e^{-t}\) bounds the mean total positive logarithmic loss by \(2d\).
The event of loss at most \(8d\) has probability at least \(3/4\).
Each ambient coordinate has two-sided tail at most \(2e^{-t^2/2}\), including variance zero, so the cube of radius \(\sqrt{2\log(4N)}\) has probability at least \(1/2\).
The intersection therefore yields \(\mathcal M\ge e^{-8}\mathcal B/\sqrt{2\log(4N)}\) without independence among the forms.

## Conjugate minors and covolumes

For projection covariance, the row norms in a real orthonormal basis are the \(w_i\).
Changing to an integral basis multiplies each absolute maximal minor by \(v\).
Hadamard's inequality on the translates of an invertible minor gives
\[
 b(A_I)\le \log v+\frac rd\sum_i\log w_i .
\]
Transitivity gives the single-label frequency \(r/d\) without requiring transitivity on pairs.
Each difference divides the alternating evaluation determinant before specialization, and the differences for distinct unordered pairs are nonassociate prime polynomials.
The quotient after specialization is a nonzero algebraic integer.
The weights \(b(\alpha_i-\alpha_j)\) are nonnegative by integral norms and sum to \((d/2)\log\delta\) by the absolute discriminant.
In a uniform translate of \(I\) the probability of including a given pair is at least \(\max(0,2r/d-1)\) by the union bound on the two omissions.
Invariance of the weights thus gives \(b(A_I)/r\ge b_r\log\delta\), including the empty pair set at \(r=1\).

Coordinate restriction sends the solution lattice into an integer lattice with torsion-free image, so its kernel is primitive.
The map on the orthogonal quotient is contractive because it acts on the shortest real representative of each class.
The image has covolume at least one by its integral maximal minors, also with the rank-zero convention.
Extending a kernel basis and projecting the other basis vectors gives \(e^{dh_N}\ge v\).
Combining the two bounds on \(b(A_I)\) gives \(\mathcal B\ge\delta^{b_r}e^{-dh_N/r}\), proving (1).

## Sample determinants and lattice cosets

Full degree of the powers gives simple powered root lists, disjoint for different steps since their total measures are \(n\mu\).
The normalized derivative determinant contributes no factorials, and the extra node powers have joint modulus one.
The order index gives \(|\operatorname{disc}P_n|=|\operatorname{disc}P| I_n^2\).
With \(\Delta=|\operatorname{disc}P|\), each offset change contributes \(H D(B_n)/\sqrt\Delta\) in absolute value.
These are determinant multiplications, valid also when a coefficient vanishes, and they give (2) with the full factor of C986 v4, (3).
The determinant restricts to a nonzero polynomial on the solution space exactly when \(\mathcal F>0\), as required for \(a=\sqrt{\mathcal F}>0\).
Each determinant term uses \(K\) entries counted with multiplicity, so sharing variables preserves homogeneity and (2) ensures degree exactly \(K\).
The time and offset bounds imply \(N\ge M(K-1)+d\ge K\) for the largest step \(M\).

For general \(F\), scaling on \(E\) gives the exact real maximum and taking the leading term along a maximizing ray gives \(|F_K(x)|=a\mathcal M^K\).
The covering hypothesis applies to \(-z\) and to every support point of \((A-R)B\).
It gives a representative of norm at most \(R\) and a lattice point in \(AB\) losing at most \(R\) times the dual norm of each chosen functional.
The resulting support inequalities imply the claimed convex containment since the hull is compact.
At \(U\ge4KR\) one has \(A-2R=(U-(2K+1)R)/K\ge U/(4K)\).

The convex combination for the prescribed mean gives independent finite choices of the \(v_i\).
Sign averaging kills every term except those containing every sign once, leaving the \(K!\) permutations of the multilinear term.
Independence then substitutes the means in every slot.
All signed sums with the chosen representative stay in the coset and have norm at most \(R+KA=U\).
Taking absolute values and using \((K!)^{1/K}\ge K/e\) proves (5) with constant \(1/(4e)\).
Each compatible residue vector has an integer representative zero on \(Z\).
Rounding any point of the coordinate subspace to the nearest multiple of \(q\) in each free coordinate gives \(R=q/2\) for the lattice, hence the threshold \(2qK\) including equality for every such coset.

## Exclusion and source scope

The strict upper estimate gives a normalized maximum below \(H_0^{s/K}=H_0^{1/d}\) by compactness of the real class or finiteness of the bounded coset.
To exclude a proposed solution this way, the class must contain it and identity (2) must apply to it.
The real or coset lower bound therefore implies (6) with absolute losses.
For \(r=d\), the term \(\tfrac12\log\delta\) from the minor and the same contribution from the upper bound on \(h_N\) add to \(\log\delta\).
Indeed the evaluation Gram determinant is \(\delta^d e^{2dh_N}\), and the product of the squared row norms is at most \(N^d e^{2(N-1)\mu}\).
For \(N=d^{1+o(1)}\) and \(\mu N/d=o(\log d)\), both the measure loss and the double logarithm are \(o(\log d)\).
This gives the stated exponent \(3/2\) at \(U=d^2\), and \(q\le d^2/(2N)\) suffices for every admissible sample degree.
With \(r/d\ge\theta>0\), dropping the nonnegative discriminant gains leaves the exponent \(B-1/(2\theta)-o(1)\), positive for the stipulated fixed \(B\).
The lengths in C986 v5 use \(A=\min(\mu^{-1/2},\log d)\), hence \(N\le d(\log d)^2\) and \(\mu N/d\le\sqrt\mu\log d\) on shrinking sequences.
They meet both asymptotic conditions, and prescribing \(d-\lceil\theta d\rceil\) zeros leaves dimension at least \(\theta d\).

The selected decisions for C986 v1, v2, v4 and v5 cover the inputs below.
I found no unresolved premise or source issue in these uses.
I checked the recorded root formula for total logarithmic measure and the monic resultant convention, with no use of a normalized height assertion.
I did not reread the original publications, re-audit the unrelated estimates in those inputs or test a bound on a smaller class requiring the full integral recurrence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C986 v6 statement](../../claims/Yin_C_G0986_v6.md#statement) | All parameters, (1)–(3), real maximum, shared positions and nonzero sample factors. |
| [Finding](#finding) | [Covariance](../../claims/Yin_C_G0986_v6.md#covariance) | Conjugate forms, positivity, compactness, degenerate laws and both bounds. |
| [Finding](#finding) | [Minors](../../claims/Yin_C_G0986_v6.md#minor) | All ranks in (4), divisibility, pair frequencies, quotient volume and (1). |
| [Finding](#finding) | [Polarization](../../claims/Yin_C_G0986_v6.md#polarization) | Every indicated subspace, lattice and translate, support functions, signs and thresholds in (3) and (5). |
| [Finding](#finding) | [Exclusion](../../claims/Yin_C_G0986_v6.md#consequence) | Class membership, direction of (6), both asymptotic ranges and the comparison with C986 v5. |
| [Finding](#finding) | [C986 v1 recurrence](../../claims/Yin_C_G0986_v1.md#count) | Polynomial hypotheses, extension, discriminant and full integer lattice. |
| [Finding](#finding) | [C986 v2 notation](../../claims/Yin_C_G0986_v2.md#statement) | Euclidean covolume and normalization of \(h_N\). |
| [Finding](#finding) | [C986 v2 growth](../../claims/Yin_C_G0986_v2.md#growth) | Upper bound in (1) for every \(N\ge d\). |
| [Finding](#finding) | [C986 v4 hypotheses](../../claims/Yin_C_G0986_v4.md#question) | Degree of every positive power and original word setting. |
| [Finding](#finding) | [C986 v4 identity](../../claims/Yin_C_G0986_v4.md#identity) | Time and offset constraints, Hankel factorization, full factor in (3) and extension to real solutions. |
| [Finding](#finding) | [C986 v5 criterion](../../claims/Yin_C_G0986_v5.md#statement) | Scale and exponent of the proposed single-solution bound. |
| [Finding](#finding) | [C986 v5 cube](../../claims/Yin_C_G0986_v5.md#cube) | Coordinate tails and prescribed zero positions. |
| [Finding](#finding) | [C986 v5 lengths](../../claims/Yin_C_G0986_v5.md#records) | Shrinking-sequence choice and prescribed positions for the comparison. |
| [Finding](#finding) | [Finite Gram estimate](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | Equation (2) with all distinct roots and the absolute discriminant. |
| [Finding](#finding) | [Confluent determinant](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | Normalized derivative columns and multiplicities in (2). |
| [Finding](#finding) | [Power index](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Full-degree lists and the discriminant ratio in (1)–(3). |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Recorded total logarithmic measure including unit-circle roots. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Recorded absolute resultant for monic polynomials. |
| [Finding](#finding) | [R2719](Yin_R_G2719_v1.md#finding) | Earlier coverage of the lattice and evaluation estimate. |
| [Finding](#finding) | [R2720](Yin_R_G2720_v1.md#finding) | Earlier coverage of the volume normalization and upper bound. |
| [Finding](#finding) | [R2722](Yin_R_G2722_v1.md#finding) | Earlier coverage of the sampled determinant and its factors. |
| [Finding](#finding) | [R2723](Yin_R_G2723_v1.md#finding) | Earlier coverage of the Gaussian tails and the comparison lengths. |
