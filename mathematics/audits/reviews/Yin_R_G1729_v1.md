---
author: Yin
---

# Independent whole-proof review of the signed Taylor coefficients in C917 v131

## Finding

**I recommend acceptance of the full fixed argument, including (2)–(7), the simultaneous rational examples and the analytic dyadic application.**
I found no mathematical gap or unresolved necessary source input at these scopes.
The length estimate holds at every allowed prime power, whereas the general individual coefficient bound and (6) require sufficiently large \(j\).
The sign and index may change with the deletion.
This finding makes no Claim assessment or Task decision.

I reached this finding at 2026-12-13T10:48 UTC as an independent Codex reviewer for Yin, the human record author.
I had no part in development or repair and received the fixed input and review assignment without proposer discussion, defense or a prior verdict.
I checked the [entire candidate](../../claims/Yin_C_G0917_v131.md#data), lines 1–244, SHA-256 `A8F2424E1CF1A0EF6415BFB78DA64A3C69C4ED295FD49364E807FA4A6591745B`.
The supplied integrated base was `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The digest identifies the working input separately from that base.
I formed my findings from the candidate, the mathematical arguments behind its premises and the necessary source evidence before consulting earlier project review findings.
I then compared the applicable earlier evidence identified below.

### Data and scales, lines 7–64

With probability arclength the log mean of \(1-\gamma z\) is \(\log^+|\gamma|\), including zero mean for a circle root.
Thus \(m(F_l)=l\mu\) with multiplicities, without a division by \(d\).
For integral \(F_1\) the [Euler recursion](../../claims/Yin_C_G0917_v22.md#euler) successively removes the factor with exponent minus the next residual coefficient.
Each division preserves integrality even for negative exponents.
In \(F_1=\prod_r(1-z^r)^{e_r}\) comparison of negative logarithmic derivatives gives
\[
 t_l=\sum_i\beta_i^l=\sum_{r\mid l}r e_r,\qquad
 e_l=l^{-1}\sum_{a\mid l}\mu_{\rm M}(a)t_{l/a}.
\]
This proves the asserted integer specialization.
Only \(e_{jn}\) for \(1\le n\le M\) are needed on the full input.

We have \(2\le j,\ jg\le g^\delta,\ g<1/2\), so \(M>0\).
Uniformly as \(g\to0\),
\[
 N\ge Lg^{-\delta},\qquad 4L-jg\le jgM\le4L,\qquad
 K_*/M\ge jL/4,\qquad K_*=L^2/g .
\]
Each compulsory deletion consumes more than \(1/(jM)\) of positive depth.
The count is at most \(jM\mu\le4L\mu/g\), at most \(4B_*L\) in the stipulated special case and at most \(4\mu K_*/L=o(K_*)\) in general.
Thus the mandatory set fits any fixed positive budget fraction eventually.
Equality at the depth threshold permits retention.
These estimates control the compulsory set alone.

### Why the lower bound is available at this very cutoff

I checked [v130](../../claims/Yin_C_G0917_v130.md#statement) through the moment, determinant and analytic residue arguments, including the underlying [v129](../../claims/Yin_C_G0917_v129.md#statement) and [v128](../../claims/Yin_C_G0917_v128.md#statement) proofs.
The respective working SHA-256 digests in that order were
`06605EF069C436D837562A297B086B9E7F327805AA27DFE200560929FCAB17CD`,
`564556594B34751F7E0D46DA01DB0B9D619F938A41C8E996042DEC62B5447C82` and
`D7688103BB5B46CF8A15FAD129448916E15986E2338CE09FAAFE18155B47D58F`.
The following checks use their arguments directly.
An estimate maximizing over shorter cutoffs would not by itself give the required unnormalized cost at \(M\).

**Prime pairs.**
In v128 the step satisfies \(qjg\le e^{-3\delta L/4}\).
The largest depth gives \(|\lambda_i|\ge g\) there, and every \(|\lambda_i|\le e^{-2\sigma L}\) eventually.
Hence \(F(1)\le-4\sigma,\ F(3)\ge0\), with slopes in \([\alpha/8,1]\).
The interval \(I\) lies inside \((1,3)\) with the stated bounds on \(F\).
For fixed \(b\), both \(\log H,\log R\) are comparable to \(L\) and \(R/H\to\infty\).

I checked the prime average in v128 (4) for all fixed reduced classes used in the extraction.
[Ked07, Theorem 4](../literature/Ked07/Yin_U001.md#siegel-walfisz) gives the count \(\asymp RH/L^2\) by subtraction and multiplication.
Excluding the varying prime \(p\) loses proportion \(O(L/H+L/R)\).
With \(P_0=L^{12}\), the box approximation has \(Q\le RH/P_0,\ |\beta|\le Q^{-2},\ |\beta|RH\le2P_0/Q\).
For \(Q>P_0\), Cauchy–Schwarz leaves the full integer interval in \(r\).
The diagonal costs \(O(R^2H)\) in the square, and each block of length \(\lfloor Q/2\rfloor\) in the nonzero differences has spacing at least \(1/(2Q)\) modulo one.
The normalized square is
\[
 O\!\left(L^4/H+L^{-8}+L^5/R+L^{-7}\right)=o(1).
\]
For \(Q\le P_0\), \(W=\operatorname{lcm}(Q,w)\le wP_0\) with \(w\) fixed.
The uniform absolute prime-count error with exponent 100, divided by the fixed-class count and summed over compatible classes, gives cumulative error \(O_w(WL^{-99})\) on each side.
Partial summation costs a further factor \(O(1+|\beta|RH)\), still giving \(o(1)\).
Reduction of units has equal fibers.
For a second unit \(y\), expansion of the first class indicator leaves normalized characters \(\mu_{\rm M}(D_l)/\varphi(D_l)\) by the divisor sum, with \(Q\mid wD_l\).
They tend uniformly to zero as \(Q\to\infty\), since \(D/\varphi(D)\le1+\log_2 D\).
For bounded \(Q\) the fixed-denominator tests force \(|\beta|RH\to\infty\), so integration in \(r/R\) gives decay after replacing the rescaled logarithmic densities by their uniform limits.
Subdivision handles continuous weights.

On a closed interval inside the limiting \(I\), removing the finitely many zeros of divergent normalized affine differences permits uniform convergence of the amplitudes, retaining at least one strictly positive limit.
Bounded \(N\)-scaled differences modulo fixed rational denominators give equivalence classes by taking common multiples.
Within each class \(q\rho_i\) is eventually integral since its denominator divides a fixed integer and its distance from an integer is \(O(e^{-3\sigma L}+q/N)\).
The residual differences are \(O(q/N)\), the real parts are comparable to \(qL/N\), and bounded log amplitude ratios force \(L(a_i-a_l)=O(1)\).
Thus \(\lambda_i/\lambda_l\to1\), giving exactly the phase and slope limits in v128 (8).
When \(p\to\infty\) one fixed common denominator suffices.
For fixed \(p\), if all the tests with \(a\le a_*=\lfloor\log_p m_0\rfloor\) vanished in the nontrivial case \(A>a_*\), Fourier inversion would force an occupied orbit of size \(p^{a_*+1}>m_0\).
For \(A\le a_*\) one can clear the entire \(p\)-part.
Thus a permitted \(b\) and fixed classes make one group sum nonzero at zero.
Analyticity gives a smaller interval where it stays bounded away from zero, admitting a positive rectangle of products with a fixed margin.
Between groups \(RH\|db(\tau_i-\tau_l)\|\to\infty\) for each fixed \(d\), so the mixed terms vanish in the mean square.
The positive group contribution and \(|S|\le m_0\) give the asserted proportion.
I compared [R1726](Yin_R_G1726_v1.md#finding) at this same digest and subsequence scope.

**The shifted rectangle and its full divisor sum.**
For a putative failure of v129 (3) take a sequence with maximum cost \(o(NL)\).
The simultaneous box differences multiplied by \(D!\) give the indicated step and divisible approximants since \(4\sigma m_0<\delta/4\).
The residuals vanish for real bases and pair oppositely for conjugates.
Here \(H=\lfloor e^{h_0L/2}\rfloor\), so \(qH^3/N=o(1)\).
At integer shifts \(qw\) with \(w=O(H^3)\) the divisors through \(D\) stay fixed, and the change in phase from each approximating integer is an integral number of turns.
The two discarded parts each cost at most \(2\mu e^{\alpha L/2}(1+\log(4jN))=o(1)\) by integration between opposite depths.
For angular projection the extra bound uses \(\sum|\log|\beta_i||=2\mu\).
Only reflection is needed for v131.

The quadratic normalization is \(B(n)/(jn)=e^{LF(n/N)}/((n/N)L)\), between constant multiples of \(H^{-9/2}/L\) and \(H^{-7/2}/L\).
In the normalized coefficient the denominator terms cost \(O_{\alpha,m_0}(1/L)\) by \(q/(n|\lambda_i|)\le8/(\alpha L)\).
The negative exponentials and divisors \(d\ge2\) lose at least \(\alpha L/16\) in the exponent.
The Taylor remainder is \(O(H^9H^{-40} B(n)/(jn))=o(1)\) since \(|\lambda_i|\le H^{-40}\).
This verifies v129 (5) at its own length.

Each good pair gives \(H^2\) shifts \(r_0=r-qv\), all comparable to \(R\).
Averaging over \(O(R)\) values gives at least a constant times \(H^3/L^2\) distinct pairs \((v,s)\) for one \(r_0\).
On enlarging to the product of the selected rows and columns the margin persists.
Every column has a good pair within shift \(qbsv\) of \(n_s=br_0s\).
The phase and log amplitude changes are \(O_b(H^3(e^{-3\sigma L}+qjg))=o(1)\).
Hence \(|S(n_s)|\gg1\) and rescaling the quadratic by \(b(bs)^2\) gives
\(H^{-2.6}\le |A_s^*|\le H^{-1.4}\) eventually.
Primality of \(r_0\) is unnecessary.

Since \(s>D\) is prime, the divisors through \(D\) in the exact quadratic coefficient are those of \(jbr_0\).
Substituting \(n_s=br_0s\) and multiplying by \(s\) gives the polynomial factor in v129 lines 190–193, including \(b^2/(2jr_0)\), and \(|\log|z||\asymp L/H\) for each exponential base.
The separation argument uses at most \(J_0=6Dm_0+1\) differences.
If more than \(H^{1-\epsilon_1}\) columns were within \(H^{-3}\) of one coefficient, the iterated intersections retain \(\gg H^{1-2^i\epsilon_1}\) points at step \(i\), since the short increments cost at most the current size times \(H^{1-\epsilon'}\).
The chosen exponents allow all steps.
Three differences per term kill every quadratic times its exponential, including repeated bases.
The final ordinary difference on the linear comparison yields
\[
 |A_t^*|H^{1-\epsilon'}\prod_{i<J}
 \frac{|1-z_i^{l_i}|}{1+|z_i|^{l_i}}\le4H^{-2}.
\]
Each ratio is at least \(\tanh(l_i|\log|z_i||/2)\gg H^{-\epsilon'}\).
This forces \(O(H^{-3+J\epsilon'})\) for \(|A_t^*|\), contradicting its lower bound.

After Cauchy–Schwarz the close pairs cost \(O(H^{-\epsilon_1})\) in the normalized square.
For the others \(H^{-3}<\lambda=|A_s^*-A_t^*|\le2H^{-1.4}\).
The monotone increments spaced by \(2\lambda\) meet \(O(1+H^2\lambda)\) integer neighborhoods.
Discarding distances below \(\sqrt\lambda\) and summing by parts between them each cost \(O(1/\sqrt\lambda)\) per neighborhood or complementary interval.
Thus the inner mean is \(O(\sqrt\lambda+H^{-2}/\sqrt\lambda)=O(H^{-1/2})\) uniformly in the linear twist.

Every product row has distinct primes \(r,s\) prime to \(bp\), so \(n=brs\) and every divided index in v129 (11) lie in \(I_{v_p(b)}\).
Writing \(B_l=l x_l\) leaves a common factor \(1/(rs)\) and exactly the four signs \(+,-,-,+\) from including neither, either or both primes.
A single measure of variation \(o(NL)\) therefore supplies \(Z\) as row and column factors times bilinear characters with total absolute weight \(O_b(\|\nu\|_{\rm TV}/(RH))=o(L)\).
Extending by those characters to unused rows is legitimate since the row indicator can be absorbed into the test.
Products preserve this form, so exponentiation costs \(\exp(o(L))\).
The positive power saving in \(H\) then gives \(o(L^{-2})\) in (12).
But \(p^{v_p(b)}\mid b\) clears the allowed denominator and \(f_{jn}\) is integral at every tested \(n\le M\).
Thus \(b(f_{jn}-y_{jn})+Z\) is integral and all these summands are \(1+o(1)\), contradicting the pair count.
The argument only needs fixed extracted constants on the alleged failure sequence.
It proves a uniform positive lower constant for fixed \(\alpha,\delta,m_0\), without an effective threshold.

**Return to v130.**
Reflection commutes with positive powers.
For \(x_n=-2\widehat{\log|T_0|}(n)/j\) the uncorrected term is \((s_{jn}-s_{kn})/(jn)\).
Pairing the squarefree divisors \(d,pd\) of \(jn\) with \(p\nmid d,\ d\mid n\) gives \(y_{jn}\) after the prescribed inversion.
A row at \(b\mid j\) contributes \(c_{b,l}/(bd)\) at \(n=bld\).
Grouping the inversion divisor with \(d\) retains just powers of \(p\), including one, as the combined harmonic, since the sum of Möbius values over its prime-to-\(p\) divisors vanishes otherwise.
The resulting denominator divides \(p^{v_p(n)}\), with no restriction on the sizes of the signed integers or on common factors.
This checks the [v122 product calculation](../../claims/Yin_C_G0917_v122.md#products) directly on the given list without importing an integral-minimum assumption.
Conjugation supplies real lists here.
Dividing any representing measure for the derivative moments by \(j\) supplies \(nx_n\) on each class.
Thus v129 gives \(c_0jNL=c_0K_*\) for the full cost.
No admissibility condition has been asserted for a list after deletion.

### Ordinary moments and simultaneous truncations, lines 66–124

The sign convention is \(\widehat\eta(n)=\int z^{-n}d\eta\).
For \(w=e^{v+\mathrm i\theta}\), the reflected moment of \(1-wz\) is \(e^{-|v|n+\mathrm i n\theta}\) and the germ moment is \(w^n\).
The factor two on the boundary comes from taking the real part.
At \(v=0\) square summability gives a radial \(L^2\) limit, identified by pointwise convergence away from the single zero.
The Poisson measure centered at \(\bar w\) for \(|w|<1\), or the atom at \(\bar w\) for \(|w|=1\), realizes \(w^n\).
All finite lists have representatives by polynomial densities, and the infimum is subadditive and absolutely homogeneous.

Each deleted label changes the reflected cost by at most two counting both sides, even if some factors cancel.
Taking \(0<c\le c_0/8\) leaves at least \(3c_0K_*/4\).
In particular \(2d\ge c_0K_*\) on the original list, excluding deletion of everything.
For \(v>0\), multiplying the Poisson law of radius \(e^{-v}\) by \(e^{Mv}z^M\) and rotating by \(-\theta\) gives
\[
 e^{\mathrm i n\theta} e^{Mv-v|n-M|}=w^n\qquad(1\le n\le M).
\]
Its variation is \(e^{Mv}\).
This uses just the positive-index modulation from [v26 (8)](../../claims/Yin_C_G0917_v26.md#test).
Complex measures and free other frequencies allow it without symmetry of the survivors.

For each retained positive depth \(v\le1/M\), the difference is \(n e^{\mathrm i n\theta}\int_{-v}^v e^{tn}dt\).
The measures before multiplication by \(n\) have variation at most \(e\) and vary continuously against continuous test functions through the atom at \(t=0\).
Their integral costs at most \(2ev\).
For \(b(t)=t\chi(t)\), the sampled coefficients have absolute sum \(O(M)\) and absolute second-difference sum \(O(1/M)\).
Multiplying the kernel by \((1-z)^2\) gives the second of the bounds \(O(M)\) and \(O(1/(M\|x\|^2))\) at \(z=e^{2\pi\mathrm i x}\).
Integrating their minimum gives \(O(1)\).
Convolution on measures and multiplication by \(M\) therefore cost \(O(M)\) for the factor \(n\).
The two positive depth sums total at most \((j+k)\mu\), so the error divided by \(K_*\) is \(O(\mu/L)=o(1)\).
This proves (3) uniformly, also for extra deletions and nonreal coefficients.

For \(0<\kappa<c_0/(4e)\) and \(0<\lambda<\kappa/16\), \(K+1>\kappa K_*\) gives \(K\ge M\) eventually and
\[
 2\lambda jL-(K+1)/M < (2\lambda-\kappa/4)jL<-\kappa jL/8 .
\]
The two constant-one sections multiply to one through \(K\) as germs.
All of the error begins in degree at least \(K+1\), and the sum of the absolute values of its coefficients is bounded by the product of the two lengths.
Thus under the two small-length assumptions \(|VW-1|<1\) on the entire closed disk in (4).
This controls the sections even if the original quotients have nearby poles.
Every reciprocal root of \(V\) has modulus below \(e^{1/M}\).
Its first \(M\) germ moments cost at most \(e\deg V\le eK<c_0K_*/4\), including the constant case.
The formal logarithm preserves the agreement through \(K\), contradicting (3).

There are \(K+1\) coefficients in either section, and
\(\log(K+1)=L+2\log L+\log\kappa+o(1)\).
For instance \(j\ge4/\lambda\) suffices for \(\log(K+1)\le\lambda jL/2\) eventually.
Averaging in the larger section then gives modulus at least \(e^{\lambda jL/2}>1\) at a positive index.
There is no assumption \(K\le d\), and the proof does not give a common sign or index across the choices.

### Pole conventions, lines 126–157

In the two full orbits the degree hypothesis forces all \(d\) images at each power to be distinct.
Each list is the complete root set of its monic irreducible polynomial over \(\mathbb Q\).
A shared image would identify the two polynomials despite their different largest moduli, since \(j>k\) and \(g>0\).
Inversion and then restriction preserve simplicity and disjointness.
These arguments also apply in the stated nonintegral case.

Equal surviving degrees leave only a constant polynomial part at infinity.
At a retained simple denominator root \(x\ne0\), the pole coefficient for \(X_0/Y_0\) is \(X_0(x)/Y_0'(x)\).
Expanding \(1/(z-x)=-\sum_{n\ge0}x^{-n-1}z^n\) as a germ proves the minus sign and the exponent in both lines of (5).
Only \(n\ge1\) discards the polynomial part.
Neither the side of the circle nor reality of the coefficients enters.
Writing \(F_k=Y_0\prod_{l\in E_0}(1-\beta_l^k z)\) leaves just the term with \(Y_0'\) on differentiation at \(x\).
Dividing \(F_j\) by its omitted factors therefore gives exactly the displayed weight change, with no vanishing denominator.
The individual coefficient result applies to this signed sum with its changed weights.

### The same rational input for all tested powers, lines 159–214

I checked [v118 (2)–(3)](../../claims/Yin_C_G0917_v118.md#statement) and its construction through the final rounding against [R1707](Yin_R_G1707_v1.md#finding).
The first 22,590 bytes of the current file have the reviewed digest.
The earlier linked-prime infima in v118 (4) are not used.
In particular that result alone would not justify independent corrections at all prime powers.

Fix each stage before choosing its degree, including a finite \(H_i\ge4/\varepsilon_i^2\), the required \(T_i\), and an integer offset for the interval of \(\xi\).
A large multiple of \(\operatorname{lcm}(1,\ldots,H_i)\) meets all the earlier strict bounds and \(J_0>i\varepsilon_i^{-3}\).
This strengthens the prime divisibility in the old statement and is allowed by its proof.
The logarithm defining the seed is local at zero.
Exponentiating its Taylor polynomial and then taking a sufficiently long section preserves the jet through \(J_0\) and keeps the section zero-free on the closed disk by uniform approximation.
For the resulting real \(O\), the finite Blaschke product \(z^bO^*/O\) has argument derivative \(b\) plus the Poisson kernels of the reflected roots.
It crosses \(-1\) simply \(b+\deg O\) times on the circle.
Choosing \(b=2^k-\deg O-2>J_0\) sufficiently large gives the required reciprocal seed with the two off-circle roots and no change through \(J_0\).

Both roundings fix the zero pairs and the two endpoint coefficients.
Only free interior coefficients are rounded, with mesh \(2/\ell\) off the center and \(4/\ell\) at the center.
The coefficient at the free place \(J_0<d/4\) stays strictly between consecutive integers, forcing least denominator \(\ell\).
Small disjoint disks about simple roots retain one root each under sufficiently small perturbations.
Real symmetry fixes the nearby positive pair individually, and reciprocal conjugation fixes the nearby circle roots by uniqueness.
For odd \(\ell\), \(\ell^dP(1+z/\ell)\) is monic integral since the coefficient in degree \(a<d\) gains \(\ell^{d-a}\).
It reduces to \(z^d\) modulo two because \(d\) is a power of two.
The paired even entries and central multiple of four give constant term \(2\bmod4\).
The monic Eisenstein criterion and the invertible rational substitution prove irreducibility.
For every power, the Galois action on the roots carries any fiber bijectively to any other, and the sole exterior root has a singleton fiber.
This proves degree preservation for every positive integer without intersecting infinitely many open conditions.

For the amplification write \(P_*\) for the large auxiliary prime called \(L\) in v118.
Each supported positive frequency has a unique auxiliary prime \(r_{a,b}>H_i\).
Any pair of supported frequencies \(at,bt\) for distinct tested powers must share that prime, which divides \(t\), and hence has opposite Fourier signs.
The circle log coefficients \(-1/(2|t|)\) give expected mixed interaction at least \(\tau^2/(4r_{a,b})\) for \(a<b\).
For \(m_1\) samples the different-index terms have variance \(O_{H_i}(m_1^3)\) by the square-integrable kernel and the count of overlapping index sets.
Same-index terms involve nonzero frequencies and have expected total absolute size \(O_{H_i}(m_1)\).
This gives simultaneous positive mixed bounds and finite negative discriminant bounds of order \(m_1^2\) as in v118 (6).

Put \(m'=\lambda'\log P_*\) with \(0<2C_{H_i}\lambda'<1\).
Of the adjacent powers of two available in \([4P_*m',16P_*m']\), at least one, \(s\), differs from \(d_0/2\bmod P_*\).
The class in v118 (7) for \(m_1\) modulo \(H_i!\) occurs in \([m',2m']\) eventually with \(H_i\) fixed.
Thus \(n=s-d_0/2-P_*m_1\asymp P_*m_1\) satisfies \(n\equiv1\bmod H_i!\) and \(P_*\nmid n\).
Both polygon lengths exceed \(J_0\), are coprime to one another and to all tested powers, and give degree \(2s\).
Their factors preserve the prefix.

Within the large sampled block the log resultants multiply by \(P_*\), and the log discriminants are at least \(P_*m_1(2\log P_*-C_{H_i}m_1)>P_*m_1\log P_*\).
The other block has mixed loss \(O_{H_i}(n)\) and log discriminants \(2n\log n+O_{H_i}(n)\) by separation of its parameters.
Across the two lengths each absolute binomial resultant is \(|u^{P_*}-v^n|\).
Nonzero integer dilations preserve density upper bounds, so negative log parts have bounded expectations per comparison, also against the fixed seed circle roots.
The off-circle seed evaluations eventually stay away from zero.
Total cross losses have expectation \(O_{Q,H_i}(m_1+1)\), hence are at most \(P_*m_1\) with probability tending to one.
The fixed powered seed comparisons are nonzero by the orbit argument.
Consequently the mixed lower bound divided by degree grows at least as a positive stage-dependent multiple of \(m_1\) minus a fixed constant.
The strict bounds for every pair and discriminant and the desired increase in degree coexist before rounding.
They persist by continuity for every sufficiently large final prime, which need not equal the seed prime.

Now \(g=\mu=m(P)\in(\varepsilon_i/2,2\varepsilon_i)\), with just one label at depth at least \(g/8\).
Reciprocity gives \(F_1=P\).
The traces below \(J_0\) vanish and \(t_{J_0}=-J_0\xi\).
For **every integer** \(1\le l\le H_i\), the identity \(-n[z^n]\log F_l=t_{ln}\) and divisibility of \(J_0\) put the first nonconstant logarithmic coefficient at \(J_0/l\) with value \(l\xi\).
Exponentiation gives (7) with the positive sign.
Uniformly in the allowed powers,
\[
 j\le H_i,\qquad jM\le4L/g,\qquad jK\le\kappa L^2g^{-2+\delta}.
\]
The last two bounds are \(o(J_0)\) by \(L=\log(1/\varepsilon_i)+O(1)\) and the extra lower bound on \(J_0\).
Thus every trace used in (1) is zero, and \(F_j,F_k\) are both one through \(K\), as are both full ratios.
A finite initial segment of the sequence can be dropped.

The exterior label is compulsory since \(jgM>1\), and removing it alone fits the budget.
Dividing out its factors gives the ratio in line 209 modulo \(z^{K+1}\).
Its coefficient in degree \(K\) is \((1-e^{-(j-k)g})e^{jgK}\).
Since \(1-e^{-x}\ge x/2\) for \(0\le x\le1\), the logarithm of this coefficient is at least
\[
 \kappa jL^2-jg+\log(jg/4)\ge \kappa jL^2/2
\]
eventually, since \(j-k\ge j/2\), \(jg\le g^\delta\) and \(\log(jg/4)\ge-L-\log2\).
This stronger example works even at \(j=2\).
For more deletions only the general conclusion is needed.

### Independent corrections and the determinant, lines 165–172 and 216–235

The [C147 v130 coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) apply after cancelling common factors for the quotient and accounting for the sign of \(1-z\) at order one.
Equivalently invert \(1-z^r=\prod_{s\mid r}\Phi_s^*(z)\), with \(\Phi_1^*=1-z\) and other factors monic.
This gives finite signed integers \(c_n\) and the quotient sign is positive at zero.
It includes \(A=B\) and the empty products.
No cancellation is made in the actual polynomial difference.

Let \(l_0=J_0/j\).
Since \(J_0/k=pl_0>l_0\), the first nonconstant coefficient of \((A/B)^jF_j/F_k\) is \(-jc_n\) at the first occupied \(n<l_0\), if any.
Otherwise it is \(j(\xi-c_{l_0})\) at \(l_0\), including the case \(c_{l_0}=0\).
No higher binomial can affect that place, and the distance of \(\xi\) from the integers exceeds \(1/3\).
Subtracting one and multiplying by \(B^jF_k\) of constant term one therefore gives a nonzero difference \(D_0\) with first coefficient of modulus at least \(j/3\).
Its order need not lie in the section through \(K\).
Removing the initial monomial gives \(0\le Z_{D_0}\le m(D_0)\) for \(j\ge3\).
There is no use of global integrality of \(D_0\).

I checked [v130 (4)](../../claims/Yin_C_G0917_v130.md#determinant) at \(C=D=1,\ A_1=A,\ B_1=B\), all other rows empty.
The additional degree cost is zero regardless of \(\deg A,\deg B\).
Here \(X=A^jF_j,\ Y=B^jF_k\) have constant term one and \(M'=m(X)+m(Y)=(j+k)\mu\).
At \(s=1/M\) the scaled log ratio has \(L^1\) norm at most \(2h_s\) by nonnegative individual Jensen means.
Undoing the damping multiplies positive moments by \(e^{sn}\).
For each original positive depth \(u\) the reflected moment minus this rescaled moment is
\[
 -n e^{\mathrm i n\theta}\int_{-u}^{-u+2\min(s,u)} e^{vn}\,dv .
\]
This covers crossing the circle and equality at \(u=s\).
Other depths have zero error.
The upper endpoint is at most \(s\), so the same kernel and Poisson bounds cost \(O(MM')\) in all.
The smooth symbol \(t e^t\chi(t)\) on the scaled log ratio costs \(O(Mh_s)\) including the derivative factor.
Thus \(jL\ll h_s+M'\).

For the upper bound I checked [v27 (2)](../../claims/Yin_C_G0917_v27.md#statement) with its proof and [R1547](Yin_R_G1547_v1.md#finding).
The reviewed digest matches the first 19,311 bytes.
The estimate allows distinct complex constant-one entries, common factors and an arbitrary nonzero initial coefficient of the difference.
The weighted cylinder count is \(M'+Z_{D_0}\) excluding the origin.
Common zeros contribute at most \(M'\) in the Jensen area identity.
The power substitution preserves the means and initial coefficient, and adds a zero model on its initial interval.
The local three-value estimate applies on the lifted disks, for instance with radii \(4\rho,6\rho\) inside \(8\rho\), since the ratio extends meromorphically past them.
Zeros after cancellation are still counted by \(X,Y,D_0\).
Bounded overlap charges each zero only a bounded number of times.
For the remaining disks the harmonic normalization bounds the spherical derivative by \(O(1/a)\).
The scaled inner factors clear all derivative poles and the Poisson estimate costs \(O(1+M'+\log(2+h_s))\) in the positive logarithmic mean.
The comparison error decays by the order of agreement.
The half-moment of the model logarithmic derivative costs \(O(\sqrt d)\) for model degree \(d\) by splitting into positive-real-part kernels.
Integration by parts cancels internal sides with the same model, leaving the two ends of the band, discarded perimeters, \(O(\sqrt{ad})\) per retained slab and an exponentially decaying error summable over the band.
The dyadic costs in v27 (15) are bounded by the interval log lengths or the geometric degree sum, and the residual iterated logarithm of the height is absorbable.
These estimates have absolute constants.

Use just \([1,M+1)\) with the Taylor polynomial through \(M\) of \(z(X/Y)'/(X/Y)\), regular at zero even if there are other poles.
Then \(\mathcal B\le\log(M+1)\) and the remaining single logarithm is \(O(1+M')\).
Consequently
\[
 jL\ll 1+(j+k)\mu+Z_{D_0}+\log(M+1).
\]
Here \((j+k)\mu/(jL)\le2\mu/L=o(1)\) and \(\log(M+1)\le L+\log L+O(1)\).
A sufficiently large fixed lower bound on \(j\) absorbs the latter term and the constant.
This proves (6) before taking the infimum, uniformly over both independent products, with dependence only on \(\delta\) in the model.

### Analytic dyadic consequence and arithmetic limit

For \(p=2\) and \(m_0=1\), v129 tests the odd class.
The derivative moments of \(G_h=F_h(-z)/F_h(z)\) there are \(-2s_{hl}\).
Subtracting the moments for \(h=j\) from those for \(h=k\) and dividing by \(2j\) gives \((s_{jl}-s_{kl})/j\) at each odd \(l\).
Thus one \(h\in\{j,k\}\) has cost \(\gg K_*\) **before** choosing \(U,E_0\) in [v130 (8)–(9)](../../claims/Yin_C_G0917_v130.md#residues).
The required distinct squares follow from all-power preservation, even if a doubled exponent exceeds the test range.
At \(x_i=\beta_i^{-h}\) they ensure simplicity and exclude \(F_h(-x_i)=0\).
Differentiating \(F_h(z)F_h(-z)=F_{2h}(z^2)\) gives the factor \(2x_i\) and the squared derivative in (8).

For any permitted nonzero \(U\), the retained residues of \(T=U(-z)G_h/U(z)\) are \(w_i U(-x_i)/U(x_i)\), allowing zero.
Removing their proper partial fractions leaves a rational function \(J\) regular at infinity, of degree at most \(r=\deg U+|E_0|\) by counting the remaining poles with multiplicity.
Here \(E_0\) denotes the omissions of v130, required to include every label with \(U(x_i)=0\), independently of the depth rule in v131.
If \(S\) is the retained absolute mass, splitting by side of the circle and by the four real and imaginary signs gives at most eight positive kernel sums with total weight at most \(\sqrt2 S\).
For each sum \(H\), the mean of \(|H|^{1/2}\) is at most \(\sqrt{2H(0)}\) by the positive square root and Fatou, including circle poles.
This bounds the \(L^1\) difference of the two positive logarithms by \(O(1+\log(1+S))\).

For nonconstant \(J=P/Q\), averaging \(\log|P-\zeta Q|-\log|Q|\) over \(\zeta\) gives \(\log^+|J|\).
The bounded positive part of the first logarithm and the integrable lower bound \(\log|Q|\) for its mean justify exchanging integrals.
Degree bounds the averaged moment cost by \(2r\) since the finite moment ball is a compact convex hull, as proved by finite affine reduction in v130.
Constant \(J\), including zero, has cost zero.
Rotation interchanges the positive and negative logarithms of \(T\).
The multiplier costs at most \(2\deg U\), so
\[
 K_*\ll r+M(1+\log(1+S)).
\]
Taking \(r\le c_1K_*\) sufficiently small and using \(K_*/M\ge jL/4\to\infty\) gives \(S\ge e^{c_2jL}\) for some \(c_2>0\).
This is an absolute sum at one selected power for each dyadic input, distinct from (5).
It requires neither an integral order nor v130 (11).

Finally the coefficient \(\ell\xi\) is prime to \(\ell\), while the leading coefficient of \(\ell P\) is \(\ell\).
Thus this integral multiple is primitive and has total log measure \(\log\ell+g\).
The prime may vary with the stage.
The zero trace prefix, amplified resultants, signed section and independent-correction lower bound coexist on the same rational examples.
The prefix is finite and gives no control over all later integrality requirements.
The result supplies no upper estimate of the indicated kind and settles neither alternative of the [common contract](../../tasks/Yin_T_G0002_v1.md#contract) adopted by [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

### Source completeness and evidence limits

I find the sources sufficient for these uses.
I checked the following retained passages at statement and application scope.

- [Den09 v1, §1, pp. 1–2](../literature/Den09/Yin_U001.md#mahler-measure) gives Haar probability and the total logarithmic integral.
  [Hay59, Part I, §1.2, (1.2), p. 4](../literature/Hay59/Yin_U001.md#hay59-u001) gives the centered Jensen signs, with the initial monomial removed where necessary.
  Neither Den09's normalized-height sentence nor the general display issue recorded for Hay59 enters the proof.
- [ABR01, p. 12, (1.15)–(1.16)](../literature/ABR01/readme.md#selected-poisson-attribution) gives the disk kernel with normalized boundary measure.
  I checked its coefficients by geometric expansion.
  [GMR18, arXiv v2, p. 14, (7.3) and Corollary 7.6](../../literature/pdf/GMR18.pdf#page=14) applies to the finite Blaschke product above, with a unimodular constant absorbed into the target.
- [Ked07, spring 2007, Theorem 4, p. 3](../../literature/pdf/Ked07.pdf#page=3) supplies the prime count with \(\epsilon=1\) and fixed exponent 100, uniformly in the modulus for reduced classes.
  I accept this statement with no effective threshold.
- [Con26d, Theorem 4.1, pp. 3–4](../literature/Con26d/Yin_U001.md#con26d-u001) applies to the monic integral translate after scaling.
  [Milne, Fields and Galois Theory, Kea Books 2022, Proposition 4.5, pp. 59–60](../../literature/pdf/Mil22.pdf#page=69) applies to the separable irreducible polynomials in characteristic zero.
  [Bell, 2017, Lemma 1, p. 3](../../literature/pdf/Bel17--author-2017.pdf#page=3) gives the cyclotomic factorization and inversion before sign normalization.
  [Shapiro, spring 2023, Lemma 7.27, (7.6), p. 73](../../literature/pdf/Sha23.pdf#page=73) agrees with the elementary simple-pole calculation here.

For persistence of simple roots I used the [recorded disk form of Rouché, Sha23, Corollary 7.44, pp. 83–84](../literature/Sha23/Yin_U001.md#rouche-disk).
On each fixed small circle the perturbation is below the positive minimum modulus of the unperturbed polynomial.
For the covering input I used the inspections in [v20](../../claims/Yin_C_G0917_v20.md#ahlfors), [R1543](Yin_R_G1543_v1.md#finding) and R1547 of Ahlfors, §21 (B₁), p. 181 and §26, pp. 188–189.
The normalized area counts multiplicity, the three-point count uses distinct interior preimages and the length constant absorbs the change of spherical metric.
For \(S(r)\le n+kL(r)\), the bound \(L(r)^2\le8\pi^2rS'(r)\) yields \(S(4\rho)\le n+8\pi^2k^2/\log(3/2)\) by integration when \(S(4\rho)>n\).
I accept the theorem at this disk scope.
The [Riesz normalization](../../claims/Yin_C_G0345_v904.md#area) is \(\Delta/(2\pi)\).
For the quadratic estimate [R1502](Yin_R_G1502_v1.md#finding) records the publisher inspection of Graham and Kolesnik, Theorem 2.2, p. 8.
Here the absolute curvature is \(2\lambda\) throughout and the direct increment proof supplies the estimate.

I compared the [Euler](Yin_R_G1522_v1.md#finding), [modulation](Yin_R_G1545_v1.md#finding), [binomial](Yin_R_G1383_v1.md#finding), [cutoff](Yin_R_G1702_v1.md#finding), [divisor-row](Yin_R_G1713_v1.md#finding) and [partial fraction](Yin_R_G1326_v1.md#finding) checks at the specific formulas used above.
I also compared [R1727](Yin_R_G1727_v1.md#finding) on the same v129 and v128 inputs after my own examination.
The multiplier and rectangle are fixed on the extracted subsequence, while the auxiliary approximation moduli and the interval \(I\) may vary.
I subsequently compared [R1728](Yin_R_G1728_v1.md#finding) at the same v130 digest and its precise bindings for (2), (4) and (8)–(9).
Its source checks include the finite-dimensional Carathéodory argument in lines 292–294 and the exchanges of integrals, at the same compact moment set and finite measure scopes.
I relied on the earlier independent coverage of v27 and v118 only at the unchanged arguments identified above.
I did not re-audit the original external proofs, verify the result in a proof assistant or make a completion finding.
Any adoption must retain the actual supporting versions, in particular v130 with its v129 and v128 inputs, and resolve their assessments at the scopes used.
This finding addresses v131 alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v131 Surviving factors](../../claims/Yin_C_G0917_v131.md#data) | Full hypotheses (1), scales, Euler integrality, mandatory label count, same deletion in both lists and allowed extra labels. |
| [Finding](#finding) | [v131 Section theorem](../../claims/Yin_C_G0917_v131.md#statement) | All of (2), constants, uniformity, both signs, individual coefficient threshold and dependence on deletion. |
| [Finding](#finding) | [v131 Ordinary moments](../../claims/Yin_C_G0917_v131.md#ordinary) | Both moment conventions, (3), modulation, phase, cutoff on complex measures and error at the full endpoint. |
| [Finding](#finding) | [v131 Simultaneous sections](../../claims/Yin_C_G0917_v131.md#sections) | All of (4), floors, lengths, closed disk, factorization, germ comparison, contradiction and extraction of a positive index. |
| [Finding](#finding) | [v131 Signed sums](../../claims/Yin_C_G0917_v131.md#residues) | Both orbit cases, (5), polynomial parts, signs, all pole locations, surviving derivatives and changed weights. |
| [Finding](#finding) | [v131 Rational theorem](../../claims/Yin_C_G0917_v131.md#rational) | One sequence for all indicated powers, exact denominator, degree preservation, full prefixes, every allowed deletion, (6) and analytic dyadic consequence. |
| [Finding](#finding) | [v131 Rational construction](../../claims/Yin_C_G0917_v131.md#prefix) | Strengthened choice of initial index, all power comparisons, (7), finite integrality, both vanishing positive-order prefixes and explicit one-label growth. |
| [Finding](#finding) | [v131 Independent corrections](../../claims/Yin_C_G0917_v131.md#difference) | Every pair of products, first coefficient, adjusted Jensen cost, specialization of v130 (4) and distinctness for (8)–(9). |
| [Finding](#finding) | [v131 Arithmetic scope](../../claims/Yin_C_G0917_v131.md#scope) | Normalization of the primitive integral multiple, simultaneous tests and limitations for the unrestricted question. |
| [Finding](#finding) | [v130 Full data](../../claims/Yin_C_G0917_v130.md#data) | Exact comparison with v131 (1), finite list and parameter dependence. |
| [Finding](#finding) | [v130 Moment convention](../../claims/Yin_C_G0917_v130.md#moments) | Positive frequencies, complex variation and derivative weights. |
| [Finding](#finding) | [v130 Complete products](../../claims/Yin_C_G0917_v130.md#corrections) | Empty rows and independent products at divisor one, with arbitrary degrees. |
| [Finding](#finding) | [v130 Required bounds](../../claims/Yin_C_G0917_v130.md#statement) | Reflected case of (2) for every admissible power and (4) with both extra multipliers one for sufficiently large powers. |
| [Finding](#finding) | [v130 Factor cost](../../claims/Yin_C_G0917_v130.md#linear) | (5)–(6), reflection, unit roots, phase, Poisson laws and smooth multipliers on measures. |
| [Finding](#finding) | [v130 Divisor inversion](../../claims/Yin_C_G0917_v130.md#inversion) | Real full list, squarefree pairing, surviving denominators and factor of \(j\) at the final cutoff. |
| [Finding](#finding) | [v130 Determinant](../../claims/Yin_C_G0917_v130.md#determinant) | Radial error (7), height, v27 substitution, absorption and first-coefficient qualification for (4). |
| [Finding](#finding) | [v130 Analytic conclusion](../../claims/Yin_C_G0917_v130.md#residues) | (8)–(9) under distinct squares, one deep label and selection before all multipliers and omissions. |
| [Finding](#finding) | [v130 Power selection](../../claims/Yin_C_G0917_v130.md#rotation) | Odd class, both signs and normalization of the two moments, derivative identity. |
| [Finding](#finding) | [v130 Omitted poles](../../claims/Yin_C_G0917_v130.md#tails) | Pole counts, absolute residue sum, kernel estimate, averaged log cost and exponential conclusion. |
| [Finding](#finding) | [v129 Valuation inputs](../../claims/Yin_C_G0917_v129.md#data) | Deep labels, finite integrality and reflected list with multiplicities. |
| [Finding](#finding) | [v129 Admissible lists](../../claims/Yin_C_G0917_v129.md#valuation-norm) | (2), real lists, full valuation denominator and free frequencies. |
| [Finding](#finding) | [v129 Valuation estimate](../../claims/Yin_C_G0917_v129.md#statement) | Uniform unnormalized bound (3) at the prescribed endpoint for the lists used in v130. |
| [Finding](#finding) | [v129 Phase expansion](../../claims/Yin_C_G0917_v129.md#phases) | Step, lifts, discarded parts, quadratic coefficient and uniform error in (4)–(6). |
| [Finding](#finding) | [v129 Shifted pairs](../../claims/Yin_C_G0917_v129.md#rectangle) | Extraction, fixed margin, nonprime starts, scaling and both bounds in (8). |
| [Finding](#finding) | [v129 Quadratic separation](../../claims/Yin_C_G0917_v129.md#separation) | Exact exponential polynomial, intersection count, differences and exponent gap in (9). |
| [Finding](#finding) | [v129 Cancellation](../../claims/Yin_C_G0917_v129.md#cancellation) | Near pairs, quadratic mean including all twists and positive power saving in (10). |
| [Finding](#finding) | [v129 Full rectangle](../../claims/Yin_C_G0917_v129.md#inversion) | All four terms of (11), single measure, extension to unused rows, exponential series and the contradiction in (12). |
| [Finding](#finding) | [v129 Uniformity](../../claims/Yin_C_G0917_v129.md#scope) | Sequence-dependent fixed choices and uniform existence conclusion. |
| [Finding](#finding) | [v128 Phase data](../../claims/Yin_C_G0917_v128.md#data) | Step hypotheses, two scales, amplitudes, endpoint bounds and interval. |
| [Finding](#finding) | [v128 Good pairs](../../claims/Yin_C_G0917_v128.md#statement) | Subsequence, admissible valuation, common rectangle, margin, exclusions and count in (2). |
| [Finding](#finding) | [v128 Prime averages](../../claims/Yin_C_G0917_v128.md#prime-averages) | Fixed class counts, moving prime exclusion and continuous weights. |
| [Finding](#finding) | [v128 Large denominators](../../claims/Yin_C_G0917_v128.md#minor) | Approximation, bilinear sum and normalized errors in (5). |
| [Finding](#finding) | [v128 Small denominators](../../claims/Yin_C_G0917_v128.md#major) | Uniform prime replacement, character sums, fibers and oscillatory integral. |
| [Finding](#finding) | [v128 Amplitudes](../../claims/Yin_C_G0917_v128.md#plateaux) | Uniform affine limits after shrinking the interval, including ties. |
| [Finding](#finding) | [v128 Rational differences](../../claims/Yin_C_G0917_v128.md#groups) | Equivalence, lift, relative phase and uniform group expansion. |
| [Finding](#finding) | [v128 Valuation selection](../../claims/Yin_C_G0917_v128.md#valuation) | Both prime regimes, multiplicities, simultaneous phases, nonzero limiting sum and mean square. |
| [Finding](#finding) | [v118 Rational input](../../claims/Yin_C_G0917_v118.md#statement) | Construction in (2)–(3), simultaneous strict inequalities and order of choices only. |
| [Finding](#finding) | [v118 Initial polynomial](../../claims/Yin_C_G0917_v118.md#seed) | Freedom of the multiple, analytic jet, circle phase and degree choice. |
| [Finding](#finding) | [v118 Prime rounding](../../claims/Yin_C_G0917_v118.md#perturbation) | Both roundings, exact denominator, translated monic criterion, signature and every power fiber. |
| [Finding](#finding) | [v118 Two polygons](../../claims/Yin_C_G0917_v118.md#amplification) | Frequency signs, variance, coprime sizes, power-of-two degree, cross losses and strict margins. |
| [Finding](#finding) | [v118 Final rounding](../../claims/Yin_C_G0917_v118.md#final-prefix) | Persistence of the zero entries and open interval, arbitrary sufficiently large final prime and trace calculation. |
| [Finding](#finding) | [v22 Euler recursion](../../claims/Yin_C_G0917_v22.md#euler) | Integral exponents and finite divisor identification for an integral constant-one product. |
| [Finding](#finding) | [v26 Modulation](../../claims/Yin_C_G0917_v26.md#test) | Individual modulation in (8) with its phase and cost, applied to one-sided complex data. |
| [Finding](#finding) | [v26 Reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Individual factor and radial identities (2)–(4) verified for complex entries. |
| [Finding](#finding) | [v113 Kernel](../../claims/Yin_C_G0917_v113.md#weights) | Second differences and uniform integral bound at a single scale. |
| [Finding](#finding) | [v122 Divisor products](../../claims/Yin_C_G0917_v122.md#products) | Prime-power specialization of the coefficient calculation in (7) only. |
| [Finding](#finding) | [v27 Radial upper bound](../../claims/Yin_C_G0917_v27.md#statement) | Complex constant-one pair, (1)–(2) with one interval, the initial coefficient and the logarithmic cost. |
| [Finding](#finding) | [v27 Area](../../claims/Yin_C_G0917_v27.md#area) | Normalization, substitution, overlap, three values and derivative control underlying (2). |
| [Finding](#finding) | [v27 Radial derivative](../../claims/Yin_C_G0917_v27.md#logarithm) | Pole removal and positive logarithmic mean at intermediate depth. |
| [Finding](#finding) | [v27 Model comparison](../../claims/Yin_C_G0917_v27.md#normalized) | Order of agreement, relative error and exceptional rectangle costs. |
| [Finding](#finding) | [v27 Direction field](../../claims/Yin_C_G0917_v27.md#direction) | Half-moment, integrable variation, zero model and shared boundaries. |
| [Finding](#finding) | [v27 Interval costs](../../claims/Yin_C_G0917_v27.md#sum) | Dyadic bound (15), logarithmic length and absorption for (2) only. |
| [Finding](#finding) | [v24 Jensen area](../../claims/Yin_C_G0917_v24.md#area) | Weighted counts, common zeros and substitution in v27. |
| [Finding](#finding) | [v20 Three values](../../claims/Yin_C_G0917_v20.md#ahlfors) | Spherical metric, finite disk hypotheses and integrated inequality. |
| [Finding](#finding) | [v20 Harmonic normalization](../../claims/Yin_C_G0917_v20.md#local) | Green potential for the zero-free pair in v27. |
| [Finding](#finding) | [v20 Center](../../claims/Yin_C_G0917_v20.md#center) | Logarithmic cylinder and weighted area in (13). |
| [Finding](#finding) | [C147 v130 Binomial coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Finite signed integer expansion, order-one sign, common factors and positive frequencies. |
| [Finding](#finding) | [C147 v73 Partial fractions](../../claims/Yin_C_G0147_v73.md#rate) | Complex kernel bound at exponent one half including circle poles. |
| [Finding](#finding) | [C147 v210 Scaled factors](../../claims/Yin_C_G0147_v210.md#analytic) | Reflection and Poisson extension after normalizing the inner factors. |
| [Finding](#finding) | [C147 v201 Cauchy kernels](../../claims/Yin_C_G0147_v201.md#transform) | Positive-real-part square-root estimate used in v27. |
| [Finding](#finding) | [C916 v5 Prescribed coefficients](../../claims/Yin_C_G0916_v5.md#realization) | Reciprocal approximation and persistence of simple circle roots. |
| [Finding](#finding) | [C921 v1 Circle realization](../../claims/Yin_C_G0921_v1.md#realization) | Blaschke phase and count of simple circle roots. |
| [Finding](#finding) | [C910 v6 Frequency signs](../../claims/Yin_C_G0910_v6.md#frequency) | Mixed Fourier interaction for every distinct pair through the fixed bound. |
| [Finding](#finding) | [C910 v6 Finite comparisons](../../claims/Yin_C_G0910_v6.md#amplification) | Simultaneous sampling and comparison before the different degree and denominator choices in v118. |
| [Finding](#finding) | [C910 v5 Logarithmic energy](../../claims/Yin_C_G0910_v5.md#energy) | Second moments, overlapping indices and same-index terms. |
| [Finding](#finding) | [C910 v5 Polygon identities](../../claims/Yin_C_G0910_v5.md#blocks) | Equal and unequal sizes, discriminant factors and expected cross losses. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, multiplicities and total logarithmic mean. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered (1.2) with boundary roots and initial monomial removed. |
| [Finding](#finding) | [Poisson kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk specialization of (1.15)–(1.16) and normalization. |
| [Finding](#finding) | [Prime counts](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at the fixed classes and polylogarithmic moduli in v128. |
| [Finding](#finding) | [Eisenstein criterion](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 on the translated monic integer polynomial at two. |
| [Finding](#finding) | [Boundary derivative](../literature/GMR18/Yin_U001.md#gmr18-u001) | Formula (7.3) for the finite product in the seed. |
| [Finding](#finding) | [Cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | Factorization over the divisors at positive integer indices. |
| [Finding](#finding) | [Root persistence](../literature/Sha23/Yin_U001.md#rouche-disk) | Simple roots on disjoint disks under fixed-degree coefficient perturbations. |
