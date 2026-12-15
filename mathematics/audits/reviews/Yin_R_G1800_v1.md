---
author: Yin
---

# Independent review of relative-bit prediction for a dyadic polynomial pair

<a id="finding"></a>
## Whole-proof finding on C0932 v1

**I support the complete statement at its specified scope, including (1)–(4), the arithmetic and parity assertions, both examples and the conditional criterion (12).**
The entropy and density formulas use \(\sigma>0\).
The zero-noise assertions are separate.
The comparison with S8 is for the same pair at cost \(O(j)\), with a possible change of the exponential precision constant.
The proof gives neither a positive gap nor a sequence of positive total logarithmic measures tending to zero.

I reached this finding at 2026-12-15T05:33 UTC as a separate Codex reviewer for Yin, the human record author.
I took no part in development or repair and received no proposer dialogue, defense or earlier verdict on this candidate.
Before inspection I verified the working file [Yin_C_G0932_v1](../../claims/Yin_C_G0932_v1.md#statement), lines 1–471, 28,490 bytes, SHA-256 `B976D718204E68E3DB6E1D6730A933370F950E3DAC049A1516D6F4845793878A`.
The supplied integrated base was `6c612ede108739dbeb6fe668bc5aa6ff27e14834`.
The digest identifies the pre-decision text independently of that base.
I read the assignment, rules, contracts and allocation, then the candidate, mathematical inputs and source passages.
The S8 comparison included the status of C147 v206, which supplies no premise here.
I formed my own findings before consulting the project reviews of the dependencies and compared their actual bindings with the passages used below.
This is a mathematical review without proof-assistant verification, adoption or Task completion review.

The statement binding refers to lines 13–91 of this input.
At lines 13–14 the explicit `statement` anchor and the heading `## Statement` identify the same passage but yield two matches for `#statement` in the repository checker.
This locator needs disambiguation for registration and creates no uncertainty about the mathematics reviewed.

### Joint law and the true past

Coprimality excludes common circle zeros, so \(W\) has a positive minimum and the weighted Gram form is positive definite.
Real coefficients make the moments even and real.
Integrating \(\log W\ge\log 2+\log|A|+\log|B|\) gives the stated lower bound on \(K\), including circle roots by logarithmic integrability.

The largest input index is \(3d-1\).
Thus the vanishing character condition is polynomial equality, with no wrap or lost term.
Coprimality and integral division by monic \(B\) give exactly \((Bc,-Ac)\) with \(\deg c<d\), allowing zero.
Before multiplication by \(2\pi\), the real Gaussian phase has variance \(\sigma^2 c^{\mathsf T}Qc\).
A character on just one output has zero expectation unless trivial, whereas \(c=1\) gives a nonzero mixed expectation for every finite noise level.
Doubling the frequencies replaces \(\sigma\) by \(2\sigma\).
Conditional on the Gaussian vectors each individual output is Haar, so the residual \(T\) is independent of each separately.

The last \(d\) first-vector columns of \(M\) form a triangular block with unit diagonal.
This gives a Haar image under the reference law.
For positive noise the absolutely convergent Fourier series of \(g_\sigma\circ M\) has precisely the required coefficients.
The resulting positive continuous densities have bounded logarithms at each fixed input and positive scale.
Consequently (6) computes mutual information against the correct product measure.
At zero noise the joint law is supported on \(M=0\), a reference null set, so no difference of infinite entropies is used.

Translation by \(b/2\) in the first output fixes the surviving characters when \(B(S)b=0\bmod 2\).
The two endpoint coefficients let one extend arbitrary values on any consecutive \(d\) positions in both directions uniquely.
Translation fixes \(U,V,T\) and acts transitively on the chosen block of relative bits.
This proves conditional uniformity without assuming independence of the whole bit list.
Congruence of the two filters makes (7) valid modulo two for the chosen representatives.
At step \(t\), the equations before \(t\) are known and the next unknown enters with coefficient one.
Thus \(T=0\) gives perfect prediction with the true past.

Under reference Haar measure the discarded bits are independent fair bits independent of the doubled outputs.
After fixing the past and a target value, the remaining relative bits parametrize the later half shifts bijectively by the same triangular recurrence, including the empty set at \(t=d-1\).
The past has density \((L_0+L_1)/2\), so integrating the optimal conditional bias gives one quarter of the reference mean of \(|L_0-L_1|\).
This difference in absolute value is invariant under the target and later half shifts.
It can therefore be evaluated at the full Haar residual even though the representative \(x\) need not itself be Haar.
This proves (1), including measurability at ties.
Convolution by the additional wrapped noise commutes with the averages and translations and contracts the \(L^1\) norm.
The zero-noise optimum supplies the endpoint of monotonicity.

### Information and the uniform converse

Averaging all half shifts retains precisely the even frequencies, giving \(g_{2\sigma}(2x)\).
Each entropy increment has integrand \(h\psi(b)\) with \(h=(p+q)/2\) and \(b=|p-q|/(2(p+q))\) for the two translates.
Invariance under precisely the same shifts as in (1) changes its integral to the actual expectation of \(\psi(b_t)\).
The second derivative and endpoint chord give \(2b^2\le\psi(b)\le2b\log 2\), with the upper endpoint defined by continuity.
Summing telescopes by Haar preservation under doubling.
Taking the mean of the squares over the posterior and then over the \(d\) positions yields the factor \(2a_\sigma^2\).

Jensen and Parseval give the lattice sum with exponent \(-4\pi^2\sigma^2c^{\mathsf T}Qc\).
The residual at position \(s\) minimizes the weighted norm of a monic polynomial of degree \(s\).
Its log modulus has nonnegative mean, so the residual length is at least \(K\), also for \(s=0\).
The triangular expansion leaves only later coordinates in each shift.
Nonnegativity permits successive summation starting with \(c_0\).
At scale \(1/(2\sqrt\pi\,\sigma\ell_s)\) the nonnegative Fourier coefficients of the periodized Gaussian give the centered maximum on \(\mathbb Z\).
The resulting product is bounded by \(\Theta(\sigma K)^d\), without an independence assumption.

For the converse, unfolding the bounded periodic logarithm and retaining the real Gaussian summand gives
\[
 I_\sigma/d\ge-\log(\sqrt{2\pi e}\,\sigma)-(\log\det Q)/(2d).
\]
Here the standardized quadratic form has expectation \(d\).
The proof needs the full determinant \(\Delta_{d-1}\) before any ratios of successive determinants are taken.
For \(P=(A+iB)/(1+i)\) the common boundary phase gives \(W=2|P|^2\).
The change to \(P,P^\dagger\) has determinant of modulus one, so the product of the cross distances is \(R\).
Folding the two root lists costs \(e^{2dL}\) in the denominators and bounds the energy by \(2dL-\log R\).
In C147 v84 the first \(d\) convolution columns are complete in dimension \(2d\).
The complementary inverse minor is the Gram matrix of the last \(d\) inverse rows.
Adding the omitted columns increases it in positive semidefinite order and gives the inverse-weight determinant \(e^S\).
The Cauchy determinant and change of basis cancel the squared Vandermonde for distinct interior roots, with continuity at collisions since the factors have no circle zeros.
This proves \(\det Q\le K^{2d}e^{2dL}/R\) at the required size.
The nonzero integral resultant gives \(H\le K^2/\sqrt2\) even for repeated roots within a filter.

Telescoping (2) over \(r\) doublings bounds the drop divided by \(d\) above by \(2r(\log 2)a_\sigma\).
For the specified \(\sigma\) and \(r\), \(1\le 2^r\sigma K<2\) and \(r\log 2<\log(512K^2)\).
The geometric bound \(\Theta(1)<2\) leaves a positive numerator at least \(\log(128K/5)\), and \((128/5)^2>512\) gives \(1/4\).
If \(\log K\le C_1j\), any fixed \(C>3C_1\) eventually includes this noise level.
Conversely an advantage of \(1/100\) forces \(\log\Theta(\sigma K)\ge 2/10^4\).
The series \(\Theta\) tends to one as its argument grows, by domination for arguments at least one.
Hence \(\sigma K\) is absolutely bounded, giving (4) on the very subsequence in question.

### Arithmetic and parity

Inversion preserves the multiset of roots and their product is one, so the full lists have the asserted endpoints and reciprocity.
The sign product (8) holds with multiplicities.
The first squaring gives one digit modulo two and every subsequent squaring gains one by coefficient contraction, giving congruence modulo \(2^k\).
For degree-preserving nontorsion unit minima the two lists are irreducible of equal degree and different positive measures, hence coprime.

The calculation uses all \(d/2\) rational coordinates of the original reciprocal polynomial.
At each denominator prime the normalized reductions of both factors in (8) are nonzero and their product remains nonzero even in characteristic two.
The two squared polynomials have distinct minimum valuations \(-2js\) and \(-js\).
The entries of \(Q\) read indices \(d+s'-t'\) as \(0\le s',t'<d\), omitting only the two integral endpoints.
This proves (9) simultaneously prime by prime, including the value \(-6j\) for the exact denominator \(\ell^3\) in C917 v174.
In the triangular trace basis the correction \(2\ell^{-3}V\) has leading valuation \(-3\), strictly below every competing contribution.
A nonintegral coefficient prevents descent of the corresponding linear filter modulo one on changing an input lift.
The covariance still makes sense over the reals.
No inference from the matrix to denominator recovery by the scalar advantage is justified or needed.

The odd output uses the even input shifted once in its odd-coefficient term, giving the factor \(w\) in the lower left entry.
The two unit columns diagonalize both symbols at \(w=z^2\), and (8) gives \(\det\mathcal B=A\).
Inner products of complete rows multiply the symbol entry by \(w^{s-t}\).
At positive noise the mixed Fourier coefficient differs from the independent product by the factor \(\exp(-4\pi^2\sigma^2Q_{01})\).
Frequencywise diagonalization alone therefore supplies no parity independence.

### The two controls

The target bit is fair and independent of \(T\), so the scalar observation has two equally weighted half translates.
Its first cosine gives the stated lower bound and the remaining Fourier tail vanishes uniformly as \(\sigma^2Q_{tt}\to\infty\).
For \(t\ge1\) the true past also determines \(T_{t-1}\).
Multiplication of the difference cosine by the target sign leaves the real part of the first character of \(T_t-T_{t-1}\).
The variance factor in (10) is the squared norm of the difference of the two shifted filter rows.

For \(6j\mid d\), the positive-sign cofactor is exactly \(z-1\).
The Salem minimum has the displayed coefficients and exterior root tending to two.
The singleton exterior fiber has cardinality equal to the relative field degree in characteristic zero.
This verifies preservation under powering the root independently of substitution into the polynomial.
For \(2h\mid j\), evenness of \(d/h\) makes the product at opposite signs in (11) exactly the next numerator at \(z^2\).
At \(\sigma=4^{-j}\) the variance in (10) is \(O((9/16)^j)\) uniformly over \(t\ge1\).
Omitting \(t=0\) costs at most \(1/(2d)\) in the average.
Differentiation at one gives \(F_j(1)=(3-d)3^{j-1}\), so the scalar variance is bounded below by a positive constant times \(d(9/16)^j\) eventually.
It diverges by the prescribed growth of \(\log d/j\).
The difference variance \(2\sigma^2(Q_{00}-Q_{01})\) tends to zero while \(\sigma^2Q_{00}\) diverges, giving \(Q_{01}\ne0\) eventually.
The comparison concerns only the current scalar residual, and the original measure tends to \(\log 2\).

For the torsion example, the ratio in C917 v147 is \(\Phi_N/\Phi_{2N}\).
For fixed prime count \(r\), the largest active divisor dominates each fixed nontrivial character as the separation grows.
Truncation costs at most \(2^r\) times the one-coordinate integrable tail under either law.
The independent signed sum of \(l=2^r\) terms has second moment \(lv\) and fourth moment \(lw+3l(l-1)v^2\), so its first absolute moment is at least a constant times \(\sqrt l\).
The mean is zero, giving half that moment for the positive part.
Choosing separation for each \(r\) before increasing \(r\) justifies \(t_N\to\infty\).
The odd component is permuted by each dyadic power, while the primitive dyadic component has \(j/2\) choices mapping to the prescribed sign.
This gives exactly the two disjoint powered lists, of common degree \((j/2)\varphi(N)\).
Since \(\log K\ge(j/2)t_N\), even the left endpoint \(e^{-Cj}K\) of the scaled range tends to infinity for every fixed \(C>0\).
Equation (2) gives uniform decay over that range.
The original measure is zero and the powered minima lose degree for \(j>2\).

### The conditional criterion

Below both fixed cutoffs the scalar content and zero roots can be discarded and a positive-measure irreducible unit factor chosen.
In the norm descent the extensions of each embedding have equal moduli, giving \(m(\gamma)=m(\alpha)/f>0\) with strictly smaller degree.
Descent terminates and Smyth's bound gives reciprocity at the endpoint.
The linear exceptions are torsion, and inversion therefore gives an even degree with constant term one.
The largest allowed dyadic integer exists eventually and satisfies \(M_0/3<j\mu\le2M_0/3\), including equality at the upper end.

C917 v111 applies with \(p=2\), full lists and no correction.
In its fixed-prime proof \(b=j/2\to\infty\), \(\mathcal L=\varnothing\) and the omitted harmonic list vanishes.
The signed depth is positive and the total depth is \(3j\mu/2\le M_0\).
Every negative exterior base squares to a positive one.
At a fixed occupied rank \(T\) the actual Euler count through its index \(N\) is at most \(T\).
Under bounded difference cost divided by \(b\), the radial estimate and reflection give a common variation bound through \(2N\) eventually for each fixed \(T\).
The trimmed bound of v110 (2) then covers \(N\) once \(\log b\ge2A\) in its notation.
Its bound is independent of \(T\), contradicting integrality for a larger fixed rank.
The surviving exterior pole ensures such ranks exist.
Division by the further fixed factor two preserves divergence.
Thus \(m(A-B)/j\to\infty\), and \(|A-B|\le\sqrt{2W}\) forces \(\log K/j\to\infty\) on this same hypothetical sequence.

For fixed \(C>0\), failure of infinitely many successes means one admissible sequence with eventual **strict** inequality in (12), with no uniform margin.
Negating existence of an absolute \(C\) places \(\forall C>0\) before the choice of sequence.
The conditional decay actually holds on each admissible sequence for every fixed \(C\), with the starting index allowed to depend on \(C\).
A genuine witness to (12) would already contain a shrinking positive-measure sequence.
The conditional implication and the two controls supply no such witness.
For the same pair, \(h(A,B)\le\log K\le h(A,B)+\tfrac12\log 2\) by the pointwise maximum comparison.
Consequently (4) concerns linear growth in \(j\) of that height.
It does not equate this estimate on individual pairs with bounded height after optimizing over arbitrary auxiliaries or signed power combinations.

### Sources and limits of reuse

I found no unresolved source premise at the checked scope.
I used the recorded total-measure convention, cyclotomic description, Kronecker theorem and nonreciprocal gap at statement and applicability depth.
The coefficient contraction agrees with Mazur–Petrenko for the integral companion matrix at prime two.
The coefficient norm calculation agrees with the Gauss norm comparison in R1672.
The finite covariance proof does not require an asymptotic determinant theorem.
I checked the following attributions directly in the indicated arXiv editions, without auditing their source proofs.

* [Gun11 v2, pp. 3–4](https://arxiv.org/pdf/1002.0042#page=3), Corollary II.3 and Example II.4, give equal-prior error \((1-V)/2\) and the lower divergence bound with \(V\) half the \(L^1\) distance.
  Here \(V=2a_{\sigma,t}\), and the sum of the two relative entropies is twice the equal-weight Jensen–Shannon divergence.
* [MTB+22 v2, pp. 2 and 12](https://arxiv.org/pdf/1805.11257#page=12), Definition III.10 and Corollary III.11, give the equal-weight normalization and upper bound \(V\log 2\).
* [LYLW19 v7, p. 7](https://arxiv.org/pdf/1411.0187#page=7), (5)–(7) and (10), give the volume correction, nested difference, addition and unwrapped comparison.
  Whitening gives the smaller lattice \(Q^{-1/2}\mathbb Z^d\), and scaling its half by two doubles the noise.
  Taking logarithms in nats gives the stated ordering of \(I_\sigma,I_{2\sigma}\).

These are comparisons for identities derived in the proof.
No coding theorem is required.
The current proof bodies of C926 v5 and C917 v111 differ in digest from the candidates in R1584 and R1693.
I checked the current Gaussian series and centered maximum directly, and checked the current fixed-prime argument including the earlier-mass qualification in v111.
The qualifications in R1584 about the discrete optimizer and spectral bound are outside the Gaussian input here.
I reused the earlier findings only at the scopes bound below, without a new recursive audit of all their proofs.
The two items in the current erratum concern torsion averages and tensor normalizations.
Neither the disputed orbit estimates nor the insertion norm or certificate weights enter this argument, including the local coefficient calculation taken from C928 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0932 v1 statement](../../claims/Yin_C_G0932_v1.md#statement) | Lines 13–91, all pair hypotheses, normalizations, assertions (1)–(4), examples and conditional limits. |
| [Finding](#finding) | [Experiment](../../claims/Yin_C_G0932_v1.md#experiment) | Input lengths, distributions, fractional parts, true past, measurable maxima, translations and noise domains. |
| [Finding](#finding) | [Common input](../../claims/Yin_C_G0932_v1.md#argument) | Complete character lattice, (5)–(6), marginals, dependence, recurrence and uniformity for every block. |
| [Finding](#finding) | [Likelihood](../../claims/Yin_C_G0932_v1.md#likelihood) | Lift congruence (7), zero noise, triangular averaging, reference measure, optimum and monotonicity. |
| [Finding](#finding) | [Information](../../claims/Yin_C_G0932_v1.md#bits) | All entropy differences, posterior law, endpoint chord, squares and telescoping in (2). |
| [Finding](#finding) | [Converse](../../claims/Yin_C_G0932_v1.md#converse) | Both Gaussian estimates, determinant normalization, constants in (3), uniformity and both directions of (4). |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G0932_v1.md#arithmetic) | Full power lists, (8)–(9), all denominator primes, exceptional place and torus restriction. |
| [Finding](#finding) | [Parity](../../claims/Yin_C_G0932_v1.md#phases) | Both filter rows, determinant, eigenvectors, finite covariance and dependence test. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0932_v1.md#separation) | Scalar optimum in the large-variance limit, (10)–(11), degree preservation and both limits at the specified scale. |
| [Finding](#finding) | [Torsion](../../claims/Yin_C_G0932_v1.md#torsion) | Separated products, multiplicities, integrality, height lower bound and uniform loss of advantage. |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G0932_v1.md#criterion) | Descent, dyadic endpoints, divergence on the same pair, (12), order of quantifiers and lack of an existence conclusion. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_G0932_v1.md#sources) | Gun11 v2 pp. 3–4, MTB+22 v2 pp. 2 and 12, LYLW19 v7 p. 7, precise conventions and attribution only. |
| [Finding](#finding) | [Total logarithmic measure](../literature/Den09/Yin_U001.md#mahler-measure) | Den09 v1 §1, pp. 1–2, circle probability, integrability at zeros and the unnormalized root formula. |
| [Finding](#finding) | [Gaussian conventions](../../claims/Yin_C_G0926_v5.md#gaussians) | Real span, dual, translate and scale in the exponential. |
| [Finding](#finding) | [Gaussian periodization](../../claims/Yin_C_G0926_v5.md#duality) | Unfolding, convergence, positive Fourier coefficients and centered maximum only. |
| [Finding](#finding) | [Gaussian transform](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | Lines 192–202, Fourier sign, normalization and variance conversion. |
| [Finding](#finding) | [Lattice cell](../../claims/Yin_C_G0914_v26.md#uniform) | Lines 157–159, covolume and unfolding only. |
| [Finding](#finding) | [Prediction determinant](../../claims/Yin_C_G0147_v77.md#determinant) | Size, index order and weighted norm for the full Toeplitz section. |
| [Finding](#finding) | [Folded energy](../../claims/Yin_C_G0147_v84.md#energy) | Real reciprocal pair, resultant, normalization and (1) with multiplicities. |
| [Finding](#finding) | [Finite compression](../../claims/Yin_C_G0147_v84.md#section) | Lower residual bound and determinant inequality inside the proof of (2) at size d. |
| [Finding](#finding) | [Spectral factor](../../claims/Yin_C_G0147_v72.md#minimum) | Reciprocal factorization and constant at zero. |
| [Finding](#finding) | [Sylvester change](../../claims/Yin_C_G0147_v74.md#determinant) | Root and coefficient conventions for the paired determinant. |
| [Finding](#finding) | [Covariance determinant](../../claims/Yin_C_G0147_v74.md#covariance) | Cauchy formula and continuation to repeated interior roots. |
| [Finding](#finding) | [Power congruence and descent](../../claims/Yin_C_G0911_v1.md#digits) | Full-list (3) at prime two and reduction to reciprocal unit minima preserving every power degree. |
| [Finding](#finding) | [Coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits) | Integral powering map, repeated roots and gain of one digit. |
| [Finding](#finding) | [Congruence attribution](../../claims/Yin_C_G0345_v206.md#congruence) | MP10, Theorem 1.1(ii), p. 184, for the integral companion matrix. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), degree decrease, unit preservation and the positive log measure at the new endpoint. |
| [Finding](#finding) | [Smyth input](../literature/Smy08/Yin_U002.md#smy08-u002) | Survey §5.1, (15), used by C911 v1 below the strict cutoff. |
| [Finding](#finding) | [Reciprocity](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Inversion, sign exceptions and total measure convention. |
| [Finding](#finding) | [Primary theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, algebraic integer endpoint below the plastic number. |
| [Finding](#finding) | [Kronecker theorem](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Monic integer polynomials with nonzero constant term and all roots in the closed disk, applied to the Salem cofactor and positivity for nontorsion units. |
| [Finding](#finding) | [Observation rank](../../claims/Yin_C_G0910_v16.md#observations) | Rational perturbation space and combined rank at the original degree only. |
| [Finding](#finding) | [Powered coefficients](../../claims/Yin_C_G0928_v2.md#denominator) | Local multiplicativity and full-list norm at one prime at a time, without tensor estimates. |
| [Finding](#finding) | [Gauss norm attribution](Yin_R_G1672_v1.md#sources-and-application-limits) | Fab13b Part I v4, §§2.1–2.2.1, pp. 4–5, coefficient maximum and unit disk. |
| [Finding](#finding) | [Rational control](../../claims/Yin_C_G0917_v174.md#statement) | Existence and exact denominator of the monic reciprocal input only. |
| [Finding](#finding) | [Rational mesh](../../claims/Yin_C_G0917_v174.md#mesh) | Equation (3), valuation of the correction and triangular basis. |
| [Finding](#finding) | [Exceptional place](../../claims/Yin_C_G0917_v174.md#exception) | Which prime is excluded and what clearing the denominator costs. |
| [Finding](#finding) | [Salem family](../../claims/Yin_C_G0345_v682.md#statement) | Positive sign, n divisible by six, exterior root, cofactor and limiting measure. |
| [Finding](#finding) | [Salem roots](../../claims/Yin_C_G0345_v682.md#roots) | Winding, simplicity, reciprocal pair, cyclotomic exclusions and limit at two. |
| [Finding](#finding) | [Ratio convention](../../claims/Yin_C_G0917_v147.md#data) | Order of numerator and denominator and positive logarithmic integral. |
| [Finding](#finding) | [Separated cyclotomic products](../../claims/Yin_C_G0917_v147.md#obstruction) | Equation (7), separation, truncation, moment bound and diagonal choice. |
| [Finding](#finding) | [Cyclotomic polynomials](../literature/Bel17/Yin_U001.md#bel17-u001) | Bell 2017, pp. 3 and 6–7, primitive roots, degree, integrality, divisor factorization and irreducibility. |
| [Finding](#finding) | [Prime-power divergence](../../claims/Yin_C_G0917_v111.md#statement) | First limit of (2) under (1) at fixed prime two, without corrections. |
| [Finding](#finding) | [Product parameters](../../claims/Yin_C_G0917_v111.md#data) | Empty prime subset, normalization by half the dyadic exponent and complete signed depth. |
| [Finding](#finding) | [Euler list](../../claims/Yin_C_G0917_v111.md#identity) | Integral coefficients, reflected exterior signs, power assignment and surviving pole. |
| [Finding](#finding) | [Harmonics](../../claims/Yin_C_G0917_v111.md#missing) | Zero omitted list in this specialization. |
| [Finding](#finding) | [Radial contradiction](../../claims/Yin_C_G0917_v111.md#radial) | Fixed occupied ranks, earlier masses, common interpolation bound and precise order of choices. |
| [Finding](#finding) | [Fixed prime](../../claims/Yin_C_G0917_v111.md#prime) | Conversion from the half exponent to the full exponent. |
| [Finding](#finding) | [Integral expansion](../../claims/Yin_C_G0917_v22.md#euler) | Successive removal for constant-one integral series. |
| [Finding](#finding) | [Radial bound](../../claims/Yin_C_G0917_v24.md#statement) | Integer case of (1) at the actual occupied index. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Equations (2)–(4), signs and interpolation through twice the endpoint. |
| [Finding](#finding) | [First coefficient](../../claims/Yin_C_G0917_v95.md#cutoff) | Equations (3)–(5) and the earlier-mass qualification in the general argument. |
| [Finding](#finding) | [Signed list](../../claims/Yin_C_G0917_v110.md#statement) | Single-measure estimate (2) and fixed depth bound. |
| [Finding](#finding) | [Power assignment](../../claims/Yin_C_G0917_v110.md#powers) | Singleton prime set and negative occurrences squaring to positive ones. |
| [Finding](#finding) | [Trimmed range](../../claims/Yin_C_G0917_v110.md#single) | Fixed interpolation cost with no additional list, applied through twice the occupied index. |
| [Finding](#finding) | [Height comparison](../../claims/Yin_C_G0147_v199.md#height) | Definition (1) only, for the actual uncorrected pair. |
| [Finding](#finding) | [Other height criterion](../../claims/Yin_C_G0147_v206.md#alternative) | Comparison of quantifiers for arbitrary signed combinations only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active research scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted gap and normalization for the scope comparison. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives for all nonzero integer polynomials, without degree normalization. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 full arithmetic observation requirement only. |
| [Finding](#finding) | [S8 comparison](../../strategies/Yin_S_G0008.md#signed-frobenius) | Same-pair height versus other proposed upper bounds, with no orbit estimate assumed. |
| [Finding](#finding) | [Source identification](../../literature/references.bib) | Gun11, MTB+22 and LYLW19 identifiers against the three cited preprints. |
| [Finding](#finding) | [R1584 v1](Yin_R_G1584_v1.md#finding) | Periodization and centered maximum, checked against the current proof of C926 v5. |
| [Finding](#finding) | [R0786 v1](Yin_R_G0786_v1.md#primitive-model-current-independent) | Gaussian transform in the current C589 argument only. |
| [Finding](#finding) | [R1462 v1](Yin_R_G1462_v1.md#finding) | Unfolding in C914 v26. |
| [Finding](#finding) | [R1330 v1](Yin_R_G1330_v1.md#finding) | Section conventions in C147 v77. |
| [Finding](#finding) | [R1337 v1](Yin_R_G1337_v1.md#finding) | Folded energy and complementary minor of C147 v84, including the determinant before taking ratios. |
| [Finding](#finding) | [R1325 v1](Yin_R_G1325_v1.md#finding) | Normalization in C147 v72. |
| [Finding](#finding) | [R1327 v1](Yin_R_G1327_v1.md#finding) | C147 v74 determinant and repeated-root covariance. |
| [Finding](#finding) | [R1126 v1](Yin_R_G1126_v1.md#finding) | Full multiplicities, dyadic contraction, factor selection and all-power descent in C911 v1. |
| [Finding](#finding) | [R0562 v1967](Yin_R_G0562_v1967.md#finding) | Integral coefficient maps and iteration in C904 v244. |
| [Finding](#finding) | [R0515 v1](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the norm product in C231 v1, checked here directly. |
| [Finding](#finding) | [R1668 v1](Yin_R_G1668_v1.md#finding) | Rank convention of C910 v16 and distinction between input and observed denominators. |
| [Finding](#finding) | [R1672 v1](Yin_R_G1672_v1.md#finding) | C928 v2 local coefficient maximum and limit of the single-prime comparison. |
| [Finding](#finding) | [R1772 v1](Yin_R_G1772_v1.md#finding) | C917 v174 rational family, mesh and exceptional prime only. |
| [Finding](#finding) | [R0562 v819](Yin_R_G0562_v819.md#finding) | C345 v682 positive-sign root structure, cofactor and limit only. |
| [Finding](#finding) | [R1745 v1](Yin_R_G1745_v1.md#finding) | C917 v147 ratio and separated-divisor proof, including truncation and moments. |
| [Finding](#finding) | [R1693 v1](Yin_R_G1693_v1.md#finding) | C917 v111 fixed-prime difference argument, its rank qualification and normalization. |
| [Finding](#finding) | [R1522 v1](Yin_R_G1522_v1.md#finding) | Euler recursion in C917 v22. |
| [Finding](#finding) | [R1543 v1](Yin_R_G1543_v1.md#finding) | Absolute integer radial estimate in C917 v24. |
| [Finding](#finding) | [R1545 v1](Yin_R_G1545_v1.md#finding) | Radial interpolation and Fourier signs in C917 v26. |
| [Finding](#finding) | [R1648 v1](Yin_R_G1648_v1.md#finding) | First-index coefficient extraction of C917 v95. |
| [Finding](#finding) | [R1692 v1](Yin_R_G1692_v1.md#finding) | Single-measure implication and trimmed endpoint in C917 v110. |
| [Finding](#finding) | [R1797 v1](Yin_R_G1797_v1.md#finding) | Scope of the two source objections in the tensor erratum only. |
