---
author: Yin
---

# Projected binary sine signatures for a fixed set of odd primes

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T12:57 UTC I found the full [C933 v28 lemma](../../claims/Yin_C_G0933_v28.md#statement) supported, including the dimension and signature assertions for every \(n\ge2\), the stronger one-prime assertion and eventual spanning for each fixed nonempty finite \(S\) of odd primes.
I found no blocking mathematical defect or unresolved source dependency.
The qualification about the strict class number after (8) is necessary and sufficient for this use.

Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue or proposer defense.
I received the fixed locator, digest and requested checks and verified SHA-256 **83D140174EAA596DF4A3C877C59A8C6804CDF48048F2C25F680DEAFCEBD820C7** before inspecting the claim.
The input is the 20,743-byte working revision, lines 1–323, before any assessment append.
I read the applicable rules and Task context, examined the statement, argument, relevant mathematical inputs and original passages, and formed first findings before consulting prior project verdicts.
I then compared the applicable decisions, findings and bindings with the versions in use and checked the supporting conventions.
There was no local `mathematics/erratum.md`.

### Action and projection

Reversing a representative changes each bit by one since neither endpoint occurs, so the two changes cancel.
Multiplication by \(g\) on the index gives multiplication by \([g]\) on the group ring with the specified inverse indexing.
This also gives the stated action on signatures, and \(w_{a,-a}\) supplies the constant one.

Since \(D/p>2\), exactly one of the two signs gives a representative congruent to one modulo \(D/p\) in each kernel class.
The \(p\) such residues are all units because \(n\ge2\).
They occupy separate prime components as \(p\) varies, and the product has odd order, so quotienting by the diagonal sign loses no elements of it.
The sum \(N_p\) is idempotent and acts on the corresponding factor of a coset by summing to a constant.
That constant is fixed by \(N_p\) since \(p\) is odd.
The commuting complementary idempotents give rank \(\prod_p(p-1)\) per coset, hence (1) after multiplication by \(\varphi(D)/(2\prod_p p)\).
This includes \(D=9\), where \(G_{D/3}\) is trivial and the rank is two.

### The three real-field groups

Sin80 uses all auxiliary conductors and all nonzero exponents modulo the conductor.
The paired conjugate factors are positive even when an exponent has smaller order, and the conductor-two factor is \(2\).
Thus \(C=\{\pm1\}C_0\) has only constant signatures.
The square condition defining \(C_1\) places \(u^2\) in \(C_0\) for each \(u\in C_1\).

Restriction to the exact order \(r\) repeats every element of the image with the same kernel multiplicity.
The fixed field there is \(F\cap K_r=K_{\gcd(r,D)}^+\) by the cyclotomic compositum degree formula, including even \(r\).
When \(d=\gcd(r,D)=1\), the divisor product gives \(\Phi_r(1)=1\) or a rational prime outside \(S\).
For \(d>1\), the \(q\) candidate exponents in (3) are \(b+jt\) modulo \(qt\) with \(0\le j<q\).
All are units if \(q\mid t\), while otherwise the unique multiple of \(q\) gives the omitted root \(\zeta_t^{bq^{-1}}\).
This includes \(q=2\) with \(t\) odd and \(K_{2t}=K_t\).
The resulting factors descend to the displayed \(\beta_{d,b}\), whose absolute norms in \(K_d^+\) equal \(\Phi_d(1)\).
Valuations outside \(S\) therefore force cancellation of the rational factors in a unit.
Conversely each \(\beta_{d,b}\) is an allowed positive norm, proving the description of \(C_0\).

Both directions of the geometric-sum argument apply since \(2b\) and \(c\) are units modulo \(D\).
The real ratio \(z_{D,a}/z_{D,b}\) has square in \(C\) and signature \(w_{a,b}\).
This verifies the inclusion into \(\operatorname{sgn}(C_1)\) directly for composite \(D\) as well.
The integral operator \(A\) reduces to \(P\) on signs and annihilates each proper-divisor contribution multiplicatively because some \(H_p\) fixes it.
Augmentation zero on the remaining conjugates gives the integer equality \(\sum_a m_a=0\) in (5).
Consequently the minus signs in (4) cancel and the product of ratios squares to \((u^A)^2\).
The two square roots agree up to a global sign, already accounted for in \(W\).
Reapplying \(P\) to \(P\operatorname{sgn}(C_1)\subseteq W\) gives the required inclusion into \(PW\), and the ratio construction gives the reverse inclusion.

For \(s=1\) the lifts of \(a\bmod p^i\) in the norm product are all units.
Their negatives form the disjoint set of lifts of \(-a\), so pairing the two products introduces no extra multiplicity.
Each resulting top factor has norm \(p\), forcing total exponent zero in a unit.
The same square-root calculation without \(A\) gives both \(W=\operatorname{sgn}(C_1)\) and \(C_0=C_1^2\).
For \(s\ge2\) an even exponent sum gives a conjugation-fixed root by (4), necessarily a unit since its square is a unit.
An odd sum would require a square root of \(-1\) in \(L\) if such a real root existed, whereas \(L(i)=K_{4D}\) has degree two over \(L\).
This characterizes the kernel of parity independently of the expression, and \(\Phi_D(1)=1\) makes \(\beta_{D,2}\) a unit of odd parity.
Thus \([C_0:C_1^2]\) is one for a single prime and two for several primes.

### The ordinary class number and the index

The distinct reductions of the prime-to-\(p\) roots constrain inertia in \(L\) to the \(p\)-component.
In the shifted polynomial at \(\zeta_{p^n}-1\), the constant has valuation one and every intermediate term has valuation greater than one.
The leading term must have valuation one, so \(\varphi(p^n)\) divides the ramification index.
The inertia order equals this index by the decomposition group order and the residue degree in a Galois extension of number fields.
It thus fills that component, and distinct reduction excludes ramification outside \(S\).
Restriction preserves \(H_p\) for every \(p\), proving ramification in \(F\) and excluding containment of \(F\) in any smaller divisor field.
Intersection with \(K_D\) then forces every cyclotomic modulus for \(F\) to be divisible by \(D\).

I checked the real case of Sin80, Theorem 4.1 and the corollary on p. 209.
Here \(h^+\) is the ordinary class number of the maximal real subfield, hence \(h(F)\) for \(k=F\).
The exponent for \(C_1\) is \(g''=\log_2[C_0:C_1^2]\), whereas the formula for \(C\) has exponent \([F:\mathbb Q]-1\).
The numerator fields \(K_{p^n}^+\) give the factor \(2^{1-s}\).
In Theorem 5.4 the ambient field is instead \(k=L\) and the desired lattice index is the primed one for \(k'=F\).
The direct product condition holds in \(L\), and complex conjugation has a nonidentity component at every prime.
Thus the subgroup fixing \(F\) meets every proper product of inertia groups trivially, including the empty product for \(s=1\).
The theorem counts the primes ramified in \(F\), here exactly \(s\).
The lattice index is one for \(s=1\) and \(2^{2^{s-2}-1}\) for \(s\ge2\).
Together these factors give \(c_1=0\) and \(c_s=1+(1-s)+(2^{s-2}-1)=2^{s-2}+1-s\) otherwise.
In particular the degree ratio cancels the parity factor when \(s=2\), with no residual lattice factor.

### Uniform bound and growth

For \(k=K_{\prod_{p\in S}p}\) the intersection with \(K_{p^i}\) is \(K_p\).
For odd \(p\) and \(1\le v_p(x)<\infty\), the term \(px\) has uniquely lowest valuation in \((1+x)^p-1\), giving valuation \(v_p(x)+1\).
Thus the compatible generator \(1+p\) gives the full basic tower, and coprimality of the finite degrees gives layer indices \((n_p-1)_{p\in S}\).
Fri82, Theorem (A), permits one or more distinct primes and all nonnegative indices over the fixed finite abelian base.
It bounds \(v_2(h(L))\) by \(B_S\) because \(2\notin S\).

DDK19, Theorem 8(b), applies with \(m=1\) to the full unit group.
The separate class number argument on p. 294 supplies the stronger combined control needed in (9).
The images of a rational basis of \(F\) under the embedding map form a real basis, so rational linear combinations meet every open orthant.
The kernel of the map from narrow to ordinary classes is therefore the quotient of all signs by unit signs and has order \(2^{\delta(E)}\).
The narrow Hilbert class field \(B\) of \(F\) is abelian over \(F\) and unramified at finite places.
These properties persist over \(L\), which has no real places, so \([BL:L]\) divides \(h(L)\).
The identity \(h^{\mathrm{nar}}(F)=[BL:L][B\cap L:F]\) leaves an intersection factor dividing two.
In the one-prime case conjugation lies in finite inertia, excluding \(L\) from the narrow class field.
With several primes it lies in no single finite inertia group, so \(L/F\) is unramified at finite places and lies in that class field.
Both cases give the asserted divisibility in (8).

The unqualified sentence about the strict class number on p. 294 goes beyond the cited bound.
Only its 2-primary part is controlled here.
For increasing exponent vectors with all entries positive, the ratio of real degrees is odd.
Norm preserves total positivity, and norm after extension raises a narrow class to that odd degree.
The 2-primary groups therefore inject along the tower.
Their bounded integer orders attain a maximum, which persists above any vector attaining it.
No constancy of the odd part is needed or inferred.

The elementary abelian quotient of unit signatures is an image of \(E/C_1\), so its dimension is at most \(v_2([E:C_1])\).
Equation (1) makes projection onto \(PV/PW\) well defined and surjective from \(V/\operatorname{sgn}(C_1)\).
Thus (7)–(9) bound \(\dim(PV/PW)\) by \(\delta(E)+v_2(h(F))+c_s\le 1+B_S+c_s\).

On this quotient each \(N_p\) vanishes.
The odd principal-unit product embeds modulo sign and is cyclic of order \(M\), with unique subgroup \(H_p\) of order \(p\).
Only this cyclic action needs to be diagonalized, since \(X^M-1\) is separable in characteristic two.
A nonfaithful eigencharacter would kill some \(H_p\), making \(N_p\) act as one on that line.
Every eigenvalue therefore has order \(M\), and its entire squaring orbit occurs in the characteristic polynomial over \(\mathbb F_2\).
A nonzero quotient has dimension at least \(\operatorname{ord}_M(2)\ge\log_2(M+1)\), including when \(\lvert G\rvert\) is even.
For fixed nonempty \(S\) this exceeds the constant bound for every sufficiently large \(n\).
This rules out a fixed \(S\) with failures at arbitrarily high levels, the exact negation of (2).

### Source coverage and scope for Lehmer's problem

I checked the published passages in the bindings on rendered pages, reading both Inventiones scans from their article title pages at PDF page 2 without OCR.
I accept the stated external theorems at the checked interfaces.
I inspected the interpretation of \(g''\), the lattice specialization and the class number argument, without independently auditing the complete proofs of the external theorems or their foundational inputs.
DDK19-U001 supplies the sign convention and odd prime-power comparison only.
The earlier conductor-29 reviews supply no general index or tower bound.
The projected equality gives neither a starting level uniform in \(S\) nor full spanning on the complementary summand.

The pre-assessment texts of C933 v26, C933 v11 and C910 v16 match the digests in R1872, R1855 and R1668 respectively.
Their relevant interfaces concern motivation and application limits.
The first angular factor of v26 (2) on primitive indices has the stated difference of bits, but the present proof uses no bilinear identity or inverse-image hypothesis and classifies no pairs.
For a reciprocal input of degree \(2g\), the full value \(Q_1(t_N)\) in v11 with \(D_N>g\) retains rank \(g\) on its free coefficients by the degree of \(t_N\) and the triangular trace substitution.
Neither the binary signatures nor the residue polynomial alone provide that observation.

The uniform ideal-norm estimate in v11 (6) remains open.
Its negation requires for every \(\varepsilon>0\) fixed data \(g,q,f_0\) and one admissible sequence with \(\log\mathrm N J_N<\varepsilon D_N\) eventually on the dyadic tail.
The data may depend on \(\varepsilon\), and all support, multiplicity, sign and separation conditions still apply.
A limsup below the threshold gives the tail condition, and the tail condition at half the threshold gives the converse.
Such a failure alone supplies no sequence of integer polynomials with positive total logarithmic measures tending to zero.
This review makes no Claim decision or completion finding for either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v28](../../claims/Yin_C_G0933_v28.md) | Entire working revision identified above, excluding any later decision. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v28.md#statement) | All definitions, actions and quantifiers, (1), the unprojected prime-power assertion, (2) and both dimension bounds. |
| [Finding](#finding) | [Kernels](../../claims/Yin_C_G0933_v28.md#proof) | Reduction modulo sign, independent kernels, idempotence and coset ranks. |
| [Finding](#finding) | [Real groups](../../claims/Yin_C_G0933_v28.md#circular) | Sinnott's definitions, arbitrary auxiliary conductors, exact orders, intersections, (3), positivity and unit support. |
| [Finding](#finding) | [Signature comparison](../../claims/Yin_C_G0933_v28.md#comparison) | Sine ratios, integral action, (4)–(5), both projected inclusions and both one-prime equalities. |
| [Finding](#finding) | [Index](../../claims/Yin_C_G0933_v28.md#index) | Square-root parity, inertia, conductor, field and lattice factors, (6)–(7) for all \(s\). |
| [Finding](#finding) | [Deficiency](../../claims/Yin_C_G0933_v28.md#deficiency) | All layer indices, (8)–(9), the strict class number qualification, stabilization and projected quotient bound. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0933_v28.md#growth) | Principal units, faithfulness on every eigenline, Frobenius orbits and the fixed-set limit. |
| [Finding](#finding) | [Inputs](../../claims/Yin_C_G0933_v28.md#inputs) | Source roles, project comparisons, arithmetic observation and exact limitations. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Published identities of Sin80, Fri82 and DDK19 and keys of the supporting source units. |
| [Finding](#finding) | [Sin80](../../literature/pdf/Sin80.pdf) | Published pp. 181–234, article title on PDF p. 2 and selected passages below. |
| [Finding](#finding) | [Sin80 notation](../../literature/pdf/Sin80.pdf#page=4) | Printed pp. 183–187, inertia, (1.5), real conjugation, ordinary \(h^+\) and lattice index convention. |
| [Finding](#finding) | [Sin80 norms](../../literature/pdf/Sin80.pdf#page=22) | Section 4, pp. 201–202, full generator range and intersection with the units. |
| [Finding](#finding) | [Sin80 prime powers](../../literature/pdf/Sin80.pdf#page=25) | Printed p. 204, exact prime part of the conductor in each intersection. |
| [Finding](#finding) | [Sin80 Theorem 4.1](../../literature/pdf/Sin80.pdf#page=28) | Printed pp. 207–208, real-field index for \(C\) and its distinction from the imaginary case. |
| [Finding](#finding) | [Sin80 corollary](../../literature/pdf/Sin80.pdf#page=30) | Printed p. 209, \(C_0,C_1\), square index and real-field formula for \(C_1\). |
| [Finding](#finding) | [Sin80 lattices](../../literature/pdf/Sin80.pdf#page=31) | Section 5, pp. 209–210, inertia products and the module at the radical of the conductor. |
| [Finding](#finding) | [Sin80 Theorem 5.4](../../literature/pdf/Sin80.pdf#page=43) | Printed pp. 222–225, ambient and subfield conditions, both cases for the primed index and the concluding exponent calculation. |
| [Finding](#finding) | [Fri82](../../literature/pdf/Fri82.pdf) | Published pp. 425–440, article title and theorem on PDF p. 2. |
| [Finding](#finding) | [Fri82 Theorem (A)](../../literature/pdf/Fri82.pdf#page=2) | Section I, pp. 425–426, basic towers, all multi-indices, prime outside \(S\) and dependence of the bound. |
| [Finding](#finding) | [DDK19 edition](../literature/DDK19/readme.md) | Published issue and correspondence between printed and PDF pages. |
| [Finding](#finding) | [DDK19 sign unit](../literature/DDK19/Yin_U001.md#sine-signatures) | Binary convention and odd prime-power comparison only. |
| [Finding](#finding) | [DDK19 signatures](../../literature/pdf/DDK19.pdf#page=3) | Published pp. 285–288, embeddings, deficiency and the prime-power sine formulas (2)–(3). |
| [Finding](#finding) | [DDK19 Theorem 8](../../literature/pdf/DDK19.pdf#page=10) | Section 6, p. 293, hypotheses and full-unit deficiency in part (b) at \(m=1\). |
| [Finding](#finding) | [DDK19 class numbers](../../literature/pdf/DDK19.pdf#page=11) | Printed p. 294, both ramification cases, divisibility, sign deficit and the restriction to the 2-primary part. |
| [Finding](#finding) | [Residue and ramification facts](../literature/The26b/Yin_U001.md#the26b-u001) | Tags 09EC, 09ED and 09E8, inertia kernel, residue surjectivity, local degrees and normalized valuations. |
| [Finding](#finding) | [Eisenstein convention](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1, monic coefficient condition only, with the valuation computed directly. |
| [Finding](#finding) | [Ordinary class field](../literature/Mil96/Yin_U001.md#mil96-u001) | Chapter V, §3, ordinary Hilbert class field at modulus one over totally imaginary \(L\). |
| [Finding](#finding) | [Marked real places](../literature/Mil96/Yin_U003.md#mil96-u003) | Chapter V, §§1 and 3, ray classes and degree for trivial finite part and all real places of \(F\). |
| [Finding](#finding) | [R1632](Yin_R_G1632_v1.md#finding) | Prior check of DDK19 pp. 286–288 at the signature interface only. |
| [Finding](#finding) | [R1633](Yin_R_G1633_v1.md#finding) | Earlier use of sine ratios at conductor 29 only. |
| [Finding](#finding) | [C933 v26](../../claims/Yin_C_G0933_v26.md#statement) | The premise and the first angular factor of (2) as motivation. |
| [Finding](#finding) | [Odd inverse images](../../claims/Yin_C_G0933_v26.md#extensions) | Full fibers and multiplier range as context. |
| [Finding](#finding) | [Lift argument](../../claims/Yin_C_G0933_v26.md#preimages) | Scope of the two lifted sets and retained hypothesis only. |
| [Finding](#finding) | [v26 selection](../../claims/Yin_C_G0933_v26.md#decision-four-independent-multipliers) | Selected bilinear result and R1872. |
| [Finding](#finding) | [R1872](Yin_R_G1872_v1.md#finding) | Checked text, multiplier and lift scope and distinction from the cost question. |
| [Finding](#finding) | [C933 v11](../../claims/Yin_C_G0933_v11.md#statement) | Dyadic trace degree, norms and projection convention for the application. |
| [Finding](#finding) | [Common signs](../../claims/Yin_C_G0933_v11.md#signs) | Fixed \(g,q,f_0\) and the permitted functions in the criterion. |
| [Finding](#finding) | [Admissibility](../../claims/Yin_C_G0933_v11.md#chains) | Joint conditions and the direction from a fixed polynomial to one tail. |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G0933_v11.md#criterion) | Uniform quantifiers in (6) and conditional implication (7). |
| [Finding](#finding) | [Negation](../../claims/Yin_C_G0933_v11.md#implications) | Eventual strict bounds at every threshold and absence of a reverse realization assertion. |
| [Finding](#finding) | [Full observation](../../claims/Yin_C_G0933_v11.md#scope) | Full \(Q_1(t_N)\) and the requirement \(D_N>g\). |
| [Finding](#finding) | [v11 selection](../../claims/Yin_C_G0933_v11.md#decision-compatible-ideal-towers) | Conditional result, open bound and R1855. |
| [Finding](#finding) | [R1855](Yin_R_G1855_v1.md#finding) | Checked text, field degree, full observation, sequence quantifiers and exact negation. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Original reciprocal degree and hypotheses of the observation restriction. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | All rational coordinates and free dimension \(g\). |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0910_v16.md#rank) | Triangular trace coordinates and a single full primitive orbit for the application. |
| [Finding](#finding) | [Rank selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Adopted rank formula and R1668. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Checked text and saturation of the rational observation rank. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected Task and review scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original objective and completion boundary. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Common objective only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives for unrestricted total logarithmic Mahler measure, without completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 observation requirement and scope only. |
| [Finding](#finding) | [Tower question](../../strategies/Yin_S_G0020.md#tower) | Separation of the signature problem from the arithmetic cost. |
| [Finding](#finding) | [Multiplier question](../../strategies/Yin_S_G0020.md#multipliers) | Motivation for the projected span only. |
