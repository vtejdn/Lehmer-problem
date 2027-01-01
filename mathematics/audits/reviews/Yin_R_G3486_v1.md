---
author: Yin
---

# Exterior counts for two signs and ramification over a segment

## Finding

At 2027-01-01T22:39 UTC I found the full statement and argument of [C961 v11](../../claims/Yin_C_G0961_v11.md#statement) valid at working file SHA-256 `6918D91BFBCB342E924E96FF49B7AAA2FBF60DC4C7649E99C589715CA1101BE0`.
The estimates hold with the stated order of quantifiers, including a common delay for the comparison of the two signs.
The example has positive limiting measure.
The construction of a direction or delay with both counts small on a hypothetical shrinking sequence remains unsupported.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context and took no part in developing the proof.
I received the fixed candidate, the assignment and its scope, including the requested check of the supply implication.
I formed my initial findings from the mathematical bodies with assessment sections withheld before consulting the selected decisions, prior findings and source evidence.
I received no proof development discussion or author defense.

### Records and normalization

I used natural logarithms and probability arclength throughout.
For centered Jensen one first removes the power of the variable at zero.
The interior corrections cancel the negative root logarithms in the logarithm of the remaining constant term, and circle zeros give integrable singularities with zero correction.
This retains the logarithm of the absolute leading coefficient, including the term \(Ds\) for \(V(e^s z)\) when \(V\) is monic of degree \(D\).

The constant two gives a ceiling of \(\log 2\) for the minimum positive measure.
At this ceiling the coefficient bounds \(2\binom ji\) in degree \(j\) give finiteness through each fixed degree and hence attainment.
Failure of a uniform gap forces infinitely many strict decreases tending to zero.
Below \(\log 2\) a minimizer at a decrease has unit leading coefficient and a nonzero constant of modulus one, since a zero root is removable and the root product bounds the constant.
Additivity rules out a proper factorization since one factor would have smaller degree and positive measure at most the minimum.
After normalization the polynomial is monic and irreducible, hence separable, and a torsion root would force zero measure.
Smyth's strict threshold applies eventually since \(e^\mu<\theta\) and the root is an algebraic integer distinct from zero and one.
Reciprocity gives constant one and inverse pairing without fixed points, so the degrees are even.
Finiteness at bounded degree forces them to tend to infinity as \(\mu\to0\).
This argument permits nonreal traces.

### The circle estimate and the two signs

In (6) absolute convergence follows from \(r<1\) and \(|u_i|\le1\).
For a mixed pair the normalized distance equals the reflected kernel modulus at \(r=1\), and on the same side of the circle the difference of the squared moduli is \((1-|u_i|^2)(1-|u_l|^2)\).
The extra radial factor costs \(-D(D-1)\log r=D-1\).
The ordered product uses the nonzero integer discriminant of the original roots, so coincidences after reflection are harmless.
Each denominator contributes \(2(D-1)\log M_i\) in total.
The diagonal bound gives (6) for the full series at power one.
In (7) the other squared norm is at most \(-\log(1-e^{-2/D})\).
The exterior reflection identity costs at most \(m(Q)\) in the upper bound, and coefficient extraction at \(s=2/D\) adds at most \(\log(D+1)\) to the log maximum, giving (8).

For an exterior root the angular quotient of squares is increasing in \(v\) since \(e^{2a}q^2\ge p^2\).
At its minimum the decreasing ratio \((1-e^{-t})/t\) gives the bound \(|s-a|/(s+a)\).
The mean loss after scaling is \(O(a/S)\) for \(a/S\le1/2\), bounded for \(1/2\le a/S\le4\) by integrability of the logarithmic singularity, and \(O(S/a)\) for \(a/S\ge4\).
Summing before selection gives one radius in (9) for every direction and both signs.
At \(S=K\log D/\sqrt D\) the loss \(O(m(Q)/S)\) is \(o(\sqrt D\log D)\) uniformly for \(m(Q)\le1\).
The margin \(\eta K>A+C_0+2\) therefore suffices in (10).
The perturbation preserves degree and monicity.
The circle mean changes upwards by at most the bound in (10), and the omitted amount per exterior root is \(\min(s,\log|x|)\), including roots on the selected circle.
This proves (11) with multiplicity.

I used the absolute gap in C345 v1036 for the three original measures with all rational relation coefficients nonzero.
Irreducibility and \(0\le\deg H<d\) give coprimality since \(H\ne0\).
The relation \(2P=(P-H)+(P+H)\) has positive measure sum, so the larger shifted measure is at least \((\epsilon-\mu)/2\).
For a separate sign the triple \(P,H,P-\sigma H\) gives \(\epsilon-\mu-m(H)\) as the lower bound for that shift.
Thus (11) yields (2) uniformly and the individual conclusions along choices with \(m(H)=o(1)\).
This includes \(\eta=1/2\).

### The shorter sums

The two added roots of \(U\) are simple and disjoint from the roots of \(P\).
Antireciprocity kills the middle coefficient and pairs degrees \(g+2+j\) and \(g-j\) with opposite signs.
This gives the exact split even when \(B(0)=0\).
For a root \(\alpha\) of \(P\), the nonzero degree-\(g\) polynomial \(B\) cannot vanish there and \(\alpha^kB(\alpha)(1-\alpha^{2a})\ne0\).
Hence \(D_k\ne0\) and the monic gcd of the triple divides \(z^2-1\).
Removing it leaves integral entries in the same relation, preserves all measures and retains \(P\) in the first entry.
The supports of \(z^k B\) and \(z^a B^\#\) lie in \([k,k+g]\) and \([a,a+g]\), respectively.
Since \(k+a=g+2\), the two margins are at least \(g/3\ge D/8\) for \(g\ge3\), and \(\|D_k\|_1\le 2\|B\|_1\le 2\|U\|_1\) gives the required absolute constant by (8).
Expansion of \((z^a+\sigma)(z^kB-\sigma B^\#)\) gives \(U+\sigma D_k\) of degree \(D\).
Only circle roots come from the first factor, even at shared zeros.
Reversing the sign index in (11) gives (3) with absolute constants for all the indicated \(k\) simultaneously.
The maximizing sign can depend on \(k\).

### Components, critical points and growth

Coprimality, the two poles at zero and infinity and monicity of \(Q_w\) with constant one ensure that every finite fiber has total multiplicity \(d\), with \(H(c)\ne0\) at each point.
On the disjoint disk boundaries the minimum of \(|Q_{w_0}|\) is positive, so the perturbation \(-(w-w_0)H\) satisfies strict Rouché comparison for all sufficiently close \(w\).
The counts exhaust the degree and the disks stay in their respective components.
Thus \(q_V\) is locally constant on the connected tube, positive somewhere for every component and equal to the number of simple starting points at zero.

For (14) a maximal simple lift approaching a stopping parameter stays in one disk of the limiting fiber on a connected terminal interval.
Arbitrarily small such disks force a unique limit in \(V\), and a simple limit permits continuation or a simple endpoint.
If one starting point lifted simply to every endpoint, the straight segments would define a continuous section.
Indeed a finite subdivision of any one lift uses simple local inverses agreeing near the junctions, and small changes of endpoint keep the segments inside the same parameter neighborhoods on the corresponding pieces.
The image is open by these local inverses and relatively closed as the equality set of \(h\circ F\) and the identity.
Surjectivity onto connected \(V\) would force \(q_V=1\).
Thus when \(q_V>1\) every start has a first collision on some segment.
All starts assigned to the same \(c\) traverse the identical segment to \(F(c)\) after reparametrization, with distinct lifts before arrival by reverse uniqueness.
The disk at \(c\) admits at most \(e_c\) such lifts, even with other critical points over the same value.
Summing \(e_c\le2(e_c-1)\) over the assigned critical points proves (14).

On an exterior component the local logarithms on disks of radius less than \(|c|\) give the sum of logarithmic radii by integrating the logarithmic derivative with multiplicities.
The boundary comparison gives a uniformly convergent geometric series locally in \(w-w_0\), so the real part is harmonic even at branch values.
It is positive throughout the tube.
On smaller closed disks the probability Poisson kernel is bounded by \((r'+t)/(r'-t)\) relative to its center value.
Letting \(r'\) increase to \(\rho\) gives the planar Harnack factor three for \(t\le\rho/2\) without boundary regularity on the full tube.
The exterior components start with total at most \(\mu\), so \(\lceil2/\rho\rceil\) steps give at most \(3\mu^{1-(\log 3)/4}\le3\sqrt\mu\).
Interior components contribute zero.

The reciprocal identities and real coefficients give \(F(1/\bar z)=\overline{F(z)}\).
Since the tube is invariant under conjugation, the map \(z\mapsto1/\bar z\) preserves the inverse image and fixes every circle point, hence preserves each component meeting the circle.
At the real endpoint it pairs exterior and interior roots with equal multiplicity there.
This gives no exterior roots for \(q_V=1\) and at most \(q_V/2\) otherwise.
For late records \(|w|<2\) on the tube, so (10) excludes the chosen circle from its entire inverse image.
A connected component meeting the unit circle must stay inside that larger circle.
Its exterior contribution is at most \(s q_V/2\) for \(q_V>1\), giving at most \(sR_\sigma\) in total by (14).
This proves (4) and the asserted ramification lower bounds by the same two gap applications.

### The progression and both perturbations

For the fixed cubic, the two interior conjugates and \(|b|=|b^\#|>0\) on the circle give one exterior root for either sign with the reversed term scaled by \(0\le t<1\).
Disjoint exterior disks at the limit preserve the upper bound by Rouché.
At \(5/4\) and \(4/3\) the scaled pairs are \((-19,-161)\) and \((1,-85)\) with denominators \(64\) and \(27\).
The inequalities \(19(5/4)^{16}>161\) and \((4/3)^{16}>85\) give opposite signs throughout the claimed range.
The unique exterior root is simple and tends to \(\theta\) by the cubic equation on this compact interval.
Its monic irreducible factor has unit constant and must contain its sole interior reciprocal.
Kronecker then makes the complementary factors cyclotomic.

For \(R=-t b^\#/b\) with sign \(t=\pm1\), the conjugacies in C901 v469 use exponents \(1+h/2,2,2+h/2\) in the respective order classes, each coprime to \(h\).
The values \(R(0)=t\) and \(R'(0)=-t\) rule out identities in the three cleared equations of degrees at most \(6,12,12\).
Thus there are at most 30 distinct torsion roots, and the bounded logarithmic derivative on the circle precludes multiplicity for large delays.
Cyclotomic irreducibility gives \(\varphi(h)\le30\), and the bounded coefficients of these monic cyclotomic polynomials give finiteness of the order list.
The progression therefore transfers every torsion zero to delay nine.

I obtain \(z^{10}-z^7-z^5-z^3+1=z^5(C_5-C_2-1)(Y)\) after division at delay nine.
Modulo two the quintic has value one at both field elements and remainder \(Y\) modulo \(Y^2+Y+1\).
A reducible quintic over the binary field would have an irreducible factor of degree at most two.
By Gauss's content lemma a rational factorization would give monic integral factors whose degrees survive reduction.
Since \(W(2)=-1\), irreducibility forces a conjugate above two for every root.
This excludes torsion traces since every solution of \(C_h(Y)=2\) comes from \(z^h=1\).
The progression is odd, so precisely the simple roots \(1,-1\) are removed eventually.
Thus \(P_n\) is monic integral and irreducible of degree \(n+1\) with measure tending to \(\log\theta\).

On the upper semicircle division by \(2i e^{it}\sin t\) gives the stated phase after removing \(z^g\).
I get \(|b|^2=5+4Y-Y^2-Y^3\), giving squared amplitude \(2/7\) at \(-3/2\).
On a fixed smaller interval the phase derivative is \((n-3)/2+O(1)\), so at least \(cg\) distinct zeros force at least \(cg-1\) derivative zeros there.
The amplitude bound excludes both shifted levels there.
Counting repeated roots and intervening gaps on the remaining two intervals leaves at most \(g-cg+2\) trace roots in the segment for each level.
Each of the other trace roots gives one exterior root per multiplicity, since the two quadratic roots have product one and neither is on the circle.
The endpoints give only double circle roots per trace multiplicity.

I obtain \(b-z^3b^\#=z^6+z^5-z-1=(z^2-1)\Phi_5\).
With \(a+l=n\) and \(a-l=3\), the two cross terms of the proposed product sum to \(-\sigma z^l(z^2-1)\Phi_5\).
The remaining terms give the parent, so the exterior count is exactly one for \(l\ge16\).
Reading the high coefficients gives \(B=z^{g-3}b\) with reversal \(b^\#\), and \(k+g-3\ge16\) uniformly for large \(g\).
This checks both shorter sums for the example.

### Scope of reliance

I checked the four selected project decisions and their cited findings at the interfaces below.
The mathematical body of C345 v1036 with LF endings and a single final LF matches the digest recorded in R2619.
I rely on its reviewed absolute gap without repeating the underlying sequence of extraction proofs.
I accept the listed external inputs at their recorded statements and checked applications using the local source evidence.
I did not re-audit the original publications or perform proof-assistant verification.

The split produces admissible directions, and the gap forces a lower bound for the larger count at each delay.
It gives no independent upper bound of order \(o(\sqrt d/\log d)\) for both signs at one choice on a shrinking subsequence.
The example illustrates dependence on the direction at a positive limiting measure and makes no claim of strict minimality.
This finding covers the intermediate claim only and makes no Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C961 v11 setup](../../claims/Yin_C_G0961_v11.md#origin) | I checked the common direction and its rational relation. |
| [Finding](#finding) | [C961 v11 statement](../../claims/Yin_C_G0961_v11.md#statement) | I checked all hypotheses, measures, quantifiers and conclusions (1)–(5). |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0961_v11.md#reflection) | I checked the full discriminant series, radial comparison and coefficient bound in (6)–(8). |
| [Finding](#finding) | [Radius](../../claims/Yin_C_G0961_v11.md#radius) | I checked the averaged loss, simultaneous choice and recovery with multiplicities in (9)–(11). |
| [Finding](#finding) | [Pencil](../../claims/Yin_C_G0961_v11.md#pencil) | I checked (12) and the separate applications when the direction has vanishing measure in the limit. |
| [Finding](#finding) | [Shorter sums](../../claims/Yin_C_G0961_v11.md#delays) | I checked the split, common divisor, uniform margins and both signs in (13). |
| [Finding](#finding) | [Components](../../claims/Yin_C_G0961_v11.md#fibers) | I checked constancy of the fiber counts, simple lifts and (14) with repeated critical values. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0961_v11.md#growth) | I checked harmonicity, the step count, reciprocal pairing, confinement and (4). |
| [Finding](#finding) | [Progression](../../claims/Yin_C_G0961_v11.md#progression) | I checked the torsion orders, reduction at nine, quintic and irreducible quotient. |
| [Finding](#finding) | [Directions](../../claims/Yin_C_G0961_v11.md#directions) | I checked the phase, derivative counts, exact factorization and both shorter sums. |
| [Finding](#finding) | [Supply](../../claims/Yin_C_G0961_v11.md#limits) | I checked what the test would require on a shrinking sequence. |
| [Finding](#finding) | [C961 v4](../../claims/Yin_C_G0961_v4.md#arithmetic) | I checked the comparison with the earlier count for the two prescribed seeds only. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment and the strict record reduction in (9) through reciprocity and even degree. |
| [Finding](#finding) | [Record decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked the selection of the strict record argument for all integer competitors. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the finding and its binding for the record reduction. |
| [Finding](#finding) | [C345 v1036](../../claims/Yin_C_G0345_v1036.md#statement) | I checked (1) for nonzero integral triples with unit gcd and full support rational relation. |
| [Finding](#finding) | [Gap decision](../../claims/Yin_C_G0345_v1036.md#decision-pencil) | I checked the selected absolute gap for the original logarithmic measures. |
| [Finding](#finding) | [R2619](Yin_R_G2619_v1.md#finding) | I checked the fixed gap finding, its input digest and its precise scope. |
| [Finding](#finding) | [C904 v329](../../claims/Yin_C_G0904_v329.md#reflection) | I checked the reflected inequality at power one for the original simple roots. |
| [Finding](#finding) | [C1039 v7](../../claims/Yin_C_G1039_v7.md#groups) | I checked the series before truncation for one full group. |
| [Finding](#finding) | [C901 v166](../../claims/Yin_C_G0901_v166.md#roots) | I checked both signs from delay sixteen, convergence and the cyclotomic complement. |
| [Finding](#finding) | [Cubic decision](../../claims/Yin_C_G0901_v166.md#decision-primitive-plastic-salem-boyd-factors) | I checked the selection of the parent root argument. |
| [Finding](#finding) | [R562 v1226](Yin_R_G0562_v1226.md#finding) | I checked the root count, endpoint signs and convergence covered by this finding. |
| [Finding](#finding) | [C901 v469](../../claims/Yin_C_G0901_v469.md#degree) | I checked the three conjugacies, degree sum and eventual simplicity. |
| [Finding](#finding) | [Torsion decision](../../claims/Yin_C_G0901_v469.md#decision-heights-near-a-fixed-perron-number) | I checked the selected bound for the full parent polynomial. |
| [Finding](#finding) | [R562 v1586](Yin_R_G0562_v1586.md#finding) | I checked the scope of the torsion calculation and its review binding. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I used §1 of arXiv v1 for the natural logarithm and Haar probability. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including leading coefficient, monomials and circle zeros. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the TIFR edition, Part I, §1.2, (1.2) with the recorded boundary treatment. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the strict disk hypotheses and multiplicities of Corollary 7.44 in the May 2023 notes. |
| [Finding](#finding) | [R1505 on ABR01](Yin_R_G1505_v1.md#source-completeness-and-limits) | I used the statement evidence for second edition 3.4 in dimension two. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | I checked the probability kernel and reproduction on smaller disks using pp. 12–15. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I used pp. 3 and 6–7 for degree and irreducibility at statement depth for every positive order. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the use of Lemma III.6.11 over the integers for the monic quintic. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope and endpoint qualification of the retained inspection of pp. 169–175. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative inequality and positive reciprocity on the record tail. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the total measure convention and the p. 322 Kronecker qualification for the complementary factors. |
| [Finding](#finding) | [Hir06](../literature/Hir06/Yin_U001.md#hir06-u001) | I checked the Salem–Boyd attribution at the fixed cubic interface. |
