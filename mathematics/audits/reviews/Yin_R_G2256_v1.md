---
author: Yin
---

# Independent review of Fourier lifts and cancellation at prime periods in C933 v154

## Finding

At 2026-12-27T04:31 UTC I found no mathematical gap in the [statement and complete argument of C933 v154](../../claims/Yin_C_G0933_v154.md#statement).
I reviewed all 524 lines of the working file `mathematics/claims/Yin_C_G0933_v154.md`, comprising 31,091 bytes with SHA-256 `B4872AD1ABB230C06FDF65C33E3F8E6EF728F14432DDB0A43E5B36CC08232A63`.
The two minima satisfy (6), and the quotient by all competing summands gives (13)–(16) and the stated order and energy consequences.
The rate for a fixed polynomial holds along all sufficiently large primes.
For varying polynomials the uniform estimate applies on the retained primes of (21).
This is an intermediate proof review and gives no Task verdict.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I received the fixed input, the original question, the requested checks and the main agent's startup facts.
I formed my initial findings from the candidate and the relevant mathematical texts with assessment histories withheld, without proposer dialogue, author defenses or prior findings.
For C231 v1 I first checked the multiplicity identity from part A of the statement and the embedding count.
I consulted its retained argument after the history, the relevant input decisions, source inspections and earlier evidence only after forming those findings.

### The constant frequency and both cases of (6)

For \(y(u)=\sum_j u_j\zeta^{-j}\), reindexing gives \(y(Su)=\zeta y(u)\).
Applying the \(n-1\) embeddings of \(F\) to \(y\) accounts for each nonconstant frequency once, even when some values coincide.
Inversion contributes \(r/n\) to each coordinate and orthogonality gives the squared norm \(r^2/n+\operatorname{Tr}(y\bar y)/n\).
The full rank of the rational transform follows from inversion and \(1+[F:\mathbb Q]=n\).
Every lift of a kernel point is rational because the integral matrix \(P(S)\) has nonzero determinant.
Evaluation of the integral group ring at \(1,\zeta\) gives the same residue modulo \(\pi\).
Conversely, adding a multiple of \(\Phi_n\) adjusts the first evaluation by any multiple of \(n\) and preserves the second.
This proves (2) and gives (3) on replacing the two components by \(cr,py\).

Every \(y\in p^{-1}O\) admits a compatible \(b=cr\), and subtracting an integral vector removes the second component whenever \(y\in O\).
Thus the kernel of \(\rho\) consists of the \(|c|\) constant points, and the image of \(H_x\) is \(OY\).
On \(H_x\) the map \(S-1\) has kernel \(H_x\cap C\) and image \(H_{(S-1)x}\), giving both order formulas in (4).
For each simultaneous correction \(y+v\), the least constant contribution is \(\delta(p(y+v))^2/(nc^2)\).
Centering an arbitrary lift preserves its fiber, so the two minimizations in (5) account for every integral correction.
The finite fibers and the discreteness of the fractional lattice in the embedding norm justify attainment, with both minima empty precisely when \(M_1=0\).

For \(Y\ne0\) the right side of (5) is at least \(\lambda_n(P)\).
If \(\pi y\notin O\), then \(\rho((S-1)x)=\pi Y\ne0\).
If the \(k\)-step difference were constant for \(1\le k<n\), adding the shifted differences \(j\) times with \(jk\equiv1\bmod n\) would give a constant first difference.
Each difference has a lift with zero sum, and in each embedding the sum of the \(n-1\) squared multipliers is \(2(n-1)-2(-1)=2n\).
The best difference therefore costs at most \(2nL(y)/(n-1)\), and the first alone costs at most \(4L(y)\).

If \(\pi y\in O\), the first difference belongs to \(C\) and is nonzero.
It has exact order \(n\), so this case requires \(n\mid c\).
Both \(x\) and the reduction of \(u(0,y)\) run through translates of the complete grid, even when the latter misses the kernel.
The centered grid has mean \(s\) with \(|s|\le1/(2n)\), since its endpoints are \(s\pm(n-1)/(2n)\).
Its squared sum is \((n^2-1)/(12n)+ns^2\).
Consequently \(L(y)\) is at least the first term and \(E(x)\le(n^2+2)/(12n)\).
The ratio \((n^2+2)/(n^2-1)\) is at most \(2n/(n-1)\) also for \(n=2\), including either choice at a tie.
This proves (7) and excludes this case under bounded \(\mu L(y)\) and \(n\mu\to\infty\).

### Simultaneous cancellation and the two real factors

For odd prime \(n\) and reciprocal \(P\) of even degree, changing the sign of a representative multiplies \(p_a\) by a unit.
The automorphisms therefore permute the whole collection of intersections, regardless of the choice of lifts of the sign classes.
Multiplication by \(p_1\) identifies \(M_1\) with \(O/p_1O\).
On this finite module the kernel of \(p_a\) is \(M_1\cap M_a\), with size equal to the order of the cokernel \(O/(p_1,p_a)\).
The product of all competing \(p_a\) kills \(N_1\).
For a composite endomorphism the first map sends the kernel of the composite into the kernel of the second, with fibers bounded by the kernel size of the first.
Iteration gives \(\log|N_1|\le\Delta_n\) without any distributivity assumption on intersections.

A relation among the summands puts each term in its own \(N_a\), and representatives of arbitrary quotient classes give the surjection (10).
Passing to quotients by \(k\) preserves that surjection.
Equality of kernel and cokernel sizes for multiplication by \(k\) and conjugacy give \(|T_1[k]|^s\le |M[k]|\le k^{n-1}\), using the power basis in \(F/O\).
This also covers \(n=3\), when the competing sum is zero.

The recurrence for opposite powers gives the integral polynomials \(U,\Psi_n\).
Since \(\zeta\) is nonreal and quadratic over \(\mathbb Q(t)\), the monic degree \(s\) polynomial \(\Psi_n\) annihilating \(t\) is minimal.
Reduction by \(\zeta^2=t\zeta-1\) and independence over \(F^+\) give \(O=A\oplus\zeta A\).
Replacing \(p_a\) by its real associate \(u_a\) splits every summand in these same coordinates, hence also the sums, intersections and quotients.
Each copy of \(T_1^+\) has at most \(k\) elements killed by \(k\).
The exponent \(m\) is attained by adding elements of the maximal prime power orders, and taking \(k=m\) gives \(|T_1^+|=m\), including \(m=1\).
This proves (11), with \(|N_1|=|N_1^+|^2\) and \(m^2=|M_1|/|N_1|\).

### The common input and the weights

Projection of (12) to each \(T_a\) with \(a\ne1\) and application of the actual inverse automorphism give \(\sigma_a^{-1}(\lambda_a)\widetilde Z=0\).
The common input allows the sum of these ideals to annihilate one class.
The identity projection gives \(\nu\widetilde Y=\lambda_1\widetilde Z\).
The module \(O\widetilde Z\) is a quotient of \(O/I\) and lies in \(T_1[b_I]\), so its size is at most \(D(I)\).
The kernel of \(\nu\) on \(T_1\) lies in \(T_1[b_{\nu O}]\), and its size also equals that of \(T_1/\nu T_1\), a quotient of \(O/\nu O\) by cyclicity over \(O\).
Multiplication by \(\nu\) sends \(O\widetilde Y\) into \(O\widetilde Z\).
The kernels of the restrictions of \(M_1\to T_1\) to \(OY\) and of \(\rho\) to \(H_x\) have sizes at most \(|N_1|\) and \(|c|\), respectively, giving (13).

For integer multiples of units, \(I=gO\) and \(qg\widetilde Y=0\), giving the squared gcd in (14).
A generator \(Z\) maps onto a generator of \(T_1\), so \(m\mid g\) independently of \(q\) and \(2\log m=\log|M_1|-\log|N_1|\) gives (15).
For general coefficients the index of \(I\) is bounded by the index of every nonzero generating principal ideal, whose norm is invariant under the inverse automorphism.
Thus \(m^2\le D(I)\le|\operatorname{Nm}(\lambda_a)|\) for each nonzero competing coefficient when \(Z\) generates.
For example, \(p_a\) kills its summand and has norm of absolute value \(|M_1|\), with each embedding bounded by the sum of the absolute coefficients of \(P\).
The additive decomposition in (11) imposes no scalar action of general coefficients.

With different inputs only the separate projected equations survive.
Omitting the identity term puts \(\widetilde Y\) in the kernel of \(\nu\).
With \(\lambda_1=\nu=1\), subtracting any allowed competing sum from \(Y\) defines \(Z_1\).
In particular zero competing inputs with a unit competing coefficient allow \(g=1\) and any generator \(Y\), while (21) permits \(\log|M_1|>\Delta_n\) for large retained primes even at fixed \(P\).
An unchanged numerator over \(p_a\) pulls back to \(\sigma_a^{-1}(w)/p\), and two signs in one class project together.
Neither situation supplies separate annihilators of a single input without further justification.

### The sum over all classes and orders

For (17) irreducibility and positive measure exclude torsion roots, and monicity together with reciprocity makes the roots units.
Exactly \(d/d_i\) embeddings extend each embedding of \(\mathbb Q(\alpha^i)\), so \(m(F_i)=i\mu d_i/d\) even after a drop in degree.
The maximum modulus of the roots of \(P\) exceeds one, and its distinct positive powers distinguish the irreducible \(F_i\).
Monic division gives \(P(X)\mid F_i(X^i)\) over the integers.

In the pigeonhole argument \(J_n<n\), so a zero difference in either coordinate forces the other to vanish.
The two absolute differences satisfy \(i\equiv\pm aj\bmod n\).
Equality \(i=j\) would give the identity class, and the ordered pair recovers the class by \(ij^{-1}\) modulo signs.
The argument uses no restriction on the multiplicative order of \(a\).
Evaluating the two divisibilities at \(\zeta\) and \(\zeta^{\pm a}\) gives \((F_i(\zeta^i),F_j(\zeta^i))\subseteq(p_1,p_a)\).
The quotient by the smaller ideal surjects onto the quotient by the larger, and the automorphism taking \(\zeta\) to \(\zeta^i\) preserves the index.

For a fixed ordered pair each selected prime occurs at most once.
The ring \(\mathbb Z[X]/(F_i,F_j)\) has order \(|\operatorname{Res}(F_i,F_j)|\) by the determinant of multiplication by \(F_j\) modulo \(F_i\).
Its quotients by the different \(\Phi_n\) have exactly the orders on the right of (18).
For distinct primes these polynomials have no common root in any residue characteristic, since the roots have their prime order except in their own characteristic where the only root is one.
Their resultants are units, giving the Chinese remainder surjection onto the product and preserving all index multiplicities.
This counts the full common ideal at each order, including small residue degrees.

For \(D=d_i+d_j\), the absolute discriminant of \(F_iF_j\) is the square of the resultant times two positive integer absolute discriminants.
The Vandermonde row bounds give a logarithmic upper bound of \(D\log D/2+(D-1)(m(F_i)+m(F_j))\) for the absolute resultant.
This calculation allows unequal degrees.
Using \(D\le2d\), summing over \(J(J-1)\) ordered pairs and using \(\sum_{i\ne j}(i+j)=J(J-1)(J+1)\) yields (17) with its stated constants.
The comparisons in the candidate keep the earlier primitive weights, conjugate unit differences and counts of trace labels separate from this index estimate.

### All large primes at a fixed polynomial

The degree of the trace of \(\alpha\) is at least \(d/2\) by the quadratic equation and at most \(d/2\) by the monic \(U\).
Thus \(U\) is its minimal polynomial and the determinant of multiplication by \(U(t)\) on \(A\) gives the same \(B_n\) as in C899 v5 with \(b=2\).
On \(T_1^+\) the action of \(t\) is multiplication by a residue \(r\bmod m\), so \(m\) divides both \(U(r)\) and \(\Psi_n(r)\).
Each achievable common divisor divides the nonzero resultant.
Combining the maximal prime power divisibilities by the Chinese remainder theorem proves \(m\mid D=G_n^*\) and \(B_n/D\le |N_1^+|\).

For \(D>1\) a maximizing \(r\) gives a homomorphism \(A\to\mathbb Z/D\mathbb Z\).
If \(n\mid D\), the trace identity in characteristic \(n\) forces the quadratic root to be one and \(n\mid U(2)=c\), contrary to the hypothesis in (19).
For each prime \(\ell\mid D\) we thus have \(\ell\ne n\), so every root of \(X^2-rX+1\) over \(\overline{\mathbb F}_\ell\) is a zero of \(\Phi_n\) of exact order \(n\).
Equality of two traces identifies the same pair of inverse roots, even in characteristic two.
The \(r_a=V_a(r)\) are roots of \(\Psi_n\) modulo \(D\) by evaluation in \(A\), and their pairwise differences are units.
The evaluation matrix is consequently invertible over the full residue ring, including prime powers.

Quotienting by \(U(t)\) gives \(\prod_a\gcd(D,U(r_a))=|M_1^+/DM_1^+|\mid B_n\), with identity factor \(D\).
Under the identification by multiplication by \(u_1\), evaluation at \(r\) has kernel of size \(B_n/D\).
The product of the other \(u_a\) kills \(N_1^+\), so the image of \(N_1^+\) has order at most \(\gcd(D,\prod_{a\ne1}U(r_a))\).
Prime by prime this gcd divides the product of the separate gcds, bounded by \(B_n/D\).
This gives the upper square in (19), also immediate for \(D=1\).

I checked the fixed input of C899 v5 at (1) against its selected decision and R1114 v80.
The norm of \(\Phi_n(\alpha)\) has absolute value \(B_n^2\), and dividing the signed resultant by \(|P(1)|\) gives \(\log B_n=n\mu/2+O_P(\log(2n))\).
For a fixed base the finitely many bad characteristics disappear because each reduced unit has fixed finite order.
At unramified support Frobenius fixes the index of a unique maximal valuation, so the corresponding trace lies in \(\mathbb Z_\ell\) and gives an integer root modulo the indicated prime power.
The other weights are covered by minima with that maximum, and twice the pairwise minima cover every weight in case of a tie.
For independent conjugates the normalized finite part in CZ05 is bounded by an arbitrary positive multiple of \(n\mu/d\) outside finitely many pairs in the fixed field.
The powers give distinct independent pairs.
For dependent conjugates equality of positive heights gives a torsion twist up to inversion, and choosing one root per inverse pair makes the twist nontrivial.
The common ideal contains the \(n\)-th power of that twist minus one, with bounded nonzero norm eventually.
These checks justify the fixed-base use of \(\log(B_n/D)=o_P(n)\).
Hence \(\log|N_1|\le4\log(B_n/D)=o_P(n)\) and \(\log m=\log B_n-\log|N_1^+|\sim n\mu/2\).
This gives (20) without any pointwise estimate on \(\Delta_n\) or any uniform threshold in \(P\).

### Varying inputs and strict records

The binomial bounds in C219 v9 give upper and lower bounds of constant multiples of \(v/\log v\) for the prime count up to \(v\).
Taking fixed \(Q\) sufficiently large gives the required interval count.
Dividing (17) by this count and by \(A_N\) gives \(O_Q(\eta_N)\).
Nonnegativity then bounds the fraction with \(\Delta_n>\sqrt{\eta_N}A_N\) by \(O_Q(\sqrt{\eta_N})\).
The first term of \(\eta_N\) gives \(d\log(2N)=o(A_N)\) and \(A_N\to\infty\).
Since \(A_N\le M_0 N/(\log 2)^2\), deleting another \(d\) primes still costs a vanishing fraction.

For C933 v113 (6)–(7) the nonzero fractions for distinct prime denominators have circular separation at least \(1/(Q^2N^2)\).
At radius \(1/(10Q^2N^2)\) each root can exclude at most one prime.
If the nearest fraction with denominator \(n\) has distance at least that radius, the sine bound or radial separation gives a lower bound of \(c_Q/N\) for the normalized factor, with \(c_Q>0\).
If the nearest fraction on a retained grid lies closer, it is zero modulo one, so multiplication by \(n\) gives \(\|n\theta_\beta\|_{\mathbb T}=n\|\theta_\beta\|_{\mathbb T}\) and \(1-\rho_\beta^n\ge1-\rho_\beta\).
The comparison with the normalized factor at exponent one therefore covers this case too.
Those comparison factors have product \(e^{-\mu}|c|\), while every normalized factor at exponent \(n\) is at most two.
This verifies the order estimate without a pressure assumption.
Since \(0\le\log|c|\le d\log2+\mu\), (4), (9) and (11) give (21), with all exclusions determined before the relation is chosen.

The ceiling \(\log 2\) bounds the coefficients in each bounded degree, so failure of the unrestricted gap would give infinitely many strict drops tending to zero.
At such a drop below the ceiling the endpoint bounds, removal of zero roots and additivity on factors force an irreducible monic unit up to sign.
Smyth's strict threshold gives reciprocity eventually and the degrees tend to infinity.
Voutier's Corollary 2 gives \(\mu=d\,h(\alpha)>2/\log^3(3d)\).
Thus \(W=O(\log\log(3d))\), and for \(N=d^{2+\kappa}\) the two terms in \(\eta_N\) are bounded up to a constant by
\[
  (\log\log(3d))^2\left(\frac{\log^5(3d)}{d^{1+\kappa}}+
                    \frac{\log(3d)}{d^{\kappa/2}}\right).
\]
This tends to zero for each fixed \(\kappa>0\), including \(\kappa=1\).

### Order and energy

For generators every nonzero competing coefficient has log absolute norm at least \(2\log m\sim n\mu\).
For scalar weights the stronger divisibility \(m\mid g\) gives \(\log g\ge\log m\sim n\mu/2\), independently of \(q\).
For a general common input satisfying (22), both \(\log|OY|\) and \(\log|H_x|\) are \(o(n\mu/W^2)\) by (13).
Indeed \(W,\mu\) are constant for fixed \(P\), and on the varying intervals \(n\mu/W^2\) lies between \(A_N\) and \(QA_N\).
In both regimes \(\log(2n)=o(n\mu/W^2)\), and \(D(qO)D(gO)\le(qg)^2\) explains the sufficiency of polynomial bounds on \(q,g\).

I checked the lower bound in C933 v152 (9) for the required rational nonconstant points.
For a fixed centered lift, the columns of the cyclic matrix generate \(H_x\) modulo one and each row has squared norm \(E(x)\).
A vanishing primitive coefficient at prime length would make the rational coefficient polynomial a scalar multiple of \(\Phi_n\), forcing constancy.
The Fourier basis therefore gives rank at least \(n-1\).
In the finite image estimate, the row variance bound gives a sample of the larger columns with average bit error at most \(1/16\), so the retained entropy per sampled bit is at least \(\log 2-h(1/16)>0\).
For the small independent columns an invertible square restriction recovers the bits from the reduced vector and its rounding integers.
With \(L=\log(2B)\), the exponential moments at \(\pm64L\) bound the tail at integer level \(j\ge1\) by \(2e^{-31Lj}\).
The resulting entropy loss per row is at most \(2^{-24}/B\) against bit entropy at least \(2^{-12}/B\).
Taking the maximum of the two lower bounds for the same image gives the required absolute constant in the rank bound.

If \(Y\ne0\) and \(\mu E(x)\le C_0\) on a subsequence, \(B=\max(1,C_0/\mu)\) bounds the energy, \(B\mu\le\max(M_0,C_0)\), and \(\log(2B)\ll_{C_0}W\).
Thus (9) of v152 gives \(\log|H_x|\gg_{C_0,M_0}n\mu/W^2\), a contradiction.
For any representative with bounded \(\mu L(y)\), take a compatible lift by (3).
Since \(n\mu\to\infty\), the lower bound in (7) eventually rules out a constant first difference.
The first difference then has energy at most \(4L(y)\).
Its generated subgroup has order exactly \(|OY|\) even if \(\rho\) has a kernel on that subgroup.
The same contradiction proves divergence for every representative without transferring (12) to \(\pi Y\).

For shrinking monic irreducible units the separate result C933 v151 (1) covers every prime \(n\ge d\log^{22+\epsilon}(3d)\) for fixed \(\epsilon>0\).
The nonvanishing assumptions hold, and (6) with factor at most four transfers divergence in either direction, including empty minima.
A contradiction on a subsequence of every shrinking strict record sequence would rule out failure of the gap.
The candidate supplies no such construction and (21) leaves prescribed exceptional primes uncontrolled.

### Evidence and limits

I found the source evidence adequate at the stated uses.
I accept Mil22, Kea Books, Chapter 5, Lemma 5.9 and Theorem 5.10, pages 83–84, over the rationals, and Vou96, author manuscript v1, Section 1, Corollary 2, pages 1 and 3–4, for nonzero nontorsion roots of degree at least two.
I checked the local records for Smy71, printed page 169, and the discriminant inequality in Smy08, author preprint v2, Section 9 (33).
For the fixed input I checked the recorded statements of CZ05, arXiv v2, Proposition 2 (2.8), and the Baker–Wüstholz estimate in Wus02, Section 5, pages 5–6.
For a fixed nontorsion conjugate reduced to the closed unit disk, the nonzero logarithmic form with coefficients \(n,-2k\) at the nearest multiple of \(2\pi\) has coefficient height \(O(\log(2n))\).
The fixed degree and heights give the required logarithmic error in the signed resultant.
I used the local source inspections without reopening the publications or independently auditing their original proofs.

The SHA-256 digests of the first 12,705 bytes of v113 and 15,828 bytes of v152 match R2128 and R2252 respectively.
The first 22,856 bytes of v151 match the digest in both R2250 and R2251.
I used the established v151 prime theorem at its reviewed scope for the final comparison.
I checked the invoked arguments and interfaces of the other inputs at the scopes below.
I did not repeat the full chain of earlier proof reviews or perform formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v154 Statement](../../claims/Yin_C_G0933_v154.md#statement) | I checked the scope of the comparison and the two regimes for common inputs. |
| [Finding](#finding) | [C933 v154 Constant frequency](../../claims/Yin_C_G0933_v154.md#fourier) | I checked Fourier inversion, the integral image, all fibers, subgroup orders and (1)–(5). |
| [Finding](#finding) | [C933 v154 Differences](../../claims/Yin_C_G0933_v154.md#difference) | I checked attainment, empty minima, averaging, the ramified grid and (6)–(7) including period two. |
| [Finding](#finding) | [C933 v154 Simultaneous quotient](../../claims/Yin_C_G0933_v154.md#quotient) | I checked sign choices, the product kernel, the surjection and all torsion bounds in (8)–(10). |
| [Finding](#finding) | [C933 v154 Real coordinates](../../claims/Yin_C_G0933_v154.md#real) | I checked the common integral splitting and cyclicity of both equal additive factors in (11). |
| [Finding](#finding) | [C933 v154 Common input](../../claims/Yin_C_G0933_v154.md#relations) | I checked the projections in (12), the inverse images of the coefficient ideals and the kernel and image counts in (13). |
| [Finding](#finding) | [C933 v154 Scalar and general weights](../../claims/Yin_C_G0933_v154.md#scalars) | I checked (14)–(16), the generator condition and the example with bounded embeddings. |
| [Finding](#finding) | [C933 v154 Different inputs](../../claims/Yin_C_G0933_v154.md#different) | I checked the identity term, the unchanged numerator and the effect of using both signs. |
| [Finding](#finding) | [C933 v154 Aggregate estimate](../../claims/Yin_C_G0933_v154.md#aggregate) | I checked the powered polynomials, assignment of ordered pairs, both index comparisons and the full sum in (17)–(18). |
| [Finding](#finding) | [C933 v154 Earlier estimates](../../claims/Yin_C_G0933_v154.md#comparison) | I checked the stated distinctions among local weights, trace counts and ideal indices. |
| [Finding](#finding) | [C933 v154 Fixed polynomial](../../claims/Yin_C_G0933_v154.md#fixed) | I checked (19) over composite moduli and the quantifiers in (20). |
| [Finding](#finding) | [C933 v154 Varying polynomials](../../claims/Yin_C_G0933_v154.md#range) | I checked the exceptional fractions, order estimates, uniformity in the relation and both record scales in (21). |
| [Finding](#finding) | [C933 v154 Consequences](../../claims/Yin_C_G0933_v154.md#consequences) | I checked the generator bounds, (22), both energy contradictions, the comparison with v151 and the conditional record implication. |
| [Finding](#finding) | [G0001 Individual question](../../tasks/Yin_T_G0001_v1.md#contract) | I compared the claimed scope with the unrestricted positive logarithmic gap. |
| [Finding](#finding) | [G0002 Joint question](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the total measure, multiplicities, leading coefficient and scope of the original alternatives. |
| [Finding](#finding) | [C933 v113 Periodic group](../../claims/Yin_C_G0933_v113.md#statement) | I matched the direction of the shift and the definition of the generated subgroup. |
| [Finding](#finding) | [C933 v151 Energy and prime theorem](../../claims/Yin_C_G0933_v151.md#statement) | I checked the squared distance, nonconstant minimum, empty convention and all prime periods in (1). |
| [Finding](#finding) | [Mil22 Cyclotomic degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the rational irreducibility and degree used in inversion, the real trace basis and the primitive rank bound. |
| [Finding](#finding) | [C933 v127 Constant quotient](../../claims/Yin_C_G0933_v127.md#quotient) | I checked the comparison with the earlier kernel of the difference on odd cycles. |
| [Finding](#finding) | [C933 v127 Trace polynomial](../../claims/Yin_C_G0933_v127.md#sine) | I checked the recurrence and the centered cyclotomic identity for odd prime periods. |
| [Finding](#finding) | [C231 v1 Powered roots](../../claims/Yin_C_G0231_v1.md#statement) | I checked the domain and multiplicities of part A. |
| [Finding](#finding) | [C231 v1 Embedding fibers](../../claims/Yin_C_G0231_v1.md#powered-order-index) | I checked the retained formula (1) including loss of degree under powering. |
| [Finding](#finding) | [C933 v5 Signed congruence](../../claims/Yin_C_G0933_v5.md#relations) | I checked that the pigeonhole proof of (4) works for every unit residue. |
| [Finding](#finding) | [C919 v1 Finite resultant ring](../../claims/Yin_C_G0919_v1.md#finite-quotient) | I checked the determinant index and its quotient by each cyclotomic polynomial. |
| [Finding](#finding) | [C919 v1 Product of indices](../../claims/Yin_C_G0919_v1.md#interval) | I checked (3) on the distinct prime orders assigned to each ordered pair. |
| [Finding](#finding) | [L462 v54 Cyclotomic resultants](../../ledger/Yin_L_G0462_v54.md#cyclotomic-clearing) | I checked the unit resultant case for different prime orders by reduction in each characteristic. |
| [Finding](#finding) | [C933 v6 Overlap bound](../../claims/Yin_C_G0933_v6.md#overlap) | I checked the second inequality of (11) and the separate role of the count of distinct traces. |
| [Finding](#finding) | [C345 v707 Product discriminant](../../claims/Yin_C_G0345_v707.md#resultants) | I checked the Vandermonde estimate at the actual total degree of two coprime squarefree factors. |
| [Finding](#finding) | [Smy08 Discriminant bound](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the local record of (33) and its multiplicative measure normalization. |
| [Finding](#finding) | [C933 v5 Primitive weight](../../claims/Yin_C_G0933_v5.md#statement) | I checked the earlier restriction to large local degrees at a single order. |
| [Finding](#finding) | [C933 v5 Frobenius sum](../../claims/Yin_C_G0933_v5.md#sum) | I checked the earlier reciprocal order weights for the comparison only. |
| [Finding](#finding) | [C933 v4 Conjugate units](../../claims/Yin_C_G0933_v4.md#statement) | I checked the comparison with the normalized common ideal of two unit differences. |
| [Finding](#finding) | [C899 v5 Common modulus](../../claims/Yin_C_G0899_v5.md#statement) | I matched the reciprocal specialization of (1) and the all-prime limit at fixed input. |
| [Finding](#finding) | [C899 v5 Local maxima](../../claims/Yin_C_G0899_v5.md#local) | I checked the trace norm, simultaneous maximum, divisibility and local loss estimate. |
| [Finding](#finding) | [C899 v5 Fixed conjugates](../../claims/Yin_C_G0899_v5.md#overlap) | I checked the independent pairs, the nontrivial torsion twist and the fixed number of pairs. |
| [Finding](#finding) | [C899 v5 Selected common modulus result](../../claims/Yin_C_G0899_v5.md#decision-common-root-modulus-reviewed) | I checked that the selected decision covers the fixed reciprocal rate and the inputs used for it. |
| [Finding](#finding) | [R1114 v80 Fixed modulus review](Yin_R_G1114_v80.md#common-root-modulus-review) | I checked the prior coverage of the trace convention, local weights and dependence of the threshold on the base. |
| [Finding](#finding) | [L462 v42 Signed resultant](../../ledger/Yin_L_G0462_v42.md#substitution) | I checked (2) at the positive sign and prime exponent for the fixed monic irreducible polynomial. |
| [Finding](#finding) | [L462 v35 Root distances](../../ledger/Yin_L_G0462_v35.md#middle-span) | I checked the normalized root estimate used in the fixed resultant. |
| [Finding](#finding) | [C895 v2 Logarithmic form](../../claims/Yin_C_G0895_v2.md#circle) | I checked the nonzero form, branch choice and the error for fixed degree and height. |
| [Finding](#finding) | [C336 v3 Inversion](../../claims/Yin_C_G0336_v3.md#distances) | I checked the exterior factor and the reduction to distances inside the closed disk. |
| [Finding](#finding) | [Wus02 Baker–Wüstholz bound](../literature/Wus02/Yin_U001.md#logarithmic-form) | I checked the two logarithms and the coefficient height in the fixed input. |
| [Finding](#finding) | [CZ05 Unit differences](../literature/CZ05/Yin_U001.md#cz05-u001) | I checked the scope of the source inspection selected in C899 v5. |
| [Finding](#finding) | [CZ05 Independent powers](../literature/CZ05/Yin_U001.md#s-unit-gcd) | I checked Proposition 2, the finite place normalization and the fixed field restriction. |
| [Finding](#finding) | [C933 v76 Earlier trace modulus](../../claims/Yin_C_G0933_v76.md#modulus) | I checked the comparison with the two coordinates over a maximizing common modulus. |
| [Finding](#finding) | [C219 v9 Prime count](../../claims/Yin_C_G0219_v9.md#selection) | I checked the elementary lower count on a sufficiently large fixed ratio interval. |
| [Finding](#finding) | [C933 v113 Group order](../../claims/Yin_C_G0933_v113.md#order) | I checked (6)–(7), the exclusion of at most one prime per root and the comparison near zero. |
| [Finding](#finding) | [R2128 v1 Order review](Yin_R_G2128_v1.md#finding) | I matched the reviewed bytes and the scope of the angular and radial estimates. |
| [Finding](#finding) | [C933 v35 Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, the unit and reciprocity reductions and the implication of failure of the unrestricted gap. |
| [Finding](#finding) | [Smy71 Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the extent of the primary inspection and the scope of the coefficient lemma qualification. |
| [Finding](#finding) | [Smy71 Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on monic irreducible record polynomials. |
| [Finding](#finding) | [Vou96 Voutier bound](../literature/Vou96/Yin_U001.md#height) | I checked the degree, nontorsion hypothesis, strict inequality and total measure in Corollary 2. |
| [Finding](#finding) | [C933 v152 Finite image bound](../../claims/Yin_C_G0933_v152.md#statement) | I checked the rational lift, rank and energy hypotheses and the quantifier on the real bound in (1). |
| [Finding](#finding) | [C933 v152 Finite image](../../claims/Yin_C_G0933_v152.md#image) | I checked the row norm and the entropy estimate on the support. |
| [Finding](#finding) | [C933 v152 Larger columns](../../claims/Yin_C_G0933_v152.md#decoding) | I checked the average bit error and entropy bound for the selected columns. |
| [Finding](#finding) | [C933 v152 Small columns](../../claims/Yin_C_G0933_v152.md#rounding) | I checked the square restriction, exponential tail and entropy cost of rounding. |
| [Finding](#finding) | [C933 v152 Real rank](../../claims/Yin_C_G0933_v152.md#combination) | I checked the combination on one image and the cyclic matrix specialization. |
| [Finding](#finding) | [Li26 Entropy convention](../literature/Li26/Yin_U001.md#li26-positive-order-comparison) | I checked only the Shannon definition with natural logarithms. |
| [Finding](#finding) | [C933 v76 Finite entropy identities](../../claims/Yin_C_G0933_v76.md#masked) | I checked (15), the chain rule and the effect of conditioning used in v152. |
| [Finding](#finding) | [C933 v152 Primitive coefficient](../../claims/Yin_C_G0933_v152.md#primitive) | I checked the rank estimate and both applications of (9) with the required energy parameter. |
| [Finding](#finding) | [C933 v152 Prime specialization](../../claims/Yin_C_G0933_v152.md#prime) | I checked the exclusion of constant lifts from the rank argument for nonconstant points. |
| [Finding](#finding) | [R2252 v1 Rank review](Yin_R_G2252_v1.md#finding) | I matched the reviewed bytes and the independent coverage of (9) at prime periods. |
| [Finding](#finding) | [C933 v151 Prime conclusion](../../claims/Yin_C_G0933_v151.md#prime) | I checked the prime specialization and the final implication for the nonconstant minimum. |
| [Finding](#finding) | [R2250 v1 Prime theorem review](Yin_R_G2250_v1.md#finding) | I matched the reviewed bytes and the coverage of the prime theorem used in the final comparison. |
| [Finding](#finding) | [R2251 v1 Second prime theorem review](Yin_R_G2251_v1.md#finding) | I matched the same mathematical input and checked the period threshold and nonconstant point restriction. |
