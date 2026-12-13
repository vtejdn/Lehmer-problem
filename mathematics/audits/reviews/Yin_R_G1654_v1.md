---
author: Yin
---

# Independent whole-proof review of the minimum degree of an integral fit in C0858 v26

<a id="finding"></a>
## Whole-proof finding

**I recommend a proved assessment of [C0858 v26](../../claims/Yin_C_G0858_v26.md#statement) within its stated hypotheses.**
I found no gap in the argument, incorrect quantitative constant or unresolved necessary premise.
I verify the leading terms in (8) and (9) uniformly for \(0\le s\le H-\varepsilon\) with \(0<\varepsilon<\liminf H\) fixed.
For general sublinear budgets the conclusion is the additive exponential rate.
The lower bound without cyclotomic factors makes no existence or sharpness assertion.

I completed this review at 2026-12-13T08:37 UTC as an independent Codex reviewer for Sheng Yin, the human record author.
I took no part in developing or repairing the proof and received the fixed candidate, digest and scope without proposer discussion, defense or earlier verdict.
I checked the entire working text, lines 1–244, 13,708 bytes, SHA-256 `BA7007CAA564CECF852EA8A72FDAAE409278F660F19571785FDABF2E7BF65F89`.
I formed my findings from the candidate and the requisite mathematics before consulting the earlier project review findings.
This is a mathematical proof review without proof-assistant verification.
It makes no adoption decision and gives no completion finding for [G0001](../../tasks/Yin_T_G0001_v1.md#contract) or the [common Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract).

### Arithmetic setting and concentration, lines 10–76

The minima are the monic integer minimal polynomials in [v25](../../claims/Yin_C_G0858_v25.md#powers).
For constant-one entries, centered Jensen counts each base of modulus greater than one with its full log modulus, even with complex coefficients, and circle zeros cost zero.
Symmetry in the conjugates gives \(F_i\in\mathbb Z[z]\), and the full lists give \(m(F_i)=i\mu\) and \(\deg F_i=d\).
Degree preservation at both powers gives two simple lists, and the powered minima are distinct since their measures differ.
The estimates count occurrences before cancellation and need no preservation at other powers.

Since rational units are torsion, \(d\ge2\).
For a root \(\alpha\) of \(P\), Voutier gives \(\mu=d\,h(\alpha)>2/\log^3(3d)\) with \(h(\alpha)\) the absolute logarithmic height, so \(d\to\infty\).
Eventually \(b=2^a\to\infty\), \(u\le b\mu<2u\), \(b<u\log^3(3d)\), \(N\sim cd/b\to\infty\) and \(\log d=O_c(\log N)\).
In the notation of v25, \(V=2d/b\le2N/c\), \(M=3b\mu<6u<(\log 2)/8\) and \(0<H\le2b\mu<4u\).
The positive lower bound on \(H\) is a separate hypothesis.
In fact \(H/(2b\mu)=\max_\beta\log|\beta|/\mu\), so it amounts to a conjugate carrying a fraction bounded away from zero of the total measure.
For any eventual lower bound \(\eta>0\) on \(H\), the strict cutoff selects at least one label and at most \(2M/\eta\).
It preserves conjugation, and every omitted positive base and every negative base has depth at most \(H/2\), including equality.

For [C0917 v41](../../claims/Yin_C_G0917_v41.md#applications) take the prime two and both extra products equal to one.
The full characteristic polynomials of the integral companion matrix at powers \(2^{a+1}\) and \(2^a\) agree modulo \(2^{a+1}\).
Reversal and formal division give \(X/Y\equiv1\bmod 2^{a+1}\), also by inverting the orientation of [C0917 v25](../../claims/Yin_C_G0917_v25.md#mixed).
For \(l\ge1\) the valuation of \(2^{(a+1)l}\binom{1/b}{l}\) is \(l-v_2(l!)\ge1\).
At odd primes the root recursion divides by a unit.
Thus the unique rational constant-one root has integer coefficients, with no truncation assumption.
The case \(b=1\) is immediate by division.

### Consecutive powers, Euler exponents and the upper bound, lines 65–104

I checked [C0345 v143 (3)](../../claims/Yin_C_G0345_v143.md#powers) directly with \(m=k-r\) and \(y_i=\gamma_i/\gamma_1\) for \(|\gamma_1|=e^H\).
At \(t=1-1/(8r(m+1))\), replacing the numerators in \(\sum_i y_i^{m+1}/(1-ty_i)\) by one costs at most \(2r(m+1)=1/(4(1-t))\).
The real part after replacement is at least \(1/(1-t)\).
Clearing the denominators therefore leaves modulus at least \((1-t)^{r-1}/2\).
Each of the at most \(r\) coefficients of this numerator is bounded by \(2^r\) times the maximum modulus of the specified \(r\) consecutive sums, by convolution with the denominator.
This proves the factor \((8r(k-r+1))^{1-r}/(r2^{r+1})\), also for \(r=1\), repeated nodes and offset zero.
Restoring \(\gamma_1^j/b\) multiplies the modulus by at least \(e^{H(k-r)}/b\).
There is no spacing, phase or short-prefix restriction.

Consequently for a fixed \(A_0\) and all large \(k\),
\[
 e^{Hk}(1+k)^{-A_0}\le\mathcal V_k\le kr e^{Hk}/b .
\]
This gives the logarithm in (8), and the ratio of the omitted mass for \(1\le j\le k-L_k\) to \(\mathcal V_k\) is bounded by a fixed polynomial times \(e^{-\eta L_k}\).
All these comparisons allow a moving \(H\) and a varying bounded \(r\).

Successive division fixes \(e_l\) as minus the residual coefficient at \(l\), so integral units have integral exponents and the first \(k\) exponents depend only on the prefix modulo \(z^N\).
Negative formal logarithms give the sign \(s_j(G)=(T_{2bj}-T_{bj})/b\) and the divisor sum with weight \(l\).
In its inversion, the term at \(l\) after subtraction of \(q_l\) costs at most \((2d/b)e^{Hl/2}\).
Each proper divisor is at most \(k/2\), hence costs at most \((2d/b)e^{Hk/2}\) even with the whole list.
Summing gives (A), whose ratio to \(\mathcal V_k\) tends to zero since \(2d/b\le2N/c\).
Putting each positive exponent in the numerator and each negative exponent with reversed sign in the denominator yields the required congruence and measure zero.
The raw degree is exactly \(\sum_{l\le k}l|e_l(G)|\), within the error in (A) of \(\mathcal V_k\).
This gives a nonempty set of integer degrees with a least element even at \(s=0\).

### Nontorsion factors and the lower bound without cyclotomic factors, lines 109–145

Each entry is primitive and each factor can be signed to have constant one.
Every leading coefficient has absolute value one since \(m(A),m(B)\ge0\), \(S<\log 2\) and the coefficients are integral.
Reversal preserves irreducibility here and gives a monic polynomial with unit constant term.
For each nontorsion occurrence it has degree \(D_i\ge2\), no torsion root, simple roots and a nonzero integral discriminant.
Its total measure is unchanged by reversal.
Counting on both sides gives
\[
  p\le \tfrac12 S\log^3(3+3W),\qquad \sum_i D_i\le W .
\]
This covers repeated factors, common factors and the empty list.

In [C0147 v45 (2)](../../claims/Yin_C_G0147_v45.md#energy) the reflected parameters are conjugates of the ones used here.
At \(\rho=e^{-2/D_i}\) the diagonal costs \(D_i\log D_i+O(D_i)\), the radial term is \(D_i-1\), the measure term is \(O(D_i)\) and the negative log discriminant is nonpositive.
Indeed the ordered off-diagonal distances give the absolute discriminant, and
\(|1-\rho z|^2-\rho|1-z|^2=(1-\rho)(1-\rho|z|^2)\ge0\) in the disk.
The term at \(j\le D_i\) has weight at least \(e^{-2}/j\).
For \(j>D_i\) the trivial \(D_i\) bound suffices.
Applying Cauchy–Schwarz to the sum of reflected bounds costs \(O(\sqrt{jpW\log(2+2W)})\).
Reflection preserves the argument of a base, so the change at depth \(x>0\) is \(e^{jx}(1-e^{-2jx})\le2jx e^{jx}\).
All such depths sum to at most \(S\), proving (B) with the stated second term.
This calculation takes the discriminant separately at every occurrence.

For \(W\le e^{2Hk}\) one has \(p=O((1+k)^3)\) and \(\log(2+2W)=O(1+k)\).
Summing over at most \(k^2\) divisor terms multiplies the \(\sqrt W\) term by \(O((1+k)^{9/2})\) in total and the exponential term by \(O((1+k)^3)\), so \(C_0=5\) suffices in (C).
For \(W\le2\mathcal V_k\) this cutoff holds eventually and the relative error tends to zero uniformly, by the polynomial lower bound relative to \(e^{Hk}\) and the fixed gap \(\varepsilon\).
If neither entry has a cyclotomic factor, \(U=A/B\) agrees with \(G\) through \(k\).
By (A) the left side in (C) is then at least \(\mathcal V_k/2\) eventually.
The exponential error in (C) is \(o(\mathcal V_k)\), leaving \(\sqrt W\gg e^{Hk}(1+k)^{-A_0-5}\).
Squaring gives the asserted logarithmic lower bound, which already holds above the cutoff.
No factorization with \(W=0\) evades this argument.

### Signed divisor weights and the leading coefficient, lines 150–193

The upper construction allows restriction to \(W\le2\mathcal V_k\) for the minimum, and every asymptotically minimizing sequence eventually satisfies this restriction.
Additivity of Euler exponents gives (D) from (A) and (C).
Factoring \(1-z^m\) into normalized primitive factors, including \(1-z\) at order one, gives the stated Möbius formula by inversion.
Taking absolute values of the signed multiplicities charges at most the unreduced degree \(W_{\rm cyc}\).

The signed estimate requires both sides of the conductor bound.
For the actual \(L_k,R_0\) the inequality \((k-L_k)/R_0>L_k\) makes the multiple unique.
When \(n\le kR_0\), the spread of \(n/j\) is \(O(k^{-1/10})=o(R_0^{-2})\).
Each active fraction has denominator at most \(R_0\), hence all active divisors have the same \(j\) and sign.
If there are none the sum is zero.
Otherwise one may sum over all \(l\mid(n,j)\) since \(f\) vanishes at and beyond the cutoff.
The logarithmic Lipschitz bound gives replacement error at most
\[
 \frac n{\log R_0}\sum_{v\mid n}\frac{|\mu_{\rm M}(v)|\log v}{v}.
\]
The sum factors as \(\prod_{p\mid n}(1+1/p)\sum_{p\mid n}\log p/(p+1)\).
With \(x=\max(3,\log^2(3n))\), each of the product, the prime sum and \(n/\varphi(n)\) is \(O((1+\log x)^2)\) by the small-prime product and large-prime bounds in [v140](../../claims/Yin_C_G0345_v140.md#divisors).
Thus the sixth power in the relative error suffices uniformly up to \(kR_0\).
Inclusion-exclusion gives the remaining signed multiple of the primitive residue sum, of modulus at most \(\varphi(n)\).
For \(n>kR_0\), \(k\tau(n)/\varphi(n)\le k\tau(n)^2/n\ll_\alpha k^{(41\alpha-1)/40}\), tending to zero for \(0<\alpha<1/41\).
This verifies (E) for arbitrary conductors and both signs without importing the length window of either completion theorem.

Since \(|w_l/l|\le1\), replacing \(l e_l(C)\) by \(q_l\) costs \(o(\mathcal V_k)\).
The resulting sum is at least \(\mathcal V_k-2\sum_{l\le k-L_k}|q_l|\), even if some terminal values vanish.
The dual bound (E) therefore gives \(W_{\rm cyc}\ge(1-o(1))\mathcal V_k\).
This proves (8) with coefficient one uniformly including both endpoints of the budget interval, and \(W-W_{\rm cyc}=o(W)\) whenever \(W/\mathcal V_k\to1\).
For Salem minima the sole exterior conjugate gives \(H=h=2b\mu\in[2u,4u)\) eventually.
The sum from \(1\) through \(k\) is exactly \(e^{hk}(1-e^{-hk})/(b(1-e^{-h}))\).
Here \(k=N-1\) and \(e^{-hk}\le e^{-2uk}\), proving (9) in the same budget range.

### Sublinear budgets, lines 198–227

I use \(V\) from v25 as above, distinct from \(\mathcal V_k\), and \(R=z(GB/A)'/(GB/A)\) from [v25 (3)](../../claims/Yin_C_G0858_v25.md#derivative).
These two symbols in (F) are inherited from that reference.
The congruence gives \(R=O(z^N)\) and the logarithmic derivative is rational even where the root has monodromy.
For every interior zero \(a=1/\gamma\) the corresponding disk factor cancels the simple pole of its logarithmic derivative term, leaving modulus at most \(r/(1-r)\) on radius \(r<1\) per unit weight.
Terms with \(|\gamma|\le1\) already have this bound.
Further disk factors have modulus at most one.
With \(D\) the product for all interior occurrences, the maximum principle for \(z^{-N}DR\) at \(r=e^{-1/N}\) gives
\[
 |R(z)|\le 2eN(V+W)|z|^N/|D(z)|
\]
away from the zeros at smaller radii.
The exponent is \(N\) because (3) bounds \(R/z\).

For fixed \(0<\kappa<\eta/2\), throughout \(H-\kappa<t<H\) one has \(t>H/2\ge\eta/2>1/N\) eventually.
Off the exceptional radii the enclosed main multiplicity \(m_t\) satisfies \(1\le m_t\le2M/\eta<b\), entirely from \(X\).
The period equals \(m_t/b\) plus the integer zero count difference for \(B,A\).
Its distance from the integers is at least \(1/b\), so the maximum of \(|R|\) is at least \(1/b\) by averaging on that circle.
This argument permits complex coefficients and coincident zeros.

For \(|z|=e^{-t}, |a|=e^{-x}\), the squared inverse disk factor is
\(1+(1-|z|^2)(1-|a|^2)/|z-a|^2\).
It is maximal at equal arguments, where its half logarithm is \(g(t,x)\) in (F).
Taking logarithms therefore gives (F), with harmless enlargement from \(V+W\) to \(1+V+W\).
For \(x<\eta/4\) the two hyperbolic cotangents in the \(x\)-derivative are uniformly bounded and \(g(t,0)=0\).
For \(\eta/4\le x\le2+4u\) the translated logarithmic singularity has bounded integral, hence \(O_{\eta,u}(x)\) integral.
For larger \(x\) the ratio in \(g\) is at most \(e^{4u}/(1-e^{-2})\).
Thus the integral bound sums over all occurrences at cost \(O_{\eta,u}(M+S)\), independent of their count.
Since \(1+V+W\le(1+2N/c)(1+W)\) and \(\log b=O(\log(2N))\), averaging and dividing by \(N\) leaves a lower bound \(H-\kappa-o(1)\) at each fixed \(\kappa\) when \(S\le s=o(N)\).
Letting \(\kappa\) decrease after taking the limit and using the measure-zero upper construction proves the rate even if \(H\) varies.
Neither this argument nor (8) requires or asserts a limit formula at \(H\to0\).

### Two distinct minima, lines 232–244

For constant-one reversals, agreement through \(l\) gives equality of the \(l\)-th root power sums by taking the formal log modulo \(z^{l+1}\).
After isolating the two Salem exterior terms, the other \(d_1+d_2-2\) terms have modulus at most one each.
The derivative of \(e^{la}\) on the interval between the two real logarithms is at least \(l e^{l\min(a_1,a_2)}\).
Both displayed inequalities follow, without excluding very close roots.
The rational quotient has only integral orders, so there is no corresponding fractional period obstruction.

For [C0917 v96](../../claims/Yin_C_G0917_v96.md#approximation) the original-variable conclusion is \(\operatorname{ord}_0(P-Q)=o(\deg P+\deg Q)\) along sequences of distinct constant-one nontorsion irreducibles over the integers with vanishing combined measure.
Take \(X=Y=1\), any \(b\to\infty\), and the two weights \(1,-1\).
The main power condition is vacuous, \(P/Q\) is an integral unit series, and coprimality leaves a nontorsion residue.
The first Euler index equals the order of \(P-Q\), with weighted degree \(\deg P+\deg Q\).
A bounded boundary norm would force finite Euler support by the infinite-list conclusion of v95, contradicting that residue.
The contact inequality (6) in v96 then precludes a positive lower bound for the ratio of order to weighted degree on any subsequence.
Its cross resultants use global integrality.
This checks the comparison at its own hypotheses, independently of the elementary Salem inequality.
It supplies no step of (8), (9) or (F).

### Source checks, earlier coverage and scope for adoption

I found the source evidence adequate for these uses.
I visually checked the height normalization and Corollary 2 in [Voutier's author manuscript](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4), pp. 1, 3–4.
I also visually checked the integral matrix congruence in [Mazur and Petrenko, Theorem 1.1(ii)](../../literature/pdf/MP10.pdf#page=2), p. 184, and the factorization statements of [Hungerford, III.6.11–14](../../literature/pdf/Hun74.pdf#page=188), pp. 162–164.
[Hungerford, V.8.2–3](../../literature/pdf/Hun74.pdf#page=324), pp. 298–300, gives the integral cyclotomic factorization, degree and irreducibility over the rationals needed for the split into occurrences.
I accept these established inputs at statement and applicability scope.
I used the source units below for the measure, boundary zeros and Salem conventions.
For the witness-one specialization I checked the local proof and reused the identification of Pomerat and Straub v1, Theorem 1.1 and Proposition 1.2, pp. 1–2, in [C0858 v4](../../claims/Yin_C_G0858_v4.md#root-test) and [R1497](Yin_R_G1497_v1.md#finding).
[Montgomery and Vaughan, Theorem K.3](../literature/MV25/Yin_U001.md#mv25-u001) concerns a related window with a different lower bound.
The precise constant here comes from the local proof of v143 (3).
I did not re-audit the original works in full.

After my checks I compared the relevant findings and bindings in [R1653](Yin_R_G1653_v1.md#finding) for the finite derivative and scale, [R1563](Yin_R_G1563_v1.md#finding) and [R1544](Yin_R_G1544_v1.md#finding) for the full power root, and [R1522](Yin_R_G1522_v1.md#finding) for Euler division.
I checked the current C0858 v25 passages directly, without using its capacity asymptotics or the later clarification of its closing comparison.
For primitive factors, reflection and the kernel I compared [R1626](Yin_R_G1626_v1.md#finding), [R1297](Yin_R_G1297_v1.md#finding) and [R1540](Yin_R_G1540_v1.md#finding).
For the two divisor ranges and the consecutive powers I compared [R0562 v140](Yin_R_G0562_v140.md#sharp-cyclotomic-prefix-cost) and [R0562 v143](Yin_R_G0562_v143.md#exterior-power-prefix).
For the two-minima comparison I relied on the existing independent coverage in [R1649](Yin_R_G1649_v1.md#finding) of v96 (3), (6) and its original-variable corollary, including the [v95 infinite-list input](Yin_R_G1648_v1.md#finding).
The C0917 v41 and v96 proof texts through lines 240 and 268 respectively reproduce the candidate digests in R1563 and R1649.
I checked the v96 specialization and the roles of the hypotheses above, without a new full audit of its upstream analytic theorems.

For adoption the responsible decision should select the v26 statement including the degree definition, all five argument sections below and this finding at the inspected input.
The v96 reference serves as a comparison.
No proof of existence or exclusion of the shrinking sequences follows.
This review covers no later version or downstream application.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0858 v26 statement](../../claims/Yin_C_G0858_v26.md#statement) | Entire fixed candidate, sequence, concentration, degree preservation, normalization, assumptions and all conclusions including the separate rate and comparison. |
| [Finding](#finding) | [Degree minimum](../../claims/Yin_C_G0858_v26.md#degree) | Raw costs, strict exterior cutoff, (8)–(9), uniform budget endpoints, near minimizers and the bound excluding cyclotomic factors. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0858_v26.md#moments) | Arithmetic growth, full integral root, uniform consecutive powers, terminal concentration, inversion, (A), construction and attainment. |
| [Finding](#finding) | [Nontorsion factors](../../claims/Yin_C_G0858_v26.md#nontorsion) | Individual degree costs, repetitions, reflected sums, (B)–(C), degree cutoffs and exponent two. |
| [Finding](#finding) | [Signed weights](../../claims/Yin_C_G0858_v26.md#weights) | (D)–(E), both conductor ranges, signed multiplicities, leading coefficient, stability and Salem sum. |
| [Finding](#finding) | [Rate](../../claims/Yin_C_G0858_v26.md#rate) | Complex lower bound, (F), exceptional radii, uniform integration, moving depth and successive limits. |
| [Finding](#finding) | [Two minima](../../claims/Yin_C_G0858_v26.md#distinct) | Period distinction, both elementary inequalities and exact scope of the comparison with C0917 v96. |
| [Finding](#finding) | [C0858 v25 conventions](../../claims/Yin_C_G0858_v25.md#statement) | Constant-one complex factors, total depths, weighted degree and disk factors. |
| [Finding](#finding) | [C0858 v25 powers](../../claims/Yin_C_G0858_v25.md#powers) | Input sequence, full lists and crossing only. |
| [Finding](#finding) | [C0858 v25 arithmetic](../../claims/Yin_C_G0858_v25.md#arithmetic) | Dyadic window, both degree scales and measures. |
| [Finding](#finding) | [C0858 v25 derivative](../../claims/Yin_C_G0858_v25.md#derivative) | (3) for arbitrary complex fits, including the repeated disk factors, order and constant. |
| [Finding](#finding) | [C0917 v41](../../claims/Yin_C_G0917_v41.md#applications) | Integral full-power germ at prime two and the first dyadic crossing. |
| [Finding](#finding) | [C0917 v25](../../claims/Yin_C_G0917_v25.md#mixed) | (16), coefficient reversal, inversion and extraction at the full power. |
| [Finding](#finding) | [C0345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | Integral companion matrix congruence with exponent parameter one above the dyadic exponent. |
| [Finding](#finding) | [C0858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one, scaled binomial valuation and odd-prime recursion. |
| [Finding](#finding) | [C0917 v22](../../claims/Yin_C_G0917_v22.md#euler) | Integral exponents and uniqueness at each finite order. |
| [Finding](#finding) | [C0345 v143 powers](../../claims/Yin_C_G0345_v143.md#powers) | (3) at every nonnegative offset with the displayed constant. |
| [Finding](#finding) | [C0345 v143 signs](../../claims/Yin_C_G0345_v143.md#signed) | Common-sign argument of (6) rechecked at the v26 parameters. |
| [Finding](#finding) | [C0345 v140 divisors](../../claims/Yin_C_G0345_v140.md#divisors) | Absolute errors in (4)–(5) and large-conductor estimate at the actual width and cutoff. |
| [Finding](#finding) | [C0345 v140 inversion](../../claims/Yin_C_G0345_v140.md#degree) | Euler exponents per primitive factor, extended additively to quotients. |
| [Finding](#finding) | [C0917 v86](../../claims/Yin_C_G0917_v86.md#statement) | Primitive integral factorization and constant-one normalization. |
| [Finding](#finding) | [C0147 v45](../../claims/Yin_C_G0147_v45.md#energy) | (2) at the individual monic reversal, full discriminant and reflected power convention. |
| [Finding](#finding) | [C0855 v9](../../claims/Yin_C_G0855_v9.md#variation) | Green kernel distance identity under inversion and angular maximum only. |
| [Finding](#finding) | [C0917 v96](../../claims/Yin_C_G0917_v96.md#approximation) | Original-variable corollary for distinct nontorsion constant-one irreducibles, comparison only. |
| [Finding](#finding) | [C0917 v96 orders](../../claims/Yin_C_G0917_v96.md#costs) | Empty main lists, surviving residue and first-order conclusion of (3). |
| [Finding](#finding) | [C0917 v96 contact](../../claims/Yin_C_G0917_v96.md#contact) | Role of integral resultants and consequence of (6) at bounded degree divided by agreement order. |
| [Finding](#finding) | [C0917 v95](../../claims/Yin_C_G0917_v95.md#lists) | Infinite-list implication used in the v96 comparison under prior independent coverage. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, total measure, leading coefficient and multiplicity. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen including zeros on the circle. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the original minimum and every nontorsion irreducible occurrence separately. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Unique positive exterior conjugate and Salem measure. |
| [Finding](#finding) | [Hun74, III.6.11–14](../../literature/pdf/Hun74.pdf#page=188) | Primitive factors, fraction-field irreducibility and unique factorization over the integers. |
| [Finding](#finding) | [Hun74, V.8.2–3](../../literature/pdf/Hun74.pdf#page=324) | Integral primitive cyclotomic factors, divisor product, degrees and irreducibility over the rationals. |
| [Finding](#finding) | [MP10, Theorem 1.1(ii)](../../literature/pdf/MP10.pdf#page=2) | Adjacent powers of an integral matrix at prime two and the coefficientwise modulus. |
