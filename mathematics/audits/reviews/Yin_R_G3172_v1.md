---
author: Yin
---

# Precision of rational multiplication on a signed cyclic grid

## Finding

At 2027-01-01T05:02 UTC I independently reviewed the whole working text of C931 v6 for Sheng Yin.
Its SHA-256 was `CACC66BBB8BB83378090942C75DABF93DD39B3DB520B9D51A1B18F9A35A7B9C3`.
I find the exact price, both rate bounds, the stated converse constructions and the separation of the two controls valid under the specified hypotheses on one price.
This finding concerns the intermediate claim at this hash.
It assumes the one-place implication for every required weighted boundary over the fixed splitting field.
The existence of a price satisfying all the assumptions and a verdict on either Lehmer Task lie outside this review.

I worked as a separate agent in a fresh context and took no part in developing the proof.
I received no proposer dialogue or defense.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
A precision note preceding the history in C262 v2 mentioned the older v1 registration.
I isolated the two older proofs placed after decision blocks by their mathematical anchors.
I then compared the relevant decisions, findings and local source records at their actual interfaces.
I used C931 v5 only to identify the origin of the complementary vertex construction and checked the weighted square from the formulas in v6.

### Coordinates, norms and the exact price

For \(D_\rho e_j=\rho^j e_j\), the wrap coefficient of \(D_\rho S_\epsilon D_\rho^{-1}\) is \(\epsilon\rho^{1-N}=\rho\).
The remaining factor \(\rho^i\) is canceled at input one, so even an arbitrary difference undergoes only entrywise unit factors in passing to \(P\).
The identity \(US=\operatorname{diag}(\zeta^t)U\) gives the second-register phase.
On the first register the sum over \(i\) after conjugation has exponent \(i(r'+t-r)\), which forces \(r'=r-t\).
Each \(b_t\) is nonzero, so its scaling can be reversed at one leg for the price comparison.

I checked the exact case of C931 v2, (9).
Two phases implement addition and subtraction with a negation, sending \((x,y)\) to \((y,x+y)\).
The outer Fourier change gives a weighted swap, whose factors can be inserted and removed where the opposite wires meet.
For unit crossed directions \(p,r\), lifting a maximizing supporting vector through the contraction gives opposite internal components by separation at common internal positions.
The unit bounds and the normalized price four force the exterior components to be \(p,r,-r,-p\).
Grouping the column pair of the first phase and the row pair of the second gives triangle bounds from at most \(q\) simple terms each.
The half-perimeter support function is obtained by independently pairing the directed edges with vectors of length at most \(1/2\).
Consequently the internal vectors \(u,v'\) lie in the disk of radius \(1/2\) centered at \(p/2\), from the partial sums \(0,p,p-u\) and \(0,-p,v'-p\) respectively.
Their sum is \(p+r\), so their midpoint is on the boundary and they coincide.
Subtracting the copying costs at \(\lambda p,\lambda r\) and letting \(\lambda\) grow leaves half the sum of the two vertical lengths and two crossed lengths.
This gives \(L+D\) in units of \(\log N\), matching the two triangles through the center.

The signed shifts preserve the coefficient list in each of \(N^2\) columns up to signs and positions since \(\deg Q<N\).
The norms are \(NC\) and \(|c|_p\), and the product of the evaluations equals the integral determinant, divisible by \(c^N\).
Character orthogonality gives mean square \(C^2\) over the grid at every infinite embedding.
These facts give (7) and both nonnegativity claims, including constant and single-term inputs.

### The weighted square

There are \(m\) connected ports of each type and \(d\) free ones of each type.
Sweeping through vertices and cells from top to bottom replaces two registers by two at every operation, with unused external inputs and finished outputs held fixed.
The inverse transpose of the vertex matrix sends \((u,w)\) to \((-u,u-w)\), also for even or composite \(N\).
Only boundary Fourier changes survive contraction.
Each first modification becomes a translation and a character up to a unit scalar.
The second changes send \((r,t+h)\) through (6) to \((r-t-h,t+h)\) and then to \((r-t,t)\).
Thus every boundary input has one path, all arguments before the shifts are independent of them, and exactly \(q^{2d}\) entries survive.

For \(J=12\) the vertical drops are positive and the drop from 2 to 3 is \(\xi+L\eta>0\).
For \(J=34\) the reverse vertical drops are positive and the drop from 4 to 1 is \(\xi-L\eta>0\).
For \(J=13\) the least left-to-right drop is \(-\xi-L|\eta|>0\), and the two left labels recover the translated second input by subtraction.
The complementary vertex pairs \(34,12,24\) recover \(u,w\), with the last pair giving \(u-w,w\).
The single-input outputs in the first two chambers need only the other right label.
Hence every calculation in decreasing projection uses already determined values even when unrelated vertices tie.
The resulting injection into \(2d\) external labels is bijective by the support count.

I checked the use of C928 v29, (9) and (10), on this exact support.
With \(a\) readers of a label of size \(q\), interpolation through degree \(2a(q-1)\) imposes \(g-h=\sum_{j=2}^a(v_j-v_1)\).
The two successive sums of local weights reduce there to \((g-h)^2\) and then \(\sum_{j=2}^a(v_j-v_1)^2\).
Extracting degree zero on powers costs only logarithmically in the power, and the free common \(v_j\) returns the old diagonal.
Replacing \(q\) by \(q^n\) and dividing by \(n\) leaves precisely the width increment.
The one-reader and coincident cases use a wire and local duplication respectively.

In the projection argument full tuples at a pole allow an arbitrary nonzero coefficient to be inserted once and its inverse to be applied once upon decoding.
The replicated tensor is locally reversible at the old positions, and convexity and homogeneity bound its price at the sum of the two placements.
The signed sums of chamber normals give a unique maximizing pole off the walls, with the coordinate normals providing the necessary projection margin after scaling.
Copying to the outer poles telescopes the width costs.
The competing projections lose a strictly positive multiple of the dilation, and the width differences are bounded by the sum of the maximum pole and leg radii.
Integration of the pointwise limit therefore cancels the pole term using \(2d\log q=\log|\operatorname{supp}\widehat B|\).
This argument uses equal readings only on the exact support.

In the plane the segment normalization gives \(d\sigma=d\theta/2\).
Integrating the support function on the successive vertex normal arcs sums the edge lengths with this factor.
Removing the connected \(I\) ports leaves, apart from linear terms with zero integral, \(m\) times the projected sum of the \(J\) offsets.
The three sums are \(L\eta,-L\eta,-\xi\), with the indicated chamber always maximizing.
The triangle has side lengths \(2L,D,D\), giving exactly the contraction upper bound \(m(L+D)\log q\).

### Simultaneous selection and the one-place test

For fixed first operations and a fixed boundary input, the independent uniform words give \(km\) independent uniform letters after translation.
The log weights at each place have mean \(\mu_u=N^{-1}\log|R|_v\).
Finite support of each distribution gives the quadratic bound for its centered log moment generating function in both directions, including constant distributions.
A common positive exponent works on the fixed finite set \(\mathcal S\).
The union bound \(2|\mathcal S|\exp(k(2d\log N-\gamma m))\) tends to zero uniformly for \(k\ge1\).
Dependence among paths or among places does not enter this estimate.

At infinity the scalar factors of normalized Fourier conjugation cancel and the support size contributes \(d\log q\) to the log norm.
At finite places each direction of conversion has \(2d\) inverse transforms of cost at most \(|N|_u^{-k}\) each.
This proves both sides of (11), including exact unit norm outside \(\mathcal S\).
The weights over each rational place sum to one by the local degree sum and the count of embeddings.
Thus the rational product formula cancels the means, and the finite conversion contributes at most \(2dk\log N\) to the height.
Together with the infinite term this gives (12) even at ramified primes.

At a finite test place every physical modification is a permutation followed by multiplication by units, so each product in the error contraction satisfies the claimed bound.
At infinity I conditioned on the second modifications.
In the physical basis they are fixed unitary factors around the error after the initial random operations.
For the product of the two first operations, averaging independent characters kills every off-diagonal entry of the conjugated Gram matrix and translations average all \(q^2\) diagonal positions.
The resulting scalar is \(\|E\|_u^2/q^2\).
The initial identity has squared entry norm \(q^{2d}\), and conditioning successively in circuit order multiplies the expectation by that scalar per cell, including on entangled registers.
The second moment gives failure probability at most \(1/4\) for (14).
Averaging each conditional estimate over the other choices gives a positive probability of simultaneous success for (10) at all places and (14) at the one tested place.

With \(\eta=a-A_v>0\), (7) gives exactly the norm bound in (13).
The log relative error in (14) is at most \(\log 2-km(\eta-\tau)+2dk\log N\), which is at most \(-km\eta/2\) on the chosen tail.
Here \(2d\log N<m\eta/8\) absorbs the finite conversion and \(\tau<\eta/8\) absorbs the weight fluctuation.
The two height contributions in (12) are each below \(n_u km\eta/16\).
These choices fix \(s\) independently of \(k\) even for small \(n_u>0\).

Every term remaining after subtraction of the all-error term has at least one saving \(k\delta\).
The other cells contribute at most a bounded excess per cell by the ordinary sum law, and the number of terms is bounded by \(2^m\) at a fixed placement.
Equation (9) makes the resulting discount relative to the actual boundary price.
If \(E_*=0\) this already contradicts (9) for large \(k\).
Otherwise fix one available large \(k\) and its entire boundary.
In the new power \(j\), retained words save at least \(jk\delta/2\) before a price overhead \(O_{s,L}(j)\).
Every discarded word has more than \(j/2\) error factors, and the other factors and the word count cost together at most \(4^j\) in relative norm.
One can choose the fixed \(k\) so the saving per copy stays positive and \(n_u(km\eta/4-\log 4)>h(B)\).
This contradicts the assumed implication for the same nonzero \(F\)-tensor \(B\) as \(j\) grows.
All error arguments allow unrestricted arrays over \(F\) at the chosen place.

### Rational constructions and the two suprema

The collapsed map is \(M_Q\) followed by the stack of signed shifts, up to padding and transpose.
The stack has Gram matrix \(NI\), and subtracting the transformed first block from each later block is integrally reversible.
The rank is \(N\) and the top exterior log norm is \(\log|R|_v+\chi_u(N/2)\log N\).
Subtracting its mean and the infinite half-entropy term \(\chi_u(\log N)/2\) from the entry log norm yields exactly (3).

I checked the strict-rate direction of the matrix formula over \(\mathbb Q\).
Maximal pivots and their inverse operations preserve the finite maximum norm.
At infinity orthonormal diagonalization preserves the Euclidean entry norm.
For an entropy cutoff below the rank exponent, polynomially many types fit within the rank budget, and discarded types contribute half their entropy at infinity and zero entropy term at finite places.
As the cutoff approaches \(\log N\), compactness leaves only the uniform distribution in the limiting maximum.
Strict slack allows a common positive discount and rational approximation of both real factors through the chosen rank for every sufficiently large power.
The finite eliminations use rational entries already.
Moving the four legs by \(L/2\) costs at most \(2Lk\log N\), leaving at least \(k\delta_0/2\) of saving for the indicated small heights since \(L+D\ge1\).

For every fixed \(L>0\) at infinity and at \(p\nmid N\) the second-register conjugations preserve the error norm in both directions.
The exceptional columns number at most \(q e^{-\gamma k}\), and the omitted entries cost at most \(q^{\chi_u}e^{k(\mu_u+\varepsilon)}\).
The two triangles then save \(k\gamma(L+D)/2\) before descent.
The coordinate projection onto the coefficient of \(1\) is bounded by compactness of the maximum-norm unit sphere over \(\mathbb Q_v\).
It fixes each target entry and has the same bound on the entire entry norm, independently of the array size.
Multilinearity in the four outer maps and the central map yields at most \([F_u:\mathbb Q_v]^5\) terms over \(\mathbb Q_v\) with the original label sizes.
Density and continuity at each fixed \(k\) give rational maps and scalars preserving these sizes.
The strict rate margin absorbs the fixed norm factor and the further error, while summing the rational realizations costs only a bounded price.
One takes the minimum discount and maximum starting power over the finite set of places, with distinct arrays allowed.

Only primes dividing \(R\) can have a positive finite threshold.
Summing gives \(N^{-1}\log R-\log c\) there and \(\log(C/c)=h(T_Q)-\log N\) after adding infinity.
Allowing omission of places covers zero thresholds and the empty set.
The same reasoning applies to each prescribed subset, with no endpoint conclusion.

### The controls

I used the divisibility of \(K\) and the common prime \(\ell\) specified in C931 v1.
At a hypothetical torsion zero for \(h=K,9K\), the six terms of \((Y-1)J_h\) partition into minimal rational relations whose monomial ratios have order dividing \(30\) within each block.
Grouping by prime-power residues excludes squares in the ratio order by linear independence, and in the squarefree case the prime cyclotomic relation requires every residue to occur.
Rank below two for the exponent differences would preserve vanishing along a one-parameter translate, excluded by the fixed-\(Y\) test and the specialization \(Y=1\).
The determinant bound \(4(h+1)\) thus gives the order bound \(120(h+1)\).
The prime selection by a divisor of a cyclotomic value works above the prescribed cutoff and imposes both congruences.
For the diagonal golden-ratio completion the conjugations at \(x^2,-x,-x^2\) in the three order classes give nonzero equations of degree at most eight by the genuine positive pole.
Thus \(\sqrt{m_0/2}\le\varphi(m_0)\le8\) for any such order \(m_0\), so \(m_0\le128\) and \(x^h=1\) would give \(-2x=0\).

The multinacci root calculation excludes other exterior or circle roots by strict concavity of \(\log((2-r)r^{\ell+1})\) between its two zeros and the equality cases at the ends.
The parent \(X^{h\ell}f+f^*=\Phi_\ell Q_{h,\ell}\) has at most one exterior root by the strict circle comparison followed by continuity.
Its signs at the multinacci root and at two force one simple exterior root between them.
Kronecker's criterion and absence of torsion give irreducibility of the reciprocal quotient.
The exterior roots tend to two, and the additional factor in \(B\) has degree \(8K\ell\), measure zero in logarithmic units and root orders divisible by both three and five.
Thus both inputs are monic of degree \(9K\ell+2\), avoid both dyadic grids and have measures tending to \(\log 2\).

The disjoint coefficient strings give \(6h+4\), and adjacent translated copies have inner product four.
The full coefficient list \((1,-1,0,1,-1,1,0,-1,1)\) of \(\Phi_{15}\) has squared norm seven and adjacent product sum \(-4\), giving \(7(6K+4)-32=42K-4\) against \(54K+4\).
This proves (5).
The six-term identity bounds the numerator on the circle by eight, and the odd power permutes either grid.
The denominator product is two on the negative grid and \(N\) after deleting one on the positive grid, where \(|A(1)|=2\).
Thus \(R_A\le8^N\).
The gcd divides \(384\), so the reduced numerator \(u\) eventually exceeds \(64\) independently of \(N\).
Equality of the infinite thresholds would force \(u^{N/2}\mid R_A\) since \(N\) is even, contradicting this bound.
The infinite thresholds are therefore unequal on the stated tail, with no quantitative separation asserted there.

### Source scope

I matched the mathematical uses to the local source units, edition notes and the fixed input reviews listed below.
I accept the standard local degree, norm, singular value and Kronecker inputs at the stated scopes.
The one-place test is the singleton specialization recorded for Paper I, Theorem 2.2, with a fixed positive saving and the local degree weight.
The copying and projection arguments were checked directly in their local forms, including the extension to nonzero weights.
The Ope26j source unit covers the earlier planar statement.
R3163 and R3164 record the page comparison for Lemma 7.1.
I used these existing source inspections without reopening original PDFs, auditing external proofs or checking companion formalizations.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C931 v6 statement](../../claims/Yin_C_G0931_v6.md#statement) | I checked (1)–(5), the quantifiers on powers and discounts and both height regimes. |
| [Finding](#finding) | [C931 v6 setting](../../claims/Yin_C_G0931_v6.md#origin) | I checked the change of representation and the separate roles of the cited methods. |
| [Finding](#finding) | [C931 v6 coordinates](../../claims/Yin_C_G0931_v6.md#coordinates) | I checked the signed wrap, Fourier signs, determinant, price and entry norms. |
| [Finding](#finding) | [C931 v6 square](../../claims/Yin_C_G0931_v6.md#square) | I checked both register changes, the sweep, all chambers and the weighted projection proof of (9). |
| [Finding](#finding) | [C931 v6 height](../../claims/Yin_C_G0931_v6.md#balance) | I checked simultaneous selection, both Fourier costs and the weighted sum in (10)–(12). |
| [Finding](#finding) | [C931 v6 error](../../claims/Yin_C_G0931_v6.md#error) | I checked conditional averaging, the joint choice, expansion and the fixed boundary in the height implication. |
| [Finding](#finding) | [C931 v6 small heights](../../claims/Yin_C_G0931_v6.md#attain) | I checked the collapsed matrix, the exterior norm and the rational rank budget after movement. |
| [Finding](#finding) | [C931 v6 fixed heights](../../claims/Yin_C_G0931_v6.md#fixed) | I checked truncation, the five maps, bounded projection and rational approximation at the allowed places. |
| [Finding](#finding) | [C931 v6 controls](../../claims/Yin_C_G0931_v6.md#controls) | I checked both suprema, the common grids, the resultant bound and the uniform cutoff for inequality. |
| [Finding](#finding) | [C931 v2 price](../../claims/Yin_C_G0931_v2.md#axioms) | I checked the full single-price hypotheses, the one-place implication, wire movement and (3). |
| [Finding](#finding) | [C931 v2 exact crossing](../../claims/Yin_C_G0931_v2.md#grid) | I checked the exact cost of the weighted opposite wires. |
| [Finding](#finding) | [C931 v2 composition](../../claims/Yin_C_G0931_v2.md#inverse) | I checked the register changes giving (6) on the exact character table. |
| [Finding](#finding) | [C931 v2 rectangle](../../claims/Yin_C_G0931_v2.md#forces) | I checked the lift, disk constraints and copying limit for the exact price in (9). |
| [Finding](#finding) | [C931 v2 truncation](../../claims/Yin_C_G0931_v2.md#sharp) | I checked the single exceptional column set when row weights are constant. |
| [Finding](#finding) | [C928 v29 matrices](../../claims/Yin_C_G0928_v29.md#statement) | I checked the two-site formula at rank N and distance one over the rationals. |
| [Finding](#finding) | [C928 v29 norms](../../claims/Yin_C_G0928_v29.md#norms) | I checked place weights, entry isometries, elementary divisors and the top exterior norm. |
| [Finding](#finding) | [C928 v29 rank budget](../../claims/Yin_C_G0928_v29.md#rates) | I checked the type counts, discarded norms and rational factor approximation. |
| [Finding](#finding) | [C928 v29 limiting rates](../../claims/Yin_C_G0928_v29.md#limit) | I checked the uniform type limit and the common positive discount for strict rates. |
| [Finding](#finding) | [C928 v29 geometry](../../claims/Yin_C_G0928_v29.md#axioms) | I matched the width normalization and placement assumptions to the plane. |
| [Finding](#finding) | [C928 v29 copying](../../claims/Yin_C_G0928_v29.md#copy) | I checked both degree extractions and the returned diagonal on exact support. |
| [Finding](#finding) | [C928 v29 projection](../../claims/Yin_C_G0928_v29.md#flux) | I checked the poles, decoding, integrated limit and the change from signs to arbitrary nonzero coefficients. |
| [Finding](#finding) | [C931 v5 method](../../claims/Yin_C_G0931_v5.md#square) | I compared the vertex assignment and complementary pairs solely for attribution. |
| [Finding](#finding) | [C931 v1 coordinates](../../claims/Yin_C_G0931_v1.md#coordinates) | I checked the earlier output change as context for keeping the two legs separate. |
| [Finding](#finding) | [C931 v1 placement](../../claims/Yin_C_G0931_v1.md#prices) | I checked the common-label representation through the center. |
| [Finding](#finding) | [C931 v1 controls](../../claims/Yin_C_G0931_v1.md#controls) | I checked the common prime and the arithmetic data in (5)–(6). |
| [Finding](#finding) | [C147 v64 orders](../../claims/Yin_C_G0147_v64.md#torsion) | I checked the six terms, the exponent rank and the determinant estimate. |
| [Finding](#finding) | [C147 v64 selection](../../claims/Yin_C_G0147_v64.md#salem) | I checked the prime choice, torsion exclusion, parent identity and moving-root argument for both block counts. |
| [Finding](#finding) | [C262 v2 relations](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | I checked the prime-power and squarefree arguments for rational blocks of up to six terms. |
| [Finding](#finding) | [C147 v26 seed](../../claims/Yin_C_G0147_v26.md#seed) | I checked the three conjugations and the order bound before any eventual simplicity threshold. |
| [Finding](#finding) | [C21 v1 roots](../../claims/Yin_C_G0021_v1.md#multinacci-local-roots-irreducibility-and-measure) | I checked the root locations and convergence to two directly. |
| [Finding](#finding) | [C933 v4 weights](../../claims/Yin_C_G0933_v4.md#weights) | I checked the relative degree and norm calculation used for the weights. |
| [Finding](#finding) | [C904 v313 conventions](../../claims/Yin_C_G0904_v313.md#places) | I compared the scalar normalization used in C931 v2. |
| [Finding](#finding) | [Paper I](../literature/Ope26af/readme.md#price) | I checked the recorded natural units, norms and singleton hypothesis on pages 13–15. |
| [Finding](#finding) | [Ope26o U001](../literature/Ope26o/Yin_U001.md#ope26o-u001) | I matched the character placement, exact swap and supporting vectors on pages 6–10 after conversion to natural units. |
| [Finding](#finding) | [Ope26i U001](../literature/Ope26i/Yin_U001.md#shapes) | I matched the exact copying specializations in Proposition 5.2. |
| [Finding](#finding) | [Ope26i copying note](../literature/Ope26i/readme.md#copying) | I checked the restriction to equal readings on the support. |
| [Finding](#finding) | [Ope26j U001](../literature/Ope26j/Yin_U001.md#ope26j-u001) | I checked the scope of the planar comparison and the distinction from a fixed price. |
| [Finding](#finding) | [Ope26j Lemma 7.1](../../literature/pdf/Ope26j.pdf#page=22) | I matched the attribution on pages 22–26 through C928 v29 and the two recorded page checks. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the ramification divisor in the absolute value and the local degree convention. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked Tag 09E8 for the full degree sum including ramification. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-u001) | I checked the measure-one criterion on page 322 for irreducible factors with nonzero constant. |
| [Finding](#finding) | [Smy08 measures](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked total logarithmic measure with multiplicity and leading coefficient. |
| [Finding](#finding) | [Axler 7.70](../../literature/pdf/Axl24--fourth.pdf#page=287) | I used the recorded check of the orthonormal lists on printed page 273 for rectangular matrices. |
| [Finding](#finding) | [Sutherland Lecture 6](../../literature/pdf/Sut21c.pdf#page=4) | I used the recorded ideal norm identities on pages 4–5 for the field normalization. |
| [Finding](#finding) | [R3163](Yin_R_G3163_v1.md#finding) | I checked the C928 v29 matrix and projection coverage and the cited primary passage comparisons. |
| [Finding](#finding) | [R3164](Yin_R_G3164_v1.md#finding) | I checked the C928 v29 strict-rate, width, decoding and source inspection scopes. |
| [Finding](#finding) | [R3165](Yin_R_G3165_v1.md#finding) | I checked the coverage of the exact phase calculation and the assumed planar and arithmetic laws. |
| [Finding](#finding) | [R3166](Yin_R_G3166_v1.md#finding) | I checked the exact supporting vectors and retained-column coverage for C931 v2. |
| [Finding](#finding) | [R1797](Yin_R_G1797_v1.md#finding) | I checked the matching C931 v1 control formulas and their hypotheses. |
| [Finding](#finding) | [R1317](Yin_R_G1317_v1.md#finding) | I checked the scope of the C147 v64 torsion and prime selection evidence. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | I checked the extent of the field and ideal norm evidence for C933 v4. |
| [Finding](#finding) | [R1278](Yin_R_G1278_v1.md#finding) | I checked the fixed-seed order calculation and Kronecker interface. |
| [Finding](#finding) | [R532](Yin_R_G0532_v1.md#current-complete-unit-root-block-finding) | I compared the rational minimal-relation calculation at its self-reviewed scope. |
| [Finding](#finding) | [R225](Yin_R_G0225_v1.md#c21-first-window-deficit-extraction-finding) | I treated the C21 extraction according to its declared self-review relationship. |
