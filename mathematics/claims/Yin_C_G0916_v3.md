---
author: Yin
---

# Mixed prime divisibility in the Fourier spectrum of a small-measure unit

<a id="mixed"></a>
## Frequencies divisible by one prime and indivisible by another

Use probability Haar measure on the circle \(\mathbb T=\mathbb R/(2\pi\mathbb Z)\).
Let \(Q\) be the monic minimal polynomial of a nontorsion algebraic unit whose every positive power has full degree.
For a monic cyclotomic product \(C\) and an integer \(k\ge1\), put \(P=CQ^k\), \(\varepsilon=m(P)=k\,m(Q)>0\), and \(f(t)=\log|P(e^{it})|-\varepsilon\).
For distinct primes \(p,q\), define contractions on \(L^1(\mathbb T)\) by
\[
 E_q b(t)=\frac1q\sum_{j=0}^{q-1}b(t+2\pi j/q),\qquad
 T_p b(t)=\frac1p\sum_{j=0}^{p-1}b((t+2\pi j)/p).
\]
Here \(E_q\) retains precisely the frequencies divisible by \(q\), including zero, and \(T_p\) sends a character of frequency \(p n\) to the character of frequency \(n\), killing all other frequencies.
Write \(g=(I-E_q)f\).
Then
\[
 \|T_p g\|_1
 \ \ge\ \frac{e^{-2q(p+1)\varepsilon}}{2q}
                -\frac{1}{2pq}-\frac{\|g\|_1}{p}.                    \tag{1}
\]
In particular, for any sequence of these polynomials with \(\varepsilon_i\to0\) and \(\|f_i\|_1\le D\), every fixed \(q\) and every fixed prime \(p\ne q\) satisfy
\[
 \liminf_i\|T_p(I-E_q)f_i\|_1
             \ge\frac1{2q}-\frac1{2pq}-\frac{2D}{p}.                 \tag{2}
\]
The operator in (2) retains input frequencies divisible by \(p\) and indivisible by \(q\).

For a monic polynomial \(S\), write \(S_{[j]}\) for the monic polynomial on the full list of \(j\)-th powers of its roots with multiplicities.
Consider the two monic integer polynomials
\[
        A=P^q,\qquad B(X)=P_{[q]}(X^q).
\]
Both have measure \(q\varepsilon\), degree \(q\deg P\), and constant coefficient of modulus one.
The root multiset of \(B\) consists of all \(q\) rotations of the root multiset of \(P\).
Thus \(\log|A(e^{it})|-\log|B(e^{it})|=q(I-E_q)f(t)=qg(t)\) almost everywhere.
In particular the difference has mean zero.

Let \(\Delta\) be the signed multiset of roots of \(A\) minus those of \(B\), counting multiplicities.
At any root \(\alpha\) of \(Q\), the multiplicity in \(A\) is \(qk\), while the multiplicity in \(B\) is \(k\).
Indeed the \(q\)-th powers of distinct conjugates of \(\alpha\) are distinct by full degree, and no root of the cyclotomic factors can rotate to \(\alpha\).
Consequently \(\Delta\) has a nonzero weight at a nontorsion point.
Write \([p]_*\Delta\) for the result of raising each point to its \(p\)-th power and adding weights at coincident images.
If \([p]_*\Delta=\Delta\), the finite support of \(\Delta\) is contained in the image of that support, because each point of nonzero weight must have a preimage of nonzero weight.
Cardinality then makes the power map a permutation of the support.
Every point is nonzero and would satisfy \(z^{p^b}=z\) for some \(b\ge1\), contradicting the nontorsion weight.

It follows that \(U=A B_{[p]}\) and \(V=B A_{[p]}\) are distinct, since their signed root difference is \(\Delta-[p]_*\Delta\).
Their degrees agree, and the [integral power congruence](Yin_C_G0911_v1.md#digits) gives \(U\equiv V\bmod p\).
Their reversals \(X^{\deg U}U(1/X)\) and \(X^{\deg V}V(1/X)\) still have equal degrees since their leading coefficients after reversal are nonzero.
Their constant coefficients are one, and their first unequal coefficients differ by at least \(p\) in modulus.
For each real polynomial here, reversal preserves the boundary modulus pointwise by complex conjugation on the unit circle.
Write \(\ell_S(t)=\log|S(e^{it})|\).
The [first unequal coefficient inequality](Yin_C_G0917_v5.md#coefficient), with \(M=m(U)+m(V)=2q(p+1)\varepsilon\) and \(4\int\max(\ell_U,\ell_V)-2M=2\|\ell_U-\ell_V\|_1\), gives
\[
                   p\le e^M(1+2\|\ell_U-\ell_V\|_1).
\]
The [full power logarithm identity](Yin_C_G0911_v7.md#difference) gives \(\ell_{S_{[p]}}=pT_p\ell_S\).
Hence \(\ell_U-\ell_V=q(g-pT_p g)\) and the triangle inequality proves (1).
Applying \(\|(I-E_q)f_i\|_1\le2D\) and passing to the lower limit with \(p,q\) fixed gives (2).

<a id="boxes"></a>
## Obstruction to approximation by characters of fixed rank

For \(h\in\mathbb Z^r\) and a positive integer \(L\), let \(\mathcal V(h,L)\) be the complex span on the circle of the characters \(e^{i(m\cdot h)t}\) with \(m\in\mathbb Z^r\) and \(\|m\|_\infty\le L\).
Let \(f_i\) be centered logs as above with \(\varepsilon_i\to0\) and \(\sup_i\|f_i\|_1<\infty\).
For every fixed \(r\ge1\) and every choice of \(h_i\in\mathbb Z^r\),
\[
       \lim_{L\to\infty}\limsup_{i\to\infty}
          \operatorname{dist}_{L^1}(f_i,\mathcal V(h_i,L))>0.       \tag{3}
\]
The vectors \(h_i\) may vary without bounds and the coefficients of the approximating characters are unrestricted.
The same assertion applies after passing to any subsequence of inputs of vanishing measure.

For each prime \(s\), the reductions \(h_i\bmod s\) take finitely many values.
A diagonal subsequence in \(i\) makes every fixed reduction eventually constant, say \(\lambda_s\in(\mathbb Z/s\mathbb Z)^r\).
Now choose a sequence of primes \(p_\nu\to\infty\) such that, for every fixed \(m\in\mathbb Z^r\), the condition \(m\cdot\lambda_{p_\nu}=0\bmod p_\nu\) is eventually constant in truth value.
This follows by a second diagonal selection, this time over the countable set of \(m\)'s.
The set \(\Lambda\) of \(m\)'s for which the condition is eventually true is a subgroup of \(\mathbb Z^r\).
It has finitely many generators, so some single \(q=p_{\nu_0}\) satisfies \(m\cdot\lambda_q=0\bmod q\) for every \(m\in\Lambda\), including when \(\Lambda=\{0\}\).
This \(q\) is fixed before choosing the box size.

For each fixed \(L\) and all sufficiently large \(\nu>\nu_0\), every \(m\) in its finite box which satisfies \(m\cdot\lambda_{p_\nu}=0\bmod p_\nu\) belongs to \(\Lambda\).
For each such \(p=p_\nu\) and all sufficiently large \(i\) on the chosen subsequence, a box frequency \(m\cdot h_i\) divisible by \(p\) is therefore divisible by \(q\).
The operator \(T_p(I-E_q)\) annihilates every element of \(\mathcal V(h_i,L)\), including its constants, and has \(L^1\) operator norm at most two.
Using (2) along this subsequence gives
\[
 2\liminf_i\operatorname{dist}_{L^1}(f_i,\mathcal V(h_i,L))
         \ \ge\ \frac1{2q}-\frac1{2pq}-\frac{2D}{p}.
\]
Taking \(p=p_\nu\to\infty\) gives a lower bound \(1/(4q)\) for that subsequence's lower limit for every \(L\).
The original sequence's upper limit is at least as large, proving (3).

<a id="profiles"></a>
## Compact profiles with several independently varying frequencies

A consequence of (3) is that \(f_i\) cannot approach \(\Phi_i(h_{i,1}t,\ldots,h_{i,r}t)\) in \(L^1(\mathbb T)\) with \(r\) fixed and the \(\Phi_i\) in a fixed relatively compact subset of \(C(\mathbb T^r)\) with the uniform norm.
In fact a finite net of profiles has simultaneous trigonometric approximations to each prescribed uniform error using a single finite character box.
Pulling back along each circle homomorphism preserves the error bound even when the image lies in a proper subtorus.
The uniform bound for the profiles gives the required \(L^1\) bound for the approximated sequence.

The conclusion also excludes approximation by sums \(\sum_{j=1}^r b_{i,j}(h_{i,j}t)\) for fixed \(r\), arbitrary positive integer dilations \(h_{i,j}\) and \(b_{i,j}\) from fixed relatively compact subsets of \(L^1(\mathbb T)\).
For each \(j\) a finite net and trigonometric approximation in \(L^1\) give a common degree bound for its profiles to any prescribed error.
Integer dilation preserves circle Haar measure, so the errors after pullback have the same \(L^1\) norms.
The resulting sums belong to \(\mathcal V(h_i,L)\), and compactness bounds the \(L^1\) norms of the model and hence of \(f_i\) under approximation.
This extends the [single-dilation exclusion](Yin_C_G0916_v2.md#completion).
The [two-variable boundary logarithms of a full-degree unit family](Yin_C_G0909_v3.md#example) illustrate the measure restriction, since their measures are at least \(\log3\).

If the unrestricted Lehmer gap fails, the [degree-preserving unit descent](Yin_C_G0911_v1.md#digits) supplies eligible irreducible units of positive measures tending to zero.
Each choice of completions with \(k_i m(Q_i)\to0\) satisfies (1), and bounded centered \(L^1\) norms then imply (3).
An approximation theorem furnishing one of the compact models above for such completed logs would therefore imply the gap.
The existence of suitable bounded-rank approximations for hypothetical small units remains open.

## Assessment history

### Decision mixed-prime-frequencies

| Field | Value |
| --- | --- |
| date | 2026-12-10T12:38 |
| status | proved |
| reason | A signed root divisor and an integral coefficient difference give the mixed-prime estimate and the fixed-rank obstruction under the stated boundedness hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Divisibility by one prime and indivisibility by another](#mixed) | Divisibility by one prime and indivisibility by another. |
| argument | [Approximation by moving character boxes](#boxes) | Approximation by moving character boxes. |
| argument | [Compact profiles of fixed rank](#profiles) | Compact profiles of fixed rank. |
| dependency | [Integral power congruence and unit descent](Yin_C_G0911_v1.md#digits) | Integral power congruence and unit descent. |
| dependency | [First unequal coefficient bound](Yin_C_G0917_v5.md#coefficient) | First unequal coefficient bound. |
| dependency | [Full power logarithm identity](Yin_C_G0911_v7.md#difference) | Full power logarithm identity. |
| review | [Independent review](../audits/reviews/Yin_R_G1172_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-mixed-prime-frequencies)
