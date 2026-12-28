---
author: Yin
---

# Independent review of the cost of two integral involutions

## Finding

At 2026-12-28T07:35 UTC I found no mathematical gap in the full statement and argument of [C958 v1](../../claims/Yin_C_G0958_v1.md#statement), including (1) through (13) and both column constructions.
I checked the working file from its origin through the last test at SHA-256 `E5D8D85D101053FC4595F66268FD31D67D6BED5E302CF6DEEC20B1627A4D965E`, before any assessment was appended.
Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development.
I formed and reported my first findings from the candidate before reading prior assessments, reviews or source inspections.
I then compared the inputs below with the actual uses, including the selected decisions and the relevant earlier findings and bindings.
I received no development discussion, draft or author defense.

### The two infima

In the metric of \(H\), the increase in squared norm at \(u\) is \((v^\top u)^2-(v^\top Tu)^2\).
A two-dimensional expanding singular subspace would meet \(\ker v^\top\) nontrivially, and Cauchy–Schwarz bounds the largest squared singular value by \(1+h\).
Singular vector bases give the product bound for every exterior power, including degree zero.
Triangularization places the product of all exterior eigenvalues, with algebraic multiplicities, on the diagonal of the corresponding exterior power.
This proves (2) also for real data.
For positive measure, \(e^{2m(\chi_A)}\) is an algebraic unit larger than one and hence irrational, whereas \(1+h\) is rational for rational data.
With \(S=T=I\) even \(h>0\) gives measure zero.

The constant term makes \(X\) invertible modulo \(P\), and either reciprocal sign makes substitution of its inverse well defined even with nilpotents in the quotient.
Since \(JBJ=B^{-1}\), the two transposes are involutions and their product in reverse order is \(B\).
Both Gram sums include the outer products of the first \(d\) basis columns, and the reversal lengths differ by exactly the added column.
Inverting \(H_{N+1}\ge BH_NB^\top\) reverses the order, giving \(h_{N+1}\le h_N\).
In Jordan coordinates each row of the orbit matrix has squared norm at most a constant times \(N^{2d-1}\max(1,|\lambda|)^{2(N-1)}\), with one row per occurrence of each eigenvalue.
Hadamard's inequality bounds the limiting upper average of the logarithmic increments by \(2m(P)\).
Since (2) bounds each increment below by this same number, the decreasing increments converge to it.
This proves (3) for each fixed polynomial, including the cases \(d=1\), repeated roots and zero measure.
For squarefree inputs the ratio is precisely \(r_{N-d+1}\) in C209 v1.
No estimate uniform in \(P\) is used.

I checked the quartic signs, including \(130^4R_0(269/130)=39127721\).
Four disjoint sign changes exhaust its degree, so the reciprocal lift has one exterior root between \(1\) and \(13/10<\theta\).
This places the unrestricted infimum strictly below Smyth's threshold.
For any competitor in that open range, the bounded-degree coefficient bound at \(M\le2\) gives attainment.
The first degree of attainment is positive since constants cost at least \(\log 2\) when their measure is positive.
Content and extreme nonzero coefficients have absolute value one, and removal of a zero root or selection of a positive-measure proper factor would contradict minimal degree.
The irreducible monic minimizer has no root zero or one and satisfies the strict hypothesis \(M<\theta\), giving reciprocity.
This finite reduction in C933 v35 applies without assuming that the unrestricted infimum vanishes.
Equation (3) now gives the reverse inequality of infima.
Separately, below \(\log 2\) the normalized polynomial and its reversal have equal measure, so doubling and choosing a separate approximation for every term also prove the zero-infimum equivalence.

### Real attainment and the dual vector

In evaluation coordinates \(T=JA\) sends \(e_i\) to \(\lambda_i e_{i^*}\).
This gives (4) for a bilinear extension.
At reciprocal pairs its right side vanishes identically since the roots are simple.
Elsewhere simultaneous inversion leaves the quotient unchanged, and conjugation preserves the real structure.
For the indicated functional the mixed blocks vanish.
On the exterior real subspace the convergent sum is a sum of real squares, and the first \(k\) rows form a Vandermonde matrix times an invertible diagonal matrix.
Inversion handles the interior block, while conjugate pairing on the circle includes both possible fixed points.
The identity \(LCL=C+\mathbf1\mathbf1^\top\) gives the determinant ratio \((\det L)^2\), which equals \(e^{2m(P)}\) by conjugation symmetry even for an empty exterior list.
For nearby rational covectors the fixed free entries give continuous real solutions.
Density in the rational affine system for symmetric matrices yields positive rational approximants, and scaling by \(b^2,b\) cancels from \(h\).

For the dual test, \(TK^{-1}T^\top=K^{-1}\) gives the asserted value at \(w=T^\top v\).
Equality in the inverse bound forces collinearity with \(v\), and equal \(H^{-1}\)-length then gives \(w=\pm v\).
Thus shortest length forces preservation of the original form by both involutions.

### The column restrictions

The extra occurrence gives exactly one open chain after its signed cycle is cut.
The other cycles have a common power that fixes all their columns, so their rational span contributes zero measure even with linear dependencies among labels.
Its intersection with the lattice is saturated.
The induced integral automorphism has positive measure and hence positive rank, excluding the case of a one-label exceptional cycle.
The first dependence of orbit columns would make their preceding span invariant, which proves cyclicity in the quotient and identifies the chosen coordinates with integral remainders.
These coordinates need not furnish a basis of the whole quotient lattice.

Lifting the quotient functionals restricts the maximum defining \(h\) and gives \(u_N\le h\).
The next \(N\) ratios are bounded by \(1+h\), while the conjugated second block in the doubled Gram matrix has determinant one.
Multiplying \(1+t_i\ge2\sqrt{t_i}\) gives (5), with \(h>0\) by (2).
For (6) the principal minors are squared determinants and their two sums are \(\det K-\det H\) and \(\det H\).
With the fixed basis of \(W\) the factor \(\delta\) cancels from each quotient minor.
Commutation and cyclicity identify the annihilator of \(y_0\) for \(C^a\) with the minimal polynomial of that operator.
For \(s=\deg F_a\le r\), the bound \(sa\le N\) permits the added label at equality.
Completion in the integral remainder coordinates gives an absolute denominator of at least one in Cramer's rule, proving (7) also when \(s<r\).

If (9) fails, distinct images at exponent \(a\) remain distinct at every exponent \(ap^i\) for \(0\le i\le j\).
All roots are nonzero, so substitution preserves each local vanishing order and gives the full power polynomial of \(F_a\), with its existing multiplicities.
The integral coefficient map for \(p\)-th powering is coordinatewise Frobenius modulo \(p\) and gains one digit on inputs congruent modulo \(p^u\) for \(u\ge1\).
Starting at \(F_a\), the consecutive full powers at \(p^{j-1},p^j\) therefore agree modulo \(p^j\), including at \(p=2\).
The strict bound \(2\Delta<p^j\) forces equality, contradicting the different spectral radii.
For \(a=p^b\) the order divides \(p^{b+j}\) but does not divide \(p^b\).
For \(\Delta=1\) and injective cubing, \(N\ge3r\) would allow \(a=j=1,p=3\), giving both strict inequalities in (10) by (5).
In the graph example expansion along sparse columns or the vanishing sum of rows proves the minor bound, and grounding one vertex removes the constant kernel.
The voltage drop is \(v^\top H^{-1}v\) with the edge oriented as the applied current.

In (11) the quotient assumptions supply exactly the irreducibility, reciprocity, even degree, unit constant term and all-power degree preservation of C933 v181.
Equation (2) forces \(\mu\to0^+\), and (5) supplies the first \(2r\) columns eventually.
The remainder matrix \([I\ C_0]\) and the shift matrix with unit triangular bottom block have equal Gram determinants by \(\det(I+C_0C_0^\top)=\det(I+C_0^\top C_0)\).
Thus \(rG=\log D_{2r}-2r\mu\) with no index factor.
For even \(k\sim(2/\mu)^{1/3}\), the reviewed estimate (7) of C933 v181 and \(0\le q\le G\) give \(G\ge(1/512-o(1))k\).
The binomial term costs at most \(r\log4=o(rk)\), and the square of the maximum minor halves the constant to \(1/1024\).
The estimate requires no strict record but does require the stated hypotheses on this very quotient.

### The sign and the second list

A nonzero vector on which both involutions act by the same sign gives a fixed vector of \(ST\), and failure of complementarity forces one of these intersections by dimension.
In complementary coordinates the sign of \(\det S\) cancels the signs from the bottom rows of \(S-T\).
Multiplying the two block rows by \(H_{UU},K_{VV}\) gives \(H+\Pi^\top vv^\top\), with determinant factor \(1+v^\top H^{-1}\Pi^\top v=1+v^\top\Pi H^{-1}v\).
All remaining factors are positive.
Nonreal pairs contribute positively to \(\chi_A(1)\), leaving the stated parity test when \(1\) is absent.
A negative sign excludes either summand being zero and forces \(h>0\).
The symmetric part of the projection has quadratic form bounded below on unit vectors by \((1-\sqrt{1+\|F\|^2})/2\), giving the strict inequality (13).
The example has \(H^{-1}v=(7,-2)^\top\) and \(ST\) with rows \((5,2),(-3,-1)\), yielding \(h=33\) and \(\chi_A(1)=-2\).

Each four-column block is orthogonal and all its numerators have the same parity in each coordinate.
The resulting Gram matrix is \(K\).
A signed involution preserving the relation space descends to the generated lattice since it preserves the integral kernel.
Generation of the common lattice, or direct verification there, gives the required integral maps.
When switching only permutes signed occurrences, the common-list constraints still apply.

### Sources and limits

I found the recorded evidence sufficient for the uses here.
I used the retained primary-source inspection of Smyth's published theorem on page 169 and the independently reviewed estimate of C933 v181 at their stated scopes.
I checked the latter's normalization and final deduction from its joint estimate without repeating its grid and prime arguments.
I checked the other cited comparisons only at the indicated statements and their relevant hypotheses.
In particular the quadratic threshold in L446 v2 uses its recorded Heller bound, while the linear threshold here follows from (8) under the extra cubing hypothesis.
The earlier squarefree limit is a comparison with a self-reviewed result and the present argument establishes convergence directly.
I did not re-audit external proofs, reconstruct development history or perform formal verification.
The two-list test gives no sequence of positive measures tending to zero.
This finding concerns the intermediate Claim and leaves the unrestricted gap undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0958_v1.md#origin) | Role of the three named comparisons and the common question. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0958_v1.md#statement) | All dimensions, integral forms, both reciprocal signs, multiplicities and infima. |
| [Finding](#finding) | [Bound](../../claims/Yin_C_G0958_v1.md#bound) | Exterior powers, zero measure and rational nonattainment. |
| [Finding](#finding) | [Two reversals](../../claims/Yin_C_G0958_v1.md#chain) | Integral construction, Jordan growth and fixed-input convergence. |
| [Finding](#finding) | [Unrestricted infimum](../../claims/Yin_C_G0958_v1.md#contract) | Quartic, finite minimization, strict threshold and reversal alternative. |
| [Finding](#finding) | [Real equality](../../claims/Yin_C_G0958_v1.md#real) | Squarefree evaluation, inverse pairs, positivity and rational density. |
| [Finding](#finding) | [Dual restriction](../../claims/Yin_C_G0958_v1.md#dual) | Nonzero shortest vector and equality in the inverse inequality. |
| [Finding](#finding) | [Common list](../../claims/Yin_C_G0958_v1.md#columns) | Labelled cycles, integral quotient and cyclic basis. |
| [Finding](#finding) | [Length](../../claims/Yin_C_G0958_v1.md#length) | Lifted functionals and both bounds in (5). |
| [Finding](#finding) | [Minors](../../claims/Yin_C_G0958_v1.md#minors) | Equations (6) and (7), determinant normalization and degree loss. |
| [Finding](#finding) | [Collisions](../../claims/Yin_C_G0958_v1.md#collisions) | All admissible prime powers, multiplicities, (8) through (10) and the graph example. |
| [Finding](#finding) | [Irreducible quotient](../../claims/Yin_C_G0958_v1.md#records) | Hypotheses, constants and sequence limits of (11). |
| [Finding](#finding) | [Sign](../../claims/Yin_C_G0958_v1.md#sign) | Complementarity, determinant and projection tests (12) and (13), including the example. |
| [Finding](#finding) | [Two lists](../../claims/Yin_C_G0958_v1.md#test) | Parity, common lattice descent and scope of the proposed test. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Locator and stated continuation only. |
| [Finding](#finding) | [Question](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer polynomial domain and logarithmic normalization. |
| [Finding](#finding) | [C957 v1](../../claims/Yin_C_G0957_v1.md#large) | Strict decrease for noncommuting rational isometries on sufficiently large records. |
| [Finding](#finding) | [C579 v1](../../claims/Yin_C_G0579_v1.md#statement) | Common possibly indefinite symmetric form of both involutions. |
| [Finding](#finding) | [C926 v48](../../claims/Yin_C_G0926_v48.md#involutions) | Lattice preservation by the sign involution in the comparison with the real minima. |
| [Finding](#finding) | [C926 v1](../../claims/Yin_C_G0926_v1.md#statement) | Exterior operator norms in singular vector bases. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Earlier independent coverage of that singular value formula. |
| [Finding](#finding) | [C209 v1](../../claims/Yin_C_G0209_v1.md#statement) | Parts A and B for the fixed squarefree determinant ratio. |
| [Finding](#finding) | [R502](Yin_R_G0502_v1.md#orbit-gram-current-finding) | Self-review of the earlier limit and its fixed-input scope. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Existence and irreducibility at a strict drop below the reciprocal threshold. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of the reduction and strict threshold. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed page 169 for monic irreducible minimizers with multiplicative measure strictly below the root of the cubic exceeding one. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded edition, primary inspection and endpoint qualification. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Congruence (3) for the full power polynomial of a monic integral input. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Coefficient contraction including repeated roots and the prime two. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent coverage of the full power congruence. |
| [Finding](#finding) | [L446 v2](../../ledger/Yin_L_G0446_v2.md#a-distinct-structural-lead-escape-from-unit-maximal-minors) | Comparison with the quadratic threshold for irreducible nontorsion units. |
| [Finding](#finding) | [C933 v178](../../claims/Yin_C_G0933_v178.md#inputs) | Unscaled remainder and shift Gram determinant identity. |
| [Finding](#finding) | [R2303](Yin_R_G2303_v1.md#finding) | Independent coverage of the monic shift identity. |
| [Finding](#finding) | [C933 v181 hypotheses](../../claims/Yin_C_G0933_v181.md#statement) | All-power degree preservation, shrinking sequence, definition of G and estimate (7). |
| [Finding](#finding) | [C933 v181 shifts](../../claims/Yin_C_G0933_v181.md#shifts) | Normalization and next excess bounded by the average. |
| [Finding](#finding) | [C933 v181 consequence](../../claims/Yin_C_G0933_v181.md#linear) | Coefficient 512 and asymptotic lower bound at twice the degree. |
| [Finding](#finding) | [R2306](Yin_R_G2306_v1.md#finding) | Independent coverage of the cited determinant estimate and its hypotheses. |
