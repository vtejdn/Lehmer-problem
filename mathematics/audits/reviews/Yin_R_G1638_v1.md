---
author: Yin
---

# Independent review of the octave estimates and the unrotated power application in C917 v90

## Finding

**I recommend acceptance of (2) under (1), of (3) with its additional hypotheses, and of the necessary conditions for powered minima at the scopes below.**
I found no mathematical gap or unresolved necessary input.
In particular, the divergence at \(H_*\) in line 518 retains \(a\to\infty\) and \(3a\mu\le M_0<(\log 2)/8\) from line 506.
Bounded \(a\mu\) suffices for the discriminant and tail estimates with the two degree assumptions, and for the growth of \(H_*\) without those assumptions.
The proof gives no divergence inference from that boundedness alone.

At 2026-12-13T04:34 UTC I completed the independent review for Yin, the human record author, on the full [fixed candidate](../../claims/Yin_C_G0917_v90.md#statement), lines 1–530, 30,870 bytes, SHA-256 `2402151AC7B89E6E392EB551197F33C48BFCBBD5BBA19BD419FAA0F2880A66E7`.
I worked as a separate Codex reviewer outside proof development and repair, with the assigned text, rules and mathematical inputs, without proposer discussion or defense.
I reconstructed the obligations and checked the arguments and input hypotheses before consulting the earlier project findings listed below.
I then compared their scope and inspected the affected source passages further.
This is a mathematical review without proof-assistant verification.
It makes no adoption decision and gives no completion finding for [G0001](../../tasks/Yin_T_G0001_v1.md#contract) or its [unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract).

### Coefficients and cutoffs (lines 10–95)

In either composition of \(J,K\) the coefficient at dilation \(d\) is \(d^{-1}\sum_{l\mid d}\mu_{\rm M}(l)=\mathbf1_{d=1}\).
Everything through an endpoint uses only the input through that endpoint.
On the probability circle, \(-2\log|1-z^j|\) has coefficient \(1/l\) at both \(\pm lj\) for \(l\ge1\) and zero elsewhere.
Indeed the radial series converges in \(L^2\) by square summability and its real part has the asserted limit off the finite zero set.
This gives the sign, zero mean and factor of two in the squared norm of \(\mathcal F\).

If \(B_x=\sup_{1\le T\le H}\|x|_{I_T}\|_2\), then
\[
 \|x|_{I_T}\|_2^2\le 2E_x(T)/T,\qquad
 E_x(T)\le\sum_{j\ge0}T2^{-j}B_x^2=2TB_x^2.
\]
Terms below scale one are empty.
The disjoint octaves ending at \(H2^{-j}\) also give the possible \(\sqrt{\log(2H)}\) loss in the full quadratic norm.
For instance, take unit entries exactly at powers of two, \(\sigma=0\) and \(x=Je^0\) through \(H\).
Each octave has at most one such entry, so the column estimate below bounds every octave norm, while each of these powers has \(x_n\ge1\).
The warning about many large measure coefficients concerns variation control alone, as for a point mass at zero.

Lift a measure uniformly to all \(l\) preimages under multiplication by \(l\) on the circle.
Averaging characters gives \(D_l\) with no scalar and no increase in variation.
On \(I_T\) the input is \(I_{T/l}\) or empty.
By [Ked07, Theorem 4, p. 3](../literature/Ked07/Yin_U001.md#siegel-walfisz) with modulus one and error exponent three, partial summation gives \(\sum_{p\le Z}1/p=\log\log Z+O(1)\), since the integrated error is bounded.
Thus \(\prod_{p\le Z}(1+1/p)\le\prod_{p\le Z}(1-1/p)^{-1}\ll\log(2Z)\).
This is the prime estimate needed here, including the leading coefficient one for the later tilted product.
Constants cover bounded \(Z\ge2\).

For each fixed cutoff profile at scale \(D\ge1\), the absolute second differences sum to \(O(D^{-1})\).
The minimum of the two kernel bounds in line 57 has bounded integral by splitting at distance \(1/D\) from zero.
Differences of fixed low cutoffs therefore work uniformly even with widely separated edges, and bounded or subunit scales have \(O(1)\) sampled terms.
The positive band away from zero has the same estimate.
In (4) the measure costs \(O_C(\log(2Z))\) and the two reflected parts of the error cost \(O_C(\sqrt{2k}\log(2Z))\) by Parseval.
The missing mean is killed by the symbol.
These estimates use the specified scaled cutoffs, with no bound assumed on arbitrary frequency projections.

Only finitely many distinct octaves occur for each \(H\).
In the contradiction fix \(C\) and let the maximum \(A\) tend to infinity.
The squared column norm on \(I_T\) is at most \(\sum_{l>T/(2m)}l^{-2}\ll m/T\) for \(m\le T\), including \(m>T/2\).
Consequently the cost below \(T/D\) is at most a constant times \(A\sum_{i\ge0}(D2^i)^{-1/2}\).
From (1), \(|y_n|\le C\) through \(H\), so keeping \(l\le A^6\) in \(Ky\) costs \(O_C(L)\).
In the remainder a combined divisor \(d>A^6\) has at most \(\tau(d)\le2\sqrt d\) factorizations.
The indices \(n/d\) for \(D\le d<2D\) lie in \(I_{n/D}\) if any occur, so the sum over \(D=2^iA^6\) costs \(O(A^{-2})\).
After dropping the columns below or at \(T/A^4\) for \(O(A^{-1})\), the remaining \(O(L)\) octaves have squared input norm \(O_C(AL^2)\) by the maximum entry bound.
Only dilations through \(A^4\) occur, of total weight \(O(L)\), proving (5).

### Occupation below the endpoint and the two sieves (lines 97–180)

At the maximizing \(T_0\) there are \(\gg_C A/L\) occupied indices in \(I\).
Use the positive cutoff on the measure itself so coefficients above \(H\) need never be prescribed.
Through \(T_0\) each entry of \(I\) contributes just its first harmonic.
An entry at \(T_0/2\) belongs to the earlier list.
The two relevant octaves cost \(O_C(1)\) for \(x\) and \(O(A^{-1})\) for the discarded early columns.
For the other \(s_1\) entries the quadratic input costs \(O_C(L\sqrt{s_1})\) and the multiplier costs \(O(L)\).
The error in (7) includes the entire lower half-line, with zero at nonpositive indices.

For the blocks of ratio \(D=\lceil L^{12}\rceil\), \(\|P_j\|_\infty\le1\) and \(\|P_j\|_2=b_j^{-1/2}\).
In [C147 v210](../../claims/Yin_C_G0147_v210.md#occupancy) retaining the mean and doubling the negative spectrum of \(|P_k|\) gives real part \(|P_k|\) and norm at most \(\sqrt{2/b_k}\) in \(L^2\).
Exponentiating the negative sum for \(k>j\) preserves the nonpositive spectrum by Poisson approximation and the unit Lipschitz bound for \(\exp(-z)\) on the right half-plane.
Hence \(\|T_j-1\|_2\le\sqrt{2/b_{j+1}}/(1-D^{-1/2})\) with a successor, and the last difference is zero.
The bound \((1-e^{-1})^{-1}\) follows by telescoping with \(t(1-e^{-1})\le1-e^{-t}\) on \([0,1]\).

In \(\int W\overline{P_j}\) the average integer magnitude is at least one and the error is \(O_C(L^2/\sqrt D)\).
The damped difference uses no frequencies above \(\max I_j\), hence at most \(2b_j\) main entries.
Its error is \(O_C(L/\sqrt D+L^2/D)\) by (7).
Thus each complete block contributes real part at least \(1/2\) eventually, and their number \(r\) is bounded in terms of \(C\).
Even for \(r=0\), \(|I|\le2(1+s_1)D^{r+1}\).
The lower bound for \(|I|\) absorbs the additive one for large \(A\).
Covering the earlier interval by \(O(L)\) octaves ending at or below \(T_0/2\) proves (6).
In particular \(A/L^{O_C(1)}\le s\le A\), \(T\ge s\) and \(2T\le H\).

Cancellation of the small prime factors in \(K_Z J\) gives (8) exactly, including the identity term before subtraction.
Every remaining nontrivial harmonic on \(I_U\) starts below \(U/Z\).
Restricting each column can only decrease its quadratic norm.
With \(Z=A^6\) this costs \(O(A^{-2})\) per octave.
The band for \(b\) has \(O(L)\) octaves even if its lower endpoint is below one.
Thus (4) and reflection give \(L^1\) cost \(O_C(L^{3/2})\), replacement error \(O(\sqrt L A^{-2})\) and absolute coefficient sum \(O(AL)\).

I checked [v89 (6)](../../claims/Yin_C_G0917_v89.md#witnesses) directly at \(q=2\) on the 19,469-byte text with SHA-256 `CF74EE63884423E961C37FA2BD82F33836BF4ED61AF594826BBF4FF80844D72F`.
Here the \(X_2\) norm is the infimum of variation plus the two-sided quadratic error, at most the polynomial's \(L^1\) norm by using its density.
Averaging divisibility projections independently retains a coefficient failing \(j\) conditions with multiplier \(t^j\).
Truncation at \(m=\lceil10\log_2(2+\sum|b_n|)\rceil\) loses at most \(2^{-m}\sum|b_n|\) on \([0,1/2]\) and preserves the derivative at zero.
After \(t=(1-\cos\theta)/4\), the second derivative at zero is a quarter of that derivative, so summing the squared cosine frequencies costs \(O(m^3)\).
This bounds the single-failure list in \(X_2\) by \(O_C(L^{9/2})\).
For \(r>0\) witnesses the signed frequency sums are distinct since a differing sign contributes \(\pm n_i\) or \(\pm2n_i\) modulo the corresponding odd prime power while all other terms vanish there.
Only linear terms of the cosine product pair with the single-failure list.
With \(\lambda=r^{-1/2}\), its supremum and quadratic norm are at most \(e^{1/2}\), and the pairing has modulus at least \(\sqrt r\) by evenness and the chosen signs.
This gives \(r\ll_C L^9\), trivially also for \(r=0\), independently of any assessment of the other assertions in v89.

Here \(X/\log L\to\infty\), so eventually \(2<y_0<R<Y<B\) and \(\log B=10000L^{1/10}=o(L)\).
In particular \(10^5 B^2<A^2\) and \(T/B^3\to\infty\).
For (9), dyadic grouping beyond \(A^4\) costs \(O(A^{-3})\).
For contributing \(1<l\le A^4\) the quotient is at least \(T/(10^5 B^2 A^4)\ge T/A^6\) and at most \(3T/(2y_0)<T/3\).
Thus the witness coefficient is exactly the nonzero integer.
In a maximal pairwise coprime subfamily the full \(p\)-power of \(n\) fails at its own quotient and divides every other selected quotient.
The union of prime factors has size \(O_C(L^{10})\), since each divisor has \(O(L)\) factors, and meets every contributing divisor.
The empty case has zero cost.
Each prime costs \(O(L/p)\) before the \(O_C(L)\) bound on the entries.
The errors \(O_C(A^{-3}+L^{12}/Z)\) are below \(L^{-70}\) at \(Z=L^{100}\) and \(e^{-80X}\) at \(Z=e^{100X}\) eventually.
The estimate \(\sup_{n\le H}|\tau_n|\ll_C X\) uses only the sieve norm on bounded lists.

### Energy and controlled shifts (lines 182–262)

The long cutoff stays within \(H\) and meets \(O(1+\log B)=O(X^2)\) octaves.
Its first norm is \(O_C(X\log(2L))\) by (4) and its second is \(O_C(X\sqrt A L^2\log(2L))\) by (5), sufficient for (10).
Choose \(C_1\) for the factor two and \(M\ge1\).
On \(S_0\) the modulus is at least \(7/8\).
Pairing with the polynomial of matching phases, interpolating \(L^{4/3}\) halfway between \(L^1,L^2\), and expanding the fourth moment gives
\[
 E(S_0)\ge (7/8)^4s^3/(M^2D_0^2)\ge s^3/K_0 .
\]
No coefficient gap is assumed outside \(S_0\).

In [C147 v208 through (3)](../../claims/Yin_C_G0147_v208.md#energy) the sums with multiplicity below \(s/(2K_0)\) lose at most \(s^3/(2K_0)\).
The remaining graph has density at least \(\xi=1/(2K_0)\) and at most \(2K_0s\) edge sums.
For the neighborhood \(B_0\) of a uniform right vertex, \(\mathbb E|B_0|^2\ge\xi^2s^2\).
Each ordered pair with fewer than \(\xi^2s/100\) common neighbors occurs in \(B_0^2\) with probability at most \(\xi^2/100\), so the expected number of such pairs there is at most \(\xi^2s^2/100\).
Subtracting 50 times this count gives a neighborhood of size at least \(\xi s/\sqrt2\) with bad fraction at most \(1/50\).
Removing vertices with more than a quarter bad partners leaves at least half the neighborhood.
Any two survivors have at least half the neighborhood as common good partners and hence \(\gg\xi^5s^3\) four-edge walks.
The four sums determine the walk from its first vertex and their alternating sum gives the endpoint difference.
Taking one pair per difference gives \(|A_0-A_0|\ll K_0^9s\).
For a nonempty \(Z\subset -A_0\) minimizing \(q=|Z+A_0|/|Z|\), an overlap of size \(t\) in a new translate already covers at least \(qt\) points after adding \(A_0\).
Summing increments gives \(|A_0+A_0|\le|Z+A_0+A_0|\le q^2|Z|\), with \(q\ll K_0^{10}\).
This verifies the exponent 20.
By (6) and (10), \(D_0,K_0,K_1\le L^{O_C(1)}\), so \(\ell\ll_C\log L\) and \(\log|A_0|=L-O_C(\log L)\).

Choose the prime \(p_0>8T\) sufficiently large after fixing \(U\).
The centered embedding in \(\mathcal G=\mathbb Z/p_0\mathbb Z\) preserves both frequencies and pair sums, and \(\widehat u(j)=U(-j/p_0)/p_0\).
The Riemann sums converge to \(\|U\|_1\le M/2\), giving \(\|u\|_\infty\le\|u\|_{A(\mathcal G)}\le M\) with no upper restriction on \(p_0\).
I accept [Sanders v5](../literature/San20/Yin_U001.md#local-regularity) at the following interfaces, checked against pp. 1, 5–7, 10–12, 15, 22 and 27.

* Haar doubling equals cardinality doubling, so Proposition 8.1 supplies (11) for **every** probability supported on the first scale.
  The interval is a one-character system of width \(T/(10^6B^3 p_0)\).
  For radius \(r>0\) its quarter interval has \(2\lceil r/4\rceil-1\ge\max(1,r/4)\) points, and the difference of two of them belongs to the half interval.
  By Lemma 2.4 the difference cover is bounded by the ordinary quarter-scale cover, of size \(O(1)\) at each relative scale and \(O(B^3)\) for \([0,T]\) at scale one.
  This includes singleton intervals.
  Lemmas 2.4(ii), 3.5 and 3.7(i) give the intersection costs in lines 232–234, and nesting preserves the density bound.
* In Proposition 7.1, \(d_0\ge1\), \(p_*=\lceil500X\rceil\ge2\) and \(0<\delta=\kappa=1/(128M)\le1/2\).
  The translated error is at most \(\delta M=1/128\).
  Lemma 4.2 at \(2\kappa\) bounds the oscillation of \(v\) on each shift in \(W\) by \(2\kappa M=1/64\).
  Thus the combined error is at most \(3/128<1/32\).
  Only \(\nu\) must be supported on \(W\).
* The dimension increment is \(O(p_*M^2\log^2(2M))\) and the log covering increment is \(O(Md_0\log(2Md_0)+p_*M^3\log^3(2p_*M^2))\).
  Add \((\dim\mathcal B')\log(4/\kappa)\) by Lemma 3.8(i).
  Since \(\ell\ll_C M\), \(d_0\ll_C M^3\log^4(2L)\), and the logarithms in the increments are \(O_C(\log(2L))\), the total is bounded as in line 254.
  The three terms there are \(O(L^{1/10})\), \(O_C(L^{1/5}\log^9(2L))\) and \(O_C(L^{1/5}\log^6(2L))\), all \(o(L)\).
  Ordinary covering is dominated by difference covering, so \(|W|\ge |A_0|/\mathcal C^\Delta(A_0;W)\ge\exp(L-o(L))\).
  Symmetry and containment in the interval give (13).

### Integer period and long progressions (lines 264–319)

Write \(w=T/(10^6B^3)\).
There is a nonzero lift in \(W\), and counting multiples of the positive gcd gives
\[
 J_0\ge 10^6 B^3(|W|-1)/200-1\ge \exp(L-o(L)).
\]
It dominates every fixed product of powers of \(B,R,L\).
The lower margin \(T/(1000B)-w\) exceeds \(T/(10^5B^2)\) and \(4T/3+w<3T/2\).
Thus every shift from \(I^*\) stays on the plateau without wraparound.
The smoothed values are real.
Some support point attains error at most \(1/32\), so the distance to the unique nearest integer is at most \(1/32+L^{-70}<1/16\).
A different integer at a shifted index forces error greater than \(1/8\), giving (14) by the \(p_*\)-moment.
For two eligible endpoints separated by a shift, the rounded integers differ by at most \(2/16+1/64<1\).

The reflected law is admissible in (11).
Its lower bound exceeds \(4^{-p_*}\) because \(\ell\log(2\ell)=o(X)\).
Choose \(n\) with \(\Pr_{b\sim\nu}(n+b\in A_0)>4^{-p_*}\).
It has an integer representative within \(w\) of \(A_0\subset(T/2,T]\), inside \(I'\).
Since every entry on \(A_0\) is occupied, (14) forces \(\beta(n)\ne0\).
For an endpoint difference divisible by \(h\), symmetry and Bézout allow a finite sum of shifts with repetitions.
Below the target a positive term remains, above it a negative term remains, and at the target any term works.
Each overshoot is at most \(w\), less than both margins between \(I'\) and \(I^*\).
Equality of the rounded integers therefore propagates without accumulation of errors.
The length of \(I'\) exceeds \(h\), and every residue has an actual matching shifted entry by (14).
This gives a nonzero periodic list with \(\|\alpha\|_\infty\ll_C L\) by (5), hence \(\|\alpha\|_\infty\le L^3\) eventually.

For a progression of \(m\ge T/(300Bh)\) consecutive terms, \(h\mid b\) gives the same periodic values under translation.
Comparing the shifted and original bad counts costs at most \(2w/(hm)\le600/(10^6B^2)\) in proportion, also when the shifted endpoints leave \(I'\).
The entries there are still within the range of (9).
The extra mean error is at most \(2L^3(4^{-p_*}+600/(10^6B^2))=o(e^{-80X})\).
Adding the individual sieve errors proves both inequalities of (15).
For integers \(0\le x<h,\ J_0<j\le2J_0,\ 1\le d\le R\), we have \(T/100<dx+jh\le(2J_0+R)h<T/30\) eventually.
At \(d=1\) the progressions are disjoint, each long enough for (15).
Each residue with nonzero value contributes at least \(J_0/2\) occupied entries, and a bounded number of octaves covers them all.
Thus \(|S_\alpha|\ll A/J_0\) and \(\log|S_\alpha|\le L\) eventually, including \(h=1\).

### Recovery and contradiction (lines 321–446)

The two **uncut** lists are sieves of the same \(y\).
Geometric inversion is finite at each positive index, using each weight \(1/k\) once.
Since \(d\in\mathcal K\), division by \(d\) bijects its multiples in \(\mathcal K\) with all of \(\mathcal K\), including further powers of the same primes.
Their full contribution is \(d^{-1}D_d u\) before truncation, where \(u\) here means the uncut list.
For the complement, \(\theta=1/(100X)\) gives \(B^{-\theta}=e^{-100X}\).
Since \(p^\theta\le e\), the log product in line 357 is at most \(e\sum_{p\le Y}p^{-1}+O(1)\), the quadratic remainder being summable.
The untilted product is \(O(\log Y)\).
After multiplying the pairing error by \(d\), the tail costs \(O_C(d^2 X e^{-100X}(\log Y)^e)=o(1)\).

In a contributing class modulo \(k\le B\), increasing \(j\) by \(k\) increases \(n_j/k\) by exactly \(h\), even if \((h,k)>1\).
There are \((h,k)\) such classes when \((h,k)\mid dx\) and none otherwise.
The quotients lie in \([T/(101B),T/30]\subset I'\) and each class has at least
\[
 \lfloor J_0/k\rfloor\ge T/(100Bh)-2\ge T/(300Bh)
\]
terms since \(J_0/B\to\infty\).
For \(d\nmid k\) the relative class sizes sum to at most one, so replacement costs at most \(d e^{-79X}\) before weighting.
The replacement is \(k\)-periodic in \(j\).
Along each class a primitive character advances by a root of order \(d/(d,k)>1\), summing to zero over the common period.
At most \(dk\) terms of size \(L^3d\) remain.
After weighting and summation the error times \(d\) is
\[
 O(d^2 e^{-79X}\log Y+L^3d^3B/J_0)=o(1)
\]
uniformly for \(d\le e^X\).

In the regrouped term take \(k=d\) for the class and length check.
By the Chinese remainder theorem the primitive numerators run over all tuples of nonzero local components, giving factors \(p-1\) for \(p\mid j\) and \(-1\) otherwise.
Thus \(c_d\) is constant on each class, has modulus at most \(d\) and has mean absolute value \(\prod_{p\mid d}2(1-1/p)\le L^4\) over one period.
Thus replacement **inside** the \(1/d\) factor costs at most \((1+d/J_0)L^{-65}\), and completing the periodic average costs at most \(2L^3d^2/J_0\).
The shift of the interval affects neither bound.
Squarefreeness gives \((d_2,h)=1\) for \(d_1=(d,h),d_2=d/d_1\).
The residues with \(d\mid jh\) are precisely \(d_2i\), with \(c_d(d_2i)=\varphi(d_2)c_{d_1}(i)\).
Dividing by the period \(d\) gives the mean in lines 385–388.
The coordinates \(i=\sum_{p\mid d_1}(d_1/p)i_p\bmod d_1\) are independent under uniform averaging.
Each gives the shift \(i_ph/p\) with weight \(p\mathbf1_{i_p=0}-1\), hence \(I-P_p\) after normalization.
This proves (17), including higher powers of \(p\) in \(h\), the main term \(\varphi(d)\alpha(x)/d^2\) for \((d,h)=1\), and \(Q_d\alpha(x)/d\) for \(d\mid h\).

Multiplication by the other primes isolates each order-\(p\) subgroup, so their sum is direct.
Keep its coset label as well as the coordinates.
For uniform \(Z_0\) the conditional law in the \(p\) coordinate given the coset and all others is uniform on \(k_p(Z_0)\) choices.
Revealing the coset first and then one coordinate at a time gives at least these conditional entropies by concavity, since each step conditions only on the past.
By the chain rule their sum is at most \(\log|S_\alpha|\).
Thus at most \(L^{11}\) expectations exceed \(L^{-10}\).
For the remaining \(p\mid h,\ p>y_0\), counting measure gives
\[
 \|P_p\alpha\|_2^2=\langle P_p\alpha,\alpha\rangle
 \le L^6 |S_\alpha|(p^{-1}+L^{-10}/\log 2)
 \ll L^{-4}\|\alpha\|_2^2.
\]
Here \(k_p\ge2\) has probability at most \(L^{-10}/\log2\), and nonzero integer values have magnitude at least one.
The subgroup averages are commuting self-adjoint idempotents.
In the telescoping expansion of \(I-Q_d\) each summand projects onto the part of \({\rm ran}\,P_p\) in the kernels of the preceding averages.
The total relative loss is \(O(\omega(d)L^{-4})=o(1)\).
Since \(\|\alpha\|_1\le\|\alpha\|_2^2\), the inner product forces \(\max_{S_\alpha}|Q_d\alpha|\ge1-o(1)\).
The unshared primes lose at most \(\omega(d)/y_0=o(1)\).
This proves the uniform \(1/(2d)\) lower bound with \(x_d\) allowed to vary.

Splitting off small primes bounds the full harmonic sum, at least \(X\), by the remaining sum times \(O(\log y_0)\).
The losses for squares and exceptional primes are \(O((1+X)(1+L^{11})/y_0)\).
The loss for too many divisors is at most \((1+X)^2/L^4\) by counting squarefree divisors first.
Both tend to zero.
Removing one still leaves \(\gg X/\log L\) since \(\log y_0=100\log L\).
For the final fixed band, (4) gives \(O_C(\log(2L))\) and the samples stay on its plateau.
The coefficient phase is \(e^{-2\pi i d x_d x}\) times the kernel in line 434.
Shifting by \(J_0\) adds only a unimodular factor.
At each \(x\) at most one fraction lies strictly within \(1/(2R^2)\) of \(hx\) modulo one by reduced-fraction separation.
Its kernel costs at most one, including exact coincidence.
The others each cost \(O(R^2/J_0)\) by the sine bound, including ties.
There are \(O(R^2)\) fractions, so the sum of absolute pairings costs at most \((1+O(R^4/J_0))\|U_0\|_1\).
This contradicts \(X/(\log L)^2\to\infty\).
Using the long band norm here would lose the contradiction.

### Tails and the endpoint distinction (lines 448–464)

All large-parameter requirements hold simultaneously for sufficiently large \(A\) at fixed \(C\).
Smaller \(A\) already satisfies the desired weight bound, with no numerical threshold asserted.
For every real \(1\le T\le H\), summing the column estimate from \(m\le T\) with \(l>T/m\) costs \(O(A\sum_{i\ge0}2^{-i/2})\) in the entire tail.
The same bound on \(I_H\) gives the required quadratic norm for \(\widehat\sigma=y-x\) there.
For (3) the low cutoff on \(-\sigma\) has bounded \(L^1\) norm, and adding the mass of \(\sigma\) as constant density restores mean zero.
The discrepancy on the terminal octave and its reflection has bounded quadratic norm.
Above \(H\) use the assumed tail of \(x\) and (2) at \(T=H\).
Parseval produces the remainder in \(L^2\), and uniqueness in \(L^1\) identifies the difference.
This includes \(H=1\), zero support and arbitrary permitted mean.
For \(C=0\) inversion already gives the zero list.

In the example \(x_n=M/n\) through \(H=M^4\), so \(E_x(H)/H=O((1+\log M)/M^2)\) but \(x_1=M\).
Its squared omitted tail is at most \(M^2/H\).
Thus the example separates hypotheses and gives no failure of bounded extension at the single cutoff.
In [v88](../../claims/Yin_C_G0917_v88.md#statement) the energy is that of \(Je^0\).
At one cutoff the uniform tail result there has \(q>2\), with a subpower loss at two, while (4) uses all earlier prefixes.
In [v89](../../claims/Yin_C_G0917_v89.md#statement) the extension estimate assumes an octave \(\ell^p\) bound on the other error with \(p>2\) and gives \(q>p\).
Its comparison of corrections also needs bounded measure interpolation of the other error through \(H\) and bounded measure representation of the full high-frequency part of \(x\).
Variation alone does not give the assumed octave \(\ell^p\) bound for general data.
None of those extension statements supplies (2) or (3) here.

### Powered minima (lines 466–530)

The polynomials \(F_j=\prod_\beta(1-\beta^jz)\) are integral by symmetry and retain all repetitions.
Each factor contributes \(j\log^+|\beta|\) to the mean and \(-(\beta^\flat)^{jn}/(2n)\) to the positive Fourier coefficient of its log modulus.
This follows by factoring out the exterior modulus on the circle and using the radial series, including for a circle zero.
Conjugation symmetry gives real even data.
Thus the means are \(2a\mu,a\mu\) and centering and multiplying by \(-2\) gives \(x_n\) as stated.
The formal negative logarithm of the root of \(F_{2a}/F_a\) uses the original powers and has coefficient \((t_{2an}-t_{an})/(an)=x_n+r_n\).
The factor \(2\mathbf1_{2\nmid n}\) from the rotated ratio in v32 is absent throughout.

For \(a=2^j\), \(j\ge1\), [Mazur–Petrenko, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2) with exponent \(j+1\) on the integral companion matrix gives \(F_{2a}\equiv F_a\bmod 2^{j+1}\) after reversal.
The same congruence follows from the integral coefficient map for squaring roots, congruent to coordinatewise squaring modulo two and gaining a digit at each positive congruence depth.
Division at zero preserves the congruence to one for either ratio.
The coefficient multiplier \(2^{(j+1)l}\binom{1/a}{l}\) has valuation \(l-v_2(l!)\ge1\) for \(l\ge1\), and at every odd prime the root recursion divides by a unit.
Thus the unique rational formal root is integral and so is its inverse.
Removing the first remaining term successively by the binomial with exponent minus its coefficient gives integral \(e\), with \(Je=x+r\) by the formal logarithm.
This is the root's list for the indicated orientation, with no assertion that the boundary logarithm equals the unreflected formal series.

The finite polynomial \(\mathcal F(r\mathbf1_{n\le H})\) realizes an interpolant.
Choose an interpolant of variation at most \(V_H+1\).
Then (18) supplies (1) on each prefix and bounds the remaining tail for (3).
Splitting the signed finite product gives allowed constant-one cyclotomic products, possibly empty.
Since \(\log|A_1/B_1|=\mathcal F(Je^0)/2\), the corrected divided log ratio is \(g=\mu-(f-\mathcal F(Je^0))/2\).
The corrected terms have unequal means so their difference is a nonzero polynomial.
The logarithms are integrable even at shared zeros or after removing an initial monomial from the difference.
Integrating the bound by twice the maximum for this particular pair gives
\[
 a^{-1}m(A_1^a F_{2a}-B_1^a F_a)
 \le a^{-1}\log 2+3\mu/2+\|g\|_1/2
 \le a^{-1}\log 2+2\mu+\|f-\mathcal F(Je^0)\|_1/4 .
\]
This uses the calculation before the infimum in v76 (8).

For [v41 (3)](../../claims/Yin_C_G0917_v41.md#statement) take \(p=2,\ b=a\).
The root acquires the factor \(A_1/B_1\).
A quotient with constant one and only torsion zeros and poles would have zero mean log modulus, so the unequal means ensure a surviving nontorsion divisor.
Every negative exterior label \(\beta^a\) has its square on the positive list before cancellation.
No distinctness, concentration or common-factor exclusion is required.
For \(a\to\infty\) with \(3a\mu\le M_0<(\log2)/8\), a bounded subsequence of (18), even with varying \(H\), would contradict divergence of the normalized infimum over these products.
This proves divergence for every choice of \(H\), without selecting a minimizing interpolant or reversing the maximum inequality.

I checked the v41 argument against its fixed inputs and use [R1563](Yin_R_G1563_v1.md#finding) for the unchanged underlying proof coverage.
The 13,546 bytes through line 240 reproduce its SHA-256 `B8DF463F7550FB4106A957CCCEDEB8EACE957341F5CC008C316DC88AE4A00DCC`.
In particular, under a putative bounded cost, v29 gives a single deletion \(k_0\) before fixing the tested rank.
At \(N=n_{k_0+1}\) there must be a retained label, so \(D=N/\log b\ge1/(10M_0)>1\), and each fixed \(T>k_0\) has \(n_T-N=O_T(D)\).
The count at \(N\) meets v28 (2) eventually, giving bounded earlier mass and interpolation through \(2N\).
Subtracting columns interpolates the signed exterior list through \(N\) as required by v34.
With horizon \(\lfloor N/\sqrt{\log b}\rfloor\) the translated coefficients have weights \(1+l/N\), since higher harmonics start at \(2N\).
For a fixed retention threshold \(\alpha_0\log b\) with \(0<\alpha_0<1\), the omitted interpolation costs \(O(M_0b^{\alpha_0(1+o(1))-1})\).
The derivative construction has bounded numerator integral, center modulus at least \(e^{-M_0}\) for the clearing product, at most \(M_0D/\alpha_0\) factors and pole mass at most \(M_0\).
For a rectangle with minimum real part \(v_->0\), the angular threshold \(v_-N/R\) exceeds \((1+\varepsilon)\log b\) eventually at \(R=o(D)\), and also at \(R=D\) for \(v_->1\) with suitable fixed \(\varepsilon>0\).
Below one at \(R=D\) the cutoff may instead exceed the rectangle's maximum real part while remaining below one, preserving the coefficients.
These are the separate witness permissions in v40 (4).
Its bound \(L_*\) is independent of the fixed interval multiple.
One can therefore take \(T>k_0+L_*\) before choosing that multiple to include all the indicated ranks.
This use of the earlier argument does not depend on v90.

For the energy deduction take \(D_*=\max(d,T)\) and \(\rho=e^{-1/D_*}\).
Only the lists at \(j=a,2a\) must individually have \(d\) distinct entries for their nonzero integral discriminants.
For \(\gamma_i=\beta_i^j,\ w_i=(\beta_i^\flat)^j\), the radial comparison follows from
\[
 |1-\rho z|^2-\rho|1-z|^2=(1-\rho)(1-\rho|z|^2)\ge0
 \quad (z=w_i\bar w_l).
\]
On the closed disk \(|1-u\bar v|^2-|u-v|^2=(1-|u|^2)(1-|v|^2)\ge0\).
Reflecting both exterior points divides the distance by the product of their moduli, and a mixed pair gives equality in the distance comparison.
In the absolutely convergent logarithmic series the diagonal costs at most \(d\log(2D_*)\), and the ordered off-diagonal distances contribute minus the log absolute discriminant, at most zero.
Each \(\log^+|\gamma_i|\) contributes \(2(d-1)\) times and each ordered off-diagonal pair costs \(1/(2D_*)\) from the radius.
Using \(\rho^n\ge e^{-1}\) through \(T\) and \(|s_{2an}-s_{an}|^2\le2(|s_{2an}|^2+|s_{an}|^2)\) gives explicitly
\[
 E_x(T)\le\frac{2\exp(1)}{a^2}
 \left(2d\log(2D_*)+\frac{d(d-1)}{D_*}+6(d-1)a\mu\right).
\]
This uses the separate smoothed sums in v32, with the factor \(e\) for removing the weights.
Its odd-frequency conclusion alone would not control the even terms.

For bounded \(a\mu\) the displayed bound implies line 513.
Since \(d\log(2d)/a^2\le H_*\le 2+d\log(2d)/a^2\), the logarithm at \(2^{j+1}H_*\) is \(O(\log(2d)+j+1)\).
This gives \(E_x(H_*)\ll H_*\) and the summable squared tail costs \(O((1+j)2^{-j})\), starting with \(j=0\).
Only under the preceding divergence hypotheses does removing this bounded tail force the maximum of the other two terms to diverge.
It does not identify which term grows.
For \(T\ll H_*\) the available energy bound after division by \(T\) can be of order \(H_*/T\), and it gives no interpolation bound on \(r\).

A rational algebraic unit is \(\pm1\), so the original degree here is at least two.
I checked [Voutier v1](../literature/Vou96/Yin_U001.md#height) on pp. 1, 3 and 4, including the displayed Corollary 2.
The nonzero nontorsion hypothesis gives \(\mu=d\,h(\alpha)>2/(\log(3d))^3\), also for \(d=2\).
For \(a\mu\le M\) with \(M>0\) fixed this implies \(d>\exp((2a/M)^{1/3})/3\).
Hence \(H_*/a^K\ge d\log(2d)/a^{K+2}\to\infty\) for every fixed \(K\) as \(a\to\infty\).
This excludes a polynomial upper restriction on the specified cutoff along such a family.
It gives no existence assertion for a shrinking family and no uniform upper bound in (18).

### Source completeness and prior evidence

I found adequate identification for the substantive inputs.
I accept the named external results at statement, normalization and application scope, with the following qualifications.
I did not audit complete external proofs, Voutier's numerical work or the entire earlier Lehmer investigation.

* I checked the [Jaming–Kellay–Saba v2 construction, pp. 11–13](../../literature/pdf/JKS24.pdf#page=11).
  The series printed in Lemma 2.11(1) differs by a factor two in its phase from Notation 2.7.
  The reversed spectral construction above uses the consistent circle convention and proves what is needed directly, as in [R1526](Yin_R_G1526_v1.md#finding).
  The graph and minimum-growth arguments are local, with Tao08 v3, Lemma 5.1 and the proof of Theorem 5.2, and Pet12 v3, Proposition 2.1, now identified in v208.
* I checked the Sanders statements and selected internal estimates against [R1516](Yin_R_G1516_v1.md#source-checks-and-limits), [R1527](Yin_R_G1527_v1.md#finding) and [R1544](Yin_R_G1544_v1.md#source-completeness-earlier-findings-and-limits).
  On pp. 25–27 the nested Fourier increments sum to at most one in relative mass, so their squares do too, and the extra dilation cost in (7.6) fits for \(\kappa=\delta\).
  On pp. 32–34 the upper bound \(K^{2r_{i+1}}\) in the choice of \(m_i\) controls (8.5) without assuming growth attains its bound.
  The logarithmic cost \(O(s^2r_{i+1}^3\log^3(2K))\) sums geometrically in Sanders's notation.
  The recurrence \(\log(2L_{i+1})\le\log 2+\sqrt{\log(2L_i)}\) bounds the last two logarithms for \(r\asymp\log(2\log(2K))\), giving \(m\asymp sr\log(2K)\).
  Even \(K^{6(m^2+1)r}\) costs \(O(m^3/s)\) in the logarithm.
  The p. 35 complement estimate uses \(m_G(lX)\) in the p. 34 threshold in place of the printed \(m_G((l+1)X)\).
  This matches Lemma 5.4 for \((l-1)X,X\) with ratio at most \(3/2\), and \(\sqrt{3\epsilon}/2<1/(512d)\) suffices for (8.6).
  Averaging after (8.8) uses \(J+1\) scales.
  The translate on pp. 29–30 need not lie in the smaller Bohr set, but the proof on p. 37 needs only positive mass and the bound \(\mu_S*\widetilde{\mu_S}\le\mu(S)^{-2}\mu*\widetilde\mu\) for the restriction.
  Containment in \((2r+2)(A-A)\subseteq4r(A-A)\) gives the density estimate with loss at most \(K^{8r+1}\).
  These qualifications preserve the two propositions as used here.
  Neither Sanders's near-integer iteration nor the global gap conclusion of v208 is used.
* I used the current finite passages of v210 and v211 directly.
  The original small-measure hypotheses, the power \(L^{1/4}\), and the original norm comparison in v211 are not imported.
  The identifications of the locally derived Ramanujan and conditional entropy formulas in R1527 agree with Tot12b v2, p. 1, (1)–(2) and MT10 v2, p. 1, (2) on each conditional coset law.
  Both bibliography entries are present.
  I compared [R1636](Yin_R_G1636_v1.md#finding) for prime summation and the single-cutoff distinction.
  I also compared the [witness argument in R1637](Yin_R_G1637_v1.md#witnesses-and-recovery-on-the-entire-frequency-set) on the same v89 digest after my direct check.
* For the arithmetic I compared [R1522](Yin_R_G1522_v1.md#finding), R1544, [R1551](Yin_R_G1551_v1.md#finding) and [R1612](Yin_R_G1612_v1.md#finding) at the Euler, root, discriminant and maximum steps.
  I checked MP10 directly and used the recorded identification of the witness-one case of PS24 v1, Theorem 1.1 and Proposition 1.2, in [C858 v4](../../claims/Yin_C_G0858_v4.md#root-test).
  The local valuation check suffices independently.
  I relied on R1563 at the verified v41 proof for the deeper radial, angular and ordered-group results, including the strict pole-mass threshold, and verified their interfaces above.
  The preceding reviews supply no verdict on the new octave argument or its application.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v90 statement](../../claims/Yin_C_G0917_v90.md#statement) | All hypotheses and quantifiers in (1)–(3), real octaves, weighted equivalence, mean and norm conventions. |
| [Finding](#finding) | [v90 cutoffs](../../claims/Yin_C_G0917_v90.md#bands) | Dilation, both types of cutoff, (4), maximum, harmonic columns, inversion and (5). |
| [Finding](#finding) | [v90 occupation](../../claims/Yin_C_G0917_v90.md#interior) | (6)–(7), both edges, one-sided damping, all block errors and choice of the earlier octave. |
| [Finding](#finding) | [v90 interior accuracy](../../claims/Yin_C_G0917_v90.md#sieve) | Exact tapered coefficients, witnesses, both sieve thresholds, (8)–(9) and the uniform bound through H. |
| [Finding](#finding) | [v90 smoothing](../../claims/Yin_C_G0917_v90.md#smoothing) | (10)–(13), energy, doubling, sampling, interval intersection, both probabilities, all constants and losses. |
| [Finding](#finding) | [v90 period](../../claims/Yin_C_G0917_v90.md#period) | Gcd, positive intervals, rounding, nonvanishing, all progressions, boundary loss and (14)–(16). |
| [Finding](#finding) | [v90 character test](../../claims/Yin_C_G0917_v90.md#recovery) | Complete shifted proof of (17), all multiples, tails, class lengths, both replacements, partial periods and shared primes. |
| [Finding](#finding) | [v90 final test](../../claims/Yin_C_G0917_v90.md#contradiction) | Conditional entropy, orthogonal projections, exceptional primes, reciprocal density, short cutoff, circle kernels and uniform contradiction. |
| [Finding](#finding) | [v90 tail](../../claims/Yin_C_G0917_v90.md#tail) | Full omitted tail at every endpoint, low-frequency measure, mean removal, (3), small cases and single-cutoff example. |
| [Finding](#finding) | [v90 powered minima](../../claims/Yin_C_G0917_v90.md#orbit) | All statements and reasoning through line 530, including formal root, (18), first moment, divergence in the strict window, distinct lists, cutoff and Voutier. |
| [Finding](#finding) | [v88 conventions](../../claims/Yin_C_G0917_v88.md#notation) | Lists, inverse operators, zero extension and octave endpoints. |
| [Finding](#finding) | [v88 prime estimate](../../claims/Yin_C_G0917_v88.md#harmonic) | Initial prime product and partial summation only. |
| [Finding](#finding) | [v88 tail comparison](../../claims/Yin_C_G0917_v88.md#statement) | Scope of (1)–(4) for comparison only. |
| [Finding](#finding) | [v89 Fourier convention](../../claims/Yin_C_G0917_v89.md#conventions) | Probability normalization, real reflection, binomial logarithms and square norms. |
| [Finding](#finding) | [v89 list norm](../../claims/Yin_C_G0917_v89.md#norm) | Dilation, rotation projections and dual test (5) at exponent two. |
| [Finding](#finding) | [v89 private witnesses](../../claims/Yin_C_G0917_v89.md#witnesses) | Complete proof of (6) at exponent two for the exact tapered polynomial. |
| [Finding](#finding) | [v89 sieve](../../claims/Yin_C_G0917_v89.md#stability) | Norm and coefficient identity (7) only, rechecked for octave errors. |
| [Finding](#finding) | [v89 comparison](../../claims/Yin_C_G0917_v89.md#statement) | Hypotheses and exponent range of the extension statements only. |
| [Finding](#finding) | [v89 corrections](../../claims/Yin_C_G0917_v89.md#correction) | Additional assumptions of the correction comparison only. |
| [Finding](#finding) | [C909 operators](../../claims/Yin_C_G0909_v7.md#coefficients) | Dilation weights and reflection convention. |
| [Finding](#finding) | [C147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Radial boundary calculation, binomial factorization and inversion (2). |
| [Finding](#finding) | [C147 v134](../../claims/Yin_C_G0147_v134.md#divisibility) | Leading constant of the reciprocal prime sum in the proof of (3). |
| [Finding](#finding) | [v25 kernels](../../claims/Yin_C_G0917_v25.md#interpolation) | Second-difference estimate after (7) and its scaled applications. |
| [Finding](#finding) | [C147 v210 damping](../../claims/Yin_C_G0147_v210.md#occupancy) | Construction following (12), direction of spectrum, last factor and norm bounds. |
| [Finding](#finding) | [C147 v210 divisors](../../claims/Yin_C_G0147_v210.md#sieve) | Maximal coprime subfamily and full prime powers in the interior. |
| [Finding](#finding) | [C147 v208](../../claims/Yin_C_G0147_v208.md#energy) | Pairing, graph and minimal growth through (3) without a gap outside the chosen set. |
| [Finding](#finding) | [C147 v211 parameters](../../claims/Yin_C_G0147_v211.md#inputs) | Original finite hypotheses and comparison with the changed parameters. |
| [Finding](#finding) | [C147 v211 transfer](../../claims/Yin_C_G0147_v211.md#energy) | Energy interface and sampling of a fixed polynomial on a large prime group. |
| [Finding](#finding) | [C147 v211 Bohr systems](../../claims/Yin_C_G0147_v211.md#smoothing) | Local smoothing and difference covers with the changed interval width and norm costs. |
| [Finding](#finding) | [C147 v211 integer lifts](../../claims/Yin_C_G0147_v211.md#period) | Rounding and gcd path checked on the new positive intervals. |
| [Finding](#finding) | [C147 v211 recovery](../../claims/Yin_C_G0147_v211.md#ramanujan) | Geometric inverses, tilted product and class means adapted to the shifted interval. |
| [Finding](#finding) | [C147 v211 fibers](../../claims/Yin_C_G0147_v211.md#fibers) | Conditional entropies, cosets, commuting projections and size of exceptions in (16)–(18). |
| [Finding](#finding) | [C147 v211 summation](../../claims/Yin_C_G0147_v211.md#summation) | Reciprocal exclusions and separation in (19)–(20) with the new short cutoff. |
| [Finding](#finding) | [C147 v151](../../claims/Yin_C_G0147_v151.md#prime-towers) | Ramanujan convention only. |
| [Finding](#finding) | [C288 v1](../../claims/Yin_C_G0288_v1.md#argument) | Conditional chain rule (5) only. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4, modulus one, error exponent three. |
| [Finding](#finding) | [San20 normalization](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Primal probability, dual counting measure and Fourier sign. |
| [Finding](#finding) | [San20 estimates](../literature/San20/Yin_U001.md#local-regularity) | V5 Propositions 7.1 and 8.1, Lemmas 2.4, 3.5, 3.7(i), 3.8(i), 4.2 and selected source qualifications above. |
| [Finding](#finding) | [JKS24](../../literature/pdf/JKS24.pdf#page=11) | V2 pp. 11–13, Notation 2.7 and Lemmas 2.8–2.11 as construction provenance. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure on the probability circle, integrability and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula including circle zeros after monomial removal. |
| [Finding](#finding) | [v22 successive removal](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursion for the constant-one root. |
| [Finding](#finding) | [v25 root](../../claims/Yin_C_G0917_v25.md#mixed) | Full powers in (16), inversion and root extraction at two. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Coefficientwise congruence (3) with full multiplicities. |
| [Finding](#finding) | [C345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | MP10 Theorem 1.1(ii) on the integral companion matrix, followed by reversal. |
| [Finding](#finding) | [C858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one and local valuations for the dyadic denominator. |
| [Finding](#finding) | [v32 boundary](../../claims/Yin_C_G0917_v32.md#coordinates) | Individual factors and the formal versus reflected sums from (4)–(6) before the parity modification. |
| [Finding](#finding) | [v32 discriminants](../../claims/Yin_C_G0917_v32.md#energy) | Individual smoothed sums in the proof of (8) for the two distinct lists, unrestricted frequencies. |
| [Finding](#finding) | [v76 maximum](../../claims/Yin_C_G0917_v76.md#window) | Pointwise estimate before the infimum in (8) for the actual unrotated pair. |
| [Finding](#finding) | [v41 divergence](../../claims/Yin_C_G0917_v41.md#statement) | Full powered lists and (3) at prime two with the strict bound and unrestricted cyclotomic products. |
| [Finding](#finding) | [v41 starting rank](../../claims/Yin_C_G0917_v41.md#indices) | Fixed deletion, scale and interpolation through twice the endpoint. |
| [Finding](#finding) | [v41 translated coefficients](../../claims/Yin_C_G0917_v41.md#witness) | Derivative weights, shallow terms, real pair, norms and pole mass. |
| [Finding](#finding) | [v41 pole exclusion](../../claims/Yin_C_G0917_v41.md#exclusion) | Subsequences, admissible changes of witnesses and order of choices in the contradiction. |
| [Finding](#finding) | [v41 arithmetic](../../claims/Yin_C_G0917_v41.md#applications) | Sign condition, survival, full multiplicities and infimum. |
| [Finding](#finding) | [v28 interpolation](../../claims/Yin_C_G0917_v28.md#reflection) | Fixed occupied rank and (6) as used by v41. |
| [Finding](#finding) | [v29 deletion](../../claims/Yin_C_G0917_v29.md#bounds) | First estimate of (A) with a rank-independent deletion. |
| [Finding](#finding) | [v29 rank ratios](../../claims/Yin_C_G0917_v29.md#ranks) | Fixed-rank quantifiers in (18). |
| [Finding](#finding) | [v26 shallow terms](../../claims/Yin_C_G0917_v26.md#test) | Poisson modulations (8) for the retained horizon. |
| [Finding](#finding) | [v34 angular bound](../../claims/Yin_C_G0917_v34.md#statement) | Signed interpolation, common power and angular threshold in (2). |
| [Finding](#finding) | [v40 transfer](../../claims/Yin_C_G0917_v40.md#statement) | Hypotheses of (4), strict mass, changes of witness and uniformity in the fixed multiple. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | V1 pp. 1, 3–4, degree and height normalization, Corollary 2 and its strict lower bound. |
| [Finding](#finding) | [Individual Task](../../tasks/Yin_T_G0001_v1.md#contract) | Scope comparison only. |
| [Finding](#finding) | [Common Task](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted question and completion criteria for comparison only. |
