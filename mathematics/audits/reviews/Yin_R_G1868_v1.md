---
author: Yin
---

# Height costs and the failure of the ideal class collision criterion

<a id="finding"></a>
## Independent review of the complete argument

At 2026-12-15T12:17 UTC I independently reviewed the full statement and argument of [C933 v23](../../claims/Yin_C_G0933_v23.md#statement) as an agent for Sheng Yin.
I found the argument supported throughout, including the conditional implication from (6) and the proof of its exact negation.
The Salem examples disprove (6) while both alternatives in the unrestricted Lehmer problem remain open.

I took no part in proof development or repair and received no collaborator dialogue or defense.
Before inspection I verified the working file's SHA-256 as `DB8FDC53FF0AEBAE40C24C2A10841468AC270CD73F52C43CDBBA9702FECB08EE`.
This identifies the text before any subsequent assessment decision.
I read the assignment, rules, Task scope, [allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation), fixed argument, mathematical inputs and source passages, forming first findings before opening the earlier project reviews named below.
The earlier findings were then compared with the uses specified in the bindings.
No local erratum file was present.

### The two heights

Reciprocity and monicity give constant term one, and irreducibility makes inversion on the generator a field automorphism of order two since the root is nontorsion.
The marked root determines the original polynomial.
The calculation uses the full ring of integers and all finite primes.
An irreducible monic rational perturbation with least denominator \(q^j>1\) as in C910 v16 has primitive leading coefficient \(q^j\), so its monic root product misses \(j\log q\) in the total logarithmic measure of the primitive minimum.

In each disjoint exchanged pair the orders of \(y\) are \(c_{\mathfrak p},-c_{\mathfrak p}\), and applying \(\tau\) interchanges them without changing the residue degree.
Thus \((\beta)=T(c)^2\) for every integer \(k\), with zero orders at fixed primes.
The negative order in each nonzero pair contributes \(2|c_{\mathfrak p}|\log\mathrm N\mathfrak p\) to \(d h(\beta)\) by BGH21, §2, p. 4.
This gives \(2Q(c)+A_k(y)\) even when \(\beta\) generates a proper subfield, since the height formula uses all embeddings and places of the containing field \(K\).
A nonzero order forces the exponent of \(\beta\) in a multiplicative relation with the unit \(\alpha\) to vanish.
Nontorsion then forces the other exponent to vanish.

I checked the [published AV12 edition](https://ems.press/journals/cmh/articles/11182), its absolute logarithmic height on pp. 355–356, Corollary 1.6 on p. 359 and the deduction on pp. 378–379.
The corollary bounds the product of individual heights of multiplicatively independent numbers in a field of degree \(D\), allowing nonunits.
In the deduction the radical tuple has a projective height, whereas the final factors are the absolute heights of the original coordinates.
At rank two the passage from the auxiliary constant to the printed bound uses \(935\cdot8^{1/18}<1050\).
Here the joint field is \(K\), and \(1050\cdot2^5=33600\) with \(2^2(2+1)^2=36\).
Consequently
\[
  \frac{\mu}{d}h(\beta)\ge\frac{1}{d(33600\ell)^{36}},
  \qquad d h(\beta)\ge\frac{d}{\mu(33600\ell)^{36}}.
\]
I accept the corollary at this scope independently of the hyperplane application in AV12-U001.

For \(|\sigma(\alpha)|=1\), the maps \(\sigma\tau\) and \(\overline{\sigma}\) coincide on the generator, hence on \(y\).
The remaining logarithms \(b_\sigma+k a_\sigma\) occur in opposite pairs under the fixed-point-free action on embeddings, giving the factor \(1/2\) in (5).
A change of generator uses a single unit across all embeddings.
For a Salem input and any generator \(y\), an integer nearest to \(-b_\sigma/\mu\) at the exterior embedding bounds both absolute values by \(\mu/2\), including ties.
Their half-sum is at most \(\mu/2\), which proves the asserted bound for \(A_k(y)\).

### Lists and the uniform estimates

The box in (2) is indexed by the chosen representatives.
Its differences are exactly the integer vectors with the stated absolute bounds, by taking positive and negative parts.
Equality of classes is equivalent to principality of \(T(a)/T(a')=T(a-a')\).
Each coordinate can be split among the occurrences of the list up to their individual capacities, without requiring the pieces to be principal.
A zero difference gives no collision, and an empty product of coordinate sets has only one point.
Since \(\alpha\) is nontorsion, \(D_j\ne0\) for every \(j\ge1\).
The identity for \(1-\alpha^{-j}\) pairs the exponents in \(D_j\), including those at primes with residue order properly dividing \(j\).
Sut21c applies to the integral closure of \(\mathbb Z\) in the number field \(K\).
Principal ideal compatibility and multiplicativity give \(B_j=\log|N_{K/\mathbb Q}(1-\alpha^j)|\) with each prime counted by its exponent times the logarithm of its residue field size.
Dropping only nonnegative fixed-prime terms proves (3), including repeated orders.

In C345 v730 the \(s-i\) Vandermonde differences of separation \(i\) give degree \(s(s^2-1)/6\) in the auxiliary product.
The row norms \(\sqrt s\) give the circle bound \(s^{s/2}\), and the maximum principle applied to the product and its reversal gives the estimate off the circle.
For \(z=\alpha^j\) all factors are nonzero and the first finite deficit equals \(B_j/d\), with the original field multiplicities even if the power drops degree.
Its weight before normalization is \(s(s-1)/2\).
Thus the two terms bounding \(B_j/d\) are \(\log s/(s-1)\) and \((s+1)j\mu/(3d)\).
For \(s=\lceil\ell^{106}\rceil\), \(1\le j\le2H\) and \(0<\mu\le1\) their sum is \(O(\ell^{-106}\log\ell)=o(\ell^{-36})\) uniformly.
Consequently \(2Q(c)\le B_j\le d/(2\mu(33600\ell)^{36})\) eventually for each relation from that order.
This gives (4) for every generator and twist.
Since \(d/\ell^{36}\to\infty\), the Salem choice contradicts (4) whenever a collision occurs, proving injectivity separately at every such order.

Since \(H\sim d/\ell^{212}\to\infty\), (1) divided by \(H\) is at least \(\ell^{176}/33600^{36}\) in this range of measures, independently of the list.
Thus no list can give a nonzero relation of total cost at most \(CH\) for fixed \(C>0\) and sufficiently large \(d\), even after arbitrary cancellation.
On the subclass retaining degree at every positive power, \(M_C(P)\) counts the indices \(H\le j<2H\) admitting a relation with some \(y,k\) satisfying \(A_k(y)\le CH\).
For a single order (4) gives half this lower bound for \(A_k(y)/H\), so \(M_C(P)=0\) eventually with a threshold depending only on \(C\).

### What the proposed criterion would imply

AD99, p. 148, defines \(\kappa(2)=3(3!)^2-2=106\) in Theorem 1.5 and uses \(2\kappa(2)=212\) in the product bound of Theorem 1.6.
At the same joint degree this gives \(d h(\beta)\gg d/(\mu\ell^{212})\).
For \(n=4H\) summing the auxiliary bound over all embeddings gives the terms \(dn\log n/2\) and \(n(n^2-1)\mu/6\).
Nonnegativity of the \(B_j\) and \(n-j\ge2H\) on the half-open interval permit division by \(2H^2\) to obtain (7).
Indeed \(d\log(4H)/H^2=O(\ell^{425}/d)\to0\).
If fixed \(C,\delta>0\) gave \(M_C(P)\ge\delta H\) for every sufficiently large degree in this subclass, some counted index for each input would have \(B_j=O_\delta(H)\).
Using its own witness in (3) and (1) would yield \(d h(\beta)=O_{C,\delta}(H)\), hence \(\mu\gg_{C,\delta}1\).

The part of C901 v43 needed here already applies to its representatives \(x\).
On a hypothetical shrinking sequence, removing zero roots and taking a positive-measure irreducible factor cannot increase the measure.
Nonunit content or a nonunit extreme coefficient would cost at least \(\log 2\).
The multiplicative measure eventually lies below the real root of \(X^3-X-1\), so Smy71 gives reciprocity.
In the norm step of C345 v421, killing all torsion ratios by the exponent \(M\) makes every positive power of \(z=\alpha^M\) generate \(F=\mathbb Q(z)\).
For the relative norm \(x\) of the root \(\alpha\) and index \(s=[\mathbb Q(\alpha):F]\), \(x^M=z^s\), so every positive power of \(x\) generates \(F\).
The norm of a unit is a unit, and \(h(x)=s h(\alpha)\) while the degree is divided by \(s\), preserving positive total measure.
Inversion restricts to \(F\) and inverts the norm.
Bounded degree and bounded measure would bound every integer coefficient, so the degrees must tend to infinity.
This checks the unrestricted implication without assuming existence of a shrinking sequence.

### The witnesses to the negation

I checked the first polynomial of C147 v67 with \(L=\operatorname{lcm}(1,\ldots,128)>0\) and \(v_2(L)=7<u\) eventually.
Here \(n=2^u\) and \(P_n=X^n f+f^*\) with \(f=X^2-X-1\) and \(f^*=1-X-X^2\).
The seed \(f\) is irreducible with roots \(\gamma=(1+\sqrt5)/2\) and \(-1/\gamma\).
In C147 v26 the deformed polynomial has \(n+1\) roots inside the circle for \(0<t<1\) by Rouché, leaving at most one exterior root in the limit.
Local convergence after division by \(X^n\) gives one simple real root tending to \(\gamma\).
Reciprocity supplies its inverse, and the unit constant term of each irreducible factor forces the two into one factor.
Any remaining factor would be cyclotomic by Kronecker.

For a putative torsion root \(z\) of order \(m\), the appropriate conjugation of \(z^n=-f^*(z)/f(z)\) in each of the three parity cases gives a polynomial of degree at most eight vanishing at \(z\).
It is nonzero because the pole at \(\gamma\) does not recur at \(\gamma^2,-\gamma\) or \(-\gamma^2\).
Thus \(m\le2\varphi(m)^2\le128\).
Modulo two \(P_n\) is \((X^2+X+1)(X+1)^n\), so the exact odd part of \(m\) is one or three.
The power \(n=2^u\) kills its dyadic part.
If \(z^n=1\) the value at \(z\) is \(-2z\), and if \(z^n\) has order three the root equation forces the algebraic integer \((z-z^{-1})^2\) to equal \(-1/3\).
Both are impossible.
Hence the entire polynomial is the Salem minimum of degree \(n+2\).
The unique exterior conjugate gives a singleton fiber under every positive power, and equal embedding fiber sizes give full degree for every power.

The limiting logarithmic measure \(\log\gamma\) lies strictly between zero and one.
For every \(C,\delta>0\) and every \(d_0\) one can therefore take \(u\) large enough for \(d\ge d_0\), \(H\ge1\) and \(M_C(P_n)=0<\delta H\).
The nonzero resultant with \(X^j-1\) gives \(B_j=\sum_{\zeta^j=1}\log|P_n(\zeta)|\le j\log6\) by the six coefficients of modulus one.
A collision from \(r\) orders at most \(2H\) would give \(d/(33600\ell)^{36}\le 2rH\log6+1/2\).
The left side diverges, so absorbing \(1/2\) gives \(r\gg\ell^{176}\) with an absolute constant, counting repetitions.
This supplies no existence assertion at larger cost and leaves collisions with large archimedean contribution open for general signatures.

The cited sources suffice for these uses.
I accepted established external results at statement and application scope, with the additional AV12 deduction check above, without auditing their underlying proofs.
This finding covers the fixed project argument only and gives no Task completion verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v23.md#statement) | Full polynomial hypotheses, marked field, total measure, height and scope of the conclusions. |
| [Finding](#finding) | [Relations](../../claims/Yin_C_G0933_v23.md#relations) | Representative convention, nonzero principal relations, all generators and integer twists, (1) and the Salem bound. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0933_v23.md#orders) | Boxes, collisions, (2)–(4), all list lengths, uniform cutoffs and the family bound. |
| [Finding](#finding) | [Finite places](../../claims/Yin_C_G0933_v23.md#proof) | Exact finite cost, independence, joint degree and the AV12 substitution. |
| [Finding](#finding) | [Infinite places](../../claims/Yin_C_G0933_v23.md#infinity) | Vanishing on the circle, (5), generator changes and the simultaneous Salem choice. |
| [Finding](#finding) | [Recombination](../../claims/Yin_C_G0933_v23.md#combination) | Both collision implications, capacities, norm multiplicities, uniform limits and injectivity. |
| [Finding](#finding) | [Proposal](../../claims/Yin_C_G0933_v23.md#proposal) | Exact domain and quantifiers of (6), AD99 scale, (7), witness selection and implication for the unrestricted gap. |
| [Finding](#finding) | [Counterexamples](../../claims/Yin_C_G0933_v23.md#family) | Exact negation, actual Salem inputs, resultant bound, necessary number of orders and open alternatives. |
| [Finding](#finding) | [Height convention](../literature/BGH21/Yin_U001.md#normalization) | Absolute height in a containing field, integer orders and residue norms. |
| [Finding](#finding) | [BGH21, §2](../../literature/pdf/BGH21.pdf#page=4) | Version of 4 October 2022, p. 4, positive-part formula over embeddings and negative finite orders. |
| [Finding](#finding) | [Mahler measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive polynomial, leading coefficient, all local weights and bounded-degree finiteness. |
| [Finding](#finding) | [Kronecker criterion](../literature/Smy08/Yin_U001.md#smy08-u001) | Measure one for monic irreducible unit factors supported on the circle. |
| [Finding](#finding) | [Smy08, §1](../../literature/pdf/Smy08.pdf#page=1) | Printed pp. 322–323, irreducible Kronecker case, product and absolute height in (2)–(5). |
| [Finding](#finding) | [AV12 edition](../literature/AV12/readme.md#published) | Published 2012 article and printed pagination matched to the publisher and the local original. |
| [Finding](#finding) | [AV12 convention](../../literature/pdf/AV12--published.pdf#page=2) | Printed pp. 355–356, torus embedding and absolute logarithmic Weil height. |
| [Finding](#finding) | [AV12, Corollary 1.6](../../literature/pdf/AV12--published.pdf#page=5) | Printed p. 359, product of coordinate heights, independence, containing degree, constant and exponent. |
| [Finding](#finding) | [AV12 deduction](../../literature/pdf/AV12--published.pdf#page=24) | Printed pp. 378–379, radical construction and passage from Corollary 1.5 to the product bound. |
| [Finding](#finding) | [AV12 hyperplanes](../literature/AV12/Yin_U001.md#av12-u001) | Compared only the scope of Theorem 1.1 with the separately checked corollary. |
| [Finding](#finding) | [Ideal norms](../../literature/pdf/Sut21c.pdf#page=4) | Lecture 6, p. 4, Propositions 6.6–6.7 for principal ideals and multiplicativity over the rational integers. |
| [Finding](#finding) | [Prime norms](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 gives the residue-degree exponent for each prime, including ramified primes. |
| [Finding](#finding) | [AD99 product](../literature/AD99/Yin_U001.md#ad99-u001) | Individual absolute heights, fixed rank, joint degree and distinction from the projective bound. |
| [Finding](#finding) | [AD99, Theorems 1.5–1.6](../../literature/pdf/AD99--published.pdf#page=4) | Printed pp. 145 and 148, normalization, exponent definition and the rank-two product estimate. |
| [Finding](#finding) | [Complete cyclic norm](../../claims/Yin_C_G0345_v730.md#statement) | The first cyclotomic deficit in the original field at every positive power. |
| [Finding](#finding) | [Auxiliary polynomial](../../claims/Yin_C_G0345_v730.md#auxiliary) | Vandermonde estimate, reversal, weights, full degree and both applications. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0901_v43.md#selection) | Only the implication from zero infimum to shrinking reciprocal units preserving degree under all powers. |
| [Finding](#finding) | [Small factors](../../claims/Yin_C_G0345_v408.md#lower) | Positive-measure unit factor on a shrinking sequence after removing zero roots. |
| [Finding](#finding) | [Norm representative](../../claims/Yin_C_G0345_v421.md#norm) | Removal of torsion ratios, equality of total measures, unit property, reciprocity and all powers. |
| [Finding](#finding) | [Norm adoption](../../claims/Yin_C_G0345_v422.md#decision-all-exponents-count-reviewed) | Later acceptance of the unchanged v421 norm argument. |
| [Finding](#finding) | [Relative norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Relative embedding products and the norm identity, with residual field index one in v421. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict nonreciprocal threshold for nontorsion algebraic integer factors. |
| [Finding](#finding) | [Smy71 theorem](../../literature/pdf/Smy71.pdf#page=1) | Published p. 169, hypotheses and strict product inequality implying reciprocity. |
| [Finding](#finding) | [Salem input](../../claims/Yin_C_G0147_v67.md#pairs) | First polynomial only, fixed positive increment, torsion exclusion, full degree, all powers and limit. |
| [Finding](#finding) | [Pisot completion](../../claims/Yin_C_G0147_v26.md#seed) | Positive sign, quadratic seed, pole argument, torsion bound, root count and convergence. |
| [Finding](#finding) | [Cyclotomic reduction](../../claims/Yin_C_G0919_v1.md#summable) | Reduction at two retains exactly the odd part of the order. |
| [Finding](#finding) | [Earlier norm classes](../../claims/Yin_C_G0901_v111.md#norms) | Motivation from opposite ideal exponents only. |
| [Finding](#finding) | [Rational perturbations](../../claims/Yin_C_G0910_v16.md#statement) | Comparison only, loss of integrality and of the monic height normalization. |
| [Finding](#finding) | [Norm review](Yin_R_G0562_v870.md#finding) | Independent check of the cyclic norm and auxiliary product, including multiplicities. |
| [Finding](#finding) | [Pair review](Yin_R_G1320_v1.md#finding) | Independent review of the first completion and its seed and reduction interfaces. |
| [Finding](#finding) | [Selection review](Yin_R_G0562_v1100.md#finding) | Independent review of the zero-infimum implication and the measure-preserving representatives. |
| [Finding](#finding) | [Seed review](Yin_R_G1278_v1.md#finding) | Independent check of the fixed-seed torsion bound and Salem factor. |
| [Finding](#finding) | [Reduction review](Yin_R_G1150_v1.md#finding) | Independent check of the reduced cyclotomic factors and their root orders. |
| [Finding](#finding) | [Factor review](Yin_R_G0562_v501.md#finding) | Independent check of the small reciprocal unit factor selection. |
| [Finding](#finding) | [Power review](Yin_R_G0562_v541.md#finding) | Independent check of the exact norm replacement and its relative norm input. |
| [Finding](#finding) | [Norm descent review](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Earlier self-review of the relative norm and equal embedding multiplicities. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the active unrestricted question only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, multiplicities and the two possible conclusions. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain and distinction between failure of (6) and resolution of either alternative. |
