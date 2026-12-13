---
author: Yin
---

# Independent whole-proof review of cyclotomic corrections and integral similarity in C0917 v167

## Finding

**I recommend acceptance of (1)–(4), the sufficient implication and the bounds on every conjugator and on the exhibited correction, at the stated scopes.**
I found no mathematical gap or unresolved necessary source input.
The existence of the required approximations for shrinking minima remains open.
This finding makes no adoption or Task decision.

At 2026-12-13T13:09 UTC I reached this finding as an independent Codex reviewer for Yin, the human record author.
I took no part in development or repair.
I received the fixed input and review assignment without proposer discussion, defense or a prior verdict.
I examined all 217 lines of [C0917 v167](../../claims/Yin_C_G0917_v167.md#statement), 12,326 bytes, SHA-256 `5C01C1AA5605A42F0A758693517FA134520DC7F3268B25C5798A28B9E302BCAE`.
The digest identifies the working candidate separately from the supplied integrated base `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
I formed my findings from the candidate and the mathematical inputs before consulting prior project review conclusions.
The resolvent question credited in lines 7–10 serves only as provenance.

### Corrections on the grid (lines 12–81)

Symmetry gives integral coefficients of every full \(F_l\), with leading coefficient \((-1)^d(\prod_\beta\beta)^l\) of modulus one.
All \(d\) factors remain present even at collisions, and each contributes \(l\log^+|\beta|\) to the circle mean.
A grid zero of \(F_l\) for \(l=a,j\) would give \(\beta^{ln}=1\), hence \(\beta^{jn}=1\).
A primitive order \(m\) meets the grid exactly when \(m\mid n\), including order one.
Disjoint primitive root sets give the reduced cost \(\sum_m\varphi(m)|c_m|\) by putting positive exponents in \(B\) and negative ones in \(A\).
For a common factor of degree \(s\) the unreduced cost increases by \(2s\).
The estimates use the actual pair, including empty products.

Coprimality makes \(\sigma\) a permutation, so \(A(z^p),B(z^p)\) stay nonzero there.
The inverse series converges in operator norm with sum of norm bounds \(j^{-1}/(1-1/p)=1/(j-a)\), attained on constants even at \(n=1\).
For \(j=p\) the input is the logarithm of the moduli of the sampled eigenvalues of the transfer.
In general \(X/Y=(F_j/F_a)U^{-j}U(z^p)^a\).
Taking log moduli gives \((jI-a\sigma)e\), with the plus sign on the substituted logarithm.
The triangle and reverse triangle inequalities give exactly \(j+a\) and \(j-a\).
Since \(pa=j\), each degree is \(L=d+jD\) before cancellation.
All substituted correction factors have measure zero, so \(m(X)=j\mu>a\mu=m(Y)\).
Thus \(X-Y\) is nonzero even if its degree drops or it vanishes at zero.

### A uniform error budget (lines 83–102)

The no-torsion hypothesis of [C0147 v52 (2)](../../claims/Yin_C_G0147_v52.md#convex) need not hold here.
I checked the underlying [two errors](../../claims/Yin_C_G0147_v52.md#interpolation) and the restriction to one grid directly.
For a reflected base \(b=r e^{-2\pi i\theta}\), put \(s=1-r\), \(h=1/n\), \(\delta=\|t-\theta\|_{\mathbb R/\mathbb Z}\), \(k(t)=\log|1-b e^{2\pi it}|\) and \(\rho=\log^-|1-b^n|\), where \(\log^- x=\max(0,-\log x)\).
The case \(r=0\) costs zero.
The squared modulus is \(s^2+4r\sin^2(\pi\delta)\), so the modulus lies between \((s+\delta)/2\) and \(s+2\pi\delta\).
For the lower bound use \(s\ge\delta\) when \(r\le1/2\) and \(\sin(\pi\delta)\ge2\delta\) otherwise.

In each partition at most four cells meet \(\delta\le h\), and on them \(\delta\le2h\).
After subtracting \(\log(s+h)\) the positive part is at most \(\log(4\pi)\) and the negative part at most \(\log2+\log^+(h/\delta)\).
The last term integrates to at most \(2h\) over the circle, giving absolute integral below \(6h\) per such cell.
At a sampled endpoint or center \(y\) the centered absolute value is at most \(3+\rho\).
Indeed the modulus is at least \(s\) for \(s\ge h\), and at least \(h|1-b^n|\) for \(s<h\) by the geometric sum at \(y\).
Each near cell therefore costs at most \(h(9+\rho)\) for either error, including the whole circle when \(n=1\).

Elsewhere
\[
 |k''(t)|\le \frac{4\pi^2 r}{s^2+4r\sin^2(\pi\delta)}
                 \le \frac{\pi^2}{4\delta^2}.
\]
There are at most four cells per minimum-distance interval \([qh,(q+1)h)\), \(q\ge1\), by counting the nearest endpoints on the two sides.
The affine error and the centered mean error are bounded by \(h^2/8\) and \(h^2/24\) times the supremum of this derivative, respectively.
Including the cell weight \(h\), the far cost is at most \(h(\pi^2/8)\sum_{q\ge1}q^{-2}<3h\).
Thus \(40h(1+\rho)\) works for each error separately.

For \(W=X,Y\) a sign change for interpolation leaves \(\log|W|\) unchanged.
Reflection adds the constant \(m(W)\), and multiplication of the sampled moduli gives
\[
 \sum_b\log|1-b^n|=\log|\operatorname{Res}(z^n-1,W)|-nm(W).
\]
The nonzero integer resultant and the upper bound \(\log2\) on each positive part give \(\sum_b\rho_b\le L\log2+nm(W)\).
For \(|x-y|\) each Lipschitz weight is one.
Joint affine interpolation followed by convexity assigns each sample weight \(1/n\) and bounds the circle mean from above.
Replacing the samples by their joint centered means and using convexity on the partition bounds the sample mean from above.
Thus a bound for the absolute error in (1) is
\[
 E=40\left((j+a)\mu+2(1+\log2)L/n\right).
\]
Off-grid zeros, even common ones, cause only integrable logarithms, with identities interpreted almost everywhere.

For the original \(X,Y\), \(|X-Y|\le2\max(|X|,|Y|)\).
The log maximum is half the sum of the two logs and their absolute difference.
Substitution of the upper side of (1) gives
\[
 \frac{m(X-Y)}j\le
 \frac{\log2}{j}+\frac{1+1/p}{2}\|e\|_{1,n}
 +\frac{41}{2}(1+1/p)\mu
 +40(1+\log2)\left(\frac d{jn}+\frac Dn\right).
\]
This verifies (2) with absolute constants and no reverse estimate for the difference.

### The divergence input and every prime power (lines 104–120)

The relevant premise is [C0917 v111 (1), (3)](../../claims/Yin_C_G0917_v111.md#statement), including both substitutions and arbitrary degrees.
Its unrestricted pairs include every admissible pair in v167.
For a nontorsion unit minimum all conjugates are nontorsion and \(\mu>0\).
Indeed if \(\mu=0\) the powered monic polynomials have bounded integral coefficients at this fixed degree, so their finite union of roots contains all powers of a nonzero conjugate, forcing torsion.
The admissible set is nonempty even for \(p=2\), since \(n=1,\ A=B=1\) works.

I checked the difference proof of v111 at both specializations.
If the normalized infima in v111 (3) fail to diverge, pass to a subsequence where they are bounded and choose each pair with normalized cost at most its infimum plus one.
There is a further subsequence with \(p\to\infty\) or with \(p\) fixed.
In the first case take \(\mathcal Q=\mathcal L=\{p\}\) and \(b=j\), giving exactly the correction \((A/B)^j(B(z^p)/A(z^p))^a\).
In the second take \(\mathcal Q=\{p\}\), \(\mathcal L=\varnothing\) and \(b=a\to\infty\).
The two products \(A^pB(z^p),B^pA(z^p)\) raised to \(b\) are permitted since primitive preimages split into entire cyclotomic factors.
A bound after division by \(j\) gives one after division by \(b\) with the fixed factor \(p\).
In both cases \(p\le b\) eventually, so \(A_0=1\) suffices.
This includes \(u=1\) in the growing case and \(p=2\) in the fixed case.

For clarity, let \(g_i\) be the integral Euler exponents of \(F_1\) and \(c'_i\) those of \(A/B\) in binomials \(1-z^i\), obtained by successive coefficient removal.
Put \(v_i'=g_{ji}+c'_i\), let \(D_p\) insert zeros off multiples of \(p\), and set \((Jq)_m=\sum_{l\mid m}q_{m/l}/l\).
In the two cases above respectively take
\[
 (K,q)=(I-D_p/p,v')\quad\text{or}\quad (I,(pI-D_p)v').
\]
With \(t_s=\sum_\beta\beta^s=\sum_{i\mid s}i g_i\) by logarithmic differentiation, the trace difference \(t_{jm}-t_{am}\) keeps precisely those divisors \(i\mid jm\) for which \(p\nmid jm/i\), with weight \(i g_i\).
Writing \(l=jm/i\) leaves \(l\mid m\), \(p\nmid l\).
The correction has the same harmonic restriction by substitution.
Consequently \(-[z^m]\log(X/Y)/b=(KJq)_m=x_m+r_m\), with \(x_m=-2\widehat{\log|X/Y|}(m)/b\) and \(r_m\) the signed exterior sum of v111.
Its conjugation-invariant labels have weights \(\pm1/b\), total unweighted depth \((j+a)\mu\le M_0<(\log2)/8\), and each negative base \(\beta^a\) powers to the positive \(\beta^j\).
No injectivity is needed.
Signed depth \((j-a)\mu>0\) leaves a base outside the circle with nonzero signed multiplicity, so \(\sum_{m\ge1}m r_m z^m\) has a pole inside the disk at its reciprocal.
Thus \(r_m\) cannot be bounded, whereas \(x_m\) is bounded at each input.
Finite support of \(q\) would bound \(Jq\) and \(KJq\), contradicting that pole.

Under a putative bound on \(m(X-Y)/b\), fix a rank \(T\) and let \(N\) be its occupied index in \(q\).
The actual Euler list \(bKq\) has at most \(2T\) occupied indices through \(N\).
Hence [v24 (1)](../../claims/Yin_C_G0917_v24.md#statement) and [v26 (2)–(3)](../../claims/Yin_C_G0917_v26.md#reflection) give a real even interpolant of \(x\) through \(2N\) with cost bounded by an absolute multiple of
\[
 \frac{m(X-Y)+(1+M_0)(1+2T)^2+M_0}{b}.
\]
This is at most one fixed \(C_1\) eventually for each fixed \(T\).
The omitted part \(w=(I-K)Jq\) is zero for fixed \(p\).
For growing \(p\), eventually \(p>2\), so through \(2N\) only \(i<N\) can contribute since \(pi\le2N\).
A unit column has squared norm at most \(p^{-2}\sum_{l\ge1}l^{-2}\).
Even reflection and Parseval thus give an interpolating measure for \(w\) of total variation \(O(V/p)\), where \(V=\sum_{i<N}|q_i|\).

Here bounded earlier mass is essential.
Deleting the earlier \(J\)-columns costs \(O(V)\) by the same calculation without \(1/p\).
In [v95 (3)–(4)](../../claims/Yin_C_G0917_v95.md#cutoff) at \(m=N\) with no extra list, shallow terms cost at most \(2M_0b^{-9/10}\) and the retained derivative terms at most \(10M_0/(b\log b)\) before pole clearing.
The multiplier has constant one and boundary modulus at most \(e^{M_0}\).
The residual vanishes below \(N\), so after weighting by \(m/N\) at frequency \(m\) and multiplying by this factor, the coefficient at \(N\) is exactly \(q_N\), bounded by \(O_{M_0}(1+C_1+V)\).
Induction from \(V=0\) bounds the earlier mass for every fixed rank.
Thus \(Jq-r=x+w\) has a common variation bound \(C_1+1\) through \(H=2N\) eventually at each fixed rank.
In [v110 (2)](../../claims/Yin_C_G0917_v110.md#single) take the constants \(A_*,K_*\) for this bound, \(M_0\) and \(A_0=1\).
Choose \(T>K_*\) first, then take \(b\) sufficiently large for that rank with \(\log b\ge2A_*\).
The trimmed endpoint \(H-A_*H/\log b\) includes \(N\), contradicting absolute integer mass at least \(T\).
Only the single-measure implication enters.

Let \(I_j\) denote the infimum of \(m(X-Y)/j\) in v111 (3) and \(Q\) the full cost inside v167 (3).
The explicit bound above and \((1+1/p)/2\le3/4\) imply
\[
 40(1+\log2)\inf Q
 \ \ge\ I_j-\frac{\log2+41M_0/2}{j}.
\]
This proves (3) without attainment, a degree cutoff, distinct powers or any restriction to dyadic periods.

### The sufficient hypothesis (lines 122–126)

If the unrestricted gap fails, take positive log measures tending to zero.
Remove zero roots and factor over the integers.
Scalar content and each leading or nonzero constant coefficient in absolute value are bounded by the total multiplicative measure.
Below \(2\) there is therefore a positive-measure unit factor of no greater measure.
For a degree drop set \(K'=\mathbb Q(\alpha)\), \(L'=\mathbb Q(\alpha^t)\), \(e'=[K':L']>1\), \(\gamma=N_{K'/L'}(\alpha)\) and \(f=[L':\mathbb Q(\gamma)]\).
The norm is a unit.
Over each embedding of \(L'\) all \(e'\) extensions give equal moduli of \(\alpha\), so \(m(\alpha)=f m(\gamma)\) and \(\deg\gamma=\deg\alpha/(e'f)\).
This strictly descending procedure ends at a positive-measure unit preserving degree under every positive power.
Smyth's theorem gives reciprocity at the endpoint once \(m(\alpha)<\log\theta_0\), where \(\theta_0>1\) solves \(\theta_0^3-\theta_0-1=0\).
This is exactly the part of [C0911 v1](../../claims/Yin_C_G0911_v1.md#digits) needed.

For \(p\) odd and \(d/p\ge1\), \(2^{\lceil\log_2(d/p)\rceil}\) is the unique eligible dyadic period in the half-open interval, including \(1\) at \(d=p\).
It is coprime to \(p\) and \(1/2<d/(pn)\le1\).
Along the hypothesized subsequence of each such shrinking family, the same choices must give \(p\to\infty\), \((p+1)\mu\le M_0\) for one fixed strict budget, \(D=O(n)\) and \(\|e\|_{1,n}=O(1)\).
This bounds \(Q\) and contradicts (3).
No existence of those simultaneous choices follows from the descent.

### The weighted permutation and the integral change of basis (lines 128–189)

Evaluation is injective by the degree bound on remainders.
The rational algebra identifies with its image, and after complexification the evaluation matrix divided by \(\sqrt n\) is unitary by character orthogonality.
Thus \(M_T\) has singular values \(|T(\zeta)|\).
Substitution sends monomial index \(i\) to \(pi\bmod n\), so right multiplication by its permutation matrix preserves these singular values.
The weights come from rational operators since denominator multiplication is rational and invertible by nonvanishing.

Both residues \(3,5\bmod8\) are reduced, so the fixed progression theorem permits unbounded \(p\) and arbitrarily many distinct \(\ell_i>p\) after choosing \(p\).
The four primes in each order are distinct.
The resulting primitive sets are disjoint, closed under inversion and disjoint from the simple seed roots \(\lambda^{\pm1}\).
This verifies squarefreeness, integrality, reciprocity, constant one, \(\mu=\log\lambda\) and the degree formula with factor \((17-1)(3-1)=32\).
Since \(\ell_i-1\ge p\), \(d/p>32(p-1)\) and the chosen \(n=2^m\) has \(m\ge4\).
No added order divides \(pn\), and the seed roots are off the circle.

Both residue classes give \(p^2\equiv9\bmod16\).
Starting at valuation three, every squaring adds exactly one because the preceding power is \(1\bmod8\).
Thus \(p^2\) has order \(2^{m-3}\) modulo \(2^m\), filling the subgroup \(1\bmod8\) of that size.
It contains \(17\), so a positive \(r\) exists.
For \(U_i=\Phi_{3\ell_i}\), cancellation at one gives \(1\), and multiplication of its binomial formula on the remaining grid gives \(1\) since all three powers permute those points.
Thus multiplication by \(U_i\) is integral of determinant one, and applying its integral inverse to \(1\) gives \(U_i^{-1}\) in the ring.
The same holds for all its \(\sigma\)-translates.

For a prime \(q\nmid M\), a primitive \(M\)-th root has one \(q\)-th preimage of order \(M\) and \(q-1\) of order \(qM\).
Applying this first at \(17\) gives \(v_i=U_i(z^{17})/U_i(z)=\sigma^r U_i/U_i=\sigma h_i/h_i\) in the cyclic ring by telescoping.
At \(p\) it gives the added factor \(v_i(z^p)/v_i(z)\) and full powered factor \(v_i^{p-1}\), using inversion symmetry and keeping multiplicity.
These uses of v155 and v156 require only coprimality in the product and powering calculations.
Their other periods and size conditions on auxiliary primes play no role.

Writing \(h=\prod_i h_i\), the additional transfer factor is
\[
 \prod_i\frac{v_i^p}{\sigma v_i}
 =\frac{(\sigma h)^{p+1}}{h^p\sigma^2 h}
 =\frac{\sigma D_*}{D_*},\qquad D_*=\frac{h^p}{\sigma h}\in\mathcal R_n^\times .
\]
Hence \(M_{D_*}^{-1}M_{T_0}\sigma M_{D_*}=M_{T_0(\sigma D_*)/D_*}\sigma=M_T\sigma\).
This verifies the direction and integrality of the basis change.
It intertwines all powers on the same grid, preserving their characteristic polynomials.
The similarity concerns the weighted permutations, without asserting similarity of the two multiplication operators alone.

### Expansion and the polynomial correction (lines 191–217)

With the stated Fourier sign the first coefficient of a linear log modulus is \(-b/2\) for the reflected base \(b\).
For a boundary base the radial series converges in \(L^2\) by square summability, with the pointwise limit away from its zero.
The primitive root sum for the three distinct primes is \((-1)^3=-1\) by inclusion and exclusion, so each \(v_i\) contributes \(1/2\) before multiplication by \(p\).
The terms at \(z^p\) have vanishing first coefficient by rotation invariance.
Both reflected seed bases at exponent \(l\) are \(\lambda^{-l}\).
Thus the first coefficient is \(pk/2+\lambda^{-1}-\lambda^{-p}\ge pk/2\).
The circle absolute integral bounds its modulus, so \(H_p(P)\ge(p+1)\mu/2+pk/4\).

For the positive part test \((y-x)_+\) on the logs of \(F_1,F_p\), the same two Lipschitz weights give error at most \(40((p+1)\mu+2(1+\log2)d/n)\).
Its circle mean is \(H_p(P)-\mu\) and its grid mean is \(\eta_n(M_T)\).
Since \(d/n\le p\), a permissible bound is
\[
 \eta_n(M_T)/p\ge k/4-C_*,\qquad C_*=60\log\lambda+80(1+\log2).
\]
On the circle the seed modulus at power \(l\) is \(\lambda^l+\lambda^{-l}-2\operatorname{Re}z\).
At \(l=1\) it lies in \([1,5]\), and at \(l=p\) it lies between \(\lambda^p+\lambda^{-p}-2\ge1\) and \(\lambda^p+\lambda^{-p}+2\le4\lambda^p\).
Thus \(\eta_n(M_{T_0})\le\|\log|T_0|\|_{1,n}\le pL_*\) with \(L_*=\log\lambda+(\log5)/2\).

The maximum of the exterior power norms including order zero equals \(\exp(n\eta_n)\) by singular vector bases.
Submultiplicativity gives subadditivity of \(\eta_n\) in this common dimension.
Inversion subtracts \(n^{-1}\log|\det C|=0\) from \(\eta_n(C)\) for every unimodular \(C\).
Consequently \(2\eta_n(C)\ge pk/4-p(C_*+L_*)\) for every conjugator in (4).

For \(A=1,\ B=\prod_i v_i\), each factor is admissible and \(D=32\sum_i(\ell_i-1)=(d-2)/(p-1)\le pn/(p-1)\le2n\).
The extra factor in \(T\) is precisely \(B^p/(\sigma B)\), giving \((pI-\sigma)e=\log|T_0|\) and \(\|e\|_{1,n}\le pL_* /(p-1)\le2L_*\).
As \(k\to\infty\), the correction cost stays bounded while \(\eta_n(C)/p\) tends uniformly to infinity over the conjugators.
The polynomials \(P\) are reducible and have fixed positive measure, outside the shrinking hypothesis.

### Prior coverage and source completeness

After checking the premises I compared the selected decisions and the applicable earlier findings.
The current v111 proof through line 283 has SHA-256 `9F207159C0D0FCF2885609EE69DA08D4621DBA2F8347F1A27D39F0EF7D2A56F1`.
[R1693](Yin_R_G1693_v1.md#finding) covers both prime regimes and the linked corrections on its earlier byte image.
Its qualification about the earlier mass now appears at line 53 and is justified at lines 242–257 as checked above.
[R1751](Yin_R_G1751_v1.md#finding) checks this later v111 text only for the uncorrected growing-prime use.
I used [R1543](Yin_R_G1543_v1.md#finding), [R1545](Yin_R_G1545_v1.md#finding), [R1648](Yin_R_G1648_v1.md#finding) and [R1692](Yin_R_G1692_v1.md#finding) for the underlying radial, reflection, coefficient and single-measure estimates at their recorded scopes.
The v24 and v26 proof digests through lines 246 and 612 match R1543 and R1545, and v110 through line 211 matches the selected proof digest in R1693.
The v95 locator clarifications do not change the coefficient estimate, and v110's separate-measure clarification concerns a different implication.

I compared [R1304](Yin_R_G1304_v1.md#finding) and R1751 on the two grid errors and the transfer, [R1754](Yin_R_G1754_v1.md#finding) and [R1755](Yin_R_G1755_v1.md#finding) on the unit and powering calculations, and [R1622](Yin_R_G1622_v1.md#finding) on singular values.
I checked the current passages directly, including where the earlier byte images precede attribution edits.
I also compared [R1126](Yin_R_G1126_v1.md#finding) on the reduction and the [R0515 self-review](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) on the norm identity.
I found no circular use.

I found adequate source identification and accept the cited results at the application scopes below.
I inspected the retained passages of Den09 §1, Hay59 (1.2), Bel17 pp. 3 and 6–7, Sut21 Lecture 18 Theorem 18.1, Smy08 pp. 322 and 327–328 and Smy71 p. 169.
The disputed height wording in Den09 is unused.
The fixed-order singular value product bound is identified in v83, and I checked [Kösters and Tikhomirov, arXiv:1506.04436v2, §6.1, Theorem 6.1, p. 30](https://arxiv.org/pdf/1506.04436#page=30) for square matrices.
The exterior power calculation above suffices independently.
I did not re-audit entire external proofs or every underlying project result, perform proof-assistant verification or assess completion of Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v167 statement](../../claims/Yin_C_G0917_v167.md#statement) | Entire claim, full powers, admissibility, (1)–(4) and all qualifications. |
| [Finding](#finding) | [v167 correction](../../claims/Yin_C_G0917_v167.md#correction) | Inverse, orientation of the quotient, linked products, degree after reduction and constants in (1)–(2). |
| [Finding](#finding) | [v167 sampling proof](../../claims/Yin_C_G0917_v167.md#grid) | Both norm bounds, degree, resultant, both interpolation directions and the one-sided difference bound. |
| [Finding](#finding) | [v167 consequence](../../claims/Yin_C_G0917_v167.md#criterion) | All prime powers, uniform infimum (3), dyadic endpoint and the conditional unrestricted implication. |
| [Finding](#finding) | [v167 similarity](../../claims/Yin_C_G0917_v167.md#similarity) | Rational model, integral basis, parameters and all assertions of (4) including powers. |
| [Finding](#finding) | [v167 conjugation](../../claims/Yin_C_G0917_v167.md#units) | Orders, dyadic subgroup, ring units, full multiplicity and direction of the basis change. |
| [Finding](#finding) | [v167 expansion](../../claims/Yin_C_G0917_v167.md#expansion) | First coefficient, sampling loss, seed estimates, every conjugator, degree and error of the correction, and limits. |
| [Finding](#finding) | [v152 definition](../../claims/Yin_C_G0917_v152.md#statement) | Singular expansion with natural logarithms and division by dimension. |
| [Finding](#finding) | [v152 transfer](../../claims/Yin_C_G0917_v152.md#transfer) | Full powers, arithmetic hypotheses and unitary diagonalization in (2). |
| [Finding](#finding) | [v152 grid](../../claims/Yin_C_G0917_v152.md#grid) | (3) on one complete grid with possible torsion elsewhere. |
| [Finding](#finding) | [C0147 v52 kernels](../../claims/Yin_C_G0147_v52.md#interpolation) | Both errors of (1) at rotation one for the entire closed base disk off the grid singularity. |
| [Finding](#finding) | [C0147 v52 tests](../../claims/Yin_C_G0147_v52.md#convex) | Resultant and two convexity arguments of (2) restricted to the admissible grid. |
| [Finding](#finding) | [v111 statement](../../claims/Yin_C_G0917_v111.md#statement) | (1) and (3), fixed strict depth bound, both substitutions and arbitrary correction degrees. |
| [Finding](#finding) | [v111 data](../../claims/Yin_C_G0917_v111.md#data) | First part of (5) with one prime, both choices of the subset and actual pairs. |
| [Finding](#finding) | [v111 list](../../claims/Yin_C_G0917_v111.md#identity) | (7), integral list, harmonic restriction, reflection, power condition and survival of a pole. |
| [Finding](#finding) | [v111 omitted terms](../../claims/Yin_C_G0917_v111.md#missing) | First estimate in (8) through twice the occupied index and the empty subset. |
| [Finding](#finding) | [v111 radial proof](../../claims/Yin_C_G0917_v111.md#radial) | True exponent count, variation, necessary earlier mass induction, common bound and trimmed endpoint. |
| [Finding](#finding) | [v111 specialization](../../claims/Yin_C_G0917_v111.md#prime) | Both subsequence alternatives and return from the smaller normalization to the full exponent. |
| [Finding](#finding) | [v22 recursion](../../claims/Yin_C_G0917_v22.md#euler) | Integral binomial coordinates of a constant-one integral series. |
| [Finding](#finding) | [v24 estimate](../../claims/Yin_C_G0917_v24.md#statement) | Integer case of (1) for the actual pair at an arbitrary occupied rank. |
| [Finding](#finding) | [v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Signs, first coefficient with boundary roots and (3) through twice the radial endpoint. |
| [Finding](#finding) | [C0909 v7 factors](../../claims/Yin_C_G0909_v7.md#coefficients) | Reflected linear-factor Fourier convention only. |
| [Finding](#finding) | [v95 cutoff](../../claims/Yin_C_G0917_v95.md#cutoff) | (3)–(5) with empty additional list and all earlier columns deleted. |
| [Finding](#finding) | [v110 hypotheses](../../claims/Yin_C_G0917_v110.md#statement) | Conjugate labels, unweighted depth and signed weights. |
| [Finding](#finding) | [v110 powers](../../claims/Yin_C_G0917_v110.md#powers) | Singleton prime budget and noninjective assignment for (2). |
| [Finding](#finding) | [v110 one measure](../../claims/Yin_C_G0917_v110.md#single) | Fixed cost, uniform constants and the endpoint in (2). |
| [Finding](#finding) | [C0911 v1 reduction](../../claims/Yin_C_G0911_v1.md#digits) | Only the passage from small positive measure to reciprocal degree-preserving unit minima. |
| [Finding](#finding) | [C0231 v1 descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Unit norm, embedding multiplicities, degree decrease and positivity. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted class and total measure for the sufficient implication only. |
| [Finding](#finding) | [v155 units](../../claims/Yin_C_G0917_v155.md#units) | Two-prime cyclotomic determinant on a coprime grid and the inverse unit. |
| [Finding](#finding) | [v156 powering](../../claims/Yin_C_G0917_v156.md#large) | Factorwise (5), preimage multiplicity, first harmonic and linked cancellation only. |
| [Finding](#finding) | [v83 products](../../claims/Yin_C_G0917_v83.md#matrix-sums) | Exterior norms and subadditivity for square matrices of common dimension. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Probability arclength, integrability and total log measure. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula with boundary roots after removal of any initial monomial. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive orders, degree, factorization, integrality and constant terms. |
| [Finding](#finding) | [Sut21](../literature/Sut21/Yin_U001.md#sut21-u001) | Infinitely many primes in the two fixed reduced classes modulo eight. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root formula and Kronecker's assertion for nonzero irreducible unit minima. |
| [Finding](#finding) | [Smy08 reciprocity](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Section 5.1 (15) at the strict endpoint of descent. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Original theorem for a nonzero nontorsion algebraic integer below the multiplicative threshold. |
