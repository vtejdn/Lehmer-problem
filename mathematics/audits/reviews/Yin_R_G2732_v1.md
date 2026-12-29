---
author: Yin
---

# Independent review of rounding in the recurrence lattice

<a id="finding"></a>
## Exact shifts and the two bounded applications

At 2026-12-29T19:09 UTC I completed the mathematical check for Yin of the entire [C986 v14 candidate](../../claims/Yin_C_G0986_v14.md#statement), SHA-256 `6DF6363585B2D2ACA393682C92E0687485A59E898DBE645FC02ED8A143A00D9E`.
I was the isolated reviewing agent and took no part in developing the proof.
I formed and reported my initial findings from the candidate before consulting dependency assessments or earlier reviews, without reading proposer discussion, drafts or defenses.
I then checked the cited mathematical inputs, their applicability and the recorded source evidence.
I find the proof complete at its stated scope, including the two possibly different roundings and the two separate choices of generators.
All the cited project propositions used here have been accepted at the needed scope, including the arithmetic refinement of v13.

### Integrality and uniformity in the list length

The product in the denominator of the \(i\)-th partial fraction coefficient is \(P'(\alpha_i)/\alpha_i^{d-1}\).
The triangular numerator map followed by reversal therefore identifies the integral solutions with the full power basis of the order, intertwining forward shift with multiplication by \(t\).
Irreducibility makes every nonzero integral word invertible in the real algebra, which also proves zero rounding error for one generator.
For a consecutive pair the complex Hankel matrix factors as a Vandermonde matrix times the diagonal of the root coefficients times the transpose.
Its row norms are at most \(2U\sqrt d\) even at \(N=2d-1\).
Each nonzero linear factor has mean logarithm \(\log\max(|a_i|,|b_i|)\), including when it vanishes on the circle, so the determinant bound controls every edge separately without a hypothesis on powers of the roots.

For any ordering, elimination along consecutive pairs uses division in the real algebra only.
Replacing the parameters by elements of the order preserves the kernel relations and hence the exact target starting from any integral lift.
Every multiplier receives at most two errors, so each pair can be rounded separately without a probability loss depending on the list length.

### Volume, Gaussian mass and coefficient control

In the metric before division by \(h\), a nonreal pair contributes two factors of \(s_i\) to volume since the unweighted real coordinates are \(\sqrt2\) times real and imaginary parts.
The covolume is \(h^d=\sqrt\Delta\prod_i s_i\), and \(\prod_i|P'(\alpha_i)|=\Delta\) gives \(\sqrt\Delta\prod_i R_i=1\).
The normalized shift is still normal and rationally irreducible, with singular values \(|\alpha_i|\).
Its slope range and zero mean bound every rank-\(k\) primitive quotient volume by \(e^{k\mu}\).
Duality and saturation therefore give weak stability of \(e^\mu R^*\) in the normalized metric.

In LRR26, Corollary 4.4, use dimension \(d\ge2\) and width \(e^\mu/s\).
For example \(C=2\sqrt e\) gives the inner exponential \((2d)^{-2}\), and \((1-(2d)^{-2})^d\ge1-1/(4d)>2/3\).
Removing the origin gives the claimed nonzero mass bound.
RS24, Theorem 1.2, gives the same bound at \(s=10e^\mu(\log d+2)\), with the stated extra factor in the error.
The Fourier phases have modulus one, so the ratio of any two translated masses is at most three.
The norm of a form in the normalized metric is at most \(h\) when its original norm is at most one.
Completing the square and optimizing at \(z=\pm2\pi w/(hs)^2\) give the asserted tails, whose union costs at most \(60d(2d)^{-4\pi}<1\).

At most \(2d\) real evaluation forms and \(2d\) coefficient forms are needed on one pair.
For the derivative weights the geometric mean is \(\delta\).
Dividing \(P\) from the end appropriate to \(|\alpha_i|\) uses only powers of modulus at most one in the coefficient sums.
The interpolation rows thus have Euclidean norm at most \(\sqrt d\|P\|_1\), while the vectors with entries \(a_i v_i/P'(\alpha_i)\) or \(b_i v_i/P'(\alpha_i)\) have norm at most \(\|v\|_*\).
This gives both bounds in (3) for the same choice of parameters.

### One list for all bounded targets

The length hypotheses imply \(N=d^{1+o(1)}\) and \(N/d\to\infty\), as required for v10.
Rotating a maximizing value of each nonzero coefficient functional produces a real form of norm \(L_i\).
Flipping one maximizing sign changes the squared norm by \(4-4\sigma_i\langle f_i,z\rangle\le0\), which protects all projections at once.
The v7 translated mass estimate with index one and \(r=1\) works for all \(N+d\) unit or smaller forms.
With \(b=\exp(h_N+\rho_N)\) as in v7, the resulting \(4b d^{1/4}\sqrt{\log(8(N+d))}\) error is \(o(U/(d\log d))\).
Thus \(2w\) is nonzero, small enough and in the required parity subgroup.
For any allowed prime set, v10 supplies the fixed pair with uniform determinant and generation properties.
For every \(y\in\mathcal B\) the ratios \(c_i(y)/c_i(2w)\) respect conjugation and have modulus at most \(4d\sqrt N\log d\) by the projection bounds.
The Vandermonde column norms give \(\delta\le d e^{2\mu}\), so the maximum absolute evaluation of this common real multiplier and the error in (2) fit the claimed \(d^3\log(2d)\) bound.

In v13 the choice \(W=U/(2\log d)\) and splitting each doubled nonzero word give at most \(2q+8\) generators independently of the target.
The uniform determinant guarantee survives all these choices by the uniformity in the prescribed sum in v10.
For each \(y\in\mathcal B\) the list supplies an integral lift and real coefficients of size \(O(\sqrt N\log d)\).
The estimate \(D/\delta\ll d^{5/2}\log(2d)/\sqrt\delta\) in (3) gives the claimed coefficient bound, which also absorbs the initial coefficients.
The v11 comparison concerns the possible loss in the available upper estimate for \(\|P\|_1\).
It supplies no lower bound for necessary coefficients and no existence assertion about shrinking records.

I relied on the stated project results at the interfaces below and on the recorded source checks for Den09, LRR26 and RS24.
I did not re-audit the full upstream proofs or original papers, assess Task completion or perform formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Rounding statement](../../claims/Yin_C_G0986_v14.md#statement) | All finite hypotheses, integral solvability, both choices of error bounds, absolute constants and alternative width. |
| [Finding](#finding) | [Consecutive pairs](../../claims/Yin_C_G0986_v14.md#edges) | Integral identification, single generator, determinant average and exact kernel elimination in any order. |
| [Finding](#finding) | [Weighted rounding](../../claims/Yin_C_G0986_v14.md#metric) | Entire metric, dual mass, simultaneous forms, interpolation and accumulation of errors. |
| [Finding](#finding) | [Bounded targets](../../claims/Yin_C_G0986_v14.md#bounded) | Both lists, order of choices, all asymptotic conditions, prime exclusions, determinants, generation, estimates and limitations. |
| [Finding](#finding) | [Partial fractions](../../claims/Yin_C_G0986_v4.md#example) | General numerator formula alone, independent of the Salem family. |
| [Finding](#finding) | [Hankel determinant](../../claims/Yin_C_G0986_v4.md#identity) | Ordinary Vandermonde factorization extended to complex combinations. |
| [Finding](#finding) | [Circle mean](../literature/Den09/Yin_U001.md#mahler-measure) | Normalized one-variable root formula and logarithmic singularities. |
| [Finding](#finding) | [Recurrence and growth](../../claims/Yin_C_G0986_v7.md#setting) | Integral continuation, coefficient conventions, length hypotheses and bound on the covering parameter. |
| [Finding](#finding) | [Translate estimate](../../claims/Yin_C_G0986_v7.md#gaussian) | Equation (4) at index one and isotropic width. |
| [Finding](#finding) | [Covering proof](../../claims/Yin_C_G0986_v7.md#covering) | Translated moments and tails for arbitrary unit forms, including the enlarged list of projections. |
| [Finding](#finding) | [Coefficient metric](../../claims/Yin_C_G0986_v12.md#metric) | Finite covolume and normal shift calculation only. |
| [Finding](#finding) | [Shift estimate](../../claims/Yin_C_G0926_v1.md#statement) | Rational irreducibility, normality and slope spread in (2). |
| [Finding](#finding) | [Primitive quotients](../../claims/Yin_C_G0926_v1.md#filtration) | Rankwise upper volumes and dual lower bounds. |
| [Finding](#finding) | [Gaussian duality](../../claims/Yin_C_G0926_v5.md#duality) | Translated Fourier expansion, normalized covolume and phases. |
| [Finding](#finding) | [External bound](../../claims/Yin_C_G0926_v9.md#external) | LRR26 v2, Corollary 4.4, equation (4.6) at the rescaled width. |
| [Finding](#finding) | [Weak stability](../../claims/Yin_C_G0926_v9.md#weak-stability) | Volume condition for every sublattice in its own span. |
| [Finding](#finding) | [Source evidence](Yin_R_G1606_v1.md#finding) | LRR26 version, dimension convention, Gaussian normalization and scope of prior source inspection. |
| [Finding](#finding) | [Alternative mass](../literature/RS24/Yin_U001.md#mass) | Theorem 1.2 including the origin and effect of reciprocal logarithmic width. |
| [Finding](#finding) | [Prime and length ranges](../../claims/Yin_C_G0986_v10.md#statement) | Applicability of the hypotheses and permitted prime count. |
| [Finding](#finding) | [Prescribed sums](../../claims/Yin_C_G0986_v10.md#pairs) | Nonzero even input, uniform near-maximal determinants, exclusions and generation by shifts. |
| [Finding](#finding) | [Real right inverse](../../claims/Yin_C_G0986_v13.md#statement) | Range of word sizes, degree restriction and uniform coefficient estimate before splitting. |
| [Finding](#finding) | [Arithmetic refinement](../../claims/Yin_C_G0986_v13.md#pairs) | Doubling, removal of zero terms, halving coefficients, common list and cardinality. |
| [Finding](#finding) | [Coefficient comparison](../../claims/Yin_C_G0986_v11.md#fibers) | Equation (5) for measure at most one and the limitation of the resulting upper estimate. |
