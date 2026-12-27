---
author: Yin
---

# Bounded traces, simultaneous conjugate products and the cost of rounding cosets

## Finding

At 2026-12-27T08:29 UTC I found no mathematical gap in the [statement of C933 v160](../../claims/Yin_C_G0933_v160.md#statement) or its argument through the final example and scope discussion.
The fixed polynomial conclusion holds for arbitrary bounded lists with repetition.
The varying polynomial estimates hold simultaneously on the primes defined by (2), and the direct coset bound is independent of the trace lower bound.
The implication for the unrestricted gap is conditional on a rounding construction that the candidate leaves open.
This finding covers the intermediate Claim only and makes no Task decision.

I reviewed the entire working file `mathematics/claims/Yin_C_G0933_v160.md` with SHA-256 `1E5C44DCB22DADAF96E0FC702327B8338FDD1DFA196DA14F4DC9C496F0859244`.
Sheng Yin is the human author of this record.
I worked as a separate Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, the original question, the main agent's startup facts and the points to test.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld, without development dialogue, author defenses or prior findings.
I then compared the fixed input decisions, relevant findings and local source inspections with the precise uses below.

### Bounded trace at fixed polynomial

A torsion root would make every root of the irreducible monic polynomial a root of unity, contradicting positive measure.
In particular all sampled denominators are nonzero.
For a sequence of counterexamples one may fix \(k\) by passage to a subsequence and bound \(L_n(U)\) by \(CJ^{2k}\) since each of the \(k\) factors is bounded by \(J\) at every embedding.
Negating the indices in the Fourier identity preserves the sum and the squared norm of the coefficients.
After the common integral shift, \(n\bar c^2\le |\sum_j c_j|/2\le\sum_j c_j^2/2\), using integrality in the last step.
Thus \(\sum_j c_j^2\le 2CJ^{2k}\), so a fixed nonempty list of nonzero coefficients suffices along a further subsequence.
The zero numerator already gives an integral fraction.

The single homomorphism on \(\mathbb Z^{q+k}\) records every joint relation, including relations between numerator and denominator exponents.
Eventual vanishing defines a saturated subgroup because a fixed nonzero multiplier is invertible at all sufficiently large prime orders.
A finite generating set makes the quotient map available simultaneously for all late indices.
Each denominator direction survives, so the free quotient has positive rank.
Each fixed nonzero quotient frequency survives eventually and then has primitive average \(-1/(n-1)\).
This frequency by frequency assertion suffices for each finite Laurent approximation.
For fixed \(\epsilon>0\) the geometric expansion has ratio at most \(1-\epsilon/M_0<1\), and the normalized discrete average is bounded by \(nL_n(y)/(n-1)\).
Each nonzero direction sends Haar probability to circle probability, even for an imprimitive direction.
The finite union of the factor zero sets is null, so monotone convergence after the discrete limit gives \(\int |R/T|^2\,d\nu\le C\).

The integral basis change for one direction gives \(Z_1^e\) with \(e>0\) and preserves Haar measure.
Orthogonality in the remaining variables gives the sum of the squared norms of the coefficient quotients, with just one term in rank one.
For any root \(\beta\) of \(P(X^e)\), the embedding sending \(\beta^e\) to a circle root extends to \(\mathbb Q(\beta)\).
Its image of \(\beta\) is a circle root of the same irreducible rational factor.
Separability and \(P(0)\ne0\) make all these roots simple.
A coefficient nonzero there would have squared quotient comparable to the inverse square of angular distance, which is not integrable.
Clearing a monomial preserves the vanishing, and the distinct rational factors together give the full monic divisor with integral quotient.
Multiplying \(R/T\) by the other bounded factors permits one application of (7).
After division the new fraction agrees almost everywhere with the original one, so the same test consumes every occurrence even when substitutions have common factors.
Evaluation of the integral Laurent quotient at the simultaneous character for \(\ell=1\) lies in \(O\), contradicting the counterexample sequence.

For the quartic in the example, division by \(X^2\) gives \(T^2-T-3\).
The larger root exceeds two and its conjugate lies in \((-2,2)\).
A solution of \(X^2-TX+1=0\) in the real quadratic field would have a real image at the other embedding, impossible there.
Since \(T=X+X^{-1}\), the degree is four, and the two pairs give both positive measure and a circle root.
The compactness argument fixes the polynomial and the bound on list length throughout.

### Strict records and the exceptional primes

At bounded degree the coefficient bounds at multiplicative measure at most two give finiteness, and the constant two is an admissible competitor.
Failure of the full gap therefore yields strict drops to zero at unbounded degrees.
Below \(\log 2\) the leading coefficient has absolute value one, and deleting a zero root or selecting a proper positive measure factor would contradict the strict drop.
The nonzero constant coefficient also has absolute value one.
For the monic minimizer Smyth's strict threshold gives reciprocity eventually, hence constant coefficient one and even degree by inverse pairing without fixed roots.
For any such shrinking sequence a root has degree \(d\), is nonzero and has infinite order.
Voutier's Corollary 2 bounds the total measure \(\mu=d\,h(\alpha)>2/\log^3(3d)\).
In particular \(B=O(\log^{3/4}(3d))\) and \(\log B=O(\log\log(3d))\).
With \(d^3<n\le\kappa d^3\) these bounds give both limits in (8) involving \(\log n\).

Write \(N=d^3\), \(W_0=\log(2+1/\mu)\) and let \(p_N\) count all primes in \((N,\kappa N]\).
In v154 the parameter \(\eta_N=W_0^2\log(2N)(d\log(2d)/(N\mu)+d/\sqrt N)\) tends to zero since it is
\[
 O\left((\log\log(3d))^2
       \left(\frac{\log^5(3d)}{d^2}+\frac{\log(3d)}{\sqrt d}\right)\right).
\]
The bound (17) and \(p_N\gg_\kappa N/\log(2N)\) give mean \(O_\kappa(\eta_N)\) for \(\Delta/(N\mu/W_0^2)\).
The proof of (21) discards a fraction at most \(O_\kappa(\sqrt{\eta_N})+d/p_N=o(1)\), including the possible extra primes for the order estimate.
On the remaining primes \(\Delta\le\sqrt{\eta_N}N\mu/W_0^2=o(n\mu)\) and \(\log|M_1|\sim n\mu\).
Multiplication by \(p_1\) identifies \(M_1\) with \(O/p_1O\), so the latter logarithm is exactly \(\omega\).
Thus the fraction failing (2) is bounded above by that exceptional fraction eventually.
The set defined by (2) can be larger than the set left by that proof.
This count is for each polynomial along the sequence and precedes all choices of \(A,D,w\).
The subsequent estimates use every prime satisfying (2).

### Translates, units and full field indices

The centered inverse in v139 applies for \(n\ge5\).
Its character calculation pairs each nonprincipal character with its conjugate, with nonzero multipliers from the nonreal estimate and the separate quadratic character argument.
The common row and column sums ensure that the centered equation and the prescribed sum determine \(x\) uniquely over the reals.
The length and prime exclusions for approximating that solution in v139 play no role here.
Substituting \(b=ac\) gives \((M\tau_a x)_\ell=\sum_c x_c f(ca\ell)=(Mx)_{a\ell}\).
The equal cardinalities cancel the constant in \(Mx\) and give \(\sum_b v_b=0\).
The numerator uses the positive translates and the denominator uses the negative ones.
The exponent \(-w_b\) therefore leaves \(M(v-w)\) in (9) and \(t=-\sum_b w_b\) is an integer.

Reciprocity pairs opposite powers in \(q_a=\zeta^{-ag}p_a\).
For \(2j\equiv1\bmod n\), the symmetric sum defining \(E_b\) has an integral inverse obtained with \(b^{-1}\) at \(\zeta^{jb}\).
Factoring out the negative powers from the two sine differences gives
\[
 (1-\zeta^b)^{-w_b}
   =\zeta^{j(1-b)w_b}(1-\zeta)^{-w_b}E_b^{-w_b}.
\]
Thus the phase exponent in \(y\) is \(g(\sum_{a\in A}a-\sum_{a\in D}a)+j\sum_b(1-b)w_b\) and the residual power is \(+t\).
This makes \(W\) integral even for mixed signs of \(w\).
The quadratic decomposition over \(F^+\) squares the absolute real norm of \(q_a\) and doubles the real trace of \(y\bar y\).
The equal numbers of conjugate factors cancel in the full absolute norm, leaving \(n^t\) for both \(W\) and \(y\).
Complex conjugation gives \((2-\zeta-\zeta^{-1})^t z^2\) in (10).

Multiplication by \(U\) from \(O\) to \(O/VO\) has kernel \(\mathfrak d_y\) and cokernel \(O/(V,U)\).
The principal index is \(\exp(k\omega)\), so the logarithm of the image size is \(k\omega-\log I(V,U)\).
On a finite principal quotient the sizes of the kernel and cokernel of an endomorphism agree.
Mapping the kernel of a composition by its first map therefore gives submultiplicativity of \(I\) in one variable and symmetry gives it in the other.
For fixed \(a\in D\), conjugating by \(a^{-1}\) produces all distinct classes \(a^{-1}b\ne1\) for \(b\in A\).
Replacing a representative \(c\) by \(-c\) multiplies \(p_c\) by \(\zeta^{-cd}\), leaving the ideal unchanged.
The full logarithmic cost for this \(a\) is at most \(\Delta+t\log n\), since \(O/WO\) surjects onto \(O/(p_a,W)\).
Summing over \(D\) proves the stated lower bound even for simultaneous cancellation.
The upper bound follows from \(I(V,U)\ge1\).
Since \(t\log n=o(n\mu)\), the lower bound is eventually at least \(kn\mu/4\).
The upper bound is at most \(2kn\mu\le2n/B\) because \(k\le B^3\) and \(\mu=B^{-4}\).
These inequalities prove nonintegrality uniformly.

### Trace divergence and the rounding test

For the trace input (16) of v159, the zero sum lift with entries \(\operatorname{Tr}(\zeta^j y)/n\) has squared norm \(L_n(y)\).
Its primitive coefficient is \(y\), so reduction modulo one gives a nonconstant point when \(y\notin O\).
The shifts generate an image isomorphic to \(O/\mathfrak d_y\) at that frequency, with at most \(n\) constant elements in the kernel by the zero sum.
The loss in logarithmic order is at most \(\log n\), negligible under the length hypothesis.
Thus (16) applies to the actual denominator ideal even if the displayed fraction has cancellations.
Failure of uniform divergence would give a subsequence of choices with \(L_n(y)\le C_0 B\) for a fixed \(C_0\ge1\).
By (8), \(C_0 B\to\infty\) and \(C_0 B\log^3(C_0 B)=o(\log n)\).
Then (16) forces \((C_0 B/n)\log[O:\mathfrak d_y]\to\infty\), contradicting the bound \(2C_0\).

For (5) the positive part contributes at most \(2^{2\|r^+\|_1}\le B\).
The weights \(4r_b^-\) sum to at most one and give the exact negative powers of the chords raised to \(-1/2\).
Adding the constant one with the remaining weight covers zero mass and the endpoint in Hölder's inequality.
Each \(b\) permutes \(G\), and the half grid mean of \((n/(4\ell))^{1/2}\) is bounded absolutely by summing \(\ell^{-1/2}\).
The normalization in (9) adds the factor \((n-1)/n\).
Thus the same fractions would have \(L_n(y)=O(B)\), excluded on any infinite subsequence by (4).

The fractional parts sum to the integer \(S=-\sum_b\lfloor v_b\rfloor\) with \(0\le S<m_n\).
For \(B\ge2\) the integer \(L\) is nonnegative, so \(0\le j_0\le S\).
Each increment changes the residual sum by \(-1\) and costs \(1-f_b'\) in negative mass.
The largest fractional parts minimize this cost for exactly \(j_0\) increments, including ties and the empty selection.
The resulting sum is \(\min(S,L)\), and a cost at most \(1/4\) gives positive mass at most \(L+1/4\le\tfrac12\log_2 B\).
This proves sufficiency within (3) and (5) with no existence assertion.

### Direct estimate for cosets

For \(1\le\ell\le m_n\) the radial Fourier tail after \(h\) terms is bounded by \(O(n/(h\ell))\) by summation by parts against the geometric sums.
For \(\ell/n\le1/h\) the chord estimate and the harmonic sum instead give \(O(\log(2n/\ell))\).
The decreasing integral comparison gives \(O(\log^2(2h)/h)\) for the contribution of the latter range to mean square since \(n/m_n\le3\).
The complementary contribution is \(O((n/h^2)\sum_{\ell>n/h}\ell^{-2})=O(1/h)\).
Averaging over \(H\) contracts the root mean square.
For each fixed \(j\le h<n\), the frequencies \(jb\) are distinct up to sign and none equals its own negative modulo the odd prime.
The cosine average therefore has full grid mean square \(1/(2h)\).
Removing zero and pairing opposite indices costs at most \(n/(n-1)\) in mean square.
The triangle inequality with weights \(1/j\) proves (11) uniformly, including \(h=1\), without any separation between different values of \(j\).

The nearest integer rule preserves constancy on cosets even at ties.
If \(\delta\ge h\), then \(\delta\log(2h)/\sqrt h\ge\log 2\).
Otherwise \(\sum_b w_b^*\in h\mathbb Z\) and its modulus is at most \(\delta<h\), forcing \(t=0\).
Grouping the entries of \(Mr^*\) gives coefficients \(h r_c^*\) with sum of absolute values \(\delta\), hence \(\|\lambda\|_{\rm rms}\ll\delta\log(2h)/\sqrt h\).

By the index estimate \(y_*\) is nonintegral.
At \(t=0\) it is a root of unity times a real element, so \(y_*\bar y_*=1\) would make this element \(\pm1\), contradicting nonintegrality.
Every embedding preserves this nonvanishing of \(y_*\bar y_*-1\) and commutes with conjugation.
Writing \(y_*=U_*/V\) with integral numerator gives the nonzero algebraic integer \(U_*\overline{U_*}-V\bar V\).
The denominator \(V\bar V\) has logarithmic absolute norm \(2k\omega\).
Dividing the full norm inequality by \(n-1\) after taking logarithms and pairing the embeddings proves (12) with lower bound \(-2k\omega/(n-1)\ge-4n/((n-1)B)\).
The norm of \(y_*\) has modulus one, so the mean of \(\lambda\) vanishes and the mean of \(2\max(\lambda,0)\) equals \(a\), the mean absolute value.
The elementary exponential bound and concavity give the upper bound \(\log(2a)+a\), at most \(-\log 2+1/4\) for \(a\le1/4\).
This contradicts (12) eventually, giving \(\|\lambda\|_{\rm rms}\ge a>1/4\).
Together with (11) this proves (6) with an absolute constant using only the integral calculation for nonintegrality.
Every rounding in (5) bounds \(\delta\) by \(1/4+\tfrac12\log_2 B\), giving the asserted exclusion in the specified growth regime.
The argument leaves arbitrary subsets and the other subgroup sizes outside this exclusion.

### Evidence and limits

I found the local source evidence sufficient at the uses below.
Milne's Lemma 5.9 and Theorem 5.10 give the degree over \(\mathbb Q\), and Bell's page 7 supplies the full ring of integers at the recorded statement scope.
The prime value \(\Phi_n(1)=n\) also follows by summing the geometric polynomial at one.
I used the recorded Smyth inspection for the strict record reduction and Voutier's Corollary 2 at statement scope.
I did not inspect the original source proofs anew.

I checked the selected decisions and the relevant review bindings for the fixed inputs.
For v35, v139, v154 and v159 the pre-assessment mathematical texts with one final newline reproduce the proof hashes in R1890, R2156, R2256 and both R2263 and R2264 respectively.
I used the prior reviews at their recorded scopes for the established inputs, especially the varying prime estimate and the group theorem underlying (16).
I rechecked their applications here, including the passage from group order to full ideal index.
The primitive character and circle factor arguments are checked above in their adapted forms.
This review makes no fresh assessment of the complete transitive proofs of the earlier Claims.
It supplies neither a threshold uniform in the polynomial in (1) nor a rounding construction for every shrinking record sequence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v160 question](../../claims/Yin_C_G0933_v160.md#origin) | I checked the roles of the two tests and the separate coset question. |
| [Finding](#finding) | [v160 statement](../../claims/Yin_C_G0933_v160.md#statement) | I checked both polynomial ranges, the exact quantifiers in (1)–(6) and the conditional implication. |
| [Finding](#finding) | [v160 numerator](../../claims/Yin_C_G0933_v160.md#support) | I checked the centered coefficient bound and its dependence on the fixed data. |
| [Finding](#finding) | [v160 torus](../../claims/Yin_C_G0933_v160.md#limit) | I checked simultaneous factorization, primitive averages, regularization and the limiting integral. |
| [Finding](#finding) | [v160 division](../../claims/Yin_C_G0933_v160.md#division) | I checked (7), the extension of embeddings, all multiplicities and integral specialization. |
| [Finding](#finding) | [v160 prime selection](../../claims/Yin_C_G0933_v160.md#primes) | I checked the exceptional proportion, the limits in (8) and the signed translates in (9). |
| [Finding](#finding) | [v160 real units](../../claims/Yin_C_G0933_v160.md#units) | I checked the phase, signed powers, real coordinates and full norms and trace in (10). |
| [Finding](#finding) | [v160 denominator](../../claims/Yin_C_G0933_v160.md#index) | I checked the image index, simultaneous cancellation and both bounds in (4). |
| [Finding](#finding) | [v160 trace](../../claims/Yin_C_G0933_v160.md#trace) | I checked uniform divergence, the weighted product estimate and the record implication. |
| [Finding](#finding) | [v160 rounding](../../claims/Yin_C_G0933_v160.md#round) | I checked the floor rule, ties, residual sum and minimum cost at the prescribed count. |
| [Finding](#finding) | [v160 coset mean](../../claims/Yin_C_G0933_v160.md#average) | I checked the two error ranges, cosine frequencies and both grid normalizations in (11). |
| [Finding](#finding) | [v160 direct restriction](../../claims/Yin_C_G0933_v160.md#cosets) | I checked divisibility of the rounded sum, the nonzero norm in (12), concavity and (6). |
| [Finding](#finding) | [v160 example and limits](../../claims/Yin_C_G0933_v160.md#scope) | I checked the quartic and the remaining restrictions on both arguments. |
| [Finding](#finding) | [Individual question](../../tasks/Yin_T_G0001_v1.md#contract) | I compared the unrestricted objective with the two intermediate tests. |
| [Finding](#finding) | [G0001 context](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | I checked the cited active decision solely as context. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I checked total natural logarithmic measure, multiplicities and the unrestricted competitors. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minima, the reduction from the full domain and eventual even reciprocity. |
| [Finding](#finding) | [C345 v88 characters](../../claims/Yin_C_G0345_v88.md#limit) | I checked the eventual relation lattice and its torsion-free specialization at increasing primes. |
| [Finding](#finding) | [C147 v164 circle factors](../../claims/Yin_C_G0147_v164.md#circle-factors) | I checked rational divisibility and the replacement of the local modulus argument by square integrability. |
| [Finding](#finding) | [C933 v139 hypotheses](../../claims/Yin_C_G0933_v139.md#statement) | I distinguished the prime setting of the exact equations from the later length restrictions. |
| [Finding](#finding) | [C933 v139 inverse](../../claims/Yin_C_G0933_v139.md#inverse) | I checked nonvanishing on the centered space for both types of character. |
| [Finding](#finding) | [C933 v139 real solution](../../claims/Yin_C_G0933_v139.md#real) | I checked the prescribed sum and the constant residual used in translating the solution. |
| [Finding](#finding) | [C933 v139 products](../../claims/Yin_C_G0933_v139.md#products) | I checked the sine quotient, the exponent selecting the square root of \(\zeta\) and the inverse. |
| [Finding](#finding) | [C933 v139 truncation](../../claims/Yin_C_G0933_v139.md#sampling) | I checked the radial tail argument at the new length and the separate treatment of small angles. |
| [Finding](#finding) | [C933 v154 hypotheses](../../claims/Yin_C_G0933_v154.md#statement) | I checked the distinction between fixed and varying polynomial estimates. |
| [Finding](#finding) | [C933 v154 Fourier identity](../../claims/Yin_C_G0933_v154.md#fourier) | I checked (1) with reversed indices and the integral image used for the trace lift. |
| [Finding](#finding) | [C933 v154 principal indices](../../claims/Yin_C_G0933_v154.md#quotient) | I checked (8)–(9), the full norm and the kernel inequality for a product. |
| [Finding](#finding) | [C933 v154 real subfield](../../claims/Yin_C_G0933_v154.md#real) | I checked the degree two extension and the integral decomposition preceding (11). |
| [Finding](#finding) | [C933 v154 total overlap](../../claims/Yin_C_G0933_v154.md#aggregate) | I checked the hypotheses, prime interval and sum over all sign classes in (17). |
| [Finding](#finding) | [C933 v154 varying inputs](../../claims/Yin_C_G0933_v154.md#range) | I checked (21) at the cubic scale, including both sources of exceptional primes. |
| [Finding](#finding) | [C933 v159 group theorem](../../claims/Yin_C_G0933_v159.md#statement) | I checked the moving length condition (1) and the nonconstant point requirement in (2). |
| [Finding](#finding) | [C933 v159 trace theorem](../../claims/Yin_C_G0933_v159.md#cyclotomic) | I checked the lift, constant kernel, arbitrary ideal index and use of (16) with a fixed multiple of the budget. |
| [Finding](#finding) | [Mil22 degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the recorded Lemma 5.9 and Theorem 5.10 on pages 83–84 for all prime order embeddings. |
| [Finding](#finding) | [Bel17 integral basis](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the integral basis statement on page 7 and the prime value at one on pages 3 and 8. |
| [Finding](#finding) | [Vou96 Corollary 2](../literature/Vou96/Yin_U001.md#height) | I checked the recorded statement on pages 1 and 3–4 of the author edition for the total measure of a nontorsion root. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 as used through v35. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the recorded inspection of pages 169–175 for the record reduction. |
| [Finding](#finding) | [Smy71 applicability](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the nonzero constant coefficient and the scope of the endpoint qualification. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked the selection of the strict record argument and R1890. |
| [Finding](#finding) | [C345 v88 decision](../../claims/Yin_C_G0345_v88.md#decision-primitive-mean-threshold-reviewed) | I checked the selected character limit argument and R562 v88. |
| [Finding](#finding) | [C147 v164 decision](../../claims/Yin_C_G0147_v164.md#decision-strict-polynomial-minorant) | I checked the selection of the circle factor argument and R1418. |
| [Finding](#finding) | [C933 v139 decision](../../claims/Yin_C_G0933_v139.md#decision-circular-units-at-a-prime-period) | I checked the exact real solution and unit sections covered by R2156. |
| [Finding](#finding) | [C933 v154 decision](../../claims/Yin_C_G0933_v154.md#decision-prime-fourier-cancellation) | I checked the selected Fourier, ideal and varying prime arguments covered by R2256. |
| [Finding](#finding) | [C933 v159 decision](../../claims/Yin_C_G0933_v159.md#decision-prime-cycle-order) | I checked the selected group and ideal bounds and the scope of both reviews. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the independent coverage of strict decreases, all competitors and the Smyth reduction. |
| [Finding](#finding) | [R562 v88](Yin_R_G0562_v88.md#primitive-mean-four-over-pi) | I checked the independent coverage of the relation subgroup and character law. |
| [Finding](#finding) | [R1418](Yin_R_G1418_v1.md#finding) | I checked the earlier finding on circle roots and rational multiplicities. |
| [Finding](#finding) | [R2156](Yin_R_G2156_v1.md#finding) | I checked coverage of the sine units, character inversion, real equation and sampling argument. |
| [Finding](#finding) | [R2256](Yin_R_G2256_v1.md#finding) | I checked coverage of the full quotient, conjugate overlaps and exceptional fraction in (21). |
| [Finding](#finding) | [R2263](Yin_R_G2263_v1.md#finding) | I checked coverage of the group theorem, trace lift and constant subgroup in (16). |
| [Finding](#finding) | [R2264](Yin_R_G2264_v1.md#finding) | I checked the second independent coverage of the group theorem, changing parameters and ideal bound. |
