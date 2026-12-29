---
author: Yin
---

# The cyclotomic factors of the trace construction

<a id="origin"></a>
## Improving the count of roots of unity

I obtained this classification in draft D129 as a research delegate for Sheng Yin on 29 December 2026 UTC in [S50](../strategies/Yin_S_G0050.md#trace) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [period argument of C964](Yin_C_G0964_v1.md#torsion) bounds the number of roots of unity by \(4s\).
Reducing the two possible sign equations modulo four determines all these roots.

<a id="torsion"></a>
## The full polynomial

Use the [parameters and polynomials of C964](Yin_C_G0964_v1.md#statement) with \(q=2^r\), \(r\ge1\), even \(k\ge4\), \(b\ge1\), \(4s<d\), \(D=q^k-1\), \(d=q^{k-1}-2\) and \(s=b(b+1)/2\).
Put \(g_i=\gcd(D,i)\).
The product of all monic cyclotomic factors of \(F\) is
\[
            C_F(X)=\frac{(X^{g_b}+1)(X^{g_{b+1}}+1)}{X+1}.             \tag{1}
\]

Indeed, for a root of unity \(\zeta\) of \(F\), [C964](Yin_C_G0964_v1.md#torsion) gives \(\epsilon=\zeta^D=\pm1\).
Then \(u=\zeta^q\) has odd order \(L\mid D\) and
\[
 B(u)=-\epsilon B(u^{-1}),\qquad B(U)=\prod_{i=1}^b(1-2U^i).
\]
Reduce in the ring \(\mathbb Z[u]\) modulo four and then, after cancelling a factor of two, reduce into a residue field at a prime over two.
Write \(v\) for the image of \(u\) there.
It still has order \(L\) since all \(L\) powers of \(u\) reduce to distinct roots of the separable polynomial \(X^L-1\), by its full linear factorization.
For \(L=1\) the equation forces \(\epsilon=-1\), and the claim follows directly.
Assume \(L>1\).

When \(\epsilon=-1\) the expansion gives \(\sum_{i=1}^b(v^i+v^{-i})=0\).
Multiplication by \(v^b(v+1)\) gives \((v^b+1)(v^{b+1}+1)=0\), so \(L\mid b\) or \(L\mid b+1\).
Conversely, in either case the multiset of \(u^i\), \(1\le i\le b\), is invariant under inversion by partitioning into full periods and possibly a final period missing the value one.
Thus \(B(u)=B(u^{-1})\) holds exactly.

When \(\epsilon=1\) the expansion gives \(\sum_{i=-b}^b v^i=0\), so \(L\mid 2b+1\).
After cancelling all complete periods the equation is \(C(u)=-C(u^{-1})\), where
\[
             C(U)=\prod_{i=1}^{(L-1)/2}(1-2U^i).
\]
The complete periods are nonzero and identical on both sides.
Since \(\prod_{i=1}^{L-1}(1-2u^i)=2^L-1\), we have \(C(u)^2=-(2^L-1)\).
The [cyclotomic automorphism](../audits/literature/Bel17/Yin_U001.md#bel17-u001) \(u\mapsto u^2\) of \(\mathbb Q(u)\) therefore gives \(C(u^2)=\pm C(u)\).
Expanding this equality modulo four as before gives \(T^2+T\in\mathbb F_2\) with \(T=\sum_{i=1}^{(L-1)/2}v^i\), and hence \(T^4=T\).
But
\[
                  T^2=\frac{v^2+v}{1+v^2}=\frac v{1+v}.
\]
This implies \(v\in\mathbb F_4\), forcing \(L=3\).
In that case \(C(u)+C(u^{-1})=2-2(u+u^{-1})=4\), a contradiction.

For \(\epsilon=-1\) write \(\zeta=-w\) with \(w^D=1\).
Since \(\gcd(q,D)=1\), \(w\) and \(u=w^q\) have the same order.
The admissible \(w\) are exactly the roots of \(X^{g_b}-1\) or \(X^{g_{b+1}}-1\).
The two sets meet only at one since \(\gcd(g_b,g_{b+1})=1\).
Both exponents are odd and \(F\) has simple roots, proving (1).

<a id="selection"></a>
## Which cyclotomic factors belong to the selected lift?

Now assume \(k=q^2\) and \(b+1\le q\), in particular the choice \(r\ge2,\ b=\lfloor q/r\rfloor\) in [C964](Yin_C_G0964_v1.md#statement).
Then \(g_b,g_{b+1}\) both divide \(q^{k/2}-1\).
Indeed, for \(L=g_b\) or \(g_{b+1}\) with \(L>1\), the order of \(q\) modulo \(L\) divides \(k\) and is less than \(k\) since it is at most \(L-1\le q-1\).
As \(k\) is a power of two, this order divides \(k/2\).

Every reduction of a cyclotomic root from (1) other than \(-1\) therefore lies in \(\mathbb F_{q^{k/2}}^\times\setminus\{1\}\).
The [subfield observation of C964](Yin_C_G0964_v1.md#period) puts all these residues in the selected set \(S\).
The residue of \(-1\) is excluded.
Consequently, over \(\mathbb Z_2\) the factor \(Q\) contains \(C_F/(X+1)\) and is coprime to \(X+1\).
Indeed \(C_F/(X+1)\) divides \(F=QH\), and its reduction is coprime to \(\overline H\) by [the coprime lift](Yin_C_G0964_v1.md#lift).
Thus it divides \(Q\) by coprimality over \(\mathbb Q_2\) and monic division.
If \(Q\) descends to the integers, its entire cyclotomic part is
\[
            C_Q(X)=\frac{(X^{g_b}+1)(X^{g_{b+1}}+1)}{(X+1)^2}.
\]
In particular \(C_Q(1)=1\), \(C_Q(-1)=g_b g_{b+1}\), and
\[
   g_b g_{b+1}\mid Q(-1),\qquad
   \deg(Q/C_Q)=q^{k-1}-g_b-g_{b+1}.
\]
This describes the torsion contribution to descent and leaves the remaining roots to be tested.

## Assessment history

### Decision cyclotomic

| Field | Value |
| --- | --- |
| date | 2026-12-29T02:57 |
| status | proved |
| reason | I accept the classification since the two possible signs reduce to the stated exact orders and one contradiction. Membership of the remaining cyclotomic roots in the lift uses the additional half-degree subfield condition proved there. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Question](#origin) | Classification of roots of unity in the whole polynomial. |
| statement | [Classification](#torsion) | The exact cyclotomic part (1), its allocation under the additional hypotheses and the conditional consequences for the selected factor. |
| argument | [Signs](#torsion) | Both choices of the period sign, the congruence modulo four and the converse. |
| argument | [Allocation](#selection) | Half-degree subfield at the specified indices, coprime lifting, endpoint values and remaining degree. |
| dependency | [Period signs](Yin_C_G0964_v1.md#torsion) | The initial restriction on every root of unity. |
| dependency | [Selection](Yin_C_G0964_v1.md#statement) | Parameters and the two local polynomials. |
| dependency | [Cyclotomic fields](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | The automorphism induced by squaring for odd orders. |
| dependency | [Subfield](Yin_C_G0964_v1.md#period) | Trace cancellation on the half-degree subfield. |
| dependency | [Lift](Yin_C_G0964_v1.md#lift) | Coprime monic lifting and the omitted residue. |
| review | [R2563](../audits/reviews/Yin_R_G2563_v1.md#finding) | Isolated independent review of the classification, converse, subfield conditions and conditional consequences. |

## Current assessment

[Selected decision](#decision-cyclotomic)
