---
author: Yin
---

# Independent whole-proof review of the simultaneous cyclic tests in C0917 v155

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of the four assertions, the denominator tests including sharpness, and the conditional adjacent-period implication at their stated scopes.**
I found no mathematical gap or unresolved necessary premise.
The logarithms of determinants in lines 68 and 350 must use absolute values, as in the definition of \(R_m\).
The proposed upper bound for the largest fiber remains open.
This finding makes no Claim adoption or Task decision.

At 2026-12-13T12:08 UTC I reached this finding as an independent Codex reviewer for Yin, the human record author.
I took no part in development or repair and received the fixed input and checking instructions without proposer discussion or defense.
I examined all 479 lines of [Yin_C_G0917_v155](../../claims/Yin_C_G0917_v155.md#statement), 31,798 bytes, SHA-256 `968568DBFB3248FD29ECFA896E4AEF3C0A26B0EA8E2CD2EF7B23CD1E2AC6E27F`.
The supplied integrated base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The digest identifies the working candidate separately from that base.
I formed my findings from the candidate and its mathematical premises before consulting the earlier R findings.
The bindings below record the extent of this inspection.

### Parameters, seed and simultaneous scope (lines 7–119)

The primes \(a,b\) divide neither \(M!\) nor the window product.
Each window prime occurs exactly once in \(Q\), exceeds \(s\), and is distinct from \(a,b\).
The radical is fixed before \(L\) because \(M!\) already contains two.
In particular
\[
 e=\frac{k}{2}\sum_{p\in\mathcal P}\varphi(abp)\sum_{j=1}^s j
\]
is fixed as \(L\) grows and satisfies \(2\mid k\mid e\) because each totient is even.
Every substituted factor is monic reciprocal of constant term one, with roots of unity away from both real endpoints.
Indeed the preimages of primitive \(abp\)-th roots under \(j\)-th powering are simple, and the condition on their order groups them into complete primitive classes.
This description counts overlaps by addition of multiplicities.

Rounding to an even integer gives \(|D-Q/(100sY)^2|\le1\).
We can take \(Q>2h+2\), \(DQ>1\), \(g-v-h>2e\) and
\[
   \frac{0.95}{100sY}\le\sqrt\delta\le\frac{1.05}{100sY}
\]
together, and later increase \(L\) for the finitely many sampling estimates.
At \(1\le j\le h\) the shifted square in (6) has coefficient \(j\), cancelled by the term \(+\delta j z^j\) after scaling the square by \(-\delta\).
The other three exponents for each correction lie above \(h\), and the shifted square and the correction sum are symmetric about \(Q\).
At \(w^Q=1\) the four terms cancel in pairs and the shifted square equals \(Q^2\mathbf1_{w=1}\).
Thus \(E\) has the claimed prefix and grid values.

The centered correction on the circle is bounded by \(4\delta\sum_{j\le h}j=2\delta h(h+1)<0.01\), using \(100sY=50h\).
The first line after centering is \(1-DQ\) at zero angle, at most \(-3\) at odd samples and exactly one at positive even samples.
The correction vanishes at zero angle.
The consecutive intervals from \(\pi/Q\) to \(\pi\) give \(Q-1\) distinct interior trace roots because \(2\cos\theta\) is strictly decreasing there.

For the exterior trace test put \(c_t=\cosh(Qt)\).
The first line of (6) divided after centering by \(2c_t\) becomes
\[
  1-\frac1{2c_t}-\frac{\delta}{2\cosh t-2}(1-1/c_t).
\]
At both test points \(c_t\ge100\) eventually and \(t\le0.1\), where the positive series gives \(1\le(2\cosh t-2)/t^2\le1.01\).
At the smaller point the expression is at most \(1-4(0.99)/1.01<-1/2\), and at the larger it is at least \(1-1/200-1/4>1/2\).
The divided correction costs at most \(\delta h(h+1)\), since the paired hyperbolic cosines have arguments of magnitude at most \(Qt\).
There is a trace above two, exhausting the degree \(Q\) with all roots simple.
For the perturbed lift with this signature the total monic logarithmic measure is the logarithm of the sole exterior root.
The strict test bounds give \(p\mu>1/(250s)\) and \((p+1)\mu<2.1(2+1/Y)/(100s)<0.05/s<(\log2)/8\).
These choices work throughout the window.

### Quotients, powered lists and sampling (lines 48–68 and 121–172)

For every \(m\mid Q\) the three powers \(a,b,ab\) permute the nonidentity grid points.
Thus the product of \(u\) is one, with \(u(1)=1\) by cancellation.
Any positive powering maps this grid onto a divisor grid with equal fibers, including the singleton case.
Consequently \(u(z^j)\) and \(u(z^{jp'})/u(z^j)=\Phi_{abp'}(z^j)\) have determinant one there, even when \(j\) or \(p'\) divides \(m\).
Integral multiplication of determinant one is onto, and a preimage of one gives the ring inverse.

The remainder \(1-D(Q/m)\sum_{j=0}^{m-1}z^j\) acts by \(I-D(Q/m)\mathbf1\mathbf1^\top\).
The constant direction has eigenvalue \(1-DQ\) and the complementary directions have eigenvalue one.
Each quotient generator equals \(D(Q/m)\) times their sum, so the quotient is cyclic of order \(DQ-1\), also for \(m=1\).
Multiplication by \(G\) leaves the image lattice unchanged.
Agreement on the whole grid identifies remainders by uniqueness, hence integral matrices for the rational lift at these periods, including \(m\le M\) since \(m\mid M!\).

Reciprocity gives \(F_1=P\).
For \(n=Q/p\) and \(z^n=1\), every solution of \(w^p=z\) belongs to the \(Q\)-grid, and \(\prod_{w^p=z}(1-\beta w)=1-\beta^p z\).
At \(z=1\) the exceptional factor \(1-DQ\) occurs once upstairs and once downstairs.
For \(p'\ne p\), powering permutes the roots of each substituted factor, since their orders divide \(abp'j\) and powering preserves the primitive class after taking the \(j\)-th power.
For \(p'=p\), \(w\mapsto w^j\) maps the fiber bijectively onto the fiber over \(z^j\) because \((p,j)=1\).
In the product of \(u(w^{jp})/u(w^j)\) the numerator is \(u(z^j)^p\) and the denominator is \(u(z^j)\) by permutation of the primitive \(ab\)-th roots.
Division by the original \(\Phi_{abp}(z^j)\) gives precisely \(u(z^j)^p/u(z^{jp})\).
The full multiplicities yield (3) in the order \(F_p/F_1\).
Thus the transfer is an integral unit and \(F_p(S_n)=F_1(S_n)T_{p,n}\) is integral.
Both signed determinants are \(1-DQ\).

For sampling, the binomial logarithm at frequency one contributes \(-1/2\) by the square-summable radial limit, and only \(1-z\) at \(j=1\) contributes.
For the grid approximation the actual linear factors of the \(u(z^j)\) avoid spurious singularities from uncancelled binomials at one.
Each base has finite order and its \(n\)-th power avoids one, uniformly separated for this fixed list.
In [C147 v52 (1)](../../claims/Yin_C_G0147_v52.md#interpolation) take \(\xi=1\).
For a base \(\gamma\), the near-cell cost is \(O((1+\log^-|1-\gamma^n|)/n)\) by centering at the mesh size and using \(|1-\gamma^n|\le n|1-\gamma z|\) at a sample.
The far cells contribute \(O(n^{-1}\sum_{l\ge1}l^{-2})\) by the second derivative bound.
Integrating the translated linear hats of width \(2/n\) gives the discrete coefficient times \((\sin(\pi/n)/(\pi/n))^2\).
Consequently the discrete first coefficient has modulus at least \(1/3\) eventually for every \(p\) at this stage, and the mean of \(|f|\) dominates it.

The signed mean of \(f\) is zero by the unit products.
Since \((p,n)=1\), \(z\mapsto z^p\) permutes the samples, so \(pf(z)-f(z^p)\) has mean zero and mean absolute value at least \((p-1)/3\) by the reverse triangle inequality.
Its positive part has half that absolute mean.
Unitary diagonalization of the shift gives the singular values as moduli of the ratios, proving \(\eta_n\ge k(p-1)/6\).
The [v152 lower bound](../../claims/Yin_C_G0917_v152.md#volume) uses only a real matrix.
Restricting the input to the coordinate cube on \(J\) and projecting its image onto \(I\) with \(\#I=\#J\) gives a cover by at most \(K\) unit cubes, where \(K\) is the carry count.
Thus the absolute value of every square minor is at most \(K\), including the empty minor.
The Gram expansion gives \(e^{2n\eta_n}\le\det(I+T^\top T)\le4^nK^2\), hence the loss \(\log2\) in \(\kappa_n\).
Finally \(Q/d=Q/(2Q+2e)\to1/2\), while \(\log(DQ-1)/n=O(p\log Q/Q)\to0\) in this same fixed-data limit.

### Trace constraints and the prime mesh (lines 174–246)

The sine recurrence gives the \(Q/2-1\) distinct interior grid traces.
Together with the two simple endpoints they give the monic \(V\) of degree \(v=Q/2+1\).
The substitution \(z^g t^i\) at \(t=z+z^{-1}\) has top term \(z^{g+i}\) with coefficient one, including \(i=0\).
Descending subtraction proves integral triangularity in both directions, including exact denominators.
Reciprocity identifies the first \(h\) low coefficients with the high prefix.
On the grid, \(z^{-Q}=1\) and the half term in (7) counts the self-inverse exponent \(Q/2\) once.
Thus the two trace remainders agree at \(v\) distinct points and are equal.
Even \(D\) and monic division give integral \(R\).
Every grid value is nonzero, so \(\gcd(R,V)=1\) over the rationals.
At the endpoints \(G(1)=G(-1)=1\) by the prime formulas and \(e\) is even, giving exactly \(1-DQ,1\).
A difference preserving the prefix and grid has trace degree below \(g-h\) and is divisible by \(V\).
This gives precisely (8), and monic division fixes the leading term and next \(h\) integral coefficients of the quotient of degree \(g-v\).

At a trace of \(G_0\) of multiplicity \(a_0\), the center has multiplicity \(a_0\) or \(a_0+1\), as the seed is simple.
Summing only at repeated traces gives \(b_0\le e+\#\{\text{distinct roots of }G_0\}\le2e<g-v-h\).
This includes collisions between substituted factors and any collision with the seed.
No such trace lies among the roots of \(V\).
For \(b_0>0\), multiplication by \(V\) modulo the moving monic \(J_0\) has a continuous matrix in the power basis.
At the limit the modulus divides \(H^0\) with the full indicated multiplicities.
It remains coprime to \(V\), so the inverse matrix stays bounded and the remainder of \(-H^0\) tends to zero.
Hence \(J\to0\) even as the nodes coalesce.
With \(b_0=0\) no change is needed.
Disjoint sign intervals retain the other \(g-b_0\) roots, including the exterior trace strictly between its test values.
Together with the imposed \(b_0\) distinct nodes they exhaust the degree.
This also gives an open real neighborhood preserving all the strict root conditions.

Fix one such split center inside the simultaneous neighborhood for (5).
The quotient constant is free since \(g-v>h\).
Rounding each free quotient coefficient costs at most \(1/(2\ell)\), and the shifts in the free constant cost at most \(\ell^{-1/2}\).
Multiplication by the fixed \(V\) thus sends the whole list into that neighborhood for all sufficiently large primes.
The shifts are distinct modulo one, so at most one quotient is integral.
By monic division and the integral remainder the same holds for \(H\), with exact denominator \(\ell\) otherwise.
For a nonintegral choice \(\ell H\) is primitive with prime leading coefficient.
A proper factorization over the rationals gives, up to sign, a positive-degree monic integral factor.
All roots stay bounded at this fixed degree, so the elementary symmetric bounds give only finitely many possible factors independently of \(\ell\).
A factor shared by two choices at one prime divides their difference, a nonzero scalar times \(V\), and hence divides \(R\), impossible.
The \(\lfloor\sqrt\ell\rfloor+1\) choices eventually exceed the finite bound plus one.
This proves the assertion for **every** sufficiently large prime, with \(\ell>DQ\) available.

An interior real embedding makes the discriminant of \(z^2-tz+1\) negative.
It cannot be a square in the trace field of degree \(g\), so the lift has degree \(2g\) and is irreducible.
A torsion conjugate would make the exterior root torsion.
Each positive power has equal fiber sizes on the conjugates by Galois transitivity, and the unique exterior conjugate has a singleton fiber by modulus.
This part of [v153](../../claims/Yin_C_G0917_v153.md#lift) works over the rationals without any algebraic integrality assumption.

### Few indices and one unrestricted correction (lines 20–28, 69–86 and 248–321)

Cancelling common cyclotomic factors and fixing the sign by the value at zero gives the finite signed binomial list of [C147 v130](../../claims/Yin_C_G0147_v130.md#coordinates).
Writing \(C_*(z)=A(z)/B(z)\), the correction in \(X/Z\) is \(C_*(z)^p/C_*(z^p)\).
The fiber product identity above is polynomial before taking quotients, so the cancellation of the other prime factors holds identically at the center.
The seed contributes no formal log coefficient through \(h\) and its powered list contributes none through \(s\).
Indeed \([z^i]\log F_p=p[z^{pi}]\log F_1\) and \(pi\le ps\le h\) all the way through \(i=s\).
The preserved prefix therefore fixes the same data after perturbation.
Through \(s\), the exponents are exactly \(p(k+c_j)\), since \(a,b,p>s\).
The inverse weights \(\mu_{\rm M}(l)/l\) in (9) convolve with \(1/l\) to the identity.
An unoccupied position in \(1,\ldots,s\) thus gives \(k\le(1+\log s)\max_{i\le s}|y_i|\).
At the first nonzero \(e_j\), \(X-Z=Z(X/Z-1)\) starts with \(-pe_j z^j\), of coefficient modulus at least \(p\).
These conclusions include \(s=1\) and allow arbitrarily large common factors or remote indices.

For a factor \(1-\gamma z\), the positive log-modulus coefficient is \(-\gamma^i/(2i)\) on the closed base disk, and outside it the same formula uses \(1/\bar\gamma\).
Only the exterior occurrences \(e^{p\mu}\) and \(e^\mu\), with opposite signs, change the formal calculation.
This proves exactly the displayed \(y_i-x_i\) at line 273, with magnitude at most \(2\cosh(0.05)\mu\) through \(s\).
At scale \(m=i\) any representing measure in [v105 (1)](../../claims/Yin_C_G0917_v105.md#measure) has variation at least \(|x_i|\), proving the first bound of (4).

Every zero of either entry has modulus at least \(e^{-p\mu}>\rho=e^{-1/s}\).
Both radial means vanish by the constant terms.
For the real logarithm of the modulus ratio the \(i\)-th Fourier coefficient is \(-p\rho^i y_i/2\), using the analytic log of the ratio vanishing at zero.
Its absolute value is at most the integral norm \(2h_{1/s}(X,Z)\).
As \(\rho^i\ge\exp(-1)\), this proves the factor \(4\exp(1)\).

I checked the **complex** variant of [v24 (1)](../../claims/Yin_C_G0917_v24.md#statement).
It requires distinct constant-one entries and integral Euler exponents only through the specified cutoff.
For \(N=s\), \(t_N\le s\), the measure sum is \((p+1)\mu<0.05\), and the adjusted cost is \(m(X-Z)-\log|pe_j|\le m(X-Z)\).
The proof charges common zeros to the individual measures, and nonzero zeros of the difference to the adjusted cost after removing its initial monomial.
The doubled-disk count is uniform for the three fixed values by integrating the area inequality up to twice the radius.
On each remaining depth interval the next occupied order \(J\), or \(N+1\) in the last comparison, gives decay \(2\exp(-Ju/2)\) off the exceptional disks.
With \(T=1+t_N\) and absolute multiplicity sum \(W\), \(B=(C_0T(1+W))^4\) absorbs \(Th/B\) in the notation of v24 and bounds \(TW/\sqrt B\).
The scaled first discrepancy loses at most \(\exp(1)\) at each occupied index, so the remaining logarithmic cost is \(O(T^2(1+m(X)+m(Z))+T\log(2+h))\), with the latter term absorbed at quadratic cost.
This checks independence of degrees, multiplicities and gaps, including the substitution used in v24 for small \(N\).
For an absolute upper constant \(K_0\) in that estimate, one may take \(c=1/(4\exp(1)K_0)\) and loss \(1.05(1+s)^2/p\) in the second bound of (4).

For (5), \(B=\prod_{j\le s}u(z^j)^k\) is admissible and has \(c_j=-k\) throughout \(1\le j\le s\) for \(A=1\).
At the center the common multiplier \(B^pG\) has measure zero and the remaining entries are \(F_{E,p},E\).
On the circle the three monomials cost at most three, the correction less than \(0.01\), and the shifted square at most \(4\delta/|1-z|^2\).
Thus the positive logarithm is dominated by an absolute integrable function, since near angle zero the singularity is at most a constant plus \(2\bigl|\log|\theta|\bigr|\).
Integrating the sum over the \(p\) inverse branches costs exactly \(p\) times the circle mean of \(\log^+|E|\).
The log maximum of the pair therefore has integral \(O(p)\).

With degree and data fixed, power-list coefficients are continuous symmetric functions even at repeated roots.
A finite common upper bound for the log maximum on a compact coefficient neighborhood suffices for Fatou applied to its difference from that bound.
The log maximum is integrable by comparison from below with either entry, and the finitely many common zeros cause no problem.
Intersect the finitely many neighborhoods allowing an added one before splitting and rounding.
The resulting bound is still absolute times \(p\), with no uniform neighborhood size required.
The difference is nonzero even for this correction because the two measures differ by \((p-1)\mu>0\).
The triangle inequality costs \(\log2\), and the identity at line 315 gives a measure of bounded total variation with density \(-2\log|X/Z|/p\).
For the truncated positive-part symbol, the derivative has bounded variation even with its jump at zero.
Integration of first differences of that derivative gives the sum \(O(1/m)\) of the absolute second differences.
Two summations by parts and the trivial \(O(m)\) bound give the stated kernel estimate, integrable uniformly by splitting at angular distance \(1/m\).
Convolution at each scale therefore proves the full supremum in (5).

With \(s,M\to\infty\), \(Y/s^2\to\infty\) makes the loss in (4) tend uniformly to zero and \(k/(1+\log s)\to\infty\) forces both lower bounds to diverge.
Every bounded support eventually has size below \(s\).
The monic measure tends to zero, and the earlier lower bound for \(p\mu\) applies when \(s\) is fixed.
There is no assertion of that positive lower bound uniformly in growing \(s\).
The obstruction in [v118](../../claims/Yin_C_G0917_v118.md#statement) imposes a different prefix and mixed-resultant conditions.
Its unrestricted divergence is not used for these inputs.

### Integral matching and global denominators (lines 79–81 and 323–363)

With \(r=g-1-v=Q/2+e-2\), \(2r+2=Q+2e-2\).
Every odd prime of \(Q\) divides \(e\), and \(e-1\) is odd, so \(\gcd(Q,2r+2)=2\).
Equal traces force equal or inverse circle points.
The common points could thus only be \(1,-1\), excluded from the \(U_r\) roots.
The new \(r\) traces are distinct and interior, and each forbids at most one \(j\) since \(V\ne0\) there.
Hence \(V_*\) has \(g-1\) simple roots, \(R_*\) has degree below \(g\) and shares none, and the signs at \(2,-2\) are negative and positive with \(g\) even.

For the [endpoint lift](../../claims/Yin_C_G0917_v153.md#lift) the limiting polynomial after division by \(-L'\) is \(V_*\).
It gives interior sign changes, with the original trace polynomial positive just inside the right endpoint and negative just inside the left at fixed nearby test points for large \(L'\).
The endpoint signs give the last two bounded roots.
The remaining trace is \(L'+O(1)\) by the root sum.
At each bounded root \(y\), \(0<|V_*(y)|\le\sup_{[-2,2]}|R_*|/(L'-2)<1\) eventually.
A proper factorization would yield a positive-degree monic integral factor supported on bounded roots, since only one root is unbounded.
Its resultant with \(V_*\) would be a nonzero integer of modulus below one.
Thus the trace is irreducible, and the quadratic and power arguments apply as above.
The degree is unchanged, the measure is arbitrarily large and the trace remainder modulo \(V\) is exactly \(R\).
The same centering and fiber products give identical matrices and carry sets, without transferring the prefix or (4)–(5).

For any fixed rational input from (2), a neutral conjugate \(\beta\) is algebraic and nontorsion.
For each period \(m\), take \(a_m\) nearest to \(m\arg\beta/(2\pi)\).
Then \(m\log\beta-2a_m\log(-1)\ne0\) with principal arguments, imaginary part of modulus at most \(\pi\) and coefficient magnitudes at most \(2m\).
The [Wus02 power estimate](../literature/Wus02/Yin_U001.md#unit-circle) gives the needed lower bound for \(\log|1-\beta^m|\) of order \(-O_P(\log(2m))\), while the upper bound is \(\log2\).
For the other roots, extracting the exterior modulus leaves bounded logarithms.
Thus \(\log R_m=m\mu+O_P(\log(2m))\).
Only this first estimate in [v154](../../claims/Yin_C_G0917_v154.md#growth) is used, with constants allowed to depend on the fixed rational input.
The signed determinant is negative for every \(m\), since the exterior term is negative, its inverse term positive and the nonreal factors pair into positive products.
Writing “logarithms of absolute determinants” at lines 68 and 350 would remove any ambiguity.

The nonzero reduction of \(\ell P\) has nonzero roots only in extensions of individual degrees at most \(d\), hence of orders at most \(\ell^d-1\).
For a prime \(N>\ell^d\), all roots of \(\Phi_N\bmod\ell\) have order \(N\).
Evaluation at the roots of the monic second polynomial remains valid even when the first loses degree modulo \(\ell\).
The integral resultant is therefore an \(\ell\)-unit.
Scaling back costs \(N-1\) powers of \(\ell\), and \(1-DQ\) is a unit since \(\ell>DQ\).
This gives both valuations and excludes global integrality.
The primitive numerator has measure \(\log\ell+\mu\), which precludes a small integral example from denominator clearing.

### Exact prime horizon and sharpness (lines 365–454)

The absence of torsion roots ensures that every ratio is defined and nonzero.
The triangular change preserves the least denominator \(C\).
For \(q\) prime,
\[
  v_\ell(R_q/R_1)=v_\ell(\operatorname{Res}(CP,\Phi_q))-(q-1)v_\ell(C).
\]
The first term is nonnegative, giving the upper bound in (10) after negation, division and truncation, and equality already if \(\ell\nmid C\).
For \(\ell\mid C\), minimality makes \(CH\bmod\ell\) nonzero and the integral leading prefix makes its degree at most \(g-h-1\).
A positive first term on the right requires a common root \(w\ne0\) after reduction, so \(w+w^{-1}\) annihilates \(CH\bmod\ell\).
If \(q=\ell\) the only possible \(w\) is one, with multiplicity \(\ell-1\) in \(\Phi_\ell\).
Otherwise it has exact order \(q\).
Equal traces give the same quadratic \(X^2-tX+1\), hence equal or inverse roots even in characteristic two.
Different primes with this loss therefore require distinct trace zeros.
Among any \(g-h\) primes at least one attains equality for each \(\ell\), with the witnessing prime allowed to vary.
This proves (10), including \(h=0\) and \(h=g-1\).
At \(h=g\) symmetry supplies all coefficients directly.

For the special family, \(\ell H=\ell R+V(\ell S)\) with \(\ell S\) integral by division.
As \(\ell>DQ\ge Q\), the \(Q\)-grid is separable in odd characteristic, and its \(v\) distinct traces exhaust the roots of \(V\bmod\ell\) by the same trace identity.
For \(q\nmid Q,\ q\ne\ell\), no primitive \(q\)-th root can have any of these traces.
Subtracting the \(v\) forced zeros leaves at most \(g-h-1-v\) exceptional primes there, and \(v_\ell(R_1)=0\) converts the ratio valuation to the asserted full valuation.
The trace of one prevents counting \(q=\ell\) this way.
The [C910 v15](../../claims/Yin_C_G0910_v15.md#valuation) comparison concerns its selected perturbation only.

For sharpness let \(k_0=g-h-1\).
For a nonempty prescription \(m>1\), every linear factor at \(6m\) has modulus at least \(6m-1>1\).
A prime divisor \(\ell\) of \(\Phi_m(6m)\) avoids \(6m\) by the constant term.
Separability of \(z^m-1\) makes its divisor factors disjoint modulo \(\ell\), giving exact order \(m\), hence all required orders by powering.
For each prescribed \(q\), the derivative \(qw_q^{q-1}\) is a unit.
The linear correction at each successive digit is uniquely solvable since the quadratic error contains \(\ell^{2i}\) with \(2i\ge i+1\).
Also \(w_q-1\) stays a unit, including at \(q=2\).
The trace differences are units, so the Vandermonde system modulo \(\ell^b\) uniquely determines the lower \(k_0\) coefficients once the leading coefficient is set to three.
For the constant prescribe three modulo nine and for the remaining free coefficients zero modulo three, independently of \(\ell^b\).
For \(k_0=0\) the choice \(\ell=5,\ b=1,\ S=3\) satisfies the empty constraints.

The positive shift eventually dominates on the whole compact interval, excluding all circle roots.
It preserves the congruences, including the leading numerator three modulo \(\ell\) when the correction is constant.
The largest correction exponent after lifting is \(g+k_0=2g-h-1\), so the first \(h\) coefficients are integral and the denominator is exactly \(\ell\).
At each lifted \(w_q\), both integral polynomials vanish modulo \(\ell^b\).
The shifted coefficient rows annihilate the descending power vector ending in one.
The adjugate therefore forces the resultant to vanish modulo \(\ell^b\), including when \(b>1\) and the ring has zero divisors.
Since \(b\ge q-1\), division by \(\ell^{q-1}\) leaves an integer.
On the other hand \(S\bmod\ell=3\prod_q(t-t_q)\) by its distinct zeros and leading coefficient, also with the empty product.
No \(t_q=2\bmod\ell\), so \(v_\ell(R_1)=-1\).
Sharpness is for ratios alone.

The primitive \(\ell P\) reduces to \(\ell(z^2+1)^g\) modulo three with leading coefficient a unit.
Both factors in a proper factorization would retain positive degrees there and contain \(z^2+1\) modulo three, as it has no root in \(\mathbb F_3\).
At \(\mathrm i\) their product would lie in \(9\mathbb Z[\mathrm i]\), whereas \(\mathrm i^g(S(0)+9\ell^b j)\) is a unit times an integer congruent to three modulo nine.
This includes \(g=1\).

In the quartic example \(21\equiv3\bmod9\) and the trace discriminant is \(-411/25\).
I independently folded the coefficient list \((5,3,31,3,5)\) modulo \(z^m-1\) and expanded the integer circulant determinants by cofactors.
At \(m=1,2,3,5\) these were respectively
\[
  47,\quad 1645,\quad 24863,\quad 24636272 .
\]
Dividing by \(5^m\) and then by \(47/5\) for the ratios gives \(7,23^2/5^2,724^2/5^4\).
The direct trace check gives \(H(-2)=7,\ H(-1)=23/5\) and \(\prod(26-2t)=676+52-4=724\) at the two roots of \(t^2+t-1\), each trace taken twice in the primitive fifth-root product.
Thus the prime equal to the denominator attains the full negative valuation here.

### Adjacent observations and the conditional gap (lines 456–479)

The two binomials have monic gcd \(z^p-1\), hence lcm degree \(pN+p(N+1)-p=2pN\ge3d/2>d\).
This gives uniqueness among polynomials of degree at most \(d\).
Subtracting the first integral remainder leaves \((z^{pN}-1)J\), with \(J=0\) if \(d<pN\).
Otherwise \(\deg J\le d-pN<pN\).
In length \(p(N+1)\), the second remainder of this difference gives integral cyclic differences of the padded coefficients of \(J\).
The shift has gcd \(p\) with the length, and the final \(p\) zeros supply one representative of every cycle, proving integrality without dividing by a nonunit.
For comparison, one \(Q\)-grid with the prefix leaves \(g-v-h>0\) parameters.
The periods \(Q/p\) in (3) and \(\lceil3d/(4p)\rceil\) here have different roles.

Each carry has integer coordinates, giving a well-defined class by the stated polynomial in \(z^p\).
No injectivity or surjectivity is required.
For a nontorsion reciprocal unit minimum all cyclic resultants are nonzero and the target quotient has order \(R_{p(N+1)}\).
Each root factor costs at most \(2\max(1,|\beta|)^{p(N+1)}\).
If \(F\) denotes the largest fiber size, the carry set contains zero and
\[
  0\le \log|\mathcal K_N|-\log F
   \le \log|\operatorname{im}|
   \le d\log2+p(N+1)\mu
   \le pN\bigl((4/3)\log2+2\mu\bigr).
\]
Thus on the same subsequence a bound \(\log F=O(pN)\) gives \(\kappa_N=O(p)\).
The upper bound for the image size alone is compatible with all carries lying in one fiber.

I checked the [v152 implication](../../claims/Yin_C_G0917_v152.md#gap) with fixed \(c=3/4\), \(p\to\infty\), \(\mu\to0^+\) and \((p+1)\mu\le M_0<(\log2)/8\) for a fixed \(M_0\).
The fiber constant must also stay fixed along the selected subsequence of each family.
For the convex test \((y-x)_+\) on the full \(N\)-grid, both Lipschitz weights are one.
The absolute resultants at \(N,pN\) are positive integers, so for each list the sum of the negative parts of the reflected grid logarithms is at most \(d\log2+Na\mu\) for \(a=1,p\).
The two interpolation errors and Jensen on the affine and centered cells give \(\left|\eta_N-(H_p(P)-\mu)\right|\ll (p+1)\mu+d/N\), with \(H_p(P)=\int\log\max(|F_1|,|F_p|)\,d\nu\).
Since \(m(F_p-F_1)\le H_p(P)+\log2\), the bounds \(\eta_N\le\kappa_N+\log2\) and \(d/N\le4p/3\) give \(m(F_p-F_1)/p=O(1)\).

This contradicts precisely the first divergence in [v111 (2)](../../claims/Yin_C_G0917_v111.md#statement) for \(j=p,\ A=B=1\).
For this use the full integral Euler list \(f\) of \(F_1\) gives \(a_i=f_{pi}\) and quotient exponents \(pa-D_pa\), where \(D_p\) inserts each entry at \(p\) times its index.
Indeed \(t_{pn}-t_n\) retains exactly the terms \(i f_i\) for \(i\mid pn,\ i\nmid n\) in the power sums.
The signed depth \((p-1)\mu>0\) leaves an uncancelled exterior base, hence a pole inside the disk in the generating series of \(nr_n\).
There must be infinitely many occupied indices since a finite list gives bounded harmonic sums and the reflected coefficients are bounded at each fixed input.
The unweighted depth is \((p+1)\mu\) and each negative occurrence has its positive \(p\)-th power.
At the \(T\)-th occupied index \(m\) of \(a\), at most \(2T\) quotient indices occur through \(m\).
Under the putative bound, v24 and v26 give a single even interpolant for the reflected coefficients through \(2m\) at uniformly bounded cost eventually for each fixed \(T\).
For the induction at rank \(T\), let \(V_0\) be the earlier absolute mass.
Deleting earlier columns leaves the first possible term at \(m\), so the constant-one multiplier in [v95 (4)](../../claims/Yin_C_G0917_v95.md#cutoff) preserves \(a_m\) there.
The column removal costs \(O(V_0)\), and the missing terms cost \(O(V_0/p)\) as detailed below.
Thus \(|a_m|=O(1+V_0)\), bounding the mass at each fixed rank starting with \(V_0=0\).
The omitted multiples of \(p>2\) through \(2m\) use only those earlier columns and cost at most a constant times that mass divided by \(p\) by square summation of \(1/(pl)\).
Thus [v110 (2)](../../claims/Yin_C_G0917_v110.md#single) applies at one common variation bound, with \(b=p\), prime set \(\{p\}\) and no extra list.
Its retained range \(2m(1-A/\log p)\) reaches \(m\) eventually.
Choosing \(T\) larger than its uniform mass bound gives the contradiction.
This invocation is confined to the integral inputs.

If the unrestricted gap failed, below \(\log2\) discarding zero roots and factoring gives a positive-measure unit factor of no larger measure, since content, leading and nonzero constant coefficients cost at least their log moduli.
In [the norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) to \(L=\mathbb Q(\alpha^a)\) of smaller degree, the extensions of each embedding have equal moduli on \(\alpha\).
The unit \(\gamma=N_{\mathbb Q(\alpha)/L}(\alpha)\) therefore has \(m(\gamma)=m(\alpha)/[L:\mathbb Q(\gamma)]>0\).
Degree decreases until every power preserves it.
[Smy71, p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) supplies reciprocity below \(\log\theta\), \(\theta^3-\theta-1=0,\ \theta>1\).
This verifies the required sequence reduction.
Neither the rational grids nor the integral matches give the asserted fiber upper bound on such sequences.

### Source completeness and prior coverage

I accept the following inputs for the applications identified here.
I recommend supplying the precise standard references below at the indicated uses, particularly for Fatou and the congruence and factorization steps.
These are attribution details.
I found no missing mathematical support.

* I checked Den09, arXiv:0905.0604v1, §1, pp. 1–2 for [probability and total measure](../literature/Den09/Yin_U001.md#mahler-measure), excluding the normalized-height sentence.
  [Hay59, Part I, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) gives the centered root formula, allowing boundary zeros and removal of the initial monomial.
  I checked [Erd32, §§4–5, pp. 197–198](../literature/Erd32/Yin_U001.md#erd32-u001) for the nonempty interval \(Y<p\le2Y\), including the cutoff at \(4000\).
* For lines 240 and 436–440 I checked [Hun74, III.6.11–13, pp. 162–164](../../literature/pdf/Hun74.pdf#page=188) on primitive products and passage from \(\mathbb Z\) to \(\mathbb Q\).
  The prefix identity at lines 253–255 agrees with [Mas12, Problem 7(a), p. 2](../literature/Mas12/readme.md#newton-identity-selected-attribution) at orders at most \(h<d\).
  For line 309 I checked [Keh25, May 2025, Lemma 3.50, pp. 37–38](../../literature/pdf/Keh25.pdf#page=37) for nonnegative measurable functions, here the common bound minus each log maximum.
* The finite-field size in line 357 agrees with [Hun74, V.5, pp. 279–281](../literature/Hun74/Yin_U006.md#hun74-u006).
  The digit argument at lines 408–410 is the simple-root case of [Con26e, Theorem 4.1, p. 6](../literature/Con26e/Yin_U001.md#con26e-u001), checked at \(X^q-1\) with unit derivative.
  I used [Kra99 v3, (2.1), p. 5](../../claims/Yin_C_G0917_v80.md#determinant) at line 418, with the [source check in R1625](Yin_R_G1625_v1.md#finding), as a polynomial identity reduced modulo \(\ell^b\).
  I checked [Hun74, III.2.26, p. 132](../../literature/pdf/Hun74.pdf#page=158) for the coprime moduli \(9,\ell^b\) or \(3,\ell^b\) in line 419.
  The cyclotomic factorization and integrality agree with [Bel17, pp. 3 and 6, Theorem 7](../literature/Bel17/Yin_U001.md#bel17-u001), with finite inversion as checked in [R1753](Yin_R_G1753_v1.md#finding).
  The [Syn26 Sylvester convention checked in R1600](Yin_R_G1600_v1.md#finding) changes by transpose and ordering to the shifted rows at line 431, affecting at most the determinant sign.

After my direct checks I compared [R1751](Yin_R_G1751_v1.md#finding) for v152, [R1752](Yin_R_G1752_v1.md#finding) for v153 and [R1753](Yin_R_G1753_v1.md#finding) for v154.
The v152 proof now cites Kni14 v3, Corollary 8, p. 16, at parameter one with the same real matrix twice, as checked in [R1643](Yin_R_G1643_v1.md#finding).
I reread the v153 lift after the addition of [Smy15, Lemma 2, p. 2](../literature/Smy15/Yin_U001.md#smy15-u001).
Its Salem-number attribution applies to the integral case.
The rational application uses the local embedding and fiber proof.
The initial 9,409-byte v154 proof matched R1753.
I reread its growth passage after the Bel17 citation was added and checked the rational extension using Wus02, 2002, §5, pp. 5–6 at the recorded algebraic-number scope.
No inverse estimate or primitive-period asymptotic from v154 is needed.

The proof prefixes of C147 v52 and C917 v24, v26, v105 and v118 match the digests in [R1304](Yin_R_G1304_v1.md#finding), [R1543](Yin_R_G1543_v1.md#finding), [R1545](Yin_R_G1545_v1.md#finding), [R1689](Yin_R_G1689_v1.md#finding) and [R1707](Yin_R_G1707_v1.md#finding).
I used R1543 for its Ahl35 §21 (B₁), p. 181, and §26, pp. 188–189 inspection, with spherical area divided by \(4\pi\) and distinct interior preimages.
I compared [R1383](Yin_R_G1383_v1.md#finding) on binomial coordinates, [R1668](Yin_R_G1668_v1.md#finding) on the rank calculation, [R1664](Yin_R_G1664_v1.md#finding) on the valuation comparison and [R1126](Yin_R_G1126_v1.md#finding) on the unit reduction.

The v111 proof through line 283 matches the current input checked by R1751.
Its line 53 includes the earlier-mass qualification in [R1693](Yin_R_G1693_v1.md#finding).
I relied on the unchanged single-measure estimates at the scopes of [R1692](Yin_R_G1692_v1.md#finding) and R1693, whose additional v110 check matches the proof through line 211.
I checked the fixed-rank, depth and translation hypotheses against v95 and v40, retaining [R1648](Yin_R_G1648_v1.md#finding) and [R1562](Yin_R_G1562_v1.md#finding) for the underlying interpolation and transfer arguments.
There is no circular use of the desired gap.
This review covers v155 and its actual interfaces without a new recursive audit of all preceding results, a review of the original external proofs, proof-assistant verification or a completion finding on Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v155 statement](../../claims/Yin_C_G0917_v155.md#statement) | Entire fixed candidate including the introductory comparison, all quantifiers, (1)–(5), simultaneous window, two families, limiting regimes, and the further assertions through line 479. |
| [Finding](#finding) | [v155 seed](../../claims/Yin_C_G0917_v155.md#seed) | (6), prefix, remainder, all signs, constants, simple trace roots and exterior interval. |
| [Finding](#finding) | [v155 grids](../../claims/Yin_C_G0917_v155.md#units) | All divisor grids, units, cyclic quotient, signed determinants, complete power fibers and exact transfer. |
| [Finding](#finding) | [v155 sampling](../../claims/Yin_C_G0917_v155.md#sampling) | Interpolation, first harmonic, permutation, positive part, carry loss, scale and determinant densities. |
| [Finding](#finding) | [v155 remainder](../../claims/Yin_C_G0917_v155.md#remainder) | (7)–(8), endpoints, triangular integral coordinates, dimensions and free coefficients. |
| [Finding](#finding) | [v155 perturbation](../../claims/Yin_C_G0917_v155.md#perturbation) | Full repeated multiplicities, limiting inverse, simultaneous mesh, every sufficiently large prime, finite factor exclusion, denominator, signature and all positive powers. |
| [Finding](#finding) | [v155 restricted](../../claims/Yin_C_G0917_v155.md#restricted) | (9), all linked corrections with fewer than \(s\) occupied indices, first coefficient, reflection, both constants in the radial comparison and both bounds of (4). |
| [Finding](#finding) | [v155 unrestricted](../../claims/Yin_C_G0917_v155.md#unrestricted) | Single admissible correction, exact center cancellation, upper semicontinuity at common zeros, all frequencies and both bounds of (5). |
| [Finding](#finding) | [v155 integral matching](../../claims/Yin_C_G0917_v155.md#integer) | Gcd, disjoint added traces, signs, all sufficiently large integral parameters, degree, measure and identical matrix observations only. |
| [Finding](#finding) | [v155 global denominator](../../claims/Yin_C_G0917_v155.md#denominator) | Nonvanishing, fixed rational growth, both valuations for all stated large primes, degree drop and primitive normalization. |
| [Finding](#finding) | [v155 recovery](../../claims/Yin_C_G0917_v155.md#recovery) | Full (10), arbitrary least denominator, every prime set of the stated size, characteristic two, the denominator prime, saturated prefix and refined exceptional count. |
| [Finding](#finding) | [v155 sharpness](../../claims/Yin_C_G0917_v155.md#sharpness) | Any prescribed list of size \(g-h-1\), empty case, lift, congruences, resultant divisibility, irreducibility, failure at period one and all quartic values. |
| [Finding](#finding) | [v155 adjacent periods](../../claims/Yin_C_G0917_v155.md#adjacent) | Uniqueness and integrality, cycle endpoints, map, image, largest-fiber comparison, subsequence quantifiers and conditional implication only. |
| [Finding](#finding) | [v152 statement](../../claims/Yin_C_G0917_v152.md#statement) | Closed cubes, ties, singular values, normalizations and lower half of (1). |
| [Finding](#finding) | [v152 minor bound](../../claims/Yin_C_G0917_v152.md#volume) | Projected cover and Gram determinant with the empty minor. |
| [Finding](#finding) | [v152 transfer](../../claims/Yin_C_G0917_v152.md#transfer) | Shift convention, determinant, (2), full powered list and quotient at an integral remainder. |
| [Finding](#finding) | [v152 grid comparison](../../claims/Yin_C_G0917_v152.md#grid) | (3) and upper bound (4) at the moving period on integral inputs. |
| [Finding](#finding) | [v152 conditional test](../../claims/Yin_C_G0917_v152.md#gap) | Exact shrinking-family and growing-prime requirements at fixed scale constant 3/4. |
| [Finding](#finding) | [v153 trace convention](../../claims/Yin_C_G0917_v153.md#construction) | Initial values, recurrence and trace identity only. |
| [Finding](#finding) | [v153 lift](../../claims/Yin_C_G0917_v153.md#lift) | Both endpoints, integral irreducibility, trace extension and equal fibers, with the last two steps also checked over the rationals. |
| [Finding](#finding) | [v154 fixed growth](../../claims/Yin_C_G0917_v154.md#growth) | First complete-period log estimate only, including its applicability to the fixed monic rational list. |
| [Finding](#finding) | [v111 statement](../../claims/Yin_C_G0917_v111.md#statement) | Linked products in (3) at \(j=p\) and the first divergence in (2) under (1) for the integral conditional test. |
| [Finding](#finding) | [v111 identity](../../claims/Yin_C_G0917_v111.md#identity) | Integer list, depths, signs, interior pole and infinite support at one growing prime. |
| [Finding](#finding) | [v111 omitted terms](../../claims/Yin_C_G0917_v111.md#missing) | Earlier columns through twice the fixed-rank endpoint. |
| [Finding](#finding) | [v111 divergence](../../claims/Yin_C_G0917_v111.md#radial) | Radial budget, common measure, earlier mass and contradiction at the selected rank. |
| [Finding](#finding) | [v111 prime](../../claims/Yin_C_G0917_v111.md#prime) | Growing prime, exponent one, original pair and normalization by \(p\). |
| [Finding](#finding) | [v118 comparison](../../claims/Yin_C_G0917_v118.md#statement) | Different rational obstruction, vanishing prefix and mixed conditions only. |
| [Finding](#finding) | [v118 reflection](../../claims/Yin_C_G0917_v118.md#local) | Exterior difference (9) only, without assuming vanishing of the new full prefix. |
| [Finding](#finding) | [v105 local norm](../../claims/Yin_C_G0917_v105.md#measure) | Separate complex measures, pointwise lower bound and uniformly bounded weighted kernels. |
| [Finding](#finding) | [v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Factorwise (2) extended to rational entries and boundary roots, and (3) for the integral divergence interface. |
| [Finding](#finding) | [v24 radial bound](../../claims/Yin_C_G0917_v24.md#statement) | Both forms of (1), especially the complex version with initial coefficient adjustment and finite integral exponents. |
| [Finding](#finding) | [v24 constants](../../claims/Yin_C_G0917_v24.md#conclusion) | Independence from degree and multiplicity through the scaled first discrepancy and both absorptions. |
| [Finding](#finding) | [C147 v130 coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Signs, common factors, binomial inversion and positive-frequency convention. |
| [Finding](#finding) | [C147 v52 interpolation](../../claims/Yin_C_G0147_v52.md#interpolation) | Both cell errors in (1), including torsion off the grid for the fixed base list. |
| [Finding](#finding) | [C147 v52 convexity](../../claims/Yin_C_G0147_v52.md#convex) | (2) with unit weights on the complete grid for the adjacent-period argument. |
| [Finding](#finding) | [C910 v16 rank](../../claims/Yin_C_G0910_v16.md#rank) | Prefix, trace basis, kernel and joint integral reconstruction at full rank. |
| [Finding](#finding) | [C910 v15 comparison](../../claims/Yin_C_G0910_v15.md#valuation) | Protected orders and the earlier special valuation estimate for comparison only. |
| [Finding](#finding) | [C911 v1 reduction](../../claims/Yin_C_G0911_v1.md#digits) | Passage to reciprocal degree-preserving shrinking unit minima only. |
| [Finding](#finding) | [C231 v1 descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Norm, strict degree decrease and division of total logarithmic measure. |
| [Finding](#finding) | [v95 rank estimate](../../claims/Yin_C_G0917_v95.md#cutoff) | (3)–(4) for earlier column removal with no additional list. |
| [Finding](#finding) | [v110 single measure](../../claims/Yin_C_G0917_v110.md#single) | Fixed depth budget, prime set and retained range of (2) used by v111. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, total logarithm, leading coefficient and boundary roots. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula and initial monomial removal. |
| [Finding](#finding) | [Erd32](../literature/Erd32/Yin_U001.md#erd32-u001) | Existence in the specified integer window. |
| [Finding](#finding) | [Wus02](../literature/Wus02/Yin_U001.md#unit-circle) | Algebraic neutral conjugate, nonvanishing, all positive periods and input-dependent constant. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Reciprocity under the strict product threshold. |
| [Finding](#finding) | [Smy15](../literature/Smy15/Yin_U001.md#smy15-u001) | Lemma 2 attribution for the integral case only. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive classes, divisor factorization and integrality. |
| [Finding](#finding) | [Hun74 factorization](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–13 on primitive integer polynomials and rational factorization. |
| [Finding](#finding) | [Hun74 congruences](../../literature/pdf/Hun74.pdf#page=158) | III.2.26 for the two coprime moduli on each free coefficient. |
| [Finding](#finding) | [Hun74 finite fields](../literature/Hun74/Yin_U006.md#hun74-u006) | Field size for the bound on root orders. |
| [Finding](#finding) | [Con26e](../literature/Con26e/Yin_U001.md#con26e-u001) | Simple-root specialization as attribution for the digit lift. |
| [Finding](#finding) | [Keh25](../../literature/pdf/Keh25.pdf#page=37) | Lemma 3.50 for the nonnegative difference on probability arclength. |
| [Finding](#finding) | [Mas12](../literature/Mas12/readme.md#newton-identity-selected-attribution) | Attribution for the formal prefix recurrence. |
| [Finding](#finding) | [Kra99 via v80](../../claims/Yin_C_G0917_v80.md#determinant) | Square Vandermonde identity modulo the prime power. |
| [Finding](#finding) | [G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted objective and primitive convention for comparison only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure on all nonzero integer polynomials in the conditional implication only. |
