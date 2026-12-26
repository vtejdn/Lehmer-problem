---
author: Yin
---

# Invariant pairs at the square-root scale in C345 v967

## Finding

At 2026-12-26T16:27 UTC I completed an independent review for Sheng Yin of the entire working candidate [C345 v967](../../claims/Yin_C_G0345_v967.md#statement), SHA-256 `B515FC9B904A4253A835E76F71A0B4F49139887EE2B9F8D3633EEB734773EA44`.
I found no mathematical gap in the example, the orbit formulas, the weighted equivalence, the sufficient condition for general pairings or the two-height comparison.

I was the Codex reviewer in a separate context and took no part in developing the proof.
I formed my initial findings from the fixed text, the mathematical contracts and the mathematical passages of the cited inputs before consulting assessment decisions, earlier findings or the inspection history of the sources.
I received no proof-development dialogue or defense.
I then checked the proved selections at the cited versions and the applicable evidence identified below.
I used the existing results at their stated interfaces, including the separately reviewed primitive alternatives and classical exclusion underlying v270.
This review covers the candidate's full reasoning, without a new audit of all antecedent proofs or a completion decision for Lehmer's problem.

### Compression and permutation support

A torsion-quotient class of size \(f\) has product equal to a root of unity times the \(f\)-th power of any member.
Galois transitivity makes \(f\) constant, and a torsion quotient of two products would force a torsion quotient of the representatives.
The product therefore has degree \(\deg(\alpha)/f\) and absolute height \(f h(\alpha)\) for original input \(\alpha\), including finite-place contributions for nonunits.
The conjugates of a positive power are exactly the powers of the conjugates, so its degree drops precisely at a collision.
Some positive power has a collision if and only if a distinct pair has torsion quotient.
Thus a compressed number and every positive power generate the same field.
In the reciprocal case the inverse root already exists, so another conjugate equal to it modulo torsion must coincide with it.

The partner permutation on labels commutes with the Galois action.
Every moved label has a moved partner, excluding a single three-cycle and hence each independently supported natural alternating action of degree at least three.
This argument permits simultaneous actions on several sets.
For paired compressed nontorsion inputs, a bounded subsequence of measures at degrees tending to infinity would satisfy v270 with a single fixed ceiling.
Its independently acting factors have sizes tending to infinity since \(w\le2\) and \(u\ll_M\log^{212}(3D)\).
The contradiction proves divergence of the total measures, including for nonunits.

### The two cubic completions

The cubic has discriminant \(-23\) and absolute root product one.
Its two nonreal roots have modulus \(\theta^{-1/2}\).
For \(g+X^N g^*\) the two exterior poles therefore have radius \(\sqrt\theta\).
For sufficiently large \(N\) the substitution \((s,a,b)=(3,1,N)\) in v391 gives winding number one for \(-g/g^*\), \(N-1\) circle roots and exactly one root in each of two disjoint exterior disks away from the real axis.
The exterior roots are conjugate, hence in one rational factor \(P\), and their moduli tend to \(\sqrt\theta\).
Thus \(m(P)\to\log\theta\).
The direction is primitive for every \(N\), so v383 and v384 give eventual reciprocity, growing half-degree \(n\), separation modulo torsion and the natural alternating action with even flips.
Automorphisms over the abelian base restrict to rational automorphisms of the splitting field.
A spare label absorbs parity, giving both edge signs on every pair and a negative closed walk of length two.
By v54 this gives independence.
For radius \(R\) the \(2(n-2)\) supports meeting just one exterior label each contribute \(2\log R\), and the support of both contributes \(2\log R\) once.
The actual \(4\binom n2\) products consequently have total measure \((2n-3)m(P)\), as in v74 for \(n\ge8\).

For the other placement and sign, take \(N\ge8\).
Then \(F_N=X^Ng-g^*\) satisfies \(F_N(1)=0\), \(F_N'(1)=7-N<0\) and \(F_N(\theta)>0\).
On the circle \(|g|=|g^*|>0\), so Rouché gives \(N+2\) interior roots for \(X^Ng-\lambda g^*\), \(0<\lambda<1\).
Continuity leaves room for at most one exterior root counted with multiplicity at \(\lambda=1\).
It is the simple real root \(\alpha_N\) in \((1,\theta)\).
The sign of \(F_{N+1}(\alpha_N)=(\alpha_N-1)g^*(\alpha_N)<0\) gives increase, and \(g(\alpha_N)=\alpha_N^{-N}g^*(\alpha_N)\) gives the limit \(\theta\).

I checked the three eliminants in v131 by coefficient multiplication and the zero remainders for orders \(3,5,12,30\) at exponents \(1,2,4,6\), respectively.
The substitutions at odd order, order divisible by four and order twice an odd integer preserve primitivity.
The specified exponent is unique modulo each order because \(g\) has no circle zero.
For an arbitrary finite prime list, taking \(A\) large and divisible by the list and by 30 gives \(\Phi_{30}(A)>1\) coprime to \(A\).
At any prime divisor of this value the cyclotomic factors of \(X^{30}-1\) are disjoint by separability, so \(A\) has order 30.
This gives a new prime \(n\equiv1\bmod 30\).
Thus \(N=2n-2\) takes arbitrarily large values divisible by 60, avoiding every additional cyclotomic class.
The inverse of the exterior root must be in the same factor by the unit norm, and every remaining factor has only circle roots and is cyclotomic.
The test in v131 applies to every even delay at least eight.
For the chosen multiples of 60 it excludes all cyclotomic roots except one, so dividing by \(X-1\) leaves the Salem minimal polynomial of degree \(N+2=2n\).
The unique exterior conjugate precludes torsion quotients by transitivity.
The distinct inverse pairs give exactly \(n\) traces.
Primality leaves only the whole set as a nonsingleton block, and v270 at \(M=\log\theta\) supplies the natural \(A_n\) eventually.

### The Salem orbit

For any Salem input of degree \(2n\) with \(n\ge3\), conjugating complex conjugation places its unique unflipped pair at any chosen label.
Products give all double flips, so a third label allows arbitrary signs on a given edge, even for \(n=3\).
Sending the representative at one coordinate of a torsion relation to \(\alpha\) makes every other coordinate neutral and forces that coefficient to vanish.
Thus all signed vectors are distinct modulo torsion, and none gives a torsion value.
Simultaneous negation gives the inverse, and the two labels over each edge are paired equivariantly by their unique support.

Vertex transitivity gives \(nk/2\) edges in the chosen support orbit.
Only the \(k\) incident to the real pair contribute, each with two roots of modulus \(\alpha\).
This gives \(D=2nk\), \(m(y)=2k\log\alpha\) and \(h(y)=(\log\alpha)/n\) on this single orbit.
The polynomial of C901 v462 uses all supports, which need not be assumed to form a single orbit here.
The ratio in (3) retains \(\sqrt{2k/n}\), so recovery in both directions is justified when \(k/n\) is bounded below by a positive constant.
In the prime family \(A_n\) is transitive on unordered pairs, giving \(k=n-1\) and the limit \(\sqrt2\log\theta\).
For fixed \(\varepsilon>0\) and any \(r(D)=o(\log D)\), \(\varepsilon\log D-r(D)\to+\infty\), proving the stated failure of a uniform forcing assertion in the larger range.

### Ordered supports, signs and exchange

For a compressed reciprocal unit \(x\) with \(0<m(x)\le M\), v270 and v274 apply to \(d=\deg x=2ub\) itself.
At fixed \(M\), \(b=d/(2u)\to\infty\) uniformly as \(d\to\infty\), so \(b\ge9\) is available.
The natural alternating group moves any ordered pair to any other within a block, with two spare positions for permutation parity.
In the inversion alternative, after transporting the block and the ordered pair, the kernel corrects either sign independently using a third position.
In the oriented alternative, transport of an entire selection forces the two signs to agree.
Transitivity on the \(2u\) selections realizes either common sign over every block, and the pure alternating lifts prescribe the ordered pair there.
This uses no restriction on the exterior signature and no independent flips in the oriented case.

For every integer \(t\ge2\) the magnitudes \(t,1\) identify the two positions in order.
Each vector and each nonzero sum or difference of two such vectors misses a coordinate in every block because its support has size at most four.
The whole-block relation theorem excludes torsion for each such vector, even across blocks.
Counting \(u\) blocks and \(b(b-1)\) ordered positions in each, (4) gives one orbit of distinct units of degree \(D=cub(b-1)\), with \(c=4\) for even inversions and \(c=2\) for orientations.
No positive power loses degree.
Negation stays in the list and the only label identifications are opposite vectors.

Exchange keeps the sign at each position and swaps just the magnitudes.
Reversing the ordered pair with the signs in reverse order shows membership in that same orbit.
Both orders of applying a signed permutation and exchange attach the same transported sign to each transported position.
The map squares to the identity, respects negation and cannot agree with the original vector up to sign and torsion since \(t>1\).
It therefore gives a fixed-point-free involution on labels.
The stabilizers of the roots \(y\) and \(z\) exchanged by (5) coincide in the splitting group of \(x\).
Their fields agree and contain \(y^t/z=x_i^{t^2-1}\) and \(z^t/y=x_j^{t^2-1}\).
Power stability of the input recovers both individual fields, proving \(\mathbb Q(y)=\mathbb Q(z)=\mathbb Q(x_i,x_j)\).

### Uniform comparison and strict records

Averaging positive logarithms over a common field gives subadditivity for units, with equal heights under inversion by the product formula.
The resulting inequalities for \(x_i^t x_j\) and \(y/x_j\) give \((t-1)h(x)\le h(y)\le(t+1)h(x)\).
Conversion to (6) uses
\[
  \frac{\sqrt D}{d}=\frac{\sqrt c}{2\sqrt u}\sqrt{\frac{b-1}{b}}.
\]
With \(t=1+\lceil\sqrt u\rceil\), \((t-1)/\sqrt u\ge1\) and \((t+1)/\sqrt u\le4\), including \(u=1\).
Both constants in (2) follow for either sign alternative, uniformly even when \(u\) varies.
The lower coefficient is at least \(2/3\) for \(b\ge9\).
Since \(D/d=c(b-1)/2\) and \(D\le d^2\), divergence of either degree forces divergence of the other.

For logarithmic measure at most \(\log2\), coefficients in degree \(j\) are bounded by \(2\binom ji\), and the constant two is a competitor.
Thus failure of the unrestricted gap gives attained positive minima with infinitely many strict decreases to zero.
Below \(\log2\) a minimizer at a strict drop has the full new degree and leading coefficient of modulus one.
Removing a zero root preserves measure, and additivity in any proper factorization gives a smaller-degree factor with positive measure at most the minimum.
Either possibility contradicts strict decrease.
The nonzero constant coefficient has modulus less than two, so this gives an irreducible unit polynomial after sign normalization.
Smyth's strict threshold applies eventually since \(m<\log\theta\), and the root is neither zero nor one.
A nontrivial compression would preserve positive measure in smaller degree, again impossible.
These records enter the construction for every fixed \(M>0\) after a finite deletion.
The upper bound in (2) gives vanishing normalized outputs for every permitted choice.
Conversely the lower bound returns positive input measures tending to zero from any such weighted sequence, without requiring the inputs in this direction to be records.
Thus the exclusion is equivalent to the gap for this weighted family.
Exclusion for all paired compressed reciprocal units, or for all paired compressed nontorsion numbers, suffices by inclusion.
The converse for those larger classes remains unproved here.

### Joint degree and source limits

For a general pairing, any dependence modulo torsion between \(y\) and a root \(z\) above the other label would have two nonzero exponents.
Equal positive heights force equal absolute exponents, contradicting distinct labels.
The stabilizer of \(y\) preserves the partner label, giving at most \(w\) images of \(z\) over \(\mathbb Q(y)\).
Thus \(D\le J=[\mathbb Q(y,z):\mathbb Q]\le wD\).
I accept the published AV12 Corollary 1.6 at the inspected statement and conventions in U002.
With two independent numbers in the common field of degree \(J\), the constant is \(1050\cdot2^5=33600\) and the exponent is \(2^2\cdot3^2=36\).
Taking the square root and multiplying by \(\sqrt D\) yields
\[
  \frac{m(y)}{\sqrt D}\ge\frac{\sqrt{D/J}}{(33600\log(3J))^{18}}
  \ge\frac{1}{\sqrt w\,(33600\log(3wD))^{18}}
\]
by \(J\le wD\), as in (7).
This lower bound tends to zero.
The exact identity is \(Jh(y)h(z)=(J/D)(m(y)/\sqrt D)^2\), so vanishing controls the normalized measure even though the total diverges as \(D\to\infty\).
For the weighted exchange \(J=D\), also for the inverse partner, and squaring (2) gives the coefficients \((b-1)/(2b)\) and \(16\).
A uniform positive lower bound for \(Jh(y)h(z)\) in the weighted family would therefore suffice for the gap.

I used the recorded Smy08 height normalization and Smy71 theorem with their indicated source scopes.
The endpoint qualification in the Smy71 coefficient lemma does not affect the invoked theorem.
I checked the external statements and applications against the local source units without reauditing the original proofs or the geometric estimates behind AV12.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v967 statement](../../claims/Yin_C_G0345_v967.md#statement) | Compression, the example, both exclusions and the uniform comparison for each fixed measure ceiling. |
| [Finding](#finding) | [Partner permutation](../../claims/Yin_C_G0345_v967.md#pairing) | Even support, independently supported alternating groups and divergence for all paired compressed nontorsion inputs. |
| [Finding](#finding) | [Cubic placement](../../claims/Yin_C_G0345_v967.md#orientation) | Nonreal exterior pair, factor, graph, degree and measure for the first completion. |
| [Finding](#finding) | [Prime trace family](../../claims/Yin_C_G0345_v967.md#salem) | Unbounded primes, delay congruences, irreducibility, limit, power stability and natural trace action. |
| [Finding](#finding) | [Salem product orbit](../../claims/Yin_C_G0345_v967.md#orbit) | All support valencies, sign fibers, actual degree and measure, label partition, (1), (3) and the larger range. |
| [Finding](#finding) | [Weighted products](../../claims/Yin_C_G0345_v967.md#weighted) | Both sign alternatives, ordered positions, a single orbit in (4), torsion separation and exact degree for every integer exponent at least two. |
| [Finding](#finding) | [Exponent exchange](../../claims/Yin_C_G0345_v967.md#exchange) | Closure, equivariance, inversion and absence of fixed labels in (5). |
| [Finding](#finding) | [Fields and heights](../../claims/Yin_C_G0345_v967.md#normalization) | Root stabilizers, power recovery, height inequalities and uniform conversion from (6) to (2). |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0345_v967.md#records) | Both directions in the weighted family for any fixed ceiling and sufficiency in the larger classes. |
| [Finding](#finding) | [Two heights](../../claims/Yin_C_G0345_v967.md#heights) | Independence, joint degree, constants in (7), product identity and precise implications. |
| [Finding](#finding) | [G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted logarithmic gap and primitive normalization only. |
| [Finding](#finding) | [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | Common polynomial objective including multiplicities, leading coefficients and constants. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive minimal polynomial, natural logarithms, finite places and positivity for nonzero nontorsion inputs. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published theorem on p. 169 at the strict multiplicative threshold for a nonzero algebraic integer other than one. |
| [Finding](#finding) | [Smy71 scope](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Recorded primary inspection and the harmless endpoint qualification. |
| [Finding](#finding) | [AV12 U002](../literature/AV12/Yin_U002.md#product) | Published Corollary 1.6, p. 359, with two independent numbers and absolute joint field degree. |
| [Finding](#finding) | [AV12 inspection](../literature/AV12/Yin_U002.md#argument) | Individual height conventions and limits of the recorded source proof inspection. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Class product degree and measure, size of an inverse label and independence across labels. |
| [Finding](#finding) | [C345 v264 joint degree](../../claims/Yin_C_G0345_v264.md#block) | Counting possible second images with the first fixed, specialized to the unique partner. |
| [Finding](#finding) | [C345 v270 theorem](../../claims/Yin_C_G0345_v270.md#statement) | Natural factors on disjoint supports, uniform block count and the compressed degree threshold. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Minimal blocks and independent alternating actions, including a single block. |
| [Finding](#finding) | [C345 v270 relations](../../claims/Yin_C_G0345_v270.md#rank) | Any nonzero restriction fills its block, excluding all relations on at most four labels here. |
| [Finding](#finding) | [C345 v274 dichotomy](../../claims/Yin_C_G0345_v274.md#statement) | Alternatives for every sufficiently large compressed reciprocal unit at the fixed ceiling. |
| [Finding](#finding) | [C345 v274 lifts](../../claims/Yin_C_G0345_v274.md#cycles) | Even kernel inversions or transitive selections and pure alternating lifts. |
| [Finding](#finding) | [C345 v371 cubic](../../claims/Yin_C_G0345_v371.md#seed) | Discriminant, reciprocal cubic and moduli of the three roots. |
| [Finding](#finding) | [C345 v391 allocation](../../claims/Yin_C_G0345_v391.md#allocation) | Large slope, exact count per pole and individual factor measure at the primitive direction (1, N). |
| [Finding](#finding) | [C345 v383 section](../../claims/Yin_C_G0345_v383.md#statement) | Primitive direction and eventual reciprocal factors with natural trace action. |
| [Finding](#finding) | [C345 v383 pairs](../../claims/Yin_C_G0345_v383.md#pairs) | Degree growth and absence of distinct torsion twists. |
| [Finding](#finding) | [C345 v384 group](../../claims/Yin_C_G0345_v384.md#statement) | The same primitive cubic section and the natural action on its rational factors. |
| [Finding](#finding) | [C345 v384 signs](../../claims/Yin_C_G0345_v384.md#product) | Restriction to rational automorphisms and independently available even flips. |
| [Finding](#finding) | [C345 v54 graph](../../claims/Yin_C_G0345_v54.md#statement) | Two equal exterior radii and independence from opposite signs on parallel edges. |
| [Finding](#finding) | [C345 v74 hypotheses](../../claims/Yin_C_G0345_v74.md#statement) | Connected unbalanced graph at half-degree at least eight and no distinct torsion quotients. |
| [Finding](#finding) | [C345 v74 orbit](../../claims/Yin_C_G0345_v74.md#unbalanced) | Exact two-position count and attained cost at unit magnitudes. |
| [Finding](#finding) | [C345 v131 negative completion](../../claims/Yin_C_G0345_v131.md#minus) | Unique exterior Salem root for all delays at least eight and convergence from below. |
| [Finding](#finding) | [C345 v131 exclusions](../../claims/Yin_C_G0345_v131.md#torsion) | Full even-delay criterion (2), eliminants, residual classes and the simple root at one. |
| [Finding](#finding) | [C345 v271 Salem flips](../../claims/Yin_C_G0345_v271.md#inversions) | Conjugates of complex conjugation and all double flips on Salem pairs. |
| [Finding](#finding) | [C933 v35 minima](../../claims/Yin_C_G0933_v35.md#records) | Attainment over all integer polynomials, strict decreases, reciprocity and degree preservation. |
| [Finding](#finding) | [C901 v462 polynomial](../../claims/Yin_C_G0901_v462.md#statement) | Comparison with the polynomial over all unordered supports. |
| [Finding](#finding) | [C901 v462 supports](../../claims/Yin_C_G0901_v462.md#layers) | Comparison of the full signed product list with a single orbit. |
| [Finding](#finding) | [C901 v466 height](../../claims/Yin_C_G0901_v466.md#orbit) | Comparison with the individual orbit height and its uniform embedding count. |
| [Finding](#finding) | [C901 v262 pairs](../../claims/Yin_C_G0901_v262.md#pairs) | Comparison with separation of unweighted products on strict records. |
| [Finding](#finding) | [C345 v276 inversions](../../claims/Yin_C_G0345_v276.md#inversions) | Comparison with the bounded-output monomial argument for independent signs. |
| [Finding](#finding) | [C345 v276 orientations](../../claims/Yin_C_G0345_v276.md#orientations) | Comparison with the corresponding bounded-output argument modulo block constants. |
| [Finding](#finding) | [C345 v268 alternatives](../../claims/Yin_C_G0345_v268.md#statement) | Interface underlying v270 at every minimal block and fixed ceiling. |
| [Finding](#finding) | [C345 v269 exclusion](../../claims/Yin_C_G0345_v269.md#statement) | Matching exclusion of the three classical cases left by v268. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | Recorded coverage of class products, independent labels and tuple degrees. |
| [Finding](#finding) | [R562 v268](Yin_R_G0562_v268.md#finding) | Separate coverage of the primitive alternatives invoked in v270. |
| [Finding](#finding) | [R562 v269](Yin_R_G0562_v269.md#finding) | Separate coverage of the classical exclusion expressly deferred by the v270 review. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Actual block actions, removal of diagonal links and global support of relations. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | Double flips, supported lifts, consistent orientations and transitivity. |
| [Finding](#finding) | [R562 v408](Yin_R_G0562_v408.md#cubic-inertia-review) | Primitive section, eventual degree growth, torsion separation and the single trace block. |
| [Finding](#finding) | [R562 v413](Yin_R_G0562_v413.md#finding) | Even sign kernel and alternating projection on an individual factor. |
| [Finding](#finding) | [R562 v436](Yin_R_G0562_v436.md#finding) | Winding count and exhaustion of the exterior disks with the individual measure estimate. |
| [Finding](#finding) | [R562 v131](Yin_R_G0562_v131.md#quadratic-chains-to-lehmer) | Negative completion, exterior root limit and full torsion congruence test. |
| [Finding](#finding) | [R562 v54](Yin_R_G0562_v54.md#two-exterior-relations) | The obstruction from incompatible parallel edges. |
| [Finding](#finding) | [R562 v74](Yin_R_G0562_v74.md#sharp-single-block-monomials) | Unbalanced two-position orbit and equality case. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | Strict minima, unit and reciprocal reduction and all-power degree preservation only. |
