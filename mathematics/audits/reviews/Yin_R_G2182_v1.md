---
author: Yin
---

# Affine trace sums, relative degrees and strict height for four conjugates

## Finding

At 2026-12-26T15:32 UTC I found the full mathematical argument of [C904 v272](../../claims/Yin_C_G0904_v272.md#statement) sound at its stated scope.
I found no gap in (1)–(7) or unresolved attribution affecting them.
The degree calculation separates proportional from independent coefficient rows, and the strict height bound covers every nonconstant affine image, including the centered pair.
It excludes these images as small quotients without giving a lower bound for the original total measure \(\mu\).

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context with no role in developing or repairing the proof.
I reviewed the entire working file `mathematics/claims/Yin_C_G0904_v272.md` at SHA-256 `E403027FBFF2684CC32D97A36403D0998809FEDF97FA8B0C344B6B9C14DD011C`.
I received the fixed locator and digest, review instructions, human requirements and startup facts.
I formed my initial findings from the candidate and the mathematical passages of its inputs before checking the selected decisions, prior project findings and source evidence for the uses below.
I received no development dialogue or defense.
This is an intermediate proof review with no Task verdict or review of subsequent changes.

### Records and the action on the trace field

The coefficient bounds at multiplicative measure at most two give attainment and force the record degrees to tend to infinity if the positive measures tend to zero.
Below \(\log 2\) a strict decrease forces leading coefficient of modulus one, excludes a removable zero root and gives constant coefficient of modulus one.
Additivity rules out a proper factorization since some lower-degree factor would have positive measure at most the record.
The strict Smy71 threshold applies eventually to the nonzero nontorsion root and gives reciprocity.
For \(K=\mathbb Q(x)\), \(F=\mathbb Q(x^n)\) and \(\gamma=N_{K/F}x\), all extensions of a given embedding of \(F\) have the same modulus on \(x\).
Hence \(\sum_{\sigma\mid\tau}\log^+|\sigma x|=\log^+|\tau\gamma|\) for each embedding \(\tau\) of \(F\), giving
\[
  \mu=[F:\mathbb Q(\gamma)]m(\gamma).
\]
If \(F\ne K\), the unit \(\gamma\) supplies a positive lower-degree competitor even when \(m(\gamma)=\mu\).
This verifies the use of C933 v35 for every \(n\ge1\) on each sufficiently late record.

A torsion quotient of distinct roots would identify two images at some power.
The compression classes in C345 v264 are therefore singletons, and a torsion product forces the second root to be the inverse of the first by the same quotient test against that inverse.
The labels are exactly the \(d/2\) inverse pairs.
Equality of two traces at a fixed positive exponent would identify powered roots up to inversion, hence the original pairs.
The recurrence places the powered traces in \(E\) and commutes with the action on labels.

The trace polynomial is invariant under the full splitting group of \(P\).
Its splitting field \(E\) is Galois over \(\mathbb Q\), and the kernel of restriction to \(E\) is the pointwise stabilizer of the labels.
Each successive transported minimal polynomial of an adjoined root divides \(P\), so every automorphism of \(E\) lifts to the splitting field of \(P\).
Consequently the permutation image in C345 v270 is exactly \(\operatorname{Gal}(E/\mathbb Q)\).
I use its reviewed (1) at fixed upper measure bound with compressed degree equal to \(d\), including the independent action on one block.
The construction prescribes no action within a pair, so it works in both alternatives of C345 v274.

The bound on \(u\) gives \(b=d/(2u)\to\infty\) and \(b^2/d\to\infty\).
The eleven disjoint double transpositions on 44 labels have order two and no nonempty product of distinct generators is trivial.
Each changes the sign of precisely its own nonzero \(\delta_i\), with no comparison between different exponents needed.
The sum \(A\) is fixed by all eleven.
The additional three-cycle belongs to the alternating factor and changes \(A\) by \(t_{r_1}(n_1)-t_{p_1}(n_1)\ne0\), proving \(A\ne0\).

### Relative degrees and all affine choices

A nontrivial stabilizer of \(Z\) in \(H\) would give a zero sum of a nonempty subset of the differences.
Subtracting the image under a single corresponding generator isolates \(2\delta_j\ne0\).
The minimal polynomial over \(L\) contains all \(N=2048\) distinct orbit points, and the orbit polynomial is defined over \(L\).
For \(y\in E\), applying \(H\) to the interpolating polynomial permutes the data \((\rho Z,\rho y)\).
Uniqueness in degree less than \(N\) fixes its coefficients, so \(y\in L(Z)\).
This proves \(E=L(Z)\), \([E:L]=N\) and \(\operatorname{Gal}(E/L)=H\).
The alternating factor gives \([L:\mathbb Q]\ge b!/(2N)>d\) eventually, excluding containment in any single root field.

Since \(Z'=A-Z\), both sums lie outside \(L\) and the list \(1,Z,Z'\) has rank two with relation \(-A+Z+Z'=0\).
A vanishing proper subsum would force a term to vanish.
For two nonzero representatives their quotient belongs to \(L\) exactly when their coefficient rows in the basis \(Z,1\) are proportional.
For independent rows the quotient \(q\) determines \(Z=(qe_2-e_1)/(c_1-qc_2)\).
A vanishing denominator would imply \(q\in L\) if \(c_2\ne0\), and both leading entries would be zero otherwise.
Thus every quotient of distinct lines, in either order, has degree \(N\).

The two rows for \(w,w'\) have determinant \(c(cA+2e)\).
For \(c=0\) one obtains either two zeros or a single constant line.
For \(c\ne0\) each entry generates \(E\) over \(L\), and the product of all flips interchanges them.
Only the centered case \(cA+2e=0\) then has quotient degree one, with \(w/w'=-1\).
Dividing by a nonzero constant representative preserves the nonconstant affine form.
With independent rows and both leading entries nonzero, an affine expression for the quotient would give a polynomial of degree at most two vanishing at \(Z\).
Since \(N>2\), coefficient comparison would force a constant quotient, a contradiction.
The individual height conclusion (2) therefore does not automatically extend to such fractional linear quotients.

### Reciprocal sum, finite places and strictness

For \(c\ne0\) and any two distinct generators the four orbit points of \(w\) in (3) are distinct and nonzero.
Their common opposite sum is
\[
  S=2e+cA+2c\sum_{\ell\ne i,j}\delta_\ell .
\]
A third flip changes it by \(-4c\delta_k\ne0\), also when the first two terms cancel.
The identity \((z_0-z_1)(z_0-z_2)=z_1z_2-z_0z_3\) follows by replacing \(z_1+z_2\) by \(z_0+z_3\).
Multiplication by \(S\) gives exactly the signed reciprocal sum times the product of the four entries.
The factors \(S,2c\delta_i,2c\delta_j\) exclude every zero of (4).

For any four nonzero algebraic entries satisfying the additive identity with \(\Delta\ne0\), the four cubic terms in (4) each omit one index.
At every finite place \(|\Delta|_v\le\prod_jM_{j,v}\), so \(\log R_v\le0\) even with arbitrary denominators.
The normalization in C933 v4 agrees with that of the candidate since
\(\lambda_v\log|a|_v=-\operatorname{ord}_{\mathfrak p}(a)\log N\mathfrak p/D\) for \(a\ne0\) at the finite place corresponding to \(\mathfrak p\).
The product formula gives \(\sum_v\lambda_v\log R_v=-2U\), and the infinite weights sum to one counting both complex embeddings.

At infinity subtracting the conjugated additive identity leaves individual absolute differences \(\big||z_j|^{-1}-|z_j|\big|=2\sinh\ell_j\).
The remaining product of modulus factors is \(e^{-T_v}\).
Superadditivity of \(\sinh\) on nonnegative arguments is strict for two positive arguments.
Thus \(0<R_v\le1-e^{-2T_v}\), with \(T_v>0\) and equality possible only for one entry off the circle.
Inversion invariance bounds the infinite average of \(T_v\) by \(2U\).
For \(f(t)=\log(1-e^{-2t})\), the derivative \(2/(e^{2t}-1)\) is positive and strictly decreasing.
Dropping the nonpositive finite terms and applying Jensen gives \(-2U\le f(2U)\), equivalently \(X^2-X-1\ge0\) for \(X=e^{2U}>0\).
This proves (6) directly.

For the conjugates in (3), equality in (6) would force \(T_v=2U=\log\varphi\) and equality in (5) at every infinite place.
Each embedding then has one exceptional modulus \(\varphi^{\pm1}\) and three unit moduli.
Taking \(K=E\), the images of \(z_0=w\) alone exhaust all its rational conjugates by normality and the splitting field orbit property.
For the off-circle entry \(\alpha\) of one embedded tuple, some \(\rho\in\operatorname{Gal}(E/\mathbb Q)\) takes it to a unit-modulus entry.
Complex conjugation also preserves \(E\).
Since \(\alpha\bar\alpha\) satisfies \(X^2-3X+1=0\) and \(|\rho(\alpha)|=1\), we have
\[
  |\rho(\bar\alpha)|=|\rho(\alpha\bar\alpha)|\in\{\varphi^2,\varphi^{-2}\}.
\]
Both are impossible for a conjugate of \(w\).
This uses composition of automorphisms without interchanging them.
All four heights equal \(h(w)=h(w')\), so \(4h(w)>\tfrac12\log\varphi\).
The integral for \(\log(3/2)\) is strictly greater than \(1/3\), giving the remaining strict comparisons in (2).

### Rank estimate and comparison statements

I checked the use of C904 v271 over the varying number field \(L\).
For a fixed ordered pair of distinct relative conjugates of \(a\), the product formula bounds the negative logarithm of the normalized distance by \(2h(a)\) on average over all embeddings of a common normal field.
For relative degree \(m\ge2\), the logarithm series at \(t=1-1/m\) bounds the mean square of the reflected averages by \(2h(a)+(2\log m+1)/m\).
The passage to phases adds at most \(4h(a)\), and \(m=1\) satisfies (3) there directly.
Each unordered pair occurs twice in the Gram error, giving \(12h_{ij}+6\log(2m_{ij})/m_{ij}\).
The embedded relation space lies in the kernel of the scaled value matrix.
Projection and Cauchy–Schwarz add twice the squared change to this matrix, at most another \(4h_{ij}\) per pair on average.
All averages count extensions with equal multiplicity, so there is no factor depending on \([L:\mathbb Q]\).

For three distinct lines the defect is \(3-2=1\).
The three degrees \(N\) thus give (7), with \(18=3\cdot6\).
Here \(N>576\log6\), and \(\log(2N)=12\log2<12\) gives \((1-18\log(2N)/N)/16>3/144\).
For \(1,w,w'\) with \(c(cA+2e)\ne0\), \(h(w/w')\le h(w)+h(w')\) gives the denominator 64 in the resulting lower bound for \(h(w)\).
That bound is less than \(1/64\), whereas (2) exceeds \(1/24\) and also covers the centered case.

Real traces give a totally real \(E\) since all embeddings permute its generators.
This holds for Salem pairs, and \(w\notin L\) excludes \(0,\pm1\).
Thus the linear specialization of Sch73 gives \(h(w)\ge(\log\varphi)/2\) from \(X-w\) with the corrected exponents and the denominator ideal included.
C345 v754 and v759 concern bounded width in height units and positive embedding density for powers of one root, with the limit in v759 for a fixed choice of parameters.
C933 v4 uses a projective tuple and radical.
None of these comparisons supplies (3) or (6).

### Source evidence and scope

I checked the rendered BZ97 definition on printed p. 103 and Corollary 2.1 and its examples on p. 105.
The source incorporates \([K_v:\mathbb Q_{v|_{\mathbb Q}}]/D\) in its absolute values, giving \(\log H=h\).
The source integer is zero for \((z_0,z_3,-z_1,-z_2)\), independently of the orbit size denoted by \(N\) here.
Equation (4) makes the reciprocal sum nonzero and the signs preserve height.
The source product bound \(\sqrt{\varphi}\) gives exactly (6).
Its examples for \(r\ge4\) have sum one, since the last \(r-2\) terms sum to zero.
They give equality for general tuples and do not supply a conjugate equality case or the strictness in (2).
Corollary 2.2 concerns a full list of conjugates.
I checked the reference to Beukers and Zagier in Smy08, §6.5, printed p. 333.
The separate Zag93 comparison has four exceptions and concerns a pair normalized to sum one, which here would introduce the height of \(S\).

I used the cited fixed results and their review evidence at the indicated interfaces, including the independent alternating action, without re-auditing the earlier classification arguments.
For Smy71, Mil22, Sch73 and Zag93 I used the recorded source inspections at statement and applicability scope.
I did not audit the original external proofs.
The proof of (6) and of its strict form here is independent of BZ97 and of the rank estimate.
The equality \(h(x_j^{\pm n_i})=n_i\mu/d\) concerns the original powers individually.
Even simultaneous decay of those heights gives no corresponding small height for the nonconstant affine images.
This finding decides neither alternative of the unrestricted Mahler measure problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and thresholds](../../claims/Yin_C_G0904_v272.md#origin) | Rank obstruction for three elements and scope of the proposed construction. |
| [Finding](#finding) | [Records and traces](../../claims/Yin_C_G0904_v272.md#statement) | Strict minima, eventual root properties, inverse pairs, splitting field and distinct traces at every positive power. |
| [Finding](#finding) | [Trace action](../../claims/Yin_C_G0904_v272.md#field) | The alternating factor, disjoint supports, fixed field, independent exponents and nonzero sum in (1). |
| [Finding](#finding) | [Orbit and rank](../../claims/Yin_C_G0904_v272.md#degree) | Trivial stabilizer, interpolation, field sizes, relation and all three relative degrees. |
| [Finding](#finding) | [Affine choices](../../claims/Yin_C_G0904_v272.md#affine) | Zero, constant, centered and uncentered cases, proportional rows, arbitrary rescaling and the precise reach of (2). |
| [Finding](#finding) | [Conjugate quadruple](../../claims/Yin_C_G0904_v272.md#square) | Distinct nonzero images in (3) and the third flip excluding a zero opposite sum. |
| [Finding](#finding) | [Reciprocal sum](../../claims/Yin_C_G0904_v272.md#reciprocal) | Both factorizations in (4) and all vanishing alternatives. |
| [Finding](#finding) | [Local and global bounds](../../claims/Yin_C_G0904_v272.md#height) | Finite denominators, infinite places, product formula, strict concavity and (5)–(6) for the general tuple. |
| [Finding](#finding) | [Strictness](../../claims/Yin_C_G0904_v272.md#strict) | Equality at each embedding, conjugation in the normal field, contradiction in the moduli and constants of (2). |
| [Finding](#finding) | [Rank and other bounds](../../claims/Yin_C_G0904_v272.md#comparison) | Degree substitution and constants in (7), total reality, Schinzel and the distinct four-term settings. |
| [Finding](#finding) | [Source and limits](../../claims/Yin_C_G0904_v272.md#attribution) | Zag93 comparison, BZ97 special case, equality examples and original power heights. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Strict record (9), unit and reciprocal reduction, norm descent and power degrees. |
| [Finding](#finding) | [C345 v264](../../claims/Yin_C_G0345_v264.md#labels) | Torsion classes, products and identification of multiplicative labels. |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#statement) | Formula (1) at fixed positive measure ceiling, singleton compression and two roots per label. |
| [Finding](#finding) | [Independent factors](../../claims/Yin_C_G0345_v270.md#partition) | Uniform block size and removal of diagonal links in the label action. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#statement) | Both alternatives for the action above inverse pairs, solely to check that no particular lift is required. |
| [Finding](#finding) | [C933 v4 heights](../../claims/Yin_C_G0933_v4.md#weights) | Ideal-order weights, product formula, inversion, products and powers only. |
| [Finding](#finding) | [C904 v271](../../claims/Yin_C_G0904_v271.md#statement) | Rank defect (1) for arbitrary number fields, relative degrees, absolute heights and both thresholds. |
| [Finding](#finding) | [Relative averaging](../../claims/Yin_C_G0904_v271.md#phases) | Normalized differences, reflection and phase estimate (3) in the rank input. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0904_v271.md#rank) | Multiplicity, projection, Gram and scaling costs yielding the constants 16 and 6. |
| [Finding](#finding) | [Degree threshold](../../claims/Yin_C_G0904_v271.md#descent) | Independence criterion at three terms only. |
| [Finding](#finding) | [C345 v754](../../claims/Yin_C_G0345_v754.md#statement) | Width and density hypotheses and four actual exponents for comparison. |
| [Finding](#finding) | [C345 v759](../../claims/Yin_C_G0345_v759.md#statement) | Fixed parameters and the long-power height limit in (2) for comparison. |
| [Finding](#finding) | [C933 v4 tuple](../../claims/Yin_C_G0933_v4.md#four-terms) | Projective tuple built from two powers and comparison with the radical only. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the record argument and R1890 for (9). |
| [Finding](#finding) | [C345 v264 decision](../../claims/Yin_C_G0345_v264.md#decision-alternating-sections-mahler-spectrum-reviewed) | Selection of the class and label definitions. |
| [Finding](#finding) | [C345 v270 decision](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | Selection of (1), the kernel argument and R562 v270. |
| [Finding](#finding) | [C345 v274 decision](../../claims/Yin_C_G0345_v274.md#decision-signed-orientations-relative-gap-reviewed) | Scope of the two inversion alternatives. |
| [Finding](#finding) | [C933 v4 decision](../../claims/Yin_C_G0933_v4.md#decision-common-powers-of-conjugates) | Location of the height conventions and four-term comparison. |
| [Finding](#finding) | [C904 v271 decision](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) | Selection of (1), its relative estimates and R2177. |
| [Finding](#finding) | [C345 v754 decision](../../claims/Yin_C_G0345_v754.md#decision-critical-support-rank-reviewed) | Scope of the four-term support comparison. |
| [Finding](#finding) | [C345 v759 decision](../../claims/Yin_C_G0345_v759.md#decision-critical-signature-height-reviewed) | Scope of the limiting-height comparison. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of the strict minimum and power-preserving descent in C933 v35. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Independent coverage of the natural alternating factors and its reliance on the earlier primitive action exclusions. |
| [Finding](#finding) | [R2177](Yin_R_G2177_v1.md#finding) | Independent coverage of the phase and rank constants and strict degree threshold over varying fields. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure versus absolute height, local absolute values and field enlargement. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded inspection of the reciprocal reduction used within C933 v35. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict multiplicative threshold and exclusions for reciprocity. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | Characteristic zero, normality and the orbit of a conjugate in Remark 3.14, p. 46. |
| [Finding](#finding) | [Sch73 Theorem 2](../literature/Sch73/Yin_U001.md#theorem-2) | Totally real case and the corrected first row of the exterior-root estimate. |
| [Finding](#finding) | [Sch73 linear case](../literature/Sch73/Yin_U001.md#linear-height) | Nonzero element with conjugate product different from one and the denominator ideal. |
| [Finding](#finding) | [Smy08 U002](../literature/Smy08/Yin_U002.md#4-zagiers-height-bound-and-the-degree-conversion) | Zag93 Theorem 1, height convention and four exceptional values only. |
| [Finding](#finding) | [BZ97 statement](../literature/BZ97/readme.md#sum) | Corollary 2.1, signed specialization, reciprocal sum and scope of equality examples. |
| [Finding](#finding) | [BZ97 p. 103](../../literature/pdf/BZ97.pdf#page=1) | Original article and multiplicative height with normalized absolute values. |
| [Finding](#finding) | [BZ97 p. 105](../../literature/pdf/BZ97.pdf#page=3) | Original Corollary 2.1 and following paragraph, distinction from Corollary 2.2. |
| [Finding](#finding) | [Smy08 p. 333](../../literature/pdf/Smy08.pdf#page=12) | Section 6.5 reference to Beukers and Zagier for provenance only. |
