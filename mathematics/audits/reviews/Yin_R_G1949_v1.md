---
author: Yin
---

# Independent review of short lifts on a grid of exponents

<a id="finding"></a>
## Finding on C933 v41

At 2026-12-15T18:50 UTC I found the full [statement and argument](../../claims/Yin_C_G0933_v41.md#statement) supported at the stated scope, including the growing-period assertions and both inequalities in (7).
The finite criterion uses the actual ideal in the marked field.
The uniform limit uses the accepted three-coordinate relative height inequality.
The last assertion about boundedly many positions retains the preceding fixed cutoff \(j/n\le\rho<1\) for the identity on the original lift.
The finite counts concern values up to sign, all represented in the residue of one.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, proposer discussion or author defense.
I received the specified inputs, hashes, review questions and external acceptance boundary.
I verified the three working-file SHA-256 values before inspecting their contents.
After reading the current rules and Task context, I examined the candidate, J217 and the necessary mathematical statements, reran the program and formed my first findings before consulting prior project verdicts.
I then compared the relevant decisions, findings and bindings, checked the source uses and independently verified the finite arithmetic.
There was no local `mathematics/erratum.md`.

| Working input | SHA-256 |
| --- | --- |
| C933 v41, lines 1–252, 14,565 bytes before any decision append | `7FB2B9C2253A2B0F7C724C310C991D92987E53DFB659F22A413AC8AC720CCD6A` |
| J217 `readme.md` | `CA4B3E0D017B53C9DC9B1407A702063D02EFF974D5B5CA22BA3EB83AA52C01A7` |
| J217 `short_lifts.py` | `90871239C81F556850296E97342B225B0BCD4A71418BCE3E9F02D85AF8EE6DE5` |

### Norm, cuts and torsion

A Laurent shift multiplies the evaluation by a unit and preserves absolute norm and divisibility.
For a nonzero evaluation divisible by \(U-1\), the absolute norm of the integral quotient is at least one.
After shifting, the largest exponent is at most \(l\), so multiplication over all \(d\) embeddings gives (5) with total measure \(\mu\).
The strict inequality (2) excludes the case in which \(U-1\) is a unit and, by the congruence, the zero word.

The nearest integer is unique since \(\delta<1/(2k)\).
Only \(p_j=q\) wraps, including equality at the upper cutoff \(j/n=1-\delta/q\) when attained.
Subtracting \(n\) then preserves the residue and places the exponent in the interval centered at zero.
For an ordered product with \(\sum i_\nu=r+qm\) the correction is exactly \(X^{-nm}\), even when \(q\nmid n\).
The center becomes \(nr/q\) and the errors add to at most \(nk\delta/q\).
The constant subtraction lies in the zeroth interval and the triangle inequality over the ordered products costs at most \(1+L^k\).

At cut \(a\) the centers have indices \(a,\ldots,a+q-1\), allowing empty blocks.
The width is \(n(q-1+2k\delta)/q\), also for cuts zero and \(q\).
All changes of exponent by multiples of \(n\) preserve the congruence.
By (2) and (5) no cut can have nonzero evaluation.
The difference \(J_{a+1}(\alpha)-J_a(\alpha)=(U-1)G_a(\alpha)\) gives every equation in (6) since \(U\ne1\).
This also handles \(q=1\) and \(\delta=0\).

Both \(t\) and \(t^{-1}\) are integral over \(\mathcal O_K\) since \(U\) is a unit.
The factor \(t^{-\sum i_\nu}=t^{-r}U^{-m}\) gives exactly \(t^{-r}G_r(\alpha)\) after cyclic reduction of \(V^k-1\), including the constant term.
For each embedding \(\sigma\) of \(E\), the identity \(V^k=1\) in the cyclic group ring gives \(\left|\sum_r\sigma(c_r)\zeta^r\right|^2=1\) for every \(q\)-th root of unity \(\zeta\).
Averaging over these roots and using character orthogonality gives \(\sum_r|\sigma(c_r)|^2=1\).
A nonzero coefficient exists, and the product of its moduli over those embeddings is at least one by integrality.
All its moduli are therefore one and every other coefficient vanishes.
The remaining monomial has \(c_r^k=1\) and \(q\mid kr\), so \(c=kr/q\) lies in \([0,k)\), satisfies \(k\mid qc\) and gives \(b^k=U^c\).
The sum defining \(b\) already lies in \(\mathcal O_K\).

Since \(b^k\) is a unit, negative powers in the Bézout combination are legitimate.
For \(g=\gcd(k,nc)\), the resulting \(\beta\in K\) has \(\beta^k=\alpha^g\) and positive total log measure at most \(g\mu/k\).
The record comparison includes competitors of degree \(d\) itself, forcing \(g=k\), also consistent with \(c=0\).
Thus \(b/\alpha^{nc/k}\) is a \(k\)-th root of unity in \(K\).
The \(\gcd(n,k)\) possible values of \(c\) and at most \(k\) roots per exponent bound the union of residues over all qualifying grids.
For \(k=2\) each exponent contributes at most one class up to sign, with only \(c=0\) possible for odd \(n\).

### Uniformity and circle covers

The power basis spans an order whose discriminant is the field discriminant times the index squared.
Expanding its embedding determinant and using \(d!\le d^d\) gives the claimed \(2\log d+2(d-1)h(\alpha)\) bound on \(\delta_K\).
Voutier's Corollary 2 applies to the original nontorsion unit of degree \(d\ge2\).
With \(\gamma=\kappa/(1+\kappa)>0\) one has uniformly
\[
 H\ge\frac{2n^\gamma}{\log^3(3n)},\qquad
 \frac{d^{\kappa/2}(1+\delta_K)}{H}
 \le\frac{d^{1+\kappa/2}}{n}
 \left(\frac{1+2\log d}{\mu}+\frac{2(d-1)}d\right)
 \ll n^{-\gamma/2}(1+\log^4(3n)).
\]
This covers bounded degree and unbounded measure and gives \(\log(2n)=o(H)\).

I accept Ope26u-U001 at its recorded external scope for relative Theorem B, family 383, revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
Use \(r=2\), both fields equal to \(K\), relative degree bound one and \(u=\kappa/2\).
The relative ramification charge is zero, the exceptional polynomial is one and the constant for fixed \(\varepsilon,u\) precedes the field and the tuple.
The entries \(U,-1,1-U\) are nonzero and sum to zero.
Their finite minimum order is zero everywhere, and the archimedean maxima give height at least \(H\) even if \(\mathbb Q(U)\) is smaller.
Each prime dividing \(U-1\) contributes once to the radical, with weight \(\log N\mathfrak p/d\), whereas \(D_n/d\) includes its full multiplicity.
Thus the uniform lower limit of \(D_n/(n\mu)\) is at least \(1/(1+\varepsilon)\) for every fixed \(\varepsilon>0\).
The triangle bound gives upper limit at most one.
Sending \(\varepsilon\) to zero now gives the claimed limit.
The cost \(\log(1+L^k)/H\) tends uniformly to zero under the polynomial budget, while \((1-2k\delta)/q\) has a positive minimum over the fixed finite range.

Among the \(M^s+1\) vectors, two lie in the same one of the \(M^s\) half-open boxes.
Their indices differ by a positive \(q\le M^s\), so each multiplied center is within \(1/M\) of an integer.
The image of each arc under multiplication by \(q\) lies within \(q/M^{s+1}\) of its multiplied center in circle distance, giving total error at most \(2/M\).
This yields both radii, with \(\delta=1/(4k)\) for \(M=8k\).
In the second case \(\rho<1-2/M\le1-\delta/q\), so no position wraps.
Using the positions themselves as centers retains this cutoff when asserting \(b=f(\alpha)\).

### Exact finite checks and the scope of the supply test

For two words in one residue with degrees at most \(\rho n\), a nonzero difference of values would imply
\(D_n/(n\mu)\le\rho+\log(2n^A)/H\) by (5).
This contradicts the uniform limit for fixed \(\rho<1\).
It requires neither a grid nor equality of the two words as polynomials.

I inspected the entire J217 program and ran `python -X utf8 -B mathematics/computations/programs/Yin_J_G0217/short_lifts.py` from the repository root with Python 3.13.15 and assertions enabled.
Its power recurrence uses the monic relation, and the columns for the exact rational elimination represent multiplication by \(X^n-1\).
For \(sM^{-1}\) integral, unequal transformed vectors coinciding modulo \(s\) give the stated integral quotient upon division of their difference by \(s\).
The deterministic search reproduced both printed strings and quotients, with determinant magnitudes and scales \((147,21)\) and \((58081,241)\).
The separate monic division and sign checks passed.

I also read the two certificate rows directly, in increasing powers, and cancelled \(g-(X^n-1)Q\) from the constant term upward using \(P(0)=1\).
Both residual polynomials were zero.
Independent Horner evaluation modulo \(P\) gave the following nonzero vectors for \(g\).
\[
 \begin{aligned}
 P_8&:\quad(-130,-105,-79,69,184,277,214,167),\\
 P_{10}&:\quad(189,346,291,56,-134,-300,-441,-558,-472,-215).
 \end{aligned}
\]
The positive shifts through \(48-32=16\) and \(90-60=30\) avoid overlap with the constant digit.
All digits are ternary and the degree bounds hold.
Including one, I checked all remainders for nonvanishing and pairwise distinction up to sign, giving 17 and 31 values.
Minimality makes reduction modulo \(P\) an equality test at \(\alpha\).
All displayed representatives equal one modulo \((U-1)\mathbb Z[\alpha]\), hence also modulo \((U-1)\mathcal O_K\), so their squares qualify in v40.

I checked the reciprocal trace polynomials \(y^4-4y^2-y+1\) and \(y^5+y^4-5y^3-5y^2+4y+3\).
Neither has a linear or quadratic factor modulo two, proving irreducibility in these degrees.
On the mesh of step \(1/16\) in \([-2,2]\) they have respectively three and four sign changes across adjacent endpoints.
The original polynomials change sign in \((1.280,1.281)\) and \((1.176,1.177)\), accounting for the remaining trace roots above two.
A trace conjugate in \((-2,2)\) makes \(y^2-4\) negative under a real embedding, so the reciprocal quadratic has degree two over the trace field.
This checks minimality and identifies the respective multiplicative measures \(A,B\) with the exterior roots, using the notation of C901 v377.

The record labels use reported catalogue completeness below \(1.3\) only through degree ten.
I checked the reflected coefficient rows and repeated the integer root-squaring comparisons with \(6/5\).
For the polynomial of degree \(d\) with coefficients \(a_i\) after each step, the lower and upper bounds on its multiplicative measure are \(\max_i (|a_i|/\binom di)\) and \(\sum_i|a_i|\).
I raised the cutoff to the same power as the measure.
Line 152 gives \(P_8(-X)\) and lines 154–160 have signs \(-,+,+,+,+,+,+\) relative to the cutoff, with \(P_{10}\) first.
Removing zero roots and taking a positive-measure irreducible factor cannot increase degree or measure.
Below \(1.3<\theta_0\) the endpoint coefficients have modulus one and Smyth gives reciprocity.
Sign substitutions and removing a substitution in \(X^j\) preserve measure.
This gives the two strict records under the stated external exhaustion.

Both periods lie in their prescribed integer windows.
The quoted \(1.17^5>2\) suffices for the claimed strict excess.
More precisely, the rational intervals give \(A^2<2<A^3\) and \(B^4<2<B^5\), so the floors are two and four.
The witnesses establish (17) on these inputs only.
The single-residue construction cannot yield multiple distinct values at fixed proportional width below one in the growing-degree window.
Failure of a grid condition alone does not imply the existence of a nontrivial lift.
Negating v40 (17) requires one eligible record falling strictly short at every integer period in its window.
Such a failure alone would not establish a sequence of positive total log measures tending to zero.

### Source completeness and limits

I found the source identifications and applicability sufficient for the uses above.
Higman's [§2, p. 233](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/higman.pdf#page=3) allows finite abelian groups over the integers of a number field, and [Theorem 3, p. 237](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/higman.pdf#page=7) covers the cyclic torsion assertion.
I checked those passages and the local norm argument.
The simultaneous approximation attribution agrees with the recorded EPF26 statement, and the box proof is local.

The mathematical prefixes of C933 v4, v35 and v40 match the respective digests in R1818, R1890 and R1947.
Ope26u-U001 matches the digest recorded in R1812 and R1818.
I reused the external evidence for the triple only, without a new Lean audit, kernel replay or verification of the full external proof.
I did not reprove Voutier's bound or rerun the published catalogue exhaustion.
The earlier curve classification and the dyadic congruence comparison supply no step in the grid argument.
The full polynomial, marked field and ideal are retained, and the coefficient list is injective on the reciprocal perturbation space in C910 v16.
This finding makes no Claim or Task decision and leaves the unrestricted Lehmer problem open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v41.md#statement) | All hypotheses, (1)–(4), wrapping, representative and residue bounds across grids, including the sign cases. |
| [Finding](#finding) | [Growing periods](../../claims/Yin_C_G0933_v41.md#asymptotic) | Uniform quantifiers, finite ranges, both circle covers and the fixed cutoff on original lifts. |
| [Finding](#finding) | [Interval estimate](../../claims/Yin_C_G0933_v41.md#gap) | Laurent shift, nonzero integral quotient, all embeddings and (5). |
| [Finding](#finding) | [Grid construction](../../claims/Yin_C_G0933_v41.md#grid) | Nearest integers, integral shifts, product mass, all cuts and their differences in (6). |
| [Finding](#finding) | [Cyclic torsion](../../claims/Yin_C_G0933_v41.md#torsion) | Integral twist, reduced coefficients, character average, norm rigidity, exponents, record minimality and counting. |
| [Finding](#finding) | [Norm limit](../../claims/Yin_C_G0933_v41.md#norm) | Discriminant and height estimates, triple, radical, uniform errors, limit order and strict threshold. |
| [Finding](#finding) | [Covering argument](../../claims/Yin_C_G0933_v41.md#arcs) | Common denominator, both radii, arbitrary centers and the bounded support specialization. |
| [Finding](#finding) | [One residue](../../claims/Yin_C_G0933_v41.md#single) | Uniform uniqueness, both inequalities in (7), finite witnesses, periods, floors and limits of the method. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0933_v41.md#scope) | Higman attribution, full arithmetic observation, extra hypotheses and remaining question. |
| [Finding](#finding) | [J217 inputs](../../computations/programs/Yin_J_G0217/readme.md#statement) | The two coefficient lists, marked roots and count of values up to sign. |
| [Finding](#finding) | [J217 certificates](../../computations/programs/Yin_J_G0217/readme.md#certificate) | Both printed strings and quotients, coefficient order, divisibility, nonzero evaluations and shift ranges. |
| [Finding](#finding) | [J217 method](../../computations/programs/Yin_J_G0217/readme.md#method) | Reproduction command, determinant ordering, exact binary collisions, separate division and comparisons. |
| [Finding](#finding) | [J217 results](../../computations/programs/Yin_J_G0217/readme.md#outcome) | Reproduced lower bounds at 64 and 121 from the single residue one. |
| [Finding](#finding) | [J217 program](../../computations/programs/Yin_J_G0217/short_lifts.py) | Entire fixed file, constants, power recurrence, inversion, deterministic search, monic division, assertions and execution on both inputs. |
| [Finding](#finding) | [Height convention](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total log measure, absolute height, field extension, leading term and nontorsion positivity. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the degree of the original unit, natural logarithms and the strict positive lower bound. |
| [Finding](#finding) | [Voutier edition](../literature/Vou96/readme.md#edition) | Author version arXiv:1211.3110v1, Section 1, p. 4, through the recorded inspection. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383 revision and separation of the challenge from the solution. |
| [Finding](#finding) | [Ope26u-U001](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Relative Theorem B at the recorded edition for three coordinates only. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Relative degree one, zero ramification charge, constant polynomial one, quantifier order and unrestricted absolute degree. |
| [Finding](#finding) | [Normalization](../literature/Ope26u/Yin_U001.md#normalization) | Unit triple, embedding multiplicities, single division by degree and one charge per prime ideal. |
| [Finding](#finding) | [Acceptance boundary](../literature/Ope26u/Yin_U001.md#evidence) | Recorded immediate interfaces and outside comparison evidence, including the distinct four-term issue. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Independent evidence for the equal-field unit triple and its normalization only. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Independent source and discriminant checks at the cited revision, restricted here to the triple and the lattice argument. |
| [Finding](#finding) | [Dirichlet attribution](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | Recorded simultaneous approximation statement on slide 8 for attribution only. |
| [Finding](#finding) | [Source identities](../../literature/references.bib) | Hig40, §2 and Theorem 3 at the linked pp. 233 and 237, and identification of the cited height, approximation and catalogue sources. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Definition (9) includes all integer competitors through degree \(d\), including ties at that degree. |
| [Finding](#finding) | [Record decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the definition and its reviewed argument only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of (9) and the precise competitors in the record comparison. |
| [Finding](#finding) | [R1890 record argument](Yin_R_G1890_v1.md#records-and-the-variable-rank) | Attainment and strict decreases only. |
| [Finding](#finding) | [Earlier determinant](../../claims/Yin_C_G0933_v4.md#cost) | Discriminant of an integral lattice for comparison, without importing the earlier measure cap. |
| [Finding](#finding) | [Earlier selection](../../claims/Yin_C_G0933_v4.md#decision-common-powers-of-conjugates) | Identification of the reviewed determinant argument. |
| [Finding](#finding) | [Lift conventions](../../claims/Yin_C_G0933_v40.md#statement) | Original field, period, height and complete coefficient data. |
| [Finding](#finding) | [Ternary count](../../claims/Yin_C_G0933_v40.md#words) | Reciprocity, degree and digits, square congruence, nonzero elements and the quotient by sign. |
| [Finding](#finding) | [Supply proposal](../../claims/Yin_C_G0933_v40.md#supply) | Strict range, integer window, floor in (17), exact negation and conjectural status. |
| [Finding](#finding) | [Field estimate](../../claims/Yin_C_G0933_v40.md#cost) | Comparison of the fixed-extension determinant calculation with the single-field argument. |
| [Finding](#finding) | [Prime comparison](../../claims/Yin_C_G0933_v40.md#simple) | Motivation from the unit triple only, without invoking the simple-prime conclusion. |
| [Finding](#finding) | [Exceptional curves](../../claims/Yin_C_G0933_v40.md#curves) | Identification of the separate curve argument for scope comparison only. |
| [Finding](#finding) | [Lift decision](../../claims/Yin_C_G0933_v40.md#decision-uniform-small-lifts) | Selection of the word and supply sections and the boundary of the reviewed assertions. |
| [Finding](#finding) | [R1947](Yin_R_G1947_v1.md#finding) | Independent evidence for the word convention, scope of (17) and external normalization, without adopting a general supply bound. |
| [Finding](#finding) | [Finite polynomials](../../claims/Yin_C_G0901_v377.md#statement) | Both minimal polynomials and the two positive exterior roots. |
| [Finding](#finding) | [Record identification](../../claims/Yin_C_G0901_v377.md#records) | Reported exhaustion, subplastic reduction, reciprocal signatures, minimality and rational intervals. |
| [Finding](#finding) | [Finite record decision](../../claims/Yin_C_G0901_v377.md#decision-exact-quotients-on-two-consecutive-degree-records) | Selection of the record inputs and corresponding independent evidence. |
| [Finding](#finding) | [R562 v1494](Yin_R_G0562_v1494.md#finding) | Independent coefficient comparisons, irreducibility, signatures, intervals and scope of the catalogue exhaustion. |
| [Finding](#finding) | [J194](../../computations/programs/Yin_J_G0194/readme.md#records) | Earlier finite record calculation through R562 v1494, without rerunning J194. |
| [Finding](#finding) | [Published classification](../literature/MRW08/Yin_U001.md#mrw08-u001) | Primitivity convention and published coverage below 1.3 as needed through degree ten. |
| [Finding](#finding) | [Catalogue edition](../literature/Mos26/readme.md#complete-small-cores) | Reported completeness through the required degrees, sign choice and reflected halves. |
| [Finding](#finding) | [Catalogue rows](../../literature/pdf/Mos26/AllSmallMeasures_200.txt) | Header and all rows through degree ten, lines 152 and 154–160, with independent integer comparisons. |
| [Finding](#finding) | [Subplastic reduction](../../claims/Yin_C_G0901_v163.md#rows) | Positive irreducible factor, unit endpoints and reciprocity below the plastic number only. |
| [Finding](#finding) | [Reduction selection](../../claims/Yin_C_G0901_v163.md#decision-two-point-test-on-adjacent-record-degrees) | Selected reduction and its evidence. |
| [Finding](#finding) | [R562 v1223](Yin_R_G0562_v1223.md#finding) | Degree comparison and strict subplastic threshold only. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict subplastic reciprocity for the monic irreducible unit competitor. |
| [Finding](#finding) | [Rank comparison](../../claims/Yin_C_G0910_v16.md#statement) | Comparison with the deficient linear observation test only. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Dimension and injectivity of the full reciprocal coefficient list. |
| [Finding](#finding) | [Rank selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Identification of the reviewed comparison. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Scope of the rank comparison only. |
| [Finding](#finding) | [Dyadic lifts](../../claims/Yin_C_G0917_v218.md#statement) | Motivation from polynomial congruences only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the selected objective. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted alternatives and completion limits. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and total log measure, for scope comparison. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Identification of the common objective. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 UTC, full arithmetic observation and scope restrictions only. |
