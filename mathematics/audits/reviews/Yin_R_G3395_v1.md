---
author: Yin
---

# Simultaneous integral interpolation in C1036 v4

## Finding

I found no gap in the full argument for (1)–(3), the common choice of precision, the multiplication of values on the orbit or the consequences for shrinking records and the unit torus.
The conclusion allows the precision to vary and leaves the estimate at precision one open.
This is an intermediate proof review with no Task verdict.

I completed this review at 2027-01-01T17:48 UTC for Sheng Yin, the record author.
I worked as an isolated Codex reviewer with no role in proof development or repair.
I checked the entire 15,602-byte working file `mathematics/claims/Yin_C_G1036_v4.md` with SHA-256 `0344CF2A00F11EF974057DE163DAA1F358193D3BEBCCBEF82EEEB77D9886C90C`.
I received the fixed input, the mathematical objective and the requested checks without proposer dialogue or defenses.
I formed my first findings from the candidate and the cited mathematical passages with assessment histories excluded.
I then checked the relevant source evidence, the fixed record decision and the corresponding part of R1890.

### Evaluation and the coefficient module

Both projections of the orbit are surjective with constant fiber sizes by transitivity.
Counting the same pairs gives \(m\) in each direction and \(1\le m\le d\).
Interpolation first in the \(m\) second arguments above each first argument and then in the \(d\) first arguments proves injectivity for the square matrix \(V\).
Squarefree reduction of the monic polynomial preserves those distinctions, so \(V\) and its inverse are integral at every selected prime.
Row permutation fixes the squared determinant, and integrality gives \(D\in\mathbb Z_{>0}\).
For \(F\in\mathcal B\) with rational coefficients a single zero propagates to every row, so injectivity forces \(F=0\).
Thus a nonzero integral representative has nonzero integral orbit product.

For an equivariant tuple the same row permutation on both sides of the system fixes the unique solution, giving rational coordinates.
Testing these rational coordinates at one chosen place over each prime suffices, and at \(q\nmid D\) the inverse matrix is integral by cofactors.
At \(q\mid D\) cofactors give a possible loss of \(v_q(D)/2\), including fractional losses.
Applying \(V^{-1}\) to \(z-\mathbf 1\) under (4) leaves valuation at least \(v_q(D)/2\) in each coordinate, and the constant tuple has integral coordinates.
This checks membership in the specified coefficient module even when integral values alone would be insufficient.

### The exact local index

The columns defining \(M\) are equivariant before applying \(V^{-1}\), so \(M\) has rational entries integral at \(p\).
Frobenius permutes the \(d\) distinct residues and its \(d!\)-th iterate fixes their differences of the form \(\bar x_j-\bar x_i^p\).
The powers in the proof send the entries on \(J_p\) to zero in the limit, including entries that vanish exactly.
For a unit, the first exponent \(p^{d!}-1\) gives residue one.
Starting from finite positive error valuation \(b\), each subsequent powering increases the valuation by at least \(\min(1,(p-1)b)>0\) until the error vanishes or its order tends to infinity.
This includes \(p=2\).
The limit selects precisely \(J_p\) after subtraction from the identity.
Completeness of \(\mathbb Q_p\) puts the limiting projector in \(M_n(\mathbb Z_p)\), and its displayed diagonalization gives rank \(l_p\).

Lifting the complementary residue bases through the two projectors gives a matrix of unit determinant, with exactly \(l_p\) image columns by the rank.
Since \(VA_pa=\operatorname{diag}(\mathbf 1_{J_p})Va\), integrality of both changes of coordinates makes the condition precisely divisibility of those \(l_p\) coordinates by \(p^t\).
Integer vectors cover every residue vector in the lifted basis, giving index \(p^{t l_p}\).
This includes index one for \(t=0\) or \(J_p=\varnothing\) and index \(p^{tn}\) for the full orbit.
For \(d=1\), even for \(P=X\), the matrix is \((1)\) and the graph is full.

As a check, take the diagonal orbit for \(X^3-2\), irreducible by the rational root test.
At \(5,7,31\) the reductions are squarefree and the graph sizes are respectively \(1,0,3\).
Cubing permutes the residues at \(5\), the cubes at \(7\) are \(0,\pm1\), and \(4,7,20\) are the three roots at \(31\).
At \(t=0\) the box difference \(X\) has \(h=2\) and three surplus valuations \(1/3\) at the ramified auxiliary prime \(2\).

### Finite records and quotients

For \(n\mid t\) write \(C=C_{p,t}\).
The box contains \((C+1)^n>C^n=p^{t l_p}\) points, so a nonzero difference has length at most \(nC\).
The root bound and \(d+m-2\le2d\) give \(|z_{p,t,\lambda}|/C\le A\).
The normalized moduli have product \(h\), a positive integer by the local condition and \(C^n=p^{t l_p}\).
Hence \(h\le A^n\le M_0\) and each modulus is at least \(A^{1-n}\ge M_0^{-1}\).

At any \(q\) the nonnegative surpluses sum to \(k=v_q(h)\), including when \(q=p\).
The monic polynomial formed from all orbit values has integral coefficients by invariance and integrality, even with repeated values.
At a nonzero root the minimum term valuation must occur twice, so the valuation has denominator at most the difference of the two exponents in absolute value, hence at most \(n\).
The integer subtracted in the surplus preserves this bound.
For each entry the possibilities in \([0,k]\) number at most \(1+k\sum_{b=1}^n b\le1+n^2k\le(1+n^2)^k\).
This gives a single choice outside the divisors of \(h\).
For fixed \(h\), multiplying over entries and using \(\sum_q v_q(h)\le\log_2 M_0\) gives the claimed exponent \(n\log_2 M_0\).
There are at most \(M_0\) choices of \(h\) and at most \((DM_0)^n\) coefficient classes for each.

Matching every surplus leaves exactly the prescribed difference of orders in each quotient.
At \(q\mid D\) we have \(p\ne q\), so the denominator order is at most \(k\).
Equal coefficient classes modulo the common \(Dh\) give order at least \(v_q(D)+k\) for the difference of values, proving (4) after division.
This works also when \(q\mid h\) and when the denominator order is fractional.
Products preserve (4), which permits interpolation of each product directly without a closure assumption on the coefficient module.

### The number of precisions and simultaneous choice

The range of each real coordinate meets at most \(2+4A/\eta\) grid intervals, and each square has diameter \(\eta/\sqrt 2\).
The \(n\) complex values therefore cost at most \((2+4A/\eta)^{2n}\) choices per prime.
Matching squares and dividing by a normalized modulus at least \(M_0^{-1}\) gives relative error at most \(M_0\eta=\epsilon/(4rH)\).

Write \(a=\log A=\log(2n)+2d\mu\).
Successively removing projections onto earlier rows preserves absolute determinant and gives orthogonal rows of lengths at most \(A\), with determinant zero in the dependent case.
Thus \(D\le A^{2n}\), and cofactors give \(H\le1+n^2 A^{n-1}\), with empty minor one for \(n=1\).
Consequently \(\log D,\log H,\log M_0=O(na)\), allowing for the ceiling of \(A^n\).
The grid contributes \(O(n^2a+n\log(2r/\epsilon))\) to the logarithm per prime since \(4A/\eta=16ArHM_0/\epsilon\).
The surplus count contributes \(O(n^2a\log(2n))\), and the integer and coefficient records contribute \(O(n^2a)\).
Multiplication over the \(r\) primes and the final ceiling, which costs at most \(\log 2\) in the logarithm, give (1) with an absolute constant independent of the prime sizes.

Recording all primes together forces a single collision in any \(B+1\) allowed starting precisions before a subset is chosen.
For \(s=t-t'>0\), divisibility by \(n\) gives integral \(C_s(T)=\prod_{p\in T} C_{p,s}\).
Every subset product is nonzero and equivariant with exactly the required finite orders.
The empty product gives one, and disjoint unions multiply on the orbit.
Expanding a product of at most \(r\) normalized factors bounds its deviation from one by \(e^{\epsilon/(4H)}-1\le\epsilon/(2H)\).
The inverse matrix sends this maximum error to coefficient length at most \((H-1)\epsilon/(2H)\), proving (2).
Spacing by \(n\) from zero gives \(s\le nB\).
Arbitrarily large spacings divisible by both \(n\) and the prescribed integer force the asserted large multiples with a separate size range.

### The comparison and its limits

For every positive integer \(s\) an admissible constant exists and the positive integer lengths have a minimum.
The log modulus of the nonzero orbit product lies between \(nW_s(T)\) and \(n\log\|F\|_1+m(d+m-2)\mu\) by divisibility and the two projection counts.
Dividing by \(n=dm\) gives the lower bound in (3), and (2) gives the upper bound by the triangle inequality.
A strict record in (9) is monic and irreducible since a proper factorization would give a lower-degree positive competitor by additivity and nonnegativity.
The maximum absolute error is bounded by \(\max(2\mu,\log(1+\epsilon))\) independently of the orbit and prime set, so it tends to zero when \(\mu,\epsilon\to0\).
On the unit torus the normalized modulus lies in \([1-\epsilon,1+\epsilon]\) by (2).
Taking logarithms is legitimate and excludes a fixed logarithmic saving for these representatives as \(\epsilon\to0\).

### Source evidence and scope

The local source evidence supports the cited uses.
I checked the Haar probability and natural logarithm conventions recorded for Den09 arXiv v1, Section 1, pages 1–2.
After removing zeros at the origin, Hay59, Part I, (1.2), pages 3–4 applies at radius one with nonzero center value.
Adding the interior corrections to the center logarithm gives the root formula with the leading coefficient and multiplicities, including integrable boundary zeros with zero correction.
This uses the centered formula and the boundary argument recorded for the TIFR edition and avoids the defective general display.
The root sum is the deduction in the Den09 unit and uses no normalized height assertion.
Mil22 in the 2022 book pagination supplies the finite Galois and fixed field properties in Theorem 3.10 and the conjugate orbit description in Remark 3.14 for the characteristic zero splitting field.
The valuation calculations use the chosen embeddings directly.
I relied on the cited local source inspections and checked applicability without independently auditing the original books or paper.

I checked the strict minimum argument in C933 v35 directly.
Its first 27,255 bytes match the pre-assessment SHA-256 recorded by R1890, whose finding binds the records section.
Only the definition and the lower-degree factor argument enter here.
The later reciprocity and power assertions play no role.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1036_v4.md#origin) | I checked how the stated interpolation question restricts the precision and the desired simultaneous choice. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1036_v4.md#statement) | I checked the hypotheses, order of quantifiers, degree ranges and conclusions (1)–(3). |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_G1036_v4.md#matrix) | I checked the two interpolation steps, descent and integrality at the determinant primes. |
| [Finding](#finding) | [Local index](../../claims/Yin_C_G1036_v4.md#single) | I checked the projector limit, ranks, index for all starting precisions and box bounds. |
| [Finding](#finding) | [Finite records](../../claims/Yin_C_G1036_v4.md#finite) | I checked the fractional orders, counts, cancellation and congruences for products. |
| [Finding](#finding) | [Complex records](../../claims/Yin_C_G1036_v4.md#infinite) | I checked the grid, determinant bounds, total count, common collision and coefficient estimate. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G1036_v4.md#comparison) | I checked both length bounds, the uniform limit and the torus restriction. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minima in (9) and the irreducibility argument used for the limit. |
| [Finding](#finding) | [Record decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked that the selected decision includes the strict degree minima used here. |
| [Finding](#finding) | [Circle measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability measure and total natural logarithm convention. |
| [Finding](#finding) | [Root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and zeros at the origin or on the circle. |
| [Finding](#finding) | [Den09 inspection](../literature/Den09/Yin_U001.md#source-and-inspection) | I checked the arXiv v1 identification and the scope of the normalization evidence. |
| [Finding](#finding) | [Centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the sign and multiplicity of the interior corrections and the treatment of boundary zeros. |
| [Finding](#finding) | [Splitting field](../literature/Mil22/readme.md#finite-splitting-field) | I checked the fixed field and root transitivity for the monic irreducible input over the rationals. |
| [Finding](#finding) | [Mil22 edition](../literature/Mil22/readme.md#editions) | I checked the 2022 book pagination for the cited statements. |
| [Finding](#finding) | [Record review](Yin_R_G1890_v1.md#finding) | I checked the matching proof bytes, relationship and coverage of the lower-degree comparison. |
| [Finding](#finding) | [Hay59 edition](../literature/Hay59/readme.md#edition) | I checked the identification and page correspondence of the electronic TIFR text. |
