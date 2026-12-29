---
author: Yin
---

# Independent review of the short integer recurrence count

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T17:55 UTC I completed an independent mathematical check for Yin of the entire statement and argument of C986 v1, SHA-256 `660324E9892E8837A0FB1AD3D32E15482EFE66DADD81DFE67B9C9FBC6F4E30F2`.
I worked in a separate agent context and took no part in developing the proof.
I formed and reported initial findings from the fixed text before reading earlier assessments, the strategy comparison or the supporting source records.
I then checked the cited mathematical inputs and their applicability.
I found the lower bound, conditional gap criteria, denominator obstruction, Salem family estimate, examples and conditional lattice test valid at the stated scopes.
The upper bound (3) on general strict records remains open.

## Lattice, equalities and rational inputs

The initial identity block parametrizes exactly the integral solutions, including \(N=d\), because the two unit end coefficients determine every extension.
Expanding the determinant of \(VV^\top\) pairs each maximal minor with its transpose, giving its square.
For the matrix of all conjugates the squared Vandermonde factor is \(\delta^d\), so bounding the squared row norms gives \(\det(VV^\top)\le(N/\delta)^d e^{2(N-1)\mu}\).
The lattice translates of a fundamental cell tile the span, so integrating the translate count over one cell gives the cube volume before division by the covolume.
The mean is positive even when below one, and subtracting one point preserves the count while bounding every coordinate difference by the side length.
This verifies (2) with the stated radius and no additional dimension factor.

The coefficient bound at \(M\le2\) gives attainment in each bounded degree.
Strict improvement excludes a zero root and a factorization, and Smyth's threshold gives reciprocity eventually on shrinking minima.
If a power dropped degree, the norm to the smaller field would have positive total logarithmic measure at most \(\mu\), since all extensions of a given embedding send the root to numbers of the same modulus.
This contradicts strict improvement.
The chosen \(N\) eventually satisfies \(N/d\to\infty\), \(N\le d^{3/2}\) and \(N\mu\le d\), so even \(2^d\) on a subsequence contradicts \((8/e)^d\).

For each offset with both indices inside the window, distinct representatives use each index at most once in each sequence.
At least half of \(K\) distinct pairs lie outside the square of radius \(\sqrt K/10\) for large \(K\), giving the asserted bound by summing their squared lengths.
Since \(\delta\ge1\), the unmatched starts are \(o(N)\) for fixed \(R\) and \(N/d\to\infty\).
Each matched word gives \(L(\alpha^i-\alpha^j)=L(\alpha(\alpha^i-\alpha^j))=0\).
For a nonzero solution, dependence of the two functionals would force \(L\) to vanish on the entire field by invertibility of \(\alpha-c\).
The resulting equalities need no common permutation.

For C984 v5 the norm comparison uses every nonzero exponent vector after combining inverse pairs.
The numerator condition modulo \(p\) survives trace substitution by its highest nonzero term, giving the exact denominator \(p^J\).
For \(N\ge2d\) the complete blocks cover more than half the indices, so a block of energy at most \(4Cd^2\) exists.
Any \(d\) consecutive zeros would force the entire solution to vanish.
The leading Hankel matrix of the selected block is nonsingular because a nontrivial row relation would annihilate the functional on a basis obtained by multiplication by \(b(\alpha)\ne0\).
The integral cofactor vector is therefore a nonzero integer multiple of the primitive normal.
Its last coordinate has magnitude at least \(p^J\), exceeding the row norm bound \((2\sqrt C\,d)^d\) for each fixed \(C>0\) eventually.
For the general trace comparison, direct multiplication with parameters \((-2-1/q,-1/(q+1),1)\) for integers \(q\ge1\) gives \(1-2z-2z^2+z^3\) independently of \(q\).
Thus parameter denominators alone cannot test the output, and existence for every prescribed \(s\) in C985 v5 (5) remains conditional.

## Salem family and counting

For \(n\equiv9\bmod120\), parity excludes orders \(2,12,18\) and the residues \(1\bmod8\) and \(9\bmod30\) exclude \(8,30\).
The accepted factorization leaves just the Salem polynomial.
The unique exterior conjugate precludes a degree drop under powers, since every embedding over a power of that conjugate must preserve its modulus.
The \(d-2\) circle derivatives have magnitude at least \(cn-O(1)\), and the inner derivative tends to the nonzero \(h'(\theta^{-1})\).
The other derivative has magnitude \(\tau^{d-2}\) times the inner one by reciprocity.
Taking the \(d\)-th root gives the lower bound of order \(d\), and the Gram estimate at \(N=d\) gives the upper bound.

For fixed \(A>0\) and any \(N/n\to\infty\), the complete intervals cover more than half the window.
Fewer than half can exceed \(4An\ell\) for a given solution, so selecting one interval loses at most a factor two by double counting.
It determines the solution, and \(12\lfloor\ell/2\rfloor\ge4\ell\) eventually gives the required early block.
The logarithmic cost of grouping is \(O_A(\ell\log n)=o(n)\).
At relative positions \(3\) through \(n-1\), reversal of the recurrence gives the coefficients of \(hB_{j+1}+fB_j\).
The six boundary coefficients vanish separately.
The resulting identity determines either adjacent block from the other by cancellation, so the chosen block determines the whole difference.
Coprimality and the unit leading coefficient yield integral divisibility by \(h^k\), and the two early block energies bound the squared difference norm by \(48An\).

The shifts span every allowed multiple by division, and reflection preserves the circle modulus even at repeated factors.
The leading modulus after reflection is \(\theta^k\) because the two exterior roots of \(h\) have product of moduli \(\theta\).
For any shift the Gaussian tail in one coordinate is at most \(2\sum_{r\ge1}e^{-\theta^k r/4}\).
Summing from the earliest coefficient allows offsets depending on later coefficients.
Since \(k\ge\lfloor\ell/2\rfloor\), both the logarithmic cost over at most \(n\) coordinates and \(48An\theta^{-k}\) are uniformly \(o(n)\).
The same reasoning for a translated lattice with minimum orthogonal length \(a\to\infty\) uses weight parameter \(1/a\), arbitrary coordinate shifts and a possible perpendicular component that only decreases the sum.
This verifies the final implication for uniform rank and squared norm bounds of order \(d\) and \(\exp(o(d))\) classes.

For \(T\to\infty\) with \(T=o(\log n)\), the numerator degree is below \(d\) and the terms in (5) have disjoint blocks for both choices of \(L\).
Multiplication of the finite sum by \(P\) gives \(h^mB-(-z^nf)^mB\), and the second term starts no earlier than degree \(nm\).
Reciprocity turns coefficient vanishing above the numerator degree into the required forward recurrence starting at degree \(d\).
The factor of constant term one recovers \(B\) from its first \(L\) outputs.
Each multiplication by \(f\) or \(h\) increases the coefficient norm by at most a factor three, giving the squared factor \(9^{m-1}\) in each block.
The first construction costs at most \(nm/9\), within the budget since \(\tau<4/3\) eventually and \(m/T\to1\).
The extra \(2n\) positions accommodate all \(d\) starts, and the same Hankel argument applies to \(B=1\).
Here \(L/n\to0\) while \(\log L/\log n\to1\).
With the divisor removed the second cost divided by \(dN\) is \(O(9^m/n)=o(1)\).
Its logarithmic count per degree tends to \(\log4>\log(8/e)\), while the distinct pair count remains \(o(N)\).

## Sources and limits

I checked the cell and difference arguments in Fukshansky's notes, printed pages 10–11.
The cited proofs concern existence on the unit lattice, and C917 v156 supplies the averaging argument retaining all differences.
I used the recorded Smyth and Kronecker inputs at their stated scopes and the accepted direct Claims, including the accepted list and monomial estimates behind C984 v5.
I found no unresolved source issue for these uses.
I did not re-audit the original proofs of those external theorems, the full chains behind the cited Claims or their unrelated computations.
This review covers the intermediate result only.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Count](../../claims/Yin_C_G0986_v1.md#count) | All windows, the lattice lower bound and both sufficient criteria on shrinking records. |
| [Finding](#finding) | [Matches](../../claims/Yin_C_G0986_v1.md#matches) | Arbitrary feasible offsets, the fixed radius limit and the two independent functionals. |
| [Finding](#finding) | [Denominator](../../claims/Yin_C_G0986_v1.md#denominator) | Every length at least twice the degree, the primitive normal and the rational trace comparison. |
| [Finding](#finding) | [Salem family](../../claims/Yin_C_G0986_v1.md#salem) | Progression, conjugates, discriminant and full count for each fixed energy constant. |
| [Finding](#finding) | [Shortening](../../claims/Yin_C_G0986_v1.md#shortening) | Common interval, injectivity, early block and uniform grouping cost. |
| [Finding](#finding) | [Division](../../claims/Yin_C_G0986_v1.md#division) | All coefficient ranges in (4), uniqueness, divisibility and squared norm. |
| [Finding](#finding) | [Orthogonal lengths](../../claims/Yin_C_G0986_v1.md#pivots) | Integral basis, reflection, shifted Gaussian sum and uniform cost. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G0986_v1.md#failure) | Both alphabets in (5), energies, ranks, growth rates and pair counts. |
| [Finding](#finding) | [Remaining implication](../../claims/Yin_C_G0986_v1.md#gap) | Conditional translated lattice criterion and limits of the method. |
| [Finding](#finding) | [Question](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted domain and total measure convention only. |
| [Finding](#finding) | [Gram bound](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | All conjugates, discriminant and finite estimate (2). |
| [Finding](#finding) | [Translation](../../claims/Yin_C_G0917_v156.md#fiber) | Fundamental cell averaging and the distinct differences. |
| [Finding](#finding) | [Fukshansky](../literature/Fuk19/readme.md#edition) | Attribution for the proofs of Theorems 1.3.1 and 1.3.2. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0933_v35.md#records) | Strict minima, reciprocity and norm descent under every positive power. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold for a nonzero algebraic integer other than one. |
| [Finding](#finding) | [Permutations](../../claims/Yin_C_G0933_v191.md#matching) | Comparison with multiplicities in two full blocks modulo one. |
| [Finding](#finding) | [Rational orbit](../../claims/Yin_C_G0984_v5.md#statement) | Irreducible reciprocal input and the domain of the simultaneous inequalities. |
| [Finding](#finding) | [Denominator construction](../../claims/Yin_C_G0984_v5.md#approximation) | Exact prime power retained by trace substitution. |
| [Finding](#finding) | [Signed group](../../claims/Yin_C_G0984_v5.md#group) | Transitivity and irreducibility for the rational orbit. |
| [Finding](#finding) | [Norm comparison](../../claims/Yin_C_G0984_v5.md#norms) | Signed averaging and the large ranges of the cited bounds. |
| [Finding](#finding) | [Small supports](../../claims/Yin_C_G0984_v5.md#transfer) | Remaining support sizes in the norm comparison. |
| [Finding](#finding) | [Rational trace](../../claims/Yin_C_G0985_v5.md#statement) | Matrix product and endpoint parameter conditions. |
| [Finding](#finding) | [Integral output](../../claims/Yin_C_G0985_v5.md#test) | Comparison with the rational test and its denominator qualifications. |
| [Finding](#finding) | [Salem factor](../../claims/Yin_C_G0248_v1.md#excess-three-family) | Factorization, root interval, limit and degrees of powers. |
| [Finding](#finding) | [Cyclotomic factors](../../claims/Yin_C_G0248_v1.md#family-cyclotomic-factors) | All five residue exclusions on the progression. |
| [Finding](#finding) | [Kronecker](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Measure one for the residual monic factors with unit constant term. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0933_v66.md#gram) | Monic minimization and reflection with multiplicities, applied up to sign. |
| [Finding](#finding) | [Determinant comparison](../../strategies/Yin_S_G0034.md#volumes) | Only the direction of the proposed Gram estimate. |
