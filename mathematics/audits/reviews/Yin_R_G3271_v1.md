---
author: Yin
---

# Independent review of the six-position reduction in C1025 v2

## Finding

I found no mathematical gap in (1)–(7), the geometric example or the stated consequence for parents failing signed reciprocity at the input scopes below.
The argument gives necessary conditions on a rational relation chosen at each index of a sequence with positive total logarithmic Mahler measure tending to zero.
It leaves open both the exclusion of the surviving signed relations and the existence of a suitable multiple for an unrestricted sequence.

I completed this intermediate review for Sheng Yin (Yin) at 2027-01-01T10:26 UTC as a delegated Codex reviewer in a fresh isolated context with no role in proof development.
I checked the entire 32,373-byte working file `mathematics/claims/Yin_C_G1025_v2.md` with SHA-256 `11803C607787A46287F49CC66556692EE90E5B6E04AC5995B79342DA0BA17832`.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
I then checked the applicable input decisions, earlier findings and local source evidence.
I used no development dialogue or author defense.
This review makes no Claim adoption or Task decision.

### Measure, compression and the given coefficients

Removing zero roots preserves the boundary mean, and centered Jensen adds the interior corrections to the logarithm of the absolute value of the remaining constant term.
Multiplicity is retained, and a boundary zero has an integrable logarithm and zero correction.
This gives the total measure including the logarithm of the absolute leading coefficient.
Both extreme coefficients of the primitive integer minimal polynomial are nonzero integers of modulus at most $\exp\mu$, so eventually both have modulus one.
Smyth's strict threshold applies to this algebraic integer of infinite order and gives an embedding inverting $\alpha$, hence also $z$.

For a minimizing $q$, the field $\mathcal A(\alpha^q)$ contains all $q$-th roots of unity.
The extension obtained by adjoining $\alpha$ is cyclic of degree $\ell$ dividing $q$, with conjugates given by the subgroup of order $\ell$ acting by multiplication.
Thus $\alpha^\ell$ is fixed, and $\mathcal A(z)=\mathcal A(\alpha^q)$ since $\ell$ divides $q$.
The degree of $\mathbb Q(\alpha)$ over $\mathbb Q(z)$ is at least $\ell$ by base extension and at most $\ell$ by the power equation.
Since $\mathcal A/\mathbb Q$ is Galois, the intersection degree $e$ gives $[\mathbb Q(\alpha):\mathbb Q]=e\ell D$.
Consequently $d=eD$ and $d h(z)=d\ell h(\alpha)=\mu$.
Minimality and inclusion give relative degree $D$ for every nonzero power of $z$, including negative powers by inversion.

In AD07 one can take a finite abelian subfield containing $\mathbb Q(\sqrt5)$ and the coefficients of the minimal polynomial of $z$ over $\mathcal A$.
That polynomial stays irreducible over the smaller field, so the degree remains $D$ and the fixed quadratic base gives $A=5$.
With $B=\log(2D)$ and $b=\log\log(5D)$ the corrected bound is $D h(z)=\mu/e\gg b^3/B^4$.
Its right side stays positive on every bounded set of positive integral degrees.
This forces $D\to\infty$, gives $e\ll(\log D)^4$ and yields $h(z)\gg1/(D(\log D)^4)$.

C901 v625 excludes every rational dependence on at most five distinct integral powers uniformly on the tail.
The six powers have rank five, so grouping the given sum by residues modulo $\ell$ leaves one occupied class by independence of the power basis over $\mathbb Q(z)$.
Translation by $-N_0$ preserves the rational kernel and allows negative original exponents.
C944 v6 and v7 apply with term bound six, ratio degree one, original span $\ell W$ and no proper vanishing subsum.
Primitivity removes every finite contribution to the projective coefficient height.
The bounds give $L\gg\log D$ and $\log D\ll Wh(z)\le D^{o(1)}$.
The height floor and $W\ge d$ give $W=D^{1+o(1)}$, while the bound on $e$ gives $\log d\sim\log D$.

The embedding matrix of a power basis is invertible, so five independent evaluation rows suffice for the signed minors.
Their projective height is $L$ by proportionality, and the product of the five local row maxima costs at most $5Wh(z)$ in height, with the additional $\log(5!)$ at infinity.
For each successive gap the upper block shifted to its first exponent is a nonzero algebraic integer.
At an expanding embedding its lower-block expression saves the gap times $u_\tau$ in the logarithmic bound.
Taking the norm gives the gap times $h(z)$ at most $\log\|F\|_1$.
Summing gives $Wh(z)\le5(L+\log6)$, which completes the comparisons with $H$ using absolute constants.

### Lift, cuts and triangular faces

On any infinite subsequence the coordinate construction uses the six distinct pairings, the span just proved and the absence of proper zero subsums.
Each deletion of a short relation preserves the pairings and spanning after projection.
The fixed dimension makes the two norms of the column comparable, and rank one would give a nonzero Laurent equation of width $D^{o(1)}$ at a power of degree at least $D$.
Grouping by the difference lattice of the rational factor through $p$ would make every occupied coset vanish separately.
Thus the factor has full affine rank.
Products of maximizing forms are nonzero, giving face addition and the required coordinate width bounds.

The embedding inverting $z$ and rationality put the conjugates of $p$ on both divisors.
A nonzero coordinate exponent supplies at least $D$ distinct tuples.
If the rational irreducibles are nonassociate, they are geometrically coprime since the product of the distinct normalized conjugates of any common geometric factor would be a rational common nonunit.
Clearing coordinate minima gives degrees $D^{o(1)}$.
For a proper section of degree $b$ on an integral projective component of dimension $m>0$, the Hilbert polynomial difference has leading term $b\deg(V)n^{m-1}/(m-1)!$.
Each component has codimension one there, so retaining torus components once gives the claimed upper bound.

The primitive column gives a kernel lattice of covolume $\|w_0\|_2$ by completing its basis with a row of pairing one.
In the shortest-vector induction the reduced lifts have length at most $2/\sqrt3$ times their projected length, giving the product bound for a genuine basis.
Its characters cut out exactly the parametrized torus, where division of all six exponents by the same gcd preserves distinctness.
The restriction of $G$ is nonzero, so its divisor $J$ has only finitely many zeros there.
Every positive-dimensional descendant therefore admits a proper cut by a previously unused character.
The degree divided by the product of the bounds used along a branch has nonincreasing total under these cuts.
At most $r-2$ indices are used, leaving a factor at least $D^\rho$ unused even for $r=2$.
The resulting $D^{1-\rho+o(1)}$ bound contradicts the orbit size.

Reciprocity makes $Q$ centrally symmetric, and its opposite pairs span, giving at least $2r$ vertices.
A generic perturbation exposes a vertex in each summand, and the unique decomposition of the sum recovers each selected vertex of $Q$.
Thus $r\le3$.
In dimension three equality forces six vertices in each of $P,Q$ and all six terms of $G$ at vertices.
The three opposite pairs of $Q$ give an affine octahedron.
Each vertex cone of $Q$ contains the unique corresponding cone of $P$, which contains the dense set of interior directions exposing a unique vertex of $Q'$.
Closure gives equality of cones and hence the same triangular incidences.

The edge ratios agree on a triangle by telescoping in two independent directions.
At each vertex the incident edges with opposite other ends are connected through the remaining opposite pair, so connectivity makes the ratio global.
Since every summand vertex occurs, the two summands have complementary homothety ratios.
If both ratios are positive, two nonunit face polynomials multiply to a trinomial with independent differences.
The cleared inverse basis map is injective on exponents and preserves every nonunit factor.
For the image $a+bX^m+cY^m$, shifting minimum $Y$-degrees to zero and making the factors monic preserves a putative factorization after division by $c$.
Reduction at a simple nonzero root of $a+bX^m$ forces the constant terms of both positive-degree factors to vanish there, impossible at multiplicity one.
Thus $Q'$ is a point and $G$ is associate to $J$.

### The common branch and the height denominators

For each primitive edge normal, both extremes have at least two terms by symmetry of $Q$ and face addition.
With no interior term one takes $m=1$.
Otherwise one extreme is a binomial, and reversing heights preserves the grid by $j\mapsto m-j$.
The unimodular coordinates preserve rational irreducibility, and additivity of minima makes the shifted common divisor $J_0$ divide both $U$ and $U^*$ in the polynomial ring in $Y$ over the Laurent ring in $X$.

A nonzero bottom root $\xi$ exists because the bottom face of $J_0$ is an edge.
Simplicity in the binomial $A$ gives both the invertible multiplier $A'(\xi)$ in the recursion and a nonvanishing quotient $U/J_0$ at the base point.
Thus the unique series for $U$ lies on $J_0$ and on $U^*$, even if $B^\iota$ has a multiple root.
A constant series would force the minimal polynomial of $\xi$ over $\mathbb Q$ to divide every row of $J_0$, contradicting irreducibility and full rank.
With $s=\operatorname{ord}_Y(x-\xi)$ finite and positive, each nonzero row has order $s$ times its multiplicity at $\xi$ since $x$ is a unit.
The Euler derivatives of orders zero through $a-1$ give an invertible Vandermonde system on $a$ distinct Laurent exponents, bounding multiplicity by $a-1$.

For one interior monomial the unique possible tie below height $N$ gives $s=i$.
The bottom trinomial of $U^*$ has multiplicity one or two and ties at $N-i$, so $N/i$ is two or three.
For two terms at height $i$ with $M(\xi)\ne0$, one has $s=i<N$.
In the reversed equation the simple root of $B^\iota$ then forces $M^\iota(\xi)\ne0$ and $s=N-i$.
If $M(\xi)=0$, its shifted order is at least $s+i$, forcing $s\ge N$ and then $M^\iota(\xi)=0$.
The two binomial equations give $\xi^{2a}=1$ for the positive exponent difference $a$.
Rationality now gives $B(\xi)=0$ by conjugation, making the constant solution contradict uniqueness.

At distinct heights, the simple roots of $A$ and $B^\iota$ force $s=i=N-j$.
In $fX^{-v}U-cX^uU^*$ the height $i$ terms cancel and the coefficient at $j$ is exactly $f^2-c^2$.
If $V_0$ vanishes identically, the order $j<N$ forces $f^2=c^2$, and the finite-order property forces $V_N=0$ identically.
This gives association, which survives undoing the coordinate change and translation.
Otherwise $V_0$ vanishes at $\xi$ with multiplicity $1\le a\le3$.
A surviving middle term forces $ai=j$, hence $N/i=a+1\in\{3,4\}$.
If it cancels, $V_N$ must be nonzero and $N/i=a-\operatorname{ord}_\xi V_N$ is an integer greater than two and at most three.
Thus both heights lie on the same permitted grid for each normal in the nonassociate case.

### The bounded box and the example

Two independent normals give an injective affine map, even with different unbounded widths.
In the difference lattice the triangular basis gives $|u|\le4$ and $b|v|\le4+4(b-1)$ for every pairwise difference.
It follows that each basis coordinate has width at most four after translation.
The inverse linear map followed by pairing with $w$ is integer-valued on the generated lattice because it is integer-valued on every generator.
Its basis values therefore give integral steps, and subtracting the two coordinate minima costs only a Laurent monomial.
The six distinct exponents survive, so C901 v628 applies with partial degrees at most four, field $\mathbb Q$ and phases one, including arbitrary signs of the steps.
Its fixed positive gap contradicts $m(P_z)=\mu\to0$.
Association in either dimension gives a scalar of square one by double inversion and translation $W$ after pairing, by comparison of the extremes.
Every infinite subsequence admits this further reduction, excluding an infinite subsequence of failures of (2).
Restoring $\ell$ and $N_0$ gives the original center and sign.

For $M>2$ the rectangle contributes horizontal segments of length $M-2$ at both extremes of the sum and vertical sides of length one.
The horizontal edges have unequal lengths $M$ and $M-2$, excluding central symmetry.
A full-rank rational reciprocal irreducible divisor with horizontal edges would force $2i=N$, whereas the two intermediate vertices give $2i=2$ and $N=3$.
The primitive annihilator of the chosen column is $(2^M+1,-2^M)$ up to sign.
In a fixed box three differences admit bounded integral relation coefficients by minors in rank two, by two entries of a nonzero column in rank one, or by a zero row in rank zero.
After pairing, such a relation on the three displayed differences would lift because the resulting row has size $O_B(M)<2^M+1$ eventually.
The relation lattice of the unpaired rows is generated by $(1,3M,-M)$, excluding such a bound.
The example tests geometry alone.

### Separation and the two approximations

The actual-degree unit estimate in C855 v2 gives $d\sum_\tau u_\tau^2\ge1/10$ with both embeddings of every complex pair.
Inversion puts half the sum on the positive side and the positive first moment is $\mu$.
Hence $\lambda\mu\ge1/(20d)$, and discarding the positive terms below $1/(40d\mu)$ costs at most $1/(40d)$ in the square sum.
This proves both parts of (5).
Dominance at the largest modulus gives $k\lambda\le L+\log5$, whence $k/W\ll h(z)/\lambda\le20\mu^2$.

For $\theta^2=z$, the degree is at most $2d$ and the height is halved, giving $0<m(P_\theta)\le\mu$.
The doubled distances $W-2t,W-2k,W$ are positive and strictly increasing.
C901 v631 for three pairs would exclude the translated relation if $W-2t\ge(1-\sigma)W$, including equality and odd $W$.
Thus $\delta=\sigma/4$ gives $t>2\delta W$, and eventually $k<\delta W$.
Monic division gives the asserted integer multiple, with its coefficient bound from (3).

The forward and inverse equations leave four exponents at most $-(t-k)$ after the stated shifts.
The two isolated binomials differ by the sign in (2), and their common rational target is $R$.
Dividing by $\gamma^k$ gains $k u_\tau$ in the decay exponent, and dividing by the respective extreme coefficient costs nothing since each has modulus at least one.
For $Wu_\tau\ge4H/\delta$ the relative error is at most $\exp(-3\delta Wu_\tau/4)$.
The reverse triangle inequality gives $\lvert 1-v/\lvert v\rvert\rvert\le2\lvert1-v\rvert$ for $v=R\gamma^{-k}$, giving the angular estimate after rotation.

For fixed $c>0$, $cW/d=cWh(z)/\mu\gg_c H/\mu$, so the threshold holds uniformly for $u_\tau\ge c/d$.
Since $t-k>\delta W$ and $H\ge\max(L,\log d)$, the exponent in (7) divided by $\log d$ tends to $-\infty$.
The choice $c=(\log2)/8$ gives the bound $4\exp(L-\sigma W\log2/(32d))$.
The largest embedding qualifies eventually by (5).
If $|q_4|\le|q_5|$, its absolute error is at least $\exp(k\lambda)-1\ge1/(20d\mu)$, contradicting (7) already for $A=1$.
Both approximations therefore have the same step and target of modulus greater than one.

### Input evidence and limits

I found the local source evidence sufficient for the stated uses.
The Newton product identity and the monic Eisenstein argument are proved locally, with the attributions to GL01 and Hun74 supported by the cited inspections.
For the proper section bound I used the Hilbert polynomial argument and the statement check of Vak25, Exercise 18.6.J, recorded in the C345 v1000 decision.
R2343 had checked only the edition for that attribution.
For AD07 I used the ESI 1848 reading with the factor $D$ restored and the fixed-base estimates retaining the large constant in the correction to (5.22) and the squared logarithm in the prime count.
The last comparison divides a lower bound of order $B^5/b^4$ by an upper bound of order $B^9/b^7$ for the coefficient of $D h(z)$.
The constant is unspecified, and the underlying determinant and ramification results retain their recorded scope.

I checked the selected decisions and applicable finding scopes for the fixed inputs.
R2359 covers the height argument with separate support for the varying-field estimates.
R2365 covers the upper bound for a minimal vanishing sum.
R2379 and R2402 cover the five-term and box implications.
The current C901 v631 body with a single final line feed matches the revised digest in R2415.
Its comparison records that (1) and the half-integer argument inspected in R2414 are unchanged.
The factor qualification concerns rational rescaling, and this use measures the primitive integer minimum.
For C855 v2 I retained R1086's capacity and arithmetic inputs and checked that ordinary norm descent changes the squared raw quantity by $1/f^2$ in its notation.
This allows the actual degree $d$ even if a positive integral power of $z$ has smaller degree over $\mathbb Q$.

I used Ope26u's arithmetic Jacobian inequality at statement and applicability depth, with the finite family fixed before the place choices.
The final theorem comparison supplies no separate challenge check of that declaration.
The ND26 inspections concern Hexagon 2612.05226v1 and retain the sufficient alternative covering estimate in §2 and the closed-disc argument in §3.
The two Witt steps depend on the Ser26 transcription, the reported build and external kernel checks, and correspondence of the matching solution export to the pinned release.
Reference traversal supplies no type check.
The earlier house bound uses Dim19 v1, Theorem 1 at statement depth.
I reused these local inspections without reopening original sources, re-auditing every transitive proof or running a proof assistant.

The positive gap for roots of six-term rational parents failing signed reciprocity follows by taking a sequence of counterexamples to any such gap and restoring the original positions in (2).
It concerns $m(P_\alpha)$ and gives no bound for an arbitrarily rescaled rational factor.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1025 v2 setting](../../claims/Yin_C_G1025_v2.md#origin) | I checked the roles of the five-term comparison and triangular-face precedent. |
| [Finding](#finding) | [C1025 v2 statement](../../claims/Yin_C_G1025_v2.md#statement) | I checked the sequence quantifiers, arbitrary rational data, measure convention and (1) through (7). |
| [Finding](#finding) | [C1025 v2 compression](../../claims/Yin_C_G1025_v2.md#compression) | I checked the power fields, unique residue, rank, minors and successive norms. |
| [Finding](#finding) | [C1025 v2 lift](../../claims/Yin_C_G1025_v2.md#lift) | I checked the subsequence, dimension, support lattice and width bounds. |
| [Finding](#finding) | [C1025 v2 cuts](../../claims/Yin_C_G1025_v2.md#cuts) | I checked geometric coprimality, the full orbit, proper sections, branch weights and vertex count. |
| [Finding](#finding) | [C1025 v2 octahedron](../../claims/Yin_C_G1025_v2.md#octahedron) | I checked the normal cones, edge ratios and Laurent irreducibility on a triangular face. |
| [Finding](#finding) | [C1025 v2 branch](../../claims/Yin_C_G1025_v2.md#edge) | I checked both extreme rows, reversal, the common formal solution and finite orders. |
| [Finding](#finding) | [C1025 v2 levels](../../claims/Yin_C_G1025_v2.md#levels) | I checked the sole interior monomial and both cases for a middle binomial. |
| [Finding](#finding) | [C1025 v2 elimination](../../claims/Yin_C_G1025_v2.md#elimination) | I checked (9), both row identities, cancellations and all surviving denominators. |
| [Finding](#finding) | [C1025 v2 box](../../claims/Yin_C_G1025_v2.md#box) | I checked pairwise widths, integrality, noncollision, specialization and the original tail. |
| [Finding](#finding) | [C1025 v2 example](../../claims/Yin_C_G1025_v2.md#example) | I checked the Minkowski sum, height obstruction, annihilator and primitive relation. |
| [Finding](#finding) | [C1025 v2 separation](../../claims/Yin_C_G1025_v2.md#ends) | I checked the square mass, largest modulus, half-integer center and integer division. |
| [Finding](#finding) | [C1025 v2 approximations](../../claims/Yin_C_G1025_v2.md#large) | I checked the absolute, relative and angular errors, uniform decay and strict coefficient inequality. |
| [Finding](#finding) | [C1025 v2 scope](../../claims/Yin_C_G1025_v2.md#scope) | I checked the exact source limits and the consequence for parents failing signed reciprocity. |
| [Finding](#finding) | [C944 v6 powers](../../claims/Yin_C_G0944_v6.md#compression) | I checked (3) and (4) at a minimizing power over the abelian closure. |
| [Finding](#finding) | [C944 v6 lower](../../claims/Yin_C_G0944_v6.md#statement) | I applied (1) with six terms and rational ratios at the original span. |
| [Finding](#finding) | [C944 v6 minors](../../claims/Yin_C_G0944_v6.md#dependence) | I checked the projective minor comparison on the five independent rows. |
| [Finding](#finding) | [C944 v6 gaps](../../claims/Yin_C_G0944_v6.md#coefficients) | I checked the gap estimate on the actual primitive vector. |
| [Finding](#finding) | [C944 v7 upper](../../claims/Yin_C_G0944_v7.md#statement) | I checked (1) for the full minimal sum and every fixed positive exponent. |
| [Finding](#finding) | [C944 v4 coordinates](../../claims/Yin_C_G0944_v4.md#coordinates) | I checked (6) at the compressed span over the rationals. |
| [Finding](#finding) | [C944 v4 cosets](../../claims/Yin_C_G0944_v4.md#component) | I checked the full-rank argument for a rational factor through the point. |
| [Finding](#finding) | [C901 v622 basis](../../claims/Yin_C_G0901_v622.md#basis) | I checked the lattice basis and the primitive torus for six pairings. |
| [Finding](#finding) | [C901 v622 sections](../../claims/Yin_C_G0901_v622.md#cuts) | I checked the componentwise degree count with one unused character. |
| [Finding](#finding) | [C901 v622 polygon](../../claims/Yin_C_G0901_v622.md#polygon) | I checked the geometric precedent for vertex counting and opposite edges. |
| [Finding](#finding) | [C901 v622 pentagon](../../claims/Yin_C_G0901_v622.md#pentagon) | I checked the five-term order comparison as context for the new branch analysis. |
| [Finding](#finding) | [C345 v1000 degree](../../claims/Yin_C_G0345_v1000.md#cuts) | I used the proper projective section bound on each integral component. |
| [Finding](#finding) | [C345 v1000 attribution](../../claims/Yin_C_G0345_v1000.md#decision-width-and-prescribed-residue) | I checked the recorded inspection of Exercise 18.6.J on page 520. |
| [Finding](#finding) | [C901 v632 triangle](../../claims/Yin_C_G0901_v632.md#triangle) | I compared the simple-root argument with the ambient Laurent proof. |
| [Finding](#finding) | [L462 v202 precedent](../../ledger/Yin_L_G0462_v202.md#isogenies) | I checked the triangle propagation and injective substitution as provenance. |
| [Finding](#finding) | [C901 v625 independence](../../claims/Yin_C_G0901_v625.md#statement) | I checked (1) for all proper sublists with unrestricted integral exponents. |
| [Finding](#finding) | [C901 v625 evidence](../../claims/Yin_C_G0901_v625.md#scope) | I checked the retained source limits of the five-term result. |
| [Finding](#finding) | [C901 v628 specialization](../../claims/Yin_C_G0901_v628.md#statement) | I checked (1) with partial degree four, rational coefficients and phases one. |
| [Finding](#finding) | [C901 v628 uniformity](../../claims/Yin_C_G0901_v628.md#scope) | I checked uniformity in the two steps and the inherited source limits. |
| [Finding](#finding) | [C901 v631 pairs](../../claims/Yin_C_G0901_v631.md#statement) | I checked (1) for three pairs with arbitrary common divisor. |
| [Finding](#finding) | [C901 v631 centers](../../claims/Yin_C_G0901_v631.md#extension) | I checked the square-root transfer with the same threshold. |
| [Finding](#finding) | [C901 v631 width](../../claims/Yin_C_G0901_v631.md#limits) | I checked the relative width requirement and source qualifications. |
| [Finding](#finding) | [C855 v2 descent](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I checked (SC17) and (SC20) for a nontorsion unit of its actual degree. |
| [Finding](#finding) | [C855 v2 inputs](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | I identified the capacity, integrality and ordinary norm inputs to the unit estimate. |
| [Finding](#finding) | [C855 v2 adoption](../../claims/Yin_C_G0855_v2.md#decision-whole-independent-review-2026-11-04) | I checked the selected universal raw bound and its distinction from the total measure question. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and natural logarithm conventions. |
| [Finding](#finding) | [Den09 formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local derivation after removing zero roots. |
| [Finding](#finding) | [Hay59 Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) with multiplicity and boundary zeros. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimum, finite contributions and local weights. |
| [Finding](#finding) | [Smy71 reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 and the exclusions. |
| [Finding](#finding) | [AD07 theorem](../literature/AD07/Yin_U001.md#theorem-1-3) | I checked the degree factor and the discriminant qualification in the ESI version. |
| [Finding](#finding) | [AD07 base](../literature/AD07/Yin_U001.md#rational-base) | I checked passage to a finite abelian field containing the quadratic base. |
| [Finding](#finding) | [AD07 estimates](../literature/AD07/Yin_U001.md#fixed-base-estimates) | I checked the corrected final orders and the unspecified constant at the fixed base. |
| [Finding](#finding) | [GL01 product](../literature/GL01/readme.md#edition) | I checked the attribution to Ostrowski in the author copy, Lemma 1. |
| [Finding](#finding) | [Vak25 draft](../literature/Vak25/readme.md#edition) | I checked the draft date and the correspondence of page 520. |
| [Finding](#finding) | [Hun74 criterion](../literature/Hun74/readme.md#eisenstein) | I checked the attribution and the prime dividing the constant term exactly once in Theorem III.6.15. |
| [Finding](#finding) | [Ope26u inequality](../literature/Ope26u/Yin_U001.md#jacobian) | I checked the finite list and eventual choice of the index at each place. |
| [Finding](#finding) | [Ope26u verification](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | I checked the scope of the comparison for the intermediate declaration. |
| [Finding](#finding) | [ND26 edition](../literature/ND26/readme.md#edition) | I checked the exact Hexagon version and the two-step input. |
| [Finding](#finding) | [ND26 reviews](../literature/ND26/readme.md#independent) | I identified the separate section findings and their limits. |
| [Finding](#finding) | [ND26 asymmetry](../literature/ND26/Yin_U001.md#nd26-u001) | I checked the field dependence and normalization of Theorem 2.1. |
| [Finding](#finding) | [ND26 coverage](../literature/ND26/Yin_U001.md#conclusion) | I checked the scope of (2.1) with the sufficient covering estimate. |
| [Finding](#finding) | [Ser26 Witt](../literature/Ser26/Yin_U001.md#verification) | I checked the stated source, export and external verification limits. |
| [Finding](#finding) | [Smy08 house](../literature/Smy08/Yin_U001.md#smy08-house) | I checked the statement-level evidence for Dim19 v1, Theorem 1. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | I checked the unit floor, ordinary descent and accepted capacity and arithmetic inputs. |
| [Finding](#finding) | [R2359](Yin_R_G2359_v1.md#finding) | I checked the scope of the C944 v6 proof and its separate hypotheses. |
| [Finding](#finding) | [R2353](Yin_R_G2353_v1.md#finding) | I checked coverage of the varying-field degree estimate used in C944 v6. |
| [Finding](#finding) | [R2355](Yin_R_G2355_v1.md#finding) | I checked the underlying orbit estimate at primitive width. |
| [Finding](#finding) | [R2358](Yin_R_G2358_v1.md#finding) | I checked the scope of the transfer to varying fields and projective coefficients. |
| [Finding](#finding) | [R2356](Yin_R_G2356_v1.md#finding) | I checked coverage of the coordinate construction and the coset argument. |
| [Finding](#finding) | [R2365](Yin_R_G2365_v1.md#finding) | I checked the upper span bound on minimal vanishing sums and its Jacobian input. |
| [Finding](#finding) | [R2375](Yin_R_G2375_v1.md#finding) | I checked coverage of the primitive lattice and proper cuts. |
| [Finding](#finding) | [R2343](Yin_R_G2343_v1.md#finding) | I checked the earlier limits of the projective section attribution. |
| [Finding](#finding) | [R2379](Yin_R_G2379_v1.md#finding) | I checked coverage of the uniform five-term implication. |
| [Finding](#finding) | [R2402](Yin_R_G2402_v1.md#finding) | I checked coverage of the nonzero box specialization. |
| [Finding](#finding) | [R2414](Yin_R_G2414_v1.md#finding) | I checked coverage of (1), half-integer centers and the primitive normalization qualification. |
| [Finding](#finding) | [R2415](Yin_R_G2415_v1.md#finding) | I checked the v631 digest comparison and the triangle argument in v632. |
| [Finding](#finding) | [R2334](Yin_R_G2334_v1.md#finding) | I checked the stated two-step specialization and the limits of export comparison. |
| [Finding](#finding) | [R2337](Yin_R_G2337_v1.md#finding) | I checked the scope of the asymmetric estimate and its sufficient covering bound. |
| [Finding](#finding) | [R2340](Yin_R_G2340_v1.md#finding) | I checked the closed-disc qualification and the orbit discriminant scope in §3. |
| [Finding](#finding) | [R2338](Yin_R_G2338_v1.md#finding) | I checked coverage of the relative discriminant inequality in §4. |
| [Finding](#finding) | [R2339](Yin_R_G2339_v1.md#finding) | I checked the scope of the geometric and cyclic cover results in §§5–6. |
| [Finding](#finding) | [R2341](Yin_R_G2341_v1.md#finding) | I checked the conditional scope of the fixed-polynomial assembly in §7. |
