---
author: Yin
---

# Congruence minima and repeated prime ideals in returns for C933 v45

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T21:20 UTC I found the full [statement and argument of C933 v45](../../claims/Yin_C_G0933_v45.md#statement) supported at the stated scope.
This includes the uniform bounds (1)–(3), the refinements through (20) and the implications and negations concerning (21).
The supply assertion in (21) remains a proposal.
The argument gives neither a uniform Mahler gap nor a sequence of positive total logarithmic measures tending to zero.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue, defense or prior verdict on v45.
I received the fixed input, scope, Task selection and restriction to the audited external statement of Ope26u.
Before inspection I verified the working SHA-256 `5B44B9612A8DAED87F4F99033FAAD783B809B6CA1EF8F2C2219274E215A9C5F6`.
This finding covers all 741 lines and 45,675 bytes before any decision append.
I read the applicable rules and Task materials, worked through the candidate and the necessary mathematical statements and arguments, and formed my first findings before consulting earlier project verdicts.
The candidate itself identifies the provenance and scopes of earlier checks.
I then compared the allocation, source evidence, selected dependency decisions and actual review bindings with the uses below.
I found no local mathematics erratum.
This finding makes no Claim or Task decision.

### Arithmetic data and uniformity

The last column of multiplication by the marked generator lists the negatives of all nonleading coefficients in order.
Its variation recovers every coefficient of a reciprocal perturbation, including the middle one, hence has rank \(g\) at degree \(2g\).
The input retains the entire polynomial even if \(U\) has smaller degree.
This confirms the observation requirement independently of what the scalar minimum reveals.

For a nonzero integral ideal the excess is the sum of \((v_{\mathfrak p}-1)_+\) with weights \(\log\mathrm N\mathfrak p/D\).
It is nondecreasing under divisibility, including when a prime is repeated in several factors.
On extending an ideal the local contributions to \(L\) acquire factors \(ef\), and those to the radical acquire only \(f\).
Summing over the primes above each prime and dividing by the new degree preserves \(L\) and cannot increase the radical.
This applies in ramified and nonnormal extensions and gives the asserted rational radical bound for \(qO\).

For a rational basis chosen from the spanning integral products of two conjugates, the squared absolute embedding determinant equals the absolute field discriminant times the square of the lattice index.
Each generator contributes \((d-1)\mu/d\) to the mean logarithmic row bound, since all its embeddings extend equally often.
Squaring the determinant bound gives (5) with \(4\mu\) sufficient, and keeping the power-basis index for one generator gives the second inequality.
The two real rows scaled by \(\sqrt2\) at a complex pair preserve the absolute determinant.
For \(\gamma=\kappa/(1+\kappa)\), Voutier applies at \(d\ge2\) and gives \(H\ge 2n^\gamma/\log^3(3n)\).
As \(D\le d^2\), the choice \(u=\kappa/4\) gives
\[
 \frac{D^u(1+\delta_E)}{H}
 \ll n^{-\gamma/2}(1+\log^4(3n)).
\]
Here the contribution from \(\mu\) uses \(\mu/H=d/n\), so no upper bound on the measure is implicit.
This also gives the other error in (6), including bounded degrees.
The power height is computed with all embeddings of \(K\), preserving multiplicity after a degree drop.

### Moving coefficients and the minima

For (7) the pointwise coefficient estimate costs \(\log d+(d-1)h(\alpha)\) on averaging, and the embedding norm costs nothing extra.
A nonzero component has norm at least one by the integer coefficient or the absolute field norm bound.
For \(x=Vc-a\) with \(acx\ne0\), the three entries generate \(aO+cO\) since \(V\) is a unit.
At a prime dividing either coefficient, the sum of the two orders less their minimum pays for at least one radical contribution.
At every other charged prime \(x\) has positive order.
Thus the same \(g\) is subtracted in the height lower bound and the radical upper bound, giving
\[
 \Delta(x)-L(a)-L(c)\le \mathcal H-\operatorname{rad}_K([Vc:-a:-x]).
\]
Dividing (4) by \(1+\varepsilon\) gives the bound in (8) since the height is nonnegative and at most \(h(V)+T+\log2\).
Keeping the first two entries gives \(\mathcal H\ge h(Vc/a)\ge h(V)-T\), with \(h(a/c)\le T\) by integrality and the product formula.
For \(V=U\) and \(T=o(H)\), the lower limit of \(R_K(x)/H\) is at least \(1/(1+\varepsilon)\) for every fixed \(\varepsilon>0\).
The upper bound \(R_K(x)\le L(x)\le H+T+\log2\) then proves (9).
Equality \(Vc=a\ne0\) instead requires \(T\ge h(V)\).

Successive lifting from zero proves surjectivity of the difference map, giving index \([S:I]^s\).
The second row loses exactly \(d^{-1}\log[O:R+J]\) from \(M\), bounded by the power-basis index term in (5).
The other rows have no loss.
For \(2+\sqrt5\), the odd coefficient of \(\sqrt5\) in \(1+\sqrt5\) verifies the strict distinction between \(2R\) and \(R\cap2O\).
The ambient covolume per component is one in coefficient coordinates and \(\exp(d\delta_K/2)\) in the scaled embedding coordinates.
The Euclidean ball lies in each tuple ball, and its inscribed cube gives the factor \(l^{l/2}\) in dimension \(l\) by Minkowski's second theorem.
This proves (11) and the index upper bound by averaging.

In C933 v7 (4), \(m=s,\ x_i=U^i,\ t_i=0\) give the unit denominator ideal and archimedean maximum of mean \(sH\).
I checked the finite estimate through the image index and projected kernel volume.
The independent equations have rank \(sd\), the kernel has rank \(d\), and the volume is divided by the index of the actual image in the integral output coordinates.
The grouped Gram determinant contributes the square root of the sum of the squared conjugate moduli, with the denominator included once.
The two \(\sqrt d\) factors for the first minimum and conversion to coefficient length give the \(\log d\) term in addition to the grouped row cost.
Thus the error is at most \(s(d-1)h(\alpha)+(1+s/2)\log d+\frac12\log(s+1)\), and a single nonzero multiplier works for every component in \(R\).
For \(O\) the scaled lattice has covolume multiplied by \(\exp(dsH)\), since the expanding factor occurs twice at a complex place.
Its first minimum bounds every component of an exact progression.

Consequently any minimizing tuple has \(T\le sH+o(H)\), uniformly even for unbounded \(M/H\).
A zero entry propagates modulo \(I\) in both directions because the constant coefficient of \(P\) is a unit, so then \(T\ge M\).
With all entries nonzero, endpoint equality costs at least \(sH\).
If these nonzero endpoints fail that equality, their difference \(U^sa_0-a_s\) belongs to \(I\) by telescoping, so (8) for \(U^s\) gives \(M-\rho\le 2T+o(H)\).
Here the error divided by \(H\) is bounded in the limit by a constant times \(\varepsilon\) for fixed \(s\), before \(\varepsilon\) decreases.
Any nonzero step gives \(M\le H+T+\log2\), even if the endpoints agree.
These cases yield (1), and (2) follows by bounding the lower estimate using \((M-\rho)/2\) and the upper one using \(\iota\le M\).
For the unit ideal the minimum logarithm is zero.
For \(J=(U-1)O\), (9) gives \(M\sim\rho\sim H\) while the constant pair has cost zero.
At \(M\ge(s+1)H\) the lower bound reaches \(sH-o(H)\).
A fixed margin above the transition rules out any nonzero step for a minimizer, and below it the index bound saves \(s\eta H/(s+1)\) over an exact tuple up to \(o(H)\).
There is no assertion of exactness at equality.

### Successive minima, conjugates and simultaneous steps

A shortest pair spans a \(K\)-line of rational dimension \(d\).
Real independence of lattice vectors is rational independence in an integral basis, so a pair outside that line occurs by \(\lambda_{d+1}\).
The determinant is nonzero in \(I\) and its normalized log norm is bounded above by \(\log\lambda_1+\log\lambda_{d+1}+\log2+2(\log d+\mu)\).
This bounds the second half from below by \(M-t-o(H)\), while (2) bounds the first by \(t-o(H)\).
The two levels sum with multiplicity to \(dM\).
The total negative deviation is \(o(dH)\), and (11) bounds the signed deviation above by \(o(dH)\).
This proves (12) in mean absolute deviation, including arbitrarily large \(M/H\).

For (13) an unequal multiplier gives a unit \(V/U\ne1\) of height at most \((C+1)H\), also for negative exponents.
The unit triple in \(K(\beta_j)\) charges just the primes of \(V-U\).
Its height dominates \(h(V/U)\), while \(L_E(V-U)\le h(V/U)+\log2\).
Thus (4) and (6) give \(\Delta_E(V-U)=o(H)\) even for a torsion ratio.
At each positive order \(l\) of the extended modulus, the deficit in the required order of \(\mathfrak c\) is at most \(1+(v_{\mathfrak P}(U-V)-1)_+\).
This proves \(L(\mathfrak c)\ge M-\rho-o(H)\) using just one unequal multiplier, uniformly in the length of the list.
The shear \((c,a)\mapsto(c,a-Uc)\) takes the lattice onto \((S\cap\mathfrak c)\times I\).
Both original entries belong to \(\mathfrak c\), and contracting the ideal costs at most the index loss in (10).
This gives both lower bounds, while \(\mathfrak a\subseteq\mathfrak c\) and a shortest nonzero entry in \(I\) give the upper bounds.
Equal multipliers impose no extra condition, and transporting all data together preserves membership by isomorphism.

In (14) the first \(s+1\) coordinates are an invertible triangular transform of the \(w_i\).
The exceptional polynomial pulls back to a nonzero homogeneous polynomial, and the endpoints and steps ensure that all \(s+2\) entries are nonzero.
Partial sums and unit multiplication recover the ideal of the \(a_i\).
The sum of the endpoint orders less the minimum over all entries covers each radical contribution outside the step product.
The subtracted term is therefore the same \(g\) as in the height.
At an expanding embedding the first difference provides the factor \(|\sigma U|^{s-1}\) required for the other \(s-1\) steps.
At a contracting embedding the last difference needs no power factor.
This gives the stated product bound with \((s-1)(T+\log2)\), and the height costs at most \(sH+T+\log2\).
The cancellation of \(g\) therefore works with a single field error and with one radical for the entire product.

When all steps are nonzero, their product belongs to \(\mathfrak a^s\), whose excess is \(sM-\rho\).
For a nonexceptional tuple the right side of (14) is at most
\((s+1)b+\varepsilon(s+A_0+1)H+o(H)\) for fixed \(\varepsilon\) in (15).
Choosing the indicated \(\varepsilon\) excludes that tuple.
The endpoint and difference factors cover the zero cases, and removing the content after clearing denominators leaves \(W\) nonzero modulo every prime.
The equation depends on the fixed saving and size parameters.
When \(\rho=o(H)\) and \(b/H\) is bounded, a saving of a fixed positive multiple of \(H\) below \(s\iota/(s+1)\) implies (15) with some positive margin.

The diagonal change to \(\mathbf w\) is invertible modulo \(pR\).
For \(D=D_0\) homogeneity and base-\((D+1)\) digits keep distinct monomials distinct in \(W(v)\) before reduction by \(\bar P\).
In each coset the first coordinate distinguishes the \(p^l\) parameters.
The adjugate argument for \(D+1\) distinct zeros would annihilate the leading coefficient times the Vandermonde product.
The product before reduction is nonzero over \(\mathbb F_p[X]\), of degree at most \(D(D+1)^{s-1}+\binom{D+1}{2}(l-1)<d\) for large \(d\), since \(D\ge s+2\) and the second term is at most \(d/2\).
No cancellation of a potential zero divisor in the quotient is used.
This proves (16) for the ambient space even with repeated factors.
Coprimality with \([R:I]\) makes multiplication by \(p\) invertible on the lattice quotient, giving the asserted unrestricted image.
The fraction need not control a shortest vector or a relative fraction for a bad prime.

### Returns, overlap and counting

For a return the two sums defining \(y_j\) agree, and choosing the sum with nonexpanding terms bounds every conjugate by \(N\), including on the unit circle.
The later prefix multiplied by \(U\) minus the earlier prefix gives (17), with \(a=U^{-1}F(\alpha)\) and \(c=-G(\alpha)\) in (3).
When \(\log(2N)=o(H)\), equality with both cuts nonzero would require \(H\le\log N\).
Thus (9) applies, and \(dH=n\mu\) converts the difference of the two asymptotics to the unnormalized excess.
One zero cut leaves \(L(B(\alpha))\le\log N\) by unit invariance, so the excess conclusion persists.
Two zero cuts give zero, and eventually a zero block forces both cuts to vanish.
This proves the ideal divisibility test by monotonicity for the whole dividing product.

For (18), an order \(k\ge1\) in \(y\) gives at least \(ek-1\ge(e-1)k\) excess.
The remaining factor costs at most \(\deg Z\,h(\alpha)+\log\|Z\|_1\) by evaluation.
For a square with the stated restrictions on \(\deg Z\), \(\log\|Z\|_1\) and \(\log(2N)\), the resulting lower coefficient is \(\lambda/2\), giving the eventual quarter threshold from this bound only with a strict margin above \(\lambda=1/2\).
At \(\lambda=1/4\) the coefficient is \(1/8\), and the stated finite half-height difference suffices without an asymptotic comparison.

For (19) distinct ratios give a nonzero determinant \(c_i a_j-c_j a_i\) with conjugate moduli at most \(2N^2\).
Its log norm bounds the common prime weight of the two values.
Since \(r\le t\) and \(t\log(2N)=o(H)\), the pairwise subtraction costs \(O(r^2\log(2N))=o(rH)\).
Within one ratio, \(c_jx_i=c_ix_j\) makes any extra prime of \(x_i\) divide \(c_i\), costing at most \(t\log N=o(H)\) in total.
The uniform error of (9) applies to all selected pairs since each has \(T\le\log N\).
Summing over representatives gives the radical estimate, and summing the log norms over all \(t\) gives the excess with error \(o(tH)\), even for \(r=t\).
Equal values with different cuts would give a quotient of height at most \(\log(2N)\) equal to \(U\).
Reversing adjacent cuts negates the reversed block values, preserving their ideals under the hypotheses of (14).
For the cubic example neither possible rational root works and the real root between \(-2\) and \(-1\) ensures nontorsion.
Expansion of \(PG_b\) gives the two omitted and two added digits within the padded length for \(n\ge3\).
The identity \(\alpha-\alpha^3=1\) gives the common carry \(-1/(1-\alpha)\), so \(r=1\) and the asserted fixed-\(t\) excess follows.

In (20) a pair of carries determines the three differences from a fixed point of a fiber and hence the triple of evaluations.
Coordinate intervals of length \(1/2\) give complex diameter at most \(1/\sqrt2\), so the nonzero integral norm separates any two distinct carries.
The two carries cost at most \((12n+1)^{2d}\) choices.
Concatenation is onto, and \(2\log(12n+1)=o(H)\) rules out the proposed strict counting inequality when \(\iota\ge\eta H\).
For \(\Delta(\mathfrak a)\ge\eta H\), agreement of middle residues forces all three differences to vanish eventually.
The injectivity conclusion concerns evaluations, regardless of the number of digit representations.

### Records and logical scope

A failure of either uniform limit gives a fixed positive relative discrepancy on a subsequence.
The radical restriction belongs to (2), with the stronger integer condition for its stated corollary.
The excess estimate in (3) needs only a nonzero middle value on the specified returns.
Neither failure test assumes a shrinking measure.

At each bounded degree the coefficient bounds for multiplicative measure at most two give finiteness, and the constant two ensures attainment.
Failure of the full gap therefore forces strict decreases to zero.
Below \(\log2\), the leading coefficient and content have modulus one, a zero root is removable and the nonzero constant coefficient has modulus one.
Additivity rules out a proper factorization because one factor would have lower degree and positive measure at most that of the record.
Smyth's strict threshold gives reciprocity below \(\log\theta_0\).
If \(L=\mathbb Q(\alpha^j)\) were proper for \(j\ge1\), the conjugates over each embedding of \(L\) would have equal modulus.
Their product is the image of the relative norm \(\xi\) under that embedding, giving \(m(P)=[L:\mathbb Q(\xi)]m(\xi)\).
Its smaller degree and positive measure at most \(m(P)\) contradict the strict decrease even at equality.
This checks precisely the reduction used from v35.

A field isomorphism carrying the marked root to another root preserves each ideal weight.
Membership in \(2^m O\) gives at least \((m-1)\log2\) excess for a nonzero value, so the proposed dyadic condition has the correct normalization.
Since \(d\Delta(B(\alpha))/(n\mu)=\Delta(B(\alpha))/H\), (3) at \(\kappa=1\) excludes (21) throughout the window for every sufficiently large eligible record, should such records exist.
Either supply assertion would contradict the sequence forced by failure of the gap.
The exact negation of universal supply needs one eligible record for which every integer \(n\in[d^2,2d^2]\) and every admissible return with all three values nonzero give strict inequality \(d\Delta(B(\alpha))<n\mu/4\).
At a length with no admissible return the condition is vacuous.
A single such record would defeat the mechanism without refuting the uniform gap.
Negating the sequence assertion requires an actual shrinking sequence with an entire tail lacking witnesses.
No existence assertion of either kind follows from the exclusion.

### Source completeness and review limits

I found the source identifications and applicability sufficient.
I accept Ope26u, family 383, relative Theorem B at revision `0a7d702ba75db81ba09de7600adeefcd637588c1`, solely as external literature at the recorded statement and applicability scope of U001.
The equal-field substitution has ratio degree one and zero relative charge.
The exceptional polynomial in the first \(r\) entries precedes the choice of \(u\), and the constant precedes the field and the tuple.
Only \(r=2\) guarantees \(\Pi_r=1\).
Height and radical each have one degree normalization.
The current unit digest matches R1812 and R1818.
The former checks the unit triple and the latter covers triples and quadruples.
I checked the moving coefficients and the general fixed \(r=s+1\) application against U001 itself.
I made no Lean inspection, replay, independent verification of the external proof or assumption about minimality or effective degree of its exception.

The mathematical prefixes of C933 v2, v4, v7 and v35 match the digests in R1812, R1818, R1821 and R1890 respectively.
I used the finite part of v7, the returning sums of C212 and the record reduction of v35 at their selected scopes.
R515 is self-review of the norm argument, which I checked directly and compared with R1890.
I checked the determinant estimates and packing directly, using the earlier versions for the indicated comparisons.
I inspected the cited local passages of Sut21c, Mah64 and AR14 and reused the recorded Kra99 identification for the polynomial identity proved in v45.
I reused the other source units at the scopes below without re-auditing the original proofs.
The finite upper estimates, carry identity and packing count are independent of (4).
The additional arities enter through (14) and its consequences, with no growing-arity limit or exclusion of all exceptional tuples.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v45.md#statement) | Nontorsion units, full data, power height, fixed parameters, all uniformity and conclusions (1)–(3). |
| [Finding](#finding) | [Provenance](../../claims/Yin_C_G0933_v45.md#provenance) | Mathematical origin and comparison roles only. |
| [Finding](#finding) | [Ideal weights](../../claims/Yin_C_G0933_v45.md#weights) | Integer prime orders, absolute norms, normalization and monotonicity. |
| [Finding](#finding) | [Congruences](../../claims/Yin_C_G0933_v45.md#lattices) | All three rows, norms, minima, both bounds and transition assertions. |
| [Finding](#finding) | [Middle block](../../claims/Yin_C_G0933_v45.md#middle) | Nonvanishing, all terms of (3) and extension of the last estimate. |
| [Finding](#finding) | [Height conventions](../../claims/Yin_C_G0933_v45.md#proof) | Generated ideal, archimedean sum, radical and extension formulas. |
| [Finding](#finding) | [Field error](../../claims/Yin_C_G0933_v45.md#field) | Theorem (4), determinants (5), power-basis index, uniform (6) and order of limits. |
| [Finding](#finding) | [Moving differences](../../claims/Yin_C_G0933_v45.md#difference) | Estimates (7)–(9), ideal cancellation, two-coordinate height and equality case. |
| [Finding](#finding) | [Index and volume](../../claims/Yin_C_G0933_v45.md#index) | Surjection, (10)–(11), quadratic example and both exact progression constructions. |
| [Finding](#finding) | [Lower bounds](../../claims/Yin_C_G0933_v45.md#lower) | Zero entries, endpoint equality, step costs, (1)–(2), transitions and unrestricted radical example. |
| [Finding](#finding) | [Successive minima](../../claims/Yin_C_G0933_v45.md#successive) | Independence, determinant and two mean absolute errors in (12). |
| [Finding](#finding) | [Fixed pair](../../claims/Yin_C_G0933_v45.md#conjugates) | All cases of (13), varying finite lists, extension, contraction, index and transport. |
| [Finding](#finding) | [Progressions](../../claims/Yin_C_G0933_v45.md#progressions) | Triangular transformation, nonvanishing, product radical, local maxima and one field error in (14). |
| [Finding](#finding) | [Exceptional equation](../../claims/Yin_C_G0933_v45.md#exceptional) | Uniform (15), threshold, primitivity, reduction, ambient fraction (16) and limitations. |
| [Finding](#finding) | [Returns](../../claims/Yin_C_G0933_v45.md#returns) | Both cut formulas, (17), general lengths, all zero cases, (3) and divisibility. |
| [Finding](#finding) | [Repeated factors](../../claims/Yin_C_G0933_v45.md#factors) | Inequality (18), polynomial cost, square loss and quarter threshold. |
| [Finding](#finding) | [Several blocks](../../claims/Yin_C_G0933_v45.md#several) | Growing counts in (19), coincidence, overlap, identical cuts and reversal. |
| [Finding](#finding) | [Cubic example](../../claims/Yin_C_G0933_v45.md#example) | Irreducible unit, digits, padding, carries and repeated ratio. |
| [Finding](#finding) | [Counting](../../claims/Yin_C_G0933_v45.md#counting) | Evaluation fibers, (20), congruent middle values and eventual injectivity. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0933_v45.md#records) | Negations of limit assertions, record class, dyadic witness, (21), both supply quantifiers and consequences. |
| [Finding](#finding) | [Input scope](../../claims/Yin_C_G0933_v45.md#inputs) | Independence of finite steps, arities and record-specific use. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active selection and objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted total measure and completion criteria. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives for all nonzero integer polynomials, without completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 requirement to retain full arithmetic data, for context. |
| [Finding](#finding) | [Reciprocal data](../../claims/Yin_C_G0910_v16.md#observations) | Rational perturbation space and definition of rank. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the observation convention only. |
| [Finding](#finding) | [Periodic representatives](../../strategies/Yin_S_G0004.md#periodic-lifts) | Context for the comparison with prescribed moduli. |
| [Finding](#finding) | [Earlier lifts](../../claims/Yin_C_G0933_v40.md#lists) | Power minus one as modulus, for comparison. |
| [Finding](#finding) | [Partial agreement](../../claims/Yin_C_G0933_v42.md#weights) | Overlap with the same type of modulus, for comparison. |
| [Finding](#finding) | [Power order](../../claims/Yin_C_G0933_v44.md#local) | Distinction of the two orders, for comparison. |
| [Finding](#finding) | [Nonzero values](../../claims/Yin_C_G0933_v21.md#criterion) | Evaluation versus formal nonvanishing, for comparison. |
| [Finding](#finding) | [One generator](../../claims/Yin_C_G0933_v2.md#twists) | Determinant calculation in (7) with trivial twist only. |
| [Finding](#finding) | [Two generators](../../claims/Yin_C_G0933_v4.md#cost) | Integral products and row calculation in (7) only, rechecked for unrestricted measure. |
| [Finding](#finding) | [Finite cost setting](../../claims/Yin_C_G0933_v7.md#statement) | Unit, embedding and height conventions. |
| [Finding](#finding) | [Common denominator](../../claims/Yin_C_G0933_v7.md#tuple) | First line of (4) with powers of one unit and zero offsets. |
| [Finding](#finding) | [Tuple cost](../../claims/Yin_C_G0933_v7.md#tuple-cost) | Degree bound, simultaneous attainment, coefficient length, denominator ideal and error. |
| [Finding](#finding) | [Image index](../../claims/Yin_C_G0933_v7.md#index) | Actual integral kernel and image bound (9) for the finite upper estimate. |
| [Finding](#finding) | [Graph volume](../../claims/Yin_C_G0933_v7.md#volume) | Projection, embedding groups, (10)–(12) and conversion to coefficient length. |
| [Finding](#finding) | [Selected cost proof](../../claims/Yin_C_G0933_v7.md#decision-cost-of-common-denominators) | Selection of the finite estimate only. |
| [Finding](#finding) | [R1821](Yin_R_G1821_v1.md#finding) | Independent coverage of v7 (4), its finite proof and error. |
| [Finding](#finding) | [Returning paths](../../claims/Yin_C_G0212_v1.md#statement) | Part B for an algebraic unit and ternary digits, restricted to returns. |
| [Finding](#finding) | [Carry argument](../../claims/Yin_C_G0212_v1.md#argument) | Two representations of a returning state only. |
| [Finding](#finding) | [Carry identity](../../claims/Yin_C_G0212_v1.md#carry-state-bound) | Prefix, suffix, integrality and choice of embedding bound. |
| [Finding](#finding) | [Selected carry proof](../../claims/Yin_C_G0212_v1.md#decision-isolated-whole-review-20261023-m04) | Adoption of the returning-state argument and R800. |
| [Finding](#finding) | [R800](Yin_R_G0800_v1.md#fresh-c212-whole) | Independent check of returning paths only. |
| [Finding](#finding) | [Integral packing](../../claims/Yin_C_G0917_v191.md#proof) | Separation by integer norm, with the cell sizes of v45 checked directly. |
| [Finding](#finding) | [Grid argument](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Underlying real and complex cell separation only. |
| [Finding](#finding) | [R1887](Yin_R_G1887_v1.md#finding) | Independent check of the integer norm count in C917 v191 only. |
| [Finding](#finding) | [Strict record reduction](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), attainment, strict decreases, reciprocity, irreducibility and preservation of power degrees. |
| [Finding](#finding) | [Selected record proof](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the degree record reduction only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent finding and bindings concerning the record reduction. |
| [Finding](#finding) | [R1890 record argument](Yin_R_G1890_v1.md#records-and-the-variable-rank) | Strict minima and norm descent only, without the code estimates. |
| [Finding](#finding) | [Norm statement](../../claims/Yin_C_G0231_v1.md#statement) | Part D for degree-lowering powers of units. |
| [Finding](#finding) | [Norm argument](../../claims/Yin_C_G0231_v1.md#argument) | Only the retained proof of (17)–(19). |
| [Finding](#finding) | [Degree descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Relative norm, equal-modulus fibers and exact measure multiplicity. |
| [Finding](#finding) | [Selected descent](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Adoption of the norm argument with self-review. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the norm formula, compared with the direct calculation. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root multiplicities, leading coefficient, additivity, absolute height and field enlargement. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | Integer ideal orders and absolute prime norms, with residue degrees. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | Stacks Project Tag 09E8 for finite separable extensions at each prime. |
| [Finding](#finding) | [Sut21c norms](../../literature/pdf/Sut21c.pdf#page=4) | Lecture 6, p. 4, Propositions 6.6–6.7 for principal and multiplicative norms. |
| [Finding](#finding) | [Sut21c extension](../../literature/pdf/Sut21c.pdf#page=5) | Page 5, Theorem 6.10 and Corollary 6.11 for prime and extended ideal norms. |
| [Finding](#finding) | [Sut21c index](../../literature/pdf/Sut21c.pdf#page=7) | Pages 7–8, Proposition 6.12 for additive indices of ideals in rings of integers. |
| [Finding](#finding) | [Sut21c absolute norm](../../literature/pdf/Sut21c.pdf#page=8) | Page 8, Remark 6.13 for the positive generator and absolute principal norm. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383 revision and identified relative Theorem B. |
| [Finding](#finding) | [Ope26u-U001](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Audited external statement and applicability only. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Equation (1) for every fixed arity, quantifier order, relative degree one and no relative charge. |
| [Finding](#finding) | [Projective terms](../literature/Ope26u/Yin_U001.md#normalization) | Equation (2), finite minima, complex multiplicities, unequal orders and unit triples. |
| [Finding](#finding) | [External evidence](../literature/Ope26u/Yin_U001.md#evidence) | Recorded scope of external acceptance, with no local formal check. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Independent triple check in v2 at its unit and normalization scope. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Independent v4 check of triples and quadruples, including the exception and normalization. |
| [Finding](#finding) | [Mah64](../../literature/pdf/Mah64--reprint.pdf#page=2) | Lemma 1, original p. 257, complex determinant bound applied to the transpose. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2, manuscript p. 4, positive total logarithm for nontorsion units of degree at least two. |
| [Finding](#finding) | [Hen02](../literature/Hen02/Yin_U001.md#minima) | Theorem 1.3, preprint p. 2, successive minima in the appropriate Euclidean span. |
| [Finding](#finding) | [AR14](../../literature/pdf/AR14--arxiv-v2.pdf#page=1) | Section 1, pp. 1–2, deterministic Kronecker substitution with radix one above the degree. |
| [Finding](#finding) | [Kra99 identification](../../claims/Yin_C_G0917_v80.md#determinant) | Section 2.1, p. 5, (2.1) and the Vandermonde sign, for attribution. |
| [Finding](#finding) | [R1613](Yin_R_G1613_v1.md#finding) | Independent Kra99 comparison for the square determinant only. |
| [Finding](#finding) | [Smy71 statement](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict threshold for the monic irreducible minimizer. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded primary inspection of printed pp. 169–175. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Constant endpoint qualification and applicability to record units. |
