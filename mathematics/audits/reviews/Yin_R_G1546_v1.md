---
author: Yin
---

# Independent review of the finite Euler generator bound

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of (3) and (4) and the stated consequences under precisely (1)–(2).**
I found no mathematical gap or unresolved source premise in [C147 v213](../../claims/Yin_C_G0147_v213.md#statement).
The estimate controls the number and squared exponents of the exceptional generators.
At fixed \(M,L\) their orders \(n_j\) and the position of the last exception can both be arbitrarily large.

At 2026-12-12T22:26 UTC I completed the whole-proof assessment as a separate Codex reviewer for Yin, the human record author.
I took no part in development or repair and received the fixed target and checking scope without proposer discussion, defenses or prior verdicts.
I checked the entire candidate at SHA-256 `D680CD882A5F568F67EEA2E0C2B095C272859AE5431067E98F642C654B8E1916`.
I formed my findings from the statement, proof and required input passages before comparing earlier findings.
This is a mathematical review only and makes no adoption or Task decision.

### Finite data and analytic estimates

Expansion of \(-a_d\log(1-z^d)\) gives \(a_d/h\) at \(m=dh\), with no constant.
The integral for \(g_\pm\) expands locally uniformly on the disk because \(\sigma_\pm\) is finite.
Its coefficient at \(m\) is \(\widehat{\sigma_\pm}(m)\), with no doubling and no requirement of absolute continuity.
Near zero,
\[
 -\log D_\lambda(z)=\sum_{m\ge1}
       (\lambda^m-\bar\lambda^{-m})z^m/m .
\]
Thus (1) gives
\[
 E'=g_+'-g_-'-\sum_\lambda w_\lambda D_\lambda'/D_\lambda+O(z^N).
\]
The possible constant mass disappears under differentiation.
The exterior series need only hold near zero, even when their coefficients grow exponentially.
Multiplication by \(T/L\) and integration from zero give \(V=I(T,E)/L+O(z^{N+1})\).

For (5), circular Parseval followed by nonnegative radial integration gives weight
\(4k^2\int_0^1 r^{2k-1}\log(1/r)\,dr=1\) for each \(k>0\) in the squared norm.
This works also before finiteness of the output norm is known.
Using \((I(U,W))'=UW'\) and the zero constant proves the estimate with constant one for bounded \(U\) and \(W-W(0)\in H^2\), covering every use.

The kernel in \(g_\pm\) has positive real part, and \(0\le g_\pm(0)\le L\).
Hence \(\|u_\pm\|_\infty\le1\) and \(u_\pm(0)\ge1/2\).
For a sublist \(A\) of occurrences put \(M_A=\sum_{\lambda\in A}\log|\lambda|\).
On the unit circle \(|1-\lambda z|=|\lambda||1-z/\bar\lambda|\), and the denominator has no zero on the closed disk.
Consequently \(\|D_A\|_\infty=e^{M_A}\), \(\|T\|_\infty\le1\) and \(T(0)\ge e^{-M}/16=\sqrt\tau\).
The quotient \(T/D_A=e^{-M}D_{\Lambda\setminus A}u_+^2u_-^2\) is analytic with norm at most \(e^{-M_A}\).
This cancels the interior poles even at coincident points with different weights.

In \(V'\) each measure term is, up to sign, \(e^{-M}D u_\mp^2 u_\pm'\) since \(u_\pm^2g_\pm'/L=-u_\pm'\).
Its centered primitive costs at most one by (5) and \(\|u_\pm-u_\pm(0)\|_{H^2}\le1\).
Since \(\sum_{\lambda\in A}D_\lambda'/D_\lambda=D_A'/D_A\), the primitive of \(T\) times this sum is \(I(T/D_A,D_A)\), with norm at most
\[
 e^{-M_A}\|D_A-1\|_{H^2}
       =e^{-M_A}\sqrt{e^{2M_A}-1}\le1 .
\]
Integrating the subsets \(w_\lambda>s\) and \(-w_\lambda>s\) with opposite signs over \(0\le s\le B\) recovers each real weight and costs at most \(2B/L\) after scaling.
There are only finitely many intervals of constant subsets up to endpoints.
Thus \(\|V\|_{H^2}\le2+2B/L\le4\).
The empty list gives \(D=1\) and \(B=M=0\).
Every exterior occurrence contributes to \(M\), including repeats and zero weights, but no additional factor for the list length and no smallness assumption on \(M\) enter the bound.

### One probability for all earlier indices

For the fixed \(j\) in (8) the unnormalized density is nonnegative and even.
Each factor has coefficients \(c(h)=\sum_a s_a s_{a+h}\) at \(h n_l\) for \(|h|\le R-1\), and zero elsewhere.
The coefficients are nonnegative, so the constant coefficient of the product is at least the product of the positive constant coefficients.
The Fourier support is contained in \(S_{j-1}\).
Division by the mean gives a probability with real even Fourier coefficients in \([0,1]\).

For the zero extension of \(s\) the neighbor inequality is equality on \(1,\ldots,R\) and follows from nonnegativity elsewhere.
Multiply it at \(a+h\) by \(s_a\) and sum over \(a\).
This gives the same inequality for \(c(h)\), hence for the full factor sequence with shifts \(\pm n_l\), including the other residue classes.
Convolution with the coefficient sequences of the other factors preserves the inequality since shifts commute with convolution and all coefficients are nonnegative.
All representations of a frequency add, including when there are relations.
At zero, evenness and normalization give \(\widehat\rho(n_l)\ge\cos\theta\) simultaneously for every \(l<j\).
Therefore the left side of (8) is \(2(1-\widehat\rho(n_l))\le\theta^2\).
For \(j=1\) the empty product gives Haar probability.

### Rotation, separation and the constant

By (6), \(V_x'=e(x)V'(e(x)z)=T_x E_x'/L+O(z^N)\).
Comparing derivatives and using the zero constants gives
\[
 I(T_x,V)-I(T,V_x)
      =L^{-1}I(T_xT,E-E_x)+O(z^{N+1}).
\]
Taking any coefficient through \(N\) and averaging involves only finite Taylor sums.
For \(n=n_j\) exceptional, \(0\in S_{j-1}\) implies \(n\notin S_{j-1}\).
The current column contributes \(T(0)^2a_n(1-e(nx))/L\) before averaging and \(T(0)^2a_n/L\) afterwards.
Higher columns have no term at \(n\).

For an earlier \(m=n_l\), \(|1-e(hmx)|\le\min(hd_x,2)\).
The squared norm of the logarithmic difference is at most \(\sum_{h\ge1}\min(d_x^2,4/h^2)\).
The decreasing integral bound, split at \(2/d_x\), is \(4d_x\), with zero handled directly.
Since \(\|T_xT\|_\infty\le1\), (5) bounds a single coefficient by \(2\sqrt{d_x}\) before the factor \(|a_m|/L\).
The average of \(\sqrt{d_x}\) is at most \((\int d_x^2\,d\rho)^{1/4}\le\sqrt{\pi/(R+1)}\).
Writing \(W=W_{j-1}\), the total error is at most
\[
 \frac{2W}{L}\sqrt{\frac{\pi}{R+1}}
 \le \frac{\sqrt\pi}{4}\frac{W}{1+W}\frac{\tau}{L}
 \le \frac{\tau}{2L}.
\]
Together with \(T(0)^2\ge\tau\) and \(|a_n|\ge1\) this gives (9).

In the direct expansion, differentiation and integration give \(m/n\) on \(V[m]T[n-m]\).
The phase difference is \(e((n-m)x)-e(mx)\), giving exactly the displayed Fourier difference by evenness.
Its modulus after averaging is at most one.
Nonzero terms require at least one frequency in \(S_{j-1}\) by Fourier support, and two would give a forbidden sum.
If that frequency is \(s\), the other is \(n_j-s\), which uses coefficient one at \(n_j\) and the negated earlier coefficients within \(R_j\ge R_{j-1}\).
It lies in \(A_j=S_j\setminus S_{j-1}\), including the case \(s=0\) at \(m=n\).

The map \(m\mapsto n-m\) is injective and \(0<m/n\le1\).
Cauchy–Schwarz on the two classes therefore gives the two restricted norms in the candidate with no representation multiplicity.
The \(S_j\) are nested, so the \(A_j\) are disjoint even though the probabilities depend on \(j\).
The same \(T,V\) work for every \(j\).
Squaring with \((a+b)^2\le2a^2+2b^2\) and summing yields
\[
 \sum_{j\in\mathcal E}|Z_j|^2
   \le4\|T\|_{H^2}^2\|V\|_{H^2}^2\le64 .
\]
Thus (9) gives \(256L^2\tau^{-2}=2^{24}e^{4M}L^2\) as the bound in (3).

### Generators and recursive coefficients

By integrality (3) bounds \(\#\mathcal E\) and gives \(|a_{n_j}|\le2^{12}e^{2M}L\) on \(\mathcal E\).
The first occupied index is exceptional.
At a nonexceptional step adding the two representations gives integer coefficients bounded by \(2R_{j-1}\), so the preceding gcd divides \(n_j\).
This proves the claimed bound on one plus the number of strict decreases when \(t>0\).
For \(t=0\) the sums and representations are vacuous.

At degree \(n_j\) the first harmonic contributes \(T(0)a_{n_j}\) in \(I(T,E)\).
An earlier logarithm has norm \((\sum_{h\ge1}h^{-2})^{1/2}<2\) before its scalar, so (5) and (6) give (7).
Put \(H=1+6L/\sqrt\tau\) and \(K=1+64\tau^{-2}\).
Since \(4L+2W\le6L(1+W)\), induction gives \(1+W_j\le H^j\), hence \(R_j\le K H^{2j}\), including \(j=0\).
Each exception can represent itself and each other step uses at most \(j-1\) earlier representations.
The maximum of one and the sums \(\sum_l |d_{i,l}|\) for \(i\le j\) thus grows by a factor at most \(2jR_{j-1}\), preserving integrality and using only exceptions already seen.
Multiplying gives the bound \((2K)^j j! H^{j(j-1)}\).
In particular \(C=1+\log(2K)+\log H\) works in both parts of (4) and stays bounded on bounded parameter sets.

### Scope check with growing exterior lists

I tested the distinction between the number and the orders of the generators as follows.
Take integers \(q\ge2,\ k\ge1\), put \(N=qk+1\), and use all \(q\) roots of \(\lambda^q=2\) with weights one.
Let \(b_r\) be the integer Euler exponents of \(1-2z\), obtained by [successive matching](../../claims/Yin_C_G0147_v198.md#gap) since each new binomial begins with \(1-b_rz^r\) and inversion preserves integral unit series.
Taking negative logarithms gives \(\sum_{d\mid r}d b_d=2^r\).
Inductively \(0<rb_r\le2^r\), since the proper divisors contribute at most \(\sum_{d<r}2^d<2^r\).

Use \(a_{qr}=b_r\) for \(1\le r\le k\), \(a_N=1\) and zero elsewhere, with
\[
 d\sigma(x)=\left(4+2\sum_{r=1}^k\frac{2^{-r}}{r}\cos(2\pi qrx)
                        +2\cos(2\pi Nx)\right)dx .
\]
Since \(\sum_{r=1}^k 2^{-r}/r<1\), the density is positive and its integral is four.
The exterior term vanishes off multiples of \(q\) and equals \((2^r-2^{-r})/r\) at \(qr\) by summing the phases.
The Fourier term restores \(2^{-r}/r\) there and supplies exactly one at \(N\).
These give \((Ja)_{qr}=2^r/r\), \((Ja)_N=1\) and zero at all remaining orders through \(N\), as required by (1).
Thus \(M=\log 2,\ L=4\) independently of both parameters.
Each \(qr\) after \(q\) is \(q(r-1)+q\), whereas \(N\) lies outside the subgroup of the preceding indices.
Hence \(\mathcal E=\{1,k+1\}\) with orders \(q,qk+1\).
This also verifies the possibility of arbitrarily long occupied lists generated by a short list.

### Inputs, attribution and limits

I checked the [translation test](../../claims/Yin_C_G0147_v197.md#lattice), [ordered pair](../../claims/Yin_C_G0147_v198.md#pair), [reflection](../../claims/Yin_C_G0147_v210.md#analytic) and [weighted products](../../claims/Yin_C_G0925_v2.md#outer) at the cited passages.
The first two explain the comparison, and the last two motivate the canceled derivative and subset integration.
The finite proof supplies its own estimates without importing an ordered limit, a small-measure hypothesis, distinctness, an infinite integer expansion or an \(H^1\) estimate.
After my direct checks I compared the corresponding passages and bindings of [R1471](Yin_R_G1471_v1.md#finding), [R1472](Yin_R_G1472_v1.md#finding), [R1526](Yin_R_G1526_v1.md#finding) and [R1539](Yin_R_G1539_v1.md#finding).
R1539 predates the explicit Qian attribution in the current C925 v2, so I checked that passage directly.
I use no earlier verdict to cover a new step or a changed text.

For source completeness I checked the second inequality in C925 v2 (9) and its attribution against [Qia20, arXiv:1912.09655v1, p. 4, (1.2)](https://arxiv.org/pdf/1912.09655#page=4).
The normalized area and the constant term there agree with the calculation above after subtracting \(h(0)\).
This identifies the Littlewood–Paley identity used in (5).
The local calculation proves the required form, and I found no outstanding attribution issue at this scope.
I did not audit the rest of that paper or the unrelated conclusions of the earlier claims.
The finding gives no uniform positive lower bound for the positive logarithmic Mahler measures in the [common Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C147 v213 statement](../../claims/Yin_C_G0147_v213.md#statement) | All finite hypotheses, repetitions, definitions, constants, (1)–(4), generator count, gcd and order of use at the stated hash. |
| [Finding](#finding) | [Analytic pair](../../claims/Yin_C_G0147_v213.md#pair) | (5)–(7), signed measures, pole cancellation, coefficient agreement, uniform subproduct estimates and both recursions. |
| [Finding](#finding) | [Probability](../../claims/Yin_C_G0147_v213.md#weights) | Normalization, support, simultaneous (8) under arbitrary relations and the empty product. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0147_v213.md#comparison) | Rotation through degree \(N\), all column errors, (9), disjoint restrictions, exact constant in (3) and scope of the conclusions. |
| [Finding](#finding) | [C925 v2 quadratic estimate](../../claims/Yin_C_G0925_v2.md#outer) | Second part of (9), normalized identity and subset method only, checked directly at the use in v213. |
| [Finding](#finding) | [C147 v210 reflection](../../claims/Yin_C_G0147_v210.md#analytic) | Individual reflected factors, modulus and derivative convention only. |
| [Finding](#finding) | [C147 v197 translation](../../claims/Yin_C_G0147_v197.md#lattice) | Comparison with the translation test only. |
| [Finding](#finding) | [C147 v198 ordered pair](../../claims/Yin_C_G0147_v198.md#pair) | Origin of the translated coefficient comparison only. |
| [Finding](#finding) | [C147 v198 formal matching](../../claims/Yin_C_G0147_v198.md#gap) | Integer recursion used only for the scope check in this finding. |
