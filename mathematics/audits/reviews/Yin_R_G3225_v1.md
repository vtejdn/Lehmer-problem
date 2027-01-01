---
author: Yin
---

# Critical values of quadratic quotients and the different in C1022 v11

## Finding

I found no mathematical gap in the full intermediate statement or its proof in [C1022 v11](../../claims/Yin_C_G1022_v11.md#statement).
The two Hessians give \(2b\in\mathfrak D_K S\), and the possible nonzero bilinear denominators are exactly the nonzero elements of \(\mathfrak D_K S\).
The bilinear minimum over finite extensions is attained, and the asserted lower limit for shrinking measures holds with the stated constant.

I performed this isolated independent review for Sheng Yin at 2027-01-01T08:12 UTC as a fresh agent with no role in developing the proof.
I checked the entire working file with SHA-256 `D872559096685F1C9E575920F1BDC03F4E81F476E1307F6421E592C38FAD340D`.
I formed my initial findings from the supplied question, the candidate and the cited mathematical passages with assessment histories withheld.
I then checked the relevant C904 v296 decision, its two selected review findings and the cited source evidence.
No development dialogue or author defense entered the review.
The finding concerns this revision and makes no Task decision.

### Extensions and the trace test

Every finite set of elements integral over \(\mathbb Z\) in \(L\) generates a finite extension of \(K\).
For necessity one takes the coordinates of \(c\), and for sufficiency one can take the finitely many coefficients of an expression for \(b\) in the extended ideal.
The inclusion of the resulting ring of integers into \(S\) preserves the equations and the ideal membership.
This covers transcendental extensions as well.

For finite \(L/K\), integral bases exist since the integer span of a rational basis of algebraic integers and its trace dual enclose the ring of integers as full lattices.
Nondegeneracy follows by pairing a nonzero element with its inverse, and the embedding matrix \(W\) satisfies \(W^{\mathsf T}W=(\operatorname{Tr}(t_i t_j))_{i,j}\) on an integral basis.
Thus \(S\) spans \(L\) and is finite over \(R\).
For the projection \(q\) onto a nonzero fractional ideal \(J\), the map \(j\mapsto\sum_k v_k(u_k j)\) lands in the module because \(u_kJ\subseteq R\), and its composite with \(q\) multiplies by \(\sum_k a_k u_k=1\).
The kernel is a finitely generated summand whose rank drops by one on passing to \(K\).
This gives \(n=[L:K]\) ideal summands, each with the same expansion of the identity by elements and linear functionals.
Consequently (5) holds even for nonprincipal summands.

For \(t=\sum_i x_i\otimes u_i\), evaluating the second factor in all embeddings is injective by the invertible embedding matrix on an integral basis.
The evaluations of the left side of (6) are \((y-\tau(y))\sum_i x_i\tau(u_i)\).
Thus (6) is equivalent to vanishing of the sum at every embedding moving \(y\).
After applying an \(R\)-linear map \(\lambda\) on the second factor, multiplication by \(y\) still commutes with that map.
Among embeddings of \(K\), only the identity fixes \(y\), so for every \(a\in R^\vee\) the trace expansion reduces to
\[
 \sum_i x_i\operatorname{Tr}_{K/\mathbb Q}(a\lambda(u_i))
 =a\sum_i x_i\lambda(u_i).
\]
The left side belongs to \(S\) because the trace coefficients are integers.
Summing with the multipliers \(s_\ell\) in (5) gives \(R^\vee\mu(t)\subseteq S\).
Multiplication by \(\mathfrak D_K\) proves (7) with the full ring of integers and no extension degree factor.

### The two pairings and the reverse inclusion

At \(b\ne0\) the differential of the quotient at the prescribed value is \((dA-y\,dB)/b\).
For the homogenizations the last \(m\) coordinates of \((U-yV)C\) vanish, and its product on the left by \(C^{\mathsf T}\) is \(2(A(c)-yb)=0\).
Since \(C_0=1\), the first coordinate also vanishes.
Symmetry gives \(C^{\mathsf T}U=yC^{\mathsf T}V\), and applying \(\tau\) to the column equation gives \(U\tau(C)=\tau(y)V\tau(C)\).
Thus the pairing of the two columns through \(V\) vanishes when \(\tau(y)\ne y\).
At the identity it equals \(2b\), so the tensor with coefficients \(V_{ij}\) gives (2) even for a singular pencil or constant quotient.
Away from two one can cancel the factor locally.
At \(c=i\) the values of \(X^2-1,X\) are \(-2,i\) and the derivatives are \(2i,1\), as required for \(y=2i\).
The trace matrix on \(1,i\) is \(\operatorname{diag}(2,-2)\), so the dual is \(\tfrac12 R\), the different is \(2R\), and \(i\) is a unit with \(H_K(i)=0=\log\operatorname{rd}(K)-\log 2\).
This checks the necessity of two even with \(\mathbb Z[y]\) a proper suborder.

For rectangular bilinear forms the row equation from the \(Z\)-derivatives and the embedded column equation from the \(X\)-derivatives give \(x^{\mathsf T}M\tau(z)\) as both \(y\) and \(\tau(y)\) times \(x^{\mathsf T}N\tau(z)\).
The tensor in this case has product \(b\).
For the converse, the rows of \(M\) express \(yt_j\) in the integral basis, so \(M\) is integral and the coefficient of \(t_j^*\) in \(yt_i^*\) is \(\operatorname{Tr}_{K/\mathbb Q}(yt_jt_i^*)=M_{ji}\).
This gives \(M^{\mathsf T}T^*=yT^*\).
Trace duality gives \(W^{\mathsf T}W_*=I_d\), and reversing the square factors gives the identity-embedding entry \(\sum_i t_i^*t_i=1\).
Since the \(t_i^*\) span \(R^\vee\) over \(\mathbb Z\), the condition \(bT^*\in S^d\) is equivalent to \(bR^\vee\subseteq S\), hence to \(b\in\mathfrak D_K S\) by invertibility.
With \(x=bT^*\) and \(z=T\) the two values are \(yb,b\), and both gradients of \(A-yB\) vanish.
The same pair \(M,I_d\) works for all extensions and all such \(b\ne0\).
The columns \(\sigma(T)\) form an eigenbasis of \(M\) with distinct eigenvalues \(\sigma(y)\), giving nullity one for each off-diagonal block and two for the full Hessian, also when \(d=1\).

### Absolute indices and attainment

For any nonzero prime \(\mathfrak p\), a product \(au\) from \(J J^{-1}\) outside \(\mathfrak p\) exists since the products generate \(R\).
Scaling \(u\) makes \(au\) congruent to one, so multiplication by \(a\) identifies \(R/\mathfrak p\) with \(J/\mathfrak p J\) with inverse multiplication by \(u\).
Each prime step has the same index starting from any fractional ideal.
Iteration, including the empty product for \(I=R\), and the \(n\) summands give \([S:IS]=[R:I]^n\).
The trace matrix expresses the integral basis in its dual, giving \([R^\vee:R]=D_K\).
Applying the single-summand identity \([J:IJ]=[R:I]\) to \(J=R^\vee\) and \(I=\mathfrak D_K\) gives \([R:\mathfrak D_K]=D_K\).

The determinant of multiplication by \(2b\) has absolute value \(2^{dn}|N_{L/\mathbb Q}(b)|\).
The principal ideal lies inside \(\mathfrak D_K S\), so this index is at least \(D_K^n\).
Dividing its logarithm by \(dn\) and using the positive integer absolute norm of \(b\) gives (3).
For bilinear forms the same comparison with \(bS\) gives \(\log\operatorname{rd}(K)\), with equality precisely for equality of the ideals.

With \(q=[R:I]\) and \(k=\lfloor q^{1/d}\rfloor\), the box \(0\le a_i\le k\) gives \((k+1)^d>q\) distinct integral combinations.
A nonzero difference \(x\in I\) has each coefficient bounded in absolute value by \(k\), so bounding each embedded sum gives \(\lvert N_{K/\mathbb Q}(x)\rvert\le k^d C_K\le qC_K\).
Thus \(xI^{-1}\) is integral of index at most \(C_K\), and each possible index \(r\) leaves only finitely many choices modulo \(rR\).
For \(I=\mathfrak D_K^j\) a repetition gives \(\mathfrak D_K^{j_2-j_1}=(x_{j_2}/x_{j_1})R\) with integral generator by containment in \(R\).
A solution of \(b^{j_2-j_1}=x_{j_2}/x_{j_1}\) is integral by transitivity.
In its finite extension equality of the corresponding ideal powers forces equality of every prime exponent.
This realizes the minimum, preserved by further finite extension, and gives the stated upper bound for the quadratic infimum.

### Shrinking measures and the remaining question

Removing a power of \(X\) preserves the boundary modulus.
Jensen's formula for the remaining polynomial cancels the interior root logarithms against the constant term, with zero correction and integrable logarithms at boundary roots.
This gives the total natural logarithmic measure including \(\log|a|\) and multiplicities, also for constants.
Below \(\log 2\) the leading coefficient is a unit, and positivity forces a root outside the circle.
For every chosen root with positive-measure minimal polynomial, the monic factor has measure at most the total by the root sum.
Its nonzero constant coefficient has absolute value below two, so the root is a unit.
All conjugates have modulus below two, giving finitely many coefficient possibilities in bounded degree.
The positive measures tending to zero therefore force the degrees to diverge for every selection.
Inversion preserves integrality here, and the equation \(z^2-yz+1=0\) in the trace case loses at most a factor two in degree.

I checked (6) of C904 v296 for arbitrary signature \(r+2s=d\).
The lattice in \(\mathbb R^r\times\mathbb C^s\) has covolume \(2^{-s}\sqrt{D_K}\), and the body of weighted radius \(t\) has volume \(2^r(\pi/2)^s t^d/d!\) since a complex pair contributes \((\pi/2)u\,du\) for \(u=2|z|\).
Two distinct points in the half-sized body differing by a lattice element would give a nonzero integer norm of absolute value at most \((t/d)^d<1\) for \(0<t<d\).
Comparing volumes and letting \(t\) increase to \(d\) yields \(\sqrt{D_K}\ge(\pi/4)^s d^d/d!\).
Taking the power \(2/d\) permits the uniform factor \(\pi/4\) because \(2s/d\le1\).
Integral comparison gives \(\log(d!)=d\log d-d+O(\log d)\), hence (3) yields the lower limit \(\log(\pi e^2/8)>0\) independently of the auxiliary degrees.

For general quadratics the proof leaves open which denominators satisfying (2) can fail divisibility by \(\mathfrak D_K S\) at primes above two.
Scaling the first bilinear block by a positive integer \(k\) raises \(H_L\) by \(\log k\) while preserving the value.
Excluding a shrinking sequence this way still requires forcing presentations of its chosen roots or traces with normalized denominators contradicting (4).
The argument supplies no such implication and no sequence of positive measures tending to zero.

### Source evidence

I verified the cited uses against the source units below and the indicated passages of the local public Conrad and Sutherland editions.
I accept the stated Dedekind domain and fractional ideal facts for the finite number fields used here.
I checked the trace and discriminant calculations directly.
The last determinant step of the proof of Con26g Theorem 4.8 needs the absolute determinant for the index, as the signed determinant \(-4\) in the Gaussian example illustrates.
The theorem and its use here have the correct absolute value.
The present citation of Sut18 Corollary 14.20 resolves the attribution question about the Minkowski estimate raised in R2236 and R2237.
The ideal norm identities in [Sut21c, Lecture 6 of 27 September 2021](../literature/Sut21c/readme.md) and the finiteness statements in Sut18 agree with the local proofs.
For the Mahler integral and Jensen formula I used the recorded edition-specific inspections and checked the polynomial specialization, including the boundary convention in Hay59.
I found no unresolved source dependency for this argument.
This review covers the stated interfaces and does not include full audits of the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1022_v11.md#statement) | I checked (1) through (4), the extension quantifiers, the bilinear minimum and the bounds on the quadratic infimum. |
| [Finding](#finding) | [Integral maps](../../claims/Yin_C_G1022_v11.md#modules) | I checked reduction to finite extensions and the splitting that gives (5). |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G1022_v11.md#tensor) | I checked the embedding test, trace expansion and ideal implication (6) to (7). |
| [Finding](#finding) | [Quadratics](../../claims/Yin_C_G1022_v11.md#quadratic) | I checked homogenization, matrix symmetry, the factor two and its sharpness. |
| [Finding](#finding) | [Bilinear forms](../../claims/Yin_C_G1022_v11.md#bilinear) | I checked both inclusions, the coordinates in (8) and the Hessian nullity. |
| [Finding](#finding) | [Indices](../../claims/Yin_C_G1022_v11.md#norm) | I checked (9), the logarithmic normalization and the equality condition. |
| [Finding](#finding) | [Attainment](../../claims/Yin_C_G1022_v11.md#upper) | I checked bounded indices, the principal power and its principalization after extension. |
| [Finding](#finding) | [Shrinking measures](../../claims/Yin_C_G1022_v11.md#records) | I checked every allowed root selection, degree growth and the uniform constant in (4). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1022_v11.md#scope) | I checked the scaling example and the limits of the obstruction. |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1022_v11.md#origin) | I checked the mathematical comparisons with the earlier critical value settings. |
| [Finding](#finding) | [C1022 v8 hypotheses](../../claims/Yin_C_G1022_v8.md#statement) | The monic polynomial and unit resultant conditions describe the earlier setting only. |
| [Finding](#finding) | [C1022 v8 different](../../claims/Yin_C_G1022_v8.md#local) | The local different there belongs to the field of the integral value. |
| [Finding](#finding) | [C1022 v9 hypothesis](../../claims/Yin_C_G1022_v9.md#statement) | The conditional spectral height bound supplies no premise here. |
| [Finding](#finding) | [C1022 v9 charts](../../claims/Yin_C_G1022_v9.md#chain) | The earlier local coordinate argument assumes a unit denominator. |
| [Finding](#finding) | [C904 v296 integral bases](../../claims/Yin_C_G0904_v296.md#cross) | I checked the lattice and trace matrix arguments in the proof of (4) for arbitrary number fields. |
| [Finding](#finding) | [C904 v296 discriminant](../../claims/Yin_C_G0904_v296.md#degree) | I checked the volume proof of (6) independently of the block restrictions. |
| [Finding](#finding) | [C904 v296 decision](../../claims/Yin_C_G0904_v296.md#decision-integral-signs) | I verified the selection of the two argument passages and the two reviews after my initial findings. |
| [Finding](#finding) | [R2236](Yin_R_G2236_v1.md#finding) | I compared the integral basis, volume calculation and source qualification for (6). |
| [Finding](#finding) | [R2237](Yin_R_G2237_v1.md#finding) | I compared the embedding determinant, signature constant and attribution question for (6). |
| [Finding](#finding) | [Con26g U001](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked Definition 4.1 on p. 9 and Theorem 4.8 on p. 11 for the absolute different of the full ring. |
| [Finding](#finding) | [Con26g author edition](../literature/Con26g/readme.md#author-edition) | I checked Theorem 3.4 and Examples 3.3, 4.2 and 4.4 on pp. 5 and 9 for the dual basis and Gaussian computation. |
| [Finding](#finding) | [Sut21e](../literature/Sut21e/readme.md#edition) | Corollary 5.27 on p. 7 applies to both rings in the finite extension. |
| [Finding](#finding) | [Sut21d](../literature/Sut21d/readme.md#edition) | Corollaries 3.3 and 3.13 on pp. 2 and 4 give invertibility and unique factorization for the nonzero fractional ideals used here. |
| [Finding](#finding) | [Sut21c on products](../../literature/pdf/Sut21c.pdf#page=4) | I compared the principal ideal norm and multiplicativity with Propositions 6.6 and 6.7. |
| [Finding](#finding) | [Sut21c on extension](../../literature/pdf/Sut21c.pdf#page=5) | I compared the extension exponent with Corollary 6.11. |
| [Finding](#finding) | [Sut21c on indices](../../literature/pdf/Sut21c.pdf#page=7) | I compared the absolute index with Proposition 6.12. |
| [Finding](#finding) | [Sut21c on signs](../../literature/pdf/Sut21c.pdf#page=8) | I checked the positive generator convention in Remark 6.13. |
| [Finding](#finding) | [Sut18](../literature/Sut18/readme.md#discriminant) | I checked Lemma 14.17 and Corollary 14.18 on pp. 7–8 for the finiteness comparison and the first inequality in Corollary 14.20 on p. 8 for the signature factor. |
| [Finding](#finding) | [Den09 U001 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I verified the natural logarithm and Haar probability from the inspection of arXiv v1, §1, pp. 1–2. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the use of (1.2) and the boundary convention against the inspection of the TIFR electronic edition, Part I, §1.2, pp. 3–4. |
