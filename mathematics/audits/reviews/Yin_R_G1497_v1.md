---
author: Yin
---

# Independent whole-proof review of integral radicals and shifted Hankel valuations

<a id="finding"></a>
## Finding on C0858 v4

At 2026-12-12T18:57 UTC I completed the mathematical review for Yin of the [fixed candidate](../../claims/Yin_C_G0858_v4.md), SHA-256 `E54C14F32758C826D3D8BADD641F0AB7497090F8049CBF8659ADD6268AAA00D1`.
I was the independent reviewing agent and took no part in proof development or repair.
I received the fixed input and requested checks without proposer discussion, defense or a prior verdict.
I formed my findings from the statements, proofs and necessary mathematical inputs before consulting the earlier project findings on those inputs.
I checked the whole argument, including the two different normalizations of each dyadic germ.

**I recommend a proved assessment for the fixed statements at their stated scopes.**
I found no unresolved mathematical premise or blocking source issue.
This record makes no adoption and covers neither later versions nor completion of the [unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract) shared by [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

### Root extraction, orbits and the conditional reduction

For \(b=qm\) with \(q=p^r\) the full \(p\)-part, a local \(b\)-th root gives a \(q\)-th root by taking its \(m\)-th power.
Conversely the coefficient recursion for an \(m\)-th root divides by a unit.
Modulo \(p\), Frobenius over the prime residue field recovers the coefficients of a local \(q\)-th root by extraction at multiples of \(q\).
The \(r\) successive powers improve this agreement from one digit to \(r+1\), also for \(p=2\).
For an arbitrary witness the quotient is \(1+p^{r+1}Z\) with zero constant term in \(Z\).
The \(k\) numerator factors \(1-iq\) are units, giving valuation \(k-v_p(k!)\ge1\) after scaling.
Each coefficient uses finitely many terms and uniqueness identifies the local \(b\)-th roots with the same formal series over \(\mathbb Q\).
Its coefficients lie in \(\mathbb Z_p\) at every prime and hence in \(\mathbb Z\).
As a boundary test, \(1+72x\) passes at both primes for \(b=12\), whereas \(1+36x\) passes the test at three but its twelfth root has second coefficient of valuation \(-1\) at two.

In the even coefficients of \(U_t(x)U_t(-x)\), off-diagonal contributions pair and diagonal terms are signed squares.
This proves contraction by an extra digit including the first step from congruence modulo two.
The levels from \(J\) on agree modulo \(2^{J+1}\), a multiple of \(2b\).
The three witnesses \(U_J,1,1\) work for \(F,F/U_J^b,U_T/U_J\) respectively, since \(U_J(0)=1\).
Degree preservation gives each level a full simple orbit, and an intersection would identify orbits of distinct positive measures.
The constant and leading coefficients are units, so reversal preserves measure and the full powers multiply it by \(2^t\).
Inversion pairs the roots in the reciprocal case without fixed points, giving monicity and reciprocity.
The later simple zero in each radicand obstructs rationality even over an algebraic closure, including after multiplication by \(U_J^\delta\).

Below \(\log 2\), removing zero roots leaves unit content and unit endpoints on each primitive irreducible factor because each endpoint modulus is bounded by the multiplicative measure.
For a degree loss put \(K=\mathbb Q(\alpha)\), \(L=\mathbb Q(\alpha^l)\), \(e=[K:L]>1\), \(u=[L:\mathbb Q(\gamma)]\).
Over each embedding of \(L\) all \(e\) extensions give a common modulus \(w\) for \(\alpha\), hence \(w^e\) for its norm.
Thus \(m(\alpha)=u\,m(\gamma)\), the norm remains a unit and its degree is \(d/(eu)\).
Iteration terminates with positive measure and the required all-power property.
Smyth applies at the endpoint under the strict multiplicative threshold.
For \(J=j\) and consecutive levels the multipliers are \(\sum_{i=0}^{b-1}b2^i=b(2^b-1)\) and, for \(T=j+1\), \(b+2b=3b\).
Choosing the original measure separately for each tolerance works even for growing orders.
A uniform positive floor for one fixed product order would contradict a zero infimum, but the reduction supplies no such floor or squarefree reduction modulo two.

### The fixed-prime identity

Reversing a monic length-\(k\) recurrence on \(a_1,a_2,\ldots\) produces a denominator of degree at most \(k\) with constant one and a numerator of degree at most \(k\) for \(f\).
The converse follows from coefficients above \(k\), so reducedness gives the stated maximum, including polynomial parts and rank zero for constants.
A denominator zero in the open unit disk would also annihilate the numerator by convergence in a finite extension.
The reciprocal roots are therefore integral, giving integral normalized denominator and numerator at any prime.
This justifies both reducing any competitor and lifting a modular recurrence with its first \(k\) values and the separate constant term.

The dimension used is that of \(M_s/pM_s\), which can differ from the dimension of the coordinatewise reduction.
A first dependence of successive shifts persists under shifting in the quotient.
Lifting its initial spanning family works because \(p^sM_s=0\).
A shorter annihilator would span with fewer vectors, and a monic recurrence of the resulting degree detects every sequence in the module from that many coordinates.
For \(h=r_s<\infty\), reduction of the generators and recurrence to every \(t\le s\) therefore identifies the projected column image with \(M_t\).
In Smith coordinates the generator count is exactly the number of exponents below \(t\), since each nonzero image summand contributes one dimension modulo its own \(p\)-multiple.
At arbitrary size an approximant bounds that count by \(r_t\), vacuously for infinite rank.
Summing the complementary counts proves the bound, allowing infinite valuations.
At size \(r_s\) all exponents are below \(s\) and every later summand vanishes by monotonicity, proving equality including the empty determinant.

For the field argument, the mixed pairings vanish because their indices against \(Q\) are at most \(j-1\).
In the \(Q\)-block the first nonzero antidiagonal is at index sum \(j-k\), with entry \(\ell(X^jQ)\) by monicity.
The basis is unit triangular, so the new nonsingular size is \(j+1>k\), starting even at \(k=0\).
If all ranks were finite and uniformly bounded, the sum defining \(B_f(h)\) would diverge above that bound, forcing eventual determinant vanishing and hence rationality.
Between successive distinct positive ranks the derivative of \((mh-c)/h^2\) is \((2c-mh)/h^3\), precluding an interior strict minimum.
Repeated ranks merely change the slope.
For nonrational \(f\) with all ranks finite, the endpoints tend to infinity and exactness there gives equality of the two liminfs, including the extended value \(+\infty\).
For a rational series, outside the stated nonrational case, both quantities are eventually infinite since \(r_s\) never exceeds its rank and every larger determinant vanishes.

If the first infinite rank occurs at \(s=1\), nonrationality modulo \(p\) gives unit determinants of arbitrarily large size.
If it first occurs at \(s>1\), write \(k=r_{s-1}\).
A monic recurrence of the reduction of \(p^{1-s}Q(L)^2a\) would lift and multiply \(Q^2\) into a monic annihilator at precision \(s\), a contradiction.
In the triangular basis both mixed blocks have depth at least \(s-1\).
The inverse leading block loses at most \(s-2\) digits by the exact Smith count at size \(k\), so the correction has depth at least \(2(s-1)-(s-2)=s\).
At \(k=0\) the correction is empty and \(Q=1\).
The nonzero residual determinants give unbounded \(t\) with cost exactly \(B_f(k)+(s-1)t=B_f(k+t)\), since precisely the first \(s-1\) ranks are finite and at most \(k\).
This gives zero quadratic liminf.
For example, for \(s\ge2,\ k\ge1\), the test series \(p^{s-2}x^k+p^{s-1}\sum_{m\ge0}x^{2^m}\) has rank \(k\) at precision \(s-1\) by the scaled antidiagonal block.
At precision \(s\) a recurrence would force the residual lacunary tail to be eventually periodic over the finite field, impossible by its unbounded gaps.
Here \(Q=X^k\) and for \(t=2^m-2k>0\) the residual block has unit antidiagonal and zeros after it, testing the maximal inverse loss \(s-2\).

For the multiplier assertion the two directions use \(Z\) and \(Z^{-1}\), both integral with the same rank.
The finite ranks differ by at most that rank, infinite ranks persist and fixed translations of the index have asymptotic square ratio one.

### Matched factors, zero depth and Padé approximation

In the unramified extension for the finite splitting field, simple-root lifting applies to \(X^dU_t(1/X)\).
The derivative is a unit, so congruent coefficients give congruent lifts at a fixed residue.
Frobenius permutes them isometrically and makes \(v_{t,\xi^{1/2}}=v_{t,\xi}\).
Starting at \(t=1\), the difference is divisible by four and the sum of the two units has valuation exactly one.
Squaring therefore increases the depth by exactly one.
Disjointness gives finiteness, and the first difference in the telescoping sum gives both \(\lambda_\xi+J-1=j+1+a_\xi\) and the common nonzero residue for all later levels.

Each local ratio is \(1+2b w_{t,\xi}2^{a_\xi}x/D_\xi\).
There are \(b-1\) later factors for the product and one for the ratio, yielding (8) with the correct denominator powers.
The binomial valuation works in the unramified ring without assuming Frobenius fixes its residue field pointwise.
After division by \(2b\), the coefficients of \(H,H^2\) are \(1,b-1\), and the terms of degree \(k\ge3\) have valuation at least \(k-1-v_2(k)\ge1\).
Odd cardinality keeps the right side \(c_\xi z\) modulo two.
The zero constant term picks the unique solution in (9).

Reduction of \(f_\delta\) preserves the full degree \(\delta d\) of \(U_J^\delta\).
Only zero depths contribute to the first digit of \(Y-1\) after division by two.
Even one such label gives a genuine simple pole in the Artin–Schreier image, since its numerator is nonzero there and the other poles are distinct.
Every pole of a rational function doubles in order under \(v\mapsto v^2+v\), and no new pole appears.
An integral rational approximation modulo four would survive division by \(U_J^\delta\), subtraction of one and scaling by \(1/2\) as an integral rational lift of that digit.
Its rational reduction cannot have this image, proving the infinite branch.
For instance \(X^2-X-1\) has distinct powered conjugates of unequal moduli and squarefree reduction.
Here \(U_2-U_1=-4x\), so both depths vanish at \(J=j\).
At \(j=J=1,T=2\), the ratio germ starts with \(1-2x-8x^2-32x^3\), giving \(\Delta_2=0\) consistently with a zero liminf.

For positive depths, scaling the rows and columns removes \(c_\xi^{i+l+1+\delta}\) from the binary matrices.
The \(M=1\) case is the singleton with \(\delta=0\).
For \(M>1\), \(M\le2k-1+\delta<2M\) gives \(0\le M-k-\delta<k\).
The forced rows and columns reflect onto the lower side through \(M/2-1\), meeting at a single fixed index for \(\delta=1\).
This leaves exactly the smaller initial block and proves invertibility for both shifts.
Reversing the \(k\) unknown coefficients gives the indicated matrix, and adding the next row and the constant coefficient gives a forbidden nonzero kernel vector in size \(k+1\) if the first error is a nonunit.
For \(k=0\) the relevant coefficient is respectively \(c_\xi\) or \(c_\xi^2\) modulo two.

With \(n=2k+1+\delta\), substitution and multiplication by \(2D_\xi^\delta\) leave depth \(1+a_\xi n\) and pole order \(n-\delta=2k+1\).
Positive depth suppresses every higher term.
Clearing with \(D_\xi^{k+\delta}\) and \(D_\xi^k\) gives numerator and denominator degrees at most \(k+\delta,k\) and exactly these powers of \(\overline D_\xi\) upon reduction.
Uniqueness makes the factor choices equivariant under Frobenius.
The products descend to \(\mathbb Z_2[x]\) and rounding coefficients preserves the constant-one denominator and precision.
At one lowered index \(k=k_\xi(s)-1\), every other error disappears in the digit at \(\sigma_\xi(k)<s\).
Multiplication by \(BQ_*\) leaves denominator exponent \(2k+1-k=k+1\).
The numerator factors apart from \(\overline B\) are prime to \(\overline D_\xi\).
Polynomiality forces all the required powers on the same \(\overline B\), and \(\overline C=\overline B\,\overline U_J^\delta\) forces the extra \(\delta d\) in the rank.
This proves minimality among all competitors, including after restriction to rational coefficients.
In the infinite branch the polynomial lift at precision one is already rational over \(\mathbb Q\).

Solving the inclusive precision inequality gives exactly the ceiling in (7).
With \(A=\frac12\sum_\xi a_\xi^{-1}>0\), summing \((h-As)_+\) gives \(h^2/(2A)+O(h)\).
The bounded rank error affects only \(O(h)\) terms for fixed input, so the coefficient is \((\sum_\xi a_\xi^{-1})^{-1}\).
At \(J=j\) all depths depend only on \(\lambda_\xi\).
This independence concerns ranks and the liminf, without synchronizing places or controlling every index from above.

For \(X^2-3X+1\) the positive inverse pair stays distinct and the trace goes from \(3\) to \(7\) to \(47\).
At each zero of \(U_1\) the unmatched factor is a unit and \(-40x\) has valuation three.
At \(J=j\) both depths are one.
Counting the two equal contributions at thresholds \(2k+2+\delta\) gives \(2l(l+1)\) and \(2(l^2-1)\) at the attained sizes \(2l\), including the empty sum for \(\delta=l=1\).
The common quadratic coefficient is \(1/2\).

### Sources and limits of reliance

I checked [Pomerat and Straub v1, Theorem 1.1 and Proposition 1.2, pp. 1–2](https://arxiv.org/pdf/2406.12010v1#page=1) for the extraction and the composite denominator with numerator one.
I checked [Cigler v2, Theorems 1.1 and 2.1, pp. 4–6](https://arxiv.org/pdf/1803.05164v2#page=4) for the indicators at \(n+1\) and \(n+2\).
[Dim19 v1, Lemma 2.1 and Proposition 2.2, pp. 3–4](../../literature/pdf/Dim19.pdf#page=3) give the reversed mod-four congruence and the constant-one square-root case.
[BNZ22 v3, §2.2, pp. 4–6](../../literature/pdf/BNZ22.pdf#page=4) uses an arbitrary field and index \(h-1\) for the nonzero shifted series.
For attribution, the generator lift also matches [The26b, revision ed88ff78, Lemma 20.1(12), p. 40](../../literature/pdf/The26b--algebra-20261002.pdf#page=40) for the nilpotent ideal \((p)\).
These are statement and applicability checks for steps proved locally.
I accept the optional reciprocal reduction on the [Smy71 theorem, p. 169](../../literature/pdf/Smy71.pdf#page=1), checked against [Smy08, §5.1, (15)](../../literature/pdf/Smy08.pdf#page=7) for a nonzero algebraic integer other than one.
I did not re-audit the external proofs or assess priority.

I consulted the applicable portions of [R1126](Yin_R_G1126_v1.md#finding), [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding), [R562 v1967](Yin_R_G0562_v1967.md#finding), [R519](Yin_R_G0519_v1.md#current-prime-repetition-finding), [R1074 v1](Yin_R_G1074_v1.md#hankel-all-place-whole), [R1076 v4](Yin_R_G1076_v4.md#pade-minimum-rank-whole) and [R1076 v7](Yin_R_G1076_v7.md#coprime-block-profile-whole) after checking the relevant reasoning.
The C0231 and C0241 findings are self-reviews.
The [earlier synchronization](../../claims/Yin_C_G0858_v3.md#exact-theorem) and [its review](Yin_R_G1074_v4.md#synchronized-hankel-indices-whole) concern special quadratic reductions only.
No prior verdict supplies the new equality, overlapping-level argument or either shifted approximation.
The conclusion rests on mathematical inspection, independently of finite arithmetic spot checks, with no proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Integral root test](../../claims/Yin_C_G0858_v4.md#root-test) | Full statement and proof of (1), every denominator, extraction and witness forms. |
| [Finding](#finding) | [Distinct dyadic levels](../../claims/Yin_C_G0858_v4.md#construction) | All hypotheses and proofs of (2)–(3), both normalized radicals, full product, orbit properties and conditional descent with constants. |
| [Finding](#finding) | [Rank identity](../../claims/Yin_C_G0858_v4.md#hankel) | Complete shifted conventions and (4) at one arbitrary fixed prime, including every finite attained rank. |
| [Finding](#finding) | [Finite shift modules](../../claims/Yin_C_G0858_v4.md#rank-proof) | Entire proof of (4), Smith counts, field criterion, both liminf branches, empty blocks and fixed rational units. |
| [Finding](#finding) | [Dyadic profile](../../claims/Yin_C_G0858_v4.md#dyadic-profile) | Statements (5)–(7) for each germ and both shifts, all precisions, rational descent and independence at equal starting exponents. |
| [Finding](#finding) | [Matched local factors](../../claims/Yin_C_G0858_v4.md#local-factors) | Lifting, exact depths, (8)–(9), first rank and obstruction from any zero depth. |
| [Finding](#finding) | [Padé systems](../../claims/Yin_C_G0858_v4.md#pade) | Both shifts, unit error (10), descent, simultaneous constraints on arbitrary competitors, ceiling and quadratic coefficient. |
| [Finding](#finding) | [Quadratic check](../../claims/Yin_C_G0858_v4.md#quadratic) | Trace, depths, both even-size equalities at all orders with \(J=j\), and stated limits. |
| [Finding](#finding) | [C0911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Formula (3) at the dyadic powers after reversal. |
| [Finding](#finding) | [C0231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Norm descent (17)–(19) in existence scope, retaining units and total measure normalization. |
| [Finding](#finding) | [Smy08 U002](../literature/Smy08/Yin_U002.md#smy08-u002) | Only the strict reciprocal implication of §5.1, (15), with the original theorem checked. |
| [Finding](#finding) | [C0860 v5](../../claims/Yin_C_G0860_v5.md#integral-rational-denominator) | Normalized reduced denominator, with the argument checked for every prime. |
| [Finding](#finding) | [BR10 U002](../literature/BR10/Yin_U002.md#formal-hankel-rank) | Chapter 2, §1, pp. 30–31, formal rank applied to the shifted sequence. |
| [Finding](#finding) | [Hun74 U005](../literature/Hun74/Yin_U005.md#hun74-u005) | PID invariant factors, IV.6.12, p. 225, with generator counts proved directly. |
| [Finding](#finding) | [C0858 v1](../../claims/Yin_C_G0858_v1.md#all-place-hankel-budget) | Finite Smith comparison and summation only. |
| [Finding](#finding) | [C0904 v244](../../claims/Yin_C_G0904_v244.md#statement) | Squarefree unit-root hypotheses for simple unramified lifting. |
| [Finding](#finding) | [C0904 v244 local argument](../../claims/Yin_C_G0904_v244.md#local) | Frobenius matching and the single nonunit factor at a simple residue. |
| [Finding](#finding) | [C0241 v1](../../claims/Yin_C_G0241_v1.md#direct-etale-frobenius-lift) | Complete-ring simple-root and isometric Frobenius construction at two. |
| [Finding](#finding) | [C0860 v8](../../claims/Yin_C_G0860_v8.md#argument) | Congruence stability in (CB10)–(CB11) and separate denominator comparisons in (CB5)–(CB7), with the changed uses proved in v4. |
