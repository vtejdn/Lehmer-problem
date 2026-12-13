---
author: Yin
---

# Independent whole-proof review of the one-sided cost bound in Yin_C_G0928_v10

## Finding

**The repaired statement and the complete selected argument pass independent mathematical review.**
I recommend acceptance at the one-sided scope of [v10](../../claims/Yin_C_G0928_v10.md#statement), including its reverse example.
This finding makes no adoption decision.

At 2026-12-13T06:15 UTC I reviewed the following fixed inputs for Yin as a separate Codex reviewer with no role in development or repair and no proposer discussion.
The SHA256 of v10 was `23F38ADCDA10AA30FCF3C6FFFCF085B422386725071AECCAED93497D20421EB6` and that of [v1](../../claims/Yin_C_G0928_v1.md#statement) was `5058DC0687E2311CB63DC798E1835F7E4644C473687A5A1A77FB6B297C87F5E7`.
The assignment and v10 identified the earlier objection and example.
I formed my findings from both texts, checked the necessary source passages and worked out the example before consulting [R1669](Yin_R_G1669_v1.md#finding).
Its bindings cover v1 only.
I used it to compare the exclusions and verify the example's provenance, with no transfer of its verdict to v10.

### The common determinant and the rank factor

For \(\mathbb Q\) the weighted scalar identity follows by factoring a nonzero rational into primes.
For \(c\in\mathbb Q(i)^\times\), group the logarithms over each rational place \(u\).
Their weighted sum above \(u\) is \(\tfrac12\log|c\bar c|_u\).
At a split prime the two conjugate factors each have weight \(1/2\), while at an inert or ramified prime the two conjugates have equal absolute value and the single place has weight one.
The latter calculation also works at the complex place with ordinary modulus.
Thus the rational identity applies to the norm, including for denominators.

The fixed finite family and \(X,E_v,\mathscr L(X)\ne0\) ensure finite log sums and \(k>0\).
At finite places both the matrix operator norm and the induced map norm equal the maximum modulus of the respective coefficients by the strong triangle inequality and coordinate tests.
Such tests still bound individual coefficients by the norms at infinity.
Applying the scalar identity to one fixed nonzero entry and one fixed nonzero map coefficient separately gives \(h_X,c_{\mathscr L}\ge0\).
The terms for \(Y_v=0\) have rank and positive logarithm zero.

For a fixed map choose one invertible \(k\)-rowed block \(A\) of \(\mathscr L(X)\) over \(K\).
Let \(B\) be its counterpart for \(E_v\), and set \(M=\exp(\lambda_v+x_v)\), \(D=\exp(\lambda_v+e_v)\), \(q=(k-r_v)_+\).
Coordinate inclusion and projection have norm at most one, so the two block norms are at most \(M,D\), respectively.
At infinity at least \(q\) singular values of \(A\) are at most \(D\).
Indeed \(A-B\) is a block of \(\mathscr L(Y_v)\), so its rank is at most \(r_v\) and its kernel has dimension at least \(q\).
On this kernel \(A=B\), so the span of the right singular vectors with singular values greater than \(D\) meets the kernel trivially.
All singular values are at most \(M\).
At finite places the entry bound gives \(M^k\) for the determinant modulus.
When \(D<M\), the entries of \(A-B\) have modulus at most \(M\), and in the column expansion every term using more than \(r_v\) columns from \(A-B\) vanishes by linear dependence.
Each surviving term has at least \(q\) columns bounded by \(D\), and the ultrametric inequality introduces no counting factor.
Thus in both cases
\[
 |\det A|_v\le M^{k-q}\min(D,M)^q .
\]
Taking logarithms saves \(q(x_v-e_v)_+\) from \(k(\lambda_v+x_v)\), proving (5) even for \(r_v\ge k\), \(r_v=0\) or \(e_v=x_v\).
Summing (5) with weights \(n_v\) gives (1) because the same nonzero determinant occurs at every place.

For \(d_E>0\) the left side of (1) dominates \((k-r_*)_+(h_X+d_E)\) since \(\sum_v n_v(x_v-e_v)_+\ge\sum_v n_v(x_v-e_v)=h_X+d_E\).
Consequently \(r_*(h_X+d_E)\ge k(d_E-c_{\mathscr L})\), proving (2) also when \(r_*\ge k\).
A positive lower bound from this formula requires \(d_E>c_{\mathscr L}\).
For flattenings each map norm is one by the entry rearrangement, the Euclidean entry bound on the operator norm at infinity and equality on a coordinate tensor.
Hence \(r_*>0\) and \(k/r_*\le F:=1+h_X/d_E\).

In (3), \(x_v\le(e_v)_++\log^+ F_v(Y_v)+\mathbf 1_{v\mid\infty}\log 2\) by the respective triangle inequalities.
The archimedean place has weight one and each positive sum is at most \(10h\).
This gives \(h_X\le20h+\log 2\), so
\[
 F\le 1+\frac{20h+\log 2}{\sigma h}<\frac32+\frac{20}{\sigma}
\]
by \(\sigma>0\) and \(h>2\log(2)/\sigma\).
This verifies (4) and the contradiction for unbounded \(k/\max_v r_v\) under (3) with \(\inf\sigma>0\).
The maximizing place may vary by cut.
For the permutation assertion, \(d_E>0\) supplies one place with \(F_v(E_v)<1\).
Every indicated block error there is a strict contraction, whereas the permutation preserves vector norm, so their difference has trivial kernel simultaneously on all such blocks.

### The two restriction tests and the sign of the excess

Fix any nontrivial cut \(C\) of the finite planar set \(S\) of at least two distinct sites.
Write \(T_C(z)=\prod_{I\text{ crossing }C}z_I\) for positive integer sizes.
Each crossing diagonal has a permutation block with one distinct row and column per label and zeros elsewhere.
An uncrossed diagonal is a nonzero simple tensor across the cut, including for a singleton support in characteristic dividing its size.
Ranks multiply by reduction of the two matrices to identity blocks before taking their Kronecker product.
Grouping the separate site maps gives left and right matrix multiplication, and the rank of a sum is at most the sum of ranks.

In test 1 over a residue field, first fix \(U,X,m,t_I\).
Exclude denominators and the finitely many places killing a chosen maximal nonzero minor of \(U\) for any cut.
Larger zero minors remain zero for both \(U\) and \(X\).
The available arbitrarily large primes therefore give the original rank for \(U\) and at most the original rank for \(X\), with no lifting of maps.
This and the direct restriction give the same lower bound.
Test 2 permits place- and summand-dependent maps with at most \(J\ge1\) summands or the stated rank bounds alone.
For one common upper list and \(d_E>0\), the resulting chain is
\[
 R_C(U)^m T_C(t)\le R_C(X)\le F\max_v R_C(Y_v)
      \le FJ R_C(U)^m T_C(s).
\]
Since \(U\ne0\) and \(m\ge1\) is integral, the common factor in the bounds cancels without a dimension loss.
Taking natural logarithms bounds the sum of the crossing log ratios above by \(\log(FJ)\).

For a fixed direction, integrating the crossing indicator over thresholds between the extreme projections of \(S\) gives the projection width \(w_I(\theta)\).
Ties affect only finitely many thresholds.
The sum of absolute projected edge lengths around a convex polygon is twice its width by monotonicity on the two boundary arcs.
An edge of length \(l\) contributes \(2l\) over angles from zero to \(\pi\).
Hence \(\frac12\int_0^\pi w_I(\theta)\,d\theta=\Delta(I)\), with the segment traversed twice and zero width for a point.
The constant on the right integrates with weight \(\Delta(S)\).
The sums are finite even with signed log ratios, so \(d_E>0\) and the two tests give \(W(t)-W(s)\le\Delta(S)\log(FJ)\), the first inequality of (8).
Using (3) gives its second inequality and (6).
A single full label of size \(m\) against all \(s_I=1\) gives \(m\le JF\) on any cut.

Thus an excess unbounded above contradicts (8) under (3) with bounded \(\Delta(S),J,1/\sigma\).
Indeed \(\Delta(S)\le(\pi/2)\operatorname{diam}(S)\), while two sites can be arbitrarily far apart.
This resolves the uniformity and direction issues in v1 lines 12, 174 and 176 only with the qualifications in v10.

### Different lists and the triangle

Under v1's hypotheses for (7), with a single full lower label \(t\) and \(d_E>0\), fix one upper list from the finite menu at each place across its summands and cuts.
The same \(X,E_v\) give \(Q=\sum_v n_v(x_v-e_v)_+\ge h_X+d_E>0\) and cut-independent probability weights \(\rho_v=n_v(x_v-e_v)_+/Q\) of finite support.
Dividing (1) by \(kQ\) for each flattening yields
\[
 \sum_v\rho_v\min(1,r_v/k)\ge \xi=1-h_X/Q\ge d_E/(h_X+d_E)>0 .
\]
For \(t>J\) and \(0<\epsilon<1\), put \(B_0=(1-\epsilon)\log(t/J)>0\) and \(\delta=(J/t)^\epsilon\).
The rank bounds give \(r_v/k\le(J/t)\exp b_C(v)\), hence \(r_v/k<\delta\) when the sum \(b_C(v)\) of crossing upper log sizes is below \(B_0\).
Writing \(p_C=\rho\{b_C\ge B_0\}\) gives \(\xi\le\delta(1-p_C)+p_C\).
Nonnegativity gives \(\sum_v\rho_v b_C(v)\ge B_0p_C\ge B_0(\xi-\delta)\), also valid for a negative last term.
Integrating with these same weights gives exactly (7).

The finite menu ensures \(\max_v W(s_v)\ge\sum_v\rho_v W(s_v)\).
When \(h_X=o(d_E)\) and \(t/J\to\infty\), \(\xi\to1\) and \(\delta\to0\) for fixed \(\epsilon\).
Divide by the positive \(\Delta(S)\log(t/J)\) to obtain a lower limit at least \(1-\epsilon\), then let \(\epsilon\downarrow0\).
For comparable heights the estimate retains the displayed fraction without a claim of sharpness.

On the equilateral triangle of side \(a>0\), one incident wire of size \(t>1\) pays \(a\log t\) for any prescribed singleton cut.
Summing the three log rank requirements for a common list counts each pair twice and the triple three times.
Multiplication by \(a/2\) gives the common cost lower bound \((3a/2)\log t\), recovering v1's numbers for \(a=1\).
These are rank comparisons only.
Equal-cost wires on different edges already have ranks \(t\) and one at a cut isolating a vertex of just one edge, so geometric cost alone cannot certify the required comparisons.

### Reverse example and minimum cost

I verified the construction in v10 lines 62–75 against R1669 lines 107–113.
For each \(n\ge2\) the example over \(\mathbb Q\) uses two decompositions with nonzero errors, \(E_2=8I_n\) and \(E_v=X=\operatorname{diag}(1,1,0,\ldots,0)\) elsewhere.
The phrase “first sum of (3)” on line 65 denotes the signed sum \(\sum_v n_v e_v=-d_E\), implicit in the first condition.
Its terms are \(-3\log 2\) at \(2\), zero at other finite places, and \(\tfrac12\log 2\) at infinity since \(F_\infty(X)=\sqrt2\).
The positive part at \(2\) is zero.
Thus \(h=d_E=\tfrac52\log 2>2\log 2\) works for \(\sigma=1\).
The positive sums are \(\tfrac12\log 2\) and zero, both at most \(10h\), because \(Y_2\) is integral and every other \(Y_v\) vanishes.

With the unit \(U\), \(m=2\) and \(J=1\), projecting both sites onto the first two coordinates gives the lower diagonal of size two.
At \(2\) the entries \(-7,-7,-8,\ldots,-8\) are all nonzero in characteristic zero, so \(Y_2\) has rank \(n\) even though its reduction can have smaller rank.
Only full labels cross the two-site cut, so their product of sizes must be at least \(n\).
Size \(n\) is the minimum in line 72, attained by applying that diagonal matrix at one site of \(D_S(n)\) and the identity at the other.
A zero map suffices elsewhere.
At unit distance the minimum upper cost is therefore \(\log n\), giving \(W(t)-W(s)=\log(2/n)\) from zero at \(n=2\) to arbitrarily negative values.
This excludes a uniform lower bound and a contradiction from an unbounded absolute difference.

### Source coverage and limits

The cited conventions and attribution are supported at the scope used.
I compared the three source units with the local editions identified at upstream revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
[Ope26j](../../literature/pdf/Ope26j.pdf#page=6) (9 December 2026), §§1.1 and 3.1, pp. 1–2 and 7–8, gives the placement and restriction conventions.
Its §2, pp. 6–7, gives the crossing product and Gaussian cut integral with the same half-perimeter weights.
Multiplication by \(\ln 2\) converts its binary costs to the natural logarithms here.
[Ope26k](../../literature/pdf/Ope26k.pdf#page=5) (9 December 2026), §A1, p. 5, and [Ope26l](../../literature/pdf/Ope26l.pdf#page=41) (11 December 2026), §9.1, pp. 41–42, give the stated place and norm conventions for totally imaginary fields.
Ope26l, Proposition 9.3, p. 44, supplies the model for the finite choices and the two numerical conditions in (3).
The local proof assumes those conditions where specified and handles \(\mathbb Q\) directly.

No external functional existence, two-error theorem, placewise comparison conclusion, residue approximation or Witt decoder enters the proof or receives a proof verdict here.
The selected v1 sections supply a direct argument without a cycle or reliance on other versions.
No construction from arbitrary shrinking polynomial families is established.
This is a mathematical review of v10, with no proof-assistant certification or completion finding for the [unrestricted Lehmer problem](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v10 statement](../../claims/Yin_C_G0928_v10.md#statement) | Entire corrected claim, both fields, conditions for (1)–(8), rank and cost uniformity, failure of a lower bound. |
| [Finding](#finding) | [v10 argument](../../claims/Yin_C_G0928_v10.md#argument) | Whole assembly from the selected v1 proofs, exact rank factor, (8), moving sites, varying lists and triangle scale. |
| [Finding](#finding) | [v10 reverse example](../../claims/Yin_C_G0928_v10.md#reverse) | All decompositions, signed and positive sums, parameters, both restrictions, minimum cost and divergence. |
| [Finding](#finding) | [v1 conventions](../../claims/Yin_C_G0928_v1.md#statement) | Lines 15–20, place normalizations and product formula. The introductory rank criterion has v10's uniformity qualification. |
| [Finding](#finding) | [v1 data](../../claims/Yin_C_G0928_v1.md#data) | Lines 22–70, hypotheses, finiteness, nonnegativity, (1)–(4), map norms and height estimate. |
| [Finding](#finding) | [v1 minor](../../claims/Yin_C_G0928_v1.md#minor) | Lines 75–107, full local proof of (5), global deductions and simultaneous permutation conclusion. |
| [Finding](#finding) | [v1 common lists](../../claims/Yin_C_G0928_v1.md#cuts) | Lines 112–171, both tests with their alternatives and proof of (6), plus the single-label consequence and dimension cancellation. Lines 174 and 176 are superseded. |
| [Finding](#finding) | [v1 varying lists](../../claims/Yin_C_G0928_v1.md#varying) | Lines 181–209 through (7) and the limit, then lines 211–215 at the scale specified in v10. |
| [Finding](#finding) | [v1 scope](../../claims/Yin_C_G0928_v1.md#scope) | Limits of geometric comparisons, missing construction and unrestricted gap. |
| [Finding](#finding) | [R1669](Yin_R_G1669_v1.md#finding) | Earlier exclusions and provenance of the independently checked reverse example only. |
| [Finding](#finding) | [Ope26j-U001](../literature/Ope26j/Yin_U001.md#ope26j-u001) | Placement, site maps, shared labels, weights and log conversion. |
| [Finding](#finding) | [Ope26j §2](../../literature/pdf/Ope26j.pdf#page=6) | Pages 6–7, crossing ranks and equivalent representation by cuts, checked directly beyond the unit. |
| [Finding](#finding) | [Ope26k-U001](../literature/Ope26k/Yin_U001.md#ope26k-u001) | Scalar product formula, local degrees, absolute values and entry norms. |
| [Finding](#finding) | [Ope26l-U001](../literature/Ope26l/Yin_U001.md#ope26l-u001) | Proposition 9.3 decomposition and numerical hypotheses only. |
