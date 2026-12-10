---
author: Yin
---

# Joint heights on selected divisor orbits

An agent outside the proof development of \(G0919\), physical version 2, independently inspected all four sections on 2026-12-10T11:25 UTC.
The reviewer received the fixed claim and the scope of the assignment, and consulted the fixed mathematical dependencies.
This agent had earlier reviewed physical version 1, including the single common-ideal norm.
The evaluation index and the joint estimate are checked here for version 2.
The reviewer received no substantive development discussion or prior finding on version 2.

<a id="finding"></a>
## The joint finite loss, the grid inequality and the primitive comparison

Equations (1)–(4), the full-grid equivalence and the bounded-\(s\) single-order equivalence hold for the indicated reciprocal pairs and selected orders.
In particular the lower estimate charges the common resultant once, and its cancellation leaves precisely the asserted upper allowance \(\log I_S\) for the finite loss.

For \(|t|=1,\ t\ne \pm1\), \(K=F+tG\) has degree \(d\), leading coefficient \(1+t\), and no root on the circle.
At a putative circle root, reciprocity and reality imply \(F+\overline tG\) also vanishes there, contradicting coprimality by subtraction.
For \(|z|=1\) and \(|\alpha|>1\), \(|\alpha-z|=|\alpha|\,|1/\overline\alpha-z|\).
Multiplication over the roots of the monic \(V\), allowing repetition, therefore gives the claimed reflected-root identity for \(|V(\alpha)|\).
Taking the product over all roots of \(K\) also gives its leading factor \(|1+t|^{\deg V}\), which combines with the exterior radii to produce \((\deg V)m(K)\) in the logarithm.
The reflected roots lie in the disk, where the maximum-modulus principle bounds \(|V|\) by its boundary maximum.
This includes \(V=1\).

At every \(z\) on the circle, \(F(z),G(z)\) are not both zero, and Jensen in \(t\) integrates \(\log|F(z)+tG(z)|\) to \(u(z)\).
For interchange with the \(z\) integral, subtract the bounded continuous \(u(z)\).
For each \(z\) the remaining logarithm has mean zero and positive part at most \(\log2\), giving a uniform absolute integral at most \(2\log2\).
The exceptional values \(t=\pm1\) have measure zero.
These facts give (2) and identify \(H\) in the full-grid estimates with the same integral.

For two coprime monic integer polynomials \(U,V\), the natural map from \(\mathbb Z[X]/(UV)\) into the product of the two factor rings is injective because \((U)\cap(V)=(UV)\), by monic division and coprimality over \(\mathbb Q\).
The quotient by its image is the additive group \(\mathbb Z[X]/(U,V)\), via subtraction of representatives.
Multiplication by \(V\) on the free group \(\mathbb Z[X]/(U)\) has determinant of absolute value \(|\operatorname{Res}(U,V)|\).
Successive factorizations now give \([B:A]=I_S\), including \(I_S=1\) for a singleton \(S\).
In \(B/J_B\), the image of \(A\) is a homomorphic image of \(\mathbb Z[X]/(F,G)\).
Its order divides \(R\), while the remaining additive quotient \(B/(A+J_B)\) is a quotient of \(B/A\) and has order dividing \(I_S\).
Multiplication of these exact group orders proves \(\prod N_q\mid R I_S\), without assuming comaximality in \(\mathbb Z[X]\) or equality of extended and contracted ideals.
Each factor \(N_q\) is the norm for the full ring of integers \(\mathbb Z[\zeta_q]\), including norm one for a unit ideal.

The lower full-grid estimate has a \(+\log R\) term.
Subtraction of the complementary group of roots by (2) and of the finite norms by (3) gives the lower half of (1).
For the upper estimate, removing a complementary orbit is permissible since the orbit sum is at least \(\log|\operatorname{Res}(\Phi_r,F)|\ge0\), even though individual summands can be negative.
The hypothesis excluding torsion roots of \(F\) makes this integral resultant nonzero and permits the quotient height at every sample, including a zero of \(G\).
The separate application of (2) to \(P_S\) gives the other upper bound.
The full-grid case uses \(V_S=1\), and \(q=1\) needs no change to the evaluation argument.

For \(p^e\parallel n\), a pair of distinct divisor orders contributes at \(p\) precisely when the two prime-to-\(p\) parts are equal, say \(m\).
The two orders have the form \(mp^j,mp^k\) with \(j<k\), and the local exponent in their resultant is \(\varphi(m)\varphi(p^j)\).
The fixed cyclotomic formula covers \(j=0\) and \(m=1\).
Summing over the divisors \(m\) gives \(n/p^e\), and for each \(k\), \(\sum_{j<k}\varphi(p^j)=p^{k-1}\).
The resulting normalized loss at \(p\) is \(\sum_{i=1}^e(\log p)/p^i\), with empty sum zero at \(n=1\).
This proves (4), and \(n\ge(2+\delta)d\) bounds the other normalized losses while keeping the coefficient of \(H\) uniformly positive.
At most a fixed number of prime divisors suffices since each local contribution is bounded by \(\log p/(p-1)\le\log2\).

For \(q=sp^e\), cancellation of \(\Phi_s(X^{p^e})/\Phi_s(X^{p^{e-1}})\) in \(X^{sp^e}-1\) gives the asserted product for \(\Psi_q\).
Composition with a monomial preserves the circle supremum.
At \(s=1\) the factors are \(1\) and \(X^{q/p}-1\), whose product has supremum two.
For general fixed \(s\), \(\|\Psi_q\|_\infty\) is uniformly bounded, and \(q/\varphi(q)=(s/\varphi(s))p/(p-1)\le2s/\varphi(s)\).
With \(\varphi(q)\ge(2+\delta)d\), division by \(\varphi(q)\) bounds every error and retains a positive lower coefficient, proving both directions of the last equivalence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Union of orbits](../../claims/Yin_C_G0919_v2.md#union) | Complete asserted grid bound, radial reflection, multiplicities, Jensen and interchange of integrals. |
| [Finding](#finding) | [Evaluation index](../../claims/Yin_C_G0919_v2.md#index) | Integral subring, group index, divisibility, every finite norm and complementary orbits. |
| [Finding](#finding) | [Full grid](../../claims/Yin_C_G0919_v2.md#full) | Complete prime-power sum, empty index, normalized errors and both directions of equivalence. |
| [Finding](#finding) | [One primitive sample](../../claims/Yin_C_G0919_v2.md#individual) | Prime powers, arbitrary fixed coprime multiplier, supremum, degree threshold and uniformity. |
| [Finding](#finding) | [Reciprocal pencil](../../claims/Yin_C_G0911_v11.md#pencil) | Hypotheses, no circle root at the generic parameter, Jensen integrability, full-grid bounds and constants. |
| [Finding](#finding) | [Projective height](../../claims/Yin_C_G0919_v1.md#finite-quotient) | Single common ideal, its finite logarithm, resultant-ring order, including one vanishing value. |
| [Finding](#finding) | [Comaximal orders](../../claims/Yin_C_G0919_v1.md#interval) | Earlier divisibility when the pairwise resultant index is one. |
| [Finding](#finding) | [Cyclotomic pair resultant](../../ledger/Yin_L_G0462_v54.md#cyclotomic-clearing) | Prime-power ratio criterion and exponent of the smaller order. |
| [Finding](#finding) | [Prime comparison](../../claims/Yin_C_G0911_v11.md#comparison) | Existing single-prime comparison and agreement at the same degree scale. |
