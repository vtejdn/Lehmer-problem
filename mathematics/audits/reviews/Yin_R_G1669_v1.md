---
author: Yin
---

# Independent review of the matrix and shared-index bounds in Yin_C_G0928_v1

## Finding

At 2026-12-13T06:03 UTC I reviewed the entire [fixed candidate](../../claims/Yin_C_G0928_v1.md#statement) for Yin as a separate Codex reviewer outside proof development.
The inspected SHA256 was `5058DC0687E2311CB63DC798E1835F7E4644C473687A5A1A77FB6B297C87F5E7`.
I received the fixed input and review scope without proposer discussion or a prior verdict.
I checked the argument and the premises it needs before looking for earlier project findings.
I compared the cited source units with the original passages and relied on no earlier proof verdict.

**The proof of (1), (2) and (5) passes, as do the permutation assertion and the deductions (4), (6), (7) and the limiting lower bound under their stated hypotheses.**
(3) is an assumption on the chosen decompositions.
I recommend against unqualified adoption of the sentence after (6) on line 174 and its use on line 176.
Only an upper bound on the signed excess is proved, and a two-sided bound is false even with a minimal upper list.
The introductory contradiction also requires uniform control of the rank factor, and the triangle example uses unit side length.
This finding records the checked implications and the exclusions below without adopting an assessment.

### Norms, the common minor and the constants

The argument applies to arbitrary finite arrays over either \(\mathbb Q\) or \(\mathbb Q(i)\), including entries with denominators.
For \(\mathbb Q\) the scalar identity follows by prime factorization.
For \(\mathbb Q(i)\) the unique complex place has weight one and contributes \(\frac12\log N(c)\), where \(N(c)=c\bar c\).
Above \(p\), if the ramification index and residue degree are \(e,f\), the local term is
\[
  \frac{ef}{2}\frac{-\operatorname{ord}_v(c)}{e}\log p
  =-\frac f2\operatorname{ord}_v(c)\log p .
\]
Summing by factorization of the norm cancels the infinite term, including at the ramified prime.
No rationality of the individual Gaussian coefficients is needed.

At finite places both the matrix norm and the induced map norm are the corresponding maximum absolute coefficient, by the ultrametric inequality and coordinate tests.
At infinity a coordinate test still bounds each coefficient by the relevant norm.
Thus a fixed nonzero entry and a fixed nonzero map coefficient give \(h_X,c_{\mathscr L}\ge0\) separately.
The finite decomposition family and nonvanishing of \(X,E_v,\mathscr L(X)\) give finite log sums and \(k>0\).
Zero \(Y_v\) is allowed, with rank and positive logarithm zero.

For the same invertible block at every place, row projection and column inclusion are contractions.
Write \(M=\exp(\lambda_v+x_v)\), \(D=\exp(\lambda_v+e_v)\) and \(q=(k-r_v)_+\).
At infinity \(\ker(A-B)\) has dimension at least \(q\), and on it \(A=B\) has norm at most \(D\).
More than \(k-q\) singular values above \(D\) would give a nonzero vector in this kernel in the span of their right singular vectors, an impossibility.
All singular values are at most \(M\), so their product is at most \(M^{k-q}\min(M,D)^q\).
At a finite place \(M^k\) suffices when \(D\ge M\).
Otherwise entries of \(A-B\) have modulus at most \(M\), and each mixed determinant with more than \(r_v\) columns from \(A-B\) vanishes by dependence.
The remaining terms use at least \(q\) columns bounded by \(D\), with no combinatorial factor under the ultrametric inequality.
This gives (5) also for \(r_v\ge k\) or \(e_v=x_v\).
The product formula for this one determinant gives (1).

For \(d_E>0\) and \(r_*<k\), use \(k-r_v\ge k-r_*>0\) and \(\sum_v n_v(x_v-e_v)_+\ge h_X+d_E\) in (1) to obtain
\[
 (k-r_*)(h_X+d_E)\le k(h_X+c_{\mathscr L}),
 \qquad r_*(h_X+d_E)\ge k(d_E-c_{\mathscr L}).
\]
The denominator is positive and the right side of (2) is at most one, covering \(r_*\ge k\) as well.
A flattening has map norm one by the finite entry bounds, \(\|A\|_{\rm op}\le(\sum_{ij}|A_{ij}|^2)^{1/2}\) at infinity and a single-entry test at every place.
Thus \(c_{\mathscr L}=0\).
The two triangle inequalities give \(x_v\le(e_v)_+ +\log^+ F_v(Y_v)+\mathbf 1_{v\mid\infty}\log 2\), so (3) gives \(h_X\le20h+\log 2\).
Now \(r_*>0\) by (2), and \(\log 2/(\sigma h)<1/2\) gives the strict inequality in (4).
A maximizing place can depend on the cut.
For permutation blocks the same place with \(e_v<0\), guaranteed by \(d_E>0\), works for all such cuts because the block error strictly contracts every nonzero vector while the permutation preserves its norm.

For the contradiction on line 12, an unbounded rank ratio suffices if \(\sigma\) stays bounded away from zero.
On two sites take \(m\ge2\) distinct primes \(p_i>4\sqrt m\) and \(X=\operatorname{diag}(1/p_i)\) over \(\mathbb Q\).
At \(p_i\) keep only entry \(i\) in \(Y_{p_i}\), and elsewhere take \(Y_v=0\).
All finite error norms are one, \(d_E=-\log F_\infty(X)>2\log 2\), and the two positive sums in (3) are zero and \(h=\sum_i\log p_i\).
Since \(d_E\le\min_i\log p_i\le h/m\), (3) holds with \(\sigma=d_E/h\le1/m\).
Rescaling rows gives \(D_S(m)\), and each \(Y_v\) has rank at most one, so both tests hold with unit \(U\), \(J=1\) and no upper wires.
The ratio \(k/r_*=m\) grows without contradicting (4).

### Common lists and the direction of (6)

A crossing diagonal gives distinct row and column labels for every \(j\), hence a permutation block of size \(t\) over any field.
An uncrossed diagonal is nonzero and factors across the cut, even for singleton support or characteristic dividing \(t\).
Rank multiplies for Kronecker products by reduction to identity blocks, is subadditive, and cannot increase under left and right multiplication by the grouped site maps.
Repeated supports can be combined by multiplying label sizes, and sizes one cost zero.

With the characteristic-zero data fixed, exclude denominators and the finitely many places killing a chosen nonzero maximal minor of \(U\) for each cut.
Larger vanishing minors stay zero for \(U\) and \(X\).
At any remaining prime supplied by test 1, the rank of \(U\) is preserved and the reduced rank of \(X\) is at most its original rank.
This proves the same lower bound as a direct restriction, without lifting the maps or assuming a prime field.
Test 2 supplies the upper bound by summing at most \(J\) ranks, or assumes that bound directly.
Writing \(T_C(z)=\prod_{I\text{ crossing }C}z_I\) and \(A_\sigma=3/2+20/\sigma\), the common list gives
\[
 R_C(U)^m T_C(t)\le k<A_\sigma r_*
                 \le J A_\sigma R_C(U)^m T_C(s).
\]
Cancelling \(R_C(U)^m>0\) and taking logarithms proves the cut bound without any dimension loss.
In particular \(m\le J A_\sigma\) for the stated single full label with no extra upper indices.

For each angle, the thresholds separating \(I\) have length equal to its projected width \(w_I(\theta)\).
Ties at projected sites have measure zero in the threshold variable.
The two monotone boundary chains give \(2w_I=\sum_a|\langle a,u_\theta\rangle|\) for polygon edges \(a\) and the unit projection direction \(u_\theta\).
Each absolute projection integrates to \(2\|a\|\) over \([0,\pi]\).
Consequently \(\frac12\int_0^\pi w_I(\theta)\,d\theta=\Delta(I)\), also for a segment by direct projection and for a point by zero width.
The constant integrates with weight \(\Delta(S)\).
All sums are finite and the widths are bounded, so signed log ratios cause no interchange issue.

Write \(W(t)=\sum_I\Delta(I)\log t_I\) and similarly for \(s\).
To contradict (6) one must have \(W(t)-W(s)>\Delta(S)\log(J A_\sigma)\).
An excess unbounded **above** suffices when \(\Delta(S),J,1/\sigma\) stay bounded.
A bound on the diameter controls \(\Delta(S)\) by the integral above.
Cardinality alone gives no such control.

For the reverse direction, take two sites a unit apart, \(U\) the unit tensor, \(m=2\), \(J=1\) and \(X=\operatorname{diag}(1,1,0,\ldots,0)\) of size \(N\ge2\) over \(\mathbb Q\).
Set \(E_2=8I_N\) and \(E_v=X\) elsewhere, always with \(Y_v=X-E_v\).
Here \(d_E=(5/2)\log 2\), and the positive sums are \((1/2)\log 2\) and zero, so (3) holds with \(\sigma=1,\ h=d_E\).
Projection gives \(D_S(2)\), whereas \(Y_2=\operatorname{diag}(-7,-7,-8,\ldots,-8)\) is a restriction of \(D_S(N)\) and has rank \(N\).
The other \(Y_v\) vanish.
Even the minimum common upper wire size is \(N\), so \(W(t)-W(s)=\log(2/N)\to-\infty\).
This disproves two-sided boundedness without affecting (6).

### Lists varying with the place

The weights use the same \(X,E_v\) for every cut and have finite support.
Since \(Q\ge h_X+d_E>0\), they sum to one and \(1\ge\xi\ge d_E/(h_X+d_E)>0\).
Dividing (1) by \(kQ\) and subtracting from one gives the asserted average of \(\min(1,r_v/k)\).
For a list fixed at each place across its summands and cuts, \(r_v/k\le(J/t)\exp b_C(v)\).
Below the positive threshold \(B=(1-\epsilon)\log(t/J)\) this is at most \(\delta=(J/t)^\epsilon\).
If \(P_C\) is the complementary weight, then \(\xi\le\delta(1-P_C)+P_C\le\delta+P_C\).
Thus \(\sum_v\rho_v b_C(v)\ge B(\xi-\delta)\), valid even when the right side is negative.
The same integral gives (7) because the weights are independent of \(C\).
No step chooses a simultaneous maximizing place for all cuts.
The finite menu gives \(\max_v W(s_v)\ge\sum_v\rho_v W(s_v)\).
For \(h_X=o(d_E)\) one has \(\xi\to1\), and for fixed \(0<\epsilon<1\) the ratio of this maximum to \(\Delta(S)\log(t/J)\) has lower limit at least \(1-\epsilon\) as \(t/J\to\infty\).
Letting \(\epsilon\) decrease gives the claimed lower bound, with only the displayed fraction guaranteed in the comparable regime.

Lines 211–215 give a rank illustration on a **unit** equilateral triangle.
For side \(a>0\) the selected wire costs \(a\log t\) and a common list meeting all three cuts costs at least \((3a/2)\log t\).
The comparison supplies no arithmetic realization.
Equal geometric costs alone cannot certify these restrictions or rank bounds.
For example, wires on two different edges of the unit triangle have equal cost but ranks \(t\) and one at the cut isolating a vertex incident only to the first edge.

### Source coverage and limits

I checked the local preprints identified by the three units at upstream revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
Ope26j (9 December 2026), §1.1, pp. 1–2, and §3.1, pp. 7–8, confirms the placement, grouping, site maps and diagonals.
Its binary costs acquire a factor \(\ln 2\) here.
For attribution beyond the cited unit's introduction, §2, pp. 6–7, gives the crossing product and equivalent Gaussian cut integral, including the danger of interchanging a maximum and integration.
Theorem 2.1 there treats a different dyadic two-error estimate.
Ope26k (9 December 2026), §A1, p. 5, and Ope26l (11 December 2026), §9.1, pp. 41–42, confirm the weights, norms and natural logarithms for the totally imaginary setting.
Ope26l, Proposition 9.3, p. 44, supplies exactly the numerical hypotheses copied in (3), including both positive sums.
The rational case follows directly from the scalar argument above.

These source checks resolve the cited conventions and attribution at the scope used.
I neither assumed nor audited the external functional existence, stability, placewise comparison or residue approximation proofs, or a Witt decoder.
The [placewise proposal](../../strategies/Yin_S_G0014.md#placewise-adelic-gluing) and [decoding proposal](../../strategies/Yin_S_G0015.md#target-and-mechanism) motivate the tests.
The candidate establishes no construction meeting them with the requisite excess from every shrinking polynomial family.
It gives no decision on the [unrestricted Mahler measure gap](../../tasks/Yin_T_G0001_v1.md#contract) or its [full polynomial formulation](../../tasks/Yin_T_G0002_v1.md#contract).
This is a mathematical proof review of v1 only, with no Task completion or proof-assistant certification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0928_v1.md#statement) | Both fields, (1)–(4) and the uniformity needed for a rank contradiction. |
| [Finding](#finding) | [Data](../../claims/Yin_C_G0928_v1.md#data) | Finite choices, norms, map cost, signed and positive logarithms, ranks and nonvanishing. |
| [Finding](#finding) | [One common minor](../../claims/Yin_C_G0928_v1.md#minor) | Entire proof of (5), summation, constants, exceptional cases and simultaneous permutation blocks. |
| [Finding](#finding) | [Common lists](../../claims/Yin_C_G0928_v1.md#cuts) | Both restriction tests, reduction, crossing products and projection proof of (6). Only the upper bound on signed excess is supported. |
| [Finding](#finding) | [Varying lists](../../claims/Yin_C_G0928_v1.md#varying) | Weights, threshold, (7), limiting lower bound and triangle comparison at unit scale. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0928_v1.md#scope) | Limits of functional comparisons and absence of a polynomial construction or gap conclusion. |
| [Finding](#finding) | [Ope26j-U001](../literature/Ope26j/Yin_U001.md#ope26j-u001) | Placed tensors, restrictions, label costs and log conversion only. |
| [Finding](#finding) | [Ope26k-U001](../literature/Ope26k/Yin_U001.md#ope26k-u001) | Place conventions, scalar product formula and entry norms only. |
| [Finding](#finding) | [Ope26l-U001](../literature/Ope26l/Yin_U001.md#ope26l-u001) | Finite family and numerical hypotheses of Proposition 9.3 only. |
