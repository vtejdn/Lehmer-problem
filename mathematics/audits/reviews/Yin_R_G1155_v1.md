---
author: Yin
---

# Ramification in the primitive quotient-height test

An agent outside the development of \(G0911\), physical version 12, independently reviewed all three sections on 2026-12-10T11:25 UTC.
The reviewer received the fixed claim and the scope of the assignment, and consulted the fixed mathematical dependencies.
This agent had earlier reviewed the local tower calculation in \(G0919\), physical version 1.
The present derivation checks how it applies to the sampled pair.
The reviewer received no substantive development discussion or previous finding on version 12.

<a id="finding"></a>
## The local estimate, the weight of the exceptional orders and the interval implication

The two lower bounds in (1), both total-weight estimates and the resulting two sufficient conditions for a Lehmer gap hold under the stated hypotheses.
In particular the full primitive degree \(\varphi(q)\) occurs in the pointwise test at a ramified order.

For distinct sampled coordinates \(x=F(\zeta_q)\) and \(y=G(\zeta_q)\), divide the homogeneous coordinates by \(y-x\).
The product formula preserves the projective height, also if one of the coordinates is zero.
The triangle inequality bounds each archimedean contribution below by \(-\log2\), and at a finite place \(|y-x|\le\max(|x|,|y|)\).
In the embedding average above \(p\), the normalized logarithm of this quotient is \((v(y-x)-\min(v(x),v(y)))\log p\) for \(v(p)=1\).

In a fixed algebraic closure of \(\mathbb Q_p\), the roots of exact order \(mp^e\) are precisely the products \(w\xi\) of exact orders \(m,p^e\).
Reduction identifies the \(w\)'s with the \(\varphi(m)\) primitive residues, and all \(E=\varphi(p^e)\) choices of \(\xi\) give the same residue above a given \(w\).
For \(e\ge1\) the shifted cyclotomic polynomial \(\Phi_{p^e}(1+Y)\) is Eisenstein over the unramified field of \(w\), so \(v(\xi-1)=1/E\).
On writing \(F(w(1+Y))=\sum A_iY^i\), the multiplicity \(r\) of its residue root is exactly the first index with \(v(A_i)=0\), since the substitution has nonzero linear term modulo \(p\).
If \(r<E\), all indices below \(r\) give valuation at least \(1>r/E\) at \(Y=\xi-1\) and all higher indices give valuation strictly greater than \(r/E\).
This proves \(v(x)=r/E<t\), so \(v(y)=v(x)\) since \(v(y-x)\ge t\).
For \(r=E\) a tie can occur and the proof correctly uses only nonnegativity there.
For \(e=0\) the contributing case is \(r=0\), when \(x\) is a unit.
Averaging now gives the first inequality in (1).
The degree consumes at least \(E b_{m,e}+\sum_{r<E}r\) at these distinct residues, even if \(\overline F\) also vanishes at zero.
Since \(t\ge1\), this implies the second inequality.

The monic leading terms and equal constant terms of \(F,G\) cancel in \(G-F\).
This nonzero difference has at most \(d-2\) distinct nonzero complex roots, and an equality at one primitive root entails the full orbit.
Undefined projective points contribute no low order and may safely be included in this upper count.
At a remaining low order, \(\sum_{r<E}r/\varphi(q)\le1\) gives \(b_{m,e}\ge\gamma\varphi(m)\), and for \(e=0\) the sum is exactly zero.
Weighting by \(E\) and exchanging the finite contributions charges each nonzero residue of multiplicity \(r\) at the levels with \(\varphi(p^e)\le r\).
Their totients sum to \(p^L\) for a last level \(L\), including \(p=2\) where both initial levels have totient one.
For \(L\ge1\), \(p^L\le pr/(p-1)\), and for \(L=0\) the same bound follows from \(r\ge1\).
The unramified count charges each distinct residue just once.
This gives (2) and (3) only under their respective strict positivity conditions on \(\gamma,\gamma_0\).

If a positive gap fails, select the reciprocal seed of arbitrarily small positive measure \(\mu\) and stable power degree supplied by the fixed descent.
For a prescribed \(J\), the exponent \(a=p^J(\lfloor u/(p^J\mu)\rfloor+1)\) lies strictly in \(u<a\mu<v\) once \(p^J\mu<v-u\).
Both power polynomials are minima with constant one and distinct positive measures.
The coefficient congruence gives the required divisibility by \(p^{v_p(a)+1}\) whether or not further divisibility happens.
At sufficiently large \(J\) the bounds (2) and (3) contradict their respective strict weight hypotheses.
Finally \(\varphi(q)\ge(1+\delta)d\) excludes a collision by degree and makes (1) strictly larger than \(B\) for all sufficiently large depths.
The result proves the implications and places no unconditional upper estimate on the required heights throughout the interval.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Local estimate](../../claims/Yin_C_G0911_v12.md#local) | Projective scaling, all local embeddings, strict multiplicity cutoff and full totient denominator. |
| [Finding](#finding) | [Weight estimates](../../claims/Yin_C_G0911_v12.md#weights) | Collisions, counts by multiplicity and order, both positivity conditions and the repeated dyadic totient. |
| [Finding](#finding) | [Prescribed interval](../../claims/Yin_C_G0911_v12.md#interval) | Both sufficient conditions, exact quantifiers and exclusion at large primitive degree. |
| [Finding](#finding) | [Relative heights](../../claims/Yin_C_G0911_v10.md#relative) | Product-formula normalization and the embedding average. |
| [Finding](#finding) | [Local tower calculation](../../claims/Yin_C_G0919_v1.md#tails) | Unramified lift, totally ramified parameter and unique minimum below the ramification degree. |
| [Finding](#finding) | [Degree descent and coefficient divisibility](../../claims/Yin_C_G0911_v1.md#digits) | Reciprocal degree-preserving seed and guaranteed prime-power divisibility. |
| [Finding](#finding) | [Interval placement](../../claims/Yin_C_G0911_v1.md#window) | Placement of the divisible exponent in the strict prescribed interval. |
| [Finding](#finding) | [Earlier interval test](../../claims/Yin_C_G0911_v10.md#interval-test) | Universality and the role of the conditional height supply. |
| [Finding](#finding) | [Earlier order restrictions](../../claims/Yin_C_G0911_v11.md#interval) | Primitive-degree comparison on divisible powers. |
