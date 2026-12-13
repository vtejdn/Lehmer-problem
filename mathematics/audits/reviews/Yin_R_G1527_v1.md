---
author: Yin
---

# Independent review of the first absolute logarithmic moment estimate in C147 v211

<a id="finding"></a>
## Whole-proof finding

At 2026-12-12T21:13 UTC I completed this independent mathematical review for Yin, the human record author.
I am the reviewing Codex agent and took no part in developing or repairing the argument.
I received the path, digest and scope without proposer discussion or prior conclusions.
I reconstructed the proof and checked the required dependency arguments before comparing project findings.
I then isolated the edits to v211 in the project file history without reading proposer dialogue or development summaries.
I recovered the exact requested input and read it in full, checking each difference against the argument.
This was a mathematical review without proof-assistant verification.

**I support adoption of (1) at the full stated scope of [v211](../../claims/Yin_C_G0147_v211.md#statement).**
I found no mathematical gap or unresolved necessary input.
The proof gives \(c=1/4\) for sufficiently small absolute \(\mu_0>0\), without an explicit numerical threshold.
This finding makes no Claim decision and gives no completion verdict for [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

### Exact revisions and wording

The assigned 26,681 bytes, lines 1–480, have verified SHA-256 `E7427B929F8477937F8D118C8406878D83737B5AC859BF939A9FEF618DD087FA`.
The working file initially hashed to `E964A2FB120DFA01CA048420AD2AC96B6113F9468F1D67611757DA74E5B0DA41` and changed during inspection.
I read the entire 27,339-byte version `81D2BE5C3966C0AB361F09B0D31AD36F56AC64CA21CCF00E5124A5A1C67AD31A` as well.
Reversing only the three intervening file edits in memory reproduced the assigned digest exactly.
Both texts have the same nine anchors and the same mathematical conclusion.
The bindings cover the assigned proof and also apply to this checked working variant.

Three points in the assigned text merit clarification.

* At line 35 a single sign acts on the quotient, since \(C(0),D(0)\in\{1,-1\}\).
  With \(\epsilon=C(0)\) and \(\eta=D(0)\), write \((\epsilon/\eta)PC/(QD)=(\epsilon PC)/(\eta QD)\).
  The representation on the right normalizes both constants even when both were negative.
* At line 30 the recoverable part is the dilation \(d^{-1}\Delta_d u\) in (14), comprising **all** indices divisible by \(d\), up to the stated pairing error.
  Isolating just the \(k=d\) summand would be incorrect.
  Lines 311–314 use the full sum.
  The representatives \(0\le x<h\) in lines 251 and 276 are integers, forced by the coefficient indices and the group domain.
  In (14) the sequences are circle Fourier coefficients indexed by integers, with both constant coefficients zero.
* The working variant clarifies these points, names the test polynomial and displays the interpolation step, distinguishes the density constant, and spells out the covering, progression, floor and final centering estimates.
  The operator brackets in (13) and coprimality notation in the two character sums have the same meaning in both texts.
  I checked the shorter original inferences below without assuming the clarifications as new hypotheses.

The [v210 prefix](../../claims/Yin_C_G0147_v210.md#statement) inspected has SHA-256 `07D4C327671DE10FC8137511AC165EC79112A23B3B3B134FB2C2AA821B246402` for its 20,324 bytes through the end of the proof.
I verified that the [selected decision](../../claims/Yin_C_G0147_v210.md#decision-smooth-interior) was appended to that unchanged body.
After my derivation I compared [R1526](Yin_R_G1526_v1.md#finding).
Reversing the single wording change at line 182 in memory gave the earlier v210 SHA-256 `C3572A986B0B40744D9156FFD0F10308999071E3BC726EA1C36733D032FB5CE0`.
Both readings give the identical coefficient formula in (2).

### Normalization and the prefix input

The [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) agrees with Deninger, arXiv:0905.0604v1, p. 1, for Haar probability and the total logarithmic integral.
For a linear factor \(z-a\), factoring out the larger modulus leaves a logarithm with mean zero by the disk series.
For \(|a|=1\) the same mean follows by radial \(L^2\) convergence, and the logarithmic singularity is integrable.
Thus the root formula counts multiplicities and gives \(m(P),m(Q)\ge0\).
Common zeros cause no issue for the almost everywhere difference of logarithms.
Multiplication by either cyclotomic product preserves the corresponding measure and cannot cancel a nontorsion zero or pole.
In [v198](../../claims/Yin_C_G0147_v198.md#gap), integral inversion and the coefficient \(-a_n\) at degree \(n\) of each successive factor give existence and uniqueness recursively, also for negative exponents.
A finite product would give the same rational function by equality of germs and have only torsion divisor in \(\mathbb C^\times\).
Hence there are at least \(t\) nonzero indices, \(N\ge t\), \(\mu=e^{-L}\), and under (2) we have \(1\le H\le L\).
No cancellation of common positive-measure factors is used to redefine \(L\).

I checked the following derivation of all three v210 estimates, using v210 notation until the transfer to v211.

* In [the analytic construction](../../claims/Yin_C_G0147_v210.md#analytic) the single-factor calculation in [C917 v5](../../claims/Yin_C_G0917_v5.md#coefficient) gives boundary ratio \(|\lambda|\) and a denominator zero outside the closed disk for \(|\lambda|>1\).
  The factorization works for each polynomial separately, including a constant, without the equal-degree hypothesis of the matching theorem.
  Parseval with constant term one gives (4), and bounding two powers of the difference by its uniform bound gives the fourth-norm estimate.
  The disk logarithms of the retained factors have square-summable coefficients even at unit modulus, as in [v130](../../claims/Yin_C_G0147_v130.md#coordinates).
  Thus \(g_n=2\widehat w(n)\), with \(w=-G+m(P)-m(Q)\), and \(w\) has mean zero and norm at most \(H\).
  The difference of the two Herglotz integrals has the same real part as \(g\) and vanishes at zero.
  Their arguments give the factor \(1/2=\cos(\pi/3)\) on taking the \(2/3\) power, and the mean value identity gives (5), also if a part vanishes.
  Multiplying the derivative of \(-\log F\) by \(D\) gives \(B_P B_Q'-B_Q B_P'+Dg'\) near zero, fixing both signs.
  The disk primitive uses this analytic expression.
  For (7) the products have nonnegative spectra, so cutting each through \(2m\) before multiplication preserves every required term.
  The [v198 kernel calculation](../../claims/Yin_C_G0147_v198.md#block) bounds the second-difference sum by \(O(1/m)\) also for the positive-part symbol with its derivative jump.
  The bound \(\min(m,1/(m\|x\|_{\mathbb T}^2))\) up to constants integrates uniformly.
  This controls the cut \(B_T,D,zB_T'/m\) in supremum norm and the cut \(zg'/m\) in \(L^1\) by applying the positive-part symbol to \(2w\).
The multiplier \(\phi(s)/s\) is regular on the enlarged support away from zero and converts \(n/m\) to the desired cutoff.
  This proves (7) and the uniform individual bound by taking \(m=n\).
  No fixed-rank limiting estimate from v198 is used.

* For [the two primitive errors](../../claims/Yin_C_G0147_v210.md#hardy) I checked [Pau, arXiv:1312.0727v1, (1.1) and Theorem 1.3](https://arxiv.org/pdf/1312.0727#page=1) and [§5.1, pp. 12–13](https://arxiv.org/pdf/1312.0727#page=12).
  In dimension one the radial derivative and \(dt/t\) produce \(zW'(tz)\,dt\).
  I accept the upper estimate with \(W(0)=0\), \(1/s=1/q-1/p\), from the area and maximal function calculation there.
  For \((p,s,q)=(2,2/3,1/2)\) use \(D-1,g\) and the two pairs with bounded first factor and second factor \(B_T-1\).
  Their costs are \(O(\sqrt\mu H)\) and twice \(O(\sqrt\mu)\), respectively, with square-root subadditivity sufficient.
  For (10), differentiation loses one order and integration restores it, so \(V-E\) agrees through \(N\) with the primitive of \((D-1)E'\).
  Each individual analytic logarithm has bounded \(H^4\) norm by the integrable fourth power of \(1+|\log\|x\|_{\mathbb T}|\) and integer dilation.
  Thus \(\|E\|_{H^4}\ll tA\) and \((4,4,2)\) gives the claimed \(\ell^2\) error by Parseval.
  Both applications have \(0<q<p\) and zero symbol constant.

* In [the prefix bound](../../claims/Yin_C_G0147_v210.md#prefix), convolution of the divisor weights gives \(d^{-1}\sum_{a\mid d}\mu_{\rm M}(a)={\bf1}_{d=1}\).
  Distinct indices \(n/d\) and \(\|Ja\|_2\le2tA\) bound the inverse tail beyond \(t^4\) by \(2A/t\).
  The other weights sum to \(O(L)\), so \(L\mu^{1/4}t\le Le^{-7L/32}\) permits absorption and yields \(A\ll HL\), making (10) \(o(1)\).
  The [v209 harmonic split](../../claims/Yin_C_G0147_v209.md#sizes) for \(s\) occupied entries now costs \(O(A\sqrt s L)+O(sA/t^2)\).
  This gives (11) and the stated second norm with a factor \(\sqrt2\) for the two signs.
  I checked and accept [Peláez, Rättyä and Wu, §2, (2.4) and Theorem A](https://link.springer.com/article/10.1007/s12220-022-00888-1) for the coefficient multiplier with \(\Phi(s)=\chi(s-2)\) supported in \([1,3]\), \(p=1/2\) and \(mp=3/2>1\).
  On \(z^{2N}v\) the sampled symbol is exactly \(\chi(n/N)\) at index \(n+2N\).
  The shift preserves the Hardy norm by monotonicity of radial means and the limit at radius one.
  The exceptional set therefore has measure \(O(\mu^{1/4}H^{1/2})\).
  Its contribution is \(O(tA\mu^{1/8}H^{1/4})=o(1)\) since \(1/32-1/8=-3/32\).
  Off it the real part from \(g\) is \(S_Nw\) by even real symmetry and zero mean, the cut \(V-g\) costs at most one, and (10) handles the rest.
  This gives the full first norm, including the transition frequencies, and \(2\Re\) gives exactly the asserted coefficients with zero mean.

* In [the occupancy argument](../../claims/Yin_C_G0147_v210.md#occupancy) earlier indices give \(O(A\sqrt{s}L)\) in (12), and a new index above \(m/2\) contributes only its first harmonic through \(m\).
  The estimate holds on the entire lower half-line, including all nonpositive indices.
  I checked the damping construction against Jaming, Kellay and Saba, arXiv:2303.10919v2, Notation 2.7 and Lemmas 2.8–2.11, pp. 11–13.
  The phase in their Lemma 2.11(1) lacks the factor two of Notation 2.7.
  The local argument uses \(e(nx)\) consistently and proves its own reversed spectral assertion.
  The function built from the mean and doubled negative coefficients has real part \(|P_j|\) and squared norm at most \(2/b^{(j)}\).
  Poisson smoothing preserves nonnegative real parts, and the exponential with negative sign is 1-Lipschitz there.
  This justifies the nonpositive spectrum after passage to the \(L^2\) limit.
  Telescoping the real exponentials bounds \(|\Psi|\) by \((1-e^{-1})^{-1}\).
  Each undamped pairing loses \(O(L^4/\sqrt{D_0})=O(L^{-2})\).
  At most \(2b^{(j)}\) new entries precede or equal the endpoint, so the damping error is \(O(A/\sqrt{D_0}+L^4/D_0)=o(1)\), zero for the last block.
  Higher frequencies cannot enter.
  Thus \(r\ll H\), and the unfinished block gives \(1+t_m\le(1+s)(1+2D_0^{r+1})\) even if \(r=0\).
  Six floor halvings give \(t_{N/64}\) exactly.

* In [the witness estimate](../../claims/Yin_C_G0147_v210.md#witnesses) and [the sieve](../../claims/Yin_C_G0147_v210.md#sieve), [Ked07, Theorem 4](../literature/Ked07/Yin_U001.md#siegel-walfisz) at modulus one, \(A=3,\epsilon=1\), gives the [v134 prime sum](../../claims/Yin_C_G0147_v134.md#divisibility) by partial summation, since \(\int_2^\infty dx/(x\log^3 x)<\infty\).
  This yields \(\prod_{p\le Z}(1+1/p)\ll\log(2Z)\).
  For \(0<|n|\le N/2\), every divisor index \(n/d\) still has cutoff one.
  Möbius cancellation removes exactly the harmonics with a small prime divisor, including repeated prime factors.
  With \(Z=t^4\) the \(\ell^2\) tail costs \(O(tA/t^2)\) on both signs and the second cutoff is bounded on \(L^1\).
  The resulting polynomial has at most \(2t\) nonzero coefficients bounded by \(A\) and exact coefficients through \(N/4\).
  In this adaptation of the [v209 test](../../claims/Yin_C_G0147_v209.md#witnesses), projecting the polynomial onto multiples of \(b\) contracts \(L^1\) by averaging the translations by \(j/b\).
  The random subset gives precisely \(v^{|C(n)|}\) when \(C(n)\subseteq I\).
  Truncation costs at most \(2tA(2t)^{-10}\) and preserves the derivative.
  The cosine substitution contributes \(1/4\) at the second derivative and \(\sum_{j\le D_1}j^2=O(L^3)\), giving \(O(HL^4)\) for every signed sum.
  The fourth sign moment is at most three times the squared second moment, giving \(1/\sqrt3\) by interpolation.
  The vector triangle inequality and one unchanged nonzero integer coefficient per witness yield \(r\ll H^2L^8\).
  In the [v209 covering argument](../../claims/Yin_C_G0147_v209.md#sieve) adapted here, \(n/d_i\) fails exactly the chosen full prime power and is inside the witness interval.
  All primes of the maximal pairwise coprime family together number \(O(H^2L^9)\) and cover every contributing \(1<d\le t^3\).
  Each costs at most \((1+3\log t)/Z\) before the factor \(A\).
  Larger divisors cost at most \(A/t^2\), giving total \(O(HL/t^2+H^3L^{11}/Z)\).
  For \(H\le L\) the second term is \(O(L^{-86})\) or \(O(L^{14}e^{-100X})\), sufficient with the exponentially small first term for both errors in v210 (3).
  This includes zero by the mean and negative indices by symmetry.

Returning to v211, the choices satisfy \(100\log L<X<100X<10000X^2=o(L)\) eventually.
Dilations preserve the real even symmetry and zero mean of \(f\).
Thus v211 (3) follows with \(C_0\) fixed sufficiently large since \(\log y=100\log L\), \(\log Y=100X\) and \(HL\le L^2\).
Also \(s+1\ge(1+t)e^{-O(H\log L)}\) grows exponentially, so replacing \(1+s\) by \(s\) costs at most a factor two eventually.
This gives both logarithmic estimates for \(s\) without an upper bound on \(N\).

### Energy, finite Fourier transfer and local regularity

The [v208 energy argument](../../claims/Yin_C_G0147_v208.md#energy) uses \(|u_n|\ge1-L^{-70}\ge7/8\) on \(S_0\) and the two global norms.
Writing \(P_0\) for the phase sum, the conjugated pairing sums \(|u_n|\), and taking absolute values after the fourth-moment expansion gives \(\|P_0\|_4^4\le E(S_0)\).
The interpolation also uses the global first norm supplied by (3), giving \(\|U\|_{4/3}\le\|U\|_1^{1/2}\|U\|_2^{1/2}\).
More precisely \(E(S_0)\ge(7/8)^4s^3/(M^2D_0^2)\), so \(K=4M^2D_0^2+2\) suffices.
Discarding sums of multiplicity below \(s/(2K)\) loses at most \(s^3/(2K)\).
There are at most \(2Ks\) retained sums and graph density at least \(\gamma=1/(2K)\).
A bad pair has fewer than \(\gamma^2s/100\) common neighbors.
The neighborhood of a uniformly random right vertex has expected squared size at least \(\gamma^2s^2\) and expected bad ordered pair count at most \(\gamma^2s^2/100\).
Subtracting 50 times that count gives a neighborhood of size \(b\ge\gamma s/\sqrt2\) with at most \(b^2/50\) bad pairs.
Removing vertices with more than \(b/4\) bad partners costs at most \(4b/50\) vertices.
Any two survivors have at least \(b/2\) joint good partners in the original neighborhood, hence at least \((b/2)(\gamma^2s/100)^2\) walks of length four.
The alternating sum of edge sums gives the endpoint difference, and fixing one endpoint pair per difference recovers the walk uniquely from its four sums.
Thus \(|A-A|\ll K^9s\) and \(|A|\gg s/K\).
For a minimizing nonempty \(X_0\subseteq-A\) the growth ratio \(q\) is at most \(|A-A|/|A|\ll K^{10}\).
An overlap of \(a\) points in a new translate already covers at least \(qa\) points after adding \(A\), including the empty case.
Summation gives \(|A+A|\le|X_0+A+A|\le q^2|X_0|\).
This checks \(K_1=\max(2,q^2)\), including the power 20.
The method matches Tao, arXiv:math/0601431v3, Lemma 5.1 and the proof of Theorem 5.2, pp. 13–16, and [Petridis, arXiv:1101.3507v3, Proposition 2.1](https://arxiv.org/pdf/1101.3507#page=5) in additive notation.
Since \(D_0\ll1+M L^2\sqrt{t/s}\), we have \(\log K\ll H\log L\) and (4).

The [sampling argument](../../claims/Yin_C_G0147_v208.md#transfer) applies directly to the fixed polynomial \(U\).
The prime may depend on that polynomial and \(N\).
Its size prevents aliasing and preserves all distinct pair sums, and the negative Fourier sign gives \(p_0^{-1}U(-j/p_0)\).
The Riemann sums converge to \(\|U\|_1\le M/2\), leaving the required slack for the finite algebra norm.
No control of coefficients beyond the interior interval other than the norm bounds enters here.
In particular the [global invariant set argument](../../claims/Yin_C_G0147_v208.md#regularity) is only a comparison.

I checked [Sanders, arXiv:1610.07092v5](../literature/San20/readme.md#arxiv-v5), pp. 1, 5–7, 10–12, 15, 22 and 27, against the [normalization](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) and [local estimates](../literature/San20/Yin_U001.md#local-regularity).
I accept Propositions 8.1 and 7.1 and Lemmas 2.4, 3.5, 3.7, 3.8 and 4.2 at the following scope.

* Nonempty \(A\) has Haar doubling ratio at most \(K_1\).
  Proposition 8.1 supplies (5) for every probability on the first scale.
  The strict angular inequality for the single character gives exactly the centered interval since \(N/(p_0B^2)<1/4\).
  Its quarter-scale difference lies in the half scale.
  At radius \(r>0\) the quarter interval has \(2\lceil r/4\rceil-1\ge\max(1,r/4)\) elements, so consecutive translates cover the full interval with boundedly many shifts even for tiny radii.
  At scale one the same count gives \(O(B^2)\) translates for \([1,N/64]\) since \(N/B^2\to\infty\).
  Lemma 2.4 compares ordinary, difference and quarter-scale covers in this order and multiplies the difference covers for intersections.
  Taking the supremum of base-two log difference covers bounds the additional dimension by \(O(1)\).
  The intersection is a Bohr system contained in the original one at every scale, so shrinking preserves the density conclusion.
* With \(p_*=\lceil500X\rceil\ge1\), \(\kappa=\delta=1/(128M)\) and \(d_0\ge1\) as in the candidate, Proposition 7.1 controls every translate of \(\nu\).
  The first error is at most \(\delta M=1/128\).
  Lemma 4.2 at \(2\kappa\le1\) controls all shifts in \(W\) by \(2\kappa M=1/64\), without a support requirement on \(\rho\).
  Their sum \(3/128\) is below \(1/32\).
  The cost for passing to \(W\) by Lemma 3.8(i) is at most
  \((d_0+O(p_*M^2\log^2(2M)))\log(4/\kappa)\).
  Substitution into the logarithmic ratio bound of Proposition 7.1 gives \(O(Md_0\log(2Md_0)+p_*M^3\log^3(2p_*M^2))\).
Adding the preceding costs gives (7), since \(l\ll M\), \(d_0\ll M^3(\log L)^4\), and \(\log(2p_*M^2),\log(2Md_0)\ll\log L\).
  The three terms are respectively \(O(\sqrt L),O(L/(\log L)^3),O(L/(\log L)^3)\).
  Ordinary translates cover at most their number times \(|W|\), giving (8) with symmetric lifts smaller than \(N/B^2\).
  No near-integrality iteration or lower bound for individual \(\nu\)-masses is used.

I also checked the specific internal source issues on pp. 18, 22–37 and compared [R1516](Yin_R_G1516_v1.md#source-checks-and-limits) and [R1517](Yin_R_G1517_v1.md#finding) after my initial checks.
For Proposition 7.1 the nested annihilator increments have total relative mass at most one, so there are \(O(1/\delta)\) increments and the squared fractions sum to at most one.
The pre-dilation dimension in (7.6) times \(O(\log(2/\delta))\) per step fits the claimed cost when \(\kappa=\delta\).
For Proposition 8.1 the growth ratios in Proposition 8.9 need not attain their upper bounds.
The choice using \(K^{2r_{i+1}}\) in the numerator logarithm of \(m_i\), as detailed in R1516, still bounds (8.5).
It costs \(O(s^2r_{i+1}^3\log^3(2K))\) per step in (8.4) in Sanders's notation, with geometric sum of the same order at the final scale.
The recurrence \(\log(2L_{i+1})\le\log 2+\sqrt{\log(2L_i)}\) bounds the final two logarithms absolutely for \(r\asymp\log(2\log(2K))\), giving the required \(m\asymp sr\log(2K)\).
The larger growth exponent \(6(m^2+1)r\) on \(K\) still contributes \(O(m^3/s)\) in the logarithm.

On pp. 34–35 the printed \((l+1)X\) threshold does not imply the complement bound.
Using \(m_G(lX)\) as the normalizing measure works both for Lemma 5.4 with \((l-1)X,X\) and for the Parseval tail with factor \((1-\epsilon)^{2k-2}\).
The width \(\sqrt{3\epsilon}/2<1/(512d)\) suffices directly, and averaging over \(J+1\) scales handles \(J=0\).
On pp. 29–30 the translate \(S=x+X\) need not lie in the stated smaller scale of Lemma 8.4.
For the location of \(S\), the p. 37 argument uses only positive mass and domination of the restricted difference law by \(\mu(S)^{-2}\) times the original difference law, which hold for this translate.
The resulting inclusion in \((2r+2)(A-A)\subseteq4r(A-A)\) gives the needed density by mass and support with loss at most \(K^{8r+1}\).
These source qualifications leave the invoked estimates intact.
I did not audit the external papers in full.

### From many small shifts to estimates on every long progression

By (8) there are nonzero integer lifts and hence \(h\ge1\).
Counting multiples gives \(J\ge B^2(|W|-1)/200-1\), which proves (9) since \(1/32>1/40\).
In particular \(B^aR^b/J\to0\) for all fixed positive \(a,b\), independently of the size or factorization of \(h\).

For \(|n|\le N/5\) all translates have modulus at most \(N/5+N/B^2\le N/4\) with no wrap.
A point in the support of \(\nu\) attains error at most \(1/32\) in (6).
Reality and \(1/32+L^{-70}<1/16\) give the unique rounded integer, attained by some \(a_{n+b}\).
A disagreement costs at least \(1-1/16-L^{-70}>1/8\), giving (10) by the \(p_*\)-moment.
For two eligible endpoints a shift in \(W\) changes their rounded integers by at most \(2/16+1/64<1\).
Reflection of \(\nu\) is supported on \(\mathcal B_1\), so (5) yields positive mass in \(A\) exceeding \(4^{-p_*}\) because \(l\log(2l)=O(X/\log L)=o(p_*)\).
A meeting point gives a lift with \(|n|\le N/64+N/B^2\le N/32\), forcing a nonzero rounded value.

For two points of the same residue in \([-N/8,N/8]\), Bézout and symmetry give a finite list of allowed summands for their difference.
If the current position differs from the target, the remaining sum has the required sign and a summand of that sign exists.
At the target any step stays within one maximal step of it.
Induction confines the walk to the interval between the endpoints enlarged by \(N/B^2\) on each side, inside \([-N/5,N/5]\).
Each step preserves the rounded value exactly, regardless of the walk length.
As \(h\le N/(100J)\), every class is represented.
The periodic extension \(\alpha\) is nonzero and bounded by \(L^3\).

For a progression of \(m\) terms, averaging (10) bounds the expected shifted discrepancy count by \(m4^{-p_*}\) since \(h\mid b\).
The symmetric difference has at most \(2\min(m,|b|/h)\) points, so the deterministic original discrepancy proportion is at most \(4^{-p_*}+600/B\) for the asserted minimum length.
This uses periodicity of \(\alpha\) on all integers and needs no periodicity of the original coefficients beyond the interval.
Multiplying by \(2L^3\) and adding the two pointwise errors separately proves (11), since \(500\log4>79\) and \(\log B=10000X^2\).
The \(J\)-term progressions starting at \(x+h\) have last term below \((J+1)h\le N/8\) and the required minimum length.
Distinct representatives give disjoint positive lists, each with at least \(J/2\) occupied entries when \(x\in S\).
Counting against the \(t\) positive entries gives (12), also for \(h=1\).

### Ramanujan weights and progression errors

The characters are additive characters of exact order \(d\).
The [v151 convention](../../claims/Yin_C_G0147_v151.md#prime-towers) agrees with [Tóth, arXiv:1104.1906v2, p. 1, (1)–(2)](https://arxiv.org/pdf/1104.1906#page=1).
For squarefree \(d\), the Chinese remainder parametrization permutes each nonzero local numerator by a unit.
It gives \(p-1\) if \(p\mid j\) and \(-1\) otherwise at each prime.
This proves the product, the supremum bound \(d\) and the mean absolute value \(\prod_{p\mid d}2(1-1/p)\le L^4\).
The prime-tower hypotheses of v151 play no role.

On the probability circle \(D_k\) is an isometry and \(D_kD_l=D_{kl}\).
The intermediate prime set is finite for each \(L\), and each geometric inverse converges in operator norm.
Unique factorization and continuity of individual Fourier functionals give (14) with the weight \(1/k\) just once.
For \(\theta=1/(100X)\), the logarithm of the tilted product is at most \(e\sum_{p\le Y}p^{-1}+O(1)\) since \(p^\theta\le e\) and all factors have \(p>y\).
Also \(B^{-\theta}=e^{-100X}\).
The same argument at zero tilt gives \(O(\log Y)\) for the full weight.
After multiplying the error by \(d\), even the crude absolute tail bound is
\[
 O\!\left(d^2HX e^{-100X}(\log Y)^e\right)=o(1)
\]
uniformly for \(d\le e^X\).
Since \(d\in\mathcal K\), division by \(d\) bijects its multiples in \(\mathcal K\) with all of \(\mathcal K\), including arbitrary further powers of its primes.
The exact regrouping is
\[
 \sum_{\substack{k\in\mathcal K\\d\mid k}} k^{-1}\Delta_k\tau
     =d^{-1}\Delta_d\sum_{l\in\mathcal K}l^{-1}\Delta_l\tau
     =d^{-1}\Delta_d u .
\]
Thus only the complementary part needs truncation.

For \(n_j=dx+jh\), positivity follows from \(j\ge1\) and \(0\le x<h\).
We have \(n_j\le (R+J)h\le (1+R/J)N/100\le N/8\).
For \(k\le B\) the congruence has exactly \((h,k)\) classes modulo \(k\) if \((h,k)\mid dx\), and none otherwise.
Using separate classes modulo \(k\) is crucial, since an increment \(k\) in \(j\) advances the quotient by exactly \(h\).
Every contributing quotient stays in \([1,N/8]\).
The lower length bound follows from
\[
 \lfloor J/k\rfloor\ge N/(100Bh)-2\ge N/(300Bh),
 \qquad N/(Bh)\ge100J/B\longrightarrow\infty .
\]
It also holds for \(k=d\).

For \(d\nmid k\), summing (11) with the class proportions costs at most \(d e^{-79X}\) per \(k\), before weighting, since the total proportion is at most one.
The replacement sequence has period \(k\), including the classes where it vanishes.
In a complete common period, the character with numerator \(a\) advances along a class by \(e(ak/d)\) of order \(d/(d,k)>1\), so every class sum vanishes.
This covers partial overlaps of the prime sets without requiring \((k,d)=1\).
The remainder has fewer than \(dk\) terms bounded by \(L^3d\).
Upon summing with \(1/k\) and multiplying by \(d\), the combined bound is
\[
 O\!\left(d^2 e^{-79X}\log Y+L^3d^3 B/J\right)=o(1).
\]
Here (9) dominates every fixed power of \(B,R\) and \(L\).

For the regrouped part the exact condition is \(d\mid jh\).
Inside each eligible class modulo \(d\) the weight is constant, so the first estimate in (11) costs at most
\(L^{-69}\lceil J/d\rceil d L^4/J\le L^{-65}(1+d/J)\) **inside** the factor \(1/d\).
Using the supremum \(d\) here would lose uniformity.
The resulting summand has period \(d\) including its zero classes, so replacing its average by its mean costs at most \(2L^3 d^2/J=o(1)\) inside that factor.

For \(d_1=(d,h),d_2=d/d_1\) squarefreeness gives \((d_2,h)=1\).
Exactly the residues \(j=d_2 i\) occur, with \(c_d(d_2i)=\varphi(d_2)c_{d_1}(i)\).
Dividing by \(d\) for the complete mean therefore leaves \(\varphi(d_2)/d_2\) times the normalized \(d_1\)-average, in addition to the outer \(1/d\).
The map from the tuple \((i_p)\) to \(\sum_{p\mid d_1}(d_1/p)i_p\bmod d_1\) is bijective by reduction at each prime.
It gives shifts \(\sum i_p h/p\bmod h\) and local normalized operators
\[
 \frac1p\sum_{i_p\bmod p}(p{\bf1}_{i_p=0}-1)b(x+i_p h/p)
       = b(x)-P_p b(x).
\]
This yields (13) with the indicated sign even for higher powers of \(p\) in \(h\).
For \((d,h)=1\) the main term is \(\varphi(d)\alpha(x)/d^2\).
For \(d\mid h\) it is \(Q_d\alpha(x)/d\), without another totient loss.

### Controlling the common primes

The subgroups of orders \(p\mid h\) form a direct sum, since the product of the other primes annihilates their components and is invertible on \(H_p\).
The coset label distinguishes the cosets when this sum is proper.
Given that label and all but one coordinate of uniform \(Z\), the remaining conditional law is uniform on the \(k_p(Z)\) choices.
The joint probability factors into successive conditional probabilities on its support, giving the entropy chain rule on taking expected negative logarithms.
By concavity, extra conditioning cannot increase the averaged entropy.
Thus the sum in (16) is at most \(\log|S|-H(C_*)\), as in [C288 v1, (5)](../../claims/Yin_C_G0288_v1.md#argument).
This only uses finite entropy, without the infinite-order translation estimate there.
It also agrees with [Madiman and Tetali, arXiv:0901.0044v2, p. 1, (2)](https://arxiv.org/pdf/0901.0044#page=1) on each conditional coset law.
Consequently \(|\mathcal E|\le L^{10}\log|S|\le L^{11}\) with no bound on the number of primes in \(h\).

For counting measure, subgroup averages are self-adjoint idempotents and commute.
For \(p>y\) outside \(\mathcal E\) dividing \(h\), the fraction of \(x\in S\) with \(k_p(x)\ge2\) is at most \(L^{-10}/\log2\).
The absolute value of the summand at \(x\in S\) in \(\langle P_p\alpha,\alpha\rangle\) is at most \(L^6 k_p(x)/p\).
Since \(k_p\le p\) and \(\|\alpha\|_2^2\ge|S|\), this gives (17).
For an ordering of the shared primes, the summands in \(I-Q_d\) are \(P_p\) times preceding complementary projections.
Each is an orthogonal projection with range contained in \({\rm ran}\,P_p\).
The relative loss is \(O(\omega(d)L^{-4})=o(1)\), uniformly since \(\omega(d)\le X/\log2\).
The inner product is at most \(\|\alpha\|_1\max_S |Q_d\alpha|\), while integrality gives \(\|\alpha\|_1\le\|\alpha\|_2^2\).
This gives a representative \(x_d\in S\) as claimed, without requiring one representative for all \(d\).
The unshared product loses at most \(\omega(d)/y=o(1)\), so (13) yields (18) uniformly.
For \(h=1\) the nonempty support is the unique residue and all period projections are absent.

### Reciprocal density, summation and endpoints

Unique splitting at \(y\) bounds the full harmonic sum through \(R\) above by the rough-part sum times the unrestricted smooth-part product.
The full sum is at least \(\log(\lfloor R\rfloor+1)\ge X\), and the product is \(O(\log y)\) by the same prime sum with leading coefficient one.
The two divisibility exclusions lose at most \(O((1+X)(1+L^{11})/y)=o(1)\).
Expanding \(2^{\omega(n)}\) as the number of squarefree divisors gives the upper bound \((1+X)^2\) after summing with weight \(1/n\).
The last exclusion therefore costs \(O(L^{-4}(1+X)^2)=o(1)\).
Since \(X/\log y=X/(100\log L)\to\infty\), deleting 1 still gives (19).

The coefficient convention in (20) gives the phase \(e(-dx_d z)e(j(a/d-hz))\), with no dilation Jacobian.
Distinct reduced fractions have distance at least \(1/(dd')\) modulo one.
At most one kernel is closer to its peak than \(1/(2R^2)\).
It costs at most one even at exact equality of the phases.
For all other terms \(|\sin\pi v|\ge2\|v\|_{\mathbb T}\) gives the stated \(O(R^2/J)\) bound, including ties at the cutoff.
There are \(O(R^2)\) terms across all orders, so triangle inequalities under the integral give
\[
  \frac12\sum_{d\in\mathcal D}\frac1d
   \le \sum_{d\in\mathcal D}|T_d(x_d)|
   \le (1+O(R^4/J))\|U\|_1 .
\]
The right side is \(O(X/(\log L)^2)\) under (2), contradicting (19).
The uniform pointwise lower bounds were obtained before summing, so no sum of unweighted asymptotic errors is required.

Write \(G=\log|F|\) and \(D_L=X/(\log L)^3\).
Additivity and the two zero-measure corrections give \(\int G=m(P)-m(Q)\) with absolute value at most \(\mu\).
For every real \(w\), \(|w|\le\|G-w\|_1+|\int G|\le\|G-w\|_1+\mu\).
Exclusion of \(H\le D_L\) therefore gives
\[
 \|G-w\|_1>(D_L-1-\mu)/2\ge D_L/4
\]
once \(D_L\ge2(1+\mu)\).
All constants are independent of degree, multiplicity, root ratios, common factors, \(w\) and the two cyclotomic products, including empty ones.
Removing a power of \(z\) preserves the boundary modulus.
Reversal preserves the mean and bounds the logarithm of the first remaining coefficient's absolute value above by the measure.
Below \(\log 2\) this nonzero integer has modulus one.
With constant term normalized to one, a polynomial with only torsion roots has leading coefficient of modulus one and measure zero, so positive measure supplies the required divisor.
This proves the specialization with \(Q=1\).
Without a surviving divisor common factors can disappear entirely, as \(P=Q\) illustrates.
The bound improves the integral estimate in [v204 (1)](../../claims/Yin_C_G0147_v204.md#separation) since \(D_L/\log L\to\infty\).
Its separate support estimate is unused.
No upper bound contradicting this growth on hypothetical inputs with \(\mu\to0\) is established, so the unrestricted positive Mahler gap remains unresolved.

### Evidence and source limits

I compared the applicable passages of [R1162](Yin_R_G1162_v1.md#finding), [R1383](Yin_R_G1383_v1.md#finding), [R1387](Yin_R_G1387_v1.md#finding), [R1405](Yin_R_G1405_v1.md#finding), [R1472](Yin_R_G1472_v1.md#finding) and [the C288 finding](Yin_R_G0545_v1.md#f-g289) after checking the relevant factorization, divisor, prime, character, localization and entropy calculations.
The earlier findings and R1516, R1517 and R1526 provide comparisons only.
The checks of the adaptations, the two sieves and every step from (2) to (1) are independent of their verdicts.
The accepted external inputs are identified above at statement and application scope, with selected source arguments examined where indicated.
I did not reprove the Hardy area and maximal estimates, the smooth Hardy multiplier theorem or the prime number theorem.
Tóth and Madiman–Tetali give additional attribution for the elementary identities proved here.
Their locators above suffice to identify the matches.
I found no corresponding entries for these two works in the shared bibliography at inspection time.
Their registration remains a source-maintenance item outside this review's single-file authority and has no bearing on the proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v211 statement](../../claims/Yin_C_G0147_v211.md#statement) | Both specified v211 texts, full (1), uniformity, single polynomial and scope of the introductory comparisons. |
| [Finding](#finding) | [v211 inputs](../../claims/Yin_C_G0147_v211.md#inputs) | Normalization, surviving divisor, infinite formal list, v210 hypotheses, cutoffs, (2)–(3) and interior count. |
| [Finding](#finding) | [v211 energy](../../claims/Yin_C_G0147_v211.md#energy) | Pairing, extraction constants, (4), no diameter condition, prime sampling and finite algebra norm. |
| [Finding](#finding) | [v211 smoothing](../../claims/Yin_C_G0147_v211.md#smoothing) | Intersection at all scales, covering costs, density, smoothing, translation parameters and (5)–(8). |
| [Finding](#finding) | [v211 period](../../claims/Yin_C_G0147_v211.md#period) | Integer lifts, rounding, nonvanishing, reordered gcd path, every long progression, boundary loss and (9)–(12). |
| [Finding](#finding) | [v211 recovery](../../claims/Yin_C_G0147_v211.md#ramanujan) | (13)–(15), absolute inversion, all multiples, tails, class lengths, partial periods and all common prime factors. |
| [Finding](#finding) | [v211 fibers](../../claims/Yin_C_G0147_v211.md#fibers) | (16)–(18), cosets, entropy, exceptions, projection ranges, integer norms, representative selection and trivial period. |
| [Finding](#finding) | [v211 summation](../../claims/Yin_C_G0147_v211.md#summation) | (19)–(20), reciprocal losses, circle separation, phases, kernel bounds and uniform contradiction. |
| [Finding](#finding) | [v211 conclusion](../../claims/Yin_C_G0147_v211.md#conclusion) | Arbitrary real centers, absolute constant, both corrections, reversal, monomials, cancellation and limit of the inference. |
| [Finding](#finding) | [v210 statement](../../claims/Yin_C_G0147_v210.md#statement) | Complete prefix input (1)–(3), all parameters, both norms, even extension and interior accuracy. |
| [Finding](#finding) | [v210 analytic construction](../../claims/Yin_C_G0147_v210.md#analytic) | Factorwise reflection, Hardy means, disk primitive, localized multipliers and (4)–(7). |
| [Finding](#finding) | [v210 primitive estimates](../../claims/Yin_C_G0147_v210.md#hardy) | Pau16 upper bound, two exponent triples, order of germ agreement and (8)–(10). |
| [Finding](#finding) | [v210 cutoff](../../claims/Yin_C_G0147_v210.md#prefix) | Inversion, absorption, sublist (11), PRW22 multiplier, exceptional set and transition region. |
| [Finding](#finding) | [v210 occupancy](../../claims/Yin_C_G0147_v210.md#occupancy) | Half-line (12), JKS24 adaptation, negative spectrum, uniform block errors, incomplete block and six halvings. |
| [Finding](#finding) | [v210 witnesses](../../claims/Yin_C_G0147_v210.md#witnesses) | (13)–(15), sieve norm cost, tapered list, projections, truncation, derivative and sign moments. |
| [Finding](#finding) | [v210 sieve](../../claims/Yin_C_G0147_v210.md#sieve) | Full valuations, prime cover, all interior indices, both errors and exterior restriction. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm, Haar normalization, root formula and integrable singularities. |
| [Finding](#finding) | [v198 formal expansion](../../claims/Yin_C_G0147_v198.md#gap) | Integral recursion, uniqueness and finite-product implication only. |
| [Finding](#finding) | [C917 factorization](../../claims/Yin_C_G0917_v5.md#coefficient) | Individual reflected factors, boundary modulus and derivative identity only. |
| [Finding](#finding) | [v130 coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Circle factor coefficients, radial convergence and divisor inversion. |
| [Finding](#finding) | [v198 localization](../../claims/Yin_C_G0147_v198.md#block) | Signs, analytic spectra and second-difference kernel bounds for the enlarged range. |
| [Finding](#finding) | [v209 sizes](../../claims/Yin_C_G0147_v209.md#sizes) | Harmonic column and tail arguments for arbitrary sublists. |
| [Finding](#finding) | [v209 witnesses](../../claims/Yin_C_G0147_v209.md#witnesses) | Individual failures, truncation, differentiation and sign method as adapted to a polynomial. |
| [Finding](#finding) | [v209 cover](../../claims/Yin_C_G0147_v209.md#sieve) | Harmonic cancellation and maximal coprime subfamily only. |
| [Finding](#finding) | [v134 prime sum](../../claims/Yin_C_G0147_v134.md#divisibility) | Partial summation with leading coefficient one and all sieve product uses. |
| [Finding](#finding) | [Ked07 prime estimate](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one, exponent three, statement and application. |
| [Finding](#finding) | [v208 energy](../../claims/Yin_C_G0147_v208.md#energy) | Through (3), with no small-coefficient hypothesis off the chosen set. |
| [Finding](#finding) | [v208 transfer](../../claims/Yin_C_G0147_v208.md#transfer) | Sampling a fixed polynomial only. |
| [Finding](#finding) | [San20 finite transform](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Normalized finite transform and counting norm on the dual. |
| [Finding](#finding) | [San20 regularity](../literature/San20/Yin_U001.md#local-regularity) | V5 Propositions 7.1 and 8.1, Lemmas 3.8(i) and 4.2, and the directly checked additional covering and intersection passages in v211. |
| [Finding](#finding) | [v151 Ramanujan convention](../../claims/Yin_C_G0147_v151.md#prime-towers) | Primitive orbit sum and its squarefree factorization only. |
| [Finding](#finding) | [C288 entropy](../../claims/Yin_C_G0288_v1.md#argument) | Chain rule and conditioning in (5) only, applied to finite coordinates with a coset label. |
| [Finding](#finding) | [v204 comparison](../../claims/Yin_C_G0147_v204.md#separation) | Comparison to (1) only, with no logical reliance. |
| [Finding](#finding) | [v208 comparison](../../claims/Yin_C_G0147_v208.md#regularity) | Scope of global level-set invariance only. |
| [Finding](#finding) | [v209 comparison](../../claims/Yin_C_G0147_v209.md#statement) | Finite-product scope only. |
| [Finding](#finding) | [G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract) | Comparison to the unrestricted objective only, no Task completion audit. |
