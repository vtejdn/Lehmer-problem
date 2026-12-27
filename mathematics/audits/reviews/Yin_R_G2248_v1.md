---
author: Yin
---
# Independent review of entropy and biased indices for the trace Gaussian in C933 v149

## Finding

At 2026-12-27T03:52 UTC I found no mathematical gap in the entire [working candidate C933 v149](../../claims/Yin_C_G0933_v149.md#statement) at its stated scope.
I checked lines 1–603, all 33,426 bytes, with SHA-256 `33D25BDA1160F6DC4507FB46E37A92070F293F8F79497CD52D66B136A0BBB1F3`.
The finite bounds (14) and (19) apply to arbitrary invertible real maps with the stated loss \(\kappa\).
The asymptotic statements use \(d\log(2n)=o(\lambda)\) and \(1/n\le t\le1\).
For positive diagonal maps, a positive lower limit of \(H/\lambda\) and saturation in (7) force every nonempty threshold set to be a single complete cyclic interval eventually.
The endpoint conclusion controls all embeddings together after the correction by a single field element.
The construction attains the limiting bound for each prescribed \(0<\theta<1\).

I acted for Sheng Yin as a separate reviewing agent in a fresh context and took no part in proof development.
I received the fixed input, its digest, the review scope and the requested checks.
I formed my initial findings from the candidate and the pertinent mathematical bodies of its cited inputs with assessment histories and selectors excluded.
I then compared the relevant fixed decisions, source evidence and earlier findings at their actual interfaces.
I received no development dialogue or separate defense and used no later finding on this candidate.
This intermediate review makes no Claim or Task decision.

### Quotient, metric and general maps

Positive total measure and irreducibility exclude every torsion root, and the constant coefficient makes \(a\) a unit of \(R\).
Lagrange interpolation gives the trace of \(a^k/P'(a)\) as the coefficient of \(X^{d-1}\) in the remainder of \(X^k\) modulo \(P\).
Monic reduction makes this integral, with zeros up to \(d-2\) and value one at \(d-1\).
The resulting unimodular pairing gives the full trace dual \(P'(a)^{-1}R\) even for a nonmaximal order.
Cancelling \(\Phi\) in the period difference and the coordinate sum gives precisely the two integral traces claimed.
Periodicity extends vanishing to all nonnegative indices, so testing against the power basis gives kernel \(\Phi R\), including when \(n<d\).
Conversely this ideal pairs integrally at every time.
The eigenvalues of the shift give kernel size \(|P(1)|e^A\) for \(P(S)\), and the sum of the inverse column is \(1/P(1)\).
Thus the zero-sum subgroup has order \(e^A\), the multiplication index of \(\Phi R\), proving surjectivity.
The product bounds on \(b^n-1\), the derivative product and the Vandermonde row norms give all of (8).

The real orthonormal columns form a complex unitary matrix since their complex inner products already equal their real inner products on \(E\).
Consequently the power basis has volume \(\sqrt\Delta\), counting both conjugate embeddings.
The complex rows of \(B^{-*}\) in these columns have lengths \(c_b\), independent of the chosen real orthonormal basis.
Hadamard gives \(\prod_b c_b\ge V^{-1}\), hence \(\kappa\ge0\), with the claimed widths for positive diagonal maps.
Cauchy–Schwarz gives (9) even when the row length exceeds the norm of the real coordinate map.
For a nonreal pair the identity map has row length one and coordinate norm \(1/\sqrt2\).

The Euclidean pairing with a conjugated vector is the trace pairing on field elements.
Testing \(B^{-*}v\) against \(sR\) thus puts conjugation inside \(B^*\) in (10).
The multiplication index and the determinant of \(B^{-1}\) give \(\Lambda_s\) covolume \(\sqrt\Delta\,|Ns|/V\).
For each nonzero dual vector the product of the moduli after \(B^{-*}\) is \(|Nz|/(\Delta|Ns|)\).
Applying (9) in every embedding gives (11) for both lattices without a commutation assumption.

### Gaussian sums and entropy of the image

Unfolding the periodization against a dual character gives the positive phase of (12) and the inverse covolume.
The scalar transform solves the stated differential equation with value one at zero, and scaling gives \(u^{-d/2}\) and reciprocal parameter \(1/u\).
Gaussian decay ensures uniform convergence on compact sets, summable Fourier coefficients and differentiation of the exponential moment at zero.
Positivity on the Fourier side gives the centered maximum, and the dual sum at parameter two is at most that at one.
This gives the factor \(2^{d/2}\) at parameter \(1/2\).
Completing the square shifts by \(-rw/(2\pi)\), so comparison of quadratic terms gives variance at most \(\|w\|^2/(2\pi)\).

The ball count at radius \(k+1\) is at most \(\max(1,M^{-d})(2k+3)^d\).
For \(k\le\sqrt d\) the polynomial factor after removing \(3^d\) is at most \((1+\sqrt d)^d\).
Beyond \(\sqrt d\), the logarithmic derivative \(d/(k+1)-\pi k\) of the factor including half the Gaussian is negative.
The remaining half gives a sum below two by \(k^2\ge k\), proving (13) with the displayed \(C_d\).

Summing the variances gives finite input entropy at most \(\log\Theta(\Lambda)+d/2\).
Combining masses over a fiber decreases entropy by its weighted conditional entropy.
Poisson summation on \(\Lambda\) adds \(\log V-\tfrac12\log\Delta\) to the dual logarithm, whose upper bound is \(C_d+(-h)_+\).
For the opposite direction every fiber is a translate of \(\Lambda_\Phi\), and the centered translate attains the largest mass.
Its dual expression has factor \(e^{-A}\), numerator bounded by \(\exp(C_d+(A-h)_+)\) and denominator at least one.
Taking the negative logarithm and using nonnegativity when \(h<0\) gives (14), including the cap \(H\le A\).
For diagonal maps the geometric mean of squared coordinates bounds the shortest nonzero length in \(\Lambda_s\) from below by \(\sqrt d\,(|Ns|/V)^{1/d}\).
Applying (13) in the two primal lattices costs at most \((\log V)_+\) and \((\log V-A)_+\) beyond \(C_d\), respectively.
Together with \(\Theta(\Lambda)\ge V/\sqrt\Delta\) this gives (15), also for \(V<1\).
Taking \(B=\varepsilon I\) indeed sends \(\log V+\kappa\) to minus infinity at fixed input.

### The correlated example

The quartic has trace polynomial \(T^2-T-3\).
The quadratic lift discriminant is negative at the smaller real embedding, so it cannot be a square in the trace field.
The larger trace lies between \(2\) and \(5/2\), giving exactly one expanding root with modulus below two.
Since \(q\) kills the class of one, \(qR\subseteq\Phi R\) and \(q^4\ge e^A\).
The normalized constant vector has entries \(1/2\), so \(c_b^2=L^{-2}/4+3\eta^2/4\le\eta^2\).
With \(V=L\eta^{-3}\) this gives \(\log V+\kappa\le2\log(L/\eta)\).

At fixed \(n,L\) the summable majorant in the proof works for every \(\eta\ge1\).
Uniqueness of real power-basis coordinates gives \(R\cap\mathbb R\mathbf 1=\mathbb Z\mathbf 1\).
The surviving weights are \(e^{-4\pi k^2/L^2}\), and equality of outputs on this line is exactly congruence modulo \(q\).
For fixed \(q\) the total relative error to the zero Fourier term \(L/(2q)\) in each class is bounded by \(2\sum_{m\ge1}e^{-\pi m^2L^2/(4q^2)}\), tending to zero.
Continuity of entropy on the fixed finite group allows \(L\) to be chosen for the limiting line law first and then \(\eta\ge L\) for the actual law.
This gives \(H\ge\log q-1\ge A/4-1\) and \((\log V+\kappa)_+=0\).
The selected primes make this a positive fraction of \(\lambda\) at fixed polynomial.

### Representatives, gaps and exact intervals

Applying (12) to \(\Lambda^*\) gives the characteristic function ratio (16), so each moment is real and strictly positive.
By (10) the vectors in the translated dual correspond bijectively to numerators in \(a^j+\Phi R\).
Splitting the exponent in half bounds the ratio by \(2^{d/2}e^{-\pi r^2/2}\) for distance \(r\).
This gives the stated \(T\) and (17) by (9).
Two qualifying vectors would differ by a dual vector of length at most \(2T\), proving the uniqueness criterion.

For \(A>0\) the unit classes are nonzero.
The congruence \(a^n\equiv1\bmod\Phi R\) makes the difference across a gap a multiple of \(\Phi\) even at the wrap.
If nonzero its absolute norm is at least \(e^A\), while (17) bounds it by \((2T)^d e^{A-h+g\mu}\).
Cancellation gives (18), and propagation around the entire cycle would contradict \(a^n\ne1\).
When \(H-\kappa-E_t>0\), (14) forces positive \(h\) and yields \(\gamma\ge H-\kappa-E_t\).
Otherwise a gap has at least one step, giving exactly the two branches of \(G\).
Removing the interior of a failed gap leaves \(n-g+1\) positions, including one for a singleton.
Distinct gap interiors are disjoint, which proves (19) and (20).
For the trivial quotient \(H=0\) and \(G=1\), and for the empty set \(G\le n\) follows from (8) and \(E_t\ge d\log2\).

Eventually \(d\le n\), \(T^2\le3n\) and \(E_t=O(d\log(2n))\) uniformly over the stated thresholds and maps.
Dividing (19) by \(\lambda\) gives (5), and the containing interval satisfies (6) with the rounding absorbed.
The indices outside \(J_{1/n}\) contribute at most one in total absolute moment.
When \(\liminf H/\lambda>0\) and \(\kappa=o(\lambda)\), (14) gives \(h/(d\log(2n))\to\infty\).
Under (7) the missing count is \(H/\mu+o(n)\), while two failures would require at least \(2H/\mu-o(n)\) missing positions.
Thus every nonempty set eventually has exactly one failure and at most \(o(n)\) omissions in its containing interval.

For a diagonal map, multiplication by \(a^s\) at integral times carries the representative to the required class and multiplies its vector coordinate by \(\bar b^s\).
On a propagating gap the endpoint values and convexity give \(q(s)\le T^2\) for every real \(0\le s\le g\).
The product of the coordinate moduli along this interpolation equals \(e^{h-A}|Ny_j|\) because \(\prod_b|b|=1\).
Each modulus is therefore at least \(e^{h-A}T^{1-d}\).
An exterior root with \(\rho_b\ge\mu/d\) gives \(q''\ge\nu\) with the stated constant.
Subtracting \(\nu s^2/2\) before taking the chord improves the larger endpoint squared norm by at least \(\nu s(g-s)/2\).
At every interior integer this gains at least (21) over the smaller endpoint weight by \(e^x-1\ge x\).

Every other endpoint vector has length at least \(M-T\) by (11).
Splitting its exponent gives (22) for the entire omitted mass, with the same \(Z\) at both endpoints.
Here \(\log Z\le C_d\) and eventually \(M=e^{h/d}\ge n^2\), so the logarithm of (22) is at most \(-c n^4\) for an absolute \(c>0\).
Using \(\mu\ge1/n\), \(d\le n\), \(h>0\), \(A\le2n\) and \(1\le T^2\le3n\) gives the stated lower bound \(2\pi n^{-4}e^{-4n}(3n)^{-(n-1)}e^{-3\pi n}\) for (21).
Its logarithm is bounded below by \(-O(n\log(2n))\).
Each chosen endpoint weight is at least \(tZ-2^{d/2}Z e^{-\pi(M-T)^2/2}\).
The interior weight alone thus exceeds \(tZ\) strictly, including at a threshold tie.
Consecutiveness excludes any such gap of length at least two, and (18) forces propagation for each unit gap eventually.
This proves the separation assertion and removes every possible omission under (7).
The first moment comparison and (5) also force (7) at \(1/n\) under the stated saturation in mean.

### Endpoint proportions

For any map, the first representative \(y\) propagates to \(a^\ell y\) at the other endpoint of its string.
Taking the stronger endpoint bound separately at each embedding introduces exactly \(e^{\ell\rho_b}\), including factor one at interior and neutral roots.
Summing the nonnegative slacks gives (23) since \(\prod_b |p_b|=\Delta e^A\).
With \(\ell\ge |J_t|-1\) and \(h\ge H-\kappa-E_d\), its right side is at most \(A-\lambda+o(\lambda)\).
Nonnegativity and (8) force \(A=\lambda+o(\lambda)\), \(\log|Ny|=o(\lambda)\) and \(\sum_b\sigma_b=o(\lambda)\) on the nonempty subsequence.
The errors in (24) are \(\log T-\sigma_b\), so their absolute sum is \(o(\lambda)\).

For \(\delta_b=\log|\Phi_n(b)|-n\rho_b\) the geometric sum gives \(\delta_b\le\log n\), and \(\sum_b\delta_b=A-\lambda\).
Thus \(\sum_b|\delta_b|\le2d\log n+\lambda-A=o(\lambda)\), even if some individual factors are small.
By (20) and (7), \(\mu(n-\ell)=H+o(\lambda)\).
Replacing \((n-\ell)\rho_b\) by \(H\rho_b/\mu\) costs exactly \(|\mu(n-\ell)-H|\) in total since \(\sum_b\rho_b=\mu\).
This proves (25) over all embeddings, counting both members of each complex pair.
At the selected primes the derivative contributes at most \(2d(d-1)\log(2e)=o(\lambda)\) in absolute logarithms by \(\Delta\ge1\) and the root bound.
Multiplication by \(a^{kn}\) preserves the output and transports the diagonal law to the indicated widths.
The inverse power on \(y\) preserves the corrected products, and the sum of absolute changes in bare log widths is \(2|k|\lambda\) by the unit norm.

### Prime choice and sharpness

In v146 the normalized exterior Vandermonde row minus the row at \(1/\bar b\) has entries bounded by \(\min(1,(d-1)\rho_b)\).
The pairs are disjoint, and \(1-e^{-2v}\ge d^{-1}\min(1,(d-1)v)\) for \(v>0\) by comparison with \(2v/(1+2v)\).
The product of the off-circle factors \(r_b\) is therefore at least \(\sqrt\Delta\,d^{-d}e^{-(d-1)\mu}\ge e^{-2d\log(2d)}\).
Each paired factor is at least the product and at most \(2|\log|b||\), so every off-circle absolute logarithmic radius and \(\mu\) are at least half the last bound.
Hence \(\log N_0\ge8d\log(2d)\) gives \(n|\log|b||\ge n^{3/4}/2\) off the circle and \(\lambda\ge n^{3/4}/2\).

I checked the truncated prime estimate used in v146 at the two cutoffs in C901 v29.
Writing \(D=\log N_0\), the first cutoff \(3\log D\) gives Lipschitz constant \(D^3\), so the degree \(\lceil D^{12}\rceil\) Fejér error tends to zero.
For denominators from \(D^{100}\) to \(N_0/D^{100}\) the approximation error is at most the inverse square of the denominator.
Vaughan's logarithmic loss leaves \(O(N_0 D^{-40})\) at both endpoints, sufficient for all modes after normalization.
A smaller denominator gives modulus at most \(2D^{112}\) and variation \(O(D^{103})\), so exponent 400 in Siegel–Walfisz suffices after summing residue classes.
The removed prime powers have weight \(O(\sqrt{N_0}D^2)\).
For modulus \(r>1\) the mean initial logarithm is at most \(\log(2\pi)-\log|\Phi_r(1)|/\varphi(r)\le\log(2\pi)\).
Periodicity bounds the average over a drift of length at least \(1/8\), including the modulus-one case.
For a shorter drift the distance stays at least half its initial value or the integrated logarithmic singularity costs at most a constant plus the initial logarithm by the level-set bound in (4).
The separated reduced fractions give at most \(1+8N_0 y\) exceptional primes at distance below \(y\le D^{-3}\).
Integrating with maximum weight \(O(D/N_0)\) up to the second cutoff costs \(O(D^2/N_0+D^{-2})\).

For each circle root the product at one gives angular distance at least \(2^{1-d}e^{-\mu}/(2\pi)\ge1/(8N_0)\).
Two discarded primes for that root would give distinct reduced fractions with cross difference of absolute value below one.
The total discarded weight is \(O(d\log N_0/N_0)=o(1)\).
Averaging the nonnegative logarithms on the surviving primes therefore bounds their sum at one prime by a constant times the circle count.
With no circle roots any prime in the interval suffices.
Factoring the exterior powers and subtracting \(\log|P(1)|=O(d)\) gives \(A=\lambda+O(d)\) with absolute constants.

In (26) every complex pair has matching positive widths.
The product gives \(\log V=A-L\mu-\log|Ny|+\log\Delta-d\log d+\sum_b\log r_b\).
Since \(d\le\log n\), the radial estimate and the factors \(n^{-1/2}\) on the circle cost \(O(d\log(2n))=o(\lambda)\) in logarithms.
With \(L=\lfloor\theta n\rfloor\) and \(\log|Ny|=o(\lambda)\) we get \(\log V=(1-\theta)\lambda+o(\lambda)\).
Equation (15) gives the same asymptotic for the entropy after reduction since \(A/\lambda\to1\).
For a power of \(a\) the norm loss vanishes, giving the sharper error for both quantities.
The representatives \(ya^i\) give real lifts through any wrap.
The squared norms of the corresponding vectors \(w'_i\) sum to at most \(1/d\) because the weighted geometric sums are bounded by one inside, \(L/n\) on the circle and \(|b|^{-2}\) outside.
The variance bound and the cosine inequality yield total deficit at most \(\pi/d\).
Positivity of the remaining moments and (5) now squeeze both the mean and the fraction at threshold \(1/n\) to \(\theta\).
Pairing opposite dual vectors gives the factor \(\cosh(2\pi\langle v,w'_i\rangle)\ge1\) after extracting the common weight.
Each prescribed moment is therefore at least \(e^{-\pi/d}\), eventually above \(1/n\).
At any fixed \(0<t<1\) the deficit bounds the number below threshold by \(\pi/(d(1-t))\).
Saturation and the interval argument apply in each case.

### Mixtures, arithmetic scope and evidence

Translation preserves the conditional entropy and multiplies each conditional moment by a unit scalar.
The triangle inequality and the entropy chain rule give (27) with one \(\mu\) from rounding and one from the small moments.
The correction is the mutual information between the output and the label, bounded above by \(H(U)\).
A fixed excess requires the stated lower bound on the sum of this information and the mean of \(\kappa\).
This gives only a necessary condition.
The comparisons with v143–v145 distinguish unconditional bias from prediction with an observation.

At bounded degree the coefficient bounds leave only finitely many integer polynomials with \(m(P)\le\log2\).
Failure of the unrestricted gap therefore forces strict drops in the positive minima tending to zero.
At a strict drop removing a zero root or passing to a positive-measure proper factor would contradict minimality.
Below \(\log2\) both extreme coefficients then have modulus one by the root product.
Smyth's strict multiplicative threshold applies eventually after making the minimizer monic, giving reciprocity and constant coefficient one.
For these inputs v138 uses the same Haar normalization, remainder columns and \(C(X)=n\Re F(X)\) as the pressure comparison requires.
The Gibbs bound counts combined output masses.
The disjoint neighborhoods in v113 separate all periodic centers using the observations at \(j,n+j\) for \(0\le j<d\), with offset differences bounded by \(4/16<1\).
The Vandermonde determinant bound and opposite offsets give the volume and the cosine loss \(\pi^2/128\) used in v138.
Dividing (2) there by \(n\mu\) leaves \(O(d\log(2n)/\lambda)\) and \(p_P(\mu)/\mu\).
The length supremum is taken at each fixed \(P\), and v136 makes the latter ratio tend to zero along the shrinking sequence.
This verifies the conditional contradiction for a fixed positive excess on the specified subsequences.
The sharp laws attain equality in the limit and leave the unrestricted problem open.

I matched the mathematical byte prefixes before the assessment append for C345 v917 and C933 v35, v113, v136, v138 and v143–v146 to the digests in the corresponding findings bound below.
I checked the quartic directly and compared its cited finding at the indicated section.
I used the established pressure theorem at its reviewed scope without re-auditing its full proof chain.
The retained source evidence supports the total measure convention, Smyth's threshold and the two prime estimates at their stated scopes.
I accepted the prime estimates at theorem-statement depth, with no effective onset required.
The local arguments supply the Gaussian and discriminant estimates, with the Tao09 and Mah64 attributions identified below.
I found no unresolved source input at these interfaces.
I did not reopen private originals, independently review the external proofs or assess completion of the original Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Law and theorem](../../claims/Yin_C_G0933_v149.md#statement) | I checked (1)–(7), the entropy convention, uniformity, saturation and the quantifiers for sharpness. |
| [Finding](#finding) | [Mathematical context](../../claims/Yin_C_G0933_v149.md#origin) | I checked how the comparison with the single real recurrence enters the question. |
| [Finding](#finding) | [Order and duals](../../claims/Yin_C_G0933_v149.md#dual) | I checked the trace quotient, all embedding factors, real adjoints, row bounds and (8)–(11). |
| [Finding](#finding) | [Gaussian estimates](../../claims/Yin_C_G0933_v149.md#gaussian) | I checked (12), the translation and variance bounds and the constant in (13). |
| [Finding](#finding) | [Entropy after reduction](../../claims/Yin_C_G0933_v149.md#entropy) | I checked both sides of (14) and (15), the zero fiber and small volumes. |
| [Finding](#finding) | [Correlated quartic](../../claims/Yin_C_G0933_v149.md#positive-part) | I checked the quartic, additive order, row lengths, iterated limits and entropy loss. |
| [Finding](#finding) | [Small representatives](../../claims/Yin_C_G0933_v149.md#representatives) | I checked the phase, positivity, uniqueness and the threshold in (16)–(17). |
| [Finding](#finding) | [Cyclic gaps](../../claims/Yin_C_G0933_v149.md#gap) | I checked (18)–(20), wraparound, integer rounding, degenerate cases and the number of failures. |
| [Finding](#finding) | [Exact intervals](../../claims/Yin_C_G0933_v149.md#intervals) | I checked the uniform strict comparison of (21) with (22) and exclusion of every missing index. |
| [Finding](#finding) | [Endpoint proportions](../../claims/Yin_C_G0933_v149.md#widths) | I checked (23)–(25), absolute errors over all embeddings, the derivative and the unit ambiguity. |
| [Finding](#finding) | [Prime construction](../../claims/Yin_C_G0933_v149.md#sharpness) | I checked (26), arbitrary permitted initial representatives, entropy, lift energy and both threshold limits. |
| [Finding](#finding) | [Mixtures and conditional implication](../../claims/Yin_C_G0933_v149.md#mixtures) | I checked (27), the comparisons and the final implication for every shrinking record sequence. |
| [Finding](#finding) | [C933 v146 conventions](../../claims/Yin_C_G0933_v146.md#statement) | The hypotheses, norm and trace in (1) and (5) agree with the inputs here. |
| [Finding](#finding) | [C933 v146 quotient](../../claims/Yin_C_G0933_v146.md#quotient) | I checked the trace pairing and the entire zero-sum subgroup in (6). |
| [Finding](#finding) | [C933 v146 centered cost](../../claims/Yin_C_G0933_v146.md#centered) | The comparison concerns the complementary interval of the constructed lift under the shrinking hypotheses of (20). |
| [Finding](#finding) | [C933 v146 radial product](../../claims/Yin_C_G0933_v146.md#radial) | I checked (7)–(8) for all off-circle roots and the lower bound for the total measure. |
| [Finding](#finding) | [C933 v146 widths](../../claims/Yin_C_G0933_v146.md#construction) | I compared (10) at unit budget with (26) at the freely chosen shorter length. |
| [Finding](#finding) | [C933 v146 prime choice](../../claims/Yin_C_G0933_v146.md#primes) | I checked (16)–(17), the simultaneous exclusions and the lower bound for the selected prime times the measure. |
| [Finding](#finding) | [C345 v917 Gaussian sums](../../claims/Yin_C_G0345_v917.md#gaussian) | I checked (3)–(4) for arbitrary full Euclidean lattices at the stated scales. |
| [Finding](#finding) | [C904 v81 quartic](../../claims/Yin_C_G0904_v81.md#measure) | I checked the trace polynomial and nonsquare test for this degree-four example. |
| [Finding](#finding) | [C933 v143 independent sums](../../claims/Yin_C_G0933_v143.md#statement) | I compared the fixed-threshold assertion for independent subgroup laws. |
| [Finding](#finding) | [C933 v144 observation](../../claims/Yin_C_G0933_v144.md#statement) | I compared the small-subgroup and information hypotheses for conditional prediction. |
| [Finding](#finding) | [C933 v145 conventions](../../claims/Yin_C_G0933_v145.md#test) | I checked the unit and periodic group assumptions for the comparison. |
| [Finding](#finding) | [C933 v145 overlapping trajectories](../../claims/Yin_C_G0933_v145.md#statement) | I compared the composite periods, exact unconditional zeros and conditional limiting proportions. |
| [Finding](#finding) | [C933 v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, reduction to irreducible units and eventual reciprocity in (9). |
| [Finding](#finding) | [C933 v138 finite inequality](../../claims/Yin_C_G0933_v138.md#pressure) | I checked (2) for arbitrary output laws on the full kernel and its normalized error. |
| [Finding](#finding) | [C933 v136 pressure theorem](../../claims/Yin_C_G0933_v136.md#statement) | I used the first conclusion of (1) for monic inputs of shrinking positive total measure. |
| [Finding](#finding) | [C933 v136 limits](../../claims/Yin_C_G0933_v136.md#limits) | I checked the order of the length limits before varying the polynomial. |
| [Finding](#finding) | [C933 v113 separation](../../claims/Yin_C_G0933_v113.md#volume) | I checked separation over the full group, the volume and the opposite-offset estimate used in v138. |
| [Finding](#finding) | [C933 v1 discriminant](../../claims/Yin_C_G0933_v1.md#discriminants) | I checked the derivative product, row bound and Mah64 Theorem 1 attribution in (16). |
| [Finding](#finding) | [C345 v280 radial hypotheses](../../claims/Yin_C_G0345_v280.md#statement) | The polynomial satisfies the separability, reciprocity and exterior-root conditions of (1). |
| [Finding](#finding) | [C345 v280 paired rows](../../claims/Yin_C_G0345_v280.md#radial) | I checked the phase cancellation and the bound for each disjoint pair used by v146. |
| [Finding](#finding) | [C901 v29 logarithm](../../claims/Yin_C_G0901_v29.md#statement) | I checked the distance and singular logarithm conventions of the prime estimate. |
| [Finding](#finding) | [C901 v29 prime average](../../claims/Yin_C_G0901_v29.md#prime) | I checked (2), both denominator ranges, the residue average and both truncations. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked total natural logarithmic measure with root multiplicities and the leading coefficient. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the retained inspection of pages 169–175 and the coefficient endpoint qualification. |
| [Finding](#finding) | [Smy71 U001 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold on page 169 for the monic irreducible record. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked Theorem 4 for the weighted count at modulus one and the uniform reduced-class errors. |
| [Finding](#finding) | [Vau77 U001](../literature/Vau77/Yin_U001.md#prime-exponential-sum) | I checked Theorem 1 at one frequency, the approximation condition and the logarithmic loss. |
| [Finding](#finding) | [Tao09 source note](../literature/Tao09/readme.md#singular-convolution-model-attribution-20261010) | I checked the recorded attribution of the scalar transform to Section 3, Exercise 41. |
| [Finding](#finding) | [R2243 v1](Yin_R_G2243_v1.md#finding) | I compared the independent coverage of the trace quotient, radial factors, widths, prime selection and centering in v146. |
| [Finding](#finding) | [R1583 v1](Yin_R_G1583_v1.md#finding) | I checked coverage of the Gaussian identities in v917 and the recorded Tao09 Section 3, Exercise 54 attribution. |
| [Finding](#finding) | [R562 v1724](Yin_R_G0562_v1724.md#finding) | I checked the independent finding and binding for the quartic in C904 v81. |
| [Finding](#finding) | [R562 v1086](Yin_R_G0562_v1086.md#finding) | I checked coverage of the two truncations in C901 v29 and the source scope of the prime estimates. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked the independent coverage of the strict-record reduction and its Smyth input. |
| [Finding](#finding) | [R2128 v1](Yin_R_G2128_v1.md#finding) | I checked the coverage of the volume argument for v113 at every period. |
| [Finding](#finding) | [R2152 v1](Yin_R_G2152_v1.md#finding) | I checked the scope of the pressure statement, the fixed-input supremum and the limits in v136. |
| [Finding](#finding) | [R2153 v1](Yin_R_G2153_v1.md#finding) | I checked the second independent coverage of v136 and the dependence of the length limits on the input. |
| [Finding](#finding) | [R2155 v1](Yin_R_G2155_v1.md#finding) | I checked the full-group comparison in v138 and the scope of the pressure premise there. |
| [Finding](#finding) | [R2179 v1](Yin_R_G2179_v1.md#finding) | I checked the binding and coverage of the v143 statement used for comparison. |
| [Finding](#finding) | [R2180 v1](Yin_R_G2180_v1.md#finding) | I checked the binding and coverage of the v144 observation statement used for comparison. |
| [Finding](#finding) | [R2181 v1](Yin_R_G2181_v1.md#finding) | I checked the binding and coverage of the v145 construction used for comparison. |
