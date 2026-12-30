---
author: Yin
---

# Independent review of typical poles and large conjugates of Fourier weights

## Finding

At 2026-12-30T15:20 UTC I found **no mathematical gap** in the full working [C992 v15](../../claims/Yin_C_G0992_v15.md#statement) with SHA-256 `CDDE8C39C1704960D1A4B0B16AE2C7799F7CEE8870FD8510D2C4F1EF03ACBB3F`.
I checked (1)–(8), both lower bounds for \(H\), the periodic specialization and the stated limits.
This finding covers the intermediate claim only.

I conducted this review for Sheng Yin as a separate agent in a fresh context with no role in developing the proof.
The assignment supplied the fixed candidate, the mathematical scope, the main agent's startup facts and instructions on the points to test.
I formed my initial findings from the candidate and the mathematical passages of its inputs before consulting assessment histories, prior findings or source inspection conclusions.
I then checked the relevant decisions and compared the boundary calculation in [R2903](Yin_R_G2903_v1.md#finding), the linear factor calculation in [R2883](Yin_R_G2883_v1.md#finding) and the periodic identity in [R2871](Yin_R_G2871_v1.md#finding).
I checked each interface directly in the versions bound below.
I used no development dialogue or author defense.

### Uniformity in the order

Every embedding of \(\mathbb Q(z)\) extends to the same number of embeddings of the common field, by separability.
Mil22, Lemma 5.9 and Theorem 5.10, therefore give mass \(1/\varphi(n)\) to each primitive root of order \(n\), even in a nonnormal common field.
This argument applies separately to every quotient of distinct poles.

For \(0<t\le1/2\) the two end intervals contain at most \(2\lfloor nt\rfloor\) nonzero residues in total, allowing double counting at the midpoint.
Inclusion and exclusion has an absolute rounding error per squarefree divisor, giving the second upper bound \(2t\varphi(n)+O(2^{\omega(n)})\).
The prime inequalities in (5) give \(2^{\omega(n)}\ll n^{1/4}\) and \(\varphi(n)\gg n^{3/4}\) even with repeated prime factors.
The finitely many primes below \(17\) contribute bounded factors.

For \(y=\max(3,\log n)\), the primes above \(y\) dividing \(n\) contribute \(O(\log n/(y\log y))=O(1)\) to the logarithm of \(n/\varphi(n)\).
On each dyadic interval \((m,2m]\) the binomial coefficient bound gives \(\sum(\log p)/p\le \log 4\).
Summing and using \(1/(p-1)\le2/p\) bounds the logarithm of the product ratio in the candidate by an absolute constant.
The remaining product is at most \(1+\log y\) by the displayed convergent series, proving the first estimate in (5).
For \(n\le t^{-2}\) one has \(\log(3n)\le2\log(3/t)\), and for \(n>t^{-2}\) the normalized rounding error is \(O(n^{-1/2})=O(t)\).
This proves (4) uniformly, including \(n=2\) and \(t=1/2\).

### The logarithm at a pole

At a fixed embedding, cancellation gives \(U(X)=-\sum_i x_i c_i\prod_{j\ne i}(X-x_j)\).
Thus \(\deg U<s\) and every \(U(x_i)\) is nonzero.
The boundary logarithms of \(U,V,f\) are integrable since each zero or pole contributes a multiple of an integrable logarithm of distance.
For each fixed \(s\) the kernel is bounded, so the almost everywhere logarithmic identity survives integration.

In C904 v317, (9), take depth \(1-r\) and center \(x=x_i\), giving radius \(r=\exp(-1/s)\).
The boundary map \(u=x(r+w)/(1+rw)\) gives the Poisson density by the derivative of its inverse.
For the factor \(u-\rho\) its numerator is \((rx-\rho)+(x-r\rho)w\), and the denominator \(1+rw\) has mean logarithm zero.
The centered formula of Hay59 gives the numerator mean \(\log\max(|rx-\rho|,|x-r\rho|)\), including a zero on the circle.
When \(\rho=rx\) the numerator is \(x(1-r^2)w\), giving this value directly even though the centered formula requires a nonzero center value.

With \(v=\bar x\rho\) for \(|\rho|\le1\) and \(v=x/\rho\) otherwise, the mean is \(\log^+|\rho|+\log|1-rv|\).
The original boundary value has the same expression with \(r=1\).
The identity \(|1-rv|^2-r|1-v|^2=(1-r)(1-r|v|^2)\ge0\) gives the loss \(1/(2s)\) per factor used in C904 v330.
Constants are unchanged, so the total loss for \(U\) is at most \(1/2\), including constant \(U\).
This compares ordinary logarithms before replacing \(\log|f|\) by \(g\).
For \(V\) the diagonal contributes \(\log(1-r)\le-L\).
Off the diagonal \(|1-x_i/x_j|\ge4d_{ij}\), and the squared distance ratio is \(r+(1-r)^2/|1-x_i/x_j|^2\).
The resulting upper bound for \(\log(s|c_i|)\) is nonnegative, justifying the positive part in (6).

### Overlap and truncation

For each pair the outer shells contribute \(O(4^{-\ell}2^\ell aB)\) apiece in expectation to the sum of the two losses.
If \(2^{\ell+1}a>1/2\), then \(2^\ell a>1/4\) and the trivial probability bound suffices.
On the inner shells (4) gives an expected contribution \(O((1+\ell)2^{-\ell}a(B+\log(1+\ell)))\), since \(\log(3\cdot 2^\ell/a)=\log(3s)+\ell\log2\).
Both series sum to \(O(aB)\).
There are \(s-1\) other indices and the diagonal of \(R_i\) contributes one, yielding (7) by linearity.
For \(s=2\), \(a=1/2\) and the inner shells include the antipodal case.

The kernel denominator is \((1-r)^2+r|1-z|^2\), with \(1-r\asymp a\) and \(r\ge e^{-1/2}\).
For a nearest retained pole \(x_k\) to \(z\), the triangle inequality gives \(d_{ki}\le2\|z/x_i\|_{\mathbb T}\).
The kernel sum is therefore at most an absolute constant times \(sR_k\le sJ\).
An empty retained set gives zero, covering every \(J<1\).
Integrating this pointwise bound against the same embedding's \(g\) and dividing by \(s\) costs \(O(J\int g\,d\nu)\).
The discarded cost is at most \(M\Pr(R_i>J)\ll MB/J\), and (7) bounds the remaining mean loss by \(O(B)\).
For \(H>0\), choosing \(J=\sqrt{MB/H}\) makes \(JH=MB/J=\sqrt{MBH}\).
For \(H=0\) one may let \(J\) tend to infinity.
This proves (1) for every \(M>0\) without factoring any correlated averages.

### Height, typical size and exceptional mass

Write \(X=|\sigma c_\xi|\), \(Y=\log^+(sX)\) and \(N=\log^+(1/X)\).
The identity \(\min(Y,L)=(L-N)_+\) follows on the three ranges cut out by \(1/s\) and \(1\).
At fixed \(\xi\), convexity bounds \((L-\mathbb E_\sigma N)_+\) above by \(\mathbb E_\sigma\min(Y,L)\).
The archimedean contribution to \(h(1/c_\xi)\) is exactly \(\mathbb E_\sigma N\), with complex places counted twice.
The finite places contribute nonnegatively and the product formula gives \(h(1/c_\xi)=h(c_\xi)\).
Monotonicity then gives (2).
A fraction \(\eta>0\) of heights at most \((1-\delta)L\) forces \(\eta\delta L\ll B+\sqrt{LBH}\).
Since \(B=o(L)\), this yields \(H\gg_{\eta,\delta}L/B\), of the asserted order.

If \(H=o(L/B)\), the mean truncation at any fixed positive multiple of \(L\) is \(o(L)\).
On \(X>s^{-1+\epsilon}\) the truncation at \(L\) is at least \(\epsilon L\), which gives the first probability in (3).
Also \(N\ge L-\min(Y,L)\), so \(\mathbb E N\ge L-o(L)\) without any uniformity in \(\epsilon\).
The separate mean log hypothesis implies \(\mathbb E\log^+X\ge L-o(L)\).
For nonzero algebraic integers the mean log at each index is nonnegative by the absolute norm.
On \(X\le s^C\) the positive logarithm is bounded by \(\min(Y,(1+C)L)\), including at equality.
The complementary contribution therefore has the stated lower bound for each fixed \(C>0\).
At each embedding the logarithm of one plus the sum dominates every individual positive logarithm and hence their index average.
These are joint mean bounds and allow the exceptional embeddings to depend on the index.

For the moment consequence fix \(C=(A+2)/\theta\).
Eventual decrease of \((\log x)/x^\theta\) above \(s^C\) gives a tail mean at most \(CLs^{-2}\).
For every \(X>0\) we have \(\min(Y,(1+C)L)\ge L+\log X-(\log X)\mathbf1_{\{X>s^C\}}\).
The mean log hypothesis makes the expected left side at least \(L-o(L)\).
Applying (1) directly yields \(H\gg L/((1+C)B)\) eventually, with an absolute constant in this form.
This establishes the claimed dependence independently of the rate in the mean hypothesis.

### Application and source scope

For C992 v10, (2), averaging \(\xi^{j-k}\) over the \(T\)-th roots selects \(j\equiv k\bmod T\), in the normalization of San20.
Summing the resulting periodic series gives \(f=E/(pG)\) for \(c_\xi=w_\xi/p\), so \(H=H_E\) with precisely the given embedding average.
This uses the actual nonzero support with \(s\ge2\).
The empty and singleton supports are outside the statement.
Integrality of \(w_\xi\) alone gives no integrality guarantee after division by \(p\).
The extra hypotheses apply to the scaled weights, and the argument leaves the unrestricted order-\(L\) lower bound open.

I accept the stated cyclotomic degree, height convention and centered formula at the passages recorded below.
I used the local source inspections and checked the specializations, including the center exception and the boundary convention in Hay59.
I did not independently audit the original publications.
The classical upper bound for \(n/\varphi(n)\) in (5) has a complete local derivation.
The candidate supplies no separate literature locator for that estimate, so its bibliographic attribution remains unchecked within the assigned inputs.
This affects source attribution alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C992 v15 question](../../claims/Yin_C_G0992_v15.md#origin) | I checked the interpretation of a typical pole against the joint mean loss in (7). |
| [Finding](#finding) | [C992 v15 statement](../../claims/Yin_C_G0992_v15.md#statement) | I checked all hypotheses, the two probability spaces, (1)–(3), both consequences and the periodic application. |
| [Finding](#finding) | [C992 v15 angles](../../claims/Yin_C_G0992_v15.md#angles) | I checked the embedding counts, both estimates in (5), the order split and the endpoints in (4). |
| [Finding](#finding) | [C992 v15 sampling](../../claims/Yin_C_G0992_v15.md#sampling) | I checked cancellation, logarithmic integrability, damping, the diagonal and both dyadic sums in (6)–(7). |
| [Finding](#finding) | [C992 v15 truncation](../../claims/Yin_C_G0992_v15.md#truncate) | I checked (8) for every retained set, the embedding average and the optimization for all truncation levels. |
| [Finding](#finding) | [C992 v15 consequences](../../claims/Yin_C_G0992_v15.md#cost) | I checked the height comparison, both lower bounds for the integral, exceptional logarithmic mass and the dependence on the moment parameters. |
| [Finding](#finding) | [C992 v15 limits](../../claims/Yin_C_G0992_v15.md#limits) | I checked the distinction between joint means and bounds at individual embeddings. |
| [Finding](#finding) | [C904 v330](../../claims/Yin_C_G0904_v330.md#sample) | I checked the boundary argument for (7) before taking positive parts, with degree bound \(s\) and depth \(1/s\). |
| [Finding](#finding) | [C904 v317](../../claims/Yin_C_G0904_v317.md#poisson) | I checked (9) at parameter \(1-r\) for each linear factor including center and circle zeros. |
| [Finding](#finding) | [C992 v10](../../claims/Yin_C_G0992_v10.md#statement) | I checked the Fourier series in (2), the actual support and the normalization of \(H_E\) after division by \(p\). |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the recorded statements in Chapter 5, Lemma 5.9 and Theorem 5.10, pp. 83–84 of the Kea Books edition, for the primitive conjugates over the rationals. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the recorded absolute height normalization in arXiv v2, equations (3)–(5), with all local degrees and field extension invariance. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR electronic edition's Part I, Section 1.2, (1.2), as recorded for the centered logarithm with circle zeros. |
| [Finding](#finding) | [San20 U001](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | I checked the recorded normalized inverse character convention in arXiv v5, Section 1, pp. 1–2, for the cyclic group. |
