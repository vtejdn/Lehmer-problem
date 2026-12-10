---
author: Yin
---
# Short integer relations for units in a prescribed Mahler-measure interval

<a id="window"></a>
## Two conditions on integer relations

Fix \(0<u<v\).
Let \(\beta\) be a nontorsion algebraic unit of degree \(d\) whose positive powers all have degree \(d\), and let \(u<m(\beta)<v\), where \(m(\beta)\) is the logarithmic Mahler measure of its minimal polynomial \(P\).
For an integer polynomial \(H=\sum c_jX^j\) put \(\ell(H)=\sum_j|c_j|\).
The span of a nonzero Laurent polynomial is the difference between its largest and smallest occupied exponents.
Write \(D_p(\beta)=\prod_iP(\beta_i^p)\), where the \(\beta_i\) run over the \(d\) conjugates.

Suppose each \(\beta\) in a family of such units satisfies at least one of the following two conditions with fixed \(L\ge2\), integer \(k\ge2\) and \(C>0\).

1. Some nonzero integral Laurent polynomial vanishing at \(\beta\) has coefficient length at most \(L\), with arbitrary span.
2. Some nonzero rational Laurent polynomial vanishing at \(\beta\) has at most \(k\) terms and span at most \(Cd\), with arbitrary rational coefficients.

Put \(L_0=\max\{L,k!\exp((k-1)Cv)\}\).
Every prime \(p>\log L_0/u\) satisfies, throughout this family,
\[
 \frac{\log|D_p(\beta)|}{d}
 \le \log L_0 + p(L_0-1)\log L_0.                                    \tag{1}
\]
The cofactor of \(P\) in the integral multiple used below may have positive logarithmic Mahler measure.
If the two conditions together cover all reciprocal degree-preserving units in the interval, the [prescribed-interval criterion](Yin_C_G0911_v1.md#window) gives an unrestricted Lehmer gap.

<a id="compression"></a>
## Compressing the span of a short integral relation

Let \(\beta\) be any nontorsion nonzero algebraic integer of degree \(d\).
Suppose a nonzero integral Laurent polynomial of length at most \(L_0\) vanishes at \(\beta\).
Choose an inclusion-minimal vanishing subsum of its collected terms, and translate its smallest exponent to zero to obtain an integral polynomial \(H\).
Its length is at most \(L_0\), and it has at least two terms.
At each gap write \(H=f+X^n g\), where \(\deg f<n\) and \(g(0)\ne0\).
Minimality makes \(g(\beta)\) a nonzero algebraic integer.
At the embeddings with \(|\beta_i|\le1\) one has \(|g(\beta_i)|\le L_0\).
At the other embeddings the relation gives \(|g(\beta_i)|\le L_0|\beta_i|^{\deg f-n}\).
Taking the product and using the nonzero integral norm gives \((n-\deg f)m(\beta)\le d\log L_0\).
This is the integral-coefficient case of the successive-gap argument in the [proof of Amoroso and David's Proposition 3.3](../audits/literature/AD22/Yin_U001.md#lacunary).
The number of gaps is at most \(L_0-1\), so
\[
             \frac{\deg H}{d}\,m(\beta)\le (L_0-1)\log L_0.           \tag{2}
\]

For the units in the stated interval, \(H(\beta^p)\ne0\) whenever \(p>\log L_0/u\).
Indeed the minimal polynomial of \(\beta^p\) has measure \(p\,m(\beta)>\log L_0\), by preservation of degree, whereas \(m(H)\le\log\ell(H)\le\log L_0\) by Jensen's formula.
Every nonzero integral polynomial cofactor has nonnegative logarithmic Mahler measure.
Write \(H=PQ\), where \(Q\) is integral since \(P\) is monic.
The norm of \(Q(\beta^p)\) is a nonzero integer, so
\[
 |D_p(\beta)|\le |N_{\mathbb Q(\beta)/\mathbb Q}H(\beta^p)|
      \le L_0^d\exp\bigl(p\,\deg H\,m(\beta)\bigr).
\]
Together with (2) this proves (1) under the first condition, even if the given relation has arbitrarily large gaps.

<a id="coefficients"></a>
## Bounding the coefficients on a short support

Under the second condition translate the smallest exponent to zero and choose an inclusion-minimal rationally dependent subset of the powers in that support.
Write the remaining exponents as \(0\le a_1<\cdots<a_s\le Cd\), with \(2\le s\le k\).
The primitive integral relation vector \(c=(c_1,\ldots,c_s)\) on these powers is unique up to sign.
The matrix \((\beta_i^{a_j})_{i,j}\) has rank \(s-1\) over the normal closure \(E\) of \(\mathbb Q(\beta)\).
Indeed the embedding map identifies \(\mathbb Q(\beta)\otimes_{\mathbb Q} E\) with \(E^d\), preserving the rank of the selected powers.
Choose \(s-1\) independent rows indexed by \(i_1,\ldots,i_{s-1}\).
Their vector of signed maximal minors equals \(\lambda c\) for some nonzero \(\lambda\in E\).
The minors are algebraic integers and the coordinates of \(c\) are coprime, so Bézout's identity gives \(\lambda\in\mathcal O_E\).

Choose \(j\) with \(|c_j|=\max_\ell|c_\ell|\).
At every automorphism \(\sigma\) of \(E\), the determinant expansion gives
\[
 |\sigma(\lambda)c_j|
 \le (s-1)!\prod_{h=1}^{s-1}\max(1,|\sigma(\beta_{i_h})|)^{a_s}.
\]
Take logarithms and average over these automorphisms.
The norm of \(\lambda\) has absolute value at least one, and each selected conjugate runs over all conjugates with equal multiplicity.
It follows that
\[
  \sum_j |c_j|\le s!\exp\!\left((s-1)a_s\,m(\beta)/d\right)
       \le k!\exp((k-1)Cv).
\]
This produces the integral relation required for (2) with the stated \(L_0\), and hence proves (1) under the second condition.

<a id="escape"></a>
## Integer relations on a sequence with diverging Frobenius norms

If the unrestricted Lehmer gap fails, fix any \(t>0\) and take the [simultaneous sequence](Yin_C_G0911_v1.md#simultaneous) with \(t<m(\beta_i)<t+1/i\).
The minimum coefficient length among all nonzero integral Laurent relations of \(\beta_i\) tends to infinity.
For each fixed \(k\), the least span of a nonzero rational Laurent relation with at most \(k\) terms, divided by \(d_i=\deg\beta_i\), also tends to infinity, assigning \(+\infty\) when no such relation exists.
Indeed any bounded subsequence of either quantity would give (1) for one fixed prime throughout that subsequence with \(u=t\) and \(v=t+1\), whereas the normalized log resultant diverges at every fixed prime.
Uniform coverage by either kind of relation, or by their union, remains open.

<a id="exceptional"></a>
## Exceptional primes when powers can lose degree

Let \(\alpha\ne0\) be any nontorsion algebraic integer of degree \(d\), with monic minimal polynomial \(P\).
Suppose \(P\mid F\) for a nonzero \(F\in\mathbb Z[X]\), where \(\deg F\le Kd\), \(K\ge1\), and \(\ell(F)\le L\).
Let \(\mathcal B\) be the primes \(p\) for which \(F(\alpha^p)=0\).
Writing \(d_p=[\mathbb Q(\alpha^p):\mathbb Q]\), one has
\[
              \sum_{p\in\mathcal B}\frac{1}{p}
          \le \sum_{p\in\mathcal B}\frac{d_p}{d}\le K-1.              \tag{3}
\]
Indeed the minimal polynomials at these powers and at \(\alpha\) are distinct since the absolute logarithmic heights are \(p\,h(\alpha)\) and \(h(\alpha)>0\).
They all divide \(F\), and \([\mathbb Q(\alpha):\mathbb Q(\alpha^p)]\le p\).
When all powers have full degree, (3) gives \(|\mathcal B|\le\lfloor K-1\rfloor\).

Choose a finite set \(S\) of primes \(p>L\) with \(\sum_{p\in S}1/p>K-1\), possible by divergence of the sum of reciprocals of primes.
There exists \(p\in S\setminus\mathcal B\), and \(F(\alpha^p)\equiv F(\alpha)^p=0\bmod p\mathbb Z[\alpha]\).
Consequently
\[
  p^d\le |N_{\mathbb Q(\alpha)/\mathbb Q}F(\alpha^p)|
   \le L^d\exp\bigl(p\,\deg F\,m(\alpha)\bigr),\qquad
  m(\alpha)\ge\min_{q\in S}\frac{\log(q/L)}{qK}>0.
\]
This last bound applies directly to the original irreducible factor, including when its powers lose degree.
[Mignotte's coefficient-length bound](../audits/literature/Mig78/Yin_U001.md#proposition-5-length) concerns the length of the minimal polynomial itself.
The earlier [completion bound](Yin_C_G0221_v1.md#short-annihilator-degree-cost) allows a cyclotomic cofactor and controls degree and coefficient length.
Here the degree count permits arbitrary integral cofactors at the same degree and length cost.

## Assessment history

### Decision short-relation-certificates

| Field | Value |
| --- | --- |
| date | 2026-12-10T08:48 |
| status | proved |
| reason | Span compression, rational coefficient recovery and the count of exceptional primes passed independent examination. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two relation criteria](#window) | Prime, length and height constants on a positive interval. |
| argument | [Span compression](#compression) | Field norm at each gap and division by the minimal polynomial. |
| argument | [Coefficient recovery](#coefficients) | Embedding minors and the integral content. |
| argument | [Escaping both criteria](#escape) | Divergence along the same orbit sequence. |
| argument | [Exceptional primes](#exceptional) | Distinct irreducibles and degree loss at primes. |
| dependency | [Window and divergence](Yin_C_G0911_v1.md#simultaneous) | Single sequence diverging at each fixed prime. |
| dependency | [Conditional criterion](Yin_C_G0911_v1.md#window) | Unrestricted gap from complete coverage. |
| review | [Independent examination](../audits/reviews/Yin_R_G1129_v1.md#finding) | The five mathematical sections. |

## Current assessment

[Selected decision](#decision-short-relation-certificates)
