---
author: Yin
---

# Review of the integral normalized trace-moment criterion

On 11 December 2026 at 00:36 UTC a reviewing agent outside the development of G0147 v83 examined the complete fixed argument on behalf of Yin.
The review used the text and the cited statements and proof interfaces.
No development discussion, author explanation or earlier finding about v83 was consulted.

<a id="finding"></a>
## The common multiple and the nonunit branches

For every positive trace mass \(j\), the normalized moment hypothesis and \(M(D_h)\le B\) give the stated bounds on the support of \(Eh\) and the coefficient length of \(ED_h\), with the same cyclotomic product \(E\).
The positive gap holds throughout the normalized class, and the eventual cyclotomic assertion holds when \(n\to\infty\) and \(j=o(n)\).

### Finite test and stripping the probability measure

The positive trace representation treats both signs of \(h(0)\).
When \(D_h\) has an exterior root it is positive and simple, its reciprocal is the only interior root, and its trace is at most \(H=B+B^{-1}\).
A possible endpoint residue in the entirely cyclotomic case is positive.
Consequently \(|m_1|\le H\) and \(0\le m_2-m_1^2\le H^2\) after probability normalization. [Trace measure and root count](../../claims/Yin_C_G0147_v78.md#positive)

If \(d=\deg B_1\), the coefficients of \(C/j\) are triangular integral combinations of \(m_0,\ldots,m_{d-1}\), since \(B_1\) is monic integral and \(\bar R(y)=\sum_{k\ge0}m_k y^{-k-1}\).
Conversely \(C/j\in\mathbb Z[y]\) makes all normalized moments integral by division at infinity.
This proves the finite test including \(d=1\).
If a pole \(p>2\) occurs, \(R(2)\) is finite because all circle preimages are then simple.
The function \(v-n-R(v+v^{-1})\) already has a zero above the preimage of \(p\).
If \(R(2)>1-n\), its negative value at one and its positive infinite limit below that preimage give a second zero.
Both zeros would yield poles of \(S(1/v)\) with nonzero numerator \(v-1/v\), contradicting the unique exterior conjugate of the seed.
The last interlacing zero is therefore at most two, independently of \(j\), and all other zeros lie between compact poles. [Interlacing and the unscaled seed equation](../../claims/Yin_C_G0147_v82.md#multiples)

The scaled numerator \(C/j\) is monic because the normalized mass is one.
Kronecker's theorem applies to its monic integral lift in the variable \(z+z^{-1}\), whose roots all have modulus one.
At its simple zeros \(u\), the residues of \(-1/\bar R\) are positive because \(\bar R'(u)<0\).
Expanding \(y-b-1/\bar R\) gives \(V/y+O(y^{-2})\), and the inversion uses only integral moments and \(m_0=1\).
Thus the stripped measure has precisely mass \(V\), including the zero-measure case. [Stripping and inversion](../../claims/Yin_C_G0147_v82.md#cycles)
For example, \(h=X^2-nX-n\) for \(n\ge1\) has its larger root in \((n,n+1)\) and its other root of modulus less than one.
By the rational root test the open interval \((n,n+1)\) rules out a rational exterior root, so the quadratic is irreducible.
The coefficients also show it is nonreciprocal.
Here \(D_h=X^3-1\) and direct substitution gives \(R(y)=(n+1)/(y+1)\).
The normalized moments are \((-1)^k\), checking the \(V=0\) endpoint at unbounded mass \(j=n+1\).

### The finite cyclic group and the simultaneous cancellation

On a common period \(N\), symmetry of the lift gives \(a_k=2\int e^{ik\theta}\,d\lambda\), also at an endpoint with a single atom.
These values are integers by the integral recurrence for \(2\cos(k\theta)\).
Character orthogonality with probability normalization on \(\mathbb Z/N\mathbb Z\) gives the nonnegative Fourier coefficients \(2\lambda(\{\omega\})\), whose sum is \(2V\).
Sanders's finite-group theorem applies with a bound depending only on \(2H^2\).
Each subgroup of this cyclic group is the image of \(d\mathbb Z\) for \(d\mid N\), and its cosets lift to full congruence classes, including \(d=N\).
Thus each signed coset contributes exactly one geometric series starting at its least nonnegative representative. [Sanders, Theorem 1.1 and its Fourier normalization](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm)

The Poisson identity yields \(L(z+z^{-1})=z(A-V)/(1-z^2)\) because \(a_0=2V\).
A summand of \(D_0A\) has length at most \(2^{s-1}\) and degree at most \(\sum_\ell d_\ell-1\).
This gives the stated bounds for \(P,D\) even with repeated cosets, and the separate convention at \(V=0\) yields \(P=0\).
Reconstruction first gives \(\bar R=A_R/B_R\), and then uses the original mass through \(R=jA_R/B_R\).
The degrees and length bounds for \(A_R,B_R\) follow from these formulas.
In particular the support estimate for \((1-nz)B_R-jzA_R\) depends on the supports of the three shifted summands, with no factor of \(n\) or \(j\).

Since \(B_R(0)=1\), every common zero of \(A_R=zD\) and \(B_R\) is a root of \(D\).
At a zero of \(B_R\) alone the numerator is \(jA_R\ne0\).
Elsewhere a common zero of \(A_h,B_h\) forces \(R=z-n\), giving \(1-z^2=0\) in the denominator.
All common zeros are therefore torsion.
The coprime denominator \(h^*\) has constant coefficient one, so its quotient \(E_0=B_h/h^*\) is integral by expansion at zero.
The constant \(E_0(0)=1\) and the torsion roots make it a cyclotomic product up to sign.
Reversal controls the support of \(Eh\), since each cyclotomic factor is reciprocal up to sign.
In the direct orientation \(zA_h+B_h=(1-z^2)B_R=E_0\sigma D_h\).
Both \(jzA_R\) and \(nzB_R\) cancel exactly, so the same product bounds \(\|ED_h\|_1\) by \(2\|B_R\|_1\).

### Gap deductions

At \(M(D_h)\le2\), the nonzero integral \(ED_h\) has at most \(K(2)\) terms because its coefficient length is bounded.
Multiplying by the cyclotomic product preserves its Mahler measure, hence the fixed-support theorem isolates one in the multiplicative normalization.
Taking the smaller of this isolation gap and one covers \(M(D_h)>2\) as well. [Dobrowolski–Smyth fixed-support gap](../literature/DS17/Yin_U001.md#ds17-u001)
Both external theorems were used at their recorded statement and applicability scopes, without a new audit of their proofs.

For \(M(D_h)=\tau>1\), the reciprocal bracket and the lower Schwarz–Pick bound give
\[
 \frac{\tau^2-1}{\delta\tau-1}=1-F(1/\tau)
 \ \le\ \frac{(\delta-n)(\tau+1)}{\delta\tau-n}.
\]
Both denominators are positive since \(\delta>n\).
Canceling \(\tau+1\) and rearranging yields \(\tau+\tau^{-1}-2\le(\delta-n)(1-1/\delta)\).
The derivative bound at zero gives the other inequality in (1) for \(n>1\). [Matching bracket value](../../claims/Yin_C_G0914_v13.md#trigger) and [derivative estimate](../../claims/Yin_C_G0147_v76.md#powers)
When \(j=1,n\ge2\), \(\tau+\tau^{-1}\le3\), giving \(\tau\le(3+\sqrt5)/2\) for the whole nonunit branch, with normalized integrality automatic.
When \(j=o(n)\) along integral normalized inputs with \(n\to\infty\), any subsequence of positive excess would satisfy \(\tau\to1\), contrary to the uniform gap.
Monicity, unit constant term and Kronecker then give complete cyclotomic factorization, including every \(j=1\) seed beyond an absolute norm threshold.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Interval and integral moments](../../claims/Yin_C_G0147_v83.md#interval) | Positive mass \(j\), finite numerator divisibility test, last interlacing zero, torsion traces and the stripped measure of nonnegative mass. |
| [Finding](#finding) | [Finite period](../../claims/Yin_C_G0147_v83.md#period) | Endpoint lifts, norm \(2V\), signed finite cosets, exact progressions and generating polynomial bounds including \(V=0\). |
| [Finding](#finding) | [Simultaneous clearing](../../claims/Yin_C_G0147_v83.md#clearing) | Restoration of mass, torsion cancellations, integral common cofactor, reversal and the output coefficient length. |
| [Finding](#finding) | [Positive gap and cyclotomic range](../../claims/Yin_C_G0147_v83.md#gap) | Fixed-support gap, both inequalities in (1), the entire nonunit \(j=1\) branch and the large-norm \(j=o(n)\) consequence. |
| [Finding](#finding) | [Positive trace transform](../../claims/Yin_C_G0147_v78.md#positive) | Both signs, unscaled mass, pole locations and real endpoint multiplicity. |
| [Finding](#finding) | [Numerator interlacing](../../claims/Yin_C_G0147_v82.md#multiples) | Pisot exterior uniqueness and location of the last numerator zero for the unscaled transform. |
| [Finding](#finding) | [Jacobi step and reconstruction](../../claims/Yin_C_G0147_v82.md#cycles) | Probability normalization, positive stripped residues, Poisson inversion and torsion cancellation at the stated variance and mass extensions. |
| [Finding](#finding) | [Finite-group theorem](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Sanders's normalized Fourier transform, integral-valued input, bounded sum of absolute integer coset coefficients and uniformity in the finite group. |
| [Finding](#finding) | [Fixed-support theorem](../literature/DS17/Yin_U001.md#ds17-u001) | Isolation of zero logarithmic measure for nonzero integer polynomials with bounded term count, applied to \(ED_h\). |
| [Finding](#finding) | [Pole-removed Schur evaluation](../../claims/Yin_C_G0914_v13.md#trigger) | Exact value and sign of the matching associate at the reciprocal exterior root. |
| [Finding](#finding) | [Derivative bound](../../claims/Yin_C_G0147_v76.md#powers) | Lower bound on the integer \(j\) for \(\delta>n\), both constant signs and \(n\ge2\). |
