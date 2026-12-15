---
author: Yin
---

# Independent review of short integral lifts of companion powers

<a id="finding"></a>
## Whole-proof finding for G0926 v27

At 2026-12-15T06:26 UTC I found the [fixed argument](../../claims/Yin_C_G0926_v27.md#statement) mathematically supported throughout its stated range.
I reviewed for Yin as a separate agent outside proof development, with no collaborator dialogue, proposed repairs or author defense.
Before inspecting the candidate I verified the working-file SHA-256 `82FAAB1767B524894CC3D862655132F2998AFF1B34FFD5554A816387AFB9D2C0`.
I read the assignment, rules, contracts and current allocation, then the candidate through line 464, its mathematical inputs and the relevant source evidence.
The candidate itself identifies earlier reviews and cites a source correction.
I formed my own findings before opening the earlier project reviews and then compared their scopes and bindings.
There was no project erratum file at review time.

The density and separation bounds, conditional tests, compression obstruction and both examples hold.
In (1) the bound on \(m(2\epsilon+g)\) holds without the strict inequality in the majority test.
The proof gives no construction meeting (9) and no sequence of positive total log measures tending to zero.
This finding covers the specified text before any assessment append and makes no Claim or Task decision.

### From the lattice to the period

The unit equation gives an integral inverse, and the embedding realization has full rank by separability.
For any normal realization the singular values are the conjugate moduli, counted with real multiplicities.
Reciprocity pairs them with their inverses, giving the same maximum for either direction and \(0<g\le\mu\).
This gives the power formula also at negative exponents.
Every residue has a lift by a power, and finiteness in a bounded ball gives the minimum defining \(\ell\).
In particular \(s\ge1\).

In v1 the first slope bounds the log volume per rank of every sublattice from below, including unsaturated images.
Subtracting the primitive kernel ordinate from the total gives the last-slope upper bound for the quotient.
I checked the simultaneous crossing estimate used here.
At exterior degree equal to the number of positive slope increases, the maximizing selection uses exactly those increases.
Neither triangular factor can raise weight, so only its diagonal blocks act at the maximum.
The resulting rank-one component is integral in adapted lifts, and the primitive tensor generators leave a nonzero integer scalar.
Passing to orthogonal representatives preserves this component.
The semistable primal and dual wedge estimates then bound its norm below by the exponential of the sum of all positive increases.
Irreducibility forces each cut to occur at least once, giving \(\lambda_b-\lambda_1\le\mu\), also for a single segment.
For \(D\ne0\) the quotient by its kernel identifies with its torsion-free image.
The induced real map has norm at most \(\|D\|\) on orthogonal representatives, so comparison in rank \(k>0\) gives (4) without any smallness condition on \(\mu\).

Write \(x=e^{-\mu}\).
For \(q=2\), expanding \(X=I+2U\) and \(Y=I+2V\) gives the integral maps \((X^2-I)/4=U+U^2\) and \((XY-YX)/4=UV-VU\).
Their norms are at most \((e^{2\sigma}+1)/4\) and \(e^{2\sigma}/2\), respectively.
Both are strictly below \(x\) since \(1<2x\) and \(e^{2\sigma}<2x\).
For \(q\ge3\), \((3x-1)^2-2x=9x^2-8x+1\) is positive and increasing from \(x=3/4\), giving the stated strict bound for \((X-I)/q\).
Thus the conclusions apply simultaneously to any finite collection below the threshold.

In the binary majority calculation the difference cover uses the inverse bound only for \(S_\epsilon\).
The two defects for the \(C_j\) have norms at most \(K/2\) and \(K^2/2\), both below \(x\) under the strict hypothesis.
The ordered product of the \(C_j\) telescopes to \(A^r\).
For forward lifts the sum cover instead supplies both signs independently.
If (5) failed, the finite collection of \(X_j,Y_j\) would consist of commuting involutions.
Only then does \(\det(V_jU_j)=\pm1\) force both factors to be unimodular.
Multiplying \(X_{j+1}^{-1}Y_j=U_{j+1}^{-1}AU_j\) in decreasing index order gives \(U_0^{-1}A^rU_0\), whose square would be the identity despite \(g>0\).
This also works for \(r=1\) and uses no field structure on the residue ring.

### Covering and separation

I checked [DeVos, arXiv:1303.3539v1, Theorem 1, p. 1](https://arxiv.org/pdf/1303.3539#page=1) and accept Kneser's bound for the nonempty finite summands in the abelian quotient at statement and applicability depth.
If \(W\) were proper, quotienting by its full stabilizer would leave a proper set with trivial stabilizer.
A period of any partial sum persists under the remaining additions.
Thus each addition gains at least \(\lvert p(F)\rvert-1\) elements, starting from \(n\) distinct consecutive classes since the quotient order must exceed \(n\).
Lifting back gives \(\lvert W\rvert\ge n\lvert p(F)\rvert\lvert H\rvert\ge r\), proving (6) even at equality.
A subgroup of index \(n>1\) verifies the stated limitation of the sumset alone.

The negative interval is a translate of the positive one.
With \(n\) lifts and interval length \(b\), the adjacent powers combine in the given order, with exponents in \([1-b,b-1]\) and \([2-b,b]\).
No lift is moved past a power.
Equation (5) therefore forces \(2n\epsilon+bg\ge\rho\), including \(b=1\).
Setting \(n=b=m\) and using \(m\le r/s+1\) proves (2) when its denominator is positive.

For the comparison at \(t+\eta<\rho\) the two products give \(B=T\) for \(q\ge3\).
For \(q=2\) the involution and commutation identities give precisely (7).
On the complexification the real operator norm is unchanged.
For a unit eigenvector of \(T\) with eigenvalue of modulus \(e^t\), the first identity gives \(\|T^{-1}Bv\|\ge e^{t-\eta}\).
Cauchy–Schwarz on the squared eigenvalue moduli of \(T^{-1}\) gives \(\|T^{-1}w\|^2\le\|w\|\|T^{-2}w\|\).
Taking \(w=Bv\), the two sides of the second identity give \(e^{2t-4\eta}\le e^{2\eta}\), hence \(t\le3\eta\).
The other branch includes equality at \(t+\eta=\rho\).
The actual power gives the upper bound, including \(h=0\), and the identity at \(h=r\) forces \(rg\ge\rho\).

For \(t\le\rho/2\) the first term of the minimum controls the distance, so distinct exponents in the specified interval cannot coincide modulo \(r\).
The permitted log diameter is at least \(\log(3/2)/4\) in the common small-measure range.
The first and last short exponents in (8) have difference cost at most \(2\epsilon\) by multiplication and inversion in the same metric.
The strict interval condition excludes the second branch, giving the floor and the stated open forbidden range.
The single-exponent bounds pass directly to an infimum over normal metrics because \(g\) depends only on the spectrum.
Counting a union of \(k\) short sets incurs the stated factor \(k\).

### Scope of the tests

After removing zero roots, the measure dominates the absolute values of the content and of both extreme coefficients.
Multiplicativity then supplies a positive-measure unit factor in the strict window.
In the descent of G0231 v1, the \(e\) extensions of each embedding have a common modulus on the unit.
The norm therefore has degree \(d/(ef)\) and log measure divided by \(f\), where \(e>1\) and \(f\ge1\) are the indicated field indices.
This terminates and preserves positivity.
Smyth's strict theorem applies to the endpoint, which is neither zero nor one, and gives the required reciprocal sign.
This is an existence reduction and uses no resultant estimate.

For \(\mu\to0^+\) and \(\epsilon\to0\), eventually \(2\epsilon+g\le\rho_0/2\), so (2) gives \(s/r\le4(\epsilon+g)/\rho_0\) uniformly in the modulus and common normal metric.
It suffices to contradict this on a subsequence of every hypothetical shrinking sequence, even by an unbounded ratio to \(\epsilon+g\).
Density at least \(\delta\) forces \((1+1/\delta)(2\epsilon+g)\ge\rho\), giving the strict fixed-\(\epsilon\) threshold.
At (9) the ceiling bound gives \(\rho_0\le3\mu(1+1/(c\sqrt\mu))\le6\sqrt\mu/c\).
Together with the reduction this yields the stated minimum of four constants.
The cover and two-exponent criteria contradict (5) and (3), respectively, with their strict inequalities.
The upper median at position \(\lfloor r/2\rfloor+1\) gives a strict majority even with ties.
Thus \(g+4C\mu\ge\rho\), whence \((8C+3)\mu\ge\log2\) inside the applicable window.

The negation of the uniform test (9) allows a different witness for each \(0<c\le1\), with \(s/r<c\sqrt\mu\) at \(\epsilon=\mu\), \(q=2\), for every normal metric on that witness.
Its fixed measure range imposes no convergence to zero.
Negating the median test requires, for every \(C,\Delta>0\), an input with \(0<\mu<\Delta\) and median strictly greater than \(C\mu\) for every normal metric.
Fixing \(C\) and decreasing \(\Delta\) to zero would give a genuine shrinking sequence.
Negating a criterion quantified over all shrinking sequences likewise requires such a sequence.
Failure of one proposed construction alone settles neither alternative of the unrestricted problem.

The last companion column determines every coefficient, and odd degree would force the excluded root \(-1\).
Thus observation of the integral companion column has rank \(d/2\) on the reciprocal perturbations, independently of whether all powers preserve degree.
Reduction modulo \(q\) alone loses the integral column.
The argument uses the actual lattice automorphism and its powers, and full observation supplies no upper estimate for the lifts.

### Periodic actions and the examples

All powers of the reduction are block diagonal, including negative powers.
Both off-diagonal blocks of every integral power are even and have norms at most \(K\) by orthogonality.
Dividing their product by four gives norm at most \(K^2/4\), so (4) forces multiplicativity below the stated strict threshold for every \(\mu>0\).
The resulting action has finite order divisible by \(r\).
An element of prime order \(p\) would require a factor \(\Phi_p\) of degree \(p-1\), by monic Eisenstein after translation, proving (11).
Without multiplicativity the compressed powers still supply both lists using representatives modulo \(r\).
Hence \(K^2e^g\ge e^\rho\) in the binary small-measure range, excluding \(K\to1\) along \(\mu\to0^+\) even for unbounded auxiliary rank.

The inverse pullback sends \(l_x\) to \(l_{ax}\).
The subset evaluation matrix is triangular with unit diagonal, and repeated linear factors drop degree over the binary field.
This identifies each graded piece with \(\wedge^k V\), including constants.
I checked the symplectic comparison in [Sastry and Sin, §2 after Remark 2.1, author version p. 4](https://people.clas.ufl.edu/sin/files/steiner.pdf#page=6) for attribution only.
I checked the invariant projection argument in [Kowalski, ETH notes of 23 September 2011, Theorem 4.1.1, pp. 99–100](https://people.math.ethz.ch/~kowalski/representation-theory-notes.pdf#page=103).
Odd order makes the average a projection onto the preceding invariant space with invariant kernel.
The linear functions detect the full order, and binary elimination lifts the conjugator by unimodular operations.
The exterior norm \(e^\mu\) belongs to the original action and gives no bound on that conjugator.
The degree-one block does meet the hypotheses of (10)–(11).

For the degree-ten example I checked the trace expansion, the cyclotomic completion, both binary factors and the product with the indicated quotient, which is \(1+X^{31}\) modulo two.
The remainder \(X\) excludes the only irreducible quadratic and neither binary point is a root of \(f\).
This gives two distinct irreducible quintics, hence order \(31\) since the action is nontrivial.
The monic factor property transfers irreducibility of \(\bar Q=f^*\) to \(Q\).
The six trace values are \(-1,3/32,-1,3,-1,-1\), giving four interior roots and one above two by the sign at infinity.
A negative discriminant in an interior real embedding doubles the degree, and the sole expanding conjugate gives a singleton fibre over each of its positive powers.
The completion gives the positive sign at \(4/3\), so \(0<\mu<\log(4/3)\).
The prime \(31>11\) obstructs a short periodic action at the stated threshold, leaving independent lifts undecided.

For the prime family the trace reduction \(X^p-X-1\) has Frobenius orbits of length \(p\).
The alternating grid signs supply an interior trace even at \(p=5\), and monotonicity above two gives a real exterior root.
The same discriminant test doubles the degree.
The signed \(p\)-cycle gives rational constituents of dimensions \(1,p-1\).
A proper invariant splitting would give a line with equal nonzero absolute coordinates, impossible under the opposite conjugation signs on real and neutral labels.
The relation space modulo torsion is therefore zero, excluding collisions even within an inverse pair.
The fixed Laurent polynomial specializes along \((1,p)\) with shortest relation of sup norm \(p\).
The accepted specialization allows torus zeros, and log integrability permits Jensen slicing.
The contribution comes from \(-\pi/3<t<\pi/3\), giving the factor \(1/\pi\) after symmetry.
The concavity comparison in G0345 v306 gives \(\cosh(3I)<27/20<\cosh(3\log\theta)\) with \(I>0\).

For every root the reciprocal radius bounds give \(2\sinh(p\lvert\log\lvert z\rvert\rvert)\le7/2\).
In v5 the dual Hessian identity bounds every normalized covariance diagonal by one, using convergent differentiated Gaussian series.
The symmetrized divergence is thus at most \(2\sum_i\sinh^2\ell_i\) and at least four times the square of total variation.
The \(2p\) logarithmic singular values give the uniform bound \(\sqrt p\,\sinh(\operatorname{arsinh}(7/4)/p)=O(p^{-1/2})\), without interchanging lattice and width limits.
The cubic at \(53/40\) is \(77/64000\), so eventually \(\rho\ge\rho_0\) and \(8/32+2g_p+\mu_p<\log2\).
This proves the binary half-density bound and the all-modulus estimate \(O(\epsilon_p+1/p)\) for vanishing tolerances.
The positive limit \(I\) rules out convergence of these total measures to zero.

I used the source units and prior reviews below only for the indicated interfaces.
The later Grayson reading supersedes the earlier caveat about injectivity.
The specialization uses the qualitative theorem with zeros and needs no disputed quantitative constant.
I did not re-audit the original proofs of Kneser's, Smyth's or Lawton's theorems or rely on a finite classification for the degree-ten example.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0926_v27.md#statement) | All hypotheses, metrics, power norms, minima, inclusions, (1)–(3), endpoints and exponent injectivity. |
| [Finding](#finding) | [Integrality](../../claims/Yin_C_G0926_v27.md#integrality) | Rank and quotient volumes in (4), binary defects and rigidity at every larger modulus. |
| [Finding](#finding) | [Cycle](../../claims/Yin_C_G0926_v27.md#cycle) | Difference and sum covers, determinant argument, ordered cancellation, (5) and the strict majority threshold. |
| [Finding](#finding) | [Addition](../../claims/Yin_C_G0926_v27.md#addition) | (6), stabilizers, subgroup example, translated interval, both exponent bounds, (1)–(2) and arbitrary covers. |
| [Finding](#finding) | [DeV13 citation](../../claims/Yin_C_G0926_v27.md#addition) | [Theorem 1, p. 1, v1](https://arxiv.org/pdf/1303.3539#page=1) for the actual quotient summands, statement and hypotheses. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0926_v27.md#separation) | (7), complex norm, both branches of (3), the period, metric choices, (8) and excluded differences. |
| [Finding](#finding) | [Tests](../../claims/Yin_C_G0926_v27.md#tests) | Reduction, uniform limits, (9), all sufficient tests, constants, subsequences, cutoffs and exact negations. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0926_v27.md#compression) | (10)–(11) for arbitrary positive measure, finite orders, auxiliary rank and the separate small-measure consequence of (5). |
| [Finding](#finding) | [Exterior construction](../../claims/Yin_C_G0926_v27.md#exterior) | Pullback, filtration, splitting, order, integral conjugacy, original exterior norm and compression scope. |
| [Finding](#finding) | [SS02 citation](../../claims/Yin_C_G0926_v27.md#exterior) | [Author version, p. 4](https://people.clas.ufl.edu/sin/files/steiner.pdf#page=6) for the symplectic filtration comparison only. |
| [Finding](#finding) | [Kow14 citation](../../claims/Yin_C_G0926_v27.md#exterior) | [2011 notes, Theorem 4.1.1](https://people.math.ethz.ch/~kowalski/representation-theory-notes.pdf#page=103), forward averaging proof in characteristic two for odd order. |
| [Finding](#finding) | [Degree ten](../../claims/Yin_C_G0926_v27.md#lehmer) | All polynomial identities, irreducibility, signature, powers, strict measure range, binary order and periodic obstruction. |
| [Finding](#finding) | [Prime family](../../claims/Yin_C_G0926_v27.md#prime) | All hypotheses, displacement, strict thresholds, uniform density limits and positive limiting measure. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0926_v27.md#scope) | Mathematical provenance, full companion observation, denominator distinction and missing upper estimate. |
| [Finding](#finding) | [Source registry](../../literature/references.bib) | Identification of DeV13, SS02 and Kow14, including the distinction between the 2011 notes and the 2014 book. |
| [Finding](#finding) | [Selected Task](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active objective and scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and unrestricted alternatives only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total log measure and both completion criteria for comparison only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | December 15 observation requirement and upper-estimate objective only. |
| [Finding](#finding) | [Normal action and slopes](../../claims/Yin_C_G0926_v1.md#statement) | Normality, exterior norms, total expansion and (1)–(2) of v1. |
| [Finding](#finding) | [Filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Saturation, canonical polygon, sublattice and quotient bounds, decomposable primal and dual wedges. |
| [Finding](#finding) | [Crossings](../../claims/Yin_C_G0926_v1.md#crossings) | Flag factorization, weights, integral extremal component and orthogonal norm comparison. |
| [Finding](#finding) | [Gra84](../literature/Gra84/Yin_U001.md#gra84-u001) | Section 1 slope sign, volume and quotient conventions. |
| [Finding](#finding) | [Finite fibres](../literature/Gra84/Yin_U001.md#finite-fibres) | Lemma 1.15 and primitive saturation. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Independent slope and crossing checks, including the two-flag attribution. |
| [Finding](#finding) | [R1491 correction](Yin_R_G1491_v1.md#source-recheck) | Finite-to-one statement on printed p. 608 only. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0911_v1.md#digits) | Positive unit factor and reciprocal all-power endpoint only. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Embedding counts, (17)–(19), positivity, units and strict degree drop. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published theorem on p. 169 with strict threshold and reciprocal sign. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Reciprocal convention and normalization in the earlier reduction. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent reduction interface only. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the norm product and existence scope. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic rational factors for the trace polynomials and monic Eisenstein for translated prime cyclotomics. |
| [Finding](#finding) | [Degree-ten polynomial](../../claims/Yin_C_G0226_v1.md#lehmer-joint-prime-control) | Coefficients and singleton fibre comparison only. |
| [Finding](#finding) | [Completion identity](../../claims/Yin_C_G0247_v1.md#excess-two-salem-classification) | Identification by multiplication only. |
| [Finding](#finding) | [R513](Yin_R_G0513_v1.md#current-joint-minor-finding) | Self-reviewed identification and fibre argument only. |
| [Finding](#finding) | [R523](Yin_R_G0523_v1.md#current-excess-two-salem-finding) | Independent identification of the degree-ten factor only. |
| [Finding](#finding) | [Binary factors](../../claims/Yin_C_G0904_v164.md#examples) | The two quintics and return at 31. |
| [Finding](#finding) | [Binary division](../../claims/Yin_C_G0904_v4.md#braid) | Explicit quotient at 31 only. |
| [Finding](#finding) | [R562 v1848](Yin_R_G0562_v1848.md#finding) | Independent binary return example only. |
| [Finding](#finding) | [R562 v1287](Yin_R_G0562_v1287.md#finding) | Independent quotient multiplication only. |
| [Finding](#finding) | [Prime inputs](../../claims/Yin_C_G0345_v306.md#statement) | Family (2), mixed-signature independence and limit (4). |
| [Finding](#finding) | [Irreducibility](../../claims/Yin_C_G0345_v306.md#input) | Frobenius, trace signs, degree doubling and mixed signature. |
| [Finding](#finding) | [Prime cycle](../../claims/Yin_C_G0345_v306.md#prime) | Signed cyclic action, rational constituents and independence modulo torsion. |
| [Finding](#finding) | [Prime-degree action](../literature/Jo13/Yin_U001.md#prime-degree) | Existence of a full cycle in the transitive image only. |
| [Finding](#finding) | [First measure](../../claims/Yin_C_G0345_v306.md#limit) | Specialization, slicing, strict positivity and upper comparison with the plastic number. |
| [Finding](#finding) | [Den09 conventions](../literature/Den09/Yin_U001.md#mahler-measure) | Log integrability, monomial invariance and Jensen normalization. |
| [Finding](#finding) | [Den09 specialization](../literature/Den09/Yin_U002.md#den09-u002) | Theorem 14, p. 12, for a fixed Laurent polynomial with zeros and a diverging shortest relation. |
| [Finding](#finding) | [BGMP24 qualification](../literature/BGMP24/Yin_U001.md#checked-comparison-and-avoided-proof-step) | Scope of the quantitative objection only. |
| [Finding](#finding) | [R562 v306](Yin_R_G0562_v306.md#prime-signature-obstruction-review) | Independent checks of prime inputs, mixed signature, independence and limiting integral. |
| [Finding](#finding) | [Gaussian law](../../claims/Yin_C_G0926_v5.md#gaussians) | Centered lattice law at every positive width. |
| [Finding](#finding) | [Variation convention](../../claims/Yin_C_G0926_v5.md#probabilities) | Natural logs and half the sum of absolute differences. |
| [Finding](#finding) | [Full-law estimate](../../claims/Yin_C_G0926_v5.md#variation) | Spectral bound in (1) for a normal automorphism. |
| [Finding](#finding) | [Dual Hessians](../../claims/Yin_C_G0926_v5.md#duality) | Fourier convergence, differentiation and covariance upper bound only. |
| [Finding](#finding) | [Displacement proof](../../claims/Yin_C_G0926_v5.md#variation-proof) | Normalizer cancellation, inverse spectrum, covariance and variation constants. |
| [Finding](#finding) | [Family application](../../claims/Yin_C_G0926_v5.md#family) | Degree preservation, limiting measure, radial bound and uniform variation estimate. |
| [Finding](#finding) | [Gaussian transform](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | One-dimensional transform with the stated scale. |
| [Finding](#finding) | [Periodization](../../claims/Yin_C_G0914_v26.md#uniform) | Unfolding and the covolume factor only. |
| [Finding](#finding) | [Root radii](../../claims/Yin_C_G0901_v152.md#limit) | Reciprocal annulus and bound for the scaled radial logarithms only. |
| [Finding](#finding) | [R786](Yin_R_G0786_v1.md#primitive-model-current-independent) | Independent Fourier normalization check only. |
| [Finding](#finding) | [R1462](Yin_R_G1462_v1.md#finding) | Independent Gaussian periodization interface only. |
| [Finding](#finding) | [R562 v1212](Yin_R_G0562_v1212.md#finding) | Independent radial bound only. |
| [Finding](#finding) | [R1584](Yin_R_G1584_v1.md#finding) | Independent displacement, prime-family and qualitative specialization checks, including the primary BGMP24 Theorem 3.1 interface. |
| [Finding](#finding) | [Reciprocal setting](../../claims/Yin_C_G0910_v16.md#statement) | Even degree and reciprocal convention only. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Dimension and rational affine rank on the perturbations. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent review of that rank convention only. |
