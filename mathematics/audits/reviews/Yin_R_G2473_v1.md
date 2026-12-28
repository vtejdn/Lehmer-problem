---
author: Yin
---

# Two tests in standard integral orthogonal coordinates

<a id="finding"></a>
## Independent finding

At 2026-12-28T09:29 UTC I completed an isolated independent mathematical review for Sheng Yin of [C959 v7](../../claims/Yin_C_G0959_v7.md#test) before assessment.
The file had SHA-256 `6C2380E7D4C39D5827E6C82E10DD48A6F8540F511810ECA149135741C6017FC2`.
I worked in a separate Codex context and took no part in developing the proof.
I read the submission and its necessary mathematical inputs and reported my initial findings before consulting dependency decisions, earlier findings or source inspections.
I received no draft, development discussion or author defense.

**The proof establishes (2) for every admissible matrix and choice of columns, and the same unrestricted infimum for each of the four tests.**
For each prescribed \(P\) and each test, the construction gives one conjugacy class with the size in (3) and fixed exponents where applicable.
The denominator in (6) works throughout the constructed sequence.
No bound on entries, uniform gap or existence of a sequence of positive measures tending to zero follows.

### The upper estimate

For the power sums in (1), the Vandermonde matrix on the roots of \(R\) is invertible by squarefreeness.
Writing \(H_{i,z}=z^i\) for this Vandermonde matrix and \(S_0\) for the permutation of inverse conjugation, the matrix of sums is \(H S_0 H^*\).
Each two-cycle contributes one negative eigenvalue, so the number of exterior roots of \(R\) is \(r/a\).
Passing to \(\chi_M\) gives \(r\) expanding dimensions with multiplicity, including the double case.
The factors at \(1\) and \(-1\) contribute no expansion.

Inverse powers show that the expanding space \(V\) is isotropic and perpendicular to the fixed space.
The latter meets \(V\) trivially and injects into the positive definite \(V^\perp/V\), including when this quotient is zero.
The rational fixed space therefore has a rational orthogonal projector, and both summands are invariant.
Subtracting the fixed projection from \(E\) gives \(D\ge I_r\).
Since \(M-I\) vanishes on the fixed space and has image perpendicular to it, the two projections disappear in \(L-D=-E^\top J(M-I)E\), giving (4).

For either rule with \(D>0\), the columns of \(WD^{-1/2}\) span a maximal negative space.
Using them first and changing the overall sign of the form puts the compression in Higham's convention with \(p=r\le q=N-r\).
The full singular values in these coordinates are \(e^{\pm t_i}\) and \(N-2r\) ones, where \(t_i=\operatorname{arcosh}\sigma_i\ge0\).
The norm of the \(r\)-th exterior power is thus \(e^c\).
Its spectral radius is at least the absolute expanding determinant \(e^{a m(R)}>1\).
This use of the bound in v6 needs neither simple exterior eigenvalues of \(M\) nor integral columns.

### Integral realization

A positive-measure irreducible reciprocal \(P\) as in the statement has no roots at either endpoint, even degree and at least one exterior root.
The first two cases of C959 v5 give precisely the needed \(K\), with no separate sign requirement on its determinant.
In the prime case \(P\) and \(\Phi_q\) are coprime by irreducibility and positive measure, so \(R\) remains squarefree.
These choices give \(r\) equal to \(a\) times the exterior count of \(P\) and moving rank \(n=a\deg R+b\).

Projection onto the first graph solves \(Gu=y+K^\top x\).
The displacement \((A-I)u=-K^{-1}(y+K^\top x)\) is integral, and the second graph supplies every first coordinate in the fixed lattice.
The moving lattice is primitive by projection to its first coordinates.
It stays primitive under direct sum and under restriction to a sublattice containing it.

At a step with \(h>r\), the fixed space has negative index \(h-r\) and is spanned by its integral points.
A negative vector has nonzero first coordinates because the square with \(x=0\) is nonnegative.
After changing coordinates, the large multiple plus a fixed lift has image \((kt,1,0,\ldots,0)\), primitive for every integer \(k\).
The second coordinate exists even at the last step since \(h\ge2\).
A new change makes the image \(e_1\).
Four integer squares realize \(m-1\) for \(m>1\), and the zero vector suffices at \(m=1\).

The pair \(w,f\) has Gram matrix \(\left(\begin{smallmatrix}-1&1\\1&0\end{smallmatrix}\right)\), so it splits integrally.
The vector \(w+f\) supplies one positive unit and the correction by a multiple of \(f\) keeps the other pairings unchanged.
A fixed lift \(z\) can be replaced by \(z+\langle z,w\rangle w\), still fixed and now perpendicular to \(w\), without changing \(x_2,\ldots,x_h\).
This proves the required surjectivity at the next step without assuming \(f\) is fixed.
All moving vectors are perpendicular to each removed fixed line.
Each step adds four coordinates and removes one, leaving \(2n+3(n-r)\) dimensions.
The three displayed vectors in the final basis change have diagonal Gram matrix \(\operatorname{diag}(1,1,-1)\) and determinant of absolute value one in the original basis.
One further positive coordinate suffices to begin these changes, and the final \(4r\) coordinates give size \(5n+r+1\).
For \(a=2\), \(r\le d\) and \(b\le2\) give \(N\le11d+11\).

### Simultaneous approximation of the ordered columns

Semisimplicity allows a basis on each expanding eigenspace and the pairing identifies the contracting block with the inverse transpose even for repeated eigenvalues.
The list \(2^{-1/2}(u,-u)\) on a block of real half-dimension \(p\) gives compression \(\cosh(\log\rho)O\), with contribution \(p\log\rho\).
For the powers rule, adjunction gives \((I-M_0^{-1})(I-M_0)=2I-M_0-M_0^{-1}\) on this block.
The two inverse powers on its halves are transposes with average \(\Re(z^{-j})I\).
Two of the five arguments of \(1,z,\ldots,z^4\) have separation at most \(2\pi/5<\pi/2\), so their positive index difference works, also for coincident arguments.
A common exponent on each rotation block makes the inverse images orthogonal and negative.
Only the paired blocks require inversion.

For each list \(Y\), skew adjunction and \(N_Y^2=-YY^\top J\) give the truncated exponential and its inverse.
Making \(tN_Y\) even integral suffices for both signs.
In the coefficient of degree fourteen, \(Y_0^\top JE\) and the next five pairings contribute six minus signs.
The remaining pairing is \(A_*\), invertible because a nonzero negative vector cannot project to zero on all negative coordinates.
The five factors multiply in order to \(Q^4P_*/\kappa=A_*^{-1}S/\kappa\).
The sign choice puts the orthogonal polar factor in the special orthogonal group, also for \(r=1\) where it is the identity.
The fourth root bound and \(0<P_*/\kappa<I\) give strict contractions \(C_i\).
The recursion satisfies \(B_i^\top B_{i-1}=C_i\) and \(B_i^\top B_i=C_iC_i^\top+I-C_iC_i^\top=I\).
Thus the leading coefficient preserves every label up to sign and a common nonzero factor.

For two vectors of the same square \(1\) or \(-1\), their difference and sum cannot both be isotropic.
In the second reflection case the first reflection gives the negative of the target and the second corrects its sign.
Rational approximation of the finitely many normals preserves exact isometry of each product and gives converging lists in the indicated spaces.
The cross pairings only need to converge.
All lower coefficients stay bounded, so any growing sequence of admissible common multiples gives the claimed scaled limit.
Transport by \(U\) preserves \(D,L\), and either filter kills \(F\).
After scaling, the limiting columns are separate nonzero multiples of the prescribed \(v_i\), even for distinct powers on different blocks.
Hence \(D>0\) eventually, and continuity and orthogonal similarity of the normalized compressions give \(c/a\to m(P)\) within one integral orthogonal conjugacy class.

### Infimum, denominators and evidence

The quartic sign changes in C958 v1 give a reciprocal lift with its sole exterior root below \(13/10<\theta\).
For any competitor below \(\log\theta\) with positive measure, bounded coefficients at bounded degree give a positive minimum through its degree.
Least degree of attainment excludes zero roots and proper positive-measure factors, and the threshold below \(\log2\) forces unit content and extreme coefficients up to sign.
The monic minimizer satisfies Smyth's strict hypothesis and is reciprocal with constant term one.
Taking a separate limit for each \(P\) and using (2) in the opposite direction proves the two inequalities of infima without assuming that either infimum is zero.

In the constructed models the moving lattice retains Gram matrix \(G\) after conjugation.
Each minor of \(G^{-1}\) is the corresponding complementary minor of \(G\) divided by \(\det G\) up to sign and transposition of the index sets.
Thus \(\Delta=\lvert\det G\rvert\) clears them all, and \(\lvert\det K\rvert=1\) gives \(\Delta=2^b\lvert R(1)\rvert^a\).
Cauchy–Binet passes this common denominator to every minor of \(B\Pi C\).
In the projection case \(D=-E^\top J\Pi E\) and \(L=-E^\top JM\Pi E\) each contain only one projector.
Consequently \(\Delta(\lvert\det L\rvert-\det D)\) is integral and positive since \(1<\prod_i\cosh t_i\le\cosh c\).
This gives the stated lower bound even though the entries need not stay bounded.

I checked the selected decisions and applicable independent findings for the four direct Claim inputs.
Their UTF-8 bodies before assessment, with LF and one terminal newline, matched the digests recorded in those findings.
I used the reviewed arithmetic realization in v5 at its stated scope and the recorded source inspections below.
I did not re-audit the underlying number theory, inspect the original external proofs anew or review the Task for completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0959_v7.md#origin) | Comparison with the positive block in v6 and the use of prescribed coordinate vectors. |
| [Finding](#finding) | [Tests](../../claims/Yin_C_G0959_v7.md#test) | Both multiplicities, both column rules, admissibility, positivity, (2) and all four infima. |
| [Finding](#finding) | [Size](../../claims/Yin_C_G0959_v7.md#size) | Each prescribed irreducible input, fixed exponents and conjugacy class, auxiliary factors and both size bounds. |
| [Finding](#finding) | [Upper bound](../../claims/Yin_C_G0959_v7.md#upper) | Root counts, rational projection, both identities in (4), singular values and full measure. |
| [Finding](#finding) | [Graph](../../claims/Yin_C_G0959_v7.md#graph) | Integral graph action, primitive embedding, fixed lifts, induction and conversion to standard coordinates. |
| [Finding](#finding) | [Real blocks](../../claims/Yin_C_G0959_v7.md#real) | Repeated and complex roots, exact cost, sign change and orthogonal inverse images. |
| [Finding](#finding) | [Frames](../../claims/Yin_C_G0959_v7.md#frames) | Seven integral isometries, order and signs in (5), polar factors and realization of the five pairings. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0959_v7.md#limits) | Rational density, common multiples, convergence with column labels, size and unrestricted infimum. |
| [Finding](#finding) | [Denominator](../../claims/Yin_C_G0959_v7.md#denominator) | All minors in the constructed sequences, determinant difference and limits of the bound. |
| [Finding](#finding) | [Previous test](../../claims/Yin_C_G0959_v6.md#statement) | Comparison with the arbitrary positive lattice and the prior choice of powers. |
| [Finding](#finding) | [Power sums](../../claims/Yin_C_G0959_v6.md#signature) | Counting distinct exterior roots applied to the squarefree factor alone. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0959_v6.md#bound) | Maximal negative space, exterior norm, basis invariance and hyperbolic determinant inequality. |
| [Finding](#finding) | [Paired planes](../../claims/Yin_C_G0959_v6.md#planes) | Real normal forms, dual blocks and their cost. |
| [Finding](#finding) | [Four powers](../../claims/Yin_C_G0959_v6.md#powers) | Inverse images with the operator negated on each paired block. |
| [Finding](#finding) | [Realizations](../../claims/Yin_C_G0959_v5.md#statement) | Parts 1 and 2 with unrestricted determinant sign, least negative index and cyclotomic alternatives. |
| [Finding](#finding) | [Semisimplicity](../../claims/Yin_C_G0959_v5.md#limits) | Unchanged rational action and scaling of the measure. |
| [Finding](#finding) | [Four squares](../../claims/Yin_C_G0959_v3.md#splitting) | Bilinear identities and the four-square input with the new integer \(m-1\). |
| [Finding](#finding) | [Unrestricted reduction](../../claims/Yin_C_G0958_v1.md#contract) | Quartic below the threshold and least-degree reciprocal minimizers. |
| [Finding](#finding) | [Problem](../../tasks/Yin_T_G0002_v1.md#contract) | Polynomial domain and total logarithmic normalization only. |
| [Finding](#finding) | [Krein](../literature/Kre33/Yin_U001.md#powers) | Theorem 1 and inverse conjugation in the translated edition. |
| [Finding](#finding) | [Higham](../literature/Hig03/Yin_U001.md#compression) | Theorem 3.2 and singular values for \(p=r\le N-r\) after reversing signs. |
| [Finding](#finding) | [Exterior norm](../../claims/Yin_C_G0926_v1.md#statement) | Product of the largest singular values in Euclidean coordinates. |
| [Finding](#finding) | [Fukshansky](../literature/Fuk19/readme.md#edition) | Spring 2019 notes, Theorem 3.3.5, printed p. 51, for every positive integer. |
| [Finding](#finding) | [Minimizers](../../claims/Yin_C_G0933_v35.md#records) | Finite attainment and strict decrease through the first minimizing degree. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published theorem on p. 169, strict threshold and multiplicative normalization. |
| [Finding](#finding) | [R2471](Yin_R_G2471_v1.md#finding) | Earlier review of the signature, compression and paired blocks in v6. |
| [Finding](#finding) | [R2470](Yin_R_G2470_v1.md#finding) | Earlier arithmetic review of the one- and two-copy realizations in v5. |
| [Finding](#finding) | [R2468](Yin_R_G2468_v1.md#finding) | Earlier v3 splitting and source evidence for the four-square theorem. |
| [Finding](#finding) | [R2452](Yin_R_G2452_v1.md#finding) | Earlier verification of the unrestricted reduction of C958 v1. |
