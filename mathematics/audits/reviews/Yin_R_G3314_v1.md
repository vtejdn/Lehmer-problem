---
author: Yin
---

# The signed cost of a cyclotomic correction for every prime above the degree

## Finding

I found no mathematical gap in the full [statement and proof of C1028 v7](../../claims/Yin_C_G1028_v7.md#statement) at the source evidence levels specified below.
For one absolute choice of $\mu_0>0$ the lower bound $I(E/(pC))\ge \frac18\log\log\log d-C_0$ holds with an absolute $C_0$ for every admissible prime $p>d$, including arbitrary auxiliary multiplicities and Laurent span.
The application to shrinking monic strict records follows.
The proof gives a necessary cost for corrections satisfying the congruence and leaves the unrestricted Mahler measure problem open.

I completed this intermediate proof review for Sheng Yin at 2027-01-01T12:44 UTC.
I was the delegated Codex reviewer in a fresh isolated context and took no part in proof development or repair.
I received the fixed input, objective, requested checks and startup facts without development dialogue, drafts or author defenses.
I first formed my findings from the candidate and the mathematical bodies of its inputs with assessment histories withheld.
I then compared the relevant decisions, fixed review findings, bindings and source evidence, including the norm calculation following the history in C231 v1.
I checked the entire working file at SHA-256 `4F127CE7382F3A5CD1C6370C7A2DFEBB554B110E5DA4313BB802463F47238F5C`.
This review makes no Claim adoption or Task decision.

### Normalizations and the hypothetical deficit

Den09 gives probability arclength and natural logarithms.
For the polynomial $F$ left after removing central zeros, Hay59 (1.2) adds the interior corrections to $\log|F(0)|$ and gives the total root formula including the leading coefficient.
The centered formula and boundary argument suffice despite the electronic display issue in Hay59.
Finite orders of zeros and poles give integrable logarithmic singularities even with repetitions.
The cost uses the modulus of the whole signed expression.

For a finite place above $l$ with local degree $ef$, one step in the order contributes $ef(\log l)/e=\log N\mathfrak p$ before division by the field degree.
Thus the two heights of $z$ and $1/z$ bound the radical by $2h_{\rm abs}(z)$, and the infinite part for $1/z$ bounds the mean negative logarithm.
Applying the product formula to $1/(z-1)$ leaves precisely the excess finite orders and the infinite negative parts in C901 v624 (7).
Discarding those nonnegative finite terms gives (2) with the full discriminant term.
Each embedding has the same number of extensions by separability, so one may enlarge fields for complex averages while computing each radical and discriminant in the indicated field.

The coefficient bound $\binom bj e$ gives a finite list through degree ten and fixes $\mu_0$ before any sequence or prime is chosen.
The triple logarithm is defined for $d\ge3$.
Choosing a sequence on which the deficit tends to infinity forces $d\to\infty$ and $e^{8I_0}/\log D\to0$.
In C1028 v5 (1) the arguments are $D,1+\log(1+x),I_0$, with $D=\log d$ and $x=\log p$.
The first term is $D^{o(1)}$, so the second forces $1+\log(1+x)\gg D/\sqrt{\log D}$ and eventually $\log x\ge\sqrt D$.
This uses the finite estimate without any fixed positive saving in the coefficient $1/8$.

I checked the inputs for that estimate.
The original pole class is simple and disjoint from the cyclotomic zeros, so C1028 v1 (3) bounds the reciprocal of $\mu$ in terms of the same original $H$.
In v5 the unreduced denominator supplies both the multiple and the differences giving the cover, since every reduced root gives a pole when its multiplicity is below $p$.
The rational relation argument applies to a minimal block even with repeated root values.
Removing powers of $p$ preserves the covered orders.
The two exceptions to v4's multiplicity test each cost at most $\exp(O(k^2))$ in $D$.
Otherwise one group contains at least $d/s^2$ points in v5 notation.
Approximation of its generators works for differences in the doubled box, and the power degree condition makes the exceptional subsum proper when the subgroup order exceeds the width parameter.
The determinant is divisible by one factor of $p$ for each distinct root counted on the exceptional cosets.
This leaves the term linear in $k(1+\log(1+x))$ after absorbing the logarithms in v5.

### The two rows and their span

Reduction gives the required rational identity since both denominators survive modulo $p$.
Reciprocity and irreducibility give even degree, inverse pairing and (5).
The circle comparison of v3 gives $H\le I_0+1+\log 3$, so $k^2=o(\log D)$.
At precision $1/2$ the same multiplier and common substitution in v3 retain both coefficient lists and the box before division.
The order cutoff permits a common shift on each combined block with the leading derivative identity preserved.
The restored numerator satisfies $pY_*(\gamma)=\gamma P'(\gamma)C_*(\gamma)$ with $C_*(\gamma)\ne0$, giving residue $\gamma/p$.

A further common shift preserves the quotient and the translated box.
In the parameter $X=\gamma e^t$ the ratio of leading Taylor coefficients is $l\partial^{l-1}U_*(\gamma)/\partial^lV_*(\gamma)=1/p$, also for $l=1$.
Vandermonde invertibility gives $l<s$ for the denominator's distinct exponents.
Discarding zero derivative terms leaves two nonzero row values, so a partition into minimal zero sums must have a mixed member.
Minimality with separate labels at coincident exponents makes every nonempty one-row selection and every proper nonempty prefix of that member nonzero throughout the orbit.
The length loss after removing the factor $p$ is at most $lN^l$.
Integrality of the original compressed rows gives $q\le q_0=\exp(O(k^2))=D^{o(1)}$, and $D\le(\log x)^2$ gives $J=x^{o(1)}$ even when $x$ grows arbitrarily fast.

The norm of $B(\alpha)=pA(\alpha)$ has absolute value at least $p^d$.
Shifting $B$ to start at zero gives the upper bound $\exp(dJ+W\mu)$.
Across a gap $u<v$, the prefix at nonnegative log radii and the opposite suffix at negative ones give logarithmic norm at most $d(x+J)-(v-u)\mu$.
Integrality and nonvanishing prove (9) after summing, including when a cut has several labels at an endpoint.
In particular $x/2\le Wh\le 2qx$ eventually.

### The first estimate and the changing fields

The half-open cubes give one denominator $T$ for every exponent of the shifted $A$, including zero.
The bound $\log T\ll q\log D=D^{o(1)}$ gives $T=x^{o(1)}$.
Since $\eta^{-1}=D^{2a_*+5}=x^{o(1)}$ and $W\ge x/2$, rounding $W/T$ costs at most $T/2=o(\eta W/T)$ in each residual exponent.
The terms with $b_i=0$ form a nonempty subsum at $\alpha$, so $G(0)\ne0$ even if some exponents coalesce.
Also $G(\alpha^M)=F(\alpha)\ne0$.

Every power of the unit with integer exponent is integral.
The bound on the logarithm of the coefficient sum has mean at most $J+4\eta Wh/T=H_1$ because the mean absolute log radius is $2h$.
At finite places multiplicativity of the Gauss norm follows by normalization and nonzero reduction, and the integral coefficients give an upper bound of one.
At infinity Jensen bounds the product including the leading modulus by the coefficient sum.
The leading coefficient cancels over all places, giving $\sum_\zeta h_{\rm abs}(\zeta)\le H_1$ with multiplicities and with no extra degree factor.
The same nonnegative upper bound controls $h_{\rm abs}(G(0))$.
For constant $G$ the product is empty and this last bound suffices.

In C944 v5 (5) the local span of a basis is contained in the fractional ideal generated by its entries.
The trace determinant acquires the square of the norm of a local generator and the square of an integral index.
The latter gives the lower inequality on norms, while Hadamard gives the upper inequality with $\log b$ after normalization.
The finite projective contribution is the negative log norm of the ideal divided by the absolute field degree.
The tower formula therefore gives (3) for the power basis, whose projective height is $(b-1)h_{\rm abs}(\xi)$ even for nonintegral $\xi$.

Every $z_\zeta$ is nonzero and different from one.
Factoring in the splitting field and averaging the negative parts term by term gives exactly the individual means over $K_\zeta$.
In these fields the unit power contributes no finite support.
Since $TM\le 2W$ and $[K_\zeta:K]\le T$, the summed heights cost at most $2Wh+H_1$, the radical sum at most $2H_1$, and the discriminants at most $T(D+2\mu+\log T)+2TH_1$.
In particular the height part of the discriminant sum uses $T\sum_\zeta h_{\rm abs}(\zeta)$ only once.

With $r=\lceil D\rceil$ the scaled height costs $O(qx/D)=o(x)$ apart from the $H_1$ terms.
The remaining field contribution independent of $H_1$ is $x^{o(1)}$.
All the $H_1$ terms are dominated up to constants by $D^{a_*}TH_1\le x^{o(1)}+8D^{-a_*-5}qx=o(x)$.
This proves (10).
Each root with $|t_\gamma|\le x/(4W)$ would cost at least $3x/4-J$ there.
Only $o(d)$ such roots occur, and inversion splits the rest equally.
The total positive log radius bounds the number with $t_\gamma>8h$ by $d/8$.
This gives (14) with room for both subsequent exclusions.

### A gap for both rows and the orbit of a pair

The offsets from both maxima use the same linear map on vectors of sup norm at most $2R_0$.
If every indicated even interval were occupied, maximal minors of a minimal dependent sublist would give a relation with coefficient sum at most $(n+1)(2nR_0)^n=D^{o(1)}$.
After applying $h\,w\cdot v$, the largest value with nonzero integer coefficient dominates all smaller contributions by the separation factor of at least $D^9$.
The open lower endpoint allows equality at $x/S^{10}$ in the retained terms and the closed upper endpoint gives a strict tail cutoff.
Since $n\ll k=o(\sqrt{\log D})$, even $10^{2n+1}\log D=D^{o(1)}=o(\log x)$.
Thus every possible choice has $D\le S\le x^{o(1)}$.
A count alone would allow $q=\lceil(\log D)^2\rceil$ and then $10^{2q+1}\log D$ grows faster than $D$, beyond the guarantee of (6).

Each leading subsum is nonzero by minimality and integral by the unit property.
Its height is bounded using the mean negative log radius $h$.
We have $H_2/\lambda=100qSJ/x+100q/S^9=o(1)$.
The inverse height bound removes only $o(d)$ roots per row, leaving at least $d/5$.
On this set the relative tail is bounded by $\exp(J-25\lambda/2+\lambda)\le e^{-10\lambda}$.
The exact relation gives (16) with the stated orientation.
The bounds on the retained factors imply $ut_\gamma=x+O(J+\lambda)$, hence $u>0$ and $x/16\le uh\le Wh$.

Rationality and nonvanishing make $Z$ equivariant on the full transitive orbit.
Every fiber has size $b$ and each conjugate of its product is a product over a fiber.
The product is an algebraic unit of degree at most $d/b$ and height at most $bh$, so its minimal polynomial has total measure at most $\mu$.
For $b\ge d/10$ the fixed cutoff forces height zero.
Equality of the two values of $Z$ bounds the height of each $(\gamma/\gamma')^u$ in that fiber by $4H_2$.
The product over $\gamma'$ has height exactly $buh$ by subadditivity in both directions with the height-zero factor.
This would give $uh\le4H_2=o(x)$, contradicting (17).
This step needs no strict minimality or decay rate for $\mu$.

At least $d^2/50$ ordered good pairs have distinct values and are automatically distinct and noninverse.
These last conditions and inequality of values are Galois invariant.
Averaging by orbit size selects an orbit with good fraction at least $1/50$, even if the chosen representative with first entry $\alpha$ is outside the good set.
Embeddings of $K_2$ are in bijection with that orbit by extension to the splitting field and generation by the pair.
Taking the ratio of two instances of (16) cancels $p$ and gives a lower bound $10\lambda-O(1)$ for the negative logarithm on this fraction.

### The second estimate and uniformity

The two adjunctions have relative degrees at most $d$, giving $\delta_{K_2}\le2D+4\mu$.
The quotient has height at most $2uh+4H_2$ and its nonunit primes lie in the union for the four retained factors, of total weight at most $8H_2$ in $K_2$.
For $r=\lceil S^2\rceil$, division by $x/(qS)$ gives $O(q^2/S+q/S^3)$ from the terms containing $x$.
This tends to zero, and $S^6J+S^{2a_*}D^{a_*}=x^{o(1)}$ is negligible relative to $\lambda=x^{1-o(1)}$.
This contradicts (18).
All constants, including $a_*$, are fixed before the deficit sequence.
The bounds hold for every allowed choice of approximant and empty interval, and the field estimates are uniform after the orbit choice.
Excluding a diverging deficit gives one absolute additive constant without an upper restriction on $p$.

### The asymmetric estimate and its evidence

I read ND26, Hexagon 2612.05226v1, §2, pp. 5–10 and checked the rendered parentheses in (2.1) and the algebraic closure on p. 7.
The place weights in Lemma 2.2 count a single finite step at each nonunit prime.
Rounding down at positive orders, up at negative orders and down at half the contact at one gives the stated losses, including row zero.
The lower bound $\sqrt d\,e^{-M}$ for the dual first minimum in the notation of ND26 U001 follows from the trace dual, ideal norms and the mean of the archimedean scales.
The Ban95 cube bounds give budget $1/4+2/4<1$ with the corrected direction of comparison.
The Euclidean covering radius is then at most $4d e^M\sqrt{\log(8d)/\pi}$.
Choose a prime of size $O(1+\log NI)$ coprime to the ideal norm $NI$.
Its least power reaching eight times the radius bound gives the approximation with logarithmic cost $O(h+1+\log d+\delta_F)$.
Ked07 at modulus one suffices at statement depth with ineffective constants.
This avoids reliance on the unchecked attribution of the sharper transference bound.

I compared the Ser26 U001 transcription with the two declarations and the relevant definitions at commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`.
The general number field instance supplies the small interpolants.
The range parameters $(n,s,b,y,\kappa,\Lambda)=(2,2,32,R,32^{18},0)$ impose $H\ge R^{32^{18}}((1+\log d)^{32^{18}}+\delta_F)$.
The full ring with unit modulus, two variables, the inverse of $u$, zero weights and two families give width $27\le32$.
The signed monomials meet the size bound for $Y=R^{32}$, and the nonzero multipliers have finitely supported log contributions.
The second family realizes $h(x)$ in ND26 notation.

For each cutoff the chain fixes the point and valuation sets before all tests.
At depth two the weights are $1,\ell$ and the ghost multiplier is $\lambda_0^\ell$.
The strip dimension exceeds the translation conditions already at $R=4$ and the difference grows with $R$.
For $\ell>(K+1)B$ the derivative commutes with Witt translation and the three lower bounds on the cleared exponents in Lemma 2.4 are nonnegative.
The identity $\partial^\ell=\partial_Z$ excludes a common factor of positive $Z$-degree since that degree is below $\ell$.
Elimination over the infinite coefficient field gives weights at most $2B^2\ell<Y^2\ell$ for the multipliers, including the constant case.
The first family clears all the auxiliary polynomials on $T_0$, so their simultaneous decay on $T_1$ bounds the eliminant by $e^{-t}$.
A first coordinate of modulus greater than one forces $t>0$ and a dominant term of modulus at least one.
Thus the second family clears the constant one on $T_1$, contradicting unitality of $\pi$.
For bounded $R$ or height below the threshold the elementary excess bound suffices.
Otherwise $H=Rh(x)$ works for all sufficiently large absolute $R$, and division of the mean inequality by $R/2$ gives the $R^3$ radical cost in (2) uniformly.

The ND26 PDF, ND26 U001, Ser26 U001 and R2334 hashes match those in R2337.
I checked the release identifiers, comparator configuration, reported results and relevant log entries against the retained evidence.
The release uses Lean 4.36.0 and Mathlib at `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.
The comparator permits `propext`, `Quot.sound` and `Classical.choice`.
The 287 challenge warnings concern placeholders on the challenge side.
Both Witt declarations are intermediate results outside the direct targets.
J218 traces references without type checking, and R2334 checked selected exported expressions and their paths.
The separate full paranoid log says “Lean default kernel” on line 3, so its mode rests on the report.
I accept this input subject to the reported build and checks, export fidelity, correspondence to that release and the checkers' trusted foundations.
I did not rebuild the project, repeat the export traversal, run kernels or independently reprove Witt vanishing.

### Fixed inputs and the record application

I checked the selected decisions and applicable bindings for C1028 v1, v3, v4 and v5.
Their mathematical bodies through the last prose line with one final LF match the working digests in their respective pairs of reviews.
The same comparison holds for C944 v5 in R2358 and C933 v35 in R1890.
I checked the current analytic denominator and entropy comparison of C147 v199 directly, including the Poisson majorant, Parseval and the comparison with discrete Gaussian weights.
The earlier digest in R1473 remains unmatched as reported in R3296.
The local proofs of the cuts and simultaneous approximation suffice, and the rational relation proof uses the divisibility argument checked through Evertse.
I retained the statement-level use of Vou96 Corollary 2 for individual nonzero nontorsion points of degree at least two, with the elementary linear case handled separately.
I did not audit Voutier's determinant proof or numerical choices, Mann's original proof or every transitive proof.
The later lifting and asymptotic coset results of v3 are unnecessary here.

At bounded degree the coefficient bound at total measure at most $\log 2$ gives finiteness including all leading coefficients.
On shrinking strict records the degrees therefore diverge, and strict decrease excludes a zero root and any factorization with a lower-degree positive competitor.
The end coefficients have modulus one eventually.
Smy71 applies below its strict multiplicative threshold and gives reciprocity with constant term one, with the constant-function endpoint excluded in its coefficient argument.
If $L=\mathbb Q(\alpha^j)$ were proper in $K$, the extensions of any embedding of $L$ would have equal modulus on $\alpha$.
For $\gamma=N_{K/L}\alpha$ this gives $\mu=[L:\mathbb Q(\gamma)]m(P_\gamma)$, so a lower-degree unit has positive total measure at most $\mu$.
Strict decrease excludes even equality.
Thus all positive powers retain degree and $\mu\le\mu_0$ eventually, independently of the corrections.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [The signed integral](../../claims/Yin_C_G1028_v7.md#statement) | I checked all hypotheses and the quantifiers in (1). |
| [Finding](#finding) | [Background](../../claims/Yin_C_G1028_v7.md#origin) | I distinguished the two earlier inputs from the motivation. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_G1028_v7.md#excess) | I checked the place weights, (2), (3) and extension counts. |
| [Finding](#finding) | [Deficit](../../claims/Yin_C_G1028_v7.md#scale) | I verified the fixed cutoff and the implication from (4) to (6). |
| [Finding](#finding) | [Mixed relation](../../claims/Yin_C_G1028_v7.md#rows) | I checked the joint box, residue, derivatives, labels and length in (7)–(8). |
| [Finding](#finding) | [Actual width](../../claims/Yin_C_G1028_v7.md#span) | I verified both norm inequalities in (9). |
| [Finding](#finding) | [One denominator](../../claims/Yin_C_G1028_v7.md#approximation) | I checked rounding and both nonzero evaluations of the auxiliary polynomial. |
| [Finding](#finding) | [Root sums](../../claims/Yin_C_G1028_v7.md#roots) | I checked (11)–(13) including multiplicities and nonintegral roots. |
| [Finding](#finding) | [First application](../../claims/Yin_C_G1028_v7.md#first) | I checked the individual fields, summed errors and exterior count in (14). |
| [Finding](#finding) | [Common gap](../../claims/Yin_C_G1028_v7.md#gap) | I checked the minor bound, separation, endpoints and (15). |
| [Finding](#finding) | [Leading terms](../../claims/Yin_C_G1028_v7.md#leading) | I checked both exceptional sets and the sign and size of the exponent in (16)–(17). |
| [Finding](#finding) | [Fiber size](../../claims/Yin_C_G1028_v7.md#fibers) | I checked the orbit product and the cutoff without strict minimality. |
| [Finding](#finding) | [Second application](../../claims/Yin_C_G1028_v7.md#second) | I checked (18), pair averaging, finite support and the uniform contradiction. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1028_v7.md#sources) | I checked the evidence limits, record application and need for the box in this argument. |
| [Finding](#finding) | [C1028 v5](../../claims/Yin_C_G1028_v5.md#statement) | I applied (1) with the original signed cost for every prime above the degree. |
| [Finding](#finding) | [Group cover](../../claims/Yin_C_G1028_v5.md#cover) | I checked the same denominator and the bound on each group order. |
| [Finding](#finding) | [Generators](../../claims/Yin_C_G1028_v5.md#generators) | I checked the modified coset bound and both size exceptions. |
| [Finding](#finding) | [Prime dependence](../../claims/Yin_C_G1028_v5.md#size) | I checked the term linear in the logarithmic prime parameter. |
| [Finding](#finding) | [C1028 v5 decision](../../claims/Yin_C_G1028_v5.md#decision-degree-and-prime-in-the-signed-cost) | I checked which finite estimate the decision accepts. |
| [Finding](#finding) | [C1028 v3](../../claims/Yin_C_G1028_v3.md#statement) | I checked the same prime, precision one half and joint span in (1)–(3). |
| [Finding](#finding) | [Original height](../../claims/Yin_C_G1028_v3.md#poles) | I checked the circle comparison and simple poles. |
| [Finding](#finding) | [Taylor coefficients](../../claims/Yin_C_G1028_v3.md#rows) | I checked the multiplier and the factor of the order in (9). |
| [Finding](#finding) | [Block identity](../../claims/Yin_C_G1028_v3.md#blocks) | I checked preservation of the derivative identity at each cut. |
| [Finding](#finding) | [Substitution](../../claims/Yin_C_G1028_v3.md#move) | I checked the common translation within each block. |
| [Finding](#finding) | [Restored pair](../../claims/Yin_C_G1028_v3.md#precision) | I checked proportionality, residues and bounds before division. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G1028_v3.md#period) | I checked the cover by separate differences used in v5. |
| [Finding](#finding) | [C1028 v3 decision](../../claims/Yin_C_G1028_v3.md#decision-compression-at-the-same-prime) | I verified the accepted compression and its source limits. |
| [Finding](#finding) | [C1028 v4](../../claims/Yin_C_G1028_v4.md#subsum) | I checked the unit gap argument for labelled terms. |
| [Finding](#finding) | [C1028 v4 decision](../../claims/Yin_C_G1028_v4.md#decision-multiplicities-and-cosets) | I checked the finite inputs used by v5. |
| [Finding](#finding) | [Multiplicity](../../claims/Yin_C_G1028_v4.md#multiplicity) | I checked the Vandermonde argument after common division. |
| [Finding](#finding) | [Cosets](../../claims/Yin_C_G1028_v4.md#coset) | I verified the proper subsum under full power degrees. |
| [Finding](#finding) | [Divisibility](../../claims/Yin_C_G1028_v4.md#norm) | I checked simultaneous counting by nullity. |
| [Finding](#finding) | [C1028 v1](../../claims/Yin_C_G1028_v1.md#statement) | I checked the pole bound in (3) used by v5. |
| [Finding](#finding) | [Signed difference](../../claims/Yin_C_G1028_v1.md#height) | I checked the selection of the simple pole class. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G1028_v1.md#support) | I checked the initial record reduction used in v7. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict decrease over all integer competitors. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I verified the norm and embedding counts in (17)–(18). |
| [Finding](#finding) | [C901 v624](../../claims/Yin_C_G0901_v624.md#excess) | I verified the excess identity (7) for a general number field. |
| [Finding](#finding) | [C944 v5 root sum](../../claims/Yin_C_G0944_v5.md#minor) | I checked the coefficient bound for all roots with multiplicity. |
| [Finding](#finding) | [C944 v5 basis](../../claims/Yin_C_G0944_v5.md#discriminants) | I checked (5) with fractional ideals and a power basis. |
| [Finding](#finding) | [C944 v5 decision](../../claims/Yin_C_G0944_v5.md#decision-projective-ramification) | I verified the scope of the selected auxiliary arguments. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability convention. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked (1.2) with central and boundary zeros. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked primitive polynomials and division by degree. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked absolute values, orders and local degrees. |
| [Finding](#finding) | [Gent21](../literature/Gent21/Yin_U001.md#normalized-algebraic-square-norm) | I used the embedding count in Lemma 7.2. |
| [Finding](#finding) | [Len99a](../literature/Len99a/readme.md) | I checked the edition and locator for Proposition 2.3. |
| [Finding](#finding) | [Gap attribution](../literature/Len99a/readme.md#yins-inspected-author-copy) | I used only the recorded statement scope. |
| [Finding](#finding) | [AD22](../literature/AD22/Yin_U001.md#lacunary) | I checked the attribution for summing cuts in Proposition 3.3. |
| [Finding](#finding) | [EPF26](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | I checked the attribution for simultaneous approximation. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the orbit and field degree conventions at statement depth. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked the hypotheses of Corollary 2 at statement depth. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold for reciprocity. |
| [Finding](#finding) | [Coefficient lemma](../literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) | I checked why the constant endpoint is immaterial. |
| [Finding](#finding) | [ND26 Theorem 2.1](../../literature/pdf/ND26--hexagon-v1.pdf#page=6) | I checked the uniform inequality and the field normalizations on pp. 5–6. |
| [Finding](#finding) | [ND26 Witt input](../../literature/pdf/ND26--hexagon-v1.pdf#page=8) | I checked the two tests and their order on pp. 7–9. |
| [Finding](#finding) | [ND26 exponent](../../literature/pdf/ND26--hexagon-v1.pdf#page=10) | I checked differentiation, elimination and the absolute exponent. |
| [Finding](#finding) | [ND26 U001](../literature/ND26/Yin_U001.md#nd26-u001) | I compared (2.1) with the exact excess and radical. |
| [Finding](#finding) | [Local choices](../literature/ND26/Yin_U001.md#charts) | I checked rounding at the finite and infinite places. |
| [Finding](#finding) | [Common auxiliary number](../literature/ND26/Yin_U001.md#approximation) | I checked the covering substitution and its logarithmic cost. |
| [Finding](#finding) | [Witt application](../literature/ND26/Yin_U001.md#witt) | I checked the two families and the contradiction in Lemma 2.3. |
| [Finding](#finding) | [Auxiliary polynomial](../literature/ND26/Yin_U001.md#auxiliary) | I checked the cleared exponents and the strict weight bound. |
| [Finding](#finding) | [Uniformity](../literature/ND26/Yin_U001.md#conclusion) | I checked both elementary ranges and the large-height case. |
| [Finding](#finding) | [Trace dual](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked the different and its norm in the covering argument. |
| [Finding](#finding) | [Covering bound](../literature/Ban95/Yin_U001.md#cube-covering) | I checked the stated Gaussian specialization. |
| [Finding](#finding) | [Comparison](../literature/Ban95/Yin_U001.md#comparison-sign) | I checked the direction with strict slack. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked the use of Theorem 4 at modulus one. |
| [Finding](#finding) | [Ser26 release](../literature/Ser26/readme.md#edition) | I matched both named declarations to the pinned source paths. |
| [Finding](#finding) | [Ser26 range](../literature/Ser26/Yin_U001.md#parameters) | I checked the depth, rounds, size, degree and discriminant. |
| [Finding](#finding) | [Atlas](../literature/Ser26/Yin_U001.md#charts) | I checked the width, inverted variable and multiplier hypotheses. |
| [Finding](#finding) | [Vanishing chain](../literature/Ser26/Yin_U001.md#chain) | I checked simultaneous tests, ghost components, decay and the image of the constant one. |
| [Finding](#finding) | [Ser26 evidence](../literature/Ser26/Yin_U001.md#verification) | I checked the stated trust assumptions and scope of export comparison. |
| [Finding](#finding) | [Range.lean](../../literature/pdf/Ser26/src--New--WittVanishing--Range.lean) | I checked WittVanishing.inVanishingRange_of_pow_mul_le at lines 324–327 and the instance at lines 75–84. |
| [Finding](#finding) | [Main.lean](../../literature/pdf/Ser26/src--New--WittVanishing--Main.lean) | I checked WittVanishing.Atlas.exists_vanishingChain at lines 166–169. |
| [Finding](#finding) | [Atlas.Basic](../../literature/pdf/Ser26/src--New--WittVanishing--Atlas--Basic.lean) | I checked the point, clearing, width, size, multipliers and chain definitions. |
| [Finding](#finding) | [Bounded valuations](../../literature/pdf/Ser26/src--New--WittVanishing--Atlas--BoundedValuation.lean) | I checked the degree and decay factors at depth two. |
| [Finding](#finding) | [Sut26b](../literature/Sut26b/readme.md#edition) | I compared the release and the scope of the reported checks. |
| [Finding](#finding) | [J218](../../computations/programs/Yin_J_G0218/readme.md#results) | I checked what the reference traversal establishes for both declarations. |
| [Finding](#finding) | [R2334](Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | I checked the scope and limits of the reported export comparisons. |
| [Finding](#finding) | [R2337](Yin_R_G2337_v1.md#uniformity-and-evidence-limits) | I checked the field-uniform range and inherited trust assumptions. |
| [Finding](#finding) | [R2358](Yin_R_G2358_v1.md#the-two-projections-and-the-field-term-in-4) | I checked coverage of the root sum and relative basis inequality. |
| [Finding](#finding) | [R3296](Yin_R_G3296_v1.md#evidence-and-limits) | I checked the direct coverage and unmatched earlier digest. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I verified that the finding covers strict records and norm descent. |
| [Finding](#finding) | [Record descent](Yin_R_G1890_v1.md#records-and-the-variable-rank) | I checked the equality case at the lower degree. |
| [Finding](#finding) | [Removing common factors](../../claims/Yin_C_G1028_v4.md#common) | I checked the degree test and the minor modulo the chosen prime. |
| [Finding](#finding) | [C345 v204](../../claims/Yin_C_G0345_v204.md#orders) | I checked the squarefree order bound for rational relations. |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#rounding) | I checked the simultaneous size bounds in (8). |
| [Finding](#finding) | [C147 v293](../../claims/Yin_C_G0147_v293.md#upper) | I checked the coefficient bound for the same multiplier. |
| [Finding](#finding) | [C147 v311](../../claims/Yin_C_G0147_v311.md#gaps) | I checked the cutoff used on both rows. |
| [Finding](#finding) | [Order classes](../../claims/Yin_C_G0147_v311.md#comparison) | I checked the comparison under preserved zero relations. |
| [Finding](#finding) | [Integer substitution](../../claims/Yin_C_G0147_v311.md#vector) | I checked the linear dependence on the cutoff. |
| [Finding](#finding) | [C904 v309](../../claims/Yin_C_G0904_v309.md#orders) | I checked the original pole class in (7). |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#separation) | I checked the analytic denominator directly. |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0147_v199.md#entropy) | I checked the Gaussian comparison directly. |
| [Finding](#finding) | [Presentation evidence](Yin_R_G3296_v1.md#the-two-uses-of-the-integral-presentation) | I checked which two arguments received a fresh check. |
| [Finding](#finding) | [R3288](Yin_R_G3288_v1.md#finding) | I matched the v1 body and checked coverage of the record and height sections. |
| [Finding](#finding) | [R3289](Yin_R_G3289_v1.md#finding) | I matched the v1 body and checked coverage of the record and height sections. |
| [Finding](#finding) | [R3297](Yin_R_G3297_v1.md#finding) | I matched the v4 body and checked the finite estimate bindings. |
| [Finding](#finding) | [R3298](Yin_R_G3298_v1.md#finding) | I matched the v3 body and checked the compression coverage. |
| [Finding](#finding) | [R3299](Yin_R_G3299_v1.md#finding) | I matched the v3 body and checked the source limits. |
| [Finding](#finding) | [R3300](Yin_R_G3300_v1.md#finding) | I matched the v5 body and checked the finite estimate coverage. |
| [Finding](#finding) | [R3301](Yin_R_G3301_v1.md#finding) | I matched the v5 body and checked the common denominator coverage. |
| [Finding](#finding) | [ND26 U003](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | I checked the degree factors in the tower identity. |
| [Finding](#finding) | [ND26 U005](../literature/ND26/Yin_U005.md#nd26-u005-mann) | I checked the attribution through Evertse for rational relations. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked multiplicativity of content after clearing shifts. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked monic factorization and integrality. |
| [Finding](#finding) | [Cyclotomic degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the rational irreducibility input to v3. |
