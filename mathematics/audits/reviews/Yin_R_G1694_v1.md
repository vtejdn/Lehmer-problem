---
author: Yin
---

# Independent whole-proof review of the simultaneous error bounds in C917 v107

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of (19) and (20) under (1), with both stated choices of \(S\), and of (2), the cost estimates and the example at their stated scopes.**
I found no failed implication, circular dependence or unresolved mathematical premise.
The constant \(K\) can be chosen absolutely, without an evaluated numerical threshold.
For arbitrary signed integer prefixes of any length \(H\ge1\), \(S=(KpC)^{1000p}\) works, and \(S=(KC)^{100}\) also works at \(p=2\).
In particular, \(\epsilon\le e^{-(S+2)^7}\) implies \(\log(2+A)<S\) and a quadratic tail of size \(O(A)\) after every cutoff through \(H\).
The proof gives no such input bound for a shrinking orbit and resolves neither alternative of the unrestricted Lehmer problem.

At 2026-12-13T08:13 UTC I reached this finding for Yin, the human record author, on the whole [fixed candidate](../../claims/Yin_C_G0917_v107.md#statement), lines 1–691, 41,720 bytes, SHA-256 `A47E0263004EE99D3FC480BFCA7760E140B722153D3A0DD0A241DC28E21EFC17`.
I worked as a separate Codex reviewer outside proof development and repair, with the fixed text, review instructions, local rules and mathematical inputs, without proposer discussion.
I checked the proof and its dependency premises, including the original finite-group statements and selected source calculations, and formed my findings before opening the earlier project reviews discussed below.
This is a mathematical review without proof-assistant verification, adoption or Task completion.

### Quantifiers, interpolation and columns (lines 10–130)

The hypothesis permits a different complex measure at every integer scale, an octave error in counting \(\ell^p\) for real \(2\le p<\infty\), and a simultaneous uniform error with no relation required between the two errors.
At \(m=n\) variation bounds \(|g_n|\), while \(n\in I_n\) bounds \(|x_n|\).
Hence \(\|y\|_\infty\le C-1+\epsilon\le 2C\) in both contradiction arguments.
Taking real parts preserves the identity since \(Je\) is real.
Pushing the conjugate measure forward by reflection conjugates each Fourier coefficient at its original index, so averaging contracts variation and both error bounds survive.
No compatible extensions or attained infima are needed.

For the common measure, the truncated positive part has derivative of bounded variation.
At mesh \(1/m\) integration of differences of that derivative bounds the sum of absolute second differences by \(O(1/m)\), including the derivative jump.
The kernel bound \(O(\min(m,1/(m\|t\|_{\mathbb T}^2)))\) integrates to \(O(1)\) by splitting at \(1/m\).
Convolution therefore gives the stated \(W_H\) bound with free mean.
For an \(H^1\) extension at \(m\), radius \(r<1\) gives a density of norm at most the Hardy norm.
The discrepancy polynomial has norm at most \(\sum_{n\le m}(1-r^n)|(n/m)g_n|\to0\) for this fixed \(m\).
Taking the infimum before the maximum suffices.
These checks recover the octave conclusions of v90 and v105 by specialization, allowing the additive 1 and absolute factors in \(C\).

For (19), suppose \(L\ge S\) and \(\epsilon\le\rho=e^{-L^7}\).
In the general range \(u=\log L\ge1000p\log(2p)\) and \(C\le L^{1/(1000p)}\).
Since \(\log u/u\) decreases there and \(\log(1000p\log(2p))\le10\log(2p)\), we have \(p\log\log L\le0.01\log L\) and \(p\le\log L\).
The latter two inequalities hold for fixed \(p=2\) above an absolute threshold in the second range, where only \(C\le L^{1/100}\) is available.
All comparisons below are uniform under these alternatives.

I checked the [v105 band argument](../../claims/Yin_C_G0917_v105.md#bands) directly.
On the dyadic pieces of upper scale \(U=H2^{-j}\ge1\), the partition telescopes at positive integer frequencies.
Each piece is separated from zero after rescaling, so multiplying its symbol by \(\lfloor U\rfloor/n\) leaves uniformly bounded derivatives through order two in the rescaled variable.
The same second-difference bound applies.
The top piece uses no coefficients above \(H\) because the exact band kills them.
Under \(D_l\) the pulled-back symbol at \(n\) is the original one at \(ln\), meeting \(O(k)\) pieces with the same derivative control, and \(z\mapsto z^l\) preserves the circle norm.
An input octave ends at \(T/l\) or is empty.
Consequently the costs before summing dilation weights are \(O(Ck)\), \(O(Ck^{1/p})\) and \(O(\rho)\), including reflection.
The expansion costs at most \(\prod_{q\le Z}(1+1/q)\ll\log(2Z)\), proving (4).
For the one-sided polynomial at integer \(T_0\) the fixed band times \(T_0/n\) has bounded kernel norm even when \(2T_0>H\).
Only coefficients through \(T_0\) will be tested.

In the composition of the two divisor operators the weight at dilation \(d\) is \(d^{-1}\sum_{l\mid d}\mu_{\rm M}(l)=\mathbf1_{d=1}\).
Inversion through \(A^6\) costs \(O(CL)\) and the remaining weight at \(d>A^6\) is at most \(2/\sqrt d\) in modulus.
For \(D\le d<2D\) the distinct inputs lie in \(I_{n/D}\) when nonempty, giving \(O(A^{-2})\) after summation.
This gives \(\max|e_n|\le L^2\) for large \(L\).
The sum of \(l^{-2}\) for \(l>T/(2i)\) is \(O(i/T)\) even if \(i>T/2\).
Summing column norms on successive halvings below \(T/D\) gives \(O(A/\sqrt D)\), including arbitrary harmonic restrictions.
With \(D=A^4\), the rest have squared input norm \(O(AL^3)\) on \(O(L)\) octaves and dilation cost \(O(L)\).
The resulting \(O(\sqrt A L^{5/2}+A^{-1})\) implies (5).

### Endpoint damping (lines 131–210)

The inclusion \(I_T\subseteq I_{\lfloor T\rfloor}\) permits an integer maximizer.
At least \(A/L^2\) indices are occupied there.
Each contributes only its first harmonic through \(T_0\), with a possible index \(T_0/2\) counted among earlier inputs.
On the two octaves of the positive band through \(T_0\), columns through \(T_0/A^4\) cost \(O(1/A)\).
The remaining \(s_1\) earlier entries cost \(O(L^2\sqrt{s_1})\) before the \(O(L)\) harmonic sum.
Subtracting the cutoffs of \(x,\eta\) gives exactly the signs and three bounds in (7), with zero entries at nonpositive indices.

For the ordered blocks, \(\||P_j|^2\|_{\mathcal A}\le1\) by convolution and \(\||P_j|^2\|_2\le b_j^{-1/2}\).
Keeping the mean and doubling the negative coefficients gives \(\Re U_j=|P_j|^2\) by conjugate symmetry, with \(\|U_j\|_{\mathcal A}\le2\) and \(\|U_j\|_2\le\sqrt{2/b_j}\).
The exponential series converges absolutely in that algebra, preserves nonpositive spectrum and costs at most \(e^{2r}\) even after multiplication by \(P_j\).
Nonnegative real parts give \(|T_j|\le1\), and \(|e^{-z}-1|\le |z|\) for \(\Re z\ge0\) gives
\[
 \|T_j-1\|_2\le\frac{\sqrt{2/b_{j+1}}}{1-D_0^{-1/2}}
\]
when there is a successor, with zero difference for the last block.
Putting \(t_j=|P_j|^2\), the sum of \((1-e^{-2t_j})e^{-2\sum_{k>j}t_k}\) is \(1-e^{-2\sum_jt_j}\).
Concavity on \([0,1]\) and Cauchy–Schwarz therefore give \(\|\Psi\|_\infty^2\le r/(1-e^{-2})\).

The product \(P_jT_j\) sees no index above \(\max\mathcal I_j\), regardless of gaps.
At most \(2b_j\) main entries are visible, and the undamped real pairing averages their block magnitudes, at least one.
The change on the main list costs \(O(L^2/\sqrt{D_0})=O(L^{-4})\).
Since \(\|P_jT_j\|_2\le b_j^{-1/2}\), the earlier columns cost \(O(L^3 e^{-L^{3/100}/2})\).
For \(1/p'=1-1/p\), interpolation of coefficient norms has weights \(1-2/p,2/p\) at \(1,2\), respectively.
The remaining cost is
\[
 O\!\left(C\exp(2r-L^{3/100}/p)+\exp(2r-L^7)\right)=o(1)
\]
uniformly, since \(p\le\log L\) and \(r=\lceil L^{1/40}\rceil\).
This includes the direct quadratic case.
If all blocks fit, their real pairings force \(r/2\ll C\sqrt r\), whereas \(\sqrt r/C\ge L^{1/400}\).
The total proposed length is at most \((1+s_1)\exp(O(L^{3/100}))\) since \(r\log L=o(L^{3/100})\).
Failure to fit forces \(s_1\ge A\exp(-O(L^{3/100}))\), absorbing the additive one and \(L^2\).
One of the \(O(L)\) earlier octaves thus gives (6) with \(2T\le H\) and \(\log T\ge\log s\ge L-O(L^{3/100})\).

### Private witnesses and the two uncut lists (lines 212–322)

In \(K_ZJ\), the multiplier at \(l\) is \(1/l\) times the sum of Möbius values over divisors of \(l\) supported on the selected primes.
Subtracting the identity removes \(l=1\), leaving in (8) only harmonics with all prime factors above \(Z\), whose columns start below \(U/Z\) for outputs in \(I_U\).
The column estimate bounds their norm by \(O(A/\sqrt Z)\).
The tapered exact list \(b\) has \(\ell^1\) mass \(O(AL)\) on \(O(L)\) octaves.
At \(Z=A^6\) the discrepancy costs \(O(\sqrt L A^{-2})\) in \(\ell^2\), hence also in \(\ell^p\).
In (4) the uniform part divided by \(\rho\) costs \(O(L)\).
These give \(\|b\|_*\ll CL^2\).

The infimum is finite by \(w=c\), homogeneous, subadditive by adding approximants, and dominates the supremum since \(\rho\le1\).
A finite real even list gives a polynomial density of cost at most its absolute sum.
For each positive integer \(l\), averaging over rotations by the \(l\)-th roots of unity preserves real even symmetry and contracts variation, while the other two parts simply restrict to multiples of \(l\).
Integration of \(\overline P\) and the two sequence dualities give exactly (9).

Select only \(r_1=\lceil L^{6p}\rceil\) powers if available.
Keeping each divisibility condition independently with probability \(1-t\) makes the probability of retaining index \(n\) exactly \(t^{|E(n)|}\).
The degree cutoff \(d=\lceil10\log_2(2+W_b)\rceil=O(L)\) costs at most \(2^{-d}W_b\le1\) on \([0,1/2]\) and retains the derivative at zero.
After substitution the first derivative of \(t\) vanishes there and the second is \(1/4\).
Integration bounds each cosine coefficient by twice the supremum norm of the truncated list polynomial.
Summing the squared frequencies and multiplying by four costs \(O(CL^2d^3)=O(CL^5)\).

At \(Q_i\), all other witnesses vanish and neither \(n_i\) nor \(2n_i\) vanishes, using oddness.
This proves both injectivity of signed sums and the asserted failure sets.
The two linear terms for each witness contribute \(-\mathrm i\lambda|b_{n_i}|\) together, with no other contribution.
Here \(r_1\lambda^2\le1\), \(2r_1(\lambda/2)^{p'}=2^{1-p'}\le1\), and the absolute coefficient sum is \((1+\lambda)^{r_1}\le e^{r_1^{1/p}}\).
The scaled last cost is at most \(\exp(-L^7+2L^6)\).
Thus \(L^6\le r_1^{1/p}\ll CL^5\) is impossible.
The selection before projection keeps this last estimate independent of the number originally offered.

Under (3) or its quadratic alternative, \(\log y_0=(6p+100)\log L=O((\log L)^2)=o(X)\), so \(y_0<R<Y<D\) and \(10^5D^2<A^2\) eventually.
Long divisors \(l>A^4\) cost \(O(A^{-3})\) by the same octave grouping with weight \(1/l\).
For a shorter contributing \(l>1\), \(n/l\) lies on the exact plateau since \(n\ge T/(10^5D^2)\), \(n\le3T/2\) and \(l>y_0\).
A pairwise coprime family gives one private full power \(q^{v_q(n)}\) per member, witnessed by its quotient.
The union of prime factors of a maximal such family meets every short contributor and has size \(O(L^{6p+1})\) since each member has at most \(4\log_2 A\) distinct prime factors.
An empty family costs zero.
For either sieve those primes exceed its own \(Z\), and each costs \(O(L/Z)\) before the \(L^2\) entry bound.
The resulting \(O(A^{-3}+L^{6p+4}/Z)\) gives (10), with power \(-96\) at \(y_0\) and exponent \(-100X+o(X)\) at \(Y\).
The unrestricted estimate on \(\tau\) uses only \(2C\) and the dilation weights through \(Y\).

### The energy test and small doubling (lines 324–394)

The large band through \(2T\) uses \(O(X^2)\) octaves.
Using (5) on the true list and summing dilation weights gives \(\|F\|_2\ll X\log(2y_0)\sqrt A L^3\ll\sqrt A L^4\).
For \(|v_n|>1/128\) we have \(|v_n|^2\le128^{p-2}|v_n|^p\).
Parseval and probability measure bound the transfer to \(G\) by \(128^{p/2-1}\|v_{\rm old}\|_p^{p/2}\), preserving real even symmetry and the support restriction to the band.
The first term of twice the new integral norm is \(O(L^{11/100}(\log L)^2)\).
Absorbing absolute constants into \(c\), the transfer term is bounded by \(X(c C\log(2y_0))^{p/2}\).
Eventually \(c\log(2y_0)\le(\log L)^3\), giving exponent at most \(1/20+1/2000+0.015\) in the general range.
For the larger quadratic allowance the bound is \(L^{1/20+1/100}(\log L)^3\).
Both costs are \(o(M)\) for \(M=L^{3/25}\).
This verifies (11) without imposing a quadratic norm bound on \(G\).

Maximizing \(t(1-t^2)^m\) gives the bound at \(t^2=1/(2m+1)\), and multiplication costs at most \(2^m\) in \(\mathcal A\).
Pointwise \(|Q|\le|P|\), hence \(\|Q\|_2\le s^{-1/2}\).
In the pairing with \(Q\), the first cost tends to zero since \(3/25<1/6\).
Coefficient interpolation bounds the other two costs by \(2^m(\|v\|_p s^{-1/p}+\|w\|_\infty)\).
The second and third tend to zero since \((\log s)/p\ge(L-O(L^{3/100}))/\log L\) and \(L^7\) both dominate \(m+\log L\).
This controls all frequencies of \(Q\) without counting its support.
The pairing of \(F\) with \(P\) has real part at least \(1-L^{-70}\).
Using \(|P-Q|\le m|P|^3\le m|P|^2\), orthogonality leaves at most \(E(S_0)\) ordered terms in the numerator of the fourth moment.
Thus \(1/2\le m\|F\|_2\sqrt{E(S_0)}/s^2\), giving exactly (12) and \(\log K_0=O(L^{3/100})\).

I checked the [v208 extraction](../../claims/Yin_C_G0147_v208.md#energy) starting at the graph argument.
Sums with multiplicity below \(s/(2K_0)\) lose at most \(s^3/(2K_0)\) in energy.
The remaining at most \(2K_0s\) sums give density at least \(\gamma=1/(2K_0)\) since multiplicity is at most \(s\).
For a random right neighborhood the expected squared size is at least \(\gamma^2 s^2\), and the expected count of ordered pairs with fewer than \(\gamma^2s/100\) common neighbors is at most \(\gamma^2s^2/100\).
Subtracting 50 times this count gives size \(b\ge\gamma s/\sqrt2\) and bad fraction at most \(1/50\) for some neighborhood.
Pruning vertices with more than \(b/4\) bad partners removes at most \(4b/50\).
Two survivors have at least \(b/2\) common good partners in the original neighborhood, giving \(\gg\gamma^5s^3\) walks of length four.
The alternating sum of edge sums fixes the endpoint difference, and the four sums recover the walk from a chosen first endpoint.
Choosing one pair per difference gives \(|A_0-A_0|\ll K_0^9s\) and \(|A_0|\gg s/K_0\).
For a nonempty minimizer \(Z\subseteq-A_0\) of \(q=|Z+A_0|/|Z|\), each translate overlapping the earlier union in \(t\) points already has at least \(qt\) points covered after addition of \(A_0\).
Summing increments for translates by \(A_0\) gives \(|A_0+A_0|\le|Z+A_0+A_0|\le q^2|Z|\) with \(q\ll K_0^{10}\).
This verifies the exponent 20 independently of any gap outside \(S_0\).
Hence \(\log|A_0|\ge L-O(L^{3/100})\) and \(\ell\log(2\ell)=o(X)\).

### Finite group, rounding and progressions (lines 396–508)

Fix \(G\) before choosing the prime \(p_0>8T\).
The centered embedding preserves its support and all pair sums of \(A_0\).
The normalized Fourier transform of \(a\) is \(G(-j/p_0)/p_0\), so continuous Riemann sums and \(2\|G\|_1\le M\) allow \(\|a\|_\infty\le\|a\|_{A}\le M\).
On the plateau, subtracting \(v,w\) from \(u\) costs at most \(1/128+O(\rho\log(2y_0))\), leaving (13) with \(L^{-70}\) included.
The smoothed input is this real \(a\).
The two uncut lists retain their separate accuracies.

For [San20 v5](../literature/San20/Yin_U001.md#local-regularity), cardinality doubling equals Haar doubling.
Proposition 8.1 supplies (14) for every probability on the first scale of the same system.
The centered interval is a one-character Bohr system of width \(w_0/p_0\) with \(w_0\to\infty\) by (6).
At radius \(r=\lambda w_0\) the quarter interval has \(2\lceil r/4\rceil-1\ge\max(1,r/4)\) points, and its difference set lies in the half interval.
Thus \(O(1)\) consecutive translates of the quarter interval cover the full interval even at singleton scales, and \(O(D^3)\) cover \([0,T]\) at scale one.
Lemma 2.4 bounds the difference cover by this quarter-scale cover, multiplies the bounds on intersection, and bounds the ordinary cover by the difference cover.
Lemmas 3.5 and 3.7(i) give a Bohr system with dimension increment \(O(1)\).
The density conclusion persists by containment.

In Proposition 7.1, \(d_0\ge1\) bounds the dimension, \(p_*=\lceil500X\rceil\) is finite and \(0<\delta_*=\kappa=1/(128M)\le1/2\).
Every translate of \(\nu\) gives \(L^{p_*}\) error at most \(1/128\) between \(a\) and \(v_*\) evaluated at the same translated point.
Lemma 4.2 at \(2\kappa\) bounds the oscillation by \(2\kappa\|a\|_\infty\le1/64\) throughout \(W_*\).
Only \(\nu\) needs support there.
The sum \(3/128<1/32\) proves (15).
The dimension increment is \(O(p_*M^2\log^2(2M))\), and the logarithmic covering increment is
\[
 O\!\left(Md_0\log(2Md_0)+p_*M^3\log^3(2p_*M^2)\right).
\]
Lemma 3.8(i) adds at most \(\dim\mathcal B'\log(4/\kappa)\).
With \(d_0\ll L^{9/100}\log^4 L\) the four costs, including the initial cover, have orders at most
\(L^{10/100}, L^{21/100}\log^5 L, L^{41/100}\log^3 L, L^{29/100}\log^3 L\), respectively.
The initial \(L^{9/100}\log^4 L\) fits the first bound.
Ordinary covering yields \(|W_*|\ge |A_0|/\mathcal C^\Delta(A_0;W_*)\ge\exp(L-o(L))\).
This requires no global integrality of \(a\) and no near-integer iteration.

The symmetric lifts have modulus below \(w_0\) and include a nonzero integer.
For their gcd \(h\), the bound \(1+2w_0/h\ge |W_*|\) gives \(J_0\ge\exp(L-o(L))\), dominating every stated fixed product of powers of \(L,D,R\).
The margins from \(I'\) to the ends of \(I^*\) and from \(I^*\) to the ends of the plateau exceed \(w_0\), with no modular wrap.
For integer \(n\in I^*\), (15) gives a support point with error at most \(1/32\), so (13) locates \(v_*(n)\) within \(3/64\) of an integer.
On disagreement the error exceeds \(1/8\), giving (16) by the \(p_*\)-moment bound.
The distance between rounded integers along any allowed shift inside \(I^*\) is at most \(2/16+1/64<1\).
Applying (14) to the reflected law gives probability at least \(\exp(-O(\ell\log(2\ell)))>4^{-p_*}\) of hitting \(A_0\) for some center.
That center lifts within \(w_0\) of \(I_T\), hence into \(I'\), so its rounded value is nonzero.

A difference divisible by \(h\) is a sum of lifts by symmetry and Bézout.
As long as the remaining sum has a sign, a term of that sign remains.
Moving by it can overshoot by at most \(w_0\), also the maximum excursion for an arbitrary step when already at the endpoint.
Consequently the entire path stays in \(I^*\).
Every residue occurs in \(I'\) by the lower bound on \(T/h\).
The agreement along paths defines the nonzero periodic integer function \(\alpha\), bounded by \(L^2\) by (16) and (5).

For \(m\ge T/(300Dh)\) consecutive terms of step \(h\) in \(I'\), averaging (16) controls the shifted errors since \(h\mid b\) and \(\alpha(n+b)=\alpha(n)\).
Returning to the given progression loses at most \(2w_0/(hm)\le600/(10^6D^2)\) in proportion, with no equidistribution assumption on \(\nu\).
On that progression the discrepancy between \(e\) and \(\alpha\) costs at most \(2L^2(4^{-p_*}+600/(10^6D^2))=o(e^{-80X})\) in the mean.
Adding (10) gives (17) for the actual \(u,\tau\), avoiding any fixed rounding loss.
The \(J_0\)-term progressions for \(0\le x<h\) in lines 504–508 are long enough and disjoint, and lie in \([T/101,T/30]\) by the floor definition and \(h=o(T)\).
Each supported residue has at least \(J_0/2\) nonzero entries there.
Integrality and a bounded number of octaves give \(1\le |S_\alpha|\ll A/J_0\) and \(\log|S_\alpha|\le L\).

### Primitive recovery (lines 510–579)

Fix squarefree \(2\le d\le R\) with all primes greater than \(y_0\) and \(2^{\omega(d)}\le L^4\).
The Chinese remainder parametrization permutes the nonzero local numerators by units.
Each prime factor contributes \(q-1\) or \(-1\), giving \(|c_d|\le d\) and mean absolute value \(\prod_{q\mid d}2(1-1/q)\le L^4\).
The inverse dilation identity is finite at each positive index since only divisors occur.
Since \(R<Y\), we have \(d\in\mathcal K\).
Writing \(k=dl\) with \(l\in\mathcal K\) factors out **all** multiples of \(d\) as \(d^{-1}D_d u\) before truncation, including repeated prime factors.
At tilt \(\theta=1/(100X)\), the log product is at most \(e\sum_{q\le Y}1/q+O(1)\) by \(q^\theta\le e\) and the summable quadratic remainders.
Thus \(D^{-\theta}=e^{-100X}\) leaves a tail costing at most \(O(d C X e^{-100X}(\log Y)^e)=o(1/d)\) since \(d\le e^X\).
The untilted weight is \(O(\log Y)\).

Uniformly for integer \(0\le x<h\), the indices \(dx+jh\) exceed \(T/100\) and are at most \((R+2J_0)h\le T/30\) eventually.
Within each contributing class \(j=j_0+ki\) for \(k\le D\), division gives \((dx+j_0h)/k+ih\), even if \((h,k)>1\).
All terms lie in \([T/(101D),T/30]\subset I'\) and the length is at least \(J_0/D-1\ge T/(300Dh)\).
Thus (17) for \(\tau\) costs at most \(d e^{-79X}\) before the factor \(1/k\) by relative class sizes.
When \(d\nmid k\), the replacement is \(k\)-periodic and each primitive character sums to zero over a complete class of length \(d/(d,k)>1\) in the common period.
At most \(dk\) terms remain, costing \(O(L^2d^2 k/J_0)\).
After weighting by \(1/k\), summing and multiplying by \(d\), the combined error is \(O(R^2e^{-79X}\log Y+L^2R^3D/J_0)=o(1)\).

In the extracted term use the \(u\) estimate at \(k=d\).
Constancy of \(c_d\) on each class and its absolute period mean bound the error inside \(1/d\) by \((1+d/J_0)L^{-65}\).
Completing that period costs \(O(L^2d^2/J_0)=o(1)\) there.
For \(d_1=(d,h), d_2=d/d_1\), precisely \(j=d_2i\bmod d\) contribute.
The prime factors in \(d_2\) supply \(\varphi(d_2)/d_2\) after normalization.
Writing \(i=\sum_{q\mid d_1}(d_1/q)i_q\bmod d_1\) gives shifts \(i_qh/q\) and weights \(q\mathbf1_{i_q=0}-1\), hence exactly \(I-P_q\) on averaging each coordinate.
This proves (18) uniformly, including \((d,h)=1\) with main term \(\varphi(d)\alpha(x)/d^2\) and \(d\mid h\) with main term \(Q_d\alpha(x)/d\).

### Summation, crossing and scope (lines 581–691)

The subgroups of prime orders dividing \(h\) form a direct sum, since the product of the other primes isolates each component with an invertible multiplier.
Recording its coset first is essential when the sum is proper.
Given the coset and all other coordinates of uniform \(Z_0\), the remaining coordinate is uniform on the \(k_q(Z_0)\) choices.
Factoring the joint probability into successive conditional probabilities and using concavity under further conditioning gives
\(\sum_{q\mid h}\mathbb E\log k_q(Z_0)\le\log|S_\alpha|\).
Thus at most \(L^{11}\) primes have expectation exceeding \(L^{-10}\), independently of the witness count.

For each remaining \(q\mid h\) above \(y_0\), at most a fraction \(L^{-10}/\log2\) of the fibers sampled this way have size at least two.
In counting measure the absolute contribution per supported \(x\) to \(\langle P_q\alpha,\alpha\rangle\) is at most \(L^4k_q(x)/q\).
Since \(|S_\alpha|\le\|\alpha\|_2^2\), the relative squared projection bound is even \(O(L^{-6})\).
The subgroup averages are commuting self-adjoint idempotents.
In the telescoping expansion of \(I-Q_d\) each summand projects onto a subspace of the corresponding \({\rm ran}\,P_q\).
With \(\omega(d)\le X/\log2\) the total loss is \(o(\|\alpha\|_2^2)\).
The inner product is at most \(\|\alpha\|_1\max_{S_\alpha}|Q_d\alpha|\) and \(\|\alpha\|_1\le\|\alpha\|_2^2\) by integrality.
The unshared product loses at most \(\omega(d)/y_0\).
Together with (18) this proves the uniform \(1/(2d)\) bound with a possibly different representative for each \(d\).
For \(h=1\) there is one supported residue, with no shared-prime projections and \(\mathcal E=\varnothing\).

The full harmonic sum through \(R\) is at least \(X\).
The unrestricted weight of the parts supported on primes through \(y_0\) is \(O(\log y_0)\).
From the remaining sum the square and prime exclusions lose at most \(O((1+X)(1+L^{11})/y_0)\).
Summing over squarefree divisors gives \(\sum_{n\le R}2^{\omega(n)}/n\le(1+X)^2\), so the extra loss is at most \((1+X)^2/L^4\).
Both losses tend to zero and \(X/\log y_0\to\infty\), allowing removal of one.

On the fresh band of ratio ten, (4) costs \(O(C\log(2y_0))\) for the integral part.
The transform sign gives phase \(\exp(-2\pi i dx_dt)\) and kernel argument \(a/d-ht\).
The shift of the summation interval changes only the phase.
Distinct reduced fractions have circle separation at least \(1/R^2\), so at most one kernel needs the bound one.
The other \(O(R^2)\) kernels each cost \(O(R^2/J_0)\) by the geometric series, uniformly even at a tie.
For fixed \(d\) the indices are distinct and Hölder costs \(d J_0^{-1/p}\|v_0\|_p\), while the uniform term costs \(d\|w'_0\|_\infty\).
Their sum over orders is \(O(R^2\log(2y_0)(C J_0^{-1/p}+\rho))=o(1)\) since \((\log J_0)/p\ge(L-o(L))/\log L\).
No disjointness between orders is required.
The lower bound \(\gg X/\log y_0\) contradicts the resulting upper bound since \(C\log^2(2y_0)\ll L^{1/100}(\log L)^4=o(X)\).
All large-\(L\) comparisons use absolute thresholds, so one enlargement of \(K\) proves (19) in both ranges.

For (20) one must apply (19) at a controlled first crossing.
In \(2^j\le l<2^{j+1}\) with \(j\ge1\), the distinct inputs \(h/l\) lie in \(I_{h/2^j}\), through \(h-1\) if nonempty.
The total contribution is at most \(A_{h-1}\sum_{j\ge1}2^{-j}=A_{h-1}\).
It follows that \(|e_h|\le 2C+A_{h-1}\).
For \(h\ge2\), removing \(h\) from \(I_h\) leaves a subset of \(I_{h-1}\), giving \(A_h\le2A_{h-1}+2C\).
At \(h=1\) this recurrence holds directly with \(A_0=0\).
Since \(\log2<S\), the first crossing satisfies \(2+A_h\le2e^S+2C\le4e^S\) and \(S\le L_h<S+2\).
Every prefix test is inherited with the same external \(C,p\).
Then (19) forces the prefix error to exceed \(e^{-L_h^7}\ge e^{-(S+2)^7}\), proving (20), including equality at the permitted tolerance.
The zero list and small horizons require no large-\(L\) argument if there is no crossing.

At \(p=2\), zero error gives \(L<(KC)^{100}\) directly.
For positive error the stated minimum is at most \((KC)^{100}+2\le3(KC)^{100}\), also when \(\epsilon\ge1\).
Under polynomial decay, \(\log(1/\epsilon)\ge(\lambda/2)\log A\) eventually on nonzero errors, giving exponent \(1/700\) with the stated dependence.
For fixed \(C,p\) any sequence of errors tending to zero eventually meets the fixed tolerance.
For the full omitted tail beyond any real \(1\le T\le H\), the column norm for \(i\le T\) is \(O(\sqrt{i/T})\) by summing \(l^{-2}\) for \(l>T/i\).
Summing on successive halvings gives \(O(A)\) independently of the error assumption, which supplies the bound on \(A\).
With \(H=2N\) and \(e_n=\mathbf1_{N<n\le2N}\), no second harmonic survives and \(A=N\).
Half a unit mass at \(t=0\) gives \(g_n=1/2\) with bounded \(W_H\) and error exactly \(1/2\).
This gives no sharp tolerance or extension of v90 (3).
The [individual Task](../../tasks/Yin_T_G0001_v1.md#contract) adopts the [common contract](../../tasks/Yin_T_G0002_v1.md#contract), which explains the reference in line 10.
Neither an unrestricted Mahler gap nor a countersequence follows here.

### Source completeness and prior evidence

I found adequate identification and support for the substantive inputs.
I accept the following external estimates at statement and application scope with the specific additional checks below.
I did not re-audit the complete external proofs.

* I checked [Ked07, Spring 2007, Theorem 4, p. 3](../literature/Ked07/Yin_U001.md#siegel-walfisz) in the original at modulus and residue one, error exponent three and auxiliary parameter one.
  Partial summation gives \(\log\log Z+c+O((\log Z)^{-2})\) for the reciprocal prime sum since the count error divided by \(t^2\) has integrable tail of that order.
  The leading coefficient one and the summable quadratic log remainders give both product estimates used here.
* I checked [Sanders, arXiv:1610.07092v5](../literature/San20/readme.md#arxiv-v5), pp. 1, 5–7, 10–12, 14–15, 22 and 27 for the normalization, covering and Bohr conventions, Lemmas 2.4, 3.5, 3.7(i), 3.8(i), 4.2 and Propositions 7.1 and 8.1.
  I also inspected selected internal estimates on pp. 17–37 and compared the [R1516 source checks](Yin_R_G1516_v1.md#source-checks-and-limits), [R1517](Yin_R_G1517_v1.md#finding) and [R1638](Yin_R_G1638_v1.md#finding).
  In (7.6) use the pre-dilation dimension in the cost.
  Nested approximate annihilators have disjoint new layers of relative Fourier masses \(\rho_i\gg\delta\), so there are \(O(1/\delta)\) increments and \(\sum_i\rho_i^2\le1\).
  The extra log cost per step is \(O((d_i+p\rho_i^2\delta^{-2}\log^2(2/\delta))\log(2/\delta))\) in the source notation and fits Proposition 7.1 for \(\kappa=\delta\).
* In Sanders's §8 use \(K=K_1\) and \(u=\log(2K)\) in the source notation.
  Taking \(m_i=s\lceil\log(2K^{2r_{i+1}})/\sqrt{\log(2L_i)}\rceil\) gives the needed upper bound in (8.5) without assuming the actual growth attains its bound.
  The cost in (8.4) is \(O(s^2r_{i+1}^3u^3)\) logarithmically using \(|A+S_i|/|A|\le K^{2r_i+1}\).
  It sums geometrically and \(\log(2L_{i+1})\le\log2+\sqrt{\log(2L_i)}\) bounds the last two logarithms at \(r\asymp\log(2u)\).
  Thus \(m\asymp sru\) and even \(K^{6(m^2+1)r}\) costs \(O(m^3/s)\) logarithmically, sufficient with large fixed \(s\).
* The printed p. 34 threshold using \((l+1)X\) does not give the p. 35 complement bound.
  The [recorded qualification](Yin_R_G1516_v1.md#source-checks-and-limits) uses \((1-\epsilon)m_G(lX)\) for \(|\widehat{\mathbf1_{lX}}|\).
Lemma 5.4 then applies to \((l-1)X,X\) with ratio at most \(3/2\).
For \(\epsilon=2^{-18}/d^2\), the width \(\sqrt{3\epsilon}/2<1/(512d)\) suffices in (8.6), and Parseval off the spectrum gives at most \((1-\epsilon)^{2k-2}m_G(lX)^{2k-1}\).
  This is at most half the lower bound in (8.7) for sufficiently large \(k\asymp d^3\log(2d)\).
  Averaging after (8.8) uses \(J+1\) scales, including \(J=0\).
* The translate \(S=x+X\) on pp. 29–30 need not lie in \(B''_1\) as in the statement of Lemma 8.4.
  Its p. 37 restriction argument uses positive mass and \(\mu_S*\widetilde{\mu_S}\le\mu(S)^{-2}\mu*\widetilde\mu\), valid for this translate.
  The density has mass one and conjugate norm at most \(\mu(S)^{-2/p}\le e\) for \(p=2+2\log(1/\mu(S))\).
  The inclusion \(B_1\subseteq(2r+2)(A-A)\subseteq4r(A-A)\) and \(|A+4r(A-A)|\le K^{8r+1}|A|\) suffice by mass and support for the density in (14).
  These qualifications preserve the two exponents used in v107.

I checked the provenance of the damping against [JKS24 v2, pp. 11–13](../../literature/pdf/JKS24.pdf#page=11), Notation 2.7 and Lemmas 2.8–2.11.
The phase in Lemma 2.11(1) lacks the factor two of Notation 2.7, as also observed in [R1526](Yin_R_G1526_v1.md#finding).
The local squared-modulus construction proves its own reversed spectral assertion.
I checked [Tao08 v3, Lemma 5.1 and proof of Theorem 5.2, pp. 13–16](../../literature/pdf/Tao08--arxiv-v3.pdf#page=13) for the neighborhood and popular-sum method with equal sets and counting measure.
The exact powers follow from the v208 calculation.
For Pet12 v3, Proposition 2.1, pp. 5–6 with second set \(A_0\), and Theorem 1.2, p. 2 with equal sets in the source growth checks, I used the recorded identifications in R1516 and R1517.
For the locally derived primitive-sum and entropy formulas I used [R1527 on Ramanujan weights](Yin_R_G1527_v1.md#ramanujan-weights-and-progression-errors) and [its coset calculation](Yin_R_G1527_v1.md#controlling-the-common-primes), also compared with [R1544](Yin_R_G1544_v1.md#source-completeness-earlier-findings-and-limits).
These identify the Ramanujan convention in Tot12b v2, p. 1, (1)–(2) and the entropy inequality in MT10 v2, p. 1, (2) applied on each conditional coset law.
I verified the bibliography entries for these works and Pet12, without reopening those three originals.

After my own checks I compared the relevant input passages with [R1636](Yin_R_G1636_v1.md#finding), [R1637](Yin_R_G1637_v1.md#finding), R1638 and [R1689](Yin_R_G1689_v1.md#finding) as well as the earlier findings above.
Before appended assessments, the v25, v89 and v105 bodies reproduce the R1544, R1637 and R1689 hashes respectively.
Omitting the two added citations in v88 lines 84 and 276 and removing the repeated qualification in v90 line 518, each in memory on its respective proof body, reproduces the R1636 and R1638 inputs.
The current v208 and San20 unit match R1517's updated inputs, v210 and v211 match R1544's files, and the v211 proof body matches R1527's longer variant.
The relevant inputs are the indicated band and graph arguments, prime and finite-group estimates and the adaptations checked here.
The earlier integer bounds, the global coefficient-gap theorem and the orbit applications supply no premise or inherited verdict for v107.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v107 statement](../../claims/Yin_C_G0917_v107.md#statement) | All of (1), (19), (20), (2), both thresholds, quantitative consequences, complex lists, common measures and Hardy extensions. |
| [Finding](#finding) | [v107 bands](../../claims/Yin_C_G0917_v107.md#bands) | Absolute uniformity in (3), real reduction, prime estimates, three costs in (4), columns and (5). |
| [Finding](#finding) | [v107 endpoint](../../claims/Yin_C_G0917_v107.md#interior) | (6)–(7), free frequencies, squared-modulus damping, algebra norm, all pairings and block lengths. |
| [Finding](#finding) | [v107 witnesses](../../claims/Yin_C_G0917_v107.md#witnesses) | Rough harmonics (8), taper, projection average, extraction and bounded-size test. |
| [Finding](#finding) | [v107 norm](../../claims/Yin_C_G0917_v107.md#error-norm) | Three-term infimum, contractions, pairing (9), all product norms and the ceiling in the witness bound. |
| [Finding](#finding) | [v107 sieves](../../claims/Yin_C_G0917_v107.md#sieves) | All five scales, full powers, prime union, long divisors and both pointwise and global estimates in (10). |
| [Finding](#finding) | [v107 energy](../../claims/Yin_C_G0917_v107.md#energy) | Distinct norms of F and G, transfer threshold, test Q, (11)–(12), graph extraction and growth losses. |
| [Finding](#finding) | [v107 smoothing](../../claims/Yin_C_G0917_v107.md#smoothing) | Finite transform, (13)–(15), intersections, probabilities, all dimension and covering costs and shift count. |
| [Finding](#finding) | [v107 period](../../claims/Yin_C_G0917_v107.md#period) | Lifts, gcd path, nonzero integer rounding, (16)–(17), endpoints and support count. |
| [Finding](#finding) | [v107 recovery](../../claims/Yin_C_G0917_v107.md#recovery) | Full uniform (18), all multiples, tilt, divided progressions, period completion and shared primes. |
| [Finding](#finding) | [v107 summation](../../claims/Yin_C_G0917_v107.md#contradiction) | Cosets, entropy, projections, reciprocal density, fixed band, separated kernels, both errors and (19). |
| [Finding](#finding) | [v107 crossing](../../claims/Yin_C_G0917_v107.md#crossing) | Same external bound on prefixes, overshoot, (20), quadratic and decay exponents, all zero-extension tails. |
| [Finding](#finding) | [v107 limits](../../claims/Yin_C_G0917_v107.md#limits) | Half-error example, scope of the comparison and excluded inferences. |
| [Finding](#finding) | [v88 notation](../../claims/Yin_C_G0917_v88.md#notation) | Divisor operators on prefixes, signs, zero extension and real octaves. |
| [Finding](#finding) | [C909 v7](../../claims/Yin_C_G0909_v7.md#coefficients) | Reciprocal and Möbius dilation weights only. |
| [Finding](#finding) | [v88 prime estimates](../../claims/Yin_C_G0917_v88.md#harmonic) | Initial prime product and partial summation only. |
| [Finding](#finding) | [v105 comparison](../../claims/Yin_C_G0917_v105.md#statement) | Scope of (1)–(2) and the common-measure multiplier. |
| [Finding](#finding) | [v105 measure](../../claims/Yin_C_G0917_v105.md#measure) | Separate infima, positive-frequency coefficients, normalization and norm control. |
| [Finding](#finding) | [v105 bands](../../claims/Yin_C_G0917_v105.md#bands) | Dyadic partition, inverse weight, dilated exact band (4) and free upper frequencies at the endpoint. |
| [Finding](#finding) | [v25 kernels](../../claims/Yin_C_G0917_v25.md#interpolation) | Second differences after (7) for smooth symbols and the truncated positive part. |
| [Finding](#finding) | [v89 norm](../../claims/Yin_C_G0917_v89.md#norm) | Rotation projections and pairing (5) with the added uniform summand checked here. |
| [Finding](#finding) | [v89 witnesses](../../claims/Yin_C_G0917_v89.md#witnesses) | Method of (6), differentiation and signed sums with the new selection and cost. |
| [Finding](#finding) | [v90 comparison](../../claims/Yin_C_G0917_v90.md#statement) | Earlier (1)–(2) and the additional hypotheses of (3) only. |
| [Finding](#finding) | [v90 bands](../../claims/Yin_C_G0917_v90.md#bands) | Cutoffs, inversion and column calculation with variable cost. |
| [Finding](#finding) | [v90 sieve](../../claims/Yin_C_G0917_v90.md#sieve) | Taper in (8) and the two scales in (9) with changed prime threshold. |
| [Finding](#finding) | [v90 smoothing](../../claims/Yin_C_G0917_v90.md#smoothing) | Band in (10) and the intersection, regularity and covering arguments in (11)–(13) at the new parameters. |
| [Finding](#finding) | [v90 period](../../claims/Yin_C_G0917_v90.md#period) | Interval geometry and progression arguments with the fixed rounding error removed before replacement. |
| [Finding](#finding) | [v90 recovery](../../claims/Yin_C_G0917_v90.md#recovery) | Shifted interval in (17), uncut identity, remainders and CRT mean. |
| [Finding](#finding) | [v90 summation](../../claims/Yin_C_G0917_v90.md#contradiction) | Final short interval and separated primitive kernels, with both new error charges checked here. |
| [Finding](#finding) | [C147 v210](../../claims/Yin_C_G0147_v210.md#occupancy) | One-sided method after (12) only, rederived with squared modulus and a different block count. |
| [Finding](#finding) | [C147 v208](../../claims/Yin_C_G0147_v208.md#energy) | Graph and minimum-growth deduction through (3) from ordered energy alone. |
| [Finding](#finding) | [C147 v211 smoothing](../../claims/Yin_C_G0147_v211.md#smoothing) | Interval system and difference covers at the scales used by v90 and v107. |
| [Finding](#finding) | [C147 v211 recovery](../../claims/Yin_C_G0147_v211.md#ramanujan) | Primitive convention, geometric inversion and tilted weight (15) with the new cutoff. |
| [Finding](#finding) | [C147 v211 fibers](../../claims/Yin_C_G0147_v211.md#fibers) | Conditional entropy and projection estimates in (16)–(18) with new magnitude bound. |
| [Finding](#finding) | [C147 v211 sum](../../claims/Yin_C_G0147_v211.md#summation) | Reciprocal exclusions (19) and separation (20) for the shifted test. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007, Theorem 4, p. 3, modulus one and exponent three. |
| [Finding](#finding) | [San20 transform](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | V5 p. 1, normalized finite transform, sign and dual counting norm. |
| [Finding](#finding) | [San20 estimates](../literature/San20/Yin_U001.md#local-regularity) | V5 Propositions 7.1 and 8.1 and Lemmas 2.4, 3.5, 3.7(i), 3.8(i), 4.2 with the source qualifications above. |
| [Finding](#finding) | [JKS24](../../literature/pdf/JKS24.pdf#page=11) | V2 pp. 11–13, Notation 2.7 and Lemmas 2.8–2.11 as construction provenance. |
| [Finding](#finding) | [Tao08](../../literature/pdf/Tao08--arxiv-v3.pdf#page=13) | V3 pp. 13–16, neighborhood and popular-sum method for equal sets. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Relation to the common question only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted objective and completion criteria for scope comparison only. |
