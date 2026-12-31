---
author: Yin
---

# A uniform gap for the odd skew pencil with unrestricted border

## Finding

At 2026-12-31T12:57 UTC I found no mathematical gap in the full statement and argument of [C1020 v2](../../claims/Yin_C_G1020_v2.md#statement).
The SHA-256 of the entire working file was `75028D7CADCDB194051460BD19E3D8A2D1B8F45283A8D7A0C4835DDCE6495B3E`.
The absolute constants work for every dimension and every odd border under the stated assumptions.
The bound for \(t\) covers \(h=1,2\), and the bound for total logarithmic measure covers every \(h>0\).

I reviewed this intermediate Claim for Sheng Yin as a separate agent in an isolated context with no role in developing the proof.
The assignment identified the fixed candidate, the questions to test and the adoption of earlier inputs.
I formed my initial findings from the candidate and the relevant mathematical passages of its inputs before consulting their decision records and prior review findings.
I then checked the [row and pencil decision](../../claims/Yin_C_G1020_v1.md#decision-rational-row-count), the [rank decision](../../claims/Yin_C_G0960_v1.md#decision-rank-and-index), the corresponding scopes of [R3115](Yin_R_G3115_v1.md#finding) and [R2467](Yin_R_G2467_v1.md#finding), and the source evidence.
This finding addresses the pencil alone and makes no Task assessment.

### The two index arguments

In C960 v1 all singular values of an orthogonal matrix are one.
The sign cube lies in a single translate of \(2\mathbb Z^n\), so its images modulo \(2\mathbb Z^n\) take at most \(q\) values by the kernel defining \(q\).
The uniform law on a largest class has entropy deficit at most \(\log q\) and satisfies (9) there with \(A=U\), \(c=0\) and \(L=0\).
I checked the tensorization by convexity of two-point entropy and the reversed integration and multiplication for negative tilt in (6).
The periodic squared sine vanishes on the class, and the cosine product controls the signed rounding error since the entries exceeding \(1/\sqrt2\) in modulus occupy distinct rows and columns.
The squared flip remainders sum to \(O(\|U-J\|_F^2)\), so (11) allows absorption in (7) for a fixed small tilt.
For \(r=\operatorname{rank}(U-J)\) independent rows of \(U-J\) the fibers have size at most \(2^{n-r}\), and the translated lattice sum has base \(C_*<2\).
Thus the entropy comparison gives \(r\ll\log q\), including \(r=0\) at \(q=1\).

Appending the complementary coordinate rows and multiplying by a basis of the integral preimage gives \(q\) times each minor up to sign.
The preimage for \(I-UJ^\top\) is the original lattice multiplied by \(J\).
In C1020 v1 the signed partial permutation has operator norm at most one, so its trace pairing with \(I-UJ^\top\) bounds the matching size by \(O(\sqrt q\log q)\).
Removing both sets of indices leaves minors of order two smaller than \(1/q\) in modulus.
The compression has rank at most one and trace at most two, and each surviving nonintegral row contributes at least \(1/q\) to that trace.
This proves the required \(m\ll q\) for any rational orthogonal input.
Conversely, for a rational \(W\) of index \(q_W\), the quotient of \(\mathbb Z^n+W\mathbb Z^n\) by \(\mathbb Z^n\) has order \(q_W\).
A basis determinant of the larger lattice has modulus \(1/q_W\) and expands in integral combinations of minors of \(W\), including the empty minor.
Thus a common denominator \(D\) of all minors satisfies \(q_W\mid D\).

For \(V=I-UJ^\top\) the squared row norms are \(2V_{ii}\) and sum to at most \(4\operatorname{rank}V\).
The threshold in v2 discards \(O(q^{1/3}\log q)=O(\sqrt q)\) rows.
The seventh minor estimate is strict for \(q>2^{21}\), and \(m\ll q\) excludes \(q\le 2^{21}\) from the case \(m>K_0H\sqrt q\) for sufficiently large absolute \(K_0\).
The retained matrix has rank at most six and squared Frobenius norm at most 24.
At least \(m/2\) retained rows are nonintegral in \(U\), so some diagonal entry satisfies \(1/q\le\delta\le24/m\), with the sign taken from \(J\).

After signing the input column and placing the pivot first, \(a=(1,-s^\top/\delta)^\top\) and \(s^\top Z=-(1-\delta)r^\top\).
Thus \(a^\top U\) on the other columns equals \(r^\top/\delta\) in these coordinates.
Reflection gives the positive correction \(Z+sr^\top/\delta\) and fixes the pivot column at the first coordinate vector.
Multiplication of a corrected minor by \(-\delta\) gives the original bordered minor minus the corresponding minor of \(Z\), since the top left entry decreased by one.
The converse minor argument shows that \(q(U')\) divides \(D=q\delta\), since undoing signed permutations preserves the index.

### The pencil and the first chain estimate

The odd entries make the rows of the polynomial matrix congruent modulo two, giving integrality after the \(n\) subtractions and divisions.
The value at one is \(-2\), so \(g=\operatorname{cont}(P)\) divides two and divides \(h\).
Skew symmetry gives invertibility of \(I+uC\) for real \(u\) and \(UB=B^\top\) with \(U\) rational orthogonal.
Reduction of \(B\) modulo two has rank one even for \(n=1\).
The image of doubling modulo \(B\mathbb Z^n\) therefore has size \(2^{1-n}\det B=q\), and elimination gives \(v^\top w=1+2h/q\).

In the root calculation of v1, the imaginary part of \(G(s)\) has the sign of \(\operatorname{Im}s\) off the real axis since \(v\ne0\).
On the nonnegative axis \(G\) increases strictly from \(G(0)=0\) to \(G(1)=1+2h/q>1\) and continues increasing.
Negative arguments, possible poles and the omitted point \(z=-1\) give only circle points.
The positive solution \(s=t^2\) gives the simple reciprocal pair, so
\[
 m(F)=\log(h/g)+\log((1+t)/(1-t)).
\]
For \(h>2\) the integer \(h/g\) is at least two, which suffices since \(H\ge1\).
Indeed for \(n=1\) and odd \(v_1\) with \(|v_1|\ge3\) one has \(h=(v_1^2-1)/2\ge4\) and \(t=1/|v_1|\).
This tests the need for the restriction on the parameter bound.

For \(h=1,2\) the two mixed products give \((1+t)w^\top x=1+t\|w\|^2\), hence \(\|e\|^2=2h\rho/q\).
The identity \(2B^{-1}(I+tC)=(1+t)I+(1-t)U\) yields (4).
On signed rows \(w_s\) is integral by oddness, so at most five such rows enlarge the exceptional set.
Outside it \(e=x\) and each cycle vanishes by contraction.
On the \(b\) vertices of a nonzero chain outside the exceptional set, the squared ratio of the sum of absolute values to the Euclidean norm is
\[
 t^{-1}(1-\rho^b)/(1+\rho^b)\le t^{-1}.
\]
Distinct chains end at distinct exceptional vertices.
Including the exceptional coordinates gives \(\|e\|_1\le\sqrt{M(1+1/t)}\|e\|\), even if there are no chains.
The support bound on \(w\) gives \(\|v\|_\infty\le H\sqrt{5M}\).
For \(m\le K_0H\sqrt q\) one has \(M\le(K_0+5)H\sqrt q\), proving the required estimate on \(v^\top e\).

### The sign in (7) and the residual border

For \(m>K_0H\sqrt q\), the reflected row count is \(|\mathcal E|\ll D\).
In the original coordinates \(a^\top B^\top=k^\top/\delta\), giving \(U'B=B^\top-ak^\top\).
Thus \((I+U')B=2I-ak^\top\), which annihilates \(a\) because \(k^\top a=\delta\|a\|^2=2\).
This gives \(U'k=-k\).
Also \(BU=B^\top\) gives the direct check \(k=Be_i-\varepsilon B^\top e_j\), an integral vector of maximum norm at most \(2H\).

The exceptional rows use only the \(|\mathcal E|\) unused columns.
Restricting (7) to column \(l\) with \(k_l\ne0\) therefore bounds \(\|a_{\mathcal E}\|\) by \(2H\sqrt{|\mathcal E|}/|k_l|\).
Since \(H^2\delta|\mathcal E|\ll H^2q/m^2\ll K_0^{-2}\), one absolute choice of \(K_0\) ensures complementary squared norm at least \(1/\delta\).
Minimizing the ratio there gives \(\theta^2\le5\delta\).
The common shift of \(w_s\) is \(-\delta a_s a^\top U'v/2\), so subtracting the relation at \(s_0\) times \(n_s/n_{s_0}\) cancels it exactly.
Consequently \(\|w_0\|_1\le 2H\|w_0\|^2+\sqrt{|\mathcal E|}\|w_0\|\), with \(\|w_0\|\le\sqrt5+\sqrt{10}\).
This proves (9), and (10) uses both \(M\ll q\) and \(DM/q=\delta M\ll1\).

### All paths after reflection

Substitution of \(U=J_aU'\) gives the positive term \(\rho\nu a\) in the equation for \(e+\rho U'e\).
On \(s\to j\) one has \(\varepsilon_s k_s=-k_j\).
After deleting \(l\), skew symmetry in (8) gives \(k_l k_s a_s=k_jB_{jl}-k_sB_{sl}\), yielding exactly \(\phi_j-\phi_s\) in (12).
The deleted set has size at most \(|\mathcal E|+1\).
Each removed vertex can create at most one new vertex of indegree zero, so at most \(2|\mathcal E|+1\) paths remain, including isolated vertices.

Along each path \(k_s\) has at most two values since its modulus is constant.
There are at most \(4H+1\) choices for \(n_s\), each fixing \(a_s\) and a single translate of \(\mathbb Z\) for \(w_s\).
That translate meets \([-\sqrt5,\sqrt5]\) in at most five points.
With \(2H+1\) choices for \(B_{sl}\), the level count is at most \(10(4H+1)(2H+1)\) regardless of the border, \(\gamma\) or \(\nu\).

For (2), \(Y_i=\phi_{i+1}+\rho y_{i+1}\) and \(Y_{i+1}=\phi_{i+1}+y_{i+1}\).
Integration of the distance to the levels along this segment costs at most \((1-\rho)y_{i+1}^2\).
The segments cover the interval of length \(b=|Y_L-Y_1|\), on which the distance integrates to at least \(b^2/(8K)\) by the excluded lengths.
Since \(Y_L-Y_1=(1-\rho)\sum_{i=2}^L y_i\), adding the first term proves (2) also for singleton paths and equal endpoints.
Summing the closing equations kills every cycle, including loops.
Cauchy–Schwarz over the paths and separately over deleted coordinates gives
\[
 |k^\top e|\ll (H\sqrt{D/(1-\rho)}+\sqrt D)\|y\|
       \ll H^2\sqrt{D/(qt)}
\]
by \(\|y\|\le2H\|e\|\) and \(1-\rho\ge t\).
Multiplication by \(|\theta|/\delta\le\sqrt{5/\delta}\) cancels the factor \(\sqrt{D/q}\).
Both cases now give \(t^{-1/2}\le5\sqrt t+O(H^2)\), proving the fourth power bound.
The exterior logarithm is at least \(2t\).
The weighted square in v1 gives \(\|v\|^2-\|Cv\|^2/\|v\|^2\le t^{-2}\ll H^8\), which is absolute for signs.
Together with the v1 border bound this forces both maxima to diverge in any shrinking family with \(h>0\).
The estimates leave the case of simultaneous growth open.

### An unbounded border tested for a counterexample

I tested the large \(m\) argument with a border parallel to \(k\) and a single long path after deletion.
Take \(h=1,2\), odd \(c\ge3\), \(n=c^2-2h\), \(v=c\mathbf1\) and \(a_i=(-1)^{i-1}\) for \(1\le i\le n\).
Use cyclic indices, write \((Tz)_i=z_{i+1}\) and put
\[
 B_{ll}=1,\qquad B_{l+r,l}=2\sum_{j=0}^{r-1}a_{l+j}-1\qquad(1\le r<n).
\]
Complementary sums add to one, so \(B-I\) is skew with odd off-diagonal entries and \(H=3\).
Successive differences give \((I-T)B=2I-2a\mathbf1^\top\), hence \(Ba\) is constant and \(a^\top Ba=n\) gives \(Ba=n\mathbf1\).
Multiplying by \(B\) verifies \(U=(I-2aa^\top/n)(-T)\).
Since \(n\) is odd, the integrality condition on integral columns \(y\) is \(n\mid a^\top Ty\), giving \(q=n\) by surjectivity modulo \(n\).
Every row has an entry of modulus \(2/n\), so \(m=n\).
With \(w=ca/n\) the leading coefficient is indeed \(q(\|w\|^2-1)/2=h\).
The negative pivot in row one and column two has \(\delta=2/n\), giving \(D=2\), \(U'=-T\) and \(k=2\mathbf1\).
Deleting one vertex leaves a path on \(n-1\) vertices.

For \(z=(I-\rho T)^{-1}a\), (4) makes \(x\) proportional to \(z\).
Using \(\rho Tz=z-a\) gives \(x=(1-\rho)c z/(2a^\top z-n)\), hence \(tc^2=2a^\top z-n\) by \(\mathbf1^\top z=1/(1-\rho)\).
The \(r\) wrapped entries reverse the alternating sign rule, so \(a^\top T^r a=(-1)^r(n-2r)\) for \(0\le r<n\).
Summing the geometric series and its derivative yields
\[
 tc^2=\frac{2}{1-\rho^n}\sum_{r=0}^{n-1}(-\rho)^r(n-2r)-n
     =nt+(1-t^2)\frac{1+\rho^n}{1-\rho^n}.
\]
Thus \(2ht>1-t^2\), giving \(t>\sqrt{h^2+1}-h\) throughout this test.
The general conclusion rests on the uniform estimates above.

### Source scope

I found the local source evidence sufficient for the uses checked here.
BBLM05, arXiv v1, Section 3.1, pages 9–11, supplies attribution for the entropy method proved on the sign cube in C960.
Den09 v1, Section 1, pages 1–2, supplies the natural logarithm and Haar probability convention.
The one-variable sum in Den09 U001 follows from Hay59, TIFR electronic edition, Part I, Section 1.2, pages 3–4, (1.2).
Both polynomials are analytic across the closed disk and nonzero at zero.
Adding the interior corrections to the logarithm of the constant coefficient leaves the leading coefficient term and the exterior contribution, with integrable boundary zeros contributing zero.
This use avoids the defective general display identified in Hay59 U001.
I reused the recorded source inspections without reopening the original editions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1020_v2.md#origin) | I checked the connection with the border bound and the Rayleigh test in v1. |
| [Finding](#finding) | [Gap](../../claims/Yin_C_G1020_v2.md#statement) | I checked all dimensions, odd borders, the two ranges of h and the primitive normalization. |
| [Finding](#finding) | [Level estimate](../../claims/Yin_C_G1020_v2.md#levels) | I checked the distance integral, endpoint terms, singleton paths and cycles in (2). |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G1020_v2.md#index) | I checked both minor arguments, selection in (3), the signed pivot and the new index. |
| [Finding](#finding) | [Error vector](../../claims/Yin_C_G1020_v2.md#error) | I checked (4) through (6), the chain count and the two size regimes. |
| [Finding](#finding) | [Border decomposition](../../claims/Yin_C_G1020_v2.md#direction) | I checked every sign in (7), the exceptional restriction, common translate and estimates (8) through (10). |
| [Finding](#finding) | [Path sums](../../claims/Yin_C_G1020_v2.md#path) | I checked (11) and (12), all components, the uniform level count and cancellation of the index factor. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G1020_v2.md#limits) | I checked the tournament conclusion and both necessary growth conditions. |
| [Finding](#finding) | [C1020 v1](../../claims/Yin_C_G1020_v1.md#statement) | I checked the index convention, row bound, pencil hypotheses and border estimate in (1) through (5). |
| [Finding](#finding) | [Row count](../../claims/Yin_C_G1020_v1.md#rows) | I checked the lattice volume, minor completion, matching and compression for both orthogonal matrices. |
| [Finding](#finding) | [Content](../../claims/Yin_C_G1020_v1.md#content) | I checked integrality, evaluation at one and the primitive leading coefficient in every positive case. |
| [Finding](#finding) | [Positive block](../../claims/Yin_C_G1020_v1.md#index) | I checked the Cayley transform, the doubling image and elimination at the leading coefficient. |
| [Finding](#finding) | [Root count](../../claims/Yin_C_G1020_v1.md#roots) | I checked singularities, the simple reciprocal pair and the total logarithmic formula. |
| [Finding](#finding) | [Signed rows](../../claims/Yin_C_G1020_v1.md#chains) | I checked (10) through (12) retaining the actual exceptional count before using the index bound. |
| [Finding](#finding) | [Rayleigh test](../../claims/Yin_C_G1020_v1.md#rayleigh) | I checked the weighted square and the direction of the resulting inequality. |
| [Finding](#finding) | [C960 v1](../../claims/Yin_C_G0960_v1.md#statement) | I checked (1) for the full rational orthogonal matrix with its integral preimage index. |
| [Finding](#finding) | [Concentration](../../claims/Yin_C_G0960_v1.md#entropy) | I checked the two tilt signs, the flip bound and the quadratic estimate. |
| [Finding](#finding) | [Rank transfer](../../claims/Yin_C_G0960_v1.md#transfer) | I checked rounding, absorption and the rank estimate for zero approximation error. |
| [Finding](#finding) | [Cube partition](../../claims/Yin_C_G0960_v1.md#index) | I checked the class count and the specialization with all singular values one. |
| [Finding](#finding) | [BBLM05](../literature/BBLM05/readme.md#edition) | I checked the attribution for ordinary entropy on independent signs in the reprint. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the measure and logarithm conventions of the preprint. |
| [Finding](#finding) | [Root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining the leading coefficient. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula at radius one and the treatment of boundary zeros. |
