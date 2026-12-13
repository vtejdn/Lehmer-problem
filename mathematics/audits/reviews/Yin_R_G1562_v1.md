---
author: Yin
---

# Independent review of the derivative weight in an integral Taylor expansion

<a id="finding"></a>
## Whole-proof finding on C0917 v40

At 2026-12-12T23:27 UTC I found **no mathematical gap** in [C0917 v40](../../claims/Yin_C_G0917_v40.md#statement), working revision SHA-256 `1F2D2BEF31588A735BC198B61D894442D138E529BEE81993631FB0371F621B77`.
I support adoption of (2) and (4) under their respective hypotheses, including the dependence of \(L\) in (2), the explicit choice (9) and the stated order of quantifiers.
In fact the pairs in (2) can be selected before fixing \(C\).
This finding makes no Claim or Task decision.

I reviewed for Yin as a separate Codex agent outside proof development, with the fixed candidate, review instructions and access to its mathematical inputs.
I had no proposer discussion or defense.
I checked the arguments and formed my findings before consulting prior project reviews.
I then compared the relevant parts of [R1473](Yin_R_G1473_v1.md#finding), [R1472](Yin_R_G1472_v1.md#finding), [R1558](Yin_R_G1558_v1.md#finding), [R1559](Yin_R_G1559_v1.md#finding), [R1560](Yin_R_G1560_v1.md#finding) and [R1561](Yin_R_G1561_v1.md#finding).
I checked the needed arguments of C0917 v36–v39 directly, including both inductions in v39.
The v36, v37 and v39 proofs I read match the candidate digests in R1558, R1559 and R1561 respectively.
No prior verdict on those arguments is required for my conclusion.

### Normalization and the entropy collision

Let \(H=\sup_i\|A_i\|_{H^1}\), \(b=\inf_i|B_i(0)|\) and \(B_*=\max(1,\sup_i\|B_i\|_\infty)\) for the original witnesses.
One may use \(c=b/((1+H)B_*)\) throughout (5)–(8).
For fixed \(i,r\), the boundary data \(u(t)=|A_i(re^{\mathrm it})|\) are even, real and continuous.
The function \(g_r(z)=\widehat u(0)+2\sum_{n>0}\widehat u(n)z^n\) has real coefficients and real part equal to the Poisson extension.
The same positive probability kernel reproduces \(A_i(rz)\) from its boundary values, since this dilation is holomorphic past the closed disk.
Taking absolute values gives the required majorization.
Thus \(|1+g_r|\ge1+\Re g_r\) controls both \(f_r\) and \(f_r A_i(r\,\cdot)\).
The coefficients of \(f_r\) have modulus at most one, so geometric tails give compact convergence after diagonal extraction for each \(i\).
The dilated numerator converges on those same compact sets, and the lower bound for \(f_r(0)\) survives.
The common multiplier preserves the meromorphic function, its actual poles and the real coefficients.
Each normalized entry has norm at most one.
Orthogonality on circles of radius \(r<1\), followed by \(r\uparrow1\) in the nonnegative sums, gives joint squared coefficient sum at most two.

Use the parameter \(c/2\) in [C0147 v199](../../claims/Yin_C_G0147_v199.md#entropy), so the rounding mesh is \(q=c/8\).
For a digit sum \(Z\) with sum of squared weights \(v\), independence and centering give \(\mathbb E Z^2\le M^2v\) and \(\mathbb E Z^4\le3M^4v^2\) by the single-index and paired-index terms.
For the rounded integer \(J\), \(J^2\le4Z^2/q^2\) and \(J^2\le16Z^4/q^4\), including ties.
Comparison with normalized masses proportional to \(e^{-t j^2}\) bounds the entropy by \(t\mathbb E J^2+\log\sum_j e^{-t j^2}\) by concavity of the logarithm.
At \(t=M^{-2}\) the sum is at most \(1+\sqrt\pi M\) by integral comparison.
At \(t=\log(1+1/v)\) for \(v>0\) it is at most \(1+2v\) by geometric summation.
Thus v199 (4) holds with
\[
 C_q=8/q^2+\log(1+\sqrt\pi),\qquad C_{q,M}=48M^4/q^4+2,
\]
using \(v\log(1+1/v)\le1\), with zero entropy at \(v=0\).
The difference \(2\log(2M+1)-\tfrac32(\log M+C_q)\) tends to infinity, so one can fix \(M\), then \(\epsilon>0\), then all thresholds using only \(c\).

For a set of at most \(D\) indices including zero, the \(k\)-fold sumset has size at most \((k+1)^D\) by counting multiplicities.
Exponential growth by a factor above \(3/2\) at every step up to a sufficiently large \(k=k(D)\) is impossible.
This gives the common \(S\) of v199 (6), independently of the positions of those indices.
For \(w_n=(a_n^2+b_n^2)^{1/2}\) from the normalized pair, \(w_n\le\sqrt2<2\).
Among \(J_0>2/\epsilon\) disjoint bands \([t_{j+1},t_j)\) one has squared weight at most \(\epsilon\).
The set \(\Lambda=\{0\}\cup\{n:w_n\ge t_j\}\) has size at most \(D_j=1+\lceil2/t_j^2\rceil\).
Starting at \(t_0=2\), the choice \(4M N(D_j)t_{j+1}<c/4\) with \(0<t_{j+1}<t_j\) is possible before selecting a band.
Retention at \(t_{j+1}>0\) leaves finite lists, with energy at most \(\epsilon\) outside \(\Lambda\).

For each output coefficient the indices \(n-s\) are distinct as \(s\) runs through \(S\), so its energy parameter is at most two.
Summing outside \(S+\Lambda\) costs at most \(|S|\epsilon\).
Comparison with the product of the marginal laws bounds the joint entropy even though the outputs share digits.
It is at most
\[
 |S|\big(\tfrac32(\log M+C_q)+C_{q,M}\epsilon\big)<2|S|\log(2M+1),
\]
forcing a collision of distinct inputs.
For their differences take \(Q_i=X'\), \(P_i=-Y'\).
One can use \(L=4M\max_{j<J_0}N(D_j)\) for the **sum** of the lengths, with \(N(D_j)\) the shift bound of v199.
At every index the truncated difference costs at most \(q\), and the discarded terms cost at most \(4M|S|t_{j+1}<c/4\).
The supremum is therefore below \(3c/8\), without a uniform decay assumption on the infinite lists.

After dividing out the common power of \(z\), at least one constant is nonzero and the same coefficient estimate holds.
The constant discrepancy is \(B_i(0)\) times an integer, forcing \(P_i(0)=Q_i(0)K_i(0)\) and \(Q_i(0)\ne0\).
This includes \(K_i(0)=0\) and permits \(P_i=0\) in (2).
Also \(\|W_i\|_{H^2}\le L\) by the triangle inequality for shifted coefficient lists.
The exactness step of v199 is unavailable here.
For example \(K_i=1+z,\ F_i=1+(1+1/N_i)z,\ B_i=1,\ P_i=1+z,\ Q_i=1\) gives \(W_i=z/N_i\) before normalization, with \(D_i=1,\ m_i=i,\ N_i=i^2\).
A common normalization preserves the ratio of this leading coefficient to \(B_i(0)\).

### The first discrepancy and division through its order

Fix \(C\ge1\) and retain a putative failure subsequence.
Then \(1\le j_i<\lfloor CD_i\rfloor<m_i\) eventually, \(j_i/N_i\to0\), and every \(1\le R_i=o(j_i)\) on any further subsequence is \(o(D_i)\).
The original congruence restricts to horizon \(j_i\), and \(Q_i(0)\ne0\) gives the rational agreement strictly below \(j_i\).
These are exactly the inputs of [v39 (7)](../../claims/Yin_C_G0917_v39.md#finite), even for bounded \(j_i\) or much larger polynomial degrees.
Write \(\kappa\) for a common upper bound on \(k_i+\ell(P_i^*)\) on this subsequence.
It need not be controlled by \(c\).

Suppress \(i\) and use congruences of formal germs.
Expanding \(\partial Z=(\partial Q)K+Q\partial K-\partial P\) gives
\[
 Q(1+\partial/N)K-P=(1+\partial/N)Z+(\partial P-K\partial Q)/N.
\]
Multiplication by \(BT\) is legitimate through degree \(j\) since \(j<m\).
The term \((TK-P^*)\partial Q\) belongs to \(z^{j+1}\mathbb Z[[z]]\) because \(TK-P^*\) vanishes to order at least \(j\) and \([z^0]\partial Q=0\).
Thus the sign, the modulus and the use of only the earlier coefficients in (7) are correct.
No derivative of \(T\) is taken.
For the second line \(E\) of (7), truncating the differentiated factors at \(j\) before multiplication gives
\[
 \bigg(\sum_{n=0}^j|[z^n]E|^2\bigg)^{1/2}
 \le \frac jN\|B\|_{H^2}\big(2^k\ell(P)+\ell(P^*)\ell(Q)\big).
\]
Indeed each polynomial multiplier costs at most its length by the triangle inequality, and higher orders cannot affect a lower coefficient.
This is \(O(j/N)\) with a constant at most \((2^\kappa+\kappa)L\).
The first line has zero coefficients below \(j\) and coefficient \(B(0)(1+j/N)u\) at \(j\), of modulus at least \(c\) regardless of the size or sign of \(u\).

The reciprocal of \(T_\rho\) has constant one and quadratic norm at most \((1-\rho)^{-\kappa}\).
Hence its convolution preserves the indicated first-line coefficient, and the error there is bounded by the last display times \((1-\rho)^{-\kappa}\).
For \(d\ge1\), subtracting one from \((1-z^d)/(1-\rho z^d)\) gives \(-(1-\rho)z^d/(1-\rho z^d)\).
This difference has supremum at most one and squared quadratic norm \((1-\rho)/(1+\rho)\).
Telescoping with each ratio bounded by two gives
\[
 \|1-T/T_\rho\|_{H^2}
 \le (2^\kappa-1)\sqrt{(1-\rho)/(1+\rho)}.
\]
The bound includes repeated factors and the empty product.
Coefficient Cauchy–Schwarz bounds the cost of replacing \(TW/T_\rho\) by \(W\) at \(j\) by \(L\) times this display.
First fix \(\rho<1\) so this is at most \(c/8\), then take \(i\) large so the divided error is at most \(c/8\).
This gives \(3c/4\) as a lower bound, contradicting (6).
Only the regularization method comes from [C0147 v198](../../claims/Yin_C_G0147_v198.md#pair).
Uniformity in the degrees here follows from the displayed estimate.

### The two uses of v39 and their prerequisites

I checked [v39 (5)–(7)](../../claims/Yin_C_G0917_v39.md#statement) together with the following supporting steps.

* In [v38 (1)–(2)](../../claims/Yin_C_G0917_v38.md#statement) the minimum positive weight among the finitely many denominator terms bounds the powers contributing on a bounded interval.
  With no positive weight only power zero occurs.
  At an irreducible \(\pi\) dividing no allowed binomial product, integrality of all \(C_v\) in the valuation ring forces some \(Q_v\) to be a unit there, since otherwise \(P=Q\sum C_vY^v\) also has every coefficient divisible by \(\pi\).
  The integer grading is positive on the required finite positive supports by rational approximation.
  Independent Laurent parameters distinguish equal degrees and preserve a unit coefficient for the minimum valuation.
  The substitution is a Laurent automorphism before localization, so coprimality survives over the parameter field, with a possible common \(z\) excluded by \(Q^*(0)=Q_0\ne0\).
  Scaling Bézout and reducing \(Q^*(S^*U+V)=\pi^h\) in the residue series domain \(h\) times gives an integral inverse, hence \(v_\pi(Q_0)=0\).
  Multiplying the allowed products with multiplicities covers every prime divisor, including the integer content test.
  The initial scalar is a unit by multiplication of least terms.
  Conversely division by \(Q_0\) in that localization suffices term by term.

* In [v39 (8)–(10)](../../claims/Yin_C_G0917_v39.md#orders) the grouped remainder uses only finite numerators of weight strictly above the cutoff and denominators with nonzero constant.
  This yields a positive margin in ordinary order divided by the scale, even for dense weight groups.
  Earlier localized terms give an integral Taylor series \(U^*/V^*\) without disk poles, with bounded lengths and degrees \(O(R_i)\) for each fixed group of terms.
  Subtracting it and shifting by \(d_i\) preserves the derivative congruence because
  \[
   (1+\partial/N)(z^d f)=z^d(1+d/N)(1+\partial/(N+d))f.
  \]
  The vanishing removes the apparent pole at zero.
  Taking \(B_i^*=B_i(V_i^*)^2\) clears the differentiated quotient, with derivative cost \(O(R_i/N_i)\) and unchanged denominator value at zero.
  Removing the vanishing monomial preserves the \(H^1\) norm by taking radial means to one for each fixed \(i\).
  At nonzero disk points the subtracted function is holomorphic and the scaling is a local unit, so actual pole orders are unchanged.

* For [complete agreement](../../claims/Yin_C_G0917_v39.md#complete), rank zero reduces to the integral constant.
  Otherwise the largest absolute basis image is \(R_i=o(m_i)\) and gives a nonzero limiting weight map after extraction.
  For each successive weight, the kernel has smaller rank and on horizons \(\lfloor\eta R_i/2\rfloor\) from the remainder margin its fixed images are negligible when \(R_i\to\infty\).
  The translated pole condition follows by restriction.
  For bounded scales the kernel is zero by integrality and eventual nonzero sign, and one coefficient suffices.
  Each localization conclusion concerns a fixed fraction and survives the choice of subsequence.
  This supplies every coefficient needed by v38.
  At this auxiliary scale \(m_i/R_i,N_i/R_i\to\infty\), and the Euler operator preserves the rational agreement modulo \(z^{m_i}\).
  By \(\mathcal P(m)\), v37 excludes right half-plane zeros for almost every character, so assertion 1 of v36 yields (5).
  For [the zero-weight part](../../claims/Yin_C_G0917_v39.md#zero-face), the now established (5) applies to each kernel fraction even for a zero limiting map.
  Horizons comparable to \(R_i\) need only \(\mathcal P(R)\) at smaller scales.
  This proves (6) without excluding poles at \(R_i\).

* For [the finite horizon](../../claims/Yin_C_G0917_v39.md#finite), bounded horizons use ordinary recursion with \(|V_i(0)|\ge1\), and zero truncated numerator is immediate.
  Otherwise take \(m_i\to\infty\), truncate both polynomials below \(m_i\), and include the horizon itself in the group with weight one.
  Its presence forces the kernel to have strictly smaller rank.
  Each of the finitely many weights \(v<1\) has room for a horizon \(\lfloor c_v m_i\rfloor\) with \(0<c_v<\min(1-v,\eta)/2\).
  After subtracting them only weight one can still matter.
  If its shift \(d_i<m_i\), the remaining horizon \(m_i-d_i=o(m_i)\) is represented in the smaller kernel.
  A bounded remaining horizon again uses recursion.
  Otherwise comparisons with the remaining horizon stabilize within the kernel.
  Truncating both polynomials of its rational pair and retaining the difference representing the new horizon leaves a subgroup whose fixed images are bounded by constant multiples of that horizon, so the rank induction applies.
  Recombination multiplies a bounded number of binomials and preserves bounded lengths.
  If the minimum cost were unbounded, a subsequence tending to infinity could have no such further bounded subsequence.
  This proves precisely the uniformity needed for \(\kappa\).

### Agreement at the possible pole scale

The same pairs survive every fixed \(C\).
Taking the order of zero to be \(+\infty\), put \(h_i=\min(m_i,\operatorname{ord}_0 Z_i)\).
For every positive integer \(n\), eventually \(h_i/D_i\ge\lfloor nD_i\rfloor/D_i\ge n-1\).
This justifies the diverging horizon without a uniform starting index.
On a subsequence violating (4) the bounded integral lengths give fixed ordered coefficient lists after extraction.
Each exponent ratio has a further limit in \([0,\infty]\).
Both constants survive by \(K_i(0)\ne0\).
Shortening to the minimum of \(h_i\) and the first discarded order still gives \(l_i/D_i\to\infty\).
Discarding those terms preserves agreement below \(l_i\), including in the denominator since \(K_i\) has no negative powers.

The countably many integer combinations of remaining exponents admit simultaneous eventual signs by diagonal extraction.
Quotienting by eventual zero gives a totally ordered finitely generated torsion-free group, hence a finite free lattice.
Evaluation on representatives of a basis defines actual homomorphisms recovering the finite list eventually.
Each fixed positive element has eventually positive image and the limits divided by \(D_i\) give a nondecreasing additive \(\lambda\).
Thus the finite positivity requirement of v36 holds.
Dividing by the full integral Laurent gcd normalized to least exponent zero preserves both least exponents by additivity.
The gcd specializes with nonzero constant eventually, so it cancels in the Taylor germ over \(\mathbb Q\).
Coprimality of \(P',Q'\) persists over \(\mathbb Q[\Gamma]\).

Now \(D_i=o(l_i)\), \(l_i/N_i\le m_i/N_i\to0\) and \(\mathcal P(D)\) holds on this extraction.
The original witnesses supply v39 (6) at horizon \(l_i\), giving the initial sign of \(Q'\) and integral binomial divisibility of \(Q'_0\) in the kernel ring, hence also in the full ring.
A separating integral direction gives nonnegative mean logarithm for each nonzero integral Laurent factor by the extremal coefficient in one-variable Jensen.
The positive part is bounded, so the fiber lower bound controls the negative part as well.
Nonconstant binomials \(1-X^\beta\) have mean logarithm zero by uniform circle evaluation.
Additivity gives \(m(Q'_0)=0\), including the empty product.
In rank zero the same conclusion follows from the sign alone.

### Passage from the analytic witnesses to v36

For [v37](../../claims/Yin_C_G0917_v37.md#statement), use \(R_i=D_i\) and horizon \(l_i\).
The specialized degrees are \(O(D_i)\), \(N_i/D_i\to\infty\), and \(1+\partial/N_i\) preserves the ideal of order \(l_i\).
Every fixed nontrivial character has eventually zero integral on the specialized circles.
This gives weak convergence to Haar probability by uniform approximation with character sums, also obtained by the product kernels of v37.
Convergence of the finite exponential sums is locally uniform along converging phases even if weights coincide.

Write \(p_i,q_i,a_i,b_i\) for the evaluations of \(P'_i,Q'_i,A_i,B_i\) on the random lift, respectively, and \(E_i=q_i^2 a_i-b_i p_i q_i\) as in v37.
I checked the following three interfaces in its proof.

1. Clearing the differentiated quotient uses the square \((Q'_i)^2\) of the reduced denominator.
   The numerator of the derivative correction is \(((\partial P'_i)Q'_i-P'_i\partial Q'_i)/N_i\), of norm \(O(D_i/N_i)\).
   The cleared residual before dropping this correction has bounded \(H^1\) norm and vanishes to order \(l_i\).
   At \(v=\Re s>0\) this gives the expected error \(O(e^{-v l_i/D_i}+D_i/N_i)\).
   Disk averaging on a slightly larger compact neighborhood gives convergence to zero in expected supremum on compact subsets.
   Thus one may require vanishing compact error outside angles of probability \(o(1)\) by Markov's inequality.
   For a denominator bound \(D\ge1\) and center lower bound \(c_0>0\), Jensen at radius \(e^{-1/D_i}\) costs at most \(\log(D/c_0)/\log(D/\delta)\) in probability to retain \(|b_i(1)|\ge\delta\), for \(0<\delta<1\).
   Along retained angles with vanishing compact error the bounded \(b_i\) have a subsequential holomorphic limit \(b\not\equiv0\).
   On a disk isolating a denominator zero of order \(k\) with numerator nonvanishing and with \(b\) nonzero on the boundary, let \(u\) count the zeros of \(b\).
   At a limiting phase with no common zero, \(q_i^2a_i\) converges uniformly on this boundary to \(bp_\chi q_\chi\) by the residual estimate.
   Rouché gives counts \(u,k,u+k\) for \(b_i,q_i,q_i^2 a_i\), hence \(u-k\) for \(a_i\) and at least \(k\) actual poles after cancellation.
   Disjoint disks with lower bounds on the test function preserve any strict weighted-count threshold.
   A violating sequence of retained angles approaching a good phase would contradict these counts.
   Open phase neighborhoods, increasing unions by starting index, then \(\delta\downarrow0\) give the probability inequality of v37 (6).
   Integrating thresholds and using Fatou gives its expectation inequality.
   A zero of a nonidentically zero restriction in either open region off \(\Re s=1\) would persist on an open set of positive Haar measure, forcing a positive lower limit of pole probability on a single compact rectangle there.
   Replacement witnesses for that rectangle preserve the same Taylor data and limiting pair.
   Their bounds need only be uniform in \(i\) for that rectangle.

2. With the original witnesses, each pole \(a\) contributes all its periodic lifts at \(v=D_i\log(1/|a|)\).
   A unit-integral vertical test averages to \(1/(2\pi D_i)\) per order over those lifts.
   For a smooth radial test \(0\le\phi(v)\le v\) of compact support this gives \(2\pi\mathbb E Y_{i,\phi\psi}=D_i^{-1}\sum_a\phi(D_i\log(1/|a|))\le M_i\), counting orders and writing \(\psi\) for the vertical test.
   The \(2\pi\) agrees with the mass of \(\Delta\log|q_\chi|\) at a simple zero.
   For \(\mu(v)=\int\log|q_\chi(v)|\,d\chi\), the separating coordinate in v37 leaves a coefficient of fixed nonzero modulus and bounded degree.
   Jensen bounds the means on these fibers, and the centered root logarithms have uniformly bounded squared integrals by comparison near zero with \(1+|\log|t||\).
   This justifies averaging the zero identity and truncating logarithms with mean error \(O(1/L)\) at depth \(L\), including the limit to \(Q'_0\).
   Since \(\int\psi''=0\), the averaged zero identity and count comparison give \(\int\mu\phi''\le\liminf_i M_i\).
   The smooth cutoffs of \(v\) in v37 have second derivatives of bounded absolute integral and endpoint integrals \(+1,-1\) by rescaling and the changes of slope.
   Consequently \(m(Q')-m(Q'_0)\le\liminf M_i\) for the actual pole masses on the extraction.
   This is strictly below \((\log 2)/8\) by (3).

3. Each original Blaschke factor costs at most \(v/D_i\) in mean negative log modulus at radius \(e^{-v/D_i}\).
   Thus \(\mathbb E(1-|b_i(v)|)\le C_1v\), also for the empty product.
   For the truncation \(T_L\) of v37, the inequality \(|b_i|T_L\le|a_i|+L|E_i|\) follows by dividing the residual bound by \(|q_i|^2+L^{-1}\).
   The additional cost is at most \(LC_1v\).
   Take the lower limit in \(i\) at fixed \(v,L\), then \(v\downarrow0\) by bounded continuity and finally \(L\uparrow\infty\) by monotone convergence off the null zero set.
   This gives \(\int |P'/Q'|\le H\) for the original \(H\).
   Neither the normalized entropy pair nor rectangle-specific bounds enter this estimate.

### Denominator exclusion and the length bound

I checked [v36](../../claims/Yin_C_G0917_v36.md#statement) for both the complete case of v39 and the final invocation.
A pair containing a monomial has no common zero, covering rank zero as well.
Otherwise a separating coordinate makes the end coefficients units over the base Laurent ring.
The nonzero resultant persists over \(\mathbb C\), giving complex coprimality from rational coprimality.
For a base parameter off its zero set the possible common-zero times are countable, each excluding only finitely many last coordinates.
On a rational disk with zero-free denominator boundary the contour power sums count multiplicities and give a holomorphic product of numerator values by Newton's identities.
The preceding choice of complex parameters prevents identical vanishing.
The identity theorem on successive circle arcs and a countable cover therefore exclude common zeros almost surely on the whole plane.
This supplies precisely the simultaneous assertion used in v37.

For assertion 1 of v36, the zero-free restrictions give a harmonic averaged logarithm depending only on the real part, hence affine.
Subtracting from a common upper bound on each disk justifies averaging the mean-value identity by Tonelli.
The initial unit gives nonnegativity and truncation at the zero-weight limit gives limsup at most zero.
Continuity at the origin follows by the separating-coordinate Jensen formula.
Thus the mean is zero, and Boyd's classification after a monomial shift gives binomial divisibility with multiplicities.

For assertion 2 of v36, truncating the logarithm before passing to weak limits gives the specialization limsup bound.
Since \(2^{1/8}<5/4<\theta\), where \(\theta^3-\theta-1=0\), late specializations have unit leading coefficient and all monic irreducible factors have measure below \(\theta\).
Smyth gives reciprocity, allowing the sign for \(z-1\), and separation on the support and its reflection lifts this identity.
The pole condition, almost sure coprimality and reflection therefore confine zeros off the imaginary axis to \(\Re s=\pm1\) almost surely.
An imaginary zero contradicts time integrability on some bounded interval by coprimality and Haar invariance.
Disk persistence extends confinement to every nonidentically zero factor restriction.
A zero-width irreducible divides a binomial, so in its primitive coordinate it is associated to \(z-\zeta\) for a root of unity \(\zeta\).
Coprimality makes the numerator nonzero there on almost every complementary fiber, giving a nonintegrable circle pole.

For a normalized irreducible of positive width \(w\), surviving extreme weights force a zero almost surely.
Otherwise an entire logarithm \(g(s)=\sum d_k s^k\) satisfies \(\Re g(s)\le C+w|s|\).
The nonnegative deficit on radius \(R\) gives \(|d_k|R^k/2\le C+wR-\Re g(0)\) for \(k>0\).
This makes \(g\) affine, contradicting slopes zero and \(-w\) at the two real ends.
A zero on line \(a=\pm1\) persists there for nearby phases.
The factor and its reflection therefore have common restriction zeros on an open set of phases, forcing association by the simultaneous coprimality result.
For last coefficient \(b_i\) the comparison of ordered endpoints gives an associate scalar \(\overline{b_i}e^{-2aw}=1/b_i\), hence \(|b_i|=e^{aw}\).
A single specialization preserving the order on all factor supports retains every coefficient.
Reversing the specialized factors gives monic divisors of the monic integral reversal of the signed denominator.
Their coefficients are algebraic integers.
Galois permutation preserves supports and width, so every conjugate of the last coefficient has modulus \(e^{\pm w}\), with at least one expanding by the norm.
Distinct conjugates require distinct factor occurrences.
The endpoint Jensen bounds thus give \(0<m(f)\le m(Q')\) for the monic minimal polynomial of an expanding conjugate.
Smyth gives reciprocity again, so its degree \(d\) is even and at least two with exactly half the roots expanding.
Dimitrov applies to this noncyclotomic irreducible and yields \(e^w\ge2^{1/(4d)}\), forcing \(m(f)=dw/2\ge(\log 2)/8\).
This contradiction leaves \(Q'=\pm1\).

Consequently \(\int|P'|\le H\), and each Fourier coefficient has modulus at most \(H\).
There are \(t\ge1\) nonzero terms, eventually specializing to distinct integer frequencies with the same nonzero integral coefficients.
For each specialization the long average in JKS24 equals its normalized circle integral by periodicity.
Weak convergence applies to the fixed continuous function \(|P'|\).
Hence
\[
 26H\ge\sum_{k=1}^t\frac1{k+1}\ge\int_2^{t+2}\frac{dx}{x},
 \qquad
 \ell(P'_i)\le Ht\le 2H(e^{26H}-1)\le 2(1+H)e^{26H}.
\]
This step is necessary since cancellation need not decrease length, as \((1-z^n)/(1-z)\) illustrates.
The agreement \(K_i\equiv\pm P'_i\bmod z^{l_i}\) with \(l_i>CD_i\) covers every integer \(j<CD_i\), including the last index for nonintegral \(CD_i\).
This contradicts the selected violation of (4).
All extractions work for bounded \(D_i\), where the smaller-scale condition is vacuous on that subsequence.

### Source accuracy and limits

I found adequate evidence for the substantive inputs to v40.
I accept the external theorems below at statement and applicability depth.
I did not audit the original external proofs or use a proof assistant.

* For the elementary analytic steps I checked the disk kernel, positivity and reproduction in [ABR01, 1.15–1.16, 1.20–1.21, pp. 12, 14–15](../literature/ABR01/readme.md#selected-poisson-attribution) and [Keh25, Lemmas 5.26–5.27, p. 55](../../literature/pdf/Keh25.pdf#page=55) for Parseval on the closed span of the nonnegative circle monomials.
  The Taylor series on each smaller circle converges uniformly in that span.
  For finite free lattices, polynomial factorization and Bézout I used the [integer module statements](../literature/Hun74/Yin_U005.md#hun74-u005) and [the precise algebra sources in R1560](Yin_R_G1560_v1.md#scope-and-source-completeness).
  I checked [BR10, Chapter 7, Corollary 1.2, p. 122](../../literature/pdf/BR10.pdf#page=134) against [C0147 v201](../../claims/Yin_C_G0147_v201.md#poles).
  The former states the one-variable normalization and the latter gives the direct Bézout method, now distinguished in v38.
  The v38 text before its assessment reproduces the R1560 digest on restoring just the earlier attribution in memory.
* I used the recorded [Haar and polynomial Jensen formulas](../literature/Den09/Yin_U001.md#mahler-measure), [centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001), [strict disk comparison with multiplicities](../literature/Sha23/Yin_U001.md#rouche-disk) and [Blaschke convention](../literature/Smy71/Yin_U001.md#smy71-inner-products).
  The centered formula allows boundary zeros and the disk comparisons use zero-free boundaries.
  For the CE11 normalization I compared [R1523](Yin_R_G1523_v1.md#source-completeness-and-limits-of-reliance) and checked the local calculation in v37, where the normal on a hole gives \(+2\pi k\) for order \(k\).
  I confirmed [R1559's locator finding](Yin_R_G1559_v1.md#source-accuracy-and-limits-of-reliance) in the original [PR04b, p. 482, (1)](../../literature/pdf/PR04b.pdf#page=2).
  The inspected [v37 attribution](../../claims/Yin_C_G0917_v37.md#means) and [source note](../literature/PR04b/readme.md#ronkin) gave §1 where the correct section is **§2**.
  This concerns the name and normalization of the average only and has no mathematical effect.
* I checked the published [Boy81, §3 (12), p. 457](../../literature/pdf/Boy81--published.pdf#page=5) and [§5, p. 459](../../literature/pdf/Boy81--published.pdf#page=7) for the upper estimate proved locally and the measure-one characterization respectively.
  I verified [Smy71, p. 169](../../literature/pdf/Smy71.pdf#page=1) for algebraic integers other than zero and one and [Dim19, arXiv:1912.12545v1, Theorem 1, p. 1](../../literature/pdf/Dim19.pdf#page=1) for the house in degree \(d>1\).
  I checked [JKS24, arXiv:2303.10919v2, Theorem 1.1(i), p. 3](../../literature/pdf/JKS24.pdf#page=3) and [the integer-period equality, p. 4](../../literature/pdf/JKS24.pdf#page=4) against [the source unit](../literature/JKS24/Yin_U001.md#jks24-u001).
  The factor is \(1/26\) with denominator \(k+1\) for ranks starting at one, with no finite-time assertion required.

The proof bounds the indicated prefixes for each fixed multiple of \(D_i\).
Coefficients beyond the prescribed horizon can even be changed arbitrarily.
It supplies neither arithmetic witnesses nor the necessary conflicting coefficient growth for a determinant application.
I have made no completion assessment of [Yin's G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract) or the [common unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0917 v40 statement](../../claims/Yin_C_G0917_v40.md#statement) | All assumptions, (1)–(4), real coefficients, both orders of limits, uniform constants, actual pole orders, replacement witnesses and bounded scales. |
| [Finding](#finding) | [Normalization and collision](../../claims/Yin_C_G0917_v40.md#entropy) | Entire derivation of (5)–(6), real compact limits, infinite lists, dependence of total length, common power, constant and quadratic estimates. |
| [Finding](#finding) | [First disagreement](../../claims/Yin_C_G0917_v40.md#error) | Exact use of v39 through order j minus one, formal differential identity (7), truncation, error and leading coefficient (8). |
| [Finding](#finding) | [Regularized division](../../claims/Yin_C_G0917_v40.md#inverse) | Both norm estimates, uniformity in all exponents, order of choices, contradiction and the same pairs for all fixed C. |
| [Finding](#finding) | [Limit and cancellation](../../claims/Yin_C_G0917_v40.md#limit) | Entire extraction, shortening, specialization, integral gcd, v39 (6), all three v37 interfaces and every v36(2) hypothesis. |
| [Finding](#finding) | [Length](../../claims/Yin_C_G0917_v40.md#length) | Haar limit, coefficient and support bounds, (9), nonintegral endpoint, (4) and limits on application. |
| [Finding](#finding) | [C0147 v199 entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Both parts of (4), digit moments, ties, zero energy and (5). |
| [Finding](#finding) | [C0147 v199 shifts](../../claims/Yin_C_G0147_v199.md#supports) | (6)–(7), uniform sizes and the intermediate band. |
| [Finding](#finding) | [C0147 v199 collision](../../claims/Yin_C_G0147_v199.md#collision) | Joint entropy and tail restoration through line 119 only. |
| [Finding](#finding) | [C0147 v198 method](../../claims/Yin_C_G0147_v198.md#pair) | Eventual signs and regularized division as methods only. |
| [Finding](#finding) | [C0917 v39 statement](../../claims/Yin_C_G0917_v39.md#statement) | (1)–(7) including the pole condition on subsequences and the different horizons. |
| [Finding](#finding) | [v39 expansion](../../claims/Yin_C_G0917_v39.md#orders) | Locally finite weights, ordinary shifts and the finite remainder margin. |
| [Finding](#finding) | [v39 translation](../../claims/Yin_C_G0917_v39.md#translation) | Shifted derivative, integrality, analytic bounds and inherited pole conditions. |
| [Finding](#finding) | [v39 complete case](../../claims/Yin_C_G0917_v39.md#complete) | Rank and weight inductions, v38 criterion and full denominator classification. |
| [Finding](#finding) | [v39 zero face](../../claims/Yin_C_G0917_v39.md#zero-face) | Smaller scales only, including zero limiting map and bounded scales. |
| [Finding](#finding) | [v39 finite case](../../claims/Yin_C_G0917_v39.md#finite) | Entire finite-horizon induction, group construction, terminal weight and bounded cost on subsequences. |
| [Finding](#finding) | [C0917 v38](../../claims/Yin_C_G0917_v38.md#statement) | Expansion and equivalence in the integral kernel ring. |
| [Finding](#finding) | [v38 grading](../../claims/Yin_C_G0917_v38.md#specialization) | Finite grading, parameters, primitivity and valuation extension. |
| [Finding](#finding) | [v38 reduction](../../claims/Yin_C_G0917_v38.md#coprime) | Localization, polynomial identity, series reduction and divisibility. |
| [Finding](#finding) | [C0917 v37](../../claims/Yin_C_G0917_v37.md#statement) | All three statements as used at the auxiliary scales and at D. |
| [Finding](#finding) | [v37 proof](../../claims/Yin_C_G0917_v37.md#proof) | Phases, cleared residual, disk counts after cancellation, exclusion, logarithmic means, periodic lifts, first moment and boundary limit through (3). |
| [Finding](#finding) | [C0917 v36](../../claims/Yin_C_G0917_v36.md#statement) | Both denominator restrictions, with the full order, integrality, measure and exceptional-set hypotheses. |
| [Finding](#finding) | [v36 proof](../../claims/Yin_C_G0917_v36.md#argument) | Simultaneous coprimality through the arithmetic conclusion of (6), including assertion 1 in v39 and assertion 2 in v40. |
| [Finding](#finding) | [JKS24 U001](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i) and integer-frequency normalization in v2. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict threshold, exceptions and both reciprocity uses. |
| [Finding](#finding) | [Dim19 via Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-house) | v1 house estimate for the minimal polynomial and the factor of one half in its total logarithmic measure. |
| [Finding](#finding) | [PR04b attribution](../literature/PR04b/readme.md#ronkin) | Normalization and section locator only. |
