---
author: Yin
---

# Exact divisibility under circular heat flow with two bounded coefficient intervals

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T15:29 UTC I found the full argument of [C917 v197](../../claims/Yin_C_G0917_v197.md#statement) mathematically supported.
The equivalence holds for each fixed finite \(t>0\), including every critical radius at which a neutral target meets a source root after rescaling.
The conclusion about the complementary factor uses both the exclusion of roots on that radius and the exact list of roots beyond it.
The rational construction, both denominator estimates and the example hold at their stated scopes.
There is one minor locator issue below.

Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue, development discussion or author defense.
I received the task context, fixed path, digest and requested checks.
Before inspection I verified SHA-256 `7F2FF563AF742128277CD1BA8F793672B29C3B6512780D7F8A7CF282E1DB74CC` for the working file of 22,071 bytes and 358 lines, before any assessment append.
I read the applicable rules and task materials, inspected the statement, proof, mathematical inputs and source evidence, and formed my first findings before consulting prior project verdicts.
I then compared the applicable decisions, reviews and bindings with the uses below and completed the source checks.
There was no local `mathematics/erratum.md`.
This finding makes no Claim or Task decision.

### Necessity and the uniform degree bound

The bound \(H\) is existential and fixed along the sequence or subsequence.
For \(M=N-d>2H\) the two ends of the padding are disjoint.
Conjugation permutes the factors of the real \(D_N\) in the denominator of the disk identity.
Each quotient factor has modulus below one in the open disk, and the factor \(z^{M-h}\) also handles \(h=0\).
Thus the two summands cannot cancel inside, and monicity, reciprocity and the constant term give the claimed unit roots.
Expanding the product and using \(\lvert\lambda_j\rvert<1\) gives both bounds in (6), without uniform separation of the zeros of \(D_N\) from the circle.

Reflection of the complete \(PD_N\) at degree \(N\) gives the other summand of \(PC_N\).
The multiplier \(q_N^{j(N-j)}\) respects reflection, proving (7).
For fixed degree the error in replacing \(e^{t_Nj^2/N}\) by one is uniformly \(O(N^{-1})\) on bounded coefficient sets since \(t_N\to t\).
At \(z=1/\beta\) the reflected term is \(O(\lvert z\rvert^N)\), and \(e^{-t_N}z\) stays in a compact subdisk.
By (6) the factor \(D_N(e^{-t_N}z)\) cannot absorb a nonzero limiting value of \(P\).
The resulting zero \(e^{-t}/\beta\) gives \(e^t\beta\) by inversion, with its precise argument.
The modulus of the derivative in the real time variable is \(\lvert(e^{-t}/\beta)P'(e^{-t}/\beta)\rvert>0\).
One exterior root therefore forces the \(O(N^{-1})\) time error, while all of them impose the root conditions.
This argument works termwise along any admissible unbounded subsequence.

### Simultaneous interpolation, including collisions

The centered expression at each fixed point of inversion is even, so squarefreeness excludes both real unit nodes.
All \(w_z\) are distinct, nonzero and strictly inside the disk, including when a source root lies at modulus \(e^{-t}\).
The inverse of such a source root has modulus \(e^t\).
Every interior target satisfies \(P(w_z)=0\) by reciprocity and (3), so all nodes left for (10) come from nonreal unit roots.
The signs in (10) make the data conjugate and give \(h_N(z)+z^N\overline{h_N(z)}=0\).
In (9) the unit data instead give zero for both terms.
Reciprocity supplies every remaining exterior zero, and simplicity of \(Q\) makes these conditions sufficient.

With \(\xi_N=N(t_N-t)\) bounded, the correction to the exponent after extracting \(e^{-tj}\) is \((tj^2-\xi_N j)/N+\xi_N j^2/N^2\).
This gives (8) in operator norm for each fixed degree.
At a zero of \(P\), expanding the two derivatives of \(PD_0\) gives exactly (11), including the coefficient \(2tw_z^2P'(w_z)\ne0\).
The reflected term at an interior node contributes \(O(N\lvert z\rvert^N)=O(N^{-1})\) after scaling.
No such smallness is used at a unit node.
The estimates allow oscillating \(\xi_N\) and phases \(z^{N/2}\).

At real nodes the prescribed value is one and the derivative is real.
For the other conjugate pairs, even a negative real value allows opposite imaginary parts of the two logarithms.
The fixed interpolation matrix including zero is invertible by the multiplicity count, and the data for \(J_N\) are uniformly bounded.
At the derivative nodes \(J_N=0\), so exponentiation gives exactly the desired derivative.
Uniform bounds for \(J_N,J_N'\) on the closed disk give both a positive lower bound \(c\) for the exponential and uniform convergence of the two Taylor approximations for value and derivative.
Correcting their errors through the same fixed matrix costs \(o(1)\) as the truncation order grows, uniformly in \(N\).
This permits a single truncation, then a single degree bound \(H\).

On corrections vanishing at zero the right inverse sets the values at (11) to zero, eliminating all dependence on \(\xi_N\) in those rows.
The remaining divisions use fixed nonzero coefficients.
Conjugation preserves this construction, so it works on the real space of compatible data.
The exact map composed with this inverse is \(I+O(N^{-1})\), hence has bounded inverse eventually.
The residual correction is \(O(N^{-1})\) in coefficients and therefore in disk norm at fixed \(H\).
It preserves the value at zero and the lower bound \(c/4\).
The constants may depend on the fixed polynomials, \(t\) and a bound for \(\lvert\xi_N\rvert\).
No assertion of uniformity as nodes merge, as \(t\) tends to zero or for variable \(P,Q\) is needed.

### Counting the complementary roots

Under the extra hypotheses, inversion gives exactly \(k\) zeros of \(P(e^{-t}z)\) in the disk and none on its boundary.
On the circle the product with \(D_N(e^{-t}z)\) has modulus at least \((1-e^{-t})^H\min_{\lvert z\rvert=1}\lvert P(e^{-t}z)\rvert>0\).
The fixed-degree estimate is uniform on that entire circle.
Rouché's strict inequality follows, giving the count \(k\) for \(h_N\) with multiplicity and a uniform boundary lower bound for every admissible sequence.
The argument derivative is bounded by the ratio of the derivative bound to this lower bound.
Thus the phase increases by \(2\pi(N-2k)\) with strictly positive derivative eventually.
A half-open turn counts exactly \(N-2k\) odd multiples of \(\pi\).
The \(2k\) distinct prescribed off-circle roots exhaust the remaining degree.
This count also applies after rational correction.

### Rational divisibility and size

Only divisibility and normalization are retained in the rational affine system.
Rational elimination works because consistency over the reals gives the same augmented rank over the rationals.
A sufficiently small change of the free coordinates preserves the disk margin.
For (4) the downward rounding error in \(q_N\) is less than \(N^{-3}\) and both arguments of the logarithm tend to one.
Thus \(t_N-t=O_t(N^{-2})\), so eventually one may use \(\lvert\xi_N\rvert\le1\).

The reflected exponents are also at most \((d+H)N\).
The common power of \(N^3\), the fixed input denominators and the \(N\)-th power of a fixed companion matrix denominator clear the system with logarithmic entry size \(O_{P,Q,t}(N\log N)\).
Its dimensions stay bounded.
On the chosen independent rows, replacing one pivot column by any free column cannot increase the absolute determinant.
Consequently each coefficient of a free variable in a solved pivot equation has modulus at most one, regardless of the constant term.
One fixed rational mesh controls the entire coefficient error and retains the lower bound \(c/8\).
All coordinates have common denominator dividing the mesh denominator times the absolute pivot determinant, also when the solution is unique with mesh denominator one.
Reflection introduces no new denominator.

### The reduced numerator and general padding

For (5) let \(b=\lfloor N^2/4\rfloor\).
After multiplication by \(DB^b\) each middle coefficient contains \(A^{j(N-j)}\), with exponent at least \(N-1\).
Division by the monic \(T\) leaves an integral remainder that vanishes by real divisibility.
Both endpoint coefficients are \(DB^b\), and \(B^b\) is invertible modulo \(A^{N-1}\) when \(A>1\).
For \(A=1\) the divisibility is automatic.
In the free rank-\(l\) quotient the entire multiplication matrix for \(D(1+z^N)\) is divisible by \(A^{N-1}\).
Its determinant is \(D^l\prod_\gamma(1+\gamma^N)\) by separability, and cannot vanish since a root with \(\gamma^N=-1\) would force a cyclotomic factor.
The upper bound \(D^l2^l\exp(Nm(T))\) uses the total logarithm.
Taking logs and dividing by \(l\) gives precisely (5), including the single \(\log 2\) loss.

For integral \(P,Q\), a monic rational irreducible factor of \(Q\) containing an exterior root is integral and has nonzero constant term.
Any common denominator of \(C_N\) clears \(PC_N\).
Even after reduction, \(A=(B-A)/(e^{s_N}-1)\ge1/(e^{s_N}-1)\).
This gives \(\log A\ge\log N-O_t(1)\) and the stated lower order for the least denominator.

For general reciprocal padding and kernel in the claim, the composition bound uses \(\lambda_j=k_j/\binom Nj\) and \(M(K)=M(C)=1\) in multiplicative notation.
The composition is real reciprocal with both endpoints one.
Kronecker's criterion gives \(m(T)>0\) since \(T\) is monic integral irreducible, noncyclotomic and \(T(0)\ne0\).
The monic quotient gives \(0<m(T)\le m(\mathcal H_s V)\le m(V)\le M\).
In v193 the partner terms and the ordered cross terms give \(-Y'\ge1+(N-1)Y\) for \(Y=\cosh m_s-1>0\) at simple times.
The discriminant is nonzero at \(q=0\), and continuity across finitely many collisions joins the comparisons and excludes restarting from zero.
Thus (4) of v193 gives the strict cutoff in v197 even at a collision.
If \(M=0\) such a factor is impossible already.
Otherwise \(s=O_M(\log N/N)\) gives \(\log A\ge\log N-\log\log N-O_M(1)\).
The term \(Nm(T)/l\) is at most \(NM\), even with varying \(T\).

The binomial valuations have at most \(\lfloor\log_p N\rfloor\) unit contributions.
Each prime power \(p^j\) in \((m,2m]\) contributes one to the central binomial valuation at \(p\), giving \(L(2m)\le4^m L(m)\).
Summing the exponents to the next power of two gives \(\log L(N)=O(N)\).
The denominator from \(D_CD_K L(N)\) then has logarithm \(o(N\log N)\), contradicting (5).
This uses the original integral input and all coefficients before convolution.
For fixed nonzero rational padding, multiplication has rank \(d/2\) on the reciprocal perturbations by cancellation.
The argument needs no recovery from an arbitrary kernel.

### The pair, sources and limitations

I expanded the two centered polynomials and obtained trace values \(3,-1,1,-3\) and \(-1,3/32,-1,3,-1\) at the respective listed points.
Exact rational substitution gave signs \(-,+\) for each pair of exterior endpoints.
Thus each trace has all its roots accounted for, with one above two and the others strictly between \(-2\) and \(2\).
Their inverse lifts are simple.
Here \(1<e^t=\alpha/\beta<\alpha\), and \(t>(\alpha-\beta)/\alpha>103/1281>0.08\).
Also \(1.281<1+1/4+1/32<e^{1/4}\), and the cost is below \(1/80\) since \(\log(5/4)<1/4\).
This leaves strict room for (4) and gives the promised zero logarithmic measure of the complement.

I checked the catalogue header and coefficient halves through degree ten.
Line 152 gives \(f(-z)\), the only row through degree nine.
Independent integer root squaring on lines 154–160 gave signs \(-,+,+,+,+,+,+\) against \(6/5\) after \(8,8,7,6,7,6,5\) steps respectively.
For coefficients \(a_i\) after \(j\) squarings, I used the lower bound \(\max_i(\lvert a_i\rvert/\binom{10}{i})\) and upper bound \(\sum_i\lvert a_i\rvert\) for the multiplicative measure, comparing both with \((6/5)^{2^j}\).
Positive-measure factors, the subplastic reciprocity threshold and restoration of signs and power substitutions give the strict records under the reported exhaustion.
I accepted that exhaustion through degree ten without repeating the authors' enumeration.
The explicit factor example does not need exhaustion.
At v197 line 321 the link to v193 points to `#proof`, which treats the general reduction.
The pair's catalogue discussion is in `#cayley`.
The direct links to C901 v377 and the full catalogue identify the intended evidence.

I verified the unchanged mathematical text of v193 against the digest in R1897 and checked the relevant proof interfaces directly.
I accepted the de Bruijn–Springer inequality and Smyth's threshold at their recorded statement scopes.
I checked the disk comparison through the homotopy proof, taking the argument principle at statement scope, and checked Milne's monic factor proposition directly.
For classical interpolation, Nat26 covers distinct nodes.
The matrix in DJS18, arXiv:1609.07295v1, Lemma 16, (4.5) and p. 22, gives the same value and derivative rows at multiplicities one and two and the cofactor formula.
This is attribution only.
The local multiplicity argument suffices, and no digit or integrality restrictions from that lemma enter here.
I found no unresolved source premise.

The interpolation in v196 is attribution only.
The example gives a witness for one record with variable padding.
The rational exclusion concerns large \(N\) under the specified denominator hypothesis.
Negating the variable-padding assertion would require one nonterminal record \(P\) of degree \(d\) with \(0<\mu=m(P)\le1/4\) for which the following exclusion holds.
For every even \(N\), every integer \(d<e\le N\), every admissible padding and kernel and every \(s\ge0\) with \(Ns\ge\mu^{1/3}\log(e/d)/20\), the output must have no monic integral divisor of degree \(e\) and positive logarithmic measure.
For the original (C) the padding in that exclusion is fixed to \((1+z)^{N-d}\).
Even that negation would leave the unrestricted Lehmer alternatives undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v197.md#statement) | Fixed real reciprocal squarefree inputs, bounded degree, all fixed positive limiting times, subsequences, exact equivalence, complementary factor and rational choices. |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0917_v197.md#cost) | General hypotheses of (5), fixed integral pair and varying inputs with bounded measures and small denominators. |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0917_v197.md#example) | The degree-eight and degree-ten polynomials, cost, logarithmic measure and both denominator orders. |
| [Finding](#finding) | [Splitting](../../claims/Yin_C_G0917_v197.md#split) | Padding, disk identity, bounds (6), reflection (7), every prescribed exterior argument and necessity of the time rate. |
| [Finding](#finding) | [Interpolation data](../../claims/Yin_C_G0917_v197.md#jets) | All interior and unit nodes, exclusion of real endpoints, expansions (8)–(11), real symmetry and critical collisions. |
| [Finding](#finding) | [Exact correction](../../claims/Yin_C_G0917_v197.md#exact) | Logarithms, value and derivative matrix, uniform Taylor approximation, degree choice, right inverse, residual and disk exclusion. |
| [Finding](#finding) | [Complement](../../claims/Yin_C_G0917_v197.md#complement) | Additional root hypotheses, strict disk comparison, uniform phase derivative, winding and exhaustion of the degree. |
| [Finding](#finding) | [Rational correction](../../claims/Yin_C_G0917_v197.md#rational) | Full divisibility system, density, rounding of time, coefficient size, maximal pivot, mesh and common denominator. |
| [Finding](#finding) | [Lower bound](../../claims/Yin_C_G0917_v197.md#lower) | Clearing both denominators, monic quotient algebra, cancellation, determinant, total logarithm, integral specialization and reduced numerator. |
| [Finding](#finding) | [General padding](../../claims/Yin_C_G0917_v197.md#convolution) | Convolution, positive factor, strict heat cutoff, variable degrees, binomial valuations, doubling and asymptotic contradiction. |
| [Finding](#finding) | [Record application](../../claims/Yin_C_G0917_v197.md#records) | Trace formulas, endpoint signs, all simple roots, scaled time, strict constants and precise catalogue use. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0917_v197.md#scope) | Attribution, use of full polynomials and the open cases. |
| [Finding](#finding) | [v193 statement](../../claims/Yin_C_G0917_v193.md#statement) | Total logarithm and nonterminal strict record convention only. |
| [Finding](#finding) | [Operators](../../claims/Yin_C_G0917_v193.md#operators) | Even ambient degree, reciprocal kernel, coefficients (2) and the all-time bound (4). |
| [Finding](#finding) | [Condition](../../claims/Yin_C_G0917_v193.md#condition) | The monic factor, degree and time conditions in (C) and the variable reciprocal padding alternative. |
| [Finding](#finding) | [Record pair](../../claims/Yin_C_G0917_v193.md#finite) | Exact coefficient vectors of the two test polynomials only. |
| [Finding](#finding) | [Degree reduction](../../claims/Yin_C_G0917_v193.md#proof) | Scope of the locator at v197 line 321 and the subplastic threshold only. |
| [Finding](#finding) | [Heat proof](../../claims/Yin_C_G0917_v193.md#heat) | Generator, paired and ordered terms, differential inequality, discriminant, continuity and persistence of zero. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0917_v193.md#transfer) | Composition bound on real inputs, endpoints, monic quotient, strict cutoff and precomposition rank. |
| [Finding](#finding) | [Pair discussion](../../claims/Yin_C_G0917_v193.md#cayley) | Opening record identification, exterior intervals and eligibility of the degree-eight input. |
| [Finding](#finding) | [Quantifiers](../../claims/Yin_C_G0917_v193.md#remaining) | Scope of each negation and limits for the unrestricted question. |
| [Finding](#finding) | [v193 decision](../../claims/Yin_C_G0917_v193.md#decision-degree-penalty-and-heat) | Selected proof and review for the preceding interfaces. |
| [Finding](#finding) | [R1897](Yin_R_G1897_v1.md#finding) | Independent coverage of those unchanged v193 interfaces, including Pri08 and the finite records. |
| [Finding](#finding) | [Measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root product, multiplicativity, coefficient bound and Kronecker qualification for irreducibles. |
| [Finding](#finding) | [Smy08 text](../../literature/pdf/Smy08.pdf#page=1) | Printed p. 322, (1)–(2) and the measure-one statement in the irreducible case. |
| [Finding](#finding) | [Kronecker](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Section 3 proof by iteration for monic integral inputs with nonzero constant term. |
| [Finding](#finding) | [Disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict boundary inequality and multiplicity convention. |
| [Finding](#finding) | [Sha23 edition](../literature/Sha23/readme.md) | Princeton notes dated 14 May 2023 and page correspondence. |
| [Finding](#finding) | [Argument principle](../../literature/pdf/Sha23.pdf#page=81) | Theorem 7.43, zero counts by order. |
| [Finding](#finding) | [Rouché](../../literature/pdf/Sha23.pdf#page=83) | Corollary 7.44 and the zero-free boundary homotopy. |
| [Finding](#finding) | [Continuity](../../literature/pdf/Sha23.pdf#page=84) | Completion of the proof by constancy of the integer count. |
| [Finding](#finding) | [Mil22 edition](../literature/Mil22/readme.md#editions) | Book pagination and distinction from the course notes. |
| [Finding](#finding) | [Publication page](../../literature/pdf/Mil22.pdf#page=4) | Kea Books, 2022. |
| [Finding](#finding) | [Gauss lemma](../../literature/pdf/Mil22.pdf#page=17) | Printed p. 7, prime cancellation in the proof of Proposition 1.13. |
| [Finding](#finding) | [Monic factors](../../literature/pdf/Mil22.pdf#page=18) | Printed p. 8, Proposition 1.14 and its proof for monic rational factors of monic integer polynomials. |
| [Finding](#finding) | [R1886](Yin_R_G1886_v1.md#finding) | Earlier Mil22 pagination and monic factor checks only, with no use of transitivity of integrality. |
| [Finding](#finding) | [Pri08](../literature/Pri08/readme.md) | Reading of printed pp. 255–256, Theorem 1.1 and original-access limits. |
| [Finding](#finding) | [L461](../../ledger/Yin_L_G0461_v1.md) | “Sources and scope”, lines 14–21, attribution, acceptance and limits of the composition estimate. |
| [Finding](#finding) | [Composition](../../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | Unsigned Szegő multiplier normalization and multiplicative inequality. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0933_v35.md#records) | Definition (9), finite minima, strict decreases and subplastic reduction only. |
| [Finding](#finding) | [Record decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of R1890 for the record reduction only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent evidence for that record convention and reduction. |
| [Finding](#finding) | [Observation setting](../../claims/Yin_C_G0910_v16.md#statement) | Original degree, reciprocal convention and limits of the rank comparison. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank on the reciprocal perturbations before convolution. |
| [Finding](#finding) | [Observation decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selection of R1668 for the rank comparison only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the observation convention and rank threshold. |
| [Finding](#finding) | [Fixed pair](../../claims/Yin_C_G0901_v377.md#statement) | The two named polynomials and qualification on catalogue coverage. |
| [Finding](#finding) | [Identification](../../claims/Yin_C_G0901_v377.md#records) | Unrestricted comparison through degree ten and the two exterior intervals. |
| [Finding](#finding) | [Pair decision](../../claims/Yin_C_G0901_v377.md#decision-exact-quotients-on-two-consecutive-degree-records) | Selection of the finite record evidence only. |
| [Finding](#finding) | [R562 v1494](Yin_R_G0562_v1494.md#finding) | Independent record comparison, coefficient checks and root counts only. |
| [Finding](#finding) | [Strict decreases](../../claims/Yin_C_G0901_v163.md#rows) | Factorization and reciprocity below the plastic number. |
| [Finding](#finding) | [Reduction decision](../../claims/Yin_C_G0901_v163.md#decision-two-point-test-on-adjacent-record-degrees) | Selection of the earlier review of strict decreases only. |
| [Finding](#finding) | [R562 v1223](Yin_R_G0562_v1223.md#finding) | Independent coverage of this strict-decrease step only. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, reciprocity below the strict threshold for the monic irreducible unit. |
| [Finding](#finding) | [Catalogue](../literature/Mos26/readme.md#complete-small-cores) | Full list dated 31 May 2026, choice of sign and reported exhaustive range. |
| [Finding](#finding) | [Native rows](../../literature/pdf/Mos26/AllSmallMeasures_200.txt) | Header, line 152 and lines 154–160, including reciprocal coefficient reconstruction. |
| [Finding](#finding) | [MRW08 scope](../literature/MRW08/Yin_U001.md#mrw08-u001) | Reported exhaustive range needed through degree ten and meaning of primitive. |
| [Finding](#finding) | [MRW08 edition](../literature/MRW08/readme.md#edition) | November 2007 author manuscript and numbering. |
| [Finding](#finding) | [Earlier searches](../../literature/pdf/MRW08--author.pdf#page=2) | Coverage below 1.3, the degree-ten polynomial and exclusion of power substitutions. |
| [Finding](#finding) | [Published minima](../../literature/pdf/MRW08--author.pdf#page=3) | Theorem 1, power substitution and the two rows of Table 1. |
| [Finding](#finding) | [Search scope](../../literature/pdf/MRW08--author.pdf#page=9) | Section 3, distinction between minima and complete lists. |
| [Finding](#finding) | [Record calculation](../../computations/programs/Yin_J_G0194/readme.md#records) | Coefficient comparison and root signatures only. |
| [Finding](#finding) | [J194](../../computations/programs/Yin_J_G0194/record_pair.py) | Record inputs, row counts, cutoff and trace checks in verify_records, without a new full program run. |
| [Finding](#finding) | [J188](../../computations/programs/Yin_J_G0188/radial_cores.py) | Integer cutoff inequalities in compare_measure. |
| [Finding](#finding) | [J187](../../computations/programs/Yin_J_G0187/small_cores.py) | Trace recurrence in trace_from_half. |
| [Finding](#finding) | [J185](../../computations/programs/Yin_J_G0185/pole_catalogue.py) | Native source selection and coefficient reflection in table_rows. |
| [Finding](#finding) | [J144](../../computations/programs/Yin_J_G0144/pilot.py) | Even and odd coefficient formula in graeffe. |
| [Finding](#finding) | [Earlier interpolation](../../claims/Yin_C_G0917_v196.md#criterion) | Attribution for one exterior pair only, without using its integral or conclusion. |
| [Finding](#finding) | [Disk identity](../../claims/Yin_C_G0345_v948.md#nodes) | Comparison with the factorization of the reversed polynomial only. |
| [Finding](#finding) | [Ordinary interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 3.3.1–3.3.2 at distinct nodes, for attribution. |
| [Finding](#finding) | [Derivative rows](../literature/DJS18/Yin_U001.md#djs18-u001) | Comparison with the matrix in the proof of Lemma 16 only. |
| [Finding](#finding) | [DJS18 edition](../../literature/pdf/DJS18--arxiv.pdf#page=1) | Preprint arXiv:1609.07295v1. |
| [Finding](#finding) | [Derivative system](../../literature/pdf/DJS18--arxiv.pdf#page=21) | Lemma 16, (4.5), evaluation rows for complex nodes with multiplicities. |
| [Finding](#finding) | [Matrix formula](../../literature/pdf/DJS18--arxiv.pdf#page=22) | Confluent Vandermonde invertibility and cofactor formula, for attribution only. |
| [Finding](#finding) | [Factorial valuation](../../ledger/Yin_L_G0462_v19.md#order-divisibility) | Prime-power count in (1) only. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Identities of the cited works and distinction of the database from its individual tables. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected research context only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Positive total logarithmic measure and scope of the alternatives only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted integer polynomials and limits of this finding. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | The 15 December 2026 full arithmetic observation requirement and higher-degree factor question only. |
