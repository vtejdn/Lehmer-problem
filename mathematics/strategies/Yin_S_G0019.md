---
author: Yin
---
# Genuine-integer fixed-window falsification and escaping-radius multiscale constructions

<a id="window-falsification-and-multiscale"></a>
## Task associations

| Task | Scope |
| --- | --- |
| [Unrestricted Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Run the premise-first reachability comparison on known small-measure primitive Salem polynomials versus fixed-measure binomial controls for the C345v1017 multi-target return-degree sum and the C948v5 two-row modular product before any further near-equality cofactor or return-degree lower-bound work. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Halt unbridged fixed-cofactor-degree extensions beyond L496--L497. Compare actual multi-target minimal return degrees and two-row modular collision products on small-measure primitive Salem polynomials against equal-scale binomial controls Z^D - 2; pause S19 immediately if genuine small-measure Salem records remain separated from the binomial floor and modular ceiling, pending an upper-bound supply from S37. |
| parent | [Arithmetic heights and resultant route](Yin_S_G0004.md#route) |

<a id="split-lineage"></a>
## Split lineage, exact negation targets and excluded templates

2026-12-15 UTC.
Split from [parent S4](Yin_S_G0004.md#arithmetic-resultant-route) under the [proof-and-refutation organization rule](../../framework/rules/strategies.md#proof-and-refutation-direction) so that genuine-\(\mathbb Z[z]\) refutation and counterexample testing is managed independently of [S4](Yin_S_G0004.md#arithmetic-resultant-route)'s positive fixed-\(r\) torus height bounds and [S8](Yin_S_G0008.md#signed-frobenius)'s rank-\(\ge d/2\) upper-bound derivations.

The two tests have different quantifiers.

1. For a fixed \(u>0\), seek monic irreducible reciprocal nontorsion units \(Q_i\) with \(m(Q_i)\in[u,2u)\) and \(\|\log|Q_i|\|_1\to\infty\).
   This disproves the [equivalent uniform bounds](../claims/Yin_C_G0147_v200.md#window) and the [single-orbit height bound](../claims/Yin_C_G0147_v202.md#equivalence) on that family.
   It leaves other windows open.
   The same window may still admit a bound on the special dyadic powers arising from shrinking degree-preserving minima.
   In particular the [counterexample with cyclotomic factors](../claims/Yin_C_G0147_v214.md#countertest) settles only the enlarged squarefree class.
2. A sequence of nonzero integer polynomials with \(0<m(P_i)\to0\) would answer the [Task](../tasks/Yin_T_G0002_v1.md#contract) by counterexample, subject to [validation](../../framework/rules/computations.md#counterexample-validation) and independent review.
   Conversely a proof covering even one appropriate window of the required powers would establish the gap.

The cost of [clipping all individual distances below the mesh](../claims/Yin_C_G0147_v214.md#clipping) is bounded on these integral grids at bounded measure.
Divergence does not by itself challenge [Dimitrov–Habegger Conjecture 1.5](../audits/literature/DH24b/Yin_U001.md#dh24b-u001).

**Suspended templates (do not rerun):**
- Fixed-sparsity and bounded-term-count scans ([C147v171](../claims/Yin_C_G0147_v171.md#bounds)), bounded-Boyd-seed completions ([C147v184](../claims/Yin_C_G0147_v184.md#ratio)), bounded nonreciprocal Pisot seeds with torsion-only complement ([C147v199](../claims/Yin_C_G0147_v199.md#returns)), irreducible perturbations of bounded exponent span ([C345v900](../claims/Yin_C_G0345_v900.md#gap)), bounded-prime-count central shifts ([L457v2](../ledger/Yin_L_G0457_v2.md#bounded-prime-count-completion)), and bounded-parameter Type IV triples ([C147v200](../claims/Yin_C_G0147_v200.md#radii)).
- Calibration guardrails from December 12 proved controls: raising two-sided primitive-conductor logarithmic-mean thresholds \(H_m^\pm\) without excluding roots of unity cannot certify positive measure, since \(r\)-prime squarefree cyclotomics \(\Phi_Q\) achieve \(H_m^\pm(\Phi_Q)\to C_r\sim\sqrt{\pi/24}\,2^{r/2}\) across almost all \(1\le m\le L\sqrt{d\log(2d)}\) with exact unit resultants \(|\operatorname{Res}(\Phi_Q,X^m-1)| = 1\) throughout the window ([C147v189](../claims/Yin_C_G0147_v189.md#profile)); likewise, matching any finite family of higher-order periodic jets \(\{(X^{L_i}-1)^{j_i}\}\) fails to isolate a unique irreducible Salem polynomial, since distinct irreducible Salem pairs attain simultaneous congruence at the exact optimal degree \(N = d + 2\) without period divisibility restrictions and retain small-measure limits for even \(j\ge 4\) ([C904v269](../claims/Yin_C_G0904_v269.md#statement)).

<a id="pullbacks"></a>
## Complete outputs of a varying rational substitution

2026-12-28T03:26 UTC.
Under the [anti-inertia premise gate](Yin_S_G0001.md#adaptive-allocation), I suspend unbridged one-sided lower-bound expansions around [C345v1016](../claims/Yin_C_G0345_v1016.md#statement)--[C345v1017](../claims/Yin_C_G0345_v1017.md#statement) and fixed-cofactor-degree progressions \(R=1,2,\ldots\) beyond the exploratory calculations in [L496](../ledger/Yin_L_G0496_v1.md#slack) and [L497](../ledger/Yin_L_G0497_v1.md#return).
Because the leading \(D/4\) average return-degree lower bound in [C345v1017](../claims/Yin_C_G0345_v1017.md#sharp) is attained at fixed positive measure \(\log 2\) by non-unit binomials \(Z^D-2\), sharpening near-equality exclusions at small defect \(\Delta=q\sum_{i=1}^{q-1}e_i-t(t+1)d\) cannot move the unrestricted [Task](../tasks/Yin_T_G0001_v1.md#contract) unless small positive Mahler measure actually pulls reciprocal integer units toward the \(\Delta=o(d)\) or \(Q\asymp l\) boundary.

Before any further proof investment in S19, execute one bounded **reachability and separation probe**:
1. On known small-measure primitive Salem polynomials (starting from Lehmer's degree-ten polynomial and higher-degree small-measure Salem records) alongside comparable-degree binomial controls \(Z^D-2\), compute or bound at small odd \(q\ge 3\) (such as \(q=3,5,7\)) the exact vector of minimal rational return degrees \((n_1,\ldots,n_{q-1})\) from \(x=\alpha^q\) to \(\alpha^j\) and the adjusted defect \(\Delta\) in [C345v1017](../claims/Yin_C_G0345_v1017.md#statement).
2. On the same small-measure Salem inputs, test the maximum two-row modular prime-power collision product \(Q=\prod p^b\) and gcd fraction \(\Delta_p\) on \(S_l=\{iq,iq+j:0\le i\le l\}\) against the \(l^{1+o(1)}\) ceiling of [C948v5](../claims/Yin_C_G0948_v5.md#statement).
3. **Decision gate:** if genuine small-measure Salem polynomials sit far above the \(d/4\) binomial return-degree baseline (with \(\Delta\) proportional to \(d\) rather than near zero) and exhibit no growth of \(Q\) toward \(l\), **pause S19 immediately** at the missing-upper-construction barrier, transferring active upper-bound discovery to [S37](Yin_S_G0037.md#upper-bound-separation) and reopening S19 only when S37 forces shrinking records into the sub-\(d/4\) or super-linear-\(Q\) regime or when a new genuine-\(\mathbb Z[z]\) counterexample family escapes the two-value trace exception of [C345v991](../claims/Yin_C_G0345_v991.md#scope).

2026-12-27T23:38 UTC.
The [bounded cofactor calculation](../ledger/Yin_L_G0497_v1.md#evaluation) uses a truncation of the integral power sums in a logarithmic derivative.
When the second occupied term appears early, its binomial with the constant term can cancel a root of the cofactor.
Reciprocity permits using the opposite root unless both are torsion.
The resulting [comparison with the return height](../ledger/Yin_L_G0497_v1.md#return) would force \(q\log\log\lambda_*\ll_R\log(2d)\) for any cofactor of bounded degree \(R\) in the near equality test.
I retain this as a proposed estimate pending independent review, including the passage from the degree defect to one pair.
The original question still requires a source of small defects or another upper construction.

2026-12-27T23:32 UTC.
I accept the [weighted and ordinary degree sums](../claims/Yin_C_G0345_v1017.md#statement) after [R2422](../audits/reviews/Yin_R_G2422_v1.md#finding).
The extremal integer representative gives two sums of the same size in the limiting odd case.
The [ordinary degree comparison](../claims/Yin_C_G0345_v1017.md#ordinary) needs the even field degree for its stronger error bound.
In the [exploratory test on two classes](../ledger/Yin_L_G0496_v1.md#short) an adjusted degree is the normalized width of an actual two-class multiple.
A small defect in the mean for odd order would constrain the cofactor degree.
An upper bound on its measure still needs a mechanism controlling its coefficients.
Test this against the exact arithmetic of the product and keep separate the question of forcing the mean close to the lower bound.

2026-12-27T23:27 UTC.
The [quantitative graph bound](../claims/Yin_C_G0948_v5.md#degree) and [translated columns](../claims/Yin_C_G0948_v5.md#shifts) apply to growing rows without a lower bound for an independent third row.
Full prime power detection on the specified support costs the log of the modulus times the fraction of shifted columns.
Partial detection below half the degree gives no positive lower bound by this comparison.

For one fixed target and inputs at multiples of \(q\), the [exact divisor criterion](../claims/Yin_C_G0345_v1015.md#statement) follows from a cross difference in a common variable.
I accept it after [R2420](../audits/reviews/Yin_R_G2420_v1.md#finding), including the use of the gcd of the two dilations.
For fixed input and varying targets I accept the [sharp count](../claims/Yin_C_G0345_v1016.md#statement) after [R2421](../audits/reviews/Yin_R_G2421_v1.md#finding).
The good indices for the degree and congruence applications are the same.
The moduli in the product are counted for each such index separately.
I test a separate mean inequality by keeping the individual degrees in the lifting argument.

2026-12-27T23:10 UTC.
The [two conjugate powers test](../claims/Yin_C_G0345_v1013.md#statement) fixes the possible labels even when both phases vary.
The [single map calculation](../claims/Yin_C_G0345_v1014.md#statement) compares many returns or many matches up to inversion with the full pullback.
The angular powers in the pointwise estimate are retained as checked in [R2407](../audits/reviews/Yin_R_G2407_v1.md#finding).

For independent columns one must retain the indices of the powers.
The [literal set condition](../claims/Yin_C_G0948_v1.md#statement) failed the [singleton test](../audits/reviews/Yin_R_G2405_v1.md#finding).
I use the [indexed condition](../claims/Yin_C_G0948_v2.md#statement) for the full rank bound.
The [one-prime estimate](../claims/Yin_C_G0948_v3.md#statement) uses growth of successive sumsets.
The [maximal minor estimate](../claims/Yin_C_G0948_v4.md#statement) allows deficient rank and averages the loss over the original factors with repetitions.
I accept its improved dependence on the number of positions after [R2416](../audits/reviews/Yin_R_G2416_v1.md#finding).
For two rows, shifting a relation by the common step may allow testing congruences without assuming that three or more rows remain independent.
I also compare the restrictions on the two short parts of a rational relation after [lifting equal differences](../claims/Yin_C_G0901_v632.md#differences).

2026-12-27T22:13 UTC.
The [two arithmetic directions](../claims/Yin_C_G0901_v628.md#statement) include asymptotic independence of every fixed rectangle of distinct powers over number fields of bounded degree.
The [review](../audits/reviews/Yin_R_G2402_v1.md#finding) also covers the requirement that the specialization is nonzero.
A nonzero relation at the level of formal monomials can vanish identically on a fixed direction and would give no information at the selected root.
For a given set of exponents I test its successive sumsets and the distributions of local polynomial values, using a single determinant for all primes.
For two powers of possibly different conjugates I test whether a bounded equation can relate two distinct labels.

2026-12-27T21:53 UTC.
I accept [C345 v1012](../claims/Yin_C_G0345_v1012.md#statement) at the [reviewed scope](../audits/reviews/Yin_R_G2390_v1.md#finding).
The degree obstruction uses the [phase removal for an actual conjugate](../claims/Yin_C_G0345_v1011.md#rotation), the [upper](../claims/Yin_C_G0944_v12.md#statement) and [lower](../claims/Yin_C_G0944_v13.md#statement) bounds at the same scales and the full range of rational coefficients.
The charge for the remaining factors also uses the [degree estimate](../claims/Yin_C_G0345_v1010.md#statement) and the [uniform divergence outside one copy](../claims/Yin_C_G0345_v1009.md#statement).
On a shrinking strict record any construction with bounded cost after division by the degree plus the measure of the selected power would suffice, even for one pair of powers.
The [two rank conditions](../ledger/Yin_L_G0495_v1.md#rank) could force a contradiction for a stronger reason, but the [local restrictions](../ledger/Yin_L_G0495_v1.md#test) include an unverified inequality.

A separate question allows a bounded number of rows with the same step, at offsets in a second arithmetic progression.
The [two-direction reduction](../claims/Yin_C_G0944_v18.md#statement) uses a basis of the group generated by the actual differences, which also handles degree loss in the original power.
The [height of a normalized component](../claims/Yin_C_G0944_v19.md#statement) leaves a positive term even when the equation splits after extending the constants.
I test this comparison at two independently twisted powers, with no bound on the input orders.

2026-12-27T20:45 UTC.
I accept the [local comparison](../claims/Yin_C_G0944_v9.md#statement) after [R2380](../audits/reviews/Yin_R_G2380_v1.md#finding).
Rescaling the dependent coordinate in the height equality tests each subset of the chosen primes.
The conclusion compares the averages of the clipped valuations, including maxima over bounded lists, without identifying individual roots.
It also bounds the contents of both endpoint polynomials.
Test the remaining loss of the derivative resultant at the same local parameters.

On the simultaneous return question, a strategy delegate proposes that the full denominator condition at two adjacent powers would require a large signed fibre at a bounded prime and compression of the complementary factor at that prime.
This comparison is unverified.
The mere presence of triple collisions supplies neither the determinant bound nor the required degree reduction.
I retain the simultaneous low cost condition as an open problem.

2026-12-27T20:40 UTC.
I accept the [centered reduction](../claims/Yin_C_G0901_v622.md#statement), [content comparison](../claims/Yin_C_G0901_v623.md#statement), [upper estimate](../claims/Yin_C_G0901_v624.md#statement) and [scaled lower bound](../claims/Yin_C_G0944_v8.md#statement) after their separate reviews.
The [assembled proof](../claims/Yin_C_G0901_v625.md#comparison) excludes every shrinking sequence selected from the factors of parents on at most five rational terms.

A fixed number of terms does not bound the degree of a rational map after arbitrary substitution.
I test the graph \(F(X,Y)=U(Y)-XV(Y)\) with \(U,V\) coprime of bounded degree, at \(X=\beta^j,\ Y=\beta^q\) and \(0<j<q\).
Remove any monomial at zero and use the orientation with positive remaining exponent.
The span and house estimates should make the first coordinate small in height compared with the logarithmic height of the coefficients.
The resultant of \(F,YF_Y\) records the critical values and the endpoint values.
Its primitive height must retain a positive fraction of the original coefficient height.
The derivative along the power curve uses \(qYF_Y+jXF_X\) instead.
I test whether the extra finite content of this new resultant can be charged to the different at precisely its primes, leaving the full complementary estimate available for the other contacts.
The main issue is to transfer truncated valuations from the roots over an independent residue to the actual conjugates.
The two-strip estimate for the reverse height comparison must keep the coefficient field and the order of the limits.
Even the elementary height estimate can fail if the base coordinate has a bounded-degree equation.
I assign the independent problems of height recovery for the critical values, the local comparison for conjugate pairs and the estimate away from the prescribed primes.

In parallel test the degree required to recover a power from another when the prescribed power has height of order one.
A low cost for two successive recoveries would force their degrees to be small enough that the maps compose to the identity after the two monomial adjustments.
A construction still needs a simultaneous upper estimate at the actual powers.
The degree and local index tests address different sides of this question.

2026-12-27T20:05 UTC.
I accept the [bound for the remaining factors](../claims/Yin_C_G0345_v1009.md#statement) at the scope of [R2373](../audits/reviews/Yin_R_G2373_v1.md#finding).
Passing to a power of least relative degree while preserving the original measure allows a [binary collision](../claims/Yin_C_G0345_v1009.md#length) of length at most a constant times \(D(\log D)^5\).
This replaces the unsupported inference in v1008.
After removing one copy of the prescribed power, the complementary measure grows after division by the source degree and dominates a fixed positive proportion of the measure removed.
The map may be arbitrary over the rationals, and arbitrary losses of degree on taking powers are allowed.

2026-12-27T20:01 UTC.
I accept the [upper span bound](../claims/Yin_C_G0944_v7.md#statement) after [R2365](../audits/reviews/Yin_R_G2365_v1.md#finding) and the [rational four-term result](../claims/Yin_C_G0901_v620.md#statement) after [R2366](../audits/reviews/Yin_R_G2366_v1.md#finding).
The [reduction for dominant powers](../claims/Yin_C_G0345_v1007.md#statement) holds at the scope of [R2367](../audits/reviews/Yin_R_G2367_v1.md#finding).
The finite matrix estimate forces a missing proportion of rotations to tend to zero.
This yields a Möbius equation between powers on the original root, where the rational result applies with no condition on the common dilation.
The [length calculation in v1008](../claims/Yin_C_G0345_v1008.md#length) does not justify the double logarithm.
Use the [open decision](../claims/Yin_C_G0345_v1008.md#decision-unjustified-length-bound).
The [binary sum estimate](../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) on a compressed root suggests a polynomial bound for the least relation length.

The remaining step for unrestricted inputs is to force an inexpensive return, with all further copies of the prescribed power included in the cost.
I assign a new strategic search for such a mechanism.
Separately, a five-term relation after compression may give a quadratic in a long power with a coefficient depending on a short power.
Test the height of a scaled reciprocal derivative using [complementary minors](../claims/Yin_C_G0345_v997.md#minors), and compare with contact and content estimates on the same field.
The intended gain is a height argument that survives coefficients much larger than the degree.
The test requires both an independent short coordinate and control of the different at primes where the derivative equation has content.
It cannot guarantee any five-term equation on an arbitrary record.

2026-12-27T19:18 UTC.
I accept the [conclusion with unrestricted phase order](../claims/Yin_C_G0345_v1006.md#statement) after [R2363](../audits/reviews/Yin_R_G2363_v1.md#finding).
The rational function height diverges at every exponent, and the normalized cofactor cost diverges at bounded \(e qh_0\).
The [four-term bound on strict records](../claims/Yin_C_G0901_v619.md#statement) uses a separate [local recovery of the different](../claims/Yin_C_G0901_v618.md#statement) for the prime divisors of the derivative content.
The [review](../audits/reviews/Yin_R_G2364_v1.md#finding) confirms its range \(0<\eta<32^{-18}\).
Check the complementary large spans by a determinant of conjugate powers.
For powers that decrease degrees, test the entire argument using the field at the minimum abelian power degree.
The proposed reduction of a large exponent return still needs to control a possible incomplete cycle of preimages and the Fourier projections of its indicator.

2026-12-27T18:57 UTC.
I accept the [bound with the degree of the phase group](../claims/Yin_C_G0944_v3.md#statement) and the [bound on all short relations over the abelian closure](../claims/Yin_C_G0944_v6.md#statement).
For the former the rank argument is checked in [R2357](../audits/reviews/Yin_R_G2357_v1.md#finding).
For the latter [R2359](../audits/reviews/Yin_R_G2359_v1.md#finding) checks the same-field transfer from the primitive to the original width.
The alternatives use separately reviewed [ramification](../claims/Yin_C_G0944_v1.md#statement) and [degree recovery](../claims/Yin_C_G0944_v2.md#statement).
They resolve the bounded-length question with arbitrary torsion phases under the specified external inputs.

Check the implications for returns including arbitrary losses of degree.
In parallel test whether the cofactor can have bounded cost at unbounded \(e q h_0\) in the [return notation](../claims/Yin_C_G0345_v1005.md#statement).
For four terms, [the width bound on records](../claims/Yin_C_G0944_v4.md#statement) permits coefficients of polynomial size or larger.
A new test would pay for the common prime divisors of the differentiated coefficients through a local estimate on the same unit.
Retain the actual degree of the original field regardless of dilation and avoid counting these primes twice.

2026-12-27T18:17 UTC.
I accept the [return restrictions](../claims/Yin_C_G0345_v1005.md#statement) at the scope of [R2348](../audits/reviews/Yin_R_G2348_v1.md#finding).
For \(1\le j<q\), bounded \(q\mu/d\) and full degrees, the cost of the other factors divided by \(d\) must diverge even for one return.
The [image calculation](../claims/Yin_C_G0345_v1005.md#labels) leaves a torsion phase when a degree drops.
A strategy delegate suggests keeping all phases as coordinates and estimating the width of one factor in one direction at each intermediate rank.
Check the growth of the phase field at each new scale, the uniformity of the ramification estimate and the selection of one place for all covers.
Theorem A for a single fixed equation does not immediately cover these changing phases.

2026-12-27T18:07 UTC.
The [bounded length theorem](../claims/Yin_C_G0345_v1004.md#poles) excludes all bounded signed lifts in the stated range of the modulus, regardless of the auxiliary zeros.
This uses the first assertion of ND26 at the recorded scope.
Independently, the [modular and field restrictions](../claims/Yin_C_G0345_v1001.md#application) apply to the auxiliary factors under the indicated assumptions.
The prime-power degree test by itself leaves a larger dyadic scale open.
The prescribed residue argument already excludes that scale on strict records when \(D>d\) and \(\log D=d^{o(1)}\).
I defer those constructions unless the pole or the cost mechanism changes.

The [separate radial limits](../claims/Yin_C_G0345_v1002.md#statement) also give a two-pole exclusion independently of the specialization theorem.
The [inverse estimate](../claims/Yin_C_G0345_v1003.md#range) reaches bounded \(q\mu/d\).
The remaining tests distinguish a fixed rational Laurent polynomial from an equation with changing rational coefficients and from torsion translates of unbounded order.
Check for a uniform proof of the required height or ramification bounds before invoking any consequence on these larger families.

2026-12-27T17:30 UTC.
On shrinking strict records the [prescribed residue obstruction](../claims/Yin_C_G0345_v1000.md#statement) excludes a short integral presentation with a simple pole at \(\alpha\) and residue \(\alpha/D\) for \(D>d\) with \(\log D=d^{o(1)}\).
For (4) of [the integral congruence](../claims/Yin_C_G0345_v999.md#congruence), bounded measure would supply exactly that presentation on a subsequence by [the two-sided estimate and (10)](../claims/Yin_C_G0345_v999.md#boundary).
Consequently this construction fails in that range even with arbitrary auxiliary factors.
This specifically covers the proposed \(D=2d+1\).
Check what can be proved about the individual roots of auxiliary factors when the modulus restriction is dropped.
Separately, test whether bounded average source height suffices for the inverse estimate on primitive pullbacks.
Such a result could treat powers of order \(d/\mu\) in the return problem.

2026-12-27T17:24 UTC.
For a bounded [joint height with an actual pole](../claims/Yin_C_G0345_v999.md#statement), even after cancellation there must be \(\asymp d/\mu\) other poles of comparable height, with only boundedly many in any one translate of a group of bounded rank.
This excludes the [periodic lifts](../claims/Yin_C_G0345_v999.md#period) and arbitrary combinations of powers, radicals and torsion translates of the original conjugates in that construction.
The proof is independent of ND26.
Test new poles against the prescribed residue, including when their heights are not separated from the original one.
A restriction on the degree of the auxiliary polynomial alone would miss the proposed unrestricted construction.

2026-12-27T17:17 UTC.
The [single-factor comparison](../claims/Yin_C_G0345_v997.md#statement) proves the same limiting height times width for each nontorsion factor on the indicated monomial sections of a fixed rationally irreducible equation.
It also gives the radial limit for every such choice.
It allows vanishing degree shares.
This makes it possible to test which other poles must accompany the specified pole of a rational function.

For [the cubic congruence](../claims/Yin_C_G0345_v998.md#statement), fixing the two endpoint coefficients and excluding closed-disc zeros is possible over the rationals in all sufficiently large degrees at each admissible input.
The cost after clearing the denominator diverges as the common exponent grows.
The interpolation using the derivative of the higher minimum violates the reciprocal identity and also has divergent cost in the indicated range.
Defer both constructions for bounded cost.

For a new test let \(P\) be a strict record, \(d=2g\), \(W=zP'-gP\).
Choose an integral reciprocal auxiliary polynomial \(H\) not divisible by \(P\), an integer \(D\ge g\) and a skew reciprocal \(Y\) of the same grade as \(H\).
The proposal from a strategy delegate asks for \(PY\equiv HW\bmod D\) and bounded \(m(H+Y/D)\).
At a root \(\alpha\) of \(P\) the resulting rational function \((HW-PY)/(DPH)\) has residue \(\alpha/D\).
Test the actual poles after cancellation, the degree needed in reduction modulo primes and the rational relation forced by this residue.
Admissible lifts can exist with no known bound on their measure.
An alternative test is whether the radial information of an individual orbit separates the contributions of different face factors.

2026-12-27T15:23 UTC.
For a [full primitive output of bounded measure per root](../claims/Yin_C_G0345_v993.md#statement), bounded total source measure suffices to obtain an integer presentation of bounded coefficient length.
A second conclusion allows a translation of the labels in the more general normalized problem.
The [quantitative comparison](../claims/Yin_C_G0345_v995.md#statement) for primitive outputs allows arbitrary decay of the absolute source height.
It compares the normalized output measure with the joint height of the reduced pair up to a growing threshold.

On a shrinking strict record take \(q\to\infty\) with \(q\mu=o(d)\) and write \(P_i\) for the minimum of the \(i\)-th power of a root.
The [count of short expressions](../claims/Yin_C_G0345_v994.md#statement) and the [identification of the image](../claims/Yin_C_G0345_v996.md#orientation) give a [bound in terms of the other factors](../claims/Yin_C_G0345_v996.md#statement).
For \(1\le j<q\), select one copy of \(P_q\) in the primitive pullback of \(P_j\).
If all remaining factors together cost at most \(Hd\) for fixed \(H\), the possible \(j\) number at most
\[
             O_H\left((1+\log q)^{\lfloor H/\log\vartheta\rfloor}\right),
                 \qquad \vartheta^3-\vartheta-1=0,\quad\vartheta>1 .
\]
There are none for \(H<\log\vartheta\).
For a growing common divisor the cost divided by \(d\) tends to infinity.
This applies to [the adjacent levels](../claims/Yin_C_G0345_v996.md#adjacent) even when the map has arbitrary degree.
Test the required upper construction at \(q=3j\) through one integral polynomial in a specified congruence class.
For coprime exponents, test what forces a particular nontorsion factor to receive a fixed fraction of the full measure.
The proposed [factorization theorem](../audits/literature/ND26/readme.md#overview) would restrict this problem further if verified.

2026-12-27T14:27 UTC.
Reopen for a question about an individual factor on every hypothetical shrinking record.
Let \(\alpha\) be a root of a degree \(d\) record of measure \(\mu\), write \(P_i\) for the minimum of \(\alpha^i\), and take \(q\to\infty\) with \(q\mu=O(1)\).
For which \(1\le j<q\) can the [primitive pullback](../claims/Yin_C_G0345_v919.md#pullback) of \(P_j\) under a rational function have \(P_q\) as one factor with all remaining factors of combined measure \(O(d)\)?
Allow unbounded degrees of the maps.
Test whether this budget implies the existence of a presentation by two integer polynomials of bounded coefficient length.
A separate step would use the [selection theorem](../claims/Yin_C_G0345_v920.md#selection) and the [length bound for powers](../claims/Yin_C_G0345_v208.md#statement) to restrict the exponents.
An obstruction to these returns would leave the original gap open without an independent way to force them.

2026-12-27T13:51 UTC.
The [new theorem for many values](../claims/Yin_C_G0345_v991.md#statement) removes both restrictions on the generators for the complete substitution.
For coprime \(U,V\in\mathbb Z[z]\) with \(U(0)=1\) and \(b=\operatorname{ord}_0 V\ge1\) finite, take a monic integral source \(S\) of degree \(N\) with \(n\) distinct roots.
For absolute \(c>0\) and sufficiently large \(n\), the total measure of \(V^NS(U/V)\) is at least \(cn\), unless
\[
           V=\pm z^b,\qquad U=1+az^b+s z^{2b},
                 \qquad a\in\mathbb Z,\quad s\in\{-1,0,1\}.
\]
The constants are unspecified.
Each [exceptional type](../claims/Yin_C_G0345_v991.md#scope) permits zero measure at arbitrarily large \(n\), and the usual trace substitution is among them.
The [representation by two values](../claims/Yin_C_G0345_v953.md#rotations) still includes every hypothetical shrinking record.
For a proposed individual factor of small measure outside the exceptions the other factors would have to carry at least \(cn\) less that small measure.

The [explicit integral family](../claims/Yin_C_G0345_v992.md#statement) has a pole of negligible relative order, unbounded minimum joint height and preservation of degree under every positive power.
Its [total measure grows](../claims/Yin_C_G0345_v992.md#limits) even for a fixed source degree and the complete output is irreducible.
No fixed window is reached.
Pause this construction route.
Return with a new mechanism in the bounded number of values or exceptional cases that imposes an additional quantitative restriction on the original records, or with an estimate on a specific factor that accounts for the complete cofactor.

2026-12-27T12:59 UTC.
A strategy delegate proposed the following test after the [rational trace restriction](../claims/Yin_C_G0345_v953.md#trace).
Take \(x=z^{2L}\) with \(L\) a growing power of two.
Use powers of \(1+x\) and \(1+x+x^2+x^3+x^4\) in the two generators and relatively prime factors in \(z\) of smaller degree.
Make the degrees of the generators differ by one and retain a factor \(z\) in the denominator.
Check the order of the pole, the infimum of the joint height under integral changes of basis and irreducibility of the complete substitution using a shifted Eisenstein condition.
Measure the entire polynomial and test whether a large [prediction cost](../claims/Yin_C_G0933_v181.md#linear) can coexist with bounded or vanishing total measure.

In parallel test a proposed argument for many distinct source values by comparing three fibers in an annulus and then using the discriminant of the source.
The two tests have different quantifiers.
Growth of the measure on the explicit family would exclude that family alone.
An exclusion for many distinct values must have uniform constants independent of both degrees and all coefficient heights.
Neither test can charge an individual factor by the cost of the complete output without controlling the other factors.
Keep the earlier templates deferred.

<a id="unexcluded-corridors"></a>
## Candidate constructions and the condition for returning to type IV

2026-12-26T03:43 UTC.
The [monic composition theorem](../claims/Yin_C_G0345_v952.md#statement) forces a power substitution on all sufficiently small positive complete lifts with at least two distinct source values.
The [rational extension](../claims/Yin_C_G0345_v953.md#trace) gives the same conclusion for \(A/B\) when the order of the pole at infinity is at least a fixed positive fraction of the degree.
It also suffices to bound the joint height after some integral change with nonzero determinant.
The [disjoint factor version](../claims/Yin_C_G0345_v953.md#disjoint) covers a bounded number of Galois-permuted factors with a long common initial expansion, even without a pencil.

Conversely, [four rotations](../claims/Yin_C_G0345_v953.md#rotations) encode any hypothetical shrinking record into two source values.
Both controls necessarily fail there.
The test supplies no construction of the record itself.
The [sharp real segment bound](../claims/Yin_C_G0936_v1.md#segment) and [alternating sign test](../claims/Yin_C_G0936_v1.md#signs) also exclude the proposed small-column certificate for rounding a trace polynomial with one exterior root.
They leave discrete choices open.
I am deferring this direction until an independent construction satisfies the stated remaining requirements.
Keep the [interlacing case](../claims/Yin_C_G0345_v122.md#statement) within its pole and sign restrictions.
Earlier generation tests below remain subject to the same requirement of paying for the chosen factor.

<a id="binary-window"></a>
### A reciprocal lift with one binary residue orbit

2026-12-20 UTC.
For the [window test in S22](Yin_S_G0022.md#next-step), [C147 v230](../claims/Yin_C_G0147_v230.md#statement) constructs \(F=A^b+2^{b-2}C\) with all positive powers preserving degree and with every dyadic preimage doubling degree at each step.
The [two-sided determinant](../claims/Yin_C_G0147_v230.md#multiplicities) forces a growing pair cost as the odd multiplicity \(b\) increases.
To challenge the bound on the enlarged class, one must also keep \(1\le m(F)<2\).
A candidate then needs \(\log d\ge(3/(8\log2)-o(1))b(\log b)^2\) by [the discriminant estimate](../claims/Yin_C_G0147_v230.md#deficit).
Exclude [pure powers](../claims/Yin_C_G0147_v230.md#pure-powers), including the central monomial.
Test a different perturbation only with a reason for cancellation in the circle mean at that degree scale.
Even a successful window example would not give positive measures tending to zero.

<a id="one-level"></a>
### Separating the unrestricted and prime-restricted costs

2026-12-20 UTC.
The [family of C147 v245](../claims/Yin_C_G0147_v245.md#example) and the [first entry of v247](../claims/Yin_C_G0147_v247.md#statement) both have bounded unrestricted cost and bounded individual normalized resultants.
Yet requiring an invertible cofactor at two costs \(\log d-2\log\log d+O(1)\) with the maximum of the two charges.
Both families preserve degree at every positive power.
The former admits no same-degree dyadic preimage and the latter admits [exactly one level](../claims/Yin_C_G0147_v247.md#limits).
Their estimates hold for the actual integral polynomials.
They rule out the proposed uniform bound at two under these weakened hypotheses and leave the unrestricted price question in the binary lift open.
Require an increasing number of same-degree levels or a mechanism using record minimality before extrapolating from these families to the original input.

The [one-level family of C147 v250](../claims/Yin_C_G0147_v250.md#statement) separates even the individual complex interpolation tests from the actual restricted cost.
At fixed \(x>1\) the unrestricted price and the supremum of the initial interpolation prices over forbidden factors stay bounded.
Excluding \(X-1\) alone costs \(\tfrac29\log d+O_x(1)\), the full price at two.
The [allowed cyclotomic factors](../claims/Yin_C_G0147_v250.md#multiplicities) account for this increase through their mixed resultants.
Test the coupled equations of [S22](Yin_S_G0022.md#forced-degree) on a long chain before drawing a conclusion for records.

The [dyadic cyclotomic family of C147 v257](../claims/Yin_C_G0147_v257.md#family) has arbitrarily long chains of equalities in the maximizing tests.
The displayed contact factors are cyclotomic, and their degrees may drop under squaring.
[Exact equalities near the optimum](../claims/Yin_C_G0147_v257.md#approximation) can even be imposed on any fixed finite list of other irreducibles with circle roots.
In the long same-degree case retain the [loss near their roots](../claims/Yin_C_G0147_v257.md#statement) and [uniqueness at the exact optimum](Yin_S_G0022.md#unique-test).

<a id="prescribed-factor"></a>
### A prescribed factor and two roots outside the disk

2026-12-16 UTC.
Under the [macro-strategic tightening](Yin_S_G0001.md#adaptive-allocation), S19 eliminates further sprawl across closed templates (Type IV rays in [C901v616](../claims/Yin_C_G0901_v616.md#statement), whole-polynomial aligned theta truncations and arbitrary cyclotomic-quotient continuations in [C345v926](../claims/Yin_C_G0345_v926.md#theta)--[C345v927](../claims/Yin_C_G0345_v927.md#theta), fixed-shift nonreciprocal sparse shifts in [C345v946](../claims/Yin_C_G0345_v946.md#proof)--[C345v947](../claims/Yin_C_G0345_v947.md#schinzel), sublinear-nontorsion-degree quotients in [C345v950](../claims/Yin_C_G0345_v950.md#factors), and unsigned square-root phase error sums in [C345v951](../claims/Yin_C_G0345_v951.md#sign-test)).
Active refutation effort in S19 is confined to two sharp probes:
1. **Isolated irreducible reciprocal factors with large-nontorsion-measure cofactors and polar-derivative directions:**
   Combine the uniform exterior-measure polar-derivative bound and single-factor Hermitian criterion of [C934v22](../claims/Yin_C_G0934_v22.md#statement) (controlling cofactor denominators on strict records beyond the septic degree-ten example of [C934v22](../claims/Yin_C_G0934_v22.md#septic)) with the large-discriminant-deficit (\(\Delta_F>0\)) thin-annulus falsification probe of [S22](Yin_S_G0022.md#next-step) ([C147v225](../claims/Yin_C_G0147_v225.md#criterion), [C147v228](../claims/Yin_C_G0147_v228.md#multiplicity)).
2. **Varying-input two-crossing integer unit quotients ([C345v938](../claims/Yin_C_G0345_v938.md#scope), [C345v950](../claims/Yin_C_G0345_v950.md#factors), [C345v951](../claims/Yin_C_G0345_v951.md#signed)):**
   Restrict directly to varying inputs where at most two nontorsion factors carry more than \(1/30\) of the quotient degree and test joint crossing-sign compatibility with integral coefficients using signed local phase discrepancies.

2026-12-15T15:48 UTC.
On the nontorsion part, [the linear phases](../claims/Yin_C_G0345_v951.md#linear) are equidistributed in the stated ranges.
The [two square-root estimates](../claims/Yin_C_G0345_v951.md#sign-test) exclude direct transfer by summing absolute errors.
Stop that transfer.
Any use of those tests to bound the actual nonlinear phases must exploit [the signs of the local discrepancies](../claims/Yin_C_G0345_v951.md#signed) or a different joint mechanism.

2026-12-15T15:22 UTC.
The [torsion contribution to the sign excess](../claims/Yin_C_G0345_v950.md#balance) is negligible on each fixed arc, even with an unbounded sublinear initial defect.
Consequently [at most two nontorsion factors](../claims/Yin_C_G0345_v950.md#factors) must account for more than \(1/30\) of the quotient degree in the limit.
The reciprocal resultant then has a noncyclotomic irreducible factor of degree proportional to \(d\) preserving its degree under every power.
Keep the moving sign test on those factors.
Curtail attempts to obtain a supply in this regime by taking the total nontorsion degree sublinear.
The case of a positive limiting initial defect remains separate.

2026-12-15T15:07 UTC.
For a [sublinear initial defect](../claims/Yin_C_G0345_v948.md#statement), use the [positive integral in the residue identity](../claims/Yin_C_G0345_v948.md#moments) and the [two size estimates](../claims/Yin_C_G0345_v948.md#weights).
They force a strict excess of one sign near the upper endpoint, where the minimum angular density of the quotient occurs.
The [moving frequencies for torsion nodes](../claims/Yin_C_G0345_v949.md#statement) have a joint law involving the angular density, even when the lower frequency grows arbitrarily slowly.
Investigate the distribution of the remaining nodes under the same high angular frequency and the exact integer restriction.

For a fixed shifted input \(H\), the [even constant term](../claims/Yin_C_G0345_v946.md#proof) precludes infinitely many shifts carrying an exterior unit factor.
With odd constant term, use [divisibility in the integral quotient](../claims/Yin_C_G0345_v946.md#divisibility) and the [simultaneous degree ratios](../claims/Yin_C_G0345_v946.md#density).
An infinite supply would [contradict a rational specialization conjecture](../claims/Yin_C_G0345_v947.md#schinzel) for a particular quadratic eliminant.
The reciprocal specialization remains open.
Curtail general sparse irreducibility searches based on the nonreciprocal part.
For the original construction prioritize the varying inputs, since [the fixed exterior limits](../claims/Yin_C_G0345_v946.md#scope) are positive.

2026-12-15T13:49 UTC.
Investigate the [integer supply in C345 v938](../claims/Yin_C_G0345_v938.md#scope).
The [resultant and winding calculation](../claims/Yin_C_G0345_v938.md#inputs) removes a factor of growing positive logarithmic measure.
A supply with both exterior parameters tending to zero would retain a unit quotient giving positive total logarithmic measures tending to zero.
The [two crossing tests](../claims/Yin_C_G0345_v938.md#crossings) involve the same integer perturbation.
The real perturbations in [the comparison](../claims/Yin_C_G0345_v938.md#real) do not meet that requirement.
For the source precedents distinguish [the winding convention](../audits/literature/Ked24/Yin_U001.md#phase) and [the equal-index transform](../audits/literature/Ked26/Yin_U001.md#ked26-u001).
Do not infer recurrence of the exterior unit roots from [Ked26, Lemma 3.11(a)](../audits/literature/Ked26/Yin_U002.md#example).

The [common spectral gap for shifted words](../claims/Yin_C_G0345_v939.md#arc) gives a first period in the central interval.
The [bounds on both ends](../claims/Yin_C_G0345_v940.md#ends) enlarge this interval, and [the Fourier test](../claims/Yin_C_G0345_v941.md#endpoints) leaves fourteen possible least periods.
For a fixed quotient \(U\), [the evaluation at \(1/5\)](../claims/Yin_C_G0345_v942.md#value) and agreement on the period permit [recovery from the first \(\lceil\alpha d\rceil\) signs](../claims/Yin_C_G0345_v942.md#recovery) on the shrinking tail whenever \(2-\sqrt2<\alpha<1\).
These reductions give no bound on the number of possible quotients.
Prioritize joint compatibility of the crossing signs and integral coefficients, including the alternating central word.

The [individual Fourier coefficients of the periodic word](../claims/Yin_C_G0345_v941.md#endpoints) link its least period to the last disagreement on the left.
Even at the widest allowed range the least period must divide \(14,36,48\) or \(60\).
The [fourteen possible periods](../claims/Yin_C_G0345_v941.md#statement) describe only the frequency restriction.
For the shift calculation, keep [v943](../claims/Yin_C_G0345_v943.md#statement) as an earlier candidate with the [source qualification of R1886](../audits/reviews/Yin_R_G1886_v1.md#finding).
Its transitivity citation does not supply the stated theorem.
The [strengthened calculation](../claims/Yin_C_G0345_v945.md#repetition) uses an explicit monic unit equation.

2026-12-15T14:13 UTC.
The [two orientation conditions](../claims/Yin_C_G0345_v944.md#statement) force both [a positive proportion of odd gaps](../claims/Yin_C_G0345_v944.md#changes) and a [strict quadratic-form comparison](../claims/Yin_C_G0345_v944.md#forms).
Test them together, preserving the two exterior roots in the constraints.
The [strengthened shift theorem](../claims/Yin_C_G0345_v945.md#statement) shows that the exterior parameters move strictly and that [shifting both inputs](../claims/Yin_C_G0345_v945.md#division) never preserves the prescribed divisibility at a positive index.
For any fixed input in the theorem the minimum degree of the nonunit factors grows.
Test whether other growing factors can carry all the nonunit cost while a monic unit factor retains an exterior root.
The original existence question still allows the input polynomial to vary.

2026-12-15T10:27 UTC.
The [signed matching estimate](../claims/Yin_C_G0345_v937.md#matching) gives a uniform gap for a whole reduced difference whenever the matching parameter grows at most polynomially in \(1+H\).
For a shrinking family the [remaining integral](../claims/Yin_C_G0345_v937.md#windows) must come from gaps with many short changes of sign at both ends.
It is necessary to control their frequency and strength together.
The [example at one gap](../claims/Yin_C_G0345_v936.md#limits) precludes the stated universal sublinear estimate there, while its contribution to the whole integral vanishes.
The [empty-interval example](../claims/Yin_C_G0345_v937.md#empty) also rules out improving the inverse-mean order to little-oh for all order lists.
Keep the [cubic tail estimate](../claims/Yin_C_G0345_v935.md#statement) for large counts separate from the estimate for holes.

2026-12-15T09:35 UTC.
The [gap for a union of primitive orders](../claims/Yin_C_G0345_v934.md#statement) uses the smaller of three parameters, with no bound on the full least common multiple.
They are [the largest pairwise least common multiple divided by the pole count, the inverse fraction of the largest orbit and the maximum number of orders in a dyadic interval](../claims/Yin_C_G0345_v934.md#orders).
If any is bounded by a fixed power of one plus the mean positive logarithm of the quotient, the entire reduced difference has a uniform gap.
The [slit argument](../claims/Yin_C_G0345_v934.md#slit) permits the [unbounded second gap moment](../claims/Yin_C_G0345_v934.md#second-moment) that occurs even for a full interval of orders.
For further construction tests require all three parameters to escape such bounds together, or separate a target factor from its nontorsion complement.


2026-12-15T09:02 UTC.
Exclude shrinking whole differences of [aligned cyclotomic products](../claims/Yin_C_G0345_v933.md#statement) whose surviving roots occupy a fixed positive proportion of one grid after common factors are removed.
The [complete coset](../claims/Yin_C_G0345_v932.md#grid) argument estimates the logarithmic derivative by a direct product.
For arbitrary unions of complete orders, [empty interval probabilities](../claims/Yin_C_G0345_v933.md#tail) and [sampling across complementary arcs](../claims/Yin_C_G0345_v933.md#sampling) suffice even when [every available coset](../claims/Yin_C_G0345_v933.md#example) has vanishing relative size.
Retain tests on sparse sets of orders and on individual factors only with separate control of the nontorsion complement.


2026-12-15T07:40 UTC.
The [optimal residual cost](../claims/Yin_C_G0933_v7.md#statement) at degree below the original minimum includes both the finite valuation variation and the archimedean variation about a median.
Requiring [a common multiplier for a fixed number of quotients](../claims/Yin_C_G0933_v7.md#high) still permits the corresponding optimal cost up to the stated error.
Suspend using these degree restrictions alone to force a contradiction for an arbitrary unit.
A new construction would need a further constraint on the residual polynomials or a different relation.

2026-12-15T07:19 UTC.
Stop testing the [aligned parent with a shrinking arc](../claims/Yin_C_G0345_v901.md#construction) as a source of small factors.
The [orbit calculation](../claims/Yin_C_G0345_v928.md#statement) gives \(m(Q)/\deg Q\sim1/(2n^{41})\) for each nontorsion irreducible factor.
The [independent moving-curve calculation](../claims/Yin_C_G0345_v929.md#statement) improves the relative error, proves simplicity and bounds the degree of the entire cyclotomic divisor.
The [contact calculation](../claims/Yin_C_G0345_v931.md#statement) gives actual circle roots and separates the rational powers of roots within and across parents without a higher \(abc\) input.
None of these statements alone controls the least nontorsion degree.

The new [largest-order argument](../claims/Yin_C_G0933_v3.md#aligned) gives \(\deg Q\gg_\epsilon n^{60-\epsilon}\) and \(m(Q)\gg_\epsilon n^{19-\epsilon}\) for each \(\epsilon>0\).
It uses [simple primitive divisors at every sufficiently large order](../claims/Yin_C_G0933_v2.md#statement), relying on [the accepted equal-field theorem](../audits/literature/Ope26u/Yin_U001.md#evidence).
The [single fast power comparison](../claims/Yin_C_G0345_v930.md#application) also gives the measure exclusion since the [unit triple](../audits/literature/Ope26u/Yin_U001.md#normalization) with \(\varepsilon=1\) supplies (3) there.

For a new parent formed from two cyclotomic products, cancel the common factors before selecting the largest order.
If that order exceeds the proposed degree to a fixed power greater than one, [the unit relation is impossible](../claims/Yin_C_G0933_v3.md#maximal).
With additional factors \(F,G\), compare their actual lengths and degrees with [the variation inequality](../claims/Yin_C_G0933_v3.md#statement).
Keep the first two construction questions open outside those exclusions.

2026-12-15T06:04 UTC.
Exclude the [two aligned truncations of the theta product](../claims/Yin_C_G0345_v926.md#theta) and the [continuations with the specified initial agreement](../claims/Yin_C_G0345_v927.md#theta) as sources of bounded total measure for the whole polynomial.
The first calculation gives growth of order \((\log n)^2\).
In the second, even a fixed sufficiently long multiple of the last progression exponent forces growth with no restriction on the eventual degree.
This leaves changes within the required coefficient range, or the extraction of an irreducible factor with a large nontorsion complement.

1. **Growing-width irreducible perturbations of multiscale cyclotomic products:**
   Allow both the perturbation exponent span and the number of active prime conductors to grow with \(d\) (escaping the bounded-width derivative control of [C345v900](../claims/Yin_C_G0345_v900.md#arithmetic) and the two-class / order-\(\ge 5\) rigidity of [C345v903](../claims/Yin_C_G0345_v903.md#consequences), [C345v910](../claims/Yin_C_G0345_v910.md#statement)), testing whether arc fluctuations of [C905v7](../claims/Yin_C_G0905_v7.md#cost) can be held inside a fixed measure window \(m(Q)\in[u,2u)\) while \(\|\log|Q|\|_{L^1(S^1)}\) or \(h(Q(\zeta_{2n}))\) grows.
2. **Individual irreducible reciprocal factors with large-nontorsion-measure cofactors ([C913v1](../claims/Yin_C_G0913_v1.md#cofactor-price)):**
   In [C147v199](../claims/Yin_C_G0147_v199.md#returns), boundedness of \(L_Q\) relied on the complement of the Salem factor being purely cyclotomic.
   Construct integer parents \(A(z)=Q(z)R(z)\in\mathbb Z[z]\) of controlled sparse or interlaced shape whose cofactor \(R(z)\) carries growing nontorsion Mahler measure while the isolated irreducible reciprocal factor \(Q(z)\) stays in \(m(Q)\in[u,2u)\) (or shrinks toward \(0\)), and test whether division by \(R(z)\) breaks the pair-height bound on \(Q\) alone.
3. **Type IV with growing radii.**
   The [necessary escape](../claims/Yin_C_G0147_v200.md#radii) for shrinking outputs remains valid.
   But [both irreducibilities and the escape asymptote](../claims/Yin_C_G0901_v616.md#statement) hold along integral rays over every fixed Salem number.
   Even a prescribed lower bound on the radii can be met separately for each target without changing its polynomial or its boundary logarithm.
   Suspend this selection test.
   A [bound on the least cost](../claims/Yin_C_G0901_v616.md#consequence) or a construction that varies the Salem output independently could justify another test.

For any proposed factorization, account for the Mahler measure left after removing the full cyclotomic part.
A bound for a parent with a large nontorsion cofactor needs an argument isolating the designated irreducible factor.
A uniform bound confined to the sampled constructions cannot be used for [S8](Yin_S_G0008.md#signed-frobenius) without a reduction to them.
