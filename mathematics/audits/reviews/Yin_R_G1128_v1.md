---
author: Yin
---

# Frobenius resultants for Salem completions with a varying Pisot seed

<a id="finding"></a>
## The uniform bound and the two-stage Salem family

On 2026-12-10T08:43 UTC an agent independent of the proof development reviewed the five mathematical sections of [the fixed claim](../../claims/Yin_C_G0911_v2.md#moving-pisot-seeds) for Yin.
I checked (M1)–(M7) and the final two-stage estimate under their stated hypotheses.
The conclusion requires the asserted full factorization at the chosen delay.

For a primitive root of order \(a\), the exponents \(2,1+a/2,2+a/2\) are units in the three indicated cases, including the orders \(1\) and \(2\) in their respective cases.
Conjugating \(h(\zeta)=\zeta^n\) therefore gives all three equations with the indicated signs for either parity of \(n\).
The polynomial \(f\) is coprime to \(g=\epsilon f^*\), so its roots are precisely the finite poles of \(h\).
The pole at \(\tau\) excludes the middle identity because \(-\tau\) lies outside the disk and is not a root of \(f\).
For either squaring map each nonzero finite pole has two distinct nonzero preimages, and the preimage pairs for distinct poles are disjoint.
Thus equality of the pole sets in a squaring identity is impossible.
Clearing denominators costs at most \(4k,2k,4k\) degrees, which bound the total number of distinct torsion roots by \(10k\).
At a zero of multiplicity \(e\) of \(T\), differentiating \(X^nf/g=1+T/g\) gives vanishing order \(e-1\), which multiplication by the nonvanishing factor \(g^2/X^{n-1}\) preserves in \(W\).
The nonconstant function \(X^nf/g\) has nonzero derivative in characteristic zero, so \(\deg W\le 2k\) accounts for all excess multiplicities.
This proves (M2) also for repeated cyclotomic factors and \(k=1\).

In (M3) the discriminant of the original monic polynomial counts each unordered pair twice in the logarithmic sum over ordered pairs.
Summing the two normalization factors contributes \(2(a-1)m(R)\), and smoothing each ordered off-diagonal term costs \(\tfrac12\log(1/r)\).
The reflected roots may coincide, as they do for the real Salem pair, because the lower separation is taken on the original labels and the smoothed factors are nonzero.
The diagonal contributes at most \(aL(r)\).
These steps give the claimed extension of the [reflected discriminant comparison](../../claims/Yin_C_G0345_v108.md#phases) for any nonzero constant coefficient of the monic irreducible seed.

At \(s=r^{1/p}\) the identity \(r^\ell/\ell=p s^{p\ell}/(p\ell)\) gives the factor \(\sqrt p\) in the norm on the multiples of \(p\).
Both removed reflected powers are \(\sigma^{-p\ell}\), so their contribution is bounded by \(2\sqrt{p L(s)}\).
For every circle root \(u\) of \(P\), reflection in the factors of \(f(u^p)\) extracts precisely \(m(f)\).
The series for the smoothed logarithms has coefficient product \(S_{p\ell}^{\circ}\overline{\sum_j c_j^\ell}\), up to its real part and sign.
Cauchy–Schwarz with weights \(r^\ell/\ell\) gives (M5).
If \(z_i^p\) were a conjugate of \(z_i\), iterating the corresponding Galois automorphism would make \(z_i\) torsion, as in the [noncollision argument](../../claims/Yin_C_G0217_v2.md#argument).
The nonzero integer norm of \(C(z_i^p)\) permits the upper bound by the product for \(T\), retaining all \(d\) original labels.
At \(\sigma^p\) the expense is \(pD\log\sigma\), while at \(\sigma^{-p}\) the coefficient norm alone suffices.
Together with \(|T(u^p)|\le 2|f(u^p)|\) these checks give (M6).

Equation (2) of the [one-sided measure estimate](../../claims/Yin_C_G0345_v3.md#statement) counts exterior roots with multiplicity.
That count is one, the sign is \(-\epsilon\), and \(v=\log n\) is positive with \(4(8+v)\le n\).
Since \(m(T)=m(P)\), (M7) follows even when the degree of the seed varies, with \(m(f)\le B+O((1+\log n)/n)\).
At the two smoothing parameters the quadratic degree terms in (M3) are at most \(d(d-1)/(2pD)\) and \(k(k-1)/(2D)\).
The remaining logarithms are at most \(\log(2pD)\) and \(\log(2D)\), respectively.
Thus the mixed term per root is \(O_{p,B}(\sqrt{k/d}\log(2D))\), and \(k\ge1\) absorbs the bounded measure term in \(2\log\|T\|_1/d=O_B(k/d)\).
Equation (M2) contributes \(O_{p,B}(k/d)\) upon replacing \(pD\,m(P)/d\) by \(pm(P)\).
This proves (M1) with no seed-dependent constants and yields both stated asymptotic regimes, as well as the bound for finitely many fixed primes.

On the [two-stage progression](../../claims/Yin_C_G0345_v132.md#cofactor) the threshold and residue progression may depend on \(b\).
Its exact identity \(G_{b,N}=(X^2-1)P_{b,N}\) gives degree \(d+2\), while \(H_b\) has coefficient norm \(4\) and hence \(\|G_{b,N}\|_1\le 8\).
Multiplication over the original roots of \(P_{b,N}\) costs \(8^d M(P_{b,N})^{p(d+2)}\), and division by the absolute value of the nonzero integer norm of \(z_i^{2p}-1\) preserves this upper bound.
The resulting estimate holds for every exponent where that factorization is supplied.
The review establishes bounds on these completions only.
The boundedness hypothesis for the full class in the [positive-interval criterion](../../claims/Yin_C_G0911_v1.md#window) remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Moving-seed bound](../../claims/Yin_C_G0911_v2.md#moving-pisot-seeds) | Hypotheses and conclusion of (M1), its two asymptotic regimes and simultaneous fixed-prime scope. |
| [Finding](#finding) | [Cyclotomic cofactor](../../claims/Yin_C_G0911_v2.md#moving-seed-cofactor) | Conjugation tests, nonidentity, repeated factors and degree bound (M2). |
| [Finding](#finding) | [Reflected energies and resultant](../../claims/Yin_C_G0911_v2.md#moving-seed-energy) | Original labels, nonunit seed constant coefficient, discriminant, smoothing, subseries, mixed sum and resultant (M3)–(M6). |
| [Finding](#finding) | [Changing seed degree](../../claims/Yin_C_G0911_v2.md#moving-seed-cost) | Uniform control of the seed measure by (M7), coefficient and energy costs, and derivation of (M1). |
| [Finding](#finding) | [Golden-ratio family](../../claims/Yin_C_G0911_v2.md#moving-seed-existing-family) | Exact factor and normalized norm bound on the seed-dependent progressions. |
