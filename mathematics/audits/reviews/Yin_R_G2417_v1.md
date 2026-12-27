---
author: Yin
---

# Independent review of rational independence for clustered inverse pairs in C901 v633

## Finding

I found no mathematical gap in the implication from (1) to eventual independence of (2), its equivalence with (3), or the example in [C901 v633](../../claims/Yin_C_G0901_v633.md#statement) at the input scopes below.
I completed this intermediate review for Sheng Yin (Yin) at 2026-12-27T23:08 UTC as a delegated Codex reviewer in a fresh isolated context with no role in proof development.
I checked the entire 31,340-byte working candidate at SHA-256 `2500484C05BA4113C62D48753BC919909C588959ECF67E94C0021F94348F28A6`.
I formed my initial findings from the candidate and the mathematical bodies of its cited inputs with assessment histories withheld.
I then compared the fixed input decisions, earlier findings and local source evidence for the uses described below.
This finding covers the stated fixed-rank argument and makes no adoption or Task decision.

### Which powers can occur

For distinct positive positions the rows $b,\mathbf 1$ have rank two, so their integral kernel has positive rank for the indicated $s$.
In a fixed box on $u-1$ differences, subtracting two indices and appending the negative coordinate sum produces an affine row of norm at most $2w(u-1)$, extended by zeros at unused positions.
Thus distinct indices give distinct exponents eventually.
The span of any relation in this box is at most $2w(u-1)\Delta$.
Its coefficients have ratio degree one over $\mathcal A$, so C944 v6 (1) with at most $(2w+1)^{u-1}$ terms contradicts (1) of v633.
The eventual bound can depend on the box, and the finitely many choices of sublist and base cause no loss.

On a minimally dependent signed sublist, cancellation in two independent rational relations would leave a smaller dependence.
The primitive relation therefore spans the rational kernel.
The signed exponents are distinct and C901 v625 (1) on $\alpha$ forces at least six occupied indices.
Both extreme coefficients of the primitive minimum have absolute value below two eventually, so $\alpha$ is a unit.
Smyth's theorem on p. 169 of Smy71 applies since $\alpha$ is nonzero, nontorsion and $\exp\mu$ is eventually below the real root greater than one of $X^3-X-1$.
Reciprocity transports the rational equation to $\alpha^{-1}$.
Multiplying the two equalities for $P$ in terms of $Q$ and comparing the distinct nonconstant monomials $x_i/x_j$ in (4) gives (5).
The ordered differences are distinct already as indices because deleting one coordinate is injective on the sum-zero lattice.
At least one side has three occupied positions.
There the three ratios are defined, have pairwise products one and hence equal one common sign.
Fixing one of the three positions in (5) propagates the sign and the zeros to every other position.
Swapping the two sides preserves this conclusion since $\epsilon^{-1}=\epsilon$.

The surviving $a_i$ still have joint gcd one.
In a relation $D_v=0$ the two ratios of the new coefficients to the old ones at pair $i$ would be $v_i$ and $-v_i$.
The one-dimensional kernel forces both to be the same scalar at all positions, giving $v=0$.
This proves simplicity, nonvanishing of $U$ and nonvanishing for the later integral column, for either sign.

### Size and the field used for the different

The signed differences are divisible by $G$ and include $2Gn_i$, giving $g_0/G\in\{1,2\}$.
Translation gives a polynomial of degree $W/g_0$ at $\alpha^{g_0}$, whose rational degree is at least $D$.
The primitive coefficient height is $L$, and minimal dependence excludes every nonempty proper zero subsum.
C944 v6 and v7 therefore give (6) on the original powers, with $N\le W/g_0\le2N$ and $N\ge D/2$.
The selected positive positions have span at most $\Delta$, so $1-n_i/N\le2\Delta h(\alpha)/(Wh(\alpha))=o(1)$.

Evaluation in the power basis followed by the invertible conjugate Vandermonde preserves rank $t-1$.
The two extreme powers in each translated row give projective height $Wh(\alpha)$, so the maximal minors cost at most $(t-1)Wh(\alpha)+\log((t-1)!)$.
For a gap $m_0$, the nonzero upper sum divided by its first power is integral.
Using the opposite sum when the conjugate modulus exceeds one bounds its absolute norm by $(tH)^{[\mathbb Q(\alpha):\mathbb Q]}\exp(-m_0\mu)$.
The norm is at least one, and summing the gap bounds proves (7) with $Wh(\alpha)=2Nh(\beta)$.

Over $\mathbb Q(z)$ the basis of length $l$ separates the residue classes even for negative powers since $z$ is invertible.
Only one class occurs, so $l\mid g_0\mid2G$ and $l'=l/\gcd(l,2)$ divides $G$.
The two power equations bound the successive relative degrees by $l/l'$ and $l'$, with product exactly $l$.
It follows that $d'h(z')=\mu$ and $K\subseteq\mathbb Q(z')$, with $D\le d\le d'\ll D(\log D)^4$.
Consequently $N=d^{1+o(1)}$, $\log d=O(L)$ and $L=d^{o(1)}$.
The discriminant tower formula gives $\delta_K\le\delta_{\mathbb Q(z')}$.
Squaring the embedding determinant of the integral power basis of the order generated by $z'$ includes the square of its index in the full ring of integers.
Hadamard's inequality thus gives the upper bound $\log d'+2(d'-1)h(z')$ on the logarithm of the root discriminant.
The excess over $\log N$ is at most $O(1+\log\log D)+2\mu=o(L)$.
This avoids any assumption that $d h(\beta)=\mu$.

### Integer content and the two possible numerators

The bases $x_i=\beta^{n_i-n_r}$ are exactly the selected differences in (4) and have heights $o(L)$.
The simple unit root, clustering, $l\mid2G$, primitivity and $Nh(\beta)=O(L)$ meet C901 v629 (1)–(2).
Its $Q$ equals $Q_n$ coefficient by coefficient.
At a prime of $K$ with different exponent $a$, index $e$ and residue degree $f_0$, the $ef_0$ embeddings contribute $a/e$ each to the sum of normalized different valuations.
Summing the deficiency estimate (A) there gives (10) with the full $v_p(C)$ on the lower side and each prime divisor counted once in $\delta(C)$.
The estimate allows exceptional embeddings.

For $y=\beta^{n_r}$ the equation gives $y^2=-\epsilon B/A$, $U=2Ay$ and $D_v=yQ_v/B$ at the base point.
Independence in fixed boxes permits the divisions.
For odd $k$ the numerators over $Q_n$ in C944 v25 (6) are, up to sign, $2^k(AB)^{(k+1)/2}$ and $4^k(AB)^{(k+1)/2}Q_v^k$.
The linear form $A$ and its image $B$ under inversion are irreducible and nonassociate since their opposite support simplices in dimension at least two are not translates.
Distinct weights exclude $A\mid P_n$, so reducing $Q_n$ modulo $A$ and then using inversion gives $\gcd(AB,Q_n)=1$.
The constant coefficient of $Q_n$ is $2\sum_i n_i a_i^2$, which is at least $NH^2$ eventually.
For either numerator $M_0$, reduction modulo each prime gives content $2^k$ or $4^k(C')^k$ by primitivity and multiplicativity.
In $qQ_n Z-JM_0$ the content is $\gcd(qC,J\operatorname{cont}M_0)$.
Every prime dividing $q$ is prime to $2C'J$ and every other prime costs at most its order in $C$.
The content equals $C$ when $C\mid J$.
After a common monomial shift making each minimum exponent zero, coprimality gives an irreducible equation linear in $Z$ of bounded partial degrees.
For fixed $k$, the quotient has height $O(L)$ by the size bounds and (4) excludes every bounded-degree rational equation on the base.
C944 v8 (2) therefore bounds the projective coefficient height by the height of the quotient plus $o(L)$, as used in v25 to give (11).

### Common factors and the three-pair split

Multiplying the diagonal LLL82 bounds (1.7) gives the length product bound with a constant depending only on rank.
Reordering preserves that product.
The primitive row lattice has covolume $\|n\|_2$, so the normalized rows have volume bounded below and bounded dual lengths.
The adjusted inverse column satisfies $v=cn+k_1/\ell$ with $|c|\le1$ and $\|v\|_2\ll_r N$.
Its pairing with $t_1$ proves independence from $n$.
The off-diagonal coefficients determine all pair sums $v_i+v_j$, which determine $v$ for $r\ge3$.
Thus $Q_v$ is nonzero and cannot be proportional to $Q_n$.

For $r\ge4$ I checked the factor test of C944 v26 on this column.
Primitive edges and the row triangles, column triangles and four-index cycles force the two nonpoint summands of the Newton polytope to be translates of opposite simplices.
The resulting product of forms would give a rank-one array on two rows and two disjoint columns, contradicting the nonzero minor $(n_i-n_k)(n_l-n_j)$.
The support inclusion for $Q_v$ would force a Laurent quotient by $Q_n$ to be constant.
Thus the gcd is a unit even when individual entries or pair sums of $v$ vanish.

For $r=3$ the inversion-invariant gcd has centrally symmetric Newton polygon.
The hexagon decomposition leaves a segment or a parallelogram for a proper nonunit gcd.
In the latter case the two quotients lie on one primitive segment and inversion invariance of their ratio forces proportionality.
For a segment, the two opposite coefficients after restriction to $X_i/X_j=\tau$ force $\tau=\tau^{-1}$ by positivity of $n_i+n_k$.
Substituting $X_i/X_j=-\sigma$ in the two forms then forces the primitive perpendicular row to be $\pm(a_i,-\sigma a_j,a_i-\sigma a_j)$ in the corresponding order, with $|a_i-\sigma a_j|=|a_k|$.
Its norm would be $H$.
Unimodularity makes $t_2$ a primitive generator of this line, excluding the exception when $\ell_2<H$.
Then $\ell\ge\sqrt N$ and C944 v24 (17) applies with $U^2D_v$.

If $\ell_2\ge H$, including equality, a nonzero row $w=\sum_j m_jt_j$ perpendicular to $n$ has $|w\cdot k_j|=|m_j|\ell_j\ge\ell_2$ for some $j$.
Thus $\|w\|_\infty\gg H$ and $\log d=O(L)$ yields the required fixed positive power of $d$ after decreasing the exponent.
The two expressions for $U_\gamma$ give decay with exponent at least $N/2$ at every complex embedding.
C944 v24 (2) then applies with the bounded direction $\mathbf1$ and $C'=1$.
These branches prove the three-pair step directly without invoking the conclusion of C901 v631.

### One section in every higher fixed rank

The retained rows form a saturated lattice and their normalized volume is at least that of the full row family.
Their integral orthogonal complement has rank two and equal covolume by duality of primitive wedges.
It has basis $n,v$ up to ordering, so $T,S$ are characters and $S=Z^{t_1}$.
The lengths $P_1,P_2$ of a reduced basis satisfy $P_1P_2\asymp_r M=N/\ell$.
Only the omitted row needs the bound $\ell\ge N^{1/(r-1)}$.
The terms stay distinct on $S=1$ and the binomial determinant at the signed nodes gives $2\le j_z\le t-1$.
Since $A_z\ne0$, the local graph has $S-S_z$ of order $j_z$ and its derivative has order $j_z-1$, giving isolation.

In each projection of C944 v24 (4), a common component avoids the isolated points.
After extracting the common divisor, the Sylvester image at a fiber with $m$ such points vanishes at $m$ distinct coordinates there.
At least one coprime quotient survives specialization, so $m$ is at most the generic rank and the rank drops by at least $m$.
A nonzero maximal rank minor therefore counts the fiber with multiplicity at least $m$, also over a completion.
The minor has degree $O_r(P_1P_2)$ and log coefficient sum $O_r(P_2\mathcal L)$ for the first projection, with indices reversed for the second.
The two height sums acquire the respective factors $P_1,P_2$ on passing to characters.
The bounded monomial basis in C944 v1 gives these same factors in the discriminant estimate, with the finite fractional ideal term accounting for denominators.
Orbit size is $[E_z:\mathbb Q]\ll_r M$, and the coefficients for $A_z,L_z$ cost $O_r(\mathcal L)$ in logarithmic size.
This proves (13) with no extra power of the longer basis length.

For $S_z\ne1$, the height of the character costs at most $\ell\sum_i h(z_i)$ and each prime where it is a nonunit occurs in some coordinate.
Thus the radical costs at most $2\sum_i h(z_i)$.
Applying ND26 Theorem 2.1 to $S_z\in E_z^\times$ gives (14), including the multiplier $B_*^{32^{18}}$ on the discriminant term.
Indeed $N/B_*\le d/\log d$, $B_*=d^{o(1)}$ and $M\le d^{1-1/(r-1)+o(1)}$, so every fixed power of $B_*$ and $\log d$ fits this saving.
Small primes cost $O_r(1)$ per point, ramified primes cost at most $\delta_{E_z}$ and the remaining exclusions cost at most twice the indicated heights.
The total is $O_r(M\mathcal L)=o(dL)$, including the case of no critical points.

### Finite valuations

Write $b=\omega((W_0)_\gamma)$ and $a=(D_v)_\gamma$ in the one-section case.
The inequality $(x+\omega(q))_+-\omega(q)\le x_+$ gives (15) since summing $\omega(q)$ over primes and embeddings gives $d\log q$.
At every finite place $0\le\omega(a)\le b$ because $W_0=U^2D_v$ and $U$ is integral.
This covers arbitrarily positive valuations of either factor, including at primes of $J$ or $q$.

In the scaled graph the higher terms acquire factors $a^{2i+j-2}$ for $i+j\ge2$.
The linear part is $R_\gamma w+y$, so the integral recursion gives $\phi'(0)=-aR_\gamma\ne0$ and the rescaled transverse derivative stays a unit in the open disc.
Primitivity and the integral binomial adjugate give a nonconstant coefficient below order $t$ of valuation at most $\omega(V)$ before scaling.
Factoring the difference of the two graph evaluations by $\phi$ gives an integral quotient.
Scaling and differentiation therefore cost at most $2(t-1)\omega(a)+\omega(t!)$ more.
With $E=b+\omega(V)$ the bound is $2tE$.
C940 v1 (3) applies with $\lambda=1$, $C_\lambda=0$ and $\Lambda=2t+2$.
Since $\omega(J)+kb\ge M_f E$, the positive part is bounded by the stated zero sum with multiplicity at most $t-2$, also when $E=0$ by increasing closed discs.

At a counted zero, implicit differentiation gives $\partial_nF(z)=0$ and $\omega(A_z)=\omega(a)$.
The displacement has $\omega(\gamma/T_z-1)=2\omega(a)+\omega(w)\ge\omega(w)$.
For $S_z\ne1$ the increment $S_z^{-1}-1$ has valuation at least $\omega(w)>\omega(a)$.
The linear term therefore gives exactly $\omega(f(T_z))=\omega(A_z)+\omega(S_z-1)$.
At a good first order, the constant has valuation $\log p$ and the reduction has order $j_z$.
Unramifiedness gives valuation at least $\log p$ below this order.
Balancing the two lowest terms gives displacement valuation $(\log p)/j_z$.
As $p>t$, differentiation makes the term of order $j_z$ strictly dominant and $\omega(R_\gamma)=(1-1/j_z)\log p$.
Positivity excludes $p\mid J$ and the value group of $K$ gives $j_z\mid e$.
Removing the embedding once costs at most $(1-1/e)\log p$.
Over a prime the cost is at most $(e-1)f_0\log p$, bounded by its different contribution even with wild ramification.

For each remaining group, clearing the Laurent power and translating at the unit $T_z$ preserve Gauss norm one.
When $S_z=1$ the central zero can be removed since simplicity excludes $\gamma=T_z$, leaving the valuation of $L_z$.
Otherwise the constant has the valuation just computed.
Distinct images of $\beta$ give distinct root displacements in the group, each counted at most $t-2$ times.
Gauss norm multiplicativity bounds the sum by the constant valuation times that multiplicity.
A remaining order $j>0$ costs at most $2(j-1)_+$ plus one at a bad prime.
The $e_{\mathfrak p}f_{\mathfrak p}$ embeddings over a prime of $E_z$ turn the valuation into $j\log\mathrm N\mathfrak p$ in total.
Counting each point of the orbit cancels the normalizing degree in (13)–(14).
Thus the remaining cost is $o(dL)$ and the first orders use at most $d(\delta_K-\delta(J))$ with coefficient one.

### Complex places and the common scales

For either sign the decaying expression for $U_\gamma$ and $\|v\|_2\ll_r N$ give $|(W_0)_\gamma|\ll_r NH^3\exp(-(2n_*-N)s_\gamma)$.
Since $2n_*-N\ge N/2$ eventually, $Ns_\gamma$ is bounded by a constant times $\mathcal L+\log^-|(W_0)_\gamma|$.
Also $\log^-|(D_v)_\gamma|\le\log^-|(W_0)_\gamma|+2\log(2rH)$.
Either $|R_\gamma|\ge|(D_v)_\gamma|/2$ gives (16) directly or $k_1=\ell(v-cn)$ gives a transverse derivative of modulus at least $\ell |(D_v)_\gamma|/2$.

In the latter case the bounded frequencies and normalized Vandermonde give a coefficient of order between one and $t-1$ of size at least $\exp(-O_r(E))$ in the restriction to $w=0$.
Along the implicit graph the transverse derivative of the defining function is bounded away from zero by $\exp(-O_r(E))$ on a disc of radius $\exp(-O_r(E))$.
Factoring the restriction by the graph function and using Cauchy's estimates transfers a lower bound of this form to a coefficient of its derivative through order $t-2$.
At radius $\varrho=\exp(-C_2E)$ the normalized tail on the doubled disc is $O_r(\exp(O_r(E))\varrho)$.
Compactness of the normalized truncations gives a circle between the two radii with a uniform lower modulus bound for the truncation.
Rouché and Jensen give at most $t-2$ zeros and (16), since shrinking the zero sum costs at most $(t-2)\log 2$.

At such a zero $\partial_{k_1}F(z)=\ell A_z\ne0$.
Writing $\xi=\ell w$ gives $S_z=\exp(\xi)$ and $T_z=\gamma\exp(u/N-c\xi)$.
Both $|\xi|$ and $|\gamma/T_z-1|$ are $O_r(N\exp(O_r(E))|u|)$.
The Taylor remainder relative to $|\xi A_z|$ for $S_z\ne1$ is $O_r(N^3\exp(O_r(E))|\xi|)$.
Since $E\ge1+\log N$, one fixed enlargement of $C_2$ ensures the quarter bound and the comparison with radius $N^{-2}$.
The center is nonzero for $S_z\ne1$ by the resulting lower bound and after division by the central power for $S_z=1$ by $L_z\ne0$.
The Laurent expressions are holomorphic near the closed disc since $N^{-2}<1$ eventually.
The boundary perturbations cost bounded factors because $N|\xi|=o(1)$ and $N|Y|=1/N$.
Jensen counts each distinct displacement, with boundary zeros contributing zero.
The factor $t-2$ covers repetitions for one embedding.
Summing the boundary and center costs over orbits uses (13) for the coordinates and coefficients and (14) for the negative logarithms of $|S_z-1|$.
This gives $\sum_\gamma Z_\gamma=o(dL)$.

Fix the graph constants first and then an admissible odd $k$.
With $J_0=2CC'$ the construction in v633 gives $J_0\mid J$, $q\equiv1\bmod J$ and $\log(Jq)=O(L)$ since $\log V=O_r(1+\log N)$.
The term $-\log(q/J)$ absorbs $(kC_0+C_1)\mathcal L$ and the coefficient $C_1-k$ of the negative logarithm is nonpositive.
This proves (12) in higher rank and the three-pair branches allow the same prescribed divisor.
Using $C\mid J$ in (10) gives $\delta(J)\ge\log C-o(L)$.
The two bounds on the same quotient now force $2L\le o(L)$, contradicting $L\to\infty$.

### Quantifiers and example

Failure for every triple of constants would give dependent examples with $\mu<1/j$, $\Delta h(\alpha)\le(\log D)/j$ and $\lambda(b)>j$.
Compression gives $D\to\infty$, so these examples satisfy (1).
The converse follows by eventual satisfaction of any fixed triple in (3).
The conditions in (3) already exclude $D=1$ because $\Delta h(\alpha)>0$.

In the example the first two positions are consecutive and the indicated row has sum zero, dot product zero and norm $u$.
If every entry of an affine row has magnitude below $u$, reducing the offset equation modulo $u$ forces $w_2=0$.
Successive divisions by $u$ and reductions give $w_3=\cdots=w_s=0$, and the sum condition then gives $w_1=0$.
Thus $\lambda(b)=u$ and the homogeneous minimum is at most $u$, below every fixed positive power of $\max b_i\ge2^u$ eventually.
For $u=\lfloor\log D\rfloor$ the span is $u^{s-2}$ and $h(\alpha)\le\mu/D$, giving (1) on the hypothetical sequence.
The example assumes a shrinking sequence and addresses only the indicated positions.
Bounded affine relations, larger spans and the unrestricted gap are outside this conclusion.

### Source evidence and limits

I found the direct source identifications adequate for these uses.
Den09 supplies the total logarithmic measure including the leading coefficient, and Smy08 supplies division by the rational degree for absolute height.
The different bound uses Con26g (4.12) and Theorem 4.8, and the centered Jensen formula uses Hay59 (1.2) with the boundary convention in its inspection.
I checked the selected proved decisions and matched the mathematical prefixes through their final newline against the reviewer hashes for C901 v625 and v629, C940 v1, C944 v1, v2, v4 through v8 and v24 through v26, and C933 v53.
I used these reviews for the unchanged inputs at the scopes bound below.
In particular R2359 covers the synthesis in C944 v6 given its separately reviewed relative ramification, factor width and varying-field plane estimates.
The compression uses the AD07 rational-base bound with its absolute constant.
For the upper span bound in v7, the fixed signed products are units and the degree cost in C933 v53 (2) is negligible at the violating power scale.
I accept the Ope26u Jacobian inequality at statement and applicability depth.
The external comparison of the final theorem supplies no separate challenge comparison for that declaration.

I matched ND26 U001, Ser26 U001 and R2334 v1 to R2337 v1, ND26 U002 to R2340 v1 and Ope26u U001 to R1994 v1 by SHA-256.
I accept Nguyen-Dang, Hexagon 2612.05226v1, Theorem 2.1 on p. 6 with the exponent on p. 10 at the recorded scope.
The sufficient covering estimate in the inspection avoids dependence on the sharper attribution left unchecked in R2337.
The two-step Witt specialization at Ser26 revision `6b1a33c1a32933e35fb9584b09ac00f74f4eea16` relies on the mathematical transcription, reported build and external kernel checks, their trusted foundations and faithful correspondence of the export to the release.
The intermediate declarations lie outside the direct challenge targets and the reference traversal in J218 supplies no type check.
I used local evidence without reopening the original publications, rechecking every transitive proof or running a proof assistant.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C901 v633 · origin](../../claims/Yin_C_G0901_v633.md#origin) | I checked the roles of the earlier selection and numerator arguments. |
| [Finding](#finding) | [C901 v633 · statement](../../claims/Yin_C_G0901_v633.md#statement) | I checked (1)–(3) with fixed rank, natural logarithms and unrestricted common divisor. |
| [Finding](#finding) | [C901 v633 · boxes](../../claims/Yin_C_G0901_v633.md#boxes) | I checked the affine row, span, term count and order of the box quantifiers. |
| [Finding](#finding) | [C901 v633 · pairs](../../claims/Yin_C_G0901_v633.md#pairs) | I checked the minimal kernel, reciprocity, ordered differences, both signs and every integral derivative direction. |
| [Finding](#finding) | [C901 v633 · size](../../claims/Yin_C_G0901_v633.md#size) | I checked the signed gcd, both span bounds, clustering, minors and norms at successive gaps. |
| [Finding](#finding) | [C901 v633 · field](../../claims/Yin_C_G0901_v633.md#field) | I checked the residue classes, degree equalities, power height and normalized discriminant in (8)–(9). |
| [Finding](#finding) | [C901 v633 · content](../../claims/Yin_C_G0901_v633.md#content) | I checked (10)–(11) for the same field, Laurent polynomial and scales. |
| [Finding](#finding) | [C901 v633 · row](../../claims/Yin_C_G0901_v633.md#row) | I checked the dual column, coprimality, the equality case in the three-pair split and the quantifiers in (12). |
| [Finding](#finding) | [C901 v633 · section](../../claims/Yin_C_G0901_v633.md#section) | I checked the critical count, field heights, bad primes and the fixed-rank saving in (13)–(14). |
| [Finding](#finding) | [C901 v633 · finite](../../claims/Yin_C_G0901_v633.md#finite) | I checked (15), numerator valuations, derivative zeros, first orders and remaining orbit sums. |
| [Finding](#finding) | [C901 v633 · infinity](../../claims/Yin_C_G0901_v633.md#infinity) | I checked (16), the transverse derivative, common radius, center values and complex zero sum. |
| [Finding](#finding) | [C901 v633 · comparison](../../claims/Yin_C_G0901_v633.md#comparison) | I checked the order of the choices, both inequalities on one quotient, the contradiction and equivalence. |
| [Finding](#finding) | [C901 v633 · scope](../../claims/Yin_C_G0901_v633.md#scope) | I checked the example, the hypothetical sequence and the limits on rank, span and source evidence. |
| [Finding](#finding) | [C901 v630 · statement](../../claims/Yin_C_G0901_v630.md#statement) | I compared the earlier homogeneous separation hypothesis with the affine condition. |
| [Finding](#finding) | [C901 v631 · direction](../../claims/Yin_C_G0901_v631.md#direction) | I checked the motivation for the two choices of numerator only. |
| [Finding](#finding) | [Den09 U001 · mahler-measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the logarithm and leading coefficient in the one-variable formula. |
| [Finding](#finding) | [Den09 U001 · height-normalization-finding](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked the degree correction to the height convention. |
| [Finding](#finding) | [Smy08 U001 · smy08-height-normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimum and absolute local weights. |
| [Finding](#finding) | [C944 v6 · compression](../../claims/Yin_C_G0944_v6.md#compression) | I checked the unit tail, minimizing power, exact relative degree and bound on the abelian part. |
| [Finding](#finding) | [C944 v6 · statement](../../claims/Yin_C_G0944_v6.md#statement) | I applied both inequalities of (1) with fixed term counts and rational ratios. |
| [Finding](#finding) | [C901 v625 · statement](../../claims/Yin_C_G0901_v625.md#statement) | I used (1) on at most five distinct integral powers of the original number. |
| [Finding](#finding) | [Smy71 U001 · smy71-statement-and-conventions](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold for reciprocity of the monic minimum. |
| [Finding](#finding) | [C944 v7 · statement](../../claims/Yin_C_G0944_v7.md#statement) | I checked both upper bounds of (1) for the nondegenerate signed relation. |
| [Finding](#finding) | [C901 v630 · heights](../../claims/Yin_C_G0901_v630.md#heights) | I checked the minors and the gap argument on the new sublist. |
| [Finding](#finding) | [C901 v630 · field](../../claims/Yin_C_G0901_v630.md#field) | I checked the possible factor two at the intermediate power. |
| [Finding](#finding) | [C901 v622 · field](../../claims/Yin_C_G0901_v622.md#field) | I used the tower and determinant inequalities with the degree of the intermediate field. |
| [Finding](#finding) | [C901 v629 · statement](../../claims/Yin_C_G0901_v629.md#statement) | I checked (1)–(2) and the use of (A) and (3) at the full derivative content. |
| [Finding](#finding) | [C901 v629 · boxes](../../claims/Yin_C_G0901_v629.md#boxes) | I checked the fixed-box input to simultaneous truncated valuations. |
| [Finding](#finding) | [C901 v629 · total](../../claims/Yin_C_G0901_v629.md#total) | I verified the passage from embedding deficiencies to field discriminant exponents. |
| [Finding](#finding) | [C944 v25 · statement](../../claims/Yin_C_G0944_v25.md#statement) | I checked (2) for both numerators with fixed odd power and varying coprime scales. |
| [Finding](#finding) | [C944 v25 · algebra](../../claims/Yin_C_G0944_v25.md#algebra) | I checked the two signs in (6) and coprimality with the linear factors. |
| [Finding](#finding) | [C944 v25 · height](../../claims/Yin_C_G0944_v25.md#height) | I checked the equation content at primes dividing either scale and coefficient recovery. |
| [Finding](#finding) | [C944 v8 · statement](../../claims/Yin_C_G0944_v8.md#statement) | I checked the degree-one specialization of (2) over the rationals. |
| [Finding](#finding) | [C944 v24 · statement](../../claims/Yin_C_G0944_v24.md#statement) | I used (2) with the separation hypothesis only in the case $\ell_2\ge H$. |
| [Finding](#finding) | [C944 v24 · sections](../../claims/Yin_C_G0944_v24.md#sections) | I checked the adjusted column, integral characters, binomial determinant and isolation. |
| [Finding](#finding) | [LLL82 U001 · reduction](../literature/LLL82/Yin_U001.md#reduction) | I multiplied (1.7) on the diagonal before reordering the basis. |
| [Finding](#finding) | [C944 v26 · statement](../../claims/Yin_C_G0944_v26.md#statement) | I checked (2) and (4) for the actual integral dual column. |
| [Finding](#finding) | [C944 v26 · forms](../../claims/Yin_C_G0944_v26.md#forms) | I checked injectivity, the linear factors and support inclusion. |
| [Finding](#finding) | [C944 v26 · common](../../claims/Yin_C_G0944_v26.md#common) | I checked how inversion restricts the whole gcd when $r=3$. |
| [Finding](#finding) | [C944 v26 · binomial](../../claims/Yin_C_G0944_v26.md#binomial) | I checked that a common line would require a primitive perpendicular row of norm $H$. |
| [Finding](#finding) | [C944 v26 · higher](../../claims/Yin_C_G0944_v26.md#higher) | I checked the simplex decomposition and the four-index determinant obstruction. |
| [Finding](#finding) | [C944 v24 · one-plane](../../claims/Yin_C_G0944_v24.md#one-plane) | I checked (17) for three pairs and the specific steps adapted to higher rank. |
| [Finding](#finding) | [C944 v24 · pairs](../../claims/Yin_C_G0944_v24.md#pairs) | I checked the positive half-sum and decay at each complex conjugate. |
| [Finding](#finding) | [C944 v24 · fields](../../claims/Yin_C_G0944_v24.md#fields) | I checked the projection multiplicities and field estimate (4) on the chosen section. |
| [Finding](#finding) | [C944 v1 · lattice](../../claims/Yin_C_G0944_v1.md#lattice) | I checked primitive complementary wedges and covolume bounds. |
| [Finding](#finding) | [C944 v1 · fields](../../claims/Yin_C_G0944_v1.md#fields) | I checked the monomial spanning bounds and the fractional ideal term in (3). |
| [Finding](#finding) | [C944 v24 · excess](../../claims/Yin_C_G0944_v24.md#excess) | I checked the field dependence and the bad-prime and orbit sums in (5)–(6). |
| [Finding](#finding) | [ND26 U001 · nd26-u001](../literature/ND26/Yin_U001.md#nd26-u001) | I checked the domain, absolute constant and all parameter powers in Theorem 2.1. |
| [Finding](#finding) | [C944 v24 · places](../../claims/Yin_C_G0944_v24.md#places) | I checked the denominator subtraction and all embedding weights in (3). |
| [Finding](#finding) | [C944 v24 · finite](../../claims/Yin_C_G0944_v24.md#finite) | I checked the integral recursion and low coefficient bound with the fixed derivative. |
| [Finding](#finding) | [C940 v1 · statement](../../claims/Yin_C_G0940_v1.md#statement) | I checked the hypotheses, constants and multiplicity bound in (2)–(3). |
| [Finding](#finding) | [C940 v1 · application](../../claims/Yin_C_G0940_v1.md#application) | I checked exhaustion by closed discs when the error is zero. |
| [Finding](#finding) | [C944 v24 · first](../../claims/Yin_C_G0944_v24.md#first) | I checked (8)–(10) with the original field and one removal per embedding and prime. |
| [Finding](#finding) | [Con26g U001 · con26g-u001](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked the lower bound on different exponents and the discriminant norm. |
| [Finding](#finding) | [C944 v24 · groups](../../claims/Yin_C_G0944_v24.md#groups) | I checked (11) for both central values and distinct root displacements. |
| [Finding](#finding) | [C944 v24 · complex](../../claims/Yin_C_G0944_v24.md#complex) | I checked the derivative coefficient, contraction and zero count in (14)–(15). |
| [Finding](#finding) | [C944 v24 · discs](../../claims/Yin_C_G0944_v24.md#discs) | I checked (16) and summation at the same radius for each critical point. |
| [Finding](#finding) | [Hay59 U001 · hay59-u001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula including boundary zeros. |
| [Finding](#finding) | [C944 v24 · scales](../../claims/Yin_C_G0944_v24.md#scales) | I checked the simultaneous choice of both integers after the analytic constants. |
| [Finding](#finding) | [Ope26u U001 · jacobian-evidence](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | I retained the external comparison limits on the arithmetic Jacobian input. |
| [Finding](#finding) | [ND26 U001 · conclusion](../literature/ND26/Yin_U001.md#conclusion) | I checked the range and verification scope of the asymmetric estimate. |
| [Finding](#finding) | [Ser26 U001 · verification](../literature/Ser26/Yin_U001.md#verification) | I retained the release, export and external checker qualifications for the two Witt steps. |
| [Finding](#finding) | [AD07 U001 · rational-base](../literature/AD07/Yin_U001.md#rational-base) | I checked the absolute constant and abelian relative degree in the compression estimate. |
| [Finding](#finding) | [ND26 U003 · nd26-u003-discriminant-use](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | I checked the normalized tower identity used through C901 v622. |
| [Finding](#finding) | [ND26 U002 · nd26-u002-different](../literature/ND26/Yin_U002.md#nd26-u002-different) | I checked the primewise cost of ramification in the critical fields. |
| [Finding](#finding) | [ND26 U002 · nd26-u002-infinity](../literature/ND26/Yin_U002.md#nd26-u002-infinity) | I checked the local argument underlying the complex truncation and zero count. |
| [Finding](#finding) | [ND26 U001 · witt](../literature/ND26/Yin_U001.md#witt) | I checked the scope of the common point and valuation sets for the two tests. |
| [Finding](#finding) | [Ope26u U001 · jacobian](../literature/Ope26u/Yin_U001.md#jacobian) | I checked the varying-field cost and order of place selection in (J). |
| [Finding](#finding) | [C933 v53 · statement](../../claims/Yin_C_G0933_v53.md#statement) | I checked the unit specialization of (2) used by C944 v7. |
| [Finding](#finding) | [C944 v7 · units](../../claims/Yin_C_G0944_v7.md#units) | I checked the field degree and height scales for signed products of conjugates. |
| [Finding](#finding) | [C944 v6 · plane](../../claims/Yin_C_G0944_v6.md#plane) | I checked the separate inputs required by the width synthesis. |
| [Finding](#finding) | [C944 v5 · statement](../../claims/Yin_C_G0944_v5.md#statement) | I checked the primitive width and relative discriminant hypotheses of (2). |
| [Finding](#finding) | [C944 v4 · statement](../../claims/Yin_C_G0944_v4.md#statement) | I checked the geometric scope of the simultaneous width bound. |
| [Finding](#finding) | [C944 v2 · statement](../../claims/Yin_C_G0944_v2.md#statement) | I checked the degree implication with varying fields and small parent height. |
| [Finding](#finding) | [R2359 v1 · finding](Yin_R_G2359_v1.md#finding) | I used the independent synthesis of both lower bounds in C944 v6 at its stated input scope. |
| [Finding](#finding) | [R2358 v1 · finding](Yin_R_G2358_v1.md#finding) | I checked coverage of the relative ramification estimate in C944 v5. |
| [Finding](#finding) | [R2356 v1 · finding](Yin_R_G2356_v1.md#finding) | I checked coverage of the geometry and plane construction in C944 v4. |
| [Finding](#finding) | [R2353 v1 · finding](Yin_R_G2353_v1.md#finding) | I checked coverage of the degree estimate for the varying-field covers in C944 v2. |
| [Finding](#finding) | [R2365 v1 · finding](Yin_R_G2365_v1.md#finding) | I used the independent review of the two upper span bounds in C944 v7. |
| [Finding](#finding) | [R1994 v1 · finding](Yin_R_G1994_v1.md#finding) | I checked the coverage of C933 v53 (2) and the evidence boundary for (J). |
| [Finding](#finding) | [R2379 v1 · finding](Yin_R_G2379_v1.md#finding) | I used the review of the five-term rational implication in C901 v625. |
| [Finding](#finding) | [R2409 v1 · finding](Yin_R_G2409_v1.md#finding) | I checked the coverage of the content deficiency and discriminant bound in C901 v629. |
| [Finding](#finding) | [R2411 v1 · finding](Yin_R_G2411_v1.md#finding) | I checked coverage of both scaled lower bounds and their integer content in C944 v25. |
| [Finding](#finding) | [R2374 v1 · finding](Yin_R_G2374_v1.md#finding) | I checked coverage of the coefficient-height specialization in C944 v8. |
| [Finding](#finding) | [R2413 v1 · finding](Yin_R_G2413_v1.md#finding) | I compared the coprimality tests with their independent coverage in C944 v26. |
| [Finding](#finding) | [R2410 v1 · finding](Yin_R_G2410_v1.md#finding) | I checked the original hypotheses and coverage of (2) and (17) in C944 v24. |
| [Finding](#finding) | [R2355 v1 · finding](Yin_R_G2355_v1.md#finding) | I checked coverage of the lattice and bounded field basis calculations of C944 v1. |
| [Finding](#finding) | [R2336 v1 · finding](Yin_R_G2336_v1.md#finding) | I used the independent review of the closed-disc estimate in C940 v1. |
| [Finding](#finding) | [R2337 v1 · finding](Yin_R_G2337_v1.md#finding) | I checked the fixed review of ND26 Theorem 2.1 and its sufficient covering bound. |
| [Finding](#finding) | [R2334 v1 · finding](Yin_R_G2334_v1.md#finding) | I checked the fixed review of the two-step Witt specialization and its trust assumptions. |
| [Finding](#finding) | [R2340 v1 · finding](Yin_R_G2340_v1.md#finding) | I checked the recorded scope of the ND26 local method for the different and complex zeros. |
