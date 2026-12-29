---
author: Yin
---

# Independent review of approximation by complete fibers at unrelated targets

<a id="finding"></a>
## The mean height, the local errors and the presentation over the given field

At 2026-12-29T11:22 UTC I found no mathematical gap in (1)–(3) or the bound for \(\mathcal E\) in [C975 v5](../../claims/Yin_C_G0975_v5.md#statement).
I checked the full statement and argument at SHA-256 digest DC0D48C9ABBBF8BA4C94FEE4E1FD32495731AB406EDF181C4782462913325273 before assessment.
Sheng Yin is the human record author.
I worked in a separate isolated agent context and took no part in developing the proof.
I reported my first findings from the candidate and the mathematical portions of its inputs before consulting assessment histories, prior findings or source records.
I received no drafts, development discussion or author defenses.

The estimates hold for every number field, every positive number of variables and every nonconstant quotient of nonzero Laurent polynomials, with common factors allowed.
The targets may be any \(n\ge2\) distinct nonzero algebraic numbers with sufficiently small \(\tau\).
Only (2) and the corresponding \(L\epsilon\) bound for \(\mathcal E\) require the stated threshold on \(\min(M,T)\).
The result concerns complete fibers with multiplicities and gives no control of their remaining factors from the cost of a selected factor alone.
This is an intermediate proof review with no Task verdict.

### Weights, signs and deletion

The local degree \(ef\) over \(p\) cancels the \(1/e\) in the normalized valuation and leaves \(f\log p\) per unit of ideal order.
The weights thus agree with the prime ideal convention of C904, and grouping the embeddings and local degrees above each place preserves all heights on adjoining the targets.
The Gauss norm is multiplicative by reduction, also for Laurent polynomials.
In one variable the leading coefficient cancels by the product formula after splitting, covering constant fibers and drops in degree.
Powers of the variable contribute zero.
The logarithms of each nonzero polynomial and of the row maximum are integrable by the scaled sublevel bound of C904 v276.
In particular the common zeros do not affect (4).

Expanding the negative logarithm of each distance and averaging over the targets gives \(T+\overline h-M\) after integration and summation over the places.
For distinct targets the product formula cancels the squared product of their differences, leaving \(2(n-1)\sum_i h(y_i)\) in the ordered pair energy.
The local inequalities behind (3), (7) and (8) of C975 v1 use no orbit condition.
The finite inequality permits the Gauss field and the complex bounds are uniform in the projective point, including infinity.
Ordering ties by index gives a measurable deletion of exactly \(k\) indices even at equal distances.
Since \(\log(2/\tau)\le\log(2n)\), one has \(n\lambda\ge\sqrt n\) and eventually \(\lambda\le k/n\le2\lambda<1\).
Dividing by \(n\), the retained sums have total positive part \(O(\tau/\lambda)\).
For the full sums the total negative part is bounded by
\[
 O\left(\tau/\lambda+\lambda\log(1/\tau)+1/n+(1+\lambda)\sqrt{\tau}\right)
 =O(\epsilon)
\]
using radius \(\sqrt\tau\) and parameter \(n\lambda\).
This proves (1) since \(\overline h\le\tau\).
Neither product estimate uses a constant term hypothesis.

### The deleted indices

Changing the presentation multiplies both rows by one nonzero rational function, which cancels in the distance outside a null set at infinity and identically in the Gauss field.
Independence gives a nonzero coefficient minor \(\Delta\).
Replacing one row or the other by \(A-y_iB\) gives minors \(\Delta\) and \(-y_i\Delta\).
At a finite place this bounds \(\max(1,|y_i|_v)|\Delta|_v\) by \(C_v\|A-y_i B\|_v\).
At infinity the triangle inequality costs a factor two, giving the coefficient bound \(C_\sigma e^{-J_\sigma}\) for the normalized \(Q_i\).
Summing the nonnegative local allowances cancels the minor and leaves exactly \(2h_{\rm coeff}(A,B)+\log 2\).

On each translated separating circle the chosen coefficient changes only by a phase.
For \(q\ge2\) surviving terms, the measurable-set inequality of BS13 gives relative measure at most \(A_0e^{-u/(q-1)}\) for the sublevel event, with \(A_0\) absolute.
Indeed the supremum on the whole interval bounds the coefficient from above, and all frequencies are purely imaginary, even for Laurent powers.
The one-term event is empty.
Since \(q\le s\), averaging the translated circles gives (6).
For \(\beta=k/n\), integration against the deleted event costs at most \(s\beta(1+\log(A_0/\beta))\) after taking \(A_0\ge1\).
This uses only the two bounds on the measure of the intersection.
The allowance for the minor is multiplied by exactly \(\beta\) at each place, and the extra complex term costs \(\beta\log s\).
Combining these estimates with the two signs above gives (3) because \(\lambda\log(2/\lambda)\ll\epsilon\).
The absolute value in \(\mathcal E\) is taken after averaging over the indices.

### Closing the estimate on a smaller circle

After a common monomial shift at least one constant term is nonzero.
Interchanging the rows and inverting the targets scales each fiber by \(-1/y_i\), preserving its height and the target height.
Normalizing the first row at zero leaves at most one target with zero fiber constant.
As \(\tau\to0\), necessarily \(n\to\infty\), so the remaining list still has at least two members and \(\tau'\le n\tau/(n-1)\).
Under \(M\le a_0\log\log(1/\tau)\), one has \(M/(n-1)=o(1)\) since \(\log\log(1/\tau)\le\log\log n\) for small \(\tau\).
Thus \(M'\le M+o(1)\) and C975 v4 (2) gives \(H(1/b)\le M+o(1)\).
The continuous nonincreasing mean \(H\) includes all common factors.

If \(T>M+2\), the intermediate value \(H(t)=M+2\) occurs strictly between the two depths.
For \(d=\lfloor1/t\rfloor+1\), the cost in C975 v3 is at most \(M+3\), giving the asserted \(L_0\) for the sum of term count and coefficient height.
The support begins at zero and appending \(d\) produces at most \(L_0\) gaps.
Truncation before the right endpoint \(v\) retains \(A(0)=1\), cannot increase any coefficient maximum and preserves agreement modulo \(z^v\).
In the nonidentity case \(J\ge v\) and the preceding endpoint satisfies \(u\le v-d/L_0\le (1-1/L_0)J\).
At \(x=\min(t,1/J)\) both depth restrictions of C975 v4 hold, and \(Jx\ge1/L_0\) because \(dt\ge1\).
This also permits a zero second row before exact agreement.

Writing \(X=\log(1/\tau)\), the choice \(a_0C_0<1/2\) gives \(\log L_0=O(\sqrt X)\).
The support count times \(\lambda'\) tends uniformly to zero, meeting the smallness hypothesis of C975 v4 (1).
The function \(z\log(2/z)\) increases near zero, so the bound \(\lambda'\ll\lambda\) suffices even if the discarded target accounted for most of the height.
The error in that application is \(O(L_0\lambda(1+M+\log L_0+X))=o(1)\), contradicting \(H(x)\ge M+2\).
Exact agreement forces \(B\ne0\) and permits (3) for the full list, including any discarded target.
Then \(|T-M|\le\mathcal E+\overline h=O(L_0\epsilon+\tau)=o(1)\), also a contradiction.

### Specialization and the final quantifiers

For each fixed input every nonzero exponent difference eventually survives the substitution, preserving independence and finite maxima.
The same polynomial test for each nontrivial character gives weak convergence for every fixed continuous truncation.
For each embedded polynomial of largest coefficient modulus \(c>0\), the lower tail below \(\log c-u\) is \(O(e^{-u/S})\) uniformly on the separating circles and on the torus.
One row suffices for the joint lower tail.
Integrating these bounds removes the truncation before varying the input, with only finitely many embeddings and fibers involved.
Thus both heights converge, and the factor of two in the threshold supplies slack even at its endpoint.

When \(m_0=M\) this gives \(T\le m_0+2\), and when \(m_0=T\) that bound already holds.
Applying C904 v284 to the original pair at this ceiling gives both size bounds over the original \(K\), independently of the fields used for the targets and of the exponents.
Increasing \(C\) absorbs their sum and the constants in (3) and (4), since \(\lambda,\tau\le\epsilon\).
Decreasing \(a\) last ensures \(aC<1/2\), hence \(\log L=o(X)\) and the claimed rate.

### Inputs and source scope

I checked the selected proved decisions and the applicable independent review bindings for the cited Claim versions.
Their mathematical bodies through the last prose newline match the corresponding review digests for C975 v1–v4, C345 v995 and C904 v284, v285 and v290.
For C904 v276 I recovered the R2209 digest by excluding the two later attribution sentences and checked the sublevel estimate in the current text.
The estimates for a full orbit of algebraic units over the rationals and for a reciprocal source supply comparisons only.
I used the recorded BGH21 normalization and the accepted statement of BS13, Theorem 2.1, at their inspected scopes.
For the single and maximum integrals the specialization is a case of Boyd–Lawton and Issa–Lalín as recorded in [IL13](../literature/IL13/readme.md#specialization).
Clearing negative powers by monomial shifts preserves the integrals, and in dimension at least two the shortest nonzero integral relation tends to infinity by the character test on every finite box.
In dimension one the substitution is the identity.
This attribution supplies no additional premise for the local convergence proof.
I found no unresolved source issue for these uses.
I did not reopen the publications, audit the original external proofs or repeat the full reviews of the transitive dependencies.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Complete fibers](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Complete fibers](#finding) | [C975 v5 statement](../../claims/Yin_C_G0975_v5.md#statement) | All quantifiers, normalizations, common factors, (1)–(3), local absolute error and the asymptotic range. |
| [Complete fibers](#finding) | [C975 v5 boundary](../../claims/Yin_C_G0975_v5.md#boundary) | Both signs, deletion, invariance, the two minor bounds, (4)–(6) and integration on the product space. |
| [Complete fibers](#finding) | [C975 v5 threshold](../../claims/Yin_C_G0975_v5.md#threshold) | Normalization, discarded target, depth choice, support gap, contact parameters, exact agreement and both contradictions. |
| [Complete fibers](#finding) | [C975 v5 torus](../../claims/Yin_C_G0975_v5.md#torus) | Weak convergence, uniform tails at fixed input, both height limits, original field, final constants and scope. |
| [Complete fibers](#finding) | [C975 v1 statement](../../claims/Yin_C_G0975_v1.md#statement) | Projective distances, arbitrary local points, valued extensions, deletion and the position of the positive part. |
| [Complete fibers](#finding) | [C975 v1 ordered pairs](../../claims/Yin_C_G0975_v1.md#discriminant) | Arbitrary distinct lists, finite inequality (3) and the Vandermonde bound. |
| [Complete fibers](#finding) | [C975 v1 energy](../../claims/Yin_C_G0975_v1.md#energy) | The local positive part in (7) and uniformity in the complex projective point. |
| [Complete fibers](#finding) | [C975 v1 full product](../../claims/Yin_C_G0975_v1.md#upper) | Sign, radius, parameter and normalization in (8). |
| [Complete fibers](#finding) | [C975 v2 heights](../../claims/Yin_C_G0975_v2.md#height) | Formula (2), constants, actual degree and multiplicities over a splitting field. |
| [Complete fibers](#finding) | [C975 v3 initial presentation](../../claims/Yin_C_G0975_v3.md#statement) | Radius, agreement order, constant term, degree, support and coefficient height in (1). |
| [Complete fibers](#finding) | [C975 v4 contact](../../claims/Yin_C_G0975_v4.md#statement) | Monotonicity and continuity of the radial mean, (1)–(2) with the reduced list and all depth restrictions. |
| [Complete fibers](#finding) | [C975 v4 places](../../claims/Yin_C_G0975_v4.md#places) | Ordered energy for arbitrary targets, (3)–(5), fixed deletion count and both row replacements. |
| [Complete fibers](#finding) | [C345 v995 statement](../../claims/Yin_C_G0345_v995.md#statement) | Comparison with the rational map and the full orbit of an algebraic unit. |
| [Complete fibers](#finding) | [C345 v995 boundary](../../claims/Yin_C_G0345_v995.md#boundary) | Comparison of coefficient extraction, sublevel sets and the integrated bound. |
| [Complete fibers](#finding) | [C345 v995 threshold](../../claims/Yin_C_G0345_v995.md#threshold) | Truncation at the largest gap, relative separation and the lower bound on contact order times depth. |
| [Complete fibers](#finding) | [C904 v276 logarithms](../../claims/Yin_C_G0904_v276.md#sublevel) | Scaling (5) for complex coefficients, integrability and common null sets. |
| [Complete fibers](#finding) | [C904 v284 statement](../../claims/Yin_C_G0904_v284.md#statement) | Joint height and simultaneous original-field term and coefficient bounds in (1)–(3). |
| [Complete fibers](#finding) | [C904 v284 lifting](../../claims/Yin_C_G0904_v284.md#lifting) | Character test, separation of finite supports and lower truncation. |
| [Complete fibers](#finding) | [C904 v285 statement](../../claims/Yin_C_G0904_v285.md#statement) | Absolute Mahler height (1), additivity, nonnegativity and invariance under scalar and monomial multiplication. |
| [Complete fibers](#finding) | [C904 v290 statement](../../claims/Yin_C_G0904_v290.md#statement) | Extension of the field and the comparison with the width bound for reciprocal sources. |
| [Complete fibers](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | Preprint v5, §2, p. 4, absolute logarithmic height and normalized local weights. |
| [Complete fibers](#finding) | [BS13 U001](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1, p. 556, measurable subsets of an interval, imaginary frequencies and the absolute constant. |
| [Complete fibers](#finding) | [IL13 specialization](../literature/IL13/readme.md#specialization) | Theorems 1.1 and 1.2(i), pp. 759–760, attribution of the single and maximum integral limits. |
