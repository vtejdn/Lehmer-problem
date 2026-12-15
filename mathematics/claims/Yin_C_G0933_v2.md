---
author: Yin
---

# Simple primitive divisors at every power beyond a fixed power of the degree

<a id="statement"></a>
## Uniformity as the field and the unit vary

Let \(\alpha\) be a nontorsion algebraic unit of degree \(d\), \(K=\mathbb Q(\alpha)\), with monic minimal polynomial \(Q\).
Use the [absolute logarithmic height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(h=h(\alpha)\) and total logarithmic Mahler measure \(\mu=m(Q)=dh\).
For a nonzero algebraic integer \(z\) in a number field \(E\) of degree \(f\) set
\[
 L_E(z)=f^{-1}\log|N_{E/\mathbb Q}(z)|,\qquad
 R_E(z)=f^{-1}\sum_{\mathfrak p\mid(z)}\log N\mathfrak p.
\]
Use integer valuations and write \(o_{\mathfrak p}(\alpha)\) for the multiplicative order of the reduction at a prime ideal of \(K\).
Let \(\Phi_N\) denote the monic cyclotomic polynomial of order \(N\) and put
\[
 S_N(\alpha)=\frac1d
   \sum_{\substack{o_{\mathfrak p}(\alpha)=N\\
                v_{\mathfrak p}(1-\alpha^N)=1}}\log N\mathfrak p .
\]
Distinct ideals over the same rational prime are counted separately.

For every fixed \(\kappa>0\), uniformly over all such units with \(N\ge d^{1+\kappa}\), as \(N\to\infty\),
\[
 \boxed{\quad S_N(\alpha)\ \sim\ R_K(\Phi_N(\alpha))\
             \sim\ L_K(\Phi_N(\alpha))\ \sim\ \varphi(N)h .\quad}        \tag{1}
\]
In particular
\[
             \frac1{\varphi(N)}
             \sum_{\operatorname{ord}(\zeta)=N}\log|Q(\zeta)|
                        =(1+o_\kappa(1))\mu.                            \tag{2}
\]
There is no upper bound on \(\mu\), no assumption about the degree of any power of \(\alpha\), and no exceptional set of indices in this range.
These are relative asymptotics even for a hypothetical sequence with \(\mu\to0\).
The full irreducible polynomial and its ideal factorizations enter the proof.
No estimate on the positive part of the sum in (2) or on the size of the largest underlying rational prime is asserted.

<a id="inputs"></a>
## Provenance and inputs

This is a project deduction for Yin on 2026-12-15T06:46 UTC for [G0001](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) and its [joint contract](../tasks/Yin_T_G0002_v1.md#contract).
I use the [relative higher \(abc\) theorem, Ope26u](../audits/literature/Ope26u/Yin_U001.md#equal-field), at the [accepted external scope](../audits/literature/Ope26u/Yin_U001.md#evidence).
The proof uses only triples over the field containing the point, with relative degree one.
By the [normalization and triple specialization](../audits/literature/Ope26u/Yin_U001.md#normalization), for every \(\varepsilon,u>0\) and every unit \(x\ne1\) in \(E\),
\[
 h(x)\le(1+\varepsilon)R_E(1-x)+C_{\varepsilon,u} f^u(1+\delta_E),
 \qquad
 \delta_E=f^{-1}\log|\operatorname{disc}E|.                              \tag{3}
\]
The independence of \(C_{\varepsilon,u}\) from the varying base field \(E\) is essential.
The result relies on the cited theorem, whose external verification and local inspection have distinct scopes.

The choice of a small squarefree part of the index and the summation over twists adapt [Pineda Montoya, PM26, Lemma 3.1 and Propositions 3.3–3.4, pp. 14–17](../literature/pdf/PM26.pdf#page=14).
That argument works with real Lehmer pairs, a field of bounded degree before twisting and a rational cyclotomic value.
Here the initial degree can be a power of \(N\).
We control the cost in (3) by an integral basis of a sublattice and charge all unwanted cyclotomic factors by their degrees and lengths.
In particular, no rationality of the value in \(K\) is needed.

For comparison, [Pineda Montoya, PM26b, Lemma 2.3, (2.5), pp. 9–10](../literature/pdf/PM26b.pdf#page=9) retains a \(d^5\) factor in one error term for the total primitive weight including multiplicities.
[Its Theorem 1.2](../literature/pdf/PM26b.pdf#page=4) fixes the degree, and [Theorem A.1](../literature/pdf/PM26b.pdf#page=51) restricts the degree to \(o(\log N/(\log\log N\log\log\log N))\).
Those comparisons concern the stated estimates, without reliance on their proofs.
The elementary data on [cyclotomic polynomials, Bel17, pp. 3, 6–7](../audits/literature/Bel17/Yin_U001.md#bel17-u001), [norms of ideals, Sut21c, pp. 4–5](../literature/pdf/Sut21c.pdf#page=4) and [Voutier's Corollary 2](../audits/literature/Vou96/Yin_U001.md#height) are used at statement scope.

<a id="size"></a>
## Two uniform estimates

Set \(\rho=\kappa/(1+\kappa)\), so \(d\le N^{1-\rho}\).
Since the only rational units are torsion, \(d\ge2\).
Voutier gives
\[
      \mu>\frac{2}{\log^3(3d)},\qquad
      \varphi(N)h\ge N^{\rho-o(1)}.                                    \tag{4}
\]
Indeed \(N/\varphi(N)\le 2^{\omega(N)}\le\tau(N)=N^{o(1)}\), where \(\omega\) counts distinct primes and \(\tau\) counts positive divisors.
For the divisor estimate, in the prime factorization the contribution \(a+1\) from \(p^a\) is at most \(p^{ta}\) once \(p^t\ge2\).
For each remaining prime \(\sup_{a\ge0}(a+1)p^{-ta}\) is finite.
Now take any fixed \(t>0\).

For every \(s\ge1\),
\[
                L_K(\Phi_s(\alpha))
                   \le\varphi(s)h+O(\tau(s)\log(2s)).                   \tag{5}
\]
To see this, on \(|z|=e^{-1/s}\) every \(1-z^j\), \(1\le j\le s\), has modulus in \([1/(2s),2]\).
By Möbius inversion of the cyclotomic factorization, \(\Phi_s\) is, up to sign, a product of at most \(\tau(s)\) of these factors and their inverses.
The circle maximum is at most \((2s)^{\tau(s)}\).
Cauchy's coefficient estimate bounds every coefficient by \(e(2s)^{\tau(s)}\), since the degree is at most \(s\).
The sum of their absolute values is at most \((s+1)e(2s)^{\tau(s)}\).
Bound each conjugate value by this sum times \(\max(1,|\sigma(\alpha)|)^{\varphi(s)}\) and take the average of the logarithms.
In particular summing the errors in (5) over any subset of the divisors of \(N\) costs \(O(\tau(N)^2\log(2N))=N^{o(1)}\).

<a id="twists"></a>
## Twists of small order in the enlarged field

Put
\[
 y=\frac{\rho}{32}\log N,\qquad
 q=\prod_{\substack{p\mid N\\p\le y}}p,\qquad k=N/q,\qquad
 A(Z)=\Phi_q(Z^k),\qquad a=k\varphi(q).
\]
Here and below \(p\) denotes a rational prime.
For large \(N\),
\[
 q\le N^{\rho/8},\qquad
 1\le\frac{a}{\varphi(N)}
   =\prod_{\substack{p\mid N\\p>y}}(1-1/p)^{-1}
   \le \exp\left(\frac{2\log N}{y\log y}\right)=1+o_\kappa(1).          \tag{6}
\]
Indeed the primes in \((m,2m]\) divide \(\binom{2m}{m}\le 4^m\) for integral \(m\ge1\).
Summing on successive dyadic intervals up to the least power of two at least \(y\) gives \(\sum_{p\le y}\log p\le4y\).
At most \(\log N/\log y\) primes dividing \(N\) exceed \(y\), giving the other bound.
The identity in (6) allows primes common to \(q\) and \(k\).

Let \(E=K(\zeta_q)\), where \(\zeta_q\) has order \(q\), and write \(l=[E:K]\), \(f=dl\le dq\le N\).
Take \(\zeta_1=1\).
We have
\[
             \delta_E\le\log f+2(d-1)h\le\log N+2\mu.                  \tag{7}
\]
In fact the \(f\) products \(\alpha^i\zeta_q^j\), \(0\le i<d,\ 0\le j<l\), form a rational basis of integral elements by the tower law.
The absolute field discriminant divides the absolute discriminant of this lattice by the index formula.
The latter is the squared absolute determinant of the embedding matrix.
In a row corresponding to \(\sigma\), its Euclidean norm is at most \(\sqrt f\max(1,|\sigma(\alpha)|)^{d-1}\).
Multiply the bounds and use the equal multiplicities of extensions of embeddings.
This is the Vandermonde argument of [Mah64, Lemma 1 and Theorem 1](../literature/pdf/Mah64--reprint.pdf#page=6) with a root of unity in the second coordinate.

For each primitive \(q\)-th root \(\xi\), \(x=\xi^{-1}\alpha^k\) is a unit different from one of height \(kh\).
At a prime of \(E\) away from \(q\) the \(q\)-th roots are distinct in the residue field, since \(Z^q-1\) has simple roots there.
At most one twist can meet one.
Every such contact divides \(A(\alpha)\).
Above \(p\mid q\), all primes of \(E\) together cost at most \(\log p\) per twist after division by \(f\), by the ramification-degree formula.
Also \(R_E(z)\le R_K(z)\) for any nonzero integer \(z\) of \(K\), since for each ideal \(\mathfrak p\) of \(K\) the residue degrees above it sum to at most \(l\).
Consequently
\[
 \sum_{\operatorname{ord}(\xi)=q} R_E(1-\xi^{-1}\alpha^k)
     \le R_K(A(\alpha))+\varphi(q)\log q.                              \tag{8}
\]

<a id="transfer"></a>
## A lower bound on the prescribed cyclotomic factor

Set \(u=\rho/4\) and fix \(\varepsilon>0\).
Summing (3) and applying (7)–(8) yields
\[
 R_K(A(\alpha))
 \ \ge\ \frac{ah}{1+\varepsilon}
     -O_{\varepsilon,\kappa}\big(N^{3\rho/8}(1+\log N+\mu)\big).
\]
The error divided by \(\varphi(N)h\) tends uniformly to zero.
For the terms independent of \(\mu\) use (4), and for the remaining term use \(d/\varphi(N)\le N^{-\rho+o(1)}\).

Since \(A\mid Z^N-1\) and \(Z^N-1\) has distinct roots, \(A\) is a product of distinct \(\Phi_s\) with \(s\mid N\).
For a root of order \(N\), its \(k\)-th power has order \(q\), so \(\Phi_N\mid A\).
With \(B=A/\Phi_N\), (5) gives
\[
 R_K(A(\alpha))\le R_K(\Phi_N(\alpha))+L_K(B(\alpha))
       \le R_K(\Phi_N(\alpha))+(a-\varphi(N))h+N^{o(1)}.
\]
By (4) and (6) the last two terms after \(R_K(\Phi_N(\alpha))\) are \(o_\kappa(\varphi(N)h)\).
This gives a uniform lower limit of at least \(1/(1+\varepsilon)\) for \(R_K(\Phi_N(\alpha))/(\varphi(N)h)\).
We may now take arbitrarily small fixed \(\varepsilon\), without varying it with the unit or index.
The reverse estimate follows from \(R_K\le L_K\) and (5).

<a id="simple"></a>
## Exact order and multiplicity

Put \(z=\Phi_N(\alpha)\).
For a valuation \(v\ge1\), \(\mathbf1_{v=1}\ge 2-v\).
Thus the normalized weight of ideals of valuation one in \(z\) is at least \(2R_K(z)-L_K(z)\).
Omitting those above rational primes dividing \(N\) loses at most \(\log N\).
Elsewhere \(Z^N-1\) is separable in the residue field.
Its cyclotomic factors have disjoint roots there, and the roots of \(\Phi_N\) are exactly those of order \(N\), by the factorizations for all divisors of \(N\).
At such a prime of \(K\) dividing \(z\), the valuation of \(1-\alpha^N\) is the valuation of \(z\).
Conversely an order \(N\) element in a finite residue field has characteristic prime to \(N\).
We conclude
\[
           2R_K(z)-L_K(z)-\log N\le S_N(\alpha)\le R_K(z).
\]
This proves (1).
The equality of \(|N_{K/\mathbb Q}(z)|\) with \(\prod_{\operatorname{ord}(\zeta)=N}|Q(\zeta)|\) follows by multiplying the root differences, and gives (2).

<a id="limits"></a>
## Range of the conclusion

The estimate at each \(N\) holds throughout a range where \(Nh\) tends to infinity at least as a fixed positive power of \(N\), up to a subpower factor.
The proof gives neither a uniform estimate at \(N\) comparable to \(d\) nor a bound for the separate positive and negative logarithms on a primitive orbit.
The two can cancel in (2).
No Lehmer gap follows from (1) without an additional obstruction to the required weight at these orders.

## Assessment history

### Decision uniform-primitive-divisors

| Field | Value |
| --- | --- |
| date | 2026-12-15T06:59 |
| status | proved |
| reason | The twist sum retains nearly the full cyclotomic degree. The discriminant of the integral lattice and the divisor error stay below the main term uniformly for every fixed positive separation exponent. This gives simple primitive weight and a signed mean, using the accepted equal-field theorem. It does not bound the separate positive part or treat orders comparable to the degree. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All definitions, ideal weights, uniformity over units, relative limits (1)–(2) and exclusions. |
| argument | [Inputs](#inputs) | Specialization (3), source use, adaptations and comparisons. |
| argument | [Size](#size) | Estimates (4)–(5), coefficients and aggregate divisor errors. |
| argument | [Twists](#twists) | Estimates (6)–(8), tower basis, discriminant, height, contacts and descent. |
| argument | [Transfer](#transfer) | Uniform field cost, quotient and order of limits for the prescribed factor. |
| argument | [Simple divisors](#simple) | Valuations, exact order, bad primes and norm identity through (2). |
| argument | [Limits](#limits) | Power height, signed cancellation and remaining Lehmer question. |
| dependency | [Equal fields](../audits/literature/Ope26u/Yin_U001.md#equal-field) | \(n=2,\ b=1\), polynomial one, arbitrary positive rates, uniform constant and zero relative charge. |
| dependency | [Normalization](../audits/literature/Ope26u/Yin_U001.md#normalization) | Projective height, unit triples and one normalized weight per ideal. |
| dependency | [Evidence](../audits/literature/Ope26u/Yin_U001.md#evidence) | External acceptance, immediate proof interfaces, comparison evidence and limits. |
| dependency | [Smy08-U001](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, absolute height, embeddings and field extension. |
| dependency | [Vou96-U001](../audits/literature/Vou96/Yin_U001.md#height) | Corollary 2 for the minimum possible scale in (4). |
| dependency | [Bel17-U001](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Monicity, degree, integrality, divisor factorization and irreducibility. |
| dependency | [Sut21c](../literature/pdf/Sut21c.pdf#page=4) | Lecture 6, pp. 4–5, Propositions 6.6–6.7, Theorem 6.10 and Corollary 6.11 for both norm calculations. |
| support | [Mah64, Lemma 1](../literature/pdf/Mah64--reprint.pdf#page=2) | Determinant inequality and Vandermonde application on pp. 257–258. |
| support | [Mah64, Theorem 1](../literature/pdf/Mah64--reprint.pdf#page=6) | Polynomial bound on p. 261 as attribution for the method in (7). |
| support | [PM26](../literature/pdf/PM26.pdf#page=14) | Hexagon 2612.02055v1, Lemma 3.1 and Propositions 3.3–3.4, pp. 14–17, method and scope only. |
| support | [PM26b, Theorem 1.2](../literature/pdf/PM26b.pdf#page=4) | Hexagon 2612.01833v1, fixed-degree scope and weight convention (1.2) on p. 2. |
| support | [PM26b, Lemma 2.3](../literature/pdf/PM26b.pdf#page=9) | Pages 9–10, (2.5), multiplicity and degree dependence. |
| support | [PM26b, Theorem A.1](../literature/pdf/PM26b.pdf#page=51) | Growth condition on the degree on p. 51, comparison only. |
| review | [R1812](../audits/reviews/Yin_R_G1812_v1.md#finding) | Independent whole-proof review, including the primary statement of Ope26u, its height normalization and external comparison evidence. No local kernel replay is claimed. |

## Current assessment

[Selected decision](#decision-uniform-primitive-divisors)
