---
author: Yin
---
# Independent whole-proof review of the common decoder on many Witt lifts

<a id="finding"></a>
## Whole-proof finding

**Pass for (3) under (1)–(2) and for the stated conditional examples.**
The proof gives at most \(20r(9C/\rho)^f/(\zeta a)\) successful targets.
I found no unresolved mathematical dependency or source issue at the uses below.
This finding supports a separate adoption of the [fixed statement and proof](../../claims/Yin_C_G0928_v22.md#statement).
It makes no Claim or Task decision.

At `2026-12-13T14:05` UTC I reached this finding for Yin as an independent Codex reviewer outside proof development, with no proposer discussion.
I inspected all 229 lines of v22, SHA-256 `9174AAD6BFFC463568F5237D7483BF2E0DD6B3E057D7D797A4050CE99A24F2B5`.
The explicit `#limits` anchor and the heading `## Limits` give the same identifier, so the final section is bound by this fixed file and lines 222–229.
I formed my findings from the candidate, the actual mathematical inputs and original source passages before consulting prior findings.
I then compared the relevant arguments and bindings in [R1674](Yin_R_G1674_v1.md#finding), [R1671](Yin_R_G1671_v1.md#finding) and [R1781](Yin_R_G1781_v1.md#finding).
The first 357, 269 and 290 lines of v4, v11 and v20 respectively reproduce their reviewed hashes.
I checked the interfaces below directly, without relying on a verdict for another theorem.

### Fixed data and quantifiers

From v20 through (1) we need the finite ordered list, positive sizes \(1\le a\le r\), doubling heights, row bound and nonempty finite menus of nonzero integral \(r\times a\) matrices with both norm bounds.
Here \(S_j=S_{j,1}\) and \(D_j\) concatenates the columns of \(S_j-S_{j,l}\) for \(l\ne1\).
The norms are maximum entry norms over \(\mathbb Q\), with natural logs and \(|q|_q=q^{-1}\).
Any zero-width difference imposes no equations, although a singleton menu cannot satisfy the strict saving by the product formula on a nonzero entry.
The aspect bound can be taken to be \(r/a\).
No endomorphism condition or counting conclusion of v20 enters.

For \(s\ge2,\ f\ge1,\ C\ge1,\ 0<\rho,\zeta\le1\), the lower threshold \(32C/\zeta\) for \(k,H_1\) is independent of \(f,r/a\).
The integer \(T\ge4sf/\rho\), integral labels with \(\|z_j\|_\infty\le\exp(2H_j/k)\), heights and probes are fixed before the primes.
For each successful \(i\) separately, at arbitrarily large \(p\) one formal matrix over \(\mathbb F_p\) of weighted degree at most \(CTP\) must work on all the specified sets through \(i\), including its own.
The sets and matrix may change with \(p\).
The value rank is that of the product \(G(\widehat z_i)S_i\) after reducing the probes modulo \(p\).
The proof allows any number of rows compatible with that rank.

### Witt operations and interpolation

For \(j\ge1\) in the v4 ghost recursion, the \(j\)-th input ghost differs from the preceding ghost with variables raised to \(p\) by \(p^j X_j\).
This congruence persists under the ring operations.
For an earlier integral output slot \(A_t\), substitution of \(p\)-th powers agrees with \(A_t^p\) modulo \(p\).
Raising to \(p^{j-1-t}\) gains \(j-1-t\) powers of \(p\) by the binomial theorem, so the term with factor \(p^t\) agrees modulo \(p^j\).
This proves integrality inductively, and the triangular ghost identities over \(\mathbb Q\) give polynomial identities before reduction.
Slot \(j\) of a sum is homogeneous of weight \(p^j\) with current terms \(X_j+Y_j\) and a carry in earlier slots only.
Products are separately homogeneous of that weight.
The ghosts of \(pX\) and the shift of the slotwise \(p\)-th powers differ by \(p^{j+1}X_j\) at \(j\).
The same powering estimate applied to earlier slots therefore gives equality of the slots modulo \(p\).
Iterating on the unit gives order \(p^s\), proving the integer isomorphism by cardinality and ordinary reduction at the base.

The multiplicities are orders in formal Taylor expansions, valid also in small characteristic.
In one variable the distinct root factors with their multiplicities divide the polynomial together.
For \(f>1\), a nonzero Taylor coefficient of order \(m\) of the leading coefficient at the chosen prefix produces a univariate polynomial of exact degree \(t\).
Its first surviving term at a last coordinate gives a term of the full expansion of degree \(m\) plus that term's order.
The sum over the last coordinate is at most \(pm+t\).
Induction using degree at most \(d_0-t\) gives \(p(d_0-t)p^{f-2}+tp^{f-1}=d_0p^{f-1}\).
Thus vanishing through \(b\) on strictly more than \(d_0p^{f-1}/(b+1)\) points forces zero.
The resulting linear map has a left inverse over the field, which remains a left inverse over any coefficient algebra.

At length \(e\), work over the quotient of \(\mathbb F_p[\Xi]\) by monomials of weight greater than \((L-b)P_e\).
For \(|\alpha|\le b\), a surviving lower monomial times \(V^\alpha\) has weight at most \(LP_e\), including equality.
The strict index hypothesis kills these coefficients for each good extension, with zero entries having infinite index.
They test the same polynomial \(A(w+\Xi,Y+C_w(\Xi))D_j\) at each such \(y\).
Its total \(Y\)-degree is at most \(\lfloor CT\rfloor=d_0\) because each last variable costs \(P_e\).
The left inverse applies even with nilpotents in the quotient.
Translation by the common carry is an automorphism in \(Y\) with inverse translation by its negative, regardless of its lowest weight.
Comparing coefficients after undoing it proves (4) simultaneously for every \(\gamma\).

### Frobenius, target rank and the number of lifts

Equation (5) takes place back in the polynomial ring over \(\mathbb F_p\).
Splitting each exponent uniquely as \(I_v+pJ_v\) gives the expansion, with the weight of the quotient monomial at most \(CTP_e/p\).
Frobenius fixes both scalar coefficients and the reduced entries of \(D_j\), so right multiplication gives exactly the powers of \(B_{\gamma I}D_j\).

Modulo the individual \(\Xi_v^p\), all translated \(p\)-th powers lose their nonconstant increment terms.
The triangular change to the ordinary slot differences has diagonal one and zero constant term in the increments, as does its inverse.
By Frobenius the \(p\)-th powers of the new increments belong to the truncation ideal in each direction, so the change descends to an automorphism.
The subsequent ordinary shifts by \(X\) need only give an invertible triangular change of basis on the exponent box.
Consequently the inverse coefficient matrix is polynomial over \(\mathbb F_p[X]\), and the largest derivative weight used is \(f(p-1)\sum_{u=0}^{e-2}p^u=f(P_e-1)\).

In v4 (3), associativity and homogeneity make every contributing derivative weight the sum of the two input weights.
Convolution with polynomial multipliers cannot lower the resulting index bound.
Thus each extracted power has index strictly greater than \((L-b)P_e-f(P_e-1)\).
Here the translated power is in a polynomial ring over the field, so its index is \(p\) times the original index, including infinity for zero.
Division gives the strict lower bound \((L-b-f)P_{e-1}+f/p\), more than needed for (6).
No Frobenius root in the earlier truncated ring is required.

For every lift, including unmarked ones,
\[
 A(w,y)=\sum_{\gamma,I}y^\gamma w^I B_{\gamma I}(w)
\]
since all the coordinates and evaluated entries lie in \(\mathbb F_p\).
For a fixed decoder the stack is independent of \(j,w,y\), and its row span at the truncation contains the old value rows.
Right multiplication by \(S_i\) preserves the inclusion, so the output rank stays \(a\) along the distinguished lift even if that lift is absent from \(\mathcal L_i\).

If the base were unmarked, counting leaves below edges from unmarked parents to marked children costs at most
\[
 p^{f(e-2)}\frac{d_0p^{f-1}}{b+1}p^{f(s-e)}
   =\frac{d_0}{b+1}p^{f(s-1)-1}
\]
per level, also for the single step when \(s=2\).
Every marked leaf is counted at least once, so summing over the \(s-1\) levels contradicts the strict inequality in (2).
A fraction \(\delta>0\) of all lifts suffices for (2) once \(p>(s-1)d_0/((b+1)\delta)\), including \(\delta=1\).
This concerns cardinality alone.
With the stated floor for \(b\), \((s-1)b\le\rho T/4\) and \((s-1)f\le\rho T/4\).
Every normalized cutoff is at least \(\rho T-(s-1)(b+f)\ge\rho T/2>0\).
At length one this gives ordinary degree at most \(d_0\) and vanishing through \(h=\lfloor\rho T/2\rfloor\) after multiplication by each prescribed difference.

### Ordinary ranks and the determinant

On the ordered sublist of successes, let \(E_i\) stack the scalar difference equations through \(i\) and \(O_i\) be the output equations at \(i\) alone.
These act on \(rQ\) coefficients with \(n=d_0+h,\ Q=\binom{n+f}{f}\) and \(J=\binom{h+f}{f}\).
Removing other indices only drops constraints, even for repeated tuples.
Rank-nullity gives the extra rank \(c_i=\dim O_i(\ker E_i)\).

At a witnessing prime select \(a\) rows whose output at the base is invertible.
Their output matrix in \(\mathbb F_p[\Delta]/(\Delta_1,\ldots,\Delta_f)^{h+1}\) has unit determinant since its constant term is nonzero and the augmentation ideal is nilpotent.
Multiplying any desired row of jets by the inverse gives multiplier jets represented by polynomials of degree at most \(h\) in \(X-z_i\).
The resulting combination has degree at most \(n\), and each prefix difference still vanishes in its own truncated ring by the ideal property.
This gives all \(aJ\) dimensions without the identity jet used in v11.
For each of \(E_i\) and its stack with \(O_i\), a nonzero maximal minor survives outside finitely many primes and all larger minors vanish identically.
Rank zero persists automatically.
The two fixed integral ranks thus give \(c_i=aJ\) over \(\mathbb Q\) using only that target's unbounded prime set.
No lifted decoder coefficients enter the determinant.

A monomial \(X^\nu\) contributes the integral factor \(\binom{\nu}{\alpha}z_j^{\nu-\alpha}\) for \(\alpha\le\nu\), zero otherwise.
Its modulus is at most one at finite places and at most \(2^n\exp(2nH_j/k)\) at infinity.
The \(rQ\) entries therefore cost the stated extra Euclidean factor.
Indeed \(n\le2CT,\ f\le T/4,\ Q\le2^{n+f}\) give
\[
 \tfrac12\log Q+n\log2\le(25/8)CT\log2\le4CT\le\zeta TH_j/8 .
\]
The bounds on \(\log r\) and \(k\) give \(\tfrac12\log r,\,2nH_j/k\le\zeta TH_j/8\) separately.
The total is at most \(3\zeta TH_j/8\), within the allowance \(\zeta TH_j/2\) of v20.

Retain a nested basis of actual difference rows, adding \(e_j\) at \(j\).
Adjoin \(c_i\) output rows temporarily and select a nonsingular square minor.
Replacing all output rows by those for another alternative adds rational combinations of retained difference rows, including those from \(i\), even after column restriction.
Thus the same nonzero integer determinant admits a minimizing alternative at every place.
The replacement rows themselves are integral.
At \(q\) the determinant has modulus at most \((\min_l\|S_{i,l}\|_q)^{c_i}\) by the ultrametric inequality.
At infinity use the product of Euclidean lengths by orthogonalization, charging each difference at most \(3TH_j+\zeta TH_j/2+\log2\le5TH_j\) in the logarithm.
Since each finite menu consists of nonzero integral matrices, its minimum log norm vanishes at all but finitely many primes.
Prime factorization and the assumed saving yield
\[
 0\le 5T\sum_{j\le i}e_jH_j-(\zeta/2)TH_i c_i .
\]
Dividing by \(TH_i\), summing and using \(\sum_{i\ge j}H_j/H_i\le2\) and \(\sum e_j\le rQ\) gives \(\sum c_i\le20rQ/\zeta\).
Each factor \((n+t)/(h+t)\), \(1\le t\le f\), of \(Q/J\) is at most \((n+f)/(h+1)\le9C/\rho\) since \(n+f\le9CT/4\) and \(h+1>\rho T/2\).
This gives (3), including the empty sublist.

### The two actions

For a nontrivial finite \(p\)-group the class equation gives a nontrivial centre, hence a central element \(c\) of order \(p\) by taking a power.
On any nonzero module in characteristic \(p\), \((c-I)^p=0\) gives a nonzero stable kernel on which the quotient by \(\langle c\rangle\) acts.
Induction from the trivial group yields a fixed vector without assuming simplicity on restriction.
For a normal subgroup the fixed space is ambient-stable, hence all of an ambient simple module.
This passes to direct sums and to right actions by inversion.

For the additive action, \(M^{p^s}=I\) implies \((M-I)^{p^s}=0\).
Nilpotence in dimension \(r<p\) gives \((M-I)^r=0\), hence \(M^p=I\) even without semisimplicity.
The integer isomorphism identifies the base kernel with the \(p\)-multiples, so \(R_t=I\) there.
These translations connect all lifts of one base and leave the formal increment unchanged.

For \(f=nu,\ 1\le u<n\), a nonzero integral maximal minor per label ensures full column rank at all sufficiently large primes.
In \(SL_n(\mathbb Z/p^s\mathbb Z)\) the normal kernel \(K\) has successive quotients embedding by \(I+p^tA\mapsto A\bmod p\) into the additive matrix group for \(1\le t<s\).
Thus \(K\) is a \(p\)-group.
Complete the two lifted column sets to \(A,B\) with the same additional columns modulo \(p\).
Both determinants are units, and scaling one spare column of \(B\) by \(\det A/\det B\equiv1\bmod p\) gives \(B'\) with \(B'A^{-1}\in K\) carrying the first lift to the second.
For square invertible bases there is no spare column, and multiplying one column by \(1+p\) gives another lift with different determinant outside that orbit.

Image preservation over the residue field gives \(R_gD_j=D_jB_{gj}\) by choosing column preimages, regardless of dependencies between columns.
A semisimple ambient action in characteristic \(p\) is trivial on \(K\) by the preceding argument.
With formal covariance, for a seed lift \(x\) we have
\[
 G(gx+\Delta)D_j=L_gG(x+g^{-1}\Delta)D_j B_{gj}.
\]
Witt distributivity and separate homogeneity make slot \(t\) of the increment substitution homogeneous of weight \(p^t\) or zero, also for the inverse substitution.
Thus the required difference jets propagate from one seed per label to every lift.
Neither action by itself produces the seed jets, the target rank or the degree bound.
Pointwise equality cannot replace the polynomial identity.
For instance at length two with slots \(X,Y\), the scalar polynomial \((X^p-X)Y^T\) vanishes on all \(\mathbb F_p\)-points but has indices \(Tp+1\) at \((0,0)\) and \(1\) at \((0,1)\).
This distinction occurs even with \(f=1,\ \rho=1,\ C=2,\ T\ge8\), since the degree is \((T+1)p\).

### Source completeness and limits

I checked [DKSS09](https://www.cs.princeton.edu/~zdvir/papers/DKSS09.pdf#page=9), 11 May 2009, Definitions 2–3 and §2.4, Lemma 8 with its induction on pp. 9–10.
Its Hasse coefficients and finite grid specialize to \(\mathbb F_p^f\) with degree \(d_0\).
The local proof chooses the leading Taylor coefficient nonzero at the actual prefix, ensuring exact univariate degree after specialization.
I checked the statements of [Web16](https://www-users.cse.umn.edu/~webb/RepBook/RepBookLatex.pdf#page=95), 23 February 2016, Proposition 6.2.1 and Corollary 6.2.2, printed pp. 88–89.
Every normal \(p\)-subgroup lies in the common kernel there.
The local argument proves the needed direction and requires no splitting field.
The two citations match the results used, and both steps have complete local proofs.

I checked the retained [Ope26l edition](../literature/Ope26l/readme.md) of 11 December 2026 at §§2.1–2.3, pp. 9–12, and the Frobenius extraction in §3.3, Lemma 3.4, pp. 15–16, underlying v4.
Theorem 2.1, (2.1)–(2.2), uses integer lifts, all-label differences and an identity jet at the target, with common certificate places for the targets.
It imposes no many-lift test.
The [source unit](../literature/Ope26l/Yin_U001.md#ope26l-u001) gives context.
The external obstruction theorem and the full projection theorem of v4 are unnecessary.
The [strategy](../../strategies/Yin_S_G0015.md#witt-jet-decoding) motivates the question.
Allowing separate decoders on separate lifts gives no guarantee of a common polynomial for interpolation.
This is a mathematical review without proof-assistant verification.
It covers no later candidate, whole external work or completion of the [individual](../../tasks/Yin_T_G0001_v1.md#contract) or [joint](../../tasks/Yin_T_G0002_v1.md#contract) Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v22 Statement](../../claims/Yin_C_G0928_v22.md#statement) | Entire bound (3), scope of (1)–(2), dimension and aspect dependence, full and positive fractions of lifts. |
| [Finding](#finding) | [v22 Data](../../claims/Yin_C_G0928_v22.md#data) | All parameters, sizes, norms, fixed input order, target rank and common decoder on each prefix at its own primes. |
| [Finding](#finding) | [v22 Interpolation](../../claims/Yin_C_G0928_v22.md#interpolation) | Multiplicity proof and source, split injectivity, translated quotient, carry and all coefficients in (4). |
| [Finding](#finding) | [v22 Shortening](../../claims/Yin_C_G0928_v22.md#shortening) | Equations (5)–(6), polynomial bases, Frobenius and reduction of differences, strict loss and value rows at arbitrary lifts. |
| [Finding](#finding) | [v22 Lift count](../../claims/Yin_C_G0928_v22.md#count) | All levels, strict threshold, simultaneous stacking, floors, final degree and inclusive ordinary jets. |
| [Finding](#finding) | [v22 Ranks and determinant](../../claims/Yin_C_G0928_v22.md#ranks) | Truncated inverse, prefix gains, descent of both ranks, row lengths, placewise replacement and every constant in (3). |
| [Finding](#finding) | [v22 Actions](../../claims/Yin_C_G0928_v22.md#actions) | Normal subgroups and attribution, additive and special linear actions, transitivity, image preservation and formal jet propagation. |
| [Finding](#finding) | [v22 Complete proof including Limits](../../claims/Yin_C_G0928_v22.md) | Entire fixed text through line 229, including `#limits` at lines 222–229 on the original model, square determinant, common polynomial and scope relative to Lehmer. |
| [Finding](#finding) | [v20 Data](../../claims/Yin_C_G0928_v20.md#data) | Definitions and hypotheses through v20 (1) with integral labels only. |
| [Finding](#finding) | [v20 Determinant](../../claims/Yin_C_G0928_v20.md#charge) | General integral row tests through the summation bound, independently checked without the endomorphism theorem. |
| [Finding](#finding) | [v4 Witt laws](../../claims/Yin_C_G0928_v4.md#witt) | Ghost recursion, integer map, triangular addition, truncation and separate homogeneity. |
| [Finding](#finding) | [v4 Derivatives](../../claims/Yin_C_G0928_v4.md#derivatives) | Formal translation, index, convolution and composition (3) for polynomials. |
| [Finding](#finding) | [v4 Shortening](../../claims/Yin_C_G0928_v4.md#shortening) | Residue decomposition, truncated bases and derivative weight used in v22, without the powered projection bounds. |
| [Finding](#finding) | [v11 Ranks](../../claims/Yin_C_G0928_v11.md#ranks) | Ordinary testing maps, kernel rank and persistence under reduction with the v22 degree and order. |
| [Finding](#finding) | [v11 Determinant](../../claims/Yin_C_G0928_v11.md#determinant) | Minor invariance, integral Taylor estimates, product formula (10), summation and ratio with v22 parameters. |
