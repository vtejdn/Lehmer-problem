---
author: Yin
---
# Simultaneous growth of Frobenius resultants of squarefree cyclotomic products

Exploration for Yin's Lehmer Task G0001, 2026-12-10.
The construction and estimates arose in a delegated investigation of the signed resultant upper bound.

<a id="finite-pool-statement"></a>
## A finite pool of primes

For a monic integer polynomial \(H\) and a prime \(p\), set
\[
D_p(H)=\operatorname{Res}(H(X),H(X^p))=\prod_{H(\alpha)=0}H(\alpha^p),
\]
counting the roots with multiplicity.
Write \(m(H)=\sum_{H(\alpha)=0}\log^+|\alpha|\).
For every nonempty finite set \(S\) of primes and every \(B>0\), there exists a squarefree monic reciprocal product \(F\) of cyclotomic polynomials, of degree \(d\), such that \(m(F)=0\) and
\[
    \frac{1}{d}\log|D_p(F)|\ \ge\ \log p+B\qquad(p\in S).
    \tag{1}
\]
In particular all the resultants in (1) are nonzero.
The same minimum over \(S\) tends to infinity along a sequence of squarefree monic reciprocal polynomials of any prescribed measure \(m(G)\) supplied by a fixed monic reciprocal irreducible noncyclotomic integer unit polynomial \(G\).

The [Frobenius resultant with multiplicities](../claims/Yin_C_G0217_v2.md#argument) and the elementary cyclotomic resultant evaluated below are established inputs.
The [cyclotomic source unit](../audits/literature/Lou97/Yin_U001.md#lou97-u001) gives the prime-power index formula and its linear-factor endpoint.
The present question concerns the actual integral resultants at several fixed primes after the negative and positive archimedean logarithms have been summed.

<a id="prime-index-factor"></a>
## The prime-index factor and the diagonal

For a prime \(q\) and an integer \(u\ge1\) with \(q\nmid u\), the primitive root orders give
\[
    \Phi_{qu}(X)=\frac{\Phi_u(X^q)}{\Phi_u(X)}.
\]
At a primitive \(u\)-th root \(\zeta\) both zeros in the quotient are simple, and its value is \(q\zeta^{q-1}\Phi'_u(\zeta^q)/\Phi'_u(\zeta)\).
Raising to the \(q\)-th power permutes the primitive \(u\)-th roots.
Multiplication over these roots and taking the absolute value therefore give
\[
    \left|\operatorname{Res}(\Phi_u,\Phi_{qu})\right|=q^{\varphi(u)}.
    \tag{2}
\]
This includes \(u=1\), where \(\Phi_1=X-1\), \(\varphi(1)=1\), and \(\Phi_q(1)=q\).
Reversing the order of the two monic factors preserves the absolute value.

In fact \(\left|\operatorname{Res}(\Phi_s,\Phi_{ps})\right|=p^{\varphi(s)}\) holds for every \(s\ge1\).
Equation (2) handles \(p\nmid s\).
If \(p\mid s\), then \(\Phi_{ps}(X)=\Phi_s(X^p)\), and the \(p\)-th powers of the primitive \(s\)-th roots run over the primitive \((s/p)\)-th roots with constant multiplicity \(\varphi(s)/\varphi(s/p)\).
Thus the absolute resultant at \(s\) is the absolute resultant at \(s/p\) raised to that multiplicity, which proves the formula by induction.
For \(p\mid M\), the same power map on the primitive \(M\)-th roots now gives
\[
    |D_p(\Phi_M)|
       =\left|\operatorname{Res}(\Phi_{M/p},\Phi_M)\right|^{\varphi(M)/\varphi(M/p)}
       =p^{\varphi(M)}.
    \tag{3}
\]

<a id="parity-and-directed-edges"></a>
## Cyclotomic orders from subsets

Choose pairwise disjoint finite sets of primes \(B_p\) for \(p\in S\), all disjoint from \(S\), and put \(\mathcal B=\bigcup_{p\in S}B_p\).
For each subset \(A\subseteq\mathcal B\), define
\[
    a_p(A)=1+\bigl(|A\cap B_p|\bmod 2\bigr),\qquad
    N_A=\prod_{q\in A}q\prod_{p\in S}p^{a_p(A)},\qquad
    F(X)=\prod_{A\subseteq\mathcal B}\Phi_{N_A}(X).
    \tag{4}
\]
The prime divisors outside \(S\) recover \(A\), so the \(N_A\) are distinct.
Every \(N_A>1\), so the factors in (4) are squarefree, pairwise coprime, monic, reciprocal and have constant coefficient one.
In particular \(d=\deg F=\sum_A\varphi(N_A)\).
For \(p\in S\) the \(p\)-th power of a primitive \(N_A\)-th root has order \(N_A/p\).
Equality \(N_A/p=N_C\) would first force \(A=C\) from the prime divisors outside \(S\) and then give incompatible \(p\)-adic exponents.
Consequently every factor
\[
    \operatorname{Res}\bigl(\Phi_{N_A}(X),\Phi_{N_C}(X^p)\bigr)
    \tag{5}
\]
in \(D_p(F)\) is a nonzero integer.

Fix \(p\in S\) and \(q\in B_p\).
Toggling membership of \(q\) partitions all the subsets into unordered pairs.
Write \(E,O\) for the endpoints with \(|E\cap B_p|\) even and \(|O\cap B_p|\) odd, respectively, and take (5) in the direction from \(O\) to \(E\).
The \(p\)-adic exponents of \(N_E,N_O\) are \(1,2\), respectively.
The two integers \(N_O/p\) and \(N_E\) are \(u,qu\) in some order, where \(q\nmid u\) and \(p\) divides \(u\) exactly once.
Raising primitive \(N_O\)-th roots to the \(p\)-th power covers the primitive \((N_O/p)\)-th roots exactly \(p\) times, including when \(p=2\).
It follows from (2) that the absolute value of the factor (5) for this ordered edge is \(q^{p\varphi(u)}\).

If \(N_E=u\), the two degrees sum to \([1+p(q-1)]\varphi(u)\).
If \(N_E=qu\), they sum to \([q-1+p]\varphi(u)\).
In both cases this sum is at most \(pq\varphi(u)\).
Since the \(q\)-pairs partition the full set of endpoints, the logarithms of their directed factors sum to at least \(d\log(q)/q\).
Different toggled primes give different ordered pairs, since their endpoints differ in exactly the toggled prime.
The diagonal pairs are disjoint from all these edges and contribute \(d\log p\) by (3).
All remaining factors in (5) have absolute value at least one.
Hence
\[
    \frac{\log|D_p(F)|}{d}\ \ge\ \log p+\sum_{q\in B_p}\frac{\log q}{q}
    \qquad(p\in S).
    \tag{6}
\]
The sum of \(1/q\) over the primes diverges, as follows by bounding harmonic partial sums by the corresponding finite Euler products.
Therefore every tail of \(\sum_q\log(q)/q\) diverges as well.
Successively choosing finite disjoint blocks from these tails gives a sum at least \(B\) for each \(B_p\), proving (1).

For example, for \(S=\{2\}\) and \(B_2=\{3\}\), (4) gives \(F=\Phi_2\Phi_{12}\).
Its diagonal factors have product \(2^5\), the directed factor from \(12\) to \(2\) has absolute value \(3^2\), and the reverse factor is \(\Phi_{12}(1)=1\).
Thus \(|D_2(F)|=288\).

<a id="irreducible-boundary"></a>
## Scope after adjoining a nontorsion factor

For the fixed \(G\) in the statement, \(G\) and all the cyclotomic factors are mutually coprime, so \(GF\) is squarefree and \(m(GF)=m(G)\).
The two cross resultants between \(G\) and \(F\) in \(D_p(GF)\) are nonzero integers, since a nonzero complex number is a root of unity exactly when its \(p\)-th power is a root of unity.
The factor \(D_p(G)\) is also a nonzero integer by the [noncollision argument for irreducible nontorsion inputs](../claims/Yin_C_G0217_v2.md#argument).
It follows that
\[
   \frac{\log|D_p(GF)|}{d+\deg G}
   \ \ge\ \frac{d}{d+\deg G}\left(\log p+\sum_{q\in B_p}\frac{\log q}{q}\right).
\]
Taking \(B\) to infinity makes this lower bound unbounded simultaneously over the finite set \(S\).
Thus a bound depending only on the fixed Mahler measure and the finite pool already fails for squarefree reciprocal polynomials that have cyclotomic factors, even when every tested resultant is nonzero.
Removing those factors leaves the fixed original \(G\), so the construction gives no obstruction for the signed resultants of irreducible nontorsion polynomials.

<a id="single-primitive-layer"></a>
## A primitive layer stable under finitely many torsion translations

Fix an integer \(Q\ge1\), so that every root of unity in a prescribed finite list of translations can be included in \(\mu_Q\) by choosing a common multiple of their orders.
Choose \(N>2\) divisible by every prime in \(S\), with \(Q\mid N\), \(\operatorname{rad}(N)\mid N/Q\), and with each prime dividing \(N\) occurring to exponent at least two.
For example, over all primes \(r\mid Q\prod_{p\in S}p\), take the exponent of \(r\) in \(N\) to be \(\max(2,v_r(Q)+1)\).
Relative to a primitive \(N\)-th root, multiplication by an element of \(\mu_Q\) adds a multiple of \(N/Q\) to its exponent.
Every prime dividing \(N\) divides this increment, so an exponent is coprime to \(N\) exactly when its translate is.
Thus every such translation permutes the primitive \(N\)-th roots.
For each \(p\in S\), (3) gives \(D_p(\Phi_N)=p^{\varphi(N)}\), with positive sign because conjugation pairs all the primitive \(N\)-th roots and the product is nonzero.
For example, for every \(\eta,\eta'\in\mu_Q\),
\[
  \prod_{\xi,\xi'\ {\rm primitive}\ N{\rm th}}
       |(\eta\xi)^p-\eta'\xi'|=p^{\varphi(N)}
\]
by reindexing the two sets of roots independently.
At every prime of the fixed pool, the normalized logarithm for this layer is exactly \(\log p\), even after any of the chosen translations.
The growth in (6) comes from interactions between distinct cyclotomic layers.

## Assessment history

### Decision cyclotomic-layers

| Field | Value |
| --- | --- |
| date | 2026-12-10T07:35 |
| status | proved |
| reason | The independent review confirmed the simultaneous lower bound, its directed degree accounting, and the precise boundary after adjoining a fixed nontorsion factor. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Finite pool](#finite-pool-statement) | Simultaneous unbounded normalized resultants. |
| argument | [Cyclotomic factors](#prime-index-factor) | Prime-index resultants, multiplicities and diagonal factors. |
| argument | [Choice of orders](#parity-and-directed-edges) | Pairing all subsets and summing their contributions. |
| argument | [Fixed noncyclotomic factor](#irreducible-boundary) | Nonzero cross resultants and a fixed positive measure. |
| argument | [Single layer](#single-primitive-layer) | Saturation under any prescribed finite list of torsion translations. |
| review | [Independent examination](../audits/reviews/Yin_R_G1120_v1.md#finding) | Statements and arguments at the linked scopes. |

## Current assessment

[Selected decision](#decision-cyclotomic-layers)
