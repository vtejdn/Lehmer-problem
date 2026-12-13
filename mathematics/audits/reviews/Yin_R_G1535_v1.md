---
author: Yin
---

# Independent review of branch matchings and the height along powers

<a id="finding"></a>
## Whole proof of C0858 v13

At 2026-12-12T21:38 UTC I completed this independent mathematical review for Yin of the [fixed candidate](../../claims/Yin_C_G0858_v13.md#statement), lines 1–255, SHA-256 `5F0EC993BA8BA913272256FE3E5D18C4E147DF3D3B6F9C6C3E916AA0654F3205`.
I was the reviewing Codex agent in a separate context and took no part in development or repair.
I received the fixed input and the review instructions without proposer discussion, defense or a prior verdict on v13.
I formed my findings from the statement, proof, dependency arguments and source evidence before consulting the corresponding project review findings.

**I recommend a proved assessment of (1)–(3), with (2) under its matching hypothesis, including the two classes, eventual nontorsion and the stated order of limits.**
I found no unresolved mathematical premise in the proof, including (4), the reflection equivalence and (5).
The two attribution items below concern steps proved in the candidate.
This finding makes no adoption and gives no completion assessment of [G0001](../../tasks/Yin_T_G0001_v1.md#contract) or its [unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract).

### Powered inputs and the two determinant limits

Positive total logarithmic measure excludes roots of unity by irreducibility.
Reciprocity pairs the roots by inversion without fixed points, so \(d\) is even and at least two.
They are algebraic units.
For \(e\ge1\) the powered orbit still has \(d\) distinct members and is closed under inversion.
Thus \(P_e\) is the monic integral reciprocal minimum of \(\alpha_1^e\), with constant term one, measure \(e\mu\) in logarithms, and the same degree property by using exponents \(ej\).
The full orbits of exponents \(2e,4e\) have different positive measures and cannot intersect.
This proves distinctness for every \(e\), including the exclusion of torsion quotients between any two different \(\beta_i\).

Fix \(e\) and put \(A=P_{2e}, B=P_{4e}, S=AB\).
These are the v8–v11 data at \(P_e\).
The operation \(U(x)U(-x)=U_{\rm next}(x^2)\) has signed squares on the diagonal and twice integral cross terms.
It fixes the coefficients modulo two and takes congruence modulo two to congruence modulo four.
Hence \(A\equiv B\bmod4\).
The root \(f=\sqrt{A/B}\) with \(f(0)=1\) is integral by recursion at odd primes and \(v_2(4^j\binom{1/2}{j})=j-v_2(j!)\ge1\) for \(j>0\).
The simple orders of \(A/B\) exclude rationality over every characteristic-zero splitting extension.
The shift for \(f=\sum a_jx^j\) is always \(a_1,a_2,\ldots\).
Write \(\Delta_m=\det(a_{i+j+1})_{0\le i,j<m}\) and \(\mathcal I_e=\{m\ge1:\Delta_m\ne0\}\).
For the field criterion in v4, after a nonsingular leading block of size \(l\), the monic degree-\(l\) orthogonal polynomial has a first nonzero pairing with some \(X^j\), \(j\ge l\), since a recurrence would imply rationality.
Adjoining it and its shifts through degree \(j\) gives a zero mixed block and a nonsingular antitriangular block, starting also from \(l=0\).
Thus \(\mathcal I_e\) is infinite.

On this one set the limits in line 21 are respectively
\[
 C_e=\lim\frac{\log|\Delta_m|}{m^2},\qquad
 h_e=\lim\frac{1}{m^2}\sum_{p\nmid 2\operatorname{disc}S}v_p(\Delta_m)\log p .
\]
I checked the following interfaces of v8–v11 for those equalities.

* The smooth double cover has \(g=d-1\).
  The two chart bases \(1,y/B\) for the direct image of \(\mathcal O(D_B)\) give \(H^0(L_0)=0\) for \(L_0=\mathcal O(D_B-H)\), where \(H\) is the infinity fibre and \(D_B\) the reduced ramification above \(B\).
  The divisors of \(B\) and \(dx/y\) give \(L_0^2\simeq\omega_X\), so duality makes the effective translate symmetric.
  It is ample as a translate of \(W_{g-1}\) and misses zero by the section calculation.
  With \(Z=[Q_--Q_+]\), the divisor of \(x\) gives \(L_0+mZ=\mathcal O((m-1)H+D_B-2mQ_+)\) up to isomorphism.
  Restriction of \(U+fV\) through \(2m-1\) eliminates the first \(m\) coordinate columns and reverses the remaining block to \(\Delta_m\) with sign \((-1)^{m(m-1)/2}\).
  Exactly the indices in \(\mathcal I_e\) have \(mZ\) off theta.
* The large twists in v9 and v11 have degree \(g-1+r\) with \(r=g+1\) or \(2d\).
  First cohomology vanishes even after subtracting one point.
  The two affine charts give a difference map between flat modules with finite cokernel vanishing on fibres, so the kernel commutes with base change as in v9.
  The pointed Picard family is unique up to a base twist, which cancels in the equal-rank determinant and is trivialized along \(\infty_+\) for the translation in v11.
  The determinant cuts out **one** theta divisor.
  Removing one point from \(D_B\) leaves only the constant section, with simple zeros at the remaining points.
  Moving one such zero to first order prevents a lift of the one-dimensional kernel, forcing first-order vanishing of the determinant, even for \(g=1\).
  This tests the same degree-\(g-1\) bundle for both restrictions.
  At good primes the origin test excludes a vertical component.
  Both the fixed and growing restrictions have the same kernel sections at every depth, compatibly under reduction, so their counts of Smith exponents at least \(s\) agree.
* At good primes the connected Néron fibre and the normalization \(\phi(0)=1\) give \(\lambda_p(mZ)=v_p(\Delta_m)\) with no additive term.
  In the global sum over \(\mathbb Q\) the real weight is one and \(|p|_p=\exp(-1)\) has weight \(\log p\).
  For each fixed place the local term is bounded below by effectivity and is \(o_{P,e,v}(m^2)\) on \(\mathcal I_e\).
  For torsion the off-divisor orbit is finite.
  Otherwise the multiples are distinct and de Jong–Müller Theorem 4.1 applies with the ample height \(m^2h_e\), even if \(Z\) itself is on theta.
  Removing infinity and the finitely many bad primes from the global sum proves the second limit.
* For every finite place, translation identifies the two adjacent evaluation kernels since \(Q_--Q_+-Q_-=-Q_+\).
  The constant rows \((1,1),(1,-1)\) give a contraction factor \(\pm2\) of valuation \(v_p(2)\) across every step, including zero minors.
  The point frames use \(x,x^{-1}\) at \(Q_+,Q_-\).
  Their valuation increments are locally constant on a compact group and hence periodic along the orbit by a common small translation \(jZ\).
  Thus the change of determinant valuation in v11 (5) is \(m(\bar u_+-\bar u_-)+O_{P,e,p}(1)\), with \(v_p(2)\) absorbed once per step.
  The \(dH\) jet transition costs \(O_{P,e,p}(m+1)\) in total and the raw jet determinant costs \(d\,v_p(2)\).
  The local equation contributes \(\lambda_p(mZ)+O_{P,e,p}(1)\) by continuity of the residual local function in compact frame pieces.
  This gives the full limit \(v_p(\Delta_m)/m^2\to\gamma_{p,e}=(\bar u_+-\bar u_-)/2\) on \(\mathcal I_e\).
  It is nonnegative by integrality and vanishes at good primes.
* Adding the finite bad-prime sum proves convergence of the total normalized logarithm to \(h_e+\sum_p\gamma_{p,e}\log p\).
  In v10 the odd harmonic primitive has real periods zero and opposite logarithmic poles, and its projected absolute value has expansion \(\log|z|+c+o(1)\).
  Its Riesz mass is one by the radial mean, with logarithmic potential \(|G|-c\), giving log capacity \(-c\) on the projected zero set by the two energy comparisons there.
  For the fixed excess \(k=d\), the weighted dual evaluations have sizes comparable to \(\exp(-mc)\) and \(\exp(mc)\).
  Indeed, a vanishing rescaled norm would give \(2d\) independent limiting sections all vanishing at that point, whereas division by one of them and Riemann–Roch leave dimension \(2d-1\).
  The adjacent ratio contributes \(-(2m+1)c+O_{P,e}(1)\) to the log norm.
  The normalized jets have absolute determinant factor \(2^d\) since the two sheet moduli cancel.
  At returns of the overlap phases the limiting jet kernel is \(H^0(L_0)=0\).
  This gives limsup \(-c\) for the same shifted minors.
  The two singleton series \(1,f\) in the contour argument yield the squared Vandermonde with exponent \(m(m-1)\) on the finite diameter, hence coefficient one at scale \(m^2\).
  This compares with every admissible cut.
  Omitted indices contribute \(-\infty\), so this limsup identifies the first limit with the minimum in the \(z=1/x\) plane.

No prime-dependent subsequences have been intersected and no infinite sum of fixed-place limits has been substituted for the good part.

### Odd classes, scaled valuations and rational ranks

The Galois action is transitive on places above \(p\) and permutes the matching set.
Thus the maximum is independent of the place and is attained, finite and nonnegative.
All \(\beta_i^e\) are units, so inversion to \(a_i\) preserves the difference valuations.
Outside the discriminant primes they all vanish.
At any allowed \(t>b_{p,e}\) the ultrametric inequality gives a partition by strict distance valuation \(>t\).
Even sizes throughout would produce a matching of minimum \(>t\).
An odd class therefore exists and has odd signed sum for the two orbits.

Keep \(v(p)=1\) on every finite local extension.
The disk radius in the \(p^{-v}\) convention is \(p^{-t}\), giving weight \(v(u_j)+jt\).
One can adjoin a scale of rational valuation \(t\) and all the polynomial roots.
Perturb the radius within the same branch partition to avoid all zeros of \(U,V\) on the circle.
The expansions for interior and exterior zeros then converge in the scaled Laurent norm.
Here \(Z\) denotes the rational logarithmic derivative difference of v13, line 87.
Reduction of the finitely many minimal terms gives a nonzero Laurent polynomial and proves multiplicativity.
With multiplicities \(N_U,N_V\) inside the disk the coefficient of \((x-a)^{-1}\) is
\[
 q=2(N_U-N_V)-\sum_{i\in I}c_i,\qquad
 0<|q|\le 2k+2d .
\]
Indeed each count lies in \([0,k]\) and the signed sum is odd.
This includes zeros at the center, common factors and \(k=0\).
Thus \(w_t(Z)\le v(q)-t\le\log_p(2k+2d)-t\), with \(v(q)=0\) at two.
Multiplying by \(SUV\) clears the simple fractions and gives a nonzero polynomial.
Translation by a unit preserves the unit Gauss valuation in both directions, so a primitive polynomial of degree at most \(k\) has weight at most \(kt\).
Consequently
\[
 v_G(D)\le w_t(S)+2kt+\log_p(2k+2d)-t .
\]
Continuity of the polynomial minima handles any original radius meeting zeros of \(U,V\).
Dropping \(-t\) gives (4), with \(w_t(S)=\sum_i\min(t,v(a-a_i))\) fixed independently of the approximant.

A monic recurrence on the shifted sequence reverses to a denominator with constant one and gives numerator degree at most its length, including the free constant coefficient.
The converse uses coefficients above the maximum of the two degrees.
A reduced integral rational series has no denominator zero in the open unit disk by convergence and coprimality.
Thus the reciprocal roots are integral, giving an integral normalized denominator and then an integral numerator.
The congruence at zero gives \(U(0)\equiv1\bmod p^s\).
Write \(T=A'B-AB'=S\sum_i c_i/(x-a_i)\).
Substituting \(U=fV-W\) into \(2S(U'V-UV')-TUV\) cancels \(2Sf'V^2-TfV^2\).
The remaining \(-2S(W'V-WV')+TWV\) has depth at least \(s\) since differentiation preserves coefficient divisibility.
This argument uses full series agreement and requires no finite-window extension.

For clarity I checked both cases of v4 (4).
The minimum rank is the minimum degree of a monic annihilator modulo \(p^s\), by lifting the recurrence and initial values.
When finite it is the dimension of the shift span modulo **its own** multiple by \(p\), since the first independent shifts in that quotient generate by iteration through \(p^s=0\).
Smith reduction then bounds the number of exponents below \(s\) in the leading block by \(r_s\).
At size \(r_s\) the first shifts generate at all lower precisions and that many coordinates detect each sequence.
Thus the counts are exact there, including the empty block.
If all ranks are finite they are unbounded by nonrationality and the leading-block criterion.
Between successive distinct positive ranks the budget divided by \(m^2\) is \((am-b)/m^2\) for \(a,b\ge0\), minimized at an endpoint.
If the first infinite rank is at \(s=1\), reduction gives arbitrarily large unit determinants.
If the first infinite rank occurs at \(s>1\), take the lifted degree-\(r_{s-1}\) recurrence \(Q\).
Applying \(Q\) twice to the shifted sequence and dividing by \(p^{s-1}\) gives a nonrecurrent sequence modulo \(p\), since a recurrence would lift after multiplication by \(Q^2\).
The mixed blocks in the monic basis have depth \(s-1\) or more, and the leading inverse loses at most \(s-2\).
Thus the Schur correction has depth at least \(s\), also for the empty leading block.
Unbounded nonsingular residual blocks of size \(j\) cost exactly \((s-1)j\) beyond that leading valuation, giving zero quadratic liminf.

Each finite \(r_s\le k\) now forces \(s\le w_t(S)+2kt+\log_p(2k+2d)\).
Counting such precisions for \(0\le k<m\) counts each \(s\) exactly \((m-r_s)_+\) times, zero for infinite rank.
The bound is \(tm(m-1)+m w_t(S)+m\log_p(2m+2d)\).
The checked equality of liminfs gives an upper bound \(t\) for the normalized determinant liminf.
The latter is \(\gamma_{p,e}\) because the entire nonzero set has that limit and all other valuations are \(+\infty\).
Taking \(t\downarrow b_{p,e}\) last proves the first assertion even for \(b_{p,e}=0\).
No error term must be uniform in \(t,p\) or \(e\).

### Capacity of the exterior cut

The closed disk of radius \(R_e=\exp(4e\rho)\) has capacity \(R_e\) and its exterior including infinity supports the required branch by simple connectivity.
Choose \(\beta_i\) of largest modulus and put \(\xi=\beta_j/\beta_i\) for \(j\ne i\).
If \(|\xi|<1\) then \(|1-\xi^e|\ge1-|\xi|\).
For \(|\xi|=1\) take \(D_\xi=[\mathbb Q(\xi):\mathbb Q]\) and \(l\) nearest to \(e\arg(\xi)/(2\pi)\).
The form \(e\log\xi-2l\log(-1)\) is nonzero and the coefficients have magnitude at most \(2e\).
I checked the [Baker–Wüstholz bound, Wus02 §5, pp. 5–6](https://assets.cambridge.org/97805218/07999/excerpt/9780521807999_excerpt.pdf#page=5).
For \(D=D_\xi\) the bound in the source unit uses
\[
 C(2,D)=18\cdot3!\cdot2^3(32D)^4\log(4D),\qquad
 h'(L)\le\max(\log(2e),1/D),\quad
 h'(\xi)\le h_{\rm abs}(\xi)+\pi/D,\quad h'(-1)=\pi/D .
\]
Inside distance \(1/2\) of one the chosen form is the principal logarithm and has modulus at most twice the distance.
Outside, a loss of \(\log2\) suffices.
There are only finitely many ratios for \(P\), so the nearest distance \(\delta\) from \(\beta_i^e\) is at least \(R_e\exp(-O_P(\log(2e)))\).

The involution fixes every ramification point, so the odd primitive in v10 vanishes there.
For arbitrary admissible cuts I checked the construction in C0855 v8, lines 127–138, directly.
The exterior rational function has precisely the \(2d\) simple orders at the roots of \(z^{2d}S(1/z)\), with none at zero or infinity.
The closed dyadic square unions meeting the cut decrease to it and their exterior domains lie in the continuation domain.
All branch points lie in each filling.
A small exterior loop around just one filled polygonal component exists by finite separation and thickening.
The component is full, so the thickening can avoid a path from each other component to infinity, keeping those components outside its outer loop.
A component containing a single branch point would give odd winding of the radicand, impossible for the square of a single-valued function.
The polygonal fillings give paths between roots in each such component, including at vertex contacts.
One can see the finite graph by subdividing the filled squares with the roots included as vertices and retaining the edges.
The graph lies between the boundary and the filling, so polynomial maximum modulus in each Vandermonde variable gives it the same capacity as the square union.

Take the path from \(\beta_i^e\) to another root of the exterior product in its component.
Projection onto the endpoint line covers an interval of length \(L\ge\delta\).
The first-hit section is Borel since its parameter sublevel sets are compact images of initial path segments.
The lifted arcsine probability cannot increase energy with kernel \(-\log|z-w|\), giving energy at most \(\log(4/L)\).
The expected log Vandermonde gives capacity at least \(L/4\).
The bound \(\delta/4\) is independent of the graph.
Maximizers at each fixed tuple size pass to the decreasing intersection by compactness.
Taking the infimum of the finite diameters then gives capacity continuity.
The resulting loss \(\log4\) is absorbed in (1).
This uses neither connectedness of the original cut nor the Salem-specific energy bounds.

### The sum over primes and the slope

Choose the two quotients for each matching once, before choosing a prime, place or exponent.
Either orientation works since dividing a pair difference by either powered branch point preserves its valuation.
At any one place the summand of a maximizing matching is at least \(b_{p,e}\).
Enlarging the sum to all places costs only nonnegative terms.
For ramification index \(E_{\mathfrak p}\) and residue degree \(F_{\mathfrak p}\),
\[
 v(z)=\operatorname{ord}_{\mathfrak p}(z)/E_{\mathfrak p},\qquad
 \log N\mathfrak p=F_{\mathfrak p}\log p .
\]
Thus for integral nonzero differences their minimum valuation times \(\log p\) is at most the minimum ideal order times \(\log N\mathfrak p\).
Summing this latter expression gives the log norm of the **sum** of the two principal ideals.

I checked [CZ05 v2, pp. 2–3 and Proposition 2, (2.8), p. 7](../../literature/pdf/CZ05.pdf#page=7).
Take \(S\) in that proposition to consist of the archimedean places and write \(n_K=[K:\mathbb Q]\).
The normalization is \(-\log|z|_{\mathfrak p}=\operatorname{ord}_{\mathfrak p}(z)\log N\mathfrak p/n_K\).
Thus the finite part of \(-\sum_w\log^-\max(|x^e-1|_w,|y^e-1|_w)\) is the log norm divided by \(n_K\).
The remaining summands after negation are nonnegative.
If \(x,y\) are the chosen independent units, then the pairs \((x^e,y^e)\) are distinct and avoid every exceptional equation \(u^a=v^b\) for \((a,b)\ne(0,0)\).
For each \(\epsilon>0\) the finite exceptions therefore remove only finitely many \(e\).
The log norm is eventually at most \(n_K\epsilon e\max(h_{\rm abs}(x),h_{\rm abs}(y))\), with each unpowered height at most \(8\mu/d\) by the unit height formula.
This proves \(o_P(e)\) after summing over the fixed \((2d)!/(2^d d!)\) matchings.
By (1),
\[
 0\le 4\rho-h_e/e
 \le O_P(\log(2e)/e)+\frac1e\sum_p b_{p,e}\log p\longrightarrow0 .
\]
Since \(\rho>0\), the height is eventually positive and quadraticity forces nontorsion.
No uniform exceptional set, bound on \(n_K\) across inputs, or interchange of the determinant and power limits is needed.

### The matching criterion and the Salem case

The quotient group \(\Gamma\) is a finitely generated free abelian group.
Distinct conjugates have distinct nonzero classes by the power hypothesis.
Averaging a positive inner product makes Galois act by isometries, so transitivity places \(V=-V\) on one sphere of positive radius.
In particular \(V\) and \(2V\) are disjoint.
After halving the \(\beta\)-classes a pair quotient corresponds to twice a nonzero difference.
Integer dependence modulo torsion is equivalent to ordinary multiplicative dependence after raising to the torsion order.
Real parallelism of two nonzero lattice differences already gives rational proportionality by taking a nonzero coordinate.

In a matching failing the hypothesis, fix one difference to obtain the common line \(\ell\).
Each projected fibre in the union has even size \(m(x)+m(x/2)\).
For nonzero \(x\) the points \(x/2^j\) are distinct and eventually outside the finite support, so \(m(x)\) is even.
In the zero fibre inversion has no fixed point.
An occupied line parallel to \(\ell\) therefore cuts the sphere in exactly two vectors of \(V\), with opposite normal components.
Reflection across \(\ell^\perp\) swaps them.
Conversely a reflection with no fixed point in \(V\) preserving \(V\) acts the same way on \(2V\).
Its two sets of pairs give a matching with all differences rationally proportional.
This proves both directions, including possible mixed pairs in the initial matching.

For a Salem minimum, send any one inverse-pair representative to the expanding root.
Only its unselected inverse can reach the contracting root.
Absolute values force that coefficient in a torsion-valued relation to vanish, including for a representative of the real pair.
This also gives the power hypothesis directly.
Independence over the rationals implies independence over the reals by the rank of the integral coordinate matrix.
The signed coordinate vectors on at least three axes cannot be paired along one line, because one nonzero difference uses at most two axes and every difference from a point on a third uses that third axis.
At degree four swapping the two axes and their negatives does give parallel differences.
At degree two all differences are on one line.
The degree cutoffs in the candidate avoid both cases.

### Counting directions and checking (3)

Conjugating the reflection by a Galois isometry gives exactly the reflection for the image line, still fixed-point-free on \(V\).
As the \(r\) independent normals are used in a fixed order, each selected step adds a nonzero multiple of just its normal.
In the basis of these normals the displacement from the starting vector records the subset by its nonzero coordinates.
This proves \(2^r\le d\) without commutation or orthogonality.

The first line contains a nonzero lattice difference.
A primitive generator of its intersection with \(\Gamma\) stays primitive under Galois, with common norm \(R\).
Each reflection preserves the lattice since it permutes its generators.
Reflecting \(u_i\) in the hyperplane normal to \(u_j\) therefore subtracts an integral multiple of \(u_j\), giving \(2\langle u_i,u_j\rangle/R^2\in\mathbb Z\).
Distinct lines exclude absolute value two, leaving normalized inner products \(0,\pm1/2\).
The homogeneous quartics have evaluation matrix \((3/4)I_k\), proving \(k\le\binom{r+3}{4}\) also for \(r=1\).

At most two sphere points lie on the original normal line.
For \(d>2\) take a reflected pair off that line.
The points are distinct and nonopposite, hence come from different inverse pairs.
Equal positive lengths exclude rational dependence since it would force equality up to sign.
The class identifies the actual conjugate uniquely.
The image of the first point and the image line determine the second point by reflection.
Hence there are at most \(dk\) ordered images, without an extra choice of signs or order.

For the trace splitting field \(T\subseteq K\), restriction of Galois automorphisms is onto.
Passing to ordered traces and then to the commutator orbit can only decrease this count.
The fixed field of the commutator in \(T\) is \(T\cap\mathbb Q^{\rm ab}\), so the orbit size \(v\) is the degree of the ordered traces over \(\mathbb Q^{\rm ab}\).
For the two corresponding roots the joint degree \(\delta\) over that base satisfies \(\delta\le4v\) by the two quadratics, and separately \(\delta\le d^2\).

I checked [Delsinne, published pp. 981–984, Theorem 1.6](../../literature/pdf/Del09--published.pdf#page=4) against the rank-two argument of C0345 v134.
Each absolute logarithmic height is \(\mu/d\).
Independence excludes every proper torsion translate by the monomial relation it would impose.
The strict contrapositive uses the product of heights, with
\[
 a_2=108,\quad \kappa=3a_2^2=34992,\quad
 \kappa_2(2)=2\kappa,\quad c_2(2)=64\exp(512\cdot108^4).
\]
Consequently
\[
 (d/\mu)^2<c_2(2)\delta(\log(3\delta))^{2\kappa}
 \le4c_2(2)dk\,\big(2\log(3d)\big)^{2\kappa}.
\]
Since \(\binom{r+3}4\le r^4\) for \(r\ge1\) and \(r\le\log d/\log2\), an admissible absolute lower constant in (3) is
\[
 \frac{(\log2)^2}{2^{\kappa+1}\sqrt{c_2(2)}} .
\]
Only rank two enters this constant.
Neither a degree record nor a restriction on neutral conjugates enters the argument.

### Uniformity and an independent check of the boundary

The right side of (3) tends to infinity with degree.
This gives a degree threshold depending only on the fixed upper bound \(M\).
If \(\mu\to0\) through positive values, the root bound \(\exp(\mu)\) and the coefficient bounds at bounded degree force \(d\to\infty\).
Thus the slope holds separately for each sufficiently late polynomial.
Neither the finite exceptional sets in CZ05 nor the constants for the finitely many complex ratios give a threshold for varying polynomials and exponents together.

To test line 254 I used the [Perron family of C0345 v142](../../claims/Yin_C_G0345_v142.md#family) independently of the slope argument.
For \(n=3^j\), its reduction modulo two is \(\Phi_{3^{j+1}}\), irreducible since \(v_3(4^s-1)=1+v_3(s)\) by cubing, so the order of two is \(2n\).
In the equation \(z^n+z^{-n}=1+2(z+z^{-1})\) the quadratic in \(\cos\arg z\) there is strictly convex for \(u=\log|z|>0\) by \(\tanh(nu)>\tanh u\).
Its maximum is uniquely at \(1\), and \((1+4\cosh u)/\cosh(nu)\) decreases from five to zero.
Thus the largest conjugate is unique, excluding torsion ratios by transitivity, and \(n\rho\to\operatorname{arcosh}(5/2)\).
The squared coefficient norm gives \(\mu\le\frac12\log11\).

For a direct check of the lower measure bound, the first eight positive power sums vanish for \(n>9\) by the leading coefficient gap.
Since \(\lvert\log|z|\rvert\le\rho\) for every root by reciprocity, the corresponding averages of the angular powers tend to zero.
The average of \(\left|\sum_{j=0}^8\exp(ij\arg z)\right|^2\) therefore tends to nine.
It is at most \(81\) everywhere and at most eight for \(\cos\arg z\le3/4\) by geometric summation.
A positive proportion lies in the complementary arc, where the real part of the root equation forces \(n|u|>\operatorname{arcosh}2\).
Pairing by \(z\mapsto1/\bar z\) there gives \(\mu\gg1\).
This verifies \(\rho/\mu\to0\) even at bounded measure and agrees with [R0562 v142](Yin_R_G0562_v142.md#prefix-house-perron-family).
It supplies no shrinking sequence or uniform lower bound for the unrestricted problem.

### Prior evidence and source completeness

I compared [R1497](Yin_R_G1497_v1.md#finding) and [R1498](Yin_R_G1498_v1.md#finding) on the dyadic root, rank, disk and defect arguments, [R1499](Yin_R_G1499_v1.md#finding) on the scalar contour, and [R1521](Yin_R_G1521_v1.md#finding), [R1524](Yin_R_G1524_v1.md#finding), [R1525](Yin_R_G1525_v1.md#finding) and [R1528](Yin_R_G1528_v1.md#finding) on the square, height, complex and fixed-prime arguments respectively.
I used their unchanged source checks at those scopes, including the field criterion, Čech comparison, duality, polarization, Riesz normalization and norm extension.
The discrepancy witness discussed in R1528 is unnecessary here.
For the geometric and arithmetic inputs I compared R1086 [v3](Yin_R_G1086_v3.md#disconnected-salem-cut-whole), [v4](Yin_R_G1086_v4.md#exterior-salem-cut-whole) and [v5](Yin_R_G1086_v5.md#compact-exterior-salem-cut-whole), and [R0562 v134](Yin_R_G0562_v134.md#trace-commutator-orbits) for the relative degree.
I checked the C0855 v8 graph argument before and after the [all-roots decision](../../claims/Yin_C_G0855_v8.md#decision-all-roots) and compared [R1533](Yin_R_G1533_v1.md#finding).
The relevant construction is unchanged.
[R1534](Yin_R_G1534_v1.md#finding) uses its disk estimate at two positive exterior points.
The graph construction above was checked here for arbitrary signature, independently of that estimate and of the other conclusions of C0855 v8.
There is no circular dependence on the slope.

I accept the external mathematical inputs at their checked statement and applicability scopes.
In addition to the originals indicated above I inspected [de Jong–Müller, §§3–4, pp. 4–5](../../literature/pdf/dJM14--arxiv-v1.pdf#page=4) for the local convention, Propositions 3.2–3.3 and Theorem 4.1, and [Silverman, Theorem 7.1(a)–(d), p. 38](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf#page=38) for continuous local comparisons up to constants.
I used the corrected degree convention in the [Den09 note](../literature/Den09/Yin_U001.md#height-normalization-finding).
I did not re-audit the original external proofs, assess novelty, perform proof-assistant verification or review later changes.

Two established steps lack attribution in v13.
Both have complete local proofs.

* For lines 196–198 I checked [Dubickas, §2, p. 863, paragraph before Lemma 5](../../literature/pdf/Dub23.pdf#page=2) and [Dub23 U001](../literature/Dub23/Yin_U001.md#dub23-u001).
  The joint independence of the neutral arguments with \(\pi\) is attributed there to Salem with the argument credited to Pisot.
  The real-pair extension already appears in [C0165 v1](../../claims/Yin_C_G0165_v1.md#off-pair-salem-ratio-proof).
  I did not consult Salem's book.
* For lines 224–230 I checked Delsarte, Goethals and Seidel, [*Bounds for systems of lines, and Jacobi polynomials*, Philips Research Reports 30 (1975), Definitions 5.1 and 5.4 and Theorem 6.1, pp. 97\*–100\*](https://pearl-hifi.com/06_Lit_Archive/02_PEARL_Arch/Vol_16/Sec_53/Philips_Rsrch_Reports_1946_thru_1977/Philips%20Research%20Reports-30-1975B.pdf#page=107).
  The real absolute bound for \(r\ge2\) uses the actual set of squared inner products, here a subset of \(\{0,1/4\}\).
  With both values it even gives \(\binom{r+2}{3}\), and a singleton gives at most \(\binom{r+1}{2}\).
  The general two-angle bound \(\binom{r+3}4\) is also stated in [Brouwer and Haemers, *Spectra of graphs*, 1 February 2011, Theorem 10.6.5, printed p. 162](https://aeb.win.tue.nl/2WF02/spectra.pdf#page=172).
  The single-line case is immediate.

The responsible author can carry these attributions into the consuming record and register the two references on systems of lines absent from the bibliography at inspection.
Those edits and the manual review index are outside this single-file assignment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0858_v13.md#statement) | All hypotheses, powered inputs, definitions, both limits, (1)–(3), nontorsion, the two classes and constant dependence. |
| [Finding](#finding) | [Local proof](../../claims/Yin_C_G0858_v13.md#local) | Odd class, Laurent and Gauss comparison (4), defect, rank counts and passage to the fixed-prime limit. |
| [Finding](#finding) | [Complex proof](../../claims/Yin_C_G0858_v13.md#arch) | Extreme separation, equal radii, disk, minimum cut, paths, projection, factor four and compact limit. |
| [Finding](#finding) | [Prime sum](../../claims/Yin_C_G0858_v13.md#gcd) | Maximum, orientations, places and ideal norms, exceptions, sublinear sum and height slope. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0858_v13.md#reflection) | Both directions, rational lattice, zero fibre, absence of fixed points and the Salem threshold. |
| [Finding](#finding) | [Orbits](../../claims/Yin_C_G0858_v13.md#orbits) | Both estimates in (5), ordered images, trace restriction, rank two and all constants in (3). |
| [Finding](#finding) | [Boundary](../../claims/Yin_C_G0858_v13.md#boundary) | Degree and power quantifiers, shrinking inputs, house versus total measure and unrestricted exclusion. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm and the full monic orbit, including circle roots. |
| [Finding](#finding) | [Absolute height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total divided by degree for conjugate units and the absolute height convention for ratios. |
| [Finding](#finding) | [Height identity](../../claims/Yin_C_G0858_v11.md#statement) | Equations (1) and (2) at the powered minimum for the individual limits, total limit and discrepancy identity. |
| [Finding](#finding) | [Translation](../../claims/Yin_C_G0858_v11.md#bundles) | Point frames, ranks and common kernel over the rationals. |
| [Finding](#finding) | [Finite charts](../../claims/Yin_C_G0858_v11.md#charts) | Compactness, periodic valuation increments and error dependence. |
| [Finding](#finding) | [Exterior vector](../../claims/Yin_C_G0858_v11.md#volume) | Contraction, factor two, quadratic coefficient and passage across zeros. |
| [Finding](#finding) | [Theta jets](../../claims/Yin_C_G0858_v11.md#theta) | Simple local equation, transition cost and determinant recovery. |
| [Finding](#finding) | [Full limits](../../claims/Yin_C_G0858_v11.md#bounds) | Fixed places on all nonzero indices, finite bad sum and identification by complex limsup. |
| [Finding](#finding) | [Square input](../../claims/Yin_C_G0858_v8.md#statement) | Reversal, integral germ, infinite index set and good-prime convention. |
| [Finding](#finding) | [Model](../../claims/Yin_C_G0858_v8.md#model) | Genus, direct images and divisors over characteristic zero and good bases. |
| [Finding](#finding) | [Restriction](../../claims/Yin_C_G0858_v8.md#jets) | Truncated germ on the plus section and kernel. |
| [Finding](#finding) | [Lifting](../../claims/Yin_C_G0858_v8.md#lifting) | Shift, determinant sign and reduction image counts. |
| [Finding](#finding) | [Good part](../../claims/Yin_C_G0858_v9.md#statement) | One theta height and the good-prime limit in (1). |
| [Finding](#finding) | [Translate](../../claims/Yin_C_G0858_v9.md#translate) | Symmetry, ampleness, exclusion of zero and the divisor class at each multiple. |
| [Finding](#finding) | [Base change](../../claims/Yin_C_G0858_v9.md#family) | Large twists and restrictions on the pointed family. |
| [Finding](#finding) | [Multiplicity](../../claims/Yin_C_G0858_v9.md#simple) | Moving-point test and transfer to the infinity jets. |
| [Finding](#finding) | [Intersections](../../claims/Yin_C_G0858_v9.md#local) | Normalization at zero and good-place equality at every admissible index. |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_G0858_v9.md#limit) | Fixed-place error, torsion, initial theta membership and global weights. |
| [Finding](#finding) | [Complex minimum](../../claims/Yin_C_G0858_v10.md#statement) | Germ, coordinate, exterior admissibility and equality with the limsup. |
| [Finding](#finding) | [Projected zero set](../../claims/Yin_C_G0858_v10.md#harmonic) | Periods, opposite poles, branch values, projection and admissibility. |
| [Finding](#finding) | [Capacity sign](../../claims/Yin_C_G0858_v10.md#capacity) | Unit Riesz mass and both energy bounds for the projected cut. |
| [Finding](#finding) | [Spaces](../../claims/Yin_C_G0858_v10.md#spaces) | Polynomial representation, complementary square minor and adjacent kernel identity. |
| [Finding](#finding) | [Weighted norms](../../claims/Yin_C_G0858_v10.md#norms) | Nondegeneration of evaluations and compactness at fixed input. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0858_v10.md#growth) | Quadratic exponent and both jet factors. |
| [Finding](#finding) | [Return](../../claims/Yin_C_G0858_v10.md#return) | Phase returns, nonvanishing jet and comparison with all admissible sets. |
| [Finding](#finding) | [Contour](../../claims/Yin_C_G0858_v6.md#contour) | Two singleton series, first square window and unit capacity coefficient. |
| [Finding](#finding) | [Scaled disk](../../claims/Yin_C_G0858_v5.md#local) | Extension normalization, Laurent expansions and multiplicativity only. |
| [Finding](#finding) | [Defect](../../claims/Yin_C_G0858_v5.md#finite) | Identity (5) with denominator two and full precision. |
| [Finding](#finding) | [Root test](../../claims/Yin_C_G0858_v4.md#root-test) | Constant-one square root with a witness modulo four. |
| [Finding](#finding) | [Dyadic construction](../../claims/Yin_C_G0858_v4.md#construction) | First two powered levels and inverse series. |
| [Finding](#finding) | [Rank identity](../../claims/Yin_C_G0858_v4.md#hankel) | Shift, approximants, infinite ranks and both lower limits in (4). |
| [Finding](#finding) | [Rank proof](../../claims/Yin_C_G0858_v4.md#rank-proof) | Normalized reduced degrees, finite shift modules, Smith counts and the two rank cases. |
| [Finding](#finding) | [Extreme ratios](../literature/Wus02/Yin_U001.md#unit-circle) | Distance bound for a fixed algebraic unit-modulus ratio at every positive integer exponent. |
| [Finding](#finding) | [Logarithmic form](../literature/Wus02/Yin_U001.md#logarithmic-form) | Two logarithms, nonvanishing and both modified heights. |
| [Finding](#finding) | [Graphs](../../claims/Yin_C_G0855_v8.md#trial) | Lines 127–138 only for polygonal approximation, filling, root paths and passage to compact sets at arbitrary signature. |
| [Finding](#finding) | [Squares](../../claims/Yin_C_G0855_v6.md#argument) | Nested neighborhoods, boundary equality and decreasing capacity. |
| [Finding](#finding) | [Filling](../../claims/Yin_C_G0855_v5.md#argument) | Finite components, outer loops and joining inside the filling for simple branch orders. |
| [Finding](#finding) | [Path lift](../../claims/Yin_C_G0855_v4.md#local-measures-on-an-actual-cut) | First-hit projection and distance inequality applied to the full endpoint interval. |
| [Finding](#finding) | [Interval energy](../../claims/Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces) | Arcsine energy and trial measure direction by Vandermonde expectation. |
| [Finding](#finding) | [Common divisor](../literature/CZ05/Yin_U001.md#s-unit-gcd) | Proposition 2, ordinary units, finite exceptions, normalized places and ideal norm. |
| [Finding](#finding) | [Orbit bound](../../claims/Yin_C_G0345_v134.md#statement) | Equation (1) only for two independent inverse pairs of the original reciprocal minimum. |
| [Finding](#finding) | [Relative degree](../../claims/Yin_C_G0345_v134.md#relative) | Trace commutator orbit, two quadratic lifts and separate logarithmic degree bound. |
| [Finding](#finding) | [Height product](../literature/Del09/Yin_U001.md#del09-u001) | Theorem 1.6, strict contrapositive, relative degree, product and rank-two constants. |
| [Finding](#finding) | [Normalization](../literature/dJM14/Yin_U001.md#normalization) | Origin, intersection and global sum over the rationals. |
| [Finding](#finding) | [Fixed places](../literature/dJM14/Yin_U001.md#approximation) | Theorem 4.1 on distinct off-divisor multiples. |
| [Finding](#finding) | [Curve duality](../literature/The26b/Yin_U006.md#the26b-u006) | Riemann–Roch on the smooth geometric fibres and vanishing at large degree. |
| [Finding](#finding) | [Relative Jacobian](../literature/Mil86/Yin_U001.md#jacobian) | Pointed smooth family and base twists used in the two restrictions. |
| [Finding](#finding) | [Polarization](../literature/Mil86/Yin_U001.md#polarization) | Irreducible ample theta translate, including genus one. |
| [Finding](#finding) | [Good reduction](../literature/BLR90/Yin_U001.md#good) | Smooth proper Jacobian and connected Néron fibre at the good primes only. |
| [Finding](#finding) | [Salem attribution](../literature/Dub23/Yin_U001.md#dub23-u001) | Joint neutral independence before Lemma 5, attribution only. |
| [Finding](#finding) | [Salem argument](../../claims/Yin_C_G0165_v1.md#off-pair-salem-ratio-proof) | Prior proof including the real pair, comparison only. |
| [Finding](#finding) | [Boundary test](../../claims/Yin_C_G0345_v142.md#family) | Bounded measure, unbounded exterior count and vanishing house logarithm as a check of line 254 only. |
| [Finding](#finding) | [Task comparison](../../tasks/Yin_T_G0002_v1.md#contract) | Original unrestricted gap and absence of a completion implication only. |
