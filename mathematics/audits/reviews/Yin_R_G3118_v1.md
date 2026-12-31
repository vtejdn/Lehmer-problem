---
author: Yin
---

# Uniformity in the border of the odd skew pencil

## Finding

At 2026-12-31T12:56 UTC I found no mathematical gap in the full statement and argument of [C1020 v2](../../claims/Yin_C_G1020_v2.md#statement).
For arbitrary odd border entries the estimate \(t\gg H^{-4}\) holds for \(h=1,2\), and \(m(F)\gg H^{-4}\) holds for every \(h>0\).
All implied constants are absolute, with no bound assumed on \(n,q,v\).
The Rayleigh expression is bounded above for sign interiors when \(h=1,2\).
This intermediate finding leaves the case of simultaneous growth of the interior and border open and gives no Task verdict.

I conducted this isolated review as a separate agent for Sheng Yin with no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1020_v2.md` at SHA-256 `75028D7CADCDB194051460BD19E3D8A2D1B8F45283A8D7A0C4835DDCE6495B3E`.
The assignment supplied project context including earlier adoption labels and identified the estimates to test.
I formed my initial findings from the candidate and the relevant mathematical bodies of C1020 v1 and C960 v1 with assessment histories withheld.
I then checked the two selected input decisions, the applicable parts of R3115 v1 and R2467 v1 and the local source evidence.
The pre-assessment texts of the two inputs match the respective SHA-256 digests in those findings.
I used no development dialogue, drafts or author defense.

### The pencil and the parameter

All entries of the unscaled polynomial matrix agree modulo two, so subtracting the first row from the others supplies the factor \(2^n\).
The integral polynomial has \(P(1)=-2\), and transposition gives constant and leading coefficients both equal to \(h\) when \(h>0\).
Thus the positive content \(g\) divides both two and \(h\).
For \(h>2\) the integer \(h/g\) is at least two, which already gives \(m(F)\ge\log 2\).
The estimate for \(h=2\) below covers both possible contents.

Skew symmetry gives \(\det(I+uC)>0\) for real \(u\) by the kernel test and continuity from zero.
The matrices \(I-C\) and \(B=I+C\) have equal Gram matrices, so \(U=(I-C)B^{-1}\) is rational orthogonal.
Its integrality lattice is the kernel of \(y\mapsto 2y+B\mathbb Z^n\) on \(\mathbb Z^n\).
The image has order \(q=\det B/2^{n-1}\) since \(B\) has rank one modulo two, including for \(n=1\).
Eliminating \(B\) leaves \(-1+v^\top B^{-1}v\), giving \(v^\top w=1+2h/q\).

With \(u=(z-1)/(z+1)\), put \(s=u^2\) and let \(c_\alpha\) be the squared projection lengths of \(v\) for eigenvalues \(\alpha\) of \(C^\top C\).
Eliminating the lower block and averaging the inverses of \(I+uC\) and \(I-uC\) gives the equation \(G(s)=\sum_\alpha c_\alpha s/(1+\alpha s)=1\) at nonsingular roots away from \(-1\).
Singularities require negative \(s\) and lie on the circle, even for zero projection weights.
The imaginary part of \(G(s)\) equals \(\operatorname{Im}(s)\sum_\alpha c_\alpha/|1+\alpha s|^2\), with positive multiplier since \(v\ne0\).
On the nonnegative axis \(G'>0\), \(G(0)=0\) and \(G(1)=1+2h/q>1\).
This last strict inequality uses \(h>0\).
Thus the unique positive solution \(s=t^2\in(0,1)\) yields both off-circle roots through \(u=\pm t\).
They are simple since the block determinant and both change-of-variable derivatives are nonzero there.
Negative solutions and the excluded point \(-1\) give no exterior root.

### The index and the reflection

I checked C960 v1 (1) at exactly the integrality index used here.
Uniform signs \(X=\mathbf 1+2z\) give at most \(q\) classes of \(UX\) modulo \(2\mathbb Z^n\).
On a largest class the entropy deficit is at most \(\log q\) and the transfer estimate has \(A=U\) and zero error.
In C960 the convexity of two-point entropy gives tensorization.
For a negative parameter one integrates up to zero and then reverses the inequality on multiplication by that parameter, yielding the same upper bound (6) as for positive parameters.
The periodic potential vanishes on the class.
Its uniform expectation controls the squared distance to a signed permutation \(J\) since assignments above \(1/\sqrt2\) are disjoint and equality satisfies the remaining distance bound.
The squared flip estimate then permits absorption in (7), and (8) bounds the conditional second moment of \((U-J)X\) by \(O(\log q)\).
For \(r\) independent rows the fibers have size at most \(2^{n-r}\) and the image lies in a translate of \(2\mathbb Z^r\).
The entropy upper bound with \(C_*<2\) therefore gives \(r\log(2/C_*)\ll\log q\).

For \(V=I-UJ^\top\) the lattice is \(J\Lambda\) if \(\Lambda\) is the lattice for \(U\).
For either matrix I appended the coordinate rows complementary to the chosen columns to the selected full rows.
Right multiplication by a basis matrix of the corresponding lattice makes this completion integral.
Expansion gives \(q\) times the chosen minor up to sign.
Conversely the image of \(W\mathbb Z^n\) modulo \(\mathbb Z^n\) for a rational matrix \(W\) has order equal to its integrality index \(d\).
Hence \(\mathbb Z^n+W\mathbb Z^n\) has covolume \(1/d\).
Its basis columns are integral combinations of the columns of \((I\ W)\), so multilinearity writes \(\pm1/d\) as an integral combination of minors including the empty minor.
If \(D\) clears them all, \(d\) divides \(D\).

In the row bound of v1 the trace pairing of \(V\) with the signed matching bounds the matching size by \(4\sqrt q\,\operatorname{rank}V\).
Removing both sets of indices leaves a principal compression with entries below \(1/(2\sqrt q)\) in modulus.
Its minors of order two vanish by the denominator bound, so rank at most one and operator norm at most two bound its trace by two.
Each nonintegral row retained contributes at least \(1/q\) on the diagonal, giving \(m\ll q\).
This covers bounded \(q\), and \(q=1\) gives \(m=0\).

Each row of \(V\) has squared norm \(2V_{ii}\).
Since \(\|V\|_F^2\le4\operatorname{rank}V\), only \(O(q^{1/3}\log q)=O(\sqrt q)\) rows have \(V_{ii}>q^{-1/3}\).
Each remaining minor of order seven has modulus at most \(2^{7/2}q^{-7/6}<1/q\) for sufficiently large \(q\).
The remaining rectangular matrix has rank at most six and operator norm at most two, giving squared Frobenius norm at most 24.
For \(m>K_0H\sqrt q\), a sufficiently large absolute \(K_0\) excludes bounded \(q\) and leaves at least \(m/2\) nonintegral rows.
Their diagonal entries are positive because a zero would force the whole row of \(V\) to vanish.
Choosing a smallest such diagonal entry and using the signed position of \(J\) on that row gives \(0<\delta=1-\varepsilon U_{ij}\le24/m\) with \(D=q\delta\) a positive integer.

The reflection has \(a_i=1\), \(\|a\|^2=2/\delta\) and sends the signed pivot column to \(e_i\).
In the normalized block coordinates, orthogonality gives \(s^\top Z=-(1-\delta)r^\top\), so the lower block becomes \(Z+sr^\top/\delta\).
For equally sized lower row and column sets \(I,J_0\), elimination gives
\[
 \det\begin{pmatrix}-\delta&r_{J_0}^\top\\s_I&Z_{I,J_0}\end{pmatrix}
 =-\delta\det\bigl(Z_{I,J_0}+s_I r_{J_0}^\top/\delta\bigr).
\]
The bordered determinant is the corresponding original determinant minus its pivot cofactor.
Both terms lie in \(q^{-1}\mathbb Z\).
Every minor of the reflected matrix is therefore cleared by \(D\), including those using the isolated coordinate.
The converse proves \(q(U')\mid D\), so the v1 row bound gives \(|\mathcal E|\ll D\).

### The support and the congruence

For \(h=1,2\), taking inner products in \(Bw=v\) and \((I+tC)x=tv\) gives \(\|w\|^2=v^\top w\le5\), \(\|x\|^2=tv^\top x=1\) and \((1+t)w^\top x=1+t\|w\|^2\).
Consequently \(\|e\|^2=\rho\,2h/q\le4/q\), and multiplying the equation for \(x\) by \(2B^{-1}\) gives (4).
On signed rows of \(U\), oddness makes \(w_s=(v_s\pm v_j)/2\) integral.
At most five such entries are nonzero.
The union with the nonintegral rows has size at most \(M=m+5\) and contains the support of \(w\).
Outside this set \(e=x\) and \(x_s=-\rho\varepsilon_s x_j\), so cycles vanish and distinct chains reach distinct exceptional vertices by injectivity of the targets.
The squared sum of absolute values on a nonzero chain of length \(L\) divided by its squared norm is \(t^{-1}(1-\rho^L)/(1+\rho^L)\).
Zero chains satisfy the same bound on the sum directly.
Including the exceptional vertices yields \(\|e\|_1\ll\sqrt{M/(qt)}\).
Also \(\|Bw\|_\infty\le H\sqrt{5M}\).
For \(m\le K_0H\sqrt q\) these give \(|v^\top e|\ll HM/\sqrt{qt}\ll H^2/\sqrt t\), since \(H,q\ge1\).

In the other case \(UB=B^\top\) gives \(U'B=B^\top-ak^\top\) for \(k=\delta Ba\).
Since \(k^\top a=\delta\|a\|^2=2\), applying \((I+U')B=2I-ak^\top\) to \(a\) gives \(U'k=-k\) with \(k\ne0\).
Since \(a_i=1\), row \(i\) gives \(k_l=B_{li}-\varepsilon B_{jl}\) for every \(l\), so \(k\) is integral with \(\|k\|_\infty\le2H\).
Fixing \(k_l\ne0\) gives \(n_s=a_sk_l\in[-2H,2H]\cap\mathbb Z\) off \(\mathcal E\).
The exceptional rows use only the \(|\mathcal E|\) unused columns, so restricting column \(l\) of (7) bounds \(|k_l|\|a_{\mathcal E}\|\) by \(2H\sqrt{|\mathcal E|}\).
The product \(\delta H^2|\mathcal E|\ll H^2q/m^2\ll K_0^{-2}\) allows one absolute choice of \(K_0\) leaving squared mass at least \(1/\delta\) outside \(\mathcal E\).

The choice of \(s_0\) minimizing \(|w_s/a_s|\) among signed rows with \(a_s\ne0\) is therefore possible.
It gives \(\theta^2/\delta\le\theta^2\sum_{s\notin\mathcal E}a_s^2\le\|w\|^2\le5\).
Using \(U=J_aU'\) gives the common shift \(\gamma=-\delta a^\top U'v/2\) with \(w_s-\gamma a_s\) integral on each signed row.
Subtracting \(n_s/n_{s_0}\) times the relation at \(s_0\) clears the shift even when \(a_s=0\).
Thus the nonzero entries of \(w_0\) on these rows have modulus at least \(1/(2H)\).
Since \(\|w_0\|\le\sqrt5+\sqrt{10}\), their absolute sum is \(O(H)\) and the exceptional sum is \(O(\sqrt D)\).
Applying \(B\) gives \(v=(\theta/\delta)k+v_0\) with \(\|v_0\|_\infty\ll H(H+\sqrt D)\).
Thus \(|v_0^\top e|\ll H(H+\sqrt D)\sqrt{M/(qt)}\ll H^2/\sqrt t\) by \(M/q\ll1\) and \(DM/q=\delta M\ll1\).

### The potential and the final exponents

In (2) one has \(Y_i=\rho y_{i+1}+\phi_{i+1}\) and \(Y_{i+1}=y_{i+1}+\phi_{i+1}\).
The integral of the distance to the levels over each segment is at most \((1-\rho)y_{i+1}^2\).
Their union covers the interval between the endpoints even when the path reverses direction.
For endpoint separation \(b>0\), at least half the interval has distance at least \(b/(4K)\), giving an integral of at least \(b^2/(8K)\).
Since \(b=(1-\rho)|\sum_{i=2}^L y_i|\), adding \(y_1\) gives (2) also for coincident endpoints and singletons.
On a cycle summation gives zero since \(1-\rho>0\).

Substitution of the reflection gives \(e+\rho U'e=\rho(\nu a-w-U'w)\) with the positive sign on \(\nu=\delta a^\top U'x\).
There are initially \(|\mathcal E|\) vertices of indegree zero.
Deleting \(\mathcal E\cup\{l\}\) creates at most \(|\mathcal E|+1\) more, giving \(O(D)\) paths including isolated vertices even when \(l\in\mathcal E\).
On each retained arrow \(s\to j\) one has \(\varepsilon_s k_s=-k_j\) and \(B_{ls}=-B_{sl}\) since \(s\ne l\).
Thus \(k_l k_s a_s=k_j B_{jl}-k_s B_{sl}\), and multiplication of the error equation by \(k_s\) gives exactly
\[
 y_s-\rho y_j
 =\rho\left[k_j\left(w_j+\nu B_{jl}/k_l\right)-k_s\left(w_s+\nu B_{sl}/k_l\right)\right].
\]
Along a path \(|k_s|\) is fixed, including the possibility zero.
Each of the \(4H+1\) possible \(n_s\) fixes one translate of \(\mathbb Z\) containing at most five admissible \(w_s\) in \([-\sqrt5,\sqrt5]\).
Allowing two signs and \(2H+1\) possibilities for \(B_{sl}\) gives \(O(H^2)\) levels independently of the shifts, spacing and length.

Summing (2) over paths by Cauchy–Schwarz and including the \(O(D)\) deleted entries costs at most \(O(H\sqrt{D/(1-\rho)})\|y\|\).
Here \(\|y\|\le2H\|e\|\le4H/\sqrt q\) and \(1-\rho\ge t\), proving (11).
The factor \(|\theta|/\delta\le\sqrt{5/\delta}\) cancels the scale \(\sqrt{D/q}=\sqrt\delta\).
Both cases therefore give \(1/t=v^\top w+v^\top e\le5+O(H^2/\sqrt t)\).
Multiplying by \(\sqrt t\) gives \(t^{-1/2}\ll H^2\), hence \(t\gg H^{-4}\).

### Source evidence and consequences

I found the local source evidence sufficient at the stated interfaces and did not reinspect the original publications.
BBLM05, arXiv v1, Section 3.1, pages 9–11, supplies attribution for the entropy method proved locally on the sign cube.
Den09, arXiv v1, Section 1, pages 1–2, supplies the natural logarithm and Haar probability normalization.
The root sum is the deduction in Den09 U001 using Hay59, TIFR electronic edition, Part I, Section 1.2, pages 3–4, (1.2) and the boundary argument.
The centered formula avoids the defective general display recorded there.
The polynomial \(F\) is entire with \(F(0)=h/g\ne0\).
At radius one the interior corrections cancel the negative logarithms of root moduli in \(\log|F(0)|\), and boundary zeros have integrable logarithms and zero correction.
Thus \(m(F)=\log(h/g)+\log((1+t)/(1-t))\ge2t\), giving the asserted measure bound together with the case \(h>2\).

Finally \(G(t^2)=1\) gives \(\sum_\alpha c_\alpha/(t^{-2}+\alpha)=1\).
Expanding the weighted square in v1 gives \(0\le t^{-2}\|v\|^2+\|Cv\|^2-\|v\|^4\).
Division by \(\|v\|^2>0\) bounds the Rayleigh expression above by \(t^{-2}\ll H^8\) for \(h=1,2\), an absolute bound at \(H=1\).
Combining (1) with \(m(F)\gg\|v\|_\infty^{-2}\) from v1 forces both \(H\) and \(\|v\|_\infty\) to tend to infinity along any sequence with \(h>0\) and \(m(F)\to0\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1020 v2 context](../../claims/Yin_C_G1020_v2.md#origin) | I checked the scope of the earlier border estimate and the proposed Rayleigh test. |
| [Finding](#finding) | [C1020 v2 statement](../../claims/Yin_C_G1020_v2.md#statement) | I checked the odd entries, positive leading coefficient, primitive normalization, quantifiers and both uniform bounds. |
| [Finding](#finding) | [Finite levels](../../claims/Yin_C_G1020_v2.md#levels) | I checked (2) for arbitrary real levels, path lengths, endpoints and cycles. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G1020_v2.md#index) | I checked both minor divisibilities, the pivot threshold, the signed change of coordinates and the reflected index. |
| [Finding](#finding) | [Error vector](../../claims/Yin_C_G1020_v2.md#error) | I checked (4) through (6), the support count and the split at the stated row threshold. |
| [Finding](#finding) | [Border decomposition](../../claims/Yin_C_G1020_v2.md#direction) | I checked (7) through (10), the mass outside the exceptional rows, the common congruence and the remainder estimate. |
| [Finding](#finding) | [Path sum](../../claims/Yin_C_G1020_v2.md#path) | I checked the signs in (12), component and level counts, (11), the cancellation of the index and the exponent in (1). |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G1020_v2.md#limits) | I checked the upper bound on the Rayleigh expression and both necessary growth conditions. |
| [Finding](#finding) | [C1020 v1 statement](../../claims/Yin_C_G1020_v1.md#statement) | I checked (1) and the precise pencil, content, index, root and border conventions in (2) through (5). |
| [Finding](#finding) | [Lattice and rows](../../claims/Yin_C_G1020_v1.md#rows) | I checked the determinant and index formula, the matching argument and the row bound for both orthogonal matrices. |
| [Finding](#finding) | [Content](../../claims/Yin_C_G1020_v1.md#content) | I checked integrality, reciprocity, evaluation at one and the primitive leading coefficient. |
| [Finding](#finding) | [Positive block](../../claims/Yin_C_G1020_v1.md#index) | I checked orthogonality, doubling modulo the image lattice and the signed Schur complement. |
| [Finding](#finding) | [Root count](../../claims/Yin_C_G1020_v1.md#roots) | I checked the full off-circle count and the contribution of the primitive leading coefficient. |
| [Finding](#finding) | [Chains](../../claims/Yin_C_G1020_v1.md#chains) | I checked (10) through (12) before substituting the row bound and the resulting border estimate. |
| [Finding](#finding) | [Rayleigh estimate](../../claims/Yin_C_G1020_v1.md#rayleigh) | I checked the weighted square, the inequality direction and the hypotheses of the proposed test. |
| [Finding](#finding) | [C960 v1 statement](../../claims/Yin_C_G0960_v1.md#statement) | I checked (1) for the actual integrality index with absolute constants. |
| [Finding](#finding) | [Cube concentration](../../claims/Yin_C_G0960_v1.md#entropy) | I checked tensorization, both parameter signs and the quadratic bound in (4) through (8). |
| [Finding](#finding) | [Transfer to rank](../../claims/Yin_C_G0960_v1.md#transfer) | I checked the periodic potential, rounding, absorption and projected entropy for zero error. |
| [Finding](#finding) | [Orthogonal specialization](../../claims/Yin_C_G0960_v1.md#index) | I checked the coset count and the specialization with all singular values one. |
| [Finding](#finding) | [BBLM05 edition](../literature/BBLM05/readme.md#edition) | I checked the attribution of two-point tensorization to Section 3.1 of the arXiv v1 reprint. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability in the recorded v1 convention. |
| [Finding](#finding) | [One-variable root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient and boundary zeros. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the applicability and signs of (1.2) on the unit disk and the boundary argument. |
| [Finding](#finding) | [C1020 v1 decision](../../claims/Yin_C_G1020_v1.md#decision-rational-row-count) | I checked the selection of the row and pencil results and their evidence after my initial findings. |
| [Finding](#finding) | [R3115 v1](Yin_R_G3115_v1.md#finding) | I checked the prior review scope for the row count, pencil estimates and source uses against the fixed input. |
| [Finding](#finding) | [C960 v1 decision](../../claims/Yin_C_G0960_v1.md#decision-rank-and-index) | I checked the selection of the orthogonal rank bound and its evidence. |
| [Finding](#finding) | [R2467 v1](Yin_R_G2467_v1.md#finding) | I checked the prior review scope for concentration, transfer and the orthogonal index case. |
