---
author: Yin
---

# Independent review of the trace isometry, graph volume and capacity obstruction

<a id="finding"></a>
## Finding on Yin_C_G0926_v10

At 2026-12-13T03:05 UTC I completed this mathematical review for Sheng Yin of [C926 v10](../../claims/Yin_C_G0926_v10.md), lines 1–446, SHA-256 `0DFC172BD68426080D17881D20F912410E77D6C5871943FB5C49E6B1F8C24F91`.
I was the independent Codex reviewer in a separate context and took no part in development or repair.
I received the fixed input, scope and repository instructions without proposer discussion, explanation or defense.
I examined the statements, proofs and required dependency arguments and formed my findings before consulting the project review findings cited below.

**I recommend a proved assessment of the whole candidate at its stated scope.**
I found no mathematical gap in (1)–(19) or the accompanying consequences and no unresolved theorem input.
The source identifications below supplement the attribution for several classical steps proved in the text.
This finding makes no adoption decision.

The pending labels in lines 116, 324 and 364 describe the draft at handoff.
I checked [C858 v21](../../claims/Yin_C_G0858_v21.md#determinant) through line 386 and then compared [R1619](Yin_R_G1619_v1.md#finding).
The first 26,744 bytes still have SHA-256 `A7073883AB4421A0BE27AA193AA61E903D9A1DE33706B7F280CB1C4052CC2542`, matching both inspections.
The appended [decision of 2026-12-13T02:57 UTC](../../claims/Yin_C_G0858_v21.md#decision-green-capacity-and-rows) selects `proved` with that finding.
This satisfies the separate prerequisite.
If that support were unavailable, (1)–(3), the comparison with \(\log J_d(w)\) and the perturbation estimate relative to \(E(T_d(w))\) would stand.
The conversion to (4) needs both sides of v21 (2), and (5) and the lower-bound obstructions need its lower side.
The asymptotic equality in (18) needs both sides.
A fixed-input limit for a square minor would not suffice.

### Powered orders and trace over the rationals

I used the total measure of [the common contract](../../tasks/Yin_T_G0002_v1.md#contract).
Full degree makes each powered list a simple complete orbit.
The two positive total measures \(a\mu\) and \(2a\mu\) differ, so the irreducible monic minima cannot share a root.
Inversion pairs the original conjugates without fixed points since neither sign of one is possible.
In particular \(d\ge2\) is even, the constant terms are one, multiplication by the generators preserves the orders in both directions and \(F\) is a nonempty set of distinct points of total log radius \(3\nu\).
The multiplication actions are the ones in [C926 v7](../../claims/Yin_C_G0926_v7.md#powers).

In the [coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits) each coefficient after squaring all roots has the form \(c_i^2+2H_i(c)\) with \(H_i\) integral by symmetric functions and reduction modulo two.
For coefficient vectors coinciding modulo \(2^u\), \(u\ge1\), the difference of squares gains a digit since the sum is even, and \(2H_i\) gains it as well.
After the initial congruence modulo two and \(j\) gains this is [C911 v1 (3)](../../claims/Yin_C_G0911_v1.md#digits) at \(q=2^{j+1}\).
Monic division therefore identifies the free residue modules and the rings with their generator actions, even with repeated residue roots.

For (6) take the unique representatives of degree below \(d\) with **rational** coefficients.
Lagrange interpolation of the remainder of \(fg\) gives the coefficient of \(z^{d-1}\) as \(\sum_i f(\beta_i)g(\beta_i)/P'(\beta_i)\), exactly the field trace because all embeddings occur once.
The calculation in [C345 v893](../../claims/Yin_C_G0345_v893.md#duality) only illustrates the coefficient identity.
No reality or interlacing assumption on the nodes is needed.
The coefficient of \(z^{-1}\) in \(fg/P\) comes solely from the remainder, and at \(z=1/t\) the quotient is \(t^{2-d}\widehat f\widehat g/P^\star\).
This gives precisely degree \(d-1\) in (6).
Equivalently one can clear both rational denominators by bilinearity.
Integral power-basis entries with zeros before the anti-diagonal and ones on it give determinant \((-1)^{d(d-1)/2}\).
Thus \(B_P\) is perfect, the ordinary trace dual is \(P'(\beta)^{-1}O_P\), and reduction of the two pairing matrices agrees by monic reduction modulo \(q\).

The formal square root with constant term one exists uniquely over \(\mathbb Q\) by coefficient recursion.
Truncation modulo \(t^d\) in either factor leaves the coefficient of degree \(d-1\) unchanged, including after division by \(R^\star\).
Consequently \(h^2/R^\star=1/Q^\star\) gives the isometry for every \(x,y\in K_Q\).
This is a linear isometry for the displayed weighted bilinear trace forms.
There is no assertion of a ring isomorphism in characteristic zero.

### Integral lift and intersection

In (8) the zero constant of \(v\) ensures that \([t^n]v^2\) uses only earlier coefficients for \(n>0\).
The series \(\Delta/Q^\star\) is integral and \(q/4\) is integral even at \(j=1\).
Thus the reversed multiplication matrix is integral unit triangular and differs from the identity by \((q/2)T_d(v)\).
Over \(\mathbb F_2\), both \(Q^\star\) and \(1+(q/4)v\) are units, giving equality of capped orders of \(v\) and \(\Delta\).
This argument keeps the quadratic term at \(q=4\).

The map \(G_C\to\mathbb F_2[t]/(t^d)\) sending \((x,Cx)\) to \(v\widehat x\) has kernel exactly \(G_C\cap\Gamma\), by cancellation of \(q/2\) in the coefficient congruence.
Every truncated vector occurs as \(\widehat x\bmod2\), so the image has basis \(t^k,\ldots,t^{d-1}\), empty if \(k=d\).
This proves (2), the full-lift criterion and the exact increase \((d-k)\log2\).
As checks at \(a=2\), the minima \(z^2-nz+1\) for \(n=3,4\) have distinct positive reciprocal powers.
The two powered traces are \(7,47\) and \(14,194\), respectively.
In the increasing power bases the upper right entries of \(C\) are \(-20,-90\), giving indices one and two respectively.
At \(a=512\), divisibility of \(R-Q\) by \(2048\) suffices.
At \(a=1024\), the supplied \(2048\) congruence gives the full identification at the **weaker** modulus \(1024\).
The two fixed choices have different \(M\), both tending to zero with \(\mu\).

### Real volume and complementary minors

For general \(P\) the weights are the absolute values of the embeddings of \(1/P'(\beta)\), the specified generator of the trace dual of the power order.
The sum over conjugate coordinates is real and positive definite on the real space.
Each nonreal pair has real squared norm \(2|z|^2\) after weighting the coordinate, so the two displayed real orthonormal vectors in line 136 become a unitary basis on complexification.
Real volumes consequently use \(|\det V_P|\) once.
The Vandermonde numerator squared equals \(\prod_i|P'(\beta_i)|\), proving (7).
Multiplication is diagonal in these coordinates.
Conversely normality gives orthogonal distinct eigenlines in the Hermitian complexification, and real conjugation interchanges paired lines isometrically.
The change of coordinates is a positive diagonal rescaling constant on each pair, with product one by the covolume requirement.

In the same coordinates \(B_P\) extends **bilinearly**, with phase \(|P'(\beta_i)|/P'(\beta_i)\) on line \(i\).
Thus \(U^t\Pi_R U=\Pi_Q\) gives \(|\det U|=1\) and the inverse with ordinary transpose in line 180.
The \(J,I\) minor of that inverse has modulus \(|\det U_{I,J}|\).
Block elimination after row and column permutations identifies it up to sign with \(\det U_{I^c,J^c}/\det U\).
Continuity from invertible complementary blocks holds in the ambient invertible matrix space before imposing the isometry equation.
This proves (9) even for a zero minor, with the empty and full cases following directly.

The target metric scaling and the embeddings of \(b\) act on rows, while the inverse source scaling and the embeddings of \(c\) act on columns.
Both diagonal factors are nonsingular.
In \(\det(I+V^*V)\) the principal-minor expansion and the orthonormal wedge basis count each squared absolute minor once, including the empty one.
For each complementary pair with common old modulus \(u\) and multipliers \(x,y>0\), its contribution is \(u^2(x^2+y^2)\ge2u^2xy\), where \(xy=|\det V|\).
There are no fixed pairs for \(d>0\).
This proves the determinant bound even when some old minors vanish.

Clearing denominators gives full rank to \(D_A\).
The graph Gram determinant on this domain gives volume \(I_A\sqrt{\det(I+V^*V)}\), while \([O_R:AD_A]=I_A|\det V|\).
Thus the additive term is \(\log I_A+\tfrac12\log|\det V|=\tfrac12\log(I_A[O_R:AD_A])\), always nonnegative.
The canonical choice for \(C\) realizes equality.
Any rational trace isometry can itself replace \(U\) in the comparison between metrics, since the total absolute determinant of the metric changes is one and \(D_A\) is fixed.
Also \(qG_A\subseteq G_A\cap\Gamma\subseteq G_A\), so intersection multiplies volume by a finite positive integer.
These facts require no reduction of \(A\) and use only the Gram formula from [C926 v1 (4)](../../claims/Yin_C_G0926_v1.md#graph).

### Uniform errors in the two coordinate changes

I checked (4) and (5) with the same fixed budget \(M\le B\).
Here is one explicit allowance for the implied constants.
Write \(\ell=\log(2d)\), \(r=e^{-1/d}\), \(h_i=\max(1,|\beta_i|)\), and put
\[
 A_0=2(d-1)B+(d-1)/2+d\ell,\qquad D_0=\sqrt{A_0\ell}.
\]
In [C909 v1](../../claims/Yin_C_G0909_v1.md#transfer) the normalized distance is the distance of the reflected points on the same side of the circle, and equals \(|1-u_i\bar u_j|\) on opposite sides.
This includes points on the circle and allows coincident reflections.
The scalar inequality at line 218 gives a lower-bound factor \(\sqrt r\) on each of the \(d(d-1)\) ordered off-diagonal factors.
Their unreflected distance product is \(|\operatorname{disc}P|\), with normalization \(\prod_i h_i^{2(d-1)}\).
The \(d\) diagonal factors cost at most \(-d\log(1-r)\).
Since \(1-r\ge1/(2d)\), the right side of (10) is at most \(A_0\).
The log series is absolutely convergent at \(r\), and summing over \(i,j\) gives \(|b_n|^2\).
Cauchy–Schwarz costs at most \(\sqrt\ell\) in the second factor, hence \(|\log P^\flat(rt)|\le D_0\) on the closed unit disk.
The scalar inequality gives \(r^{-d/2}=e^{1/2}\) in passing outward.
On the circle \(|1-\beta_i t|=h_i|1-u_i t|\), so the two upper bounds in (11) can be taken as \(D_0+1/2\) and \(D_0+1/2+B\).

Omitting the diagonal for root \(i\) gives the product in line 273 with the factor \(\prod_{j\ne i}h_j\le e^m\) and the missing factor \(1-r|u_i|^2\) in the denominator.
Thus
\[
 \sum_i\log^+|P'(\beta_i)|\le
 D_1=(2d-1)B+(d-1)/2+d(D_0+\ell).
\]
The negative logarithmic parts have sum at most \(D_1\) since the full log sum is \(\log|\operatorname{disc}P|\ge0\).
For a matrix \(T\) write \(J(T)=\tfrac12\log\det(I+T^*T)\).
Each singular value contributes between zero and \((\log 2)/2\) to \(J(T)-E(T)\).
Maximizing the products of singular values over exterior degrees, including zero, proves (12) and subadditivity of \(E\).
For invertible \(T\), \(E(T)-E(T^{-1})=\log|\det T|\).
Applying the row Gram bound to \([I\ V_P]\) and the row estimates of line 277 gives
\[
 E(V_P^{-1})=E(V_P)\le K_0=\tfrac d2\ell+(d-1)B+D_1/2.
\]
This handles both very small derivatives and the two real dimensions at a complex pair.

Only exterior points survive in \(Q^\star R^\star/(Q^\flat R^\flat)\), each with reflected value \(1/\bar b\).
The positive constant \(w(0)=e^{-M/2}\) fixes the sign in (14) since \(h\) and \(\sqrt{Q^\flat R^\flat}\) both take value one at zero.
The numerator square root is analytic in the open disk even with boundary zeros.
For a bounded analytic multiplier, orthogonality at radii increasing to one bounds the sum of squares of the first \(d\) product coefficients by the squared supremum times the polynomial coefficient norm squared.
Thus (11) bounds the expansions of the truncated numerator and \(Q^\star\) by \(d(D_0+1/2)\) and \(d(D_0+1/2+B)\).
Their truncated inverses cost the same by unit determinant.
Inversion here is in the truncated series algebra and needs no bounded analytic inverse.

The two coefficient reversals are unitary and (1) gives exactly \(V_R S T_d(h) S V_Q^{-1}\).
Multiplication modulo \(t^d\) gives (15), with \(e^{M/2}I\) costing \(dM/2\) forward and zero in reverse.
Each of \(E(U_1)+E(U_2)\) and \(E(U_1^{-1})+E(U_2^{-1})\) is bounded by
\[
 W_0=2K_0+d(2D_0+1+3B/2)=O_B(d^{3/2}\ell).
\]
Subadditivity in both directions bounds \(|E(U)-E(T_d(w))|\) by \(W_0\).
Both differences \(J-E\) belong to \([0,d(\log2)/2]\), so one further \(d(\log2)/2\) suffices for their difference.
Since \(I_C=1\) and \(J(T_d(w))=\log J_d(w)\) by the equality of row and column Gram determinants with the identity added, an absolute error allowance in (4) is
\[
 \mathcal E_0=W_0+\tfrac d2\log2+d\max\{B,(\log2)/2\}.
\]
The same allowance works as the subtracted error in (5), since \(W_0\) controls the inverse change and \(dB\) bounds the loss in the lower determinant estimate.

### The finite determinant input

I checked the following chain in [C858 v21](../../claims/Yin_C_G0858_v21.md#statement) for the normalized germ and the actual disk problem.
All the exterior points are simple.
The poles of the square in the \(t\)-plane lie outside the closed disk, and the denominator points in \(z\) are in the disk.
Their winding numbers give the corrections by the index at zero in [C855 v9](../../claims/Yin_C_G0855_v9.md#statement).
This applies to arbitrary admissible compact sets, including those with holes.

* On the compact double, \(2|F|\) simple branch values give first Betti number \(2|F|-2\) by the lifted triangulation.
  The holomorphic differentials in v21 have orders \(|F|-2-j\) at infinity.
  The real period map is bijective by dimension and the constant harmonic primitive test.
  At the two points over infinity, \(\eta_a\) for finite \(a\) has residues \(-1/2,-1/2\), while \(\eta_{\infty_\pm}\) has residues \(1/2,-1/2\) starting at the indicated point.
  Subtraction therefore leaves just the reflected and original residues \(+1,-1\), also for a pole over zero.
  Reflection cancels the real logarithms in the sum of the primitives, giving the Dirichlet normalization.
  Positivity, symmetry by the two small-circle fluxes and uniqueness give \(G_++G_-=-\log|t|\) and \(c=-G(P_-,P_+)\), with \(G_\pm=G(\cdot,P_\pm)\).
* The positive sheet of \(G_+-G_-\) supplies the required continuation outside the projected zero set and the disk.
  The expansion there has regular constant \(2c\).
  The positive superlevels have no bounded component by the maximum principle.
  At regular level \(s\) the flux is \(2\pi\), and Green's identity gives constant log-distance potential \(s-2c\) on the sublevel for the normalized flux measure.
  The smooth level gives mass \(O_s(h)\) on radius \(h\) disks, sufficient for continuity and finite energy.
  [C855 v7 (5)](../../claims/Yin_C_G0855_v7.md#energy) with the sign reversed and [decreasing compact continuity](../../claims/Yin_C_G0855_v6.md#continuity-for-this-decreasing-compact-sequence) give log capacity \(-2c\) in the limit.
  For any competitor the thickened equilibrium potential minus log capacity is nonnegative and zero in the interior by the area sub-mean test.
  At a boundary point the tangent interior disk covers at least a quarter of the area of each sufficiently small disk centered there, so upper semicontinuity and the same test give zero there as well.
  The positive regular superlevel thus lifts to two disjoint sheets by parity.
  The signed lift vanishes on the level, so the mixed Dirichlet integral places the normal derivative on \(G_+-G_-\) with no interface term.
  Each pole contributes \(2\pi\) times the corresponding regularized value.
  The energy of the difference tends to \(4\pi(2c+l_\epsilon+s)\ge0\) as the pole disks shrink.
  Taking \(s\downarrow0\) before \(\epsilon\downarrow0\) proves the opposite inequality for every competitor, hence \(L(F)=-2c\).
* Disjoint slits of nondecreasing radius exist by the common small angular twist, including coincident initial angles at different radii.
  The opened cover gives two disks linked by one band per branch value.
  Using the last edge as tree gives the integral cycle basis \(e_i-e_{|F|}\).
  Along slit \(i<|F|\) the two lifted halves form one arc avoiding the zero fibre.
  At a branch tip the numerator of the moving differential is divisible by \(s+v\) in the notation of v21, and removing \(ds/(s-v)\) leaves a jointly regular part.
  Locally fixed cycles therefore give continuous period corrections, tending to zero at boundary coalescence.
  A transverse pole crossing changes the raw argument by one turn up to orientation, since the singular term is \(d\arg(s-v)\) after the sign reversal.
  Detouring gives the continuous character at the crossing.
  The other basis loops have no crossing, hence the product lift is \(x+b(x)\) with bounded periodic \(b\).
  For target \(y\), Brouwer applies to \(y-b(x)\) on a closed ball of radius greater than \(\|y\|+\sup\|b\|\).
  Omitting endpoint factors and using symmetry and the sum identity bounds each cost at \(P_+\) by \(-\log|t(a)|\le\log|b_i|\).
  The total cost is at most \(M\) regardless of conditioning or the number of slits.
* The restricted coefficient norms \(r_k\) multiply to \(J_N(w)\) by Gram–Schmidt on the rows.
  For the upper bound the lifted pole is canceled by the first \(k\) vanishing coefficients.
  The sheet sum near a branch point is \(2|u(\zeta)|^2+2|\zeta||v(\zeta)|^2\), subharmonic also at zero.
  Its boundary mean is at most two and the value from \(P_+\) is \(e^{2kc}\) times the squared coefficient.
  Conversely the inverse character correction leaves an order-\(k\) function of modulus at most one with leading coefficient of modulus at least \(e^{-kc-M}\).
  Its even part and its odd part divided by \(w\) descend holomorphically across the simple branch points.
  On circles tending to the boundary the minimum of \(|w|^2\) tends to one for each fixed input.
  Orthogonality thus bounds each finite sum of squared coefficients of both parts together by one, and truncation preserves the required jets.
  Hence \(-kc-M\le\log r_k\le-kc+(\log2)/2\).
  Summing from zero through \(N-1\) gives \(N(N-1)L(F)/4\) with errors \(-NM\) and \(N(\log2)/2\).
  No common approach radius or convergence rate is used.
  At \(N=d\) these are exactly the errors used in \(\mathcal E_0\).

### The optional height comparison

Here \(e=a/2\) is a positive integer and reciprocity makes the powered minima agree with the \(P_j\) convention of [C858 v16](../../claims/Yin_C_G0858_v16.md#statement).
Every further power of the input at \(e\) retains full degree.
Thus \(F_e=F\), \(e\mu=M/6\), and the branch product for the compact curve has degree \(2d\), simple roots and measure \(6e\mu\).
The quotient defining the compact cut is reciprocal to \(h^2\).
A branch in a continuation domain cannot meet a simple zero or pole, so inversion preserves admissibility.
The theta comparison uses \(Z_e=[(0,-1)-(0,1)]\) and one symmetric theta divisor on that curve.

I checked [v16 (12)](../../claims/Yin_C_G0858_v16.md#interfaces) against its two inputs.
In [C858 v11 (2)](../../claims/Yin_C_G0858_v11.md#statement) the good-place sum uses [v9](../../claims/Yin_C_G0858_v9.md#statement) with \(\mathcal O(D_B-H)\) of degree \(g-1\).
Its double is canonical, and the direct image \(\mathcal O(-1)^{\oplus2}\) excludes the origin.
The fixed restriction determinant has multiplicity one by the simple moving zero test, and at good places its kernel modulo each \(p^s\) computes the same Smith depths as the [original jets](../../claims/Yin_C_G0858_v8.md#lifting).
The weights are \(\log p\) for valuation normalized by \(v_p(p)=1\).
Fixed-place approximation applies to the multiples off theta, with a finite set of values in the torsion case.
The starting point \(Z_e\) itself need not avoid theta.

In [v11](../../claims/Yin_C_G0858_v11.md#bounds) the adjacent contractions differ by the determinant of the two constant evaluations, of modulus two.
In rigidified frames the valuations at the two points have periodic increments by compactness, yielding the quadratic coefficient \((\bar u_+-\bar u_-)/2\) with only linear transition costs.
The [fixed-prime bound](../../claims/Yin_C_G0858_v5.md#scalar) uses the [shift-module liminf](../../claims/Yin_C_G0858_v4.md#hankel) to pass from rectangular Smith sums to leading minors.
Divisibility by the rectangular gcd alone would give the wrong direction.
Here the radical is integral by (8) and series inversion, and simple branch points exclude rationality.
The resulting limits on the same nonzero indices at the finitely many remaining primes combine with the good sum and [v10's compact-cut limsup](../../claims/Yin_C_G0858_v10.md#statement).
The discriminant bound gives \(0\le C_e-h_e\le(\log(2d)+12e\mu)/d\).
This use lies within the [v11 selection](../../claims/Yin_C_G0858_v11.md#decision-prime-limits), independently of existence of a strict discrepancy.

In [C855 v8](../../claims/Yin_C_G0855_v8.md#trial) the average of all root measures has the discriminant cross term of nonpositive sign and the nearest-distance cost from [DC5–DC8](../../claims/Yin_C_G0855_v4.md#a-discriminant-bound-for-all-nearest-separations).
The signed trial permits subtracting the swept circle charge.
The \(1/(2n)\) cross loss and twice \(1/(8n)\) in the radial term give \(3/(4n)\), and \(52u+2u=54u\).
Filling, parity on components and decreasing compact approximation allow arbitrary cuts.
At \(n=2d,\ u=6e\mu\) the resulting bound on \(L_e-C_e\) adds to the preceding estimate to give
\[
 0\le L(F)-h_e\le
 \frac{\log(64d)+28\log(2d)+348e\mu+3/4}{2d}.
\]
Thus the further cost in (4) is at most \((d-1)(\log(64d)+28\log(2d)+58M+3/4)/8\).
All square determinant limits fix the polynomial first.
The uniformity here comes from the explicit errors and plays no role in the proof of v21.

### Rank, matching and shrinking inputs

In (5) the change \(Z=U_1^{-1}(U_A-U)U_2^{-1}\) preserves the rank of \(A-C\), also after complexification.
For \(0\le r_0\le d\), the first \(i+r_0\) right singular directions intersect \(\ker Z\) in at least \(i\) dimensions.
Intersecting again with the last \(d-i+1\) directions of \(T+Z\) gives \(s_i(T+Z)\ge s_{i+r_0}(T)\).
At most \(r_0\) leading positive logarithms are lost.
This includes zero loss for \(r_0=0\), the empty comparison at \(d\) and a weaker bound for \(r_0>d\).

Each normalized factor of \(w^2\) is analytic on the closed unit disk with modulus one on the boundary.
The open disk of radius \(e^{-\rho}\) contains no zero, so the chosen root is holomorphic there and has modulus at most one.
Cauchy's bound from inside gives \(|[t^j]w|\le e^{j\rho}\) even with several nearest branch points.
The sum of \(d\) truncated shifts then gives \(\log^+\|T_d(w)\|\le(d-1)\rho+\log d\).
Using \(E(U_A)\ge E(T_d(w)+Z)-W_0\), the lower side of v21 (2) and the graph formula gives (5) with \(\mathcal E_0\) above.
Its constant is independent of \(A,r_0,a\) and the exterior configuration within the budget.
The extension to all allowed metrics uses the separate minimum for a trace isometry.

For fixed \(B,H>0\), (3) and (4) under either volume assumption give \(L(F)\le4(Hd+\mathcal E_0)/(d(d-1))\).
For [C855 v9 (10)](../../claims/Yin_C_G0855_v9.md#pairing), pairing unmatched siblings in a spanning tree would cost at most \(2s<\delta\) at \(s=s_0/4\) if every component away from the disk were even.
For an odd one, a missing distance level would enclose just those labels by the boundary of a union of disks in the unbounded complement of the filling, contradicting parity.
Lifting the arcsine probability from \([0,s/2]\) therefore gives log moment at least \(s_0/9\) and Green energy at most \(\log(32(1+(e^B+1)^2)/s_0)\) by the distance contraction.
Scaling the trial in [v9 (5)](../../claims/Yin_C_G0855_v9.md#variation) gives the claimed lower bound with \(c_B=1/81,\ C_B=32(1+(e^B+1)^2)\).
The present finite distinct nonempty set has \(\delta>0\).
The bound forces \(s_0<1\) eventually, and for \(s_0>d^{-1/4}\) the denominator is at most \(\log C_B+\frac14\log d\).
Taking square roots gives precisely the second bound in (17), also immediate below that threshold.
The minimization permits singletons and pairs from the same orbit.

For [C219 v10](../../claims/Yin_C_G0219_v10.md#bound) the original unit is nonzero and nontorsion.
All prime powers preserve degree here, so only the full-degree determinant branch is needed.
In [the finite Mat96 inequality](../literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula) all selected prime blocks are simple and disjoint by the original degree and positive measure.
For large \(L=\max(2,\log(d/|\operatorname{disc}P_{[1]}|^{1/d}))\), put \(s=\sqrt{(2\log2/3)L}\), \(x=s-\frac12\log s\).
With \(k=\lceil2L/x\rceil\) and \(k^2\) primes of size between \(e^x\) and a fixed multiple thereof as in [C219 v9](../../claims/Yin_C_G0219_v9.md#determinant), the numerator is at least \((2+o(1))k^2L\) and the denominator \(O(e^x k^4)\).
Since \(L/k^2\to(2\log2/3)/4\), this gives \(\mu\gg e^{-x}\).
Bounded \(L\) gives a positive floor already with one sufficiently large fixed prime and \(k=1\).
The integral nonzero discriminant gives \(L\le\max(2,\log d)\).
Hence \(\mu\to0^+\) requires \(d\to\infty\), with \(\log(1/\mu)=O(\sqrt{\log(2d)})\).
For every fixed \(A>0\), \(d^{-1/4}\ell/\mu^A\to0\) by taking logs.
The conclusion \(\delta(F)=o(\mu^A)\) retains both the fixed budget and the volume hypothesis.

### Salem constant and separated radii

A collision of Salem conjugates under a positive power would, after a Galois permutation, give a second conjugate of largest modulus.
Thus \(F=\{e^\nu,e^{2\nu}\}\) and \(\rho=2\nu\).
For [C855 v8 (3)](../../claims/Yin_C_G0855_v8.md#radial) a missed intermediate circle in a paired gap has odd corrected winding.
Lifting the radial equilibrium charge can only increase distances at fixed radii, hence can only decrease Green energy.
For the radial equilibrium charge the identity [v8 (6)](../../claims/Yin_C_G0855_v8.md#disk) bounds the swept density by one almost everywhere.
Lower semicontinuity gives that bound at the point one, where every unrotated Poisson kernel is maximal, so it also bounds the density after lifting.
This gives the lower comparison and the admissible paired segments realize equality on a single ray.
The [Joukowski calculation](../../claims/Yin_C_G0855_v8.md#real) uses leading coefficient one at infinity, and the real interval length bound uses capacity one quarter of length.

In [C855 v7 (4)](../../claims/Yin_C_G0855_v7.md#expansion) the geometry depends only on the real parameter \(u=\nu/2\), giving the segment with the required endpoints.
The vanishing gap integral fixes the numerator zero of the two-interval density.
After \(X(t)=2\cosh(u\sqrt t)\), the divided differences are uniform through the endpoints.
The outer weight in (18) there has mass \(\pi\) and mean ten, giving \(c_{\rm S}=(10-q_0)/2\) for the gap mean \(q_0\).
The substitution \(t=4\sin^2 v\) yields \(q_0=16(1-\mathbf E(1/2)/\mathbf K(1/2))\) with modulus \(1/2\).
The increasing tilt of the symmetric weight on \((0,4)\) gives \(2<q_0<4\).
Thus \(3<c_{\rm S}<4\) and \(L(F)=c_{\rm S}\nu^2/4-c_{\rm S}^2\nu^4/96+O(\nu^6)\).

On any hypothetical sequence with \(\mu,\nu\to0^+\), the fixed budget holds eventually and \(\nu\ge\mu\).
Consequently \(\ell/(\sqrt d\,\nu^2)\to0\), \(d\nu^2\to\infty\) and \(\log d=o(d\nu)\).
The quartic error vanishes relative to \(\nu^2\).
Inserting the expansion in (4) yields (18) with \(c_{\rm S}/16\), uniformly allowing varying dyadic exponents under these limits.
Equation (3) excludes bounded log volume per degree for the stated multipliers and metrics.
The intersection surcharge for \(C\) is at most \(d\log2\).
For \(\mathcal V_{\rm can}(A)=O(d)\), omit the nonnegative \(\log I_A\) and divide (5) by \(d^2\nu^2\).
Since \(((d-1)\rho+\log d)/(d\nu)\to2\), the liminf in (19) is at least \(c_{\rm S}/32\).
The metric extension has the same trace-isometry condition as (5).

For the last assertion at fixed \(B,\eta\), the first cosh difference alone gives
\[
 L(F)\ge\log(1+c_\eta\rho^2)
       \ge\frac{c_\eta\eta^2\nu^2}{1+c_\eta B^2},
 \qquad c_\eta=\frac{1-(1-\eta)^2}{4}.
\]
The factor \(1/4\) combines the quadratic Taylor coefficient with the factor \(1/2\) inside the logarithm in v8 (3).
The other differences are nonnegative.
The same error absorption gives divergence for \(\mu\to0^+\) even if \(\nu\) only stays bounded.
This separation is an additional sufficient condition for divergence.

### Scope checks

The [one-prime examples](../../claims/Yin_C_G0910_v6.md#range) at an odd denominator prime have coefficients integral at two, so the coefficient contraction still works there.
If any positive power were an algebraic integer, the original number would be integral over the algebraic integers by its monic power equation and hence integral over \(\mathbb Z\).
Its nonintegrality rules out every integral characteristic polynomial realization of that power.

In [C147 v125](../../claims/Yin_C_G0147_v125.md#tests), even exponents in the tested window permute the primitive roots of order \(U_i\) and send those of order \(2V_i\) bijectively to order \(V_i\).
A common factor gives an invariant graph on that summand.
Identical metrics and residue identification there give identical Gaussian laws, hence affinity one.
The [two-axis argument](../../claims/Yin_C_G0926_v7.md#gluing) instead takes rational coordinate projections using coprimality and excludes smaller invariant spaces by irreducibility.

I checked the distinction between the separate orders and the product order on a concrete instance.
Take \(H=4,\ U_1=35,\ V_1=143\) and \(S_0=z^4-6z^3-7z^2-6z+1\).
The trace polynomial is \(x^2-6x-9\) with roots \(3\pm3\sqrt2\), one above two and one strictly between \(-2\) and \(2\).
The latter real embedding precludes a square discriminant for the reciprocal quadratic over the trace field, so this is a Salem minimum.
We have \(S_0(2)=-71\), and \(2\) has order \(35\) modulo \(71\) since its powers at \(5,7,35\) reduce to \(32,57,1\).
At powers two and four the corresponding powered seed and \(\Phi_{35}\) still have a common residue root.
The product order maps into the separate orders with these evaluations forced equal, excluding a tuple with values zero and one.

The [Gaussian threshold](../../claims/Yin_C_G0926_v7.md#threshold) concerns a lower bound for affinity.
A volume alone cannot bound the Gaussian mass from above in rank at least two, as rectangular lattices of fixed arbitrarily large covolume and a side tending to zero illustrate.
The review yields neither that lower bound nor an obstruction to every rational graph.
It covers no completion decision for [G0001](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth) or the unrestricted problem.

### Source completeness and evidence used

I found no missing mathematical premise.
The following checked statements identify classical calculations in the candidate that have local proofs.

* [Keith Conrad, Con26g, The Different Ideal, Theorem 3.7, pp. 6–7](../../literature/pdf/Con26g--author.pdf#page=6) gives the dual of the power basis and exactly the lattice \(P'(\beta)^{-1}\mathbb Z[\beta]\) for an integral generator.
  I checked the theorem and interpolation proof in the [author edition](../literature/Con26g/readme.md#author-edition).
  The later maximal-order hypothesis in Theorem 4.3 is unnecessary here.
* [Bapat and Sivasubramanian, Identities for minors of the Laplacian, resistance and distance matrices, p. 3, Theorem 1 (1)](https://www.isid.ac.in/~rbb/identities.pdf#page=3) gives Jacobi's complementary-minor identity with swapped indices for the inverse.
  Its nonvacuous submatrix convention leaves the immediate endpoint cases to the calculation above.
* [Oliver Knill, Cauchy–Binet for pseudo-determinants, arXiv:1306.0062v3, p. 16, Corollary 8](https://arxiv.org/pdf/1306.0062v3#page=16) gives the polynomial identity for all minors including the empty one.
  Taking the two matrices to be \(\bar V,V\) gives the complex absolute squares since the source uses transpose.
* [Barbarino and Noferini, The Limit Empirical Spectral Distribution of Gaussian Monic Complex Matrix Polynomials, Theorem 2.1](https://link.springer.com/article/10.1007/s10959-022-01163-3) states the two inequalities for a perturbation of rank at most \(k\), crediting Thompson.
  The second one with \(k=r_0\) is the comparison at line 346.

These identify the known results without importing proofs or asserting priority.
The bibliography includes Con26g.
I found no entries for the other three references at inspection.
The remaining source work is to register those references and include the locators in the claim.

For v21 I accept [Hatcher, Hat02, Corollary 2.15, pp. 114–115](../../literature/pdf/Hat02--author-electronic.pdf#page=123) for the continuous finite-dimensional ball map.
I checked that passage directly, independently of the mapping-torus source unit.
I checked [Saff, Saf10, Theorems 1.9, 1.12, 3.1, (3.1)–(3.2) and Example 3.8](../../literature/pdf/Saf10--arxiv-v1.pdf#page=8) for the capacity convention, potential sign, finite-energy test and disk sweep.
The project proves the required equilibrium formulas, including the exterior correction with sign \(-\log|w|\) for original minus swept charge.
[Schippers and Staubach, SS23, Definition 2.13](https://link.springer.com/article/10.1007/s10013-023-00636-0) matches the local logarithmic pole and zero boundary values.
[Stanton, Sta75, §1, pp. 558–559](https://msp.org/pjm/1975/59-2/pjm-v59-n2-p26-s.pdf#page=3) describes the Green exponential and inverse character.
I agree with R1619's warning on the average in the proof of Lemma 3 on [p. 560](https://msp.org/pjm/1975/59-2/pjm-v59-n2-p26-s.pdf#page=5).
It would have pole coefficient \(1/n\) at each distinct lift, whereas v21 (3) uses the sum with coefficient one.
Neither that equality in Stanton nor a qualitative character existence assertion supplies the uniform estimate.

After the independent checks I compared the following findings at their actual scopes.

* [R1491](Yin_R_G1491_v1.md#finding), [R1587](Yin_R_G1587_v1.md#finding), [R1126](Yin_R_G1126_v1.md#finding), [R1122](Yin_R_G1122_v1.md#finding) and [R562 v1239](Yin_R_G0562_v1239.md#finding) agree on the graph convention, powered orders, congruence, reflection and interpolation respectively.
  The slope and entropy estimates supply no step of (3)–(5).
* [R1540](Yin_R_G1540_v1.md#finding), [R1533](Yin_R_G1533_v1.md#finding) and [R1530](Yin_R_G1530_v1.md#finding) cover the lower pairing estimate, radial and disk comparisons and the two-interval expansion.
  I reuse their source checks of the energy sign, Fourier uniqueness, Poisson bound and [classical interval formulas](../../claims/Yin_C_G0855_v7.md#sources).
* For the height interface I compared [R1541](Yin_R_G1541_v1.md#finding) and [R1528](Yin_R_G1528_v1.md#finding) and reuse their unchanged source checks of complex and local height comparisons.
  The smooth pointed curves, including genus one, meet the [Riemann–Roch](../literature/The26b/Yin_U006.md#the26b-u006), [relative Jacobian](../literature/Mil86/Yin_U001.md#jacobian) and [polarization](../literature/Mil86/Yin_U001.md#polarization) hypotheses.
  The [good reduction](../literature/BLR90/Yin_U001.md#good) identification applies only away from \(2\operatorname{disc}(P_{2e}P_{4e})\).
  The [normalization](../literature/dJM14/Yin_U001.md#normalization) and [fixed-place approximation](../literature/dJM14/Yin_U001.md#approximation) use a single symmetric ample divisor, with Theorem 4.1 on the multiples themselves.
* [R1463](Yin_R_G1463_v1.md#finding), [R1241](Yin_R_G1241_v1.md#finding) and [R1378](Yin_R_G1378_v1.md#finding) agree at the discriminant, denominator and cyclotomic interfaces.
  The omitted torsion guard in [Mat96](../literature/Mat96/Yin_U001.md#mat96-torsion-guards) is expressly satisfied here.

This is an agent proof review with external results accepted at the indicated statement and application scopes.
I did not re-audit the full external proofs, investigate historical priority or perform proof-assistant verification.
The strategy and development credits are provenance only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v10 statement](../../claims/Yin_C_G0926_v10.md#statement) | Complete lines 7–108 including all definitions, hypotheses, (1)–(5) and stated consequences. |
| [Finding](#finding) | [Metrics](../../claims/Yin_C_G0926_v10.md#metrics) | Ordinary trace dual of the given monogenic order, weighted form, real structure and normality. |
| [Finding](#finding) | [Lift](../../claims/Yin_C_G0926_v10.md#lift) | Unit-constant root, reversals, truncation and prescribed residue identification. |
| [Finding](#finding) | [Graphs](../../claims/Yin_C_G0926_v10.md#volumes) | Rational domains, indices, metrics and unnormalized log covolume. |
| [Finding](#finding) | [Bounds](../../claims/Yin_C_G0926_v10.md#bounds) | Full quantifiers in (1)–(5), metric extensions, equality, congruence and bounded budget. |
| [Finding](#finding) | [Dependency boundary](../../claims/Yin_C_G0926_v10.md#origin) | Precise role and current resolution of v21, excluding development history. |
| [Finding](#finding) | [Trace calculation](../../claims/Yin_C_G0926_v10.md#trace) | All of (6)–(7), rational extension, unimodularity, absolute weights and permissible rescalings. |
| [Finding](#finding) | [Integral comparison](../../claims/Yin_C_G0926_v10.md#congruence) | Recursion (8), exact kernel, index and log cost in (2), endpoint and both modulus choices. |
| [Finding](#finding) | [Metric minimum](../../claims/Yin_C_G0926_v10.md#minimization) | Bilinear phases, (9), all minors, both lattice indices, (3) and arbitrary trace isometries. |
| [Finding](#finding) | [Reflected products](../../claims/Yin_C_G0926_v10.md#reflected) | All factors, discriminant sign, ordered pairs, radii, convergence and constants in (10)–(11). |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_G0926_v10.md#evaluation) | Expansion calculus, both derivative tails and uniform forward and inverse costs in (12)–(13). |
| [Finding](#finding) | [Capacity](../../claims/Yin_C_G0926_v10.md#capacity) | Germ, bounded factors, (14)–(16), two-sided conversion to (4) and optional single-theta replacement. |
| [Finding](#finding) | [Rank change](../../claims/Yin_C_G0926_v10.md#rank) | All ranks in (5), coefficient radius, perturbation before coordinate changes, index and metric scope. |
| [Finding](#finding) | [Necessary pairing precision](../../claims/Yin_C_G0926_v10.md#pairing) | Both estimates (17), partial matching convention, intersection, all fixed powers of the shrinking measure. |
| [Finding](#finding) | [Shrinking inputs](../../claims/Yin_C_G0926_v10.md#salem) | One-ray geometry, elliptic coefficient, all limits in (18)–(19), separated radii and metric qualifications. |
| [Finding](#finding) | [Limitations](../../claims/Yin_C_G0926_v10.md#scope) | Nonintegrality, common torsion factors, invariant subspaces, order comparison and Gaussian limitation. |
| [Finding](#finding) | [C926 v1 conventions](../../claims/Yin_C_G0926_v1.md#statement) | Normality, singular expansion and real dimensions. |
| [Finding](#finding) | [C926 v1 (4)](../../claims/Yin_C_G0926_v1.md#graph) | Graph Gram formula only, without invoking the congruence hypothesis of its (5). |
| [Finding](#finding) | [C926 v7 residue laws](../../claims/Yin_C_G0926_v7.md#statement) | Congruence lattice and affinity definitions. |
| [Finding](#finding) | [C926 v7 powers](../../claims/Yin_C_G0926_v7.md#powers) | Full lists of powers and power-basis reduction at two. |
| [Finding](#finding) | [C926 v7 gluing](../../claims/Yin_C_G0926_v7.md#gluing) | Coprime irreducible actions and invariant axes only. |
| [Finding](#finding) | [C926 v7 threshold](../../claims/Yin_C_G0926_v7.md#threshold) | Scope of the proposed affinity lower bound only. |
| [Finding](#finding) | [C911 v1 (3)](../../claims/Yin_C_G0911_v1.md#digits) | Full-vector dyadic coefficient congruence including repeated reductions. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Contraction by one digit over the local integers. |
| [Finding](#finding) | [C345 v893](../../claims/Yin_C_G0345_v893.md#duality) | Coefficient in degree one below the modulus degree by interpolation only. |
| [Finding](#finding) | [C909 v1 notation](../../claims/Yin_C_G0909_v1.md#finite-band) | Reflected coordinates and their power sums. |
| [Finding](#finding) | [C909 v1 comparison](../../claims/Yin_C_G0909_v1.md#transfer) | Both cases of the normalized distance inequality, including circle points. |
| [Finding](#finding) | [C858 v21 disk problem](../../claims/Yin_C_G0858_v21.md#statement) | Distinct simple exterior set, winding and logarithmic normalization. |
| [Finding](#finding) | [C858 v21 germ](../../claims/Yin_C_G0858_v21.md#exterior-germ) | Branch values, reflection, scalar and sign at zero. |
| [Finding](#finding) | [C858 v21 volume](../../claims/Yin_C_G0858_v21.md#coefficient-volume) | Truncated coefficient multiplication, identity block and Gram normalization. |
| [Finding](#finding) | [C858 v21 (2)](../../claims/Yin_C_G0858_v21.md#determinant) | Both finite errors at length \(d\) uniformly for the actual varying sets and budget. |
| [Finding](#finding) | [C858 v21 Green functions](../../claims/Yin_C_G0858_v21.md#existence) | Construction, normalization and pole dependence needed for (2). |
| [Finding](#finding) | [C858 v21 capacity](../../claims/Yin_C_G0858_v21.md#capacity) | Nodal set and regular-level argument for the central coefficient. |
| [Finding](#finding) | [C858 v21 competitors](../../claims/Yin_C_G0858_v21.md#comparison) | Thickening, signed lifts, energy comparison and order of limits. |
| [Finding](#finding) | [C858 v21 characters](../../claims/Yin_C_G0858_v21.md#characters) | Unitary factors, slit homology, surjectivity and total loss in (5). |
| [Finding](#finding) | [C858 v21 coefficient rows](../../claims/Yin_C_G0858_v21.md#rows) | Upper and lower jet estimates, truncation and summation for (2). |
| [Finding](#finding) | [C858 v21 sources](../../claims/Yin_C_G0858_v21.md#inputs) | Brouwer, analytic conventions, source limits and separate comparison of factors. |
| [Finding](#finding) | [C858 v16 (4)](../../claims/Yin_C_G0858_v16.md#statement) | Powered input, single theta divisor, exponent convention and first comparison only. |
| [Finding](#finding) | [C858 v16 (12)](../../claims/Yin_C_G0858_v16.md#interfaces) | Two errors, signs, input matching and sum at half the smaller powered exponent. |
| [Finding](#finding) | [C858 v11 (2)](../../claims/Yin_C_G0858_v11.md#statement) | Fixed-input difference between compact capacity and the single theta height only. |
| [Finding](#finding) | [C855 v9 definitions and (10)](../../claims/Yin_C_G0855_v9.md#statement) | Corrected winding, partial pairing and lower estimate with a fixed budget. |
| [Finding](#finding) | [C855 v9 lower bound](../../claims/Yin_C_G0855_v9.md#pairing) | Odd component, interval lift and constants independent of label count. |
| [Finding](#finding) | [C855 v8 (1)–(3)](../../claims/Yin_C_G0855_v8.md#statement) | Disk error in the height comparison, radial bound, equality on one ray and length estimate. |
| [Finding](#finding) | [C855 v8 projection](../../claims/Yin_C_G0855_v8.md#radial) | Parity of radial gaps and swept equilibrium comparison. |
| [Finding](#finding) | [C855 v7 (4)](../../claims/Yin_C_G0855_v7.md#statement) | Geometric expansion and elliptic modulus convention. |
| [Finding](#finding) | [C855 v7 expansion](../../claims/Yin_C_G0855_v7.md#expansion) | Endpoint uniformity, coefficients and substitution of half the powered measure. |
| [Finding](#finding) | [C855 v7 potential](../../claims/Yin_C_G0855_v7.md#energy) | Equilibrium sign, finite-energy mutual integral and signed trials. |
| [Finding](#finding) | [C855 v6 AC4](../../claims/Yin_C_G0855_v6.md#continuity-for-this-decreasing-compact-sequence) | Nested compact limits for the capacity proofs. |
| [Finding](#finding) | [C219 v10](../../claims/Yin_C_G0219_v10.md#bound) | Original discriminant estimate on the nontorsion full-degree domain only. |
| [Finding](#finding) | [C219 v10 proof](../../claims/Yin_C_G0219_v10.md#overshoot) | Bounded range and full-degree determinant branch at the required scale. |
| [Finding](#finding) | [C910 v6](../../claims/Yin_C_G0910_v6.md#range) | Genuine denominator and congruence away from that prime only. |
| [Finding](#finding) | [C147 v125](../../claims/Yin_C_G0147_v125.md#tests) | Common torsion orders at tested even powers only. |
| [Finding](#finding) | [Measure and scope](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure and comparison with the unrestricted question only. |
