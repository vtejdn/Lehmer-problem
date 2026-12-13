---
author: Yin
---

# Independent whole-proof review of the quantitative interpolation bounds in C917 v109

## Finding

**I recommend acceptance of (1) and (2) and the applications through line 274 at their stated scopes.**
I found no mathematical gap, incorrect quantitative bound or unresolved necessary premise.
The loss from summing over the wide band still permits exponentially many small shifts.
The final norm estimate uses a different band of bounded frequency ratio.
In the exterior comparison the full coefficient at the first mass crossing is controlled, including when that crossing occurs at the last available index.

I reached this finding at 2026-12-13T07:57 UTC for Yin, the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with the fixed assignment, local rules and mathematical inputs, without proposer discussion, defense or a prior verdict on v109.
I reconstructed the argument and checked the required dependency premises before consulting the earlier project findings listed below.
I verified the [complete v109 input](../../claims/Yin_C_G0917_v109.md#statement), lines 1–274, 17,332 bytes, SHA-256 `B5524DAAF31341CAF1086ED4A67068F39EEFDEE6DF4C6C4225F0CE8EA2147CE1`.
The supplied integrated base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The digest identifies the working input independently of that commit.
This is a mathematical review and makes no adoption or Task decision.

### Local tests and occupation, lines 10–94

With probability arclength and transform \(\int z^{-n}\,d\sigma\), the polynomial with the prescribed positive coefficients realizes each finite test.
The test at \(m=n\) bounds \(|y_n|\) by \(W_H(y)\).
One can choose a measure within twice this common bound at each required scale, using zero if the norm vanishes.
Neither attainment nor agreement of the measures enters the proof.

In [v105 (3)–(4)](../../claims/Yin_C_G0917_v105.md#bands), two differences of a rescaled smooth band symbol at scale \(D\ge1\) give the kernel bound \(O(\min(D,1/(D\|t\|_{\mathbb T}^2)))\), hence bounded integral.
This also holds for a continuous truncated positive part with first derivative of bounded variation, since the absolute second differences sum to \(O(D^{-1})\).
For \(D_j=m2^{-j}\ge1\), the partition through \(j=J\) sums to \(1-\chi(2^{J+1}n/m)\) at \(1\le n\le m\), exactly one when \(J\) is the last scale.
Below the top scale each piece uses only \(n\le\lfloor D_j\rfloor\).
Multiplication by \(\lfloor D_j\rfloor/m\) restores the weights \(n/m\), with total multiplier sum at most two.
The resulting analytic polynomial has zero constant and cost \(O(W_H(y))\).

For an exact band use the partition based at \(H\) and multiply each piece by \(\lfloor D_j\rfloor/n\) on its support away from zero.
There are \(O(k)\) pieces and the band kills every integer above \(H\).
Pullback under \(n\mapsto ln\) preserves the rescaled derivative bounds and changes the octave count by at most a constant.
Substitution of \(z^l\) preserves the norm, and reflection costs at most a factor two.
Expanding \(K_Z\) costs at most \(\prod_{p\le Z}(1+1/p)\ll\log(2Z)\).
At a real endpoint \(T_0\) the single band times \(\lfloor T_0\rfloor/n\) applied to the measure there costs \(O(C)\), with free coefficients above \(T_0\).
These estimates are linear in the norm with absolute constants.

Set \(L=\log(2+A)\), \(F=\log L\), \(X=L^{1/10}\), \(C=X/F^3\) and suppose \(W_H(Je)\le C\) as \(A\to\infty\).
The inverse weights \(\mu_{\rm M}(l)/l\) compose with \(J\) to give \(d^{-1}\sum_{l\mid d}\mu_{\rm M}(l)=\mathbf1_{d=1}\).
Truncation at \(A^6\) costs \(O(CL)\).
After expanding the remaining \(y\)'s, the absolute weight at \(d>A^6\) is at most \(2/\sqrt d\) by divisor pairing.
Each range \(D\le d<2D\) uses at most \(A\) at indices \(n/d\in I_{n/D}\) when nonempty.
The remainder is \(O(A/A^3)\), so \(\max|e_n|\le L^2\) eventually.

The squared norm of the column from \(i\) on \(I_T\) is at most \(\sum_{l>T/(2i)}l^{-2}\ll i/T\), also for a subset of its harmonics.
Summing successive halves below \(T/D\) costs \(O(A/\sqrt D)\).
At \(D=A^4\) this gives \(O(1/A)\), and the later \(O(L)\) octaves have squared input norm \(O(AL^3)\).
Their harmonic weights sum to \(O(L)\), giving even \(O(\sqrt A\,L^{5/2})\) for the combined norm in (3).

At a maximizing \(T_0\), the occupied indices in \(I_{T_0}\) contribute only their first harmonics through \(T_0\).
An index at \(T_0/2\) belongs to the earlier list.
On the endpoint band the old columns cost \(O(1/A)\), and the remaining \(s_1\) earlier entries cost \(O(L^2\sqrt{s_1})\) before the harmonic sum.
This verifies the error \(O(L^3\sqrt{1+s_1})\) on the entire half-line through \(T_0\).

For \(D=\lceil L^{12}\rceil\), let \(P_j\) be the signed averages of the \(b_j=(1+s_1)D^{j+1}\) consecutive occupied frequencies.
They have supremum at most one and quadratic norm \(b_j^{-1/2}\).
Retaining the mean and doubling the negative spectrum of \(|P_k|\) gives real part \(|P_k|\) and quadratic norm at most \(\sqrt{2/b_k}\).
Exponentiating the negative sum of these functions over later groups gives the [v210 factors](../../claims/Yin_C_G0147_v210.md#occupancy) with nonpositive spectrum, by Poisson approximation and the unit Lipschitz bound on the right half-plane for \(\exp(-z)\).
The last factor is one and otherwise \(\|T_j-1\|_2\le\sqrt{2/b_{j+1}}/(1-D^{-1/2})\).
Telescoping with \(t(1-e^{-1})\le1-e^{-t}\) for \(0\le t\le1\) bounds the combined supremum by \((1-e^{-1})^{-1}\).

The undamped pairing averages magnitudes at least one with error \(O(L^3/\sqrt D)\).
The difference \(P_j(T_j-1)\) sees at most the first \(2b_j\) occupied indices and no free high frequencies, giving error \(O(L^2/\sqrt D+L^3/D)\).
Both errors tend to zero uniformly in the block index.
Thus the number \(r\) of complete groups is \(O(C)\), and \(A/L^2\le |I|\le2(1+s_1)D^{r+1}\) even if \(r=0\).
Since \(CF=o(L)\), subtracting one from the resulting lower bound for \(1+s_1\) and dividing by \(O(L)\) earlier octaves preserves \(\log s\ge L-O(CF)\).
Together with \(s\le A\), \(T\ge s\) and \(2T\le H\), this proves (4).

### The two sieves and extraction, lines 99–143

Cancellation in \(K_ZJ\) leaves precisely the indices \(l\) supported on primes above \(Z\), including \(l=1\).
At \(Z=A^6\) every other retained harmonic on \(I_U\) starts below \(U/Z\).
Thus the \(O(L)\) octaves of the first smooth band contribute total quadratic error \(O(\sqrt L/A^2)\), also after reflection.
This covers a lower edge below one.
The exact real even taper has zero constant, \(L^1\) norm \(O(CL^2)\) and absolute coefficient sum \(O(AL)\).

For [v89 (6)](../../claims/Yin_C_G0917_v89.md#witnesses) at \(q=2\), the polynomial density bounds the list norm.
Random divisibility restrictions are averages of rotations, giving the factor \(t^j\) for \(j\) failed conditions.
Truncation at \(a=\lceil10\log_2(2+\sum|b_n|)\rceil=O(L)\) costs at most one for \(0\le t\le1/2\).
After \(t=(1-\cos\theta)/4\), the second derivative at zero gives one quarter of the single-failure list.
Summing squared frequencies times cosine coefficient norms costs \(O(CL^2a^3)\).
For \(r>0\) private witnesses the signed sums are distinct since neither a witness nor its double vanishes modulo its own odd prime power and all others vanish there.
Only linear terms of the cosine product pair with the single-failure list.
At \(\lambda=r^{-1/2}\) the product supremum and coefficient quadratic norm are at most \(e^{1/2}\), and the pairing has modulus at least \(\sqrt r\).
Hence \(r\ll C^2L^{10}\ll L^{11}\).

Eventually \(y_0<R<Y<B\), \(10^5 B^2<A^2\) and \(T/B^3\to\infty\).
For each fixed \(n,Z\) in (5), the tail \(l>A^4\) costs \(O(A^{-3})\) by dyadic summation.
For the other nontrivial contributions, \(T/A^6\le n/l\le 3T/(2Z)<T/3\).
In a maximal coprime subfamily the full \(p\)-power of \(n\) for a prime of one divisor fails at its own quotient and divides the others.
Taking **all** prime factors of those divisors gives a covering set of size \(O(L^{12})\), since each has \(O(L)\) factors.
The set can depend on \(n,Z\), as the estimate is pointwise.
Each prime costs \(O(L/p)\) in reciprocal weight.
Including \(\max|e_n|\le L^2\) gives \(O(A^{-3}+L^{15}/Z)\).
Here \(L^{-85}=o(L^{-70})\), \(L^{15}e^{-100X}=o(e^{-80X})\) and \(A^{-3}\) is negligible for both.
The global estimate \(\sup_{j\le H}|\tau_j|\ll C X\) uses the product bound directly.

The positive part of the wide band ends at \(2T\le H\).
Its \(O(X^2)\) octaves give \(2\|U\|_1\le M=C_1 C X^2\log(2L)\ll X^3/F^2\) with absolute \(C_1\).
The quadratic norm costs \(O(X\log(2y_0)\sqrt A\,L^3)\ll\sqrt A\,L^4\) by (3) and the octave bound for each dilation.
The plateau contains \(S_0\).
Pairing with the polynomial of matching phases there gives
\[
 (7/8)s\le M^{1/2}D_*^{1/2}s^{1/4} E(S_0)^{1/4}
\]
by interpolation and expansion of the fourth moment.
Since \((7/8)^4>1/4\), this gives \(E(S_0)\ge s^3/K_0\) without any smallness condition outside \(S_0\).

In [v208 through (3)](../../claims/Yin_C_G0147_v208.md#energy), sums of multiplicity at least \(s/(2K_0)\) give at least \(s^2/(2K_0)\) edges with at most \(2K_0s\) distinct sums.
Writing \(\xi=1/(2K_0)\), a random right neighborhood has expected squared size at least \(\xi^2s^2\) and at most \(\xi^2s^2/100\) expected ordered pairs with fewer than \(\xi^2s/100\) common neighbors.
Subtracting 50 times this count gives a neighborhood of size \(b\ge \xi s/\sqrt2\) with at most \(b^2/50\) bad pairs.
Deleting vertices with more than \(b/4\) bad partners leaves at least \(b/2\) vertices in \(A_0\).
Each pair of survivors has at least \(b/2\) common good partners in the original neighborhood, hence \(\gg\xi^5s^3\) four-edge walks.
The four sums determine the walk given its start and have alternating sum equal to the endpoint difference.
Keeping one pair per difference gives \(|A_0-A_0|\ll K_0^9s\).
For a nonempty \(Z\subseteq-A_0\) minimizing \(q=|Z+A_0|/|Z|\), an overlap of size \(t\) when adjoining a translate of \(Z\) already covers at least \(qt\) points after addition of \(A_0\).
Summing successive increases gives \(|A_0+A_0|\le |Z+A_0+A_0|\le q^2|Z|\) with \(q\ll K_0^{10}\).
Thus \(|A_0|\gg s/K_0\) and one may use \(2\le K_1\ll K_0^{20}\).
By (4) and (6), \(\log K_0=O(CF)\), so \(\log|A_0|=L-O(CF)\) and \(\ell=\log(2K_1)=O(X/F^2)\).

### Quantitative shifts and the period, lines 143–177

Choose the prime \(p_0>8T\) sufficiently large after fixing \(U\).
Centered sampling preserves frequencies and pair sums, and gives finite transform \(p_0^{-1}U(e^{-2\pi i j/p_0})\).
The sum of its absolute values tends to \(\|U\|_1\le M/2\), so the transferred function \(u\) has Fourier algebra norm and supremum at most \(M\).
The size of \(p_0\) incurs no further loss.

In [Sanders v5](../literature/San20/Yin_U001.md#local-regularity), Proposition 8.1 applies since the nonempty set has the same doubling ratio with Haar probability.
Intersect its Bohr system with the single-character interval of width \(w/p_0\), \(w=T/(10^6B^3)\).
At radius \(a\) the quarter interval has at least \(\max(1,a/4)\) points and its differences lie in the half interval.
Hence ordinary quarter-scale covers bound the difference covers by \(O(1)\) at each relative scale and \(O(B^3)\) for \(A_0\subset[0,T]\) at scale one, including singleton cases.
Lemmas 2.4, 3.5 and 3.7(i) give
\[
 d_0=\max(1,\dim\mathcal B^0)\ll 1+\ell^3\log^4(2\ell)\ll X^3,
 \qquad \log\mathcal C^\Delta(A_0;\mathcal B^0_1)\ll X^3+\log B .
\]
The lower bound for every probability on the first scale survives restriction.
Its negative logarithm is \(O(\ell\log(2\ell))=O(X/F)=o(X)\).

In Proposition 7.1 use \(p_*=\lceil500X\rceil\) and \(\delta_{\rm S}=\kappa=1/(128M)\).
For \(v=u*\rho\) the translated \(L^{p_*}(\nu)\) error is at most \(1/128\).
Lemma 4.2 with \(2\kappa\) gives oscillation at most \(1/64\) under every shift in \(W=\mathcal B'_\kappa\).
Thus the error of \(u(n+\cdot)\) against \(v(n)\) is at most \(3/128<1/32\).
Only the testing probability \(\nu\) needs support on \(W\).

All logarithms of \(2M d_0,2p_*M^2,4/\kappa\) are \(O(F)\).
The two scale-one logarithmic costs and then the cost of Lemma 3.8(i) satisfy
\[
 \begin{aligned}
 M d_0\log(2M d_0)&\ll X^6/F,\\
 p_* M^3\log^3(2p_* M^2)&\ll X^{10}/F^3,\\
 (d_0+p_* M^2\log^2(2M))\log(4/\kappa)&\ll X^3 F+X^7/F .
 \end{aligned}
\]
In particular \(X^7/F=o(X^{10}/F^3)\).
This verifies the combined majorant in v109, including the scale change, since \(X^{10}=L\).
The initial log cover and all increases total \(o(L)\).
Ordinary covering therefore gives \(|W|\ge\exp(L-o(L))\) and symmetric lifts \(|b|<w\).
Counting multiples of their positive gcd \(h\) gives
\[
 J_0=\lfloor T/(100h)\rfloor\ge 5000B^3(|W|-1)-1\ge\exp(L-o(L)).
\]
It dominates every fixed product of powers of \(B,R,L\), since \(\log B=10000X^2=o(L)\).

On \(I^*=[T/(1000B),4T/3]\) all shifts stay on the plateau without wraparound.
Some support point gives error at most \(1/32\), so \(v(n)\) lies within \(1/32+L^{-70}<1/16\) of a unique integer \(\beta(n)\).
A differing \(e_{n+b}\) forces error above \(1/8\), giving probability at most \(4^{-p_*}\).
Two such rounded values a shift apart agree since \(2/16+1/64<1\).
The reflected \(\nu\) is admissible in Proposition 8.1.
Some translate meets \(A_0\) with probability at least \(\exp(-o(X))>4^{-p_*}\).
Its center has a lift within \(w\) of \(A_0\), in \(I'=[T/(500B),6T/5]\), forcing a nonzero rounded value.

For congruent points in \(I'\), symmetry and Bézout give a sum of shifts equal to their difference.
Choosing a remaining step towards the target whenever away from it is possible by the sign of the outstanding sum.
Overshoot is at most \(w\), less than both margins to \(I^*\).
Equality along this path gives \(\alpha\) on every residue modulo \(h\), since the length of \(I'\) exceeds \(h\).
Each value equals some \(e_{n+b}\), so \(\|\alpha\|_\infty\le L^2\le L^3\).

For \(m\ge T/(300Bh)\) consecutive terms of step \(h\) in \(I'\), translation changes at most \(2w/h\) terms in symmetric difference and preserves the periodic values.
Averaging the exception bound therefore loses at most \(600/(10^6B^2)\) in proportion, even if translated endpoints leave \(I'\).
Multiplying the total proportion by \(2L^3\) gives \(o(e^{-80X})\), since \(500\log4>80\).
With (5) this gives both errors \(L^{-69}\) and \(e^{-79X}\) in v90 (15).
For \(0\le x<h\), the progressions \(x+jh\), \(J_0<j\le2J_0\), are disjoint in \([T/101,T/30]\).
Each nonzero residue gives at least \(J_0/2\) occupied entries.
A fixed number of octaves covers them, so \(1\le |S_\alpha|\ll A/J_0\) and \(\log|S_\alpha|\le L\) for the support on the quotient.

### Primitive orders and the final contradiction, lines 179–195

For the indicated squarefree \(2\le d\le R\), use the **uncut** lists in [v90 (17)](../../claims/Yin_C_G0917_v90.md#recovery).
Inverting the intermediate prime factors gives \(u_n=\sum_{k\in\mathcal K}(D_k\tau)_n/k\) coefficientwise, with all powers of primes in \((y_0,Y]\) allowed.
Only divisors of \(n\) enter.
Since \(d\in\mathcal K\), all multiples of \(d\) regroup exactly to \(d^{-1}D_d u\) before truncation.
On the complement, \(\theta=1/(100X)\) gives \(B^{-\theta}=e^{-100X}\) and \(p^\theta\le e\) for \(p\le Y\).
Expanding the log product with summable quadratic remainder gives
\(\sum_{k\in\mathcal K,\,k>B}k^{-1}\ll e^{-100X}(\log Y)^e\), and the untilted sum over all \(k\) is \(O(\log Y)\).
After multiplying the pairing error by \(d\), the tail costs \(O(d^2 C X e^{-100X}(\log Y)^e)=o(1)\) uniformly.

For \(n_j=dx+jh\), \(0\le x<h\), \(J_0<j\le2J_0\), one has \(T/101<n_j\le (2J_0+R)h<T/30\) eventually.
For \(k\le B\), each contributing class modulo \(k\) gives quotients in \([T/(101B),T/30]\subset I'\) with step exactly \(h\), even when \((k,h)>1\).
Its length is at least \(\lfloor J_0/k\rfloor\ge T/(100Bh)-2\ge T/(300Bh)\).
For \(d\nmid k\) the replacement of \(\tau\) by \(\alpha\) costs at most \(d e^{-79X}\) before weighting, since relative class sizes sum to at most one.
The replacement is \(k\)-periodic in \(j\).
Each primitive character on a class has ratio of order \(d/(d,k)>1\), so the complete mean vanishes.
The incomplete part has at most \(dk\) terms of size \(dL^3\).
After weighting and summation the error times \(d\) is \(O(d^2 e^{-79X}\log Y+L^3d^3B/J_0)=o(1)\).

In the regrouped term take classes modulo \(d\).
The Ramanujan sum \(c_d(j)=\prod_{p\mid d}(p\mathbf1_{p\mid j}-1)\) has mean modulus at most \(2^{\omega(d)}\le L^4\).
Inside the factor \(1/d\), replacing \(u\) costs at most \((1+d/J_0)L^{-65}\) and completing the mean costs \(O(L^3d^2/J_0)\).
With \(d_1=(d,h)\) and \(d_2=d/d_1\), the contributing residues are \(j=d_2i\), with \(c_d(d_2i)=\varphi(d_2)c_{d_1}(i)\).
Writing \(i=\sum_{p\mid d_1}(d_1/p)i_p\bmod d_1\) gives independent uniform coordinates and shifts \(i_ph/p\).
Each weight \(p\mathbf1_{i_p=0}-1\) gives identity minus the subgroup average \(P_p\).
Thus
\[
 T_d(x)=\frac{\varphi(d_2)}{d\,d_2}\,Q_d\alpha(x)+o(1/d),
 \qquad Q_d=\prod_{p\mid d_1}(I-P_p),
\]
including \(d_1=1\), \(d_2=1\), \(h=1\) and repeated prime factors of \(h\).

The order-\(p\) subgroups form a direct sum since the other primes isolate each component by multiplication.
Keep the coset label in the coordinates of a uniform point of \(S_\alpha\).
Given this label and the other coordinates, the remaining coordinate is uniform on its fiber of size \(k_p\).
The chain rule and concavity under mixing imply \(\sum_{p\mid h}\mathbb E\log k_p\le\log|S_\alpha|\).
At most \(L^{11}\) expectations exceed \(L^{-10}\), independently of the earlier prime cover.
For the remaining \(p\mid h\) above \(y_0\), counting measure gives
\[
 \|P_p\alpha\|_2^2=\langle P_p\alpha,\alpha\rangle
 \le L^6|S_\alpha|(p^{-1}+L^{-10}/\log2)\ll L^{-4}\|\alpha\|_2^2,
\]
by bounding the probability of \(k_p\ge2\).
Now keep only orders \(d\) avoiding the exceptional primes.
In telescoping \(I-Q_d\), each term projects onto the intersection of the current subgroup-invariant functions with the kernels of the preceding averages, by commutation.
Since \(\omega(d)\le X/\log 2\), this gives
\[
 \langle Q_d\alpha,\alpha\rangle\ge
 \big(1-O(\omega(d)L^{-4})\big)\|\alpha\|_2^2
 =(1-o(1))\|\alpha\|_2^2.
\]
Integrality gives \(\|\alpha\|_1\le\|\alpha\|_2^2\), so some \(x_d\in S_\alpha\) has \(|Q_d\alpha(x_d)|\ge1-o(1)\).
As \(\varphi(d_2)/d_2\ge1-\omega(d)/y_0\), we have \(|T_d(x_d)|\ge1/(2d)\).

Splitting off primes through \(y_0\) from the harmonic sum through \(R\) leaves reciprocal mass \(\gg X/\log y_0\).
Squares and excluded primes cost \(O((1+X)(1+L^{11})/y_0)\).
Summing squarefree divisors first gives \(\sum_{n\le R}2^{\omega(n)}/n\le(1+X)^2\), so the further loss is at most \((1+X)^2/L^4\).
Removing one leaves \(\gg X/F\).
The final band supported on \([T/200,T/20]\) and its reflection covers the required plateau and costs \(O(CF)\) by v105 (4).
The phase from \(dx_d\) has modulus one, and shifting the length-\(J_0\) geometric sum preserves its modulus.
For each circle parameter \(t\), at most one reduced fraction lies within strict distance \(1/(2R^2)\) of \(ht\bmod1\).
Its normalized kernel costs at most one and the other \(O(R^2)\) kernels cost \(O(R^2/J_0)\) each.
Integration gives \(X/F\ll(1+O(R^4/J_0))CF\ll X/F^2\), impossible.
This rules out every unbounded sequence violating the strict inequality in (1), with an absolute, unspecified threshold.

### First crossing and comparison for small exterior depth, lines 197–239

Conjugation preserves the weights, so \(r\) is real.
Each label contributes its depth to \(\delta\), even with zero weight or exact cancellation.
At \(1/\gamma\) the residue of \(\sum n r_n z^n\) is \(-\gamma^{-1}\sum_{\gamma_j=\gamma}w_j\) by the geometric series.
Reflected poles lie outside the disk.
A surviving interior pole precludes bounded \(|r_n|\), since a bounded list would give convergence throughout the open disk.
Thus \(H_*\) exists without any lower bound on separation or on the magnitude of the surviving weight.

Write \(V=\delta^{-1/2}\), \(C_x=1+W_{H_*}(Je-r)\).
If \(C_x>V\), the lower bound \(V-1\) already suffices for small \(\delta\).
Otherwise \(|y_{H_*}|>4V-(V-1)>3V\).
If all octave masses were at most \(V\), the divisors \(2^j\le l<2^{j+1}\) would use indices \(n/l\in I_{n/2^j}\), giving \(|y_n|\le2V\).
Since \(I_T\subseteq I_{\lfloor T\rfloor}\), the first integer mass crossing \(N\le H_*\) exists.

I checked the calculations in [v106 (2)–(3)](../../claims/Yin_C_G0917_v106.md#bounds) with only its additional list and with variable \(V,C_x\).
For \(u_j=\log|\gamma_j|\) and \(m u_j<1\), the radial difference divided by \(n\) is the phase \((\gamma_j/|\gamma_j|)^n\) times \(\int_0^{u_j}(e^{vn}+e^{-vn})\,dv\).
For \(0\le n\le m\) the integrand equals \(e^{vm}(e^{-v|n-m|}+e^{-v|n+m|})\).
Two modulations of a Poisson probability and rotation give cost at most \(2|w_j|u_j e^{mu_j}\), summing to at most \(2e\delta\).
The truncated positive part at \(n/m\) gives the analytic shallow term at cost \(O(\delta)\).

For the retained labels \(m u_j\ge1\), the factor \(D_j\) has zero \(a_j=1/\gamma_j\) and constant one.
The germ \(-w_j zD'_j/(mD_j)\) supplies \(w_j(\gamma_j^n-\bar\gamma_j^{-n})/m\) at \(n>0\).
On the boundary \(zD'_j/D_j=(1-|a_j|^2)/|z-a_j|^2\) has integral one.
Thus the cost is at most \(\sum_{\rm retained}|w_j|/m\le\delta\).
The unsigned product \(D\) clears all interior poles, including repeated labels, and has boundary modulus \(\exp(\sum_{\rm retained}u_j)\le\exp(\delta)\).
Multiplying the sum of the two terms and the analytic extension of \(x\) by \(D\) gives \(P_m\) holomorphic past the circle with the required congruence and norm \(O(C_x)\), uniformly even for an empty product.

For \(m\le N\) write \(Y_m=Y_m^{<}+e_m z^m\).
In \(Y_m^{<}\) the column from \(i<m\) has value \(i e_i/m\) at \(\lfloor m/i\rfloor\) harmonics, hence norm at most \(|e_i|\sqrt{i/m}\).
The top octave with \(m\) removed lies in \(I_{m-1}\) for \(m\ge2\) and is empty at one.
All earlier octaves obey the bound \(V\), so \(\|Y_m^{<}\|_2\le V/(1-2^{-1/2})\).
Since \(D(0)=1\),
\[
 |e_m|\le\|P_m\|_1+\|D\|_2\|Y_m^{<}\|_2\ll C_x+V .
\]
This controls the possible jump at \(N\) without presuming the new mass bound.
Thus \(\|Y_m\|_2\ll V\) through \(N\) and \(V<A\le V+|e_N|\ll V\) on this prefix.

The density \(P_m+(1-D)Y_m\) agrees through degree \(m\), since its difference from \(Y_m\) is \(P_m-DY_m\).
The constant coefficient gives \(\|D-1\|_2^2=\|D\|_2^2-1\le(e^2-1)\delta\).
The correction therefore costs \(O(\sqrt\delta V)=O(1)\), yielding \(W_N(y)\ll C_x\) with an absolute constant.
For \(L_\delta=\log(1/\delta)\), \(\log(2+A)=L_\delta/2+O(1)\), so the ratio of the two \(\Psi\) values tends uniformly to \(2^{-1/10}\).
Since \(\Psi(L_\delta)\to\infty\), (1) absorbs the additive one in \(C_x\) and gives (2) before taking the infimum.
The auxiliary crossing \(N\) can depend on the integers, while the tested horizon \(H_*\) is fixed by the exterior list.

### Integral germs, Salem example and shorter horizon, lines 241–274

I use “integral germ” in the [v104 sense](../../claims/Yin_C_G0917_v104.md#application), requiring \(\prod_i P_i^{c_i}\in1+z\mathbb Z[[z]]\) with the powers one at zero.
This is a hypothesis on the product for real exponents.
Multiplication by \(A_1/B_1\) preserves it by unit division.
After removing earlier binomial factors, negating the next coefficient determines the next integral Euler exponent.
Taking the negative formal logarithm gives \(Je\) at every finite degree.

For each \(1-\gamma z\), the coefficient at \(n>0\) of the negative formal logarithm is \(\gamma^n/n\).
The corresponding coefficient of minus twice the boundary log modulus is \((\gamma^\flat)^n/n\), with \(\gamma^\flat=\gamma/\max(1,|\gamma|)^2\).
For exterior bases use \(|1-\gamma z|=|\gamma||1-z/\bar\gamma|\) on the circle.
At unit modulus the radial series converges in \(L^2\) by square summability and pointwise away from the zero.
This verifies [v96 (5)](../../claims/Yin_C_G0917_v96.md#boundary) with trivial main pair, arbitrary allowed weights including zero, and correction signs \(+1,-1\).
Thus \(x=Je-r\).
The total logarithmic measures count every exterior depth by the constant-one root formula.
Cyclotomic corrections change neither \(r\) nor \(\delta\), so \(H_*\) is common to all corrections.

For the [Salem minimal polynomial](../literature/Smy08/Yin_U003.md#smy08-salem-number) taken once with weight one, the reciprocal pair has expanding member \(e^\mu\) and the other roots have modulus one.
Thus \(\delta=\mu\), \(r_n=2\sinh(n\mu)/n\).
With \(t=n\mu\) the strict condition is \(2\sinh(t)/t>4\mu^{-3/2}\).
The positive power series gives strict increase on \(t>0\).
At \(t=3L/2+\log L+c\), \(L=\log(1/\mu)\), the ratio to \(\mu^{-3/2}\) tends to \(2e^c/3\).
Fixed constants on opposite sides of \(\log6\) bracket the crossing, and the next grid point costs at most \(\mu\) in \(t\), even at equality.
This proves (7) for a hypothetical shrinking family independently of degree.
Changing the sign of the sole base multiplies \(r_n\) by \((-1)^n\).

For the [smooth tail in v106](../../claims/Yin_C_G0917_v106.md#application), the positive-frequency difference of cutoffs at \(2^{j+1}H,2^jH\) divided by \(n\) is a fixed smooth band times \(1/(2^jH)\) after rescaling.
The norms sum to \(O(1/H)\) and the coefficients telescope to \((1-\chi(n/H))/n\).
Rotation and Poisson convolution give the same bound with \(\lambda^n\) inserted for all \(|\lambda|\le1\), using just rotation at modulus one.
Weighting by the truncated positive part at each \(m>H\) costs a bounded factor.
For the low part apply \(\chi(n/H)\) to the measure at \(H\) and multiply by \(H/m\).
The support of \(\chi\) removes all unspecified higher coefficients.
Counting all reflected roots gives \(W_{H_*}(x)\le K(W_H(x)+V_*/H)\) with absolute \(K\).
Survival gives \(V_*>0\), hence the ceiling is at least one.
For lower constant \(c_0>0\) in (2), any \(C_2>2K/c_0\) suffices when the ceiling is smaller, and at \(H=H_*\) use (2) directly.
Only the shortened cutoff charges both correction degrees.
The result supplies no opposing arithmetic upper bound and leaves the unrestricted Mahler gap open.

### Source completeness and prior evidence

I found adequate identification and support for the substantive inputs.
I accept the external estimates at statement and application scope with the following checks and limits.
I did not audit complete external proofs or perform proof-assistant verification.

* I checked Ked07, Theorem 4, p. 3 at modulus and residue one, exponent three and auxiliary parameter one.
  Partial summation integrates the error against \(dt/t^2\) with bounded cost, giving \(\sum_{p\le z}1/p=\log\log z+O(1)\).
  This supplies the leading coefficient one in the tilted estimate and the ordinary product bound, also recorded in Wil74 at modulus one.
* I checked JKS24 v2, pp. 11–13, Notation 2.7 and Lemmas 2.8–2.11.
  The phase in Lemma 2.11(1) lacks the factor two of Notation 2.7.
  The reversed circle construction above proves its own support assertion.
  Tao08 v3, pp. 13–16, Lemma 5.1 and the proof of Theorem 5.2 identify the neighborhood and popular sums with equal sets and counting measure.
  I used the [Pet12 v3 inspection](Yin_R_G1517_v1.md#finding) of Proposition 2.1, pp. 5–6, with second set \(A_0\) for the minimizer argument, and Theorem 1.2, p. 2, with equal sets for the growth bounds below.
  For Ramanujan sums and conditional entropy I used the identifications in [R1527](Yin_R_G1527_v1.md#finding) and [R1544](Yin_R_G1544_v1.md#source-completeness-earlier-findings-and-limits) with Tot12b v2, p. 1, (1)–(2) and MT10 v2, p. 1, (2) on each conditional coset law.
  Pet12, Tot12b and MT10 are registered, and I did not reopen those three originals.
* For Sanders, arXiv:1610.07092v5, I checked the normalization, definitions and statements on pp. 1, 5–7, 10–12, 14–15, 22 and 27, including the rendered quantitative displays, and examined the relevant internal estimates on pp. 16–37.
  I compared the [R1516 qualifications](Yin_R_G1516_v1.md#source-checks-and-limits) and [R1517](Yin_R_G1517_v1.md#finding) against these passages.
  In the iteration leading to (7.6) the new Fourier layers are disjoint, so their relative masses sum to at most one and each is \(\gg\delta_{\rm S}\).
  Their squared fractions sum to at most one, so the dimension increase has the stated order.
  Multiplying the pre-dilation dimension by \(O(\log(2/\delta_{\rm S}))\) at each of \(O(1/\delta_{\rm S})\) steps fits the quoted log cover for \(\kappa=\delta_{\rm S}\).
  The prime group can be odd, so the strict half-width in Lemma 6.1 misses no group element.
* In Sanders's notation on pp. 31–34, choosing \(\log(2K^{2r_{i+1}})\) in the numerator for \(m_i\) controls (8.5) even with slow actual growth.
  The bound \(K^{2r_i+1}\) for \(|A+S_i|/|A|\) gives log cost \(O(s^2r_{i+1}^3\log^3(2K))\) in (8.4), summable geometrically up to the final order.
  Iterating \(\log(2L_{i+1})\le\log2+\sqrt{\log(2L_i)}\) gives bounded last two logarithms at \(r\asymp\log(2\log(2K))\), hence \(m\asymp sr\log(2K)\).
  Even \(K^{6(m^2+1)r}\) then costs \(O(m^3/s)\) in the logarithm.
  The complement estimate on p. 35 requires threshold \((1-\epsilon)m_G(lX)\) in place of the printed \((1-\epsilon)m_G((l+1)X)\) on p. 34.
  This matches Lemma 5.4 for \((l-1)X,X\) with ratio at most \(3/2\), and \(\sqrt{3\epsilon}/2<1/(512d)\) at \(\epsilon=2^{-18}/d^2\) suffices for (8.6).
  The \(2k\)-power tail is at most \((1-\epsilon)^{2k-2}m_G(lX)^{2k-1}\), giving the required comparison with (8.7) for sufficiently large \(k\asymp d^3\log(2d)\).
  Averaging after (8.8) uses \(J+1\) scales.
* On pp. 29–30 use the dimension before dilation in Lemma 3.8.
  The translate \(S=x+X\) need not lie in the smaller Bohr set stated in Lemma 8.4.
  Its proof on p. 37 needs only positive mass and \(\mu_S*\widetilde{\mu_S}\le\mu(S)^{-2}\mu*\widetilde\mu\) for this restriction.
  The density has mass one and conjugate norm at most \(\mu(S)^{-2/p}\le e\) at \(p=2+2\log(1/\mu(S))\).
  The inclusion \(B_1\subseteq(2r+2)(A-A)\subseteq4r(A-A)\) gives the density lower bound by a support ratio at most \(K^{8r+1}\).
  These qualifications preserve the two exponents used in v109.
  No global near-integrality hypothesis or conclusion of Lemma 10.2 enters.
* For the exterior formulas I used the recorded inspections of Den09 §1, Hay59 Part I §1.2 (1.2), GMR18 v2 §7 (7.2)–(7.4) and ABR01 pp. 12–15 at the scopes below.
  Here the polynomials have value one at the center of the unit disk.
  Scaling a Blaschke factor by a nonzero constant leaves its logarithmic derivative unchanged.
  The Salem convention agrees with Smy08 U003.
  No normalized height input is used.

After forming my findings I compared [R1637](Yin_R_G1637_v1.md#finding), [R1638](Yin_R_G1638_v1.md#finding), [R1689](Yin_R_G1689_v1.md#finding), [R1526](Yin_R_G1526_v1.md#finding), R1527 and the source findings above at the finite arguments.
The v105 proof through line 238 matches R1689, SHA-256 `5A2B2D430B6EC5515542648811051B5156FC51DDBDD6C0B54A89368ED30AE9E0`.
The v89 and v25 bodies match R1637 and R1544 respectively.
C147 v208 and the San20 unit match R1517, and the v211 body matches the working variant of R1527.
Omitting only the definition label and associated spacing in the v210 body reproduces the R1526 working digest.
Removing the qualification at v90 line 518 alone from its proof body reproduces R1638's digest.
That line concerns a separate orbit assertion.
The exponent \(1/4\) in v211 (1) concerns the absolute logarithmic integral of a quotient with a surviving nontorsion divisor, arbitrary cyclotomic corrections and real centering.
It is a comparison only.
The factor \(X^2\) from summing octaves in \(M\) enters cubed in the smoothing estimate.
No fixed-\(C\) conclusion supplies the new uniformity.

For the analytic and arithmetic interfaces I compared [R1648](Yin_R_G1648_v1.md#finding), [R1649](Yin_R_G1649_v1.md#finding) and [R1686](Yin_R_G1686_v1.md#finding).
The v96 and v104 bodies match the reviewed hashes, and restoring only the older links at v95 lines 84 and 340 in memory reproduces the R1648 input.
The current line 84 points to the correct endpoint calculation.
For v106 I checked the needed arguments directly on the 20,715-byte proof through line 360, SHA-256 `83EEE8933341F81A5AB16252C6777A14C6984B7F85D05BE5F3E14100D3C1C596`.
During final verification I compared [R1690](Yin_R_G1690_v1.md#finding) on that input at the first crossing and smooth tail.
I verified that the assessments appended to v105 and v106 leave both inspected proofs byte-identical.
Neither its full theorem nor a verdict on it is required.
There is no use of its angular or pole-exclusion argument, the quadratic crossing estimates of v104 or any inference from v109 back to its own premises.
This finding covers only the specified mathematical inputs and supplies no completion finding for G0001.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v109 statement](../../claims/Yin_C_G0917_v109.md#statement) | Both full assertions (1)–(2), conventions, survival, absolute uniformity, order of choices and introductory comparisons. |
| [Finding](#finding) | [v109 occupation](../../claims/Yin_C_G0917_v109.md#population) | Every step of (3)–(4) with growing C, including the endpoint, free frequencies, incomplete block and earlier octave. |
| [Finding](#finding) | [v109 sieves and shifts](../../claims/Yin_C_G0917_v109.md#sieves) | Both cutoffs, (5)–(6), extraction, sampling, density, dimension, covering losses, translation errors and shift count. |
| [Finding](#finding) | [v109 period](../../claims/Yin_C_G0917_v109.md#period) | Rounding, nonvanishing, all progressions, primitive recovery, entropy, projection losses, reciprocal mass, final band and strict (1). |
| [Finding](#finding) | [v109 exterior comparison](../../claims/Yin_C_G0917_v109.md#exterior) | Pole, first height and mass crossings, multiplier, last coefficient, full recovery, uniform constants and infimum in (2). |
| [Finding](#finding) | [v109 applications](../../claims/Yin_C_G0917_v109.md#application) | Integral germ, corrections, reflected traces, both signs in (7), strict threshold, ceiling, weighted degrees, initial interval and limitations. |
| [Finding](#finding) | [v105 scope](../../claims/Yin_C_G0917_v105.md#statement) | Separate interpolation and fixed-bound conclusion for comparison. |
| [Finding](#finding) | [v105 norm](../../claims/Yin_C_G0917_v105.md#measure) | Complex measures, positive frequencies, free mean, independent infima and coefficient control. |
| [Finding](#finding) | [v105 extensions](../../claims/Yin_C_G0917_v105.md#bands) | Analytic (3), exact and one-sided bands, real endpoints, dilations and linear cost in (4). |
| [Finding](#finding) | [v105 columns](../../claims/Yin_C_G0917_v105.md#indices) | Harmonic columns, inversion and endpoint construction with explicit dependence on the norm. |
| [Finding](#finding) | [v105 taper](../../claims/Yin_C_G0917_v105.md#sieves) | Exact tapered polynomial, witnesses, prime union, harmonic tail and the two pointwise errors. |
| [Finding](#finding) | [v105 wider band](../../claims/Yin_C_G0917_v105.md#larger-band) | Support, plateau, norm factors, extraction and transfer with the recalculated covering cost. |
| [Finding](#finding) | [v105 last band](../../claims/Yin_C_G0917_v105.md#finish) | Separation of the two bands and octave column estimate only. |
| [Finding](#finding) | [v90 cutoffs](../../claims/Yin_C_G0917_v90.md#bands) | Sampled symbols, column bound and inverse remainder only. |
| [Finding](#finding) | [v90 ordered groups](../../claims/Yin_C_G0917_v90.md#interior) | Half-line error in (7), signs, order and growth of groups with the v109 error. |
| [Finding](#finding) | [v90 identity](../../claims/Yin_C_G0917_v90.md#sieve) | (8), prime powers, plateaux and old harmonics under the new thresholds. |
| [Finding](#finding) | [v90 smoothing](../../claims/Yin_C_G0917_v90.md#smoothing) | (10)–(13) through the precise increments, interval intersection, probability supports and cardinality. |
| [Finding](#finding) | [v90 positive period](../../claims/Yin_C_G0917_v90.md#period) | All of (14)–(16), interval margins, gcd path, nonzero value, endpoints, averaging and support. |
| [Finding](#finding) | [v90 primitive recovery](../../claims/Yin_C_G0917_v90.md#recovery) | All of (17) on shifted progressions, including common primes, both incomplete means and uniform errors. |
| [Finding](#finding) | [v90 contradiction](../../claims/Yin_C_G0917_v90.md#contradiction) | Conditional entropy, orthogonal projections, exclusions, sum, separated kernels and fixed band. |
| [Finding](#finding) | [v88 notation](../../claims/Yin_C_G0917_v88.md#notation) | Divisor weights, positive indices and real octaves. |
| [Finding](#finding) | [v88 product](../../claims/Yin_C_G0917_v88.md#harmonic) | Ordinary prime product at a single cutoff. |
| [Finding](#finding) | [v89 test norm](../../claims/Yin_C_G0917_v89.md#norm) | Rotation projections and complex polynomial pairing at exponent two. |
| [Finding](#finding) | [v89 private witnesses](../../claims/Yin_C_G0917_v89.md#witnesses) | Full (6) at exponent two, odd prime powers, truncation, derivative and signed sums for the taper. |
| [Finding](#finding) | [v89 sieve](../../claims/Yin_C_G0917_v89.md#stability) | Operator cost and identity (7) only. |
| [Finding](#finding) | [C147 v134](../../claims/Yin_C_G0147_v134.md#divisibility) | Reciprocal prime estimate with leading coefficient one. |
| [Finding](#finding) | [C147 v151](../../claims/Yin_C_G0147_v151.md#prime-towers) | Ramanujan convention only. |
| [Finding](#finding) | [C147 v208](../../claims/Yin_C_G0147_v208.md#energy) | Pairing, graph, walks and minimum growth through (3) without the global gap assumption. |
| [Finding](#finding) | [C147 v210 damping](../../claims/Yin_C_G0147_v210.md#occupancy) | Nonpositive spectrum, damping norms and endpoint pairing after (12). |
| [Finding](#finding) | [C147 v210 cover](../../claims/Yin_C_G0147_v210.md#sieve) | Full valuations and maximal coprime subfamily only. |
| [Finding](#finding) | [C147 v211 comparison](../../claims/Yin_C_G0147_v211.md#statement) | Hypotheses and exponent of (1) for the common logarithmic density only. |
| [Finding](#finding) | [C147 v211 lists](../../claims/Yin_C_G0147_v211.md#inputs) | Two-sieve parameters and norm comparison, without using (1) as an input. |
| [Finding](#finding) | [C147 v211 transfer](../../claims/Yin_C_G0147_v211.md#energy) | Energy and prime-group sampling of the fixed polynomial. |
| [Finding](#finding) | [C147 v211 smoothing](../../claims/Yin_C_G0147_v211.md#smoothing) | Difference covering and intersection arguments and scale changes with the v90 interval. |
| [Finding](#finding) | [C147 v211 shifts](../../claims/Yin_C_G0147_v211.md#period) | Rounding, reordering and progression comparison on the changed intervals. |
| [Finding](#finding) | [C147 v211 arithmetic](../../claims/Yin_C_G0147_v211.md#ramanujan) | Geometric inversion, tilted tail (15), regrouping and primitive means. |
| [Finding](#finding) | [C147 v211 fibers](../../claims/Yin_C_G0147_v211.md#fibers) | Finite cosets, entropy, exclusion, ranges of projections and choice of representative. |
| [Finding](#finding) | [C147 v211 summation](../../claims/Yin_C_G0147_v211.md#summation) | Reciprocal losses and separated circle kernels with the shifted average. |
| [Finding](#finding) | [C288 v1](../../claims/Yin_C_G0288_v1.md#argument) | Finite conditional entropy calculation (5) only. |
| [Finding](#finding) | [v104 exterior data](../../claims/Yin_C_G0917_v104.md#scale) | Conjugation, real weights, repeated occurrences, survival and unsigned depth. |
| [Finding](#finding) | [v104 poles](../../claims/Yin_C_G0917_v104.md#threshold) | Interior poles of the rational germ and unboundedness only. |
| [Finding](#finding) | [v104 arithmetic](../../claims/Yin_C_G0917_v104.md#application) | Constant-one integral germ, full exterior list, correction convention and reflection identity. |
| [Finding](#finding) | [v106 crossing](../../claims/Yin_C_G0917_v106.md#bounds) | Direct coefficient, pole cancellation and column calculations in (2)–(3) with empty main list and variable bounds. |
| [Finding](#finding) | [v106 smooth tail](../../claims/Yin_C_G0917_v106.md#application) | Lines 339–356 for a sum of reflected terms, counting all correction degrees. |
| [Finding](#finding) | [v95 labels](../../claims/Yin_C_G0917_v95.md#lists) | Additional list, reciprocal angles and weight convention only. |
| [Finding](#finding) | [v95 shallow terms](../../claims/Yin_C_G0917_v95.md#cutoff) | Additional part of (3), modulations, derivative, product normalization and pole clearing. |
| [Finding](#finding) | [v29 derivative](../../claims/Yin_C_G0917_v29.md#derivative) | Single factor and boundary normalization at (8). |
| [Finding](#finding) | [v29 endpoint](../../claims/Yin_C_G0917_v29.md#endpoint) | Two modulations and variation in (12). |
| [Finding](#finding) | [v25 kernels](../../claims/Yin_C_G0917_v25.md#interpolation) | Second differences for the truncated positive part immediately after (7). |
| [Finding](#finding) | [v96 reflection](../../claims/Yin_C_G0917_v96.md#boundary) | Euler integrality and (5) with trivial main pair, arbitrary allowed weights and both correction signs. |
| [Finding](#finding) | [v22 Euler product](../../claims/Yin_C_G0917_v22.md#euler) | Recursive integral exponents for constant-one series only. |
| [Finding](#finding) | [v86 radial passage](../../claims/Yin_C_G0917_v86.md#outer) | Integrable limit at a unit-circle zero. |
| [Finding](#finding) | [Sanders normalization](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | V5 p. 1, Haar probability and counting on the dual. |
| [Finding](#finding) | [Sanders estimates](../literature/San20/Yin_U001.md#local-regularity) | V5 Propositions 7.1 and 8.1, Lemmas 2.4, 3.5, 3.7(i), 3.8(i), 4.2 and selected proof qualifications above. |
| [Finding](#finding) | [Kedlaya](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4, p. 3, modulus one, exponent three, partial summation. |
| [Finding](#finding) | [Williams](../literature/Wil74/Yin_U001.md#prime-product) | Recorded Theorem 1 at modulus one for the ordinary product. |
| [Finding](#finding) | [JKS24](../../literature/pdf/JKS24.pdf#page=11) | V2 pp. 11–13, Notation 2.7 and Lemmas 2.8–2.11, method and phase qualification. |
| [Finding](#finding) | [Tao08](../../literature/pdf/Tao08--arxiv-v3.pdf#page=13) | V3 pp. 13–16, Lemma 5.1 and proof of Theorem 5.2, neighborhood and popular sums. |
| [Finding](#finding) | [Mahler normalization](../literature/Den09/Yin_U001.md#mahler-measure) | Total natural logarithm, probability measure and multiplicities. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I §1.2 (1.2), centered unit disk, constant one and boundary zeros. |
| [Finding](#finding) | [Blaschke derivative](../literature/GMR18/Yin_U001.md#gmr18-u001) | V2 §7, p. 14, (7.2)–(7.4), individual interior zero and constant scaling. |
| [Finding](#finding) | [Poisson kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Positive disk kernel, probability normalization and rotation. |
| [Finding](#finding) | [Salem convention](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Unique expanding member, reciprocal and remaining unit conjugates. |
| [Finding](#finding) | [G0001](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Research context only. |
| [Finding](#finding) | [Unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract) | Comparison of scope only, without a completion review. |
