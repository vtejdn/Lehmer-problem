---
author: Yin
---

# Independent review of fixed-prime limits and the determinant-height identity

<a id="finding"></a>
## Finding on C0858 v11

At 2026-12-12T21:09 UTC I completed this independent mathematical review for Yin of the [whole fixed v11 candidate](../../claims/Yin_C_G0858_v11.md#statement), SHA-256 `B171A249C7C51A9C804EC12F07260FB74BB9D438EF13363E6923406D1DE47E1B`.
I worked in a separate review context, outside proof development, with the fixed object and instructions and without proposer discussion or defense.
I examined the statements, proofs and mathematical premises before comparing the corresponding R findings.
I used no prior verdict on v11.

**I recommend a proved assessment of (1) and (2), including (3)–(6), the exact good-prime statement and the conditional Salem consequence.**
The discrepancy is exactly the height for one copy of the specified theta divisor.
The sole qualification about the scope of the written proof concerns “need not” on line 45.
As a claim of actual strict inequality for some input, it needs a witness beyond the hypothetical sequence on lines 189–191.
The [strictness check](#strictness) confirms the assertion and identifies the limit of the evidence in v11.
This finding makes no adoption and gives no completion review of [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

### Inputs, index set and curve

I used the exact v8 hypotheses, including monicity, irreducibility over the rationals, reciprocity, constant one, positive total logarithmic measure and preservation of degree under every positive power.
Odd degree would force a root at \(-1\), so \(d\ge2\) is even.
The two powered orbits are simple by degree preservation and disjoint since equality of the orbits would equate \(2\mu\) and \(4\mu\).
In the constant-one convention reciprocity gives monic polynomials and the measures are still \(2\mu,4\mu\).
Hence \(n=2d\) and \(D_*\) is a positive integer.

The operation \(U(x)U(-x)=U_{\rm next}(x^2)\) acts on each coefficient by its signed square plus twice an integral polynomial.
It fixes integral inputs modulo two and sends congruence modulo two to congruence modulo four.
In particular \(A\equiv B\bmod4\).
Division by the series unit \(B\) and the binomial expansion of \((1+4Y)^{1/2}\) give the specified integral branch, since the nonconstant scalar coefficients have valuations \(j-v_2(j!)\ge1\) at two and root recursion is integral at odd primes.
The simple zeros of \(A/B\) preclude a rational square over every \(\mathbb Q_p\) and over \(\mathbb C\).
The leading Hankel criterion in v4 applies to \((f-1)/x\).
Indeed after a nonsingular block of size \(l\) the monic degree-\(l\) polynomial orthogonal to lower powers has a first nonzero pairing with some \(x^j\), \(j\ge l\), since a recurrence would give rationality.
Adjoining that polynomial and its successive shifts through degree \(j\) gives a zero mixed block and a nonsingular antitriangular block, also starting at \(l=0\).
Thus the single set \(\mathcal I\) is infinite.

On the two charts the second generator of the pushforward of the structure sheaf changes from \(y\) to \(x^{-d}y\), giving \(\mathcal O\oplus\mathcal O(-d)\) and genus \(g=d-1\).
Over characteristic zero and at \(p\nmid2D_*\) the simple branch points and the split sections at zero and infinity give smooth geometrically integral fibres.
The cover is finite flat over the projective line.
The frame \(1,y/B\) of the pushforward of \(\mathcal O(D_B)\) extends across \(B=0\) because multiplication by the local equation \(y\) gives \(y,A\), and the ratio is unchanged in the chart at infinity.
Consequently \(L_0=\mathcal O(D_B-H)\) pushes forward to \(\mathcal O(-1)^{\oplus2}\) and has no sections.
The divisors of \(x,B,dx/y\) are respectively \(Q_++Q_--H,2D_B-dH,(d-2)H\) in characteristic zero.
The first two identities also hold over the good bases.
Thus \(L_0^2\) is canonical, duality makes the effective locus for \(L_0+W\) symmetric, and the translate of the reduced \(W_{g-1}\) is irreducible and ample by Mil86 U001, including a single point for \(g=1\).
It avoids zero, though the proof never needs \(Z\) to avoid it.

### Translation, restriction and multiplicity

I checked [Mil86, Theorem 8.1 and the smooth case, pp. 27–28](../../literature/pdf/Mil86--jacobians.pdf#page=27).
The identity on the Jacobian is a permitted finite-type test and the section survives base change.
The two families in (3) classify \(W+Z\), hence differ by a pullback.
Their restrictions along \(\infty_+\) trivialize that factor since \(L\) misses this section.
A single algebraic isomorphism therefore suffices for all steps, even if multiples repeat.
The maps \(a_m\) are chosen recursively, with no periodicity imposed on them.

For \(k=d,\ r=2k\), the degrees of \(D\) and \(D-Q_\pm\) are \(g-1+r\) and \(g-2+r\), both strictly above \(2g-2\).
Riemann–Roch and vanishing of the first cohomology give ranks \(r,r-1\) and surjective evaluation.
I checked the base-change argument in v9 for both twists.
On an affine parameter open the two chart modules and their common localization are flat over the base by finite locally free pushforward and projectivity on each chart.
The affine Čech cokernel is finite since sufficiently negative translates of each first-chart generator lie in the second chart.
Fibrewise vanishing and Nakayama kill it.
The kernel then commutes with tensoring and is flat.
In a free summand presentation on the first chart the second generators have bounded highest Laurent degree, so the kernel is finite over the noetherian base and locally free.
The finite flat thickening \(kH\) has length \(2k\) on each fibre and its jet bundle commutes with base change as well.

The restriction has kernel the sections of \(\mathscr P_W(D_B-H)\) over fields and in the moving family over the dual numbers, by left exactness.
This identifies its support and suffices for the multiplicity test without assuming that sections of this small twist commute with reduction.
Over the algebraic closure, remove one branch point \(P_0\) from \(D_B\) to get \(E\).
Only the constant section survives from \(1,y/B\), and its zero divisor in \(\mathcal O(E)\) is the reduced \(E\).
At any \(P_1\in E\) the family \(\mathcal O(E-U)\) has a one-dimensional kernel at \(U=P_1\).
A first-order move sending a parameter at \(P_1\) to \(\epsilon\) prevents a nonzero kernel lift, since a unit times the simple zero evaluates to a nonzero multiple of \(\epsilon\).
Pullbacks from this local base are trivial.
Removing the invertible block of the restriction matrix leaves one nonzero entry in \((\epsilon)\), proving multiplicity one on the irreducible support.
This works for \(g=1\) and does not depend on the location of the auxiliary thickening.
It gives exactly \(\Theta_0\) for the new rank \(2d\), with no power of theta from the two sets of jets.

### The two contractions

Multiplication by \(x^m\) replaces \(D+mL\) by \(D+mH-2mQ_+\).
The pushforward calculation gives precisely the pairs in v10 (3), and dimension \(r\) gives independent coefficient rows of rank \(2m\).
The complementary minor of the last \(k\) coefficients in both polynomials keeps degrees below \(m\).
Clearing the first \(m\) coordinate columns leaves \(a_{m+i-j}\), which gives \(a_{i+j+1}\) after reversal with sign \((-1)^{m(m-1)/2}\).
Thus the exterior projection gives \(\pm\Delta_m\) over \(\mathbb Q\), including the empty determinant at zero.

At adjacent sizes the smaller plus kernel and larger minus kernel both realize sections for \(D+mL-Q_+\), since \(L-Q_-=-Q_+\).
In the larger ambient space put the two constant rows first.
On the two constant columns the rows are \((1,1),(1,-1)\), of determinant \(-2\), and they vanish on positive powers.
Dividing the remaining pairs by \(x\) gives exactly the smaller coefficient rows and order \(2m\) at \(Q_+\), which extracts \([x^m]s\).
The extra minus row had extracted \([x^{-m-1}]s\).
The rational functions coincide under this division.
This verifies the direction and the single factor \(2\) in v10 (5) over \(\mathbb Q\), hence over every \(\mathbb Q_p\).
The exterior vector never vanishes even when its projected minor does.

### Finite-place comparisons and error terms

Fix \(p\) and put \(v=v_p\), with \(v(p)=1\).
The height convention is \(|a|_p=e^{-v(a)}\).
Over the compact \(J(\mathbb Q_p)\) a finite disjoint refinement by clopen subsets of algebraic frame opens exists by the ball bases on projective charts.
Use the pieces also intersected with inverse images under \(T\).
The scalar of a fixed line isomorphism in these frames and its inverse are continuous and bounded there.
Consequently its valuation is bounded, integer valued and locally constant.
For a vector bundle isomorphism use its determinant.
This reasoning applies to identifications of the kernels, contractions in point frames and jet transitions, including at two, without choosing integral models at bad places.

The generators of \(\mathcal O(L)\) are \(x\) at \(Q_+\) and \(x^{-1}\) at \(Q_-\).
Thus \(s_{m+1}^\pm-s_m^\pm=u_\pm(mZ)\) with the signs as written.
By compactness the two locally constant functions are invariant everywhere under translations in a common neighborhood of zero.
Indeed use continuity of addition around each \((W,0)\), then a finite subcover in \(W\) and the intersection of the corresponding zero neighborhoods.
Taking differences in a convergent subsequence of multiples supplies \(j>0\) with \(jZ\) in that neighborhood.
The averages are sums of \(j\) integers divided by \(j\).
In particular
\[
 |s_m^\pm-m\overline u_\pm|
 \le S_\pm:=|s_0^\pm|+j\max_W|u_\pm(W)-\overline u_\pm|.
\]
Changing point frames introduces a bounded telescoping difference in the sum.
Changing the scalar of the fixed family isomorphism shifts both averages equally.

Let \(c_m^\pm\) be the valuation of contraction from the determinant of \(E_{mZ}\) to the kernel determinant in the chosen frames, with evaluation read in the point frame.
Let \(q_m\) be the determinant valuation of the kernel identification from the larger minus side to the smaller plus side.
Surjectivity identifies the determinant lines, so write \(|c_m^\pm|\le C_\pm,\ |q_m|\le Q\) uniformly.
In the raw functions the evaluation is point evaluation multiplied once by the scalar of \(a_m\), because the target generators are \(x^{\pm m}\).
On the kernel the two transports agree after applying (3), by \(a_{m+1}=(a_m\otimes1)\beta_{mZ}\).
Transporting the contracted vectors therefore gives the exact equality
\[
 b_{m+1}+s_{m+1}^-+c_{m+1}^-+q_m
   =v(2)+b_m+s_m^++c_m^+ .
\]
In particular there is no rank multiplier on either \(s_m^\pm\).
For \(F=v(2)+S_++S_-+|\overline u_-|+C_++C_-+Q\) one has
\[
 |b_{m+1}-b_m-2m\gamma_p|\le F,\qquad
 |b_m-\gamma_p m^2|\le |b_0|+m(F+|\gamma_p|),
 \qquad \gamma_p=(\overline u_+-\overline u_-)/2 .
\]
Here the sum of \(2i\) through \(m-1\) is \(m(m-1)\).
This proves (4) and (5) with \(2j\gamma_p\) integral, also across consecutive vanishing minors.

Write \(t(W)\) for the determinant of restriction to \(kH\) in the source and jet frames.
On each algebraic frame open over \(\mathbb Q\) it is a rational local equation for \(\Theta_0\).
The divisor \(\Theta_0-\operatorname{div}t\) misses that entire open.
I checked [Sil24, Silverman, Arizona Winter School 2024, Theorem 7.1(a)–(d), p. 38](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf#page=38).
Continuity for the residual divisor, additivity and the principal term \(-\log|t|_p=v(t)\) give
\[
 |v(t(W))-\lambda_p(W)|\le H_p
 \qquad (W\notin\Theta_0)
\]
by taking the maximum of the bounds on the finitely many compact pieces, including their points on theta for the residual function.
This bounds the difference even though the separate functions can be unbounded.
Rescaling the ordinary \(p^{-v}\) logarithm divides by \(\log p\), and the change to the origin normalization adds a constant.
No global sum in the torsion-average normalization of Silverman's Theorem 7.1(e)–(f) is used.

Let \(j_m\) be the valuation of the determinant of \(a_m\) on the jet target, directed from the bundle frame to the raw jets.
Since \(L\) is disjoint from \(kH\), the constant frame of \(\mathcal O(L)\) identifies successive raw targets.
The recursion on the whole thickening gives \(|j_m|\le |j_0|+mJ_p\), with \(J_p\) a bound on the absolute values of the determinant valuations of the fixed jet transition.
Only this determinant is needed, even for higher coefficients.
In \(z=1/x\), the jets of \(z^{k-1}s=z^{m+k-1}(U(1/z)+fV(1/z))\) use the descending pairs of degrees \(m+k-1,\ldots,m\).
The diagonal blocks have rows \((1,1),(1,-1)\) since \(A,B\) are monic.
There is no factorial in coefficient extraction.
On \(\mathcal I\) this gives
\[
 v(\Delta_m)+k v(2)=b_m+v(t(mZ))+j_m .
\]
The right side comes from first evaluating the transported top vector and then applying the target change.
It follows that the absolute error in the first equation of (1) is bounded by
\[
 |b_0|+H_p+|j_0|+k v(2)+m(F+|\gamma_p|+J_p).
\]
All auxiliary choices may be fixed once for \(P,p\).
The estimates involve no constant varying with \(m\), no uniformity across primes and no assumed uniform separation from theta.

### Intersection, real normalization and the common sequence

The divisor of \(x\) identifies \(L_0+mZ\) with \(\mathcal O((m-1)H+D_B-2mQ_+)\).
Over characteristic zero and every good \(\mathbb Z/p^s\mathbb Z\), \(x\) is a parameter along \(Q_+\) and \(2Bf\) is invertible there, so restriction to \(2mQ_+\) in the polynomial frame is \(U+fV\bmod x^{2m}\).
The same column reversal proves \(mZ\notin\Theta_0\) exactly on \(\mathcal I\).
At good primes the rank-\((g+1)\) restriction of v9 and this growing square restriction have the same kernel sections compatibly at every depth, up to a free base factor.
For either map a Smith coordinate of exponent \(e\) contributes one dimension to the image of the kernel at depth one from depth \(s\) precisely when \(e\ge s\).
Summing over \(s\) compares determinant valuations without assuming surjective reduction on sections or equal matrix sizes.

In v9 the determinant over the good DVR has generic multiplicity one by the same moving-point test.
It has no vertical divisor because the special fibre is integral and the origin has no kernel in that fibre.
The abelian scheme is the Néron model by BLR90 U001 and has connected special fibre.
I checked [dJM14, arXiv:1306.4030v1, §§3–4, pp. 4–6](../../literature/pdf/dJM14--arxiv-v1.pdf#page=4).
For symmetric \(\Theta_0\), scaling the common duplication function to \(\phi(0)=1\) gives \(-3\lambda_v(0)=0\).
The closure misses the origin at good primes, so Proposition 3.2 gives zero additive correction on the sole component.
Thus \(\lambda_p(mZ)=v_p(\Delta_m)\) exactly there.
This argument is needed for zero error, which does not follow merely from the asymptotic comparison.

Use Proposition 3.3 with the same divisor in both support conditions, ordinary real absolute value of weight one and finite weights \(\log p\) over \(\mathbb Q\).
For \(\mathcal B=\{p:p\mid 2D_*\}\) the resulting equality on every \(m\in\mathcal I\) is
\[
 \log|\Delta_m|
 =m^2h-\lambda_\infty(mZ)
   +\sum_{p\in\mathcal B}
      \big(v_p(\Delta_m)-\lambda_p(mZ)\big)\log p .
\]
In particular the real local height is subtracted once.
There is no factor two for complex embeddings in this rational height sum and no division by \(g\).
The support exclusion is needed only at \(mZ\).

At each fixed place, including a specified good prime or the real place, the local height is bounded below by effectivity and compactness using local equations as above.
For torsion the admissible orbit is finite.
Otherwise the multiples are distinct and dJM14 Theorem 4.1 applies with the ample Weil height represented by the symmetric canonical height.
For every \(\epsilon>0\) only finitely many admissible multiples have local height greater than \(\epsilon m^2h\).
This gives \(o_{P,v}(m^2)\) along all of \(\mathcal I\), even if \(Z\) is on theta, whereas invoking Theorem 4.2 directly would impose an extra condition.
Quadraticity and the torsion criterion agree with [Sil24, Theorem 5.4(a)–(b), pp. 25–26](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf#page=25).
Hence the fixed-place limits exist and the good-prime coefficient is zero.
The finite sum over \(\mathcal B\) can be passed to the limit on the same set.
The complementary good-prime sum is evaluated before taking its limit \(h\) as in v9.

### Gauss valuations and the fixed-prime upper bound

I checked v5 (1) for \(b=2,\ S=AB\), all \(n\) residues \(c_i=\pm1\), and the actual shift \(a_1,a_2,\ldots\).
In a finite splitting extension retain \(v(p)=1\) even if ramified.
The radius \(p^{-t}\) in v5 uses \(p^{-v}\), equivalently radius \(e^{-t}\) for the height absolute value.
Both give the same coefficient valuation \(v(w_j)+jt\) after scaling.
All roots \(\alpha_i\) of \(S\) are units.
Write \(\rho_{il}=v(\alpha_i-\alpha_l)\), \(t_i=\max_{l\ne i}\rho_{il}\), \(\delta_i=\sum_{l\ne i}\rho_{il}\) and \(D_p=v(D_*)=\sum_i\delta_i\).

For primitive \(U,V\) write \(R\) for the rational function denoted by \(Z\) in v5 (4), distinct from the Jacobian point.
The product \(RUV\) is polynomial and \(v_G(RUV)=v_G(R)\), by reduction of primitive factors.
Translation by \(\alpha_i\) and scaling to valuation \(t>t_i\) can only increase the Gauss valuation of this polynomial.
For rational \(t\) close enough to \(t_i\), avoid every zero on the evaluation circle, adjoining a scale and the roots as necessary.
With \(y=x-\alpha_i\) the inner linear factors have logarithmic derivative with \(y^{-1}\) coefficient one and the outer ones zero by geometric expansion.
Both expansions converge in the scaled Laurent norm, whose least terms multiply by nonzero Laurent reduction.
Only the chosen center contributes from the branch factors.
Thus the coefficient for \(R/S\) is \(2k_i-c_i\), where \(k_i\) counts inner zeros of \(U\) minus those of \(V\), with multiplicity.
It is odd, in particular nonzero, and the disjoint strict disks give \(\sum_i|k_i|\le a=\deg U+\deg V\).
Zeros at the limiting radius remain outside.
The valuation of the coefficient term is \(v(2k_i-c_i)-t\), an upper bound on the Laurent valuation.
The factor \(S\) adds exactly \(t+\delta_i\).
Letting \(t\downarrow t_i\) in the two finite polynomial minima gives
\[
 v_G(R)\le\delta_i+w_{i,t_i}(U)+w_{i,t_i}(V)+v(2k_i-c_i).
\]
The initial comparison was on the polynomial, so it requires no monotonicity for arbitrary rational functions.

The matrix with diagonal \(t_i\) and off-diagonal \(\rho_{il}\) has minimum probability energy \(E\le2D_p/n^2\) by testing equal weights and \(t_i\le\delta_i\).
At a minimizing weight the potential equals \(E\) on its support by transferring mass between any two positive coordinates.
For an integral root \(\beta\) of either polynomial maximize \(q_i=\min(t_i,v(\beta-\alpha_i))\) on that support.
For other supported indices \(l\), the ultrametric inequality gives \(\rho_{il}\ge q_l\), and \(t_i\ge q_i\).
Thus the weighted increment of this factor is at most \(E\).
A nonintegral root has no increment, and leading coefficients are included in the zero primitive valuation.
The weighted sum of both polynomial terms is at most \(2aD_p/n^2\).
The integer cost is at most \(\log_p(1+2a)\), zero at two.
For \(D_p=0\) the unit-radius translation is invertible integrally and some \(|k_i|\le a/n\), giving the sharper floor \(\lfloor\log_p(1+2a/n)\rfloor\).

For the first \(l+1\) columns, \(0\le l<m\), reverse a primitive relation of precision \(s\) into \(V\) and truncate \(fV\) through \(l\) to \(U\).
The first unit coefficient survives, and \(W=fV-U\) vanishes modulo \(p^s\) below order \(h'+l+1\) for \(h'=m+n-1\) rows.
Writing \(T_*=A'B-AB'\), one gets
\[
 RUV=2S(U'V-UV')-T_*UV=-2S(W'V-WV')+T_*WV .
\]
The degree is at most \(2l+n-1<h'+l\) and differentiation loses at most one Taylor order.
Hence \(s\le v_G(R)\) and \(a\le2l\).
This also rules out exact kernels.
The last \(m-l\) Smith input directions meet those first \(l+1\) coordinate directions nontrivially over \(\mathbb Q_p\).
Scaling to a primitive vector gives image precision at least the \((l+1)\)-st increasing Smith exponent.
Summing the resulting bounds for the maximal-minor gcd \(G_m\) gives
\[
 v(G_m)\le 2D_p m(m-1)/n^2+
 m\big(\max_i\delta_i+\log_p(1+4m)\big).
\]
The last term is \(o_{P,p}(m^2)\).

Divisibility \(G_m\mid\Delta_m\) gives a lower bound for \(v(\Delta_m)\).
I checked the passage through v4 (4).
An integral rational approximant of shifted rank \(r_s\) has at most \(r_s\) generators in each reduced block image by diagonalization.
Thus \(B_f(m)=\sum_s(m-r_s)_+\le v(G_m)\), and also \(B_f(m)\le v(\Delta_m)\).
The normalized denominator of an integral rational series is integral because coprimality and convergence exclude poles inside the unit disk.
Reversing the recurrence and lifting it with initial coefficients identifies \(r_s\) with the least monic shift relation degree at depth \(s\).
For finite rank the initial shifts generate the shift module \(M_s\) by cyclicity modulo \(pM_s\) and \(p^s=0\).
Their minimal count is \(\dim_{\mathbb F_p}(M_s/pM_s)=r_s\), and the recurrence detects a sequence from its first \(r_s\) entries.
At size \(r_s\) this works at every lower depth as well, so square Smith counts below \(t\le s\) equal \(r_t\) and equality holds in the square bound there.
If all ranks are finite they are unbounded by nonrationality and the leading-block test.
Between successive distinct positive ranks the normalized budget has the form \((am-b)/m^2\) for \(a,b\ge0\), with derivative \((2b-am)/m^3\), so its minimum occurs at an endpoint.
If instead \(s\) is the first infinite rank, at \(s=1\) the field test gives arbitrarily large unit determinants.
For \(s>1\) the lifted monic relation \(Q\) of degree \(r_{s-1}\) makes \(p^{1-s}Q(\mathrm{shift})^2(a_1,a_2,\ldots)\) integral and nonrecurrent modulo \(p\), since a recurrence would give one at depth \(s\).
In the monic basis using shifts of \(Q\) the mixed blocks have depth at least \(s-1\), and the leading inverse loses at most \(s-2\).
The Schur correction therefore has depth at least \(s\), also for the empty correction.
Arbitrarily large nonsingular residual blocks give only linear valuation growth there.
These cases justify the square liminf in v5 with the stated constant.

For v11 the limit on \(\mathcal I\) has already been proved for this prime.
Integrality gives \(\gamma_p\ge0\), and assigning \(+\infty\) elsewhere makes the all-index liminf exactly \(\gamma_p\).
Thus the v5 upper bound applies to the actual limit, without intersecting any prime-dependent minimizing sequences.
In fact \(2\mid D_*\) here since \(AB\) reduces to a nonconstant square modulo two.
The proof at two uses the general bound and retains the contraction and jet factors of two.

### The complex input and the quantitative comparison

I checked the v10 proof of the required limsup independently of the valuation argument.
In \(z=1/x\) the differential with leading term \(z^g dz/w\) has residues \(-1,+1\) at \(Q_+,Q_-\).
There are \(2g\) real period conditions by the double-cover Euler characteristic \(4-2d\).
The \(g\) lower differentials are holomorphic and independent, and the real period map is injective by constancy of a harmonic primitive on the compact surface.
Thus the periods can be made imaginary, including the puncture loops.
Antisymmetry fixes the constant in \(G\).
A positive component away from the pole would have an interior positive maximum, so the positive sheet projects bijectively and without branching onto the exterior of the projected zero set \(K_0\).
All branch points lie in this nonempty compact set.

The descended \(|G|\) is subharmonic also at its zeros and has expansion \(\log|z|+c+o(1)\).
The circular mean of \(|G|\) has slope one in \(\log r\) once the disk contains the support of \(\sigma=\Delta |G|/(2\pi)\), so \(\sigma\) has mass one.
I checked [CE11, arXiv:math/0607743v2, §3, Theorems 3.1–3.2, pp. 4–5](https://arxiv.org/pdf/math/0607743v2#page=5).
The squared distance there with \(dd^c=\Delta/(4\pi)\) gives the unsquared potential for \(\sigma\).
On disks containing the support the harmonic differences agree, and the limit at infinity gives potential \(|G|-c\) pointwise.
Its continuity and the bounded positive parts give absolute logarithmic integrability.
The expected log Vandermonde gives \(\log\operatorname{cap}K_0\ge-c\).
For the opposite sign the truncated Gaussian formula for \(\log r\) has modulus at most \(|\log r|\), the constant cancels at mass zero and the remaining Gaussian quadratic form is nonnegative by the absolutely convergent real monomial expansion on compact sets.
For the average of circles of radius \(\epsilon\) around \(l\) maximizing points this gives, with \(\delta_l\) the finite diameter,
\[
 (1-1/l)\log\delta_l(K_0)+(\log\epsilon)/l
 \le -c+2\sup_{\operatorname{dist}(z,K_0)\le\epsilon}|G|.
\]
Here the circle potential is the logarithm of the larger of radius and center distance, which handles overlapping circles as well.
Sending \(l\) to infinity and then \(\epsilon\) to zero proves \(\log\operatorname{cap}K_0=-c\).

For the complex norm the factors of modulus \(e^G\) have a pole at \(Q_+\) and a zero at \(Q_-\).
The maximum principle in the fixed frames bounds each disk norm by its boundary norm times a fixed metric ratio.
Thus the two norms on the common kernel differ by a fixed factor \(C\ge1\) in either direction.
The endpoint bounds on the dual evaluations are proportional to \(e^{-mc}\) and \(e^{mc}\), respectively.
For the reverse inequalities, maximizing basis tuples satisfy (8) by replacing one column.
After extraction the countably many overlap phases converge, and Cauchy estimates on a finite smaller cover give independent limiting sections by (8).
A nonzero limit has \(g-1+r\) zeros by the argument principle on disks around its zeros and uniform nonvanishing off them.
Failure of a lower estimate would force all \(r\) sections to vanish at the same endpoint.
Ratios to the first are independent meromorphic functions with pole bound of degree \(g-2+r\).
Invariant parts and anti-invariant parts divided by \(y\) descend rationally to the sphere, so Riemann–Roch bounds their dimension by \(r-1\).
This contradiction makes both comparison constants independent of \(m\).

With \(d_m^\pm=\|\ell_m^\pm\|_{m,*}\), complex Hahn–Banach extends the kernel forms at unit cost and determinant expansion along a minimal norm preimage of one costs at most \(r\).
The ratio \(\|\Omega_{m+1}\|_{m+1}/\|\Omega_m\|_m\) lies between \(2/(rC^{r-1})\) and \(2rC^{r-1}\) times \(d_m^+/d_{m+1}^-\).
The logarithmic main term is \(-(2m+1)c\), giving \(-cm^2+O_P(m+1)\) after summation.
Multiplication on the two jets by the local factors to power \(m\) contributes modulus \(\exp(km(G(\infty_+)+G(\infty_-)))=1\).
The remaining modulus is \(2^k\), and fixed-circle Cauchy bounds control all \(2k\) normalized forms.
For the lower limsup take a converging subsequence of powers at indices \(n_j\) in the countable product of phase circles, optionally including one compact metrizable group element.
Then powers at \(n_{2j}-n_j\ge j\) tend to the identity, and further extraction preserves the return.
The limiting basis is now in \(H^0(\mathcal O(D))\), and its jet determinant is nonzero since the kernel is \(H^0(L_0)=0\).
The maximizing basis wedge has norm between \(1\) and \(r!\).
Hence these indices eventually belong to \(\mathcal I\) and attain the quadratic coefficient.
The constants can be fixed for \(k=d\) and the chosen data because limiting unit tuples satisfying (8) form a compact set of bases.
No return time bound enters.

For each admissible cut, v6 with two singleton series \(1,f\), unit coefficients and residue differences odd at all \(n\) sites has \(2m+n-1\) rows available.
The first \(2m\) rows give the same shifted square determinant.
Each contour moment extracts \(a_{i+j+1}\), and symmetrization gives a squared Vandermonde and divisor \(m!\).
Its finite diameter exponent is \(m(m-1)\), or equivalently the v6 coefficient \(1/4\) multiplies \((2m)^2\).
Contour length and suprema cost \(O_\Gamma(m)\) in the logarithm for fixed input, and \(\log m!=o(m^2)\).
Filling preserves each finite diameter by the maximum principle one variable at a time.
The outer grid boundaries miss the filling and have winding one there, so the contour estimate passes to decreasing neighborhoods by maximizing tuples at fixed size and then taking the infimum over sizes.
This also excludes capacity zero since the attained limsup is finite.
Thus \(C_X=-c\) is the minimum in the specified plane.

The determinant is rational and the ordinary modulus agrees at the real place and in the complex estimate.
The normalized logarithms on \(\mathcal I\) converge by the finite sum above, and the other terms are \(-\infty\).
Therefore the limsup identifies the limit as
\[
 \lim_{\substack{m\to\infty\\m\in\mathcal I}}\frac{\log|\Delta_m|}{m^2}
 =C_X=h+\sum_{p\in\mathcal B}\gamma_p\log p .
\]
Only the finitely many primes in \(\mathcal B\) can have nonzero \(\gamma_p\).
Summing their upper bounds with weights \(\log p\) gives \(2\log D_*/n^2\).
Each Vandermonde row at a root \(\alpha\) of \(AB\) has Euclidean norm at most \(\sqrt n\max(1,|\alpha|)^{n-1}\).
Taking the squared determinant as in v5 gives
\[
 \frac{2\log D_*}{n^2}\le
 \frac{2\log n}{n}+\frac{24(n-1)\mu}{n^2}
 \le\frac{2\log n}{n}+\frac{24\mu}{n}.
\]
It uses \(m(AB)=6\mu\) with all embeddings counted.
For the unit disk and all exterior radial segments the exterior is simply connected on the sphere and the reciprocal branch is holomorphic there.
A single slit of logarithmic length \(v\) has capacity \(\cosh^2(v/2)\) with the disk by the Joukowski interval of length \(2+e^v+e^{-v}\).
The common-disk comparison in C0855 v2 bounds the logarithm for the union by the sum of the individual logarithms, by the minimum principle for the sum of the Green deficits minus the union deficit, harmonic across infinity.
For \(u_i=\log^+|\alpha_i|\), the lengths \(2u_i,4u_i\) cost at most \(2\log\cosh u_i+2\log\cosh(2u_i)\le5u_i^2\).
Summing gives \(C_X\le5E_2\le5\mu^2\).

### Salem specialization and limits

A positive power cannot identify two Salem conjugates, since conjugating one to the unique expanding root would give a second root of the same modulus.
Use any odd prime and the singleton mask \(\{0\}\) in C0855 v6.
The germ there is the inverse of the one here.
Neither branch can vanish or have a pole in a holomorphic continuation domain since its square would have even order there, whereas all zeros and poles of the rational quotient are simple.
At \(z=0\) the quotient is a unit and at infinity it is one.
In particular \(K_0\) is admissible for (AC2).

I checked the thresholds at this single-rotation scope.
In C0855 v4 the neutral count is \(2(d-2)\), the degree is \(2d\) and the total logarithmic measure is \(6\mu\).
The discriminant and nearest-distance estimate use at most six incoming neighbors, degree at most seven, thirteen matchings and multiplicity two, giving \(26n\log n+52n(6\mu)\) in (DC5).
The local radii in (DC6) lose at most \(1/(2n)\) on mutual energies.
The outer disk of radius \(\mu\) has modulus at least \(e^{3\mu}\) throughout.
Pri11 U001 applies to the simple integral polynomial of degree \(n\ge55\) with the supported test of radius \(e^4+1\) and Lipschitz bound \((2+\log(2e^4+3))/\mu\).
In (DC9)–(DC14) the resulting errors satisfy
\[
 \epsilon=O((\log d+\log(1/\mu)+1)/d),\qquad
 \eta=O\big(\mu^{-1}\sqrt{\log d/d}+(1+\log(1/\mu))/d\big)
\]
with absolute constants for \(0<\mu\le1\).
The accepted Smy08 (11) bound at the original degree gives \(\mu\ge(\log\log d/\log d)^3/2400\) for \(d\ge55\), using \(\log(1+t)\ge t/2\) for \(0\le t\le1\).
Thus eventually \(\eta\le\mu\) and \(\epsilon\le\mu^2/(\log(4/\mu)+5)\).
With \(L'=\log(4/\mu)\), the two self-energies are at most \(\epsilon,L'\), and the mutual energy is at most \(-3\mu+\eta\le-2\mu\) in the negative-log convention.
At outer weight \(t=2\mu/(L'+4\mu+\epsilon)\), the mixture has energy at most \(\epsilon-4\mu t+(L'+4\mu+\epsilon)t^2\).
Thus log capacity is at least \(4\mu^2/(L'+4\mu+\epsilon)-\epsilon\ge3\mu^2/(L'+5)\).
The filled-component argument of v5 excludes isolated single branch points by sign monodromy, and the nested square boundaries of v6 preserve the exterior condition and the same absolute degree threshold.
No numerical threshold is used.

Bounded degree and bounded roots allow only finitely many integral minima, so \(d\to\infty\) on the hypothetical sequence.
The lower bound just checked gives the asserted absolute \(\gg\) estimate and dominates \((\log d)/d\) by the same numerical degree bound.
Since \(n=2d\) and eventually \(\mu\le1\), (2) gives \(C_X-h=O((\log d)/d)=o(C_X)\).
Thus \(h/C_X\to1\), with eventual nontorsion.
All determinant limits fix \(P\) first.
No shrinking sequence, uniform convergence in \(P\), linear lower bound for \(h\) or solution of the [common problem](../../tasks/Yin_T_G0002_v1.md#contract) follows.

<a id="strictness"></a>
### Scope of the discrepancy sentence

At lines 45–46 the sum means \(\sum_p\gamma_p\log p\).
The difference from it is \(h\), positive exactly for nontorsion \(Z\).
The conditional comparison at lines 188–191 cannot by itself exhibit such an input.
If “need not” is selected as a separate existential assertion, the written argument omits that step.
This does not affect any displayed identity, estimate or conditional conclusion.

As a check on this distinction I tested \(P=x^2-4x+1\).
Its distinct positive inverse roots \(2\pm\sqrt3\) preserve degree under every power.
Here \(A=1-14x+x^2,\ B=1-194x+x^2\).
Direct multiplication verifies \(B(1+90x+13410x^2+2180250x^3)^2\equiv A\bmod x^4\).
Thus \(\Delta_2=90\cdot2180250-13410^2=16394400\ne0\).
Both 11 and 23 divide this number, while \(D_*=(14^2-4)(194^2-4)180^4\) is \(4\) modulo each.
In genus one a degree-zero bundle has a section precisely when trivial.
The v8 field tests therefore make \(2Z+[L_0]\) nonzero over \(\mathbb Q\) and zero at both good reductions.
At each such prime \(p\) the kernel has no prime-to-\(p\) torsion by [Milne, Complex Multiplication, v0.10, Proposition 6.10, p. 50](https://www.jmilne.org/math/CourseNotes/CM.pdf#page=50), applied over the complete \(\mathbb Q_p\) with the good abelian scheme.
A torsion order in both kernels would have to be a power of 11 and a power of 23.
Since \(2[L_0]=0\), this test indeed gives nontorsion \(Z\).

This is a reviewer check of truth, separate from the proof present in v11.
For adoption of the displayed results it suffices to read the sentence as identifying the missing term and its condition for vanishing.
For an unqualified existence claim, retain a proof in the responsible Claim and obtain independent inspection of that addition.
I do not certify my own test as an independently reviewed repair.

### Source completeness and prior evidence

I accept the established external inputs at the stated theorem and application scopes.
For the v11 uses I checked the indicated passages of Mil86, dJM14 and Sil24, including the distinction between changing a local additive constant and specifying a common global duplication function.
For Faltings I used the form in dJM14 Theorem 4.1.
For the Čech comparison, duality, polarization, good Néron model and standard height facts I also used the source evidence of [R1524](Yin_R_G1524_v1.md#finding) with the units bound below.
For the radical, leading minors, Gauss bounds and squared Vandermonde inequality I compared [R1497](Yin_R_G1497_v1.md#finding), [R1498](Yin_R_G1498_v1.md#finding) and [R1521](Yin_R_G1521_v1.md#finding).
The Mah64 attribution requested in R1498 is present in v5.
I compared [R1499](Yin_R_G1499_v1.md#finding) for the contour and R1086 [v1](Yin_R_G1086_v1.md#raw-p2-whole), [v3](Yin_R_G1086_v3.md#disconnected-salem-cut-whole), [v4](Yin_R_G1086_v4.md#exterior-salem-cut-whole) and [v5](Yin_R_G1086_v5.md#compact-exterior-salem-cut-whole) for the slit, arithmetic, exterior and compact-set interfaces.
Their source-proof limits, including the numerical statement in Smy08 independent of its resultant discussion, remain in force.

After checking the complex argument I compared [R1525](Yin_R_G1525_v1.md#finding) with the [v10 selection](../../claims/Yin_C_G0858_v10.md#decision-extremal-cut).
The first 18,325 bytes of v10 through its proof match the initially read candidate and R1525's SHA-256 `71D05C3DD68E5E47C64742C0967DD02C685BCFFBD31117D75FE57392146E5520`.
The appended assessment changes no premise.
I checked the complex extension step against [Harvard Math 212, The Hahn-Banach theorem, 31 October 2000, Theorem 1 and the complex case](https://abel.math.harvard.edu/archive/212_fall_01/lectures/Lecture_13-Oct_31/hahnbanach.pdf#page=1).
R1525 also gives the precise Sch21 extension and Auerbach basis locators.
I checked [Yat15, arXiv:1406.0832v1, p. 6](https://arxiv.org/pdf/1406.0832#page=6) for the differential comparison only.
The bibliography now includes Sil24, Sch21 and Yat15.
The two supplementary references used here for the extension cross-check and the strictness test, the Harvard notes and Milne's 2020 *Complex Multiplication*, lacked entries at inspection.
Their registration and the review index are outside the assigned single-file write.
I found no missing source premise for (1)–(6), no cycle through a proposed height test and no reliance on a draft or on the existence of shrinking Salem inputs.
This review does not include new audits of the original external proofs, proof-assistant verification, priority assessment or later substantive changes.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0858_v11.md#statement) | All input hypotheses, definitions, (1)–(2), every nonzero index, rationality, good-prime exactness, constants and the line 45 qualification. |
| [Finding](#finding) | [Translation](../../claims/Yin_C_G0858_v11.md#bundles) | Rigidification, (3), recursive identifications, base change, ranks, evaluations and common kernel. |
| [Finding](#finding) | [Finite charts](../../claims/Yin_C_G0858_v11.md#charts) | Clopen refinement, simultaneous period, generators, signs, bounded errors and rational averages in (4). |
| [Finding](#finding) | [Exterior vector](../../claims/Yin_C_G0858_v11.md#volume) | Transport on both kernel determinants, the factor two, the recurrence through zeros, frame dependence and (5). |
| [Finding](#finding) | [Theta and jets](../../claims/Yin_C_G0858_v11.md#theta) | Multiplicity, local equations, (6), the whole thickening, the jet determinant and the full error in (1). |
| [Finding](#finding) | [Limits and inequalities](../../claims/Yin_C_G0858_v11.md#bounds) | Fixed places, square liminf, good sum, complex limsup, all constants in (2), strictness scope and the conditional Salem deduction. |
| [Finding](#finding) | [Dyadic test](../../claims/Yin_C_G0858_v4.md#root-test) | Constant-one root at order two. |
| [Finding](#finding) | [Powered orbits](../../claims/Yin_C_G0858_v4.md#construction) | First two dyadic levels, congruence, full powers, disjointness and total measures. |
| [Finding](#finding) | [Rank identity](../../claims/Yin_C_G0858_v4.md#hankel) | Shifted rank and fixed-prime equality of lower limits in (4). |
| [Finding](#finding) | [Shift modules](../../claims/Yin_C_G0858_v4.md#rank-proof) | Leading blocks, Smith generator counts, attained ranks and both liminf cases. |
| [Finding](#finding) | [Scalar estimate](../../claims/Yin_C_G0858_v5.md#scalar) | Fixed-prime square part of (1) and the discriminant inequality of (2) with denominator two. |
| [Finding](#finding) | [Gauss estimate](../../claims/Yin_C_G0858_v5.md#local) | Valuation extension, disks, Laurent coefficient, cancellation, weighted increments and constants in (4) for all sites. |
| [Finding](#finding) | [Finite defect](../../claims/Yin_C_G0858_v5.md#finite) | Primitive vectors, shift, degree and precision in (5)–(6). |
| [Finding](#finding) | [Smith bounds](../../claims/Yin_C_G0858_v5.md#smith) | Rectangular sum and transfer to the square liminf at a single prime. |
| [Finding](#finding) | [Taylor data](../../claims/Yin_C_G0858_v6.md#joint) | Two singleton supports and the available rows at the square index. |
| [Finding](#finding) | [Contour](../../claims/Yin_C_G0858_v6.md#contour) | First 2m Taylor rows, coefficient extraction, capacity coefficient and contour limit. |
| [Finding](#finding) | [Square window](../../claims/Yin_C_G0858_v8.md#statement) | Exact input, integral branch, common index set, curve, divisors, good reductions and equivalent field test. |
| [Finding](#finding) | [Model](../../claims/Yin_C_G0858_v8.md#model) | Smooth bases, genus, direct images and divisors. |
| [Finding](#finding) | [Original jets](../../claims/Yin_C_G0858_v8.md#jets) | Restriction in characteristic zero and at every good depth. |
| [Finding](#finding) | [Original determinant](../../claims/Yin_C_G0858_v8.md#lifting) | Sign, theta membership and compatible Smith depth counts. |
| [Finding](#finding) | [Radial test](../../claims/Yin_C_G0858_v8.md#test) | Definition of the radial sum and (4) for the inverse unrotated radical. |
| [Finding](#finding) | [Good-part theorem](../../claims/Yin_C_G0858_v9.md#statement) | Single symmetric theta divisor, height, good primes and whole-index limit. |
| [Finding](#finding) | [Theta class](../../claims/Yin_C_G0858_v9.md#translate) | Class identity, duality, ampleness and exclusion of zero. |
| [Finding](#finding) | [Base change](../../claims/Yin_C_G0858_v9.md#family) | Relative family, restriction, arbitrary base change and application at the new degrees. |
| [Finding](#finding) | [Multiplicity](../../claims/Yin_C_G0858_v9.md#simple) | Moving-point test including genus one and transfer to the two infinity thickenings. |
| [Finding](#finding) | [Local normalization](../../claims/Yin_C_G0858_v9.md#local) | Common function, additive constants and exact good-prime identity at every allowed index. |
| [Finding](#finding) | [Fixed-place argument](../../claims/Yin_C_G0858_v9.md#limit) | Quadraticity, real and finite weights, torsion, approximation even for a starting point on theta and the good sum. |
| [Finding](#finding) | [Complex result](../../claims/Yin_C_G0858_v10.md#statement) | Same germ, coordinate, shift, admissibility and attained minimum equal to the limsup. |
| [Finding](#finding) | [Harmonic function](../../claims/Yin_C_G0858_v10.md#harmonic) | Periods, residues, signs and projected cut. |
| [Finding](#finding) | [Green constant](../../claims/Yin_C_G0858_v10.md#capacity) | Mass, potential normalization and the two energy comparisons. |
| [Finding](#finding) | [Exterior identities](../../claims/Yin_C_G0858_v10.md#spaces) | Rational polynomial realization, complementary minor and adjacent contraction in (3)–(5). |
| [Finding](#finding) | [Complex norms](../../claims/Yin_C_G0858_v10.md#norms) | Uniform kernel comparison and nondegeneration of both evaluations. |
| [Finding](#finding) | [Exterior growth](../../claims/Yin_C_G0858_v10.md#growth) | Contraction factors, summation, normalized jets and upper bound. |
| [Finding](#finding) | [Return sequence](../../claims/Yin_C_G0858_v10.md#return) | Lower limsup, invertible limit jets and minimality for arbitrary admissible cuts. |
| [Finding](#finding) | [Slits](../../claims/Yin_C_G0855_v2.md#argument) | (SC1)–(SC7) at the unit disk with the unrotated inverse. |
| [Finding](#finding) | [Trial measure](../../claims/Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces) | Vandermonde expectation and numerical inputs for the single rotation. |
| [Finding](#finding) | [Energy mixture](../../claims/Yin_C_G0855_v4.md#the-energy-mixture-and-the-single-rotation-conclusion) | Original degree, single-rotation errors (DC5)–(DC14) and eventual lower constant. |
| [Finding](#finding) | [Exterior graphs](../../claims/Yin_C_G0855_v5.md#argument) | Filled components and the single-radical case of (EX2). |
| [Finding](#finding) | [Compact cuts](../../claims/Yin_C_G0855_v6.md#statement) | Unrotated (AC2), absolute eventual threshold and comparison to log degree divided by degree. |
| [Finding](#finding) | [Compact approximation](../../claims/Yin_C_G0855_v6.md#argument) | Decreasing diameters, preservation of exterior continuation and uniform passage to compact sets. |
| [Finding](#finding) | [Numerical benchmark](../../claims/Yin_C_G0147_v5.md#reuse-and-source-scope) | Smy08 (11) at the original degree only. |
| [Finding](#finding) | [Potential convention](../../claims/Yin_C_G0345_v904.md#area) | CE11 Riesz and Jensen normalization only. |
| [Finding](#finding) | [Curve duality](../literature/The26b/Yin_U006.md#the26b-u006) | Riemann–Roch on the smooth proper geometric fibres and the complex double cover. |
| [Finding](#finding) | [Jacobian](../literature/Mil86/Yin_U001.md#jacobian) | Pointed representability and family twists over the field and the good bases. |
| [Finding](#finding) | [Polarization](../literature/Mil86/Yin_U001.md#polarization) | Irreducible ample theta translate and genus one. |
| [Finding](#finding) | [Néron model](../literature/BLR90/Yin_U001.md#good) | Smooth proper abelian scheme over the good DVR. |
| [Finding](#finding) | [Local and global heights](../literature/dJM14/Yin_U001.md#normalization) | Duplication at zero, intersection constants and precise scalar weights. |
| [Finding](#finding) | [Approximation](../literature/dJM14/Yin_U001.md#approximation) | Theorem 4.1 at an arbitrary fixed place for the rational points outside theta. |
| [Finding](#finding) | [Discrepancy estimate](../literature/Pri11/Yin_U001.md#pri11-u001) | Degree, simplicity, support and Lipschitz bounds for the single-rotation input. |
| [Finding](#finding) | [Dobrowolski input](../literature/Smy08/Yin_U001.md#smy08-u001) | Reported numerical statement as retained in C0147 v5 and its source-proof limitations. |
