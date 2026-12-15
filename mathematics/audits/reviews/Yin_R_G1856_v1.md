---
author: Yin
---

# Prime norms and the one-prime restriction in the dyadic tower

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T11:26 UTC I found the full [C933 v13 argument](../../claims/Yin_C_G0933_v13.md#statement) supported, including (A)–(C), the [equivalence involving (D)](../../claims/Yin_C_G0933_v13.md#tower) and the stated limitations.
I found no blocking mathematical defect or unresolved source use.
Condition (D) is equivalent to failure of the uniform estimate restricted to constant signatures over one rational prime per layer.
It would also defeat the full sufficient estimate, but its truth and the answer to Lehmer's problem remain open.

Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, proposer discussion or author defense.
I received the fixed locator, digest and requested checks and verified SHA-256 `32E693177E1D35D653590583F1D77738450F2D809A2D0D05F1059FF818937105` before inspecting the working file.
This finding covers its 25,523 bytes through line 416 before any decision append.
I read the applicable rules and Task context, examined the candidate, mathematical inputs and source passages, and formed my first findings before consulting prior project verdicts.
I then compared the relevant decisions, findings and bindings with the versions and uses below.
There was no `mathematics/erratum.md`.
This review makes no Claim or Task decision.

### Character identity and norm

The half-conductor in C917 v42 and v49 is \(N/2\).
The translated cyclotomic polynomial is Eisenstein at two, the power basis discriminant excludes odd index factors, and the distinct valuation fractions of the powers of \(1-\zeta_N\) exclude an index factor at two.
Conjugation fixes just the first summand in \(c+d\zeta_N\) over \(\mathbb Z[t_N]\).
Thus the real ring is monogenic of degree \(D=N/4\), including at eight.
In odd characteristic the primitive roots stay distinct, with one trace per inverse pair.
Both progressions fix every pair under Frobenius, giving \(D\) degree-one primes permuted simply transitively.

The opposite traces in a quadratic step give relative norm \(-u_{N/2,a}\).
The lower degree is even, so the norm to \(\mathbb Q\) stays equal to \(-1\) from conductor eight onward.
The valuation \(v_2(3^{2^j}-1)=j+2\) for \(j\ge1\) and exclusion of \(-1\bmod8\) give the generator modulo signs.
In this order the sign rows are translates of a unit in the binary cyclic group algebra because their sum of entries is odd.
Each column also runs through the whole unit orbit.
This proves the matrix assertions and the parity in (1).

A square root \(w\) of the primitive \(z\) has order \(2N\).
In the negative progression Frobenius negates both the numerator of \(d\) and \(\iota\), preserving the quotient as well as \(\ell\).
The zero set of \(d\) is \(N\mathbb Z\).
On odd indices \(c_N=S_Ns\) gives \(H(3a)/H(a)=W_s(3a)/W_s(a)\) by the triple-angle identities.
Equation (1) makes \(H/W_s\) invariant under negation and translation by \(N\), so generation by \(3\) leaves one constant.
In doubling, the lower indices have equal valuation whenever \(N\nmid2a\).
Their two factors of \(\xi_s\) cancel, \(\epsilon^{2a+N/2}=1\), and the cosine shifts supply exactly the remaining \(\xi_s\).
This verifies (2) also for negative indices and, by the zero convention, on \(N\mathbb Z\).

For distinct rows represented by \(x,y\), rescaling each column preserves its contribution to their inner product.
The line of \(x\) contributes zero and at \(cx+y\) the determinant product is \(-c\det(x,y)^2\).
The sum of \(\chi_p(-c)\) over the field vanishes, and each row has squared norm \(p\).
The determinant in the chosen coordinates is \(d(r-t)\), so the \(N\) lines are distinct.
The nonempty tensor product uses a separate factor for every prime ideal, including repeated residue characteristics, giving squared norm \(\prod_{\mathfrak q\mid I}p(\mathfrak q)=\mathrm N I\).
Compression to the common indices cannot increase its norm, and the sign conjugation in (2) preserves that norm.
The vectors with entries \(e^{-i\theta r}\) have squared norm \(N\), so the quadratic form bound applies also in the skew-symmetric case.
The absolute values of the coefficients in the sine expansion sum to at most one.
Pairing gives \(\lvert F(r-t)\rvert\) off the diagonal and zero on it even for \(h=0\).
Each nonzero residue occurs \(N\) times, and each selected odd multiplier permutes those residues.
The product at \(X=1\) gives \(N/2^{N-1}\) per multiplier, yielding precisely the geometric mean in (A).

### Zero signatures and descent

The affine differences have the stated minus sign and nonzero denominators for \(1\le r,t<N\) with \(r\ne t\).
For \(s=0\) the product of the minus-sign characters is one and the remaining exponent of \(\epsilon\) is \(-2t\).
Only for a single factor does this calculation directly give the individual clique.
Then (1) excludes the negative progression, and HP21 gives \((N-1)(N-2)\le(p-1)/2\).
At eight, the residues \(8,16\) square to two in the respective fields and \(9,17\) are the indicated squares.
The other unit has nonsquare residue by the norm.
The transposition \(S_8\) gives both singleton signatures \((1,0)^{\mathsf T}\), and \(7\sum_{a=1}^7\sin^2(\pi a/8)=28\).
The equal signatures cancel in the product.
Both primes lie in the negative progression modulo \(32\), so reversal negates each individual difference character.
Thus (3) cannot impose individual square differences in this example, and \(31<85\) concerns a singleton outside (B).

For (C), transport by \(\sigma^{-i}\) gives index \(j-i\), hence the convolution \(Av\).
Either constant signature gives \((1+T)Av=0\).
The support is nonempty and contains no pair separated by \(D/2\), since that shift generates the restriction kernel and the selected primes have distinct restrictions.
Consequently \((1+T^{D/2})A\ne0\).
A negative-progression prime would make \(v(1)=1\) and \(v\) a unit, forcing invariance of \(A\) under every shift.
Since \((1+T)^D=0\) and \((1+T)^{D/2}A\ne0\), the exponent \(\nu\) in \(A=(1+T)^\nu U\) satisfies \(\nu<D/2\).
Cancelling only the unit \(U\) gives \((1+T)^{\nu+1}v=0\), hence
\[
             (1+T^{D/2})v=(1+T)^{D/2}v=0.
\]
This is zero for the pair over the lower prime even if the original product had all bits one.
The relative norm identifies the pair's residue product with \(-u_{M,a}\) for \(M=N/2\).
Here \(\chi_p(-1)=1\), so all lower character bits vanish.
The starting prime was arbitrary and restriction is onto.
This gives zero signature at every lower prime and permits (B) at \(M\), including \(N=16\).

In (5) all powers of \(z\) and \(-1\) are squares.
Zero character gives \(f(3a)=f(a)=f(-a)\) on odd indices.
Thus \(f\) is constant there even for \(M=8\).
Factoring \(1-z^{2a}\) gives one for the character at all nonzero even indices by valuation induction, proving the clique for \(H_{M/2}=H_{N/4}\).
Conversely a clique for the entire \(H_M\) gives \(f=1\) on every nonzero index for every primitive generator.
These arguments establish the smaller conductors directly, without importing the size restriction of v9.

### Exact quantifiers and simultaneous choices

Failure means that for each positive threshold one fixed choice of data and one sequence have upper limit below the threshold.
This gives the strict eventual bound, and using half the threshold in an eventual bound proves the converse.
Passing to a tail preserves every projection required at its remaining bases and can only reduce the global prime counts.

Forward, at every sufficiently large dyadic \(N\) the window at \(2N\) includes all factors of \(J_{4N}\).
Applying (C) there gives modulus \(16N\) and clique \(H_N\).
Nonemptiness and \(D_{4N}=4D_N\) convert the cost at \(\varepsilon/4\) into \(\log p_N<\varepsilon D_N\).
Distinct \(N\) use distinct upper layers, so every occurrence consumes at least one of the globally allowed \(g\) factors above that prime.
This gives \(B=g\) on the whole tail.

Conversely choose one even \(g\ge\max(2,B)\), \(q=X^g\) and \(f_0=0\) for the witnesses at the chosen threshold.
The specified lift gives \((t_N-2)^g\) since \(C_4(0)=2\).
It is a nonzero square, so the dyadic bits vanish and the recursion remains zero.
For every \(M=2^jN\) the singleton projects to a singleton, and the inclusion \(H_N(p_M)\subseteq H_M(p_M)\) supplies zero signature at every depth.
The resulting \(J_M\) has norm \(p_M\), hence the required strict cost bound, and the total number of factors above each prime is at most \(B\le g\).

After increasing \(N_0\) so \(D_{N_0}>g\), process the dyadic \(M\ge N_0\) in increasing order.
The least dyadic base \(L\ge N_0\) with \(L\mid M\) and \(M/L\le\sqrt{\log L}\) exists since \(M\) itself qualifies.
All earlier dyadic layers between \(L\) and \(M\) restrict to \(K_L\).
At most \(B-1\) such occurrences of \(p_M\) can forbid primes there, while \(D_L>g\).
Every allowed prime lifts because the map on primitive roots \(z\mapsto z^{M/L}\) is onto by lifting odd exponents and commutes with trace restriction.
A collision at any shared eligible base \(N\) with an earlier layer \(M'\) requires the same rational prime and \(L\le N\le M'\).
It would persist on restriction to \(K_L\), contradicting the choice.
This checks cross-layer separation simultaneously at all bases, and within-layer separation is automatic.
The choices leave all projection signs and costs unchanged.

### Limits and source coverage

In the separation window no projected factors cancel and the norm is unchanged.
Outside it (A) still applies to a nontrivial projection with its own norm.
Combining \((N-1)2^{-h}\le\sqrt{\mathrm N I}\) with the stated ceiling gives the claimed base-two logarithmic inequality.
A binary vector of all ones has no changes and weight \(D_N\).
Separation at \(N/2\) eventually applies to every subproduct of \(J_N\).
A nonempty constant subproduct over one rational prime then forces \(p\ge N^2/2-3N+5\), incompatible with the hypothesis that the largest prime is \(o(N^2)\) along any unbounded subsequence.
The sine sum is at most \(N-1\), and the logarithms of the quadratic lower bounds are also \(O(\log N)\).
Their contributions divided by \(D_N\) tend to zero.

For the polynomial application, one full primitive orbit with no prefix has rank \(\min(g,\varphi(N)/2)=g\) when \(D_N>g\).
The exact \(Q_1(t_N)\) retains all rational coordinates, since the difference of two monic candidates has degree below \(g\).
It determines \(P(z)=z^gQ_1(z+z^{-1})\) at the original degree.
No reconstruction from the ideal data alone is asserted.
I used the reviewed v11 transfer only for the scope of the sufficient condition.
For fixed \(P\), (5) there bounds the upper limit by \(4m(P)\).
The transfer gives the three admissibility conditions with no guarantee of the extra one-prime and constant-signature conditions.
The proof gives no implication from failure for unrestricted towers to (D), and (D) supplies no sequence of integer polynomials.

I checked the retained GS67 construction and Theorem 2.1 on printed pp. 1002–1003.
Its order \(p+1\) and normalization \(CC^{\mathsf T}=p\,\mathrm{Id}\) agree, and v13 proves the identity locally.
I accept HP21, arXiv:1905.09134v3, Corollary 1.5 on p. 5 at statement and application depth.
I checked Theorem 1.2 on p. 3 and the specialization to \(E,-E\) in the prime field with proper divisor \((p-1)/2\) and intersection of size \(\lvert E\rvert\).
I inspected the proof pages for context without undertaking a separate source proof audit.
I reused Mil96 U002 for the square-class property in the dyadic completion and the recorded elementary field references at their stated scopes.

The mathematical prefixes of C933 v9 and v11, C910 v16 and C917 v49 match the digests in R1848, R1855, R1668 and R1573 respectively.
The 12,017-byte C917 v42 prefix matches R1571.
R1565 inspected different bytes, so I used the current field passage and the applicable coverage in R1573.
No earlier verdict is extended to the new descent or tower equivalence.
This is a mathematical review without proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v13](../../claims/Yin_C_G0933_v13.md) | Entire working revision through line 416 at the digest above. |
| [Finding](#finding) | [Fixed conductor](../../claims/Yin_C_G0933_v13.md#statement) | All hypotheses, both progressions, normalization, signatures, empty products and conclusions (A)–(C). |
| [Finding](#finding) | [Tower](../../claims/Yin_C_G0933_v13.md#tower) | Fixed data, full admissibility, restricted assertion, (D) and the strengthened singleton formulation. |
| [Finding](#finding) | [Character identity](../../claims/Yin_C_G0933_v13.md#proof) | Parity, both Frobenius actions, triple ratios, zero convention and doubling in (1)–(2). |
| [Finding](#finding) | [Orthogonality](../../claims/Yin_C_G0933_v13.md#orthogonality) | Projective rows, determinant, tensor compression, sign conjugation, exponential pairing and both bounds in (A). |
| [Finding](#finding) | [Zero signature](../../claims/Yin_C_G0933_v13.md#zero) | Distinct points, character product (3), single-prime progression, prime-field clique and (B). |
| [Finding](#finding) | [Negative progression](../../claims/Yin_C_G0933_v13.md#minus) | Both residues at eight, singleton weights, sine bound and cancellation across two fields. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0933_v13.md#descent) | Convolution, (4), involution, unit cancellation, relative norm sign, all lower primes and quadratic bound. |
| [Finding](#finding) | [Subgroups](../../claims/Yin_C_G0933_v13.md#subgroups) | Character ratio (5), even indices, conductor eight, subgroup in (C) and converse for the full group. |
| [Finding](#finding) | [Equivalence](../../claims/Yin_C_G0933_v13.md#equivalence) | Strict thresholds, rescaling, global counts, fixed even degree, every projection and simultaneous choices at every base. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0933_v13.md#scope) | Norm preservation, weight, subproducts, asymptotic limitations, full observation and the open realization question. |
| [Finding](#finding) | [C933 v9 definitions](../../claims/Yin_C_G0933_v9.md#statement) | Angle order, unit and character conventions, degree, weights and change count. |
| [Finding](#finding) | [v9 observation](../../claims/Yin_C_G0933_v9.md#transfer) | Fixed original degree and exact trace value only. |
| [Finding](#finding) | [v9 comparison](../../claims/Yin_C_G0933_v9.md#comparison) | Variable subgroup index and conductor restriction for comparison only. |
| [Finding](#finding) | [v9 field calculation](../../claims/Yin_C_G0933_v9.md#proof) | Integral basis, trace splitting, transitivity, norm (6), generator and binary sign matrix at every conductor. |
| [Finding](#finding) | [v9 fibers](../../claims/Yin_C_G0933_v9.md#fibers) | Translation orientation, restriction, norm and involution argument (10)–(11) as adapted in v13. |
| [Finding](#finding) | [v9 cliques](../../claims/Yin_C_G0933_v9.md#cliques) | Identity (12), square factors and induction, with the smaller zero-signature case checked directly. |
| [Finding](#finding) | [v9 reduction](../../claims/Yin_C_G0933_v9.md#gap) | Polynomial reduction used in the scope of v11, independent of the weight asymptotic. |
| [Finding](#finding) | [v9 selection](../../claims/Yin_C_G0933_v9.md#decision-dyadic-signatures) | Selected field and comparison arguments and R1848. |
| [Finding](#finding) | [C933 v11 setup](../../claims/Yin_C_G0933_v11.md#statement) | Parity projection, unit ideal and trace characters. |
| [Finding](#finding) | [v11 signs](../../claims/Yin_C_G0933_v11.md#signs) | Lift, powered trace with multiplicity, dyadic symbol (1), step function and recursion (2). |
| [Finding](#finding) | [v11 conditions](../../claims/Yin_C_G0933_v11.md#chains) | Global sum (3), every depth in (4), pairwise separation within and across layers, and polynomial scope of (5). |
| [Finding](#finding) | [v11 criterion](../../claims/Yin_C_G0933_v11.md#criterion) | All quantifiers of (6), restriction and the direction of (7). |
| [Finding](#finding) | [v11 unit equation](../../claims/Yin_C_G0933_v11.md#unit-equation) | Fixed-field finiteness in the earlier transfer, using R1855. |
| [Finding](#finding) | [v11 support](../../claims/Yin_C_G0933_v11.md#support) | Eventual nonemptiness for a fixed eligible polynomial in R1855. |
| [Finding](#finding) | [v11 prime budget](../../claims/Yin_C_G0933_v11.md#prime-budget) | Source of the global bound and the factor four in the reviewed polynomial application. |
| [Finding](#finding) | [v11 norms](../../claims/Yin_C_G0933_v11.md#norm) | Restriction with degree-one primes and parity at arbitrary depth. |
| [Finding](#finding) | [v11 separation](../../claims/Yin_C_G0933_v11.md#separation) | Earlier fixed-polynomial window and its dependence on the input. |
| [Finding](#finding) | [v11 dyadic calculation](../../claims/Yin_C_G0933_v11.md#dyadic) | Powered trace convention and the role of the specified lift. |
| [Finding](#finding) | [v11 reciprocity](../../claims/Yin_C_G0933_v11.md#reciprocity) | Sign orientation and common data in the reviewed polynomial application. |
| [Finding](#finding) | [v11 implications](../../claims/Yin_C_G0933_v11.md#implications) | Fixed polynomial before the limit, one-sided transfer and exact tail negation. |
| [Finding](#finding) | [v11 scope](../../claims/Yin_C_G0933_v11.md#scope) | Original arithmetic observation and limits on recovery. |
| [Finding](#finding) | [v11 selection](../../claims/Yin_C_G0933_v11.md#decision-compatible-ideal-towers) | Selected transfer and R1855, without assuming (6). |
| [Finding](#finding) | [C910 v16 setup](../../claims/Yin_C_G0910_v16.md#statement) | Original monic reciprocal degree and polynomial hypotheses. |
| [Finding](#finding) | [C910 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational rank on all free coordinates and the convention for field values. |
| [Finding](#finding) | [C910 rank](../../claims/Yin_C_G0910_v16.md#rank) | Equation (2) with one primitive orbit, no prefix, trace basis and injectivity. |
| [Finding](#finding) | [C910 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Identification of the rank calculation and R1668. |
| [Finding](#finding) | [C917 v42 setup](../../claims/Yin_C_G0917_v42.md#statement) | Half-conductor parameter and distinction from the grid-size hypothesis. |
| [Finding](#finding) | [C917 v42 field](../../claims/Yin_C_G0917_v42.md#field) | Cyclotomic degree, conjugation, integral basis, dyadic valuation and odd separability. |
| [Finding](#finding) | [C917 v42 selection](../../claims/Yin_C_G0917_v42.md#decision-relative-logarithms) | Field passage and earlier candidate review locator. |
| [Finding](#finding) | [C917 v49 setup](../../claims/Yin_C_G0917_v49.md#statement) | Half-conductor convention starting at four. |
| [Finding](#finding) | [C917 v49 field](../../claims/Yin_C_G0917_v49.md#field) | Conjugation invariants and the integral trace generator only. |
| [Finding](#finding) | [C917 v49 selection](../../claims/Yin_C_G0917_v49.md#decision-simultaneous-small-finite-divisors) | Basis argument and selection of R1573. |
| [Finding](#finding) | [GS67](../../literature/pdf/GS67.pdf#page=2) | Printed pp. 1002–1003, PDF pp. 2–3, §2 and Theorem 2.1, attribution for the projective construction and orthogonality. |
| [Finding](#finding) | [HP21 Theorem 1.2](../../literature/pdf/HP21--arxiv-v3.pdf#page=3) | Preprint v3, p. 3, prime-field sumsets, allowed zero and intersection correction. |
| [Finding](#finding) | [HP21 Corollary 1.5](../../literature/pdf/HP21--arxiv-v3.pdf#page=5) | Preprint v3, p. 5, proper divisor and difference-set inequality used for (B), with pp. 5–6 read for context. |
| [Finding](#finding) | [Mil96 U002](../literature/Mil96/Yin_U002.md#mil96-u002) | Chapter III, Theorem 4.4, square second argument at the dyadic prime. |
| [Finding](#finding) | [Mil96 edition](../literature/Mil96/readme.md) | Version 4.03 and identification of the local symbol source. |
| [Finding](#finding) | [Mil96 local symbol](../../literature/pdf/Mil96--v4.03.pdf#page=122) | Printed pp. 113–114 through U002 and R1855, without a new reading of this original. |
| [Finding](#finding) | [Sut21c U001](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Theorem 6.14, p. 9, full monogenic ring and distinct linear factors in odd characteristic. |
| [Finding](#finding) | [Sut21c norms](../../literature/pdf/Sut21c.pdf#page=4) | Propositions 6.6–6.7, p. 4, norm multiplicativity as checked in R1855. |
| [Finding](#finding) | [Sut21c residue degrees](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10, p. 5, prime norms at degree one through R1855. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 for the monic translate at two. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Degree and full cyclotomic integer ring, pp. 6–7. |
| [Finding](#finding) | [Hun74 U006](../literature/Hun74/Yin_U006.md#hun74-u006) | Chapter V, §5, prime-field Frobenius and its fixed field. |
| [Finding](#finding) | [DDK19](../../literature/pdf/DDK19.pdf#page=8) | Method attribution only through v9 and R1848, Proposition 3 and following paragraph with a different unit. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | GS67, HP21 and Mil96 identities and version conventions. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | Independent v9 field, sign, norm, translation and clique checks at their original scope. |
| [Finding](#finding) | [R1855](Yin_R_G1855_v1.md#finding) | Independent v11 transfer, tower hypotheses, source interfaces, conditional implication and limits. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent v16 trace rank and rational basis check. |
| [Finding](#finding) | [R1573](Yin_R_G1573_v1.md#finding) | Independent real basis calculation for v49 and the v42 field input down to half-conductor four. |
| [Finding](#finding) | [R1571](Yin_R_G1571_v1.md#finding) | Matching v42 prefix and scope of its dyadic field check. |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | Earlier v42 candidate digest and field source comparison only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected individual task and unrestricted scope. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and the two completion criteria. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure with content and multiplicities for all nonzero integer polynomials. |
| [Finding](#finding) | [Joint selection](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Identification of the common contract only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 allocation and full observation requirement for context. |
| [Finding](#finding) | [S20 test](../../strategies/Yin_S_G0020.md#test) | Earlier single-conductor test for comparison. |
| [Finding](#finding) | [S20 tower](../../strategies/Yin_S_G0020.md#tower) | Common sign data and simultaneous restrictions for context only. |
