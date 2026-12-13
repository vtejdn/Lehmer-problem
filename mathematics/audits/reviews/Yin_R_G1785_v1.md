---
author: Yin
---
# Recovery by common rational matrices in C928 v24

## Finding

**Independent whole-proof review.**
I find the count \(10u/(\delta a)\) under (1)–(3), the individual inequality (4), the compound estimates and the example correct.
This finding supports adoption at that scope.
The positive saving in the consequence after (3) must be a fixed positive fraction of \(TH_i\).
I reject the stronger reading with only a fixed positive additive remainder, as shown below.
This review makes no assessment or adoption decision.

At `2026-12-13T14:16` UTC I completed an independent review of the entire [Yin_C_G0928_v24](../../claims/Yin_C_G0928_v24.md#statement) for Yin.
I worked as a separate Codex reviewer outside proof development, without proposer discussion.
The inspected SHA-256 was `67E3EB0F52807759E8FAB18E23BEBB048D597D4B6F9E15CC4D81598FCFBE1159`.
I formed my findings from the fixed text, the underlying mathematical passages and the cited originals before comparing the relevant parts of [R1674](Yin_R_G1674_v1.md#finding), [R1681](Yin_R_G1681_v1.md#finding), [R1671](Yin_R_G1671_v1.md#finding) and [R1781](Yin_R_G1781_v1.md#finding).
I checked the interfaces directly and used no earlier verdict to establish v24.

### From the prefix equations to rational ranks

The nonzero probes force positive \(r,a\).
The finite menus make the local minima finite and zero in logarithms outside finitely many primes, since each probe has a nonzero integer entry.
A menu of identical probes cannot satisfy (1), by applying the product formula to one such entry.
Taking the primitive representative removes exactly one scalar per label and leaves \(h_j^R\ge0\), independent of sign.

Keep the original order in any sublist \(I\).
Write \(U_i\) for the stack of \((A_jD_j)^{\mathsf T}\) for \(j\in I,\ j\le i\), and put \(V_i=(A_iS_i)^{\mathsf T}\).
The kernel of \(x\mapsto x A_i S_i\) on the annihilator of the differences is the annihilator of the combined rows.
Subtracting the two nullities gives
\[
 c_i=\operatorname{rank}\binom{U_i}{V_i}-\operatorname{rank}U_i\le a .
\]
Only the \(U_i\) persist, so their successive increments sum to at most \(u\).

For each successful \(i\), discard primes dividing numerators or denominators of the nonzero scaling factors on its prefix and primes of bad reduction for the two ranks.
Nonzero maximal minors persist outside finitely many primes and larger minors vanish identically, also giving the conclusion for rank zero.
At a remaining witness prime, invertibility of each \(L_{ij}\) gives \(B_i A_jD_j=0\) and \(\operatorname{rank}(B_i A_iS_i)=a\).
The same rows of \(B_i\) thus lie in the reduced annihilator and give image dimension at least \(a\).
This proves \(c_i=a\) over \(\mathbb Q\), even after deleting any earlier labels.
It forces \(a\le\min(r,u)\) at a success and needs neither a lift of \(B_i\) nor common primes across targets.

In [v18 (1)](../../claims/Yin_C_G0928_v18.md#targets), the [translated coefficient of weight zero](../../claims/Yin_C_G0928_v4.md#derivatives) is the value, since adding zero fixes the label, also for ordinary addition at \(s=1\).
Thus the strict positive index kills \(G_i(z_j)D_j\), and the target rank is explicit.
The factorization of these very values must hold on an unbounded set of the witness primes with the fixed \(R_j\).
Neither that factorization nor an identity jet follows from value rank alone.

### One integer and the constants in (4)

At each \(j\) add \(e_j\) actual difference rows extending the previous basis to a basis of the row space of \(U_j\).
At \(i\) extend this basis temporarily by \(c_i\) rows of \(V_i\) independent modulo that space.
Some square column restriction has nonzero integer determinant \(\Delta\).
Each replacement changes an output row by a combination of the retained difference rows, including those from \(i\).
Restriction preserves the relation, so simultaneous replacement is a block triangular row operation with identity diagonal.
The rational coefficients never enter a local estimate.
This is the mechanism of [v11 (10)](../../claims/Yin_C_G0928_v11.md#determinant) with new row costs.

Put \(m_v=\min_l\|S_{i,l}\|_v\).
At a finite prime \(q\), every term of the determinant with a minimizing alternative has \(c_i\) factors bounded by \(m_q\) and all remaining factors bounded by one, by integrality and the ultrametric inequality.
Hence \(|\Delta|_q\le m_q^{c_i}\).
At infinity each coordinate of a transformed probe column is bounded by the maximum absolute row sum of \(A_j\) times the probe norm.
There are at most \(u\) coordinates, giving the factor \(\exp L_j\).
Subtraction costs at most two, and orthogonalizing the restricted rows only shortens them.
Consequently
\[
 \log|\Delta|_\infty
 \le \sum_{j\in I,\ j\le i}e_j(3TH_j+L_j+\log 2)
       +c_i(L_i+\log m_\infty).
\]
Prime factorization gives \(\sum_v\log|\Delta|_v=0\) for this same integer.
Adding the bounds and using (1) gives (4), even for nonpositive remainder or \(c_i=0\), with empty determinant one.

Recompute the increments on just the qualifying targets.
There \(L_j\le(\zeta-\delta)TH_j\le TH_j\) and \(\log 2\le TH_j\).
Thus (4) gives
\[
 a\delta\le 5\sum_{j\in I,\ j\le i}e_j H_j/H_i .
\]
Each \(j\) contributes a ratio sum at most \(\sum_{h\ge0}2^{-h}=2\), including itself.
Summing gives \(a\delta\lvert I\rvert\le10\sum_{j\in I}e_j\le10u\), also for the empty sublist.
Only the probe scales \(H_j\) on this sublist enter the estimate.
It requires no bound on Witt label heights, no dimension cutoff and no [v20 cover](../../claims/Yin_C_G0928_v20.md#component).

### How much saving is necessary

In the [example](../../claims/Yin_C_G0928_v24.md#example), \(H_1\ge\log4>1\) and doubling holds.
The archimedean log norms are \(0,H_j\).
At 2 the minimum is \(-H_j\), and at all odd primes it is zero.
The determinant-one frame is primitive and the two transformed columns have first coordinate \(q_j\).
The proposed row gives \(q_j/q_i\) for either probe at every odd prime, hence one at the target, while even \(h_j^R=\log(q_j+1)>H_j\).

For a test of the wording after (3), keep those data but take
\[
 R_j=A_j=\operatorname{diag}(q_j/2,1),\qquad
 B_i=q_i^{-1}(2,1),\qquad L_{ij}=I_1 .
\]
These primitive integral frames again give \(q_j/q_i\) on both probes at every odd prime.
Now \(h_j^R=H_j-\log2\), so \(\zeta TH_j-L_j=\tfrac12\log2>0\) for arbitrarily many targets at \(u/a=2\).
The normalized remainder tends to zero.
Thus the consequence holds with the uniform \(\delta\) of (3) and fails for a fixed additive saving alone in the general rational class.
Neither construction asserts polynomial jet recovery.

### Exterior powers and the order of choices

In increasing wedge bases the expansion gives the minors of \(M_j\).
The top pairing has one entry of modulus one in each row and column, at complementary indices.
Since \(\det M_j=1\), the displayed pairing identity gives \(B^{-1}=J(C')^{\mathsf T}J^{\mathsf T}\).
The inverse entry at \(I,J_0\) therefore uses rows \(J_0^c\) and columns \(I^c\) up to sign.
Both compounds are integral with integral inverses, forcing content one.
For \(t=b\) forward and \(t=n-b\) inverse, every entry is bounded by \(t!\|M_j\|_\infty^t\).
At most \(u\) terms per row and the Euclidean factor \(\sqrt u\) give exactly (5), including \(0!=1\) and the trivial actions at \(b=0,n\).

With the assumed bound on \(\log\|M_j\|_\infty\) and \(k>0\), divide by \(TH_j\) and use \(H_j\ge H_1\) only in the first two terms.
For \(\delta<\zeta\) the displayed sufficient test is equivalent to
\[
 T\ge \frac{(3\log u/2+\log(t!))/H_1+2t/k}{\zeta-\delta},
 \qquad T\ge1\ \text{already assumed}.
\]
Fixed \(n,k\) give decay of the test's left side in v24, with eventual sufficiency for fixed positive slack.
Growing dimensions or shrinking slack require the actual comparison, and a uniform count still needs control of \(u/(a\delta)\).
At \(\delta=\zeta\), (3) requires \(u=1,\ h_i^R=0\), whereas the sufficient test requires \(u=1,\ t=0\) for finite \(k\).
Indeed \(u=1\) precludes success under (3), since \(c_i=a\) would leave no difference rank and violate (4).
Failure of the upper-bound test gives no lower bound on the actual cost.

### Source completeness and limits

I verified the determinant tools at the statement level.
[Lin and Sinnamon, arXiv:2007.13155v1, §1, (1), p. 1](https://arxiv.org/pdf/2007.13155#page=1) applies to the positive definite row Gram matrix of the nonempty nonsingular minor, giving the squared row-length bound.
[MIT 18.785, Fall 2019, Lecture 1, Definition 1.7 and Theorem 1.9](https://math.mit.edu/classes/18.785/2019fa/LectureNotes1.pdf#page=3) uses exactly the rational absolute values of (1).
The direct calculations above suffice for both steps.
I checked [Caracciolo, Sokal and Sportiello, arXiv:1105.6270v2, Appendix A, (A.7), p. 96](https://arxiv.org/pdf/1105.6270#page=96).
The source uses the inverse transpose, so swapping the two index sets and setting the determinant to one gives precisely the complementary minors above.
This is attribution for the local pairing proof.

I inspected [OpenAI, The abc conjecture, 11 December 2026](../literature/Ope26l/readme.md), [Theorem 2.1, pp. 9–10](../../literature/pdf/Ope26l.pdf#page=9), before comparing the [source unit](../literature/Ope26l/Yin_U001.md#ope26l-u001).
The single input is one integer **vector** \(z_i\in\mathbb Z^f\) shared by the alternatives, with \(\|z_i\|_\infty\le\exp(2H_i/k)\).
That bound does not imply the separate hypothesis on \(M_j\).
The source chooses sufficiently large \(k\) before \(F,A_0\), requires disjoint full-rank blocks over a totally imaginary field for every sufficiently large multiple of \(T_0\), and uses common certificate places, all-label differences and target identity jets.
It supplies the [Witt model](../../strategies/Yin_S_G0015.md#witt-jet-decoding) only.
Neither its obstruction nor the [tensor comparison, Theorem 9.1](../../literature/pdf/Ope26l.pdf#page=42) enters (4).

The [inverse expansion](../../claims/Yin_C_G0917_v147.md#obstruction) and [signed minors](../../claims/Yin_C_G0917_v148.md#statement) are comparisons.
Their [Hankel matrices and residues](../../claims/Yin_C_G0917_v146.md#forms) have no assumed identification with the frames here or determinant-one hypothesis in general.
Equation (5) alone gives no estimate in those polynomial parameters.
I found no unresolved source premise at the stated scope.
I did not audit the external proofs, the comparison theorems or proof-assistant code.
Separate local or target-dependent right factors and tensor output alone do not supply (2).
This review covers neither later revisions nor completion of the [individual](../../tasks/Yin_T_G0001_v1.md#contract) or [joint](../../tasks/Yin_T_G0002_v1.md#contract) unrestricted Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0928_v24.md#statement) | Whole claim under (1)–(3), with a fixed normalized saving only. |
| [Finding](#finding) | [Data](../../claims/Yin_C_G0928_v24.md#data) | Primitive normalization, quantifiers, factorization, separate primes and height cutoff. |
| [Finding](#finding) | [Ranks](../../claims/Yin_C_G0928_v24.md#ranks) | Prefix annihilators, two stable ranks and full output on each inherited sublist. |
| [Finding](#finding) | [Minor](../../claims/Yin_C_G0928_v24.md#minor) | Entire determinant argument, local costs, (4), sublist selection and constant 10. |
| [Finding](#finding) | [Compounds](../../claims/Yin_C_G0928_v24.md#compounds) | Both directions, Jacobi attribution, (5), parameter restrictions and endpoints. |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0928_v24.md#example) | All places, heights, determinant and value recovery for every odd prime. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0928_v24.md#limits) | Factorization boundary, original source model and lack of a Lehmer implication. |
| [Finding](#finding) | [v20 data](../../claims/Yin_C_G0928_v20.md#data) | Probe conventions and norms in (1) only. |
| [Finding](#finding) | [v18 targets](../../claims/Yin_C_G0928_v18.md#targets) | Conditional passage from prefix jets to values and target rank. |
| [Finding](#finding) | [v4 translation](../../claims/Yin_C_G0928_v4.md#witt) | Zero increment and label reduction for the value test. |
| [Finding](#finding) | [v4 index](../../claims/Yin_C_G0928_v4.md#derivatives) | Weight-zero coefficient in the strict index condition. |
| [Finding](#finding) | [v11 determinant](../../claims/Yin_C_G0928_v11.md#determinant) | Replacement and placewise choice in (10), with all v24 costs checked anew. |
