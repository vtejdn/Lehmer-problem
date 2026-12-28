---
author: Yin
---

# Rational isometries on strict degree records

<a id="finding"></a>
## Independent finding on C957 v1

At 2026-12-28T06:48 UTC I found all mathematical assertions of [C957 v1](../../claims/Yin_C_G0957_v1.md#origin) supported at their stated scopes.
I reviewed for Sheng Yin as a separate Codex agent outside proof development and repair.
I checked the entire working version before any assessment, with SHA-256 `4C50C99545EFF09B48EDB7CA5450275A01087B341B9C6A974589F927EE88D309`.
I first inspected the fixed text and the necessary mathematical inputs and reported my initial findings before consulting prior assessments, reviews or the cited strategy question.
I received no proposer discussion or defense and did not inspect the working draft or independently reconstruct its history.
The finding concerns this intermediate claim and leaves both alternatives of the unrestricted problem open.

### The two minimizations

At the ceiling supplied by the constant two, the coefficient bounds \(2\binom ji\) in each degree \(j\le d\) give attainment and finite choice.
A strict decrease below \(\log\theta_0\) rules out a lower degree or a proper positive-measure factor, and both extreme coefficients have modulus one after excluding a removable zero root.
Smyth's strict bound applies to the resulting nonzero algebraic integer other than one.
If a power lost degree, embeddings over its field would have equal moduli on \(\alpha\), so the relative norm would have positive measure at most \(\mu\) in smaller degree, even allowing repeated conjugates.
These facts survive minimization of the real algebraic sum \(s\) among ties.

In the complexification the distinct eigenlines of \(A\) are orthogonal exactly for the positive diagonal weights, with conjugate weights equal for a real metric.
In that metric \(B=UA\) has \(B^*B=A^*A\).
Triangularization gives the product of the \(j\) exterior eigenvalues as an eigenvalue on the \(j\)th exterior power, including multiplicities.
Singular bases bound its modulus by the largest product of \(j\) radii and hence by \(e^\mu\), also for \(j=0\).
The difference \(s(P)-s(Q)\) is the sum of squared moduli above the diagonal in an orthonormal triangularization of \(B\).
Minimality through degree \(d\) forces an integral positive-measure output to tie the measure, and secondary minimality then forces equality in \(s\).
Equality makes \(B\) normal, forcing \(U\) to preserve every radius space.

The matrix of \(U\) in unweighted embedding coordinates is obtained from its rational matrix by the Vandermonde change of basis.
Galois conjugation consequently transports its nonzero entries without acting on metric weights.
Equal exterior membership under every Galois conjugation is an invariant equivalence relation, and the Galois group acts transitively on its classes.
The products of the classes form one orbit with uniform repetition \(t\), and their positive logarithms sum to \(\mu\) because no class mixes exterior and nonexterior roots.
A nonsingleton class would thus yield a lower-degree unit of measure \(\mu/t>0\), impossible.
This gives diagonality for equality in the trace bound even before secondary selection.
Commutation determines the multiplier on the cyclic vector \(1\), and it is integral because its product with the unit \(\alpha\) is a root of the integral output.
All its conjugates have modulus one.
In the zero-measure case \(\lvert\det B\rvert=1\) likewise puts every eigenvalue on the circle, sufficient for torsion by finiteness of the integral power polynomials without any diagonalizability assumption.

The product of the exterior roots is real by conjugation symmetry and has absolute value \(e^\mu\).
Among subsets of the same size, the exterior set alone maximizes the absolute product since every exterior radius strictly exceeds every remaining one.
Fixing the product fixes that subset setwise, and fixing every conjugate then stabilizes each translated subset.
Their membership classes are singletons, so the kernel on the normal closure is trivial, also for ties.

### Strict contraction in large degree

At equality the wedge of a basis of \(V^+(B)\) is a maximizing right singular vector.
Each contributing basis wedge includes every exterior coordinate and omits every interior one, even when unit radii occur.
Wedging with an exterior coordinate proves \(V^+(A)\subseteq V^+(B)\).
For the inverse the singular basis on the right is transported by \(U\), giving \(UV^-(A)\subseteq V^-(B)\).
Application of \(B^{-1}\) removes \(U\) since \(A^{-1}\) preserves \(V^-(A)\) bijectively.
The inverse has the same measure by the determinant modulus.

For any eigenvalue \(y\) of \(B\), elimination gives a nonzero left eigenvector over \(\mathbb Q(y)\).
Its support has at most \(d\) translates because every automorphism fixing \(y\) fixes this vector in rational coordinates.
On a generalized eigenspace at another eigenvalue \(B-yI\) is invertible, so the functional vanishes there.
Thus no translate of its support contains both signs of the logarithm, excluding both members of any inverse pair by transitivity.
Every permutation supplied on the roots of \(P\) extends to the common splitting field.

Degree preservation rules out torsion quotients, so the class product is \(\alpha\) and the labels are the \(d/2\) inverse pairs.
At the fixed measure ceiling the block bound makes \(b=d/(2u)\) large enough for \(\binom b2>d\).
For \(2\le k\le b-2\), the alternating action gives \(\binom bk\) distinct label subsets, since parity can be adjusted within a subset.
Under even flips, \(b-1\) or \(b\) occupied pairs give at least \(2^{b-1}>d\) distinct supports, using a spare pair for parity if necessary.
In the oriented case each selection product is a unit of degree at most \(2u<d\) and measure at most \(\mu\), hence torsion by the strict step.
A selection with an exterior root must therefore contain an interior one.
Transitivity on selections followed by the natural two-transitive action rules out any two support points in one selection.
Two points in opposite selections of one block occupy distinct labels, already excluded by the subset count.
Two singly occupied blocks yield at least \(b^2>d\) translates by the independent factors.
The nonempty support is thus a singleton, and conjugation transports the resulting common left eigenline to every left eigenline of \(A\).
Consequently \(B\) and then \(U\) commute with \(A\), without integrality or secondary minimization.

### Degenerate isometries and reflections

Subadditivity over embeddings above each proper subfield bounds the measure of the relative norm by \(\mu\) even if some conjugates repeat.
The strict step makes this unit torsion.
For an automorphism of order \(q>1\), iterating \(M_v\sigma A\) multiplies the \(q\) conjugates of \(\alpha\) over the fixed field and the factors in \(U^q\).
The resulting diagonal isometry gives zero measure, including inversion with equal inverse-pair weights.

For \(F\)-linear maps the values on \(1,\delta\) give \(M_a+M_bJ\).
The diagonal entries of the weighted inverse give \(a_y=c_x\overline{a_x}\), and at a conjugate inverse pair column orthogonality forces \(ab=0\).
With no such pair and \(b\ne0\), the integral-output dichotomy applies on the selected or sufficiently large records.
Dividing the trace of each block of \(UA\) by \(\xi\) with \(\xi^2=c_x\) makes it real, and the imaginary part is \((1-|x|^{-2})\operatorname{Im}(a_xx/\xi)\).
If \(a\ne0\), reality implies \(x^2a_x/a_y=|x|^2\).
Any repeated embedding value of this field element would force equal exterior membership after every conjugation, so it generates \(K\) and makes \(K\) totally real.
Then each \(0<|x^2-1|<1\) by \(\theta_0<\sqrt2\), contradicting the nonzero integer norm.

A nonreal trace means conjugation moves a label.
Common normality holds for \(A,UAU^{-1}\).
With both lattice hypotheses and sufficiently large degree at the fixed measure ceiling, a positive commutator rank would satisfy \(D_P\le4r\cosh\mu\) and \(r\le4u\).
The strict threshold follows, and \(\log D_P\ge c\mu^{-1/3}-1-2\mu\) suffices eventually for bounded \(u\).
The latter estimate uses a single orbit at exponent one and depth \(2/d\).
No lattice condition is inferred from integrality of \(Q\).

For a real reflection, expanding the determinant by columns leaves only terms with at most one column from the rank-one change.
This gives \(Q(x)=2xP'(x)p_x\), with nonnegative \(p_x\) summing to one.
The trace projection has \(p_x=1/d\), giving the stated derivative formula, and commutation would force \(\tau\) to belong to the rational line.
Some evaluation is nonzero, so irreducibility and integrality make the resultant a nonzero integer.
The unit constant term and \(\prod p_x\le d^{-d}\) give \(1\le(2/D_P)^d\).
Negating \(U\) preserves integrality, and discriminant growth excludes both ranks on the shrinking tail independently of the block count.

### Totally real traces

All labels are fixed by complex conjugation, so C926 v47 gives the two multipliers at sufficiently large degree for each fixed measure ceiling when all positive powers preserve degree.
Comparing the norms for the same metric gives \(p_s=p_t\) from the \(b_i^2\) terms, then orthogonality of \(T\) and \(T^{\mathsf T}\operatorname{diag}(q_t)=\operatorname{diag}(q_s)\).
Any nonzero component of \(q_t\) forces one row of \(T\) to have only its diagonal entry and hence all rows by rationality and transitivity.
This would give multiplication by \(T(1)=\pm1\), excluded by failure of \(F\)-linearity.
Vanishing of both cross terms and equality of the sums at one real pair give \(|s_x|=|t_x|\), which forces \(t/s=\pm1\) by that real embedding.
Such a pair exists since the measure is positive.
Equal weights \(p_i/2\) cancel cross terms and give the converse isometry in every degree.
Conjugation by \(M_s\) and the overall sign preserve the output measure and integrality.

For any monic integral irreducible reciprocal input of positive measure with totally real traces, direct multiplication shows that both factors of \(B_T\) preserve the form with matrix \(\operatorname{diag}(I,4I-H^2)\).
It has no radical since traces \(\pm2\) are impossible.
Inverse powers tend to zero on every exterior Jordan block, making their sum isotropic and its dimension at most the negative index \(\ell\).
In the positive metric equality would require all \(\ell\) expanding singular factors, so that dimension must be \(\ell\).
The strict singular gap at \(\ell\) then identifies both exterior spaces by their unique maximizing wedge line.
Invariance under \(\operatorname{diag}(T,I)\) fixes each \((\delta_x e_i,e_i)\) there because second projection is injective.
A single fixed \(e_i\) forces \(T=I\) by rationality, proving the claimed strictness independently of the classification.

### Determinants, example and stopping test

Over \(\mathbb Q(z)\), right multiplication of the Schur complement by \(zI-H/2\) cancels the \(TH^2/4\) term without commuting \(T\) past \(H\).
The orthogonal splitting into \(W,E\) is rational even for nonrational weights because the projection has rational image and kernel.
The \(W\) rows give the scalar factors \(z^2-1\).
On \(E\), \(I+C=2(I+T')^{-1}\) and \((I+C)T'=I-C\), giving the displayed determinant with divisor \(\Delta\).
Imaginary eigenvalue pairs give factors \(1+c^2\) of \(\Delta\), with equality to one throughout only for \(C=0\).
Weighted transpose changes the sign of \(C\), verifying reciprocity, and the leading coefficient is \(\det(I+C)/\Delta=1\).
This also covers \(E=0\).
Monic division proves the integrality equivalence.
At \(-1\) the sign from \(z^k\) cancels the determinant sign.
For \(r=0\) and integral output, the numerator of the reduced rational \(\Delta\) must divide both \(P(1)\) and \(P(-1)\), so coprimality forces \(T=I\).

The two Rayleigh quotients on the same null vector give the stated quadratic, and the unit rotation reduces its trace to \(t/\sqrt{1+c^2}\).
Thus spectrum in the closed interval suffices for zero measure, including endpoints.
For the single positive outlier, compression cannot create a second nonnegative direction for \(H'-2I\) or an eigenvalue at or below \(-2\).
A surviving eigenvalue above \(2\) makes \(R_T(1)\) strictly negative.
In either direction a negative endpoint gives a real exterior zero by the monic even degree.

The cubic has values \(-1,1,-13,41\) at the four test points and neither possible rational root.
A negative conjugate of \(\tau^2-4\) excludes a square discriminant of the lifting quadratic over the totally real trace field.
For \(9H\) the trace, sum of principal minors of order two and determinant are \(18,-567,-729\), respectively.
The metric makes \(H\) self-adjoint and the rotation orthogonal.
On the first plane \(\Delta=13/9\) and the numerator at \(X=z+z^{-1}\) is
\[
 X^2-13X/9-23/9+(4/9)(X^2-4)=(13/9)(X^2-X-3).
\]
This gives the integral output and \(R_T(1)=-1\), while the traces of \(T\) and its extension differ by an integer and are both nonintegral.
Since \(S(3)=-11\), the largest trace exceeds three, outside the record range here.

Rescaling positive weights yields the lower bound one in the real algebraic feasibility test.
For an integral output of determinant modulus one, at zero measure the full powered lists give monic integer polynomials in the binomial coefficient box.
Among the first \(B+1\) powers of each root two agree, giving order at most \(B\).
Taking the stated least common multiple and allowing multiplicity \(d\) proves the division test in both directions.
Failure of the gap would yield infinitely many strict steps tending to zero with a secondary minimizer at each step.
One successful construction on every such sequence would contradict the dichotomy, but the example supplies none on that range.

### Sources and limits

I checked the cited fixed arguments and their selected review scopes for the record reduction, alternating factors, orientations, discriminant growth and both common-normality results.
I used the separate review of the classical exclusion at the scope left to it by R562 v270.
I found no unresolved source issue for these applications.
For Smyth's bound I used the retained inspection of the 1971 edition, printed p. 169.
The local power argument agrees with Kronecker's criterion in the recorded Smy08 inspection, p. 322, with multiplicities and no zero root here.
The exterior calculations agree with the recorded check of Tropp's Winter 2022 notes, Propositions 2.34(1) and 2.36 on p. 18.
I did not re-audit the external works or the entire ancestry of the reviewed inputs.
C951 and C904 serve only to compare the prescribed target and ordinary trace compression.
The strategy and Task references identify the question and its scope.
I made no completion assessment, novelty claim or formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0957_v1.md#origin) | Input, arithmetic condition, origin references and distinction from a prescribed target. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0957_v1.md#selection) | All strict steps below the stated threshold, tie choice, allowable metrics and the integral-output dichotomy. |
| [Finding](#finding) | [Equality](../../claims/Yin_C_G0957_v1.md#proof) | Exterior and trace bounds, singleton classes, multipliers, descent before tie choice and splitting fields. |
| [Finding](#finding) | [Large degree](../../claims/Yin_C_G0957_v1.md#large) | Both inclusions, orbit counts in both alternatives, uniform degree threshold and strictness without integrality. |
| [Finding](#finding) | [Degeneracy](../../claims/Yin_C_G0957_v1.md#degeneracy) | All proper subfields, twisted automorphisms, the two trace-linear forms and the conditional lattice obstruction. |
| [Finding](#finding) | [Reflections](../../claims/Yin_C_G0957_v1.md#reflection) | Rational projection, either rank one condition, general unit hypothesis, resultant and shrinking tail. |
| [Finding](#finding) | [Real traces](../../claims/Yin_C_G0957_v1.md#real) | Equal metric in the two-multiplier classification, scalar sign and converse in all degrees. |
| [Finding](#finding) | [Strictness](../../claims/Yin_C_G0957_v1.md#strict) | Every nonidentity admissible trace isometry, isotropic dimension and equality of exterior spaces. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0957_v1.md#test) | Noncommuting elimination, rational projection, skew determinant, empty cases, integrality, endpoints and positivity. |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0957_v1.md#example) | Cubic and lift, weighted matrices, compressed polynomial, exact output, lattice and range. |
| [Finding](#finding) | [Boundary](../../claims/Yin_C_G0957_v1.md#boundary) | Feasibility, finite order bound, repeated roots, sequence quantifiers and missing construction. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer domain, logarithmic normalization and the meaning of a gap. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Identity of the cited continuation only. |
| [Finding](#finding) | [Operator question](../../strategies/Yin_S_G0039.md#mechanism) | Initial question on integrality, exterior roots and rational isometries only. |
| [Finding](#finding) | [Prescribed target](../../claims/Yin_C_G0951_v1.md#criterion) | Separate polynomial and enlarged ambient list for comparison only. |
| [Finding](#finding) | [Strict steps](../../claims/Yin_C_G0933_v35.md#records) | Attainment through each degree, normalization, reciprocity, power preservation and shrinking sequence. |
| [Finding](#finding) | [Multiplicative labels](../../claims/Yin_C_G0345_v264.md#labels) | Class product and inverse-pair identification with no torsion quotient. |
| [Finding](#finding) | [Classical exclusion](../../claims/Yin_C_G0345_v269.md#statement) | Uniform classical alternatives excluded in the antecedent to the partition result. |
| [Finding](#finding) | [Alternating factors](../../claims/Yin_C_G0345_v270.md#statement) | First conclusion with the original degree, fixed ceiling and separate alternating factors. |
| [Finding](#finding) | [Partition](../../claims/Yin_C_G0345_v270.md#partition) | Uniform block size, natural actions and exclusion of linked factors. |
| [Finding](#finding) | [Signs](../../claims/Yin_C_G0345_v274.md#statement) | Even flips or transitive selections and the product bound only. |
| [Finding](#finding) | [Supported cycles](../../claims/Yin_C_G0345_v274.md#cycles) | Localized lifts and the natural action on each selection. |
| [Finding](#finding) | [Selection products](../../claims/Yin_C_G0345_v274.md#fields) | Selection stabilizers, degree and measure estimates for the selected unit. |
| [Finding](#finding) | [Exterior norm](../../claims/Yin_C_G0926_v1.md#statement) | Singular products, normality and expansion convention only. |
| [Finding](#finding) | [Energy input](../../claims/Yin_C_G0926_v18.md#statement) | Single orbit at exponent one with preserved degree. |
| [Finding](#finding) | [Energy bound](../../claims/Yin_C_G0926_v18.md#energy) | Normalization and lower bound (1) at depth twice the inverse degree. |
| [Finding](#finding) | [Discriminant bound](../../claims/Yin_C_G0926_v18.md#distances) | Ordered pairs and the upper bound (4) for a separable integral orbit. |
| [Finding](#finding) | [Discriminant hypotheses](../../claims/Yin_C_G0926_v32.md#statement) | Degree of powers, polynomial discriminant and the small-measure range of (6). |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0926_v32.md#growth) | Single-orbit estimate (6) and divergence along shrinking sequences. |
| [Finding](#finding) | [Moving labels](../../claims/Yin_C_G0926_v45.md#statement) | The rank bounds and strict threshold under both lattice hypotheses. |
| [Finding](#finding) | [Metrics](../../claims/Yin_C_G0926_v45.md#proof) | Rational covariance and common normality in embedding coordinates. |
| [Finding](#finding) | [Diagonal equivalence](../../claims/Yin_C_G0926_v45.md#diagonal) | Even products, supports and cross ratios for the two classification arguments. |
| [Finding](#finding) | [Trace labels](../../claims/Yin_C_G0926_v45.md#labels) | Power hypothesis, inverse pairs and alternating action. |
| [Finding](#finding) | [Fixed labels](../../claims/Yin_C_G0926_v45.md#fixed-labels) | Mixed block and double flips needed for the real classification. |
| [Finding](#finding) | [Lifts](../../claims/Yin_C_G0926_v45.md#lifts) | Moving-label normal subgroup and both orientation cases. |
| [Finding](#finding) | [Row ratios](../../claims/Yin_C_G0926_v45.md#ratios) | Off-pair support and proportionality within each class. |
| [Finding](#finding) | [Class completion](../../claims/Yin_C_G0926_v45.md#completion) | Unique rank-one completion or the zero convention. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0926_v45.md#descent) | Rational descent and the bound of twice the number of row classes. |
| [Finding](#finding) | [Lattice inequality](../../claims/Yin_C_G0926_v45.md#determinant) | Arbitrary full lattice satisfying the two conditions and the constant in (3). |
| [Finding](#finding) | [Fixed-label classification](../../claims/Yin_C_G0926_v47.md#statement) | Necessity of the two-multiplier form at each fixed measure ceiling. |
| [Finding](#finding) | [Common normality](../../claims/Yin_C_G0926_v47.md#proof) | Two diagonal metrics and the threshold for double flips. |
| [Finding](#finding) | [Off-pair blocks](../../claims/Yin_C_G0926_v47.md#pairs) | Rank-one restrictions and the two families of lines. |
| [Finding](#finding) | [Trace lines](../../claims/Yin_C_G0926_v47.md#descent) | Rational subspaces and the two nonzero multipliers. |
| [Finding](#finding) | [Rescaled metrics](../../claims/Yin_C_G0926_v47.md#weights) | Paired weights, the trace isometry and the commuting cases. |
| [Finding](#finding) | [Ordinary compression](../../claims/Yin_C_G0904_v122.md#signatures) | Isometric trace compression and its reciprocal lift for comparison only. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published edition, retained inspection depth and limits. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict multiplicative threshold and exclusions. |
| [Finding](#finding) | [Kronecker](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Printed p. 322, total measure and cyclotomic multiplicities. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of record reduction and power-degree descent only. |
| [Finding](#finding) | [R562 v269](Yin_R_G0562_v269.md#finding) | Separate independent coverage of the uniform classical exclusion. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Independent partition review with v269 at statement scope. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | Independent coverage of lifts, orientations and selection products. |
| [Finding](#finding) | [R1830](Yin_R_G1830_v1.md#finding) | Independent single-orbit and discriminant-growth checks. |
| [Finding](#finding) | [R1852](Yin_R_G1852_v1.md#finding) | Independent moving-label and lattice results, fixed-label input and exterior norm convention. |
| [Finding](#finding) | [R1854](Yin_R_G1854_v1.md#finding) | Independent two-metric classification and scope of its inputs. |
| [Finding](#finding) | [Tropp inspection](Yin_R_G1630_v1.md#source-completeness-and-decision-scope) | Winter 2022, p. 18, exterior composition and singular products only. |
