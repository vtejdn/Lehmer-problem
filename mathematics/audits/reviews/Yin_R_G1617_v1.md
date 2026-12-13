---
author: Yin
---

# Independent review of the loss in a single Gaussian comparison on a dyadic grid

<a id="finding"></a>
## Whole-proof finding

**I find the proof of (7) and (8) complete and recommend (1) and its pressure consequence for adoption once the specified v921 slope input is resolved.**
I found no mathematical error in the fixed argument or its use of that input.
Under the stated least-slope hypothesis the loss exceeds \(0.00306\) per real coordinate, even when the comparison is an isometry and uses its entire integrality domain.
The resulting obstruction concerns one lower estimate for the denominator.
It leaves the true upper comparison and the [unrestricted problem](../../tasks/Yin_T_G0002_v1.md#contract) open.

At 2026-12-13T02:50 UTC I reached this finding as an independent Codex reviewer for Sheng Yin on [C345 v922](../../claims/Yin_C_G0345_v922.md#statement), lines 1–244, SHA-256 `49B86C6E28C06DBCD020B355645200B89AD4B242F8B9013CD72DB683658C928B`.
I took no part in development or repair and received the fixed candidate and review instructions without proposer discussion, defense or a prior verdict.
I checked the claims and necessary mathematical premises and formed my findings before comparing the project reviews listed below.
I used exact rational arithmetic to check the numerical inequalities.
This is a mathematical review, with no adoption or Task decision.

I inspected [C345 v921](../../claims/Yin_C_G0345_v921.md#statement), lines 1–412, SHA-256 `22032A3D295DDFC472EB40969E10FDE819CA49B269443915866956467FDCA78C`.
That input had no selected assessment at inspection.
Its reference to v922 at line 110 only locates the application.
The proof of the least slope is independent of the Gaussian conclusion.
The implication at v922 line 182 and the obstruction derived from (1) require that slope bound for every allowed metric and rank.
Keep those conclusions conditional if this premise remains unresolved.
The controls use the specified examples directly.
This finding covers the required v921 interfaces and does not replace the separate review of v921 as a whole.

### Arithmetic premise and the comparison domain

In the power basis, the signed shift is multiplication by \(\zeta\).
The \(N\) embeddings give the orthogonal columns \((\sigma(\zeta^j))_\sigma/\sqrt N\), \(0\le j<N\), by the geometric sum.
Thus the real metric is the embedding average, the adjoint is the conjugate transpose and \(Q(S_N)\) is positive definite with eigenvalues \(\sigma q\).
A rational map commuting with the shift commutes with \(\mathbb Q[\zeta]=K\).
Clearing a common integer denominator of \(A\) exhibits a full lattice in \(\Lambda_A\).
Both directions of the shift preserve it.
Spectral truncation of \(H_A\) from below at one commutes with the shift, respects conjugate pairs and dominates both required forms.
For \(H_A=I\) the choice \(M=I\) loses no weight on \(\Lambda_A\).
The index alone can give a much weaker lower estimate, as suggested at line 44.
For \(A=d^{-1}I_r\) and a sufficiently large integer \(d\), \(M=I\) is admissible and \(\Lambda_A=dO^r\).
The centered mass is at least one while the coset lower bound is \((\vartheta/d)^{rN}\).

I checked the following chain leading to [v921's slope estimate](../../claims/Yin_C_G0345_v921.md#slope), using its [valuation conventions and constants](../../claims/Yin_C_G0345_v921.md#field-costs).

* In the [square exclusion](../../claims/Yin_C_G0345_v921.md#square), a square root in the next field is integral.
  The [dyadic integral basis](../../claims/Yin_C_G0917_v42.md#field) at \(2N\) and orthogonality bound its support by \(q_0\), since the mean of \(Q\) on the grid is \(q_0\).
  The box argument gives \(1\le t\le4^{q_0}\) with reduced exponents strictly between \(-N/2\) and \(N/2\).
  Substitution by \(X^t\) preserves the congruence without requiring a permutation.
  Both sides after squaring lie in the exponent interval \((-N,N)\) by the strict cutoff.
  Equality there contradicts odd multiplicity at a nonzero preimage.
* For \(x\bar x=1/q\), the [phase](../../claims/Yin_C_G0345_v921.md#scalar) \(u=x/\bar x\) has all conjugates of modulus one.
  Torsion would give a single signed power of \(\zeta\) by integrality and the same squared norm calculation, making \(q=u/x^2\) a square in the next field.
  Thus \(2a=\log(7/2)/8\le h_{\rm abs}(u)=d_K(u)\le 2d_K(x)-V/2\).
  This gives \(d_K(x)\ge a+V/4\ge a\), using \(V\ge0\) for integral \(q\).
* For the rectangular comparison, write \(c=c(L)\), \(E=E_K(H)\), \(D=c+E/2\) as in [v921](../../claims/Yin_C_G0345_v921.md#matrix-cost).
  The [local diagonalization](../../claims/Yin_C_G0345_v921.md#minor-cost) charges each minor of \(C\) at most the length \(\ell_{\mathfrak p}\) and each minor of \(H-I\) at most \(\ell_{\mathfrak p}+\ell_{\bar{\mathfrak p}}\).
  This follows by expanding minors of the products with the inverse basis matrix and its adjoint, using integrality of \(q\).
  The same bound on \(\det H\) gives mean absolute log eigenvalue sum at most \(2E+2c\le4D\).
  For \(s=\operatorname{rank}(H-I)>0\), a nonzero \(s\)-minor, the product of the nonzero singular values and concavity as in [the rank argument](../../claims/Yin_C_G0345_v921.md#rank) give \(2D/s+\log(1-e^{-4D/s})\ge0\).
  Hence \(s\le2D/\gamma\), also true for \(s=0\).
* For the [maximal pair of row bases](../../claims/Yin_C_G0345_v921.md#pivots), expansion along each subset of columns of the normalized second block gives at least \(2^t\) choices with invertible complements.
  Applying the arithmetic-geometric mean inequality to those squared minors at each embedding and choosing a pivot of least logarithmic mean gives \(c+\mu_K(\Delta)\le D-t(\log2+V)/2\).
  In [the elimination](../../claims/Yin_C_G0345_v921.md#sparse), two distinct residual rows for the two pivots would extend the pair.
  Thus every nonzero residual column kept uses the same pivot and has a unique nonzero row.
  Removing \(2t\) rows and allowing a rank change of at most \(2t\) in the restricted Gram matrix leaves at least \(k-s-4t\) rows of squared norm \(1/q\).
  Singleton rows cost at least \(a\), and the entry of least mean on each other such row costs at least \((\log 2+V)/2\).
  At each prime the product of just the selected entries of negative valuation times \(\Delta\) is a minor up to sign, including the empty selection.
  The [sum of their denominator costs](../../claims/Yin_C_G0345_v921.md#simultaneous) is therefore at most \(c+\mu_K(\Delta)\).
  The empty pivot also works.
  Since \(4a<(\log2)/2\), this gives \(D\ge a(k-s)\) and \(D/k\ge(1/a+2/\gamma)^{-1}\).
  The [logarithm series with its tail](../../claims/Yin_C_G0345_v921.md#constants) gives \(0.05907<\delta_0<0.05908\).
* The first nonzero vertex is unique by saturation, volume submodularity and minimization at an interior supporting slope in [C926 v1](../../claims/Yin_C_G0926_v1.md#filtration).
  It is preserved by the shift isometry, hence is an \(O\)-module of real rank \(kN\).
  Projecting onto \(k\) independent rows gives a full module \(L\subseteq O^k\).
  The inverse projection \(B_0\) has identity rows, the vertex lattice is \(B_0L\) and \(C=AB_0\) sends \(L\) into \(O^r\).
  The compressed metric dominates both \(I_k\) and \(C^*qC\) at each embedding.
  Ordered eigenvalue comparison gives the determinant bound without simultaneous diagonalization of those two metrics.
  All \(N\) embeddings enter the real determinant, so the log covolume is at least \(N(c+E/2)\).
  Division by \(kN\) gives the bound on the least slope, and hence on all sublattices, including coordinate sections without any symmetry.

### The pointwise estimate (8)

By (3) of [C345 v917](../../claims/Yin_C_G0345_v917.md#gaussian) with \(t=s^2\), the periodized Gaussian at \(x\) divided by its value at zero is \(\phi_s(x)\).
Pairing the two terms indexed by \(\pm m\) after extracting \(e^{-\pi s^2x^2}\) introduces a factor \(\cosh(2\pi s^2mx)\ge1\).
Thus the factors are positive even away from the reduced interval.
In the original series for \(1-\phi_1(x)\), the pair \(\pm1\) contributes \(4\beta\sin^2(\pi x)\) and the rest is nonnegative.
The [exponential and theta bounds](../../claims/Yin_C_G0345_v917.md#constants) give \(4\beta>4(791/20000)=0.1582\).

Evenness and periodicity reduce to \([0,1/2]\).
For \(1/11\le x\le1/2\), summing the cosines at frequencies one through five gives \(4S=11-\sin(11\pi x)/\sin(\pi x)\).
A positive numerator requires \(x>2/11\), where the denominator exceeds \(0.53\) by the cubic lower bound at \(2\pi/11\).
The arithmetic mean bound raised to the fifth power is at most
\[
 \left(1-\frac{0.158}{5}\left(\frac{11}{4}-\frac1{4(0.53)}\right)\right)^5
 <0.688261<0.69 .
\]
This suffices even after dropping the positive width-eight term.

For \(0\le x\le1/11\) all five cubic lower bounds are nonnegative since \(5\pi/11<\sqrt6\).
The sums of squared and fourth powers are \(55\) and \(979\).
Using \(55(3.14)^2=542.278\) and \(979(22/7)^4/3<32000\) gives \(S\ge(540-32000y)y\) for \(y=x^2\).
Multiplication by \(0.158\) gives coefficients \(85.32\) and \(-5056\), so \(0.158S\ge v=(85-5100y)y\ge0\).
The maximum of \(v\) is \(17/48<0.36\).
Bounding each factor by the exponential of its negative deficit gives a product deficit at least \(1-e^{-v}\ge v-v^2/2\ge0.82v\).

The derivative in line 122 is nonnegative by \(e^u\ge1+u\).
At \(0\) and \(1/121\), the concave quadratic \(0.82(85-5100y)(1+101y)\) equals \(69.7\) and \(4719387/73205\), respectively.
Both exceed \(64>0.31\cdot202\).
Consequently
\[
 0.82v\ge \frac{0.31\cdot202y}{1+101y}
 \ge0.31(1-e^{-202y})\ge0.31(1-\phi_8(x)),
\]
using \(64\pi<202\).
This includes equality at zero and completes the check of (8).

### Five samples, the determinant bound and (7)

Each width-one sample contributes the indicator of membership times \(e^{-\pi X^tJX}\) in expectation, because its law already supplies \(e^{-\pi\|X\|^2}/\vartheta^n\).
Independence gives precisely the fifth power of \(P_M\).
Simultaneous membership implies membership of \(Y\) by integer coefficients.
Cauchy–Schwarz applied to \(\sum_j jJ^{1/2}X_j\) gives \(Y^tJY\le55\sum_j X_j^tJX_j\) since \(\sum_{j=1}^5j^2=55\).
Hence the single weight \(e^{-\pi Y^tJY/55}\) dominates the product of the five weights, including for singular \(J\).

For a basis matrix \(B\) of \(\Lambda\), the dual quotient is \(B^{-t}\mathbb Z^n/\mathbb Z^n\).
If \(y\notin\Lambda\), a nonintegral coordinate of \(B^{-1}y\) supplies a translation multiplying its character by a phase other than one, forcing the average to vanish.
On \(\Lambda\) the average is one.
The Gaussian pushforward in line 150 has coefficient \(e^{-\pi\|(J/55)^{1/2}y\|^2}\), also when \(J=0\).
Convolution therefore represents \(f\) by a positive probability measure.
Bounded characters justify interchanging integration and expectation.
For independent coordinates the characteristic functions factor, and their factors in (8) are nonnegative.
Integration gives \(\mathbb E f(Y)\le\mathbb E f(Y')\) for this test function, with no assertion of pointwise ordering of probabilities.

The conditioning set \(I\) records which mixture components were chosen, including samples from width eight that happen to be zero.
A positive integer multiple of each coordinate vector lies in the full lattice, so \(L_I\) has rank \(l=|I|\).
After factoring out \(-\pi\), the two exponents on the section add to the quadratic form with matrix
\[
 I_l/64+J_I/55=M'_I/64 .
\]
Here \(M'_I-(I_l+J_I)=(9/55)J_I\succeq0\).
For any independent columns in \(L_I\) this order holds on their Gram matrices, so determinants and their positive square roots cannot decrease.
Thus \((M'_I)^{1/2}L_I\) satisfies the all-ranks bound in Euclidean coordinates.

For \(l>0\), [C926 v8, (B)](../../claims/Yin_C_G0926_v8.md#determinant) takes \(W=64I_l\) and \(\gamma=e^{0.059}\).
The [proof](../../claims/Yin_C_G0926_v8.md#optimization) selected by the [v8 decision](../../claims/Yin_C_G0926_v8.md#decision-determinant-and-affinity) applies to arbitrary Euclidean lattices.
The supremum formula for the negative log weight gives upper semicontinuity of the weight, and a summable Gaussian dominates the weights on bounded trace sets.
The log mass grows at most logarithmically in the trace by duality, so the penalized objective attains a maximum.
At a nonzero maximum, variation on the image forces the covariance to have full rank there.
The [shifted covariance comparison](../../claims/Yin_C_G0926_v5.md#duality) follows from the sum and difference bijection modulo twice the lattice and the log Hessian at equality.
Together with stationarity it gives \(\nabla^2(-\log g)\succeq 2\pi D\) on the image for the normalized even density of v8, with \(D=(I+W)^{-1}+2\varepsilon I\) there.
Thus \(g(x)\le g(0)e^{-\pi x^t D x}\).
Integration bounds the ratio by the reciprocal volume of the lattice on that image.
After scaling the lattice by \(\gamma^{-1}\), this is at most one by the all-ranks hypothesis, as is the ratio at zero.
Removing the penalty at each fixed test matrix and scaling \(W\) by \(\gamma^{-2}\) gives (B).
There is no requirement of integrality or unit covolume on the transformed lattice.

The numerator is consequently at most \((1+64e^{-0.118})^{l/2}\).
The zero frequency in the dual sum gives the denominator at least \(8^l\).
For \(l=0\) the expectation equals one without invoking (B).
Averaging \((e^{-0.118}+1/64)^{l/2}\) over the independent Bernoulli choices and taking a fifth root gives exactly the first upper bound of (7).
The degree-four exponential truncation plus \(1/64\) is \(0.904321239574<0.951^2\).
Thus the base is strictly less than \(0.69+0.31(0.951)=1-0.01519\).
The loss per coordinate is strictly greater than
\[
 \frac{0.01519+0.01519^2/2}{5}=0.00306107361>0.00306 .
\]
This holds for all \(n\ge1\) without symmetry.
Substitution of \(n=rN\) and the arithmetic least slope proves the asserted implication to (1).

### Pressure and the loss target

Injectivity of \(A\) and domination of \(H_A\) give \(\Theta_M(\Lambda_A)\le\Theta(C_N)^r\).
Further restriction can only decrease the contribution.
For \(x=qy\), symmetry gives \(y^t C_N^2 y=\|x\|^2\) on each copy.
The integral-image domain becomes \(qO^r\cap\Lambda_{B/q}\), with exactly the same domination requirement in \(x\) coordinates.
In particular there is no multiplicity gain in this substitution.

Since \(q\) is integral and nonzero, \(C_N^2=Q^2(S_N)\) gives \(\Theta(C_N^2)=\Theta_I(qO)\).
The index is \(|\det C_N|=e^{NV}\).
The centered coset has maximal mass, so this sum lies between \(\vartheta^N e^{-NV}\) and \(\vartheta^N\).
Writing \(U_N\) for the normalized log ratio after denominator replacement, the two conclusions are
\[
 \frac1N\log\frac{\Theta(C_N^2)}{\Theta(C_N)}\le U_N,
 \qquad U_N\ge0.00306-V .
\]
They give no such lower bound on the true ratio.
The second inequality survives the infimum over admissible \(r,A,M\) at each grid, with no attainment requirement.
There are admissible choices, for instance \(A=I\) and \(M=H_{A,+}\).

For a fixed strictly positive symbol of bandwidth \(b\), the first \(N-b\) coordinates exclude every wrap for \(N>2b\).
At fixed tail the minimum energy is at least the symbol minimum times the squared tail norm, and the translated Gaussian sum is bounded by the centered one.
Thus [C345 v918, (4)–(5)](../../claims/Yin_C_G0345_v918.md#grid) applies with \(b=h,2h\) and positive minima for \(Q,Q^2\).
The fixed boundary costs vanish per coordinate, and the midpoint averages of the continuous function \(\log Q\) tend to \(m(Q)\).
The true ratio in logarithmic units tends to \(p(Q^2)-p(Q)\), while the lower limit of even the optimized \(U_N\) is at least \(0.00306-m(Q)\).
Only then may the symbol vary.

For the comparison with [C345 v917, (2)](../../claims/Yin_C_G0345_v917.md#statement), use \(q_h=\pm1\), the stated first nonintegral coefficient \(b_k\), \(m=m(Q)\to0^+\) and \(R=e^{2kg}(e^m-1)\to0\).
The [root estimate](../../claims/Yin_C_G0345_v917.md#root) bounds the squared error sum through \(k\) by \(R\).
The [parity argument](../../claims/Yin_C_G0345_v917.md#parity) charges \(n-k\) positions using both parities with mass at least \(\beta\) and \(2\lambda=4\beta\).
Taking the length limit at fixed \(k,Q\) and applying [the multiplier bound](../../claims/Yin_C_G0345_v917.md#multipliers) to \(P=q_h z^hQ\) gives the lower estimate \(\Delta(R)-m\) for the true difference.
It is this lower estimate that tends to \(\Delta(0)\).

The bounds \(0.043<e^{-\pi}<0.0433\) and \(1+2e^{-\pi}\le\vartheta<1.087\) give \(791/20000<\beta<433/10866\), since \(w/(1+2w)\) increases for \(w>0\).
The increasing quadratic and cubic Taylor bounds for \(1-e^{-2\beta}\), multiplied by \(\beta\) and evaluated at the respective endpoints, give
\[
 0.00300467658225<\Delta(0)
 <\frac{7979295416371}{2613846470595363}<0.003053<0.00306 .
\]
Hence the limiting floor from the single contribution exceeds even this particular lower estimate in the shrinking regime.
Already for \(m\le1/1000\) the floor is at least \(0.00206>3/2000\).
This rules out obtaining the proposed upper bound by that denominator replacement, including an exact isometry.
It provides no general upper bound on the difference and does not address disjoint sums from several maps, a nonquadratic maximum or maps without one-step equivariance.

### The controls

For \(H\succeq I\), the dual of \(H^{1/2}\Lambda\) is \(H^{-1/2}\Lambda^*\) and its covolume factor in Poisson summation is \(1/(\sqrt{\det H}\operatorname{vol}\Lambda)\).
The dual sum increases weakly since \(H^{-1}\preceq I\), giving the first inequality in line 232.
Maximal centered mass over the cosets gives the second.

For \(Q_j=2+p^{-j}-z-z^{-1}\), multiplication by \((1-\zeta)^{-1}\) takes \((1-\zeta)O\) bijectively to \(O\).
The index is two by evaluation of \(Z^N+1\) at one.
Each eigenvalue of \(H_A\) is \(1+p^{-j}/|1-\sigma\zeta|^2>1\), so the retained mass with this metric is the entire rational-symbol sum.
Since \(\det H_A=|\operatorname{Norm}Q_j(\zeta)|/4\), the loss is nonnegative and at most
\[
 N^{-1}\bigl(\log2+\tfrac12\log\det H_A\bigr)
 =\tfrac12\mu_K(Q_j(\zeta)).
\]
This is also the mean slope, an upper bound on the least slope.
For fixed \(j\) the log is continuous and its grid mean tends to the logarithm of the larger root of \(z^2-(2+p^{-j})z+1\), which decreases to zero as \(j\) grows.
This verifies the ordered limits and the eventual failure of the slope hypothesis.

For \(|1-z|^2\) the same map has \(H_A=I\) and retains at least \(\vartheta^N/2\).
The identity symbol with the identity map retains \(\vartheta^N\).
Both lack the odd root.
A fixed monic cyclotomic product \(F\) has \(m(F)=0\), so v917 (8) preserves pressure under multiplication by \(|F|^2\).
The projected lattice argument there loses at most \(\tfrac12\log\det T_n(|F|^2)+O_{Q,F}(\log n)\) at fixed input, which is \(o(n)\).
Off-circle odd multiplicities persist, but nonconstant padding introduces circle zeros.
The argument uses no strictly positive grid limit for these padded inputs.

### Source completeness and prior evidence

I verified the retained [Tao09 HTML](../../literature/pdf/Tao09/fourier-transform-20090406.html), §1, Exercise 16 and §3, Exercises 41 and 54, for measure convolution, the Gaussian transform and Poisson summation.
The sign convention is immaterial for the even laws used here.
An invertible lattice basis and positive metric turn the relevant functions into Schwartz functions on Euclidean space.
Exercise 54 supplies the precise attribution for the full Poisson formula beyond the transform citation in v917, as recorded in [R1583](Yin_R_G1583_v1.md#finding).
The explicit measure construction requires no general representation theorem.

I checked [AD00](../literature/AD00/Yin_U001.md#ad00-u001), author manuscript printed pp. 1–3, especially Proposition 1 on p. 3, in the retained original.
The conductor parameter \(2N\) is divisible by four and prime to seven, and the phase is nonzero and nontorsion.
I also checked [Den09](../literature/Den09/Yin_U002.md#finite-section-determinant), arXiv:0905.0604v1, pp. 1 and 3, in the retained original.
Theorem 2 applies to the bounded nonnegative squared modulus, positive outside finitely many zeros, and gives the limit \(e^{2m(F)}\) for the \(n\)-th root of the determinant.
Transposing the coefficient convention preserves that determinant.
I accept these statements at application depth without auditing their original proofs.
I used [the local valuation statements](../literature/The26b/Yin_U003.md#local-valuation-interface) for the local rings of the ring of integers and [the root formula](../literature/Smy08/Yin_U001.md#smy08-height-normalization) with the full leading coefficient and multiplicities.

The proof bodies through lines 312 of v917, 252 of v918 and 280 of C926 v8 match the digests in R1583, [R1585](Yin_R_G1585_v1.md#finding) and [R1605](Yin_R_G1605_v1.md#finding), respectively.
I compared those findings at the pressure, grid and determinant interfaces, including the recorded covariance and density sources in R1605.
For the current Gaussian conventions, vertex argument and dyadic basis I compared [R1584](Yin_R_G1584_v1.md#finding), [R1491](Yin_R_G1491_v1.md#finding) with its [source recheck](Yin_R_G1491_v1.md#source-recheck), and [R1565](Yin_R_G1565_v1.md#finding) at the passages used.
Those three current bodies differ in digest from the earlier drafts, so I verified the required passages directly and used the earlier findings only for comparison.
I found no missing source premise for v922.
This finding makes no claim about priority, proof-assistant verification, later revisions or the unused conclusions of earlier claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v922.md#statement) | All hypotheses, normalizations, quantitative assertions, applications and limits of the fixed text, subject to the specified slope input. |
| [Finding](#finding) | [Retained mass](../../claims/Yin_C_G0345_v922.md#retained-mass) | Full integrality domain, shift, allowed metrics, unrestricted ranks, isometry and (1). |
| [Finding](#finding) | [Gaussian bound](../../claims/Yin_C_G0345_v922.md#gaussian-bound) | All-rank hypothesis, (7) and independence from shift symmetry. |
| [Finding](#finding) | [Characteristic functions](../../claims/Yin_C_G0345_v922.md#characteristic) | Both widths, normalization, frequencies and (8) for every real argument. |
| [Finding](#finding) | [Scalar proof](../../claims/Yin_C_G0345_v922.md#scalar-proof) | Periodization, both intervals, endpoints, signs and all numerical inequalities. |
| [Finding](#finding) | [Five samples](../../claims/Yin_C_G0345_v922.md#five-samples) | Full proof of (7), positive measure, mixture, section volumes, determinant estimate, strict loss and application to (1). |
| [Finding](#finding) | [Pressure](../../claims/Yin_C_G0345_v922.md#pressure) | Injection, square substitution, cosets, optimized bound, ordered limits, both sides of the numerical comparison and scope exclusions. |
| [Finding](#finding) | [Controls](../../claims/Yin_C_G0345_v922.md#controls) | General dual estimate, rational example, mean and least slopes, square, identity and padding. |
| [Finding](#finding) | [Grid data](../../claims/Yin_C_G0345_v921.md#grid-data) | Cutoff (A), real metric and embedding and field normalizations. |
| [Finding](#finding) | [Comparison lattice](../../claims/Yin_C_G0345_v921.md#comparison-lattice) | Domain, invariant domination and exact all-sublattice conclusion needed here. |
| [Finding](#finding) | [Least slope](../../claims/Yin_C_G0345_v921.md#slope) | Arithmetic chain to (6), invariant vertex, compression, rank and threshold as inputs to v922 only. |
| [Finding](#finding) | [One prime](../../claims/Yin_C_G0345_v921.md#rational) | Rational symbol, map, index, determinant and limits only. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G0345_v921.md#padding) | Even roots, the two example maps and the distinction between pressure and grid positivity. |
| [Finding](#finding) | [Law](../../claims/Yin_C_G0926_v5.md#gaussians) | Discrete Gaussian widths and rank zero. |
| [Finding](#finding) | [Slope convention](../../claims/Yin_C_G0926_v5.md#slope) | Own-span volumes and inverse shape in the exponent. |
| [Finding](#finding) | [Duality](../../claims/Yin_C_G0926_v5.md#duality) | Zero frequency and shifted covariance used in (B). |
| [Finding](#finding) | [Determinant bound](../../claims/Yin_C_G0926_v8.md#determinant) | (B) at \(W=64I_l\) and \(\gamma=e^{0.059}\) for each nonempty section. |
| [Finding](#finding) | [Determinant proof](../../claims/Yin_C_G0926_v8.md#optimization) | Penalized maximum, covariance on the support, integration and rescaling for (B). |
| [Finding](#finding) | [Pressure input](../../claims/Yin_C_G0345_v917.md#statement) | Parameter one, pressure definition, first defect, \(R\) and the true lower estimate (2). |
| [Finding](#finding) | [Gaussian transform](../../claims/Yin_C_G0345_v917.md#gaussian) | Formula (3), translation, centered maximum and general metrics. |
| [Finding](#finding) | [Constants and target](../../claims/Yin_C_G0345_v917.md#constants) | Bounds for \(\pi,\vartheta,\beta,\Delta(0)\) and the proposed subsequence test. |
| [Finding](#finding) | [Multipliers](../../claims/Yin_C_G0345_v917.md#multipliers) | Square comparison and fixed cyclotomic multiplier including circle zeros. |
| [Finding](#finding) | [Grid limits](../../claims/Yin_C_G0345_v918.md#grid) | (4) and (5) for fixed strictly positive symbols with their own bandwidths. |
