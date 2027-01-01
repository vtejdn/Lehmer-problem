---
author: Yin
---

# Independent review of the six powers in C1025 v2

## Finding

I found no mathematical gap in (1) through (7), the angular estimate, the geometric example or the stated consequence for relations failing signed reciprocity at the input scopes below.
The argument gives necessary conditions on a sequence already carrying rational relations on at most six powers.
The signed case and the existence of such a multiple for a general shrinking sequence remain open.

I completed this intermediate review for Sheng Yin (Yin) at 2027-01-01T10:21 UTC as a delegated Codex reviewer in a fresh isolated context with no role in proof development or repair.
I checked the entire working [C1025 v2](../../claims/Yin_C_G1025_v2.md#statement) at SHA-256 `11803C607787A46287F49CC66556692EE90E5B6E04AC5995B79342DA0BA17832`.
I received the fixed input, the objective, the review scope and the main agent's startup information.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories and selectors withheld.
I then compared the fixed input decisions, applicable review findings and bindings, and local source inspections.
I used no development dialogue, author defense or earlier review of this candidate.
This finding makes no Claim adoption or Task decision.

### Measure, compression and the two height bounds

Removing a power of the variable preserves the boundary modulus.
In the centered Jensen formula each interior zero cancels its term in the logarithm of the center value, with multiplicity, and boundary zeros give integrable singularities with zero correction.
This leaves the logarithm of the absolute leading coefficient and all positive root logarithms.
Dividing by the actual degree gives the absolute height.
Since both extreme integer coefficients of the primitive minimum have modulus below two eventually and are nonzero, the root is a unit.
Eventually \(\exp\mu\) lies below the real root greater than one of \(X^3-X-1\), so Smy71 gives a \(\mathbb Q\)-embedding that inverts \(\alpha\) and its powers.

For a minimizing \(q\), the conjugate ratios over \(\mathcal A(\alpha^q)\) form a subgroup of the \(q\)-th roots of unity of order \(\ell\), since the base contains those roots.
Thus \(\ell\mid q\), the group fixes \(z\), and \(\mathcal A(z)=\mathcal A(\alpha^q)\).
The relative degree over the latter field gives a lower bound \(\ell\) for the degree over \(\mathbb Q(z)\), and \(X^\ell-z\) gives the upper bound.
The Galois intersection formula over \(\mathcal A\) gives \(\deg\alpha=e\ell D\), hence \(d=eD\) and \(d h(z)=\mu\).
Inclusion and minimality give relative degree \(D\) at every nonzero power of \(z\), also for negative powers by inversion.
The AD07 bound for \(D h(z)=\mu/e\) has a positive minimum on each bounded range of \(D\).
It forces \(D\to\infty\), \(e\ll(\log D)^4\) and \(h(z)\gg1/(D(\log D)^4)\).

C901 v625 (1) uniformly excludes rational dependence on any list of up to five distinct integral powers of \(\alpha\) on the tail, so the relation has six terms of rank five.
Grouping all exponents, including negative ones, by their residues modulo \(\ell\) gives separate zero sums by the power basis over \(\mathbb Q(z)\).
Minimality leaves one class, and removing the common factor preserves the entire rational kernel.
The original span in C944 v6 and v7 is \(\ell W\).
The ratio field has relative degree one and the actual summands have no proper zero sum.
Thus \(\ell W h(\alpha)=Wh(z)\) dominates \(\log D\) and is \(o(D^\eta)\) for every fixed \(\eta>0\).
Since \(F(z)=0\), \(W\ge d\), and the lower height bound gives \(W\le D^{1+o(1)}\).
Primitivity makes every finite contribution to the projective coefficient height zero, so C944 v6 gives \(L\gg\log D\).

The embedding matrix of the power basis preserves rank, so five independent rows give the coefficient line by cofactors.
Each row costs at most \(Wh(z)\) in height, with a single additional \(\log(5!)\) for the determinant expansion at infinity.
For each successive gap the upper block shifted to exponent zero is a nonzero algebraic integer.
When \(|\tau z|>1\), the opposite block bounds its modulus by \(\|F\|_1|\tau z|^{-(n_{j+1}-n_j)}\).
The remaining embeddings cost at most the coefficient sum each.
Taking norms and summing gives \(Wh(z)\le5\log\|F\|_1\).
Together with \(\log d\sim\log D\) and \(\log\|F\|_1\le L+\log6\), these estimates prove both comparisons in (3).

### Lifting and the count of conjugates

The eliminations in C944 v4 preserve the six pairings and spanning rows.
Their number is bounded by the initial dimension five, so changes of basis of size at most \(D^{o(1)}\) preserve the size bounds.
A zero lower limit for \(\log\nu(w)/\log D\) in the notation of C944 v4 would allow one more elimination on a subsequence.
Rank one would give a nonzero equation of degree at most \(D^{o(1)}\) for a nonzero power of \(z\), contrary to (1).
The Euclidean and maximum norms differ by bounded factors here.

Translate an exponent of \(J\) to zero and split the quotient by cosets of the lattice generated by the differences in the support of \(J\).
Every occupied coset of the product vanishes separately at \(p\), forcing full rank by the original subsum condition.
Maximal forms multiply without vanishing, so faces add and the coordinate widths bound both cleared degrees by \(D^{o(1)}\).
Inversion and rationality put the full orbit of \(p\) on both divisors.
A single nonzero coordinate exponent gives at least \(D\) distinct tuples.
In the nonassociate case a common geometric factor would give a rational common nonunit by taking the product of its distinct conjugates after normalizing the least exponent and its coefficient.
The quotients are invariant as well.

For a proper section of an integral projective component of dimension \(m>0\), the Hilbert polynomial difference at shift \(B\) has leading coefficient \(B\deg(V)/(m-1)!\).
The principal ideal has minimal primes of height one, and dropping multiplicities and boundary components only decreases the degree sum.
The initial intersection thus has dimension \(r-2\) wherever nonempty in the torus and total degree at most \(D^{o(1)}\).

Completing the orthogonal lattice basis by a row pairing to one with \(w_0\) gives covolume \(\|w_0\|_2\) and exactly the required one-dimensional torus.
In the shortest vector induction each reduced lift has parallel part at most half the shortest length and hence length at most \(2/\sqrt3\) times its projection.
This proves the product bound for a basis.
Division of the column by its gcd preserves distinctness of the six pairings, so the torus meets \(J=0\) in a finite set.
Every positive-dimensional component admits a proper cut retaining all its marked conjugates.
Each chosen binomial vanishes identically on every descendant, so its index cannot be used twice.
Dividing degrees by the product of the bounds used along each branch makes the total weight nonincreasing.
At most \(r-2\) indices are used, so the product is at most \(D^{-\rho}\prod_i B_i\ll_r D^{-\rho}\|w_0\|_2\), including the empty product for \(r=2\).
The resulting \(D^{1-\rho+o(1)}\) count contradicts the orbit size and proves reciprocity of \(J\) on the extracted tail.

### Six vertices in dimension three

Opposite pairs of vertices of \(Q\) span the space about its center.
Perturbing a functional exposing a vertex of \(Q\) to expose a single vertex of the other summand gives a vertex of \(P\) with unique decomposition.
Thus \(2r\le6\).
At equality all six support points are vertices and the three pairs of \(Q\) give an affine octahedron.
Each normal cone at a vertex of \(Q\) contains exactly one corresponding vertex cone of \(P\).
The latter contains a dense subset of the former by generic exposure of the other summand, so closure gives equality.
This proves the required face incidences without presupposing central symmetry of \(P\).

The endpoint differences in either summand are nonnegative fractions of each oriented edge.
Telescoping around a triangle makes the three fractions equal by linear independence of two directions.
At each vertex a third pair connects even incident edges with opposite other ends through two triangles.
Connectivity and exposure of every summand vertex therefore give two translates of scaled copies of \(P\).
If both scales were positive, two nonunit face polynomials would multiply to the trinomial at the three affinely independent vertices of a triangle.

The cleared inverse basis map preserves distinct monomials and every nonunit factor.
After the shift the resulting trinomial is \(a+bX^m+cY^m\) with \(abc\ne0\).
The minimum \(Y\)-degrees add to zero, so one can shift both factors to minimum zero without changing the product.
After dividing the trinomial by \(c\), the leading coefficients of the factors are units.
Reduction of the monic factors at a simple nonzero root of \(a+bX^m\) gives powers of \(Y\) over the fraction field in the remaining variable.
Two positive degrees would give a repeated linear factor of the constant coefficient, and a monic degree zero factor is a unit.
Thus \(Q'\) is a point and \(G\) inherits reciprocity.

### All rows of a planar support

An edge of \(Q\) and its opposite force two edge rows of \(P\) under a unimodular choice of coordinates.
With no interior terms the two heights suffice, including the splits \(2+4,3+3,4+2\).
With interior terms one can put a binomial at the bottom by reversing heights.
Additivity of minimum degree gives polynomial quotients in \(Y\) for both \(U\) and \(U^*\) by \(J_0\).
The edge row of \(J_0\) has a nonzero root \(\xi\).
Simplicity in \(A\) gives both the invertible coefficient in the branch recursion and a nonzero value of \(U/J_0\) at \((\xi,0)\).
Hence the resulting formal unit \(x(Y)\) lies on both equations.
A constant branch would give a common rational minimal polynomial factor of all the rows of \(J_0\), contradicting irreducibility and full rank.
Thus \(0<s<\infty\), and substitution multiplies the multiplicity at \(\xi\) by \(s\) even for Laurent rows.
The Euler derivatives give the ordinary Vandermonde system on distinct integer exponents, bounding multiplicity by the term count minus one.

With one interior monomial its order forces \(s=i\).
The reversed trinomial has multiplicity \(a=1\) or \(2\) at \(\xi\), so \(ai=N-i\).
For two terms together at height \(i\), a nonzero \(M(\xi)\) gives \(s=i<N\).
The simple reversed bottom then requires \(M^\iota(\xi)\ne0\) and \(s=N-i\).
If \(M(\xi)=0\), its contribution has order at least \(s+i\), forcing \(s\ge N\) and then \(M^\iota(\xi)=0\).
The two vanishing conditions on this binomial force \(\xi^{2a}=1\) for its positive exponent difference \(a\).
Rationality now gives \(B(\xi)=0\) by conjugation, producing a forbidden constant branch.

At two different heights the simple bottom rows give \(s=i=N-j\).
In (9) the coefficients at height \(i\) are both \(cfX^{u-v}\) before subtraction and the coefficient at \(j\) becomes \(f^2-c^2\).
If \(V_0=0\), the strict inequality \(j<N\) forces \(f^2=c^2\), and finite order of every nonzero substituted row forces \(V_N=0\).
This gives the stated Laurent associate identity.
Otherwise \(1\le a=\operatorname{ord}_\xi V_0\le3\).
For \(f^2\ne c^2\), cancellation requires \(ai=j\), giving \(N/i=3\) or \(4\).
For \(f^2=c^2\), the row \(V_N\) must survive and \(N/i=a-\operatorname{ord}_\xi V_N>2\), hence \(N/i=3\).
This exhausts the possibilities and gives (8a) in either orientation whenever association fails.

### Returning to the given powers

The two independent normals give an injective affine map taking the six rows to integral points of \([0,4]^2\).
The difference lattice has rank two because the support spans the plane.
For its triangular basis the first coordinate of any difference gives \(|u|\le4\), and \(|y-uc|\le4+4(b-1)=4b\) gives \(|v|\le4\).
Since these inequalities hold for every pair, each coordinate range has width at most four.
The inverse linear map followed by pairing with \(w\) takes integer values on the generating differences, hence on the entire lattice.
Its basis values are admissible integer steps, and removing the two coordinate minima costs only a monomial.
The original distinct pairings ensure the specialization is nonzero.
C901 v628 (1) with \(b=4\), field degree one and phases one contradicts \(m(P_z)=\mu\to0\) on any infinite subsequence of this kind.

Inversion twice forces the scalar of association to square to one.
The extreme exponents after specialization force the shift \(W\), and ordering gives \(n_j+n_{5-j}=W\) and \(q_j=\epsilon q_{5-j}\) with a single sign \(\epsilon\).
This implies the claimed sums of the original \(N_j\) on restoring \(\ell\) and \(N_0\).
Every infinite subsequence admits a further one with the conclusion, excluding an infinite sequence of failures even though \(\rho\) may vary.
A sequence violating a uniform lower bound for \(m(P_\alpha)>0\) at roots of six-term rational Laurent polynomials failing signed reciprocity would contradict this pairing.

In the example, adding the rectangle and triangle gives the listed six vertices with unequal horizontal lengths even at \(M=3\).
The intermediate heights violate \(2i=N\).
The primitive annihilator of the chosen column has maximum norm \(2^M+1\).
In any fixed box three differences have a bounded integral dependence by minors in rank two, a nonzero column in rank one or a zero row in rank zero.
For the three displayed differences its paired sum could vanish only if the vector sum vanished, since its norm is \(O_B(M)\).
The relation lattice is generated by \((1,3M,-M)\), which precludes a uniform bound.
This tests the geometric condition alone.

### End conditions and numerical constants

For the unrotated reciprocal endpoint in C855 v2, pairing opposite logarithms for powers two and four gives \(\Phi_1(t)\le-t+dt^2/2+10E_2\), where \(E_2\) sums the positive logarithms squared.
At \(t=1/d\) the nonnegative Hankel lower bound gives \(dE_2\ge1/20\).
In ordinary norm descent the square sum is multiplied by \(e/f\) and the degree by \(1/(ef)\) in the notation of (SC18).
Thus the squared raw norm can only decrease, and the nonreciprocal endpoint also exceeds the required floor by Smyth and Cauchy–Schwarz.
This checks why (SC20) applies at the actual degree of \(z\) even if a power has smaller degree over \(\mathbb Q\).

Finite places vanish for the unit and (SC17) counts both embeddings at every complex place.
Inversion therefore gives \(\sum_{u_\tau>0}u_\tau^2\ge1/(20d)\), and \(\sum_{u_\tau>0}u_\tau=\mu\).
Bounding the first sum by \(\lambda\mu\) proves the maximum estimate.
Discarding the positive logarithms below \(1/(40d\mu)\) costs at most \(1/(40d)\) in square sum, retaining the threshold itself.

At a maximum the leading coefficient has modulus at least one, so \(k\lambda\le L+\log5\).
Using (3) gives \(k/W\ll h(z)/\lambda\le20\mu^2\) with an absolute implied constant.
For \(\theta^2=z\), doubling the positions and subtracting \(W\) gives the three distinct positive distances \(W-2t,W-2k,W\) and their negatives.
The degree at most doubles and the height halves, so \(m(P_\theta)\le\mu\).
For three pairs C901 v631 (1) needs only the indicated ordering and relative width, with arbitrary common divisor even when \(W\) is odd.
Equality at its width threshold would already imply independence.
Thus \(t>\sigma W/2=2\delta W\) with the absolute \(0<\delta=\sigma/4<1/4\), while ordering gives \(t<W/2\) and the small ratio gives \(k<\delta W\) eventually.
Monic division gives integral divisibility and (3) gives the asserted absolute coefficient bound at these ends.

Dividing \(F(\gamma)\) by \(\gamma^{W-k}\) and multiplying \(F(\gamma^{-1})\) by \(\gamma^k\) isolate the two expressions in (6).
They agree up to the common sign, and the four remaining exponents after either shift are at most \(k-t\).
The separate coefficient bounds give the factor four, and division by \(q_5\gamma^k\) or \(q_0\gamma^k\) gives the bound \(\|F\|_1\exp(-tu_\tau)\).
The threshold on \(Wu_\tau\) absorbs \(H\) at cost \(\delta Wu_\tau/4\).
Normalizing the nonzero \(R\gamma^{-k}\) costs at most a factor two by the reverse triangle inequality.
For fixed \(c>0\), \(cW/d=cWh(z)/\mu\gg_c H/\mu\) dominates \(H\) by a factor tending to infinity.
Since \(t-k>\delta W\) and \(H\ge\log d\), the absolute error is \(o(d^{-A})\) for each fixed \(A>0\), uniformly on the stated set.
At \(c=(\log2)/8\) the exponent loss is \(\sigma W\log2/(32d)\).
This set eventually includes a maximum, where \(|q_4|\le|q_5|\) would give error at least \(\exp(k\lambda)-1\ge1/(20d\mu)\).
This contradicts (7) already at \(A=1\), proving the strict coefficient inequality and \(|R|>1\) for the common target \(R=-q_4/q_5=-q_1/q_0\).

### Source evidence and limits

I found the source identifications and evidence adequate for these uses.
Den09 v1 supplies Haar probability, Hay59 (1.2) supplies the centered formula and boundary argument, and Smy08 supplies the absolute height convention.
I used the published Smy71 threshold on page 169.
For AD07, ESI 1848, Theorem 1.3, a finite abelian subfield containing the relative minimum coefficients and \(\mathbb Q(\sqrt5)\) preserves \(D\) and gives base discriminant five.
With \(B=\log(2D)\) and \(b=\log\log(5D)\), I checked the corrected final estimates in the local inspection, including the factor \(C\) in the ramified denominator, the squared logarithm in the unramified threshold and the ratio of \(B^5/b^4\) to \(B^9/b^7\) for \(D h(z)\).
Only an unspecified absolute constant is needed.
The determinant and ramification inputs retain their recorded depth.
GL01 and Hun74 give attributions for arguments supplied locally.
The Vak25 page 520 statement check is recorded in the C345 v1000 decision.
R2343 checked the section calculation and edition note, leaving the private text outside its inspection.

The mathematical bodies of C944 v6, C944 v7, C901 v625 and C901 v628 through the final newline before assessment match the SHA-256 values in R2359, R2365, R2379 and R2402 respectively.
I used these fixed theorems at the checked interfaces, retaining the separate inputs of the lower span proof and R2402's direct check of the local formulas where an earlier digest differed.
For C901 v631, replacing only the phrase “the primitive integer representative of each irreducible rational Laurent factor” by “each irreducible factor” in memory reproduces the 10,881-byte input and digest of R2414.
The three-pair independence assertion and half-integer transfer are unchanged.
The current normalization agrees with the qualification in that finding.
I relied on R1086 for the recorded capacity and arithmetic inputs to the unconditional unit estimate.

The Ope26u Jacobian statement permits place choices after a fixed finite list is specified.
In the upper span argument the field cost with exponent \(\eta/(4r)\) is \(O(D^{\eta/2}\log D)\) against a putative scale at least a constant times \(D^\eta\).
I retain statement and applicability evidence for the Jacobian declaration, with no separate challenge comparison for it.
The ND26 inspections concern Hexagon 2612.05226v1.
The two Witt steps retain the Ser26 transcription at `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`, the reported external build and kernel checks, and the assumed correspondence of the release and matching export.
Reference traversal supplies no type check.
The earlier house bound retains Dim19 v1 Theorem 1 at statement depth.
I used local evidence without accessing private originals, replaying formal checks or independently reauditing the entire transitive chain.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Geometric motivation](../../claims/Yin_C_G1025_v2.md#origin) | I separated the two precedents from the six-term proof. |
| [Finding](#finding) | [Six powers](../../claims/Yin_C_G1025_v2.md#statement) | I checked all quantifiers, normalizations, inequalities and constants in (1) through (7). |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G1025_v2.md#compression) | I checked the fields, kernel, minors and five norm comparisons. |
| [Finding](#finding) | [Lift](../../claims/Yin_C_G1025_v2.md#lift) | I checked (8), full rank, coset vanishing and the degree bounds. |
| [Finding](#finding) | [Proper cuts](../../claims/Yin_C_G1025_v2.md#cuts) | I checked descent of common factors, branch weights and the orbit count. |
| [Finding](#finding) | [Octahedron](../../claims/Yin_C_G1025_v2.md#octahedron) | I checked the cones, edge ratios, faces and trinomial irreducibility. |
| [Finding](#finding) | [Edge branch](../../claims/Yin_C_G1025_v2.md#edge) | I checked both orientations, divisibility, formal uniqueness and finite orders. |
| [Finding](#finding) | [One height](../../claims/Yin_C_G1025_v2.md#levels) | I checked the trinomial multiplicity and both middle binomial cases. |
| [Finding](#finding) | [Two heights](../../claims/Yin_C_G1025_v2.md#elimination) | I checked (9), vanishing row cases and both coefficient alternatives. |
| [Finding](#finding) | [Original exponents](../../claims/Yin_C_G1025_v2.md#box) | I checked the lattice widths, integer steps, specialization, sign and full tail. |
| [Finding](#finding) | [Hexagon](../../claims/Yin_C_G1025_v2.md#example) | I checked the Minkowski sum, heights, annihilator and dependence obstruction. |
| [Finding](#finding) | [End separation](../../claims/Yin_C_G1025_v2.md#ends) | I checked the square mass, leading term, doubled positions and integral multiple. |
| [Finding](#finding) | [Large embeddings](../../claims/Yin_C_G1025_v2.md#large) | I checked both errors, the angle, uniform decay and the strict ratio. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1025_v2.md#scope) | I checked the inherited evidence and the consequence outside signed reciprocity. |
| [Finding](#finding) | [C901 v622 polygon](../../claims/Yin_C_G0901_v622.md#polygon) | I checked the vertex count and the role of opposite edges. |
| [Finding](#finding) | [C901 v622 pentagon](../../claims/Yin_C_G0901_v622.md#pentagon) | I checked the five-term edge comparison as motivation. |
| [Finding](#finding) | [L462 v202](../../ledger/Yin_L_G0462_v202.md#isogenies) | I checked the triangle and lattice arguments as geometric precedent. |
| [Finding](#finding) | [C944 v6 powers](../../claims/Yin_C_G0944_v6.md#compression) | I checked (3) and (4) for a minimizing exponent and every further power. |
| [Finding](#finding) | [C901 v625](../../claims/Yin_C_G0901_v625.md#statement) | I checked uniform independence over the rationals for up to five distinct integral powers in (1). |
| [Finding](#finding) | [C944 v6 bounds](../../claims/Yin_C_G0944_v6.md#statement) | I checked both lower bounds in (1) at the original span. |
| [Finding](#finding) | [C944 v7](../../claims/Yin_C_G0944_v7.md#statement) | I checked (1) for the actual minimal zero sum at fixed term count six. |
| [Finding](#finding) | [C944 v6 minors](../../claims/Yin_C_G0944_v6.md#dependence) | I checked the embedding rank and local determinant costs. |
| [Finding](#finding) | [C944 v6 gaps](../../claims/Yin_C_G0944_v6.md#coefficients) | I checked the product formula and primitive rational height. |
| [Finding](#finding) | [C944 v4 coordinates](../../claims/Yin_C_G0944_v4.md#coordinates) | I checked the subsequence and rank alternatives of (6). |
| [Finding](#finding) | [C944 v4 component](../../claims/Yin_C_G0944_v4.md#component) | I checked the coset argument for a rational factor through the point. |
| [Finding](#finding) | [C901 v622 basis](../../claims/Yin_C_G0901_v622.md#basis) | I checked the basis product and the exact torus for a primitive direction. |
| [Finding](#finding) | [C901 v622 cuts](../../claims/Yin_C_G0901_v622.md#cuts) | I checked geometric coprimality and the unused index for six terms. |
| [Finding](#finding) | [C345 v1000 section](../../claims/Yin_C_G0345_v1000.md#cuts) | I checked the Hilbert polynomial difference and boundary removal. |
| [Finding](#finding) | [C345 v1000 decision](../../claims/Yin_C_G0345_v1000.md#decision-width-and-prescribed-residue) | I verified the recorded Vak25 statement check. |
| [Finding](#finding) | [C901 v632 triangle](../../claims/Yin_C_G0901_v632.md#triangle) | I checked the monic reduction in the ambient Laurent ring. |
| [Finding](#finding) | [C901 v628](../../claims/Yin_C_G0901_v628.md#statement) | I checked (1) for rational coefficients, partial degrees at most four and trivial phases. |
| [Finding](#finding) | [C855 v2 A](../../claims/Yin_C_G0855_v2.md#statement) | I checked the raw norm and its degree convention for units. |
| [Finding](#finding) | [C855 v2 endpoint](../../claims/Yin_C_G0855_v2.md#argument) | I checked the unrotated comparison and the optimization through (SC15). |
| [Finding](#finding) | [C855 v2 descent](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I checked (SC17) through (SC20) for every actual unit degree. |
| [Finding](#finding) | [C855 v2 inputs](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | I identified the unconditional capacity and arithmetic inputs. |
| [Finding](#finding) | [C855 v2 decision](../../claims/Yin_C_G0855_v2.md#decision-whole-independent-review-2026-11-04) | I checked adoption of the raw bound with R1086. |
| [Finding](#finding) | [C901 v631](../../claims/Yin_C_G0901_v631.md#statement) | I checked the inclusive threshold and absolute constants for three pairs. |
| [Finding](#finding) | [C901 v631 centers](../../claims/Yin_C_G0901_v631.md#extension) | I checked the square-root transfer for arbitrary parity. |
| [Finding](#finding) | [C901 v631 decision](../../claims/Yin_C_G0901_v631.md#decision-a-uniform-width-for-three-pairs) | I checked the qualification about primitive representatives. |
| [Finding](#finding) | [C901 v625 inputs](../../claims/Yin_C_G0901_v625.md#scope) | I checked the five-term evidence limits. |
| [Finding](#finding) | [C901 v628 inputs](../../claims/Yin_C_G0901_v628.md#scope) | I checked the phase restrictions and nonexplicit constant. |
| [Finding](#finding) | [C901 v631 inputs](../../claims/Yin_C_G0901_v631.md#limits) | I checked the width restriction and inherited arithmetic evidence. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability in v1. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked (1.2) with zero roots removed and boundary zeros allowed. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimum and absolute local weights. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold for the algebraic integer on page 169. |
| [Finding](#finding) | [AD07 U001](../literature/AD07/Yin_U001.md#theorem-1-3) | I checked the degree factor and the base discriminant condition. |
| [Finding](#finding) | [AD07 rational base](../literature/AD07/Yin_U001.md#rational-base) | I checked the finite subextension with the same relative degree. |
| [Finding](#finding) | [AD07 final estimates](../literature/AD07/Yin_U001.md#fixed-base-estimates) | I checked the two corrected comparisons at the quadratic base. |
| [Finding](#finding) | [GL01 Lemma 1](../literature/GL01/readme.md#edition) | I checked the Ostrowski attribution in the author copy. |
| [Finding](#finding) | [Vak25 draft](../literature/Vak25/readme.md#edition) | I checked the edition and page correspondence for Exercise 18.6.J. |
| [Finding](#finding) | [Hun74 III.6.15](../literature/Hun74/readme.md#eisenstein) | I checked the criterion at a simple linear prime. |
| [Finding](#finding) | [Ope26u U001](../literature/Ope26u/Yin_U001.md#jacobian) | I checked the order of the field cost and place choices in (J). |
| [Finding](#finding) | [Ope26u evidence](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | I checked the scope of the final theorem comparison. |
| [Finding](#finding) | [ND26 edition](../literature/ND26/readme.md#edition) | I matched the Hexagon version and the two-step input. |
| [Finding](#finding) | [ND26 inspections](../literature/ND26/readme.md#independent) | I checked the recorded reviews and limits for the inherited estimates. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#verification) | I checked the stated export, release and external kernel assumptions. |
| [Finding](#finding) | [Dim19 via Smy08](../literature/Smy08/Yin_U001.md#smy08-house) | I checked the statement scope of v1 Theorem 1. |
| [Finding](#finding) | [R1086 v1](Yin_R_G1086_v1.md#raw-p2-whole) | I checked coverage of the unit estimate and ordinary norm descent. |
| [Finding](#finding) | [R2343 v1](Yin_R_G2343_v1.md#finding) | I checked the section calculation and the limit on original text inspection. |
| [Finding](#finding) | [R2359 v1](Yin_R_G2359_v1.md#finding) | I checked the lower span synthesis and its separate hypotheses. |
| [Finding](#finding) | [R2365 v1](Yin_R_G2365_v1.md#finding) | I checked the upper span coverage and the unit sum input. |
| [Finding](#finding) | [R2379 v1](Yin_R_G2379_v1.md#finding) | I checked the five-term coverage and the varying-field estimates it uses. |
| [Finding](#finding) | [R2402 v1](Yin_R_G2402_v1.md#finding) | I checked the rational specialization coverage and the earlier formula check. |
| [Finding](#finding) | [R2414 v1](Yin_R_G2414_v1.md#finding) | I checked the three-pair coverage, factor caveat and half-integer transfer. |
