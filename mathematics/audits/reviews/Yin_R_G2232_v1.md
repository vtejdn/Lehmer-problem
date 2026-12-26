---
author: Yin
---

# Independent review of the rank-three joint height, separate multiples and mixed-factor gap

## Finding

At 2026-12-26T20:43 UTC I found **no mathematical gap** in [C904 v293](../../claims/Yin_C_G0904_v293.md#statement).
This covers the whole working candidate, lines 1–732, 41,490 bytes, SHA-256 `1963979057431065F8143E924D2D656E43C1696CC70ACE0FA30FFBEDBB537D9E`.
The estimate (1) holds with absolute constants, and (2) gives a product with at most \(9N_*^6\) terms over the given number field.
The final lower bound requires rank two or three and a mixed nonbinomial geometric irreducible factor.
This intermediate review makes no Task decision.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context with no role in proof development or repair.
I received the fixed input, questions to test, human requirements and startup facts.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld, without proposer dialogue or defenses.
Only then did I check the fixed input decisions, local source evidence and earlier findings at the uses below.

### Measures and successive comparisons

The two projected minima need not occur at a common monomial.
Division by the initial coefficient of the translated \(x^0\)-row makes \(A\) start with coefficient one even when \(B(0)=0\).
At a prime above \(p\), summing \(-\operatorname{ord}_{\mathfrak p}(c)\log p/e\) over \(ef\) local embeddings gives \(-\operatorname{ord}_{\mathfrak p}(c)\log\mathrm N\mathfrak p\).
Subtracting the norm identities for numerator and denominator gives the product formula for every nonzero scalar.
Counting both embeddings of a complex pair and dividing the total once by \(d\) therefore preserves \(M\) under the normalization.

In v276 (5) the excluded translates contribute at most \(\delta^2/4\) to a mean overlap of \(\delta^2\) for a sublevel set of measure \(\delta>0\).
The remaining difference polynomial retains a chosen coefficient and loses another term at cost \(8t/\delta\) on a set of measure at least \(\delta^2/2\).
Induction gives an exponential lower tail for the logarithm after rescaling one coefficient.
This justifies null exceptional sets, Fubini and subtraction of logarithms, including for nonzero rational functions on the dilated circles.

Jensen after removing initial powers gives \(0\le m(A)\le m(F)\) and \(\log|\sigma b|\le m(B)\le m(F)\).
The finite coefficient maxima are at least one.
Thus the archimedean mean of \(m(F)\) and the normalized sum of finite log maxima are each at most \(M\).
The product formula and \(|b|_{\mathfrak p}\le C_{\mathfrak p}\) bound the mean of \(\log|\sigma b|\) below by \(-M\).
Each of \(m(B)\) and \(\log|\sigma b|\) consequently has positive part of mean at most \(M\) and negative part of mean at most \(2M\).
This proves (3) and gives the respective bounds \(M,2M\) for the nonnegative slice means of \(F/A,F/B\).

For (4) I checked the first bound of C917 v5 by taking the coefficient of order \(j\) in its logarithmic derivative identity and dividing by \(j\).
The two reflected rational factors contribute weights \(1-2i/j\) of modulus at most one, so their contribution is bounded by \(e^{m(u)+m(v)}\) by Cauchy–Schwarz and orthogonality.
The remaining weights \(1-i/j\), \(0\le i<j\), give the Fejér mean of their product, bounded by the same number since the kernel is nonnegative of mass one.
The Fourier coefficients of the real log difference at positive frequencies are half the analytic coefficients, including at circle roots by the square summability of \(1/i\) for \(i\ge1\).
This yields the factor \(2\int|\log|v/u||\) in addition to one.
The common high-degree perturbation preserves the first difference and gives \(L^1\) convergence of each logarithm by the fixed term cap, surviving constant and bounded coefficient sums.
No perturbation constant enters (4), and \(c=0\) is automatic.

In (5) each partial sum \(v\) has initial term \(z^{a_0}\).
Already bounded coefficients and basis vectors control \(\mathbb E\log^+|v/J|\) by the triangle inequality.
Since \(0\le m_z(v)\le m(J)+\int\log^+|v/J|\), its mean is \(O(S)\), and subtracting the signed mean from twice the positive part bounds \(\mathbb E|\log|v/J||\) by \(O(S)\).
After division by \(z^{a_0}\) the coefficient at the first possible difference is precisely \(\pm t_j\).
The inner absolute difference integral has mean \(O(H+S)\) by inserting \(J\).
Concavity bounds its cost in (4) by \(\log(1+O(H+S))=O(S)\).
There are at most two such steps.
The bound on the last vector is needed only to apply the same positive-part and signed-mean argument to \(u\) for (6).

### Bases, parameters and initial minors

Taking coefficients of \(\Delta\) successively selects exactly the first linearly independent rows.
Each intervening row is in the preceding span, and each selected prefix has a nonzero completion.
Thus the first iterated coefficient is \(\sigma\delta\) at every embedding.
Jensen and (7) bound the mean positive log of \(\sigma\delta\) by the cost in (7) plus \(s\mathbb E_\sigma m(J)^+\).
The finite determinant bound \(C_{\mathfrak p}^s\) gives a signed lower bound \(-sM\) by the product formula, proving (8).
Right multiplication by \(R^{-1}\) gives the identity on the pivot rows.
The adjugate costs at most \(C_{\mathfrak p}^s/|\delta|_{\mathfrak p}\) per resulting coefficient, with normalized log sum \(s d^{-1}\sum_{\mathfrak p}\log C_{\mathfrak p}+\mathbb E_\sigma\log|\sigma\delta|\) as in (9).

In the trailing determinant \(D_i\), only the first column can contribute the power \(z_i^{a_i}\), with cofactor \(D_{i+1}\).
Starting with \(D_0=\Delta/\delta\), Jensen propagates the positive log bounds for \(Z_i\) at cost at most \(m(J)^+\) per step.
Iteration down to \(D_s=1\) gives \(m(D_i)\ge0\), so the negative parts cost at most the positive parts plus \((s-i)m(J)^+\).
For each embedding and \(i\), one may now fix the later variables off the null sets with the conditional absolute log integral of \(Z_i/Z_{i+1}\) at most its mean plus one.
Expansion of \(D_i/D_{i+1}\) gives coefficient one on \(P_i^*\) and only higher vectors thereafter.
These separate choices therefore give a single triangular basis at that embedding.
They are fixed before the subsequent slice parameters are integrated.
The last vector stays algebraic, and no product formula or size estimate for the complex changes is needed.
Jensen bounds each basis mean below by zero and (10) bounds its embedding average above by \(O(S)\).

The selected columns at \(0,k,\ell\) separate the row space, and each intervening column belongs to the preceding span.
This gives the possible orders \(0,k,\ell\), and the transposed argument gives \(0,n,N\).
For two normalized slices sharing the embedding and integration variable, the first possible coefficient difference is the two-row evaluation determinant divided by the product of the two normalizing values.
The common factor \(B\) or \(A\) cancels in the ratio.
Thus the mean absolute log difference is at most \(2H\), while the two slice means sum on average to at most \(2M\) or \(4M\).
This proves (7) for both planes in (11).
The three independent columns \(B,D,L\) give a nonzero evaluation determinant by extracting the independent rows.

If the indicated two by two minor is nonzero, the plane \(W_y\) has orders \(0,k\).
The unique normalized order-\(\ell\) vector completes its chosen basis.
The slice \(F/B\) has constant term one and satisfies (5) relative to \(A\), so both remaining coordinates have positive log means \(O(S)\) even without a size bound on the last vector.
The change from these coordinates to coefficients at \(0,k,\ell\) is the same upper triangular matrix with diagonal one for all three sampled rows.
Its determinant is one, so the six-term determinant estimate gives (12).

### Dilation, poles and nearby orders

Removing the initial powers contributes exactly \((p-q)\log\lambda\) to the log modulus difference.
The finite Blaschke products have unit boundary modulus and \(-\log|I_u(0)|=\rho(u)\), so the integral of \(-\log|I_u(\lambda z)|\) is at most \(\rho(u)\) by Jensen.
The same applies to \(v\).
For a boundary factor with \(|\beta|=1\), the inequalities \(\sqrt t\,|1-\beta\zeta|\le|1-t\beta\zeta|\le2\) for \(1/2\le t<1\) give the radial \(L^1\) limit.
Thus the log modulus of the reflected quotient is the Poisson extension even with boundary roots in either polynomial.
Contraction gives the first line of (14).

Differentiating the analytic kernel on compact subdisks gives \(2z\zeta/(\zeta-z)^2\) for its Euler derivative.
Its mean modulus at radius \(\lambda\), divided by \(\ell\), is \(1/(\ell\sinh(1/\ell))\le1\).
The reflected contribution therefore has mean modulus at most \(L_0\).
For each inner factor the circle of radius \((1-\lambda)/2\) gives \(|I'|\le2/(1-\lambda)\), hence \(|\theta I/(\ell I)|\le2/|I|\).
The positive log of the sum costs an absolute constant, both inner depths and \(\log(1+L_0)\) by concavity, including the bounded monomial derivative.

For a nonzero rational germ \(Z=c z^e+\cdots\) as in (15), the signed mean is \(\log|c|-e/\ell\) plus the depths of the nonzero interior roots minus the pole depths at radius \(\lambda\).
This follows by subtracting centered polynomial formulas after cancelling and removing \(z^e\).
A zero or pole on the circle has zero depth and integrable logarithm.
Repeated roots give at most simple poles of a logarithmic derivative, and linear combinations do not increase that order.
Each pole at \(\alpha\ne0\) inside the smaller circle costs at most \(\log(1/|\alpha|)\).
For \(|p-q|\ge\ell/2\), the center value of \(R_{u,v}\) has modulus at least \(1/2\), so its negative log integral is bounded by the positive one plus \(\log2+\rho(u)+\rho(v)\).
The general positive-part bound also permits an identically zero derivative.

For \(2k>\ell\), put \(d_i=D(x_i)/B(x_i)\), \(l_i=L(x_i)/B(x_i)\).
The coefficients of \(f_i\) agree below \(k\), and \(u_i=d_i-d_0\) has the two-column bound already obtained.
Since \(2k\ge\ell+1\), replacing \(\log g_i\) by \(g_i-1\) is exact through order \(\ell\).
Below \(\ell\) the coefficients of \(f_i-f_0\) have the form \(\beta_j u_i\), so they cancel in the stated combination.
The coefficient at \(\ell\) is
\[
 (d_1-d_0)(l_2-l_0)-(d_2-d_0)(l_1-l_0)
 =\Delta_x/\prod_i B(x_i).
\]
Division by \(f_0\) and application of \(\theta/\ell\) preserve it since \(f_0(0)=1\) and all lower coefficients vanish.
It is nonzero almost everywhere.
Each boundary difference costs at most \(2H\) on average before taking the logarithm in (14).
The second line of (14), concavity and the positive log bounds on \(u_i\) then give \(\mathbb E\log^+|Z(\lambda y)|\ll S\).
In \(Z\) the repeated \(f_0\) contributes at most one simple pole per distinct root, so the pole sum is at most \(\sum_{i=0}^2 m_y(f_i)\), of mean at most \(6M\).
Now (15) bounds the positive log of the coefficient by the positive log integral of \(Z\), the pole sum and exactly one for dilation.
This proves (12) even when \(\ell-k=1\).

### Separated orders and all surviving coefficients

Suppose \(2k\le\ell\) and the initial minor vanishes.
The coefficient map at \(0,k\) on the full row space has kernel \(KP\).
Its restriction to the plane \(W_y\) has rank at most one by the vanishing minor and at least one by the kernel dimension, so it has the same kernel.
The last vector of (10) in this plane is exactly \(P\).
The operator \(\mathcal L_P\) is linear, kills this line, and on a row of order \(j<\ell\) multiplies the initial coefficient by \((j-\ell)/\ell\).
Using the basis dual to \(0,k,\ell\) thus puts every regular \(E(\cdot,y)\) in \(W_x=\langle B,D\rangle\).

Write \(r_0\) for the order of \(A\) and \(r_1\) for the order of \(C-([y^{r_0}]C)A\).
These orders are distinct and the remaining pivot is the third member of \(\{0,k,\ell\}\).
The two patterns with \(\{r_0,r_1\}=\{0,k\}\) are precisely the invertible case.
In the four others the following table gives the first surviving \(x\)-index \(a\), the order \(q\) of the first vector \(\Phi\) in (16), and the initial term of \(e=[x^a]E\) at zero.
Scalars in the table are interpreted at the chosen embedding.

| \(r_0\) | \(r_1\) | \(a\) | \(q\) | Initial term of \(e(y)\) |
| --- | --- | --- | --- | --- |
| \(0\) | \(\ell\) | \(0\) | \(0\) | \(-1\) |
| \(k\) | \(\ell\) | \(0\) | \(k\) | \((k/\ell-1)y^k\) |
| \(\ell\) | \(0\) | \(n\) | \(0\) | \(-c\) |
| \(\ell\) | \(k\) | \(n\) | \(k\) | \(c(k/\ell-1)y^k\) |

In the first two rows \(A=\Phi+\beta P\), giving the whole coefficient \(e=\Phi R_{\Phi,P}\).
In the last two \(A=P\), so all rows before \(n\) vanish under elimination and \(C^\sigma=(\sigma c)\Phi+\beta P^\sigma\) with \(c=[y^q]C\ne0\) in \(K\).
Here \(e=(\sigma c)\Phi R_{\Phi,P}\), and the pivot determinant of the original pair \(A,C\) at \(q,\ell\) is \(0\cdot[y^\ell]C-c=-c\).
Thus (8) bounds the absolute log of the algebraic scalar on average.
In all four cases the vanished rows are exactly those with both selected coefficients zero, so \(a\) is also the first order of \(W_x\).
The example with \(A=y^\ell\) realizes the last row and has \(E=c(k/\ell-1)x^ny^k-x^N\).
In this example at \(2k=\ell\) the modulus of the derivative factor is \(1/2\), while the nearby-order logarithm truncation would lose a quadratic term.

The pair \(F(x,\cdot)/B(x),P\) has orders \(0,\ell\) almost everywhere.
Its boundary absolute log difference has mean at most \(H+\mathbb E|\log|P/A||\), and the mean depths are bounded by \(2M\) and (16).
The scalar \(B(x)\) disappears upon differentiation, so the two-sided estimate proves (18) without a bound on the integral of \(|\log|B||\).
The first line of (14) with \(A\) in place of \(P\) gives (19).
Since \(q\le k\le\ell/2\), the same two-sided estimate applies to \(\Phi,P\).
The boundary absolute log difference for \(\Phi,P\) is bounded by inserting \(A\) in (16).
The first line of (14) for \(\Phi,A\) bounds the absolute log of their dilated ratio by \(O(S)\) in the mean, since both initial coefficients are one and both orders are at most \(\ell\).
Combining these estimates with the scalar just computed proves (21).
In particular \(m_\lambda(A)\ge-\operatorname{ord}_0(A)/\ell\ge-1\), so the signed mean of the log modulus of \(e(\lambda y)\) is at least \(-1-O(S)\).

### Recovering the determinant and height

For almost every \(y\), \(E(x,\lambda y)/e(\lambda y)\) has initial term \(x^a\).
Its first coordinate in the already fixed triangular basis of \(W_x\) is exactly one, also when \(B\) starts later than \(a\).
Jensen makes the \(x\)-mean nonnegative.
Monotonicity of the polynomial log mean in the \(y\)-radius bounds the contribution from \(F\) above by \(M\) after averaging.
Adding (18) and subtracting the signed lower bound for \(e\) give the required \(O(S)\) mean.
The identity for \(u/B\) first gives the weaker \(O(H+S)\) absolute log bound using (18), (19), (21).
Both basis vectors satisfy (10), so (6) improves this to \(O(S)\).
Reversing the identity uses only (18) and (21) besides that improvement, proving (22) without presupposing it.

In \(G\), taking the three \(y\)-coefficients in order selects \(B,\lambda^kD,\lambda^\ell L\), since every earlier dependent column gives zero and the final determinant is generically nonzero.
Jensen before row and column division therefore costs \((k+\ell)/\ell\le2\) after moving the dilation to the other side.
Dividing by the \(B(x_i)\) and the \(A(\lambda y_j)\) leaves the additional signed term \(3m_\lambda(A)\), whose positive part is at most \(3m(A)\).
Each of the nine normalized entries satisfies (22) in its marginal distribution.
The determinant bound (13) requires no independence among these entries and gives (12).

The resulting full basis in \(x\) has orders \(0,n,N\).
For \(F/A\) the first coordinate is one, the mean is at most \(M\) and the absolute log relative to \(B\) has mean \(H<\infty\).
Thus (6) gives \(H\le C(1+M+\log(2+H))\).
Using \(\log(2+t)\le t/(2C)+O_C(1)\) absorbs the last term with an absolute cost.
At infinity the log maximum adds at most \(H\) in the mean relative to \(F\).
The finite maximum is at most \(C_{\mathfrak p}^2\), so \(T(F,AB)\le 2M+H\).

The two exponent maps eventually preserve every required comparison with zero and between exponents by the leading power of \(t\).
They preserve the coefficient matrix up to relabeling, both slices, their normalization and all finite maxima.
Each nontrivial character eventually has nonzero frequency on at least one of the two independent circles, proving weak convergence by trigonometric approximation.
For the fixed input, v276 (5) controls the errors from capping each logarithm below, using \(F\) alone for the maximum.
Coefficient sums bound the upper tails.
Twice the log maximum minus the three single logs recovers the absolute log in \(H\).
This passes (1) to the tuples with the same absolute constant.

### Separate multipliers and the lower bound

For \(M\le1\) the bound \(H_*\) is absolute.
The pair in v284 (2) may have common factors and the orientation of its identity is \(FV=ABU\).
Its support bound \(N_*\) concerns the original tuples over \(K\).
The content argument works starting over a field and localization removes only variable primes.
A prime in one tuple stays prime after adjoining the other tuple and inverting its variables because the quotient stays a domain.

Lexicographic minima add since their coefficient polynomials multiply in a domain.
After distributing Laurent units to make the minima zero, the slices are \(a_f g A_Q\) and \(a_g f B_Q\).
Cancelling \(fg\) gives \(QV=a_fa_g A_QB_Q U\).
Every prime of \(A_QB_Q\) is pure, so coprimality with \(Q\) gives \(A_QB_Q\mid V\) with all multiplicities.
Changing the Laurent representative of \(Q\) by a unit preserves the term count.
Multiplication by \(f,g\) is injective on the two lists of a rank decomposition, so \(Q\) still has rank three.

Write \(Q=p(X)q(Y)^{\mathsf T}\) with independent triples in the two row vectors.
An evaluation determinant of either triple has a nonzero coefficient equal to a full coefficient minor.
Multiplying it by the required slice values and the values of one fixed nonzero coefficient polynomial of \(V\) gives a nonzero Laurent polynomial.
Over the infinite field \(K\) successive avoidance in each coordinate gives the indicated three points in each group.
This ensures invertibility of both evaluation matrices and nonvanishing of every specialized \(V\) as a polynomial.
Each \(V(X,\eta_j)\) is divisible by \(B_Q\) and each \(V(\xi_i,Y)\) by \(A_Q\), so both displayed quotients defining \(M_X,M_Y\) are nonzero Laurent polynomials over \(K\).

At \(\eta_j\) cancellation of \(B_Q\) leaves \(a_fa_g A_Q(\eta_j)\) times one specialized \(U\) and two specialized \(V\)'s.
At \(\xi_i\) the scalar is \(a_fa_g B_Q(\xi_i)\) and the same three-factor count holds.
Each of the six multiplied slices thus has at most \(N_*^3\) terms.
If \(P_0,Q_0\) have rows \(p(\xi_i),q(\eta_j)\), respectively, then \(W_0=P_0Q_0^{\mathsf T}\).
The middle matrix in the reconstruction satisfies \(Q_0^{\mathsf T}W_0^{-1}P_0=I\).
The nine products therefore give the bound \(9N_*^6\) for the combined multiple, with no bound needed on the heights of the points or the multipliers.

For \((1-x)^j(1-xy)^2\) the three columns are independent after cancelling \((1-x)^j\).
The binomials have zero height by Jensen and the finite maxima, so additivity gives zero.
At \(x=1\) each nonzero Laurent multiple vanishes to order at least \(j\) over \(K(y)\).
If it has \(s\le j\) distinct \(x\)-exponents, the first \(s\) Euler derivatives starting with order zero give a homogeneous Vandermonde system.
Its determinant is nonzero even for negative exponents in characteristic zero.
Thus the pure factors cannot in general be retained.

In the last consequence, mixed means at least two projected exponents in each group, invariant under Laurent units.
Pass to a number field containing the coefficients of the geometric factorization.
The rank is unchanged by the minor criterion.
At finite primes the minimum order and log norm scale by the relative ramification index and residue degree, whose products sum to the extension degree above each prime.
The embeddings repeat by that same degree.
Hence height is unchanged.
Finite maxima multiply by reduction after local normalization, archimedean log means add, and successive Jensen bounds on an extreme coefficient followed by the product formula give nonnegativity.
Thus \(0\le\mathfrak m(Q)\le M\).
A mixed nonbinomial geometric prime survives the removal of both pure factors.

For \(M\le1\), take a single integer \(s\) at least \(9N_*^6\) and at least the rank-two bound of v289 (1) at height one.
In rank two that theorem applies to \(Q\) because it has no pure nonunit factor and its rank is unchanged.
In rank three the preceding construction applies to the normalized \(F\).
In both cases v292 (1) applies to \(Q\) with the actual separate multipliers, irrespective of their heights.
It gives \(\mathfrak m(F)\ge\mathfrak m(Q)\ge c(s)\).
Taking \(\min(1,c(s))\) includes \(M>1\).
This use of v292 occurs only after the height and support estimates.
It supplies neither a construction of such relations from arbitrary shrinking records nor a resolution of either alternative for unrestricted total logarithmic Mahler measure.

### Source completeness and prior evidence

I found the local source evidence sufficient at the stated uses.
I used the recorded edition and passage checks for the ideal orders, centered Jensen formula, disk kernel and content lemma, without a new audit of the original external proofs.
The centered Hay59 formula uses real log modulus despite the defective general display in the electronic edition.
ABR01 supplies continuous harmonic reproduction and mass one, with the singular limit verified above.
The one-circle specialization results recorded for IL13 give a comparison for fixed inputs.
The two-circle argument here uses its own frequency and tail estimates.

I checked the selected proved decisions and the relevant prior bindings listed below.
For C904 v275, v279, v284, v289 and v292 the UTF-8 mathematical bodies before assessment history, with LF through the last prose newline, reproduce the corresponding review digests.
For v276 removing just the two later attribution lines 337–338 from that comparison recovers the earlier digest.
Those lines address the specialization attribution raised in R2210 outside the sublevel and content arguments.
The current C917 v86 and v100 bodies differ in digest from the earlier reviewed copies.
I checked the current boundary-factor and dilation arguments directly, as well as the first inequality of v5.
I use the earlier findings only for the matched mathematical passages.
This review checks the invoked results at their cited interfaces and does not repeat the full transitive audits of the supporting theorems.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0904_v293.md#origin) | Motivation distinguished from the mathematical premises. |
| [Finding](#finding) | [Theorem](../../claims/Yin_C_G0904_v293.md#statement) | Entire working hash above, height normalization, rank, two estimates, field and uniformity. |
| [Finding](#finding) | [Slice measures](../../claims/Yin_C_G0904_v293.md#accounting) | Logarithmic integrability, signed means, product formula, (3) and the two slice bounds. |
| [Finding](#finding) | [Successive coefficients](../../claims/Yin_C_G0904_v293.md#comparison) | First difference, common perturbation, parameter averages and the last vector in (4)–(6). |
| [Finding](#finding) | [Triangular bases](../../claims/Yin_C_G0904_v293.md#frames) | Initial determinant, finite costs, trailing determinants and choices at each embedding in (7)–(10). |
| [Finding](#finding) | [Rows and columns](../../claims/Yin_C_G0904_v293.md#pivots) | Rank increases, both plane estimates, nonvanishing and (11)–(13). |
| [Finding](#finding) | [Invertible minor](../../claims/Yin_C_G0904_v293.md#invertible) | Normalized coordinates, last vector and the determinant-one change. |
| [Finding](#finding) | [Smaller circle](../../claims/Yin_C_G0904_v293.md#dilation) | Both inequalities (14), center term, boundary roots, pole signs and two-sided estimate in (15). |
| [Finding](#finding) | [Nearby orders](../../claims/Yin_C_G0904_v293.md#cluster) | Strict cutoff, signed determinant coefficient, combined poles and dilation cost. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_G0904_v293.md#elimination) | Rank-one restriction, operator image, normalized comparison and (16)–(19). |
| [Finding](#finding) | [First surviving coefficient](../../claims/Yin_C_G0904_v293.md#survivor) | All singular pivot patterns, algebraic scalar, exact coefficient and lower mean in (20)–(21). |
| [Finding](#finding) | [Determinant recovery](../../claims/Yin_C_G0904_v293.md#recovery) | Triangular coordinates, improvement to (22), three extractions and the endpoint example. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G0904_v293.md#conclusion) | Full basis, absorption of the logarithm and uncancelled finite and infinite maxima. |
| [Finding](#finding) | [Tuples](../../claims/Yin_C_G0904_v293.md#tuples) | Order-preserving projections, rank, fixed-input truncations and convergence of both quantities. |
| [Finding](#finding) | [Separate multiples](../../claims/Yin_C_G0904_v293.md#multipliers) | Factor removal, divisibility, two sets of points, matrix reconstruction and the nine products. |
| [Finding](#finding) | [Necessity of removal](../../claims/Yin_C_G0904_v293.md#limits) | Zero-height rank-three example and multiplicity for arbitrary Laurent multiples. |
| [Finding](#finding) | [Mixed-factor gap](../../claims/Yin_C_G0904_v293.md#gap) | Both ranks, field extension, surviving factor, absolute term bound and limits of the consequence. |
| [Finding](#finding) | [C904 v275 layers](../../claims/Yin_C_G0904_v275.md#layers) | Local multiplicities and the norm identity (16) for the product formula. |
| [Finding](#finding) | [C904 v276 sublevel](../../claims/Yin_C_G0904_v276.md#sublevel) | Equation (5) for complex coefficients, integrability and uniform lower tails under a fixed term cap. |
| [Finding](#finding) | [C904 v276 calibration](../../claims/Yin_C_G0904_v276.md#calibration) | Primitive products, polynomial induction and localization for unique factorization. |
| [Finding](#finding) | [C904 v276 threshold](../../claims/Yin_C_G0904_v276.md#threshold) | Lines 337–338 only, to distinguish the later specialization references from the reviewed estimates. |
| [Finding](#finding) | [C904 v279 statement](../../claims/Yin_C_G0904_v279.md#statement) | Conventions in (1), scalar and extension invariance only. |
| [Finding](#finding) | [C904 v284 statement](../../claims/Yin_C_G0904_v284.md#statement) | Unreduced joint height and (2)–(3) with both short polynomials over the given field. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | Initial rows before analytic division and finite determinant bounds behind the pair theorem. |
| [Finding](#finding) | [C904 v284 translates](../../claims/Yin_C_G0904_v284.md#translates) | Common mass, dependence and orientation of the relation over the coefficient field. |
| [Finding](#finding) | [C904 v284 lifting](../../claims/Yin_C_G0904_v284.md#lifting) | Character convergence, lower truncation, injectivity and lifting in the original tuples. |
| [Finding](#finding) | [C904 v284 lists](../../claims/Yin_C_G0904_v284.md#lists) | Nonnegative heights and additivity on multiplying by a common factor. |
| [Finding](#finding) | [C917 v5 coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | First inequality of (1) for equal degrees, reflected factors and Fourier normalization. |
| [Finding](#finding) | [C917 v86 outer](../../claims/Yin_C_G0917_v86.md#outer) | Damped boundary factors, integrable domination and the analytic disk kernel. |
| [Finding](#finding) | [C917 v100 dilation](../../claims/Yin_C_G0917_v100.md#dilation) | Method for (4), reflected derivative and inner factors before the adaptation in v293. |
| [Finding](#finding) | [C904 v289 statement](../../claims/Yin_C_G0904_v289.md#statement) | Only (1) for rank two with no pure nonunit factor over the chosen field. |
| [Finding](#finding) | [C904 v289 minor](../../claims/Yin_C_G0904_v289.md#minor) | Basis changes at infinity and the relation on the original columns. |
| [Finding](#finding) | [C904 v289 difference](../../claims/Yin_C_G0904_v289.md#difference) | Unequal degrees in the two-slice estimate. |
| [Finding](#finding) | [C904 v289 corner](../../claims/Yin_C_G0904_v289.md#corner) | Rank-two nonzero corner and separate joint heights. |
| [Finding](#finding) | [C904 v289 zero](../../claims/Yin_C_G0904_v289.md#zero) | Zero corner, shifted log means and two independent copies. |
| [Finding](#finding) | [C904 v289 centers](../../claims/Yin_C_G0904_v289.md#centers) | Opposite translations and the finite costs for the original pairs. |
| [Finding](#finding) | [C904 v289 many](../../claims/Yin_C_G0904_v289.md#many) | Separate lifting, original coprimality and the uniform term bound. |
| [Finding](#finding) | [C904 v292 statement](../../claims/Yin_C_G0904_v292.md#statement) | Mixed geometric nonbinomial factor and a fixed count after separate multiplication, without height hypotheses on the multipliers. |
| [Finding](#finding) | [C904 v292 heights](../../claims/Yin_C_G0904_v292.md#heights) | Absolute normalization, multiplicativity, widths and geometric factors. |
| [Finding](#finding) | [C904 v292 lift](../../claims/Yin_C_G0904_v292.md#lift) | Fixed supports on two quotients and preservation of the specified mixed multiplicities. |
| [Finding](#finding) | [C904 v292 rows](../../claims/Yin_C_G0904_v292.md#rows) | Coprimality before substitution and divisibility afterwards. |
| [Finding](#finding) | [C904 v292 transfer](../../claims/Yin_C_G0904_v292.md#transfer) | Fixed-box comparison and passage to the row lists by powers. |
| [Finding](#finding) | [C904 v292 points](../../claims/Yin_C_G0904_v292.md#points) | Projective upper bound after factoring out a separate multiplier. |
| [Finding](#finding) | [C904 v292 box](../../claims/Yin_C_G0904_v292.md#box) | Order of limits and relative height losses for both groups. |
| [Finding](#finding) | [C904 v292 conclusion](../../claims/Yin_C_G0904_v292.md#conclusion) | Subsequence contradiction for fixed term count and uniformity in the fields and dimensions. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | arXiv v5, pp. 2–4, integer ideal order, ramification and absolute ideal norm. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I §1.2, pp. 1–4, centered (1.2) with boundary zeros. |
| [Finding](#finding) | [ABR01 disk kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Printed pp. 12–15, (1.15)–(1.16), 1.17, 1.20 and 1.21 for positive unit mass and continuous harmonic reproduction. |
| [Finding](#finding) | [Hun74 content](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11, pp. 162–163, via the content argument of v276. |
| [Finding](#finding) | [IL13 specialization](../literature/IL13/readme.md#specialization) | Theorems 1.1 and 1.2(i), pp. 759–760, for comparison with the fixed-input truncation only. |
| [Finding](#finding) | [C904 v275 decision](../../claims/Yin_C_G0904_v275.md#decision-valuation-layers-of-exchanged-denominators) | Selected layers argument at (16) and R2203. |
| [Finding](#finding) | [C904 v276 decision](../../claims/Yin_C_G0904_v276.md#decision-sparse-valuation-and-height-limits) | Selected tail and content arguments and both reviews. |
| [Finding](#finding) | [C904 v279 decision](../../claims/Yin_C_G0904_v279.md#decision-height-from-conjugate-equations) | Normalization for (1) and the two selected findings. |
| [Finding](#finding) | [C904 v284 decision](../../claims/Yin_C_G0904_v284.md#decision-first-independent-rows) | Selected presentation, lifting and common-factor arguments and R2221. |
| [Finding](#finding) | [C917 v5 decision](../../claims/Yin_C_G0917_v5.md#decision-linear-first-coefficient) | First coefficient estimate and R1162. |
| [Finding](#finding) | [C917 v86 decision](../../claims/Yin_C_G0917_v86.md#decision-reflected-least-squares) | Poisson step in the selected argument and R1626. |
| [Finding](#finding) | [C917 v100 decision](../../claims/Yin_C_G0917_v100.md#decision-sparse-complex-equation) | Dilation step and R1661. |
| [Finding](#finding) | [C904 v289 decision](../../claims/Yin_C_G0904_v289.md#decision-two-dimensional-coefficient-spaces) | Rank-two multiplier theorem and both selected findings. |
| [Finding](#finding) | [C904 v292 decision](../../claims/Yin_C_G0904_v292.md#decision-separate-multipliers) | Fixed-count lower bound and R2231. |
| [Finding](#finding) | [R1162](Yin_R_G1162_v1.md#finding) | C917 v5 first coefficient, reflection, Fejér mean and boundary logarithms. |
| [Finding](#finding) | [R1626](Yin_R_G1626_v1.md#finding) | C917 v86 radial domination and the precise disk and centered formula inputs. |
| [Finding](#finding) | [R1661](Yin_R_G1661_v1.md#finding) | C917 v100 derivative scaling, inner factors and simple poles. |
| [Finding](#finding) | [R2203](Yin_R_G2203_v1.md#finding) | C904 v275 local count and ideal weights in (16). |
| [Finding](#finding) | [R2209](Yin_R_G2209_v1.md#finding) | C904 v276 translation induction and the primitive content argument. |
| [Finding](#finding) | [R2210](Yin_R_G2210_v1.md#finding) | C904 v276 lower tails, normalization and the scope of the specialization attribution. |
| [Finding](#finding) | [R2213](Yin_R_G2213_v1.md#finding) | C904 v279 fractional ideals, scalar invariance and extension weights. |
| [Finding](#finding) | [R2214](Yin_R_G2214_v1.md#finding) | C904 v279 independent check of normalization at ramified and complex places. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | C904 v284 full pair relation, term count, lifting and common factors. |
| [Finding](#finding) | [R2227](Yin_R_G2227_v1.md#finding) | C904 v289 rank-two presentation over the original field and lifting to arbitrary tuples. |
| [Finding](#finding) | [R2228](Yin_R_G2228_v1.md#finding) | C904 v289 original coprimality, two independent specializations and support bound. |
| [Finding](#finding) | [R2231](Yin_R_G2231_v1.md#finding) | C904 v292 mixed-factor hypothesis, relative losses and uniformity for every fixed term bound. |
