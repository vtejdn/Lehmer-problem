---
author: Yin
---

# Independent review of the first failure of Toeplitz positivity

<a id="finding"></a>
## The positive extension scale and the order of a negative principal submatrix

At 2026-12-11T09:48 an agent for Yin independently reviewed all four sections of G0147 v173.
The reviewer received the frozen candidate and assignment without proof-development discussion, author explanations or an earlier finding about v173, and had no part in developing the proof.
The first indefinite cutoff, approximation on its fixed multiples, eventual positivity at every bounded submatrix order, and quantitative lower bound at the mass-four profile follow under the stated hypotheses.

The residual positive-index data are integral, their fixed coefficients stabilize at the Fourier coefficients of \(D\), and the zero-index value is the mass of \(D\,dm\).
The reciprocal return root is a genuine disk pole of \(K_i^0\), and the atomic transform subtracted from its positive-index series has only circle poles.
Consequently the residual series has radius less than one, and its coefficients are unbounded in absolute value for each input.
A sufficiently large off-diagonal entry outweighs both identical diagonal entries of the corresponding two-coordinate test.
Before the first discrepancy all entries are moments of \(D\,dm\), whose Gram matrices are positive semidefinite.
This proves finiteness of \(n_i,N_i\), divergence of \(n_i\) and \(n_i\le N_i\).

For an arbitrary positive comparison prefix the matching residual moments and the fixed total mass imply \(\eta_i\Rightarrow D\,dm\) by trigonometric approximation.
Thus \(\xi_i=\eta_i+\gamma\) is positive, has mass \(2(q+1)\) and converges to \(\mu\).
Expanding the Fejér square gives \(A(j)=(q+1)j+\sum_{\ell=1}^{j-1}(j-\ell)\widehat\xi_i(\ell)\).
The fixed-norm transform identity then gives the positive-index correction \(t_i(1-A(j))\) throughout the prefix.
The true zero-index mass has the additional \(t_i\), so its integral of \(|S_L|^2\) is \(2A(L)+t_iL^2-2t_iB_L\).
The central-third sum of \(A(L)\le2A(j)+2A(L-j)\) gives \(B_L\gg L^2 A(L)\) with an absolute constant for any positive comparison measure.

For \(\gamma(\{1\})=0\), the normalized weighted sum of \(|S_j|^2\) tends uniformly to \(|1-v|^{-2}\) on closed arcs away from one.
Indeed the constant part of \(L^{-2}\sum_{j=1}^{L-1}(L-j)(2-v^j-v^{-j})\) tends to one, and the oscillating terms vanish uniformly there by geometric summation.
Nonnegative continuous cutoffs and weak convergence give \(\liminf 2B_L/L^2\ge\int|1-v|^{-2}d\mu\), allowing an infinite integral.
The latter strictly exceeds one even at \(q=1\), since the integrand is at least \(1/4\) and strictly exceeds \(1/4\) on a set of positive continuous mass.
If \(b=\gamma(\{1\})>0\), its contribution to \(B_L\) alone is \((b/2)\sum_{j<L}(L-j)j^2\), of order \(bL^4\).
In either case \(2B_L-L^2\) eventually exceeds a positive \(\mu\)-dependent multiple of \(B_L\).
The positivity inequality now forces \(A(L)>0\), and the central-third inequality gives \(t_iL^2=O_\mu(1)\).

For \(b>0\), fix a subsequential limit \(u\) of \(t_i\lfloor L/3\rfloor^2\), and put \(l=\lfloor L/3\rfloor\).
For each fixed \(r\in\mathbb Z\) and \(h=1,2\), the index \(j=hl+r\) lies in the matched prefix eventually.
The positive measures \(\xi_i-b\delta_1\) have a limit without an atom at one, so the bounded kernels \(|S_j|^2/j^2\), tending uniformly to zero away from one, have vanishing integrals against them.
Hence \(A(j)/j^2\to b/2\).
In the comparison joint law of \((v,v^l)\) the part over \(v=1\) is exactly \(b\delta_{(1,1)}\), since the remaining first marginal gives that point zero mass.
The prefix identity at all offsets \(r\) subtracts \(buh^2\delta_1/2\) from the first-coordinate projection weighted by the second coordinate to power \(h\).
Both limiting first marginals are \(\mu\), so the true conditional moments there are \(1-u/2\) and \(1-2u\).
Their substitution in \(6-8\operatorname{Re}\mathbb E(y)+2\operatorname{Re}\mathbb E(y^2)\) gives zero, forcing \(y=1\) by the nonnegative fourth power and then \(u=0\).
This yields \(t_iL^2\to0\) for that branch.

The Abel bound from v161 applies to the true positive measures on all \(|j|\le CL\).
Its \(O_C(L^2)\) bound suffices when \(b>0\), and the absence of a limiting atom at one gives \(o_C(L^2)\) when \(b=0\).
The true moments consequently differ from the integral comparison germ by \(o(1)\) uniformly at positive indices in each such window.
The normalized Fejér kernel centered at a torsion atom captures its full limiting mass in \(\xi_i\), as the other torsion atoms are separated and the weak limit of \(\eta_i\) is diffuse.
Its coefficients have absolute sum one and use only indices \(|j|<L\), where the true and comparison moments differ uniformly by \(o(1)\), including the zero-index error \(t_i\).
Thus its integral against the true measure has the same limit.
The localization bound of v161 gives conjugate arcs of radii \(o(1/L)\) carrying those masses, simultaneously at the finitely many atoms.
Across \(|j|\le CL\), the removed arc masses then contribute \(\widehat\gamma(j)+o(1)\), giving the required approximation by positive restrictions, with the residual mass also correct at zero.

At \(L=N_i\), the block through index \(L-1\) is positive semidefinite by minimality.
For its Gram vectors the equality of the two translated Gram matrices preserves the norm of every linear combination, so the shift is well defined on the quotient even when the matrix is singular.
Its domain and range have equal dimensions and their orthogonal complements in the full Gram space have equal dimensions as well.
A unitary extension therefore exists, and its powers applied to the first vector give each prescribed Gram vector through \(L-1\).
The resulting spectral measure has the required mass and the real prescribed moments, so conjugation symmetrization preserves them.
This supplies the comparison at \(N_i\), with \(N_i\log\tau_i=O_\mu(1)\) by \(t_i\ge(\log\tau_i)^2\).
For any bounded number of indices the residual entries are uniformly bounded integers.
A negative matrix recurring on a subsequence would be the entrywise limit of positive Gram matrices of that fixed size, a contradiction.
The finiteness of the list of possible integer matrices gives the simultaneous assertion for all such submatrices.

For \(D=4,\gamma=0\), the true nonzero-index moments at \(j<n\) are exactly \(t_i(1-2j)\).
The normalized Fejér square of order \(n\) centered anywhere therefore has integral \(O(1/n+t_i n)=O(1/n)\), since \(n\le N\) and \(t_iN^2=O(1)\).
The sine quotient gives an absolute positive lower kernel bound on the central arc of radius \(1/n\), proving the stated local mass estimate at every center.
In the Abel estimate the central arc around one contributes \(O_C(N^2/n)\).
On either side the arc whose nearest endpoint is at angle \(a/n\), for \(1\le a\le\pi n\), has mass \(O(1/n)\) and kernel bounded by \(O_C(Nn/a)\).
Summing gives \(O_C(N\log(2n))\), in addition to the central contribution and the \(O_C(N)\) initial-coefficient correction.
Multiplication by \(t_i/2\) gives the asserted discrepancy \(O_C(1/n+\log(2n)/N)\), including the smaller diagonal error \(t_i\).

Inside any principal submatrix having a negative eigenvalue, choose one minimal by inclusion.
All its proper principal minors are nonnegative, so its full determinant is negative by the principal-minor criterion.
Interlacing rules out two negative eigenvalues, and the nonzero integer determinant rules out a zero eigenvalue.
Its single negative eigenvalue \(-a\) satisfies \(a\le s\delta_i\), because the operator norm of an entrywise error bounded by \(\delta_i\) is at most \(s\delta_i\).
For \(a>1\) this already forces \(s\gg_C n/\log(2n)\).
For \(0<a\le1\), the remaining \(s-1\) eigenvalues have sum \(4s+a\) by the exact diagonal entries.
Their product is at most \(4^{s-1}\bigl(1+(4+a)/(4(s-1))\bigr)^{s-1}\le4^{s-1}e^{5/4}\).
The lower bound one on the absolute determinant gives \((s-1)\log4+\log s\ge\log n-O_C(\log\log(3n))\).
For \(s\le\log(2n)/\log4\) the term \(\log s\) is absorbed by the stated error, and larger \(s\) already meet the lower bound.
The bound for this minimal submatrix applies to every matrix containing it.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [First index of failed positivity](../../claims/Yin_C_G0147_v173.md#index) | Entire statement, existence and ordering of the two indices, all fixed multiples and orders, and the quantitative mass-four conclusion. |
| [Finding](#finding) | [Arbitrary positive comparison prefix](../../claims/Yin_C_G0147_v173.md#comparison) | Exact kernel identity, uniform absorption, both cases at one, joint conditional moment transfer, Abel estimates and removal of the actual atom masses. |
| [Finding](#finding) | [Toeplitz extension at the threshold](../../claims/Yin_C_G0147_v173.md#threshold) | Singular and nonsingular Gram blocks, unitary extension, symmetrized spectral measure, and simultaneous eventual positivity at bounded orders. |
| [Finding](#finding) | [Logarithmic lower bound on submatrix size](../../claims/Yin_C_G0147_v173.md#logarithmic) | Uniform local mass, quantitative window, operator norm, signs and multiplicities of eigenvalues, integer determinant and both eigenvalue-size branches. |
| [Finding](#finding) | [Fixed-norm limiting measure](../../claims/Yin_C_G0147_v157.md#density) | Matched sign, total mass, true transform and nonzero continuous mass away from the point \(-1\). |
| [Finding](#finding) | [Residual integer moments](../../claims/Yin_C_G0147_v164.md#window) | Fixed-index stabilization, the first discrepancy, symmetry, and actual disk pole after subtracting the finite torsion transform. |
| [Finding](#finding) | [Arbitrary-prefix Fejér estimate](../../claims/Yin_C_G0147_v170.md#prefix) | Central-third comparison of the Fejér energies and uniform kernel limit on closed arcs away from one at arbitrary mass. |
| [Finding](#finding) | [Atom test, Abel kernel and localized restrictions](../../claims/Yin_C_G0147_v161.md#prefix) | Conditional fourth moment, true-measure convolution through every fixed multiple, kernel gap off shrinking arcs and removal of torsion masses. |
