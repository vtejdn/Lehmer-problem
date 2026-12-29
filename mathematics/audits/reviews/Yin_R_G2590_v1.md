---
author: Yin
---

# Independent review of odd integral maps omitting the four golden ratio values

<a id="finding"></a>
## Finding on the entire claim

At 2026-12-29T05:37 UTC I found the full [statement and proof of C965 v17](../../claims/Yin_C_G0965_v17.md#statement) valid, including the finite verification in J222.
I worked as an isolated agent for Sheng Yin and took no part in developing the proof or programs.
I formed and reported my initial findings from the candidate, the necessary mathematical passages, the programs, their documentation and my rerun before consulting prior assessments, reviews or conclusions about the extent of source inspection.
I reviewed the following inputs at the indicated SHA-256 digests.

| Input | SHA-256 |
| --- | --- |
| [C965 v17 before assessment](../../claims/Yin_C_G0965_v17.md#origin) | 63F7C49A5D90251E84E7D72A7D59E2161705D08F81757DFCE4780FEF876A7103 |
| [branch.py](../../computations/programs/Yin_J_G0222/branch.py) | 324C52E8C62CAE22D36A161CEDE2D7BB9608C2E9B1E71E649BE233C4740E6ECB |
| [main.py](../../computations/programs/Yin_J_G0222/main.py) | 41C4962E47CA6FB719FE530FCC64FD7E60A22817388F92CAF725585BCEF5F638 |
| [J222 documentation](../../computations/programs/Yin_J_G0222/readme.md#statement) | 3A344AB352DC0642AF2C96A1DFD435D3D74A03AEAFB3FAF62CF2936A52F1FC0D |

The covering derivative at zero satisfies \(R<2043/1000\).
Every nonconstant odd meromorphic disk map omitting \(\pm\alpha,\pm1/\alpha\), with \(\alpha=(1+\sqrt5)/2\) and integral Taylor coefficients at zero, equals \(\pm t^b/(1+t^{2b})\) for some odd positive integer \(b\).
Conversely the reciprocal of each puncture lies in the same set inside \((-2,2)\), so the equations for attaining any puncture have only unit modulus roots in \(t^b\).
The displayed maps are odd and holomorphic in the disk and their geometric expansions at zero have integral coefficients.
The proportional case of v14 has \(h=1,c=-1\), hence precisely these four parameters with \(\alpha<2\).
That comparison motivates the question and supplies no hypothesis on a polynomial pencil.

### The covering and the six omitted values

The punctured sphere is noncompact and moving one puncture to infinity leaves three finite omissions, excluding an entire covering by Picard.
Uniformization gives a disk cover with the normalization of v5.
At \(-1/\alpha,1/\alpha,1/\beta,-1/\beta\) the values of \(W\) are \(0,\infty,1,1/5\), respectively.
At a pole the removable value is \(r\).
Thus \(x\circ F\) is holomorphic into the twice punctured plane and omits \(-1/4\).
Its base point is \((1-s)/2\).

I checked the normalization in v7 and the change of variable in v12.
The covering transformed to have base value \(-1\) has derivative of modulus \(2L\), and the Möbius factor has derivative of modulus four at \(1/2\).
This gives \(1/(2L)\) for the initial derivative in the logistic parameter of v7.
With \(u=\tanh(\xi/2)\) in terms of that parameter \(\xi\), the differential equation becomes \(((1-u^2)y')'=y/4\).
The Wronskian \(yz'-y'z=1/(1-u^2)\) gives \(G'=1/(L(1-u^2)y^2)\), as required by the inverse branch.
Here \(s,3/5\in(0,1)\), and \(y\) is positive there.
The sign in (2) compensates for \(T'(0)=-\alpha(1-s^2)<0\).
These branch identities do not require the parameter ranges of the derivative estimates in v10 or v12.

In the orientation of v4 the imaginary side is over \((0,1)\).
The symmetry sending \(1/5\) to \(-1/4\) exchanges one and infinity, so its triangle symmetry is \(w\mapsto1-\bar w\).
This gives \(1+iT_1\) and reflection in the imaginary axis gives \(-1+iT_1\).
The two vertical reflections generate translations by two in either direction.
Composing the circle reflection with the reflection in the imaginary axis in either order gives \(w/(1\pm2w)\).
All these products preserve the covering.
The two fractional images have opposite real parts of absolute value \((1+2T_1^2)/(1+4T_1^2)\) strictly between zero and one.
The other four have real parts \(\pm1,\pm3\), so all six are distinct and avoid \(iT_0\).
Substitution of \(H=i(1+G)/(1-G)\) into \((iT_0-H)/(iT_0+H)\) recovers (2).
The centering map takes the six omissions to distinct nonzero disk points.

For each step the quotient inside the logarithm has modulus less than \(1/|p|\) and is zero-free after composition on the simply connected disk.
Thus \(\Re\ell_p>-v\), which gives \(|\ell_p|<|2v+\ell_p|\), and \(\ell_p'(0)=1/p-\bar p\) gives the stated positive derivative.
Inverting the final fraction and exponentiating recovers the input point uniquely.
This proves persistence and distinctness of the remaining omissions for the chosen logarithms, including separation from the image of zero.
The real odd projection averages four holomorphic contractions by negation and simultaneous conjugation in source and target.
Its linear coefficient is unchanged, so Schwarz applied to the normalized covering gives \(R\le1/g(0)\).

### Series and area

Before projection, reversing all six steps and then applying the covering and inverse Möbius map recovers \(f(t)\).
Equality of two such values of \(f\) forces equal arguments or product one, proving univalence in the disk.
Integration of the squared derivative on each smaller disk counts area once and angular orthogonality gives the weights \(n r^{2n}\).
The image lies in the disk, so taking the increasing limit and then discarding even terms and imaginary parts gives (5).
This projection commutes with substitution of the real odd model.

The coefficient ratio in the two parity sequences is less than one.
After index 899 the stored power is \(s^{899}\), giving the geometric value tail \(s^{900}/(1-s)\) and its derivative for each argument used in the code.
The program adds symmetric balls with radii bounded outwards.
Using \(\alpha^2+\beta^2=3\) and \(\alpha\beta=1\) gives \(PDD_-=1+t^2+t^4+t^6+t^8\).
Differentiation gives \(u'=-\alpha(1-t^2)v/(PD)\) and \(v'=D'v/D+D\tau'u/4\).
Multiplying by \(1-t^{10}\) gives exactly the three polynomial multipliers in the program.
The lagged term first contributes at \(k=11\), since its multiplier vanishes at ten.
The numerator starts at exactly zero and the denominator at \(Ly(s)(1-G(s)^2)>0\).
The series logarithms start at the logarithm of one, while each scalar logarithm for a further omission is checked off the branch cut.
The 17250 terms through degree 17249 give 8625 odd coefficients.
Since \(f'(0)=1\), reversion and substitution modulo \(t^{160}\) give 80 coefficients of \(g\), enough through scalar index 77 and for every derivative block.

### Tests for successive integers

The order \(b\) is odd and positive by the hypotheses at zero.
After sign normalization, Schwarz applied \(b\) times and evenness of the quotient give a contraction in the squared variable.
When \(U_k\) changes, only the linear term \(g(0)U\) of (6) changes at degree \(k\).
Each real Schur step lowers the degree of the first difference by one and divides the leading difference by \(1-s_i^2\).
The zero trial therefore gives the intercept of an affine function with the stated positive slope.
The code tests the prior constants, preserves the closed final interval and demands positivity of every Schur divisor even when a prior constant might be on the boundary.
No such undecided division occurred.

Integrating the squared product with a polynomial on circles and passing to the boundary bounds every indicated finite compression, including nonconsecutive monomials.
Writing \(D_1=B+C\), elimination in the defect matrix for a strict contraction gives \(P-D_1(I-A^tA)^{-1}D_1^t\succeq0\).
Reversing the second block in the equivalent positive block matrix uses \(SA^tAS=AA^t\) and symmetry of \(D_1S\).
The limit after scaling exists in this block matrix without an inverse.
Testing equal and opposite vectors and bounding the quadratic form of \(CS\) gives (8) at each smaller size, since restriction cannot increase \(\|C\|\).

At size \(k+1\) the entry of \(BS\) is zero for \(i+j<k\) and otherwise uses coefficient \(i+j-k\).
Only \(i=j=k\) uses the new integer, with signed slope \(\pm d_*(0)\).
The routine for the last pivot stores the diagonal of an \(LDL^t\) factorization and the strict lower entries of its unit triangular factor.
It subtracts \(\sum_{d<j} L_{id}L_{jd}D_{dd}\), dividing only at certified positive pivots.
A negative earlier pivot precludes positivity.
The two last pivots with the new integer set to zero give (9).
Both searches take the floor of a rounded upper bound and the negative of such a floor for the opposite endpoint, so integer endpoints survive.
Reversing all signs of \(H\) interchanges the tests only when the fixed term vanishes, and the positive leading restriction is used only there with \(H_0\ne0\).

### One generator and all later differences

The leading integer is one or two by (4).
For \(b=1\) the second choice fails at index two.
The 23 length-78 prefixes for the first choice agree with the alternating series for at least 68 entries.
At a first difference \(k\ge65\), terms containing two changes start at degree \(2k>k+24\).
The first variation in (6) is the displayed derivative series times \(x^kH\).
The two lists are disjoint, and the unperturbed lower left block has squared Frobenius norm equal to the weighted sum in (10).

Reading the enclosures at the stated precision gave \(2.04203<R_0<2.04204\) and a sum between \(0.41211\) and \(0.41212\) for the first 600 terms of (5).
For \(65\le k<8600\) the largest upper endpoint for (10) occurred at 65 and was below \(0.000736\).
The last required model index is \(8599+24=8623\).
Beyond these windows every index is at least 8576, so the residual area gives the uniform bound \(15/17153<0.0009\).
The allowance \(3/100\) in (8) thus covers every possible first difference, and the block search is empty at index 24.
This proof uses only the contraction (6) and integrality with positive leading coefficient.
It therefore applies after factoring through \(x^b\) whenever the whole support lies in \(b\mathbb N_0\).
The resulting germ gives (1) on the disk by the identity theorem for meromorphic functions.

### Two generators

For \(W=R_0V\) the column at \(0,d\) contains two nonzero integers because all prior exponents are multiples of \(b\).
Its squared norm is below five, forcing both moduli to be one.
At the least exception \(l\) the nonlinear terms still cannot contribute, and the same column estimate forces \(|W_l|=1\).
The finite compressions in v11 apply with the exact norm bound \(R_0\) at arbitrary indices.
When \(W_{2d-l}=0\), the four distinct indices have only the three off-diagonal entries of modulus one after the forced zeros.
The indicated vector gives \(65/15=13/3>R_0^2\).
Otherwise \(a=2d-l\) is a positive multiple of \(b\) below \(d\), and \(c=d-a\) and \(2c=l-a\) are outside the semigroup.
This forces the six distinct indices and vanishing cross differences of v11.
For the resulting lower triangular block with adjusted diagonal \(x\), the vector in v11 gives squared ratio \((35x^2+14x+89)/35\ge438/175>5/2\).
The full block norm then exceeds \((\sqrt5+\sqrt{13})/(2\sqrt2)>2043/1000\) by restriction to the two singular directions.
Thus (11) holds without an asymptotic assumption.
Factoring through \(x^e\) preserves the contraction and yields coprime \(p,q\) with \(q\) odd and \(q>1\).

For \(p\ge14\), the coefficient of \(p\) in a nonnegative representation of \(iq\) or \(p+iq\) must be zero or one respectively for \(-13\le i\le13\), since a further \(q\) copies cost \(pq\).
For \(-p+iq\) at least \(q-1\) copies would be needed, which also forces \(i\ge p\).
Thus only the one translated factor contributes to the second column formula, giving the derivative with the multiplicity \(1+2j\) in the term of order \(j\) of \(g\).
Root averaging supplies the scalar contraction through index 13.
All 17 prefixes fail the block test by index ten.

For \(q\ge7\), degrees \(jp\) with \(0\le j<q\) have no representation involving \(q\).
Averaging and the substitution \(x\mapsto\eta x\) normalize the coefficients through this range.
The first six are forced as stated.
A first further nonzero integer before \(q\) has modulus one by the column bound, and the four indices give the same ratio \(13/3\).
For \(|j|\le3\), a representation of \(-q+jp\) or a term involving at least two explicit copies of \(q\) at \(q+jp\) would force \(j\ge q\).
For negative \(j\), a representation of \(q+jp\) would therefore require \(p=1\) and no copy of \(q\).
The resulting index \(q+j\) lies between four and \(q-1\), where the coefficient vanishes.
For nonnegative \(j\), the single explicit \(q\) gives \(g'(0)(1+x)^3\) after the diagonal signs.
The fixed cubic is retained and \(H_0\) is unrestricted, giving elimination at index three.
Finally the support test enumerates every nonnegative multiple of \(p\) up to the trial degree and tests divisibility of the remainder by \(q\).
It imposes both choices of sign at \(p\).
The nine coprime numerators for \(q=3\) and eleven for \(q=5\) all fail by index 26, within the programmed range through 39.

### Reproduction, sources and limits

I ran the [documented command](../../computations/programs/Yin_J_G0222/readme.md#run) from the repository root with Python 3.14.3, python-flint 0.9.0 and FLINT 3.6.0 at 512 bits.
All ten output lines agree with the [recorded results](../../computations/programs/Yin_J_G0222/readme.md#results), including every last index for the two small denominators.
I also read the enclosures above from the same coefficient routine and weighted sums.
I checked the documented [ball arithmetic](https://python-flint.readthedocs.io/en/latest/general.html), [upward endpoints and unique integers](https://python-flint.readthedocs.io/en/latest/arb.html), [series logarithm](https://flintlib.org/doc/acb_poly/index.html) and [series reversion](https://flintlib.org/doc/arb_poly/index.html) against the uses here.
I relied on the library for the enclosures, including the gamma evaluation, without auditing its implementation.
These checks cover only the programs and documentation identified above.

I matched the mathematical texts of v4, v5, v7, v9, v10, v11, v12 and v14 before their assessment histories, with one final newline, to the digests in R2577, R2578, R2580, R2582, R2583, R2584, R2586 and the final text in R2587 respectively.
I checked the cited passages at the scopes below.
I accept the KRS11 arXiv v1 triangle construction on page 5 for three infinite orders and the equality after Corollary 2.7 on page 6 for the holomorphic covering based at \(-1\).
For uniformization, Picard, lifting and Schwarz I used the source checks in R1504 and R2580.
The domains of the based lifts are simply connected, local inverses are holomorphic, and the centered Schwarz estimates apply on the whole disk.
The recursion agrees with LS19 §2 for strictly interior real parameters and the compression with the scalar orientation of Arl11 (1.3)–(1.4), with both steps justified directly.
I found no unresolved source dependency at these uses.
I did not re-audit the external proofs, the unrelated parameter and pencil results of earlier versions or any Task completion claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0965_v17.md#origin) | Proportional case and comparison with the threshold in v14. |
| [Finding](#finding) | [Classification](../../claims/Yin_C_G0965_v17.md#statement) | Strict covering bound, all odd positive orders, both signs, full meromorphic quantifier and converse. |
| [Finding](#finding) | [Six lifts](../../claims/Yin_C_G0965_v17.md#lifts) | Normalization, poles, reflections, omitted points, logarithms, real odd projection and Schwarz bound. |
| [Finding](#finding) | [Model series](../../claims/Yin_C_G0965_v17.md#series) | Univalence, area, tails, coupled equations, recurrence and reversion. |
| [Finding](#finding) | [Integer tests](../../claims/Yin_C_G0965_v17.md#tests) | Scalar slopes, both matrix signs, non-strict limit, restricted blocks and exhaustive pivot bounds. |
| [Finding](#finding) | [Single generator](../../claims/Yin_C_G0965_v17.md#single) | Leading choices, elimination and agreement of all remaining prefixes. |
| [Finding](#finding) | [Later departure](../../claims/Yin_C_G0965_v17.md#late) | Linearization, direct windows, area tail and elimination uniformly from 65. |
| [Finding](#finding) | [Two generators](../../claims/Yin_C_G0965_v17.md#two) | Factorization, integrality, first exceptions, four and six indices and reduction by the common divisor. |
| [Finding](#finding) | [Large numerator](../../claims/Yin_C_G0965_v17.md#numerator) | All pairs in (12) with numerator at least 14, representations, derivative and prefix tests. |
| [Finding](#finding) | [Large denominator](../../claims/Yin_C_G0965_v17.md#denominator) | Denominators at least seven, signs, first six entries, vanishing, numerator one and fixed cubic. |
| [Finding](#finding) | [Remainder](../../claims/Yin_C_G0965_v17.md#small) | Both denominators, all 20 coprime pairs, sign and support constraints and final conclusion. |
| [Finding](#finding) | [J222 question](../../computations/programs/Yin_J_G0222/readme.md#statement) | Same four punctures, model, map hypotheses and finite scope. |
| [Finding](#finding) | [Reproduction](../../computations/programs/Yin_J_G0222/readme.md#run) | Command, versions, arithmetic, truncation and rerun of the identified programs. |
| [Finding](#finding) | [Results](../../computations/programs/Yin_J_G0222/readme.md#results) | All ten output lines, interpretation of indices and limits at the inspected digest. |
| [Finding](#finding) | [Germ implementation](../../computations/programs/Yin_J_G0222/branch.py) | Full code, tails, initial values, substitutions, six branch checks and both coefficient ranges. |
| [Finding](#finding) | [Test implementation](../../computations/programs/Yin_J_G0222/main.py) | Full code, interval rounding, pivots, scalar and block searches, coverage and area estimates. |
| [Finding](#finding) | [Proportional change](../../claims/Yin_C_G0965_v14.md#statement) | Small irreducible trace and parameters in (3) for comparison only. |
| [Finding](#finding) | [Quadratic threshold](../../claims/Yin_C_G0965_v14.md#gap) | Four values and the zero-measure example below the threshold for comparison. |
| [Finding](#finding) | [Covering radius](../../claims/Yin_C_G0965_v5.md#statement) | Based disk covering and extremal derivative only. |
| [Finding](#finding) | [Triangle orientation](../../claims/Yin_C_G0965_v4.md#four) | Vertices, sides and midpoint of the inverse branch. |
| [Finding](#finding) | [Inverse branch](../../claims/Yin_C_G0965_v7.md#inverse) | Normalization, Schwarzian and differential equation along the real interval. |
| [Finding](#finding) | [Reflected lifts](../../claims/Yin_C_G0965_v10.md#triangle) | Möbius coordinates and both lifts of the fourth puncture. |
| [Finding](#finding) | [Centered formula](../../claims/Yin_C_G0965_v12.md#branches) | Change of variable, Wronskian and centered disk germ only. |
| [Finding](#finding) | [Positive tails](../../claims/Yin_C_G0965_v12.md#intervals) | Parity recurrence and value and derivative tails at 900 terms here. |
| [Finding](#finding) | [Schur iteration](../../claims/Yin_C_G0965_v12.md#schur) | Interior constants, trial slope and endpoint handling. |
| [Finding](#finding) | [Contractions](../../claims/Yin_C_G0965_v9.md#series) | Necessary finite sections by circle integration. |
| [Finding](#finding) | [Support](../../claims/Yin_C_G0965_v11.md#support) | Both finite compression arguments applied with exact bounds at arbitrary indices. |
| [Finding](#finding) | [Triangle covering](../literature/KRS11/Yin_U001.md#cover) | Three infinite orders, inverse sides and reflection construction. |
| [Finding](#finding) | [Hempel equality](../literature/KRS11/Yin_U001.md#hempel) | Derivative modulus at base value \(-1\). |
| [Finding](#finding) | [KRS11 inspection](../literature/KRS11/Yin_U001.md#inspection) | Edition, recorded statements and limits. |
| [Finding](#finding) | [Covering sources](Yin_R_G2580_v1.md#sources-and-limits) | Lifting, Schwarz lemma, covering normalization and source limits. |
| [Finding](#finding) | [Reflection review](Yin_R_G2583_v1.md#finding) | Vertex correspondence and reflected lifts only. |
| [Finding](#finding) | [Recursion review](Yin_R_G2586_v1.md#finding) | Branch, parity series, Schur parameters and source scope. |
| [Finding](#finding) | [Classical sources](Yin_R_G1504_v1.md#source-completeness-and-reliance) | Uniformization, Picard, Hat02 §1.3 and ABR01 page 123. |
| [Finding](#finding) | [Schur attribution](Yin_R_G1529_v1.md#evidence-sources-and-limits) | LS19 preprint §2, pages 2–3. |
| [Finding](#finding) | [Toeplitz attribution](Yin_R_G2582_v1.md#source-scope-and-limits) | Arl11 scalar contraction criterion, lower triangular convention. |
