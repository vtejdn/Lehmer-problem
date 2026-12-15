---
author: Yin
---

# Independent review of first returns to an oblique summand

<a id="finding"></a>
## Whole-proof finding for C926 v36

At 2026-12-15T09:09 UTC I found the full [statement and argument](../../claims/Yin_C_G0926_v36.md#statement) mathematically supported, including both lattice cases, the signed powers and the limits of the test.
I verified the working-file SHA-256 `A244195DC5CFF2D856D4683BC2699D5F939740C45888FCE2D492F1350925E57E` before inspection.
This finding concerns lines 1–391 before any decision append.
It makes no Claim or Task decision.

I reviewed for Yin in a separate agent context outside proof development, with no collaborator dialogue, defense or repair role.
I read the assignment, local rules, selected Task, common contract and allocation, then v36 and its necessary mathematical inputs, including the argument for the criterion in v35.
Some inputs identify earlier reviews.
I formed my first findings before consulting prior verdicts, then checked the source passages and compared the applicable decisions, review texts and bindings.
There was no `mathematics/erratum.md` at inspection.
The external source qualifications below do not leave a mathematical premise unresolved.

### The two splittings and the enlarged contraction

In orthogonal coordinates an idempotent acts identically on its range and maps \(Y\) into that range, so \(K\) is exactly the graph of \(-D\).
In the algebraic coordinates, \(((I-E)U)^i x\) for \(x\in R\) and \(i\ge1\) has only the \(K\) component \(U_{22}^{i-1}U_{21}x\).
Applying \(EU\) gives the coefficients of the stated germ, including \(EU|_R=U_{11}\) separately at zero.

For every expanding singular direction the auxiliary output is \(-bx+au\).
Setting it to zero gives \(u=bx/a\) and the original output \(x/a=sx\).
The rotations have orthonormal rows, the other directions are contractive and the separate orthogonal changes of singular bases act trivially on the auxiliary coordinates.
Thus \(W\) is contractive, with \(W_{ZZ}\) diagonal of determinant \(\prod_{s>1}s^{-1}\), including the empty product.
Regrouping \(R,Z,Y\) preserves the orthogonal metric.

The equation \(H=G+zCH\) makes the internal output \(Hu\) when the internal input is \(zHu\).
Subtracting the squared internal input norm from the squared internal output norm gives exactly the factor \(1-|z|^2\) in the contractive estimate.
The resolvent exists in the open disk.
A rational entry with a pole of order \(m\ge1\) at \(\zeta\) would grow like a positive constant times \((1-r)^{-m}\) on \(r\zeta\).
Even the weaker bound for \(H\) excludes this.
For each fixed input there is a disk of radius greater than one on which all the reduced rational functions are holomorphic, even if \(C\) has eigenvalues of modulus one.

The \(Y,Y\) block of \(WW^*\le I\) gives \(GG^*\le I-CC^*\).
Conjugating by \(C^j\) and summing leaves the upper bound \(I-C^{m+1}C^{*(m+1)}\).
With \(d\nu=d\theta/(2\pi)\), integration of the absolutely convergent product \(HH^*\) gives the limit of the sums on the left.
No decay of the final power of \(C\) is needed.
Taking the trace after multiplication by \(D,D^*\) proves (5) with \(h^2\), independently of the external dimension.

### Feedback and one replaced row

At zero the first row block of \(M\) is \(J^*\) and the bottom right block is \(W_{ZZ}\), so local inversion is justified.
The lower equation in \(Mu=Jx\) sets the auxiliary output to zero.
With \(y=Hu\) the upper equation gives \(J^*u=x-zDy\).
The original input is therefore \(x+zk\) for \(k=(-Dy,y)\), while the output has algebraic \(R\) component \(J^*V_0u+Dy\) and \(K\) component \(k\).
This checks both signs and the single factor \(z\) in \(M\).
The internal equation \(k=U_{21}x+zU_{22}k\) identifies the external output with \(S_Ux\).
Clearing the inverse by the adjugate gives (6) as a rational identity and provides continuation even at singular \(M\).

For a complex unit vector \(v\) the squared top row norm on the circle is
\[
  1+2\operatorname{Re}(zv^*\Phi Jv)+\|v^*\Phi\|^2.
\]
The bound by the exponential of half the excess over one holds for the row norm, including zero.
In these exponents the linear terms sum to \(\ell\) in any orthonormal output basis and the quadratic contributions sum to \(t^2/2\).
The lower rows have norm at most one by continuity of the contraction \(V_0\).
The row product bound follows by orthogonalization for independent rows and by vanishing for dependent rows.

Choosing the first output basis vector \(v\) gives \(U_0^*e_1=Jv\).
Cofactor expansion uses the first column of the adjugate of the original transformed matrix, since the deleted row does not enter its cofactors.
Consequently the replaced determinant is
\[
 w^*N_0\operatorname{adj}(U_0M)e_1
   =(\det U_0)w^*N_0\operatorname{adj}(M)Jv .
\]
This holds by polynomial continuity also for singular \(M\), and the unitary determinant has modulus one.
The deleted exponent is at least \(-t\), and the replacement row has norm at most \(1+t\le e^t\).
Together the two losses give \(2t\) in (7) for every pair of unit vectors, hence for the operator norm without summing over columns.

### Fourier coefficients and the scalar value

On the circle the term \(\bar z^j z^k\Phi_j^*\Phi_k\) of \(\Phi(z)^*\Phi(z)\) has frequency \(k-j\).
Taking traces yields precisely the \(b_n\) in v36, with \(b_{-n}=\overline{b_n}=b_n\) by reality in real orthonormal bases.
For \(k\ge j\), \(r^{k-j}\le r^{k+j}\) at any \(r>1\) inside the Taylor radius.
The Hilbert–Schmidt product bound therefore gives the stated weighted absolute summability and justifies rearrangement.
The mean is \(b_0=\int t^2\,d\nu\le h^2\).
Only the positive frequencies are doubled when reconstructing \(t^2\) as a real part.
The analytic trace has zero constant term.

For \(h>0\), \((t-h)^2/h\ge0\) gives the required majorization, and \(g(0)\le h+(h^{-1}+1/2)h^2=\rho(h)\).
For \(h=0\) the trace and \(\Phi\) vanish and the separate choice \(g=0\) works.
The constant factor \(e^{g(0)-\rho(h)}\le1\) equalizes the cost exactly, since multiplication by \(e^{-g(0)}\det M(0)\) leaves \(e^{-\rho(h)-\mathcal E(U)}\).
Both products have real Taylor coefficients and extend past the circle by (6).
For each fixed interior \(z\) the geometric series for the kernel and the Taylor series of each power of a scalar matrix element converge uniformly on the circle.
Integrating their product gives the value of that power at \(z\), bounded by \((1-|z|)^{-1}\) independently of the power.
Taking roots proves the disk bound for every such entry and for the scalar, with the boundary already covered by (7).

### Angle, slopes and the two uses of v35

The identity \(h^2=\operatorname{tr}(E^*E)-\operatorname{rank}E\) and \(\operatorname{tr}E=\operatorname{rank}E\) give the same \(h\) for \(I-E\) in its own orthogonal coordinates.
Integrality gives \(EL=L\cap R\) and \((I-E)L=L\cap K\) by idempotence, and these lattices sum directly to \(L\).
Projecting \(L_K\) onto \(Y\) realizes the quotient by \(L_R\).
The graph lift has Gram operator \(I+D^*D\), so \(e^{2\delta}=\prod_j(1+t_j^2)\).
The logarithmic bound and the constant and linear terms of this product give (2), also for an empty list.
Since \(EE^*|_R=I+DD^*\), the operator norm is at most \(e^\delta\), and exchanging summands preserves the covolume ratio.
In particular \(\rho(h)\le2\sqrt{e^{2\delta}-1}+(e^{2\delta}-1)/2=O(\sqrt\delta)\) with no rank factor.

Unimodularity makes the sum of the signed log singular values zero.
Inverting negates them as a multiset, hence both multipliers have the **same positive constant** \(c=e^{-\eta-\rho(h)}\) in each order.
The functions themselves may differ.
All four contractions use the induced metric on the same external space for that order.
The projection formula gives integral coefficients for both directions.
Without irreducibility, \(\lambda\le1/1000\) gives \(c\ge e^{-1/1000}\) and the assumed norm lower bound \(0.9\) applies on \(L_R\).
This gives the claimed coefficient conclusions in that order alone.

For irreducible \(A\), I checked v1 (1) without imposing normality.
Primitive minima follow from discrete exterior vectors and saturation, and submodularity of log covolume orders the unique minimizers at successive strict supporting slopes.
The polygon bounds sublattices below by the first slope and primitive quotients above by the last, and gives semistability on each segment.
In a basis common to the two flags, each upward position counts exactly the cuts it crosses.
At the exterior degree counting all upward positions their selection is the unique maximizer of the weight increase.
Triangular factors cannot raise weight, so only diagonal actions survive there, preserving a nonzero rank-one block with decomposable factors.
In the adapted lattice lifts its entries are integral minors of \(A\), forcing a nonzero integer scalar on the tensor of primitive generators.
Orthogonal lifts leave this block unchanged, and the primal and dual wedge bounds on the segments give the exponential of the sum of increases as a lower norm bound.
Every proper cut is crossed, so the extreme slopes differ by at most \(\eta\), including the single-slope case.

For a nonzero integral map of rank \(s\) the image is torsion-free, hence the kernel is primitive.
The ratio of image to quotient volumes is at least \(e^{-s\eta}\) even for a nonsaturated image, and is at most the \(s\)-th power of the norm by orthogonal representatives.
This verifies the substitution in v27 (4).
Extending \(X_0\) by \(X_0E\) costs at most \(e^\delta\) in norm, so \(\|X_0\|\ge e^{-\eta-\delta}\ge c\) since \(\delta\le h^2/2\).
The same argument applies to \(L_K\).
Thus at \(\lambda\le1/100\) each order has \(c\ge e^{-1/100}>0.99\) and the required integral norm bound, also for the inverse.

### From the two multipliers to the integral levels

I checked the separate criterion in v35 directly.
Reversing the relation \(A(x,zy)=(S(z)x,y)\) gives \(T(1/z)S(z)=I_R\) off the exceptional sets and hence both inverse identities rationally.
For \(U=qS\) and \(V=rT\) in the notation of that criterion, the circle product \(U(z)V(\bar z)\) is \(q(z)\overline{r(z)}I_R\) by reality and continuity.
Writing \(b=1-c^2\), the nonconstant scalar tails have squared norms at most \(b\), so the real part of the mean scalar product is at least \(1-2b\).
Both \(U(z)^*x\) and \(V(\bar z)x\) expand in powers of \(\bar z\).
The integrated squared difference is at most \(4b\|x\|^2\).
Stacking two coefficients of \(U\) at distinct indices gives a contraction by integration.
Subtracting half the identity from its product with its adjoint bounds the off-diagonal block by \(1/2\), giving the bound \(1/2+2\sqrt b\) after replacing the adjoint coefficient.
Interchanging the functions and reversing the variable gives the other order.

In the convolution at total index \(i+j\) the leading factor is \(c^2\), and only equal smaller indices can survive the induction.
For the diagonal the earlier terms cost at most \(bM_0\) with \(M_0=(1-2b)^{-1}\), giving \((1+bM_0)/c^2=M_0\).
Off the diagonal only the largest common index can contribute a constant scalar coefficient, so the cost is at most \((c\sqrt b+b)M_0\).
Since \(1-e^{-2\lambda}\le2\lambda\), the two thresholds give \(b\le1/50\) and \(b\le1/500\), respectively.
Substituting the upper bounds \(0.142\) and \(0.045\) for the corresponding square roots gives the following strict comparisons in v35 (13),
\[
  (0.784+0.162/0.96)/0.98<0.99,\qquad
  (0.590+0.047/0.996)/0.998<0.9 .
\]
This covers both endpoints and \(b=0\).
Integrality forces both off-diagonal products to vanish.
The two single-term identities for \(T(1/z)S_j\) and \(S(z)T_j\) extend rationally from infinity and zero separately.
They give \(S_jT_jS_j=S_j\) and the reverse relation, hence integral idempotents whose products vanish at distinct indices within each family.
Their nonzero ranges are in direct sum and detect every nonzero coefficient, so finite dimension forces finite support.
The inverse identities give both resolutions of the identity, \(B^{-1}=T(1)\) and \(BP_i=S_i\).

Under irreducibility, for \(x\in L_i\) the earlier zeros place the levels \(1,\ldots,i\) in \(K\).
The later zeros keep the entire forward orbit of the residual \((I-E)A^{i+1}x\) in \(K\), forcing that residual to vanish.
The levels now span a nonzero invariant rational space, hence the whole space.
Applying \(EA^{-k}\) at the lowest remaining level \(k\) kills all higher levels, and the \(P_i\) recover the coefficients separately and integrally.
This gives directness and the full lattice, with no index loss.
The positive levels fill \(L_K\) and the internal block shifts them to zero.
Its determinant factor in \(I-zA\) is one, and eliminating it leaves \(I_R-zS_A(z)\), proving (3).
The independently verified hypotheses for the exchanged order give nilpotence of the other diagonal block.
The inverse has the same invariant subspaces.

### Powers, rank and the original question

The unit equation makes multiplication invertible on \(\mathbb Z[\alpha]\).
For \(n\ne0\), inversion and the degree hypothesis give \(\mathbb Q(\alpha^n)=\mathbb Q(\alpha^{|n|})=\mathbb Q(\alpha)\).
The orbit span of each nonzero rational vector is therefore the field.
Normality counts the moduli of all conjugates with multiplicities, and unimodularity gives \(\mathcal E(A^n)=|n|\mu\).
Both directions for each power therefore have constant \(e^{-|n|\mu-\rho(h)}\) with the original \(E\) and metric.
The only contributing diagonal blocks of the two projected operators are precisely the two nilpotent blocks.
Their traces add to the field trace.
The positive range includes equality at the cutoff and can be empty.
Writing \(c_j=[z^j]\det(I-zA)\), the formal derivative gives
\[
 -jc_j=\sum_{k=1}^j c_{j-k}\operatorname{tr}(A^k).
\]
Thus all indicated coefficients vanish through \(\min(N,d)\), and \(N\ge d\) is impossible since \(c_d=P(0)\ne0\).
Monotonicity of \(\rho\) justifies the sufficient substitution from (2).

The singular pairs of \(2E-I\) are \(\sqrt{1+t_j^2}\pm t_j\), giving the stated sum of inverse hyperbolic sines.
Cauchy–Schwarz bounds it by \(\sqrt{k}h\), while \(h^2\le k\|D\|^2\).
For \(k\) equal entries \(k^{-3/4}\), \(h=k^{-1/4}\) and \(\delta\le h^2/2\), whereas the derivative bound on \([0,1]\) gives \(\tau\ge k^{1/4}/2\).
Such blocks are compatible with integrality by taking bases of \(R\) and of the graph as lattice generators.
For entries \(k^{-1/2}\), \(h=1\) even though \(\|E\|=\sqrt{1+1/k}\to1\).
Neither list specifies a companion.
The rank sums count the base and all levels respectively.
Copying the scalar on a \(p\)-dimensional space gives determinant cost \(p\lambda\).
The proof uses the scalar directly and transfers no bound from v35 (4) on the expansion of \(B\) or of the phase maps.

The last power-basis column contains every lower coefficient with sign reversed.
On the reciprocal space of degree \(2g\) it detects every denominator and has rank \(g\).
The characteristic-zero recurrence above makes equality of the first \(N\) power sums equivalent to equality of only \(\min(N,g)\) free coefficients.
The proof uses the whole action and inverse.
A nonzero trace in the prescribed range excludes that splitting.
The negation of the field trace implication itself would require an admissible input satisfying its cost bound with a nonzero indicated trace.
Vanishing alone gives neither a splitting nor an exclusion of mixed return times.

For v31 a positive power would fix each summand of any finite permuted rational decomposition, contrary to power irreducibility.
Thus the exact negation of uniform exclusion requires, for every \(\epsilon>0\), a genuine companion in that class with \(0<\mu<\epsilon\) and a nontrivial integral idempotent with \(\delta<\epsilon\).
Taking \(\epsilon\downarrow0\) would itself give the small-measure alternative.
The distinct assertion that every shrinking family supplies a subsequence with such splittings and \(\delta\to0\) would fail only with a genuine shrinking family lacking any such subsequence.
No such family, universal supply of splittings or uniform Mahler gap follows here.

### Source completeness and prior evidence

I checked the cited editions at the passage and applicability level.
FH24 gives the projection blocks with \(t_j=\tan\psi_j\) and the involution pairs above.
Rob18 Theorem 0 uses \(b\) as the contraction and \(a\) as both defects, with the negative sign in the lower left.
In AJL16 the substitution \(1/z\) with state, input, output and direct matrices \(C,G,W_{XY},W_{XX}\) gives \(V_0\).
The Stein equations and Proposition 2.2 concern the stable setting, with the proposition assuming circle isometry or coisometry.
The contraction argument here needs neither minimality nor that hypothesis.
[LS20, arXiv:2007.13155v1, p. 1, (1)](https://arxiv.org/pdf/2007.13155#page=1) applies to the positive definite row Gram matrix when the rows are independent, giving the squared determinant bound.
The Nay18 identifier distinction is immaterial to this citation.

In Sha23 the maximum principle applies to scalar matrix elements, with constant elements immediate.
The definition at the top of p. 97 uses \(e^{-in\theta}\) and the full circle.
The two integrals below (8.1) printed with upper limit \(\pi\) do not implement that definition.
For the function identically one those limits give \(1/2\) at frequency zero and \(i/\pi\) at frequency \(-1\), whereas the full-circle coefficients are one and zero.
The open annulus of Lemma 8.4 is not compact, as v36 observes.
Theorem 8.5 has the factor \(2\pi\) for unnormalized arclength.
The simultaneous frequency reversal in its proof leaves the sum over all integers unchanged.
I do not rely on the delta substitution on p. 100, where \(\sqrt{2(1-\cos x)}\) lacks a derivative at zero.
Absolute convergence and full-circle orthogonality suffice in v36.
The coefficient recurrence is Newton's identity with \(c_j=(-1)^j\sigma_j\), as in Mas12, Problem 7(a), before its finite-field application.
These are attributions or comparisons for locally justified steps.
I found no missing substantive theorem input and performed no full external proof or Lean audit.

After the decision append I verified that lines 1–418 of v35 still have the SHA-256 `B91CCB74B2CF8E8F151482A27AD2D5E00733A3F12463A95AA41AEEA0D4286E77` bound by R1834.
R1834 independently covers both sets of criterion hypotheses and the integral levels used here.
I used R1491 with its superseding source recheck for the crossing argument and Grayson's finite fibres, and compared the current v1 proof directly without assuming byte identity with the earlier candidate.
Taylor's common apartment gives the common basis interpretation after refinement of the flags.
R1807 and R1827 cover the quotient estimate and the graph calculation at the scopes below.
R1668 and R1091 v3 concern the rank and determinant comparisons.
None of those findings supplies the new oblique multiplier estimate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scalar assertion](../../claims/Yin_C_G0926_v36.md#statement) | All real invertible maps, both projections, the two coordinate systems, the germ and both bounds in (1). |
| [Finding](#finding) | [Lattice assertion](../../claims/Yin_C_G0926_v36.md#lattice) | Integral splitting, (2), both thresholds, all identities in (3), the inverse and the stated limit without irreducibility. |
| [Finding](#finding) | [Trace assertion](../../claims/Yin_C_G0926_v36.md#powers) | All hypotheses of (4), signed powers, simultaneous prefix, endpoint and angle substitution. |
| [Finding](#finding) | [Enlarged map](../../claims/Yin_C_G0926_v36.md#enlargement) | Auxiliary rotation, determinant, empty auxiliary space, contraction, removable poles, convergence and (5). |
| [Finding](#finding) | [Oblique equations](../../claims/Yin_C_G0926_v36.md#feedback) | Input and output signs, local solution, adjugate and continuation in (6). |
| [Finding](#finding) | [Replaced row](../../claims/Yin_C_G0926_v36.md#rows) | Unitary basis, complex cofactors, singular matrices, both losses and the operator bound in (7). |
| [Finding](#finding) | [Scalar construction](../../claims/Yin_C_G0926_v36.md#multiplier) | Trace, Fourier signs, reality, weighted sums, zero angle, exact normalization, maximum principle and complementary cost. |
| [Finding](#finding) | [Lattice application](../../claims/Yin_C_G0926_v36.md#criterion) | Angle and norm bounds, equal scalar constants, both norm thresholds, quotient estimate, exchanges and nilpotence. |
| [Finding](#finding) | [Power argument](../../claims/Yin_C_G0926_v36.md#trace) | Unit inverse, generator, normality, projected and field traces, coefficient recurrence and the impossible full prefix. |
| [Finding](#finding) | [Rank comparisons](../../claims/Yin_C_G0926_v36.md#rank) | Both lists, uniform limit, involution versus graph cost, scalar copies, level counts and excluded expansion inference. |
| [Finding](#finding) | [Source uses](../../claims/Yin_C_G0926_v36.md#sources) | Attribution, conventions, comparisons and actual project dependencies. |
| [Finding](#finding) | [Arithmetic scope](../../claims/Yin_C_G0926_v36.md#scope) | Full companion column, prefix rank, trace obstruction, quantifiers of exclusion and supply, and limits for G0001. |
| [Finding](#finding) | [Return identities](../../claims/Yin_C_G0926_v35.md#statement) | Algebraic block notation and precise conclusions (1)–(3) used through the separate criterion. |
| [Finding](#finding) | [Two scalar hypotheses](../../claims/Yin_C_G0926_v35.md#criterion) | General direct sum, common positive constant and both alternatives for the norm bound. |
| [Finding](#finding) | [Inverse and adjoints](../../claims/Yin_C_G0926_v35.md#inverse) | Both products in (10), reality, circle integration, stacked coefficients and (11)–(12). |
| [Finding](#finding) | [Integral coefficients](../../claims/Yin_C_G0926_v35.md#induction) | Convolution, both thresholds in (13), finiteness, projections and inverse of the sum. |
| [Finding](#finding) | [Integral levels](../../claims/Yin_C_G0926_v35.md#tower) | Irreducible case, vanishing residual, rational directness, integral recovery and internal nilpotence. |
| [Finding](#finding) | [Determinant](../../claims/Yin_C_G0926_v35.md#determinant) | Elimination and (5) with nilpotent internal block. |
| [Finding](#finding) | [Induced estimates](../../claims/Yin_C_G0926_v35.md#induced) | Statement of (5) and distinction from the untransferred estimates in (4). |
| [Finding](#finding) | [Earlier power test](../../claims/Yin_C_G0926_v35.md#powers) | Hypotheses, involution cost and scope of (6) for comparison. |
| [Finding](#finding) | [Metric and trace](../../claims/Yin_C_G0926_v35.md#change) | Half-power costs and formal coefficient comparison only. |
| [Finding](#finding) | [Earlier limits](../../claims/Yin_C_G0926_v35.md#scope) | Comparison of the costs and absence of an existence implication. |
| [Finding](#finding) | [Earlier conventions](../../claims/Yin_C_G0926_v35.md#origins) | Identification of the algebraic transfer convention and integral-map input only. |
| [Finding](#finding) | [Selection for v35](../../claims/Yin_C_G0926_v35.md#decision-integral-first-return) | Identification of the separate criterion and R1834 in the appended decision only. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_G0926_v1.md#statement) | Sums of positive log singular values, normal case and general slope inequality (1). |
| [Finding](#finding) | [Polygon](../../claims/Yin_C_G0926_v1.md#filtration) | Saturation, nesting, extremal bounds for sublattices and quotients, and primal and dual wedges. |
| [Finding](#finding) | [Flag argument](../../claims/Yin_C_G0926_v1.md#crossings) | All crossed cuts, integral maximal component, orthogonal lifts and norm without normality. |
| [Finding](#finding) | [Selection for v1](../../claims/Yin_C_G0926_v1.md#decision-simultaneous-slope-bound) | Applicable proof sections and the separate Grayson recheck. |
| [Finding](#finding) | [Map norm](../../claims/Yin_C_G0926_v27.md#integrality) | Only the volume proof of (4) and its use with a general bound on the slope spread. |
| [Finding](#finding) | [Selection for v27](../../claims/Yin_C_G0926_v27.md#decision-short-lift-density) | Identification of the map estimate and its review only. |
| [Finding](#finding) | [Cost convention](../../claims/Yin_C_G0926_v31.md#angle-cost) | Log covolumes in the induced metrics. |
| [Finding](#finding) | [Graph and involution](../../claims/Yin_C_G0926_v31.md#metric) | Formula (6), projection norms and the singular pairs from (8). |
| [Finding](#finding) | [Companion hypotheses](../../claims/Yin_C_G0926_v31.md#companion) | Unit, normal metric, every positive power and integral splitting. |
| [Finding](#finding) | [Permuted decomposition](../../claims/Yin_C_G0926_v31.md#window) | Only the power irreducibility argument excluding a nontrivial permuted rational decomposition. |
| [Finding](#finding) | [Uniform exclusion](../../claims/Yin_C_G0926_v31.md#scope) | Exact small-parameter quantifiers and separate subsequence requirement. |
| [Finding](#finding) | [Selection for v31](../../claims/Yin_C_G0926_v31.md#decision-first-commutator) | Identification of the metric and companion inputs and their review. |
| [Finding](#finding) | [Reciprocal setting](../../claims/Yin_C_G0910_v16.md#statement) | Even degree and reciprocal convention only. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Free reciprocal perturbations, rational rank and detection by the full last column. |
| [Finding](#finding) | [Prefix](../../claims/Yin_C_G0910_v16.md#rank) | Equation (2) with no cyclotomic observations, including zero and saturated prefixes. |
| [Finding](#finding) | [Selection for C910](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Review coverage of the rank comparison only. |
| [Finding](#finding) | [Matrix price](../../claims/Yin_C_G0868_v3.md#statement) | Meaning of (M1) and the separate scalar replication formula (M5). |
| [Finding](#finding) | [Scalar replication](../../claims/Yin_C_G0868_v3.md#matrix-metric-and-copy-costs) | Determinant of a scalar matrix in (M5) only. |
| [Finding](#finding) | [Selection for C868](../../claims/Yin_C_G0868_v3.md#decision-whole-matrix-review-2026-11-05) | Review coverage of the scalar comparison only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the selected active assignment only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted objective and completion boundary. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure, multiplicities, unrestricted domain and both alternatives. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Identification of the active common contract only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 full arithmetic observation requirement. |
| [Finding](#finding) | [Lattice route](../../strategies/Yin_S_G0016.md#threshold) | First returns and the unresolved supply question as context only. |
| [Finding](#finding) | [FH24 v1](../../literature/pdf/FH24.pdf#page=3) | Lemma 2.2 and Theorem 2.3, pp. 3–4, projection blocks and singular values. |
| [Finding](#finding) | [FH24 involution](../../literature/pdf/FH24.pdf#page=5) | Section 3, pp. 5–7, conversion to the reciprocal pair. |
| [Finding](#finding) | [Rob18 v1](../../literature/pdf/Rob18.pdf#page=1) | Theorem 0, scalar Julia operator, order of coordinates and defect signs. |
| [Finding](#finding) | [AJL16 v2](../../literature/pdf/AJL16--arxiv-v2.pdf#page=4) | Section 2.1, (2.1)–(2.2), block ordering and reciprocal variable. |
| [Finding](#finding) | [AJL16 comparison](../../literature/pdf/AJL16--arxiv-v2.pdf#page=6) | Pages 6–7, (2.11) and Proposition 2.2, stability and circle hypotheses only. |
| [Finding](#finding) | [AJL16 source scope](../literature/AJL16/Yin_U001.md#ajl16-u001) | Theorem 3.1 concerns a different factorization, unused here. |
| [Finding](#finding) | [LS20 citation](../../claims/Yin_C_G0926_v36.md#sources) | [Lin and Sinnamon, arXiv:2007.13155v1, p. 1, (1)](https://arxiv.org/pdf/2007.13155#page=1) on the Gram matrix of independent rows. |
| [Finding](#finding) | [Nay18 note](../literature/Nay18/readme.md#edition) | Identifier distinction only, no theorem reliance. |
| [Finding](#finding) | [Sha23 maximum principle](../../literature/pdf/Sha23.pdf#page=88) | 14 May 2023, pp. 88–89, Corollary 7.52 on the disk. |
| [Finding](#finding) | [Sha23 convention](../../literature/pdf/Sha23.pdf#page=97) | Section 8.1 definition at the top of p. 97 and the conflicting limits below (8.1). |
| [Finding](#finding) | [Sha23 annulus](../../literature/pdf/Sha23.pdf#page=98) | Lemma 8.4, pp. 98–99, decay statement and open-annulus qualification. |
| [Finding](#finding) | [Sha23 Parseval](../../literature/pdf/Sha23.pdf#page=99) | Theorem 8.5, pp. 99–100, normalization, signs and proof limits. |
| [Finding](#finding) | [Sha23 source scope](../literature/Sha23/Yin_U001.md#sha23-u001) | Existing disk comparison unit does not supply the Fourier passages. |
| [Finding](#finding) | [Newton attribution](../literature/Mas12/readme.md#newton-identity-selected-attribution) | General-variable recurrence and scope of the selected reference. |
| [Finding](#finding) | [Mas12](../../literature/pdf/Mas12.pdf#page=2) | Problem 7(a), coefficient signs through the degree only. |
| [Finding](#finding) | [Gra84 conventions](../literature/Gra84/Yin_U001.md#gra84-u001) | Slope sign, lower polygon and orthogonal quotient metric. |
| [Finding](#finding) | [Gra84 finite fibres](../literature/Gra84/Yin_U001.md#finite-fibres) | Saturation and index for arbitrary subgroups. |
| [Finding](#finding) | [Gra84 scan](../../literature/pdf/Gra84.pdf#page=10) | Printed p. 608, Lemma 1.15, finite-to-one assignment. |
| [Finding](#finding) | [Tay92](../../literature/pdf/Tay92--april2021.pdf#page=38) | April 2021 edition, p. 30, Theorem 5.2 after refinement to maximal flags. |
| [Finding](#finding) | [R1834](Yin_R_G1834_v1.md#finding) | Independent v35 coverage of the separate criterion, inverse, induction, levels and determinant, plus the metric comparison. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Independent v1 coverage of the filtration and all cuts, subject to the source correction. |
| [Finding](#finding) | [R1491 correction](Yin_R_G1491_v1.md#source-recheck) | Superseding reading of Lemma 1.15 only. |
| [Finding](#finding) | [R1807](Yin_R_G1807_v1.md#finding) | Independent coverage of v27 (4) for a possibly nonsaturated image. |
| [Finding](#finding) | [R1827](Yin_R_G1827_v1.md#finding) | Independent coverage of the v31 graph formula, singular pairs, companion scope and negation. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the reciprocal observation space, trace prefix rank and Newton attribution. |
| [Finding](#finding) | [R1091 v3](Yin_R_G1091_v3.md#matrix-whole-proof-finding) | Independent coverage of (M5) only as used here. |
| [Finding](#finding) | [R1613](Yin_R_G1613_v1.md#finding) | Earlier LS20 attribution for a row Gram matrix only. |
