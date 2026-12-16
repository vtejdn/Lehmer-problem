---
author: Yin
---

# Gaussian translates and spectral leakage for cyclotomic extensions of reciprocal orders

<a id="finding"></a>
## Independent finding on C926 v57

At 2026-12-16T03:28 UTC I found the full [statement](../../claims/Yin_C_G0926_v57.md#statement) and argument through (23), including both examples and the comparison family, mathematically supported.
The missing lower bound in (20) is a hypothesis.
The comparison family rules out its extension to the larger class preserving all power degrees.
It establishes neither (22) on strict records nor a sequence of positive total logarithmic measures tending to zero.

Sheng Yin is the human author of this record.
I reviewed as a separately assigned Codex agent outside proof development and repair, with no collaborator dialogue, development briefing or author defense.
Before inspecting the claim I verified the working file's SHA-256 as `A552C59415D2B0F9B63EB6254E9BEC22D2FD9ECA55E2D6E83467A88F2CC39E2A`.
The input comprises lines 1–812, 46,425 bytes, before any assessment append.
I read the assignment, governing rules, Task scope and applicable allocation, then the candidate and the necessary mathematical inputs.
The candidate itself identifies earlier reviews.
I formed my first findings from the argument before consulting previous verdicts, then checked the applicable decisions, findings, relationships, bindings and source evidence.
No project erratum file was present.
This finding selects no assessment and supplies no Task completion audit or proof-assistant verification.

### Integral labels and spectral projections

Irreducibility and positive measure exclude roots of unity and hence both endpoints and every added root.
The reciprocal quadratic presentation stays free over the enlarged trace ring even when its reduction modulo two has repeated factors.
The added inverse pairs have zero radial logarithms.
Thus \(\mu=\sum_x\ell_x\), \(h=\max_x\ell_x\) and \(q=2\sum_x\ell_x^2/h^2\) stay unchanged, with both nonreal trace maps counted and \(hq\le2\mu\).
The last column of \(B^{-1}M\) gives the coefficients of \(SH\) below its leading term up to sign.
Multiplication by the fixed monic \(H\) is injective on variations of \(S\), and the trace recurrence gives a triangular integral change with unit diagonal including the middle coefficient.
This verifies rank \(g\) on the original perturbations of C910 v16 at the input, without claiming recovery from the scalar expectations.

The sign and shift commute up to \((-1)^{b_0^ta_0}\), which makes (5) a Hermitian involution.
Negating both labels preserves it, and adding \(2(p,n)\) contributes precisely \((-1)^{p^ta_0+b_0^tn}\).
Reordering the two Fourier images changes the central phase to \(\mathrm i^{-b_0^ta_0}\), the phase of \((-Ba_0,B^{-1}b_0)\).
The diagonal ratio \(\mathrm i^{M[a_0]}(-1)^{s^tMa_0}\) depends only on the representative modulo two because changing a lift by an even vector changes its quadratic value by a multiple of four.
The resulting shear gives \(Av\) with the minus sign on \(Ba_0\).
Conjugation propagates a change of integral lift by the same sign at every time.

In the coordinates \(Xw-n\), \(A\) acts by multiplication by \(X\).
The factor \(X^k\) is invertible, so the kernel condition is annihilation of both \(w,n\) by \(H\) modulo \(SH\).
Cancellation in the integral polynomial ring identifies each annihilator with \(S R_H\) and gives uniqueness modulo \(H\).
Thus \(D_y^{2k}=-I\) on the label pairs and the operators have period dividing \(2k\).

The negative exponent in the finite average gives conjugation eigenvalue \(e^{\pi\mathrm i s/k}\) by forward cyclic shift.
A block with this eigenvalue joins an eigenspace at \(\lambda\) to one at \(e^{\pi\mathrm i s/k}\lambda\).
Its compression vanishes for \(d_s>2\delta\), with no assertion at equality.
Replacing the two copies of \(\psi\) costs at most twice the omitted norm per coefficient.
The sum of squared moduli of the normalized Fourier coefficients of the error equals its mean square, so there is no factor depending on \(k\) or the spectral multiplicities.
For the difference operator, conjugation by \(U^k\) gives its negative, forcing angular separation at least \(\pi/k\).
Its norm is at most two, giving (8) and the second estimate of (6).
Conjugating both vector and operator by \(C^{-1}\) preserves the leakage, and every minimum is attained since there are finitely many projections.

### Gaussian normalization and the common quotient

For the unbarred and barred variables in (9), the inverse map \((r,n')\mapsto(r+n',r-n')\) runs through the required pairs once on the two half-shifted lattices.
The cross term is \(2\pi\mathrm i r^t X_{\rm re}n'\).
Unfolding the modulated Gaussian at frequency \(p'\) gives the inverse precision \(Y^{-1}\) at \(p'-X_{\rm re}n'-b_0/2\) and phase \((-1)^{p'^ta_0}\).
With \(p'=p+b_0\) the extra \((-1)^{b_0^ta_0}\) cancels the one from the central phase and the shift of \(n'\).
The remaining sign is \((-1)^{p^ta_0+b_0^tn}\).
The common determinant cancels against the positive zero-label sum.
Positive definiteness before and after the transform gives absolute convergence, also for the shifted sums.

The trace pairing at a nonreal pair is \(2\Re(c_x v_x a_x)\), while the pair contributes \(|c_x|b_x|v_x|^2\) to \(Y[v]\).
The dual norm therefore gives \(2|c_x||a_x|^2/b_x\) per trace map, also at real roots.
Completing the two squares with \(a=w-\widetilde t n/2\) proves (10) without identifying conjugation with inversion.
The equal conjugate weights also give normal multiplication on the original real space.
At an added trace \(|H'(x)|b_x=2k\) by differentiating \(2\cos(k\theta)\).
At an original trace the denominator \(|H(x)|\) in (10) corresponds exactly to dividing the argument of (12) by \(H(t)\).

Monic division gives \((S)\cap(H)=(SH)\) and representatives differing by \(Sv+Hw\) have a common lift.
Hence (11) also glues compatible units and their inverses.
The absolute determinant of multiplication by \(H(t)\) gives the index \(N\).
In (9) unimodularity permits \(p=Bw\) on the enlarged order.
Taking the top coefficient after multiplication by \(S\) gives the top coefficient modulo \(H\).
Thus the sign uses \(z_1j+z_2f\), equivalent modulo two to the alternating pairing, and only the auxiliary component receives the shift \(S(y)\eta/2\).
For each fixed auxiliary pair \(z\), every original pair over its residue occurs once, yielding the entire indicated translate after division by \(H(t)\).
This needs no division by two in \(D\).
The determinant-one action \(D_y\) preserves the pairing and multiplies the two auxiliary differences by reciprocal unit phases.
Changing variables therefore transports \(K\) and gives \(G(D_y^a d_0)\) in (14).
In original coordinates \(tr'-s'-\alpha r'=\alpha^{-1}(r'-\alpha s')\), fixing the direction of this action.

For (15) the original pairing matrix \(B'\) has absolute determinant \(N\).
The shear by symmetric \(X'\) and the two inverse scalings in \(F\) preserve the alternating form and volume.
Before applying \(F\) the alternating dual requires \(p\) and \(B'n\) integral, equivalent to \(H(t)w,H(t)n\in R\) since the unit pairing is unimodular.
In Euclidean coordinates this dual is an orthogonal image of the ordinary dual.
Its \(N^2\) cosets have total mass \(N G(0)\) by width-one periodization at covolume \(N\).
The positive dual coefficients give the centered maximum.

### One added trace and small moduli

At \(k=1\) the trace quotient is evaluation at zero modulo \(m\).
Inversion changes \(s\) to \(-s\) on residues, and negation gives the other reflection.
The auxiliary metric is \((z_1^2+z_2^2)/m\).
Here \(Me=0\) and \(e^tBe=u_H S(0)\), so the axial labels give \(Z_{Be},X_e\) with difference of norm \(\sqrt2\) for odd \(m\).
The shift in the first coordinate and the sign in the second give \(V_rT_s'\), with the factors exchanged at the next time.
Changing the sign of \(S(0)\) changes the half-shift by a whole modulus.
For the remaining nonzero parity class the odd-modulus sum changes sign under \(j\mapsto-j-S(0)\), hence cancels by reflection.
For even modulus the two successive diagonal labels give the same operator by (7).
This checks maximality of the axial difference for every \(m\), including the trivial quotient.

At \(m=2,3\) the mixed residues have equal mass, and their antisymmetric terms vanish.
The two axes give the sign \(b-c\) and multiplicity \(m-1\) in (18).
Summing (15) gives \(b+c+(m-1)d=1\).
The denominator divided by \(G(0)\) lies between \(F_0^2\) and \(m F_0^2\) since \(\sum_r F_r=\sqrt m F_0\).
At \(m=2\) the numerator coefficient is \(F_0^2+F_1^2\), so (8) gives the stronger bound \(\mathcal L_{1,u}(\delta)\ge |b-c|/8\).
At \(m=3\) the \(j=-2\) term of \(V_1\) exceeds \(2/3\), \(T'_0>9/10\), and the absolute tail starting at distance two is at most \(2e^{-4\pi/3}/(1-e^{-5\pi/3})<e^{-\pi/3}\), so \(T'_1<0\).
The coefficient in (18) is at least \(2(3/5)/(3(11/10)^2)>3/10\), which after division by \(2\sqrt2\) exceeds \(1/10\).
These coefficients also give the two lower comparisons after (19), since the nonconstant coefficient at \(k=1\) is half the difference.

The sum and difference bijection onto pairs congruent modulo \(2O\) uses width \(\sqrt2\) in both new factors.
Cauchy–Schwarz and reflection give \(b^2c^2\le d^2\).
At three, applying the same inequality to the sum and difference shifts gives \(d^4\le bc\) since \(3/t\in R\).
Thus \(2d^2\le1-2d\) there.
Positivity of \(b+c\) selects the stated threshold \(d_*=(1+\sqrt m)^{-2}\) in (2).
For \(T-3\) the completed squares have coefficients \(6\pi/\sqrt5\) and \(15\pi/(2\sqrt5)\).
The centered sum is below two and the first translate exceeds \(1/3\).
For the second, the nearest slice has half-integer horizontal arguments and contributes less than \((1/3)(1/2)\).
The remaining two tails start at \(2/3,4/3\) in absolute vertical coordinate and together contribute less than \(1/12\) by the displayed geometric bound.
This gives \(b-c>1/24\) and leakage above \(1/240\) outside the small-measure range.

The quotient by \(\alpha^{2k}+1\) has additive order \(N^2\).
When \(N=1\) all expectations are constant in time by (14), which only forces the tested differences and nonzero frequencies to vanish.
C345 v598 gives simultaneous triviality at period \(4k\) in the stated logarithmic range, hence also for the factor \(\alpha^{2k}+1\), at multiplicative measure above eight.
Conversely the order of \(\alpha\) modulo \(2O\) gives some \(k\) with \(H_k(t)\in2O\cap R=2R\), hence \(N\ge2^g\), without forcing a nonzero test.
At moduli two and three each unit residue is a sign, so every original unit lifts.
Multiplication by a unit identifies the square-twisted metric with the old one and acts by a common sign on the residues.

### Strict records, the comparison family and degree ten

I checked the application of v56 (5) to each squarefree \(P_k\) at its own unit and center.
The polar displacement has strip \(|\Im z|<\pi/(4h)\), and the phase determining the center includes the added real traces.
The determinant cancellation and Gaussian covariance bound give a factor one at each zero radial logarithm in v56 (16).
The two Fourier tails there are summed within orthogonal eigenspaces.
At \(y=1/(2h)\), the bound \(-\log(1-\sin t)\le2t\) for \(0\le t\le1\) gives the prefactor below three after taking square roots for \(0<\mu\le3/10\).
No dimension or unit factor enters the leakage estimate.
Taking minima and then the separate suprema gives (21) with constants six at \(\delta=\pi/4\) for all \(k\) and twelve at \(\delta=\pi/(4k)\ge\pi\sqrt\mu/4\) in the difference range.
The single-difference comparison before imposing the cutoff uses the actual \(\pi/(4k)\).
All upper estimates and sufficient implications survive restriction to the identity unit.

Under zero infimum the coefficient bounds \(2\binom rj\) in degree \(r\) at multiplicative measure at most two give attained positive minima and force their least attaining degrees to tend to infinity.
Removing zeros and factoring at that least degree gives irreducibility, and the leading and constant coefficients have absolute value one eventually.
After sign normalization, Smyth applies once the multiplicative measure is strictly below the plastic number.
This gives reciprocal inputs in \(\mathcal R\) eventually, with every exterior signature allowed.
Combining (20) with (21) would bound \((\pi/4-\mu)/2\) by \(h\log6+C_0hq=O(\mu)\) for \(J_{\mathrm F}\).
For \(J_{\mathrm D}\) division by \(\sqrt\mu\) would bound \((\pi/4-\sqrt\mu)/2\) by \((h\log12+C_0hq)/\sqrt\mu=O(\sqrt\mu)\).
Both left sides tend to \(\pi/8\).
For an individual difference the corresponding left side is \((\pi/4-k\mu)/2\) and the right side is \(O(k\mu)\), again impossible if \(k\mu\to0\).
The estimates use \(h\le\mu\) and \(hq\le2\mu\) throughout.
No attainment of an infinite supremum is needed.
For a specified \(J\), (22) requires for every \(C_0>0\) and every \(d_1\) some \(P\in\mathcal R\) of degree at least \(d_1\) with \(J(P)<e^{-C_0q(P)}\).
The positive margin must hold across all its admissible choices and may depend on the record and \(C_0\).
This does not require the measures to shrink.

For the comparison polynomials, strict maximality of the positive root follows from the increasing hyperbolic product and the exterior reverse triangle inequality.
A collision of powered conjugates would give another conjugate of that maximal modulus.
The row \((n-1,n)\) has shortest relation of sup norm \(n\), and the fixed Laurent integral of C345 v306 is strictly below \(\log\theta\) for \(\theta^3=\theta+1\), \(\theta>1\).
Thus the selected factor is eventually reciprocal by Smyth and has \(\mu<3/10\).
For even \(n\) the substitution \(-z^2\) gives C879's fixed pair \(z^2+1,z\) at exponent \(2n-1\).
The substitution halves the full square sum and preserves total logarithmic measure.
The second and absolute third moments summed over all roots are \(O(n^{-1})\) and \(O(n^{-2})\), respectively.
By additivity the sign-normalized \(R_n(-z^2)\) has a monic rational irreducible factor \(f\) with \(m(f)>0\).
This unit factor has degree \(d=O(n)\) and inherits the moment bounds from \(F_n(-z^2)\).
C855 gives \(d\sum u_i^2\ge1/10\) for its radial logarithms.
Thus \((\sum u_i^2)^2\le2m(f)\sum |u_i|^3\) gives a uniform positive lower bound for \(m(f)\le m(R_n)\).
This needs no irreducibility assumption on the composite.
The degrees diverge by bounded-degree finiteness and \(0<h\asymp(\log n)/n\).
Since \(\mu\) stays bounded away from zero and \(\sqrt{3/10}<\pi/4\), both numerators in (21) stay bounded away from zero.
Consequently both suprema are at most \(12e^{-\epsilon_2 n/\log n}\), eventually below \(e^{-C_0q}\) for each fixed \(C_0>0\) because \(q=O(n/\log^2 n)\).
The trace polynomial \(S_n\) divides \(H_n-H_{n-1}-1\), whose value at zero is \(2(-1)^{n/2}-1\).
Thus \(4\mid n\) forces splitting at \(k=1\), while for \(n\equiv2\bmod4\) the only other possibility is modulus three, where (23) gives the stated uniform decay of the imbalance.
When \(4k\mid n\) the full trace polynomial has value \(1-x\) at each added trace \(x\), with product \(H_k(1)=2\cos(k\pi/3)\).
For \(3\nmid k\) this is a unit, so the divisor also has unit resultant.
The positive floor would exclude late members from strict records under zero infimum.

For (23) the limit \(\delta\uparrow\pi/2\) is taken only in the numerical upper bound.
On \([d,d_*]\) when \(d<d_*\), the derivative of the expression under the positive part is at most \(-4\), giving the loss \(30^2/4=225\).
The relation \(tQ(t)=-S(0)\) gives the asserted inverse, and the quotient lift has degree \(2g-2\), including the constant one for \(g=1\).
Least attaining degree excludes every positive-measure factor of this lift at or below \(\mu\).
It forces neither the indicated small moduli nor an imbalance.

Of J194's three verifier routines I ran `verify_records()` under Python 3.14 with bytecode disabled and checked the coefficient reflection, trace recurrence and integer root-squaring comparisons.
The row in degree eight is above \(6/5\) and only the first of the seven degree-ten rows is below it.
The bounds compare the coefficient one-norm and the binomially scaled coefficients with the cutoff raised to the same power as the measure.
I separately checked rational irreducibility of the displayed degree-ten polynomial and the exact endpoint signs at \(1.176,1.177\).
The trace polynomial has signs \(-,+,-,+,-\) at \(-2,-7/4,-1,0,1\), accounting for four interior roots and leaving the trace of the exterior pair.
Thus \(h=\mu<41/250\).
The exponent \((\pi/2-\mu)/h\) exceeds \(17/2\) and \(7.3^4\cdot1.6>4500\), so \(d>2/15-1/20=1/12\) for every lifted unit.
The upper bound follows from \(2d^2\le1-2d\).
I also obtained \(Q(41/20)=-157819/160000\), forcing a root of the lift above \(5/4\).
The mass estimate uses only the polynomial and root data.
Strictness additionally uses the reported primitive catalogue exhaustion through degree ten, with variable signs and power substitutions preserving measure and reducible inputs reduced to a positive factor.

### Source completeness and scope of reuse

I found the direct source identifications and uses adequate.
In [Dalla Piazza and van Geemen, arXiv:0804.3769v2, §1.6, pp. 4–5](https://arxiv.org/pdf/0804.3769#page=5) the sign uses the output index.
Multiplying by \(\mathrm i^{-b_0^ta_0}\) gives (5) since the two index conventions differ by \((-1)^{b_0^ta_0}\).
[Appendix B.3.1, p. 31](https://arxiv.org/pdf/0804.3769#page=31) supplies only the projective comparison.
I checked [Regev and Stephens-Davidowitz, arXiv:1502.04796v3, p. 1](https://arxiv.org/pdf/1502.04796#page=1) and [Theorem 2.1 and its proof, pp. 3–4](https://arxiv.org/pdf/1502.04796#page=3) directly.
The width and arbitrary real shifts agree with the local argument in the Euclidean realization of (1).

The first 863 lines of v56 match R2026's digest and the first 526 lines of C917 v225 match R1940's.
The first 308 lines of v5 match R1998's Gaussian input and differ from R1584's.
I checked the present periodization, centered maximum and covariance normalization directly.
R1998 predates the Hir10 attribution and corrected C879 locator in v54.
I checked the current family argument and compared R2026's use of those passages.
I reused R1086 at the unit bound of C855 Part A, without repeating its capacity proof.
I accept the qualitative specialization with torus zeros and the strict Smyth threshold at their recorded statement and applicability scopes.
I did not re-audit the original proofs of those theorems or reproduce the external catalogue search.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0926_v57.md#origin) | Original objective, spectral question and scope of the enlarged order. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0926_v57.md#statement) | All hypotheses, original and added roots, normalization, arc minima and all conclusions under the fixed digest. |
| [Finding](#finding) | [One-coordinate theorem](../../claims/Yin_C_G0926_v57.md#three) | Metric, ratios, both bounds in (2), identities and inequality in (3), threshold and domains. |
| [Finding](#finding) | [General theorem](../../claims/Yin_C_G0926_v57.md#operators) | Matrices and vector, integral labels, kernel, periods, both tests (4)–(6) and their ranges. |
| [Finding](#finding) | [Integral transport](../../claims/Yin_C_G0926_v57.md#proof) | Phases in (7), changes of lift, companion action, exact annihilator and signed period. |
| [Finding](#finding) | [Angular bounds](../../claims/Yin_C_G0926_v57.md#frequency) | Closed arcs, Fourier normalization, compression, all frequencies and (8). |
| [Finding](#finding) | [Matrix coefficient](../../claims/Yin_C_G0926_v57.md#poisson) | Shifted lattice bijection, frequency sign, determinant, convergence and (9). |
| [Finding](#finding) | [Trace metric](../../claims/Yin_C_G0926_v57.md#metric) | Real and conjugate coordinates, both inverse roots and the general multiplier in (10). |
| [Finding](#finding) | [Common residues](../../claims/Yin_C_G0926_v57.md#gluing) | Index, compatible lifts, metrics, parity, orientation and multiplicities in (11)–(14), and input rank. |
| [Finding](#finding) | [Mass formula](../../claims/Yin_C_G0926_v57.md#duality) | Covolume, alternating and Euclidean duals, translates and both assertions of (15). |
| [Finding](#finding) | [Axial comparison](../../claims/Yin_C_G0926_v57.md#one-coordinate) | Reflections, commutation, signed factors, (16)–(18) and the maximum over all labels. |
| [Finding](#finding) | [Uniform estimates](../../claims/Yin_C_G0926_v57.md#constants) | Both moduli, bounds for the auxiliary sums, mixed translate inequalities and threshold. |
| [Finding](#finding) | [Quadratic example](../../claims/Yin_C_G0926_v57.md#example) | Completed squares, two tails, centered bound and strict positive leakage. |
| [Finding](#finding) | [Vanishing tests](../../claims/Yin_C_G0926_v57.md#splitting) | Unit resultant, short quotients, one large index, lifts and unit squares. |
| [Finding](#finding) | [Inverse on records](../../claims/Yin_C_G0926_v57.md#records) | Both suprema, full and identity twists, upper bounds, single difference, quantifiers and exact negation in (19)–(22). |
| [Finding](#finding) | [Mixed translate and quotient](../../claims/Yin_C_G0926_v57.md#quotient) | Numerical limit, derivative loss, (23), division by the trace and least degree. |
| [Finding](#finding) | [Degree ten](../../claims/Yin_C_G0926_v57.md#lehmer) | Trace, exterior root, exponential constants, all unit twists, mixed bounds, quotient and catalogue qualification. |
| [Finding](#finding) | [Comparison family](../../claims/Yin_C_G0926_v57.md#control) | All even indices in the stated ranges, power degrees, floor, uniform decay, trace divisibility and split extensions. |
| [Finding](#finding) | [Source uses](../../claims/Yin_C_G0926_v57.md#sources) | All direct attributions, including RS17 v3 Theorem 2.1, DPvG09 v2 conventions, project proofs and limits. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Unrestricted objective and participation only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and total measure in the original polynomial question. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives for all nonzero integer polynomials and the scope of the conditional implication. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 16 December 2026 UTC scope of the arithmetic observation, for context only. |
| [Finding](#finding) | [Lattice question](../../strategies/Yin_S_G0016.md#threshold) | Signed-vector lower bound on strict records, for context only. |
| [Finding](#finding) | [C926 v56 selection](../../claims/Yin_C_G0926_v56.md#decision-phase-sensitive-spectral-concentration) | Selected proof and R2026 for the exact upper bound and its hypotheses. |
| [Finding](#finding) | [C926 v56 domain](../../claims/Yin_C_G0926_v56.md#statement) | Reducible squarefree reciprocal orders, total log sum, log house and square sum. |
| [Finding](#finding) | [C926 v56 data](../../claims/Yin_C_G0926_v56.md#data) | Pairing, metric, theta series, diagonal phases, unitary conjugacy and center. |
| [Finding](#finding) | [C926 v56 estimates](../../claims/Yin_C_G0926_v56.md#estimates) | Leakage and (5) for every unit at every positive radius below pi in the small-measure range. |
| [Finding](#finding) | [C926 v56 order](../../claims/Yin_C_G0926_v56.md#proof) | Free quadratic presentation, unimodularity, integral action and interpolation. |
| [Finding](#finding) | [C926 v56 metric](../../claims/Yin_C_G0926_v56.md#metric) | Real dual norm and multiplicities in (8)–(9). |
| [Finding](#finding) | [C926 v56 transformations](../../claims/Yin_C_G0926_v56.md#generators) | Parity expansion, positive norm and forward transformation in (10)–(12). |
| [Finding](#finding) | [C926 v56 displacement](../../claims/Yin_C_G0926_v56.md#strip) | Strip of positivity, unitary multiplier and its normalization. |
| [Finding](#finding) | [C926 v56 phase](../../claims/Yin_C_G0926_v56.md#phase) | Signs of the real blocks and zero contribution of nonreal pairs. |
| [Finding](#finding) | [C926 v56 growth](../../claims/Yin_C_G0926_v56.md#norm) | Volume cancellation, covariance bound and neutral factors in (15)–(16). |
| [Finding](#finding) | [C926 v56 frequencies](../../claims/Yin_C_G0926_v56.md#spectrum) | Summation and constants leading to the leakage part of (5). |
| [Finding](#finding) | [C926 v56 labels](../../claims/Yin_C_G0926_v56.md#powers) | Conjugation by the individual Fourier and diagonal matrices. |
| [Finding](#finding) | [C926 v56 twists](../../claims/Yin_C_G0926_v56.md#twists) | Simultaneous transport under unit squares. |
| [Finding](#finding) | [C926 v56 records](../../claims/Yin_C_G0926_v56.md#inverse) | Class of minimizing polynomials, eventual reciprocal selection and distinction from the unextended tests. |
| [Finding](#finding) | [C926 v56 obstruction](../../claims/Yin_C_G0926_v56.md#control) | Degree divergence, measure range and parameter conversion on the larger class. |
| [Finding](#finding) | [C926 v5 conventions](../../claims/Yin_C_G0926_v5.md#gaussians) | Width, Euclidean span, dual and covariance normalization. |
| [Finding](#finding) | [C926 v5 periodization](../../claims/Yin_C_G0926_v5.md#duality) | Unfolding, convergence, centered maximum, log Hessian and sum and difference argument. |
| [Finding](#finding) | [C926 v5 selection](../../claims/Yin_C_G0926_v5.md#decision-optimized-gaussian-comparison) | Identification of the earlier review at its own revision. |
| [Finding](#finding) | [C589 transform](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | Gaussian Fourier integral and its scaling in the proof of (6) only. |
| [Finding](#finding) | [C589 selection](../../claims/Yin_C_G0589_v1.md#decision-complete-isolated-whole-adoption) | Identification of the reviewed argument containing the integral. |
| [Finding](#finding) | [C917 v225](../../claims/Yin_C_G0917_v225.md#criterion) | Selection of least-degree positive minimizers and eventual reciprocity, without the lift criterion. |
| [Finding](#finding) | [C917 v225 selection](../../claims/Yin_C_G0917_v225.md#decision-bounded-period-of-lifts) | Identification of the proof and R1940 for this reduction. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Scope of the deficient-rank result for comparison only. |
| [Finding](#finding) | [C910 v16 rank](../../claims/Yin_C_G0910_v16.md#observations) | Original rational affine perturbation space of dimension g. |
| [Finding](#finding) | [C904 v66 setting](../../claims/Yin_C_G0904_v66.md#statement) | Definition of the monic quotient and reciprocal lift only. |
| [Finding](#finding) | [C904 v66 division](../../claims/Yin_C_G0904_v66.md#quotient) | Trace division with discarded remainder for comparison only. |
| [Finding](#finding) | [C345 v598 family](../../claims/Yin_C_G0345_v598.md#statement) | Hyperbolic units of multiplicative measure above eight and simultaneous cyclic quotients. |
| [Finding](#finding) | [C345 v598 factor](../../claims/Yin_C_G0345_v598.md#factor) | Exterior uniqueness and reciprocal factor in the specified measure interval. |
| [Finding](#finding) | [C345 v598 periods](../../claims/Yin_C_G0345_v598.md#degree) | Degree of the chosen factor and the logarithmic range at period four times k. |
| [Finding](#finding) | [C345 v598 selection](../../claims/Yin_C_G0345_v598.md#decision-trivial-cyclic-quotients-reviewed) | Selected family proof and R562 v737. |
| [Finding](#finding) | [C926 v54 normalization](../../claims/Yin_C_G0926_v54.md#statement) | Logarithms over all embeddings and identification of r with q. |
| [Finding](#finding) | [C926 v54 second family](../../claims/Yin_C_G0926_v54.md#families) | Even indices, selected minimal polynomial and eventual parameter bounds. |
| [Finding](#finding) | [C926 v54 largest root](../../claims/Yin_C_G0926_v54.md#counterfamily) | Root scale, unique maximal modulus and preservation of all power degrees. |
| [Finding](#finding) | [C926 v54 ceiling](../../claims/Yin_C_G0926_v54.md#specialization) | Substitution row, Laurent limit and eventual strict Smyth threshold. |
| [Finding](#finding) | [C926 v54 radial estimates](../../claims/Yin_C_G0926_v54.md#quadratic) | Parity, doubled preimages, whole square sum and positive factor floor. |
| [Finding](#finding) | [C926 v54 selection](../../claims/Yin_C_G0926_v54.md#decision-angular-moments-and-orbit-markings) | Current argument, Hir10 attribution and corrected C879 locator relative to R1998. |
| [Finding](#finding) | [C345 v306 integral](../../claims/Yin_C_G0345_v306.md#limit) | Common Laurent polynomial, normalized Jensen integral and strict comparison only. |
| [Finding](#finding) | [C345 v306 selection](../../claims/Yin_C_G0345_v306.md#decision-prime-signature-obstruction-reviewed) | Selected integral argument and applicable earlier review. |
| [Finding](#finding) | [C879 fixed pair](../../claims/Yin_C_G0879_v1.md#statement) | Measure-one endpoint and rational positive factors for large exponents. |
| [Finding](#finding) | [C879 radial argument](../../claims/Yin_C_G0879_v1.md#root-moments) | Fixed annulus and cutoff of the logarithmic pole bound. |
| [Finding](#finding) | [C879 sector count](../../claims/Yin_C_G0879_v1.md#angular-count) | Multiplicity and unnormalized second and absolute third moments in (2). |
| [Finding](#finding) | [C879 factor estimate](../../claims/Yin_C_G0879_v1.md#factor-bounds) | Application to the selected rational unit factor and its uniform positive measure floor. |
| [Finding](#finding) | [C879 selection](../../claims/Yin_C_G0879_v1.md#decision-fixed-template-whole) | Adopted rational factor bound and R1104. |
| [Finding](#finding) | [C855 Part A](../../claims/Yin_C_G0855_v2.md#statement) | Actual rational degree times the full unit square sum is at least one tenth. |
| [Finding](#finding) | [C855 proof](../../claims/Yin_C_G0855_v2.md#argument) | Application of (SC14)–(SC15) at the reviewed reciprocal endpoint. |
| [Finding](#finding) | [C855 unit normalization](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | Original embedding count and both endpoints of (SC20) at R1086's scope. |
| [Finding](#finding) | [C855 selection](../../claims/Yin_C_G0855_v2.md#decision-whole-independent-review-2026-11-04) | Adoption of Part A used in C879. |
| [Finding](#finding) | [C901 v377 pair](../../claims/Yin_C_G0901_v377.md#statement) | Exact coefficient rows and qualified record identification. |
| [Finding](#finding) | [C901 v377 records](../../claims/Yin_C_G0901_v377.md#records) | Catalogue range, restoration of signs and substitutions, root counts and intervals. |
| [Finding](#finding) | [C901 v377 selection](../../claims/Yin_C_G0901_v377.md#decision-exact-quotients-on-two-consecutive-degree-records) | Selected finite record evidence only. |
| [Finding](#finding) | [C901 v163 reduction](../../claims/Yin_C_G0901_v163.md#rows) | Subplastic irreducible unit reduction only. |
| [Finding](#finding) | [J194 records](../../computations/programs/Yin_J_G0194/readme.md#records) | Through-degree-ten comparisons, rational intervals and trace signatures. |
| [Finding](#finding) | [J194 verifier](../../computations/programs/Yin_J_G0194/record_pair.py) | Execution and inspection of verify_records only for the record application. |
| [Finding](#finding) | [J188 cutoff](../../computations/programs/Yin_J_G0188/radial_cores.py) | Integer comparisons with successive powers of six fifths. |
| [Finding](#finding) | [J187 trace](../../computations/programs/Yin_J_G0187/small_cores.py) | Reconstruction from a reciprocal half-row. |
| [Finding](#finding) | [J185 reader](../../computations/programs/Yin_J_G0185/pole_catalogue.py) | Selection and reflection of the native coefficient rows. |
| [Finding](#finding) | [J144 squaring](../../computations/programs/Yin_J_G0144/pilot.py) | Even and odd coefficient formula for the Graeffe step. |
| [Finding](#finding) | [Native table](../../literature/pdf/Mos26/AllSmallMeasures_200.txt) | Header, degree-eight row at line 152 and seven degree-ten rows at lines 154–160. |
| [Finding](#finding) | [Mos26 full table](../literature/Mos26/readme.md#complete-small-cores) | Fixed source of the full May 2026 list and reported completeness through the required range. |
| [Finding](#finding) | [MRW08 classification](../literature/MRW08/Yin_U001.md#mrw08-u001) | Primitivity, degree range and reported exhaustive search below 1.3 as needed through ten. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published edition, earlier proof scope and inapplicable coefficient endpoint issue. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on printed page 169 for the records and comparison factor. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Applicability of the inspected theorem to irreducible monic units. |
| [Finding](#finding) | [Den09 inspection](../literature/Den09/Yin_U002.md#den09-u002) | Theorem 14 as a qualitative statement of Lawton's theorem. |
| [Finding](#finding) | [Den09 substitution](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Sup norm of the shortest relation and convergence including zeros. |
| [Finding](#finding) | [BGMP24 limits](../literature/BGMP24/Yin_U001.md#bgmp24-u001) | The questioned effective constant is outside the qualitative specialization used here. |
| [Finding](#finding) | [DPvG09 edition](../literature/DPvG09/readme.md#edition) | Identification of the 33-page preprint and projective convention. |
| [Finding](#finding) | [DPvG09 title](../../literature/pdf/DPvG09--arxiv-v2.pdf#page=1) | Authors and version checked in the matching online preprint. |
| [Finding](#finding) | [DPvG09 labels](../../literature/pdf/DPvG09--arxiv-v2.pdf#page=4) | Section 1.6 group coordinates. |
| [Finding](#finding) | [DPvG09 action](../../literature/pdf/DPvG09--arxiv-v2.pdf#page=5) | Output-index phase of the operator on a coordinate. |
| [Finding](#finding) | [DPvG09 comparison](../../literature/pdf/DPvG09--arxiv-v2.pdf#page=31) | Appendix B.3.1 conjugation up to a scalar only. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | RS17 arXiv:1502.04796v3 pp. 1 and 3–4 as checked online, DPvG09, MRW08 and the database and table identities. |
| [Finding](#finding) | [R2026](Yin_R_G2026_v1.md#finding) | Independent v56 evidence for the selected spectral estimate, record reduction and comparison family. |
| [Finding](#finding) | [R2026 metric](Yin_R_G2026_v1.md#arithmetic-and-euclidean-coordinates) | Integral action, trace normalization and conjugate counts. |
| [Finding](#finding) | [R2026 action](Yin_R_G2026_v1.md#the-forward-transformation-and-its-phase) | Forward Fourier order and phase of the center. |
| [Finding](#finding) | [R2026 bound](Yin_R_G2026_v1.md#strip-growth-localization-and-constants) | Uniform leakage constant and neutral multiplicities. |
| [Finding](#finding) | [R2026 labels](Yin_R_G2026_v1.md#powers-and-coordinate-tests) | Separate conjugations and unit-square transport only. |
| [Finding](#finding) | [R2026 records](Yin_R_G2026_v1.md#records-and-the-scope-of-the-obstruction) | Record selection and current v54 comparison argument. |
| [Finding](#finding) | [R2026 limits](Yin_R_G2026_v1.md#source-and-review-limits) | Digest distinctions, direct analytic attributions and external statement scope. |
| [Finding](#finding) | [R1998](Yin_R_G1998_v1.md#finding) | Independent v54 scope before locator and attribution changes. |
| [Finding](#finding) | [R1998 Gaussian check](Yin_R_G1998_v1.md#geometry-and-the-two-contours) | Direct verification of the current v5 normalization, centered maximum and covariance. |
| [Finding](#finding) | [R1998 family](Yin_R_G1998_v1.md#the-counterfamily-and-the-records) | Positive selected-factor floor, strict ceiling and record distinction. |
| [Finding](#finding) | [R1998 limits](Yin_R_G1998_v1.md#evidence-and-attribution-limits) | v5 prefix, v54 locator and attribution qualifications. |
| [Finding](#finding) | [R1940](Yin_R_G1940_v1.md#finding) | Independent v225 coverage of strict record selection only. |
| [Finding](#finding) | [R1584](Yin_R_G1584_v1.md#finding) | Earlier v5 revision and RS17 normalization for historical comparison only. |
| [Finding](#finding) | [R786](Yin_R_G0786_v1.md#primitive-model-current-independent) | Fourier integral in C589 at the recorded whole-proof scope. |
| [Finding](#finding) | [R562 v737](Yin_R_G0562_v737.md#finding) | Reciprocal factor, simultaneous period range and quotient interpretation. |
| [Finding](#finding) | [R562 v1494](Yin_R_G0562_v1494.md#finding) | Finite record and J194 coverage, root counts, irreducibility and catalogue limits. |
| [Finding](#finding) | [R562 v306](Yin_R_G0562_v306.md#prime-signature-obstruction-review) | Fixed Laurent integral and strict comparison only. |
| [Finding](#finding) | [R1104](Yin_R_G1104_v1.md#fixed-template-whole) | Whole-root estimates and rational factor floor at the fixed pair. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | Established unit case of Part A with actual embedding multiplicities and the retained capacity inputs. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Scope of the rank convention only. |
| [Finding](#finding) | [R562 v1701](Yin_R_G0562_v1701.md#finding) | Ordinary quotient convention only. |
