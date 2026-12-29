---
author: Yin
---

# Independent review of certificates for overlapping Walsh restrictions

<a id="finding"></a>
## Independent finding on C933 v219

At 2026-12-29T03:51 UTC I found the full [statement and proof](../../claims/Yin_C_G0933_v219.md#statement) valid for each fixed integer \(K\ge2\).
Every supported word has the certificate in (1), without any bound on the number of restrictions through one coordinate.
For pairs the distance conclusion for \(E\) needs only the two selection bounds.
For \(K\ge3\) it uses (2), and the conclusion for \(S\) in both cases uses the additional hypothesis on the layer of weight \(R\).

I reviewed the 8,228 bytes before assessment with SHA-256 `2C1CF1B6EC9A4247D16F453AA4C45485853270D14CA4978376FD05B43F3EA01C`.
I worked for Sheng Yin in a separate Codex context outside proof development.
I received the fixed input, scope and assignment context without proposer discussion or prior verdicts.
I formed and reported my first findings from the candidate and the necessary mathematical passages of v37, v38, v215 and v218 before consulting assessments, review findings and source evidence.

### Conditioning and the disjoint estimate

Write \(C\) for the unnormalized Walsh transform of \(c\).
At a frequency \((a,s)\) the padded array has transform
\[
  (-1)^{a\cdot x^0} C(t|_F,s).
\]
The remaining frequency of \(t\) witnesses nonvanishing, and every frequency on \(F\) occurs with each surviving \(s\).
The array is integral and its degree is at most \(\min(D,R+m)\), so \(r=\max(0,r_D-m)\) is admissible in v218 (1), including \(m>r_D\).
This also covers \(F=\varnothing\) and the one-point complement.

For each \(b\), Cauchy–Schwarz with opposite half weights on the two factors gives the multiplier \(\sum_x e^{-f_b(x)}\).
Its mean logarithm is \(mH\) since multiplication by each label permutes the averaging group.
Averaging \(f_b(x^0)\) over both variables gives zero, so one fixed padding word has nonpositive average over \(b\).
The trace cost satisfies \(DT_N\le6\mu D+g\log2\), and the degree loss costs \(2(r_D-r)\log2\le2m\log2\).
These give (3) on a common tail for all \(F,t\), since v218 (1) is uniform in the array, blocks and allowed \(r\).

### Arbitrary overlap and the limits

After substituting \(t|_F\), each surviving rule admits the pattern of \(t\) and excludes a pattern on a nonempty block.
Every remaining frequency in the displayed transform extends with \(t|_F\) to \(S\subseteq E\).
Thus the excluded pattern is missing even after padding.
There are only finitely many distinct rules on a finite cube, and repeats have no effect.
A maximal disjoint family meets every surviving block, so fixing its union decreases the maximum width by at least one.
A vacuous rule stays vacuous, and if no rule remains the construction can stop.
This applies also to the family of all actual projections of width at most \(K\).

In v215 (3) the minimum is over all signs and distinct labels at each fixed cardinality.
Since \(L-\log k\ge L-\log K\) for \(k\le K\), taking the common tail for those finitely many cardinalities gives \(A_j\gg L\) for every \(j\le K\).
A selected block of size \(k\le j\) has missing fraction at least \(2^{-k}\) and \(A_k\ge A_j\).
Hence its contribution in v218 (1) is at least \(2^{-j-1}A_j\) for sufficiently small \(\mu\).
Each block adds at most \(j\) bits, and \(H\ge\log2\) absorbs the fixed cost in (3).
Recomputing the slice from \(c\) gives the claimed recurrence with the current \(m\).

We have \(A_j\le A_1=\mathbb E_i|w_i|\le H\le A_1+\log2\).
Shifting by \(B/H\) and multiplying the \(K\) successive bounds gives
\[
 m\ll_K \frac BH\prod_{j=1}^K\frac H{A_j}
    =\frac B{A_2}\frac H{A_1}\prod_{j=3}^K\frac H{A_j}.
\]
The ratio \(H/A_1\) is eventually at most two, proving both bounds in (1).
One certificate suffices for the maximum distance to \(E\), since only its prescribed bits need be changed.
After division by \(\mu D\), \(g/(\mu D)\) vanishes at fixed \(P\).
The remaining factor for \(K=2\) is \(O(1/L)\).
For \(K\ge3\) condition (2) suffices, and its stated example follows from the bound \(O_K((\limsup_N H)^{K-2}/L^{K-1})\).
All these bounds are uniform over the allowed arrays, families and choices of \(t\).

### Distance to the actual support

Choose \(t\) of weight \(R\).
The remaining weight \(R-u\) is feasible, and every completion of that weight belongs to \(S\) by hypothesis.
The standard deviation of \(X\) is at most \(\sqrt D/2\) and \(|u-m/2|\le m/2\), giving the displayed mean distance bound in v219.
For \(R>D/2\) the excess is at most \(D^{2/3}+1\), negligible relative to \(\mu D\) at fixed \(P\).

For \(R\le D/2\) the empty block family in v218 (1) yields \(R\ge D-r_D-B/(2\log2)\ge D/3\) eventually.
Both bit counts are therefore at least \(D/3\) before exposure.
Since \(m\le D/12\) eventually under the stated alternatives, each prescribed bit has conditional probability at least \(1/4\).
The fraction \(\kappa\) of the layer in \(S\) is at least \(4^{-m}\), including \(m=0\).
Using v38 (5) with \(H_N=H-\log2\) and dropping the nonnegative \((D-2r_D)\log2\) gives the claimed bound on \((D-2R)H_N\).
Since \(H_N\gg L\), the relative deficit vanishes in the stated order of limits.
This rules out the \(6\mu D\) target in this class and gives no such transfer to arbitrary subsets of \(E\).

### Input evidence and scope

I checked the selected decisions and the relevant independent relationships and bindings of R1896, R1902, R2568 and R2571.
The mathematical bodies match their reviewed digests after allowing for the documented addition of the ODo14 citation key in v38.
The v218 comparison correctly identifies where the previous argument used a multiplicity bound.
Only the existence of a suitable fixed pattern is needed for its subsequent layer calculation.
The separation used here concerns the weights themselves, independently of the vertex constraints studied in v215.

I found no unresolved source issue for these uses.
The determinant estimate underlying v218 retains the external input limits of v38, including the recorded acceptance of Ope26u relative Theorem B for three terms over equal fields with one degree normalization.
I did not recheck the full upstream chains, reproduce external proofs or run formal verification.
This review concerns an intermediate Claim and does not establish (2) in general or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v219.md#origin) | Disjoint projection bounds and the previous use of overlap multiplicity. |
| [Finding](#finding) | [Certificates](../../claims/Yin_C_G0933_v219.md#statement) | All hypotheses, (1), both distance conclusions, (2), its sufficient condition and order of limits. |
| [Finding](#finding) | [Conditioning](../../claims/Yin_C_G0933_v219.md#slice) | Transform, integrality, nonvanishing, degree, common padding and (3). |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_G0933_v219.md#iteration) | Missing patterns, maximality, width decrease, shifted product and uniform bounds. |
| [Finding](#finding) | [Highest layer](../../claims/Yin_C_G0933_v219.md#layer) | Feasibility, variance, degree ranges, layer fraction and mean distance. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Individual research context only. |
| [Finding](#finding) | [Joint question](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure and unrestricted problem for comparison only. |
| [Finding](#finding) | [Cube](../../claims/Yin_C_G0933_v37.md#statement) | Unnormalized transform, sign convention and energy. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0933_v37.md#criterion) | The three inequalities in (9) on one array and the record quantifiers. |
| [Finding](#finding) | [Walsh inversion](../../claims/Yin_C_G0933_v37.md#degree) | Degree and normalization of the transform. |
| [Finding](#finding) | [Trace conventions](../../claims/Yin_C_G0933_v38.md#statement) | Relation between the trace and circle weights and the two normalizations of \(H\). |
| [Finding](#finding) | [Layer bounds](../../claims/Yin_C_G0933_v38.md#maximal) | Trace cost in (4) and integer top layer inequality (5) for \(R\le D/2\). |
| [Finding](#finding) | [Layer argument](../../claims/Yin_C_G0933_v38.md#layers) | Divisibility, layer fraction and central coefficient bound. |
| [Finding](#finding) | [Source limits](../../claims/Yin_C_G0933_v38.md#inputs) | Scope of the arithmetic input to the determinant estimate. |
| [Finding](#finding) | [Grid](../../claims/Yin_C_G0933_v215.md#test) | Polynomial hypotheses, dyadic labels and quotient weights. |
| [Finding](#finding) | [Signed separation](../../claims/Yin_C_G0933_v215.md#separation) | Uniform (3) for fixed cardinalities, arbitrary signs and distinct labels. |
| [Finding](#finding) | [Disjoint estimate](../../claims/Yin_C_G0933_v218.md#statement) | All labels, energy, missing fractions, common tail in (1), allowed degree loss and empty family. |
| [Finding](#finding) | [Projection comparison](../../claims/Yin_C_G0933_v218.md#consequences) | Distance contributed by disjoint bounded blocks. |
| [Finding](#finding) | [Previous overlap bound](../../claims/Yin_C_G0933_v218.md#layer) | Multiplicity restriction and the subsequent argument with one prescribed pattern. |
| [Finding](#finding) | [External revision](../literature/Ope26u/readme.md#edition) | Family 383 solution distinguished from its challenge. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Relative degree one with no exceptional polynomial obstruction for triples. |
| [Finding](#finding) | [Normalization](../literature/Ope26u/Yin_U001.md#normalization) | One degree normalization for the unit triple. |
| [Finding](#finding) | [External checks](../literature/Ope26u/Yin_U001.md#evidence) | Recorded basis and limits of acceptance. |
| [Finding](#finding) | [R1896](Yin_R_G1896_v1.md#finding) | Independent coverage of the v37 conventions and selection. |
| [Finding](#finding) | [R1902](Yin_R_G1902_v1.md#finding) | Independent coverage of v38 (4), (5) and the arithmetic inputs. |
| [Finding](#finding) | [R2568](Yin_R_G2568_v1.md#finding) | Independent coverage of v215 (3), including moving labels and fixed cardinality. |
| [Finding](#finding) | [R2571](Yin_R_G2571_v1.md#finding) | Independent coverage of v218 (1), its uniformity and the layer argument. |
