---
author: Yin
---

# Independent review of the interval of rational maps with bounded height

<a id="finding"></a>
## Interval, sharp count and costs on strict records

At 2026-12-28T15:04 UTC I found the full argument of [C147 v297](../../claims/Yin_C_G0147_v297.md#statement) valid at its stated scope, including the example and the conditional estimates for strict records.
This finding binds the final candidate before assessment, SHA-256 `A73803F78D0BC8BFF1EC43EF94E799A5D2160E7B27DAB5ECE032F0381017797F`.
I reviewed this intermediate Claim for Sheng Yin as an isolated Codex agent outside proof development.
I formed and reported my first findings from the candidate and the requisite mathematical passages before consulting the selected assessments, prior reviews and source records.
I received no proof development discussion, author defenses or prior verdict on the candidate.

The initial candidate had SHA-256 `1856792410396FB9F122EB3016AA0DA95DBEA6CA205C7A20454E1DE2C5A715AA`.
I flagged that the wording after (8) could suggest an example of strict containment.
The revised sentence states exactly what follows from the estimate, namely containment with equality left undecided.
I reread the revised text and verified that reverting just this sentence in memory reproduces the initial digest.
No inference or hypothesis changed.

### The selected roots and the short relation

The two exponents after division satisfy \(0<J_i<Q\) and \(\gcd(Q,J_1,J_2)=1\).
The order at zero of \(R_i(Z^Q)\) is a multiple of \(Q\), so neither difference row vanishes identically.
The selected points form a finite union of complete algebraic conjugacy classes containing \(\alpha^g\).
In particular, the existence of even one such map forces \(\alpha\) to be algebraic although the original hypothesis only requires infinite multiplicative order.

For a nonconstant map the construction in v289 gives an integral presentation without a degree restriction.
For a constant, the logarithm of the larger absolute entry of its reduced integer pair is exactly its height.
Concatenating the two lists scaled by \(Q\) and adjoining \(J_1,J_2\) gives a nonzero substitution vector even for two constants.
The new coordinates have radius one and subtraction at most doubles the larger coefficient length.
Thus \(n,\log(2+R),\log S\) and the logarithmic coefficient length in v290 are each bounded by \(\exp(O(1+H))\).
The same holds for its parameter \(Z\) with \(\ell=1\).
The selector is the indicator of \(e_1>e_2\) and \(e_3>e_4\), hence is bounded by \(e_1\) on the entire nonnegative lattice.
Subtracting denominator orders removes any common multiplier, excludes poles and tests precisely the two equations, even for coincident maps.
Kronecker gives \(m(P)>0\), so the positive branch of v290 gives (5) uniformly in \(Q\).

The grid has \((\lfloor\sqrt Q\rfloor+1)^2>Q\) points, giving a nonzero difference with the claimed norm.
For negative exponents interchange the corresponding normalized rows before taking powers.
All rows used in division are nonzero at the selected images since the values are finite and nonzero.
If the identity fails, the triangle inequality for the cleared difference gives (6), since \(X^k\) has unit modulus on the circle.
Two selected points over the same image have quotient annihilated by all three of \(Q,J_1,J_2\), hence are equal.
Each primitive irreducible factor of \(P\) contributes its total measure as the sum of absolute heights over its full orbit, including the finite places.
Raising to \(Q\) multiplies each height by \(Q\), and injectivity keeps this sum over distinct image roots.
After a monomial shift, the integral difference contains every corresponding primitive factor, with all further factors and content contributing nonnegative measure.
Consequently \(\sqrt Q\le(\log 2+2H)\exp(C_1(1+H))\) if the identity fails.
This proves (7) for one absolute threshold, including \(H=0\).
An identity with one zero coefficient would force the other function to be a signed monomial by factorization over the rationals, contrary to its evaluation.

### From the relation to every map in the interval

The two contents of a jointly primitive pair are coprime, so their positive powers stay coprime by Gauss's lemma.
Inversion and cancellation of monomials preserve height, giving the homogeneity formula also for negative and zero powers.
The polynomial \(U-YV\) is primitive because the two sets of coefficients have disjoint \(Y\)-degrees.
The function \(\log|U-YV|\) is integrable, and integration first in \(Y\) gives \(h(R)\).
Any common divisor with \(V\) divides \(U\), so v292 (4) applies to that entire row with the identity substitution and joint height at most \(h(R)+\log 2\).
For \(0<h(R)\le1\) this gives an absolute positive lower bound.
If \(h(R)=0\), both row measures vanish and the nonnegative differences from the logarithm of the maximum have zero integral.
Equality of the moduli extends by continuity, so any nonzero root, necessarily on the circle, would be shared.
This leaves just the signed monomials.

The prime valuations of the rational scalar are essential for constants.
Together with the indicated polynomial valuations they give a free abelian quotient in which every member has nonzero image.
Pairing with one large denominator gives the same rational line for all images, since each common \(Q\) is divisible by that denominator.
Projection onto a nonvanishing coordinate realizes the subgroup as a nonzero subgroup of \(\mathbb Z\), even before finiteness of the set is known.
A generator is a finite product of powers of actual members and has finite nonzero value at \(x\).
Reduction by \(X\) gives \(j_0\) in the required range, and evaluation excludes both a negative sign and \(j_0=0\).
The integer equality \(j=eq+tj_0\) determines the monomial even for \(t<0\), and gives \(Q_j\mid Q_{j_0}\).
Homogeneity gives \(c\le h(W)\le H\), so the generator belongs to the family.
One can increase \(C\) absolutely to ensure \(Q_{j_0}>L>2H/c\ge2r\).
Thus no indicated residue vanishes or repeats, and every indicated power meets the inclusive height cutoff.
This proves both inclusions and uniqueness in (1).
Without a large denominator the reduced fractions give at most \(\sum_{b\le L} b\) indices, including the empty case, proving (3) together with \(2r\le2H/c\).

Under the stated isomorphism \(R(x^{-1})=\alpha^{-j}\), and reversing and swapping the rows preserves their joint height.
Uniqueness therefore gives the reciprocal identity.
The reversal pairs have opposite valuations, each fixed valuation away from \(X\) is zero, and the remaining rational scalar squares to one.
At least one distinct pair occurs, since a signed monomial is impossible.
The two primitive rows have equal circle moduli, so each unit of exponent costs the measure of one factor.
Smyth gives at least \(\log\vartheta\) for a monic member and the leading coefficient gives at least \(\log 2\) for a nonmonic member.
This proves (2) without using a strict record.

### Attainment and the separate cost cutoff

The cubic has no rational root and its negative local maximum leaves just one real root \(\vartheta\).
The product of all three roots is one, so the two nonreal roots have modulus \(\vartheta^{-1/2}\).
Its reversal is a distinct irreducible, so the indicated pair is reduced and has height \(\log\vartheta\).
The numerator of \(B\) is positive at the simple root \(\vartheta\) of its denominator.
The sign change of \(B(t^q)-t\) gives a root to the right of \(\vartheta^{1/q}\), and uniform convergence of \(B(t^q)\) to one on \(t\ge1+\epsilon\) excludes that entire range eventually.
The polynomial of degree \(3q+1\) is monic with constant term one, and reversal interchanges its two summands.
The relation lattice for \((q,1)\) is generated by \((1,-q)\), so Lawton applies to the fixed two-variable polynomial even with torus zeros.
The inner integral gives \(\log\max(|F|,|F^*|)\), and the limiting total logarithmic measure is \(\log\vartheta\).
A nonreciprocal minimum and its distinct reversal would contribute twice that amount or more, impossible eventually.
Thus the chosen real root is a reciprocal unit on a tail.
For every fixed \(H\ge\log\vartheta\), index one and the reduced signed powers attain (2) as soon as the conjugacy and both required strict inequalities on \(q\) hold.
This includes equality at every integral multiple of \(\log\vartheta\).

In the strict record application a pole cannot give divisibility, and a finite return gives the value \(\beta^j\) for a conjugate \(\beta\).
Preservation of degree gives \(\mathbb Q(\beta)=\mathbb Q(\beta^j)=\mathbb Q(x)=\mathbb Q(\alpha)\).
The selection in v996 uses the original record and a polynomial taking \(\beta\) to \(\alpha\), with both measures equal to \(\mu\le1\) eventually.
The chosen preimage belongs to the splitting field and preserves degree at every positive power.
Thus v920 part 1 gives \(\beta=\xi\alpha^{\pm1}\), and taking the order of the torsion phase identifies powers of two conjugates, forcing the phase to be one.
This argument is uniform in \(j,q\).
Inversion preserves the primitive pullback up to sign by reciprocity and gives distinct orientations.

Removing one copy of \(P_q\) subtracts exactly \(q\mu/d<1/(2D)\) from \(M_j\).
Each \(P_j\) is monic irreducible of degree \(d\) with constant term one and \(D_j\ge D\).
For the constants \(a_0,C_0\) of v995 (2), take \(0<a<a_0/2\) with \(aC_0<1/2\).
Then \(M_j\le a\log\log D+1/(2D)\) meets that threshold and the multiplier is at most \(\exp(O((\log D)^{aC_0}))=D^{o(1)}\).
The remaining factor \(D_j^{-1/2}\log(2\sqrt{D_j})\) decreases for large \(D_j\).
This gives one upper error tending to zero for all these maps and budgets, independent of their degrees.
Enlarging \(C_3\) absorbs the height increment in both exponential thresholds.
In the large denominator case the oriented maps are therefore unique, and inversion gives exactly two maps at each admitted index.
The floor in (8) retains the upper error, as required for varying \(H\).
For prime \(q\) every allowed \(j\) has \(Q_j=q\).
The inclusion of the cost indices in the height interval asserts neither equality nor an example of strict containment.

### Sources and limits

I found the recorded source evidence sufficient for each use.
I accept Den09, arXiv:0905.0604v1, §1, pp. 1–2 for the integral, integrability and root formula, and Theorem 14 on p. 12 for Lawton's full specialization limit.
The absolute height formula and Kronecker criterion are as in Smy08, arXiv:math/0701397v2, pp. 322–323, including the leading coefficient and the degree divisor.
The disputed normalized height sentence in Den09 is unused.
I accept Hun74, Lemma III.6.11, pp. 162–163 for content and Smy71, published p. 169 for the nonreciprocal bound at nonzero algebraic integers different from one.
The coefficient lemma endpoint qualification in the Smy71 inspection does not affect that theorem.

I compared the selected decisions, cited arguments and applicable earlier independent findings below.
The texts before assessment of v289, v290, v292, v995 and v996 reproduce their respective review digests with LF endings and a single final newline.
For v919 I checked the normalization directly and reproduced the 20,208-byte digest input of R1610 by omitting only the subsequent Mah64 attribution line in memory.
The added line concerns a discriminant estimate outside the normalization.
I used the earlier findings at their stated scopes without reauditing all upstream proofs or reopening the original publications.
I did not inspect development history, verify existence of shrinking strict records or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v297.md#origin) | Earlier count and mathematical scope of the comparison. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v297.md#statement) | All hypotheses and conclusions (1)–(3), including constants, arbitrary degrees, uniqueness and attainment. |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_G0147_v297.md#pair) | Equations (4)–(7), common multipliers, coincident maps, primitive measure and injection. |
| [Finding](#finding) | [Height](../../claims/Yin_C_G0147_v297.md#height) | All integer exponents, uniform positive gap and zero case. |
| [Finding](#finding) | [Interval](../../claims/Yin_C_G0147_v297.md#interval) | Generator, signs, negative powers, both inclusions, denominator and conjugacy. |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0147_v297.md#example) | Real roots, limit, reciprocal unit on a tail and sharp count for each fixed budget. |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0147_v297.md#cost) | Both bounds in (8), orientation, uniform error, two maps, containment and prime case in the clarified version. |
| [Finding](#finding) | [C345 v919](../../claims/Yin_C_G0345_v919.md#pullback) | Reduced integral rows, joint content, uniqueness and primitive pullback. |
| [Finding](#finding) | [C147 v289](../../claims/Yin_C_G0147_v289.md#layers) | Integer box presentation with height bounds and possible common factors. |
| [Finding](#finding) | [C147 v290](../../claims/Yin_C_G0147_v290.md#selection) | Simultaneous order test with one row as budget and positive branch of (1). |
| [Finding](#finding) | [C147 v292](../../claims/Yin_C_G0147_v292.md#height) | Reduced primitive row in two variables with the identity substitution in (4). |
| [Finding](#finding) | [C345 v996](../../claims/Yin_C_G0345_v996.md#statement) | Previous bounds as comparison, strict record hypotheses, powers and cost convention. |
| [Finding](#finding) | [Orientation](../../claims/Yin_C_G0345_v996.md#orientation) | Both directions of the return test and invariance under inversion. |
| [Finding](#finding) | [Pairs of factors](../../claims/Yin_C_G0345_v996.md#factors) | Reciprocal factorization and height calculation independent of the record hypotheses. |
| [Finding](#finding) | [C345 v920](../../claims/Yin_C_G0345_v920.md#selection) | Part 1 within the orientation argument, at the original degree with both ceilings one. |
| [Finding](#finding) | [C345 v995](../../claims/Yin_C_G0345_v995.md#statement) | Complete primitive pullback in (2), source degree, thresholds and uniform error. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms, probability Haar integral and circle root formula. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height over all places, power scaling and Kronecker criterion. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | Multiplicativity of content for primitive factors and powers. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Monic nonreciprocal factors and the cubic constant. |
| [Finding](#finding) | [Lawton](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14 for a fixed polynomial and diverging sup norm of the shortest relation. |
| [Finding](#finding) | [R2495](Yin_R_G2495_v1.md#finding) | Presentation of unrestricted integral pairs. |
| [Finding](#finding) | [R2519](Yin_R_G2519_v1.md#finding) | Order rules and uniform lower bound for the selected polynomial. |
| [Finding](#finding) | [R2522](Yin_R_G2522_v1.md#finding) | Either reduced row and the height bound. |
| [Finding](#finding) | [R1610](Yin_R_G1610_v1.md#finding) | Primitive normalization of the two rows. |
| [Finding](#finding) | [R1611](Yin_R_G1611_v1.md#finding) | Selection of the prescribed preimage and the degree-preserving case. |
| [Finding](#finding) | [R2330](Yin_R_G2330_v1.md#finding) | Uniformity and growing threshold of the comparison. |
| [Finding](#finding) | [R2331](Yin_R_G2331_v1.md#finding) | Strict records, orientation, factor formula and earlier counting scope. |
