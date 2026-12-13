---
author: Yin
---

# Independent review of the full-degree residue and minor bounds in C917 v148

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of (1)–(9) and the two sufficient conditions at their stated scopes.**
I found no mathematical gap, circular dependence or unresolved necessary premise.
The alternative in (4) holds for each sufficiently advanced input, with a common lower bound and possibly different witnesses.
The last assertion after (9) gives both orientations under its extra energy bound.
Neither sufficient upper estimate is proved.

I completed this review at 2026-12-13T11:51 UTC as a separate Codex reviewer for Sheng Yin, the human record author.
I took no part in development or repair and received the fixed input and scope without proposer discussion, defense or an earlier verdict on v148.
I checked the conclusions, proofs and dependency premises before consulting prior project findings.
My input was the entire working [v148](../../claims/Yin_C_G0917_v148.md#data), lines 1–266, SHA-256 `FDD657954AD4C8AD7411772F52F0EE1797984119B9B86CF57A6DC38D57E0D440`.
The supplied integrated base was `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
I checked the following working proofs directly at the interfaces used here, without presuming an assessment of either.

* [v146](../../claims/Yin_C_G0917_v146.md#statement), SHA-256 `6DC4F9B81D34855B6417C696E629E1EA645F935844214051C8EA87022A301D11`, supplies the integral matrices, signed coefficients, determinants, block identities and power specializations.
* [v147](../../claims/Yin_C_G0917_v147.md#statement), SHA-256 `5C6B12FA1F8F48B92B56B0CA162A39AE3E1D6393AEFCE6C159D03515755DD7BA`, supplies both sides of (1), the reflection argument and the comparison example.

### Signed coefficients and the two volume bounds

In v146, coprimality rules out odd degree because both polynomials would vanish at \(-1\).
Thus \(d\ge2\) is even.
Constant terms one give inverse unit triangular Taylor matrices over \(\mathbb Z\).
The positive-index coefficients of both quotients are multiples of \(q\) by subtracting one, so \(H_\pm,K\) are integral even for \(q=1\).
The expansion of \(R\) at infinity and \(R(1/z)=R(z)\) give
\[
 a_n=\sum_{x\in X}w_x x^{n-1}=-\sum_{x\in X}w_x x^{-n-1}\qquad(n\ge1).
\]
The second expression comes from expansion at zero.
It agrees with the full-list case of [v131 (5)](../../claims/Yin_C_G0917_v131.md#residues), whose deleted lists use the surviving derivatives.
All residues here are finite and nonzero by simplicity and disjointness.
The first expression gives \(H_+=U_X^t\operatorname{diag}(d w_x/q)U_X\) with ordinary transpose.
Squaring the absolute Vandermonde determinant cancels \(\prod_x|P'(x)|=|\operatorname{disc}P|\) in the determinant of this product.
The remaining modulus is \(\prod_x|Q(x)|/q^d=e^\tau\), a positive integer.

With \(J\) the coordinate reversal, entry \(i,l\) of the lower left block of \(T_{2d}(R)\) is \(a_{d+i-l}=q(H_+J)_{il}\).
The reciprocal block uses \(qH_-J\).
Block inversion and \(JA=A^tJ\) give \(H_-=-A^{-1}H_+A^{-t}\), \(AH_-=-K^t\) and \(H_-A^t=-K\).
Hence all three determinant moduli agree and \(\tau\ge0\).
These calculations need no irreducibility, square-root choice for a determinant or formula for the entries of \(K^{-1}\).

For v147's lower bound, reverse orthogonalization of the columns of the stack of \(I,A\) gives residual lengths \(\rho_n(R)\) for \(1\le n\le d\).
A combination starting at column \(d-n\) with coefficient one gives exactly a shifted pair \(D,T_n(R)D\) with \(D(0)=1\).
Prefix restriction makes the minima nondecreasing and all are at least one.
In [v94 (2)](../../claims/Yin_C_G0917_v94.md#statement) take \(X=Q,Y=P,b=1,V=2d,N=d/2\).
A minimizing pair at \(N\) has constants one, agrees as a quotient modulo \(z^N\), has degree sum at most \(2N\) and has integrated log maximum at most \(\log\rho_N\) by the quadratic mean.
Integrality is required of the original pair for [the resultant step](../../claims/Yin_C_G0917_v94.md#arithmetic), where [v87 (4)](../../claims/Yin_C_G0917_v87.md#energy) retains the denominator mean.
The approximation may be complex.
Since \(V/N=4\), substitution gives
\[
 t_R\le68\log\rho_N+\log2+2\sqrt2+32+160\log7+35M .
\]
At least \(d/2\) factors are at least \(\rho_N\).
The log of their product is bounded by the full graph log volume \(\Gamma(A)\le\Lambda(A)+(d/2)\log2\), giving the coefficient \(d/136\), including at \(N=1\).

For the upper bound, \(A^{-1}=KH_+^{-1}\) and \(A=-K^tH_-^{-1}\).
The first \(d\) columns of \(T_{2d}(R^{-1})\) times \(A\) form the stack of \(I,-qKJ\), preserving volume since \(\det A=1\).
This gives \(\Gamma(qK)\ge\Lambda(K)\).
For \(B=P,Q\), \(B/B^\flat\) has constant one and boundary modulus \(e^{m(B)}\) after cancellations.
Its length-\(n\) multiplication matrix has norm at most \(e^{m(B)}\) by projection.
Its determinant one bounds the expansion of either orientation by \(n m(B)\).
Commuting the Taylor factors therefore costs at most \(nM\) for the quotient in either direction, including for any fixed exterior order.

Damping by \(e^{-s}\) charges at most \(sd^2\) to undo on the first \(d\) columns at length \(2d\), by the maximal difference of the sums of row and column indices.
Extending the damped shifts of \(1/f\) to all coefficients increases the Gram matrix.
The damped function is holomorphic and zero-free past the closed disk and has constant one.
In [C926 v12 (8)](../../claims/Yin_C_G0926_v12.md#analytic-factor) the Fourier coefficients of its log squared modulus at positive indices are \(e^{-sn}Z_n/n\).
The mean is zero, the finite determinants are nondecreasing by the reversed monic residual argument, and the resulting log volume bound is \(\tfrac12 E_-(2s)\).
This is a fixed-symbol estimate at each \(s>0\), requiring no uniform asymptotic in the symbol.
Subadditivity of \(\Lambda\) and \(\Lambda(A^{-1})=\Lambda(A)\) now give exactly the minimum and the error \(2dM+sd^2\) in v147 (1).

### Residues, discriminants and minors in (1)–(6)

Total logarithmic measure uses circle probability and natural logs.
Multiplying the \(d\) factors in \(W^+-W^-\) gives \(d^d e^\tau/|\operatorname{disc}P|\).
There is no division by the field degree in this identity.
The row at \(x\) of \(U_X\) has squared norm at most \(\max(1,|x|)^{2(d-1)}\).
The diagonal Gram bound on \(I+U_XU_X^*\) thus gives \(\Lambda(U_X)\le(d-1)m(P)+(d/2)\log2\).
Ordinary transposition preserves singular values, and the diagonal factor contributes exactly \(W^+\).
For invertible \(C\), reciprocating the singular values subtracts \(\log|\det C|\) from \(\Lambda(C)\).
This verifies (5) with one subtraction of \(\tau\).

For (6) put \(a_x=\max(1,|x|)\), \(u_x=x/a_x^2\).
The logarithmic series for \(E_B(t)\) sums \(-\log|1-e^{-t}u_x\bar u_y|\) over ordered pairs.
Off the diagonal the modulus is at least \(e^{-t/2}|x-y|/(a_xa_y)\) by the reflected and damped distance inequalities.
The \(d(d-1)\) terms therefore charge \((d-1)/2\) at \(t=1/d\), with each radial log charged \(2(d-1)\) times.
The distance product gives the absolute polynomial discriminant even for reducible \(B\).
Each diagonal costs at most \(-\log(1-e^{-1/d})\).
Since \(1-e^{-t}\ge te^{-t/2}\), this yields the explicit bound
\[
 E_B(1/d)\le D_B+2(d-1)m(B)+d/2 .
\]
In particular \(D_B\) can be negative.
Using \(|S_n(Q)-S_n(P)|^2/2\le |S_n(P)|^2+|S_n(Q)|^2\) at every frequency and \(s=1/(2d)\) in v147 gives the second line of (1) with error at most \(6dM+(3/2+\log2)d\).
Substitution of \(D_Q=D_P-2\log I\) and \(D_P=W^+-\tau-W^-\) gives (2) with the same error, including both factors of two.

In exterior order \(h\) the entries of \(\bigwedge^h(C/b)\) are the minors divided by \(b^h\), with \(b=e^{\tau/d}\).
Its norm lies between the largest absolute entry and \(\binom dh\) times that entry by the Frobenius bound.
The log of the maximum norm over all orders is \(\Lambda(C/b)\) by singular vector bases.
Order zero and order \(d\) both give zero after taking logs, and zero minors cannot maximize.
Both \(C/b\) and its inverse have the same expansion by determinant modulus one.
Apply the estimate to \(A=H_+K^{-1}\) and \(A^{-1}=-H_-(K^t)^{-1}\), scaling both factors before inversion.
This proves the third line of (1) with two losses of at most \(d\log2\).

For (3) the nonzero integral discriminants give \(D_B\le d\log d\).
Cauchy–Schwarz on the analytic logarithm with value zero at zero bounds its modulus on \(|z|\le e^{-1/d}\) by
\[
 T=\sqrt{\big(4d\log d+4(d-1)M+2d\big)\log(2d)} .
\]
Indeed the other squared sum is \(\sum_{n\ge1}e^{-n/d}/n\le\log(2d)\).
For either sign the damped projection has norm at most \(e^T\).
The diagonal conjugation at length \(n=d,2d\) has condition number \(e^{(n-1)/d}\le e^2\).
Restoring the original factors costs at most \(nM\) in log exterior norm, in addition to \(h(T+2)\).
Block compression, reversal and division by \(q\) cost nothing further for \(H_\pm\).
The product \(A^{-1}H_+\) at that same order costs at most \(3dM+2h(T+2)\), a bound valid for all three matrices.
Each nonzero minor has nonnegative log modulus by integrality.

If \(\Lambda(A)\ge c dU\), then \(\max(Z(K),\min(Z(H_+),Z(H_-)))\ge c dU/2-d\log2\).
For \(U\to\infty\) the relevant maximizers are proper.
Their unscaled log moduli are at least the centered values since \(\tau\ge0\).
For \(M\le B_0\) the \(O_{B_0}(d)\) term is absorbed, giving exactly the order bound in (4).
The argument allows the alternative and the orders to vary with the input.

### The powers and radial heights in (7)

Positive \(g\) excludes torsion.
Reciprocity pairs the powered conjugates by inversion without fixed points.
Full degree makes each \(F_l\) monic, integral, simple and irreducible, with precisely that powered root set.
Different largest moduli exclude a common root of \(F_k,F_j\) by irreducibility.
The coefficient map for powering by \(p\) has components \(c_i^p+pG_i(c)\) with integral \(G_i\) by symmetric polynomials modulo \(p\).
It fixes integral inputs modulo \(p\) and increases congruence precision from \(p^s\) to \(p^{s+1}\) for \(s\ge1\).
Thus the first digit and \(u-1\) iterations give \(q=p^u=j\), also for \(p=2\).
The inclusion of the two fields is equality by degree.
The change of power basis for \(\beta_1^k\) and its \(p\)-th power has absolute determinant \(I\), so squaring the absolute Vandermonde quotient gives \(|\operatorname{disc}Q|=I^2|\operatorname{disc}P|\).
This uses the two displayed orders themselves.
Reflection commutes with powering, giving \(Z_n=s_{jn}-s_{kn}\), and \(m(F_l)=l\mu\) with all embeddings counted.

For the transfer steps put \(L_0=\log(1/g)\) and use \(\widehat u(n)=\int z^{-n}u\,d\nu\).
The linear-factor expansion gives \(-2n\widehat{\log|R|}(n)=Z_n\), including boundary bases by square summability of the log series.
For \(\xi_n=Z_n/(jn)\), the sum \(\sum_{a\mid n,\ p\nmid a}\mu_{\rm M}(a)\xi_{n/a}/a\) equals the reflected Euler coefficient \(y_{jn}\).
The terms for \(a,pa\) exhaust the squarefree divisors of \(jn\).
The ordinary Euler coefficients are integral by removing binomials successively from \(F_1\) and comparing logarithmic derivatives.
There is no assumption of an integral \(j\)-th root of \(R\).

* In [v127 (5)](../../claims/Yin_C_G0917_v127.md#rows) the two rows give \(X=Q,Y=P,b=j,M'=M\) at length \(m_*=\lfloor4\log(1/g)/(jg)\rfloor\).
  The bound of [v122 (2)](../../claims/Yin_C_G0917_v122.md#statement) is for \(W_{m_*}(\xi)\) with all weighted prefixes.
  The single representative through \(2m_*\) from [v26 (3)](../../claims/Yin_C_G0917_v26.md#reflection) costs \(O((h_{1/m_*}+M)/j)\).
  The bounded kernels for \(n/l\) through \(l\le m_*\) give this upper bound for every required prefix.
  This yields \(j\log(1/g)\ll h_{1/m_*}+M\).
* For real exterior roots put \(L'=\log(1/(jg))\).
  In [v134](../../claims/Yin_C_G0917_v134.md#scale), \(jg t_0\ge L'/4\) and \(m_*=\lfloor2t_0\rfloor\).
  The entire derivative list divided by \(j\) supplies the restricted frequencies in (3) there.
  Hence [v135 (4)](../../claims/Yin_C_G0917_v135.md#norm) with \(t=1,C=D=1\) gives \(\mathcal E_{m_*}(R)\ge c_0jt_0L'\).
  By [v135 (5)](../../claims/Yin_C_G0917_v135.md#transfer) this norm is \(O(m_*(h_{1/m_*}+M))\), giving \(jL'\ll h_{1/m_*}+M\).
  The transfer uses \(\|\log|R(e^{-s}z)|\|_1\le2h_s\) by the two constant terms.
  After undamping, the correction for exterior depth \(v>0\) integrates over \([-v,-v+2\min(s,v)]\).
  Its upper endpoint is at most \(s=1/m_*\), so the cutoff kernels cost \(O(m_*)\) per unit length, also across \(v=s\).
  The lengths sum to at most \(2M\).

In both cases the later loss for estimating an actual difference polynomial has not yet occurred.
The lower restrictions on \(tj\) in those difference estimates do not enter, even at \(j=2\).
For a fixed radius the phase average of \(\log|Q-\zeta P|\) is the log maximum, bounded below on the integration circle by continuity and coprimality.
The positive part is bounded, so the negative part is integrable on the product by taking the phase integral first.
No phase gives the zero polynomial.
After factoring out any initial monomial, the radial mean is a constant plus the monomial degree times \(\log r\) and a sum of \(\log^+(r/|a|)\) for nonzero roots \(a\).
It is nondecreasing through \(r=1\), including circle roots.
Thus \(h_s\le h_0=m(P)+t_R\), with the denominator measure in the last equality.

Since \(M\le3j\mu/2\), the first regime has \(M/U\le3g^\alpha/(2L_0)\), and the second has \(M/U\le3M_0/(2L')\) with \(L'\ge2\log L_0\).
Both give \(1+M=o(U)\) uniformly up to the endpoints.
For \(\mu\le B_*g\), small \(g\) gives \(\mu\le\sqrt g\) and at most \(16B_*\) occurrences at depth at least \(g/16\).
Consequently \(t_R\gg U\), and v147 (1) followed by (2) here proves both assertions of (7) with the indicated parameter dependence.
The use of (4) retains its bounded-\(M\) hypothesis.

### The selected dyadic rotation in (8)

In the first regime take \(p=2\), \(L=L_0\), \(N=L/(jg)\) and \(M_*=\lfloor4N\rfloor\).
For some \(0\le a\le\lfloor\log_2 m_0\rfloor\), [v129 (3)](../../claims/Yin_C_G0917_v129.md#statement) gives cost \(\gg NL\) for the list \(n\xi_n\) on the class \(n=2^a l\le M_*\) with \(l\) odd.
For \(G_h=F_h(-z)/F_h(z)\) the derivative moments at \(l\) are \(-2s_{hl}\).
Averaging over the fibers of the \(2^a\)-power map lifts these coefficients to \(n\) without increasing variation.
Subtract the lift for \(2^a j\) from that for \(2^a k\) and divide by \(2j\) to obtain the prescribed coefficient.
Thus some allowed \(h\) has \(\mathcal E_{M_*}(G_h)\gg jNL\).
For the new pair \(P=F_h,Q=F_h(-z)\), the equal log means give \(\|\log|G_h|\|_1=2t_R\).
The multiplier estimate v130 (6) and \(M_*\le4N\) therefore yield \(t_R\gg jL\).
Only the input \(j\) is restricted by the original power window, and \(h\le m_0j\) ensures \(1+2h\mu=o(jL)\).

Distinct squares exclude opposite roots, and negation preserves monicity and reciprocity in even degree and gives congruence modulo two.
The rotated discriminants have equal moduli, so \(I=1\) in (2).
Differentiating \(F_h(z)F_h(-z)=F_{2h}(z^2)\) at \(x_i\) gives the stated \(2x_i\) and squared derivative denominator.
The same embeddings enumerate \(x_i\) and \(x_i^2\), and \(\prod_i|x_i|=1\).
Consequently
\[
 |\operatorname{Res}(P,Q)|
 =|\operatorname{disc}P|\prod_i|w_i|
 =2^d\,|\operatorname{disc}F_{2h}|/|\operatorname{disc}F_h|
 =2^d I_h^2 .
\]
This distinct squaring index gives \(\tau=2\log I_h\).
The lower volume estimate and (2) now give (8) over all embeddings, with no deletion or multiplier allowance.

### Growing prime powers, the two tests and their limits

The [v111 (2)](../../claims/Yin_C_G0917_v111.md#statement) input is the first divergence, for the full power lists with no corrections.
The signed measure difference \((j-k)\mu>0\) excludes a zero polynomial \(Q-P\).
The unsigned cost is exactly \((j+k)\mu\le M_0<(\log2)/8\).
I checked the normalization in the [radial contradiction](../../claims/Yin_C_G0917_v111.md#radial) and [prime specialization](../../claims/Yin_C_G0917_v111.md#prime).
For \(p\to\infty\) the normalization is \(b=j\), and for fixed \(p\) it is \(b=j/p\to\infty\).
In both cases \(p\le b\) eventually and raising each negatively weighted exterior base to \(p\) gives a positively weighted occurrence.
Through the position of the \(T\)-th nonzero entry of the integral list in v111 (7), the quotient has at most \(2T\) nonzero Euler exponents since the only possible extra shift multiplies an index by \(p\).
The radial and reflection estimates give a single measure bound independent of rank once \(b\) is sufficiently large for that rank.
In the growing-prime case the omitted harmonic columns through twice the index cost \(O(p^{-1/2})\) times the earlier absolute mass.
The coefficient induction in v95 (4) bounds this mass for each fixed rank under the contradiction hypothesis.
Thus v110 (2) applies with one common bound before choosing the contradictory rank.
In the fixed-prime case there is no omission, and division by the fixed \(p\) preserves divergence.
Every failing subsequence would contain one of these two cases.

Integrating \(|Q-P|\le2\max(|Q|,|P|)\) in logarithms gives \(t_R\ge m(Q-P)-m(P)-\log2\), so \(t_R/j\to\infty\).
The lower bound of v147 and (2) give the first two divergences of (9).
For \(s=cj/d\), any fixed \(c>0\), the upper bound gives
\[
 \min_\epsilon\Lambda(H_\epsilon^{-1})+\tfrac12 E_-(2cj/d)
 \ \ge\ \Lambda(A)-2dM-cdj .
\]
This proves the third divergence with the infinite weighted sum at the indicated depth.
Eventually \(2cj/d\ge1/d\), so monotonicity and (6) bound the half-energy by \(D_P+D_Q+O(d)\le2D_P^++O(d)\).
This is the direction required to replace it in a divergent lower bound.

Write \(L_\epsilon\) for the largest log absolute minor of the unscaled \(H_\epsilon\) over all orders.
The exterior estimate gives
\[
 0\le \Lambda(H_\epsilon^{-1})-(L_\epsilon-\tau)\le d\log2 .
\]
If \(E_-(2j/d)=O(dj)\), each \(L_\epsilon-\tau\) divided by \(dj\) tends to infinity.
The endpoint excesses are \(-\tau\) and zero, so both witnesses must be proper.
There is no unconditional separation of the two terms in the last divergence.

For the largest admissible dyadic \(j\), failure at \(2j\) gives the strict lower endpoint \(M_0/(3\mu)<j\), and admissibility gives \(j\le2M_0/(3\mu)\).
Thus \(j\to\infty\).
On any one subsequence a family-dependent \(O(dj)\) bound on the energy and one inverse together contradicts (9), even if the orientation varies.
The alternative bound on \(W^+-\tau\) alone contradicts its own divergence.
Bounds on disjoint subsequences would not prove the joint test.

I checked the reduction against the unrestricted integer-polynomial question in [G0001](../../tasks/Yin_T_G0001_v1.md#contract) and [G0002](../../tasks/Yin_T_G0002_v1.md#contract).
For \(0<m(F)<\log2\) a nontrivial scalar content is impossible, powers of \(z\) cost zero, and additivity and nonnegativity select an irreducible factor of positive measure.
The leading modulus and the nonzero constant modulus are each at most its multiplicative measure, so it normalizes to a monic unit minimum.
For any degree drop put \(K=\mathbb Q(\beta)\), \(L=\mathbb Q(\beta^n)\), \(e=[K:L]>1\), \(\gamma=N_{K/L}\beta\) and \(f=[L:\mathbb Q(\gamma)]\).
Then \(\gamma\) is a unit with \(\gamma^n=\beta^{ne}\).
Equal moduli on the \(e\) extensions of each embedding of \(L\) give \(m(\beta)=f m(\gamma)\), with new degree \(d/(ef)\).
Iteration terminates with positive measure no larger than before and every power of full degree.
Smyth's bound gives reciprocity at the endpoint below \(\log\theta_0\).
Also \(0<g\le\mu\) there.
This supplies the family needed by (9) if the gap fails, without asserting that such a family exists.

The elementary discriminant bound alone leaves the ratio \(\log d/j\) in the upper estimate.
In [v147's example](../../claims/Yin_C_G0917_v147.md#obstruction), \(P=\Phi_{2N}\), \(Q=\Phi_N\) for odd squarefree \(N>1\) have \(q=2\), resultant modulus \(2^d\), \(M=0\) and equal discriminant moduli.
For fixed prime count \(r\) and separated large primes the discriminant formula gives \(D_P/d=\log(d/N)+\sum_{p\mid N}\log(p)/(p-1)\to0\).
Thus (6) gives \(E_-(1/d)=O(d)\) uniformly after choosing the primes for each \(r\).
The separated divisors kill each fixed nontrivial character eventually.
Truncation with uniform circle marginals then gives the independent sum limit for the \(2^r\) signed log ratios.
Its second moment is proportional to \(2^r\) and its fourth is \(O(2^{2r})\), so its first absolute moment is \(\gg 2^{r/2}\) by interpolation.
Choosing the separation after \(r\) forces \(t_R\to\infty\) since the signed mean is zero.
Both inverse expansions divided by \(d\) diverge by v147 (1) at \(s=1/(2d)\).
This comparison uses torsion inputs and fixed modulus, outside (9).

### Source completeness and prior coverage

I found adequate identification and support for the substantive inputs at these scopes.
I accept the statements at the indicated editions and uses from the retained inspections.
I did not re-audit the original external proofs or perform proof-assistant verification.

* [Den09, §1, pp. 1–2](../literature/Den09/Yin_U001.md#mahler-measure) supplies the total measure convention.
  [Hay59, Part I, §1.2, (1.2), pp. 1–4](../literature/Hay59/Yin_U001.md#hay59-u001) applies after removing initial monomials, including zeros on the integration circle.
  The defective general display identified in that unit is unnecessary.
  [Smy08, §5.1, (15)](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) agrees with [Smy71, p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) for the nonzero nontorsion algebraic integer here.
* I matched the Hadamard and singular-product uses to [v83](../../claims/Yin_C_G0917_v83.md#matrix-sums) and [R1622](Yin_R_G1622_v1.md#finding), including Nay18 Theorem 1.1 and KT18 Theorem 6.1.
  [R1615](Yin_R_G1615_v1.md#finding) identifies Tro22 Proposition 2.36 for the square exterior powers.
  I used [R1625](Yin_R_G1625_v1.md#finding) for the finite determinant estimate, including Sim05b, arXiv:math/0402110v1, Theorem 1.1 (1.5), p. 3, with determinant size \(n+1\), and [R1642](Yin_R_G1642_v1.md#finding) for comparison on the separable domain.
  The example uses [Bel17, pp. 3, 6–7](../literature/Bel17/Yin_U001.md#bel17-u001), [the polynomial discriminant on p. 7](../literature/Bel17/Yin_U002.md#bel17-u002) and [Lou97, p. 75](../literature/Lou97/Yin_U001.md#lou97-u001) at \(2N>N>1\).
* I compared the relevant arguments and bindings in [R1744](Yin_R_G1744_v1.md#finding), [R1126](Yin_R_G1126_v1.md#finding) and [R1729](Yin_R_G1729_v1.md#finding).
  I reread v146 after its Cauchy inversion attribution was added.
  The used passages were unchanged, and v146 (3) is outside the reliance here.
  [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) is a self-review.
  I verified the index and norm descent directly above.
  My checks of the v147 interfaces above are direct and do not assume any verdict for that candidate.
* I used [R1647](Yin_R_G1647_v1.md#finding) and [R1628](Yin_R_G1628_v1.md#finding) for the two lengths and arithmetic loss, [R1714](Yin_R_G1714_v1.md#finding) and [R1713](Yin_R_G1713_v1.md#finding) for the weighted prefixes, and the findings [R1731](Yin_R_G1731_v1.md#finding) and [R1730](Yin_R_G1730_v1.md#finding) for the real exterior argument.
  The real exterior proof uses [GM26 Corollary 1.4, p. 3](../literature/GM26/Yin_U001.md#most-starts) at \(\epsilon=1/30\) for each of the two interval lengths, with simultaneous selection proved in v134.
  No general inclusion of the v127 window in v111 is needed.
  [R1728](Yin_R_G1728_v1.md#finding), [R1727](Yin_R_G1727_v1.md#finding) and [R1522](Yin_R_G1522_v1.md#finding) cover the rotation, class estimate and Euler recursion.
  For the growing powers I used [R1693](Yin_R_G1693_v1.md#finding), including its fixed-rank qualification, with [R1692](Yin_R_G1692_v1.md#finding), [R1543](Yin_R_G1543_v1.md#finding), [R1545](Yin_R_G1545_v1.md#finding) and [R1648](Yin_R_G1648_v1.md#finding) at the single-measure, radial, reflection and coefficient steps respectively.

This finding covers the fixed v148 argument and its actual interfaces.
It makes no Claim assessment or Task decision and supplies no completion review of Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v148 hypotheses](../../claims/Yin_C_G0917_v148.md#data) | Entire input class, determinant, measure, reflection, energy and discriminant normalizations. |
| [Finding](#finding) | [v148 definitions](../../claims/Yin_C_G0917_v148.md#sums) | Signed log parts, scaling of all minor orders, vanishing minors and endpoints. |
| [Finding](#finding) | [v148 full statement](../../claims/Yin_C_G0917_v148.md#statement) | All of (1)–(4) with their proofs and the power conclusions (7)–(9) and sufficient conditions below. |
| [Finding](#finding) | [v148 residue proof](../../claims/Yin_C_G0917_v148.md#residues) | Product, normalized evaluation, (5)–(6), signed errors and derivation of the first two bounds of (1) and (2). |
| [Finding](#finding) | [v148 minor proof](../../claims/Yin_C_G0917_v148.md#minors) | Both factorizations, third line of (1), exterior comparison, uniform (3) and per-input alternative and orders in (4). |
| [Finding](#finding) | [v148 power estimates](../../claims/Yin_C_G0917_v148.md#powers) | All hypotheses and proof of (7), prime-power divisibility, index of power orders, two uniform ranges, small exponents, radial means and bounded-mass proviso. |
| [Finding](#finding) | [v148 rotation](../../claims/Yin_C_G0917_v148.md#rotation) | Entire statement and proof of (8), selection, derivative ratio, both indices, common embeddings and limits. |
| [Finding](#finding) | [v148 divergence](../../claims/Yin_C_G0917_v148.md#unrestricted) | All quantifiers and proof of (9), fixed depth multiples, discriminant replacement and unscaled proper minors in both orientations. |
| [Finding](#finding) | [v148 sufficient conditions](../../claims/Yin_C_G0917_v148.md#criterion) | Both subsequence tests, dyadic endpoints, reduction over all integer polynomials, open bound and comparison example. |
| [Finding](#finding) | [v146 pair](../../claims/Yin_C_G0917_v146.md#data) | Coprimality, reciprocal simple roots, even degree and coefficient congruence. |
| [Finding](#finding) | [v146 definitions](../../claims/Yin_C_G0917_v146.md#forms) | Taylor order, Hankel shifts, residues, mixed matrix and normalization. |
| [Finding](#finding) | [v146 (1)–(2)](../../claims/Yin_C_G0917_v146.md#statement) | Integral matrices, single-list sums, determinant moduli, signs and transpose relations used in v148. |
| [Finding](#finding) | [v146 traces](../../claims/Yin_C_G0917_v146.md#trace) | Expansions at zero and infinity, divisibility, trace pairing and determinant. |
| [Finding](#finding) | [v146 Taylor blocks](../../claims/Yin_C_G0917_v146.md#mixed) | Block inversion, reversal and relations for both orientations. |
| [Finding](#finding) | [v146 powers](../../claims/Yin_C_G0917_v146.md#powers) | Unrotated prime powers and the pair obtained by negation. |
| [Finding](#finding) | [v147 conventions](../../claims/Yin_C_G0917_v147.md#data) | Circle probability, singular expansion, graph volume and positive logarithm. |
| [Finding](#finding) | [v147 energies](../../claims/Yin_C_G0917_v147.md#energy) | Reflected bases and sums, signed difference, analytic logarithm and damping. |
| [Finding](#finding) | [v147 (1)–(2)](../../claims/Yin_C_G0917_v147.md#statement) | Both sides of (1) and required mixed estimate for every positive depth. |
| [Finding](#finding) | [v147 lower bound](../../claims/Yin_C_G0917_v147.md#lower) | Least squares, original integral pair, coefficient 68 and factor 136. |
| [Finding](#finding) | [v147 graph](../../claims/Yin_C_G0917_v147.md#blocks) | Two factorizations, inverse expansions and first block volume. |
| [Finding](#finding) | [v147 column proof](../../claims/Yin_C_G0917_v147.md#columns) | Reflection in both directions at each exterior order, damping and single interval estimate at length twice the degree. |
| [Finding](#finding) | [v147 example](../../claims/Yin_C_G0917_v147.md#obstruction) | Torsion comparison (6), energy, separation and divergence of both inverse expansions only. |
| [Finding](#finding) | [v83 Gram bounds](../../claims/Yin_C_G0917_v83.md#matrix-sums) | Augmented rows, product inequalities and exterior powers. |
| [Finding](#finding) | [C926 v12 discriminant](../../claims/Yin_C_G0926_v12.md#discriminant-error) | Signed total polynomial difference and positive part. |
| [Finding](#finding) | [C926 v18 distances](../../claims/Yin_C_G0926_v18.md#distances) | Ordered-pair estimate (4) at depth reciprocal to the degree for each simple polynomial. |
| [Finding](#finding) | [C926 v12 triangular estimate](../../claims/Yin_C_G0926_v12.md#analytic-factor) | Finite log volume in (8) for a damped analytic zero-free factor. |
| [Finding](#finding) | [v94 approximation](../../claims/Yin_C_G0917_v94.md#statement) | Inequality (2) at root order one, length half the degree and actual integrated log maximum. |
| [Finding](#finding) | [v94 resultant](../../claims/Yin_C_G0917_v94.md#arithmetic) | Original integral entries, arithmetic sign and denominator loss. |
| [Finding](#finding) | [v87 least squares](../../claims/Yin_C_G0917_v87.md#energy) | Inequality (4) in the arithmetic step with unit weights. |
| [Finding](#finding) | [C911 v1 congruence](../../claims/Yin_C_G0911_v1.md#digits) | Coefficient precision (3) at the full prime power. |
| [Finding](#finding) | [C231 v1 index](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Identity (3) at the consecutive powers and at the square of the inverse generator. |
| [Finding](#finding) | [C231 v1 descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), degree decrease, unit and total measure at the existence endpoint. |
| [Finding](#finding) | [v127 radial estimate](../../claims/Yin_C_G0917_v127.md#rows) | Uncorrected rows in (5) before the difference loss. |
| [Finding](#finding) | [v135 interpolation](../../claims/Yin_C_G0917_v135.md#norm) | First bound in (4) for the uncorrected real exterior list and trivial modifiers. |
| [Finding](#finding) | [v135 transfer](../../claims/Yin_C_G0917_v135.md#transfer) | Inequality (5) at its own length before absorption. |
| [Finding](#finding) | [v22 recursion](../../claims/Yin_C_G0917_v22.md#euler) | Integral exponents for the original constant-one series. |
| [Finding](#finding) | [v130 data](../../claims/Yin_C_G0917_v130.md#data) | Finite arithmetic hypotheses and parameters at the original dyadic exponent. |
| [Finding](#finding) | [v130 moments](../../claims/Yin_C_G0917_v130.md#moments) | Derivative weight and total variation through the full cutoff. |
| [Finding](#finding) | [v130 multiplier](../../claims/Yin_C_G0917_v130.md#linear) | Reflected signs (5) and derivative cost (6). |
| [Finding](#finding) | [v130 phase mean](../../claims/Yin_C_G0917_v130.md#tails) | Pencil identity and exchange of the two integrations only. |
| [Finding](#finding) | [v130 power choice](../../claims/Yin_C_G0917_v130.md#rotation) | Selected class, lift, signs, factor twice the exponent and derivative identity. |
| [Finding](#finding) | [v130 ratios](../../claims/Yin_C_G0917_v130.md#residues) | Power range and (8), distinction from the omissions allowed in (9). |
| [Finding](#finding) | [v130 product](../../claims/Yin_C_G0917_v130.md#order) | Both discriminants and the squaring index in (11). |
| [Finding](#finding) | [v131 comparison](../../claims/Yin_C_G0917_v131.md#residues) | Surviving derivatives in (5) as context only. |
| [Finding](#finding) | [v111 divergence](../../claims/Yin_C_G0917_v111.md#statement) | First assertion of (2) with the exact strict upper threshold on the fixed measure bound. |
| [Finding](#finding) | [v111 radial proof](../../claims/Yin_C_G0917_v111.md#radial) | Single-measure argument, earlier masses and fixed occupied rank. |
| [Finding](#finding) | [v111 prime cases](../../claims/Yin_C_G0917_v111.md#prime) | Subsequence split and full normalization for fixed and growing primes. |
| [Finding](#finding) | [v122 interpolation](../../claims/Yin_C_G0917_v122.md#statement) | Reflected list and all weighted prefixes in (2). |
| [Finding](#finding) | [v122 coefficient identity](../../claims/Yin_C_G0917_v122.md#products) | Uncorrected prime-power specialization of (7). |
| [Finding](#finding) | [v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Normalized (2)–(4) and the representation through twice the cutoff. |
| [Finding](#finding) | [v113 kernels](../../claims/Yin_C_G0917_v113.md#weights) | Uniform first-weight cutoff by second differences. |
| [Finding](#finding) | [v134 real exterior input](../../claims/Yin_C_G0917_v134.md#statement) | Hypotheses and (3) for the restricted derivative data. |
| [Finding](#finding) | [v134 cutoff](../../claims/Yin_C_G0917_v134.md#scale) | Selected length, (1) and arithmetic conditions (2). |
| [Finding](#finding) | [v129 valuation](../../claims/Yin_C_G0917_v129.md#statement) | Single class in (3) for the reflected uncorrected dyadic list. |
| [Finding](#finding) | [v110 one measure](../../claims/Yin_C_G0917_v110.md#statement) | Sign and prime hypotheses and the rank bound (2) as used by v111. |
| [Finding](#finding) | [v24 radial height](../../claims/Yin_C_G0917_v24.md#statement) | Integral-pair (1) at a fixed occupied rank in v111. |
| [Finding](#finding) | [v95 coefficient](../../claims/Yin_C_G0917_v95.md#cutoff) | Estimate (4) after deleting the earlier columns in the rank induction. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure with probability arclength. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) with removal of monomials and circle zeros. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U002.md#smy08-u002) | Section 5.1 (15) in logarithmic units at the descended unit. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Primary theorem and reciprocity convention at the same endpoint. |
| [Finding](#finding) | [G0001](../../tasks/Yin_T_G0001_v1.md#contract) | Original positive-gap question and limits of the implication only. |
| [Finding](#finding) | [Unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full domain, total measure and sufficient direction only. |
