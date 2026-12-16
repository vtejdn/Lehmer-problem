---
author: Yin
---

# Independent review of the joint Euler and residue collisions in C933 v83

<a id="finding"></a>
## Whole-proof finding

At 2026-12-16T02:55 UTC I found the full [statement](../../claims/Yin_C_G0933_v83.md#statement), the calculations through (20) and the conditional implication for the unrestricted polynomial problem mathematically supported.
The binary example excludes a deterministic implication from \(E_1\) to \(P^2\mid A\).
It leaves the lower bound on the conditional probability in (18) undecided.
The exact negation is (19), which would defeat that proposed transfer at its stated cutoff.
This finding decides neither alternative of G0001.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, proposer discussion or author defense.
I received the task and allocation context, the fixed path and digest, and the request to test the statement and negation.
Before reading the candidate I verified working-file SHA-256 `B7DB4176CD51DA2B4F6922A7E5C29A1117B4FF70DDFB4582099BFD263597C9F1`.
I checked the opening summary and all 525 lines of this 30,107-byte input before any decision append.
I read the applicable rules and task materials, inspected v83 and its mathematical inputs, and formed my first findings before consulting the selected dependency reviews.
I then compared the relevant decisions, findings, relationships and bindings at the scopes below.
I used no later result on the transfer.
There was no local `mathematics/erratum.md` or applicable pending source objection.

### The integer and the two intervals

Irreducibility in characteristic zero and positive measure exclude multiple roots and the two fixed points of inversion.
Reciprocity gives unit constant and pairs all roots, including the circle roots.
It makes inversion an automorphism of the Laurent quotient by every \(P^e\).
Shifting an integral Laurent polynomial by a monomial and using monic division gives the same divisibility test over the integers and the rationals.

Removing successive binomial factors of the reversed polynomial determines integral exponents since the residual coefficient in degree \(m\) is \(-b_m\).
Comparing the coefficients of its negative logarithmic derivative multiplied by \(z\) gives \(T_m=\sum_{i\mid m}i b_i\), hence (1).
Conjugation permutes the exterior roots, so replacing them by their conjugate inverses leaves a real reflected trace bounded in absolute value by \(d\).
Divisor inversion costs at most \(d\tau(m)/m\), including every proper divisor.
For \(n<0\) the two sign reversals in \(F\) cancel, giving (7) for both intervals.
Since \(m\ge h-1\) on the support of \(WB\), the error is at most \(2d/\sqrt{h-1}<1/2\) eventually at fixed \(P\).
The omitted inverse terms in the singleton estimate cost at most \(\tau(m)/m\).
The observation requires one weighted integer sum \(J\), with all four equations evaluated on the same difference.

For either sign and either of \(j,j+1\), at most \((H+1)/p\) positions contribute a multiple of \(p\), since neither integer is zero.
Ked07, Theorem 4 at modulus one gives the required prime count, so each dyadic interval above \(y\) costs \(O(1/\log y)\) in reciprocal prime mass.
There are \(O(1+\log\log H)\) such intervals, with \(\log y\sim\log H\).
This gives \(|I_H|=2H-o(H)\) including the central deletion.
The absolute indices of \(WB\) divide \(D_H\), so it clears both Laurent observations and satisfies \(\log D_H\le y\log(H+1)=o(H)\).

As \(y/h\to\infty\), any fixed length of consecutive positive positions is available from \(h\) onwards for large \(H\).
In the specified power basis let \(C\) contain \(ed\) consecutive residue columns and \(C'\) their one-step shifts.
The first matrix is invertible by the unit shift, and \(C'C^{-1}\) is multiplication by \(X\).
Its last column recovers all lower coefficients of \(P^e\) with reversed sign, hence the monic \(P\).
This checks the full arithmetic observation beyond the deficient ranks in C910 v16.
Recovery uses the labelled map on words and need not hold for one outcome.

### Refinement, counting and probability

Pairing \(n\) and \(-n\) gives \(s_m/m\) in \(V\) and the proper divisor terms in \(U\).
Summing \(V+U\) over all roots recovers \(J\) exactly.
The positive powers of \(WB+(WB)^\vee\) come from \(WB_++W^\vee B_-\), since the shift by one cannot change the side.
These checks give both lines of (10) and the determination of \(Y_e\) by \(Z_e\).
On \(E_e\), the derivative \(\Theta G(A)\) vanishes modulo \(P^e\) and \(G(A)\) already vanishes modulo \(P\).
At a nonzero root \(\Theta\) lowers each finite positive order by one, so \(P^{e+1}\mid G(A)\), also true for the zero polynomial.
For \(E_e^+\) both parts of \(A\) vanish separately modulo \(P^e\), giving the same conclusion for \(V(A)\) and preserving the partition under the proposed replacement.

The real Taylor map has dimension \(ld\) and trivial kernel by divisibility and degree.
Its inverse bounds the separation of distinct integral remainders away from zero at fixed \(P,l\).
After clearing the common denominator \(D\), the \(r\)-th coordinate costs at most a constant times \(D(H+2)^{C+r+1}\max(1,|\alpha|)^M\).
Each nonreal pair contributes two real coordinates per order, so the box count gives exactly \(lM\mu+ld\log D+O_{P,l,C}(\log(2H))\).
The two halves cost \(2e\mu H\) to leading order.
The degrees of \(V,U\) are at most \(H+1,\lfloor(H+1)/2\rfloor\) and their coefficients have polynomial bounds even after collecting equal powers.
This adds \(3\mu H/2+2d\log D_H+O_{P,e}(\log(2H))\), including \(J\).
The sum of squared atom masses is at least the reciprocal support size, proving (5) and the residue-only version.

With the residue of \(B\) fixed, exterior Taylor coefficients of a difference of positive parts equal those of \(-A_-(X^{-1})\) through order \(e-1\).
The factors \(\binom{-j}{r}\) have polynomial growth and \(|\alpha^{-j-r}|\le1\) there.
Inversion gives the other half, and at interior and circle roots the ordinary polynomial bounds suffice.
Thus the two half residues have only polynomially many possibilities in such a fiber.
Fixing the \(G,F\) residues also gives equality at inverse roots for each difference of \(V,U\), bounding the exterior values by the interior ones.
Counting from a reference word now leaves just the denominator and logarithmic terms of (13), even without fixing \(J\).

Splitting a mass \(p\) among at most \(N\) classes leaves a sum of squares between \(p^2/N\) and \(p^2\).
This proves the conditional bound given \(P^e\mid A\) and both comparisons in (14), including \(E_e^0\).
By nesting, subtracting the log comparisons at \(e+1\) and \(e\) gives
\[
\log\Pr(E_{e+1}\mid E_e)-\log\Pr(E_{e+1}^+\mid E_e^+)=o_{P,e}(H).
\]
Equality of the \(F\) residues alone bounds the diameter of the integer values by \(6d\sum_{m\le H+1}\tau(m)/m\) from (7).
Summing \(1/(ab)\) over \(ab\le H+1\) gives the stated harmonic square bound, with just one added to the diameter for the number of integers.
Restoring omitted independent bits multiplies support by at most \(2^{m_H}\) and preserves at least \(2^{-m_H}\) of the collision probability by matching those bits.
Cauchy–Schwarz bounds any translated difference mass by its value at zero, giving the other direction without a denominator estimate on the restored bits.
These comparisons control logarithmic errors and do not require existence of a limiting rate.

### Multiplicity and the alphabet

Substitution of \(A=P^e Q\) gives the factor \(X^{-de}\) in (15).
At inverse roots the two equations for one multiplier differ only by a nonzero scalar.
On \(E_e\) vanishing to order at least \(e+2\) for \(G(A)\) is equivalent to the extra factor in its derivative.
The second multiplier gives determinant \((2a-b)(\alpha-\alpha^{-1})\ne0\), hence vanishing of \(Q\) modulo \(P\) under the two stronger hypotheses.

On the positive block of length \((e+3)d\), scaling columns by \(j(j+1)\) produces the displayed exponential polynomials of degree at most \(e+2\).
Translation to a block starting at zero preserves polynomial independence for each nonzero base.
The square matrix there is the Euler derivative evaluation matrix modulo \(P^{e+3}\), invertible by the triangular change from Taylor coordinates.
The constant term of each original representative polynomial isolates its \(G\)-row coefficient.
Removing the common \(j(j+1)\) from what remains proves independence of the other rows.
The rational remainder maps have the same ranks after scalar extension, so \(P\mid G(A)\) permits all residues modulo \(P^{e+1}\).
Restricting to multiples of \(P^e\) gives all \(d\) coordinates of \(Q\bmod P\).
The antisymmetric \(F\) and scalar \(J\) can remove at most \(d/2+1\) dimensions of this image.
This proves the rational bound and the integral consequence for \(d\ge4\), without a binary conclusion or a positive dimension guarantee for \(d=2\).
For a ternary difference, \(G(A)=0\) identically forces \(A(-2)=0\) by evaluating (10) at \(-1/2\).
The highest term dominates even after a Laurent shift, whereas \(W=1\) cancels every antisymmetric pair in all three observations.

### The Lehmer example

I checked the multiplication by \(X^2-X+1\) and the trace polynomial \(S\) of C934 v13 by expansion.
Modulo two, \(S=u^5+u^4+u^3+u^2+1\) has no linear factor, and successive squaring gives \(u^8=u^4+u^3+u^2,\ u^{16}=u^3+u+1,\ u^{32}=u\) modulo \(S\).
This verifies the irreducibility test in C399.
The trace values at \(-2,-3/2,-1,0,1,2\) are \(-1,3/32,-1,3,-1,-1\), and \(5^{10}P(6/5)=6762031\).
Thus four traces are interior and one exceeds two.
An interior real embedding makes \(u^2-4\) negative, so the quadratic extension doubles the degree to ten.
There is just one exterior root \(\beta\), and conjugating any equal powers of distinct roots to a pair containing \(\beta\) contradicts this uniqueness.
This verifies the full power condition and \(\mu=\log\beta\) without any catalogue minimum assumption.

For the lower sign in (16), the difference between the middle and right expressions in the estimate at \(x\) is \(13848/(6^3\,8^3)>0\).
For the upper sign, expansion at \(2+t\) gives the coefficients \((-1,36,69,43,11,1)\) and \(36t+69t^2-1=149/340^2\) at \(t=9/340\).
The positive quadratic factor preserves signs.
The remaining strict comparisons follow from \(15^4>12\cdot8^4\), \(12\cdot20^4<23\cdot17^4\) and \(20\cdot23^4<16\cdot17\cdot12^4\).
Thus \(\mu<(4/17)\log 2\), giving the strict gap from the diagonal exponent \(2\log 2\) even at \(e=3\).

The differences of translate indices modulo 17 lie in \(\{0,4,8,9,13\}\), disjoint from the nonzero support differences modulo 17.
For \(r=\beta^4,\ q=\beta^{17}\), the sum of all earlier blocks divided by the current \(q^k\) is below \(7/11<41/64\).
Even \(r^2-r-1\) exceeds \(41/64\), so the largest power in any finite signed relation dominates the others, also for negative blocks.
The strict inequality \((3/2)\mu<(6/17)\log 2\) permits one fixed \(C_0\) in (17).
Then \(h/K\to1/C_0,\ K+1\le y\) eventually and the two intervals supply \((6/17)(K-h)+O(1)\) translates before the second sieve.
The five offsets lose only \(o(K)\) by the same prime count at scale \(K\), now giving \(\log D_K=o(K)\).

Switching each disjoint block preserves binarity and the two residues modulo \(P\) separately by reciprocity.
For distinct choices the second factor of the difference is nonzero at \(\beta\), and \(R\) has just a simple zero there.
The logarithm of the number of choices exceeds the joint \(V,U\) cost by a positive constant times \(K\) for large \(H\).
This proves the existence of \(A_0\) for every such \(H\), with at most \(2K\) nonzero entries.

For either observation, forcing those signs costs \(4^{-|S|}\) independently of the remaining coordinates.
The remaining collision has probability at least the original one by the translated mass bound.
Conditional on that collision, exchange of the words gives equal probabilities to the distinct opposite nonzero classes of \(A_0\) modulo \(P^2\).
At most half the mass cancels the class of \(A_0\).
Linearity keeps the prescribed collision, so the retained conditional fraction is at least \(4^{-2K}/2\), proving (6) and the \(O(\sqrt H)\) logarithmic cost for both laws.

### Finite masks, exact negation and the order of limits

I checked the finite collision bound of C933 v66 on the actual monic divisor \(P^e\).
The integral kernel basis gives the Gram ratio as a squared monic residual, nonincreasing by shifting the multiplier and bounded below by \(\exp(2e\mu)\) by reflection.
The Taylor determinant upper bound counts every multiplicity and bounds the cumulative excess of the half log ratios above \(e\mu\) by \(O_{P,e}(\log(2N))\).
Thus the leverage is eventually at most \(1/2\) when \(e\mu<(\log 2)/2\).
For the squared cosine, the central Gaussian shift and the two tails at \(\pm j/6\) in v66 give log mass cost \(-s+L_2(s)\) at half log ratio \(s\).
The omission integral preserves mass exactly, and the sums and mixtures are nonnegative and measurable.
The Lipschitz bound and monotone excess give a logarithmic error in the number of selected indices.
Repeating a fixed mask in disjoint blocks forces a total collision whenever all blocks collide, removing that error after division by the repetition count.
This uses the independent difference and \(L_2\), separately from the maximum atom estimate with \(L_1\).

Shifting \(I_H\) by \(H\) makes the exponents nonnegative and preserves divisibility by the unit action of \(X\).
The bound gives the stated lower support estimate via the reciprocal collision probability.
The finite theorem uses nonempty masks.
For an empty \(I_H\), as at \(H=16\), support size and collision probability are both one, so the same unnormalized inequalities hold directly.
All masks in the limit are eventually nonempty.

For (18) the eligible inputs are monic irreducible reciprocal integer polynomials with \(0<\mu\le1/5\) for which every positive power of a root preserves its degree.
For the original event, \(E_2=E_1\cap\{P^2\mid A\}\) and the diagonal has positive mass.
The quantifiers of (18) are every eligible \(P\), every integer threshold \(N\ge16\), then some integer \(H\ge N\).
Their negation gives one eligible \(P\) and one integer \(H_0\ge16\) with
\[
\Pr(E_2)<\exp(-\mu H/4)\Pr(E_1)\qquad\text{for every integer }H\ge H_0,
\]
exactly (19).
Equality meets (18).
A lower bound \(\exp(-C\sqrt H)\) on the complementary probability still permits a repeated-factor probability above or below the proposed exponential threshold.
An \(o(H)\) comparison of log probabilities also cannot decide equality at that threshold.

For fixed \(P\) with \(2\mu<(\log 2)/2\), the numerator has log upper bound \((-4\mu+2L_2(2\mu))H+o_P(H)\).
Subtracting the log lower bound \(-7\mu H/2-o_P(H)\) for the denominator gives (20).
Along any unbounded sequence satisfying (18) this forces \(L_2(2\mu)\ge\mu/8\).
The range restriction is needed for this estimate and can be stricter than \(\mu\le1/5\).
For Lehmer's polynomial it holds, but \(\beta^4-1>7/8\) puts the first exponential above \(\exp(-4/63)\), so (20) gives no obstruction there.

To negate the conditional implication itself one would need (18) together with arbitrarily small positive total measures.
Below \(\log 2\), multiplicativity, removal of zero roots and the leading and constant coefficient bounds give a positive-measure irreducible unit factor of no greater measure.
At a power degree drop the norm over the power field preserves units and lowers degree.
The common modulus on each embedding fiber gives \(m(\alpha)=f m(\gamma)\) with the positive integer \(f\) of C231.
Iteration terminates with all positive powers preserving degree and with measure still positive.
Below \(\log\theta\) for the real root \(\theta>1\) of \(X^3-X-1\), Smy71 applies to this nonzero nontorsion algebraic integer and gives exact reciprocity.
Arbitrarily small such endpoints would satisfy both smallness restrictions, yet v66 (2) gives \(L_2(2\mu)=o(\mu)\), contradicting the necessary condition at each sufficiently small endpoint.
This takes \(H\) to infinity separately at each fixed input.
It requires no uniform onset in \(P\) and no division of the measure by degree.

### Source scope and limitations

I found no unresolved source premise or attribution at the uses checked here.
I used the retained primary-source inspections for the measure convention, the prime count, product integration and Smyth's theorem, without a new audit of the external proofs.
The exception in R1484 concerns the singleton converse, and the qualification in R1762 concerns optimal replacement height.
Neither enters these calculations.
R2008 covers the finite-mask reasoning before the explicit Tonelli citation, whose applicability I checked against Tao11.
The earlier crossings and late error examples locate the question and supply no estimate on this joint collision.
I checked the finite polynomial identities by exact arithmetic and inspected the recorded factor identification without rerunning the classification programs.
This is a mathematical review without proof-assistant verification, adoption or a Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Joint theorem](../../claims/Yin_C_G0933_v83.md#statement) | Full reciprocal input, fixed parameters, all conclusions of (5)–(6) and multiplicity. |
| [Finding](#finding) | [Opening and provenance](../../claims/Yin_C_G0933_v83.md#origin) | Summary, scope of prior comparisons and role of the proposed transfer. |
| [Finding](#finding) | [Definitions](../../claims/Yin_C_G0933_v83.md#observations) | (1)–(4), signed indices, Laurent divisibility, fair bits and simultaneous equality. |
| [Finding](#finding) | [Euler errors and input](../../claims/Yin_C_G0933_v83.md#proof) | Integrality, reflection, rounding, sieve, denominators and coefficient recovery. |
| [Finding](#finding) | [Separate residues](../../claims/Yin_C_G0933_v83.md#refinement) | (9)–(10), the trace, both derivative gains and equality of partitions. |
| [Finding](#finding) | [Support and collisions](../../claims/Yin_C_G0933_v83.md#count) | Taylor separation, (11)–(14), lower support, conditional bounds and nested events. |
| [Finding](#finding) | [Integer cost](../../claims/Yin_C_G0933_v83.md#integer) | Diameter within an equal-residue class, divisor sum and collision comparison. |
| [Finding](#finding) | [Restored bits](../../claims/Yin_C_G0933_v83.md#all-indices) | Support growth and both probability comparisons by independence and translation. |
| [Finding](#finding) | [Extra order](../../claims/Yin_C_G0933_v83.md#derivative) | (15), inverse pairs, two multipliers, rational rank, clearing denominators and ternary restriction. |
| [Finding](#finding) | [Salem input](../../claims/Yin_C_G0933_v83.md#lehmer) | Degree preservation, strict bounds in (16) and comparison with the diagonal at three orders. |
| [Finding](#finding) | [Binary construction](../../claims/Yin_C_G0933_v83.md#packing) | Disjoint translates, domination, both sieves, (17), single factor and exponential fiber. |
| [Finding](#finding) | [Simple factor](../../claims/Yin_C_G0933_v83.md#probability) | Forced signs, remaining collision, symmetry and conditional cost for both events. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0933_v83.md#transfer) | (18)–(20), exact negation, cutoff, first summand, fixed-input limit and full conditional implication. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected scope of G0001. |
| [Finding](#finding) | [Participation](../../tasks/Yin_T_G0001_v1.md#task-coordination) | Adoption of the common contract and primitive normalization. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Polynomial objective, total measure and completion criteria. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted nonzero integer polynomials and both alternatives. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Active common mathematical scope. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 16 December 2026 scope, full arithmetic observation and fixed-input limits. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total natural logarithm with multiplicity and leading coefficient, including circle roots. |
| [Finding](#finding) | [Den09 edition](../literature/Den09/Yin_U001.md#source-and-inspection) | Scope of the one-variable convention in arXiv:0905.0604v1. |
| [Finding](#finding) | [C909 v8](../../claims/Yin_C_G0909_v8.md#arithmetic) | Forward reflected divisor estimate for a realized exterior list. |
| [Finding](#finding) | [Exterior convention](../../claims/Yin_C_G0909_v8.md#test) | Real exterior sum and rounding only. |
| [Finding](#finding) | [C917 v22](../../claims/Yin_C_G0917_v22.md#euler) | Integral exponents by recursive elimination in a constant-one series. |
| [Finding](#finding) | [C917 v111](../../claims/Yin_C_G0917_v111.md#identity) | Logarithmic derivative and trace inversion only. |
| [Finding](#finding) | [C917 v123 reflection](../../claims/Yin_C_G0917_v123.md#powers) | Conjugate inverses, real traces and rounding convention. |
| [Finding](#finding) | [C917 v123 prime count](../../claims/Yin_C_G0917_v123.md#means) | Modulus-one prime estimate only. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007, Theorem 4, p. 3 at modulus one, statement scope. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal input for the comparison with incomplete data. |
| [Finding](#finding) | [Perturbations](../../claims/Yin_C_G0910_v16.md#observations) | Rank measured on the reciprocal coefficient space. |
| [Finding](#finding) | [Prefix and jets](../../claims/Yin_C_G0910_v16.md#rank) | Comparison with deficient rank only. |
| [Finding](#finding) | [C933 v66](../../claims/Yin_C_G0933_v66.md#statement) | (1)–(3) and following collision bound for finite masks with multiplicities and strict measure cutoff. |
| [Finding](#finding) | [Gaussian update](../../claims/Yin_C_G0933_v66.md#proof) | Squared cosine, central shift and tail constants at order two. |
| [Finding](#finding) | [Omitted columns](../../claims/Yin_C_G0933_v66.md#omissions) | Mass preservation, measurable positive mixtures and integration. |
| [Finding](#finding) | [Power basis and Gram ratios](../../claims/Yin_C_G0933_v66.md#gram) | Coefficient recovery, residual minima, monotonicity and reflection. |
| [Finding](#finding) | [Repeated roots](../../claims/Yin_C_G0933_v66.md#taylor) | Taylor isomorphism, row norms, determinant and excess bound. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_G0933_v66.md#iteration) | Leverage cutoff and error uniform over positions for a fixed divisor. |
| [Finding](#finding) | [Finite collision estimate](../../claims/Yin_C_G0933_v66.md#masks) | Independent difference integral and repetition removing the logarithmic error. |
| [Finding](#finding) | [Source roles in v66](../../claims/Yin_C_G0933_v66.md#inputs) | Derivations, attributions and distinction from the periodic remainder. |
| [Finding](#finding) | [Tao11](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15, pp. 200–201 for nonnegative measurable mixtures on sigma-finite spaces. |
| [Finding](#finding) | [Nay18](../literature/Nay18/readme.md#edition) | Attribution of the positive definite determinant inequality in v66. |
| [Finding](#finding) | [C917 v166](../../claims/Yin_C_G0917_v166.md#statement) | Identity and irreducible Salem domain of the degree-ten polynomial. |
| [Finding](#finding) | [C226](../../claims/Yin_C_G0226_v1.md#lehmer-joint-prime-control) | Identification and unique expanding conjugate only. |
| [Finding](#finding) | [C247](../../claims/Yin_C_G0247_v1.md#excess-two-salem-classification) | The five-term multiple at the identified input. |
| [Finding](#finding) | [C934 v13](../../claims/Yin_C_G0934_v13.md#calibration) | Trace formula, signs and strict measure upper bound for the unpadded polynomial. |
| [Finding](#finding) | [C399](../../claims/Yin_C_G0399_v1.md#lehmer-infinite-core-proof) | Algebraic input only, including the mod-two trace test and quadratic extension. |
| [Finding](#finding) | [MS26](../literature/MS26/Yin_U001.md#ms26-u001) | Table 1 and the separately verified factor at (6,5) only. |
| [Finding](#finding) | [J1](../../computations/programs/Yin_J_G0001/readme.md#results-and-limits) | Recorded identification of the factor for (6,5), without catalogue reliance. |
| [Finding](#finding) | [J1 files](../../computations/programs/Yin_J_G0001/readme.md#files) | Static inspection of the factor comparison and multiplication in verify.py. |
| [Finding](#finding) | [C279](../../claims/Yin_C_G0279_v1.md#dissociated-colors-and-cost) | Definition of dissociation by finite ternary relations. |
| [Finding](#finding) | [C911](../../claims/Yin_C_G0911_v1.md#digits) | Irreducible unit factor below log two after removing zero roots. |
| [Finding](#finding) | [C231](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Norm, embedding multiplicities, positivity, strict degree descent and existence scope. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published 1971 edition and actual depth of retained source reading. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, exact strict threshold and reciprocity of the endpoint. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Scope of the coefficient lemma qualification and main theorem. |
| [Finding](#finding) | [C904 v176](../../claims/Yin_C_G0904_v176.md#crossing) | Earlier large-root crossing on the Salem interval, comparison only. |
| [Finding](#finding) | [Earlier Euler coordinates](../../claims/Yin_C_G0904_v176.md#integrality) | Reversed polynomial, divisor formula and different exterior convention. |
| [Finding](#finding) | [C904 v223](../../claims/Yin_C_G0904_v223.md#crossing) | Sparse quotient comparison under the additional measure budget. |
| [Finding](#finding) | [C147 v181](../../claims/Yin_C_G0147_v181.md#prime) | Prime trace differences as distinct observables. |
| [Finding](#finding) | [C917 v126](../../claims/Yin_C_G0917_v126.md#statement) | Late contributions of proper divisors on the stated family, comparison only. |
| [Finding](#finding) | [Late example limits](../../claims/Yin_C_G0917_v126.md#limits) | Positive lower bound on that family's total measure. |
| [Finding](#finding) | [C909 v8 decision](../../claims/Yin_C_G0909_v8.md#decision-exterior-multisets) | Scope of forward implication and exception to the converse. |
| [Finding](#finding) | [R1484](Yin_R_G1484_v1.md#finding) | Independent forward estimate, excluding the singleton converse. |
| [Finding](#finding) | [C917 v22 decision](../../claims/Yin_C_G0917_v22.md#decision-compatible-changes) | Selection of the formal expansion and review. |
| [Finding](#finding) | [R1522](Yin_R_G1522_v1.md#finding) | Independent check of integral recursion including negative exponents. |
| [Finding](#finding) | [C917 v111 decision](../../claims/Yin_C_G0917_v111.md#decision-full-prime-normalization) | Adopted integral list and source of the Euler exponents. |
| [Finding](#finding) | [R1693](Yin_R_G1693_v1.md#finding) | Independent check of the trace identity in the integral list. |
| [Finding](#finding) | [C917 v123 decision](../../claims/Yin_C_G0917_v123.md#decision-restricted-row-count) | Selected identities and prime estimate. |
| [Finding](#finding) | [R1720](Yin_R_G1720_v1.md#finding) | Independent reflection, integrality and original modulus-one theorem check. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selected scope of the comparison with incomplete data. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent rank and joint observation comparison. |
| [Finding](#finding) | [C933 v66 decision](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Finite-mask reasoning, source attribution and selection of R2008. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Independent Gaussian, Taylor, iteration and finite collision proof, with original source checks. |
| [Finding](#finding) | [C917 v166 decision](../../claims/Yin_C_G0917_v166.md#decision-lehmer-delay-cost) | The Salem input and degree-ten identification. |
| [Finding](#finding) | [R1762](Yin_R_G1762_v1.md#finding) | Independent signature, irreducibility and multiplication checks, excluding the delay estimates. |
| [Finding](#finding) | [C226 decision](../../claims/Yin_C_G0226_v1.md#decision-complete-retained-proof-adoption) | The degree-ten example within the retained argument. |
| [Finding](#finding) | [R513](Yin_R_G0513_v1.md#current-joint-minor-finding) | Self-review of the Salem input and embedding fibers. |
| [Finding](#finding) | [C247 decision](../../claims/Yin_C_G0247_v1.md#decision-isolated-whole-review-adoption) | Identification and actual finite evidence selected. |
| [Finding](#finding) | [R523](Yin_R_G0523_v1.md#current-excess-two-salem-finding) | Independent verification of the factor and multiplication only as used here. |
| [Finding](#finding) | [C934 v13 decision](../../claims/Yin_C_G0934_v13.md#decision-exterior-separation) | Selected calibration and review. |
| [Finding](#finding) | [R1951](Yin_R_G1951_v1.md#finding) | Independent trace expansion and root count. |
| [Finding](#finding) | [C399 decision](../../claims/Yin_C_G0399_v1.md#decision-complete-isolated-whole-adoption) | Algebraic input of the selected original proof. |
| [Finding](#finding) | [R607](Yin_R_G0607_v1.md#whole-lehmer-core-independent-finding) | Independent check of the quintic, nonsquare and Salem signature. |
| [Finding](#finding) | [C279 decision](../../claims/Yin_C_G0279_v1.md#decision-complete-retained-proof-adoption) | Definition in the selected color criterion. |
| [Finding](#finding) | [R534](Yin_R_G0534_v1.md#current-dissociated-color-finding) | Self-review of the original signed relation convention. |
| [Finding](#finding) | [C911 decision](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Unit selection and degree reduction in the adopted proof. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent unit reduction and descent interface. |
| [Finding](#finding) | [C231 decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Selected proof including the direct product calculation. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the norm descent and its existence scope. |
| [Finding](#finding) | [C904 v176 decision](../../claims/Yin_C_G0904_v176.md#decision-integral-crossing-discrepancy-adopted) | Scope of the earlier crossing. |
| [Finding](#finding) | [R562 v1869](Yin_R_G0562_v1869.md#finding) | Independent Salem crossing and integral Euler calculation. |
| [Finding](#finding) | [C904 v223 decision](../../claims/Yin_C_G0904_v223.md#decision-sparse-quotient-crossing-adopted) | Scope of the additional radial contribution. |
| [Finding](#finding) | [R562 v1939](Yin_R_G0562_v1939.md#finding) | Independent check of the perturbed crossing. |
| [Finding](#finding) | [C147 v181 decision](../../claims/Yin_C_G0147_v181.md#decision-prime-amplified-euler-discrepancies) | Trace comparison scope. |
| [Finding](#finding) | [R1440](Yin_R_G1440_v1.md#finding) | Independent check of the prime discrepancy domain. |
| [Finding](#finding) | [C917 v126 decision](../../claims/Yin_C_G0917_v126.md#decision-persistent-earlier-divisors) | Selected late divisor example. |
| [Finding](#finding) | [R1723](Yin_R_G1723_v1.md#finding) | Independent check of late error estimates and their limits. |
| [Finding](#finding) | [J1 verifier](../../computations/programs/Yin_J_G0001/verify.py) | Static factor identity check at lines 67–69, no new run. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Work identities for Den09, Ked07 and Smy71. |
