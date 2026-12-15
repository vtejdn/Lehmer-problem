---
author: Yin
---

# Independent review of integral plane rotations and the comparison of Salem powers

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T18:21 UTC I found [C934 v9](../../claims/Yin_C_G0934_v9.md#statement) mathematically supported in full.
The list of nonzero \(H\) from integral rotations is exact for \(m(B)<\log(11/4)/12\).
The inverse construction works with multiplicities and both endpoint traces.
The bound (9) is conditional on the specified correction and count test.
There is a minor source qualification below.

Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, development discussions or proposer defenses.
Before reading the candidate I verified the SHA-256 of the 15,495 working bytes as `C7610A73823C8C88ED745A251969BA43E9884E6C93E81E0C118483B6DB353EC3`.
The review covers that text before any decision append.
I read the assignment, local rules, selected contracts and allocation, then the candidate, mathematical inputs and relevant source statements.
I formed my first findings before consulting the earlier project verdicts and their bindings.
I then compared the selected evidence and checked the source passages at the scopes below.
There was no mathematics erratum file.
This is a mathematical review without proof-assistant verification or a decision on a Claim or Task.

### The two determinants and the total measure

Factoring \(I-XD\) gives \(E^{\mathsf T}(I-XD)^{-1}XDE=(K-I_2)/2=G\).
Eliminating opposite identity blocks gives the small determinant in (7) with \(I_2-O\) in that order.
The transpose symmetry of \(G\) kills the sine term in the trace and \(\det(I_2-O)=2(1-c)\).
Since \(\det K-1=2\operatorname{tr}G+4\det G\), the multiplier of \(\det K-1\) is \((2-z-z^{-1})/4\).
The two-row minors occur squared, with sum one at \(X=0\).
Subtracting one from each \(k_i k_j\) supplies exactly \(2X(\alpha_i+\alpha_j)\) over the two linear factors.
This gives the stated \(H\) even at repeated entries and makes the coefficient of \(z\) equal to \(-H\).

For every \(\lvert z\rvert=1\), right multiplication by \(R(z)\) preserves the singular values \(\lvert\alpha_j\rvert\).
On the \(h\)-th complex exterior power the rotation remains unitary and the diagonal part has entries given by all \(h\)-fold products in an orthonormal wedge basis.
Triangularizing \(DR(z)\) puts the product of its \(h\) expanding eigenvalues, counted with algebraic multiplicity, on the diagonal of the induced exterior power.
Its modulus is therefore at most the largest such singular product.
This is bounded by the product of all singular values above one, including the cases \(h=0,N\).
Each factor \(1-\beta X\) contributes \(\log^+\lvert\beta\rvert\) by Jensen, including boundary zeros.
The constant coefficient in \(X\) is one for every angle.
In particular the positive logarithm is bounded and the fiber mean is nonnegative, so Tonelli bounds the integral of the negative part as well.
Integrating on the two independent probability circles proves (1) without division by dimension.

### Signed reciprocity and classification

For \(H\ne0\) the strict bound gives \(m(F)<\gamma<\log\theta_0\) by the two inequalities at \(6/5\).
In the reciprocity argument of v1, specialization along \((1,L)\) separates the fixed support eventually and the least nonzero relation has supremum norm \(L\) for \(L\ge1\).
Lawton's limit passes to logarithms since \(M(F)>0\).
After removing monomials the extreme coefficients have modulus one below \(\theta_0<2\).
Smyth applies to each monic irreducible except \(t-1\), which contributes a minus sign on reversal.
A constant signed pairing on an infinite subsequence lifts because a linear polynomial in \(L\) vanishing there is zero.
The extreme \(z\)-powers force the shift in \(z\) to vanish.
Comparing \(-H\) and \(B+2H\) gives the same signed multiplier for \(H\) and \(B\), necessarily \(\pm X^{-N}\) since \(B\) has support endpoints \(0,N\).
Either sign gives \(f^*=f\) for \(f=(B+2H)/H\).

Off the finite zero set of \(H\) on the circle, \(f\) is real and \(zF=-H(z^2-fz+1)\).
Both quadratic roots have modulus one for \(\lvert f\rvert\le2\), including the double roots at either endpoint.
Otherwise the larger modulus is \(\exp a(f)\), also for \(f<-2\).
Logarithmic integrability gives \(m(F)=m(H)+h(f)\), retaining all content even if the fraction is unreduced.
In v1 (5) take \(U=B+2H,\ V=H,\ p=11\), so the scalar threshold is \(\gamma\) itself.
The cleared Chebyshev difference is zero modulo 11 by the binomial identity at \(w+w^{-1}\), without division modulo 11.
If nonzero its log measure is at least \(\log 11\), whereas the two exponential bounds and Haar invariance give at most \(\log4+12(m(H)+h(f))<\log11\).
The resulting rational identity gives \(11h(f)=h(f)\).
For a reduced denominator \(V_0\), monicity and coprimality force \(V_0^{11}\mid V_0(X^{11})\).
The extreme exponents agree, so the quotient is constant.
Two lowest exponents \(a<b\) would give a nonzero term at \(10a+b<11b\) only on the power side.
The monomial left over has unit coefficient since \(m(V_0)\le m(H)<\log2\).
Continuity then gives the everywhere bound of two.

The pole at zero forces a positive top exponent \(k\) by symmetry.
The alternating average on the \(2k\)-th roots selects just the two equal extreme coefficients, also for \(k=1\).
Its modulus is at most two, so integrality forces equality with sign \(\epsilon\).
All summands attain the same extreme.
After subtracting \(\epsilon(X^k+X^{-k})\) and multiplying by \(X^{k-1}\), a polynomial of degree at most \(2k-2\) has \(2k\) distinct zeros.
Thus \(f-2=\epsilon X^{-k}(1-\epsilon X^k)^2\).
Coprimality with \(X\) and the monic square give the exact divisibility and (3).

Conversely inversion permutes the \(k\) simple roots of \(t^k=\epsilon\) for either sign.
The square supplies two disjoint copies, giving two distinct coordinate positions with the same value even for \(k=1\).
The uniform columns have disjoint support and norm one.
The mean of the \(j\)-th powers on either copy is zero unless \(k\mid j\), when it is \(\epsilon^{j/k}\).
Consequently both diagonal entries of \(K\) have the stated value and (7) recovers (2).
This proves attainability of every listed \(H\), without an assertion about realizing zero or optimality of the numerical threshold.

### Ties, endpoints and the inverse construction

The counts immediately before and after each tied block lie in \([0,2]\).
With both signs available one can step inward at either boundary, and a remaining monotone run stays between its starting and final counts.
Occupying a free color at each arrival and releasing an occupied one at each departure is therefore feasible.
Both colors finish occupied, so each list alternates and begins and ends with an arrival.
For strict ordering the residue at \(a_i\) has \(l-i\) negative factors in both numerator and denominator derivative.
The weights sum to one by the coefficient at infinity, also for \(l=1\).
Perturbing in this order and taking a subsequence in the finite closed simplex preserves the cleared polynomial identity.
Thus (8) permits zero weights and coincident poles without evaluating a residue at a multiple root.

Each occurrence uses two distinct coordinate positions, even for a repeated trace or for \(\alpha=\alpha^{-1}=\pm1\).
The entries \(\sqrt{w_i/2}\) give total squared norm one on each color and zero cross term.
The pair average is \((1-X^2)/(1-a_iX+X^2)\).
Multiplying the two diagonal entries supplies \((X^{-1}-X)^2=y^2-4\), cancelling exactly the two added trace factors in the rational identity.
Their lift is \((1-X^2)^2\), so (7) gives (5) with the factor \(1/4\).
The common monic factor can be cancelled modulo four even over this ring with zero divisors.
The distinct highest degrees \(n+j\) with coefficient one make the lift injective there, proving both directions of the congruence test.

At \(z=1,-1\) the outputs are the lifts of \(S,T\) with the same added factor of measure zero.
When \(m(B_S)<\gamma\), nonzero integral \(H\) replaces only \((1-\epsilon X^k)^2\) by \((1+\epsilon X^k)^2\) between these two evaluations.
For \(H=0\) the outputs agree identically.
All nontorsion multiplicities therefore agree in either case.
For the specified exterior ordering the count is zero below \(-2\), equals \(1+N_S-N_T\) on \([-2,2)\), and is two at \(2\) even with endpoint ties.
It drops to one at the smaller exterior root and returns to two at the larger, proving precisely (6).

### Powered minima and the limit of the implication

Full degree makes each powered list the distinct conjugates of its exterior element.
Reciprocity pairs the roots and identifies the monic powered polynomial with its constant-one form.
A trace factorization would lift to a proper factorization, so the two monic trace polynomials are irreducible, simple and coprime by their distinct exterior roots.
All interior traces lie strictly between the endpoints since no original conjugate is torsion.
The coefficient map for squaring has coordinates \(c_j^2+2H_j(c)\) with integral \(H_j\), also for repeated residues.
It fixes integral inputs modulo two and sends congruence modulo two to congruence modulo four since the difference of the squares and twice the difference of the integral polynomials are both divisible by four.
Hence C911 v1 (3) at \(a=p=2\) gives the full coefficient congruence, which descends by the same triangular lift and persists after multiplication by the congruent corrections.

Every correction trace is in \([-2,2]\) because its lifted quadratic roots are torsion.
The corrections and added endpoints cost zero and cannot remove the different nontorsion factors.
Thus (6) gives \(4\log\lambda=m(B_{S_4C})\ge\gamma\), exactly (9).
Without corrections each interior jump has size one, so (6) forces every even prefix to have difference zero.
Conversely opposite labels in each disjoint pair give the required prefix bounds.
There are \(2g-2\) interior entries and the final two exterior entries have opposite labels.
The defect in C917 v10 counts precisely the failing pairs here, with no nonreal term.

The full \(B\) is recovered at \(z=1\), and (5) retains both full lifted lists through the two evaluations.
No rank claim about the nonlinear passage from the original minimum to its powers follows from C910 v16.
For a fixed eligible minimum the exact failure of the correction test means that for every admissible congruent pair there is some \(y\in[-2,2)\) with absolute count difference at least two.
A value \(\log\lambda<\log(11/4)/48\) would force that failure.
Failure alone implies no such value.
Neither the existence of corrections for every minimum nor either unrestricted Lehmer alternative follows.

### Source scope and earlier evidence

The 18,666 bytes before the assessment of C934 v1 match R1932's digest.
I used its scalar and reciprocity arguments only.
I could not match the pre-assessment body of C926 v1 to R1491's whole-file candidate digest.
I checked the exterior norm directly above, without transferring that verdict to the current file.
The Grayson recheck concerns a different step.
I checked the coefficient arguments in C911 v1 and C904 v244 and compared the corresponding reviews at their actual digit scopes.

I accept the stated Jensen, Tonelli, factorization, Smyth and Lawton inputs at the passages and hypotheses below.
I did not re-audit the original source proofs.
Den09 supplies the Haar convention and reports Lawton's result.
I used the one-variable product formula with the leading scalar and excluded the normalized-height identification on its first page.
Hungerford's symmetric-polynomial proposition is phrased over a field.
Its monic reductions preserve integral coefficients, and uniqueness over the rationals identifies the resulting symmetric expression.

The determinant expansion, eigenvalue product bound, Chebyshev extremal calculation and strict residue formula are proved locally.
The source identifications below are attributions.
In particular the eigenvalue comparison is the forward Weyl inequality for a complex square matrix, as stated by Durmuş Bozkurt, Tin-Yau Tam and Wen Yan, *Singular values and eigenvalues of matrices in* \(\mathfrak{so}_n(\mathbb C)\) *and* \(\mathfrak{sp}_n(\mathbb C)\), Annals of Functional Analysis 5 (2014), no. 1, 94–100, Theorem 1.1.
In the comparison at the end of v9, Marcus, Spielman and Srivastava use weak inequalities in Definition 3.1 on pp. 331–332.
Positive leading coefficients are explicit in Lemma 3.2 and Definition 3.3, and are not required by Definition 3.1 itself.
All polynomials used for (8) are monic and the proof uses no selection theorem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Rotation theorem](../../claims/Yin_C_G0934_v9.md#statement) | All hypotheses, Laurent integrality, total measure, (1)–(3), both directions and the nonzero restriction. |
| [Finding](#finding) | [Trace theorem](../../claims/Yin_C_G0934_v9.md#trace) | All multiplicities, (4)–(6), exact congruence, different nontorsion parts and exterior ordering. |
| [Finding](#finding) | [Plane calculation](../../claims/Yin_C_G0934_v9.md#plane) | Both determinant identities, minors, exterior norm, all fibers and integration in (1) and (7). |
| [Finding](#finding) | [Classification](../../claims/Yin_C_G0934_v9.md#classification) | Signed reversal, rational scalar estimate, equality at the sampling points, divisibility and all realizations. |
| [Finding](#finding) | [Inverse construction](../../claims/Yin_C_G0934_v9.md#inverse) | Coloring, ties, simplex limit, (8), inverse pairs, cancellation, integrality, evaluations and endpoint counts. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0934_v9.md#powers) | Full hypothesis and proof of (9), dyadic exponent pair, all allowed corrections and the uncorrected equivalence. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0934_v9.md#origin) | Attributions, comparisons, full arithmetic observation and limits of the implication. |
| [Finding](#finding) | [Laurent convention](../../claims/Yin_C_G0934_v1.md#statement) | Integer Laurent ring, inversion, fraction field and Haar normalization. |
| [Finding](#finding) | [Thresholds](../../claims/Yin_C_G0934_v1.md#pencil) | Distinction between the scalar constant and the smaller matrix constant, without using the matrix theorem. |
| [Finding](#finding) | [Scalar lemma](../../claims/Yin_C_G0934_v1.md#scalar) | Logarithmic integrability, real quadratic fibers, (4) and (5) with one variable, prime 11 and denominator \(H\). |
| [Finding](#finding) | [Identity case](../../claims/Yin_C_G0934_v1.md#identity) | Zero integral, reduced denominator, support and continuity in the rational identity. |
| [Finding](#finding) | [Reciprocity](../../claims/Yin_C_G0934_v1.md#reciprocity) | Signed reversal of a fixed two-variable polynomial by specialization, including the strict cutoff. |
| [Finding](#finding) | [Scalar selection](../../claims/Yin_C_G0934_v1.md#decision-laurent-matrix-gap) | Exact scalar and reversal arguments and the evidence selected for them. |
| [Finding](#finding) | [R1932](Yin_R_G1932_v1.md#finding) | Independent coverage of those unchanged arguments and their source interfaces only. |
| [Finding](#finding) | [Exterior powers](../../claims/Yin_C_G0926_v1.md#statement) | Singular products in orthonormal exterior bases and degree zero, with the complex case checked here. |
| [Finding](#finding) | [Exterior selection](../../claims/Yin_C_G0926_v1.md#decision-simultaneous-slope-bound) | Identification of the reviewed expansion convention only. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Earlier independent real exterior norm calculation, subject to the digest limitation above. |
| [Finding](#finding) | [R1491 source scope](Yin_R_G1491_v1.md#source-recheck) | The corrected attribution concerns saturation only. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) for the full list at prime two and exponent two, regardless of residue coincidences. |
| [Finding](#finding) | [Power selection](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Selected proof and contraction input for (3) only. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent check of the initial digit and iteration including the prime two. |
| [Finding](#finding) | [Coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits) | Integral symmetric coefficient polynomials, signs, contraction and iteration. |
| [Finding](#finding) | [Digit selection](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Selection of the coefficient argument and first digit. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Independent contraction check with arbitrary multiplicities. |
| [Finding](#finding) | [First digit](../../claims/Yin_C_G0904_v239.md#frobenius) | Integral coefficient powering and reduction modulo the prime on the polynomial side. |
| [Finding](#finding) | [First digit selection](../../claims/Yin_C_G0904_v239.md#decision-simultaneous-frobenius-observations-adopted) | Selection of that initial congruence only. |
| [Finding](#finding) | [R562 v1960](Yin_R_G0562_v1960.md#finding) | Independent verification of the full polynomial first digit. |
| [Finding](#finding) | [Trace ordering](../../claims/Yin_C_G0917_v10.md#ordering) | Definition of the defect in the all-real case and the initial pairing convention. |
| [Finding](#finding) | [R1229](Yin_R_G1229_v1.md#finding) | Independent check of the parity and nonreal correction in the comparison. |
| [Finding](#finding) | [Arcsine pencil](../../claims/Yin_C_G0917_v9.md#pencil) | Full-degree trace convention and parameter range after changing the circle variable by a sign. |
| [Finding](#finding) | [R1225](Yin_R_G1225_v1.md#finding) | Independent trace and arcsine comparison only. |
| [Finding](#finding) | [Rank domain](../../claims/Yin_C_G0910_v16.md#statement) | Scope for monic reciprocal degree twice the trace degree. |
| [Finding](#finding) | [Rank convention](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank on the reciprocal perturbations, used for comparison only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent evidence on the observation domain, without an inference on nonlinear power maps. |
| [Finding](#finding) | [Haar and Jensen](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm, one-variable root product and unit-circle zeros. |
| [Finding](#finding) | [Height caveat](../literature/Den09/Yin_U001.md#height-normalization-finding) | Exclusion of the normalized-height identification. |
| [Finding](#finding) | [Den09 convention](../../literature/pdf/Den09.pdf#page=1) | Preprint v1, first page, integral and normalization caveat. |
| [Finding](#finding) | [Lawton limit](../literature/Den09/Yin_U002.md#den09-u002) | Theorem 14, fixed Laurent polynomial with zeros allowed and least relation in supremum norm. |
| [Finding](#finding) | [Lawton statement](../../literature/pdf/Den09.pdf#page=12) | Preprint v1, p. 12, convergence of multiplicative measures. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict inequality and the exclusions of zero and one. |
| [Finding](#finding) | [Smyth source scope](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Constant case in the source audit and reduction to monic irreducibles. |
| [Finding](#finding) | [Smyth statement](../../literature/pdf/Smy71.pdf#page=1) | Published p. 169, exact reversal and cubic threshold. |
| [Finding](#finding) | [Boundary zeros](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, centered formula (1.2) with monomials removed. |
| [Finding](#finding) | [Root product](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading scalar, multiplicity and additivity including constants. |
| [Finding](#finding) | [BM05 normalization](../literature/BM05/Yin_U001.md#bm05-u001) | Journal (1–1), normalized Haar integral. |
| [Finding](#finding) | [Quadratic fibers](../literature/BM05/Yin_U001.md#source-quadratic-families) | Journal (3–1)–(3–2), both signs of a real trace, retaining the leading coefficient. |
| [Finding](#finding) | [Tonelli](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15, pp. 200–201, nonnegative measurable parts on finite product spaces. |
| [Finding](#finding) | [Factorization](../../literature/pdf/Hun74.pdf#page=188) | III.6, pp. 162–164, content and primitive irreducibility, Lemmas 6.11–6.13. |
| [Finding](#finding) | [Polynomial domain](../../literature/pdf/Hun74.pdf#page=190) | Theorem 6.14, unique factorization before localization. |
| [Finding](#finding) | [Symmetric functions](../../literature/pdf/Hun74.pdf#page=280) | V.2, pp. 254–255, Proposition 2.20 and the monic reductions underlying the integral coefficient map. |
| [Finding](#finding) | [Trace normalization](../../claims/Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | DLMF 18.5.1 rescaled to twice the first-kind polynomial at half the trace. |
| [Finding](#finding) | [R240](Yin_R_G0240_v1.md#chebyshev-damping-whole-finding) | Self-reviewed first-kind source identification only. |
| [Finding](#finding) | [Residue precedent](../literature/MS05/Yin_U001.md#ms05-circular-interlacing) | Location of the strict real partial fractions in Lemma 4, separate from circular interlacing. |
| [Finding](#finding) | [Strict residues](../../literature/pdf/MS05.pdf#page=3) | Preprint v2, Lemma 4, (1)–(2) with numerator multiplier one and an upper bound on the last pole, before the local limit to ties. |
| [Finding](#finding) | [Ordering selection](../../claims/Yin_C_G0917_v10.md#decision-dyadic-real-trace-ordering) | Identification of the reviewed ordering comparison only. |
| [Finding](#finding) | [Pencil selection](../../claims/Yin_C_G0917_v9.md#decision-trace-pencil-euler-staircase) | Identification of the reviewed trace and parameter conventions only. |
| [Finding](#finding) | [Rank selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Identification of the reviewed rank comparison only. |
| [Finding](#finding) | [R1630](Yin_R_G1630_v1.md#finding) | Recorded Tro22 source check, Propositions 2.34(1) and 2.36, p. 18, square exterior products only. |
| [Finding](#finding) | [Determinant attribution](../../claims/Yin_C_G0934_v9.md#plane) | [Knill v3, (1), p. 1](https://arxiv.org/pdf/1306.0062#page=1) for the two-column minor sum and [Corollary 8, p. 16](https://arxiv.org/pdf/1306.0062#page=16) for the equal expansions after exchanging the rectangular factors. |
| [Finding](#finding) | [Product attribution](../../claims/Yin_C_G0934_v9.md#plane) | [Bozkurt, Tam and Yan, p. 94, Theorem 1.1, (1.1)–(1.2)](https://ftp.gwdg.de/pub/misc/EMIS/journals/AFA/AFA-tex_v5_n1_a11.pdf#page=1) for decreasing moduli and singular products at the expanding count, including equality at full size. |
| [Finding](#finding) | [Extremal comparison](../../claims/Yin_C_G0934_v9.md#classification) | [DLMF §18.38(i)](https://dlmf.nist.gov/18.38.i) for the monic minimax property on \([-1,1]\), with equality rigidity checked locally. |
| [Finding](#finding) | [Interlacing attribution](../../claims/Yin_C_G0934_v9.md#origin) | [MSS15b, §3.1, pp. 331–332](https://annals.math.princeton.edu/wp-content/uploads/annals-v182-n1-p08-p.pdf#page=6) for Definition 3.1, common interlacing and the scope of the leading sign convention. |
| [Finding](#finding) | [Source registry](../../literature/references.bib) | Source identities for the selected passages and comparisons, with the Bozkurt, Tam and Yan entry absent at review time. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active objective and limits of this review. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and unrestricted positive logarithmic gap. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and the two completion alternatives. |
| [Finding](#finding) | [Joint selection](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Identity and scope of the common contract. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 UTC, independent variables and full arithmetic observation. |
