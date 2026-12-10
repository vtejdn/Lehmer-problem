---
author: Yin
---

# Negative directions and distinct negative residues in a type IV prefix comparison

On 2026-12-10T14:46 UTC a reviewer outside the development of G0914 physical version 12 independently examined all four sections of the registered mathematical text and the cited interfaces.
The reviewer knew earlier type IV results but received no substantive development discussion for the present signed-moment estimates or either cyclotomic construction.

<a id="finding"></a>
## The comparison requires negative directions after reduction, with distinct residues in the simple-pole construction

The earlier type IV representation gives a single negative mass \(-\gamma\) at \(\lambda=2+\tau+\tau^{-1}\), nonnegative compact masses and absolute bounds \(\gamma\gg1,\ \sum w_\eta\ll\gamma\) at sufficiently small \(\mu=\log\tau\).
The higher-order comparison poles are accounted for by normalized Taylor derivatives in the partial-fraction functional.
At a pole of order \(m\) the block in jet coordinates has fixed nonzero antidiagonal and zeros past it, so homotopy of the lower antidiagonals cannot change inertia.
The reversal matrix has \(\lfloor m/2\rfloor\) negative directions, with one additional negative direction for a negative leading coefficient at odd \(m\).
Hermite interpolation is surjective onto the direct sum of these independent jets.
The prescribed vanishing of \(v\) makes all contributions to \(L_0(v^2)\) zero except possibly a positive leading coefficient times the square of a real Taylor coefficient.
These arguments use pole orders only after actual cancellation.

Substitution of \(y=2+z+z^{-1}\) gives \(z(1-z^2)/(1-(x-2)z+z^2)\) in the moment generating identity.
The coefficient of \(z\) tests the constant and that of \(z^{j+1}\) tests \(D_j(x)\).
The multiplier \((1-z^2)(1-z)\) has coefficient length four, so the first \(N\) coefficients of \(U-U_0\) control these moment discrepancies through \(j=N-2\), including the bound \(4E_N\) for the constant.
The positive Fourier coefficient of a symmetric Laurent polynomial is exactly the corresponding \(D_j\) coefficient, whence its full Laurent length bounds the total basis coefficient length.
With \(s=\max(1,\kappa)\) and \(n=\lfloor(N-2)/(2s)\rfloor\), the squared test has degree at most \(N-2\).
When \(\kappa>0\), its unsquared factors vanish at each prescribed node to the requested multiplicity or higher.
Every factor has Laurent length at most two and has magnitude at least \(\cosh(n\mu)-1\) at the exterior moment point.
For \(\kappa=0\) all poles are simple with positive residues or absent, and the single Chebyshev factor suffices.
After division by \(\gamma\), the error term is bounded by an absolute multiple of \(4^s E_N\).
Using \(\cosh x-1\ge e^x/4\) for \(x\ge2\) gives coefficient one on \(\log(1+E_N)\) in (1), and the floor loses at most \(2s+1\) indices.
The cases \(n=0,\ N=1\) and \(n\mu<2\) are covered by the absolute term.
For simple poles \(\sum|a_{\xi,1}|=2B_-+L_0(1)\); the constant discrepancy bounds this by \(2B_-+\sum w_\eta+4E_N\).
Using \(T_{N-2}=D_{N-2}/2\) with the specified affine argument gives another \(2E_N\) for \(N\ge3\) and proves (2), with \(N\le2\) bounded directly.

The original-degree completion supplies \(A\) of the same degree as the Salem minimum \(R\) and with the required Taylor coefficients because both are reciprocal with constant one.
In the first construction \(C_F\) has the anti-reciprocity sign of the complete output.
Substitution gives the exact polynomial identity, the stated signs and two monic inputs of degree \(L+1\).
Every common factor divides the new entirely cyclotomic output, and \(P_0(1)=2P(1)\ne0\) excludes the sole monic cyclotomic polynomial with negative constant term.
Dividing out the common factor preserves signs, the quotients and the noncyclotomic factor.
At \(r_P\) the second input is nonzero.
The ratio \(U_0/U=R/A\) gives \(E_{k+1}=0\), inversion invariance places \(M_0\) in the rational trace variable, and its finite poles are compact.
The floor in \(k\) loses at most a bounded term in \((k+1)\mu\).
The lower bound \(\mu\gg(\log(2d))^{-3}\) therefore gives the stated logarithmic growth in \(d\).
The earlier coverage theorem applies to each available representation in the specified four-type classification.

For the simple-pole construction, \(\deg A+\deg C_F=L+1\).
Within any one order, the sum of \(p-1\) over its distinct odd prime factors is at most the product of these numbers, bounded by its totient.
Summing over occurrences bounds the entire set of excluded odd primes and leaves only \(O(\sqrt L)\) excluded primes above \(\sqrt L\).
The binomial estimate used in the text follows because each summand of \(v_p\binom{2n}{n}\) is zero or one at a power \(p^j\le2n\), so that \(p^{v_p}\le2n\).
Thus a sufficiently large absolute multiple of \(\sqrt L\log(2L)\) supplies the stated number of fresh primes even after deletion.
Their lower cutoff exceeds \(k=O(\log^4(2d))\) eventually, since \(d\le L+1\).
The available unordered pairs outnumber the occurrences to be replaced.
Freshness makes the original order and the two new primes recoverable, so the resulting orders are distinct and absent from \(C_F\).
In the constant-one reversal, adjoining each such prime inverts the series modulo \(z^{k+1}\), including for the first cyclotomic order one.
The double replacement therefore retains the required jet and changes each degree by the factor \((p-1)(q-1)\).
The lower prime cutoff makes the degree excess exceed \(k\), and the upper cutoff gives the claimed total degree and input-degree bounds.

The multiplier \((1+z^\Delta)R/A'\) has equal numerator and denominator degrees, is invariant under inversion and equals \(1+O(z^{k+1})\) at zero.
Its new poles lie away from the branch points and from the compact poles contributed by \(C_F\); conjugates of the Salem root on the circle are nontorsion and cannot coincide with the new roots of unity.
The factor \(R\) cancels the simple exterior trace pole of the genuine function.
Thus the reduced comparison has only simple compact poles, possibly with further cancellations.
For these poles its negative index is their actual number of negative residues, so (1) gives the lower bound after reduction.
Bound (2) at \(N=k+1\) gives the mass lower bound \(c e^{(k-1)\mu}-1\gg d\mu\) since \(\mu\) is bounded, \(1-e^{-\mu}\asymp\mu\), and \(d\mu\) grows without bound.
The constructions give rational comparisons with a cyclotomic denominator and impose no existence assertion for a near-one Salem sequence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Negative index](../../claims/Yin_C_G0914_v12.md#index) | Reduced pole orders, Hermite jets, inertia and the two quantitative assertions. |
| [Finding](#finding) | [Signed moment errors](../../claims/Yin_C_G0914_v12.md#moments) | Normalized Chebyshev basis, coefficient error, multiplicity test, simple-pole total variation and endpoint cases. |
| [Finding](#finding) | [Original-degree replacement](../../claims/Yin_C_G0914_v12.md#replacement) | Signs and degrees, common factors, compact support, exact coefficient prefix and its logarithmic consequence. |
| [Finding](#finding) | [Distinct simple poles](../../claims/Yin_C_G0914_v12.md#simple) | Prime budget, double substitution, degree increase, branch points, reduced pole count and total negative mass. |
| [Finding](#finding) | [Genuine signed moments](../../claims/Yin_C_G0914_v10.md#index-one) | Single exterior pole, compact positive part and absolute bounds on their masses. |
| [Finding](#finding) | [Complete output cofactor](../../claims/Yin_C_G0914_v4.md#core-moments) | Full output, simple Salem root and complete cyclotomic factors. |
| [Finding](#finding) | [Completion at the original degree](../../claims/Yin_C_G0345_v138.md#statement) | Reciprocal unit normalization, exact degree, two-ended coefficient agreement and depth. |
| [Finding](#finding) | [Input endpoint](../../claims/Yin_C_G0904_v189.md#poles) | Exclusion of a first-input root at one and preservation of the signs under cancellation. |
| [Finding](#finding) | [Degree-dependent measure bound](../../claims/Yin_C_G0345_v138.md#cost) | Uniform polylogarithmic depth estimate and growth of \(d\mu\). |
| [Finding](#finding) | [Four-type coverage](../../claims/Yin_C_G0901_v575.md#statement) | Near-one representations within the stated McKee–Smyth classes. |
