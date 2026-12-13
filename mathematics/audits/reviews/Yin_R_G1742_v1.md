---
author: Yin
---

# Independent whole-proof review of exterior quadratic terms at typical primes

## Finding

I found no mathematical gap or unresolved premise in [C0917 v150](../../claims/Yin_C_G0917_v150.md#statement).
The proof supports (2) and the sharper curvature estimate (9) with one common step for the dyadic interval, for every sufficiently small fixed \(\kappa>0\) depending on \(\alpha,m\).
The selected indices and functions may depend on the starting prime.
The source checks below resolve the inputs at the scopes used.
This finding supports adoption of the fixed result and makes no assessment decision.

I reached this finding at 2026-12-13T11:38 UTC as an independent Codex reviewer for Sheng Yin, the human record author.
I checked the entire working candidate, lines 1–242, 13,007 bytes, SHA-256 `01DCCEEC5583208F6C960B511DAE1F8CF7F1EBA04C86CD98F762A5FBF62AA186`.
I had no role in developing the proof and received the fixed input and review instructions without proposer discussion or defenses.
I reconstructed the argument and checked the premises in the mathematical texts, including the prime estimate and its two source statements, before consulting the corresponding assessment histories and project findings.
I then compared the applicable portions of [R0562 v1086](Yin_R_G0562_v1086.md#finding), [R1710](Yin_R_G1710_v1.md#finding) and [R1737](Yin_R_G1737_v1.md#finding) and checked the additional source locators below.

### Data, step and band, lines 10–111

In [v144](../../claims/Yin_C_G0917_v144.md#data) reflection fixes every interior and unit occurrence and sends an exterior occurrence to \(e^{-u_i+\mathrm i\vartheta_i}\).
The [v120 convention](../../claims/Yin_C_G0917_v120.md#statement) divides by the full index \(l\), giving the displayed difference with each multiplicity and Möbius sign.
Only these definitions enter.
The cutoff is now \(\lceil4N\rceil\), exterior arguments are unrestricted, and neither polynomial realization nor integrality enters the proof.
The [quadratic calculation of v121](../../claims/Yin_C_G0917_v121.md#quadratic) supplies a method.
Its restricted multiplier range and its cancellation theorem do not justify a varying prime on this scale.

We have \(\log Y=L+\log G=L+o(L)\).
For \(G\ge1\), \(H=N\to\infty\) and \(\log M=O(1+\log N)=o(H)\).
For \(G<1\), \(H=L\) and \(\log M=\log L+\log(1/G)+O(1)=o(L)\).
Thus \(M<Y\) eventually, including arbitrarily slow divergence of \(N\).

The maximum depth supplies a label in \(E\).
Two multiples in one box give a difference \(1\le b\le B^{|E|}\) with errors below \(1/B\) in turns.
Taking \(q=D!b\) multiplies the integer lifts by \(D!\) and gives residuals of magnitude at most \(2\pi D!/B\).
This is simultaneous Dirichlet approximation, as in [EPFL DISOPT, Lecture 10, p. 8](../../literature/pdf/EPF26.pdf#page=8) with dimension \(|E|\) and parameter \(B\).
The finite box proof supplies the estimate directly.
We have \(\log q\le 4\sigma mL+O_{\alpha,m}(1)<L/4\) eventually, independently of \(p_0\).
The step is even, so every real base has zero residual, including a negative base.
For conjugates the residuals sum to a multiple of \(2\pi\) tending to zero, so they are opposite for any argument lifts.

Since \(qg\le e^{-3L/4}\), we have \(\alpha qg/8\le|\lambda_i|\le e^{-3\sigma L}\) eventually, with \(|\lambda_i|\ge g\) at maximum depth.
These bounds give \(F(1)\le-6\sigma\) and \(F(3)\ge0\).
The slopes lie in \([\alpha/8,1]\), so the crossing is unique, \(t_0-1\ge6\sigma-h\) and \(3-t_0\ge h\).
The Lipschitz bound gives the stated range on \(J\).
Then \(N/2\le N_0\le N\) and \(N/2<n<3N\) imply the required cutoff even after rounding.
In (3), \(np_0u_i=La_it\) and
\[
 \log D_n=LF(t)+\log(n/(gp_0))=LF(t)+\log(tN_0^2/L).
\]
The last logarithm is uniformly \(o(L)\), proving (4).
Integral \(np_0\) and conjugate residuals make \(S_n\) real.

### Prime input and angular separation, lines 113–140

I checked [C0901 v29, (2)](../../claims/Yin_C_G0901_v29.md#prime) including its proof, with its integer parameter \(X=Y_0\) and \(\ell=\log X\).
I accept [Kedlaya, Spring 2007, Theorem 4, p. 3](../../literature/pdf/Ked07.pdf#page=3) and [Vaughan, Mathematika 24 (1977), Theorem 1 (2), p. 136](../../literature/pdf/Vau77.pdf#page=2) at statement and application scope.
The former gives absolute error \(O(X\ell^{-400})\) for the von Mangoldt sum in each reduced class at endpoints in \([X,2X]\), fixing the auxiliary parameter at one.
Proper prime powers cost \(O(\sqrt X\,\ell^2)\), so the total prime weight is asymptotic to \(X\) at modulus one.

At truncation \(3\log\ell\) the Lipschitz bound is \(\ell^3\).
Twice the [Fejér identity in Smyth, §4.1, p. 325](../../literature/pdf/Smy08.pdf#page=4) with \(K=T=\lceil\ell^{12}\rceil\) and angle \(2\pi x\) gives the mass-one kernel.
The geometric sum bounds it by \(O(\min(T,1/(T\|x\|^2)))\), hence the uniform convolution error is \(O(\ell^3\log(2T)/T)\).
The reduced approximants for \(k\theta\) have error at most \(1/(d_k Q)\le d_k^{-2}\) with \(Q=\lfloor X/\ell^{100}\rfloor\).
If all \(d_k\ge\ell^{100}\), Vaughan with one frequency has divisor factor one.
Both denominator terms with the logarithmic loss are \(O(X\ell^{-43})\), and the \(X^{3/4}\) and \(X^{4/5}\) terms with that loss are \(O(X\ell^{-40})\).
After differencing, removing prime powers and normalizing, the \(2T\) modes cost \(O(T(1+\log\ell)\ell^{-40})=o(1)\).
The constant mode is bounded by the integral of the untruncated logarithm.

Otherwise division by \(k\) and reduction give \(\theta=b/r+\beta\) with \(r\le2\ell^{112}<X\) and \(X|\beta|\le2\ell^{100}\).
The variation per class is \(O(\ell^{103})\), so partial summation over the classes costs \(O(\ell^{112+103-400})\) after normalization.
Writing \(v=X\beta\), the interval average is bounded by periodicity for \(|v|\ge1/8\), which includes \(r=1\) by the hypothesis on \(\theta\).
For \(r>1\) and smaller drift, set \(y=bu/r\) in a reduced class.
Either \(\|y+vt\|\ge\|y\|/2\) throughout \([1,2]\) or \(\|y\|\le4|v|\).
In the latter case the level sets above height \(a\) on the interval of length \(|v|\) have length at most \(\min(|v|,2e^{-a})\), giving a mean at most \(O(1)+\log(1/\|y\|)\).
The unit-class mean of this logarithm is at most \(\log(2\pi)\) by \(|\Phi_r(1)|\ge1\).
Finally, for distance below \(z\le\ell^{-3}\), the nearest numerator is coprime to its prime denominator by \(\|\theta\|\ge1/(8X)\).
Spacing \(1/(4X^2)\) in length \(2z/X\) gives at most \(1+8Xz\) primes.
Integration with maximum weight \(O(\ell/X)\) costs \(O(\ell^2/X+\ell^{-2})\) up to the final truncation, including exact hits.

Every discarded prime in that sample contributes at least \(\tfrac12\log N\) to the truncated test since \(\log N=o(\log Y)\), and its weight is \(\gg\log Y/Y\).
Summing over at most \(m^2\) pairs and allowing \(O(1)\) endpoints gives the claimed \(O_m(Y/((\log Y)\log N))\) exceptions.
This is a vanishing fraction of the primes.

For a retained prime and a pair with \(\|\theta\|\ge1/(8Y_0)\), \(N_0\|p_0\theta\|>\sqrt N/2\).
A bounded scaled difference therefore forces the smaller range eventually, where \(p_0\|\theta\|\le2Y/(8Y_0)<1/2\).
Thus \(N_0\|p_0\theta\|=(L/g)\|\theta\|\), proving (5).
Now \(\phi_i-\phi_j\) and \(2\pi q\langle\theta\rangle\) agree modulo \(2\pi\) and both tend to zero.
With bounded \(L(a_i-a_j)\) this gives \(\lambda_i-\lambda_j=O(qg/L)\) and relative error \(O(1/L)\) along the subsequence.
The use of the original angle here is essential because the step multiplies that angle.

### Mean square and uniformity, lines 142–180

After fixing the cardinality and relabelling, there are finitely many scaled pair differences to extract together with \(t_0\).
The circle triangle inequality gives transitivity of bounded angular distance, including wraparound.
Between distinct groups at least one absolute scaled difference tends to infinity.
The product \(A_iA_j\) has concave logarithm, supremum at most one and variation at most two.
Partial summation against the geometric progression bounds the normalized mixed term by \(O(1/(N_0\|p_0\theta\|))\) for diverging angular separation.
For diverging real separation, comparison with the larger numerator in (3) bounds the product by the exponential in line 161.
Its integral and variation bound the normalized grid sum by \(2/|L(a_i-a_j)|+O(1/N_0)\), uniformly in the location of its peak.
Both arguments permit ties and switches of the maximum.

Within a group the exact complex ratio of term \(i\) to its representative \(j\) is
\[
 (\lambda_i/\lambda_j)^2
 \exp\!\left(t\left[L(a_i-a_j)+2\pi\mathrm i N_0\langle p_0\theta\rangle\right]\right).
\]
Here \(n=tN_0\) is integral.
Hence convergence to the stated exponential is uniform at the sample points.
Each limiting sum is entire and takes the positive group size at zero, even for coincident labels.
I checked and accept [Shapiro, Spring 2023, Theorem 7.16, p. 69](../../literature/pdf/Sha23.pdf#page=69) on the connected plane.
Infinitely many zeros in \([1,3]\) would have an accumulation point there and force the sum to vanish identically.

One closed interval of positive length inside the limiting band thus avoids the zeros of every group and lies in the moving band eventually.
At each of its grid points a maximizing label has a representative of amplitude bounded below, since the within-group ratios are uniformly bounded on this subsequence.
The sum of the squared moduli of the group contributions is consequently bounded below on a positive proportion of the grid.
On the rest of the band those squared moduli are nonnegative, and the mixed terms sum to \(o(N_0)\) on the full band.
This contradicts a vanishing normalized mean without assuming pointwise noncancellation between groups.

If no common eventual lower bound existed, one could select failures with mean below \(1/j\), \(L\ge j\), \(G/L\le1/j\) and \(\log^+(1/G)/L\le1/j\), producing exactly such a sequence.
For a resulting lower bound \(0<\delta\le1\), one may take \(c_0=\delta/(4m^2)\).
There are at most \(N_0\) grid points eventually, so at least \((\delta-c_0^2)N_0/m^2\ge c_0N_0\) satisfy (6).

### Approximation and real curvature, lines 182–219

We have \(qR/Y\le\exp((-3/4+h)L+o(L))=o(1)\).
Thus \(w/p_0=1+o(1)\) uniformly even at both real endpoints, and \(nwg=tL(w/p_0)\le4L\) on this band.
Conjugation and integral \(np_0/d\) give real smooth functions, also for negative bases.
For integral shifts the discarded phase is \(2\pi nsl_i/d\in2\pi\mathbb Z\).
At a prime \(p=w\) in the required interval, \(p>M>D\) eventually, so precisely the divisors of \(n\) through \(D\) occur there.
For a shallow occurrence or \(d>D\), \(x=pnu_i/d\le\alpha L/2\).
Using \(e^x-e^{-x}\le2xe^x\) and summing \(1/d\) bounds both omissions together by \(4\mu e^{\alpha L/2}(1+\log(pn))=O(Le^{-\alpha L/2})\).
This handles unrestricted shallow multiplicity and all divisors containing \(p\).

For \(z=n(\pm qu_i+\mathrm i\phi_i)/d\), we have \(R|z|\le RM e^{-3\sigma L}=o(1)\).
Twice differentiating the exponential divided by \(nw\) gives the multiplier \(z^2-2qz/w+2q^2/w^2\).
Since \(q/(wn|\lambda_i|)\le1/(wnu_i)=O_\alpha(1/L)\), the positive \(d=1\) multiplier is \(n^2\lambda_i^2(1+O_\alpha(1/L))\).
The denominator leaves \(n/w\), explaining the factor \(n/p_0\) in \(D_n\).
Every other term has multiplier \(O_\alpha(n^2|\lambda_i|^2)\) and loses at least half the initial exponent \(np_0u_i\ge\alpha L/8\), up to a factor \(1+o(1)\).
Summing over at most \(2mD\) terms gives
\[
 \left|P_n''(s)/D_n-S_n\right|
 \ll_{\alpha,m} L^{-1}+RM e^{-3\sigma L}+qR/Y+e^{-\alpha L/16}.
\]
This is an additive estimate even when \(S_n=0\).
It holds on the whole real interval independently of the arithmetic approximation.

### Spacing and conclusion, lines 221–242

The total divisor weight through \(M\) is \(\sum_{d\le M}\lfloor M/d\rfloor/d\le2M\le10N\) eventually.
A cutoff \(40/c_0\) leaves at least \(c_0N/4\) indices from (6).
Following the maximizer at \(n\) to \(l>n\) gives (8) since \(p_0u_i\ge\alpha G/8\) and \(n/l\le1\).
Choose
\[
 C_0\ge\max\{1,(8/\alpha)\log(1+8m/c_0)\}.
\]
Selecting the least remaining index and deleting all indices at distance below \(C_0\max(1,1/G)\) costs at most \((C_0+1)\max(1,1/G)\) indices per choice.
Since \(N/\max(1,1/G)=H\), every fixed \(0<\kappa\le c_0/(4(C_0+1))\) works, with the floor eventually positive.

By (7) each selected modulus lies between \(c_0D_n/2\) and \(2mD_n\).
For the largest active index \(l\), the \(j\)-th selected predecessor is at distance at least \(jC_0\max(1,1/G)\).
By (8) the entire preceding contribution is at most
\(2mD_l/(e^{\alpha C_0/8}-1)\le c_0D_l/4\).
The triangle inequalities give (9) simultaneously for every sign choice and every real shift.
The range \([-5h/4,-3h/4]\) leaves \(hL/4\) at each end for the uniform \(o(L)\) in (4) and the logarithms of the fixed factors in (9).
This proves both exponential bounds in (2).

### Evidence and limits

I found the source evidence adequate at the identified scopes.
The Dirichlet and Fejér references identify locally justified steps.
The identity theorem and the two prime estimates are accepted at statement scope with the applications checked above.
I did not re-audit the original source proofs or perform proof-assistant verification.
The result asserts existence of a common step, with no uniqueness claim.
No effective threshold, additional primes on an individual progression or cancellation estimate over such primes is asserted.
It establishes the stated approximation and signed curvature under both depth restrictions.
It does not settle the [unrestricted Lehmer contract](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v150 statement](../../claims/Yin_C_G0917_v150.md#statement) | Entire claim, lines 5–67, common step, exceptional set, full quantifiers in (1)–(2) and largest-index assertion (9). |
| [Finding](#finding) | [v150 data](../../claims/Yin_C_G0917_v150.md#data) | Multiplicities, depth and mass, reflection, both growth regimes, errors, cutoffs and choice of indices. |
| [Finding](#finding) | [v150 step](../../claims/Yin_C_G0917_v150.md#step) | Simultaneous approximation, lifts, conjugation, band, normalization and (3)–(4). |
| [Finding](#finding) | [v150 separation](../../claims/Yin_C_G0917_v150.md#good) | Uniform weighted truncation, endpoints, count, (5) and residual alignment for varying starting primes. |
| [Finding](#finding) | [v150 mean square](../../claims/Yin_C_G0917_v150.md#mean) | Both mixed-term bounds, group ratios, moving interval, compactness, uniformity and (6). |
| [Finding](#finding) | [v150 progression](../../claims/Yin_C_G0917_v150.md#phase) | Prime samples, smooth real extension, both truncations, exact derivative, relative scales and uniform additive error in (7). |
| [Finding](#finding) | [v150 thinning](../../claims/Yin_C_G0917_v150.md#spacing) | Divisor cutoff, spacing, size, (8)–(9), all signs and final exponent margins. |
| [Finding](#finding) | [C0901 v29 prime mean](../../claims/Yin_C_G0901_v29.md#prime) | Proof of (2) and prime weights only, with the integer parameter equal to the floor of Y. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4, absolute error at modulus one and over reduced classes for the small denominators. |
| [Finding](#finding) | [Vau77 U001](../literature/Vau77/Yin_U001.md#prime-exponential-sum) | Theorem 1 (2), one frequency, reduced approximants, logarithmic loss and both endpoints. |
| [Finding](#finding) | [v144 data](../../claims/Yin_C_G0917_v144.md#data) | Scale and reflected coefficient definitions with the v150 cutoff and exterior conditions. |
| [Finding](#finding) | [v120 convention](../../claims/Yin_C_G0917_v120.md#statement) | Reflection and full-index Möbius normalization only. |
| [Finding](#finding) | [v121 quadratic term](../../claims/Yin_C_G0917_v121.md#quadratic) | Comparison of the envelope, derivative and grouping method only, with the varying-prime argument checked in v150. |
| [Finding](#finding) | [Sha23 identity theorem](../../literature/pdf/Sha23.pdf#page=69) | Theorem 7.16 applied to the entire limiting group sums on the complex plane. |
