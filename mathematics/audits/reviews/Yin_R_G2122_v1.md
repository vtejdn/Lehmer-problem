---
author: Yin
---

# Independent review of the single-frequency transition in C933 v107

## Finding

At 2026-12-26T05:30 UTC I found the full [C933 v107 statement](../../claims/Yin_C_G0933_v107.md#statement) and argument supported, including the finite-length lower bound, the sufficient test for (1) and (2), and the finite comparison.
I found no unresolved mathematical step at this scope.
The test still requires the separate condition \(\sigma/\mu\to1\) for (3).

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context with no role in developing or repairing the proof.
I received the fixed path and digest, review questions, allocation, startup facts and original Task objective.
I verified working-file SHA-256 `421EDBFADD238602A7ADE4F4C1B9BCE172EC64DE7430DB80A12AC2ED5814BF88` for all 21,886 bytes, lines 1–400, before any assessment append.
I first examined the candidate and the relevant mathematical passages of its inputs, treating review references embedded in C917 v192's provenance as pointers only.
I formed my findings before opening prior decisions or project reviews, then compared the applicable selections, findings, bindings and source evidence.
I used no development dialogue, author defense or L472.
This intermediate review makes no Claim or Task decision and includes no proof-assistant verification.

### The two normalizations and the order of limits

Write \(F_n(t)=e^{-nt}Z_n(t)\).
For a single site its factor is the characteristic function of the difference of two independent Poisson variables of mean \(t/2\), since \(1-\cos(2\pi x)=2\sin^2(\pi x)\).
The series has absolute coefficient sum one.
Integration selects zero in the full remainder lattice, including when \(P\) is reducible.
Two zero residues concatenate to zero after multiplying the second by the appropriate power of \(X\).
Thus \(F_{n+r}\ge F_nF_r\), and the probability \(F_n\) is at least the probability \(e^{-nt}\) of all zero draws.
Dividing a length into fixed blocks and a bounded remainder proves that \(-n^{-1}\log F_n\) tends to its infimum \(\Psi=t-p(t)\in[0,t]\).

For \(n\ge d\), \(W_n=\sum_{j<n}v_jv_j^{\mathsf T}\ge I\).
The ellipsoid \(x^{\mathsf T}W_nx\le1/16\) lies in a ball of radius \(1/4\), projects injectively and has exponent cost at most \(t\pi^2/8\).
Its volume is a positive constant depending on \(d\) times \((\det W_n)^{-1/2}\).
I checked v66 (13) for this use.
The full Taylor map \(J\) below the respective root multiplicities \(r_\beta\) is invertible since vanishing of every such coefficient forces divisibility by \(P\).
The order \(h\) row on the remainder columns agrees with that on the original powers and has squared norm at most \(n^{2h+1}\max(1,|\beta|)^{2n}\).
Orthogonalizing the rows gives
\[
 |\det J|^2\det W_n\le n^{\sum_\beta r_\beta^2}e^{2n\mu}.
\]
It follows that \(\Psi\le\mu\) by first taking \(n\to\infty\) with \(P,t\) fixed.
Neither this estimate nor the subadditivity argument needs v90's fixed bound on exterior multiplicity.

The finite negative logarithms per site are nondecreasing and concave in \(t\) by nonnegativity of the cost and log convexity of its Laplace integral.
These properties pass to the limit.
The chord from zero to \(\mu\), followed by monotonicity, gives for every \(t>0\) and \(n\ge1\)
\[
 -n^{-1}\log F_n(t)\ge\Psi(P,t)
 \ge\big(1-p(\mu)/\mu\big)\min(t,\mu).
\]
The ratio for the limit attains its infimum at \(\mu\).
Only the lower estimate transfers to every length.

### Monotonicity and the determinant

At nonnegative fields the constant coefficient expansion gives nonnegative cosine means.
Twice the covariance is the expectation of the product of two differences of the observables on independent copies.
The map \((x,y)\mapsto(x+y,x-y)\) is onto by halving on the torus, so it preserves product Haar probability.
Each difference becomes \(-2s_k(x)s_k(y)\) at its own index \(k\).
The density before normalization becomes \(\exp(2\sum_i t_i c_i(x)c_i(y))\).
Expansion against the product of differences gives four times a sum of squares of real integrals with nonnegative coefficients.
The exponential series converges absolutely and uniformly at fixed finite fields.
This proves the required entrywise covariance sign even for unequal fields.
Differentiation under the finite integral identifies each field derivative of a mean with the corresponding covariance, bounded above by one by Cauchy–Schwarz.

The transpose of multiplication by \(X\) is surjective on the torus since its determinant is nonzero by \(P(0)\ne0\).
Shifting the old interval one site therefore preserves its joint law before inserting the left field.
This gives nondecreasing finite means at fixed lag and hence the limits \(m_l(t)\).
Inserting on the right increases the lag by one and the mean by at most \(t\), giving (4).
Integrating the last field from zero to \(t\) costs at most \(t m_0(t)\) in \(\log Z_n-\log Z_{n-1}\).
Telescoping proves \(p(t)\le t m_0(t)\).
Failure of \(p(\mu)=o(\mu)\) would thus give a fixed \(0<c<1\) along a subsequence with \(m_l(t)\ge c\) for all lags and \(t\ge\mu\).
Both distribution hypotheses survive this restriction by extending exceptional sets by the empty set.

On the complexified past, applying the factors for all other reciprocal roots kills those components and acts invertibly on the chosen one.
The remaining polynomial is determined by its values on the nonnegative integers.
Conjugate pairing therefore gives the stated real coordinates, with the shift on evaluations having determinant of modulus \(\prod_\beta|\beta|^{-b_\beta}=e^{-\sigma}\).
There is no quantitative separation requirement.
Exponential decay at each fixed input gives a finite \(H\), and independence makes it positive definite.
The rank-one identity \(THT^{\mathsf T}=H-f_0 f_0^{\mathsf T}\) yields \(f_0^{\mathsf T}H^{-1}f_0=1-e^{-2\sigma}\).
For \(H_l=T^lH(T^l)^{\mathsf T}\le H\), inversion reverses the order, so
\[
 f_l^{\mathsf T}H^{-1}f_l\le f_l^{\mathsf T}H_l^{-1}f_l
 =1-e^{-2\sigma}\le2\mu .
\]

Consequently \(G\ge ctH\) gives \(q_l\le2/c\) on the proposed interval.
Reindexing the shifted series leaves \(t\sum_l d_l f_l f_l^{\mathsf T}\) with \(d_0=m_0\) and \(0\le d_l\le t\) for \(l\ge1\).
After conjugation by \(G^{-1/2}\), the first term has norm at most \(2t/c\), while the remainder is bounded above by \(t^2G^{-1/2}HG^{-1/2}\le(t/c)I\).
The conjugated difference has trace \(t\sum_l d_l q_l\), and its complement has determinant \(e^{-2\sigma}\).
Applying \(-\log(1-x)\le x/(1-3t/c)\) to the eigenvalues \(0\le x\le3t/c<1\) of the difference for sufficiently small \(\mu\) gives (5) with no dimension factor.

### The shift and the common field

For fixed \(n>j\), the reversed list extends in the forward index \(k\) by the same polynomial formula for \(a_{n-1-k}\).
Each term is \(\beta^k\) times a polynomial of degree below the multiplicity in \(P\), hence is annihilated by the monic recurrence.
The extension is real and supplies the first \(d\) values even when \(n<d\).
Dividing them by \(2\pi\) gives \(z\) with \(2\pi v_k^{\mathsf T}z=a_{n-1-k}\) on the interval.
At fixed \(n,z\) the translated character expansion remains absolutely convergent and the zero coefficient is unchanged.
Reflection makes the unshifted mean real.
Translation by \(\mathrm i z\) gives the observable factor \(e^{-a_j}\), and taking absolute values in the remaining exponential gives fields \(t\cosh a_l\).

Changing fields off \(B\) first keeps every field at most \(t'=(1+\eta)t\) in this step.
Each derivative of the finite log integral is then bounded by the corresponding limiting \(m_l(t')\).
For \(B\) the bound one suffices.
Since \(\sum_l(\cosh a_l-1)<\infty\) for a square summable sequence and \(m_j(t)\ge c\), passage to the length limit at fixed lag gives (6).
This step requires no convergence uniform in the lag.

For \(a_l=f_l^{\mathsf T}G^{-1}f_j\), contraction with \(G\) gives \(t\sum_l m_l a_l^2=a_j=q_j\).
Thus \(t\sum_l a_l^2\le2/c^2\) and \(|a_l|\le\sqrt{q_lq_j}\le2/c\).
Taylor's remainder on this bounded range is \(O_c(a_l^4)\), and \(a_l^2\le2\eta\) off \(B\).
The quadratic contribution with means at \(t\) costs at most \(q_j/2\), giving the sign and factor in (7).
On \(B\) the bound \(\cosh a_l-1\le C_c a_l^2\) gives \(|B|\le C'_c/(\eta\mu)\).
For every set \(E\), normalization gives \(t\sum_{l\in E}a_l^2\le(2/c^2)D_P(E)\), also trivially for the zero vector.
At \(\eta=1/k\) hypothesis (1) applies with fixed \(K=C'_c k\).
Successively later tails give a single \(\eta_P\downarrow0\) controlling \(B\) uniformly in both \(t\) and \(j\).

Each monotone mean is measurable.
In the integral of \(D_l(\mu x)\) the positive term changes to \((1+\eta)^{-1}\int_{1+\eta}^{b(1+\eta)}m_l(\mu y)\,dy\).
After subtraction the excess is at most \(b\eta\).
The \(\lambda_P\)-average commutes with integration by bounded probability tails.
One \(t\in[\mu,b\mu]\) therefore works with
\[
 \lambda_P\{l:D_l(t)>\sqrt\eta\}\le b\sqrt\eta/(b-1).
\]
This choice precedes the choice of lag.
Hypothesis (2) bounds the mass of that same set \(U\) for all normalized sequences, even those depending on \(t,j\).
The term \(t\sum_l a_l^2D_l(t)\) is at most \((2/c^2)(\sqrt\eta+D_P(U))=o(1)\).
This proves (8) simultaneously for every \(j\).

The increments sum to at most one, so the uniform error stays \(o(1)\).
Keeping \(y=m_0\) separate and using right endpoints for the decreasing function \(-\log u\) gives
\[
 \tfrac12\sum_l d_l q_l
 \le -y\log y+\int_y^1-\log u\,du+o(1)=1-y+o(1).
\]
No equality of the limiting mean with one is required.
By (5), \(\limsup\sigma/\mu\le(1+c/4)(1-c)=1-3c/4-c^2/4<1\), contradicting the hypothesis.

### The explicit test

Cubing the proposed quadratic on its support makes each cutoff and its first two derivatives vanish at both endpoints.
The \(C^2\) bounds for \(w(x)e^{-hx}\) are uniform for \(0\le h\le4\gamma_+\), including on the negative part of the second support.
There are \(O(L)\) nonzero second differences of size \(O(L^{-2})\).
Dividing by \(|1-e^{2\pi\mathrm i\theta}|^2\) away from zero and using the direct \(O(L)\) bound near zero gives (10).
The diagonal under \(w_0\) is bounded below by a fixed multiple of \(L\) on the scaled interval \([1/2,1]\).
On either side of any selected angle the \(k\)-th distance is at least \(kR/L\), up to a half turn, for the scaled minimum spacing \(R\).
The off-diagonal row sum is \(O(L/R^2)=o(L)\).
Symmetry and \(2|u_i u_j|\le |u_i|^2+|u_j|^2\) give the first part of (9).

In \(a_l^2\) the conjugation permutation supplies \(s\) ordered pairs at frequency zero, including any fixed real indices.
Their joint modulus is at most \(\sum_i|u_i|^2\) for \(l\ge0\) by Cauchy–Schwarz.
For the remaining ordered pairs the squared norm with \(w_1\) uses differences of pair sums and the sum of four depths.
Each distance shell of width \(1/L\) is covered by at most two arcs of that length, with bounded occupancy counting repetitions.
Thus (10) gives absolute row sums \(O(L)\).
The squared coefficient norm is bounded by \((\sum_i|u_i|^2)^2\).
Combining the two contributions by the squared triangle bound proves the unweighted fourth moment estimate on the first block.

With \(N=\lfloor L\rfloor\), translating the coefficients on block \(r\) and restoring the exponential weight costs at most the factor \(e^{\gamma_-N/L}e^{-3\gamma_- rN/L}\).
Its sum is uniformly bounded since \(N/L\to1\).
For \(\|a\|_2=1\) the lower bound in (9) gives \(\sum_i|u_i|^2\le1/(c_1 L)\), so the weighted fourth moment is \(O(1/L)\).
Cauchy–Schwarz therefore bounds \(D_P(B)\) by a constant times \(\sqrt{L^{-1}\sum_{l\in B}e^{-\gamma_-l/L}}\).
The common geometric law has masses \((1-e^{-\gamma_-/L})e^{-\gamma_-l/L}\), with \(L(1-e^{-\gamma_-/L})\to\gamma_->0\).
This gives (2) for arbitrary sets and the bound \(O(\sqrt{K/s})\) in (1).
The test concerns distinct selected roots and leaves \(\sigma/\mu=s^{-1}\sum_j\gamma_j\) to be checked separately.

### The finite comparison

The integral change of basis is unimodular.
From \(Xw=w\) one gets \(X^{a+bh}=X^a+bw\) by adding \(w\) at each step of size \(h\).
The columns are distinct even up to sign and \(V\) has full row rank for \(L\ge2\).
The orthogonal rows after centering are the class indicators and the row \(b-\bar b\), whose squared norm is \(hL(L^2-1)/12\).
Thus the projection diagonal is \(1/L+O(L^{-2})\) uniformly when \(h=L\).

Conditionally on \(\psi\), the tilt is \(AR\sum_a\cos(\theta_a+\arg D_L)\).
Integration gives \(I(AR)^h\) and the indicated conditional cosine mean with phase \(b\psi-\arg D_L\).
At \(R=0\) the conditional law is uniform.
The positive coefficients of the nonconstant terms make \(I\) strictly increasing on positive arguments.
The arc of Haar mass \(\delta/(2\pi L)\) with \(R\ge1-\delta/2\) thus makes the probability of \(R\le1-\delta\) exponentially small up to a factor \(O_\delta(L)\).
The same lower integral and the upper bound \(I(A)^h\), divided on the log scale by \(nt=hA\), give the asserted positive limit on sending \(\delta\) to zero after \(L\to\infty\).

The geometric sum gives \(R\le\pi/(L|\psi|)\) for \(0<|\psi|\le\pi\).
On any compact range \(\varepsilon\le L|\psi|\le C\) the limiting absolute sinc is uniformly below one.
Together these facts give \(L|\psi|\to0\) in the tilted probabilities.
Hence \(D_L\to1\) and \(\sup_{0\le b<L}|b\psi|\to0\) in probability.
The conditional means are bounded, so splitting at any fixed error threshold gives \(M_j=u(A)+o(1)\) uniformly despite the changing laws.

Put \(u=u(A)\).
Termwise differentiation gives \(I'(A)=(A/2)\sum_{k\ge0}(A/2)^{2k}/(k!(k+1)!)\), hence \(0<u\le1/4\).
Sandwiching \(G_*\) between \(t(u\pm o(1))VV^{\mathsf T}\) and inverting gives \(v_j^{\mathsf T}G_*^{-1}v_j=2/u+o(1)\) uniformly.
Since \(2/u+2\log u\) decreases on \((0,1)\), the limiting discrepancy is at least \(8-2\log4>5\).

For a fixed column \(j\) in class \(a\), put \(w_k=tM_k\) and \(r_k=v_k^{\mathsf T}G_*^{-1}v_j\).
The imaginary translation by \(\mathrm i G_*^{-1}v_j/(2\pi)\) realizes these shifts in the phases.
The \(a\)-coordinate of \(G_*G_*^{-1}v_j=v_j\) gives \(\sum_{k\equiv a}w_k r_k=1\) with indices modulo \(h\) in the finite window.
That class has weight \(W=Au+o(1)\).
Two applications of Cauchy–Schwarz give
\[
 1\le W\sum_{k\equiv a} w_k r_k^2
 \le W^{3/2}\Big(\sum_{k\equiv a}w_k r_k^4\Big)^{1/2}.
\]
Centering the change in the real exponent and using \(e^x\ge1+x\) bounds the log partition increase below by \(\sum_k w_k(\cosh r_k-1)\).
Its excess over the quadratic cost is at least \(W^{-3}/24\) for large \(L\).
The example rules out that finite extension of (8) from small projection diagonals alone.
All roots have modulus one, the root at one is repeated, and the length varies with the polynomial.

### Input and conclusion limits

I checked the cited mathematical steps directly and compared the selected earlier reviews at the interfaces below.
The earlier findings retain their original scope and supply no review of v107.
The square expansion begins at C917 v192's Rayleigh calculation and the sum and difference substitution is in its following duplication section.
Neither its irreducibility hypothesis nor its conditional estimate is needed for the direct covariance computation.
The recurrence and past coordinates from v85 apply without its quantitative root-count bound.
The GV14 note identifies the rotation method in arXiv:1309.2432v2, §2.1.1 through (3), pp. 6–7.
The proof uses no graph inequality to bound these characters.

I used local source evidence at statement and convention scope without re-auditing original source proofs.
The total logarithm counts multiplicities without division by degree.
For product integration Tao11 Theorem 1.7.15 applies to the nonnegative parts of bounded Borel integrands on finite products of tori with Haar probability and to the nonnegative probability sums.
The repeated order in the display of Theorem 1.7.21 is immaterial.
Tao11 Theorem 1.4.49 covers the bounded, pointwise convergent finite means on the fixed field interval for each \(P\).
The finite comparison uses the probability estimate above directly, without assuming almost everywhere convergence under a fixed law.

The earlier v90 transition assumes a fixed upper bound on the exterior count with multiplicity.
In v100 the error \(1/\log(2k)\) persists at \(k=1\), where the single-site factor is \(1-(p/2)(1-\cos(2\pi x))\).
Neither comparison proves the present transition in its new range.
The argument supplies no shrinking sequence, no verification of the hypotheses on all possible sequences and no arithmetic contradiction giving a degree-independent positive gap.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v107 statement](../../claims/Yin_C_G0933_v107.md#statement) | Full sequence, natural total measure, lattice, pressure, unrestricted elementary bounds, (3), finite lengths and the order of limits. |
| [Finding](#finding) | [Distribution](../../claims/Yin_C_G0933_v107.md#distribution) | Selected occurrences, real space, (1) and (2), subsequences, common law, separate mass hypothesis and reduction at the critical field. |
| [Finding](#finding) | [Cosine means](../../claims/Yin_C_G0933_v107.md#profile) | Positivity, all field derivatives, interval extensions, (4), pressure and contradiction subsequence. |
| [Finding](#finding) | [Past determinant](../../claims/Yin_C_G0933_v107.md#gram) | Independent modes, shift, inverse order, weighted increments, spectral bound, trace and (5). |
| [Finding](#finding) | [Translation](../../claims/Yin_C_G0933_v107.md#shift) | Reversal, character translation, field order, (6)–(8), exceptional sets and a single field for all lags. |
| [Finding](#finding) | [Summation](../../claims/Yin_C_G0933_v107.md#sum) | Endpoint contribution, integral direction, error control and strict contradiction. |
| [Finding](#finding) | [Angle test](../../claims/Yin_C_G0933_v107.md#test) | Entire test, (9)–(10), varying depths, omitted ordered pairs, both row estimates, integer blocks and common measure. |
| [Finding](#finding) | [Finite comparison](../../claims/Yin_C_G0933_v107.md#comparison) | Basis, projection, tilted law, concentration, uniform means, log integral, inverse comparison, fourth power and zero-measure scope. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0933_v107.md#scope) | Opening and closing comparisons, roles of the cited methods and arithmetic limitations. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original unrestricted objective and normalization only. |
| [Finding](#finding) | [C933 v90 elementary bounds](../../claims/Yin_C_G0933_v90.md#elementary) | Character integral, concatenation, infimum, ellipsoid, concavity and finite lower estimate without a multiplicity restriction. |
| [Finding](#finding) | [C933 v90 statement](../../claims/Yin_C_G0933_v90.md#statement) | Normalized integral and Theorem 1 with a fixed upper bound on the exterior count for comparison. |
| [Finding](#finding) | [C933 v85 modes](../../claims/Yin_C_G0933_v85.md#statement) | Formula (2), real structure and domain of the separate quantitative theorem. |
| [Finding](#finding) | [C933 v85 past](../../claims/Yin_C_G0933_v85.md#past) | Reciprocal shift, multiplicities and restricted subspaces at zero additional weight. |
| [Finding](#finding) | [C933 v85 torus](../../claims/Yin_C_G0933_v85.md#torus) | Monic real recurrence and initial coordinates for the translation. |
| [Finding](#finding) | [C917 v192 domain](../../claims/Yin_C_G0917_v192.md#statement) | Original polynomial restrictions and dual torus. |
| [Finding](#finding) | [C917 v192 characters](../../claims/Yin_C_G0917_v192.md#operator) | Cosine, sine and exponential normalization only. |
| [Finding](#finding) | [C917 v192 squares](../../claims/Yin_C_G0917_v192.md#rayleigh) | Two-copy integral of a product and the real square in (6). |
| [Finding](#finding) | [C917 v192 duplication](../../claims/Yin_C_G0917_v192.md#duplication) | Product Haar law, trigonometric signs and factors in (8)–(9). |
| [Finding](#finding) | [C917 v192 provenance](../../claims/Yin_C_G0917_v192.md#provenance) | Tok25 as motivation for the square calculation only. |
| [Finding](#finding) | [GV14 edition](../literature/GV14/readme.md#edition) | Recorded author manuscript version and page correspondence. |
| [Finding](#finding) | [GV14 rotation](../literature/GV14/readme.md#rotation) | Method attribution through (3) and retention of the changed integral, with no transfer of a decay estimate. |
| [Finding](#finding) | [C933 v100 statement](../../claims/Yin_C_G0933_v100.md#statement) | General exterior list, digit dependence in (1)–(3) and comparison at one digit. |
| [Finding](#finding) | [C933 v100 boundary](../../claims/Yin_C_G0933_v100.md#boundary) | Fixed-digit constant mode and coefficient at one bit. |
| [Finding](#finding) | [C933 v66 domain](../../claims/Yin_C_G0933_v66.md#statement) | Multiplicity convention and separation of the small-measure restriction from (13). |
| [Finding](#finding) | [C933 v66 Gram matrix](../../claims/Yin_C_G0933_v66.md#gram) | Remainder columns, first basis block and determinant notation. |
| [Finding](#finding) | [C933 v66 Taylor bound](../../claims/Yin_C_G0933_v66.md#taylor) | All root jets and the determinant estimate (13) used by v90. |
| [Finding](#finding) | [C282 v1 statement](../../claims/Yin_C_G0282_v1.md#statement) | Original nontorsion algebraic unit setting of the Poisson formula. |
| [Finding](#finding) | [C282 v1 Poisson identity](../../claims/Yin_C_G0282_v1.md#poisson-from-thinned-fair-bits) | Fourier square (6) at mean \(t/2\), with the general lattice step checked directly. |
| [Finding](#finding) | [DGB16-U001](../literature/DGB16/Yin_U001.md#entropy-trajectory) | Published Lemma 2.2, p. 620, subadditivity and infimum convention in the comparison of v90. |
| [Finding](#finding) | [Smy08-U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | ArXiv v2, p. 322, (1)–(2), total logarithm and multiplicities. |
| [Finding](#finding) | [Den09-U001 measure](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, §1, Haar probability and the one-variable formula. |
| [Finding](#finding) | [Den09-U001 Fourier convention](../literature/Den09/Yin_U001.md#group-fourier-convention) | Abelian characters and inversion under Haar probability only. |
| [Finding](#finding) | [Den09-U001 height finding](../literature/Den09/Yin_U001.md#height-normalization-finding) | Exclusion of the normalized height identification on p. 1. |
| [Finding](#finding) | [Nay18 edition](../literature/Nay18/readme.md#edition) | Singleton blocks in the determinant inequality identified in v66. |
| [Finding](#finding) | [Tao11-U001 product integration](../literature/Tao11/Yin_U001.md#fubini) | Preliminary Theorem 1.7.15, pp. 200–201, for products and nonnegative sums. |
| [Finding](#finding) | [Tao11-U001 convergence](../literature/Tao11/Yin_U001.md#bounded-convergence) | Theorem 1.4.49 and Remark 1.4.50 for bounded limits on a fixed probability space, distinguished from the varying tilted laws. |
| [Finding](#finding) | [v90 decision](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale) | Selected elementary proof, bounded-count comparison and R2039. |
| [Finding](#finding) | [v85 decision](../../claims/Yin_C_G0933_v85.md#decision-full-trajectory-cost) | Selected past and recurrence passages and R2032. |
| [Finding](#finding) | [v192 decision](../../claims/Yin_C_G0917_v192.md#decision-two-copy-transfer) | Selected square and duplication passages and R1893. |
| [Finding](#finding) | [v100 decision](../../claims/Yin_C_G0933_v100.md#decision-averaged-determinant-and-digit-count) | Scope of fixed-digit comparison and R2115. |
| [Finding](#finding) | [v66 decision](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selected Taylor estimate and R2008. |
| [Finding](#finding) | [C282 decision](../../claims/Yin_C_G0282_v1.md#decision-complete-retained-proof-adoption) | Original Poisson calculation and the selected self-review. |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | Independent v90 finding on the rate, ellipsoid and critical-field reduction. |
| [Finding](#finding) | [R2032](Yin_R_G2032_v1.md#finding) | Independent v85 finding on repeated modes, restricted shifts and the monic recurrence. |
| [Finding](#finding) | [R1893](Yin_R_G1893_v1.md#finding) | Independent C917 v192 finding on Haar duplication, signs and squares. |
| [Finding](#finding) | [R2115](Yin_R_G2115_v1.md#finding) | Independent v100 finding on the fixed-digit limitation and scope of v90. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Independent v66 finding on the Taylor rows and determinant exponent. |
| [Finding](#finding) | [R535](Yin_R_G0535_v1.md#current-thinning-poisson-finding) | Self-review of C282 v1 at the Poisson Fourier normalization only. |
