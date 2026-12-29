---
author: Yin
---

# Independent review of the two counts for projected quotients

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T21:29 UTC I found the full statement and argument of [C986 v37](../../claims/Yin_C_G0986_v37.md#statement) supported, including (1)–(13) and the limitations on transfer to one numerator.
The reviewed file before assessment had 19,025 bytes and SHA-256 7E2BA85F8BDBFB841B1AE9C34256980D53B303C1C86EAE766826FA51EC00A21E.
Sheng Yin is the human record author.
I worked as a Codex reviewer in a separate isolated context and took no part in developing or repairing the proof.
I received the fixed candidate, assignment and startup facts and reported my initial findings from the candidate before reading the cited mathematical passages, source evidence, decisions and prior findings.
I used no development discussion, author defense or strategy material.
This review concerns an intermediate result and makes no Claim or Task decision.

### Parameters, classes and residues

For every sequence in the statement, each root is nonzero and of infinite order by irreducibility and positive measure.
Voutier's Corollary 2 gives \(\mu>2/\log^3(3d)\), since the minimal polynomial has degree \(d\) and its total logarithmic measure is \(\mu\).
Thus \(d\to\infty\), \(d=o(n)\), \(L\sim n\) and \(J=o(\log n)\) under the length hypothesis.
For fixed \(0<\eta<1\), this gives \(1/\mu=o(n^{1-\eta})\) and the claimed \(O_\eta(\mu^{1/6}J^{3/2})\) ratio when \(b=O(\mu^{5/6}\sqrt J)\).
For each successive pair \(P,F\) one can choose \(n\) large enough for both ratios in (4) to tend to zero since \(\log(n+2d)/n\to0\) at fixed data.

The triangular minor gives both full rank of \(D\) and surjectivity of its transpose on integer lists.
Multiplication by \(G\) identifies the quotient group with \(\mathbb Z^n/G\mathbb Z^n\).
For a length \(s\ge d\), the remainder matrix \(V_s\) starts with the identity, so the columns of \(V_s^{\mathsf T}\) give a basis of the integral recurrence lattice.
Its squared covolume is the Gram determinant of the \(s-d\) shifts of \(P\) by the complementary kernel calculation.
The lower bound follows by reflecting exterior factors in each monic residual, which leaves coefficient norm unchanged and gives leading modulus \(e^\mu\).
Evaluation of \(V_s\) at all roots bounds the product of row norms by \(s^{d/2}e^{(s-1)\mu}\), and the absolute Vandermonde determinant is at least one.
This verifies (7) uniformly, including the empty shift list at \(s=d\).

Equal classes give an integral residual difference \(y\) because the difference of the real cofactors is integral.
For \(N\ge2d-1\) the first \(d\) entries of each of its \(d\) consecutive windows form the square Hankel matrix.
For \(y\ne0\) the numerator of its continued series is nonzero of degree below \(d\), so the resultant with \(P\) cannot vanish.
The windows thus span a sublattice of full rank at length \(N-d+1\), giving exactly the exponent \((N-2d+1)\mu\) in (8).
For the signed words, contraction of the residual projection gives \(\|y\|_2\le2\sqrt m\,\ell(F)\), whose \(d\)-th power has logarithmic upper bound \(o(\mu n)\) by (4).
Since \(N-2d+1\sim n\), we must have \(y=0\).
Irreducibility and \(P\nmid F\) then give equal residues of the two words, and a difference divisible by \(P\) adds an integral cofactor by monic division.

For \(m\sim n\), the normalized matrix \((V_m V_m^{\mathsf T})^{-1/2}V_m\) is a contraction.
The radius \(\sqrt m+\sqrt d/2\) therefore covers the unit cubes about all signed residues in this metric.
Equation (7) and the bound \(2^d\) for the unit ball volume yield the stated uniform upper count.
For the lower count the residue character factors lie in \([1-2\mu,1]\), eventually nonnegative.
Removing the character of the target and applying \(1+u\le e^u\) with \(u=\mu(\cos\psi-1)\) at each phase \(\psi\) gives (9).
The uniform finite length conclusion of C933 v136 gives \(\log Z_{T,s}(\sigma)=o(\sigma s)\) at \(\sigma=m(T)\) for \(T=P,P^2\), with no restriction on multiplicities or \(s\ge1\).
Here the upper estimate follows by setting the intensity equal to \(\sigma\), and the lower bound zero for the logarithm follows by averaging the exponent.
Summing the atom bound to total mass one gives the lower count, and the same bound applies to each projected class.

### Uniform approximation and packing

The two exceptional sets in the grid argument have respective measures at most \(4b/t\) and \(e^{-t/4}\) by (2).
As \(t/J\to\infty\), their total bound \(\rho\) satisfies \(\rho J=o(\mu)\), also for \(b=0\).
The mean grid count equals \(n\) times the actual exceptional measure, so one grid has at most \(\lfloor n\rho\rfloor\) exceptional values.
Inversion on that grid strips off the common rotation, and the complementary squared norm is at most \(n e^{-t/2}\) with the \(1/n\) Fourier normalization.
Discarding at most \(ne^{-t/4}\) more positions leaves error at most \(e^{-t/8}\).

For a fixed exceptional set, the unrotated part has at most \(2r\) real parameters even if its entries elsewhere are arbitrarily large.
A dependence among more than \(2r\) linear parts forces a constant weighted sum of affine values.
Choosing the two opposite sign patterns on the support of the dependence forces this sum to be both nonnegative and nonpositive, with strictness on at least one side even for a dependence of one sign.
The binary shattering inequality thus counts all clipped lists simultaneously, including ties.
Clipping preserves both components at retained positions, and the angular error there is at most \(2\pi A/\lceil A/\mu\rceil\).
The retained positions need no separate encoding.
For \(x=r/n>0\), \(x=o(\mu/J)\) implies \(x\log(e/x)=o(\mu)\) by writing \(x=(\mu/J)\epsilon\) and using \(\epsilon\log(1/\epsilon)\to0\).
At \(r=0\) the frequency set is empty and the unrotated part is zero.
Thus (10) holds uniformly for fixed \(C,\alpha\) with the asserted list size.

The first \(h\) observations give injectivity on \(U_T\), and its volume is that of the radius \(1/16\) ball divided by the product of singular values of \(W_T\).
For \(P^2\) the basis change using the shifts of \(P\) has determinant one by monicity.
The two diagonal evaluation blocks give absolute determinant \(\lvert\operatorname{disc}P\rvert^2\) since the product of the derivative moduli is \(\lvert\operatorname{disc}P\rvert\).
The Taylor row estimate consequently bounds that singular value product by \(L^{2d}e^{L\sigma}\).
For \(P\) use (7), and in both cases the inscribed open cube loses only \(O(d\log L)\) in logarithmic volume.
This proves (11) without a polynomial-dependent error constant.

At each fixed \(k\) the Fejér kernel equals \(k\) at zero, is continuous and nonnegative, and its nonconstant cosine weights sum to \(k-1\).
The selected frequency can depend on the parameter.
Padding loses at most \(2d\), and moving inside a translate loses at most \(2\pi(k-1)\sqrt L/16\).
Both are \(o(n)\) at fixed \(k\).
The exponential of the cosine has absolutely summable nonnegative Fourier coefficients by expanding the exponentials in the two opposite characters.
Multiplication by the frequency preserves Haar probability, and integration retains only terms with zero total character, so removing all offsets bounds the integral from above.
Disjointness and (11) bound the logarithmic count divided by \(\sigma n\) in upper limit by \(1-(\alpha k-1)/(k-1)\), even after summing over \(k-1\) choices.
Sending \(k\) to infinity now gives (12), including \(\alpha=1\).

### The two disjointness arguments and the transfer limit

Reciprocity turns the first forward recurrence on the padded list into convolution with \(P\), and the next application acts by \(D^{\mathsf T}\).
Thus (13) has the claimed lengths and order of coefficients.
For the full group, intersecting translates yield a real homogeneous solution of norm at most \(1/8\) congruent to the padded difference.
Its integral end coordinates vanish, and positive definiteness of \(G\) kills its middle.
This proves disjointness for distinct classes and gives the exponent \(2(1-\alpha)\) in units of \(\mu n\).

For shifted words the transpose of the length-\(L\) recurrence is multiplication from length \(N\) by \(P\).
Inverting each linear factor on its image from the stable end uses at most \(L\) shifts of norm at most one, so the least norm right inverse of the recurrence has norm at most \(L^d\).
Its image on the residual space has dimension at most \(d\).
Packing balls of radius \(1/32\) gives the claimed cover with logarithmic cost \(O(d^2\log L+d\log\ell(F))=o(\mu n)\).
A displacement of norm \(1/16\) or less costs at most \(\sqrt n/256\) positions at threshold \(n^{-1/4}\).
Within a group the two end differences have magnitude at most \(1/8\), so subtracting the small homogeneous solution leaves integer end coordinates of magnitude at most \(1/4\).
The remaining middle list supplies an integral multiple by (13).
Distinct classes in this group therefore have disjoint translates for \(P\), giving exponent \(1-\alpha\) after summing both covers.
Combining with (9) gives (6).
A common allowance of \(o(n)\) exceptional coefficients permits every fixed \(\alpha<1\) eventually, giving logarithmic count \(o(\mu n)\).

For a shift sum, the lift differs from the real cofactor by an integral polynomial of the stated length.
This gives the exact quotient identity off the finite pole set and preserves nondivisibility when \(P\nmid Q\).
For fixed \(F,w\) the independent centered digits give \(\mathbb E|Q(z)|^2=m\mu\) on the circle, and a finite sum of nonnegative integrals allows infinite energy as well.
The resulting order \(n\) upper bound from an \(O(1/\mu)\) input neither controls the residual divided by \(P\) nor gives the saving in (2).
For the trial assertion each trial has the stated marginal digit law for its prescribed data and the error terms are uniform on the interval of lengths.
The sum of the probabilities costs only \(o(\mu n_0)\) in the exponent, without independence between trials.
The counts do not exclude an exceptional nonzero class.

### Inputs and scope of verification

I found the source identifications adequate at the scopes used.
I checked the selected decisions and relevant finding bindings of the cited Claims, and checked the pressure statement, the final limit argument and the applicability of the two independent reviews selected for it.
The first 27,200 bytes of C933 v136 match the digest in those reviews.
I relied on that accepted theorem without repeating the proof of its auxiliary estimates.
The shattering induction applies to all binary families, and the finite kernel formula uses no disputed Lipschitz rate.
I used the recorded source inspections for normalization, the strict-record reduction and Voutier's bound without auditing the original publications anew.
The continuous volume, rational projection and single quotient comparisons supply context only.
Research history, Task completion and formal verification were outside this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0986_v37.md#origin) | Mathematical motivation and the two comparisons, excluding assignment history. |
| [Finding](#finding) | [Two counts](../../claims/Yin_C_G0986_v37.md#statement) | All sequences, budgets, quantifiers, (1)–(6), the example and the limiting fraction of bounded coefficients. |
| [Finding](#finding) | [Classes](../../claims/Yin_C_G0986_v37.md#classes) | Group index, (7)–(9), eventual equivalence, support count and individual atom bound. |
| [Finding](#finding) | [Centers](../../claims/Yin_C_G0986_v37.md#centers) | Uniformity of (10), rotation, arbitrary witnesses, clipping, comparisons and both binomial counts. |
| [Finding](#finding) | [Pressure](../../claims/Yin_C_G0986_v37.md#pressure) | Finite recurrence, both volumes, frequency selection, offsets, translated integrals and order of limits in (11)–(12). |
| [Finding](#finding) | [Full group](../../claims/Yin_C_G0986_v37.md#whole) | Both equalities in (13), homogeneous solution and the count with multiplicity two. |
| [Finding](#finding) | [Shifted words](../../claims/Yin_C_G0986_v37.md#shifts) | Right inverse, covering cost, matching coordinates, end zeros, count and probability. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0986_v37.md#transfer) | Exact division, nondivisibility, fixed weight, marginal laws, trial count and remaining obstruction. |
| [Finding](#finding) | [Continuous volume](../../claims/Yin_C_G0936_v1.md#statement) | Lebesgue volume of a real parameter set as a comparison only. |
| [Finding](#finding) | [Rational projection](../../claims/Yin_C_G0933_v214.md#projection) | Rationality from the Gram system for a monomial as a comparison only. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0933_v35.md#records) | Strict decrease, irreducibility, units and eventual reciprocity of the example sequence. |
| [Finding](#finding) | [Single quotient](../../claims/Yin_C_G0986_v31.md#statement) | Order of the budget and the strict record threshold in (2)–(3) as comparisons only. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_G0986_v1.md#count) | Forward equations, lattice coordinates and polynomial discriminant convention. |
| [Finding](#finding) | [Volume convention](../../claims/Yin_C_G0986_v2.md#statement) | Length range and logarithmic covolume equal to half the logarithmic determinant. |
| [Finding](#finding) | [Volume bounds](../../claims/Yin_C_G0986_v2.md#growth) | Both sides of (1) at each admissible length. |
| [Finding](#finding) | [Hankel determinant](../../claims/Yin_C_G0986_v7.md#setting) | Nonvanishing by the resultant before the later restrictions on length. |
| [Finding](#finding) | [Gram identity](../../claims/Yin_C_G0933_v66.md#gram) | Integral kernel basis, complementary determinants and monic residual lower bound. |
| [Finding](#finding) | [Taylor rows](../../claims/Yin_C_G0933_v66.md#taylor) | Formula (13) with two rows per root and the Taylor determinant retained. |
| [Finding](#finding) | [Unit cubes](../../claims/Yin_C_G0933_v66.md#rates) | Ellipsoid proof with the Euclidean norm bound for signed words. |
| [Finding](#finding) | [Shattering](../../claims/Yin_C_G0345_v570.md#shattering) | Binary family induction alone, applied to all threshold comparisons. |
| [Finding](#finding) | [Pressure theorem](../../claims/Yin_C_G0933_v136.md#statement) | Arbitrary monic inputs including repeated roots, all finite lengths at the critical intensity. |
| [Finding](#finding) | [Pressure limits](../../claims/Yin_C_G0933_v136.md#limits) | Fixed input order of limits for the pressure conclusion. |
| [Finding](#finding) | [Pressure decision](../../claims/Yin_C_G0933_v136.md#decision-one-frequency-transition) | Adoption of (1) and the two independent findings. |
| [Finding](#finding) | [Free phases](../../claims/Yin_C_G0986_v30.md#packing) | Nonnegative Fourier expansion and separation method only. |
| [Finding](#finding) | [Linear factor](../../claims/Yin_C_G0986_v28.md#projection) | Least singular value estimate for each complex factor on a finite interval. |
| [Finding](#finding) | [Normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Natural logarithms, multiplicities and degree times absolute height. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published p. 169 as used in the strict record reduction. |
| [Finding](#finding) | [Degree bound](../literature/Vou96/Yin_U001.md#height) | Author manuscript, Corollary 2 for a nonzero nontorsion root of degree at least two. |
| [Finding](#finding) | [Finite kernel](../literature/Tao10/Yin_U001.md#fejer-rate) | Proof of Proposition 9 in the HTML edition, finite multiplier and normalization only. |
| [Finding](#finding) | [First pressure review](Yin_R_G2152_v1.md#finding) | Independent coverage of C933 v136 (1), including finite lengths and multiplicities. |
| [Finding](#finding) | [Second pressure review](Yin_R_G2153_v1.md#finding) | Independent verification of unrestricted monic inputs and the final limit order. |
