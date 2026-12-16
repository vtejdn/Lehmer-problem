---
author: Yin
---

# Independent review of the cost of localized packets in C798 v4

<a id="finding"></a>
## Whole-proof finding

At 2026-12-16T00:40 UTC I found the full [statement and proof of C798 v4](../../claims/Yin_C_G0798_v4.md#statement) supported, including (2)–(5), the second Salem argument and (24)–(27).
The replacement closes the defect in the weighted past identified in [R2009](Yin_R_G2009_v1.md#finding) and recorded under “Growth in the weighted past of several expanding modes” in `mathematics/erratum.md`.
The conclusion applies to v4 alone.
The earlier objection still applies to v3.

I reviewed for Sheng Yin as a separate agent outside the development of the original proof and its replacement, without collaborator dialogue or a substantive repair of my own.
Before inspection I verified the pre-decision working file against SHA-256 `B6FFF83103D86750225F63A4FAED81489992E7BAFFA1B5F5C4BD3D1B189635B0`.
The assignment identified the issues to test.
I first read the rules and Task scope, the v4 mathematical text from the statement through its limits, and the relevant mathematical inputs, including the v2 packet and amplification argument.
I formed my own findings before opening the v4 provenance paragraph, the erratum, the affected v3 passages or earlier project verdicts on these arguments.
I then compared the objection, checked the dependency decisions and review bindings, and completed the source checks below.
No other erratum affected these inputs.
This is a mathematical review of the specified revision.
Adoption and Task completion lie outside it.

### The arithmetic input and the first charge

Take the homogeneous solution through the \(d\) values immediately preceding \(j_*\).
The constant coefficient \(\pm1\) gives agreement backwards, and monicity gives the exact nonzero integer discrepancy at \(j_*\).
The entire coefficient row then propagates integral discrepancies forwards.
For reciprocal degree \(2g\) it retains the \(g\) free coefficients at indices \(1,\ldots,g\), so its rank on the perturbations of C910 v16 is \(g\).
The proof uses the resulting congruence at every time.
It infers no bound from the observation rank alone.

The inverse Vandermonde matrix at each fixed input separates the modes in consecutive samples, so decay on the left excludes every root of modulus at most one.
The first discrepancy forces \(|Z_{j_*}|\ge1/2\) in (2) and \(|Z_{j_*}|\ge1/2-w>0\) in (4).
The \(m\) independent geometric sequences in (8) belong to \(\ell^2\), with shift eigenvalues \(e^{-a}/\beta\).
Losing the initial coordinate gives a rank-one defect of \(T^*T\) from the identity.
The determinant makes the exceptional singular value \(e^{-\mu-ma}\), which gives the squared evaluation bound \(p\) in (9).
At \(a=0\) the part strictly before \(j_*\) therefore has squared norm at least \((p^{-1}-1)|Z_{j_*}|^2=|Z_{j_*}|^2/(e^{2\mu}-1)\).

The inequality \(V''\ge2\pi^2\) and \(V(0)=V'(0)=0\) give \(V(x)\ge\pi^2 x^2\).
Under (3) the segment from \(H_i\) to \(Y_i\) stays at least \(\eta\) from either endpoint, so its quadratic Taylor remainder is at most \(\pi^2\csc^2(\pi\eta)u^2\).
The number of possible corrections before \(j_*\) is \(\max(0,j_*-\ell)\le d-1\).
Thus the linear charge and the quadratic charge with \(N\ge d\) cover all of them.
This proves (3) also for nonnegative extended sums, with the specified zero correction at \(u=0\).

### Both ends of the selected intervals

With \(a=\mu/m\), the identity \(U_{i-1}=e^a T U_i\) puts the forward norm ratio between \(e^{-a}\) and \(e^{2\mu-a}\).
In particular a vanishing present coordinate can give the lower endpoint.
The polar unitary differs from \(T\) by \(1-e^{-2\mu}\) in norm.
The \(Q^m+1\) phase vectors and \(Q^m\) half-open cubes give a common \(q\le Q^m\) with \(\mu q\le1/Q\), since \(Q=\lfloor e^X\rfloor\).
Telescoping the powers of two contractions and using \(e^{aq}-1\le2/Q\) bounds the error by \((2+2+2\pi)/Q<12/Q\).
This controls all orders at once, regardless of angular separation.
Every multiplier \(1-\beta^{-q}\) is nonzero.
Independence of the past vectors for the individual modes gives the two limits of \(A_k(i)\) as \(i\to\pm\infty\) for each fixed input and order.
No uniform time of arrival at a level is required.

The first time \(t+1\) reaching \(7v/4\) leaves \(A_k(t)\) in \([(7v/4)e^{-3\mu},7v/4)\), strictly above \(5v/4\) for small \(\mu\).
The last time \(s_0<t\) below \(5v/4\) exists, and \(L=\lfloor(\log 2)/a\rfloor\ge1\) makes \(s=\max(s_0,t-L)<t\).
Thus every site from \(s+1\) through \(t\) is in the asserted inner band, even if the sequence had previously left and returned to that band.
For the discounted mass in the proof of (13), iteration of (11) gives
\[
 \frac{p}{v^2}\sum_{i=s+1}^t e^{-2a(t-i)}|f_i|^2
 =\frac{A_k(t)^2-e^{-2a(t-s)}A_k(s)^2}{v^2}
 \ge \frac{49}{16}e^{-6\mu}-
 \begin{cases}
  25/16 & (s=s_0),\\
  (49/64)e^{2a} & (s=t-L>s_0).
 \end{cases}
\]
The second case uses \(A_k(s)<7v/4\) before the first crossing and \(aL\ge\log 2-a\).
The bounds tend uniformly to \(3/2\) and \(147/64\), respectively, since \(a\le\mu\).
Both exceed one eventually.
Removing the discount cannot decrease the sum, and \(2\mu\le p=1-e^{-4\mu}\le4\mu\) for small \(\mu\) gives the mass in (13).

The extra \(q\lfloor\sqrt Q\rfloor\) sites to the left also precede the first crossing.
Reading the upper ratio bound backwards from \(s+1\) bounds their norms below by \((5v/4)e^{-3/\sqrt Q}\ge v\).
Consequently \(B\) contains all the backward translates in (14), including the extreme one, and
\[
 \#B=t-s+q\lfloor\sqrt Q\rfloor
 \le (m\log 2+Q^{-1/2})/\mu\le2m/\mu .
\]
The factor four separates levels at one order.
At a site of \(B_{k,v}\) every larger order has norm at most \(2\rho Q^{-1/8}<Q^{-1/4}\), below the lowest possible band.
This proves disjointness of the enlarged intervals.

### Uniform cancellation and the norm comparison

For the translated means in (16), the end losses are at most \(2D_0W/J\) before squaring and \(4D_0W/J\) after squaring.
Cauchy–Schwarz leaves weight \(1/D_0\) on the diagonal and total weight \(1-1/D_0\) off it.
The final slope after \(k-1\) differences has modulus \(|\lambda|W^{k-1}\prod(u'-u)\), including the empty product for \(k=1\).
The ceiling gives \(|\lambda|^{-1/k}\le W\le2|\lambda|^{-1/k}\).
Thus the lower bound is \(Q^{-3/(8k)}\), while the logarithmic upper bound in the proof of (15) tends uniformly to \(-\infty\) since \(k^2=o(\log Q)\).
In particular the geometric sum uses a slope below \(1/2\) in modulus and costs at most \(Q^{-1/(8k)}\) after division by \(J\).
Rounding \(J,D_0\) down retains at least half of each unrounded value uniformly.
It gives \(D_0W/J\le4Q^{-7/(64k)}\) and \(1/D_0\le2Q^{-1/(64k^2)}\).
The stated \(20Q^{-1/(64k^2)}\) absorbs both errors in (16) and bounds the terminal mean.
After the square roots the bound for the mean still tends to zero because \((\log Q)/(k^2 2^k)\to\infty\) uniformly over (12).

On \(I_+\) the leading factorial coefficient lies in the range of (15) in modulus.
The discarded binomial terms in (17) are \(O(v)\) uniformly since \(J^{k+1}\le Q\) and \(J\rho=o(1)\).
The integer discrepancy leaves the phase unchanged, and \(1/2-\pi/8>1/16\) leaves the required margin for the sine-square average.
Mass at least \(v^2/(8\mu)\) there forces at least \(1/(32\mu)\) starting sites.
Each translated site can occur at most once per shift, giving (19).

Otherwise \(I_-\) has at least that mass.
For \(x=(Q^{1/16}/v)^{1/k}\) we have \(Q^{3/(16k)}\le x\le Q^{5/(16k)}\).
Since \(k/x=o(1)\) uniformly, \((\lfloor x\rfloor/x)^k\ge1-k/x\) gives (20), and \(kh\le\sqrt Q\).
The polynomials \(M_h,D\) in \(R\) commute, so the factorization gives exactly the error operator \(h^k(M_h^k-\mathrm{Id})\) on the past of \(f\).
Its norm divided by \(h^k\) is bounded by \(e^{kh\rho}-1=O(Q^{-1/2})\).
Equation (9) then yields (21) strictly on \(I_-\).

For every \(i\in I\) the coordinate at \(t-i\) has weight at least \(e^{-aL}\ge1/2\), since \(0\le t-i\le L-1\).
Only the inner interval needs this comparison.
Applying it to the error at the single terminal time gives
\[
 \|g-h^kf\|_{\ell^2(I)}
 \le 2h^k\epsilon_h\|U_t(f)\|
 \le 4h^kv\epsilon_h/\sqrt p
 =o(h^kv/\sqrt\mu)
\]
by \(p\ge2\mu\).
There is no loss proportional to the square root of the length here.
The reverse triangle inequality on \(I_-\) and \(1/(2\sqrt8)>1/8\) give (22).
By integrality the distance of the long difference of \(Y\) to the integers equals \(|g_i|\) on \(I_-\).
The shifts through \(khq\) all land in \(B\), so the triangle inequality costs \(2^k\), and replacing \(Y\) by \(H\) costs at most \(w\sqrt{\#B}\) inside that factor.
In particular (23) gives
\[
 \sqrt\mu\,\|H\|_{\ell^2(B)}
 \ge Q^{1/16}/(8\sqrt{\log Q})-\sqrt2\,Q^{1/32}\longrightarrow\infty .
\]
This proves (19) in the second case too.
The interval length and the terminal norm comparison therefore require no positive lower growth rate.

### Summation, the large error case and the Salem limits

The level count is \(1+\lfloor(\log Q)/(8\log4)\rfloor\), and the number of orders is at least \((\log\log Q)/(4\log2)\) eventually.
Summing (19) and using \(\log Q\sim X\) gives (4) with absolute constants.
Failure of either error test under (3) implies \(w^2\ge1/(64m)\).
Since \(N\ge d\) and \(u\ge w\), the quadratic charge alone is then at least \(d/(64m)\).
The unit is nonzero and nontorsion of degree \(d\ge2\), with total logarithmic measure \(d\) times its absolute logarithmic height.
I accept Vou96, Corollary 2, at the recorded statement scope.
It gives \(d>\exp((2/\mu)^{1/3})/3\), sufficient uniformly because \(m,X\le\log(1/\mu)\) for \(X>1\) and \(\mu\le e^{-2X}\).
This use of the degree bound concerns the charged extension.
The displayed small-error estimate itself needs no such input.

For a v2 packet the localized left tail decays and Cauchy–Schwarz gives \(w\le\sqrt s\,\Delta\).
Admissibility in ST2 implies \(16s^{3/2}\Delta\le u_N<1/4\), hence \(\sqrt s\,\Delta<1/(64s)\).
For \(m=1\) the substitution \(X=\tfrac12\log(1/\mu)\) proves (5) uniformly in all packet data, including the number of neutral pairs.
For bounded \(m\) the second error test is eventually automatic under \(w\le1/8\) and \(X\) is comparable to \(\log(1/\mu)\).
For \(m=o(\log(1/\mu))\) we still have \(X\to\infty\), giving the two stated divergences with their respective hypotheses.

In the separate one-mode proof \(M\mu\to1\), and for \(l=1\) the Riemann sum and integration by parts give a combined error \(O(A\mu+1/A)\).
For \(l>1\) the new amplitude divided by \(A\mu\) tends to \(u'-u>0\) for each pair with \(D_0\) fixed.
Both induction hypotheses transfer before \(D_0\to\infty\).
The amplitude bounds at block starts imply \(A\mu^{l-1}\ge\mu^{-1/4}\) and \(A\mu^l\le\mu^{1/4}\), so cancellation holds uniformly over those starts, also after conjugation for \(b<0\).
Taking logarithms of the two endpoints gives \(\log(1/\mu)/(2\mu)+O(1)\) integer sites independently of \(b\).
Discarding fewer than \(M\) sites in each disjoint range leaves cost at least \(M/16\) per full block by the sine-square estimate.
Thus \(\liminf\mu E/\log(1/\mu)\ge L_0/32\) for every fixed \(L_0\), which proves divergence without making the induction uniform in \(l\).

### Fixed-input collision rate and the size of the certificate

I checked the v2 interfaces against the proof and the exact v2 finding of R1019.
Differences of fair bits have masses \(1/4,1/2,1/4\), giving the factor \(\cos^2(\pi y)\).
The first \(d\) companion characters form a basis, so monic division and Haar orthogonality select exactly the words vanishing at \(\beta\).
Independent consecutive returns make \(-\log p_n\) subadditive and \(2^{-n}\le p_n\le1\) makes it finite and nonnegative.
Thus DGB16, Lemma 2.2, gives the full limit \(h_2=\log R\) with natural logarithms.
The sparse-sign comparison in MP1 retains \(\lceil n/q\rceil\) positions for its fixed spacing with \(r^q<1/2\), so the first differing sign dominates its tail.

In MP2 the ceiling in \(L=\lceil32s/\delta\rceil+1\) gives an absolute bound on the averaged geometric sum strictly below \(1/(16s)\) for each nonconstant frequency.
Products include the squares, and ratios exclude only the diagonal.
At \(t=\|z\|>0\) the second moment is at least \(7t^2/16\), whereas failure of the negative projection would bound it by \(t^2/8\).
The convex endpoint values \(s,K^2-s\) with \(K=16s^{3/2}\) suffice, including the separate zero state.
The time may depend on both the state and the block.

For \(M\) placements the emitting prefix costs \(K\Delta\) and the other cores contribute at most \(2hr^{\lfloor(N-\ell)/2\rfloor}/(1-r^N)\) from the two tails.
Thus \(u_N\) covers the entire perturbation.
The linear cost is at most \(Mu_N\sum_i|V'(H_i)|\), and \(n<2NM\) makes the quadratic remainder at most \(2\pi^2\csc^2(\pi\eta)MNu_N^2\).
The forcing gaps exceed \(\ell\) between copies, and the observations through \(n-d-1=\tau_{M-1}+\ell-1\) include the last support.
Thus at least \(b_N^{M-1}/(MN)\) distinct words remain at one length.
The homogeneous boxes preserve the forcing, have coordinate diameter below one and cost at most \(1/4\) extra action.
Their disjoint volumes are \(|\det V_P|(2\rho_{\rm box})^d\beta^{-(n-1)}n^{-d}\) each, with \(\rho_{\rm box}=\eta/(16d)\).
This accounts for the positive fixed prefactor and all losses \(\log b_N+(d+1)\log(MN)+d\log2\) in ST2.
For positive \(\Theta_N\) the numerator is eventually positive and \((M-1)N+\ell+d\le n<2NM\).
Taking \(M\to\infty\) at fixed polynomial, packet and spacing now gives ST3 with denominator \(2N\).
No seed construction or ST4 sequence is a premise.

The positive part in (26) has its maximum after division by \(2x\) at \(x=e^{1+A}/B_0\).
Since \(b_N\le N\), (3) gives (24), and \(C_N\ge E\) with (5) gives (25) even after optimizing the packet and spacing at each input.
Failed positivity tests and empty choices contribute zero by convention.
The charge \(rE/2\) for fixed \(r>0\) still dominates the stated \(\log B_0\) and every fixed \(c_0/\mu\) asymptotically.
In C345 v677 the choice \(Q=\lceil\Delta^{-2}\rceil\) gives \(Qu^2=O(1)\) at fixed input, and \(u/\rho\) decays as a positive power, covering the logarithmic core.
The resulting error allowance can be taken nonnegative, and \(k\) independent copies give the exponent \(2k\) and charge \(k(E+C)\).

On bounded \(X\), convexity gives \(e^{2\mu}-1\le(e^2-1)\mu\) for \(0<\mu<1\).
Together with the charged extension for large \(X\) this yields (27).
Applying (26) at the common lower charge from (27) gives
\[
 \tau c_3(1+X\log(1+X))\le c_0+c_4-\mu\log(2e)
\]
under the proposed gain and choice bounds.
Thus \(X\) is bounded and the claimed necessary growth of \(m+1\) follows.
For the strict-record comparison, the coefficient bounds at measure at most two give attainment at every degree bound.
Below \(\log 2\) the content and absolute leading coefficient must be one.
Removing a zero root or selecting a proper factor of positive logarithmic measure would contradict strict decrease.
The product of the root moduli forces the absolute value of the constant coefficient to be one, and Smy71 applies below its strict threshold to the monic irreducible minimum.
In a hyperbolic reciprocal record inversion pairs interior and exterior roots, so \(m=d/2\) and the degree bound forces \(X\to0\).

These conclusions exclude a certificate as large as \(e^{-c_0/\mu}\) from the stated Salem calculation eventually along any such shrinking sequence.
They leave open the actual deficit, other orbits, the existence of the sequence and both alternatives of the unrestricted Lehmer problem.

### Source check

I found the mathematical source uses and attributions supported at the scopes below.
I reused the identified edition and passage inspections for the Mahler convention, degree inequality, subadditive limit, reciprocity threshold, quartic antecedent, singular-value method and simultaneous approximation.
I did not re-audit those original proofs or perform proof-assistant verification.
I checked [Tao08b, Lemma 1, (3) and its proof](https://terrytao.wordpress.com/2008/06/14/the-van-der-corputs-trick-and-equidistribution-on-nilmanifolds/) directly in the article of 14 June 2008.
It supplies the consecutive-shift method, while v4 proves the variable-stride bounds and their uniform constants.
The local file `mathematics/literature/pdf/Tao08b/lecture-8.html` identifies itself as the 30 January 2008 lecture on the mean ergodic theorem.
I excluded it as evidence for the June article.
The citation in v4 and the bibliography identify the correct article.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0798_v4.md#origin) | The comparison with the fixed-input criterion and the change of proof after v3. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0798_v4.md#statement) | The full domain, forcing, error and margin conditions, costs, (1)–(4) and the large-error extension. |
| [Finding](#finding) | [Salem consequences](../../claims/Yin_C_G0798_v4.md#salem) | Every quantifier in (5), ST2 admissibility, bounded and growing mode counts and their limits. |
| [Finding](#finding) | [First forcing](../../claims/Yin_C_G0798_v4.md#proof) | Full row, integral congruence, bilateral modes, weighted evaluation, (6)–(9) and the charges in (2)–(3). |
| [Finding](#finding) | [Time intervals](../../claims/Yin_C_G0798_v4.md#intervals) | The common shift, two time limits, first crossing, last lower exit, cutoff, both mass estimates, enlargement and disjointness in (10)–(14). |
| [Finding](#finding) | [Large differences](../../claims/Yin_C_G0798_v4.md#oscillation) | All orders including one, rounding, slopes, uniform differencing, phase errors and multiplicity in (15)–(19). |
| [Finding](#finding) | [Small differences](../../claims/Yin_C_G0798_v4.md#small) | Stride rounding, factorization, half-integer test, terminal norm comparison and translated indices in (20)–(23). |
| [Finding](#finding) | [Total charge](../../claims/Yin_C_G0798_v4.md#summation) | Counting, absolute constants, the degree comparison and the Salem wave estimate. |
| [Finding](#finding) | [Second Salem proof](../../claims/Yin_C_G0798_v4.md#direct) | Fixed-order induction, block endpoints, sign, uniformity, discarded sites and order of limits. |
| [Finding](#finding) | [Placement](../../claims/Yin_C_G0798_v4.md#placement) | Original law, ST2–ST3, (24)–(26), optimization, empty choices, general weights and fixed convolutions. |
| [Finding](#finding) | [Number of expanding roots](../../claims/Yin_C_G0798_v4.md#many-modes) | All positive measures below one in (27) and necessity conditional on the specified gain and choice bounds. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0798_v4.md#limits) | Method attribution, hyperbolic and periodic comparisons, shrinking records and the precise limits of the certificate. |
| [Finding](#finding) | [R2009](Yin_R_G2009_v1.md#finding) | The v3 objection in the 16 December erratum and its affected estimates, consulted after the initial findings. |
| [Finding](#finding) | [Previous intervals](../../claims/Yin_C_G0798_v3.md#intervals) | The unsupported growth and duration assertions in (11)–(14) for comparison only. |
| [Finding](#finding) | [Previous norm bound](../../claims/Yin_C_G0798_v3.md#small) | The failed weight comparison in (22) and its use in (23). |
| [Finding](#finding) | [Previous consequence](../../claims/Yin_C_G0798_v3.md#many-modes) | Dependence of the old general root-count inference on the defective estimate. |
| [Finding](#finding) | [V2 statement](../../claims/Yin_C_G0798_v2.md#statement) | Salem roots, digit law, radius, state and block quantifiers, frequency set and steering constants. |
| [Finding](#finding) | [V2 packet](../../claims/Yin_C_G0798_v2.md#multiple-neutral-packet-definition) | Localized part, wave, tails, forcing, margin, action and exact ST2–ST4 hypotheses and conclusions. |
| [Finding](#finding) | [V2 proof scope](../../claims/Yin_C_G0798_v2.md#complete-argument) | Argument supporting the used interfaces, with MP3 and MP6 read only to distinguish the existence and sequence claims. |
| [Finding](#finding) | [V2 selected argument](../../claims/Yin_C_G0798_v2.md#multiple-neutral-packet-argument) | The complete dependence of ST2 and ST3 on MP1, MP2, MP4 and MP5. |
| [Finding](#finding) | [MP1](../../claims/Yin_C_G0798_v2.md#mp1-the-exact-torus-formula-and-original-radius) | Companion characters, probability normalization, bilateral recurrence and existence of the rate. |
| [Finding](#finding) | [MP2](../../claims/Yin_C_G0798_v2.md#mp2-a-simultaneous-steering-lemma-with-its-full-cost) | All product and ratio frequencies, moment bounds, ceiling and state-dependent timing. |
| [Finding](#finding) | [MP4](../../claims/Yin_C_G0798_v2.md#mp4-many-genuine-placements-with-bounded-combined-neutral-waves) | Every emitting prefix, two geometric tails, time range, Taylor costs, distinct words and count at a common length. |
| [Finding](#finding) | [MP5](../../claims/Yin_C_G0798_v2.md#mp5-the-full-d-dimensional-box-and-logarithmic-comparison) | Canonical perturbations, disjoint volume, logarithmic losses and division at positive numerator. |
| [Finding](#finding) | [V2 adoption](../../claims/Yin_C_G0798_v2.md#decision-whole-reviewed-2026-10-26) | Exact version and selection of the v2 proof and its independent review. |
| [Finding](#finding) | [R1019](Yin_R_G1019_v1.md#whole-v2-multiple-neutral-packet-finding) | V2 steering, packet, torus law and fixed-input amplification at the inspected quantifiers. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of arXiv v1, total natural logarithm with multiplicities and unit-circle roots. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2, strict bound for degree times height at the stated hypotheses, used for large errors and records. |
| [Finding](#finding) | [Voutier edition](../literature/Vou96/readme.md#edition) | Author version v1, pp. 1 and 4 for the convention and corollary. |
| [Finding](#finding) | [DGB16](../literature/DGB16/Yin_U001.md#retained-dependencies-and-unchecked-scope) | Published Lemma 2.2 applied to the finite nonnegative subadditive negative log probabilities. |
| [Finding](#finding) | [CFMZ26](../literature/CFMZ26/Yin_U002.md#cfmz26-u002) | Unpaginated arXiv v1, Definition 3.2 and Proposition 3.4 as antecedents only. |
| [Finding](#finding) | [Quartic definition](../literature/CFMZ26/Yin_U002.md#positive-torus-and-localized-packet) | Single-wave convention, margin, decay and localized action. |
| [Finding](#finding) | [Quartic comparison](../literature/CFMZ26/Yin_U002.md#positive-torus-formula-and-amplification) | Placement charge and four-dimensional count as background only. |
| [Finding](#finding) | [BV20](../literature/BV20/Yin_U001.md#reusable-theorem-and-checked-proof-structure) | ArXiv v4, pp. 15–16, cyclic form and loss in one direction as attribution. |
| [Finding](#finding) | [C345 v570](../../claims/Yin_C_G0345_v570.md#matrix) | Comparison with the contracting realization and single exceptional singular value. |
| [Finding](#finding) | [R562 v707](Yin_R_G0562_v707.md#finding) | Earlier coverage of that singular-value calculation only. |
| [Finding](#finding) | [C933 v62](../../claims/Yin_C_G0933_v62.md#application) | Comparison with the normalized input vector and defect determinant. |
| [Finding](#finding) | [R2003](Yin_R_G2003_v1.md#finding) | Coverage of that normalization and BV20 attribution, independent of the zero-root issue. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#observations) | Perturbation basis and rational rank convention for the original coefficient row. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Prior coverage of the observation space and rank convention. |
| [Finding](#finding) | [EPF26](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | PDF p. 8, simultaneous approximation denominator and error as method attribution. |
| [Finding](#finding) | [C927 v4](../../claims/Yin_C_G0927_v4.md#differences) | Shifted averaging and stride comparison only. |
| [Finding](#finding) | [R1519](Yin_R_G1519_v1.md#finding) | Earlier review of the translation error, diagonal weights and Tao attribution. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Source identifications including Tao08b, Lemma 1, (3) and proof at the June article linked above. |
| [Finding](#finding) | [C345 v677](../../claims/Yin_C_G0345_v677.md#statement) | Fixed convolution power and packet conditions of the example. |
| [Finding](#finding) | [Spacing](../../claims/Yin_C_G0345_v677.md#spacing) | Integer spacing at inverse squared amplitude, margin, tail and per-copy error allowance. |
| [Finding](#finding) | [Integration](../../claims/Yin_C_G0345_v677.md#collision) | The charge \(k(E+C)\), common length, number of choices and fixed-packet limit. |
| [Finding](#finding) | [R562 v814](Yin_R_G0562_v814.md#finding) | Prior verification of the charged comparison, excluding the separate construction of frequencies here. |
| [Finding](#finding) | [C345 v581](../../claims/Yin_C_G0345_v581.md#integral) | Exact Haar integrand with exponent \(2k\) and entropy limit for fixed convolution power. |
| [Finding](#finding) | [R562 v718](Yin_R_G0562_v718.md#finding) | Earlier verification of that law and limit. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Only (9), attainment, strict decrease, irreducibility, units and reciprocity of small records. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict threshold for a nonzero algebraic integer different from one. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Scope of the pp. 169–175 check and the inapplicable constant endpoint. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Previous coverage of the reduction to reciprocal strict records. |
| [Finding](#finding) | [C345 v620](../../claims/Yin_C_G0345_v620.md#statement) | Scope comparison only. Hyperbolic denominator and integral Laurent quotient. |
| [Finding](#finding) | [C345 v638](../../claims/Yin_C_G0345_v638.md#statement) | Scope comparison only. Absence of unit-circle roots for the unrestricted-width comparison. |
| [Finding](#finding) | [C345 v663](../../claims/Yin_C_G0345_v663.md#statement) | Scope comparison only. Hyperbolicity in the angular comparison. |
| [Finding](#finding) | [C345 v579](../../claims/Yin_C_G0345_v579.md#statement) | Scope comparison only. Fixed-input maximum over individual characters. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected active scope for the review. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and completion boundary only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted positive total measure alternatives for comparison only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | The 15 December 2026 requirement concerning arithmetic observations, as context. |
