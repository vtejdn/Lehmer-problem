---
author: Yin
---

# Independent review of height loss in a difference of powers

## Finding

I found no mathematical gap in (1)–(8) of [C904 v315](../../claims/Yin_C_G0904_v315.md#statement) under the stated hypotheses.
The gap in (4) applies to the whole rational integer Laurent polynomial \(F=A^k-DB^k\).
The block identity in (6) leaves the full cofactor measure to be bounded.
This intermediate review makes no Task assessment.

I reviewed the entire working file `mathematics/claims/Yin_C_G0904_v315.md` at SHA-256 `8B3A582731750155133B8CA125399A178817449B26ABB5DD3DA0AC20EFD01F9D` for Sheng Yin at 2026-12-30T12:43 UTC.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed target, the review questions and the Task and delegation context.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories, selectors and earlier findings withheld.
I then compared the applicable decisions, source evidence and prior reviews at the interfaces below.

### Measures and the derivative comparison

For each embedding the logarithms of the nonzero Laurent polynomials are integrable after removing monomial factors, including at zeros on the circle.
The maximum and minimum of two such logarithms are integrable as well.
A single embedded measure can be negative.
For either extreme coefficient \(q\) the root formula, with inversion for the lower end, gives
\[
  \mathcal M(Q)\ge \mathbb E_\sigma\log|\sigma q|
      = [K:\mathbb Q]^{-1}\log|N_{K/\mathbb Q}(q)|\ge0 .
\]
This uses integrality and counts both embeddings of every complex pair.
Extension repeats each embedding equally often.
Every finite coefficient maximum of an integral pair is at most one, so the full height of the given pair is at most its archimedean average.
For a pair containing \(1\) every finite maximum is one.
These comparisons allow nonprimitive pairs and common factors.

Equation (5) occurs at the start of the derivative section of C979 v13.
R2842 checks that equation for arbitrary nonzero rational functions, including constants, independently of the grouping hypotheses.
In its supporting calculation C917 v94 defines the weights under `#real-weights` and gives (7) under `#green`.
The arbitrary scale occurs in the proof of (7) in C917 v96.

For degrees at most \(h\) the order at zero has magnitude at most \(h\), and the sum of absolute multiplicities elsewhere is at most \(2h\).
After scaling by \(h\), the two signs and the two radial ranges give four sums of kernels of nonnegative real part up to signs and boundary conjugation.
Together with the absolute constant term from the kernels, their five center values sum to at most two.
For each such function \(Z\), the inequality \(1+5|Z|^2\le |1+\sqrt5 Z|^2\) allows centered Jensen on the rational function \(1+\sqrt5 Z\), which has neither zeros nor poles in the open disk.
Cauchy–Schwarz for the five terms and concavity give \(5\log(1+2/\sqrt5)\) as an upper bound for the mean positive logarithm before restoring the order at zero.
Restoring it costs at most \(\log 2\).
This verifies a uniform bound \(C_1=5\log(1+2/\sqrt5)+\log 2\) with no vanishing condition at the origin.

Put \(M=(k+1)v\), take \(h_F=2M\) and take \(h_A=h_B=h_D=2v\).
The supports lie respectively in \([-M,M]\) and \([-v,v]\), so clearing negative powers gives the required degrees.
Writing \(Z_Y=\max(1,|L_Y|/h_Y)\), I obtain
\[
 J\le (1+2M+2v+4kv)Z_F Z_D Z_A Z_B
     \le 6M Z_F Z_D Z_A Z_B .
\]
Thus (7) costs just \(\log M+C\) with \(C=\log 6+4C_1\), uniformly in the power, the degrees and the embedding.

Expanding \(FDB(L_F-L_D-kL_B)\) cancels both terms from differentiating \(DB^k\) and leaves \(A^{k-1}W\).
Expanding \(FA(L_F-kL_A)\) cancels the \(A^k\) contribution and leaves \(B^{k-1}W\) with the same sign.
In the region \(|A|\ge |B|\) the first identity introduces \(|DB|\), and in the other region the second introduces \(|A|\).
Both are bounded in their respective regions by \(\max(1,|D|)\min(|A|,|B|)\).
For \(W\ne0\) the excluded zeros form a finite set at each embedding.
Integrating the exact signed logarithm of the minimum contributes \(\mathcal M(A)+\mathcal M(B)-T(A,B)\) after averaging.
Moving the last term to the left gives precisely \(kT(A,B)\) in (1).

At either sum of endpoint exponents only the triple of corresponding endpoints can contribute.
The Euler derivative multiplies the coefficient by its signed exponent, including zero, giving exactly the stated integer multiplier of the three coefficients.
When \(s>0\) the chosen triple survives and remains extreme even if the other endpoint cancels.
The norm estimate above yields \(\mathcal M(W)\ge\log s\).
For \(s=0\) the proof of (1) only requires \(W\ne0\).
Bounding both measures by \(T(A,B)\), or just the larger one, gives the two inequalities of (2).
The triangle inequality bounds both \(|B|^k\) and \(|F|\) by \(2\max(1,|D|)\max(|A|,|B|)^k\), proving (3).

### The separate gap for the full difference

For \(m(F)\le1\) rationality gives \(\mathcal M(F)=m(F)\), and \(L\le L_0=1+H+\log(1/c)+C\).
For \(k\ge3\), (2) gives \(kT(A,B)\le3L_0\).
For \(k=2\) the smaller measure hypothesis gives \(2T(A,B)\le2L_0+2H\).
Consequently (3) and the finite place comparison bound the full height of \((B^k,F)\) by
\[
 H_1=\max(3L_0,2L_0+2H)+H+\log 2 .
\]
No bound on an individual embedding or on the field degree enters this estimate.

Fix the same simple nonzero nontorsion root \(\alpha\) of the rational \(F\) throughout.
If \(B^\sigma(\alpha)=0\), the identity forces \(A^\sigma(\alpha)=0\) and both summands vanish to order at least \(k\), since \(D^\sigma\) is regular there.
Thus the pole order of \((B^\sigma)^k/F\) at \(\alpha\) is one for every embedding.
At any nonzero nontorsion point \(\beta\) its positive pole multiplicity is
\[
  \big(\operatorname{ord}_\beta F-k\operatorname{ord}_\beta B^\sigma\big)_+
       \le \operatorname{ord}_\beta F .
\]
The maximum over embeddings is Galois invariant as a multiplicity function because conjugation permutes the embeddings.

These are precisely the inputs of C904 v309 (8).
In its proof the two rational row spaces preserve the two separate minima of orders.
Their positive difference \(j\) lies between the minimum and maximum pole multiplicities by (9), even when different embeddings minimize the two orders.
In particular \(j(\alpha)=1\).
The common box and the height bound give \(Z\ll e^{12H_1}\) in the shortening argument.
The weight \(j\) depends on the full vector of orders and vanishes on the zero vector, as required by C147 v303 (2).
This gives a nonconstant primitive product dividing \(P_{\max}\) and the lower bound \(m(P_{\max})\ge c_0(1+H_1)^3e^{-36H_1}\) for some absolute \(c_0>0\).
The argument uses neither invariance of all pole orders in v309 (7) nor the bounded length factor theorem used for v309 (3).

After a monomial shift the multiplicity bound gives divisibility of \(F\) by \(P_{\max}\) over the rationals.
Primitivity of \(P_{\max}\) and Gauss's lemma give an integral quotient even when \(F\) has content greater than one.
Its measure is nonnegative, so \(\epsilon(c,H)=\min(1,c_0(1+H_1)^3e^{-36H_1})\) also covers \(m(F)>1\).
This proves (4) without selecting an arbitrary factor of the difference.

### The shift and the cofactor

Write \(u_r\) for the leading coefficient of \(U\).
For \(r\ge2\) the two extreme coefficients of \(A\) are \(2u_r\) at \(\pm r\), those of \(D\) are one at \(\pm2\), and those of \(F=4G\) are \(4u_r^2\) at \(\pm2r\).
This includes \(r=2\), with \(v=r\), \(s=2r-2\) and \(3r/s\le3\).
Since \(B=1\), the smaller measure vanishes and \(\mathcal M(F)=\log4+\mathcal M(G)\).

For \(q_\sigma=\max(1,|\sigma a|)\) the circle bounds are \(|w^\sigma|\le3q_\sigma\) and \(|D^\sigma|\le13q_\sigma^2\).
Thus \(I(D)\le2h(a)+\log13\), and \(U(t)=(A+w)/2\) gives \(I(U(t))\le I(A)+h(a)+\log2\).
Together with (2) this gives the first bound of (5).
For the second, \(I(G)\le I(F)\le2I(A)+I(D)+\log2\) by (3).
The resulting errors are at most \(3h(a)+O(1)\) and \(6h(a)+O(1)\), respectively, with absolute constants independent of \(r,u_r,K\) and \(a\).

In a common field the node values annihilate the quadratic expression, so the remainder on monic division by \(B_0\) vanishes at all its distinct roots and has smaller degree.
Division preserves integrality.
The block stabilizer fixes exactly its coefficient field, so every block occurs with frequency \(1/u\) under embeddings.
Their product at \(t\) equals \(X^{-d/2}P(X)\), giving \(\mathcal M(B_0(t))=\mu/u\) by additivity.
This proves (6).
Even if all nonzero roots of \(C_0(t)\) are torsion, the logarithm of the absolute norm of its leading coefficient divided by the field degree remains in its measure.
Equations (5) and (6) leave this coefficient contribution and the full cofactor measure uncontrolled for a general integral interpolant.

### Evidence and limits

The byte prefixes through the final prose newline of C979 v13, C904 v309 and C904 v314 match the respective SHA-256 values recorded in R2842, R2861 and R2878.
I checked the cited mathematical interfaces directly and used the selected decisions and reviews at their recorded scopes.
The local source inspections below support the normalizations, boundary integrability, primitive products and field facts used here.
I found no outstanding source issue for these uses.
I did not re-audit the original publications or the complete proofs of all earlier Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v315 context](../../claims/Yin_C_G0904_v315.md#origin) | I checked how completing the square relates the two estimates to the cofactor problem. |
| [Finding](#finding) | [C904 v315 statement](../../claims/Yin_C_G0904_v315.md#statement) | I checked the hypotheses, height conventions, quantifiers and conclusions (1)–(6). |
| [Finding](#finding) | [C904 v315 comparison](../../claims/Yin_C_G0904_v315.md#comparison) | I checked (7)–(8), the signed integral, both extreme coefficients and (1)–(3). |
| [Finding](#finding) | [C904 v315 gap](../../claims/Yin_C_G0904_v315.md#gap) | I checked the uniform height, the simultaneous simple pole and the integral quotient proving (4). |
| [Finding](#finding) | [C904 v315 quadratic](../../claims/Yin_C_G0904_v315.md#quadratic) | I checked the scaling, the shift costs in (5), the block average and the cofactor in (6). |
| [Finding](#finding) | [C979 v13 derivatives](../../claims/Yin_C_G0979_v13.md#derivatives) | I checked (5) for the four rational inputs at the two scales used in (7). |
| [Finding](#finding) | [R2842](Yin_R_G2842_v1.md#finding) | I verified the independent coverage of (5), including the order at zero and the radial decomposition. |
| [Finding](#finding) | [C917 v94 weights](../../claims/Yin_C_G0917_v94.md#real-weights) | I checked the signed logarithmic derivative and the definition of its positive logarithm integral. |
| [Finding](#finding) | [C917 v94 bound](../../claims/Yin_C_G0917_v94.md#green) | I checked the five groups and concavity in (7). |
| [Finding](#finding) | [C917 v96 scale](../../claims/Yin_C_G0917_v96.md#ranks) | I checked the arbitrary positive scale in the argument for (7). |
| [Finding](#finding) | [C917 v79 kernels](../../claims/Yin_C_G0917_v79.md#actual) | I checked the two radial formulas and the conjugation on the circle. |
| [Finding](#finding) | [C904 v309 height](../../claims/Yin_C_G0904_v309.md#statement) | I checked the full height of the given pair and the sign of each finite contribution. |
| [Finding](#finding) | [C904 v309 rational rows](../../claims/Yin_C_G0904_v309.md#descent) | I checked the pivot construction and (6) used for the two lists. |
| [Finding](#finding) | [C904 v309 orders](../../claims/Yin_C_G0904_v309.md#orders) | I matched the hypothesis and the maximum multiplicities of (8) to the quotient in (4). |
| [Finding](#finding) | [C904 v309 box](../../claims/Yin_C_G0904_v309.md#box) | I checked the common presentation and the size and coefficient bounds used in shortening. |
| [Finding](#finding) | [C904 v309 minima](../../claims/Yin_C_G0904_v309.md#minima) | I checked (9) with independently minimized orders. |
| [Finding](#finding) | [C904 v309 shortening](../../claims/Yin_C_G0904_v309.md#shortening) | I checked the choice of weights in (8) and the exponent 36. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked the independent scope of the order estimate and the separate reliance of (3) on bounded length. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked the triangular row transformation and the finite determinant bound in (4)–(5). |
| [Finding](#finding) | [C904 v284 relation](../../claims/Yin_C_G0904_v284.md#translates) | I checked the use of signed maximal minors to produce the common relation. |
| [Finding](#finding) | [C147 v310 shifts](../../claims/Yin_C_G0147_v310.md#shifts) | I matched the mass, shift box and bound (2) for the retained rows. |
| [Finding](#finding) | [C147 v303 selection](../../claims/Yin_C_G0147_v303.md#statement) | I matched the complete order classes and permissible weights in (2). |
| [Finding](#finding) | [C904 v314 setting](../../claims/Yin_C_G0904_v314.md#statement) | I checked the record, trace labels, common shift and block notation used in (6). |
| [Finding](#finding) | [C904 v314 fields](../../claims/Yin_C_G0904_v314.md#fields) | I checked the block stabilizer, conjugacy and the product after trace substitution. |
| [Finding](#finding) | [R2878](Yin_R_G2878_v1.md#finding) | I checked its coverage of the trace nodes and the degree of the block coefficient field. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used Section 1 of arXiv 0905.0604v1, pages 1–2, for probability measure and total logarithmic measure including the leading coefficient. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the TIFR electronic edition, Part I, Section 1.2, (1.2), for centered Jensen and integrability at boundary zeros. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I applied Lemma III.6.11, pages 162–163, over the integers after a Laurent shift. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I used the 2022 edition, Proposition 3.2, Theorem 3.10 and Remark 3.14, for the fixed field and the orbit counts. |
