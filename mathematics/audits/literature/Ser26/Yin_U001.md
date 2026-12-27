---
author: Yin
---

# From the formal Witt vanishing theorem to two steps with integral charts

<a id="ser26-u001"></a>
## Question and scope

The special case on [p. 8 of Nguyen-Dang, Hexagon 2612.05226v1](../../../literature/pdf/ND26--hexagon-v1.pdf#page=8) is an intermediate input to a new height estimate.
The [Waterloo outline, §7.3](../CCG26b/readme.md#edition) identifies the name of the theorem.
It does not specify the parameter bounds or prove this input.
I therefore used the [primary formal source at commit 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](readme.md#edition).
On 27 December 2026 UTC I read the relevant declarations and definitions and checked the following specialization for Sheng Yin.
The [evidence for the formal proofs](#verification) is separate from this mathematical translation.

<a id="parameters"></a>
## Ground field and numerical range

Let \(F\) be any number field of degree \(d\) and absolute discriminant \(|D_F|\).
Put
\[
       \mathcal L=1+\log d,\qquad \delta_F=d^{-1}\log|D_F|,
       \qquad h(x)=\sum_v \frac{[F_v:\mathbb Q_v]}d\log^+|x|_v .
\]
Here \(\mathbb Q_v\) denotes the completion at the place below \(v\), and \(|\cdot|_v\) extends the ordinary absolute value there.
Use natural logarithms and the same weights in all place averages.
At a prime of ramification index \(e\) over \(p\), a uniformizer has absolute value \(p^{-1/e}\).
An infinite place uses the ordinary modulus, with local degree two at a complex place.
These are the conventions of [Place.Basic, lines 45–77](../../../literature/pdf/Ser26/src--Lib--NumberField--Place--Basic.lean), [Place.Average, lines 97–101](../../../literature/pdf/Ser26/src--Lib--NumberField--Place--Average.lean) and [Height.Absolute, lines 409–412](../../../literature/pdf/Ser26/src--Lib--Height--Absolute.lean).
The formal place average uses a finite support sum.
Here a finite family of nonzero values supplies all chosen multipliers, so only finitely many places contribute.
This also excludes evaluation of the real logarithm at zero in the average.

Take an integer \(R\ge4\), \(Y=R^{32}\), \(A=32^{18}\) and
\[
                   H\ge R^A(\mathcal L^A+\delta_F).
\]
Use [Range, lines 320–327](../../../literature/pdf/Ser26/src--New--WittVanishing--Range.lean), the declaration <code>WittVanishing.inVanishingRange_of_pow_mul_le</code>.
Its inputs are \(n=2,\ s=2,\ b=32,\ y=R,\ \kappa=A,\ \Lambda=0\).
Indeed \(0<n,\ n+8\le b,\ s<b,\ 2\le y,\ b^{18}\le\kappa\).
By [Discriminant.Basic, lines 37–38 and 96–99](../../../literature/pdf/Ser26/src--Lib--NumberField--Discriminant--Basic.lean) the error called <code>degreeDiscrError</code> is \(\mathcal L^\kappa+\delta_F\).
The large-height premise of this lemma is exactly the displayed inequality.
This gives <code>InVanishingRange</code> at the full ring of integers with unit modulus, width bound 32, two rounds, depth two and size \(Y\).
The small-interpolant requirement in the range definition, lines 101–119, uses the number field instance provided at lines 71–84 of the same file.
No bound on \(d\) is imposed.

<a id="charts"></a>
## Charts and their values

Use [Atlas.Basic, lines 82–111, 172–173, 270–280 and 294–308](../../../literature/pdf/Ser26/src--New--WittVanishing--Atlas--Basic.lean).
The two original variables are \(x,u\) and one inverted polynomial is \(u\).
Take the point \((x,u,u^{-1})\) with \(x\in F,\ u\in F^\times\), so the defining relation for <code>IsPoint</code> holds.
Only the first two heights must be at most \(H\).
Take two families and put every coordinate weight and both family parameters \(\gamma\) equal to zero.
Within a family \(\mathcal F_i\) each chart has \(r_i\) coordinate functions \(f_j\), allowing an empty list, and a multiplier \(\lambda\).
The width is
\[
                  1+2+2+2+\sum_{i=1}^2\#\mathcal F_i(r_i+2).
\]
Require it to be at most 32.
All defining data can be integer polynomials in the three coordinates, of ordinary total degree at most \(Y\) and coefficient length at most \(2^Y\).
They then satisfy <code>SizeLE</code> even for coefficient parameter zero.
Indeed the [signed product definition, lines 36–47](../../../literature/pdf/Ser26/src--Lib--Elimination--Ball.lean) permits a sum of at most \(2^Y\) signed products of at most \(Y\) variables, including constant products.
The polynomial inverted is itself a single variable.

Require that for each family a chart can be chosen at each place with all \(|f_j|_v\le1\), nonzero multiplier and place average of \(\log|\lambda|_v\) at least \(H/Y^2\).
The chosen chart may vary with the place.
This is the surplus in the large-multiplier hypothesis.
For [OrderWithModulus, lines 122–133 and 188–197](../../../literature/pdf/Ser26/src--New--WittVanishing--Atlas--OrderWithModulus.lean), zero archimedean weight gives the upper bound one.
In the finite-place condition the modulus size is zero and one can choose the approximating integral element to be zero.
Conversely, distance at most one from an integer implies absolute value at most one there.

<a id="chain"></a>
## The order of the quantifiers and the exponents in the test

Apply [Main, lines 137–169](../../../literature/pdf/Ser26/src--New--WittVanishing--Main.lean), <code>WittVanishing.Atlas.exists_vanishingChain</code>.
For every cutoff there is a prime \(p\) above it and a single chain for the given atlas.
Write \(k=\overline{\mathbb F}_p\) as in [PrimeFieldClosure, lines 15–16](../../../literature/pdf/Ser26/src--Lib--Field--PrimeFieldClosure.lean).
Read [Atlas.Basic, lines 209–235](../../../literature/pdf/Ser26/src--New--WittVanishing--Atlas--Basic.lean).
There is a commutative \(k\)-algebra \(S\) with a \(k\)-algebra map \(\pi:S\to k\) and a point in the full Witt ring over \(S\).
The map from the ring of integers of \(F\) to Witt vectors over \(k\) is a unital ring map, and its base change to \(S\) fixes all integral constants in the sense of the canonical map from \(\mathbb Z\).
Thus the integral chart equations still use ordinary integer evaluation in the Witt ring.
In particular the inverted coordinate remains the inverse of \(u\) before and after projection to the first two Witt coordinates.

The statement has a sequence of sets of valuations, of which only \(T_0,T_1\) are needed.
They and the point are fixed before the choice of any test polynomial.
Each element consists of a nonarchimedean multiplicative seminorm \(v\) on \(S\) and a nonnegative real number \(t\).
It is trivial on \(k\) because each nonzero element of \(k\) has finite multiplicative order.
For every Witt vector coordinate \(a\) of the point, including the inverse, the test uses
\[
                   \|a\|_v=\max(v(a_0),v(a_1)^{1/p})\le e^t.
\]
Indeed [Atlas.BoundedValuation, lines 126–154](../../../literature/pdf/Ser26/src--New--WittVanishing--Atlas--BoundedValuation.lean) uses [WittJet.Ball, line 55](../../../literature/pdf/Ser26/src--Lib--WittJet--Ball.lean).
The [coordinate inequalities, lines 34–39](../../../literature/pdf/Ser26/src--Lib--WittJet--Isobaric.lean) bound coordinate \(j\) for \(0\le j<2\) by \(\exp(p^j t)\) by the [logarithmic ball, lines 25–35](../../../literature/pdf/Ser26/src--Lib--Valuation--Ball.lean).
This includes seminorm zero on a coordinate.

Let \(G\in S\) be a value at that point of a polynomial over \(k\) in the two coordinates of each of the three Witt vectors.
Give coordinates \(0,1\) weights \(1,p\), respectively.
A weighted degree at most \(Y^2p\) suffices for <code>valuesDegreeLE</code> at depth two and degree \(Y^2\), by [WittJet.Basic, lines 46–66](../../../literature/pdf/Ser26/src--Lib--WittJet--Basic.lean) and [Atlas.BoundedValuation, lines 39–53](../../../literature/pdf/Ser26/src--New--WittVanishing--Atlas--BoundedValuation.lean).
In [ClearsPoles, Atlas.Basic, lines 142–147](../../../literature/pdf/Ser26/src--New--WittVanishing--Atlas--Basic.lean), the auxiliary nonnegative scaling parameter multiplies only zero weights.
For each chart one needs, for every \(r\ge0\) bounding all coordinate norms by \(e^r\),
\[
                v(\lambda_0^pG)\le \exp(rY^2p).
\]
Here \(\lambda_0\) is the zeroth coordinate of the Witt multiplier.
The ghost component at \(n-1=1\) is \(\lambda_0^p+p\lambda_1=\lambda_0^p\) in \(S\).
Choosing the least such \(r\) gives the equivalent test
\[
             v(\lambda_0^pG)
                  \le \max\big(\{1\}\cup\{\|f_j\|_v:1\le j\le r_i\}\big)^{Y^2p}.
\]
It includes the case \(r_i=0\).

For each \(a=0,1\), if a single family passes this test for every chart at every element of \(T_a\), the field <code>cleared</code> gives decay \(v(G)\le\exp(-Y^2tp)\) at all elements of \(T_{a+1}\) and \(\pi(G)=0\), since \(a<2\).
The exponent is the one in <code>decayGE</code> at depth two.
Only the decay for \(a=0\) and the equality for \(a=1\) are used on p. 9 of the preprint.
Different \(G\) can use different families.
The variable \(x\) of the original number field and the Witt point have different roles.
The conclusion requires no lifting of that number field point by a prescribed reduction map.

<a id="verification"></a>
## Verification evidence and limits

I matched the selected original files to the Git blob identifiers of the specified commit.
Its [toolchain and release identifiers](readme.md#edition) give Lean v4.36.0 and Mathlib revision <code>fc4f59e577feb1a4956671bc04ac18aaaf8cd842</code>.
The [configuration](../../../literature/pdf/Ser26/comparator.json) compares module <code>Challenge</code> with <code>Check</code> for 287 named targets.
It permits <code>propext</code>, <code>Quot.sound</code> and <code>Classical.choice</code>.
The [solution entry](../../../literature/pdf/Ser26/Check.lean) imports the theorems and statement module and includes type and axiom checks.
The two declarations above are intermediate inputs, independent of how any article phrases the final abc statements.

I read the [MIT verification report and selected logs](../Sut26b/readme.md#edition).
The report describes an isolated build and a separate check of exports, reconstructing the challenge from source.
The [comparator log](../../../literature/pdf/Sut26b/mit-abc-comparator.log) has placeholder warnings for the challenge on lines 6–292.
Lines 294–297 and 334–348 report acceptance of the solution by the listed checkers, followed by exit zero on lines 372–373.
The separate [paranoid](../../../literature/pdf/Sut26b/mit-full-lean-paranoid.log), [Lean4Lean](../../../literature/pdf/Sut26b/mit-full-lean4lean.log) and [con-ron](../../../literature/pdf/Sut26b/mit-full-con-ron.log) logs for the whole environment end in exit zero at lines 27–28, 93–94 and 29–30 respectively.
I used the separate solution export to check inclusion of the specific intermediate results.

In [J218](../../../computations/programs/Yin_J_G0218/readme.md#results) I checked the uncompressed digest of that solution against the published one.
The named theorems have type and proof expressions in this export.
The target for the uniform slope-two bound reaches <code>Atlas.exists_vanishingChain</code> through <code>Atlas.affineAbsLogHeight_lt</code>.
The target for the relative abc bound reaches <code>inVanishingRange_of_pow_mul_le</code> through a height relation for a large-minima basis.
The separate traversals from both declarations used only the three permitted axioms and the four usual quotient primitives.
No <code>sorryAx</code> occurred in the solution.
J218 checks names, reference paths, declaration kinds and expression identifiers.
It does no type checking and does not establish a formal equality between an exported expression and a reading of the source.

I accept the stated two-step input for this application on the basis of the parameter and definition checks here, the pinned source and the reported external kernel checks with the matching solution data.
This relies on the reported build and the correspondence of the exported declarations with the named source at that release.
It is a mathematical transcription of the needed specialization.
I did not compile the project, repeat the kernel checks, formally translate the preprint or reprove the full construction behind the vanishing theorem.
The argument from the two-step input to the asymmetric inequality requires its own inspection.
