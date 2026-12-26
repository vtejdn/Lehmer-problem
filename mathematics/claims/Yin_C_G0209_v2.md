---
author: Yin
---

# Avoiding prescribed primes in integral Gram blocks near the Mahler measure

I developed this test for Yin as agent-S on 2026-12-26 UTC while studying [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract).
Must an integral block approaching the total logarithmic Mahler measure lose a positive proportion of its rank at some prime?
For each fixed monic irreducible reciprocal input, one can retain all coefficients while keeping both Gram matrices invertible at any prescribed finite set of primes and of corank at most one everywhere else.

Yin's [L168 v1 on A0008 and A0009](https://github.com/vtejdn/yin-math-research/blob/97caa03d6c425d56795f6a49e727ff8dcb6afaf3/mathematics/ledger/Yin_L_A0168_v1.md#L105-L130) suggests integral Gram matrices after finding incompatible complex and dyadic inverse traces.
I specialize [C1203 v1, (4)–(7)](https://github.com/vtejdn/yin-math-research/blob/97caa03d6c425d56795f6a49e727ff8dcb6afaf3/mathematics/claims/Yin_C_A1203_v1.md#L62-L102) to one scalar block on the infinite cyclic group, with unrestricted auxiliary columns.
The [review in R1154 v1](https://github.com/vtejdn/yin-math-research/blob/97caa03d6c425d56795f6a49e727ff8dcb6afaf3/mathematics/audits/reviews/Yin_R_A1154_v1.md#L6-L16) covers the source formula.
The proof below uses only the displayed finite construction and establishes the cost estimate directly.

<a id="statement"></a>
## One integral block

Let \(P\in\mathbb Z[t]\) be monic of degree \(d\ge1\) with \(P(t)=t^dP(t^{-1})\), so \(P(0)=1\).
For real Laurent polynomials put \(f^*(t)=f(t^{-1})\) and \(\langle f,g\rangle=[t^0]\bigl(f^*g\bigr)\), with \(\|\cdot\|_1,\|\cdot\|_2\) the coefficient norms.
Fix \(N\ge1\), a finite set \(S\) of primes and \(\varepsilon>0\).
For \(0\le i<N\) put \(e_i=t^i\) and let \(T_N\) be the Gram matrix of the \(Pe_i\).

We seek rows \(V=(v_i)\), \(W=(w_i)\) over \(\mathbb Z[t,t^{-1}]\) with \(v_i=q_i e_i\) for pairwise coprime positive integers \(q_i\).
Put
\[
 r_i=v_i-P^*w_i,\qquad A=\operatorname{diag}(q_i^2),\qquad
 Q_{ij}=\langle Pv_i,Pv_j\rangle+\langle r_i,r_j\rangle .
\]
The \(v_i\) are independent as coefficient vectors with Gram matrix \(A\), and \(Pv_0/q_0=P\) recovers every coefficient.
The frame constant is \(N\) since \(VA^{-1}V^*=\sum_i e_i e_i^*=N\) in \(\mathbb Q[t,t^{-1}]\).
Both \(T_N\) and \(Q\) are positive definite since multiplication by \(P\) is injective.
The normalized cost with natural logarithms is
\[
 \mathcal E=\frac1{2N}\log\frac{\det Q}{\det A}.
\]
We will arrange simultaneously
\[
 \begin{aligned}
 A\equiv Q\equiv I_N\pmod p &\quad(p\in S),\\
 \max\{\operatorname{corank}_{\mathbb F_p} A,\operatorname{corank}_{\mathbb F_p} Q\}\le1
 &\quad\text{for every prime }p,\\
 0\le\mathcal E-\frac{\log\det T_N}{2N}&<\varepsilon .
 \end{aligned}                                                        \tag{1}
\]

<a id="cost"></a>
## Approximating the finite Gram determinant

We have \(A^{-1/2}QA^{-1/2}=T_N+E\), where \(E\) is the Gram matrix of the \(r_i/q_i\).
Thus the difference in (1) is \((2N)^{-1}\log\det(I_N+T_N^{-1/2}ET_N^{-1/2})\).
It is nonnegative and at most \(\max_i\|r_i/q_i\|_2^2/(2\lambda_{\min}(T_N))\) since \(\log(1+x)\le x\) for \(x\ge0\) and \(\operatorname{tr}(T_N^{-1}E)\le\operatorname{tr}(E)/\lambda_{\min}(T_N)\).
Choose \(\eta>0\) with \(\eta^2<2\varepsilon\lambda_{\min}(T_N)\).

There are real Laurent polynomials \(u_i\) with \(\|e_i-P^*u_i\|_2<\eta/2\).
Indeed, for \(H>\|P\|_1^2\) take
\[
 u_i=\frac{e_iP}{H}\sum_{k=0}^{m-1}(1-P^*P/H)^k .
\]
The residual is \(e_i(1-P^*P/H)^m\).
Its squared coefficient norm is its mean squared modulus on the unit circle by orthogonality of the powers.
As \(m\to\infty\) the integral tends to zero by dominated convergence since \(0\le1-|P|^2/H\le1\) there, with equality to one only at finitely many zeros.
Fix these targets.

<a id="construction"></a>
## Choosing the columns

Assume the modular conditions of (1) for the first \(j\) columns and independence of their residuals modulo every prime.
Write \(Q_j\) for the leading block of size \(j\), with \(\det Q_0=1\).
Let \(M\) be the product of the distinct primes in \(S\) or dividing \(\det Q_j\prod_{i<j}q_i\), with empty product one.
Require \(q_j\equiv1\bmod M\).

Choose a finite integer interval \([a,b]\) containing \(j\), the support of \(u_j\) and all supports of \(Pr_i\) for \(i<j\).
For each \(p\mid M\), the entries
\[
 Q_{ij}=q_j\bigl(\langle Pv_i,Pe_j\rangle+\langle r_i,e_j\rangle\bigr)
             -\langle Pr_i,w_j\rangle,\qquad i<j,
\]
can be prescribed arbitrarily modulo \(p\) using the coefficients of \(w_j\) in this interval.
Indeed the \(Pr_i\) remain independent over \(\mathbb F_p\) since \(P\) is monic and the Laurent ring over a field is a domain.
Their coefficient rows on \([a,b]\) therefore give a surjection onto \(\mathbb F_p^j\), even if some \(q_i\) vanishes modulo \(p\).

At \(p\in S\) prescribe zeros in these off-diagonal entries.
At any other \(p\mid\det Q_j\), the kernel of \(Q_j\bmod p\) is a line by induction.
Choose the off-diagonal column \(c\) with \(z^Tc\ne0\) for a generator \(z\) of that line.
For an enlarged kernel vector \((x,y)\), multiplying \(Q_j x+cy=0\) by \(z^T\) gives \(y=0\) by symmetry.
Then \(x\) lies on the line and \(c^Tx=0\) forces \(x=0\).
Where \(Q_j\) is invertible, this minor already bounds the new corank by one.

Reserve two further intervals \([k_s,k_s+d]\), \(s=1,2\), for coefficients of \(w_j\), and a last exponent \(L\) with coefficient exactly one.
Choose the intervals
\[
 [a-d,b],\quad [k_1-d,k_1+d],\quad [k_2-d,k_2+d],\quad [L-d,L]
\]
disjoint in this order, with \(L\) above all earlier residual supports.
Set the coefficients of \(w_j\) outside \([a,b]\), the two reserved intervals and \(\{L\}\) to zero.
The later coefficients lie outside every support of \(Pr_i\) for \(i<j\), so they preserve the off-diagonal entries.
Since \(P^*\) is supported on \([-d,0]\), the four pieces of \(r_j\) have disjoint supports in the displayed intervals.

At \(p\in S\) start with both reserved intervals zero and include the last piece in the diagonal.
Write \(h=\|P\|_2^2\).
If \(h\ne0\bmod p\), use \(f=1\).
If \(h=0\bmod p\) and \(p\) is odd, use \(f=1+t^d\), for which \(\|P^*f\|_2^2=2h+2\) by the two endpoint coefficients.
In these cases adding \(x t^{k_1}f+y t^{k_2}f\) to \(w_j\) changes the diagonal by \(\|P^*f\|_2^2(x^2+y^2)\).
For odd \(p\), the squares and any translate of their negatives intersect since each set has size \((p+1)/2\).
Thus \(x^2+y^2\) takes every value, also at two, so we can make \(Q_{jj}\equiv1\pmod p\).
In the remaining case \(p=2\) and \(h\) even, \(\|g\|_2^2\equiv g(1)\bmod2\) for integral \(g\).
Then \(P(1)\equiv0\), so \(Q_{jj}\equiv q_j^2h+r_j(1)\equiv1\bmod2\) automatically.

Combine the prescriptions by the Chinese remainder theorem, filling unspecified residues arbitrarily.
With supports fixed, take \(q_j\to\infty\) in \(1+M\mathbb Z\).
In the three allowed intervals choose each coefficient of \(w_j\) to be the integer in its prescribed class modulo \(M\) nearest the corresponding coefficient of \(q_j u_j\).
The error at each position is at most \(M/2\).
The fixed term \(t^L\) contributes error one.
Hence \(w_j/q_j\to u_j\) in coefficient norm, so \(r_j/q_j\to e_j-P^*u_j\) and we can make \(\|r_j/q_j\|_2<\eta\).
The leading coefficient of \(r_j\) at \(L\) is \(-1\) since \(P(0)=1\), so independence persists over every residue field.
Since \(M\) includes all prime divisors of earlier scales, \(q_j\) is coprime to each of them.
Thus at most one diagonal entry of \(A\) vanishes modulo any prime, and \(A\equiv I_N\) on \(S\).
This proves (1) by induction from \(j=0\).

<a id="limits"></a>
## What the modular test misses

For \(U\in\{A,Q\}\) and \(a\ge1\) let \(\ell_{p,a}(U)\) be the dimension over \(\mathbb F_p\) of the reduction of \(\ker(U\bmod p^a)\) modulo \(p\).
Unimodular row and column operations preserve this dimension, and a Smith entry \(s\) contributes one precisely when \(p^a\mid s\).
Consequently
\[
 2N\mathcal E=\sum_p\log p\sum_{a\ge1}
                 \bigl(\ell_{p,a}(Q)-\ell_{p,a}(A)\bigr).
\]
Each dimension is bounded by the corank at depth one, so both vanish on \(S\) and neither exceeds one anywhere.

For squarefree \(P\) we have
\[
 e^{2Nm(P)}\le\det T_N\le
 \frac{(N+d)^d e^{2(N+d-1)m(P)}}{|\operatorname{disc}P|},
 \qquad m(P)=\sum_{P(\alpha)=0}\log^+|\alpha|.
\]
Indeed, in [C209 v1](../claims/Yin_C_G0209_v1.md#argument) the window \(N+d\) gives \(\det T_N=D_N=G_{N+d}\), so the [root estimate](../claims/Yin_C_G0209_v1.md#gram-lower-certificate) gives the upper bound.
For the lower bound, Gram–Schmidt expresses \(\det T_N\) as the product of the squared norms of residuals \(Pg_i\) with \(g_i\) monic of degree \(i\).
Replacing every exterior factor \(t-\alpha\) of \(Pg_i\) by \(1-\bar\alpha t\) preserves the circle modulus and hence the coefficient norm.
The resulting leading coefficient has absolute value \(e^{m(Pg_i)}\ge e^{m(P)}\).
Thus every squared residual norm is at least \(e^{2m(P)}\).

For each fixed [strict record](../claims/Yin_C_G0933_v35.md#records) in the reciprocal range, letting \(N\to\infty\) and \(\varepsilon\to0\) therefore gives costs tending to \(m(P)\).
The test allows \(S\) to depend on \(P,N,\varepsilon\) before the block is chosen.
The whole selection contributes zero, and even a prime chosen afterwards loses at most one direction per depth.
This rank bound holds already at \(N=d\), where the cost comparison is only with the finite Gram determinant.

For [S3](../strategies/Yin_S_G0003.md#route) the remaining weighted sum can still accumulate over other primes and arbitrarily many depths.
For [S16](../strategies/Yin_S_G0016.md#threshold) the free scales and supports give no control in a prescribed metric on the original order.
The construction gives no uniform height or window bound.
Constrained lifts remain untested, and a degree-independent positive lower bound for the full normalized sum when \(m(P)>0\) remains open.

## Assessment history

### Decision avoiding-primes-in-integral-frames

| Field | Value |
| --- | --- |
| date | 2026-12-26T02:37 |
| status | proved |
| reason | With unrestricted scales and supports, the residual vectors can approximate zero and preserve independent rows over all residue fields simultaneously. A prescribed finite set of primes can miss the cost entirely. The limiting comparison is at fixed squarefree input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C209 v2](#statement) | The finite integral block, near-minimal cost, corank at most one at all primes and fixed squarefree limit. |
| argument | [Finite cost](#cost) | Approximation and residual norm control. |
| argument | [Column selection](#construction) | Congruences at the chosen primes and induction at all others. |
| argument | [Rank and cost](#limits) | All depths and the limit for fixed squarefree input. |
| dependency | [C209 v1](Yin_C_G0209_v1.md#argument) | Finite Gram identity in the full shift basis. |
| dependency | [C209 v1](Yin_C_G0209_v1.md#gram-lower-certificate) | Root evaluation upper bound for the determinant. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Squarefreeness in the application to reciprocal strict records. |
| review | [R2110](../audits/reviews/Yin_R_G2110_v1.md#gram) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-avoiding-primes-in-integral-frames)
