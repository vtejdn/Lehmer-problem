---
author: Yin
---

# Independent review of the finite product test and the rank-one exit in C926 v40

<a id="finding"></a>
## Whole-proof finding for the revised argument

At 2026-12-15T09:56 UTC I found the full [C926 v40 statement](../../claims/Yin_C_G0926_v40.md#statement) and argument supported, including both alternatives in the revised (8).
In (1), equality of the dimensions meets the additional condition of (8) without imposing any lattice hypothesis on the original projection.
The obstruction concerns the proposed product bound for non-axis graphs of defect one.
It leaves both alternatives of the unrestricted Lehmer problem open.

I reviewed for Yin in a separate agent context and took no part in developing or correcting the proof.
I received the fixed input, its digest, the review assignment and the fact of a revision, without collaborator dialogue or a defense of the argument.
Before inspecting it I verified working-file SHA-256 `4987EC0EE5E91A049336E6946490392D6F08FC7D1D5F01EB7621668043706415`.
My review covers lines 1–497 before any decision append.
I read the applicable rules and Task scope, then examined the new mathematics, its necessary inputs and the transfer convention.
Some source notes identify earlier inspections.
I deferred the historical verdict at line 475 and the prior project reviews until I had formed my own mathematical conclusions.
I then checked that line, the earlier input, the objection, the relevant selections and review bindings, and the remaining source evidence.
This is a mathematical review with a separate exact check of the old example, without proof-assistant verification or a Claim or Task decision.

### Which product must be small

The powered lists are complete by degree preservation, and their logarithmic measures are \(a\mu\) and \(pa\mu\), counting all conjugates.
These positive values differ, so the two irreducible polynomials \(Q,R\) are coprime over \(\mathbb Q\).
Inversion has no fixed conjugate even after powering, which gives even degree and both constant coefficients one.
Thus \(F=QR\) annihilates \(U\), has degree \(2d\) and has total log measure \(M=\mathcal E(U)\) in the normal metrics.
Unimodularity gives the same expansion for the inverse.

Bézout gives the two projections as polynomials in \(U\), and each axis is a simple rational module.
A \(d\)-plane distinct from both axes therefore generates the whole space and contains no nonzero invariant rational space.
This applies to both the graph of the isomorphism and its allowed complement.
The quotient by the graph has coordinate \(v-Gu\), in which the exit is \(YG-GX\).
For either \((\epsilon,\gamma)=(1/100,0.99)\) or \((1/1000,0.9)\), assume \(M+\rho(h)\le\epsilon\).
The exact negation of the witness in (1) is that every \(S_iT_l\) with \(0\le i,l\le2d\) and \(i\ne l\) is zero or has norm at least \(\gamma\).
For a rank-one defect and \(r=k=d\), (8) would then give \(QR=t^{2d}+1\), incompatible with \(M>0\).

### The analytic and finite steps

In the algebraic splitting, the internal equation is \(y=Jx+zAy\).
Applying \(U^{-1}\) to \((S(z)x,y)\) gives internal output \(zy\), hence the inverse transfer has parameter \(1/z\).
This gives a left inverse off the finite exceptional sets and zero.
Squareness gives both identities rationally, even if an individual resolvent has poles on the circle.

I checked the scalar assertion of v36 for \(U,U^{-1}\) and for the exchanged summands.
Setting the auxiliary output to zero recovers each expanding factor \(s\) from a rotation with diagonal \(s^{-1}\).
The resolvent of the internal block applied to the input block grows at most as \((1-|z|^2)^{-1/2}\), excluding rational boundary poles.
The feedback determinant starts at \(e^{-\mathcal E(U)}\), and the adjugate removes the inverse even at its zeros.
In the row estimate the removed exponent is at least \(-t\) and the replacement norm at most \(1+t\) for \(t=\|DH\|_{\rm HS}\) in v36.
The two losses cost at most \(2t\) in the exponent.
The telescoping contraction bound gives \(\int_{\mathbb T} t^2\,d\nu\le h^2\) for probability arclength.
The trace has zero mean, the Taylor radius exceeds one, and the real Fourier coefficients of \(t^2\) admit the weighted absolute sum used there.
For \(h>0\), \(2t\le h+t^2/h\) gives the constant cost at most \(\rho(h)\), while \(h=0\) gives zero directly.
The rescaling and disk estimate give exactly \(c=e^{-\lambda}\) in both directions when \(|\det U|=1\).
Expansion of the squared Hilbert–Schmidt norm using \(\operatorname{tr}E=r\) leaves the same excess over rank for \(I-E\).

For the direct multiplier alternative the circle estimates require only (5), the real scalar coefficients and the analytic contractions with common scalar constant \(c\ge e^{-\epsilon}\).
On the circle their matrix product at \(z,\bar z\) is \(f(z)\overline{g(z)}I\), by reality and continuation.
Each scalar tail has squared coefficient sum at most \(b_0=1-c^2\), so the real mean of the scalar product is at least \(1-2b_0\).
Integrating the squared difference of the adjoint and the other contraction gives
\(\sum_j\|(A_j^*-B_j)x\|^2\le4b_0\|x\|^2\).
The column with entries \(A_i,A_l\) for distinct indices is contractive by integration.
Its product with its adjoint lies between zero and \(I\), giving the bound \(1/2\) on the off-diagonal block after subtracting \(I/2\).
This yields \(1/2+2\sqrt{b_0}\) for \(\|A_iB_l\|\), with the diagonal bounded by one.

The convolution only reaches smaller index sums inside the same square apart from \(c^2S_iT_l\).
The surviving earlier diagonal terms cost \(b_0N\) when \(i=l\), and \((1+b_0N)/c^2=N\) includes the start.
For \(i\ne l\) only the term at the smaller index can additionally cost \(c\sqrt{b_0}N\).
Using \(b_0\le2\epsilon\) and the upper bounds \(0.142,0.045\) for its square root gives at most \(3811/3920<0.99\) and \(79330/124251<0.9\), respectively.
The strict comparisons include \(b_0=0\) and both allowed endpoints.
Thus (2) forces the off-diagonal zeros without any test of \(T_iS_l\).

The adjugate gives numerator degree at most \(k\) and a denominator of degree at most \(k\) with constant one in each direction.
The recurrence starts at \(k+1\), even with zero padding.
For \(i\le k\), zeros at \(l=k+1,\ldots,2k\) propagate to all \(l>k\).
For each such \(l\), the zeros at \(i=1,\ldots,k\) propagate even through \(i=l\).
When \(l\le k\) one starts instead with \(i=k+1,\ldots,2k\).
This covers both edges at index zero.

The identity \(S(z)T_l=z^lQ_l\) at zero extends rationally, so at infinity \(T(1/z)Q_l=z^{-l}T_l\).
Consequently \(T_iQ_l=\delta_{il}T_l\), and multiplying by \(S_i\) gives the idempotent and annihilation identities for the \(Q_i\).
Their nonzero ranges sum directly and \(T_l=T_lQ_l\), giving finite support for \(T\).
The two constant Laurent coefficients at zero are now legitimate and give the two sums in (3).
Inserting \(\sum T_lS_l=I\) on the right of \(S(z)\) gives a polynomial with \(S_l=Q_lS_l\).
This proves the reverse zeros and then the identities for \(P_i\), \(B\) and its inverse.
There is no exchange of two infinite Laurent expansions.

### Rational levels and both hypotheses of (8)

For \(x\in W_i\), the earlier zeros put \(U^sx\) in \(K\) for \(1\le s\le i\).
The subsequent zeros keep the entire forward orbit of \(E'U^{i+1}x\) in \(K\), so its rational span must vanish.
This gives the exact return \(Bx\).
Generation gives spanning, and applying \(EU^{-s_0}\) at the least level of a relation separates the initial coefficients in the direct sum of the \(W_i\).
The positive levels fill \(K\), so their shift is nilpotent and the first levels count the exit rank.
Invertibility in finite dimension preserves the invariant subspaces in reverse.

Rank one and (7) leave one positive line, at index \(k\).
The conditions defining \(H_j\) each cost at most one dimension because the exit kernel in \(W\) has codimension one.
A nonzero \(v\in H_{r-1}\) has \(r\) independent initial iterates, since a first dependence would give an invariant subspace inside \(W\).
These span \(W\), which generates \(V\), so \(v\) is cyclic of degree \(n\).
The monic annihilator of degree \(n\) is therefore the exact relation in that basis.
The normalized \(x\) has degree \(r-1\), giving \(F=t^{k+1}x-y\) and \(y(0)=-F(0)\).

When \(r\le k+1\), the low part ends at most at \(r-1\le k\) and the high part starts no earlier than \(k+1\).
Even at equality both parts are integral, and for \(r=k\) degree \(k\) is absent.
The monic \(t^s x\) have successive degrees \(r,\ldots,n-1\).
Their integral triangular basis change makes the projections integral on \(\mathbb Z[t]/(F)\), where the unit constant makes multiplication by \(t\) invertible integrally.
Under the other alternative the given lattice already has the required invariances, regardless of overlap of the degrees.

In either case \(E'\Lambda_0=\Lambda_0\cap K\) is a full lattice.
The constant shifts kill \(k_k\) forward and \(k_1\) backward.
For a positive return, these are respectively the only possible starting coordinates.
The final exits are along \(k_1\) from \(x\) and along \(k_k\) from \(y\), since the latter completes \(t,\ldots,t^{r-1}\) by its unit constant.
This checks both mixed zero-index products and the positive-index product \(c_i e_l k_1 k_1^*\), also for \(k=1\).
The product preserves the intersection of the lattice with the rational line of \(k_1\).
On its generator it acts by \(c_i e_l\), so this scalar is integral even when the two coordinates are only rational.
A nonzero product has that nonzero eigenvalue and hence norm at least one.

The exchanged criterion thus applies through \(2r\) at the same cost.
The level argument in each direction makes both compressions on \(W\) nilpotent.
For \(r>1\) the first shifts \(1,\ldots,t^{r-2}\) forwards and the second shifts \(t,\ldots,t^{r-1}\) backwards.
Their \(r\)-th powers vanish, so their kernels are respectively the last and first monomial lines, including when \(r=1\).
The conditions \(Cx=C'y=0\) force \(x=t^{r-1}\), \(y=-F(0)\), proving (8) under either alternative.

### The lattice estimates, exceptional axes and projection cost

For (4) the image is torsion-free, so the kernel is primitive.
With orthogonal quotient representatives the absolute determinant of the induced map in rank \(s\) is the stated volume ratio and is at most \(\|Z\|^s\).
The first slope bounds the image from below even without saturation, and the last bounds the quotient from above.
The same reasoning applies separately to each extended product, with \(\|E\|=\sqrt{1+\|D\|^2}\le\sqrt{1+h^2}\).
Thus for spread at most \(M\) the exponent loss is at most \(M+\rho(h)\), and \(e^{-\epsilon}>\gamma\) in each pair.
Without a volume constraint even the integral rank-one example has arbitrarily small norm.

I checked the slope bound back to v1.
There are finitely many integral basis wedges of bounded norm at each rank, and saturation minimizes covolume in each of their spans.
The projection inequality for sums and intersections gives nested vertices, and the polygon bounds the sublattices of each quotient segment.
In a basis adapted to the two flags, each upward position counts every intervening slope jump.
Selecting exactly all upward positions uniquely maximizes the increase in that exterior degree.
Triangular factors cannot raise weight, and the maximizing block survives passage to orthogonal representatives.
Its decomposable factors have primitive integral generators with a nonzero integral scalar by integrality of the minors.
The primal and dual segment bounds therefore charge the full sum of jumps with their crossing ranks to total expansion.
Irreducibility gives spread at most \(\nu\) on \(L_1\).
For a residue isomorphism modulo \(b\) intertwining the two actions, the difference map is onto and its kernel is invariant in both directions.
With covolume-one factors the mean slope is \((\log b)/2\), whereas the two axis intersections \(bL_i\) have slope \(\log b\).
Neither can give a proper vertex, so the spread is at most \(M\), including the single-segment case.

An invariant axis kills all positive returns.
Projection using the second coordinate gives \(G^{-1}Y^{\pm1}G\) and cost \(\|G^{-1}\|_{\rm HS}\), while using the first gives \(X^{\pm1}\) and \(\|G\|_{\rm HS}\).
The reciprocal singular lists give product at least \(d\).
For a lattice isomorphism of absolute metric determinant one each sum of squares is at least \(d\), while relative rescaling otherwise allows either cost separately to tend to zero.

For the two companions the first congruence modulo \(p\) and \(j\) gains of one digit give the full modulus \(q\), also for \(p=2\), \(j=0\) and repeated residues.
Only the last column differs, and the integral inverse identity retains divisibility.
Solving for \(x,z\) in the change of coordinates gives (10) with upper right block \((b-1)(X-Y_0)/b\) and lower left block \((X-Y_0)/b\).
The same transformation of the inverse has integral blocks for every \(b\ge2\) dividing \(q\).
The condition \(u-G_0^{-1}v\in bL_1\) characterizes the image lattice exactly.
On it the extended products preserve the two-coordinate lattice, giving the asserted conditional norm estimate.
On the original sum the input \((1,0)\) forces the exact denominator \(b\).

The last-column difference has constant coordinate zero, so \(N=X^{-1}(Y_0-X)\) maps into its kernel and \(N/b\) is nonzero integral.
The norm estimate gives \(b e^{-\nu}\le\|N\|\).
On a maximizing unit vector orthogonal to the kernel, \(I+N\) has squared output norm \(1+\|N\|^2\).
Since \(\|X^{-1}\|\le e^\nu\) and \(\|Y\|\le e^{p\nu}\), the identity \(I+N=X^{-1}G_0^{-1}YG_0\) gives \(\|I+N\|\le e^M\kappa\).
It follows that \(\sqrt\kappa\ge\sqrt b\,e^{-(M+\nu)/2}\ge\sqrt b\,e^{-M}\).
The two-dimensional block at \(s\) contributes \((s-(b-1)/s)^2/b^2\) to \(h^2\).
Both \(s_{\max}\) and \((b-1)/s_{\min}\) are at most \(\sqrt{b-1}+bh\), proving the upper bound on \(\sqrt\kappa\).
The resulting two positive factors in the lower bound for \(h\) increase with \(b\).
At \(b=2\) and \(M\le1/100\) the lower bound is at least \(0.99/\sqrt2-1/2>1/5\) since \(9801>9800\).
This estimate needs no covolume normalization.

At \(p=2\) the inclusion intertwines \(Y\) with \(X^2\) and is invertible over \(\mathbb Q\).
Reduction gives substitution since \(Q(\beta^2)\in qO\).
For \(2+\sqrt3\) the trace stays even under squaring, and \(1+\beta\) is a nonzero kernel class modulo two.
The transported second lattice remains \(L_2\), so neither the denominator on \(O\oplus O\) nor covolume one for the suborder follows from the output metric on \(O\).

### Arithmetic scope and source checks

The full companion column at \(a=1\) reads every free reciprocal coordinate, giving rank \(d/2\).
For any positive \(a\), each original root contributes its own factor to \(P\mid P_{[a]}(t^a)\), even with coincident powers.
Rescaling to nonzero reductions proves additivity of least coefficient valuations.
The monic quotient has least valuation at most zero, so a denominator prime survives in \(P_{[a]}\).
This verifies the observation requirement on the full input, without assuming that powering is injective or using only a difference of columns.

I verified the AJL16 arXiv v2 identification on p. 1 and visually checked §2.1, p. 4, (2.1)–(2.2).
Substitution of \(1/z\) with blocks \(A,J,H,C\) gives \(C+zH(I-zA)^{-1}J\).
Only the convention enters.
I also read Hun74, printed pp. 253–255, directly.
Proposition V.2.20 is stated over a field.
Over \(\mathbb Q\) the successive monic substitutions in its proof and Lemma V.2.17 preserve integral coefficients.
For each elementary symmetric function \(e_i\), the quotient \((e_i(X_1^p,\ldots,X_d^p)-e_i(X_1,\ldots,X_d)^p)/p\) is symmetric and integral by reduction in the root variables.
Thus the signed coefficient map has entries \(c_i^p+pH_i(c)\) with integral \(H_i\), and the binomial expansion gives each digit gain.

I compared the prior findings and their declared inputs only at the scopes below.
The prefixes of v27, v32, v35 and v36 through lines 464, 509, 418 and 391 match the respective digests in R1807, R1830, R1834 and R1835.
For v1, v7 and v9 I checked the current arguments directly without claiming identity with the earlier candidate bytes.
I used R1491's corrected finite-fibre reading of Grayson and R1835's qualifications on Sha23.
The circle calculation uses probability arclength on the full circle and absolute convergence, avoiding the problematic printed limits and open-annulus argument.
The earlier integral criteria do not supply the new one-sided implication by themselves.
I used the remaining source units at the indicated statement, convention or comparison scope.
I found no missing substantive source input or circular reliance at these uses.
I did not re-audit entire external works.

For any indicated subsequence with \(M\to0^+\) and \(h\to0\), eventually \(M+\rho(h)\le1/1000\).
A nonzero product of norm below \(0.9\) then contradicts (2) on every sufficiently late square, even when \(d,p,j\) vary.
The rank used here is that of \(YG-GX\), with no appeal to the two trace-field rank bounds of v32.
No existence of such splittings, higher-rank obstruction, uniform gap or shrinking sequence follows.

### Relationship to the earlier finding

I compared v40 with [v38](../../claims/Yin_C_G0926_v38.md#rank-one), whose digest matches [R1840](Yin_R_G1840_v1.md#finding).
The sole applicable item in `mathematics/erratum.md` concerned that independent blocking finding.
The old inference after (9) failed when the degree ranges overlapped.
I found no other affected mathematical premise in the issue list or selected downstream use of the unrestricted (8).

In R1840's example \(F=t^4+t^2+1\), the two summands in \(t^2(t^2+1/2)-(-1-t^2/2)\) each contribute \(1/2\) in degree two.
The given Gram matrix is positive definite with parity eigenvalues \(1/2,3/2\).
The vector \(w=t(t^2+1/2)\) is cyclic because \(F\) has constant term one and remainder \(3/4\) modulo \(t^2+1/2\).
Orthogonality and cyclicity exclude invariant subspaces in \(W=w^\perp\), while \(Uw\in W\) excludes one in \(K\).
The exit reads the \(t^2\) coordinate times \(w\).
With exact rational matrices I verified orthogonality of \(U\), self-adjointness of \(E\), vanishing of every required off-diagonal product on \(W\) through index two and the complementary scalars \(-1/2,-3/4\) at forward index one and reverse index three.
Their product \(3/8\) precludes the second lattice hypothesis, and \(3>1+1\) precludes the first.
Thus the example still refutes v38 (8) and is outside both branches of v40 (8).
It has measure one since \((t^2-1)F=t^6-1\).
It does not refute the unchanged equal-dimensional graph assertion, the positive-measure implication without the new restrictions, or G0001.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v40 Graph statement](../../claims/Yin_C_G0926_v40.md#statement) | All unit, power, metric, complement and rank hypotheses, both pairs in (1) and the additional conclusions. |
| [Finding](#finding) | [C926 v40 Finite criterion](../../claims/Yin_C_G0926_v40.md#one-sided) | The square through twice the internal dimension, both multiplier hypotheses, (2)–(3) and rational factorizations. |
| [Finding](#finding) | [C926 v40 Product norm tests](../../claims/Yin_C_G0926_v40.md#norm) | The two lattice alternatives, (4), projection loss and dependence on the metric. |
| [Finding](#finding) | [C926 v40 Separation](../../claims/Yin_C_G0926_v40.md#induction) | The rational identity (5), circle inequalities and strict convolution bounds in one order. |
| [Finding](#finding) | [C926 v40 Finite square](../../claims/Yin_C_G0926_v40.md#finite) | Numerator degrees, both recurrences, expansion at infinity, polynomiality, sums, reverse zeros and idempotents. |
| [Finding](#finding) | [C926 v40 Return spaces](../../claims/Yin_C_G0926_v40.md#tower) | Both invariant-space assumptions, (6)–(7), directness, shifts and inverse. |
| [Finding](#finding) | [C926 v40 Cyclic relation](../../claims/Yin_C_G0926_v40.md#rank-one) | All hypotheses of (8), cyclicity, (9), degree separation including equality and the middle coefficient. |
| [Finding](#finding) | [C926 v40 Exchanged products](../../claims/Yin_C_G0926_v40.md#complement) | Both lattice cases, rational line, integral eigenvalue, mixed indices, exchanged cutoff and both nilpotent kernels. |
| [Finding](#finding) | [C926 v40 Powered companions](../../claims/Yin_C_G0926_v40.md#graphs) | Coprimality, axes, normal expansion, exit quotient, equality of dimensions and the contradiction. |
| [Finding](#finding) | [C926 v40 Exceptions](../../claims/Yin_C_G0926_v40.md#axes) | Both projections, constant transfers, exact costs, normalized lower bounds and rescaling. |
| [Finding](#finding) | [C926 v40 Integral coordinates](../../claims/Yin_C_G0926_v40.md#denominator) | Every divisor allowed in (10), inverse blocks, original denominator, congruence lattice and conditional norm estimate. |
| [Finding](#finding) | [C926 v40 Angle bound](../../claims/Yin_C_G0926_v40.md#cost) | Integral square-zero map, singular blocks, conditioning and strict (11), including the worst endpoint. |
| [Finding](#finding) | [C926 v40 Single order](../../claims/Yin_C_G0926_v40.md#substitution) | Rational conjugacy, possible singular reduction, metric transport and actual second lattice. |
| [Finding](#finding) | [C926 v40 Full observation](../../claims/Yin_C_G0926_v40.md#arithmetic) | Rank at the original degree, multiplicities and every denominator prime under powering. |
| [Finding](#finding) | [C926 v40 Provenance and sources](../../claims/Yin_C_G0926_v40.md#sources) | Correction history, roles of v35 and v36 and the realization convention. |
| [Finding](#finding) | [C926 v40 Limits](../../claims/Yin_C_G0926_v40.md#scope) | Eventual threshold on any proposed subsequence, rank scope and both unresolved alternatives. |
| [Finding](#finding) | [C926 v36 Scalar assertion](../../claims/Yin_C_G0926_v36.md#statement) | Real invertible maps, algebraic coordinates, induced norm and both projections in (1). |
| [Finding](#finding) | [C926 v36 Auxiliary contraction](../../claims/Yin_C_G0926_v36.md#enlargement) | Rotations, auxiliary determinant, pole exclusion and integrated squared norm. |
| [Finding](#finding) | [C926 v36 Feedback](../../claims/Yin_C_G0926_v36.md#feedback) | Signs in the input and output, local inversion and adjugate continuation. |
| [Finding](#finding) | [C926 v36 Determinant estimate](../../claims/Yin_C_G0926_v36.md#rows) | Complex row replacement, singular cases and both linear losses. |
| [Finding](#finding) | [C926 v36 Scalar normalization](../../claims/Yin_C_G0926_v36.md#multiplier) | Weighted Fourier convergence, zero cost, disk bound, common constant and complementary excess. |
| [Finding](#finding) | [C926 v36 Analytic references](../../claims/Yin_C_G0926_v36.md#sources) | Scope of attribution and the full-circle qualifications. |
| [Finding](#finding) | [C926 v36 Selection](../../claims/Yin_C_G0926_v36.md#decision-oblique-first-return) | Adopted scalar argument and R1835 evidence only. |
| [Finding](#finding) | [C926 v35 Return convention](../../claims/Yin_C_G0926_v35.md#statement) | Germ (1) in either direction and the stronger original assumptions. |
| [Finding](#finding) | [C926 v35 Convention source](../../claims/Yin_C_G0926_v35.md#origins) | Block order and distinction from the rational factorization results. |
| [Finding](#finding) | [C926 v35 Earlier criterion](../../claims/Yin_C_G0926_v35.md#criterion) | Analytic hypotheses and thresholds separated from the lattice and irreducibility assumptions. |
| [Finding](#finding) | [C926 v35 Circle estimates](../../claims/Yin_C_G0926_v35.md#inverse) | Rational inverse (10) and the analytic argument for (11)–(12) before use of integrality. |
| [Finding](#finding) | [C926 v35 Earlier induction](../../claims/Yin_C_G0926_v35.md#induction) | Convolution and endpoint estimates compared with the finite one-order argument. |
| [Finding](#finding) | [C926 v35 Earlier levels](../../claims/Yin_C_G0926_v35.md#tower) | Residual and separation method compared with the new rational hypotheses. |
| [Finding](#finding) | [C926 v35 Selection](../../claims/Yin_C_G0926_v35.md#decision-integral-first-return) | Adopted coefficient estimates and level argument at their original scope. |
| [Finding](#finding) | [C926 v1 Total expansion](../../claims/Yin_C_G0926_v1.md#statement) | Normal metrics, filtration, singular values, all cuts in (1) and irreducible spread (2). |
| [Finding](#finding) | [C926 v1 Slope bounds](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive minima, submodularity, quotients and primal and dual volume bounds. |
| [Finding](#finding) | [C926 v1 Flag argument](../../claims/Yin_C_G0926_v1.md#crossings) | Maximizing exterior component, primitive factors, lifted bases and simultaneous jumps. |
| [Finding](#finding) | [C926 v1 Two summands](../../claims/Yin_C_G0926_v1.md#graph) | Index and exclusion of invariant cuts in the congruence setting. |
| [Finding](#finding) | [C926 v1 Power bases](../../claims/Yin_C_G0926_v1.md#powers) | Distinct full minima, normalization and companion identification only. |
| [Finding](#finding) | [C926 v1 Companion comparison](../../claims/Yin_C_G0926_v1.md#transverse) | Last-column rank only, without invoking the determinant comparison. |
| [Finding](#finding) | [C926 v1 Selection](../../claims/Yin_C_G0926_v1.md#decision-simultaneous-slope-bound) | Slope proof and the two R1491 findings, including the corrected source reading. |
| [Finding](#finding) | [C926 v7 Congruence lattice](../../claims/Yin_C_G0926_v7.md#statement) | Finite identification, prime power and metric hypotheses only. |
| [Finding](#finding) | [C926 v7 Invariant vertices](../../claims/Yin_C_G0926_v7.md#gluing) | Index, automorphism, axes, mean and spread before the probabilistic estimates. |
| [Finding](#finding) | [C926 v7 Order pair](../../claims/Yin_C_G0926_v7.md#powers) | Full powers, measures, quotient isomorphism and intertwining. |
| [Finding](#finding) | [C926 v7 Selection](../../claims/Yin_C_G0926_v7.md#decision-gaussian-affinity-through-congruence) | The gluing and order arguments covered by R1587. |
| [Finding](#finding) | [C926 v9 Dyadic orders](../../claims/Yin_C_G0926_v9.md#statement) | Degree, prime power, order and measure parameters. |
| [Finding](#finding) | [C926 v9 Dyadic minima](../../claims/Yin_C_G0926_v9.md#frobenius) | Two powered minima and inversion pairing. |
| [Finding](#finding) | [C926 v9 Reduction](../../claims/Yin_C_G0926_v9.md#substitution) | Substitution on the quotient and the explicit singular example. |
| [Finding](#finding) | [C926 v9 Two metrics](../../claims/Yin_C_G0926_v9.md#lifts) | Independent normal metrics on the two copies of the larger order. |
| [Finding](#finding) | [C926 v9 Second copy](../../claims/Yin_C_G0926_v9.md#scaled-lattice) | Setting for the normal action on the output copy, without using the scaled volume estimates. |
| [Finding](#finding) | [C926 v9 Squared action](../../claims/Yin_C_G0926_v9.md#frobenius-lattices) | Normality and total expansion of the two actions only. |
| [Finding](#finding) | [C926 v9 Selection](../../claims/Yin_C_G0926_v9.md#decision-one-powered-order) | R1606 coverage of the arithmetic and metric conventions. |
| [Finding](#finding) | [C926 v27 Volume calculation](../../claims/Yin_C_G0926_v27.md#integrality) | The argument for (4) with primitive kernel and possibly nonsaturated image only. |
| [Finding](#finding) | [C926 v27 Selection](../../claims/Yin_C_G0926_v27.md#decision-short-lift-density) | Scope of the integral norm calculation in R1807. |
| [Finding](#finding) | [C926 v32 Trace-field ranks](../../claims/Yin_C_G0926_v32.md#statement) | Comparison with the ranks defined using multiplication by the trace. |
| [Finding](#finding) | [C926 v32 Selection](../../claims/Yin_C_G0926_v32.md#decision-trace-field-and-delay) | Identification of R1830 for this comparison alone. |
| [Finding](#finding) | [C910 v16 Domain](../../claims/Yin_C_G0910_v16.md#statement) | Monic reciprocal polynomials and the degree convention. |
| [Finding](#finding) | [C910 v16 Free coordinates](../../claims/Yin_C_G0910_v16.md#observations) | Dimension and rational affine rank, without use of the perturbation theorem. |
| [Finding](#finding) | [C910 v16 Valuation](../../claims/Yin_C_G0910_v16.md#irreducibility) | Only additivity of the least valuation at zero. |
| [Finding](#finding) | [C910 v16 Selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | R1668 evidence for the observation space and valuation rule. |
| [Finding](#finding) | [C911 v1 Full congruence](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) for the full list and all exponent valuations, independently of any window bound. |
| [Finding](#finding) | [C911 v1 Selection](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | The coefficient dependency and R1126 coverage only. |
| [Finding](#finding) | [C904 v244 Coefficient powering](../../claims/Yin_C_G0904_v244.md#digits) | Universal integral polynomials, initial reduction and iterated gains including repeated roots. |
| [Finding](#finding) | [C904 v244 Selection](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | The power comparison and review of the digit argument only. |
| [Finding](#finding) | [C904 v239 Initial reduction](../../claims/Yin_C_G0904_v239.md#frobenius) | Powering with multiplicities and the identity in characteristic \(p\). |
| [Finding](#finding) | [C904 v239 Selection](../../claims/Yin_C_G0904_v239.md#decision-simultaneous-frobenius-observations-adopted) | Original review scope for the initial congruence. |
| [Finding](#finding) | [C926 v38 Earlier graph](../../claims/Yin_C_G0926_v38.md#statement) | Comparison of its hypotheses and conclusion with v40 (1). |
| [Finding](#finding) | [C926 v38 Prior implication](../../claims/Yin_C_G0926_v38.md#rank-one) | The earlier (8), the overlap in (9) and the objection recorded in the issue list. |
| [Finding](#finding) | [C926 v38 Earlier exchange](../../claims/Yin_C_G0926_v38.md#complement) | Unsupported integrality and failure of the exchanged lower bound in the old example. |
| [Finding](#finding) | [C926 v38 Earlier application](../../claims/Yin_C_G0926_v38.md#graphs) | Equal dimensions in the actual graph case. |
| [Finding](#finding) | [R1840](Yin_R_G1840_v1.md#finding) | Independent counterexample to v38 (8), failure of the exchanged bound and the unaffected graph scope. |
| [Finding](#finding) | [R1835](Yin_R_G1835_v1.md#finding) | Independent verification of the v36 multiplier, projection exchange and qualifications on Fourier references. |
| [Finding](#finding) | [R1834](Yin_R_G1834_v1.md#finding) | Independent review of the analytic bounds and the original induction and levels only. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Independent review of the filtration and crossing proof, two axes and companion observation. |
| [Finding](#finding) | [R1491 correction](Yin_R_G1491_v1.md#source-recheck) | The superseding independent reading of Grayson’s Lemma 1.15 on finite fibres. |
| [Finding](#finding) | [R1587](Yin_R_G1587_v1.md#finding) | Independent verification of the glued lattice and powered minima for prime-power moduli. |
| [Finding](#finding) | [R1606](Yin_R_G1606_v1.md#finding) | Independent check of the substitution example and the metric hypotheses. |
| [Finding](#finding) | [R1807](Yin_R_G1807_v1.md#finding) | Independent verification of the volume argument in v27 (4). |
| [Finding](#finding) | [R1830](Yin_R_G1830_v1.md#finding) | Independent review consulted for the trace-field comparison only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent review of the reciprocal rank convention and valuation minimum. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent verification of all exponent valuations in C911 (3). |
| [Finding](#finding) | [R0562 v1967](Yin_R_G0562_v1967.md#finding) | Independent coefficient contraction with repeated reductions. |
| [Finding](#finding) | [R0562 v1960](Yin_R_G0562_v1960.md#finding) | Independent initial power comparison with multiplicities. |
| [Finding](#finding) | [AJL16 v2 identification](../../literature/pdf/AJL16--arxiv-v2.pdf#page=1) | Preprint authors, title, version and date. |
| [Finding](#finding) | [AJL16 v2 convention](../../literature/pdf/AJL16--arxiv-v2.pdf#page=4) | Direct check of §2.1, (2.1)–(2.2), reciprocal variable and four blocks. |
| [Finding](#finding) | [AJL16 scope](../literature/AJL16/Yin_U001.md#ajl16-u001) | Edition and the distinct §3 comparison, which supplies no theorem here. |
| [Finding](#finding) | [Hun74 V.2.17](../../literature/pdf/Hun74.pdf#page=279) | Printed p. 253, elementary symmetric substitutions with integer coefficients. |
| [Finding](#finding) | [Hun74 V.2.19–20](../../literature/pdf/Hun74.pdf#page=280) | Printed pp. 254–255, field hypotheses, basis and symmetric polynomial statement. |
| [Finding](#finding) | [Hun74 V.2.20 proof](../../literature/pdf/Hun74.pdf#page=281) | Printed p. 255, monic elimination and preservation of integral expressions. |
| [Finding](#finding) | [Hun74 III.3](../literature/Hun74/Yin_U007.md#hun74-u007) | Polynomial Euclidean division and Bézout at the recorded statement and applicability depth. |
| [Finding](#finding) | [Gra84 conventions](../literature/Gra84/Yin_U001.md#gra84-u001) | Slope sign, polygon and orthogonal quotient metric. |
| [Finding](#finding) | [Gra84 finite fibres](../literature/Gra84/Yin_U001.md#finite-fibres) | Saturation versus arbitrary subgroups in Lemma 1.15. |
| [Finding](#finding) | [Mat96 comparison](../literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula) | Full powered list and first residue congruence, without importing a discriminant estimate. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root product and total logarithmic measure distinguished from height. |
| [Finding](#finding) | [MV226 §3](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Measure-one criterion for monic polynomials with nonzero constant term. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected question and participation scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and limits of a restricted obstruction. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials, total measure and both alternatives for comparison only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 powered-order direction and full arithmetic observation requirement. |
| [Finding](#finding) | [S16](../../strategies/Yin_S_G0016.md#threshold) | Splitting question and missing existence assertion, as route context only. |
