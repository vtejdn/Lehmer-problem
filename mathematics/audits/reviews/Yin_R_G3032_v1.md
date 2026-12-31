---
author: Yin
---

# Repeated column exponents and the order of a signed block determinant

## Finding

At 2026-12-31T03:57 UTC I independently reviewed the entire working version of [C1008 v5](../../claims/Yin_C_G1008_v5.md#statement) for Sheng Yin.
Its SHA-256 was `BCA440BBF0EAA159999BBC5F855363D3B9BBB8E6A07BD678692455309E8C9899`.
I worked in a separate context and took no part in developing the proof.
The assignment identified the target, context, earlier adoptions and points to test.
I formed my initial findings from the candidate and the mathematical passages of its inputs with assessment histories withheld, before consulting the fixed decisions, review findings and source inspection records.
I received no proof-development dialogue or author defense.

I find the argument valid for both bounds in (1) and for the equality and bounds in (3) under the two additional hypotheses.
I read the Vandermonde case throughout as requiring both $u_i=i$ and the diagonal powers in (2).
This is an intermediate proof review.

### Scalar components and conjugation

The invertible row and column transformations give exactly the stated $B_{ij}$ with identity blocks on the first row and column.
The extracted monomial has exponent $h a_0\sum_j b_j$.
Ordering by the common triangular coordinate makes the diagonal blocks $M_t$ and preserves the determinant up to a nonzero constant.
Since $D$ is nonzero, every scalar determinant is nonzero as a polynomial.
For equal exponents an equality at a nonzero point would identify both columns identically.
Any remaining equality gives a root of $D$, so transcendental points have count and order zero.

Every diagonal entry is a nonzero algebraic eigenvalue.
The monic linear factors of the characteristic polynomial with independent variables recover whole tuples with their multiplicities, even when some tuples recur.
Galois conjugation thus preserves the tuple multiset, and the number of images of any one tuple is $[F_t:\mathbb Q]\le h$.
Separability counts embeddings and extension to a common finite splitting field realizes them as restrictions of automorphisms.
This also applies when the coefficient field itself is nonnormal.

### Powers and the corner determinant

With $\beta=\alpha^A$, each torsion-quotient class has the same size $f$ by transitivity.
Its product is an $f$th power of any member times a root of unity, so distinct classes have products with nontorsion quotient.
The class stabilizer fixes the product and conversely.
An automorphism fixing $\xi\beta^j$ for $j\ne0$ preserves the class, proving the field containment.
The subgroup defining $T$ contains $f$, and applying the containment to its chosen representative gives $\mathbb Q(\gamma)=K$.
Thus the classes correspond bijectively and equivariantly to the $d$ conjugates of $\gamma$, which still have pairwise nontorsion quotients.

For $\beta^u\in F$ with $u\ne0$, every embedding over $K$ sends $\beta^u$ to itself times a root of unity, by extending the embedding to include $\beta$.
The relative norm gives $T\mid u[F:K]$, hence $Q_u=T/\gcd(T,|u|)$ divides $[F:K]$.
With $F=\mathbb Q(\beta^u)$, the all-place height identity gives
$$
m(\beta^u)\ge dQ_u |u|h_{\rm abs}(\beta)=\mu P_u.
$$
This includes negative differences by inversion and retains the leading coefficient for nonintegral numbers.
Voutier's Corollary 2 applies to $\gamma$ for $d\ge2$ and gives $\mu>2/\log^3(3d)$.
For $d=1$ the reduced rational numerator or denominator has absolute value at least two.
In particular $d\mu$ is bounded below by an absolute positive constant.

For a fixed pair with distinct exponents, the ratios in (6) recover $\beta^u$ by Bézout's identity since the $u_i$ have gcd one.
Each conjugate $\theta$ therefore has exactly $m_{jl}$ components, disjoint from those belonging to other conjugates, which proves (7).
The two extreme rows give $W$ with nonzero constant and leading coefficients by invertibility of the four corner blocks.
In each such component the linear factor of $W$ has root $\theta^m$.
Every embedding of $\mathbb Q(\beta^{um})$ has exactly $e$ extensions to $\mathbb Q(\beta^u)$.
Consequently each root of the primitive minimal polynomial of $\beta^{um}$ occurs at least $e m_{jl}$ times in $W$, including when powering lowers the degree.
Its corresponding power divides over the rationals, and primitivity of that power gives an integral quotient by Gauss's lemma.
The quotient has nonnegative logarithmic measure, and
$$
e\,m(\beta^{um})=[\mathbb Q(\beta^u):\mathbb Q]\,m h_{\rm abs}(\beta^u)=m\,m(\beta^u).
$$

On the circle the $2h$ row lengths are $\sqrt{2h}$, so orthogonalizing the rows gives $|W|\le(2h)^h$, with zero determinant for dependent rows.
This agrees with the singleton comparison on the positive definite row Gram matrix.
The centered circle formula applies since $W(0)\ne0$ and boundary zeros have integrable logarithms.
Thus $m(W)\le hH$, giving (8), and $\binom{s}{2}/m\le s/2$ gives (9).
Conjugation preserves these pair counts for each fixed pair even if it permutes the components.

### Counting pairs

For fixed $j$, the bounds on $P_u$ and $Q_u$ at level $m_{jl}/h\ge y>0$ allow at most $H/(m\mu d y^2)$ positive numerator-denominator pairs.
Each fixes $|u|$, hence at most two exponents with at most $R$ columns each.
Writing $B=2RH/(m\mu d)$, the integral of $\min(s,B/y^2)$ split at $\sqrt{B/s}$ is $2\sqrt{sB}$.
Since $s/m\le2$ and $d\mu\gg1$, summing over $j$ and dividing the ordered count by two gives $C(\alpha)\ll n\sqrt{RH}$ without the alternating action.

For the other estimate, $P_u\ge1$ makes (9) sufficient when $\mu>1$.
Fix a conjugate $\beta'$ and a component $t$ in the remaining range.
In a class of $k\ge2$ coincident columns every difference from $j_0$ except zero puts the corresponding power of $\beta'$ in the same $F_t$.
The field $K'$ is determined by the class of $\beta'$ among its conjugates, independently of the difference.
Hence all reduced denominators divide the single integer $q=[F_t:K']\le h/d$.
The $v_j$ are distinct integers including $v_{j_0}=0$, and each cost is $|v_l-v_j|/\gcd(|v_l-v_j|,q)$.

I checked the binomial estimates in C1004 v32, where higher prime powers cost at most $\sqrt x\log x$ and dyadic summation gives the upper bound.
Writing $a x\le\vartheta(x)\le A_1 x$ for large $x$, take $0<c_0<\min(1/2,a/(4A_1))$.
The log weight in $(c_0 k,k/2]$ then exceeds $ak/4$.
Discarding primes dividing $q$ costs at most $\log q\le\log h$, so $k>C_6 H$ leaves $\gg k/\log(2k)$ primes for sufficiently large absolute $C_6$.
Each has at least $k-p\ge k/2$ colliding unordered pairs since a nonempty residue class of size $r$ supplies at least $r-1$ pairs.
Such a prime survives reduction of the numerator.
For any one pair the product of its distinct charged primes divides its positive numerator and dominates their sum.
Each prime contributes at least $c_0 k$ per collision, giving (10).

For $k>k_0$, the inequality $k/\log(2k)\gg\sqrt k\gg\log^3(3d)\gg1/\mu$ converts (10) into a bound for $\binom{k}{2}$ by a constant times $\mu$ times the class cost.
Summing uses only a subset of (9) for this conjugate and gives $O(nH)$.

### The label action and the average

For $0<\mu\le1$ the input to C345 v270 is $\gamma$ itself.
Its torsion-quotient classes are singletons, so the compressed degree is exactly $d$ and the measure ceiling is fixed at one.
Each label under inversion modulo torsion contains at most two conjugates.
The block bound gives $b\gg d/\log^{212}(3d)$, hence $b\ge5$ above an absolute threshold.
I checked the scope of the selected [independent review](Yin_R_G0562_v270.md#finding) of the action on labels.
The natural alternating or symmetric actions on each block yield a subdirect commutator, and a diagonal link would identify point stabilizers across blocks, producing a forbidden small block.
This gives the independent factors in (1) of C345 v270.
That review leaves the classical exclusion to the [separate review of v269](Yin_R_G0562_v269.md#finding), which covers all the classical alternatives in [v268](../../claims/Yin_C_G0345_v268.md#statement) at the same bounded measure and large compressed degree.

Choose an ordered tuple in $F_t$ with one conjugate per represented label.
Projection to ordered labels is equivariant, so its label orbit gives a lower bound for the tuple orbit without any prescription on lifts within a label.
For $r$ represented labels in one block the alternating orbit has size at least $b!/(2(b-r)!)$ by index two.
After division by $2^r$ the successive ratio is $(b-r)/2$, so the minimum is at $r=1$ or $r=b$, where $b/4\ge1$ and $b!/2^{b+1}\ge1$ for $b\ge5$.
Independence multiplies these bounds, also for one block.
Thus $2^{\sum_I b_I}\le [F_t:\mathbb Q]\le h$.
There are at most twice as many conjugates as represented labels, and bounded $d$ is covered separately by $H\ge\log 2$.

Uniform averaging over the conjugates of $\beta$ assigns mass $1/d$ to each associated conjugate of $\gamma$ because the fibers have equal size.
A coincidence in component $t$ requires that conjugate to lie in $K'\subseteq F_t$.
This bounds the fraction of active conjugates by $\min(1,C_8 H/d)$ without any independence assumption between components.
The class sizes in each component sum to $s$, so the classes of size at most $k_0$ give at most $s k_0/2$ pairs there.
In the average, the $H$ term of $k_0$ uses the bound one and the other term uses $C_8H/d$ with $\log^6(3d)/d=O(1)$.
Adding the large classes yields $O(nH)$ because the total over all components is invariant for each conjugate.
This proves the minimum in (1).

### Order of vanishing and scope

With consecutive normalized row exponents and (2), the scalar determinant is the Vandermonde product on $\rho_{j,t}z^{A b_j}$.
At an equality with common value $w\ne0$, the derivative of the difference in the order $l,j$ is $A(b_l-b_j)w/\alpha\ne0$.
A simultaneous equality of $k$ columns therefore contributes precisely $\binom{k}{2}$, and the monomial contributes zero order.
This proves (3), including its uniform $O(n\log n)$ consequence since $2h\le n$.
The example factors as $-z(z-1)(z^3+z^2+z-1)$ by direct expansion.
The cubic changes sign between zero and one, and at its root in this interval the entries $1,z,z^2$ are pairwise distinct while the first row is constant.
Thus the count in (1) can be zero at a genuine nontorsion zero.
The argument leaves open the signed determinant growth test of C1008 v1 for other scalar cancellations and for blocks without common triangularization.

The cited source records support the uses specified below.
The centered formula (1.2) supplies the required identity despite the earlier display issue in Hay59.
The resultant multiplicity issue in Smy08 is outside the height normalization used here.
I accepted the recorded external statements at their checked scope and verified the local deductions, including the integral norm argument.
I did not re-audit the original source proofs or the entire antecedent chain of the reviewed group theorem.
This finding gives no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1008 v5 context](../../claims/Yin_C_G1008_v5.md#origin) | I checked which signed determinant growth test motivates the question. |
| [Finding](#finding) | [C1008 v5 statement](../../claims/Yin_C_G1008_v5.md#statement) | I checked the quantifiers, both bounds and the extra hypotheses for the order. |
| [Finding](#finding) | [Scalar components](../../claims/Yin_C_G1008_v5.md#labels) | I checked normalization, nonvanishing, Vandermonde factors and the Galois action on tuples. |
| [Finding](#finding) | [Exponent ratios](../../claims/Yin_C_G1008_v5.md#primitive) | I checked the class field, the integral subgroup, relative norms and (4)–(5). |
| [Finding](#finding) | [Extreme rows](../../claims/Yin_C_G1008_v5.md#corner) | I checked disjoint components, multiplicities after powering and the costs in (6)–(9). |
| [Finding](#finding) | [Repeated exponents](../../claims/Yin_C_G1008_v5.md#small) | I checked the level counts and their integral with both signs of the difference. |
| [Finding](#finding) | [Simultaneous equalities](../../claims/Yin_C_G1008_v5.md#classes) | I checked the common denominator, surviving primes, repeated charges and the large classes in (10). |
| [Finding](#finding) | [Conjugate average](../../claims/Yin_C_G1008_v5.md#galois) | I checked the label action, ordered orbit in (11), equal fibers and uniform estimate for the smaller classes. |
| [Finding](#finding) | [Scope of the order formula](../../claims/Yin_C_G1008_v5.md#limits) | I checked the factorization and absence of proportional columns at the exhibited zero. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the characteristic zero splitting field and conjugate counts against the 2022 book passages. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the all-place normalization and the primitive leading coefficient in the second arXiv version. |
| [Finding](#finding) | [FM13 U002](../literature/FM13/Yin_U002.md#rational-line-degree) | I checked the norm mechanism in Proposition 3.2 and its proof in the May 2013 text. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | I checked products of torsion classes and the inversion convention for labels. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 in the recorded author manuscript for arbitrary nonzero nontorsion inputs of degree at least two. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the application of content multiplicativity in Lemma III.6.11 to the integral quotient. |
| [Finding](#finding) | [Nay18](../literature/Nay18/readme.md#edition) | I checked the use of singleton blocks in Theorem 1.1 of arXiv version 1704.05421v2 and verified the row bound directly. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) in the TIFR electronic edition with nonzero center and possible boundary zeros. |
| [Finding](#finding) | [C1004 v32](../../claims/Yin_C_G1004_v32.md#growth) | I checked the elementary two-sided bounds for the sum of prime logarithms. |
| [Finding](#finding) | [R3021 v1](Yin_R_G3021_v1.md#finding) | I verified prior coverage of the elementary prime estimates. |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#statement) | I checked the fixed ceiling, compressed degree and independent alternating actions in its first conclusion. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | I checked the deduction of independent factors on the actual label blocks. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | I checked the adopted independent coverage of the action and its reliance on the separate classical exclusion. |
| [Finding](#finding) | [C345 v264 block size](../../claims/Yin_C_G0345_v264.md#block) | I checked the uniform size estimate used to exclude linked blocks. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | I checked the prior coverage of class products, labels and the block estimate. |
| [Finding](#finding) | [C345 v268 alternatives](../../claims/Yin_C_G0345_v268.md#statement) | I checked the two primitive alternatives at the same bounded measure. |
| [Finding](#finding) | [C345 v268 normal subgroups](../../claims/Yin_C_G0345_v268.md#normal) | I checked the subdirect product induction used for the block kernel. |
| [Finding](#finding) | [R562 v268](Yin_R_G0562_v268.md#finding) | I verified prior coverage of the primitive alternatives and subdirect argument. |
| [Finding](#finding) | [C345 v269](../../claims/Yin_C_G0345_v269.md#statement) | I checked that the exclusion covers all the classical cases on the indicated blocks. |
| [Finding](#finding) | [R562 v269](Yin_R_G0562_v269.md#finding) | I verified separate independent coverage of those cases with uniform parameters. |
| [Finding](#finding) | [C1008 v1](../../claims/Yin_C_G1008_v1.md#limits) | I checked the conditional growth criterion as motivation for the order comparison. |
| [Finding](#finding) | [R3025 v1](Yin_R_G3025_v1.md#finding) | I verified the prior scope of the conditional signed determinant comparison. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the unchanged objective as context only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the measure convention and scope of the full question as context only. |
