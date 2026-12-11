---
author: Yin
---

# Review of arbitrarily large one-sided logarithmic means for squarefree cyclotomic polynomials with unit resultants

<a id="finding"></a>
## The prime-exponent separation, multi-factor Ramanujan estimate, and limiting constant hold

At 2026-12-11T17:48 UTC an agent for Yin independently checked the complete statement and proof of G0147 v189 together with each invoked dependency interface.
The reviewer received the fixed Claim and its direct dependencies without participating in proof development or consulting exploration notes, development discussions, author explanations, or earlier findings on this candidate.
All conclusions in (1), (2), and (3), the unbounded coefficient-length assertion, and the comparison remarks hold as stated (verdict: PASS).

In `#resultants`, the exponents \(e_i=2^r+2^{i-1}\) are strictly increasing positive integers, so for fixed positive prime-choice constants and sufficiently large \(T\) the primes satisfy \(2<q_1<\cdots<q_r\), making \(Q\) odd and squarefree with \(r\ge3\) distinct prime factors and \(d=\varphi(Q)\sim Q\).
Existence of primes in fixed positive-ratio intervals around \(T^{e_i}\) as \(T\to\infty\) is standard (for instance by Bertrand's postulate), and the argument holds for every choice satisfying the stated asymptotics.
Because \(\sum_{i\in S}2^{i-1}\in\{0,\ldots,2^r-1\}\) recovers \(S\) uniquely in binary from \(E(S)\bmod 2^r\), all \(2^r\) integer subset sums \(E(S)\) are pairwise distinct, yielding \(Q_S/Q_{S'}\gg T\) whenever \(E(S)>E(S')\).
The total exponent is \(E(\{1,\ldots,r\})=(r+1)2^r-1\), the smallest quotient \(Q/q_r\) has exponent \((2r-1)2^{r-1}-1\), and its excess over the half-exponent of \(d\) is \((r-2)2^{r-1}-1/2\ge7/2>0\) for every \(r\ge3\).
Consequently \(Q>Q/q_i>M=L\sqrt{d\log(2d)}\) for all \(1\le i\le r\) once \(T\) is sufficiently large.
For every integer \(1\le m\le M\), we have \(Q>m\ge1\), and the cyclotomic resultant theorem and Lemma 1 of Lou97 U001 give \(|\operatorname{Res}(\Phi_Q,\Phi_m)|=1\) because squarefree \(Q\) has \(r\ge3\) prime factors and any prime-power quotient \(Q/m=p^k\) would force \(m=Q/q_i>M\); moreover \(\operatorname{Res}(P,\Phi_m)=1\) since \(\varphi(Q)\) is even.
Monic factorization of \(X^m-1\) yields \(|\operatorname{Res}(P,X^m-1)|=1\), the identity \(H_m^+(P)-H_m^-(P)=\varphi(m)^{-1}\log|\operatorname{Res}(P,\Phi_m)|\) forces \(H_m^+(P)=H_m^-(P)\) throughout \(1\le m\le M\), and \(\gcd(a,Q)=1\) permutes primitive \(Q\)-th roots so \(P_{[a]}=P\).
The exceptional-conductor remarks also hold: since \(q_i+1<M<Q/q_i\), the identity \(\Phi_Q(X)=\Phi_{Q/q_i}(X^{q_i})/\Phi_{Q/q_i}(X)\) has nonvanishing denominator at every primitive \(m\)-th root with \(m\mid(q_i\pm1)\), giving \(|P(z)|=1\) and \(H_m^\pm(P)=0\) there and at \(m=1,2\), while at \(m=q_1<M\) one has \(z^{q_1}=1\) and \(\Phi_{Q/q_1}(1)=1\), giving \(\Phi_Q(z)=1/\Phi_{Q/q_1}(z)\).

In `#estimate`, the parameters \(s=2^r\), \(\eta=\min(\epsilon/2,1/4)\), \(b=\min(\eta/(2s),1/((r+1)2^r))\), \(H=\lfloor M^b\rfloor\), and \(t=M^{-b/3}\) are positive and satisfy \(H\ge2\) and \(0<t\le1\) for large \(T\).
Because \(Q\) has \(s\) positive divisors, discarding conductors \(1\le m\le M\) with \(m/\gcd(m,Q)\le M^\eta\) excludes at most \(sM^\eta\) integers and leaves \(m_S=m/\gcd(m,Q_S)>M^\eta\ge2\) for every retained \(m\) and every subset \(S\).
For each retained \(m\) and each \(S\), the reduction homomorphism \((\mathbb Z/m\mathbb Z)^\times\to(\mathbb Z/m_S\mathbb Z)^\times\) is surjective with constant fiber size \(\varphi(m)/\varphi(m_S)\), and multiplication by \(Q_S/g_S\) permutes \((\mathbb Z/m_S\mathbb Z)^\times\) because \(\gcd(Q_S/g_S,m_S)=1\), so \(z^{Q_S}\) is uniformly distributed over primitive \(m_S\)-th roots.
In particular \(z^{Q_S}\ne1\) for all \(S\), validating Möbius inversion for \(\log|P(z)|=\sum_S(-1)^{r-|S|}f(z^{Q_S})\).
Since \(b((r+1)2^r-1)/2<1/2\) and \(b/2<1/2\), one has \(H\le M^b=o(T)\), so for every nonzero \(k\) with \(\|k\|_\infty\le H\) the unique subset \(S^*\) with \(k_{S^*}\ne0\) maximizing \(E(S)\) strictly dominates the remaining terms and gives \(|h(k)|\ge Q_{S^*}(1-O(H/T))>0\) for sufficiently large \(T\).
Furthermore \(Q\le2d\ll_L M^2\) and \(b<1\) imply \(1\le|h(k)|\le sHQ\le M^3\) for all sufficiently large \(T\).
The absolute Ramanujan sum bound of G0147 v11 `#sampling` (using \(m/\varphi(m)\le\tau(m)\) and the divisor bound of G0147 v7 `#sampling`) therefore applies uniformly over all tested characters with \(\xi=\eta/4\).
Markov's inequality and a union over the \((2H+1)^s-1\) nonzero characters exclude at most \(O_{r,\epsilon}(M^{bs+5\eta/4})\) conductors with \(E_m(H)>M^{-\eta}\), and \(bs+5\eta/4\le7\eta/4\le7\epsilon/8<\epsilon\) bounds the combined exceptional set by \(O_{r,L,\epsilon}(M^\epsilon)\) (in fact independently of \(L\) and the prime-choice constants once \(T\) exceeds the declared threshold).
With \(1\)-Lipschitz positive part, the marginal arc-truncation bound of G0147 v22 `#estimate` applies verbatim to each primitive \(m_S\)-orbit and, combined with \(\tau(m_S)/\varphi(m_S)\le\tau(m_S)^2/m_S\ll m_S^{-1/2}<M^{-\eta/2}\) from G0147 v7 `#sampling`, gives truncation error \(O_r(t+M^{-\eta/2}\log(2M))\) for \(\mu_m\) and \(O_r(t)\) for \(\mu_{\mathbb T^s}\).
On \(\mathbb T^s\), \(F_t^\pm\) has supremum norm \(O_r(\log(2/t))\) and angular Lipschitz constant \(O_r(1/t)\), so the \(s\)-dimensional product Fejér argument of G0147 v11 `#sampling` yields discrepancy \(O_r(M^{-2b/3}\log(2M)+M^{bs-\eta}\log(2M))\).
Since \(bs-\eta\le-\eta/2\), all four error terms are \(O_{r,\epsilon}(M^{-\delta})\) for a positive \(\delta=\delta(r,\epsilon)\) (for example \(\delta=b/6\)), proving (2) via symmetry of \(W_r\) and \(P_{[a]}=P\).
Under circle Haar probability on \(\mathbb T\), every fixed nontrivial character integral of \(z\mapsto(z^{Q_S})_S\) vanishes once \(T\) is large enough that \(h(k)\ne0\), so the pushforward laws converge weakly to \(\mu_{\mathbb T^s}\).
Choosing a nonempty open product set \(U\subset(\mathbb T\setminus\{1\})^s\) on which \(\sum_S(-1)^{r-|S|}f(w_S)>K\) and applying the portmanteau theorem yields a circle point \(z\) with \(z^{Q_S}\ne1\) for all \(S\) and \(|P(z)|>e^K\) for large \(T\), proving \(\|P\|_1\to\infty\).

In `#constant`, folding a uniform angle on \((0,1)\) identifies \(f(X)\) in distribution with \(Q(U)=\log(2\sin(\pi U/2))\), and the \(L^2(0,1)\) Fourier series \(Q(u)=-\sum_{k\ge1}\cos(\pi ku)/k\) referenced through G0147 v16 `#sign` gives \(\mathbb E[f(X)]=0\) and \(\operatorname{Var}(f(X))=\pi^2/12\).
Pairing the \(2^{r-1}\) positive and \(2^{r-1}\) negative summands shows that \(W_r\) is symmetric with \(\operatorname{Var}(W_r)=2^r\pi^2/12\) and is a sum of \(2^{r-1}\) independent identically distributed pairs, so the central limit theorem gives \(W_r/\sqrt{2^r\pi^2/12}\xrightarrow{d}\mathcal N(0,1)\).
Constant second moments \(\mathbb E[(W_r/2^{r/2})^2]=\pi^2/12\) imply uniform integrability of \(\{(W_r/2^{r/2})_+\}_{r\ge1}\), yielding \(C_r/2^{r/2}\to\sqrt{\pi^2/12}\cdot(2\pi)^{-1/2}=\sqrt{\pi/24}\).
By the Beta integral, Legendre's duplication formula, and Euler's reflection formula, \(\varphi_f(t)=\Gamma(1+it)/\Gamma(1+it/2)^2\), \(|\varphi_f(t)|^2=2\tanh(\pi t/2)/(\pi t)\), and \(\varphi_{W_r}(t)=(2\tanh(\pi t/2)/(\pi t))^{2^{r-1}}\).
Applying Tonelli's theorem to the nonnegative identity \(|x|=(2/\pi)\int_0^\infty(1-\cos(tx))t^{-2}\,dt\) and substituting \(u=\pi t/2\) gives the exact integral representation in (3), which at \(r=1\) recovers \(C_1=7\zeta(3)/(2\pi^2)\) from G0147 v22 `#profile`.
The partial-fraction expansion \(\tanh u/u=\sum_{n\ge0}2/((n+\tfrac12)^2\pi^2+u^2)\) proves that both \(\tanh u/u\) and \((1-\tanh u/u)/u^2\) are strictly positive and strictly decreasing on \([0,\infty)\), so \(g_m(u)=(1-(\tanh u/u)^m)/u^2\) is strictly decreasing on \([0,\infty)\) with \(g_m(0)=m/3\).
For \(r=4\) (\(m=8\)), the bound \(0<\tanh u<1\) places the tail \(\frac12\int_U^\infty g_8(u)\,du\) inside \([1/(2U)-1/(18U^9),1/(2U)]\).
An independent Python check confirmed \(C_4\in[1.41536773,1.41536988]\) via a \(5\times10^6\)-node graded monotone Riemann sum on \([0,200]\) and \(C_4=1.415368807\ldots\) via 30-digit Decimal composite Simpson quadrature on \([0,200]\) (agreeing to 13 digits with double-precision quadrature at \(U=200\) and \(U=1000\), and consistent with a direct Monte Carlo check of \(\mathbb E[(W_4)_+]\)).

The comparisons with G0147 v22 `#profile`, G0147 v21 `#common`, and G0147 v11 `#orders` match those proved statements accurately.
Source completeness is satisfied: the cyclotomic resultant theorem and Lemma 1 are verified at their cited locator in Lou97 U001, the invoked project Claims are proved and match their interfaces, and the remaining steps use standard textbook results whose hypotheses were verified.
Three minor non-gap observations are recorded at their actual scope.
First, intermediate asymptotic subscripts in `#resultants` and `#estimate` suppress the fixed prime-choice constants, which enter only the threshold on \(T\) (explicitly declared in `#profile`) and do not affect the final implied constants in (2).
Second, G0147 v11 `#sampling` states its product Fejér bound with \(O_B\) because \(s\le B\) there, while its convolution proof applies directly to any fixed dimension \(s=2^r\) with implied constant depending on \(r\).
Third, the independent monotone-sum run performed during this review alone certified five decimal digits (\(C_4\approx1.41537\)), while the full seven-digit truncation \(1.4153688\ldots\) was confirmed by 30-digit composite Simpson quadrature across doubling meshes and extended cutoff \(U=1000\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [One-sided means and unit resultants](../../claims/Yin_C_G0147_v189.md#profile) | Quantifiers, prime-choice threshold, exact unit resultants, simultaneous power bound, constant definition, and comparisons. |
| [Finding](#finding) | [Distinct exponents and resultants](../../claims/Yin_C_G0147_v189.md#resultants) | Binary subset-sum separation, exponent inequalities for \(r\ge3\), Lou97 resultant application, \(P_{[a]}=P\), and genuine exception examples. |
| [Finding](#finding) | [Multi-factor Ramanujan estimate](../../claims/Yin_C_G0147_v189.md#estimate) | Parameter choices, exclusion counts, primitive marginals, nonvanishing \(h(k)\), truncation, product Fejér error, and unbounded coefficient length. |
| [Finding](#finding) | [Exact integral and asymptotics](../../claims/Yin_C_G0147_v189.md#constant) | Variance, symmetry, CLT with uniform integrability, characteristic function, Tonelli integral formula, monotonicity, tail bound, and numerical value \(C_4\). |
| [Finding](#finding) | [Prime cyclotomic benchmark](../../claims/Yin_C_G0147_v22.md#profile) | Comparison scope for \(r=1\), \(C_1=7\zeta(3)/(2\pi^2)\), and order-one resultant \(q\). |
| [Finding](#finding) | [Marginal arc-truncation bound](../../claims/Yin_C_G0147_v22.md#estimate) | Verbatim applicability of the primitive-orbit truncation bound \(O(t+\tau(m_S)\log(2m_S)/\varphi(m_S))\) for \(m_S\ge2\) and \(0<t\le1\). |
| [Finding](#finding) | [Original window comparison](../../claims/Yin_C_G0147_v21.md#common) | Original window \(M=L\sqrt{d\log(2d)}\) and common-conductor multi-power threshold context. |
| [Finding](#finding) | [Bounded-length resultant theorem](../../claims/Yin_C_G0147_v11.md#orders) | Comparison scope showing fixed coefficient-length criteria are unaffected because \(P\) is cyclotomic with unbounded coefficient length. |
| [Finding](#finding) | [Ramanujan and Fejér estimates](../../claims/Yin_C_G0147_v11.md#sampling) | Uniform Ramanujan-sum bound for nonzero frequencies bounded by \(M^3\) and \(s\)-dimensional product Fejér convolution estimate with \(s=2^r\). |
| [Finding](#finding) | [Divisor bound](../../claims/Yin_C_G0147_v7.md#sampling) | Elementary divisor bound \(\tau(k)\ll_\alpha k^\alpha\) used in the Ramanujan-sum and \(\tau(m_S)/\varphi(m_S)\) estimates. |
| [Finding](#finding) | [Logarithmic sine Fourier series](../../claims/Yin_C_G0147_v16.md#sign) | \(L^2\) Fourier series of the logarithmic sine function obtained by radial damping, yielding zero mean and variance \(\pi^2/12\). |
| [Finding](#finding) | [Cyclotomic resultant theorem](../literature/Lou97/Yin_U001.md#lou97-u001) | Exact theorem and Lemma 1 for cyclotomic resultants when \(Q>m\ge1\), including sign reversal at \(m=1\). |
