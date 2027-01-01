---
author: Yin
---

# Independent review of simultaneous determinant heights and integral trace compressions

## Finding

At 2027-01-01T02:08 UTC I found no mathematical gap in the entire [C926 v60 candidate](../../claims/Yin_C_G0926_v60.md#statement), including (1) through (12), the sharpness assertions and the conditional arithmetic applications.
I verified the working file at SHA-256 `39310AA905384C176A771DC0446EB75FF5014A14D92DDE14E899367BE0FFBB02`.
Sheng Yin is the human record author.
I reviewed the fixed input in a fresh isolated agent context and took no part in developing the proof.
I received the assignment, the requested tests and the main agent's startup information.
I formed my first findings from the candidate and the cited mathematical sections with assessment histories withheld, before consulting any decisions, source inspections or earlier findings.
I then checked the relevant input selections, review coverage and source evidence.
This finding concerns the intermediate argument only and gives no Task verdict.

### One scaling and overlapping columns

The identity \(F_A(z)=z^d\chi_A(1/z)\) gives the asserted modulus even when \(A\) is singular.
For positive semidefinite \(R,S\), the determinant ratio for adding \(S\) to \(I+R\) is the determinant of \(I+S^{1/2}(I+R)^{-1}S^{1/2}\).
The added matrix lies between zero and \(S\), so iteration costs at most \(2\sum_j E(A_j)\) in \(\log\det L^2\).
Each positive part dominates its original difference from \(I\).
For any admissible \(L\), congruence by \(L^{-1}\) gives the contraction property, and \(L^{-2}\le I\) gives the singular value comparison on every domain subspace.

After unitary diagonalization the determinant contributes one common factor \(\det L\).
For \(0\le w<1\), clearing the denominator in \(p((w+u)/(1+wu))\) preserves the center value and the boundary log mean because \(1+wu\) has zero log mean.
The absolute angular derivative of the inverse map is \((1-w^2)/|1-w\xi|^2\).
A zero center makes the inequality immediate, an identically zero slice contributes \(-\infty\), and \(w=1\) requires only evaluation.
The maximum of the separate means is bounded by the mean of the maximum with the same phase in each matrix.
Subtracting the log maxima from a common upper bound permits all integrations even on singular slices.
On the torus, factoring out \(\prod_i\xi_i\) leaves \(F_{U_\xi B_j}(z)\) with constant term one and finite log mean.
The removed factor has modulus one, giving (8) with the same left unitary for every matrix.

For the contractions, \(CC^*+(A_jT)(A_jT)^*=A_jA_j^*\) follows by splitting the domain.
It allows arbitrary overlaps between the two images.
The inverse of \(W\) on its range, extended by zero, gives \(X_jX_j^*\) bounded by the range projection even if \(W\) is singular.
In (9) the identity \(\det(I-UV)=\det(I-VU)\) leaves an \(r\) by \(r\) determinant.
The identity \(CT=0\) makes \(\operatorname{ran}T\) perpendicular to \(\operatorname{ran}C^*\).
Consequently \(H(z)^*v=\bar z Wy\) has squared norm \(|z|^2(\|v\|^2-(1-|z|^2)\|C^*y\|^2)\).
This is the orthogonality needed for the estimate.

I tested contractions with columns \((a,0)^\top\) and \(u(b,c)^\top\), where \(0<a,c<1\), \(b^2=(1-a^2)(1-c^2)\), \(b>0\) and \(|u|=1\).
For each matrix \(A\) the columns have nonzero inner product and \(I-AA^*\) is positive semidefinite of determinant zero.
Here \(W=\operatorname{diag}(\sqrt{1-a^2},1)\) and the variable factor in (9) is exactly \(1-zuc\).
Adjoining a shared identity block makes \(W\) singular and adds common boundary zeros with zero log mean.

### The angular constant and the circle limit

For \(|z|=R<1\) all eigenvalues of \(H(z)X_j\) have modulus at most \(R\).
The positive part of the sum of their log excesses is at most the sum of their positive parts.
The scalar inequality and convexity of the positive part bound each by its Poisson integral.
The series is uniformly absolutely convergent at this radius, and every positive power sum is a trace analytic in the disk and zero at the center.
Thus only the constant term \(r\int g_b\,d\nu\) remains, also for defective matrices.
The common determinant has zero log mean, and the maximum needs just one \(rb\) plus the \(m\) positive excesses.

For any contraction \(A\), the logarithm of \(|F_A|\) is bounded above by \(d\log 2\) and has mean zero at every radius through one.
The nonnegative differences from that bound converge almost everywhere with the same integrals.
Their minima with the limiting difference converge in integral by domination, proving convergence in \(L^1\).
The error for a finite maximum is bounded by the sum of the individual absolute errors.
This avoids any boundary resolvent assumption.

Writing \(\xi=-e^{ix}\) on the maximizing arc gives distance \(2\cos(x/2)\) for \(|x|\le\pi/m\).
The arc has mass \(1/m\), canceling \(b\) and leaving exactly the factor \(m/\pi\) on the half arc.
The \(m\) unitary phases tile the circle by these arcs up to null endpoints, and the shared factor \((1-z)^{d-r}\) has zero log mean.
This proves sharpness through \(r=d\).
For \(r=0\) the contraction height is zero, and taking all matrices equal to \(L=aI\) with \(a>1\) gives \(d\log a\).

### The singular values of a small change

I tested simultaneous similarity by \(\operatorname{diag}(M,1)\), \(M>1\), on \(A=e_1e_2^*\) and \(B=A+e_2e_1^*\).
The new difference has singular values \(M^{-1},0\), while the determinants remain \(1,1-z^2\) and their joint height is strictly positive.
The transformed \(B\) times its adjoint equals \(\operatorname{diag}(M^2,M^{-2})\).
The largest eigenvalue of any admissible \(L^2\) is at least \(M^2\) and its smaller eigenvalue is at least one, forcing \(\log\det L\ge\log M\).
The attempted contradiction to (2) fails at this cost.

For contractions, factoring \(I-zB=(I-zA)(I-zR(B-A))\) and reversing the factors in the second determinant gives \(F_B/F_A=\det(I-zD)\) inside the disk.
In singular coordinates each coefficient of the expansion in the diagonal entries is a complementary minor of a unitary, bounded in modulus by one.
This bounds the positive log ratio by \(\sum_j\log(1+s_j(D))\).
The lower left block \(D\) of \(K\) satisfies \(s_j(D)\le s_j(K)\) since intersecting a minimizing subspace for \(K\) with the first coordinate block imposes at most \(j-1\) restrictions on that block and row projection decreases norms.
The middle factor of the formula for \(R+R^*\) dominates \(2(1-|z|)I\).
Thus \(K+K^*\ge0\), even with dependent columns of \(S\).
Expanding \((I+tK)^*(I+tK)\) gives the second determinant inequality and \(I+tK\) is invertible throughout the disk.
Applying the root formula to numerator and denominator at any smaller radius leaves twice \(\log\det(I+tS^*S)\) for the squared modulus.
The Schur complement is positive and bounded above by \(I+t\Delta\), giving the factor four in (10).

For \(x>0\), \(x\ne1\), the derivative of the integrand before division by \(\pi\) is \(\frac{2x}{x^2-1}((1+t^2)^{-1}-(1+x^2t^2)^{-1})\).
Its integral divided by \(\pi\) is \(1/(1+x)\).
Local domination gives continuity at one and the integrand at \(x=1\) dominates the original integrands down to zero.
Nonnegative integration in (10), the zero mean for \(F_A\) and the circle limit prove (2) first for contractions.
Equation (8) preserves the scaled singular values, and monotonicity of \(\Phi\) gives the unscaled bound.
Below \(1/u\) the linear term contributes \(u\log(1+u^{-2})/(2\pi)\), with integrated quadratic error \(O(u)\).
The tail is at most \(u\int_1^\infty v^{-2}\log(1+v)\,dv/\pi\).
For \(h\le\theta\le1\) and small \(h>0\), the derivative \(\tfrac12\cot(s/2)\) is bounded below by a positive constant times \(1/\theta\) throughout \([\theta,\theta+h]\).
The positive log ratio therefore supplies the claimed logarithmic loss for scalar unitaries.

### Records, embeddings and padding

The fixed degree coefficient bound at measure at most \(\log 2\) gives attainment and forces \(d\to\infty\).
Strict decrease and additivity exclude proper factors, and a zero root could be removed.
Eventually the absolute constant coefficient is one and Smy71 gives reciprocity once \(e^\mu\) is below the root of \(x^3-x-1\) greater than one.
The roots are distinct nontorsion units paired without fixed points.
If \(k=\mathbb Q(\alpha^j)\) were a proper subfield of \(K=\mathbb Q(\alpha)\) for an integer \(j\ge1\), the norm \(\gamma=N_{K/k}\alpha\) would have smaller degree.
The conjugates of \(\alpha\) over any embedding of \(k\) have equal moduli, so the minimal polynomial of \(\gamma\) has measure \(\mu/[k:\mathbb Q(\gamma)]>0\), contradicting strict decrease.
The \(d\) shifts in length \(2d\) give \(\log D_{2d}=\log\det(V^*V)\), so \(\gamma_{2d}=G\) and C933 v226 gives \(G\gg\mu^{-1/3}\).

Each finite maximum is one by the constant terms and integrality.
Every embedding extends equally often to a common finite Galois field, so repeating the matrix and scaling choices preserves the average including both members of complex pairs.
The surviving set is carried to its conjugate and has fixed cardinality.
For each pair the common domain can be \(\ker(A-B)\), so the minimum in (3) is taken before averaging.
Zero eigenvalues allow any extra matrix dimensions without changing the determinants.
Factoring \(P\) almost everywhere gives \(T(Y,P)=\mu+I(Y/P)\le\mathcal B\).
C904 v333 takes the original \(F=Y\), \(s=\deg Y\le d\), \(n=\rho d>0\).
In its fixed penalty argument \(R=3\) gives \(R-s/d\ge2\), so the positive terms in its (11) dominate \(2X_3/3\).
Its (2) retains the factor \(\rho\) and \(X_3\asymp G\) absorbs the \(O(\mu)\) loss inside that factor.
This yields (4) even when the field varies and the positive proportions tend to zero.

The single realization assertion uses \(Y\in\mathbb Z[z]\) different from \(P\).
A shared root would force divisibility and hence equality by degree and constant term.
One may take the field \(\mathbb Q\) in this case.
For general algebraic integer data (4) controls the average.
The scaling construction supplies cost \(o(G)\) under the stated expansion hypothesis.
For every such low cost scaling both terms in the minimum are \(\gg G\).
The scaled singular values lie in \([0,2]\), so the upper estimate on \(\Phi\) gives (5).
At size \(d\), concavity bounds the sum by \(\tau\log(2\mathrm e d)+\tau\log(1/\tau)\) for their positive total \(\tau\).
The last term is at most \(1/\mathrm e\) and the original trace norm bounds \(\tau\), proving the exclusion since \(G\to\infty\).

Conjugation preserves torsion zeros of \(D\), and the unit constant term then forces the leading coefficient of each conjugate to have modulus one.
Thus \(m(PD^\sigma)=\mu\) and only the original roots of \(P\) can be nonzero nontorsion poles.
Full survival gives pole multiplicity one at every root of \(P\) in each embedding and zero at all other nonzero nontorsion points.
C904 v309 (7) applies with \(P_1=P\), exponent one and height bound \(\mathcal B\), giving (6).
With partial survival the actual pole pairs after cancellation give precisely \(q\), even if just one member survives.
C904 v310 (2) gives the two alternatives of (7) on \(M(\lfloor\sqrt d\rfloor)>e^{1/\log d}\mu\).
Under gap failure, persistent failure of this selection would let one descend through first attaining degrees at most the preceding square root.
The penalties \(1/\log d_j\) before a fixed large cutoff sum to at most twice the reciprocal log of the cutoff.
This gives a positive lower bound from the bounded degrees, contradicting shrinkage.

### Trace compression

Write \(n=\deg Q\) and denote the rank \(r\) idempotent by \(P_0=UV^*\), with \(V^*U=I_r\) obtained by using a basis of its range and the coordinates of the projected vector.
The products of minors in the expansion sum to \(\det(V^*U)=1\), so \(\deg W=n-r\), including \(W=1\) at full rank.
With the isometry \(L_0\) of C1019 v3, \(Z(I-J)=2ZL_0P_0L_0^*\) has rank exactly \(r\).
The paired fractions average to \((1-z^2)/(1-t_i z+z^2)\).
Writing \(X=z+z^{-1}\), the factor \(z^nQ(X)\) leaves \(z^{n-r}W(X)(1-z^2)^r\) after multiplication by the determinant quotient.
The polynomial identity permits repeated parameters and both endpoints.
The numerator \(Y\) has constant term one, leading coefficient \((-1)^r\) and degree \(2(n-r)+2r=2n\).

The two diagonal lifts give \(E(Z)=m(Q^\sharp)\).
For an off-diagonal singular value \(\gamma\) of the idempotent in its orthogonal range decomposition, the reflection block has singular values \(\sqrt{1+\gamma^2}\pm\gamma\).
The larger contributes \(\operatorname{arcosh}s_i\) and unmatched directions contribute zero.
Put \(N=(JJ^*-I)_+\).
Since \(B_0\ge ZZ^*\), \(B_0^{-1/2}Z\) is contractive and \(L^2\ge ZJJ^*Z^*\).
The determinant ratio is \(\det(I+N^{1/2}Z^*B_0^{-1}ZN^{1/2})\le\det(I+N)\).
Thus (1) costs at most \(m(Q^\sharp)+E(J)+c_2r\), and subtracting the first term proves (11).

When \(Q^\sharp=P\), uniqueness of the monic trace polynomial follows by comparing highest powers in the lift.
Successive subtraction of the leading trace powers recovers integral coefficients, so the input is fixed under embeddings.
There are \(d/2\) distinct traces away from the endpoints and each surviving trace gives two surviving lifts.
The lift of a monic polynomial with algebraic integer coefficients still has algebraic integer coefficients, by expanding \(z^{\deg W}W(z+z^{-1})\).
The numerator of degree \(d\) therefore meets the integrality condition with the same \(\rho\), and (4) with the displayed scaling gives (12).
When \(Q^\sharp=PD\), the numerator degree is \(d+\deg D\).
The tests (6) and (7) count survival on the original \(P\) alone.
Applying (11) at every embedding bounds the joint height by \(\mu+c_2r+\mathbb E_\sigma\sum_i\operatorname{arcosh}s_i^\sigma\).
These tests assume coefficientwise integrality of the polynomial data and allow arbitrary complex entries in the required idempotent realizations.

### Evidence and limits

I found the source evidence sufficient for the uses above.
I accepted the probability integral of Den09, arXiv 0905.0604v1, Section 1, pages 1-2, and the centered formula (1.2) of Hay59, TIFR electronic edition, Part I, Section 1.2, printed pages 3-4.
The local root sum follows by removing a monomial at zero and adding the interior corrections to the center logarithm.
This retains the full log modulus of the leading coefficient and gives integrable boundary zeros with zero correction.
The centered formula avoids the defective electronic display of Theorem 1.
For the record and embedding steps I checked the stated uses of Smy71, printed page 169, and Mil22, Kea Books 2022, Propositions 2.7 and 3.2, Theorem 3.10 and Remark 3.14.
I used the local inspections without reviewing the original source proofs.

I checked the selected proved decisions and the corresponding bindings for C933 v35 and v226 in [R1890](Yin_R_G1890_v1.md#finding) and [R2806](Yin_R_G2806_v1.md#finding).
I checked the same evidence for C904 v309, v310, v313 and v333 in [R2861](Yin_R_G2861_v1.md#finding), [R2866](Yin_R_G2866_v1.md#finding), [R2875](Yin_R_G2875_v1.md#finding) and [R2938](Yin_R_G2938_v1.md#finding).
I checked the determinant and singular value coverage for C1019 v3 in [R3125](Yin_R_G3125_v1.md#finding) and [R3126](Yin_R_G3126_v1.md#finding).
The seven Claim bodies through the last prose newline match the respective reviewed SHA-256 digests.
I relied on that evidence at the indicated interfaces without repeating the full upstream proof reviews.
C926 v53 (27) supplies the bounded rank comparison only.
The arithmetic implications leave existence of suitable integral data and the unrestricted gap open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v60 context](../../claims/Yin_C_G0926_v60.md#origin) | I checked the scope of the earlier exterior bound and the role of the short numerator estimate. |
| [Finding](#finding) | [C926 v60 statement](../../claims/Yin_C_G0926_v60.md#statement) | I checked all matrix hypotheses, both choices of singular values, the constants and the sharpness claims in (1) and (2). |
| [Finding](#finding) | [C926 v60 consequences](../../claims/Yin_C_G0926_v60.md#arithmetic) | I checked the embedding choices, degree restrictions, costs, survival proportions and selection in (3) through (7). |
| [Finding](#finding) | [C926 v60 scaling](../../claims/Yin_C_G0926_v60.md#scaling) | I checked the common determinant cost, phase integration, singular slices and preservation of the common domain in (8). |
| [Finding](#finding) | [C926 v60 variable determinant](../../claims/Yin_C_G0926_v60.md#transfer) | I checked singular defect operators, overlapping images, the rank reduction and the norm estimate in (9). |
| [Finding](#finding) | [C926 v60 angular bound](../../claims/Yin_C_G0926_v60.md#constant) | I checked the trace averages, the radial limit, the arc mass and both equality examples. |
| [Finding](#finding) | [C926 v60 small differences](../../claims/Yin_C_G0926_v60.md#size) | I checked the block estimates, (10), the integral identity, the small argument asymptotic and the scalar lower bound. |
| [Finding](#finding) | [C926 v60 lower bounds](../../claims/Yin_C_G0926_v60.md#records) | I checked both height comparisons, the trace norm exclusion and the whole and partial pole hypotheses. |
| [Finding](#finding) | [C926 v60 trace application](../../claims/Yin_C_G0926_v60.md#compression) | I checked the common scaling for the reflection, the degrees, (11), (12) and both padded tests. |
| [Finding](#finding) | [C926 v53 comparison](../../claims/Yin_C_G0926_v53.md#unrestricted) | I checked the bounded rank and expansion comparison in (27) under reversal of the circle variable. |
| [Finding](#finding) | [Den09 U001 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total natural logarithm and Haar probability convention. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with leading coefficient, monomial removal and boundary multiplicities. |
| [Finding](#finding) | [Hay59 U001 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the center hypothesis, signs, circle zeros and application after clearing the disk automorphism denominator. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), irreducibility, reciprocity, all positive powers and the existence of shrinking records under gap failure. |
| [Finding](#finding) | [Smy71 U001 via C933 v35](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold and the excluded roots on the record tail. |
| [Finding](#finding) | [C933 v226 determinant](../../claims/Yin_C_G0933_v226.md#records) | I checked the length, shift count, normalization and growth in (3). |
| [Finding](#finding) | [C933 v226 growth](../../claims/Yin_C_G0933_v226.md#lengths) | I checked where the bound \(G\gg k\) enters for even \(k\sim(2/\mu)^{1/3}\). |
| [Finding](#finding) | [C904 v333 short numerators](../../claims/Yin_C_G0904_v333.md#statement) | I checked the original numerator, positive surviving count, span at most the record degree and uniform field dependence. |
| [Finding](#finding) | [C904 v333 embeddings](../../claims/Yin_C_G0904_v333.md#products) | I checked how conjugate surviving sets and equal extension counts enter the factor in (2). |
| [Finding](#finding) | [C904 v333 penalty](../../claims/Yin_C_G0904_v333.md#scale) | I checked the specialization of (11) at penalty three giving the bound used in (4). |
| [Finding](#finding) | [Mil22 via C904 v333](../literature/Mil22/readme.md#finite-splitting-field) | I checked the finite Galois field and conjugate orbit statements in characteristic zero. |
| [Finding](#finding) | [C904 v313 via C904 v333](../../claims/Yin_C_G0904_v313.md#places) | I checked equal repetition of each complex embedding when extending the field. |
| [Finding](#finding) | [C904 v309 joint height](../../claims/Yin_C_G0904_v309.md#statement) | I checked the two place contributions, the field degree divisor and the symmetry of the pair. |
| [Finding](#finding) | [C904 v309 full survival](../../claims/Yin_C_G0904_v309.md#orders) | I checked the invariant simple pole class and exponent one in (7) for a possibly nonrational padding polynomial. |
| [Finding](#finding) | [C904 v309 orders](../../claims/Yin_C_G0904_v309.md#minima) | I checked the effect of common factors on the invariant positive orders in (9). |
| [Finding](#finding) | [C904 v309 quantitative bound](../../claims/Yin_C_G0904_v309.md#shortening) | I checked the whole class selection and the cubic factor and exponential rate in (7). |
| [Finding](#finding) | [C904 v310 partial survival](../../claims/Yin_C_G0904_v310.md#statement) | I checked selection (1), the actual pole pairs, unrestricted torsion factors and both exponents in (2). |
| [Finding](#finding) | [C904 v310 earlier degrees](../../claims/Yin_C_G0904_v310.md#selection) | I checked the geometric sum and the conditional existence of the selected subsequence. |
| [Finding](#finding) | [C904 v310 alternatives](../../claims/Yin_C_G0904_v310.md#conclusion) | I checked the smaller degree contradiction and its restriction to late selected records. |
| [Finding](#finding) | [C1019 v3 idempotent](../../claims/Yin_C_G1019_v3.md#statement) | I checked the factorization and monic output in (1) for every admissible rank. |
| [Finding](#finding) | [C1019 v3 determinant](../../claims/Yin_C_G1019_v3.md#reflection) | I checked the two lifts, rank, signs, exact degrees and multiplicities in (7). |
| [Finding](#finding) | [C1019 v3 singular blocks](../../claims/Yin_C_G1019_v3.md#volumes) | I checked the reflection singular values and their positive logarithms, including unit directions. |
