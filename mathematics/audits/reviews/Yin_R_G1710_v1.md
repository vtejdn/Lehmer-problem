---
author: Yin
---

# Independent whole-proof review of the interpolation lower bound in C917 v121

## Finding

**I recommend acceptance of (2) and its stated consequences under both hypotheses of (1).**
I found no gap in the argument or unresolved mathematical premise at this scope.
One positive constant and one smallness threshold depending only on \(\alpha,\delta,m\) work for both projections, every allowed \(j\), every integer list, every permitted finite prime set and every complex decomposition.
The starts and interpolating measures can depend on the data.
This finding makes no assessment selection.

At 2026-12-13T09:43 UTC I reached this finding as an independent Codex reviewer for Yin, the human record author.
I checked all 241 lines of the [working candidate](../../claims/Yin_C_G0917_v121.md#statement), SHA-256 `39FF4293C916EC5B057A18B2A7C2E99D95DBA953EAC80EBF0871E4FFA4901E96`.
The supplied integrated base was `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
I took no part in development or repair and had no proposer discussion.
I received the fixed input and review instructions, reconstructed the proof and checked the mathematical premises in the cited texts before consulting their assessment histories and earlier findings.

### Scope, occurrences and linked coefficients

The bound on the number of roots in lines 13–24 concerns only the occurrences reaching \(\alpha g/8\).
The separate mass bound \(\mu\le g^\alpha\) controls the rest.
The maximum supplies at least one retained label, even at \(\alpha=1\), and equality at the depth cutoff is included.
If \(\mu\le Bg\), then for \(g\le B^{-2}\) we have \(\mu\le\sqrt g\) and at most \(16B\) occurrences at depth at least \(g/16\).
No simplicity, irreducibility, degree bound or distinctness after powering is required.
Throughout,
\[
 L e^{\delta L}\le N\le L e^L,\qquad
 4L/g-j<jM\le4L/g .
\]
This gives the claimed shorter original frequency scale uniformly, including \(j=1\).

Write \(D_0(z)=\prod_i(1-\beta_i z)\).
It belongs to \(1+z\mathbb Z[[z]]\).
After division by the previously determined binomials, the negative of the residual coefficient at order \(r\) gives the next integer exponent \(e_r\), since even negative integral powers have integral series and only finitely many factors matter at each order.
In \(-zD_0'/D_0\) the coefficient at \(k\) is both \(t_k\) and \(\sum_{r\mid k}r e_r\).
Thus \(f_k=e_k\) by divisor inversion, using only the recursion of [v22](../../claims/Yin_C_G0917_v22.md#euler).
Conjugation, with every occurrence retained, makes both \(y\) lists and hence \(x\) real.

For \(R=\prod_{p\mid j}p\), expand \(s_b/b=\sum_{d\mid b}y_{b/d}/d\) at \(b=jn/\ell\) for each \(\ell\mid R\).
For \(d\mid jn\), the multiplier on \(y_{jn/d}/d\) in [v120 (3)](../../claims/Yin_C_G0917_v120.md#consequences) is \(\sum_{\ell\mid(d,R)}\mu_{\rm M}(\ell)=\mathbf1_{(d,j)=1}\).
Every surviving \(d\) divides \(n\).
The full prime set of \(j\) enters here, including \(R=1\) for \(j=1\).

For finite corrections I also checked the Fourier interpretation in lines 14 and 32.
On the circle an exterior factor changes the log modulus of its reflected factor by \(\log|\beta|\).
For \(|\gamma|\le1\) the positive coefficient of \(\log|1-\gamma z|\) is \(-\gamma^n/(2n)\) in the stated sign convention.
At equality one may pass radially to the limit since for \(1/2\le r<1\),
\(|1-r e^{\mathrm i t}|^2=(1-r)^2+2r(1-\cos t)\), giving an integrable logarithmic majorant near zero.
Both projections commute with powering and fix the correction bases.
Consequently the reflected list is \(-2/j\) times the positive Fourier coefficients of the log modulus of the [full linked quotient](../../claims/Yin_C_G0917_v112.md#data) built from all the roots, and the angular version uses the direction powers.
Indeed the exponent \(\mu_{\rm M}(\ell)j/\ell\) on the substitution by \(z^\ell\) gives the correction
\[
 \sum_{r\mid n}\frac{r c_r}{n}\sum_{\ell\mid(n/r,R)}\mu_{\rm M}(\ell)
   =\sum_{\substack{d\mid n\\(d,j)=1}}\frac{c_{n/d}}d .
\]
This verifies the sign, the normalization by the whole \(j\) and the empty-prime case.
Factoring \(1-z^r\) into normalized cyclotomic factors and inverting gives exactly the finite signed correction convention.
An infinite integer list needs only its truncation through \(M\) here, with no infinite analytic product assumed.

### Truncation in (3) and the common step

For reflection only the exterior occurrences change.
At power \(b=jn/d\) their differences are \(e^{\mathrm i b\vartheta_i}(e^{b u_i}-e^{-b u_i})\) with \(u_i=g a_i>0\).
The absolute value after division by \(jn\) is at most \(2u_i e^{b u_i}/d\) by integration.
On the full interval \(N\le n\le4N\), either \(a_i<\alpha/8\) or \(d>D\) gives \(b u_i\le\alpha L/2\).
Summing either omission costs at most
\[
 2\mu e^{\alpha L/2}(1+\log(jn))=O(Le^{-\alpha L/2}).
\]
The bound tolerates overlap.
For every root the reflected radius is \(e^{-|\log|\beta_i||}\).
The unit constant term gives \(\sum_i|\log|\beta_i||=2\mu\), so \(1-e^{-x}\le x\) bounds the additional change of \(y_{jn}\) by \(2\mu(1+\log(jn))\), including all interior roots.
Here \(jn\le4Le^L\).
This rederives [v120's arithmetic](../../claims/Yin_C_G0917_v120.md#arithmetic) without using \(\mu\le mg\) or its density theorem.

In [v16's binomial estimate](../../claims/Yin_C_G0917_v16.md#progression) the primes in \((r,2r]\) divide \(\binom{2r}r\le4^r\).
Summing at dyadic \(r\) through the next power of two gives \(\sum_{p\le K}\log p\le2K\log4\).
For the cutoff \(K\), taking \(c_1=\sigma/(8\log4)\) gives \(\log Q\le\sigma L/2\) eventually since \(\log(D!)\) is fixed.
This use of \(c_1\) in line 73 is independent of the first correction exponent in line 26.
With \(B_0=\lceil e^{4\sigma L}\rceil\), two of the multiples from zero to \(B_0^{|E|}\) lie in one box in turns for the tuple \(j\vartheta_i/(2\pi)\).
Their positive difference \(q_0\) gives \(q=Qq_0\) with
\[
 \log q\le(4m+1/2)\sigma L+o(1)<\delta L/4,\qquad
 |\phi_i|\le2\pi Q/B_0\le e^{-3\sigma L}.
\]
The residuals for real labels vanish already before multiplication by \(Q\), since a multiple of \(\pi\) within \(2\pi/B_0<\pi\) of \(2\pi\mathbb Z\) belongs to that lattice.
Conjugate residuals can be opposite.
This single \(q\) works for all starts.

### Analytic phase and the quadratic coefficient

Write \(\lambda_i^+=\lambda_i\).
Since \(qjg\le e^{-3\delta L/4}\),
\[
 \alpha qjg/8\le|\lambda_i|=|\lambda_i^-|
 \le e^{-3\delta L/4}+e^{-3\sigma L}\le e^{-2\sigma L},\qquad
 qH^2/N\le L^{-1}e^{-(3\delta/4-2h)L}\le e^{-\delta L/2}.
\]
Thus \(2\sigma\le B_i\le1+\log(8/\alpha)/L\), with \(B_i\le1\) if \(a_i=1\).
For every integer start \(n\in[N,3N]\) and integer \(0\le s\le H^2\), we have \(N\le n+qs\le M\).
For \(d\le D\), divisibility of \(Q\) by \(d\) gives \(d\mid j(n+qs)\) if and only if \(d\mid jn\), even when \(d\nmid n\).
The original lift before division gives the correct initial phase, and \(Q l_i s/d\) is integral at each required shift.
In particular a negative real label starts with \((-1)^{jn/d}\).
Pairing conjugates and using the vanishing residuals of the real labels makes all Taylor coefficients real.

On the entire disk \(|s|\le R_1=e^{\sigma L}\), \(qR_1/n\le e^{-(3\delta/4-\sigma)L}/L=o(1)\) and \(|\lambda_i^\pm|R_1\le e^{-\sigma L}\).
There is no pole there.
The unshifted exponent is at most \(3L\), so the modulus is \(O_{\alpha,m}(e^{3L})\).
Cauchy's bound followed by the geometric tail at \(H^2/R_1\le e^{-(\sigma-2h)L}\) gives
\(O_{\alpha,m}(\exp((3-(k+1)(\sigma-2h))L))=O_{\alpha,m}(e^{-5L})\).
Together with (3) at the shifted integers this proves (4).

Every slope in \(F\) lies in \([\alpha/8,1]\).
The bounds at \(1,3\) follow respectively from \(B_i\ge2\sigma\) and a maximal-depth label.
The unique \(t_0\) satisfies \(t_0-1\ge4\sigma-2h\) and \(3-t_0\ge2h\), so the whole interval \(I\) is admissible.
The Lipschitz bound gives \(-9h/4\le F(t)\le-7h/4\) there.
Writing \(t=n/N\) gives \(jn=tLe^L\), verifying the \(-\log t-\log L\) in (5).

For either exponent the factor from twice the quadratic coefficient after removing the initial exponential and \(1/(jn)\) is
\[
  (\lambda_i^\pm/d)^2-2(q/n)\lambda_i^\pm/d+2(q/n)^2 .
\]
Since \(q/(n|\lambda_i|)\le8/(\alpha L)\), the last two terms at \(d=1\) cost \(O_{\alpha,m}(1/L)\) after normalization by \(U(n)\).
All three together are \(O_\alpha(|\lambda_i|^2)\).
For every \(d\ge2\) and for every negative exponential the initial modulus divided by \(e^{jnga_i}\) is at most \(e^{-jnga_i/2}\le e^{-\alpha L/16}\).
Summing costs \(O_{\alpha,m}(D e^{-\alpha L/16})\).
The leading divisor has sign \(+1\), giving exactly the sum in (5), even if some terms coincide.

### Uniform mean square at order two

I checked the argument of [v119 (8)](../../claims/Yin_C_G0917_v119.md#phases) on this moving interval directly.
The scale \(jn\asymp L/g\) and fixed order two lie outside its growing-order application.
Let \(S(n)\) be the displayed leading sum in (5).
On any sequence with \(N^{-1}\sum_{n/N\in I}|S(n)|^2\to0\), pass to fixed label indices and simultaneous extended limits of all pairwise scaled differences.
Use \(Njg(a_i-a_l)\) and \(N\theta_{il}\), where \(\theta_{il}\) is the small representative of \(j(\vartheta_i-\vartheta_l)\) modulo \(2\pi\).
For finite limits the angular representatives add exactly eventually, so joint finiteness defines groups.

The logarithm of \(A_i A_l\) is affine minus twice a maximum of affine functions.
The product is unimodal and at most one, giving variation at most two.
For \(N|\theta_{il}|\to\infty\), geometric summation and summation by parts bound the mixed sum by \(O(1/|\theta_{il}|)=o(N)\).
For \(N|\Delta|\to\infty\) with \(\Delta=jg(a_i-a_l)\), bounding the product by the smaller of the two reciprocal amplitude ratios gives
\[
 A_iA_l\le e^{-|n\Delta+2\log(|\lambda_i|/|\lambda_l|)|}.
\]
The two geometric tails sum to at most \(2/(1-e^{-|\Delta|})=o(N)\) regardless of the crossing location.
These estimates exhaust all cross terms between groups.

Some fixed \(l\) on a subsequence maximizes at least \(hN/(4m)\) times since the interval contains \(hN/2+O(1)\) starts.
In its group \(q\theta_{il}=O(q/N)=o(1)\) is congruent to \(\phi_i-\phi_l=o(1)\) modulo \(2\pi\), hence equal eventually.
Thus \(\lambda_i-\lambda_l=O(q/N)\), whereas \(|\lambda_l|\ge\alpha qL/(8N)\).
Let \(z_i=\lim N(jg(a_i-a_l)+\mathrm i\theta_{il})\) in this group.
At those maximizers, division by the unit \(l\)-phase leaves the group sum
\[
 \sum_{i\text{ in group}}(\lambda_i/\lambda_l)^2
    \exp\big(n(jg(a_i-a_l)+\mathrm i\theta_{il})\big)
   =\sum_{i\text{ in group}}e^{z_i n/N}+o(1)
\]
uniformly, since \(n/N\in[1,3]\) and the ratios tend to one.
The entire limiting sum is positive at zero, including exact repetitions and coincidences after powering.
It has finitely many zeros on \([1,3]\).
Finitely many neighborhoods of total length below \(h/(8m)\) lose at most \(hN/(8m)+O(1)\) grid points.
The positive minimum on the complement therefore gives a positive normalized squared norm along this subsequence.
The other group norms are nonnegative and their mixed terms vanish after normalization.
This contradicts the sequence even though the minimum can depend on it.
The bound is consequently uniform for fixed parameters.
If \(\nu>0\) is a uniform lower bound for the normalized mean square, choose \(c_2>0\) with \(c_2^2+m^2c_2<\nu\).
There are at most \(N\) starts eventually, so \(|S|\le m\) forces \(|S(n)|\ge c_2\) at least \(c_2N\) times.

### The product estimate and all linear perturbations

On those starts (5) puts \(\log|[s^2]P_n|\) between \(-9hL/4-\log L+O(1)\) and \(-7hL/4-\log L+O(1)\).
Since \(\log H=hL+o(1)\), this implies the full window \([H^{-3},H^{-1}]\) for the absolute coefficient.
The fixed \(k=\lceil10/\sigma\rceil\) eventually satisfies \(2\le k\le\sqrt{\log H}\).
For \(\rho=2/k^2\in(0,1/2]\), order two alone contributes exactly \(\rho k^2\) in [v115 (1)](../../claims/Yin_C_G0917_v115.md#statement).
Adding \(\xi s\) for any real \(\xi\) preserves the test.
Hence (6) holds with \(c_3=c_\rho h/(2k^2)>0\) eventually, including the supremum.

I checked the quantitative proof of v115 at the required parameters.
Write \(K_0=k(k+1)/2\) and \(\eta=\rho/24\).
Orthogonality bounds each prescribed vector-difference count by \(J_s(X)\) since its additional character has modulus one.
From \(J_k(X)\le X^{2k}\) the defect \(\Delta_k=K_0\) decreases by a factor \(1-1/(2k)\) per increment of \(k\) in \(s\).
Indeed for \(Y=X^{1/k}\ge(2k)^{20}\), the central binomial coefficient at \(b=\lfloor Y/2\rfloor\) is at least \(4^b/(2b+1)\), with each prime contributing at most \(2b\) by the factorial valuations.
Thus \(\pi(Y)\ge Y/(3\log Y)\), and \(\sqrt Y\ge6\log Y\) leaves more than \(2k^3\) primes above \(\sqrt Y\).
At most \(k^2(k-1)\) divide the nonzero difference product of \(k\) distinct entries by its bound \(X^{k(k-1)/2}\).
The cover costs at most \((1+2k^3(s+k)^k)^2\) by the triangle inequality for count vectors.
The class with fewer than \(k\) values costs at most \(k^{2(s+k)}X^{2k-2}\), within the inductive power since \(2s-K_0+\Delta_s\) starts at \(2k\) and increases.

In every other class convexity and the common residue choice cost \(p^{2s}\).
Translation preserves the equations, leaving the distinguished congruences modulo \(p^r\) for \(1\le r\le k\).
Their extensions modulo \(p^k\) number at most \(p^{k(k-1)/2}\).
Since \(p>k\), Newton's identities fix the residues up to \(k!\) orders.
The digit matrix has determinant \(\pm k!\prod_{i<l}(y_l-y_i)\), a unit by distinctness.
Higher terms at digit \(b\ge1\) vanish modulo \(p^{b+1}\) since \(2b\ge b+1\), giving unique lifts even for a zero residue.
The representative count is at most \((2X/p^k)^k\) since \(p^k\le X\).
Dividing the remaining variables by \(p\) and translating their common interval gives a prescribed difference on length at most \(\lceil X/p\rceil\).
With at most \(X^k\) first tuples the resulting exponent of \(p\) is \(2s+k(k-1)/2-k^2-(2s-K_0+\Delta_s)=-\Delta_s\).
Use \(p\ge X^{1/(2k)}\).
The ceiling, cover and multiplicities cost \(\exp(O_\eta(k^2\log(2k)))\) per step.
The trivial small-\(Y\) cost \((2k)^{20kK_0}\) enters only once by taking the maximum.
After \(\lceil2k\log(1/\eta)\rceil\) steps, \(s\ll_\eta k^2\), \(\Delta_s\le\eta k^2\) and (2) of v115 follows.

Both convexity steps use probability weights, first on the outer variable and then on differences with weights \(R(w)/H^{2s}\).
Expansion gives \(H^{-4s}\) at moment \(4s^2\).
For fixed \(w\) the inner sum is an even absolute power, so the first multiplicity may be replaced by \(J_s(H)\) throughout its box.
The second replacement follows after geometric summation and absolute values.
For the quadratic factor set \(V=sH^2\) and \(a=|[s^2]P_n|\).
Grouping by nearest integer gives \(O(1+Va)\) groups with spacing \(a\) on each side, charging the first point by \(2V+1\) even at an exact hit.
The ratio to the trivial square is \(O(a+\log(2V)/V+\log(2V)/(aV^2))=O_k(H^{-1}\log H)\le H^{-2/3}\).
All other factors may use their trivial bounds.
The box power \(H^{2K_0}\) cancels the normalized mean value power \(H^{-2K_0}\).
The remaining exponent \(2\eta k^2-2/3=-1/2\) leaves at most \(-1/4\) after fixed losses for large \(H\).
Taking the \(4s^2\)-th root verifies an exponential saving in \(L\) independent of all the uncontrolled coefficients.

### Interpolation and the exponential measure

If no common \(c\) and threshold worked, choosing both below \(1/r\) for successive \(r\) would give the three vanishing quantities of lines 167–173 with all other data allowed to vary.
For each prefix a polynomial density with coefficients \((n/l)v_n\) is feasible.
At \(n=l\) variation dominates \(|v_l|\), and taking approximate minimizers separately gives the triangle inequality by addition and homogeneity by scaling.
Averaging a measure with the pushforward of its conjugate by \(t\mapsto-t\) takes the real part of each coefficient without increasing variation.
The errors satisfy \(|\operatorname{Re}w_b|\le |w_b|\).
We may therefore work with real \(v,w\), separate measures of variation at most \(W_M(v)+1=o(L)\), and \(\max|v_b|\le W_M(v)+1\).

The sum of reciprocal divisor sums through \(3N\) is at most \(3N\sum_{d\ge1}d^{-2}\le6N\).
Thus \(C=12/c_2\) leaves at least \(c_2N/2\) starts satisfying (6).
Here the divisors are those of the **cofactor**.
Every nonzero Möbius term through \(K\) has squarefree \(d\mid Q\), so its divisibility test on \(n+qs\) agrees with that on \(n\).
Nonsquarefree terms are omitted before indexing.
For \(l_d=\lfloor4N/d\rfloor\), the integer \((n+qs)/d\) lies in \([1,l_d]\), with \(l_d\le M\).
Replacing \(l_d d/(n+qs)\) by \(l_d d/n\) costs at most \(4qH^2/N\) in the prefactor.
The summed error is at most \(4C(W_M(v)+1)qH^2/N=o(1)\).

In particular (7) uses the single measure for each start
\[
 \sigma_n^*=\sum_{\substack{d\mid n,\ d\le K\\(d,j)=1,\ \mu_{\rm M}(d)\ne0}}
  \frac{\mu_{\rm M}(d)l_d}{n}
  (t\mapsto(q/d)t)_*\big(\mathrm e(-(n/d)t)\,\sigma_{l_d}\big).
\]
Both multipliers \(n/d,q/d\) are integers.
Modulation preserves variation, pushforward cannot increase it and \(l_d/n\le4/d\).
The resulting variation is at most \(4C(W_M(v)+1)=o(L)\).
Convolution multiplies coefficients and has submultiplicative variation by integration against the product measures.
The exponential series with initial mass \(\delta_0\) thus converges absolutely in variation, has coefficient \(\mathrm e(\widehat{\sigma_n^*}(s))\) and costs at most \(\exp(o(L))\) uniformly.
Integrating (6) with \(\xi=-t\) against this measure bounds (8) by \(\exp(-c_3L+o(L))\).
This step needs no reality of its Fourier coefficients.

### Inversion, omissions and the contradiction

Convolving \(\mathbf1_{(d,j)=1}/d\) with \(\mathbf1_{(d,j)=1}\mu_{\rm M}(d)/d\) at \(r\) gives
\[
 \frac{\mathbf1_{(r,j)=1}}r\sum_{d\mid r}\mu_{\rm M}(d)=\mathbf1_{r=1}
\]
by expansion over subsets of the prime divisors.
This verifies (9) with \(+c_l\).
At included \(l\), every divisor remains included, so substitution of \(v+w\) is valid there.
At most \(4N\sum_{p\in\mathcal S}1/p=o(N)\) indices are excluded, independently of any overlap with the primes of \(j\).

After absolute values the two parts of \(B_l\) may be summed even over excluded indices.
For fixed \(b=l/d\) the column \(N/b\le d\le4N/b\) has at most \(4N/b\) entries of weight at most \(b/N\).
The error therefore costs at most \(4\sum_{b\le M}|w_b|=o(N)\).
The discarded \(v\) terms cost at most \(4N\max_{b\le M}|v_b|/K=o(N)\) since \(K\sim c_1 L\).
For each ordered pair \((a,b)\) the translation by the same \(qab\) is injective into \([N,4N]\) on these starts.
Consequently (4), (7) and (9) may be used without any loss from repeated products.
On included outputs (4) and (9) give \(|\mathrm e(P_n(ab)+V_n(ab))-1|\le2\pi B_l+o(1)\) by the real exponential difference bound.
On excluded outputs the same absolute difference is at most two because \(P_n(ab),V_n(ab)\) are real.
Its mean over starts is \(o(1)\) uniformly in the pair.
For real \(V\) and complex \(z\),
\[
 |\mathrm e(z)-\mathrm e(V)|\le2\pi |z-V|e^{2\pi|z-V|}.
\]
Thus (7) preserves this conclusion even for the complex coefficients.
The joint mean of the exponentials tends to one, whereas (8) bounds its modulus by \(o(1)\).
This proves (2).

Taking \(w=0\) gives the claimed uniform lower bound.
With a common bound on the octave \(\ell^p\) norms, summing over disjoint halved intervals from \(M\) costs \(O(\log(2M))\) for \(p=1\) and \(O_p(M^{1-1/p})\) for fixed \(p>1\), both \(o(N)\).
The title describes a lower bound only.
Index one is always retained, and \(|x_1|=|y_j+c_1|\) in the correction notation can be arbitrarily large.
The proof gives no uniform constants when the number reaching the cutoff is unbounded or when \(\alpha\) or \(\delta\) decreases to zero.
It supplies neither an unrestricted upper bound on the interpolation norm nor existence of a sequence with \(g\to0\).
The [G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract) asks for a positive uniform gap or arbitrarily small positive measures and remains outside this finding.

### Prior evidence and source completeness

After the independent checks I compared the relevant decisions, findings and bindings.
The proof prefixes of v105, v115 and v119 of lengths 17,534, 9,969 and 12,588 bytes match the respective digests in [R1689](Yin_R_G1689_v1.md#finding), [R1704](Yin_R_G1704_v1.md#finding) and [R1708](Yin_R_G1708_v1.md#finding).
Only the prefix norm, polynomial estimate and indicated arguments for boxes and phase groups enter here.
The current v120 lines 1–195 have SHA-256 `6B88EECAAE0281447FA8D14EAE27A10B14682C523916CD9C91CE24B4C5DF4B37`, different from the input of [R1709](Yin_R_G1709_v1.md#finding).
Current line 44 gives the implication in the direction identified there.
Neither direction is needed here.
I checked the current definitions, trace comparison and linked identities directly, including their extension beyond the total-count hypothesis.
I compared the primorial, integer recursion, Fourier signs and full correction with [R1450](Yin_R_G1450_v1.md#finding), [R1522](Yin_R_G1522_v1.md#finding), [R1483](Yin_R_G1483_v1.md#finding), [R1701](Yin_R_G1701_v1.md#finding) and [R1703](Yin_R_G1703_v1.md#finding).
The proper-subset objection in R1703 does not apply to a separate projection after the full correction.
I found no circular use of a density, rounding or interpolation conclusion.

I found the source evidence adequate for these uses.
I checked and accept [Sha23, Theorem 6.30, p. 53](../../literature/pdf/Sha23.pdf#page=53) for the pole-free closed disk and [Theorem 7.16, p. 69](../../literature/pdf/Sha23.pdf#page=69) for the nonzero entire group sum on the connected plane.
[Keh25, Theorem 1.40 and Remark 1.42, pp. 11–12](../../literature/pdf/Keh25.pdf#page=11) apply to the zero-extended octave lists and their indicators, including the direct \(p=1\) bound.
I accept these standard statements at application scope.

I checked the simultaneous Dirichlet statement on [EPF26, PDF p. 8](../../literature/pdf/EPF26.pdf#page=8) in turns with parameter \(B_0\) before multiplication by \(Q\).
The binomial calculation gives the needed Chebyshev bound directly, also implied by [Ked07, Theorem 4, p. 3](../literature/Ked07/Yin_U001.md#siegel-walfisz) at modulus one since \(\sum_{p\le K}\log p\le\psi(K;1,1)\).
I checked [MV25, §24.1, (24.3) and Lemma 24.2(b), pp. 43–44](../../literature/pdf/MV25.pdf#page=51) for Newton's identities modulo \(p>k\), with \(q=k,\ u=1\) there.
I also checked [Lemma 24.4 and Theorem 24.5, pp. 45–46](../../literature/pdf/MV25.pdf#page=53) for the distinct residues and the mean value comparison with \(x=X,\ r=s/k\).
Its defect \(k^2(1-1/k)^r/2\) is at most \(\eta k^2\) at the indicated step count.
For the Korobov comparison I used the [source inspection in R1704](Yin_R_G1704_v1.md#finding) of KMS22, arXiv:2001.03380v4, Lemma 2.5 on pp. 6–7 and reference 12 on p. 28, with unit weights, length \(H\) and moment \(s\).
For the signed quadratic coefficient of absolute value \(a\), take denominator \(\lfloor1/a\rfloor\) and numerator equal to the sign of the coefficient, giving error at most the inverse square of that denominator.
Denominator one suffices elsewhere.
These comparisons supply attribution, with the estimates proved locally.
I did not re-audit full external proofs, determine priority or perform proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v121 statement](../../claims/Yin_C_G0917_v121.md#statement) | All hypotheses and conclusions in lines 5–54, (1)–(2), both projections, multiplicities, scale, common constants, arbitrary linked corrections, deletions, decompositions and octave example. |
| [Finding](#finding) | [v121 phase](../../claims/Yin_C_G0917_v121.md#phases) | Both truncations and angular transfer in (3), common step, divisibility, lifts, radii, reality and uniform Taylor remainder in (4). |
| [Finding](#finding) | [v121 quadratic coefficient](../../claims/Yin_C_G0917_v121.md#quadratic) | Entire interval selection, normalization and losses in (5), group compactness, proportion, degree and weight, uniform real twists in (6). |
| [Finding](#finding) | [v121 interpolation](../../claims/Yin_C_G0917_v121.md#interpolation) | Contradiction quantifiers, real reduction, divisor selection, independent cutoffs, prefactors, pushforwards, (7), exponential measure and uniform cancellation in (8). |
| [Finding](#finding) | [v121 inversion](../../claims/Yin_C_G0917_v121.md#inversion) | Restricted inverse and integrality in (9), all omissions, both error sums, injectivity, complex replacement, final contradiction and limitations. |
| [Finding](#finding) | [v120 statement](../../claims/Yin_C_G0917_v120.md#statement) | Unit polynomial, roots, traces and coordinate definitions with the count and mass hypotheses replaced by v121 (1). |
| [Finding](#finding) | [v120 arithmetic](../../claims/Yin_C_G0917_v120.md#arithmetic) | Euler exponents, exterior differences and angular comparison with total displacement twice the mass, independently verified for unrestricted total count. |
| [Finding](#finding) | [v120 multiples](../../claims/Yin_C_G0917_v120.md#multiples) | Formula (2), full divisors of the original index and angle lifts only, with the new cutoff checked separately. |
| [Finding](#finding) | [v120 linked lists](../../claims/Yin_C_G0917_v120.md#consequences) | Lines 114–131, (3), signs, all primes of the dilation, both Fourier conventions and finite versus arbitrary lists. |
| [Finding](#finding) | [v119 progression](../../claims/Yin_C_G0917_v119.md#progression) | Box construction (3) and analytic shift mechanism (4) with the larger multiple and new scales verified in v121. |
| [Finding](#finding) | [v119 phases](../../claims/Yin_C_G0917_v119.md#phases) | Mean square argument of (8) rechecked for order two, positive occurrences, possible coincidences and the moving interval. |
| [Finding](#finding) | [v115 estimate](../../claims/Yin_C_G0917_v115.md#statement) | Real product estimate (1) at fixed degree and weight two, every linear coefficient and quantitative dependence. |
| [Finding](#finding) | [v115 mean values](../../claims/Yin_C_G0917_v115.md#mean) | Prescribed differences, defect, prime supply, cover and energy at the required parameters. |
| [Finding](#finding) | [v115 residue count](../../claims/Yin_C_G0917_v115.md#lifting) | Residue split, lifts, free interval, scaling and accumulated constants for (2). |
| [Finding](#finding) | [v115 product averages](../../claims/Yin_C_G0917_v115.md#shifts) | Both moments, positivity, (3), geometric saving including the two quadratic endpoints and final root. |
| [Finding](#finding) | [v16 prime product](../../claims/Yin_C_G0917_v16.md#progression) | Dyadic binomial estimate at line 78 and the convolution exponential comparison at lines 108–110 only. |
| [Finding](#finding) | [v22 Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursion and uniqueness at lines 173–179 for the reversal. |
| [Finding](#finding) | [v105 norm](../../claims/Yin_C_G0917_v105.md#measure) | Definition (1), Fourier sign, feasibility, endpoint and separate infima only. |
| [Finding](#finding) | [v112 products](../../claims/Yin_C_G0917_v112.md#data) | Powered factors and all substitutions of (1) in the linked interpretation extended to the full input list. |
| [Finding](#finding) | [v112 prefix](../../claims/Yin_C_G0917_v112.md#prefix) | Sign, normalization and restricted divisor convention in (8) only. |
| [Finding](#finding) | [v114 rounding](../../claims/Yin_C_G0917_v114.md#rounding) | Full prime set and normalization of the reflected coefficient, without imposing rounding on v121. |
| [Finding](#finding) | [v114 energy](../../claims/Yin_C_G0917_v114.md#energy) | Divisor restriction for the coefficient in (4) only. |
| [Finding](#finding) | [C909 v7 coefficients](../../claims/Yin_C_G0909_v7.md#coefficients) | Reflection, radial projection, harmonic divisor kernels and boundary Fourier conventions. |
