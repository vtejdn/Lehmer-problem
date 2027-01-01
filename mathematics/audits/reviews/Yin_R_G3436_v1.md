---
author: Yin
---

# Independent review of scalar counts on powers of a unit in C1028 v25

## Finding

At 2027-01-01T19:52 UTC I found **no mathematical gap** in the [statement](../../claims/Yin_C_G1028_v25.md#statement) or the seven argument sections of C1028 v25 within the stated set $\mathcal P_\alpha$.
The count concerns the union over all allowed points for one fixed $\alpha$ satisfying (1).
I checked $D=1+J+B$ for ordinary sparse values and $D=1+J+B+\lambda$ for leading terms with $h(\gamma)\ge e^{-\lambda}$.
In particular, the reference to all integral powers on line 72 means all **nonzero** integral powers.
At the excluded point $1$, the rows $X^m-1$ and $X^n-1$ would give every positive rational $m/n$ with joint height at most $\log 2$.
This intermediate review makes no Claim decision or Task determination.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I checked the entire 353-line, 23,554-byte working file `mathematics/claims/Yin_C_G1028_v25.md` at SHA-256 `D925523275B7461B603F1C84571CD3C60E5922FCCF09381AEF5AC3F67DB51576`.
I received the fixed input, scope, review questions and startup facts without proposer dialogue or defenses.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories and selectors withheld.
I then compared the applicable decisions, earlier findings and source evidence for the inputs below.

### Descent and counting with a varying field

The local conventions agree because $e_v f_v$ times the logarithm normalized by $|p|_v=p^{-1}$ is $-f_v\operatorname{ord}_v(\cdot)\log p$.
The relative local degrees sum to the extension degree above each prime, and the same multiplicity holds for each embedding into $\mathbb C$.
Thus heights survive extension, and the product formula permits common rescaling.
The height of a ratio of two nonzero coordinates is the projective height of that pair, bounded by the height of the whole tuple.

Choose the witnesses once over $\overline{\mathbb Q}$.
The rows $w_c$ lie in an annihilator of dimension $l-1$, and $b_c$ is outside it because $b_c\cdot z\ne0$.
In the determinant with the $r$ basis rows, the contribution of $w_c$ in $a_c=w_c+cb_c$ vanishes.
Expanding the basis rows gives (5) with the denominator equal to the chosen nonzero minor.
This also works for $r=0$, including $l=1$.
At every place each minor uses one row from each of the same $r+1$ pairs.
The product of the joint maxima bounds them all with a factor of at most $k!$ at infinity, giving the first height estimate before introducing the subset products.

For each $c$ only these finitely many data need to lie in a splitting field $E$.
The field $K=\mathbb Q(c_1,\ldots,c_r,c)$ has degree at most $q^{r+1}\le D_*$ and may vary with $c$.
Both linear functionals in (5) have coefficients in $K$.
The first vanishes throughout the span of the coefficient vector's orbit under $\operatorname{Gal}(E/K)$.
The denominator functional is nonzero on the original vector, hence on some row of any basis of that span.
Projection onto independent pivot columns is an isomorphism, so the unique preimages of the coordinate vectors are fixed by the subgroup and lie in $K$ without any normality assumption on $K/\mathbb Q$.
For a basis of $t\le 2^{r+1}$ conjugates, the joint maximal minors have height at most $t(kW+\log(k!))+\log(t!)$ by conjugation invariance.
Clearing the pivot minor in the chosen row leaves signed minors and zeros, proving (6).

Scaling a nonzero coordinate to one bounds each resulting height by $V_*$.
For degree $j\le D_*$ the primitive integral polynomial has all coefficients bounded by $2^j\exp(jV_*)$, including the leading coefficient.
Counting these polynomials and their roots, allowing zero separately, gives $\exp(O_{k,q}(1+W))$ choices even for the full tuple of at most $2^k$ entries.
The reference scalars are fixed across this count, so division by the nonzero sum in (5) recovers a single $c$ from each admissible tuple.

### The interval comparison

Restrict the chosen place to the particular field $K$ of (6).
Its weight there is at least $1/D_*$, giving the bound $D_*V_*$ for both signs of the logarithm of each nonzero coefficient ratio by inversion.
This uses the degree of $K$ even when the absolute value has been extended to a much larger compositum.

Among $k$ entries with separated subset sums the first dependent row gives (5) using just its predecessors, including the possibility of a zero first row.
The two types of terms are indexed by subsets omitting or containing the dependent index.
The nonzero denominator ensures a nonzero term, and separation makes the largest modulus of the corresponding subset products unique.
After including coefficients, the sum of the moduli of all other terms divided by that largest term's modulus is bounded by
$$
 (2^k-1)\exp(D_*V_*-L_*)=(1-2^{-k})e^{-1}<1.
$$
This precludes cancellation at every place.
By (4) there is a maximal list, possibly empty, and it has length at most $k-1$.
A collision on appending an entry involves that entry on exactly one side, since it would cancel if present on both.
Subtraction gives the claimed signed sums, with zero and the selected entries covered as well.
There are at most $3^{k-1}$ intervals of diameter $2L_*$.

### Good automorphisms in each stabilizer

Write $F=\|f\|_1=2h(\alpha)>0$ with the average over the full Galois group.
The unit product formula gives twice the respective heights for the norms of the two signed differences.
If every element of $U$ fails (7) with threshold $h(\alpha)/2$, each translated function lies within $F/2$ of exactly one of $f$ and $-f$.
Right translations preserve the norm, so the error for the product of two signs is less than $F$.
Disagreement with the sign chosen for the product would give distance less than $3F/2$ between functions at distance $2F$.
Thus $\chi$ is multiplicative and equals one on the stabilizer of $\alpha$ in $U$.

The signed average over $U$ has distance less than $F/2$ from $f$.
Let $a$ be the size of the $U$-orbit of $\alpha$.
Equal stabilizer multiplicities give $\log|x(z)|=a\,\mathbb E_{g\in U}\chi(g) f(xg)$ for the signed product in the proof.
Consequently $z$ is a nontorsion unit even if the subgroup character is trivial.
Its degree is at most $[G:\ker\chi]\le 2q$ and $h(z)\le a h(\alpha)\le\mu$.
For any nontorsion unit of degree $j$ and height $h$, the positive and negative logarithms each have absolute sum $jh$.
C855 v2 gives $1/10\le j\sum_i\log^2|z_i|\le2j^3h^2$ for its conjugates $z_i$.
For $q>1$ this gives $\mu\ge h(z)\ge1/(\sqrt{20}(2q)^{3/2})$, contradicting (1).

For $q=1$ the stabilizer is $G$, so C1028 v24 (6) applies at its own threshold.
Here the full unsigned average vanishes, forcing a nontrivial character under the same failure assumption.
The product of the $d/2$ distinct images of positive sign is a nontorsion unit of degree at most two, with twice its height at most $\mu$.
A rational unit or a nonreal quadratic unit has all conjugates of modulus one, so bounded degree finiteness at height zero forces two powers to coincide.
For a real quadratic unit of larger modulus $r>1$ the integral trace gives $r-r^{-1}\ge1$ at norm $-1$ and $r+r^{-1}\ge3$ at norm one.
Thus twice the height is at least $\log((1+\sqrt5)/2)$, as required for the contradiction.

If the set $S$ failing (7) had more than half of $U$, every translate in $U$ would meet it and $SS^{-1}=U$.
The signed error less than $F/4$ persists under inversion and adds to less than $F/2$ under such products.
This contradicts the existence of an element attaining the stronger threshold $h(\alpha)/2$.
At least $|U|/2\ge |G|/(2q)$ good elements fix the particular scalar, with the same argument valid in every finite Galois enlargement.

### Orders, roots and the uniform list

A point with $\gamma^b=\alpha^a$ is a unit with $h(\gamma)=|a|h(\alpha)/b$.
For the leading term bound,
$$
 \log(1+kT_0)\le\log(2\cdot10^4)+3\log k+2\log D+\lambda\le20kD.
$$
Since $D\ge1$, $J,\lambda\le D$ and $k\ge2$, the left side of the strict gap inequality is bounded by $22k^2D<10^4 k^2 D^2\le T_0 h(\gamma)$.
For a vanishing sum with a nonzero prefix at a cut $u<v$, the prefix equals the negative suffix.
The chosen bounds at expanding and contracting embeddings contribute $(u-v)h(\gamma)$ on average, also for negative exponents.
At finite places powers of the unit cost zero.
The product formula would imply $0\le J+k\log(1+kT_0)+\log k-(v-u)h(\gamma)<0$.
Differences of vanishing prefixes give the blockwise assertion.

For a row with $r$ terms the first $r$ Euler evaluations starting at order zero use a Vandermonde matrix on distinct exponents times an invertible diagonal of powers of $\gamma$.
Thus the first nonzero orders $i,j$ are below $k$.
Expand each exponent power about the minimum exponent in its block.
Only the highest power of the offset contributes once the lower orders vanish on each block.
The induction starts with multiplier one and applies the cut bound to each vanishing total, with an identically zero offset row automatic.
The same expansion preserves the first nonzero value.
In the given coordinate $\theta=X\,d/dX=(1+t)d/dt$, the ratio is $j!\theta^i U(\gamma)/(i!\theta^j V(\gamma))$.
The offsets are at most $kT_0$, so the joint cost of the integer multipliers is at most $k\log(1+kT_0)+\log(k!)$.
Absorbing $\beta$ into the denominator adds at most $B$, and the ordinary case needs only that last step.

For a finite sample use one common multiple $m$ and one $\delta$ with $\delta^m=\alpha$.
Then $s=am/b$ is a nonzero signed integer and $(\gamma/\delta^s)^b=1$.
The substitution by $\zeta X^s$ occurs after the derivative evaluations have become ordinary values.
It preserves distinct exponents within each row and all local coefficient moduli, with no derivative factor from $s$.
This proves (8) even with varying torsion and denominators.

Taking $m$th powers scales both comparison heights for $\delta,g\delta$ by $m$.
For either sign pattern the bounds $M-l$ and $l/4-(M-l)$ in units of $h(\delta)$ meet at $l=8M/9$.
Their maximum is at least $M/9$, proving rank two and the factor nine for projection, including the case of one zero exponent.

I checked the simultaneous choice in C1028 v24 (8) through (10).
For a minimal relation of length $l\ge3$ in a group $\Lambda$ of rank at most $r$, put $n=l-1$, $X_i=x_i/x_l$ and $Z_i=-a_i/a_l$ for $i<l$.
Then $\sum_i X_iZ_i=1$, the product group $\Lambda^n$ has rank at most $nr$, and $h_{\rm aff}(Z)=h_{\rm pr}((a_i)_i)$.
Above the conic threshold the height of every group ratio is bounded by $(8n)^{6n^3}h_{\rm aff}(Z)$.
At or below it, AV09 gives one cover for all perturbations, with at most $(8l)^{6l^4(1+r)}$ subspaces.
Fix a containing hyperplane for each subspace and append $b_l=0$ to its coefficients.
For $b_u\ne0$ the two relations with multipliers $b_i-c$ for $c=0,b_u$ have proper supports.
Adjoining the nonzero factors $b_i-c$ to the group for each restriction raises the rank bound by at most $l$ and leaves the coefficient height bounded by the original one.
Removing those fixed factors from approximants cancels them in the errors.
On each component, subtracting the two restricted vanishing sums gives the original sum times a nonzero constant, so minimality forces connectivity.
Paths cost at most $l-1$ errors, and the two partitions have at most $l^{2l}$ choices and $2l$ pieces in total.
These are the bounds in (9), starting with the exact two-term ratio.
A closest group entry exists by bounded height finiteness in the field of the generators and the approximant.
Comparison with the true ratio doubles the error bound, including at zero height.

For any good $g$ fixing $c$, the conjugate denominator stays nonzero and the scalar cancels in the cross product.
Let $J'$ denote the joint height in (8) and put $L=k^2$.
The $2\#A\,\#B_0\le L$ labelled products have coefficient height at most $2J'$ by conjugation invariance and multiplication of local maxima.
Thus each minimal part admits ratios inside the group with error at most $4D_L J'$ in height.
Projection costs at most nine.
Each component of first indices retains complete parts and the full conjugate factors, so a component with nonzero denominator recovers $c$.
Such a component exists by summing the denominators.
With paths of at most $k-1$ edges and at most $k$ vertices, one may take $W=(1+36k^2D_L)J'$ or a common upper bound of order $O_k(D)$.
The choices of term counts, partitions, arrays and components give at most $k^2 L^L C_L(2)^L k=P_k$ vectors.
This bound is independent of the sample, exponents, fields and chosen torsion factors.

### Counting incidences and extensions

The incidence count for a finite sample of size $N$ gives $N|G|/(2q)\le |G|P_k\exp(O_{k,q}(D))$.
The bound is uniform over finite samples and gives (3) since $D\ge1$.
Fix the common upper bound for $W$ before selecting separated values.

Every finite prime of a subfield lifts to the common field by the injective integral inclusion of integer rings.
If two prime orbits over $p$ were disjoint, distinct maximal ideals would allow an element zero at a prime of the first and one at every prime of the second.
Indeed one may subtract from one a product of elements in the second primes, each chosen congruent to one at the first prime.
The Galois product would be an integer both zero and one modulo $p$.
Thus one extension of the absolute value evaluated on conjugates supplies every required value, also at infinity by extension of embeddings.

For each selected logarithm, fix one scalar and one image realizing it with that absolute value.
There are at least $|G|/(2q)$ choices of good $g$ fixing the scalar.
Independently, the automorphisms $s$ sending it to the specified image form a coset of its stabilizer, of size at least $|G|/q$.
For fixed $(g,s)$ one uses a single place composed with $s$ on the whole list for $g$.
Even if one scalar supplied several selected logarithms, this pair gives it only one value.
Each interval of diameter $2L_*$ contains at most one logarithm from a set separated by more than $2L_*$.
Each pair thus accounts for at most $P_k3^{k-1}$ selected logarithms.
Dividing the upper count $|G|^2P_k3^{k-1}$ by $|G|^2/(2q^2)$ bounds their number by $2q^2P_k3^{k-1}$.
A maximal set gives covering radius $2L_*$ and diameter $4L_*$.
Rational values have logarithms $-v_p(c)\log p$, giving $O_{k,q}(1+D/\log p)$ possible valuations without bounding the interval centers.

### Joint height, examples and scope

Since $0<h(\alpha)<1$, the choice $\lambda=\log(1/h(\alpha))$ is admissible and at most $\tfrac12\log20+\tfrac32\log d$ by the unit estimate.
C904 v284 (2) and (3) apply after clearing negative exponents by a common monomial, which preserves the joint height.
The common shifts apply to the embedding average of mass at most two, and division on the retained rows is triangular with diagonal $e^{-L_\sigma}$.
The minors therefore obey the same product formula and determinant estimates over the given number field.
Under full column rank at least a quarter of the retained rows would have mean squared norm at most $\epsilon$, giving mean log determinant per row at most $\tfrac18\log\epsilon+\tfrac12\log 2<-(H+1)$ after division.
This contradicts the lower bound from the product formula for that same minor.
The dependence yields $FV=GU$, at most $N(H)$ terms and joint coefficient height at most $N(H)(H+1)$.
Equality of rational functions preserves the order and leading term through common zeros.
The new rows may both vanish, so the ordinary sparse bound requires its own nonvanishing hypothesis.
This gives the stated $H,q$ dependence and the polynomial count for bounded $B,H$ at nonzero integral powers.

At the common zero the two linear terms are $mt$ and $nt$.
All finite coefficient maxima are one, and averaging at infinity gives $J=\max(m,n)h(\gamma^{-1})\le1$ and $T\le J+\log2$.
The extra denominator factor becomes $t$, retains the leading coefficient at a simple pole, and adds at most $\log2+h(\gamma)$ to either cost with at most six terms in total.
For $N=\lfloor1/h(\gamma)\rfloor\ge1$ the union bound for common divisors discards at most $N^2(1/4+\int_2^\infty x^{-2}\,dx)=3N^2/4$ pairs.
The remaining fractions are distinct, and $p^i$ and $p^{-i}$ realize the stated full valuation range for $0\le i\le\lfloor\log N/\log p\rfloor$.

At $\alpha$, (1) and the unit bound give $d\le N=\lfloor d/\mu\rfloor\le\sqrt{20}\,d^{3/2}$.
Thus the logarithmic count and each fixed prime valuation count in this example have order $\log d$ as $d$ grows.
C345 v286 supplies actual degrees $60h$ in the $q=1$ range.
At delay $60h+2$ only orders one and five occur in the cyclotomic part, each simply, leaving the single Salem factor.
Its logarithmic measure is below $\log\theta$ for the root of $X^3-X-1$ above one, and substitution of the golden ratio gives a positive value on the increasing branch.
The example requires no existence assertion for the smaller threshold at $q>1$.
For fixed $\alpha$, a root $\gamma^b=\alpha$ has height $h(\alpha)/b$, so any given numerator and denominator eventually fit at the same bounded cost.

Taking $c=1/M$ and $\beta=1$ makes the modulus count injective and gives $\log|c|_p=v_p(M)\log p$.
For (1) with $q=1$ and joint height at most $H$, this gives at most $d^{O_H(1)}$ moduli and $O_H(1)$ intervals of length $O_H(\log(2d)/\log p)$ for their exponents at $p$.
In C1036 v11 the linear coefficient of the denominator is $\alpha^L-1$ and the numerator value is $(\alpha^L-1)/M$, so the specified coefficient is indeed $1/M$.
The example imposes no prescribed auxiliary denominator or integrality conditions from that interpolation problem.
The bounds give neither a location for the intervals nor the construction of an excess of values for shrinking measures.

### Input evidence and limits

I checked the selected proved decisions at the cited versions and used earlier findings only for the input scopes below.
Through one final newline before appended assessments the bodies of C1028 v24, C1036 v7 and v11, and C904 v309 and v284 match the digests in their listed reviews.
The C147 v199 and v203 passages agree with the bodies rechecked in R2221.
For C855 v2 and C345 v286 I compared the actual statements and relevant arguments with R1086 and R562 v286 at their fixed locators.
The unit estimate uses the raw square norm at the actual degree, with squared norm divided by $f^2$ in (SC18) and both endpoints covered.
I relied on the earlier reviewed inputs at these scopes without repeating every ancestral proof audit.

I found no unresolved source mismatch at the invoked interfaces.
I used the local inspections of Mil22, Kea Books 2022, Propositions 2.7 and 3.2, Theorem 3.10 and Remark 3.14, Smy08 arXiv v2, pages 322–327, and The26b, Stacks Tag 00GQ as inspected on 15 October 2026.
I accepted AV09, Torino author-final edition, internal pages 1 and 25, (6.23) and Theorem 6.1 at statement level with the initial coordinate one in the height.
The induction and projected ratio estimates are project deductions.
I used the recorded source evidence without reopening originals or auditing the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1028 v25 motivation](../../claims/Yin_C_G1028_v25.md#origin) | I checked the distinction between separated heights and distinct scalars. |
| [Finding](#finding) | [C1028 v25 statement](../../claims/Yin_C_G1028_v25.md#statement) | I checked (1) through (3), the two point ranges, all extensions of a place, the joint height consequence and the examples. |
| [Finding](#finding) | [C1028 v25 linear forms](../../claims/Yin_C_G1028_v25.md#vector) | I checked the determinant relation, descent in the varying field and the count in (4) through (6). |
| [Finding](#finding) | [C1028 v25 intervals](../../claims/Yin_C_G1028_v25.md#places) | I checked coefficient ratios, strict domination and the covering from maximal separated subset sums. |
| [Finding](#finding) | [C1028 v25 automorphisms](../../claims/Yin_C_G1028_v25.md#images) | I checked (7) for each stabilizer, both measure thresholds and the proportion of good elements. |
| [Finding](#finding) | [C1028 v25 varying points](../../claims/Yin_C_G1028_v25.md#powers) | I checked the order reduction and torsion factors in (8), followed by projection in the group of rank two and the uniform vector list. |
| [Finding](#finding) | [C1028 v25 incidences](../../claims/Yin_C_G1028_v25.md#count) | I checked the two counts, all extensions at each place, valuation spacing and the joint height specialization. |
| [Finding](#finding) | [C1028 v25 examples](../../claims/Yin_C_G1028_v25.md#example) | I checked the costs at a common zero and a simple pole, the rational and valuation counts, the degree range and the limit along roots. |
| [Finding](#finding) | [C1028 v25 interpolation](../../claims/Yin_C_G1028_v25.md#limits) | I checked the modulus count, the allowed exponent intervals and the remaining construction requirement. |
| [Finding](#finding) | [C1028 v24 conventions](../../claims/Yin_C_G1028_v24.md#statement) | I checked the projective, affine, joint and leading coefficient conventions and the scope of the earlier separated height bound. |
| [Finding](#finding) | [C1028 v24 two images](../../claims/Yin_C_G1028_v24.md#pair) | I checked (6) at the rational threshold and the sign argument used on the subgroup. |
| [Finding](#finding) | [C1028 v24 minimal relations](../../claims/Yin_C_G1028_v24.md#cover) | I checked (8) through (10), including the rank increase, the simultaneous choices and the replacement by group elements. |
| [Finding](#finding) | [C1028 v24 projection](../../claims/Yin_C_G1028_v24.md#values) | I checked (11) through (14) with the scalar fixed by the chosen automorphism and the modified projection constant. |
| [Finding](#finding) | [C1028 v24 orders](../../claims/Yin_C_G1028_v24.md#derivatives) | I checked the cut argument, the induction on offsets and the factorials for the new height threshold. |
| [Finding](#finding) | [C1036 v7 local degrees](../../claims/Yin_C_G1036_v7.md#places) | I checked the weights that convert prime ideal orders into absolute values extending the rational ones. |
| [Finding](#finding) | [C904 v309 pivot rows](../../claims/Yin_C_G0904_v309.md#descent) | I checked (5) and the uniqueness of the pivot basis for the subgroup fixing the observations. |
| [Finding](#finding) | [C855 v2 unit bound](../../claims/Yin_C_G0855_v2.md#statement) | I checked the unit specialization of Part A. |
| [Finding](#finding) | [C855 v2 raw norm](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I checked (SC17) with all embeddings and the effect of degree descent. |
| [Finding](#finding) | [C855 v2 endpoints](../../claims/Yin_C_G0855_v2.md#reciprocal-and-nonreciprocal-endpoints) | I checked the all-degree unit scope of (SC20) used in both height comparisons. |
| [Finding](#finding) | [C904 v284 sparse quotient](../../claims/Yin_C_G0904_v284.md#statement) | I checked (1) through (3) for a pair in one variable over any number field. |
| [Finding](#finding) | [C904 v284 determinants](../../claims/Yin_C_G0904_v284.md#rows) | I checked the common row selection and both height inequalities for the minors. |
| [Finding](#finding) | [C904 v284 relation](../../claims/Yin_C_G0904_v284.md#translates) | I checked the dependence argument giving the sparse pair and its joint coefficient bound. |
| [Finding](#finding) | [C345 v286 Salem units](../../claims/Yin_C_G0345_v286.md#statement) | I checked the degrees and the strict measure range needed for the unbounded family. |
| [Finding](#finding) | [C345 v286 Salem factor](../../claims/Yin_C_G0345_v286.md#salem) | I checked the two discarded factors and the remaining degree and signature. |
| [Finding](#finding) | [C1036 v11 exact order](../../claims/Yin_C_G1036_v11.md#statement) | I checked the interpolation data only at the intersection with (1) for rational scalars. |
| [Finding](#finding) | [C1036 v11 pole](../../claims/Yin_C_G1036_v11.md#heights) | I checked the joint height and the coefficient in the specified local coordinate. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the finite Galois, fixed field and orbit statements for both base fields. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive polynomial height, including its leading coefficient, and the bounded degree coefficient estimate. |
| [Finding](#finding) | [The26b U002](../literature/The26b/Yin_U002.md#the26b-u002) | I checked lying over for injective integral inclusions of integer rings. |
| [Finding](#finding) | [AV09 U001](../literature/AV09/Yin_U001.md#conic-cover) | I checked the Torino statement of Theorem 6.1 and (6.23) for the product group and the affine height with a coordinate one. |
| [Finding](#finding) | [C904 v313 product formula](../../claims/Yin_C_G0904_v313.md#places) | I checked field invariance and common rescaling in the conventions inherited through v24. |
| [Finding](#finding) | [C904 v275 local multiplicity](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local degree and norm calculation in (16) underlying the weights. |
| [Finding](#finding) | [C147 v199 analytic division](../../claims/Yin_C_G0147_v199.md#separation) | I checked the denominator estimate used separately at each embedding in C904 v284. |
| [Finding](#finding) | [C147 v203 translates](../../claims/Yin_C_G0147_v203.md#shifts) | I checked the mass bound and box sizes used for the common shifts in C904 v284. |
| [Finding](#finding) | [C345 v131 exterior root](../../claims/Yin_C_G0345_v131.md#minus) | I checked the single exterior root and its range used by C345 v286. |
| [Finding](#finding) | [C345 v131 orders](../../claims/Yin_C_G0345_v131.md#torsion) | I checked the relevant cyclotomic residue classes on the indicated progression. |
| [Finding](#finding) | [R3432](Yin_R_G3432_v1.md#finding) | I compared the prior coverage of the conic theorem, its recursion and the derivative reduction in C1028 v24. |
| [Finding](#finding) | [R3433](Yin_R_G3433_v1.md#finding) | I compared the coverage of the two images, subgroup ratios, projection and unit bound in C1028 v24. |
| [Finding](#finding) | [R3408](Yin_R_G3408_v1.md#finding) | I checked the earlier weight calculation for C1036 v7. |
| [Finding](#finding) | [R3417](Yin_R_G3417_v1.md#finding) | I checked the extension and product formula coverage for C1036 v7. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I compared the inspected minor bound and pivot argument of C904 v309. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | I checked the reviewed reciprocal estimate, descent and endpoint coverage for the unit bound of C855 v2. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I checked the determinant and shift coverage for C904 v284, including the rechecked input bodies. |
| [Finding](#finding) | [R562 v286](Yin_R_G0562_v286.md#salem-prescribed-finite-tests) | I checked the reviewed Salem factor and degree in C345 v286. |
| [Finding](#finding) | [R3420](Yin_R_G3420_v1.md#finding) | I checked the joint height and local coefficient coverage for C1036 v11. |
| [Finding](#finding) | [R3423](Yin_R_G3423_v1.md#finding) | I checked the pole and cancellation scope for C1036 v11. |
