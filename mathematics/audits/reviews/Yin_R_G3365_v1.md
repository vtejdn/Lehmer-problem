---
author: Yin
---

# Independent review of the cubic obstruction at two

## Finding

I found the full argument of [C1033 v1](../../claims/Yin_C_G1033_v1.md#statement) correct under its stated hypotheses.
The equivalence in (2) holds for each triple satisfying (1).
Conditions (4) and (5) are necessary at their respective scopes, and both polynomial exclusions hold without any degree cutoff on the triple.
The identification of the examples as consecutive records retains the reported catalogue exhaustion.
The proof gives neither existence of the required triples for shrinking records nor a bound on the cuts for a branch.
This intermediate review makes no adoption or Task decision.

I completed the mathematical review for Sheng Yin at 2027-01-01T16:04 UTC as a delegated agent in a fresh isolated context with no role in proof development.
I reviewed the entire working file from the arithmetic question through the final limitations at SHA-256 `256E161923230B43DB2C79FD01925B58C3A456B044A509A44D8A27B20EF16DFD`.
I formed my initial findings from the candidate and the mathematical inputs with assessment histories withheld.
I then checked the relevant fixed decisions, earlier findings and source evidence at the interfaces below.
I received no development dialogue or defense.
The examination concerns the supplied mathematics and evidence and does not attest the history of the authors' work.

### Powered roots and the divisor

The probability integral in Den09 and Hay59 (1.2) give the total natural logarithm after removing the zero roots, whose factors have modulus one on the circle.
The interior corrections cancel the negative logarithms in the constant term of the remaining polynomial.
The logarithmic singularities at circle zeros are integrable and contribute zero to the correction, and the term $\log|b|$ survives.
Inversion has no fixed root since a root equal to $1$ or $-1$ would contradict irreducibility in degree at least two.
Each inverse pair makes the leading coefficient of its two factors in $P_j$ equal to one.
The degree hypothesis gives exactly $d$ distinct conjugates of each positive power, and the symmetric coefficients are rational algebraic integers.
Thus $P_j$ is the minimal polynomial and $m(P_j)=j m(P)$.
Positivity separates the two irreducibles $A,V$, giving squarefree $D$ in characteristic zero.

I checked Dim19 v1, Lemma 2.1, including its finite proof.
The displayed Newton sums differ modulo four by $e_1^4-e_1^2+2e_2(e_2+1)$, which vanishes for integer $e_1,e_2$.
For coefficient index $k$ the integral auxiliary polynomial uses products over subsets of $k$ distinct indices, as in the source display called a symmetric power.
The same power sums on those products compare the two elementary symmetric coefficients with the same sign.
This applies to the monic powered polynomials just identified.
Consequently $C$ is integral, has degree less than $d$ and vanishes at zero.
Pairing the two signs of the variable gives $P(T)P(-T)=A(T^2)$, hence $\bar A=\bar P$.

The simple roots of $D$ give smooth finite branch points and prevent $-3D$ from being a geometric square.
The second chart has nonzero ordinate derivative at $t=0$.
The two points at infinity are geometric points with ordinates $\pm s$, forming one degree-two closed point over $\mathbb Q$.
The change of generator by $X^{-d}$ leaves the Laurent terms $X^{-1},\ldots,X^{1-d}$ in the second summand of the two-chart cohomology and none in the first, giving genus $d-1$ also for $d=2$.

The cubic discriminant is $4U^3-108W^2=4DB^2$ and $F\iota F=81W^2+3DB^2=3U^3$.
A common finite zero of the factors forces $W=U=0$, impossible by coprimality.
This excludes branch zeros, and each remaining zero of $F$ has order three times the local order of $U$.
The case $W=0$ would make $U=1$ and force $DB^2=1$ with $B(0)=1$.
At either infinity the parameter is $t$, and a tie of leading terms cannot cancel since $s$ is irrational and both leading coefficients are nonzero rationals.
Both pole orders are $M=\max\{\deg W,d+\deg B\}$, so $2M=3\deg U$.
Writing $M=3a$ gives $\deg U=2a$ with $a\ge\lceil d/3\rceil$.
The divisor divided by three therefore descends coefficientwise, has degree zero and avoids the point $O$ since $F(O)=s$.
Cancelling three in the free divisor group gives $Z+\iota Z=\operatorname{div}U$, and conjugating $s$ with $y$ fixed interchanges the functions on $y^2=D$.
This proves the stated negation action on that curve.

For $Z'=Z+\operatorname{div}q$, the quotient $G/(Fq^3)$ is a rational constant by projectivity and geometric integrality.
The value $q(O)$ is nonzero and finite, proving (3).
Every $b\in E^\times$ is the value of $a_0+a_1v$ at $O$ for rational $a_0,a_1$.
If $G(O)=scb^3$, division by $c(a_0+a_1v)^3$ therefore normalizes the value alone.

### Both directions of the equivalence

Mil86 Theorem 1.1 applied to $T=\operatorname{Spec} E$ identifies $\operatorname{Pic}^0(H_E)$ with $J_H(E)$ because $(0,s)$ is available.
A zero rational class therefore gives $\operatorname{div}g=Z_E$.
Conjugation fixing $X,v$ makes $g\sigma(g)$ rational with divisor $2Z$, as can be checked on geometric points.
Dividing $F$ by this norm gives a rational function $q$ of divisor $Z$.
This descent uses the simultaneous multiples two and three.

Now $-3F=cq^3$ with rational $c\ne0$, and $c=(s/q(O))^3$ since $s^3=-3s$.
A rational noncube would have irreducible cubic $T^3-c$, precluding a root in the quadratic field.
For the resulting rational function $h$ with $h^3=-3F$, the product $h\iota h$ has cube $27U^3$ and lies in $\mathbb Q(X)$, so it equals $3U$ since this field contains no nontrivial cube root of unity.
The trace $3r=h+\iota h$ gives $27r^3-27Ur=-54W$.

Conversely reducibility of a cubic over a field gives a root $r$ in that field.
Substituting $2W=r(U-r^2)$ gives $4DB^2=4U^3-27r^2(U-r^2)^2=(4U-3r^2)(U-3r^2)^2$.
Nonvanishing of $DB^2$ permits division even when the denominator has individual zeros.
For $h=3r/2+vB/(U-3r^2)$ the product with its conjugate is $9r^2/4+3(4U-3r^2)/4=3U$.
The sum of their cubes is $-54W$ and the difference is $2vB(9r^2-3U)/(U-3r^2)=-6vB$.
Thus $h^3=-3F$ and $\operatorname{div}h=Z$.
Since the class is killed by three, the only other possibility is exact order three.

### The model and the extended line bundle

Under $\gcd(\bar A,\bar A'\bar C)=1$, every geometric zero of $\bar A$ is simple and avoids $\bar C$.
The polynomial $T^2+T+1$ is irreducible modulo two and over $\mathbb Q$, giving a free quadratic domain over $\mathbb Z_{(2)}$ with residue field $\mathbb F_4$.
Finiteness gives Noetherianity and integrality over the base, so every maximal ideal lies over two and $2R$ is the unique one.
The26b Lemma 119.7(4) applies with nonzero generator $2$.

Expanding $(A+2z)^2=A(A+4C)$ on the generic fibre gives exactly (8).
Multiplying the first relation by $t^{2d}$ supplies the second, and each chart is free of rank two over its base chart.
In the homogeneous model consecutive minors give $T_i^2=T_{i-1}T_{i+1}$, so vanishing of the end coordinates at a point forces all coordinates including $L$ to vanish.
On the first open the relations with $i=0$ express each $T_i/T_0$ as $(T_1/T_0)^i$.
On the second the relations with $j=d-1$ give the reverse recursion.
All remaining minors vanish identically on these substitutions, leaving precisely the two quadratic coordinate rings with $z_\infty=t^dz$.
This verifies the projective presentation as a scheme, and flatness follows from the free charts over $\mathbb P^1_R$.
The section $X=z=0$ gives $(0,s)$ generically.

In characteristic two the ordinate derivative is $\bar A$, and at its zeros the ordinate vanishes and the other derivative is $\bar A'\bar C\ne0$.
The transformed ordinate derivative at infinity is one.
On a locus where a partial derivative $g$ is invertible, adjoining $u$ with $ug-1=0$ gives a Jacobian minor $g^2$ up to sign, verifying the standard smooth criterion.
The generic fibre is already smooth by the invertible change of variables.
Over $\bar k(X)$ each pole of $\bar C/\bar A$ is simple and there is at least one since $\bar A$ is monic of positive degree.
Every pole of $q^2+q$ has even order, proving irreducibility of the transformed quadratic.
Both free chart algebras embed into this field extension after extending constants, giving a geometrically integral special fibre.

Flatness embeds the chart rings into the generic rings and the generic fibre is integral.
At a closed point of the special fibre the prime chain through $(2)$ has length two and the maximal ideal is generated by $2$ and a lifted uniformizer of the smooth fibre.
The dimension is bounded above by the number of generators, giving regularity there and likewise dimension one at the generic point of the fibre.
The other local rings are regular on the smooth generic curve.
The26b Lemma 123.2 now makes the horizontal closure with multiplicities Cartier.

The sole vertical prime is the integral special fibre.
The regular finite-chart expression reduces to $\widetilde F=\bar W+\bar A\bar B$ with value one on the reduced section, so the vertical order is zero.
Equality of the horizontal orders therefore gives $\operatorname{div}_{\mathcal X}F=3\mathcal Z$ in the local factorial rings.
Writing a local equation for $\mathcal Z$ in lowest terms, both numerator and denominator avoid the prime $(2)$ and reduce to nonzero elements even when they vanish at the same closed point.
Their ratio is a function in the fibre's function field, and unit changes remain units.
Consequently restriction commutes with the displayed divisor identity and gives the fibre line bundle $\mathcal O(Z_k)$.
The conjugate reduces to the same function and $\widetilde F^2=\bar U^3$ with $\bar U(0)=1$.
Thus $(\widetilde F/\bar U)^3=\widetilde F$, and cancellation in the divisor group gives $Z_k=\operatorname{div}(\widetilde F/\bar U)$.

### Specialization and the resultant

The actual extension $\mathcal O_{\mathcal X}(\mathcal Z)$ has trivial cube, hence degree zero on both fibres.
The smooth projective flat family has geometrically integral fibres and a section after every base change.
Mil86 Theorem 8.1 and the discussion on pages 27–28 therefore identify its class modulo base pullbacks with a section $Q$ of the relative Jacobian killed by three.
The schemes for $R$, $R[1/2]=E$ and $R/2R=k$ are all of finite type over $R$.
Functoriality gives generic class $[Z_E]$ and special class zero by the computed restriction.

If $Q$ and the identity agree modulo $2^n$, their difference on local functions modulo $2^{n+1}$ is an $R$-derivation into $I=2^nR/2^{n+1}R$ since $I^2=2I=0$ for $n\ge1$.
The residue action makes the derivation for a pair the direct sum of its components.
Pullback along addition is linear on these differences and is the identity on either summand by the identity laws.
The difference for $3Q$ is therefore $3\delta=0$, forcing $\delta=0$ since three is invertible.
Induction starts with the computed special point.
Any affine neighbourhood of this point contains both sections' images since its inverse images contain the closed point of the local base.
The intersection of the powers of the uniformizer is zero, giving equality over $R$ without completeness.
This proves principality over $E$, hence reducibility by descent, establishing (4) by contraposition.

When $\bar P$ is squarefree, $\bar A'$ is invertible modulo $\bar A$, so (4) forces a common factor with $\bar C$.
The monic evaluation product gives $\operatorname{Res}(A,V)=4^d\operatorname{Res}(A,C)$ even if the degree of $C$ drops on reduction.
The last resultant is nonzero in characteristic zero and even by reduction, giving the strict inequality in (5).

### The examples and the record hypotheses

I recomputed the even and odd coefficient lists for both squarings using $P_j(T)P_j(-T)=L(T^2)^2-T^2N(T^2)^2$.
All four pairs and the displayed $A,C$ agree.
In ascending powers the two resulting $V$ vectors are $(1,-4,6,-9,9,-9,6,-4,1)$ and $(1,-1,0,-1,-3,-1,-3,-1,0,-1,1)$.
For degree eight the zeros of $\bar A'\bar C$ lie among zero and the cube roots of unity.
Here $\bar A(0)=\bar A(1)=1$ and $\bar A(a)=a$ at each nontrivial cube root $a$.
For degree ten the derivative is the square of the geometric sum of length five and $\bar C=X^4(1+X)^2$.
Again zero and one have value one, and at a nontrivial fifth root the value $1+a^2+a^3=a+a^4$ cannot vanish since $a^3\ne1$.
I also obtained gcd one separately with the derivative and with $\bar C$ by binary polynomial division in both examples.
Squarefreeness lifts for the monic $A,V$ since their reductions are squarefree of full degree.
A common monic irreducible factor would be integral and divide $C$ by monic division, retaining positive degree on reduction.
Thus the exclusions use the squarefree product argument independently of the record identification.
Both original polynomials take value $-1$ at one and grow to positive infinity, so each has positive measure.

For the record comparison I checked the native Mos26 header and the coefficient halves through degree ten against C901 v377 and R562 v1494.
The sole row through degree nine is line 152 with the sign substitution, and lines 154–160 are the seven degree-ten rows.
I reflected the coefficients and compared multiplicative measures by integer squaring.
For each squared polynomial of degree $d$ the root product and the circle integral give $\max_i |a_i|/\binom di\le M\le\sum_i|a_i|$, where $M$ denotes its multiplicative measure.
Comparing these bounds to the cutoff raised to $2^j$ after $j$ squarings gives signs $+,-,+,+,+,+,+,+$ against $6/5$ in row order and puts all eight below $13/10$.
The respective first separating depths for $6/5$ were $5,8,8,7,6,7,6,5$.
I also checked the changes of sign at the two pairs of rational endpoints in C901 v377.
For $1<M<13/10$ the content and absolute leading coefficient are one, zero roots can be removed, and the remaining constant coefficient has absolute value one.
By additivity and nonnegativity, such a polynomial has an irreducible factor of positive logarithmic measure and no greater degree or measure.
The threshold lies below the plastic number since $(13/10)^3-13/10-1<0$.
Reciprocity applies by Smy71, and changing the variable sign or substituting a positive power preserves measure.
This proves adjacency using the reported primitive coverage through degree ten, with primitivity here excluding substitutions by higher powers.
I did not reproduce the exhaustive classification.

For shrinking strict records the ceiling $m\le\log 2$ gives coefficient bounds $2\binom di$ and finiteness at each bounded degree.
Strict decrease excludes zero roots and proper factorizations by removal and additivity, and eventually both endpoint coefficients have modulus one.
After the monic sign choice the multiplicative measure is eventually strictly below the root greater than one of $X^3-X-1$.
Smy71 then gives reciprocity with constant term one, and inverse pairing gives even degree.
If $L=\mathbb Q(\alpha^n)$ were proper in $K=\mathbb Q(\alpha)$, all extensions of a fixed embedding of $L$ would have equal modulus on $\alpha$.
For $\gamma=N_{K/L}\alpha$ the sum of the positive parts of their logarithms equals the positive part of the logarithm of the corresponding modulus of $\gamma$.
Thus $m(P)=[L:\mathbb Q(\gamma)]m(\gamma)$, giving a positive competitor of smaller degree even in the equality case.
This verifies the full power hypothesis for each such record.

### Source evidence and limits

I checked Den09 v1, section 1, and the centered formula and boundary argument in the electronic Hay59, Part I, section 1.2, printed pages 3–4.
The explicit root sum is the deduction in Den09 U001.
The normalized height assertion on page 1 of Den09 would require division by degree and plays no role here.
The modulus signs in Hay59 (1.2) are visible in the rendered page.
I used Dim19 arXiv v1 only for Lemma 2.1 on pages 3–4.

I accepted the field and family interfaces of Mil86, revision of 12 June 2021, at statement and application depth.
On page 3 the sentence after Theorem 1.1 prints $\operatorname{Pic}^0(C)$ for the source over an extension $k'$.
The definition and theorem on page 2 give $\operatorname{Pic}^0(C_{k'})$ directly by evaluating at $\operatorname{Spec}k'$, exactly the group used here.
I checked the retained The26b chapters at revision `ed88ff78` compiled on 14 July 2026 for the discrete valuation, smoothness and factoriality statements.
I did not audit the general proofs of these inputs.
The odd-prime model and Mil20 comparison in C858 v20 and R1556 serve as context.
I checked that local account of Mil20 version 0.10, Proposition 6.10 and Corollary 6.11, pages 50–51, without consulting the original.
The argument with successive powers of two proves the needed injectivity directly.

I checked the coverage distinction in MRW08, author manuscript pages 2–3, and used the reported Mos26 exhaustion only at the indicated degrees.
I reused the published Smy71 inspection at its stated depth, including the constant endpoint in the coefficient lemma which lies outside the proof branch used for the strict threshold.
R515 gives self-review of norm descent and R1890 checks its application to strict records independently.
The cited earlier findings concern their own inputs.
The arithmetic obstruction here leaves open whether small strict records admit a suitable nonzero class with a compatible integral realization.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1033 v1 question](../../claims/Yin_C_G1033_v1.md#origin) | I checked the scope of the prescribed discriminant question. |
| [Finding](#finding) | [C1033 v1 statement](../../claims/Yin_C_G1033_v1.md#statement) | I checked all hypotheses, the equivalence, the marked value, both necessary tests and their quantifiers. |
| [Finding](#finding) | [Powered orbit](../../claims/Yin_C_G1033_v1.md#powers) | I checked normalization, irreducibility, squarefreeness and both congruences. |
| [Finding](#finding) | [Divisor](../../claims/Yin_C_G1033_v1.md#divisor) | I checked the charts, genus, orders, degree bounds, sign action and value normalization. |
| [Finding](#finding) | [Cubic](../../claims/Yin_C_G1033_v1.md#cubic) | I checked principal descent, the scalar cube and both trace calculations. |
| [Finding](#finding) | [Model](../../claims/Yin_C_G1033_v1.md#model) | I checked the local base, projective equations, gluing, section and both fibres. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G1033_v1.md#specialization) | I checked regularity, the Cartier closure, its vertical order and its principal restriction. |
| [Finding](#finding) | [Jacobian](../../claims/Yin_C_G1033_v1.md#torsion) | I checked the relative class, the derivation argument, descent and the strict resultant valuation. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G1033_v1.md#examples) | I recomputed both squarings and both gcd tests for each polynomial. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1033_v1.md#limits) | I checked source roles, record hypotheses, the external coverage assumption and the remaining existence question. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and natural logarithm conventions. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction with multiplicities, leading coefficient and zero roots. |
| [Finding](#finding) | [Den09 height](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked the separate qualification on degree normalization. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered identity and the treatment of circle zeros. |
| [Finding](#finding) | [Den09 v1](../../literature/pdf/Den09.pdf#page=1) | I read the definition in section 1 on pages 1–2. |
| [Finding](#finding) | [Hay59 (1.2)](../../literature/pdf/Hay59--tifr17.pdf#page=8) | I checked printed pages 3–4 including the centered formula on page 4. |
| [Finding](#finding) | [Dim19 edition](../literature/Dim19/readme.md#overview) | I matched the v1 identifier and retained digest. |
| [Finding](#finding) | [Dim19 Lemma 2.1](../../literature/pdf/Dim19.pdf#page=3) | I checked the monic hypothesis and the coefficient argument on pages 3–4. |
| [Finding](#finding) | [C860 v2](../../claims/Yin_C_G0860_v2.md#exact-dependencies-and-source-scope) | I matched the use of the congruence modulo four. |
| [Finding](#finding) | [C858 v8](../../claims/Yin_C_G0858_v8.md#model) | I checked the two charts and the genus computation after the constant twist. |
| [Finding](#finding) | [Mil86 Theorem 1.1](../../literature/pdf/Mil86--jacobians.pdf#page=2) | I checked the functor on the quadratic extension and the notation on pages 2–3. |
| [Finding](#finding) | [The26b U005](../literature/The26b/Yin_U005.md#the26b-u005) | I checked the local domain criterion and the retained edition of Tag 00PD. |
| [Finding](#finding) | [The26b Lemma 119.7](../../literature/pdf/The26b--algebra-20261002.pdf#page=285) | I checked clause (4) and separation by uniformizer powers on pages 285–286. |
| [Finding](#finding) | [C858 v3](../../claims/Yin_C_G0858_v3.md#binary-proof) | I checked the simple pole and derivative argument for the reduced equation. |
| [Finding](#finding) | [The26b smoothness](../../literature/pdf/The26b--algebra-20261002.pdf#page=363) | I checked Definition 137.5 and Lemma 137.6 on pages 363–364 for each localized chart. |
| [Finding](#finding) | [The26b factoriality](../../literature/pdf/The26b--more-algebra-20261002.pdf#page=375) | I checked Lemma 123.2 on pages 375–376 for the regular local rings. |
| [Finding](#finding) | [Mil86 Theorem 8.1](../../literature/pdf/Mil86--jacobians.pdf#page=27) | I checked the family, section, finite type condition and base change on pages 27–28. |
| [Finding](#finding) | [Mil86 U001](../literature/Mil86/Yin_U001.md#jacobian) | I checked the fibre degree condition and the quotient by pullbacks. |
| [Finding](#finding) | [C858 v20 models](../../claims/Yin_C_G0858_v20.md#input) | I checked the role of the odd-prime precedent for pointed models. |
| [Finding](#finding) | [C858 v20 comparison](../../claims/Yin_C_G0858_v20.md#frobenius) | I checked the local account of the Mil20 specialization comparison. |
| [Finding](#finding) | [R1556 v1](Yin_R_G1556_v1.md#finding) | I checked the earlier model and specialization review at its own scope. |
| [Finding](#finding) | [C901 v377](../../claims/Yin_C_G0901_v377.md#records) | I checked the two coefficient rows, signs and consecutive record comparison. |
| [Finding](#finding) | [C901 v377 pair](../../claims/Yin_C_G0901_v377.md#statement) | I matched the actual polynomials defining the record pair. |
| [Finding](#finding) | [Mos26 catalogue](../literature/Mos26/readme.md#complete-small-cores) | I checked the stated coverage and the native coefficient rows through degree ten. |
| [Finding](#finding) | [R562 v1494](Yin_R_G0562_v1494.md#finding) | I checked the finite evidence and the external status of exhaustion. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minima over all integer polynomials and the eventual full orbit conditions. |
| [Finding](#finding) | [C1028 v1](../../claims/Yin_C_G1028_v1.md#support) | I checked the exact reciprocity and norm qualifications used for those minima. |
| [Finding](#finding) | [MRW08 U001](../literature/MRW08/Yin_U001.md#mrw08-u001) | I checked the primitive convention and the scope of the published inputs. |
| [Finding](#finding) | [MRW08 manuscript](../../literature/pdf/MRW08--author.pdf#page=2) | I checked the earlier coverage report and Table 1 on pages 2–3. |
| [Finding](#finding) | [J194](../../computations/programs/Yin_J_G0194/readme.md#records) | I checked the stated method and independently compared the rows needed here. |
| [Finding](#finding) | [C901 v163](../../claims/Yin_C_G0901_v163.md#rows) | I checked the reduction of strict improvements below the plastic number. |
| [Finding](#finding) | [Smy71 statement](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold and the excluded roots on printed page 169 as recorded. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the inspection scope for pages 169–175 and the endpoint qualification. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the embedding counts and the degree and measure in (17)–(19). |
| [Finding](#finding) | [R515 v1](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the self-review scope for the norm identity. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked the independent examination of descent for strict records. |
| [Finding](#finding) | [R1076 v2](Yin_R_G1076_v2.md#mask-depth-whole) | I checked the scope of the earlier Dim19 lemma inspection. |
| [Finding](#finding) | [R1521 v1](Yin_R_G1521_v1.md#finding) | I checked the earlier chart and cohomology calculation. |
| [Finding](#finding) | [R1074 v4](Yin_R_G1074_v4.md#synchronized-hankel-indices-whole) | I checked the earlier geometric pole test in characteristic two. |
| [Finding](#finding) | [R3288 v1](Yin_R_G3288_v1.md#finding) | I checked the stated strict threshold and endpoint limitation. |
| [Finding](#finding) | [R3289 v1](Yin_R_G3289_v1.md#finding) | I checked the norm multiplicity and the equality case at a degree drop. |
