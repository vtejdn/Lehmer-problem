---
author: Yin
---

# Review of initial coefficient agreement for type IV outputs

At 2026-12-10T14:06 UTC the reviewer examined all three sections submitted for \(G0914\), physical version 10, and their specified interfaces.
The reviewer had independently reviewed the endpoint result in physical version 9 and did not develop the matrix or prefix argument in this version.
The present inspection began from the submitted text without proof-development dialogue about it.

<a id="finding"></a>
## The index-one moment comparison and the two prefix bounds

Both bounds hold uniformly in the degrees and input radii under the stated small-output cutoff.
The coefficient count includes the common constant term.
Indeed \(V_1-V_2=2(1-z)(U_1-U_2)/(1+z)\), and the multiplier is a unit in the Taylor series ring at zero.

Write \(g=G-1\).
The reduced real interlacing fractions give \(g=[w,(y-D)^{-1}w]\) with one negative coordinate at the exterior pole and one positive coordinate for each compact pole.
These signs arise before using a Salem output, so the same matrix construction applies to the endpoint data.
For \(T=D+ww^{\mathsf T}J\), \(JT\) is symmetric.
The determinant lemma gives the factor \(1-g\), and solving the rank-one resolvent equation gives \([w,(y-T)^{-1}w]=g/(1-g)\).
Thus (3) is valid as a rational identity even if \(T\) has a Jordan block.
At \(x_j\), the characteristic polynomial has value \(-a_j\prod_{h\ne j}(x_j-x_h)\ne0\).
An eigenvalue outside \([0,4]\), including a nonreal one, would lift to roots off the unit circle under \(y=2+z+z^{-1}\).
Away from the two endpoints the reduced equation implies \(F=0\).
This rules out all such eigenvalues for the cyclotomic comparison and leaves exactly the external trace \(\lambda\) for a genuine output.
That trace is a root of \(G=2\) by exterior ordering and is simple by the finite crossing result.

At \(\lambda\), \(g(\lambda)=1\), so \(e=(\lambda-D)^{-1}w\) is an eigenvector.
Its square is \(\sum_j a_j/(\lambda-x_j)^2=-G'(\lambda)<0\) by the crossing direction.
The orthogonal complement of \(e\) is invariant and positive definite.
An orthonormal eigenbasis there gives nonnegative compact residues, and \(1/(2-G)\) has residue \(-1/G'(\lambda)=-d\) at \(\lambda\).
At the crossing the positive summands \(a_j/(\lambda-x_j)\) and \(C_v/(v-\lambda)\) total one.
Thus \(\sum_{x_j\le4}a_j\le\lambda\) and \(C_v\le v-\lambda\).
The derivative satisfies \(G'(\lambda)\le C_v/(v-\lambda)^2\), giving \(d\ge v-\lambda\).
Here \(v-\lambda\) stays absolutely bounded below when \(\log\tau\) is sufficiently small because \(r_P\) exceeds the plastic number.
The coefficient of \(y^{-1}\) in \(1/(1-g)\) is the coefficient in \(g\).
It follows that \(\sum c_\xi/d\le1+\lambda/d\) is absolutely bounded.

For the endpoint spectrum, if every eigenspace were positive definite, a chain of length at least two would give an eigenvector \(e=(T_2-\xi)b\) with \([e,e]_2=0\) by self-adjointness.
Without such a chain the real eigenspaces would span and be mutually orthogonal, contradicting the one negative direction.
Hence a real eigenvector of nonpositive square exists, including when a compact trace is repeated.
Its orthogonal complement is positive semidefinite by the ordinary Cauchy–Schwarz inequality in the positive coordinates.
For the second genuine witness its own negative exterior vector supplies the same conclusion.
Taking \(p(\xi_0)=0\) puts \(p(T_2)w_2\) in that complement.

Since \(z=y^{-1}+O(y^{-2})\), agreement \(U_1-U_2=O(z^N)\) gives \(M_1-M_2=O(y^{-N})\).
The coefficient of \(y^{-h-1}\) in (3) is \([w,T^h w]\), so the two forms agree on moments through degree \(N-2\).
The shifted Chebyshev test has degree \(n=\lfloor(N-2)/2\rfloor\), allowing evaluation of its square.
Before subtracting the constant, the Chebyshev polynomial takes the value \(\cosh(n\log\tau)\) at \(\lambda\) and has absolute value at most one on \([0,4]\).
For an endpoint comparison this gives \(\cosh(n\log\tau)\le1+2(\sum c_\xi/d)^{1/2}\).
For a second genuine output the subtracted value is \(\cosh(n\log\sigma)\ge1\), giving \(e^{n\log\tau}\ll e^{n\log\sigma}\).
The bounded floor error and the remaining small \(N\) are absorbed using the absolute cutoff on \(\log\tau\).

The earlier inequality \(k\gg(\log\tau)^{-1}\log(1/\log\tau)\) applies separately to each irreducible exterior input degree, giving the claimed fraction bound in the endpoint case.
In a convergent bounded-input subsequence, each fixed finite list of integral Taylor coefficients eventually equals its limiting list.
For a fixed genuine witness in range sharing that list, (1) applies with later outputs eventually smaller than its own, and their logarithms tend to zero.
This proves (2) for the comparison with \(U_*\), without requiring the limiting function itself to be a finite interlacing quotient.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Two prefix bounds](../../claims/Yin_C_G0914_v10.md#prefix) | Complete quotients, both comparator classes, absolute cutoff, irreducible degree fraction and subsequential limiting comparison. |
| [Finding](#finding) | [Signed moment matrix](../../claims/Yin_C_G0914_v10.md#index-one) | Resolvent and determinant, reduced poles, spectral localization, residue signs and uniform compact-to-exterior mass ratio. |
| [Finding](#finding) | [Common moments and test](../../claims/Yin_C_G0914_v10.md#chebyshev) | Nonpositive eigenvector including the nondiagonalizable case, null complement, degree count, both Chebyshev bounds and small \(N\). |
| [Finding](#finding) | [Finite signed poles](../../claims/Yin_C_G0904_v189.md#poles) | Input interlacing signs, simplicity and location of the genuine crossing. |
| [Finding](#finding) | [Exterior input ordering](../../claims/Yin_C_G0904_v189.md#statement) | Absolute lower bound on \(r_P\) used for \(v-\lambda\). |
| [Finding](#finding) | [Degree estimate](../../claims/Yin_C_G0914_v4.md#degree) | Uniform lower bound for either irreducible input degree. |
| [Finding](#finding) | [Complete factorization](../../claims/Yin_C_G0914_v4.md#core-moments) | Genuine output has only one exterior pair, with simple exterior root. |
| [Finding](#finding) | [Disk limits](../../claims/Yin_C_G0914_v8.md#limits) | Local Taylor convergence and integrality along the bounded-input subsequence. |
| [Finding](#finding) | [Crossing orientation](../../claims/Yin_C_G0914_v9.md#contact) | Positive derivative at the finite genuine crossing. |
