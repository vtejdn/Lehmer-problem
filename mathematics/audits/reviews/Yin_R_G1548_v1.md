---
author: Yin
---

# Exterior Blaschke products and spacing at fixed Euler ranks

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-12T22:56 UTC I found the [fixed C0917 v29 argument](../../claims/Yin_C_G0917_v29.md#statement) mathematically sound and recommend acceptance at its stated scope.
This covers (1)–(19), (A), (B), (C), the extension using (10), and the bounded analytic multiple in the last paragraph.
I found no unresolved mathematical premise.
There is one attribution omission at lines 204–210, identified and checked below.
The proof gives necessary conditions at bounded linear cost and a sufficient condition for divergence of the normalized infima.
It leaves the [unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract) adopted by [G0001](../../tasks/Yin_T_G0001_v1.md#task-coordination) open.
This finding makes no adoption or Task decision.

Yin is the human record author.
I am a separate Codex reviewer and took no part in developing or repairing the proof.
I received the fixed candidate and review scope without proposer discussion, development summaries, defenses or a prior verdict on it.
I checked the statement, proofs and necessary mathematical passages and formed my findings before consulting the earlier project proof findings on the inputs.
Line numbers refer to all 482 lines of the 26,897-byte working candidate, SHA-256 `DA8000AF44BB24969A3EFF2D20369CB5A5608093DBEEF64B7B1F1B3A10EDAC1B`.

### Formal and radial inputs (lines 10–139)

Removing the factors through \(n-1\) preserves the integral unit series, and minus its residual coefficient at \(n\) uniquely gives \(e_n\).
This works with negative powers and through any prescribed finite order.
Expanding the negative logarithm gives weight \(1/d\) to harmonic \(d\) in \(\ell=\mathcal J e\), and the exponents of \(R\) are \(d_n=b e_n\).
A finite expansion would be an identity of rational functions, contradicting the surviving nontorsion divisor.
The infinite list ensures that every requested rank exists.

For the [probability integral](../literature/Den09/Yin_U001.md#mahler-measure), [centered Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) gives each factor \(1-\gamma z\) radial contribution \((\log|\gamma|-s)_+\).
Circle zeros have zero weight and integrable logarithms.
Thus both radial means are nonnegative and \(M=M_\Gamma\) counts even the common exterior occurrences twice when present once in each polynomial.
They cancel in the signed difference.
With \(\alpha=1/\gamma\) we have \(B_\gamma=-\gamma(z-\alpha)/(1-\bar\alpha z)\).
Consequently \(B_S(0)=1\) and \(e^{-M_S}B_S\) has exactly the [finite Blaschke normalization](../literature/Smy71/Yin_U001.md#smy71-inner-products), including the empty product.

The [v24 bound](../../claims/Yin_C_G0917_v24.md#statement) applies at every integer \(N\ge1\) since \(X\ne Y\), both constants are one, and its occupancy is \(t_N\).
The initial nonzero coefficient of \(X-Y\) has modulus at least one, so the weighted zero count away from zero is at most \(m(X-Y)\).
There is no coprimality or degree requirement.
I checked the single-pair proof through [its absorption step](../../claims/Yin_C_G0917_v24.md#conclusion).
In particular the [three-value estimate](../../claims/Yin_C_G0917_v20.md#ahlfors) counts distinct preimages after cancellation, still zeros of \(X,Y,X-Y\).
Integration up to the doubled radius uses only smaller radii and gives the denominator \(\log 2\).
Jensen's common-zero atoms cost at most \(M\), and the initial substitution \(z\mapsto z^l\) preserves the height and occupancy at the dilated endpoint \(lN\).
Write \(t=t_N\), \(W=\sum_{n\le N}|d_n|\) and use the auxiliary \(B\) of v24.
After charging the integrated preimage and zero counts, the remaining cost on the uncovered intervals is \(O((1+t)((h_{1/N}+W)/B+W/\sqrt B+1))\).
Here the next unmatched order can be \(N+1\), and the model error uses \(n_k\,2/(Bn_j)\le2/B\) for \(k\le j\).
The fourth power in \(B\) absorbs the linear height loss and bounds the other nonlogarithmic losses in \(W\).
The scaled [first coefficient estimate](../../claims/Yin_C_G0917_v5.md#coefficient) allows padding by factors one.
Its first bound follows from the weights \(1-2j/r\) of modulus at most one and the Fejér mean with weights \(1-j/r\) on the logarithmic part.
At \(r=n_j\le N\) the discrepancy has modulus \(e^{-r/N}b|e_r|\), the scaled binomials add zero measure, and their log maximum costs at most \(b\log 2\sum_{l<j}|e_{n_l}|\) in addition to \(h_{1/N}\).
This gives exactly line 135, including the factor \(e^{1+M_0}\).
Before division by \(b\) the recursion bounds \(\log(2+W)\) by \(\log(2+h_{1/N})+O(t(1+M))\).
Absorbing the remaining \((1+t)\log(2+h_{1/N})\) at quadratic cost gives (3), also for \(t=0\).

For a base of modulus at most one the positive-frequency coefficient of the logarithmic modulus is \(-\gamma^n/(2n)\), by radial \(L^2\) convergence also at equality.
Reflection replaces an exterior base by \(1/\bar\gamma\) up to a constant in the logarithm.
Scaling first and undoing the radial damping thus gives \(e^{2sn}\bar\gamma^{-n}\) on \(u_\gamma>s\).
The difference \(r_n-r_n(s)\) has the interval in lines 111–115, ending at \(u_\gamma\) if \(u_\gamma\le s\) and \(2s-u_\gamma\) otherwise.
The formulas agree at the switch.
Translation by \(-\theta_\gamma\) gives the positive phase, and pairing conjugate occurrences gives a real even measure.
The Poisson law includes \(\delta_0\) at parameter \(v=0\).
For \(0<v\le1/N\) the compact cutoff times \(e^{vN|t|}\) has uniformly bounded derivative variation, including the jump at zero.
This also covers the multiplier on \(w_s\).
The total interval length is at most \(2M\), and \(b\|w_s\|_1=4h_s-2m_s(X)-2m_s(Y)\le4h_s\).
Subtracting the difference gives (4) with the correct sign.

For \(t_N\le T\), take \(b\ge(1+M_0)(1+T)^2\).
Then \(h_{1/N}/b\le H'\) for some \(H'\) independent of \(T\), giving the same independence for \(H\) in (4).
With \(E=e^{1+M_0}\), one may take
\[
 W_T=E(1+4H')\sum_{j=0}^{T-1}(1+4E\log 2)^j .
\]
On the positive frequencies the column at \(d\) has coefficient \(1/l\) at \(ld\) for \(l\ge1\) and zero elsewhere.
Its real even zero-mean density \(-2\log|1-e(dx)|\) has squared \(L^2\) norm \(2\sum_{l\ge1}l^{-2}<4\).
Thus \(H+2W_T\) suffices for \(r\), with the rank dependence retained.

### Finite interpolation used at lines 300 and 396

I checked [v25 (7) and the kernel estimate](../../claims/Yin_C_G0917_v25.md#interpolation) and [v25 (9)](../../claims/Yin_C_G0917_v25.md#approximation) for arbitrary finite integral lists.
The bound is on absolute exponent mass and permits an unrestricted mean.
In particular the hypotheses on small polynomial measure in v25 (1) and on the root order in v25 (2) do not enter either interpolation result.

In the exact result the cost is fixed before choosing the large auxiliary parameter of [v25's finite argument](../../claims/Yin_C_G0917_v25.md#finite), unrelated to \(L\) in v29.
Shortening at the prescribed occupancy \(t\) keeps the required coefficients by divisibility.
For the zero extension and \(A_*=\max|a_n|\), the inverse divisor tail beyond \(t^4\) costs at most \(2tA_*/t^2\) by the column estimate and distinct quotients.
This gives the required exponent bound after absorption.
Subtracting the mean after smoothing controls the real norm.
The positive band through \(m\) uses only the first harmonic of entries above \(m/2\), and the earlier entries contribute \(O(A_*\sqrt{t_{m/2}}\log(2t))\) in quadratic norm.
The error on nonpositive frequencies is zero.

I checked the resulting [one-sided pairing](../../claims/Yin_C_G0147_v210.md#occupancy) from (12), [witness construction](../../claims/Yin_C_G0147_v210.md#witnesses) and [prime cover](../../claims/Yin_C_G0147_v210.md#sieve).
Nonpositive damping frequencies keep all test frequencies at or below the block endpoint.
The six halvings retain exponentially many interior indices, and full prime valuations of the selected coprime divisors supply witnesses inside the plateau.
The two sieves of the same polynomial therefore meet the [finite hypotheses of C0147 v211](../../claims/Yin_C_G0147_v211.md#inputs).
In that notation the [small doubling extraction](../../claims/Yin_C_G0147_v208.md#energy) and [controlled shifts](../../claims/Yin_C_G0147_v211.md#smoothing) have logarithmic covering cost \(o(L)\) with \(M\ll L^{1/4}/(\log L)^2\).
The [period](../../claims/Yin_C_G0147_v211.md#period) has \(J\ge e^{L/40}\).
In [harmonic recovery](../../claims/Yin_C_G0147_v211.md#ramanujan), grouping all multiples of \(d\) before truncation gives \(d^{-1}\Delta_d u\), and splitting the other terms modulo \(k\) preserves step \(h\) even for shared prime factors.
The [fiber estimate](../../claims/Yin_C_G0147_v211.md#fibers) excludes at most \(L^{11}\) primes.
The [sum over orders](../../claims/Yin_C_G0147_v211.md#summation) forces \(\|U\|_1\gg L^{1/4}/\log L\), incompatible with the norm bound.
These steps require no continuation of the shortened list.
The original absolute mass is then bounded by the triangular recursion.

For stability, the stopping rank exceeds the exact bound at cost one higher.
The triangular recursion at error at most one bounds the shortened mass by \(W_*\) of v25.
Growth of the symmetric boxes forces a translate overlap of at least \(1-\delta\) in relative size for each of the first \(D\) harmonics, with a uniform bound on \(|Q_k|\).
The error after convolution has positive-frequency quadratic norm at most \(2\delta W_*+W_*/\sqrt D+|Q_k|\varepsilon\le3/10\).
The last term counts only the kernel support, of size at most \(|Q_k|^2\).
Even reflection of the correction costs at most \(3\sqrt2/10<1\), yielding the exact contradiction.
In particular the tolerance depends only on the cost, independently of the endpoint and of the list.

### Smoothing with a varying exterior list (lines 141–275)

Take \(b>1\) in the limit so \(L>0\).
The symbols telescope at every positive integer, with \(\phi\) zero through \(1/8\) and from \(1/2\) onwards on the positive half-line.
Real scales \(m=N2^{-j}\) cause no rounding change.
Scales below one have empty positive bands, and endpoint values at \(1/4\) and \(1/2\) of \(\chi\) are one and zero respectively.
Equality \(m u_\gamma=L\) goes into \(S_m\).
For each occurrence the complementary scales form one terminal segment, even if it starts at \(N\).
Its sum is \(\chi(n/m_*)\), zero at all positive integers when \(m_*<1\).

For \(m\ge1\) the sum of absolute second differences of a sampled continuous piecewise smooth compact symbol \(g\) is at most \({\rm Var}(g')/m\) by integrating successive differences.
With bounded support the trivial sum is \(O(m\|g\|_\infty)\).
Together these estimates bound the kernel by \(C(\|g\|_\infty+{\rm Var}(g'))m/(1+m\|x\|)^2\).
For \(\chi(t)e^{vm_*t}\) the extra factor is \(O((1+L)^2e^L)\).
The integral in (6) is even in \(n\), so after the phase translation and deletion of the constant the two frequency signs give twice the real part of the sum over \(n>0\).
That deletion costs at most one per kernel before integration.
The summed \(L^1\) cost is \(O(M_0(1+L)^2 b^{-9/10})\).
For the retained occurrences the last reciprocal scale is at most \(u_\gamma/L\), so summing the geometric series gives (7) with factor two.
Neither calculation counts the total number of scales or occurrences as a separate loss.

The sign in (8) follows from the germ \(-b^{-1}\sum\epsilon_\gamma\log B_\gamma\).
Multiplication after differentiation cancels the denominators at the zeros one occurrence at a time, also for coincident or oppositely signed occurrences.
Only the differentiated expression multiplied by \(B_S\) needs to extend across the zeros of the factors.
On \(|z|=1\),
\[
 (1-\bar\alpha z)(z-\alpha)=z|z-\alpha|^2,\qquad
 \frac{z B_\gamma'}{B_\gamma}
       =\frac{1-|\alpha|^2}{|z-\alpha|^2}.
\]
The two geometric series give mean one since \(|\alpha|<1\).
The signed sum in (8) therefore costs at most \(e^{M_S}|S|/b\) in \(L^1\).
For the unsigned product all summands have the same sign, so its angular variation in the \(x\) coordinate is exactly \(2\pi e^{M_S}|S|\).

The symbol equal to \(\phi(t)/t\) for \(t>0\) and zero otherwise is smooth.
In \(T_m(D_m Z_m)\) every input from \(Z_m\) has index at most \(m/2\) because \(D_m\) has no negative frequencies.
Thus the output equals \(T_m\) applied to (8) divided by \(m\), with \(S=S_m\).
This verifies (9) without bounding the unmultiplied germ on the circle.
The same cutoff identity without \(D_m\) gives the desired positive band \(T_m Z_m\).

One measure \(\sigma\) interpolates the **full** list through \(N\).
For \(Z_m\) use the kernel of \(t_+\eta(t)\) on that measure and subtract the shallow terms with \(t_+\eta(t)e^{vmt}\).
All sampled indices are at most \(m\le N\).
The derivative jump at zero is bounded, and on the positive part \(|v|m<L\) in the subtraction.
The preceding second-difference bound applies with the same extra factor, now divided by \(b\) and integrated over length \(2u_\gamma\).
This proves the first inequality of line 250 with the single positive measure \(\omega\) of mass at most \(H_1+M_0\).
For the second use
\[
 1+m\|x-w\|\le (1+m\|x-y\|)(1+m\|y-w\|).
\]
The ball at \(x\) of radius \(1/m\) costs \(O(\mathcal M\omega(x))\) and the annuli cost a summable \(O(2^{-l}\mathcal M\omega(x))\).
At and beyond radius \(1/2\) the whole mass is bounded by \(\mathcal M\omega(x)\).

I checked [Tao06, §1, Proposition 1.1 and Lemma 1.3, pp. 1–3](https://www.math.ucla.edu/~tao/247a.1.06f/notes3.pdf#page=1) for the Euclidean density estimate and the greedy covering argument.
The measure version on the circle follows here directly.
If the full circle witnesses a strict inequality the bound is immediate.
Otherwise a witnessing closed ball can be enlarged slightly while keeping the strict inequality, also for centers sufficiently nearby.
This makes the level set measurable and supplies open witnessing arcs even for atoms on the original endpoints.
From a finite cover of a compact subset, the retained disjoint arcs have total length at most \(\|\omega\|/\lambda\).
Every discarded arc lies in the triple of an intersecting retained arc of at least its length, also across the origin of the circle.
Inner regularity gives the claimed factor three.

Five differences give absolute sum \(O(m^{-4})\) for the band symbol, hence kernel bound \(O(m/(1+m\|t\|)^5)\).
In \(D_mT_mZ_m-T_m(D_mZ_m)\) the difference is \(D_m(x)-D_m(x-t)\).
Moving the center of the estimate for \(Z_m\) spends two powers of decay.
Integrating the remaining three against the translation difference uses
\[
 \int_{\mathbb T}\frac{m\|t\|}{(1+m\|t\|)^3}\,dt
 \le \frac2m\int_0^\infty\frac{s}{(1+s)^3}\,ds=\frac1m.
\]
Thus \(\sum_m\|A_m\|_1\le4\pi e^{M_0}M_0/L\) for the contributing scales.
The set with \(\sum_m A_m>L^{-1/2}\) has measure at most \(4\pi e^{M_0}M_0/\sqrt L\).
Off it, the commutators sum in absolute value to at most \(C L^{-1/2}\mathcal M\omega\).
Division by each \(D_m\) costs at most one on the circle.
By the weak estimate, (7), (9) and the shallow estimate, for fixed \(\lambda>0\) the measure where \(|\mathcal S_N r|>\lambda\) is bounded by a constant depending only on the fixed cutoffs and \(M_0\) times
\[
 \frac{M_0}{\sqrt L}
 +\frac{H_1+M_0}{\lambda\sqrt L}
 +\frac{M_0}{\lambda bL}
 +\frac{M_0(1+L)^2}{\lambda b^{9/10}} .
\]
This proves (C) uniformly, including empty lists, small \(N\), arbitrarily close bases and growing counts.
No \(L^1\) convergence of the commutators is required.

### The interior and both endpoint arguments (lines 277–406)

Under (10) the columns give cost at most \(H_2+2W_T\) for \(r_\Omega\) through \(N\).
For each fixed \(T\), (C) at tolerance one gives an exceptional set \(E_T\) of measure \(o_T(1)\).
The integral of \(|\mathcal S_N\ell|\) there is at most \(2\|\chi\|_\infty W_T |E_T|^{1/2}\), eventually at most one.
On the complement, (10) costs at most one plus the \(L^1\) norm of the smoothed \(\sigma_0\) with its mean removed.
The latter is at most \((\|K^\chi_N\|_1+1)H_2\), where \(K^\chi_N\) is the sampled cutoff kernel.
The resulting real even density agrees with \(\mathcal J e\) through \(\lfloor N/4\rfloor\), including equality.
Exact interpolation now gives \(K_0\) independent of \(T\).
The empty prefix costs zero.
This use of the quadratic bound on \(\ell\) avoids any uniform integrability assumption on \(\mathcal S_N r_\Omega\).

For (12), multiplying the Poisson law by the two opposite characters and \(e^{vN}\) gives coefficients \(e^{vn}+e^{-vn}\) for \(-N\le n\le N\), including both endpoints and \(v=0\).
Its variation is at most \(2e^{vN}\).
Integration, translation, signs and conjugate pairing give exactly the asserted cost bound.
For \(Nu_\gamma<L\), \(e^{Nu_\gamma}-1\le Nu_\gamma e^L\), so the total shallow cost is at most \(2M_0 b^{-9/10}\).
One may take \(H_3=H_2+2K_0+1\) eventually by subtracting all the earlier columns.
Every retained \(n>N/4\) has at most its first three harmonics through \(N\).
Hence \(\sum_{n\le N}|k_n|\le(11/6)W_T\), and \(k_n=0\) through \(N/4\).

For every admissible complex \(A\), the holomorphic quotient \(U=A/D\) satisfies \(\|U\|_\infty\le\Lambda e^{-M_S}\).
Indeed on circles approaching one, \(\min|D|\to e^{M_S}\) for each finite product.
The maximum principle on those circles needs no uniform choice of radius across products.
Equation (8) makes the second term of (14) bounded analytic for each input.
For bounded analytic functions, Parseval on increasing radii gives square-summable coefficients, hence radial \(L^2\) convergence and the same essential bound on the limit by an almost everywhere convergent subsequence.
The first term costs \(O(\Lambda H_3)\) by the kernel for \(t_+\eta_1(t)\).
The second costs at most \(\Lambda J/(bN)\) by cancellation of the two exponential factors.
Nonnegative spectra and \(\eta_1=1\) through one give (15) through degree \(N\) inclusive, with zero constant.

The multiplier \(p\) controls the \(L^1\) norm even when applied to a function with negative frequencies.
Its output \(V\) has strictly positive frequencies, so \(\Re V(x)+\Re V(-x)\) has coefficient \((\widehat V(n)+\overline{\widehat V(n)})/2\) at \(n>0\) and costs at most \(2\|V\|_1\).
For \(P_A\) the coefficients through \(N/4\) vanish.
Above that point and through \(N\), multiplying by \(N/n\) leaves \(k_n\) from \(A(0)=1\) and weights \(1-j/n\) for the other terms.
Taking the real part preserves the real target, giving (16) with \(2W_T\) and precisely the range \(1\le j<N\).

For \(D\) the series and derivative converge absolutely on the circle.
Orthogonality gives both sums in (17), since \(\bar D zD'=e^{2M_S}zD'/D\) there and each Poisson summand integrates to one.
The displayed Fejér kernel is nonnegative of integral one.
Its coefficients give the stated \(Q_d\) and squared error weights \(\min(1,j/(d+1))^2\le j/(d+1)\), including the omitted tail.
For \(P=e^{-2M_S}\bar Q_d P_D\) the extra factor has norm at most \(e^{-M_S}\).
At \(1\le n\le N-d\) the needed coefficients of \(P_D\) run only through \(n+d\le N\).
After using (15) one can replace \(\bar Q_d\) by \(\bar D\) in the product with \(D K_N\).
The exact result is \(K_N\), and each coefficient error costs at most
\[
 e^{-M_S}\|Q_d-D\|_2\|K_N\|_2\le2W_T\sqrt{J/(d+1)} .
\]
This order of replacement avoids needing any uncontrolled higher coefficient of \(P_D\).
The bound after multiplication by \(\|p\|_\infty\) applies also in the transition below \(N/4\), where the exact target is zero.

Both variations thus admit the same \(H_4\) independently of rank, endpoint and \(d\), using \(J/N\le M_0/L\) for \(L\ge1\).
Fix \(\varepsilon,K_1\) from v25 (9) at that cost, then \(K=\max(1,\lceil K_0+K_1\rceil)\).
For each fixed integer \(T>K\), an integer \(C_T\ge\max(1,(2W_T\|p\|_\infty/\varepsilon)^2)\) works.
Taking \(L\ge2C_TM_0\) as well as meeting the earlier thresholds ensures \(d=C_TJ\le N/2\).
When \(J=0\), \(D=Q_0=1\) and the approximation is exact.
For \(J>0\), \(\sqrt{J/(d+1)}\le1/\sqrt{C_T}\).
Stability on the integral prefix of \(e^{>}\) through \(N-d\) and (11) give the first part of (A).
The divisor operator at any such index only uses that prefix.

On the full interval an error at most \(\varepsilon\) would give total mass at most \(K\), whereas the \(T\) occupied entries cost at least \(T>K\).
Thus \(c_T=\varepsilon/(2(1+W_T))\) works in the second part by (16).
The maximum is nonempty since \(N\ge T\ge2\).
Both \(D\) and \(B_\Gamma\) qualify by unsigned inclusion with multiplicity and \(e^{M}\le\Lambda\).
For \(D\) the nonconstant squared mass is \(e^{2M_S}-1\), giving \(M_S\ge\tfrac12\log(1+c_T^2)\).
This excludes \(J=0\) at these ranks.
Summing the threshold \(Nu_\gamma\ge L\) gives \(J\le M_0 N/L\).
A witness for \(D\) satisfies \(k c_T^2\le e^{2M_S}J\le e^{2M_0}J\).
This sharper frequency bound uses the degree of the selected product and is claimed only for \(D\).

### Rank limits and small mass (lines 408–458)

With \(\Lambda=e^{M_0}\) the same \(K\) works for all fixed ranks.
Since \(K+1\) nonzero integers have absolute mass at least \(K+1\), \(n_{i,K+1}>n_{i,T}-C_TJ\).
Dividing by \(n_{i,T}\) gives (18), including the strict inequality and factor ten.
For a fixed pair \(r,s>K\), use \(T=\max(r,s)\) and \(q_i=10C_TM_0/\log b_i\).
The ratio lies in \([1-q_i,1/(1-q_i)]\) eventually, so the error is at most \(2q_i\) for \(q_i\le1/2\).
This is convergence along the original sequence for each fixed pair.
At \(T=K+2\) the gap is at least one, so convergence of the ratio forces both indices to diverge.
The deleted ranks have bounded mass by (5) at \(K\).
Their exponents take only finitely many values and their index ratios to \(n_{i,K+1}\) lie in \([0,1]\), so a single subsequence gives constant exponents and convergent ratios.
The further diagonal choice uses the eventual bound \(W_T\) separately at each fixed \(T\).
The argument asserts stabilization only on subsequences and gives no uniform estimate for arbitrarily growing ranks.

For (19) retain distinct constant-one integer polynomials and the two cost bounds in (1).
Only the exponents of the constant-one formal root through the given \(N\) must be integral.
The identity \(d_n=b e_n\) through \(N\) then still holds.
Choose \(H_2=H+H_0\) before \(K\), then \(T=K+1\) and for example \(\delta=\tfrac14\log(1+c_T^2)>0\).
If \(t_N\ge T\), the complementary interpolant restricts to \(n_T\) without increased cost.
Equations (3)–(5) at this shorter endpoint give (10) with \(\Omega\), with no estimate on \(r_\Omega\) assumed.
For the new threshold sublist \(S\subseteq\Omega\) the entire nonconstant squared mass is at most \(e^{2\delta}-1<c_T^2\), impossible by (A).
Now \(t_N<T\), so (3)–(5) apply at the original endpoint, including \(t_N=0\).
Subtracting the two known interpolants from the column density gives cost at most \(2W_T+H_2\) for \(r_\Omega\).
This same bound controls the exponent mass.
The threshold for \(b\) can be taken common to the two applications and independent of \(N,\Omega\).
There is no use of (12) on all of \(\Omega\), nor of integrality beyond \(N\).

### Dyadic determinants and the full question (lines 460–482)

Let \(P\) be as in line 463, with \(\mu\to0^+\) and all positive powers preserving degree.
For \(a=2^t\) the full conjugate lists give integral \(F_j\) by symmetry, with \(m(F_j)=j\mu\).
By the [full-power congruence](../../claims/Yin_C_G0911_v1.md#digits) at \(p=2\), reversal gives \(F_a\equiv F_{2a}\pmod{2a}\).
The [companion matrix argument](../../claims/Yin_C_G0345_v206.md#congruence) uses exponent \(t+1\) on every exterior power, retaining all multiplicities.
Thus \(F_a/F_{2a}=1+2azD_*\) with integral \(D_*\).
For \(a>1\), the scaled binomial coefficient of order \(l\) in its \(a\)-th root has valuation \(l-v_2(l!)\ge1\) at two for \(l\ge1\).
At odd primes the recursion divides by a unit.
This checks the [witness-one calculation](../../claims/Yin_C_G0858_v4.md#root-test), with \(a=1\) immediate.
Writing \(G_a^a=F_a/F_{2a}\), the orientation here gives exactly
\[
 X/Y=\big((A_0/B_0)G_a(-z)/G_a(z)\big)^a .
\]
The root is an integral unit series, including after any allowed corrections.

The largest conjugate modulus \(\rho\) exceeds one.
A base of modulus \(\rho^{2a}\) in \(F_{2a}(z)\) cannot be lost to a smaller power or a torsion factor.
Two opposite \(2a\)-th powers would identify distinct conjugates at power \(4a\), contrary to degree preservation.
This leaves a nontorsion zero and ensures \(X-Y\ne0\).
The two signs of each power give \(M=2(a+2a)\mu=6a\mu\), and the entire exterior list \(\Gamma\) is independent of \(A_0,B_0\).
At the first dyadic crossing of \(u>0\), \(u\le a\mu<2u\) eventually and \(a\to\infty\).

Failure of divergence in (B) gives a bounded subsequence of the nonnegative normalized infima.
Choosing corrections within one in normalized cost fixes \(C_0\) there, and bounded \(a\mu\) fixes \(M_0\).
At \(T=K+1\) the second part of (A) contradicts uniform decay over all \(k\ge1\), even though the witnessing indices may vary with the corrections.
For the last assertion “normalized” means \(A(0)=1\) as in (A).
A multiple of the full product is divisible by every selected product with multiplicities.
Take a single \(\Lambda\) at least \(e^{M_0}\) and the uniform supremum bound before choosing \(K\).
The same contradiction applies.
No lower house fraction, bound on the number of exterior bases, or attainment of an infimum is used.
Decay at each fixed frequency alone would not give this contradiction.
Neither the required uniform decay nor an opposing linear upper bound is proved, so there is no decision of the unrestricted gap.

### Source completeness and prior evidence

The [Smy71 definition](../literature/Smy71/Yin_U001.md#smy71-inner-products) at line 55 covers normalization.
For the classical boundary derivative at lines 204–210, v29 gives the calculation but omits the corresponding attribution.
I verified [Garcia, Mashreghi and Ross, GMR18, arXiv:1512.05444v2, §7, p. 14, (7.2)–(7.4)](../literature/GMR18/Yin_U001.md#gmr18-u001) against the rendered [original page](../../literature/pdf/GMR18.pdf#page=14).
Apply (7.3) to \(e^{-M_S}B_S\) with zeros \(1/\gamma\) repeated by occurrence.
Constant scaling cancels in the logarithmic derivative and contributes \(e^{M_S}\) in the absolute derivative.
The [earlier coefficient identities](../../claims/Yin_C_G0461_v1.md#exact-blaschke-two-moment-budget) also display the Parseval calculation in an arithmetic setting.
The argument in v29 works directly for its arbitrary finite lists.
The appropriate source follow-up is to cite that GMR18 passage alongside the derivative formula.
This is attribution only and leaves no missing mathematical step.
The Tao06 attribution above matches the stated comparison.
I found no further substantive source issue.

I compared the selected findings [R1543](Yin_R_G1543_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding) and [R1545](Yin_R_G1545_v1.md#finding) at their radial, finite interpolation, power, reflection and Poisson interfaces.
The first 14,112, 35,016 and 40,058 bytes of v24, v25 and v26 respectively reproduce the reviewed SHA-256 values, with assessments following those prefixes.
The current v20, v22 and C0147 v210–211 digests also match the inputs identified in R1544.
I compared [R1522](Yin_R_G1522_v1.md#finding), [R1483](Yin_R_G1483_v1.md#finding) and [R1383](Yin_R_G1383_v1.md#finding) for the corresponding power, reflection and Fourier calculations.
I checked the actual passages without assuming identity of older file states.
No shifted-limit conclusion from v26 or superlinear estimate from v25 is a premise.

I accept the recorded primary-source statements at the checked hypotheses and normalization, including Ahlfors (1935), §21 (B₁) for the disk input as inspected in R1543, the [modulus-one prime estimate](../literature/Ked07/Yin_U001.md#siegel-walfisz) with error exponent three and [San20 v5](../literature/San20/Yin_U001.md#local-regularity) at the finite-group scope and source qualifications of R1544.
In particular v211 uses Sanders's estimates before the near-integer iteration and sets both smoothing parameters to \(1/(128M)\).
I did not re-audit entire external proofs, determine priority, compute numerical thresholds or perform proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v29 statement](../../claims/Yin_C_G0917_v29.md#statement) | Entire fixed statement, (1), formal normalization, support and scope of all consequences. |
| [Finding](#finding) | [v29 lists](../../claims/Yin_C_G0917_v29.md#lists) | (2), signs, conjugation, multiplicities, boundary modulus, interpolation and free mean. |
| [Finding](#finding) | [v29 uniformity](../../claims/Yin_C_G0917_v29.md#bounds) | Both conclusions of (A), quantifiers, every admissible multiple and the mass, count and frequency bounds. |
| [Finding](#finding) | [v29 reflection](../../claims/Yin_C_G0917_v29.md#reflection) | (3)–(5), arbitrary endpoint, threshold equality, scaling, variation and fixed-rank recursion. |
| [Finding](#finding) | [v29 smoothing](../../claims/Yin_C_G0917_v29.md#smoothing) | (C) for arbitrary finite signed conjugation-invariant lists with the stated total mass and interpolation bounds. |
| [Finding](#finding) | [v29 scales](../../claims/Yin_C_G0917_v29.md#scales) | (6)–(7), real dyadic scales, plateau endpoints, both signs, mean deletion and count-independent summation. |
| [Finding](#finding) | [v29 derivative](../../claims/Yin_C_G0917_v29.md#derivative) | (8)–(9), pole cancellation, angular variation, positive frequencies and derivative cutoff. |
| [Finding](#finding) | [v29 commutator](../../claims/Yin_C_G0917_v29.md#commutator) | Circle maximal estimate for measures, both kernels, common dominating measure, translation loss and uniform exceptional sets. |
| [Finding](#finding) | [v29 first quarter](../../claims/Yin_C_G0917_v29.md#interior) | (10)–(11), sublists, exceptional integral, exact prefix and rank-independent bound. |
| [Finding](#finding) | [v29 endpoint](../../claims/Yin_C_G0917_v29.md#endpoint) | (12)–(16), shallow interpolation, harmonics, analytic quotient, boundary values, complex coefficients and full endpoint. |
| [Finding](#finding) | [v29 spacing](../../claims/Yin_C_G0917_v29.md#spacing) | (17), Fejér error, inclusive shortened endpoint, stability, all constant choices and proof of (A) under (10). |
| [Finding](#finding) | [v29 ranks](../../claims/Yin_C_G0917_v29.md#ranks) | (18), both numerical factors, original sequence for fixed pairs, divergence, deletion and subsequence assertions. |
| [Finding](#finding) | [v29 small mass](../../claims/Yin_C_G0917_v29.md#small-mass) | Both bounds in (19), finite integrality, shortening and restoration, dependence on the three fixed bounds. |
| [Finding](#finding) | [v29 dyadic application](../../claims/Yin_C_G0917_v29.md#dyadic) | (B) and normalized multiples, degree, total measure, arbitrary corrections, fixed window and limits for unrestricted Lehmer. |
| [Finding](#finding) | [v24 radial estimate](../../claims/Yin_C_G0917_v24.md#statement) | (1) for distinct integer pairs at arbitrary endpoints, including common factors and empty prefixes. |
| [Finding](#finding) | [v24 successive coefficients](../../claims/Yin_C_G0917_v24.md#conclusion) | Scaled first discrepancy, occupancy and absorption, division by the formal root order. |
| [Finding](#finding) | [v25 finite argument](../../claims/Yin_C_G0917_v25.md#finite) | Finite hypotheses of the one-sided pairing, sieves, local period and recovery used for (7). |
| [Finding](#finding) | [v25 interpolation](../../claims/Yin_C_G0917_v25.md#interpolation) | (7), finite integer prefixes with unrestricted mean, and the sampled kernel bound at real scales. |
| [Finding](#finding) | [v25 approximation](../../claims/Yin_C_G0917_v25.md#approximation) | (9) with tolerance and mass bound depending only on the common variation bound. |
| [Finding](#finding) | [v25 dyadic convention](../../claims/Yin_C_G0917_v25.md#dyadic) | The rotated pair in (14) and its hypotheses, without using the lower bound there. |
| [Finding](#finding) | [v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Conventions and (2)–(4) through the single endpoint, rederived in v29. |
| [Finding](#finding) | [v26 exterior test](../../claims/Yin_C_G0917_v26.md#test) | Poisson modulation (8) for sublists and the scope of the introductory comparison only. |
| [Finding](#finding) | [v22 Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursion, uniqueness and multiplication of exponents through finite order. |
| [Finding](#finding) | [v22 dyadic root](../../claims/Yin_C_G0917_v22.md#power) | Congruence, local extraction, reversed rotation and survival at maximal modulus. |
| [Finding](#finding) | [Divisor convention](../../claims/Yin_C_G0909_v7.md#coefficients) | Divisor weights and reflected linear logarithms only. |
| [Finding](#finding) | [Harmonic columns](../../claims/Yin_C_G0147_v130.md#coordinates) | Positive coefficients in (2), radial square limit and uniform column norm. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm and probability normalization in one variable. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2) with boundary roots and scaled polynomials. |
| [Finding](#finding) | [Blaschke convention](../literature/Smy71/Yin_U001.md#smy71-inner-products) | Finite product definition and unit boundary modulus only. |
| [Finding](#finding) | [Derivative attribution](../literature/GMR18/Yin_U001.md#gmr18-u001) | arXiv v2, p. 14, (7.2)–(7.4), normalized product derivative and local scaling, attribution only. |
