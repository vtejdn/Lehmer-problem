---
author: Yin
---

# Absolute deviations of primitive norms after arbitrary centering

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-13T00:19 UTC I completed this review as a separate Codex reviewer for Yin, the human record author.
**I support (10), (11) and the stated obstruction at the first frequency, with the qualification on torsion padding below.**
I found no missing mathematical premise for either estimate.
I would reject a claim that every retained torsion factor forces a zero norm.
This distinction concerns line 380 and has no bearing on the nontorsion theorem.
I make no Claim or Task decision.

I reviewed all 383 lines of [C917 v55](../../claims/Yin_C_G0917_v55.md#statement), SHA-256 `856D31FBF6790993D886EC1003B4955B83EA9C3AE800776051DA75998119A5C7`.
The [v54 input](../../claims/Yin_C_G0917_v54.md#statement) I used has SHA-256 `C824A4443DFD2F68F81D5E5C0E81153EA861BE8C6EAAE5C13443D2068E7CC139`.
I verified that the text through line 530 still has this hash after the v54 assessment was appended.
I had no part in development or repair and no proposer discussion, defense or earlier verdict on v55.
I first reconstructed the proof and its required inputs from the mathematical texts and source statements, then compared the dependency findings identified below.
I checked the needed parts of v54 directly without assuming its acceptance.
The result concerns the sum of absolute deviations over conductors for a nontorsion unit minimum with a circle conjugate and full degree at every positive power.
The single real shift in the infimum applies throughout the retained interval and can depend on all the data.

### Conductors and the inversion

The distinct values among the powers of the conjugates are exactly the roots of the powered minimum, by extension of embeddings.
This gives the stated equivalence with exclusion of torsion quotients.
The circle conjugate is nonreal, since the two real points are torsion.
Its inverse is a conjugate, so the monic reciprocal associate equals \(P\).
An antireciprocal sign would force a root at one.
All conjugates are nontorsion and all the norms in the theorem are nonzero integers in absolute value.

Throughout, \(L\ge16^{32}\), \(d,q\le L^{1/32}\) and \(dB_d=10^{12}d^3\log(4d)\le L\).
For \(s=\sqrt{\log L}\ge\sqrt{32\log16}\), \(\log s/s<1/4\) and decreases.
Thus \(\log D\le(1/32+1/4)\log L\), including when \(p>y\).
In particular \(pt\le L^{1/2}\), \(dpt\le L\), and the sum of the moduli of the test coefficients is at most \(4(pt)^2+1\le5L\) since each coefficient has modulus at most one.
The ratio \(\log J/\log L\) increases from at least \(16^8/(32\log16)>10^7\).
For example, \(2JL\le J^2\) holds throughout this window.

For the binomial formula on line 87 the excluded points are **all** \(pt\)-th roots, including possible cancellations at nonprimitive orders.
They form a Haar null set and no sample \(w_\xi^{am}\) lies there.
For a root of order \(s_0\) the powered order is \(s_0/(s_0,au)\).
As \(a=p^k\) and \((u,pt)=1\), equality with \(pt\) gives precisely \(s_0=qtv\) with \(v\mid u\), each primitive preimage simple.
This also covers \(t=1\).
Every exterior binomial separates into the logarithm at \(1/\bar\xi\) and the constant \(aub\log|\xi|\).
The total subtracted is
\[
 au\varphi(pt)\mu=\mu\sum_{v\mid u}\varphi(qtv)
\]
by degree, with the full list and total measure.
Thus \(G_t(u)=\sum_{v\mid u}E_1(tv)\) and divisor inversion gives \(E_1(tu)=\sum_{j\mid u}\mu_{\rm M}(j)G_t(u/j)\).
Putting \(u=jm\) leaves \(\mu_{\rm M}(j)\mu_{\rm M}^2(m)\) precisely with \((j,m)=1\), since nonsquarefree \(j\) already has zero coefficient.
The restrictions in (12) impose exactly this and \((jm,D)=1\).
No arbitrary deletions enter (11).

### Distance estimates and resonances

I checked [Wüstholz, §5, pp. 5–6](https://assets.cambridge.org/97805218/07999/excerpt/9780521807999_excerpt.pdf#page=5) against [Wus02](../literature/Wus02/Yin_U001.md#logarithmic-form).
The algebraic arguments must differ from zero and one and the value of the form must be nonzero.
The theorem permits \(-1\), fixed determinations of the logarithms and integer coefficients nonzero as a vector.
For field degree \(D'\) the modified height of an argument \(\eta\) is \(\max(h_{\rm abs}(\eta),|\log\eta|/D',1/D')\).
The modified height of the form is \(\max(\log(\max_i|b_i|/\gcd_i|b_i|),1/D')\).
For the single base the absolute height is \(\mu/d\) also after reflection, by the unit property.
The principal logarithm has modulus at most \(1+\pi\).
For exponent \(v\ge1\) choosing the nearest multiple of \(2\pi i\) costs coefficients at most \(2v\), and \(1/d\le\log(2v)\).
The numerical coefficient \(18\cdot3!\cdot2^3\,32^4(1+\pi)\pi<1.2\cdot10^{10}\) leaves room for the distance conversion in \(B_d\).
Hence for \(m\le2U\), \(abm\le2qK\), each actual logarithm has absolute value at most \(B_d\log(4qK)+\log2\le3L^2\).
This gives \(|G_t(m)|\le10L^3\) and also controls the exceptional samples below.

Suppose \((\xi^v\beta^w)^n=1\) with \(n>0\).
The equal numbers \(\xi^{nv}\) and \(\beta^{-nw}\) have the same maximum conjugate modulus.
Inversion permutes the conjugates, so these maxima are \(\rho^{n|v|}\) and \(\rho^{n|w|}\), with \(\rho>1\) by \(\mu>0\).
Unless both exponents vanish they have the same positive absolute value.
Injectivity on conjugates at power \(n|v|\) forces \(\xi=\beta\) for opposite signs and \(\xi=\bar\beta\) for equal signs.
In each case \(\xi^v\beta^w=1\) already.
Thus no nonconstant character becomes constant on passing to multiples, including progressions from the squarefree expansion.
Only relations involving the tested conjugate and one other conjugate are required.

For (13) the principal representative of the imaginary part gives \(|2l|\le2J^{10}+1\).
Since \(e^\Lambda=\theta\ne1\) by hypothesis, \(\Lambda\ne0\).
The field generated by the arguments has \(d\le D'\le d^2\), giving all three heights at most \(\pi/d\) and form height at most \(12L^{1/4}\).
Keeping the three slots is valid even with a zero coefficient.
For inverse circle bases the principal logarithms are negatives since neither equals \(-1\), and combining repeated or inverse bases costs at most \(2J^{10}\) in the coefficient.
The numerical factor \(18\cdot4!\cdot3^4\,32^5\pi^3\cdot12<4.4\cdot10^{14}\) multiplies at most \(d^7\log(6d^2)L^{1/4}\).
On the disk \(|1-\theta|<1/2\), integrating \(1/z\) gives the chosen logarithm and loses at most \(\log 2\) in the bound for \(-\log|1-\theta|\).
The complementary case costs at most \(\log 2\) directly.
The stated \(10^{16}\) suffices, and \(L^{17/32}/\log L\) is increasing here with initial value greater than \(10^{17}\).
This proves the claimed \(L/10\) exponent.

For a reflected base \(w=w_\xi\) with \(|w|<1\), both \(w\) and \(\bar w\) are units whose conjugates have moduli at most \(e^\mu\).
Bounding all other factors of the nonzero integer norm of \(1-w\bar w\) in the compositum of degree at most \(d^2\) by \(9\) gives \(1-|w|^2\ge9^{-d^2}\).
The absolute Taylor majorant summed in \(m\) has denominator \(e^{abl(-\log|w|)}-1\ge l(1-|w|)\) in harmonic \(l\), giving (14) with \(2\zeta(2)<4\).
This controls the off-circle terms even when their moduli approach one as the degree grows.

### The two ranges in (12)

I checked [Green and Tao, pp. 542–543](../../literature/pdf/GT12.pdf#page=2).
Equation (1.1) is uniform in the real linear frequency, including zero.
Theorem 1.1 also supplies it with the degree-one circle filtration, fixed basis and the real cosine and sine tests.
Taking integer parts at real endpoints and bounding the compact initial range gives finite \({\cal D}_b\) as defined in v54.
I use the ineffective constants \(C_0=10^{1000}{\cal D}_{2048}\) and \(C_*=10^{5000}{\cal D}_{2048}\).

For v54 (R), writing \(u_V=\mu_{\rm M}*b_V\) gives \(b_V\) the local factors \((1-\ell^{-s})^{-1}\) at \(\ell\mid V\) and one elsewhere for the first weight.
For the second weight the extra factor off \(pV\) is \(1-\sum_{h\ge1}\ell^{-hs}/(\ell-1)\).
With \(\delta=1/\log L\) the log cost at primes of \(V\) is at most \(3\sum_{\ell\mid V}\ell^{-1+\delta}\).
Up to \(2L\) use \(\ell^\delta\le3\), and above it use at most \(2L/\log(2L)\) primes each contributing at most \(3/(2L)\) before the factor three.
Even adding \(6\sum_{n\ge2}n^{-7/4}\) for the other factors gives a product at most \(L^{40}\).
For \(J\le Z\le2K\), use Davenport at \(Z/h\) with frequency \(h\theta\) through \(h\le\sqrt Z\) and the trivial bound thereafter.
The modulus of the sum divided by \(Z\) is at most
\[
 2^{2048}{\cal D}_{2048} L^{-472}
       +L^{40}\exp(-L^{1/4}/(2\log L))\le C_0L^{-450}.
\]
Indeed \(L^{1/4}/(2\log^2 L)>490\) throughout.
Increasing the Davenport exponent supplies any fixed logarithmic saving.

For \(j>J\), fixing \(m\) gives the modulus \(Dm\le2DK/J\) with logarithm at most \(2L\).
The endpoints of a nonempty interval belong to \([J,2K]\) and their sum is at most \(4U/m\).
The phase for each \(h\) is linear in \(j\), with no lower bound on interval length needed.
After division by \(U\), the bound is \(4C_0L^{-450}(5L)(10L^3)(2L)=400C_0L^{-445}\).
Taking absolute values in \(j\) before this cancellation would lose the argument.

For \(j\le J\), \(M=K/(tj)\ge e^{9L/10}\) and \(V_0=Dj\le J^2\).
For \(\theta=1\) the terms \(m=b^2 l\) contribute the coprime density \(\varphi(V_0)/V_0\) times \(\sum_{(b,V_0)=1}\mu_{\rm M}(b)/b^2\), giving exactly \(\delta_{V_0}\).
The floor errors and tail after normalization cost at most \(2\sqrt{2M}\tau(V_0)/M+1/\lfloor\sqrt{2M}\rfloor\le10V_0/\sqrt M\).
For a nonconstant character the omitted \(b>J\) cost at most \(1/\lfloor J\rfloor+\sqrt{2/M}\le4/J\).
For \(b\le J\), inclusion-exclusion over \(h\mid V_0\) multiplies the exponents by \(b^2h\le J^4\).
Starting with \(|v|,|w|\le J^4\) gives exponents of magnitude at most \(J^8\), and the torsion check permits (13) on every such progression.
Thus \(2JV_0 e^{L/10}/M\) bounds the remaining error, giving \(10/J\) in both cases.
These are estimates with denominator \(M\), valid for nonintegral endpoints and without any lower bound on the density.

### Logarithmic samples and projection

For each \(b\mid pt\) the logarithm on the circle has the real radial Taylor series in \(L^2\), since \(\sum l^{-2}<\infty\) and the radial limit identifies the function off its zeros.
For the sampled truncation put \(e(x)=\xi^{ab}\) as in v55.
For \(H_0=\lceil J^2\rceil\) partial summation of a geometric series gives a remainder at most \(2/(H_0|1-e(mx)|)\), hence at most \(1/J\) off the exceptional arc.
With \(N=\lfloor J/4\rfloor\ge J/5\), the sine quotient on that arc gives the Fejér lower bound \(4N/\pi^2\).
Every nonzero harmonic has \(0<ab|l|\le abN<J^4\) and infinite order.
The unweighted Fejér average is at most \(1+1/M+4Ne^{L/10}/M\le2\).
The exceptional count divided by \(M\) is at most \(\pi^2/(2N)\le100/J\).
Using \(3L^2\) for the true values and \(1+\log H_0\le L\) for the partial sums gives mean absolute error at most \(10^3L^2/J\) per logarithm, even with the pointwise weights and test.
There is no use of equidistribution for an unbounded function without this error control.

The mixed exponents satisfy \(abH_0\le2L^{17/32}J^2\) and \(2aj(pt)^2\le2L^{33/32}J\), both below \(J^4\).
Only \(\beta,\bar\beta\) can give constant characters, and both give the same integral since the logarithm is invariant under inversion.
A contributing frequency satisfies \(bl=j|h|\le2JL\le H_0\), so the constant term is exact even as the degree of \(B\) grows.
This uses a bilinear integral, also valid for complex tests.
Summing absolute coefficients over all truncated circle terms, including constant characters and both halves of each cosine, costs at most \(5L\,dpt(1+\log H_0)\).
The total error is bounded by
\[
 \frac{10}{J}5L\,dpt(1+\log H_0)
 +\frac{10^3 L^2dpt}{J}
 +\frac{4dpt\,9^{d^2}}{M}
 \le\frac{10^5L^5}{J},
\]
since \(d^2\le L^{1/16}\) gives \(4\cdot9^{d^2}/M\le1/J\).
This proves (15) without a fixed-rank assumption.

At \(h=0\) the integral is zero.
For \(h\ne0\) the coefficient at \(-jh\) of each binomial logarithm is \(-b/(2j|h|)\) when \(b\mid jh\), and zero otherwise.
Coprimality makes the condition \(b\mid h\), giving (16).
The interval length supplies another \(1/j\), and \(\delta_{Dj}/\delta_D\) contributes \(\ell/(\ell+1)\) once per prime of \(j\).
Consequently the local factor off \(D\) is \(1-1/(\ell(\ell+1))\).
The zero-mean logarithm of one binomial has norm at most \(2\log2\), so the absolute tail of the main term is at most \(4pt/\lfloor J\rfloor\).
Together the errors are at most
\[
 400C_0L^{-445}+10^5L^5(1+\log J)/J+8pt/J\le C_*L^{-100}.
\]
The two terms with \(1/J\) decay faster than every power of \(1/L\), and (R) permits the remaining saving in (11) for each fixed exponent.

### The test at growing support

The symmetric fourth-power kernel in v54, also used in [C147 v51](../../claims/Yin_C_G0147_v51.md#cutoff), works for every integer \(T\ge2\).
The normalizing mass \((2T^3+T)/3\) follows by squaring the triangular coefficient list.
The bound by \(\min(T^4,(2\|x\|)^{-4})\) before normalization gives first absolute moment at most \(3/T\) by splitting at \(1/T\).
The second difference of the single logarithm has mean zero and its positive part is at most \(\log(1+(\pi\|h\|/(2\|x\|))^2)\).
On \([-1/2,1/2]\) replace \(\|x\|\) by \(|x|\) and extend the integral of the resulting majorant to the real line.
It is \(\pi^2\|h\|\) by integration by parts, so averaging half the second difference costs at most \(3\pi^2/T\).
At \(T=(pt)^2\) one has \(\varphi(pt)\) rotated factors and the kernel has degree \(2T-2\).
Moving convolution across the integral by symmetry gives a real test of modulus at most one with pairing at least \(H_t-3\pi^2\).

I checked [C147 v209](../../claims/Yin_C_G0147_v209.md#statement) at its current working text, SHA-256 `348A5AFDF86D7260121353C713D950E7194611C45A47FB1378000B307D02118E`.
The input is an arbitrary finite nonempty set of positive indices with signed nonzero integer coefficients.
In particular its constant is independent of the number and size of the indices.
The following checks address uniformity in this step.

* Write \(s\) for the number of indices in v209 and \(u=\log(2s)\).
  The tail of the [divisor inverse](../../claims/Yin_C_G0147_v130.md#coordinates) above \(64s^2\) is bounded by \(2\sum |a_m|/(8s)\le\max_m|a_m|/4\).
  The short sum gives \(\max|a_m|\ll Hu\), and splitting the forward harmonic lists at \(s\) gives \(\|G\|_2\ll H\sqrt s\,u^2\).
  The least index gives \(H\ge1/2\).
  The [prime-power projections](../../claims/Yin_C_G0147_v134.md#divisibility) cancel lower valuations and invert \(I-D_p/p\) for the survivors at total cost \((p+1)/(p-1)\) per distinct prime.
  Restoring dilations is isometric.
  Modulus one and exponent three in [Kedlaya, p. 3, Theorem 4](../../literature/pdf/Ked07.pdf#page=3) give \(p_h\ll(h+1)^2\) and a bounded integrated error in the reciprocal-prime sum.
  Thus projecting at up to \(s\) primes costs \(O(u^2)\).
* The singleton failures in v209 are isolated by the derivative at zero.
  The discarded polynomial tail on \([0,1/2]\) costs \(O((2s)^{-10}\sum|a_m|)\), and the cosine substitution costs \(O(u^3)\) by the sum of squared frequencies.
  Applying the second and fourth moments to signs and the least frequency to each nonempty block bounds their count by \(O(H^2u^{10})\).
  The maximal coprime subfamily in (5) gives one such witness per divisor by taking the full prime powers in the tested frequency.
  All primes of this subfamily together number \(O(H^2u^{11})\) and meet every contributing short divisor.
  Hence with cutoff \(u^{20}\) the error is \(O(Hu/s^2+H^3u^{13}/u^{20})=o(1)\) uniformly for \(H\le u\).
  The cases \(H>u\) or bounded \(s\) follow separately from the coefficient bound.
* For \(H\le u\) and large \(s\), integrality and the uniform error give the \(7/8,1/8\) gap on both frequency signs in [v208](../../claims/Yin_C_G0147_v208.md#statement).
  I checked its \(L^2\) criterion by pairing and the fourth moment, the popular-sum graph with density at least \(1/(2K)\), and the walks giving \(|A-A|\ll K^9|S|\) with \(|A|\gg |S|/K\).
  The minimal-growth inequality squared therefore gives doubling \(O(K^{20})\).
  A finite Fejér mean precedes the choice of prime group size, so neither the diameter nor its growth affects the norm estimates.
  The sum of the moduli of the normalized transform equals the sampled mean modulus of the Fejér polynomial.
  Its finite frequency support makes the group average of the coefficient moduli small.
  With \(\kappa=\delta=1/(128M)\), the two errors \(1/64\) leave disjoint modulus ranges through \(5/32\) and from \(23/32\).
  The reflected probability in (5) and the mean bound give a nonempty proper high set, forcing the small Bohr set to be trivial in the prime group.
  The covering bounds then give v208 (2), without invoking a near-integral coefficient theorem.
* Writing \(T_0=1+\log\log(3+s)\), v209 uses \(M\asymp HT_0\), \(D\asymp Hu^2T_0\) in v208 and \(K=4M^2D^2+2\).
  In the remaining range \(\log(2K)\ll T_0\).
  Keeping \(V^5\ll H^2+T_0^3\) for \(V=\log(2M\log(2K))\) bounds the two terms by \(O(HT_0^4(H^2+T_0^3)+H^3T_0^8)\).
  Thus \(u\ll H^3T_0^8\), then \(u\ll H^6\) and \(T_0\ll\log(2+H)\).
  This verifies the exponent eight and the single absolute \(C_{\rm bin}\) in the use of (1).

In v55 the weight in that theorem is exactly \(2^{1+\omega(t)}\), since \(pt\) is squarefree with \(p\nmid t\).
It differs from the prime sum \(W\) in v55.
If \(\omega(t)\ge W/2\), the logarithm on the left of v209 (1) is at least \(W\log2/2\).
When \(H_t\le W\), taking cube roots gives \(1+H_t\ge b_*\Psi(W)\).
For \(H_t>W\) the same follows from \(b_*\le1\) and \(W\ge1\).
The specified threshold \(b_*\Psi(W)\ge2(1+3\pi^2)\) absorbs both the one and the smoothing loss.

### Density, removal and the infimum

For \(r\in\mathcal R\), the representation \(r=tu\) assigns to \(t\) exactly the primes of \(D/p\) dividing \(r\).
Since \(U/K=1/t\), summing the main weights gives
\[
 \delta_D\prod_{\ell\mid D/p}(1+1/\ell)=\frac{p}{(p+1)\zeta(2)}>1/3 .
\]
This covers \(p=2\) and also \(p>y\).
Independence with probabilities \(1/(\ell+1)\) holds for the normalized **main weights**.
The error for the actual finite sample is handled separately.
The mean of \(\omega(t)\) is \(W\) and its variance is at most \(W\), so the weight below \(W/2\) is at most \(4/W\le1/2\) when \(W\ge8\).
On those classes with \(\omega(t)\ge W/2\), testing by \(B_t\) bounds the sum of absolute values from below since \(\|B_t\|_\infty\le1\).
Together with \(A_D\ge1/\zeta(2)>1/2\), the correlation factor two, total weight, retained fraction and pairing give \(2(1/3)(1/2)(1/2)(1/2)=1/12\).
For \(B=1\) every class has zero main term.
Both estimates have accumulated error at most \(C_*L^{-100}(1+\log D)\le2C_*L^{-99}\).
Partial summation as in v134 gives \(W=\log\log y+O(1)\), uniformly since the corrections \(1/(\ell(\ell+1))\) are summable and at most one term is dropped.
Thus \(\Psi(W)\to\infty\).

I checked the following two losses on the full squarefree interval before restriction to \(\mathcal R'\).

* A prime \(\ell\) dividing \(R_1(r)\) gives a reduced root of order \((qr)_{\ell'}\) in degree at most \(d\), so \(r\le\ell^{d+1}\) and \(\ell>\max(q,2d+1)\).
  If \(\ell\mid qr\) it occurs once in \(r=\ell u\), with reduced order \(qu\), so \(\ell\mid R_1(u)\).
  In [C147 v65 (4)](../../claims/Yin_C_G0147_v65.md#digits) the power is one and \(E=\ell-1>d\).
  Each residue block of multiplicity \(s>0\) has depth at least \(1/s\) by translation of its monic lift, strictly larger than \(1/E\) for the primitive lifts.
  It contributes exactly \(s\) in total, so the valuation is at most \(d\).
  At most \(d\) orders arise per prime.
  Up to \(K^{2/3}\) this costs \(d^2K^{2/3}\log(2K)\).
  Above it, for each \(u\le2K^{1/3}\) the distinct prime logarithms sum to at most \(\log R_1(u)\le cu+d\log p\), where \(c=(p-1)a\mu\).
  The remaining cost is at most \(4dcK^{2/3}+2d^2K^{1/3}\log p\).
  Division of the combined **unnormalized** cost by \(K\) gives at most \(L^{-100}\) since \(c\le q\le L^{1/32}\).
* The v54 inversion (4) retains the full \(p\)-part of \(r\) and gives \(|E_1(r)|\le10L^2\tau(r)\) by the single-base estimate.
  The prime-power bound \((i+1)^2\le\binom{i+3}3\) and three harmonic sums give \(\sum_{r\le2K}\tau(r)^2\le16KL^3\).
  Cauchy–Schwarz on at most \(KL^{-40}\) deletions gives \(40L^{2+3/2-20}=40L^{-33/2}\) after division by \(K\).
  Nonnegativity of the removed logarithms and the triangle inequality permit these same losses in both estimates, regardless of how the deletions are selected.

It follows that \(\sum_{\mathcal R'}|E_1^\circ|\ge K(b_*\Psi(W)/12-\epsilon_L)\) and \(|\sum_{\mathcal R'}E_1^\circ|\le K\epsilon_L\).
The differences \(E_1^\circ(r)-Z_r=(\lambda-\mu)\varphi(qr)\) all have one sign.
Their absolute sum is therefore at most \(K\epsilon_L+\sum_{\mathcal R'}|Z_r|\).
A second triangle inequality gives \(2\sum_{\mathcal R'}|Z_r|\ge K(b_*\Psi(W)/12-2\epsilon_L)\).
Dropping the other nonnegative summands and using \(q/\varphi(qr)\ge1/(2K)\) yields \(b_*\Psi(W)/48-\epsilon_L/2\) simultaneously for every real \(\lambda\).
The last threshold leaves \(1/48-1/200=19/1200>1/100\).
No assumption on the minimizing shift, sign counts on \(\mathcal R'\), or distribution of the totients is needed.
The sufficient conditions are uniform for each fixed choice of the absolute input constants and give no effective numerical threshold.

### The signed comparison and its limits

For the interpretation in lines 370–376 I checked v54 (1) at \(n=1\) as well.
Writing \(\Gamma\) as there, its reflected logarithms occur in order \(q,a\) with signs \(+,-\).
For \(Y<m\le Z\le2Y\) the radial bound \(|1-tz|\ge(3/8)|1-z|\) for \(0\le t\le1,\ |z|\le1\) makes the v54 cutoff \(\lceil(4qY)^{4B_d+2b+10}\rceil\) valid up to the boundary.
The geometric remainder is at most \((4qY)^{-b-2}\).
Partial summation with the decreasing radial weight divided by \(m\) costs at most \(3{\cal D}_b/\log^b(2Y)\) per harmonic before its \(1/l\).
Summing these weights and both logs gives the stated \(10^3(b+1){\cal D}_b dB_d\log(4qY)/\log^b(2Y)\) bound.
Using \(\log(4qY)\le3\log(2q)\log(2Y)\) and summing the decreasing powers on dyadic blocks gives (3) with \(10^5\).
For radius below one, absolute convergence and \(\sum_{m\mid h}\mu_{\rm M}(m)=\mathbf1_{h=1}\) leave the first harmonic.
The uniform tail permits passage to radius one, giving \(S_a-S_q=D_1\) with the stated sign.

In (5) squarefreeness gives \((j,m)=1\), and the inversion requires \(p\nmid j\), hence \((j,qm)=1\) while \(p\mid m\) is allowed.
For \(m\le J\), the divisor convolution in (6) has sum at exponent one \(\varphi(qm)/(qm)\) and absolute sum at \(3/4\) bounded by \(e^{20}qm\) from its local factors.
The harmonic interval error for divisor \(h\) is at most \(2\min(hm/K,1)\).
It gives total cost at most \(20e^{20}L^2qJ^2(J/K)^{1/4}\le L^{-100}\).
Thus the main coefficient of \(\mu_{\rm M}(m)\Gamma(m)\) is \((\log 2)/(qm)\), and (3) at \(b=2048\) costs at most \(C_0L^{-100}\) on extension.
For \(m>J\), the second weight of (R) with \(V=j\) recovers \(1/\varphi(qm)\) after extracting \(1/(m\varphi(q))\).
The cutoff \(\lceil e^{L^3}\rceil\) has remainder at most \(e^{-L^3/2}\) per logarithm by the distance bound.
Partial summation in the radial factor, the harmonic mass at most \(2L^3\) and \(2d\) logs give \(100C_0 ZL^{-445}\) on each partial interval ending at \(Z\).
Summing with \(1/m\) costs at most \(200C_0 L^{-445}\) per interval since the endpoint ratio is at most two.
The outer sum costs at most \(10L^2\) by \(j/\varphi(j)\le2(1+\log j)\).
This checks the signed estimate before centering to \(3C_0L^{-100}\).

The same square-divisor expansion gives a count within \(\sqrt{2K}+K/\lfloor\sqrt{2K}\rfloor\le5\sqrt K\) of \(K/\zeta(2)\), leaving \(|\mathcal S|\ge K/3\).
Davenport at zero and the deletions give \(|\bar b|\le9{\cal D}_{2048}L^{-2048}+3L^{-40}\).
Using \(1/\varphi(qr)\le6L/K\) and \(\sum_{r\le2K}\tau(r)\le4KL\) gives the normalized deletion and centering costs \(240L^{-31/2}\) and \(240L^4|\bar b|\).
The removed primes cost at most \(2L^{-100}\) with the centered signs, by the exponential margin in the unnormalized calculation.
These errors fit \(C_*L^{-10}\).

Thus a common shift cancels exactly in \(C_1\), whereas taking absolute values after that shift and multiplying by \(q/\log2\) costs at least \(b_*\Psi(W)/(200\log2)\) eventually since \(|\mu_{\rm M}(r)-\bar b|\ge1/2\).
The actual \(|D_1|\le2d\) follows from \(|w_\xi|\le1\).
After division by \(a\), the guaranteed lower bound can tend to zero, for example at fixed \(P,p\) with \(a\to\infty\) and \(K=\lceil\exp((10+d+q)^{32})\rceil\), since then \(W\le y=O(\sqrt{\log a})\).
This concerns the guarantee alone.
Conversely at fixed input it grows without bound with \(K\), while the signed recovery error is at most \(qC_* L^{-10}/\log2\) even before division by \(a\).

### Examples, qualifications and source scope

For [C147 v26](../../claims/Yin_C_G0147_v26.md#prefix) only the Salem minima are needed.
In [C222](../../claims/Yin_C_G0222_v1.md#sparse-salem-delay-family) the irreducible cubic \(X^3-X-1\) has real root \(1<\theta<4/3\) and two conjugates of modulus \(\theta^{-1/2}\).
The plus completion is negative at \(\theta\) and eventually positive at every fixed \(b>\theta\).
I also checked the direct root count in [C248](../../claims/Yin_C_G0248_v1.md#argument).
Increasing the leading summand by a factor \(1+\eta\) for \(\eta>0\) gives strict dominance on the circle, leaving at most one exterior root in the limit.
The irreducible factor of the expanding root has unit constant term, so it must also contain the sole contracting root, its inverse.
A quadratic factor would have integer trace at least three, impossible for an expanding root between one and two and its inverse.
It therefore has circle conjugates.
The expanding root is unique, so its powered value has only one preimage in the conjugate list and the common fiber size is one for every power.
Distinct completion exponents have different expanding roots, and bounded degree with measure below \(4/3\) in multiplicative notation allows only finitely many monic integer minima by coefficient bounds.
Hence degrees escape also along the subsequence of v26, and the total logarithmic measures tend to \(\log\theta\in(0,1)\).
This supplies no shrinking family.

**Line 380 needs the uniform reading.**
For arbitrary torsion padding, stripping it before computing resultants guarantees nonvanishing without checking the padded orders.
Indeed a factor \(\Phi_{qr}\) forces a zero at that conductor.
For an individual padding, nonvanishing at frequency one requires only that the padding have no root of order \(qr\) for the conductors used.
For example \(X-1\) is harmless since \(qr>1\) and \(\Phi_{qr}(1)\ne0\).
Every fixed finite padding eventually avoids all these orders as \(K\) grows.
I support the precaution in [v54](../../claims/Yin_C_G0917_v54.md#controls) and exclude universal necessity for each padded input.
In the denominator comparison the monic rational polynomial of exact denominator \(D_0\) gains \(\log D_0\) in total logarithmic measure on clearing.
Multiplicativity of the finite-place maximum coefficient norm by reduction gives the power normalization \(D_0^n\) and the shift \(n\log D_0\) in the full log resultant divided by \(\varphi(qr)\).
Deleting primes of \(qr\) need not preserve this shift.

I compared the matching parts of [R1577](Yin_R_G1577_v1.md#finding) for v54, [R1318](Yin_R_G1318_v1.md#finding) for the valuation cutoff and [R1303](Yin_R_G1303_v1.md#finding) for the kernel.
I also compared [R1383](Yin_R_G1383_v1.md#finding) and [R1387](Yin_R_G1387_v1.md#finding) for the Fourier and prime estimates, and [R1278](Yin_R_G1278_v1.md#finding) and the [C222 self-review](Yin_R_G0510_v1.md#current-salem-delay-finding) for the examples.
For the growing-support estimate I compared [R1517](Yin_R_G1517_v1.md#finding) and [R1516](Yin_R_G1516_v1.md#finding).
R1517 records an earlier byte image of v209.
The checked current text explicitly gives the \(V^5\) bound and restricts the separate formal expansion observation to constant term one.
Only the finite estimate enters here.

**Source assessment.**
The substantive inputs are identified and applicable at these scopes.
I accept the stated external estimates, with the direct source checks above and the total measure and absolute height conventions in the cited units.
For the v208 step I checked [Sanders v5](../literature/San20/Yin_U001.md#local-regularity), pp. 12, 15, 22 and 27, Lemmas 3.8 and 4.2 and Propositions 7.1 and 8.1.
I used [the prior source checks](Yin_R_G1516_v1.md#source-checks-and-limits) and [their verification](Yin_R_G1517_v1.md#source-completeness-and-checks-inside-sanderss-proofs) at their recorded scope.
In particular I compared the affected passages on pp. 18, 26, 29–37.
The growth ratios can be majorized by \(K^{2r_{i+1}}\) in the choice of \(m_i\).
The printed threshold involving \((l+1)X\) on p. 34 does not give the complementary Parseval bound on p. 35.
The cited check uses \((1-\epsilon)m_G(lX)\) instead, matching Lemma 5.4 for \((l-1)X,X\) with growth ratio at most \(3/2\).
The translated restriction on p. 37 needs only positive mass for its density domination.
These checks preserve the required orders in the two propositions.
I found no outstanding source objection to this use.
I did not re-audit the complete external proofs or use a proof assistant.

The obstruction leaves open the signed upper estimate in the [particular route of v54](../../claims/Yin_C_G0917_v54.md#application).
It gives no divergence theorem for inputs lacking a circle conjugate, no estimate on a general family with torsion ratios and no resolution of the [individual](../../tasks/Yin_T_G0001_v1.md#contract) or [common Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract).
The review covers the identified v55 proof and the required interfaces only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C917 v55 statement](../../claims/Yin_C_G0917_v55.md#statement) | All hypotheses, power-degree equivalence, arbitrary common center, constants, uniformity and divergence in (10). |
| [Finding](#finding) | [C917 v55 correlation](../../claims/Yin_C_G0917_v55.md#correlation) | Full (11), test class, scaling, squarefree conductors, reflection, inversion (12) and individual logarithms. |
| [Finding](#finding) | [C917 v55 large divisors](../../claims/Yin_C_G0917_v55.md#tail) | Reversal, modulus, endpoints, phases including zero, coefficient cost and all fixed logarithmic savings. |
| [Finding](#finding) | [C917 v55 separation](../../claims/Yin_C_G0917_v55.md#separation) | All torsion cases, (13) with its heights and constants, and the off-circle norm and series in (14). |
| [Finding](#finding) | [C917 v55 short indices](../../claims/Yin_C_G0917_v55.md#averages) | Both character averages, singular arcs, growing cutoffs, exact resonances and (15) with its error. |
| [Finding](#finding) | [C917 v55 projection](../../claims/Yin_C_G0917_v55.md#product) | Both signs of frequency, (16), both divisor factors, Euler product and total error in (11). |
| [Finding](#finding) | [C917 v55 class weights](../../claims/Yin_C_G0917_v55.md#averaging) | Smoothed sign, binomial growth, class law, variance, absolute lower bound and small mean. |
| [Finding](#finding) | [C917 v55 centering](../../claims/Yin_C_G0917_v55.md#centering) | Prime and deletion losses, both triangle inequalities, normalization, infimum and all sufficient conditions. |
| [Finding](#finding) | [C917 v55 obstruction](../../claims/Yin_C_G0917_v55.md#limits) | First signed coefficient, both scales, examples, denominator and open scope, with line 380 qualified above. |
| [Finding](#finding) | [C917 v54 definitions and (1)](../../claims/Yin_C_G0917_v54.md#statement) | Full-list definitions and first-frequency signed approximation on the actual retained set. |
| [Finding](#finding) | [C917 v54 external inputs](../../claims/Yin_C_G0917_v54.md#sources) | Davenport constants, single-base distance, size window and radial comparison. |
| [Finding](#finding) | [C917 v54 inversions](../../claims/Yin_C_G0917_v54.md#inversion) | Equations (2)–(4) at frequency one, including convergence, sign and conductors divisible by \(p\). |
| [Finding](#finding) | [C917 v54 interval](../../claims/Yin_C_G0917_v54.md#weights) | Equations (5)–(6) at the needed parameters and the short initial range. |
| [Finding](#finding) | [C917 v54 restricted sums](../../claims/Yin_C_G0917_v54.md#restricted) | Both versions of (R) with moving moduli, logarithmic savings and the long range at frequency one. |
| [Finding](#finding) | [C917 v54 conductor primes](../../claims/Yin_C_G0917_v54.md#removal) | Unnormalized bound before (7) and weighted bound for the first frequency. |
| [Finding](#finding) | [C917 v54 deletions](../../claims/Yin_C_G0917_v54.md#deletions) | Both first-frequency deletion costs, sign mean and signed recovery error. |
| [Finding](#finding) | [C917 v54 kernel](../../claims/Yin_C_G0917_v54.md#determinant) | Radial logarithm series, symmetric kernel for any integer \(T\ge2\) and single-factor smoothing constant. |
| [Finding](#finding) | [C917 v54 controls](../../claims/Yin_C_G0917_v54.md#controls) | Possible zero from torsion and measure and full resultant changes on clearing denominators. |
| [Finding](#finding) | [C917 v54 comparison](../../claims/Yin_C_G0917_v54.md#application) | Identification of the open sufficient upper estimate only. |
| [Finding](#finding) | [C147 v51 kernel](../../claims/Yin_C_G0147_v51.md#cutoff) | Single logarithm and symmetric kernel only, with the explicit constant checked in v54. |
| [Finding](#finding) | [C147 v65 residue orders](../../claims/Yin_C_G0147_v65.md#splitting) | Common-root and tame reduction criterion. |
| [Finding](#finding) | [C147 v65 multiplicities](../../claims/Yin_C_G0147_v65.md#digits) | Strict case of (4) for the original polynomial at power one. |
| [Finding](#finding) | [C147 v209 (1)](../../claims/Yin_C_G0147_v209.md#statement) | Uniform finite signed binomial estimate on the probability circle, specialized to all divisors of \(pt\). |
| [Finding](#finding) | [C147 v209 elementary estimates](../../claims/Yin_C_G0147_v209.md#sizes) | Forward and inverse divisor bounds needed for (1). |
| [Finding](#finding) | [C147 v209 divisibility witnesses](../../claims/Yin_C_G0147_v209.md#witnesses) | Projection, derivative and sign estimates with no fixed support rank. |
| [Finding](#finding) | [C147 v209 sieve](../../claims/Yin_C_G0147_v209.md#sieve) | Maximal family, covering primes, and uniform gap even off the support. |
| [Finding](#finding) | [C147 v209 logarithmic powers](../../claims/Yin_C_G0147_v209.md#conclusion) | Substitution into the circle estimate and inversion giving exponent eight. |
| [Finding](#finding) | [C147 v130 coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Fourier conventions and divisor transforms only. |
| [Finding](#finding) | [C147 v134 prime estimates](../../claims/Yin_C_G0147_v134.md#divisibility) | Prime-power selection, product (3) and following reciprocal-prime estimate. |
| [Finding](#finding) | [C147 v208 gap](../../claims/Yin_C_G0147_v208.md#statement) | Energy criterion and bound (2) as used by v209. |
| [Finding](#finding) | [C147 v208 extraction](../../claims/Yin_C_G0147_v208.md#energy) | Interpolation, walk count and doubling cost. |
| [Finding](#finding) | [C147 v208 finite group](../../claims/Yin_C_G0147_v208.md#transfer) | Prime selection and Fourier normalization. |
| [Finding](#finding) | [C147 v208 smoothing](../../claims/Yin_C_G0147_v208.md#regularity) | Two translated errors, proper invariant set and covering losses. |
| [Finding](#finding) | [C147 v26 family](../../claims/Yin_C_G0147_v26.md#plastic) | Seed, sign, Salem factor and power preservation only. |
| [Finding](#finding) | [C147 v26 subsequence](../../claims/Yin_C_G0147_v26.md#prefix) | Unbounded degrees and positive limiting log measure of the original minima only. |
| [Finding](#finding) | [C222 positive completion](../../claims/Yin_C_G0222_v1.md#sparse-salem-delay-family) | Root interval and limit, degree escape and equal powered fibers. |
| [Finding](#finding) | [C248 Salem factor](../../claims/Yin_C_G0248_v1.md#argument) | Direct root count in lines 148–181 only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure with probability arclength and integrable circle zeros. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height and the degree divisor. |
| [Finding](#finding) | [Wus02 U001 form](../literature/Wus02/Yin_U001.md#logarithmic-form) | Section 5, printed pp. 5–6, coefficient and argument heights, nonvanishing and constants for two and three arguments. |
| [Finding](#finding) | [Wus02 U001 conversion](../literature/Wus02/Yin_U001.md#unit-circle) | Single-base logarithm and distance conversion for all reflected conjugates. |
| [Finding](#finding) | [GT12 journal edition](../../literature/pdf/GT12.pdf#page=2) | Printed pp. 542–543, (1.1) and Theorem 1.1 for uniform linear phases. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4, modulus one and exponent three. |
| [Finding](#finding) | [San20 U001 normalization](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Finite group probability and unnormalized dual sum in v208. |
| [Finding](#finding) | [San20 U001 regularity](../literature/San20/Yin_U001.md#local-regularity) | The four stated estimates and the selected source checks described above. |
