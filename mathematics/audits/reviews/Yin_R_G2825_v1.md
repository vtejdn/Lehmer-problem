---
author: Yin
---

# An early cofactor difference and a late change under negation in C979 v7

## Finding

At 2026-12-30T07:08 UTC I found the full argument of [C979 v7](../../claims/Yin_C_G0979_v7.md#statement) valid under its stated hypotheses.
The reviewed working file has SHA-256 `8358B731E9886B5185FECF66C1616AA2EBF18178369FD1B92CC7962C5EFB31B3`.
The proof of (6) uses a fixed upper bound on the support indices divided by \(N\).
The last question about arbitrary placements remains open.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context with no part in proof development or repair.
I received the fixed candidate, review scope, mathematical objective and startup facts without proposer dialogue or defenses.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories withheld.
I then checked the relevant decisions, source evidence and prior findings for the inputs.
This review concerns an intermediate result under the [individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [unrestricted problem](../../tasks/Yin_T_G0002_v1.md#contract) and makes no Task or adoption decision.

### Normalization and construction

The measure includes the leading coefficient and counts all roots with multiplicity.
The records in C933 v35 are monic minimizers through degree \(d\) with strict improvement over all lower degrees.
On a shrinking sequence the unit and reciprocity thresholds there eventually apply.
In the degree descent, conjugates above one embedding of \(L=\mathbb Q(\alpha^n)\) have equal moduli.
Taking the relative norm \(\gamma\) therefore gives \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\), so a proper subfield would give a positive lower-degree competitor even in the equality case.
For the input \(P\) of v7, irreducibility and positive measure exclude torsion roots, inversion pairs the roots without fixed points, and a torsion quotient of distinct roots would identify two embeddings on a full-degree power.
Thus \(d\) is even and every nonidentity torsion rotation separates the two root lists.

In (1) reduction modulo two leaves \(P(Q_1-Q_2)\), and cancellation is valid in \(\mathbb F_2[X]\).
Successive division in (7) preserves integral series of constant one, and the even factors cancel in \(P/P_-\).
For \(j=2^a q\) in the construction, \(a\le2\) and odd multiples of \(8q\) have spacing \(16q\), giving the asserted choice through \(17N\).
For either sign \(s_j\), divisibility by \(1+s_jX^j\) follows from \(2j\mid M_j\).
The leading factors \(-1/s_j\) and \(-s_j\) multiply to one, and the two minus signs under inversion also cancel.
Reduction modulo two gives \(D_j\equiv1+X^{M_j}\) after cancelling \(1+X^j\).
A root in the removed factor loses its occurrence in \(1-X^{M_j}\), and a root of the opposite factor occurs twice in \(D_j\).
All remaining orders still divide \(M_j\), also after negation.
Their 2-adic valuations are at most three, whereas every root order from \(1+X^{M_i}\) has valuation four.
This proves separation across all indices and repetitions for every choice in (8).
The indices \(2,4\) ensure positive degree.
The nontorsion separation now gives coprimality of \(A,B\), and the relation gives coprimality with \(C\).
Even degree preserves monicity and reciprocity under negation, and averaging preserves both here.
Both initial measures equal \(\mu\).

### Orders and reduced degrees

The subtraction at \(N\) leaves \(b_N^{-1}\) times a tail equal to \(1+O(X^{N+1})\), even if \(c_N=0\).
Thus \(U_N\) begins with \(1+2X^N\) and negation inverts it.
The factors \(W,E\) are even, giving all four identities in (10).
The coefficient of \(X^4\) in \(W\) vanishes.
This yields (2), the positive coefficient \(4\) in the cofactor difference and the prescribed normalized coefficients below \(N\).
In the product at \(X,wX\) the quadratic term disappears exactly at \(w^2=-1\), leaving \(4w^2=-4\) at degree four.
In the difference only \(w=\pm1\) kill the quadratic term, giving zero identically at \(1\) and leading term \(4X^N\) at \(-1\).
Each \(E^2\) contribution gives exponents \(4l_i,-2l_i\) at \(M_i,2M_i\), respectively.
The two sets of indices have distinct 2-adic valuations, so repetitions add and the bounded choice gives (3).

For the general pair the poles at the roots of \(P\) force \(R\ne W\).
Evenness improves \(V-1=O(X^N)\) by one order.
Full cyclotomic factors survive rational reduction with their remaining multiplicities, and the constant term fixes the sign in the finite binomial expansion.
The Euler recursion kills all \(t_j\) through \(N\), including the empty case.
Reduction of \(H\) removes all common occurrences within each pair in \(HH_-\).
The cross intersections would divide \(Q_{2,-},Q_{1,-}\) or \(Q_2,Q_1\), so the reduced degree sum of \(T\) is exactly twice that of \(H\).
Further cancellation in \(H/H_-\) can only decrease the upper bound.
The contributions of \((P_-/P)^2\) and \(W^2\) to (11) are at most \(4d\) and \(16\).

For C979 v5 applied to \(Z=P^2Q_1Q_2\), the nonzero nontorsion multiplicities are two with trivial stabilizer.
The first odd index is \(K\ge N\), since subtraction under negation multiplies each odd coefficient by \(-2\).
The reduced quotient is \(1/S\), and both squares survive on opposite sides with all other contributions of measure zero.
The singleton average gives \(M_2=4\mu\) and \(D_2=\deg_\Sigma S\).
Since \(4d+16=O(N)\) and \(\Psi\) diverges, the uniform estimate absorbs this error and gives (5).

### Comparison and the fixed interval

Both rows satisfy the relation with scalars \(1,-1,2\) and \(r=0\).
The displayed binomial expressions give \(W,Y\) integral Taylor series and ensure that both are holomorphic and zero-free inside the disk.
The comparison order \(q\ge N\) is finite by the pole argument, while \(J=2\).
The last two minors equal half the first and minus half the first, respectively, giving \(-2,-1,1\) in the construction.
Over \(\mathbb Q\) there is one embedding, so C972 v2 charges exactly \(2\mu+m(C)\).
Dropping the nonnegative comparison mean and replacing \(q\) by \(N\) gives (12).
In (13) cancellation subtracts the radial mean of the normalized common divisor, which is nonnegative by centered Jensen even at boundary zeros.
The pointwise product bound, invariance under negation and \(\max(|W_0|,|W_1|)\le4\) give the stated constant.

The recursion settles \(V=1\) and \(b>LN\).
Otherwise fix the pair and the outer integer \(L\) with \(N<b\le LN\).
At every integer \(p\ge2\) the depth \(1/(pb)\) costs at most \(\log(pL)\) in (12).
Thus a single \(A_*\) as stated works for all \(p\).
Repeating this integral reduced pair over \(\mathbb Q\) gives identically zero measure sum, fixed finite \(b\) and the required radial bounds throughout the sequence.
The eventual estimate of C972 v1 at \(L\) holds for the pair itself since every term is identical.
Its absolute constant survives this specialization without a uniform starting index over pairs.
Dropping the counting term and using \(LN\le Lb\) gives (14).
The formal logarithm contributes \(-t_{n/k}/k\) for each divisor \(k\), and inversion gives the second minus sign in the formula for \(t_j\).
Only \(k\le L\) contribute through \(LN\), with distinct quotients for fixed \(k\), giving the harmonic factor in (4).
Under the support restriction the weighted sum is at most \(LN\) times the sum in (4).
Equation (5) then excludes every bounded subsequence of \(m(C)\) for fixed \(L\), proving (6).
Rounding a fixed real bound up to an integer also suffices.
At \(L=34\) the constructed \(C\) eventually has a nontorsion root since a constant-one polynomial with only torsion roots has measure zero.

### Removing the record and changing the cofactors

Coefficient conjugation gives \(R^\#=G(X)/F(zX)\), so applying the operation twice restores \(R\) and both quotient identities follow.
The two leading candidates sum to \(2a\), proving the minimum rule with the identity case covered by infinite orders.
Direct subtraction in (15) gives the factor \(u/(1-u)\), and the first minor omits just this scalar.
For \(Z=P\) every primitive rotation has disjoint lists and individual cost \(2\mu\), so its average is \(2\mu\) and \(D_k=2d\) uniformly in \(k\).
The factor \(1-z^j\) selects exactly the first occupied nonmultiple of \(k\), and multiplication by \(Q_2(zX)\) preserves that order.
In the example with powers of \(1\pm X^2\), parity gives both integral means and the minor starts at \(-2aX^2\).
The single embedding in C972 v2 (2) gives the asserted divergence from \(\log(2a)\), and Jensen forces interior zeros of \(C_0\) that survive division by \(Q_1\).

For either primitive sixth root, \(1-u=\bar u\) and \(-u^2=\bar u\).
The chosen sign makes the quadratic coefficient of the even \(R\) nonzero, hence \(1-R^2\) has order two.
Here \(A=P\), \(B=PR\) and \(C=P(u+\bar u R)\), so the exact common factor is \(P\).
The reduced \(R\) retains one copy each of \(P,P_-\), while \(FG\) contains two copies each and is invariant under negation.
The required multiplicity change in C979 v5 fails.
For \(D=u+\bar u R\), reflection gives \(\bar u X^n+tuR\).
If all roots had modulus one this would equal \(tuD\) with multiplicities preserved, giving the displayed binomial identity, impossible at an exterior root of \(P\).
The normalized reduced row has gcd one, three distinct lines and the relation \(D=u+\bar u R\) over a cyclotomic field.
Its cost in C978 v8 is \(2\mu+\max_\tau m(D^\tau)>0\) since \(R\) is rational.
Relative degree one therefore gives exactly the claimed lower bound on the maximum.

### Arbitrary placements

All choices in (8) leave \(S_N=U_N^2\) unchanged.
The identity \(2\max(x,y)-x-y=|x-y|\) applies almost everywhere to the two logarithms, whose singularities are integrable.
Jensen and negation invariance bound the radial norm for \(S_N\) by \(4h_s(A,B)\).
At \(s=1/(LN)\), (12) costs \(\log L\) for every real \(L\ge2\), proving (16) uniformly in the placements.
Divergence of the infima would thus force divergence of the third measures for every sequence of choices.
Failure gives bounded infima on a subsequence, where one can choose an admissible odd \(N\) at each step whose supremum is at most the infimum plus one.
This direction provides no upper bound for \(m(C)\).

### Evidence and limits

I checked the selected input decisions and the applicable passages and bindings of [R2518](Yin_R_G2518_v1.md#finding), [R1890](Yin_R_G1890_v1.md#finding), [R1383](Yin_R_G1383_v1.md#finding), [R2681](Yin_R_G2681_v1.md#finding), [R2634](Yin_R_G2634_v1.md#finding), [R2633](Yin_R_G2633_v1.md#finding) and [R2671](Yin_R_G2671_v1.md#finding).
For the six input findings with digests, the mathematical texts before assessment match the reported hashes after normalization to one final LF.
For C147 v130 I checked the factorization and inversion directly.
The C978 v8 decision addresses the prerequisite in R2671, and the accepted C978 v7 mathematical text matches the digest in both R2671 and [R2670](Yin_R_G2670_v1.md#finding).
I found the three direct source records sufficient at the passages bound below.
I used the centered corollary in Hay59 and the total measure convention in Den09.
I did not re-audit the original source proofs or the entire transitive proofs of the accepted inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0979_v7.md#origin) | The introductory claims agree with the two orders and the restriction on the support. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0979_v7.md#statement) | I checked all hypotheses, normalizations, quantifiers and conclusions in (1)–(6). |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G0979_v7.md#construction) | Both signs in (7)–(9) give the required root orders, multiplicities, parity and coprimality. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0979_v7.md#orders) | Equation (10) gives the leading terms, accounts for repeated placements and supports both tests at arbitrary nonzero arguments. |
| [Finding](#finding) | [Degrees](../../claims/Yin_C_G0979_v7.md#degree) | The reduced degrees in (11) and the surviving squares give (5) uniformly. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0979_v7.md#comparison) | The analytic rows, minor signs, costs and radial cancellation justify (12)–(13). |
| [Finding](#finding) | [Interval](../../claims/Yin_C_G0979_v7.md#window) | The constant sequence gives (14), inversion gives (4) and the support bound permits (6). |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0979_v7.md#separation) | I checked the involution, (15), all primitive rotations and the unbounded measure of the cofactor average. |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_G0979_v7.md#cancellation) | I checked the sixth roots, common divisor, invariant product, reflection and maximum over embeddings. |
| [Finding](#finding) | [Placements](../../claims/Yin_C_G0979_v7.md#placements) | I checked (16) for every placement and both conditional implications of the open question. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | The monic strict records in (9) eventually satisfy reciprocity and degree preservation for every power. |
| [Finding](#finding) | [C917 v22](../../claims/Yin_C_G0917_v22.md#euler) | The integral recursion gives unique exponents and permits finite initial cancellation. |
| [Finding](#finding) | [C147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | The finite signed expansion and the divisor inverse in (2) apply with the sign from the formal logarithm. |
| [Finding](#finding) | [C979 v5](../../claims/Yin_C_G0979_v5.md#statement) | I checked (1) for the product and for the record alone, including the stabilizer, reduced degrees, averaged costs and invariant exception. |
| [Finding](#finding) | [C972 v2](../../claims/Yin_C_G0972_v2.md#statement) | I checked (1) and (2) at order parameter zero over the rationals and the analytic requirements after removing the record. |
| [Finding](#finding) | [C972 v1](../../claims/Yin_C_G0972_v1.md#statement) | The fixed pair satisfies the hypothesis at every required radius and admits the eventual bound (1) with a fixed first index. |
| [Finding](#finding) | [C978 v8](../../claims/Yin_C_G0978_v8.md#statement) | The reduced relation has positive maximum in (1) at relative degree one. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | The record for arXiv:0905.0604v1, Section 1, pages 1–2, supports the natural logarithm, probability measure and total root formula. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | The record for the 12 April 2017 notes, pages 3 and 6–7, supports factorization, integrality and rational irreducibility with the sign at order one fixed locally. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | The recorded formula (1.2) in the TIFR electronic edition, Part I, Section 1.2, applies to normalized polynomial means including boundary zeros. |
