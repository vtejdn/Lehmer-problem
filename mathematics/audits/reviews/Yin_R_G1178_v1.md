---
author: Yin
---

# One-sided concentration for reciprocal irreducible polynomials over the rationals

An agent outside the development of the rational construction independently reviewed all four sections on 2026-12-10 at 12:58 UTC.
The reviewer inspected the submitted argument, checked that it agrees in full with the registered G0921 version 1, and checked its cited operator inputs.
The reviewer had previously independently reviewed those mixed-prime tests and worked on tail bounds for integer polynomials.
The rational-model argument was supplied without development dialogue, an author explanation or an earlier finding on this model.

<a id="finding"></a>
## Both prescribed signs and all the stated finite tests occur on the same polynomials

The construction works for either sign and for arbitrarily prescribed levels tending to infinity.
It gives full-degree powers, the asserted one-sided and signed weak limits and the claimed common-denominator cost.
The small measures are those of the monic rational polynomials.
Passing to their primitive integer representatives adds exactly the logarithm of the denominator prime.

### The finite tests and the moving grid

For fixed \(b\), testing against a continuous function identifies \(T_b\) on densities with pushforward under multiplication by \(b\).
The Fejér measures converge to a point mass at zero, fixed by each multiplication.
The signed divisor sum therefore has limit \((\varphi(k)/k)\delta_0\) before applying rotation differences.
The rotations of that point indexed by distinct subsets are distinct, since each prime component can be recovered from the corresponding root of unity.
Thus the total variation of the limiting row measure equals \(\varphi(k)/k\ge1-s/s^2\ge3/4\), also for \(k=1\).
Lower semicontinuity yields the \(1/2\) estimate for all sufficiently large \(N\) for that row.
Every divisor, prime set and primitive rotation choice at a fixed index belongs to a finite family.
One may therefore choose \(N_j\) beyond all its thresholds while requiring \(j!\mid N_j\) and \(H_j/\sqrt{N_j}\to0\).

The factorial in \(m_j-1\) is divisible by every prime used at that index, hence by every squarefree product \(r\) used there.
Coprimality of \(m_j,b\) permutes the inverse branches in \(T_b\), and congruence to one modulo every rotation order commutes the dilation with that rotation.
Haar invariance preserves all row norms.
The kernel puts all but \(O(N_j^{-1/2})\) of its mass on the stated set \(E_j\), by integrating \(O(1/(N_jt^2))\) beyond \(N_j^{-1/2}\) in one undilated period.
The set itself has measure \(O(N_j^{-1/2})\).
Despite this concentration its dilated density converges weakly to one, since its mean is one and all nonconstant Fourier modes are at least \(m_j\) in absolute index.

### Circle factors, the real pair and rational approximation

Evenness and zero mean make the real part of the defining analytic polynomial on the boundary exactly \(v\).
The exponential has a strictly positive minimum modulus on the closed disk, so uniform Taylor approximation preserves nonvanishing and gives the chosen log error with constant term one.
For this fixed \(O\), the boundary derivative of \(\arg(y^D O^*/O)\) is \(D\) plus a finite sum of positive bounded Poisson kernels.
Increasing \(D\) in the required parity gives the two derivative bounds.
The covering winds \(D+\deg O\) times, with positive derivative, so the equation \(Z=-1\) gives that many distinct simple circle roots of the reciprocal monic \(S\).
The total preimage density is at most \((D+\deg O)/D\le2\), the last inequality also following by integration of the derivative bound.
It controls uniformly the absolute tails of \(\log|1+e^{i\beta}|\) by twice those of a single integrable circle logarithm, and bounds the norms by \(4\log2\).
Substitution \(z^m\) preserves these distributions and preserves simplicity of the roots.

The modified root pair of \(V\) increases its measure by precisely \(\eta/m\) and gives the unique positive largest-modulus root.
For \(x=\eta/m\), the absolute boundary ratio is \((\cosh(2x)-\cos t)/(\cosh x-\cos t)\), between one and \(4\cosh^2(x/2)\).
Its nonnegative logarithm has mean \(x\), hence its centered \(L^1\) cost is at most \(2x\).
The negative part of \(\log|V_0|\) is bounded by that of \(2\log|1-e^{imt}|\), whose distribution is fixed.
Together with the uniform upper bound this gives uniform integrability.

In even degree \(2l\), the cyclic multiplicative group of \(\mathbb F_{2^{2l}}\) contains an element of exact order \(2^l+1\).
Its Frobenius orbit has length \(2l\), since no proper divisor of \(2l\) exceeds \(l\) and \(2^e-1<2^l+1\) for \(e\le l\).
Frobenius to the \(l\)-th power sends it to its inverse, giving a monic irreducible reciprocal reduction.
For any sufficiently large odd prime denominator, the numerators of the independent coefficients can take the prescribed parities with error \(O(1/q_j)\) per coefficient.
At one free coefficient the numerator can also avoid multiples of \(q_j\) with the same order of error.
Symmetric reflection preserves monicity and the constant term.
Monic reduction over \(\mathbb Z_{(2)}\) gives irreducibility over \(\mathbb Q\), and primitiveness of \(q_jP_j\) follows since its leading coefficient is \(q_j\) and at least one coefficient is coprime to \(q_j\).

These rational choices approximate arbitrarily closely at each fixed degree.
Disjoint neighborhoods of the simple circle roots contain one perturbed root each, and reciprocal conjugation forces that root to stay on the circle.
The off-circle roots remain separated from the circle and the positive largest root remains unique and simple.
Its image under each power has a singleton fiber by modulus, and transitivity makes all fibers have the same size.
Continuity of the measure gives the asserted interval, while \(m_j\to\infty\) ensures unbounded degree.
For the required log approximation, each moving linear factor has continuous constant Fourier coefficient and nonconstant coefficients converging termwise with common square-summable majorant \(1/(2|n|)\).
This proves continuity in \(L^2\) and hence \(L^1\) at each fixed polynomial, including circle roots.

### Tail mass, sign and transfer

The phase and \(V_0\) terms have combined \(L^1\) cost at most \(4\log2+2\log(2+2\cosh1)<10\), leaving room for all the vanishing errors.
These terms are uniformly integrable, as are the errors tending to zero in \(L^1\).
The uniform individual row bound \(e\) now gives the strict margin \(100/2-10e>1/8\) for the perturbed polynomials.
Their actual \(\log(1/m(P_j))=j+O(1)\) puts the optimized row size within the tested range for large \(j\).

Up to \(o(1)\) in \(L^1\), the centered log is a mean-zero function of \(m_jt\) with bounded first moment.
Testing finite Fourier sums gives its weak limit zero.
Positive and negative parts inherit the same high-frequency restriction up to \(o(1)\), with bounded equal means after centering, which gives their common constant subsequential limit.
For the one-sided tail, write \(\sigma f_j=u_j+b_j\) as in the claim.
Its superlevel set \(D_j\) has measure tending to zero, hence the integral of \(|b_j|\) there tends to zero.
On \(E_j\setminus D_j\), \(u_j\le H_j+|b_j|\), so its lost mass is at most \(O(H_j/\sqrt{N_j})+o(1)\), in addition to the vanishing mass off \(E_j\).
The tail density thus differs from \(u_j\) by \(o(1)\) in \(L^1\), yielding precisely \(100\,d\nu\) in the weak limit.
The opposite part is dominated by \(|b_j|\).
For the negative-escape sign the unperturbed polynomial has uniformly bounded modulus, and the absolute polynomial approximation preserves this upper bound.
For the other sign each surviving simple circle root makes the negative logarithm essentially unbounded locally.

For fixed \(a\), eventually \(a\mid N_j\) and \((a,m_j)=1\).
The normalized transfer sends the dilated kernel to \(K_{N_j/a}(m_jt)\) by its triangular Fourier coefficients.
It preserves uniform integrability of the errors by bounded truncation and its \(L^1,L^\infty\) contractions.
The finite dilation still leaves the signed weak limit zero, and \(H_j/\sqrt{N_j/a}\to0\) gives the same one-sided mass calculation.
Factoring over all \(a\)-th preimages multiplies the normalized log by \(a\) for the full power, producing mass \(100a\) at level \(aH_j\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Rational models and normalization](../../claims/Yin_C_G0921_v1.md#models) | Both signs, all indices and row choices, denominator cost, power degree, norm and limit claims. |
| [Finding](#finding) | [Moving Fejér grid](../../claims/Yin_C_G0921_v1.md#fejer) | Distinct limiting atoms, all divisors and primitive rotations, simultaneous cutoff and weak equidistribution. |
| [Finding](#finding) | [Polynomial realization](../../claims/Yin_C_G0921_v1.md#realization) | Circle covering, real radial pair, coefficient approximation with irreducible residue, survival of the roots and \(L^1\) log continuity. |
| [Finding](#finding) | [Tail limits](../../claims/Yin_C_G0921_v1.md#defects) | Uniform errors and test margin, superlevel mass and signs, signed weak limit, positive and negative parts, and each fixed power. |
| [Finding](#finding) | [Mixed-prime rows](../../claims/Yin_C_G0909_v4.md#mixed) | Definition of the operators whose lower estimates are reproduced on the rational construction. |
| [Finding](#finding) | [Individual row norm](../../claims/Yin_C_G0909_v4.md#operators) | \(L^1\) cost of the errors uniformly over the finite family. |
| [Finding](#finding) | [Optimized row size](../../claims/Yin_C_G0909_v4.md#truncation) | Actual measure parameter and the resulting range covered by the model. |
