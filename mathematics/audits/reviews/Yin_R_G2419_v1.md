---
author: Yin
---

# Independent review of short affine relations on both occupied sets in C901 v634

## Finding

I found no mathematical gap in [C901 v634](../../claims/Yin_C_G0901_v634.md#statement) at the input scopes below.
Under the stated size and width hypotheses, every dependence uses at least four positions on each side and forces a nonzero affine row of norm at most $B_s$ on each occupied set.
Two such rows can be chosen once for all admissible cuts of the same relation.
I also checked the independence criterion and the ten-position example.
This intermediate review makes no adoption or Task decision.

I completed this review for Sheng Yin (Yin) at 2026-12-27T23:20 UTC as a delegated Codex reviewer in a fresh isolated context with no role in proof development.
I checked the entire 13,957-byte working file `mathematics/claims/Yin_C_G0901_v634.md` with SHA-256 `4B2E0961684A3ADE4916B77268D93843DCCF31523537174999E6A00A84174AB6`.
I formed my initial findings from that file and the cited mathematical arguments with assessment histories withheld.
I then checked the relevant input decisions, review findings and local source evidence.
I used no development dialogue or author defense.

### Uniform bounds on the occupied sets

It suffices first to prove (1) for one cut at a time with the same constants for all data at fixed $s$.
Failure for every triple of constants supplies a violation for each $c_s=\kappa_s=1/j$ and $B_s=j$.
By C944 v6, $D\to\infty$ as $\mu\to0$, so $\log D>0$ eventually and $wh(\alpha)/\log D\le 1/j$.
After collecting equal exponents and deleting zero coefficients, a nonzero Laurent polynomial vanishing at $\alpha$ has at least two terms.
For at most $s^2$ terms with rational coefficients the ratio field has degree one over $\mathcal A$.
The first bound in C944 v6 (1) gives $W h(\alpha)\ge c\log D$ for its span $W$, since $D+W/l\ge D$ in that formula.
It applies even in the presence of a proper vanishing subsum.

This excludes a relation confined to either part, including a singleton.
The two surviving sets remain ordered and neither width increases.
They eventually meet the fixed positive thresholds of C901 v632 (1), so a part with at most three occupied positions would force independence.
For $s<8$ this already rules out the sequence.
Otherwise a violation requires $\lambda(T_i)>j$ on at least one side.

The root formula bounds the absolute values of both extreme coefficients of the primitive minimum by $e^\mu$.
They are nonzero integers, so eventually the polynomial is monic with constant coefficient of modulus one.
Since $\alpha$ is nonzero and of infinite order, Smy71 applies once $e^\mu$ lies below the real root greater than one of $X^3-X-1$.
Reciprocity permits evaluation of the rational relation at the inverse.
Thus negating the positions can put the chosen side first, and translation removes the least position by a nonzero scalar factor.
Both operations preserve zero-sum affine rows and their norms under relabelling.
Multiplying the two equalities at $\alpha$ and $\alpha^{-1}$ cancels the shifts by $H$ and $-H$.
The difference $AA^{\ast}-BB^{\ast}$ has at most $k^2+l^2\le s^2$ terms in $[-w,w]$.
The strict inequality $2wh(\alpha)<c\log D$ on the tail forces the Laurent identity.

### The lattice and the prime element

There are finitely many choices of the two occupied sizes and then finitely many partitions of the labelled differences.
Taking successive infinite subsequences preserves $j\to\infty$.
Every evaluation into $\mathbb Z$ extends rationally and annihilates the span of the prescribed equalities.
Conversely, equal images in the quotient have equal values under each evaluation, so quotienting creates no new collision.
The integral image is finitely generated and torsion free, hence free, as in v632.
Each coefficient in (3) compares the sums over one class, allowing repetitions and cancellations on either side and changing coefficients along the sequence.
A rational dependence among $E_2,\ldots,E_k$ would give one fixed nonzero integral row after clearing denominators and adjoining the negative sum at $E_1=0$.
Its evaluations contradict $\lambda>j$ for all sufficiently large retained indices.

I checked primality for the full stated range $k\ge3$.
Clearing denominators of the dual functional and dividing by the generator of its image gives the primitive map $\rho$ with $m=\rho(E_k)>0$.
A lift of one splits off $\mathbb Z e$, and $d=E_k-me$ belongs to the kernel $\Lambda$.
In a basis of $\Lambda$, the Laurent ring $R$ is factorial by polynomial factorization and localization.
The extreme weights in any generic direction add under products, so a unit has singleton support.
The distinct terms at $0$ and $E_2$ make $g$ a nonzero nonunit even for $k=3$.

Independence inside $\Lambda\otimes\mathbb Q$ permits the second integral functional with $L(E_2)\ne0$ and $L(E_i)=0$ for $3\le i<k$.
Its logarithmic derivation gives $\partial g=L(E_2)p_2X^{E_2}$, a unit in characteristic zero.
The product rule would make every repeated prime divisor divide that unit.
Consequently any irreducible divisor $\pi$ of $g$ occurs once, also after division by $p_kX^d$.
In a factorization of the resulting monic polynomial the leading coefficients are units.
After monic normalization, reduction over the fraction field of $R/(\pi)$ would turn two positive degree factors into powers of $Y$, placing both constants in $(\pi)$.
This contradicts simple divisibility, and a monic degree zero factor is a unit.
This also covers $m=1$.
Primality in $R[Y]$ follows by unique factorization and survives inversion of $Y$ because the constant term is nonzero.
No step requires the independent edges to generate a saturated sublattice.

### The sign and the center

Primality in (3) gives divisibility of $B_0$ or $B_0^{\ast}$ by $A_0$.
In either case substitution and cancellation of $A_0A_0^{\ast}\ne0$ give $CC^{\ast}=1$.
Thus $C$ is a Laurent unit $\epsilon X^\gamma$, and $\epsilon^2=1$ since the involution fixes complex scalars.
Taking the involution in the second case reverses the translation and preserves the sign.
Within each list the exponents stay distinct on evaluation, whence $l=k$ and the minima force $t=0$ for translation and $t=u_k$ for reflection.
Translation would give $A(\alpha)(1+\epsilon\alpha^H)=0$.
The first factor cannot vanish by the span bound, and vanishing of the second would imply $\alpha^{2H}=1$ with $H>0$.

Reflection gives $v_l=u_k$ and pairs $u_i,W-u_i$ with $W=H+u_k$.
For either square root $\theta$ of $\alpha$, multiplication by $\theta^{-W}$ gives the coefficients $p_i,\epsilon p_i$ at exponents $-b_i,b_i$ respectively.
All these coefficients are nonzero rationals and the $b_i=W-2u_i$ are distinct with minimum $H-u_k>0$.
This works for odd and even $W$.
On zero-sum rows the dot product with $b$ is $-2$ times that with $u$, so the integral kernels and sup norms agree exactly.

The number $\theta$ has infinite order, $2h(\theta)=h(\alpha)$ by the local formula, and its rational degree is at most twice that of $\alpha$.
Thus $0<\mu(\theta)\le\mu$.
Restricting the minimum for $D(\theta)$ to even powers gives $D(\theta)\le D(\alpha)$.
For every $q\ge1$ the inclusion $\mathcal A(\alpha^q)\subseteq\mathcal A(\theta^q)$ gives the opposite inequality after taking minima.
The positive span is $2u_k$, so its product with $h(\theta)$ is at most $wh(\alpha)=o(\log D(\theta))$.
The fixed $k$ lies between $4$ and $\lfloor s/2\rfloor$ and $\lambda(b)\to\infty$ since $\lambda(b)>j$.
C901 v633 (1) therefore gives eventual independence of all $2k$ signed powers in (2) there, contradicting (4) of v634 for either sign.
The implication allows an arbitrary common divisor and arbitrarily slow divergence of the affine minimum.

### Simultaneous rows and the example

For a fixed relation on $S$, the occupied first parts are intersections of its support with nested prefixes of $S$.
The occupied second parts are intersections with nested suffixes.
When admissible cuts exist, apply (1) at the shortest admissible prefix for the first row and at the shortest admissible suffix for the second.
The cuts may differ.
Extending by zero to $S$ preserves both equations, nonvanishing and the norm, and each row stays supported on its designated side of every cut.
The same extension from $T_i$ to $S_i$ shows that $\lambda(S_i)>B_s$ excludes dependence, as does $|S_i|\le3$.

For $N\ge2$ the six offsets in the second interval are distinct and include $M-S_1=\{0,N^2,M-1,M\}$ and the progression $0,1,2$.
The intervals are disjoint for $H>M$, and $M$ is odd, so even $H$ gives a half integer center.
The proposed row sums to zero and has moment $-1-N(N+1)+M=0$.
At norm at most $N-1$ the two smaller positive positions contribute at most $(N-1)(N+2)=M-3$ in absolute value, forcing the coefficient of $M$ to vanish.
Then the term at $1$ cannot cancel a nonzero multiple of $N+1$, so both coefficients vanish and the sum condition forces the coefficient at zero to vanish.
Thus $\lambda(S_1)=N$.
For $N=\lfloor\sqrt D\rfloor$ one has $N\to\infty$ and $w=M\le3D$, hence $wh(\alpha)\le3\mu$ since $D$ is at most the rational degree.
The thresholds for $s=10$ hold eventually with $N>B_{10}$ independently of $H$.

### Input decisions and source limits

I matched the mathematical bodies through the final newline before the assessment histories of C901 v632 and v633 and C944 v6 and v26 to the SHA-256 values in R2415, R2417, R2359 and R2413 respectively.
I checked the selected decisions and used these findings only for the indicated interfaces.
R2415 assumes the three-pair implication and half integer extension of v631.
R2414 covers both, and the current v631 body matches the clarified digest in R2415.
The qualification about rational scaling concerns a factor consequence outside this use.
R2359 covers the span deduction given the separately reviewed ramification, width and plane estimates.
I used the inverse-pair theorem as reviewed in R2417 and checked the substitution at $\theta$ directly.
The triangle in v632 motivates the lattice argument in v634, whose higher-dimensional primality proof I checked separately.

I found the local source identifications adequate for these uses.
Smy08, arXiv math/0701397v2, identifies the absolute height with the total logarithmic measure, including the leading coefficient, divided by the rational degree.
Smy71, printed p. 169, supplies reciprocity under the strict multiplicative threshold.
Hun74, Theorem III.6.15, printed pp. 164–165, covers the primitive monic polynomial over a unique factorization domain, and v634 includes the needed argument.

I matched Ope26u U001 to the digest in R1994 and ND26 U001, Ser26 U001 and R2334 v1 to the digests in R2337.
The arithmetic Jacobian inequality (J) is accepted upstream at statement and applicability depth.
The external comparison of the final theorem supplies no separate challenge comparison for (J).
For Nguyen-Dang, Hexagon 2612.05226v1, Theorem 2.1, R2337 checks a sufficient covering estimate independently of the sharper attribution left unchecked there.
The two Witt steps at Ser26 revision `6b1a33c1a32933e35fb9584b09ac00f74f4eea16` rely on the mathematical transcription, correspondence of the export to the release, the reported build and external kernel checks with their trusted foundations.
The intermediate declarations lie outside the direct challenge targets and the reference traversal in J218 performs no type checking.
I used the local evidence without reopening the original publications, repeating the transitive proof reviews or running formal checks.
The constants remain nonexplicit and the argument gives no sufficiency criterion for dependence or conclusion for unrestricted widths.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C901 v634 origin](../../claims/Yin_C_G0901_v634.md#origin) | I checked the proposed passage from a triangle to a simplex and the role of the occupied support. |
| [Finding](#finding) | [C901 v634 statement](../../claims/Yin_C_G0901_v634.md#statement) | I checked both bounds, the quantifiers over relations and cuts, the constants and the independence criterion. |
| [Finding](#finding) | [Occupied positions](../../claims/Yin_C_G0901_v634.md#reduction) | I checked the sequence of violations, zero coefficients, both width comparisons and the cancellation of the translation. |
| [Finding](#finding) | [Simplex](../../claims/Yin_C_G0901_v634.md#lift) | I checked the fixed partition, evaluation maps, coefficients and exclusion of every fixed affine row. |
| [Finding](#finding) | [Primality](../../claims/Yin_C_G0901_v634.md#prime) | I checked splitting, simple divisibility, monic reduction and localization for all $k\ge3$. |
| [Finding](#finding) | [Orientations](../../claims/Yin_C_G0901_v634.md#copies) | I checked both possible divisors, the scalar sign, the specialized shifts and exclusion of translation. |
| [Finding](#finding) | [Center and witnesses](../../claims/Yin_C_G0901_v634.md#center) | I checked the doubled positions, heights, power fields, application of v633 and simultaneous choice of both rows. |
| [Finding](#finding) | [Ten positions](../../claims/Yin_C_G0901_v634.md#example) | I checked distinctness, reflection, parity, the exact minimum and uniformity in $H$. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0901_v634.md#limits) | I checked the minimum number of occupied positions for the use of v633 and the inherited source limits. |
| [Finding](#finding) | [C944 v6 span](../../claims/Yin_C_G0944_v6.md#statement) | I used the first bound of (1) with term bound $s^2$ and coefficient ratio degree one. |
| [Finding](#finding) | [C944 v6 compression](../../claims/Yin_C_G0944_v6.md#compression) | I checked the divergence of the minimum power degree along the violating sequence. |
| [Finding](#finding) | [C944 v6 decision](../../claims/Yin_C_G0944_v6.md#decision-relations-over-the-abelian-closure) | I checked the adopted scope of the span and compression estimates. |
| [Finding](#finding) | [R2359 v1](Yin_R_G2359_v1.md#finding) | I checked the independent coverage of the lower bound and its reliance on the separate input estimates. |
| [Finding](#finding) | [C901 v632 statement](../../claims/Yin_C_G0901_v632.md#statement) | I applied (1) to the two nonempty occupied sets with the original term bound. |
| [Finding](#finding) | [C901 v632 reversal](../../claims/Yin_C_G0901_v632.md#reversal) | I checked reciprocity, relabelling and the product argument without a size restriction on either side. |
| [Finding](#finding) | [C901 v632 differences](../../claims/Yin_C_G0901_v632.md#differences) | I used the construction through (6) for arbitrary fixed sizes with all repetitions retained. |
| [Finding](#finding) | [C901 v632 triangle](../../claims/Yin_C_G0901_v632.md#triangle) | I compared the two-dimensional argument with the new proof in the full lattice. |
| [Finding](#finding) | [C901 v632 decision](../../claims/Yin_C_G0901_v632.md#decision-two-ordered-intervals) | I checked the selection of (1) and the resolution of the three-pair premise. |
| [Finding](#finding) | [R2415 v1](Yin_R_G2415_v1.md#finding) | I checked its conditional coverage and its comparison of the two v631 bodies. |
| [Finding](#finding) | [C901 v631 statement](../../claims/Yin_C_G0901_v631.md#statement) | I identified the three-pair implication (1) required by v632. |
| [Finding](#finding) | [C901 v631 extension](../../claims/Yin_C_G0901_v631.md#extension) | I checked the half integer formulation used in the three-pair case. |
| [Finding](#finding) | [C901 v631 decision](../../claims/Yin_C_G0901_v631.md#decision-a-uniform-width-for-three-pairs) | I checked the adopted implications and the scope of the primitive normalization. |
| [Finding](#finding) | [R2414 v1](Yin_R_G2414_v1.md#finding) | I checked that the factor qualification leaves both uses in v632 intact. |
| [Finding](#finding) | [C944 v26 Laurent rings](../../claims/Yin_C_G0944_v26.md#newton) | I checked unique factorization and the unit calculation after choosing a basis of each free lattice. |
| [Finding](#finding) | [C944 v26 decision](../../claims/Yin_C_G0944_v26.md#decision-the-exceptional-binomial) | I checked the selection of the Laurent product argument. |
| [Finding](#finding) | [R2413 v1](Yin_R_G2413_v1.md#finding) | I checked the coverage of the unit and factorization arguments over the complex numbers. |
| [Finding](#finding) | [C901 v633 statement](../../claims/Yin_C_G0901_v633.md#statement) | I checked (1)–(3) for the fixed number of positive doubled distances with unrestricted gcd. |
| [Finding](#finding) | [C901 v633 quantifiers](../../claims/Yin_C_G0901_v633.md#comparison) | I checked the equivalence between the sequential implication and the constant thresholds. |
| [Finding](#finding) | [C901 v633 limits](../../claims/Yin_C_G0901_v633.md#scope) | I checked the span restriction and which upstream estimates carry source qualifications. |
| [Finding](#finding) | [C901 v633 decision](../../claims/Yin_C_G0901_v633.md#decision-no-bounded-affine-relation) | I checked the selection of eventual independence under divergence of the affine minimum. |
| [Finding](#finding) | [R2417 v1](Yin_R_G2417_v1.md#finding) | I checked coverage of the fixed-rank implication, signed sublists and source qualifications. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the root formula, positive measure for nontorsion inputs and local weights under extension. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the reciprocal polynomial conclusion for the monic irreducible minimum. |
| [Finding](#finding) | [Hun74 criterion](../literature/Hun74/readme.md#eisenstein) | I checked the attribution and the hypotheses of Theorem III.6.15 in the Laurent coefficient ring. |
| [Finding](#finding) | [Ope26u U001 inequality](../literature/Ope26u/Yin_U001.md#jacobian) | I identified the varying-field statement (J) and its quantifiers over assignments of places. |
| [Finding](#finding) | [Ope26u U001 evidence](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | I checked the scope of the comparison of the final theorem. |
| [Finding](#finding) | [R1994 v1](Yin_R_G1994_v1.md#finding) | I checked the fixed evidence for the statement and use of (J). |
| [Finding](#finding) | [ND26 U001 statement](../literature/ND26/Yin_U001.md#nd26-u001) | I checked the normalization and range of the asymmetric estimate in Theorem 2.1. |
| [Finding](#finding) | [ND26 U001 conclusion](../literature/ND26/Yin_U001.md#conclusion) | I checked the extent of acceptance of (2.1) given the two-step input. |
| [Finding](#finding) | [R2337 v1](Yin_R_G2337_v1.md#finding) | I checked the independent scope of the covering argument and the resulting uniform estimate. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#verification) | I checked the distinction between the release evidence, external checks and reference traversal. |
| [Finding](#finding) | [R2334 v1](Yin_R_G2334_v1.md#finding) | I checked the scope and trust assumptions of the two-step specialization. |
