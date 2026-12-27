---
author: Yin
---

# Two-step Witt vanishing for the integral charts in Nguyen-Dang

## Finding

The two-step statement on printed pp. 8–9 of ND26 follows at the stated precision from the indicated Ser26 theorem and range lemma with the number-field instance in the same release.
I found no missing mathematical hypothesis in [the specialization proposed in Ser26 U001](../literature/Ser26/Yin_U001.md#ser26-u001).
The underlying proofs have reported external kernel checks, and I checked the correspondence of selected exported declarations with the primary source.

I completed this review for Sheng Yin at 2026-12-27T16:29 UTC as an isolated agent with no role in proof development.
I first formed the mathematical finding from Nguyen-Dang, Hexagon 2612.05226v1, printed and PDF pp. 5–10, and the selected primary Lean files of Sernau with Claude at commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`.
I then compared the proposed translation and its evidence with the MIT report, the four logs, J218 and selected records of the solution export.
The ND26 PDF has SHA-256 `9712d0fcc9d569c512357e4f819a7bf4f7b240ad8be50bbd30ab02fab02d78c7`.
The reviewed U has SHA-256 `aeea24e8c107e9b1e639433bbac6e3b2e7fa8d53d506747e80378cf6445b1f94`.
The Ser26 bindings below encode the paths under `src/` by replacing each slash with `--`.

### Range and input point

Let \(F\) be a number field of degree \(d\), put \(\mathcal L=1+\log d\) and \(\delta_F=\log|\operatorname{Disc} F|/d\), and use natural logarithms.
For the integer \(R\ge4\) of ND26 put \(Y=R^{32}\) and \(A=32^{18}\).
In `WittVanishing.inVanishingRange_of_pow_mul_le` take
\[
 (n,s,b,y,\kappa,\Lambda)=(2,2,32,R,A,0).
\]
Here \(n>0\), \(\Lambda\ge0\), \(n+8=10\le32\), \(s<32\), \(y\ge2\) and \(b^{18}=\kappa\).
By `log_rootDiscr` and `degreeDiscrError` the remaining inequality is exactly \(R^A(\mathcal L^A+\delta_F)\le H\), including equality.
In particular \(H>0\), even for \(F=\mathbb Q\).
The lemma takes `HasSmallInterpolants F` as an instance argument.
The general instance at `Range.lean` lines 75–84 supplies it for every number field, and `inVanishingRange_top` uses its `top` field for the required threshold.
This gives the range over the full ring of integers for width bound \(a=32\), size \(Y\), depth two and two rounds, uniformly in \(d\).

Use two variables, the single denominator \(u\) and the point \((x,u,u^{-1})\) with \(x\in F\) and \(u\in F^\times\).
The equation in `Atlas.IsPoint` is \(uu^{-1}=1\).
The height test in `HasLargeMultipliers` runs over the two original indices, so it requires exactly \(h(x),h(u)\le H\).
At a place \(v\) over a prime \(q\) the absolute value of a nonzero \(z\) is \(q^{-\operatorname{ord}_v(z)/e_v}\) and the local degree is the ramification index \(e_v\) times the residue degree \(f_v\).
At infinity the absolute value is the ordinary modulus with multiplicity one or two for a real or complex place respectively.
The function used is `Place.abs`, with the multiplicity applied once in `placeAverage` and the sum divided by \(d\).
Thus `absLogHeight₁_eq_placeAverage` gives the height on p. 5, with \(\log^+ 0=0\) and \(h(0)=0\).
The input itself admits \(x=0\) or \(1\) whenever the chart hypotheses hold.

### Size, charts and local choices

One inverse, two variables, two families and the constant summand two give width \(7+\sum_{i=1}^2 \#\mathcal F_i(r_i+2)\le32\), where \(r_i\) is the common list length in family \(i\).
Set every coordinate weight and both family parameters \(\gamma\) to zero.
For `SizeLE`, treat the inverse as a third indeterminate.
A term of coefficient \(c\) and degree \(m\le Y\) uses \(|c|\) signed products of \(m\) variables, with the empty product for constants.
Equivalently the exported constructors of `Size.IsSignedMonomialSum` allow the integer \(c\) at degree budget \(Y-m\), then \(m\) variable multiplications and addition with the other terms at budget \(Y\).
The coefficient sum \(\sum |c|\le2^Y\) leaves a nonnegative unused count that can be assigned to a zero constant, including for the zero polynomial.
The construction in `smallPolysOver` needs no auxiliary constants from the log-house ball and also covers the denominator \(u\) since \(Y\ge1\).
The argument uses integer coefficients throughout.

For `OrderWithModulus.top` the exponents and modulus size vanish.
At finite places \(|f_i|_v\le1\) permits the integral approximant zero in `IsNear`, and the ultrametric inequality gives the converse.
At infinity the radius is \(\exp(0)=1\).
For each family fix a choice over all places with nonzero selected multipliers and mean of \(\log|\lambda_v|_v\) at least \(\gamma+H/Y^2=H/Y^2\).
The local logarithms have finite support since the chosen values belong to a finite set of nonzero elements of \(F\).
Hence the finite sum agrees with the ordinary weighted sum, and Lean's convention \(\log 0=0\) never enters the multiplier test.
These are exactly the remaining large-multiplier conditions.

### The two tests

`WittVanishing.Atlas.exists_vanishingChain` supplies for each cutoff \(N\) a single chain of degree \(Y^2\) at some prime \(\ell>N\).
The quantifier gives arbitrarily large primes and leaves open which primes occur.
It gives no prescribed reduction of the original point.
Write \(k=\overline{\mathbb F}_\ell\).
The chain supplies a commutative \(k\)-algebra \(S\), a \(k\)-algebra map \(\pi:S\to k\), a full Witt point and all the sets \(T_a\) before the choice of a test value.
The retraction \(\pi\) makes the structure map injective, so \(S\) has characteristic \(\ell\).
The coefficient map \(\mathcal O_F\to W(k)\to W(S)\) is unital and therefore evaluates integers by the canonical integer map in the Witt ring.

Truncation is a ring map retaining coordinates zero and one.
The first two ghost polynomials are \(X\) and \(X^\ell+\ell Z\).
For \((X,Z)\) and \((T,V)\) the first coordinates of the sum and product are \(X+T\) and \(XT\).
Solving the ghost identities for their second coordinates over the universal integer polynomial ring gives
\[
 Z+V-\sum_{j=1}^{\ell-1}\frac{\binom{\ell}{j}}{\ell}X^jT^{\ell-j},
 \qquad X^\ell V+T^\ell Z+\ell ZV .
\]
Reduction gives precisely the operations on p. 8, with the division performed over the integers.
This check needs no injectivity of ghost coordinates in \(S\) and works with nilpotents and zero divisors.
The denominator equation survives truncation, so the third vector is still the inverse and the zeroth coordinate of the second vector is a unit.
The second ghost of the evaluated multiplier is \(\lambda_0^\ell\) in \(S\).

Take \(\mathcal V_a\) to be the pairs \((v,t)\) underlying \(T_a\) for \(a=0,1\).
Here \(v\) is a multiplicative nonarchimedean seminorm, trivial on \(k\) since every nonzero scalar has finite multiplicative order, and \(t\ge0\).
For each of the three vectors \(z\), `WittSizeLE` means \(v(z_0)\le e^t\) and \(v(z_1)\le e^{\ell t}\).
Thus \(\|z\|=\max(v(z_0),v(z_1)^{1/\ell})\le e^t\).
The image `valuesDegreeLE` consists of values \(g\in S\) of polynomials over \(k\) in the six coordinates with weights \(1,\ell\) for each pair and bound \(Y^2\ell^{2-1}=Y^2\ell\) on every supported monomial.
The zero polynomial has empty support and the constant one is admissible.

Fix a test value \(g\), a step \(a\) and one family for that test on all of \(T_a\).
At each pair and for each chart put \(M=\max(\{1\}\cup\{\|f_i\|\}_i)\).
In `ClearsPoles` the arbitrary nonnegative parameter \(\alpha\) multiplies only zero weights.
The other parameter ranges over \(r\ge\log M\), so the most restrictive inequality is exactly
\[
 v(\lambda_0^\ell g)\le \exp(Y^2\ell\log M)=M^{Y^2\ell}.
\]
This proves equivalence with (2.3), including \(M=1\) for an empty list.
Zero values of the multiplier or of \(g\) at the seminorm cause no division.
The family can depend on \(a,g\) and must work simultaneously for every pair and chart.

If the family meets (2.3) throughout \(T_a\), the field `cleared` gives \(v(g)\le\exp(-Y^2\ell t)\) on \(T_{a+1}\) and \(\pi(g)=0\) for \(a<2\).
Indeed `decayGE` uses membership in the exponential ball, which includes the kernel of \(v\) even at negative logarithmic radius.
At \(t=0\) the bound is one.
The decay for \(a=0\) and the equality for \(a=1\) give exactly the conclusions needed on pp. 8–9 with the same point and pairs for all tests.

### Evidence for the external theorems

Sutherland's MIT report of 18 December 2026, updated 20 December, identifies the same full Ser26 commit and specifies Lean v4.36.0 with Mathlib v4.36.0 at `fc4f59e5`.
It describes building `Check` on one machine and reconstructing the challenge from source and checking the exported solution on another.
The 287 warnings on lines 6–292 of the comparator log concern `Challenge.lean`.
Line 294 includes both relevant abc targets among 287 distinct statement proofs.
The two Witt declarations are intermediate theorems outside that list.
Lines 295–348 report acceptance of the solution by Lean paranoid, Lean4Lean, nanoda, con-leche, con-ron and Lean default, with exit zero at lines 371–373.
The three additional logs record exit zero for commands on the separate whole-environment export.
The full paranoid log names `leanchecker-paranoid` in the command and says “Lean default kernel” on line 3, so I rely on the report for the mode of that run.

I checked the existing [J218 results](../../computations/programs/Yin_J_G0218/readme.md#results) and the reference traversal in `trace_export.py` at SHA-256 `8c82ff9b749fe6431d8db16fce3cdcf7762e26a4bf1ad50c5521631f5f4c7768`.
The program follows type and value expressions, includes projection type names and shares the types and recursor rule bodies of each inductive block.
Its paths express syntactic reachability and its closures can include unused mathematical premises.
The 234,755 declaration records give 241,011 names when the 3,261 constructors and 2,995 recursors are counted separately.
The 238,567 names reached from the configured roots are a separate count.

I read the solution export as inert data and checked its compressed digest against J218 and its 3,905,842,393 uncompressed bytes against the MIT digest `fb00ea29eb203478d20426f1186a111804c7858e67c73b8dc361f705be690d91`.
I followed the expression identifiers for the two theorem types and selected definitions and constructor types, including `HasLargeMultipliers`, `VanishingChain`, the weight and ball tests, the signed sums and the Witt truncation and ghost formulas.
The relevant binders, operations and bounds agree with the reading above.

| Declaration in `WittVanishing` | Name ID | Type ID | Proof ID |
| --- | ---: | ---: | ---: |
| `Atlas.exists_vanishingChain` | 714334 | 20033885 | 20040405 |
| `inVanishingRange_of_pow_mul_le` | 731302 | 20826861 | 20827891 |
| `instHasSmallInterpolants` | 744506 | 21654081 | 21654422 |

For the first two rows I followed the consecutive edges of the two J218 witness paths in the exported proof expressions.
Each edge occurs as an explicit constant reference, from `Statements.abc_numberField_all_degrees_two.proof` via `Atlas.affineAbsLogHeight_lt` and from `Statements.abc_numberField_relative.proof` via `LogTangent.LargeMinimaBasis.hasBoundedHeightRelation`, respectively.
The third row supplies the instance for arbitrary \(F\) with field and number-field structures.
The proof of `Theorems.abc_numberField_relative` references it directly at expression 21654443.
The solution export contains exactly the three axiom records `propext`, `Quot.sound` and `Classical.choice`, the four primitives `Quot`, `Quot.mk`, `Quot.ind` and `Quot.lift`, and no `sorryAx`.
The separate J218 closures report the same axioms and primitives and no unsafe or non-safe flag.

This supports the two-step input subject to the reported build, the fidelity of the export and its correspondence to the release, and the external checkers and their trusted foundations.
The comparator establishes agreement at the challenge targets within that trust boundary.
J218 checks references and performs no type checking.
The mathematical identification of the intermediate interfaces with ND26 is the separate check above.
I relied on the supplied release identification for the retained files and on U for the full Mathlib revision and the reported Git blob comparisons.
I did not rebuild the project, repeat J218's closure traversal, run a kernel, certify source-to-export equality or independently verify the full proof behind `Gluing.hasVanishingChain`.
The deduction of the asymmetric estimate and the remaining chain to the original Mahler measure question require separate review.
This finding makes no adoption or completion decision.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#ser26-u001) | Edition and precise two-step question. |
| [Finding](#finding) | [Parameters](../literature/Ser26/Yin_U001.md#parameters) | Height, discriminant, range and implicit arithmetic input. |
| [Finding](#finding) | [Charts](../literature/Ser26/Yin_U001.md#charts) | Variables, coefficients, width and local choices. |
| [Finding](#finding) | [Chain](../literature/Ser26/Yin_U001.md#chain) | Quantifiers, truncation, weights, clearing and decay. |
| [Finding](#finding) | [Verification](../literature/Ser26/Yin_U001.md#verification) | External checks, correspondence and limits of reliance. |
| [Finding](#finding) | [ND26 v1](../../literature/pdf/ND26--hexagon-v1.pdf#page=8) | Printed pp. 5–10 for conventions and context, especially §2.2 through (2.3) and its explanation on p. 9. |
| [Finding](#finding) | [Main](../../literature/pdf/Ser26/src--New--WittVanishing--Main.lean) | Lines 137–198, `Atlas.exists_vanishingChain` and the final pullback. |
| [Finding](#finding) | [Range](../../literature/pdf/Ser26/src--New--WittVanishing--Range.lean) | Lines 56–119 and 278–364, `HasSmallInterpolants`, its instances and both range lemmas. |
| [Finding](#finding) | [Atlas](../../literature/pdf/Ser26/src--New--WittVanishing--Atlas--Basic.lean) | Lines 82–111, 142–147, 172–173, 209–236 and 270–308, hypothesis and conclusion fields. |
| [Finding](#finding) | [Order](../../literature/pdf/Ser26/src--New--WittVanishing--Atlas--OrderWithModulus.lean) | Lines 122–148 and 188–199, `IsNear` and `top`. |
| [Finding](#finding) | [Bounded valuations](../../literature/pdf/Ser26/src--New--WittVanishing--Atlas--BoundedValuation.lean) | Lines 37–53 and 124–160, base change, values, bounds and `decayGE`. |
| [Finding](#finding) | [Field](../../literature/pdf/Ser26/src--Lib--Field--PrimeFieldClosure.lean) | Lines 15–16, algebraic closure notation. |
| [Finding](#finding) | [Size](../../literature/pdf/Ser26/src--Lib--Elimination--Ball.lean) | Lines 36–47 and 87–136, signed products, evaluation and monotonicity. |
| [Finding](#finding) | [Places](../../literature/pdf/Ser26/src--Definitions--NumberField--Place.lean) | Lines 16–39, place indices and the distinct local norm convention. |
| [Finding](#finding) | [Absolute values](../../literature/pdf/Ser26/src--Lib--NumberField--Place--Basic.lean) | Lines 44–77, 157–168 and 316–330, local degrees and normalizations. |
| [Finding](#finding) | [Average](../../literature/pdf/Ser26/src--Lib--NumberField--Place--Average.lean) | Lines 53–70 and 97–101, finite support and weighted sum. |
| [Finding](#finding) | [Height](../../literature/pdf/Ser26/src--Lib--Height--Absolute.lean) | Lines 374–378 and 409–418, individual heights and zero. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ser26/src--Lib--NumberField--Discriminant--Basic.lean) | Lines 25–38 and 96–110, root discriminant and error term. |
| [Finding](#finding) | [Jet coordinates](../../literature/pdf/Ser26/src--Lib--WittJet--Basic.lean) | Lines 46–66 and 186–202, indices, weight and evaluation. |
| [Finding](#finding) | [Support](../../literature/pdf/Ser26/src--Lib--WittJet--Weight.lean) | Lines 83–96, monomial weight bound. |
| [Finding](#finding) | [Coordinate bounds](../../literature/pdf/Ser26/src--Lib--WittJet--Isobaric.lean) | Lines 34–48, `IsIsobaricBelow`. |
| [Finding](#finding) | [Witt size](../../literature/pdf/Ser26/src--Lib--WittJet--Ball.lean) | Lines 51–61 and 80–88, `WittSizeLE` and units. |
| [Finding](#finding) | [Balls](../../literature/pdf/Ser26/src--Lib--Valuation--Ball.lean) | Lines 22–35 and 51–55, radii and zero values. |
| [Finding](#finding) | [MIT report](../../literature/pdf/Sut26b/mit-abc-lean.html) | Procedure, trust assumptions, results and export hashes, HTML lines 55–97. |
| [Finding](#finding) | [Comparator](../../literature/pdf/Sut26b/mit-abc-comparator.log) | Challenge warnings, target list and solution checks, lines 1–297, 334–348 and 371–373. |
| [Finding](#finding) | [Full paranoid run](../../literature/pdf/Sut26b/mit-full-lean-paranoid.log) | Command, acceptance wording and exit, lines 1–3 and 26–28. |
| [Finding](#finding) | [Full Lean4Lean run](../../literature/pdf/Sut26b/mit-full-lean4lean.log) | Command, count and exit, lines 1–2, 69 and 92–94. |
| [Finding](#finding) | [Full con-ron run](../../literature/pdf/Sut26b/mit-full-con-ron.log) | Command, handling of inductives and projections, count and exit, lines 1–5 and 28–30. |
| [Finding](#finding) | [Solution export](../../literature/pdf/Sut26b/abc-solution.ndjson.zst) | Digests, selected expressions, direct reference paths, declaration counts and axiom records. |
| [Finding](#finding) | [J218 inputs](../../computations/programs/Yin_J_G0218/readme.md#inputs) | Reported configuration and compressed digest. |
| [Finding](#finding) | [J218 method](../../computations/programs/Yin_J_G0218/readme.md#method) | Reference relation and treatment of inductives. |
| [Finding](#finding) | [J218 program](../../computations/programs/Yin_J_G0218/trace_export.py) | Lines 17–256, input checks, expression references, paths and summaries. |
| [Finding](#finding) | [J218 results](../../computations/programs/Yin_J_G0218/readme.md#results) | Compared with `mathematics/computations/outputs/Yin_J_G0218/trace.json` at SHA-256 `25e958f81418590738ef194465fb63a7d36a6d3c49050600e3d35b603fc565f0`. |
