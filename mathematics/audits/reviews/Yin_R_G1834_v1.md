---
author: Yin
---

# Independent review of integral first returns and the trace test

<a id="finding"></a>
## Whole-proof finding for C926 v35

At 2026-12-15T09:00 UTC I found the [fixed claim](../../claims/Yin_C_G0926_v35.md#statement) mathematically supported throughout, including the separate nonorthogonal criterion and the uniform estimates.
I verified the working-file SHA-256 `B91CCB74B2CF8E8F151482A27AD2D5E00733A3F12463A95AA41AEEA0D4286E77` before inspection.
This finding covers lines 1–418 before any decision append.
It makes no Claim or Task decision.

I reviewed for Yin as a separate agent outside proof development, with no collaborator dialogue, author defense or repair role.
I read the assignment, rules, selected Task, joint contract and allocation, then the candidate and the mathematical inputs.
I formed my first findings before consulting prior verdicts.
I then compared the relevant decisions, earlier findings and bindings at the scopes below and checked the cited sources.
There was no project erratum file.

### The two scalar multipliers

In the orthogonal splitting, the singular vector blocks give an orthogonal extension of the contraction \(C\).
Multiplication on the input side by \(M\oplus I\) gives the required compression \(U\), least singular value at least one and absolute determinant \(e^{\mathcal E(U)}\).
Keeping \(K\) internal preserves its block and gives the original transfer by external compression.
For the extended transfer, the squared input and output norms on the circle have the same internal contribution \(\|y\|^2\).
Consequently every external singular value is at least one wherever the internal inverse exists.
Their product bounds the norm of every exterior power, and orthogonal compression contracts each exterior power.

Eliminating \(zD_U-I\) gives the plus sign in (1), while factoring out the extension gives the lower diagonal block \(zI-D'\), proving (9) with the stated sign.
The inverse compression \(D'\) is contractive, so the monic numerator has mean log modulus zero.
The denominator has constant term of modulus one and nonnegative mean log modulus.
Both logarithms are integrable even at circle zeros, so the almost everywhere comparison suffices for (8).
On the circle \(\lvert\det(zI-D')\rvert=\lvert\det(I-zD'^*)\rvert\).
Off a finite set the proposed multiplier thus has modulus \(1/\lvert\det S_{\widetilde U}(z)\rvert\).
Its denominator has no interior zero and its numerator clears all interior transfer poles by the adjugate identity.
Boundedness on the punctured circle rules out a boundary pole of the scalar or any product entry.
The maximum principle applied to scalar matrix elements gives (7), with the required real coefficients and value at zero.
Rationality after removal gives analyticity on a neighborhood of the closed disk.

### The criterion with its own hypotheses

For the algebraic direct sum, the blocks of both lattice automorphisms preserve the indicated integral lattices in (1).
The inverse relation uses the forward internal output \(y\) as the inverse input and \(zy\) as its output.
For nonzero \(z\) outside both finite exceptional sets this gives a left inverse, hence both identities in (10) rationally.
No metric property of the splitting enters.

On the circle the product of the analytic contractions in the indicated order is \(q(z)\overline{r(z)}I\) by reality and continuity.
The nonconstant scalar coefficient sequences each have squared norm at most \(b=1-c^2\), so the real part of the mean scalar product is at least \(c^2-b\).
Expanding the squared difference in (11) and integrating thus costs at most \(4b\|x\|^2\).
Both expansions in that difference use powers of \(\bar z\).
Analyticity on a neighborhood gives uniform convergence for these integrations.
For \(i\ne j\) the two stacked coefficients form a contraction by the integrated column inequality.
The column times its adjoint is a positive contraction, so subtracting \(I/2\) bounds its off-diagonal block by \(1/2\).
Replacing \(U_j^*\) by \(V_j\) costs at most \(2\sqrt b\) by (11).
The reverse order follows by interchanging the two functions and inverting the circle variable.

In either order the only term of total index \(i+j\) in the convolution has multiplier \(c^2\).
Among smaller totals only equal indices survive.
For \(i=j\) their cost is at most \(bM\), and \((1+bM)/(1-b)=M\) for \(M=(1-2b)^{-1}\), including the bound at index zero.
For unequal indices only the largest common index can use one constant coefficient, costing at most \(c\sqrt b M\), with at most \(bM\) left.
The scalar contractions give \(c\le1\).
The two lower bounds for \(c\) give respectively \(b\le0.02\) and \(b\le0.002\).
Using \(0.142\) and \(0.045\) for the corresponding square-root upper bounds in (13) gives
\[
 \frac{0.784+0.162/0.96}{0.98}<0.973<0.99,\qquad
 \frac{0.590+0.047/0.996}{0.998}<0.639<0.9 .
\]
These strict comparisons with the respective lower bounds for \(\gamma\) force both integral products to vanish, including at the allowed endpoints and at \(b=0\).

For fixed \(j\), the expansion of \(T(1/z)S_j\) at infinity and that of \(S(z)T_j\) at zero each reduce to one term.
Each equality extends rationally before the two are combined, so no overlap of the two series domains is required.
This gives \(S_jT_jS_j=S_j\) and the reverse identity.
The two families of integral idempotents annihilate distinct members within each family, and either detects precisely the common nonzero indices.
Directness of their images bounds the number of such indices by \(\dim R\).
Polynomiality now permits evaluation of (10) and gives both sums in (2), \(B^{-1}=T(1)\) and \(BP_i=S_i\).
This part needs neither irreducibility nor a slope bound.

### Irreducibility and the integral levels

For the orthogonal application the general estimate (1) of v1 applies even to a nonnormal automorphism.
I checked the primitive minima, nesting by submodularity and the extreme slope bounds for sublattices and orthogonal quotients.
In the common flag bases every upward position counts exactly its intervening cuts.
At exterior degree equal to the number of upward positions, the unique maximizing selection takes all positive increases.
Triangular factors cannot raise weight, and the diagonal actions preserve a nonzero decomposable rank-one block.
Its integral entries and the primitivity of the tensor of primitive generators give an integral nonzero scalar.
Orthogonal lifts leave this block unchanged, so the primal and dual wedge bounds charge the full sum of increases to \(\eta\).
Every proper cut is crossed by irreducibility, giving \(\lambda_b-\lambda_1\le\eta\), also for one slope.

The extension \(ZE\) preserves the norm of \(Z\) and is integral on \(L\).
Its kernel is primitive and its rank-\(s\) image has volume at least \(e^{s\lambda_1}\) even without saturation.
The source quotient has volume at most \(e^{s\lambda_b}\).
The induced map has absolute determinant at most \(\|Z\|^s\), giving \(\|Z\|\ge e^{\lambda_1-\lambda_b}\ge e^{-\eta}\) as required for the use of v27.
Unimodularity gives equal expansion in both directions and \(c=\gamma=e^{-\eta}\ge e^{-0.01}>0.99\) is admissible.

Under the criterion with irreducibility, vanishing before step \(i+1\) places every positive level through \(i\) in \(K\).
The residual \(FA^{i+1}x=(FA)^{i+1}x\) has every forward iterate in \(K\) by the later zero coefficients.
Its rational forward span must vanish.
The levels therefore span a nonzero invariant rational space, hence all of \(V\).
Applying \(EA^{-k_0}\) at the lowest remaining level kills every higher level, and the \(P_i\) isolate its individual coefficients.
This proves uniqueness and recovers integral coefficients successively because the inverse, the projection and all \(P_i\) are integral.
There is no residual lattice index.
The positive levels fill \(K\), so \(D_A\) shifts them to zero and block elimination yields (5) with \(S(z)=BD(z)\).
Exchanging the summands for the other diagonal block uses the orthogonal hypotheses anew.
They also hold for the inverse, which has the same invariant subspaces.
The standalone criterion gives no automatic multiplier hypothesis for the exchanged splitting.

### Expansion, powers and scope

The projection identities give \(D(w)^{-1}=D(1/w)\) and \(D(z)=T(1/w)S(wz)\) on the circle.
Submultiplicativity of the exterior norms and invariance of probability arclength give the uniform \(2\eta\) bound by (8) in both directions.
Averaging \(B=S(w)D(1/w)\) gives \(3\eta\).
The positive Gram operator \(G=\sum P_i^*P_i\) makes the ranges orthogonal since the projections resolve the identity.
On each range \(D(w)\) acts by a scalar of modulus one, so its determinant has modulus one.
In the original metric the sum of absolute log singular values is therefore at most \(4\eta\).
Each log lies in \([-2\eta,2\eta]\).
The scalar exponential bound followed by the trace norm triangle inequality gives \(\|G-I\|_1\le8e^{4\eta}\eta\).
On the spectral interval \([e^{-4\eta},e^{4\eta}]\) the logarithm has derivative at most \(e^{4\eta}\).
The two half-power costs sum to half the absolute log sum for \(G\), at most \(4e^{8\eta}\eta\).
Thus \(3+4e^{0.08}<8\) suffices uniformly, including zero expansion.

For \(J^2=I\), the polar isometry conjugates \(W\) to \(W^{-1}\) and hence \(W^{-1}\) to \(W\).
This gives \(J^*WJ=W\), making the opposite eigenspaces orthogonal.
Since \(\lvert\det J\rvert=1\), the two half-power costs total \(\tau\).
The unit equation makes multiplication invertible on the order.
Normality in the original metric gives expansion \(h\mu\) with all conjugates counted and no degree division.
The measure is positive by the irreducible nonzero case of Kronecker's theorem.
The metric change gives the bound \(h\mu+\tau\) for the ambient power, and degree preservation gives its irreducibility.
The diagonal block traces therefore vanish and sum to the field trace.
For an orthogonal idempotent \(\tau=0\), and multiplying the formal logarithmic derivative by \(p\) kills each indicated coefficient through the degree, with an empty prefix allowed.
A common divisor \(a>1\) of all return times would make the reversed determinant a polynomial in \(z^a\).
It has positive degree and no zero root, so rotation gives distinct conjugates of \(\alpha^h\) with equal \(a\)-th powers, contrary to the degree at \(ha\).
A single time would then be one, impossible by (3) with \(K\ne0\).

The last companion column contains the negatives of all lower coefficients, giving rank \(g\) on the reciprocal space of degree \(2g\).
The remark about a trace prefix concerns that observation space.
A prefix of length \(k\) has rank \(\min(k,g)\) for equality testing, and a vanishing prefix reaching \(g\) would force \(P=X^{2g}+1\), excluded here.
The argument uses the full integral action and inverse.
For a specified power in (6), a nonzero trace excludes every nontrivial integral idempotent with \(\tau\le1/100-h\mu\).
Vanishing gives no construction.
The two costs in the final comparison follow from the singular pairs \(\sqrt{1+t^2}\pm t\).
For \(m\) copies of \(1/m\), the involution cost tends to one and the angle cost to zero.
This is a comparison of lists only.

The trace conclusion alone would fail exactly if some admissible power and idempotent met the cost bound with nonzero trace.
To disprove existence of qualifying splittings on a subsequence of every shrinking family, one would need a genuine shrinking family with no such subsequence.
Failure of the separate uniform rigidity implication in v31 would require genuine power-preserving unit companions with positive \(\mu\to0\), nontrivial integral idempotents of angle cost tending to zero and no nontrivial rational decomposition permuted by the companion.
Either kind of genuine shrinking family would itself meet the small-measure alternative.
Neither the list comparison nor the allowance of mixed return times gives such a family.
The claim proves neither alternative of the unrestricted Task.

### Source checks and prior evidence

I checked AJL16 v2, §2.1, (2.1)–(2.2), directly with variable \(1/z\) and matrices \(D_U,J_U,H_U,C_U\) in that order.
The AJL16 and AJL17 source units concern complex factorizations only.
The comparison with C868 v3 uses its first differing coefficient, with no transfer of its identity constant term or metric assumptions.
I checked Robinson's Theorem 2 against the singular vector blocks after complexification and Smyth's single-root Jensen formula against both polynomials in (9).
I accept the latter formula and the measure-one characterization for irreducible units at the checked statement level.
The finite dilation is verified directly.
I found no missing substantive source input and did not audit the original papers in full.

I checked the cited common basis theorem, the finite-fibre passage and the singular-value comparison against the retained editions.
R1491 covers the general crossing estimate, with its source recheck superseding the initial caveat about Grayson's Lemma 1.15.
R1807 covers the quotient argument in v27, and R1827 covers the angle formula and involution blocks.
I consulted R1668 and R1091 only for the observation and series comparisons.
None of these earlier findings covers the new return argument.
The S16 target in the provenance section identifies the lattice route but at inspection did not state the splitting question explicitly.
The question is stated in C926 v31.
This locator qualification has no effect on the proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0926_v35.md#statement) | Lattice, expansion, integral splitting, transfer germs, (1)–(3), both families and both diagonal blocks in each direction. |
| [Finding](#finding) | [Induced expansion](../../claims/Yin_C_G0926_v35.md#induced) | Both constants in (4), simultaneous metric, no irreducibility of the return map assumed and (5). |
| [Finding](#finding) | [Power test](../../claims/Yin_C_G0926_v35.md#powers) | All hypotheses and quantifiers of (6), changed metric, prefix, number of indices and greatest common divisor. |
| [Finding](#finding) | [Origins](../../claims/Yin_C_G0926_v35.md#origins) | Series comparison, integral-map input, realization convention and limits of factorization results. |
| [Finding](#finding) | [Multipliers](../../claims/Yin_C_G0926_v35.md#transfer) | Dilation, compression, (7)–(9), circle integrability, removable singularities and real normalization. |
| [Finding](#finding) | [Independent criterion](../../claims/Yin_C_G0926_v35.md#criterion) | Both pairs of sufficient bounds on the algebraic direct sum, scope of irreducibility and application of the slope estimate. |
| [Finding](#finding) | [Rational inverse](../../claims/Yin_C_G0926_v35.md#inverse) | Both orders of (10), analyticity, reality, integrated difference, column inequality and (11)–(12). |
| [Finding](#finding) | [Coefficient induction](../../claims/Yin_C_G0926_v35.md#induction) | Both product orders, diagonal bound, strict thresholds in (13), separate germ identities, finiteness and integral inverse. |
| [Finding](#finding) | [Integral levels](../../claims/Yin_C_G0926_v35.md#tower) | Residual, invariant span, separation, lattice equality and nilpotence including the permissible exchanges. |
| [Finding](#finding) | [Determinant](../../claims/Yin_C_G0926_v35.md#determinant) | Schur complement, nilpotent factor and reversed polynomial for the criterion with irreducibility. |
| [Finding](#finding) | [Uniform bounds](../../claims/Yin_C_G0926_v35.md#expansion) | Circle averages, determinant modulus, Gram operator, trace norm and all metric constants. |
| [Finding](#finding) | [Involution and trace](../../claims/Yin_C_G0926_v35.md#change) | Polar identities, expansion after conjugation, degree and trace, formal coefficients and return-time obstruction. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0926_v35.md#scope) | Complete action, prefix information, two angle expressions, asymptotic list example and lack of an existence conclusion. |
| [Finding](#finding) | [C926 v1](../../claims/Yin_C_G0926_v1.md#statement) | Exterior expansion, general inequality (1), slope convention and normal case only. |
| [Finding](#finding) | [Filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive minima, submodularity, quotients and decomposable primal and dual bounds. |
| [Finding](#finding) | [Crossings](../../claims/Yin_C_G0926_v1.md#crossings) | Flag bases, all cuts, integral extremal component and orthogonal lift comparison. |
| [Finding](#finding) | [C926 v27](../../claims/Yin_C_G0926_v27.md#integrality) | Rank and volume proof of (4) only, with the expansion substitution checked in v35. |
| [Finding](#finding) | [C926 v31](../../claims/Yin_C_G0926_v31.md#statement) | Location of the integral splitting question only. |
| [Finding](#finding) | [Angle cost](../../claims/Yin_C_G0926_v31.md#angle-cost) | Definition on an integral decomposition. |
| [Finding](#finding) | [Involution blocks](../../claims/Yin_C_G0926_v31.md#metric) | Graph volume and the paired singular values in (6) and (8) of v31. |
| [Finding](#finding) | [Companion class](../../claims/Yin_C_G0926_v31.md#companion) | Unit, metric and degree assumptions for the scope comparison only. |
| [Finding](#finding) | [Splitting question](../../claims/Yin_C_G0926_v31.md#scope) | Full observation, uniform rigidity and subsequence supply as distinct questions. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal convention, degree and nontorsion assumptions. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0910_v16.md#observations) | Free directions and rational affine rank of the full companion column. |
| [Finding](#finding) | [Trace data](../../claims/Yin_C_G0910_v16.md#rank) | Power prefix equivalence and saturation only. |
| [Finding](#finding) | [C868 v3](../../claims/Yin_C_G0868_v3.md#statement) | M1 hypotheses and conclusion for comparison only. |
| [Finding](#finding) | [Series comparison](../../claims/Yin_C_G0868_v3.md#matrix-column-determinant-gap) | Column estimate and identity at the first differing coefficient only. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Jensen, circle zeros, total measure and the irreducible measure-one case. |
| [Finding](#finding) | [Smy08 v2](../../literature/pdf/Smy08.pdf#page=1) | Printed p. 322, (1)–(2), single-root formula and Kronecker statement at the specified scope. |
| [Finding](#finding) | [Rob18 v1](../../literature/pdf/Rob18.pdf#page=2) | Theorem 2, contraction and Halmos block formula only. |
| [Finding](#finding) | [AJL16 v2](../../literature/pdf/AJL16--arxiv-v2.pdf#page=4) | Section 2.1, (2.1)–(2.2), variable and block convention only. |
| [Finding](#finding) | [AJL16 context](../literature/AJL16/Yin_U001.md#ajl16-u001) | Theorem 3.1, complex rational factors only. |
| [Finding](#finding) | [AJL17 context](../literature/AJL17/Yin_U001.md#ajl17-u001) | Theorem 3.5, complex finite impulse response factors only. |
| [Finding](#finding) | [Gra84](../literature/Gra84/Yin_U001.md#gra84-u001) | Section 1 lattice sign, quotient metric and slope convention. |
| [Finding](#finding) | [Finite fibres](../literature/Gra84/Yin_U001.md#finite-fibres) | Saturation and index in Lemma 1.15. |
| [Finding](#finding) | [Grayson scan](../../literature/pdf/Gra84.pdf#page=10) | Printed p. 608, finite-to-one assertion of Lemma 1.15. |
| [Finding](#finding) | [Tay92](../../literature/pdf/Tay92--april2021.pdf#page=38) | April 2021 edition, Theorem 5.2 on p. 30 after refinement to maximal flags. |
| [Finding](#finding) | [FH24 v1](../../literature/pdf/FH24.pdf#page=3) | Selected formulas on pp. 3–7 for idempotent and involution blocks, including the reciprocal pair on p. 7. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Independent coverage of v1 through the crossing estimate and its attribution. |
| [Finding](#finding) | [R1491 correction](Yin_R_G1491_v1.md#source-recheck) | Grayson finite fibres and saturation only. |
| [Finding](#finding) | [R1807](Yin_R_G1807_v1.md#finding) | Independent coverage of (4) of v27, including nonsaturated images. |
| [Finding](#finding) | [R1827](Yin_R_G1827_v1.md#finding) | Independent coverage of the v31 angle and singular-value formulas and FH24 comparison. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the reciprocal observation space and prefix rank. |
| [Finding](#finding) | [R1091 v3](Yin_R_G1091_v3.md#matrix-whole-proof-finding) | First-coefficient comparison in the reviewed matrix argument only. |
| [Finding](#finding) | [Selected Task](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Effective scope of the individual assignment. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive convention and unrestricted alternatives for comparison. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure, polynomial domain and both completion criteria. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 full arithmetic observation requirement. |
| [Finding](#finding) | [S16](../../strategies/Yin_S_G0016.md#threshold) | Lattice route locator in the provenance only. |
