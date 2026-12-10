---
author: Yin
---

# Review of the trace-quotient approximation criterion for the full resultant

On 2026-12-10T16:51 UTC a reviewer outside the development of G0911 physical version 15 independently checked its three fixed sections and the two cited interfaces.
The reviewer previously examined other results in the G0911 family and received no development notes or proposed proof for this version.

<a id="finding"></a>
## The complex pencil and the polynomial correction imply the stated interval criterion

For \(F=a\prod_{j=1}^D(z-\gamma_j)\) its partner is \(F^\dagger=\bar a\prod_j(1-\bar\gamma_j z)\).
The nonzero constant term ensures that both have degree \(D\), and coprimality excludes a unit-circle root even for complex \(F\).
In absolute value the resultant is \(|a|^{2D}\prod_{i,j}|1-\gamma_i\bar\gamma_j|\).
Writing \(u_i=\gamma_i/\max(1,|\gamma_i|)^2\), removal of one factor \(\max(1,|\gamma|)\) per occurrence gives \(|1-u_i\bar u_j|\) for pairs on the same side, and \(|u_i-u_j|\) for mixed pairs.
The latter is bounded by the former because their squared difference in the opposite order is \((1-|u_i|^2)(1-|u_j|^2)\).
All \(|u_i|<1\), so summing the absolutely convergent log expansions gives \(-\sum_{n\ge1}|\sum_i u_i^n|^2/n\le0\).
The removed factors, including the leading coefficient, give exactly \(2D\,m(F)\) in the logarithm.
This verifies the extension of the reflected pair identity to complex coefficients with conjugation in the partner.

For \(F=B-(s+iy)A\) the leading and constant coefficients both equal \(1-s-iy\ne0\), and the conjugate reciprocal is \(B-(s-iy)A\).
The coefficient change from \((A,B)\) has determinant of modulus \(2y\), so its homogeneous resultant changes by \((2y)^d\).
The forms remain coprime since the change is invertible and the original forms share neither an affine root nor infinity.
On the circle \(z^{-g}A\) and \(z^{-g}B\) are real, giving the stated square modulus off the finite zero set.
At \(s=0,\ y=e^t\), the log integrand in (1) is \(f+\log\cosh(f-t)\), and \(\int f=m(B)-m(A)\), which gives (2) on taking the infimum.
Any root or pole of the quotient has finite order and the resulting logarithmic singularities are integrable.

In homogeneous coordinates the first corrected form is \(X^kY^k A_{\rm hom}(X,Y)\).
Its zeros at \([0:1]\) and \([1:0]\) each have multiplicity \(k\).
The corrected second form takes value \(-h\) at both points since the two extreme Laurent coefficients of \(H(z+z^{-1})\) are \(h\).
At an affine root \(\alpha\) of \(A\) the second form takes value \(\alpha^k B(\alpha)\), also for repeated occurrences, and \(\prod|\alpha|=1\).
These facts give the exact absolute resultant \(|h|^{2k}R\) before the pencil is formed.
Both corrected forms have positive reciprocity sign in homogeneous degree \(D=d+2k\).
The two pencil polynomials have extreme coefficients \(-h\ne0\), share no root, and their resultant has the additional factor \((2y)^D\).
On the circle the extra factor \(z^k\) has modulus one.
The reflected bound therefore gives precisely the factor \(D/d\) on the right of (3) and the term \(2k\log|h|/d\) on the left.
Adding \(C_k\) to a degree at most \(k-1\) polynomial makes the leading coefficient one, including when \(k=1\).
The circle bound \(|C_k|\le2\) and \(9(1+v^2)-[1+(|v|+2)^2]=8v^2-4|v|+4>0\) give the constant \(\log(9/2)\) in (4).

For a full power polynomial \(B=A_{[p]}\), inverse pairs are preserved, and the reciprocal nontorsion unit has even degree since inversion fixes no conjugate.
The degree-preserving assumption makes \(B\) the monic minimum of the powered unit, and its positive absolute height is \(p\) times the original height, excluding a common conjugate with \(A\).
The absolute resultant is therefore \(|\prod_i A(\alpha_i^p)|\), the full product in the prescribed-interval criterion.
Taking \(k\ge1\) one greater than the approximation degree, with \(k=1\) sufficient for a constant or zero approximation, keeps \(1+2k/d\) uniformly bounded.
The bound \(m(A)<v\) and the uniform error in (5) give the required finite upper bound for at least one prime from the fixed finite set for every unit in the open interval.
The cited criterion then gives the positive gap for all positive-measure integer polynomials.
Existence of the approximating polynomials on this class remains a hypothesis.
For the separate test, evaluation at the \(d\) occurrences of \(-1\) gives \(R=2^{d^2}\), while \(m(A)=0\).
Inserting \(k=\lfloor Kd\rfloor+1\) in (4) gives the displayed lower bound on the integral for every allowed approximation degree.
The test allows repeated roots and concerns the zero-measure endpoint outside the interval hypothesis.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Complex pencil](../../claims/Yin_C_G0911_v15.md#pencil) | Complex conjugate reflection, product of radial factors, homogeneous determinant, cosh specialization and circle singularities. |
| [Finding](#finding) | [Trace-polynomial correction](../../claims/Yin_C_G0911_v15.md#correction) | Both projective endpoint multiplicities, leading coefficient, degree factor and uniform Chebyshev padding. |
| [Finding](#finding) | [Interval criterion and test](../../claims/Yin_C_G0911_v15.md#interval) | Full power resultant, selected prime, uniform degree and integral costs, global conclusion and repeated-root example. |
| [Finding](#finding) | [Reflected pair estimate](../../claims/Yin_C_G0911_v4.md#auxiliary-energy) | Pairwise disk identity and the negative square sum, applied here to an explicitly conjugated partner. |
| [Finding](#finding) | [Prescribed positive interval](../../claims/Yin_C_G0911_v1.md#window) | Upper bound for one full normalized Frobenius resultant in a finite prime set suffices for the general positive gap. |
