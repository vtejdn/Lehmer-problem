---
author: Yin
---

# Primitive weight at large local degree from decomposition orbits

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T07:20 UTC I found the full [C933 v5 statement](../../claims/Yin_C_G0933_v5.md#statement) supported.
The finite bound (1) holds for every \(N\ge2\), with ramification and all multiplicities included.
The estimate for \(S_w\) is independent of higher \(abc\).
The asymptotic for the total primitive weight uses the separately reviewed C933 v2 at its accepted external scope.

Sheng Yin is the human record author.
I was a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, proposer discussion or author defense.
Before inspecting v5 I verified its working SHA-256 as `799A3BD190A53F0F73CEE3B7889869CCDC867C76DB255E068A5FC578791A900A`.
This finding covers that text through line 238, before any decision append.
The assignment identified R1812 as possible dependency evidence.
I read the applicable rules and Task scope, the fixed argument, the relevant mathematical inputs including the v2 proof, and the original PM26b and Sut21c passages.
I formed my first findings before reading the v2 assessment, R1812, the external verification account and other project findings.
I found no local `mathematics/erratum.md`.
I made no Claim or Task decision.

### Conjugates and valuation weights

Write \(e=e_{\mathfrak p}\), \(f=f_{\mathfrak p}\), and \(A=A_{\mathfrak P}\) at a prime of the normal closure above \(\mathfrak p\).
The integer valuation multiplies by the relative ramification index and the log norm by the relative residue degree.
The products of these two relative indices sum to \([L:K]=D/d\) over all \(\mathfrak P\mid\mathfrak p\).
Thus the sum of \(A\log\mathrm N\mathfrak P/D\) is exactly \(a_{\mathfrak p}\log\mathrm N\mathfrak p/d\), as required in (3).

Both \(L/\mathbb Q\) and \(L/K\) are Galois.
In either case, two distinct orbits above one prime would give, by the Chinese remainder theorem, an algebraic integer in \(L\) with residues zero throughout one orbit and one throughout the other.
All its conjugates over the base have the same respective residues, so its relative norm would have both residues at the same base prime.
Transitivity and the degree formula therefore give decomposition group orders equal to the respective products of ramification index and residue degree.
The stabilizer of \(\alpha\) in \(D_{\mathfrak P}\) is \(D_{\mathfrak P}\cap\operatorname{Gal}(L/K)\), the decomposition group over \(K\).
Multiplicativity in the tower gives the orbit size \(ef\) as the quotient of the two orders, even if \(K/\mathbb Q\) is nonnormal.

Equal positive conjugate heights force the absolute exponents in a nontrivial multiplicative dependence modulo torsion to coincide.
This gives precisely a torsion quotient or product, either of which conversely yields dependence.
A torsion quotient of distinct conjugates would merge their powers and lower the degree.
Two distinct conjugates whose products with \(\alpha\) are torsion would have torsion quotient, and \(\alpha^2\) is nontorsion.
Hence \(w=1\) or \(2\), and at most \(w\) elements of each orbit are dependent with \(\alpha\).
Only independence of each remaining conjugate with \(\alpha\) is needed.

### The full lift and the sum

The residue field inclusion preserves the order \(N\), so \(N\mid p^f-1\).
Every decomposition element acts on the larger residue field by some \(p^j\)-power, including the identity action of inertia.
For its image \(\beta\) take \(s\equiv p^j\bmod N\) as in v5.
Then \(s^f\equiv1\bmod N\), so \(t_s\mid f\le d\).
Both \(\beta^N\) and \((\alpha^s)^N\) are one modulo \(\mathfrak P^A\), the former because the automorphism preserves \(\mathfrak P\).
Their bases agree modulo \(\mathfrak P\), and the difference-of-powers cofactor reduces to the nonzero \(N(\overline\alpha^s)^{N-1}\).
This gives the entire exponent \(A\) in (6) without residue generation or an unramified hypothesis.

The box in (4) has more than \(N\) points, so a difference of two distinct pairs with the same residue of \(i+sj\) gives one choice for each \(s\) at all primes.
Since both bases are units, even with signed exponents the product is integral and satisfies \(\alpha^{u_s}\beta^{v_s}\equiv\alpha^{u_s+sv_s}\equiv1\bmod\mathfrak P^A\).
Independence gives \(z_{\beta,s}\ne0\).
The normalized valuation sum in (5) equals the finite part of the height of \(1/z_{\beta,s}\), and the height inequalities bound it by \(2\lceil\sqrt N\rceil h+\log 2\).
For \(ef>w\), distinct conjugates give distinct pairs even if the residues coincide.
Each chosen pair contributes at least \(A/t_s\ge A/f\), so the weighted contribution at \(\mathfrak P\) is at least
\[
 \frac{ef-w}{f}A=e\left(1-\frac{w}{ef}\right)A\ge\frac{A}{w+1}.
\]
The remaining terms are nonnegative and each fixed pair has finite prime support.
Summing with (3) gives \(W_N(S_w)/(w+1)\) on the lower side.
For the upper bound, apply (5) to the full prime sum for each fixed pair.
The coefficients \(1/t_s\) sum over all pairs to \((d-w)B_N(d)\).
This proves (7) and (1), including \(S_2\subseteq S_w\) and \(w+1\le3\).
If \(d=w\) the tail is empty since \(ef\le d\).
At \(N=2\) the single class has order one and the same lift applies.

### Uniformity and the total weight

Put \(T=\varphi(N)h\) and \(X=B_N(d)d(\sqrt N+1/h)/\varphi(N)\).
Since \(\lceil\sqrt N\rceil\le2\sqrt N\), (1) gives \(W_N(S_w)/T\ll X\) with an absolute constant.
The identity class and \(\varphi(N)\le N\) give \(X\ge d/\sqrt N\).
Thus \(X\to0\) implies \(N\ge d^2\) eventually, precisely sufficient for v2 with separation exponent one.
At an ideal of order \(N\), every proper divisor factor \(\Phi_j(\alpha)\) divides the local unit \(\alpha^j-1\).
Consequently \(v_{\mathfrak p}(\Phi_N(\alpha))=a_{\mathfrak p}\), and
\[
 S_N(\alpha)\le W_N(\mathcal P_N)\le L_K(\Phi_N(\alpha)).
\]
Both ends divided by \(T\) tend uniformly to one by v2 (1).
Subtracting the tail gives \(W_N(\mathcal P_N\setminus S_w)\sim T\).

The SHA-256 digests I computed for lines 1–192 of v2 and the Ope26u source unit match the two digests in [R1812](Yin_R_G1812_v1.md#finding).
The [v2 decision](../../claims/Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) selects that finding.
I checked the mathematical use of relative Theorem B for the unit triples in the twist field.
With that field as its own base, the relative degree is one, the relative ramification charge vanishes, and the exceptional polynomial for triples is one.
The three coordinates generate the unit ideal, the height dominates \(kh\), and the radical counts each prime of \(1-\xi^{-1}\alpha^k\) once with the single absolute degree normalization.
The constant is uniform in the field for fixed positive rates.
At \(\rho=1/2\) the factor in the summed error is at most \(N^{3/16}\), while \(1/T\) and \(d/\varphi(N)\) are at most \(N^{-1/2+o(1)}\).
The latter controls the term proportional to \(dh\) even at unbounded height.
The excess cyclotomic degree is \(o(\varphi(N))\), the divisor errors are \(N^{o(1)}\), and the limit precedes the decrease of the fixed positive error parameter.
The simple-weight lower bound \(2R_K-L_K-\log N\) therefore has the same main term.
I reuse R1812 for the separate acceptance of v2 and its external input.
I undertook no Lean code review, kernel replay or certification and no new audit of the full external proof.

For each exact order \(t\mid\varphi(N)\) with \(t\le d\), the number of elements is bounded by the number killed by \(t\).
Each odd prime power \(\ell^a\parallel N\) contributes \(\gcd(t,\varphi(\ell^a))\) solutions by cyclicity.
For \(2^a\) the group is cyclic through \(a=2\), and thereafter the product \(\gcd(t,2)\gcd(t,2^{a-2})\) costs at most twice the corresponding gcd with \(\varphi(2^a)\).
Thus the Chinese remainder theorem gives at most twice the product of the gcds.
Division by \(t\) leaves at most \(2t^{\omega(N)-1}\) per order, giving (9) including \(\varphi(2)=1\).
The divisor estimate uses a finite constant for each fixed exponent loss, uniformly in its argument.
For \(\omega(N)\le r\), use \(\varphi(N)\ge2^{-r}N\) and Voutier's \(1/h<d\log^3(3d)/2\), valid since a nontorsion unit has degree at least two.
When \(N\ge d^{2r+\kappa}\), the two terms in \(X\) are bounded up to \(N^{o(1)}\) by
\[
 \frac{d^r}{\sqrt N}\le N^{-\kappa/(4r+2\kappa)},\qquad
 \frac{d^{r+1}}{N}\le N^{-(r-1+\kappa)/(2r+\kappa)}.
\]
Both vanish uniformly for fixed \(r,\kappa\).
For prime powers \(B_N(d)\le2\tau(\varphi(N))\), so \(X\le N^{o(1)}(d/\sqrt N+d^2/N)\) in the asserted range \(N\ge d^{2+\kappa}\).
The exponent of the prime may vary without restriction.

### Source completeness and scope

I found the source identifications and applicability sufficient.
I inspected the cited pages of Pineda Montoya's 57-page Hexagon 2612.01833v1 directly.
The weight and height conventions agree, including integer valuations and the division by the field degree.
Lemma 3.1 allows ramification, whereas Lemma A.6 iterates one lift in an unramified setting.
The argument above checks the extension to all decomposition elements at every prime.
The group calculation at the start of the proof of Lemma A.5 holds for each \(t\) without the degree restriction of its subsequent estimate.
Neither the fixed-degree cutoff nor the growing-degree theorem supplies (1).
I checked the ideal norm formulas directly in Sut21c and used the cited standard results at statement and applicability depth, without a full audit of their underlying proofs.

The argument uses the entire conjugate set, which determines the monic minimal polynomial, and the actual prime ideals of the full ring of integers.
The deficient-rank restriction in C910 v16 concerns observations determined by a rational affine map of rank below \(d/2\) in the reciprocal setting.
No such compression is assumed here.
The bound may lose force for growing \(\omega(N)\), and \(d/\sqrt N\) need not be small under a merely superlinear index condition.
The exact negation of (2) would be an admissible family with \(N\to\infty\), \(X\to0\) and a positive limsup of \(W_N(S_w)/T\) or of \(\lvert W_N(\mathcal P_N)/T-1\rvert\).
Failure of the sufficient size condition alone gives no such family.
The estimate leaves room for the full main term at local degrees at most \(w\).
Neither a failure of a proposed obstruction there nor this concentration establishes arbitrarily small positive total log Mahler measures.
The uniform positive gap also remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v5 statement](../../claims/Yin_C_G0933_v5.md#statement) | All hypotheses, weights, exceptional count, (1)–(2) and both uniform specializations. |
| [Finding](#finding) | [Inputs](../../claims/Yin_C_G0933_v5.md#inputs) | Attribution, comparisons, separation of the finite estimate from the v2 dependency. |
| [Finding](#finding) | [Orbits](../../claims/Yin_C_G0933_v5.md#orbits) | All extensions in (3), decomposition stabilizers, local degree and dependence. |
| [Finding](#finding) | [Relations](../../claims/Yin_C_G0933_v5.md#relations) | Fixed signed relation, nonvanishing, height and full lift in (4)–(6). |
| [Finding](#finding) | [Sum](../../claims/Yin_C_G0933_v5.md#sum) | Pair counts, reciprocal orders, ramification, (7) and summation for (1). |
| [Finding](#finding) | [Scale](../../claims/Yin_C_G0933_v5.md#scale) | Absolute constant in (8), eventual range of v2, valuation equality and squeeze in (2). |
| [Finding](#finding) | [Count](../../claims/Yin_C_G0933_v5.md#count) | All orders in (9), dyadic factor, divisor loss, height floor and both exponents. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v5.md#limits) | Arithmetic observations, remaining low degrees and limits for unrestricted indices and G0001. |
| [Finding](#finding) | [C933 v2](../../claims/Yin_C_G0933_v2.md#statement) | Uniform (1) for the two endpoints at separation exponent one, with arbitrary height. |
| [Finding](#finding) | [v2 inputs](../../claims/Yin_C_G0933_v2.md#inputs) | Equal-field unit specialization (3) and external scope. |
| [Finding](#finding) | [v2 estimates](../../claims/Yin_C_G0933_v2.md#size) | Lower scale, divisor estimate in (4) and coefficient bound (5). |
| [Finding](#finding) | [v2 twists](../../claims/Yin_C_G0933_v2.md#twists) | Small-prime product, degree, determinant, distinct contacts and descent in (6)–(8). |
| [Finding](#finding) | [v2 transfer](../../claims/Yin_C_G0933_v2.md#transfer) | Uniform relative error, complementary factors and order of limits. |
| [Finding](#finding) | [v2 simple ideals](../../claims/Yin_C_G0933_v2.md#simple) | Simple weight, exact order, bad primes and norm upper bound. |
| [Finding](#finding) | [v2 limits](../../claims/Yin_C_G0933_v2.md#limits) | Range of (1) only, with no bound at comparable degree. |
| [Finding](#finding) | [v2 decision](../../claims/Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) | Selection of the unchanged proof and R1812. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Independent v2 proof coverage and external acceptance of the equal-field theorem at the matched digests. |
| [Finding](#finding) | [R1813](Yin_R_G1813_v1.md#finding) | Later use of the same v2 input and identification of its selected review only. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383, relative Theorem B at revision 0a7d702ba75db81ba09de7600adeefcd637588c1. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Triple, identity extension, uniform constant and absence of an exceptional locus. |
| [Finding](#finding) | [Normalization](../literature/Ope26u/Yin_U001.md#normalization) | Height and prime ideal radical for a unit triple. |
| [Finding](#finding) | [External evidence](../literature/Ope26u/Yin_U001.md#evidence) | Recorded external acceptance and limits, without a new code inspection. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height, embeddings and total logarithmic measure. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2, strict bound for every degree at least two. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Degree, integrality and divisor factorization of cyclotomic polynomials. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | Tags 09E8, 09EC and 09ED for localizations of rings of integers, including ramification. |
| [Finding](#finding) | [Sut21c edition](../literature/Sut21c/readme.md) | MIT Lecture 6, 27 September 2021, identification and pagination. |
| [Finding](#finding) | [Sut21c title](../../literature/pdf/Sut21c.pdf#page=1) | Lecture number, date and subject of the retained copy. |
| [Finding](#finding) | [Sut21c principal ideals](../../literature/pdf/Sut21c.pdf#page=4) | Propositions 6.6–6.7, field norm of a generator and multiplicativity. |
| [Finding](#finding) | [Sut21c prime ideals](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and Corollary 6.11, relative residue degree and extended ideals. |
| [Finding](#finding) | [PM26b edition](../literature/PM26b/readme.md#edition) | Hexagon 2612.01833v1 and page correspondence. |
| [Finding](#finding) | [PM26b Title and author](../../literature/pdf/PM26b.pdf#page=1) | Title, author, date and appendix identification. |
| [Finding](#finding) | [PM26b Primitive weight](../../literature/pdf/PM26b.pdf#page=2) | Equations (1.1)–(1.2), exact order, norm, integer valuation and multiplicity. |
| [Finding](#finding) | [PM26b Theorem 1.2](../../literature/pdf/PM26b.pdf#page=4) | Fixed degree and distinction between norm and characteristic cutoffs, comparison only. |
| [Finding](#finding) | [PM26b Lemma 2.1](../../literature/pdf/PM26b.pdf#page=8) | Pages 8–9, normalized positive valuations, inversion, powers and height inequalities. |
| [Finding](#finding) | [PM26b Lemma 2.3](../../literature/pdf/PM26b.pdf#page=9) | Pages 9–10, valuation of the cyclotomic factor at a primitive ideal and scope of the comparison in v2. |
| [Finding](#finding) | [PM26b Lemma 2.4](../../literature/pdf/PM26b.pdf#page=10) | Extension of valuations in (2.7) and lifting equal residues with the full exponent. |
| [Finding](#finding) | [PM26b Frobenius and short relations](../../literature/pdf/PM26b.pdf#page=12) | Pages 12–14, Lemmas 3.1–3.2 and Proposition 3.3, shared relations and simultaneous valuation sum. |
| [Finding](#finding) | [PM26b Lemma 3.2](../../literature/pdf/PM26b.pdf#page=13) | Prime-power groups, congruence count, signed exponents and grouping by pairs. |
| [Finding](#finding) | [PM26b Torsion and descent](../../literature/pdf/PM26b.pdf#page=14) | Pages 14–15, Lemma 3.4 and Proposition 3.5 as motivation only. |
| [Finding](#finding) | [PM26b Theorem A.1](../../literature/pdf/PM26b.pdf#page=51) | Growing-degree restriction and both cutoff statements for comparison. |
| [Finding](#finding) | [PM26b Lemma A.3](../../literature/pdf/PM26b.pdf#page=52) | Contraction to an intermediate field as a comparison with the full sum in (3). |
| [Finding](#finding) | [PM26b Lemma A.5](../../literature/pdf/PM26b.pdf#page=53) | Pages 53–54, distinction between the restricted residue estimate and the group calculation. |
| [Finding](#finding) | [PM26b Fixed-order count and Lemma A.6](../../literature/pdf/PM26b.pdf#page=54) | First paragraph of the proof of A.5 and iterated lift for a chosen automorphism in A.6. |
| [Finding](#finding) | [PM26b Lemma A.8](../../literature/pdf/PM26b.pdf#page=55) | Pages 55–56, three conjugates and the two-variable alternative as method comparisons. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | PM26b and Sut21c identification and registration of the source keys used here. |
| [Finding](#finding) | [C345 v264](../../claims/Yin_C_G0345_v264.md#labels) | Torsion pairs and the dependence test when torsion-quotient classes are singletons. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | Prior coverage of the label count and independence only. |
| [Finding](#finding) | [C933 v4](../../claims/Yin_C_G0933_v4.md#statement) | Earlier height and degree assumptions for context only. |
| [Finding](#finding) | [Earlier local degrees](../../claims/Yin_C_G0933_v4.md#application) | Residue degrees comparable to the degree as motivation, with no reliance on the four-term proof. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Comparison with the degree-preserving reciprocal setting. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_G0910_v16.md#observations) | Rank on the rational reciprocal perturbation space. |
| [Finding](#finding) | [Filters](../../claims/Yin_C_G0910_v16.md#filters) | Subsequent quantities determined by the same data. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Reviewed scope of the deficient-rank comparison. |
| [Finding](#finding) | [Task selection](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active individual Task for scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted total log measure and both completion alternatives. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full polynomial domain and the distinction from a mechanism test. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 requirement to retain the original arithmetic data. |
