---
author: Yin
---

# Independent review of the exponential bound for signed binomial factors

<a id="finding"></a>
## Whole-proof finding

At 2026-12-12T20:25 UTC I completed this review as the independent Codex reviewer for Yin, the human record author.
I took no part in developing or repairing these proofs and had no discussion with the proposer.
The initial assignment supplied no prior verdict.
I started from the fixed [v209 statement](../../claims/Yin_C_G0147_v209.md#statement) and argument, reconstructed the required results of v130, v134 and v208 and checked the source statements.
Only after forming my findings did I compare the relevant portions of [the v130 review](Yin_R_G1383_v1.md#finding) and [the v134 review](Yin_R_G1387_v1.md#finding).
After completing my own derivation of the v208 bound and its use in v209, I also consulted [R1516](Yin_R_G1516_v1.md#finding) and independently checked the specific issues it raised inside Sanders's proofs.
No earlier review supplies a premise here.

The SHA256 of the inspected v209 file is `94D2A9BF15403AEFD48921EF183DF8BA73B08388F5AD0EEA1BC4E2BDEF0049C0`, matching the assignment.
The original [v208 input](../../claims/Yin_C_G0147_v208.md#statement) has SHA256 `583EC9A6D1C854A167DFFF9D9468449215962B3948C1D6E8705F2D1139EA26BB`.
I checked the updated v208 with SHA256 `A7FBB95E4B41404EE22F7D6624E3A844EFDD3E53CA0AA422DCCE0647449E1EB7` as well.
Removing its assessment and two new attribution sentences and restoring the original introductory words and terminal newline in memory reproduces the first v208 hash.
The mathematics is unchanged.
The updated [Sanders source unit](../literature/San20/Yin_U001.md#local-regularity) inspected here has SHA256 `3DB24063CB9004A5E6818E1BBB4730515FAFAB185581CA46638E281D4E5B288F`.

**I support adoption of v209 (1) at its stated finite-support scope.**
For every nonempty finite set of positive indices with nonzero signed integer exponents, the argument gives
\[
  \log(2+W)\ll (1+H)^3\log^8(2+H)
\]
with an absolute constant, independently of the indices and multiplicities.
The full v208 estimate used here, including its second-norm criterion, holds.
The passage to v209 (6) compresses a logarithmic estimate detailed below.
I find no unresolved mathematical premise for (1).
The last sentence needs a normalization qualification if read beyond polynomials admitting the stated formal expansion.
The updated v208 resolves the two attribution omissions in the original input.
This finding makes no Claim decision and gives no completion evidence for the unrestricted [Lehmer contract](../../tasks/Yin_T_G0001_v1.md#contract).

### Coordinates and norms

In [v130](../../claims/Yin_C_G0147_v130.md#coordinates), factoring \(z^n-1\) by root order and inverting over divisors expresses each cyclotomic factor as a finite signed binomial product up to sign.
Cancel common factors first if necessary.
On the probability circle the radial real logarithm has Fourier coefficients \(-r^j/(2j)\) at both \(\pm j\) for \(j>0\), with zero constant.
Square summability gives convergence in \(L^2\) as \(r\uparrow1\), and the pointwise limit away from zero identifies \(f\) almost everywhere.
Thus \(\|f\|_1\le\|f\|_2<\infty\), and the logarithmic singularities of the finite sum do not affect any identity.

Dilation by \(m\) moves the harmonic \(j\) to \(mj\).
Consequently \(b_n=-2\widehat G(n)=\sum_{d\mid n}a_{n/d}/d\) at \(n>0\).
Convolving the weights \(1/d\) and \(\mu_{\rm M}(d)/d\) gives \(n^{-1}\sum_{d\mid n}\mu_{\rm M}(d)=\mathbf1_{n=1}\).
This recovers every coordinate, so the boundary logarithm determines the presentation up to the scalar sign allowed here.
For a fixed quotient its value at zero fixes that sign.
The empty presentation gives \(H=W=0\) and satisfies (1) separately.
Common dilation preserves the norms and makes even a singleton index arbitrarily large.

For \(m_0=\min S\), \(1\le |a_{m_0}|=|b_{m_0}|\le2H\).
Each coordinate contributes to \(b\) a list of norm \(|a_m|(\sum_{j\ge1}j^{-2})^{1/2}\le2|a_m|\).
For fixed \(n\) the indices \(n/d\) are distinct, so the inverse tail beyond \(64t^2\) costs at most
\[
  \|b\|_{\ell^2}(64t^2)^{-1/2}\le W/(4t)\le A/4.
\]
The remaining terms cost at most \(2H(1+\log(64t^2))\).
Taking the maximum and absorbing gives \(A\ll H\ell\) and \(W\le tA\).
In the forward sum each fixed \(d\le t\) contributes norm \(\|a\|_{\ell^2}/d\le A\sqrt t/d\).
The remaining harmonics for each \(m\) cost at most \(|a_m|/\sqrt t\) in sequence norm.
Thus \(\|b\|_{\ell^2}\le A\sqrt t(1+\log t)+W/\sqrt t\).
Reality and zero mean give \(\|G\|_2^2=\|b\|_{\ell^2}^2/2\), proving (2) also for \(t=1\).

### Simultaneous projections and overlapping failures

For [v134](../../claims/Yin_C_G0147_v134.md#divisibility), the average \(V_b\) over inverse images of multiplication by \(b\) contracts \(L^1\) by change of variables.
Writing \(g=(b,m)\), the \(b/g\) distinct roots in the product occur \(g\) times each, giving \(V_b f(m\cdot)=(g/b)f((m/g)\cdot)\).
For \(v_p(m)<e\), the two terms in \(V_{p^e}-p^{-1}V_{p^{e-1}}\) cancel, including at \(e-1\).
Otherwise they give \((I-D_p/p)f((m/p^e)\cdot)\).
The geometric inverse has norm at most \((1-1/p)^{-1}\), hence the cost is at most \((p+1)/(p-1)\) per distinct prime, regardless of \(e\).
Dividing by one prime power leaves all other tested valuations intact.
After iteration \(D_dG_d\) restores exactly the selected original summands isometrically, including the empty selection and \(d=1\).

I checked [Kedlaya, Theorem 4, p. 3](../../literature/pdf/Ked07.pdf#page=3) against [the source unit](../literature/Ked07/Yin_U001.md#siegel-walfisz).
Modulus one, class one, \(A=3\) and \(\epsilon=1\) give the asserted prime count.
It implies \(p_h\ll(h+1)^2\) for the \(h\)-th prime by comparing \(\pi((h+1)^2)\) with \(h\) for large \(h\).
Partial summation gives \(\sum_{p\le x}1/p=\log\log x+O(1)\), since the error integrates against \(du/u^2\) to a bounded quantity.
The decreasing cost is maximal on the first \(h\) primes and its logarithm there is \(\sum_{p\le p_h}(2/p+O(p^{-2}))\).
Thus the product is \(O(\log^2(2+h))\), also for the empty product.
Likewise \(\prod_{p\le y}(1+1/p)\ll\log(2y)\) for \(y\ge2\).

Each private witness has failure set exactly \(\{i\}\), so \(r\le t\).
The event selecting \(m\) is \(C(m)\subseteq J\), of probability \(x^{|C(m)|}\) if \(C(m)\subseteq I\) and zero otherwise.
This includes the constant term at \(x=0\).
Every realization is one simultaneous projection of cost \(O(\ell^2)\), whence the same uniform \(L^1\) estimate for the expectation.
For \(D=\lceil10\log_2(2t)\rceil\), deleting degrees above \(D\) costs at most \((2t)^{-10}W\|f\|_1\ll H\) on \([0,1/2]\) and preserves the derivative at zero.
After \(x=(1-\cos\theta)/4\), the degree is at most \(D\) and each cosine coefficient has norm at most twice the supremum norm in \(L^1\).
Since \(x'(0)=0\) and \(x''(0)=1/4\), bounding the second derivative costs \(O(H\ell^2\sum_{k\le D}k^2)=O(H\ell^5)\).
This bounds every subset sum of the singleton failure blocks, and taking a difference bounds every signed sum.

For \(X=\sum_i\varepsilon_i G_i\) at a regular point and \(s^2=\sum_i G_i^2\), the second and fourth moments over independent fair signs are \(s^2\) and \(3s^4-2\sum_i G_i^4\).
The inequality \(\|X\|_2^3\le\|X\|_1\|X\|_4^2\) over signs gives \(\mathbb E|X|\ge s/\sqrt3\), including \(s=0\).
Integrating gives \((\sum_i\|G_i\|_1^2)^{1/2}\le\int s\ll H\ell^5\).
Each block has norm at least \(1/2\) by its own least frequency.
Squaring proves (3), with \(r=0\) immediate.
The extension of v134 concerns the allowed overlaps, with a weaker dependence on size than v134 obtains for disjoint failures.

### Uniform Fourier error

For bounded \(t\), (2) gives \(W\ll H\) with the fixed threshold absorbed.
If \(H>\ell\), then \(\log(2+W)\ll \ell+\log(2+H)\ll 1+H\).
In the remaining range \(y=\ell^{20}\) is large and \(\log(2y)\ll L\).
All dilations preserve probability Haar measure, so the two operator norm bounds for \(-2\prod_{p\le y}(I-D_p/p)\) are at most \(2\prod_{p\le y}(1+1/p)\).
This gives (4).

For a fixed \(m\), the coefficient at \(n=md>0\) after filtering is
\[
  \frac{a_m}{d}\sum_{h\mid (d,\prod_{p\le y}p)}\mu_{\rm M}(h).
\]
Thus it is the harmonic multiplier \(d\) that must avoid small primes, even when \(m\) shares factors with the filter.
This proves (5), with the same coefficients by reflection at negative frequencies and zero constant.
For each \(n>0\) the terms with \(d>t^3\) have absolute sum at most \(W/t^3\).
Among contributing \(1<d\le t^3\), take the stated maximal pairwise coprime family.
Choosing \(p_i\mid d_i\) gives distinct primes and
\[
 v_{p_i}(n/d_i)<v_{p_i}(n),\qquad
 v_{p_j}(n/d_i)=v_{p_j}(n)\quad(j\ne i).
\]
These are simultaneous witnesses for the full powers in \(n\), regardless of the exponents in \(d_i\).
Each \(d_i\) has at most \(3\log_2 t\) prime factors without multiplicity.
By (3) the union of **all** their prime factors has size \(O(H^2\ell^{11})\).
Maximality forces every contributing short divisor to meet that union, including the selected divisors themselves.
One representative per divisor alone would not ensure this coverage.

Each prime in the union exceeds \(y\) and costs at most \((1+3\log t)/p\) in reciprocal weight.
Multiplying by \(A\) and adding the tail gives
\[
  O(H\ell/t^2+H^3\ell^{13}/y)
    = O(\ell^2/t^2+\ell^{-4}).
\]
This is uniform in \(n\) and covers an empty family.
A single absolute threshold gives error at most \(1/8\) everywhere.
Integrality then gives magnitude at least \(7/8\) on exactly the \(2t\) signed indices and at most \(1/8\) elsewhere.

### The circle estimate in v208

Write \(N=|S|\) for the number of large coefficients in v208, \(l=\log(2K)\) and \(V=\log(2Ml)\) for its two logarithms.
The Fourier support outside \(S\) may be infinite.
For the optional norm hypothesis take \(c_n=b_n/|b_n|\) on its large set.
Orthogonality gives the stated pairing and \(\|P\|_4^4\le E(S)\) since each contributing ordered quadruple has weight of modulus one.
Interpolation between \(L^1\) and \(L^2\) gives \(\|f\|_{4/3}\le M^{1/2}D^{1/2}N^{1/4}\).
Hence \(E(S)\ge(7/8)^4N^3/(M^2D^2)\), sufficient for \(K=4M^2D^2+2\) since \((7/8)^4>1/4\).

For general \(E(S)\ge N^3/K\), sums below the popularity threshold contribute at most \(N^3/(2K)\).
The remaining sums number at most \(2KN\) and give at least \(N^2/(2K)\) edges because \(r(s)\le N\).
With \(\alpha=1/(2K)\), the random neighborhood has second moment at least \(\alpha^2N^2\).
Every bad ordered pair lies in it with probability below \(\alpha^2/100\).
Thus the selected \(B\) has \(|B|\ge\alpha N/\sqrt2\) and \(b(B)\le|B|^2/50\).
At most \(4b(B)/|B|\le 2|B|/25\) vertices are removed.
For any surviving endpoints the union of their bad partner sets has size at most \(|B|/2\).
This gives at least
\[
 (|B|/2)(\alpha^2N/100)^2\ge\alpha^5N^3/(20000\sqrt2)
\]
walks, with repeated vertices allowed.
From a fixed start each successive edge sum recovers the next vertex, and the alternating sum gives the endpoint difference.
Keeping one pair per difference gives disjoint lists of sum quadruples for different differences.
Therefore \(|A-A|\ll K^9N\) and \(|A|\gg N/K\).

For a nonempty minimizer \(X\subseteq -A\), the part \(X_0+c\) already covered contributes all of \(X_0+A+c\) to the old enlarged union.
The increase after adding \(A\) is at most \(|X+A|-|X_0+A|\le q(|X|-|X_0|)\), also for empty intersection.
Summing and taking \(C=A\) yields \(|A+A|\le |X+A+A|\le q^2|X|\).
Here \(q\le |A-A|/|A|\ll K^{10}\), giving (3) of v208 with \(2\le K_1\ll K^{20}\).
These counts include \(N=1\).

Taking \(J>7\max_{n\in S}|n|\) with \(J\ge1\) retains at least \(6/7\) of each large coefficient under the nonnegative mass-one Fejér kernel.
Reduction modulo a prime \(p_0>4J\) preserves the indices and pair sums without collisions between distinct integer sums.
For this fixed polynomial the normalized transform of \(u\) at \(h\) is \(f_J(-h/p_0)/p_0\).
Its absolute sum tends to \(\|f_J\|_1\le M\) along the primes, while \(\mathbb E_G |u|\le(2J-1)M/p_0\).
Thus one prime gives both bounds in (4), with \(\|u\|_\infty\le M\) and the \(3/4,1/8\) gap.
No bound on diameter or phase is needed.

I checked the [normalization](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) and [regularity inputs](../literature/San20/Yin_U001.md#local-regularity) against Sanders, [arXiv:1610.07092v5](../../literature/pdf/San20--arxiv-v5.pdf), pp. 1, 5–7, 10–15, 22 and 27.
With counting normalized on the finite group, the doubling ratio is unchanged.
Proposition 8.1 gives (5) since \(\log(2K_1)\ll l\) and \(\log(2\log(2K_1))\ll\log(2l)\le V\).
Its density estimate holds for every probability on \(B_1\), including the later reflected measure.
One can take \(p=1+C l\log(2l)/\log 4\) for the constant in (5), so \(4^{-p}\) is strictly below that lower bound and \(p\ll lV\).

For Proposition 7.1, \(d_0=\max(1,\dim B)\) is admissible and \(\delta=\kappa=1/(128M)\) lies in \((0,1]\).
The translated \(L^p\) error is at most \(2M\delta=1/64\).
The increases over \(d_0\) and the old log covering bound are respectively at most
\[
 O(pM^2\log^2(2M)),\qquad
 O(Md_0\log(2Md_0)+pM^3\log^3(2pM^2)).
\]
These follow by substitution into the dimension and difference covering estimates, with fixed factors inside logarithms absorbed.
The supremum covers both translation conventions.
Lemma 4.2 with \(\eta=2\kappa\) gives oscillation at most \(2\kappa M=1/64\) for \(v\) on shifts in \(B'_\kappa\), so (7) follows by the triangle inequality.

At each \(x\) some point in the finite support of \(\nu\) attains error at most \(1/32\).
The resulting alternatives for \(|v(x)|\) are at most \(5/32\) or at least \(23/32\), too far apart for such a shift to cross.
Symmetry and nesting give \(-\operatorname{supp}\nu\subseteq B_1\).
The reflected convolution therefore puts \(x+y\) in \(A\) with probability greater than \(4^{-p}\) for some \(x\).
If \(|v(x)|<1/2\), the error exceeds \(1/4\) there, giving norm greater than \(1/16\) in contradiction with (7).
The high set is proper since convolution by a probability keeps the mean absolute value below \(1/8\).
Any nonzero period generates the whole prime order group, so \(B'_\kappa=\{0\}\).
Lemma 3.8(ii) applied to \(\kappa B'\), followed by (i), gives
\[
 |A|\le\mathcal C^\Delta(A;B'_\kappa)
       \le\mathcal C^\Delta(A;B'_1)(4/\kappa)^{\dim B'}.
\]
Here \(l,V\ge1\), \(d_0\ll l^3V^4\) and \(\log(2Md_0)+\log(2pM^2)\ll V\).
The dimension cost is \(O((d_0+pM^2V^2)V)\), and \(N\ll K|A|\) adds \(O(l)\) to the logarithm.
Combining with the covering cost proves \(\log(2N)\ll Ml^3V^5+M^3lV^4\).
The argument uses the rounding idea on Sanders pp. 43–45 without invoking Lemma 10.2 or assuming its near-integrality hypothesis.

### Substitution, growth and scope

In v209 take \(N=2t\), \(M=CHL\) and \(D=CH\ell^2L\) with an absolute \(C\) large enough for both norms and \(M\ge1\).
The second norm even has \(\sqrt t\) in place of \(\sqrt N\).
Now \(K=4C^4H^4\ell^4L^4+2\), so \(l\ll L\) for \(H\le\ell\).
There is a small point about the powers in (6).
Using only \(V\ll L\) in the first term would give \(HL^9\).
Retaining the definition gives \(V\ll\log(2+H)+\log(2L)\), whence \(V^5\ll H^2+L^3\) for \(H\ge1/2\), \(L\ge1\).
Consequently
\[
 Ml^3V^5\ll HL^4(H^2+L^3),\qquad M^3lV^4\ll H^3L^8 .
\]
This yields exactly the sum in (6) as an upper bound, since \(\ell\le\log(2N)\).
The term \(HL^7\) is absorbed using \(H\ge1/2\).
As \(L\ll1+\log(2+\ell)\), \(L^8\ll\sqrt{\ell}\) uniformly for \(\ell\ge\log2\).
Division and squaring give \(\ell\ll H^6\), hence \(L\ll\log(2+H)\).
Finally \(W\ll tH\ell\) gives \(\log(2+W)\ll\ell+\log(2+H)\), proving (1).
All implied constants are absolute, with no numerical threshold asserted.

The result strengthens [v197](../../claims/Yin_C_G0147_v197.md#endpoint) quantitatively.
That comparison and the motivation from [v143](../../claims/Yin_C_G0147_v143.md#statement) supply no premise.
The two unreduced products obtained by separating signs have coefficient lengths at most \(2^{\sum_{a_m>0}a_m}\) and \(2^{\sum_{a_m<0}|a_m|}\) by submultiplicativity.
The distinction matters because \((1-z^n)/(1-z)\) has \(W=2\) for \(n>1\) and reduced numerator length \(n\).

The closing observation is valid for a polynomial admitting the integral formal expansion, for instance \(P\in1+z\mathbb Z[z]\) as in the [constant-one convention](../../claims/Yin_C_G0147_v198.md#gap).
Successive cancellation at degree \(n\) determines the integer exponent since \((1-z^n)^a=1-az^n+O(z^{2n})\).
A finite identity clears to a polynomial identity, and every binomial factor is nonzero in the open disk.
Thus \(1-2z\), for example, has infinitely many nonzero formal binomial exponents.
I would reject an unconditional existence reading of the final sentence for arbitrary integer polynomials.
The polynomial \(z\) has an interior zero but no such expansion, and removing its monomial leaves the empty product.
Even \(2-3z\) has no integral expansion after scalar normalization because its linear coefficient becomes \(-3/2\).
This qualification affects no step of (1).

### Source completeness and checks inside Sanders’s proofs

I verified the added references in v208.
For the Balog–Szemerédi–Gowers method, [Tao, arXiv:math/0601431v3, Lemma 5.1 and proof of Theorem 5.2, pp. 13–16](../../literature/pdf/Tao08--arxiv-v3.pdf#page=13) gives the neighborhood selection and popular sums with counting measure.
Take both sets equal to \(S\), popular set \(D_0\) and lemma parameters \(2K,2K,1/50\), allowing equality at the good-pair threshold here.
The explicit powers follow from the local counts.
The minimizer argument matches [Petridis, arXiv:1101.3507v3, Proposition 2.1, pp. 5–6](https://arxiv.org/pdf/1101.3507v3#page=5) in additive notation with his \(B=A\).
Minimality over subsets of \(-A\) implies minimality over subsets of \(X\) as required there.
Both arguments are complete locally.
The inspected bibliography now includes Pet12.

I accept the stated Kedlaya and Sanders results at statement and application scope.
In addition, I checked the following points in the source proofs against the original pages after the [v208 review](Yin_R_G1516_v1.md#source-checks-and-limits) drew attention to them.
Here the notation is Sanders's, and the doubling parameter in his §8 is v208's \(K_1\).
For sumset growth I checked [Petridis, Theorem 1.2, p. 2](https://arxiv.org/pdf/1101.3507v3#page=2) with both sets \(A\), giving \(|aA-bA|\le K^{a+b}|A|\) for \(a+b>1\).

* On pp. 25–27 the new approximate annihilator layers are disjoint by nesting.
  Their fractions \(\rho_i\gg\delta\) of the nonzero Fourier mass sum to at most one, so there are \(O(\delta^{-1})\) steps and \(\sum_i\rho_i^2\le1\).
  The accumulated dimension increment is \(O(p\delta^{-2}\log^2(2/\delta))\).
  In (7.6) the exponent for the dilation can use the dimension before dilating, bounded by (7.5).
  At \(\kappa=\delta\) the extra logarithmic cost per step is \(O((d_i+p\rho_i^2\delta^{-2}\log^2(2/\delta))\log(2/\delta))\).
  Summing this and the costs in (iv), using \(d_i\le d+O(p\delta^{-2}\log^2(2/\delta))\), stays within Proposition 7.1.
* On pp. 31–34 put \(u=\log(2K)\) and use \(m_i=s\lceil\log(2K^{2r_{i+1}})/\sqrt{\log(2L_i)}\rceil\).
  The numerator bounds the actual logarithmic ratio in (8.5), while \(|A+S_i|/|A|\le K^{2r_i+1}\) in Proposition 8.8.
  The recurrence \(\log(2L_{i+1})\le\log 2+\sqrt{\log(2L_i)}\) gives \(\log(2L_i)\le6u^{2^{-i}}\) by induction from \(L_0\le K^4\).
  Thus the log loss per step is \(O(s^2r_{i+1}^3u^3)\) and the geometric sum costs \(O(s^2r^3u^3)\).
  At the final step \(r\asymp\log(2u)\) and \(2^{-i}=O(1/r)\), giving \(m\asymp sru\) without a lower bound on actual set growth.
  Even the factor \(K^{6(m^2+1)r}\) for \(3(m^2+1)r(A-A)\) costs \(O(m^3/s)\) in the logarithm.
  With \(s\) sufficiently large and fixed this gives the strict comparison with \(2^{m^3}\) in Corollary 8.6.
* The printed threshold on p. 34 involving \((l+1)X\) does not give the complement bound on p. 35.
  Use \((1-\epsilon)m_G(lX)\) for \(|\widehat{1_{lX}}|\).
  Lemma 5.4 with \((l-1)X,X\) and ratio at most \(3/2\) now gives \(2\sqrt{3\epsilon}\) as the annihilator tolerance.
  Lemma 5.3 gives width \(\sqrt{3\epsilon}/2<1/(512d)\) at \(\epsilon=2^{-18}/d^2\), enough for the final inclusion in (8.6) directly.
  Off this spectrum Parseval bounds the \(2k\)-power sum by \((1-\epsilon)^{2k-2}m_G(lX)^{2k-1}\).
  For \(k=\lceil C d^3\log(2d)\rceil\) with large absolute \(C\) this is at most half the lower bound in (8.7).
  On the spectrum the uniform probability on \(B'_1\) has Fourier modulus at least \(1/2\), giving \(m_G(B'_1)\le8(kl)^d m_G(lX)\) as in (8.8).
  Averaging the log cover costs over \(J+1\) scales for \(J=\lfloor(\log_2 d)/5\rfloor\) costs \(O(d)\) at one scale even for \(J=0\), since \(2^{-5(J+1)}\ge1/(32d)\).
* On pp. 29–30 the cost of passing to \(\lambda B'\) is bounded using \(\dim B'\) before dilation.
  The translates covering \(B'_1+B'_1\) may use \(T-T\) by symmetry.
  The translate \(S=x+X\) with positive \(\mu\)-mass need not lie in \(B''_1\) as the stated Lemma 8.4 would require.
  On p. 37 its only restriction estimate is \(\mu_S*\widetilde{\mu_S}\le\mu(S)^{-2}\mu*\widetilde\mu\), valid by positivity for this \(S\).
  The density has mass one and conjugate norm at most \(\mu(S)^{-2/p}\le e\) for \(p=2+2\log(1/\mu(S))\), so the same Hölder and support argument applies.
  Since \(l+1\le m\), the inclusion needed is \(B_1\subseteq(2r+2)(A-A)\subseteq4r(A-A)\).
  The ratios for \(A+X\) and \(A+4r(A-A)\) to \(A\) are at most \(K^{2r+1}\) and \(K^{8r+1}\).
  The latter gives \(\|1_A*\beta\|_\infty\ge K^{-(8r+1)}\) by total mass and support, of exactly the required order.

These checks resolve the identified source issues for the application.
They do not certify every line of the external proofs.
I find no outstanding attribution or source dependency for this use.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v209 statement](../../claims/Yin_C_G0147_v209.md#statement) | All finite nonempty positive supports, nonzero signed integer exponents, uniform first-moment bound (1), normalization and qualitative comparison. |
| [Finding](#finding) | [v209 elementary bounds](../../claims/Yin_C_G0147_v209.md#sizes) | Both divisor transforms, least frequency, inverse cutoff, forward tails and Parseval in (2). |
| [Finding](#finding) | [v209 witnesses](../../claims/Yin_C_G0147_v209.md#witnesses) | Simultaneous projections, arbitrary overlaps, polynomial truncation, derivative, sign moments and exponent in (3). |
| [Finding](#finding) | [v209 sieve](../../claims/Yin_C_G0147_v209.md#sieve) | Norms (4), coefficient identity (5), maximal coprime family, full prime union and uniform error at every frequency. |
| [Finding](#finding) | [v209 conclusion](../../claims/Yin_C_G0147_v209.md#conclusion) | Signed support, v208 parameters, logarithmic powers in (6), growth inversion, unreduced lengths and qualified formal expansion observation. |
| [Finding](#finding) | [v130 coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Cyclotomic representation, radial Fourier normalization, zero mean, inversion and uniqueness only. |
| [Finding](#finding) | [v134 divisibility](../../claims/Yin_C_G0147_v134.md#divisibility) | Arbitrary prime powers, restored dilation, product bound (3), reciprocal prime sum and disjoint-case comparison. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one with exponent three for both prime estimates. |
| [Finding](#finding) | [v208 circle estimate](../../claims/Yin_C_G0147_v208.md#statement) | General gap and energy bound (2), including the second-norm value of K and arbitrary phases. |
| [Finding](#finding) | [v208 energy](../../claims/Yin_C_G0147_v208.md#energy) | Pairing, fourth moment, graph density, walk counts, minimizer and explicit doubling losses. |
| [Finding](#finding) | [v208 transfer](../../claims/Yin_C_G0147_v208.md#transfer) | Fejér approximation, simultaneous prime choice, algebra norm, mean and coefficient gap. |
| [Finding](#finding) | [v208 regularity](../../claims/Yin_C_G0147_v208.md#regularity) | Sanders parameters, translated approximation, reflected measure, invariant level set, covering and final powers. |
| [Finding](#finding) | [Sanders normalization](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Normalized finite transform and counting on the dual. |
| [Finding](#finding) | [Sanders local estimates](../literature/San20/Yin_U001.md#local-regularity) | Sanders v5, Propositions 8.1 and 7.1, Lemmas 4.2 and 3.8, hypotheses, constants, application and the selected source-proof checks above. |
| [Finding](#finding) | [Sanders rounding](../literature/San20/Yin_U001.md#near-integer-iteration) | Method comparison only, excluding any invocation of Lemma 10.2. |
