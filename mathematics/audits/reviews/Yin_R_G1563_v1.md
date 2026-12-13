---
author: Yin
---

# Independent whole-proof review of the unrotated difference at a fixed positive measure window

## Finding

**I recommend acceptance of [C0917 v41](../../claims/Yin_C_G0917_v41.md#statement) for (2), (3) and (4) with the stated hypotheses.**
I found no mathematical gap in the proof, including the uniformity in the power, the number of exterior occurrences and the cyclotomic corrections.
At the first dyadic crossing the normalized infimum tends to infinity for each fixed \(0<u<(\log2)/48\).
The argument supplies no opposing upper bound and leaves both alternatives of the [unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract) in [G0001](../../tasks/Yin_T_G0001_v1.md#contract) open.
This finding makes no adoption or Task decision.

At 2026-12-12T23:33 UTC I completed the review as a separate Codex agent for Yin, the human record author.
I took no part in development or repair and received the fixed input and scope without proposer discussion or defense.
I worked through the complete argument and the needed mathematical premises and formed my findings before comparing the project review findings identified below.
I checked the 13,546-byte working file, lines 1–240, SHA-256 `B8DF463F7550FB4106A957CCCEDEB8EACE957341F5CC008C316DC88AE4A00DCC`.
The proof review is by mathematical reasoning, without proof-assistant verification.
The citation correction in v37, verified below, leaves the proof unchanged.

### Quantifiers and normalization (lines 10–77)

Failure of (2) gives an infinite subsequence with \(m(X-Y)\le C_0 b\) for a single finite \(C_0\ge0\).
The nontorsion divisor makes \(X-Y\ne0\), and integrality makes its total logarithmic measure nonnegative, even with an initial monomial.
Since the two constant terms are one, each \(1-\gamma z\) contributes \(\log^+|\gamma|\) by Jensen, including zero contribution at equality.
Consequently the unsigned sum of the \(u_j\) is exactly \(M=m(X)+m(Y)\).
This counts common factors twice, although their signed contributions cancel.
A zero upper bound can be enlarged to a positive one still strictly below \((\log 2)/8\).
Reversing the lists replaces \(G\) by its integral inverse, reverses the required sign relation and preserves the cost.

Successively removing binomials fixes the negative of the next residual coefficient as \(e_n\in\mathbb Z\).
The formal logarithm uses only finitely many divisors per coefficient, so \(l_n=(\mathcal J e)_n=\sum_{d\mid n} e_{n/d}/d\) and the exponents of \(X/Y\) are \(b e_n\).
Finite support would identify the rational quotient with a finite signed binomial product by equality at zero to all orders.
That would exclude the assumed divisor.
Thus every fixed occupied rank exists even after arbitrarily many cancellations.

### Radial heights and the two Fourier intervals (lines 79–111)

At any endpoint \(n_T\) the count for \(X/Y\) is exactly \(T\).
The two uses of height are compatible.
Writing \(s=1/n_T\) and \(h_s\) for the radial mean of the log maximum, v24 (1) gives
\[
 h_s/b\ll C_0+(1+M_0)(1+T)^2/b .
\]
This allows a bound independent of \(T\) once \(b\) exceeds a threshold depending on \(T\).
The stronger v27 (4) used by v28 also applies, since \(T\le b/\log(2+\log(2+b))\) eventually.
Neither application puts any bound on \(n_T/b\) or on the count through \(2n_T\).

I checked the radial deductions at these inputs.
For \(D_0=X-Y\) the Jensen charge away from zero is \(m(D_0)-\log|[z^{\operatorname{ord}_0 D_0}]D_0|\le m(D_0)\), using a nonzero integer.
The Euclidean log norm has Laplacian divided by \(2\pi\) equal to the normalized spherical area plus the common-zero atoms.
Their weighted mass is at most \(M\).
The central value is \(\tfrac12\log 2\).
Simultaneous substitution \(z\mapsto z^l\) preserves the height at \(s/l\), the charge and the count, and controls depths at least \(1/2\) by comparison at \(1/4\).
The three-value estimate counts distinct preimages of \(0,1,\infty\), each still a zero of \(X,D_0,Y\), respectively.
With area \(S\) and boundary length \(L\) in v20's convention, \(L(r)^2\le8\pi^2rS'(r)\).
Integrating the inequality for \(S'/(S-n)^2\) when the area exceeds the enlarged count \(n\) gives the absolute additive constant on doubled disks.
One may also use enlargement \(3/2\) and bound the count by that in the doubled disk.

In v24, centers charged by \(du\,dx/u\) see a point of depth \(v\) with weight \(O(v)\), also \(\gg v\) in the required interior range.
Between occupied orders the normalized difference vanishes to the next order \(J\).
Schwarz and the factor-three Poisson bound for the negative log modulus of the zero-free denominator give the error \(2e^{-Ju/2}\) off the exceptional centers.
With \(W\) the sum of absolute exponents through the endpoint and \(B=(C(1+T)(1+W))^4\), the exception costs \(O((1+T)(h_s+W)/B)\) in addition to the counted zeros and the bands of cost \(O((1+T)\log(2B))\).
The binomial log difference at depth \(\delta\) has squared norm \(O(n\delta)\) by splitting its harmonic sum at \(1/(n\delta)\).
At \(\delta=2/(Bn_j)\) this gives model cost \(O(W/\sqrt B)\) per interval.
Put \(M_s=m_s(X)+m_s(Y)\le M\).
In v5 the reflected factors cost \(e^{M_s}\) by the quadratic coefficient pairing, and the Fejér mean in the remaining pairing gives at most \(2e^{M_s}(2h_s-M_s)\) for the unmodified pair at that radius.
Applying the bound to the successive modified pairs adds at most \(W_{j-1}\log2\) to their height and no measure from the binomials.
The discrepancy is scaled by at least \(e^{-1}\), giving
\[
 |b e_{n_j}|\le e^{1+M}\big(1+4h_s+4W_{j-1}\log2\big).
\]
Here \(W_{j-1}\) counts the earlier absolute exponents of \(X/Y\).
This controls \(\log(2+W)\) by \(O((1+T)(1+M)+\log(2+h_s))\).
Choosing \(C\) large absorbs the linear height term and the elementary quadratic inequality absorbs \((1+T)\log(2+h_s)\).
Division of the discrepancy estimate by \(b\) also gives a bound on the total absolute exponent mass \(W_T'\) for the root through rank \(T\), allowed to depend on \(T\).

For the v27 route I checked that the scaled reflected product has center modulus at least \(e^{-M}\).
The derivative of the Poisson extension and the distance \(\gg a\) from its boundary give mean \(\log^+(a|zR'/R|)\ll1+M+\log(2+h_s)\) on the comparison circle, \(R=X/Y\).
The slab cutoffs \(a\ge8s\) and \(aJ\ge64(1+M+\log(2+h_s))\) make the error in (12) absorbable.
On the zero-free rectangles the area bound and the harmonic normalization give spherical derivative \(O(1/a)\).
In the cylinder coordinate the logarithmic derivative of a nonzero degree-\(d\) model has square-root mean \(O(\sqrt d)\) by the four signed groups of positive-real-part kernels.
Thus the direction variation and the discarded large-derivative rectangles cost \(O(\sqrt{ad})\) per slab.
The direction is common within a band, so the shared sides cancel in integration by parts.
The outer sides cost \(O(1)\) per band and the holes cost their already charged perimeters.
The zero model needs no direction field.
The model degree is at most the sum of the preceding occupied orders including the current one.
Each order \(n\) therefore costs at most \(\sum_{a\le1/n}\sqrt{an}=O(1)\) over dyadic \(a\).
The remaining height inside the iterated logarithm is absorbed by \(\log(1+\log(1+h_s/(1+T)))\le\varepsilon h_s/(1+T)+O_\varepsilon(1)\).
This confirms the required fixed-rank specialization of v27 independently of the size of the gaps.

For the reflection take \(s=1/N\) now and \(w_s=-2b^{-1}\log|R(e^{-s}e(x))|\).
The log maximum identity and nonnegative radial means give \(\|w_s\|_1\le4h_s/b\).
Undoing the damping gives \(l_n=e^{sn}\widehat w_s(n)+r_n(s)\).
The difference \(r_n-r_n(s)\) for each exterior occurrence has phase \(e(-n\theta_j)\), sign \(\epsilon_j/b\) and integral of \(e^{vn}\) from \(-u_j\) to \(-u_j+2\min(s,u_j)\).
The upper integration endpoint is at most \(s\), also for a crossing exactly at \(s\), and the lengths sum to at most \(2M\).
Poisson probabilities at nonpositive \(v\) and the even exponential cutoff on \([-2,2]\) at scale \(N\) for \(0<v\le s\) give the correction with variation \(O(M/b)\).
Subtracting it gives **one** real even measure through \(2N\) in (6).
A compact continuous symbol with derivative of bounded variation has absolute second differences summing to \(O(1/N)\), hence kernel bounded by \(O(\min(N,1/(N\|x\|^2)))\).
This covers the cusp at zero in both exponential and positive-part cutoffs.

The mass conclusion used from v28 (3) also follows in its cited C0147 v213 (6)–(7) with weights \(\epsilon_j/b\) and with the full unsigned \(M\).
In the notation of v213 the product and two squared reciprocal factors give \(T(0)\ge e^{-M}/16\), with \(L\) bounding both the variation and the individual weights and \(L\ge1\).
The normalized area identity for a primitive follows by \(4n^2\int_0^1 r^{2n-1}\log(1/r)\,dr=1\).
It bounds the two measure terms by one each and the signed derivative terms by two in total using the subsets of weights above each threshold.
The resulting recursion \(\sqrt{\tau}|e_{n_j}|\le4L+2\sum_{l<j}|e_{n_l}|\), \(\sqrt{\tau}=e^{-M}/16\), suffices at fixed rank.
No generator count or weighted quadratic hypothesis for a translated block is required.
Finally the column at \(d\) is the positive-frequency list of \(-2\log|1-e(dx)|\), namely \(1/k\) at \(kd\) and zero elsewhere.
Its uniform square norm follows by the radial Fourier limit and Parseval.
Through \(N\) subtracting the measure in (6) from the sum of these columns with weights \(e_d\) interpolates \(r_n\) at bounded cost.

### Why the deletion in v29 is independent of the tested rank

I checked the finite input in v25 (7) and (9) separately from its small-measure application.
There is no small-measure condition on a finite integral list with bounded interpolation cost.
At its \(t=\lfloor e^{L/32}\rfloor\)-th nonzero entry the divisor inverse through \(t^4\) costs \(O(HL)\), with \(H=1+\|\sigma\|_{\rm TV}\).
The remaining error is at most \(2A/t\) for largest coefficient \(A\), by the quadratic column bound \(2tA\).
The positive octave cutoff has no negative frequencies, and the earlier columns have quadratic cost \(O(A\sqrt{t_{m/2}}L)\).
This supplies the whole one-sided error needed for the nonpositive-spectrum damping in C0147 v210.
With block ratio \(\lceil L^{12}\rceil\) the pairing errors tend to zero uniformly and the number of complete blocks is \(O(H)\).
Six halvings leave \(\log t_{N/64}=L/32-o(L)\) at this finite endpoint.

In the constant region of the cutoff the prime sieve leaves exactly the harmonics with no prime factor below or equal to its threshold.
The random divisibility projections and the degree \(O(L)\) truncation in the retention probability bound the norm of every signed sum of singleton failures by \(O(HL^4)\).
The second and fourth moment estimate therefore bounds their number with witnesses by \(O(H^2L^8)\).
For a maximal coprime family of contributing \(1<d\le t^3\), the witnesses \(n/d\) use the full powers in \(n\) of one prime per divisor.
Covering the contributing divisors by \(O(H^2L^9)\) primes gives error \(O(HL/t^2+H^3L^{11}/Z)\).
Thus \(Z=L^{100},e^{100X_0}\), with \(X_0=L^{1/4}\), gives respectively \(L^{-70},e^{-80X_0}\) as upper bounds for large \(L\), including unoccupied interior frequencies.

For C0147 v211 the energy pairing gives \(E\ge s_0^3/K\) for the interior support of size \(s_0\), with \(\log K\ll H\log L\).
The popular-sum graph in v208 gives \(\gg K^{-5}s_0^3\) walks per chosen difference and \(O(Ks_0)\) possible edge sums.
The resulting bound on the size of the difference set \(O(K^9s_0)\) and minimal growth give doubling \(O(K^{20})\).
The finite transfer uses a prime exceeding four times the frequency range and a Riemann sum at the fixed polynomial.
I checked the Sanders parameters \(\delta=\kappa=1/(128M')\), \(p_*=\lceil500X_0\rceil\), \(M'=C H\log L\).
Intersecting with the interval of width \(N/B^2\), \(B=e^{10000X_0^2}\), costs \(O(\log B)\) in logarithmic covering number and bounded additional dimension.
The total logarithmic cost is
\[
 O\big(\log B+(M')^4\log^5 L+X_0(M')^3\log^3 L\big)=o(L)
 \quad\text{for }H\le X_0/(\log L)^3 .
\]
The translated error \(1/128\) and oscillation \(1/64\) suffice for the \(1/32\) test.
The density bound exceeds \(4^{-p_*}\), so a nonzero rounded value occurs.
The gcd \(h_0\) of the small lifts gives an actual period in the central interval by reordering the signed steps towards the target.
There are \(J=\lfloor N/(100h_0)\rfloor\ge e^{L/40}\) terms available.
Translation of a progression of length at least \(N/(300Bh_0)\) loses at most \(600/B\) in proportion, giving both errors in v211 (11).

Both sieves act on the same polynomial.
For squarefree orders \(d\le e^{X_0}\) in v211 (13), grouping **all** multiples of \(d\) first gives exactly \(d^{-1}\Delta_d u\).
The reciprocal tail beyond \(B\) is \(O(e^{-100X_0}(\log Y)^{\exp(1)})\), \(Y=e^{100X_0}\).
When \(d\nmid k\), splitting modulo \(k\) leaves progressions of step \(h_0\) and the primitive characters average to zero over the common period.
The residual \(O(d e^{-79X_0}\log Y+L^3d^2 B/J)\) is \(o(1/d)\).
For the multiples, completing the mean over \(d\) gives the projections \(I-P_p\) at primes shared with the period and factors \(1-1/p\) at the others.
The fiber entropy sum is bounded by the log support size, hence at most \(L^{11}\) exceptional primes are lost.
Each remaining shared prime costs \(O(L^{-4})\) in relative squared norm.
Thus a value of modulus at least \(1/(2d)\) survives for every selected order.
Their reciprocal sum is \(\gg X_0/\log L\) by excluding squares, the exceptional primes and \(2^{\omega(d)}>L^4\).
The spacing \(e^{-2X_0}\) of reduced fractions costs only \(1+O(e^{4X_0}/J)\) against the first sieve's \(L^1\) norm.
This contradicts \(M'=O(X_0/\log^2 L)\).
It proves the required finite bound after the triangular recursion on the shorter support.
For stability the first \(T>C(H_0+1)\) entries have bounded mass \(W_*\) at error at most one.
The positive kernel from intersecting translates of \(Q_k\) has at most \(|Q_k|^2\) frequencies.
The three quadratic errors \(2\delta W_*, W_*/\sqrt D, |Q_k|\varepsilon\) can each be made at most \(1/10\) in the order of choices of v25.
Even reflection then costs at most \(3\sqrt2/10<1\) in variation, so the exact bound applies.

In v29 put \(L_b=(\log b)/10\) and work at its endpoint \(n_T\).
For each occurrence the shallow dyadic bands telescope before taking norms, costing \(O(M_0(1+L_b)^2e^{L_b}/b)\) in total.
For the remaining bands of scale \(m\), \(\sum_m |S_m|/m\le2M_0/L_b\).
Multiplying the scaled logarithmic derivative by the retained Blaschke product before band projection gives an \(L^1\) bound \(O(|S_m|/(bm))\) for the projected product.
In the commutator the change of kernel center costs two of the five powers of decay of the smooth band kernel.
The remaining kernel integrates the difference of the products with cost \(O(|S_m|/m)\) by their total variation \(2\pi e^{M_{S_m}}|S_m|\).
The weak maximal estimate for one finite measure of bounded mass at this fixed \(T\) then gives convergence in measure.
The exceptional part of the smoothed full logarithm has \(o_T(1)\) absolute integral by its \(O(W_T')\) square norm.
Off that set the reflected measure has rank-independent cost.
This supplies exact interpolation on the first quarter and a bound there independent of \(T\).

After removing this quarter only harmonics 1, 2 and 3 remain through the endpoint, of total weight less than two per entry.
For the retained product with \(J_b\) factors, the squared coefficient sum weighted by degree is \(e^{2M_S}J_b\) from the boundary Poisson kernels.
A degree-\(d\) Fejér mean has squared error at most \(e^{2M_S}J_b/(d+1)\).
Multiplication by its conjugate uses the original agreement only through \(n+d\), hence works up to and including \(n_T-d\).
After division by the boundary modulus squared and the smooth inverse multiplier the coefficient error is at most \(2W_T'\|p_{\rm cut}\|_\infty\sqrt{J_b/(d+1)}\).
The variation bound used for stability is independent of \(T\) and \(d\).
Fix the tolerance and the mass bound first, then take \(d=C_T^{\rm old}J_b\) large enough for that tolerance, with zero error when \(J_b=0\).
Since \(J_b/n_T\le10M_0/\log b\), \(d\le n_T/2\) eventually for this \(T\).
The product itself qualifies in (A) at \(\Lambda=e^{M_0}\).
This verifies the first inequality of (A) with a single \(k_0\), without needing its separate coefficient lower bound.

In particular \(J_b=0\) at \(T=k_0+1\) would bound \(k_0+1\) occupied entries by \(k_0\).
Hence \(N=n_{k_0+1}\ge\log b/(10M_0)\), and \(D=N/\log b\ge1/(10M_0)>1\) since \(10\log2/8<1\).
For any fixed \(T>k_0\), v29 (18) gives \(N/n_T>1-10C_T^{\rm old}M_0/\log b\).
Once \(n_T\le2N\), (5) follows with \(C_T=20C_T^{\rm old}M_0\).
The thresholds used in these steps may grow with \(T\).

### The angular premise and the witnesses (lines 109–207)

The interpolation just obtained is the hypothesis on the **signed** \(r_n\) in v34 (1).
The phase is that of the reciprocal base in the arc coordinate.
I checked the following features of the proof of its estimate (2).

* Removing \(Nu_j<(\log b)/2\) costs at most \(2M_0/\sqrt b\) by v26 (8).
  In v34 the sum of \(-\epsilon_j zD'_j/D_j\) divided by \(bN\) and its interpolating polynomial agree through \(N\).
  The product \(BW\) is holomorphic past the disk with boundary absolute mean \(O(H+M_0)\), and \(-bN/(2\pi i)\) times the integral of \(z^{N-1}W\) counts the signed occurrences inside the contour.
  Coincidences contribute their signed integer sum.
* At maximal density at most \(A\), the Poisson estimate controls \(|BW|\) and \(\sum_l(1-|D_l|^2)\) by \(O(A)\) within the prescribed small disk about \(z_j\).
  Only **retained** near occurrences have to be counted.
  Their log radii are comparable to \(u_j\), giving \(O(A)\) of them.
  The other retained factors are bounded away from zero there, so their negative logarithms sum to \(O(A)\).
  Averaging the radial logarithmic singularities on \([\rho,2\rho]\) gives \(O(A\log(2/\rho))\) for the near ones on a single circle, avoiding the finite set of forbidden radii.
  The circle excludes zero, stays inside the disk and controls \(W\) on its entire boundary.
* With \(y=Nu_j\ge L\ge(1+\varepsilon)\log b\), \(\beta=\varepsilon/(1+\varepsilon)\), the two losses \(C_3\rho y\) and \(C_3 A\log(2/\rho)\) are each at most \(\beta y/4\) under v34 (10).
  The count has modulus at most \(C_3 y^2 e^{-\beta y/2}<1\) for large \(L\), hence is zero.
  Each such positive point has a negative partner at relative log and angular error at most \(\delta_k=2C_1\rho_k\).
  Take \(\rho_k=\rho_* /(k+1)^2\) with \(\delta_k\le1/4\) and \(\prod_k(1-\delta_k)^{-1}\le2\).
  The common map \(x\mapsto px\) gives growth by at least \(p(1-\delta_k)\ge3/2\) and multiplies one plus the relative aperture by at most \((1-\delta_k)^{-1}\).
  This stays within the chosen aperture \(2C+2\).
  The weak maximal inequality and invariance of probability under every \(p^k\) charge at most a constant times
  \[
     (1+H)\sum_{k\ge0}\frac{\log(2/\rho_k)}{(3/2)^kL}
          \ll (1+H)/L .
  \]
  Off the exceptional set the construction would violate \(u_j\le M_0\).
  Negative starting arcs lie in the inverse image of the positive union.
  This needs neither distinct images nor a uniform upper bound for \(p\).
  The estimate gives decay for the union of arcs, with no deduction here of decay for the sum of their lengths with multiplicities.

For v41, \(h=\lfloor N/\sqrt{\log b}\rfloor\) gives \(h/N\to0\) and \(h/D=\sqrt{\log b}+O(1/D)\to\infty\).
The leading entry of \(K\) is \(e_N\ne0\).
Subtracting every harmonic of every earlier column from (6) makes the coefficients below \(N\) zero.
Through \(N+h-1<2N\) only the first harmonic of each remaining index is possible.
For \(H'=N+h\) the sum of Poisson modulations at \(\pm H'\) has coefficients \(e^{vn}+e^{-vn}\) after scaling by \(e^{vH'}\) for \(|n|\le H'\).
Integrating \(0\le v\le u_j\) and translating by \(\theta_j\) gives precisely the exterior difference divided by \(n\).
Adding the omitted terms to the adjusted measure costs at most
\[
 \frac{2}{bH'}\sum_{j\notin S}(e^{H'u_j}-1)
 \le 2M_0 b^{\alpha_0(1+h/N)-1}=o(1)
\]
for each fixed \(0<\alpha_0<1\).
The strict cutoff by modulus respects conjugation with signs, yielding the real even \(\sigma_*\) of (7).

The single factor satisfies
\[
 \frac{zD_j'}{D_j}=\frac{z}{z-z_j}+\frac{\bar z_j z}{1-\bar z_j z}.
\]
It has zero constant and coefficient \(-\gamma_j^n+\bar\gamma_j^{-n}\) at \(n>0\).
Hence the parentheses in (8) have coefficient \(nk_n/N\) through \(N+h-1\), including zero below \(N\).
Division by \(z^N\) is regular there and gives \((1+l/N)e_{N+l}\) at every \(0\le l<h\).
No convergence of the formal tail enters.
Each actual interior pole is at most simple even at repeated labels.
The product clears all of them, and all other possible singularities are outside the closed disk.
Conjugation makes both analytic Taylor lists real.
The product is inner with \(|B_*(0)|=\exp(-\sum_{j\in S}u_j)\ge e^{-M_0}\).
Its degree is at most \(M_0 D/\alpha_0\) and actual pole mass is at most \(M_0\).
The first sum costs \(O(\|\sigma_*\|_{\rm TV})\) by the positive-part kernel estimate.
The boundary logarithmic derivatives are positive Poisson kernels with integral one, so the second costs at most \(M_0/(\alpha_0 b\log b)\).
The shift preserves boundary moduli and radial monotonicity bounds the numerator's \(H^1\) norm by that boundary integral.

For the original choice \(\alpha_0=1/2\), a pole of the composition at \(s=v+it\) forces \(v=Ru_j\) and \(\theta-2\pi\theta_j=t/R\bmod 2\pi\).
This gives (10) with any positive aperture at least \(T_0/(2\pi v_-)\), including wrapped arcs.
For every \(1\le R=o(D)\) on any subsequence, \(L=v_-N/R\) satisfies \(L/\log b=v_-D/R\to\infty\).
The v34 probability bound tends to zero on every such box, hence on every compact subset of the open half-plane.
This is exactly \(\mathcal P(D)\), vacuous on bounded subsequences of \(D\).
At \(R=D\) a box above one has \(L=v_-\log b\) with a fixed positive relative margin.
For a box below one choose \(v_+<\alpha_0<1\) anew.
The pole set there is empty because \(Du_j\ge\alpha_0\) for all retained points.
The same \(K,h,N,D\) work for every box.
Only this last exclusion uses replacement witnesses.
No exclusion on the line itself or uniformity as the margin shrinks is required.

### Removing the derivative and controlling the denominator (lines 209–214)

I checked v40 (4) through the two different uses of v39.
For the short relation, the analytic Poisson integral of the radial absolute value of the numerator has nonnegative real part majorizing the radial numerator modulus.
Adding one and taking the reciprocal gives bounded analytic functions with real coefficients by symmetry.
A subsequential limit on compact sets has value at zero at least \(1/(1+H)\), where \(H\) bounds the original \(H^1\) norms.
Multiplying the pair by this function and rescaling as in v40 gives individual supremum bounds one and \(|B(0)|\ge c>0\).
It preserves \(F\).
The original pair is retained for the measure and integral estimates.

The real coefficient lists have combined squared norm at most two.
In C0147 v199 use threshold \(c/2\), so the rounding mesh is \(c/8\).
The second and fourth moment bounds give coordinate entropy at most \(\log M_{\rm dig}+O_c(1)\) for energy at most two and \(O_{c,M_{\rm dig}}(v)\) at energy \(v\).
With digits chosen large first, the small intermediate band and the shifts satisfying \(\#(S+\Lambda)\le3\#S/2\) give strictly less joint entropy than the \(2\#S\) independent digits.
Rounding involves finitely many retained terms.
The discarded tails cost less than \(c/4\) per coefficient after differencing.
Thus integer \(P,Q\), of uniformly bounded total length and not both zero, give \(W=QA-PB\) with all coefficients of modulus below \(c/2\).
After common monomial removal the integer \(Q(0)K(0)-P(0)\) must vanish.
In particular \(Q(0)\ne0\).
This uses the collision before v199's exactness argument.

If \(j<\lfloor CD\rfloor\) is the first disagreement of \(Z=QK-P\), then \(1\le j<h\) eventually, \(j/N\to0\) and \(\mathcal P(j)\) follows from \(\mathcal P(D)\).
The earlier coefficients suffice for v39 (7), giving a bounded product \(T\) of binomials and a bounded-length numerator \(P^*\) with \(TK\equiv P^*\bmod z^j\).
In the product rule through degree \(j\) the error is
\[
  \frac{B}{N}\big(T\partial P-P^*\partial Q\big),\qquad \partial=z\,d/dz .
\]
Indeed \(\partial Q\) has zero constant, so the unknown coefficient at \(j\) is never used in this replacement.
The error through \(j\) has quadratic norm \(O(j/N)\) by truncating the differentiated factors first.
The main term \(BT(1+\partial/N)Z\) begins at \(j\) with modulus at least \(c\) there.
For fixed \(0<\rho<1\), dividing by \(T_\rho=\prod(1-\rho z^{d_l})\) preserves the leading term and keeps the error \(o_\rho(1)\).
Each ratio \((1-z^{d_l})/(1-\rho z^{d_l})\) has supremum at most two and squared distance from one in \(H^2\) equal to \((1-\rho)^2/(1-\rho^2)\).
Telescoping, then using the uniform quadratic bound on \(W\), permits cost \(c/8\) in returning from \(TW/T_\rho\) to \(W\), uniformly in the degrees.
Taking the index large after fixing \(\rho\) costs at most another \(c/8\).
The resulting \(3c/4\) lower bound contradicts \(c/2\).
The very same pairs therefore work for every fixed \(C\), with possibly different starting indices.

**The finite and zero-weight arguments in v39.**
Diagonal stabilization of the sign, including zero, of each integer combination of the finitely many exponent sequences gives a totally ordered, finitely generated torsion-free group modulo eventual equality.
Taking actual representatives of a basis gives additive specializations, eventually preserving every fixed finite system of comparisons.
For the finite case the horizon itself is included.
The gcd is removed in the integral Laurent ring with its least exponent shifted to zero, so the denominator still starts at zero.

For a limiting weight \(\lambda\), the finitely many positive denominator weights, if present, have a positive minimum.
Truncating the geometric expansion past a fixed weight leaves finitely many numerator weights strictly above it over denominators with nonzero specialized constants.
This gives a strict margin in ordinary Taylor order as in v39 (9).
A preceding localized coefficient has integral numerator over binomials of positive exponent in \(\ker\lambda\).
Subtracting the sum \(U^*/V^*\) of the preceding shifted fractions preserves integrality and introduces no open-disk poles.
After a shift \(d\) the new derivative parameter is \(N+d\), with scalar \(1+d/N\) removed.
Multiplication by \(B(V^*)^2\) clears the differentiated fractions.
Their lengths are bounded for each fixed weight and their degrees are \(O(R)\) at scale \(R\), so the derivative costs \(O(R/N)\).
Removing the vanishing monomial preserves the \(H^1\) norm by passage to the radial limit.
Every smaller-scale pole condition required for the translated problem is inherited on subsequences.

For complete agreement in positive rank with all fixed shifts negligible relative to the horizon, taking the maximum absolute basis image as scale gives a nonzero limiting weight after extraction.
For an unbounded scale tending to infinity each translated interval of a fixed positive fraction of that scale admits induction in the strictly smaller kernel rank.
At bounded scale the kernel is trivial by eventual strict signs and one coefficient suffices.
Rank zero itself is the integral constant case.
The induction in increasing weight is legitimate since each weight has finitely many predecessors.
In v38, at a prime outside the allowed binomial divisors, integrality of **all** weight coefficients forces the denominator to have some coefficient of valuation zero by coprimality including contents.
An integral grading positive on the finitely many positive generators, with independent Laurent parameters, gives an ordinary series and retains this unit coefficient even at degree collisions.
Twisting the parameters by powers of the grading variable is an automorphism before localization.
The automorphism and localization preserve coprimality in Laurent polynomials over the parameter field.
Passing to ordinary polynomials cannot introduce a common power of the grading variable since the denominator has nonzero constant.
Clearing a Bézout identity to a uniformizer power and repeatedly reducing the series product modulo the uniformizer forces the reciprocal denominator to have integral constant there.
Unique factorization gives divisibility of the zero-weight part by a product of the allowed binomials and initial scalar \(\pm1\).

At the complete scale v37 then excludes every right-half-plane denominator zero almost surely.
The averaged log modulus in v36 is harmonic there by the mean-value identity and Haar translation.
It is affine in the real coordinate, nonnegative by the initial scalar, and has limsup at infinity at most \(m(Q_0)=0\) by truncating the logarithm from below.
Continuity at zero follows by separating the fixed support in one integral direction and applying one-variable Jensen.
Thus the total measure vanishes, and Boyd's integral measure-one factorization, after clearing monomial units, gives divisibility by binomials with repetitions.
This proves the complete case.
For v39 (6) at the prescribed scale, the translated kernel coefficients use this already established complete case at smaller scales, even if \(\lambda=0\).
Only the zero-weight conclusion from v38 is taken there.

For v39 (7), truncation to orders below the horizon retains the agreement.
Bounded horizons use the coefficient recursion with integer denominator constant of modulus at least one.
For growing horizons the limiting weight of the horizon is one.
All coefficients of weight below one have room for the complete argument on a positive fraction of the horizon.
At weight one only a shift \(d\) strictly below the horizon needs treatment.
The remaining length is represented in the kernel and is of smaller order.
Truncation of the translated pair to this length and inclusion of the remaining length in its generating subgroup reduce the rank strictly.
Adding back earlier fractions and multiplying denominators preserves bounded lengths.
A subsequence on which the least possible cost diverges would still admit a further subsequence with a bounded construction, proving uniformity.
This proves the finite congruence without assuming a rational identity beyond the known coefficients.

**The passage to scale \(D\).**
Cap the first disagreement by \(h\) in the pairs from v40.
The resulting agreement length divided by \(D\) tends to infinity by testing each fixed integer \(C\).
On any subsequence violating the proposed bound, stabilize the finite supports in increasing order and their integer coefficients, and take limits of the exponents divided by \(D\).
Discard terms whose ratios tend to infinity, shortening the agreement to the first discarded order if necessary.
Both constants survive since \(K(0)\ne0\).
The remaining agreement length \(l_i\) still satisfies \(l_i/D_i\to\infty\), while \(l_i/N_i\to0\) and \(N_i/D_i\to\infty\).
In the resulting lattice, reducing the pair to \(P',Q'\) preserves the specialized quotient eventually since the chosen common factor retains its nonzero constant.
The specialized degrees are \(O(D_i)\) and each fixed positive element is eventually positive.
Thus v39 (6) applies with \(R_i=D_i\) and \(\mathcal P(D)\).
Its divisibility gives \(m(Q'_0)=0\), since each binomial has measure zero and integral Laurent factors have nonnegative measure by Jensen in a separating direction.

**The three conclusions of v37.**
The specialized phases converge in law to Haar probability since every nontrivial character eventually has mean zero.
In rank zero the restrictions are nonzero constants, and a monomial has no zeros on any flow.
For coprimality in v36 one primitive integral coordinate separates the two finite supports internally, giving monomial extreme coefficients.
The nonzero resultant persists over \(\mathbb C\).
In each complex product neighborhood one can choose base coordinates with nonzero resultant at \(s=0\), leaving at most countably many possible common-zero parameters \(s\) and finitely many last coordinates per parameter.
On a disk with zero-free denominator boundary the product of numerator values over the denominator zeros is holomorphic in the phases by the contour power sums and Newton identities.
The preceding choice makes this product nonidentically zero.
Its vanishing set on the phase arcs is null by the identity theorem and Fubini.
A countable disk cover and the null sets of identically zero restrictions give simultaneous coprimality on the whole plane almost surely.

At either scale \(R_i\) used above, clearing the Taylor agreement by \(Q_i^2\) gives a bounded \(H^1\) residual vanishing to the prescribed order \(m_i\), with differentiated polynomial of supremum \(O(R_i/N_i)\).
The expected error at depth \(v\) in \(q_i^2 a_i-b_i p_i q_i\) is \(O(e^{-v m_i/R_i}+R_i/N_i)\).
Disk averaging gives convergence to zero in probability uniformly on compact sets.
Centered Jensen bounds the probability of \(|b_i(1)|<\delta\) by \(\log(D'/c)/\log(D'/\delta)\) for supremum bound \(D'\ge1\) and positive center bound \(c\).
On retained angles a compact limit of \(b_i\) is therefore nonzero as a function.
Around a denominator zero of order \(k\) choose a disk with numerator zero-free and limit functions nonzero on the boundary.
If the limiting multiplier has \(\ell\) zeros there, the Rouché counts for \(b_i,q_i,q_i^2a_i\) are \(\ell,k,\ell+k\).
Thus \(a_i\) has \(\ell-k\) zeros and at least \(k\) poles remain after cancellation in \(a_i/b_i\).
Disjoint such disks and lower bounds for the test function on them give the lower probability comparison of v37 (6) by open phase neighborhoods and then \(\delta\downarrow0\).
Integrating thresholds gives its expectation comparison.
In particular the rectangle-specific witnesses suffice for exclusion on both open sides of \(\Re s=1\).

For the original witnesses each pole \(a\) has lifts at \(v=R_i\log(1/|a|)\) with imaginary separation \(2\pi R_i\).
Against a test \(\phi(v)\psi(t)\) with \(\int\psi=1\) the angular mean contributes \(\phi(v)/(2\pi R_i)\) per order.
The factor \(2\pi\) in \(\Delta\log|q_\chi|\) cancels this normalization.
The log means are continuous up to zero and converge at infinity to \(m(Q'_0)\).
Indeed a separating integral coordinate retains a fixed nonzero coefficient at bounded degree.
The fiber means are bounded by Jensen and the bound \(2^{\deg T}\exp m(T)\) for any coefficient of the fiber polynomial \(T\), and the centered linear logarithms have uniformly bounded square integrals even at circle roots.
This justifies Fubini and removal of the lower truncation.
The tests approximating \(v\) from below in v37 (9) have second derivatives of bounded absolute integral and signed integrals \(+1,-1\) near the two ends.
Consequently
\[
  0\le m(Q')-m(Q'_0)\le\liminf M_i\le M_0<(\log2)/8
\]
for the actual pole masses \(M_i\).
At scale \(D_i\), Jensen for at most \(2M_0 D_i\) unit Blaschke factors gives \(\mathbb E(1-|b_i(v)|)\le2M_0v\).
With the bounded continuous truncation \(T_L\) of v37 the error is at most \(L\mathbb E|E_i|+2LM_0v\).
Taking the lower limit in \(i\), then \(v\downarrow0\), then \(L\uparrow\infty\) gives \(\int |P'/Q'|\le H\) for the original analytic numerator bound.
None of these passages needs \(D_i\to\infty\).

**The height threshold in v36 and the coefficient bound.**
The hypotheses of v36(2) now hold for the reduced pair.
Use homomorphisms that eventually preserve the order on each fixed finite set.
Continuous truncation of the logarithm from below gives limsup of the specialized logarithmic measures at most \(m(Q')\).
Thus eventually the leading coefficient is a unit and all irreducible factors have multiplicative measure below \(2^{1/8}<5/4<\theta\), \(\theta^3-\theta-1=0\).
Smyth gives reciprocity, with \(z-1\) treated up to sign and the zero root excluded.
Injectivity on the support and its reflection lifts this symmetry to the Laurent polynomial.
Its restrictions have zeros only on \(\Re s=\pm1\) almost surely.
Indeed coprimality converts right-half-plane zeros to poles, reciprocity reflects them, and Haar translation and integrability exclude a nonintegrable singularity on the imaginary axis.
Rouché extends this restriction to every nonidentically zero restriction of each factor.

A normalized zero-width irreducible factor divides the zero face, hence is a root-of-unity factor in a primitive coordinate.
Coprimality leaves a divergent circle integral on almost every transverse fiber.
For a positive-width factor of width \(w\), both extreme weight sums survive almost everywhere.
A zero-free restriction would have an entire logarithm with real part at most \(C+w|s|\).
Its Fourier bounds on growing circles kill every term of degree at least two, incompatible with real-axis slopes \(0,-w\) at the two ends.
A zero on line \(a=\pm1\) persists there for nearby characters, so the factor shares zeros with its reflection on a set of positive measure.
Simultaneous coprimality forces association.
Comparison at the ordered endpoints gives \(c=\bar b_* e^{-2aw}\), \(cb_*=1\) and \(|b_*|=e^{aw}\) for its last coefficient.

One specialization preserving order on the finite union of the factor and denominator supports retains all coefficients.
Reversal then gives monic factors of a monic integral polynomial after normalization.
Their coefficients are algebraic integers.
Galois conjugacy permutes the normalized factors with unchanged supports, so every conjugate of \(b_*\) has modulus \(e^w\) or \(e^{-w}\).
The nonzero integral norm forces an expanding one.
Different conjugates require different factor occurrences, each with measure at least the positive part of the logarithm of its last coefficient modulus.
The monic minimum \(f\) therefore has \(0<m(f)\le m(Q')\).
Smyth again gives reciprocity.
There are no circle conjugates, hence its degree \(d\) is even and at least two, with exactly \(d/2\) expanding conjugates.
Dimitrov's bound gives \(e^w\ge2^{1/(4d)}\) and \(m(f)=dw/2\ge(\log2)/8\), a contradiction.
This uses total measure at degree \(d\), without dividing by degree or assuming concentration in the original exterior list.
Thus \(Q'=\pm1\).

The mean absolute value of the reduced numerator is at most \(H\), bounding each coefficient by \(H\).
Its \(t\) nonzero terms stay distinct under late specializations and the absolute integrals converge by the Haar limit.
Jaming, Kellay and Saba give
\[
  26H\ge\sum_{j=1}^t\frac{1}{j+1}\ge\log((t+2)/2).
\]
Thus \(Ht\le2(1+H)e^{26H}=L_*\) suffices even if gcd removal increased the coefficient length.
Agreement past \(CD_i\) includes all integer orders strictly below \(CD_i\), also for a nonintegral endpoint.
This proves the bound (11) in the required order of quantifiers.

### Contradiction, full powers and controls (lines 215–240)

Fix one integer \(T>k_0+L_*\) and only then \(C>1+C_T\).
For all sufficiently late indices both (5) for this \(T\) and (11) for this \(C\) hold.
The orders \(n_{k_0+1},\ldots,n_T\) lie in \([N,N+CD)\) and give at least \(T-k_0>L_*\) units of absolute mass there.
This rules out the bounded subsequence, proving divergence in (2).

The \(F_j\) are integral by symmetry and have constant one and measure \(j\mu\) with all multiplicities retained.
For \(a=p^k\) apply the characteristic polynomial congruence with exponent parameter \(k+1\) to the integral companion matrix and reverse the coefficients.
Then \(F_{pa}/F_a\equiv1\bmod p^{k+1}\) as a formal unit, also by inversion of the orientation in v25.
For \(l\ge1\) the binomial multiplier \(p^{(k+1)l}\binom{1/a}{l}\) has valuation \(l-v_p(l!)\ge1\) even at two.
Elsewhere the recursion divides by the local unit \(a\).
The rational constant-one root is thus integral at all primes, and multiplication by \(A/B\) preserves integrality.
The measures \(pa\mu,a\mu\) differ, whereas a constant-one quotient with only torsion support in \(\mathbb C^\times\) has zero mean log modulus.
Every negative exterior label \(\beta^a\) has \(\beta^{pa}\) on the positive list even when the degree drops.
Choosing corrections within one of each finite infimum on a bounded normalized subsequence adds at most \(1/a\) after normalization.
This contradicts (2) and proves (3) for primes allowed to vary.

For fixed \(0<u<(\log2)/48\) the first dyadic \(a\) tends to infinity as \(\mu\to0^+\).
Eventually \(a\ge2\), and minimality gives \(u\le a\mu<2u\), so \(3a\mu<6u<(\log2)/8\).
The lower endpoint is included in the crossing.
The proof gives no equality case at the upper threshold.
For a hypothetical zero infimum of positive logarithmic measures one can discard zero roots and take a positive-measure irreducible factor.
Below \(\log2\) content and the two extreme nonzero coefficients have unit modulus, giving unit minima.
For the optional descent of C0231 v1 take \(L=\mathbb Q(\alpha^n)\) properly contained in \(K=\mathbb Q(\alpha)\) and \(\gamma=N_{K/L}(\alpha)\).
The extensions of each embedding of \(L\) give the same modulus for \(\alpha\) since their \(n\)-th powers coincide.
Their product gives \(m(\alpha)=[L:\mathbb Q(\gamma)]m(\gamma)\), preserving positivity at strictly smaller degree.
Iteration terminates with degree preserved under every positive power.
Smyth gives reciprocity below \(\log\theta\).
The proposed bounded upper estimate on a subsequence of every shrinking family at a single such \(u\) would therefore suffice for the gap.

The comparisons in lines 50–56 and 237–240 preserve their scopes.
The dyadic factor in v25 tends to infinity when \(a\to\infty\) and \(a\mu\to0\).
In v26 (20) the larger power \(j\) sets the normalization and \(j\mu\in[u,2u)\) under concentration.
The correction exponent \(j/p\) is available there for bounded primes, whereas for unbounded primes the stated argument uses \(j\) and deletes multiples of \(p\).
Here \(j=pa\), the correction exponent is \(a\) and the cost is divided by \(a\).
The root is integral at every index.
The rational v31 inputs have a coefficient \(2/3^f\) and the displayed rotated root at \(j=a\) has Euler exponent \(-8/3^f\) at \(n_0\).
Long integral prefixes there do not give the present hypotheses.
Adding integral cyclotomic factors before taking full powers preserves the congruence and creates no exterior base.
In the negated rotation a negative label of maximal modulus \(\rho^{2a}>1\) in the full lists would need a positive label of strictly larger modulus.
Consequently this argument provides no general rotated version, no decay of the unsigned exterior mass from arc coverage alone, and no upper estimate for the unrotated cost.

### Evidence, source completeness and limits

I found adequate identification and support for the substantive inputs at the scopes used.
I accept the external estimates at statement, normalization and application depth with the indicated local deductions and source qualifications.
I did not re-audit entire external proofs, determine priority or compute effective thresholds.

* I compared the fixed-rank arguments with [R1543](Yin_R_G1543_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding), [R1545](Yin_R_G1545_v1.md#finding), [R1547](Yin_R_G1547_v1.md#finding), [R1553](Yin_R_G1553_v1.md#finding) and [R1546](Yin_R_G1546_v1.md#finding).
  The texts before the assessments of v24–v28 and C0147 v213 reproduce the respective candidate digests.
  I used the recorded Ahlfors (1935) §21 (B₁) and §26 disk inspections in [R1543](Yin_R_G1543_v1.md#finding) and v20, and the Qian (1.2) attribution in R1546.
  The Haar, Jensen and polynomial conventions are those of Den09 and Hay59 as bound below.
* I checked the statements of [Sanders v5](../literature/San20/Yin_U001.md#local-regularity), Propositions 7.1 and 8.1 on pp. 22 and 27, Lemmas 2.4, 3.5, 3.7, 3.8 and 4.2, and selected proof passages on pp. 33–35 and 37.
  I retain the [R1516 qualifications](Yin_R_G1516_v1.md#source-checks-and-limits) and [R1544 checks](Yin_R_G1544_v1.md#source-completeness-earlier-findings-and-limits) on the growth parameters, spectral cutoff and translated restriction.
  In particular the complement bound on p. 35 uses the threshold with the measure of \(lX\), in accord with the growth ratio for \((l-1)X,X\).
  The restriction estimate on p. 37 needs positive mass and domination of the difference law, both available.
  The two proposition statements have the exponents used above and impose no global near-integrality hypothesis.
  The prime estimate is Ked07 at modulus one with error exponent three.
  The graph, growth, period and sieve arguments are local, with the attributions checked in [R1527](Yin_R_G1527_v1.md#finding) and R1544.
  The one-sided damping uses the same \(e(nx)\) throughout its local proof, independently of the source phase discrepancy noted in R1544.
* The v29 and v34 proof texts reproduce the digests in [R1548](Yin_R_G1548_v1.md#finding) and [R1557](Yin_R_G1557_v1.md#finding) on omitting, respectively, the two additional derivative attribution lines and the explicit restriction of the nearby count to \(S\).
  I checked the actual revised passages, including the factor \(-\gamma_j\) relating v29's factor to \(D_j\).
  The circle maximal estimate follows by the disjoint-arc selection with triple enlargements.
  I used the derivative and disk conventions identified in those findings.
  I checked the full-power congruence against [Mazur–Petrenko, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2) and the local valuation argument with the witness-one attribution in C0858 v4.
  For the rational comparison I also compared [R1550](Yin_R_G1550_v1.md#finding) at its exact coefficient defect.
* I compared [R1558](Yin_R_G1558_v1.md#finding), [R1559](Yin_R_G1559_v1.md#finding), [R1560](Yin_R_G1560_v1.md#finding), [R1561](Yin_R_G1561_v1.md#finding) and [R1562](Yin_R_G1562_v1.md#finding) at the ordered-ring and analytic interfaces.
  The v36, v37, v39 and v40 proof texts initially read match their candidate hashes.
  The pre-assessment v40 digest is `1F2D2BEF31588A735BC198B61D894442D138E529BEE81993631FB0371F621B77`.
  The present v38 distinguishes the Bézout method from the classical one-variable conclusion as required in R1560.
  I checked the current C0147 v199 collision directly through the discarded-tail estimate.
  Its full file digest matches the one identified by R1553.
  I used the stated disk comparison with multiplicities and the recorded elementary algebra sources in R1558 and R1560.
* I confirmed the locator issue identified by R1559 in the initially inspected [v37 passage](../../claims/Yin_C_G0917_v37.md#means) and [source note](../literature/PR04b/readme.md#ronkin).
  The Ronkin formula is in [PR04b, §2, p. 482, (1)](../../literature/pdf/PR04b.pdf#page=2).
  Both records now give §2.
  Reversing only this locator correction and the historical sentence at line 13 in memory reproduces the initial v37 digest before the appended decision.
  The formula and proof are unchanged.
  I checked the Laplacian normalization directly and compared the [CE11 attribution](Yin_R_G1523_v1.md#source-completeness-and-limits-of-reliance).
* I checked [Boyd, §5, p. 459](../../literature/pdf/Boy81--published.pdf#page=7), [Smyth, p. 169](../../literature/pdf/Smy71.pdf#page=1), [Dimitrov v1, Theorem 1, p. 1](../../literature/pdf/Dim19.pdf#page=1) and [Jaming–Kellay–Saba v2, Theorem 1.1(i), pp. 3–4](../../literature/pdf/JKS24.pdf#page=3) in the retained originals.
  Boyd's characterization is used for integral measure-one polynomials, Smyth's strict threshold excludes zero and one as inputs, and Dimitrov is applied to a monic irreducible noncyclotomic polynomial of degree greater than one.
  The long average in the last theorem equals one period for the distinct integer frequencies here.
  No conclusion about a general positive Mahler gap enters these inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v41 statement](../../claims/Yin_C_G0917_v41.md#statement) | All assertions (1)–(4), sign reversal, multiplicities, sequences, both normalizations and the stated comparisons. |
| [Finding](#finding) | [v41 starting order](../../claims/Yin_C_G0917_v41.md#indices) | Whole passage from failure of (2) to (5)–(6), including the rank-independent deletion and interpolation for v34. |
| [Finding](#finding) | [v41 analytic witnesses](../../claims/Yin_C_G0917_v41.md#witness) | Entire construction (7)–(9) for every fixed cutoff, agreement at zero, real coefficients, analytic norms, degree and pole mass. |
| [Finding](#finding) | [v41 pole exclusion and contradiction](../../claims/Yin_C_G0917_v41.md#exclusion) | All scales, subsequences, (10), rectangle-dependent witnesses, v40 (1)–(4), (11) and final order of choices. |
| [Finding](#finding) | [v41 arithmetic and limits](../../claims/Yin_C_G0917_v41.md#applications) | Every application, congruence, infimum, first crossing, sufficient comparison, reductions, rational inputs, torsion and rotation. |
| [Finding](#finding) | [v22 Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursion, uniqueness, local finiteness and multiplication of exponents. |
| [Finding](#finding) | [v29 hypotheses](../../claims/Yin_C_G0917_v29.md#statement) | Distinct integer pair, full integral root, fixed measure and cost bounds and surviving divisor. |
| [Finding](#finding) | [v29 exterior list](../../claims/Yin_C_G0917_v29.md#lists) | Signed coefficients, unsigned products, multiplicities and normalization. |
| [Finding](#finding) | [v29 (A)](../../claims/Yin_C_G0917_v29.md#bounds) | First inequality with the product itself, choice of a common deletion and nonempty retained list. |
| [Finding](#finding) | [v29 reflection](../../claims/Yin_C_G0917_v29.md#reflection) | Uniform cost after the threshold and mass allowed to depend on rank. |
| [Finding](#finding) | [v29 cutoff](../../claims/Yin_C_G0917_v29.md#smoothing) | Convergence in measure at each fixed interpolation bound. |
| [Finding](#finding) | [v29 dyadic bands](../../claims/Yin_C_G0917_v29.md#scales) | Per-occurrence telescoping and reciprocal-scale sum. |
| [Finding](#finding) | [v29 derivative](../../claims/Yin_C_G0917_v29.md#derivative) | Logarithmic derivative, scale, Poisson kernel, total variation and pole clearing. |
| [Finding](#finding) | [v29 commutator](../../claims/Yin_C_G0917_v29.md#commutator) | Kernel powers, maximal bound and summable integrated errors. |
| [Finding](#finding) | [v29 first quarter](../../claims/Yin_C_G0917_v29.md#interior) | Exceptional integral and rank-independent early mass. |
| [Finding](#finding) | [v29 projected product](../../claims/Yin_C_G0917_v29.md#endpoint) | Later harmonic weight, bounded variation, cutoff and coefficient agreement. |
| [Finding](#finding) | [v29 shortened interval](../../claims/Yin_C_G0917_v29.md#spacing) | Fejér error, inclusive endpoint, stability and choice of constants for the first bound of (A). |
| [Finding](#finding) | [v29 (18)](../../claims/Yin_C_G0917_v29.md#ranks) | Fixed-rank comparison and conversion to additive distance in units of D. |
| [Finding](#finding) | [v28 initial estimate](../../claims/Yin_C_G0917_v28.md#statement) | Condition (2) and the mass part of (3) at fixed rank only. |
| [Finding](#finding) | [v28 (6)](../../claims/Yin_C_G0917_v28.md#reflection) | A single real even measure through twice the endpoint and matching v213 data. |
| [Finding](#finding) | [C0147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Positive harmonic columns, radial square limit, divisor inverse and cyclotomic conventions. |
| [Finding](#finding) | [v26 (2)–(4)](../../claims/Yin_C_G0917_v26.md#reflection) | Moving-radius correction, reflected signs, symmetry and interpolation through twice the endpoint. |
| [Finding](#finding) | [v26 (8)](../../claims/Yin_C_G0917_v26.md#test) | Both Poisson modulations, translation, integrated variation and shallow lists. |
| [Finding](#finding) | [v25 (7) and kernels](../../claims/Yin_C_G0917_v25.md#interpolation) | Finite Euler mass at fixed cost and uniform second differences for even and one-sided cutoffs. |
| [Finding](#finding) | [v25 (9)](../../claims/Yin_C_G0917_v25.md#approximation) | Stability at a tolerance fixed before choosing the tested rank. |
| [Finding](#finding) | [v25 finite argument](../../claims/Yin_C_G0917_v25.md#finite) | Truncation, one-sided tests, both sieves, local period and recovery in the proof of (7). |
| [Finding](#finding) | [v34 angular bound](../../claims/Yin_C_G0917_v34.md#statement) | All hypotheses of (1)–(2) at the corrected rank, union of arcs and uniformity for a common varying power. |
| [Finding](#finding) | [v34 residues](../../claims/Yin_C_G0917_v34.md#meromorphic) | Shallow terms, kernel norms and integer signed count with coincidences. |
| [Finding](#finding) | [v34 circle](../../claims/Yin_C_G0917_v34.md#contour) | Maximal density, retained occurrences, near and far factors and simultaneous control. |
| [Finding](#finding) | [v34 iteration](../../claims/Yin_C_G0917_v34.md#balance) | Strict count bound, aperture product, geometric growth, negative starting arcs and uniform exceptional measure. |
| [Finding](#finding) | [v40 derivative transfer](../../claims/Yin_C_G0917_v40.md#statement) | All hypotheses for (4), fixed multiples, arbitrary subsequences, bounded scales and permitted changes of witnesses. |
| [Finding](#finding) | [v40 normalization](../../claims/Yin_C_G0917_v40.md#entropy) | Bounded real pair, collision, lengths and constants. |
| [Finding](#finding) | [v40 disagreement](../../claims/Yin_C_G0917_v40.md#error) | Horizon before the first error, product identity, truncation and leading coefficient. |
| [Finding](#finding) | [v40 division](../../claims/Yin_C_G0917_v40.md#inverse) | Uniform quadratic approximation, two error allowances and pairs independent of the multiple. |
| [Finding](#finding) | [v40 limiting pair](../../claims/Yin_C_G0917_v40.md#limit) | Shortening, ordered group, integral reduction, zero face, all three v37 interfaces and v36(2). |
| [Finding](#finding) | [v40 final length](../../claims/Yin_C_G0917_v40.md#length) | Bound (9), integer frequencies and coefficients, Haar limit and strict endpoint in (4). |
| [Finding](#finding) | [v25 (16)](../../claims/Yin_C_G0917_v25.md#mixed) | Full prime powers at adjacent levels, reversed orientation and integral root at every prime. |
| [Finding](#finding) | [v25 dyadic comparison](../../claims/Yin_C_G0917_v25.md#dyadic) | Vanishing powered measure, formula (14), asymptotic comparison, unit reduction and further optional restrictions. |
| [Finding](#finding) | [v26 (20)](../../claims/Yin_C_G0917_v26.md#primes) | Comparison only, including the larger-power normalization, concentration and the two choices of exponent. |
| [Finding](#finding) | [v31 rational control](../../claims/Yin_C_G0917_v31.md#statement) | Exact denominator and failure of the full integral premise only. |
| [Finding](#finding) | [v31 coefficient](../../claims/Yin_C_G0917_v31.md#mesh) | The prescribed rational coefficient with numerator two. |
| [Finding](#finding) | [v31 first defect](../../claims/Yin_C_G0917_v31.md#prefix) | Trace contribution and nonintegral exponent at the specified odd order. |
| [Finding](#finding) | [v24 radial height](../../claims/Yin_C_G0917_v24.md#statement) | Integer version of (1) at fixed rank, with the charge for the actual difference. |
| [Finding](#finding) | [v24 area](../../claims/Yin_C_G0917_v24.md#area) | Center, common atoms, normalization and substitution. |
| [Finding](#finding) | [v24 disks](../../claims/Yin_C_G0917_v24.md#disks) | Averaging and selected bands. |
| [Finding](#finding) | [v24 gaps](../../claims/Yin_C_G0917_v24.md#gaps) | Outer normalization, next order, exceptional centers and derivative error. |
| [Finding](#finding) | [v24 models](../../claims/Yin_C_G0917_v24.md#models) | Weighted area by logarithmic differences of binomials. |
| [Finding](#finding) | [v24 absorption](../../claims/Yin_C_G0917_v24.md#conclusion) | Successive discrepancies and the two height absorptions. |
| [Finding](#finding) | [v5 (1)](../../claims/Yin_C_G0917_v5.md#coefficient) | First inequality, reflected pairing and Fejér mean with harmless zero bases. |
| [Finding](#finding) | [v20 area estimate](../../claims/Yin_C_G0917_v20.md#ahlfors) | Three values, normalized area, length and distinct count. |
| [Finding](#finding) | [v20 Jensen weights](../../claims/Yin_C_G0917_v20.md#center) | Cylinder formula and simultaneous power substitution. |
| [Finding](#finding) | [v27 (4)](../../claims/Yin_C_G0917_v27.md#statement) | Radial bound at the fixed occupied count required in v28. |
| [Finding](#finding) | [v27 slabs](../../claims/Yin_C_G0917_v27.md#area) | Local count, bounded overlap, pole-free derivative estimate and substitution. |
| [Finding](#finding) | [v27 mean](../../claims/Yin_C_G0917_v27.md#logarithm) | Correction with the scaled Blaschke factors and first logarithmic moment. |
| [Finding](#finding) | [v27 comparison](../../claims/Yin_C_G0917_v27.md#normalized) | Slab choices, relative error and discarded costs. |
| [Finding](#finding) | [v27 direction field](../../claims/Yin_C_G0917_v27.md#direction) | Square-root bound, variation, absorption and boundary cancellation. |
| [Finding](#finding) | [v27 summation](../../claims/Yin_C_G0917_v27.md#sum) | Occupied order models, uniform charge and iterated logarithm. |
| [Finding](#finding) | [C0147 v213 (4)](../../claims/Yin_C_G0147_v213.md#statement) | Fixed-rank growth of the total absolute mass. |
| [Finding](#finding) | [C0147 v213 primitive](../../claims/Yin_C_G0147_v213.md#pair) | Quadratic identity, signed subproducts, center and recursion (7). |
| [Finding](#finding) | [C0147 v210 octave](../../claims/Yin_C_G0147_v210.md#occupancy) | One-sided damping starting at (12) and six halvings. |
| [Finding](#finding) | [C0147 v210 witnesses](../../claims/Yin_C_G0147_v210.md#witnesses) | Interior sieve, random projections, truncation and signed-sum bound. |
| [Finding](#finding) | [C0147 v210 errors](../../claims/Yin_C_G0147_v210.md#sieve) | Coprime family, covering by primes and both uniform tolerances. |
| [Finding](#finding) | [C0147 v134](../../claims/Yin_C_G0147_v134.md#divisibility) | Reciprocal-prime estimate by partial summation only. |
| [Finding](#finding) | [C0147 v208](../../claims/Yin_C_G0147_v208.md#energy) | Popular sums, neighborhood selection, walks and minimal growth through (3). |
| [Finding](#finding) | [C0147 v211 data](../../claims/Yin_C_G0147_v211.md#inputs) | Finite moment, sieve and occupancy hypotheses only. |
| [Finding](#finding) | [C0147 v211 transfer](../../claims/Yin_C_G0147_v211.md#energy) | Energy and doubling parameters, prime cyclic group and normalization. |
| [Finding](#finding) | [C0147 v211 regularity](../../claims/Yin_C_G0147_v211.md#smoothing) | Bohr intersection, both Sanders propositions, shifts, dimensions and covering losses. |
| [Finding](#finding) | [C0147 v211 period](../../claims/Yin_C_G0147_v211.md#period) | Rounding, nonzero value, integer gcd, progression lengths and errors. |
| [Finding](#finding) | [C0147 v211 recovery](../../claims/Yin_C_G0147_v211.md#ramanujan) | Exact regrouping, tails, step size, common primes and uniform error. |
| [Finding](#finding) | [C0147 v211 fibers](../../claims/Yin_C_G0147_v211.md#fibers) | Conditional entropy, exceptional primes and projection loss. |
| [Finding](#finding) | [C0147 v211 sum](../../claims/Yin_C_G0147_v211.md#summation) | Reciprocal density and spacing of primitive fractions through the contradiction. |
| [Finding](#finding) | [C0147 v199 denominator](../../claims/Yin_C_G0147_v199.md#separation) | Poisson majorant only, including common boundary zeros. |
| [Finding](#finding) | [C0147 v199 digits](../../claims/Yin_C_G0147_v199.md#entropy) | Both entropy bounds for the real lists. |
| [Finding](#finding) | [C0147 v199 shifts](../../claims/Yin_C_G0147_v199.md#supports) | Uniform shift count, intermediate band and tail threshold. |
| [Finding](#finding) | [C0147 v199 collision](../../claims/Yin_C_G0147_v199.md#collision) | Through the small coefficients after tail restoration, before arithmetic exactness. |
| [Finding](#finding) | [C0147 v198](../../claims/Yin_C_G0147_v198.md#pair) | Eventual signs and regularized binomial division as methods only. |
| [Finding](#finding) | [v39 pole condition](../../claims/Yin_C_G0917_v39.md#statement) | All subsequences, hypotheses and distinct scopes of (5), (6) and (7). |
| [Finding](#finding) | [v39 expansion](../../claims/Yin_C_G0917_v39.md#orders) | Ordered shifts, finite remainder and strict margin. |
| [Finding](#finding) | [v39 shifted witnesses](../../claims/Yin_C_G0917_v39.md#translation) | Earlier fractions, integrality, shifted derivative, norms and actual poles. |
| [Finding](#finding) | [v39 complete case](../../claims/Yin_C_G0917_v39.md#complete) | Rank and weight inductions and classification at the smaller scale. |
| [Finding](#finding) | [v39 (6)](../../claims/Yin_C_G0917_v39.md#zero-face) | Divisibility and initial unit at scale D without assuming pole exclusion at D. |
| [Finding](#finding) | [v39 (7)](../../claims/Yin_C_G0917_v39.md#finite) | Bounded horizon, final incomplete weight, smaller rank and uniform subsequence argument. |
| [Finding](#finding) | [v38 coefficient criterion](../../claims/Yin_C_G0917_v38.md#statement) | All weights in the kernel localization and integer contents. |
| [Finding](#finding) | [v38 grading](../../claims/Yin_C_G0917_v38.md#specialization) | Finite positive grading, parameters and valuation. |
| [Finding](#finding) | [v38 reduction](../../claims/Yin_C_G0917_v38.md#coprime) | Coprimality, cleared Bézout identity and divisibility at every prime. |
| [Finding](#finding) | [v37 limit lemma](../../claims/Yin_C_G0917_v37.md#statement) | Three separate hypotheses and conclusions, including changing witnesses only for exclusion. |
| [Finding](#finding) | [v37 proof](../../claims/Yin_C_G0917_v37.md#proof) | Haar convergence, Taylor residual, compact disks, counts after cancellation, both logarithmic endpoints, lifts, moment and boundary integral. |
| [Finding](#finding) | [v37 logarithmic means](../../claims/Yin_C_G0917_v37.md#means) | Uniform square bound and corrected Ronkin locator. |
| [Finding](#finding) | [v36 denominator restrictions](../../claims/Yin_C_G0917_v36.md#statement) | Both parts with integral normalization, zero face, whole-plane exceptional sets and strict height threshold. |
| [Finding](#finding) | [v36 proof](../../claims/Yin_C_G0917_v36.md#argument) | Coprimality, mean, factorization, reciprocity, boundary singularities, factor reflection and arithmetic contradiction. |
| [Finding](#finding) | [v36 simultaneous zeros](../../claims/Yin_C_G0917_v36.md#coprime) | Rational and complex versions for the additive flow in v37. |
| [Finding](#finding) | [v36 last coefficient](../../claims/Yin_C_G0917_v36.md#arithmetic) | Algebraic integrality, conjugate multiplicities, reciprocal degree and exact constant. |
| [Finding](#finding) | [C0911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Full-power congruence and positive-measure unit reduction. |
| [Finding](#finding) | [C0345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | Characteristic polynomial congruence including repeated powered roots. |
| [Finding](#finding) | [C0858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one, prime-power valuation and extraction away from the prime. |
| [Finding](#finding) | [C0231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Optional norm descent only in the existence reduction. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm, probability measure and multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula including circle zeros. |
| [Finding](#finding) | [GMR18 U001](../literature/GMR18/Yin_U001.md#gmr18-u001) | Finite Blaschke boundary derivative with the correct normalization. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict disk comparison with multiplicities. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Prime counting at modulus one, error exponent three. |
| [Finding](#finding) | [San20 U001](../literature/San20/Yin_U001.md#local-regularity) | Finite-group estimates before the near-integer iteration, with the qualifications above. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict product threshold, reciprocal conclusion and exclusions. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure of the minimum and degree factor. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-house) | Dimitrov v1 at the degree of the last coefficient's minimum. |
| [Finding](#finding) | [JKS24 U001](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i), factor 1/26, weights and integer-period conversion. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Scope comparison only. The sufficient upper estimate in v41 is unproved and neither unrestricted alternative is established. |
| [Finding](#finding) | [Yin's task](../../tasks/Yin_T_G0001_v1.md#contract) | Comparison with the original polynomial question only, with no completion finding or assessment of other formulations. |
