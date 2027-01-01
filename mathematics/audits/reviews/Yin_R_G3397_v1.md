---
author: Yin
---

# Independent review of simultaneous integral interpolation on a Galois orbit

## Finding

I found no mathematical gap in (1)–(3), the simultaneous choice for all subsets, or the stated consequences for shrinking strict records and the unit torus.
The precision can depend on the polynomial, orbit, prime set and tolerance.
The proof gives no corresponding precision-one upper bound.
This review covers only the intermediate claim.

I completed this review at 2027-01-01T17:52 UTC as a delegated Codex agent for Sheng Yin, the human author of this record.
I worked in a separate context and took no part in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1036_v4.md` with SHA-256 `0344CF2A00F11EF974057DE163DAA1F358193D3BEBCCBEF82EEEB77D9886C90C`.
I formed my initial findings from the candidate and the mathematical text of the cited record section with assessment histories excluded.
I then checked the cited source evidence and the decision and review for the record input at the scope used below.
I received no proof-development discussion or author defense.

### Evaluation and descent to integer coefficients

Both projections of the orbit have constant fiber size by transitivity, and counting pairs gives the same size \(m\) in each projection.
The \(m\) second arguments at a fixed first argument are distinct, so vanishing on that fiber kills all \(m\) coefficients in \(Y\) evaluated at the first argument.
The degree bound in \(X\) then kills each of those coefficient polynomials.
This proves invertibility over \(L\) and over the residue field at every selected prime, since squarefree reduction preserves all \(d\) distinct roots.
The argument includes diagonal orbits and \(d=1\).

Galois action permutes the rows, so the determinant squared and the orbit product of integral polynomial values are rational algebraic integers.
In particular \(D\ge1\), every selected prime is prime to \(D\), and a nonzero rational coefficient vector has no zero evaluation since one zero would propagate to the whole orbit.
For an equivariant tuple the same row permutation on both sides of the system fixes its unique coordinate vector.
These rational coordinates can be tested at one chosen place over each rational prime.
Cofactors are integral there and \(v_q(\det V)=v_q(D)/2\).
At \(q\mid D\), applying the inverse to \(z-\mathbf 1\) under (4) gives coordinate valuations at least \(v_q(D)/2\).
Adding the constant monomial preserves integrality, and at every other prime the inverse is integral already.
Thus the coordinates lie in \(\mathbb Z\).

### The index at a prime of squarefree reduction

The columns before applying \(V^{-1}\) in the definition of \(M\) are equivariant, so \(M\) has rational entries integral at \(p\).
Frobenius permutes the \(d\) residue roots, hence its \(d!\)-th iterate fixes every residue difference used on the diagonal.
Raising a unit difference to \(p^{d!}-1\) therefore gives residue one.
For the resulting unit \(w\) with \(0<b=v_p(w-1)<\infty\), the binomial bound gives \(v_p(w^p-1)\ge b+\min(1,(p-1)b)\).
This lower bound on the increment stays positive through iteration even for \(p=2\), and the unit one stays fixed.
A difference of positive valuation tends to zero under the indicated powers, and a zero difference stays zero.
The matrices in the limit lie in \(\mathbb Z_p^{n\times n}\), which is complete, so the limit computed after extension belongs to that same ring.
Diagonalization over the extension gives the idempotent rank \(l_p\).

Multiplication by \(V\) takes \(A_pa\) to the evaluation vector with entries outside \(J_p\) set to zero.
Both \(V\) and its inverse preserve the condition that all valuations are at least \(t\), and on \(\mathbb Q_p\) this condition means divisibility by \(p^t\) in \(\mathbb Z_p\).
The complementary reduced projectors give bases whose projected lifts form a matrix of unit determinant.
In this basis exactly \(l_p\) coordinates must vanish modulo \(p^t\).
Reduction from \(\mathbb Z^n\) is surjective in the original basis and the basis change is invertible modulo \(p^t\).
This gives index \(p^{t l_p}\), including the trivial cases \(t=0\) or \(l_p=0\), without a power basis for any ring of integers.

### Representatives and finite records

For \(n\mid t\) write \(C=C_{p,t}\).
The box contains \((C+1)^n>C^n=p^{t l_p}\) vectors, so a nonzero difference has length at most \(nC\) and satisfies the congruences.
The monomial moduli are at most \(e^{(d+m-2)\mu}\), giving \(|z_{p,t,\lambda}|/C\le A\).
Divisibility of the nonzero integer product gives \(1\le h_{p,t}\le A^n\), and dividing by the other \(n-1\) normalized moduli gives the individual lower bound \(A^{1-n}\ge1/M_0\).

All surpluses are nonnegative and for each \(q\) they sum to \(k=v_q(h_{p,t})\).
The degree-\(n\) product polynomial in the orbit values has integer coefficients by invariance and integrality, even when some values repeat.
At a nonzero root \(z\), two distinct nonzero terms of least valuation satisfy
\[
  (i-j)v_q(z)=v_q(c_j)-v_q(c_i),\qquad 1\le |i-j|\le n,
\]
where \(c_i,c_j\) are their coefficients.
A unique term of least valuation could not cancel.
Subtracting the prescribed integer leaves a reduced denominator at most \(n\).
In \([0,k]\) the number of possibilities is at most \(1+k\sum_{b=1}^n b\le 1+n^2k\le(1+n^2)^k\).
This counts zero once and forces all entries to vanish for \(k=0\).
Multiplying over the \(n\) entries and using \(\sum_q v_q(h)\le\log_2 M_0\) gives the claimed finite count for fixed \(h\).

Matching the surpluses cancels every excess valuation in the quotient.
At \(q\mid D\) we have \(q\ne p\), so each denominator valuation is at most \(v_q(h)\) by the same nonnegative sum.
Matching coefficients modulo \(Dh\) gives numerator difference of valuation at least \(v_q(D)+v_q(h)\), even when \(D\) and \(h\) share factors.
This proves (4) after division, and products preserve the congruence.
There are at most \(M_0\) choices for \(h\) and at most \((DM_0)^n\) coefficient classes for each.

### Counting colors and choosing one difference

Each real coordinate meets at most \(2+4A/\eta\) grid intervals, and each square has diameter \(\eta/\sqrt 2\).
Matching all \(n\) squares costs at most \((2+4A/\eta)^{2n}\) choices per prime.
Division by the earlier normalized value costs at most \(M_0\), giving the stated relative error \(\epsilon/(4rH)\).

For the size estimate set \(K=\log A=\log(2n)+2d\mu\).
Successively removing the components along earlier rows preserves absolute determinant and never increases the row lengths, giving \(D\le A^{2n}\) and the cofactor bound \(A^{n-1}\), including the empty minor.
Since \(|\det V|\ge1\), this yields \(H\le1+n^2 A^{n-1}\).
Thus \(\log M_0,\log D,\log H=O(nK)\) and \(\log(2+4A/\eta)=O(nK+\log(2r/\epsilon))\).
The surplus count contributes \(O(n^2K\log(2n))\) to the logarithm per prime.
The other factors contribute \(O(n^2K+n\log(2r/\epsilon))\).
Multiplication over the \(r\) primes and the final ceiling give (1) with an absolute constant.

For each starting precision choose one representative per prime and use their joint record as one color.
Every prescribed set of \(B+1\) starting precisions contains a matching pair before any subset \(T\) is chosen.
Their difference \(s\) is a positive multiple of \(n\), so \(C_s(T)=\prod_{p\in T}p^{s l_p/n}\) is integral.
Using the same quotients throughout gives the exact valuations for every \(q,\lambda\), the empty product one and multiplication of values on disjoint unions.
Equivariance and (4) give integral coefficients for every product.
Expanding the product of the normalized factors bounds its deviation from one by
\[
  (1+\epsilon/(4rH))^{|T|}-1
  \le e^{\epsilon/(4H)}-1\le\epsilon/(2H).
\]
The sum of absolute inverse entries is \(H-1\), so the coefficient error is at most \((H-1)\epsilon/(2H)\).
This proves (2) for the whole family without any additional color for subsets.
Spacing the starting points by \(n\) gives \(s\le nB\).
Arbitrarily large spacings divisible by both \(n\) and the prescribed integer give the separate divisibility assertion.

### Length, records and source scope

For general positive integer \(s\) the constant \(\prod_{p\in T}p^s\) is admissible and positive integral lengths attain a minimum.
The log of the absolute orbit product is at least \(nW_s(T)\) and at most \(n\log\|F\|_1+m(d+m-2)\mu\) by the two fiber counts.
Division by \(n=dm\) gives the lower bound in (3), and (2) gives the upper bound by the triangle inequality.
At the common precisions the maximum absolute difference is at most \(\max(2\mu,\log(1+\epsilon))\), uniformly in the orbit and prime set.
In (9) of C933 v35 a strict decrease forces irreducibility since a factorization would give a smaller-degree positive competitor by additivity.
The limiting assertion only uses \(\mu\to0\) along the assumed records and a choice \(\epsilon\to0\).
It requires neither existence of such a sequence nor any power-degree or reciprocity conclusion.
On the unit torus each monomial has modulus one, so (2) places the normalized modulus in \([1-\epsilon,1+\epsilon]\).
Both logarithmic endpoints tend to zero, excluding a fixed saving there for these representatives.

I accept the cited external inputs at the scope of the local primary-source inspections.
Den09 supplies normalized Haar probability and the natural logarithm.
After removing powers of \(X\), Hay59 (1.2) applies at radius one with nonzero center value.
Its interior corrections cancel exactly the negative root logarithms, retaining the leading coefficient and allowing integrable circle zeros with multiplicity.
The cited centered formula and boundary argument avoid the display defect recorded for the electronic Theorem 1.
Mil22 applies to the splitting field of a separable polynomial over \(\mathbb Q\), giving the fixed field and the action on conjugates.
I checked these interfaces using the cited records without independently auditing the original books or paper.
The determinant estimate is Hadamard's inequality, established here by the row projection calculation.
The candidate gives no separate reference for this inequality.
Its bibliographic attribution remains unchecked within the supplied sources.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1036_v4.md#origin) | I checked how the stated question distinguishes freely chosen precision from a prescribed precision. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1036_v4.md#statement) | I checked all hypotheses, the order of the choices, (1)–(3), disjoint unions and the shrinking-record limit. |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_G1036_v4.md#matrix) | I checked the two interpolation steps, descent, nonvanishing, the determinant and the integral coordinate criterion (4). |
| [Finding](#finding) | [Single prime](../../claims/Yin_C_G1036_v4.md#single) | I checked the projector limit, exact lattice index, box difference and both bounds from (5). |
| [Finding](#finding) | [Finite data](../../claims/Yin_C_G1036_v4.md#finite) | I checked the surplus denominators, the count for fixed norm quotient and division at primes of the determinant. |
| [Finding](#finding) | [Complex data](../../claims/Yin_C_G1036_v4.md#infinite) | I checked the grid, logarithmic bound for the joint count, subset products, coefficient error and spacing choices. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G1036_v4.md#comparison) | I checked the minimum, both length bounds, the uniform limit and the torus estimate. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), the degree comparison and the scope of the assumed shrinking sequence. |
| [Finding](#finding) | [Record decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I verified that the selected decision covers (9) in this version and identifies the applicable review. |
| [Finding](#finding) | [Record review](Yin_R_G1890_v1.md#finding) | I checked the review coverage for bounded-degree minima and the positive factor argument only. |
| [Finding](#finding) | [Den09 edition](../literature/Den09/Yin_U001.md#den09-u001) | I checked the inspection scope for arXiv v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Circle measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the integral normalization and natural logarithm. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and the removal of zeros at the origin. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered identity in Part I, Section 1.2, pages 3–4, including multiplicity and circle zeros. |
| [Finding](#finding) | [Mil22 edition](../literature/Mil22/readme.md#editions) | I checked the 2022 book pagination for the cited statements. |
| [Finding](#finding) | [Splitting field](../literature/Mil22/readme.md#finite-splitting-field) | I checked the characteristic-zero hypotheses, Theorem 3.10 on pages 44–45 and the orbit description in Remark 3.14 on page 46. |
