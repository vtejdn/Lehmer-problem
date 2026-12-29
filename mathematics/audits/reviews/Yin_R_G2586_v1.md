---
author: Yin
---

# Independent review of integral maps omitting four real quadratic reciprocals

<a id="finding"></a>
## Finding on the entire claim

At 2026-12-29T05:09 UTC I found the full statement and argument of [C965 v12](../../claims/Yin_C_G0965_v12.md#statement) valid, including the finite verification in J221.
I reviewed the text before assessment with SHA-256 `1A01BEE6A4D392D99D77AF824A33E006764A2FD623C5B8E675183557A08EF9E1`.
I worked as an isolated agent for Sheng Yin with no role in developing the proof or program.
I formed and reported my initial findings from the candidate, the program and its documentation, my rerun and the necessary mathematical passages before consulting prior assessments, reviews, source inspection conclusions or the background of the question.

For all integers \(h>0,\ c\ne0\) with \(d=h^2-4c>0\) and \(\alpha=(h+\sqrt d)/2>2\), the normalized covering derivative \(R\) is strictly below \(8/5\).
Every meromorphic map on the open unit disk omitting the four specified points, with integral Taylor series at zero starting with \(z\), requires \((h,c)=(2,-3),(4,3)\) or \((2,-1)\).
There is at most one such map for each of the two resulting punctured spheres.
The quadratic forms in v2 and the necessary condition in v9 explain the question in [S52](../../strategies/Yin_S_G0052.md#families).
Only the symmetry argument from v9 enters this test.
I make no finding on existence for either surface, realization by small polynomial pencils or completion of [Lehmer's problem](../../tasks/Yin_T_G0002_v1.md#contract).

### Covering derivative and finite range

Here \(0<\beta<\alpha\), since \(h,\sqrt d>0\) and \(c\ne0\).
The punctured sphere is noncompact, and its universal cover cannot be the plane since moving one puncture to infinity leaves three finite omissions.
Thus uniformization and Picard give a disk cover as in v5.
It can be centered and rotated as required, and a lift fixing zero of any map satisfying (1) gives \(1\le R\) by Schwarz.

Substitution gives \(0,\infty,1,r^2\) for the four images under \(W\) in the indicated order, and \(W(\infty)=r\).
Thus \(W\circ\pi\) is holomorphic with base value \(-r\) and derivative of modulus \(2r\alpha R\).
Hempel's estimate gives the stated upper bound.
Since \(\alpha-\beta=\min(h,\sqrt d)\ge1\), we have \(1/r<2\alpha\).
The derivative of \((4.4+\log(2\alpha))/\alpha\) is negative for \(\alpha\ge8\), and at eight the value is less than \(7.4/8\).

In the remaining range \(h<16\) and \(|c|=\alpha\beta<64\).
Squaring \(\sqrt d<16-h\) gives \(c>8h-64\), while \(\sqrt d>4-h\) imposes \(c<2h-4\) only for \(h<4\).
I independently enumerated \(8h-63\le c\le\lfloor(h^2-1)/4\rfloor\) for \(1\le h\le15\) with this last restriction and zero removed.
The resulting set equals the program's list of 291 distinct pairs, including the square discriminants.

### Centering and the eight additional estimates

The substitution \(x=W/(W-1)\) gives \(1-2x=(s-\alpha w)/(1-\beta w)\), with \(s=\beta/\alpha\).
The lift through the triangle covering uses the inverse at \(x(0)=(1-s)/2\).
A lift exists on the whole disk by simple connectivity, and local inversion gives holomorphicity even at poles of the original map.
After centering, its germ is the composition of \(J\) in (3) with the original map.
No single-valued inverse on the whole punctured sphere is required.

In the notation of v7 the transformed covering takes the value \(-1\) at zero and its derivative there has modulus \(2L\), giving \(g'(0)=1/(2L)\).
With \(dt/du=(1-t^2)/2\), the equation for \(Y\) becomes (2) with the even initial conditions.
The Wronskian multiplied by \(1-t^2\) is constant and equals one at zero.
Thus \(G\) and \(z/(Ly)\) vanish at zero and both have derivative \(1/(L(1-t^2)y^2)\).
This identifies the germs at every real \(s\) used here by local analyticity and positivity of \(y\).
The derivative \(t'(0)=s\beta-\alpha<0\) cancels the reversal in the centering map, so \(J'(0)>0\).
The centered lift of \(\pi\) gives \(J'(0)R\le1\).

The test \(J'(0)>5/8\) needs supplementation for just eight pairs.
For \(h=1,\ c=-6,-5,-4,-3\) the ratios are \(1/\sqrt d\) with \(d=25,21,17,13\), respectively.
The pair \((5,6)\) repeats \((\alpha,\beta)=(3,2)\).
All five attain \(\alpha=(1+1/r)/2\) in range A of v10.
For \((2,-2),(2,-1),(3,1)\) the ratios are \(1/\sqrt3,1/\sqrt2,\sqrt5/3\), respectively, with \(\alpha\ge1+\sqrt2\) in range B.
The strict conclusion in v10 applies to the covering itself at every endpoint.
This proves the radius bound before using any restriction on the parity of the coefficients.
For a map and its reflection \(-F(-z)\), a first difference would have modulus at least two by integrality.
The lifts divided by \(z\) are contractions with common constant \(1/R\), so v9 (11) gives the upper bound \(2(R-1/R)<2\).
Consequently every candidate is odd.

### Exhaustion by coefficients and uniqueness

The Schur parameters are real because the branches and the candidate have real germs.
For \(|a_k|<1\) the automorphism in (4) followed by division by the disk variable preserves contractivity by Schwarz.
At modulus one the iterate is constant, and inversion determines every preceding germ, including \(F\) since \(J'(0)>0\).
With a fixed prefix, a change \(m\) in degree \(n\) produces the change \(mJ'(0)\) there after composition.
Each of the \(n\) steps lowers the first differing degree by one and multiplies that difference by the positive derivative \(1/(1-a_k^2)\).
This proves (5) for formal trials and allows the entire closed interval \([-1,1]\) for the last parameter.

I checked `next_values` against (5).
It uses the actual prefix with a zero trial, discards a previous interval only if disjoint from \([-1,1]\), and stops with an error if a required divisor could vanish.
Its final interval division uses a strictly positive slope.
Ceiling at the lower end and floor at the upper end retain both possible endpoints.
Even positions are restricted to zero only after the parity argument.
The first derivative test discards a pair only when its lower endpoint exceeds one.
A discarded pair there already satisfies the strict \(5/8\) test.

The two pairs \((2,-3),(4,3)\) give the same surface with \((\alpha,\beta)=(3,1)\).
For \((2,-1)\) we have \(\alpha=1+\sqrt2,\ \beta=1/\alpha,\ r^2=1/2\).
In this case \(1-2W=(\alpha+w)/(1-\alpha w)\), and the fibers over \(0,1,\infty\) of its inverse square exhaust exactly the forbidden four points.
Expanding \(2/\alpha^2-2((1-\alpha w)/(\alpha+w))^2\) gives the displayed difference \(t(w)-s\), whose linear coefficient is positive.
Reversing the sign of (3) thus restores \(J'(0)>0\).
This second branch uses the same surviving coefficients of \(F\), with all parameters computed afresh.

For two distinct maps a first difference must occur at some \(n>20\), and termination at an earlier Schur step would force equality.
Every factor after index twenty and before \(n\) is in \((0,1]\).
The product through index twenty therefore bounds the coefficient difference by \(2P\), including when \(n=21\).
The program reconstructs the series through degree twenty with ten even zeros and uses all 21 factors, starting with \(a_0\).
In units of \(10^{-6}\) I obtained enclosures \([368222,368223]\) for the common first surface and \([369183,369184]\) for the second by reading the product endpoints before rounding to thousandths.
In particular \(2P<1\) in each case.
Integrality rules out the first difference, and the identity theorem extends equality to the disk.

### Arithmetic and reproduction

I inspected [main.py](../../computations/programs/Yin_J_G0221/main.py) and the [J221 documentation](../../computations/programs/Yin_J_G0221/readme.md#run) with respective SHA-256 values `18C27621857B4059956910E16470F0BAD8E05DFA781ACE55B518212F85966476` and `332B73898DF03349BCEFD2E351C988CBD8316052EFEC227FCCA1702E01AD522F`.
I ran `python -B mathematics/computations/programs/Yin_J_G0221/main.py` from the repository root with Python 3.14.3.
All output agrees with [the recorded results](../../computations/programs/Yin_J_G0221/readme.md#results), including both lists of odd coefficients, the eight exceptions and the three rounded radii.
The elimination counts \(238,25,8,5,5,2,3,1,1\) at orders \(1,2,3,4,5,6,10,14,18\) sum to 288.
Each remaining pair has a single prefix through degree twenty.

On the grid with denominator \(2^{320}\), the four endpoint products with signed floor and ceiling give outward bounds even across zero.
Reciprocation reverses the positive endpoints using the square of the scale, and neighboring integer square roots bracket the scaled radicals.
The beta coefficients decrease from one, so the omitted sum after 324 terms is at most \(8\cdot2^{-324}\).
Two tangent doublings give \(5/12\) and \(120/119\), and subtracting the angle with tangent \(1/239\) gives tangent one.
The resulting angle is positive and less than \(4/5\), fixing the quadrant.
The first omitted arctangent term is positive and at most \(1/(201\cdot5^{201})<2^{-320}\) for either argument.
The computed endpoints give \(4.376879230452953277\le L\le4.376879230452953278\), within the bounds of v7.

At zero the ratio \((2k+1)^2/(4(k+1)(k+2))\) is strictly below one, so interleaving the two parity sequences gives the single coefficient array used in the program.
In `shifted_solutions` the power for the derivative at index \(k>0\) is \(s^{k-1}\), followed by \(s^k\) for the value.
After index 1199 the retained power is \(s^{1199}\).
The two tail bounds are exactly the geometric tail starting at 1200 and its derivative, both nonnegative.
At \(s\), collecting coefficients in (2) gives the stated terms \(2s(k+1)^2\) and \((k+1/2)^2\) on the right.
The routine multiplies both sides by four and continues through order twenty.
In the centered quotient the constant numerator vanishes exactly and the constant denominator is \(Ly(s)(1-G(s)^2)>0\).
Both substitutions have zero constant term, so truncated Horner evaluation and sequential quotient recursion need no higher coefficients.
The same reasoning applies at every Schur step with one fewer term.
No unresolved interval comparison or division occurred.

### Sources and limits

I matched the mathematical texts before assessment of v2, v4, v5, v7, v9 and v10, each with a single final newline, to the hashes in R2575, R2577, R2578, R2580, R2582 and R2583.
I checked the selected statements and the applicable arguments and used the existing reviews at the scopes given below, including R2583 for the uniform numerical bounds in v10.
I accept the KRS11 arXiv v1 triangle covering and Hempel estimate with equality at the covering based at \(-1\) as inspected in U001.
All three orders are infinite and the transformed maps for these estimates are holomorphic.
I relied on the recorded uniformization and Picard checks in R1504, the lifting and uniqueness statements of Hat02 §1.3, Propositions 1.33–1.34, the Schwarz lemma of ABR01 page 123 and Nat26 (5.12.1) and (5.4.6) at the positive beta parameters of v4.
I did not re-audit those original proofs.

For attribution, the LS19 preprint in R1529, §2, pages 2–3, gives the disk Schur recursion with index zero and strictly interior parameters.
Real coefficients remove the conjugation in the denominator here.
I checked the attribution of the arctangent identity to Machin in [Abrarov, Siddiqui, Jagpal and Quine, ASJQ22, §1, page 2, (1)](https://cs.uwaterloo.ca/journals/JIS/VOL25/Abrarov/abrarov5.pdf#page=2).
Both calculations are justified locally.
I found no unresolved source dependency at these uses.
I did not inspect the later algorithms in that article, recheck the full polynomial classification or small-measure transfer, or test additional parameters outside the finite reduction.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0965_v12.md#origin) | Quadratic motivation and relationship to the small pencil criterion. |
| [Finding](#finding) | [Conclusion](../../claims/Yin_C_G0965_v12.md#statement) | Full parameter range, strict bound, three necessary pairs and uniqueness per surface. |
| [Finding](#finding) | [Parameter reduction](../../claims/Yin_C_G0965_v12.md#large) | Four images, Hempel estimate, cutoff and integer enumeration. |
| [Finding](#finding) | [First inverse](../../claims/Yin_C_G0965_v12.md#branches) | Coordinate change, Wronskian, centered lift, eight exceptions and parity. |
| [Finding](#finding) | [Coefficient test](../../claims/Yin_C_G0965_v12.md#schur) | Entire recursion, terminal case, positive slope, integrality and exhaustive search. |
| [Finding](#finding) | [First later difference](../../claims/Yin_C_G0965_v12.md#unique) | Second branch, all terms of the radius product and identity of the maps. |
| [Finding](#finding) | [Enclosures](../../claims/Yin_C_G0965_v12.md#intervals) | Constant, ODE coefficients, truncation errors, rounding and series operations. |
| [Finding](#finding) | [Finite question](../../computations/programs/Yin_J_G0221/readme.md#statement) | Quadratic range, odd integral prefixes and later radii. |
| [Finding](#finding) | [Reproduction](../../computations/programs/Yin_J_G0221/readme.md#run) | Python version, actual command, grid and truncation orders. |
| [Finding](#finding) | [Finite results](../../computations/programs/Yin_J_G0221/readme.md#results) | All counts, exceptions, surviving coefficients, radius bounds and limits. |
| [Finding](#finding) | [Implementation](../../computations/programs/Yin_J_G0221/main.py) | Entire program at the recorded hash, including arithmetic, both branches, all loops and rerun. |
| [Finding](#finding) | [Quadratics](../../claims/Yin_C_G0965_v2.md#statement) | Forms (3) and (4) for comparison only. |
| [Finding](#finding) | [Three omissions](../../claims/Yin_C_G0965_v4.md#three) | Hempel estimate at a negative real point and positive beta series for the constant. |
| [Finding](#finding) | [Triangle sides](../../claims/Yin_C_G0965_v4.md#four) | Vertex order, imaginary side and one omitted point estimate used in v7 and v10. |
| [Finding](#finding) | [Cover existence](../../claims/Yin_C_G0965_v5.md#statement) | Disk universal covering and the extremal derivative for four distinct omissions. |
| [Finding](#finding) | [Inverse covering](../../claims/Yin_C_G0965_v7.md#inverse) | Orientation, derivative normalization, Schwarzian equation and initial conditions. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0965_v7.md#bounds) | Bounds for the positive solution and the constant used by v10. |
| [Finding](#finding) | [Rational bounds](../../claims/Yin_C_G0965_v7.md#numbers) | Beta series and bounds for the covering constant. |
| [Finding](#finding) | [Pencil condition](../../claims/Yin_C_G0965_v9.md#statement) | Normalization and scope of the integral map condition. |
| [Finding](#finding) | [Oddness](../../claims/Yin_C_G0965_v9.md#uniqueness) | Inequality (11) and reflection below the golden ratio. |
| [Finding](#finding) | [Two ranges](../../claims/Yin_C_G0965_v10.md#statement) | All eight exceptional pairs, endpoint inclusion and application to the covering. |
| [Finding](#finding) | [Two lifts](../../claims/Yin_C_G0965_v10.md#triangle) | Coordinate and derivative conventions of the additional estimate. |
| [Finding](#finding) | [Omitted lifts](../../claims/Yin_C_G0965_v10.md#log) | Two centered derivative factors underlying the additional estimate. |
| [Finding](#finding) | [Range bounds](../../claims/Yin_C_G0965_v10.md#bounds) | Scope of both uniform strict inequalities as checked in R2583. |
| [Finding](#finding) | [Ideal triangle](../literature/KRS11/Yin_U001.md#cover) | Three omitted values, reflected covering and continuation on the side. |
| [Finding](#finding) | [Hempel estimate](../literature/KRS11/Yin_U001.md#hempel) | Negative base point, constant and equality for the covering at minus one. |
| [Finding](#finding) | [KRS11 inspection](../literature/KRS11/Yin_U001.md#inspection) | Inspected edition, accepted statements and limits. |
| [Finding](#finding) | [Machin attribution](../literature/ASJQ22/readme.md#edition) | Journal edition and the identity in (1). |
| [Finding](#finding) | [Classical inputs](Yin_R_G1504_v1.md#source-completeness-and-reliance) | Uniformization, Picard, lifting, Schwarz lemma and beta integral. |
| [Finding](#finding) | [Schur attribution](Yin_R_G1529_v1.md#evidence-sources-and-limits) | LS19 preprint section 2 on disk recursion with interior parameters. |
| [Finding](#finding) | [Review of v2](Yin_R_G2575_v1.md#finding) | Identification of the comparison text. |
| [Finding](#finding) | [Review of v4](Yin_R_G2577_v1.md#finding) | Fixed text, three omissions and beta normalization. |
| [Finding](#finding) | [Sources for v4](Yin_R_G2577_v1.md#sources-and-limits) | Hempel estimate and classical lifting, Schwarz, beta and gamma references. |
| [Finding](#finding) | [Review of v5](Yin_R_G2578_v1.md#finding) | Fixed text and existence of the normalized disk cover. |
| [Finding](#finding) | [Review of v7](Yin_R_G2580_v1.md#finding) | Fixed inverse covering, differential equation and constant estimates. |
| [Finding](#finding) | [Sources for v7](Yin_R_G2580_v1.md#sources-and-limits) | Covering normalization, lifts and Schwarz lemma at the stated uses. |
| [Finding](#finding) | [Review of v9](Yin_R_G2582_v1.md#finding) | Fixed map normalization and the oddness implication. |
| [Finding](#finding) | [Sources for v9](Yin_R_G2582_v1.md#source-scope-and-limits) | Attribution of the coefficient bound in (11). |
| [Finding](#finding) | [Review of v10](Yin_R_G2583_v1.md#finding) | Both parameter ranges, the extra lifts and strict numerical bounds. |
