---
author: Yin
---

# Exterior roots, shorter delays and ramification in C961 v11

## Finding

At 2027-01-01T22:43 UTC I found the full argument of C961 v11 valid under its stated hypotheses, including (2)–(5) and the final assertion on both shorter sums.
I reviewed the working file [Yin_C_G0961_v11.md](../../claims/Yin_C_G0961_v11.md#statement) at whole-file SHA-256 `6918D91BFBCB342E924E96FF49B7AAA2FBF60DC4C7649E99C589715CA1101BE0`.
Sheng Yin is the human author of this record.
I worked as a separate Codex reviewer in a fresh context and took no part in developing the proof.
I formed my initial findings from the candidate and the mathematical bodies of its cited inputs with assessment histories withheld.
I then checked the relevant decisions, earlier findings and source evidence for the uses below.
I received no proposer discussion or defense.

The count in (3) is a maximum over the two signs at each individual delay.
Both signs separately satisfy the lower bound in (2) and the ramification consequence of (4) along admissible choices with \(m(H)=o(1)\).
The proof allows nonreal traces throughout.
This is an intermediate proof review.
The construction of a direction or delay giving two small counts on a shrinking sequence remains open.

### Records and the common circle

The probability integral gives total natural logarithmic measure.
After removing a zero at the origin with its full multiplicity, centered Jensen adds the interior corrections to the logarithm of the absolute constant coefficient.
This leaves the logarithm of the absolute leading coefficient and all positive root logarithms, with integrable boundary singularities.
In particular scaling a monic degree \(D\) polynomial by substituting \(e^s z\) contributes \(Ds\) before the positive parts of the shifted root logarithms.

I checked the record reduction in C933 v35 at (9).
The competitor \(2\) bounds the multiplicative measure by two at each minimum, giving coefficient bounds \(2\binom ji\) in degree \(j\).
Finiteness in bounded degree gives attainment and forces the degrees of shrinking records to tend to infinity.
Failure of a uniform gap gives infinitely many strict decreases to zero.
Below \(\log 2\) the leading coefficient has modulus one, a zero root is removable, and the nonzero constant coefficient has modulus at most \(e^\mu<2\).
A proper factorization would give a positive lower-degree competitor by additivity and nonnegativity.
A root of unity would force zero measure by irreducibility, and characteristic zero gives simplicity.
Smyth's strict threshold applies to the monic irreducible polynomial since its roots exclude zero and one and \(e^\mu<\theta\) eventually.
Reciprocity gives constant term one and inverse pairs without fixed points.

For (6) the damping makes the logarithmic series absolutely convergent even at coincident reflected points.
Reflection on the exterior preserves pairwise distances after division by \(M_iM_l\) for two exterior points, and a mixed pair gives the kernel modulus exactly before damping.
For two points in the closed disk the squared excess is \((1-|u_i|^2)(1-|u_l|^2)\).
The ordered off-diagonal pairs therefore cost at most \(D-1+2(D-1)m(Q)\), since \(-D(D-1)\log r=D-1\) and the original discriminant has modulus at least one.
The diagonal contributes at most \(D\log(1/(1-r^2))\).
Only distinctness of the original roots enters, so adjoining \(1,-1\) is allowed.
In (7) the complementary squared norm is at most \(-\log(1-e^{-2/D})\), giving the stated \(O(\sqrt D\log D)\).
The exterior squared-distance identity gives the upper factor \(e^{m(Q)}\), and coefficient extraction at \(s=2/D\) adds at most \(\log(D+1)\) to the logarithmic maximum.

For an exterior root of logarithmic radius \(a\), the derivative of the squared ratio in the angular variable \(v\) has the sign of \(e^{2a}q^2-p^2\ge0\).
The aligned ratio gives the claimed lower bound by monotonicity of \((1-e^{-t})/t\).
In the scaled integral the tails are \(O(v)\) at zero and \(O(1/v)\) at infinity.
In between, the singular part costs at most \(\int_{-1}^1-\log|y|\,dy=2\), uniformly even at an endpoint.
Averaging the sum of the losses gives a single radius for \(Q\) with cost \(O(m(Q)/S)\).
At \(S=K\log D/\sqrt D\) this is \(o(\sqrt D\log D)\) uniformly for \(m(Q)\le1\).
The support saving \(\eta Ds\) thus gives (10) with the stated choice of \(K\), simultaneously for all admissible \(J\).
The leading terms of \(Q\) and \(Q-\sigma J\) agree.
After cancellation of \(Ds\), each exterior root loses at most \(s\) in the scaled integral, including a root exactly on the chosen radius.
This proves (11) without a simplicity assumption on the perturbations.

### The two triples and all shorter delays

I checked C345 v1036 (1) at its selected scope, including the independent evidence in R2619.
It permits a full-support rational relation and measures the three integer entries without the relation coefficients.
The positive measure of \(P\) excludes the zero case.
Irreducibility and \(0\le\deg H<d\) give unit gcd, including when \(H\) has content greater than one.
The first triple gives (12), and the triples containing \(H\) itself give \(\epsilon-\mu-m(H)\) for each sign.
Subtracting the uniform error and the \(m(Q)\) term from these positive lower bounds in (11) leaves a fixed positive margin for large \(d\).
This also covers \(\eta=1/2\).

The product \(U\) is squarefree and anti-reciprocal of degree \(D=2g+2\).
Its zero middle coefficient makes the split exact even when \(B(0)=0\), since the reversal uses degree \(g\).
For \(a=g+2-k\), evaluating \(D_k\) at any root \(\alpha\) of \(P\) gives \(\alpha^k B(\alpha)(1-\alpha^{2a})\).
All three factors are nonzero by the unit constant, the degree of \(B\) and nontorsion.
Thus the common monic divisor divides \(z^2-1\), and removing it preserves integrality, all measures, the relation and the factor \(P\) in the first entry.
Both perturbed entries are monic because the support stays at distance at least \(\min(k,a)\ge g/3\ge D/8\) from both ends.
Together with \(\|D_k\|_1\le2\|U\|_1\) this makes (11) uniform even at the extreme allowed integers.
Expanding (13) gives \(U+\sigma D_k\) with \(a+k=g+2\).
The factor \(z^a+\sigma\) contributes zero exterior roots, including at shared circle roots.
Changing the sign index permutes the pair in (11), so the lower bound holds simultaneously for all the delays with an absolute constant.
No argument requires a fixed winning sign, a lower bound on root separation or a prescribed number of real traces.

### Counting branches and their contribution

The support restrictions make zero and infinity poles of \(F\).
Each finite fiber is counted exactly by \(Q_w\), since \(P,H\) are coprime and \(Q_w\) has degree \(d\) and constant one.
At each fiber the disjoint disks lie in their respective components.
The boundary comparison is strict for all sufficiently close parameters and the Rouché counts exhaust \(d\).
Thus the count of each component is constant on the convex tube, positive by evaluating at any image point, and equal to the number of its distinct starting roots at zero.

At a first obstruction to a simple lift the tail stays in one disk by connectedness.
Shrinking the disks gives a limit there, necessarily multiple by local uniqueness at a simple root.
If one initial root lifts simply to every endpoint, a finite subdivision of each lifted segment gives local branches agreeing near consecutive junctions.
The same subdivision works for nearby endpoints by uniform closeness of their straight segments.
This gives a continuous section with open image by local uniqueness and relatively closed image by the fixed point equation \(h(F(z))=z\).
Surjectivity on the component would force one simple point per fiber.
Hence when \(q_V>1\) every starting root has an obstruction on some segment.
Paths assigned to the same point \(c\) travel over the same straight segment to \(F(c)\) after reparametrization.
Reverse uniqueness keeps them distinct before arrival, so at most \(e_c\) end in its disk.
Different critical points above the same value have disjoint disks.
This proves (14) by \(e_c\le2(e_c-1)\) without assuming distinct branch values.

On an exterior component a local logarithm on each disk exists since the radius is less than the modulus of its center.
The contour integral selects one logarithm per enclosed root with multiplicity by the inside and outside Laurent expansions.
The strict boundary estimate on a smaller parameter neighborhood bounds the geometric ratio uniformly below one, giving holomorphic dependence of the integral across collisions.
Its summed real part is positive harmonic.
The probability disk kernel at distance \(t\) is bounded by \((r'+t)/(r'-t)\) on a smaller circle of radius \(r'>t\).
Letting \(r'\) increase to \(\rho\) gives the factor three for \(t\le\rho/2\) without boundary regularity on the tube.
Since \(\lceil2/\rho\rceil\le1+\log(1/\mu)/4\), the exterior components together contribute at most \(3\mu^{1-\log(3)/4}\le3\sqrt\mu\).
Interior components contribute zero.

For a component meeting the unit circle, conjugate inversion preserves the inverse image of the tube and fixes a point of the component.
It therefore preserves that component and pairs exterior roots over a real endpoint with interior roots of equal multiplicity.
A component of degree one contributes zero, and every other such component has at most \(q_V/2\) exterior roots.
Eventually \(|w|<2\) on the tube, so (10) excludes the whole circle of radius \(e^s\) from its inverse image.
A connected component meeting the unit circle stays inside this barrier.
Its exterior logarithms are each at most \(s\), giving the bound \(sR_\sigma\) after summing (14).
With \(s\le2K\log d/\sqrt d\) this gives (4), and the same positive margins from the triples give the asserted ramification counts.

### The positive limiting measure examples

I checked the cubic inputs for both signs.
The nonreal pair of \(b\) has modulus \(\theta^{-1/2}\).
Multiplying the reversed term by a parameter in \([0,1)\) gives strict Rouché on the circle, leaving one exterior root.
Two exterior roots counted with multiplicity at the limit would persist in small exterior disks, contradicting this count.
The endpoint pairs \(64(b,b^\#)(5/4)=(-19,-161)\) and \(27(b,b^\#)(4/3)=(1,-85)\) give opposite signs for both choices from delay 16 onward.
Thus the root is simple and tends to \(\theta\) by the equation on this compact interval.
The only interior root is its inverse and belongs to the same monic factor by the unit constant.
Kronecker's characterization applies to the remaining factors.

For \(R=-t b^\#/b\), \(t=\pm1\), the exponents \(1+h/2,2,2+h/2\) are units modulo \(h\) in the respective cases \(4\mid h\), odd \(h\) and \(h\equiv2\bmod4\).
The three cleared equations have degrees at most \(6,12,12\) and are nonzero by \(R(0)=t\) and \(R'(0)=-t\).
A repeated torsion root would force the delay to equal \(\zeta R'(\zeta)/R(\zeta)\), bounded on the circle for both signs.
Cyclotomic irreducibility then gives \(\varphi(h)\le30\), and coefficient finiteness makes \(L\) finite.
Since \(L\) is even and contains every such order as a divisor, the minus parent on the progression has the same torsion test as at nine.
I obtained the quotient \(z^{10}-z^7-z^5-z^3+1=z^5 W(z+z^{-1})\).
Modulo two, \(W\) takes value one at both field elements and has remainder \(Y\) modulo the unique irreducible quadratic.
Gauss's content lemma allows monic integral factors and hence preservation of degrees on reduction, proving irreducibility.
Since \(W(2)=-1\), the monic quintic has a root above two.
A torsion trace would force \(W\) to divide \(C_h-2\), whose roots all lie in the segment since \(z^h+z^{-h}=2\) forces \(z^h=1\).
Exactly the simple roots \(1,-1\) are removed eventually, giving irreducibility of \(P_n\) and limit \(\log\theta>0\).

For the central shift I recovered the phase \((n-3)t/2+\arg b(e^{it})\) and squared amplitude \(4(5+4Y-Y^2-Y^3)/(4-Y^2)\).
At \(Y=-3/2\) the numerator is \(1/2\) and the denominator is \(7/4\).
On a fixed smaller interval the amplitude lies strictly between zero and one and the argument derivative is bounded independently of \(n\).
The phase crosses at least \(cg\) multiples of \(\pi\), giving at least \(cg-1\) distinct derivative zeros in an interval free of roots of either shifted trace polynomial.
Counting multiplicities and intervening derivative zeros on the two remaining intervals leaves at most \(g-cg+2\) roots in the segment.
Every other trace, including a nonreal trace, gives exactly one exterior root per occurrence by the reciprocal quadratic.
Endpoint traces give double circle roots.

I checked \(b-z^3 b^\#=(z^2-1)\Phi_5\).
The two exponents in the factorization sum to \(n\) and differ by three, giving exactly the perturbation with exponent \(g-2\) for each sign.
The quadratic and binomial have only circle roots, leaving the exterior count of the cubic construction at delay \(g-2\).
The actual upper part also gives \(B=z^{g-3}b\) and \(B^\#=b^\#\), so the shorter delays in that construction are \(k+g-3\ge4g/3-3\).
Both counts are one throughout the range for all sufficiently large \(n\).
The two directions therefore give different counts on the same family at positive limiting measure.
The example makes no claim that these polynomials are strict records.

### Source evidence and scope

I accept the established source statements at the indicated editions and passages on the cited local inspection evidence.
I checked the hypotheses, normalizations and applications independently, including the derivation of the Harnack factor from the Poisson formula.
Den09 supplies the convention and the root formula uses Hay59 after monomial removal.
The primitive product statement in Hun74 suffices since a rational scalar relating two primitive integer polynomials is a sign.
Bel17 supplies cyclotomic irreducibility at statement depth.
I found no unresolved source issue for these applications.
I did not reopen the original publications or independently audit their proofs.
I checked the C933 v35 and C345 v1036 texts before assessment history with one final LF against the respective digests in R1890 and R2619.
I used the established pencil gap at its exact interface and did not repeat the underlying chain of extraction results.
The reflected series and the cubic root and torsion calculations were checked directly.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C961 v11 Pencil test](../../claims/Yin_C_G0961_v11.md#origin) | I checked which third-line comparison the two signs supply. |
| [Finding](#finding) | [C961 v11 Statement](../../claims/Yin_C_G0961_v11.md#statement) | I checked the normalization, strict records, uniform quantifiers, (1)–(5) and both shorter sums in the example. |
| [Finding](#finding) | [C961 v11 Reflection](../../claims/Yin_C_G0961_v11.md#reflection) | I checked (6)–(8) for every monic squarefree input in the specified range. |
| [Finding](#finding) | [C961 v11 Common circle](../../claims/Yin_C_G0961_v11.md#radius) | I checked the radial loss integral, the uniform choice in (9)–(10) and the multiplicity count in (11). |
| [Finding](#finding) | [C961 v11 Pencil](../../claims/Yin_C_G0961_v11.md#pencil) | I checked both triples, the positive case of the gap and the two uses of (12). |
| [Finding](#finding) | [C961 v11 Delays](../../claims/Yin_C_G0961_v11.md#delays) | I checked the reversal, gcd removal, support and sign assignment in (13) for every allowed integer. |
| [Finding](#finding) | [C961 v11 Fibers](../../claims/Yin_C_G0961_v11.md#fibers) | I checked local constancy, simple continuation and (14) with repeated critical values. |
| [Finding](#finding) | [C961 v11 Growth](../../claims/Yin_C_G0961_v11.md#growth) | I checked harmonicity, the disk estimates, conjugate inversion, the common barrier and (4). |
| [Finding](#finding) | [C961 v11 Progression](../../claims/Yin_C_G0961_v11.md#progression) | I checked the torsion restriction, the quintic test, simplicity, irreducibility and the limiting measure. |
| [Finding](#finding) | [C961 v11 Directions](../../claims/Yin_C_G0961_v11.md#directions) | I checked the phase, derivative counts with multiplicity, both factorizations and all shorter delays. |
| [Finding](#finding) | [C961 v11 Scope](../../claims/Yin_C_G0961_v11.md#limits) | I checked the distinction between necessary count bounds and the missing construction. |
| [Finding](#finding) | [C961 v4 Seed comparison](../../claims/Yin_C_G0961_v4.md#arithmetic) | The earlier count concerns the prescribed seeds and serves only as context. |
| [Finding](#finding) | [C933 v35 Records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all integer competitors, attainment, strict decrease and eventual reciprocal units. |
| [Finding](#finding) | [C933 v35 Selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | The selected argument covers the record reduction used here. |
| [Finding](#finding) | [C345 v1036 Three-line gap](../../claims/Yin_C_G0345_v1036.md#statement) | I checked (1) for nonzero integral triples with unit gcd, unscaled measures and full-support relations. |
| [Finding](#finding) | [C345 v1036 Selection](../../claims/Yin_C_G0345_v1036.md#decision-pencil) | I checked the selected support for the absolute gap and its independent review. |
| [Finding](#finding) | [C904 v329 Power one](../../claims/Yin_C_G0904_v329.md#reflection) | I checked the reflected distance and damped series at the original distinct roots. |
| [Finding](#finding) | [C1039 v7 Full series](../../claims/Yin_C_G1039_v7.md#groups) | I checked the expansion before truncation for one full group at exponent one. |
| [Finding](#finding) | [C901 v166 Signs and cutoff](../../claims/Yin_C_G0901_v166.md#statement) | I checked the two signs and the lower delay threshold of 16. |
| [Finding](#finding) | [C901 v166 Exterior root](../../claims/Yin_C_G0901_v166.md#roots) | I checked multiplicity, location, convergence and the cyclotomic complement. |
| [Finding](#finding) | [C901 v166 Selection](../../claims/Yin_C_G0901_v166.md#decision-primitive-plastic-salem-boyd-factors) | The adopted root argument covers the full parent used before division. |
| [Finding](#finding) | [C901 v469 Torsion bound](../../claims/Yin_C_G0901_v469.md#degree) | I checked the three conjugacies, the bound of 30 and eventual simplicity. |
| [Finding](#finding) | [C901 v469 Selection](../../claims/Yin_C_G0901_v469.md#decision-heights-near-a-fixed-perron-number) | I checked adoption of the cyclotomic argument for the two cubic families. |
| [Finding](#finding) | [Den09 Probability integral](../literature/Den09/Yin_U001.md#mahler-measure) | The audit of arXiv v1, §1, pp. 1–2 supports Haar probability and natural logarithms. |
| [Finding](#finding) | [Den09 Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local Jensen deduction with the leading coefficient and boundary zeros. |
| [Finding](#finding) | [Hay59 Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | I applied the audited formula from the TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2) to the scaled polynomial. |
| [Finding](#finding) | [Sha23 Disk counts](../literature/Sha23/Yin_U001.md#rouche-disk) | The recorded Corollary 7.44 in the 14 May 2023 notes, pp. 83–84 gives strict boundary comparison with multiplicity. |
| [Finding](#finding) | [R1505 v1 Harnack](Yin_R_G1505_v1.md#source-completeness-and-limits) | I used the recorded statement of ABR01, second edition, 17 July 2020 copy, 3.4, for positive harmonic functions in dimension two. |
| [Finding](#finding) | [ABR01 Poisson formula](../literature/ABR01/readme.md#selected-poisson-attribution) | I checked the probability kernel and closed-disk hypotheses on smaller disks using pp. 12–15, 1.15–1.17 and 1.20–1.21. |
| [Finding](#finding) | [Bel17 Cyclotomic polynomials](../literature/Bel17/Yin_U001.md#bel17-u001) | I used the audited statements from the 12 April 2017 notes, pp. 3, 6–7 for degree and irreducibility over the rationals. |
| [Finding](#finding) | [Hun74 Content](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11, pp. 162–163 over the integers for the monic reduction of the quintic. |
| [Finding](#finding) | [Smy71 Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the recorded statement of the published theorem on p. 169 at the strict multiplicative threshold for record minimizers. |
| [Finding](#finding) | [Smy08 Kronecker](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the p. 322 qualification for monic irreducible factors with unit constant and all roots on the circle. |
| [Finding](#finding) | [Hir06 Construction](../literature/Hir06/Yin_U001.md#hir06-u001) | I checked the recorded Salem–Boyd attribution for §3.1, pp. 505–506 against the fixed cubic construction. |
| [Finding](#finding) | [R1890 v1 Record evidence](Yin_R_G1890_v1.md#finding) | I checked the reviewed digest and coverage of C933 v35 (9). |
| [Finding](#finding) | [R2619 v1 Gap evidence](Yin_R_G2619_v1.md#finding) | I checked the reviewed digest, relationship and coverage of C345 v1036 (1). |
| [Finding](#finding) | [R562 v1226 Cubic evidence](Yin_R_G0562_v1226.md#finding) | I checked the reviewed root count and interval for both signs in C901 v166. |
| [Finding](#finding) | [R562 v1586 Torsion evidence](Yin_R_G0562_v1586.md#finding) | I checked the reviewed uniform count and exclusion of repeated torsion roots in C901 v469. |
