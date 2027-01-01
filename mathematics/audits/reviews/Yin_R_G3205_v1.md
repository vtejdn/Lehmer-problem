---
author: Yin
---

# Independent review of partial sums between two hidden intervals

## Finding

At 2027-01-01T07:15 UTC I independently reviewed the complete mathematical statement and argument of [C990 v15](../../claims/Yin_C_G0990_v15.md#statement) for Sheng Yin.
The SHA-256 of the entire working file was `8DF15600CD797A9F8ED190A886486EB328870D3E0B9D829C7A405D20C4BB1DCD`.
I was an isolated agent with no role in developing the proof.
I formed my initial findings from the candidate and the relevant mathematical arguments of its fixed inputs with assessment histories withheld.
I then checked the applicable input decisions, review evidence and cited source records.
I received no development dialogue or author defense.

I found no mathematical gap in (1) through (20) or in the stated conclusions at their respective hypotheses.
For either choice of support in (4), the probability estimate applies to each prescribed family uniformly in the fixed signing and the family.
The stronger disclosure at \(H=m\) uses (10).
This finding concerns the intermediate implication and leaves the existence of the shrinking sequences and the unrestricted gap undecided.

### Normalization and the two supports

The [original question](../../tasks/Yin_T_G0002_v1.md#contract) uses the total natural logarithm with multiplicities and leading coefficient.
After removing a power of \(X\), which has modulus one on the circle, the polynomial is nonzero at the center.
The centered Jensen correction adds \(-\log|\beta_j|\) for each interior root to the logarithm of the absolute constant term.
Boundary logarithms are integrable and contribute zero correction.
This gives the displayed measure, including constants, with no division by the degree.

At measure at most \(\log 2\) the degree \(j\) coefficient bounds \(2\binom ji\) give finiteness at each bounded degree.
The constant two supplies the ceiling, so failure of the unrestricted gap forces infinitely many strict decreases to zero.
Below this ceiling a strict minimizer has leading coefficient of modulus one, has no removable zero root and has nonzero constant coefficient of modulus at most \(e^\mu<2\).
A proper factorization would give a lower degree integer factor of positive measure at most \(\mu\) by additivity and nonnegativity.
The Salem minimal polynomial has just one expanding conjugate and product of root moduli one.
Thus in both cases \(d\to\infty\), the minimal degree of every chosen root is \(d\), and the constant coefficient gives \(\alpha^{-1}\in\mathbb Z[\alpha]\).
For fixed input the ratios involving \(\log n/n\) can be made arbitrarily small along multiples of \(sb\), and either length hypothesis implies \(n\mu\to\infty\).

For records, counting the binary values in C1018 v1 (9) and the \(n+1\) possible weights gives log support size at most \(n\mu+o(n\mu)\).
The squared atom masses therefore sum to at least \(\exp(-(1+o(1))n\mu)\).
For two independent uniform words each difference indicator is fair and the nonzero differences conditional on their support are independent fair signs.
The power series bound on \(\cosh(z/2)\) gives the lower tail exponent \(-2n\delta^2\) at \(z=4\delta\).
With \(\delta=\mu^{1/4}\) this tail is negligible even relative to the collision lower bound.
The remaining weighted average forces at least one sufficiently large \(T\) with the required signing fraction.

For Salem inputs, (2) is precisely the small error hypothesis of C990 v11 at the expanding root with \(\lambda=\mu\) and \(\nu=0\).
Its ordered pairs give distinct ternary signings for every chosen conjugate by minimality of \(P\).
I checked that the two bounds there use the same \(h\).
In the notation of v11, the mixed suffix blocks give a required sign within \(2b\) steps, so each reversal leaves error below \(2(\beta^{2b}-1)\) and the next needs at least \(D\) steps.
The prefix covers the required tail since \(\beta^p\ge2\), giving the controlled coordinate of radius \(6n\).
The cell count includes this coordinate only once and counts each complex pair twice.
For distance to the resulting fiber of measure at least \(e^{-a}\), revealing \(n\) fair signs gives conditional ranges of length at most one.
The exponential bound \(e^{nu^2/8}\) and restriction to the fiber give mean distance at most \(\sqrt{na/2}\).
Pairing a word and its negative costs at most \(2\sqrt{2na}\) on at least half the cube by the expectation bound.
Each hole costs one and each mismatch on an occupied position costs two, giving the multiplicity in v11 (4).
With \(L=\log(1/\mu)\) and \(\rho=\mu/L\), v11 has \(E=(2+o(1))n\rho\), and replacing \(\log(1/\rho)\) by \(L\) in the selected summand costs \(O(n\rho\log L)=o(n\mu)\).

Dividing by \(\binom nh\) selects a single support.
For \(h>0\), the derivative of \(u(\log(en/u)-L/2)\) is positive through \((2+o(1))n\mu/L=o(n\sqrt\mu)\).
Its endpoint value is \((1+o(1))n\mu\), and the binomial loss after subtracting \(hL/2\) is zero at \(h=0\).
Together with the original \(n\mu\) loss this proves the second line of (4).

For any fixed valid \(\sigma\), taking the positions of agreement with \(\tau\) is invertible by changing the signs on the complement.
The half-sum and half-difference vanish in both coordinates, including evaluation at one.
The sample space therefore has exactly \(A(T)\) distinguished subsets, including the empty and full subsets.
No independence of their individual bits is required.

### Disclosure and the conditional sample space

The norm in (11) is an integer determinant in the power basis, diagonalized at all distinct conjugates.
A nonzero difference requires \(V\ge1\).
After translation and scaling, the product of the scaling factors is one, with conjugate factors equal.
For \(V\ge1\), at most \(8V^{1/d}\) intervals per real coordinate suffice, and common cells force real and complex differences of modulus at most \(1/2\) and \(\sqrt{2}/2\) respectively in the scaled coordinates.
The norm exclusion gives (11), including \(V=1\).

The \(2m/H\) offsets partition the positions, so maximizing occupancy gives (6) before the sampling.
Shifting a row by the tile start leaves at most \(sd\) possible nonzero differences of coefficients, each bounded by one, at exponents below \(sb\).
The product of embedding bounds is \((sd)^d e^{sb\mu}\).
Only \(|T|-w\) exterior bits are free, and a block count has at most \(d+1\) values.
Thus (12) is an upper bound even when the data are dependent.
After division by \(N\), the cost above the exterior bits is at most \(1/8+o(1)\) since \(s\ge16\log_2 d\), \(s=O(\log d)\) and \(2m\mu/\log 2\le1/16\).
The losses in bits from (4) are at most \(1/(16H)+o(1)\) and \(1/(8H)+o(1)\) per selected position.
Counting partitions in small fibers and dividing by \(A(T)\) gives exponents per \(N\) at most \(-1/16+o(1)\) and \(-1/2+o(1)\), respectively.

For a realized \(\mathcal D\), each tile row has only its own block counts and row total to meet on \(T\).
The holes are fixed and these constraints together with the exterior already imply both global equalities.
Every element of the resulting Cartesian product therefore has the same conditional mass.
At a fixed node, \(t+g=x+(q/2)b\) and \(y\le(p+q)b\), so the hidden bits are exactly the occupied selected positions of its two children.
Subtracting the fixed rest of the tile determines the row totals on the node.
Each filling counted by \(F_v\) has exactly one extension with that observed exterior, giving conditional mass \(1/F_v\).
In particular (13) is a probability over the original uniform choice of \(U\), with no lower bound asserted for every possible exterior.
This also covers \(q=2\), empty blocks and cuts at the outer endpoints of the word.

### Pairing the children and avoiding the lists

The past sum at \(x\) enters (14) with factor \(\alpha^{x-t}\), and the negative future sum at \(y\) enters with factor \(\alpha^{y-t}\).
Subtracting the contributions in \([t,y)\) on the future side includes the whole gap in \(E_v^+\).
The known offset on the past side makes \(c_t\) a translate of \(S_v\), and the complementary carry follows by subtraction from the full carry.
For \(H=1\) this identifies the two list problems and \(g=(2m-1)d\sim(\log 2)d/(16\mu)\).

For a realized \(Z_v\), multiplying by \(\alpha^t\) recovers the left child totals, and subtracting these from the node totals gives the right child totals.
Every pair of fillings for these two sets of totals is compatible, giving exactly \(F_{v_-}F_{v_+}\) choices.
At a leaf each row occupies one block of length \(d\), where a difference vanishing at \(\alpha\) has degree below \(d\) after shifting and hence vanishes coefficientwise.
Thus all leaf counts equal one.
Each internal count except the root occurs once in each part of the product of the realized ratios, proving (15) pointwise even with overlapping observations.

A tile without a rare split costs at most \((s-1)Hd/8\) bits of the log fiber size, and every tile costs at most \(sHd\).
On the large fiber event this gives \(1/4\le f+(1-f)/8\), hence \(f\ge1/7\).
Given \(\mathcal D_v\), at most \(2L_0\) listed vectors can each contribute rare mass at most \(2^{-Hd/8}\).
Summing over the \(s-1\) nodes and averaging over tiles bounds the probability of a hit fraction at least \(1/56\) by \(56(s-1)2^{1-Hd/16}=o(1)\), independently of the size of \(K\).
Removing these tiles leaves at least \(K/8\) with a rare miss.
Missing the added feasible vectors forces at least \(L_0+1>2^{Hd/16}\) possibilities even at integer thresholds.

### Aggregate disclosure and simultaneous choices

The common cut bounds the last left exponent in row \(r\) relative to \(t\) by \(-(H-r-1)d-1\) and the first right exponent from below by \(g+rd\).
There are at most \(qd/2\) terms on each side per row.
A difference has coefficients of modulus at most one because the signs stay fixed.
At expanding embeddings the left representation gives \(B/R\), at contracting ones the equality \(\Delta S_v=-\sum_r\Delta Y_{v,r}\) gives \(BR^g\), and at unit modulus the bound is \(B\).
The contracting estimate requires the same row totals for the two fillings.
All powers belong to the order, and the expanding and contracting products are \(e^\mu\) and \(e^{-\mu}\).
This gives \(V=B^de^{-(g+1)\mu}\) and both branches of the aggregate count after (19).

For \(H=m\), (10) gives \(\log d=o(m)\) and \(\log m=o(m)\), uniformly allowing \(q\le s\).
Thus the number of feasible aggregate values is at most \(2^{o(md)}\).
At fixed \(\mathcal D_v\) the union over these values of the prescribed and added lists has size at most \(2L_1\,2^{o(md)}\le2^{1+md/16}\).
Rarity still uses the law given \(\mathcal D_v\) alone, so the rare mass in this union is at most \(2^{1-md/16}\).
The same fraction estimate applies, and escape from the union forces at least \(L_1+1>2^{md/32}\) possibilities at the sampled aggregate itself.
Equation (14) preserves the actual carry there.

The bounds apply separately to every family fixed in advance.
For either input case one may fix its support and signing once and take a finite union of the error events for the separate layouts and disclosure tests on the same \(U\).
The exceptional set may depend on the prescribed family.
For a fixed selection of nodes in distinct tiles, conditioning on \(\mathcal D\) and the exterior of their union leaves separate uniform factors, also after feasible local aggregate restrictions.
For a selection depending on \(U\), each witnessing replacement has zero change in signed count and algebraic sum and lies entirely before or after every other selected pair.
Consequently all the replacements combine and preserve the other selected carries.
The feasible sets refer to the original sample, and lists depending on the exterior can change.
Independence after selection and a common successful scale lie outside the conclusion.

Both basic list bounds allow every rate of shrinkage subject to the corresponding length condition and arbitrary hole locations on a support satisfying (4).
Any rule using fewer observations can ignore the additional data, and each witness for the larger disclosure remains feasible for the smaller one.
Disclosing \(S_v\) when \(H=1\) reveals the whole vector.
On any subsequence with \(\mu\log d\) bounded below by a positive constant, \(m=O(\log d)\), \(md\le B\le smd/2\) for \(H=m\), and \((g+1)\mu=O(d)\).
The logarithm of the bound in (20) is then of order \(d\log d\), so it supplies no uniform \(o(md)\) estimate there.
This limitation of the estimate also applies along such subsequences of oscillating rates and gives no impossibility assertion about the underlying vectors.

### Source completeness and prior evidence

I found the local source evidence sufficient for the uses above.
Den09 v1 supplies the Haar probability convention, and its audit derives the root formula using Hay59, Part I, Section 1.2, pages 3–4, (1.2), including boundary zeros.
Smy08 v2 supplies the Salem convention.
For the cube estimate in v11 I checked the conditional use of the centered moment bound in Hoe63 and the attribution recorded in [R1663](Yin_R_G1663_v1.md#finding).
These checks use the recorded inspections without a new review of the original publications.

I checked the selected decisions and the relevant findings for [strict minima](Yin_R_G1890_v1.md#finding), [embedding counts and gaps](Yin_R_G3108_v1.md#finding), [the common omission count](Yin_R_G2815_v1.md#finding) and [sign reversal](Yin_R_G2038_v1.md#finding).
For the two inputs to the omission count I checked the [cell estimate](Yin_R_G2035_v1.md#finding) and the [cube estimate](Yin_R_G1896_v1.md#finding).
The mathematical texts before assessment history, ending with one line feed, match the reviewed digests, using the [revised digest in R3108](Yin_R_G3108_v1.md#graded-attribution) for C1018 v1.
I used these findings only to check coverage of the cited interfaces.
The review covers the mathematical comparison with L505 and excludes development history and Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C990 v15 statement](../../claims/Yin_C_G0990_v15.md#statement) | I checked both input classes, all roots, the layouts, the observation rules and the probability and realization quantifiers. |
| [Finding](#finding) | [C990 v15 comparison](../../claims/Yin_C_G0990_v15.md#origin) | I checked the change from prediction using the past to observations at both ends. |
| [Finding](#finding) | [C990 v15 support](../../claims/Yin_C_G0990_v15.md#support) | I checked the collision and omission counts, the losses in (4) and the bijection for each fixed signing. |
| [Finding](#finding) | [C990 v15 embedding boxes](../../claims/Yin_C_G0990_v15.md#boxes) | I checked the determinant, the scaling of conjugate pairs and both ranges of (11). |
| [Finding](#finding) | [C990 v15 fibers](../../claims/Yin_C_G0990_v15.md#fibers) | I checked (12) and (13), the conversion to bits and the conditional product over tile rows. |
| [Finding](#finding) | [C990 v15 splits](../../claims/Yin_C_G0990_v15.md#splits) | I checked both boundary identities, the exact sample space at each node, child pairing and (15) and (16). |
| [Finding](#finding) | [C990 v15 lists](../../claims/Yin_C_G0990_v15.md#lists) | I checked the conditional rare mass, the fraction estimate and strict feasibility after rounding. |
| [Finding](#finding) | [C990 v15 gap](../../claims/Yin_C_G0990_v15.md#gap) | I checked both exponent endpoints, cancellation at contracting embeddings and the product in (18) through (20). |
| [Finding](#finding) | [C990 v15 aggregate](../../claims/Yin_C_G0990_v15.md#aggregate) | I checked the uniform cost under (10), the union over aggregate values and the law used for rarity. |
| [Finding](#finding) | [C990 v15 choices](../../claims/Yin_C_G0990_v15.md#choices) | I checked disjoint replacements, preservation of carries and the restriction on conditioning after selection. |
| [Finding](#finding) | [C990 v15 limits](../../claims/Yin_C_G0990_v15.md#limits) | I checked the implications for strict records, weaker observations and the separate shrinking regimes. |
| [Finding](#finding) | [C933 v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment, strict decreases, degree growth, irreducibility and the unit condition. |
| [Finding](#finding) | [C1018 v1 digit values](../../claims/Yin_C_G1018_v1.md#statement) | I checked the definitions of the digit alphabet, field and total measure used in (9). |
| [Finding](#finding) | [C1018 v1 counting](../../claims/Yin_C_G1018_v1.md#count) | I checked (9) with two digits and compared the norm argument with (11). |
| [Finding](#finding) | [C1018 v1 gap comparison](../../claims/Yin_C_G1018_v1.md#decoding) | I compared the embedding estimate at a gap with the difference argument in v15. |
| [Finding](#finding) | [C990 v11 ordered pairs](../../claims/Yin_C_G0990_v11.md#statement) | I checked (1) and (2) for the Salem input and the same omission count at every root. |
| [Finding](#finding) | [C990 v11 finite bound](../../claims/Yin_C_G0990_v11.md#finite) | I checked the finite parameters and the multiplicity in (4). |
| [Finding](#finding) | [C990 v11 real root](../../claims/Yin_C_G0990_v11.md#control) | I checked the prefix cover, both signs in the suffix, reversal spacing and the controlled radius. |
| [Finding](#finding) | [C990 v11 opposite words](../../claims/Yin_C_G0990_v11.md#opposite) | I checked the common fiber, the distance bound and the cost of each hole and mismatch. |
| [Finding](#finding) | [C990 v11 passage to the limit](../../claims/Yin_C_G0990_v11.md#scale) | I checked the simultaneous bounds for one size and the uniform logarithmic errors. |
| [Finding](#finding) | [C933 v89 sign reversal](../../claims/Yin_C_G0933_v89.md#products) | I checked the equivalence between a valid sign change on a relation and two vanishing color sums. |
| [Finding](#finding) | [L505 v1 balanced signs](../../ledger/Yin_L_G0505_v1.md#test) | I checked the use of the additional coordinate at one for a fixed original signing. |
| [Finding](#finding) | [L505 v1 earlier lists](../../ledger/Yin_L_G0505_v1.md#loss) | I checked which choices the earlier prediction rules could observe. |
| [Finding](#finding) | [Den09 U001 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the natural logarithm in v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction with multiplicities, leading coefficient and removal of zero roots. |
| [Finding](#finding) | [Hay59 U001 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the analytic hypotheses, sign and boundary terms in Part I, Section 1.2, (1.2). |
| [Finding](#finding) | [Smy08 U003 Salem convention](../literature/Smy08/Yin_U003.md#smy08-salem-number) | I checked the conjugate pattern in v2, Section 8 and its measure. |
| [Finding](#finding) | [C933 v88 cells](../../claims/Yin_C_G0933_v88.md#cells) | I checked the coordinate counts for the unequal embedding radii used in v11. |
| [Finding](#finding) | [C933 v37 cube distance](../../claims/Yin_C_G0933_v37.md#sparsity) | I checked (13) for distance to a nonempty fiber of the independent sign cube in v11. |
| [Finding](#finding) | [Hoe63 U001 moment estimate](../literature/Hoe63/Yin_U001.md#independent-sum) | I checked the bound on page 22, (4.11) through (4.16), applied to one conditional distribution at a time. |
| [Finding](#finding) | [G0002 v1 original question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the polynomial class, normalization and scope of the conditional result with the original question. |
