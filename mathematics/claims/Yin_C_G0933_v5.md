---
author: Yin
---

# Primitive ideal weight from all powers of residue Frobenius

<a id="statement"></a>
## An explicit bound in terms of orders modulo the index

Let \(\alpha\) be a nontorsion algebraic unit of degree \(d\) such that \([\mathbb Q(\alpha^j):\mathbb Q]=d\) for every \(j\ge1\).
Write \(K=\mathbb Q(\alpha)\) and let \(h=h(\alpha)>0\) be its [absolute logarithmic Weil height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
There is no upper bound on the total logarithmic Mahler measure \(dh\).
Let \(w\) be the number of conjugates \(\beta\) for which \(\beta/\alpha\) or \(\alpha\beta\) is a root of unity, including \(\alpha\) itself.
Then \(w\in\{1,2\}\).

For an integer \(N\ge2\) let \(\mathcal P_N\) be the set of nonzero prime ideals \(\mathfrak p\) of \(\mathcal O_K\) at which the reduction of \(\alpha\) has multiplicative order exactly \(N\).
Write \(e_{\mathfrak p},f_{\mathfrak p}\) for the ramification index and residue degree over the rational prime \(p\) below \(\mathfrak p\).
Use the [primitive weight of Pineda Montoya, PM26b, p. 2, (1.1)–(1.2)](../literature/pdf/PM26b.pdf#page=2), including all multiplicities,
\[
 a_{\mathfrak p}=v_{\mathfrak p}(\alpha^N-1),\qquad
 W_N(S)=\frac1d\sum_{\mathfrak p\in S}a_{\mathfrak p}\log\mathrm N\mathfrak p
                         \qquad(S\subseteq\mathcal P_N).
\]
Here \(v_{\mathfrak p}\) is the integer exponent in a principal fractional ideal, \(\mathrm N\mathfrak p=p^{f_{\mathfrak p}}\) and all logarithms are natural.
Write \(S_b=\{\mathfrak p\in\mathcal P_N:e_{\mathfrak p}f_{\mathfrak p}>b\}\).
For \(s\in(\mathbb Z/N\mathbb Z)^\times\) put \(t_s=\operatorname{ord}_N(s)\) and set
\[
        \mathcal U_N(d)=\{s:t_s\le d\},\qquad
        B_N(d)=\sum_{s\in\mathcal U_N(d)}\frac1{t_s}.
\]
Then
\[
 \boxed{\quad W_N(S_2)\le W_N(S_w)
       \le (w+1)(d-w) B_N(d)
                    \big(2\lceil\sqrt N\rceil h+\log 2\big).\quad}     \tag{1}
\]
In particular the factor \(w+1\) may always be replaced by three.
This estimate holds at each index, including for ramified prime ideals.

For any family satisfying the hypotheses with \(N\to\infty\),
\[
 B_N(d)\,\frac{d(\sqrt N+1/h)}{\varphi(N)}\longrightarrow0
 \quad\Longrightarrow\quad
 W_N(S_w)=o(\varphi(N)h),\qquad W_N(\mathcal P_N)\sim\varphi(N)h.       \tag{2}
\]
For each fixed integer \(r\ge1\) and fixed \(\kappa>0\), the two weight conclusions hold uniformly if \(N\) has at most \(r\) distinct prime factors and \(N\ge d^{2r+\kappa}\).
In particular, at every prime or prime power \(N\ge d^{2+\kappa}\) asymptotically all primitive weight has local degree at most two, and at most one if \(w=1\).

<a id="inputs"></a>
## Origin and input boundaries

This proof draft is a project deduction for Sheng Yin on 2026-12-15T07:12 UTC under [G0001](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) and its [joint contract](../tasks/Yin_T_G0002_v1.md#contract).
I developed it as the delegated researcher seeking a bound below the range of residue degrees comparable to \(d\) in [C933 v4](Yin_C_G0933_v4.md#application).
The proof of (1) is independent of the four-term estimate there and of higher \(abc\).

The starting point is Santiago Pineda Montoya's [PM26b, Hexagon 2612.01833v1](../audits/literature/PM26b/readme.md#edition).
I adapt the [lifting argument, Lemma 2.4, p. 10](../literature/pdf/PM26b.pdf#page=10), [Frobenius and short relations, Lemmas 3.1–3.2 and Proposition 3.3, pp. 12–14](../literature/pdf/PM26b.pdf#page=12) and the [iterated congruence, Lemma A.6, p. 54](../literature/pdf/PM26b.pdf#page=54).
The [torsion alternatives and descent, Lemma 3.4 and Proposition 3.5, pp. 14–15](../literature/pdf/PM26b.pdf#page=14) motivate the two exceptional conjugates.
The source also reduces the field cost by [contraction, Lemma A.3, p. 52](../literature/pdf/PM26b.pdf#page=52) and uses [three conjugates in Lemma A.8, pp. 55–56](../literature/pdf/PM26b.pdf#page=55).
Here we sum over every prime of the normal closure above each original ideal and use every independent member of its decomposition orbit.
The reciprocal order \(1/t_s\) accounts for how many of these members contribute at the same prime.
We give the local and global calculations below.
The source's [fixed-degree Theorem 1.2, p. 4](../literature/pdf/PM26b.pdf#page=4) and [growing-degree Theorem A.1, p. 51](../literature/pdf/PM26b.pdf#page=51) concern cutoffs for norms and residue characteristics and are comparisons only.
The latter assumes \(d\le D(N)=o(\log N/(\log\log N\log\log\log N))\).

The total-weight asymptotic in (2) uses [C933 v2, (1)](Yin_C_G0933_v2.md#statement), which depends on the triple case of [OpenAI's relative Theorem B, Ope26u](../audits/literature/Ope26u/Yin_U001.md#equal-field) at its [accepted external scope](../audits/literature/Ope26u/Yin_U001.md#evidence).
We use that project result only where its degree condition is verified.
No inspection of code or independent verification of the full external proof is asserted.

<a id="orbits"></a>
## Local degree counts the conjugates available at each prime

Let \(L\) be the normal closure of \(K\), \(D=[L:\mathbb Q]\).
For each \(\mathfrak p\in\mathcal P_N\) and each \(\mathfrak P\) of \(L\) above it put
\[
 A_{\mathfrak P}=v_{\mathfrak P}(\alpha^N-1)
                =e(\mathfrak P/\mathfrak p)a_{\mathfrak p}.
\]
The [degree formula, Stacks Project, Tag 09E8](../audits/literature/The26b/Yin_U001.md#the26b-u001) gives the exact equality
\[
 \frac1D\sum_{\mathfrak P\mid\mathfrak p}
             A_{\mathfrak P}\log\mathrm N\mathfrak P
   = \frac{a_{\mathfrak p}\log\mathrm N\mathfrak p}{D}
       \sum_{\mathfrak P\mid\mathfrak p}e(\mathfrak P/\mathfrak p)f(\mathfrak P/\mathfrak p)
   = \frac{a_{\mathfrak p}}d\log\mathrm N\mathfrak p.                   \tag{3}
\]
Here \(\log\mathrm N\mathfrak P=f(\mathfrak P/\mathfrak p)\log\mathrm N\mathfrak p\), as in [Sutherland, Sut21c, Lecture 6, Theorem 6.10 and Corollary 6.11, p. 5](../literature/pdf/Sut21c.pdf#page=5).
These standard statements apply to the full rings of integers.

The decomposition group \(D_{\mathfrak P}\) over \(\mathbb Q\) acts on the residue field by powers of the arithmetic Frobenius \(x\mapsto x^p\), including in the ramified case.
We use the [Stacks Project, Tags 09EC and 09ED](../audits/literature/The26b/Yin_U001.md#the26b-u001) at the stated number-field scope.
Its orbit of \(\alpha\) has exactly \(e_{\mathfrak p}f_{\mathfrak p}\) elements.
Indeed the stabilizer is the decomposition group over \(K\).
In either Galois extension the primes over a given prime are transitive, since otherwise an algebraic integer equal to zero modulo the primes of one orbit and one modulo those of another would have norm reducing to both values below.
Such an integer would exist by the Chinese remainder theorem.
Thus each decomposition group has order the corresponding product \(ef\) by the degree formula.
The ratio of the two orders is \(e_{\mathfrak p}f_{\mathfrak p}\) by multiplication of ramification indices and residue degrees in towers.

As in [C345 v264, multiplicative labels](Yin_C_G0345_v264.md#labels), a conjugate \(\beta\) is multiplicatively dependent with \(\alpha\) precisely when their product or quotient is torsion.
Indeed \(\alpha^a\beta^b\) torsion with \((a,b)\ne(0,0)\) forces \(|a|h=|b|h\), hence \(|a|=|b|>0\).
The converse follows by raising to the torsion order.
Distinct conjugates have nontorsion quotient since a torsion quotient would identify their powers at some exponent, contrary to preservation of degree.
This also allows at most one conjugate whose product with \(\alpha\) is torsion.
There are therefore \(d-w\) conjugates independent of \(\alpha\), of which at least \(e_{\mathfrak p}f_{\mathfrak p}-w\) occur in this orbit.

<a id="relations"></a>
## A fixed short relation for each residue and conjugate

For each \(s\in\mathcal U_N(d)\) choose integers \(u_s,v_s\), not both zero, with
\[
 |u_s|,|v_s|\le J=\lceil\sqrt N\rceil,\qquad
                              u_s+sv_s\equiv0\pmod N.                 \tag{4}
\]
The \((J+1)^2>N\) pairs in \(\{0,\ldots,J\}^2\) give two equal residues of \(i+sj\), and their difference works.
For every independent \(\beta\), the algebraic integer
\[
                   z_{\beta,s}=\alpha^{u_s}\beta^{v_s}-1
\]
is nonzero by independence, and negative exponents preserve integrality because both bases are units.
Its normalized weight satisfies
\[
 \frac1D\sum_{\mathfrak P} v_{\mathfrak P}(z_{\beta,s})\log\mathrm N\mathfrak P
 \le h(z_{\beta,s})\le (|u_s|+|v_s|)h+\log2\le2Jh+\log2.              \tag{5}
\]
For the first inequality take the finite part of \(h(1/z_{\beta,s})=h(z_{\beta,s})\).
The second uses \(|z-1|\le2\max(1,|z|)\) at each embedding and the height bounds for products and powers of units.
These are the [absolute height formulas of PM26b, Lemma 2.1, pp. 8–9](../literature/pdf/PM26b.pdf#page=8).

Fix \(\mathfrak P\mid\mathfrak p\) as in (3).
Every \(\beta\in D_{\mathfrak P}\alpha\) is obtained from an automorphism inducing some power \(j\ge0\) of residue Frobenius.
The reduction of \(\alpha\) has order \(N\) also at \(\mathfrak P\), since the smaller residue field embeds in the larger one.
Hence \(N\mid p^{f_{\mathfrak p}}-1\), so \(p\nmid N\).
Take the representative \(1\le s<N\) of \(p^j\bmod N\).
Then \(s^{f_{\mathfrak p}}\equiv1\bmod N\), giving
\[
      t_s\mid f_{\mathfrak p},\qquad s\in\mathcal U_N(d),\qquad
      \beta\equiv\alpha^s\pmod{\mathfrak P}.
\]
The last congruence lifts to \(\mathfrak P^{A_{\mathfrak P}}\).
In fact the automorphism preserves \(\mathfrak P\), so \(v_{\mathfrak P}(\beta^N-1)=A_{\mathfrak P}\) and \((\alpha^s)^N\equiv1\bmod\mathfrak P^{A_{\mathfrak P}}\).
In the factorization of \(\beta^N-(\alpha^s)^N\) by \(\beta-\alpha^s\), the cofactor reduces to \(N(\overline{\alpha}^s)^{N-1}\ne0\).
This proves the lift without requiring that \(\alpha\) generate the residue field.
Using (4) and inverses of local units gives
\[
 \alpha^{u_s}\beta^{v_s}\equiv\alpha^{u_s+sv_s}\equiv1
                     \pmod{\mathfrak P^{A_{\mathfrak P}}}.             \tag{6}
\]

<a id="sum"></a>
## Summation with the reciprocal order

Consider a prime \(\mathfrak P\) above \(\mathfrak p\in S_w\).
For each independent \(\beta\) in its decomposition orbit, take one \(s\) as in (6).
These choices give distinct pairs \((\beta,s)\) even when several conjugates have the same residue.
Each contributes at least \(A_{\mathfrak P}/f_{\mathfrak p}\) to the sum below because \(t_s\le f_{\mathfrak p}\).
All other terms are nonnegative, so
\[
 \begin{aligned}
 \sum_{\beta\ {\rm independent\ of}\ \alpha}
      \sum_{s\in\mathcal U_N(d)}
               \frac{v_{\mathfrak P}(z_{\beta,s})}{t_s}
 &\ge\frac{e_{\mathfrak p}f_{\mathfrak p}-w}{f_{\mathfrak p}}A_{\mathfrak P}\\
 &\ge\left(1-\frac{w}{e_{\mathfrak p}f_{\mathfrak p}}\right)A_{\mathfrak P}
 \ge \frac{A_{\mathfrak P}}{w+1}.
 \end{aligned}                                                       \tag{7}
\]
The last step uses \(e_{\mathfrak p}f_{\mathfrak p}\ge w+1\).
Multiply by \(\log\mathrm N\mathfrak P/D\) and sum over all primes above \(S_w\).
By (3) the last expression sums to \(W_N(S_w)/(w+1)\).
For each fixed pair extend the prime sum on the left to all primes of \(L\) and use (5).
This gives (1), since \(S_2\subseteq S_w\).
The full degree \(D\) cancels through (3) before we estimate the global sum.

<a id="scale"></a>
## Comparison with the total primitive weight

Dividing (1) by \(\varphi(N)h\) gives
\[
 \frac{W_N(S_w)}{\varphi(N)h}
       \ll B_N(d)\frac{d(\sqrt N+1/h)}{\varphi(N)} .                  \tag{8}
\]
If the right-hand expression tends to zero, then \(d/\sqrt N\to0\) since \(B_N(d)\ge1\) and \(\varphi(N)\le N\).
In particular \(N\ge d^2\) eventually.
Apply [C933 v2, (1)](Yin_C_G0933_v2.md#statement) with separation exponent one, valid uniformly for nontorsion units of any height.
At a prime of order \(N\), none of the proper divisor factors \(\Phi_j(\alpha)\) of \(\alpha^N-1\) can be divisible by the prime, since \(\Phi_j(T)\mid T^j-1\).
Thus the valuation of \(\Phi_N(\alpha)\) is exactly \(a_{\mathfrak p}\).
By the [simple primitive ideal bound of C933 v2](Yin_C_G0933_v2.md#simple), its \(S_N(\alpha)\) counts the terms with \(a_{\mathfrak p}=1\), and
\[
             S_N(\alpha)\le W_N(\mathcal P_N)
             \le d^{-1}\log|N_{K/\mathbb Q}\Phi_N(\alpha)|.
\]
Both ends are asymptotic to \(\varphi(N)h\).
This proves (2) and gives the relative interpretation of (8).

<a id="count"></a>
## Prime powers and a bounded number of distinct prime factors

Write \(\tau(m)\) for the number of positive divisors of \(m\), and \(\omega(N)\) for the number of distinct primes dividing \(N\).
For a prime power \(\ell^a\) exactly dividing \(N\), the number of solutions of \(x^t=1\) in its unit group is at most \(\gcd(t,\varphi(\ell^a))\) for odd \(\ell\), and at most twice this for \(\ell=2\).
This is the count in [PM26b, Lemma 3.2, p. 13](../literature/pdf/PM26b.pdf#page=13) and [the proof of Lemma A.5, p. 54](../literature/pdf/PM26b.pdf#page=54).
For odd \(\ell\) the unit group is cyclic, and the same is true for \(2^a\) when \(a\le2\).
For \(a\ge3\) the unit group modulo \(2^a\) has cyclic factors of orders \(2\) and \(2^{a-2}\), giving \(\gcd(t,2)\gcd(t,2^{a-2})\le2\gcd(t,2^{a-1})\).
We use these standard group facts at the statement scope of that calculation, which places no degree restriction on the count for a fixed \(t\).

Each exact order \(t_s\) divides \(\varphi(N)\).
Counting elements of order \(t\) by all solutions of \(x^t=1\), the Chinese remainder theorem yields
\[
 B_N(d)\le
 2\sum_{\substack{t\mid\varphi(N)\\t\le d}}
       \frac1t\prod_{\ell^a\parallel N}\gcd(t,\varphi(\ell^a))
       \le 2\tau(\varphi(N))d^{\omega(N)-1}.                          \tag{9}
\]
For \(N\) a prime power the last bound is simply \(2\tau(\varphi(N))\), since the factor \(t\) has canceled.
The elementary estimate \(\tau(m)=m^{o(1)}\) follows as in [C933 v2, (4)](Yin_C_G0933_v2.md#size).
For any fixed \(\delta>0\), \(a+1\le 2^a\le\ell^{a\delta}\) when \(\ell^\delta\ge2\), and for each remaining prime \(\sup_{a\ge0}(a+1)\ell^{-a\delta}\) is finite.
Multiplication gives \(\tau(m)\ll_\delta m^\delta\).

For \(\omega(N)\le r\), \(\varphi(N)\ge 2^{-r}N\).
Moreover \(d\ge2\) since \(\alpha\) is a nontorsion unit.
[Voutier, Vou96, Corollary 2, author manuscript p. 4](../audits/literature/Vou96/Yin_U001.md#height) gives \(1/h<d\log^3(3d)/2\) at its accepted statement scope.
Consequently, for \(N\ge d^{2r+\kappa}\),
\[
 B_N(d)\frac{d(\sqrt N+1/h)}{\varphi(N)}
 \ll_r N^{o(1)}\left(\frac{d^r}{\sqrt N}+\frac{d^{r+1}}{N}\right)
 \le N^{-\kappa/(4r+2\kappa)+o(1)} .
\]
Indeed \(d\le N^{1/(2r+\kappa)}\) and \(r+1\le2r\).
This proves the uniform assertions, including the prime-power estimate \(N^{o(1)}(d/\sqrt N+d^2/N)\) in (8).

<a id="limits"></a>
## Scope of the degree bound

For general \(N\), (1) retains the actual sum \(B_N(d)\).
The last estimate in (9) may be too large when the number of prime factors grows.
Even at prime indices, (8) alone need not tend to zero in the full range \(N\ge d^{1+\kappa}\) for small \(\kappa\).
The weight outside \(S_w\) may remain concentrated at local degrees one or two.
The proof uses the entire conjugate orbit of the minimal polynomial and actual maximal-order prime ideals, beyond the [linear observations of deficient rank in C910 v16](Yin_C_G0910_v16.md#observations).
It supplies neither a uniform gap for positive total logarithmic Mahler measures nor a sequence tending to zero.

## Assessment history

### Decision weighted-frobenius-powers

| Field | Value |
| --- | --- |
| date | 2026-12-15T07:24 |
| status | proved |
| reason | The full-valuation lift and the reciprocal residue-order weights charge all conjugates in a local orbit without a factor from the normal closure. The resulting finite inequality gives the stated uniform ranges using C933 v2. It permits the whole weight at the remaining low local degrees. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C933 v5 statement](#statement) | All hypotheses, weights, exceptional count, (1)–(2) and both uniform specializations. |
| argument | [Inputs](#inputs) | Attribution, comparisons, separation of the finite estimate from the v2 dependency. |
| argument | [Orbits](#orbits) | All extensions in (3), decomposition stabilizers, local degree and dependence. |
| argument | [Relations](#relations) | Fixed signed relation, nonvanishing, height and full lift in (4)–(6). |
| argument | [Sum](#sum) | Pair counts, reciprocal orders, ramification, (7) and summation for (1). |
| argument | [Scale](#scale) | Absolute constant in (8), eventual range of v2, valuation equality and squeeze in (2). |
| argument | [Count](#count) | All orders in (9), dyadic factor, divisor loss, height floor and both exponents. |
| argument | [Limits](#limits) | Arithmetic observations, remaining low degrees and limits for unrestricted indices and G0001. |
| dependency | [C933 v2](Yin_C_G0933_v2.md#statement) | Uniform (1) for the two endpoints at separation exponent one, with arbitrary height. |
| dependency | [v2 estimates](Yin_C_G0933_v2.md#size) | Lower scale, divisor estimate in (4) and coefficient bound (5). |
| dependency | [v2 simple ideals](Yin_C_G0933_v2.md#simple) | Simple weight, exact order, bad primes and norm upper bound. |
| dependency | [v2 decision](Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) | Selection of the unchanged proof and R1812. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height, embeddings and total logarithmic measure. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Corollary 2, strict bound for every degree at least two. |
| dependency | [The26b](../audits/literature/The26b/Yin_U001.md#the26b-u001) | Tags 09E8, 09EC and 09ED for localizations of rings of integers, including ramification. |
| dependency | [Sut21c principal ideals](../literature/pdf/Sut21c.pdf#page=4) | Propositions 6.6–6.7, field norm of a generator and multiplicativity. |
| dependency | [Sut21c prime ideals](../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and Corollary 6.11, relative residue degree and extended ideals. |
| dependency | [PM26b Lemma 2.1](../literature/pdf/PM26b.pdf#page=8) | Pages 8–9, normalized positive valuations, inversion, powers and height inequalities. |
| dependency | [PM26b Lemma 2.4](../literature/pdf/PM26b.pdf#page=10) | Extension of valuations in (2.7) and lifting equal residues with the full exponent. |
| dependency | [PM26b Frobenius and short relations](../literature/pdf/PM26b.pdf#page=12) | Pages 12–14, Lemmas 3.1–3.2 and Proposition 3.3, shared relations and simultaneous valuation sum. |
| dependency | [PM26b Lemma 3.2](../literature/pdf/PM26b.pdf#page=13) | Prime-power groups, congruence count, signed exponents and grouping by pairs. |
| dependency | [C345 v264](Yin_C_G0345_v264.md#labels) | Torsion pairs and the dependence test when torsion-quotient classes are singletons. |
| support | [R1812](../audits/reviews/Yin_R_G1812_v1.md#finding) | Independent v2 proof coverage and external acceptance of the equal-field theorem at the matched digests. |
| support | [PM26b Theorem 1.2](../literature/pdf/PM26b.pdf#page=4) | Fixed degree and distinction between norm and characteristic cutoffs, comparison only. |
| support | [PM26b Theorem A.1](../literature/pdf/PM26b.pdf#page=51) | Growing-degree restriction and both cutoff statements for comparison. |
| support | [PM26b Fixed-order count and Lemma A.6](../literature/pdf/PM26b.pdf#page=54) | First paragraph of the proof of A.5 and iterated lift for a chosen automorphism in A.6. |
| support | [C933 v4](Yin_C_G0933_v4.md#statement) | Earlier height and degree assumptions for context only. |
| support | [Observations](Yin_C_G0910_v16.md#observations) | Rank on the rational reciprocal perturbation space. |
| review | [R1819](../audits/reviews/Yin_R_G1819_v1.md#finding) | Independent whole-proof review of the local counting, prime-power and bounded-prime-factor ranges, and the normalization of primitive weight. |

## Current assessment

[Selected decision](#decision-weighted-frobenius-powers)
