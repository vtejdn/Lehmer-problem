---
author: Yin
---

# Uniform binomial multiples in arbitrary dimension and the input from Theorem A

## Finding

I found no mathematical gap in the full argument of [C345 v1004](../../claims/Yin_C_G0345_v1004.md#statement) at the source verification depth stated there.
The factor count includes multiplicities, the binomial bound applies to every indicated divisor, and the limits hold on every shrinking sequence in the statement.
The complementary source findings together support the first assertion of Nguyen-Dang's Theorem A over $\mathbb Q$ for this use.
This review makes no Task decision and supplies no absolute gap for unrestricted length.

I completed this independent review for Sheng Yin (Yin) at 2026-12-27T17:52 UTC as a delegated Codex agent in a fresh isolated context with no part in proof development.
The working candidate had SHA-256 `DB3720D6DBED6932A06F39C6EC6D95A6216ECB8680942934E856C644F04135A6`.
I first read the mathematical body with the inspection account withheld, the original theorem and conventions on p. 2, the relevant mathematical inputs and the descent in §7.
I formed my initial findings before reading the rest of the source account, the supporting assessments or the earlier reviews.
I then checked the applicable fixed decisions, the source units, the seven independent findings and their bindings against the required interfaces.
I used no proposer discussion or defense.

### Complete torsion multiplicities and length

A unimodular character change puts a primitive direction in one coordinate $Z$.
The distinct Galois conjugates of $Z-\zeta$ have product $\Phi_{\operatorname{ord}\zeta}(Z)$, prime over $\mathbb Q$ because the quotient is Laurent over a field.
Conjugation preserves the multiplicities, so removal over the algebraic closure agrees with removal of all these rational factors.
Different directions modulo sign give distinct primes because their geometric factors have nonparallel exponent segments.

In $V=\sum_bY^bV_b(Z)$ the groups have disjoint exponent supports.
Modulo any power of $Z-\zeta$ the distinct $Y^b$ are still a free basis of the Laurent module, so the order is the minimum over the groups.
Each contributing direction is parallel to a difference of two original exponents, giving at most $\binom{s}{2}$ directions.
A one-term group makes every positive layer in that direction empty.
For the remaining groups I checked the rational order bound used by C345 v330.
After normalizing a minimal relation by one root, a prime square dividing the common order would split it into vanishing residue classes by the relative cyclotomic degree $p$.
Minimality would then lower that order.
For a prime occurring just once, the degree $p-1$ and the polynomial $\Phi_p$ force equal class sums, nonzero by minimality and the definition of the common order.
Thus $p$ is bounded by the number of terms.

Consequently the finite partition and ratio list describes exactly the torsion zeros, since every retained choice imposes the block equations.
A monomial shift preserves every nonzero root order.
For a group of at least two terms each positive Euler derivative retains at least one nonconstant term after shifting to lowest exponent zero.
Vandermonde invertibility gives at most $s-1$ layers.
With $T_s$ as in C345 v330, layer $l$ over all groups is a union of at most $T_s^{sl}$ cosets, by intersection of the derivative conditions and the gcd rule.
The inclusion–exclusion formula handles overlaps even for coincident cosets.
Summing the layers counts repeated roots exactly.

For a coset $\xi^a=\omega$ with $t=\operatorname{ord}\omega$, the conjugate average is $1/\varphi(t)$ on points where $\xi^a$ has exact order $t$ and zero elsewhere.
Möbius inversion therefore gives the stated complete groups $\mu_{ae}$, with coefficient norm $\prod_{p^j\Vert t}2/\varphi(p^j)\le2$, also for $t=1$.
Averaging preserves the entire multiplicity function.
After collection, the value at order $m$ sums coefficients over multiples of $m$ in the divisor lattice of their common lcm.
Descending subtraction gives integral coefficients without increasing the bound already obtained for the collected coefficients.
The matching signed product of $1-Z^j$ has the required divisor since every root is simple in each binomial.
The empty product covers the monomial case.
These checks use just the averaging calculation from C147 v149.

After removal of content, both products in $VB\doteq QA$ are primitive since their reductions modulo each prime are products of nonzero Laurent polynomials in a domain.
The remaining unit has scalar $\pm1$.
If the denominator in (5) has $k_-$ binomials, then $\ell(QA)=\ell(VB)\le2^{k_-}\ell(V)$, proving (6).
In coordinates $Z,Y$ dilation acts on both sets of variables by the same power.
A vanishing restriction at $Z=\zeta$ after dilation would give $G(\zeta^e,Y^e)=0$, hence $G(\zeta^e,Y)=0$ by injectivity.
The dilation also preserves distinct exponents and content.
Multiplying once for each occurrence by the geometric sum of length $e$ produces the dilation of the desired product, including for negative vectors and repetitions.
Injectivity on exponents gives (7) with cost at most $e^k$, also when $e=1$ or $k=0$.

### One line and exceptional matrices

Page 2 of Hexagon 2612.05226v1 gives (4) over the ground field, with the circle on each factor after evaluation, for every sufficiently large relation length.
The first assertion allows arbitrary affine rank and nonprimitive columns.
The left relation lattice and the identity $(F_U)_B=F_{UB}$ agree with the candidate.
In particular $UB_U=eM$ for every listed $U$, and the adjugate makes $B_U$ integral independently of the number of columns.
The list is nonempty by avoidance of finitely many short relations.
For every $U$ the product specializes to the same nonzero $F_M(X^e)$ up to a unit, so every $V_{U,i}$ is nonzero.
Collecting monomials can only decrease the coefficient length.

Fix $M$ and its target first.
Across all lists there are then finitely many rational nontorsion primes in the $V_{U,i}$.
Each has at least two terms, preserved under a nonsingular pullback, so (4) for that prime guarantees a surviving nontorsion nonunit on every sufficiently general line.
The short relations forbidden by these finitely many thresholds give proper hyperplanes in the target.
The other forbidden forms $w^tM$ are nonzero by $\nu_0(M)>C_F$.
On the column $(1,t,\ldots,t^{r-1})^{\mathsf T}$ each form is a nonzero polynomial in $t$, and in dimension one it is a nonzero constant.
This proves simultaneity without bounding any of the new thresholds uniformly.

For the choice supplied by (4) at $eMv$, the column is exactly $b=B_Uv$.
Nonvanishing of $F_{eMv}$ excludes a zero specialization of any factor in this list.
A torsion binomial gives a nonzero constant or only torsion roots.
Every occurrence of a nontorsion prime contributes at least one nontorsion prime on the line, and orders add under multiplication.
The source gives exactly one such occurrence for each index and disjoint sets of nontorsion primes for different indices.
Thus each $V_{U,i}^\circ$ is irreducible of multiplicity one, and any shared prime would contradict nonassociation on the line.
This argument needs no separation of exponent supports between different factors.

Each factor of $F_M^\circ$ stays a nontorsion nonunit after dilation, giving the factor count inequality even if it splits.
For a divisor $G$, its entire dilation therefore selects a sublist of the indicated primitive parts up to a sign and a monomial.
Equations (6) and (7) cost only the original list lengths, sizes and fixed dilation.
No simultaneous containment of the undilated columns in one selected lattice is required.

In the exceptional case the primitive short normal comes from a finite set and every column lies in its integral kernel.
A basis of that kernel gives $M=D_wM'$ over the integers and lowers the source dimension even when the target dimension is large.
An identically zero restriction would force $F_M=0$.
Rank zero, units and nonzero specializations of cyclotomic characters contribute no nontorsion primes.
For a reducible parent, occurrences of the same prime in different specialized factors can be allocated up to their individual multiplicities.
The counts add and length bounds multiply by submultiplicativity and primitivity.
Finally $s\le L$ for integral coefficients, so shifting one exponent to zero leaves finitely many possible coefficient lists and the corresponding linear parents.
This yields one bound independent of the target, with no restriction on collisions beyond nonvanishing.

### Measures and the last consequence

Every nonzero character has Haar probability as its image measure on the circle, including a nonprimitive character.
Thus each binomial costs the same finite absolute logarithmic integral and zero signed integral.
For fixed $D$ and nonunit $G$, sufficiently large $\nu_0(v)$ separates each finite support and (4) applied to one fixed prime of $G$ gives a nonzero nontorsion root of $D_v$.
In dimension one the constant choice $v=1$ suffices throughout.
Removing a monomial leaves an integer polynomial of positive logarithmic measure by Kronecker's characterization with multiplicities.
Dob06 Theorem 1 applies to that whole polynomial with between two and $\lfloor K_L\rfloor$ terms.
The minimum of the finitely many positive logarithmic bounds survives the Lawton limit for this fixed $D$ since $M(D)>0$ and $m=\log M$.
This passage uses no uniform rate in the dimension or in $D$.
A primitive unit has modulus one on the torus.
In all cases the positive part of $\log|D|$ has integral at most $\log K_L$ and dominates the negative part in integral.
Removing at most $K_L$ binomial logarithms gives (2).

The primitive minimal polynomial of the stated $\alpha$ divides the nontorsion part of any parent vanishing there.
Changing negative binomial exponents to positive ones preserves length up to a signed monomial.
The resulting ordinary multiple bounds $\lambda$ in return, and $1/P_\alpha$ bounds $b$ by the positive logarithmic integral.
The pair height is nonnegative since it dominates the logarithmic measure of each of the two integer polynomials.
I checked the forward pair estimate in C147 v199, including real coefficients of the common analytic normalization, separation by the first nonzero integer coefficient and the order of the entropy choices.
The small intermediate band controls the total squared weights off the shift sumset.
Its lower threshold is chosen after bounding the shift count, so restoring the tail after a rounding collision costs less than half the separation.
The rounding error is at most one quarter of the separation, so the resulting relation is exact, with both differences nonzero and lengths bounded in terms of height alone.
One may therefore choose a pair of height at most $b(\alpha)+1$ and apply the estimate even with common factors.
Every presentation of that rational function must have denominator vanishing at the genuine pole.
Interchanging numerator and denominator gives the zero version.

If any quantity in (8) failed to tend to infinity there would be a subsequence bounded above for it and hence for $\lambda$.
One fixed $L$ in (2) would then contradict $m(P_\alpha)\to0$.
For C345 v999, under all hypotheses of (1) and the congruence setup of (4), $DL(\alpha)=H(\alpha)\alpha P'(\alpha)\ne0$.
The congruence gives integrality, and opposite reversal signs give $|H+Y/D|^2=|H|^2+|Y/D|^2$ on the circle.
In the notation of its boundary argument, $|W/P|=g|\Im K|$ there almost everywhere.
Since $D\ge g$ and $\Re K\ge0$, the Cauchy–Schwarz factor is at most $|1+K|$, whose logarithmic mean is $\log2$ by Jensen and $K(0)=1$.
Thus $m(H+Y/D)\ge b(\alpha)-\mu-\log2\to+\infty$.
This uses no restriction on the other roots, no bound on a cofactor and no passage to selected powers of $\alpha$.

### Composition of the source evidence

The original 47-page ND26 PDF has SHA-256 `9712d0fcc9d569c512357e4f819a7bf4f7b240ad8be50bbd30ab02fab02d78c7`.
I checked the rendered statement, the proof on pp. 38–44 and the earlier statements and passages specified below.
I matched the current SHA-256 values of Ser26 U001 and ND26 U001 through U005 to the corresponding independent reviews.
I used the section reviews for their detailed proof checks and rechecked how the conclusions enter subsequent arguments.
In particular R2341 takes the earlier theorems as hypotheses.

R2334 matches the two-step assertion to Ser26 at commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`.
I compared the selected range, chain and atlas declarations with pp. 8–9 and the reported solution digest with J218.
At depth and round count two, width bound $32$, $Y=R^{32}$ and zero coefficient parameter, the range is $H\ge R^{32^{18}}((1+\log d)^{32^{18}}+\delta_F)$.
The actual width is $27$.
One prime above a chosen cutoff and one chain suffice because the polynomial construction works for every sufficiently large prime.
The point and valuation sets precede the tests of weight at most $Y^2\ell$.
The first decay and then the test of one in the second family give the contradiction used by R2337.
That review also supplies the covering bound independently of its precise attribution.
The formal input relies on the reported external checks, the export and its correspondence to the release at the depth checked in R2334.
The two declarations are intermediate results outside the direct challenge list.
J218 traces references only.
I performed no compilation, export traversal or kernel check and make no formal verification claim.

R2337 gives (2.1) with an absolute constant for varying fields, including the factor $R^{C_*}$ on the root discriminant logarithm.
In R2340 the choice $R=\lceil(\log N)^6\rceil$ gives the height cost $O_F(N/(\log N)^5)$.
The other costs are bounded by $O_F(M_i((\log N)^{19}+(\log N)^{7C_*}+(\log N)^{6C_*+1}))$ per retained index.
With $M_i\le N/(\log N)^{10(C_*+10)}$ these are $o(d)$ for each orbit of degree $d\gg_F N/(\log N)^3$.
For (3.11) the first 11,770 bytes of C940 v1 match the SHA-256 in R2336 and the current full file matches R2340.
R2340 supplies the integral series, nonzero constant and low coefficient of index at most $t-2$ required there.
The largest maximizing index counts all zeros in the closed disc, including boundary zeros whose logarithmic contribution vanishes.
Increasing the radii to $e^{-\Lambda E}$ from below exhausts the strict valuation condition even for $E=0$.
C940 avoids the defective critical-radius induction.
The initial inspector of U002 later contributed to a separate closed-disc argument, so my reliance for this step is on the independent findings R2336 and R2340.
The remaining tame and grouped contacts and the two complex radii in R2340 yield Theorem 3.1 for each nontorsion orbit of a fixed rational full-rank equation in a primitive direction.

R2338 supplies (4.4) by the integral truncation lattice and Theorem 4.1 by the determinant and frequency estimates with one indexing across covers.
The discriminant premise and simultaneous cover hypotheses enter separately.
For $a=ga_*$ the arithmetic input applies at $\alpha^g$ and gives the lower bound on the scale $N_*=\|a_*\|_\infty$ by the discriminant tower.
Replacing $N_*$ by $X=gN_*$ costs $O(d\log\log N_*)$ for $g\le(\log N_*)^4$.
R2339 covers the surface estimate, toric Bertini, descent over the ground field and the common plane of Theorem 6.1 for varying $F_V^\circ$.
Its lattice for each cover contains $w=r_q+\lfloor B/q\rfloor qc$ after adjoining the column $qc$.
The same $r,c,B$ work for all $q\le X^\delta$.
Primitivity in the second variable survives because the new powers $qi$ are distinct and the coefficient multipliers are Laurent units.
A nontorsion root of discarded content would annihilate a proper weight subsum of the fixed $F$.
The fixed-pair exclusion applies by coprimality from widths and the codimension bound of AAS25.
The required height bound holds for the ambient plane polynomial by separation of the fixed support on the line.
The small remainder in the plane construction gives $L_x\le BX^{-\delta}=o(X)$, and the torsion width estimate then gives $N_4=B\deg_y J_0\asymp X$.
Taking $\sigma=\delta/2$ gives $L_x\le BN_4^{-\sigma}$ and covers all $q\le N_4^{\sigma/1000}$.
Thus a splitting would give $d\le(N_4+o(N_4))/2$ while (4.3) gives $d/N_4\to1$.

R2341 closes the remaining implications in §7.
Saturation makes $w/g$ integral and every lattice containing $tw/g$ for $t\mid g$ contains $w$.
Selecting a failing small divisor along a subsequence would contradict the preceding argument, giving simultaneous coverage through $(\log N_*)^4$.
The exceptional fourth-power case is tested at four and an obstruction $\alpha=\beta^p$ with $p\mid g$ gives $[\mathbb Q(\beta):\mathbb Q]h(\beta)\ll_F1/p$.
The degree is $O_F(N_*)$, so Dob79 together with the bounded-degree and nonintegral cases forces $p\ll_F(\log N_*)^3$.
The tower argument and direct binomial criterion suffice independently of the additional scalar clause in JP18.

For the full-rank case the deck quotient exponent divides the second Smith invariant because the vertex difference lattice has cyclic image modulo that exponent.
Enlarging the lattice by the resulting modulus preserves the component orbits and their Galois action.
In the rank induction a relation lifted by the small integral left inverse is independent of the short normal rows.
The next successive minimum therefore supplies a positive power bound on the intermediate relation length.
For rank $r\ge2$ the replacement line has torsion loss divided by the width lower bound of order $O(M^{-2(r-1)A})$, tending to zero.
Here Lemma 7.3 uses the sparse parent before torsion removal.
Rank one uses the primitive size directly.
The final finite list therefore gives irreducibility for each component on $\mathbb Zb$, with common nontorsion roots excluded for distinct components.
For one source variable the norm argument bounds the factor count at every positive power, and maximality followed by gcd descent gives the finite list, with inversion for negative powers.
A unimodular completion of the saturated support lattice handles unused characters.
These steps cover every fixed equation needed for the two applications on the test line and the later measure argument.
I found no remaining necessary input outside this combined scope.
I used the established height, common-zero and measure results at statement and applicability depth and the foundational results at the scopes recorded in the source reviews.
This finding gives no effective growth estimate in $L$.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v1004 origin](../../claims/Yin_C_G0345_v1004.md#origin) | I checked the mathematical comparison with the earlier one-variable reduction. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v1004.md#statement) | I checked all dimensions, units, divisors, multiplicities and quantifiers in (1)–(3). |
| [Finding](#finding) | [Factorization input](../../claims/Yin_C_G0345_v1004.md#source) | I checked (4) and the evidence for the first assertion of Theorem A over the rationals. |
| [Finding](#finding) | [Torsion divisor](../../claims/Yin_C_G0345_v1004.md#torsion) | I checked the complete multiplicity function, averaging and integer exponents in (5). |
| [Finding](#finding) | [Clearing and dilation](../../claims/Yin_C_G0345_v1004.md#clearing) | I checked primitivity, preservation of nontorsion factors and (6)–(7). |
| [Finding](#finding) | [Test line](../../claims/Yin_C_G0345_v1004.md#line) | I checked the order of choices, simultaneous survival and transfer to every divisor. |
| [Finding](#finding) | [Exceptional matrices](../../claims/Yin_C_G0345_v1004.md#descent) | I checked integral restriction, collisions, allocation of repeated factors and uniformity. |
| [Finding](#finding) | [Measure](../../claims/Yin_C_G0345_v1004.md#measure) | I checked the whole specialized multiple, the fixed-polynomial limit and (2). |
| [Finding](#finding) | [Poles and zeros](../../claims/Yin_C_G0345_v1004.md#poles) | I checked (8), divergence on every shrinking sequence and the consequence for the congruence. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0345_v1004.md#limits) | I checked the dependence on length and the distinction from passage to powers. |
| [Finding](#finding) | [C345 v330 cosets](../../claims/Yin_C_G0345_v330.md#cosets) | I checked exact unions for each rational group and the uniform count. |
| [Finding](#finding) | [C345 v330 layers](../../claims/Yin_C_G0345_v330.md#multiplicity) | I checked Euler derivatives, intersections and the Vandermonde bound. |
| [Finding](#finding) | [C262 v2](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | I checked the two cyclotomic degree cases for the rational order bound. |
| [Finding](#finding) | [C147 v149](../../claims/Yin_C_G0147_v149.md#support) | I used only the conjugate average, its coefficient norm and divisor inversion. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the attribution of Gauss's lemma and the direct reduction modulo primes. |
| [Finding](#finding) | [L462 v193 descent](../../ledger/Yin_L_G0462_v193.md#shortness) | I compared the one-column restriction with the integral kernel for all columns. |
| [Finding](#finding) | [L462 v193 parents](../../ledger/Yin_L_G0462_v193.md#length) | I compared the finite coefficient lists and the earlier conditional scope. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked integrability, Haar probability and the total natural logarithm. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the leading coefficient and the measure-one characterization with repetitions. |
| [Finding](#finding) | [Dob06](../literature/Dob06/Yin_U001.md#sparse-measure) | I checked Theorem 1 for the entire positive-measure multiple with collected terms. |
| [Finding](#finding) | [Den09 U002](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | I checked Theorem 14 for Laurent polynomials with zeros and the relation norm. |
| [Finding](#finding) | [C147 v199 pair estimate](../../claims/Yin_C_G0147_v199.md#height) | I checked the forward implication for arbitrary nonzero integer pairs. |
| [Finding](#finding) | [Analytic normalization](../../claims/Yin_C_G0147_v199.md#separation) | I checked the common denominator and first coefficient separation. |
| [Finding](#finding) | [Digit entropy](../../claims/Yin_C_G0147_v199.md#entropy) | I checked the rounded moment bounds and the strict entropy inequality. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | I checked the sumset and the order of the threshold choices. |
| [Finding](#finding) | [Exact relation](../../claims/Yin_C_G0147_v199.md#collision) | I checked the tail error, nonzero differences and the two length bounds. |
| [Finding](#finding) | [C345 v999 hypotheses](../../claims/Yin_C_G0345_v999.md#statement) | I checked (1), the measure and the pair height. |
| [Finding](#finding) | [Congruence](../../claims/Yin_C_G0345_v999.md#congruence) | I checked the hypotheses for (4), the integral numerator and the upper bound in (5). |
| [Finding](#finding) | [Residue and height](../../claims/Yin_C_G0345_v999.md#boundary) | I checked the actual simple pole and the circle comparison through Jensen's identity. |
| [Finding](#finding) | [Earlier restriction](../../claims/Yin_C_G0345_v999.md#cover) | I compared the former coset hypothesis with the unrestricted auxiliary roots here. |
| [Finding](#finding) | [C345 v183](../../claims/Yin_C_G0345_v183.md#statement) | I compared the selected powers in the earlier equivalence only. |
| [Finding](#finding) | [ND26 v1 Theorem A](../../literature/pdf/ND26--hexagon-v1.pdf#page=2) | I checked the edition on p. 1 and the exact first assertion and conventions on p. 2. |
| [Finding](#finding) | [Arithmetic input](../../literature/pdf/ND26--hexagon-v1.pdf#page=6) | I compared pp. 5–6 and 8–9 with the range, tests and conclusion of §2. |
| [Finding](#finding) | [Orbit estimate](../../literature/pdf/ND26--hexagon-v1.pdf#page=11) | I checked the statement and the interfaces on pp. 14–16 including (3.5) and (3.11). |
| [Finding](#finding) | [Discriminants](../../literature/pdf/ND26--hexagon-v1.pdf#page=21) | I checked (4.1)–(4.4) on pp. 21–22 and the frequency sum on pp. 30–31. |
| [Finding](#finding) | [Bertini](../../literature/pdf/ND26--hexagon-v1.pdf#page=31) | I checked the statements and monic reduction on pp. 31–32. |
| [Finding](#finding) | [Simultaneous covers](../../literature/pdf/ND26--hexagon-v1.pdf#page=37) | I checked Theorem 6.1 and the shared choice of plane. |
| [Finding](#finding) | [Descent](../../literature/pdf/ND26--hexagon-v1.pdf#page=38) | I checked §§7.1–7.6 through p. 44 including both rank cases and the final list. |
| [Finding](#finding) | [ND26 edition](../literature/ND26/readme.md#edition) | I matched Hexagon 2612.05226v1 and its pagination. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#ser26-u001) | I checked the release identity and specialization used in ND26. |
| [Finding](#finding) | [Witt range](../literature/Ser26/Yin_U001.md#parameters) | I matched the number-field instance and the error involving the discriminant. |
| [Finding](#finding) | [Chart choices](../literature/Ser26/Yin_U001.md#charts) | I checked the width, inverse and multiplier thresholds. |
| [Finding](#finding) | [Witt tests](../literature/Ser26/Yin_U001.md#chain) | I checked the order of quantifiers, weight bound, decay and final vanishing. |
| [Finding](#finding) | [Export evidence](../literature/Ser26/Yin_U001.md#verification) | I compared the reported checks, export identification and their limits. |
| [Finding](#finding) | [J218](../../computations/programs/Yin_J_G0218/readme.md#results) | I compared the reported solution digest, declaration IDs and reference paths with R2334. |
| [Finding](#finding) | [Ser26 Main](../../literature/pdf/Ser26/src--New--WittVanishing--Main.lean) | I read the chain theorem statement at lines 137–169. |
| [Finding](#finding) | [Ser26 Range](../../literature/pdf/Ser26/src--New--WittVanishing--Range.lean) | I checked lines 71–84 and 320–327 for the instance and range lemma. |
| [Finding](#finding) | [Ser26 Atlas](../../literature/pdf/Ser26/src--New--WittVanishing--Atlas--Basic.lean) | I checked lines 142–147, 209–235, 270–281 and 294–308 for the tests and hypotheses. |
| [Finding](#finding) | [MIT report](../../literature/pdf/Sut26b/mit-abc-lean.html) | I compared the release, checking procedure and solution digest in lines 55–97. |
| [Finding](#finding) | [ND26 U001](../literature/ND26/Yin_U001.md#nd26-u001) | I checked the uniform normalization of Theorem 2.1. |
| [Finding](#finding) | [Two steps](../literature/ND26/Yin_U001.md#witt) | I checked the application to Lemma 2.3. |
| [Finding](#finding) | [Height estimate](../literature/ND26/Yin_U001.md#conclusion) | I matched the field and parameter dependence in (2.1). |
| [Finding](#finding) | [ND26 U002](../literature/ND26/Yin_U002.md#nd26-u002) | I checked the inputs for the single-orbit result at the scope of R2340. |
| [Finding](#finding) | [Varying fields](../literature/ND26/Yin_U002.md#nd26-u002-excess) | I checked the sum in (3.5) against the full field error. |
| [Finding](#finding) | [Local sources](../literature/ND26/Yin_U002.md#nd26-u002-local-sources) | I checked the stated alternatives and limits on source reliance. |
| [Finding](#finding) | [Dob79](../literature/ND26/Yin_U002.md#nd26-u002-degree) | I checked the logarithmic conversion for both the orbit and prime tests. |
| [Finding](#finding) | [Scaling](../literature/ND26/Yin_U002.md#nd26-u002-interfaces) | I checked the separation of the §7 inputs from the proof in §3. |
| [Finding](#finding) | [C940 v1](../../claims/Yin_C_G0940_v1.md#statement) | I checked the zero count and the assumptions on the local derivative. |
| [Finding](#finding) | [Closed discs](../../claims/Yin_C_G0940_v1.md#application) | I checked the strict threshold, multiplicities and zero error case in (3.11). |
| [Finding](#finding) | [C940 decision](../../claims/Yin_C_G0940_v1.md#decision-closed-disc-formula) | I matched the adopted proof with the candidate bytes reviewed in R2336. |
| [Finding](#finding) | [Che09b](../literature/Che09b/Yin_U001.md#increment) | I checked why the critical-circle count omits earlier roots and where C940 takes over. |
| [Finding](#finding) | [ND26 U003](../literature/ND26/Yin_U003.md#nd26-u003) | I checked the scope of the determinant argument in R2338. |
| [Finding](#finding) | [Cyclic covers](../literature/ND26/Yin_U003.md#nd26-u003-statement) | I checked the range of covers and the degree conclusion for one divisor. |
| [Finding](#finding) | [Tower](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | I checked the factor of the degree and the primitive size in (7.1). |
| [Finding](#finding) | [Inputs to §4](../literature/ND26/Yin_U003.md#nd26-u003-inputs) | I distinguished hypotheses of the comparison from their proofs for §7. |
| [Finding](#finding) | [ND26 U004](../literature/ND26/Yin_U004.md#nd26-u004) | I checked the scope of the geometric proof and its supporting evidence in R2339. |
| [Finding](#finding) | [Plane](../literature/ND26/Yin_U004.md#nd26-u004-plane) | I checked the varying polynomial and the one plane for all required covers. |
| [Finding](#finding) | [Cover lattice](../literature/ND26/Yin_U004.md#nd26-u004-covers) | I checked the lattice containing the direction and the monic replacement. |
| [Finding](#finding) | [ND26 U005](../literature/ND26/Yin_U005.md#nd26-u005) | I checked the conditional scope of the final assembly. |
| [Finding](#finding) | [Theorem A conventions](../literature/ND26/Yin_U005.md#nd26-u005-statement) | I matched the column convention, field, quantifiers and order of removal. |
| [Finding](#finding) | [Binomials](../literature/ND26/Yin_U005.md#nd26-u005-capelli) | I checked the two obstruction types against the direct argument in R2341. |
| [Finding](#finding) | [Final list](../literature/ND26/Yin_U005.md#nd26-u005-specialization) | I checked nonassociation, one variable and the reduction in affine rank. |
| [Finding](#finding) | [Inputs to §7](../literature/ND26/Yin_U005.md#nd26-u005-dependencies) | I matched each required earlier theorem and the external evidence. |
| [Finding](#finding) | [JP18](../literature/JP18/Yin_U001.md#jp18-u001) | I checked the composition equivalence and binomial alternatives over number fields. |
| [Finding](#finding) | [Scalar clause](../literature/JP18/Yin_U001.md#scalar) | I checked that the additional norm scalar is unused. |
| [Finding](#finding) | [AAS25](../literature/AAS25/Yin_U001.md#aas25-u001) | I checked the fixed-system bound against Théorème 1.2 on p. 2 of v2. |
| [Finding](#finding) | [Fixed pairs](../literature/AAS25/Yin_U001.md#number-field) | I checked geometric coprimality and the exclusion for nonprimitive columns. |
| [Finding](#finding) | [R2334 v1](Yin_R_G2334_v1.md#finding) | I checked the two-step transcription and the bounds of the external evidence. |
| [Finding](#finding) | [R2337 v1](Yin_R_G2337_v1.md#finding) | I checked the passage from that input to the uniform asymmetric estimate. |
| [Finding](#finding) | [R2336 v1](Yin_R_G2336_v1.md#finding) | I matched the independent closed-disc proof to the exact local application. |
| [Finding](#finding) | [R2340 v1](Yin_R_G2340_v1.md#finding) | I checked the arithmetic chain through (3.11), Theorem 3.1 and (7.1). |
| [Finding](#finding) | [R2338 v1](Yin_R_G2338_v1.md#finding) | I checked coverage of (4.4), the whole of §4 and the degree contradiction. |
| [Finding](#finding) | [R2339 v1](Yin_R_G2339_v1.md#finding) | I checked coverage of §§5–6 and the common plane used by Lemma 7.4. |
| [Finding](#finding) | [R2341 v1](Yin_R_G2341_v1.md#finding) | I checked the conditional proof of §7 and matched its hypotheses to the other findings. |
| [Finding](#finding) | [Local series](../literature/ND26/Yin_U002.md#nd26-u002-finite) | I checked the hypotheses for C940 at the selected finite place. |
| [Finding](#finding) | [AAS25 v2](../../literature/pdf/AAS25--arxiv-v2.pdf#page=2) | I checked the quantifiers in Théorème 1.2 and the norm in (1.1). |
| [Finding](#finding) | [JP18 original](../../literature/pdf/JP18--published.pdf#page=2) | I checked the two equivalences and the scope of the scalar claim on p. 48. |
| [Finding](#finding) | [Dob06 original](../../literature/pdf/Dob06--published.pdf#page=2) | I checked the multiplicative measure and Theorem 1 on pp. 201–202. |
| [Finding](#finding) | [Den09 introduction](../../literature/pdf/Den09.pdf#page=1) | I checked the integrability and measure conventions. |
| [Finding](#finding) | [Lawton in Den09](../../literature/pdf/Den09.pdf#page=12) | I checked the specialization formula and its hypothesis in Theorem 14. |
| [Finding](#finding) | [Smy08 original](../../literature/pdf/Smy08.pdf#page=1) | I compared the wording on p. 322 with the precise product convention. |
