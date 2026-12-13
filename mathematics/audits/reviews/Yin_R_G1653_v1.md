---
author: Yin
---

# Independent whole-proof review of the Mahler cost of exact Taylor agreement in C0858 v25

## Finding

**I recommend a proved assessment of [C0858 v25](../../claims/Yin_C_G0858_v25.md#statement) at its stated scope.**
I found no blocking mathematical gap, erroneous constant or unresolved necessary source premise.
The three matches in (2) are additive along the specified hypothetical sequences, including when the cut costs vary or tend to zero.
The upper estimate (A) has its own wider analytic scope.
I read the last sentence as a reference to the missing construction for a proof by contradiction, as explained below.
This finding makes no adoption or Task decision.

I completed this review at 2026-12-13T05:58 UTC as an independent Codex reviewer for Yin, the human record author.
I took no part in development or repair and received the fixed input, digest and requested scope without proposer discussion, defense or earlier verdict on this candidate.
I examined the entire working file, lines 1–398, SHA-256 `0FEE60E886469ED41FC5F88FB1C7A0792A7EB3ABF6B6236C8A40C3722E13E35B`.
I formed my findings from the statement, proofs and required mathematical premises before consulting the earlier dependency findings.
This is a mathematical review without proof-assistant verification.
It covers neither subsequent versions nor the completion of [G0001](../../tasks/Yin_T_G0001_v1.md#contract) or its [common contract](../../tasks/Yin_T_G0002_v1.md#contract).

### Germ, degree convention and winding condition

For a constant-one polynomial the center term in Jensen's formula is zero.
An interior zero \(1/\gamma\) contributes \(\log|\gamma|\), including multiplicity, and boundary zeros have integrable logarithms.
The factor \(\phi_{1/\gamma}\) equals \((1-\gamma z)/(|\gamma|(1-z/\bar\gamma))\).
Thus the reflected factors have no open-disk zeros, the real constants of the two germs are positive and reciprocal, and the stated boundary logarithm holds almost everywhere.
This calculation extends the reflection in C917 v86 directly to complex coefficients and to the unreduced lists.
Opposite coincident factors cancel as germs, while all occurrences still count in \(M\) and \(V\).

Under \(z=1/x\) the numerator point is \(\gamma\) and the denominator point \(1/\bar\gamma\) has the index of the whole disk.
If \(s\) denotes the signed sum in (1), continuation around the loop multiplies the germ by \(\exp(2\pi i s/b)\).
This proves necessity and sufficiency, since paths can be displaced from infinity in a neighborhood with a regular nonzero germ.
The condition applies to the product even when separate powers have monodromy.
The disk of radius \(e^M\) is admissible and \(0\le\mathcal L_b(E)\le M\).

### Finite derivative and periods, lines 89–160

The congruence gives \(Z=1+O(z^N)\), hence \(zZ'/Z=O(z^N)\).
Its logarithmic derivative terms have only simple poles before summation.
One Blaschke factor at each distinct interior zero removes all poles there, even for higher orders or cancellation.
It leaves the absolute linear bound \(r/(1-r)\) per unit weight, with total absolute weights bounded by \(V+W\).
Extra occurrences in \(D\) only decrease the disk bound.
At \(r=e^{-1/N}\) one has \(r^{-N}=e\) and \(1-r\ge1/(2N)\).
The maximum principle for \(z^{-N}DR\) gives exactly (3), also when \(q=0\) or the differential vanishes identically.

The rational function \(f\) has a zero at zero, no zero or pole on the circle and degree at most \(n=N-1+q\).
A regular modulus in the prescribed open range exists because there are only finitely many critical values.
The portion of the closed sublevel in the disk satisfies \(|z|\le e^{-T/(N-1)}<e^{-1/N}\) since \(T_0>1\), and avoids every pole.
Its level in the disk is a compact regular real analytic one-manifold, hence a finite union of disjoint closed curves.
Clearing denominators gives degree at most \(2n\) in real coordinates.
Only finitely many lines in either direction can be factors, so their exceptional projection coordinates have measure zero.
Each projection has only finitely many critical points on a component by analyticity and the impossibility of a closed regular component in a line.
Every other horizontal or vertical line meets the level in at most \(2n\) points.
Integrating the two intersection counts bounds the sum of the coordinate variations, hence the length, by \(2n(2+2)=8n\).

On the level, \(|z|^{N-1}/|D|=e^{-T}\).
For each oriented boundary component the normalized absolute period is at most
\[
 \frac{8n\,2eN(V+W)e^{-T}}{2\pi}
 \le \frac{8}{100\pi b}\frac{n}{n+2}\frac{V+W}{1+V+W}<\frac1b .
\]
It lies in \(b^{-1}\mathbb Z\) by integrating the individual linear logarithmic derivatives, so it is zero.
There is no pole in \(\overline\Omega\), including at zero.
Each bounded hole has zero total residue by its own boundary and any interior loop has constant index on each such hole and index zero on the unbounded component.
This proves vanishing for arbitrary loops, without assuming simple connectivity.
Subtracting the integer periods from \(B/A\) gives integral periods for \(G'/G\).
In reciprocal coordinates \(-\log|f(1/x)|\) is the left side in (4), tending to \(+\infty\) at infinity.
Every listed point belongs to the compact sublevel cut, including removable divisor coincidences.
The complementary component at infinity maps to \(\Omega\), so the periods just proved give precisely (1).

### Equilibrium and the charge in (5)

For any compact superset of the disk, use the sign \(U^\omega(y)=\int\log(1/|y-x|)\,d\omega(x)\).
The global inequality is \(U^\omega\le-l(K)\).
In C855 v7 the minimum energy is \(-l(K)\) by the Vandermonde expectation and capped empirical energies.
First variation and restriction give equality almost everywhere for the equilibrium measure.
Lower semicontinuity on its support and the exterior maximum principle then give the upper bound.
At a support point the nearest-point comparison costs at most \(\log 2\) times the mass in a shrinking neighborhood plus a term tending to zero away from it.
This justifies the bound even at irregular points.

By the area tests and super-mean inequality of v8 the potential is constant on the open disk.
Taking circular means there excludes interior mass and evaluating at zero gives \(\int\log|x|\,d\sigma_K=l(K)\).
The negative moments of the circle part plus the swept exterior part vanish, so their sum is \(\nu\).
For a point \(x\) outside the disk the sweep to the Poisson probability at \(1/\bar x\) gives the potential difference \(\mathcal G(y,x)-\log|x|\) at an exterior \(y\).
Consequently
\[
 U^\omega(y)=-\log|y|+\mathcal G\sigma_K(y)-l(K),\qquad
 \mathcal G\sigma_K(y)\le\log|y|.
\]
The sweep is dominated by \(\nu\) and the log moment is finite.
The global bound ensures finite evaluations at the labels, where absence of atoms alone would not suffice.
Integrating (4) on the exterior pays \(T\sigma_K(K)\le T\) and at most \(\sum_i\log|\beta_i|\le M+S\).
This gives (5) for complex approximants of arbitrary degrees with the stated degree dependence in \(T_0\).
Each distinct point can be charged once, or occurrences can be counted up to the actual multiplicities.

For contact with the constant-one germ \((A/B)^{1/k}\), the total absolute model weight is \(W/k\) and the period lattice has spacing \(1/\operatorname{lcm}(b,k)\).
These replace \(W\) and \(1/b\) in the derivative estimate and threshold calculation where applicable.
Zero total period forces \(b\mid k s\) for the signed integer \(s\) in (1), equivalently \(b/\gcd(b,k)\mid s\).
The location charge for the model zeros remains unscaled.
For modulus one a finite set of added points is free because finite-energy probabilities give them zero mass.

### The determinant upper bound, lines 189–264

For a fixed finite signed list converging strictly outside the disk, a finite net as specified leaves a positive interior margin around the whole limiting competitor.
Avoiding tangencies and the finitely many triple circumradii gives piecewise smooth boundary curves.
For decreasing closed neighborhoods, each fixed-order Vandermonde maximum decreases to the maximum on the intersection by compactness of maximizing tuples.
Taking the infimum over orders as in C855 v6 proves the required capacity limit, with no regularity assumption on the competitor.

The short segments to the moving labels lie in this margin.
Thus indices transfer to the limiting labels on every exterior loop and zero signed winding gives continuation for every moving order \(b\).
After inversion the boundary of the component containing zero is a fixed compact subset of \(0<|z|<1\).
The factors and their reciprocals stay bounded there, so branch phases do not affect the uniform modulus bound.
Local continuation across arcs and corners follows from the absence of zeros and poles there and the single interior side at a corner.

The reversed entry is the coefficient of order \(N-1-i-j\), with negative orders zero.
Integrating on the full oriented boundary gives that coefficient, since after excising a small circle at zero one can subdivide the remaining domain and cancel the paired interior edges.
The determinant expansion permutes a finite product of complex contour integrals with bounded integrands at each fixed \(N\).
The sign of the first alternant cancels the permutation sign of the other, giving precisely the factor \(1/k!\).
There is no conjugation in this integral.

The monomial Gram determinant includes the squared selected alternant at any truncation through at least degree \(N-1\).
Passing entrywise to the geometric kernel and applying the Cauchy determinant gives the product in v25, with repeated nodes covered by continuity.
The product of the two absolute alternants is bounded by one such determinant.
Each pair then contributes \(-2\mathcal G(x_i,x_j)\) and each \(z_i^{-N}\) contributes \(N\log|x_i|\).
Contour lengths, diagonal denominators and the modulus bound cost \(O_\Gamma(k)\) from above.
The empty minor gives one and zero minors can be discarded.

The normalization \(\tau_N=(2/N)\sum_i\delta_{x_i}\) gives the coefficient \(2\) of the log moment in (B) scaled by \(4/N^2\).
The off-diagonal term counts both orders and the capped diagonal to add back is \(4kP_0/N^2\le4P_0/N\).
For a sequence approaching the supremum take a weakly convergent subsequence on the fixed inverse contour, with masses at most two.
For fixed \(P_0\) the capped kernel is continuous there, including the diagonal.
Product integrals converge, for example by uniformly approximating the kernel by sums of products of continuous functions using fine partitions of unity.
Only after this limit does monotone convergence remove the cap.
An infinite limiting Green energy gives upper bound \(-\infty\).

C855 v9 (5) permits arbitrary finite positive mass.
For finite Green energy and support separated from the disk, the signed trial \(\nu+\tau-\beta\tau\) has mass one, positive part on the compact set and ordinary energy \(I_{\mathcal G}(\tau)-2\int\log|x|\,d\tau\).
The zero-mass energy sign and the global equilibrium inequality bound its negative energy by \(l(K')\).
Cutoff and monotone convergence extend the bound to contact, with equality at the equilibrium exterior restriction by the sweep calculation.
This checks both the bound for (B) and the equality needed below.
There is no extra probability constraint on the empirical measures.

The Gram expansion gives \(J_N^2\) as the sum of absolute squares, with \(\sum_k\binom Nk^2=\binom{2N}N\le4^N\) summands.
Reversal permutes minors up to sign.
Taking half the logarithm adds at most \(N\log 2\) to the maximal log modulus.
After shrinking the neighborhood and taking the infimum over competitors, the limsup of \(4\log J_N(w)/N^2\) is at most \(\mathcal L_\infty(E_*)\).

### Moving and omitted labels, lines 269–302

For \(r<b\), a simple polygon has each difference of indices in \(\{0,\pm1\}\).
The total has modulus at most \(r\), so divisibility gives zero.
Compactness of the path in the open complement permits polygonal approximation and perturbation into general position there, preserving all indices.
Splitting at crossings adds the simple-loop indices.
Only these simple pieces need the bound by \(r\).

For compact supersets of the disk, splitting a trial measure on their union and discarding the subtracted nonnegative cross energy proves log-capacity subadditivity.
Adding the joining segments transfers admissibility in either direction, since the new unbounded component lies in the old one.
Each added segment with the disk has log capacity tending to zero by shrinking neighborhoods of the limiting point and the zero cost of an isolated point.
This proves convergence of the infima even at collisions of opposite signs.
For the empty list the cost is zero and \(J_N=2^{N/2}\).

Adjoining each discarded radial segment in either comparison makes its individual index difference zero.
The Joukowski image of the unit circle together with the attached slit, after rotation to the positive ray, has interval length \(4\cosh^2(u_i/2)\).
Thus the cut costs differ by at most \(\sum_{u_i<\eta}u_i^2/4\le M\eta/4\), using \(\tanh t\le t\).
On graphs the multiplier is block diagonal, with the identity contributing no positive log singular values.
Taking the maximum of the log exterior norms for the multiplier and separately for its inverse bounds the changes in the two directions.
Inversion only reverses the signs, so the same product estimate applies.

I checked the constant in C858 v23 (6d) at exactly the needed single depths \(0<h<\eta<1\).
Rotation is diagonal unitary conjugation.
For the comparison \(v=\phi_{e^{-h}}^{1/2}\), the one-branch disk coordinate of v22 gives \(C_2=\log\cosh(h/2)\).
The order-two row upper bound gives \(D_N(1/v)\le N(N-1)C_2/2+Nh/2\) in v23 notation.
Here the row weight at the pole over the branch contributes \(h/2\) and the fiber sum gives the factor \(\sqrt2\) per row, removed in \(D_N\).
For either sign the positive jump matrix is bounded above by \(K_{1/v}\) because the slit modulus of \(\phi_{e^{-h}}\) is at most one and \(1/b\le1/2\).
With \(R=Nh\) the clipped eigenvalue sum is at most \(10R\).
For \(R<1\) the trace is at most \(2\sinh R\le3R\).
Otherwise projection onto the first \(\lceil8R\rceil\) powers of the coordinate index costs at most \(9R\) dimensions and leaves trace at most \(3R e^R(e/8)^{16R}\le R\), or the whole space already fits.
The boundary compression is a contraction, so the singular values differ from the jump eigenvalues by at most one.
The clipped sum controls the log-positive comparison by \(10R\), and using both reciprocal sections controls the centered graph comparison by \(20R\).
This gives even \(31R\) for the upper singular-sum loss, within \(41R\).
No lower estimate for just one character is inferred from a volume using more than two blocks.

Products therefore cost at most \(N(N-1)M\eta/16+41NM\) in either direction.
With \(M\le B_*\) the total upper excess over the retained problem on the scale of (A) is at most \(B_*\eta/2+164B_*/N\).
For fixed \(\eta\) the retained count is at most \(B_*/\eta\) and the retained points lie in a compact exterior annulus.
On a subsequence testing the upper limit one can fix the count and signs and obtain individual convergence before sending \(\eta\) to zero.
This proves (A) with no contour uniformity in a growing number of labels.

### Arithmetic and varying lengths, lines 307–353

A rational algebraic unit is torsion, so \(d\ge2\).
Voutier's bound on \(d\) times absolute logarithmic height gives \(\mu>2/\log^3(3d)\).
Hence \(d\to\infty\), and the first dyadic crossing gives \(u\le b\mu<2u\) eventually, \(b\to\infty\), \(b<u\log^3(3d)\) and \(N\sim cd/b\to\infty\).
In particular \(\log d=O_c(\log N)\).
Symmetry and the unit norm give integral full powers with leading coefficients of modulus one.
Degree preservation at both indicated powers gives simple irreducible lists of degree \(d\), free of torsion and disjoint since their total measures are \(2b\mu,b\mu\).
Thus \(M=3b\mu<6u\) and \(V=2d/b\le2N/c\).

For \(b=2^s\), the reversed characteristic polynomials of the companion matrix powered to \(2b,b\) agree modulo \(2^{s+1}\).
This is the full-list congruence in C917 v25 (16) used through v41, also seen by iterating the integral squaring map on coefficients, which raises each positive congruence depth by one.
Constant-one division preserves this congruence to one in either orientation.
Writing the ratio as \(1+2^{s+1}U\), the multiplier of \(U^k\) in the binomial expansion has valuation \(k-v_2(k!)\ge1\) for \(k\ge1\).
At odd primes coefficient recursion divides by a unit.
Thus \(G\) itself has integral coefficients to all orders.

For C147 v45 (2) use each powered polynomial separately with the leading sign normalized.
A root \(1/\gamma\) gives the reflected parameter \(\gamma\) for \(|\gamma|\le1\) and \(1/\bar\gamma\) otherwise.
This needs no reciprocal symmetry.
The ordered distances give the absolute discriminant, at least one, and each normalization denominator occurs \(2(d-1)\) times.
At \(r=e^{-2/d}\), the diagonal contributes \(d\log(1/(1-r))=O(d\log(2d))\), the measure term is \(O(d)\) and \(-d(d-1)\log r/2=d-1\).
With reflected sums \(S_j\), smoothing at \(\sqrt r\) gives centered squared \(L^2\) norm \(\tfrac12\sum_{j\ge1}r^j|S_j|^2/j^2\).
The factor inequality \(|1-\sqrt r\,x|^2\ge\sqrt r\,|1-x|^2\) for \(|x|\le1\) gives lower error \(-1/2\) after summation.
Equality of means then gives absolute integral at most one for each smoothing error.
Including both bounded means proves \(\delta/N=O_c(\sqrt{\log(2d)/d})=o(1)\).

For the reflected quotient \(\log|O|\) is the Poisson extension of the boundary logarithm, including unit-circle factors by the same radial inequality and integrable domination.
The multiplier whose log modulus is the negative Poisson extension of the positive part is contractive, as is its product with \(O\).
At length \(j\) its triangular determinant has log modulus \(-j\int(\log|O|)_+\,d\nu\).
Applying this also to \(1/O\) gives both singular-sum bounds and hence \(|\log J_j(G)-\log J_j(w)|\le j\delta\).
Only the graph identity and smoothing calculation from C858 v24 are used here.
They need no Salem signature, even length or projection hypothesis.

The coefficient objective is coercive on the normalized affine space.
For its minimizing pair the two constant terms are one, and Jensen's inequality for the log integral and coefficient orthogonality give \(S\le2\log\rho_j(G)\).
At length \(2\le j\le2N\) one has \(W\le2j-2\), \(q\le2d+2j\) and \(T+M=O_c(\log(2N))\) uniformly.
Equation (5) gives \(2\log\rho_j\ge(j-1)L_b-O_c(\log(2N))\), also valid at \(j=1\) where \(\rho_1=\sqrt2\).

In reverse column order the residual problem at shift \(n-j\) in the stack of \(I,T_n(G)\) is exactly the length-\(j\) minimum after deleting this common shift.
Thus \(\log J_n=\sum_{j\le n}\log\rho_j\) for the actual germ, and truncation gives monotonicity of the minima.
The sum from below is \(n(n-1)L_b/4-O_c(n\log(2N))\).
For every sequence \(n\asymp N,\ n\le2N\), (A) applies with length \(n\) and the very same \(b,E\), and \(n\delta=o(N^2)\).
This gives \(n^2 L_b/4+o(N^2)\) for \(\log J_n(G)\).

At fixed \(\varepsilon\) both averaging intervals have length \(\varepsilon N+O(1)\).
The earlier and later averages bound \(\log\rho_N\) from below and above, respectively.
Dividing by \(N\) gives \((2\mp\varepsilon)L_b/4+o(1)\) in that order.
Within each difference the coefficient \(L_b\) is unchanged.
Boundedness of \(L_b\) suffices to send \(\varepsilon\) down to zero after taking the sequence limits of the errors.
This proves the two analytic matches at varying degrees without differentiating an uncontrolled error.

### Integral approximation and the two regimes, lines 354–398

Real parts preserve feasibility and cannot increase the two norms.
At step \(j\) the new coefficient of the common multiplier enters the denominator with coefficient one, so rounding the existing real value to a nearest integer chooses \(|d_j|\le1/2\) without disturbing earlier choices.
Truncation commutes with the product modulo \(z^N\), hence \(A=[GB]_{<N}\) is integral as well.
Truncated simultaneous shifts are contractions on the pair, giving norm factor \(1+(N-1)/2\) and the stated additive \(2\log((N+1)/2)\) in the cost.
The pair with \(B=1\) and \(A=[G]_{<N}\) shows feasibility.
At bounded cost only finitely many integral pairs are possible since \(|[z^i]P|\le\binom{D}{i}e^{m(P)}\) for a constant-one polynomial \(P\) of degree \(D\).
For complex coefficients in a bounded total degree budget, padding the bounded linear bases by zeros and taking subsequences gives compactness at bounded cost and continuity of that cost.
The constructed pair fits any budget at least \(2N\), and for any fixed upper multiple of \(N\) the same lower estimate loses only \(O(\log(2N))\) with constants depending on the budget and \(c\).
This gives the first match in (2) and the stated budget extension.

Since all depths are at most \(H\), the radial upper bound is \(MH/4\).
On \(H\ge\eta>0\), for each nonexceptional \(H/2<t<H\) there is at least one label beyond \(e^t\) and all such labels are positive.
Their count is at most \(2M/H<b\) eventually on this subsequence.
The signed sum on a positively oriented free circle would be minus that count.
Filling bounded complementary domains preserves capacity by moving each Vandermonde coordinate to the boundary by maximum modulus, valid for arbitrary compact sets.
Thus the filling meets every indicated circle, including the missing radii by closedness.

Selecting a point at each radius by least angle is Borel by compactness.
Transport from the detached real interval preserves the log moment and increases pairwise distances weakly, so the formula for \(\mathcal G\) at fixed radii makes the Green energy no larger.
The variational formula therefore gives the lower comparison without a parity assumption on this list.
The Joukowski image of the circle and the detached real interval has length \(4+2(\cosh H-\cosh(H/2))\).
The real length bound of C855 v8 yields \(L(H,H/2)\ge\log(1+(\cosh H-\cosh(H/2))/2)\ge3H^2/32\) by integrating \(\sinh t\ge t\) and using \(\log(1+y)\ge y/2\) for \(0\le y\le1\).
Here \(H<4u<1\) eventually.
This proves both directions of (6), without assuming a dichotomy for oscillating sequences.

For a Salem minimum the unique exterior conjugate has a singleton fiber at every power, hence transitivity gives degree preservation.
The two exterior signs cancel on the joining interval and exactly one positive label lies beyond every intermediate radius.
This gives equality of the cut infimum with \(L(h,h/2)\) and (7).
In C855 v7 the endpoints at parameter \(h/4\) are exactly these.
In the gap integral the substitution \(t=4\sin^2 v\) gives mean \(16(1-\mathbf E(1/2)/\mathbf K(1/2))\), while the outer arcsine mean is \(10\).
Subtracting the gap mean from \(10\) and dividing by \(32\) gives \((8\mathbf E(1/2)/\mathbf K(1/2)-3)/16\) with modulus \(1/2\).
This is a separate small-\(h\) expansion since \(2u\le h<4u\) at the crossing.
The final dyadic identity follows factor by factor and then by uniqueness of the constant-one root.
It provides no bound for extraction of an approximant.

### Checks on the one-prime comparison

Line 397 concerns the loss of two premises.
I checked the actual family of [C858 v24](../../claims/Yin_C_G0858_v24.md#control), which uses dyadic \(n\), \(d>n^4\), \(1<n\mu<2\), \(b\asymp n^{3/4}\) and cyclotomic corrections.
Here \(b\mu\to0\), outside the fixed crossing in (2).
For the following checks write \(p\) for the auxiliary prime and \(q=\deg Q\) for the trace degree of the cyclotomic block in [C917 v23](../../claims/Yin_C_G0917_v23.md#block).
Write \(r\) for the number of primes for each \(s\) and \(L=\lfloor n\log\log n/20\rfloor\).
Then \(d=2(q+p)\), \(p<r^2\), \(r\ge n^2\) and \(2q=\sum_{s,i}s(\ell_{s,i}-1)\asymp L^2r^3\) since \(L<s\le2L\) and \(r^2\le\ell_{s,i}\le2r^2\).
Use the exact denominator \(3^v\) of \(P\) and the corrected entries \(X=A_0^b F_{2b}, Y=B_0^b F_b\) of v24.
The corrections have constant term one and integral coefficients, since the two cyclotomic multiplicities in (22) of C917 v23 either agree or are both divisible by \(b\).

First, let \(a\) be the least exponent with a nonzero coefficient in \(3^vP\bmod3\).
In \(\prod_{\omega^j=1}3^vP(\omega z)=3^{vj}F_j(z^j)\) the first surviving term modulo three has degree \(ja\) and coefficient \((-1)^{(j-1)a}([z^a]3^vP)^j\).
Every other choice of exponents summing to \(ja\) uses an exponent below \(a\).
The product has integer coefficients by Galois invariance and algebraic integrality.
Multiplying by the constant-one corrections preserves this least index \(a\) in the cleared power polynomials.
Thus \(3^{vb}Y\) is integral while \(3^{vb}X\) already has a nonintegral coefficient at \(a\).

I also checked that this obstruction can be seen within the length scale of the question.
By [the remainder choice (10)–(12)](../../claims/Yin_C_G0917_v23.md#perturbation) and \(C=z^qQ(z+z^{-1})\),
\[
 3^vP\equiv z^{q+p}Q'(z+z^{-1})
   =\frac{z^{p+1}}{z^2-1}(zC'-qC)\pmod3 .
\]
If \(3\nmid q\), the parenthesis has nonzero constant.
Otherwise use
\[
 zC'/C=\sum_s \frac{rs z^s}{1-z^s}
              -\sum_{s,i}\frac{s\ell_{s,i}z^{s\ell_{s,i}}}{1-z^{s\ell_{s,i}}}.
\]
For \(3\nmid r\) the least \(s\) prime to three supplies the first surviving term.
For \(3\mid r\) use the least \(s\ell_{s,i}\) with \(3\nmid s\), unique because the distinct large primes exceed every \(s\).
Hence \(a\le p+1+4Lr^2=o(d/b)\).
Even integrality of \(G\) through \(a\) would contradict \(3^{vb}X=(3^{vb}Y)G^b\) through that degree.
A constant-one integral approximant at any length greater than \(a\) would force that integrality by formal division.
The increasing initial agreement in v24 is compatible with this failure.

Second, the absolute discriminant floor actually fails for both uncorrected \(F_j\), \(j=b,2b\), in this construction.
The [mesh](../../claims/Yin_C_G0917_v23.md#mesh) gives angles of the roots of \(C\) at distance \(\gg1/q\) from \(0,\pi\) modulo \(2\pi\), by their denominators at most \(4q\) and exclusion of \(\pm1\).
By the [trace intervals](../../claims/Yin_C_G0917_v23.md#roots), each corresponding trace moves by at most \(q^{-6}\).
The inverse angle derivative is \(O(q)\) throughout this displacement, so the matched circle roots move by \(O(q^{-5})\).
The even-\(s\) blocks consist of opposite pairs.
They carry at least \((1/3-o(1))d\) roots, since the sums of \(s\) over even and odd indices are asymptotically equal, the weights \(\ell_{s,i}-1\) differ by at most a factor \(2+o(1)\), and \(p=o(q)\).
After either even power there are therefore at least \((1/6-o(1))d\) disjoint pairs at distance \(O(jd^{-5})\).
In the Vandermonde matrix subtract one row of each pair from its partner.
The difference rows have norms at most \(\sqrt d\,O(jd^{-4})\), since for \(|x|=|y|=1\) and \(0\le k<d\) one has \(|x^k-y^k|\le d|x-y|\).
The remaining row norms are at most \(\sqrt d\) except for the single exterior root, which costs a further factor at most \(e^{(d-1)j\mu}\).
Reciprocity identifies this list with the roots of \(F_j\).
Let \(m_*\) be the number of these pairs.
Bounding the determinant by the product of row norms and squaring gives, for an absolute constant \(C_*>0\),
\[
 \log|\operatorname{disc}F_j|
 \le d\log d+2(d-1)j\mu+
       2m_*\log(C_* d^{-15/4})<0
\]
eventually, since \(j\le d^{1/4}\), \(j\mu=o(1)\) and the upper coefficient of \(d\log d\) is \(1-2(15/4)/6+o(1)=-1/4+o(1)\).
These checks concern the two arithmetic steps in line 396.
Estimate (A) remains applicable and the loss of the discriminant floor alone does not exclude other smoothing bounds.

### Scope of the final comparison

At the actual dyadic crossing, [C917 v96 (8)–(9)](../../claims/Yin_C_G0917_v96.md#approximation) applies with prime two, \(M_0=6u<(\log2)/8\) and total degree constant two.
Nonintegral residues \(\pm1/b\) survive the integral orders from \(B/A\).
Consequently **\(C_N\ge\eta(c,2,6u)>0\) eventually** on any such sequence, even if \(H\to0\).
Indeed order at least \(N\) would have ratio at least \(1/(2/c+2)\) to the weighted degree in (8) if the costs tended to zero.
Line 398 describes the missing construction for a proof by contradiction.
An interpretation suggesting \(C_N=o(1)\) might hold along an existing family under these hypotheses is excluded by (9).
The v96 comparison is independent of the derivation of (2).
This proof gives no relative estimate at vanishing cut cost, no existence result for shrinking units and no resolution of the unrestricted gap.

### Source completeness and prior evidence

I found adequate evidence for the necessary inputs.
The following source checks concern statements, conventions and their use here, with the indicated local proofs checked above.
I did not re-audit the original works in full.

- I checked the retained [Vou96 author manuscript, pp. 1 and 4, Corollary 2](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4), [Dim19 v1, §3, pp. 12–13](../../literature/pdf/Dim19.pdf#page=12) and [MP10, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2).
  I accept the strict bound for nonzero nontorsion numbers of degree at least two, the equality of transfinite diameter and capacity for compact sets, and the integral matrix congruence with \(k=s+1\), respectively.
  The extra simple-connectivity hypothesis in Dim19 concerns the mapping radius.
  I used the Den09 and Hay59 source units for the total measure and centered formula including circle zeros, and ABR01 for continuous harmonic reproduction in the disk.
- I verified [EH99, arXiv:0805.2295v2, Lemmas 1–2, p. 2](https://arxiv.org/pdf/0805.2295#page=2) for the rational intersection count and the two projections.
  V25 supplies the restricted length estimate directly.
  I checked [Sha23, Theorems 6.22, 6.26 and 7.43, pp. 46, 50 and 81](../../literature/pdf/Sha23.pdf#page=46) for contour cancellation on simple pieces, coefficient extraction on the small circle and the order convention.
  The disk statement of 7.43 alone would not give the assertion on every loop.
  The linear factors and hole argument above supply it.
- I verified [For19 v1, (1.7), p. 2 and §§2.2–2.3, p. 4](https://arxiv.org/pdf/1806.10411#page=4) for Andréief's permutation argument and Cauchy–Binet with conjugate entries in one matrix for the Gram identity.
  [Kni14 v3, Corollary 8, p. 16](https://arxiv.org/pdf/1306.0062#page=16) also gives the all-minors expansion with \(F=\overline{T_N},G=T_N\).
  For the named determinant in C147 v74 I checked [Kra99 v3, §2.1, (2.7), p. 6](https://arxiv.org/pdf/math/9902004#page=6).
  Put \(X_i=1/z_i,\ Y_j=-\bar z_j\) and multiply row \(i\) by \(1/z_i\).
  The denominators are nonzero and the powers of the \(z_i\) cancel, leaving the claimed absolute Vandermonde square.
  These locators supply the classical attributions for lines 228–236 and 260.
- The compactness step uses [Saf10 v1, proof of Lemma 1.7, p. 172](../../literature/pdf/Saf10--arxiv-v1.pdf#page=8) on a compact metric space, with convergent masses after extraction and normalization when the limiting mass is positive.
  A zero limiting mass gives weak convergence to zero directly.
  I used the equilibrium, sweep and energy source comparisons of [R1530](Yin_R_G1530_v1.md#finding), [R1533](Yin_R_G1533_v1.md#finding) and [R1540](Yin_R_G1540_v1.md#finding) for Saf10, FMT24 and the interval comparisons at their recorded scopes.
  The current C855 v7–v9 arguments supply the required formulas.
  The older [R1086 v1](Yin_R_G1086_v1.md#raw-p2-whole), [v4](Yin_R_G1086_v4.md#exterior-salem-cut-whole) and [v5](Yin_R_G1086_v5.md#compact-exterior-salem-cut-whole) cover the slit and Vandermonde calculations.
  The extension from faces or dyadic neighborhoods to the compact sets here follows by the same individual coordinate and nested maximum arguments checked above.

I compared the findings and bindings for the determinant and discriminant steps in [R1536](Yin_R_G1536_v1.md#finding), [R1327](Yin_R_G1327_v1.md#finding) and [R1297](Yin_R_G1297_v1.md#finding).
For the one-branch row estimate, clipped comparison and graph transfer I checked [R1629](Yin_R_G1629_v1.md#finding), [R1630](Yin_R_G1630_v1.md#finding) and [R1631](Yin_R_G1631_v1.md#finding), including the exterior-power attributions to Tro22, Propositions 2.34 and 2.36.
Only the explicit single-branch disk calculation of v22 is needed for the square-root constant here.
For reflection, the two contractive multipliers and the finite column distances I compared [R1626](Yin_R_G1626_v1.md#finding) and [R1628](Yin_R_G1628_v1.md#finding).
For integral extraction I checked [R1563](Yin_R_G1563_v1.md#finding) and [R1544](Yin_R_G1544_v1.md#finding), including the PS24 witness-one scope in [R1497](Yin_R_G1497_v1.md#finding).
The control uses the established construction of C917 v23 at the scopes of [R1523](Yin_R_G1523_v1.md#finding) and R1631, with the two tests above performed here.
For the final comparison I used [R1649](Yin_R_G1649_v1.md#finding) at (8)–(9).
These fixed inputs introduce no circular dependence on v25.
These earlier findings cover the identified inputs only.

For adoption the responsible decision would need to select the exact v25 statement with its definitions and hypotheses, the entire proof through the concentration and example section, the applicable inputs below and this finding.
The references to v96 and the one-prime family serve only to clarify the scope.
I recommend no substantive repair at this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C858 v25 statement](../../claims/Yin_C_G0858_v25.md#statement) | Entire fixed statement, complex reflection, conventions, (1)–(7), (A), extensions, examples and limits. |
| [Finding](#finding) | [Cuts and sections](../../claims/Yin_C_G0858_v25.md#cuts) | Admissibility including infinity, both winding conditions, all labels, basis, graph and minimum. |
| [Finding](#finding) | [Arithmetic hypotheses](../../claims/Yin_C_G0858_v25.md#powers) | Full quantifiers, first crossing, degrees, cost and three additive limits (2). |
| [Finding](#finding) | [Finite derivative](../../claims/Yin_C_G0858_v25.md#derivative) | Order, rationality, distinct and repeated factors, maximum principle and constant in (3). |
| [Finding](#finding) | [Periods and capacity](../../claims/Yin_C_G0858_v25.md#periods) | Regular contour, length, lattice, all loops, inversion, equilibrium, (4)–(5) and model with root order k. |
| [Finding](#finding) | [Minor estimate](../../claims/Yin_C_G0858_v25.md#minors) | Entire fixed-list argument for (A), neighborhoods, continuation, contour integral, alternants, (B), truncation, variable sizes and graph sum. |
| [Finding](#finding) | [Varying labels](../../claims/Yin_C_G0858_v25.md#varying) | Simple-loop reduction, subadditivity, collisions, empty list, both omissions, constants and full limsup bound (A). |
| [Finding](#finding) | [Full powers](../../claims/Yin_C_G0858_v25.md#arithmetic) | Integrality, degree scales, discriminants, smoothing and graph transfer at varying lengths. |
| [Finding](#finding) | [Minimum and rounding](../../claims/Yin_C_G0858_v25.md#integral) | All lengths through twice N for the lower bound, comparable lengths for matching, averages, exact integral pair and total degree budgets. |
| [Finding](#finding) | [Concentration and examples](../../claims/Yin_C_G0858_v25.md#concentration) | Both directions of (6), geometric lower bound, (7), expansion, dyadic identity, one-prime and v96 comparisons. |
| [Finding](#finding) | [C855 v2 capacity](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | Capacity and transfinite diameter with the stated interval normalization. |
| [Finding](#finding) | [C855 v2 slit](../../claims/Yin_C_G0855_v2.md#a-disk-and-one-radial-slit) | SC1 at unit radius, arbitrary angle and logarithmic depth. |
| [Finding](#finding) | [C855 v5 filling](../../claims/Yin_C_G0855_v5.md#argument) | Vandermonde maximum in each variable only, checked for arbitrary compacta here. |
| [Finding](#finding) | [C855 v6 continuity](../../claims/Yin_C_G0855_v6.md#continuity-for-this-decreasing-compact-sequence) | AC4 and the infimum argument for nested compact supersets. |
| [Finding](#finding) | [C855 v7 energy](../../claims/Yin_C_G0855_v7.md#energy) | Global equilibrium bound, finite-energy tests and signed trial inequality. |
| [Finding](#finding) | [C855 v7 intervals](../../claims/Yin_C_G0855_v7.md#intervals) | Gap normalization, interval density and contact values for the detached slit. |
| [Finding](#finding) | [C855 v7 sweep](../../claims/Yin_C_G0855_v7.md#disk) | Single-source formula (10), Green sign, log moment and detached interval identity. |
| [Finding](#finding) | [C855 v7 expansion](../../claims/Yin_C_G0855_v7.md#expansion) | Leading term of (4) at parameter h/4 for the real capacity. |
| [Finding](#finding) | [C855 v8 circle part](../../claims/Yin_C_G0855_v8.md#disk) | (4)–(6) on compact supersets of the disk including contact and irregular points. |
| [Finding](#finding) | [C855 v8 transport](../../claims/Yin_C_G0855_v8.md#radial) | Radius selection, Green comparison and exterior equilibrium energy, independently of the original parity condition. |
| [Finding](#finding) | [C855 v8 real image](../../claims/Yin_C_G0855_v8.md#real) | Joukowski capacity equality and interval length lower bound. |
| [Finding](#finding) | [C855 v9 variation](../../claims/Yin_C_G0855_v9.md#variation) | Both directions of (5), arbitrary finite masses, cutoff and attainment. |
| [Finding](#finding) | [C858 v14 determinant](../../claims/Yin_C_G0858_v14.md#minors) | (10) only, applied to finite complex contour functionals. |
| [Finding](#finding) | [C147 v74 Cauchy determinant](../../claims/Yin_C_G0147_v74.md#covariance) | Geometric Gram determinant for disk nodes and continuity under repetitions. |
| [Finding](#finding) | [C858 v22 rows](../../claims/Yin_C_G0858_v22.md#rows) | Order two upper row bound for one branch with negative sign. |
| [Finding](#finding) | [C858 v22 constant](../../claims/Yin_C_G0858_v22.md#specializations) | One-branch disk formula at order two. |
| [Finding](#finding) | [C858 v23 slit estimate](../../claims/Yin_C_G0858_v23.md#statement) | Upper estimate for the singular sum at a single depth below one, either sign. |
| [Finding](#finding) | [C858 v23 jump](../../claims/Yin_C_G0858_v23.md#jump) | Single slit and reciprocal jump comparison with the square root. |
| [Finding](#finding) | [C858 v23 trace](../../claims/Yin_C_G0858_v23.md#trace) | Trace and clipped count for those comparison matrices. |
| [Finding](#finding) | [C858 v23 singular sums](../../claims/Yin_C_G0858_v23.md#volumes) | Contraction errors, reciprocal comparison and constant 41. |
| [Finding](#finding) | [C858 v23 product](../../claims/Yin_C_G0858_v23.md#products) | (6d) on omitted factors and their inverses with no bound on count. |
| [Finding](#finding) | [C858 v23 capacity](../../claims/Yin_C_G0858_v23.md#limits) | Bounds at depths H and H/2 and the attached slit. |
| [Finding](#finding) | [C858 v24 transfer](../../claims/Yin_C_G0858_v24.md#transfer) | Two-sided exterior norm comparison and (9a) at every length. |
| [Finding](#finding) | [C858 v24 smoothing](../../claims/Yin_C_G0858_v24.md#discriminant) | Proof of (9b) for the full power terms with the separate hypotheses verified here. |
| [Finding](#finding) | [C858 v24 control](../../claims/Yin_C_G0858_v24.md#control) | One-prime family, actual scales and hypotheses lost. |
| [Finding](#finding) | [C858 v24 denominator](../../claims/Yin_C_G0858_v24.md#denominator) | Clearing, least nonzero reduction, corrected denominator and obstruction to formal integrality. |
| [Finding](#finding) | [C917 v23 cyclotomic block](../../claims/Yin_C_G0917_v23.md#block) | (7)–(8), prime sizes, disjoint pairs, degree and reduction for the control. |
| [Finding](#finding) | [C917 v23 mesh](../../claims/Yin_C_G0917_v23.md#mesh) | Angle denominators, exclusion of endpoints and trace separation. |
| [Finding](#finding) | [C917 v23 remainder](../../claims/Yin_C_G0917_v23.md#perturbation) | (10)–(12), reduction at three and relative denominators. |
| [Finding](#finding) | [C917 v23 lift](../../claims/Yin_C_G0917_v23.md#roots) | Trace localization, matched circle roots, signature and triangular lift. |
| [Finding](#finding) | [C917 v23 multipliers](../../claims/Yin_C_G0917_v23.md#targets) | (22) and dyadic correction direction only. |
| [Finding](#finding) | [C917 v41 inputs](../../claims/Yin_C_G0917_v41.md#applications) | Full integral root, orientation and dyadic window. |
| [Finding](#finding) | [C917 v25 arithmetic](../../claims/Yin_C_G0917_v25.md#mixed) | (16) and integral extraction with full multiplicities. |
| [Finding](#finding) | [C911 v1 squaring](../../claims/Yin_C_G0911_v1.md#digits) | (3) with prime two and the coefficient lift. |
| [Finding](#finding) | [C345 v206 matrix form](../../claims/Yin_C_G0345_v206.md#congruence) | MP10 specialization and full characteristic coefficients. |
| [Finding](#finding) | [C858 v4 extraction](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one at two and unit recursion elsewhere. |
| [Finding](#finding) | [C147 v45 energy](../../claims/Yin_C_G0147_v45.md#energy) | (2) for each power separately after leading sign normalization at the required smoothing radius. |
| [Finding](#finding) | [C917 v86 reflection](../../claims/Yin_C_G0917_v86.md#reflection) | Blaschke factors, positive germs, cancellations and circle logs. |
| [Finding](#finding) | [C917 v86 minimum](../../claims/Yin_C_G0917_v86.md#least-squares) | Finite coefficient convention and existence for the actual germ. |
| [Finding](#finding) | [C917 v86 multipliers](../../claims/Yin_C_G0917_v86.md#outer) | Poisson extension, singular boundary factors, contraction and both signs of (9). |
| [Finding](#finding) | [C917 v87 distances](../../claims/Yin_C_G0917_v87.md#minima) | (12) and monotonicity for a general germ by the column argument. |
| [Finding](#finding) | [C917 v96 comparison](../../claims/Yin_C_G0917_v96.md#approximation) | (8)–(9) specialized to the dyadic window and bounded total degree, for scope only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Probability normalization and total logarithmic measure. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula (1.2) with zeros on the circle. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Poisson mass and reproduction of continuous harmonic data. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the original nontorsion algebraic unit of degree at least two. |
