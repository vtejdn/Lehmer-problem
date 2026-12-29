---
author: Yin
---

# Polynomial changes of a type IV interlacing equation

<a id="finding"></a>
## Independent review of the alternatives and the two comparisons

At 2026-12-29T09:15 UTC I found the [two alternatives](../../claims/Yin_C_G0968_v2.md#statement), eventual uniqueness at fixed normalized \(c\), the divergence in (12), the uniform estimate (13) and the conditional estimate (15) valid.
The reviewed file before assessment had SHA-256 `06048CDA9E6E3C3472E4FF80A99DFF8D82AEA2D9FAE8A03BE714B655205BE5DD`.
I verified that the only change from the initial review input was the clarification of the subject before (5).

I was a separate reviewing agent for Yin and had no part in developing the proof.
I received the fixed file and review scope without development discussion, author defenses or prior conclusions.
I checked the statement, proof and necessary mathematical passages in the cited Claims before consulting assessments, review findings and source records.
The later checks concern the precise inputs listed below.
I make no assessment or Task completion decision.

### Normalization and limits

The quantifier is over arbitrary sequences of monic type IV witnesses with \(\tau\to1\) and identities with the three stated measures tending to zero in sum.
Jensen after removing initial monomials bounds each first nonzero integer coefficient in modulus by the corresponding multiplicative measure.
Thus the three constant terms can eventually be made one by signs, with no bound on degrees or nonzero rational scalars.
The constant term of (1) then requires at least two of \(u,v,w\) to vanish.

The cleared polynomial in the disk estimates is \((z-1)F\), so its extra factor changes the boundary logarithm by a fixed \(L^2\) function of mean zero.
The sole interior zeros of \(P,L,F\) are the respective simple reciprocals of \(r,r_Q,\tau\).
In \(P/F=(1-rz)(1-z)O_P/((1-z/r)I_\tau)\) the factor after \(1-rz\) and its inverse stay bounded on each fixed compact subdisk eventually.
Its value at zero is one, giving \([z]E=-r+O(1)\).
This proves the convergence in (3) since \(L=2P-F\).
The centered estimates for both inputs also cover \(L\) after accounting for the endpoint factors and \(r_Q/r\to2\).

On any compact subannulus Jensen excludes zeros of \(U,V,W\) eventually, and the zeros of \(P,L\) have moved inside its inner boundary.
As clarified before (5), \(f\) omits \(0,1,\infty\).
For \(f-1\) the corresponding omitted triple is \(0,-1,\infty\).
The zero count supplies no exclusion of \(f=2\), and none is used.
The stated windings count the two deep zeros with opposite signs in \(f\) and just the denominator zero in \(f-1\).
Normality on an exhaustion and Hurwitz in local charts now give the required subsequences.

For \(w=0\) invert on the branch \(v>0\), obtaining windings \(v,-1\) there.
A finite constant limit different from one makes the second winding zero.
At infinity the windings agree since the quotient of the two functions tends to one.
In the nonconstant case, removal of \(P/L\) or its inverse leaves a holomorphic sequence inside any fixed circle eventually, uniformly Cauchy there by its circle values.
The resulting extension of the limit makes the second winding nonnegative.
Only the limit one remains, forcing both exponents to vanish and giving (6) by evaluation after removal of \(P/L\).
Since each Taylor coefficient of \(U/V\) is integral, convergence on compact subdisks forces agreement to every fixed finite order eventually.

For \(w>0\) the constants force \(a=b\).
The mean of \(\log|f|\) on a fixed circle tends to \(-\log2\), excluding \(0,1,\infty\) as constant limits.
The same extension gives value \(1/2\) at zero, hence zero second winding and \(w=1\).
Compact convergence along extracted sequences bounds the linear coefficient of \(U/V\) by Cauchy's estimate.
If the coefficients were unbounded, a subsequence with moduli tending to infinity would admit a further such extraction, a contradiction.
The coefficient of \(z\) now gives the integer \(c=-[z]E+[z](U/V)=r+O(1)\) after normalization.

### The two rows and the central disk

I checked (8) with the fixed absolute \(h\) in its hypotheses.
Under \(z\mapsto z^h\) the depth cutoff becomes two, the new order parameter is \(hJ\) and each nonzero root has \(h\) lifts at depth divided by \(h\).
This preserves both distinct and repeated weighted counts at corresponding depths.
Write \(s,J\) temporarily for the substituted parameters, so \(hs\le1\).
For a constant-one pair, \(2h_s-m_s(X)-m_s(Y)\) is the absolute logarithmic distance on that circle.
The inward Poisson losses are nonnegative by reflection and have means \(m_s-m_{1/4}\) for the respective entries.
Each is bounded by the boundary measure.
The constant mode of the difference costs at most the sum of those measures.
The other modes cost at most \(4h_s\sum_{k\ge1}e^{-kh(1/4-s)}=O(e^{-h/4}h_s)\).
This gives (9) independently of the degrees and of the depth of any excluded zero.

The log Euclidean norm differs from the log maximum by at most \((\log 2)/2\).
Its central value is \((\log 2)/2\), and common atoms are charged to the chosen numerators.
At depths \(t\ge1/2\), \(t-s\le2(t-1/4)\) gives the claimed central cost.
On the logarithmic cylinder the enlarged disks have maximum depth less than \(1+64\eta<2\).
They encounter no excluded row or determinant zero.
After cancellation every counted preimage still forces a zero of a row product or of the corresponding minor.
The local row normalization in C917 v20 bounds one area by the row counts and a constant.
Only two areas require the distinct determinant count, with unit coefficient by the normalized Ahlfors inequality.
The two disk kernel bounds therefore give the factor \(2(1+O(\eta))\) on \(Z(s/2)\).
The larger fixed enlargement for the row counts incurs \(O_\eta(M)\).

For \(t>16/J\) the exceptional fourfold disks with numerator zeros can be charged directly to the chosen numerator measures.
This needs no identification of these zeros with row zeros.
The common denominator gives a mean loss at most \(h_s\) for each pair and the union bound gives the stated fraction \(16\mathcal H(s)/(Jt)\), truncated at one.
Integration against \(dt/t\) from \(16/J\) costs \(O(1+\log(2+\mathcal H(s)))\).
On good disks the Harnack factor three leaves exponent \((1-2\eta-1/16)/2-3/16>1/4\) in the quotient error.
The squared Cauchy bound cancels the disk area factor and the resulting exponential is integrable against \(dt/t\) uniformly.
Shallower centers cost \(O_\eta(1+\log(1/(Js)))\).

Averaging (7) divides the determinant coefficient by three.
One can first choose \(\eta\) so the coefficient on \(\mathcal H(s/2)\) is below \(3/4\), then take \(h\) large and absorb the central error and logarithm at a combined linear cost below \(1/8\) plus a constant.
The resulting ratio is strictly below one.
At iteration \(k\) the additive logarithm grows by \(k\log2\), which is summable with the geometric weights.
The boundary height is finite for each fixed input, so the remainder vanishes before varying that input.
Undoing the substitution keeps \(Js\) unchanged.

### The unshifted row and uniqueness

With \(w=0\) we have \(a/c\to2\) and \(b/c\to1\).
Thus \(T=P-(b/c)E=F+\delta E\), and (4) bounds the mean of \(\log^+|T/F|\) by \(O(M_0)\).
For \(U\ne V\) the last two cross differences are \(bL(V-U)/c\) and \(aP(V-U)/c\).
All three initial coefficients are bounded away from zero.
Outside the central disk the only possible determinant zeros come from \(U-V\).
Jensen on each difference loses at most \(js\le1\) and a bounded initial logarithm, proving (7).
The constant-one polynomial \(T\) contributes \(O(M_0)\) even for rational coefficients.
This proves (11).

The product of the maxima for \((VT,W)\) and \((F,T)\) dominates \(|T|\max(|FV|,|W|)\).
The subtracted mean \(m_{1/j}(T)\) is nonnegative.
The linear coefficient of \(W/(FV)\) is \(\delta[z]E\) once \(j\ge2\).
The reflected coefficient inequality at radius \(e^{-1/j}\) costs a bounded exponential since \(m(FV)+m(W)\to0\).
The degree condition plays no role in the first inequality, which uses the two separate reflection products.
Thus \(|\delta|r\ll1+\log^+(|\delta|r)\), implying a uniform bound, including \(\delta=0\).

For each rescaled pair the two differentiated reflection terms in C917 v5 (2) divided coefficientwise at \(n\) by \(n\) have combined modulus at most \(e^{m(X)+m(Y)}\) by Cauchy–Schwarz.
The remaining term uses the Fejér weights \(1-k/n\) and is bounded after the same division by twice that exponential times the absolute logarithmic distance.
These estimates apply at \(j+1\) even though a coefficient at \(j\) survives.
The reflection product has constant one and bounded linear coefficient.
Removing it at \(j+1\) therefore costs only \(O(j)\) before division.
Since \(2j>j+1\), passing from the logarithm to either quotient and undoing the scaling gives bounded coefficients at both indices.
In \(W/(TV)-1\), the term from \((1-\delta)[z]E\) times the nonzero integer at \(j\) in \(U/V-1\) now dominates the bounded term at \(j+1\).
This contradiction leaves \(U=V\).

For \(U=V\), primitivity of \(U\) and integrality of \(W\) force the rational polynomial multiplier to be integral by clearing its least denominator and applying Gauss's lemma.
Its measure tends to zero by additivity.
The uniform rational direction obstruction forces \(T=F\) since \(T(0)=F(0)=1\).
This fixes \(a:b:c=2:1:1\).
For \(w=1\) the multiplier would instead be \(-E/(cz)\), whose product with \(z\) has zero constant term and lies outside the line of \(F\).
The same obstruction excludes it.

For two shifted rows at the same witness and normalized \(c\), the equal linear coefficients imply \(j\ge2\) whenever \(\Delta\ne0\).
The other differences are \(-L\Delta/(cz)\) and \(-P\Delta/(cz)\), of order \(j-1\ge j/2\).
Their integral initial coefficients give the Jensen lower bound even when \(j=2\).
At depth \(1/j\), (8) and the first coefficient estimate bound \(e^{-1}|[z^j]\Delta|\) absolutely.
The integer \([z^j]\Delta\) is divisible by \(c\to\infty\), a contradiction.
The conclusion identifies the quotient only.

### Divergence and comparisons

Writing \(H=U/V\) and \(K=W/(FV)\), the two equations in the proof of (12) compare the positive logarithms in both directions at integrated cost \(O(1)\) by (4) and \(c/r\to1\).
The denominator means tend to zero.
If the heights stay bounded along a subsequence, so does the absolute logarithmic distance for \(FV,W\).
The signed binomial theorem bounds the sum of absolute exponents in terms of that fixed distance bound since both constants equal one and the total measure tends to zero.
Consequently \(G=\log|FV/W|\) has bounded second moment.
Above \(\tfrac12\log|c|\) its first absolute moment is \(O(1/\log|c|)\), and below that level the error integrand is at most \(|c|^{-1/2}\).
As \(m(P)=\log r\), the identity for \(P(2V-U)\) gives \(m(2V-U)\to0\) using its constant one.
The second application of the theorem is valid since the new pair height increases by at most \(\log3\).
Both resulting rational functions are regular and nonzero at \(\tau>1\), even if the original polynomials have common zeros there.
The equality would force \(P(\tau)=0\), contradicting the strict ordering.

For fixed \(B\), coincidence with \(X/Y\) forces \(h_0(U,V)\le B+m(V)\), so (12) excludes it uniformly.
Both \(m(X),m(Y)\le B\), giving the uniform linear coefficient bound and \(d=r+O_B(1)\).
Factoring \(\max(|X|,|Y|)\) from the upper bound for \(|PX-LY|\) and using (4) gives \(m(T)=O_B(1)\).
When \(j\ge2\) we have \(d=c\).
When \(j=1\) the two normalized pairs still agree at zero.
Changing a quotient by a scalar \(\lambda\) multiplies the spherical density by
\[
  |\lambda|^2(1+|f|^2)^2/(1+|\lambda f|^2)^2.
\]
The bound by \(\max(|\lambda|^2,|\lambda|^{-2})\) tends uniformly to one for \(\lambda=c/d\), preserving the strict contraction.
For (7) use the actual differences with \(c/d\) retained.
The terms \(m_s(P)-\log|d|+s=\log(r/|d|)\) and \(\log(r_Q/|d|)\) are bounded even at \(j=1\).
Thus the nonzero integer coefficient at degree \(j\) in \(\Delta\) suffices for all three counts.
Subtracting the nonnegative \(m_s(XY)\) from the sum of the two product bounds yields (13).

For an analytic model the annulus limits give \(X(0)=1\), integral Taylor coefficients and no zeros of \(X\) or \(2-X\).
Under (14) the matching linear term makes \(T(0)=1\).
Dilation by \(e^{-1/j}\) places all functions on a neighborhood of the closed disk and leaves the two deep zeros at depths at least \(\log r-1/2\).
Factoring finitely many zeros and the zero-free remainder supplies the same Poisson bound.
The first nonzero coefficient of the dilated difference has modulus at least \(e^{-1}\), and its mean at total depth \(2/j\) is at least \(-2\).
The other two differences lose just one order and the factors \(P/(cz),L/(cz)\) have bounded logarithmic means throughout the needed range.
The six measures and row counts are bounded using \(m_{1/j}(X)=0\) and the assumed bound on \(T\).
Thus (8) gives the three mixed bounds at total depth \(2/j\).

For the vectors in the proof of (15) the minors in order are \(\Delta,-\ell\Delta/\kappa,-\rho\Delta/\kappa\).
At depth \(0<t\le1\) the inward Poisson loss has mean \(t\) for each of \(P,L\) and mean at most \(\log\tau\) for \(F\).
Together with \(c/r\to1\), this gives \(\int\log K\,d\nu=O(1)\) for the coefficient ratio there.
The relation for \(\mathcal B\) supplies a coordinate away from the largest index of \(\mathcal A\) within a factor \(2K\) of the maximum of \(\mathcal B\).
Each other cross maximum dominates half the respective minor, yielding the factor \(8K^3\).
Division by \(F\) costs a nonpositive contribution to each affected integrated log maximum.
Integrating proves (15), including varying models and \(j=2\).
Finally \(m_{1/j}(X-2)=0\) and \(m_{1/j}(P)=\log r-1/j\) give the displayed identity for \(m_{1/j}(T)\).
The proposed sufficient condition follows by separating the positive logarithms of \(1/\rho\) and \(1/(r|2-X|)\).
The bound in (14) remains a hypothesis.

### Input evidence and limits

I checked the cited mathematical passages and their use here against the selected reviews for [factorization](Yin_R_G1147_v1.md#finding), [orientation](Yin_R_G0562_v1896.md#finding), [exterior order](Yin_R_G0562_v1895.md#finding), [escape](Yin_R_G1474_v1.md#finding), [disk factors](Yin_R_G1188_v1.md#finding) and [centered logarithms](Yin_R_G1176_v1.md#finding).
I also compared the exact inputs for [the majorant](Yin_R_G1473_v1.md#finding), [the coefficient inequality](Yin_R_G1162_v1.md#finding), [the area argument](Yin_R_G1514_v1.md#finding), [rational directions](Yin_R_G2621_v1.md#finding) and [the signed binomial theorem](Yin_R_G1472_v1.md#finding).
The central estimate with fixed \(h\), the next coefficient and the comparisons above require the local arguments in v2.

The source records below suffice at statement and hypothesis depth.
I used the recorded McKee–Smyth Theorem 7.3, Deninger §1, Hayman Part I §1.2 (1.2) with integrable boundary zeros and Hungerford Lemma III.6.11 over \(\mathbb Z\).
For Montel and Hurwitz the inspected references in R1505 are Zalcman §5 and Ryzhik Theorem 8.30.
For Ahlfors §21 (B₁) I checked the disk hypotheses and normalization against C917 v20 and R1514, including the finite disk formulations cited there and Cherry–Eremenko §3 for the Riesz formula.
The nonconstant maps extend meromorphically past the relevant disks, so fibers are finite and spherical boundary length is finite.
Constant maps contribute zero area.
I found no unresolved source issue for these uses.
I did not re-audit the original publications or the full transitive proofs of the established project inputs.
The review leaves the existence of the shifted case open and covers no Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Alternatives](../../claims/Yin_C_G0968_v2.md#statement) | All sequences, signs, powers, normalization, unbounded degrees and weights, and the same-witness quantifier. |
| [Finding](#finding) | [Annulus](../../claims/Yin_C_G0968_v2.md#data) | Equations (3)–(6), both windings, omitted values, extension across zero and coefficient (2). |
| [Finding](#finding) | [Two rows](../../claims/Yin_C_G0968_v2.md#area) | Hypotheses (7), fixed substitution, central estimate (9), weighted counts and contraction yielding (8). |
| [Finding](#finding) | [Unshifted case](../../claims/Yin_C_G0968_v2.md#unshifted) | Estimates (10)–(11), both coefficient indices, equal polynomials and the scalar obstruction in each branch. |
| [Finding](#finding) | [Shifted uniqueness](../../claims/Yin_C_G0968_v2.md#uniqueness) | Both rows at the same normalized scalar, integer discrepancy and the case of order two. |
| [Finding](#finding) | [Divergent heights](../../claims/Yin_C_G0968_v2.md#exception) | Comparison in both directions, both signed products, the second moment and evaluation proving (12). |
| [Finding](#finding) | [Polynomial comparison](../../claims/Yin_C_G0968_v2.md#comparison) | Uniformity at fixed pair height, scalar change at order one, all three Jensen estimates and (13). |
| [Finding](#finding) | [Holomorphic models](../../claims/Yin_C_G0968_v2.md#analytic) | Limits, varying models, dilation, minors, inward logarithms, (14)–(15) and the remaining hypothesis. |
| [Finding](#finding) | [Witnesses](../literature/MS12b/Yin_U002.md#ms12b-u002) | Monic type IV conditions, simple input pairs and the Salem equation. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms and probability arclength, including endpoint and monomial factors. |
| [Finding](#finding) | [Complete factors](../../claims/Yin_C_G0914_v4.md#core-moments) | Exterior simplicity, full input and output factors, and removal of the extra endpoint factor. |
| [Finding](#finding) | [Radii](../../claims/Yin_C_G0147_v200.md#radii) | Divergence of both exterior input roots on every such sequence and the additive comparison. |
| [Finding](#finding) | [Disk factors](../../claims/Yin_C_G0914_v8.md#outer) | Signs, normalized interior factors and uniform bounds on compact subdisks. |
| [Finding](#finding) | [Centered logarithms](../../claims/Yin_C_G0914_v7.md#input-tail) | The full-polynomial square norm bound before the crossing tests, for either input. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Initial powers, multiplicities and circle zeros for holomorphic functions past a closed disk. |
| [Finding](#finding) | [Normal families](Yin_R_G1505_v1.md#finding) | Recorded three-value Montel and local Hurwitz statements only. |
| [Finding](#finding) | [Radial argument](../../claims/Yin_C_G0917_v20.md#radial) | Pair heights, orders and separation of the determinant coefficient from the other constants. |
| [Finding](#finding) | [Spherical area](../../claims/Yin_C_G0917_v20.md#ahlfors) | Normalized Laplacian, common atoms, disk hypotheses and distinct preimages in (6)–(7). |
| [Finding](#finding) | [Local choice](../../claims/Yin_C_G0917_v20.md#local) | One area controlled by row zeros and the sum inequality (9) after cancellation. |
| [Finding](#finding) | [Poisson majorant](../../claims/Yin_C_G0147_v199.md#separation) | Individual and joint logarithms, reflection and integrable boundary zeros. |
| [Finding](#finding) | [Central contribution](../../claims/Yin_C_G0917_v20.md#center) | Identity (13) and both counting conventions under substitution. |
| [Finding](#finding) | [Disk kernels](../../claims/Yin_C_G0917_v20.md#averaging) | Bounds (15)–(16), the enlarged disks and the coefficient of the distinct count. |
| [Finding](#finding) | [Deep disks](../../claims/Yin_C_G0917_v20.md#deep) | Analytic normalization, angular losses, Harnack and integrated area decay. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_G0917_v20.md#orders) | Averaging three Jensen comparisons and the contraction following (18). |
| [Finding](#finding) | [Reflected coefficients](../../claims/Yin_C_G0917_v5.md#coefficient) | The height bound in (1) and the two terms in (2) at arbitrary positive indices without matching degrees. |
| [Finding](#finding) | [Gauss lemma](../literature/Hun74/readme.md#primitive-products) | Content of products over the integers and the denominator of a rational multiplier. |
| [Finding](#finding) | [Rational directions](../../claims/Yin_C_G0968_v1.md#interlacing) | Uniform escape of the measures outside the output line, allowing variable rational coefficients and monomial removal. |
| [Finding](#finding) | [Signed products](../../claims/Yin_C_G0147_v198.md#gap) | Fixed norm bound, sufficiently small total measure, constant-one pairs and the uniform absolute exponent sum. |
| [Finding](#finding) | [Strict ordering](../../claims/Yin_C_G0904_v189.md#statement) | Reciprocity orientation and exclusion of the Salem root from the zeros of the first input. |
| [Finding](#finding) | [Disk source checks](Yin_R_G1514_v1.md#finding) | Recorded Ahlfors disk formulations and the subharmonic Riesz normalization only. |
