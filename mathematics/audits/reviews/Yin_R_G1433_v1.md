---
author: Yin
---

# Review of quantitative residual mass in matched Pisot returns

<a id="finding"></a>
## The Salem residues give the stated finite and asymptotic lower bounds

At 2026-12-11T10:30 UTC an agent for Yin independently reviewed the fixed statement and all three proof sections of G0147 v177.
The reviewer took no part in developing the proof and received the candidate and review assignment without development discussion, author explanations or earlier findings on v177.
The bounds hold for the indicated matched delay-one representations, with the stated restriction on growing torsion orders.

For \(D=A^*+\sigma zA\), substitution of \(A^*(\xi)=-\sigma\xi A(\xi)\) into the two numerators gives \(w_\xi^J=\sigma A(\xi)/D'(\xi)\) and \(\lambda_\xi/w_\xi^J=-(1-\xi)^2/(2\xi)\) with the specified kernel normalization.
The positive angular derivative gives simple circle poles and positive \(J\)-weights for either matched sign and every norm.
At a circle pole the multiplier is \(1-\Re\xi\), so precisely the pole at one, when present, disappears from \(K^0\).
At the positive Pisot root \(\theta\), the sign \(\sigma A^*(\theta)>0\) implies \(T(\theta)>0\) because every cyclotomic factor is positive above one.
The simple Salem root \(\tau\) separates the negative and positive values of \(T\) on \((1,\infty)\), hence \(\theta>\tau\) and \(A(\tau)<0\).
At \(r=1/\tau\) it follows that \(\sigma A(r)>0\) and \(D'(r)<0\), since \(D(0)=1\) and \(r\) is its first positive simple zero.
Both \(w_r^J\) and its multiplier are negative.
Under inversion \(H_\xi(1/z)=-H_{1/\xi}(z)\), so the anti-invariance of \(K^0\) pairs its kernel weights and carries the positive weight at \(r\) to \(\tau\).
After subtracting these kernels and those at the circle poles, the remainder is regular at infinity by degree comparison and is an anti-invariant constant, hence zero.
Evaluating at zero gives total weight \(q+1\), including \(b/2\) at each fourth root in the positive Boyd case.

The Taylor coefficient of a kernel at positive degree \(n\) is \(2\xi^{-n}\).
In a symmetric integral Laurent polynomial, inversion therefore recovers each pair of opposite exponents from precisely one Taylor coefficient of \(K^0\), including at a self-inverse pole.
The constant term uses the full kernel mass.
Integrality follows from \(D(0)=1\), so killing each positive torsion trace with \(V\) gives integral moments of the signed residues \(\rho_j V(x_j)\).
Multiplying their Laurent expansion at infinity by the monic \(S\) gives the integral numerator \(H_V\).
Using \(V^2\) gives positive nonzero residues at every Salem trace and hence a strict interlacer with leading coefficient \(a=\sum_j\rho_jV(x_j)^2\).
Its value divided by \(S'\) on the trace orbit belongs to the codifferent of the stated order, and its trace is \(a\).
For \(V=X\) the trace multiplier vanishes at the fourth-root trace and \(|x_j|\le \tau+\tau^{-1}\) everywhere.
Bertrand's postulate with \(8a\) gives \(p>8a\) and \(p+1\le16a\), so the cited prime estimate yields \(a\mu\ge(\log 2)/32\).
For \(\tau\le2\) the comparison \(a\le25R/4\) then gives \(R\mu\ge(\log 2)/200\).

The torsion poles of the rational germ are closed under Galois conjugation, and their traces are algebraic integers, so the squarefree polynomial \(U\) of the distinct positive-weight torsion traces is integral.
Its roots are disjoint from those of \(S\), since a unit-circle point with a specified trace must be one of its two reciprocal preimages and the Salem conjugates are nontorsion.
The resultant identity gives a nonzero integer in \((U,S)\), and an integral Bézout representation of its least positive integer \(k\) yields \(Uh=k\) at every Salem trace.
Consequently \(H_{Uh}/S\) has positive residues and its numerator has integral leading coefficient \(kR\), so the same prime estimate applies.
The empty torsion product gives \(k=1\).

At each root \(x_j\) of the monic \(S\), evaluation gives \(H_V(x_j)=S'(x_j)\rho_jV(x_j)\).
The absolute value of the product over the orbit is a positive integer equal to \(|\operatorname{disc}S|\,|\operatorname{Res}(S,V)|\prod_j\rho_j\).
The arithmetic-geometric mean inequality and \(|\operatorname{disc}T|=|T(1)T(-1)|\,|\operatorname{disc}S|^2\) give (4), including its factor \(d/2=m\).
For \(V=X\) the resultant has absolute value \(|S(0)|=|T(i)|\).
For \(V=D_h-2\), taking the product of \(2-D_h(x_j)=(1-\xi_j^h)(1-\xi_j^{-h})\) gives \(|T_h(1)|\) in absolute value.
Indeed the unique exterior conjugate has singleton fiber under powering, so the extension over the powered element has degree one and the powered roots run through the full orbit once.
On the compact traces \(|D_h-2|\le4\), and the exterior trace gives \(2\cosh(h\mu)-2\), as used in the interlacer estimate.

As \(\mu\to0\), bounded-degree finiteness forces \(d\to\infty\).
With \(h\mu=o(d)\), the cited powered endpoint estimate gives \(|T_h(1)|^{1/m}=(|T_h(1)|^{1/d})^2\to1\), while its discriminant estimate applies to the original \(T\).
Using \(|T(1)T(-1)|\ge1\) in (4) gives the constant \(1/(8e)\).
A fixed \(h=4\) works for the positive Boyd cofactor, and its least attainable norm is at least \(R-1\), which changes the lower bound on multiplication by \(\mu\) by at most \(\mu\).
Bounded cofactor degrees allow a fixed common multiple of the finitely many possible orders, while the negative Boyd cofactor has no positive torsion weight.
The independent check covers these applications of the cited results at their fixed statements and hypotheses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Quantitative residual mass](../../claims/Yin_C_G0147_v177.md#residue) | Both inequalities in (1), all sequences in (2), the finite bound and the least attainable norm. |
| [Finding](#finding) | [Kernel weights](../../claims/Yin_C_G0147_v177.md#weights) | Either matched sign, all circle and real weights, inversion, full partial fractions and fourth-root mass. |
| [Finding](#finding) | [Integral moments](../../claims/Yin_C_G0147_v177.md#integer) | Exact integral functional, signed and positive numerators, codifferent trace, finite prime bound and ideal generator. |
| [Finding](#finding) | [Resultant and changing orders](../../claims/Yin_C_G0147_v177.md#product) | Residue product, discriminant, powered endpoint, varying torsion orders, asymptotic constant and Boyd specializations. |
| [Finding](#finding) | [Fourth-root reduction](../../claims/Yin_C_G0147_v176.md#reduction) | Matched positive fourth-root setting and exact minimum over the indicated subtractions. |
| [Finding](#finding) | [Fourth-root residue](../../claims/Yin_C_G0147_v176.md#roots) | Equal \(J\)-weights and the normalization of \(b\). |
| [Finding](#finding) | [Trace interlacer](../../claims/Yin_C_G0345_v34.md#interlacer) | Positive residues, leading coefficient and the codifferent of the monogenic trace order. |
| [Finding](#finding) | [Return transforms](../../claims/Yin_C_G0147_v164.md#window) | Actual signed quotient, integral germ and normalization of \(J,K^0\). |
| [Finding](#finding) | [Circle derivative](../../claims/Yin_C_G0147_v155.md#measure) | Positive angular derivatives, simple circle zeros and kernel signs. |
| [Finding](#finding) | [General norm](../../claims/Yin_C_G0147_v157.md#density) | Circle positivity for a single-pole Pisot quotient at either matched sign and general norm. |
| [Finding](#finding) | [Pisot sign](../../claims/Yin_C_G0147_v76.md#completion) | Reversal sign at the positive exterior seed root. |
| [Finding](#finding) | [Moment numerator](../../claims/Yin_C_G0904_v160.md#powered) | Integral numerator from ordinary moments and preservation of the Salem orbit under powering. |
| [Finding](#finding) | [Finite prime bound](../../claims/Yin_C_G0904_v163.md#statement) | Prime inequality for any positive integral strict-interlacer leading coefficient. |
| [Finding](#finding) | [Trace discriminant](../../claims/Yin_C_G0904_v163.md#norm) | Identity relating the two discriminants and the two endpoint values. |
| [Finding](#finding) | [Powered limits](../../claims/Yin_C_G0904_v163.md#limits) | Endpoint limit for \(h\mu=o(d)\) and unpowered discriminant liminf at constant \(1/(4e)\). |
