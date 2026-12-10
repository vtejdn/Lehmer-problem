---
author: Yin
---

# Angular matching on cycles of different lengths and mass on short Frobenius cycles

## Inputs

[The single-power angular norm bound](Yin_C_G0907_v1.md#powered-orbit-norm-bound) supplies the normalization of the radial factor and its pointwise hyperbolic inequality.

[Angular error around a power cycle](Yin_C_G0907_v1.md#cyclic-power-matchings) supplies the iteration on one cycle.

[Valuation at a simple residue root](Yin_C_G0904_v244.md#local) identifies the full depth of a return at an exponent prime to the residue characteristic.

[The complete cyclic norm estimate](Yin_C_G0345_v730.md#statement) bounds the logarithmic norm at the height of the powered unit, with all original embeddings counted.

[Bilu's Theorem 1.1](../audits/literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) gives the distribution of strict sequences of small points in a fixed-dimensional torus.

<a id="several-grids"></a>
## One integer norm for several choices of exponent

Let \(\alpha\) be a nontorsion algebraic unit of degree \(d\), with conjugates \(\alpha_i=\exp(y_i+\mathrm i\theta_i)\), logarithmic Mahler measure \(m\), and absolute logarithmic height \(h=m/d\).
On \(\mathbb R/(2\pi\mathbb Z)\) let \(\delta\) be shortest arc distance in radians.
Fix a nonempty finite set \(D\) of distinct positive integers, write \(r=|D|\), \(S=\sum_{n\in D}n\), and put

\[
 R=\prod_{n\in D}\left|\operatorname N_{\mathbb Q(\alpha)/\mathbb Q}(1-\alpha^n)\right|,
 \qquad G=d^{-1}\log R .
\]

Choose any \(n_i\in D\) for each complex embedding, and write \(t_i=\delta(n_i\theta_i,0)\) and \(F=d^{-1}\sum_i t_i\).
Then

\[
 Sh+\operatorname{arsinh}\!\left(\sin(F/2)\right)
       \ \ge\ \operatorname{arsinh}\!\left(e^G/2^r\right).                 \tag{1}
\]

In particular, one may take \(t_i=\min_{n\in D}\delta(n\theta_i,0)\), choosing whichever exponent gives that minimum at the individual embedding.
The norm in (1) includes every exponent at every embedding, so each of its factors is the norm of an algebraic integer even when \(\alpha^n\) has smaller degree.

For the proof, put \(u_{in}=n|y_i|/2\), \(s_i=\sum_{n\in D}u_{in}\), and \(v_i=\operatorname{arsinh}(\sin(t_i/2))\).
The single-power polar identity bounds \(|1-\alpha_i^{n_i}|/|\alpha_i|^{n_i/2}\) by \(2\sinh(u_{i n_i}+v_i)\).
For every other \(n\in D\), the triangle inequality bounds the corresponding normalized factor by \(2\cosh(u_{in})\).
Since \(\cosh x\,\sinh y\le\sinh(x+y)\) for \(x,y\ge0\), the product at \(i\) is at most \(2^r\sinh(s_i+v_i)\).
All selected factors are nonzero and \(\prod_i|\alpha_i|=1\).
Thus the product of all normalized factors is \(R\), and \(d^{-1}\sum_i s_i=Sh\) because \(\sum_i|y_i|=2m\).
Taking logs and applying the concavity of \(\log\sinh x\) on \(x>0\) gives \(Sh+d^{-1}\sum_i v_i\ge\operatorname{arsinh}(e^G/2^r)\).
The function \(t\mapsto\operatorname{arsinh}(\sin(t/2))\) is increasing and concave on \([0,\pi]\), which proves (1).

<a id="unequal-cycles"></a>
## A permutation with different cycle lengths

Let \(p\ge2\) be an integer and \(\sigma\) any permutation of the embeddings.
Write \(\ell_i\) for the length of the cycle containing \(i\), \(e_i=\delta(p\theta_i,\theta_{\sigma(i)})\), and take \(D=\{p^{\ell_i}-1:1\le i\le d\}\).
With \(n_i=p^{\ell_i}-1\), put \(B=d^{-1}\sum_i n_i e_i/(p-1)\).
On each cycle \(C\) of length \(\ell\), iteration of the triangle inequality gives

\[
  \sum_{i\in C}\delta((p^\ell-1)\theta_i,0)
      \le \frac{p^\ell-1}{p-1}\sum_{i\in C}e_i .
\]

Hence \(F\le\min(\pi,B)\), and (1) gives

\[
 m\ \ge\ \frac dS
 \left[\operatorname{arsinh}\!\left(e^G/2^r\right)
       -\operatorname{arsinh}\!\left(\sin\frac{\min(\pi,B)}2\right)\right]_+,
                                                                         \tag{2}
\]

where \([x]_+=\max(x,0)\).
As \(G\ge0\), fixed bounds \(r\le r_0\), \(S\le Ad\), and \(B\le b_0<2\arcsin(2^{-r_0})\) give a uniform positive lower bound.
The degree cost pays for each distinct exponent once.
For the two cycle lengths \(k,k+1\) it is \(p^k+p^{k+1}-2\), whereas using one common period in the single-power estimate takes exponent \(p^{k(k+1)}-1\).
An orbit must admit a matching with the stated error to use this gap.

<a id="local-income"></a>
## What a good prime contributes

At a prime \(q\nmid\operatorname{disc}P_\alpha\), write \(\varphi\) for an irreducible factor of the reduced minimal polynomial of \(\alpha\), \(f_\varphi=\deg\varphi\), and \(o_\varphi\) for the multiplicative order of a root of \(\varphi\).
Take its Hensel lift \(a_\varphi\), denote the Teichmüller lift of its residue by \(\omega_\varphi\), and set \(t_\varphi=v_q(a_\varphi/\omega_\varphi-1)\), where \(v_q(q)=1\).
Then \(t_\varphi\) is a positive integer and is constant on the roots of the factor.
For \(q\nmid n\), the local valuation formula gives

\[
 v_q\left|\operatorname N_{\mathbb Q(\alpha)/\mathbb Q}(1-\alpha^n)\right|
     =\sum_{\varphi:\ o_\varphi\mid n} f_\varphi t_\varphi.               \tag{3}
\]

Thus (1) and (2) may use any certified lower bound for \(G\) obtained by summing the quantities in (3), multiplied by \((\log q)/d\), over the chosen norms and good primes with \(q\nmid n\).
In the case \(p=q\) and \(n=q^\ell-1\), the condition \(o_\varphi\mid n\) holds precisely when \(f_\varphi\mid\ell\), since the residue generates \(\mathbb F_{q^{f_\varphi}}\) over the prime field.
If the chosen lengths include all cycle lengths of the residue Frobenius, (3) gives \(G\ge\log q\).
The integer \(R\) permits this comparison without identifying any residue root with a particular complex angle.

<a id="short-residue-cycles"></a>
## The proportion of roots on short Frobenius cycles

Keep the good prime \(q\) and set \(n_f=q^f-1\), \(w_f=d^{-1}\sum_{f_\varphi=f} f_\varphi t_\varphi\).
For each integer \(F_0\ge1\) such that \(H=(q^{F_0}-1)h\le1\),

\[
   (\log q)\sum_{f\le F_0}w_f
       \ \le\ \frac{3}{1-q^{-1/3}}H^{1/3}.                              \tag{4}
\]

Indeed, (3) bounds \(w_f\log q\) by the normalized logarithmic norm at \(n_f\).
By the complete cyclic norm estimate, this norm is at most \(\log L/(L-1)+(L+1)n_f h/3\) for every integer \(L\ge2\).
For \(0<x=n_f h\le1\), take \(L=1+\lceil x^{-2/3}\rceil\).
Then \(\log L\le\sqrt{L-1}\), and the two terms together are at most \(x^{1/3}+x^{1/3}/3+x\le3x^{1/3}\).
Since \(n_f/n_{F_0}\le q^{f-F_0}\) for \(f\le F_0\), summing the geometric series proves (4).
Degree-adapted exponents were already used in the [bound for arbitrary reduction multiplicities](../ledger/Yin_L_G0209_v1.md#factor-degree-adapted-single-exponent).
Here good reduction gives the integer depths in (3), and the sum uses the actual heights \((q^f-1)m/d\) through the full range.

If \(A>0\) and a proportion at least \(\eta>0\) of the \(d\) roots belong to factors with \(q^{f_\varphi}-1\le Ad\), then

\[
      m\ \ge\ \frac1A
          \left(\frac{\eta(1-2^{-1/3})\log 2}{3}\right)^3.                \tag{5}
\]

In fact, take \(F_0=\lfloor\log_q(Ad+1)\rfloor\), which is positive under the hypothesis.
Each \(t_\varphi\ge1\) gives \(\sum_{f\le F_0}w_f\ge\eta\).
If \(H\le1\), use (4), \(H\le A m\), and \(q\ge2\).
If \(H>1\), then \(A m>1\), which also gives (5) since \(\eta\le1\).
Consequently, on any sequence of strict degree records with \(m\to0\), the fraction of roots on actual Frobenius cycles in this range tends to zero uniformly over all good primes for fixed \(A\).
For a fixed good prime \(q\) along the sequence, a root sampled uniformly among the \(d\) roots therefore has \(f_\varphi-\log_q d\to+\infty\) in probability.
The argument applies to every nontorsion algebraic unit, irrespective of degree minimality, and supplies no prime with the required positive fraction.

<a id="several-grid-limits"></a>
## Limits of the mean folded angles

For a sequence indexed by \(j\), let \(\alpha_j\) be nontorsion units, \(h_j=h(\alpha_j)\), and \(D_j\) finite nonempty sets of positive integer exponents.
Suppose \(\max_{n\in D_j}n h_j\to0\).
Use any assignment \(n_i\in D_j\) at the embeddings of \(\alpha_j\), let \(w_{jn}\) denote the fraction assigned exponent \(n\), and let \(F_j\) be the resulting mean folded angle.
Then

\[
    F_j\ \ge\ \frac{\pi}{2}\sum_{n\in D_j}w_{jn}^2-o(1).                \tag{6}
\]

The error tends to zero uniformly in the assignment even when \(|D_j|\) grows.
Indeed, the distribution functions of \(\delta(n\theta_i,0)\) over all embeddings converge uniformly to \(x/\pi\) on \(0\le x\le\pi\), uniformly over \(n\in D_j\).
Otherwise, one could select exponents witnessing a fixed discrepancy on a subsequence.
The corresponding powered points are nontorsion and of height tending to zero, so one-dimensional Bilu gives convergence in distribution to the uniform law on \([0,\pi]\).
Monotonicity of distribution functions and continuity of the limiting distribution give uniform convergence, contradicting that discrepancy.
Write \(\varepsilon_j\) for the maximum discrepancy.
The embeddings assigned \(n\) contribute at least \(\int_0^\pi[w_{jn}-x/\pi-\varepsilon_j]_+\,dx=(\pi/2)[w_{jn}-\varepsilon_j]_+^2\) to the full mean.
Sum this inequality and use \([w-\varepsilon]_+^2\ge w^2-2w\varepsilon\) and \(\sum_n w_{jn}=1\) to obtain (6).
In the permutation setting (6) holds with \(B_j\) on its left.

There is a stronger limit for a fixed number \(r\) of exponents \(n_{1j},\ldots,n_{rj}\) under an additional arithmetic condition.
Suppose every nonzero \(c\in\mathbb Z^r\) has \(\sum_k c_k n_{kj}=0\) for only finitely many \(j\).
Then

\[
     \frac1{d_j}\sum_i\min_{1\le k\le r}\delta(n_{kj}\theta_i,0)
                   \longrightarrow \frac{\pi}{r+1}.                       \tag{7}
\]

Indeed, the tuple \((\alpha_j^{n_{1j}},\ldots,\alpha_j^{n_{rj}})\) has projective height at most \(\sum_k n_{kj}h_j\to0\).
The stated arithmetic condition gives strictness, because every proper algebraic subgroup of the torus satisfies a nontrivial character equation and \(\alpha_j\) is nontorsion.
Bilu gives joint convergence to Haar probability on the full unit torus, with the original embeddings counting its orbit points with equal multiplicity.
The minimum folded angle is a bounded continuous test, and for independent uniform angles its mean is \(\int_0^\pi(1-x/\pi)^r\,dx=\pi/(r+1)\).
Thus every assignment in this case gives \(\liminf F_j\ge\pi/(r+1)\), and the same holds for the scaled cycle errors \(B_j\).
For fixed \(p\ge2\) and \(k_j\to\infty\), the two lengths \(k_j,k_j+1\) satisfy the arithmetic condition because \((c_1+p c_2)p^{k_j}-(c_1+c_2)\) can vanish infinitely often only when \(c_1=c_2=0\).
With the small-height hypothesis these two grids have limiting mean minimum \(\pi/3\).
For three consecutive lengths at fixed \(p\), the exponents satisfy the fixed relation \(p n_{1j}-(p+1)n_{2j}+n_{3j}=0\), so this full-torus argument does not apply to that triple.

## Assessment history

### Decision variable-periods

| Field | Value |
| --- | --- |
| date | 2026-12-10T08:17 |
| status | proved |
| reason | The estimates use a single global norm over the chosen exponents and the actual residual degrees at a good prime. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [several grids](#several-grids) | Exact hypotheses and conclusion. |
| argument | [unequal cycles](#unequal-cycles) | Derivation at this section. |
| argument | [local income](#local-income) | Derivation at this section. |
| argument | [short residue cycles](#short-residue-cycles) | Derivation at this section. |
| argument | [several grid limits](#several-grid-limits) | Derivation at this section. |
| dependency | [Single-grid inequality](Yin_C_G0907_v1.md#powered-orbit-norm-bound) | Single-grid inequality. |
| dependency | [Upper bound on a complete cyclic norm](Yin_C_G0345_v730.md#statement) | Upper bound on a complete cyclic norm. |
| dependency | [Valuation at a simple residue root](Yin_C_G0904_v244.md#local) | Valuation at a simple residue root. |
| dependency | [Equidistribution of strict small points](../audits/literature/Bil97/Yin_U001.md#bil97-u001) | Equidistribution of strict small points. |
| review | [Independent examination](../audits/reviews/Yin_R_G1124_v1.md#finding) | The fixed statements and arguments at the stated scope. |

## Current assessment

[Selected decision](#decision-variable-periods)
