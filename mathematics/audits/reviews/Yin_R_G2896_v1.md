---
author: Yin
---

# Independent review of ordered sums on two lengths of resampled blocks

## Finding

At 2026-12-30T14:05 UTC I found no mathematical gap in (1)–(8) of [C1001 v5](../../claims/Yin_C_G1001_v5.md#statement), their supporting estimates (9)–(20) or the conditional implication from (21).
I reviewed the entire working file at SHA-256 `11F26B8937C3C60AD34B2716A179344F425B980F725B7DCBDFEC009AB53B958A`.
Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I received the fixed input, questions and Task context without proposer dialogue, an author defense or a prior verdict on v5.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories withheld.
I then checked the applicable fixed decisions, earlier findings and source evidence at the interfaces below.
This finding concerns the intermediate Claim alone.
The proposed upper bound (21) on strict records remains open.

### Return law, weights and lengths

The endpoint equality depends only on \(W\), whose unrestricted digits have law \(\nu=(1,2,1)/4\).
The sign variables \((x_j+y_j)/2\) remain independent fair signs on \(J\) given \(W\).
Monic division gives the integral quotient, and the lag expansion in v4 gives the reading with the single central coefficient.
In v2 the factor \(1/2\) in the expansion of \(Z_r\) and evenness of the first \(g-1\) sums place \(Z_r\) in \(\Lambda'\).
Thus the last index has period \(2m\), and averaging first over the signs gives \(\mathbb E_r\sum_{j\in J}\xi_j(w)^2=4\langle w,C_rw\rangle\).

The deficit in C933 v233 (1) is \(\log d-d^{-1}\log|\operatorname{disc}P|=\eta\).
Its hypotheses hold for the given units without a condition on power degrees.
Together with the integer discriminant this gives \(\eta\to\infty\), \(\mu^{-1}=O((\log d)^3)\) and \(d<H_0=O(d(\log d)^4)=o(N)\) eventually.
The eligible integers run from \(\lceil H/d\rceil\) through \(d-1\), so \(q_H=d-o(d)\).
Reciprocity gives exactly \(n_*/2\) interior representatives and \(\sum_i\ell_i=\mu\).
Counting \(H/N\) at all \(g\) representatives and truncating the remaining contribution gives (9), in particular \(\tau_d\le 1/(2d)+\mu\).
For \(H_0\) the bound tends to zero when \(n_*=o(d)\), and \(\tau_H\le1/2\) holds for every signature.

At zero tilt each Fourier factor for the endpoint constraint is a squared cosine in \([0,1]\).
Deleting two factors and forcing their digits to zero gives the joint probability lower bound \(1/4\).
The average of \(N-v\) over \(1\le v<N\) is \(N/2\), and its covariance with \(b^{2v}\) is nonnegative, giving \(S_N(b)\ge N\sum_{v=1}^{N-1}b^{2v}\) with both orientations counted.
For \(z=N\ell\) the right Riemann sum for \(2(1-x)e^{-2zx}\) falls short of its integral by at most \(2/N\).
At zero the integral equals one.
For positive \(z\) the comparison with \(1/(1+z)\) reduces to \(z-1+(1+z)e^{-2z}\ge0\), whose derivative is nonnegative by \(e^{2z}\ge1+2z\).
The relative error is at most \(2/N+2\mu=o(1)\), so the factor \(1/4\) permits the uniform constant \(1/5\) in (10).

### Resampling and the real projection

For each fixed \(k\), subtracting the two return equations at \(\beta_i\) and dividing by \(\beta_i^{kd+j}\) leaves the powers \(-j-p-1\) on the reversed preceding block and \(d+s-j\) on the suffix.
The shared prefix and the whole of \(I\) cancel.
Consequently replacing the negative term at an exceptional root gives the positive suffix term of (11) in every row.
On \(J_I\) this difference is also the difference of the two quotient readings.
At \(k=d-1\) the suffix is empty, so reciprocity makes the reversed block difference divisible by \(P\) and \(U_H(w)B=0\).
The probabilistic assertions (6) and (7) average over \(k\).

In the tilted product of v1, taking absolute values adds \(\sinh^2(tc_v/2)\) to the zero-tilt factor.
The quadratic coefficient on the resulting upper side is \(\sum_v c_v^2p_v/4\), and the coefficient on the original side is half the second moment with the return indicator.
Forcing \(W_v=0\) gives \(p(N)\ge p_v/2\), proving (12).
For a row of (11) the coefficients on one word occupy disjoint positions, with zeros beyond the available suffix.
Given the shared digits, the two full linear forms are independent copies, so their difference has second moment twice the conditional variance.
Averaging at fixed \(k\) restores the original return law for either word.
This proves (13) even with dependence between the free block and the suffix in each word.

A real trace gives a real line when the root is real and an imaginary line on the unit circle.
The fixed points \(1,-1\) are excluded by irreducibility.
Nonreal traces occur in conjugate pairs with conjugate interior representatives, contributing two real dimensions and equal weights.
An exceptional root is strictly interior.
The vectors of inverse powers for exceptional representatives have an invertible Vandermonde minor of size \(r_H\le g\le d\le H\).
Taking real and imaginary parts of each conjugate pair is an invertible change over \(\mathbb C\), and each real vector contributes once.
The same reasoning applies to the column vectors with the extra nonzero factor \(\beta_i^{-1}\).
This gives rank \(H-r_H\) for the projection independent of \(w\), including the identity when \(E_H\) is empty.
Summing the strict threshold gives \(r_H\le4H\mu\).
The rows of the omitted contributions lie in \(V_H\), so right projection gives (14).
In an eigenbasis of \(U_H^tU_H\) the projection weights lie in \([0,1]\) with sum \(H-r_H\), giving the tail bound including the \(H-d\) padded zeros.

For each real entry functional the squared norm after weighting is bounded by the squared ambient norm of the coefficient vector divided coordinatewise by the square roots of the weights.
This follows by real orthogonal projection and counts both members of each nonreal trace pair.
For \(H\ell_i\le1/4\) the largest product of lag and \(\ell_i\) is at most \(1/2\).
The \(dH\) entries cost at most \(5(2\cosh(1/2))^2(d/N)(H/N+H\ell_i)\) by (10), with coefficient below \(32\) and inactive truncation eventually.
For \(H\ell_i>1/4\) the positive exponents in each row of each matrix are distinct within that matrix and lie in \([1,N-1]\).
Counting the two lists separately costs at most \(8d/N\), covered by \(32(d/N)\min(1,H/N+H\ell_i)\).
This proves (15) also at the threshold and with arbitrary numbers of exceptional roots.

### One choice of characters

The v1 moment estimate gives \(\operatorname{tr}(K_r^{-1}C_r)\le g/4\) on the real space.
The weight comparison in v4 is uniform because changing one zero indicator changes the normalized lag sum by at most \(4/r\), and the exponential concentration survives conditioning of cost \(o(r)\).
Deleting \(N-r\) positions loses at most \(4(N-r)/N\) of the full deterministic weight.
Hence \(K_r\) and \(K_N\) agree up to a uniform relative \(o(1)\), which passes to their determinant scales.
Each positive term \(gQ_H/(32\tau_H)\) costs at most \(g\) in the trace relative to \(K_N\).
The normalized trace bound is \(1+1+5/4+2+o(1)=21/4+o(1)\), giving the bound on \((L_A/L_N)^2\).
Since \(A\ge K_N+4C_N\), inversion and the trace against \(C_N\ge0\) give the first inequality of (16) without a commutation hypothesis.
Concavity of \(x/(1+4x)\) at mean at most \(1/4\) gives \(g/8\).

The real Gram determinant gives \(\operatorname{vol}\Lambda=D^g\) using \(\prod_i|\delta_i|^2=|P(1)P(-1)|\) and \(|\operatorname{disc}P|=|P(1)P(-1)|\,|\operatorname{disc}S|^2\).
For the lattice \(MA^{-1/2}\Lambda\) the covolume is \((MD/L_A)^g\), the dual variable is \(A^{1/2}w/M\) and the shift \(A^{-1/2}Z_N\) gives phase \(2\pi\langle w,Z_N\rangle/M\).
In C345 v917 (3) the Gaussian parameter is \(\lambda^2\).
Absolute convergence and finite support justify averaging.
Pairing opposite primal vectors retains the whole centered sum times at least the translation factor, and Jensen's inequality with \(\pi\lambda^2=2\) gives \(e^{-g/4}\Theta\).
The endpoint squared norm in v4 makes every bias real and nonnegative.
Increasing \(\lambda\) by a factor \(\sqrt2\) bounds the sum of square roots of the weights by \(2^{g/2}\Theta\).
The two discarded fractions \(e^{-(\pi-\log2)g/2}\) and \(e^{-3g/4}\) are both \(o(e^{-g/4})\).
Each retained term is at most one, giving (17) with lower limit of the base at least \(7.9\sqrt{2/\pi}\,e^{-1/4}/\sqrt{21/4}>2.13\).

A repeated index at \(M\) would give a nonzero difference in \(M\Lambda^*\) with weighted norm at most \(2\lambda M\sqrt g\), contradicting separation since \(L_N/\Delta\to\infty\).
After zero is discarded, halving preserves \(w/m\) and the ellipsoid bound.
Separation at each step gives \(m\ge L_N/(\lambda\Delta)\to\infty\), so the process stops at an even modulus with an odd coordinate.
Scaling back recovers the original class also in the last coordinate of period \(2M\).
The lower bound survives the uniform weight comparison since \(\lambda<1\), and the strict margin \(15.8<16\) gives the upper bound throughout the interval.
Appending a sign acts by translation and a phase for each sign, so averaging contracts the endpoint norm.
The return probability comparison by matching tails gives \(\phi_{m,r}\ge2^{-h}e^{-3g/4}\ge e^{-g}\).
The \(4C_N\) term gives the mean bound at \(N\) and \(5\overline C\) makes the shorter average at most four fifths of the same threshold for \(r\mathbb E_r B_{m,r}\).
Grouping by the qualifying subset and stopping modulus loses at most \(2^h O(\log d)\).
Since \(2^{1+1/20}<2.08\), one group still has strictly more than \(2^g\) distinct new indices with at least \(1+h/5\ge g/100\) common lengths.
Both \(Q_H\) terms remain present for every member, giving \(32\lambda^2m^2\tau_H\) for each quadratic form and the constants \(64/\pi\) and \(128/\pi\) in (3).
The two experiments use separate conditional draws.

### Hankel matrices and collisions

Pairing the v2 dual coordinates with \(\delta b(t)\) recovers the top coefficient of \(fb\bmod S\), so reversal of the monomial list proves that they exhaust the dual.
The nonzero lift gives \(f(t)\ne0\).
The identity \(P'(\alpha)=\alpha^{g-1}\delta S'(t)\) and the opposite signs of \(\delta_i\) at inverse roots give the trace of \(\alpha^{j+p+g}f(t)/P'(\alpha)\) for \(u_{j+p+1}\).
Interpolation gives the coefficient of degree \(d-1\) modulo \(P\) for the trace pairing with denominator \(P'(\alpha)\).
Reversing the columns makes its matrix triangular with diagonal one.
Thus \(U_d\) has the Smith invariants of multiplication by \(f(t)\) on \(O\), since the extra unit \(\alpha^g\) acts unimodularly.
The relation \(\alpha^2=t\alpha-1\) and \(t\in O\) give \(O=\mathbb Z[t]+\alpha\mathbb Z[t]\), and the quadratic extension makes the sum direct.
In this basis the multiplication matrix has two identical diagonal blocks.
Interleaving their Smith diagonals preserves divisibility order and gives (4) with the absolute norm squared.

Reversal at the full prescribed length gives lag \(H+j-i\), starting the consecutive probes at \(H\) even if an end coefficient vanishes.
Both lengths have \(H-1\le d\eta/(4\mu)\) eventually.
The nonzero condition and the coefficient bound two give the v4 test at \(c=1/4\), and \(b^*(\alpha^{-1})=\alpha^{1-H}b(\alpha)\) gives (5) including zero.
For collisions at \(H=d\) the coefficient bound becomes four.
If the reversed difference \(G\) is nonzero, its degree is below \(d\), so divisibility of \(f(t)G(\alpha^{-1})\) in \(mO\) forces \(|N_{F/\mathbb Q}G(\alpha)|^{1/d}\ge L_N/(\lambda\Delta)\) by the weighted bound on the norm of \(f(t)\).
The translated coefficient columns in v4 (11) have norm at most \(4\sqrt d\) and length less than \(2d\).
The ratio of the resulting upper bound to this lower bound is \(O(e^{2\mu}d\sqrt\Delta/L_N)=O(e^{2\mu-\eta/2}\sqrt{\mu+1/d})=o(1)\).
This proves injectivity on the specified alphabet uniformly in admissible \(m,w\) without requiring an invertible determinant modulo \(m\).

### The comparison law and the common letters

The endpoint count in v1 follows by centering binary sums and using half-open real cells of width one and complex squares of side \(1/\sqrt2\).
A nonzero difference inside a cell at every archimedean place would have absolute norm below one.
The radius at \(\beta\) is at most \(N\max(1,|\beta|)^{N-1}/2\), giving at most \((4N)^d e^{(N-1)\mu}\) cells with complex places counted twice.
The affine change to signs preserves cardinality, so Cauchy–Schwarz gives \(\mathcal R\le d\log(4N)+(N-1)\mu=o(N)\).
The likelihood ratio on the return event is \(1/p(N)\), hence the chain rule gives \(\sum_l c_l=\mathcal R\).
For an event of actual and reference probabilities \(p_1,p_0\), grouping into the event and its complement and bounding the binary entropy by \(\log2\) gives (18), with absolute continuity handling reference mass zero.

Expanding the two adjacent blocks in reverse order given the earlier prefix and dropping the cost for \(X_k\) gives (19).
Since \(H\ge d\), the tuple \(k,X_{<k-1},X_k\) determines the shared data even for a cut inside an earlier block.
The conditional law of \(W'\) depends only on those shared data, so adjoining \(W'\) leaves the conditional distribution of \(X_{k-1}\) unchanged.
Keeping that enlarged tuple and replacing \(X_{k-1}\) by a product block therefore costs at most \(2\mathcal R/q_H=o(d)\) in relative entropy from the actual law to \(Q\).
Each \(c_l\) enters at most twice, and the original free suffix is absent from the tuple.
With those variables fixed, any two choices giving divisibility differ only in the first \(d\) reversed coefficients of \(B\).
Their difference is divisible by \(P\) and has degree below \(d\), hence is zero.
The maximum product atom is \(2^{-d}\), so (18) yields exactly (6).
By (5) the event of vanishing of all rows modulo \(m\) is the same divisibility event for every admissible lift.

For any \(a\) specified rows of \(J_I\), nonsingularity over \(\mathbb R\) gives \(a\) pivot columns of the first \(d\) columns of \(U_H\).
After the other digits are fixed, exact zeros in those rows determine at most one pivot tuple.
The reference probability is at most \(2^{-a}\).
Expanding the product of exponentials of the zero indicators therefore bounds the centered moment by \(\cosh(s/2)^{|J_I|}\le e^{s^2d/8}\) for \(s>0\).
Taking \(s=4\epsilon\) bounds the reference probability of more than \(|J_I|/2+\epsilon d\) exact zeros by \(e^{-2\epsilon^2d}\).
Equation (18) then bounds the actual probability by \((2\mathcal R/q_H+\log2)/(2\epsilon^2d)=o(1)\).
Dropping the prefix from the comparison for each \(X_k\) gives cost at most \(\mathcal R/q_H\) for the marginal with \(k\).
The upper and lower tails for independent fair bits then give \(|J_I|/d\to1/2\) in probability.
The number of nonzero integer readings is bounded by the squared norm, whose expectation is at most \(64/\pi\) by (3) and (9).
Applying Markov's inequality and subtracting the two kinds of integer readings gives (7) with arbitrarily small fixed losses.
The bounds are uniform over individual characters.
Simultaneous success on one draw for the whole family is outside (7).

### Counting inputs and the conditional test

At \(H=d\) the conditioning in (19) is exactly the shared information at fixed \(k\).
The pair of preceding blocks has the product of the same conditional law twice, hence twice its relative entropy against the two independent reference blocks.
Averaging and passing to the reversed difference gives (20), since convolution with the reflected digit law gives \((1,4,6,4,1)/16\).
For every fixed subfamily the same \(B\) occurs throughout its average.
The threshold in (8) is twice the upper bound on the mean from (3), so the intersection with actual support has probability at least \(1/2\).
By (18) its product mass is at least \(\exp(-8\mathcal R/q_d-2\log2)=e^{-o(d)}\).
For a fixed \(\epsilon>0\) the centered bounded variable \(h(\rho)+\log\rho(z)\) has log moment generating function \(O(s^2)\) near zero, so the mass of atoms larger than \(e^{-d(h(\rho)-\epsilon)}\) decays exponentially.
At least half the lower bound remains eventually, uniformly over the subfamilies.
Dividing by the maximum remaining atom and letting \(\epsilon\) decrease gives (8), since \(h(\rho)-\log4=\frac18\log((8/3)^3/16)>0\).
The length-\(d\) collision estimate applies separately to every member on this same set.

For the comparison with the unrestricted contract, at multiplicative measure at most two the degree-\(j\) coefficient bounds \(2\binom ji\) give attainment at every bounded degree.
Failure of the gap forces infinitely many strict drops to zero.
Below \(\log2\) the extreme coefficients have modulus one after excluding a removable zero root, and additivity excludes a proper factorization by a smaller-degree positive competitor.
After sign normalization the minimizer is monic and irreducible.
I accept Smy71 at the published threshold on page 169 since its root is an algebraic integer other than zero or one and \(e^\mu<\theta_0\) eventually, where \(\theta_0>1\) solves \(x^3-x-1=0\).
This gives exact reciprocity and the absence of fixed points of inversion gives even degree.
For \(L=\mathbb Q(\alpha^n)\) the extensions of an embedding of \(L\) have equal modulus on \(\alpha\), giving \(\mu=[L:\mathbb Q(\gamma)]m(\gamma)\) for \(\gamma=N_{F/L}\alpha\).
A proper subfield would give a lower-degree positive competitor even at equality.
Thus the squared conjugates remain distinct with total measure \(2\mu\) and a better competitor of the same degree.
At the common modulus, (8) contradicts (21) on any proposed subsequence by taking any \(2^g\) selected lifts.
No step supplies (21) from minimality.
The nonzero residues in (7) can approach zero modulo one, and the squared distance sum of v4 is bounded by the ordinary squared norm in (3).

### Earlier evidence and source scope

I checked the selected decisions and matched the pre-assessment bodies with LF and one final newline to the review digests for C1001 v1–v4, C933 v233 and v35, C345 v917 and C987 v3.
For v4 the applicable digest is the one in the R2887 addendum.
For C917 v146, omitting the three later lines on Cauchy inversion in memory reproduces the R1744 digest and leaves the trace section unchanged.
The Hankel calculation above uses the single order directly.
I used C933 v233 (1) at the independently reviewed scope of R2817 without recursively auditing its proof.

I found the recorded source evidence adequate for these uses.
Den09, arXiv v1, §1, pages 1–2, gives the total natural logarithm with multiplicities and leading coefficient, including circle roots.
The questioned height normalization is unused.
The Gaussian identity has a local proof by periodization and the scalar transform, with attribution to Tao09, §3, Exercises 41 and 54 in R1583.
The deficit input uses the monic resultant convention recorded for JT26 and the prime estimate of Ked07 at modulus one, where exponent two gives an error \(o(y/\log y)\) at both endpoints of \((y,2y]\).
The constant-function qualification in the retained Smy71 inspection leaves the strict threshold applicable.
I used the retained source evidence at these passages without a fresh review of the external originals or their proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope of v5](../../claims/Yin_C_G1001_v5.md#origin) | I checked the mathematical comparison with the earlier readings and the open tests. |
| [Finding](#finding) | [Two lengths](../../claims/Yin_C_G1001_v5.md#statement) | I checked the sequence, normalization, laws and quantifiers of (1)–(8). |
| [Finding](#finding) | [Lengths and weights](../../claims/Yin_C_G1001_v5.md#scales) | I checked the deficit, floors, eligible blocks, signatures and uniform constants in (9)–(10). |
| [Finding](#finding) | [Suffix substitution](../../claims/Yin_C_G1001_v5.md#suffix) | I checked the sign and range in (11), single deletion in (12) and conditional variance for each fixed block in (13). |
| [Finding](#finding) | [Real projection](../../claims/Yin_C_G1001_v5.md#projection) | I checked the two spans, all root types, rank, (14) and the tail with zero padding. |
| [Finding](#finding) | [Weighted trace](../../claims/Yin_C_G1001_v5.md#cost) | I checked the real functional norms, both sides of the exceptional threshold and the constant in (15). |
| [Finding](#finding) | [Gaussian mass](../../claims/Yin_C_G1001_v5.md#selection) | I checked both added quadratic forms, (16), the lattice scaling, both losses and the strict margin in (17). |
| [Finding](#finding) | [Common choice](../../claims/Yin_C_G1001_v5.md#descent) | I checked separation, parity, preservation under halving, grouping and the simultaneous bounds for both lengths. |
| [Finding](#finding) | [Integral matrices](../../claims/Yin_C_G1001_v5.md#integral) | I checked the trace and Smith forms, reversal, all admissible moduli and the larger alphabet needed for collisions. |
| [Finding](#finding) | [Adjacent blocks](../../claims/Yin_C_G1001_v5.md#entropy) | I checked (18)–(19), the variables kept under the comparison law, the unique possible block and (6). |
| [Finding](#finding) | [Common letters](../../claims/Yin_C_G1001_v5.md#letters) | I checked the pivot bound, both concentration arguments, nonzero integers and the uniformity in (7). |
| [Finding](#finding) | [Actual differences](../../claims/Yin_C_G1001_v5.md#inputs) | I checked (20), the common input average, product mass, entropy margin and distinct images in (8). |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G1001_v5.md#limits) | I checked the quantifiers in (21), its sufficiency and the remaining lack of a lower bound for small nonzero residues. |
| [Finding](#finding) | [C1001 v1 returns](../../claims/Yin_C_G1001_v1.md#statement) | I matched the word law, ordered sum and two-embedding weight convention. |
| [Finding](#finding) | [C1001 v1 endpoints](../../claims/Yin_C_G1001_v1.md#endpoints) | I checked the endpoint count in (1), the affine change of digits and monic division. |
| [Finding](#finding) | [C1001 v1 moments](../../claims/Yin_C_G1001_v1.md#moment) | I checked both deletion estimates, conditional signs and the ordered pairs in (11). |
| [Finding](#finding) | [C1001 v1 radii](../../claims/Yin_C_G1001_v1.md#radii) | I checked the lag sum and geometric mean giving (13) at the reference length. |
| [Finding](#finding) | [C1001 v2 coordinates](../../claims/Yin_C_G1001_v2.md#coordinates) | I checked the trace space, lattice basis, factor of two and exact character periods. |
| [Finding](#finding) | [C1001 v2 dual](../../claims/Yin_C_G1001_v2.md#discriminant) | I checked covolume, dual interpolation, discriminant products and weighted separation in (5)–(9). |
| [Finding](#finding) | [C1001 v2 localization](../../claims/Yin_C_G1001_v2.md#localization) | I checked (11) for the enlarged positive form, with the shifted sum, centered mass and tail. |
| [Finding](#finding) | [C1001 v3 powers](../../claims/Yin_C_G1001_v3.md#limits) | I checked the square comparison under preservation of power degrees. |
| [Finding](#finding) | [C1001 v3 prediction](../../claims/Yin_C_G1001_v3.md#test) | I distinguished the separate proposed estimate from the hypotheses of v5. |
| [Finding](#finding) | [C1001 v4 tests](../../claims/Yin_C_G1001_v4.md#statement) | I checked (2) at the stated coefficient bound and the resampling law of (4). |
| [Finding](#finding) | [C1001 v4 lags](../../claims/Yin_C_G1001_v4.md#lags) | I checked integrality, the quotient recurrence and the orientation of (5)–(6). |
| [Finding](#finding) | [C1001 v4 traces](../../claims/Yin_C_G1001_v4.md#trace) | I checked the exponent in (8), unimodularity and the order congruence in (9). |
| [Finding](#finding) | [C1001 v4 norms](../../claims/Yin_C_G1001_v4.md#norm) | I checked (10)–(13) for both lengths and the coefficient norm for differences of short inputs. |
| [Finding](#finding) | [C1001 v4 weights](../../claims/Yin_C_G1001_v4.md#weights) | I checked the decreasing sequences and the uniform comparison in (14). |
| [Finding](#finding) | [C1001 v4 contraction](../../claims/Yin_C_G1001_v4.md#tails) | I checked positivity, translation of the phase and the shorter-length loss in (15)–(16). |
| [Finding](#finding) | [C1001 v4 moments](../../claims/Yin_C_G1001_v4.md#choice) | I checked the factor four in (18) and the fraction of qualifying lengths. |
| [Finding](#finding) | [C1001 v4 grouping](../../claims/Yin_C_G1001_v4.md#descent) | I checked the recovery of the original index at each stop and the number of groups. |
| [Finding](#finding) | [C1001 v4 variance](../../claims/Yin_C_G1001_v4.md#variance) | I matched the shared digits and the squared distance sum to the long experiment. |
| [Finding](#finding) | [C1001 v4 lower bound](../../claims/Yin_C_G1001_v4.md#limits) | I checked the nonzero lift restriction and the scope of the open lower estimate. |
| [Finding](#finding) | [C933 v233 deficit](../../claims/Yin_C_G0933_v233.md#statement) | I used (1) for irreducible units with small positive total measure and translated the discriminant convention. |
| [Finding](#finding) | [C933 v35 minima](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, strict decreases in (9), reciprocity and the degree of every positive power. |
| [Finding](#finding) | [C345 v917 Gaussian sum](../../claims/Yin_C_G0345_v917.md#gaussian) | I checked the full real lattice, covolume, phase and parameter in (3). |
| [Finding](#finding) | [C917 v146 trace pairing](../../claims/Yin_C_G0917_v146.md#trace) | I checked the interpolation and multiplication argument used for comparison in a single order. |
| [Finding](#finding) | [C987 v3 conventions](../../claims/Yin_C_G0987_v3.md#statement) | I checked only the logarithm and finite entropy definitions. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted domain and total measure for the conditional implication from (21). |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I matched the root formula of arXiv v1, §1, pages 1–2, including the leading coefficient. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the retained scope on printed pages 169–175 and the constant-function qualification. |
| [Finding](#finding) | [Smy71 U001 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 for the monic irreducible minimizer. |
| [Finding](#finding) | [Smy71 U001 applicability](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the exclusions of zero roots and nonunit extreme coefficients. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I matched the monic evaluation convention in arXiv v1, §2, for the deficit input. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked the spring 2007 Theorem 4 on page 3 at modulus one at statement depth. |
| [Finding](#finding) | [Tao09 Gaussian attribution](../literature/Tao09/readme.md#singular-convolution-model-attribution-20261010) | I checked the recorded attribution to §3, Exercise 41 for the scalar transform. |
| [Finding](#finding) | [R2876](Yin_R_G2876_v1.md#finding) | I compared the evidence for the v1 support count, deletions and ordered moments. |
| [Finding](#finding) | [R2877](Yin_R_G2877_v1.md#finding) | I compared the v2 real metric, dual, separation and Gaussian normalization. |
| [Finding](#finding) | [R2882](Yin_R_G2882_v1.md#finding) | I checked the earlier coverage of the v3 square comparison and conditional prediction test. |
| [Finding](#finding) | [R2887](Yin_R_G2887_v1.md#finding) | I compared the v4 divisibility, length selection and resampling interfaces. |
| [Finding](#finding) | [R2887 addendum](Yin_R_G2887_v1.md#addendum-on-the-lift-condition) | I checked the revised digest and the distinction between the zero index and an admissible nonzero lift. |
| [Finding](#finding) | [R2817](Yin_R_G2817_v1.md#finding) | I checked the reviewed scope of the absolute constants in C933 v233 (1) for arbitrary power degrees. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked coverage of the record reduction and norm argument in C933 v35. |
| [Finding](#finding) | [R1583](Yin_R_G1583_v1.md#finding) | I checked the lattice identity and the retained Tao09 attribution to §3, Exercises 41 and 54. |
| [Finding](#finding) | [R1744](Yin_R_G1744_v1.md#finding) | I checked coverage of the unchanged C917 trace calculation and the reason for the digest difference. |
| [Finding](#finding) | [R2753](Yin_R_G2753_v1.md#finding) | I checked the identity of the C987 v3 statement used for notation. |
