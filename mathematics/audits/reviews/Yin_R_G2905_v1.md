---
author: Yin
---

# Independent review of the two trace coordinates and their relative norm

## Finding

At 2026-12-30T15:14 UTC I found no mathematical gap in (1)–(14) of [C1001 v6](../../claims/Yin_C_G1001_v6.md#statement) or in its comparison with earlier degrees.
I checked the entire 512-line working candidate with SHA-256 `69377D2D5AEF82A820934F92A3A45BBEE60AB564661CA12B3E126E05010626A3`.
Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
The delegation supplied the fixed candidate, review questions, Task context and adoption information about earlier inputs.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories and selectors withheld.
I then compared the input decisions, earlier findings and retained source evidence at the interfaces below.
I received no prior verdict on v6, proposer dialogue or author defense.
This finding covers the intermediate Claim alone.

For each subfamily fixed before sampling, the result leaves probability at least \(1/2-o(1)\) on actual differences with small average squared readings outside all the specified tests.
The bound \(10^g\exp(o(d))\) counts inputs before common division.
After common division the proof bounds product probability and transfers it to the conditional experiment.
It leaves open the existence of an exceptional input giving a positive measure small enough to contradict minimality.

### Integral coordinates and the denominator

Two roots with the same trace solve the same quadratic, and \(1,-1\) are excluded by irreducibility and degree.
Thus the paired embeddings give \(g\) distinct traces and \(S\) is the monic minimal polynomial of the integral trace.
The relation \(\alpha^2=t\alpha-1\) and \(\alpha^{-1}\in O\) give the two summands of \(O\), with independence over \(F_0\) because the extension has degree two.
With \(\delta=\alpha-\alpha^{-1}\), pairing the dual vector with \(\delta t^j\) extracts the coefficient of degree \(g-1\) in \(T^jf_w\bmod S\).
Reversing one monomial list makes this pairing triangular with diagonal one, giving uniqueness even with nonreal trace embeddings.

Differentiating gives \(P'(\beta_i)=\beta_i^{g-1}\delta_i S'(t_i)\), and inversion changes the sign of \(\delta_i\).
The paired trace contribution has exactly the powers \(j+p+1\) and \(-j-p-1\) in the reading, and summing all embeddings gives a real number.
Interpolation modulo \(P\) extracts the coefficient of degree \(d-1\) in the power pairing, so its reversed matrix is also integral triangular with diagonal one.
The recovered numerator has factor \(\alpha^g\), and multiplication by \(\alpha^{1-d}\) changes this to \(\alpha^{1-g}\).
The unweighted change of lists is unimodular, while multiplying by \(f_w(t)\ne0\) is invertible over \(\mathbb Q\) on each list.
This gives rank \(g\) for each coordinate.
The involution of \(F/F_0\) fixes \(f_w(t)\) and cancels the unit power, giving (6) with the plus sign on \(tA_wC_w\).
A nonzero \(b\) has degree below \(d\), so its norm and the remainder \(R_w\) are nonzero.
The descending coefficient recovery at degrees \(g-1+j\) in the lift preserves the coefficient gcd in both directions.

Taking the square root of the product of the paired derivative moduli gives \(\prod_i|\delta_i S'(t_i)|=\Delta^g\).
The weighted arithmetic and geometric mean inequality therefore bounds the absolute trace-field norm of \(f_w(t)\) to the power \(1/g\) by \(\lambda q\Delta/L_N\).
In v4 (11) the shifted columns have norm at most \(2\sqrt d\), the row length is \(d+s\le2d-1\) and the exponential factor is at most \(e^{2\mu}\).
Squaring gives \(8d^2e^{4\mu}/\Delta\) as an upper bound for \(|N_{F/\mathbb Q}b(\alpha)|^{2/d}\).
The exponent is \(1/g=2/d\) by norm transitivity.
Since \(R_w(t)/c_w\) is a nonzero algebraic integer, its absolute norm is at least one.
Combining these estimates gives the first constant \(8\) in (4).

The geometric mean of \(1+N\ell_i\) is at most \(1+N\mu/g=1+2d\mu\), giving \(L_N^2\ge d^4/(5(1+2d\mu))\).
Using \(\Delta=d e^{-\eta}\) gives the constant \(40\).
Using \(q^2<256L_N^2/D^2\) and \(D^2\ge\Delta\) gives \(2048\) in the content bound.
Clearing denominators requires exactly \(q^2\mid ac_w\) for a positive multiplier \(a\).
The minimum is \(q^2/\gcd(q^2,c_w)\ge q^2/c_w\gg e^\eta/(\mu+1/d)\).
This diverges since C933 v233 (1) gives \(\eta=\log d-d^{-1}\log|\operatorname{disc}P|\gg\mu^{-1/3}\log(1/\mu)\) for these irreducible units.
Primitive normalization adds \(\log(q^2/c_w)\) to the logarithmic measure in either presentation.
The denominator estimate alone leaves the original circle integral uncontrolled.

### Small directions and norm fibers

For each positive degree \(k\) and leading coefficient \(a\), C345 v1020 (2)–(4) applies at \(T=Z_d\) with spacing one to the finite squarefree integer family.
The bound \(8\sqrt V=O(Z_d^2\sqrt{k\log d})\) allows zero constant term and every number of exterior roots.
Binary expansion of each irreducible multiplicity gives squarefree layers of degree at most \(d/2^j\) and multiplicative measure at most \(Z_d\) by nonnegativity on integer factors.
Summing the geometric series costs \(O(d/(\log d)^{3/2})\) in the logarithm.
Sign, content, degrees and leading coefficients cost \(O((\log d)^2)\), including empty layers and constants.
This counts primitive directions before any monomial removal, which preserves measure.
An output line pulls back through the lift to dimension at most one and through a coordinate to dimension at most \(g+1\).
A nonsingular coordinate minor makes projection injective also on affine translates, giving the factor \(5^{g+1}\).

The primitive generator of a rational line in the integral trace basis has integral multipliers by Bézout's identity, hence at most five residues.
The five digits and unimodular change of the unweighted lists give a bijection modulo five.
Completing the square by \(x=a+Tc/2,\ y=c/2\) is invertible and gives \(x^2-(T^2-4)y^2\).
For a unit coefficient at \(\pi\), at most \(2Q\) residue solutions have a unit coordinate and each has exactly \(Q\) lifts per step by the nonzero derivative.
For the remaining pairs at exponent \(e\ge2\), the target must vanish modulo \(\pi^2\).
After division both coordinates have one free final digit, so the maximum fiber divided by \(Q^e\) is bounded by two plus the corresponding maximum at \(e-2\).
The initial normalized bounds at exponents zero and one are one and \(2+1/Q\), which imply \(2(e+1)\).

At \(T-2,T+2\) the coefficient has valuation one because these factors are distinct.
For a unit target \(x\) is a unit, giving at most \(2Q^e\) solutions.
A target divisible by \(\pi\) forces \(x=\pi x'\) and leaves \(Q\) choices for \(y\) at exponent one.
At higher exponents division and exchange of variables replace \(u\) by \(u^{-1}\) and leave only the last digit of \(y\) free.
Induction for all units gives the same upper bound \(2Q^e\), including target zero.
The Chinese remainder product has base \(5^g\) and extra logarithm at most \(O_K(\log(2g))+g\log(4)/(K+1)\).
Taking \(g\) to infinity first proves uniformity even for repeated factors.

For (10) the output line is pulled back by evaluation in degree below \(g\) and division by \(v\) in \(F_0\) before taking an integral generator.
This avoids any invertibility requirement modulo five.
The small directions from (7) cost \(\exp(o(d))\) independently of \(\mathcal D\).
Combining the norm and linear estimates over \(2^g\) lifts gives \(5\cdot10^g\exp(o(d))\), with the fixed factor absorbed in (5).

### Heights and common division

For \(z=\alpha^{1-g}b(\alpha)\) and its image \(z'\) under inversion, the two expressions \((z-z')/\delta\) and \((\alpha z'-\alpha^{-1}z)/\delta\) give \(C^{(0)}(t)\) and \(A^{(0)}(t)\), respectively.
Expanding in powers of \(\alpha\) centers their digit differences at \(g-1\) and \(g\).
The end terms in (11) are \(b_{d-1}\) and \(b_0\), respectively.
For \(1\le j\le g\) the monic \(V_j\) have distinct degrees and the recurrence gives \(|V_j(t_i)|\le4^{j-1}\) once \(|t_i|\le3\).
Also \(L_N\le N,\ D\ge1,\ T_i\ge1\) eventually, so \(|w_i|\le16\lambda N\sqrt g\).
The interpolation coefficient \(f_w(t_i)/S'(t_i)=\delta_i\overline{w_i}\) cancels the potentially small derivative.
With \(|\delta_i|\le3\) and product coefficient norm at most \(4^{g-1}\), this gives \(\log\|H_w\|_1=O(g)\) for nonzero coordinates.
Lifting costs at most \((g-1)\log2\) more.
The circle bound and integrality give \(0\le m(G)\le\log\|G\|_1\) for both presentations.

For a fixed cutoff on degree plus measure there are finitely many primitive irreducible factors by the binomial coefficient bound, including nonmonic factors.
Their multiplicities cost \(O_K(\log(2g))\) in the logarithm of the divisor count.
The remaining multiplicity is \(O(g/K)\) by additivity, so labeling copies proves the required uniform subexponential bound.
This checks the extension of the argument in C990 v14 directly.
Fixing the opposite nonzero unweighted list fixes the possible divisor directions up to this bound.
Multiplying each allowed quotient direction back by the divisor determines at most one tested coordinate direction.
For division in \(T\) followed by lifting, undo the lift first, and for division in \(X\) undo it after multiplication.
Rational inversion of the weight then leaves an affine line with at most five input points.
This reasoning needs a height bound only on the fixed coordinate or its lift and allows arbitrary common factors and rational scalings.

For the \(g-1\) disjoint differences the maximum pair masses at absolute differences zero through four have numerators \(36,24,16,4,1\) over \(256\).
Summing over signed differences gives \(126/256=63/128\).
The specified single digit sums to one and the free digit has maximum \(6/16\), with free indices \(g-1\) for fixed \(C^{(0)}\) and \(g\) for fixed \(A^{(0)}\).
The zero opposite list costs at most \((70/256)^{g-1}\) by the collision sum.
The union over both coordinates and \(2^g\) characters therefore gives the base \(63/64\).
Cauchy–Schwarz on the original tests gives the smaller base \(70\sqrt{10}/256\), since \(49000<252^2\).

### Conditional law and range of the conclusion

The return depends only on \(W\), so conditioning its product law costs \(\mathcal R\le d\log(4N)+(N-1)\mu=o(N)\).
For \(H=d\) the shared blocks are exactly \(X_{<k-1},X_k\) at fixed \(k\).
Expanding the two adjacent blocks in reverse order bounds the conditional cost of \(X_{k-1}\) by \(c_{k-1}+c_k\) in v5 notation.
The two draws are independent given the shared data, including at the empty suffix.
Doubling this cost and then averaging counts each \(c_l\) at most four times over \(d-1\) choices.
The reversed difference of the reference blocks has law \(\rho^{\otimes d}\), giving (12) by contraction and binary comparison.
This estimate averages over \(k\), allowing the forced zero difference at \(k=d-1\).
An empty event is harmless since the reference law has full support.

The exponential product bound gives \(\sigma(\mathcal E)=o(1)\).
The same difference is used throughout the character average, and v5 (3) bounds its mean squared reading averaged over characters by \((128/\pi)\tau_d\).
Here \(0<\tau_d\le1/(2d)+\mu\), so the doubled threshold gives probability at least one half by Markov's inequality.
Every event of fixed positive actual probability has reference mass at least \(\exp(-o(d))\).
The bounded centered log mass has log moment generating function \(O(s^2)\), so for fixed positive \(\varepsilon\) atoms heavier than \(\exp(-d(h(\rho)-\varepsilon))\) have exponentially small total reference mass.
Dividing the remaining mass by this cutoff and then decreasing \(\varepsilon\) proves (13) uniformly at each fixed probability threshold.
The margin over \(\log4\) is \(\log(32/27)/8\).
Zero has exponentially small reference mass, and a single nonzero coordinate paired with zero would give a constant quotient of primitive measure zero.

Distinct lifts give distinct \(f_w\), so the squared difference direction is defined for each pair.
If the conditional probability of success given \(\mathcal B_0\) is bounded below by a positive constant, the unconditional probability is at least half that constant.
Applying (10) to the event in (13) gives \(\log|\mathcal D_{\mathcal F}|\ge d(h(\rho)-\tfrac12\log5-o(1))\) because \(g=d/2\).
The required rate is strictly below \(\log2\) since \(2^{13}<3^3 5^4\), leaving room under the unordered pair count.
There is no assertion of sufficiency or simultaneous exclusion over adaptively chosen subfamilies.

At bounded degree the ceiling \(\log2\) gives finitely many competitors by the coefficient bound.
At a strict drop below this ceiling a minimizing polynomial has unit extreme coefficients after excluding removable zeros, and additivity excludes a proper factorization.
After sign normalization the strict Smyth threshold gives reciprocity on a shrinking tail, with even degree by the absence of fixed points.
If the selection in C904 v321 failed eventually, descending to the first degree attaining the minimum through half the current degree would charge logarithms spaced by at least \(\log2\).
The sum of the increases in the logarithm of the minimum is uniformly bounded because \(1/(x(\log x)^2)\) is integrable at infinity.
This contradicts shrinking.
For nonzero integer competitors \(Q\) through degree \(g\) the sufficient test is \(0<m(Q)<e^\kappa\mu\le M(g)\).
For \(g<\deg Q<d\) the test \(0<m(Q)\le\mu\) suffices because \(M(d-1)>\mu\).
Both thresholds eventually lie below \(B_d\), and degree after cancellation and trimming determines the applicable test.
The opposing bound in v5 (21) remains open.

### Evidence and limits

I matched the nine cited Claim bodies before assessment, using LF and one final newline, to the digests in their selected independent reviews.
For C1001 v4 the matching digest is in the R2887 addendum, which identifies the change in its final application.
I used the reviewed input results at the sections identified below and checked their hypotheses and substitutions without recursively reviewing their full proofs.
The cited source evidence is adequate for these uses.
I accept the circle integral and total root formula of Den09, arXiv v1, §1, pages 1–2, including leading coefficient, multiplicities and circle roots.
The questioned normalized height sentence is unused.
For the strict record reduction I accept Smy71, printed page 169, applied to an algebraic integer other than zero or one with \(e^\mu<\theta_0\), where \(\theta_0>1\) solves \(x^3-x-1=0\).
I used the local source inspections without a new review of the external originals or their proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and inputs](../../claims/Yin_C_G1001_v6.md#origin) | I checked the roles of the short inputs, the earlier minimum and the proposed coordinate tests. |
| [Finding](#finding) | [Scope of v6](../../claims/Yin_C_G1001_v6.md#statement) | I checked the sequence, normalization, law, fixed family, all allowed outputs and quantifiers of (1)–(5). |
| [Finding](#finding) | [Trace coordinates](../../claims/Yin_C_G1001_v6.md#order) | I checked the integral bases, inverse pairing, ranks, relative norm (6), nonvanishing and preservation of content. |
| [Finding](#finding) | [Finite denominator](../../claims/Yin_C_G1001_v6.md#cost) | I checked both absolute norms, the exponents and constants in (4), exact clearing and primitive scaling. |
| [Finding](#finding) | [Primitive outputs](../../claims/Yin_C_G1001_v6.md#count) | I checked the count (7) with binary layers, all leading coefficients, constants and zero roots. |
| [Finding](#finding) | [Coordinate lines](../../claims/Yin_C_G1001_v6.md#linear) | I checked the dimension bound and the alphabet count by injective projection. |
| [Finding](#finding) | [Residues of the norm](../../claims/Yin_C_G1001_v6.md#five) | I checked (8)–(9) for every target, repeated factors, ramification, zero and uniformity in the modulus polynomial. |
| [Finding](#finding) | [Norm directions](../../claims/Yin_C_G1001_v6.md#directions) | I checked division over the field, primitive generators, the uniform bound (10) and the union for the first line of (5). |
| [Finding](#finding) | [Divisor count](../../claims/Yin_C_G1001_v6.md#divisors) | I checked the signs and end indices in (11), the interpolation bound and the count up to rational scaling. |
| [Finding](#finding) | [Common division](../../claims/Yin_C_G1001_v6.md#division) | I checked both orders of lifting and division, zero lists, affine fibers and the two product probability estimates. |
| [Finding](#finding) | [Conditional differences](../../claims/Yin_C_G1001_v6.md#law) | I checked (12)–(13), the conditional sampling law, common input, entropy margin and removal of zero. |
| [Finding](#finding) | [Differences of lifts](../../claims/Yin_C_G1001_v6.md#pairs) | I checked (14), its conditional form and its compatibility with the number of unordered pairs. |
| [Finding](#finding) | [Earlier degrees](../../claims/Yin_C_G1001_v6.md#limits) | I checked both strict record tests and the restriction to the given family and specified outputs. |
| [Finding](#finding) | [C1001 v1 return](../../claims/Yin_C_G1001_v1.md#statement) | I applied (1) to the sign words at length \(N\). |
| [Finding](#finding) | [C1001 v1 endpoint count](../../claims/Yin_C_G1001_v1.md#endpoints) | I checked the affine change of digits and the collision probability estimate. |
| [Finding](#finding) | [C1001 v2 trace field](../../claims/Yin_C_G1001_v2.md#coordinates) | I checked the real space, the degree of the trace field and the distinct paired traces. |
| [Finding](#finding) | [C1001 v2 dual lattice](../../claims/Yin_C_G1001_v2.md#discriminant) | I checked (5)–(7) for the dual numerator, complex conjugation and paired derivative product. |
| [Finding](#finding) | [C1001 v4 pairing](../../claims/Yin_C_G1001_v4.md#trace) | I checked (8) with the lag in v6 and the coefficient pairing modulo the minimal polynomial. |
| [Finding](#finding) | [C1001 v4 block norm](../../claims/Yin_C_G1001_v4.md#norm) | I checked the determinant bound (11) at degree at most \(d-1\) with digits of modulus at most two. |
| [Finding](#finding) | [C1001 v5 experiment](../../claims/Yin_C_G1001_v5.md#statement) | I matched the short experiment, new indices, modulus, weighted bound, real second moment and set in (8). |
| [Finding](#finding) | [C1001 v5 weights](../../claims/Yin_C_G1001_v5.md#scales) | I checked the ordered pairs, the constant in (10) and the short length specialization of (9). |
| [Finding](#finding) | [C1001 v5 resampling](../../claims/Yin_C_G1001_v5.md#suffix) | I checked the reversal and conditional variance factor in (11)–(13) for the short block. |
| [Finding](#finding) | [C1001 v5 trace bound](../../claims/Yin_C_G1001_v5.md#cost) | I checked the two ranges of root moduli and the factor \(32\) in (15). |
| [Finding](#finding) | [C1001 v5 common lifts](../../claims/Yin_C_G1001_v5.md#selection) | I checked the role of the short quadratic form in the selection and the numerical margin for grouping. |
| [Finding](#finding) | [C1001 v5 common modulus](../../claims/Yin_C_G1001_v5.md#descent) | I checked preservation under halving, the size of the chosen group and the normalization in (3). |
| [Finding](#finding) | [C1001 v5 readings](../../claims/Yin_C_G1001_v5.md#integral) | I checked the power of the unit and the indexing in the trace formula for the matrix entries. |
| [Finding](#finding) | [C1001 v5 adjacent blocks](../../claims/Yin_C_G1001_v5.md#entropy) | I checked (18)–(19) and the entropy cost of the endpoint return. |
| [Finding](#finding) | [C1001 v5 actual inputs](../../claims/Yin_C_G1001_v5.md#inputs) | I checked (20), the product reference, averaging over a fixed family and the positive probability count. |
| [Finding](#finding) | [C1001 v5 opposing count](../../claims/Yin_C_G1001_v5.md#limits) | I checked that (21) is a proposed sufficient test on strict records. |
| [Finding](#finding) | [C933 v233 deficit](../../claims/Yin_C_G0933_v233.md#statement) | I matched (1) for small positive total measure on irreducible units without any power degree hypothesis. |
| [Finding](#finding) | [C345 v1020 count](../../claims/Yin_C_G0345_v1020.md#statement) | I checked (2)–(4) for fixed positive integral leading coefficient, squarefree polynomials and modulus one. |
| [Finding](#finding) | [C345 v1020 spacing](../../claims/Yin_C_G0345_v1020.md#coding) | I checked finiteness, coefficient spacing and the optimization giving the factor eight. |
| [Finding](#finding) | [C990 v14 divisor method](../../claims/Yin_C_G0990_v14.md#reflection) | I compared the cutoff and multiplicity argument with the height extension proved in v6. |
| [Finding](#finding) | [C933 v35 minima](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, strictness in (9) and the reduction to reciprocal units. |
| [Finding](#finding) | [C904 v321 selection](../../claims/Yin_C_G0904_v321.md#statement) | I checked (1) with half the even degree and the capped logarithmic ratio. |
| [Finding](#finding) | [C904 v321 existence](../../claims/Yin_C_G0904_v321.md#comparison) | I checked summability in the descent to earlier minima. |
| [Finding](#finding) | [Den09, arXiv v1, §1, pages 1–2](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total logarithm, normalized circle integral and monomial invariance in the retained inspection. |
| [Finding](#finding) | [Den09 normalization qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked that the disputed degree normalization is outside the input used here. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded scope and the endpoint qualification for the indirect reciprocity input. |
| [Finding](#finding) | [Smy71, printed page 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold in the strict record reduction. |
| [Finding](#finding) | [R2876](Yin_R_G2876_v1.md#finding) | I matched the reviewed endpoint probability in v1. |
| [Finding](#finding) | [R2877](Yin_R_G2877_v1.md#finding) | I matched the reviewed integral trace basis and dual coordinates in v2. |
| [Finding](#finding) | [R2887](Yin_R_G2887_v1.md#finding) | I matched the reviewed power pairing and shifted block norm in v4. |
| [Finding](#finding) | [R2896](Yin_R_G2896_v1.md#finding) | I matched the reviewed v5 family, actual second moments, entropy comparison and scope of (21). |
| [Finding](#finding) | [R2817](Yin_R_G2817_v1.md#finding) | I matched independent coverage of C933 v233 (1) for arbitrary power degrees. |
| [Finding](#finding) | [R2509](Yin_R_G2509_v1.md#finding) | I matched independent coverage of the squarefree count without an exterior root restriction. |
| [Finding](#finding) | [R2822](Yin_R_G2822_v1.md#finding) | I matched the earlier divisor argument at its original bounded coefficient scope. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I matched the reviewed reduction to strict records in C933 v35. |
| [Finding](#finding) | [R2890](Yin_R_G2890_v1.md#finding) | I matched independent coverage of the existence assertion for C904 v321 (1). |
| [Finding](#finding) | [R2887 addendum](Yin_R_G2887_v1.md#addendum-on-the-lift-condition) | I matched the v4 digest and identified the later change in the final application. |
| [Finding](#finding) | [Ordered sums](../../strategies/Yin_S_G0001.md#ordered) | I identified the cited question as motivation only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I identified the cited decision as delegation context only. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the total measure convention and unrestricted comparison class solely to delimit this intermediate finding. |
