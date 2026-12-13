---
author: Yin
---

# Independent whole-proof review of simultaneous Euler indices and reflected rounding in C0917 v114

<a id="finding"></a>
## Finding on the fixed candidate

**I recommend acceptance of (1)–(6), the Salem obstruction and the two sufficient criteria at their stated mathematical scopes.**
I found no missing premise or incorrect estimate in those arguments.
**Line 9 needs a scope qualification.**
The simultaneous rounding uses the full correction \(C_j\) of v112, namely \(\mathcal L=\mathcal Q\) and \(b=j\) in v111.
I reject a reading that includes all the proper subsets allowed by v111.
The first coefficient already distinguishes these cases, as shown below.
This finding makes no adoption or Task decision.

At 2026-12-13T09:17 UTC I reached this finding as an independent Codex reviewer for Sheng Yin, the human record author.
I took no part in development or repair and received the fixed input and checking instructions without proposer discussion, defense or a prior verdict.
I formed my initial findings from the candidate and the necessary mathematical texts before consulting earlier project review findings.
I then tested the scope of the overview against the more general normalization in v111.
I inspected all 200 lines of [C0917 v114](../../claims/Yin_C_G0917_v114.md#statement), 12,132 bytes, SHA-256 `7196120D8B1E89486ED8643EF1C651CEDEE036F8B457CD0466A50D7525E4DCC6`.
The digest identifies the working input separately from the supplied integrated base `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.

### Which polynomial and which indices

I use total logarithmic Mahler measure \(m=\log M\) with natural logarithms.
For a nonzero integer polynomial with logarithmic measure strictly between zero and \(\log 2\), remove powers of the variable and factor over the integers.
The content has modulus one and each remaining primitive irreducible factor has leading and constant coefficients of modulus one, since each modulus is at most the factor's multiplicative measure.
Additivity gives a positive-measure unit minimum of no greater measure, as in [C0911 v1](../../claims/Yin_C_G0911_v1.md#digits).
A torsion root cannot give that factor.

For the [norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent), if \(K=\mathbb Q(\alpha)\) has degree \(e>1\) over \(F=\mathbb Q(\alpha^a)\), put \(\gamma=N_{K/F}(\alpha)\), \(f=[F:\mathbb Q(\gamma)]\).
This is a unit with \(\gamma^a=(\alpha^a)^e\), hence nontorsion.
All \(e\) extensions of each embedding of \(F\) give the same modulus of \(\alpha\).
Multiplication of these moduli and counting each conjugate of \(\gamma\) \(f\) times give \(m(\gamma)=\mu/f>0\) and degree \(d/(ef)<d\).
Iteration terminates and preserves shrinkage termwise.
This verifies the existence reduction cited in [v25](../../claims/Yin_C_G0917_v25.md#dyadic) without needing reciprocity.
The count concerns the resulting degree-preserving polynomial at each input.
There is no transfer of its indices to the initial polynomial and no separate descent for different vectors.

With all occurrences retained, symmetry gives \(F_k\in1+z\mathbb Z[z]\), of degree \(d\) and measure \(k\mu\) even for colliding powers.
Division by previously determined binomials preserves integral series and the negative of the next residual coefficient gives the next \(f_i\).
Logarithmic differentiation gives \(t_m=\sum_{i\mid m}i f_i\).
Thus the single integral list used throughout belongs to \(F_1\).
Each \(\ell\mid R_0\) divides \(j\), so the substitution exponents in \(C_j\) are integers.
All substituted cyclotomic products have measure zero.
The complete pair has measure sum \(M_j\) and signed difference \(j\mu\prod_{p\mid j}(1-1/p)>0\) by summing the layer measures.

### Quantitative input and simultaneous count, lines 13–61

I checked [v113 (1)–(2)](../../claims/Yin_C_G0917_v113.md#statement) for both uses, including its uniformity in the corrections.
For \(e_n=\mathbf1_{(n,R)=1}(f_{jn}+c_n)\), the projected formal coefficients \(Y_n\) are \(\sum_{v\mid n,\,(v,R)=1}e_{n/v}/v\).
With primitive rotations in [v112](../../claims/Yin_C_G0917_v112.md#rotation), a rotated top base equal to a maximal \(\beta^j\) would give equality of two \(jR\)-th powers.
Full degree at \(jR\) separates the conjugates and the coprime rotation orders leave only the identity subset.
The other layers have smaller maximal modulus and the torsion factors have modulus one.
The surviving pole rules out bounded octave masses of \(e\), since a bound \(B_*\) would imply \(|Y_n|\le2B_*\) by grouping \(2^i\le v<2^{i+1}\) and hence convergence of the rotated derivative inside the disk.

Write \(\delta=LM_j,\ t=\log(1/\delta)\), \(X=\Pi_{\mathcal P}x\) and \(V'=Dd/j+\deg A+\deg B\).
All substituted logarithms with \(\ell>1\) vanish on projection, so this degree counts the correction once.
With \(I_T=(T/2,T]\cap\mathbb N\), at the first octave crossing \(N\) of \(\delta^{-1/4}\), [v109 (1)](../../claims/Yin_C_G0917_v109.md#statement) applies to the signed integer prefix with maximum mass \(A_*>\exp(t/4)\).
For \(t/4>e^{30}\), \(\Psi\) is increasing there and \(\Psi(t)\le4^{1/10}\Psi(t/4)\).
Inverting the omitted harmonics costs \(Q\), since lifting uniformly to \(k\)-th roots at scale \(\lfloor m/k\rfloor\) with mass factor \(k\lfloor m/k\rfloor/m\) implements dilation contractively, using zero for \(k>m\).
The second weight in v113 has equivalent norm by its dyadic partition with prefactors at most \(2^{-i}\).
Thus \(\Psi(t)\ll Q S\) for \(S=W_N^{[2]}(Y)\).

For the tests through \(N\), take zero when \(m<H\), since the projected formal list vanishes through \(m\) regardless of the reflected list.
At \(H\le m\le N\) the reflected extension costs \(O(L\min\{W_m(X),V'/m\})\), since the second weight on a reflected linear factor yields \(n(\gamma^\flat)^n/m^2\) and the sampled positive-part kernel costs \(O(1/m)\) after scaling.
The shallow integrals cost \(O(u)\) at depth \(u\) and each deep summand costs \(1/(2m^2\sinh u)\le u/2\) for \(mu\ge1\).
Hence the exterior cost is \(O(\delta/j)\), while the squared pole-clearing product has distance at most \((e^{4\delta}-1)^{1/2}\) from one in \(L^2\).
Averaging over all roots, including one, restores the prescribed projection.
Deleting entry \(N\) leaves mass at most \(\delta^{-1/4}\) on all earlier octaves and on the crossing octave, since \(I_N\setminus\{N\}\subseteq I_{N-1}\) for \(N>1\).
The column bound \(L\sqrt{i/m}\) at index \(i\) then gives total cost \(O(L(\delta^{-1/4}+|e_N|))\) in quadratic norm.
Multiplying this bound by the distance from one controls the correction by Cauchy–Schwarz, giving
\[
 S\ll L\min\{W_N(X),V'/H\}+\delta/j+L\sqrt\delta\,(\delta^{-1/4}+|e_N|).
\]
The earlier divisor groups give \(|e_N|\le S+\delta^{-1/4}\), including \(N=1\).
Under \(L\le M_j^{-1/8}\), \(L\sqrt\delta\le M_j^{5/16}\) permits absorption and \(L\delta^{1/4}\le M_j^{3/32}\).
Since \(Q\le1+\log_2 L\), both residual terms \(Q(\delta/j+L\delta^{1/4})\) tend uniformly to zero.
This verifies the absolute estimate \(\Psi(t)\ll LQ\min\{W_N(X),V'/H\}\).

In [Ked07, Theorem 4](../literature/Ked07/Yin_U001.md#siegel-walfisz) take modulus and residue one, \(A=3\) and \(\epsilon=1\).
Subtracting at \(2T,T\) gives the stated error and an integral at least \(T/\log(2T)\).
Even the half-open interval \((T,2T]\) therefore supplies more than \(s\) primes eventually.
For each fixed selection, \(s\sim\log T/(40\log 2)\) and \(T/(2s\log(2T))\to\infty\), so both floors are positive eventually.
Uniformly in all vectors,
\[
 \log j\le s a_*\log(2T)\le T/2,\qquad
 D=L=2^s\le T^{1/40},\qquad 0\le\log Q\le s/(T-1)=o(1).
\]
Since \(j\mu\le M_j\le\exp(-T/2+s/T)\) and \(j\ge1\),
\[
 T/2-s/T-\log L\le t\le T .
\]
In particular \(M_j\to0\), \(L\le M_j^{-1/8}\) eventually and \(\Psi(t)\gg T^{1/10}/(\log T)^3\).

For (1) use \(c_1=-f_j\) and no later correction, allowing \(f_j=0\).
Then \(H>1,\ (H,R)=1,\ e_H=f_{jH}\ne0\).
Trace inversion and \(|\beta|\le e^\mu\) give \(j|f_j|\le Dd e^{j\mu}\), so \(jV'\le(1+e^{M_j})Dd\).
Thus \(jH>j\), \((jH)_{\mathcal P}=j\) and \(jH\) is at most an absolute constant times \(dT^{1/20-1/10}(\log T)^3=o(d)\).
Different vectors for this one prime set have different \(\mathcal P\)-parts, so all witnesses are distinct on the same polynomial.
There is no disjointness claim across different prime sets.
The floor in \(a_*\) changes its logarithm by \(o(1)\), giving \(\log a_*=\log T-2\log\log T+O(1)\).
Multiplying by \(s\) gives (2) with error \(O(\log T\log\log T)\) in the exponent.
The largest allowed vector alone has \(\log j\ge s a_*\log T=(1/2+o(1))T\), so the count with logarithm \(O((\log T)^2)\) does not exhaust the available positions.

### Prefix cancellation in the Salem subcase, lines 63–89

The [Smy08 convention](../literature/Smy08/Yin_U003.md#smy08-salem-number) gives \(d\ge4\), the exterior value \(e^\mu\), its inverse and \(d-2\) unit-modulus conjugates.
In fact no power can lower degree here, since the restriction of the exterior embedding to the smaller field would have two extensions giving the same exterior modulus.
The trace estimate itself needs only this conjugate list.
The two limits imply \(d\to\infty\), \(\mu d\to\infty\), and \(j/d\le M_0/(\mu d)=o(1)\).
For fixed \(c>0\), \(n=\lfloor cd/(2j)\rfloor\) lies in \([1,N)\) eventually and \(jn=cd/2+O(j)\).
Thus \(y=\mu jn\) satisfies \(y/\log d\to\infty\).

The sign is fixed by \(-n[z^n]\log F_{j/\ell}=t_{jn/\ell}\).
At each \(\ell\mid R_0\) the trace is \(e^{y/\ell}+O(d)\).
There are \(D\le R_0\le j=o(d)\) terms and every \(\ell>1\) gives at most \(e^{y/2}\) in its exponential part.
The relative error is \(O(d^2e^{-y}+d e^{-y/2})=o(1)\).
Taking the germ logarithm and multiplying by \(j\) forces \(-n[z^n]\log C\) to equal the negative of that signed trace sum.
Each surviving linear factor contributes a signed \(n\)-th power of a root of unity.
The reduced degree sum is therefore at least \((1-o(1))e^y\), whose ratio to \(d\) tends to infinity.
The prefix choice \(c_i=-f_{ji}\) for \(i<N\) in [v112 (8)](../../claims/Yin_C_G0917_v112.md#prefix) kills every required coefficient.
This argument needs no growing-prime assumption, gives no lower bound for a boundary integral by this degree comparison, and assumes the extra Salem growth condition throughout.

### Rounding, support and the limit of line 9

Conjugation makes both lists real.
With the [divisor operators](../../claims/Yin_C_G0909_v7.md#coefficients), \(g=K(s_m/m)_m\) and \(u=K((t_m-s_m)/m)_m\).
The convolution coefficient at divisor \(v\) in \(JK\) is \(v^{-1}\sum_{\ell\mid v}\mu_{\rm M}(\ell)\).
This gives \(s_m/m=(Jg)_m\) and \(g_m+u_m=f_m\).
Translation by any integer commutes with rounding up at ties, so \(\rho(g_m)=\rho(-u_m)\) and \(g_{jn}+c_n^{(j)}=\theta_{jn}\).
Positive and negative half-integers both leave remainder \(-1/2\).
The bound \(|s_m|\le d\) and pairing divisors, counting a square root once, give \(|g_m|\le2d/\sqrt m\).
Consequently \(c_n^{(j)}=0\) for \(jn>16d^2\), with no deletion inferred at equality.
Separating signs gives actual finite products, including the empty product.
This support bound concerns the corrections, with no truncation of \(f,\theta\) or the reflected Fourier series.

A constant-one cyclotomic factor has only fixed bases under reflection and a finite integer binomial list by inversion of the factorization of \(1-z^h\).
It adds that same list to \(g\) and \(f\), leaving \(u,\theta\) unchanged.
This is a statement about padding the list, without requiring the padded polynomial to be a minimum.
For the rational quadratic at line 121, the sum of its roots is \(2+1/q\), so \(g_1-(-u_1)\notin\mathbb Z\) and the two remainders differ.
The dyadic calculations in [v32](../../claims/Yin_C_G0917_v32.md#layer) and [v48](../../claims/Yin_C_G0917_v48.md#exterior) explain the choice of coordinates only.

For the scope issue, denote the normalizing integer of [v111](../../claims/Yin_C_G0917_v111.md#data) by \(b_0=j/h\), where \(h=\prod_{q\in\mathcal Q\setminus\mathcal L}q\).
The first reflected coefficient after dividing by \(b_0\) is \(h g_j+c_1\), since only the unsubstituted correction contributes at one.
For example let \(\alpha\) be the real root of \(X^3-X-1\).
The cubic has no rational root and has discriminant \(-23\), so it is a unit minimum with one real root.
The values at \(1\) and \(4/3\) bracket zero, and the other roots have modulus \(\alpha^{-1/2}\) by their product.
Take \(j=6,\ \mathcal L=\{3\}\), so \(b_0=3,\ h=2\).
The traces at \(1,2,3,6\) are \(0,2,3,5\) by the cubic, giving \(f_6=0\).
With \(r=\alpha^{-1}\), the identities \(\alpha^3=\alpha+1,\ r^3=1-r^2\) give
\[
 6g_6=-(\alpha^6-\alpha^3-\alpha^2+\alpha)+(r^6-r^3-r^2+r)
     =-2\alpha-(1-r)^2 .
\]
Thus \(-1/2<g_6<-1/3\), and (3) gives \(c_1^{(6)}=0\) whereas rounding \(2g_6\) requires \(c_1=1\).
In particular the coefficient with the prescribed correction is \(2g_6\), different from \(w_{6,1}=\theta_6=g_6\).
This example tests only the broader algebraic reading of line 9.
It lies outside the shrinking regime and does not challenge v111 (5).
Lines 94–112 specify the full choice \(h=1\), which is precisely what the following identities use.

### Exact valuations and the projected cost, lines 124–172

For \(n=rb\) as in (4), reflection commutes with powers, and the contribution from \(S_j\) is
\[
 \frac1{jn}\sum_{\ell\mid R}\mu_{\rm M}(\ell)s_{jn/\ell}
  =\sum_{v\mid jn}\frac{g_{jn/v}}v\sum_{\ell\mid(v,R)}\mu_{\rm M}(\ell).
\]
Here \(1/\ell\) comes from writing \(s_{jn/\ell}/(jn)\) as \((Jg)_{jn/\ell}/\ell\).
A surviving \(v\) is exactly a divisor of \(b\), since \(jr\) has all its prime factors in \(\mathcal P\) and \(b\) has none.
For the correction the term at \(\ell\mid(n,R)\) is \(\mu_{\rm M}(\ell)(Jc^{(j)})_{n/\ell}/\ell\) with a plus sign under the negative logarithm.
The same divisor sum leaves \(\sum_{v\mid b} c^{(j)}_{n/v}/v\).
Adding gives \(x_n^{(j)}=w_{jr,b}\), also for \(r=1\) or \(b=1\).
No integrality of a formal \(j\)-th root is needed.

The map \(n\mapsto(k,b)=(jr,b)\) has inverse \(n=(k/j)b\) exactly on the listed \(k\) divisible by \(j\) and cofactors prime to \(R\).
The interval endpoints transform by \(U=jT'\) with the lower endpoint excluded and the upper included.
This proves the second identity of (4) with **one** \(U\) in the sum.
For each positive integer \(m\) the density \(\sum_{n\le m}(n/m)x_n^{(j)}z^n\) realizes all required coefficients.
On probability arclength its quadratic norm bounds the variation of the measure.
Halving \(m\) successively bounds the squared norm by \(\sum_{i\ge0}4^{-i}A(j)=4A(j)/3\).
This proves (4) for separate measures, uniformly over all cutoffs.

The projection prescribes zero at the original positions with \(r>1\).
The other positions have \(k=j\), so the projected octave supremum is exactly \(\sup_U E_j(U)\).
The same construction gives \(\sup_m W_m(\Pi_{\mathcal P}x^{(j)})\le(2/\sqrt3)(\sup_U E_j(U))^{1/2}\).
Use v113 (1) with these rounded products, independently of the first-entry deletion used for (1) of v114.
This use restores full degree at all powers, sufficiently small \(M_j\) and \(L\le M_j^{-1/8}\).
Bounding the minimum by its norm term and squaring proves (5).
For the population range the power of \(T\) is \(2(1/10-1/40)=3/20\) and the denominator is \((\log T)^6\).
The supremum is taken separately for each \(j\).
There is no interchange of a sum with a supremum and no common interval follows.

### Total energy and the remaining implication, lines 174–200

For a single linear factor \(1-\gamma z\), the Fourier coefficient of its log modulus at \(n>0\) is \(-(\gamma^\flat)^n/(2n)\).
Inside the disk this follows from the power series, and on the circle the radial series converges in \(L^2\) by square summability and agrees pointwise off the zero in the limit.
Outside the disk use \(|1-\gamma z|=|\gamma||1-z/\bar\gamma|\) on the circle.
This checks the sign and factor in [v26 (2)](../../claims/Yin_C_G0917_v26.md#reflection) for the signed occurrences, including common factors.
Hence \(|x_n^{(j)}|\le(\deg\mathcal U_j+\deg\mathcal W_j)/(jn)\).
The same bijection over all positive indices gives the convergent series for \(B(j)\), with \(A(j)\le B(j)\).
Its bound here depends on the input.

The real function \(v=j^{-1}\log|\mathcal U_j/\mathcal W_j|\) satisfies \(\widehat v(n)=-x_n^{(j)}/2\) for \(n>0\).
The two frequency signs give \(2B(j)/4=B(j)/2\) for the centered squared norm by Parseval.
The mean is \(\mu\prod_{p\mid j}(1-1/p)>0\) and at most \(M_j/j\).
Thus the polynomial difference is nonzero and the log inequalities can be integrated off the finite zero sets.
Using twice the maximum gives \((\log 2)/j\), half the measure sum divided by \(j\), and \(\|v\|_1/2\).
Bounding this last term by \(M_j/(2j)+\sqrt{B(j)}/(2\sqrt2)\) gives both inequalities in (6).

In v111 (4) take \(\mathcal Q=\mathcal L=\mathcal P,\ R_1=R\le j,\ b_0=j,\ A_0=1\).
The full unweighted depth is \(M_j\le M_0<(\log 2)/8\), and \(j,\min\mathcal P\to\infty\).
I checked both arguments of (5) there.
For each negative exterior occurrence in layer \(\ell\), raising the base to the power \(q\) for any prime \(q\mid\ell\) gives a positive occurrence in layer \(\ell/q\).
The prime budget is \(\log R\le\log j\), and positive signed depth ensures a surviving pole even with collisions.
Thus the integral list \(a_i=f_{ji}+c_i^{(j)}\) has unbounded octave masses, since bounded masses would bound \(Ja\) and the formal coefficients while the exterior terms are unbounded.

* At the first crossing of a fixed mass \(K\) the omitted columns through twice the endpoint have octave norm \(O(K/\sqrt{\min\mathcal P})\), since they start at multiples at least \(\min\mathcal P>2\) and use only earlier entries.
  This cost tends to zero also for the separate weighted tests.
  Given an observed norm bound \(C\), take \(A,K\) from [v110 (3)](../../claims/Yin_C_G0917_v110.md#local) for \(C+1\).
  At the crossing endpoint \(N\) the corrected list satisfies that hypothesis through \(2N\), so \(2N-2AN/\log j\ge N\) eventually contradicts the crossing.
* For a bounded normalized difference and fixed occupied rank \(T_0\) ending at \(N\), the true exponents \(jK_{\mathcal P}a\) occupy at most \(T_0 D\) positions through \(N\).
  Here \(D\le j^{\log 2/\log\min\mathcal P}=j^{o(1)}\).
  The [radial estimate](../../claims/Yin_C_G0917_v24.md#statement) therefore costs \(O((1+T_0D)^2/j)=o(1)\) beyond the bounded difference term after normalization.
  Reflection supplies one real even interpolant through \(2N\) with eventual bound independent of the fixed rank.
  If earlier mass is \(V_0\), restoring missing columns costs \(O(V_0/\sqrt{\min\mathcal P})\) and deleting earlier full columns costs \(O(V_0)\).
  The constant-one multiplier in [v95 (4)](../../claims/Yin_C_G0917_v95.md#cutoff) retains \(a_N\) as the first coefficient, bounding it by \(O(1+V_0)\) at fixed cost.
  Induction bounds earlier mass at each fixed rank, so the restoration cost tends to zero for that rank.
  Now [v110 (2)](../../claims/Yin_C_G0917_v110.md#single) bounds mass through \(N\) by one constant for all fixed ranks with rank-dependent starting thresholds, contradicting a larger fixed rank.

Both infima in v111 (5) allow the particular finite corrections of (3).
Thus bounded \(A(j)\) on such a subsequence contradicts local divergence by (4), and bounded \(B(j)\) contradicts difference divergence by (6).
Either construction would have to work on a subsequence of **every** shrinking degree-preserving family to give the proposed exclusion.
The estimates supply neither construction, prove no existence of shrinking families and leave the [unrestricted alternative](../../tasks/Yin_T_G0002_v1.md#contract) unresolved.

### Source completeness and prior evidence

I found adequate source identification and applicability for the steps used.
I inspected the retained pages of Ked07, Spring 2007, pp. 1 and 3, Smy08, arXiv:math/0701397v2, pp. 322 and 335, and Den09, arXiv:0905.0604v1, §1, pp. 1–2.
I accept Kedlaya's Theorem 4 at statement scope, with no numerical threshold inferred.
Smyth's §8.1 explicitly gives the degree restriction and unique exterior conjugate, with reciprocity giving the inverse.
I used the root formula on p. 322 and Deninger's Haar probability convention, excluding the normalized-height statement.
The Poisson contraction uses the [recorded disk kernel](../literature/ABR01/readme.md#selected-poisson-attribution) of mass one, with pure rotation at radius one.

I compared the following evidence after checking the relevant premises.

* I matched the v112 and v113 proofs as initially read to the SHA-256 digests in [R1701](Yin_R_G1701_v1.md#finding) and [R1702](Yin_R_G1702_v1.md#finding).
  I used their coverage of the projection, first crossing and both quantitative conclusions.
  At 2026-12-13T09:22 UTC I checked the [v112 decision](../../claims/Yin_C_G0917_v112.md#decision-exact-valuation-indices) and [v113 decision](../../claims/Yin_C_G0917_v113.md#decision-interpolation-on-a-valuation-class) added during review.
  The v112 proof through line 207 still matches R1701.
  Restoring just the former sentence in place of v113 lines 263–264 in memory reproduces the 265-line digest of R1702.
  The amended observation is correct since \(|X_n|\le V'/n\) gives a polynomial density of norm at most \(\sum_{n\le m} V'/m=V'\).
  This degree-dependent bound supplies neither uniform bound sought here.
  The v109 body through line 274 matches [R1691](Yin_R_G1691_v1.md#finding), whose finite signed-list proof and source qualifications I retain for (1) there.
* I used [R1693](Yin_R_G1693_v1.md#finding) for the two v111 divergence arguments and their deeper inputs, including the distinct variable-prime implications in [R1692](Yin_R_G1692_v1.md#finding).
  The v110 body through line 211 matches the clarified digest in R1693.
  The current v111 proof through line 283 differs in digest from the earlier input of R1693.
  I checked its actual formulas and proofs above, including the explicit earlier-mass qualification now at line 53.
* I compared the integral recursion, Fourier signs, separate norms and unit reduction with [R1522](Yin_R_G1522_v1.md#finding), [R1545](Yin_R_G1545_v1.md#finding), [R1689](Yin_R_G1689_v1.md#finding) and [R1126](Yin_R_G1126_v1.md#finding).
  My independent norm calculation is limited to the existence step, and the [selected C0231 finding](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) remains self-reviewed.

This review covers the fixed v114 mathematics with the indicated reuse of upstream evidence.
I did not re-audit complete external proofs, perform proof-assistant verification or review later versions or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v114 overview](../../claims/Yin_C_G0917_v114.md#simultaneous-euler-indices-on-one-polynomial-and-a-test-using-reflected-coefficients) | Lines 7–11, conditional scope and the qualification to line 9, including the counterexample to the broader reading. |
| [Finding](#finding) | [v114 statement](../../claims/Yin_C_G0917_v114.md#statement) | All hypotheses and conclusions (1)–(2), same input, prime choices, strict inequality, distinct classes, cutoff and constants. |
| [Finding](#finding) | [v114 count](../../claims/Yin_C_G0917_v114.md#count) | Full proof of (1)–(2), prime supply, both floors, uniform smallness, first-entry removal, injectivity and asymptotic. |
| [Finding](#finding) | [v114 Salem obstruction](../../claims/Yin_C_G0917_v114.md#salem) | Full assertion and proof for arbitrary reduced corrections, growth hypothesis, integer endpoints, dominant trace, prefix application and boundary limitation. |
| [Finding](#finding) | [v114 rounding](../../claims/Yin_C_G0917_v114.md#rounding) | All of (3), full prime support, reflections, ties, actual integrality, finiteness, padding and rational control without degree preservation. |
| [Finding](#finding) | [v114 energy](../../claims/Yin_C_G0917_v114.md#energy) | Full definitions and proof of (4)–(5), divisor cancellation, common endpoint, projected positions, separate tests, restored hypotheses, exponents and scale limitations. |
| [Finding](#finding) | [v114 limits](../../claims/Yin_C_G0917_v114.md#limits) | Convergence, full Parseval calculation, both bounds of (6), nonidentity, subsequence criteria, existence reduction and unresolved scope. |
| [Finding](#finding) | [v113 statement](../../claims/Yin_C_G0917_v113.md#statement) | (1) for the rounded corrections and (2) for deletion at one, all powers of full degree and absolute uniformity. |
| [Finding](#finding) | [v113 projection](../../claims/Yin_C_G0917_v113.md#projection) | Fourier convention, prescribed zeros, \(\Psi\), growth restriction and minimum in (1). |
| [Finding](#finding) | [v113 weights](../../claims/Yin_C_G0917_v113.md#weights) | Comparison of both weights, dyadic multipliers and free coefficients. |
| [Finding](#finding) | [v113 reflection](../../claims/Yin_C_G0917_v113.md#reflection) | Signed lists in (4), depths and projection of the additional substitutions. |
| [Finding](#finding) | [v113 derivative](../../claims/Yin_C_G0917_v113.md#derivative) | Both costs in (5), averaging, depth split and double-pole cancellation. |
| [Finding](#finding) | [v113 crossing](../../claims/Yin_C_G0917_v113.md#crossing) | Endpoints, columns, last entry and absorption in (6)–(7). |
| [Finding](#finding) | [v113 conclusion](../../claims/Yin_C_G0917_v113.md#conclusion) | Inversion loss, signed-list threshold, uniform errors and deletion in (2). |
| [Finding](#finding) | [v112 products](../../claims/Yin_C_G0917_v112.md#data) | Full (1), degree, integral traces, Euler exponents, substitutions and both measure identities. |
| [Finding](#finding) | [v112 classes](../../claims/Yin_C_G0917_v112.md#classes) | Valuations, projection, correction list, weighted degree and first index in (2). |
| [Finding](#finding) | [v112 statement](../../claims/Yin_C_G0917_v112.md#statement) | Correction specified for (3) and part 2 existence and unbounded masses only. |
| [Finding](#finding) | [v112 prefix](../../claims/Yin_C_G0917_v112.md#prefix) | Formula (8) and initial cancellation, including its application to the reflected torsion terms. |
| [Finding](#finding) | [v112 rotations](../../claims/Yin_C_G0917_v112.md#rotation) | (9) and the surviving pole for the crossing used by v113. |
| [Finding](#finding) | [v112 deletion](../../claims/Yin_C_G0917_v112.md#cover) | Removal at one and trace estimate on the correction degree. |
| [Finding](#finding) | [v111 reflected sums](../../claims/Yin_C_G0917_v111.md#statement) | Reflection of every occurrence, power convention and multiplicities. |
| [Finding](#finding) | [v111 products](../../claims/Yin_C_G0917_v111.md#data) | General normalization compared with line 9, full specialization of (4) and both infima of (5). |
| [Finding](#finding) | [v111 identity](../../claims/Yin_C_G0917_v111.md#identity) | (7), missing harmonics, power assignment, signed depth and surviving pole. |
| [Finding](#finding) | [v111 columns](../../claims/Yin_C_G0917_v111.md#missing) | Both costs in (8) and their different uses. |
| [Finding](#finding) | [v111 local proof](../../claims/Yin_C_G0917_v111.md#local) | First crossing and separate tests in the infinite-horizon assertion. |
| [Finding](#finding) | [v111 difference proof](../../claims/Yin_C_G0917_v111.md#radial) | True exponent count, radial cost, fixed-rank induction and uniform contradiction for the complete pair. |
| [Finding](#finding) | [v110 powers](../../claims/Yin_C_G0917_v110.md#powers) | Prime budget, variable powers and both implications with no additional list. |
| [Finding](#finding) | [v110 single measure](../../claims/Yin_C_G0917_v110.md#single) | (2) for the corrected fixed-rank interval. |
| [Finding](#finding) | [v110 separate measures](../../claims/Yin_C_G0917_v110.md#local) | (3) through the first failing octave. |
| [Finding](#finding) | [v109 signed lists](../../claims/Yin_C_G0917_v109.md#statement) | Uniform strict (1) at the v113 crossing, with the finite proof and source qualifications reviewed in R1691. |
| [Finding](#finding) | [v105 measures](../../claims/Yin_C_G0917_v105.md#measure) | Separate complex measures and weight in (1), including zero prescriptions and free higher frequencies. |
| [Finding](#finding) | [v95 coefficient](../../claims/Yin_C_G0917_v95.md#cutoff) | (3)–(4) for the first remaining entry in the induction. |
| [Finding](#finding) | [v48 exterior](../../claims/Yin_C_G0917_v48.md#exterior) | Provenance of the exterior Möbius coordinates only. |
| [Finding](#finding) | [v48 controls](../../claims/Yin_C_G0917_v48.md#controls) | Quadratic example and padding comparison only. |
| [Finding](#finding) | [v32 layer](../../claims/Yin_C_G0917_v32.md#layer) | Dyadic antecedent of the coordinates, without importing a dyadic bound. |
| [Finding](#finding) | [v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | (2) for the complete signed pair, circle roots and both Fourier signs, and (3) for the v111 radial interface. |
| [Finding](#finding) | [v25 reduction](../../claims/Yin_C_G0917_v25.md#dyadic) | Unit and degree reductions cited at line 406 only. |
| [Finding](#finding) | [v24 radial bound](../../claims/Yin_C_G0917_v24.md#statement) | (1) for the integral pair at a fixed occupied rank. |
| [Finding](#finding) | [v22 Euler list](../../claims/Yin_C_G0917_v22.md#euler) | Integral binomial recursion and uniqueness at every index. |
| [Finding](#finding) | [C0909 v7](../../claims/Yin_C_G0909_v7.md#coefficients) | Inverse divisor operators and reflection convention. |
| [Finding](#finding) | [C0911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Positive-measure unit factor below log two, with content and zero roots accounted for. |
| [Finding](#finding) | [C0231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | (17)–(19) for degree descent on shrinking families, without pointwise transfer. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007 Theorem 4, p. 3, prime count at modulus one, exponent three. |
| [Finding](#finding) | [Smy08 Salem convention](../literature/Smy08/Yin_U003.md#smy08-salem-number) | V2, §8.1, p. 335, degree, reciprocity and unique exterior conjugate. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | V2, p. 322, root formula, multiplicities and positivity for nonzero nontorsion minima. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | V1, §1, probability normalization and integrability of polynomial logarithms. |
| [Finding](#finding) | [Poisson kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk contraction at interior radii on the polynomials used in v113. |
