---
author: Yin
---

# Independent whole-proof review of the quadratic tail at one cutoff in C917 v101

<a id="finding"></a>
## Finding on the single-cutoff estimate

At 2026-12-13T07:05 UTC I concluded an independent mathematical review for Yin of [C917 v101](../../claims/Yin_C_G0917_v101.md#statement), lines 1–316, SHA-256 `31BE2E29866882E95C799F71DFB94EB89320BD388712F243A72143BB1B384FC1`.
I worked as a separate reviewing agent outside proof development, with the fixed proof, applicable rules, review instructions and necessary mathematical inputs, without proposer discussion.
I formed my findings on v101 and the premises it uses before consulting the v88 assessment and its selected review.

**I find the whole argument valid and recommend adoption at the stated scope.**
For arbitrary signed integer lists extended by zero, (1) at \(H\) alone implies (2), including \(O_{C,\epsilon}(R^{-1+\epsilon})\) for the octave square sum for every fixed \(\epsilon>0\), uniformly in \(H\), the list and real \(R\ge1\).
I also find (3) valid with the allowed additional primes, and (7) valid under (5) alone for every fixed \(L\ge1\) and \(0<\delta<\rho\) with the stated operators.
I found no unresolved mathematical premise or circular use.
The source note below identifies a classical estimate proved directly in the candidate.

This answers the question following [v88, (4)](../../claims/Yin_C_G0917_v88.md#statement).
It requires neither an earlier-prefix decay hypothesis nor control of a quotient degree.
The proof leaves the uniform \(O_C(R^{-1})\) octave bound undecided.
The result does not settle either alternative for Lehmer’s problem.
This finding makes no assessment decision and covers no subsequent application or completion of [G0001](../../tasks/Yin_T_G0001_v1.md#contract) under the [common Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract).

### Restricted divisor matrix, (3)–(4)

Taking absolute values before applying the entrywise majorant covers complex entries and all deletions.
For the full positive convolution the prime-power coefficients are \((j+1)a_\ell^j\) by multiplicativity.
With \(\lambda\le1/8\) and \(c=1/100\) we have \(a_\ell\le e^c2^{-3/8}<1\), so the dilation series costs at most \((1-a_\ell)^{-2}\) in operator norm.
A fixed initial interval therefore costs \(O_B(1)\).
For the added primes \(e^c\le\ell^{1/8}\) gives \(\sum a_\ell\le t^{L'-B/4}\le t^{-1}\), again a bounded product.
Both products can act on the input first because the full convolutions commute and the row projection remains last.

For \(\ell\le t^B\), \(a_\ell\le e^{B+c}/\sqrt\ell\).
Taking negative logarithms of the modulus-one product in [Wil74](../literature/Wil74/Yin_U001.md#prime-product) gives \(\sum_{\ell\le x}1/\ell=\log\log x+O(1)\) since the higher terms sum absolutely.
For \(t^{1/u}\ge2\) the difference over the full interval is at most \(\log(Bu)+O(1)\).
Otherwise \(\log t<u\log2\) gives the same order of upper bound from the upper endpoint.
Thus (4) and \(\sum a_\ell^2\ll_B\log(2u)\) hold uniformly for \(u\ge1\) on the remaining primes.

Fixing the part outside those primes gives disjoint input and output blocks.
For a valuation difference \(j\) the common input valuations in the row Gram matrix give at most
\[
 (j+1)a_\ell^j\sum_{h\ge0}(h+1)^2a_\ell^{2h}
 =(j+1)a_\ell^j\frac{1+a_\ell^2}{(1-a_\ell^2)^3}.
\]
Here \(h+j+1\le(h+1)(j+1)\) and \(j+1\le2^j\).
The product of the rational factors costs \(\exp(O_B(\log(2u)))\).
For \(r=2a_\ell\) the two parity bounds follow by summing \(1+2\sum_{h\ge1}r^{2h}\) and \(2\sum_{h\ge0}r^{2h+1}\) in either direction.
Cauchy–Schwarz bounds the rectangular operator norms by these sums.
Zero extension and successive application in the individual coordinates justify multiplying the bounds even for a nonproduct row set.
The class norms preserve the sum of squares and have at most \(t^L\) nonzero entries.
Factoring out \(\prod_\ell\frac{1+r_\ell^2}{1-r_\ell^2}\) costs another \(\exp(O_B(\log(2u)))\) and leaves at most \(2r_\ell\) per differing coordinate.
On \([X,2X)\) take \(C_B\ge4e^{B+c}\) and the initial cutoff large enough for \(q_\ell=C_B/\sqrt X\le1/2\).
Then \(2r_\ell\le q_\ell\) and \(q_\ell^2\le2C_B^2/\ell\), as required.

### Sorting, support count and weights

For entries \(a,b\) and \(d,e\) of two fibers the ordering-dependent term is \((1-q)(a-b)(d-e)/2\) times the nonnegative kernel in the other coordinates.
Simultaneous sorting replaces the two differences by their absolute values.
For \(10,01\) the same identity uses \(q^2\) in place of \(q\), and the couplings to either \(00\) or \(11\) are equal because the two coordinates now have identical weights.
Each actual swap moves the larger coefficient to a strictly smaller sum of ranks.
The resulting strict decrease of the weighted rank sum and finiteness of the permutations imply termination with both closure properties.
The vector may move outside its initial support because the majorized form is defined on the whole finite cube.
The number of nonzero entries and the Euclidean norm are unchanged.

Deletion gives \(2^{|S|}\le t^L\) for every supported \(S\).
If \(t^{1/u}\le2(\log t)^{16}\), then \(s=(\log t)/u\) satisfies \(s\le\log2+16\log u+16\log s\).
Bounded \(s\) suffices, and otherwise \(16\log s\le s/2\) gives the required \(O_L(u\log(2u))\) count.
In the other case \(X>(\log t)^{16}\), so \(X^{1/8}>(\log t)^2\) dominates \(2L\log t/\log2\).
If \(h_X>0\), the full \(g_X=\lfloor X^{1/4}\rfloor\) early primes exist and \(g_X/h_X\ge X^{1/8}\).
Deleting early primes first leaves every choice of \(h_X\) distinct early replacements available, independently across intervals.
Since \((g_X-j)/(h_X-j)\ge g_X/h_X\) for \(0\le j<h_X\), this gives
\[
 L\log t\ge\sum_X\log\binom{g_X}{h_X}
 \ge \tfrac18\sum_X h_X\log X
 \ge \frac{\log t}{16u}\sum_X h_X
\]
over the intervals with \(h_X>0\), using \(X>t^{1/u}/2\) and \((\log t)/u\ge2\log2\).
In particular \(\sum_X h_X\le16Lu\) in this case.

In the weighted row sum on the sorted support, extending the second set to the cube gives factors \(1+q_\ell v_\ell\) off \(S\) and \(1+q_\ell/v_\ell\) on \(S\).
The early primes contribute at most \(C_B\sum_X X^{-1/4}\) to the logarithm.
The remaining absent primes cost at most \(\sqrt u\sum q_\ell^2\), and the present ones at most \(\sum h_X/\sqrt u\).
Positivity of the weights suffices even if \(\sqrt u\,q_\ell>1\).
The symmetric two-term inequality in v101 now bounds the form by \(\exp(O_{L,B}(\sqrt u\log(2u)))\) times the squared norm.
Taking the square root of the Gram bound and restoring the bounded input operators gives (3) with a constant depending only on \(L,B\).
With no primes the matrix is diagonal with entries of modulus at most one.

### Dependency checks and the first moment (5)

I checked the following arguments in [v88](../../claims/Yin_C_G0917_v88.md#notation), SHA-256 `F0A9F58BCD8FD62A6A83A0DCCA69CD8CFD2EC59BBA569E58ADE8FA776559B2B3`, at the scopes needed here.
Its energy parameter is \(C_*=E(H)/H\le C\).
The coefficient of \(D_d\) in either inverse composition of [the divisor operators](../../claims/Yin_C_G0909_v7.md#coefficients) is \(d^{-1}\sum_{l\mid d}\mu_{\rm M}(l)=\mathbf1_{d=1}\).
Restricting the primes gives the stated smooth inverse pair, and \(K_{\mathcal P}J\) leaves exactly the rough divisors.
All identities use finitely many terms at each index.
In particular \(C=0\) forces the zero list.

For [v88, (5)](../../claims/Yin_C_G0917_v88.md#harmonic), write \(B_0\ge Y^8\) for its scale and \(U_0=B_0^{1/4}\).
At \(D=|D_1|>U_0/2\) the term at one suffices since \(B_0^{-1/8}D>B_0^{1/8}/2\), and \(D=0\) is immediate.
Otherwise removing excluded prime powers and then a square bounds the harmonic mass through \(U_0\) by \(O(Z(\log(2Y)+\log(2+D)))\).
Here the extra primes cost a bounded product since their reciprocal sum is at most one.
Given any prior tests, deletion of the next eligible \(p\) injects continuations containing it into omissions with \(p\) times the mass.
The initial cap admits \(D^2\).
Up to \(p/2\) the current integer minimizes absolute value in its congruence class.
Above \(p/2\), oddness and the next cap parameter at least \(p+1\) make omission alone sufficient since \((1-1/p)(p+1)^2\ge p^2\).
The terminal weighted sum therefore dominates \(ZD^2\), including the empty test case.
For \(|D_m|\le\sqrt{B_0}/2\), multiplication by a prime \(p\notin\mathcal P\) in \((\sqrt{B_0},B_0^{3/4}]\) gives \(|D_{mp}|\ge |D_m|\), and the product uniquely identifies that prime and \(m\).
The full interval has reciprocal mass \(\log(3/2)+o(1)\), of which the extra exclusions cost at most \(Y/\sqrt{B_0}\le Y^{-3}\).
For larger values \(B_0^{-1/8}D_m^2>B_0^{7/8}/4\) covers the terminal cap.
This proves the required linear estimate since \(\log(2+D)\ll D\) for \(D\ge1\).

In [v88, (6)–(8)](../../claims/Yin_C_G0917_v88.md#cyclic) the two values compared are the mean \(z_N\) and the unit-residue value \(e^0_N\).
The extra summands of \(W_{ap}\) for \(p\nmid a\) are multiples of \(p\), so differences at two points satisfy the integer tests.
A character of order \(k\) has average against the indicator of multiples of \(m\mid v\) equal to \(\mathbf1_{k\mid m}/m\).
For \((a,k)=1\) and rough \(l\mid av/k\), taking \(d=(a,l)\) gives \(s=a/d,\ m=kl/d\) with \(m\mid v\), since \(l/d\) is coprime to \(a/d\).
The inverse is \(l=(a/s)(m/k)\), proving the coefficient formula including shared prime powers of \(a\) and \(v/k\).
For \(a=a'b\) with \(b\) supported on the primes of \(k\) and \((a',k)=1\), only \(s\mid a'\) survive.
Summing \(1/b\) costs \(k/\varphi(k)\), so the coefficient weight after accounting for the characters is \((\varphi(k)/a')(k/\varphi(k))(a'/k)^2=a'/k\).

For [the conditioning step](../../claims/Yin_C_G0917_v88.md#conditioning) take \(\alpha=1/2\).
At \(P_0=Y^{16}\) the independent-copy difference is integral, so its absolute first moment is bounded by twice the variance, with conditioning cost \(O(\log(2Y))\).
For the step from \(P\) to \(P^2\), refreshing components above \(P\) under the stronger conditioning gives exactly the weaker conditional law by independence of the prime-power residues.
After bounding the conditioning cost by \(O(\log P)\), apply the harmonic estimate to the unconditional pair with \(B_0=\sqrt P\).
Twice the expected conditional variance counts precisely the character orders with a prime above \(P\) by orthogonality.
Thus \(a\le B_0<\sqrt k\), the logarithm ratio is two, the large strips are disjoint and the small-strip weights sum to at most \(\sum_{i\ge0}Y^{-2^i}\).
This gives (6) uniformly, with zero discrepancy for \(v=1\) and all resulting indices \(aN/k\le N/\sqrt k\le H\).

For [v88, (9)](../../claims/Yin_C_G0917_v88.md#rows), conjugation by \(\sqrt n\) gives \(d_b(l)/\sqrt l\) in each rough block.
Expansion of the finite torus product and projection onto nonnegative exponents select exactly \(u=dl\) in the transpose.
For \(s\) tested smooth parts the polynomial has supremum at most \(\sqrt s\) times its Euclidean norm.
Hölder with \(2s_0,2s_0/(s_0-1)\) therefore costs \(s^{1/(2s_0)}\).
Each log summand is centered by its series and bounded by \(2/(\sqrt p-1)\le7/\sqrt p\) for both \(b=1,2\).
The symmetric exponential moment gives log cost at most \(49s_0\sum_{p\in\mathcal P}1/p\) for \(\|V_b\|_{2s_0}\).
With \(D_Y=1+\log\log(3Y)\) and \(s_0=\max(2,\sqrt{\log(3s)/D_Y})\), the combined log cost is \(O(\sqrt{D_Y\log(3s)}+D_Y)\), also for \(s=1\).
Distinct rough blocks sum in squares.

For [v88, (10)](../../claims/Yin_C_G0917_v88.md#simultaneous) the reduced fractions \(a/k\) distinguish the indices of a single test and the distinct smooth parts separate different tests.
Multiplication by \(N/H\) gives exactly the weight \((aN/k)/H\).
The proof uses only separation and at most \(Y\) added primes, even when more primes are used than the one-per-pair construction needs.
For \(s=|U|\le t^F\) and \(B\ge\max(2,2F)\), \(s^2\le t^{2F}\le Y\) and \(N/H\le t\le\sqrt Y\).
Every unequal pair agreeing through \(Y\) differs at a prime above \(Y\), so the required choice exists.

Write \(D_U=\sum_U(m/H)|z_m-e^0_m|\) and \(Z_U^2=\sum_{m\in U,\,m\le H}(m/H)|z_m|^2\).
For \(s>0\) we get \(D_U\ll C\log(2Y)\mathcal B(s,Y)^2\) and \(Z_U^2\le C\mathcal B(s,Y)^2\) because \(K_{\mathcal P}\) on the prefix uses only that prefix.
Both are \(t^{o(1)}\) uniformly for fixed \(C,F,B\) since \(D_Y=O_B(1+\log\log t)\) and \(\log(3s)=O_F(\log t)\).
The occupied weight is at most \(W\) by integrality, so \(W\le D_U+Z_U\sqrt W\le D_U+(Z_U^2+W)/2\).
This gives (5) with upper bound \(3D_U+Z_U^2\), and the empty case costs zero.

### Prime bands, cancellation and the stopping estimate

The set \(U\) in (7) lies through \(Ht\) and has size at most \(t^{L+\delta}\).
Choose one separating \(\mathcal P\) for this set, fixing \(F=L+\delta+1\) and \(B>8F+4\) large enough for (5).
The half-open bands assign each prime exactly once, including at the powers of \(t\), and only finitely many are nonempty.
The cumulative thresholds are \(b_i=\delta-\delta/(2(i+1))\).
A tie continues, an empty band cannot cause a first stop, and a multiplier with no stop has \(l\le t^\delta\).
For \(n=lm\) in \(S\),
\[
 w_t(n)/l=(m/H)(n/H)^{2/\log t}\le e^2m/H.
\]
There are at most \(\lfloor t^\delta\rfloor\) such multipliers per \(m\), giving (8) by (5).

For a first stop at \(i\), membership of \(h\) in \(A_i\) is determined before specifying any later prime powers.
Unique factorization therefore leaves the full later sum for each \(h\).
With \(P\) the union through \(i\), the cancellation before output restriction is
\[
 J_{\mathcal P\setminus P}z=J_{\mathcal P\setminus P}K_{\mathcal P\setminus P}K_Py=K_Py.
\]
The identity is coefficientwise, so no global weighted summability of \(y\) has been assumed.
In (9) the factor from \(K_P\) is \(\mu_{\rm M}(j)/j\) for square-free \(j\) supported on \(P\).
Even if \(j\) and \(h\) share primes there are at most \(\tau(k)\) choices at \(k=hj\).
All inputs belong to \(\mathcal D_{\delta/2}(S)\) since \(k\ge h>t^{b_i}\).
The weight ratio contributes \(k^{1/2+1/\log t}\), leaving \(k^{-1/2+1/\log t}\) per factorization.

The primes through band \(i\) exceed \(t^{1/2^{i+1}}\), and \(L'=2F\) satisfies \(B>4L'+4\).
The \(i=0\) norm is bounded by (3) at \(u=2\).
For \(i\ge1\), the previous product did not exceed \(t^{b_{i-1}}\), so \(l_i>t^{d_i}\).
Every prime factor of \(l_i\) is at most \(t^{2^{-i}}\), hence \(\Omega(k)\ge\Omega(l_i)>2^i d_i\).
Applying (3) at \(u=2^{i+1}\) after extracting \(e^{-c2^i d_i}\) gives a log bound
\[
 O_{L,B}(2^{i/2}(i+1))-\frac{c\delta\,2^i}{2i(i+1)}.
\]
The negative term eventually dominates twice the positive bound, so the norms sum to a constant independent of \(t,H,S\).
All bands use the same input set.
Pairing the sum with \(y|_S\) gives at most \(M\sqrt{Q_t(S)Q_t(\mathcal D_{\delta/2}(S))}\) for a fixed \(M\).
The remaining pairing is at most \(t^{-\rho}\) times (8).
Absorbing \(Q_t(S)/2\) gives (7) with coefficient \(M^2\) on the divisor term and twice the residual bound.
Neither this deduction from (5) nor (3) uses integrality.

### Uniform summation and the octave exponent

I checked [v88, (2)–(3)](../../claims/Yin_C_G0917_v88.md#tail) independently of a quadratic endpoint.
For \(s\ge1\) selected indices in an octave the intermediate divisors above \(H\) include the selected indices and number at most \(2Rs\).
Their complementary factors are at most \(2R\), hence smooth with \(Y=A(2Rs)^2\) for a large absolute \(A\).
This choice permits simultaneous testing at \(\alpha=1/2\).
For the portion of \(J_{\mathcal P}z\) with intermediate index through \(H\), the composed matrix has majorant \(\tau(l)/l\).
By v88, (9) the weighted norm on the selected outputs is at most \(\mathcal B\sqrt{CH}\), so their unweighted norm is at most \(\mathcal B\sqrt{C/R}\) since each index exceeds \(RH\).
For \(M>H\) the column norm is \(O(\sqrt{M/(RH)})\) by the tail of \(\sum l^{-2}\), including \(RH/M<1\).
It is thus \(O((M/H)/\sqrt R)\), and \(e^0_M=0\) allows v88, (10) to bound this part by \(O(C\log(2Y)\mathcal B^2/\sqrt R)\).
The logarithm of the loss is \(O(\sqrt{\log(3Rs)(1+\log\log(3Rs))})\).
Thus the norm on the selected indices is \(O_\xi((\sqrt C+C)R^{-1/2}(2Rs)^\xi)\) for every fixed \(\xi>0\).
Testing the largest \(s\) magnitudes at \(\xi=1/8\) bounds the \(s\)-th by \(O_C((Rs)^{-3/8})\).
The fourth powers sum over all ranks and dyadic octaves independently of \(H\).

Thus \(|S_t|\ll_C t^8\), permitting \(L=9\) beyond a fixed starting index depending only on \(C\).
At \(\rho=1,\ \delta=1/2\), take \(F=21/2\) and sufficiently large fixed \(B>88\).
Each divisor input is strictly below \(Ht^{1/8-1/4}=Ht^{-1/8}\), counted once as a set element.
The error in (7) is \(O_C(t^{-1/4})\) on taking a fixed quarter power in the subpower bound.
In (10) there are no eligible indices for \(m\ge H\).
Otherwise, going backwards from the last eligible \(j\), if any, the ratio \(\log(H/m)/\log t_j\) starts at least at \(b\) and doubles.
The sum of the weights is bounded by \((m/H)\sum_{h\ge0}e^{-2b2^h}\).
Nonnegativity permits summation in either order.
Using \(b=1/8\), (1) and \(w_t(n)\ge n/H\) above \(H\) gives (11).

The intervals \((t_j^{-2},t_j^{-1}]\) assign a shared endpoint to the next interval and partition all positive amplitudes through the initial upper threshold.
Larger amplitudes account for \(O_C(1)\) entries by the fourth moment.
Any other omitted nonzero entry on \((RH,2RH]\) has \(Ht^{1/8}<n\le2RH\), so \(t<(2R)^8\) and \(|y_n|>(2R)^{-16}\).
The fourth moment thus bounds the remaining count by \(s\ll_C(2R)^{64}\).
If \(s>0\), squaring the restricted estimate costs \((2Rs)^{2\xi}\ll_{C,\xi}R^{130\xi}\).
The contribution covered by (11) is \(O_C(R^{-1})\).
Hence \(\xi=1/260\) gives \(R^{-1/2}\), and \(\xi=\epsilon/130\) gives \(R^{-1+\epsilon}\).
The dyadic octaves cover the entire tail exactly once and the first bound sums.
This includes \(R=1\), \(H=1\), empty sets and zero coefficients.

### Sharpness, examples and source completeness

With \(e_H=1\) alone, \(E(H)=H\) and only the entries \(y_{kH}=1/k\) survive.
Integral comparison gives the octave sum \(1/(2R)+O(R^{-2})\) as \(R\to\infty\), excluding \(o(R^{-1})\).
In [the primorial examples](../../claims/Yin_C_G0917_v88.md#examples), [cyclotomic inversion](../../claims/Yin_C_G0147_v130.md#coordinates) gives the exponents \(\mu_{\rm M}(d)\) at \(H/d\).
At \(n=aH/b\) in lowest terms relative to \(H\), precisely \(b\mid d\) contribute, giving \(y_n=\mu_{\rm M}(b)q_0 b/(a\varphi(b))\), \(q_0=\varphi(H)/H\).
The prefix energy divided by \(H\) is at most \(q_0^2\sum_{b\mid H} b(1+\log b)/\varphi(b)^2\).
The sum without \(\log b\) factors as \(\prod_{p\le P}(1+p/(p-1)^2)\) and is \(O(\log(2P))\) since \(p/(p-1)^2=1/p+O(p^{-2})\).
Insertion of \(\log b\) costs at most another \(O(\log(2P))\) by partial summation of \((\log p)/p\).
Thus \(q_0\asymp1/\log(2P)\) suffices while \(\prod_{p\le P}(1+1/p)\) diverges.
For the real construction with \(H=N-1\), squarefreeness gives \(E(H)=N\) from \(y=x\) on the prefix.
Omitting the diagonal of \(Kx\) at \(N\) gives \(y_N=-\sqrt V\), where \(V=\prod_{p\mid N}(1+1/p)-1\to\infty\).
Here \(C_*\le2\) and \(0<|e_1|<1\) eventually.
The integer tests and the occupied-weight inequality are genuine uses of the hypothesis.

I verified [Williams, pp. 353 and 356, (1.1) and Theorem 1](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf#page=4) at \(k=l=1\) and [Kedlaya, Spring 2007, p. 3, Theorem 4](../literature/Ked07/Yin_U001.md#siegel-walfisz) at modulus and residue one with \(A=3\) and auxiliary parameter one.
I accept these statements at that scope without re-auditing their proofs.
The former gives \(e^{-\gamma}/\log x+O((\log x)^{-2})\) for the product.
In the latter, partial summation of the prime-count error leaves a constant plus \(O((\log x)^{-2})\) in the reciprocal sum, justifying the positive interval mass used in v88.
I checked the width \(2h\) exponential moment against [Hoeffding, p. 22, (4.12)–(4.16)](../literature/Hoe63/Yin_U001.md#independent-sum), giving the exponent \(t^2h^2/2\) also proved locally.

[Bondarenko and Seip, arXiv:1402.0249v4, Lemmas 2–3, pp. 8–10](https://arxiv.org/pdf/1402.0249#page=8) concern completeness for extremal divisor-closed square-free sets and a restriction on the indices in complete sets.
Their [remark 2 on p. 16](https://arxiv.org/pdf/1402.0249#page=16) highlights the constant-coefficient restriction of their argument.
The citation in v101 correctly gives motivation only.
The simultaneous sorts for arbitrary coefficients were checked above.

One attribution is implicit at v101 lines 150–162.
The weighted form estimate is the symmetric case of the [weighted Schur test, Tec24, Exercise 7.2, Lemma 0.1, p. 1](https://www.iaa.tu-bs.de/konmerz/ws2324/ha/exercises/hw7.pdf#page=1).
I verified the statement with counting measure, \(p=2\) and \(w(S,T)=(v(T)/v(S))^2\), for which the two suprema agree by symmetry.
The parity bounds correspond to unit weights.
This identification can be made explicit in the Claim at adoption.
The direct inequality in the proof leaves no mathematical gap or outstanding source verification at this step.

After my own checks I compared [the v88 decision](../../claims/Yin_C_G0917_v88.md#decision-signed-prefix) and [R1636](Yin_R_G1636_v1.md#finding), including its independent relationship and exact bindings.
Omitting the two attribution lines 84 and 276 from the present v88 lines 1–422 in memory reproduces the 420-line SHA-256 recorded there.
The new lines identify Williams and Hoeffding, and the mathematical inputs agree at the scopes used above.
The earlier review covers only v88 in this argument.
I did not rely on the all-prefix implication of v88, conduct a priority search or perform proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v101 statement](../../claims/Yin_C_G0917_v101.md#statement) | Entire single-cutoff claim (1)–(2), both octave rates, quadratic tail and uniformity. |
| [Finding](#finding) | [v101 notation](../../claims/Yin_C_G0917_v101.md#notation) | Positive indices, signed integer data, zero extension, divisor transform, energy and parameter ranges. |
| [Finding](#finding) | [v101 matrix](../../claims/Yin_C_G0917_v101.md#matrix) | Full (3)–(4), arbitrary row and entry restrictions, prime factors, exponent shift, constants and extra primes. |
| [Finding](#finding) | [v101 parity](../../claims/Yin_C_G0917_v101.md#parity) | Gram estimate, block decomposition, parity compression, norm and dyadic majorant. |
| [Finding](#finding) | [v101 compression](../../claims/Yin_C_G0917_v101.md#compression) | Both sorts, termination, support counts in both regimes, weighted form and recovery of (3). |
| [Finding](#finding) | [v101 test](../../claims/Yin_C_G0917_v101.md#test) | Smooth operators, arbitrary separating primes, uniform (5) from (1) and integrality. |
| [Finding](#finding) | [v101 stopping](../../claims/Yin_C_G0917_v101.md#stopping) | Full conditional argument (6)–(9), first stop, cancellation, conjugation, band summability and absorption. |
| [Finding](#finding) | [v101 summation](../../claims/Yin_C_G0917_v101.md#summation) | (10)–(11), all amplitude boundaries, restricted norm loss, constants and endpoint from one cutoff. |
| [Finding](#finding) | [v101 limits](../../claims/Yin_C_G0917_v101.md#limits) | Sharpness example, both v88 comparisons and role of integrality. |
| [Finding](#finding) | [v88 statement](../../claims/Yin_C_G0917_v88.md#statement) | Restricted octave estimate (2), (3) at exponent four and scope of the question after (4). |
| [Finding](#finding) | [v88 notation](../../claims/Yin_C_G0917_v88.md#notation) | Divisor inverses, prefix energy, real octaves and zero extension. |
| [Finding](#finding) | [v88 harmonic estimate](../../claims/Yin_C_G0917_v88.md#harmonic) | Integer congruence estimate (5), caps, prime ranges and uniform extra exclusions. |
| [Finding](#finding) | [v88 cyclic estimate](../../claims/Yin_C_G0917_v88.md#cyclic) | Rough divisors, integer tests, exact-order coefficients (6)–(8) and multiplicities at \(\alpha=1/2\). |
| [Finding](#finding) | [v88 conditioning](../../claims/Yin_C_G0917_v88.md#conditioning) | Coupling, conditional variance, telescoping costs and prefix indices in (6) at \(\alpha=1/2\). |
| [Finding](#finding) | [v88 rows](../../claims/Yin_C_G0917_v88.md#rows) | Both majorants in (9), finite torus projection and uniform moment bound. |
| [Finding](#finding) | [v88 simultaneous tests](../../claims/Yin_C_G0917_v88.md#simultaneous) | Separation, disjoint weighted sums and (10) at \(\alpha=1/2\) for the sets allowed in v101. |
| [Finding](#finding) | [v88 tail](../../claims/Yin_C_G0917_v88.md#tail) | Both pieces of (2), subpower cost and rank argument for the fourth moment. |
| [Finding](#finding) | [v88 examples](../../claims/Yin_C_G0917_v88.md#examples) | Primorial absolute weight at bounded energy and unbounded first omission for real data. |
| [Finding](#finding) | [C909 v7](../../claims/Yin_C_G0909_v7.md#coefficients) | Divisor operator conventions and inversion only. |
| [Finding](#finding) | [C147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Cyclotomic inversion for the primorial example only. |
| [Finding](#finding) | [Wil74](../literature/Wil74/Yin_U001.md#prime-product) | Theorem 1 at modulus one, prime product and reciprocal-sum estimate in (4). |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Modulus-one prime count and partial summation for the v88 prime estimates. |
| [Finding](#finding) | [Hoe63](../literature/Hoe63/Yin_U001.md#independent-sum) | Symmetric centered exponential moment used in the proof of v88, (9). |
