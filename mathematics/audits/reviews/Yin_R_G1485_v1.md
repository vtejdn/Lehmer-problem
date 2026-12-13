---
author: Yin
---

# Independent review of the exterior test by decreasing rearrangement

<a id="finding"></a>
## The full multiset equivalence and the first crossing

At 2026-12-12T16:06 UTC I completed an independent whole-proof review for Yin of [G0909 v9](../../claims/Yin_C_G0909_v9.md#criterion), working-file SHA-256 `88BABE1B97CF14E1D0AB7730097FAE57A16B1329921F4EE0B8D6C0E6FD6CAF3E`.
**The equivalence holds for every finite nonempty conjugation-invariant exterior multiset, with multiplicities and without prior algebraicity.**
The absolute estimate (2), the singleton characterization and the uniform lower bound (3) for the reflected residual on the strict prefix also hold.
The result gives an unrestricted test for realization.
It supplies no uniform upper estimate as the total logarithmic measure tends to zero.

I was the separate Codex reviewer and took no part in development or repair.
The assignment and v9 itself identified the earlier singleton issue.
I received no proposer discussion or defense and formed my findings from the fixed mathematics and its inputs before reading any project review.
I then checked [R1484](Yin_R_G1484_v1.md#finding) against the exact v8 it inspected (matching SHA-256 `311751A664942F1B1E995BEB6A50CE1FAFD95BCA99155D277B82287211EBDB47`) and compared the relevant earlier findings cited below.
I reviewed all three sections of v9 directly, including the corrected implication and its use in both directions.
No prior verdict on v8 is extended to the new estimate or the repair.

### The divisor operator on ranked inputs

Column \(u\) has entry \(u/n\) at multiples of \(u\) and zero elsewhere.
Summing over common multiples therefore gives the full Gram entry \(\zeta(2)\gcd(u,v)^2/(uv)\), even when the input has finite support and the output is infinite.
For \(h\) distinct indices I checked the specialization in [LR17b U001](../literature/LR17b/Yin_U001.md#lr17b-u001) against [Lewko and Radziwiłł, arXiv:1408.2334v1, pp. 3 and 5](../../literature/pdf/LR17b--arxiv.pdf#page=5).
The sawtooth \(f(t)=\{t\}-1/2\) has mean zero and nonconstant coefficients \(-1/(2\pi i j)\).
Matching the harmonics of \(f(ut)\) and \(f(vt)\) gives inner product \(\gcd(u,v)^2/(12uv)\).
The terminal sum in Theorem 5 with the indices sorted increasingly thus bounds the Gram form by \(O(L(h)^2)\) times the squared Euclidean norm.
Small cardinalities follow entrywise.
This uses neither the factor \(1/h\) in the separate display (4) nor a bound on the largest index.
I accept Theorem 5 at statement and applicability depth without re-auditing its proof.

Take absolute values by positivity of \(J\), omit the trivial zero input and normalize the finite input in \(\ell^2\).
Ranks select the blocks while the original indices determine the Gram entries.
Ties can be ordered arbitrarily.
For \(s\ge1\) and rank \(j\) in block \(s\), \(3+T_s\le(3+j)^4\), so \(L(T_s)\le L(j)+\log 4\).
The initial block is bounded separately.
Writing \(d_s=\|Jx^{(s)}\|_2\), the restricted estimate gives \(\sum_s d_s^2\ll E(x)^2\), and the adjacent terms cost at most \(2\sum_s d_sd_{s+1}\le2\sum_s d_s^2\).

For fixed \(u\), the reduced ratio \(u/v=a/b\) determines \(v\) and gives \(G_{uv}=\zeta(2)/(ab)\).
Thus \(\sum_v G_{uv}^{4/3}\le\zeta(2)^{4/3}\zeta(4/3)^2\).
Beyond rank \(T_{s+1}=T_s^4\), the unit norm gives \(\|y\|_\infty\le T_s^{-2}\) and \(\|y\|_4^4\le\|y\|_\infty^2\|y\|_2^2\le T_s^{-4}\).
Hölder on each row bounds the contribution in one order by
\[
  |\langle x^{(s)},Gy\rangle|
  \ll \|x^{(s)}\|_1\|y\|_4\le T_s^{-1/2}.
\]
Each nonadjacent pair occurs once in this sum before doubling.
The series converges and \(E(x)^2\ge1\).
Removing the normalization proves (2) for finite inputs.
Every finite output prefix depends only on the matching input prefix, whose ranked moduli are bounded by the original ones.
Increasing the prefix proves (2) for finite \(E\) without presuming boundedness on all of \(\ell^2\).

### From the distances to an exact realization

Conjugation invariance makes \(u=Kr\) real, and the prescribed signed residual has \(|\epsilon_n|=\operatorname{dist}(u_n,\mathbb Z)\) even at ties.
The weight \(1/a\) in \(K\) cancels the factor \(a\) from \(1/(n/a)\).
The omitted reflected powers therefore cost at most \(|\Lambda|\tau(n)/n\) after taking distances.
The prime-power estimate of v8 with any \(0<\delta<1/3\) places this error in \(\ell^{3/2}\).
For \(1<p<2\), the bound \(x_j^*\le j^{-1/p}\|x\|_p\) suffices since \(\sum L(j)^2j^{-2/p}<\infty\).
Ranks \(2j-1,2j\) of \(|x+y|\) are both bounded by \(x_j^*+y_j^*\) by excluding at most \(j-1\) exceptional indices from each input.
Summing with \(L(2j)\ll L(j)\) gives the claimed quasi-triangle inequality.
Applying it to the difference in both directions gives simultaneous finiteness of \(E(D)\) and \(E(\epsilon)\), including the requirement of convergence to zero.

In either order the product of \(K,J\) has dilation coefficient \(a^{-1}\sum_{d\mid a}\mu_{\rm M}(d)=\mathbf1_{a=1}\).
For a monic realization, reversal drops zero roots and gives an integral polynomial \(P\) of constant term one.
Successive cancellation in the integer series ring gives integral Euler exponents \(e\), since even negative powers of \(1-z^j\) have integral series.
Comparing \(-\log P\) gives \(Je=c+r\) with the reflected list \(c\) of v8.
Hence \(|\epsilon_n|\le|u_n-e_n|=|(Kc)_n|\le(\deg P)\tau(n)/n\).
A single fixed realization suffices.
This proves necessity and gives condition 3 of v8, which conversely implies finite \(E(\epsilon)\) by the same rank bound for its particular \(p\).

For sufficiency, (2) gives \(h=J\epsilon\in\ell^2\).
With \(k=u-\epsilon\), the germ of \(F=B\exp H\) in v8 has \(\log F=-\sum_n(Jk)_nz^n\), where \(H=\sum_n h_nz^n\).
Thus the formal product with exponents \(k_n\) makes the Taylor coefficients integral degree by degree.
Cauchy–Schwarz gives local absolute convergence of \(H\) throughout the disk, and the formal product needs no analytic convergence there.
Each factor of \(B\) has its pole outside the closed disk and modulus \(|\lambda|\) on the circle.
Consequently \(F(0)=1\), \(F\) is holomorphic, and for normalized arclength
\[
  \int\log^+|F(\rho z)|\,d\nu
  \le \mu+\left(\sum_n |h_n|^2\rho^{2n}\right)^{1/2}
  \le \mu+\|h\|_2\qquad(0<\rho<1).
\]

I checked the pole-free rationality argument in G0147 v201 through its use of v199.
Dividing \(F(\rho z)\) and \(1\) by the normalized outer function of boundary log modulus \(\log^+|F(\rho z)|\) gives two functions bounded by one with real coefficients by symmetry.
A common coefficient subsequence as \(\rho\uparrow1\) gives \(A=D_0F\) with combined squared coefficient sum at most two and \(D_0(0)\ge c_0=\exp(-\mu-\|h\|_2)\).
The first nonzero coefficient of \(FX+Y\) for integral polynomials \(X,Y\) separates \(AX+D_0Y\) from zero by at least \(c_0\) in coefficient supremum.

In v199 let \(Z\) be a weighted sum of independent digits uniform on the integers from \(-M\) to \(M\), with squared weights summing to \(v\).
Centering and independence give \(\mathbb E Z^2\le M^2v\) and \(\mathbb E Z^4\le3M^4v^2\).
At step \(q=c_0/4\) the Gaussian comparisons with parameters \(M^{-2}\) and \(\log(1+1/v)\) give respectively \(\log M+O_q(1)\) for \(v\le2\) and \(O_{q,M}(v)\) for positive \(v\), with zero cost at zero.
Let \(T\) contain zero and the positions of the coefficient pairs above the current threshold, including equality.
The polynomial bound \(|jT|\le(j+1)^{|T|}\) forces a nonempty iterated sumset \(S\) with \(|S+T|\le3|S|/2\).
The resulting size bound on \(S\) precedes the next threshold choice.
Among more than \(2/\eta\) disjoint bands one has energy at most \(\eta\), leaving at most \(|S|\eta\) retained squared weight outside \(S+T\) after summing over shifts.
Choosing \(M\) large and then \(\eta\) small makes the joint entropy strictly less than \(2|S|\log(2M+1)\).
A collision costs at most \(q\) per coefficient plus less than \(c_0/2\) on restoring the tails.
Separation forces a nontrivial integer polynomial relation and hence rationality over \(\mathbb Q\).

For a reduced \(U/V\) with \(V\) primitive integral, \(U=VF\) is integral and Bézout gives \(a/V\in\mathbb Z[[z]]\) for a nonzero integer \(a\).
Reduction modulo each prime divisor of \(a\) leaves \(V\) nonzero in a domain, permitting division of the series by that prime.
Iteration gives \(1/V\) integral, so a common sign makes \(V(0)=U(0)=1\).
Coprimality excludes denominator zeros in the disk.
The exponential is zero-free, so the interior zeros of \(U\) are exactly \(1/\lambda\) with the required orders.
Reversing \(U\) now gives the claimed monic realization.

### Singleton recheck

A monic integer polynomial with exterior singleton \(\lambda>1\) forces integrality and contains its minimal polynomial.
All other conjugates therefore lie in the closed disk.
Conversely these two conditions make that minimum integral, monic and a realization by separability.
The rational number \(3/2\) satisfies the conjugate bound vacuously but fails integrality.
The strict case includes integers greater than one.
In the boundary case, a unit-circle conjugate and its inverse are complex conjugates.
The minimum divides its reciprocal by irreducibility and they have equal degree since the constant term is nonzero.
Inversion pairs the unique exterior root with the unique interior root.
Neither sign of one can be a root of this irreducible polynomial, so a nonreal pair remains on the circle and the degree is at least four.

I checked the definitions in [DP55, p. 69](../../literature/pdf/DP55.pdf#page=2) and [Smy08, §8.1, p. 335](../../literature/pdf/Smy08.pdf#page=14), and the definition and proof of [Smy15, Lemma 1, pp. 1–2](../../literature/pdf/Smy15.pdf#page=2).
The last passage explicitly assumes a real algebraic integer greater than one.
Version 9 resolves both the missing hypothesis and the source omission identified by R1484 for v8 lines 35–36.
The multiset proof draws integrality from the constructed polynomial independently of this classification.

### The strict prefix and the unrestricted question

Without a crossing, inversion gives \(|r_n|\le(1+\log n)/2\).
Then \(\exp(-\sum r_nz^n)\) would continue the germ of \(B\) throughout the disk without zeros, impossible for a nonempty list.
Below the first crossing \(N\) one has \(k_n=0\) and \(h_n=r_n\), irrespective of a tie at \(N\).
Write \(B=1+\sum_{j\ge1}a_jz^j\).
Parseval gives \(\|a\|_2^2=e^{2\mu}-1\).
Summing the coefficients of \(-zB'=B\sum_{k\ge1}kr_kz^k\) at \(m\mid N\) with weights \(\mu_{\rm M}(N/m)/N\) gives exactly
\[
 u_N+\sum_j a_j(Mr)_j
 =-\sum_{m\mid N}\mu_{\rm M}(N/m)(m/N)a_m .
\]
Thus \(1/2\le\|a\|_2(\sqrt{\zeta(2)}+\|Mr\|_2)\), so \(\|Mr\|_2\gg\mu^{-1/2}\) for sufficiently small positive \(\mu\), excluding \(N=1\) there.

I checked the uniform matrix bound in v7 with \(j+k=N/b\).
On \(j\ge k^2/N\) the weighted row sum for weights \(i^{-1/2}\) is at most \(\sqrt{j/N}\sum_{b<N/j}b^{-1/2}\ll1\).
The weighted column sum is bounded by \(k^{3/2}/N\) times the sum of \(j^{-1/2}\).
For \(j\ge k\), use \(j\ge N/(2b)\) and \(b\le N/k\).
For \(k^2/N\le j<k\), consecutive values are separated by at least \(k^2/N\), so the \(i\)-th increasing value is at least \(ik^2/N\).
Both sums of \(j^{-1/2}\) are \(O(N/k^{3/2})\).
Weighted Cauchy–Schwarz gives the bound on this region.
The complementary region has at most one entry per column by the same spacing.
On a dyadic block \(K_0\le k<2K_0\) its column and row sums are at most \(2K_0/N\) and \(2\), giving summable norms \(O(\sqrt{K_0/N})\) over \(K_0<N\).
For the full matrix each column has at most \(N/k\) entries and norm at most \(\sqrt{k/N}\), so summing the same geometric factors against block \(\ell^1\) norms also gives the \(Y_1\) bound.

Only \(j,k<N\) occur, hence \(Mr=Mh^{<N}\).
Taking the split with zero dyadic error in v8 yields
\[
 \mu^{-1/2}\ll\mathcal B_1(h^{<N})\le\|h^{<N}\|_2
 =\|(J\epsilon^{<N})^{<N}\|_2\le\|J\epsilon^{<N}\|_2\ll E(\epsilon^{<N}).
\]
In particular one restricts the output as well as the input for the equality.
The rank comparison gives only \(E(\epsilon^{<N})\ll E(D^{<N})+|\Lambda|\) here.
This does not yield the same lower bound for \(D\) with unrestricted list size.
An original-index decay rate follows for realizable lists from the degree estimate above, although the rank test requires none as input.
Every integer polynomial of sufficiently small positive measure is monic up to sign by the leading coefficient bound, with total logarithmic measure exactly \(\mu\).
Finiteness for each such list gives no uniform control to contradict (3) and leaves [G0001](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth) open.

### Sources and review limits

I found no unresolved source issue for these uses.
I checked the classical identifications of the locally proved rationality and normalization steps against [Cantor, pp. 362 and 365](../../literature/pdf/Can63.pdf#page=1) and [Berstel and Reutenauer, Chapter 7, Corollary 1.2, p. 122](../../literature/pdf/BR10.pdf#page=134).
The radial mean bound implies bounded characteristic, and the reduced rational series has integral coefficients with denominator normalized at zero.
These identifications require no reliance on their external proofs.
For the weighted Schur test I compared the attribution in v7 and [R1483](Yin_R_G1483_v1.md#finding) without reopening remote sources.
The matrix bound follows directly from the weighted sums above, and the comparison with condition 3 uses the rank estimate without needing a convolution theorem.
I also compared the applicable reflection, Euler, Gram, separation and normalization checks in [R1162](Yin_R_G1162_v1.md#finding), [R1439](Yin_R_G1439_v1.md#finding), [R0562 v1941](Yin_R_G0562_v1941.md#finding), [R1473](Yin_R_G1473_v1.md#finding) and [R1477](Yin_R_G1477_v1.md#finding).
The v7 support theorem, the further length and gap conclusions of G0147 v201 and the controls in v8 are outside the required chain.
This finding makes no adoption or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G0909_v9.md#criterion) | Full multiset equivalence, rank convention, corrected singleton converse, counterexample and both number classes. |
| [Finding](#finding) | [Rearrangement](../../claims/Yin_C_G0909_v9.md#arrangement) | All of (2), including full output Gram entries, all block interactions and passage to infinite inputs. |
| [Finding](#finding) | [Equivalence](../../claims/Yin_C_G0909_v9.md#equivalence) | Both directions, reflection error, signed residual, (3), truncation and limits on uniformity. |
| [Finding](#finding) | [Earlier test](../../claims/Yin_C_G0909_v8.md#test) | Definitions, rounding, condition 3 and the precise singleton qualification required in v9. |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G0909_v8.md#arithmetic) | Necessity, divisor estimate and passage from square summability of \(h\) to an exact realization. |
| [Finding](#finding) | [Scales](../../claims/Yin_C_G0909_v8.md#scales) | Existence of \(N\) and the first bound of (3) at \(p=1\), including the zero-error split. |
| [Finding](#finding) | [Operators](../../claims/Yin_C_G0909_v7.md#coefficients) | Dilation weights, inverses and prefix conventions. |
| [Finding](#finding) | [Factors](../../claims/Yin_C_G0909_v7.md#analytic) | Single exterior numerator and denominator one in the small-measure estimate. |
| [Finding](#finding) | [Matrix](../../claims/Yin_C_G0909_v7.md#matrix) | Absolute quadratic norm and dyadic exponent one in (6). |
| [Finding](#finding) | [Crossing](../../claims/Yin_C_G0909_v7.md#crossing) | Equations (7)–(8) with denominator one and strict cutoff. |
| [Finding](#finding) | [Restricted estimate](../../claims/Yin_C_G0909_v7.md#integers) | Gram estimate for arbitrary finite sets of input columns, independently of integer corrections. |
| [Finding](#finding) | [Common multiples](../../claims/Yin_C_G0904_v227.md#integer) | Inverse column Gram identity and cardinality dependence. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0917_v5.md#coefficient) | Individual normalized factors and boundary modulus. |
| [Finding](#finding) | [Euler expansion](../../claims/Yin_C_G0147_v180.md#last) | Formal integral recursion and logarithmic coefficient weights. |
| [Finding](#finding) | [Integral germ](../../claims/Yin_C_G0147_v201.md#poles) | Pole-free case of (2) through rationality and normalization of the reduced fraction. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0147_v199.md#separation) | Real coefficient energy and separation by the first nonzero coefficient in the germ application. |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Rounding bounds and parameter order. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Sumset growth, low-energy band and truncation threshold. |
| [Finding](#finding) | [Collision](../../claims/Yin_C_G0147_v199.md#collision) | Joint entropy, restored tails and exact rational relation. |
| [Finding](#finding) | [Gcd bound](../literature/LR17b/Yin_U001.md#lr17b-u001) | Theorem 5 for sawtooth dilates with ordinary Euclidean normalization. |
| [Finding](#finding) | [Pisot](../literature/DP55/Yin_U002.md#least-limit) | Strict conjugate condition including degree one. |
| [Finding](#finding) | [Salem](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Reciprocal pair, degree and circle conjugates. |
| [Finding](#finding) | [Bounded characteristic](../literature/Can63/Yin_U001.md#bounded-characteristic) | Holomorphic integral criterion and normalized mean. |
| [Finding](#finding) | [Rationality](../literature/Can63/Yin_U001.md#cantor-rationality) | Cantor's Theorem 1 as identification of the integral series result. |
