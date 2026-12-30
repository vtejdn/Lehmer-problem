---
author: Yin
---

# Independent review of signed residues and integral corrections

## Finding

At 2026-12-30T11:40 UTC I found no mathematical gap in the full [C904 v312 argument](../../claims/Yin_C_G0904_v312.md#statement), including (1)–(18), the converse for the prescribed denominator and the stated limitations.
I reviewed the working file with SHA-256 `E16F1382C7E811C9888A8CBEEC4BBC468D5C097A093B2654C66AB9E6161593BA` as a separate Codex reviewer for Sheng Yin.
I had no role in developing the proof.
I formed my initial findings from the candidate and the cited mathematical sections with assessment histories withheld.
I then compared the applicable decisions, source evidence and prior findings with the inputs actually used.
This finding covers the intermediate claim only.

### Records, fields and local norms

The coefficient bound at measure at most $\log 2$ gives finiteness at each bounded degree, so shrinking positive records have $d\to\infty$.
A strict drop excludes a removable zero and a positive measure factor of smaller degree, and the leading and constant coefficients have modulus one below $\log 2$.
Smyth's strict threshold applies eventually to the monic irreducible minimizer, giving reciprocal pairs without fixed points.
If $E=\mathbb Q(\beta^n)$ were proper in $\mathbb Q(\beta)$, the extensions of any one embedding of $E$ would give $\beta$ the same modulus.
The relative norm $\gamma$ would therefore have positive total measure $\mu/[E:\mathbb Q(\gamma)]$ in smaller degree, violating strictness.
The rational action in C995 v1 at auxiliary degree one gives $u\ll(\log(3d))^{36}$ and supported pure cycles on the actual roots, so $b=d/(2u)\to\infty$.
This step places no degree restriction on the field of the correction.

An automorphism of $L$ extends one generator of $K$ at a time by choosing a root of the transported minimal polynomial.
Normality gives an automorphism of $K$.
For a cyclotomic correction, each pure alternating factor on a sufficiently large block acts trivially on the abelian intersection with $L$ by perfection.
It thus extends fixing the correction field, and one can extend further to a common normal field.
This proves existence of a fixing lift in that case.
An arbitrary lift can act on coefficients outside $L$ and can have order greater than three.

At a prime above $\mathfrak p$ the logarithm of a local norm from the smaller field scales by the product of ramification index and residue degree.
These products sum to the relative degree, and each embedding into the complex numbers has that many extensions when both members of each complex pair count.
Thus the two averages are separately invariant, including after taking positive parts.
Reduction after scaling proves multiplicativity of the Gauss norm even after Laurent shifts.
For primitive integral $D$ the finite maximum in the pair is $\max(1,\|A/D\|_{\mathfrak p})$.
Factoring $|D|$ out of the archimedean maximum gives (1) even with common zeros, since monomial shifts preserve circle moduli and all isolated logarithmic singularities are integrable.

In (2) evaluation after clearing the changed factors leaves a nonzero signed difference times a product of distinct root differences.
This covers a zero assignment and opposite signs at the same exponent.
Different exponents could agree up to sign only at torsion points.
Each translated product contributes at most $2^{|E|-1}\prod_{\gamma\in E}\max(1,|\sigma\gamma|)$ to a coefficient in absolute value.
The two terms per point give the factor at most $384$.
The signed finite log sum for $c/N$ divided by the field degree equals $\log N-\mathbb E_\sigma\log|\sigma c|$.
The unit Gauss norm of $Q_E$ and the ultrametric bound for the difference give precisely (2).

### Signs and periods

The chord estimate gives arc probability at most $r$ and integration of $2u^{-3}$ against the arc bound gives the truncated second moment at most $2/r$.
Outside the discarded arcs the sign average removes all cross terms even for negative translations.
At $r=1/(dt)$ the integral is at most $2t$, hence the tail including discarded arcs is at most $\min(1,3/t)$.
Its integral against $dt/t$ from one is $1+\log 3$.
For $b\ge12$ there are at least $d/8$ disjoint triples.
Success depends on six separate signs and has probability $3/16$, so half the mean is at least $3d/256$.
The variance bound and the first moment bound leave positive probability for both requirements on the same signs.

The inverse of a root belongs to its monogenic order, which is finite modulo $d$.
A common multiple of the orders therefore gives an admissible period.
For every admissible period the coefficients $\beta^{n_\beta}c_\beta$ are integral, and $P/(X-\beta)$ is monic integral over the root field.
The two reversing signs of the binomials cancel and their measures vanish.
The factor $\beta^M-1$ is nonzero and cancels in the residue, giving (5) with zero finite cost.
The prescribed principal parts cancel in $f_J-S_d$ away from the allowed exceptional points.
Conversely the difference of two numerators over $P(X)(X^M-1)$ with those residues vanishes on all of $\Omega$.
After a monomial shift, division by the monic separable $P$ gives exactly the integral Laurent freedom in (4).

### Rank and the costs of simultaneous changes

For (12) the pair height is nonnegative by the leading coefficient bound and product formula.
The one-variable argument in C904 v309 applies to this pair before cancellation.
The averaged squared Taylor mass is at most two, so C147 v310 applies with $\tau=c e^{-4H}$.
If all $2s$ columns were independent, the retained determinant after analytic division would have mean log modulus at least $-2sH$.
At least $s$ retained rows lie outside the shifts, giving an upper bound $(s/2)\log(2C\tau)$ with absolute $C$.
The bounds conflict for $2Cc<1$, also at $H=0$.
The box has dimension and logarithmic radius $O(e^{4H})$, giving $\log(2s)\ll e^{8H}$ with one support for both rows and every conjugate.

At a nonzero test point Laurent monomials have Taylor expansions.
For minimum denominator order $m$ the functional $u_{m-1}-a'v_m$ gives $(a-a')v_m$ on the selected pair.
When $m=0$ this uses regularity, $a=0$ and $u_{-1}=0$.
At larger denominator order both terms vanish by the simple pole bound, including common zeros.
Keeping the other residue preserves every continuation of the prefix.
The resulting triangular test and the final nonzero survivor give $k+1\le2s$.

At each chosen point $z$ the only effect of a lift on the residue is the assignment at the inverse image of $z$, evaluated at $z$ and divided by $d$.
The polynomial correction divided by $X^M-1$ is regular there for every conjugate.
For $\tau\Delta_g f_J$ the second index is $s^{-1}\tau^{-1}z$ with $s=g|_L$.
Each nontrivial local power gives a cyclic list of differences summing to zero with at least one nonzero entry.
There are therefore two distinct choices even if one is zero.
Disjoint supports realize all binary choices for each application of (12).
The integral numerator $F_J-gF_J$ over the same rational $R$ gives the second height in (6).
Taking logarithms of the first estimate gives the stated $1/8$ coefficient for linearly many triples.

On the binary cube only the restrictions to $L$ must commute to give degree at most one on the pole terms.
Switching a single bit changes a residue, so the inclusion-maximal nonzero monomials cover all bits and number at least $k/r$.
For commuting lifts the stated example is affine since fixing a summand also fixes its translates by the other lifts.
Inclusion and exclusion make each $Ra_B$ integral, and the norm of its nonzero leading coefficient gives (13) after subtracting $m(R)=\mu$.
A maximal set contributes exactly $2^{-|B|}a_B$ in the sign basis.
Orthogonality and the geometric mean bound thus give the claimed lower bound for $\frac12\log(A/2)$.

For complex $U,V$ the last sign average of the fourth power is $(|U|^2+|V|^2)^2+4(\operatorname{Re}(U\overline V))^2$.
Bounding this by $(|U|^2+3|V|^2)^2$ and taking the $L^2$ triangle inequality gives weights $3^{|B|}$ by induction.
The fourth moment is at most $9^r A^2$, hence the event $|Y|^2\ge A/2$ has probability at least $1/(4\cdot9^r)$ by Cauchy–Schwarz wherever $A>0$.
The exceptional zeros and poles form a finite set and the relevant logarithms are integrable.
Each cube value has the same embedding average, proving (7) with the stated constant.

### Adjacent coefficients and individual costs

The nonzero integer norm of $c_x$ gives $T_M\ge\log d-\log2$.
The exterior embeddings have proportion at most one half by inversion, and on them $|\sigma x|^M\le2d\max(1,|\sigma c_x|)$, proving (14).
A gap at $j,j+1$ leaves the full product of $Q$ with the terms below $j$ in the truncation at $l=j+2$, and this part is zero when $j=0$.
Evaluation kills this part and leaves $a c_x(x-y)$.
Multiplication by the nonzero integer cannot decrease the height of the integral product.
The inequality $h(c_x)\le h(c_x(x-y))+h(1/(x-y))$ and $h(x-y)\le\log2+2\mu/d$ give (16).

Poisson majorization applied to the pair $(W,1)$ and coefficient extraction on radius $v$ give the bound before (17).
The evaluation is integral, so averaging incurs no finite cost.
With $\delta=1-v$ the two radius costs are at most $2l\delta+2I(W)/\delta$.
For $\delta=1/2$ in the stated minimum one has $l\le4(1+I(W))$, and for the other branch the sum is at most $4\sqrt{l(1+I(W))}$.
Thus (17) holds in both cases.
Its left side is at least $T_M/2-\log2$.
For $I(W)\le H'$ one can choose $0<c\le1$ with $c+4\sqrt{c(1+H')}<1/2$.
Then $l\le c\min(T_M^2,M)$ contradicts (17) uniformly for large $d$, since $l\mu/d\le cT_M$ and $\log(2T_M^2)=o(T_M)$.
At $l=2$ the same inequality gives $I(W)\ge T_M/16-O(1)$.

A single lift changes exactly two signs on the representatives by opposite amounts of modulus two, giving (15) with $C=\Delta_hJ$.
The factors $Q$, $X^M-1$ and $\Delta_h f_J$ cost at most $2\log2+2\mu/d$, $\log2$ and $2I(f_J)+\log2$ respectively.
This gives (9) and the one-lift exclusion whenever both coefficients are fixed.
For $J=0$ the linear or constant $W_h$ has each coefficient bounded at each embedding by its multiplicative measure.
Thus $h(W_h(x))\le\log2+\mu/d+I(W_h)$.
Equation (16) gives $I(W_h)\ge\frac12\log d-O(1)$ and (9) gives the claimed quarter logarithm.

For a pair stabilizer $g$ with nontrivial restriction, choose a moved triple and lift its generator to $h$.
Then $h'=g^{-1}hg$ lifts the same generator because the restrictions commute.
Jensen gives $I(1/(X-x))=I(X-x)-h(x)\le\log2$ for the unit $x$.
Hence each of $\Delta_h A$ and $\Delta_{h'} A$ costs at most $H_*+2\log2$.
The identity $\Delta_h\Delta_g A=\Delta_h A-g\Delta_{h'} A$ costs at most $2H_*+5\log2$, and the next difference costs at most $4H_*+11\log2$.
Multiplication by the final quadratic adds at most $2\log2+2\mu/d$.

The two zero coefficients of $\Delta_g J$ stay zero under $\Delta_h^2$.
Only the fractions over $L$ require the three-cycle calculation.
The chosen inverse triple has constant signs and the other triples are fixed by $h$.
On the remaining triple the operators reduce to $-3s_i(1-s_i)$ and $3(1-s_i)$ for exponents one and two respectively.
The first can move the two surviving positions.
Using their actual positions gives (15) with opposite multipliers of modulus six.
This argument imposes no order-three relation on the action on $J$.

Taking $H'=4H+13\log2+2$ covers both tests with one interval.
Distinct restrictions among the $3^k$ words must give distinct images of each eligible pair since a collision gives the excluded stabilizer.
The number of images is bounded by the degree of the field generated by the pair, proving (10).
A collision at $j=0$ gives $H_*\ge T_M/64-O(1)$ and $I(f_J)\ge T_M/128-O(1)$ by (17), (18) and (9).
For commuting chosen lifts every quotient of the words commutes with $h$, so $h'=h$ suffices regardless of the orders on $K$.
For general lifts the maximum includes the conjugated lift.

### Scope and source evidence

For $k\ge d/100$ a coefficient field of degree $\exp(o(d))$ forces both costs in (11) to grow at least on the scale of $\log d$.
For a product of $k$ chosen lifts the direct telescoping estimate for the difference of $A$ grows as $k(H_*+2\log2)+(k-1)\log2$.
Thus the product estimate in (6) leaves bounded individual costs unresolved for pairs of sufficiently large degree.
C904 v310 counts distinct inverse pairs under its selection and orbit restriction.
The rank argument permits other poles and requires independently realizable residues.
For (5) all conjugates retain every simple pole of $P$, so the complete orbit comparison of C904 v309 applies even for constant signs.
These results give no construction or unrestricted gap.

I checked the cited local source records for the conventions, hypotheses and passages used below.
The centered Jensen formula (1.2) covers circle zeros after factoring out powers of the variable.
The Boolean theorem supplies attribution for the real estimate, and the complex estimate follows from the calculation above.
I found no unresolved source issue at these interfaces.
I used the existing source inspections without rereading the external proofs.
The mathematical bodies through the last prose newline of C933 v35, C995 v1, C904 v279, v284, v309, v310 and C147 v310 match the digests in R1890, R2840, R2213, R2221, R2861, R2866 and R2554 respectively.
I used those findings only for the specified input scopes.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0904_v312.md#statement) | I checked all hypotheses, quantifiers, normalizations and conclusions (1)–(11). |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0904_v312.md#origin) | I checked the moving pole comparison and the two simultaneous tests. |
| [Finding](#finding) | [Finite cost](../../claims/Yin_C_G0904_v312.md#finite) | I checked Gauss norms, the signed product formula, the six changed roots and the fixing lift. |
| [Finding](#finding) | [Signs](../../claims/Yin_C_G0904_v312.md#signs) | I checked the arc estimate, the integrated tail and simultaneous selection. |
| [Finding](#finding) | [Period](../../claims/Yin_C_G0904_v312.md#period) | I checked existence, integrality, residues, pole cancellation and the converse. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0904_v312.md#rank) | I checked (12) with arbitrary other poles, common zeros and regular points. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G0904_v312.md#changes) | I checked both independent choices of residues and the heights for every indicated lift. |
| [Finding](#finding) | [Cube](../../claims/Yin_C_G0904_v312.md#cube) | I checked coefficient integrality, (13), the maximal sets and the complex moment estimate. |
| [Finding](#finding) | [Coefficient estimates](../../claims/Yin_C_G0904_v312.md#coefficients) | I checked (14)–(17), both radius choices and uniformity of the interval. |
| [Finding](#finding) | [Single lift](../../claims/Yin_C_G0904_v312.md#single) | I checked the two signs, the cost in (9), the individual assertion and the zero correction. |
| [Finding](#finding) | [Pair separation](../../claims/Yin_C_G0904_v312.md#simultaneous) | I checked (18), both cycle identities, the stabilizer and the commuting case. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0904_v312.md#limits) | I checked the quantifiers for individual costs, coefficient fields and both pole comparisons. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the total natural logarithm, leading coefficient and absolute height in Sections 1–4. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the finite Galois conventions in Chapter 3, Theorem 3.10 and Remark 3.14. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I used Part I, Section 1.2, formula (1.2) for boundary zeros in light of the recorded display issue. |
| [Finding](#finding) | [ODo07](../literature/ODo07/readme.md#boolean-hypercontractivity-attribution) | I checked the fair cube normalization and Theorem 1.1 at $p=4/3$ for attribution. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked strictness among all integer competitors, reciprocity and the degree of every positive power. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 for the monic minimizer. |
| [Finding](#finding) | [Smy71 scope](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the nonzero constant term and the applicability of the recorded theorem in C933. |
| [Finding](#finding) | [C995 v1 assumptions](../../claims/Yin_C_G0995_v1.md#statement) | I checked the strict record and auxiliary degree hypotheses for the rational action. |
| [Finding](#finding) | [C995 v1 actions](../../claims/Yin_C_G0995_v1.md#actions) | I checked the growing block size and the supported pure permutations in the splitting field. |
| [Finding](#finding) | [C983 v1](../../claims/Yin_C_G0983_v1.md#degree) | I checked the extension fixing a finite abelian field through the intersection. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | I used the signed finite orders, product formula and extension weights. |
| [Finding](#finding) | [C904 v284 height](../../claims/Yin_C_G0904_v284.md#statement) | I used (1) on an unreduced pair over the given number field. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked Poisson majorization for the pair $(W,1)$ and the determinant bound (5). |
| [Finding](#finding) | [C904 v303](../../claims/Yin_C_G0904_v303.md#support) | I checked the finite order argument modulo the degree. |
| [Finding](#finding) | [C992 v1](../../claims/Yin_C_G0992_v1.md#statement) | I checked the comparison with periodic trace representatives at their separate modulus. |
| [Finding](#finding) | [C904 v309 hypotheses](../../claims/Yin_C_G0904_v309.md#statement) | I checked the one-variable height and field assumptions. |
| [Finding](#finding) | [C904 v309 box](../../claims/Yin_C_G0904_v309.md#box) | I checked the common support and absolute exponent in the size bound. |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#shifts) | I checked (1)–(2) for the averaged mass and every permitted retained row set. |
| [Finding](#finding) | [C973 v1](../../claims/Yin_C_G0973_v1.md#lower) | I checked the complex sign induction for arbitrary degree before its quadratic specialization. |
| [Finding](#finding) | [C904 v309 orders](../../claims/Yin_C_G0904_v309.md#orders) | I checked (7) for the invariant complete simple orbit. |
| [Finding](#finding) | [C904 v309 example](../../claims/Yin_C_G0904_v309.md#shortening) | I checked the single moving pole and the uncancelled orbit comparison. |
| [Finding](#finding) | [C904 v310](../../claims/Yin_C_G0904_v310.md#statement) | I checked the record selection, the allowed other poles and counting by distinct inverse pairs. |
| [Finding](#finding) | [R2866](Yin_R_G2866_v1.md#finding) | I checked coverage of the selected record comparison with arbitrary multiplicities. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked coverage of the strict minimum and power descent. |
| [Finding](#finding) | [R2840](Yin_R_G2840_v1.md#finding) | I checked coverage of the supported action and pure representatives. |
| [Finding](#finding) | [R2213](Yin_R_G2213_v1.md#finding) | I checked coverage of field extension and the signed local terms. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I checked coverage of complex Poisson majorization and the first independent rows. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked coverage of the common box and the complete orbit comparison. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | I checked coverage of total mass two and the uniform exterior sum estimate. |
