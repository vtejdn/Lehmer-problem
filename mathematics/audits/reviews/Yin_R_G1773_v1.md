---
author: Yin
---

# Independent whole-proof review of simultaneous cyclotomic separation in G0917 v175

<a id="finding"></a>
## Finding on the fixed candidate

**The proof supports the full [statement of G0917 v175](../../claims/Yin_C_G0917_v175.md#statement), including (1), both assertions in (2) and the simultaneous conclusions of G0910 v15.**
I found no mathematical gap or unresolved premise at this scope.
One polynomial for each sufficiently large even degree serves all the specified directions, corrections and grids.
The constants can depend on the fixed data, including \(A\).
This finding is available for a separate decision on the fixed proof.
It makes no adoption or Task decision.

I completed this review for Sheng Yin at 2026-12-13T13:16 UTC as a separate Codex reviewer outside proof development.
The input was the working file through [the transfer argument](../../claims/Yin_C_G0917_v175.md#transfer), SHA-256 `2D3D657448AE207ED983153B4183F108E04AA8110CDF96127D5A03502E222871`.
I received the fixed input and scope without proposer discussion or defenses.
I checked the mathematical arguments, dependency premises and source units and formed my findings before consulting the earlier project reviews identified below.
I verified that the text of G0910 v13, v14 and v15 preceding their assessment histories, with LF endings and one final newline, matches the respective hashes recorded in [R1664](Yin_R_G1664_v1.md#finding).
Prior findings cover unchanged inputs only.
The use of a short interval, the new rates and their consequences through the two norm bounds are checked here.

### Fixed data and the continuous construction

Use \(B_0=4B\) in G0910 v13 and v14.
Write \(r_V=\deg V\), so the number of reserved pairs is \(h+r_V+2\) and \(D=d-2-2(h+r_V+2)\).
The independent draws number \(D/2\), each accompanied by its conjugate.
The fixed chart and the density bounds determine the required \(U\) before \(D\) grows.
Subtracting the positive and baseline pair sums from two gives exactly the prescribed real \(q_k\).

For (5) of v13, \(|1-\rho e(t)|^2=(1-\rho)^2+\rho|1-e(t)|^2\) gives integrable domination as \(\rho\uparrow1\), also after a positive integer dilation and shift.
The coefficients at \(\pm k\) of \(f\) are \(-1/(2k)\) for \(k>0\), with zero mean.
Evenness and the moments \(\beta_k/D\) leave one factor \(D^{-1}\) and the minus sign in the quadratic transform.
Möbius inversion sums the full primitive class without averaging.

I checked the two fixed parts of v13 as follows.

* In (7) the coefficient of \(T_{au,b'u}/u\) is \(\sum_{v\mid u}\mu_{\rm ar}(v)=\mathbf1_{u=1}\).
  The absolute row remainder in \(S\) relative to its positive diagonal contribution is at most \(C_0H^3K^{-1/4}\prod_{p\mid W}(p+1)/(p-1)=o(1)\).
  Indeed there are at most \(H^2\) reduced ratios and \(J(g)\le H\), and G0147 v134 (3) bounds the product by \(O(\log^2(2+K))\).
  Symmetry gives strict positive definiteness.
  With \(a,2a\mid W\) for \(a\le J_0\), both \(K^{1/4}-C_0H\) and \(2K^{1/4}-4C_0H\) can exceed \(B_0\).
* For \(m=\max(a,b')\) and conductor \(r\), if \(ar,b'r\mid W\), the difference in (8) counts the indices \(j\le H\) with \(j/(j,\gcd(a,b'))=r\).
  Under these divisibilities the diagonal constant cancels outside \(a=b',r=1\).
  For \(mr\le H\) outside that exception the ratio test holds and \(j=r\gcd(a,b')\) supplies the \(C_0\) margin.
  For larger indices full divisibility gives a nonnegative lower bound, and failure of divisibility forces \(mr>K\) with relative cost \(O((K^{1/4}+C_0H)(mr)^{-9/10})\le s/32\).
  Here \(\tau(r)\ll_\eta r^\eta\) and \(\varphi(r)\ge r/\tau(r)\) follow prime by prime, with \(\eta=1/20\) sufficient.
  For \(mr>H\) the target is at most \(-3s m\varphi(r)/32\).
* For the linear part, divisor inversion gives \(v\sum_j u_{vj}=F_0(v)\).
  The prefix costs at most \(\sum_{i\le h}|q_i|\) by \(|c_r(i)|\le(r,i)\).
  The exponent \(7/10>2/3\) in (9) permits the fixed multiplier before choosing \(K\), and \(3/4+1/20<19/20\) gives (10).
  The coprime representatives exist by the stated congruences, including the trivial class for \(L_0=1\).
  Unit classes project uniformly to every protected order.
  A conductor meeting zero, one or several representatives changes the normalized primitive sum respectively by at most \(0,2\sum|u_j|/J_1,2\sum|u_j|/(P_*-1)\), since in the last case each new frequency misses a prime above \(P_*\).
  The two allowances of \(s/64\) leave the asserted \(s/32\) bound for \(\gamma\), as well as the individual protected values.

### The cluster and a single choice of signs

The central binomial coefficient in G0219 v9 is at least \(4^t/(2t+1)\) with prime-power contributions at most \(2t\) by the valuation floor differences.
It contains the product of primes in \((t,2t]\).
These give the lower prime count and, by dyadic summation of the log products and splitting at \(\sqrt x\), the upper count, both on scale \(x/\log x\).
Thus a sufficiently large fixed \(Q\) works.
Since \(H_*=o(R)\) and \(\log R\sim L\), pigeonholing gives one interval with \(\gg L^{2A+12}\) primes.
This exceeds \(2bN+L_0\) eventually, including at \(A=0\).
Only pairing within classes is needed.

Each \(iq\) has exactly one selected prime factor to exponent one since \(i\le W<R\).
For a pair the quadratic weights \(q/(q+q')\) and \(q'/(q+q')\) sum to one before division by \(N\).
The linear weights after division by the prime cancel, including with the equal protected cosines.
This gives (3) for every sign choice and preserves the prefix.
The largest frequency is at most \(WQR\) for large \(D\), and
\[
 M_*\asymp D\sqrt l/L^{A+6},\qquad
 M_*L/D\asymp\sqrt l/L^{A+5},\qquad
 M_*/R\asymp 1/(L^{A+4}\sqrt l).
\]

All three lists have weights at most \(Q\).
Each real or imaginary coordinate at a mesh point has squared coefficient sum at most \(4Q^2N\) for the independent pair signs.
The \(\cosh\) bound in v13 gives failure probability at most \(2H_*^{-8}\) at \(8Q\sqrt{N\log H_*}\), also valid for a zero sum.
There are \(6bH_*^4\) coordinate tests, so a common choice exists.
After subtracting \(q_0\) the derivative has modulus at most \(4\pi QNH_*\), giving mesh error \(O(QN/H_*^3)=o(1)\).
Restoring the phase at each real argument \(i\cdot t\) with \(i\in\mathcal I\) preserves the modulus.
Thus \(K_\psi=16Q\) suffices for the supremum of each normalized complex sum for large \(D\).

The second and third lists have prefactors \(\sqrt{DR/N}\) and \(\sqrt{D/(RN)}/i\) respectively, apart from the fixed vector entries.
As \(\log H_*\sim(2A+13)l\), the two real sums are \(O(Dl/L)=o(D)\) and \(O(L)\).
Adding the fixed part and using cosine orthogonality gives a probability density in \([1/2,3/2]\) with the required moments and \(\|P_w\|_\infty=O(L)\).
The first list remains available for every direction with these same signs.

### All dilations, powers and orders

If a dilation \(v\) has no selected prime factor, \(vk=iq\) gives \(v\mid i\) and \(k=(i/v)q\).
Grouping over the primes gives exact cancellation in the linear sum.
Otherwise any hit forces \(v\) to have just one selected factor to exponent one and allows at most \(|\mathcal I|\) values of \(k\).
For \(q^e\Vert r\), \(e\ge1\),
\[
 \frac{\tau(r)}{\varphi(r)}
 =\frac{e+1}{q^{e-1}(q-1)}
   \frac{\tau(r/q^e)}{\varphi(r/q^e)}
 \ll q^{-1},
\]
because \((e+1)/2^{e-1}\le2\) and the remaining ratio is bounded.
Thus the added primitive linear error is zero unless \(r\) has a selected factor, and then its ratio to \(\varphi(r)\) is \(O(M_*/R)=o(1)\).
This fits the remaining \(s/32\) in v13 (2).

At each \(v\mid r\), put \(a_1=av,\ b_1=b'v\).
If neither contains a selected prime, a high frequency forces its label into \(k\), excluding the fixed support from the other factor.
Two high frequencies must have the same label.
Writing \(k=iq\) and using (3) gives \(\sum_i S_{a_1i,b_1i}/i=T_{a_1,b_1}\) plus the separate product sum from \(\gamma\) alone of size at most \(D^{-1}\sum_j\gamma_j^2\).
If either contains a selected prime, the target entry is zero and the bounded number of hits costs \(O(M_*^2/D)=O(R/N)\), even for different labels or a mixed term.
Such a hit entails \(m>R\) or a selected divisor of \(r\).
In either case \(\tau(r)/(m\varphi(r))\ll1/R\).
Summing the two error types gives \(O(D^{-1}+N^{-1})\) relative to \(m\varphi(r)\), including when only the dilation introduces the prime.
This preserves both matrix margins above.
Every fixed pair eventually has just the \(O(D^{-1})\) remainder before transformation.

At \(a=b',r=1\) the bound is \(O(1+a/N)\).
For \(a=q\) on a pair assigned to a nonzero vector the diagonal entry \(T^{(D)}_{q,q}\) is exactly
\[
 \frac{q^2}{N(q+q')}\sum_{i\mid W}\frac{(v_\alpha)_i^2}{i}\asymp R/N .
\]
Its ratio to \(q^{2/3}\) grows like \(R^{1/3}/N\), which tends to infinity.
For any nonzero coordinate of this vector, \(|\beta_{iq}|\asymp M_*\) also exceeds \(D^{3/4}\) by an unbounded factor.
Neither old bound is available in general.
The harmonic sum in v13 (14) now gives \(O(M_*L/D)=o(1)\) uniformly in the positive dilation, shift and \(0\le\rho\le1\).
The following checks account for the uses of those rates.

### Sampling, interpolation and the changed margins

* The signed cells have masses \(1/D\) and lengths in \([2/(3D),2/D]\).
  Their oscillations give v14 (6), and independence of the positive representatives gives variance \(O(k^2/D)\) for each fixed prefix sum.
  For \(k\ge D/20\) the phase density is \(O(1+D/k)\).
  For smaller \(k\) one subtracts \(\log(k/D)\) on \(O(k)\) near cells and sums oscillation powers \(O(j^{-p})\) over \(O(k)\) cells per distance layer \(j\) for \(2\le p\le16\).
  The centered sixteenth moment has at most eight distinct indices in a surviving term, hence is \(O(k^8)\).
  The \(k^{5/8}\) threshold costs \(O(C_2^{-16}k^{-2})\), summable for all \(k\).
  The finite protected shifts use \(k=1\).
* In the \(d^{100}\) box, \(O(d^{402})\) distances with phase density \(O(D)\) cost \(O(d^{-597})\) in clipping failures.
  Retained zero slopes have nonidentity rotations at distance \(\gg 1/r\).
  The count \(O(Dv+b')\) in an arc of radius \(v\) follows from the lengths and number of preimage intervals.
  The near terms and doubling shells then cost \(O(m\log d)\) per changed sample, using the crude \(O(D\log d)\) when \(m\ge D/40\).
  The \(d^{3/4}m\log d\) deviation in v14 (9) comes from the sum of squared conditional widths \(O(Dm^2\log^2 d)\).
  Its tail \(2\exp(-c'\sqrt d)\) covers \(O(d^{400})\) tests independently of the size of \(\beta\).
  Clipping increases the expectation, the direction needed for this lower bound.
* Independent copies give \(DG_w\) after primitive summation.
  For nonzero common-index slopes the averaged density is at most three and the conditional copy costs \(O(\log d)\).
  Splitting at \(\eta=\sqrt{m/D}\) costs \(O(\eta\log d+m/(D\eta))=o(1)\) for \(m\le d^{1/4}\), and \(O(\log d)=o(m)\) suffices above.
  At zero slope for \(r>1\), the cost per twist is \(O(rm/D)\) when \(r,m\le d^{1/4}\).
  Otherwise the true primitive sum is nonnegative and the copy costs \(O(\tau(r)\log d)=o(m\varphi(r))\).
  At \(r=1,a=b'\) exactly \(D\) omitted copies give the gain \(D\log(D/(4\pi a))\) for \(a\le d^{1/4}\), with loss at most \(D\log2\) above.
  Division by \(d\) yields (10).
* Multiplication by \(V\) turns a row relation on \(h+r_V\) chart columns into a polynomial of smaller degree vanishing at all these distinct nodes.
  Evaluation at the poles and the distinct derivative degrees force zero coefficients.
  The two-coordinate transition Jacobians are ratios of nonzero full determinants on a compact set, giving uniformly bounded conditional densities also for the angles.
  At the protected traces the fixed factors times \(e^{U-C_3}\) dominate the fixed Vandermonde rounding error in the class \(1\bmod r_0\).
  Signs persist, so the chart solves the actual evaluation equations and the trace prefix together.
  The additional finite separations cost \(o(1)\), and a sufficiently small \(c_4\) gives the reserved \(c_4 k^{-2}\) distances by summability.
  The three failure budgets below \(1/10\) and the vanishing errors allow one sample.
* In the single sum the reserved and positive root errors \(O_s(\tau(r)\log(2r))\) and the \(C_2r^{5/8}\tau(r)\) term fit \(Ur^{2/3}\) since \(5/8+1/48<2/3\).
  All constants needed to choose \(U\) precede the density.
  The positive pair contributes the main \(s\varphi(r)\), leaving at least \(2B_0+(15s/16)\varphi(r)\).
  In (11) and the positive-root remainders, the new unnormalized term \(M_*L=o(D)\) still gives \(o(dm)\) per rotation together with the variation and clipping errors \(O_s(m\log d+Dd^{-1000})\).
  The remaining boundedly many comparisons cost \(O_s(m+\log d)\) per rotation as a lower error.
  In (12), outside the exception, the coefficients before \(D/d\) are at least \(2\) on \(B_0+\log(2mr)\) and \(7s/8\) on \(m\varphi(r)\).
  These leave \(3/2\) and \(s/2\) after the uniform errors.
  On the diagonal, choose a fixed cutoff so the constant loss and \(\tfrac32(B_0+\log(2a))\) together are at most \(sa/2\) above it.
  Then take \(D\) large so the loss proportional to \(a/N\) is at most \(sa/4\).
  The \(2as\) term suffices there even after \(D/d\) and \(o(a)\), and the omitted-copy gain diverges uniformly on the remaining finite set.

### Approximation, arithmetic and energy

Clipping at \(E\log d\) in absolute depth costs \(O_E(\log d+Dd^{-E})\) by variation and the logarithmic tail.
Together with \(P_w=O(L)\) this gives the upper and separated lower bounds of v14 (4), including \(E=1000,2001\).
The sampled discrepancy has total mass zero and bounded cumulative mass since complete cells contribute zero.
Integration by parts and orthogonality bound the sum of squared Fourier errors divided by \(k^2\) by \(4\pi^2\) times the squared norm of that cumulative function.
The bounded number of additional reflected roots contributes \(O(1)\) in the same weighted norm, proving v175 (4).

Power sums equal to two through \(h\) give the leading block of \(z^{d-2}(z-1)^2\) by expansion at infinity.
The trace lift, monic division by the integral protected polynomial \(V\) and passage to \(1,C_1,C_2,\ldots\) preserve integrality of this block by triangularity.
With \(g=d/2\) and \(g-r_V>h\), a free constant remains.
For fixed \(r_0\ne\ell\), GS20-U001 gives the irreducible reduction for each large \(g\).
The main term in \(g\) times the count is \(r_0^g/(r_0^h\Phi(\bar V))\) with \(\Phi\) the unit group size.
The nonprincipal error is at most \((h+r_V-1)r_0^{g/2}\), including omitted Euler factors of reciprocal modulus one, and proper powers cost at most \(2r_0^{g/2}\).
The principal finite correction is bounded.
The varying prefix and residue one are compatible even for repeated factors of \(\bar V\).

Denote the mesh exponent by \(A_{\rm mesh}>C_{2001}+2\), chosen after the cost exponent \(A\) and the circle bound are fixed.
With \(b_0=\lceil(A_{\rm mesh}+4)\log d/\log\ell\rceil\), \(J=2b_0+1\), the free coefficient spacing \(r_0\ell^{-b_0}\) and final \(r_0\ell^{-J}\) change give uniform trace error \(O(d\ell^{-b_0}+\ell^{-J})\le d^{-A_{\rm mesh}}\) on \([-2,2]\).
The reduction is unchanged, and the roots of the monic trace polynomial are integral at \(r_0\).
Any rational monic factorization would therefore reduce with both degrees intact, contradicting irreducibility.
At angular endpoints \(d^{-2000}\) from the upper neutral roots, all chord distances are at least \(d^{-2001}\) by the \(d^{-1000}\) separations.
The preserved sign changes locate \(g-1\) real trace roots in disjoint intervals.
The fixed sum of trace roots puts the last at \(2\cosh s+O(d^{-1999})>2\), so \(\sigma=\log\lambda_P=s+O_s(d^{-1999})\).
A negative quadratic discriminant at an interior real embedding doubles the degree.
In \(x^a=\xi y^{b'}\) a field embedding sending \(x\) to the sole exterior root forces \(y\) there too, hence \(x=y,\ a=b',\ \xi=1\).
This gives all-power degree preservation and excludes torsion.

In the finite box the neutral distances change by at most \(2d^{-1900}\), hence their logs by \(O(d^{-900})\).
For unequal radii the ratio is at most \(e^{-s/2}\), giving error \(O_s(md^{-1999})\) after accounting for the extracted radius.
Equal positive radii have fixed angular factor or the omitted diagonal.
Even \(d^{102}\) terms cost \(o(1)\), preserving the finite bounds.

The \(Y^{r_V}\) coefficient of the last adjustment has valuation \(-J<-b_0\), and the lift preserves the exact denominator by its integral triangular inverse.
The circle supremum controls every coefficient and \(\ell^J\le\ell^3 d^{2A_{\rm mesh}+8}\).
Protected values equal \(\zeta^g U_0(\zeta+\zeta^{-1})\).
For larger orders each trace difference factors into two nonzero differences of roots of unity divided by a unit.
For either difference, a nonzero valuation requires an \(\ell\)-power quotient order \(\ell^j\), with valuation \(1/\varphi(\ell^j)\) by the geometric sum and \(\Phi_{\ell^j}(1)=\ell\).
Thus the valuation of \(V\) at that trace is at most \(2r_V/(\ell-1)<J-b_0\) eventually, including at \(\ell=2\).
The last adjustment dominates at every such point, giving v15 (3) after primitive summation.

The primitive minimum \(\ell^J P\) has content one and total log measure \(J\log\ell+\sigma\).
Its absolute root height is this quantity divided by \(d\).
In v15 (6) the at most three algebraic arguments, drawn from the neutral roots and \(-1\), generate a field of degree at most \(d^2\).
Their modified heights are \(O(1)\), and angle reduction gives integer coefficients of size \(O(mv)\), hence modified form height \(O(\log(2mv))\).
The form is nonzero by the embedding argument, except for the separately handled identical powered root.
The Wus02 constant is \(O(d^{10}\log(2d))\), sufficient by the chord inequality for \(O(d^{18}\log(2mv))\) on the absolute log distance.
Primitive inversion and the ordered count divided by \(d\) cost \(O(d^{19}\tau(r)\log(2mr))\).
Equal powered roots contribute \(\log\Phi_r(1)\ge0\) for \(r>1\) after radius extraction.
Unequal radii cost \(O_s(\tau(r))\) per residual primitive sum.
The extracted main coefficient relative to \(m\varphi(r)\) is at least \((1-6/d)\sigma\).
For \(mr>d^{100}\) the relative error is \(O_s(d^{-71}\log d)\) using \(\tau(r)^2/(mr)\ll(mr)^{-9/10}\), and \(B+\log(2mr)=o(m\varphi(r))\).
The single sum uses \(m=1\) with main term \(\sigma\varphi(r)\).
This covers every index outside the finite comparisons with room for \(s/8\).

On \(k\le T_d=\lfloor d/\sqrt{\log d}\rfloor\) the density support is complete since \(WQR=o(T_d)\).
For fixed \(a\), (4) costs \(O(a^2 T_d/d)=o(1)\) in squared norm with weights \(1/(dk)\) at \(ak\).
The matched-root error \(O_s(akd^{-1999})\) costs \(O_s(a^2d^{-3998}T_d^2/d)=o(1)\) there.
Cauchy–Schwarz and \(D/d\to1\) preserve the fixed-pair limits.
Damping tends uniformly to one on the prefix for both list sizes.
Their limits are \(T_{aa}\ge4B\) and \((T_{aa}+2T_{a,2a}+T_{2a,2a})/2\ge2B\) through \(J_0\), proving v15 (2) also for the full nonnegative sums.
For v175 (5) the squared error with weights \(1/k^2\) is \(O_s(a^2+a^2 QRd^{-3998})\), uniformly bounded through \(J_0\).

The other v15 comparisons retain their scope.
The prime floor follows numerically from \(p^{1+v_p(a)}\le pa\), and the union comparison for odd \(p\) uses four distinct-power comparisons with factor \(1/2\).
In v15 (8) the diagonal product \(q^d\) accounts for the subtraction of \(\log q\) since the product of root moduli is one.
The term at order \(q\) alone exceeds \(\log q\).
The powered single products use the simple roots of orders \(j\) with \(j/(j,a)=n\).
The powering congruences use local integrality away from \(\ell\).
The separate detection test still follows since the orders coprime to a denominator prime in \((T/2,T]\) have totient sum \(\gg T^2\) by \(\sum_{j\le T}j/\varphi(j)\ll T\) and Cauchy–Schwarz.
Their roots remain distinct under reduction, impossible for the nonzero reduction of the cleared polynomial once that count exceeds \(d\).
These facts give no uniformity as the fixed data change.

### Dual lower bound and constants

Put \(Z_*=\sqrt{N\log H_*}\) and \(\delta=\sqrt{\lambda_{\min}(S)/b}>0\).
The zero extension of each unit vector has quadratic form at least \(\lambda_{\min}(S)\), so some vector has \(|\lambda\cdot v_\alpha|\ge\delta\).
Only this choice of test need vary.
For a base \(x^a\), reflection replaces an exterior base by \(1/\overline{x^a}\) and adds \(a\log^+|x|\) to the logarithm.
The positive Fourier coefficient of the sum is \(-b_{ak}(P)/(2k)\) by the radial limit.
Conjugation invariance doubles this for the cosine coefficient.
This factor calculation uses no integer-coefficient hypothesis from G0917 v26.
The test's cosine coefficient vector has norm at most \(Q\sqrt{2N}/Z_*\).
By (5) and \(\sum_a|\lambda_a|\le\sqrt{J_0}\), replacement of the moments costs \(O(1/\sqrt{\log H_*})\), in particular \(O(1)\).

Since \(\gamma_{aq}=0\), each of the two test signs multiplies the matching sign in the moment, so both products have the same sign.
The cosine pairing contributes \(1/2\).
Thus the leading term is
\[
 -\frac{\sqrt{D/N}}{2Z_*}(\lambda\cdot v_\alpha)
       \sum_{\rm pairs}\frac{\sqrt{q+q'}}{R}.
\]
The sum has \(N\) pairs, each with \(q+q'>2R\), so the magnitude of the leading term is at least
\[
 \delta\sqrt{\frac{D}{2R\log H_*}}
 \sim \frac{\delta L_d}{\sqrt{2(2A+13)}\,l_d}.
\]

At frequency \(q\), \(f(vt)\) contributes only for \(v=1,q\).
For \(v=1\) the two values after weighting are opposite with magnitude \(1/R\) before normalization, and the same Möbius coefficient multiplies both.
For \(v=q\mid m\) the absolute cosine coefficient is one before the Möbius weight.
If \(k\) distinct selected primes of this vector divide \(m\), including either member of each pair, the pairing costs at most \(Qk/(2Z_*)\).
For \(k\ge1\), \(\varphi(m)\ge(R-1)^k\ge k(R-1)\) for large \(R\).
For \(k=0\) the pairing vanishes, including at \(m=1\).
Consequently
\[
 |\langle\psi_\alpha,V_u\rangle|
 \le \frac{Q D(u)}{RZ_*},\qquad
 \frac{dL_d^A}{RZ_*}=O(L^{-3}l^{-3/2}).
\]
This covers arbitrary finite support and real signs, with no bound on the largest conductor.
Dividing by \(K_\psi\) and allowing half the limiting lower coefficient for errors, one permissible constant in (1) and (2) is
\[
 c_1=\frac{\delta}{2K_\psi\sqrt{2(2A+13)}}.
\]

### Complete grids

For \(a\le J_0\) and \(cd\le n\le CdL_d^A\), every \(a\)-th root of a grid point has order dividing \(an<d^{100}\) eventually.
It has distance at least \(d^{-1000}\) from every neutral root of \(P_0\).
The total change of the neutral logarithms there is \(O(d\cdot d^{-2000}/d^{-1000})=O(d^{-999})\).
The two positive roots stay away from the circle.
The separated bound and supremum for \(P_0\), reciprocity \(F_1=P\) and \(\prod_{w^a=z}(1-xw)=1-x^az\) give the asserted \(O(L_d)\) pointwise bound.

The grid product for \(F_a\) has log \(\sum_{j\mid an}R_j(P)\ge0\) by v15 (1).
An occupied \(m\) is allowed exactly when \(m\nmid n\), so its cyclotomic product is the absolute value of a nonzero integer resultant.
Distinct orders have disjoint primitive root sets, giving the stated reduced degree cost for integral exponents.
All circle singularities are integrable, and none of these logs is singular on the allowed grid.

For each individual polynomial of degree \(t\) and logarithmic measure \(\mu\), write its log as \(\mu+\sum k_b\) after reflection.
The grid product gives \(\sum_b\log|1-b^n|\ge-n\mu\) with each summand at most \(\log2\).
Thus the sum of negative parts is at most \(t\log2+n\mu\).
I checked the affine part of G0147 v52 (1), including the explicit constant in [R1751](Yin_R_G1751_v1.md#finding).
With \(h_n=1/n\), subtracting \(\log(1-|b|+h_n)\) on the at most four cells meeting the \(h_n\)-neighborhood of the singular angle gives integrated cost at most \(h_n(9+\log^-|1-b^n|)\) per cell.
Indeed the centered kernel costs at most \(6h_n\) by integrating the scaled logarithm, and the endpoint bound uses \(|1-b^n|\le n|1-b e(y)|\) at grid nodes.
At minimum distance in \([jh_n,(j+1)h_n)\) the second derivative is bounded by \(16\pi^2/(jh_n)^2\).
At most four cells per layer and the affine error factor \(h_n^2/8\) give a further \(8\pi^2 h_n\sum_{j\ge1}j^{-2}\).
Hence \(200(\mu+(1+\log2)t/n)\) bounds the integrated error for the polynomial.

Use \((t,\mu)=(d,a\sigma)\) and \((\varphi(m),0)\) separately and sum with absolute weights.
Affine interpolation is linear, and convexity of absolute value gives integrated weight \(1/n\) to each sampled endpoint.
Thus the sample norm is at least the circle norm minus the summed errors.
Since \(\sigma<1\) eventually, a sufficient choice is
\[
 C_1=1+200\left[J_0^{3/2}+(1+\log2)(\sqrt{J_0}/c+1)\right].
\]
Even if the grid sentence is read for all allowed finite \(u\), retaining \(Q D(u)/(K_\psi RZ_*)\) in the circle estimate costs at most \(D(u)/n\) eventually because \(n/(RZ_*)=o(1)\) uniformly.
The extra one in \(C_1\) covers this reading.
The bound grows on the stated \(D(u)=O(n)\) range for each fixed implied constant.
For larger corrections the right side may be negative.
No integer resultant of a real-weighted correction and no comparison of a single primitive orbit with Haar measure enter this argument.

### Source sufficiency and limits

The recorded source identifications and applicability checks suffice for these uses.
I compared the fixed parts and the unchanged sampling and arithmetic arguments with [R1662](Yin_R_G1662_v1.md#finding), [R1663](Yin_R_G1663_v1.md#finding) and [R1664](Yin_R_G1664_v1.md#finding) after my own checks.
I used R1662's recorded checks of Hungerford III.2.26 and Tóth v2, p. 1, (1)–(2) for the congruences and Ramanujan sum convention.
For the matrix product, Ked07 Theorem 4 at modulus one and exponent three gives \(\sum_{p\le K}1/p=\log\log K+O(1)\) by partial summation.
Summing \(2/p+O(p^{-2})\) gives the required squared logarithm.
The elementary interval, divisor and product checks agree with [R1457](Yin_R_G1457_v1.md#finding), [R1257](Yin_R_G1257_v1.md#finding) and [R1387](Yin_R_G1387_v1.md#finding) at those interfaces.

I used R1663's source checks for Taylor Theorem 1 on the open chart, Hunter Theorem 1.38 for its inverse transitions and Zhao Theorem 9.1.1 for bounded differences.
The [bibliography](../../literature/references.bib) now includes TayInv, Hun09 and Zha22.
Hoe63 Theorem 2 gives the sign exponent with widths twice the absolute coefficients.
Its endpoint estimate (4.15)–(4.16) applies conditionally at each sampling reveal, with no independence assumption on martingale increments.
I accept the inputs of GS20 §2.1, Wus02 §5 and the Smy08 height normalization at the statement scopes of their source units and R1664.
I checked the counting, height and distance deductions above.
I relied on recorded source inspections and did not re-audit the general external proofs.

The factor calculation agrees with [R1545](Yin_R_G1545_v1.md#finding) and [R1483](Yin_R_G1483_v1.md#finding), and the complete-grid calculation with [R1304](Yin_R_G1304_v1.md#finding) and R1751.
G0917 v167 motivates the cost convention only.
Neither its integer-polynomial assumptions nor its transfer criterion supply a premise here.
The rational examples carry the extra \(J\log\ell\) on clearing denominators and fail integrality above the protected orders.
This review makes no inference of the same separation for algebraic units, no claim of uniform convergence at moving powers, and no resolution of [Yin's unrestricted Task](../../tasks/Yin_T_G0001_v1.md#contract) or the [common contract](../../tasks/Yin_T_G0002_v1.md#contract).
It covers a mathematical proof in prose, with no proof-assistant verification or coverage of subsequent changes.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [G0917 v175 statement](../../claims/Yin_C_G0917_v175.md#statement) | All fixed data, degree and common-choice quantifiers, definitions, (1), both parts of (2), constants, cost, integrality and limitations. |
| [Finding](#finding) | [Cluster](../../claims/Yin_C_G0917_v175.md#cluster) | Parameter order, short interval, disjoint pairs, protected congruences, (3), prefix, support and coefficient size. |
| [Finding](#finding) | [Signs](../../claims/Yin_C_G0917_v175.md#signs) | Three weight lists, one common mesh, phase removal, derivatives, density and potential. |
| [Finding](#finding) | [Primitive comparisons](../../claims/Yin_C_G0917_v175.md#weights) | Every power, dilation and order, both transforms, exceptional diagonal, fixed limits and normalized radial estimate. |
| [Finding](#finding) | [Sampling and approximation](../../claims/Yin_C_G0917_v175.md#sampling) | All changed rates through the real and rational constructions, (4)–(5) and the uniform grid maximum. |
| [Finding](#finding) | [Dual test](../../claims/Yin_C_G0917_v175.md#dual) | Direction selection, cosine normalization, perturbation error, pair signs, totient cost and uniform lower constant. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0917_v175.md#transfer) | Both products, reflection, interpolation, real signs, direction of comparison and degree dependence. |
| [Finding](#finding) | [G0910 v13 notation](../../claims/Yin_C_G0910_v13.md#notation) | Probability length, logarithmic kernels, primitive expansion and integral normalizations. |
| [Finding](#finding) | [Density estimates](../../claims/Yin_C_G0910_v13.md#statement) | Required parts of (1)–(4) with the changed maximum and diagonal bounds distinguished. |
| [Finding](#finding) | [Transforms](../../claims/Yin_C_G0910_v13.md#identities) | Radial limit, Fourier factors, primitive differences and arithmetic estimates. |
| [Finding](#finding) | [Matrix](../../claims/Yin_C_G0910_v13.md#matrix) | (6)–(8), strict positivity, inversion, both divisibility cases and energy margins at four times the input. |
| [Finding](#finding) | [Fixed part](../../claims/Yin_C_G0910_v13.md#linear) | Exact prefix, protected points, all primitive sums and remaining slack. |
| [Finding](#finding) | [Original pairing](../../claims/Yin_C_G0910_v13.md#realization) | Paired weights, grouping and comparison after (13) with the new error bounds. |
| [Finding](#finding) | [Sign tail](../../claims/Yin_C_G0910_v13.md#signs) | Independent signs and squared coefficients, with a different mesh here. |
| [Finding](#finding) | [Dilations](../../claims/Yin_C_G0910_v13.md#uniform) | Harmonic estimate behind (14) for every shift, dilation and radius. |
| [Finding](#finding) | [G0910 v14 products](../../claims/Yin_C_G0910_v14.md#products) | Ordered pairs, diagonal convention, sum over all primitive rotations and trace nodes. |
| [Finding](#finding) | [Real list](../../claims/Yin_C_G0910_v14.md#statement) | Simultaneous (2)–(5), both separation assertions and the input to v15. |
| [Finding](#finding) | [Reserved coordinates](../../claims/Yin_C_G0910_v14.md#coordinates) | Invertibility and uniform one- and two-coordinate densities. |
| [Finding](#finding) | [Cells](../../claims/Yin_C_G0910_v14.md#sample) | Fixed targets, independent pairs, oscillations and variance. |
| [Finding](#finding) | [Single sums](../../claims/Yin_C_G0910_v14.md#single) | Centered moments and countably many frequencies in (7)–(8). |
| [Finding](#finding) | [Double sums](../../claims/Yin_C_G0910_v14.md#pairs) | Clipping, finite tests and concentration exponent in (9). |
| [Finding](#finding) | [Same cell](../../claims/Yin_C_G0910_v14.md#same-cell) | All slopes, rotations and omitted copies in (10). |
| [Finding](#finding) | [Exact equations](../../claims/Yin_C_G0910_v14.md#interpolation) | Lattice rounding, signed values, prefix and conditional separations. |
| [Finding](#finding) | [Margins](../../claims/Yin_C_G0910_v14.md#margins) | All single orders, modified (11) in both uses and (12) in both diagonal regimes. |
| [Finding](#finding) | [Potential and moments](../../claims/Yin_C_G0910_v14.md#potential) | Clipping depths, cumulative discrepancy, (13) and fixed-pair limits. |
| [Finding](#finding) | [G0910 v15 statement](../../claims/Yin_C_G0910_v15.md#statement) | All conclusions on the same polynomial, including (1)–(3), both energy normalizations and coefficient bounds. |
| [Finding](#finding) | [Rational mesh](../../claims/Yin_C_G0910_v15.md#mesh) | Prefix, reduction, trace precision and free coefficients. |
| [Finding](#finding) | [Roots](../../claims/Yin_C_G0910_v15.md#roots) | Lift, degree of all powers, noncoincidence and finite perturbation errors. |
| [Finding](#finding) | [Valuation](../../claims/Yin_C_G0910_v15.md#valuation) | Content, denominator, protected evaluations and every higher order. |
| [Finding](#finding) | [Large comparisons](../../claims/Yin_C_G0910_v15.md#large) | Heights, logarithmic forms, primitive losses and coverage beyond the box. |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0910_v15.md#energy) | Matched moments, damping, prefix and both list sizes. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0910_v15.md#consequences) | Numerical floors, rotations, powered products and arithmetic limits. |
| [Finding](#finding) | [Finite detection](../../claims/Yin_C_G0910_v15.md#detection) | Individual evaluation criterion independent of the changed construction. |
| [Finding](#finding) | [G0219 v9](../../claims/Yin_C_G0219_v9.md#selection) | Opening fixed-ratio prime supply only. |
| [Finding](#finding) | [G0147 v7](../../claims/Yin_C_G0147_v7.md#sampling) | Primitive sums, arbitrary divisor exponent and mean reciprocal totient ratio. |
| [Finding](#finding) | [G0147 v134](../../claims/Yin_C_G0147_v134.md#divisibility) | Product bound (3) on the primes dividing the fixed least common multiple. |
| [Finding](#finding) | [G0926 v18](../../claims/Yin_C_G0926_v18.md#energy) | Reflection and smoothed energy for finite lists. |
| [Finding](#finding) | [G0917 v26](../../claims/Yin_C_G0917_v26.md#reflection) | Factorwise Fourier calculation in (2) without its arithmetic hypotheses. |
| [Finding](#finding) | [G0909 v7](../../claims/Yin_C_G0909_v7.md#coefficients) | Reflected base and positive frequency convention. |
| [Finding](#finding) | [G0147 v52](../../claims/Yin_C_G0147_v52.md#interpolation) | Affine part of (1) on an unrotated complete grid with nonvanishing there. |
| [Finding](#finding) | [G0917 v152](../../claims/Yin_C_G0917_v152.md#grid) | Reflected product estimate behind (3) with the lower bound verified separately for each log. |
| [Finding](#finding) | [G0917 v167](../../claims/Yin_C_G0917_v167.md#correction) | Degree after cancellation and grid admissibility as comparison only. |
| [Finding](#finding) | [Bell](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive root sets, integral factors and value at one. |
| [Finding](#finding) | [Kedlaya](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Modulus one and exponent three for the prime product. |
| [Finding](#finding) | [Hoeffding](../literature/Hoe63/Yin_U001.md#independent-sum) | Sign tail attribution and conditional exponential moment. |
| [Finding](#finding) | [Hayes characters](../literature/GS20/Yin_U001.md#hayes-characters) | Fixed modulus and the imprimitive estimate. |
| [Finding](#finding) | [Prescribed reduction](../literature/GS20/Yin_U001.md#prescribed-irreducibles) | Every large degree, changing prefix and residue one. |
| [Finding](#finding) | [Modified heights](../literature/Wus02/Yin_U001.md#logarithmic-form) | Nonzero forms with at most three arguments and explicit degree dependence. |
| [Finding](#finding) | [Absolute height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive leading coefficient and division by degree. |
| [Finding](#finding) | [R1662](Yin_R_G1662_v1.md#finding) | Fixed density inputs and recorded arithmetic attributions. |
| [Finding](#finding) | [R1663](Yin_R_G1663_v1.md#finding) | Unchanged sampling arguments and classical chart and concentration sources. |
| [Finding](#finding) | [R1664](Yin_R_G1664_v1.md#finding) | Prior proof texts, arithmetic transfer and external theorem scope. |
| [Finding](#finding) | [R1751](Yin_R_G1751_v1.md#finding) | Explicit affine error constant and the nonnegative grid product interface. |
