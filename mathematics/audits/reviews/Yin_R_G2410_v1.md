---
author: Yin
---

# The reciprocal Euler derivative with a transverse numerator

## Finding

I found no mathematical gap in (2), its clustered specialization or (17) of [C944 v24](../../claims/Yin_C_G0944_v24.md#statement) under their stated hypotheses and the source assumptions below.
The estimate in (17) uses just one long row and the numerator \(P^2A_0\).
The conclusion in each case is an upper bound for one specified orbit with coefficient one on the discriminant outside \(J\).
This review makes no Claim adoption or Task decision.

I completed this intermediate review for Sheng Yin at `2026-12-27T22:39` UTC as an isolated delegated Codex reviewer with no role in developing the proof.
I checked the entire working file at SHA-256 `1F22DC1ED304C03C5A598DA0409B724A6350586D698A365DF0B75797362CB0E2`.
I formed my initial findings from its mathematical text and the relevant mathematical bodies of C940 v1, C944 v1, C944 v17 and C901 v624 with assessment histories withheld.
I then compared the fixed input decisions, source evidence and the applicable findings and bindings.
I used no development dialogue or author defense.

### Hypotheses and local height

Here \(d\) tends to infinity, \(N=d^{1+o(1)}\), and \(\log d=O(L)\) gives \(\mathcal L=1+L+\log N=O(L)\) and \(L\to\infty\).
The argument keeps fixed support, distinct specialized powers, primitive integral coefficients, primitive direction, a simple unit root and the indicated nonvanishings.
It needs no lower bound for proper subsums beyond the stated hypotheses and no use of a small total height of the root.
For the paired support the two halves of the root equation give \(B_\gamma=2\sum_i a_i'\gamma^{n_i}=-2\epsilon\sum_i a_i'\gamma^{-n_i}\).
Using the first expression inside the unit circle and the second outside gives (1), including the common bound \(2rH\) on the circle.
The positive half is nonzero at every conjugate by injectivity.

At a finite prime the contribution before subtracting \(\log q\) is \((v(R_\gamma)-v(J)-kv(B_\gamma)+v(q))_+\).
Subtracting \(v(q)\) at each embedding gives the upper bound in (3) even when \(p\mid q\) and \(v(B_\gamma)>0\).
These subtractions sum to \(d\log q\).
The archimedean contribution uses the ordinary modulus at all \(d\) embeddings.
In C901 v624 the reciprocal alone gives equality because the derivative is integral and the scales are coprime.

### Sections and projection estimates

In rank \(s\) the diagonal instances of LLL82 (1.7) give the factor \(2^{s(s-1)/4}\) on the product of Gram–Schmidt lengths.
Primitivity identifies the complementary wedge of the full row lattice with \(\pm u\).
The normalized rows have volume bounded below, and deleting any row preserves that lower bound by the base times altitude formula.
The dual vectors \(k_i\) are uniformly bounded by the same volume comparison.
The rows extended by a row pairing to one with \(u\) form a unimodular matrix since the original rows span the kernel over the integers.
Its inverse columns project to \(k_i/\ell_i\) on \(u^\perp\), and integer column additions reduce the coefficients along \(u\).
Thus the section has character inverses, and the complementary wedge for the retained rows has norm comparable to \(N/\ell_i\).
A reduced basis for their integral kernel has \(P_1P_2\asymp M_i\), even if some retained row is short.

The binomial evaluation determinant is nonzero for distinct integer nodes of either sign.
At \(F=\mathcal R=0\) the nonzero term vector therefore gives \(2\le j_z<t\).
On the indicated torus the derivative with respect to \(S\) is \(A_z/S_z\).
Its nonvanishing gives a local graph whose difference from \(S_z\) has order \(j_z\) by evaluation on the constant fibre.
Differentiation gives order \(j_z-1\) for the restricted \(\mathcal R\) in characteristic zero.
This proves isolation in the section and excludes a common component passing through a counted point.

For the projection to \(x\), cancellation of the generic gcd in the kernel of the Sylvester map gives the stated rank \(h_0\), including \(b_2=0\).
At a fibre containing \(m\) critical points the common factor is nonzero at each point.
If both quotients specialized identically to zero they would share a vertical factor, contradicting geometric coprimality.
A surviving quotient bounds \(m\) by \(h_0\).
After extracting the common factor the specialized image lies in polynomials of degree below \(h_0\) vanishing at \(m\) distinct values, a space of dimension \(h_0-m\).
The degree bound follows from the quotient degrees before specialization and survives any loss of leading coefficients.
Consequently \(m\) independent constant row combinations of the chosen square minor vanish on the fibre, giving the required order at least \(m\).
Both projections give algebraicity for points found over either completion.

The minor has degree \(O(P_1P_2)\) and log coefficient length \(O(P_2\mathcal L)\) since \(h_0=O(P_2)\), \(P_2=O(N)\) and the original coefficient lengths are \(O(NH)\).
No bound on the sizes of coefficients of the gcd quotients enters this estimate.
Primitive minimal polynomials with the fibre multiplicities divide the minor integrally, leaving a quotient of nonnegative logarithmic measure.
Their measures count the projected absolute heights with the correct orbit sizes, including the leading coefficients.
Exchanging projections and using the monomial exponents gives \(O(M_i\mathcal L)\) for the coordinate sum.
The additional coefficients in \(A_z,L_z\) cost \(O(\mathcal L)\) per point since the directions have size \(O(N)\) and the binomial orders are below \(t\).

I checked the bounded basis argument in C944 v1 on the coprime quotients.
The reciprocal coordinate changes avoid the finite common projections and the opposite leading coefficient zeros.
The new leading coefficients in each direction are coprime with full opposite degrees.
For degrees \(s_1,s_2\) of such a pair and bound \(m\ge s_1+s_2\), the single syzygy leaves image dimension \(m+1\) for multiplier bounds \(m-s_1,m-s_2\).
Consequently reduction in the first variable preserves the second bound and reduction in the second preserves the first achieved bound.
A common nonzero clearing factor gives a spanning set of original monomials with exponents \(O(P_1),O(P_2)\).
For a basis selected there, the squared modulus of the embedding determinant is the absolute discriminant times the squared norm of the generated fractional ideal times a squared integral index.
The finite log maxima with local degrees sum to minus the log ideal norm.
Hadamard thus gives \(\delta_{E_z}\le\log D_z+O(P_1h(x)+P_2h(y))\).
The character inverses identify the generated field, and every orbit has exactly \(D_z\) points.
This proves (4) with the full coefficient dependence, including \(H>N\).

### Uniformity of the field sums

For \(S_z\ne1\) the character is nonzero and belongs to \(E_z\).
Theorem 2.1 of ND26 applies in that field even if the character generates a proper subfield or has height zero.
The character costs at most \(\ell_i\sum_l h(z_l)\) in height.
Its finite prime support costs at most \(2\sum_l h(z_l)\) because every prime in that support occurs in some coordinate and the product formula counts both signs.
One step of order at a prime over \(p\) costs \((\log p)/e\) per embedding, hence \(\log\mathrm N\mathfrak p\) over all \(ef\) embeddings inducing that prime.
This gives precisely the excess in (5), with all complex negative logarithms retained.

The absolute estimate has the factor \(U^{32^{18}}\) on the discriminant term as well as on the degree error.
Here \(N/U\le d/\log d\), \(U=d^{o(1)}\) and \(D_z\ll N\).
For a retained index \(M_i\le d^{1-\theta+o(1)}\) with \(\theta=\rho\) in (2) or \(\theta=\eta\) in (17).
Thus even after multiplication by the fixed powers of \(U\) and \(1+\log d\), the \(M_i\) terms in (5) are \(o(dL)\).
The ramified primes in (6) cost at most \(\delta_{E_z}\) after normalization by the degree.
The small rational primes cost at most \(\log(t!)\), and each excluded nonunit costs at most twice its height, including \(O(L)\) for each varying coefficient.
Summing gives (6).

### Finite discs and first orders

In the proof of (2) a positive summand at a finite place in (3) forces \(v(R_\gamma)>v(B_\gamma)\).
An integral expansion of \(b\) then forces some \(a=\mathcal A_i(\gamma^u)\) with \(0\le v(a)\le v(B_\gamma)\).
The binomial determinant divides \(V\), and some term is a unit at this prime by primitivity and the unit hypothesis.
The adjugate therefore supplies a coefficient at order between one and \(t-1\) with valuation at most \(v(V)\).
The zero constant term and linear part \(R_\gamma w+y\) after rescaling give integral recursive coefficients for \(y(w)\).
The series converges on the open unit disc, with \(f_Y/a\) a unit on the graph and \(\phi'(0)=-aR_\gamma\ne0\).
Divisibility of \(f(a^2w,0)\) by \(\phi(w)\) with integral quotient and differentiation give a coefficient of \(\phi'\) through order \(t-2\) of valuation at most
\[
 v(V)+2(t-1)v(a)+v(t!)\le 2t E .
\]

In C940 v1 normalization at the last maximizing index leaves a monic truncation and a strict tail.
Division has norm at most one, so the quotient contraction removes the tail with a unit and leaves a monic polynomial of that index with all roots in the disc.
Evaluation at zero gives the stated weighted sum, with boundary zeros contributing zero.
At a radius \(e^{-b'}\) in the value group with \(b'>\Lambda E\), each index at least \(t-1\) has weight in valuation at least \((t-1)b'>2tE+(t-2)b'\).
The nested closed discs therefore give at most \(t-2\) zeros with multiplicity as \(b'\) decreases to \(\Lambda E\), including \(E=0\).
Taking \(\lambda=1\), \(C_\lambda=0\), \(C=2t\) and \(\Lambda=2t+2\) gives \(ME\) in (7), absorbed by \(V^M\mid J\) and \(k\ge M\).

At each counted zero the affine \(T\) coordinate has nonzero derivative and implicit differentiation gives \(\mathcal R(z)=0\), \(v(A_z)=v(a)\).
The multiplicity is \(j_z-1\).
Both characters are units, \(v(\gamma/T_z-1)=2v(a)+v(w)\), and \(v(S_z-1)\ge v(a)+v(w)>v(a)\).
For \(S_z\ne1\) the linear term \(A_z(S_z^{-1}-1)\) strictly dominates all higher integral terms, proving (8).
For \(S_z=1\) the centre has exact order \(j_z\), so it differs from every chosen simple root.

At a good order-one contact the constant in \(Q(T_z(1+Z))\) has valuation \(\log p\).
Reduction agrees with the expansion at \(z\) up to the invertible clearing monomial, hence order \(j=j_z\) has unit coefficient.
All lower coefficients have valuation at least \(\log p\) since \(T_z\) is a character in the unramified critical field completion.
At the positive-valuation displacement only the constant and order \(j\) can be minimal, forcing \(v(Z_0)=(\log p)/j\).
In the derivative the order \(j\) term contributes valuation \((j-1)(\log p)/j\) since \(p>t\).
Every other term has valuation at least \(\log p\).
The derivative in \(Z\) is \(T_z Q'(\gamma)\) there and \(R_\gamma=\gamma^{m+1}Q'(\gamma)\), so (9) is exact.

Positivity requires \(p\nmid J\), and the value group of \(K_{\mathfrak P}\) forces \(j\mid e\).
Each removed pair of embedding and prime is counted once, even with multiple contacts.
The \(ef_0\) embeddings over \(\mathfrak P\) thus cost at most \((e-1)f_0\log p\), bounded by the prime's contribution to the log norm of the different.
The lower bound for the different suffices for (10) even without identifying \(e\) exactly.

For the other contacts the primitive shifted polynomial has unit Gauss norm since \(T_z\) is a unit and translation by one has integral inverse.
Dividing by the exact central power preserves the norm and leaves \(T_z^{-m}L_z\) or \(T_z^{-m}F(T_z^u)\) at zero.
Factoring into linear terms gives the sum of positive root valuations in (11).
For fixed \(i,z,p\) distinct embeddings give distinct displacements since \(\beta\) generates \(K\), and each costs at most \(t-2\) copies.
A remaining positive order \(j'\) is bounded by \(2(j'-1)_++\mathbf1_{\mathfrak p\ {\rm bad}}\).
Summing the \(D_z\) copies of each normalized quantity over an orbit recovers the unnormalized field sum, which bounds every subsum by nonnegativity.
Applying (4) to the positive valuations of \(A_z,L_z\) and (5)–(6) to the orders gives (12).

### Complex contacts and both scales

The coefficients of \(b\) in the real basis \(u/N,k_1,\ldots,k_{r-1}\) are uniformly bounded by the stated pairings.
This gives either a direct bound for \(\log^-|R_\gamma/N|\) or \(m_0\ge e^{-C_1E}\).
The bounded frequencies and \(E\ge\mathcal L+N|\log|\gamma||\) control all required derivatives even at large \(H\).
The scaled Vandermonde determinant loses at most \(O(1+\log N)\) on the logarithmic scale.
The term moduli are at least \(e^{-O(E)}\), so the zero constant coefficient gives (14) by inversion.

The derivative bound \(1/4\) and displacement \(r_0/8\) make the iteration a contraction into its disc, uniformly on \(|s|\le r_0^2\).
There \(|f_w|\ge m_0/2\) on the graph.
The integral factor in the identity for \(f(s,0)\) has its first \(t\) coefficients bounded by \(e^{O(E)}\) by Cauchy's estimate.
Thus some derivative coefficient through order \(t-2\) is at least \(e^{-C_5 E}\) in modulus.
On \(|Z|\le2\) the tail starting at order \(t-1\) costs \(O(e^{O(E)}\varrho^{t-1})\) before division by \(D'\).
The remaining factor \(\varrho\) after normalization makes the tail uniformly small for large fixed \(D\).
Compactness gives the uniform positive circle bound since each nonzero truncation has only finitely many root moduli.
Rouché gives the count and Jensen gives (15) using \(|R_\gamma/N|=m_0|\phi'(0)|\).
Shrinking the radius costs at most \(\log 2\) per zero, including any omitted in the annulus.

At a counted zero \(f_s=0\), \(A_z=f_w/\ell_i\), and the derivative of \(\log T\) along the graph equals \(1/N\).
Since \(S=e^{\ell_i\phi}\), this again gives multiplicity \(j_z-1\).
Writing \(\xi=\ell_i\phi(s)\) gives \(T_z=\gamma e^{s/N-c_i'\xi}\) and \(|\xi|+|\gamma/T_z-1|\ll Ne^{C_4 E}|s|\).
The first variation in \(F(z\exp(-\xi h_i))\) is exactly \(-\xi A_z\).
For \(S_z\ne1\) the relative remainder is \(O(N^3 e^{(C_1+C_8)E}|\xi|)\) since \(|A_z|\gg e^{-C_1 E}/N\).
Enlarging \(D\) gives relative error at most \(1/4\) and \(|e^\xi-1|\le3|\xi|/2\), proving the factor \(1/2\) in the centre bound.
This excludes zero displacement, and simplicity excludes it when \(S_z=1\).
The same enlargement ensures \(\varrho|\gamma/T_z-1|\le N^{-2}|s|\), giving both assertions in (16).

For a fixed \(i,z\) each displacement now contributes at most \(t-2\) times to Jensen at radius \(N^{-2}\).
The removed central power leaves a holomorphic function with nonzero centre even for negative exponents.
Boundary zeros have integrable logarithms and contribute zero.
The two perturbations cost bounded factors since \(N|\xi|=o(1)\) and \(N|Z|=1/N\), while division costs at most \(2t\log N\).
This leaves \(O(\mathcal L+\sum_l|\log|z_l||)\) on the boundary.
The centre costs \(\log^-|L_z|\) or at most \(\log 2+\log^-|A_z|+\log^-|S_z-1|\).
Equations (4)–(5) and the product formula bound the grouped total by \(o(dL)\).

From (1), \(cN|\log|\gamma||\le CL+\log^-|B_\gamma|\).
Consequently the constant \(C_9\) after fixing \(D\) depends only on the specified support, vector bound and constants in (1).
The threshold for (2) is independent of \(J_0\), the separation exponent and the choice of embedding.
For fixed odd \(k\ge\lceil\max(M,C_9)\rceil\), the displayed \(J=J_0V^M\) and \(q\equiv1\bmod J\) are coprime with \(\log(Jq)=O(L)\).
The lower bound on \(\log(q/J)\) absorbs \(kCL+C_9\mathcal L\), and \(C_9-k\le0\) absorbs the negative logarithm of the numerator base.
The nonnegative zero sum therefore bounds the entire contribution at infinity.
Combining with (12) and dividing by \(d\) proves (2).

### One long row for three pairs

In rank three \(\ell_1\ell_2\ge N\), so the longest row supplies \(\eta=1/2\).
For a chosen admissible row the change \(h_i'=h_i+n u\) preserves the integral basis, replaces \(c_i'\) by \(c_i'+n\), and leaves \(k_i\) unchanged.
It replaces \(T\) by \(TS^{-n}\) and preserves \(S\).
At a critical point the transverse value changes by \(n\mathcal R(z)=0\), and the order and leading coefficient on the \(u\) fibre are intrinsic to \(z\).
At the chosen root the change is \(nR\).
If the initial value vanishes, take \(n=-1\) for \(c_i'>0\) and \(n=1\) otherwise.
This preserves the coefficient bound and gives a nonzero value simultaneously at every embedding.
All contacts are constructed using the final character \(T\).

Integrality gives \(v(A_0)\le v(P^2A_0)\) at each finite embedding, supplying the one required origin estimate.
At infinity, for \(s_\gamma=|\log|\gamma||\) we have \(|P_\gamma|\le6H e^{-n_{\min}s_\gamma}\) and \(|(A_0)_\gamma|\ll NH e^{Ns_\gamma}\).
Their product with \(P_\gamma\) taken twice gives decay at rate \(2n_{\min}-N\ge N/2\) eventually.
Also \(\log^-|(A_0)_\gamma|\le\log^-|(B_0)_\gamma|+2\log(6H)\).
If \(|R_\gamma|\ge |(A_0)_\gamma|/2\) the direct cost is at most \(\log(2N)+\log^-|(A_0)_\gamma|\).
Otherwise the fixed direction supplies \(|D_{k_i}F|\ge\ell_i|(A_0)_\gamma|/2\).
These estimates supply both alternatives with the new \(E\).
Only the selected index enters the field sums, including the empty critical set case.
The same scale construction with these constants proves (17) without any estimate for the shortest row.

### Source evidence and limits

I used the local source units and fixed reviews for Hexagon 2612.05226v1, Theorem 2.1 on page 6 and the method on pages 11–20.
The ND26 U001 and Ser26 U001 digests agree with R2337 v1, the R2334 v1 digest agrees with the one recorded there, and the ND26 U002 digest agrees with R2340 v1.
For C940 v1 and C944 v1 the prefixes ending with the final mathematical line and its newline match the working hashes in R2336 v1 and R2355 v1 respectively.
I checked the decisions recorded in the cited physical versions.
C944 v1 uses a coefficient size restriction and a subsum assumption in its theorem.
For (4) I checked the inherited bounded basis construction and determinant estimate as well as the new size and orbit bounds.
The comparisons with C901 v624 and C944 v17 use only their local height and different calculations.

For the asymmetric estimate I accept the recorded two-step specialization of Ser26 at `6b1a33c1a32933e35fb9584b09ac00f74f4eea16` within the transcription and external verification scope of R2334 v1 and R2337 v1.
The degree and discriminant parameters in the range lemma apply for arbitrary number fields, and the chart width is \(27\le32\).
The common point and valuation sets precede the tests, so the first family supplies simultaneous decay.
With \(t\) denoting the valuation parameter in ND26, the strict weight bound on the coefficients in the elimination identity leaves the factor \(e^{-t}\) needed for the second family.
The large-height argument with \(Y=U^{32}\) uses the auxiliary height bound \(Uh(x)\).
The complementary small heights are covered by \(h(x-1)\le h(x)+\log 2\).
The alternative covering estimate in ND26 U001 suffices independently of the sharper attribution in the preprint.
The primewise different input follows from the trace and norm formulas recorded for Con26g.
The local argument above uses the lower bound alone and C940's separate proof of the closed-disc estimate.

I relied on the reported external build and kernel checks, export fidelity and correspondence of the intermediate declarations to that release.
The reference traversal in J218 establishes no type check.
I did not reopen the original source files, repeat the formal checks or independently prove Witt vanishing.
The fixed source reviews cover the cited inputs at their recorded scope.
The upper bounds leave cancellation, integer content, lower bounds for the same quotient and the existence of the required sparse relations on general inputs outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C944 v24 context](../../claims/Yin_C_G0944_v24.md#origin) | I separated the earlier method and its coefficient restrictions from the new estimates. |
| [Finding](#finding) | [C944 v24 statement](../../claims/Yin_C_G0944_v24.md#statement) | I checked all sequence hypotheses, the threshold, the prescribed divisor and the conclusion in (2). |
| [Finding](#finding) | [Paired specialization](../../claims/Yin_C_G0944_v24.md#pairs) | I checked the support, the two expressions for the derivative and the radial bound. |
| [Finding](#finding) | [Local height](../../claims/Yin_C_G0944_v24.md#places) | I checked the signs, local degrees and the subtraction at primes of the denominator in (3). |
| [Finding](#finding) | [Sections](../../claims/Yin_C_G0944_v24.md#sections) | I checked the integral and real bases, both characters, critical locus, orders and isolation. |
| [Finding](#finding) | [Critical fields](../../claims/Yin_C_G0944_v24.md#fields) | I checked both projection minors, multiplicities, varying coefficient costs, basis and discriminant in (4). |
| [Finding](#finding) | [Excess orders](../../claims/Yin_C_G0944_v24.md#excess) | I checked the field normalization, parameter choice and all exceptional primes in (5) and (6). |
| [Finding](#finding) | [Finite graph](../../claims/Yin_C_G0944_v24.md#finite) | I checked the direction, low coefficients, rescaling, differentiation and the open threshold in (7). |
| [Finding](#finding) | [First orders](../../claims/Yin_C_G0944_v24.md#first) | I checked the linear term in (8), exact derivative valuation in (9) and single charge in (10). |
| [Finding](#finding) | [Finite grouping](../../claims/Yin_C_G0944_v24.md#groups) | I checked the central orders, unit Gauss norm, orbit multiplicities and remaining cost in (11) and (12). |
| [Finding](#finding) | [Complex graph](../../claims/Yin_C_G0944_v24.md#complex) | I checked the constants, determinant, contraction, tail, zero count and Jensen inequality in (13)–(15). |
| [Finding](#finding) | [Displacements](../../claims/Yin_C_G0944_v24.md#discs) | I checked the first variation, multiplicities, nonzero displacement in (16) and grouped Jensen sums. |
| [Finding](#finding) | [Common integers](../../claims/Yin_C_G0944_v24.md#scales) | I checked the quantifier order, coprimality, size, absorption and division by the degree. |
| [Finding](#finding) | [Single long row](../../claims/Yin_C_G0944_v24.md#one-plane) | I checked the integral shift, common character, two local bounds for the new numerator and the full conclusion in (17). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0944_v24.md#scope) | I checked the stated external reliance and the limits of both upper bounds. |
| [Finding](#finding) | [C901 v624 scales](../../claims/Yin_C_G0901_v624.md#sums) | I compared the reciprocal height splitting with (3) for a numerator that can have positive valuation. |
| [Finding](#finding) | [C901 v624 decision](../../claims/Yin_C_G0901_v624.md#decision-upper-bound-at-the-chosen-scales) | I checked the scope of the five-term comparison. |
| [Finding](#finding) | [C944 v17 comparison](../../claims/Yin_C_G0944_v17.md#different) | I checked the value group and the cost per embedding in the original root field. |
| [Finding](#finding) | [C944 v17 decision](../../claims/Yin_C_G0944_v17.md#decision-upper-on-a-plane-curve) | I identified the comparison as a local step of the plane curve estimate. |
| [Finding](#finding) | [C944 v1 method](../../claims/Yin_C_G0944_v1.md#origin) | I identified the source and local zero estimate used by the earlier argument. |
| [Finding](#finding) | [C944 v1 hypotheses](../../claims/Yin_C_G0944_v1.md#statement) | I checked the restrictions on coefficients and subsums in the prior theorem. |
| [Finding](#finding) | [C944 v1 embeddings](../../claims/Yin_C_G0944_v1.md#line) | I checked the local degree convention and the derivative of the cleared polynomial. |
| [Finding](#finding) | [C944 v1 lattice](../../claims/Yin_C_G0944_v1.md#lattice) | I checked the primitive wedges, normalized dual vectors and integral columns. |
| [Finding](#finding) | [C944 v1 critical locus](../../claims/Yin_C_G0944_v1.md#critical) | I checked the fibre orders and the graph over either completion. |
| [Finding](#finding) | [C944 v1 projections](../../claims/Yin_C_G0944_v1.md#minor) | I checked the generic rank and the multiplicity argument with possible common components. |
| [Finding](#finding) | [C944 v1 basis](../../claims/Yin_C_G0944_v1.md#fields) | I checked the bounded monomial span and determinant inequality (3) over the rational base. |
| [Finding](#finding) | [C944 v1 finite equation](../../claims/Yin_C_G0944_v1.md#finite) | I checked the graph and linear comparison with unit coordinates and the new local error. |
| [Finding](#finding) | [C944 v1 grouping](../../claims/Yin_C_G0944_v1.md#groups) | I checked the central power removal and the conversion from normalized sums to orbit costs. |
| [Finding](#finding) | [C944 v1 complex equation](../../claims/Yin_C_G0944_v1.md#complex) | I checked the contraction and rescaled Taylor estimates with variable coefficient size. |
| [Finding](#finding) | [C944 v1 smaller radius](../../claims/Yin_C_G0944_v1.md#jensen) | I checked the displacement and the boundary cost with the additional logarithmic coefficient term. |
| [Finding](#finding) | [C944 v1 decision](../../claims/Yin_C_G0944_v1.md#decision-relative-ramification) | I matched the adopted arguments to the relevant fixed sections. |
| [Finding](#finding) | [C940 v1 statement](../../claims/Yin_C_G0940_v1.md#statement) | I matched the local assumptions and the constants in (2) and (3). |
| [Finding](#finding) | [C940 v1 scaling](../../claims/Yin_C_G0940_v1.md#gauss) | I checked the last maximizing index, the unit disc algebra and the constant case. |
| [Finding](#finding) | [C940 v1 division](../../claims/Yin_C_G0940_v1.md#division) | I checked the norm bounds and extension by continuity. |
| [Finding](#finding) | [C940 v1 fixed point](../../claims/Yin_C_G0940_v1.md#contraction) | I checked the strict tail and the unit multiplier. |
| [Finding](#finding) | [C940 v1 roots](../../claims/Yin_C_G0940_v1.md#roots) | I checked splitting by approximation, multiplicities and the identity at zero. |
| [Finding](#finding) | [C940 v1 estimate](../../claims/Yin_C_G0940_v1.md#application) | I checked the exhaustion and its use for (7), including zero local error. |
| [Finding](#finding) | [C940 v1 limits](../../claims/Yin_C_G0940_v1.md#scope) | I checked the separate requirements on the input series. |
| [Finding](#finding) | [C940 v1 decision](../../claims/Yin_C_G0940_v1.md#decision-closed-disc-formula) | I matched the proved estimate to its actual hypotheses. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked absolute height, primitive leading coefficients, field invariance and logarithmic measure. |
| [Finding](#finding) | [LLL82 U001 reduction](../literature/LLL82/Yin_U001.md#reduction) | I checked the diagonal length bounds and their product in both ranks. |
| [Finding](#finding) | [LLL82 U001 existence](../literature/LLL82/Yin_U001.md#complexity) | I used the reduction statement for an integral Gram matrix in the real span. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centred formula, signs and boundary zeros for the two Jensen applications. |
| [Finding](#finding) | [Con26g U001](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked the primewise lower bound and norm of the different in the conventions of (6) and (10). |
| [Finding](#finding) | [ND26 edition](../literature/ND26/readme.md#edition) | I identified Hexagon 2612.05226v1 and its page numbering through the source records. |
| [Finding](#finding) | [ND26 evidence](../literature/ND26/readme.md#independent) | I traced the cited independent evidence for sections 2 and 3 only. |
| [Finding](#finding) | [ND26 U001 normalization](../literature/ND26/Yin_U001.md#nd26-u001) | I matched Theorem 2.1 to the height, radical, excess and varying field in (5). |
| [Finding](#finding) | [ND26 U001 local means](../literature/ND26/Yin_U001.md#charts) | I checked the contribution of a single valuation step and the two signs of the logarithm. |
| [Finding](#finding) | [ND26 U001 covering](../literature/ND26/Yin_U001.md#approximation) | I checked the recorded substitute covering bound and the height range of the auxiliary element. |
| [Finding](#finding) | [ND26 U001 Witt steps](../literature/ND26/Yin_U001.md#witt) | I checked the two families, simultaneous tests and strict weight margin. |
| [Finding](#finding) | [ND26 U001 polynomial](../literature/ND26/Yin_U001.md#auxiliary) | I checked the weight range and the elimination bound used by the tests. |
| [Finding](#finding) | [ND26 U001 uniform estimate](../literature/ND26/Yin_U001.md#conclusion) | I checked the small and large height regimes and absolute constants used for (5). |
| [Finding](#finding) | [ND26 U002 different](../literature/ND26/Yin_U002.md#nd26-u002-different) | I checked the trace argument and the cost of the ramified primes of each critical field. |
| [Finding](#finding) | [ND26 U002 first orders](../literature/ND26/Yin_U002.md#nd26-u002-tame) | I compared the simple-contact calculation and remaining groups with (8)–(12). |
| [Finding](#finding) | [ND26 U002 complex estimate](../literature/ND26/Yin_U002.md#nd26-u002-infinity) | I compared the rescaled tail, circle choice, zero count and complex coordinates. |
| [Finding](#finding) | [Ser26 U001 source](../literature/Ser26/Yin_U001.md#ser26-u001) | I matched the release underlying the specialization used in ND26. |
| [Finding](#finding) | [Ser26 U001 range](../literature/Ser26/Yin_U001.md#parameters) | I checked the unrestricted field degree and normalized discriminant threshold. |
| [Finding](#finding) | [Ser26 U001 charts](../literature/Ser26/Yin_U001.md#charts) | I checked width, degree, coefficients and the local multiplier conditions. |
| [Finding](#finding) | [Ser26 U001 tests](../literature/Ser26/Yin_U001.md#chain) | I checked the common chain, weighted tests and order of quantifiers. |
| [Finding](#finding) | [Ser26 U001 evidence](../literature/Ser26/Yin_U001.md#verification) | I checked the extent of the reported external verification and the limits of the transcription. |
| [Finding](#finding) | [ND26 v1 Theorem 2.1](../../literature/pdf/ND26--hexagon-v1.pdf#page=6) | I checked the page 6 statement through ND26 U001 and R2337 without direct PDF access. |
| [Finding](#finding) | [ND26 v1 local method](../../literature/pdf/ND26--hexagon-v1.pdf#page=11) | I compared the method on pages 11–20 through the cited U002 passages and R2340. |
| [Finding](#finding) | [R2334 v1](Yin_R_G2334_v1.md#finding) | I matched the reviewed two-step specialization and the Ser26 unit digest. |
| [Finding](#finding) | [R2334 range](Yin_R_G2334_v1.md#range-and-input-point) | I checked the arbitrary number field instance and parameter substitution. |
| [Finding](#finding) | [R2334 charts](Yin_R_G2334_v1.md#size-charts-and-local-choices) | I compared both families with the chart and height requirements. |
| [Finding](#finding) | [R2334 tests](Yin_R_G2334_v1.md#the-two-tests) | I checked the semantics of the two consecutive tests at the common point. |
| [Finding](#finding) | [R2334 external evidence](Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | I checked the stated export correspondence and the limits of the checker reports. |
| [Finding](#finding) | [R2334 targets](Yin_R_G2334_v1.md#review-bindings) | I matched the bound Ser26 sections and the reported formal source scope. |
| [Finding](#finding) | [R2336 v1](Yin_R_G2336_v1.md#finding) | I matched the C940 v1 mathematical body to the earlier working digest. |
| [Finding](#finding) | [R2336 targets](Yin_R_G2336_v1.md#review-bindings) | I checked coverage of the closed-disc statement and application. |
| [Finding](#finding) | [R2337 v1](Yin_R_G2337_v1.md#finding) | I matched Theorem 2.1 and the recorded hashes of the source units and R2334. |
| [Finding](#finding) | [R2337 normalization](Yin_R_G2337_v1.md#statement-and-local-choices) | I checked the local weights and the power on the discriminant term. |
| [Finding](#finding) | [R2337 approximation](Yin_R_G2337_v1.md#simultaneous-approximation-and-the-covering-constant) | I checked the sufficiency of the alternative covering estimate. |
| [Finding](#finding) | [R2337 criterion](Yin_R_G2337_v1.md#the-two-step-input-and-the-polynomial-criterion) | I compared the application of the two tests with the Ser26 transcription. |
| [Finding](#finding) | [R2337 construction](Yin_R_G2337_v1.md#construction-for-every-sufficiently-large-prime) | I checked the weight ceiling and strict degree bound for elimination. |
| [Finding](#finding) | [R2337 limits](Yin_R_G2337_v1.md#uniformity-and-evidence-limits) | I checked that the estimate is uniform in the degree and ramification. |
| [Finding](#finding) | [R2337 targets](Yin_R_G2337_v1.md#review-bindings) | I matched the source edition, the theorem and the scope of the Witt evidence. |
| [Finding](#finding) | [R2340 v1](Yin_R_G2340_v1.md#finding) | I checked the fixed equation scope and the recorded ND26 U002 digest. |
| [Finding](#finding) | [R2340 limits](Yin_R_G2340_v1.md#evidence-limits) | I checked the stated dependence on the separate height and disc estimates. |
| [Finding](#finding) | [R2340 targets](Yin_R_G2340_v1.md#review-bindings) | I checked the relevant bindings for the local method, different and C940. |
| [Finding](#finding) | [R2355 v1](Yin_R_G2355_v1.md#finding) | I matched the C944 v1 mathematical body to its earlier working digest. |
| [Finding](#finding) | [R2355 fields](Yin_R_G2355_v1.md#labels-elimination-and-field-discriminants) | I compared the earlier reduction and determinant checks with the step retained in (4). |
| [Finding](#finding) | [R2355 limits](Yin_R_G2355_v1.md#source-evidence-and-limits) | I checked the scope of the earlier evidence for a single orbit. |
| [Finding](#finding) | [R2355 targets](Yin_R_G2355_v1.md#review-bindings) | I compared the C944 v1 targets with the exact passages used in v24. |
