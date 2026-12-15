---
author: Yin
---

# Independent review of one-sided returns on rational graphs

<a id="finding"></a>
## Blocking finding for C926 v38

At 2026-12-15T09:42 UTC I concluded that [the general implication (8)](../../claims/Yin_C_G0926_v38.md#rank-one) is false.
It blocks acceptance of the whole argument as stated.
The [graph assertion (1)](../../claims/Yin_C_G0926_v38.md#statement) is supported at its stated scope, where the dimensions are equal.
The finite one-sided criterion, the two axis exceptions and the estimates for the congruence projections also hold.

I reviewed for Yin in a separate agent context outside proof development, with no collaborator dialogue, defense or repair role.
Before inspection I verified the working-file SHA-256 `8FF7F9EF13F7690B03C63447A173C7B1E90E5D95997B4DCB527BB1A7AFF9A6E3` for lines 1–479 before any decision append.
I read the assignment, rules, selected Task, joint contract and allocation, then v38 and its mathematical inputs.
I formed my first findings, including the counterexample, before consulting prior project verdicts.
I then compared the applicable decisions, review texts and bindings and completed the source checks.
There was no `mathematics/erratum.md` at inspection.
This finding makes no Claim or Task decision.

### Failure of (8) and of integrality after (9)

The degrees allowed for \(t^{k+1}x\) and \(y\) in (9) range over \([k+1,r+k]\) and \([0,r-1]\), respectively.
Lines 257–258 infer disjointness and integrality from hypotheses that allow overlap.

Take \(r=3,\ k=1\) and
\[
 F=t^4+t^2+1,\qquad V=\mathbb Q[t]/(F),\qquad Uv=tv.
\]
Write \(e_i=t^i\) for \(0\le i\le3\).
Give the basis unit lengths with the only nonzero off-diagonal inner products, up to symmetry, equal to
\(\langle e_0,e_2\rangle=\langle e_1,e_3\rangle=-1/2\).
The two parity blocks have eigenvalues \(1/2,3/2\).
The images \(e_1,e_2,e_3,-e_0-e_2\) have exactly the same Gram matrix, so \(U\) is orthogonal.
Its characteristic polynomial is \(F\), its determinant is one and \(F(U)=0\).

Put \(W=\langle e_0,e_1,e_2\rangle\) and \(K=\langle w\rangle\) with \(w=e_3+e_1/2\).
These rational summands are orthogonal, so \(h=\lambda=0\).
The first summand contains the cyclic vector \(e_0\).
The second also generates \(V\), since \(w=t(t^2+1/2)\) is a unit modulo \(F\), with \(F\) having remainder \(3/4\) modulo \(t^2+1/2\).
No nonzero invariant space lies in \(W\), since its orthogonal complement would then be a proper invariant space containing \(K\).
Also \(Uw=-e_0-e_2/2\in W\), so \(K\) contains no nonzero invariant space.
The exit map kills \(e_0,e_1\) and sends \(e_2\) to \(w\).

We have \(U^{-1}w=e_2+e_0/2\in W\), so \(E'U^{\pm1}|_K=0\).
Both transfers on \(W\) have zero coefficients from index two onward.
The image of \(T_1\) lies in \(\langle U^{-1}w\rangle\), killed by \(S_0\).
Also \(S_1T_0=EU E'U E U^{-1}|_W=0\), since \(E'U E U^{-1}|_W=E'(I-U E'U^{-1})|_W=0\).
Thus (2) holds for both pairs, yet \(F\ne t^4+1\).

Here \(T_1S_1\) has image \(\langle U^{-1}w\rangle\), since \(S_1U^{-1}w=Uw\) and \(T_1Uw=U^{-1}w\).
Taking \(e_0\) as the cyclic vector gives the normalized data in (9),
\[
 x=t^2+1/2,\qquad k_1=w,\qquad y=-1-t^2/2,\qquad F=t^2x-y.
\]
Each term on the right contributes \(1/2\) to the coefficient of \(t^2\).
The triangular basis has determinant one but contains \(w\notin\mathbb Z[t]/(F)\).
In fact \(C=EU|_W\) sends \(e_0,e_1,e_2\) to \(e_1,e_2,-e_1/2\), respectively.
Since \(E'U|_W\) reads the \(e_2\) coordinate times \(w\), the vectors \(y\) and \(C^2y=-3e_2/4\) give \(\widetilde S_1=-1/2\) and \(\widetilde S_3=-3/4\) on \(K\).
Orthogonality makes each reverse coefficient the adjoint of the corresponding forward coefficient, by reversing the projected product.
Hence \(\widetilde S_1\widetilde T_3=3/8\) violates the proposed lower bound on the exchanged square.
I also checked the Gram identities, cyclic determinant \(9/16\) for the orbit of \(w\), and these products by exact rational arithmetic.
The example has \(m(F)=0\) since \((t^2-1)F=t^6-1\).
It refutes (8) as quantified and leaves the separate positive-measure implication outside the graph case undecided.

### The finite product test

In the block coordinates of v38, the output \(y=Jx+zAy\) gives the forward transfer, and \(U^{-1}\) takes \((S(z)x,y)\) to \((x,zy)\).
Off the two finite exceptional sets and zero this gives \(T(1/z)S(z)=I\), hence both rational identities by squareness.
The determinant identity from elimination is
\[
 \det(I-zU)=\det(I-zA)\det(I_W-zS(z)).
\]
The two off-diagonal factors \(-zH,-zJ\) give the term \(-z^2H(I-zA)^{-1}J\) in the Schur complement.
Nilpotence of \(A\) is unnecessary for this identity or the initial recurrence.

Unimodularity gives equal total expansions in both directions.
I checked the scalar assertion of v36 on the induced metric, including the complementary cost.
Its auxiliary rotations have determinant one and auxiliary diagonal determinant \(\prod_{s>1}s^{-1}\).
The internal contraction bounds exclude a rational pole even for growth bounded by \((1-|z|^2)^{-1/2}\).
The feedback matrix at zero has diagonal blocks \(I,W_{ZZ}\).
Clearing its inverse by the adjugate preserves the identity at singular points.
In the notation of v36, the first column of \(\operatorname{adj}(U_0M)\) is \((\det U_0)\operatorname{adj}(M)Jv\).
Replacing the first row leaves these cofactors unchanged.
Omitting one exponent and inserting one row each costs at most \(t=\|\Phi\|_{\rm HS}\) in the exponent.
The telescoping bound on \(HH^*\) after integration gives \(\int_{\mathbb T}t^2\,d\nu\le h^2\) for probability arclength, and the linear trace has mean zero.
The Taylor radius greater than one justifies the weighted Fourier sums.
The analytic majorant has constant at most \(\rho(h)\), including the separate zero case.
Rescaling gives the common \(c=e^{-\lambda}\), and expanding \(\|I-E\|_{\rm HS}^2\) gives the same excess over rank.

For either multiplier hypothesis the real scalar coefficients and (5) give
\((fS)(z)(gT)(\bar z)=f(z)\overline{g(z)}I\) on the circle by continuity.
Both scalar tails have squared norm at most \(b_0=1-c^2\), so the real part of the mean scalar product is at least \(1-2b_0\).
Full-circle orthogonality gives \(\sum_j\|(A_j^*-B_j)x\|^2\le4b_0\|x\|^2\).
Stacking two different \(A_j\) gives a contraction by integration.
Subtracting half the identity from its product with its adjoint bounds the off-diagonal block by \(1/2\).
These estimates precede all lattice hypotheses.

The convolution stays in the square at smaller total index and uses only \(S_uT_v\).
The diagonal cost is \(b_0N\), with \((1+b_0N)/c^2=N\).
Only the largest common index off the diagonal can incur \(c\sqrt{b_0}N\) in addition.
The rational upper substitutions in v38 give \(3811/3920<0.99\) and \(79330/124251<0.9\), including the endpoints.
Thus (2) forces the asserted zeros even when \(b_0=0\).

The adjugate has degree at most \(k-1\), so the numerator degree is at most \(k\) and each denominator has constant one and degree at most \(k\).
The recurrence starts at \(k+1\), also for a denominator of smaller degree.
For \(i\le k\), columns \(k+1,\ldots,2k\) propagate zeros to all later columns.
In each column \(l>k\), rows \(1,\ldots,k\) then propagate to every later row, even across \(i=l\).
For \(l\le k\) the block of rows \(k+1,\ldots,2k\) suffices.
This accounts for index zero without assuming a diagonal bound beyond the square or any reverse product bound.

The single-term identity \(S(z)T_l=z^lQ_l\) extends rationally before expansion of \(T(1/z)Q_l=z^{-l}T_l\) at infinity.
It gives \(T_iQ_l=\delta_{il}T_l\), hence \(Q_iQ_l=\delta_{il}Q_l\).
Their nonzero ranges are in direct sum and \(T_l=T_lQ_l\), proving finite support of \(T\).
Only now are both constant Laurent coefficients at zero taken.
They give the two sums in (3), and \(S(z)=\sum_l z^lQ_lS_l\) is finite.
Thus \(S_l=Q_lS_l\) yields the reverse zeros, the identities for \(P_iP_l\) and the two factorizations with \(B^{-1}=T(1)\).
No common annulus for the original two series is assumed.

### The part of the rank-one argument used for graphs

On \(W_i\) the earlier zeros put the first \(i\) positive levels in \(K\), and all later zeros keep the residual \(E'U^{i+1}x\) there under every forward iterate.
The invariant-space hypothesis kills that residual.
Generation gives spanning and \(EU^{-s_0}\) at the least level separates a relation into the direct summands of \(W\).
This verifies both decompositions, nilpotence and the dimension and rank counts, also for the inverse by finite-dimensional invertibility.

Rank one leaves a single positive line of index \(k\) and a kernel of dimension \(r-1\).
Each successive condition defining \(H_j\) costs at most one dimension.
A first dependence in the first \(r\) iterates of the chosen vector gives a forbidden invariant space in \(W\).
Generation then gives a cyclic basis of \(V\), so the degree-\(n\) monic annihilator is the characteristic polynomial.
The return identity modulo \(F\) and the monic leading term prove (9).

In the application \(r=k=d\), the two terms in (9) have degrees respectively at least \(d+1\) and at most \(d-1\) wherever their coefficients are nonzero.
Here the integrality inference is valid and the middle coefficient vanishes.
The triangular change of basis is integral of determinant one, and the unit constant gives the integral inverse action.
The two constant shifts kill \(k_k,k_1\) respectively.
Only those terminal vectors can start positive returns, and the respective exit images are the lines of \(k_1,k_k\), using \(x\) and the nonzero constant of \(y\).
The mixed zero-index products vanish and a nonzero positive-index product has the nonzero integral eigenvalue \(c_i e_l\), including when \(k=1\).
Thus the exchanged criterion applies at cutoff \(2r\) with the same expansion and angle cost.
The two nilpotent compressions on \(W\) shift the indicated \(r-1\) monomials independently.
Their kernels are the last and first monomial lines, respectively, including \(r=1\).
The normalizations force \(x=t^{r-1}\) and \(y=-F(0)\) in this application.

Full degree and inversion pairing give distinct irreducible \(Q,R\) with constant one and measures \(a\mu,pa\mu\).
Normality gives \(\mathcal E(U)=M\) with no division by dimension.
The polynomial projections from Bézout and simplicity on each axis leave just the two proper nonzero invariant spaces.
A non-axis summand of dimension \(d\) can neither contain nor be contained in either one.
The quotient map \((u,v)\mapsto v-Gu\) identifies the exit rank with that of \(YG-GX\).
The exact negation of the witness under the cost bound is (2) for the entire indicated square, allowing zero products.
It would force \(QR=t^{2d}+1\) by the checked equal-dimensional argument, contradicting \(M>0\).

### Axes, lattices and the cost of the specified projections

An invariant axis kills every positive return in both directions.
Projecting via the second coordinate gives \(G^{-1}Y^{\pm1}G\) and squared excess \(\|G^{-1}\|_{\rm HS}^2\).
Projecting via the first gives \(X^{\pm1}\) and \(\|G\|_{\rm HS}^2\).
The product of the two costs is at least \(d\) by the reciprocal singular lists.
For an isomorphism of covolume-one lattices the absolute metric determinant is one, so each cost is at least \(\sqrt d\).
Relative rescaling can otherwise make either individual cost arbitrarily small.

For a nonzero lattice endomorphism the primitive kernel permits orthogonal quotient representatives.
The image covolume divided by the quotient covolume lies between \(e^{s(\lambda_1-\lambda_b)}\) and \(\|Z\|^s\), even for a nonsaturated image.
In v1 the unique selection of all positive flag increases gives the extremal exterior block.
Triangular changes cannot raise weight and orthogonal lifts preserve that block.
Its primitive decomposable factors leave an integral nonzero scalar, so the primal and dual segment bounds charge every crossed slope jump to the total expansion.
This gives spread at most \(\nu\) on \(L_1\).
On the congruence lattice of modulus \(b\) and covolume-one factors the index is \(b^d\), by surjectivity of the residue difference.
The axis intersections have slope \(\log b\), exceeding the mean \((\log b)/2\) and excluding them as proper vertices.
Thus every cut is crossed and the spread is at most \(M\).
The extension by \(E\) costs at most \(\sqrt{1+h^2}\), giving the stated norm test since \(\tfrac12\log(1+h^2)\le\rho(h)\) and \(e^{-\epsilon}>\gamma\).
The short basis vector example correctly excludes a uniform inference from integrality alone.

For prime powering, the coefficient map has entries \(c_i^p+pH_i(c)\) with integral \(H_i\).
The initial digit and \(j\) binomial gains give the full congruence modulo \(q\), also for repeated residues and \(p=2\).
The companion difference is supported on the distinct last columns, and the inverse difference formula preserves divisibility.
Solving for \(x,z\) gives both rows of (10) with the indicated signs and the same formula for the inverse.
In power bases the coordinate change has absolute determinant \(b^d\).
Its image is exactly the congruence lattice by the formula for \(z\), while \((1,0)\) forces the denominator \(b\) on the original direct sum.
In the new lattice the coordinate projections and both actions are integral, so the extensions of the products preserve the lattice needed for the estimate.

The last-column difference has zero constant coefficient.
Thus \(N/b\) is nonzero integral with image in its kernel and \(\|N\|\ge b e^{-\nu}\).
On a maximizing unit vector orthogonal to the kernel, the squared norm after applying \(I+N\) is \(1+\|N\|^2\).
Normality and unimodularity bound \(\|I+N\|\) above by \(e^M\kappa\).
The singular block contributes exactly \((s-(b-1)/s)^2/b^2\) to \(h^2\).
Bounding both \(s_{\max}\) and \((b-1)/s_{\min}\) by \(\sqrt{b-1}+bh\) gives the upper bound on \(\sqrt\kappa\), while \(\nu\le M\) gives the lower bound \(\sqrt b\,e^{-M}\).
Both positive factors in the resulting lower bound for \(h\) increase with \(b\).
At \(b=2\) the bound is at least \(0.99/\sqrt2-1/2>1/5\) since \(9801>9800\).
No covolume normalization enters this last argument.

For \(p=2\) the inclusion intertwines \(Y\) with \(X^2\) and becomes invertible over \(\mathbb Q\).
For \(2+\sqrt3\) the trace stays even under squaring, so \(\beta^2\equiv1\bmod 2O\) and the nonzero class of \(1+\beta\) is killed modulo two.
Pulling the metric back preserves the calculation with second lattice \(L_2\), without giving an inverse modulo \(q\) or that denominator on \(O\oplus O\).

### Arithmetic, sources and limits

At \(a=1\) the signed last column reads all \(d/2\) free reciprocal coordinates.
For general \(a\), factoring each \(t^a-\xi^a\) keeps multiplicities in the divisibility \(P\mid P_{[a]}(t^a)\).
Least coefficient valuations add by nonzero reduction after rescaling, and the monic quotient has least valuation at most zero.
Thus any denominator prime survives in the full powered data.
Neither the difference alone nor injectivity of powering is used.

I checked AJL16 arXiv v2, p. 4, (2.1)–(2.2) directly.
The variable \(1/z\) and blocks \(A,J,H,C\) give the stated convention, without any factorization theorem.
For the symmetric-polynomial input I checked Hun74, Chapter V, §2 appendix, Proposition 2.20, pp. 254–255 with Lemma 2.17 on p. 253.
The proposition is over a field.
Its monic substitutions use only addition and multiplication of integral polynomials with signs, so over \(\mathbb Q\) the symmetric integral inputs retain integral expressions in the elementary functions.
The same reasoning applies to the integral polynomial \((e_i(X_1^p,\ldots,X_d^p)-e_i(X_1,\ldots,X_d)^p)/p\) for each elementary symmetric function \(e_i\), by Frobenius modulo \(p\).
I found no unresolved external premise at the uses checked.
I used the recorded source evidence for the other conventions and did not audit entire external works.

The reviewed prefixes for v27, v35 and v36 match the respective digests in R1807, R1834 and R1835.
I compared the mathematics directly for v1, v7 and v9 without relying on byte identity with the earlier candidates.
I used R1491's corrected reading of Grayson's finite-to-one assertion.
None of the earlier findings covers (8) in v38.

As \(M\to0^+\) and \(h\to0\), the second threshold eventually applies on any indicated subsequence.
The lower bound \(0.9\) on every nonzero distinct-index product there is impossible.
This excludes the stated mechanism for non-axis graphs of defect one.
It supplies neither such splittings for arbitrary inputs nor a conclusion for higher defects.
The example refuting (8) and the failure of this mechanism establish neither alternative of the unrestricted Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v38 Graph statement](../../claims/Yin_C_G0926_v38.md#statement) | All unit, power, rank, metric and complement hypotheses, both threshold pairs and (1). |
| [Finding](#finding) | [C926 v38 Finite criterion](../../claims/Yin_C_G0926_v38.md#one-sided) | Both multiplier alternatives, the square in (2), (3) and the rational factorizations. |
| [Finding](#finding) | [C926 v38 Product norms](../../claims/Yin_C_G0926_v38.md#norm) | Quotient and image volumes, extension cost, lattice hypotheses and short-vector example. |
| [Finding](#finding) | [C926 v38 One-sided induction](../../claims/Yin_C_G0926_v38.md#induction) | Rational inverses, circle estimates, convolution in one order and strict endpoint comparisons. |
| [Finding](#finding) | [C926 v38 Finite witnesses](../../claims/Yin_C_G0926_v38.md#finite) | Both degree bounds, recurrence windows, expansion at infinity, finite support and reverse products. |
| [Finding](#finding) | [C926 v38 Rational levels](../../claims/Yin_C_G0926_v38.md#tower) | Generation, residual, direct sums, dimensions, exit ranks and inverse in (6)–(7). |
| [Finding](#finding) | [C926 v38 Rank-one implication](../../claims/Yin_C_G0926_v38.md#rank-one) | Cyclicity and (9) hold. The counterexample refutes (8) and the inference at lines 257–258. |
| [Finding](#finding) | [C926 v38 Exchanged products](../../claims/Yin_C_G0926_v38.md#complement) | The general integral basis and eigenvalue claims fail. The shifts, products and nilpotence apply for the graph dimensions. |
| [Finding](#finding) | [C926 v38 Two companions](../../claims/Yin_C_G0926_v38.md#graphs) | Invariant spaces, exit quotient, equal dimensions, annihilator, determinant and contradiction for (1). |
| [Finding](#finding) | [C926 v38 Both axes](../../claims/Yin_C_G0926_v38.md#axes) | Both constant transfers, exact Hilbert–Schmidt costs, product, normalized bounds and scaling. |
| [Finding](#finding) | [C926 v38 Integral coordinates](../../claims/Yin_C_G0926_v38.md#denominator) | Exact denominator, block actions, inverses, image lattice and extension estimate for each divisor. |
| [Finding](#finding) | [C926 v38 Projection cost](../../claims/Yin_C_G0926_v38.md#cost) | Square-zero difference, lattice norm, conditioning, singular blocks and strict (11). |
| [Finding](#finding) | [C926 v38 One order](../../claims/Yin_C_G0926_v38.md#substitution) | Rational intertwining, singular residue map, metric transport and second lattice. |
| [Finding](#finding) | [C926 v38 Full observation](../../claims/Yin_C_G0926_v38.md#arithmetic) | Free rank, arbitrary positive power, monic quotient and surviving denominator primes. |
| [Finding](#finding) | [C926 v38 Source use](../../claims/Yin_C_G0926_v38.md#sources) | Project inputs, method comparisons and the realization convention. |
| [Finding](#finding) | [C926 v38 Limits](../../claims/Yin_C_G0926_v38.md#scope) | Eventual threshold, subsequence quantifiers, rank distinction and both open Task alternatives. |
| [Finding](#finding) | [C926 v36 Oblique multiplier](../../claims/Yin_C_G0926_v36.md#statement) | Real invertible maps, induced norms and exact scalar assertion (1) for both projections. |
| [Finding](#finding) | [C926 v36 Enlargement](../../claims/Yin_C_G0926_v36.md#enlargement) | Auxiliary rotations and determinant, contractions, boundary poles and integrated bound (5). |
| [Finding](#finding) | [C926 v36 Feedback](../../claims/Yin_C_G0926_v36.md#feedback) | Signs, local inverse and both adjugate identities in (6). |
| [Finding](#finding) | [C926 v36 Cofactors](../../claims/Yin_C_G0926_v36.md#rows) | Complex row substitution, singular case and dimension-independent bound (7). |
| [Finding](#finding) | [C926 v36 Scalar normalization](../../claims/Yin_C_G0926_v36.md#multiplier) | Fourier convergence, zero angle, disk bound, constant and complementary excess. |
| [Finding](#finding) | [C926 v36 Multiplier sources](../../claims/Yin_C_G0926_v36.md#sources) | Locally proved analytic steps and their separate attributions. |
| [Finding](#finding) | [C926 v36 Selection for v36](../../claims/Yin_C_G0926_v36.md#decision-oblique-first-return) | Adoption of the scalar estimate and R1835 only. |
| [Finding](#finding) | [C926 v35 First returns](../../claims/Yin_C_G0926_v35.md#statement) | Coefficient convention in (1) and the original integral setting. |
| [Finding](#finding) | [C926 v35 Earlier criterion](../../claims/Yin_C_G0926_v35.md#criterion) | Multiplier hypotheses and thresholds prior to any use of integrality. |
| [Finding](#finding) | [C926 v35 Circle estimates](../../claims/Yin_C_G0926_v35.md#inverse) | Rational inverse, continuity, adjoint comparison and stacked-column bound (10)–(12). |
| [Finding](#finding) | [C926 v35 Earlier induction](../../claims/Yin_C_G0926_v35.md#induction) | Diagonal and off-diagonal constants in (13) and distinction from the two-order argument. |
| [Finding](#finding) | [C926 v35 Earlier levels](../../claims/Yin_C_G0926_v35.md#tower) | Vanishing residual, directness and nilpotence, with the original irreducibility condition. |
| [Finding](#finding) | [C926 v35 Return determinant](../../claims/Yin_C_G0926_v35.md#induced) | Notation for (5) alone. |
| [Finding](#finding) | [C926 v35 Block elimination](../../claims/Yin_C_G0926_v35.md#determinant) | Schur complement and nilpotent factor, without importing irreducibility. |
| [Finding](#finding) | [C926 v35 Realization reference](../../claims/Yin_C_G0926_v35.md#origins) | Variable, four blocks and limited role of AJL16. |
| [Finding](#finding) | [C926 v35 Selection for v35](../../claims/Yin_C_G0926_v35.md#decision-integral-first-return) | Applicable criterion and R1834. |
| [Finding](#finding) | [C926 v1 Expansion and slopes](../../claims/Yin_C_G0926_v1.md#statement) | Definitions, normal case, simultaneous inequality (1) and irreducible bound (2). |
| [Finding](#finding) | [C926 v1 Canonical polygon](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive minima, submodularity, quotients and decomposable wedge estimates. |
| [Finding](#finding) | [C926 v1 All cuts](../../claims/Yin_C_G0926_v1.md#crossings) | Flag decomposition, unique maximal increase, primitive tensor and orthogonal lift comparison. |
| [Finding](#finding) | [C926 v1 Graph lattice](../../claims/Yin_C_G0926_v1.md#graph) | Covolume conventions and axis intersections. |
| [Finding](#finding) | [C926 v1 Power bases](../../claims/Yin_C_G0926_v1.md#powers) | Orders, normal metrics and residue identification. |
| [Finding](#finding) | [C926 v1 Rank-one comparison](../../claims/Yin_C_G0926_v1.md#transverse) | Companion columns and determinant comparison only. No resultant lower bound used in (1). |
| [Finding](#finding) | [C926 v1 Selection for v1](../../claims/Yin_C_G0926_v1.md#decision-simultaneous-slope-bound) | Slope estimate, companion comparison and both R1491 findings. |
| [Finding](#finding) | [C926 v7 Congruence lattice](../../claims/Yin_C_G0926_v7.md#statement) | Finite intertwining isomorphism, orthogonal sum and covolume hypotheses. |
| [Finding](#finding) | [C926 v7 Invariant vertices](../../claims/Yin_C_G0926_v7.md#gluing) | Index, automorphism, two axes, mean and full slope range before Gaussian estimates. |
| [Finding](#finding) | [C926 v7 Powered orders](../../claims/Yin_C_G0926_v7.md#powers) | Full conjugate lists, coprimality, power bases and precision. |
| [Finding](#finding) | [C926 v7 Selection for v7](../../claims/Yin_C_G0926_v7.md#decision-gaussian-affinity-through-congruence) | Order and slope inputs reviewed by R1587. |
| [Finding](#finding) | [C926 v9 Dyadic setting](../../claims/Yin_C_G0926_v9.md#statement) | Degree and modulus conventions. |
| [Finding](#finding) | [C926 v9 Two minima](../../claims/Yin_C_G0926_v9.md#frobenius) | Degree preservation and reciprocity. |
| [Finding](#finding) | [C926 v9 Substitution](../../claims/Yin_C_G0926_v9.md#substitution) | Two quotient maps, well-definedness and the singular example. |
| [Finding](#finding) | [C926 v9 Two metrics](../../claims/Yin_C_G0926_v9.md#lifts) | Independent normal metric choices only. |
| [Finding](#finding) | [C926 v9 Selection for v9](../../claims/Yin_C_G0926_v9.md#decision-one-powered-order) | Applicability of R1606 to the substitution and metric data. |
| [Finding](#finding) | [C926 v27 Integral norm](../../claims/Yin_C_G0926_v27.md#integrality) | Only the proof of (4), including nonsaturated images and unrestricted covolume. |
| [Finding](#finding) | [C926 v27 Selection for v27](../../claims/Yin_C_G0926_v27.md#decision-short-lift-density) | Review of the volume argument by R1807. |
| [Finding](#finding) | [C926 v32 Trace-field ranks](../../claims/Yin_C_G0926_v32.md#statement) | Comparison with the two ranks involving multiplication by the trace only. |
| [Finding](#finding) | [C910 v16 Reciprocal convention](../../claims/Yin_C_G0910_v16.md#statement) | Degree and reciprocal domain of the calibration. |
| [Finding](#finding) | [C910 v16 Observation rank](../../claims/Yin_C_G0910_v16.md#observations) | Free directions and rational affine rank. |
| [Finding](#finding) | [C910 v16 Least valuation](../../claims/Yin_C_G0910_v16.md#irreducibility) | Multiplicativity at zero in additive valuation notation only. |
| [Finding](#finding) | [C910 v16 Selection for C910](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | R1668 evidence for the two local uses. |
| [Finding](#finding) | [C911 v1 Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) at every prime and exponent valuation, without a window hypothesis. |
| [Finding](#finding) | [C911 v1 Selection for C911](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Review of (3) by R1126. |
| [Finding](#finding) | [C904 v244 Coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits) | Symmetric coefficient polynomials, initial digit and iterated gain. |
| [Finding](#finding) | [C904 v244 Selection for C904 v244](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Review of the coefficient step only. |
| [Finding](#finding) | [C904 v239 Initial congruence](../../claims/Yin_C_G0904_v239.md#frobenius) | Full multiplicities and residue identity only. |
| [Finding](#finding) | [AJL16 v2](../../literature/pdf/AJL16--arxiv-v2.pdf#page=4) | Direct check of §2.1, p. 4, (2.1)–(2.2), block order and reciprocal variable. |
| [Finding](#finding) | [AJL16 source unit](../literature/AJL16/Yin_U001.md#ajl16-u001) | Edition and the distinct scope of the §3 factorization evidence. |
| [Finding](#finding) | [Hun74, Lemma V.2.17](../../literature/pdf/Hun74.pdf#page=279) | Direct check of the elimination of elementary functions in fewer variables on printed p. 253. |
| [Finding](#finding) | [Hun74, Proposition V.2.20](../../literature/pdf/Hun74.pdf#page=280) | Printed pp. 254–255, field statement and monic substitutions for the coefficient calculation. |
| [Finding](#finding) | [Hun74, Chapter III](../literature/Hun74/Yin_U007.md#hun74-u007) | Polynomial division and Bézout over the rationals, III.3.9 and III.3.11. |
| [Finding](#finding) | [Gra84](../literature/Gra84/Yin_U001.md#gra84-u001) | Positive log-volume convention and orthogonal quotient metric. |
| [Finding](#finding) | [Gra84, Lemma 1.15](../literature/Gra84/Yin_U001.md#finite-fibres) | Rational spans, saturation and finite fibres only. |
| [Finding](#finding) | [Mat96 comparison](../literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula) | Full powered list with multiplicities and initial reduction only. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure and the irreducible unit case of measure one. |
| [Finding](#finding) | [MV226](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Section 3, nontorsion and positivity for monic inputs with nonzero constant. |
| [Finding](#finding) | [R1835](Yin_R_G1835_v1.md#finding) | Independent multiplier proof, determinants, complementary projection and Fourier source qualifications. |
| [Finding](#finding) | [R1834](Yin_R_G1834_v1.md#finding) | Independent inverse, circle, induction, levels and determinant checks in the earlier setting. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Independent slope and flag argument, determinant and companion comparison. |
| [Finding](#finding) | [R1491 correction](Yin_R_G1491_v1.md#source-recheck) | Superseding reading of the finite-to-one assertion on printed p. 608 only. |
| [Finding](#finding) | [R1587](Yin_R_G1587_v1.md#finding) | Independent gluing, slope and power checks. |
| [Finding](#finding) | [R1606](Yin_R_G1606_v1.md#finding) | Independent residue substitution, kernel example and two-metric scope. |
| [Finding](#finding) | [R1807](Yin_R_G1807_v1.md#finding) | Independent rank and volume check for (4) of v27. |
| [Finding](#finding) | [R1830](Yin_R_G1830_v1.md#finding) | Trace-field comparison only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent rank convention and valuation calculation. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent power congruence with all exponent valuations. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Independent coefficient contraction with repeated roots. |
| [Finding](#finding) | [R562 v1960](Yin_R_G0562_v1960.md#finding) | Initial coefficient congruence only. |
| [Finding](#finding) | [Selected Task](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Authority and unrestricted objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive convention and alternatives for comparison. |
| [Finding](#finding) | [Adopted joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure, all integer polynomials and both completion criteria. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 full arithmetic observation requirement and powered orders. |
| [Finding](#finding) | [S16](../../strategies/Yin_S_G0016.md#threshold) | Lattice route and scope only. |
