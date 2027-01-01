---
author: Yin
---

# Independent review of the quadratic extensions from all ordered pairs in C1035 v3

## Finding

I found no mathematical gap in the full statement or proof of C1035 v3 under its stated external verification assumptions.
The lower bound for odd valuations and the single field in (2) hold throughout the stated growth range, including $N=2d^2$.
The assertion about all individual signs and the asymptotic formula (3) use the additional threshold depending on $P$.
These are intermediate results on a hypothetical sequence of strict records.
This review makes no Claim or Task decision.

I completed this review for Sheng Yin at 2027-01-01T17:47 UTC as a delegated Codex reviewer in a fresh isolated context.
I took no part in developing or repairing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1035_v3.md`, comprising 340 lines and 22,075 bytes at SHA-256 `989E1241A8829CE409B066257C4884C62C263DBC3EEE13C14E12067B0442E3F5`.
I received the fixed target, the mathematical questions, the objective and the main agent's startup information.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited Claims with assessment histories and prior review conclusions withheld.
I then compared the fixed input decisions, review evidence and cited sources at the interfaces used below.
I received no proof-development dialogue or author defense.

### Records, labels and embeddings

The total measure includes $\log|a_0|$ for the leading coefficient $a_0$ and counts roots with multiplicity.
Removing powers of the variable preserves the circle integral, and Jensen's correction cancels the negative root logarithms, including zero correction at boundary roots.
At measure at most $\log 2$ the coefficient bound $2\binom ji$ in degree $j$ gives finiteness at bounded degree, so $d\to\infty$.
Removing a zero root or choosing a positive-measure proper factor would contradict the strict decrease among all integer competitors.
Below $\log 2$ both extreme coefficients therefore have modulus one.
Thus the roots are conjugate nontorsion units, and eventually $e^\mu$ is below the strict Smyth threshold for reciprocity.
For $K=\mathbb Q(a)$ and $B=\mathbb Q(a^n)$ with $a$ a root, the extensions of any embedding of $B$ give the same modulus on $a$.
Hence $\gamma=\mathrm N_{K/B}a$ has positive total measure $\mu/[B:\mathbb Q(\gamma)]$, excluding a drop of degree for any $n\ge1$.

Distinct roots consequently have nontorsion quotient, so the class products are the roots and the labels allowing inversion are their ordinary inverse pairs.
I used C345 v270 at $M=1$ and checked the block and rank arguments at their reviewed hypotheses.
The block lower bound rules out two competing minimal partitions since their sizes would satisfy $bb'\le d/2$ by counting intersections of size at most one.
The natural alternating factors in the block kernel cannot be linked diagonally because matched point stabilizers would give a nontrivial block of size at most $u<b$.
The signed invariant restriction of a relation has constant absolute coefficient on a block, so one omitted label forces zero throughout that block.
Since $b=d/(2u)\to\infty$, every bounded tuple of distinct pairs permits this omission, and raising a torsion relation to its order gives the same independence modulo torsion.
For a three-cycle on one block, the fourth power of any lift kills all swaps on fixed pairs and induces the same cycle.
This works in both cases of C345 v274 without any global orientation assumption.

For $m$ such representatives the joint projective height is at most $m\mu/d$.
Independence gives strictness in Bilu's theorem, and every embedding of the tuple field has the same number of extensions to any containing number field.
A nonnegative bounded continuous function supported in the requested open set and positive on a relatively open piece of the unit torus has positive Haar integral.
For bounded $m$, any failure of the resulting uniform lower proportion has a subsequence of fixed dimension and, where needed, fixed finite support pattern.
The one-coordinate test $\min(\log 3,\log^+|1-z|)$ is exact on the eventual orbits since $|z|\le e^\mu<2$.
Integrality of $1-a$ and positivity on an arc about $-1$ yield $Y/N\to\kappa>0$ independently of the anchor.
In particular $|h(w_e)-Y/N|\le\mu/d$ and $h(D_e)=Y+O(N\mu/d+1)$, so all radicands are nonzero eventually.

### Nonvanishing and the uniform support estimate

Evenness removes the minus sign in $1-a_A^{-1}=-(1-a_A)/a_A$.
The factors $m_e$ at one source are units of height at most $2N\mu/d$.
Within an orientation equality is excluded by power degree, and across orientations it would make $a_Az/z'$ torsion.
The three signed occurrences have odd total count, so at least one pair has nonzero net exponent even when some pairs coincide.
This also excludes torsion in $w_e/w_f$ at a common source.
At different sources the two-coordinate test makes $|1-a|$ small and $|1-a'|$ bounded below at common embeddings.
The other modulus ratio is at most $e^{2\mu}$ by reciprocity, giving a conjugate of $w_e/w_f$ of modulus below one.

For $W=\prod_e(D_e/4)^{\sigma_e}$, equality to one is equivalent to vanishing of (5) after substitution because all factors are nonzero.
In (5) setting every variable except one occupied source to zero gives two products with constant term one and disjoint simple linear factors, at least one product being nonconstant.
Thus a coefficient survives even when both signs occur at the same source.
All coefficients lie in the endpoint field, which contains both orientations of each source.
Each coefficient is a sum of at most $2^{M+1}$ products of at most $M$ entries $m_e/4$, giving height $O_M(1+N\mu/d)=o(N)$.
For a nonzero coefficient $C$ the positive and negative archimedean log averages are bounded by $h(C)$ and $h(C^{-1})=h(C)$ respectively.
For fixed $\epsilon>0$ the fraction violating the bound $\epsilon N$ in absolute log modulus for any nonzero coefficient is therefore $o(1)$.

For each possible support one can choose negative logarithms off the finitely many equality hyperplanes and then a box with a fixed positive gap $\eta$ between the largest scalar product and all competitors.
Every negative value is attained by $\log|1-z|$ on the unit circle.
On a positive fraction of embeddings in this box the coefficient bounds hold simultaneously.
With $2\epsilon<\eta$ each competing term after substitution is at most $e^{-(\eta-2\epsilon)N}$ times the largest in modulus.
There are boundedly many terms, and a single term is nonzero on its own.
This proves $W\ne1$ uniformly over all patterns of bounded size.

In a separate neighborhood of one, both orientations have $|1-a|<1/4$ simultaneously for all sources.
There $|w_e|<1/2$ and both $D_e/4$ and its reciprocal differ from one by $O(2^{-N})$.
Thus the mean of $\log^-|1-W|$ is at least $a_M N$ eventually for some $a_M>0$ independent of the choices.
The nonvanishing and proximity tests may use different embeddings.
The height satisfies $h(W)\le B_M N$ for a fixed $B_M$.
Each root adjunction over any base has degree at most $d$ and costs at most $B_d'=\log d+2\mu$ in normalized log discriminant by the power basis estimate.
Hence $[F:\mathbb Q]\le d^{2M}$ and $\delta_F\le2M B_d'$.
In (13) of v1 choose a fixed integer $R\ge4$ with $CB_M/R<a_M/2$ for the absolute implied constant $C$.
The remaining field term is $o(N)$ since $(1+2M\log d)^{32^{18}}=o(d)$ for fixed $M$.
The archimedean mean is part of the nonnegative excess, so $CR^3\rho_F(W)\ge a_M N/4$ eventually.
This argument counts both zeros and poles of the signed product.

### Prime weights and parity

In an extension the sum of $e\ell_{\rm upper}$ above a prime is its base weight, by the relative residue degrees.
Each discarded summand with $e>1$ is bounded by twice the corresponding absolute different contribution since $e\le2(e-1)$.
Thus passage to $L$ costs at most $2\delta_L\le2d B_d'=o(N)$ and omitting primes above two costs at most $\log 2$.
This proves the required version of (4) over $L$.

For a single edge the input $x=-w_e^N/4$ in the two-root field has finite support of weight at most $h(1-a)+\log 2$ and $h(x),h(x-1)=Y+o(N)$ uniformly.
Here $x-1=-D_e/4$ and $x\ne0,1$ eventually.
Taking the upper limit of the excess divided by $Y$ for fixed $R$ gives at most $C/R$, which tends to zero as $R$ increases.
The excess includes every finite positive order beyond its first unit and the whole archimedean negative log mean.
Removing multiple orders, dyadic primes and ramified lifts therefore leaves simple weight $Y+o(N)$.
In $L$ the integral norm bound by $h(D_e)$ leaves only $o(N)$ weight for orders at least two, as required in (6).

At an odd common divisor with the same source, $T_A$ is a local unit and $m_e/m_f-1$ is a nonzero algebraic integer divisible there.
For each edge the entire union costs at most $(2d-1)(4N\mu/d+\log 2)=o(N)$.
The deletion defining $U_e^*$ depends only on incidence and divisibility, hence commutes with Galois transport.
For distinct sources and distinct targets of nonloops, if both targets are sources the edges must be reversals on the pairs.
Otherwise one target lies outside both sources.
Excluding that pair and at most three fixed pairs leaves at least $b-4$ destinations in its block, each with a spare third position for a cycle.
All transported intersections with the fixed edge have equal weight and are disjoint by their common source and distinct destinations.
Dividing the fixed weight by $b-4$ and restoring the deleted errors gives $o(N)$ uniformly.

For the four pairs, a bounded union removes all multiple orders and forbidden intersections at cost $o(N)$.
With a common target the two possible sources have opposite signs by the factor $(-1)^{i+j}$, in either direction.
A reversal has the opposite sign by definition, and a third source would have to point to both distinct targets of the reversal.
Thus a retained prime meets at most two edges, and its signed order is nonzero exactly for odd multiplicity.
As a separate finite check I enumerated the compatible subsets of the 32 oriented edges, allowing each of the four choices of roots for every directed pair.
There are 32 singletons, 64 two-edge choices with a common target and 64 reversals, with opposite signs in every two-edge choice and no larger compatible subset.
For loops on two pairs there is at most one occurrence per source, so assigning the signs by source gives the same parity test.
Applying (4) with $M=32$ and removing the exceptional weight proves (7) with an absolute positive constant in both cases.

For an occupied nonloop pair of endpoints, four unused pairs suffice even in a single block.
The disjoint lifts commute on all roots, and every edge missing one of the two occupied pairs cancels under the corresponding difference.
The remaining copies lie on four distinct unordered pairs of labels, with each copy injective on the original ordered edges.
Their symmetric difference is therefore nonempty regardless of the transported root orientations.
For loops alone one difference gives two disjoint copies.
Parity of the valuations is additive modulo two, and Galois transport preserves norms, so the two differences cost a factor at most four and the single difference at most two.
This yields one absolute $c_1>0$ for every admissible nonempty $S$, independently of its cardinality.
Deleting four pairs in each block leaves $n=d-8u$ roots, and every nonempty product among the $n^2$ radicands has an odd valuation.
The square-class rank thus lies between $n^2$ and $d^2$, proving (1).

### The simultaneous field restriction

Each double difference for arbitrary $S$ is supported between the two triples, so at most six labels occur and the omission hypothesis holds eventually.
A nonzero image would imply $4\omega(S)\ge c_1N$.
This proves (8) for the kernel intersection $V$ on actual ordered roots.
Its intersection with the coordinate space on the remaining nonloops is zero by the four-copy argument.
Each remaining root has exactly two loop targets, giving dimension $n(n-2)$ for that coordinate space and $\dim V\le d^2-n^2+2n$.
Products for a basis of $V$ suffice since intersecting factors enter twice in a symmetric difference calculation.
This gives a single $E_0$ with the asserted upper degree bound even if some square classes are dependent.

A maximal independent selection of individual radicands generates the full extension by square roots.
In the successive quadratic adjunctions the existing monomials have distinct sign characters, so a square root already present would be a scalar times one monomial, contradicting independence.
In the resulting basis, every automorphism fixing $\xi$ over $L$ fixes each monomial with nonzero coefficient separately.
The splitting field over $L(\xi)$ is Galois, which puts each of those monomials in $L(\xi)$ even for a stabilizer containing simultaneous sign changes.
At a prime where $D_S$ has odd order $k$, the monomial has twice its upper order equal to $ek$, so the relative index $e$ is even.
The absolute different exponent is at least $e-1\ge e/2$, giving $\omega(S)/2\le\delta_{L(\xi)}$ for each such $S$ separately.
Adjoining the original roots to $\mathbb Q(\xi)$ costs at most $dB_d'=o(N)$ uniformly over $\xi$.
For $c=c_1/16$, the hypothesis of (2) gives $\omega(S)\le2\delta_{\mathbb Q(\xi)}+2dB_d'<c_1N/4$ eventually for every occurring monomial.
Thus they all come from $V$, including the empty product, and $\xi\in E_0$.
In the field after deletion every nonempty support already has weight at least $c_1N$, leaving only the scalar term.
The zero element satisfies both conclusions directly.

### The threshold for a fixed polynomial

I checked the normalization on pp. 2–3, Proposition 2 and (2.8) on p. 7 and the treatment of translates on pp. 11–13 of CZ05, arXiv math/0311030v2.
For fixed sufficiently late $P$ and distinct edges, $L$ and the places over infinity, two and the supports of $w_e,w_f$ are fixed.
Both scaled powers $U=-w_e^N/4$ and $V'=-w_f^N/4$ are units outside these places.
Both heights tend to infinity since $h(-w_e^N/4)\ge Nh(w_e)-\log 4$ and $h(w_e)\ge h(1-a)-\mu/d>0$, with the same estimates for $f$.
This excludes coordinate one and every finite list of exceptional pairs eventually.

For fixed $\epsilon>0$ the exceptional curves through $(1,1)$ have coprime exponents with $\max(|r|,|s|)\le\epsilon^{-1}$.
Substituting the two scaled powers into $U^r=(V')^s$ gives $(w_e^r/w_f^s)^N=(-4)^{r-s}$.
For $r\ne s$, equality at two powers would force a torsion base, impossible since the right side has modulus different from one.
This includes either exponent zero, opposite signs and negative exponents.
For $r=s$ coprimality gives $r=s=\pm1$, excluded by the nontorsion quotient.
There are finitely many curves for each $\epsilon$, so no independence assumption on the two scaled inputs is needed.

CZ05 uses $\min(0,\log x)$ for its negative part.
Taking the negative of its all-place sum gives nonnegative contributions and an eventual upper bound $\epsilon\max(h(U),h(V'))$ outside the exceptions.
Each common odd divisor contributes the smaller of the two positive orders times $\ell_L$, including at places in the chosen set, since division by four is a unit operation there.
Both heights are $O_P(N)$, so letting $\epsilon$ decrease gives common weight $o_P(N)$ for each pair.
There are finitely many edges at fixed $P$, allowing a single threshold at least $2d^2$ with pairwise cost at most $N/d^3$ for all later powers.
The union for each edge costs at most $(d^2-1)N/d^3<N/d$.
Along any choices above these thresholds (6) thus leaves disjoint simple sets of weight $Y+o(N)$ uniformly per edge.
Failure of simultaneous nonemptiness at arbitrarily late records would select a sequence of violating powers, contradicting $Y/N\to\kappa>0$.
This yields independence for every even power above the threshold on the tail.

A sign moves $\xi$ exactly when some occurring monomial contains that index.
For each moved sign its own disjoint simple set forces even ramification by that monomial, counting each prime once.
The upper field generated by just the moved indices contains $\xi$.
For each quadratic step over $B$ the order on $1,\sqrt{D_e}$ has relative discriminant $4D_e$, giving cost at most $(\log 4+h(D_e))/2$ after dividing by $2[B:\mathbb Q]$ and bounding the norm.
Monotonicity and the root adjunction bound give an absolute error in (3) at most $sr_d/2+dB_d'$, where $r_d$ is the maximum deviation from $Y$ among the retained simple weights and $\log 4+h(D_e)$.
Here $r_d=o(Y)$ uniformly, so division by $sY$ works from $s=1$ through $s=d^2$.
The fixed-field argument supplies no uniform rate for $N_0(P)$.

### Source evidence and limits

I found the source identification and applicability sufficient at the stated scopes.
I used the selected fixed inputs for the block theorem, the height and different conventions and the field estimates, checking their applications above.
The SHA-256 of the first 25,488 bytes of C1035 v1 matches the digest recorded in R3382 and R3386, with only a blank line before the appended assessment history.
I used the recorded Bil97 statement at fixed dimension and the cited CZ05 proposition at the scope checked above.
I did not re-audit either original proof in full or repeat the earlier classification of primitive block actions.

For ND26, Hexagon 2612.05226v1, Theorem 2.1, the term $R^{32^{18}}$ multiplies the full sum of the degree error and $\delta_F$.
The recorded covering calculation controls the auxiliary height by $O(h+1+\log [F:\mathbb Q]+\delta_F)$.
In the large-height range the choice $H=Rh$ therefore suffices for large absolute $R$, with width $27\le32$, size $R^{32}$, unit modulus, depth two and two rounds.
The common prime and valuation sets precede the polynomial tests.
First-step decay and elimination bound the zeroth coordinate on the second set, where the second family clears the constant one and gives the contradiction to unitality.
The resulting bound $6h/R+40R^3(1+\rho)$ in this range and the elementary bound $h+\log 2$ for the remaining cases give the required uniform estimate with the stated field term.

I retain the assumptions on the two intermediate Witt declarations at Ser26 commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`.
The recorded evidence relies on the reported build and external checks, the export's fidelity and correspondence to that release and the trusted foundations of the checkers.
The declarations lie outside the direct challenge targets and the reference traversal in J218 supplies no type check.
I performed no new build, export traversal, kernel replay or independent proof of Witt vanishing.
The full edge set is invariant and belongs to $V$, so (2) alone permits a nontrivial exceptional field.
The review establishes neither the existence of shrinking records nor a positive lower bound for all positive measures.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1035 v3 origin](../../claims/Yin_C_G1035_v3.md#origin) | I checked the roles of the signed product and the supported three-cycles. |
| [Finding](#finding) | [C1035 v3 statement](../../claims/Yin_C_G1035_v3.md#statement) | I checked the record and power quantifiers, normalizations, common constant and all three conclusions. |
| [Finding](#finding) | [C1035 v3 labels](../../claims/Yin_C_G1035_v3.md#labels) | I checked joint strictness, supported lifts, both endpoint orientations and all quotient cases. |
| [Finding](#finding) | [C1035 v3 integer](../../claims/Yin_C_G1035_v3.md#integer) | I checked (4) and (5), coefficient control, both embedding arguments and the order of the limits. |
| [Finding](#finding) | [C1035 v3 overlap](../../claims/Yin_C_G1035_v3.md#overlap) | I checked (6), the whole sum at a common source and disjoint transport at different sources. |
| [Finding](#finding) | [C1035 v3 rectangle](../../claims/Yin_C_G1035_v3.md#rectangle) | I checked all signs in (7), the parity test, loops, the four copies and the degree bounds in (1). |
| [Finding](#finding) | [C1035 v3 space](../../claims/Yin_C_G1035_v3.md#space) | I checked (8), the dimension bound, square-class selection and the simultaneous field conclusion in (2). |
| [Finding](#finding) | [C1035 v3 late](../../claims/Yin_C_G1035_v3.md#late) | I checked all exceptional cases, threshold selection and the uniform discriminant asymptotic in (3). |
| [Finding](#finding) | [C1035 v3 sources](../../claims/Yin_C_G1035_v3.md#sources) | I checked the external assumptions and the limits at the prescribed power. |
| [Finding](#finding) | [C1035 v1 statement](../../claims/Yin_C_G1035_v1.md#statement) | I checked the total measure, absolute height, record hypotheses, prime weights and discriminant convention. |
| [Finding](#finding) | [C1035 v1 scale](../../claims/Yin_C_G1035_v1.md#scale) | I checked the positive limit in (2) and the uniform height errors in (7). |
| [Finding](#finding) | [C1035 v1 fields](../../claims/Yin_C_G1035_v1.md#fields) | I checked (8)–(11) for arbitrary base fields and bounded lists of endpoints. |
| [Finding](#finding) | [C1035 v1 excess](../../claims/Yin_C_G1035_v1.md#excess) | I checked (12)–(14) for the signed product and for the individual simple prime estimates. |
| [Finding](#finding) | [C1035 v1 separation](../../claims/Yin_C_G1035_v1.md#separation) | I checked the loss from ramified lifts and the norm bound for common primes. |
| [Finding](#finding) | [C1035 v1 signs](../../claims/Yin_C_G1035_v1.md#signs) | I checked the basis induction and the stabilizer argument in (16) for any independent selection. |
| [Finding](#finding) | [C1035 v1 descent](../../claims/Yin_C_G1035_v1.md#descent) | I checked (17)–(19), the order discriminant and descent to the field of the element. |
| [Finding](#finding) | [C1035 v1 sources](../../claims/Yin_C_G1035_v1.md#sources) | I checked the precise scope inherited from the asymmetric estimate. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked strict decrease among all integer competitors, reciprocity and the norm descent for every power. |
| [Finding](#finding) | [C345 v264](../../claims/Yin_C_G0345_v264.md#labels) | I checked that the class products and labels reduce to roots and inverse pairs. |
| [Finding](#finding) | [C345 v270 statement](../../claims/Yin_C_G0345_v270.md#statement) | I checked the measure bound one, block count and the independence conclusion after one omission per block. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | I checked uniqueness and separation of the alternating factors at the selected primitive action inputs. |
| [Finding](#finding) | [C345 v270 rank](../../claims/Yin_C_G0345_v270.md#rank) | I checked the signed action on relations and the effect of a missing coordinate. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#cycles) | I checked the fourth-power construction on the actual roots without requiring uniqueness of lifts. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | I checked Theorem 1.1 on pp. 465–467 for bounded continuous tests in each fixed dimension. |
| [Finding](#finding) | [CZ05 U001](../literature/CZ05/Yin_U001.md#s-unit-gcd) | I checked Proposition 2, the sign of (2.8), the exceptional subgroups and the finite prime contribution. |
| [Finding](#finding) | [CZ05 edition](../literature/CZ05/readme.md#arxiv-v2) | I matched the local preprint and the numbering on pp. 2–3, 7 and 11–13. |
| [Finding](#finding) | [ND26 U001 nd26-u001](../literature/ND26/Yin_U001.md#nd26-u001) | I checked Theorem 2.1, the full excess and uniform dependence on the field and the auxiliary integer. |
| [Finding](#finding) | [ND26 U001 charts](../literature/ND26/Yin_U001.md#charts) | I checked the finite valuation step and the mean lower bound. |
| [Finding](#finding) | [ND26 U001 approximation](../literature/ND26/Yin_U001.md#approximation) | I checked the auxiliary height supplied by the replacement covering bound. |
| [Finding](#finding) | [ND26 U001 witt](../literature/ND26/Yin_U001.md#witt) | I checked the two families and the order of the vanishing tests. |
| [Finding](#finding) | [ND26 U001 auxiliary](../literature/ND26/Yin_U001.md#auxiliary) | I checked the prime cutoff, cleared exponents and strict weight margin for elimination. |
| [Finding](#finding) | [ND26 U001 conclusion](../literature/ND26/Yin_U001.md#conclusion) | I checked the threshold cases, absorption and the absolute constant. |
| [Finding](#finding) | [Ser26 edition](../literature/Ser26/readme.md#edition) | I matched the pinned commit and the two intermediate declaration locators. |
| [Finding](#finding) | [Ser26 U001 parameters](../literature/Ser26/Yin_U001.md#parameters) | I checked the transcribed range at two rounds and depth two for arbitrary number fields. |
| [Finding](#finding) | [Ser26 U001 charts](../literature/Ser26/Yin_U001.md#charts) | I checked the inverse equation, width and multiplier hypotheses. |
| [Finding](#finding) | [Ser26 U001 chain](../literature/Ser26/Yin_U001.md#chain) | I checked that both tests use a single point with valuation sets chosen in advance. |
| [Finding](#finding) | [Ser26 U001 verification](../literature/Ser26/Yin_U001.md#verification) | I checked the scope of the reported external checks and the limits of reference tracing. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold in the reciprocal reduction. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the leading coefficient and the degree factor in the absolute height. |
| [Finding](#finding) | [Den09 U001 mahler-measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and the natural logarithm. |
| [Finding](#finding) | [Den09 U001 root-formula-scope](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction of the root sum after removing zero roots. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen correction including circle zeros. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the contribution of an integer order to normalized height. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked extension of the finite weights and equal extension counts for embeddings. |
| [Finding](#finding) | [C944 v5](../../claims/Yin_C_G0944_v5.md#discriminants) | I checked the local basis comparison and the normalized determinant estimate in (5). |
| [Finding](#finding) | [ND26 U003](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | I checked the relative degree factor in the tower identity used in the basis bound. |
| [Finding](#finding) | [Con26g U001](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked the trace dual, discriminant norm and lower bound in wild ramification. |
| [Finding](#finding) | [ND26 U002](../literature/ND26/Yin_U002.md#nd26-u002-different) | I checked the use of Conrad's Theorems 4.8 and 4.13 for each prime independently. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the fixed field theorem over the field generated by the element and the splitting field of the original roots. |
| [Finding](#finding) | [C901 v624](../../claims/Yin_C_G0901_v624.md#excess) | I checked (7) for positive orders of the difference and the full archimedean contribution. |
| [Finding](#finding) | [C1034 v1 field](../../claims/Yin_C_G1034_v1.md#field) | I checked the power basis height over arbitrary intermediate fields. |
| [Finding](#finding) | [C1034 v1 sources](../../claims/Yin_C_G1034_v1.md#sources) | I compared the verification assumptions inherited by C1035 v1. |
| [Finding](#finding) | [C1028 v7](../../claims/Yin_C_G1028_v7.md#sources) | I compared the scope of both Witt steps and the stated evidence limits. |
| [Finding](#finding) | [R3382](Yin_R_G3382_v1.md#finding) | I matched the reviewed C1035 v1 bytes and checked the evidence on excess, transfer and descent. |
| [Finding](#finding) | [R3386](Yin_R_G3386_v1.md#finding) | I matched the same v1 input and checked the qualifications and uniformity for arbitrary elements. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | I matched the antecedent coverage of the independent alternating factors and signed relations. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I matched the strict-record and all-power descent portion of the earlier review. |
| [Finding](#finding) | [R2358](Yin_R_G2358_v1.md#the-two-projections-and-the-field-term-in-4) | I checked the field term of (5) at its reviewed scope. |
| [Finding](#finding) | [R2334](Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | I checked the evidence covering the two declarations outside the direct challenge targets. |
| [Finding](#finding) | [R2337](Yin_R_G2337_v1.md#uniformity-and-evidence-limits) | I checked the uniform estimate and its limits of reliance on the Ser26 input. |
