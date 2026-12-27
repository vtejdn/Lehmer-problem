---
author: Yin
---

# Returns between powers with torsion phases and bounded lists of translates

## Finding

I found no mathematical gap in (1)–(6) for normalized arclength at the stated input scope.
I read the final lower bound \(qh_0\gg\log\log d\) in the preceding setting of shrinking strict records.
For a general degree one return with \(e=1\), (2) gives \(qh_0\gg\min\{\log\log d_j,\log D\}\).
The comparison with the original degree uses power preservation.

I completed this intermediate review at 2026-12-27T19:07 UTC for Sheng Yin (Yin) as a delegated Codex reviewer in a fresh isolated context.
I had no role in developing or repairing the proof.
I checked the entire working [C345 v1006](../../claims/Yin_C_G0345_v1006.md#statement) at SHA-256 `E0198DC4BEEC8FF33B46B16C309AF7F16347A51A0977204CA90E18352A7FD279`.
I formed my first findings from the candidate and the relevant mathematical bodies with assessment histories withheld.
I then compared the selected input decisions, source evidence and fixed findings with the uses below.
I received no development discussion, prior verdict on this candidate or author defense.
This review makes no adoption or Task decision.

### Heights and powers

I use \(d\nu=d\theta/(2\pi)\) throughout, as in the linked measure and joint height formulas.
The total logarithmic measure includes the leading coefficient.
The absolute height multiplies by \(i\) under the \(i\)th power, so \(m(P_i)=d_i i h_0\) even if some conjugates coalesce.
For every \(i\), base extension gives \(d_i\ge[\mathcal A(\alpha^i):\mathcal A]\ge D\).

In the compression of C944 v6 write \(l=[\mathcal A(\alpha):\mathcal A]/D\), \(z=\alpha^l\) and \(e_0=[\mathbb Q(\alpha)\cap\mathcal A:\mathbb Q]\).
For a minimizing power the relative automorphisms multiply \(\alpha\) by a cyclic group of order \(l\), so \(z\) generates the minimizing field over \(\mathcal A\).
The ordinary degree of \(\alpha\) over \(\mathbb Q(z)\) is at most \(l\) by its power equation and at least \(l\) by base extension.
Thus \(d=e_0lD\) and \(\mu=e_0D h(z)\).
Minimality keeps the degree of every positive power of \(z\) over \(\mathcal A\) equal to \(D\).
The abelian height estimate gives \(\mu\gg e_0\psi(D)\) with the positive function of C944 v6, forcing \(D\to\infty\) and \(e_0\ll(\log D)^4\).

The minimum defining \(\lambda_*\) exists since the nonzero terms of \(P_1\) give an admissible list.
A bound \(L\) on the length gives at most \(\lfloor L\rfloor\) terms and projective height at most \(\log L\).
All finite maxima are at most one and every root of unity has modulus one at every place.
The coefficient ratios belong to \(\mathcal A\) even when their degrees over \(\mathbb Q\) grow.
C944 v6 (1) therefore contradicts bounded length along any shrinking subsequence.
The alternative C944 v3 (A) uses the phase field of a minimal vanishing sublist, which still has at least two terms.
For its degree \(r\), the function \(r\psi(r)\) is continuous and positive on \([1,\infty)\) and tends to infinity.
The conditional inputs there are supplied by v1 (5) at primitive width and v2 for the squarefree divisor on the covers, since bounded parent height is \(o(\log N_4)\).

### The image and the cost of one selected copy

Eventually the extreme coefficients of \(P_1\) have absolute value one since they are nonzero integers bounded by \(\exp\mu<2\).
Smyth's strict threshold gives conjugacy to the inverse, which passes to every power with no fixed point.
Thus all \(P_i\) are monic irreducible unit minima with constant term one.
A zero of \(V\) at \(x=\alpha^q\) would leave the nonzero value \(U(x)^{d_j}\) in the full pullback.
Removing scalar content preserves the zeros, so \(R(x)=\beta^j\) for an actual conjugate \(\beta\) of \(\alpha\).
Consequently \(e=[\mathbb Q(x):\mathbb Q(\beta^j)]\) is a positive integer.

The label argument in v1005 applies to the original orbit uniformly in both powers.
The class products have measure \(\mu\), so their degree tends to infinity by bounded-degree finiteness.
If the image label differed, its block would still have at least five letters after omitting the original label if necessary.
The preimage of the alternating group on those letters in the original label stabilizer still surjects onto that perfect group after taking successive commutators.
The action on the original pair of classes is solvable by the class swap, cyclotomic action and translations.
A sufficiently deep derived subgroup therefore fixes \(\alpha\) and can move the different label, which would move \(\beta^j\) despite rationality of \(R\).
This gives (4) with unrestricted phase order.

Cross multiplication and \(V(x)\ne0\) give \(A_1(x)=R(x)A_2(x)\) also at a common zero of the new entries.
In (5) the exponents within each collected row stay distinct and the residues \(0,\epsilon j\) are different modulo \(q\), even for negative shifts or a common divisor of \(j,q\).
The resulting relation has length \(\ell(A_1)+\ell(A_2)\), with the phase on the second row.
C147 v203 bounds each length and enlarging its absolute constant absorbs the factor two in their sum.
Taking two logarithms proves the first inequality of (1), so \(\mathcal H(R)\to\infty\) uniformly with no bound on \(q\).

The primitive pullback is nonzero and \(T/P_q\) is integral.
Additivity charges exactly one copy \(d_q qh_0\) to the selected factor and leaves all other multiplicities in \(d_j b\).
For v1003 the source degree is \(d_j\), \(Y=jh_0\), \(M=b+e qh_0\), and \(1\le B=1+M+Y\le1+b+2e qh_0\).
When \(B>a\log\log d_j\), the left side in both cost bounds already exceeds \(a\log\log d_j\).
At or below the threshold \(\mathcal H(R)\ll B\), so either height lower bound transfers to the corresponding second line.
The degree threshold is uniform since \(d_j\ge D\).
Both arguments of the minimum in (1) diverge, so a fixed bound on \(e qh_0\) forces \(b\to\infty\).

### Overlap and projective height

C943 v1 supplies a single \(C\) after removing the full integral Laurent gcd \(G\), including content.
Write \(L=L(H)\).
For (3) one nonvanishing block rules out \(G(\alpha)=0\).
The product \((C/G)F\) remains nonzero and vanishes at \(\alpha\).
Its collected support has size at most \(kL\) by the union bound and at least two since \(\alpha\ne0\).
For \(k=1\) the nonvanishing hypothesis itself rules out \(F(\alpha)=0\).

Each collected coefficient is a sum of the \(a_i\) with integer weights whose absolute values sum to at most \(kL\).
The local maximum is bounded by the original maximum times \(kL\) at infinity and by the original maximum at finite places.
These estimates survive cancellations and removal of zero coordinates.
The infinite weights sum to one, so the projective cost increases by at most \(\log(kL)\).
Dividing by \(a_1\) puts all entries in the indicated ratio field, hence also the ratios to any surviving entry.
C944 v6 (1) applies to the collected vector with fixed term and relative degree bounds, even with proper vanishing subsums.
Absorbing \(\log(kL)\) proves (3).

### Complex presentations and rotations

Selecting bases within the two rows retains the complex dependence after multiplication by \(V,-U\).
Each multiplication is injective, so a minimal dependence meets both rows, has \(2\le t\le2k\) and has rank \(t-1\).
The finite matrix of Laurent coefficients has integer entries and the same rank over \(\mathbb Q\) and \(\mathbb C\).
Its primitive integer kernel vector \(a\) has every coordinate nonzero and gives two nonzero rows representing \(R\).
No arithmetic restriction on the original complex scalars enters this step.

The common annihilator of the evaluations at roots of unity consists exactly of polynomial identities, since a nonzero Laurent polynomial has only finitely many nonzero roots.
Thus \(t-1\) evaluations give full row rank, also over \(E(z)\) after rotation by testing at \(z=1\).
The signed minors \(D_i(z)\) satisfy \(D_i=a_iQ\) with \(Q\ne0\).
Choose integers \(u_i\) with \(\sum u_i a_i=1\).
Then \(Q=\sum u_iD_i\) has algebraic integer coefficients because even negative powers of the rotations are units.
After a monomial shift let \(c\) be its nonzero leading coefficient.
For each embedding the logarithmic integral of the maximum minor modulus equals \(\log\max_i|a_i|+m(\sigma Q)\).
The average extra term is at least \([E:\mathbb Q]^{-1}\log|N_{E/\mathbb Q}(c)|\ge0\).
This lower bound uses the average over all embeddings.

Each determinant has at most \((t-1)!\) products, each bounded by the product of the row maxima in the candidate.
The integer data are fixed by the embeddings and each conjugate rotation preserves Haar measure.
Each maximum dominates the modulus of a nonzero Laurent polynomial and is bounded above on the circle, so its logarithm is integrable even at common boundary zeros.
Integration gives (6), including \(t=2\).

Replacing the blocks in both rows multiplies them by the same nonzero rational function \(C/G\).
The resulting integral Laurent rows satisfy the polynomial cross identity before evaluation, so even \(G(\alpha^q)=0\) causes no division at the point.
Applying (5) gives between two and \(tL\) terms with ratios in \(\mathcal A\).
The local bound now gives projective height at most \(\log\max_i|a_i|+\log(tL)\) since the phase has unit modulus everywhere.
Combining the lower bound of C944 v6 with (6) yields
\[
 c_{2kL,1}\log D
 \le \log((t-1)!)+(t-1)(\mathcal H(R)+H)+\log(tL).
\]
The bounded terms are absorbed uniformly for fixed \(k,H\), proving (2).
Repeating the constant block gives the asserted monomial case.

### Records and the remaining range

On shrinking strict records a proper power subfield would give a relative norm of smaller degree and positive measure at most \(\mu\), since the extensions of each embedding agree in modulus on \(\alpha\).
Strict decrease excludes this, so \(d_j=d_q=d\), \(e=l=1\) and \(\log d=\log D+O(\log\log D)\).
Thus (2) gives the two record bounds, and subtracting \(1+2qh_0=o(\log\log d)\) gives the stated lower bound for \(b\).

A Möbius map uses at most two monomials per row and has pullback degree at most \(d_j\).
Divisibility and \(e\ge1\) force \(d_q=d_j\), so the constant quotient of the primitive polynomials has modulus one and \(b=0\).
The minimum in (2) tends to infinity, absorbing the additive one.
On records this forces \(qh_0\gg\log\log d\).
Equality \(d_q=d_j\) alone leaves the compression factor \(l\) in \(d=e_0lD\) uncontrolled.
A reading that asserts the same original-degree rate from \(e=1\) alone would exceed the proof.
The estimates leave larger exponents possible and supply no bounded list for arbitrary returns or cofactor divergence throughout the unrestricted range.

### Source evidence

I found the direct source identifications and applicability checks sufficient at the recorded scopes.
I used Smy08 v2, pp. 322–327, for the primitive height convention and Den09 v1, §1, pp. 1–2, for the circle integral and leading coefficient formula.
The normalized height uses the division by degree recorded in Smy08.
I checked the current presentation argument of C147 v203 directly.
Division by the analytic denominator sends the first nonzero integer coefficient to one of modulus at least \(e^{-\mathcal H(R)}\).
With the notation of v203 the bound \(\sum_{x\notin T}v_x^{3/2}\le2|S|\sqrt\epsilon\) keeps the rounded entropy below the input entropy.
A collision then forces the exact identity by separation, and \(\log|S|\ll\epsilon^{-2}\log(2/\epsilon)\) gives the double exponential size.
I could not match the digest in R1480 to the current body before the assessment history.
Its normalized arclength scope agrees with the current statement.
For the other five direct Claim inputs I matched the reviewed working bytes to prefixes preceding the appended assessments.

I used the separate reviews of C944 v1, v2, v4 and v5 at the interfaces selected by v3 and v6.
The varying-field estimates come from those project arguments.
The multiplier uses the uniform divisor result in C345 v1004 based on the first assertion of ND26 Theorem A for a fixed equation over \(\mathbb Q\).
I matched Ser26 U001 and ND26 U001–U005 to the digests in their fixed findings.
For Hexagon 2612.05226v1 I retain the closed-disc argument of C940 v1 and the recorded two-step Witt specialization with its reported external checks and release correspondence.
I relied on the local source inspections and reviewed inputs without repeating foundational proofs, compiling the formal project or performing kernel verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v1006 context](../../claims/Yin_C_G0345_v1006.md#origin) | I checked the roles of the stabilizer and the second presentation. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v1006.md#statement) | I checked all hypotheses, the three uniform bounds, the monomial specialization and the record consequences. |
| [Finding](#finding) | [Phase](../../claims/Yin_C_G0345_v1006.md#phase) | I checked the minimum, (4) and (5), both signs, actual degrees and the threshold split. |
| [Finding](#finding) | [Blocks](../../claims/Yin_C_G0345_v1006.md#blocks) | I checked common multiplication, arbitrary overlaps, local maxima and the ratio field in (3). |
| [Finding](#finding) | [Rotations](../../claims/Yin_C_G0345_v1006.md#rotations) | I checked the integer dependence, evaluation rank, integrality, both determinant bounds and (6). |
| [Finding](#finding) | [Returns](../../claims/Yin_C_G0345_v1006.md#returns) | I checked the scaled rows at common zeros, the height comparison and the uniform constants in (2). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0345_v1006.md#limits) | I checked degree one, the constant quotient and the range of the original-degree conclusion. |
| [Finding](#finding) | [C944 v6](../../claims/Yin_C_G0944_v6.md#statement) | I used (1) for bounded support and bounded relative degree of ratios with arbitrary integer exponents. |
| [Finding](#finding) | [Power compression](../../claims/Yin_C_G0944_v6.md#compression) | I checked the minimum over all powers, the abelian intersection and the degree comparison on records. |
| [Finding](#finding) | [Coefficient height](../../claims/Yin_C_G0944_v6.md#coefficients) | I checked the transfer from a minimal vanishing sublist to the given vector with the same bound on the field degree. |
| [Finding](#finding) | [C944 v3](../../claims/Yin_C_G0944_v3.md#statement) | I checked (A) on a minimal phase sublist at its own ratio degree. |
| [Finding](#finding) | [Ramification hypothesis](../../claims/Yin_C_G0944_v3.md#ramification) | I compared the primitive specialization and the dilation range with v1. |
| [Finding](#finding) | [Cover hypothesis](../../claims/Yin_C_G0944_v3.md#covers) | I compared the squarefree divisor and height assumptions with v2. |
| [Finding](#finding) | [C345 v1005](../../claims/Yin_C_G0345_v1005.md#statement) | I used (1) for arbitrary powers and the original normalization of the primitive pullback. |
| [Finding](#finding) | [Label stabilizer](../../claims/Yin_C_G0345_v1005.md#labels) | I checked reciprocity, the nonpole, the tower and the movement of a different image label. |
| [Finding](#finding) | [C147 v203](../../claims/Yin_C_G0147_v203.md#estimate) | I checked the two length bounds for Haar probability and their sum with an enlarged constant. |
| [Finding](#finding) | [Mass selection](../../claims/Yin_C_G0147_v203.md#shifts) | I checked the disjoint increments and the size of the translating set. |
| [Finding](#finding) | [Collision](../../claims/Yin_C_G0147_v203.md#rounding) | I checked the entropy deficit and the resulting exact integer presentation. |
| [Finding](#finding) | [C345 v1003](../../claims/Yin_C_G0345_v1003.md#statement) | I matched the unit source, primitive output and threshold in (1) with unrestricted map degree. |
| [Finding](#finding) | [Inverse estimate](../../claims/Yin_C_G0345_v1003.md#threshold) | I checked the simultaneous height conclusion including equality at the threshold. |
| [Finding](#finding) | [C943 v1](../../claims/Yin_C_G0943_v1.md#statement) | I used the joint height and (1) for nonzero integral Laurent entries with the full gcd. |
| [Finding](#finding) | [Common denominator](../../claims/Yin_C_G0943_v1.md#anchor) | I checked how scalar content and full multiplicities enter the common multiplier. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the norm obstruction to a proper power subfield under strict minimality. |
| [Finding](#finding) | [C345 v775](../../claims/Yin_C_G0345_v775.md#compression) | I checked the equality of the compressed degrees and preservation of total measure. |
| [Finding](#finding) | [C345 v919](../../claims/Yin_C_G0345_v919.md#pullback) | I checked joint primitivity and the sign ambiguity in the definition. |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#statement) | I checked the independent alternating action in (1) at measure ceiling one. |
| [Finding](#finding) | [C147 v199 separation](../../claims/Yin_C_G0147_v199.md#separation) | I checked the common analytic denominator and the first coefficient bound. |
| [Finding](#finding) | [C147 v199 moments](../../claims/Yin_C_G0147_v199.md#entropy) | I checked the digit moments and Gaussian comparison used in v203. |
| [Finding](#finding) | [C944 v1](../../claims/Yin_C_G0944_v1.md#statement) | I matched (5) with the torsion specialization in v3. |
| [Finding](#finding) | [C944 v2](../../claims/Yin_C_G0944_v2.md#statement) | I checked that the degree comparison allows varying fields and sublogarithmic parent height. |
| [Finding](#finding) | [C944 v4](../../claims/Yin_C_G0944_v4.md#statement) | I checked the coefficient-independent geometric scope used in v6. |
| [Finding](#finding) | [C944 v5](../../claims/Yin_C_G0944_v5.md#statement) | I matched the simple root, relative degree and coefficient height hypotheses at primitive width. |
| [Finding](#finding) | [C345 v1004](../../claims/Yin_C_G0345_v1004.md#statement) | I matched the bounded parent length and full divisor multiplicities needed in C943. |
| [Finding](#finding) | [Factorization evidence](../../claims/Yin_C_G0345_v1004.md#source) | I checked the scope of the fixed rational equation and the removal of torsion after evaluation. |
| [Finding](#finding) | [C940 v1](../../claims/Yin_C_G0940_v1.md#application) | I checked the closed-disc application to (3.11), including zero local error. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked total measure, leading coefficients and absolute height in the primitive convention. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Laurent shift, integrable zeros and the leading coefficient lower bound. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict cutoff for the original nontorsion algebraic integer. |
| [Finding](#finding) | [AD07 U001](../literature/AD07/Yin_U001.md#rational-base) | I checked the abelian height estimate with an unspecified absolute constant. |
| [Finding](#finding) | [ND26 limits](../literature/ND26/readme.md#independent) | I checked the scope of the separate findings and the external verification limits. |
| [Finding](#finding) | [ND26 U001](../literature/ND26/Yin_U001.md#nd26-u001) | I checked the number-field uniformity and the separate Witt hypothesis of (2.1). |
| [Finding](#finding) | [ND26 U003 local estimate](../literature/ND26/Yin_U003.md#nd26-u003-local) | I checked the fieldwise inequality (4.4) used in C944 v6. |
| [Finding](#finding) | [ND26 U003 tower](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | I checked the factor of the relative degree in the discriminant difference. |
| [Finding](#finding) | [ND26 U005](../literature/ND26/Yin_U005.md#nd26-u005-statement) | I compared the first assertion of Theorem A with the application in v1004. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#verification) | I checked what the reported kernel checks and the separate reference traversal establish. |
| [Finding](#finding) | [R2359](Yin_R_G2359_v1.md#finding) | I checked coverage of both inequalities in C944 v6 (1) and the separate inputs to its synthesis. |
| [Finding](#finding) | [R2357](Yin_R_G2357_v1.md#finding) | I checked the conditional scope of (A) and the phase degree in a minimal sublist. |
| [Finding](#finding) | [R2348](Yin_R_G2348_v1.md#finding) | I checked coverage of the phase and the field inclusion before any power of the phase is taken. |
| [Finding](#finding) | [R1480](Yin_R_G1480_v1.md#finding) | I compared the normalized arclength finding with the present argument independently of its earlier digest. |
| [Finding](#finding) | [R2346](Yin_R_G2346_v1.md#finding) | I checked coverage of the inverse threshold for variable mean source height. |
| [Finding](#finding) | [R2351](Yin_R_G2351_v1.md#finding) | I checked coverage of the simultaneous multiplier for the general list. |
| [Finding](#finding) | [R2355](Yin_R_G2355_v1.md#finding) | I checked coverage of C944 v1 (5) and its dilation transfer. |
| [Finding](#finding) | [R2353](Yin_R_G2353_v1.md#finding) | I checked coverage of the varying-field implication in C944 v2. |
| [Finding](#finding) | [R2356](Yin_R_G2356_v1.md#finding) | I checked the scope of the geometric width and common plane findings reused by v6. |
| [Finding](#finding) | [R2358](Yin_R_G2358_v1.md#finding) | I checked the scope of the extension to varying coefficients over general number fields. |
| [Finding](#finding) | [R2347](Yin_R_G2347_v1.md#finding) | I checked the divisor conclusion and the assembled source evidence behind C943. |
| [Finding](#finding) | [R2334](Yin_R_G2334_v1.md#finding) | I checked the stated scope of the two-step specialization and export correspondence. |
| [Finding](#finding) | [R2337](Yin_R_G2337_v1.md#finding) | I checked the dependence of the asymmetric estimate on that specialization. |
| [Finding](#finding) | [R2336](Yin_R_G2336_v1.md#finding) | I checked coverage of the closed-disc replacement including zero local error. |
| [Finding](#finding) | [R2340](Yin_R_G2340_v1.md#finding) | I checked the primitive scale and the reliance on C940 in the orbit estimate. |
| [Finding](#finding) | [R2338](Yin_R_G2338_v1.md#finding) | I checked the coverage of the relative discriminant inequality and the fixed-field comparison. |
| [Finding](#finding) | [R2339](Yin_R_G2339_v1.md#finding) | I checked the coverage of the geometric and cover inputs to the fixed-equation theorem. |
| [Finding](#finding) | [R2341](Yin_R_G2341_v1.md#finding) | I checked the conditional assembly of Theorem A from the earlier sections. |
