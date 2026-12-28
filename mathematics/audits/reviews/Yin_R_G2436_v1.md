---
author: Yin
---

# Divisibility of separated sums of products of conjugate units

<a id="finding"></a>
## Independent review of the bounds and the local equivalence

At 2026-12-28T05:47 UTC I found the full argument of [C953 v1](../../claims/Yin_C_G0953_v1.md#origin) valid at its stated scope.
The reviewed working file before assessment had SHA-256 `26C07DB34C657F06E00D5FFECEB693EEA4337EF23BA65EC76DA667B59A589505`.
Sheng Yin is the human record author.
I was a separate review agent with no part in developing the proof.
I read the fixed text and the relevant mathematical passages of its inputs and communicated my first findings before consulting prior assessments, reviews or inspection histories.
I received no development discussion, draft or author defense.

### The block and the divisor bound

A collision of two conjugates under a positive power is equivalent to a torsion quotient, so the class products here are individual roots and the labels are the actual inverse pairs.
The fixed measure ceiling gives \(b\gg_M d/\log^{212}(3d)\), in particular \(b>3\) eventually.
The alternating factor on one block fixes every other label.
The oriented lifts already act by pure permutations.
In the inversion case a lift \(s\) of a three-cycle has \(s^6=1\) and its fourth power fixes all other pairs pointwise.
The three edge signs of \(s^4\) multiply to one since \((s^4)^3=1\), and a supported even inversion at the targets cancels both negative signs if present.
The three-cycles generate the required pure \(A_b\).
Every nonzero exponent vector on at most three positions misses a label in every block, so even a relation modulo torsion is impossible there.

At step \(j<L\), deleting \(3j\) positions leaves at least three positions and cannot make a surviving difference constant.
For a triple witnessing this, the map \(a\mapsto sa-a\) takes at least two values and at most \(J^3\).
The operator in (3) preserves the rational ideal \(q\mathcal O_K\) and leaves the previously accumulated coefficients as factors since the triples are disjoint.
The survivor factors are units times \(1-u\) with \(u\) nontorsion by the support check.
Each exponent in \(u\) has absolute value at most \(4A\), giving \(h(u)\le12A\mu/d\) by subadditivity and invariance under inversion.
Removing the largest class leaves a positive fraction at most \(1-1/J^3\) of the terms.
Since \(N(1-1/J^3)^L\le1\), a single term remains within \(L\) steps.
Every operator maps zero to zero, so this nonzero final value proves nonvanishing of the initial sum.

The order-one norm estimate applies in \(K\) with all extension multiplicities.
Indeed the auxiliary polynomial of index \(m\) contains \((X-1)^{m(m-1)/2}\) with integral cofactor, and has degree \(m(m^2-1)/6\) and unit-circle bound \(m^{m/2}\).
Dividing its normalized norm estimate by \(m(m-1)/2\) gives the two coefficients in (2).
Taking the infimum preserves monotonicity.
The unit multiplier contributes zero to the logarithmic norm, while divisibility contributes at least \(\log q\) after normalization.
Since \(L/\log N\le J^3+1/\log 2\), the stated limit holds even on bounded subsequences of \(N\), by fixing \(m\) before sending \(A\mu/d\) to zero.

### Pair products and the dyadic estimates

In the code argument the information coordinates and matched zero columns are disjoint.
Cycling a chosen coordinate into its zero column multiplies a term containing it by the prescribed ratio and fixes a term omitting it.
The reserve never occurs in the resulting factors, so reusing it preserves all earlier factors.
The last word is zero by injectivity of projection, and all differences are nonzero by the power hypothesis.
A parity adjustment on two unused labels transports the resulting product to every ordered matching in (4).
The ratios have height at most \(2n\mu/d\), giving the asserted norm bound without separation.

At a fixed place over two, \(k\) disjoint pairs below the threshold \(s_0/k\) would have total valuation below \(s_0\le\ell\).
If no class is larger than half the block, ordering by class and pairing positions separated by the half-length shift gives \(\lfloor b/2\rfloor\) crossing pairs, including for odd \(b\).
Otherwise every outsider can be matched into the largest class.
Thus at most \(k-1\) labels are outside it.
For units at distance of valuation \(w>0\), squaring gives valuation at least \(\min(2w,1+w)\), valid also at ramified places with \(v(2)=1\).
The selected power \(r\) therefore brings the valuation to at least one, and one more squaring to at least two.

For any good set missing at most \(H\) indices the probability that a uniformly ordered distinct pair misses the set at either endpoint is at most \(2H/b\).
At each place the good set may differ.
The local degree weights over two sum to one, so averaging the nonnegative finite contributions first gives at least \(2(1-2H/b)\log 2\) for the normalized logarithmic norm of the expressions \(1-(t_i/t_j)^{2r}\) on average.
The archimedean estimate for each is \(\log 2+4nr\mu/d\).
With \(H=k\), \(r<2k/s_0\) gives (5) for \(b>4k\), including \(s_0=k\).
Taking \(\ell=1\) and \(n=d\) contradicts \(k\mu\to0\) when \(k=o(b)\).

### Positive limiting measure

The shift of \(P_g\) by one is Eisenstein at two.
The factorization in the family proof gives a unique smallest-modulus root by equality in the reverse triangle inequalities and coprimality of \(g-1,g+1\).
Reciprocity and transitivity then exclude collisions under every positive power.
For the limit it suffices that the uniform oscillatory estimate in the measure proof gives \(O(g^{-3/2}\sum_{l\ge1}l^{-3/2})\) in formula (3) of that proof after removing damping.
Thus \(\mu\to\log 2\) and a single fixed ceiling applies on the tail.

Evaluating the linear forms gives \(N/2\) discrepancies for each pair of words, and the padding makes zero the most frequent difference.
Since \(b/4<N\le b/2\), there are enough zero columns and the required separation holds eventually.
In the subset expansion a consistent projection contributes \(2^{k-\rho_S}\) words.
At \(n=d\) the extra factor \(2^{|S|}\) gives divisibility by \(N\).
For any \(n\), even one congruence \(x_i^n\equiv1\bmod 2\mathcal O_K\) forces \(4\mid 1-x_i^{2n}\) and \(2n\mu/d\ge\log 2\).

All roots reduce to one at each place over two and \(y_i\) reduces to one there.
For a square with \(v(z^2-1)\le1\) and \(v(z-1)>0\), valuation at least one for \(z-1\) would give at least two for \(z^2-1\).
Otherwise \(v(z+1)=v(z-1)\), proving the successive halvings down to \(1/R\).
The termwise estimate follows from \(\rho_S\le\min(k,|S|)\).
For powers of two \(2\le R\le k\) the guaranteed exponent \(\lfloor k/R\rfloor\) lies between \(k/(2R)\) and \(k/R\), matching the order in (5) since \(n\mu/d=\mu/R\).
The largest such \(R\) guarantees divisibility by two with \(n\mu/d\to0\), even though no individual difference from one is divisible by two.

### Local tests and both directions on sequences

Any partial reassignment of the surviving ordered triples extends to a disjoint placement of all of them and then to an even permutation since \(b\ge3L+2\).
Consequently at a fixed place above \(p\) successive valuations strictly below \(\ell/L\) cannot be chosen through the last factor.
The first failure leaves at least \(b-3(L-1)\ge5\) indices.
Substituting any two of these in turn at a nonzero coordinate and fixing the other two away from both gives a ratio congruent to one at depth \(\ell/L\).
Inversion of a unit preserves that depth, giving the positive exponent \(a\le4A\) separately at each place.

For binary digits this exponent is \(n\) or \(2n\).
A unit with \(v(z-1)<w/2\), \(w=\min(1,\ell/L)\), has \(v(z^2-1)=2v(z-1)<w\).
This gives (6) in both cases.
Using \(H=3L\) in the pair average and \(2/w\le r<4/w\) proves (7) for \(b>12L\).
The forward implication follows with \(h_0=3(L-1)=o(b)\) and a positive uniform lower bound for \(w/2\) because \(\ell\ge\eta\log N\) and \(N\ge2\).

Conversely \(k=\lceil\sqrt{b(h_0+1)}\rceil\) tends to infinity with \(h_0=o(k)\) and \(k=o(b)\).
For \(m=128k\) independent uniform columns each nonzero row gives fair independent bits, so the stated union bound is \([2(2^{1/4}3/4)^{128}]^k<1\).
The resulting map is injective, and using two coordinates per bit gives more than \(m/2\) differences from zero between distinct exponent vectors.
For every nonzero constant the unused \(b-2m\) positions alone suffice for separation eventually.
The chosen pairs are fixed across all places.
Disjointness makes at most \(h_0\) pairs exceptional at each place, even when the exceptions move.
For \(0<\tau\le1\), the contribution \(k-\rho_S\) covers at least \(\tau(k-|S|)\) when \(|S|\le k\), and the good coordinates alone suffice when \(|S|\ge k\).
This proves the termwise lower bound \(\tau(k-h_0)\), including the empty subset.
Integrality away from two and the common lower bound at every place over two give the claimed rational divisibility after rounding down.
The quotient \(\ell/\log N\to\tau/\log 2\) supplies a fixed positive exponent on the tail.
The equivalence preserves the prescribed block and \(n\) at each step and allows a different size and support for the constructed sum.

### Source checks and limits

I found the cited mathematical support sufficient for these uses.
I checked the height convention against the [Smy08 inspection](../literature/Smy08/Yin_U001.md#smy08-u001) and the strict threshold in the [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001).
If the full gap fails, bounded-degree finiteness gives infinitely many strict drops.
A minimizer below \(\log 2\) must then be an irreducible unit polynomial up to sign, and Smyth's theorem applies eventually below \(\log\theta_0\).
A drop in power degree would give a norm to the smaller field whose positive measure is at most that of the original root, since the extending embeddings have equal modulus on the root.
This contradicts strict minimality even at equality.

For the alternating and sign inputs I used [the block review](Yin_R_G0562_v270.md#finding) and [the lift review](Yin_R_G0562_v274.md#finding).
I checked the matching scopes of the [block size](Yin_R_G0562_v264.md#finding), [primitive alternatives](Yin_R_G0562_v268.md#finding) and [classical exclusion](Yin_R_G0562_v269.md#finding) behind the former.
The exponent \(212\) is \(2\kappa(2)\) in the [recorded two-height theorem](../literature/AD99/Yin_U001.md#ad99-u001).
The [height calculation](Yin_R_G2190_v1.md#finding), [order-one estimate](Yin_R_G0562_v870.md#finding) and [family review](Yin_R_G1436_v1.md#finding) cover the stated specializations.
For the opening comparison, products on \(\lfloor\sqrt b\rfloor\) representatives of the control family have height at most \(\sqrt b\,\mu/d\) and violate the bounded-measure patterns in both cases of the [monomial theorem](Yin_R_G0562_v276.md#finding).
The [prior code review](Yin_R_G1890_v1.md#finding) covers the strict records and the earlier code sums, whose independent square roots occur on a fixed-polynomial tail.
That radical construction is comparative only.

I used the recorded source inspections and reviewed antecedents at these scopes without a fresh audit of the original publications, the underlying classification results or the earlier radical construction.
I did not inspect the working draft or independently reconstruct its development history.
This review establishes the intermediate result only.
The proposed use of (2) still needs a supply of divisors of size at least \(N^\eta\) under its separation and small-height assumptions on shrinking records.
Neither alternative of the unrestricted problem follows.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and comparisons](../../claims/Yin_C_G0953_v1.md#origin) | Divisibility in the splitting field, shrinking records, the positive-limit example and the scope of the binary equivalence. |
| [Finding](#finding) | [Inputs](../../claims/Yin_C_G0953_v1.md#inputs) | Reciprocal units, degree stability, bounded total logarithmic measure, block size, pure alternating action and sparse independence. |
| [Finding](#finding) | [Separated sums](../../claims/Yin_C_G0953_v1.md#bound) | All signs, integer divisors, hypotheses (1), operators (3), nonvanishing, estimate (2) and the fixed-\(J\) limit. |
| [Finding](#finding) | [Code products](../../claims/Yin_C_G0953_v1.md#binary) | Information sets, zero columns, all matchings in (4), norm bounds, dyadic classes, (5) and the growing-dimension consequence. |
| [Finding](#finding) | [Control family](../../claims/Yin_C_G0953_v1.md#control) | Padding, projection counts, both divisibilities, one-power obstruction, dyadic valuations and comparison of orders. |
| [Finding](#finding) | [Local congruences](../../claims/Yin_C_G0953_v1.md#local) | Every prime and place, variable exponent and set, binary reduction (6), averaged norms and constants in (7). |
| [Finding](#finding) | [Equivalence](../../claims/Yin_C_G0953_v1.md#equivalence) | Both tail implications, prescribed block and exponent, random columns, disjoint pairs, variable exceptions and the limiting exponent. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0953_v1.md#limits) | Missing supply on shrinking records and the distinction between individual and collective divisibility. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the named continuation only. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted class of integer polynomials and the total-measure gap, for scope only. |
| [Finding](#finding) | [Monomial comparison](../../claims/Yin_C_G0345_v276.md#statement) | Large measure for support patterns excluded by both alternatives. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, absolute height, field extensions and local weights. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Degree minima, irreducibility, reciprocity, norm descent and all powers. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on page 169 for the reciprocal reduction. |
| [Finding](#finding) | [Labels](../../claims/Yin_C_G0345_v264.md#labels) | Singleton quotient classes and actual inverse pairs. |
| [Finding](#finding) | [Block theorem](../../claims/Yin_C_G0345_v270.md#statement) | Uniform ceiling, common size and separate natural alternating factors. |
| [Finding](#finding) | [Partition](../../claims/Yin_C_G0345_v270.md#partition) | Size estimate, minimal blocks and independent supports. |
| [Finding](#finding) | [Relations](../../claims/Yin_C_G0345_v270.md#rank) | Independence modulo torsion on proper subsets of one block. |
| [Finding](#finding) | [Sign alternatives](../../claims/Yin_C_G0345_v274.md#statement) | Supported even inversions or coherent representatives. |
| [Finding](#finding) | [Cycles](../../claims/Yin_C_G0345_v274.md#cycles) | Pure three-cycles fixing all other roots in the oriented case. |
| [Finding](#finding) | [Product heights](../../claims/Yin_C_G0345_v967.md#normalization) | Subadditivity, inversion and scaling for powers of units. |
| [Finding](#finding) | [Norm theorem](../../claims/Yin_C_G0345_v730.md#statement) | Order one, all indices at least two and field normalization. |
| [Finding](#finding) | [Auxiliary polynomial](../../claims/Yin_C_G0345_v730.md#auxiliary) | Nonvanishing, degree, archimedean estimate and multiplicity of the first factor. |
| [Finding](#finding) | [Earlier code variables](../../claims/Yin_C_G0933_v35.md#statement) | Definition of the square roots and fixed-polynomial quantifier for comparison. |
| [Finding](#finding) | [Radical field](../../claims/Yin_C_G0933_v35.md#proof) | Scope of independent sign changes for the earlier variables. |
| [Finding](#finding) | [Earlier sum](../../claims/Yin_C_G0933_v35.md#norm) | Actual sum over an affine binary code for comparison. |
| [Finding](#finding) | [Reciprocal family](../../claims/Yin_C_G0147_v179.md#concentration) | Polynomial, degree, power preservation and limiting multiplicative measure. |
| [Finding](#finding) | [Extremal root](../../claims/Yin_C_G0147_v179.md#family) | Shifted Eisenstein argument and uniqueness giving degree stability. |
| [Finding](#finding) | [Measure limit](../../claims/Yin_C_G0147_v179.md#measure) | Damped expansion and uniform bound sufficient for convergence of the logarithmic measure to \(\log 2\). |
