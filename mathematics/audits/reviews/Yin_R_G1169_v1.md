---
author: Yin
---

# The depth-restricted closure and the squared variance on integral power orbits

On 2026-12-10 at 12:09 UTC an agent outside the proof development, initial defect identification and repair independently checked the closure and drift sections of G0912 version 5.
The reviewer compared the fixed versions 4 and 5 and checked the full-list transfer, integral congruence and coefficient bound used in the corrected implication.
The reviewer had previously independently reviewed the coefficient bound in G0917 version 5.
The stated scope and fixed documents supplied the review inputs, without development dialogue, an author explanation or the earlier reviewer's finding.

<a id="finding"></a>
## The corrected hypotheses imply the squared exponential variance bound

Equation (3) gives the exact squared distance for every indicated depth, including zero.
Equation (4) applies to monic real polynomials.
For full powers of monic integer inputs the lower bound on that distance grows quadratically in \(J=1+v_p(a)\) at bounded positive output measure, and for integer inputs with \(|P(0)|=1\) it grows at least proportionally to \(p^{2J}\).

### Closure by genuine products and the projection

Divisors of an allowed order are allowed.
Cyclotomic factorization and its Möbius inverse therefore identify the two finite real spans used in the closure proof.
The coefficients of \(L_n\) satisfy the stated tail recurrence, which is closed under \(L^2\) convergence.
In (2) the coefficient at \(dm\) tends to \(m^{-1}\sum_{a\mid m,\,p\nmid a}\mu_{\rm M}(a)\), equal to \(m^{-1}\) for a power of \(p\) and zero otherwise.
The square-summable majorant \(\tau(m)/m\) justifies convergence in \(L^2\).
The differences \(B_d-p^{-1}B_{pd}\) recover each harmonic below depth \(e\), while \(B_{p^er}\) spans the single geometric tail for each \(p\nmid r\).
Those supports partition the positive frequencies, so their finite sums approximate every vector in \(V_e\).
Unrestricted depths recover every cosine.

To realize the real span by actual products, rational approximation gives a signed log \(k_0^{-1}\log|P/Q|\).
For nontrivial \(Q\), each \((X^{Dl_i}-1)^M\) cancels one copy of \(Q\) without increasing the allowed \(p\)-depth.
Parseval gives \(\langle L_{Dl_i},L_{Dl_j}\rangle=(\pi^2/12)/(l_i l_j)\) for distinct primes and \(\pi^2/12\) on the diagonal.
With \(l_i\ge s\), the squared norm of the average is at most \((\pi^2/12)(s^{-1}+s^{-2})\).
Dividing the log of the resulting genuine product by \(s k_0\) then gives the required approximation, including when \(e=0\).

By Parseval, on the tail of a positive-frequency tower one minimizes \(\sum_{j\ge e}p^{-2j}|u_{r,j}-c|^2\).
The weights are summable and the values weighted-square-summable, so the weighted mean exists.
Taking each mean gives an orthogonal projection of norm at most \(\|f\|_2\), and coefficients below the tail can be cancelled individually.
The negative frequencies supply the factor two in (3).
For example, with \(e=0\), \(p\nmid r\) and \(f(t)=\cos(rt)\), only \(u_{r,0}=1/2\) is nonzero and \(\bar u_r=(1-p^{-2})/2\).
Substitution gives \(\mathcal E_0(f)=1/(2p^2)\), also obtained by projecting directly onto \(B_r\).
For a polynomial root \(z\), the inside-disk expansion of the centered log gives coefficient \(-\bar z^n/(2n)\), and the outside-disk expansion gives \(-z^{-n}/(2n)\).
The unit-circle case follows by \(L^2\) convergence, so the reflected-root formula includes boundary zeros.

### Fixed-prime upper test and uniform lower bounds

For every allowed correction at \(e=0\), powering permutes the roots of each cyclotomic factor, giving \((CF^k)_{[p]}=CG^k\) on full lists.
The logarithm of the latter polynomial is the sum of the logarithms at the \(p\) preimages, whose positive part integrates to at most \(pA(CF^k)\).
The common multiplier contributes zero to the integral of the logarithmic maximum.
Applying \(2\int x_+=\int x+\int|x|\le\mu+\|x\|_2\) to \(x=k^{-1}\log|CF^k|\) proves (4) after taking the infimum.
Consequently an upper bound for the single variance (3) at \(e=0\), uniform over a family for fixed \(p\) and bounded positive \(\mu\), does bound \(H\) uniformly.

For \(P\in\mathbb Z[X]\) monic of positive measure, the full power polynomials differ by a nonzero multiple of \(p^J\) in \(\mathbb Z[X]\).
The quotient has nonnegative logarithmic measure, giving \(H\ge J\log p-\log 2\).
The restriction to integral \(P\) in version 5 is substantive.
For instance, take the real monic quadratic with roots \(2^{1/a}\) and \(2^{-1/a}\), with \(a=p^j\).
Its constant coefficient is one, its measure is positive, and its two full power lists at \(a\) and \(pa\) are fixed as \(j\) varies, so \(H\) stays fixed.

For the stronger bound take an integral input with \(|P(0)|=1\), fix \(p\) and \(v>0\), and suppose \(0<\mu=a\,m(P)\le v\).
Reversal preserves the integral of the logarithmic maximum and gives two polynomials with constant coefficient one even when powered roots coalesce.
The first unequal coefficient is nonzero and divisible by \(p^J\).
The boundary inequality in G0917 thus gives \(4H\ge e^{-(p+1)\mu}p^J-1+2(p+1)\mu\).
With \(b=e^{-(p+1)v}\) this yields \(H\ge b p^J/8\) whenever \(b p^J\ge2\).
Putting \(x=2H/(p+1)\), (4) gives \(\mathcal E_0(f)\ge x(x-2\mu)\ge x^2/2\) whenever \(x\ge4v\).
For all sufficiently large \(J\), depending only on \(p,v\), the bound is therefore \(\mathcal E_0(f)\ge b^2p^{2J}/(32(p+1)^2)\).
The same inversion applied to the integral difference bound gives a constant times \(J^2\) for every monic integral input under the same output measure bound.
Both conclusions are uniform over eligible \(P,a\) and require no supply of such powers at arbitrarily large \(J\).
The separate common-correction and unnormalized separation sections are outside this recheck.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Restricted and unrestricted closure](../../claims/Yin_C_G0912_v5.md#closure) | Fourier generators, restricted genuine products, denominator clearing and depth zero. |
| [Finding](#finding) | [Squared drift and corrected implications](../../claims/Yin_C_G0912_v5.md#drift) | Projection, reflected sums, upper test, integral hypotheses and uniform quadratic and exponential lower bounds. |
| [Finding](#finding) | [Earlier drift formulation](../../claims/Yin_C_G0912_v4.md#drift) | Comparison of the input quantifier against the fixed version 5 correction. |
| [Finding](#finding) | [Integral difference and transfer](../../claims/Yin_C_G0911_v7.md#difference) | Arithmetic lower bound and positive-part transfer on full real power lists. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Integral divisibility at level \(1+v_p(a)\). |
| [Finding](#finding) | [Boundary coefficient estimate](../../claims/Yin_C_G0917_v5.md#coefficient) | First unequal coefficient and its upper bound \(e^M(1+4H-2M)\). |
| [Finding](#finding) | [Full unit power lists](../../claims/Yin_C_G0917_v5.md#powers) | Reversal, multiplicity, measure and the lower bound linear in \(p^J\). |
| [Finding](#finding) | [Energy of one correction](../../claims/Yin_C_G0911_v8.md#layer-energy) | Scope of the earlier single-correction comparison in the drift section. |
