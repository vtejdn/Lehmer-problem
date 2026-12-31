---
author: Yin
---

# Independent review of the inverse construction and extreme roots at unequal ranks

## Finding

I found no unresolved mathematical gap in the [statement of C1011 v7](../../claims/Yin_C_G1011_v7.md#statement), its proof or the additional necessary condition (17).
The equivalence concerns the positive real trace class.
The inverse construction requires a prescribed trace polynomial, and the proposed opposing estimate for (17) remains open.

I reviewed the entire working candidate for Sheng Yin at 2026-12-31T06:24 UTC, with SHA-256 `74ECE1F31CB3CDBBE48E5868D384026F3B8088AC0D8B6CE07384443786AE83E0`.
I was the delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
The assignment identified the [continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples), the [multiplication test](../../strategies/Yin_S_G0075.md#mechanism) and earlier adoption identifiers.
I formed my initial findings from the candidate and the mathematical passages of its inputs with assessment histories withheld.
I then checked the relevant decisions, R2963 at its integral limit and the source evidence.
I received no earlier verdict on this candidate or defense of its proof.
This finding covers the intermediate argument only.

### Cost, inverse dimensions and quantifiers

With zeros included in dimension \(n\), the first list has vanishing symmetric sums above \(r\), and the coefficient at index \(r\) is nonzero since \(s\ge r\).
Reversing the rank inequality strictly without exchanging the lists would give \(e_r(b)=0\).
Each omitted zero contributes \((z+1)^2\) and a trace of four contributes \((z-1)^2\).
A larger trace gives a reciprocal pair with exactly one positive logarithmic contribution.
Jensen's formula retains the leading coefficient and counts all pairs with multiplicity.
For a monic integral lift of zero cost all roots have modulus one and are nonzero.
The characteristic polynomials of powers of its integral companion matrix have uniformly bounded integer coefficients at fixed degree, so each root has a finite set of powers.
An exterior root has infinite order.

In either lift the term indexed by \(j\) begins at \(z^j\) with coefficient \(c_j\).
Triangular recovery therefore works after scaling, and the leading coefficient forces any nonzero clearing scalar to be an integer of modulus at least two when \(f\) is nonintegral.
For a check on extraction, take \(n=3\), \(a=(5,5)\) and \(b=(1,1,0)\).
The reduced output is \((X-5)(X-5/3)\), so a monic integral factor can retain positive cost even with whole denominator three.

For \(s>r\ge2\), each \((s)_j\) with \(1\le j\le r\) divides \(n=(s)_r\) and hence \((n)_j\).
The multiplier from the ones cancels the inverse ratio exactly.
Both padded lists have zeros and positive entries once all roots of \(A\) are known to be positive.
At fixed \(U\), coefficient convergence after rescaling preserves the opposite signs on disjoint positive intervals about its simple roots.
For the uniform choice the squared Vandermonde is a nonzero integer by the trace matrix, so bounding the other differences by five gives separation at least \(5^{1-\binom r2}\).
The product gives minimum root at least \(5^{1-r}\).
Both lower bounds exceed \(2d_0\), hence every endpoint has modulus of \(U\) at least \(d_0^r=5^{-r^3}\).
Summing \(-\log(1-\ell/s)\le2\ell/s\) bounds \(\log M_j\) by \(r^2/s\le1/2\).
This gives an endpoint error at most \(2r^2 11^r/s<d_0^r\) uniformly before \(U\) is chosen.
The example at \(s=8\) gives the coefficients \(35,165\) in signed convention and discriminant \(565\).

Failure of the trace gap selects monic irreducible factors containing a root above four by primitivity and monicity.
Their positive costs tend to zero by additivity and nonnegativity.
The largest root is bounded by \(2+2\cosh\mathcal E\), so eventually the roots are at most five and every bounded degree range contains only finitely many possibilities.
The degrees thus tend to infinity and separability permits the uniform inverse with \(r/n_r\to0\) and \(\Delta=r/s_r\to0\).
The reverse implications use inclusion of this prescribed family and positivity of all reduced roots.
No step constructs the required small trace costs.

### Variation and the finite bounds

The permutation average assigns probability \(1/\binom n\ell\) to each subset received by \(\ell\) specified slots.
Reciprocal scaling cancels, and the derivatives keep all other coordinates fixed.
For the diagonal specialization, averaging the reciprocal differences preserves \(\Im q>\beta |q|^2\) by convexity even after padding by zeros when at least one summand is nonzero.
A nonzero constant diagonal stays constant.
The forbidden increment contradicts the opposite weak inequality, including on the real boundary.
Padding the first list and inverting permutations interchanges the lists with the harmless factor \(t^{n-r}\) for nonreal \(t\).
Conjugation, the common sign at negative \(t\) and the nonzero constant coefficient give strict positivity under the stated rank conditions.

With only the opposite list constrained to be nonnegative, the increment producing a zero \(1/R_w\) for \(R_w\ne0\) must lie in the open upper half-plane for \(\Im t>0\).
The sign of the imaginary part of \(R_w\), reality of the poles and decay at infinity force (7) by the leading Laurent term.
This allows an empty sum and forces the partial derivative to vanish at any multiple root.
A positive increment moves one copy at each pole into the following gap or last ray.
Coincidence with a retained root preserves the ordered comparison.
Decreasing two coordinates without bound is legitimate here and gives the mixed derivative sign above the spectrum.
At the averaged largest root that sign applies by continuity and independence of the mixed derivative from both slots.
Repeated extreme averaging reduces the squared deviation by half the squared range, which forces convergence to the mean.
Continuity of ordered real roots and deletion of all but one largest second entry give respectively \(\max x_i\le L\) and \(\mu\Delta\le L\).
For a common shift the transformed entries satisfy \(x_i'\le t x_i/(t-qM_x)\) with positive denominator.
The largest root for the transformed list is bounded by \(tL_0/(t-qM_x)<t\), and monotonicity covers partial increments.

The two Euler identities give \(\sum x_iE_i=\sum y_jD_j=rW\).
Omitting one factor gives \(rtT=\sum x_i+\sum x_i^2E_i\).
The mixed derivative sign orders \(E_i\) with \(x_i\), and nonnegativity orders \(x_iE_i\) as well.
Summing the pairwise products of differences gives \(\sum x_i^2 E_i\ge\mu rW\), proving (8).
For \(g\), perturbing \(t\) downwards forces the vanishing increment at \(p\) into the lower half-plane, giving the required reversed sign on taking the limit.
A nonreal pole would violate that sign or conjugation.
Monotonicity on the negative ray and the shift bound exclude real poles below \((t-L)/(HL)\).
The sign gives negative residues and at most a nonnegative linear slope, which must vanish by nonnegativity on the negative ray.
This proves (9) including a constant \(g\).
The mixed terms sum to \(\sum_j(D_p-D_j)=nD_p-rT\) since the direction vanishes at \(p\).
Thus \(rT(1+HD_p)=(n+rW)D_p+g'(0)\).
The leading term of \(-\Phi_{y_p}\) makes \(D_p>0\), and division after dropping \(rT\) gives (1) with error \(L/[r(t-L)]\).

### Projection and squarefree limits

Differentiating \(n-r\) times and multiplying by \(r!/n!\) gives the coefficient ratio \(\binom r\ell/\binom n\ell\) including the original zero entries.
The constant term survives at \(s=r\).
Substitution into the rank \(r\) convolution cancels \(\binom r\ell\) exactly in (10).
For the derivative estimate \(M_1M_3-M_2^2\ge0\) gives concavity of \(K\).
At \(K(z)=\alpha>0\) the sum has at least two positive terms before each differentiation, so \(w=z-\alpha\) stays strictly above all roots.
The tangent at \(w\) yields \((1-K'(w))/K(w)\le1/\alpha\).
The decreasing logarithmic derivative of the derivative polynomial then locates its shifted largest root at most at \(w\).
Iteration keeps \(\alpha\) fixed, including the last step to degree one.
When \(n=r\) no step is needed.
The bounds on the two reciprocal averages follow from the unit mean and \(0\le y_j\le H\).
With \(z=\sqrt{H/\rho}\) one has \(\rho z=H/z=\sqrt\Delta\).
Using \(H+z\) above and \(z\) after reflection gives the upper factor \((1+\sqrt\Delta)^2\) and lower factor at least \(-\sqrt\Delta+(1-\rho)/(1+\sqrt\Delta)\).
Comparison uses the actual positive minimum and maximum of \(q\), so even a negative lower estimate is harmless and no uniform lower bound on \(x_i\) is needed.
For \(r=1\) the output root is exactly \(x_1\).
A scalar second list has normalized entries one and copies the first normalized spectrum.
A scalar first input requires \(r=s=n\) and simply rescales the second spectrum.
All-zero lists lie outside \(1\le r\le s\), where \(S>0\).

Translation by \(-2\) puts the traces in the interval of the large factor argument of C1003 v2.
Irreducible degrees tending to infinity exclude both branch points, so the lifted roots are distinct and their maximum absolute log modulus \(\varepsilon\) tends to zero.
For reflected points \(w_i\), the two distance identities in C904 v341 and smoothing by \(0<v<1\) bound \(|1-vw_i\bar w_j|\) below by \(\sqrt v e^{-2\varepsilon}|z_i-z_j|\).
The sum of the ordered off-diagonal log distances is the log absolute discriminant and is nonnegative.
After division by the squared lift degree the diagonal costs at most \(\log(1/(1-v))\) divided by that degree.
The remaining \(2\varepsilon-\tfrac12\log v\) vanishes in the successive degree and \(v\uparrow1\) limits.
The series has nonnegative squared moments, so each fixed nonzero phase mode vanishes by radial convergence and conjugation.
Counting each trace twice and approximating on a compact interval gives the cosine law without any additive convolution hypothesis.
Squarefreeness bounds the total degree at fixed factor cutoffs, and a persistent large factor error would contradict the growing degree argument.

The translated law has mean two and transform \(1/\sqrt{t(t-4)}\) by the half-angle integral.
For fixed \(t>4\) the resolvents are eventually uniformly bounded and \(\mu\ge1\) by the nonzero integral product.
Thus (1) gives (11) on any subsequence with \(\Delta\ge\epsilon>0\).
Only after this limit does \(t\) decrease to four, contradicting the transform on squarefree outputs.
Now \(r/s\le\Delta\) and (2) give the asserted rank and relative limits there.

### Multiple roots and the residual polynomials

At a multiple root the two first derivatives in unequal second slots vanish by (7), and their difference forces the mixed derivative to vanish.
Separate affinity makes the final two-slot polynomial identically zero.
This step would fail for a scalar second input.
In the coordinates \(Te+Ve'\) the directional derivative is ordinary differentiation in \(T\).
The multiplicity at the direction stays unchanged until annihilation, while every other old root loses one copy and every new gap root is simple by degree counting.
This includes the original point at infinity, which becomes finite in those coordinates.
Just before annihilation the degree is \(d\ge3\), and the form has all roots at the finite direction \(c\).
Tracing this multiple root back gives original multiplicity \(m=d+\#\{\text{earlier slots unequal to }c\}\).
Thus \(c=t_0/\alpha>0\) occurs in at least \(n-m+1\ge n-r+1\) second slots.
This excludes \(s\le n-r\) and eventually forces a unique majority value for all multiple roots.
Equal multiplicities of conjugates and monicity make it an integer, and nonscalarity gives \(1\le k<r\).
Since \(s\ge n-k\), this finishes (3).

In (12) the unique possible leading order at \(c\alpha\) for \(m_\alpha\ge k\) uses all \(k\) deviations on copies of \(\alpha\).
Its coefficient is nonzero since their product is \(e_k(z)\) and the remaining distinct values differ from \(\alpha\).
In particular \(m_\alpha=k\) gives no root there.
The backward count puts every multiple root in this calculation, so \(D_c\) removes all of them completely.
Truncation preserves conjugacy classes, giving integral \(D_c,B_c\) and integral squarefree \(F_c\) by monic division.
The residual degrees equal \(h\ge k\).
By (13) both residual spectra are bounded by \(4+o(1)\), and \(B_c\) still contains each distinct removed root.
Bounded \(h\) would confine \(L\) to a finite set along a subsequence, impossible for \(L>4\) tending to four.
As a boundary test, take \(n=r^2\), all \(a_i=1\), and \(b\) consisting of \(n-1\) ones and \(1+3r\).
Then \(f=(X-1)^{r-1}(X-4)\) and \(h=k=1\) for \(r\ge3\).
Strict exterior occurrence is essential here.

Raising the entries below \(c\) leaves at most \(k\) deviations, hence retains \(D_c\).
Subtracting its counting function preserves both ordered comparisons and subtracting its trace preserves both differences in (14).
The shift bound gives a common upper bound of \(15\).
The first trace difference divided by \(h\) is at most \(\rho Lk/[(1-k/n)h]\to0\), so the increased residual has the same limit as the squarefree residual.
The product of the truncated unscaled first roots is a positive integer, giving mean log of the \(\beta_i\) at least \(\log c\).
For fixed \(\epsilon>0\) the derivative of \(\log(\epsilon+x)\) is at least \(1/(15+\epsilon)\) on the comparison interval.
Thus (16) controls both \(\log c\) and the second mean displacement by the limiting regularized integral.
The integral decreases to zero by domination using the integrable circle logarithm of \(|1+e^{i\theta}|^2\).
This avoids taking weak limits of unbounded logarithms of empirical roots.
Integrality forces \(c=1\) eventually, the second mean displacement vanishes, and \(u\ge1\) gives the final bound of (4).
The truncated spectrum now has the same atomless law.
An atom of mass at least \(k/h\) at a bounded moving point would survive on a converging subsequence if \(k/h\) failed to vanish.
Likewise a positive lower bound for \(h/r\) with \(\Delta\ge\epsilon\) would leave a positive multiple of the divergent transform in (11), since every removed root contributes positively at fixed \(t>4\).

### Arithmetic condition and sources

The first \(k\) rows defining \(D_k(A)\) have nonzero integer diagonal, so their determinant clears every admissible last coordinate.
Translation gives rational \(d_j\), and counting subsets containing the \(j\) selected deviations gives the multiplier \(\binom{\ell}{j}\) after normalization.
Integrality of the whole output supplies all rows.
Since \(e_k(z)\ne0\), clearing gives \(D_k(A)\ge\binom nk/|e_k(z)|\).
The largest-entry estimate and \(u\ge1\) give \(|z_j|\le5n/r\), and \(\binom nk\ge(n/k)^k\) proves (17).
The proposed little-oh upper bound would contradict this lower bound on the specified subsequences.

I found the source evidence adequate at the uses below.
I checked the displayed definition and nonnegative-root statement in MSS15 arXiv v2 on pages 3 and 4, the [operator on page 10](../../literature/pdf/MSS15--arxiv-v2.pdf#page=10) and the [inequality on page 22](../../literature/pdf/MSS15--arxiv-v2.pdf#page=22).
The local proofs supply positivity and the positive-shift inequality independently of the source proofs and equality clause.
I used the recorded Den09 convention and Hay59 centered formula including the boundary argument, the Hun74 primitive product rule over the integers and the Enc26 approximation statement after rescaling.
I checked the applications and the two Smy08 identifications through their cited records without conducting new full source proof audits.
The earlier equal-rank, prime and extraction results serve as comparisons.
Neither general factor exclusion nor a verdict on the common Lehmer contract follows from this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1011_v7.md#origin) | I checked the relation to the two nonscalar inputs and the earlier restricted tests. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1011_v7.md#statement) | I checked the two ranks, scalar convention, cost, quantifiers and all assertions (1)–(4). |
| [Finding](#finding) | [Lift](../../claims/Yin_C_G1011_v7.md#lift) | I checked the zero and circle factors, torsion conclusion, triangular recovery and leading cost. |
| [Finding](#finding) | [Inverse](../../claims/Yin_C_G1011_v7.md#inverse) | I checked integrality, cancellation, positivity, uniform dimensions and the quadratic example. |
| [Finding](#finding) | [Gap](../../claims/Yin_C_G1011_v7.md#gap) | I checked both inclusions and the growing irreducible factor construction. |
| [Finding](#finding) | [Polarization](../../claims/Yin_C_G1011_v7.md#slots) | I checked the subset weights, half-plane specialization, zero padding and strict positivity. |
| [Finding](#finding) | [Monotonicity](../../claims/Yin_C_G1011_v7.md#interlace) | I checked residues, common roots, mixed derivatives, averaging and the two maximum tests. |
| [Finding](#finding) | [Shift](../../claims/Yin_C_G1011_v7.md#shift) | I checked factorization, scaling and coordinatewise comparison for bounded increments. |
| [Finding](#finding) | [Largest entry](../../claims/Yin_C_G1011_v7.md#outlier) | I checked both Euler sums, (8), the poles and derivative in (9) and the division giving (1). |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G1011_v7.md#projection) | I checked the normalized derivative, rank change, fixed shift iteration, reflection and both bounds in (2). |
| [Finding](#finding) | [Integral limits](../../claims/Yin_C_G1011_v7.md#arcsine) | I checked translation, squarefree factor cutoffs, the transform and the order of limits in (11). |
| [Finding](#finding) | [Multiplicity](../../claims/Yin_C_G1011_v7.md#multiple) | I checked two-slot vanishing, infinity, annihilation, the backward count and integer majority. |
| [Finding](#finding) | [Division](../../claims/Yin_C_G1011_v7.md#residual) | I checked exact vanishing orders, integral residuals, support coverage and growth of the degree. |
| [Finding](#finding) | [Logarithm](../../claims/Yin_C_G1011_v7.md#log) | I checked both traces, regularization, the unit majority, atom exclusion and the residual fraction. |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G1011_v7.md#coefficients) | I checked the triangular system, rational deviations and the direction and conditional use of (17). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1011_v7.md#scope) | I checked the distinction between edge control, small total cost and separately extracted factors. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the trace class with the unrestricted total measure including leading coefficients. |
| [Finding](#finding) | [C1011 v1 statement](../../claims/Yin_C_G1011_v1.md#statement) | I checked the equal ranks and small rank proportion in the denominator comparison. |
| [Finding](#finding) | [C1011 v1 lift](../../claims/Yin_C_G1011_v1.md#lift) | I checked the triangular change of coefficients shared by both lifts. |
| [Finding](#finding) | [C1011 v2](../../claims/Yin_C_G1011_v2.md#statement) | I checked the positive limiting multiplicity hypotheses of the prime comparison. |
| [Finding](#finding) | [C1011 v3](../../claims/Yin_C_G1011_v3.md#statement) | I checked the separate rational factor setting and its extraction hypotheses. |
| [Finding](#finding) | [C999 v2](../../claims/Yin_C_G0999_v2.md#composition) | I checked the one-slot diagonal identity and the change from the disk to a half-plane. |
| [Finding](#finding) | [C1003 v2](../../claims/Yin_C_G1003_v2.md#integer) | I checked the large irreducible factor argument in (5) for translated squarefree spectra. |
| [Finding](#finding) | [C1003 v2 decision](../../claims/Yin_C_G1003_v2.md#decision-almost-scalar-input) | I verified selection of the integral limit argument and its review. |
| [Finding](#finding) | [R2963](Yin_R_G2963_v1.md#finding) | I verified coverage of the trace lift, discriminant estimate and compact approximation in (5). |
| [Finding](#finding) | [C904 v341](../../claims/Yin_C_G0904_v341.md#arcs) | I checked the pointwise reflection and smoothing identities used through C1003 v2. |
| [Finding](#finding) | [Enc26](../literature/Enc26/readme.md#uniform) | I checked the compact interval approximation used to pass from trace moments to weak convergence. |
| [Finding](#finding) | [MSS15 definition](../literature/MSS15/Yin_U001.md#finite-free-definitions) | I checked the signed coefficients and dimension in Definition 1.4, equation (4). |
| [Finding](#finding) | [MSS15 theorem](../literature/MSS15/Yin_U001.md#mss15-u001) | I checked the statement scope of Theorem 1.6 for nonnegative roots including zeros. |
| [Finding](#finding) | [MSS15 edition](../literature/MSS15/readme.md#yin-arxiv-v2) | I verified the retained arXiv v2 edition used for Section 1.5 and Lemma 4.4, equation (18). |
| [Finding](#finding) | [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability normalization. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction by removing monomials and retaining every boundary multiplicity. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen signs and integrability used in the lift and residual log limit. |
| [Finding](#finding) | [Smy08 torsion](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the Kronecker identification allowing products and repetitions. |
| [Finding](#finding) | [Smy08 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the monic product of squared differences used for uniform separation. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked monic factor integrality for extraction, the majority value and conjugacy truncation. |
