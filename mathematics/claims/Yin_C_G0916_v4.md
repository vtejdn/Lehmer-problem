---
author: Yin
---

# Separation of signed products of small units from sums of periodic functions

<a id="tail"></a>
## Signed products and arbitrary periodic approximants

Let \(P_1,\ldots,P_m\) be distinct monic reciprocal minimal polynomials of nontorsion algebraic units preserving degree under every positive power.
Take nonzero integers \(h_i\) and any monic cyclotomic products \(C_+,C_-\).
Normalize the sign of the rational function \(F=(C_+/C_-)\prod_iP_i^{h_i}\) so that \(F(0)=1\).
Use probability circle measure and set
\[
 f=\log|F(e^{it})|-\sum_i h_i m(P_i),\qquad
 \mu=\sum_i |h_i|m(P_i),\qquad L=\log(1/\mu).
\]
The mean subtracted from the logarithm is signed, whereas the budget \(\mu\) charges the noncyclotomic factors on both sides.
Let \(S\) be a set of at most \(L/8\) primes of arbitrary sizes, and take
\[
                 v=\sum_{q\in S}v_q,\qquad
                 v_q(t+2\pi/q)=v_q(t),\quad v_q\in L^1.
\]
An arbitrary additive constant in \(v\) is also allowed.
The profiles may depend on the input and have unrestricted norms.
An integrable profile of period \(2\pi/h\) for a composite \(h\) also has period \(2\pi/q\) for each prime \(q\mid h\), so one may group such profiles by a chosen prime divisor.

Factor the normalized polynomials into factors \(1-\beta z\), so each base \(\beta\) is the inverse of a polynomial root.
Among the noncyclotomic bases choose \(\alpha\) of maximum modulus, which exceeds one because the inputs are nontorsion units of positive measure.
Suppose that there is a set \(H\) of at most \(L^2/(1000\log L)\) primes outside \(S\) with the following property.
For each other base \(\beta\) for which \(\beta/\alpha\) is a root of unity, its order has a prime divisor in \(H\).
Multiplicity \(|h_i|\) at the same base is counted as one site in this test.
For absolute \(c,\delta>0\) and all sufficiently large \(L\), put \(T=\exp(cL\log\log L/\log L)\).
Then
\[
            \int_{\{|f-v|>T\}}|f-v|\,d\nu\ \ge\ \delta,
                 \qquad \|f-v\|_2\ge 2T .                             \tag{1}
\]
The quadratic bound admits an infinite left side.
The following cases will also be used.

1. For \(S=\varnothing\) the hypothesis on \(H\) holds whenever \(m-1\le L^2/(1000\log L)\).
   Indeed two distinct conjugate bases in any one minimum cannot have a root-of-unity quotient because their powers at its order would coincide.
   For the chosen \(\alpha\) there is at most one other base per other polynomial, and distinct minima have no common base.
2. For a single minimum, \(H\) can be empty for every allowed \(S\).
   More generally it can be empty whenever \(\alpha\) has no other root-of-unity multiple among the bases, regardless of the number of input polynomials.
3. For two distinct minima with \(h_1>0>h_2\), (1) holds for every allowed \(S\) without the condition on \(H\).
   The separate two-point argument below applies also when the two measures coincide.

For instance, subtracting the centered logarithms of two such minima, each with its own signed cyclotomic correction, satisfies (1) with \(\mu=m(P_1)+m(P_2)\).
Two distinct shrinking units thus have a uniformly positive \(L^1\) distance and a diverging \(L^2\) distance even after the periodic approximation just specified.
Powers and a signed correction on either side are allowed with their stated absolute measure budget.

<a id="marker"></a>
## Persistence of a noncyclotomic base after powering and rotation

Put \(s=\lfloor L/8\rfloor,\ t=\lfloor L/(8\log L)\rfloor\).
Choose \(s\) auxiliary primes in \([s^2,2s^2]\) outside \(S\cup H\).
In case 3, use for \(H\) just one prime divisor of the order of the competing root-of-unity quotient if there is one, whether or not that prime also belongs to \(S\).
The [prime number theorem at modulus one](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) gives \((1+o(1))s^2/\log(s^2)\sim L^2/(128\log L)\) primes in the interval.
Removing at most \(L^2/(1000\log L)+L/8\) still leaves more than \(s\) for large \(L\).
Write \(r\) for the product of the auxiliary primes, \(R=r\prod_{q\in S}q\), \(n=s+|S|\), and \(\mathcal K\) for all divisors of \(r\) supported on exactly \(t\) primes.

Write \(F_b\) for the signed product in which the base of each factor of \(F\) is raised to \(b\).
All numerator and denominator factors can be grouped into integer polynomials with constant term one.
For \(k\in\mathcal K\) and the Möbius function \(\mu_{\rm M}\), set \(R_k=\prod_{b\mid k}F_b^{\mu_{\rm M}(k/b)}\).
Choose a primitive \(q\)-th root \(\zeta_q\) for every prime dividing \(R\) and apply to \(R_k\) the successive operations \(D(z)\mapsto D(z)/D(\zeta_q z)\).
We show that the resulting rational function is nonconstant.

At modulus \(|\alpha|^k\) only the term \(F_k\) can supply any bases, since every \(b<k\) has smaller maximum modulus.
Within \(F_k\), equality after rotation of some \(\beta^k\) with a rotation of \(\alpha^k\) would require \(\beta/\alpha\) to be a root of unity.
In the general hypothesis, every such distinct ratio has a prime divisor of its order in \(H\), disjoint from all primes dividing \(R\).
Raising the ratio to \(k\) preserves that prime divisor of its order, while the ratio of any two subset products of the \(\zeta_q\)'s has order dividing \(R\).
All subset products themselves are distinct because the prime orders are distinct.
Consequently the unrotated \(\alpha^k\) has surviving signed multiplicity \(h_i\ne0\) from its own polynomial.

In case 3, the class of \(\alpha\) modulo root-of-unity multiples contains either just \(\alpha\) or two points \(\alpha,\xi\alpha\) with \(\xi\ne1\).
In the second case the selected divisor of the order of \(\xi\) does not divide \(k\), so \(\xi^k\ne1\).
Divide the bases in this class after powering by \(\alpha^k\) and take their signed first moment, the sum of the resulting points times their signed multiplicities.
Up to a common sign this is \(u-w\xi^k\) with positive integers \(u,w\), hence nonzero.
The single-point case likewise gives a nonzero first moment.
Every rotation difference multiplies that moment by \(1-\zeta_q\), and no other class can enter it under powering or rotation.
This proves noncancellation even if \(S\) contains the selected divisor of the order of \(\xi\).
For general signed products a compatibility condition can matter.
For any eligible reciprocal even-degree minimum \(P(z)\), the distinct eligible minimum \(P(-z)\) has the same measure, and their product has a \(\pi\)-periodic boundary logarithm.

Write \(\ell_j=[z^j]\log R_k\), using the logarithm with value zero at the origin.
After all rotations the coefficient becomes \(\ell_j\prod_{q\mid R}(1-\zeta_q^j)\), so nonconstancy gives a least \(g\ge1\) coprime to \(R\) with \(\ell_g\ne0\).
For clarity, the [integral coprime coefficient argument](Yin_C_G0909_v4.md#mixed) still gives \(|\ell_g|\ge k\) here.
The integral power congruence, applied separately to the unit-constant numerator and denominator, gives \(F_{bq}\equiv F_b\bmod q\) in the formal series ring for prime \(q\).
Pairing divisors for each \(q\mid k\) gives \(R_k\equiv1\bmod q\).
Thus the coefficients of \(zR_k'/R_k\) are integers divisible by the squarefree integer \(k\).
Successive elimination of powers gives \(R_k=\prod_{j\ge1}(1-z^j)^{v_j}\) with integral \(v_j\).
All proper divisors of \(g\) are coprime to \(R\), and induction gives \(v_j=0\) at all smaller indices coprime to \(R\).
It follows that \(\ell_g=-v_g\) is an integer, and \(k\mid g\ell_g\) with \((g,k)=1\) gives the claimed bound.

Now for each \(q\mid R\) choose \(\zeta_q\) to maximize \(|1-\zeta_q^g|\).
The normalized chord is one at \(q=2\) and \(\cos(\pi/(2q))\) at every odd \(q\).
Their product is at least \(1-(\pi^2/8)\sum_{j=3}^\infty j^{-2}\ge1-\pi^2/16>1/3\).
Write the fully rotated expression as \(N/D\), retaining unreduced numerator and denominator products with constant coefficients one.
At least one rotation has been taken, and each original signed factor occurs in both numerator and denominator equally often across the rotation subsets, giving equal degrees.
The first difference of \(N,D\) is at index \(g\), with modulus at least \(2^n k/3\).
For the sum of their measures the absolute weights give
\[
    M=m(N)+m(D)=2^n\sigma(k)\mu,\qquad \sigma(k)=\sum_{b\mid k}b .
\]
Indeed powering a base list by \(b\) multiplies its measure by \(b\), and rotation preserves it.
Cyclotomic factors have zero measure, and using unreduced products accounts for all other occurrences.
Since \(\sigma(k)\le e(2s^2)^t\) and \(n\le L/4\), we have \(\log M\le-L+(L/4)\log2+t\log(2s^2)+1\le-L/2\) for large \(L\).
In particular \(M\le\log 2\).

<a id="operators"></a>
## The same linear tests annihilate every approximating profile

Set \(T_b w(t)=b^{-1}\sum_{j=0}^{b-1}w((t+2\pi j)/b)\) and \(\mathcal R_\zeta w(t)=w(t+\arg\zeta)\).
For the roots of unity selected for \(k\), put
\[
 B_k w=2^{-n}\prod_{q\mid R}(I-\mathcal R_{\zeta_q})
       \sum_{b\mid k}\mu_{\rm M}(k/b)\frac b k\, T_b w .
\]
Factorization over the \(b\)-th preimages gives \(\log|F_b|=bT_b\log|F|\) almost everywhere.
The rotations kill the signed mean, giving \(2^n k B_k f=\log|N|-\log|D|\).
The [first unequal coefficient inequality](Yin_C_G0917_v5.md#coefficient) bounds \(2^n k/3\) by \(e^M(1+2^{n+1}k\|B_kf\|_1)\).
Thus \(\|B_kf\|_1\ge 1/12-1/(2^{n+1}k)\ge b_0\) for all large \(L\), where \(b_0=1/24\).

For \(q\in S\), a \(2\pi/q\)-periodic \(L^1\) function has Fourier support on multiples of \(q\).
Since \(b\mid r\) is coprime to \(q\), the coefficient identity \(\widehat {T_bv_q}(j)=\widehat v_q(bj)\) shows that \(T_bv_q\) is again \(2\pi/q\)-periodic, by uniqueness of Fourier coefficients in \(L^1\).
The \(q\)-th rotation difference therefore kills it.
It follows that \(B_k(f-v)=B_k f\) for every \(k\), with no norm or regularity cost for \(v\).

Let \(K=\prod_{q\mid r}(1+1/q)\le e\).
The rotations divided by \(2\) and each \(T_b\) are \(L^1\) contractions, giving \(\|B_kw\|_1\le K\|w\|_1\).
The [joint quadratic estimate](Yin_C_G0909_v4.md#operators) holds with this same \(K\).
Indeed the normalized rotation product has multiplier of modulus at most one supported on output indices \(j\) coprime to \(R\).
For \(b\mid r\) the input indices \(bj\) at such outputs are disjoint across \(b\), since \(\gcd(|bj|,r)=b\).
Let \(X_b\) be the Euclidean norm of the coefficients of \(w\) at these inputs.
Then \(\|B_kw\|_2\le\sum_{b\mid k}(b/k)X_b\).
Summing the shifted vectors \(X_{k/d}\), taken to be zero when \(d\nmid k\), with weights \(1/d\) for \(d\mid r\), gives \(\sum_{k\in\mathcal K}\|B_kw\|_2^2\le K^2\|w\|_2^2\).

Put \(w=f-v,\ \tau=b_0\sqrt{|\mathcal K|}/(4e)\) and \(\delta=b_0/(2e)\).
If the absolute first moment above \(\tau\) were smaller than \(\delta\), then \(w_0=w1_{\{|w|\le\tau\}}\) would have \(\|B_kw_0\|_1\ge b_0/2\) for all \(k\).
The quadratic estimate and \(\|w_0\|_2\le\tau\) then give \((b_0/2)\sqrt{|\mathcal K|}\le e\tau\), a contradiction.
Without truncation the quadratic estimate gives \(\|w\|_2\ge b_0\sqrt{|\mathcal K|}/e\) when that norm is finite.
Finally \(|\mathcal K|=\binom st\ge(s/t)^t\) with \(s/t\sim\log L\).
Thus \(\tau\ge \exp(cL\log\log L/\log L)\) for an absolute \(c>0\) and (1) follows.

<a id="powers"></a>
## Signed combinations of many powers on one orbit

Let \(P\) be one eligible minimum of measure \(\varepsilon>0\), and for \(a\ge1\) let \(P_a\) be the minimum on the \(a\)-th powered roots.
For any finitely supported nonzero list of integers \(h_a\), the inputs \(P_a\) with \(h_a\ne0\) are distinct and eligible, and their measures are \(a\varepsilon\).
The power-degree hypothesis prevents root collisions at every subsequent power.
If the largest original base modulus is \(B>1\), the maximum for \(P_a\) is \(B^a\).
Thus the largest exponent in the support has a strictly larger maximum than every other power minimum, and within that one minimum no other base is its root-of-unity multiple.
The second case of the theorem applies with
\[
           \mu=\varepsilon\sum_{a\ge1}a|h_a|
\]
and every allowed \(S\), with no separate bound on the number of occupied exponents.
This excludes cancellation even among many orbit logs with arbitrary signs, after any signed cyclotomic corrections and the allowed sum of periodic approximants.

For example, take all subset sums of the centered logs of \(P_1,\ldots,P_A\), each with its own signed cyclotomic correction.
For two different subsets their difference has absolute measure budget at most \(\mu_*=\varepsilon A(A+1)/2\).
When \(\mu_*\to0\), all \(2^A\) sums have pairwise \(L^1\) distances at least \(\delta\), including after subtracting a sum of at most \(\log(1/\mu_*)/8\) periodic profiles of the indicated prime periods from each pairwise difference.
Their pairwise \(L^2\) distances after this subtraction are at least \(2\exp(cL_*\log\log L_*/\log L_*)\), where \(L_*=\log(1/\mu_*)\), by eventual monotonicity of the exponent.
The estimates here require the total budget of the chosen orbit combination to be small.
They do not supply an approximation theorem, or an upper bound on a window of exponents with \(a\varepsilon\) bounded away from zero.

## Assessment history

### Decision signed-periodic-separation

| Field | Value |
| --- | --- |
| date | 2026-12-10T13:07 |
| status | proved |
| reason | A surviving maximal-modulus divisor supports the mixed-prime tests for signed products after arbitrary periodic approximation under the stated conditions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Tail and quadratic separation](#tail) | Tail and quadratic separation. |
| argument | [Surviving divisor at maximal modulus](#marker) | Surviving divisor at maximal modulus. |
| argument | [Joint tests and periodic summands](#operators) | Joint tests and periodic summands. |
| argument | [Signed combinations of powers](#powers) | Signed combinations of powers. |
| dependency | [First unequal coprime coefficient test](Yin_C_G0909_v4.md#mixed) | First unequal coprime coefficient test. |
| dependency | [Joint quadratic estimates](Yin_C_G0909_v4.md#operators) | Joint quadratic estimates. |
| dependency | [Boundary estimate at the first unequal coefficient](Yin_C_G0917_v5.md#coefficient) | Boundary estimate at the first unequal coefficient. |
| review | [Independent review](../audits/reviews/Yin_R_G1177_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-signed-periodic-separation)
