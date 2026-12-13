---
author: Yin
---

# Independent review of the heights and determinant rates for Salem powers

<a id="finding"></a>
## Whole proof of C0858 v12

At 2026-12-12T21:27 UTC I completed this independent mathematical review for Yin, the human record author.
I checked the [entire candidate](../../claims/Yin_C_G0858_v12.md#statement), SHA-256 `F65877F0E331B44A392F036B4274D5280321AE9153AC210F6E414AD51D24E351`.
I was the Codex reviewer in a separate context outside development and repair, with the fixed text and assignment and no proposer discussion or defense.
I formed my findings from the statements, proofs, necessary mathematical inputs and source evidence before consulting earlier project review findings.

**I recommend a proved assessment of (1)–(3), including the unconditional strictness assertion.**
I found no blocking mathematical or source gap.
In fact at \(N=600,\ e=1\) in the stated integer family the total rate exceeds the sum of the individual prime rates by more than \(1/6\), as checked below.
The transfer of the small-\(t\) expansions to integer inputs is conditional on a sequence with \(e\mu\to0\).
This finding makes no adoption and gives no completion judgment for the [unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract).

### The input and the rates being compared

Write \(\tau=\exp\mu\) for the Salem number.
The neutral roots pair under complex conjugation and inversion, since irreducibility excludes \(1,-1\).
Together with \(\tau,\tau^{-1}\) this gives even degree, product one and an inversion-invariant multiset.
If distinct conjugates had equal \(j\)-th powers for a positive integer \(j\), moving the first to \(\tau\) by transitivity would force the second to have the same maximum modulus.
Thus there are \(d\) distinct powers in a single orbit.
The coefficients are rational algebraic integers, and reversal leaves the monic polynomial unchanged.
This proves the assertion about \(P_j\), including constant term one, \(m(P_j)=j\mu\) and \((P_e)_j=P_{ej}\).
The total logarithm has no degree divisor.
Different exponents give disjoint orbits since their maxima differ.

Fix \(P,e\) throughout the determinant limit.
Put \(A=P_{2e}, B=P_{4e}, n=2d, D_* = |\operatorname{disc}(AB)|\), and take the plus branch \(f=\sqrt{A/B}\) at zero.
In C0858 v4 the operation \(U(x)U(-x)=U_{\rm next}(x^2)\) acts by signed coefficient squares plus even integral polynomials.
It fixes integral inputs modulo two and takes congruence modulo two to congruence modulo four.
Hence \(A\equiv B\bmod4\).
The unit \(B\) permits formal division, and the square root of \(1+4Y\) is integral by recursion at odd primes and \(v_2(4^j\binom{1/2}{j})=j-v_2(j!)\ge1\) for \(j>0\).
Simple branch orders exclude rationality even over the local fields.

For \(\Delta_m=\det([x^{i+j+1}]f)_{0\le i,j<m}\) the set \(\mathcal I\) of positive indices with \(\Delta_m\ne0\) is infinite.
Indeed for the moments of \((f-1)/x\), a nonsingular leading block of size \(l\), initially zero, gives a monic degree-\(l\) polynomial orthogonal to the preceding powers.
Its first nonzero pairing is with some \(x^j,\ j\ge l\), since otherwise there is a recurrence.
Its shifts through degree \(j\) have vanishing mixed block with the first \(l\) powers and a nonsingular antitriangular block among themselves.
This verifies the shift and induction in v4.

I checked the following two conclusions of C0858 v11 at this input, writing \(\gamma_p=\lim_{m\in\mathcal I,\ m\to\infty}v_p(\Delta_m)/m^2\).
They use \(v_p(p)=1\) and the same \(\mathcal I\) for every limit.
\[
 C_e=\lim_{\substack{m\to\infty\\m\in\mathcal I}}\frac{\log|\Delta_m|}{m^2}
     =\min_K\log\operatorname{cap}K=h_e+\sum_p\gamma_p\log p,\qquad
 0\le\gamma_p\le\frac{2v_p(D_*)}{n^2}.
\]
Here \(K\) runs over compact sets with holomorphic single-valued continuation of \(f(1/z)\) in the unbounded complement.
Only primes dividing \(D_*\) can have nonzero individual rates.

### Verification of the determinant and height interfaces

On the smooth double cover in characteristic zero and over the good bases \(p\nmid 2D_*\), the two charts give direct images \(\mathcal O\oplus\mathcal O(-d)\) for the structure sheaf and \(\mathcal O^{\oplus2}\) for \(\mathcal O(D_B)\).
In the second calculation \(1,y/B\) become \(y,A\) on multiplying by the local equation \(y\) above \(B=0\).
The fibres are geometrically integral by simple branching, the genus is \(g=d-1\), and \(L_0=\mathcal O(D_B-H)\) has no sections since its direct image is \(\mathcal O(-1)^{\oplus2}\).
Here \(H\) is the infinity fibre and \(D_B\) counts the ramification points of \(B\) once.
The divisors of \(B,x,dx/y\) in characteristic zero are \(2D_B-dH,Q_++Q_--H,(d-2)H\), respectively.
Thus \(L_0^2\) is canonical, duality gives symmetry, and the effective locus for \(L_0+W\) is an irreducible ample theta translate avoiding zero.
We use \(Z=Z_e=[Q_--Q_+]\), \(Q_\pm=(0,\pm1)\).

In v8 the \(2m\)-jet restriction at \(Q_+\) on pairs \(U+fV\) of degrees below \(m\) has determinant \(\pm\Delta_m\).
Eliminating \(U\) leaves entries \(a_{m+i-j}\) for \(a_j=[x^j]f\), and reversing the columns gives the displayed shift.
Its kernel consists of sections of \(L_0+mZ\) by the divisor of \(x\), also modulo each good \(p^s\) since \(2Bf\) is a unit along that jet.
Hence \(mZ\) avoids theta exactly on \(\mathcal I\).

In v9 and v11 the fixed restrictions use thickenings of degrees \(g+1\) and \(2k\) respectively, \(k=d\), added to degree \(g-1\).
These large degrees exceed \(2g-2\), also after subtracting one point for the v11 evaluations.
Riemann–Roch gives the stated ranks and surjections.
The pointed family gives the universal line bundle up to pullback.
In the two-chart argument the affine modules and overlap are flat over the parameter ring.
The Čech cokernel is finite by clearing negative powers of the first-chart generators on the second chart, hence zero by fibre vanishing and Nakayama.
The kernel commutes with base change and is finite flat by the bound on Laurent degrees in a free summand presentation.
The target jets are finite locally free.
The determinant cuts theta once in both constructions.
Deleting one point from \(D_B\) leaves a divisor \(E\) with only the constant generating section and simple zeros along \(E\).
At a point of \(E\), moving \(U\) to first order in \(\mathcal O(E-U)\) prevents its unique kernel line from lifting a nonzero vector, since a unit times the moving parameter is nonzero over the dual numbers.
Eliminating the invertible block gives a simple determinant zero.
There is no vertical divisor at a good prime since the special fibre is integral and the origin avoids this locus.

The good Jacobian is an abelian scheme with connected special fibre and gives the Néron model.
Normalizing the common duplication function to be one at zero makes every local height zero there.
Consequently the good intersection has zero additive correction.
At depth \(s\) the image of the kernel on reduction to depth one has dimension the number of Smith exponents at least \(s\).
Both restrictions have the same kernel sections compatibly in \(s\), so summation gives \(\lambda_p(mZ)=v_p(\Delta_m)\) at good primes.
At any fixed place \(\lambda_v(mZ)=o(m^2)\) on \(\mathcal I\).
For torsion the orbit is finite, and otherwise the multiples are distinct and the approximation theorem applies to each off-divisor multiple with the ample canonical height \(m^2h_e\).
Effectivity bounds the local function below.
This uses dJM14 Theorem 4.1 even if \(Z\) itself lies on theta.
The global sum over \(\mathbb Q\) has real weight one and finite weights \(\log p\), so the logarithm of the good part divided by \(m^2\) tends to \(h_e\) after deleting the real place and the finitely many bad primes.
There is one copy of theta.

For the other primes I checked v10–v11 with \(D=D_B+(k-1)H,\ L_*=Q_--Q_+\).
Multiplication by \(x^m\) realizes sections for \(D+mL_*\) by pairs of degrees below \(m+k\) annihilated by \(2m\) independent coefficient rows.
The top vector \(\Omega_m\) obtained by contraction projects on the last \(k\) coefficients in both polynomials to \(\pm\Delta_m\) by complementary minors.
The two constant rows at the next size have determinant \(-2\) in the constant columns.
Dividing the remaining pairs by \(x\) gives the smaller system of rows and the next coefficient at \(Q_+\).
Thus contraction at the larger minus point equals \(\pm2\) times contraction at the smaller plus point on their common kernel, even across zero minors.

Rigidification at \(\infty_+\) removes the base twist of the translation isomorphism by \(Z\).
The local generators of \(\mathcal O(L_*)\) at \(Q_\pm\) are \(x^{\pm1}\).
In compact clopen frame pieces the evaluation increments are locally constant integers with a common translation neighborhood of invariance.
Some positive multiple of \(Z\) lies there by compactness, so the increments are periodic on the orbit with rational means \(\bar u_\pm\).
The common kernel transports agree because \(L_*-Q_-=-Q_+\).
Each point scalar enters contraction once and determinant transitions of fixed isomorphisms have bounded valuation.
Hence the valuation \(b_m\) of the transported vector satisfies
\[
 b_{m+1}-b_m=m(\bar u_+-\bar u_-)+O(1),\qquad
 b_m=\tfrac12(\bar u_+-\bar u_-)m^2+O(m+1).
\]
The jets on \(kH\) change by bounded determinant valuation per step since \(L_*\) misses \(H\).
Their raw coefficient change has determinant \(\pm2^k\) from the two sheet values \(1,-1\).
The valuation of the restriction determinant is \(\lambda_p+O(1)\) off theta, since subtracting its local principal divisor leaves a local function continuous throughout each compact piece.
This gives \(v_p(\Delta_m)=b_m+\lambda_p(mZ)+O(m+1)\) on \(\mathcal I\), with all constants here for fixed \(P_e,p\).
It proves existence of each rate, nonnegative by integrality.
Adding the finitely many remaining rates gives convergence of the total rate on \(\mathcal I\), without passing a limit through a moving prime sum.

### The fixed-prime bound and the complex minimum

For the fixed-prime upper bound I checked the square step of C0858 v5, since the rectangular gcd alone cannot bound the chosen minor above.
With \(S=AB\), all \(n\) residues of \(2f'/f\) are \(\pm1\), and every root is a local unit.
For root \(\alpha_i\) of \(S\) let \(t_i,\delta_i\) be the maximum and sum of its separation valuations, and put \(D_p=v_p(D_*)=\sum_i\delta_i\).
In the expansion in \(x-\alpha_i\) on a circle just inside the nearest separation, avoiding zeros of the approximating polynomials \(U,V\), the coefficient of order \(-1\) in \(2(U'/U-V'/V-f'/f)\) is \(2k_i-c_i\), with \(c_i=\pm1\).
Here \(k_i\) counts numerator zeros minus denominator zeros inside.
This odd integer is nonzero and has valuation at most \(\log_p(1+2a)\) for total degree \(a\).
The simple central factor of \(S\) cancels the scale cost, leaving \(\delta_i\) and the two polynomial Gauss increments at depth \(t_i\).
For the matrix with these maxima on the diagonal and pair valuations off it, the simplex minimum is at most \(2D_p/n^2\) by uniform weights.
Its potential is constant at that minimum on the minimizing support by mass transfer.
Choosing a support centre maximizing the truncated valuation to a given integral zero bounds all its other truncated valuations by the corresponding pair valuations by ultrametricity.
Thus its weighted increment is at most that minimum, while nonintegral zeros add nothing.

A primitive relation on the first \(r+1\) columns with \(h\ge r+n\) rows gives \(V\) by reversal and \(U=[fV]_{\le r}\), both primitive.
The defect after multiplication by \(SUV\) has degree at most \(2r+n-1<h+r\), and vanishes to the relation precision below \(h+r\) by differentiation.
Hence the precision is at most \(\max_i\delta_i+4rD_p/n^2+\log_p(1+4r)\).
Intersecting these columns with the last \(m-r\) Smith directions of the \(m+n-1\) row block bounds exponent \(r+1\).
Summation from \(0\) to \(m-1\) gives \(2D_p m(m-1)/n^2+O(m\log(2m))\).

In v4 a monic shift recurrence lifts to an integral rational approximation, and a reduced integral rational series has integral normalized denominator since no pole can lie inside the unit disk.
Thus the least rank \(r_s\) is the least recurrence length modulo \(p^s\).
For finite rank the first \(r_s\) shifts generate by reducing the shift module modulo its own \(p\)-multiple and lifting through \(p^s=0\) in the coefficient ring.
The first \(r_s\) coordinates detect every sequence by recurrence.
The number of rectangular Smith exponents below \(s\) is at most \(r_s\), so \(\sum_s(m-r_s)_+\) is bounded by the rectangular sum.
At \(m=r_s<\infty\) the leading square has the exact image generator counts at all depths through \(s\), hence equality with that rank sum.
If all ranks are finite they are unbounded by nonrationality, which suffices for the required upper bound along a subsequence.
At the first infinite rank \(s\), take a monic preceding annihilator \(Q\) of degree \(l=r_{s-1}\).
For \(s>1\) applying the squared shift polynomial \(Q^2\) to the moments and dividing by \(p^{s-1}\) gives a nonrecurrent sequence modulo \(p\), since a recurrence would annihilate the original sequence at depth \(s\) after multiplication by \(Q^2\).
In the basis extended by shifts of \(Q\) the cross blocks have depth at least \(s-1\) and the initial block exponents are at most \(s-2\).
The Schur correction therefore has depth at least \(s\), also for an empty initial block.
Arbitrarily large nonsingular reduced blocks yield only linear valuation along that subsequence.
For \(s=1\) the same leading-block test applies directly modulo \(p\).
This verifies the needed square liminf.
Zeros contribute \(+\infty\) to valuations and the existing limit on \(\mathcal I\) therefore obeys the bound.

For completeness I checked the identification of the complex rate in v10.
Write \(G\) for the odd harmonic primitive and \(c_*\) for the constant in \(G=-\log|x|+c_*+o(1)\) at \(Q_+\).
The real periods of the \(g\) complex holomorphic coefficients have zero kernel by constancy of a real harmonic primitive on the compact surface.
The double cover has first Betti number \(2d-2=2g\) by lifting a triangulation, so the real periods can be canceled, with the two real residues contributing only imaginary loop periods.
Antisymmetry gives opposite singularities.
Each positive component must contain the positive pole by the maximum principle, so the positive sheet gives the exterior continuation away from the projected zeros.
The projected \(|G|\) has Riesz mass one by its logarithmic slope at infinity.
Its logarithmic potential in the \(\log|z-u|\) sign equals that absolute value minus \(c_*\) by harmonic subtraction at infinity.
It is constant \(-c_*\) on the compact zero set, giving log capacity \(-c_*\) by the equilibrium test.
For any competing cut the first \(2m\) rows for \(1,f\) in v6 leave this same shifted minor.
The squared Vandermonde contour estimate has coefficient \(1/4\) on scale \((2m)^2\), hence coefficient one on scale \(m^2\).
Filling and decreasing polygonal neighborhoods give the bound for all compact cuts.

In the norms weighted by \(\exp(mG)\) the two adjacent kernel norms are uniformly comparable by removing fixed pole disks and applying the maximum principle to the holomorphic local representatives.
The dual evaluations have sizes comparable to \(\exp(\mp mc_*)\).
Indeed determinant-maximizing unit bases dominate the maximum coordinate norm by single-column replacement.
Taking convergent transition phases and locally uniform holomorphic limits preserves independence by the smaller finite cover and preserves the zero count by the argument principle.
Common vanishing at a marked point would give \(2k\) independent meromorphic ratios with pole allowance of degree \(g-2+2k\), of dimension \(2k-1\) by Riemann–Roch.
These ratios are rational by splitting under the involution.
The contraction bounds in dimension \(2k\) lose at most a factor \(2k\) by dual extension and expansion along a norm-minimizing lift.
Thus successive vector norms have ratio comparable to \(\exp(-(2m+1)c_*)\), and the log norm is \(-c_*m^2+O(m+1)\).
Normalized jets have bounded norms and opposite sheet factors cancel in their determinant.
Along differences of returning powers all countably many phases tend to one.
The limiting jet map has zero kernel since \(D-kH=D_B-H\), and the basis wedge norms lie between one and \((2k)!\).
This recovers the log norm up to \(O(1)\) on a subsequence.
The limsup equals the cut minimum, and the total limit on \(\mathcal I\) equals that limsup because the other log determinants are \(-\infty\).

### The disk comparison at the required scope

I checked [C0855 v8](../../claims/Yin_C_G0855_v8.md#statement) directly at the two positive exterior points, including its proof inputs.
The inspected proof through the powers application has SHA-256 `FF4BE589482B9834E50877BB0C94837FBD5C550720F209AFA9685CADE5456FFF`.
Take \(S(z)=z^{2d}A(1/z)B(1/z)\).
This is a simple monic integer product with total logarithmic measure \(u=6t\).
The factors at zero and infinity introduce no further branch orders.
The disk contains \(d-1\) zeros and \(d-1\) poles, and the detached segment joins one of each.
Thus their union is admissible by constant winding on each component.

In the reciprocal-distance sign the minimum energy on a compact carrying a finite-energy probability is minus log capacity.
Indeed Vandermonde expectation gives one direction and capped energies of maximizing configurations give the reverse after the diagonal cost tends to zero.
First variation against finite-energy probabilities gives the lower bound on mutual energy and equality almost everywhere for the equilibrium itself.
Lower semicontinuity then bounds the potential above on its support.
For an approaching exterior point, comparison to its nearest support point costs at most \(\log2\) times the mass near the limit point plus a term tending to zero away from it.
Absence of atoms and the maximum principle extend the upper bound everywhere.
Hence equality holds on integration against every finite-energy probability on the compact.
For a signed mass-one trial whose positive summand is carried there, the mutual energy with equilibrium is at least the minimum, since the subtracted summand sees the global upper bound.
The zero-mass sign follows by integrating the Gaussian quadratic forms on finite scale intervals and using the dominating absolute logarithm.
This proves the signed inequality with the correct direction.

For \(H=K'\cup D\), \(D\) the disk, write \(\omega\) for equilibrium, \(\lambda\) for circle probability and \(l=\log\operatorname{cap}H\).
Testing against area and taking super-means gives constant potential \(-l\) in the open disk.
Circular averaging excludes interior mass and gives \(\int\log|w|\,d\omega=l\).
The vanishing inverse moments there and the Poisson coefficients give \(\omega=\lambda+\sigma-\beta\sigma\), with exterior part \(\sigma\) and sweep \(\beta\sigma\le\lambda\).
Thus for a finite-energy probability \(\nu\) on \(K'\), the positive summand of \(\nu+\omega-\lambda\) is \(\nu+\sigma\) on \(K'\).
Expansion gives
\[
 l-\log\operatorname{cap}K'\le I(\nu)+2\int\log^+|z|\,d\nu .
\]
The bounded circle potential on compact sets and the equilibrium equalities control the mutual integrals even on intersecting supports.

For a polygonal graph joining roots within their components, use radii \(\min(1,\delta_i)/(8n)\) with nearest distances \(\delta_i\).
At most six incoming nearest-neighbor edges fit by angular separation \(\pi/3\).
Maximum degree seven gives thirteen greedy matching colors, with directed multiplicity at most two.
Dividing one Vandermonde row difference per short matched pair by its separation costs at most \(n^{n/2+\#\mathrm{pairs}}\exp(2(n-1)u)\) for the determinant by row norms.
The original absolute determinant is at least one.
Thus \(\sum_i\log^+(1/\delta_i)\le26n\log n+52nu\).
Lifting each arcsine law along the projected stopped path by first hits does not decrease distances and costs at most \(\log(32n)+\log^+(1/\delta_i)\) in self-energy.
Relative pair displacement at most \(1/(4n)\) costs at most \(1/(2n)\) per mutual energy, with ordered centre sum \(-\log|\operatorname{disc}S|\le0\).
For the equal mixture the self-terms divide by \(n^2\) and the radial term is at most \(2u/n+1/(4n)\) by the unit Lipschitz bound.
This gives exactly \((\log(32n)+26\log n+54u+3/4)/n\).

Closed dyadic square unions decrease to the actual compact cut and preserve exterior admissibility.
Their fillings contain the roots and an exterior loop isolating any one filled component excludes a singleton branch point by odd monodromy.
For these polygonal fillings one can subdivide into finitely many triangles, inserting the roots as vertices, and use the edges for the connected paths.
This verifies the joining requirement also at point contacts.
The boundary, intermediate graph and filling have equal capacity by moving each Vandermonde coordinate to the boundary, also after adjoining the disk by inclusion in the enlarged filling.
Maximizers for each fixed tuple size pass to the decreasing intersection, then taking the infimum over tuple sizes gives capacity continuity.
The lower bound passes before taking logarithms, proving positivity.

For any admissible set containing the disk its filling meets every intermediate radius between \(e^{2t}\) and \(e^{4t}\), since a missing circle would have odd branch winding.
Now let \(\omega\) be equilibrium for the disk together with the detached segment.
Transfer its exterior part to these radii by least angle, measurable by compactness of the angular sublevel slices.
Distance can only increase.
The aligned Poisson density at one dominates each new density and its integral is at most one by the circle identity and lower semicontinuity.
Thus adding the new exterior part and subtracting its sweep from \(\lambda\) leaves a probability.
The Green kernel \(\frac12\log(1+(|z|^2-1)(|w|^2-1)/|z-w|^2)\) can only decrease, and the radial cross term stays \(-2L(t)\).
The original Green energy is \(L(t)\) by expanding \(I(\omega-\lambda)\).
Consequently the new energy is at most \(-L(t)\), which proves the required one-ray minimum.
Here all exterior radii used in the transfer stay strictly away from one at each fixed \(t>0\).

Finally Hadamard on the ordinary Vandermonde gives \(\log D_*\le n\log n+2(n-1)6t\).
Summing the fixed-prime bounds gives \(C_e-h_e\le2\log D_*/n^2\le(2\log n+24t)/n\).
Adding the disk error for \(L-C_e\) now gives \(\log(32n)=\log(64d)\), \(26+2=28\), \(54\cdot6+24=348\), and \(3/4\) over \(2d\) as in (1).

### The minimum and the two strict monotonicities

I checked the real formulas in C0855 v7 beyond its small-input setting.
For \(a_t=2\cosh(2t), b_t=2\cosh(4t)\) one has \(2<a_t<b_t\) for every \(t>0\).
The Joukowski map \(J(z)=z+1/z\) takes the exterior of the disk conformally onto the complement of \([-2,2]\) and the segment onto \([a_t,b_t]\).
The v8 energy proof uses \(|J(z)-J(w)|=|z-w||1/z-w|/|w|\).
The second potential integrated after inversion contributes \(-L(t)\) and the denominator contributes \(+L(t)\).
The lifted interval equilibrium has finite energy by \(|J(z)-J(w)|\le2|z-w|\), and inversion on the compact support keeps finite energy.
Testing in both planes proves equality of the two log capacities.
The arcsine constant potential for length \(b\) is \(\log(4/b)\) by the cosine difference and circle logarithmic mean, hence capacity \(b/4\).
Closing the gap between the intervals decreases distances, so lifting the arcsine probability of the combined length gives \(L(t)\ge\log(1+(b_t-a_t)/4)>0\).

For the pointwise formula put \(R(x)=(x^2-4)(x-a_t)(x-b_t)\) and take the gap mean \(\xi\) with weight \(1/\sqrt R\).
The branch asymptotic to \(z^2\) has opposite imaginary boundary signs on the two intervals, giving the positive density \(|x-\xi|/(\pi\sqrt{|R(x)|})\) by the jump of \((z-\xi)/\sqrt R\).
Its mass is one from the coefficient at infinity.
Endpoint mass \(O_t(\sqrt h)\) in length \(h\) gives a continuous logarithmic potential.
The real derivative vanishes along the intervals and the gap integral vanishes by the mean, so the two constants agree.
For the exterior lift \(\sigma\) the identity \(J(z)-J(r)=(z-r)(z-r^{-1})/z\) cancels the slit singularity in the difference between the pulled-back Green function and \(\log|z|-G\sigma(z)\).
Here \(G\) denotes the exterior disk Green kernel of v7.
The difference is zero on the circle and bounded at infinity, hence zero.
Evaluation at infinity and on the segment gives \(\int\log r\,d\sigma=L(t)\) and \(G\sigma(z)=\log|z|\) there, with only one exterior lift.
The right derivative at the circle gives \(\beta\sigma\le\lambda\).
Equivalently the circle decomposition and the equilibrium tests above give the integrated identity for every finite-energy test on the segment, which suffices without pointwise regularity.

For \(z=\exp(st), w=\exp(rt)\), factoring \(\exp((s+r)t/2)\) out of \(zw-1\) and \(z-w\) gives precisely \(K_t\).
Its sum with \(\log|s-r|\) has diagonal limit \(\log(2\sinh(st)/t)\).
Transporting by \(\log z/t\) therefore gives an atomless \(\sigma_t\) with moment \(L(t)/t\) and potential \(ts\).
The constraint is a first moment, so \(\eta_t=t\sigma_t/L(t)\) is feasible and has potential \(t^2s/L(t)\).
Integration against any feasible measure, including \(\eta_t\) itself, gives \(t^2/L(t)\).
The difference of two feasible measures need not have zero mass.
For its exponential image \(\rho\), however, \(\rho-\beta\rho\) has zero mass.
The Poisson identity gives potential \(G\rho-\int\log|w|\,d\rho(w)\) with \(G\rho=0\) on the circle.
Pairing with the swept difference removes the constant and gives the kernel energy of the original difference.
The segment is separated, swept densities are bounded for fixed \(t\), and the continuous regular part and displayed mutual integral justify absolute integrability for finite-energy competitors.
The Gaussian sign now proves minimality, and infinite energies, including atoms, cannot improve the finite value.
This proves (4).

Write \(M(t)=t^2/L(t)\).
For \(F(x)=x\coth x\), differentiating gives
\[
 F'(x)=\frac{\sinh x\cosh x-x}{\sinh^2x}
      =\frac{2\int_0^x\sinh^2y\,dy}{\sinh^2x}.
\]
Convexity and the tangent at zero give \(y\le\sinh y\le y\sinh(x)/x\).
Thus \(F'(x)/(2x)\) lies between \((x/\sinh x)^2/3\) and \(1/3\), with common limit \(1/3\) at zero.
At \(v\in[w,t]\), \(A=(s+r)v/2\le4t,\ B=|s-r|v/2\), and \(A^2-B^2=srv^2\).
Integration in \(x^2\) from \(B^2\) to \(A^2\), then division by \(2v^2\) from differentiating \(K_v\) in \(v^2\), bounds this derivative between
\[
 \frac{sr}{6}\left(\frac{4t}{\sinh(4t)}\right)^2
 \quad\text{and}\quad \frac{sr}{6}
\]
since \(x/\sinh x\) decreases.
Integrating from \(w^2\) to \(t^2\) multiplies the bounds by \(t^2-w^2\).
The kernel difference extends continuously across the diagonal.
Integrated against \(\eta_t^{\otimes2}\) it bounds \(M(t)-M(w)\) below, and against \(\eta_w^{\otimes2}\) it bounds that difference above.
Both integrals of \(sr\) are one, proving (5), continuity and strict decrease of \(L(t)/t^2\).

Factoring the dominant exponentials instead gives \(K_t/t=\min(s,r)\) plus the positive logarithm in v12 divided by \(t\).
The logarithmic term before division has derivative \(u/(e^{ut}-1)-v/(e^{vt}-1)<0\) for \(u=s+r>v=|s-r|>0\), since \(e^y(1-y)<1\) for \(y>0\).
Division by \(t\) preserves the strict decrease of the positive term.
The smaller parameter's minimizer has nonzero mass and product measure zero on the diagonal.
Testing it at the larger parameter gives strict decrease of \(M(t)/t=t/L(t)\).
This proves strict increase of \(L(t)/t\) without differentiating a minimizer.

### Endpoints and uniformity in both parameters

For the small endpoint put \(s=t^2,\ X(v)=2\cosh(t\sqrt v)\).
On \([0,16]\) the divided differences at \(p=4,16\), divided by \(s\), are \(1+s(v+p)/12+O(s^2)\).
The monomial divided differences are bounded by \(j16^{j-1}\), giving a summable majorant with \(2/(2j)!\) through the endpoints.
The product of inverse square roots is \(W=1-s(v+10)/12+O(s^2)\).
Let \(q\) be the mean under the gap weight \(dv/\sqrt{v(4-v)(16-v)}\) on \((0,4)\).
The mean of \((X-2)W\) is \(sq-10s^2q/12+O(s^3)\).
Dividing by the mean of \(W\) yields \(\xi=2+sq+s^2q^2/12+O(s^3)\).
On the outer interval, \(dX/\sqrt{X^2-4}=t\,dv/(2\sqrt v)\) and \(\log J^{-1}(X)=t\sqrt v\).
Their product cancels the factor \(s\) from the two divided differences, leaving \(1/(2\pi)\) times the integral of
\[
 (X-\xi)W=(v-q)\big(s+s^2(q-10)/12\big)+O(s^3)
\]
against \(dv/\sqrt{(v-4)(16-v)}\).
This weight has mass \(\pi\) and mean ten, giving \(c=(10-q)/2\) and \(-(10-q)^2/24=-c^2/6\).
The substitution \(v=4\sin^2 u\) gives \(q=16(1-\mathbf E(1/2)/\mathbf K(1/2))\), since the squared modulus is \(1/4\).
The increasing tilt \((16-v)^{-1/2}\) of the symmetric gap arcsine law gives \(2<q<4\), hence \(3<c<4\).
All remainders integrate against fixed finite weights.

At infinity the capacities lie between \((b_t-a_t)/4\) and \((b_t+2)/4\), both \(e^{4t}(1+O(e^{-2t}))/4\).
This proves (6).
The two gaps \(4L(t)-L(2t)\) and \(L(2t)-2L(t)\) are positive by the respective strict monotonicities.
At zero they are \(2c^2t^4+O(t^6)\) and \(2ct^2-7c^2t^4/3+O(t^6)\).
At infinity they are \(8t-3\log4+O(e^{-2t})\) and \(\log4+O(e^{-2t})\).
The ratios in (7) are continuous and strictly positive on any remaining compact interval.
This gives absolute two-sided constants in all three lines.

For \(d\ge55\) the original Salem number is a nonzero nontorsion algebraic integer of degree \(d\).
With \(x=(\log\log d/\log d)^3/1200\in(0,1)\) the effective Dobrowolski bound gives \(\mu>\log(1+x)\ge x/2\).
For \(0<t\le1\) and each fixed \(j>0\),
\[
 \frac{E_d(2t)}{t^j}\le\frac{E_d(2t)}{\mu^j}
 \ll_j\frac{(\log d)^{1+3j}}d\longrightarrow0 .
\]
This covers growing \(e\) and does not require \(2t\le1\) in (1).
For \(t\ge1\) put \(B_d=\log(64d)+28\log(2d)+3/4\).
The three replacement errors are bounded respectively by
\[
 E_d(t),\qquad \frac{5B_d+2088t}{2d},\qquad
 \frac{3B_d+1392t}{2d}.
\]
The first two divided by \(t\) tend uniformly to zero even with no upper bound on \(t\).
For a lower constant \(b>0\) in the last line of (7), \(0<a\le b/2784\) ensures \(696t/d\le b/4\) when \(t\le ad\).
For large enough \(d\), \(3B_d/(2d)<b/4\).
Taking a common degree threshold proves (2), including \(t=1\) and the allowed upper endpoint.
It does not require \(2t\le ad\).
There is no assertion of the lower doubling inequality for \(t>ad\).
Positive height excludes torsion for every power in the first line.

If \(t\to0\), then \(\mu\le t\) and a bounded-degree subsequence would have bounded roots and hence finitely many integer coefficient lists, impossible for positive measures tending to zero.
Thus \(d\to\infty\).
Taking \(j=6\) gives \(o(t^6)\) for both errors at both indices, also for the complex limits by (1).
This yields (3) with the stated remainder.

### Integer minima and an unconditional discrepancy

I checked the integer part of C0917 v19 for every \(6\mid N,\ N\ge6\).
Multiplication of \(P^{(N)}\) by \(z-1\) gives \(F_N=z^N(z-2)+2z-1\).
On the circle the phase of \(z^N(2-z)/(2z-1)\) has derivative \(N-3/(5-4\cos\theta)\ge N-3>0\) and winding \(N-1\), by the reciprocal disk automorphism.
Hence there are exactly \(N-1\) simple circle roots including \(z=1\).
Since \(F_N'(1)=3-N<0\), \(F_N(2)=3\) and \(F_N\) is anti-reciprocal, the remaining pair is \(\tau_N,\tau_N^{-1}\), \(1<\tau_N<2\).
Every fixed \(1<z<2\) eventually gives \(F_N(z)<0\), so \(\tau_N\to2\).

Modulo two, \(z^{N+1}+1\) is squarefree.
For odd \(s\) the reductions of cyclotomic factors of \(z^s-1\) are disjoint and the primitive factor has roots of exact order \(s\).
For \(v\ge1\) the reduction for order \(2^vs\) is its \(2^{v-1}\)-st power by substitution into \(\Phi_{2s}\).
Thus a torsion zero has \(v\le1,\ s\mid N+1\).
For odd order the value is \(2(\zeta-\zeta^{-1})\), leaving only \(\zeta=1\).
For order \(2s\) the quotient \((N+1)/s\) is odd, giving \(2(\zeta+\zeta^{-1}-1)\), which requires order six, excluded by \(3\nmid N+1\).
This exhausts the cyclotomic factors.
Every monic integral factor has unit constant term, forcing the exterior and interior roots into the same irreducible factor.
A remaining factor of \(P^{(N)}\) would be cyclotomic by Kronecker, also seen by iterating root squaring inside a finite binomial coefficient box.
Thus \(P^{(N)}\) itself is the monic Salem minimum of degree \(N\), including at six.
The full-power argument applies to it.

For fixed \(e\), \(e\log\tau_N\to e\log2>0\), so both errors in (1) tend to zero.
The limiting denominator \(L(e\log2)\) is positive, and the two strict monotonicities put the limiting ratio strictly between two and four.
Thus for all sufficiently large multiples of six the strict height comparisons hold at that fixed \(e\), in particular refuting a universal lower ratio of four at \(e=1\).
The branch pair changes from \(P_{2e},P_{4e}\) to \(P_{4e},P_{8e}\).
Quadraticity gives \(4h_e\) at \(2Z_e\) on the original Jacobian and imposes no such equality at \(Z_{2e}\).

As an explicit check independent of the unspecified \(d_0\), take \(N=600,\ e=1\).
Then \(F_N(15/8)=11/4-(15/8)^N/8<0\) since \((15/8)^6>22\).
Thus \(\tau_N^2>7/2\), and the segment alone has length \(\tau_N^4-\tau_N^2>35/4>8\).
Consequently \(L(t)>\log2\).
The midpoint and trapezoid bounds for the strictly convex function \(1/x\) on \([1,2]\) give \(2/3<\log2<3/4\).
Using \(64d<2^{16},\,2d<2^{11},\,t<1\) gives
\[
 E_{600}(t)<(12+231+348+1)/1200<1/2 .
\]
It follows unconditionally that
\[
 \lim_{\substack{m\to\infty\\m\in\mathcal I}}\frac{\log|\Delta_m|}{m^2}
 -\sum_p(\log p)\lim_{\substack{m\to\infty\\m\in\mathcal I}}
                   \frac{v_p(\Delta_m)}{m^2}
 = h_1 > 1/6 .
\]
This numerical specialization tests the already complete infinite-family argument.
It uses neither shrinking Salem measures nor the separate genus-one test.

### Source completeness and scope of reliance

I checked [Dobrowolski, 1979, Theorem 1, pp. 391–392](../../literature/pdf/Dob79--published.pdf#page=1), including the first sentence on p. 392, against [Smyth, p. 326 (11)](../../literature/pdf/Smy08.pdf#page=5).
The numerical input is the multiplicative measure bound, independent of the survey's faulty resultant explanation.
For torsion removal I used the recorded cyclotomic and Kronecker statements bound below.
For the analytic identities I checked the local proofs and compared [R1530](Yin_R_G1530_v1.md#finding) for the Dim19, Saf10, SS25 and FMT24 locators in C0855 v7 and the interval normalization.
The v7 proof text before the assessment reproduces the R1530 hash upon restoring the former statement heading.
Its degree restriction is unnecessary for the two-interval and Poisson calculations, as checked above.

I inspected [Milne, pp. 16, 21, 24 and 27–28](../../literature/pdf/Mil86--jacobians.pdf#page=16) on the effective locus, polarization and pointed smooth families, [BLR90, §1.4 Proposition 2](../../literature/pdf/BLR90--scan.pdf#page=26) for the smooth proper model over the good discrete valuation ring, and [de Jong and Müller, §§3–4, pp. 4–6](../../literature/pdf/dJM14--arxiv-v1.pdf#page=4) for the intersection, normalization and approximation statements.
I checked the [affine Čech comparison](https://stacks.math.columbia.edu/tag/01XD) on the two charts with affine intersection and [Riemann–Roch and duality](https://stacks.math.columbia.edu/tag/0B5B) on smooth proper curves.
[Silverman, Theorem 5.4(a)–(b)](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf#page=25) applies over \(\mathbb Q\) with the symmetric ample divisor.
[Theorem 7.1(a)–(d)](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf#page=38) supplies continuity, addition and the principal term after local rescaling and adjustment by a constant.
The global sum uses the common duplication normalization in dJM14.

I compared [R1525](Yin_R_G1525_v1.md#finding) on the complex minimum and extension theorem, [R1528](Yin_R_G1528_v1.md#finding) on the individual and total limits and [R1502](Yin_R_G1502_v1.md#finding) on the integral family.
The first 13,130 bytes of v11 match R1528's reviewed hash.
Its [selected decision](../../claims/Yin_C_G0858_v11.md#decision-prime-limits) excludes an independent existence claim.
The [earlier strictness test](Yin_R_G1528_v1.md#strictness) concerns degree two and serves only as a comparison.
The v12 argument supplies its own witnesses in the required class.
C0855 v8 had no selected assessment at my initial inspection.
I verified the needed scope directly, without presupposing its adoption or extending this review to all exterior configurations.

I accept the established external results at statement and applicability depth and found no outstanding source requirement affecting this proof.
I did not audit the original external proofs in full, certify priority or development history, or perform proof-assistant verification.
The bounds compare limits after fixing each input, with no uniform convergence rate in the determinant index.
They imply no uniform gap for \(\mu\) and give no unrestricted Lehmer conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0858_v12.md#statement) | Entire fixed statement, definitions, (1)–(3), both power ranges, nontorsion and unconditional discrepancy. |
| [Finding](#finding) | [Finite-degree error](../../claims/Yin_C_G0858_v12.md#comparison) | Powers, fixed limits, one-ray cut, signs and all constants of (1). |
| [Finding](#finding) | [Minimum](../../claims/Yin_C_G0858_v12.md#minimum) | Both potential arguments, normalization, integrability, signed difference and attainment in (4). |
| [Finding](#finding) | [Variation](../../claims/Yin_C_G0858_v12.md#variation) | Both derivatives, (5), extrema tests, diagonal, continuity and strict monotonicities. |
| [Finding](#finding) | [Uniform comparisons](../../claims/Yin_C_G0858_v12.md#uniform) | Endpoints, (6)–(7), uniform transfer, all quantifiers of (2)–(3) and complex counterparts. |
| [Finding](#finding) | [Integer inputs](../../claims/Yin_C_G0858_v12.md#example) | Entire family, fixed-power limits, strictness, violation of the proposed lower bound, change of model and remaining scope. |
| [Finding](#finding) | [Fixed-input rates](../../claims/Yin_C_G0858_v11.md#statement) | Full-degree Salem input, nonzero indices, individual limits and (2) through the discriminant estimate. |
| [Finding](#finding) | [Translation](../../claims/Yin_C_G0858_v11.md#bundles) | Pointed universal family, ranks, recursive transport and common kernel. |
| [Finding](#finding) | [Charts](../../claims/Yin_C_G0858_v11.md#charts) | Compact frames, generator signs and periodic increments. |
| [Finding](#finding) | [Volume](../../claims/Yin_C_G0858_v11.md#volume) | Valuation recurrence through zero minors and quadratic coefficient. |
| [Finding](#finding) | [Local theta](../../claims/Yin_C_G0858_v11.md#theta) | Multiplicity, bounded residual function, jets and linear error. |
| [Finding](#finding) | [Rates and sum](../../claims/Yin_C_G0858_v11.md#bounds) | Fixed places, good part, full limit, minimum and fixed-prime sum bound only. |
| [Finding](#finding) | [Height](../../claims/Yin_C_G0858_v9.md#statement) | Single-divisor height and good-part limit on the same indices. |
| [Finding](#finding) | [Theta translate](../../claims/Yin_C_G0858_v9.md#translate) | Divisors, symmetry, ampleness and exclusion of zero. |
| [Finding](#finding) | [Family](../../claims/Yin_C_G0858_v9.md#family) | Both large restrictions, base change and absence of vertical components. |
| [Finding](#finding) | [Multiplicity](../../claims/Yin_C_G0858_v9.md#simple) | Moving-point test for both auxiliary thickenings. |
| [Finding](#finding) | [Intersection](../../claims/Yin_C_G0858_v9.md#local) | Good bases, normalization and Smith depths. |
| [Finding](#finding) | [Omitted places](../../claims/Yin_C_G0858_v9.md#limit) | Quadraticity, fixed-place decay, torsion alternative and good sum. |
| [Finding](#finding) | [Complex limit superior](../../claims/Yin_C_G0858_v10.md#statement) | Germ, coordinate, shift and minimum in (1). |
| [Finding](#finding) | [Harmonic function](../../claims/Yin_C_G0858_v10.md#harmonic) | Periods, pole signs and admissibility. |
| [Finding](#finding) | [Capacity](../../claims/Yin_C_G0858_v10.md#capacity) | Riesz mass, normalization and log capacity of the nodal cut. |
| [Finding](#finding) | [Exterior vector](../../claims/Yin_C_G0858_v10.md#spaces) | Fixed excess, complementary minor and both contractions at all places. |
| [Finding](#finding) | [Norms](../../claims/Yin_C_G0858_v10.md#norms) | Uniform kernel comparison and evaluation lower bounds. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0858_v10.md#growth) | Contraction, exponent and two-sheet jet factors. |
| [Finding](#finding) | [Returns](../../claims/Yin_C_G0858_v10.md#return) | Phase return, nonvanishing jet limit and contour minimality. |
| [Finding](#finding) | [Square window](../../claims/Yin_C_G0858_v8.md#statement) | Powered data, integrality, nonrationality, infinite index set and good primes. |
| [Finding](#finding) | [Curve](../../claims/Yin_C_G0858_v8.md#model) | Direct images, divisors, genus and good reduction. |
| [Finding](#finding) | [Jets](../../claims/Yin_C_G0858_v8.md#jets) | Characteristic zero and all good depths only. |
| [Finding](#finding) | [Lifts](../../claims/Yin_C_G0858_v8.md#lifting) | Shift, kernel criterion and Smith comparison. |
| [Finding](#finding) | [Dyadic extraction](../../claims/Yin_C_G0858_v4.md#root-test) | Constant-one root at order two. |
| [Finding](#finding) | [Levels](../../claims/Yin_C_G0858_v4.md#construction) | First two dyadic levels of each input and congruence modulo four. |
| [Finding](#finding) | [Ranks](../../claims/Yin_C_G0858_v4.md#hankel) | Fixed-prime shifted rank and lower limit. |
| [Finding](#finding) | [Shift modules](../../claims/Yin_C_G0858_v4.md#rank-proof) | Leading blocks, attained ranks and first infinite rank for the needed subsequence. |
| [Finding](#finding) | [Discriminant bound](../../claims/Yin_C_G0858_v5.md#scalar) | Fixed-prime square liminf and ordinary Vandermonde bound. |
| [Finding](#finding) | [Gauss valuations](../../claims/Yin_C_G0858_v5.md#local) | All simple unit roots, residues of magnitude one, disjoint disks and simplex estimate. |
| [Finding](#finding) | [Finite defect](../../claims/Yin_C_G0858_v5.md#finite) | Reversal, degree, precision and primitive relation bound. |
| [Finding](#finding) | [Smith sum](../../claims/Yin_C_G0858_v5.md#smith) | Rectangular estimate and transfer to the square subsequence only. |
| [Finding](#finding) | [Taylor data](../../claims/Yin_C_G0858_v6.md#joint) | Two singleton supports and the first \(2m\) rows at size \(m\). |
| [Finding](#finding) | [Contour](../../claims/Yin_C_G0858_v6.md#contour) | Two Vandermonde factors, scaling and passage to the compact cut. |
| [Finding](#finding) | [Disk bound](../../claims/Yin_C_G0855_v8.md#statement) | (1)–(3) for the actual simple unit product and two positive exterior points. |
| [Finding](#finding) | [Circle](../../claims/Yin_C_G0855_v8.md#disk) | Equilibrium tests, open disk, moment and sweep in (4)–(6). |
| [Finding](#finding) | [Trial measure](../../claims/Yin_C_G0855_v8.md#trial) | Signed trial, all-root estimate, compact limit, parity and constants. |
| [Finding](#finding) | [Radial comparison](../../claims/Yin_C_G0855_v8.md#radial) | Required radii, Poisson bound, Green energy, bilinear use and one-ray equality. |
| [Finding](#finding) | [Real intervals](../../claims/Yin_C_G0855_v8.md#real) | Joukowski equality and positive length bound for every positive parameter. |
| [Finding](#finding) | [Power specialization](../../claims/Yin_C_G0855_v8.md#powers) | Reversal, measure and exterior logarithms of the actual powers. |
| [Finding](#finding) | [Modulus](../../claims/Yin_C_G0855_v7.md#statement) | Elliptic definitions and expansion (4) only. |
| [Finding](#finding) | [Energy sign](../../claims/Yin_C_G0855_v7.md#energy) | Equilibrium, Gaussian sign, absolute integrability and signed trial. |
| [Finding](#finding) | [Gap mean](../../claims/Yin_C_G0855_v7.md#intervals) | Branch, density, common potential and endpoint regularity. |
| [Finding](#finding) | [Green potential](../../claims/Yin_C_G0855_v7.md#disk) | (8)–(11) including the pointwise exterior potential and normalization for all positive parameters. |
| [Finding](#finding) | [Degree](../../claims/Yin_C_G0855_v7.md#compact) | (15) at the original degree for each fixed exponent in the error comparison. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_G0855_v7.md#expansion) | Divided differences, both weights, coefficients, modulus and remainder. |
| [Finding](#finding) | [Classical sources](../../claims/Yin_C_G0855_v7.md#sources) | Source identifications for the locally derived potential formulas. |
| [Finding](#finding) | [Capacity convention](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | Transfinite diameter and Green constant only. |
| [Finding](#finding) | [Arcsine law](../../claims/Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces) | Interval potential, Vandermonde expectation and DC4. |
| [Finding](#finding) | [Nearest separations](../../claims/Yin_C_G0855_v4.md#a-discriminant-bound-for-all-nearest-separations) | DC5 for the simple monic integer product. |
| [Finding](#finding) | [Path measures](../../claims/Yin_C_G0855_v4.md#local-measures-on-an-actual-cut) | DC6–DC8 with cap one and cross displacement. |
| [Finding](#finding) | [Filling](../../claims/Yin_C_G0855_v5.md#argument) | Exterior loop, joining and capacity on polygonal fillings only. |
| [Finding](#finding) | [Compact passage](../../claims/Yin_C_G0855_v6.md#argument) | Closed squares, exterior domains and decreasing capacities. |
| [Finding](#finding) | [Degree input](../../claims/Yin_C_G0147_v5.md#reuse-and-source-scope) | Effective multiplicative bound on the original degree. |
| [Finding](#finding) | [Riesz normalization](../../claims/Yin_C_G0345_v904.md#area) | CE11 potential and mass convention only. |
| [Finding](#finding) | [Integer family](../../claims/Yin_C_G0917_v19.md#controls) | Definition of the integer examples and their Salem assertion only. |
| [Finding](#finding) | [Salem proof](../../claims/Yin_C_G0917_v19.md#salem) | Phase, circle roots, torsion removal, irreducibility, degree and measure limit before the Fourier estimates. |
| [Finding](#finding) | [Order reduction](../../claims/Yin_C_G0147_v25.md#torsion) | Odd orders and powers of two in cyclotomic reduction only. |
| [Finding](#finding) | [Total measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm and root product including circle roots. |
| [Finding](#finding) | [Salem convention](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Unique expanding conjugate and reciprocal pair. |
| [Finding](#finding) | [Degree source](../literature/Smy08/Yin_U001.md#smy08-u001) | Formula (11) excluding the resultant explanation. |
| [Finding](#finding) | [Cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | Integral factorization and primitive minimal polynomial. |
| [Finding](#finding) | [Kronecker](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Monic integer factors with nonzero constant and all roots on the circle. |
| [Finding](#finding) | [Duality](../literature/The26b/Yin_U006.md#the26b-u006) | Smooth proper curves and dimensions for both high twists. |
| [Finding](#finding) | [Jacobian](../literature/Mil86/Yin_U001.md#jacobian) | Pointed family over the field and the good bases. |
| [Finding](#finding) | [Polarization](../literature/Mil86/Yin_U001.md#polarization) | Irreducible ample effective translate. |
| [Finding](#finding) | [Good model](../literature/BLR90/Yin_U001.md#good) | Smooth proper extension at good primes. |
| [Finding](#finding) | [Height sum](../literature/dJM14/Yin_U001.md#normalization) | Local equation, origin constant, place weights and one theta divisor. |
| [Finding](#finding) | [Fixed places](../literature/dJM14/Yin_U001.md#approximation) | Theorem 4.1 on off-divisor multiples for each fixed place. |
| [Finding](#finding) | [Complex review](Yin_R_G1525_v1.md#finding) | Comparison and source evidence for the complex minimum and extension step. |
| [Finding](#finding) | [Rate review](Yin_R_G1528_v1.md#finding) | Fixed-input rate and height interfaces and precise existence limitation. |
| [Finding](#finding) | [Earlier example](Yin_R_G1528_v1.md#strictness) | Comparison of scope only, no reliance on the genus-one argument. |
| [Finding](#finding) | [Capacity review](Yin_R_G1530_v1.md#finding) | Energy, two-interval and source checks at their unchanged scope. |
| [Finding](#finding) | [Family review](Yin_R_G1502_v1.md#finding) | Comparison of the integer Salem and torsion checks only. |
