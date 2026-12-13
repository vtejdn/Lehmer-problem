---
author: Yin
---

# Independent review of the analytic first moment and weighted blocks in C147 v212

<a id="finding"></a>
## Whole-proof finding

**I support mathematical adoption of both (2) and (3) under (1), including the shorter-prefix assertion.**
I found no gap in the proof or unresolved mathematical premise.
The source account needs one addition for the homogeneous moment estimate between (5) and (6), identified below.
This finding makes no Claim or Task decision.

At 2026-12-12T21:53 UTC I completed the mathematical review for Yin, the human record author, as a separate Codex reviewer with no role in development or repair and no discussion with the proposer.
I received the fixed candidate, digest and scope without prior verdicts.
I checked the entire [candidate](../../claims/Yin_C_G0147_v212.md#statement), SHA-256 `71E368DF0DAA9E643FD10BE597FE2A4E0773A83CDF9C632CCF7490153EAC2849`, including the two proof sections.
I worked through the argument and the relevant dependency passages and originals before comparing earlier findings.
I then compared the relevant parts of [R1387](Yin_R_G1387_v1.md#finding), [R1472](Yin_R_G1472_v1.md#finding), [R1517](Yin_R_G1517_v1.md#finding), [R1526](Yin_R_G1526_v1.md#finding) and [R1527](Yin_R_G1527_v1.md#finding).
I used those findings for comparison only.

### List, logarithm and cutoff

The hypotheses allow arbitrary complex entries of modulus zero or at least one, regardless of the title's integral application.
With the logarithms zero at the origin, the [v198 product convention](../../claims/Yin_C_G0147_v198.md#gap) gives
\[
 -\log\prod_{h=1}^N(1-z^h)^{a_h}
   =\sum_{h=1}^N a_h\sum_{d\ge1}z^{hd}/d
\]
as germs, defining complex powers by the same branch.
This checks the sign and \(1/d\) in \(J\) without invoking the v198 comparison theorem.
The norm of \(V\) may be infinite, in which case both conclusions are immediate.

At radius \(\xi\), dilation by \(p\) gives the circle integral at radius \(\xi^p\) by invariance of probability measure under \(x\mapsto px\).
Its squared coefficient norm through \(m\) is the original squared norm through \(\lfloor m/p\rfloor\).
Thus the same product \(F(y)=\prod_{p\le y}(1+1/p)\) bounds both operator norms, separately at every prefix.
Writing \(Q_y=\prod_{p\le y}p\), the multiplier on \(a_{n/d}\) in \(K_y Ja\) is
\[
 \frac1d\sum_{s\mid\gcd(d,Q_y)}\mu(s)=\frac{\mathbf1_{\gcd(d,Q_y)=1}}d .
\]
This includes \(d=1\) and does not require \(n/d\) to avoid any primes.
All source indices are at most \(n\).
This verifies (4) and the use of [v210 (13)](../../claims/Yin_C_G0147_v210.md#witnesses) and [v209 (5)](../../claims/Yin_C_G0147_v209.md#sieve) at the level of the cancellation identity.
Here the input is \(Ja\) itself, so there is no real Fourier factor of two, taper or half-interval restriction.

For the product bound I checked [Ked07, Theorem 4, p. 3](../../literature/pdf/Ked07.pdf#page=3) and [its source unit](../literature/Ked07/Yin_U001.md#siegel-walfisz).
I accept the prime count at modulus and class one, \(A=3\), \(\epsilon=1\), at statement and applicability depth.
The notes omit a full proof.
In \(\pi(y)/y+\int_2^y\pi(u)u^{-2}\,du\) the error is bounded since \(\int_2^\infty du/(u\log^3u)<\infty\).
The logarithmic integral main term gives \(\log\log y+O(1)\) by parts.
This verifies the leading coefficient in [v134](../../claims/Yin_C_G0147_v134.md#divisibility), hence \(\log F(y)\le\sum_{p\le y}1/p\) gives the single logarithm used in v210 and v212.

### Finite multiplicative moments and uniform error

Fix \(m\) and take \(X(1)=1\).
Independence and integration in each prime variable give \(\mathbb E[X(u)\overline{X(v)}]=\mathbf1_{u=v}\) for all positive integers supported on primes through \(m\), including products larger than \(m\).
The integers through \(m\) select an orthogonal projection of \(AB\) with coefficients (4).
No independence between \(A\) and \(B\) is required.
For \(s=2q/(q-1)\) one has \(1/s+1/(2q)=1/2\) and
\[
 \|A\|_s\le\|A\|_2^{1-1/q}\|A\|_\infty^{1/q}
 \le t^{1/(2q)}\|a\|_{\ell^2[1,m]} .
\]
Indeed \(\int |A|^s\le\|A\|_\infty^{s-2}\|A\|_2^2\), and summing the at most \(t\) coefficient magnitudes costs at most \(\sqrt t\,\|A\|_2\) by Cauchy–Schwarz and orthogonality.
This proves (5) by Hölder even with zero initial support.

For fixed product \(u\) in \(B_j^q\), assigning the \(jq\) labelled prime occurrences to \(q\) ordered slots covers every admissible ordered tuple.
Repeated primes, the degree constraint and the cutoff can only reduce the count from \(q^{jq}\).
Cauchy–Schwarz in each product class costs at most this factor in the squared norm.
Summing the squared tuple weights then gives exactly \((\sum_{d\ {\rm in}\ B_j}d^{-2})^q\).
The ordered prime expansion of \((\sum_{p>y}p^{-2})^j\) covers that inner sum, including prime powers.
Consequently
\[
 \|B_j\|_{2q}\le q^{j/2}\|B_j\|_2\le(2q/y)^{j/2},
 \qquad \sum_{p>y}p^{-2}\le1/\lfloor y\rfloor\le2/y .
\]
Only finitely many layers occur.
For \(y\ge8q\) the geometric ratio is at most \(1/2\), so their norms sum to at most \(2\sqrt{2q/y}\).
Since \(L\ge\log3>1\), \(2\le q=\lceil L\rceil\le2L\) and \(t^{1/(2q)}\le\sqrt e\).
This proves (6), including \(m=1\) and an empty tail.

For an explicit check of the implied constants, even \(F(y)\le8\log(2y)\) suffices and follows directly.
Give \(d\mid Q_y\) probability \(1/(dF(y))\).
For \(h=\lfloor y\rfloor\ge2\),
\[
 \mathbb E\log d=\sum_{p\le y}\frac{\log p}{p+1}
 \le\sum_{p\le h}\frac{\log p}{p}
 \le\frac{2\log(h!)}h\le 2\log y ,
\]
since the exponent of \(p\) in \(h!\) is at least \(\lfloor h/p\rfloor\ge h/(2p)\).
At least half the mass has \(d\le y^4\), so \(F(y)/2\le\sum_{n\le y^4}1/n\le1+4\log y\), giving the asserted bound.
For \(y=10^7q\), \(\log(2y)\le\log(2L)+\log(2\cdot10^7)\le26\log(2L)\), using \(2\cdot10^7<2^{25}\).
Thus \(F(y)\le M\log(2L)\) with \(M=208\).
The square of the constant in (6) is \(8e/10^7<10^{-4}\).
Taking \(c_0=1/(64M)\) in (1), the identity \(w-a=K_y(v-Ja)+R_y a\) on each prefix gives relative cost at most \(1/64+1/100<1/32\).
This proves (7) simultaneously with the same \(q,y\), without division by a possibly zero prefix norm.
For an initial segment with \(t'\ge1\), \(J\) restricts exactly and \(\log(2\log(2+t'))\) is positive and no larger than the original denominator.
Thus (1) is inherited with the shorter list's parameters.
Arbitrary deletions have no such guarantee.

### One-sided tests and the weighted sum

For each complete block \(D_j\ge1\), \(\sum_{I_j}|a_n|\le b_jD_j\) and \(\sum_{I_j}|a_n|^2=b_jD_j^2\).
These give the asserted two norms of \(P_j\).
The statement about needing only those bounds applies to the damping estimates.
The pairing also uses the specified support and alignment of the coefficients, both supplied by the formula for \(P_j\).

If \(u_s\) are the Fourier coefficients of \(|P_j|\), conjugate symmetry gives \(\Re U_j=|P_j|\) and \(\|U_j\|_2^2=2/b_j-|u_0|^2\).
Poisson smoothing multiplies coefficients by \(\rho^{|s|}\), giving absolute convergence by Cauchy–Schwarz and preserving nonnegative real parts by positivity of the kernel.
The exponential series preserves nonpositive spectrum by uniform convergence for fixed \(\rho<1\).
The smoothed sums converge in \(L^2\) by Parseval.
Integration of the derivative along segments in the right half-plane gives Lipschitz constant one for \(\exp(-z)\), so the exponentials converge in \(L^2\) and each forbidden coefficient remains zero.
This checks the direction used in [v210](../../claims/Yin_C_G0147_v210.md#occupancy) directly.

Writing \(x_j=|P_j|\), the sum of \((1-e^{-x_j})e^{-\sum_{k>j}x_k}\) is \(1-e^{-\sum_jx_j}\le1\).
Concavity on \([0,1]\) gives the supremum bound in (8).
The same Lipschitz estimate gives
\[
 \|P_j(T_j-1)\|_2\le\|T_j-1\|_2
 \le\sum_{k>j}\sqrt{2/b_k}
 \le\sqrt{2/b_j}\sum_{h\ge1}32^{-h}
 =\frac{\sqrt2}{31\sqrt{b_j}} .
\]
The last block has \(T_{r-1}=1\).

Both \(P_jT_j\) and \(P_j(T_j-1)\) have spectrum bounded above by \(m_j\).
For either test \(G\), absolute convergence at \(0<\xi<1\) gives the pairing
\(\sum_{n=1}^{m_j}\xi^n w_n\overline{\widehat G(n)}\).
Analyticity and \(W(0)=0\) remove every nonpositive index.
The limit is termwise in a finite sum, with no boundary convergence assumption and no use of coefficients above \(N\).
Free negative frequencies could contribute because the test need not be analytic.
For example, with two complete blocks, first index one and all remaining indices odd with coefficients one, \(|P_1|\) is nonconstant of period \(1/2\).
Then \(T_0\) has nonconstant modulus and only nonpositive even frequencies, so \(P_0T_0\) has a negative mode.
For a real part the negative coefficients are constrained by symmetry but still enter the pairing.
The inequality \(|\Re V|\le |V|\) goes the wrong way to deduce the [real moment in v211](../../claims/Yin_C_G0147_v211.md#statement) from (2).

Put \(A_j=\|a\|_{\ell^2[1,m_j]}\).
Pairing \(a\) with \(P_j\) gives \(\sum_{I_j}|a_n|^2/(b_jD_j)=D_j\), also for complex phases.
Replacing \(a\) by \(w\) here costs at most \(A_j/(32\sqrt{b_j})\).
The correction pairs with \(w\) itself, whose entire prefix norm, including holes, is at most \(33A_j/32\) by (7).
These are the places where a bound only at \(N\) would not suffice.
The increasing blocks exhaust the occupied prefix through \(m_j\), so \(A_j^2=\sum_{i\le j}b_iD_i^2\).
Thus the total absolute error is bounded by
\[
 \frac{31+33\sqrt2}{992}\sum_{j<r}\frac{A_j}{\sqrt{b_j}}
 \le\frac18\sum_{i\le j<r}32^{i-j}D_i
 \le\frac4{31}\sum_{i<r}D_i .
\]
Here \(31+33\sqrt2<124\), \(A_j\le\sum_{i\le j}32^iD_i\), and the sum over \(j\ge i\) of \(32^{i-j}\) is at most \(32/31\).
This gives more than the claimed half of the main term, uniformly even when a single earlier coefficient dominates.
Taking real parts in the limit and using the radial norm bound yields
\[
 \frac{27}{31}\sum_{j<r}D_j
 \le\frac{M\log(2L)}{1-e^{-1}}\|V\|_{H^1}.
\]
This proves (3) with its exact block normalization.
The block of size one exists, and the next block fails to fit even if there is no remainder.
Hence \(r\ge1\), \(t<\sum_{j=0}^r1024^j\) and \(2+t\le2\cdot1024^r\).
Thus \(L\le r\log2048\) and \(r\le\sum_{j<r}D_j\), verifying (2) with \(c_1=27(1-e^{-1})/(31M\log2048)\).
These are sufficient constants, with no optimality claim.

### Sources and limits of the finding

I checked the following formulations against the cited editions.
The [LR17b unit](../literature/LR17b/Yin_U001.md#lr17b-u001) concerns Theorem 5 and a gcd matrix, and the [JKS24 unit](../literature/JKS24/Yin_U001.md#jks24-u001) concerns Theorem 1.1(i).
Neither supplies the weighted conclusion or replaces the construction checks here.

* [LR17b, arXiv:1408.2334v1, §3, p. 6](../../literature/pdf/LR17b--arxiv.pdf#page=6) explicitly conjugates \(X(m)\) in the orthogonality identity.
  In [§7, pp. 10–11](../../literature/pdf/LR17b--arxiv.pdf#page=10) the split before (12) uses the **largest** prime factor of \(|j|\) above \((\log N)^{2A+2}\).
  Lemma 8 treats \(I=[M_1,M_2]\subseteq[1,N]\) with factor \((\log\log N)^2/(\log N)^{2A}\) on \(\sum_{k\in I}|c(k)|^2\).
  Its left side prints an ordinary square, so it is unsafe to read it literally as a complex absolute square.
  [Lemmas 10–11, pp. 12–13](../../literature/pdf/LR17b--arxiv.pdf#page=12) give a nonnegative majorant and a prime-sum moment, respectively.
  The latter concerns a single prime layer.
  The candidate correctly uses the model and a comparison only, proving the bound for all layers with **every** prime factor large.
* [JKS24, arXiv:2303.10919v2, pp. 10–13](../../literature/pdf/JKS24.pdf#page=10), Lemma 2.6, Notation 2.7 and Lemmas 2.8–2.11, use negative phase blocks, double the positive coefficients of their moduli and damp earlier blocks by later ones with \(0<\eta\le1\).
  The source bound for \(g_{j,k}-1\) is \(\eta\sqrt{2(|I_p|+1)}\,\delta^{-j/2}/(\sqrt\delta-1)\) in interval \(L^2\).
  Here the direction reverses, \(\eta=1\), and exact circle orthogonality replaces the interval estimate.
  The printed \(i\pi\) in the series in Lemma 2.11(1) differs from \(2i\pi\) in Notation 2.7 and on p. 14.
  The candidate consistently uses \(2\pi\).
  For attribution, [p. 5](../../literature/pdf/JKS24.pdf#page=5) credits McGehee, Pigno and Smith with improvements by Stegeman and Yabuta, and [p. 13](../../literature/pdf/JKS24.pdf#page=13) refers the exponential step to McGehee, Pigno and Smith, Lemma on p. 614 of their 1981 paper.
  This historical identification is through JKS24.
* **Attribution missing in v212, lines 94–103.**
  The norm comparison for each homogeneous layer, \(\|B_j\|_{2q}\le q^{j/2}\|B_j\|_2\), is the homogeneous polynomial hypercontractive inequality.
  I checked Andreas Defant and Mieczysław Mastyło, [\(L^p\)-Norms and Mahler’s Measure of Polynomials on the \(n\)-Dimensional Torus](https://link.springer.com/article/10.1007/s00365-015-9319-x), *Constructive Approximation* 44 (2016), 87–101, (12) and Theorem 2.1(ii), also [arXiv:1508.05556v1, pp. 3–4](https://arxiv.org/pdf/1508.05556v1#page=3).
  Take their exponents \(2,2q\), total degree \(j\) and normalized torus on the primes through \(m\).
  Repeated prime powers are allowed.
  The published discussion of (10)–(12) credits Bayart's extension of Weissler's inequality and also identifies earlier work of Beauzamy, Bombieri, Enflo and Montgomery for lower exponent two.
  The local counting proof is complete.
  The citation belongs with that inequality, without attributing (6) or the prefix theorem to those authors.
  The bibliography lacks this Defant–Mastyło entry, so registration and the corresponding citation in the Claim remain for the responsible author.

I checked the external statements and indicated constructions, without a whole-paper proof audit, a priority search or proof-assistant verification.
No theorem of v211 or downstream application is a premise.
The argument establishes an analytic lower bound with a relative error hypothesis on every prefix.
It supplies neither a Mahler gap nor a sequence disproving one under the [unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v212 statement](../../claims/Yin_C_G0147_v212.md#statement) | All hypotheses and assertions (1)–(3), complex entries, arbitrary indices, shorter prefixes and free higher coefficients. |
| [Finding](#finding) | [v212 cutoff and moments](../../claims/Yin_C_G0147_v212.md#rough) | Entire proof of (4)–(7), every prefix, finite multiplicative moments, absolute constants and source qualification. |
| [Finding](#finding) | [v212 tests and conclusion](../../claims/Yin_C_G0147_v212.md#test) | Full damping construction, (8), analytic restriction, weighted errors, all endpoints and both conclusions. |
| [Finding](#finding) | [v198 product](../../claims/Yin_C_G0147_v198.md#gap) | Binomial convention and logarithm through the tested order only. |
| [Finding](#finding) | [v210 cutoff](../../claims/Yin_C_G0147_v210.md#witnesses) | Dilation product and cancellation in (13) as used on positive prefixes. |
| [Finding](#finding) | [v209 cancellation](../../claims/Yin_C_G0147_v209.md#sieve) | Harmonic multiplier in (5) only. |
| [Finding](#finding) | [v134 prime sum](../../claims/Yin_C_G0147_v134.md#divisibility) | Partial summation with leading coefficient one. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one, prime count only. |
| [Finding](#finding) | [v210 damping](../../claims/Yin_C_G0147_v210.md#occupancy) | Reversed Fourier direction and one-sided pairing as adapted in v212. |
| [Finding](#finding) | [LR17b source scope](../literature/LR17b/Yin_U001.md#lr17b-u001) | Distinction from the unit's Theorem 5 application, with the original model and tail comparison checked above. |
| [Finding](#finding) | [JKS24 source scope](../literature/JKS24/Yin_U001.md#jks24-u001) | Distinction from the unit's Theorem 1.1(i), with the original damping construction checked above. |
