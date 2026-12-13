---
author: Yin
---

# Independent review of cancellation for polynomial phases on products

## Finding

**The whole proof of (1) passes at the stated scope.**
At 2026-12-13T09:04 UTC I completed this review as an independent Codex reviewer for Yin, the human record author.
I inspected [Yin_C_G0917_v115](../../claims/Yin_C_G0917_v115.md#statement), SHA256 DCA60B68DE07874486000046EE56827F478710B1CDD0E4EB08033CE237F9074C, including all three proof sections and the closing limitations.
I took no part in development and had no proposer discussion.
I received the fixed candidate and review instructions, reconstructed the estimates and their premises before consulting source findings, then checked the cited passages.
I used no earlier proof verdict.

The argument supports adoption for every fixed \(0<\rho\le 1/2\), all sufficiently large integers \(H\) depending only on \(\rho\), all integers \(2\le k\le\sqrt{\log H}\) and all real coefficient lists meeting the stated weight condition.
There is no unresolved mathematical premise.
The mean value bound and the product estimate are both proved locally, with no earlier Claim, numerical evidence or external uniformity assertion needed.
This finding makes no assessment selection.

### Mean values and the covering argument

With \(k\) fixed during the induction, orthogonality for each integer frequency identifies \(J_s(X)\) with the squared \(\ell^2\) norm of the ordered tuple counts by vector sum.
For a prescribed difference \(d\in\mathbb Z^k\) the extra factor is \(\mathrm e(-\alpha\cdot d)\), so the count is at most \(J_s(X)\).
A nonintegral difference has no solutions.
All expansions are finite.

Write \(E_s=2s-K+\Delta_s\).
The initial estimate is the trivial \(J_k(X)\le X^{2k}\).
Since \(0<\Delta_s\le K\), we have \(2k\le E_s\le 2s\) by the increment \(2k-\Delta_s/(2k)>0\).
For fixed \(0<\eta<1\), put \(n=\lceil 2k\log(1/\eta)\rceil\).
At the last step \(s=k(1+n)\) we have
\[
 \Delta_s\le K e^{-n/(2k)}\le \eta k^2,\qquad
 s\le A_\eta k^2,\qquad A_\eta=1+2\log(1/\eta).
\]
Here \(2k\le k^2\) absorbs both the initial block and the rounding.
This choice works simultaneously for every integer \(X\ge1\).

For \(Y=X^{1/k}\ge(2k)^{20}\), each prime contributes at most \(2m\) to \(\binom{2m}{m}\) with \(m=\lfloor Y/2\rfloor\), since each floor difference at a prime power is zero or one.
The largest of the \(2m+1\) binomial coefficients is central.
Thus \(\pi(Y)\log Y\ge m\log 4-\log(2m+1)\ge Y/3\), using \(m\ge Y/2-1\) and \(Y\ge 2^{40}\).
In this range \(\log Y\le\sqrt Y/6\), so even after removing primes up to \(\sqrt Y\) there are at least \(\sqrt Y>2k^3+1\) available.
At most \(k^2(k-1)\) of the selected primes divide a nonzero product of pairwise differences, by dividing its logarithmic bound \(\binom{k}{2}\log X\) by \(\log X/(2k)\).
Hence every tuple with at least \(k\) distinct entries has suitable distinguished positions and a prime \(p>k\).

The other tuples can be encoded by a padded list of \(k-1\) values and a choice of index at each of \(s+k\) positions.
Squaring the resulting total count gives at most \(k^{2(s+k)}X^{2k-2}\), admissible since \(E_{s+k}\ge2k\).
For the full cover, the sum of the class count vectors dominates the unrestricted count coordinatewise.
There are at most \((s+k)^k\) position choices per prime and one exceptional class, giving at most \(M=1+2k^3(s+k)^k\) classes.
The triangle inequality followed by squaring costs at most \(M^2\) times the largest class energy.
Overlap and pairs belonging to different classes therefore cause no loss beyond that factor.

### Residues, lifting and the induction constant

Fixing the positions and prime leaves \(s\) free variables on each side, so the energy is exactly \(\int |F|^2|f|^{2s}\).
Convexity costs \(p^{2s-1}\) in front of the sum over common residues \(a\), hence \(p^{2s}\) after bounding each term uniformly.
Translation by \(-a\) is invertible on the equalities by binomial expansion, with the constant terms cancelling because both lengths agree.
The free variables now contribute multiples of \(p^j\) in coordinate \(j\).

For fixed \(x\), extending the prescribed sums for \(y-a\) from moduli \(p^j\) to \(p^k\) gives at most \(p^{\sum_j(k-j)}=p^{k(k-1)/2}\) systems.
Modulo \(p\), Newton's identities recover the monic polynomial of the translated entries because \(1,\ldots,k\) are units.
Its distinct roots give at most \(k!\) orders, including when one root is zero.
At level \(l\ge1\) the nonlinear terms in a digit change are divisible by \(p^{2l}\), hence by \(p^{l+1}\).
The linear system modulo \(p\) has determinant \(k!\prod_{i<h}(y_h-y_i)\) up to sign, a unit.
Thus each order contributes just one lift for each prescribed system, with at most \((2X/p^k)^k\) representatives since \(p^k\le X\).

The remaining difference after division in coordinate \(j\) by \(p^j\) is integral by these congruences.
The free entries after translation and division by \(p\) lie in one consecutive interval of length at most \(\lceil X/p\rceil\).
Moving it to start at one transforms the difference by a fixed triangular map with diagonal one, again because both lengths agree.
Enlarging the interval and using the prescribed-difference bound costs at most \(J_s(\lceil X/p\rceil)\).

Counting at most \(X^k\) choices for \(x\) and using \(\lceil X/p\rceil^{E_s}\le 2^{2s}(X/p)^{E_s}\) gives the power \(2k+E_s\) of \(X\) and the following power of \(p\),
\[
 2s+k(k-1)/2-k^2-E_s=-\Delta_s.
\]
The lower bound \(p\ge X^{1/(2k)}\) gives exactly the required defect decrease.
The large-range multiplier can be taken as \(M^2\max\{k^{2(s+k)},k!2^{k+2s}\}\), with logarithm \(O_\eta(k^2\log(2k))\) throughout.
In the small range the trivial bound needs only \(X^{K-\Delta_{s+k}}\le(2k)^{20kK}\).
Each multiplier is at least one, so iterating the maximum charges the small-range threshold only once in addition to the product of \(O_\eta(k)\) multipliers.
This gives (2), including \(X=1\), without an extra power of \(k\) in the logarithmic loss.

### Two averages and real coefficients

Put \(B(w)=H^{-1}\sum_{v=1}^H\mathrm e(\sum_{j=1}^k a_jw_jv^j)\) and \(\mu(w)=H^{-2s}R(w)\).
The weights sum to one because every ordered pair contributes once.
Convexity in the outer \(v\)-average and expansion of the inner \(u\)-moment give
\[
 I^{2s}\le\sum_w\mu(w)B(w)\le\sum_w\mu(w)|B(w)|.
\]
The middle quantity is real nonnegative by its moment representation.
Complex conjugation reverses the phase for real coefficients and eliminates \(a_0\).
A second application of convexity gives \(I^{4s^2}\le\sum_w\mu(w)|B(w)|^{2s}\).
Expanding this moment contributes the second \(H^{-2s}\), giving precisely \(H^{-4s}\) in the double sum.

For every \(w\in\mathbb Z^k\), even outside the support of \(R\), we have
\[
 \sum_{w'}R(w')\,\mathrm e\left(\sum_{j=1}^k a_jw_jw'_j\right)
 =H^{2s}|B(w)|^{2s}\ge0 .
\]
Each \(w_j\) on the support is a difference of two sums in \([s,sH^j]\).
Thus positivity and the prescribed-difference estimate permit replacement of \(R(w)\) by \(J_s(H)\) throughout the box \(|w_j|\le sH^j\).
The argument sums over that box and takes absolute values before bounding \(R(w')\), avoiding a termwise comparison of complex summands.
The box factors, and each geometric sum has modulus at most its length and, off the integers, at most \(1/(2\|a_jw'_j\|)\) by the sine bound.
This proves (3), including all zero frequencies.

For a qualifying order put \(V=sH^j\), \(a=|a_j|>0\).
The points \(ma\) for \(|m|\le V\) meet at most \(2Va+2\) nearest-integer groups.
Assign each tie and each exact hit only once.
On either side of one integer the distances increase by at least \(a\), so the contribution on that side is at most \(2V+1+(1+\log(2V))/(2a)\).
This handles both signs and rational as well as irrational coefficients.
Writing \(D_j\) for the corresponding factor in (3) divided by \((2V+1)^2\), we obtain
\[
 D_j\le C\left(a+\frac{\log(2V)}{V}+\frac{\log(2V)}{aV^2}\right)
 \le C_\rho(\log H)^{3/2} H^{-j/2}\le H^{-j/3}
\]
for sufficiently large \(H\) depending only on \(\rho\).
Indeed \(H^{-3j/2}\le a\le H^{-j/2}\) gives \(1/(aV^2)\le H^{-j/2}/s^2\), while \(s\le A_{\rho/24}k^2\) gives \(\log(2V)=O_\rho(j\log H)\).
The factor \(H^{j/6}\ge H^{1/6}\) absorbs \(C_\rho(\log H)^{3/2}\) for all these orders at once.
Both endpoints are included.
Every other order costs at most the trivial square, even for zero or arbitrarily large coefficients.

With \(\eta=\rho/24\), the \(H^{2K}\) in \(\prod_j(2sH^j+1)^2\le(3s)^{2k}H^{2K}\) cancels the \(H^{-2K}\) from the two normalized mean values.
Since \(\prod_j D_j\le H^{-\rho k^2/3}\), the remaining exponent is at most \((2\eta-\rho/3)k^2=-\rho k^2/4\).
The factor \((3s)^{2k}\) fits in the stated exponential loss, and
\[
 \frac{k\log(2k)}{\log H}\le
 \frac{\log(2\sqrt{\log H})}{\sqrt{\log H}}\longrightarrow0 .
\]
Thus the loss uses at most \(\rho k^2/8\) in the exponent of \(H\), uniformly down to \(k=2\) and including \(\rho=1/2\) for fixed \(\rho\).
Taking the \(4s^2\)-th root yields \(I\le H^{-\rho k^2/(32s^2)}\), allowing \(c_\rho=\rho/(32 A_{\rho/24}^2)\).

### Attribution and limits

I checked the [MV25 author manuscript, §24.1, pp. 41–46](https://personal.science.psu.edu/rcv4/Vol3/Vol3.pdf#page=49).
Its \(J_k(X,b)\) uses \(b=s\) here.
Lemma 24.4 on p. 45 gives precisely the distinct-residue bound for \(p>k\) above and credits Linnik, as do the [notes on p. 75](https://personal.science.psu.edu/rcv4/Vol3/Vol3.pdf#page=83).
For (2) I recommend adding [MV25, Theorem 24.5, p. 46](https://personal.science.psu.edu/rcv4/Vol3/Vol3.pdf#page=54) alongside the candidate's method citation.
For \(x=X\), \(r=1+n\), \(b=kr\) its defect \(\tfrac12 k^2(1-1/k)^r\le\eta k^2\) and logarithmic cost \(Crk^2\log k\) already suffice.
The candidate supplies the required estimates with a different recurrence.

I checked [KMS22, arXiv:2001.03380v4, §2.5, Lemma 2.5, pp. 6–7](https://arxiv.org/pdf/2001.03380#page=6) and [reference 12 on p. 28](https://arxiv.org/pdf/2001.03380#page=28).
Page 6 contains the stated attribution to Korobov's Lemma 3 and the beginning of the weighted variant, whose bound appears on p. 7.
The comparison fits the phase with unit weights, length \(H\), moment parameter \(s\) and \(N_{s,k}(H)=J_s(H)\).
Its rational approximation condition is compatible even with these real coefficients.
For a qualifying order take \(q_j=\lfloor1/|a_j|\rfloor\) and numerator \(\operatorname{sgn}(a_j)\), giving error at most \(q_j^{-2}\).
For every other order a nearest integer with denominator one suffices.
The candidate obtains (3) directly without importing that bound.
Both method attributions are supported.
The additional locator for (2) concerns source precision and leaves the proof verdict unchanged.
I did not audit the external proofs in full, inspect Linnik's or Korobov's original papers, or assess priority.

The conclusion requires the stated total weight, which a single qualifying order can supply only if \(j\ge\rho k^2\).
A lone unrestricted integer coefficient can give \(I=1\).
At \(k\) comparable to \(\sqrt{\log H}\), (1) alone need not force \(I\to0\).
There is no uniform assertion as \(\rho\) decreases to zero.
Producing qualifying Taylor coefficients for an exterior trace and passing to a nonintegrality conclusion remain separate questions.
This review covers neither such an application nor completion of the [unrestricted Lehmer Task](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v115.md#statement) | All quantifiers, coefficient windows and weight, normalization, bound (1), attribution and intended scope. |
| [Finding](#finding) | [Mean value bound](../../claims/Yin_C_G0917_v115.md#mean) | Orthogonality, prescribed differences, induction parameters, prime supply, tuple cover and energy costs for (2). |
| [Finding](#finding) | [Residue count](../../claims/Yin_C_G0917_v115.md#lifting) | Common residue, congruences, lifting, remaining interval, exponent recurrence and accumulated constants for every integer length. |
| [Finding](#finding) | [Product averages](../../claims/Yin_C_G0917_v115.md#shifts) | Both moment expansions, positivity, (3), real coefficient savings, uniform absorption, final root and limitations. |
