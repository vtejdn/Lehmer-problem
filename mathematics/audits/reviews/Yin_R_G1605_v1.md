---
author: Yin
---

# Independent review of the determinant bound and residue affinity

<a id="finding"></a>
## Whole-proof finding for G0926 v8

At 2026-12-13T02:03 UTC I reached this finding for Yin on the [fixed candidate](../../claims/Yin_C_G0926_v8.md#statement), lines 1–280, SHA-256 `B998C40FD9E74E3BCD7026076235A1FEB61AD20BE2C12A71C3A6920C149312E4`.
I was the independent reviewing agent and took no part in proof development.
I received the assignment and fixed text without proposer discussion or defense.
I checked the proof and the required premises directly before comparing the project review findings on those inputs.
After the version notice I verified the replacement digest, reread the entire matching text and checked the anchors against the statements and proofs.
This is the body I had examined throughout the mathematical review.
I have no complete comparison with the superseded bytes and transfer no verdict from them.

**I recommend acceptance of the whole argument at its stated scope.**
I found no mathematical gap, circular reliance, missing hypothesis or incorrect constant in (B), (C), (D), (E), (H), the loss estimate or the two sufficient tests.
Attainment is proved for each positive penalty.
Equation (C) asserts a supremum and requires no finite optimizer.
Neither test supplies its required lower bound.
This finding makes no adoption decision and gives no completion verdict on Lehmer's problem.

### Gaussian and covariance inputs

All Gaussian calculations take place in the Euclidean span under consideration.
Disjoint balls give polynomial growth of the lattice point count, so Gaussian decay dominates the series and every required polynomially weighted derivative on compact sets of shifts and positive scales.
For a matrix parameter this domination holds on a fixed image with eigenvalues bounded above and bounded away from zero there.

In G0589 v1 the one-dimensional transform with exponent \(-\pi a t^2\) satisfies \(G'(w)=-(2\pi w/a)G(w)\) by integration by parts and \(G(0)=a^{-1/2}\).
Set \(a=s^{-2}\), take products and unfold the periodization as in G0914 v26.
In rank \(r\) on a lattice \(J\), the Fourier coefficient at \(y\in J^*\) is \(s^r e^{-\pi s^2\|y\|^2}/\operatorname{vol}J\).
Absolute convergence and Fourier uniqueness identify the series.
All coefficients are positive, so the centered translate maximizes mass and its zero frequency gives the lower bound \(s^r/\operatorname{vol}J\).
For \(s\ge1\) the dual sum is at most its value at one.
These facts give both scalar estimates used in v8.

For \(f(x)=\Theta_1(J+x)\), the sum and difference map bijects \(J^2\) with the pairs congruent modulo \(2J\), since the inverse takes half the sum and half the difference.
The parallelogram identity gives the inner product of the two vectors of masses at width \(\sqrt2\) on those classes shifted by \(x+y\) and \(x-y\).
Setting \(y=0\) gives the squared norms, hence Cauchy–Schwarz yields
\[
 f(x)^2 f(y)^2\le f(0)^2 f(x+y)f(x-y).
\]
The logarithm of the ratio of the right side to the left side attains its minimum at \(y=0\), with Hessian \(2(\nabla^2\log f(x)-\nabla^2\log f(0))\succeq0\) in \(y\).
The log Hessian of \(f\) equals \(4\pi^2\operatorname{Cov}(D_{J+x,1})-2\pi I\), with the shifted mean outer product subtracted in forming the covariance.
Thus the centered covariance is minimal.
For \(E=\operatorname{im}W\ne0\) write \(W_E=W|_E\) and \(B=L\cap E\).
Once \(B\) spans \(E\), apply the comparison to \(W_E^{-1/2}B\) and shift \(W_E^{-1/2}x\), then conjugate back by \(W_E^{1/2}\).
This gives \(\Sigma_x\succeq\Sigma\) without any commutation hypothesis.
The comparison uses shifts within \(E\) and requires no covariance estimate transverse to a singular support.

### Penalized maximum and exact supremum

For \(W\succeq0\), completing the square on its image gives
\[
 \sup_z(2\langle x,z\rangle-\langle z,Wz\rangle)
 =-\pi^{-1}\log\rho_W(x).
\]
A nonzero component of \(x\) in the kernel makes the supremum infinite by testing its positive multiples.
At \(W=0\) this gives exactly the point mass convention.
The supremum is lower semicontinuous in \(W\), so the weights are upper semicontinuous even as the image changes.
For trace at most \(b>0\), subtracting the weights from the summable majorant \(e^{-\pi\|x\|^2/b}\) and applying Fatou gives upper semicontinuity of the sum.
It is at least one, so the logarithm preserves this property.
For trace \(v\ge1\), the objective is at most
\[
 \log\Theta_1(L)+(n/2)\log v-\varepsilon v,
\]
since \(W\preceq vI\) and \(\det(I+W)\ge1\).
It equals zero at the zero matrix.
The bound tends to \(-\infty\), so a sufficiently large compact set \(\{W\succeq0:\operatorname{tr}W\le b\}\) contains a global maximizer.
A zero maximizer already gives the desired bound since \(\Delta(L)\ge1\).

At a nonzero maximizer every symmetric direction \(U\) on \(E\) admits perturbations of both signs keeping \(E\) fixed.
Differentiating the inverse gives \(-W_E^{-1}UW_E^{-1}\).
Symmetry centers the discrete law, so the log mass derivative pairs \(U\) with \(\pi W_E^{-1}\Sigma W_E^{-1}\) in the trace pairing.
The derivatives of the two subtracted terms pair \(U\) with \((I_E+W_E)^{-1}/2\) and \(\varepsilon I_E\), respectively.
Stationarity for every \(U\) therefore gives
\[
 2\pi W_E^{-1}\Sigma W_E^{-1}
 =(I_E+W_E)^{-1}+2\varepsilon I_E=D\succ0.
\]
If \(B=L\cap E\) failed to span \(E\), a nonzero functional annihilating \(B\) would have zero variance, contradicting this identity.
Thus a fundamental cell of \(B\) in \(E\) is available before the density is used.

The denominator of \(g\) is positive and periodic, so summing the translates gives \(1/\operatorname{vol}B\) and integration gives total mass one.
In \(-\log g\), the quadratic term contributes \(2\pi W_E^{-1}\) to the Hessian and the log of the shifted sum contributes its negative plus \(4\pi^2W_E^{-1}\Sigma_xW_E^{-1}\).
The latter covariance term dominates \(2\pi D\).
Evenness removes the linear term at zero, and integration twice along a segment gives \(g(x)\le g(0)e^{-\pi\langle x,Dx\rangle}\).
Here \(g(0)=1/(\operatorname{vol}B\,\rho_W(L))\) exactly.
Integrating on \(E\) yields
\[
 \operatorname{vol}B\,\rho_W(L)\le\det_E(D)^{-1/2}
 \le\det_V(I_V+W)^{1/2},
\]
since the eigenvalues on \(E\) are \((1+w_i)^{-1}+2\varepsilon\) for \(D\) and the complementary block of \(I_V+W\) is the identity.
This bounds the ratio at the maximizer by \(1/\operatorname{vol}B\), hence the penalized objective everywhere by \(\log\Delta(L)\).
Removing the penalty at each fixed test matrix before taking the supremum requires no convergence of maximizers.

At fixed positive rank the bounded integral basis wedges form a finite set and each determines the rational plane.
Saturation divides volume by the index, giving an attained minimum at each rank and a finite maximum over ranks in \(\Delta\).
A primitive \(J\) equals \(L\cap\operatorname{span}_{\mathbb R}J\) by rationality in lattice coordinates.
For the projector onto its rank-\(k\) span the test \(uP\) has determinant factor \((1+u)^{k/2}\) and mass at least \(u^{k/2}/\operatorname{vol}J\).
Letting \(u\) grow and using \(W=0\) for rank zero proves the converse in (C).
If \(\lambda(L)\ge\log\gamma\), scaling by \(\gamma^{-1}\) divides each rank-\(k\) volume by \(\gamma^k\), so \(\Delta(\gamma^{-1}L)=1\).
The simultaneous matrix scaling by \(\gamma^{-2}\) preserves the support condition and exponent, proving (B).
For \(2\mathbb Z\), \(\gamma=2\) gives \(\mathcal R_L(w)\le\sqrt{(1+w/4)/(1+w)}<1\) for \(w>0\), while zero gives one.

### Filtration, crossings and averaging

For the primitive lattices of rational planes \(U,W\), orthogonal projection away from \(U\) contracts the quotient volume of \(W\) by \(U\cap W\).
Multiplication of volumes across a primitive kernel and saturation of the sum give submodularity of log volume.
Subtracting a multiple of rank preserves it.
At a tilt strictly between adjacent slopes, minimizers have the same vertex rank and are closed under sums and intersections, giving uniqueness.
For tilts \(c<c'\) the comparison with the intersection and sum gives \((c'-c)\dim(U/(U\cap W))\le0\) for the corresponding minimizers, giving nesting.
Lifting sublattices across each segment proves semistability of the graded pieces.
The first slope is attained and is the least slope, and the sum of slopes with ranks as multiplicities is \(\log\operatorname{vol}L\).

I checked the simultaneous estimate G0926 v1 (1) because the range bound needs all jumps with a single expansion cost.
For \(H_{ij}=V_i\cap T^{-1}V_j\) the two preceding rectangles intersect in \(H_{i-1,j-1}\), giving the rational common basis by successive complements.
In the resulting permutation between adapted bases, \(\dim V_i-\dim H_{ii}=r_i\) counts the positions crossing cut \(i\) upwards.
Summing the positive increases telescopes to \(D_0=\sum_i r_i(\lambda_{i+1}-\lambda_i)\) in the distinct segment slopes.
Take exterior degree equal to the number of positive positions.
Selecting exactly those positions uniquely attains \(D_0\).
The case of no positive positions gives the trivial bound.
The upper triangular factors can only lower weights, with equality forcing every factor to stay in its block.
Thus the maximal component survives by invertibility of the diagonal actions, with no mixing even if two block counts have equal total weight.

This rank-one component has decomposable rational vector and covector factors in the respective exterior powers.
In integral lifts its entries are integral minors, so after taking primitive generators on the factor lines the remaining scalar is a nonzero integer, since the tensor of those generators extends to an integral basis.
The triangular changes to orthogonal representatives have identity diagonal and preserve this component.
In a semistable piece of slope \(\lambda\), saturation gives the lower norm bound \(e^{k\lambda}\) on nonzero integral decomposable \(k\)-vectors.
By basis extension a primitive rank-\(k\) sublattice of the dual is the dual of the quotient by its annihilator.
Dividing by the kernel volume gives quotient volume at most \(e^{k\lambda}\), so the dual bound is \(e^{-k\lambda}\).
The product of these bounds in the orthogonal splitting gives compression norm at least \(e^{D_0}\).
This proves (1) by the exterior operator norm.
For normal automorphisms the singular values are the eigenvalue moduli with multiplicity, so the maximum log exterior norm is the total logarithmic Mahler measure, including both members of each complex pair.

Over each point of a primitive quotient, the parallel coordinates form a translate of the kernel.
Orthogonality and the centered maximum give the product upper bound on mass, also with a rank-zero factor.
Successive perpendicular projections for the flag give precisely the graded metrics.
Using (B) with \(s^2 I\) and \(\gamma=e^\lambda\) on each piece gives the first bound of (D).
For \(z=s^2e^{-2x}\), \(f'(x)=-z/(1+z)\) and \(f''(x)=2z/(1+z)^2\le1/2\).
Averaging at the mean cancels the linear term.
The quadratic coefficient is at most \(1/4\), and subtracting the squared difference of the mean and midpoint from the mean squared distance to the midpoint bounds the variance by \(M^2/4\).
This gives \(M^2/16\) uniformly in \(s\), including the single-slope case.

### Both sides of (H)

For any integer \(q\ge2\) the map from \(\Gamma\) to \(L_1/qL_1\) taking the first residue is onto with kernel \(K\).
Its fibres are precisely the matched products.
Thus for the candidate's \(w\), the sum of \(w^2\) on each fibre is the product of the two unnormalized masses at scale \(s\).
Write
\[
 U=\sum_C u_C=\Theta_{\sqrt2s}(\Gamma),\qquad
 V_0=\sum_C v_C=\sqrt{\Theta_s(L_1)\Theta_s(L_2)}\,\mathcal B_A(s).
\]
The probabilities are positive and normalized, and bijectivity gives \(0<\mathcal B_A(s)\le1\) by Cauchy–Schwarz.
The fibrewise inequality \(v_C\le u_C\) gives \(V_0\le U\).
Hölder with exponents \(3/2,3\) inside a fibre gives \(u_C\le b_C^{2/3}v_C^{2/3}\).
With exponents \(3,3/2\) across fibres it gives \(U^3\le(\sum_C b_C^2)V_0^2\).

Each ordered pair in a common fibre is uniquely \((z,z-k)\) with \(z\in\Gamma,\ k\in K\).
Since
\[
 \|z\|^2+\|z-k\|^2=2\|z-k/2\|^2+\|k\|^2/2,
\]
the product of the two square-root weights gives width \(\sqrt2s\) on \(\Gamma-k/2\) and width \(\sqrt8s\) on \(K\).
The centered maximum applies even when \(k/2\notin\Gamma\).
Nonnegativity permits the rearrangement and Gaussian decay gives finite sums.
It follows that \(\sum_C b_C^2\le\Theta_{\sqrt8s}(K)U\).
Cancelling \(U>0\) gives \(U\le\sqrt{\Theta_{\sqrt8s}(K)}V_0\), exactly the lower bound of (H).
Neither direction uses the automorphisms.

### The congruence lattice and the loss

The surjective difference map \((x,y)\mapsto\bar y-A\bar x\) gives index and covolume \(q^d\), hence mean slope \((\log q)/2\) in rank \(2d\).
An additive identification commutes with integer scalars.
Under \(S=X\oplus Y\) the difference transforms by the invertible reduction of \(Y\), giving \(S\Gamma=\Gamma\) for composite \(q\) as well.
The sum metric preserves normality and \(\Gamma\) has the full rational span.
Coprimality of \(Q,R\) gives the two projections as rational polynomials in \(S\).
Simplicity of the summands then leaves only the axes as proper nonzero invariant rational spaces.
Their intersections are the \(qL_i\), of slope \(\log q\).
An interior vertex has initial mean strictly below the overall mean by strict increase of the segment slopes.
Consequently every proper cut has \(r_i\ge1\), so v1 (1) bounds the range by \(E(S)=m_1+m_2=M\), also for a single segment.
This extends the argument of v7 beyond prime powers without using a rational lift.

Taking twice (D) for \(\Gamma\) at width \(\sqrt2s\) gives \(\log(1+2s^2/q)+M^2/8\) per \(d\).
The denominator in the upper bound of (H) is at least \(s^d\) by the zero frequencies, giving (E).
On \(L_i\) irreducibility alone excludes invariant cuts, so v1 (2) and mean zero give \(\lambda(qL_i)\ge\log q-m_i\).

I checked the mass part of v5 (3) used here.
For its trace quotient the mass away from the origin is \(O_L(e^{-c/t})\) as trace \(t\downarrow0\) by splitting the exponent at the shortest nonzero length, for some \(c>0\).
At infinity the log mass grows at most logarithmically.
Thus the positive quotient maximum \(\Phi\) is attained away from zero by upper semicontinuity.
The same fixed-image variation for that quotient gives \(\pi W_E^{-1}\Sigma W_E^{-1}=\Phi I_E\), again forcing full span there.
The density argument gives curvature at least \(4\pi\Phi I_E\), hence in dimension \(k>0\),
\(1\le e^{-k\lambda(L)}(2\Phi)^{-k/2}\).
Testing the scalar matrix of trace \(rs^2\) in rank \(r\) therefore gives \(\log\Theta_s(L)\le rs^2e^{-2\lambda(L)}/2\).
This also follows directly from (B) and \(\log(1+x)\le x\).

The two bounds in (H) put \(d^{-1}\log(U/V_0)\) between zero and \((2d)^{-1}\log\Theta_{\sqrt8s}(K)\).
Factoring over \(qL_1,qL_2\) gives at most \(4ds^2 e^{2m_i}/q^2\) in each log mass before division by \(2d\).
The final bound is therefore \(2s^2(e^{2m_1}+e^{2m_2})/q^2\).
At the specified parameters the coefficient is \(1/2048\).
Since \(0\le m_i\le M\), the bound lies in \([1/1024,e^{2M}/1024]\).
Only this last bound is asserted to converge to \(1/1024\).

### Powered orders and the unrestricted implication

Positivity of \(\mu\) is explicit and also follows from [Kronecker's argument](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm).
At measure one, repeated squaring of the full conjugate list keeps the monic integral coefficients in a fixed binomial box.
A repeated multiset makes every nonzero root torsion by iterating the matching permutation.
Preservation of degree makes the two full powered lists the distinct conjugates of their generators.
Their total logarithmic measures \(512\mu,1024\mu\) are different.
For powering by two the universal monic coefficient map has entries \(c_i^2+2H_i(c)\) with integral \(H_i\), by elementary symmetric functions and reduction modulo two.
It fixes integral inputs modulo two and gains one digit on differences divisible by \(2^u\) for \(u\ge1\), by expanding the squares.
The initial congruence and nine gains give equality of the two monic polynomials modulo \(2^{10}\), regardless of repeated residue roots.
Monic division gives free power bases and the same reduced polynomial presentation.
Identifying the variables intertwines multiplication, and the unit constant terms give integral inverses.
The embeddings have full rank by separability, with real scalars and complex similarities on orthogonal blocks.
Separate rescaling to covolume one preserves normality and the abstract residue maps.
This verifies existence of an admissible pair, while the bounds apply to every admissible realization.

For \(0<\mu\le1/30720\), \(M=1536\mu\le1/20\), \(M^2/8\le1/3200\), \(2s^2/q=1/2\) and \(\sqrt2s=\sqrt{512}\).
The exponential series gives \(e^{M^2/8}\le3200/3199<16/15\), so the bound in (E) is at most \(300/3199<1/10\) and tends to \(3/32\) as \(\mu\downarrow0\).
For the mass, expanding \(\log((1+x)/(1-x))\) at \(x=1/5\) and using \(2j+1\ge5\) from \(j=2\) onwards gives
\[
 \log(3/2)+1/3200
 \le 2(1/5+1/375)+1/7500+1/3200
 =97387/240000<0.406.
\]
Both strict separations hold at the endpoint.
Compared with v7, the sufficient affinity threshold decreases from \(9^{-d}\) to \(10^{-d}\), and the previous log mass bound per \(d\) at these parameters was \(e^{2M}/2\).

If the unrestricted gap fails, take nonzero integer polynomials with positive total logarithmic measures tending to zero.
Remove zero roots and factor with multiplicities and content.
The absolute content and each primitive factor's absolute leading and nonzero constant coefficients are bounded by the total multiplicative measure.
Eventually it is below two, so all these integers have absolute value one and multiplicativity gives a unit factor with positive logarithmic measure.
Constants and pure monomials cannot contribute such small positive logarithms.
For a power lowering degree, put \(F=\mathbb Q(\alpha^b)\), \(e=[\mathbb Q(\alpha):F]>1\), \(\eta=N_{\mathbb Q(\alpha)/F}(\alpha)\) and \(h=[F:\mathbb Q(\eta)]\).
The norm is a unit of degree \(d/(eh)\).
The \(e\) extensions of each embedding of \(F\) have a common modulus on \(\alpha\), since their \(b\)-th powers coincide.
Grouping them and counting the \(h\) repetitions of each norm conjugate gives \(m(\alpha)=h\,m(\eta)\).
Degree drops strictly and the logarithmic measure stays positive without increasing.
Iteration therefore gives all-power degree preservation in the required existence sense.

The endpoints eventually have multiplicative measure below the real root \(\theta>1\) of \(x^3-x-1\).
They are nonzero algebraic integers different from one, so Smyth's theorem gives reciprocity at the endpoint.
Thus there is a sequence of the precise kind in v8 with \(\mu\to0^+\).
Every infinite subsequence eventually enters the strict range, uniformly in degree and all choices of realization and identification.
Either lower bound on that subsequence would contradict its own upper bound, even if the alternative varies by term.
The mass test uses the direct estimate on \(\Gamma\).
No converse conversion without the factor in (H) is needed.
The universal existence assertion remains open.

### Source completeness and scope

I checked [RS17, arXiv:1502.04796v3](https://arxiv.org/pdf/1502.04796v3#page=3), p. 1, Theorem 2.1 and its proof on pp. 3–4, Proposition 3.1, (6)–(7) and Corollary 3.2 on p. 5.
The normalization, sum and difference argument and centered covariance comparison agree with the locally proved inputs.
I checked [LRR26, arXiv:2610.29238v2](https://arxiv.org/pdf/2610.29238v2#page=11), Lemma 2.5 on p. 8, Lemmas 3.2–3.3 on pp. 11–12, Lemma 3.4 including Claim I and (3.7)–(3.8) on pp. 12–13, and the density and integration steps of Theorem 1.1 on pp. 14–15.
The source's Lemma 3.4 assumes covolume at most one, and its full lift uses weak stability of the dual.
The local proofs establish attainment and the needed support identities at general covolume.
Only the full-rank positive definite comparison on the image enters the density argument.
The log determinant term, exact value of \(g(0)\) used in (C) and removal of the trace penalty were checked above as local steps.

I checked [Gra84, §1, pp. 605–610](../../literature/pdf/Gra84.pdf#page=7), including Lemma 1.15 on p. 608, against the filtration and [finite fibres](../literature/Gra84/Yin_U001.md#finite-fibres).
The exterior lattice determines saturation and index and need only have finite fibres.
[Tay92, April 2021 edition, Chapter 5, pp. 28–31, Theorem 5.2](../../literature/pdf/Tay92--april2021.pdf#page=38) supplies a common apartment after refining rational flags to maximal ones.
These are attributions for locally justified steps.
The quantitative crossing estimate needs the additional integral and metric argument.
I accept [Smy71, theorem on p. 169](../../literature/pdf/Smy71.pdf#page=1) at statement and applicability depth, also checking [Smy08, §5.1, pp. 327–328, (15)](../../literature/pdf/Smy08.pdf#page=7).
The measure is the full product with no degree root.
I did not re-audit the 1971 proof or the full external works.
I found no unresolved source issue affecting this argument.

After the direct checks I compared [R1491](Yin_R_G1491_v1.md#finding) with its [source correction](Yin_R_G1491_v1.md#source-recheck), [R1584](Yin_R_G1584_v1.md#finding), [R1587](Yin_R_G1587_v1.md#finding) and [R1126](Yin_R_G1126_v1.md#finding) at the interfaces used above.
The [transform](Yin_R_G0786_v1.md#primitive-model-current-independent), [periodization](Yin_R_G1462_v1.md#finding), [coefficient contraction](Yin_R_G0562_v1967.md#finding) and [norm descent](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) records agree there.
The last of these is self-review.
No entropy, discriminant or digit obstruction from v7, or unproved window assumption from G0911, is required.
The strategy supplies context only.
This review covers the identified v8 and the specified uses of earlier materials, with no novelty, formalization or later-version claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Full statement](../../claims/Yin_C_G0926_v8.md#statement) | All hypotheses, definitions, conclusions, applications and limits of this revision. |
| [Finding](#finding) | [Ratio and volume](../../claims/Yin_C_G0926_v8.md#determinant-ratio) | Zero matrix, support, all sublattice ranks, covolumes and maximum. |
| [Finding](#finding) | [Determinant bound](../../claims/Yin_C_G0926_v8.md#determinant) | (B) for every positive scale allowed by the least slope and every positive semidefinite shape. |
| [Finding](#finding) | [Variational identity](../../claims/Yin_C_G0926_v8.md#variational-identity) | (C) for every nonzero lattice, including singular shapes and the scalar example. |
| [Finding](#finding) | [Slope bounds](../../claims/Yin_C_G0926_v8.md#slopes) | Both inequalities of (D), multiplicities, range and constants. |
| [Finding](#finding) | [Affinity](../../claims/Yin_C_G0926_v8.md#affinity) | Residue laws, normalization and both comparisons for every integer \(q\ge2\). |
| [Finding](#finding) | [Matched cosets](../../claims/Yin_C_G0926_v8.md#matched-cosets) | Orthogonal metric, congruence kernel and product fibres. |
| [Finding](#finding) | [Automorphism estimate](../../claims/Yin_C_G0926_v8.md#affinity-upper) | (E) under the distinct irreducible normal hypotheses and finite intertwining. |
| [Finding](#finding) | [Two-sided comparison](../../claims/Yin_C_G0926_v8.md#affinity-comparison) | Both bounds in (H) without automorphisms, with their exact denominators. |
| [Finding](#finding) | [Determinant proof](../../claims/Yin_C_G0926_v8.md#optimization) | Entire proof of (C) and (B), attainment with penalty, covariance, integration, limits and scaling. |
| [Finding](#finding) | [Graded proof](../../claims/Yin_C_G0926_v8.md#graded) | Quotient fibres, semistable pieces, Taylor estimate and variance. |
| [Finding](#finding) | [Fibre proof](../../claims/Yin_C_G0926_v8.md#fibres) | Full proof of (H), both Hölder steps, ordered pairs, widths and cancellation. |
| [Finding](#finding) | [Gluing and loss](../../claims/Yin_C_G0926_v8.md#gluing) | Composite moduli, invariant cuts, (E), factorization of the loss bound, constants and limit. |
| [Finding](#finding) | [Fixed powers](../../claims/Yin_C_G0926_v8.md#threshold) | Realizations, numerical endpoints, limiting bound, both subsequence tests and unrestricted implication. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0926_v8.md#scope) | Mathematical provenance, source reliance, comparison with v7 and unresolved lower bounds. |
| [Finding](#finding) | [Slope conventions](../../claims/Yin_C_G0926_v1.md#statement) | Primitive lattices, normality, expansion and (1)–(2) on each required lattice. |
| [Finding](#finding) | [Canonical filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive minima, submodularity, quotient metrics, semistability and dual wedge estimates. |
| [Finding](#finding) | [Crossing ranks](../../claims/Yin_C_G0926_v1.md#crossings) | Simultaneous estimate, extremal integral component and orthogonal compression. |
| [Finding](#finding) | [Two summands](../../claims/Yin_C_G0926_v1.md#graph) | Index and exclusion of invariant vertices at the finite identification only. |
| [Finding](#finding) | [Monogenic orders](../../claims/Yin_C_G0926_v1.md#powers) | Power bases and normal realizations only. |
| [Finding](#finding) | [Gaussian comparisons](../../claims/Yin_C_G0926_v5.md#statement) | Conventions and mass input from (3) only. |
| [Finding](#finding) | [Gaussian laws](../../claims/Yin_C_G0926_v5.md#gaussians) | Width, dual lattice in the span, translates and rank zero. |
| [Finding](#finding) | [Covariance convention](../../claims/Yin_C_G0926_v5.md#probabilities) | Centered covariance and ordinary real trace. |
| [Finding](#finding) | [Matrix mass](../../claims/Yin_C_G0926_v5.md#slope) | Least slope, image support, pseudoinverse and scalar mass bound (3). |
| [Finding](#finding) | [Duality and covariance](../../claims/Yin_C_G0926_v5.md#duality) | Unfolding, convergence, centered maximum, scalar bounds and comparison under shifts. |
| [Finding](#finding) | [Trace quotient](../../claims/Yin_C_G0926_v5.md#optimization) | Semicontinuity, attainment, variation, density and upper estimate giving the mass part of (3). |
| [Finding](#finding) | [Residue laws](../../claims/Yin_C_G0926_v7.md#statement) | Definitions and the earlier upper comparison (12) in its own scope. |
| [Finding](#finding) | [Finite gluing](../../claims/Yin_C_G0926_v7.md#gluing) | Kernel, axes, mean and range, and matched upper bound. |
| [Finding](#finding) | [Powered orders](../../claims/Yin_C_G0926_v7.md#powers) | Full degree, monic presentations, normal metrics and intertwining. |
| [Finding](#finding) | [Earlier threshold](../../claims/Yin_C_G0926_v7.md#threshold) | Fixed parameters and earlier sufficient affinity bound for comparison. |
| [Finding](#finding) | [Power congruence and descent](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) at the indicated powers, factor selection and unrestricted reduction. |
| [Finding](#finding) | [Coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits) | One binary digit gained per iteration with arbitrary residue multiplicities. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Unit, degree and total measure of each norm and termination in existence scope. |
| [Finding](#finding) | [Gaussian transform](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | One-dimensional integral, Fourier sign and scale only. |
| [Finding](#finding) | [Periodization](../../claims/Yin_C_G0914_v26.md#uniform) | Unfolding and covolume normalization only. |
| [Finding](#finding) | [Exterior lattice](../literature/Gra84/Yin_U001.md#finite-fibres) | Saturation and finite fibres in Lemma 1.15. |
| [Finding](#finding) | [Kronecker](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Positivity for nontorsion units by bounded coefficients only. |
| [Finding](#finding) | [Reciprocity](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Nonreciprocal gap and normalization in §5.1, (15). |
| [Finding](#finding) | [Primary theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Exact statement and applicability at the descended unit. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted polynomial domain, total measure and sufficient implication only. |
| [Finding](#finding) | [Individual objective](../../tasks/Yin_T_G0001_v1.md#contract) | Positive-gap question and normalization only. |
