---
author: Yin
---

# Independent review of integer carries and norm tests in C933 v80

<a id="finding"></a>
## Whole-proof finding

At 2026-12-16T02:35 UTC I found both theorems of [C933 v80](../../claims/Yin_C_G0933_v80.md#statement) supported, including the intervening estimates, the limits, the sufficient assertions in the last section and their stated negations.
The proof gives no supply of overlaps satisfying (25) or primitive mass satisfying (26).
Eventual failure of the proposed tests on the specified records would leave both alternatives of the unrestricted Lehmer problem open.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, proposer discussion or defense.
I received the fixed path and digest, Task and allocation context, questions to test and edition pointers.
Before inspecting the candidate I verified working-file SHA-256 `4C8FB8C0511323D0CDF7F5E1E9F986BB5076B018E512644F851C3C80163F22B3`.
This finding covers the 55,214 bytes on lines 1–878 before any decision append.
I read the applicable rules and Task materials, the fixed argument and the mathematical inputs it uses.
I treated references to project reviews as locators and formed my first findings before opening prior review conclusions.
I then compared the selected dependency arguments, review relationships and bindings, source evidence and original passages at the scopes below.
I found no local `mathematics/erratum.md` or relevant pending objection.
I supplied no repair and made no assessment or completion decision.

### Which characters and which rotations

In the basis \(1,z\), multiplication followed by \(c_0\) has pairing matrix \(\operatorname{diag}(1,-1)\).
Thus \(w=b_0-b_1z\) gives the dot product of v76 (3) and \((My_0,My_1)\equiv(b_0,b_1)\pmod M\).
The norm is \(b_0^2-ab_0b_1+b_1^2\).
The coefficient chart of v76 (20) cannot simply be substituted for a dual orbit.
Multiplication by \(z\) shifts \(x\) forward and acts by the transpose on the dual column.
On \(1,z\) the functionals \(c_0(v^*)\) and \(c_0(-z^2v)\) both take values \(1,a\).
This gives the signed reflection with index \(2-i\) and the asserted action invariances.

The two trace congruences give \(P(z)=\Phi_p(z)=0\) and \(z^p=1\).
At every allowed prime divisor of \(M\), the two roots are mutual inverses of order \(p\), since the characteristic differs from \(p\) and \(\Phi_p(1)=p\).
They are distinct and no nontrivial power indexed modulo \(p\) equals either sign of one.
Testing the multiplication determinants therefore gives all the claimed units.
Together with invertibility of two this proves freeness of \(\Gamma\) even at nonzero zero divisors.
Conjugation exchanges numerator and denominator of \(r_j\), giving simultaneous admissibility, norm one and the inverse rule.

At a split prime the two simple roots lift uniquely at each step and evaluation has unit determinant.
The involution interchanges the components and the norm is their product.
In the nonsplit case the residue field has order \(\ell^2\), conjugation induces Frobenius and an element outside \(\ell B_\ell\) is invertible by lifting its inverse through a nilpotent ideal.
The field norm lands in the scalars and its kernel has size at most \(\ell+1\), so its image has at least \(\ell-1\) elements.
The remaining scalar factor congruent to one lifts as a square because two is invertible.
Dividing the two respective unit counts by \(\ell^{e-1}(\ell-1)\) gives \(\ell^{e-1}(\ell-1)\) and \(\ell^{e-1}(\ell+1)\) in (5).
For a unit norm value, dividing any two elements of the fiber gives an element of \(H\), so the fiber is a single coset.
For a general nonzero seed the orbit is indexed by \(H/H_{w_0}\).
For \(v\in H\), a failure of invertibility of \(z^iv-1\) forces \(z^iv=1\) in the residue algebra, in the split case by reciprocity of the components.
Each prime excludes at most one \(i\), and \(\log M/\log(p-1)=o_P(p)\) bounds the exclusions from the exact chart of v76.

### Decimation, centering and the denominator bound

With \(X^{-i}\) on coordinate \(i\), the shift multiplies by \(X\).
The relation \(X^{-j}=2\) makes \(2^p=1\) and forces \(X=2^{-j^{-1}}\).
The inverse evaluation in (6) therefore gives \(e_j(v)=\sum_t2^tv_{jt}\) and kernel \(A_j\mathbb Z^p\).
Imposing \(Q,M\) yields precisely the zero-ring test (7).
For each prime dividing \(D\), two has order \(p\), so the \(p-1\) evaluation points are distinct and at most \(d\) annihilate \(P\).
Such primes are at least \(p+1\), giving the stated \(o_P(p)\) exceptional count for fixed \(P\).

The endpoint congruence makes \(h\) integral and strict centering gives \(|h_i|<3\).
For \(F=P,Q,M\), the two lifts become integral after application of \(F(S)\).
Evaluation kills \(A_j\) and sends \(C_j\) to \(2-1/2=3/2\), giving (8) with its stated sign.
When \(P(\lambda_j)\) fails to be a unit, (7) permits the combined inversion with \(Q,M\) even if \(M,D\) share factors.
Multiplying the inverse series by \(A_j\) cancels all but \(2^p-1\) in the numerator.
The transpose and commutation identities give orthogonality.
For \(q=A_j^{-1}h\) the term at \(-jb\) in \(Dq_0\) has coefficient \(2^{p-1-b}\), giving \(\rho/2\) modulo \(D\).
The recurrence \(q_{i-j}\equiv2q_i\) gives (10).
Changing a representative of \(\rho\) changes \(q\) by an integer vector, so (11) has one centered endpoint and invertibility of \(A_j\) gives just one actual carry producing it without recentering.
Oddness excludes half-integer ties.
For \(\rho\ne0\) doubling never hits zero and closes after \(p\) steps even for nonunit \(\rho\).
The telescoping ratio gives (12) with the square on the cosine, without an additive lower cost for the endpoint.

The translate of \(\Phi_p\) is monic, reduces to \(X^{p-1}\) and has constant term \(p\), so Con26d applies.
Evaluation at \(\lambda_j\) kills \(\Phi_p\) by permutation of the powers of two.
The quotient by \(\delta_j\) thus retains the entire modulus \(D\).
A common quotient for two different directions forces \(\zeta=1\) and then \(2=1\).
Comaximality persists for positive powers, so the product of all prescribed factors divides the nonzero value in (13).
Each factor has absolute norm \(D\).
The sum of squared moduli over the nontrivial roots is at most \(p\|b\|_2^2\), giving exactly the upper norm bound by the geometric mean inequality.

Vanishing of \(P(\zeta)y(\zeta)\) would force a constant rational lift by irreducibility and nontorsion.
Then \(x((z-1)w)=0\), impossible for \(w\ne0\).
The same test applies to a difference of distinct lifts.
Since \(3\) is invertible modulo \(D\), (8) gives the zero-residue and two-source coincidence bounds even at the exceptional directions for \(P\).
For one fixed carry in the original order, vanishing of \((3f-2P(S)h)(\zeta)\) would instead imply \(3(z-1)w=0\).
The entry bound \(3/2+4\) gives \(K_P(p)\).
This counts directions sharing the actual vector, with no identification of separately permuted representations.

On a path with \(h=0\) on every edge the real matrices commute and opposite directions cancel.
The surviving denominator and numerator products are coprime because their direction sets are disjoint.
The endpoint evaluation is integral, so the denominator product divides the initial \(f(\zeta)\).
Counting the exponent choices separately may overcount endpoints.
Equation (13), \(1+n_j\le2^{n_j}\) and \(D>2^{p-1}\) give (14) since \(\|f\|_2\le\|P\|_1\sqrt p/2\).
A zero residue alone would allow an integer correction.
Each nonzero carry separates two zero-carry segments and has at most \(p-1\) directional choices.
The logarithm of the resulting sum is \(O_P((t+1)\log p)\) for \(t=o(p/\log p)\), hence remains sublinear after adjoining the stated number of seeds.

### Signed weight and the number of representations

For two signed words with digits \(0,\pm1\), a difference carry of absolute value two forces the same signed value all the way around the cycle.
That contradicts nonadjacency of the first word.
The remaining nonzero carries cannot change sign without a zero.
A full run interchanges zero and nonzero digits at every site and increases the support size at odd length.
In a proper run the first digits are opposite nonzero signs.
From the second site through the first following zero of the carry, the two supports are complementary and the first word starts this interval at zero.
It occupies at most half the interval and the second word has adjacent nonzero digits at the start of the extended run.
Disjointness gives minimality and uniqueness within the nonadjacent class.
The two line counts in (15) and the eigenvalues \(2,-1\) give \(2^p-1\) words including the empty support.
Thus every residue occurs once.
Collecting repeated powers and carrying identical signs cyclically terminates by strict decrease of the number of terms.
This covers repeated powers and gives the support bound even with digits of absolute value two.

In the periodic series for \(d_i\), the term at \(i-b\) has numerator coefficient \(2^{p-1-b}\), as required for \(2^{-i-1}\rho\).
The zero-digit bound \(1/3\) and nonzero-digit tail bound \(1/6\) separate the two cases since \(3\nmid D\).
The predecessor of a site with \(d_i>1/3\) has distance \(1-2d_i\).
The disjoint pairs cost at least \(1/5\) each by minimization at \(2/5\).
Centering can only decrease the norm and \(\|L_j\|=1\), while \(\|A_j\|,\|C_j\|\le3\).
Integrating the tangent inequality gives \((\|y\|_2+\|y'\|_2)^2\le2E_*/\pi^2\), yielding both constants of (3).
The binary difference \(2v_i-v_{i+1}=b_{i+1}-b_i\) gives (17) by the norm bound three.
A nonempty change set has even cardinality and two starting bits, while at zero changes the all-ones duplicate is omitted.
The zero parameter produces only zero lifts, residue and carry.

For (4), each Fourier factor is increasing in the cosine on \([-1,1]\) for \(0<t\le1/2\), with minimum \(1-2t+2t^4\ge0\).
The triangle inequality thus gives \(G_\rho(t)\le G_0(t)\), and on the budgeted terms \(t^{\sum b_i^2}\ge t^m\).
In \(G_0(t)\), apart from the zero word and the four constant nonzero words, the inverse carries lie in \(0,\pm1\) with runs of constant sign.
The squared norm of the digit word is the squared norm of the carries plus twice the squared norm of their first differences.
Each run of length \(a\) costs \(a+4\).
Independent choices of starts, lengths and signs include all valid configurations, yielding the stated majorant even though many choices conflict.
With \(t^5=m/(10p)\) the upper endpoint \(5p/16\) gives \(t=1/2\).
A nonzero zero-residue word costs at least five for \(p\ge7\), and \(m=0\) admits only the zero word.

At residue one, each of the \(r=\lfloor(m-1)/5\rfloor\) added pairs has its start and sign recoverable from the digit of magnitude two.
The last available start is \(p-2\), giving exactly the displayed binomial choice count for this construction.
The smallest numerator factor in that binomial coefficient is \(p-2r\).
The integral upper bound on \(\log r!\) then gives leading coefficient \(1/5\) when \(m\to\infty\) and \(m=o(p)\).
For \(m=\epsilon p\) at fixed positive \(\epsilon\le5/16\), \(r/p\to\epsilon/5\) gives the lower correction \(\log(1-2\epsilon/5)\) inside the parentheses, while the upper correction to one is \(O(\epsilon^{1/5})\).
Both contribute \(o(\epsilon)\) after multiplication by \(\epsilon/5\) and subsequent passage to zero.

For (4a), \(w=W(\rho)\) is the minimum squared digit cost.
The fixed disjoint pairs leave at least \(p/4\) choices of pairs avoiding the original support, sufficient for the lower bound with \(r=\lfloor(m-w)/5\rfloor\), including \(r=0\).
For the upper bound \(\|A_1c\|_2\ge\|c\|_2\) gives at most \(4m<p\) occupied carry sites.
Applying just one run to the original word preserves the alphabet and residue, so its excess cost is nonnegative separately.
An extended run missing the support pays for both boundary jumps and at least one occupied site, costing at least five.
At most \(r\) such starts are free.
The other runs mark distinct sites in the original support, possibly at the trailing zero of the carry run, giving at most \(2^w\) subsets.
In the cyclic reconstruction the ordered marked sites and free starts, lengths, offsets and signed entries determine the runs even across the cut.
Partial sums of lengths and the offset choices each cost at most \(2^{4m}\), and there are at most \(6^{4m}\) choices of values.
Weighting the free-start sum by \((m/p)^a\) gives the factor \((p/m)^r e^m\).
The remaining logarithmic cost together with \(m\) is at most \((\log 2+4\log24+1)m<15m\).
This also proves the stated restriction when \(m-w<5\).

For (17a), the inverse series gives the nonadjacent lift bounds \(2/3\) and \(1/3\).
The forward coefficient of \(L_j\) is \(-1/2\) and the backward coefficients starting at offset zero are \(3\cdot2^{-b}/4\).
Their absolute sum is two, giving \(|c_t|\le2\) and \(|c_t|\le1\) off the support by integrality.
If the six sites miss \(I\), the tail after offset four costs at most \(3/128\).
Adding \(1/8\) leaves a strict bound below \(1/6\), forcing a zero difference carry off the support by centering.
There are at most \(6|I|\) remaining off-support locations, so \(5^{W(\rho)}3^{6|I|}\) is an upper count.
Using \(|I|\le256E(w)/\pi^2\) for source \(w\) and both endpoint costs gives the stated logarithmic bound.
An unspecified common set must still be counted once and each residue must still be given.

### Counting orbits and charging product coincidences

The map \(r\mapsto\Gamma rw_0\) has fibers the cosets of \(\Gamma H_{w_0}\).
Each resulting orbit has \(2p\) elements of equal action.
Uniform bits indexed by occurrences have uniform conditional law on each product fiber, including repeated or trivial generators.
Thus (18) charges the full multiplicity in the actual quotient.
Given the other bits, division by their product leaves the two masses \(\pi(v)/2,\pi(s_j^{-1}v)/2\) for the observation at \(v\).
This gives exactly \(\Theta_j\), including zero masses.
Conditioning on all other bits gives at most the chain-rule term conditioned on predecessors.
Adjoining \(X\) to the conditional entropy and using independence gives the upper bound \(H(X)+H(\eta\mid Z)\) in (19).

The positive weights on \(G\) contribute with multiplicity \(2p\) in the full sum.
Equation (15) of v76 on the very same law yields (20).
For the uniform cutoff law only the common support contributes to each conditional entropy, giving \((\log 2)o_j\) and (21).
An empty list contributes zero, and trivial generators alone lose the entire gain to \(\kappa_J\).
For (22) the directions must be counted without repetition.
A nonzero residue on an internal edge meets both doubled cutoff estimates, and (13) bounds all zero residues at the source.
This is a necessary test only.

### The primitive norm projection

Primitivity on \(R^\times\) means nontriviality on every kernel of reduction by one prime factor.
Surjectivity and the Chinese remainder decomposition identify these kernels with the full local unit group for \(e=1\) and the last principal units for \(e>1\).
In the split algebra the pullback is the product of two copies of the local character, separately primitive.
In the nonsplit residue field the norm is onto.
At higher nonsplit levels the valuation of a nonzero element is the smaller coefficient valuation, since division by that power of \(\ell\) leaves a unit.
Thus every nonzero ideal contains the last nonzero layer.
On that layer the norms of scalar units \(1+\ell^{e-1}t\) run through \(1+2\ell^{e-1}t\) modulo \(\ell^e\).
Since two is invertible, these norms cover the entire last scalar kernel and the primitive scalar character detects some such unit.

The coefficient pairing is perfect over \(R\).
An ideal in the additive kernel would pair trivially with every multiplier, so even the restrictions to individual local factors are primitive.
For a nonunit argument, take a factor in which the argument vanishes at level one or is divisible by \(\ell\) at higher level.
A unit detected by the local multiplicative character, chosen in the last kernel at higher level and extended by one elsewhere, fixes the argument.
This forces the Gauss sum to vanish, including when just one split component fails.
A unit argument instead gives the conjugate multiplier.
Orthogonality over all of \(B\) leaves \(|B|\,|B^\times|\) in the squared sum, so \(|\mathcal G(1)|=\sqrt{|B|}=M\).

Each independent bit pair gives the squared cosine, producing the full exponent \(k\) in (1).
The expectation of \(\mathcal G(V)\) therefore pairs \(B_k\) with \(\chi\) and \(A\) with \(\overline\chi\) times \(\mathcal G(1)\).
The masses in \(A\) retain their original probabilities without conditioning on \(N(V)\) being a unit.
Closure under conjugation and division by \(\varphi(M)\) in the squared character sum give exactly (23) in counting measure.
Nonnegative unit-fiber weights omit the term one at \(w=0\).
The translation eigenfunctions span the finite function space by successive diagonalization, with each eigenfunction determined up to scale by its character.
The commuting kernel averages project onto the characters descending one level.
Their complementary product keeps precisely the primitive characters because every proper divisor divides some \(M/\ell\).
Each product of averages in the expansion averages over the reduction kernel of size \(\varphi(M)/\varphi(m_J)\).
Pairing the averaged function with \(A\) gives the coefficient and the two unit restrictions of (24), also at \(m_J=1\).
This checks the prime subtraction and the annihilation of functions inflated from proper divisors at composite \(M\).

### Dependency chain and limits

The first 38,950 bytes of v76 through line 628 reproduce the SHA-256 recorded by R2020.
I used its independent coverage for the unchanged inputs to (4), (13), (15), (20) and (28) of v76 and checked the interfaces directly.
The pre-decision prefixes of v35 and C910 v16 match R1890 and R1668.
For v66 the R2008 digest through line 472 is reproduced by reversing only the Tonelli attribution wording on line 171 in memory.
The cited nonnegative integration rule applies to the measurable mixtures and sums.

For fixed \(P,k\) the negative logarithm of the unreduced collision probability is subadditive by independent block collisions.
The principal index in the power basis is the same absolute field norm as in the maximal order.
It has logarithm \(n\mu+O_P(\log(2n))\), since a neutral conjugate is nontorsion and Wus02 gives the polynomial distance bound.
The half-open cells of v76 (11) have product of strict difference bounds equal to the ideal index, including both conjugate factors at complex places.
Thus merging evaluations costs at most a polynomial factor at fixed \(P,k\).
Orthogonality gives \(Z_n(2k)\), with the trivial term included.

For C899 v5 the trace resultant squared is the absolute norm of \(\Phi_p(\alpha)\).
The simultaneous maximum follows by combining local classes.
Away from finitely many bad characteristics a unique highest valuation is Frobenius-fixed, while a tie is covered by twice the sum of pairwise minima.
For independent conjugate powers CZ05 bounds the normalized finite-place overlap by an arbitrarily small multiple of \(p\) outside finitely many pairs in the fixed field.
For dependent representatives of different inverse pairs equality of positive heights leaves a nontrivial torsion twist, with bounded nonzero difference from one after powering at all large primes.
This yields \(2\log M=(p-1)\mu+o_P(p)\) and the prime classes used here.
The dual image of the surjection \(R_p\to B\) has index \(|R_p|/M^2=\exp(o_P(p))\) in the notation of v76.
Merging masses and comparing both group sizes gives (4) of v76 for any maximizing choices.
The last companion column contains all nonleading coefficients up to sign and has rank \(g\) on the reciprocal perturbations of C910 v16.
Even the varying pairs \((M,a)\) distinguish the input at that degree, since a different monic trace polynomial would give a fixed nonzero Bézout integer divisible by the unbounded moduli.
This argument needs no power-degree hypothesis for the finite theorems.

For the upper bound in v76 (28) the full mask in v66 suffices.
Reflection gives \(s_i=\frac12\log(D_{i+1}/D_i)\ge\mu\) for the Gram determinants of v66, and the Taylor rows give total excess \(O_P(\log(2n))\).
Monotonicity then puts the leverage eventually at most \(1/2\) in the strict measure range.
The central and two tail bounds give the logarithmic factor \(-s_i+L_r(s_i)\), with summable derivative majorant at fixed \(r\).
The opposite translations cancel the cross terms on disjoint ellipsoids, whose reciprocal volume costs \(n\mu+O_P(\log(2n))\) in the logarithm.
At \(r=2k\) this gives \(\Delta_k(P)\le L_{2k}(\mu)\).
For \(0<\mu\le1/100\), \(e^{2\mu}-1\le3\mu\) bounds the geometric ratio by \(\exp(-k/(54\mu))<1/2\), giving the factor four and the stated degree exponent.

In (25) the action costs \(kpu=p\gamma\).
The entropy bound already forces at least \(\exp(2p\gamma)\) sign-and-shift orbits on the chosen orbit of \(H\).
In (26) the unit weight sum dominates the projected norm.
Sorting at most \(M^2\) positive weights and using the harmonic sum gives a threshold with the stated divisor \(1+2\log M\), whose logarithm is \(o_P(p)\).
For (27) the mean actual internal degree is \(\sum_j o_j\).
At a source with degree at least the mean, at most \(C_P(p)\) directions have zero residue.
Each remaining fixed carry occurs at most \(K_P(p)\) times, giving a lower bound of order \(p/\log p\) at fixed input and exponent along sufficiently large successful primes.
One such source does not imply the required mean.

At bounded degree the coefficient ceiling from multiplicative measure at most two gives attainment of the positive minimum.
A strict decrease below \(\log\theta_0\) forces degree \(d\), unit content, unit leading and constant coefficients and irreducibility by removal of zero roots and comparison with positive-measure factors.
After normalization Smy71 gives reciprocity at the strict threshold, and positivity excludes torsion.
Thus failure of the full gap would give shrinking eligible records of unbounded degree.
For each record fix \(k=\lceil\log d\rceil\) before taking the prime limit.
Success of either test along unbounded primes gives \(\Delta_k(P)\ge d^{-A_0}\) by extending the successful maximizing choices.
Along shrinking records \(4d^{-1/(54\mu)}=o(d^{-A_0})\) for any fixed \(A_0\).
The contradiction still works on the stated subsequence with a common exponent there.
No uniform finite-period error in the degree is used.

Negating the uniform sufficient assertion gives for every \(A_0>0,d_0\ge2\) with integral \(d_0\) some eligible record of degree at least \(d_0\) with simultaneous eventual failure.
Beyond a cutoff for that record, at every prime and every maximizing root (26) reverses strictly and every nonzero seed and admissible set has empty \(F\) or strict reversal of (25).
For a single test only its own failure is needed.
These quantifiers impose no convergence to zero of the measures.

### Sources and limits of inspection

The mathematical source uses are supported at the scopes bound below.
I checked the retained originals for Smy08, Con26d, Li26, MT10, BV04, HHK+09, vL82, Lev18 and Nic21 against the cited passages.
I accept the monic Eisenstein criterion and the established inputs through v76 at the recorded scopes, reusing the Wus02, CZ05, Smy71 and Tao11 source checks.
I did not independently audit whole external proofs or undertake proof-assistant verification.

HHK+09 Lemma 4.2 allows arbitrary integer differences at radix two and length \(p\).
The scan of vL82 gives the cyclic uniqueness exception \(3\rho=0\ne\rho\) and the modular weight count in the middle third, with no possible exception or endpoint here.
Uniqueness is confined to the nonadjacent forms.
The candidate identifies both works and passages unambiguously but omits their canonical citation keys HHK+09 and vL82 in the text.
Both keys have bibliography entries and edition notes.
This is a citation-format qualification only.

Lev18 counts directed edges for distinct generators, with direct-sum independence in Theorem 2 and a quadratic bound in the internal fraction under dissociativity in §5.
Neither hypothesis enters (19).
Nic21 Lemma 5.1(ii) concerns a local ring and two primitive characters.
Part (i) concerns a primitive additive character, so it alone would not justify vanishing at a nonunit multiplier.
The argument in v80 supplies the pullback, vanishing and projection calculations itself.
The earlier doubling calculation and the parametrizations in v77 supply comparisons only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v80 theorems](../../claims/Yin_C_G0933_v80.md#statement) | Full hypotheses and conclusions, dual parameters, (1)–(4a), both finite tests and their limits. |
| [Finding](#finding) | [C933 v80 provenance](../../claims/Yin_C_G0933_v80.md#origin) | Opening summary, motivation and attribution as stated, without independent verification of the development history. |
| [Finding](#finding) | [C933 v80 coordinates](../../claims/Yin_C_G0933_v80.md#proof) | Pairing, shift, conjugation, (5), local splitting, unit fibers, stabilizers and chart coverage. |
| [Finding](#finding) | [C933 v80 decimations](../../claims/Yin_C_G0933_v80.md#decimations) | All directions in (6)–(12), exceptional count, recovery at common factors, inverse, centering and doubling. |
| [Finding](#finding) | [C933 v80 denominators](../../claims/Yin_C_G0933_v80.md#denominators) | Comaximality, (13)–(14), distinct sources, fixed vectors, arbitrary paths and the sparse nonzero-step limit. |
| [Finding](#finding) | [C933 v80 signed weight](../../claims/Yin_C_G0933_v80.md#binary) | Cyclic existence, minimum and count, (15)–(17), constants in (3) and ordinary bit changes. |
| [Finding](#finding) | [C933 v80 word counts](../../claims/Yin_C_G0933_v80.md#counts) | Fourier positivity, zero residue, (4), sharpness at one and both orders of the sparse limits. |
| [Finding](#finding) | [C933 v80 fixed weight](../../claims/Yin_C_G0933_v80.md#fixed-weight) | Both sides of (4a), all budgets and weights in range, disjoint extensions and reconstruction. |
| [Finding](#finding) | [C933 v80 locations](../../claims/Yin_C_G0933_v80.md#locations) | Series coefficients, strict margins, (17a), common source set and conditional number of actual vectors. |
| [Finding](#finding) | [C933 v80 overlaps](../../claims/Yin_C_G0933_v80.md#overlaps) | Quotient and stabilizer, product fibers, arbitrary laws, lists versus sets and (18)–(22). |
| [Finding](#finding) | [C933 v80 norm law](../../claims/Yin_C_G0933_v80.md#gauss) | All prime powers and products, primitive pullback, nonunit vanishing, exact normalization and projection in (23)–(24). |
| [Finding](#finding) | [C933 v80 records](../../claims/Yin_C_G0933_v80.md#records) | Tests (25)–(26), counting losses, (27), full quantifiers, both implications to the gap and exact negations. |
| [Finding](#finding) | [C933 v80 inputs](../../claims/Yin_C_G0933_v80.md#inputs) | Identification and role of each dependency and comparison, source passages and stated inspection limits. |
| [Finding](#finding) | [C933 v76 collision rate](../../claims/Yin_C_G0933_v76.md#statement) | Definitions and (1)–(4), sign convention, injection, every maximizing choice and fixed-power limit. |
| [Finding](#finding) | [C933 v76 reduction](../../claims/Yin_C_G0933_v76.md#proof) | Block concatenation, original order, (10)–(12), strict cell sizes, merging and the exponent of the cosine. |
| [Finding](#finding) | [C933 v76 modulus](../../claims/Yin_C_G0933_v76.md#modulus) | Trace degree, (13), prime restrictions, dual index, full rank and identification at unbounded periods. |
| [Finding](#finding) | [C933 v76 notation](../../claims/Yin_C_G0933_v76.md#entropy) | Definition of the error series and finite Shannon entropy only. |
| [Finding](#finding) | [C933 v76 entropy](../../claims/Yin_C_G0933_v76.md#masked) | Positive-weight bound (15), chain rule and conditioning for finite laws. |
| [Finding](#finding) | [C933 v76 chart](../../claims/Yin_C_G0933_v76.md#family) | Roots at all prime divisors, norm-one chart and inverse in (20), exclusions in (21). |
| [Finding](#finding) | [C933 v76 comparison](../../claims/Yin_C_G0933_v76.md#test) | Harmonic comparison (23) for one family, compared with the full unit sum. |
| [Finding](#finding) | [C933 v76 records](../../claims/Yin_C_G0933_v76.md#records) | Strict positive minimum, reciprocal units, (27)–(28), fixed-input limit before changing degree. |
| [Finding](#finding) | [C933 v76 inputs](../../claims/Yin_C_G0933_v76.md#inputs) | Dependencies for the collision rate, elementary entropy identities and strict record bound. |
| [Finding](#finding) | [C933 v76 selection](../../claims/Yin_C_G0933_v76.md#decision-two-coordinates-and-entropy-growth) | Selected proof and R2020 coverage for those parts only. |
| [Finding](#finding) | [C899 v5 modulus](../../claims/Yin_C_G0899_v5.md#statement) | Reciprocal case of (1), representatives, all large primes and prime classes. |
| [Finding](#finding) | [C899 v5 local roots](../../claims/Yin_C_G0899_v5.md#local) | Relative degree two, simultaneous maximum, Frobenius and normalization in (2). |
| [Finding](#finding) | [C899 v5 overlap](../../claims/Yin_C_G0899_v5.md#overlap) | Independent pairs at fixed field and bounded torsion twists after inverse pairing. |
| [Finding](#finding) | [C899 v5 selection](../../claims/Yin_C_G0899_v5.md#decision-common-root-modulus-reviewed) | Adoption of the modulus argument, excluding the optional screening criterion. |
| [Finding](#finding) | [C345 v578 domain](../../claims/Yin_C_G0345_v578.md#statement) | Nontorsion units and the maximal-order period ideal. |
| [Finding](#finding) | [C345 v578 norm](../../claims/Yin_C_G0345_v578.md#quotient) | Period norm growth at all embeddings, transferred only as a determinant. |
| [Finding](#finding) | [C345 v578 selection](../../claims/Yin_C_G0345_v578.md#decision-conductor-density-reviewed) | Selection for the fixed-unit norm bound. |
| [Finding](#finding) | [C933 v66 pressure](../../claims/Yin_C_G0933_v66.md#statement) | Measure range and (1), (5)–(6) with the full mask at twice the fixed power. |
| [Finding](#finding) | [C933 v66 majorants](../../claims/Yin_C_G0933_v66.md#proof) | Centered cosine, density ratio, leverage, central interval and tails in (7)–(10). |
| [Finding](#finding) | [C933 v66 integration order](../../claims/Yin_C_G0933_v66.md#omissions) | Positive mixture and the attribution for nonnegative integration at (11). |
| [Finding](#finding) | [C933 v66 Gram ratios](../../claims/Yin_C_G0933_v66.md#gram) | Full polynomial, kernel bases, monotonicity and reflection in (12). |
| [Finding](#finding) | [C933 v66 determinant](../../claims/Yin_C_G0933_v66.md#taylor) | Taylor evaluations, polynomial factor in (13) and leverage cutoff. |
| [Finding](#finding) | [C933 v66 iteration](../../claims/Yin_C_G0933_v66.md#iteration) | Mass bound, summable derivative estimate and fixed-input remainder in (14)–(15). |
| [Finding](#finding) | [C933 v66 characters](../../claims/Yin_C_G0933_v66.md#periodic) | Finite dual and orthogonality, recurrence and disjointness of centers. |
| [Finding](#finding) | [C933 v66 ellipsoids](../../claims/Yin_C_G0933_v66.md#integration) | Opposite shifts, volume and (16) leading to the full-mask upper limit. |
| [Finding](#finding) | [C933 v66 selection](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Adoption of the periodic estimate and extent of the later attribution. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Attainment in (9), all integer competitors, shrinking records and strict reciprocity threshold. |
| [Finding](#finding) | [C933 v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selected record reduction only. |
| [Finding](#finding) | [C910 v16 domain](../../claims/Yin_C_G0910_v16.md#statement) | Hypotheses of the denominator theorem distinguished from the observation convention. |
| [Finding](#finding) | [C910 v16 rank](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank on the reciprocal perturbations of dimension g. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Boundary of the deficient-rank comparison. |
| [Finding](#finding) | [C933 v77 comparison](../../claims/Yin_C_G0933_v77.md#statement) | Polynomial parametrizations as motivation only. |
| [Finding](#finding) | [L462 v298](../../ledger/Yin_L_G0462_v298.md#orbit) | Doubling ratio compared with (12), without any field assumption on the binary modulus. |
| [Finding](#finding) | [L462 v42](../../ledger/Yin_L_G0462_v42.md#substitution) | Fixed-input positive-sign instance of (2) used for the trace resultant. |
| [Finding](#finding) | [R2020](Yin_R_G2020_v1.md#finding) | Independent coverage of the v76 prefix, collision rate, maximal modulus, entropy facts, chart and growing-power bound. |
| [Finding](#finding) | [R1114 v80](Yin_R_G1114_v80.md#common-root-modulus-review) | Independent coverage of local exponents and the reciprocal overlap argument. |
| [Finding](#finding) | [R562 v715](Yin_R_G0562_v715.md#finding) | Independent verification of the full period norm at a fixed unit. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Independent coverage of the moving Gaussian, Gram determinant, iteration and fixed-power estimate through (16). |
| [Finding](#finding) | [R2008 periodic calculation](Yin_R_G2008_v1.md#periodic-characters-and-pressure) | Duality, disjoint centers, symmetric averaging and the pressure limit. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent relationship and binding for the record argument in v35. |
| [Finding](#finding) | [R1890 record calculation](Yin_R_G1890_v1.md#records-and-the-variable-rank) | Strict minima among all integer polynomials and the use of Smy71. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent review of the reciprocal observation convention. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Product convention, multiplicity and difference between total measure and absolute height. |
| [Finding](#finding) | [Smy08 original](../../literature/pdf/Smy08.pdf#page=1) | ArXiv math/0701397v2, printed p. 322, (1)–(2) for the product formula. |
| [Finding](#finding) | [Con26d edition](../literature/Con26d/readme.md#yin-source-edition) | Identification of the undated author notes. |
| [Finding](#finding) | [Con26d inspection](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic criterion, recorded proof inspection and restriction to the corrected statement. |
| [Finding](#finding) | [Con26d original](../../literature/pdf/Con26d--author.pdf#page=3) | Theorem 4.1 on pp. 3–4 and its monicity and constant-term hypotheses. |
| [Finding](#finding) | [Li26 entropy](../literature/Li26/Yin_U001.md#li26-positive-order-comparison) | Natural-log convention and the Shannon case only. |
| [Finding](#finding) | [Li26 original](../../literature/pdf/Li26.pdf#page=1) | ArXiv 2609.01529v2, p. 1, discrete entropy definitions. |
| [Finding](#finding) | [MT10 edition](../literature/MT10/readme.md#edition) | Madiman and Tetali, arXiv:0901.0044v2. |
| [Finding](#finding) | [MT10 original](../../literature/pdf/MT10--arxiv-v2.pdf#page=4) | Lemma IV, (5), ordered chain rule and joint entropy specialization on pp. 4–5. |
| [Finding](#finding) | [BV04 edition](../literature/BV04/readme.md) | Seventh printing with corrections. |
| [Finding](#finding) | [BV04 original](../../literature/pdf/BV04.pdf#page=91) | Printed p. 77, §3.1.8 including (3.5) on finite positive arguments. |
| [Finding](#finding) | [HHK+09 edition](../literature/HHK%2B09/readme.md#edition) | ArXiv 0803.2878v1 and its pagination. |
| [Finding](#finding) | [HHK+09 algorithm](../../literature/pdf/HHK%2B09--arxiv-v1.pdf#page=15) | Section 4, Theorem 4.1 and (30)–(32), graph and carry context. |
| [Finding](#finding) | [HHK+09 integer differences](../../literature/pdf/HHK%2B09--arxiv-v1.pdf#page=16) | Lemma 4.2, (33)–(34), periodic integer carries and uniqueness at radix two. |
| [Finding](#finding) | [vL82 edition](../literature/vL82/readme.md#edition) | Chapter 10 of the 1982 edition and the pagination of the Leiden scan. |
| [Finding](#finding) | [vL82 modular weight](../../literature/pdf/vL82--leiden.pdf#page=1) | Chapter title and modular distance and weight on printed pp. 122–123. |
| [Finding](#finding) | [vL82 adjacency](../../literature/pdf/vL82--leiden.pdf#page=2) | Printed pp. 124–125, modulus and the admissible digit pair at radix two. |
| [Finding](#finding) | [vL82 cyclic form](../../literature/pdf/vL82--leiden.pdf#page=3) | Printed pp. 126–127, especially §10.2 (10.2.6)–(10.2.10), uniqueness, exception, weight and middle-third criterion. |
| [Finding](#finding) | [Lev18 edition](../literature/Lev18/readme.md#edition) | ArXiv 1709.05539v2 and article identity. |
| [Finding](#finding) | [Lev18 boundary](../../literature/pdf/Lev18--arxiv-v2.pdf#page=1) | Directed boundary and complementary internal edge count for distinct generators. |
| [Finding](#finding) | [Lev18 independence](../../literature/pdf/Lev18--arxiv-v2.pdf#page=3) | Direct-sum condition of Theorem 2. |
| [Finding](#finding) | [Lev18 dissociativity](../../literature/pdf/Lev18--arxiv-v2.pdf#page=4) | Definition by distinct subset sums. |
| [Finding](#finding) | [Lev18 remark](../../literature/pdf/Lev18--arxiv-v2.pdf#page=10) | Section 5, quadratic dependence under dissociativity, for comparison. |
| [Finding](#finding) | [Nic21 edition](../literature/Nic21/readme.md#edition) | ArXiv 1910.00165v1 and local scope. |
| [Finding](#finding) | [Nic21 characters](../../literature/pdf/Nic21--arxiv-v1.pdf#page=4) | Sections 1.2 and 2.1, orthogonality and additive conductor. |
| [Finding](#finding) | [Nic21 primitivity](../../literature/pdf/Nic21--arxiv-v1.pdf#page=8) | Section 4.1, local multiplicative conductor and trivial character convention. |
| [Finding](#finding) | [Nic21 Gauss sum](../../literature/pdf/Nic21--arxiv-v1.pdf#page=9) | Section 5, definition as a sum over units. |
| [Finding](#finding) | [Nic21 local lemma](../../literature/pdf/Nic21--arxiv-v1.pdf#page=10) | Local hypothesis and Lemma 5.1(i)–(ii), especially the two primitive characters in (ii). |
| [Finding](#finding) | [Wus02 statement](../literature/Wus02/Yin_U001.md#wus02-u001) | Recorded complex logarithmic form with integer coefficients and nonvanishing. |
| [Finding](#finding) | [Wus02 specialization](../literature/Wus02/Yin_U001.md#unit-circle) | Polynomial lower bound on distance at fixed neutral conjugates. |
| [Finding](#finding) | [CZ05 unit](../literature/CZ05/Yin_U001.md#cz05-u001) | Ordinary units in the fixed splitting field. |
| [Finding](#finding) | [CZ05 overlap](../literature/CZ05/Yin_U001.md#s-unit-gcd) | Proposition 2, (2.8), finite exceptions, sign and normalization at finite places. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Scope of primary inspection and endpoint qualification. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, monic irreducible input, exclusions and strict reciprocity threshold. |
| [Finding](#finding) | [Smy71 applicability](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Nonzero constant coefficient and irrelevance of the endpoint qualification. |
| [Finding](#finding) | [Tao11 integration](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 for measurable nonnegative integrands on sigma-finite products. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Canonical entries for the nine directly checked works and identification of the editions used. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active assignment and selected scope. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted positive total measure and completion criteria. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Identity and scope of the common question. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials, unbounded degree and coefficients and the two alternatives. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 16 December 2026 UTC collective Fourier question, original arithmetic data, same law and order of limits. |
