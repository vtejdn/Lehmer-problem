---
author: Yin
---

# Uniform upper bounds for the span of a short relation in C944 v7

## Finding

I found no gap in either upper bound in (1) for every fixed \(s\ge 2\), \(b\ge 1\) and \(\epsilon>0\), with the source scope below.
The comparison in (2) also follows at the stated scope of C944 v6.
The bounds apply to each minimal vanishing sublist with its own exponents.

I completed this independent review for Sheng Yin (Yin) at 2026-12-27T19:28 UTC as a delegated Codex reviewer in a separate context with no part in developing the proof.
I checked the entire 13,700-byte working [C944 v7](../../claims/Yin_C_G0944_v7.md#statement), SHA-256 `69E52036570950B512F9EFEB19C1104FABADB22ED03E2A95B98840B24E25FBA0`, before any assessment append.
I received the fixed input, the mathematical scope, the requested checks and the applicable work instructions.
I formed my initial findings from the candidate and the cited mathematical bodies with assessment histories withheld.
I then compared the relevant decisions, earlier findings, bindings and local source evidence.
I used no development dialogue or author defense.
This review makes no Claim or Task decision.

### Degrees and the original exponents

With the Smy08 convention both extreme coefficients of the primitive minimum have positive integral absolute values bounded by \(\exp\mu\).
For \(\mu<\log 2\) both have modulus one, so all conjugates of all powers in the proof are units.

The positive integers \([\mathcal A(\alpha^q):\mathcal A]\) attain their minimum.
Over \(\mathcal A(\alpha^q)\) at a minimizer, adjoining \(\alpha\) splits a separable binomial.
The ratios of its images to \(\alpha\) form a subgroup of order \(l\) in \(\mu_q\) because the base fixes every \(q\)-th root of unity.
Thus \(l\mid q\), the subgroup fixes \(z=\alpha^l\), and \(z^{q/l}=\alpha^q\) gives the reverse field inclusion.
The power equation bounds the ordinary degree of \(\alpha\) over \(\mathbb Q(z)\) above by \(l\), and extension to \(\mathcal A(z)\) bounds it below by \(l\).
For a finite number field \(K\), restriction of the group fixing \(\mathcal A\) to a finite Galois closure of \(K\) has fixed field the intersection of that closure with \(\mathcal A\).
Normality of this subgroup gives \([\mathcal A K:\mathcal A]=[K:K\cap\mathcal A]\) by the subgroup product formula.
Consequently \(d_\alpha=e lD\), \(d_z=eD\) for the respective rational degrees and \(d_z h(z)=d_\alpha h(\alpha)=\mu\).

For each use of AD07, a finite abelian subfield of \(\mathcal A\) containing the coefficients of the relative minimum retains its degree by irreducibility over the larger field.
One can also include \(\mathbb Q(\sqrt5)\) and apply Theorem 1.3 over this fixed quadratic base with discriminant five.
This gives an absolute positive constant in (3).
The right side of (3) has positive minimum on each bounded range of integral \(D\), forcing \(D\to\infty\).
Solving for \(e\) with \(\mu\le1\) gives the claimed \(O((\log D)^4)\).

Dividing by \(a_1\) puts all coefficients in \(F\).
The same splitting argument over \(F(z)\) gives \(l_0\mid l\), \(w\in F(z)\) and \(z=w^{l/l_0}\).
The tower through \(F(z)\) gives \(l\le [F(\alpha):\mathcal A(z)]=l_0[F(z):\mathcal A(z)]\le b l_0\).
Also \(D\le [F(z):\mathcal A]=n[F:\mathcal A]\) and scalar extension gives \(n\le D\).
Writing \(p=l/l_0\le b\), we have \(d_w\le p eD\) and \(h(w)=h(z)/p\), so \(d_w h(w)\le\mu\).
All these relative extensions have finite degree even when the base is infinite.

Writing an exponent as \(l_0 a+j\) with \(0\le j<l_0\) gives the coefficient multiplier \(w^a\in F(z)\) even for negative \(a\).
Independence of the first \(l_0\) powers of \(\alpha\) forces a zero sum in each occupied residue class.
Minimality of the actual sum forces one class, hence \(l_0\mid g\) and \(Xh(w)=Wh(\alpha)\).
In particular (3) gives \(1/h(w)\ll bD(\log D)^4\) on the tail.
Using the first estimate with \(\epsilon/2\) yields \(W/g\le X=o(D^{1+\epsilon})\) since \((\log D)^4=o(D^{\epsilon/2})\).
This uses the gcd of the given list throughout.

### Two cuts and the varying row

Across a largest gap of the normalized list the partial sums are opposite and nonzero.
They witness a nontrivial intersection of the two \(F\)-spans.
The union of the two chosen bases is dependent, and independence within each side forces every minimal dependence in the union to cross that gap.
Translation divides all its powers by the same nonzero element, preserving dependence and minimality.
Thus \(X/(t-1)\le T\le X\), regardless of the new coefficients.
Failure of the first bound supplies a subsequence with \(H=T h(w)\ge cD^\epsilon\) for some \(c>0\) and fixed \(r\le s\).
If \(r=2\), then \(w^T\in F\) implies \(D\le b\), already impossible on the tail.

The selected powers have coordinate rank \(r-1\) in the power basis over \(F\).
The \(n\) distinct conjugates give an invertible Vandermonde change to the evaluation matrix after extending scalars.
The fixed independent rows therefore have the same kernel line as the whole matrix.
Their signed maximal minors give a nonzero scalar in \(\overline{\mathbb Q}\) times a dependence vector with entries in \(F\) for the selected powers.
For a proper nonempty set of last-row columns the corresponding determinant terms sum to the same nonzero scalar times the restricted dependence evaluated at \(v\).
Vanishing would transport through the \(F\)-isomorphism sending \(v\) to \(w\), contradicting independence of that proper sublist.
This argument includes an appended copy of a fixed row.

A largest gap of the selected exponents is at least \(T/(r-1)\).
In any partition of the determinant terms into minimal vanishing blocks, the absence of a crossing block would force both partial sums at this second cut to vanish.
A crossing block therefore supplies a quotient \(c_v v^m\) with \(m\ge T/(r-1)\).
For permutations \(\sigma,\pi\) in that order and fixed entries \(v_1,\ldots,v_{r-1}\), this factor is \(\operatorname{sgn}(\sigma)\operatorname{sgn}(\pi)\prod_{i<r}v_i^{k_{\sigma(i)}-k_{\pi(i)}}\).
It lies in \(\mathbb Q(v_1,\ldots,v_{r-1})\) and stays fixed along with \(m=k_{\sigma(r)}-k_{\pi(r)}\) for the chosen pair.
The rows may be fixed anew at each sequence index.

### Uniform estimate for the signed products

For each appended row take \(E\) generated over \(\mathbb Q\) by that entry and the fixed entries.
The determinant terms belong to \(E\) even if the relation coefficients do not.
Repetition causes no increase in the bound \(d_E\le d_w^r\).
Reducing powers gives a spanning set of integral monomials, since the finite-dimensional domain generated by these entries over \(\mathbb Q\) is a field.
A rational basis chosen from this set spans a sublattice of the ring of integers of integral index.
The squared modulus of its embedding determinant is the absolute discriminant times the square of this index.
Bounding the determinant by the product of the row lengths and averaging over all embeddings gives (5), since each entry contributes at most \(2(d_w-1)h(w)\) after squaring.
Thus \(d_w\le D^2\) eventually and for \(u=\epsilon/(4r)\) the field cost is \(O_s(D^{\epsilon/2}(1+\log D))=o(H)\).

Two terms in a minimal block of size two have quotient \(-1\).
For a larger block of size \(N+1\le r!\), negate one term to obtain the nonzero sum of the other \(N\) units.
A vanishing proper subsum would contradict block minimality.
Every term has height at most \(rH\), so summing the individual heights bounds the projective height by \(O_s(H)\).
All finite orders are zero, and factoring out the sum at each embedding costs zero on average by its unit norm.
Consequently \(P\) equals the projective height, and C933 v53 (2) gives \(P=o(H)\).
The extra avoidance hypothesis of (3) there is unnecessary.
Projection onto two coordinates only decreases local maxima and gives the height of the quotient, unchanged by a sign.
A failure of uniformity in (6) would select violating entries, blocks and pairs along a subsequence with fixed \(N\) and a fixed positive lower bound for the quotient height divided by \(H\).
That sequence satisfies the same field and height bounds, contradicting (2).
This proves (7) simultaneously for the required choices without summing errors over \(n\).

### Transitivity and the component product

Put \(M=(r!)^2\).
A common ordered pair works for at least \(n/M\) vertices.
The common fixed factor cancels, giving \(m h(v/v')=o(H)\) uniformly there.
Division by \(m\ge T/(r-1)\) gives \(\tau=o(1)\) since \(H=T h(w)\).

The distance estimate only needs the triangle inequality for heights of quotients.
In fact \(\mathcal A(z^j)=\mathcal A(z)\) for every \(j\ge1\) by minimality of \(D\).
Thus \(F(w^j)\) contains \(F(z^j)=F(w)\), so two distinct \(F\)-conjugates of \(w\) cannot even have a torsion quotient.
The splitting field over \(F\) is finite Galois and acts transitively on the roots of the irreducible minimum.
It preserves the absolute heights of quotients and hence the graph for the single chosen threshold, even if it moves the chosen subset.
That subset is a clique, so every closed neighborhood has size at least \(n/M\).
There are at most \(M\) components.
On a shortest path of length \(a\), vertices at positions \(0,3,6,\ldots\) have disjoint closed neighborhoods because every subpath is shortest.
Thus \(\lfloor a/3\rfloor+1\le M\), giving the asserted diameter bound.

The product map on components commutes with the Galois action, so \([F(\gamma_B):F]\le M\) even if different products coincide.
The tower through \(F\) bounds the degree over \(\mathcal A\) by \(bM\).
Since \(n\le d_w\), the product has height at most \(d_w h(w)\le\mu\).
AD07 gives a uniform positive lower bound for nontorsion elements in this finite range of relative degrees, so every such product is eventually a root of unity.
For \(v\in B\) the product of the quotients \(v/v'\) over \(v'\in B\) then has height exactly \(|B|h(w)\).
Summing the path bounds gives at most \(3M\tau |B|h(w)\), impossible since \(h(w)>0\) and \(\tau\to0\).

### Source evidence and scope

I checked the height normalization against the Smy08 unit for arXiv math/0701397v2 and accepted the rational-base specialization of AD07, ESI 1848, Theorem 1.3 on manuscript page 3, at its recorded depth.
I checked the compression directly and compared the selected C345 v775 finding for that calculation alone.
The first 35,125 bytes of the current C933 v53 through line 566 have SHA-256 `14BECD9E553A4EF18ACE791E33ABC36D7CE59DDB38AC24B1CD23628A6C024144`, exactly the prefix inspected in R1994.
One additional newline separates it from the assessment history.
I used R1994 for the unchanged proof of (2) and checked the application, including the passage from independent summands to the subsum hypothesis and the sequential quantifiers.
In that passage a basis component missing the support of the sum would give a forbidden zero subsum.
Successive exchanges along a shortest path bring any prescribed summand into the support, allowing the singleton bounds to cover the embedding maximum.

The Ope26u unit has SHA-256 `62406C8761A07EA0C2B0E012BA5BBECFB3C901C6E57BFDAB0FA4BE84C778399B`, as in R1994.
I accept (J) at the recorded statement and applicability depth for revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
The two equal number fields in that application have relative degree one and zero relative charge.
The fixed positive \(u\) makes the cost negligible for every fixed multiplier at that rate.
The logarithmic Jacobians come from a fixed finite list before the maximizing choice at each place, which the eventual assertion permits.
The external comparison concerns the final higher \(abc\) theorem and supplies no separate challenge comparison for (J).
I found the cited source evidence sufficient for these uses.
I relied on the local inspection records and performed no new audit of external proofs, proof-assistant replay or external verification.

The 17,414-byte prefix of C944 v6 matches R2359.
Its first inequality gives the lower side of (2) since \(\log(D+W/l)\ge\log D\).
That comparison retains the separately reviewed inputs of v6 and their external verification limits.
Neither upper bound uses that lower estimate.
Within any minimal vanishing sublist, coefficient ratios are quotients of the original ratios, so their field degree stays at most \(b\).
The separate spans give no control on the distances between disconnected sublists.
The argument supplies no relation of bounded length for a general polynomial and gives no verdict on the unrestricted total logarithmic Mahler measure problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C944 v7 question](../../claims/Yin_C_G0944_v7.md#origin) | I checked the proposed determinant mechanism and the stated reach of the argument. |
| [Finding](#finding) | [C944 v7 statement](../../claims/Yin_C_G0944_v7.md#statement) | I checked all quantifiers of (1), the sublist conclusion and the separate comparison (2). |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0944_v7.md#powers) | I checked (3) and (4), the residue classes, the original gcd and selection across the first gap. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G0944_v7.md#units) | I checked (5) and (6) for the actual rational fields of the rows, including repetitions, unit heights and uniformity. |
| [Finding](#finding) | [Last row](../../claims/Yin_C_G0944_v7.md#last) | I checked the rank, the cofactor line, nonzero partial sums, crossing of the second cut and the common pair in (7). |
| [Finding](#finding) | [Components](../../claims/Yin_C_G0944_v7.md#graph) | I checked transitivity, neighborhood sizes, diameter, the product orbit and the final height contradiction. |
| [Finding](#finding) | [Range](../../claims/Yin_C_G0944_v7.md#limits) | I checked the fixed parameters, the absence of a coefficient height bound and the remaining range. |
| [Finding](#finding) | [C345 v775](../../claims/Yin_C_G0345_v775.md#compression) | I checked the cyclic radical group, equality of ordinary and relative degree losses and preservation of total measure. |
| [Finding](#finding) | [Compression decision](../../claims/Yin_C_G0345_v775.md#decision-phase-conductor-power-degree-reviewed) | I checked the selection of the exact power argument. |
| [Finding](#finding) | [R562 v916](Yin_R_G0562_v916.md#finding) | I compared the independent finding on the minimizing power and abelian intersection. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimum, leading coefficient, natural logarithms and absolute height. |
| [Finding](#finding) | [AD07 edition](../literature/AD07/readme.md#edition) | I checked the ESI preprint identification and theorem locator. |
| [Finding](#finding) | [AD07 Theorem 1.3](../literature/AD07/Yin_U001.md#theorem-1-3) | I checked the discriminant condition and the powers of both logarithms. |
| [Finding](#finding) | [AD07 rational base](../literature/AD07/Yin_U001.md#rational-base) | I checked finite abelian descent at the exact relative degree for both the minimizing power and the product. |
| [Finding](#finding) | [C933 v53](../../claims/Yin_C_G0933_v53.md#statement) | I applied (2) with the fixed summand count, the projective height and the varying number field cost. |
| [Finding](#finding) | [Independent sums](../../claims/Yin_C_G0933_v53.md#proof) | I checked the role of the ultraproduct constants in the proof underlying (2). |
| [Finding](#finding) | [Jacobian step](../../claims/Yin_C_G0933_v53.md#jacobian) | I checked the finite list, evaluation bounds and place choices in (12). |
| [Finding](#finding) | [Local cost](../../claims/Yin_C_G0933_v53.md#relaxation) | I checked the use of the single prime penalty and the conclusion (16) for independent terms. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0933_v53.md#reduction) | I checked the passage to a support of the sum and the singleton estimate (18). |
| [Finding](#finding) | [Subsum condition](../../claims/Yin_C_G0933_v53.md#subsum) | I checked the exchange argument, summation over the prescribed indices and sequential uniformity. |
| [Finding](#finding) | [C933 sources](../../claims/Yin_C_G0933_v53.md#inputs) | I checked the precise scope of reliance on the arithmetic Jacobian inequality. |
| [Finding](#finding) | [C933 decision](../../claims/Yin_C_G0933_v53.md#decision-fixed-sum-truncation) | I checked the selection of (2) and its independent review. |
| [Finding](#finding) | [R1994](Yin_R_G1994_v1.md#finding) | I matched the reviewed prefix and used its independent coverage of (2) and the associated source interfaces. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | I identified the pinned family 383 declaration used for (J). |
| [Finding](#finding) | [Ope26u height](../literature/Ope26u/Yin_U001.md#normalization) | I checked the embedding multiplicities and the single degree normalization for unit coordinates. |
| [Finding](#finding) | [Ope26u Jacobian inequality](../literature/Ope26u/Yin_U001.md#jacobian) | I checked the equal-field statement with varying absolute degree and eventual choices at every place. |
| [Finding](#finding) | [Ope26u conventions](../literature/Ope26u/Yin_U001.md#jacobian-conventions) | I checked the fixed rate, weight convention and one charge per selected tuple. |
| [Finding](#finding) | [Ope26u evidence](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | I retained the statement and applicability scope of the Jacobian input. |
| [Finding](#finding) | [External comparison](../literature/Ope26u/Yin_U001.md#evidence) | I checked which theorem the reported solution comparison covers. |
| [Finding](#finding) | [C944 v6](../../claims/Yin_C_G0944_v6.md#statement) | I checked the parameter match and the lower bound used only for comparison in (2). |
| [Finding](#finding) | [C944 v6 decision](../../claims/Yin_C_G0944_v6.md#decision-relations-over-the-abelian-closure) | I checked the adopted lower estimate and its separate input requirements. |
| [Finding](#finding) | [R2359](Yin_R_G2359_v1.md#finding) | I matched the v6 prefix and checked the scope of the finding on the lower estimate. |
