---
author: Yin
---

# Review of concentration of arithmetic trace differences below Mahler measure two

<a id="finding"></a>
## The reciprocal family realizes the claimed transition in averaged errors

At 2026-12-11T10:54 UTC an agent for Yin independently reviewed all four sections of G0147 v179 and checked the stated application of G0147 v175.
The reviewer received the fixed proof and its scope without participating in the proof development or receiving development notes, author explanations or prior review conclusions about v179.

The shifted polynomial is monic and reduces to \(z^{2n}\) modulo two, and its constant is \(-2\).
This proves irreducibility even for \(n=2\).
At the first positive root \(r\) both factors \(1-2r^{n\pm1}\) are positive.
Equality in the two reverse triangle inequalities on its circle requires the two arguments \((n-1)\arg z\) and \((n+1)\arg z\) to vanish modulo \(2\pi\).
The exponents are coprime, so reciprocity gives a unique conjugate \(\alpha_n=r^{-1}\) of largest modulus.
An automorphism taking one of two distinct conjugates with equal \(m\)-th powers to \(\alpha_n\) would take the other to a different conjugate of the same modulus.
Hence all \(2n\) images of \(\alpha_n^m\) are distinct for every positive integer \(m\), proving equality of the nested fields.
At this positive exterior root the trace equation gives \(\alpha_n^n<4\alpha_n\), and inversion gives the same logarithmic bound for every interior conjugate.

Reciprocity identifies the logarithmic derivative with the ordinary power sums.
Through \(pN_n\), both coefficients in a representation by \(n-1,n+1\) are \(O(pC_n)\), uniformly in \(1\le p\le Y_n\).
The map \(j\mapsto pj\) is injective, so the union has \(O(C_n^5)\) indices.
On this union the common bound for traces and differences is \(O(n)\exp(O(C_n^2))\).
Division by \(N_n\asymp nC_n\) gives an upper bound \(n^{s-1+o(1)}\) for (1) at every fixed \(0<s<1\).
For \(l<n+1\), a nonzero coefficient of \(n+1\) in a representation of \(l(n-1)\) would be at least \(n-1\) and contribute at least \((n-1)(n+1)>l(n-1)\).
The pure term in the logarithm therefore gives the stated exact dyadic discrepancy at \(j=\lfloor C_n\rfloor(n-1)\).
That index alone gives an average at least \(((n-1)(4^{\lfloor C_n\rfloor}-2^{\lfloor C_n\rfloor})-B)/N_n\), which diverges for every fixed \(B\), uniformly over the signed measures.
Taking the zero measure realizes the counterexamples to the proposed density and fractional-moment bounds on the odd-\(k\) subsequence.
The degree bounds in v175 also permit any fixed degree-linear window there, since restriction leaves at most \(O(C_n^5)\) exceptional indices.

The two circle factors yield \(2|2\cos t-\cos(nt)|\) for the modulus.
The damped logarithms have an integrable lower bound and a constant upper bound, so their integrals converge to the logarithmic Mahler measure after including the constant \(\log 2\).
Periodicity selects \(k=nl\), and translation by \(\pi\) cancels every odd \(l\) for even \(n\).
For \(K=nl\), the perturbed phases \(\theta(u)\pm u/n\) retain a uniform second derivative bound away from zero near both critical points and a uniform first derivative bound away from zero on the complement.
The transition intervals with derivative at most \(K^{-1/2}\) in modulus have length \(O(K^{-1/2})\) near the critical points, and integration by parts on the other intervals gives \(O(K^{-1/2})\) overall.
This gives the summable majorant \(O(l^{-3/2})\) for the scaled series, independently of \(n\) and the damping parameter.

For fixed even \(l\), the quadratic change of variable at each critical point gives \(du/dv=a^{-1/2}\) at \(v=0\), where \(a=1/\sqrt3\), and the amplitude \(\cos(lu)\) equals one there.
Integration by parts bounds the scaled Fresnel tails by \(O_l(1/L)\) because the amplitudes have uniformly bounded variation after dilation.
The signatures are opposite, and the real contributions are equal since \(K\pi\) is a multiple of \(2\pi\).
Adding both contributions with the integral normalization \(1/(2\pi)\) and substituting \(l=2j\) in (3) gives the constant \(-3^{1/4}/\sqrt\pi\) in (4).
For residue one, strict decrease of the weights makes each zero-sum triple negative.
For residue two, the bare partial sums starting at \(j=10\) cycle through \(t,-c,0\), so partial summation gives \(\sum_{j\ge10}j^{-3/2}\cos(4\pi j/3+\pi/4)\ge-c\,10^{-3/2}\).
Bounding each \(1/\sqrt j\) between successive multiples of \(10^{-4}\) in the first nine terms and the tail bound gives the two bounds \(0.68\) and \(0.224\) in the claim.
They yield the strictly positive lower bound \(0.25(0.68)-0.71(0.224)=0.01096\).
Odd \(k\) gives residue two and hence approach from below, while even \(k\) gives approach from above.
The limit is two, leaving the corresponding question near one open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Concentration theorem](../../claims/Yin_C_G0147_v179.md#concentration) | All quantifiers in (1) and (2), simultaneous vanishing, fixed variation budgets, preserved degrees, and the counterexample inside the open Mahler interval. |
| [Finding](#finding) | [Reciprocal unit family](../../claims/Yin_C_G0147_v179.md#family) | Eisenstein after translation, uniqueness of the extremal conjugate, degree of every positive power and the annular bound. |
| [Finding](#finding) | [Sparse windows and spikes](../../claims/Yin_C_G0147_v179.md#windows) | Uniform representation counts for the full range of multipliers, entry sizes, unique diagonal representations and divergent first absolute moment. |
| [Finding](#finding) | [Mahler asymptotics](../../claims/Yin_C_G0147_v179.md#measure) | Factorization, Abel limit, parity, uniform oscillatory bound, fixed-frequency stationary-phase normalization, both residue signs and parity of the approach. |
| [Finding](#finding) | [Finite moment obstruction](../../claims/Yin_C_G0147_v175.md#traces) | Quantifiers in the positive-index obstruction for real signed measures on degree-linear windows. |
| [Finding](#finding) | [Power-trace germs](../../claims/Yin_C_G0147_v175.md#powers) | Nontorsion pole condition and reduced degree bounds \(d\) and \(2d\) for the trace and its arithmetic differences. |
| [Finding](#finding) | [Small Mahler interval](../../claims/Yin_C_G0147_v175.md#mahler) | Applicability to original unscaled traces for \(1<M(P)<2\) and scope of the separate conclusion for sequences tending to one. |
