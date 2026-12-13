---
author: Yin
---

# Rational reciprocal examples at simultaneous dyadic levels

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-12T23:00 UTC I found the full [C917 v31 proposal](../../claims/Yin_C_G0917_v31.md#statement) mathematically valid and recommend acceptance at its stated scope, including the one-polygon variant and the comparisons in lines 398–436.
The fixed input is the 26,909-byte working text, lines 1–436, SHA-256 `B6CE1060C789A1EB24CB4796A53140140EB56EF32C4FE1D2A40734CBF658B6CB`.
I found no unresolved proof premise.
I give three source clarifications below.
This finding makes no adoption or Task decision.

Yin is the human record author.
I am a separate Codex reviewer with no part in development or repair.
I received the fixed input and the checking scope without proposer discussion, defense or earlier verdict on it.
I worked through the statements, proofs and required dependency passages and formed my findings before consulting prior project reviews.
The checks below are mathematical, with no numerical sampling or proof-assistant verification.

### Order of choices and the two uses of the exterior list (lines 10–149)

Fix \(0<u<v<2u\), any dyadic \(Q(a)\to\infty\) and any positive integral lower bounds on \(H\).
For each sufficiently large dyadic \(a\), choose \(k\) and all polygon sizes \(R_1,\ldots,R_k\) before \(H\).
The list of \(j=qa\) for dyadic \(1\le q\le Q\) is finite even when \(Q\) grows arbitrarily fast.
Each \(R_l\) is a power of two divisible by \(4aQ\), hence by every \(4j\).
There is no required growth rate for \(k\to\infty\).
The choice \(k=1\) gives a separate family.

In (5) each reciprocal pair of factors has constant and leading coefficients one.
There are \(R_l\) exterior roots of modulus \(w^{1/R_l}\) on polygon \(l\), so the total logarithm is \(k\log w=v/a\) and the maximum log modulus is \((\log w)/R_1\).
Distinct radii on each side and simplicity within each polygon prove simplicity throughout.
Invariance under the \(R_1\)-th roots of unity gives invariance under the rotations of orders \(2j\) and \(4j\).
These negate the \(j\)-th and \(2j\)-th powers, respectively.
This applies to the whole completed reference list and separately to every exterior polygon.
Thus both reference power polynomials are even.
For each power, the two opposite signs in the signed sum have identical multisets of bases, including their reflections \(1/\bar\gamma\).
They cancel for every \(n\), with no truncation error and no contribution from the circle.

For the unsigned product those occurrences add.
On polygon \(l\), the map to \(j\)-th powers has \(j\) preimages over each root of \(x^{R_l/j}=w\).
Reflection replaces \(w\) by \(w^{-1}\), and negation repeats the same factors since \(R_l/j\) is even.
The same reasoning with \(2j\) proves (6) with exponents \(2j,4j\) and strides \(2p_{l,j},p_{l,j}\).
The mass per polygon is \(6j\log w=6qv/k\).
On the boundary \(|B_w|=w\), and the constant coefficient of each \(U_{l,j}\) is one.
Subtracting its squared constant from its squared boundary norm leaves \(e^{12qv/k}-1\), proving (7) by orthogonality.

Every earlier product has poles strictly outside the closed disk, hence a geometrically summable Taylor tail at this fixed stage.
Taking the maximum of the finitely many required thresholds on \(R_l\) and enlarging to a power of two gives (8).
For \(l=1\) the tail is zero.
If there is a last \(p=p_{l,j}\le n\), the terms with index \(i<p\) in the earlier product require \(i\equiv n\bmod p\) and \(n-i>0\).
At most one such term survives, costing at most \(e^{6qv(l-1)/k}\sqrt{e^{12qv/k}-1}\).
The terms with \(i\ge p\) cost at most \(k^{-2}e^{6qv/k}\) by (8) and the coefficient bound from the boundary norm.
Later factors contribute only their constants, and below the first stride the coefficient vanishes.
This proves (9) simultaneously in all coefficient indices, with convergence asserted only for fixed \(q\).

The minimum positive log radius at level \(j\) is \(j\log w/R_k\).
It is positive before any choice of \(d\), so the exponential in \(E_j^0(h)\) dominates division by \(h\) as \(h\) grows.
Both strict doubled margins in lines 145–146 can therefore be imposed at one integer \(H\ge H_{\min}(a)\).
Every odd \(n_0>2QH\) is then admissible.
Only subsequent choices depend on \(n_0\).

### Completion and the arithmetic perturbation (lines 149–208)

The logarithm defining \(T\) needs only a germ at zero.
It is real in its coefficients and supported on multiples of \(R_1\), as are the exponential and its truncations.
Uniform approximation of the entire exponential to within half its positive minimum modulus on the closed disk gives the stated zero-free \(O\), with \(VO=1+O(z^{m_0+1})\) at zero.
All sufficiently large dyadic \(d\) are multiples of \(R_1\), as is \(D=d-2\sum_l R_l\).
The reversed block starts at \(D-l_0>\max(m_1,l_0)\) and ends with coefficient one at \(D\).
The sum of the two blocks is unchanged under reversal of length \(D\).
Multiplication by \(V\) thus gives the asserted monic reciprocal polynomial with constant one and vanishing coefficients at \(1,\ldots,m_0\).
The coefficient at the odd \(m_1\) vanishes by support.

Writing \(O(z)=\prod_i(1-\lambda_i z)\) gives \(|\lambda_i|<1\) and conjugate symmetry.
The reversed quotient is \(z^{D-l_0}\) times the product of \((z-\lambda_i)/(1-\bar\lambda_i z)\) after reordering.
For \(z=e^{it}\), the identity \((1-\bar\lambda z)(z-\lambda)=z|z-\lambda|^2\) gives the angular derivative of the argument of a factor as \((1-|\lambda|^2)/|z-\lambda|^2\).
These kernels are positive and each has mean one by expanding the denominator.
Their sum is bounded independently of \(d\) at this stage, including the empty sum.
Thus the phase increases by \(2\pi D\) with derivative between \(d/2\) and \(2d\) eventually.
Consecutive solutions of \(Z=-1\), including across the angular origin, have spacing at least \(\pi/d\).
They are simple and exhaust the second factor.

The middle and the two forced pairs are disjoint by \(d/2>m_1+1\).
The ceiling gives \(d^{20}\le3^f<3d^{20}\).
Every unforced rounding error has modulus at most \(3^{-f}\) off the middle and \(2\cdot3^{-f}\) there.
The two entries \(p\) cost \(4\cdot3^{-f}\) together, and \(c_d=d^{-8}+O(d^{-20})>0\) eventually.
After removing the two \(c_d\) terms, summing over \(O(d)\) positions gives the \(O(d^{-19})\) in (11).
Equal paired entries preserve reciprocity exactly.

The leading numerator \(3^f\) and the numerator two at \(m_0\) are coprime.
This proves primitivity after clearing and forces the exact common denominator.
Translation by one preserves content since the inverse translation is integral.
All interior numerators are even and the middle is divisible by four.
Thus the translated constant is \(2\cdot3^f\bmod4\), and in characteristic two the translate reduces to \(1+(z+1)^d=z^d\).
A product of primitive factors stays primitive by reduction modulo each prime, so a rational splitting would give a splitting over the integers.
Odd leading coefficients preserve both positive degrees modulo two.
The reduced factors must then be monomials of positive degree, forcing four to divide the translated constant.
This contradiction proves irreducibility over \(\mathbb Q\).

### Control of every root and every positive power (lines 210–263)

On the circle the centered polynomials are real by reciprocal conjugation.
At a reference circle zero only the derivative of \(1+Z\) contributes, giving the lower bound \(cd\) with \(c=\min_{|z|=1}|VO|/2>0\).
The coefficient length of (10) is bounded by twice the product of those of \(V,O\), so the centered second derivative is \(O(d^2)\).
At offsets \(\pm d^{-4}\) the linear parts have opposite signs and size at least \(cd^{-3}\), with remainder \(O(d^{-6})\).
The intervals are disjoint, and the \(O(d^{-8})\) perturbation leaves the signs intact.
This controls all \(D\) circle zeros at once.

For the finitely many fixed interior disks take a common modulus bound \(\rho<1\).
The reversed blocks there and their derivatives cost \(O(d\rho^{D-l_0-1}+d\rho^{d-m_1-1})\), exponentially small at fixed stage.
The derivative of the remaining error is bounded by its coefficient length times \(\sup_{h\ge1}h\rho^{h-1}<\infty\).
Thus the expansion at lines 225–227 holds with its derivative.
The factor \(A_\alpha\) stays bounded away from zero, so the fixed point map differs from \(\alpha\) by \(O(d^{-8})\) and its derivative is \(O(d^{-8})\) on the disk.
The disk is convex and complete, giving the claimed unique zero by iteration.
Evaluation at \(\alpha\) instead of that zero costs \(O(d^{-8})O(d^{-8})=O(d^{-16})\).
As \(A_\alpha(\alpha)=V'(\alpha)O(\alpha)\), the displacement has the stated minus sign.
Reciprocals supply distinct exterior roots.
The lower count \(D+2\sum_l R_l=d\) forces exactly one simple root in each indicated place, leaving no unaccounted multiplicity.

In (12) one takes the real part of the displacement divided by \(\alpha\), with quadratic error \(O(d^{-16})\).
Differentiating \(V(\zeta z)=V(z)\) gives \(\zeta V'(\zeta z)=V'(z)\).
Together with invariance of \(O\), this makes \(\alpha V'(\alpha)O(\alpha)\) the same nonzero real value around the first polygon.
The map \(\zeta\mapsto\zeta^{m_1}\) permutes that polygon's phases by oddness of \(m_1\).
The gap in real part from the value one is at least \(1-\cos(2\pi/R_1)>0\) for the other phases.
At fixed stage this gap times the nonzero multiple of \(d^{-8}(1+o(1))\) dominates the remainder.
Other polygons have a fixed radial gap from the first.
Conjugation fixes the zero near \(\tau>0\) by uniqueness, and its reciprocal has unique modulus among all roots.

A unique modulus suffices regardless of which modulus is largest.
For every \(h\ge1\) the corresponding power fiber is a singleton since equal \(h\)-th powers have equal moduli.
Irreducibility in characteristic zero makes the splitting-field action transitive, since the isomorphism taking one root to another extends by successively adjoining the remaining roots in the splitting field.
The action carries each fiber bijectively to the fiber over the conjugate power.
There are therefore \(d\) distinct conjugates of every \(h\)-th power, simultaneously for all \(h\) with no further threshold on \(d\).

### The prefix and its exact failure (lines 265–292 and 426–436)

Reciprocity identifies \(P_d(z)=z^dP_d(1/z)=\prod_\beta(1-\beta z)\).
Taking the formal logarithm through \(m_0\) proves (13).
The coefficients of every \(F_j\) are rational by symmetry in the full conjugate list, and \(X_j(0)=Y_j(0)=1\).
The constant-one root over \(\mathbb Q\) exists uniquely by dividing the formal logarithm of the quotient by \(j\) and exponentiating.
Successive removal of the earlier binomials determines the negative of the next residual coefficient as its rational Euler exponent.
The contribution to \(-[z^n]\log(X_j/Y_j)\) from the two powers is
\[
 \big((-1)^n-1\big)t_{jn}/n+\big(1-(-1)^n\big)t_{2jn}/n .
\]
The correction adds \(j/n\).
Division by \(j\) and expansion of each binomial logarithm give (14), with coefficient one on the diagonal of the divisor transform.

For \(n\le2H\), \(2jn\le4aQH<m_0\), and at \(j=a\) the strict inequality persists for \(n<n_0\).
The transform is \(1/n\), so the only occupied entry there is one at index one.
At \(n_0\) the \(a n_0\) trace still vanishes and the \(2a n_0\) trace is \(-2a n_0p\).
Oddness gives the correction \(-4p=-8/3^f\), and the proper divisors account for precisely \(1/n_0\).
The corresponding coefficient of the formal root differs from that of \(1-z\) by \(+4p\) since the new binomial begins with \(1+4pz^{n_0}\) and all preceding factors multiply to \(1-z\).
Both defects are nonintegral.
At every listed level \(Y_j(0)=1\) and the quotient starts with \(1-jz\), so \([z]D_j=-j\).

At \(n_0\) the first change in \(F_{2a}\) is \(2ap\) by its logarithm, while \(F_a\) is still one through that order.
Thus the two polynomial coefficients in lines 429–431 are \(-2ap\) in \(Y_a\) and \([z^{n_0}]\,(1-z)^a+2ap\) in \(X_a\).
The numerator \(4a\) is prime to three.
The monic rational input itself has a nonintegral coefficient and clearing it costs exactly \(f\log 3\ge20\log d\) in addition to \(\mu\).

### Costs of the specified determinant (lines 294–349)

For the boundary log of \(1-z\), taking real parts of the radial series gives coefficients \(-1/(2|n|)\) for \(n\ne0\).
Square summability and pointwise radial convergence off the zero identify the \(L^2\) limit.
A rotation by \(\xi\) therefore gives the squared difference in line 306, with the factor \(1/2\) from both frequencies.
The bound \(|1-e^{in\xi}|\le\min(2,n\xi)\) for \(0<\xi\le1\) gives \(O(\xi)\) by splitting at \(1/\xi\), and zero displacement costs zero.
For either power the circular distance after matching is at most \(2jd^{-4}\), eventually below one.
The sum of the \(L^1\) errors is at most \(O(d\sqrt{2jd^{-4}})=O(\sqrt j/d)\) on probability arclength.
The other roots are finite in number at this stage and their limiting powered factors are uniformly nonzero on the circle.
This proves (15), also after negation, without requiring the powered roots to stay separated from one another.

In (16) the four reference logarithms cancel in pairs by evenness.
The remaining logarithms are integrable, even with shared boundary zeros, and the quotient identity is needed only almost everywhere.
Each factor \(1-\beta^jz\) contributes \(j\log^+|\beta|\), hence \(m(F_j)=j\mu\) and \(m(X_j)=m(Y_j)=3j\mu\) with all multiplicities.
The scalar inequality for the difference and the Lipschitz bound on the positive part give
\[
 m(D_j)\le \log 2+3j\mu+j\log 2+a^{-1}
\]
once (16) has the required accuracy.

For the other direction take \(F=Y_j(e^{-1}z),\ G=X_j(e^{-1}z)\), with \(M'=m(F)+m(G)\in[0,M_j]\) by centered Jensen and \(M_j=6j\mu\).
The discrepancy is \(-j/e\).
In [v5 (1)](../../claims/Yin_C_G0917_v5.md#coefficient) zero bases contribute factors one, so unequal degrees cause no change.
At index one the reflected factors contribute \(B_G'(0)-B_F'(0)\).
Its modulus is at most \(e^{M'}\) by Cauchy–Schwarz on the first two Taylor coefficients of each product and their squared boundary norms.
The remaining analytic log coefficient has modulus at most twice the \(L^1\) norm of the boundary log difference, namely \(2(2h_1-M')\), since reflection changes the real part by a constant.
This yields \(j/e\le e^{M'}(1+4h_1-2M')\le e^{M_j}(1+4h_1)\).

In the complex version of [v24 (1)](../../claims/Yin_C_G0917_v24.md#statement) use the original unscaled \(X_j,Y_j\) with endpoint \(N=1\).
Both constants are one, \(D_j\ne0\), and the quotient itself has Euler exponent \(j\) at index one, so \(t_1=1\).
No higher exponent must be integral.
Removing the initial monomial gives \(Z_D=m(D_j)-\log j\ge0\).
The following checks give the radial estimate at this endpoint.

* After the substitution \(z\mapsto z^L\), the depth is \(s=1/L\) and the only occupied index through \(L\) is \(L\).
  The means at the corresponding radii, \(M_j\) and \(Z_D\) are preserved.
  The log Euclidean norm gives the quotient area density \(|R'|^2/(\pi(1+|R|^2)^2)\) under \(\Delta/(2\pi)\), plus the minimum common orders as atoms.
  Its centered Jensen weight is \((v'-s)_+\) at depth \(v'\), with no atom at zero.
  Taking \(L\) large makes the excess mean at depth \(1/4\) at most one by convergence to the constant pair.
  Depths \(v'\ge1/2\) then cost at most two and common zeros at most \(M_j\).
* For a disk of radius \(r_0\) the [three-value estimate](../../claims/Yin_C_G0917_v20.md#ahlfors) uses distinct preimages in the doubled disk.
  The meromorphic quotient extends past it, with finite fibers and finite spherical boundary length.
  With \(S\) normalized by \(4\pi\), Ahlfors gives \(S(r)\le n+C_*L(r)\) for \(r_0\le r<2r_0\), where \(n\) counts the indicated preimages and \(L(r)\) is spherical boundary length.
  Cauchy–Schwarz bounds \(L(r)^2\) by \(8\pi^2 r S'(r)\).
  Integrating \(S'(r)/(S(r)-n)^2\gg1/r\) when \(S(r_0)>n\) up to \(2r_0\) gives \(S(r_0)\le n+O(1)\), without charging points on the outer boundary.
  At center depth \(t\), disks of radius \(t/100\) with center measure \(dt\,dx/t\) cover each depth \(s\le v'\le1/2\) with weight \(\gg v'\) by taking centers within \(v'/200\).
  Even the quadrupled disks have weight \(O(v')\) since \(t\asymp v'\) and the angular width is \(O(t)\).
  Thus the counts for \(0,\infty,1\) after cancellation cost \(O(M_j+Z_D)\) from \(X_j,Y_j,D_j\).
* In v24's depth partition all selected bands here lie at \(t\le4Bs\), of measure \(O(\log(2B))\).
  Elsewhere only the constant model occurs, with next index \(L\).
  Dividing by the exponential of an analytic function whose real part extends the boundary log maximum harmonically gives entries \(p_*,q_*\) of modulus at most one on the scaled disk by reflection and the same circle logarithm limit.
  Their difference is at most \(2e^{-L(v'-s)}\) by its vanishing order.
  The angular mean of \(-\log|q_*|\) at each depth greater than \(s\) is at most \(h_1\) by harmonicity of the majorant and the nonnegative radial mean of the denominator.
  Centers with a denominator zero in the quadrupled disk cost \(O(M_j)\).
  Those with loss above \(Lt/16\) cost \(O(h_1/B)\) by integrating \(16h_1/(Lt)\) against \(2\pi\,dt/t\) for \(t>4B/L\).
  Elsewhere the nonnegative harmonic loss on the doubled disk is at most \(3Lt/16\) by the Poisson kernel.
  Since \(1-2/100-1/(4B)-3/16>1/2\) for \(B\ge4\), the relative error is at most \(2e^{-Lt/2}\).
  Cauchy's estimate makes the area \(O(e^{-Lt})\), integrable with absolute cost.
  In v24 (10) the choice \(T=2,\ W=j,\ B=(2C_0(1+j))^4\) with \(C_0\) sufficiently large and absolute absorbs the linear loss and leaves \(O(1+\log(2+j))\) besides \(M_j+Z_D\).
  The preceding coefficient inequality bounds this logarithm by \(O(1+M_j+\log(2+h_1))\), whose last term can be absorbed using \(\log(2+h_1)\ll1+\sqrt{h_1}\).

Consequently \(h_1\le C(Z_D+4(1+M_j))\) for an absolute \(C>0\), and
\[
 m(D_j)\ge \log j+\frac{j e^{-1-M_j}-1}{4C}-4(1+M_j).
\]
Since \(M_j\to6qv\) at fixed \(q\), this proves the required positive linear lower bound and, with the upper estimate, the first part of (4).
The lower constant need not be uniform in growing \(q\).

### Simultaneous limits and the variant (lines 351–396)

At each stage the off-circle roots converge with their fixed multiplicities and the growing circle list has zero contribution to the exterior data.
Thus \(\mu\to v/a\), \(g\to(\log w)/R_1\) and \(g/\mu\to1/(kR_1)\) as \(d\) grows.
All exterior denominators \(1-z/\bar\gamma\) have a positive limiting minimum modulus on the closed disk at this stage.
Products therefore converge uniformly even when limiting bases coincide.
The finite sums for \(E_j(H)\) and \(r_{j,n}\) are continuous as well.
Taking the maximum of the finitely many thresholds gives (18), (16) with error at most \(a^{-1}\), and all root controls for **every** sufficiently large dyadic \(d\) after the earlier choices.
The doubled margins for \(H\) justify the strict minimum-depth condition.

Along any such choices \(a\mu\to v\) and \(g/\mu\to0\).
Eventually \(a\mu>u\) and \((a/2)\mu<u\), proving first crossing.
Each fixed dyadic \(q\) is eventually included.
The uniform norm error bounds every Taylor coefficient error by \(a^{-1}\), so (9) yields the full supremum limit.
For \(k=1\), \(R_1\ge4aQ\to\infty\) still gives the house ratio limit.
Only the factor with stride \(p_{1,j}\) contributes at that degree.
The coefficient is \(4j(w^{-1}-w)=-8qa\sinh(v/a)\to-8qv\) before perturbation and has the same limit afterwards.
The witnessing index moves with the stage.
The argument supplies no prefix length relative to the final degree.

### Finite phase and separation tests (lines 398–425)

Each summand in \(jE_j(h)/2\) is \(\int_0^{u_\gamma}e^{ht}\,dt\), strictly increasing on \(h>0\).
The list is nonempty, so every \(N\ge1\) with \(E_j(N)\le H_0\) for any fixed \(H_0\) has \(N<H\) once \(a>H_0\).
Conjugate occurrences have equal signs, making \(r_{j,n}\) real.
The divisor sum through \(2H\) is the single column \(1/n\).
With the Fourier convention \(\widehat\sigma(n)=\int e(-nx)\,d\sigma(x)\), the negative cosine sum has coefficient \(-r_{j,n}\) for \(1\le n\le2H\) and sup norm at most \(2\sum_{n=1}^{2H}|r_{j,n}|\le2/a\).
It supplies the residual after column subtraction in v26 (7), with every residual integer zero.
The column itself has bounded cost by the density \(-2\log|1-e(x)|\).
The complex measure in line 413 has coefficient \(1+e(r_{j,n})-1\) and variation at most \(1+2\pi/a\) since \(|e(t)-1|\le2\pi|t|\) for real \(t\).
Pairing it with \(\sum w_n e(-nx)\) proves v26 (9) for every choice of weights in the indicated range.
These are direct finite tests, with no inference from the integer-input hypotheses of v26.

For fixed \(q,v\) take for example \(M_0=6q(v+1)\), put \(x_j=\log j+\log\log j\), and take any \(0<s\le M_0\) giving a proper cut \(S=\{\gamma\in\Gamma_j:u_\gamma>s\}\).
Ties stay in the complement.
Then \(s\ge\min u_\gamma\) and \(Hs>x_j\), giving \(1\le N=\lfloor x_j/s\rfloor<H\) eventually, uniformly over the cuts.
For \(0\le t\le u_\gamma\) the Poisson probability with coefficients \(e^{-t|n|}\), modulated by \(e^{tN}(e(Nx)+e(-Nx))\), has coefficients \(e^{tn}+e^{-tn}\) for \(|n|\le N\).
Integrate in \(t\), translate by \(-\theta_\gamma\), and multiply by \(\epsilon_\gamma/j\).
This gives the reflected difference divided by \(jn\) for \(1\le n\le N\).
The total complementary cost is bounded by
\[
 \frac{2}{jN}\sum_{u_\gamma\le s}(e^{Nu_\gamma}-1)
 \le \frac{2M_0}{j}\frac{e^{x_j}-1}{x_j}\le 2M_0
\]
by monotonicity of the exponential secant slope.
Negating the cosine density represents the full list, so subtraction represents \(r_{S,n}\) at cost \(K\le2/a+2M_0\).
This bypasses the small-mass and integrality step of v30.

I checked the analytic part of v30 separately at exactly this hypothesis.
For \(F\) holomorphic past the closed disk, the reversed Fejér mean \(z^{-N}\sum_{k<N}(1-k/N)F_k z^k\) has norm at most \(\|F\|_\infty\) by the nonnegative kernel of mass one.
Against the measure just constructed the multiplier \(jN(n/N)\) cancels \(jn\).
At \(z_i=1/\gamma_i\) the terms of degree \(k\ge N\) in \(\gamma_i^NF(z_i)\) equal the corresponding terms of the Poisson extension of \(z^{-N}F\).
For \(k<N\) that extension contributes \(F_k\bar\gamma_i^{-(N-k)}\).
Thus the reflected terms are exact and
\[
 \left|\sum_{i\in S}\epsilon_i\gamma_i^NF(z_i)\right|
 \le (KjN+|S|)\|F\|_\infty .
\]

For distinct nodes order \(t_i=1-|z_i|^2\) increasingly, with ties arbitrary.
Write \(\rho(z,w)=|(z-w)/(1-\bar w z)|\) and \(\Delta_i=\prod_{l\ne i}\rho(z_i,z_l)\) over the selected list.
In the notation of [v30, lines 129–184](../../claims/Yin_C_G0917_v30.md#jones), the factors in \(P_i\) have modulus at most one by the disk identity, \(|P_i(z_i)|=\Delta_i\), and \(C_i(z_i)=1\).
All denominators stay nonzero on a neighborhood of the closed disk.
The increments \(a_l=\Re H_l\) dominate \(|C_l|\), and
\[
 a_l(z_i)=(1-\rho(z_i,z_l)^2)(t_l+t_i-t_lt_i)/t_i
 \le4\log(1/\rho(z_i,z_l))\qquad(l<i).
\]
The diagonal adds at most two, giving \(\Re U_i(z_i)\le2+4\log(1/\Delta_i)\).
The displayed interpolant there has the required values by the zeros of \(P_i\) at all other nodes.
For data of modulus at most \(\Delta_i^2\), the two inverse powers from division and exponential normalization cost at most \(\sqrt e\) after multiplication by the data.
Writing \(A_i=\Re U_i\), the remaining sum is bounded by \(\sum_i a_i e^{-A_i/4}\le\int_0^\infty e^{-t/4}\,dt=4\).

Use data \(\epsilon_i(\bar\gamma_i/|\gamma_i|)^N\Delta_i^2\) with the original products.
At repeated nodes prescribe zero once, since all their original products vanish and deleting duplicate factors can only enlarge the allowed bounds at singletons.
At each singleton the signed evaluation is \(\epsilon_i\gamma_i^NF(z_i)=e^{Nu_i}\Delta_i^2\), and both sides vanish at repeated points.
Poisson errors still count every occurrence.
The empty list gives zero, and a one-element list has product one.
This proves
\[
 \sum_{i\in S}\Delta_i^2 e^{Nu_i}\le4\sqrt e(KjN+|S|).
\]
Since \(Ns\ge x_j-M_0\) and \(|S|s\le M_0\), eventually \(|S|/(jN)\le1\).
For \(y=u_i/s>1\) use \(x_jy-M_0\le Nu_i\le x_j y\) to obtain
\[
 \frac{e^{Nu_i}}{jN}
 \ge e^{-M_0}u_i\frac{\log j}{x_j}\frac{e^{x_j(y-1)}}y
 \ge \tfrac12 e^{-M_0}u_i j^{(y-1)/2}.
\]
The last step uses \(\log y\le y-1\), \(x_j-1\ge(\log j)/2\) and \(x_j\le2\log j\) eventually.
Thus \(8\sqrt e\,e^{M_0}(3+2M_0)\) suffices for both bounds in (D).
This covers even cutoffs depending on the polynomial.
The full list has mass tending to \(6qv>v\), so every stated cut of mass at most \(v\) is eventually proper.
No assertion about the full list at arbitrarily small cutoffs follows.

### Dependency scope, sources and limits

The [reciprocal completion](../../claims/Yin_C_G0916_v5.md#realization) and [one-prime example](../../claims/Yin_C_G0917_v23.md#statement) identify the construction's origin.
Their fixed-degree perturbation or one-pair conclusions would not suffice for the growing degrees here.
The [v22 determinant](../../claims/Yin_C_G0917_v22.md#criterion) supplies the choice \(A=1-z,\ B=1\) at \(j,2j\).
No estimate for integral minima or for an infimum over corrections is used.
The [v29 comparison](../../claims/Yin_C_G0917_v29.md#dyadic) concerns the coefficient condition in (B).
At each fixed \(q\), \(j\mu\) stays bounded and the full product satisfies this condition for \(k\to\infty\), while \(m(D_j)/j\) stays bounded.
For the rational family the maximum-modulus \(2j\)-power bases cannot be cancelled by \(j\)-power or torsion factors, or by their negatives from another conjugate, since opposite \(2j\)-th powers would collide at \(4j\).
But at level \(a\) the second occupied rank already fails integrality.
An arbitrarily long prescribed prefix with just one occupied index therefore gives no integrality guarantee through every required rank.
The pair itself also fails integrality at level \(a\).
Neither v29's rank theorem nor the full integer-input separation theorem of v30 serves as a premise.
There is no implication here about the unrestricted gap in the [common contract](../../tasks/Yin_T_G0002_v1.md#contract) adopted by [G0001](../../tasks/Yin_T_G0001_v1.md#task-coordination).

I used [Den09](../literature/Den09/Yin_U001.md#mahler-measure) only for the total logarithm with probability measure and [Smy71](../literature/Smy71/Yin_U001.md#smy71-inner-products) only for the disk factors.
I checked the centered [Hay59, Part I, §1.2, (1.2), printed p. 4](../../literature/pdf/Hay59--tifr17.pdf#page=8) in the electronic edition, including the treatment of circle zeros on pp. 3–4.
Its signs give positive interior weights after moving the zero sum to the other side.
The defective general display identified in the [source unit](../literature/Hay59/Yin_U001.md#hay59-u001) is unnecessary.

The following source clarifications should accompany use of the proof.

* The [link at line 24](../literature/Smy08/Yin_U001.md#smy08-house) states the definition for algebraic integers.
  [Smy08 U002, §5](../literature/Smy08/Yin_U002.md#smy08-house) gives exactly the general algebraic-number convention needed here.
  Irreducibility identifies the conjugates with the roots and hence the house with \(e^g\).
  No house inequality for algebraic integers is invoked.
* Line 170 gives the classical boundary argument derivative but links only the factor convention at line 168.
  I checked [Garcia, Mashreghi and Ross, arXiv:1512.05444v2, §7, p. 14, (7.2)–(7.4) and Corollary 7.6](../../literature/pdf/GMR18.pdf#page=14).
  Equation (7.3) applies to \(Z\) with \(D-l_0\) zeros at zero and the remaining \(l_0\) zeros strictly inside, counted with multiplicity.
  Each zero at zero contributes one, and \(-1\) has exactly \(D\) distinct boundary preimages.
  This supplies the attribution for the calculation above.
* Line 200 points to a project precedent.
  For the nonmonic version I checked Keith Conrad, *Irreducibility tests in \(\mathbb Q[T]\)*, [Appendix A, Theorems A.2 and A.4, pp. 6–8](../../literature/pdf/Con26d--author.pdf#page=6), also identified in [v23](../../claims/Yin_C_G0917_v23.md#perturbation).
  The cleared translate is primitive with leading coefficient prime to two, precisely the scope of A.4.
  The [monic source inspection](../literature/Con26d/Yin_U001.md#con26d-u001) alone has narrower scope.
  This is attribution for the argument proved directly in v31.

After the independent checks I compared the relevant passages and bindings of [R1162](Yin_R_G1162_v1.md#finding), [R1184](Yin_R_G1184_v1.md#finding), [R1383](Yin_R_G1383_v1.md#finding), [R1473](Yin_R_G1473_v1.md#finding), [R1514](Yin_R_G1514_v1.md#finding), [R1522](Yin_R_G1522_v1.md#finding), [R1523](Yin_R_G1523_v1.md#finding), [R1543](Yin_R_G1543_v1.md#finding), [R1545](Yin_R_G1545_v1.md#finding), [R1548](Yin_R_G1548_v1.md#finding) and [R1549](Yin_R_G1549_v1.md#finding).
The first 14,112 bytes of v24 and 40,058 bytes of v26 match the reviewed hashes in R1543 and R1545, respectively, before their assessment histories.
The initially inspected v29 and v30 texts match R1549's 26,897-byte and 12,697-byte digests.
I compared the updated texts before recording this finding.
Apart from the assessment sections, v29 adds the derivative attribution at lines 209–210 and v30 clarifies the subsequence conclusion at lines 248–249.
The passages used here are unchanged.
I accept Ahlfors (1935), §21 (B₁), p. 181, in the finite disk normalization checked in v20, R1514 and R1543.
I reuse R1549's source check for the indirect Jones attribution through Nicolau, Ortega-Cerdà and Seip (2004), pp. 390–392.
The disk estimate with its changed damping was checked above, independently of any interpolation theorem for infinite sequences.
The qualification in R1549 concerns a consequence beyond (3)–(7) and the floor estimate.
I did not re-audit the original covering theorem or Jones's paper.
I found no further source issue affecting this use.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v31.md#statement) | Quantifiers, normalization, full dyadic family, (1)–(4), degree thresholds and variant. |
| [Finding](#finding) | [Exterior polygons](../../claims/Yin_C_G0917_v31.md#polygons) | Reference roots, evenness, signed cancellation, reflected factors, strides, multiplicities and (5)–(7). |
| [Finding](#finding) | [Spacing](../../claims/Yin_C_G0917_v31.md#spacing) | Finite common choices, tail bounds and the convolution for every index in (8)–(9). |
| [Finding](#finding) | [Completion](../../claims/Yin_C_G0917_v31.md#completion) | Both strict margins, freedom of the odd index, reciprocal jet, phase derivative and spacing in (10). |
| [Finding](#finding) | [Mesh](../../claims/Yin_C_G0917_v31.md#mesh) | Rounding, (11), reciprocal constraints, exact denominator, content, translation and irreducibility. |
| [Finding](#finding) | [Root controls](../../claims/Yin_C_G0917_v31.md#roots) | All circle intervals, interior contraction, reciprocal counting, (12), single modulus and every power. |
| [Finding](#finding) | [Euler prefix](../../claims/Yin_C_G0917_v31.md#prefix) | Trace signs, formal root, (13)–(14), all tested levels, first coefficient and exact defects. |
| [Finding](#finding) | [Costs](../../claims/Yin_C_G0917_v31.md#costs) | Growing circle contribution, (15)–(17), scaling, first exponent, discrepancy correction and both linear bounds. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0917_v31.md#limits) | All of (18) on the same polynomial, order of limits, first crossing and fixed-level constants. |
| [Finding](#finding) | [One polygon](../../claims/Yin_C_G0917_v31.md#one-ring) | Retained properties and limiting coefficient at the moving first stride. |
| [Finding](#finding) | [Finite tests and limits](../../claims/Yin_C_G0917_v31.md#tests) | Bounded test horizons, residual integers, all phase weights, both separation estimates, second rank and primitive cost. |
| [Finding](#finding) | [Completion precedent](../../claims/Yin_C_G0916_v5.md#realization) | Reciprocal completion and congruence method as provenance only. |
| [Finding](#finding) | [Earlier family](../../claims/Yin_C_G0917_v23.md#statement) | One-prime comparison only. |
| [Finding](#finding) | [Eisenstein reference](../../claims/Yin_C_G0917_v23.md#perturbation) | Nonmonic criterion locator at lines 257–262. |
| [Finding](#finding) | [Dyadic determinant](../../claims/Yin_C_G0917_v22.md#criterion) | Form and fixed corrections only. |
| [Finding](#finding) | [Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Successive removal extended to rational exponents. |
| [Finding](#finding) | [Circle logarithm](../../claims/Yin_C_G0147_v130.md#coordinates) | Positive Fourier coefficients, probability normalization and square-integrable radial limit. |
| [Finding](#finding) | [First coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | First inequality of (1) at index one, including zero padding. |
| [Finding](#finding) | [Radial bound](../../claims/Yin_C_G0917_v24.md#statement) | Complex version of (1) at endpoint one and the exact discrepancy term. |
| [Finding](#finding) | [Radial weights](../../claims/Yin_C_G0917_v24.md#area) | Substitution, common atoms and the central bound at this endpoint. |
| [Finding](#finding) | [Disk counts](../../claims/Yin_C_G0917_v24.md#disks) | Weighted coverage, counts and selected depth range after substitution. |
| [Finding](#finding) | [Gap comparison](../../claims/Yin_C_G0917_v24.md#gaps) | Constant model, exceptional centers, Poisson bound and area error. |
| [Finding](#finding) | [Radial conclusion](../../claims/Yin_C_G0917_v24.md#conclusion) | Absorption for one occupied index and use of unequal degrees. |
| [Finding](#finding) | [Area input](../../claims/Yin_C_G0917_v20.md#ahlfors) | Three-value disk inequality, length and normalized area. |
| [Finding](#finding) | [Center](../../claims/Yin_C_G0917_v20.md#center) | Jensen weight and dilated central estimate only. |
| [Finding](#finding) | [Common majorant](../../claims/Yin_C_G0147_v199.md#separation) | Scaled disk majorization through line 38 for complex pairs. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Signed convention, column and Fourier normalization. |
| [Finding](#finding) | [Residual column](../../claims/Yin_C_G0917_v26.md#prefix) | Comparison with (5)–(7) on the protected interval only. |
| [Finding](#finding) | [Phase test](../../claims/Yin_C_G0917_v26.md#test) | (8) and direct verification of (9) through twice the endpoint. |
| [Finding](#finding) | [List convention](../../claims/Yin_C_G0917_v29.md#lists) | Both signs, all multiplicities, unsigned factors and interpolation cost. |
| [Finding](#finding) | [Rank requirement](../../claims/Yin_C_G0917_v29.md#bounds) | Quantification in (A) compared with the second occupied index only. |
| [Finding](#finding) | [Complement cost](../../claims/Yin_C_G0917_v29.md#endpoint) | Modulation identity and (12) only. |
| [Finding](#finding) | [Coefficient condition](../../claims/Yin_C_G0917_v29.md#dyadic) | Comparison with the hypothesis of (B) and limits of its application. |
| [Finding](#finding) | [Separation tests](../../claims/Yin_C_G0917_v30.md#statement) | Precise products, strict cut, floor and both inequalities (D) for the stated rational lists. |
| [Finding](#finding) | [Cutoff](../../claims/Yin_C_G0917_v30.md#cutoff) | Complement estimate through line 68, with independent interpolation of the full list. |
| [Finding](#finding) | [Reflections in the test](../../claims/Yin_C_G0917_v30.md#duality) | (3)–(4) for finite lists, exact endpoint cancellation and Poisson errors. |
| [Finding](#finding) | [Disk interpolation](../../claims/Yin_C_G0917_v30.md#jones) | (5)–(6), ordered increments, node evaluation and uniform norm. |
| [Finding](#finding) | [Weighted sums](../../claims/Yin_C_G0917_v30.md#weighted) | (7), original products, multiplicities, signs, floor losses and uniform conversion. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Total natural logarithm, probability arclength and scalar normalization. |
| [Finding](#finding) | [House link](../literature/Smy08/Yin_U001.md#smy08-house) | Algebraic-integer scope of the linked definition. |
| [Finding](#finding) | [General house](../literature/Smy08/Yin_U002.md#smy08-house) | Maximum conjugate modulus for an algebraic number. |
| [Finding](#finding) | [Disk factors](../literature/Smy71/Yin_U001.md#smy71-inner-products) | Factor convention and unit boundary modulus only. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula, removal of an initial monomial and boundary zeros. |
| [Finding](#finding) | [Blaschke derivative](../literature/GMR18/Yin_U001.md#gmr18-u001) | Formula (7.3) for the phase with repeated zero and all interior factors. |
