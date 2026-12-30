---
author: Yin
---

# Independent review of the two reciprocal remainders in C1001 v12

## Finding

At 2026-12-30T19:34 UTC I found no mathematical gap in the [statement](../../claims/Yin_C_G1001_v12.md#statement), the proof of (1)–(19), the examples or the stated limits of C1001 v12.
I reviewed the entire working file `mathematics/claims/Yin_C_G1001_v12.md` with SHA-256 `981135D537A2E70A38A66300ABADF6D31DFFAE912AD69D72A2D73E3263411D68`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
The assignment supplied the fixed candidate, questions, Task context and adoption information for earlier inputs.
I received no prior verdict on v12, development dialogue or author defense.
I formed my initial findings from the candidate and the relevant mathematical arguments with assessment histories withheld, then checked the selected decisions, prior findings and local source evidence at their actual uses.
This finding covers the intermediate Claim alone.

### Records and conjugate values

The ceiling supplied by the constant two bounds the absolute coefficient of index \(j\) in degree \(h\) by \(2\binom hj\), giving attainment and a positive minimum at every bounded degree.
Hence \(d\to\infty\), and monotonicity together with arbitrarily small attained minima gives \(\mu_-\to0\) even along a subsequence of drops.
The least degree attaining \(\mu_-\) gives another strict drop.
At either drop below \(\log 2\) a nonunit leading coefficient costs too much, a zero root is removable and a proper factorization would give a lower-degree positive competitor.
Positive measure and irreducibility exclude torsion.
The strict Smy71 threshold applies eventually, giving reciprocity, constant one and even degree by pairing inverse roots without fixed points.
Changing the variable sign of the preceding minimizer preserves all these properties.

For \(K=\mathbb Q(\alpha)\) and \(E=\mathbb Q(\alpha^a)\) with any positive integer \(a\), the extensions of each embedding of \(E\) agree on the modulus of \(\alpha\).
Thus the unit \(y=N_{K/E}\alpha\) satisfies \(\mu=[E:\mathbb Q(y)]m(y)\), counting the extensions over each embedding of \(\mathbb Q(y)\).
If \(E\) were proper this would contradict the preceding minimum even at \(m(y)=\mu\).
This verifies degree preservation for moving exponents as well.

The integral series at zero gives \(\deg B<d\), and multiplication by the unit \(X^{-L}\) sends the primitive vector of \(P_-\) to that of \(B\) unimodularly.
At any root \(\alpha\) of \(P\), inversion gives \(B^\#(\alpha)=\alpha^{d-1+L-d_-}P_-(\alpha)\) with \(d-1+2L-d_-=n\).
The numerator of \(Q_\epsilon\) vanishes at \(-\epsilon\) and its reversal at degree \(d-1\) has the same sign \(\epsilon\) as reversal of the divisor at degree one.
This proves the padded symmetry and (10), whose right side is nonzero by nontorsion and \(d_-<d\).
The two endpoint coefficients of \(B\) in the padded vector are \(a_L,-a_{L-1}\), giving \(\epsilon a_L-a_{L-1}\) after division.
If \(j=\operatorname{ord}_0 F_\epsilon\), the true degree is \(d-2-j\).

For (11) the confluent determinant of C345 v73 has modulus \(\sqrt{|\operatorname{disc}P_-|}\,|P_-(z)|^k\) at a circle maximum, since the limiting row of order \(j\) evaluates the \(j\)-th derivative divided by \(j!\).
The nonzero integral discriminant costs nothing in the upper bound.
The log cost of the binomial factors is \(O(k^2\log(2d_-))\), so \(k=\lfloor\sqrt{d_-}\rfloor\) and \(\mu_-\le1\) give the asserted supremum estimate.
The coefficient integral and the \(n\) unit coefficients of \(H_\epsilon\) then bound the mean positive logarithm in (10), since \(\sum_i t_i=2\mu\) and \(\sum_i\log^+|\alpha_i|=\mu\).
Evaluation at the simple roots diagonalizes multiplication in the power basis, so the product of the values of \(F_\epsilon\) is a nonzero integer.
Its mean logarithm is nonnegative, giving both the content bound and the factor two in the absolute logarithm bound.

### From angular samples to the disk

For two exterior inputs the identity \(|w(x)-w(y)|=|x-y|/(|x||y|)\) reduces the comparison to the closed disk.
In the disk the difference \(|1-w(x)\overline{w(y)}|^2-|w(x)-w(y)|^2\) equals \((1-|w(x)|^2)(1-|w(y)|^2)\).
Across the circle substitution gives equality.
The radial comparison therefore bounds each ordered off-diagonal logarithm with a cost \(-\tfrac12\log\rho\) in addition to the normalized distance term.
Summing gives \(-\log|\operatorname{disc}|+2(h-1)m_0-\binom h2\log\rho\), and the diagonal adds at most \(h\log d\).
This proves (12) for both polynomials without the lag hypothesis of v11.
In (13) the angular replacement costs at most \(2k\mu\) per frequency and hence \(O(\mu/\delta)\) in the weighted sum.
Cauchy–Schwarz costs a second squared factor at most \(-\log(1-e^{-\delta/2})\), proving (13) uniformly even at repeated angles.

Every occurrence of a root \(\lambda_j\) contributes its own logarithm, with zero contribution for \(\lambda_j=0\).
The empty sum also gives the correct formula for a constant.
Taking real parts yields the factor \(1/(2k)\) at each positive frequency, and \(q/d\le1\) gives (14).
For \(t_i\le\delta\) the radial comparison costs at most \(\delta/2\) per root in the logarithm.
For \(t_i>\delta\) the ratio is at most \((1-e^{-t_i})/(1-e^{-\delta})\le2t_i/\delta\).
Rearrangement bounds \(\max(0,-f(u_i))\) by \(M+|\log|F(\alpha_i)||+q\log^+|\alpha_i|+q\delta/2+2qt_i/\delta\).
The mean extra cost is at most \(q\mu/d+q\delta/2+4q\mu/(d\delta)=O(\sqrt d)\).
Including \(\log|a|\) in \(M\), (11) and the signed mean in (14) now give (15).

For \(4\delta\le s\le1\) the two Fourier series are absolutely summable.
The coefficient \(\widehat K(-j)=\zeta^j\) for \(j>0\) pairs with \(r_0^j\bar v_l^j\) to give \((z\bar v_l)^j\), so the constant term is exactly (16).
For \(k\ne0\), after removing \(\delta|k|/2\) from the exponent of decay, the triangle inequality leaves at least \(\delta|j|/2+(s-3\delta/2)|k-j|\).
Here \(s-3\delta/2\ge s/2\).
For \(|j|\ge|k|/2\) the geometric sum costs \(O(1/(s|k|))\) including the denominator.
The complementary sum costs \(O(e^{-s|k|/4}\log(2d))\), with an empty range for \(|k|\le2\).
Since \(U_0=d\), only nonzero frequencies contribute to the difference in (17), and (13) gives the claimed error for both signs of frequency.
The bound \(\|K\|_\infty\ll1/s\) transfers (15) to the weighted samples.
Reflection at \(z\) gives \(\log|F(z)|\le M+\widehat{Kf}(0)\), also with value \(-\infty\) at a zero, proving (18).

### Depth, decrement and orientation

At a specified interior root \(\beta\) with \(4\delta\le\ell\le\mu<1\), the value \(\log|P_-(\beta)|\) is the reflected sum plus \(\mu_-\) minus \(G_-(\beta)\).
The sign follows by restoring the interior distances, and the two polynomials have no common root.
The second squared factor for the reflected sum is bounded by \(-\log(1-e^{-\ell})=O(\log(2d))\) by \(e^{-2\ell}/\rho\le e^{-\ell}\).
The lower bound \((1-e^{-n\ell})/2\) for \(|H_\epsilon(\beta)|\) stays above \(1/4\) eventually.
Taking logarithms of moduli in (10) with \(\log|\beta|=-\ell\) places \(G_-\) on the upper side of (2) with coefficient one.

Condition (3) makes the error numerator \(\sqrt d\log^2(2d)\) negligible relative to \(d\ell^2\).
A sign with \(M_\epsilon=o(d\ell^2)\) therefore forces \(G_-\ge(1-o(1))L\ell\), even if the sign varies.
For \(t<\ell/2\) the ratio is largest at equal arguments and the integral of \(\coth x\) from \((\ell-t)/2\) to \((\ell+t)/2\) is \(O(t/\ell)\).
These terms total \(O(\mu_-/\ell)=o(d\ell)\).
The remaining at most \(2\mu_-/\ell\) roots contribute at least \(d\ell/2\), giving one term at least \(d\ell^2/(4\mu_-)\).
The numerator is at most two, proving (4) with \(c=1/4\) and no assertion of distinct matches.

With one preceding interior root, the radial difference is at least \(e^{-\mu_-}(\mu_- -\mu)\) for either orientation.
With (5) this gives \(G_-=O(\log(2d))\), which is \(o(d\ell)\) by (3).
Multiplying (2) by \(\ell\) yields the lower bound for each sign.
If the current record also has one interior root, then \(\ell=\mu\), and Vou96 gives \(\ell>2/\log^3(3d)\), sufficient for (3).
Without (5), one of the distances to \(\gamma,-\gamma\) is at least \(|\gamma|\).
That choice gives \(G_-\le\log 2+\mu_-\) and works for both signs at the specified \(\beta\) after recomputing the remainders.
The choice may depend on \(\beta\).

### The simultaneous prime bound

Monic division promotes (10) to an integral congruence, and nonsingularity of \(T_{P_-}\) makes every Smith invariant positive.
Right multiplication by \(V^{-1}\) leaves the \(j\)-th column of \(T_{H_\epsilon}U\) multiplied by \(s_j\) on the left of the matrix identity.
The right side is entrywise divisible by \(D_\epsilon\).
Factoring the forced powers of \(p\) from the columns and using \(|\det U|=1\) gives \(v_p(\det T_{H_\epsilon})\ge\sum_j(v_p(D_\epsilon)-v_p(s_j))^+\) at every prime.
Both determinants are nonzero, so their valuations add even at primes dividing both contents, including \(p=2\).
The sign in \(H_+H_-=-(X^{2n}-1)/(X^2-1)\) disappears in absolute value.

The removed resultant with \(X^2-1\) is a nonzero integer, so the remaining logarithm lies between zero and \(\log|P_{2n}(1)|\).
Degree preservation at \(2n\) gives exactly \(d\) distinct conjugates of the powered algebraic integer.
Its monic minimal polynomial has total measure \(2n\mu=o(d)\), sufficient for the limiting estimate of C345 v73.
Indeed with \(k=\lfloor\tau d\rfloor\) the normalized upper limit for the log supremum is at most \(\tau\log(2e/\tau)\) for each fixed \(0<\tau<1\), which tends to zero with \(\tau\).

Over \(\mathbb F_p\) cancellation of \(E\) in \(EJ\mid EKY\) gives \(J\mid Y\) because \(J,K\) are coprime.
The multiples of \(J\) below degree \(d\) have dimension \(\deg E\), even with repeated factors.
The other \(d-\deg E\) Smith entries are units at \(p\), contributing \((d-\deg E)v_p(D_+D_-)\log p\).
Summation and \(\deg E\le d_-\) give the lower bound in (6).
A proportional degree jump forces the positive integer \(D_+D_-\) eventually to equal one.
For any prime dividing the product, division of the same upper bound by \(\log 2\) bounds \(d-\deg E\) uniformly as required in (7).

### Primitive division and the pencil

The disjoint zero sets of \(H_+\) and \(H_-\) force \(H_+\mid F_+\) in case of proportionality, contradicting \(q_+<n-1\).
Expansion gives \(2(B^\#-X^nB)/(X^2-1)\) with precisely the sign in (19).
The disjoint coefficient ranges and primitivity of \(B\) give a primitive numerator before the factor two, of degree \(n+b\) and order \(d-1-b\) at zero.
It vanishes at both endpoints \(1,-1\) and on the simple roots of \(P\).
The monic divisor \((X^2-1)P\) has nonzero constant term, giving the degree and order of \(W\) and preserving primitivity.

Neither \(A_\epsilon\) vanishes at any root of \(P\), so \(R\) is coprime to \(P\) and divides \(W\) over \(\mathbb Q\).
The content formula over \(\mathbb Z\) forces the scalar of a primitive quotient to be a unit here and for \(A_\epsilon/R\).
The product \(PW\) is primitive, so the difference in (19) has content exactly two and all three quotients in (8) are primitive.
Their degrees are \(n-1+q_\epsilon-r\) and \(n+b-2-r\), and common division subtracts \(\operatorname{ord}_0R\) from each order.
A separate removal of a monomial could change the relation, so (8) uses the actual quotients.

The first two representatives are independent and coprime, and all three coefficients in (8) are nonzero.
The retained factor \(P\) makes the third measure positive.
Thus the positive branch of C345 v1036 (1) applies even if the first two measures vanish or the relation coefficients have common content.
Both \(H_\epsilon\) have measure zero, and common division subtracts \(3m(R)\) in total.
Rearrangement gives \(m(W/R)\ge\epsilon_0-M_+-M_- -\mu+2m(R)\), proving the consequence of (9).

### The finite examples

I recomputed the two series quotients by successively cancelling coefficients of \(f_i-PC_i\) from degree zero through thirteen with exact integers.
The residual coefficients in degrees fourteen through twenty-three agree with both displayed \(B_i\).
Division of the four signed sums by \(X+\epsilon\) and multiplication back gave the following coefficients in degrees zero through four, with the other four determined by symmetry.
\[
\begin{array}{c|rrrrr}
(+,0)&-3&1&-1&2&0\\
(-,0)&1&3&5&6&6\\
(+,1)&-1&1&5&0&8\\
(-,1)&-5&-17&-29&-36&-38
\end{array}
\]
Every row has gcd one.
The first and last give the stated lower bounds from their leading coefficients.
Expanding \((X+1)^2(X^2+X+1)^2(X^2-X+1)\) gives the second row, with all roots on the circle.
Expanding \(-X^4h(X+X^{-1})\) gives the third row, and I get \(h(3)=-14,\ h(4)=64\).
The larger solution of \(X+X^{-1}=T\) for the resulting zero \(3<T<4\) is strictly greater than \((3+\sqrt5)/2\).
Thus the two surviving endpoint tests have different measure outcomes.

For record identification I used the reported exhaustion below multiplicative measure \(1.3\) only through degree ten.
I reflected the coefficient halves on line 152 and lines 154–160 of the cited Mos26 table and independently checked the cutoff \(6/5\) by integer root squaring.
After eight steps the measure of the transformed polynomial is the original multiplicative measure raised to \(256\).
For line 154 the sum of the absolute values of the transformed coefficients is below \((6/5)^{256}\), giving the upper bound by the circle integral.
For the seven other rows in source order the absolute coefficients at indices \(1,1,1,1,2,2,1\), divided by their respective binomial coefficients, exceed that cutoff.
Each such ratio bounds the transformed multiplicative measure from below by the elementary symmetric coefficient formula.
The degree-eight row represents \(f_1\) and line 154 represents \(P\).
Variable sign and power substitutions preserve measure, and a reducible positive competitor contains a positive irreducible factor of no larger measure or degree.
This verifies the use of the catalogue at the scope of C901 v377 and R562 v1494.
The polynomial identities hold independently of catalogue completeness.

### Source evidence and limits

I found the local source evidence sufficient for the uses above.
I accept Den09, arXiv v1, §1, pages 1–2, for total logarithmic measure with probability arclength, the leading coefficient and multiplicities including circle zeros.
Its questioned height wording is unused.
JT26, arXiv v1, §2, supplies the resultant convention for monic first input.
I used the published Smy71 threshold on page 169 at the recorded inspection of pages 169–175 and Vou96, arXiv v1, Corollary 2 on page 4, at statement scope for \(d\,h(\alpha)=\mu\) with \(d\ge2\) and \(\alpha\) nonzero and nontorsion.
The latter inspection excludes the determinant proof and numerical verification.
Sta16b, arXiv v2, Theorem 2.1 (4) on page 2 supplies attribution for the square integer reduction proved locally.
Hun74, Lemma III.6.11 on pages 162–163 supplies the content formula at the recorded proof scope.

I checked the applicable fixed decisions and findings after the mathematical inspection.
The mathematical texts of C1001 v11 and C345 v1036 before assessment history, normalized to LF with one final newline, match the digests in R2947 and R2619.
I used R2619 for the underlying three-line theorem and R562 v1494 for the earlier finite record check at their stated scopes.
I did not repeat the transitive proofs behind the three-line theorem, re-audit the original publications or rerun the exhaustive catalogue search.
The results leave distinct proximity matches and a proportional degree jump unproved, and they supply no upper bound forcing \(0<M_\epsilon<\mu_-\).
The existence of the two lifts and the unrestricted gap remain outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1001_v12.md#origin) | I checked how the two signs enter the comparison with the preceding minimum. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1001_v12.md#statement) | I checked (1)–(9), the order of choices, true degrees, normalizations and uniform and conditional conclusions. |
| [Finding](#finding) | [Values and norms](../../claims/Yin_C_G1001_v12.md#values) | I checked the reversal exponent, nonvanishing, all conjugates, integrality and both estimates in (10)–(11). |
| [Finding](#finding) | [Angular sums](../../claims/Yin_C_G1001_v12.md#angles) | I checked reflected distances, the ordered discriminant sum, radial error and both signs of frequency in (12)–(13). |
| [Finding](#finding) | [Samples](../../claims/Yin_C_G1001_v12.md#samples) | I checked multiplicities, zero roots, the constant case, both radial ranges and the passage to the absolute mean in (14)–(15). |
| [Finding](#finding) | [Poisson comparison](../../claims/Yin_C_G1001_v12.md#kernel) | I checked absolute convergence, the constant coefficient, both convolution ranges and the uniform estimates in (16)–(18). |
| [Finding](#finding) | [Interior roots](../../claims/Yin_C_G1001_v12.md#depth) | I checked the sign of the interior term, the depth split, the conditional decrement, the Salem case and the common orientation for both signs. |
| [Finding](#finding) | [Smith invariants](../../claims/Yin_C_G1001_v12.md#smith) | I checked column divisibilities at all primes, the powered resultant, modular nullities with multiplicity and uniformity in (6)–(7). |
| [Finding](#finding) | [Pencil](../../claims/Yin_C_G1001_v12.md#pencil) | I checked (19), primitivity, exact division, orders, degrees, independence and the positive alternative in (8)–(9). |
| [Finding](#finding) | [Finite tests](../../claims/Yin_C_G1001_v12.md#examples) | I independently checked both truncations, four signed divisions, contents, factorizations and real root bounds. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1001_v12.md#limits) | I checked which hypotheses remain conditional and what would be required for strict improvement. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the selected contract reference as context for the assignment. |
| [Finding](#finding) | [Individual objective](../../tasks/Yin_T_G0001_v1.md#contract) | I compared the positive logarithmic infimum and the unrestricted degree and coefficient ranges. |
| [Finding](#finding) | [Common objective](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the full domain and normalization only to delimit this intermediate result. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minima over all integer competitors, reciprocity and the degree of every positive power. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I verified the relative norm and the embedding multiplicity in (17)–(18) used by C933 v35. |
| [Finding](#finding) | [C1001 v9](../../claims/Yin_C_G1001_v9.md#records) | I checked the first degree attaining the preceding minimum and its strict decrease to a value tending to zero. |
| [Finding](#finding) | [C1001 v11 definitions](../../claims/Yin_C_G1001_v11.md#statement) | I checked the series truncation, padded reversal, endpoint coefficients and the two signs in (9)–(10). |
| [Finding](#finding) | [C1001 v11 remainder](../../claims/Yin_C_G1001_v11.md#lags) | I checked integral division, the degree bound and the unimodular map giving primitivity. |
| [Finding](#finding) | [C1001 v11 reversal](../../claims/Yin_C_G1001_v11.md#reversal) | I checked both inverse evaluations, signed division, nonvanishing and zero endpoints. |
| [Finding](#finding) | [C1001 v11 discriminant](../../claims/Yin_C_G1001_v11.md#potential) | I checked the proof of (15) independently of the size of the lag vector. |
| [Finding](#finding) | [C1001 v11 comparison](../../claims/Yin_C_G1001_v11.md#limits) | I checked the outermost coefficient test and the strict positive target below the preceding minimum. |
| [Finding](#finding) | [C345 v73 circle estimate](../../claims/Yin_C_G0345_v73.md#statement) | I checked separability, monicity and the sublinear total measure condition for the powered polynomial. |
| [Finding](#finding) | [C345 v73 determinant](../../claims/Yin_C_G0345_v73.md#determinant) | I checked the normalized row bounds at the preceding degree and the limiting choice of multiplicity at the current degree. |
| [Finding](#finding) | [C933 v190](../../claims/Yin_C_G0933_v190.md#blocks) | I checked the integer Smith reduction and its behavior on reduction modulo a prime. |
| [Finding](#finding) | [C345 v1036](../../claims/Yin_C_G0345_v1036.md#statement) | I checked the unit common gcd, full support over the rationals, unscaled measures and positive sum in (1). |
| [Finding](#finding) | [C901 v377 polynomials](../../claims/Yin_C_G0901_v377.md#statement) | I matched both finite coefficient vectors and the change of variable sign. |
| [Finding](#finding) | [C901 v377 records](../../claims/Yin_C_G0901_v377.md#records) | I checked the adjacent degree comparison at the reported catalogue scope. |
| [Finding](#finding) | [J194 record inputs](../../computations/programs/Yin_J_G0194/readme.md#records) | I checked the coefficient and cutoff interface by a separate calculation on the cited rows. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the integral and root formula with natural logarithms, probability measure and multiplicities. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the absolute resultant product with monic first input. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 at statement scope with total measure equal to degree times height. |
| [Finding](#finding) | [Sta16b](../literature/Sta16b/readme.md#smith) | I checked attribution for Smith form over the integers in the square case. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the content formula over the integers for products and primitive quotients. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold used for reciprocity of both minimizers. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded proof scope and the harmless endpoint qualification for the strict theorem. |
| [Finding](#finding) | [Mos26](../literature/Mos26/readme.md#complete-small-cores) | I checked the coefficient convention and the reported completeness range for the eight selected rows. |
| [Finding](#finding) | [MRW08](../literature/MRW08/Yin_U001.md#mrw08-u001) | I checked the published classification range and the exclusion of power substitutions in its primitivity convention. |
| [Finding](#finding) | [R2947](Yin_R_G2947_v1.md#finding) | I matched the reviewed v11 text and checked coverage of the remainder, angular estimate, reversal and comparison. |
| [Finding](#finding) | [R2619](Yin_R_G2619_v1.md#finding) | I matched the reviewed v1036 text and checked coverage of the full rational relation with unrestricted coefficients. |
| [Finding](#finding) | [R562 v1494](Yin_R_G0562_v1494.md#finding) | I checked the catalogue assumptions, exact comparisons and identification of the adjacent finite records. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the strict record and norm descent coverage for C933 v35. |
| [Finding](#finding) | [R2932](Yin_R_G2932_v1.md#finding) | I checked the preceding minimizer coverage for C1001 v9. |
| [Finding](#finding) | [R562 v73](Yin_R_G0562_v73.md#endpoint-height-review) | I checked the finite and limiting determinant estimates covered for C345 v73. |
| [Finding](#finding) | [R2319](Yin_R_G2319_v1.md#finding) | I checked the square integer reduction covered for C933 v190. |
