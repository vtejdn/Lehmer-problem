---
author: Yin
---

# Independent review of matching, rectangular Hankel minors and adjacent determinants

<a id="finding"></a>
## Whole proof of C0858 v15

At 2026-12-12T21:52 UTC I completed this independent mathematical review for Yin of the [fixed candidate](../../claims/Yin_C_G0858_v15.md#statement), lines 1–460, SHA-256 `16669D248691CC7B03EED9EB82EC1A4F882566522947135BE6FB07D62EC3F484`.
I was the Codex reviewer in a separate context and took no part in development or repair.
I received the fixed input and the review instructions without proposer discussion, defense or an earlier verdict on it.
I formed my findings from the candidate, the actual dependency arguments and the source evidence before consulting the earlier project findings listed below.
I checked the necessary portions of [v14](../../claims/Yin_C_G0858_v14.md#statement) directly at SHA-256 `C41723D77B1441D16D0D06095BE185D0258F3ADA4D41D205E30530E6FEC487E5`, without relying on a separate verdict on v14.

**I recommend a proved assessment of the asserted results in (1)–(17), the five-way equivalence and the stated consequences and special cases surrounding (18).**
I found no mathematical gap at that scope.
The recommendation excludes the general limit asked for in (18), any claim that its index set is infinite, and any uniform conclusion as the polynomial varies.
This finding makes no adoption decision and supplies no completion review of [G0001](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth) or the [unrestricted joint contract](../../tasks/Yin_T_G0002_v1.md#contract).

### Inputs, heights and common indices

An odd reciprocal degree would force the root \(-1\), excluded by irreducibility and positive measure.
Thus \(d\ge2\) is even.
Inversion permutes the conjugates and the norm is one, so the reversed product \(P_e\) is the monic minimum of \(\alpha^e\).
The full degree assumption gives all \(d\) distinct powers, including after any further powering.
Its total logarithmic measure is \(e\,m(P)\).
The two orbits at \(2e,4e\) are disjoint since equality would identify minima with different positive measures.
Thus all branch points are distinct units at every exponent and no quotient of distinct original branch points is torsion.

In [v4](../../claims/Yin_C_G0858_v4.md#construction) the first two dyadic steps give \(A\equiv B\bmod4\).
The binomial expansion of \((1+4W)^{1/2}\) with \(W=(A/B-1)/4\in x\mathbb Z[[x]]\) is integral by the dyadic coefficient bound and odd-prime recursion.
The simple orders exclude a rational germ even over each \(\mathbb Q_p\).
For the shifted sequence starting at \(a_1\), the [leading-block argument](../../claims/Yin_C_G0858_v4.md#rank-proof) extends any nonsingular size \(k\), starting with zero, to \(j+1\) using the first nonzero moment against the monic orthogonal polynomial of degree \(k\).
The new block has nonzero antidiagonal and vanishes before it.
Failure to find \(j\) would give a recurrence.
This verifies an unbounded common \(\mathcal I\).

The two direct images in [v8](../../claims/Yin_C_G0858_v8.md#model) are \(\mathcal O\oplus\mathcal O(-d)\) for functions and \(\mathcal O^{\oplus2}\) for \(\mathcal O(D_B)\) in the basis \(1,y/B\).
They give \(g=d-1\) and no section of \(L_0=\mathcal O(D_B-H)\).
The divisors of \(B,x\) and \(dx/y\) give \(2D_B\sim dH\), \(Q_++Q_-\sim H\) and \(K_X\sim(d-2)H\).
Thus \(L_0^2\simeq\omega_X\) and \(L_0+mZ\simeq\mathcal L_m\) for \(Z=[Q_--Q_+]\).
The locus of \(W\) for which \(L_0+W\) has a nonzero section is the symmetric ample translate avoiding zero in [v9](../../claims/Yin_C_G0858_v9.md#translate).

I checked the normalization behind the [good-part limit](../../claims/Yin_C_G0858_v9.md#limit).
The rank \(g+1\) restriction uses degree \(2g\), so formation of its source commutes with reduction by the two-chart calculation and vanishing of first cohomology.
Its determinant has no good vertical component by the origin test.
For \(E=D_B-P_0\) the unique section up to scalar vanishes simply at any \(P_1\in E\), available even at \(g=1\).
Moving \(P_1\) to first order prevents a lift of the one-dimensional kernel for \(\mathcal O(E-P_1)\), giving multiplicity one.
The fixed and growing restrictions count the same residue images at all depths.
With the duplication function equal to one at zero, good local heights equal \(v_p(\Delta_m)\) on \(\mathcal I\).
The global weights are \(1,\log p\), with one copy of theta.
The [fixed-place approximation](../literature/dJM14/Yin_U001.md#approximation) uses Theorem 4.1 on distinct multiples off theta and the lower bound for an effective divisor.
It allows \(Z\) itself on theta.
For torsion the off-divisor orbit is finite.

For [v11](../../claims/Yin_C_G0858_v11.md#bounds) the two adjacent kernels agree under translation because \(L-Q_-=-Q_+\), where \(L=Q_--Q_+\).
The fibre scalars accumulate periodic valuations on the compact local group, by local constancy and a common translation neighborhood.
The two point evaluations enter the determinant increment with opposite signs.
Summing gives a quadratic term with coefficient half the difference of the mean valuations and \(O_{P,p}(m+1)\) error.
Restriction to \(dH\) leaves the same \(L_0\), hence the same simple theta divisor.
Its frame changes cost \(O_{P,p}(m+1)\), including the fixed raw jet factor \(2^d\), and its local equation gives the local height up to bounded error.
Consequently the individual limits use all of \(\mathcal I\), with zero coefficient at good primes.
Adding only the finitely many bad contributions to the good-part limit and using [v10](../../claims/Yin_C_G0858_v10.md#statement) gives \(h+\Gamma=C_X=-c\).
Here the exterior coordinate is \(1/x\), the omitted square logs are \(-\infty\), and the capacity is the transfinite diameter.
This argument needs no assertion of strict discrepancy for a particular input.

### Verification of the local premises from v14

I checked (2), (3), (13) and (14) of v14 for every prime, including two and ramified splitting fields with \(v(p)=1\).
They apply separately to every \(P_e\).
The following details identify the bounds used in v15 and the points where their scope matters.

* In the [scaled square calculation](../../claims/Yin_C_G0858_v14.md#disks) the top \(k\) coefficients in descending order solve for the new error coefficient with divisor two.
  Earlier errors each have depth at least \(\varepsilon+\delta\), where \(\varepsilon=v(2)\), so pairs and twice a single error have depth at least \(2\varepsilon+\delta\).
  The initial comparison with \(B^*\) is valid by the congruence above.
  An odd child at odd \(p\) prevents a square in the residue function field.
  At two the scaled remainder depth is the minimum of the decreasing affine functions in (1).
  If it exceeds two at a split, the scaled monic square part is integral and its residue forces even children.
  A least child error of depth at most two would survive the linearized product difference modulo its own coprime residue factor, since the error has lower degree than that factor.
  Thus each child starts strictly above two, and the final disks are strictly separated.
* At equality of depth two a square in the completion would have \(v_G(Y-Q)\ge1\) in the scaled coordinate.
  The residue of \((Y-Q)/2\) would solve \(t^2+\bar Q t=\bar R_0\) with \(0\ne\bar R_0\) of degree below \(k\).
  A finite pole cannot cancel, degree above \(k\) is impossible, degree \(k\) reduces by adding \(\bar Q\), and lower nonzero degree gives degree at least \(k\).
  On any other terminal disk the relative remainder has depth strictly greater than \(2\varepsilon\), sufficient for the binomial series even at two.
  Hence the full \(S\) is nonsquare at each terminal valuation.
* The [common path matrix](../../claims/Yin_C_G0858_v14.md#boundary) gives a sum of edge lengths times squared descendant masses.
  Positive current splits inversely to positive branch resistances.
  This yields a minimizing probability with \(M\omega=E\mathbf 1\), including the single terminal of possible depth zero.
  Subtracting \(m\omega\) proves the lower energy bound for signed masses of sum \(m\).
  For an integral root the largest truncated contact selects a row of \(M\) dominating all contacts by the ultrametric inequality, with equality for a root in that disk.
  Nonintegral roots add no increment from the ordinary Gauss valuation.
  This proves (8) of v14, in particular both averages \(dE\).
* The [finite rational truncation](../../claims/Yin_C_G0858_v14.md#residues) matches every required moment at infinity because each relative remainder has order at least \(k_i+1\) there.
  Its disk valuation is at least \((Mb)_i\), since the dyadic binomial loss at index \(a\) is at most \(2a\).
  Approaching from smaller depths isolates just the inside residues in the Laurent coefficient of degree \(-1\), adding \(t_i\) to the valuation bound in the limit.
  This applies also from negative depths for the single zero-depth disk.
  In the [two alternants](../../claims/Yin_C_G0858_v14.md#minors), arbitrary increasing index sets leave integral symmetric quotients after division by the Vandermondes.
  Grouping by occupancies leaves denominators \(\prod n_i!\).
  Expansion of one internal alternant per block gives exactly \(n_i!\) equal signed evaluations by the other alternant and identical functionals.
  Cancellation precedes the valuation estimate.
  The two internal Vandermondes contribute \(n_i(n_i-1)t_i\) per block and the residues add \(n_i(t_i+(Mb)_i)\).
  The cross differences add at least \(2\sum_{i<j} n_i n_jM_{ij}\), giving the bound \(n^{\mathsf T}Mn+n^{\mathsf T}Mb\) for each occupancy.
  Completing the square costs \(b^{\mathsf T}Mb/4\) because \(\sum b_i=0\).
  Each edge with \(N_a\ge2\) roots charges at most \(N_a^2/4\le N_a(N_a-1)/2\) per unit length against the ordered discriminant pairs.
  The loss is at most \(v_p(D_*)/8\) for **every** minor.
* For the [primitive relation](../../claims/Yin_C_G0858_v14.md#norm) the first unit of the reversed \(V\) survives in \(U=[fV]_{\le r}\).
  The rows cover degrees \(r+1,\ldots,r+L\).
  Both \(W^2\) and \(2UW\) have depth \(s+\varepsilon\) or better through \(2r+d\le L+r\), since \(W=fV-U\) and \(s\ge1\).
  The nonzero reversed norm therefore has Gauss depth at least \(s+\varepsilon\).
  Cancellation beyond \(2\varepsilon\) over the lesser disk valuation would make the quotient a square and hence \(S\) a square.
  Averaging the first term of the minimum in (11) gives \(s+\varepsilon\le(d+2r)E+2\varepsilon\).
  Thus the loss in (3) is exactly the allowed \(\varepsilon\).
* The [rank identity](../../claims/Yin_C_G0858_v4.md#hankel) uses the entire shifted sequence.
  A normalized reduced integral approximant supplies a primitive reversed denominator even with padding.
  The finite image generator count uses the shift module modulo its own \(p\)-multiple, giving equality at attained ranks.
  Between distinct attained ranks the normalized piecewise linear budget has its minimum at an endpoint.
  At a first infinite rank \(s>1\), the preceding block loses at most \(s-2\) digits in inversion, so its Schur correction has depth at least \(s\).
  The residual field criterion then gives arbitrarily large exact sizes, also directly for \(s=1\).
  Thus the rank budget and the determinant have the same quadratic lower limit.
  Summing the primitive bound for \(0\le r<m\) bounds the budget above by \(m(m+d-1)E+m\varepsilon\).
  The arbitrary-minor bound gives the opposite limiting inequality for the square.
  With infinite valuation at zeros, v11 identifies \(E=\gamma_p\) without using v15.
* In [v14 (13)](../../claims/Yin_C_G0858_v14.md#matching) internal pairing gives \(b_p\ge t_{\min}\).
  Larger depth than \(t_{\min}+2\varepsilon\) would force pairs internal to a least-depth disk and a square approximation there beyond the nonsquare threshold.
  Testing a least diagonal and using at most \(d\) disks gives \(t_{\min}/d\le E\le t_{\min}\).
  In [v14 (14)](../../claims/Yin_C_G0858_v14.md#content) the integral polynomial part \(Q\) has nonzero remainder divisible by four.
  Disk nonsquareness and averaging bound its Gauss depth above by \(2dE+2\varepsilon\).
  Each local remainder has ordinary depth at least \(2\varepsilon+(k_i+1)t_i\).
  The product comparison and (4) of v14 give depth at least \(2\varepsilon+2t_{\min}\) for \(S-Q^2\).
  Removing four proves \(2\gamma_p\le v_p(c(P))\le2d\gamma_p\).

### Matching converse and precision along powers

For the powered discriminant, the matching depth vanishes away from its prime divisors.
Galois permutation makes the maximum independent of the place.
The local bounds give
\[
 \gamma_{p,e}\le b_{p,e}\le d\gamma_{p,e}+2v_p(2),\qquad
 2\gamma_{p,e}\le v_p(c(P_e))\le2d\gamma_{p,e}.
\]
Thus (5) pays \(2\log2\) once.
In [v13](../../claims/Yin_C_G0858_v13.md#arch) the disk of radius \(\exp(4e\rho)\) is admissible.
From an extreme branch point every other distance is at least that radius times \(\exp(-O_P(\log(2e)))\), using the unit-circle estimate for tied moduli.
In the [polygonal approximation](../../claims/Yin_C_G0855_v8.md#trial) an isolated single branch in a filled component would reverse the sign around an exterior loop.
The orthogonal projection of a path to another branch contains the interval between its endpoints.
Lifting its arcsine measure gives capacity at least one quarter of their distance, and decreasing continuity passes the bound to the cut.
This proves \(C_e/e\to4\rho\) with the stated error before division.
Together with \(h_e=C_e-\Gamma_e\) this gives 2–5 in both directions.

For 1 implying 2 the [two units per matching](../../claims/Yin_C_G0858_v13.md#gcd) are fixed before choosing \(p\) or \(e\).
A maximizing matching contributes at least \(b_{p,e}\) to the sum of their minimum valuations.
The normalized finite contribution for each independent pair \(x,y\) is the log norm of \((x^e-1,y^e-1)\) divided by \([K:\mathbb Q]\).
The powered pairs are distinct and avoid every exceptional equation in [CZ05, Proposition 2](../literature/CZ05/Yin_U001.md#s-unit-gcd).
With \(S\) the archimedean places and heights growing linearly, each log norm is \(o_P(e)\).
There are finitely many matchings for this fixed field and polynomial.

If 1 fails, pairwise dependence and the absence of torsion give nonzero rational coordinates relative to the first quotient modulo torsion.
Clearing denominators proves injectivity there, and a gcd gives a generator represented by a product of the original units in \(K\).
Hence \(u\) is a nontorsion unit.
Along multiples of the common torsion order, inversion costs nothing at a finite place and \(u^e-1\) divides \(x_i^e-1\) for every pair of the witnessing matching.
The place weights in (6) are essential.
For ramification index \(e_w\) and residue degree \(f_w\), the weighted contribution is
\[
 \frac{e_w f_w}{[K:\mathbb Q]}v_w(u^e-1)\log p
 =\frac{\operatorname{ord}_w(u^e-1)\log N\mathfrak p_w}{[K:\mathbb Q]} .
\]
Summing yields the log absolute norm divided by the field degree.
Counting all complex embeddings separately, moduli above one contribute \(e\log|\sigma u|+O_P(1)\), and those below one contribute \(O_P(1)\).
For modulus one take \(\xi=\sigma(u)\), and \(k\) nearest to \(e\arg(\xi)/(2\pi)\).
The form \(e\log\xi-2k\log(-1)\) is nonzero with coefficients at most \(2e\) in magnitude.
The [Wus02 specialization](../literature/Wus02/Yin_U001.md#unit-circle) loses at most \(O_P(\log(2e))\) in log distance, valid also for the extreme-branch ratios above.
The upper log distance is \(\log2\) or less.
This proves (6) with the [absolute unit height](../literature/Smy08/Yin_U001.md#smy08-height-normalization).
Height zero would leave only finitely many possible minima of the powers by bounded degree and coefficients, hence finitely many powers, contradicting nontorsion.
Dividing the upper matching bound in (5) by \(de\) gives the claimed positive lower slope \(h_{\rm abs}(u)/d\) for \(\Gamma_e\) along the progression and the corresponding upper slope for \(h_e\).
A single such progression rules out 2 and 5.
No all-exponent lower slope in this case is required.

For (7), products over all \(n\)-th roots of unity of the normalized numerator and denominator descend by Galois invariance and integrality.
Invariance under \(x\mapsto\zeta x\) and degree at most \(nr\) give degrees at most \(r\) in \(x^n\).
The transformed denominator has constant one.
The identity \(\prod_{\zeta^n=1}(1-\zeta t)=1-t^n\) gives the square of \(f_{en}(x^n)\) upon squaring the product of germs, and the constant term fixes the sign.
Telescoping preserves coefficientwise precision in the splitting extension, hence on the descended series.
For \(n=p\) the linear error is \(p^{s+1}\sum_{j\ge0}W_{pj}x^{pj}\), while \(2s\ge s+1\) handles all remaining terms even for \(p=2,s=1\).
After the prime-to-\(p\) step one can iterate with the increased precision.
For an infinite rank on the right the inequality is automatic.
Monotonicity then gives \(r_s(f_{en})\le r_s(f_e)\), so the rank budgets increase pointwise and their quadratic lower limits give \(\gamma_{p,en}\ge\gamma_{p,e}\).
This uses full series congruences and compares no finite Taylor windows.

### Rectangles and the last factors

For \(r=m-1\) the row threshold \(r+d=m+g\) is met exactly.
An exact kernel vector could be scaled to give a primitive relation at unbounded precision, contradicting v14 (3).
For every \(0\le r<m\) the two input subspaces in v15 have dimensions summing to \(m+1\).
After scaling in the original coordinates, integral unimodular changes preserve primitivity and divisibility.
The intersection therefore supplies a primitive relation on the first \(r+1\) columns to depth \(e_{r+1}\).
This proves (8), directly by nonnegativity at depth zero.

The [determinantal ideal argument](../../claims/Yin_C_G0858_v5.md#smith) works at each order by expansion under invertible operations in both directions.
In Smith form the first factors give the gcd up to a unit.
Thus \(G_m>0\), and \(\sum_{r=0}^{m-1}(2r+d)=m(m+g)\) gives the upper bound in (2).
The lower bound holds for every maximal minor, with infinite valuation allowed for an individual zero.
Prime summation gives the logarithmic bounds, charging \(m\log2\) once.

For \(l=m-g>0\) the first \(l\) square columns have rank \(l\) and give a subset of the order-\(l\) minors.
Consequently \(U_m>0\) and \(U_m\mid G_l\).
This gives the upper bound \(lm\gamma_p+l v_p(2)\) in (9).
Its lower bound uses all order-\(l\) minors of the square.
For \(m=g\) the empty product has valuation zero.
At every good prime both \(G_m\) and \(U_m\) are units.
On \(\mathcal I\), subtraction from the total and individual square limits gives (4), since \(l/m\to1\).
In particular all good contributions are in the last \(g\) factors, whose fixed-prime limits sum to zero after weighting, equal to their total limit exactly when \(h=0\).
At a singular square the last product vanishes and its logarithm is excluded.
There is no division by the genus.

### The exterior vector at every index

With \(n=m-1,\ k=d,\ r=2d,\ N=n+d,\ q=d+1\), the [raw space](../../claims/Yin_C_G0858_v10.md#spaces) has \(2N\) coordinates.
The divisor \(D\) has degree \(3d-2=g-1+r\).
Multiplication by \(x^n\) gives the two polynomials and the first \(2n\) conditions at \(Q_+\).
The [adjacent contractions and growth](../../claims/Yin_C_G0858_v10.md#growth) use determinant \(-2\) on the two constant terms and dual norm ratio comparable to \(e^{-(2n+1)c}\).
Uniform comparison on the common kernel and summation of odd integers give (10) even across singular squares.

The additional \(q\) jets leave degree \(3d-2-q=2g-1\).
By [Riemann–Roch and duality](../literature/The26b/Yin_U006.md#the26b-u006) the residual canonical degree is \(-1\), so the kernel has dimension \(g=r-q\) and the indicated map to \(q\) coefficients is onto for every \(n\), including \(n=0\).
There are \(2n+q=N+m\) contracted rows.
Evaluation on \(g\) chosen \(V\)-coordinates retains all \(N\) identity columns of \(U\) and \(m\) columns of \(V\).
Eliminating \(U\) leaves \(a_{N+i-j}=a_{i+(N-1-j)+1}\), giving exactly the transpose minors up to permutation.
This bijection gives \(M_m\) and requires no division by a square minor.

Conjugation fixes the real poles and the regular constant at \(Q_+\), so the harmonic difference extends with value zero there and is identically zero.
With \(\psi(0)=c\) the local primitive has the indicated real symmetry.
Since \(s\) vanishes to order at least \(n\), \(x^{-n}s\exp(n\psi)\) is holomorphic and its modulus agrees with the weighted local size up to the fixed metric.
The coefficient transformation is triangular with diagonal \(e^{nc}\).
Thus the contraction is \(e^{nqc}\Xi_m\), without a squared complex norm or factorials.
Cauchy bounds for fixed \(q\) and norm-preserving extensions of kernel forms give the upper half of (11).

For the lower half, determinant maximization bounds every dual coordinate by one and the basis wedge norm between \(1\) and \(r!\).
If the largest normalized \(q\)-minor approached zero, one could take unbounded \(n\) since each finite matrix has rank \(q\).
In the [local frames of v10](../../claims/Yin_C_G0858_v10.md#norms) the phases on the countably many overlap components converge along a subsequence.
Cauchy bounds and compact convergence on a finite smaller cover yield limiting sections of a common twist.
The dual coordinate estimate passes to every fixed linear combination, proving independence.
The zero count of each nonzero combination stays \(\deg D\) by the argument principle on small disks and nonvanishing on their compact complement.
The normalized frames include the orders at both marked points.

Cauchy convergence of jets would then put at least \(g+1\) independent sections in the limiting kernel.
Division by one with zero divisor \(Z_0\) cancels the common twist and bounds all poles by \(Z_0-qQ_+\), even for excess vanishing there.
The invariant part and the anti-invariant part divided by \(y\) descend to the sphere, giving rationality.
The resulting functions lie in a space of dimension \(g\) by the same degree \(2g-1\) calculation.
This contradiction gives a uniform positive lower bound.
Evaluating on the complementary restricted dual coordinates recovers that minor times the basis scalar, so the possible exterior loss is at most the fixed \(r!\) times the inverse lower bound.
This proves (11) and verifies the sign in (12), since
\[
 -c(n^2+nq)=C_X(m^2+gm-d).
\]

On this kernel \(U=-[fV]_{<N}\) gives injectivity of the coefficient norm.
Subtracting the two sheet values on \(|x|=\delta\) extracts \(2f_+ V\) after multiplication by \(x^n\).
The coefficient loss is at most \(\delta^{-(N-1)}\) in addition to the exponential boundary cost.
In the reverse direction the convolution for \(U\) costs at most \(N\max(1,\sup|f_+|)\delta^{-(N-1)}\) on these coefficients.
On the compact annulus the divisor frame absorbs the simple poles over \(B\).
At infinity the factor \(z^{d-1+n}=z^{N-1}\) reverses both polynomials with no negative powers.
At \(Q_\pm\) the holomorphic normalized expressions use \(x^{-n}\) and \(x^n\), respectively, with their harmonic factors.
The maximum principle supplies the remaining disk bounds.
Thus both losses in (14) are \(e^{O_P(m+1)}\).

Extending dual unit forms for the coefficient norm to \(\mathbb C^N\) gives coefficient sums of absolute values at most one by phase testing.
Multilinearity bounds the exterior evaluation by \(M_m\), and coordinate forms attain it.
Changing norms costs at most \(e^{gC_P(m+1)}\) in either direction.
With fixed \(g\), (12) proves the first line of (3).
Equation (2) gives \(\log G_m=\Gamma m^2+O_P(m+1)\), proving the second line for every \(m\).

### One extra row and the remaining question

The generators of \(J_m\) include \(\Delta_m\), and expansion along the last column gives \(J_m\mid\Delta_{m+1}\).
In (16) the two cross minors coincide by transposition.
Moving the same pair of indices in both directions preserves the principal signs, and the off-diagonal sign disappears on squaring.
Eliminating the complementary principal block gives the difference in (16), with empty determinant one for \(m=1\).
Adding an indeterminate to its diagonal makes that block invertible over the rational function field, so specialization covers singular blocks.
Every squared generator is divisible by \(D_m'\), including \(\Delta_m^2\), and their gcd is \(J_m^2\).
If both determinants vanish, (16) forces every generator to vanish.
Conversely a zero gcd of the minors forces both determinants to vanish.
With exactly one zero, \(J_m>0\) and \(D_m'\) is the absolute surviving determinant.

Over a good \(R_s\) the [model and restriction in v8](../../claims/Yin_C_G0858_v8.md#jets) still have the two free polynomial coordinates of degrees below \(m\).
The unit \(2Bf\) separates the branches modulo \(x^{2m+1}\), and \(x\) is a local nonzerodivisor cutting out \(Q_+\).
The kernel twist has degree \(2(m-1)+d-(2m+1)=g-2\).
Left exactness suffices.
Eliminating \(U\) and reversing \(V\) leaves \(a_{i+j+1}\) for \(0\le i\le m,\ 0\le j<m\), compatibly at every depth.
For a Smith exponent \(a<s\) the input must lie in \(p^{s-a}R_s\) and has zero residue.
An exponent \(a\ge s\) leaves one residue direction, including \(a=\infty\) at every depth.
Thus the sum of image dimensions gives \(v_p(J_m)\) with exactly the divergence stated in (17).
The depth-one test and (15) give the simultaneous congruence criterion.
Over \(\mathbb Q\) the same rank test detects \(J_m=0\).
Over both fields a section gives its effective divisor and conversely, and extending the field preserves the matrix rank test.
No claim of smooth reduction at bad primes or of surjectivity of reduction on kernel sections is needed.

**Boundary check.**
I tested the two vanishing cases on
\[
 P=x^{14}+2x^9+2x^7+2x^5+1 .
\]
Here \(P(-1)=-4\), giving a root below \(-1\).
For a short exact verification in \(\mathbb F_5[x]/(P)\), repeated squaring with \(x^{14}=-2x^9-2x^7-2x^5-1\) gives
\[
 x^{39063}=1,\qquad
 x^{87}=2+2x+2x^2+x^3+2x^4+2x^5+2x^6+3x^7+x^8+x^9+x^{10}+3x^{13}.
\]
I also checked the reductions by successive multiplication by \(x\).
Since \(39063=87\cdot449\) is prime to five, the reduction is separable and some root has order divisible by the prime \(449\).
The order of five modulo \(449\) is \(14\), since \(5^7\equiv-1\) and \(5^2\not\equiv1\).
Thus the Frobenius orbit fills the degree, proving irreducibility.
Every ratio of two distinct reduced roots is a power of that root with exponent \(5^i-5^j\) for distinct \(0\le i,j<14\).
This exponent is prime to \(449\), so the ratio still has order divisible by \(449\).
A torsion ratio of distinct original roots would therefore generate a field containing a primitive \(449\)-th root.
Its degree would be at least \(448\), since translating \((x^{449}-1)/(x-1)\) by one gives a monic polynomial reducing to \(x^{448}\) modulo \(449\) with constant \(449\), precluding any proper monic integral factorization.
But two distinct conjugates generate a field of degree at most \(14\cdot13\).
This verifies full degree at every power.

Applying \(P_{2j}(x^2)=P_j(x)P_j(-x)\) twice gives \(A=1+O(x^5)\) and \(B=1-16x^3+O(x^4)\).
Hence \(a_1=a_2=0,\ a_3=8\).
Direct expansion gives \(\Delta_1=\Delta_2=J_1=0,\ \Delta_3=-512,\ J_2=64\).
At \(m=1\) the extra row still leaves a zero column and every lifting depth contributes one at every good prime, while the longer rectangle contains the nonzero third entry.
At \(m=2\) the only nonzero maximal minor of the one-extra-row matrix is \(-64\).
This exact example tests the boundaries only.

On \(\mathcal I_2\) both gcds are positive, and taking good parts in (15) bounds the log for \(D_m'\) between the log for \(J_m\) and twice that log.
For \(g=1\) the negative degree excludes sections over both fields, giving \(J_m\ne0\) and good part one everywhere.
For \(h=0\) the good part of \(D_m'\) divides that of \(\Delta_m\), so v9 gives (18) on any infinite \(\mathcal I_2\).
A finite set supplies no limit to test.
For higher genus and positive height v15 leaves the moving-prime sum open.
The separate fixed-place estimates give no summable uniform control of this sum.

### Source completeness and review limits

I accept the established external inputs at their identified statement and applicability scopes.
I checked [CZ05 v2, Proposition 2, p. 7](../../literature/pdf/CZ05.pdf#page=7), [Smy08 v2, pp. 322–323](../../literature/pdf/Smy08.pdf#page=1) and [Wus02, §5, pp. 5–6](https://assets.cambridge.org/97805218/07999/excerpt/9780521807999_excerpt.pdf#page=5) against the units and normalizations above.
The height-zero argument is the irreducible unit case of Kronecker's theorem identified on p. 322.
The [total measure convention](../literature/Den09/Yin_U001.md#mahler-measure) retains the full sum over roots.
The [PID convention](../literature/Hun74/Yin_U005.md#hun74-u005) applies to these finite matrices over \(\mathbb Z\) and \(\mathbb Z_p\).
I checked [Tag 0B5B, Lemma 53.5.2](../../literature/pdf/The26b/0B5B--20261105.html#0BS6) for the smooth projective complex curve, including its use on the divisor obtained after cancellation of the limiting twist.

I checked [Schlumprecht, 9 September 2023, Theorem 1.4.3, p. 18](https://people.tamu.edu/~t-schlumprecht/course_notes_math655_23c.pdf#page=18) for both complex extensions with the ambient norm as seminorm, and [Theorem 1.5.1, pp. 21–22](https://people.tamu.edu/~t-schlumprecht/course_notes_math655_23c.pdf#page=21) for the determinant-maximizing Auerbach basis construction.
I checked [Behrend, Di Francesco and Zinn-Justin, arXiv:1202.1520v2, §4, (30), p. 8](https://arxiv.org/pdf/1202.1520#page=8) with \(i_1=j_1=i,\ i_2=j_2=m+1\).
This is the correct Desnanot–Jacobi attribution for the locally proved (16).
I found no entry for that paper in the [bibliography](../../literature/references.bib) at inspection.
Registration by the responsible author remains outside this single-file review.
The citation supplies the identity and locator, and no mathematical premise is outstanding on that account.
For v14 I checked [Forrester, (1.7) and §2.2](https://arxiv.org/pdf/1806.10411#page=2) for the permutation identity and [Gehrunger–Pink, Proposition 3.1.7](https://arxiv.org/pdf/2404.14214#page=24) for the valuation-two residue comparison.
The polynomial functionals and exclusion of rational residue solutions are proved locally.

After my own checks I compared [R1497](Yin_R_G1497_v1.md#finding) and [R1498](Yin_R_G1498_v1.md#finding) on ranks and Smith ideals, [R1521](Yin_R_G1521_v1.md#finding) on the model and lifting, [R1524](Yin_R_G1524_v1.md#finding) on the single theta height, [R1525](Yin_R_G1525_v1.md#finding) on the exterior norm and capacity, [R1528](Yin_R_G1528_v1.md#finding) on the fixed-prime limits and [R1535](Yin_R_G1535_v1.md#finding) on the extreme branch and fixed-field estimate.
I used their unchanged coverage of earlier inputs and source checks at those scopes, including the Jacobian, local heights, contour and capacity arguments.
The separate existence discussion in R1528 and the sufficient classes in v13 are unnecessary here.
My v14 coverage ends with the local premises used above and excludes its alternative twin proof and quadratic controls.
I did not re-audit the original external proofs, perform proof-assistant verification or assess novelty.
The local bounds, both directions of the equivalence and the analytic estimates concern fixed inputs with the specified orders of limits.
They yield neither alternative required for unrestricted Lehmer.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v15 Statement](../../claims/Yin_C_G0858_v15.md#statement) | All hypotheses, definitions, heights, (1)–(4), all-index and nonzero-index scopes, good primes and empty products. |
| [Finding](#finding) | [v15 Matching converse](../../claims/Yin_C_G0858_v15.md#matching) | All five conditions, both directions, (5)–(6), norm weights, positive height and both progression bounds. |
| [Finding](#finding) | [v15 Power comparison](../../claims/Yin_C_G0858_v15.md#powers) | Both assertions of (7), precision gain, infinite ranks and the Taylor-order qualification. |
| [Finding](#finding) | [v15 Finite bounds](../../claims/Yin_C_G0858_v15.md#smith) | Full rank, (8)–(9), all minors, both inequalities in (2), (4), fixed-prime limits and singular squares. |
| [Finding](#finding) | [v15 Complementary minors](../../claims/Yin_C_G0858_v15.md#exterior) | Raw space, (10), additional rows, kernel dimension and bijection with all maximal minors. |
| [Finding](#finding) | [v15 Normalized jets](../../claims/Yin_C_G0858_v15.md#jets) | Real symmetry, triangular determinant, both bounds of (11), uniform lower bound for all indices and (12). |
| [Finding](#finding) | [v15 Coefficient norm](../../claims/Yin_C_G0858_v15.md#coefficients) | Truncation (13), both directions of (14), all local frames, exact exterior maximum and both lines of (3). |
| [Finding](#finding) | [v15 Adjacent determinants](../../claims/Yin_C_G0858_v15.md#adjacent) | Both divisibilities (15), identity (16), singular complementary blocks, empty determinant and all zero cases. |
| [Finding](#finding) | [v15 One-extra-row twist](../../claims/Yin_C_G0858_v15.md#lifting) | Degree, reduction compatibility, (17) at all good depths including infinity, field criteria and genus one. |
| [Finding](#finding) | [v15 Moving good primes](../../claims/Yin_C_G0858_v15.md#question) | Equivalence of the two vanishing assertions on an infinite index set, finite-set qualification, genus one and zero height. The general question (18) remains open. |
| [Finding](#finding) | [v14 Local input](../../claims/Yin_C_G0858_v14.md#statement) | Exact local setup and (2)–(3) for the original polynomial and each powered minimum. |
| [Finding](#finding) | [v14 Stopping disks](../../claims/Yin_C_G0858_v14.md#disks) | Scaled polynomial parts, child errors and terminal nonsquareness in odd and dyadic residue characteristic. |
| [Finding](#finding) | [v14 Energy](../../claims/Yin_C_G0858_v14.md#boundary) | Separation, square factors on other disks, minimizing weights, signed masses and Gauss averages. |
| [Finding](#finding) | [v14 Moments](../../claims/Yin_C_G0858_v14.md#residues) | Finite reproduction, Laurent coefficients and (9) through the zero-depth case. |
| [Finding](#finding) | [v14 Arbitrary minors](../../claims/Yin_C_G0858_v14.md#minors) | All row and column selections, factorial cancellation, signed completion and discriminant loss in (2). |
| [Finding](#finding) | [v14 Primitive relation](../../claims/Yin_C_G0858_v14.md#norm) | Exact row threshold and dyadic loss in (3), rank budget (12) and equality of energy with the fixed-prime coefficient. |
| [Finding](#finding) | [v14 Local matching](../../claims/Yin_C_G0858_v14.md#matching) | Both sides of (13) with the valuation of two and full degree factor. |
| [Finding](#finding) | [v14 Local content](../../claims/Yin_C_G0858_v14.md#content) | Integral nonzero content after division by four and both bounds of (14). |
| [Finding](#finding) | [v13 Powered data](../../claims/Yin_C_G0858_v13.md#statement) | Powered inputs, matching depth at each place and the fixed-input parts of (1)–(2) used here. |
| [Finding](#finding) | [v13 Exterior branch](../../claims/Yin_C_G0858_v13.md#arch) | Disk, extreme distance, admissible cut approximation and factor four. |
| [Finding](#finding) | [v13 Independent units](../../claims/Yin_C_G0858_v13.md#gcd) | Forward implication from the fixed-field estimate including all places and exceptions. |
| [Finding](#finding) | [v11 Determinant limits](../../claims/Yin_C_G0858_v11.md#statement) | Fixed-prime limits and support, common nonzero set, full logarithmic limit and height identity in (1)–(2). |
| [Finding](#finding) | [v11 Limit argument](../../claims/Yin_C_G0858_v11.md#bounds) | Translation and local determinant comparisons feeding the fixed-place limits, good sum and capacity identification. |
| [Finding](#finding) | [v10 Complex minimum](../../claims/Yin_C_G0858_v10.md#statement) | Germ, coordinate, capacity normalization and identification of the constant by the square limsup. |
| [Finding](#finding) | [v10 Harmonic remainder](../../claims/Yin_C_G0858_v10.md#harmonic) | Sheet signs, harmonic extensions and expansion (2). |
| [Finding](#finding) | [v10 Meromorphic spaces](../../claims/Yin_C_G0858_v10.md#spaces) | Representation and contractions (3)–(5) at fixed excess, including index zero. |
| [Finding](#finding) | [v10 Moving norms](../../claims/Yin_C_G0858_v10.md#norms) | Weighted supremum, uniform comparisons, limiting sections, zero count and rational descent. |
| [Finding](#finding) | [v10 Exterior growth](../../claims/Yin_C_G0858_v10.md#growth) | Dual-form norm, adjacent estimates and quadratic exponent (9). |
| [Finding](#finding) | [v9 Height](../../claims/Yin_C_G0858_v9.md#statement) | Single translated theta divisor and the full good-part limit in (1). |
| [Finding](#finding) | [v9 Height argument](../../claims/Yin_C_G0858_v9.md#limit) | Translation, multiplicity and good local identities feeding (5), fixed places, torsion and approximation. |
| [Finding](#finding) | [v8 Square input](../../claims/Yin_C_G0858_v8.md#statement) | Powered minima, integral inverse germ, common index set and good-prime convention. |
| [Finding](#finding) | [v8 Integral model](../../claims/Yin_C_G0858_v8.md#model) | Direct images, genus, divisor classes and the smooth characteristic-zero and good bases. |
| [Finding](#finding) | [v8 Restriction](../../claims/Yin_C_G0858_v8.md#jets) | Polynomial coordinates, separating factor, kernel twist and base rings. |
| [Finding](#finding) | [v8 Smith lifting](../../claims/Yin_C_G0858_v8.md#lifting) | Shift and sign, reduction images, infinite depths and field extension. |
| [Finding](#finding) | [v5 Determinantal ideals](../../claims/Yin_C_G0858_v5.md#smith) | Smith input intersections and invariance of minor ideals under invertible operations. |
| [Finding](#finding) | [v4 Dyadic levels](../../claims/Yin_C_G0858_v4.md#construction) | Congruence, distinct orbits, measures and integrality with unit inversion. |
| [Finding](#finding) | [v4 Rank identity](../../claims/Yin_C_G0858_v4.md#hankel) | Shifted rank, entire congruences, infinite ranks and (4) at each fixed prime. |
| [Finding](#finding) | [v4 Rank proof](../../claims/Yin_C_G0858_v4.md#rank-proof) | Normalized degrees, recurrences, Smith generator counts, field criterion and both lower-limit cases. |
