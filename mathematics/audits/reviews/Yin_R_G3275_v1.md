---
author: Yin
---

# Independent review of integer completion across a long free interval

## Finding

I found no mathematical gap in (1), the common divisor requirement or (2) of [C1025 v4](../../claims/Yin_C_G1025_v4.md#statement).
The construction works in the original window for every feasible real input, with arbitrary prescribed integers satisfying the stated nontriviality condition.
This finding covers the intermediate claim only and makes no Task decision.

I performed this review at 2027-01-01T10:27 UTC as an isolated Codex agent for Sheng Yin, the record author, with no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1025_v4.md` at SHA-256 `BC98B5ABCF2846E225F419E167D6B8B9508B8EA190A3B8199565D2E38320F724`.
The digest identifies the candidate bytes alone.
I formed my initial findings from the candidate and the relevant mathematical arguments and formulas with assessment histories withheld.
I then compared the input decisions, review evidence and source records with the uses below.
I received no proof development discussion or author defense.

### Growth in the length of the list

At shift index \(i\), subtraction of the preceding span gives exactly all \(UQ\) with \(Q\) real monic of degree \(i\).
The normalized integral of \(e^{i(j-k)\theta}\) over the circle equals the Kronecker delta, so the quadratic mean is the coefficient norm.
The logarithmic mean gives the lower bound \(e^{m(U)+m(Q)}\ge e^{m(U)}\), also for zeros at the origin or on the circle.
Multiplication of a minimizer by \(X\) is admissible at the next index and preserves the norm.
Thus the logarithms of the distances decrease weakly and are bounded below by \(m(U)\).

For \(u=s-h>0\), two increasing column indices in a linear multiplication matrix must use increasing distinct row indices in any nonzero determinant term.
This gives at most one term for each minor of size \(u\), bounded by \(\max(1,|z_i|)^u\) even for a repeated or zero root.
At intermediate length \(u+i\) there are \(\binom{u+i}{i}\) choices of rows.
In the Gram determinant the final \(\binom{s}{h}\) squared absolute minors contribute a square root of this count to the volume bound.
The total power of \(s\) is at most \(h/2+\sum_{i=1}^{h-1}i=h^2/2\), and the root factors give \(e^{u m(U)}\).
This verifies (3), including \(u=0\) by the empty volume convention.
Each of the next \(t\) increments lies between \(m(U)\) and the preceding average \(b_s(U)/(s-h)\) for \(s>h\), proving (4) also at \(t=0\).

### The projected volume and the shift

Take \(0<g<d\), \(h=d+g\) and \(s\ge L\).
The map \(PH\mapsto H\bmod C\) is well defined by injectivity of multiplication by \(P\) and is onto since \(s-d\ge g\).
Its kernel is \(B\mathbb R[X]_{<s-h}\), of dimension \(s-h\).
The orthogonal complement inside \(P\mathbb R[X]_{<s-d}\) maps bijectively to the remainder space, giving the Euclidean minimum in \(q_s\).

In the domain of multiplication by \(P\), the listed basis has successive degrees zero through \(s-d-1\) and unit diagonal.
Its image therefore has volume \(V_s(P)\).
Subtracting kernel components from the first \(g\) columns preserves this volume and leaves two orthogonal groups.
Their volumes are \(D_s\) and \(V_s(B)\), so (5) has the stated orientation.

Let \(A\) be multiplication by \(X^a\) modulo \(C\).
The companion determinant has modulus one since \(|C(0)|=1\), hence \(A\) is invertible with absolute determinant one in the fixed monomial basis.
An \(L\)-minimizer shifted by \(a\) fits in \(N\), so \(q_N(Av)\le q_L(v)\).
A \(q_L\)-orthonormal basis has coordinate volume \(1/D_L\), and its image has \(q_N\)-volume \(D_N/D_L\).
Taking its first vector to be \(v/q_L(v)\) for \(v\ne0\) bounds this volume above by \(q_N(Av)/q_L(v)\), since the other image lengths are at most one.
The inequality for zero follows directly.
With \(t=a+b\), the upper bound in (4) for \(B\) and the lower bound for \(P\) cancel the terms \(t\mu\) because all roots of \(C\) have modulus one.
The remainder is at most \(th^2\log L/(2(L-h))\le E\).
This argument works on all \(g\) coordinates with multiplicities.

### Correction and integer rounding

For \(F=PQ\) we have \(\deg Q<N-d\), so \(q_N(Q\bmod C)\le\|F\|_2\).
Use \(v=A^{-1}(Q\bmod C)\) in (6) and take an \(L\)-minimizer \(H\).
Then \(Q-X^aH\) vanishes modulo \(C\), and \(\deg(PH)<L\) places the whole correction in indices \(a,\ldots,a+L-1\).
The triangle inequality gives the factor \(1+e^E\) for the real multiple of \(B\).
For \(C=1\) the correction is zero and \(h=d\).

The hypotheses on \(P\) and \(L\) match C986 v25, and \(T=d^2>2\sqrt2\,e^2d\) for sufficiently large \(d\).
The initial short multiple forces \(C\) to divide its cofactor at every selection, whence \(g<d\).
For \(j=L-h\) and remaining cofactor degree \(k<d\), the width \(r=j-2k\ge L-4d\) is positive.
The width estimate costs a factor at most two on the cyclotomic tests uniformly since \(d^3\log L/L=o(1)\).
For the other factors the negative term \(-(r-1)/(16d^3)\) dominates \(h\log 2+\mu\), and removing the initial monomial excludes the factor \(X\).
The finite basis theorem applies at equality \(j=r+2k\), including \(k=0\) with the empty test omitted.
It gives the required full integral basis at length \(L\) with norms at most \(4L\sqrt d\,d^2\).

Apply C1025 v3 with divisor \(B\), nominal degree \(W=N-1\) and quotient length \(N-h\ge a+b\).
The low pivot \(B(0)=\pm1\) and the reversed pivot \(1\) force disjoint integral quotient blocks, even when high coefficients vanish.
Filling the free positions yields \(G\) without any squarefreeness condition on \(B\).
Removing \(X^a\) from \(F'-G\) leaves a list of length \(L\) divisible by \(B\) because \(X\) is a unit modulo \(B\).
The integral basis spans the real space of such multiples of dimension \(L-h\) since it spans all the fitting shifts of \(B\).

For fractional part \(\theta_i\) the rounding error has mean zero and variance \(\theta_i(1-\theta_i)\le1/4\).
Independence kills the off-diagonal terms even for a nonorthogonal basis.
The expected squared norm is at most \(4(L-h)L^2d^5\le4L^4\).
Some outcome has norm at most \(2L^2\), and shifting it into the same middle interval preserves both prescribed blocks.
The rounded sum added to \(G\) is integral and divisible by \(B\), proving (1).

### Minima and range of comparison

Feasibility and compact norm sublevels in the closed feasible sets give minima, and a nonzero prescribed integer bounds every real minimum below by one.
For \(a+b\le L/d^2\) we have \(E\le 2L\log L/(L-2d)\le3\log L\) since \(L\ge6d\) for large \(d\).
Hence \(1+L^3+2L^2\le2L^3\) bounds the Euclidean ratio.
For \(p=1\) the factor \(\sqrt N\) enters on the integer side of the norm comparison, and for \(p=\infty\) it enters on the real side.
Thus \(2L^3\sqrt{2L}\le L^4\) for \(L\ge8\), while inclusion gives the lower bound in (2).
The example has \(a+b=2d^3=L/d^2\), and \(4\log L=O(\log d)\) under the stated polynomial upper bound.

For fixed positive end proportions with sum less than one, \(N/L\) is fixed, so the bound in (6) costs \(O(d^2\log L)\) in the logarithm.
This comparison requires control of \((a+b)/L\).
Irreducibility in characteristic zero gives squarefreeness of \(P\) for the comparison with v3.
Its maximum norm loss is \(O(\sqrt d\log(2d))\), and its sum norm loss is \(O(\sqrt d\log(2d\max(d,a,b)))\).
The estimate in (1) imposes no upper bound on the cost of the initial real completion.

### Source evidence and limits

I checked the probability normalization in Den09 v1, Section 1, through the local source record.
After removal of any monomial at zero, Hay59, Part I, Section 1.2, formula (1.2), adds the interior zero terms to the logarithm of the absolute constant term.
For leading coefficient \(c\) and roots \(\alpha_i\) counted with multiplicity, the result is \(\log|c|+\sum_i\log\max(1,|\alpha_i|)\).
The recorded boundary argument permits logarithmic singularities on the circle.
The full period in the definition at the top of Sha23, page 97, gives the finite orthogonality identity used above.
The conflicting limits below (8.1) would already fail on a constant.

The candidate digests recorded in R2743 and in R3268 and R3269 match the respective C986 v25 and C1025 v3 bodies up to the final newline before the blank separator introducing their assessment histories.
I used these reviews at the fixed interfaces below and checked the applications directly.
I relied on the recorded source inspections and undertook no new audit of the original external proofs.
The estimates compare coefficient costs and leave the uniform lower bound for positive total logarithmic Mahler measure unresolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1025 v4 motivation](../../claims/Yin_C_G1025_v4.md#origin) | I checked the roles of the earlier estimate and the additional cyclotomic factor. |
| [Finding](#finding) | [C1025 v4 statement](../../claims/Yin_C_G1025_v4.md#statement) | I checked the polynomial class, total measure, window, prescriptions, all three norms and both conclusions. |
| [Finding](#finding) | [C1025 v4 growth](../../claims/Yin_C_G1025_v4.md#growth) | I checked the distances, minor counts, empty volume and both increment bounds in (3) and (4). |
| [Finding](#finding) | [C1025 v4 quotient](../../claims/Yin_C_G1025_v4.md#quotient) | I checked the kernel, projected volumes, determinant between the two metrics and the uniform bound in (5) and (6). |
| [Finding](#finding) | [C1025 v4 correction](../../claims/Yin_C_G1025_v4.md#correction) | I checked the inverse shift, the full and middle representatives, divisibility and both ends, including the trivial cofactor. |
| [Finding](#finding) | [C1025 v4 rounding](../../claims/Yin_C_G1025_v4.md#basis) | I checked feasibility, the real span, independent rounding and the error in the original interval. |
| [Finding](#finding) | [C1025 v4 scope](../../claims/Yin_C_G1025_v4.md#scope) | I checked attainment, ratios, the threshold example and the dependence on the end proportions. |
| [Finding](#finding) | [C986 v25 statement](../../claims/Yin_C_G0986_v25.md#statement) | I checked the threshold, the common product with multiplicities and the basis at the given length. |
| [Finding](#finding) | [C986 v25 selection](../../claims/Yin_C_G0986_v25.md#selection) | I checked how the short initial cofactor bounds the added degree through repeated choices. |
| [Finding](#finding) | [C986 v25 width](../../claims/Yin_C_G0986_v25.md#length) | I checked the shift distances, multiplication by linear factors and the uniform shortening used for the basis. |
| [Finding](#finding) | [C986 v25 basis](../../claims/Yin_C_G0986_v25.md#basis) | I checked the tests on remaining factors and the norm and rank of the integral basis. |
| [Finding](#finding) | [C986 v17 finite basis theorem](../../claims/Yin_C_G0986_v17.md#statement) | I checked the input polynomial, cofactor, leading coefficient in the tests and the endpoint in (1). |
| [Finding](#finding) | [C986 v17 starting cofactor](../../claims/Yin_C_G0986_v17.md#finite) | I checked the degree and norm in (5) used in selection. |
| [Finding](#finding) | [C986 v19 other factors](../../claims/Yin_C_G0986_v19.md#other) | I checked (4) and (5) for the noncyclotomic factors remaining in C986 v25. |
| [Finding](#finding) | [C1025 v3 statement](../../claims/Yin_C_G1025_v3.md#statement) | I checked the feasibility parameters and the distinct logarithmic comparisons in (4). |
| [Finding](#finding) | [C1025 v3 division](../../claims/Yin_C_G1025_v3.md#division) | I checked both integral recursions at nominal degree and the disjoint quotient blocks for the larger divisor. |
| [Finding](#finding) | [Den09 U001 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability measure and natural logarithms in Section 1 of the preprint. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient, multiplicities and removal of zero roots. |
| [Finding](#finding) | [Hay59 U001 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered identity (1.2) and the treatment of boundary zeros on printed pages 3–4. |
| [Finding](#finding) | [Sha23 Fourier convention](../literature/Sha23/readme.md#fourier-scope) | I checked the full circle at the top of page 97 for finite sums. |
| [Finding](#finding) | [R1835 v1 on Sha23](Yin_R_G1835_v1.md#source-completeness-and-prior-evidence) | I checked the recorded sign and the warning about the limits below (8.1). |
| [Finding](#finding) | [C986 v25 decision](../../claims/Yin_C_G0986_v25.md#decision-selection) | I checked the selection of the width and basis arguments and R2743. |
| [Finding](#finding) | [R2743 v1](Yin_R_G2743_v1.md#finding) | I checked the independent evidence for termination, uniform width comparison and the basis at the same length. |
| [Finding](#finding) | [C1025 v3 decision](../../claims/Yin_C_G1025_v3.md#decision-cost-of-two-integer-blocks) | I checked the selection of the division argument and the two norm estimates. |
| [Finding](#finding) | [R3268 v1](Yin_R_G3268_v1.md#finding) | I checked the independent evidence for the integral pivots and uniform cost bounds in v3. |
| [Finding](#finding) | [R3269 v1](Yin_R_G3269_v1.md#finding) | I checked the independent evidence for the quotient lengths and the scope of the comparison in v3. |
