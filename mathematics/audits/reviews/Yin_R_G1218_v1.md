---
author: Yin
---

# Review of prime-adic trace roots for quartic signed encoding

On 2026-12-10T15:45 UTC a reviewer outside the development of G0922 physical version 7 independently inspected all four sections of the registered text and the specific interfaces below.
The reviewer had examined the earlier variable-prime quartic jets and the growing-degree fixed-prime construction.
No development notes, author explanations or previous reviews of this proof were consulted.

<a id="finding"></a>
## The exact prime-adic criterion and both zero-threshold bounds hold

The centered monic trace \(S\) has degree \(g\ge2\) and is irreducible, since any monic integral factorization lifts by centering to a factorization of \(L\).
Its roots are simple, irrational and disjoint from all torsion traces.
The pair \(a,q\) is jointly primitive because \(p\nmid u\).
The fixed denominator interface therefore gives the unrestricted affine integral \(-\log q\), while the deficit of each nonzero test equals the measure of its integral cleared numerator.
Modulo \(q\), division by the unit multiple of the monic linear polynomial \(T-r_e\) works even over this nonfield.
For a monic numerator of degree \(D\) it fixes the quotient modulo \(q\) with degree \(D-1\) and unit leading coefficient, so a lift of that degree exists and every lift has degree at least \(D-1\).
The leading term of \(aV\) then lies above degree \(D\), giving minimum angular charge \(D+3\).
This covers \(V\ne0\) and excludes monic degree zero.

Unbounded precision along any residues supplies a convergent prime-adic subsequence and a root by continuity.
For a solution modulo \(p^{2b_0+1}\), the resultant Bézout identity implies \(v_p S'(t)\le b_0\).
The Newton correction is integral and of valuation strictly larger than that of the derivative, so each iteration preserves that derivative valuation and at least doubles the positive excess over twice its valuation.
This argument includes \(p=2\) and singular roots of the first reduction.
Conversely a local root supplies all finite reductions.

For \(h=v_p(\sigma-4)<\infty\), the first linear constraint specifies a unit class modulo \(p^{e-h}\).
The other constraint is modulo the coprime auxiliary prime, giving spacing at most \(3q\), exactly the length of the closed interval for \(u\).
The prescribed \(v\) gives \(r_e=\sigma\bmod q\), \(a(4)=-c\) and positive \(a(0)\) for all sufficiently large \(e\).
The derivative at four lies between \(q/2\) and \(7q/2\), hence \(c=\delta(8q+u+q\delta)\) gives \(\delta\asymp q^{-1}\) for fixed \(p,\sigma\).
The unique exterior logarithm is therefore of order \(q^{-1/2}\); the integer value at four in any such input gives the stated universal lower scale.
The leading coefficient \(q\) and the next coefficient prime to \(p\) prove primitivity and the exact denominator.
The translated quartic is Eisenstein since reduction is \(q(z-1)^4\) and \(-c\) has auxiliary valuation exactly one, including the choice \(\ell=3\) at \(p=2\).
The sole root of largest modulus has a singleton power fiber, which transitivity transports to every conjugate.

For a zero-measure numerator its centered integral polynomial has nonzero endpoints and leading coefficient of modulus one, by Jensen and Kronecker.
At a local root \(\sigma\), all other \(p\)-adic factors of \(\operatorname{Res}(S,K)\) are integral, so its valuation is at least \(e\).
The resultant is nonzero since the two trace polynomials have disjoint roots.
Centering pairs the roots above each trace and introduces only the unit product of roots of \(L\), yielding the exact square in the lifted resultant.
Its upper logarithm is at most \(2D(d\log2+m(L))\), so its divisibility by \(q^2\) gives the claimed degree lower bound.
For the upper bound the endpoint lifts \(T,T-4\) have zero trace measure.
At a different residue the distinct inverse pair has order dividing \(p-1\) or \(p+1\) by Frobenius, and its cyclotomic trace has degree \(\varphi(N)/2\le c_p\).
This includes the nonendpoint residue of order three at \(p=2\).
Raising the chosen trace to power \(e\) supplies the required valuation.

In the absence of a prime-adic root the finite upper bound \(2b_0\) for \(v_p S(t)\) applies at the integer trace of each signed dilation, without a separability requirement on that dilation.
The reciprocal even-degree residual cyclotomic product centers to a monic trace up to sign.
Multiplying it by \(J^b\) gives valuation at least \(e\) at cost at most \(c_pb\), including \(e\le b\).
This proves the claimed uniform obstruction as \(h_e\to\infty\), with no restriction on the dilation or the cyclotomic conductors.
For the displayed Lehmer seed I obtained \(S(0)=S(1)=-1,\ S(2)=3,\ S'(2)=4\), verifying the contrasting local answers and the charge eight at three.
The savings criterion concerns the prescribed one-seed factorizations and does not give an unrestricted infimum for these quartics.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Finite local criterion](../../claims/Yin_C_G0922_v7.md#criterion) | Exact charge, compactness, discriminant detection and singular Hensel lifts. |
| [Finding](#finding) | [Quartic realization](../../claims/Yin_C_G0922_v7.md#quartic) | CRT, sharp real scale, both auxiliary primes, full power degree and affine degrees. |
| [Finding](#finding) | [Zero threshold](../../claims/Yin_C_G0922_v7.md#cutoff) | Both degree bounds, resultant squaring, local torsion factors and endpoint residues. |
| [Finding](#finding) | [One-seed obstruction](../../claims/Yin_C_G0922_v7.md#obstruction) | Dilation signs, arbitrary cyclotomic products, relative threshold and numerical seed. |
| [Finding](#finding) | [Integral trace representation](../../claims/Yin_C_G0916_v10.md#primes) | Centering reciprocal polynomials and the variable \(2+z+z^{-1}\). |
| [Finding](#finding) | [Reduced denominator cost](../../claims/Yin_C_G0922_v2.md#cost) | Exact affine minimum and primitive scalar denominator. |
| [Finding](#finding) | [Growing-degree fixed-prime family](../../claims/Yin_C_G0916_v11.md#fixed-prime) | Distinction between the seed-conditioned quartic and the earlier arbitrary-seed input. |
| [Finding](#finding) | [Cyclotomic trace](../../claims/Yin_C_G0922_v5.md#midpoint) | Degree and vanishing at the primitive residue, excluding the endpoint orders. |
| [Finding](#finding) | [Lehmer trace](../../claims/Yin_C_G0922_v4.md#example) | Degree-ten seed and its explicit degree-five trace. |
