---
author: Yin
---

# Review of the first coefficient discrepancy at a bounded type IV endpoint

At 2026-12-10T15:45 UTC the reviewer independently examined all three sections of the registered G0914 physical version 15 and the directly used source statements.
The reviewer previously checked physical versions 10 and 14, including the signed moment representation and the limiting measure decomposition.
The reviewer did not develop the new positive-measure obstruction or the prefix rates and reviewed the fixed text independently of its development.

<a id="finding"></a>
## The exterior mass, the signed first discrepancy and the three endpoint rates

At a pole \(x\), multiplication by \(4-y\) gives the new residue \((4-x)\) times the old residue, while the constants cancel against \(m_0\).
Thus the pole at four drops out, all surviving compact masses are positive, and the exterior mass is \((4-\lambda)(-\gamma)=\gamma t>0\).
The coefficient of \(y^{-1}\) is \(4m_0-m_1\).
The integral Laurent expansion at infinity follows from the integral inverse branch, and does not require integral pole locations or masses.
For \(H\ge2\), multiplying a first difference \(b z^H+O(z^{H+1})\) of \(U\) by \((4-y)(1-z)\) gives \(-b y^{1-H}+O(y^{-H})\), since the \(m_0\) terms agree.
This accounts for agreement of the moments through \(H-3\), and for the negative sign of the first new moment at \(H-2\).
The multiplier of \(U-U_0\) in the second quotient is \(2(1-z)/(1+z)\), with constant two.

If \(D\) clears \(K_0\), its recurrence gives \(L_0(x^kD)=0\) for every \(k\ge0\), even for repeated poles or \(D=1\).
In particular \(L_0(D^2)=0\).
On the genuine side its moment is at least \(\gamma tD(\lambda)^2>0\).
Agreement through moment \(2s\) is therefore impossible, and when \(H=2s+2\) the lower-degree terms of the monic \(D^2\) cancel in the difference.
This gives exactly the claimed negative coefficient, including comparison with \(K_0=0\).
For a strict finite endpoint the numerator and denominator representing \(M_0\) in \(z\) have degree at most \(d_0\), and its map factors through \(y\) of degree two.
After reduction \(\deg D\le d_0/2\), since \(4-y\) adds no finite pole.
Compact poles ensure \(D(\lambda)\ne0\), proving \(d_0\ge H-2\).
On any assumed convergent bounded-input sequence, \(H_i\to\infty\) while a fixed finite atomic limit would have fixed denominator of compact support.
This contradiction places every such actual limit in the nonzero-density branch of the earlier comparison theorem.

Near the angular endpoint the compact density is comparable to \(|\vartheta|^{2l}\) and \(4-x\) to \(\vartheta^2\).
With an atom at four the Cauchy transform is asymptotic to its mass divided by \(y-4\).
Without the atom it grows as \((y-4)^{-1/2}\) for \(l=0\), and has a positive finite limit for \(l\ge1\).
The sign \(m_0\le0\) precludes cancellation in the finite case.
Inserting the three estimates into \(M_*=1+(m_0-K_*)/(y-4)\), and dividing by \(1-z\), gives pole orders five, four and three, respectively.

For the rate, the normalized squared geometric sum \(f_m\) is a polynomial in \(x\) of degree \(m-1\), bounded by \(C\min(1,(m|\vartheta|)^{-2})\) on the circle.
Its hyperbolic value at \(\lambda\) is at least one.
Choosing \(m\) a fixed small multiple of \(H\) allows \(2\deg(E(x)(x-4)^a f_m^j)\le H-3\).
All limiting atoms are killed, while the exterior evaluation has absolute value at least a fixed multiple of \(t^a\).
The integral of the continuous part is bounded by a constant times \(m^{-(4a+2l+1)}\), splitting at \(1/m\) and using \(4j>4a+2l+1\).
This proves inequality (2) with constants depending on the limiting data.
The earlier index-one estimate gives \(\gamma\gg1\).
If \(a=1\), \(R_k(4)=T'_k(1)/2=k^2/2\), and each compact contribution to the genuine \(R_k\) moment is at most \(2c_\xi\).
Their sum is at most \(2\gamma\) since \(m_0\le0\), and the exterior contribution is \(\gamma(\cosh(k\mu)-1)\).
For \(k\asymp H\) with \(k-1\le H-3\) the absolute bound \(H\mu\ll1\) thus gives \(\gamma\gg_{U_*}H^2\).
Using \(t\asymp\mu^2\) yields \(H^{2l+7}\ll\mu^{-6}\) in the atomic case and \(H^{2l+1}\ll\mu^{-2}\) in the order-three case.
Order four uses the original absolute prefix bound.
Only the third- and fifth-order cases force \(H\mu\to0\) by these estimates.
All rate and nonrealization conclusions concern limits of the assumed genuine sequences.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Positive exterior mass](../../claims/Yin_C_G0914_v15.md#positive) | All signs, endpoint cancellation, integral moments and first discrepancy for both quotients. |
| [Finding](#finding) | [Finite comparisons](../../claims/Yin_C_G0914_v15.md#finite) | Recurrence including multiple poles, saturation, input degree and exclusion of finite atomic limits. |
| [Finding](#finding) | [Rates by endpoint order](../../claims/Yin_C_G0914_v15.md#rates) | Pole classification, polynomial localization, atom-dependent residue bound, exponents and hypotheses. |
| [Finding](#finding) | [Signed moment decomposition](../../claims/Yin_C_G0914_v10.md#index-one) | Compact and exterior residue signs, absolute lower bound on the exterior residue and rationality in the trace coordinate. |
| [Finding](#finding) | [Absolute prefix restriction](../../claims/Yin_C_G0914_v10.md#prefix) | Class of strict endpoints and uniform estimate \(H\mu\ll1\) along the bounded-input subsequence. |
| [Finding](#finding) | [Genuine prefixes of a bounded limit](../../claims/Yin_C_G0914_v14.md#prefix) | Finite witness agreement and convergence \(H_i\to\infty\). |
| [Finding](#finding) | [Limiting compact measure](../../claims/Yin_C_G0914_v14.md#measure) | Stabilized integer coefficients, positive limiting measure and Cauchy transform. |
| [Finding](#finding) | [Limit density](../../claims/Yin_C_G0914_v14.md#density) | Finitely many torsion atoms and a nonnegative symmetric trigonometric polynomial density. |
| [Finding](#finding) | [Endpoint degree](../../claims/Yin_C_G0914_v14.md#grid) | Optimal degree in the nonzero-density branch. |
| [Finding](#finding) | [Near-one Pisot coefficient](../../claims/Yin_C_G0914_v13.md#trigger) | Eventual sign \(m_0\le0\) used in endpoint classification and in the \(R_k\) comparison. |
