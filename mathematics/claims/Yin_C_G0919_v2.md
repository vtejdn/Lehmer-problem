---
author: Yin
---

# Joint heights on the divisor orbits of a root-of-unity grid

<a id="union"></a>
## A single resultant for a union of primitive orbits

Let \(F,G\) be relatively prime monic reciprocal integer polynomials of the same degree \(d\ge1\), with \(F\) having no torsion root.
Use reciprocity \(X^dF(1/X)=F(X)\) and likewise for \(G\).
Write \(u(z)=\log\max(|F(z)|,|G(z)|)\) on the circle, \(H=\int u\,d\nu\) for normalized circle measure, and \(h_q=h([F(\zeta_q):G(\zeta_q)])\) at a primitive root.
For an integer \(n\ge1\) and a nonempty subset \(S\) of its divisors put
\[
 P_S=\prod_{q\in S}\Phi_q,\quad W=\deg P_S,\quad
 V_S=(X^n-1)/P_S,\quad
 I_S=\prod_{\{q,r\}\subset S,\ q<r}|\operatorname{Res}(\Phi_q,\Phi_r)|.
\]
Use \(\|P\|_\infty=\max_{|z|=1}|P(z)|\) and the empty product \(1\).
The combined primitive height satisfies
\[
 \begin{split}
 (W-2d)H-d\log(8\|V_S\|_\infty)-\frac{d(d-1)}{2n}-\log I_S
 &\ \le\sum_{q\in S}\varphi(q)h_q\\
 &\ \le\min\{WH+d\log\|P_S\|_\infty,\ nH+d\log2\}.
 \end{split}                                                        \tag{1}
\]
All heights and sums use the original polynomials \(F,G\), including every conjugate sample at each order.

For every monic real polynomial \(V\) whose roots lie on the circle, counted with multiplicity,
\[
          \sum_{V(z)=0}u(z)\le(\deg V)H+d\log\|V\|_\infty .           \tag{2}
\]
Indeed, for the pencil \(K=F+tG\), \(|t|=1,\ t\ne\pm1\), write its roots as \(\alpha_i\), its leading coefficient as \(a\), and put \(A_i=\max(1,|\alpha_i|),\ w_i=\alpha_i/A_i^2\).
All \(w_i\) are in the open disk by the [reciprocal pencil calculation](Yin_C_G0911_v11.md#pencil).
For a root \(\alpha_i\) outside the circle the circle-root factorization of \(V\) gives \(|V(\alpha_i)|=A_i^{\deg V}|V(w_i)|\), since each root of \(V\) has modulus one.
The same identity holds for interior roots, with \(A_i=1\).
It follows that \(\sum_{V(z)=0}\log|K(z)|=(\deg V)m(K)+\sum_i\log|V(w_i)|\).
The maximum-modulus principle bounds each term of the latter sum above by \(\log\|V\|_\infty\), and Jensen averaging over \(t\) as in the cited calculation proves (2).
The constant polynomial \(V=1\) gives the empty sum.

<a id="index"></a>
## Finite norms and the integral evaluation index

Write \(R=|\operatorname{Res}(F,G)|\) and \(N_q=N(F(\zeta_q),G(\zeta_q))\) for the absolute norm of the common ideal, with unit ideal of norm one.
Then
\[
                       \prod_{q\in S} N_q\ \mid\ R I_S.               \tag{3}
\]
Indeed \(A=\mathbb Z[X]/(P_S)\) embeds by evaluation as a full-rank subring of \(B=\prod_{q\in S}\mathbb Z[\zeta_q]\) with additive index \(I_S\).
For two coprime monic factors \(U,V\) over \(\mathbb Q\), the additive cokernel of the corresponding two-factor map is \(\mathbb Z[X]/(U,V)\), by taking the difference of the two representatives.
Its order is \(|\operatorname{Res}(U,V)|\), by multiplication by \(V\) on \(\mathbb Z[X]/(U)\).
Successively adjoining the factors and using multiplicativity of resultants gives the indicated index.
Set \(J_B=FB+GB\).
The image of \(A\) in \(B/J_B\) is a quotient of \(\mathbb Z[X]/(F,G)\), of size dividing \(R\).
The additive cokernel \(B/(A+J_B)\) is a quotient of \(B/A\), of size dividing \(I_S\).
Since \(|B/J_B|=\prod_{q\in S}N_q\), this proves (3), extending the [comaximal case](Yin_C_G0919_v1.md#interval).

The [full-grid estimate](Yin_C_G0911_v11.md#pencil) bounds \(\sum_{z^n=1}u(z)\) below by \(nH+\log R-2dH-d\log8-d(d-1)/(2n)\).
Subtract (2) for \(V_S\), then subtract \(\sum_{q\in S}\log N_q\) by the [height formula](Yin_C_G0919_v1.md#finite-quotient).
Equation (3) leaves the single loss \(\log I_S\) and proves the lower bound in (1).
For the first upper bound apply (2) to \(P_S\) and use \(N_q\ge1\).
For the other, each complementary primitive orbit has sum of \(u\) at least \(\log|\operatorname{Res}(\Phi_r,F)|\ge0\) by the absence of torsion roots in \(F\).
Discard these orbits and use the full-grid upper bound \(nH+d\log2\).

<a id="full"></a>
## The exact index on a full grid

For \(S\) containing every divisor of \(n\) write \(I_n=I_S\).
The cyclotomic pair formula gives
\[
 \frac{\log I_n}{n}
   =\sum_{p^e\parallel n}\frac{(1-p^{-e})\log p}{p-1}
   =\sum_{\substack{p^j\mid n\\p\ {\rm prime},\ j\ge1}}\frac{\log p}{p^j}.
\]
Indeed at \(p^e\parallel n\) only pairs \(mp^j,mp^k\) with \(0\le j<k\le e\) and \(m\mid n/p^e\) contribute.
Their local exponent is \(\varphi(m)\varphi(p^j)\) by the [cyclotomic resultant formula](../ledger/Yin_L_G0462_v54.md#cyclotomic-clearing).
First summing over \(m\) gives the factor \(n/p^e\), and \(\sum_{k=1}^e\sum_{j<k}\varphi(p^j)=\sum_{k=1}^ep^{k-1}=(p^e-1)/(p-1)\).
Thus the weighted mean \(\bar h_n=n^{-1}\sum_{q\mid n}\varphi(q)h_q\) satisfies
\[
 \left(1-\frac{2d}{n}\right)H-\frac{d\log8}{n}
    -\frac{d(d-1)}{2n^2}-\sum_{p^j\mid n,\ j\ge1}\frac{\log p}{p^j}
 \ \le \bar h_n\le H+\frac{d\log2}{n},                              \tag{4}
\]
where \(p\) in the sum runs over primes.
On any family equipped with one grid \(n\ge(2+\delta)d\) per pair for fixed \(\delta>0\), if \((\log I_n)/n\) is uniformly bounded then boundedness of \(H\) is equivalent to a uniform bound on the chosen grid means.
Indeed the coefficient of \(H\) from below is at least \(\delta/(2+\delta)\), and all other terms after normalization are uniformly bounded.
This includes every choice with a fixed upper bound on the number of prime divisors of \(n\), since \(\log p/(p-1)\le\log2\).

<a id="individual"></a>
## A primitive sample with a bounded prime-to-power part

For one order \(q=n\), take \(S=\{q\}\) in (1).
Then \(I_S=1,\ W=\varphi(q)\), and \(V_S=\Psi_q=(X^q-1)/\Phi_q\).
In particular all prime powers \(q=p^e\), \(e\ge1\), have \(\|\Psi_q\|_\infty=2\), since \(\Psi_q=X^{q/p}-1\).
More generally fix \(s\ge1\) and take \(q=sp^e,\ p\nmid s,\ e\ge1\).
The cyclotomic identity for \(\Phi_{sp^e}\) gives
\[
             \Psi_q(X)=\Psi_s(X^{p^e})\Phi_s(X^{p^{e-1}}).
\]
Thus \(\|\Psi_q\|_\infty\le\|\Psi_s\|_\infty\|\Phi_s\|_\infty\), and \(q/\varphi(q)\le2s/\varphi(s)\).
For fixed \(s,\delta>0\), with \(s\) a positive integer, boundedness of \(H\) is equivalent to uniformly bounded \(h_q\) at one such order with \(\varphi(q)\ge(2+\delta)d\) per pair.
In fact (1) divided by \(\varphi(q)\) has lower coefficient at least \(\delta/(2+\delta)\), with uniformly bounded error, and upper bound at most \(2sH/\varphi(s)+d\log2/\varphi(q)\).
This extends the [single-prime comparison](Yin_C_G0911_v11.md#comparison) to positive prime powers with a fixed coprime multiplier.

## Assessment history

### Decision joint-orbit-heights

| Field | Value |
| --- | --- |
| date | 2026-12-10T11:31 |
| status | proved |
| reason | The integral evaluation index pays for the simultaneous finite losses and gives the stated grid and single-order comparisons. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Joint height inequalities](#union) | Joint height inequalities. |
| argument | [Common-ideal product and integral index](#index) | Common-ideal product and integral index. |
| argument | [Full-grid index and means](#full) | Full-grid index and means. |
| argument | [One primitive order](#individual) | One primitive order. |
| dependency | [Full-grid pencil bounds](Yin_C_G0911_v11.md#pencil) | Full-grid pencil bounds. |
| dependency | [Common-ideal height formula](Yin_C_G0919_v1.md#finite-quotient) | Common-ideal height formula. |
| dependency | [Cyclotomic resultants](../ledger/Yin_L_G0462_v54.md#cyclotomic-clearing) | Cyclotomic resultants. |
| review | [Independent review](../audits/reviews/Yin_R_G1156_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-joint-orbit-heights)
