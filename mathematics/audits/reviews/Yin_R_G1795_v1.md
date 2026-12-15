---
author: Yin
---

# Simultaneous irreducibility and escaping input radii over a prescribed Salem number

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T05:26 UTC I found the full [statement and construction](../../claims/Yin_C_G0901_v616.md#statement), including (1)–(7) and the consequences for S19, supported at the stated scope.
I reviewed the working file before any assessment was appended and verified its SHA-256 `D58CFB1D5D9CC4D214A192E96C938EE5B86CA51D46C68001DFDA02C7772A60BD` before reading it.
I worked for Yin in a separate review context, outside all proof development, with no collaborator dialogue, author defense or role in a repair.
I received the fixed input and the review assignment, read the governing rules and Task scope, then examined the candidate, its mathematical inputs and the source passages.
I formed my first findings before reading the dependency assessments and earlier project reviews.
I then compared the selected findings and their bindings at the interfaces below.

### Construction and root counts

The symmetric Laurent recurrence gives a monic integral \(S\), and lifting a proper trace factorization would factor \(R\).
Thus \(g\ge2\) rules out \(S(0)=0\), and the distinct reciprocal pairs give the distinct compact traces required even at \(g=2\).
Every open gap admits a nonintegral rational, and clearing denominators gives \(F(0)\) a nonzero integer value.
The compact product bound is \(C=(\alpha+2)4^{g-1}\).
The leading and constant coefficients of \(V\) are \(L,-L\), so reversal in degree \(2g+1\) gives \(A_n^*=R+nzV\) and \(A_n(0)=q\).
I checked both consecutive quotients, \(P_n-D_n=zA_n\), and the exact cancellation \(2p_n-(w+2)s_n=wS\).
Multiplication by \(z^{g+1}\) and then by \(z-1\) gives (3) with the stated sign.

In the winding count of C901 v577, the real part of \(z^{-g}A_n(z)\) on the upper semicircle is \(wS(w)/2\).
At its successive zeros the imaginary parts alternate starting negative, including at zero since \(2n|F(0)|>|S(0)|\).
The half-plane between crossings fixes the change of argument at \(g\pi\) on this semicircle.
Reflection doubles it, and the pole of order \(g\) at zero gives \(2g\) interior zeros of \(A_n\), counted with multiplicity.
The sign at one locates the remaining root above one, and the nonzero integer constant precludes any further nonconstant monic integral factor with only interior roots.
The next coefficient gives \(|\theta_n-q|\le\alpha+4g-2<q/2\) since \(4^{g-1}\ge2g\) and \(q\ge n>3C\).
Thus \(\theta_n>q/2>\alpha>\tau\).
In C901 v576 the positive value \(A_n^*(\theta_n)=(\theta_n^2+1)R(\theta_n)\) makes both consecutive polynomials negative there, and \(P_n(r_Q)=r_Q A_n(r_Q)>0\) gives the strict exterior order.

The alternating signs of \(s_n(\beta_j)\) and its negative value at \(\alpha\) exhaust its degree by the \(g-1\) compact intervals and the one exterior interval.
At the compact zeros \(u_j\), the sign of \(p_n(u_j)\) is \((-1)^{g+1-j}\).
Together with the signs at \(-2,2\) these give all \(g\) compact zeros of \(p_n\), and \(p_n(\alpha)<0<p_n(u_g)\) gives the last zero.
The degree counts force simplicity and disjointness.
Lifting on both semicircles gives strict alternation, with the two simple endpoints contributed by \(Q_n\).
Both inputs are monic with opposite reciprocity signs, and \(Q_n\) has the larger exterior root.
Subtracting the reduced left side from the right gives numerator \((z^2+1)R\), nonzero at \(0,\pm1\) and coprime to \(P_n\) by the identity with \(D_n\).
At \(\pm i\) the common trace value \(p_n(0)=s_n(0)\ne0\) excludes a pole or cancellation.
This checks precisely the type IV solution set.

### The two factors and uniformity

Reducibility of either \(P_n\) or \(H_n\) would give a nonconstant monic rational factor missing its unique simple exterior root.
The coefficients of this factor are rational algebraic integers, hence integers.
Its nonzero constant term forces the product of its root moduli to be at least one, so each modulus is one.
For any root \(\zeta\) of this factor, the unit constant of the original polynomial makes \(x=\zeta+\zeta^{-1}\) an algebraic integer with all conjugates in \([-2,2]\).
The nonintegral rational \(y_j\) cannot equal \(x\), and \(p_n(-2)\ne0\) excludes \(x=-2\) in the \(P_n\) case.
For \(d=[\mathbb Q(x):\mathbb Q]\), the nonzero integers \(N((x+2)F(x))\) for \(P_n\) and \(N(F(x))\) for \(H_n\) have absolute value at least one.
The two equations would respectively force \(n^d\le(3C)^d\) and \((2n)^d\le C^d\).
Both contradict (1), without a bound on \(d\) or any root order.
The simple positive reciprocal pairs and the remaining circle roots in degrees \(2g+2,2g\) now give both Salem minima.

The residues are positive by interlacing and sum to one by the leading terms.
I checked the factors \(1-\theta_n^{-2}\), \(1+1/(w_{r_P}+1)\) and \(2\) multiplying \(q\) in (6).
For \(w\ge4\) the remainder in \(wh(w)\) is at most \(8/w^2\) and \(wh(w)\ge2/3\).
Thus inversion is uniform, and \(0<w-\alpha\le w\) gives (7) with absolute error \(O(1/w)\).
For \(\ell=q,q,2q\), the lower bound \(q/2\) first gives \(w=\ell+\alpha+O(1)\).
The error in replacing \((w-\alpha)/w\) by \(\ell/(\ell+\alpha)\) is at most \(|w-\ell-\alpha|/w\), even for unbounded \(\alpha\).
The middle correction changes by \(O(1/q)\), \(q\theta_n^{-2}\le4/q\), and each inverse root costs at most \(2/q\).
This gives (4) without any spacing or weight minimum.
Only (5) uses \(\alpha\le M\), giving the constant term \(-(2+\alpha+b)\) in \(r_Q-2r_P\) and allowing errors in \(1/q\) to be expressed in \(1/\theta_n\).

### Consequences and limits

For each prescribed output one can choose its direction first and then take \(n_i>\max(3C_i,2M_i/L_i)\).
The common upper bound on the exterior traces makes (5) uniform in this sequence.
Conversely the outputs themselves give the proposed Salem sequence if they tend to one.
Even a constant output allows all three radii to escape with both irreducibilities.
This disproves any exclusion of a Salem target based solely on the existence of such representatives.
It leaves the least possible radii unconstrained by this escape argument.

The earlier small-output bounds apply to the exterior factors of degrees \(2g+2,2g\), excluding the two endpoints from the second degree.
For fixed \(0<\mu<1\) the radius-weighted expression grows without bound on both sides, while the degrees stay fixed.
The same \(R\) retains its positive total logarithmic measure \(\log\tau\) and finite boundary norm throughout, since its circle zeros have integrable logarithmic singularities.
The exact algebraic radii determine their monic minima and hence \(2P_n-(z+1)^2H_n=(z^2+1)R\).
Multiplication by \(w\) preserves all \(g\) free trace coefficients, so this observation has full rank \(g\) at target degree \(2g\).
This yields neither divergence of the boundary norm on a fixed window nor a resolution of either alternative for the unrestricted gap.
This finding makes no Claim or Task decision.

### Source completeness and prior evidence

I checked MS12b, arXiv:1008.0731v2, against the retained original at the passages below.
Theorem 6.3 gives interlacing at \(k=1\) for the actual Pisot minimum, and the sign and trace counts establish type 2 for this index.
Equation (7.1) identifies the positive sign, and Theorem 7.3 fixes both monicity requirements and the solution convention for (7.3).
The proof constructs its own representatives without using Boyd's general existence theorem.
I checked Sha23, Theorem 7.43, for the zero-minus-pole count with no boundary zeros or poles.
I accept these source statements at their indicated scope and found no missing substantive source or unresolved mathematical premise.
I reused the earlier reviews for the contextual degree and escape results at their recorded interfaces.
The degree arguments use the complete circle lists, then transfer the energy to each irreducible exterior factor before applying its discriminant bound.
The general escape result instead uses bounded height on a hypothetical bounded-radius subsequence to obtain a short cyclotomic multiple of the output, contradicting the fixed-support gap.
Neither comparison supplies the new irreducibility or the error estimates.
The outstanding DH24b and padding questions in `mathematics/erratum.md` affect no step here.
The fixed-output observation uses only the unchanged polynomial.
This is an agent proof review with no new full audit of external proofs or proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Exact claim](../../claims/Yin_C_G0901_v616.md#statement) | All choices, threshold, degrees, root sets, (1)–(5) and both uniformity assertions. |
| [Finding](#finding) | [Origin and sources](../../claims/Yin_C_G0901_v616.md#provenance) | Roles of the earlier rays, the canonical quotient and MS12b. |
| [Finding](#finding) | [Polynomial identities](../../claims/Yin_C_G0901_v616.md#identities) | Trace integrality, compact bound, reciprocal, both quotients and exact cancellation. |
| [Finding](#finding) | [Root order](../../claims/Yin_C_G0901_v616.md#order) | Winding threshold, coefficient bound, exterior order, trace intervals, endpoints and poles. |
| [Finding](#finding) | [Simultaneous irreducibility](../../claims/Yin_C_G0901_v616.md#irreducibility) | Integral traces, all embeddings, both norm contradictions and Salem degrees. |
| [Finding](#finding) | [Three radii](../../claims/Yin_C_G0901_v616.md#radii) | Positive residues, (6)–(7), absolute remainders in (4) and bounded traces in (5). |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0901_v616.md#consequence) | Prescribed bounds, both directions of the equivalence, degree tests, fixed norm and exact recovery. |
| [Finding](#finding) | [C901 v577 setup](../../claims/Yin_C_G0901_v577.md#statement) | Fixed Salem target and interlacing nodes, without the endpoint optimization. |
| [Finding](#finding) | [Integral directions](../../claims/Yin_C_G0901_v577.md#directions) | Positive common denominator and the antisymmetric polynomial on the ray. |
| [Finding](#finding) | [Finite ray criterion](../../claims/Yin_C_G0901_v577.md#ray) | Zero crossing, winding, Pisot minimality and the coefficient estimate before the endpoint bound. |
| [Finding](#finding) | [C901 v576 setup](../../claims/Yin_C_G0901_v576.md#statement) | Positive sign, degree and consecutive pair with no power of \(z\) removed. |
| [Finding](#finding) | [Canonical pair](../../claims/Yin_C_G0901_v576.md#division) | Coprimality, possible endpoint cancellation and consecutive polynomial identities. |
| [Finding](#finding) | [Forward criterion](../../claims/Yin_C_G0901_v576.md#ordering) | Positive reciprocal value at the Pisot root, both exterior roots and strict order. |
| [Finding](#finding) | [Complete factors](../../claims/Yin_C_G0914_v4.md#core-moments) | The closed-disk factor test and the complete circle lists for either input. |
| [Finding](#finding) | [First degree bounds](../../claims/Yin_C_G0914_v4.md#degree) | Small positive output measure, exterior degree alone and the radius-weighted degree. |
| [Finding](#finding) | [Compact energy](../../claims/Yin_C_G0914_v4.md#weighted) | Retained short-interval rows and their Gram bound for the degree comparison. |
| [Finding](#finding) | [Discriminant bound](../../claims/Yin_C_G0914_v4.md#upper) | Circle product for the irreducible factor and cutoff \(2T\) in both comparisons. |
| [Finding](#finding) | [Stronger degree bound](../../claims/Yin_C_G0917_v14.md#degree) | Application to each actual exterior minimum, retaining the radius factor. |
| [Finding](#finding) | [Weighted angular estimate](../../claims/Yin_C_G0917_v14.md#energy) | Signed torsion corrections and the cutoff \(4T/3\). |
| [Finding](#finding) | [Prime count](../../claims/Yin_C_G0917_v14.md#prime) | Full-interval lower bound and deletion of short bands in the weighted estimate. |
| [Finding](#finding) | [Divisor weights](../../claims/Yin_C_G0917_v14.md#weight) | Squarefree products and the logarithmic gain used in the degree comparison. |
| [Finding](#finding) | [Necessary escape](../../claims/Yin_C_G0147_v200.md#radii) | Scope for arbitrary monic witnesses with outputs tending to one. |
| [Finding](#finding) | [Window norm](../../claims/Yin_C_G0147_v200.md#window) | Uncorrected logarithm in circle probability measure only. |
| [Finding](#finding) | [Separate nontorsion parts](../../claims/Yin_C_G0147_v200.md#removal) | Bounded pair height and the short multiple used in the earlier escape argument. |
| [Finding](#finding) | [Earlier comparisons](../../claims/Yin_C_G0914_v8.md#radii) | Near-one hypothesis and the additive estimates when the smaller radius escapes. |
| [Finding](#finding) | [Disk evaluations](../../claims/Yin_C_G0914_v8.md#outer) | Relative comparisons at the two reciprocal points, without the bounded-limit classification. |
| [Finding](#finding) | [Centered logarithms](../../claims/Yin_C_G0914_v7.md#input-tail) | Absolute comparison for the complete polynomials before the tail estimates. |
| [Finding](#finding) | [Euler errors](../../claims/Yin_C_G0917_v13.md#bands) | Specialization to zero additional measure and uniformity to \(4T/3\). |
| [Finding](#finding) | [Semicircle pairing](../../claims/Yin_C_G0901_v575.md#circle) | Complete circle counts and bounded exceptions in the degree argument. |
| [Finding](#finding) | [Signed energy](../../claims/Yin_C_G0901_v574.md#gaps) | Centered discrepancies for the difference of the two complete lists. |
| [Finding](#finding) | [Euler coefficients](../../claims/Yin_C_G0904_v176.md#integrality) | Integral constant-one reversal and the sign of the power sums. |
| [Finding](#finding) | [Short interval](../../claims/Yin_C_G0904_v176.md#operator) | Divisor matrix norm on the crossing interval. |
| [Finding](#finding) | [Exterior crossing](../../claims/Yin_C_G0904_v176.md#crossing) | Larger solution and uniform distance from integer levels. |
| [Finding](#finding) | [Circle energy](../../claims/Yin_C_G0904_v176.md#energy) | Radial limit of the angular squared sums in the signed comparison. |
| [Finding](#finding) | [General type IV order](../../claims/Yin_C_G0904_v189.md#statement) | Orientation and the intermediate Pisot root used in the earlier comparisons. |
| [Finding](#finding) | [General simplicity](../../claims/Yin_C_G0904_v189.md#poles) | Single negative residue after squaring and exclusion of a repeated Salem trace. |
| [Finding](#finding) | [General extraction](../../claims/Yin_C_G0904_v189.md#pisot) | Recovered polynomial and its unique expanding root, specialized here to \(A_n\). |
| [Finding](#finding) | [Salem convention](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Degree, reciprocal pair and compact conjugates. |
| [Finding](#finding) | [Total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading coefficient, multiplicities and integrable circle zeros. |
| [Finding](#finding) | [Pisot convention](../literature/Smy71/Yin_U001.md#smy71-pv-definitions-and-corollary-one) | Positive root and all remaining conjugates strictly inside the disk. |
| [Finding](#finding) | [Nonreciprocal bound](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Plastic lower bound in the earlier general comparison only. |
| [Finding](#finding) | [MS12b edition](../literature/MS12b/readme.md) | Version and pagination of the retained preprint. |
| [Finding](#finding) | [Boyd identity](../literature/MS12b/Yin_U001.md#ms12b-u001) | Positive sign, reciprocal convention and scope of the attribution. |
| [Finding](#finding) | [Interlacing](../literature/MS12b/Yin_U002.md#ms12b-u002) | Type 2 SS definition, consecutive quotients, monicity and type IV equation. |
| [Finding](#finding) | [MS12b p. 1](../../literature/pdf/MS12b.pdf#page=1) | Salem and Pisot definitions and reciprocity. |
| [Finding](#finding) | [MS12b pp. 5–6](../../literature/pdf/MS12b.pdf#page=5) | Sections 2.4–2.5, simplicity, alternation and which input has the largest root. |
| [Finding](#finding) | [MS12b p. 13](../../literature/pdf/MS12b.pdf#page=13) | Lemma 6.1 and (6.1) at \(k=1\). |
| [Finding](#finding) | [MS12b pp. 14–15](../../literature/pdf/MS12b.pdf#page=14) | Theorem 6.3 for every \(k\ge1\) and the case \(A_n^*(\theta_n)>0\). |
| [Finding](#finding) | [MS12b pp. 16–17](../../literature/pdf/MS12b.pdf#page=16) | Theorems 7.1 and 7.3, equations (7.1) and (7.3) and classification by witnesses. |
| [Finding](#finding) | [Argument principle convention](../literature/Sha23/Yin_U001.md#sha23-u001) | Order counting in the cited disk theorem. |
| [Finding](#finding) | [Sha23 p. 81](../../literature/pdf/Sha23.pdf#page=81) | May 2023 notes, Theorem 7.43 for \(z^{-g}A_n\) on the counterclockwise unit circle. |
| [Finding](#finding) | [Prime estimate](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one for the earlier degree bounds, with no numerical threshold. |
| [Finding](#finding) | [Fixed support](../literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2 for the entire bounded-length cyclotomic multiple in the earlier escape result. |
| [Finding](#finding) | [R562 v1898](Yin_R_G0562_v1898.md#finding) | Prior independent coverage of the integral ray, winding threshold and coefficient bounds. |
| [Finding](#finding) | [R562 v1897](Yin_R_G0562_v1897.md#finding) | Prior independent coverage of the canonical pair, cancellation and strict order. |
| [Finding](#finding) | [R1147](Yin_R_G1147_v1.md#finding) | Earlier review of complete factors, the prime test and both degree estimates. |
| [Finding](#finding) | [R1253](Yin_R_G1253_v1.md#finding) | Earlier review of weighted energy and both irreducible degrees at small measure. |
| [Finding](#finding) | [R1474](Yin_R_G1474_v1.md#finding) | Earlier coverage of the window normalization and the separate contradictions for bounded input radii. |
| [Finding](#finding) | [R1188](Yin_R_G1188_v1.md#finding) | Prior coverage of the relative comparisons and their escaping regime. |
| [Finding](#finding) | [R1176](Yin_R_G1176_v1.md#finding) | Prior coverage of the full centered log comparison independent of the radii. |
| [Finding](#finding) | [R1250](Yin_R_G1250_v1.md#finding) | Prior coverage of signed Euler coordinates and uniform proper-divisor errors. |
| [Finding](#finding) | [R562 v1893](Yin_R_G0562_v1893.md#finding) | Prior checks of pairing and endpoints after clearing the equation. |
| [Finding](#finding) | [R562 v1891](Yin_R_G0562_v1891.md#finding) | Prior coverage of the signed arc comparison. |
| [Finding](#finding) | [R562 v1869](Yin_R_G0562_v1869.md#finding) | Prior coverage of Euler integrality, short-interval estimates and angular energy. |
| [Finding](#finding) | [R562 v1896](Yin_R_G0562_v1896.md#finding) | Prior verification of simplicity and ordering in general type IV. |
| [Finding](#finding) | [R562 v1895](Yin_R_G0562_v1895.md#finding) | Separate check of pole count and Pisot extraction. |
| [Finding](#finding) | [Observation threshold](../../claims/Yin_C_G0910_v16.md#statement) | Degree \(2g\) and rational linear detection, for comparison only. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Dimension \(g\) of the reciprocal coefficient space. |
| [Finding](#finding) | [Trace basis](../../claims/Yin_C_G0910_v16.md#rank) | Integral triangular change of coordinates only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Earlier review of the rank convention and trace basis. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | The 2026-12-15 full arithmetic observation requirement only. |
| [Finding](#finding) | [S19](../../strategies/Yin_S_G0019.md#unexcluded-corridors) | Construction 3 as the question about escaping radii, without the wider window tests. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective and scope of this review. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure and both completion alternatives. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Adoption of the common question as the comparison scope. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain and limits of a Salem representation result. |
