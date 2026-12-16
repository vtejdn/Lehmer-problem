---
author: Yin
---

# Joint Laurent collisions and the conditional double root test in C933 v84

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-16T02:54 UTC I found the full [theorem](../../claims/Yin_C_G0933_v84.md#statement) and [corollary](../../claims/Yin_C_G0933_v84.md#test) supported, including (1)–(13), the prescribed residues, both cutoffs and the order of limits.
For each admissible polynomial of total logarithmic measure \(0<\mu\le1/5\), the conditional cost per \(H\) has lower limit at least \(\mu/2\).
Consequently the proposed transfer fails eventually at every such input.
The class contains Lehmer's polynomial.
This settles the negation of the proposed mechanism and leaves both alternatives of the unrestricted Lehmer problem open.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, development briefing or author defense.
I received the fixed input, digest, Task and allocation context and questions for independent review.
Before inspecting v84 I verified working-file SHA-256 `4A82A637680430C50B482E56182AC24F264F076F40B7F2F4CB2AD5D8D006DC8E` for the 23,570 bytes on lines 1–387 before any decision append.
I read the governing rules and Task materials, then the candidate, mathematical inputs and applicable source passages.
I used v83 only to identify the event and the two quantified alternatives.
I formed my first findings before opening prior project verdicts, then checked the relevant decisions, findings, relationships, bindings and further source evidence.
No local `mathematics/erratum.md` or relevant pending objection was present.
This review makes no adoption or completion decision and claims no proof-assistant verification.

### Arithmetic observations and the support count

By reciprocity and monicity every root is an algebraic unit, and by irreducibility in characteristic zero every root is simple.
The operator \((X\,d/dX)^s\) of order \(s\) has leading ordinary derivative coefficient \(X^s\), nonzero at every root.
Clearing Laurent powers preserves multiplicity, and the rational coefficients propagate vanishing at \(\alpha\) to its whole orbit.
Thus the first \(e\) field values determine the full residue modulo \(P^e\), and each separate evaluation of \(G_a\) determines its residue modulo \(P\).
The columns use the whole rational power basis before projecting.
For fixed \(d\), the retained positions eventually contain \(d+1\) consecutive indices since otherwise each disjoint block of that size would have an omission.
In such a block the first \(d\) order-zero columns form a basis by invertibility of the starting power, and the next column gives all coefficients of \(P\) in the resulting relation.
No detection by a deficient rational observation of the coefficients is assumed.

In the grid argument the difference in a complex cell has modulus at most \(\sqrt2/3<1\).
Together with the real cells this excludes any nonzero integral difference by its norm.
The derivative radii give exponent \(2\mu H\) for each order because the logarithms of the radii count both members of each off-circle reciprocal pair, with complex places counted twice.
The integer \(Q_H\) clears all nonzero shifted indices, including negative ones, and the omitted term at zero needs no denominator.
For \(Q_HG_a\), inversion supplies the discarded interior coordinates exactly.
The exterior radius contributes \(\mu H/a\) in the logarithmic count, and the bounded shift, polynomial growth of the weights, unit-circle coordinates and \(d\log Q_H\) together contribute \(o(H)\) under (1).

In (6), writing \(n=-|n|\) reverses the signs of both the monomial difference and the denominator relative to the positive index.
For \(k=|n|/b\) the trace error is twice the interior sum plus the circle sum, of modulus at most \(2d\).
There are at most polynomially many terms with polynomially bounded coefficients.
Fixing the field value of \(G_a\) fixes its exterior sum and puts \(B_a\) in an interval of polynomial length on the mesh \(Q_H^{-1}\mathbb Z\).
The finitely many scalars therefore add only \(o(H)\) to the logarithmic count even if all are observed.
Equality of the full observations implies every requested linear equality.
Cauchy–Schwarz on the point masses gives the reciprocal support lower bound for collision probability, hence the limsup in (3).

### The two bounds for an ordered column

A common integer scaling preserves the real prefix relations and any specified residue target fixes the field coordinates.
An impossible target has probability zero.
Conditioning on the second word reduces the first bound of (7) to v70 (3) for an arbitrary atom, with pivot cost \(\tfrac12\log(9/(2\pi))>1/500\).
For the second bound the difference digit has characteristic function \((1+\cos(2\pi t))/2=\cos^2(\pi t)\).
Integration against the target character and removal of its phase therefore give an upper bound for every mass.

The right inverse for the transposed pivot matrix and a common period for the rational coordinates in v70 (8) give equal-weight unit cubes, even for a nonsaturated pivot lattice.
With coefficient \(a_0=\pi^2\), the squared cosines at the pivots are bounded by the centered Gaussian on a cube by integrating the tangent inequality.
Its normalization costs \(\tfrac12\log\pi>12/25\) per pivot.
The identity block of future pivots contributes nothing to the least norm solution because the earlier columns and the current nonpivot vanish on those coordinates.
With \(W'=W+uu^{\mathsf T}\), the update gives \(p=u^{\mathsf T}(W')^{-1}u=1-e^{-2s}\).
The density ratio under the center shift \(x(W')^{-1}u\) is \(e^{-s}\exp(a_0(t^2-2xt+px^2))\) for centered scalar \(t\).
At rank zero or a zero column no positive cost is required.
The measurable choices of offset and the nonnegative sums of translated densities permit successive integration by Tonelli.

For \(0<s\le1/500\) we have \(p<1/16\).
At absolute offset at least \(1/6\), each term in the original shifted sum after removing \(e^{-s}\) decreases as the coefficient goes from \(9/2\) to \(\pi^2\).
The estimate below one in v70 (13) therefore persists.
At smaller offsets the central interval of radius \(1/3\) stays in the centered half-period.
Its mass is at most \(e^{-s}\).
On the two tails starting at \(\pm j/3\), the exponent at the inner endpoint is \(-a_0j^2(1-p)/(9p)\) and is maximal there for the indicated shift.
Thus v70 (14) applies with loss at most \(3e^{-x}\), \(x=1/(2(e^{2s}-1))\).
For \(x>100\) the derivative \(3(4x^2+2x)e^{-x}\) of the loss in \(s\) is below \(1/5\), by decrease in \(x\) and evaluation at 100.
Since the loss tends to zero at zero, \(F(s)\ge4s/5\).
For the original clipped cost I also checked v70 (12) at \(p=1/16\), where \((15/16)(34/33)^2<(499/500)^2\), and the derivative bound \(720e^{-15/2}<1/2\) throughout the remaining small-\(p\) range.

For \(A>0\), unfolding on one period gives the coefficient \(\sqrt{\pi/A}\,e^{-\pi^2k^2/A}\) at frequency \(k\) by the Gaussian transform.
The transform with phase \(2\pi iwt\) satisfies \(G'(w)=-2\pi^2wG(w)/A\) by integration by parts and \(G(0)=\sqrt{\pi/A}\).
Gaussian decay justifies unfolding and absolute convergence.
Positive coefficients give the maximum at zero shift.
At \(A=A_s=\pi^2 e^{-2s}\), the maximal mass after including \(e^{-s}\) is \(\pi^{-1/2}\sum_{k\in\mathbb Z} e^{-e^{2s}k^2}\), decreasing in \(s\).

On the entire interval \([1/500,3/5]\), \(A_s>2.9\) and \(j^2\ge1+3(j-1)\) for \(j\ge1\).
Thus the logarithmic loss from the original sum is at most \(2e^{-A_s}/(1-e^{-3A_s})\le2.01e^{-A_s}\).
The sign of the logarithmic derivative of \(2.01e^{-A_s}/s\) is the sign of \(2sA_s-1\).
The product \(2sA_s\) starts below one, increases to \(s=1/2\) and then decreases to a value above \(1.2\cdot2.9>1\).
The sole interior critical point of the ratio is a minimum.
The endpoint ratios are below \(1005/6000\) and \(2.01/(0.6\cdot18)\), both less than \(1/5\).
I checked the constants with rational arithmetic.
The degree-nine exponential sum at \(9.7\) exceeds \(6000\) and the degree-eight sum at \(2.9\) exceeds \(18\).
At \(1.2\) the sum through degree six plus the degree-seven term divided by \(1-1.2/8\) is below \(10/3\).
Together with \(\pi>3.14\) and \(e^{1/250}\le250/249\) these give both stated lower bounds for \(A_s\).
Monotonicity of the maximal mass extends the cost at \(3/5\) to larger \(s\), completing (7).

### Projection and the first divisor

After conditioning on the bounded central interval, any fixed target merely shifts.
Filling \(r_H=o(H)\) omissions keeps the previous target with probability at least \(2^{-r_H}\) times its former mass, since every added digit vanishes with probability \(1/2\).
Consequently an upper bound after filling loses at most \(r_H\log 2\) in the original negative logarithm.
This argument uses no small denominator hypothesis.

Every real relation survives the complex projection at the step in question.
For \(W=VV^*>0\) the vector \(V^*W^{-1}u\) solves the projected equation orthogonally to the kernel and has squared norm \(u^*W^{-1}u\).
The determinant ratio equals \(1+u^*W^{-1}u\), so half its logarithm is at most \(s_i\), also at pivots.
Adding a positive semidefinite tail can only lower this bound by inverse order.
For \(-j\), evaluation at \(\beta^{-1}\) gives \((-j)^s\beta^j\), while \(n=r-j<0\) in the divisor sum gives precisely (9).
For \(+j\) the earlier negative columns have entries \((-j)^s\beta^{-j}\) in the retained rows, so the sum of their outer products converges absolutely.
Extending that sum to infinity gives the same initial matrix for every \(H\).
Each projected list thus has its own fixed sequence of Gram increments despite the change of projection.

In the first list, \(b>a\) gives growth at most a polynomial times \(|\beta|^{j/(a+1)}\), since \(r\) is bounded and the number and size of the weights grow at most polynomially.
The inverse monomial at \(b=a\) also fits this bound.
For \(a\mid j-r\), the growing term is exactly \(\gamma^j w_{aa}d_{ar}\gamma^{-r}/(j-r)\).
In any residue class containing a nonzero coefficient the rational sum has a nonzero residue at its corresponding distinct pole.
Thus even cancellations of several moments leave a finite least order \(b_0\) at infinity across all classes, with some \(l_u\ne0\).
No positivity of weights or nonvanishing of the twist at a root is required.
After scaling, the error row is bounded in norm by a polynomial in \(m\) times \(|\beta|^{-m/(a(a+1))}\).

The triangular change to \(t^s\beta^{-t}\), \(t=m-j\), has diagonal moduli \(|\beta|^{-m}\) and sends the second list's additional tail to zero in norm.
For \(a>1\), \(m/j\le 1+t\) gives square summable domination of the scaled main term on each class of \(m\bmod L\).
For \(a=1\) the first \(e\) Taylor terms are in the polynomial row span, so their subtraction preserves the determinant.
The signs from \((-t)^e\) and \(c^{(e)}(m)\) cancel and give the nonzero coefficient \(l\binom{b_0+e-1}{e}\) in (13).
For \(t\le m/2\) the derivative on \([m-t,m]\) is \(O(m^{-b_0-e})\), yielding a bound by a constant times \(t^e|\beta|^{-t}\) after scaling.
For \(t>m/2\), boundedness away from the finite poles and \(m<2t\) give polynomial times exponential domination, including the Taylor terms.
These bounds justify norm convergence with zero extension.

On \(t=v+Lk\) the bases are \(\beta^{-L/a}\), independent of the chosen radicals because \(a\mid L\).
The powers \(\beta^{L/a}\) have absolute logarithmic height \(L\mu/(ad)\) since their conjugates are the corresponding \(d\) distinct powers and they are units.
Equality of bases forces the same \(a\) by positivity of \(\mu\), then the same \(\beta\) by degree preservation.
The shift factors annihilate every other polynomial mode and are triangular with nonzero diagonal on the chosen one.
For \(a=1\) the degrees are consecutive, with degree \(e\) added only when \(1\in I\).
For each \(a>1\) at least one progression sees a nonzero coefficient.
Thus every limiting Gram matrix is positive definite, including the derivative-only case \(I=\varnothing\).
Each divisor row contributes \(|\beta|^{-m/a}\) times its power of \(m\) to the modulus of the determinant of the row change.
Thus this modulus is \(m^B e^{-m\sigma}\) with \(\sigma=(e+\lambda)\mu\) on the negative list and \(\sigma=e\mu\) on the positive list.
Its square multiplies the Gram determinant, giving the sign of \(-B\log m\) and a finite limiting constant for each class in (10).

### Limits and the conditional test

Over \(L\) steps the periodic constants cancel and \(B\log(m/(m-L))\) tends to zero, leaving \(L\sigma+o(1)\) for the sum of half-logarithms in (8).
Nonnegativity then bounds each late projected increment by \(L\sigma+o(1)\le K\mu+o(1)\).
A fixed initial segment may be omitted, and the remaining increments sum to \(H\sigma+o(H)\) by telescoping.
The slopes add to \((2e+\lambda)\mu\).
At equality in either cutoff the excess removed by clipping is still \(o(1)\) per late step.
Summation gives \(o(H)\) total loss from this excess and at most \(6\exp(-1/(2(\exp(2K\mu)-1)))\) per \(H\) from the two lists in the small range.
The bounds are uniform over shifted targets, so averaging over the central digits is valid.
The limsup uses (1), whereas neither lower bound for \(J_e\) needs it.

With the same trace requirements, \(\mathcal E_e=\mathcal E_1\cap\{P^e\mid A\}\) and the diagonal has positive probability.
The conditional cost is exactly \(J_e-J_1\).
Each cost lies between its main term minus its error and the main term up to vanishing errors.
Taking opposite endpoints loses at most the larger error in either direction, since both errors are one-sided.
Here \(K_1\le K\) and \(e^{2x}-1\le3x\) on \([0,1/500]\) by the derivative bound on that interval.
This gives the stated \(6e^{-1/(6K\mu)}\), with \(H\) tending to infinity at fixed data first.
There is no assertion of a limiting rate or a uniform onset in \(P\).

The special mask agrees with v83 (2) for integral positions.
The dyadic binomial estimate bounds \(\sum_{p\le x}\log p\) by \(O(x)\), giving \(\pi_0(x)\ll x/\log x\) after splitting at \(\sqrt x\).
For \(y=H/\log^2 H\), summing over cofactors up to \((H+1)/y\) therefore costs \(O(H(1+\log\log H)/\log H)=o(H)\).
Both signs, both shifts and the \(O(\sqrt H)\) central deletion preserve this order.
Each prime in \(Q_H\) is at most \(y\) and contributes at most \(\log(H+1)\), proving (1).

The first weights are \(1\) and \(-1\).
The \(b=1\) and \(b\ge2\) terms combine to give exactly \(F\) and the scalar \(J\) of v83 for the same word.
Also \(P\mid G_1,G_2\) is equivalent to \(P\mid G,F\).
The twisted word has zero constant coefficient for large \(H\), so applying \(X\,d/dX\) to \(G\) gives the displayed sum of the twisted word and its inverse substitution.
It vanishes at every root on (4), proving the extra multiplicity of \(G\).
For the denominator the full count gives cost at most \(7\mu/2+o(1)\) per \(H\).
For the numerator retaining only \(P^2\mid A\) and \(P\mid G_1\) enlarges the event and gives \(K=3\), hence cost at least \((4/5)5\mu-o(1)\) even at \(\mu=1/5\).
Their difference proves (5).
Since \(\mu/2>\mu/4\), the strict inequality in v83 (19) follows for all sufficiently large integers \(H\) for each fixed input.

For nonemptiness I checked the \(n=8\) quotient in C905 v2 against C345 v131 and the scan of Lehmer's example.
Here \(f=X^3-X-1\), \(g=1-X^2-X^3\) and \(F_8=X^8f-g\) in the notation of C905.
The cubic \(f\) has discriminant \(-23\) and two conjugates of modulus \(\theta^{-1/2}<1\).
Strict Rouché domination for \(0<t<1\) gives ten interior roots of \(X^8 f-tg\).
Continuity permits at most one exterior root at \(t=1\), and \(F'_8(1)=-1\) and \(F_8(\theta)>0\) give that root.
The reciprocal pair belongs to a single monic unit factor, and Kronecker applies to each remaining factor.
The primitive substitutions for odd order, order divisible by four and order twice an odd integer preserve primitivity.
I reproduced the three eliminants by integer polynomial multiplication and the singleton zero-remainder classes \(1,2,4,6\) modulo \(3,5,12,30\) by division.
Eight avoids them all and division removes the simple root at one.
I obtained \(P_8(1)=-1\) and \(5^{10}P_8(6/5)=6762031\), so \(1<\beta<6/5<e^{1/5}\).
A splitting-field automorphism taking either member of a putative equal-power pair to \(\beta\) would give a second exterior root.
This verifies all hypotheses without any sequence assumption.

### Dependency evidence and source scope

The v70 prefix through line 355 matches R2014's SHA-256, and the C910 v16 prefix through line 239 matches R1668's.
I checked the Gaussian steps anew for the changed coefficient.
For v66, restoring only the earlier clause of line 171 in memory as identified by R2011 reproduces R2008's digest through line 472.
The present Tonelli attribution matches that calculation.
C926 v5 through line 308 hashes to `67FD4CEFA0D9338371ABCF748B56AC85C6600D816BF192BC793088C494A1169B`, agreeing with R1998 and R2014 and differing from the input of R1584.
I used R1584 only for historical comparison.
The direct Fourier check above covers the current shifted series.
The original C281 cell finding is self-review.
I checked the changed Laurent radii and inversion count directly.
The C905 and C345 reviews cover the arithmetic endpoint used here.

I found no unresolved mathematical premise.
I checked the rendered originals of Smy08, pp. 322–323, and Leh33, §13, p. 477, for the normalization and identification respectively.
I used the recorded source checks for the Gaussian formulas, Tonelli and the disk zero count at their stated scopes.
For attribution, the elementary prime estimate proved in v84 is the Chebyshev upper bound.
The candidate gives no separate source locator there.
I checked the stronger statement in Ked07, Theorem 4, p. 3, at modulus one, which implies this bound with \(A=2\).
This supplies a reference for the estimate without importing an analytic prime estimate into the proof.
I found no further source issue at the inspected scope.
I did not re-audit the external proofs, the historical search for small measures or the supporting argument of v83.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0933_v84.md#origin) | Opening assertions, role of the proposed test and relation to v70, without independent verification of the private development history. |
| [Finding](#finding) | [Theorem](../../claims/Yin_C_G0933_v84.md#statement) | All data, (1)–(3), both probability directions, arbitrary residues, empty cases, conditional error and order of limits. |
| [Finding](#finding) | [Conditional test](../../claims/Yin_C_G0933_v84.md#test) | Twists and weights, mask, (4), scalar, multiplicity of G, full interval in (5) and strict failure. |
| [Finding](#finding) | [Counting values](../../claims/Yin_C_G0933_v84.md#count) | Derivative equivalence, integrality, inversion, embedding radii, (6), scalar mesh and collision lower bound. |
| [Finding](#finding) | [Column costs](../../claims/Yin_C_G0933_v84.md#cost) | Both estimates in (7), pivots, shifts, mixtures, small changes, entire numerical interval and saturation. |
| [Finding](#finding) | [Ordered projections](../../claims/Yin_C_G0933_v84.md#projection) | Central conditioning, filling, all targets, least norm, determinant inequality, both signs and infinite tail in (8)–(9). |
| [Finding](#finding) | [Gram determinants](../../claims/Yin_C_G0933_v84.md#grams) | All weights and twists, (10)–(13), poles and cancellations, norm limits, height, independence and determinant scalings. |
| [Finding](#finding) | [Final estimates](../../claims/Yin_C_G0933_v84.md#finish) | Period sums, clipping endpoints, conditional subtraction, prime exclusions, numerical corollary, admissible example and exact scope. |
| [Finding](#finding) | [v83 domain](../../claims/Yin_C_G0933_v83.md#statement) | Reciprocal convention and total measure in the question only. |
| [Finding](#finding) | [v83 observations](../../claims/Yin_C_G0933_v83.md#observations) | Formulas (1)–(4) for the mask, same words, scalar, Laurent residues and events only. |
| [Finding](#finding) | [v83 transfer](../../claims/Yin_C_G0933_v83.md#transfer) | Quantifiers and inequalities (18) and (19) only, with no imported proof. |
| [Finding](#finding) | [C281 domain](../../claims/Yin_C_G0281_v1.md#statement) | Nonzero algebraic integer and original support normalization. |
| [Finding](#finding) | [C281 argument](../../claims/Yin_C_G0281_v1.md#argument) | Number field and definition of the original finite support. |
| [Finding](#finding) | [C281 norm grid](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Strict cell separation and real and complex dimension counts. |
| [Finding](#finding) | [C281 decision](../../claims/Yin_C_G0281_v1.md#decision-complete-retained-proof-adoption) | Selected proof and self-review boundary. |
| [Finding](#finding) | [v70 ordered columns](../../claims/Yin_C_G0933_v70.md#statement) | Theorem 1 and (1)–(3), every atom, rank zero, order and clipped cost. |
| [Finding](#finding) | [v70 pivot reduction](../../claims/Yin_C_G0933_v70.md#proof) | Rational coordinates, common period, cube weights in (8), cosine bound and density normalization. |
| [Finding](#finding) | [v70 matrix update](../../claims/Yin_C_G0933_v70.md#matrix) | Chronological least norm, future pivots, (9)–(10), centers, measurability and integration. |
| [Finding](#finding) | [v70 periodization](../../claims/Yin_C_G0933_v70.md#comb) | Shift, dual series, monotonicity and the two offset estimates in (11)–(13). |
| [Finding](#finding) | [v70 central estimate](../../claims/Yin_C_G0933_v70.md#central) | Both tails, (14), slope, clipping and atom bound. |
| [Finding](#finding) | [v70 scope](../../claims/Yin_C_G0933_v70.md#limits) | Gaussian inputs and convention for complete observations. |
| [Finding](#finding) | [v70 decision](../../claims/Yin_C_G0933_v70.md#decision-finite-rank-and-relation-costs) | Selection and review of Theorem 1 and its Gaussian interfaces. |
| [Finding](#finding) | [v66 moving center](../../claims/Yin_C_G0933_v66.md#proof) | Normalization, shift identity (8) and signed outer estimates at their original parameters. |
| [Finding](#finding) | [v66 integration](../../claims/Yin_C_G0933_v66.md#omissions) | Nonnegative integration and the attribution change at line 171 only. |
| [Finding](#finding) | [v66 sources](../../claims/Yin_C_G0933_v66.md#inputs) | Gaussian density attribution only. |
| [Finding](#finding) | [v66 decision](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selection, earlier review and explicit product integration reference. |
| [Finding](#finding) | [C926 Gaussian convention](../../claims/Yin_C_G0926_v5.md#gaussians) | Real span, translate, lattice dual and width. |
| [Finding](#finding) | [C926 duality](../../claims/Yin_C_G0926_v5.md#duality) | Current one-dimensional shifted periodization, convergence and maximum at zero only. |
| [Finding](#finding) | [C926 decision](../../claims/Yin_C_G0926_v5.md#decision-optimized-gaussian-comparison) | Selected argument and historical limitation of R1584. |
| [Finding](#finding) | [C589 transform](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | One-dimensional Gaussian transform, initial integral and differentiation under the integral. |
| [Finding](#finding) | [C914 unfolding](../../claims/Yin_C_G0914_v26.md#uniform) | Fourier coefficient of the periodization and the covolume factor only. |
| [Finding](#finding) | [C905 family definition](../../claims/Yin_C_G0905_v2.md#statement) | Definitions of the cubic, reciprocal cubic and quotient at delay eight. |
| [Finding](#finding) | [C905 endpoint](../../claims/Yin_C_G0905_v2.md#family) | Irreducibility, degree and unique exterior root at the first index. |
| [Finding](#finding) | [C905 decision](../../claims/Yin_C_G0905_v2.md#decision-primitive-profile) | Selected arithmetic argument and coverage by R1123. |
| [Finding](#finding) | [C345 quotient](../../claims/Yin_C_G0345_v131.md#statement) | Endpoint definition and degree-ten identity. |
| [Finding](#finding) | [C345 negative completion](../../claims/Yin_C_G0345_v131.md#minus) | Root count, reciprocity, unit factor, simple root at one and explicit quotient. |
| [Finding](#finding) | [C345 torsion exclusion](../../claims/Yin_C_G0345_v131.md#torsion) | Primitive substitutions, three eliminants and four residue classes at delay eight. |
| [Finding](#finding) | [C345 decision](../../claims/Yin_C_G0345_v131.md#decision-quadratic-chains-to-lehmer-reviewed) | Selection of the negative completion and torsion argument. |
| [Finding](#finding) | [C222 cubic](../../claims/Yin_C_G0222_v1.md#sparse-salem-delay-family) | Cubic discriminant and root moduli only. |
| [Finding](#finding) | [C910 domain](../../claims/Yin_C_G0910_v16.md#statement) | Degree and reciprocal domain for the observation comparison only. |
| [Finding](#finding) | [C910 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational rank convention and retention of every power basis coordinate. |
| [Finding](#finding) | [C910 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the rank comparison and R1668. |
| [Finding](#finding) | [C901 prime estimate](../../claims/Yin_C_G0901_v296.md#orders) | Earlier elementary dyadic proof for comparison only. |
| [Finding](#finding) | [C917 prime estimate](../../claims/Yin_C_G0917_v123.md#means) | Identification of the modulus-one source for attribution only. |
| [Finding](#finding) | [Smy08 edition](../literature/Smy08/Yin_U001.md#smy08-u001) | Edition and Kronecker convention for the remaining monic factors. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, absolute height of the positive powers, degree and Kronecker at the irreducible unit scope. |
| [Finding](#finding) | [Smy08 p. 322](../../literature/pdf/Smy08.pdf#page=1) | Equations (1)–(2), conjugates, total measure and scope of Kronecker. |
| [Finding](#finding) | [Smy08 p. 323](../../literature/pdf/Smy08.pdf#page=2) | Equations (3)–(5) and the degree normalization. |
| [Finding](#finding) | [Leh33 edition](../literature/Leh33/readme.md#yin) | Identity and pagination of the retained article scan. |
| [Finding](#finding) | [Leh33 p. 477](../../literature/pdf/Leh33.pdf#page=17) | Section 13, degree-ten coefficients and stated historical search limitation. |
| [Finding](#finding) | [Sha23 disk theorem](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44, strict boundary domination and multiplicity for the negative completion. |
| [Finding](#finding) | [Tao11 edition](../literature/Tao11/readme.md#edition) | Preliminary version and page correspondence. |
| [Finding](#finding) | [Tao11 Tonelli](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 for measurable nonnegative mixtures over sigma-finite spaces. |
| [Finding](#finding) | [Nat26 theta formulas](../literature/Nat26/Yin_U003.md#nat26-u003) | DLMF 20.2.3 and 20.7.32 for positive parameter and real shift. |
| [Finding](#finding) | [Nat26 edition](../literature/Nat26/Yin_U003.md#retained-original-check) | Recorded verification of version 1.2.8 and its conventions. |
| [Finding](#finding) | [Tao09 Gaussian attribution](../literature/Tao09/readme.md#singular-convolution-model-attribution-20261010) | Section 3, Exercise 41 and the even transform convention. |
| [Finding](#finding) | [Nay18 edition](../literature/Nay18/readme.md#edition) | Identity of the version cited for the density in v66 and checked in R2008. |
| [Finding](#finding) | [Ked07 edition](../literature/Ked07/readme.md#edition) | Spring 2007 lecture and page location. |
| [Finding](#finding) | [Ked07 prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 with modulus one for source comparison only. |
| [Finding](#finding) | [Ked07 p. 3](../../literature/pdf/Ked07.pdf#page=3) | Prime-count convention and stated error term at modulus one, without reliance on the proof. |
| [Finding](#finding) | [Earlier Chebyshev calculation](../../ledger/Yin_L_G0462_v54.md#all-units) | Dyadic upper estimate for comparison only. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Source identities for Smy08, Leh33, Tao11, Nat26, Tao09, Sha23, Nay18 and Ked07. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected active assignment only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted question, normalization and completion boundary. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure on all nonzero integer polynomials and both alternatives. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 16 December 2026 UTC scope and full observation requirement only. |
| [Finding](#finding) | [R2014](Yin_R_G2014_v1.md#finding) | Independent v70 review, exact prefix, selected Theorem 1 and Gaussian input bindings. |
| [Finding](#finding) | [R2014 pivots](Yin_R_G2014_v1.md#periods-pivots-and-dependence-in-prefix-order) | Pivot boxes, prediction parameter, density shifts and Tonelli. |
| [Finding](#finding) | [R2014 estimates](Yin_R_G2014_v1.md#the-three-estimates) | Offset ranges, clipped cost, shifted Fourier coefficients and constants in v70. |
| [Finding](#finding) | [R2014 earlier evidence](Yin_R_G2014_v1.md#earlier-evidence-and-source-scope) | Earlier Gaussian digests and limits on reuse. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Independent v66 review at its own prefix and original Gaussian bindings. |
| [Finding](#finding) | [R2008 Gaussian mixtures](Yin_R_G2008_v1.md#positive-gaussian-mixtures) | Density ratio, centers, both outer intervals and nonnegative integration. |
| [Finding](#finding) | [R2008 sources](Yin_R_G2008_v1.md#source-checks-and-comparison-limits) | Recorded original density check in Nay18. |
| [Finding](#finding) | [R2011](Yin_R_G2011_v1.md#finding) | Independent arrangement and v66 input binding for the revision comparison. |
| [Finding](#finding) | [R2011 earlier text](Yin_R_G2011_v1.md#dependency-evidence-and-source-qualifications) | Earlier clause in line 171 of v66 for digest comparison. |
| [Finding](#finding) | [R1584](Yin_R_G1584_v1.md#finding) | Historical v5 digest and independent relationship at that input only. |
| [Finding](#finding) | [R1584 conventions](Yin_R_G1584_v1.md#gaussian-laws-and-inclusion) | Historical transform and unfolding at the earlier revision. |
| [Finding](#finding) | [R1998](Yin_R_G1998_v1.md#finding) | Independent relationship and binding to the later Gaussian text. |
| [Finding](#finding) | [R1998 geometry](Yin_R_G1998_v1.md#geometry-and-the-two-contours) | Periodization scale, Fourier signs and centered maximum. |
| [Finding](#finding) | [R1998 digest comparison](Yin_R_G1998_v1.md#evidence-and-attribution-limits) | Different v5 digests and limited applicability of R1584. |
| [Finding](#finding) | [R2026](Yin_R_G2026_v1.md#finding) | Later independent check of the C926 v5 normalization and prefix only. |
| [Finding](#finding) | [R786](Yin_R_G0786_v1.md#primitive-model-current-independent) | Independent C589 transform and Gaussian normalization at the original scope. |
| [Finding](#finding) | [R1462](Yin_R_G1462_v1.md#finding) | Independent C914 v26 Fourier unfolding and transform convention. |
| [Finding](#finding) | [R535](Yin_R_G0535_v1.md#current-effective-height-one-finding) | Self-review of the C281 norm grid and dimension count. |
| [Finding](#finding) | [R2029](Yin_R_G2029_v1.md#finding) | Relationship and C281 cell binding only, without reliance on any v83 result. |
| [Finding](#finding) | [R1123](Yin_R_G1123_v1.md#finding) | Independent C905 review of the arithmetic endpoint, cubic and conductor exclusions. |
| [Finding](#finding) | [R562 v131](Yin_R_G0562_v131.md#quadratic-chains-to-lehmer) | Independent check of the negative completion, endpoint quotient and torsion identities. |
| [Finding](#finding) | [R510](Yin_R_G0510_v1.md#current-salem-delay-finding) | Self-review of the cubic calculation only. |
| [Finding](#finding) | [R2025](Yin_R_G2025_v1.md#finding) | Independent binding of the general even-delay torsion test, excluding its different progression here. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent relationship and observation convention for C910 v16. |
| [Finding](#finding) | [R2017](Yin_R_G2017_v1.md#finding) | Later independent binding to the v70 density ratio only. |
