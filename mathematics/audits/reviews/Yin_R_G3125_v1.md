---
author: Yin
---

# Independent review of signed trace residues and critical points across all levels

## Finding

I found no mathematical gap in the full statement and argument of Yin_C_G1019_v3, including the strict total bound, both sharpness assertions and the conditional range (6).
Under the strict record hypotheses and (5), no \(A-cB\) with \(c\ne0\) has a repeated root outside \([-2,2]\) that is an algebraic integer of degree at most \(D\).
It gives no existence result for such points and leaves the unrestricted Mahler measure problem open.
This finding covers an intermediate Claim only.

Sheng Yin is the human record author.
I performed this review as a separate agent in a fresh context at `2027-01-01T01:56` UTC and took no part in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1019_v3.md` with SHA-256 `238EE0A855F3D2698AF6E3AB03EBBF28E133B44F057F4EA28FE0DB2882D95841` over its original bytes.
I formed my first findings from the candidate and the mathematical passages of its inputs with assessment histories withheld.
I then checked the relevant input decisions, the corresponding parts of R1890 and R2890 and the recorded source evidence.
I used no development discussion, author defense or earlier verdict on this candidate.

### Normalization and the polynomial identity

The probability integral in Den09, arXiv:0905.0604v1, §1, pp. 1–2, fixes the natural logarithm convention.
The root sum follows from Hay59, TIFR electronic edition, Part I, §1.2, printed pp. 3–4, (1.2).
Removing a power of the variable leaves the mean unchanged and makes the center value nonzero.
The interior corrections cancel the negative logarithms in the center value, and each boundary zero contributes an integrable logarithm with zero correction.
This retains the term \(\log|\operatorname{lc}Q|\) even for a constant.
Each trace root gives the factor \(z^2-tz+1\) in the lift with the same multiplicity.
Its two roots have product one and have equal modulus precisely for \(t\in[-2,2]\), including double roots at the endpoints.

In (1) the two minors for an index set \(I\) occur as \(\overline{\det V_I}\det U_I\).
Each selected coordinate removes one factor \(X-t_i\), even when other coordinates have the same value.
Summing the leading coefficients gives \(\det(V^*U)=1\), so the degree is exactly \(n-r\), with \(W=1\) for \(r=n\).
The isometry \(L_0\) carries the idempotent to \(L_0PL_0^*\), giving \(J^2=I\).
After factoring \(I-zZ\), reversing the rectangular factors and using \(V^*U=I_r\) gives the average of the two scalar fractions in the proof.
Their common denominator is \(1-t_i z+z^2=z(X-t_i)\) and the averaged numerator is \(1-z^2\).
Multiplication by \(z^n\prod_i(X-t_i)\) leaves \(z^{n-r}W(X)\) times \((1-z^2)^r\).
Equality for small nonzero \(z\) proves (7) everywhere, so coincidences and singular resolvent values introduce no exceptions.
Inverting the zeros preserves each reciprocal pair and the \(r\) extra copies of each sign.

### Volume and strictness

In the orthogonal range decomposition, the nonzero part of \(PP^*\) is \(I+CC^*\).
For each positive singular value \(\gamma\) of \(C\), the two singular values of the reflection block have product one and squared sum \(2+4\gamma^2\).
The larger is \(\sqrt{1+\gamma^2}+\gamma\), whose logarithm is \(\operatorname{arcosh}\sqrt{1+\gamma^2}\).
The remaining directions contribute zero logarithm, including the entire orthogonal complement of \(\operatorname{im}L_0\).

By (7) there are at most \(n-r\) expanding eigenvalues with multiplicity.
The indicated \(k\) largest ones admit an invariant subspace \(E\) by truncating Jordan chains, and the absolute determinant of the restriction gives the volume ratio on that subspace.
Thus the logarithm of this ratio equals the sum of the first \(h\) output costs, with zeros added as needed.
The volume ratios for \(J\) on \(E\) and \(Z\) on \(JE\) multiply.
For each matrix the squared ratio is a weighted mean of products of \(k\) squared singular values since the squared frame minors sum to its unit Gram determinant.
Both matrices have at least \(n\) singular values in \([1,\infty)\), so the first \(k\le n-r\) logarithms sum to at most the corresponding term on the right of (2).
This also covers \(k=0\).

For \(h\ge n\), equality requires each ratio separately to equal the product of all singular values above one.
In the Gram expansion every minor of positive weight must therefore include each expanding coordinate and omit each contracting coordinate.
Scaling one squared coordinate by \(1+t\) changes the Gram determinant of an orthonormal frame by \(t\) times the squared row norm.
The resulting projection lengths give containment and orthogonality even with tied singular values.

For \(|z_i|>1\), this forces \(f_i\in JE\) and \(g_i\perp JE\).
Since \(ZJ\) is invertible on \(E\) and \(Z\) is diagonal, the same assertions hold for \(E=ZJE\).
Hence \(g_i^*Jf_i=-e_i^*Pe_i=0\).
Every expanding right singular vector of \(J\) lies in \(E\) and has zero \(g_i\) coordinate.
Every contracting one lies in \(E^\perp\) and has zero \(f_i\) coordinate.
Both coordinates agree on \(\operatorname{im}L_0\), which contains all these vectors.
Together they span the lifts of the full two-dimensional blocks for positive \(\gamma\).
Consequently \(e_i\) belongs to the reducing complement on which \(P=P^*\) is an orthogonal projection.
There \(e_i^*Pe_i=\|Pe_i\|^2\), forcing \(Pe_i=P^*e_i=0\).
This verifies strictness even if just one of the two columns in the hypothesis is nonzero.

### Weights, common points and all critical levels

The rank-one choice gives \(V^*U=\sum_i w_i=1\) and \(\|U\|\|V\|=\sum_i|w_i|\).
A nonzero \(w_i=P_{ii}\) activates strictness at an exterior point even if other weights at that same point cancel it in the rational sum.
For the prescribed weights at \(2,-2\) the polynomial is \(X+2s\) and its cost is \(\log(s+\sqrt{s^2-1})\), also for \(s=1\).
Disjoint pairs give a block diagonal projection in paired coordinates and multiply the corresponding linear polynomials, giving equality for every \(h\) at once.

For (4) the distinct points give signed residues \(u_i-v_i\) with sum \(a-b>0\) and absolute sum \(a+b-2d_0\) since \(d_0=\sum_i\min(u_i,v_i)\).
Even a point of zero residue stays in the clearing product.
Off \(\mathcal S\), the function \(A/B\) is regular and nonzero and the point \(y\) has exactly one level \(c=A(y)/B(y)\).
Differentiation in characteristic zero lowers the order of \(A/B-c\) by exactly one.
Division by \(A/B\) and multiplication by the clearing product preserve that order.
Thus the pairs counted on the left of (4) correspond exactly to roots of the monic \(H\) off \(\mathcal S\), with the indicated multiplicities.
This proves finiteness also when \(H\) is constant.
Discarding roots on \(\mathcal S\) can only decrease the cost, and any nonzero exterior residue already makes (3) strict.
For \(0\le\epsilon=(b-d_0)/(a-d_0)<1\), the identity \(\cosh(2\operatorname{artanh}\sqrt\epsilon)=(1+\epsilon)/(1-\epsilon)\) gives the claimed term.
The two powers at opposite endpoints give the simple zero \(-2(a+b)/(a-b)<-2\) of \(H\) for \(0<b<a\), hence a double root at a nonzero level with exactly that cost.
The constant denominator example with a single input point gives zero on both sides for \(b=0\).

### Records and the degree range

At degree \(j\) and logarithmic measure at most \(\log 2\), the root product bounds the coefficient at degree \(j-i\) by \(2\binom ji\).
The constant two and finiteness in bounded degree give attained positive minima over all integer competitors as in C933 v35, (9).
Additivity and nonnegativity on integer factors rule out any proper factorization of a monic strict record.
Since the lift respects products, \(Q\) is irreducible over the rationals and has simple roots.
Positive measure gives an exterior trace, so a rational polynomial supported on the segment cannot share even one root with \(Q\).
Thus the distinct inputs cost exactly \(\mu\) for every \(p\), and at an exterior trace the normalized weight is \(p/(a-b)\).
This gives strictness in (9) since \((b-d_0)/(a-d_0)\le b/a\), independently of the rational leading coefficients and any shared padding.

A repeated exterior point at a nonzero level has both \(A(y)\) and \(B(y)\) nonzero.
The rational polynomials \(AB\) and \(A'B-AB'\) propagate nonvanishing and vanishing respectively to every rational conjugate.
Hence all conjugates are counted, possibly at different nonzero complex levels, each with multiplicity at least one.
For an algebraic integer of degree at most \(D\) the monic integer minimal polynomial lifts to degree at most \(2D\), with positive measure equal to the sum of those conjugate costs.
The lower bound \(M(2D)\) contradicts (9) even at equality in (5), including \(b=0\) and \(D=d\).

Under failure of the unrestricted gap the strict drops tend to zero.
Below \(\log 2\) the leading coefficient has absolute value one and a zero root would contradict minimality.
On the tail, Smy71, published 1971 edition, p. 169, applies to a root other than zero or one since the multiplicative measure is strictly below the real root greater than one of \(x^3-x-1\).
Reciprocity and the absence of roots at \(1,-1\) give even degree \(d'=2d\).
Pairing symmetric coefficients after division by \(z^d\) yields a monic integer trace polynomial because \(z^j+z^{-j}\) satisfies the recurrence with initial terms \(2,X\) and next term \(X\) times the current term minus the preceding one.

For C904 v321, (1), failure at every sufficiently large record would bound each increase of \(\log M\) on passing to the first degree attaining the minimum through half the degree.
The cap at one is inactive on such a failure.
The arguments \(x=\log d'\) of the bounds \(1/(x(\log x)^2)\) are spaced by at least \(\log 2\).
Since \(\int_{x_0}^\infty dx/(x(\log x)^2)=1/\log x_0\) for \(x_0>1\), the total increase of \(\log M\) is uniformly bounded.
This contradicts shrinking since the terminal bounded range has a positive minimum.
This gives the required selection with \(M(\lfloor d'/2\rfloor)=M(d)\).

The unnumbered Theorem of Vou96 in the author manuscript, §1, pp. 1, 3–4, applies to a nonzero root of \(Q^\sharp\) of degree \(d'\ge2\).
Irreducibility and positive measure exclude roots of unity and give \(d'h(\alpha)=\mu\).
For \(D=\lfloor d/2\rfloor\) and sufficiently large \(d'\), monotonicity and \(e^x-1\ge x\) for \(x=\log(M(d)/\mu)\) yield
\[
 M(2D)-\mu\ge M(d)-\mu\ge\kappa\mu>
 \frac{\log\log d'}{4\log^4 d'}.
\]
Under (6), \(u=\sqrt{b/a}\le\log\log d'/(32\log^4 d')\) is eventually at most \(1/2\).
Integrating \(1/(1-u^2)\) from zero gives \(2\operatorname{artanh}u\le4u\), at most half the displayed final bound.
The cutoff is uniform over the allowed polynomials and levels.

### Source scope

I found the recorded source evidence sufficient for the uses above.
I accepted the centered Jensen formula, Smyth's strict threshold and Voutier's theorem at the stated scopes using the cited local inspections.
The centered corollary and the boundary argument address the faulty electronic display in Hay59.
The constant endpoint qualification in the Smy71 inspection leaves the strict threshold applicable.
I used total logarithmic measure throughout, avoiding the normalized height issue recorded for Den09.
I did not inspect the original source files anew or independently audit the external proofs.
The earlier uniform estimate, positive weight result and integral splitting cost supply context only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1019 v3 context](../../claims/Yin_C_G1019_v3.md#origin) | I distinguished the cited comparisons from proof inputs. |
| [Finding](#finding) | [C1019 v3 compression](../../claims/Yin_C_G1019_v3.md#statement) | I checked the lift, multiplicities, all partial sums, strictness and the prescribed singular values in (1)–(3). |
| [Finding](#finding) | [C1019 v3 fibers](../../claims/Yin_C_G1019_v3.md#fibers) | I checked (4) for all nonzero levels and arbitrary common divisors, including sharpness. |
| [Finding](#finding) | [C1019 v3 records](../../claims/Yin_C_G1019_v3.md#records) | I checked the quantifiers in (5)–(6), the constant denominator and the conditional selection. |
| [Finding](#finding) | [C1019 v3 determinant](../../claims/Yin_C_G1019_v3.md#reflection) | I checked the minor expansion, the polynomial identity (7) and the spectrum with multiplicities. |
| [Finding](#finding) | [C1019 v3 volumes](../../claims/Yin_C_G1019_v3.md#volumes) | I checked the singular blocks, the invariant subspace, both equality criteria and the implication of (8) for both columns. |
| [Finding](#finding) | [C1019 v3 scalar case](../../claims/Yin_C_G1019_v3.md#sharp) | I checked the factorization of complex weights, zero weights and simultaneous equality on disjoint pairs. |
| [Finding](#finding) | [C1019 v3 critical points](../../claims/Yin_C_G1019_v3.md#derivative) | I checked the order at each admissible point, the sum of absolute residues and both endpoint examples. |
| [Finding](#finding) | [C1019 v3 arithmetic](../../claims/Yin_C_G1019_v3.md#degree) | I checked (9), all conjugates, integrality, the doubled degree and the constants in the final estimate. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment and (9) through irreducibility and eventual reciprocity of shrinking records. |
| [Finding](#finding) | [C904 v321 selection](../../claims/Yin_C_G0904_v321.md#statement) | I checked only the strict record hypotheses and (1) at original degree twice the trace degree. |
| [Finding](#finding) | [C904 v321 existence](../../claims/Yin_C_G0904_v321.md#comparison) | I checked the halving argument through existence of the selected sequence. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability arclength and natural logarithms in the preprint convention. |
| [Finding](#finding) | [Den09 root calculation](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient, zero roots and boundary zeros. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded signs, center hypothesis and boundary argument for (1.2) at radius one. |
| [Finding](#finding) | [Vou96 theorem](../literature/Vou96/Yin_U001.md#height) | I checked the recorded strict bound, degree range and total height normalization of the unnumbered Theorem. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold used through C933 v35 only for eventual reciprocity. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded edition and the scope of the coefficient lemma qualification. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I confirmed the selected support for (9) and the reciprocity input. |
| [Finding](#finding) | [C904 v321 decision](../../claims/Yin_C_G0904_v321.md#decision-grouped-degree) | I confirmed the selected support for (1) and the comparison through half the original degree. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the prior coverage of attainment, strict drops and reciprocity with the record argument. |
| [Finding](#finding) | [R2890](Yin_R_G2890_v1.md#finding) | I compared the prior coverage of the summable increases with the selection used here. |
| [Finding](#finding) | [C1019 v1 level cost](../../claims/Yin_C_G1019_v1.md#statement) | I checked the definition for a trace plus the variable as context. |
| [Finding](#finding) | [C1019 v1 uniform estimate](../../claims/Yin_C_G1019_v1.md#uniform) | I identified the earlier supremum over levels as motivation only. |
| [Finding](#finding) | [C904 v31 positive weights](../../claims/Yin_C_G0904_v31.md#statement) | I checked that the positive normalized case has absolute sum one and agrees after taking logarithms. |
| [Finding](#finding) | [C926 v31 splitting cost](../../claims/Yin_C_G0926_v31.md#angle-cost) | I distinguished the integral covolume expression from the singular values of this reflection. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the stated objective solely to delimit this intermediate review. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted domain, total measure and both alternatives for context only. |
