---
author: Yin
---

# Simple primitive prime ideals at all admissible large indices

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T06:53 UTC I found [C933 v2](../../claims/Yin_C_G0933_v2.md#statement) supported in full, including both uniform relative asymptotics, with Ope26u accepted at the external mathematical scope below.
For each fixed \(\kappa>0\) the limit is as \(N\to\infty\) over all nontorsion algebraic units with \(d^{1+\kappa}\le N\).
It allows arbitrary height and loss of degree under powering.
The weights refer to prime ideals of the original field \(K=\mathbb Q(\alpha)\).

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, proposer discussion or author defense.
I verified the supplied SHA-256 `DFB27DA9582B1B982DA7206130DC4B8B3C31F0571F21B7AE1837AD5F1080BC4D` before opening the working file.
This finding covers that text through line 192, before any assessment append.
I received the fixed locator, assignment and source authorization, read the current rules and Task context, then examined the statement and argument.
I first obtained the estimates below with the uniform constant in (3) singled out for verification.
I checked the source units, originals and comparison evidence before consulting earlier project findings for overlap and limitations.
I found no local erratum file.
This finding makes no Claim or Task decision.

### The external inequality

I accept the three-coordinate case of Ope26u, relative Theorem B at revision `0a7d702ba75db81ba09de7600adeefcd637588c1`, as an external mathematical input.
I checked the [source unit](../literature/Ope26u/Yin_U001.md#equal-field) at working SHA-256 `273A40FB407A29E938EF204F02D458D6818EEF7EC8E797C49192236B3CFB7E99` against the specification, solution declaration and definitions.
With \(n=2,\ b=1\), the exceptional polynomial equals one.
For each fixed \(\varepsilon,u>0\) the existential quantifier for \(C\) precedes both fields and the tuple.
Use the identity extension of the enlarged field \(E=K(\zeta_q)\).
Its ratio field has degree one over the base, every relative ramification index is one, and the cost is \(f^u(1+\log|\operatorname{disc}E|/f)\) with \(f=[E:\mathbb Q]\).
There is no absolute degree cap.
The cost is positive, so increasing \(C\) to a positive constant is harmless.

For \(x=\xi^{-1}\alpha^k\) the unit hypothesis and nontorsion ensure that \((x,-1,1-x)\) has three nonzero integral coordinates with sum zero.
They generate the unit ideal.
In the pinned Mathlib definitions the finite product of local maxima is therefore one.
The infinite product counts each place with its multiplicity, and the logarithm precedes the single division by \(f\) in the source.
The resulting height dominates the average of \(\log\max(1,|\sigma x|)\) over the embeddings.
This average is \(kh\) since all embeddings of \(K\) extend equally often and \(|\sigma\xi|=1\).
The three orders are \(0,0,v_{\mathfrak P}(1-x)\).
Unequal multiplicative valuations thus contribute precisely once at each \(\mathfrak P\mid(1-x)\), with weight \(\log N\mathfrak P/f\).
This gives (3) with the required coefficient and no exceptional twists.

The solution entry invokes HigherAbc.of_relativeJacobian with relativeJacobianBound as its argument.
I traced the immediate interfaces through the generic estimate, extraction and reduction on one side and transfer from the rational Jacobian and joint radical bounds on the other.
The two retained challenge files have the same SHA-256 `7BE493E05E8B2224EF672CB71FCB61E55343137A2ECF2F648333ECE9FE5C5EEF`.
The placeholder is in the challenge, while the solution entry gives a proof term.
The Sut26 report identifies the revision, Lean v4.34.1 and the Mathlib revision consistent with the manifest.
The judge configuration selects only this theorem and permits `propext`, `Quot.sound` and `Classical.choice`.
The judge log records acceptance by Lean paranoid, con-leche, con-ron, nanoda and the default kernel.
The standalone Comparator log records separate challenge and solution exports and successful comparison, with the placeholder warning on the challenge and local-change warnings for packages.
The report describes the solution imports as depending only on Mathlib outside the project and reports a pristine Mathlib comparison.
It distinguishes the successful per-module replay from a bundled lean4lean reader unable to read the export.
The separate Comparator rejection concerns the minimal four-term exception, which plays no role here.
I found no concrete objection to this use.
I inspected published evidence and the indicated texts only.
I did not build or run Lean, replay exports, verify the build environment independently or audit the transitive source proof.

### Uniform scale and cost of the twists

A rational algebraic unit is torsion, so Voutier's Corollary 2 applies with \(d\ge2\).
Put \(T=\varphi(N)h\) and \(\rho=\kappa/(1+\kappa)\).
Since \(d\le N^{1-\rho}\) and \(\mu=dh>2/\log^3(3d)\), both \(1/T\) and \(d/\varphi(N)\) are at most \(N^{-\rho+o(1)}\).
Indeed \(N/\varphi(N)\le2^{\omega(N)}\le\tau(N)\), and for each fixed \(t>0\) the finitely many primes with \(p^t<2\) give a constant independent of \(N\) in \(\tau(N)\ll_t N^t\).

On the circle in (5), \(1-e^{-1/s}\ge1/(2s)\) even at \(s=1\).
The divisor product has no pole there, and every contributing factor or inverse has modulus at most \(2s\).
Averaging \(\Phi_s(e^{-1/s}e^{i\theta})e^{-ij\theta}\) over the circle gives the coefficient of degree \(j\) times \(e^{-j/s}\), so extraction costs at most \(e\) for \(j\le s\).
Thus the logarithm of the coefficient length is \(O(\tau(s)\log(2s))\).
All conjugate evaluations are nonzero by nontorsion.
Averaging their logarithms gives (5) with an absolute implied constant, and summing the errors over divisors costs \(O(\tau(N)^2\log(2N))=o(T)\).

The dyadic binomial bound gives \(\log q\le4y\), hence \(q\le N^{\rho/8}\).
Cancelling the Euler factors indexed by primes of \(q\) gives (6) even when \(q\) and \(k\) share primes.
The log of the remaining product is at most \(2\log N/(y\log y)=o_\kappa(1)\).
For \(q=1\) there is one twist and no bad prime from \(q\).

With \(l=[E:K]\), the two power bases give \(dl=f\) linearly independent integral elements, including when \(K\) intersects the cyclotomic field nontrivially.
Their lattice has discriminant equal to the field discriminant times the square of its index, by change of basis.
Hadamard's inequality bounds the squared absolute determinant by the product of the squared row bounds \(f\max(1,|\sigma\alpha|)^{2(d-1)}\).
After taking logarithms and dividing by \(f\), this gives \(\log f+2(d-1)h\) as in (7).
Here \(f\le dq\le N\).

Away from \(q\), distinct \(q\)-th roots stay distinct after reduction, so a prime of \(E\) can occur for at most one twist and must then divide \(A(\alpha)\).
Above any prime of \(K\), the relative residue degrees sum to at most \(l\) by the ramification-degree formula.
This gives \(R_E(A(\alpha))\le R_K(A(\alpha))\), in the direction required in (8).
Above each rational \(p\mid q\) the same calculation over \(\mathbb Q\) bounds the normalized weight by \(\log p\) per twist.
No assumption of unramified descent or counting only one ideal per rational prime enters this argument.

### Transfer, multiplicities and the signed average

At \(u=\rho/4\) the total field cost has factor \(\varphi(q)f^u\le N^{3\rho/8}\).
Including the bad primes in (8), the error relative to \(T\) is bounded by
\[
 O_{\varepsilon,\kappa}\left(
 N^{3\rho/8}\left(\frac{1+\log N}{T}+\frac{d}{\varphi(N)}\right)
 \right)=O_{\varepsilon,\kappa}\left(N^{-5\rho/8+o(1)}\right).
\]
The second term uses the exact cancellation \(\mu/T=d/\varphi(N)\).
This handles unbounded \(\mu\) and hypothetical \(\mu\to0\) simultaneously.

Every root of order \(N\) has \(k\)-th power of order \(q\).
Since \(A\) divides the squarefree polynomial \(Z^N-1\) over \(\mathbb Q\), the remaining factor \(B\) consists of distinct cyclotomic factors with total degree \(a-\varphi(N)\).
For \(B=1\) its log norm vanishes.
In general the excess radical is at most \(L_K(B(\alpha))\), whose ratio to \(T\) is bounded above by \(a/\varphi(N)-1+o(1)=o_\kappa(1)\).
This bound allows coincidences between the prime divisors of the factors.
The uniform lower limit for the prescribed radical divided by \(T\) is therefore at least \(1/(1+\varepsilon)\) for every fixed \(\varepsilon>0\).
Only after this limit does \(\varepsilon\) decrease to zero.
The upper bound \(R_K\le L_K\) and (5) squeeze both ratios to one.

For a positive integer order \(v\) the contribution \(2-v\) is at most the indicator of \(v=1\).
The principal ideal norm formula therefore gives the lower bound \(2R_K-L_K\) for the normalized weight of simple divisors of \(\Phi_N(\alpha)\).
The primes over divisors of \(N\) cost at most \(\log N=o(T)\).
In every other residue characteristic the factorization of \(Z^N-1\) is separable, so its factors are disjoint and the divisor factorizations identify order \(N\) exactly.
At such an ideal dividing \(\Phi_N(\alpha)\) the other factors are units, giving equality of the two relevant valuations.
Conversely order \(N\) forces the characteristic to be prime to \(N\).
This verifies both bounds for \(S_N\), including ramified ideals, and proves (1).

Multiplying all root differences in either order gives the absolute norm identity because \(Q\) and \(\Phi_N\) are monic.
The left side of (2) is exactly \(dL_K(\Phi_N(\alpha))/\varphi(N)\), so its ratio to \(\mu\) is the already controlled ratio to \(T\).
The complete polynomial and its ideal data are available throughout, beyond the compressed observations in C910 v16.
The conclusion controls the signed average only.
The proof gives no bound on the separate logarithmic parts or the largest underlying rational prime and no such estimate at \(N\) comparable to \(d\).
Neither Lehmer alternative follows.
Failure of a proposed additional obstruction would concern that mechanism alone.

### Attribution and prior coverage

I found the source identifications and applicability sufficient at the scopes below.
PM26 supplies the divisor and twist method for real Lehmer pairs with a bounded initial degree and rational target value.
The varying-field lattice and quotient estimates are checked in the present argument.
PM26b counts primitive weight with multiplicities and retains the \(d^5\) term in (2.5) for \(N\ge2^{d+1}\).
Its fixed-degree and growing-degree comparisons have the stated ranges.
I used neither preprint as proof of the external theorem or the new asymptotics.
I accepted the classical inputs at statement and applicability depth without a new audit of their underlying proofs.
R1809, R1810 and R1811 compare numerical hypotheses or conditional deductions at their own scopes.
In particular R1811 concerns C933 v1 and supplies no acceptance of (3) for v2.
I used no earlier verdict to establish the present claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v2.md#statement) | All definitions, ideal weights, uniformity over units, relative limits (1)–(2) and exclusions. |
| [Finding](#finding) | [Inputs](../../claims/Yin_C_G0933_v2.md#inputs) | Specialization (3), source use, adaptations and comparisons. |
| [Finding](#finding) | [Size](../../claims/Yin_C_G0933_v2.md#size) | Estimates (4)–(5), coefficients and aggregate divisor errors. |
| [Finding](#finding) | [Twists](../../claims/Yin_C_G0933_v2.md#twists) | Estimates (6)–(8), tower basis, discriminant, height, contacts and descent. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0933_v2.md#transfer) | Uniform field cost, quotient and order of limits for the prescribed factor. |
| [Finding](#finding) | [Simple divisors](../../claims/Yin_C_G0933_v2.md#simple) | Valuations, exact order, bad primes and norm identity through (2). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v2.md#limits) | Power height, signed cancellation and remaining Lehmer question. |
| [Finding](#finding) | [Ope26u-U001](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Relative Theorem B restricted to the equal-field unit triple and its evidentiary scope. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | \(n=2,\ b=1\), polynomial one, arbitrary positive rates, uniform constant and zero relative charge. |
| [Finding](#finding) | [Normalization](../literature/Ope26u/Yin_U001.md#normalization) | Projective height, unit triples and one normalized weight per ideal. |
| [Finding](#finding) | [Evidence](../literature/Ope26u/Yin_U001.md#evidence) | External acceptance, immediate proof interfaces, comparison evidence and limits. |
| [Finding](#finding) | [Other formulations](../literature/Ope26u/Yin_U001.md#comparisons) | Distinction between the selected revision and the cited preprint comparisons only. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Revision and separate challenge and theorem locators. |
| [Finding](#finding) | [Specification](../../literature/pdf/Ope26u/SharpHigherABC-statement.lean) | Lines 9–64, definitions and target including the challenge placeholder. |
| [Finding](#finding) | [Solution](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 3–25, module imports, declaration and proof term. |
| [Finding](#finding) | [Height inequality](../../literature/pdf/Ope26u/HigherAbc-HeightInequality.lean) | Lines 11–30, ratio field and quantifier order. |
| [Finding](#finding) | [Field terms](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, cost and relative charge. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, logarithm and absolute degree. |
| [Finding](#finding) | [Projective radical](../../literature/pdf/Ope26u/ProjectiveRadical.lean) | Lines 12–22, degree normalization and unequal valuation test. |
| [Finding](#finding) | [Implication](../../literature/pdf/Ope26u/HigherAbc-JacobianBound.lean) | Lines 18–30, immediate generic bound and reduction interface. |
| [Finding](#finding) | [Relative bound](../../literature/pdf/Ope26u/RelativeJacobian.lean) | Lines 10–12, transfer and joint radical input. |
| [Finding](#finding) | [Transfer formulation](../../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean) | Lines 8–33, relative versus absolute degrees and rates. |
| [Finding](#finding) | [Toolchain](../../literature/pdf/Ope26u/lean-toolchain) | Declared Lean version only. |
| [Finding](#finding) | [Manifest](../../literature/pdf/Ope26u/lake-manifest.json) | Lines 4–13, Mathlib pin. |
| [Finding](#finding) | [The26c](../literature/The26c/readme.md#edition) | Mathlib revision d13f23b723b8a846827a245b89c10fc7d3f11612. |
| [Finding](#finding) | [Basic](../../literature/pdf/The26c/Basic.lean) | Lines 231–240 and 271–274, nonzero tuple product and logarithm. |
| [Finding](#finding) | [NumberField](../../literature/pdf/The26c/NumberField.lean) | Lines 50–65, 126–132, 150–159 and 197–209, infinite weights and finite product for integral tuples. |
| [Finding](#finding) | [Sut26](../literature/Sut26/readme.md#edition) | Dated MIT report and associated resources. |
| [Finding](#finding) | [Report](../../literature/pdf/Sut26/index.html#SharpHigherABC) | Revision, common checks, theorem, reported comparisons and reader limitation on 12 December 2026 at 21:39 UTC. |
| [Finding](#finding) | [Checked specification](../../literature/pdf/Sut26/SharpHigherABC.lean) | Hash comparison against the retained challenge. |
| [Finding](#finding) | [Configuration](../../literature/pdf/Sut26/SharpHigherABC.comparator.json) | Module pair, single theorem, permitted axioms and external kernels. |
| [Finding](#finding) | [Judge](../../literature/pdf/Sut26/SharpHigherABC.judge.log) | Lines 1–17 and 39–41, reported kernel acceptances and exit status. |
| [Finding](#finding) | [Standalone Comparator](../../literature/pdf/Sut26/SharpHigherABC.comparator-v4.34.0.log) | Lines 1–46 and 68–69, warnings, separate exports, reported acceptance and exit status. |
| [Finding](#finding) | [Smy08-U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, absolute height, embeddings and field extension. |
| [Finding](#finding) | [Smy08](../../literature/pdf/Smy08.pdf#page=1) | Equations (2)–(5), pp. 322–323, author version. |
| [Finding](#finding) | [Vou96-U001](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the minimum possible scale in (4). |
| [Finding](#finding) | [Vou96 edition](../literature/Vou96/readme.md#edition) | Author version and page correspondence. |
| [Finding](#finding) | [Vou96](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Author version pp. 1, 3–4, normalization, hypotheses and strict bound. |
| [Finding](#finding) | [Bel17-U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Monicity, degree, integrality, divisor factorization and irreducibility. |
| [Finding](#finding) | [Bel17 source notes](../literature/Bel17/readme.md) | Identification of the later retained author edition. |
| [Finding](#finding) | [Bel17](../../literature/pdf/Bel17--author-2017.pdf#page=3) | Lemma 1 on p. 3 and Theorem 7 with the irreducibility statement on pp. 6–7. |
| [Finding](#finding) | [Sut21c](../../literature/pdf/Sut21c.pdf#page=4) | Lecture 6, pp. 4–5, Propositions 6.6–6.7, Theorem 6.10 and Corollary 6.11 for both norm calculations. |
| [Finding](#finding) | [Sut21c source notes](../literature/Sut21c/readme.md) | Lecture identification and pagination. |
| [Finding](#finding) | [Sut21c-U001](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Prior coverage concerns Theorem 6.14, so I checked the earlier norm statements directly. |
| [Finding](#finding) | [Mah64 source notes](../literature/Mah64/readme.md) | Identification of the 2019 facsimile. |
| [Finding](#finding) | [Mah64, Lemma 1](../../literature/pdf/Mah64--reprint.pdf#page=2) | Determinant inequality and Vandermonde application on pp. 257–258. |
| [Finding](#finding) | [Mah64, Theorem 1](../../literature/pdf/Mah64--reprint.pdf#page=6) | Polynomial bound on p. 261 as attribution for the method in (7). |
| [Finding](#finding) | [PM26](../../literature/pdf/PM26.pdf#page=14) | Hexagon 2612.02055v1, Lemma 3.1 and Propositions 3.3–3.4, pp. 14–17, method and scope only. |
| [Finding](#finding) | [PM26 edition](../literature/PM26/readme.md#edition) | Preprint identification and pagination. |
| [Finding](#finding) | [PM26b edition](../literature/PM26b/readme.md#edition) | Preprint identification and comparison locators. |
| [Finding](#finding) | [PM26b, Theorem 1.2](../../literature/pdf/PM26b.pdf#page=4) | Hexagon 2612.01833v1, fixed-degree scope and weight convention (1.2) on p. 2. |
| [Finding](#finding) | [PM26b, Lemma 2.3](../../literature/pdf/PM26b.pdf#page=9) | Pages 9–10, (2.5), multiplicity and degree dependence. |
| [Finding](#finding) | [PM26b, Theorem A.1](../../literature/pdf/PM26b.pdf#page=51) | Growth condition on the degree on p. 51, comparison only. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Identities and editions of the cited external inputs and comparisons. |
| [Finding](#finding) | [R1809](Yin_R_G1809_v1.md#finding) | Scope of the conditional height comparison and reported attribution only. |
| [Finding](#finding) | [R1810](Yin_R_G1810_v1.md#finding) | Prior numerical comparison of the triple conventions only. |
| [Finding](#finding) | [R1811](Yin_R_G1811_v1.md#finding) | C933 v1, unit-triple normalization and conditional scope only. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Scope of the reciprocal observation test for comparison only. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_G0910_v16.md#observations) | Rank on reciprocal perturbations. |
| [Finding](#finding) | [Filters](../../claims/Yin_C_G0910_v16.md#filters) | Limitation to functions of the specified observations. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Reviewed scope of the observation limitation only. |
| [Finding](#finding) | [Task selection](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected individual Task and unrestricted objective. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total measure and the two completion criteria, for scope only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All integer polynomials and the distinction from Task completion. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Full arithmetic observations under the 15 December 2026 allocation, for context only. |
