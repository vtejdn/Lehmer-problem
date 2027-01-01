---
author: Yin
---

# Independent review of the cubic obstruction at two

## Finding

At 2027-01-01T15:53 UTC I found no mathematical gap in the proof of [C1033 v1](../../claims/Yin_C_G1033_v1.md#statement) under its stated hypotheses.
The obstruction is necessary for irreducibility, and both polynomial exclusions hold for arbitrary degrees of $U,W,B$.
The proof gives neither a construction when the obstruction allows one nor a conclusion on the unrestricted Mahler measure problem.

I conducted this initial independent review as a separate agent for Sheng Yin with no role in developing the proof.
I checked the entire working file dated 1 January 2027 with SHA-256 `256E161923230B43DB2C79FD01925B58C3A456B044A509A44D8A27B20EF16DFD`.
I first formed findings from the candidate, the mathematical portions of its cited inputs and the relevant source statements, with assessment histories and previous review conclusions withheld.
I then checked the applicable fixed decisions, findings and source evidence, including the detailed norm calculation placed after the assessment history in C231 v1.
I used no development dialogue, author defense or other version of C1033.
This review concerns the intermediate claim alone.

### Normalization and the curve

After removing powers of $X$, Jensen's formula at zero adds $\log(1/|\beta|)$ for each interior root to the logarithm of the absolute constant coefficient.
This cancels exactly the negative root logarithms, leaving $\log|b|+\sum\log^+|\beta|$ for leading coefficient $b$, with multiplicity and natural logarithms.
The removed monomial has modulus one on the circle, and each circle zero gives an integrable logarithmic singularity and zero correction.
Inversion has no fixed root because an irreducible polynomial of degree at least two cannot vanish at $\pm1$.
Each inverse pair contributes a monic quadratic with constant one to $P_j$.
Conjugation invariance and integrality give integer coefficients, and the degree assumption gives one orbit of $d$ distinct roots for every positive $j$.
Thus $m(P_j)=jm(P)$, so $A,V$ are different irreducibles and $D$ is squarefree.
Dim19 applies to these monic products, giving integral $C$ of degree less than $d$ with $C(0)=0$.
The identity $P(T)P(-T)=A(T^2)$ gives $\bar A=\bar P$ by Frobenius and injectivity of substitution.

The branch zeros of $D$ are simple, so the finite chart is smooth and $-3D$ is a nonsquare even over the geometric rational function field.
At infinity $v_\infty=\pm s$ gives two geometric points forming one degree-two closed point over $\mathbb Q$.
The derivative $2v_\infty$ is nonzero there, so $t=1/X$ is a parameter at each.
The same residue field occurs above zero since $D(0)=1$.
Changing the ordinate by $X^{-d}$ leaves the overlap quotient of the second summand with basis $X^{-1},\ldots,X^{1-d}$ and the constant summand contributes nothing.
This verifies genus $d-1$, including $d=2$, for the twisted cover.

### Divisor, marked value and cubic

The discriminant is $4U^3-108W^2=4DB^2$ and $F\iota F=81W^2+3DB^2=3U^3$.
A shared finite zero would force $W=U=0$ at the same abscissa, impossible by coprimality.
At ramification a zero would be shared, and at every other finite zero of $F$ its conjugate is a unit.
Thus all finite orders of $F$ are multiples of three, with no finite poles.
If $W=0$, coprimality forces $U=1$, contradicting the degree of $DB^2$.
Since $B(0)=1$, the maximal pole order $M$ is at least $d$ and a tie cannot cancel at either infinity because $s$ is irrational.
The norm has pole order $2M=3\deg U$ at each point, giving $3\mid M$ and even $\deg U\ge 2\lceil d/3\rceil$.

Thus $Z=\operatorname{div}(F)/3$ is defined over $\mathbb Q$, has degree zero and avoids $O$ because $F(O)=s$.
Cancelling three in the free divisor group gives $Z+\iota Z=\operatorname{div}U$.
After transport to $y^2=D$, conjugating $s$ with $y$ fixed interchanges the two functions, giving negation on the transported class.
For $Z'=Z+\operatorname{div}q$, the quotient $G/(Fq^3)$ has zero divisor and hence is a rational constant by projectivity and geometric integrality.
The disjointness assumptions make $q$ a unit at $O$, proving (3).
Conversely every nonzero $b\in E$ lifts to $a_0+a_1v$ with value $b$ at $O$, so dividing out the indicated constant and cube normalizes this value within the same class.

The point $(0,s)$ permits the Picard identification over $E$ in Mil86, Theorem 1.1.
Vanishing over $\mathbb Q$ therefore gives $Z_E=\operatorname{div}g$.
For descent the field involution fixes $X,v$, so $g\sigma(g)$ is rational over $\mathbb Q$ with divisor $2Z$ by equality after separable base change.
Dividing $F$ by this norm gives a function with divisor $Z$.
This also descends principality obtained directly over $E$.

For $Z=\operatorname{div}q$, the constant $-3F/q^3$ evaluates to $(s/q(O))^3$.
A rational number with a cube root in a quadratic field has a rational cube root, since an irreducible cubic cannot have a root of degree at most two.
Thus $h^3=-3F$ is solvable in $\mathbb Q(H)$.
The norm cubes to $27U^3$ and equals $3U$ because $\mathbb Q(X)$ has no nontrivial cube root of unity.
The sum of cubes now gives $r^3-Ur=-2W$ for $r=(h+\iota h)/3$.
Conversely a rational root gives $4DB^2=(4U-3r^2)(U-3r^2)^2\ne0$, validating the denominator in the proposed $h$.
Its trace is $3r$ and its norm is $9r^2/4+3(4U-3r^2)/4=3U$.
The cubes have sum $-54W$ and difference $2vB(9r^2-3U)/(U-3r^2)=-6vB$, giving $h^3=-3F$ and $\operatorname{div}h=Z$.
Reducibility of a cubic over a field is equivalent to having a root there, and $3[Z]=0$ leaves exactly the alternatives in (2).

### The family and its special fibre

Assume $\gcd(\bar A,\bar A'\bar C)=1$.
The quadratic equation for $\zeta$ makes $R$ finite free over $\mathbb Z_{(2)}$ and a domain in $E$.
Every maximal ideal lies over two, and the irreducible reduction gives $R/2R=\mathbb F_4$, so the Noetherian local domain satisfies Tag 00PD with uniformizer $2$.
Substitution of $y=A+2z$ into $y^2=A(A+4C)$ gives (8) on the generic fibre.
Both chart algebras are free of rank two over their bases, with the transition $z_\infty=t^dz$, giving flatness.
In the projective equations the adjacent minors force successive squares to vanish at any point with both end coordinates zero, and then $L$ must vanish as well.
On each end open the minors express all intermediate coordinates as successive powers of the adjacent ratio, leaving precisely the monic equation in the remaining ordinate.
These inverse chart descriptions verify projectivity scheme-theoretically.
The section $X=z=0$ lifts the chosen point above zero.

At a geometric zero of $\bar A$, the special equation forces $z=0$ and its abscissa derivative is nonzero since $\bar A'\bar C$ is a unit there.
The local identity $z^2=\bar A(\bar C-z)$ gives ramification index two with parameter $z$.
Elsewhere the ordinate derivative is a unit, including at the two distinct infinity values $0,1$ because $A_\infty(0)=1$ and $C_\infty(0)=0$.
On the generic finite chart the ordinate derivative is $y$, and at $y=0$ the abscissa derivative is $-D'/4\ne0$.
The generic infinity values give ordinate derivatives $\pm1$.
Adjoining an inverse to a nonvanishing partial derivative $h$ gives the extra equation $uh-1=0$ and a Jacobian minor equal up to sign to $h^2$, as required by Tags 00T6 and 00T7.
The simple poles of $\bar C/\bar A$ preclude any rational solution of $T^2+T=\bar C/\bar A$ over $\bar k(X)$, since a pole of order $r$ in $T$ gives order $2r$ on the left.
Freeness embeds both geometric chart rings into the resulting field, proving geometric integrality.

### Specialization and reduction of three-torsion

Flatness embeds each chart algebra into the ring obtained by inverting $2$, which is a domain by integrality of the generic fibre.
At a closed special point the maximal ideal is generated by $2$ and a lift of a fibre parameter, and the chain through the fibre prime has length two.
This gives regularity since dimension is bounded above by the number of generators.
At the fibre generic point the maximal ideal is $(2)$, and the other local rings belong to the smooth generic curve.
The closure of each generic prime divisor has height one because every prime below its defining prime also avoids $2$.
Tag 0AG0 therefore makes each such closure locally principal.
The integral special fibre supplies the only possible vertical prime.
On the finite chart $F$ reduces to $\widetilde F=\bar W+\bar A\bar B$ with value one at the reduced section.
It therefore has order zero at the fibre prime, giving $\operatorname{div}_{\mathcal X}F=3\mathcal Z$ at all prime divisors and hence as Cartier divisors by local factoriality.

For a signed local equation $a/b$ of $\mathcal Z$, the numerator and denominator can both be chosen free of the prime $2$.
Their reductions are nonzero elements of the local fibre domain even when both vanish at the closed point.
Changing the equation multiplies its reduction by a unit, and reducing $F=u(a/b)^3$ for a local unit $u$ gives $3Z_k=\operatorname{div}\widetilde F$ also at collisions and poles.
The involution changes the sign of $v$, so both factors of the norm reduce to the same function.
Hence $\widetilde F^2=\bar U^3$, with $\bar U(0)=1$, and $(\widetilde F/\bar U)^3=\widetilde F$.
Cancellation in the divisor group makes $Z_k$ principal.

The extending line bundle has trivial cube and therefore degree zero on both fibres.
The pointed smooth projective flat family has geometrically integral fibres, and Mil86, Theorem 8.1 and page 28 apply over $R$ and to the finite type base changes $R[1/2]$ and $R/2R$.
Functoriality gives the same section $Q$ with $3Q=e$, generic value $[Z_E]$ and special value $e$.

For agreement modulo $2^n$ with $n\ge1$, the next difference on local functions lies in $I=2^nR/2^{n+1}R$.
Since $I^2=2I=0$, the product identity makes this difference an $R$-derivation with action through the common residue point.
On a product the two restrictions determine the derivation by the product rule on simple tensors and localization.
Pullback along addition is linear and is the identity on either summand by the identity section, so the difference for $3Q$ is $3\delta$.
It vanishes and $3$ is invertible, giving equality at the next level.
Each section factors through the same affine neighbourhood of the common closed point because its inverse image contains the closed point of the local base.
The intersection of the powers of $2$ in this DVR is zero, so equality at all levels gives equality over $R$ without a completeness assumption.
Generic principality and descent prove the contrapositive of (4).

If $\bar P$ is squarefree then $\bar A'$ is invertible modulo $\bar A$, so (4) requires a common root of $\bar A,\bar C$.
The monic root product gives $\operatorname{Res}(A,V)=4^d\operatorname{Res}(A,C)$, and the second factor is nonzero in characteristic zero and even by reduction.
This gives the strict inequality in (5) with $v_2(2)=1$.

### Hand calculations and record scope

I expanded the two successive products $P_j(T)P_j(-T)$ for each example.
In degree eight the odd part divided by $T$ is $-X-X^2$ both times, with $X=T^2$.
The two even parts are $1-X^2+X^4$ and $1-2X+X^2-2X^3+X^4$.
I obtain the displayed $A$ and $C=-X(1-X)^2(X^2+X+1)(X^2-X+1)$.
Here $A(0)=1$, $A(1)=-3$ and the remainders modulo the last two quadratics in order are $3X$ and $-X$, giving $\operatorname{Res}(A,C)=9\cdot9\cdot1=81$.
Modulo two the derivative is $X^2(1+X)^2$, and the nontrivial cube roots give $\bar A(a)=a$.

In degree ten the first even and odd polynomials in (9) are $1-X^2-X^3+X^5$ and $1-X-X^2-X^3+X^4$.
The second pair is $1+X^2+X^3+X^5$ and $-(1+X+X^2+X^3+X^4)$.
I recover the displayed $A$ and $C=-X^4(1+X^2)$.
The constant term of $A$ is one and its remainder modulo $X^2+1$ is $-X$, giving $\operatorname{Res}(A,C)=1$.
The derivative modulo two is $(1+X+X^2+X^3+X^4)^2$.
At its roots $a$, the value $a+a^4$ is nonzero since $a$ has order five, and $\bar A(0)=\bar A(1)=1$.

Thus in each example both gcd tests give one and the valuation of $\operatorname{Res}(A,V)$ is exactly $2d$.
The common monic squarefree reduction implies squarefreeness of both lifts, and a common monic factor in characteristic zero would divide $C$ integrally and retain positive degree modulo two.
This verifies every polynomial hypothesis used for the exclusions independently of the record identification.
Both original polynomials take value $-1$ at one and are monic, hence each has a real root greater than one.

I checked the Mos26 coefficient rows through degree ten against C901 v377 and R562 v1494.
Reflection of the half rows gives $P(-X)$ for the degree-eight example on line 152 and the given degree-ten polynomial on line 154.
For each row I iterated (9) with multiplicity and compared the resulting coefficients $a_i$ after $j$ steps with the powered cutoff $c^{2^j}$.
The maximum of $|a_i|/\binom di$ bounds the powered multiplicative measure from below by the root product, and $\sum_i|a_i|$ bounds it from above by the circle integral.
For $c=6/5$ the signs of the differences from the cutoff are positive on line 152, negative on line 154 and positive on lines 155–160, all decided by $j\le8$.
The degree-eight row is below $13/10$ by $j=8$.
I accept the reported exhaustion below $13/10$ only through degree ten for this comparison.
A factor of positive measure has no larger measure or degree, sign substitution preserves measure and power substitution preserves measure while raising degree.
Together with the strict subplastic threshold these checks give the stated consecutive records.
I did not repeat the external enumeration.

For a hypothetical shrinking sequence of strict minima the coefficient bound $2\binom di$ at the ceiling $\log 2$ gives finiteness at each bounded degree.
Strict decrease excludes removable zero roots and proper positive-measure factors, while the two endpoint coefficients have modulus one below that ceiling.
After the sign choice Smy71 gives reciprocity below its strict multiplicative threshold, with the constant endpoint of the coefficient lemma outside the branch used.
If $L=\mathbb Q(\alpha^n)$ is proper in $K=\mathbb Q(\alpha)$, all extensions of a fixed embedding of $L$ give $\alpha$ the same modulus.
Multiplying these moduli gives the modulus of the image of the unit $\gamma=N_{K/L}\alpha$.
Counting each embedding of $\mathbb Q(\gamma)$ with multiplicity $[L:\mathbb Q(\gamma)]$ gives $m(P)=[L:\mathbb Q(\gamma)]m(\gamma)$.
This contradicts strictness even at equality because $\gamma$ has smaller degree and positive measure.
The argument applies separately to every positive exponent and uses no preservation of reciprocity by taking norms.

### Source evidence and limits

I found the cited evidence sufficient for each use in the proof.
I checked the integral in Den09 v1 and the centered formula in Hay59, including the boundary qualification in the Hay59 audit.
The root sum follows by the calculation above and uses no identification with degree-normalized height.
I checked Dim19 v1, Lemma 2.1 and its displayed argument on pages 3–4 directly.
The Newton identities give the congruence of the fourth and second power sums modulo four, and applying it to each multiset of products indexed by subsets gives all coefficients.
I used the discovery overview for edition identification alone.

I accept the cited Mil86 statements in the revision of 12 June 2021 and the three algebra inputs in The26b revision ed88ff78 after checking the indicated local pages and their hypotheses.
For Mil86 the functor in Theorem 1.1 at $\operatorname{Spec} E$ uses line bundles on $H_E$, and the section in Theorem 8.1 persists under base change.
I checked the applications here without auditing the general proofs of those theorems.
The odd-prime material in C858 v20 and R1556 supplies comparison only.
I did not inspect a Mil20 original or rely on its specialization result.
The existence of a suitable class with an integral realization and the analytic question about cuts remain outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1033_v1.md#origin) | I checked the scope of the polynomial existence question. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1033_v1.md#statement) | I checked every hypothesis, (1)–(5), the sign action, degree bounds and both exclusions. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G1033_v1.md#powers) | I checked the total measure, full orbits, squarefreeness and both congruences. |
| [Finding](#finding) | [Divisor](../../claims/Yin_C_G1033_v1.md#divisor) | I checked both charts, all orders, the tie at infinity, (6)–(7) and the marked value in both directions. |
| [Finding](#finding) | [Cubic](../../claims/Yin_C_G1033_v1.md#cubic) | I checked principality, descent, the constant cube and both root constructions. |
| [Finding](#finding) | [Model](../../claims/Yin_C_G1033_v1.md#model) | I checked the base ring, projective equations, section, smoothness and geometric integrality of (8). |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G1033_v1.md#specialization) | I checked regularity, the vertical order, restriction at intersections and principality on the special fibre. |
| [Finding](#finding) | [Torsion](../../claims/Yin_C_G1033_v1.md#torsion) | I checked the relative class, the derivation argument, descent and the strict resultant valuation. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G1033_v1.md#examples) | I recomputed both pairs in (9), all reduction tests and the characteristic-zero lifts. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1033_v1.md#limits) | I checked the source roles, finite records, conditional orbit hypotheses and remaining existence question. |
| [Finding](#finding) | [Den09 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability convention against v1, section 1, pages 1–2. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, section 1.2, pages 3–4, (1.2), with center and circle zeros treated separately. |
| [Finding](#finding) | [Dim19 edition](../literature/Dim19/readme.md#overview) | I matched the retained digest and arXiv v1 identity. |
| [Finding](#finding) | [Dim19 Lemma 2.1](../../literature/pdf/Dim19.pdf#page=3) | I checked the monic input, the congruence and the symmetric product argument on pages 3–4. |
| [Finding](#finding) | [C860 v2](../../claims/Yin_C_G0860_v2.md#exact-dependencies-and-source-scope) | I checked the same modulo-four source use with reversed products identified by reciprocity. |
| [Finding](#finding) | [C858 v8](../../claims/Yin_C_G0858_v8.md#model) | I checked the overlap and genus calculation with the constant twist on the right side. |
| [Finding](#finding) | [Mil86 Theorem 1.1](../../literature/pdf/Mil86--jacobians.pdf#page=2) | I checked the natural map and its pointed field specialization on pages 2–3. |
| [Finding](#finding) | [The26b DVR](../literature/The26b/Yin_U005.md#the26b-u005) | I checked Lemma 119.7, Tag 00PD, pages 285–286, for the principal maximal ideal in the local domain. |
| [Finding](#finding) | [C858 v3](../../claims/Yin_C_G0858_v3.md#binary-proof) | I checked the simple poles and branch calculation with the reductions of A and C. |
| [Finding](#finding) | [The26b smoothness](../../literature/pdf/The26b--algebra-20261002.pdf#page=363) | I checked Definition 137.5 and Lemma 137.6 on pages 363–364 for each localized presentation. |
| [Finding](#finding) | [The26b factoriality](../../literature/pdf/The26b--more-algebra-20261002.pdf#page=375) | I checked Lemma 123.2, Tag 0AG0, pages 375–376, for the regular surface local rings. |
| [Finding](#finding) | [Mil86 Theorem 8.1](../../literature/pdf/Mil86--jacobians.pdf#page=27) | I checked the pointed family functor and compatibility with base change on pages 27–28. |
| [Finding](#finding) | [Mil86 source audit](../literature/Mil86/Yin_U001.md#jacobian) | I checked fibre degrees, pullbacks from the base and the finite type requirement. |
| [Finding](#finding) | [C858 v20 models](../../claims/Yin_C_G0858_v20.md#input) | I compared the chart and Jacobian hypotheses at good odd primes. |
| [Finding](#finding) | [C858 v20 specialization](../../claims/Yin_C_G0858_v20.md#frobenius) | I identified the separate Mil20 comparison for prime-to-characteristic torsion. |
| [Finding](#finding) | [R1556 v1](Yin_R_G1556_v1.md#finding) | I checked the scope of the prior model and specialization review at odd primes. |
| [Finding](#finding) | [C901 v377](../../claims/Yin_C_G0901_v377.md#records) | I checked the degree-eight and degree-ten identification with its exhaustion assumption. |
| [Finding](#finding) | [Mos26](../literature/Mos26/readme.md#complete-small-cores) | I checked the full table header and the coefficient rows through degree ten dated 31 May 2026. |
| [Finding](#finding) | [R562 v1494](Yin_R_G0562_v1494.md#finding) | I checked the catalogue range, signs, cutoff comparisons and unrestricted record inference. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment over all integer competitors, strict drops and all positive exponents. |
| [Finding](#finding) | [C1028 v1](../../claims/Yin_C_G1028_v1.md#support) | I checked only the initial strict record reduction and its reciprocity and norm qualifications. |
| [Finding](#finding) | [MRW08](../literature/MRW08/Yin_U001.md#mrw08-u001) | I checked the distinction between enumeration below 1.3 and per-degree minima. |
| [Finding](#finding) | [J194](../../computations/programs/Yin_J_G0194/readme.md#records) | I checked the stated comparison method and recomputed the relevant cutoffs independently. |
| [Finding](#finding) | [C901 v163](../../claims/Yin_C_G0901_v163.md#rows) | I checked the subplastic record reduction used in the catalogue comparison. |
| [Finding](#finding) | [Smy71 statement](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold and reciprocal conclusion using the source audit of printed page 169. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection scope of printed pages 169–175. |
| [Finding](#finding) | [Smy71 endpoint](../literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) | I checked the exclusion of constant functions at the endpoints of the coefficient estimate. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17)–(19) with every embedding multiplicity and the strict decrease in degree. |
| [Finding](#finding) | [R515 v1](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the self-review scope of the norm product. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked the independent norm and strictness argument for C933 v35. |
| [Finding](#finding) | [R3288 v1](Yin_R_G3288_v1.md#finding) | I checked the strict record and reciprocity portion of the C1028 review. |
| [Finding](#finding) | [R3289 v1](Yin_R_G3289_v1.md#finding) | I checked the power-degree argument at equality in the measure comparison. |
| [Finding](#finding) | [R1076 v2](Yin_R_G1076_v2.md#mask-depth-whole) | I checked coverage of the v1 congruence in the C860 source review. |
| [Finding](#finding) | [R1521 v1](Yin_R_G1521_v1.md#finding) | I checked the genus calculation and the coincidence of the original infinity sections modulo two. |
| [Finding](#finding) | [R1074 v4](Yin_R_G1074_v4.md#synchronized-hankel-indices-whole) | I checked the characteristic-two branch and infinity calculations. |
