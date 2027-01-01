---
author: Yin
---

# Independent review of the square roots from all ordered pairs in C1035 v3

## Finding

I found no mathematical gap in the full statement and proof of C1035 v3 under the stated external verification assumptions.
The lower bound for sparse products and the common field in (2) hold with one absolute constant along every specified sequence, including the choice $N=2d^2$.
The assertion about all the signs in (3) uses a separate threshold depending on $P$ and takes the limit along shrinking records.
This review makes no Claim or Task decision.

I completed this review at 2027-01-01T17:46 UTC for Sheng Yin, the human author of this record.
I was the delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I checked all 340 lines and 22,075 bytes of the working file `mathematics/claims/Yin_C_G1035_v3.md` at SHA-256 `989E1241A8829CE409B066257C4884C62C263DBC3EEE13C14E12067B0442E3F5`.
I received the fixed input, the review questions, the objective and the main agent's startup information.
I formed my first findings from the candidate and the mathematical bodies of its cited Claim inputs with assessment histories withheld.
I then checked the relevant fixed decisions, source evidence and earlier findings for those inputs.
I used no development dialogue or author defense.

### Records, inverse pairs and embeddings

The total measure includes the logarithm of the absolute leading coefficient and counts every root with its multiplicity.
At measure at most $\log 2$ the coefficient bounds $2\binom ji$ in each degree $j$ force finiteness at bounded degree, so $d$ tends to infinity.
Strict decrease excludes zero roots and proper factorizations by additivity and nonnegativity on integer factors.
The nonzero constant coefficient has absolute value at most $e^\mu<2$, and the roots are units.
Smyth's theorem applies once $e^\mu$ is below the real root greater than one of $X^3-X-1$, since the monic irreducible polynomial has no root zero or one.
Inversion has no fixed point.

For $K=\mathbb Q(a)$ and $B=\mathbb Q(a^n)$, all extensions of a given embedding of $B$ give $a$ the same modulus.
The sum of the positive parts of their log moduli equals the positive part of the logarithm of the modulus of the image of $\gamma=\mathrm N_{K/B}a$.
Hence $\mu=[B:\mathbb Q(\gamma)]m(\gamma)$, so a degree drop would give a lower-degree unit of positive measure at most $\mu$.
This proves preservation of degree for every $n\ge1$ and rules out any torsion quotient of distinct roots.
A torsion product $az$ then forces $z=a^{-1}$ by comparing $z$ with $a^{-1}$.

Thus C345 v270 applies at bound one, compressed degree $d$ and two roots per label.
Its independent alternating factors act on the actual inverse pairs, and $b=d/(2u)\to\infty$ by its bound on $u$.
Any bounded selection of one representative per chosen label eventually misses a label in every block, so the rank conclusion excludes every nonzero relation modulo torsion on the selection.
For a lift $k$ of a single three-cycle, $k^3$ lies in a kernel of exponent at most two.
The fourth power induces the original cycle and kills every interchange on an unpermuted pair.
This existence argument in C345 v274 works for either sign kernel.
No uniqueness of the lift or consistent choice of orientations is required.
Disjoint triples give commuting supported lifts since the roots generate $L$.

The joint projective height of $m$ representatives is at most $m\mu/d$.
Independence gives strictness even for disconnected proper subgroups in Bil97, Theorem 1.1.
Passing from the field of the representatives to any larger field repeats every embedding equally often.
Each prescribed open set used in the proof admits a bounded continuous nonnegative test with positive Haar integral inside it.
A failure of the lower fraction bound along varying choices would persist on a subsequence of fixed dimension and contradict convergence for those very tuples.
For $h(1-a)$ the truncation at $\log 3$ in v1 is exact eventually since every conjugate has modulus at most $e^\mu<2$.
Integrality removes the finite part and the arc near $-1$ gives $\kappa>0$.
This verifies $Y/N\to\kappa$ independently of the anchor.
In particular $|h(w_e)-h(1-a)|\le\mu/d$ gives $h(w_e^N)=Y+O(N\mu/d)$, so $w_e$ and $D_e$ are nonzero eventually and $h(D_e)=Y+O(N\mu/d+1)$.

### The two uses of the asymmetric estimate

Evenness removes the minus sign in $1-a_A^{-1}=-(1-a_A)/a_A$.
At one source, equality of two multipliers with the same first root contradicts power preservation for distinct targets.
Across the two orientations it forces a torsion relation with three signed occurrences of roots.
Even with repeated labels an odd number of occurrences leaves a nonzero coefficient on some pair, which the rank conclusion excludes.
The same reasoning excludes a torsion quotient of the corresponding $w_e$.
For distinct sources take $|1-\tau a|<1/4$ and $|1-\tau a'|>1$ on a common positive fraction of embeddings.
Reciprocity bounds the ratio of target moduli by $e^{2\mu}$, giving a quotient of modulus less than one there.

For (5), specializing all variables except one occupied source to zero gives unequal products since the surviving linear factors have distinct roots and at least one occurs.
With at most $M$ edges there are boundedly many monomials, and each nonzero coefficient $C$ has height $O_M(1+N\mu/d)=o(N)$ by the sum and product inequalities.
This argument permits the coefficients to depend on the very representatives used for the variables.
After fixing the support on a subsequence, a closed box with nonempty interior in the negative orthant avoiding all tie hyperplanes gives a gap $\Delta>0$ between the largest scalar product and all others whenever there is more than one term.
Each individual negative logarithm in the box is attained on the unit circle.
The mean of $|\log|\tau C||$ is at most $h(C)+h(C^{-1})$.
Thus removing the embeddings with $|\log|\tau C||>\epsilon N$ for any such coefficient costs a fraction $o(1)$.
At a remaining embedding in the box every smaller term is at most $e^{-N(\Delta-2\epsilon)}$ times the largest in modulus.
Choosing $2\epsilon<\Delta$ excludes cancellation, and a single nonzero term already suffices.
Finitely many supports exhaust possible failures, proving $W\ne1$ uniformly for fixed $M$.

A different box near one controls both roots over each source at once.
There $|\tau w_e|<1/2$, and each factor $1+(\tau w_e)^N/4$ and its inverse differ from one by $O(2^{-N})$.
The positive fraction in this box gives a lower bound $\eta_M N$ for the mean of $\log^-|1-\tau W|$ with $\eta_M>0$.
The finite part left in v1 (12) is nonnegative, also for denominators.
For $F$ generated by the endpoints we have $h(W)\le C_M N$, $[F:\mathbb Q]\le d^{2M}$ and $\delta_F\le2M B_d$ with $B_d=\log d+2\mu$.
Indeed the power basis for relative degree $r$ in C944 v5 has projective height $(r-1)h(a)$, so each original root costs at most $B_d$ over any base.
In (13), fix $R\ge4$ large enough to make the height term including its absolute constant at most $\eta_M N/2$.
With $A=32^{18}$ fixed, $R^A((1+2M\log d)^A+2M B_d)=o(N)$.
The remaining term forces $\rho_F(W)\gg_M N$, counting both positive and negative orders.

For each edge separately use $x=-w_e^N/4$ in $\mathbb Q(a,z)$.
Here $x\ne0,1$, both $h(x)$ and $h(x-1)$ are $Y+o(N)$, and $\rho(x)\le h(1-a)+\log 2$ since $z$ is a unit.
The degree and discriminant bounds are $d^2$ and $2B_d$ even for coincident endpoints.
For every fixed $R$ the upper limit of the maximal excess divided by $Y$ is at most an absolute constant divided by $R$.
Letting $R$ grow afterwards proves the uniform simple prime estimate before extension.

For either application the sum of $e\ell_L$ over primes above a base prime equals its original weight.
Discarding all relative indices $e>1$ costs at most $2\delta_L$ since $e\le2(e-1)$ and the absolute different exponent dominates $e-1$.
This is $o(N)$ since $\delta_L\le dB_d$, and removing primes over two costs at most $\log 2$.
The first application therefore gives (4) on odd primes of $L$.
In the second, the simple primes weigh $Y+o(N)$ and the total finite order with multiplicities is at most $h(D_e)=Y+o(N)$ by integrality.
This proves both estimates in (6) uniformly over all ordered pairs.

### Prime overlaps and the two changes of labels

At a common odd divisor from one source, $T_A$ is a local unit and $m_e/m_f-1$ is a nonzero algebraic integer divisible there.
Since $h(m_e)\le2N\mu/d$, removing all such overlaps for one edge costs at most $(2d-1)(4N\mu/d+\log 2)=o(N)$.
The deletion uses all other edges from that source and is equivariant.

For nonloops with distinct sources and distinct targets, if both targets are sources then the edges reverse one another on the pairs.
Otherwise a target absent from both sources is also absent from the other target.
Keep the other endpoints fixed and send this target to any of at least $b-4$ unused pairs in its block, choosing a further spare pair for each cycle.
The fixed edge stays fixed as an ordered pair of roots.
The images of the varying edge retain their source and have distinct target pairs, so their reduced prime sets are disjoint.
Galois invariance makes their intersections with the fixed reduced set equal in weight.
Their sum is at most $Y+o(N)$, which gives the claimed $o(N)$ overlap on restoring the deleted primes.

The rectangle has at most $2\cdot2\cdot2\cdot4=32$ edges.
A bounded union discards the higher orders and the forbidden coincidences at cost $o(N)$.
At a remaining odd prime each source occurs at most once.
A reversed pair leaves no third source able to point to both targets, and a single common target has only two possible sources on the other side.
In the first case reversing direction negates the sign.
In the second case the two source indices differ and the directions agree, so the signs again sum to zero.
Thus the signed order is nonzero exactly for odd parity there.
For loops on at most two pairs the same test works with one sign per source and opposite signs across the two sources.
Applying (4) with $M=32$ covers all these cases with an absolute lower bound after the exceptional loss.

The four omitted pairs supply disjoint triples even when both endpoints lie in one block.
In the binary sum $(1+g)(1+h)S$ every edge fixed by either lift cancels by commutativity.
The edges between the two selected pairs give four copies on four distinct unordered pairs of labels, with each copy injective on the original ordered roots.
These copies are disjoint as sets of ordered root pairs even when they share a label.
This prevents cancellation even when both directions occur.
For loops alone $1+g$ leaves two disjoint copies at one selected source and its image.
Parity of the valuation is additive modulo two, and Galois transport preserves prime weights.
Subadditivity therefore loses at most a factor four, yielding an absolute $c_1>0$.
Every nonempty product after the deletions has odd order somewhere and hence is nonsquare.
There are $d-8u$ remaining roots, so sign induction gives the lower bound in (1), and the number of generators gives its upper bound.

### A single field for all elements below the threshold

For arbitrary $S$ each double difference uses only edges meeting both disjoint triples, hence at most six inverse pairs.
Once $b\ge10$ the omission condition holds for every such difference.
Its weight is at most $4\omega(S)$, so $\omega(S)<c_1N/4$ puts $S$ in every kernel defining $V$.
For any fixed deletion put $q=d-8u$.
Among the $q$ remaining roots each has two loop targets, giving a coordinate subspace of dimension $q^2-2q$ on nonloops.
Every nonzero member has a nonzero double difference by the preceding four-copy argument.
The trivial intersection bounds $\dim V$ by $d^2-q^2+2q$.
The map $S\mapsto[D_S]$ is linear modulo squares, so a basis of $V$ suffices for $E_0$ even if its image has smaller dimension.
This field depends on the record and power alone.

The radicals from a maximal independent selection of square classes generate $E$ because each remaining radical is an $L$-multiple of a product of the selected radicals.
The products on this selection are a basis with distinct sign characters by v1.
For $M_\xi=L(\xi)$ every automorphism over $M_\xi$ fixes each product occurring with nonzero coefficient in $\xi$, by coefficient comparison.
The field $E$ splits the corresponding quadratics over $M_\xi$ in characteristic zero and is generated by their roots there.
The fixed field theorem puts each occurring product in $M_\xi$, including when several signs can change together in the stabilizer.

At an odd prime with odd order $k$ in such a $D_S$, twice the order of its square root upstairs is $ek$ for each relative index $e$.
Thus every $e$ is even, and the absolute different exponent is at least $e/2$.
The prime sum gives $\omega(S)/2\le\delta_{M_\xi}$ separately for each occurring product.
Adjoining the original roots over $\mathbb Q(\xi)$ adds at most $dB_d$ independently of $\xi$ and its degree.
With $c=c_1/16$, the resulting bound $\omega(S)<c_1N/8+2dB_d<c_1N/4$ holds simultaneously for all the elements in (2) on one tail.
All their occurring products therefore belong to $E_0$.
Using the independent basis after any fixed deletions forces each occurring set to be empty by the stronger $c_1N$ bound, proving membership in $L$ there.
The zero element also satisfies both inclusions.
The full edge set is invariant and complete rows or columns are fixed by at least one of any two disjoint lifts, so these examples remain in $V$.

### The nonuniform threshold and the error in (3)

Fix a sufficiently late $P$ before varying $N$.
Both bases have positive height, and the two scaled powers are units outside the fixed places over infinity and the supports of $2,w_e,w_f$.
Their heights grow linearly since scaling changes each height by at most $\log 4$.
This avoids the exceptional finite set in CZ05, Proposition 2, including any issue at $(1,1)$, for each fixed $\epsilon>0$.
For an exceptional curve the exact equation is
$$
(w_e^r/w_f^s)^N=(-4)^{r-s}.
$$
If $r\ne s$, two solutions would make the base torsion while the right side has modulus different from one.
This also covers a zero exponent.
If $r=s$, coprimality gives $r=s=\pm1$ and the nontorsion quotient excludes every solution.
Only finitely many exponent pairs occur for fixed $\epsilon$.

With the sign convention of CZ05 the negative of its sum of nonpositive logarithms has nonnegative summands.
At a common odd divisor the differences are $-D_e/4$ and $-D_f/4$, so the summand is the smaller order times $\ell_L$, at least one copy of that weight.
The bound $\epsilon\max(h(U),h(V'))$ gives $o_P(N)$ on letting $\epsilon$ decrease.
Finiteness at fixed $P$ allows one cutoff for all pairs with weight at most $N/d^3$ each, hence a loss at most $N/d$ per edge.

Taking the cutoff at least $2d^2$ ensures that every sequence of admissible choices along shrinking records satisfies the growth condition of (6).
A failure of positivity of the remaining simple weight for some admissible power on infinitely many records would give a contradicting sequence of just those powers and edges.
Thus independence holds for every even power beyond the chosen cutoff on the tail.
For each sign moving $\xi$ at least one occurring product uses its index.
The retained simple prime sets are disjoint, giving the lower bound by half their summed weight.
Adjoining only the active radicals suffices for the upper bound.
The order on $1,\sqrt{D_e}$ has relative discriminant $4D_e$, so the contribution is at most $(\log 4+h(D_e))/2$ including the dyadic cost.

Let $r_N$ be the maximum absolute deviation from $Y$ among the retained weights and $\log 4+h(D_e)$ over all edges.
Then $r_N=o(N)$ by the uniform estimates and the loss $N/d$.
Monotonicity and the bound on adjoining the original roots give
$$
\left|\delta_{\mathbb Q(\xi)}-\frac{sY}{2}\right|
\le \frac{s r_N}{2}+dB_d .
$$
Division by $sY$ proves (3) uniformly for $1\le s\le d^2$ since $Y\sim\kappa N$.
The fixed-$P$ limit supplies the overlap cutoff only.
The estimate $h(w_e)=h(1-a)+O(\mu/d)$ uses the shrinking records to make that error negligible in (3).
The proof supplies no rate for the cutoff and leaves (3) at $2d^2$ undecided.

### Source evidence and limits

I found the source identifications and hypothesis matches sufficient at the stated depth.
The first 25,488 bytes of C1035 v1 match SHA-256 `6CB6B580317527C4AF17851F4758D220F8CDE0E7B43C9EDB0326BF7895F8C72B` in R3382 and R3386.
I checked the cited mathematical interfaces of the fixed Claims and used the existing reviews for their established inputs.
I used Bil97, published pp. 465–467, and CZ05, arXiv v2, printed p. 7, at the statement and applicability scope of their local inspections.
I did not re-audit the original classical proofs or the classification results underlying the alternating action.

ND26, Hexagon 2612.05226v1, Theorem 2.1, counts each zero prime once in the subtraction and counts poles as well as zeros of the input in $\rho$.
The factor $R^A$ multiplies the full field error.
The recorded covering calculation suffices independently of the sharper attribution on p. 7.
The digests of ND26 U001, Ser26 U001 and R2334 agree with those in R2337.
For bounded $R$ or height below $T=R^A((1+\log[F:\mathbb Q])^A+\delta_F)$ the elementary bound $h(x)+\log 2$ suffices.
Otherwise for large absolute $R$, $H=Rh(x)$ meets the range and dominates the auxiliary height, with $H/R^{64}\le h(x)$.
The atlas has width $27\le32$, size bound $R^{32}$, depth two and two rounds at unit modulus.
The point and valuation sets for one prime precede both tests, so the first decay and elimination apply on the very set where the second family clears the constant one.

I retain the verification conditions for the two intermediate Witt declarations at Ser26 commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`.
They rely on the reported build and external checks, the export's fidelity and correspondence to that release and the trusted foundations of the checkers.
The declarations lie outside the direct challenge targets and the J218 traversal checks references without type checking.
I performed no new build, export traversal, kernel replay or independent proof of Witt vanishing.
The consequences for these radicals give no unrestricted lower bound on positive total measure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1035 v3 overview](../../claims/Yin_C_G1035_v3.md#origin) | I checked the reduction to four pairs and the role of integer cancellation. |
| [Finding](#finding) | [C1035 v3 statement](../../claims/Yin_C_G1035_v3.md#statement) | I checked the record and power quantifiers, the extent of the deletions and all conclusions (1)–(3). |
| [Finding](#finding) | [Bounded selections](../../claims/Yin_C_G1035_v3.md#labels) | I checked the pair action, strictness, the multiplier identities and every quotient case. |
| [Finding](#finding) | [Signed products](../../claims/Yin_C_G1035_v3.md#integer) | I checked nonvanishing after specialization, uniform positive fractions and the finite support bound (4). |
| [Finding](#finding) | [Prime intersections](../../claims/Yin_C_G1035_v3.md#overlap) | I checked (6), the whole source deletion and transport of a free target. |
| [Finding](#finding) | [Two differences](../../claims/Yin_C_G1035_v3.md#rectangle) | I checked the signs, loops, exceptional loss, four disjoint copies and the degree bounds. |
| [Finding](#finding) | [Common field](../../claims/Yin_C_G1035_v3.md#space) | I checked (8), the dimension bound, the stabilizer argument and simultaneous descent including the deleted subfields. |
| [Finding](#finding) | [Eventual independence](../../claims/Yin_C_G1035_v3.md#late) | I checked the exceptional curves, the order of quantifiers and the uniform error in (3). |
| [Finding](#finding) | [Evidence and limits](../../claims/Yin_C_G1035_v3.md#sources) | I checked external reliance and the limits at the prescribed power. |
| [Finding](#finding) | [C1035 v1 conventions](../../claims/Yin_C_G1035_v1.md#statement) | I checked total measure, absolute height, prime weights, strict records and the admissible powers. |
| [Finding](#finding) | [C1035 v1 common factor](../../claims/Yin_C_G1035_v1.md#scale) | I checked the limit for $Y/N$ in (2) and the radicand estimate in (7) for any anchor and target, including identical endpoints. |
| [Finding](#finding) | [C1035 v1 fields](../../claims/Yin_C_G1035_v1.md#fields) | I checked (8)–(11) for arbitrary base fields and every successive root adjunction. |
| [Finding](#finding) | [C1035 v1 excess](../../claims/Yin_C_G1035_v1.md#excess) | I checked (12)–(13) for signed products and (12)–(14) for individual scaled powers. |
| [Finding](#finding) | [C1035 v1 transfer](../../claims/Yin_C_G1035_v1.md#separation) | I checked the ramification loss in passing to the splitting field for both kinds of support. |
| [Finding](#finding) | [C1035 v1 signs](../../claims/Yin_C_G1035_v1.md#signs) | I checked the basis induction and (16) for any independent selection of square classes. |
| [Finding](#finding) | [C1035 v1 discriminants](../../claims/Yin_C_G1035_v1.md#descent) | I checked the odd order argument, the quadratic order determinant and (17)–(19) at the active indices. |
| [Finding](#finding) | [C1035 v1 reliance](../../claims/Yin_C_G1035_v1.md#sources) | I checked the inherited verification limits for the asymmetric estimate. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), the strict minima over all integer competitors, reciprocity and the norm descent. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | I checked the singleton compression and identification of the two roots at each label. |
| [Finding](#finding) | [C345 v270 theorem](../../claims/Yin_C_G0345_v270.md#statement) | I checked the degree, measure and omission hypotheses for every bounded selection. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | I checked the independent alternating factors on the canonical blocks. |
| [Finding](#finding) | [C345 v270 relations](../../claims/Yin_C_G0345_v270.md#rank) | I checked the whole-block restriction for relations modulo torsion. |
| [Finding](#finding) | [C345 v274 lifts](../../claims/Yin_C_G0345_v274.md#cycles) | I checked precisely the fourth-power construction and its support in both kernel cases. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | I checked Theorem 1.1 for fixed joint dimension, projective height and bounded continuous tests. |
| [Finding](#finding) | [CZ05 U001](../literature/CZ05/Yin_U001.md#s-unit-gcd) | I checked Proposition 2 for the scaled units, its finite exceptions, primitive curves and normalized sum over all places. |
| [Finding](#finding) | [ND26 U001](../literature/ND26/Yin_U001.md#nd26-u001) | I checked Theorem 2.1 for nonzero inputs different from one over arbitrary number fields. |
| [Finding](#finding) | [ND26 Witt steps](../literature/ND26/Yin_U001.md#witt) | I checked the common point, successive valuation sets and the second test at the recorded specialization. |
| [Finding](#finding) | [Ser26 U001 evidence](../literature/Ser26/Yin_U001.md#verification) | I checked the stated external verification scope and the limits for the two intermediate declarations. |
| [Finding](#finding) | [C345 v264 block bound](../../claims/Yin_C_G0345_v264.md#block) | I checked how the two-root degree bound gives the polylogarithmic bound for the number of blocks. |
| [Finding](#finding) | [C345 v268 alternatives](../../claims/Yin_C_G0345_v268.md#statement) | I checked the primitive alternatives for the same compressed degree and minimal blocks. |
| [Finding](#finding) | [C345 v269 exclusion](../../claims/Yin_C_G0345_v269.md#statement) | I checked that the exclusion covers the classical alternative at this degree and measure. |
| [Finding](#finding) | [C904 v313 places](../../claims/Yin_C_G0904_v313.md#places) | I checked the product formula and multiplicities of extensions. |
| [Finding](#finding) | [C944 v5 basis bound](../../claims/Yin_C_G0944_v5.md#discriminants) | I checked (5) with the power basis and the finite projective contribution. |
| [Finding](#finding) | [C1034 v1 power basis](../../claims/Yin_C_G1034_v1.md#field) | I checked the local maximum for adjoining one root over an arbitrary field. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability measure and the natural logarithm. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the derivation with the leading coefficient after removing zeros at the origin. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula with zeros on the circle. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the degree factor between total measure and absolute height. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold used for reciprocity. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked integer orders, residue degrees and the absolute prime norm. |
| [Finding](#finding) | [Con26g U001](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked the trace dual, norm of the different and absolute exponent bound. |
| [Finding](#finding) | [ND26 U002](../literature/ND26/Yin_U002.md#nd26-u002-different) | I checked the primewise lower bound also at wild primes. |
| [Finding](#finding) | [ND26 U003](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | I checked the relative degree factor in the discriminant tower identity. |
| [Finding](#finding) | [Mil22 fixed fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked the characteristic zero splitting field hypothesis over the field of the element. |
| [Finding](#finding) | [C1028 v7 evidence](../../claims/Yin_C_G1028_v7.md#sources) | I checked the verification assumptions passed to C1035 v1. |
| [Finding](#finding) | [C1034 v1 evidence](../../claims/Yin_C_G1034_v1.md#sources) | I checked the identification of the same range and chain declarations. |
| [Finding](#finding) | [ND26 covering](../literature/ND26/Yin_U001.md#approximation) | I checked the scope of the substitute covering bound for the auxiliary height. |
| [Finding](#finding) | [ND26 range](../literature/ND26/Yin_U001.md#conclusion) | I checked the uniform constant, small-height case and full discriminant error. |
| [Finding](#finding) | [Ser26 edition](../literature/Ser26/readme.md#edition) | I checked the pinned revision and the two declaration locators. |
| [Finding](#finding) | [Ser26 range](../literature/Ser26/Yin_U001.md#parameters) | I checked the degree dependence and the threshold at unit modulus. |
| [Finding](#finding) | [Ser26 charts](../literature/Ser26/Yin_U001.md#charts) | I checked the width, size and multiplier conditions of the transcription. |
| [Finding](#finding) | [Ser26 chain](../literature/Ser26/Yin_U001.md#chain) | I checked the order of the two tests with one prime and a common point. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | I consulted the checks of class products and the block bound. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | I consulted the checks of the permutation factors and the signed rank argument. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | I consulted the supported lift calculation on pairs. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I consulted the record reduction and the all-power degree check. |
| [Finding](#finding) | [R2358](Yin_R_G2358_v1.md#the-two-projections-and-the-field-term-in-4) | I consulted the check of the relative basis estimate (5). |
| [Finding](#finding) | [R3382](Yin_R_G3382_v1.md#finding) | I compared the field, simple prime and sign estimates at the matching v1 proof prefix. |
| [Finding](#finding) | [R3386](Yin_R_G3386_v1.md#finding) | I compared the uniformity and source limits for the same v1 proof. |
| [Finding](#finding) | [R2334](Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | I checked the reported export evidence and the limits of reference traversal. |
| [Finding](#finding) | [R2337](Yin_R_G2337_v1.md#uniformity-and-evidence-limits) | I checked the passage to the all-field estimate and the retained external assumptions. |
