---
author: Yin
---

# Independent review of long real recurrences in C933 v114

## Finding

At 2026-12-26T06:14 UTC I found the full [C933 v114 argument](../../claims/Yin_C_G0933_v114.md#statement) mathematically supported.
I found no gap in (1)–(7), the Salem implication or the assertions about the choice of lift.
The same subgroup \(H_x\) controls the initial determinant and the pressure estimate even when it is a proper subgroup of \(K_n\).
The conclusion in (4) concerns the length of every covering interval and gives no corresponding lower bound on the number of errors.
This is an intermediate proof review with no Claim assessment or Task verdict.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh context and took no part in developing or repairing the proof.
I received the fixed candidate and v113 hashes, the assignment, the original objective and the main agent's startup facts.
I verified SHA-256 `6CD63C0908B64EB53A312922B11EC6A02928D000E07E20A2C2CAC8A988E54746` for the entire 9,500-byte working candidate, lines 1–162.
I formed my initial findings from the candidate and the mathematical passages of its inputs before consulting prior decisions, review findings, bindings and source inspection evidence.
I used no development dialogue, author defense, drafts, profiles or coordination lists.

### The two lattice indices

If any root were a root of unity, irreducibility over \(\mathbb Q\) would give \(P\mid X^k-1\) for some \(k\), contradicting \(\mu>0\).
Thus \(P(S)\) is invertible over \(\mathbb R\), since the eigenvalues of \(S\) are the \(n\)-th roots of unity, each once.
The map \([t]\mapsto [P(S)t]\) identifies \(K_n\) with \(\mathbb Z^n/P(S)\mathbb Z^n\), with inverse \([a]\mapsto[P(S)^{-1}a]\).
Changing either representative changes its image by an element of the corresponding relation lattice.
Taking the index and factoring over the shift eigenvalues gives
\[
 |K_n|=|\det P(S)|=\prod_{P(\beta)=0}|1-\beta^n|
 \le 2^d\prod_\beta\max(1,|\beta|)^n=2^d e^{n\mu}.
\]
In particular every coordinate of \(x\) has finite additive order, so every real representative is rational.
A cyclic shift preserves \(E,D\) and preserves \(H_x\) itself since the inverse shift is also a nonnegative power of \(S\).

Monicity determines the next entry from the preceding \(d\) entries both over the reals and modulo one.
Thus \(a_j=u_j\) throughout the given block and \(a_j\bmod 1=x_{j\bmod n}\) for all \(j\ge0\), without imposing periodicity on the real extension.
The functional \(\ell(X^j)=a_j\) annihilates \(X^jP\) for every \(j\ge0\), hence descends to \(\mathbb Q[X]/(P)\).
Some initial value is nonzero modulo one, since otherwise the forward recurrence would give \(x=0\).
Choose \(c\) with \(\ell(c)\ne0\).
For each nonzero class \(h\) the class \(h^{-1}c\) pairs with \(h\) to give \(\ell(c)\), since the quotient is a field.
This proves nonsingularity of \(M\), and reduction of the two monomials gives \(v_i^{\mathsf T} M v_j=\ell(X^{i+j})\).

For \(z\in\mathbb Z^d\), let \(F_z(X)=\sum_{j<d}z_jX^j\).
The vector \(Mz\bmod1\) is the initial \(d\)-tuple of \(F_z(S)x\).
Monic division over \(\mathbb Z\) makes \(z\mapsto F_z(S)x\) onto \(H_x\), and the initial tuple determines the point.
Consequently \(\mathbb Z^d/\{z:Mz\in\mathbb Z^d\}\simeq H_x\).
A basis matrix \(B\) of this finite-index kernel has \(|\det B|=|H_x|\), while \(MB\) is integral and nonsingular.
Hence \(|H_x|\,|\det M|\ge1\), exactly (6).

### Gram determinant and Hankel norm

For \(0\le r<d\), \(v_{kd+r}=A^{kd}e_r\), giving the asserted blocks of \(V\) and the initial identity block.
The root evaluation vectors \((1,\beta,\ldots,\beta^{d-1})^{\mathsf T}\) are eigenvectors of \(A^{\mathsf T}\).
The roots are distinct in characteristic zero, so these vectors form a basis.
Orthogonalizing in order preserves the nested invariant spans and gives a unitary \(U\) with \(T=U^*A^{\mathsf T}U\) upper triangular.
The stack \((I_b\otimes U^*)VU\) has blocks \(T^{kd}\) and Hermitian Gram matrix \(U^*GU\), since \(V\) is real.
For column \(i\), projection off earlier columns cannot change row \(i\) of any block, where all earlier columns vanish.
Its squared residual norm is therefore at least \(\sum_{k=0}^{b-1}|\beta_i|^{2kd}\).
Multiplication gives (7), with \(b\) from each of the \(d-s\) circle roots, at least one from each interior root and a combined \(e^{2(b-1)d\mu}\) from the exterior roots.
This includes \(b=1\) and \(s=d\).

Since \(2m\le L\), even the largest Hankel index \(2m-2\) is inside the block.
The pairing identity gives \(W=VMV^{\mathsf T}\).
In a real factorization \(V=QR\) with \(Q^{\mathsf T}Q=I_d\), put \(J=RMR^{\mathsf T}\).
Taking the trace of \(W^{\mathsf T}W\) cancels both pairs \(Q^{\mathsf T}Q\), so
\[
 m E(u)\ge \|W\|_F^2=\|J\|_F^2\ge d|\det J|^{2/d},
 \qquad |\det J|=|\det M|\det G .
\]
The first bound counts at most \(m\) occurrences per index.
The last norm bound follows by multiplying the squared orthogonal residual lengths of the \(d\) columns and bounding their product by the \(d\)-th power of the mean squared column norm.
Inserting (6) and (7) gives
\[
 E(u)\ge b^{\,2(d-s)/d-1}
 \exp\!\left(\frac2d\big(2(b-1)d\mu-\log|H_x|\big)\right).
\]
Since \(L<2(b+1)d\) and \(\mu>0\), this implies (1), including \(L=2d\).
At \(L=n\) the order bound above costs \(2\log 2\) in the logarithm and the length loss costs \(8\mu\), giving (2).

For the stated Salem sequence \(s=2\), \(b\asymp d\), \(b^{-4/d}\to1\) and \(e^{-8\mu}\to1\).
Every root is nonzero and nontorsion with minimal polynomial \(P\) of degree \(d\ge2\) eventually.
I accept Vou96, Corollary 2, at the statement scope of the local U inspection of §1 of arXiv:1211.3110v1, pp. 1 and 4.
In the source notation \(\mu=d\,h(\beta)>2/(\log(3d))^3\), so \(d\mu\to\infty\) and (2) forces \(\mu E(u)\to\infty\).
I relied on the U record of primary-source inspection and did not inspect the PDF or audit Voutier's proof.
The degree-one finite inequalities use no height theorem.

### The pressure input for the same point

I checked v113 (1) directly, including the normalization of \(Z_n(t)\) with Haar probability.
In v90 the integral is \(e^{-nt}Z_n(t)\), the probability of zero residue for coefficients given by differences of independent Poisson variables of mean \(t/2\).
Indeed the one-site characteristic function is \(\exp(t(\cos(2\pi u)-1))\), and integrating the integer characters selects zero.
Two zero residues concatenate to zero after multiplying the second by the appropriate power of \(X\).
Thus \(\log Z_n(t)\) is superadditive and bounded above by \(nt\).
Repeating any fixed block and allowing a bounded remainder proves \(\log Z_n(t)\le n p_P(t)\) for each fixed input before taking any sequence of polynomials.

For the law \(q\) in v113 the two Poisson means at each site are now \(\mu/4\).
The character \(y\mapsto\exp(2\pi\mathrm i(F(S)y)_0)\) is trivial on \(H_x\) exactly when \(F(S)x=0\), by testing on every shift of \(x\).
Averaging it for the difference of two independent words squares the one-word characteristic function in modulus.
Writing \(C(y)=n-D(y)\) and \(S_x^*=\sum_{y\in H_x}\exp(\mu C(y))\) gives
\[
 \sum_y q_y^2=e^{-n\mu}S_x^*/|H_x|,
 \qquad \sum_y q_y C(y)=n e^{-\mu D(x)/2}.
\]
The second equality uses every coordinate of \(x\) once for each output coordinate.
Convexity for \(\exp(\mu C/2)\), squaring and Cauchy–Schwarz give
\[
 n\mu e^{-\mu D(x)/2}\le -n\mu-\log|H_x|+2\log S_x^* .
\]

For \(N=n+d\), the observation ellipsoid in v113 has \(\sum_{j<N}|v_j^{\mathsf T}u|^2\le1/256\).
It projects injectively by the initial identity block.
In an overlap the coordinates of \(((A^{\mathsf T})^n-I)(u-u')\) are integers because both centers are fixed modulo one.
The observations at \(j,n+j\) on both offsets give modulus at most \(4/16<1\) for each coordinate.
Absence of torsion roots then forces equal offsets and equal centers.
Evaluating the columns \(v_j\) at the distinct roots gives rows \((\beta^j)_{j<N}\).
The squared modulus of the evaluation determinant is the absolute nonzero integral discriminant, hence at least one.
The product of row norms therefore bounds the square root of the observation Gram determinant by \(N^{d/2}e^{N\mu}\).
The cube of side \(1/(8\sqrt d)\) fits in the ball of radius \(1/16\), and averaging opposite offsets loses at most \(2\pi^2/256\) in the cosine sum.
Integration over the disjoint translates gives
\[
 \log S_x^*\le n p_P(\mu)+n\mu+B_{n,d},
 \qquad B_{n,d}=d\mu+\tfrac d2\log(n+d)+d\log(8\sqrt d)+\pi^2\mu/128.
\]
Thus for every relevant period,
\[
 \frac{\log|H_x|}{n\mu}\le 1-e^{-\mu D(x)/2}+\epsilon,
 \qquad \epsilon=\frac{2p_P(\mu)}{\mu}+\frac{2B_{n,d}}{n\mu}.
\]
No prime-period estimate, bounded exterior multiplicity or lower bound on \(|H_x|\) enters this step.

### The limiting assertions and the error interval

The hypotheses imply \(n\to\infty\), \(d/n\to0\) and \(\log n=o(n\mu/d)\).
For \(d\le n\) the two logarithmic terms in \(B_{n,d}\) total \(O(d\log(2n))\).
The other terms divided by \(n\mu\) give \(d/n+\pi^2/(128n)\), so \(\epsilon=o(1)\) uniformly in the point.
Since \(x\ne0\), \(E(u)>0\).
Using \((1-2s/d)\log b\ge-\log n\) in (1) gives
\[
 \frac Ln+e^{-\mu D(x)/2}
 \le 1+\epsilon+\frac{4d}{n}
       +\frac{d}{2n\mu}\big(\log^+ E(u)+\log n\big),
\]
which proves (3) even when \(E(u)<1\).

For any centered choice, including half-integer ties, \(E(u)\le n/4\) makes the logarithmic error negligible.
Also \(1-\cos t\le t^2/2\) gives \(D(x)\le 2\pi^2 E(u)\), so \(e^{-\mu D(x)/2}\ge e^{-\pi^2 C}\) under the stated energy bound.
The integer residual \(P(S)u\) cannot vanish everywhere by real invertibility and \(x\ne0\).
Move a containing interval to the last \(w\) positions.
For \(w\le n-d\) there are \(n-w\) initial zero equations, and \(L=\min(n,n-w+d)\) satisfies \(L-d\le n-w\) and \(L\ge2d\) eventually.
This covers \(w\le d\) by capping at \(n\) and gives \(L=2d\) at \(w=n-d\).
Now \(1-w/n\le L/n\) gives (4) from (3).
For \(w>n-d\) use \(w/n>1-d/n\).
All errors here are uniform over the intervals.

For any lift \(v\) with \(L=n\), the same \(D(x)\) and \(H_x\) give directly from (1)
\[
 \log E(v)\ge 2\big(e^{-\pi^2 C}-\epsilon\big)\frac{n\mu}{d}
                 -8\mu-\log n .
\]
Both losses are \(o(n\mu/d)\), proving (5) without a size restriction on \(v\) or any agreement of starting positions.
Such a lift is obtained by advancing arbitrary initial representatives through position \(n-1\).
The remaining \(d\) equations can involve wraparound.
Changing a lift by \(z\in\mathbb Z^n\) changes the residual by \(P(S)z\).
For example, for \(P=X-2\), \(n=4\), the lift \((1,2,4,8)/3\) has \(L=n\) and \(|H_x|=3<15=|K_n|\).
Its centered lift \((1,-1,1,-1)/3\) has smaller norm and all four cyclic residuals nonzero.
The argument leaves open the existence of low-cost points with sufficiently small subgroup and widely spread errors.

### Applicability of the recorded evidence

I verified the supplied predecision SHA-256 `A87D4AA00BEE9BE804A78464B40584BA4F1F38FBB3669854488849C27BEF6E87` of v113 both as the initial whole file and as the first 12,705 bytes after its assessment was appended.
The selected decision and R2128 cover the finite estimate and order formula used here.
The v90 and v111 prefixes match R2039 and R2127 at their stated lengths.
I checked the elementary normalization and averaging directly without importing the stronger limit theorem of v90 or a decaying inverse from v111.
The digest of the first 27,558 bytes of the current v66 differs from the one in R2008, and the v66 decision notes a later attribution.
I checked the current power basis, periodic coordinates and evaluation argument directly, using neither the earlier small-measure restriction nor the old packing radius.
The v86 prefix matches the digest in R2036.
Its reciprocal polynomial, transposed operator and prescribed resets supply historical context only.
The development attribution is taken as stated in v114.
I found no unresolved source or applicability issue for the mathematical uses above.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v114 statement](../../claims/Yin_C_G0933_v114.md#statement) | All hypotheses, choice of lifts, invariance, (1)–(2) and the conditional Salem assertion. |
| [Finding](#finding) | [Centered lift](../../claims/Yin_C_G0933_v114.md#cost) | Exact sequence hypotheses, quantifiers over points, intervals and lifts in (3)–(5). |
| [Finding](#finding) | [Initial determinant](../../claims/Yin_C_G0933_v114.md#initial) | Rational extension, nondegeneracy, the exact image of the initial tuple and lattice bound (6). |
| [Finding](#finding) | [Gram determinant](../../claims/Yin_C_G0933_v114.md#gram) | Stacked powers, unitary triangularization, preserved coordinates and both bounds in (7). |
| [Finding](#finding) | [Larger Hankel matrix](../../claims/Yin_C_G0933_v114.md#hankel) | Index range, isometry, determinant versus norm, floor loss, (1)–(2) and growth on the Salem scale. |
| [Finding](#finding) | [Error support](../../claims/Yin_C_G0933_v114.md#support) | Subgroup bound, vanishing errors, all lengths of covering intervals, constants in (3)–(5) and existence of a lift. |
| [Finding](#finding) | [Scope and provenance](../../claims/Yin_C_G0933_v114.md#scope) | Opening description, effect of rounding, role of the reset construction and limits for the original question. |
| [Finding](#finding) | [C933 v113 finite estimate](../../claims/Yin_C_G0933_v113.md#statement) | Periodic point, generated subgroup, cosine cost, pressure convention and (1) with its full error. |
| [Finding](#finding) | [C933 v113 order](../../claims/Yin_C_G0933_v113.md#order) | Finiteness, lattice index and (6) at every period, through the product formula only. |
| [Finding](#finding) | [C933 v113 characters](../../claims/Yin_C_G0933_v113.md#dual) | Character test on shifts, Poisson means, collision identity and the two appearances of the same exponential sum. |
| [Finding](#finding) | [C933 v113 volume](../../claims/Yin_C_G0933_v113.md#volume) | Extra observations, separation, row determinant, cube and symmetric integration at the required periods. |
| [Finding](#finding) | [C933 v113 decision](../../claims/Yin_C_G0933_v113.md#decision-periodic-generators-and-pressure) | Selection of the finite estimate, group order and R2128 on the unchanged body. |
| [Finding](#finding) | [R2128](Yin_R_G2128_v1.md#finding) | Independent finding and bindings on the supplied v113 digest for (1), (4)–(6) and their constants. |
| [Finding](#finding) | [C933 v66 Gram matrix](../../claims/Yin_C_G0933_v66.md#gram) | Ascending remainder columns and identity initial block, with \(V=V_m^{\mathsf T}\) and \(G=W_m\) in the two conventions. |
| [Finding](#finding) | [C933 v66 domain](../../claims/Yin_C_G0933_v66.md#statement) | Periodic shift convention, admissibility and restriction of the binary estimates. |
| [Finding](#finding) | [C933 v66 periodic points](../../claims/Yin_C_G0933_v66.md#periodic) | Inverse lattice and initial tuple, distinguishing the old separation radius. |
| [Finding](#finding) | [C933 v66 evaluation](../../claims/Yin_C_G0933_v66.md#taylor) | Row Gram calculation in (13) for simple roots as used in v113. |
| [Finding](#finding) | [C933 v66 decision](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selected Gram, periodic and evaluation sections and the scope of R2008. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Recorded independent checks and bindings of the earlier coordinate, evaluation and periodic arguments at their original scope. |
| [Finding](#finding) | [C933 v90 conventions](../../claims/Yin_C_G0933_v90.md#statement) | Haar probability, negative cosine cost in the exponent and infimum convention. |
| [Finding](#finding) | [C933 v90 elementary bounds](../../claims/Yin_C_G0933_v90.md#elementary) | Poisson expansion, zero residues and concatenation for the supremum in v113. |
| [Finding](#finding) | [C933 v90 decision](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale) | Elementary calculation and selection of R2039 only. |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | Independent coverage and binding for the Poisson formula and fixed-input limit. |
| [Finding](#finding) | [C933 v111 averaging](../../claims/Yin_C_G0933_v111.md#averaging) | Comparison with the convexity and Cauchy–Schwarz step in (6) only. |
| [Finding](#finding) | [C933 v111 decision](../../claims/Yin_C_G0933_v111.md#decision-energy-and-the-cosine-integral) | Selection of the averaging argument and R2127 for comparison. |
| [Finding](#finding) | [R2127](Yin_R_G2127_v1.md#finding) | Independent finding and binding for averaging before the exponential in v111. |
| [Finding](#finding) | [C933 v86 setting](../../claims/Yin_C_G0933_v86.md#statement) | Reciprocity and transposed shift convention for the comparison. |
| [Finding](#finding) | [C933 v86 resets](../../claims/Yin_C_G0933_v86.md#resets) | Chronological construction and location of residuals in (24)–(25) as provenance only. |
| [Finding](#finding) | [C933 v86 decision](../../claims/Yin_C_G0933_v86.md#decision-adaptive-lift-information) | Selected reset construction and R2036 at that scope. |
| [Finding](#finding) | [R2036](Yin_R_G2036_v1.md#finding) | Independent finding and binding for the earlier reset convention only. |
| [Finding](#finding) | [Vou96 Corollary 2](../literature/Vou96/Yin_U001.md#height) | Strict height bound, degree, nonzero nontorsion root and conversion to total natural logarithmic measure. |
| [Finding](#finding) | [Vou96 source unit](../literature/Vou96/Yin_U001.md#vou96-u001) | Recorded primary statement inspection and limits of proof scrutiny. |
| [Finding](#finding) | [Vou96 edition](../literature/Vou96/readme.md#edition) | Author manuscript arXiv:1211.3110v1, §1, pp. 1 and 4. |
| [Finding](#finding) | [G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original unrestricted objective and normalization for the scope comparison only. |
