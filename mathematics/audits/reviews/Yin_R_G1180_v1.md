---
author: Yin
---

# Review of the nearest integral correction under integer dilation

At 2026-12-10T13:04 UTC an agent outside proof development independently examined the dilation and Lehmer substitution sections prepared for \(G0912\), physical version 8.
The reviewer received these two sections without proof-development discussions or prior conclusions about their arguments.
For the numerical input the reviewer used the independently reviewed degree-ten certificate in physical version 7 at its stated scope.
The revision notice identified the short divisor bound and Fourier truncation as the method of its added general attainment section.
The reviewer checked that section at 2026-12-10T13:05 UTC, including the local uniformity and the strict cutoff.
A second reviewer who had independently examined physical version 7, had no part in the new proof and received neither the method notice nor the author's explanations independently checked the added section and its fixed divisor-inversion input at 2026-12-10T13:06 UTC.
At 2026-12-10T13:10 UTC the first reviewer compared the three-section reviewed input with the registered physical version 8 and confirmed byte-for-byte identity.

<a id="finding"></a>
## Prime descent and all substitutions of Lehmer's polynomial

For every real \(L^2\) function \(f\), every positive integer \(m\) and every permitted correction, (1) and (2) have the stated norm and squared-norm normalizations.
The characterization of the minimizers and the substitution result hold for signed logarithms, permitting redundant cyclotomic quotients representing the same function.

For \(G=\sum b_nL_n\), its complex Fourier coefficient at the first occupied positive index \(j\) equals \(-b_j/2\).
Indeed only divisors of \(j\) contribute there, and every smaller coefficient in the binomial expansion vanishes.
This proves uniqueness by subtraction and gives \(\|G\|_2^2\ge 2|b_j/2|^2\ge1/2\) by Parseval and reality.
For prime \(p\) the split into the indices divisible and indivisible by \(p\) is therefore unambiguous.

For a frequency \(n\) prime to \(p\), multiplying \(1-\exp(in(t+2\pi j)/p)\) over the \(p\) preimages gives \(1-\exp(int)\).
The logarithms are integrable at their isolated singularities, so the transfer average sends \(L_n\) to \(L_n/p\) almost everywhere.
This average is the adjoint of dilation, as follows by changing variables on each arc of length \(2\pi/p\).
It follows for arbitrary real \(u\in L^2\) that the inner product of \(u(p\,\cdot)\) with \(g_0\) is \(p^{-1}\langle u,g_0\rangle\).
No evenness or zero-mean condition on \(u\) is needed.

Expanding the square therefore gives \(\|u\|_2^2+2p^{-1}\langle u,g_0\rangle+\|g_0\|_2^2\), exactly the right side of (3).
With \(u=f+g_1\), both \(u\) and \(u+g_0\) use admissible integral corrections of \(f\).
The convex combination of their squared norms is at least \(\rho(f)^2\).
If \(g_0\ne0\), the extra term is at least \((1-1/p)/2\ge1/4\).
The opposite inequality for the infimum follows from dilating an approximating sequence in \(\mathcal L\) and the Haar isometry.
Factoring \(m\) into primes proves (1), including repeated prime factors and the identity substitution \(m=1\).
For (2), at each step with only divisible occupied indices one divides them all by the current prime and preserves the objective exactly.
If some original index was indivisible by \(m\), a first step with \(g_0\ne0\) must occur.
At that step the prime lower bound applies, and the infimum for the remaining dilation equals \(\rho(f)\) by (1).
Thus every minimizer descends through all steps, and dilating any minimizer of the base function gives a minimizer at \(m\).

For the specified degree-ten \(P\), the centered log of \(P(X^m)\) is \(f(m\,\cdot)\) because circle dilation preserves mean.
The input at \(m=1\) gives the unique binomial vector \(b_1=1,\ b_2=-1\), squared norm strictly between \(1.409\) and \(1.412\), and squared norm greater than \(71/50\) for every other vector.
Consequently the unique correction at \(m\) is \(L_m-L_{2m}=-\log|1+e^{imt}|\), namely division by \(1+X^m\).
Every other correction supported on multiples of \(m\) has the base-case strict exclusion after descent.
A correction with an off-multiple exponent has squared norm at least the base minimum plus \(1/4\), hence strictly greater than \(1.409+1/4>1.42\).
This argument carries the full-conductor certificate across all positive integer substitutions at fixed positive measure.
The present review checked the certificate's statement, normalization and application here.
The separate examination of the finite search and executable reproduction is recorded in the [independent review of physical version 7](Yin_R_G1179_v1.md#finding).

<a id="attainment-finding"></a>
## Attainment on closed balls of the indicated radii

Fix a center \(f_0\) and a radius \(r<1/(2\sqrt2)\).
At any \(f\) in the closed ball, competitiveness with zero implies \(\|g\|_2\le2(\|f_0\|_2+r)\).
For \(a_n=-2\widehat g(n)\), the relation \(\|a\|_{\ell^2}=\sqrt2\|g\|_2\) gives a uniform divisor-inversion bound.
One may take the upper bound for \(\|a\|_{\ell^2}\) to be \(\max(1,2\sqrt2(\|f_0\|_2+r))\), also covering a ball of radius zero centered at zero.
The argument in physical version 7 uses only this norm to bound the number and magnitudes of nonzero integer exponents of \(g\).
Its additional coefficient decay specific to polynomial inputs is used there for the index cutoffs, which in the present argument follow instead from the \(L^2\) Fourier tail of each fixed prefix.

For a prefix \(g_*\), choose its cutoff so that the norm of the projection of \(f_0+g_*\) onto \(|j|\ge N\) is strictly less than \(1/(2\sqrt2)-r\).
The projection has norm at most one as an operator, so the corresponding norm for \(f+g_*\) is strictly less than \(1/(2\sqrt2)\), uniformly on the closed ball.
Every nonzero suffix \(h\) whose first occupied index is at least \(N\) has all its frequencies in that tail and norm at least \(1/\sqrt2\).
The excess squared cost from adding \(h\) is at least \(\|h\|_2(\|h\|_2-2\|\operatorname{proj}_{|j|\ge N}(f+g_*)\|_2)>0\).
If the next occupied index is smaller than \(N\), it has finitely many choices, each with finitely many possible nonzero integer exponents.
Induction up to the uniform support bound gives finitely many allowable prefixes, including zero.
Every competitive correction outside this tree has a first violating gap, at which its retained prefix belongs to the tree and has strictly smaller cost.
Taking the minimum on the finite tree therefore attains the unrestricted infimum at each \(f\) and includes all its minimizers.
The same list works for the entire closed ball; no effective bounds on cutoff computation for unspecified \(L^2\) data are claimed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |
| [Attainment finding](#attainment-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Integer dilation](../../claims/Yin_C_G0912_v8.md#dilation) | Unique integral expansions, prime transfer identity, convex decomposition, uniform squared penalty and descent for every positive integer. |
| [Finding](#finding) | [Lehmer substitutions](../../claims/Yin_C_G0912_v8.md#lehmer-family) | Exact minimizing log, strict thresholds and signed quotient interpretation for every substitution. |
| [Finding](#finding) | [Degree-ten input](../../claims/Yin_C_G0912_v7.md#lehmer) | Previously independently reviewed unique correction, strict squared interval and exclusion of every other correction at \(m=1\). |
| [Finding](#finding) | [Exact certificate](../../computations/programs/Yin_J_G0198/readme.md#certificate) | Checked objective and conductor scope of the input used for the substitution consequence. |
| [Attainment finding](#attainment-finding) | [Local finite attainment](../../claims/Yin_C_G0912_v8.md#attainment) | Independent second review of all real inputs, uniform closed ball, strict suffix improvement, existence and coverage of all minimizers. |
| [Attainment finding](#attainment-finding) | [Möbius support bound](../../claims/Yin_C_G0912_v7.md#finite) | Norm-only portion of the short inversion estimate transferred to arbitrary lattice elements. |
