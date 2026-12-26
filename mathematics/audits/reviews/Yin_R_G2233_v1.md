---
author: Yin
---

# Joint torus height in rank three and the lower bound in ranks two and three

## Finding

At 2026-12-26T20:47 UTC I found **no mathematical gap** in the [rank-three theorem](../../claims/Yin_C_G0904_v293.md#statement), its complete argument or the [consequence in both ranks](../../claims/Yin_C_G0904_v293.md#gap).
The height estimate is absolute, the separate multiple of the mixed part has at most \(9N_*^6\) terms for \(M\le1\), and the gap requires a mixed nonbinomial geometric irreducible factor.
The proof gives no explicit numerical gap.
This is an intermediate proof review and makes no Task decision.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context and took no part in developing or repairing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0904_v293.md`, lines 1–732, 41,490 bytes, SHA-256 `1963979057431065F8143E924D2D656E43C1696CC70ACE0FA30FFBEDBB537D9E`.
The assignment supplied the object, scope, questions to challenge, human requirements and startup facts.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld, without proposer discussion, defenses or prior findings.
I then compared the selected input decisions, local source evidence and the applicable parts of earlier reviews.
The exploratory calculation supplies no premise and I did not consult it.

### Normalization, slices and coefficient comparison

Translating the two projected minima preserves the matrix up to relabeling.
Both axial slices are nonzero even when the corner is vacant.
Dividing by the first nonzero coefficient of the translated initial row makes the initial coefficient of \(A\) one and fixes the relative scaling in \(F/(AB)\).
A common scalar cancels in the height by the product formula.
At a prime above \(p\), summing \(-\operatorname{ord}_{\mathfrak p}(c)\log p/e\) over \(ef\) local embeddings gives \(-\operatorname{ord}_{\mathfrak p}(c)\log\mathrm N\mathfrak p\).
Subtraction treats a fractional element.
The archimedean sum counts both embeddings of a complex pair and the total is divided once by \(d\).
In an extension the relative products \(ef\) above a prime sum to the extension degree, which is also the multiplicity at infinity.

Write \(D_f=d^{-1}\sum_{\mathfrak p}\log C_{\mathfrak p}\ge0\).
At each embedding Jensen after removing initial powers gives
\[
  0\le m(A)\le m(F),\qquad \log|\sigma b|\le m(B)\le m(F).
\]
Since \(b\) is a coefficient of \(F\), the mean of \(\log|\sigma b|\) is at least \(-D_f\).
For either \(m(B)\) or \(\log|\sigma b|\), twice the mean positive part less the signed mean is therefore at most \(2(M-D_f)+D_f\).
This verifies (3), including embeddings with negative \(m(B)\).
Both normalized slices have constant term one and nonnegative log means.
Subtracting the appropriate slice mean from \(M-D_f\) bounds both averages by \(M\), which suffices for the stated \(M,2M\).

In v276 (5), let \(\delta>0\) be the sublevel probability at \(t\) after scaling one coefficient to modulus one.
The translated difference retains this coefficient and loses another on an intersection of measure at least \(\delta^2/2\), with threshold \(8t/\delta\).
The resulting induction gives an exponential lower tail in \(-\log|F|\) after rescaling, valid for complex coefficients.
It also applies to the nonzero numerator and denominator of each rational function used here.
In the perturbation that equalizes degrees one coefficient stays one, the number of terms is bounded and the positive log parts are bounded by the coefficient sums.
Thus the individual logs converge in \(L^1\), which suffices for the absolute difference.

In v5 the first reflected coefficient sum divided by the order \(j\) has weights \(1-2i/j\) of modulus at most one.
The other sum uses the Fejér weights \(1-i/j\) for \(0\le i<j\) and twice the positive-frequency coefficients of the real log difference.
Circle roots are allowed by square summability of the linear-factor log coefficients.
This gives the factor \(1+2\int|\log|v/u||\) in (4), and the two means are nonnegative.
A zero difference coefficient costs zero in the positive logarithm.

In (5) each partial sum \(v\) starts with \(z^{a_0}\).
Consequently \(m_z(v)\ge0\), and for \(h=\log|v/J|\) one has
\[
 \int |h|=2\int h_+-m_z(v)+m(J),\qquad
 m_z(v)\le\int h_+ +m(J).
\]
The triangle inequality bounds the positive parts using only earlier coefficients.
After removing \(z^{a_0}\) from both polynomials, the coefficient at \(a_j-a_0\) in their difference is precisely \(\pm t_j\).
The mean absolute difference costs \(O(H+S)\) inside the logarithm in (4), hence \(O(S)\) after concavity.
This proves the induction without a bound on the last vector.
With that bound the same signed-mean identity gives (6).

### Selection at the embeddings

The successive rows increasing rank form the same matrix \(R\) at all embeddings, since nonzero algebraic minors stay nonzero.
After fixing any initial segment of the selected rows, every earlier candidate for the next row gives zero determinant and the selected one admits a nonzero completion.
Successive Jensen bounds therefore control \(\log|\sigma\delta|\) by \(m(\Delta)\).
Its positive part costs at most the integral in (7) at that embedding plus \(s\,m(J)^+\).
At finite places \(|\delta|_{\mathfrak p}\le C_{\mathfrak p}^s\), so the signed mean is at least \(-sD_f\).
This proves (8) even with very small determinants at some embeddings.
The adjugate numerator for each normalized coefficient has finite modulus at most \(C_{\mathfrak p}^s\).
The sum in (9) is \(sD_f+\mathbb E_\sigma\log|\sigma\delta|\), with the plus sign.

The retained rows of the new algebraic basis are the identity.
An earlier row belongs to the span of earlier selected rows, so the first term of \(D_i\) in \(z_i\) is \(z_i^{a_i}D_{i+1}\) with positive sign.
For \(Z_i\) the resulting Jensen inequality propagates the positive log bound from \(Z_0\), using \(m(J)^+\) when taking positive parts.
Iteration to \(D_s=1\) gives \(m(D_i)\ge0\), whence the negative log bound by subtraction.
For each embedding and \(i\), the conditional integral for \(Z_i/Z_{i+1}\) has finite mean bounded by the sum of the two absolute log integrals.
Outside the null sets of the denominators one can choose the later arguments so that this integral is at most its mean plus one.
First-row expansion gives coefficient one on \(P_i^*\) and uses only later vectors for the correction.
Independent choices for different \(i\) therefore preserve triangularity and the final vector.
No arithmetic estimate on the complex changes is needed.

### Two planes and the invertible minor

The pivot columns separate the full row space, and each intervening column belongs to the span of preceding pivots.
Thus the possible orders in \(V_y\) are exactly \(0,k,\ell\), and likewise \(0,n,N\) in \(V_x\).
For two \(x\)-slices normalized by \(A\), the first possible difference is at \(n\), with coefficient the difference of the two \(C/A\) values.
The common \(B(x)\) cancels from the logarithmic comparison, giving mean cost at most \(2H\).
The corresponding argument at \(k\) uses differences of \(D/B\) and cancels \(A(y)\).
The mean sums of the two slice measures are bounded by \(2M,4M\), respectively.
This establishes (7) on both planes without identifying their internal pivots with the full-space pivots.

If the minor on rows \(0,n\) and columns \(0,k\) is invertible, \(W_y\) has orders \(0,k\) even if \(A\) itself starts at \(k\).
The remaining vector \(P\) of order \(\ell\) is unique with initial coefficient one.
For \(F/B\) the first coordinate in this basis is one.
The comparison under (5) bounds the mean positive logs of both other coordinates since the relative logarithm against \(A\) has absolute mean \(H\).
Their evaluation rows \((1,t,s)\) map to \((1,D/B,L/B)\) by a single upper triangular matrix with diagonal one at this embedding.
Taking determinants removes that matrix, and the six-term bound (13) gives (12).

### The smaller circle and nearby orders

After removing \(z^p\), the nonzero interior zeros yield the Blaschke factor \(I_u\) with \(-\log|I_u(0)|=\rho(u)\).
Its negative log integral at \(\lambda=e^{-1/\ell}\) is at most \(\rho(u)\) by Jensen.
The same applies separately to \(v\).
For a boundary factor with \(|\beta|=1\),
\[
 |1-t\beta\zeta|^2=(1-t)^2+t|1-\beta\zeta|^2
 \qquad (|\zeta|=1).
\]
This gives integrable domination of the logarithms for \(1/2\le t<1\), so continuous Poisson reproduction passes to the limit at each interior point.
The positive kernel of mass one contracts the boundary \(L^1\) norm.
The monomials add at most \(|p-q|/\ell\) to the first line of (14).

The analytic kernel may be differentiated on compact subdisks.
Its Euler derivative is \(2z\zeta/(\zeta-z)^2\), so the reflected contribution after division by \(\ell\) has mean modulus at most \(L_0/(\ell\sinh(1/\ell))\le L_0\).
For an inner factor \(I\) the circle of radius \((1-\lambda)/2\) gives
\[
  \left|\frac{\theta I}{\ell I}\right|
  \le \frac{2\lambda}{\ell(1-\lambda)|I|}\le \frac2{|I|}.
\]
Concavity on the reflected contribution and the two inner log bounds give the second line of (14).
In (15) the initial monomial contributes \(-e/\ell\).
A nonzero pole of a logarithmic derivative is at most simple even at a repeated root.
Shared poles may cancel, and zeros or poles on the smaller circle have depth zero and integrable logarithms.
The pole loss is at most \(\rho(u)+\rho(v)\) for \(R_{u,v}\).
When \(|p-q|\ge\ell/2\), the constant term has modulus at least \(1/2\), so (15) controls the negative log as claimed.

For \(2k>\ell\), replacing \(\log g_i\) by \(g_i-1\) in the germ costs order at least \(2k\), unchanged by the Euler derivative.
At every index \(j<\ell\) the corresponding coefficients of \(f_1-f_0\) and \(f_2-f_0\) are \(\beta_j u_1,\beta_j u_2\).
They cancel in the alternating combination.
The coefficient at \(\ell\) is the determinant in (12) divided by \(\prod B(x_i)\), by subtracting the first evaluation row from the other two.
Division by \(f_0(0)=1\) and multiplication by \(\ell/\ell\) preserve it.
Independence of \(B,D,L\) makes it nonzero almost everywhere.
The mean of each comparison cost \(L_0\) is at most \(2H\), and (7) for \(B,D\) bounds the positive logs of \(u_i\).
The poles of \(Z\) cost at most \(\sum_i m_y(f_i)\), since all three constant terms are one.
Equation (15) now charges just one for the order, proving (12) uniformly even as \(k/\ell\to1\).

At \(2k=\ell\) the quadratic logarithm terms would add \(u_1u_2(u_1-u_2)/2\) to the normalized determinant in \([y^\ell]Z\).
The proof correctly excludes equality from this step.

### Elimination and recovery when the minor vanishes

For \(2k\le\ell\) the singular restriction to \(W_y\) has rank one, since the kernel in \(V_y\) is only the line \(KP\).
Hence \(W_y\) has orders \(q,\ell\) with \(q=0\) or \(k\).
The last vector in (10) for this plane is exactly \(P\), normalized by its initial coefficient.
The operator \(\mathcal L_P\) annihilates this line and multiplies the initial coefficient of a vector of order \(j<\ell\) by \(j/\ell-1\ne0\).
Using the basis dual to the three pivot functionals shows that \(E\) specializes into \(\langle B,D\rangle\).

The comparison giving (18) uses \(F(x,\cdot)/B(x)\), of order zero and initial coefficient one, against \(P\), of order \(\ell\).
Division by \(B(x)\) leaves the derivative difference unchanged, with constant term \(-1\).
The boundary cost has mean at most \(H+\mathbb E|\log|P/A||\).
This avoids needing a small mean of \(|\log|B||\).
In (19) the other polynomial \(A\) has order at most \(\ell\) and \(\rho(A)=m(A)\).
The derivative estimate therefore costs \(O(S)\) in (18), while direct comparison of log moduli costs \(O(H+S)\) in (19).

If \(A\notin KP\), the coefficient at \(q\) in \(A\) is one, so \(A-\Phi\) is killed and \(a=0,c=1\).
Otherwise \(A=P\), all rows before \(n\) disappear, and \(C\) has order \(q\).
Here \(c=[y^q]C\) is nonzero and the selected determinant for \(A,C\) at \(q,\ell\) is \(-c\).
Thus (8) controls the average of \(\big|\log|\sigma c|\big|\) without bounding the coefficient on \(P\) in the complex basis.
In both cases the rows killed are exactly those with coefficients at \(0,k\) both zero.
This identifies \(a\) as the first order of \(W_x\), even if \(B\) starts later.

As a check, permute the powers \(0,k,\ell\) among the rows \(1,x^n,x^N\), with one nonzero entry per row and first entry normalized to one.
The minor is invertible exactly when the last row carries \(\ell\).
In the other four permutations the row carrying \(\ell\) vanishes after elimination, and the other of the first two rows survives with its coefficient multiplied by \(q/\ell-1\).
For \(y^\ell+c x^ny^k+x^N\) this gives \(a=n\) although \(B=x^N\).
The magnitude of this multiplier is at least \(1/2\) throughout the separated range, with equality possible at \(2k=\ell\).

For general coefficients the same lower bound applies at zero to \(R_{\Phi,P}\).
The two comparisons \(\Phi,P\) and \(\Phi,A\) in (14) have mean costs \(O(S)\) by (16) and the triangle inequality.
Using \(e=c\Phi R_{\Phi,P}\) gives (21).
Since \(m_\lambda(A)\ge-\operatorname{ord}_0(A)/\ell\ge-1\), the signed mean of \(\log|e(\lambda y)|\) is at least \(-1-O(S)\).

Write a subscript \(\lambda\) for dilation in \(y\) only.
Outside the exceptional zeros and poles, \(u=E_\lambda/e_\lambda\) starts with \(x^a\) and belongs to \(W_x\).
Its log mean is nonnegative, and its average is \(O(S)\) by monotonicity of the polynomial log mean for \(F\), (18) and the signed bound for \(e_\lambda\).
The identity
\[
 \frac{u}{B}=\frac{F_\lambda}{B A_\lambda}\,W_\lambda\,\frac{A_\lambda}{e_\lambda}
\]
first supplies the \(O(H+S)\) hypothesis of (5).
Both basis vectors of \(W_x\) satisfy (10), so (6) improves the bound to \(O(S)\).
Reversing the identity then yields (22) without assuming it in advance.

For almost every \(x\)-triple, the successive initial coefficient of the evaluation determinant in the three \(y\)-variables is \(\lambda^{k+\ell}\Delta_x\).
Earlier columns are in the span already selected, and the final nonzero determinant witnesses completion at every stage.
Subtracting the three \(\log|B(x_i)|\) before taking positive parts leaves the cost
\((k+\ell)/\ell+3m_\lambda(A)^+\) plus the integrated positive log of the normalized determinant.
Here \(m_\lambda(A)^+\le m(A)\), and each of the nine entries has the marginal bound (22).
This completes (12).

### The final height and the tuple limit

Now (10) applies to all of \(V_x\) with \(J=B\).
The slice \(F/A\) starts with one, has mean measure at most \(M\), and gives exactly \(H\) in the absolute log hypothesis of (5).
Thus \(H\le C(1+M+\log(2+H))\).
All uses of the estimates have bounded length and at most three basis vectors.
Taking the linear majorant of the logarithm with slope below \(1/(2C)\) gives \(H\ll1+M\).
The archimedean contribution to \(T(F,AB)\) is at most \(M-D_f+H\), while the finite one is at most \(2D_f\) because \(C_{\mathfrak p}\ge1\).
This gives \(T(F,AB)\le2M+H\) for the original pair.

On each finite projected support with zero adjoined, the leading nonzero difference dominates the lower powers of \(t\).
Thus the specialized exponents are nonnegative, the two initial slices and their normalization are preserved, and all relevant coefficient maxima and ranks survive.
A nontrivial character has a nonzero frequency eventually in at least one of the two independent circle parameters.
Uniform approximation by trigonometric polynomials gives convergence for continuous lower truncations.
At each fixed embedding the surviving coefficients and fixed term counts give uniform integrability for \(F,A,B\), and \(F\) alone bounds the lower tail of the log maximum.
The identity \(2\max(a,b)-a-b=|a-b|\) for the two real logarithms gives convergence of \(H\).
The truncation constants can depend on this input since only the absolute estimate (1) passes to the limit.

### Support, necessity of factor removal and both ranks

With \(M\le1\), (1) gives an absolute cap \(H_*\) on the joint height.
C904 v284 applies before any cancellation and gives \(FV=ABU\) over \(K\) with total term count at most \(N_*\).
The lexicographic minima add because the two initial coefficient polynomials multiply in a domain.
Moving Laurent units therefore gives precisely \(A=a_f g A_Q\) and \(B=a_g f B_Q\).
Each pure prime remains prime in the larger Laurent ring by taking the quotient and adjoining the other variables and inverses.
Hence \(Q\) is coprime to \(A_QB_Q\), and \(QV=a_fa_gA_QB_QU\) forces \(A_QB_Q\mid V\), with full multiplicities.
A Laurent unit multiplying \(Q\) only translates the support and rescales the coefficients.

Multiplication by nonzero separate factors is injective on the two spans in a rank decomposition, so deletion preserves rank.
Write \(Q=p(X)^{\mathsf T}r(Y)\) with both lists independent.
The determinant of three evaluations of each list is nonzero as a Laurent polynomial because one coefficient is a nonzero minor.
Multiplying by the required slice values and one nonzero coefficient polynomial of \(V\) at each point still gives a nonzero Laurent polynomial.
Since \(K\) is infinite, each grid can be chosen over \(K^\times\).
If \(P_0,R_0\) have rows \(p(\xi_i)^{\mathsf T},r(\eta_j)^{\mathsf T}\), then \(W_0=P_0R_0^{\mathsf T}\) is invertible.
In particular no condition on the individual grid values \(V(\xi_i,\eta_j)\) is needed.

Divisibility gives the two nonzero Laurent multipliers over \(K\).
In each scaled slice the denominator cancels against the single specialized identity, leaving a scalar times one specialization of \(U\) and two of \(V\).
This costs at most \(N_*^3\) terms for either group.
The interpolation formula follows from \(R_0^{\mathsf T}W_0^{-1}P_0=I\).
Its nine products cost at most \(9N_*^6\) terms after collecting, with no bound needed on the separate multiplier heights.

In the example \((1-x)^j(1-xy)^2\), cancellation of the first factor leaves the independent columns \(1,-2x,x^2\).
The finite maxima are one and Jensen gives zero mean for both binomials.
For a nonzero Laurent multiple with \(s\le j\) distinct \(x\)-exponents, the first \(s\) Euler derivatives starting at order zero vanish at \(x=1\).
The Vandermonde system over \(K(y)\) is nonsingular even for negative distinct exponents.
This rules out a uniform support bound with the pure factors retained.

For the gap, enlarge the field to contain the geometric factorization.
Rank is invariant by minors and the height is invariant by the place count above.
Coordinate widths add, so a factor with at least two projected exponents in each group cannot be lost in removing the pure factors.
This is the mixed condition up to Laurent units in v292.
The nonbinomial condition is also preserved.
The finite maxima multiply by reduction after scaling to unit maxima, and the log integrals add.
Successive Jensen bounds at a fixed extreme coefficient and the product formula give nonnegativity, so \(\mathfrak m(Q)\le M\).

For \(M\le1\) use the rank-three count just checked or apply v289 (1) in rank two to \(Q\), which has no nonunit factor in either group alone.
One integer
\[
 s=\left\lceil\max\{9N_*^6,\exp(\exp(2C_2))\}\right\rceil
\]
works in both cases, with \(C_2\) the absolute constant in v289.
The separate factors meet v292 (1) with this fixed \(s\), regardless of the field degree or their own supports.
Thus \(c=\min\{1,c(s)\}>0\) also handles \(M>1\).
Neither rank argument constructs the required mixed factor from an arbitrary univariate polynomial of small positive total logarithmic Mahler measure.
The unrestricted Lehmer problem remains outside this finding.

### Input evidence and source scope

I checked the selected proved decisions and the relevant reasoning for [C904 v275](../../claims/Yin_C_G0904_v275.md#decision-valuation-layers-of-exchanged-denominators), [C904 v276](../../claims/Yin_C_G0904_v276.md#decision-sparse-valuation-and-height-limits), [C904 v279](../../claims/Yin_C_G0904_v279.md#decision-height-from-conjugate-equations), [C904 v284](../../claims/Yin_C_G0904_v284.md#decision-first-independent-rows), [C904 v289](../../claims/Yin_C_G0904_v289.md#decision-two-dimensional-coefficient-spaces),
[C904 v292](../../claims/Yin_C_G0904_v292.md#decision-separate-multipliers), [C917 v5](../../claims/Yin_C_G0917_v5.md#decision-linear-first-coefficient), [C917 v86](../../claims/Yin_C_G0917_v86.md#decision-reflected-least-squares) and [C917 v100](../../claims/Yin_C_G0917_v100.md#decision-sparse-complex-equation).
Through the last prose newline, the mathematical body of C904 v284 matches the digest in R2221, v289 matches both R2227 and R2228, and v292 matches R2231.
In v284 the common shifts and triangular row transformation yield a relation on the original columns over the same field, with no coprimality assumption.
In v289 one needs coprimality of the two original pairs when lifting, which follows from removal of the pure factors.
In v292 the separate losses are relative to \(1+m_n\), where \(m_n\) is the height of the lifted mixed part on the extracted fixed support.
Division by \(1+m_n\) still contradicts the positive lower bound there, so no uniform bound on the lifted coefficient heights enters the implication.
These uses rely on the fixed results at their reviewed scope.
I did not recursively re-audit all their antecedents.

The present body digests of C904 v276 and C917 v86 and v100 differ from the earlier review digests.
I checked the current sublevel and factorization arguments, boundary-factor limit and derivative estimates directly.
The earlier findings are used only for the matching reasoning at those interfaces.

I found the external input evidence sufficient.
I used the local inspections for the BGH21 valuation convention, Hay59 centered formula (1.2), ABR01 disk kernel and Hun74 content lemma at the passages below.
The centered formula settles the signs despite the display issue documented in the Hay59 source unit.
For attribution, the fixed one-circle limits for \(A,B\) after clearing Laurent powers are instances of Boyd–Lawton as recorded in IL13, Theorem 1.1.
In more than one variable the least norm of a nonzero frequency relation tends to infinity by eventual separation of every fixed finite box.
IL13, Theorem 1.2(i), treats a fixed list under one-circle specialization.
The two-circle limit here follows directly from the character and tail estimates above.
This comparison adds no premise.
I did not re-audit the original external proofs or undertake formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and scope](../../claims/Yin_C_G0904_v293.md#origin) | Mathematical purpose of estimating the pair and the separate multipliers. No reliance on the motivational links. |
| [Finding](#finding) | [Theorem](../../claims/Yin_C_G0904_v293.md#statement) | All hypotheses, lexicographic normalization, heights, support, field and absolute uniformity in (1)–(2). |
| [Finding](#finding) | [Slice measures](../../claims/Yin_C_G0904_v293.md#accounting) | Nonzero slices, zero sets, product formula, both signs in (3) and the definition of S. |
| [Finding](#finding) | [Successive coefficients](../../claims/Yin_C_G0904_v293.md#comparison) | First difference for unequal degrees, induction in (5), signed means and (6). |
| [Finding](#finding) | [Triangular bases](../../claims/Yin_C_G0904_v293.md#frames) | Prefix ranks, the algebraic determinant, finite costs and independent selections at infinity in (7)–(10). |
| [Finding](#finding) | [Rows and columns](../../claims/Yin_C_G0904_v293.md#pivots) | Both orders and both comparisons in (11), nonvanishing in (12), split into cases and (13). |
| [Finding](#finding) | [Invertible minor](../../claims/Yin_C_G0904_v293.md#invertible) | Initial coefficients in the completed basis, use of (5) without a bound on the last vector and the determinant identity. |
| [Finding](#finding) | [Logarithmic derivatives](../../claims/Yin_C_G0904_v293.md#dilation) | Both lines of (14), all initial monomials, pole depths, boundary zeros and the separated lower estimate via (15). |
| [Finding](#finding) | [Nearby orders](../../claims/Yin_C_G0904_v293.md#cluster) | Strict cutoff, germ expansion, alternating coefficient, pole cost and Jensen at order \(\ell\). |
| [Finding](#finding) | [Separated orders](../../claims/Yin_C_G0904_v293.md#elimination) | Kernel line, basis and operator in (16)–(17), normalization by B and the two different bounds (18)–(19). |
| [Finding](#finding) | [Surviving row](../../claims/Yin_C_G0904_v293.md#survivor) | Both cases in (20), identification of the first order of the column plane and the absolute and signed estimates from (21). |
| [Finding](#finding) | [Determinant recovery](../../claims/Yin_C_G0904_v293.md#recovery) | Application of (5)–(6) to the normalized image, (22), dilation penalty, (12) and the high-order example. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G0904_v293.md#conclusion) | Full basis, absorption of the logarithm and the original pair at finite and infinite places. |
| [Finding](#finding) | [Two tuples](../../claims/Yin_C_G0904_v293.md#tuples) | Orders and rank, unchanged finite terms, weak convergence, uniform integrability at fixed input and convergence of H. |
| [Finding](#finding) | [Separate multipliers](../../claims/Yin_C_G0904_v293.md#multipliers) | Unreduced presentation, multiplicities, rank, simultaneous nonvanishing, interpolation and the nine-product bound over K. |
| [Finding](#finding) | [Necessity of deletion](../../claims/Yin_C_G0904_v293.md#limits) | Rank and height of the example and the Euler derivative obstruction for every Laurent multiple. |
| [Finding](#finding) | [Lower bound](../../claims/Yin_C_G0904_v293.md#gap) | Field extension, survival of the mixed nonbinomial factor, the separate rank bounds, choice of a common term cap and limits of the implication. |
| [Finding](#finding) | [C904 v275 local weights](../../claims/Yin_C_G0904_v275.md#layers) | Only (16), the local embedding count, ideal norm and product formula extended to quotients. |
| [Finding](#finding) | [C904 v276 logarithms](../../claims/Yin_C_G0904_v276.md#sublevel) | Complex-coefficient induction (5), null sets and integrated uniform lower tails at a fixed term bound. |
| [Finding](#finding) | [C904 v276 factorization](../../claims/Yin_C_G0904_v276.md#calibration) | Only the content argument, iteration in the variables starting over a field and localization. |
| [Finding](#finding) | [C904 v279 heights](../../claims/Yin_C_G0904_v279.md#statement) | Only the conventions in (1), common scalar cancellation and extension invariance. |
| [Finding](#finding) | [C917 v5 first inequality](../../claims/Yin_C_G0917_v5.md#coefficient) | Equal-degree hypotheses, first bound of (1), reflected coefficient sums and the factor two. |
| [Finding](#finding) | [C917 v86 boundary factors](../../claims/Yin_C_G0917_v86.md#outer) | Only the damped linear-factor argument for Poisson reproduction at circle zeros and poles. |
| [Finding](#finding) | [C917 v100 smaller circle](../../claims/Yin_C_G0917_v100.md#dilation) | Method in (4), analytic kernel derivative and inner factors. The variant with initial monomials is checked here. |
| [Finding](#finding) | [C904 v284 short pair](../../claims/Yin_C_G0904_v284.md#statement) | Definition (1) and the same-field presentation (2)–(3) before cancellation with a uniform term cap. |
| [Finding](#finding) | [C904 v284 selected rows](../../claims/Yin_C_G0904_v284.md#rows) | Prefix selection and analytic division in the proof of the pair bound. |
| [Finding](#finding) | [C904 v284 shifts](../../claims/Yin_C_G0904_v284.md#translates) | One averaged mass, determinant contradiction and a nonzero relation over the given field. |
| [Finding](#finding) | [C904 v284 lifting](../../claims/Yin_C_G0904_v284.md#lifting) | Character approximation and lifting a component of the relation without increasing the count. |
| [Finding](#finding) | [C904 v284 factors](../../claims/Yin_C_G0904_v284.md#lists) | Common polynomial factor identity, multiplicativity at finite places and nonnegativity. |
| [Finding](#finding) | [C904 v289 rank two](../../claims/Yin_C_G0904_v289.md#statement) | Exactly (1), both groups arbitrary, rank and pure-factor hypotheses and bound at height at most one. |
| [Finding](#finding) | [C904 v289 changes at infinity](../../claims/Yin_C_G0904_v289.md#minor) | Full square minor for one common set of translates in the rank-two input. |
| [Finding](#finding) | [C904 v289 difference](../../claims/Yin_C_G0904_v289.md#difference) | The first-coefficient estimate and its extension to different degrees in that input. |
| [Finding](#finding) | [C904 v289 nonzero corner](../../claims/Yin_C_G0904_v289.md#corner) | Normalized rank-one remainder, joint heights and finite costs. |
| [Finding](#finding) | [C904 v289 zero corner](../../claims/Yin_C_G0904_v289.md#zero) | Two ratios, signs of the means and the two comparison inequalities. |
| [Finding](#finding) | [C904 v289 centers](../../claims/Yin_C_G0904_v289.md#centers) | Choice of translations, inclusion and exclusion and the finite coefficients before translation. |
| [Finding](#finding) | [C904 v289 separate lifting](../../claims/Yin_C_G0904_v289.md#many) | Rank preservation, projection and lifting, coprimality upstairs and absolute term count. |
| [Finding](#finding) | [C904 v292 gap](../../claims/Yin_C_G0904_v292.md#statement) | Mixed geometric factor definition and (1) for one fixed support cap with unrestricted separate multipliers. |
| [Finding](#finding) | [C904 v292 conventions](../../claims/Yin_C_G0904_v292.md#heights) | Height, fields, widths and geometric factors up to units. |
| [Finding](#finding) | [C904 v292 two lattices](../../claims/Yin_C_G0904_v292.md#lift) | Fixed support extraction and preservation of the needed mixed multiplicities. |
| [Finding](#finding) | [C904 v292 lists](../../claims/Yin_C_G0904_v292.md#rows) | Coprimality before substitution and divisibility afterwards. |
| [Finding](#finding) | [C904 v292 transfer](../../claims/Yin_C_G0904_v292.md#transfer) | Fixed-box comparison, powers of the entries and order of limits in the list estimate. |
| [Finding](#finding) | [C904 v292 upper estimate](../../claims/Yin_C_G0904_v292.md#points) | Common-factor removal and the limit in the evaluation parameter at fixed index. |
| [Finding](#finding) | [C904 v292 lower estimate](../../claims/Yin_C_G0904_v292.md#box) | Separation, relative independence on the enlarged box and the two relative errors. |
| [Finding](#finding) | [C904 v292 contradiction](../../claims/Yin_C_G0904_v292.md#conclusion) | Relative errors suffice for a fixed positive gap at each fixed term bound. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | arXiv:2108.09857v5, pp. 2–4, integer ideal order, ramification and absolute prime norm only. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I, Section 1.2, pp. 1–4, centered (1.2), multiplicities and zeros on the circle. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Retained author edition, pp. 12–15, (1.15)–(1.16), 1.17, 1.20 and 1.21 for the positive disk kernel, mass and continuous reproduction. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | III.6.11, pp. 162–163, content of primitive products as used in v276. |
| [Finding](#finding) | [IL13](../literature/IL13/readme.md#specialization) | Theorems 1.1 and 1.2(i), pp. 759–760, for comparison with the fixed one-circle specializations only. |
| [Finding](#finding) | [R2203](Yin_R_G2203_v1.md#finding) | C904 v275 (16), local degrees and the normalization of the finite sum. |
| [Finding](#finding) | [R2209](Yin_R_G2209_v1.md#finding) | C904 v276 (5), translated difference and the fixed-term lower tail. |
| [Finding](#finding) | [R2210](Yin_R_G2210_v1.md#finding) | C904 v276 place weights, complex-coefficient induction and scope of the separate specialization attribution. |
| [Finding](#finding) | [R2213](Yin_R_G2213_v1.md#finding) | C904 v279 (1), signed ideal valuations and scalar and field invariance. |
| [Finding](#finding) | [R2214](Yin_R_G2214_v1.md#finding) | C904 v279 embedding count and relative ramification and residue weights. |
| [Finding](#finding) | [R1162](Yin_R_G1162_v1.md#finding) | C917 v5 first coefficient bound, Fourier conventions including circle roots and Fejér weights. |
| [Finding](#finding) | [R1626](Yin_R_G1626_v1.md#finding) | C917 v86 radial domination and the centered and Poisson formulas only. |
| [Finding](#finding) | [R1661](Yin_R_G1661_v1.md#finding) | C917 v100 derivative scaling, separate inner terms and pole losses on the smaller circle. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | C904 v284 heights, common shifts, determinant, short pair over K, lifting and common factors. |
| [Finding](#finding) | [R2227](Yin_R_G2227_v1.md#finding) | C904 v289 (1), both corners, changes at infinity, factor removal and separate lifting. |
| [Finding](#finding) | [R2228](Yin_R_G2228_v1.md#finding) | C904 v289 (1), original minor, local costs, distinct specialization sets and coprimality before substitution. |
| [Finding](#finding) | [R2231](Yin_R_G2231_v1.md#finding) | C904 v292 (1), mixed factors, relative losses and uniformity for a fixed number of terms. |
