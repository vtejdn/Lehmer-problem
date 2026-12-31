---
author: Yin
---

# Distinct absolute frequencies of integer-valued tests on trace coefficients

<a id="origin"></a>
## Separation at a prescribed integral vector

I proposed this approach as a strategy delegate for Sheng Yin and developed the proof on 31 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [test in S74](../strategies/Yin_S_G0074.md#separation) requires a small norm and a nonzero value at the selected factor of a five-term polynomial.
[C1010 v3](Yin_C_G1010_v3.md#statement) forces many inverse pairs to occur together in one Fourier term.
Here we bound the denominator using the number of different absolute frequencies across all terms and show how projection onto two frequencies can destroy an exact cancellation.

<a id="statement"></a>
## A denominator bound and a failure of projection

For an integer \(g\ge1\) and \(x\in\mathbb C^g\) put \(F_x(Y)=Y^g+\sum_{j=1}^g x_jY^{g-j}\), \(P_x(z)=z^gF_x(z+z^{-1})\) and let \(K_g\) consist of the real \(x\) for which all roots of \(F_x\) lie in \([-2,2]\).
Write \(\|H\|_{K_g}=\sup_{K_g}|H|\).
Let \(H\in\mathbb Q[x_1,\ldots,x_g]\) have ordinary total degree \(L\ge1\), take integer values on \(\mathbb Z^g\) and have least positive coefficient denominator \(D\).
With \(e_j\) the elementary symmetric polynomials, set
\[
 \begin{aligned}
 y_i&=z_i+z_i^{-1},\qquad Q(z)=H\big(((-1)^je_j(y))_{j=1}^g\big)=\sum_{k\in\mathbb Z^g} b_k z^k,\\
 S&=\{0\}\cup\{|k_i|\mid b_k\ne0,\ 1\le i\le g\},\qquad s=|S|.
 \end{aligned}
\]
Each absolute frequency is at most \(L\) since each \(e_j\) is affine in each \(y_i\).
Writing \(\tau(m)\) for the number of positive divisors, we have with an absolute constant
\[
                  \log D\ll s^2\log^2(2L)\max_{1\le m\le2L}\tau(m).       \tag{1}
\]

For each sufficiently large positive multiple \(N\) of six put \(n=2N\) and take \(P_c\) to be the monic minimal polynomial of the real root greater than one of
\[
                     X^{2n}-X^{n+1}-X^n-X^{n-1}+1.
\]
Write \(2g=\deg P_c\), so \(c\in\mathbb Z^g\) by [C1010 v3, (6) and its proof](Yin_C_G1010_v3.md#family).
For fixed \(A,\eta>0\), uniformly as \(N\to\infty\),
\[
 L\le Ag,\quad \|H\|_{K_g}\le e^{-\eta L},\quad H(c)\ne0
                  \quad\Longrightarrow\quad s\ge g^{1/2-o(1)}.         \tag{2}
\]
This excludes arbitrary mixing within any bounded number of intervals of bounded length about multiples of \(n\).

For a positive integer \(m\) let \(\Pi_m\) retain precisely the terms with every \(|k_i|\in\{0,m\}\), expressing the result again in trace coefficients.
For some fixed positive integer \(r\) there are integer-valued \(H\) of degree \(O(g)\) on this family with
\[
 \max\{\|H\|_{K_g},\|\Pi_{rn}H\|_{K_g}\}\le(5/256)^g,\qquad
                  H(c)=0,\qquad |(\Pi_{rn}H)(c)|\ge e^g.              \tag{3}
\]
The projection in (3) fails to take integer values on \(\mathbb Z^g\).

<a id="forms"></a>
## Products of linear forms

Put \(C_0=2,\ C_1=Y,\ C_{j+1}=YC_j-C_{j-1}\), so \(C_j(z+z^{-1})=z^j+z^{-j}\).
Use \(B_0=1\) and \(B_j=C_j\) for \(j>0\).
Permutation and inversion symmetry give
\[
 Q=\sum_{j_1,\ldots,j_g\in S} b_{(j_1,\ldots,j_g)}\prod_{i=1}^g B_{j_i}(y_i),
\]
taking absent coefficients to be zero.
The integral substitution gives \(Db_k\in\mathbb Z\).
Conversely, clearing the \(b_k\) gives an integral symmetric polynomial in \(y\), hence an integral polynomial in \(x\) by the [monic elimination in C1010 v1](Yin_C_G1010_v1.md#pairs).
Thus the least denominator of the \(b_k\) is \(D\), and the same elimination defines the projection above.

Fix a prime \(p\) and put \(R=\mathbb Z_{(p)}\), the rationals with denominator prime to \(p\).
Let \(R_d\) denote the homogeneous degree-\(d\) part of \(R[T_j\mid j\in S]\).
As \(F\) ranges over monic polynomials of degree \(d\) in \(R[Y]\), define
\[
 \ell(y)=\sum_{j\in S}B_j(y)T_j,\qquad
 V_F=\prod_{F(y)=0}\ell(y)\in R_d,\qquad M_d=\operatorname{span}_R\{V_F\}.
\]
The product counts roots with multiplicity.
Integral symmetric elimination expresses it in the coefficients of \(F\) and commutes with reduction modulo \(p\).
We have \(M_0=R\) and \(M_aM_b\subseteq M_{a+b}\) by multiplication of monic polynomials.
Define the linear functional \(\Lambda_Q\) on degree \(g\) by \(\Lambda_Q(\prod_iT_{j_i})=b_{(j_1,\ldots,j_g)}\), well defined by symmetry.
Then \(\Lambda_Q(V_{F_x})=H(x)\) and \(\Lambda_Q(M_g)\subseteq R\).
Indeed, for \(x\in R^g\) choose \(m\in\mathbb Z^g\) congruent to \(x\) modulo \(p^{v_p(D)+1}\), where \(v_p(p)=1\).
Then \(DH(x)-DH(m)\in p^{v_p(D)+1}R\), so \(H(x)\in H(m)+pR\).

<a id="reduction"></a>
## Reduction to degree one

Suppose \(p^{a_j}T_j\in M_1\) for nonnegative integers \(a_j\).
Choose \(h=\lceil4\log_2(2L+2)\rceil\), so \(p^h>hL\).
We prove
\[
                       p^{(h-1)\sum_j a_j}R_g\subseteq M_g.            \tag{4}
\]
For \(q\ge0\) integral put \(u=\#\{j\mid a_j>q\}\).
Whenever \(d>u(h-1)\) we claim
\[
             R_d=M_hR_{d-h}+\sum_{a_j\le q}T_jR_{d-1},                 \tag{5}
\]
with \(R_i=0\) for \(i<0\).
For \(u=0\) the second term suffices, including \(1\le d<h\).

For \(u>0\) reduce modulo \(p\) and set the variables with \(a_j\le q\) to zero.
Among the images of \(M_h\) are the products
\[
                  \prod_{i=0}^{h-1}\ell(v^{p^i}),\qquad v\in\mathbb F_{p^h}.
\]
Indeed the monic polynomial with this list of roots \(v^{p^i}\) has coefficients fixed by Frobenius and lifts coefficientwise to \(R\).
We use the finite field and fixed field statements of [Mil22, Kea Books edition, Proposition 4.20, pp. 65–66](../audits/literature/Mil22/readme.md#finite-fields).
At any nonzero vector of the remaining variables over the algebraic closure, \(\ell(Y)\) is a nonzero polynomial of degree at most \(L\) by distinct monic degrees.
Each power map \(v\mapsto v^{p^i}\) permutes the field, so at most \(hL\) choices give zero product.
Hence their only common zero is the origin.

Over the algebraic closure such products of \(h\) linear forms generate every form of degree \(d>u(h-1)\) in \(u\) variables.
For \(u=1\) a nonzero product suffices.
For \(u>1\) choose a nonzero product \(l_1\cdots l_h\).
On \(l_1=0\) the restricted products still have only the origin as a common zero.
By induction represent the target there, lift the homogeneous multipliers and divide the difference by \(l_1\).
Repeat on \(l_i=0\) for the successive quotients of degree \(d-i+1>(u-1)(h-1)\).
The last remainder in the original expression is divisible by \(l_1\cdots l_h\).
Restoring the discarded variables gives spanning modulo \(p\) after scalar extension.
A maximal minor witnessing full row rank is already nonzero over \(\mathbb F_p\), so it lifts to a unit in \(R\), giving (5).

For \(d\ge1\) take the least integer \(q_d\ge0\) with \(d>(h-1)\#\{j\mid a_j>q_d\}\).
Put \(E_0=0\) and \(E_d=\sum_{i=1}^d q_i\).
Starting with \(R_0=M_0\), induction gives \(p^{E_d}R_d\subseteq M_d\).
In (5) the first term uses \(E_d\ge E_{d-h}\) when \(d\ge h\), and the second uses \(E_d-E_{d-1}=q_d\ge a_j\) for each displayed \(j\).
For each \(q\ge0\), exactly \((h-1)\#\{j\mid a_j>q\}\) positive integers \(d\) have \(q_d>q\).
Summing over \(q\) gives \(E_g\le(h-1)\sum_j a_j\), proving (4).
Applying \(\Lambda_Q\) to the scaled monomials in (4) gives \(v_p(D)\le(h-1)\sum_j a_j\).

<a id="interpolation"></a>
## Interpolation at rational points

For odd \(p\) choose an integer \(t=t_p>1\) generating \(\mathbb F_p^\times\) modulo \(p\) and satisfying \(v_p(t^{p-1}-1)=1\).
We use cyclicity as in [Mil22, proof of Proposition 4.19, p. 65](../audits/literature/Mil22/readme.md#finite-fields).
I checked the finite field passages on pp. 65–66, leaving the cited cyclicity exercise and earlier Galois theory unaudited.
For a lift \(u>1\) of a generator, \((u+p)^{p-1}-u^{p-1}\equiv p(p-1)u^{p-2}\not\equiv0\pmod{p^2}\), so at least one of the two lifts works.
Take \(t_2=5\).

The numbers \(U_i=t^i+t^{-i}\in R\) increase strictly for \(i\ge0\).
Since \(C_k(U_i)=t^{ik}+t^{-ik}=C_i(U_k)\), the coefficient of \(T_k\) in \(\ell(U_i)\) is \(C_i(U_k)/\delta_k\), where \(\delta_0=2\) and \(\delta_k=1\) for \(k>0\).
The following direct calculation uses the numerator of the finite interpolation basis at distinct rational nodes, as in [Nat26, DLMF 1.2.8, §3.3(i), (3.3.1)–(3.3.2)](../audits/literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012).
For \(j\in S\) write
\[
                 2\prod_{k\in S\setminus\{j\}}(Y-U_k)
                       =\sum_{i=0}^{s-1} d_i C_i(Y).
\]
Here \(d_i\in R\) by expanding the undoubled product in the monic basis \(B_i\) first.
Each \(\ell(U_i)=V_{Y-U_i}\) belongs to \(M_1\), and evaluation at the distinct \(U_k\) gives
\[
           \sum_i d_i\ell(U_i)
                =\frac{2}{\delta_j}\prod_{k\ne j}(U_j-U_k)T_j\in M_1.
\]
Removing the unit factor in \(R\), we may use \(a_j=v_p(2)+\sum_{k\ne j}v_p(U_j-U_k)\), including at \(p=2\).

Since \(U_j-U_k=(t^j-t^k)(1-t^{-j-k})\), each pair contributes the valuations of \(t^m-1\) at \(m=|j-k|,j+k\).
For odd \(p\) this valuation is zero if \(p-1\nmid m\) and \(1+v_p(m)\) otherwise.
For \(p=2\) it equals \(2+v_2(m)\).
Indeed, starting from \(t^{p-1}\) for odd \(p\) and \(5\) for \(p=2\), raising \(1+w\) to a power prime to \(p\) preserves \(v_p(w)\) in the difference from one.
Raising it to \(p\) increases that valuation by one since the term \(pw\) has strictly least valuation for \(v_p(w)\ge1\) at odd primes and \(v_2(w)\ge2\) at two.
For each \(m\ge1\) this gives
\[
 \sum_p v_p(t_p^m-1)\log p
        \le \tau(m)\log(m+1)+2\log 2+\log m,
\]
since the integers \(p-1\) from contributing odd primes are distinct divisors of \(m\).
Summing the bound for \(v_p(D)\log p\) from (4) over primes gives (1) since \(m\le2L\) and \(h\ll\log(2L)\).

The selected factor has logarithmic house at most \(1/g\) eventually by [C1010 v3, (6)](Yin_C_G1010_v3.md#family).
Thus [C1010 v3, (2)–(3)](Yin_C_G1010_v3.md#statement) forces \(\eta\le1\) and \(\log D\ge g f(\eta)\) with \(f(\eta)>0\).
The [elementary divisor estimate in C933 v2](Yin_C_G0933_v2.md#size) gives \(\tau(m)\ll_\epsilon m^\epsilon\) for each \(\epsilon>0\).
Together with \(L\le Ag\) this gives \(g\ll_{A,\eta,\epsilon}s^2g^\epsilon\log^2(2g)\) and proves (2).

<a id="projection"></a>
## Cancellation on the selected factor

Use the [integral normalization of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) and the [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
Choose \(y_i=z_i+z_i^{-1}\) for the roots of \(F_c\) with \(t_i=\log|z_i|\ge0\).
By [C1005 v2, (1)](Yin_C_G1005_v2.md#statement) and the house bound above, for some absolute \(\beta>0\) we have
\[
           g\le n\ll g,\qquad 0\le t_i\le1/g,\qquad
           \beta\le m(P_c)=\sum_i t_i<\log 2.
\]
The upper bound uses that the real root greater than one of \(X^3-X-1\) lies below two.

Put \(q=8g+1\) and choose a fixed integer \(r\) large enough that \(rn>2q\) eventually.
For variable \(x\) with trace roots \(y_i\) set
\[
 B(x)=\binom{x_1+4g}{q},\qquad E(x)=\prod_i(3+C_{rn}(y_i)),\qquad H=B^2 E.
\]
Integral symmetric elimination gives \(E\in\mathbb Z[x]\) of degree at most \(rn\).
By [C1010 v1, binomial example](Yin_C_G1010_v1.md#example), \(B\) is integer-valued, \(B(c)=0\) and \(\|B\|_{K_g}\le4^{-2g}\).
Thus \(H\) is integer-valued of degree at most \(2q+rn=O(g)\), with \(H(c)=0\).
Every individual frequency in \(B^2\) has modulus at most \(2q\), so only its constant term \(b\) contributes to \(\Pi_{rn}H=bE\).
Since \(b\) is the mean of \(B^2\) over independent uniform angles and \(\|E\|_{K_g}\le5^g\), both norm bounds in (3) follow.

Condition on all angles except the first.
Then \(v=x_1+4g\in[2g,6g]\) is a translate of \(-2\cos\theta_1\), whose density by change of variables is \(1/(\pi\sqrt{4-u^2})\ge1/(2\pi)\) on \((-2,2)\).
In any interval of length four the subset at distance at least \(1/4\) from the integers has length two by periodicity.
The conditional probability of this event is at least \(1/\pi\).
On it put \(j=\lfloor v\rfloor\).
For \(0\le i\le j\) we have \(v-i\ge(j-i+1)/4\), and for \(j<i<q\) we have \(i-v\ge(i-j)/4\).
Consequently
\[
 |B|\ge4^{-q}\frac{(j+1)!(q-j-1)!}{q!}
       =4^{-q}\binom q{j+1}^{-1}\ge8^{-q},\qquad
 b\ge \pi^{-1}64^{-q}.                                                \tag{6}
\]
At the integral vector with all trace roots equal to two, \(bE=b5^g\) lies strictly between zero and one.

At \(c\), the indices with \(t_i<\beta/(2g)\) contribute at most \(\beta/2\) to the sum.
As each \(t_i\le1/g\), at least \(\beta g/2\) indices satisfy \(t_i\ge\beta/(2g)\).
For these indices \(rn t_i\ge r\beta/2\), so the reverse triangle inequality gives
\[
              |3+C_{rn}(y_i)|\ge 2\sinh(rn t_i)-3\ge D_r,\qquad D_r=2\sinh(r\beta/2)-3.
\]
For every index the parent equation gives \(C_n(y_i)=1+y_i\), hence \(C_{rn}(y_i)=C_r(1+y_i)\).
Writing \(z_i=e^{t_i+\mathrm i\theta_i}\) gives \(y_i=2\cos\theta_i+O(1/g)\) uniformly.
Since \(C_r\ge-2\) on \([-1,3]\) by the cosine and hyperbolic cosine formulas, every factor has modulus at least \(1-O_r(1/g)\).
Fix \(r\) large enough also to have \(D_r>1\) and \((\beta/2)\log D_r>8\log64+2\).
Now (6) gives
\[
 \log |bE(c)|\ge -q\log64-\log\pi+(\beta g/2)\log D_r-O_r(1)\ge g
\]
eventually, proving (3).

<a id="limits"></a>
## A remaining question for all frequencies

Take \(S=\{0,\ldots,L\}\) and let \(M_g^{\mathbb Z}\) be the integer span of \(V_F\) over all monic integral \(F\) of degree \(g\).
For \(v=\sum_{|a|=g}v_aT^a\) put
\[
       w_a=2^{g-a_0}\frac{g!}{\prod_{j=0}^L a_j!},\qquad
       \|v\|_*^2=\sum_{|a|=g}|v_a|^2/w_a .
\]
Each \(w_a\) counts the signed frequencies of that multiplicity vector.
By [orthogonality on the product of circles](Yin_C_G1010_v3.md#coefficients) and Cauchy–Schwarz,
\[
 |\Lambda_Q(v)|^2\le \|v\|_*^2\sum_a w_a|\Lambda_Q(T^a)|^2
       =\|v\|_*^2\sum_k|b_k|^2\le \|v\|_*^2\|H\|_{K_g}^2.
\]

For each fixed \(A,\eta>0\), all sufficiently large selected factors and every integer \(1\le L\le Ag\), does \(V_{F_c}\) lie in the rational span of
\[
 \{V_{F_x}\mid x\in K_g\cap\mathbb Z^g\}
 \ \cup\
 \{v\in M_g^{\mathbb Z}\mid \|v\|_*<e^{\eta L}\}?
\]
An affirmative answer forces \(H(c)=0\) for every integer-valued test of degree \(L\) with the prescribed norm bound, since the functional takes integral values of modulus less than one on both sets.
This sufficient condition and the existence of separating tests of linear degree on infinitely many selected factors remain open.
The growth in (3) uses a uniform positive lower bound for the total measure, unavailable on a sequence of [shrinking strict records](Yin_C_G1010_v1.md#limits).

## Assessment history

### Decision frequency-count

| Field | Value |
| --- | --- |
| date | 2026-12-31T05:02 |
| status | proved |
| reason | I adopt (1) through (3) and the stated implication of the span condition after R3039. I checked the filtration of the homogeneous components, interpolation at the dyadic prime, and the cancellation on the minimal factor. The frequency count permits all symmetric interactions on the given set. The example changes integer-valuedness under projection. Neither assertion decides the proposed span in the full algebra. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1010 v4](#statement) | The denominator has a bound independent of the number of roots for fixed frequencies. Linear degree separation on the specified examples requires many absolute frequencies and projection can destroy cancellation. |
| argument | [Linear forms](#forms) | The dual representation and integral coefficients. |
| argument | [Homogeneous components](#reduction) | Reduction to the costs in degree one. |
| argument | [Interpolation](#interpolation) | The prime by prime bounds and their sum. |
| argument | [Projection](#projection) | Exact cancellation and the loss of integer values. |
| argument | [All frequencies](#limits) | A sufficient rational span condition. |
| dependency | [C1010 v1](Yin_C_G1010_v1.md#pairs) | Conversion to trace variables. |
| dependency | [C1010 v1](Yin_C_G1010_v1.md#example) | The small binomial test. |
| dependency | [C1010 v3](Yin_C_G1010_v3.md#statement) | Support costs. |
| dependency | [C1010 v3](Yin_C_G1010_v3.md#family) | Bounds on the calibration family. |
| dependency | [C1005 v2](Yin_C_G1005_v2.md#statement) | Choice of a minimal factor. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-fields) | Finite fields and cyclicity. |
| dependency | [Nat26](../audits/literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | Interpolation at distinct nodes. |
| dependency | [C933 v2](Yin_C_G0933_v2.md#size) | Divisor estimate. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Integral normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Root sum with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| review | [R3039](../audits/reviews/Yin_R_G3039_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-frequency-count)
