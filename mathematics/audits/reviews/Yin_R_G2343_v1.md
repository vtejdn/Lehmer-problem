---
author: Yin
---

# Widths of labeled relations and prescribed residues at strict degree records

## Finding

I find both the width lemma (2) and the derivative obstruction (3) proved under their stated hypotheses.
I checked the entire working version of [C345 v1000](../../claims/Yin_C_G0345_v1000.md#statement) with SHA-256 `E50E130B7B14D1F1769AC28E3DA974BE75F5927404DBF0EA1436D4D1DC7394B9`.
The review time was 2026-12-27T17:27 UTC for Sheng Yin, the human record author.
I worked as a separate Codex reviewer in a fresh context and had no role in developing this proof.
I formed my initial findings from the candidate and the cited mathematical arguments before consulting fixed input decisions, earlier findings or source assessments.
I then compared the relevant interfaces with the recorded evidence.
This finding concerns the intermediate claim alone and makes no Task decision.

### Strict records, gaps and changes of coordinates

At bounded degree the coefficient bounds at multiplicative measure at most two give finiteness, so the strictly positive measures tending to zero force $d\to\infty$.
Additivity and strict decrease exclude a proper factorization and a zero root.
The nonzero constant term has modulus at most $e^\mu<2$ eventually, so $\alpha$ is a unit, and $\mu>0$ excludes torsion.
Smyth's threshold gives the stated reciprocity on the tail.
If $L=\mathbb Q(\alpha^n)$ is proper in $K$, each embedding of $L$ has $[K:L]$ extensions giving equal moduli for the images of $\alpha$.
Consequently the norm to $L$ has total logarithmic measure $\mu/[L:\mathbb Q(N_{K/L}\alpha)]>0$, contradicting the strict decrease even when the quotient equals $\mu$.
This verifies degree preservation simultaneously for all positive powers at each such record.
Inverting a power preserves its field.

For an integral relation the gap split keeps every label at a given exponent on the same side.
The translated upper block is a nonzero algebraic integer at $\alpha$ by minimality of the sublist.
The lower block gives the saving $|\gamma|^{-(b-a)}$ at each expanding conjugate and the upper block costs at most $M$ elsewhere.
The resulting norm bound gives (5) with at most $s-1$ gaps, including zero gaps when all exponents agree.
A partition of the short witness into minimal vanishing sublists has at least one summand with nonzero derivative.
Translation scales this derivative by a nonzero monomial value.
Thus (5) and Voutier give $n_p h_\alpha=O(1)$ and $n_p\le d^{1+o(1)}$.
This use of (5) places no size condition on the rational coefficients in (1).

On a subsequence contradicting (2), the translated column starts in fixed dimension with norm at most $d^{1+o(1)}$.
For each nonzero pair $(a,b)$ in the reduction of a primitive row, the columns formed from Bézout coefficients for $g=\gcd(a,b)$ and $(-b/g,a/g)$ have determinant one up to order.
Boundedly many such operations and inversion by cofactors cost only a factor of $(2+\|c\|_2)^{O(1)}$.
The inverse changes on the pairing rows preserve the pairings after the zero coordinate is deleted.
There are boundedly many deletions and the column stays nonzero since $n_p>0$.
In dimension at least two a zero lower limit of $\log\lambda_1/\log d$ would supply another subsequence with a $d^{o(1)}$ orthogonal, so termination gives a fixed positive $\delta$ in (7).
Any coordinate with $u_j\ne0$ generates $K$.
Dimension one would give a nonzero shifted equation of degree $d^{o(1)}$ for a number of degree $d$.

### Rational equations on the component

The chain rule in (8) gives a nonzero logarithmic partial at $x$.
This excludes a repeated vanishing factor and two distinct vanishing factors, so exactly one geometric component of $\mathcal F=0$ passes through $x$ and it is smooth there.
For (9), if $G$ vanishes at $x$ and restricts nontrivially to $V$, its rationality gives the same two properties at every conjugate point and corresponding component.
There are exactly $d$ distinct points even for imprimitive $u$.
The distinct components together have degree at most $\deg\mathcal F$ by factorization after monomial translation.
No height of $G$ enters this count.

I checked the section estimate directly.
On each integral projective closure a proper cut of degree $b$ is multiplication by a nonzero divisor in the homogeneous coordinate ring.
The Hilbert polynomial difference in the candidate gives degree $b\deg V_0$.
The minimal primes over the nonzero principal ideal have height one, so all surviving irreducible components of a positive-dimensional proper cut have dimension one less.
Their positive multiplicities bound the sum of reduced degrees, and removing boundary components only decreases that sum.
Thus the first cut by $G$ leaves dimension $r-2$ in the torus and total degree at most $d^{o(1)}$.

Completing a basis of the orthogonal lattice with a row pairing to one with $u_0$ gives covolume $\|u_0\|_2$ by the base times height formula.
Minkowski in its $(r-1)$-dimensional span gives (10).
The independent minimizing rows need only generate a finite-index sublattice.
In the completed coordinates the adjugate argument leaves finitely many disjoint translates of the one-dimensional torus.
All conjugates lie on the identity translate, where $\mathcal F(z^u)=R(z)$ has finitely many zeros.
Hence all are isolated even if other translates survive intact.
For a fixed pattern of dimension drops, summing degrees over children costs at most $\sqrt r\,\lambda_j$ at a drop and a factor of one otherwise.
At most $r-2$ drops occur, so the bounded number of patterns contributes at most a constant factor times $\prod_{j=2}^{r-1}\lambda_j$, with empty product one for $r=2$.
This gives $d\le d^{1-\delta+o(1)}$, the required contradiction.

### Tangent derivations, specialization and heights

Equation (9) lifts the rational relation to $V$ regardless of coefficient heights, including an identically zero collected polynomial.
The derivations kill $\mathcal F=fQ$ and preserve $(f)$ since $f$ is prime and $Q(x)\ne0$.
The chosen partial forces positive width of $f$ in $X_\kappa$.
Additivity of width gives independence of the other coordinates, and the equation makes $X_\kappa$ algebraic over them.
The diagonal values on this transcendence basis are nonzero in $E$.
Separability gives unique extension of derivations with assigned values on the basis.
An element transcendental over $k$ can itself be differentiated to one in a suitable basis, so the common constants are exactly $k$.

For a minimal dependence of size $a$, equality of consecutive word spans makes the earlier span stable under all derivations, by the product rule and inclusion of every ordered word.
In a pivot-normalized basis each derivative row lies in the span and has all pivots zero, hence vanishes.
The basis would then be constant and rank below $a-1$ would force two independent constant relations.
This proves the order bound $a-2$ without any commutation hypothesis.
The pivots enter only the rank argument in the function field.
The selected independent word rows themselves give signed minors $N_i\prod_{l\ne i}M_l$ proportional to the unique relation vector.
Dividing two of these identities gives the factor $M_i/M_j$ in (11), with every $N_i$ nonzero on $V$ as a function.

The recursion for the divided columns introduces only integer coefficients of size $d^{o(1)}$ and bounded products of the monomials $X^{a_j}$.
The number of terms stays bounded because the word lengths, support size and determinant orders do.
Degree after translation is $d^{o(1)}$, while the original products at $x$ have bounded height by (6).
This proves (12) without charging the height of any $M_i(x)$.
The selected minors have rational coefficients even when the component and the dependence are defined over larger fields.
A vanishing selected minor along a subsequence would contradict (9) on that subsequence.
Thus (11) specializes with nonzero denominators, including the two-label case with the identity row alone.

Specialization gives $\gamma=y\alpha^{e_j-e_i}\in K$.
The stabilizer of $V$ fixes the coefficient ratio by uniqueness of the constant relation on those labels.
The orbit of $\gamma$ therefore has size at most $\deg\mathcal F<d$ eventually, placing $\gamma$ in a proper subfield $K_0$ of $K$.
For $b=[K:K_0]$, the norm of $\alpha$ is a unit with measure at most $[K_0:\mathbb Q]b h_\alpha=\mu$ and degree below $d$.
Strictness forces zero measure and hence torsion.
Taking norms of (13) gives $b h(\gamma)\le b h(y)$, including negative exponent differences.
Consequently $|e_i-e_j|h_\alpha\le 2h(y)=o(\log d)$.

Elimination of one nonzero coefficient at a time decomposes every constant relation into minimal ones supported on its labels.
Restriction to a graph component therefore preserves a relation, and evaluation at $x$ would contradict minimality of (1) for any proper component.
This also covers coincident monomials, which already give two-label dependences.
A path between the extreme exponents has bounded length, so (14) proves (2).

### Rational matrices and the fixed factor

Translation multiplies each embedding row by a nonzero scalar and preserves its kernel.
Galois invariance of the full row space fixes the unique basis normalized on ordered independent columns.
Its entries are rational, including when some columns agree.
For rank $p'$ the local determinant bound sums to $\log(p'!)+p'Wh_\alpha$ with normalized place weights, since every conjugate has the same height.
Ratios cost at most twice this bound.
With boundedly many labels this gives finitely many matrices at bounded $Wh_\alpha$ and entry heights $o(\log d)$ at $Wh_\alpha=o(\log d)$.

Choose a rational subspace of minimum dimension containing infinitely many exponent columns of $B$ and retain those columns.
If a fixed nonzero row annihilated infinitely many of their lattice coordinate vectors $w$, its kernel would give a rational subspace of smaller dimension with the same property.
The finite choices of coefficient list, irreducible factor and support order justify the successive restrictions.
Reducing primitive Laurent factors modulo each prime proves the integrality of $B_0/J$ after clearing denominators and contents.
Specialization can only decrease its length, and the opposite shifts preserve $B=UF$.
Simplicity gives $U(\alpha)F'(\alpha)\ne0$.

For a fixed extra equation $G$, a shared geometric divisor would give a rational divisor by multiplying its distinct normalized conjugates.
The invariant quotients descend to $\mathbb Q$, contradicting $J\nmid G$.
Thus the common torus locus is empty in dimension one and otherwise has codimension at least two on every component.
After clearing denominators the fixed-system theorem gives only finitely many possible nonzero orthogonals to $w$, all eventually excluded.
Coordinate extrema add in a product, so a nonzero multiple of $J$ supported in the support of $J$ has constant multiplier.
The finitely many proper subsums are therefore eventually nonvanishing, giving $v_t h_\alpha=O(1)$ by (5).
An extra rational dependence recurring infinitely often would yield one fixed extra equation by finiteness of the normalized matrices and the fixed support order.
The common monomial shift cancels in evaluation, giving the contradiction that proves (16).

### The last homogeneous system

At a simple root the residue is $A(\alpha)/(\alpha B'(\alpha))$, and conjugacy propagates the equality.
Differentiating $UF$ at $\alpha$ removes the term with $U'$ and the exponent $v_0=0$ contributes nothing.
The remaining pair labels and numerator labels have nonzero integer coefficients even where their exponents coincide.
Since $v_t\le d^{1+o(1)}$ and $\log D=d^{o(1)}$, the logarithm of the total absolute labeled coefficient sum in (17) is at most $d^{o(1)}$.
Equations (4) and (5) give $W\le d^{1+o(1)}$ within each minimal sublist, independently of its location.
Using $B$ as the short simple witness gives $Wh_\alpha=o(\log d)$ simultaneously, since a failing sublist could be selected along a subsequence.

The matrix keeps the partition and exponents fixed and substitutes variables only for the coefficient factors $v_j,D$.
Its entries have height $o(\log d)$ by bounded sums with bounded integral multipliers.
For a rational kernel vector with $Z=0$, undoing each translation and summing gives $U(\alpha)\sum_{j=1}^t y_jf_j\alpha^{v_j}=0$.
By (16) the initial zero in $(0,y_1f_1,\ldots,y_tf_t)$ forces the proportionality scalar to vanish since $f_0\ne0$.
Thus the first $t$ columns are independent and the known vector with last coordinate $D$ gives exactly one kernel line.
Cramer's rule on an invertible $t$-row restriction gives the unique solution at $Z=1$ with $h(v_j/D)=o(\log d)$, since $t$ is bounded.

The least common denominator is $D/g$ by Bézout and is at most the product of the bounded number of reduced denominators, hence at most $d^{o(1)}$.
Now $D>d$ implies $g\ge d^{1-o(1)}$.
Dividing the exponents by $g$ keeps the terms distinct and the length unchanged.
The monic minimal polynomial of $\alpha^g$ has measure $g\mu$ by degree preservation, and its integral cofactor has nonnegative measure.
The circle bound gives $g\mu\le\log\ell(F)$, contradicting $g\mu>2g/\log^3(3d)\to\infty$.

### Source evidence and limits

I accepted the stated external results at the scope of the cited local source inspections and checked their hypotheses and normalization here.
I used the fixed-system consequence of AAS25 only for the fixed pair $J,G$ and compared its scope with the recorded untwisted BMZ07 theorem.
The Brownawell–Masser comparison concerns division by the functions and omitted columns.
The several-derivation argument and its specialization are proved in this candidate.
I checked the Vak25 edition note and the section calculation above.
The private original was outside the assignment, so the attribution to Exercise 18.6.J on page 520 remains unchecked against that text.
I did not re-audit the original source proofs or rely on earlier project verdicts to establish the new steps.

The obstruction covers integers $D>d$ with $\log D=d^{o(1)}$, including $2d+1$, for every fixed length budget and unrestricted degrees of $A,B$.
A bounded-length unreduced presentation may have a common factor divisible by $P$, so simplicity at $P$ needs separate justification.
The argument supplies no extension to larger logarithmic scales and no conclusion on the unrestricted gap.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Residue question](../../claims/Yin_C_G0345_v1000.md#origin) | I checked the simple-pole interpretation and distinguished the interpolation setting. |
| [Finding](#finding) | [Both assertions](../../claims/Yin_C_G0345_v1000.md#statement) | I checked the record assumptions, unrestricted rational heights, labeled repetitions and the quantifiers in (2) and (3). |
| [Finding](#finding) | [Integral gaps](../../claims/Yin_C_G0345_v1000.md#gaps) | I checked the norm at each gap and extraction of a simple vanishing sublist. |
| [Finding](#finding) | [Monomial coordinates](../../claims/Yin_C_G0345_v1000.md#coordinates) | I checked the bounded changes of basis, subsequence condition, field degree and smoothness. |
| [Finding](#finding) | [Rational equations](../../claims/Yin_C_G0345_v1000.md#cuts) | I checked the full orbit, proper and contained sections, isolation and the saving of one successive minimum. |
| [Finding](#finding) | [Tangent derivations](../../claims/Yin_C_G0345_v1000.md#derivations) | I checked descent to the geometric component, the transcendence basis and common constants. |
| [Finding](#finding) | [Divided minors](../../claims/Yin_C_G0345_v1000.md#minors) | I checked word rank, signed quotients, coefficient and height bounds and specialization. |
| [Finding](#finding) | [Coefficient field](../../claims/Yin_C_G0345_v1000.md#constants) | I checked the orbit bound, relative norm and connectivity for all labels. |
| [Finding](#finding) | [Rational matrices](../../claims/Yin_C_G0345_v1000.md#rows) | I checked pivot uniqueness and both regimes of the entry height estimate. |
| [Finding](#finding) | [Fixed factor](../../claims/Yin_C_G0345_v1000.md#factor) | I checked integral specialization, avoidance of fixed equations and uniqueness in (16). |
| [Finding](#finding) | [Exponent ratios](../../claims/Yin_C_G0345_v1000.md#matrix) | I checked the labeled partition, exact kernel, denominators and compressed polynomial contradiction. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0345_v1000.md#scope) | I checked the need for a simple denominator zero and the stated range of the obstruction. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, irreducibility, the unit property, reciprocity and preservation of power degrees. |
| [Finding](#finding) | [Power norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the embedding multiplicities in (17)–(19) as used for strict records. |
| [Finding](#finding) | [Smyth's theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the nonzero algebraic integer and strict multiplicative threshold used for reciprocity. |
| [Finding](#finding) | [Mahler measure and height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked natural logarithms, place weights, rational heights, zero measure and the circle formula. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 for the individual nontorsion root, the inverse height estimate and the final growth bound. |
| [Finding](#finding) | [Gap estimate](../../claims/Yin_C_G0345_v189.md#upper) | I checked the integral upper block argument and its extension to repeated labels. |
| [Finding](#finding) | [Vakil edition](../literature/Vak25/readme.md#edition) | I checked the draft date and page correspondence in the note only. |
| [Finding](#finding) | [Successive minima](../literature/Hen02/Yin_U001.md#minima) | I checked Theorem 1.3 for the unit ball in the real span of the orthogonal lattice. |
| [Finding](#finding) | [Curve comparison](../../claims/Yin_C_G0345_v868.md#degrees) | I compared the earlier isolated-point count with the successive cuts in (9). |
| [Finding](#finding) | [Wronskian method](../literature/BM86/Yin_U001.md#minimal-relation) | I checked the recorded method in Sections 2–3 as attribution for dividing columns. |
| [Finding](#finding) | [Omitted columns](../../claims/Yin_C_G0147_v158.md#implicit) | I compared proportionality of minors and checked the new rank proof separately. |
| [Finding](#finding) | [Relative norm](../../claims/Yin_C_G0345_v588.md#norm) | I checked the strict lower-degree exclusion and the height inequality for both signs. |
| [Finding](#finding) | [Minor heights](../../claims/Yin_C_G0345_v740.md#minors) | I checked the local determinant estimate and its passage to absolute height. |
| [Finding](#finding) | [Pivot normalization](../../claims/Yin_C_G0345_v997.md#kernel) | I checked rationality and finiteness for the bounded translated power heights used here. |
| [Finding](#finding) | [Laurent descent](../../claims/Yin_C_G0345_v236.md#descent) | I checked the specialization of a rational factor and descent of common geometric divisors. |
| [Finding](#finding) | [Fixed equations](../../claims/Yin_C_G0345_v997.md#generic) | I checked the fixed-pair quantifier and the support test for multiples. |
| [Finding](#finding) | [Primitive products](../literature/Hun74/readme.md#primitive-products) | I checked the content argument of Lemma III.6.11 and reduction in the Laurent ring. |
| [Finding](#finding) | [Bounded orthogonals](../literature/AAS25/Yin_U001.md#aas25-u001) | I checked the fixed integral system, codimension and infinite order assumptions of Théorème 1.2. |
| [Finding](#finding) | [Theorem scope](../literature/AAS25/Yin_U001.md#scope) | I checked the fixed-system limit of the recorded source inspection. |
| [Finding](#finding) | [Untwisted character theorem](../../claims/Yin_C_G0345_v236.md#source) | I compared the fixed-component consequence of BMZ07 Theorem 4.1. |
| [Finding](#finding) | [Power returns](../../claims/Yin_C_G0345_v996.md#statement) | I checked the comparison with prescribed values at powered nodes only. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0345_v998.md#derivative) | I checked the role of the derivative of the powered minimal polynomial as interpolation denominator only. |
| [Finding](#finding) | [Bounded presentations](../../claims/Yin_C_G0147_v199.md#height) | I checked that the stated representation allows a common factor. |
| [Finding](#finding) | [Previous record check](Yin_R_G1890_v1.md#finding) | I compared the strict-record and power-degree checks after my initial findings. |
| [Finding](#finding) | [Previous gap check](Yin_R_G0562_v189.md#exact-length-count) | I compared the scope of the integral norm argument. |
| [Finding](#finding) | [Previous norm check](Yin_R_G0562_v725.md#finding) | I compared the proper-subfield estimate for signed powers. |
| [Finding](#finding) | [Previous minor check](Yin_R_G0562_v880.md#finding) | I compared the local place bounds on determinants. |
| [Finding](#finding) | [Previous kernel check](Yin_R_G2333_v1.md#finding) | I compared the fixed-pivot and recurring-kernel arguments. |
| [Finding](#finding) | [Previous descent check](Yin_R_G0562_v236.md#finding) | I compared the geometric factor descent and the recorded published statement of the bounded-character theorem. |
