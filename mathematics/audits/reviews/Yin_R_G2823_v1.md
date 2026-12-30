---
author: Yin
---

# Independent review of a reflection and a cyclic shift for a circulant Lorentz form

## Finding

At 2026-12-30T06:44 UTC I found no mathematical gap in parts (i)–(iv) of [Yin_C_G0991_v1](../../claims/Yin_C_G0991_v1.md#statement) or in the stated limits of their use.
I reviewed the entire working file with SHA-256 `2081979D23B552BE4A003F56C8D92BEE58A5F7A3A8382924F5716FD76FEF0BAF` for Sheng Yin as an isolated agent who took no part in developing the proof.
I formed my initial findings from the candidate and the relevant mathematical arguments before consulting the cited decisions, prior findings, bindings and source inspections.
I received no proof-development discussion or author defense.
This finding covers the intermediate claim at the specified hash and gives no Task verdict.

### The displacement bound and the fixed vector

The positive principal block gives a nondegenerate coordinate space with projection determined by \(B(\Pi_I x)_I=Bx_I+G_{IJ}x_J\).
Negating this space and fixing its orthogonal complement gives the stated involution, and the circulant symmetry makes the shift an isometry.
Clearing a rational form scales the block and its right hand sides together, preserving the reflection and \(u\).
The row sums give \(C\mathbf1_J=2\mathbf1_I+u_I\), so \(Rv=v+u\), \([v,u]=-hs\) and \([u,u]=2hs\).
Thus \(c_R=c_A=1+s/n>1\), and both maps preserve the component containing the normalized negative vector \(e\).
Integral \(C\) gives integral inverses for \(R\) and \(S\), hence unimodularity of \(A\).

For a future-preserving isometry \(Q\), removing the displayed two-dimensional isometry leaves an isometry fixing \(e\) and acting orthogonally on the positive complement.
The two singular values on the plane are reciprocal, giving the same norm \(c_Q+\sqrt{c_Q^2-1}\) for \(Q\) and its inverse in the adapted Euclidean metric.
The case \(Qe=e\) gives norm one directly.
Inverse powers decay on every expanding generalized eigenspace, including the polynomial factors from Jordan blocks.
The sum is invariant under conjugation, and each pairing on its real subspace equals its limit zero under inverse powers.
Projection to the negative line is injective there, and complexification recovers the sum with its full algebraic multiplicities.
Hence there is at most one exterior root counted with multiplicity, and the single norm bound controls the entire logarithmic sum.

In the absence of exterior roots, the absolute determinant one forces unit moduli throughout.
Polynomial growth of powers suffices for convergence of the Abel series at every \(0<\rho<1\).
Each future unit timelike summand before weighting has time coordinate at least one, so \(a_\rho\ge(1-\rho)^{-1}\).
Division by \(a_\rho\) puts the sum in the compact section with time coordinate one and makes the resolvent right hand side tend to zero.
A limit \(f=e+y\) is therefore nonzero and fixed, even for nontrivial Jordan blocks.
For \(x=\alpha e+z\) orthogonal to \(f\), Cauchy–Schwarz gives \(\alpha^2\le [z,z]\) since \([y,y]\le1\).
This includes a null \(f\) and proves nonnegativity on the image of \(Q-\mathrm{Id}\), which is orthogonal to \(f\).
For \(A\) this fixed vector forces \(P(1)=0\), verifying the strict positivity test by contraposition.
Scaling the monic polynomial by \(q\) leaves every root unchanged and adds exactly \(\log q\) to the measure.
Any common divisor greater than one of the coefficients of \(qP\) would divide its leading coefficient \(q\) and reduce the least clearing integer.

### Scalar forms and the periodic comparison

The two relevant scalar eigenvalues are \(a-bk>0\) on the block constant vector and \(a-bn=-h<0\) on \(v\).
They give \(c=2b/(a-bk)\) and \(u=x_0v_I\) with \(x_0=2h/(a-bk)\).
Odd \(k\) makes the signed shift cyclic with \(T^n=-\mathrm{Id}\) and characteristic polynomial \(z^n+1\).
The negative rank-one term in \(z\mathrm{Id}-A\) and the finite inverse sum give (8) wherever \(z^n+1\ne0\), hence identically as polynomials.
At one the inverse sends \(Sv_I\) to \(v/2\), and at degree \(n-1\) only the term with \(d=0\) contributes to the correction.
This gives \(P(1)=-x_0\) and coefficient \(-cr\) with \(1\le r\le k\).
The negative value at one and monicity give a real exterior root.

Integrality of \(qP\) implies \(qx_0,qcr\in\mathbb Z_{>0}\), hence \(x_0\ge1/q\) and \(1/c\le qk\).
Substitution in \(n=k+(x_0+2)/c\) gives the lower bound \(x_0/(1+q(x_0+2))\) for \(t-1\).
Its derivative is \((1+2q)/(1+q(x_0+2))^2>0\), giving exactly \(1/(2q(q+1))\) at \(x_0=1/q\).
For \(L=2q+2\) and \(d=lL+j\) with \(0\le j<L\), the sign is \((-1)^l\) and the endpoint returns to \(I\) precisely at \(j=L-1\).
Summing the other terms gives (10) with integral alternating quotient for every odd \(k\), including \(k=1\).
The formula clears with \(q\), and evaluation at one forces divisibility by \(q\) for every clearing integer.
Here \(t-1=1/(qL)\) and \(\cosh(\log(1+1/q))=t\), giving equality in (4) and \(\log q<m(qP)\le\log(q+1)\).
Equality in the measure estimate is unnecessary.

For \(q=1\) the general two-form theorem of C904 v185 applies to \(A,T\) with \(G,a\mathrm{Id}\).
Both matrices are invertible with monic integral characteristic polynomials, and \(T^{2n}=\mathrm{Id}\).
The comparison permits fractional matrix entries, as occur for the equally spaced sets with \(k>1\).
The matrix and form differences each have rank one, the negative indices are one and zero, and the exterior count is exactly one.
The rank of the pencil difference is bounded by the sum of the two ranks.
On each real primary space shrinking the nilpotent part preserves inertia at every threshold outside the spectrum.
Finite order gives semisimplicity of the comparator for the multiplicity subtraction, and the added roots of unity leave the house unchanged.
Thus \(K=1+3+2+4=10\) and \(J=1\), yielding \(\min\{e^{-\max\{s_*,100\}},b_*/(100\log 2)\}\) uniformly in the dimension and period.

### Integral commutators and the endpoint at one

For \(U=RS^jRS^{-j}\) the vectors \(w,S^jw\) in the positive complement have equal length and are distinct under the stated motion condition.
Consequently \(c_U-1=\lvert w-S^jw\rvert_G^2/2>0\) and \(c_U\le2t^2-1\to1\), uniformly in the choice of step.
Failure of rank divergence would supply a subsequence with \(\ell=\operatorname{rank}(U-\mathrm{Id})\le b_0\) for one fixed \(b_0\).
Integral \(C\) makes both \(U\) and \(U^{-1}\) integral.
The geometric multiplicity \(n-\ell\) at one suffices for exact monic division in \(\mathbb Z[z]\), allowing further factors at one in the quotient.
The two norm bounds squeeze every root modulus to one.
The degree bound and eventual radius bound two leave only finitely many integral quotients, so every recurrent quotient has only unit moduli and eventually the entire spectrum lies on the circle.

The fixed-vector calculation now gives \(GW=(U-\mathrm{Id})^\top G(U-\mathrm{Id})\ge0\).
Triangularization gives \(0\le\operatorname{tr}W\le4b_0\) since at most \(\ell\) eigenvalues counted with multiplicity differ from one.
Neither calculation discards a possible nilpotent part at one.
Each nonconstant Fourier line of the full shift is a positive eigenline of the commuting Hermitian matrix \(G\).
On its Euclidean unit vector \(x\) the weight is \(x^*GWx/\gamma_\zeta\ge0\), even though positivity of \(W\) in the ordinary metric was never assumed.
On the constant line both \(U\) and its inverse have compression \(c_U\).
Adding the unit point mass therefore gives identity mass \(1-2(c_U-1)\), eventually positive and strictly below one.
The total mass is at most \(1+4b_0\), and every moment \(1+\operatorname{tr}(WS^l)\) is integral for all \(l\in\mathbb Z\).

In C345 v6 normalized Fourier inversion recovers these nonnegative masses, so the Fourier algebra norm equals their sum.
The uniform signed coset bound gives terms \(\epsilon_i\xi^{-r_i}/d_i\) supported on \(\xi^{d_i}=1\).
After extraction, a class of denominators \(k_iD\) with fixed ratios and growing \(D\) contributes \(b/D\) at one.
For each fixed tolerance, the box argument puts all the phases within that tolerance of one on a fraction of the \(D\)-th roots bounded below independently of \(D\).
Foreign terms either meet only a vanishing fraction or have denominators growing faster than \(D\), so positivity forces \(b\ge0\).
The fixed classes give a constant and the growing classes approach zero from above or vanish.
A strictly increasing subsequence would have to lie below its limit, contradicting this decomposition.
If each left neighbourhood of one contained an attainable value strictly below one, successively choosing closer values would give such a subsequence.
The resulting excluded interval \((1-\eta,1)\) thus depends only on \(1+4b_0\).
Our masses eventually lie inside that interval, regardless of monotonicity and of the orders \(n\).

The two projections share the projection to the positive coordinate intersection, leaving ranks \(k-\lvert I\cap(I+j)\rvert\) on each side.
Multiplication by \(2R\) preserves the rank of their difference, proving the upper bound in (5).
For step one the nonzero \(u\) supported on a proper set cannot be constant, and the exits count exactly the cyclic runs.

### Nonpositive off-diagonal entries

Disconnected components of the full graph would give independent component indicators with eigenvalue \(-h\), contradicting positivity on \(v^\perp\).
For each induced component \(K\), block separation gives integral \(C_K\) by restriction and padding with zeros, and \(0<s_K\le s\).
The convergent nonnegative matrix series for \(B_K^{-1}\) is strictly positive entrywise by paths, with the identity term covering a singleton.
Every boundary column is therefore positive integral throughout \(K\).
The row sums give \(y_i\ge\max(1,b-2)\) there, and \(w=-Gy/h\) equals \(-2\) on \(K\), is at least \(p\) on its boundary and vanishes elsewhere.
Its boundary sum is \(s_K+2p\).

Removing the constant part of \(y\) leaves squared length \(2hs_K+hs_K^2/n\) in the positive space.
Cauchy–Schwarz gives (15) with \(D=4+2s_K/n\), and every summand is nonnegative.
Aligning the two maxima by a shift gives \((s_K/p)(2+(s_K+2p)/b)\le Ds_K\), hence \(s_K\le Dpb\).
For the step of any outgoing edge, circulant symmetry puts all \(r\) exits on the boundary.
Their contributions give \(r\max(1,b-2)(p+2)\le D^2pb\), hence \(r\le3D^2\) even for \(b=1,2,3\).
That step moves the support of \(y\), so (iii) applies to \(K\) with no coprimality or parity requirement.
If the infimum of \(s/n\) were zero, choosing one component per input along a shrinking sequence would give \(D\to4\) and ranks bounded by \(6D^2\), contradicting divergence.
This gives the absolute positive lower bound for \(s/n\) in (iv).
The argument supplies no numerical constant, and the upper estimate (3) cannot turn this obstruction into a lower bound for \(m(P)\).

### Evidence and limits

I checked the cited decisions and the two earlier findings against their bindings for the periodic comparison and the uniform interval at one.
I use those fixed results at the indicated interfaces, including the discrepancy estimate already used in the periodic comparison.
The earlier comparison reviewer disclosed a contribution to the underlying primary-space material.
I did not independently rederive the arithmetic discrepancy theorem used in C904 v185.
The argument from C959 v6 used here is the dimension bound by isotropy, which the candidate proves directly.
Its other spectral tests and semisimplicity conclusion are unnecessary.

The local source records support the attributions and conventions used here.
Den09 gives the total natural logarithm with multiplicity and leading coefficient, including circle zeros.
Hig03 applies after reversing the sign with block sizes \(1,n-1\), and KS20 identifies the determinant lemma for the locally proved rank-one formula.
I accept San20, Theorem 1.1, at statement level on the recorded comparison of the preprint and published versions.
The required mass bound is at least one, and expanding integer coset coefficients into signed copies preserves the uniform length bound.
I relied on the cited local source inspections and did not recheck original publications or the proof of Sanders's theorem.

The sufficient construction still requires integral characteristic polynomials, positive measure and shrinking displacement on the same sequence.
Clearing the scalar examples with growing denominators adds \(\log q\).
Integrality of the characteristic polynomial alone supplies no justification here for the integral commutator moments, and the sign argument for the boundary columns uses the off-diagonal hypothesis.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G0991_v1.md#origin) | I checked that the construction starts with the form and the subset and requires no input polynomial. |
| [Finding](#finding) | [Parts (i)–(iv)](../../claims/Yin_C_G0991_v1.md#statement) | I checked all hypotheses, quantifiers, normalizations and conclusions for the specified working revision. |
| [Finding](#finding) | [Orthogonal reflection](../../claims/Yin_C_G0991_v1.md#projection) | I verified the projection, integral inverse, row sums and pairings in (6). |
| [Finding](#finding) | [Exterior roots](../../claims/Yin_C_G0991_v1.md#expansion) | I checked the cone, both norms in (7) and the dimension count with generalized eigenspaces. |
| [Finding](#finding) | [Fixed vector](../../claims/Yin_C_G0991_v1.md#fixed) | I checked Abel convergence, the null limit, image positivity, the strict test and the least clearing integer. |
| [Finding](#finding) | [Scalar identities](../../claims/Yin_C_G0991_v1.md#scalar) | I checked the signed shift, (8)–(9), the two integer constraints and the constant in (4). |
| [Finding](#finding) | [Equally spaced sets](../../claims/Yin_C_G0991_v1.md#equality) | I checked the shift signs, factorization (10), least denominator and both logarithmic bounds. |
| [Finding](#finding) | [Integral scalar case](../../claims/Yin_C_G0991_v1.md#comparison) | I checked the two forms, finite order, integral polynomials, exterior count and both alternatives for the lower bound. |
| [Finding](#finding) | [Commutator spectrum](../../claims/Yin_C_G0991_v1.md#rank) | I verified (11), bounded degree after monic division and eventual unit moduli on the proposed subsequence. |
| [Finding](#finding) | [Integer moments](../../claims/Yin_C_G0991_v1.md#atom) | I checked (12)–(13), the Fourier lines, positivity, uniform mass and the strict approach to one. |
| [Finding](#finding) | [Cyclic runs](../../claims/Yin_C_G0991_v1.md#runs) | I checked cancellation of the common projection and the motion condition for step one. |
| [Finding](#finding) | [Boundary columns](../../claims/Yin_C_G0991_v1.md#components) | I checked connectedness, inherited integrality, inverse positivity and the row and column estimates in (14). |
| [Finding](#finding) | [Boundary crossings](../../claims/Yin_C_G0991_v1.md#crossings) | I verified (15)–(16), the bound on exits and the contradiction with (5) for varying components and steps. |
| [Finding](#finding) | [Scope of the obstruction](../../claims/Yin_C_G0991_v1.md#limits) | I checked which conclusions require integral entries, integral coefficients or signs on the form. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the scope of the sufficient construction with the unrestricted question. |
| [Finding](#finding) | [Total measure](../../tasks/Yin_T_G0002_v1.md#original-question) | I checked the leading coefficient, multiplicities and absence of degree normalization. |
| [Finding](#finding) | [C959 v6 compression](../../claims/Yin_C_G0959_v6.md#bound) | I checked the negative block comparison as motivation for the local norm calculation. |
| [Finding](#finding) | [C959 v6 expanding space](../../claims/Yin_C_G0959_v6.md#signature) | I checked the isotropic dimension argument independently of the power sum test. |
| [Finding](#finding) | [C904 v185 comparison](../../claims/Yin_C_G0904_v185.md#statement) | I checked the two-form hypotheses, rank parameters, exterior multiplicity and absolute constants. |
| [Finding](#finding) | [C904 v185 pencils](../../claims/Yin_C_G0904_v185.md#cayley) | I checked the rank costs and the inertia comparison for general primary spaces. |
| [Finding](#finding) | [C904 v185 division](../../claims/Yin_C_G0904_v185.md#division) | I checked the comparator multiplicity, integrality, unchanged exterior spectrum and discrepancy bound used in the comparison. |
| [Finding](#finding) | [C904 v185 decision](../../claims/Yin_C_G0904_v185.md#decision-finite-order-rank-adopted) | I confirmed the adopted two-form estimate and its selected evidence. |
| [Finding](#finding) | [R562 v1886 finding](Yin_R_G0562_v1886.md#finding) | I checked the recorded review of the two-form comparison and its disclosure about the earlier primary-space input. |
| [Finding](#finding) | [R562 v1886 bindings](Yin_R_G0562_v1886.md#review-bindings) | I matched the reviewed statement, pencils and division to C904 v185. |
| [Finding](#finding) | [C345 v6 interval](../../claims/Yin_C_G0345_v6.md#statement) | I verified the fixed mass bound and the left interval at one for arbitrary cyclic orders. |
| [Finding](#finding) | [C345 v6 inversion](../../claims/Yin_C_G0345_v6.md#cosets) | I checked normalized Fourier coefficients, signed coset length, support and phase. |
| [Finding](#finding) | [C345 v6 denominator classes](../../claims/Yin_C_G0345_v6.md#isolation) | I checked the positive fraction argument, foreign intersections, signs of growing classes and the limit. |
| [Finding](#finding) | [C345 v6 decision](../../claims/Yin_C_G0345_v6.md#decision-atom-reviewed) | I confirmed the adopted uniform conclusion and selected evidence. |
| [Finding](#finding) | [R562 v6 finding](Yin_R_G0562_v6.md#atom-isolation-review) | I checked the prior finding on the Fourier convention, positivity and endpoint quantifiers. |
| [Finding](#finding) | [R562 v6 bindings](Yin_R_G0562_v6.md#review-bindings) | I matched the three C345 v6 sections and the statement-level use of Sanders's theorem. |
| [Finding](#finding) | [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the one-variable formula in the record for arXiv v1, §1, pp. 1–2. |
| [Finding](#finding) | [Hig03 singular values](../literature/Hig03/Yin_U001.md#compression) | I checked the sign reversal and the one-dimensional block in Theorem 3.2 and (3.2)–(3.3). |
| [Finding](#finding) | [Hig03 edition](../literature/Hig03/readme.md#edition) | I matched printed pp. 6–7 to the Manchester copy with its cover. |
| [Finding](#finding) | [KS20 determinant lemma](../literature/KS20/readme.md#rank-one) | I checked the attribution on p. 4 of arXiv v2 and the scope of the local column expansion. |
| [Finding](#finding) | [San20 Theorem 1.1](../literature/San20/Yin_U001.md#san20-u001) | I verified the finite abelian statement used by C345 v6 against the record for arXiv v5, §1, pp. 1–2. |
| [Finding](#finding) | [San20 normalization](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | I checked the averaging convention, uniform signed sum and limits of the recorded source inspection. |
