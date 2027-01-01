---
author: Yin
---

# Independent review of integer completion from interior roots in C1025 v5

## Finding

I found no mathematical gap in (1)–(5) or the stated consequences under the hypotheses of [C1025 v5](../../claims/Yin_C_G1025_v5.md#statement).
The two projections give the asserted real cost for arbitrary block lengths, and the integer correction uses only the original free interval.
The estimates concern coefficient norms of multiples and give no uniform positive lower bound for total logarithmic Mahler measure.
This is an intermediate proof review with no Task verdict.

I completed this review at 2027-01-01T10:37 UTC as a separate Codex agent for Sheng Yin, the record author.
I worked in an isolated context and took no part in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1025_v5.md` at SHA-256 `3B0986A8F1F3F515BE1BE23F5A669E06875F80267F5C92E60987AF77B1640746`.
This digest covers the candidate bytes alone.
I formed my initial findings from the candidate and the relevant mathematical bodies of its inputs with assessment histories withheld.
I then checked the applicable input decisions, review passages and local source evidence.
I received no proof development discussion or author defense.

### Reflection and the two lower bounds

Let \(R_s H=X^{s-1}H(1/X)\) for a list of length \(s\), allowing padding.
For \(F=PQ\) of length \(N\) we have \(R_N F=P R_{N-d}Q\) since \(P\) is reciprocal.
Monicity and \(\mu>0\) give an exterior root, and inversion carries the exterior roots onto the interior roots with multiplicities.
Thus the numbers \(r=-\log|z|\) for the interior roots are positive, sum to \(\mu\) and have maximum \(\lambda\).
No root is zero since \(P(0)=1\).

Conjugation preserves the interior roots, so the numerator and denominator of \(I\) are real, and \(|I(0)|=e^{-\mu}\).
Each replacement of \(X-z\) by \(1-\bar z X\) preserves the degree and the modulus on the unit circle.
Consequently \(F/I\) is a polynomial of the same coefficient norm, and its initial coefficients are determined by \(A\) since \(I(0)\ne0\).
Applying the same argument to the isometry \(R_N\) gives the second lower bound with \(B\).

For any polynomial \(H\), the Taylor series of \(IH\) converges uniformly on the unit circle since every denominator expands there by a convergent geometric series.
Integrating the squared modulus of the partial sums over the full circle gives the coefficient norm squared in the limit.
Since \(|I|=1\) there, truncation after multiplication by \(I\) is contractive.
Applying this to \(H=[A/I]_{<a}\) recovers \(A\) after truncation, and the same calculation recovers \(B\) from its own list.
In particular \(T_*=\max(T_a,T_b')\ge1\) even if one block vanishes or \(a=b\).

### The projection at the two lengths

In C986 v25 take \(T=d^2>2\sqrt2\,e^2d\) for large \(d\) and the given \(L\ge d^5\).
Its cofactor \(C\) has degree below \(d\), so \(D=PC\) is monic with \(d\le h<2d<L\), \(|D(0)|=1\) and \(m(D)=\mu\).
These facts include \(C=1\) and repeated cyclotomic factors.
The polynomial \(O=D/I\) has degree \(h\) and \(|O(0)|=e^\mu\).
Full-circle integration identifies the Gram matrices of the shifts of \(O\) and \(D\) because \(|O|=|D|\) on the circle.

I checked the increment bound of C1025 v4 on \(D\).
At shift index \(i\) the distance from the preceding span minimizes \(\|DQ\|_2\) over monic \(Q\) of degree \(i\).
The geometric mean gives a lower bound \(e^\mu\), and multiplying a test by \(X\) makes the next distance no larger.
For \(u=L-h\), multiplication by each linear factor has only the two consecutive possible rows per column, so each minor of order \(u\) has at most one nonzero determinant term.
Expanding the product and then its Gram determinant bounds the volume by
\[
 e^{u\mu}\binom{L}{h}^{1/2}\prod_{i=1}^{h-1}\binom{u+i}{i}
 \le e^{u\mu}L^{h^2/2}.
\]
Each of the next \(t\) log distances is at most \(b_L(D)/(L-h)\), proving the required upper increment for every \(t\ge1\) without any root separation.

In length \(L+t\) the shifts have indices \(0,\ldots,L+t-h-1\).
The first \(t\) columns map to a triangular matrix with diagonal \(O(0)\), and a multiple with those coordinates zero has cofactor divisible by \(X^t\).
The remaining \(L-h\) shifts therefore span the kernel and have volume \(e^{b_L(D)}\).
Orthogonal projection off that kernel preserves the first \(t\) coordinates and gives the first \(t\) columns volume \(e^{b_{L+t}(D)-b_L(D)}\).
On the orthogonal complement inside the multiple space the coordinate map has absolute determinant
\[
 \exp\big(t\mu-b_{L+t}(D)+b_L(D)\big)
 \ge \exp\left(-\frac{t h^2\log L}{2(L-h)}\right)
 \ge e^{-E_t}.
\]
All singular values are at most one, so the smallest is at least their product.
This verifies the sign, the cancellation of \(t\mu\) and the inverse bound in (6).

Writing \(G=OQ\) gives \(IG=DQ\) with the same length and norm and restores the prescribed initial block.
For the second solution \(H=DQ_b\) in length \(L+b\) one has \(R_{L+b}H=(R_{h+1}D)R_{L+b-h}Q_b\).
Inversion preserves each primitive root set, so \(R_{h+1}D=\pm D\), including the possible sign at order one.
Shifting this reversal by \(a\) places it in positions \(a,\ldots,N-1\) with the required descending list.
The first solution ends by \(L+a-1=N-b-1\), so the only possible overlap is the free interval.
The triangle inequality gives the sum of the two costs without any restriction on \(a+b\) relative to \(L\).

### The basis at the free length

I checked how C986 v25 supplies the basis for this same \(D\).
For \(P\) alone, irreducibility in characteristic zero gives distinct roots and absolute discriminant at least one.
At length \(n\ge d\), let \(V\) have the coordinate columns of the first \(n\) powers starting with \(1\) modulo \(P\), and let \(E\) evaluate the power basis at the roots.
Then \(\det((EV)(EV)^*)=|\operatorname{disc}P|\det(VV^\top)\) by the Vandermonde determinant.
The product of the squared row norms of \(EV\) bounds this determinant above by \(n^d e^{2(n-1)\mu}\).
The initial \(d\) entries identify the full recurrence lattice, and the shifts of \(P\) have a unit triangular minor.
Completing these shifts by the last \(d\) coordinate vectors and taking the dual basis identifies the recurrence covolume with the shift volume.
At \(n=2d\) its \(d\)-th root is therefore at most \(e^2\sqrt{2d}\).
A translated cube of side \(2e^2\sqrt{2d}\) in the shift span has mean lattice count at least \(2^d\), giving a nonzero difference \(PG_0\) with \(\deg G_0<d\) and norm at most \(H_0=2\sqrt2\,e^2d\).

Remove any initial monomial from \(G_0\).
At each strict test, an integral cofactor avoiding \(\Phi_n\) would have a nonzero integer product of its values over the primitive roots.
The interpolation minima then force the norm of the multiple to exceed \(T\).
Since \(H_0<T\), each selected copy divides the remaining cofactor, so \(C\mid G_0\) and the procedure terminates.

Set \(j=L-h\), \(k=\deg(G_0/C)<d\) and \(r=j-2k\ge L-4d>0\).
For \(D_\zeta=(X-\zeta)D\), the minimum \(p_u^D(\zeta)\) is the ratio of the volumes of \(u\) shifts of \(D\) and \(u-1\) shifts of \(D_\zeta\), by projection along the evaluation kernel.
This works also when \(D(\zeta)=0\).
For \(j-2k\le u\le j-1\), the \(u\) shifts of \(D_\zeta\) fit in length \(u+h+1\le L\).
Start with the preceding Gram bound at \(n=u+d\).
On lists of length \(m\), multiplication by a linear factor \(X-\xi\) with \(|\xi|=1\) expands \(u\)-dimensional volume by at most \(\sqrt{m+1}\,m^{m-u}\).
Indeed the maximal minors have modulus one and the inverse on the image has norm at most \(m\) by partial summation.
Here \(m-u\le h\) and there are at most \(d\) added roots, giving log volume at most \(u\mu+O(d^2\log L)\).
The decreasing log increments for \(D_\zeta\) are thus at most \(\mu+O(d^2\log L/L)\) in this range, while those for \(D\) are at least \(\mu\).
The ratio formula costs at most \(O(d^3\log L/L)=o(1)\) in the logarithm on shortening by \(2k\), uniformly since \(\log L/L\) decreases here.
Thus the remaining cyclotomic tests at \(r\) are at most \(2T\).

For every other irreducible factor \(Q\) of the remaining cofactor, \(X\) is excluded and \(\deg Q\le d\).
In C986 v19 the prime count at modulus one with exponent two supplies \(4d<p<8d\) for large \(d\).
If \(m(Q)<1/(16d^2)\), its positive leading coefficient must be one and the integer power sums satisfy \(s_{p\ell}\equiv s_\ell\bmod p\) by reduction in the algebraic integers.
For \(1\le\ell\le d\) their difference has modulus at most \(2d e^{1/2}<p\).
Equality through degree \(\deg Q\) determines the same root multiset by the logarithmic derivative, so the power map permutes the roots and forces the nonzero ones to be roots of unity.
This proves the required lower bound on \(m(Q)\).
The constant and monomial tests with the leading coefficient included now give
\[
 \log A_r(Q)\le h\log 2+\mu-(r-1)/(16d^3)<0
\]
since \(L\ge d^5\).

C986 v17 applies to \(D,G_0/C\) at equality \(j=r+2k\).
I checked that its quotient estimate counts multiplicities.
For a primitive divisor of degree \(g\) with leading coefficient \(c>0\), the row projection in the tensor product gives the Vandermonde volume times the product of evaluation norms as a lower bound.
This cancels the Vandermonde in the quotient formula, with cost \(g^{g/2}\) from the sum of shifts and leading factor \(c^{-(w-g)}\le c^{1-r}\) at width \(w\ge r+g-1\).
Continuity of the two positive shift volumes and the evaluation norms permits repeated roots.

For \(H=\max(\|PG_0\|_2,\sqrt{k}\max_Q A_r(Q))\), the largest minimizing space in v17 contains all fitting shifts of the remaining cofactor.
Attainment follows from bounded exterior vectors, and the volume inequality from projection and saturation gives inclusion of both the space and its shift at the next width.
Codimension is at most \(k\) and cannot drop strictly at every index from \(r+k\) through \(r+2k\).
At a tie the space gains one dimension upon adjoining its shift, so the subspace of its elements whose shifts remain in it has dimension one less.
Induction gives consecutive multiples of a common divisor, whose degree equals the codimension \(g\) because a shift of the remaining cofactor reaches degree \(w-1\).
For \(g>0\) the quotient estimate gives at most \(g^{g/2}(H/\sqrt k)^g\le H^g\), forcing the whole space to minimize as well.
Hence fullness persists to \(j\), with \(k=0\) immediate from the shifts and the empty test omitted.
In each primitive quotient of rank \(s>0\) the covolume is at most \(H^s\), so cube averaging gives a shortest nonzero vector of norm at most \(2\sqrt s\,H\).
Its primitive lift extends the lattice one rank at a time, and reverse reduction bounds each basis norm by \(2\sqrt{j}\,H\sqrt{1+(j-1)/4}\le 2jH\).
Thus the full integral basis has norm bound \(2j\max(H_0,2\sqrt k\,T)\le4L\sqrt d\,d^2\).

### Integer correction

Use C1025 v3 with divisor \(D\), nominal degree \(W=N-1\) and free length \(L\).
The quotient length is \(N-h=a+b+L-h\), so the forced quotient blocks are disjoint.
The pivots \(D(0)=\pm1\) and \((R_{h+1}D)(0)=1\) give integral entries in both directions, including padded zeros.
Filling the free entries by zeros gives a reference solution \(F_0\) even for nonsquarefree \(D\).

Subtracting \(F_0\) from the real solution gives \(X^aY\) with \(\deg Y<L\) and \(D\mid Y\) because \(D(0)\ne0\).
The integral basis spans this real space of dimension \(L-h\) since all fitting shifts belong to its lattice.
For each coordinate of fractional part \(\theta\), round up with probability \(\theta\) and down otherwise, keeping integers fixed.
The errors have mean zero and variance \(\theta(1-\theta)\le1/4\).
Independence kills cross terms even for a nonorthogonal basis, so the expected squared norm of the change is at most
\[
 \frac{L-h}{4}(4L\sqrt d\,d^2)^2\le4L^3d^5\le4L^4.
\]
Some choice therefore has norm error at most \(2L^2\).
Adding the rounded combination shifted by \(a\) to \(F_0\) preserves the two ends and divisibility by \(D\), regardless of the size of \(F_0\).
Both feasible sets are closed and nonempty with compact bounded sublevel sets, and integer solutions are real solutions.

### Taylor estimates and coefficient cost

On \(t\) coordinates multiplication by \(I\) followed by truncation has determinant of modulus \(e^{-t\mu}\).
The contraction argument bounds the inverse norm by \(e^{t\mu}\), and inversion modulo \(X^t\) gives the stated lists.

For the other estimate choose \(s>\lambda\), so \(e^{-s}<e^{-\lambda}\) and \(1/I\) is analytic on a neighborhood of the closed disk of radius \(e^{-s}\).
For \(|z|=e^{-r}\), the squared numerator minus the squared denominator of the reciprocal factor equals \((1-e^{-2s})(1-e^{-2r})>0\).
Equal phases minimize the denominator and maximize the ratio.
At that phase the logarithm is
\[
 r+\log\left(1+\frac{1-e^{-2r}}{e^{s-r}-1}\right)
 \le r+\frac{2r}{s-\lambda}.
\]
Summing uses \(\sum r=\mu\).
Uniform convergence on this smaller circle permits termwise orthogonality in the mean square.
For \(0\le\ell<t\) the weights \(e^{-2\ell s}\) are at least \(e^{-2ts}\), while the polynomial input has mean square at most its squared coefficient norm.
The resulting exponent \(ts+\mu+2\mu/(s-\lambda)\) at \(s=\lambda+\sqrt{2\mu/t}\) equals \(t\lambda+\mu+2\sqrt{2t\mu}\).
This choice is strict for every \(\mu>0\) and requires no uniform separation of the roots from the unit circle.
Taking the smaller exponent for each input proves (2).

If \(q\le L/d^2\), then \(E_q\le 2L\log L/(L-2d)\le3\log L\) for large \(d\).
Hence \(1\le M_{\mathbb Z}/T_*\le2L^3+2L^2\), proving (3) independently of the input sizes.
Under \(L\le d^K\) and the coefficient bound, each input norm is at most \(\sqrt q\,d^K\) and \(N\le2L\).
Both alternatives in \(U_t\) increase with \(t\), and (4) makes the second \(O(\log d)\) at \(q\).
The inequality \(\|F\|_1\le\sqrt N\|F\|_2\) now gives polynomial cost.

For \(A=B=1\) each input norm is one.
Under the same length restrictions, (2) and (3) give the upper logarithmic cost \(q\lambda+\mu+2\sqrt{2q\mu}+O_K(\log d)\) in the sum norm without (4).
At a root of modulus \(e^{-\lambda}\), the constant term forces \(1\le e^{-a\lambda}\|F\|_1\), and reversal gives the same inequality with \(b\).
Taking the larger exponent proves (5).
When \(\lambda=\mu\), the first alternative \(U_q\le q\mu\) reduces the excess to \(O_K(\log d)\).
For \(a=b\) with \(a\mu\le\log d\) the same alternative gives polynomial cost in the admissible windows.
If the window condition here means only \(d^5\le L\le d^K\), C986 v19 (5) applied to \(P\) gives \(a\le16d^2\log d\le L/d^2\) for large \(d\).
The two endpoint coefficients force constant term one and degree \(N-1\) with leading coefficient one.
A block of length one prescribes just its endpoint.

### Evidence and limits

I matched the pre-assessment bodies of C1025 v3 and v4, C986 v2, v17, v19 and v25, and C933 v172 to the candidate digests in the corresponding reviews below after normalizing the final line break to one LF.
I used C933 v172 only for the finite product convention and C1025 v3 only for integral feasibility.
The qualification about two distinct positions per block in R3269 concerns a separate example.
I checked the cited mathematical interfaces directly and found no unresolved source issue for these uses.

Den09 v1, Section 1, supplies the normalized logarithmic integral.
The local root formula follows from Hay59, Part I, Section 1.2, (1.2), after removing any monomial at zero.
Adding the interior corrections to the log modulus at zero leaves the logarithm of the absolute leading coefficient and every exterior contribution with multiplicity.
Boundary zeros have integrable logarithms and contribute zero to that correction.
For Sha23 I used the full period at the top of page 97, over which the inner product of distinct powers is zero.
The upper limits below (8.1) would already fail for the constant polynomial.
I used the recorded source inspections, including the accepted cyclotomic irreducibility and prime count statements, without a new audit of external proofs.
The review covers the fixed candidate and the indicated input interfaces only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1025 v5 statement](../../claims/Yin_C_G1025_v5.md#statement) | I checked the polynomial class, normalization, window, both orientations, all quantifiers and estimates (1)–(5). |
| [Finding](#finding) | [Interior factors](../../claims/Yin_C_G1025_v5.md#factor) | I checked inversion, multiplicities, real coefficients, norms, reversal and both contractions. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G1025_v5.md#projection) | I checked the shift indices, kernel volume, determinant ratio, inverse estimate and placements at both lengths. |
| [Finding](#finding) | [Integer completion](../../claims/Yin_C_G1025_v5.md#integer) | I checked feasibility, the real span, the variance calculation and attainment. |
| [Finding](#finding) | [Taylor estimates](../../claims/Yin_C_G1025_v5.md#taylor) | I checked both exponents, the choice of radius and the weights for every positive block length. |
| [Finding](#finding) | [Coefficient cost](../../claims/Yin_C_G1025_v5.md#cost) | I checked the length regimes, both gap bounds, the sharper case and the endpoint examples. |
| [Finding](#finding) | [C933 v172 convention](../../claims/Yin_C_G0933_v172.md#statement) | I checked the factors for a conjugation invariant interior list with probability arclength. |
| [Finding](#finding) | [C1025 v4 growth](../../claims/Yin_C_G1025_v4.md#growth) | I checked (3) and (4) for the monic divisor of degree \(h\) with possible repetitions and arbitrary increments. |
| [Finding](#finding) | [C1025 v4 rounding](../../claims/Yin_C_G1025_v4.md#basis) | I checked the rounding calculation for a real multiple of the larger divisor in the prescribed window. |
| [Finding](#finding) | [C1025 v3 statement](../../claims/Yin_C_G1025_v3.md#statement) | I checked the unit pivots and the range of the feasibility assertion. |
| [Finding](#finding) | [C1025 v3 division](../../claims/Yin_C_G1025_v3.md#division) | I checked both quotient recursions at nominal degree \(N-1\) and the free quotient length \(L-h\). |
| [Finding](#finding) | [C986 v25 statement](../../claims/Yin_C_G0986_v25.md#statement) | I checked the input class, the strict threshold \(d^2\), the degree bound and the lattice at length \(L\). |
| [Finding](#finding) | [C986 v25 selection](../../claims/Yin_C_G0986_v25.md#selection) | I checked the divisibility test for each copy and termination using the initial short multiple. |
| [Finding](#finding) | [C986 v25 width](../../claims/Yin_C_G0986_v25.md#length) | I checked the volume ratio and the uniform cost of shortening by twice the residual degree. |
| [Finding](#finding) | [C986 v25 basis](../../claims/Yin_C_G0986_v25.md#basis) | I checked the two kinds of tests, the constant cofactor and the terminal rank and norm bound. |
| [Finding](#finding) | [C986 v1 coordinates](../../claims/Yin_C_G0986_v1.md#count) | I checked the recurrence matrix and the full lattice in the initial coordinates. |
| [Finding](#finding) | [C986 v2 growth](../../claims/Yin_C_G0986_v2.md#growth) | I checked the upper covolume estimate at twice the degree and at the widths used in shortening. |
| [Finding](#finding) | [C209 v1 evaluation](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | I checked (2) for the distinct roots of the original polynomial and the absolute discriminant. |
| [Finding](#finding) | [C986 v17 test](../../claims/Yin_C_G0986_v17.md#statement) | I checked the complex minimum, leading coefficient and basis theorem at equality in the width condition. |
| [Finding](#finding) | [C986 v17 volume](../../claims/Yin_C_G0986_v17.md#volume) | I checked the evaluation determinants, tensor row bounds and the limit at repeated roots. |
| [Finding](#finding) | [C986 v17 subspaces](../../claims/Yin_C_G0986_v17.md#cut) | I checked the codimension argument, the degree of the divisor and fullness at the terminal width. |
| [Finding](#finding) | [C986 v17 basis](../../claims/Yin_C_G0986_v17.md#basis) | I checked primitive quotient lifts, cube averaging and reverse reduction. |
| [Finding](#finding) | [C986 v17 initial cofactor](../../claims/Yin_C_G0986_v17.md#finite) | I checked (5) with the two covolumes and the explicit short vector bound. |
| [Finding](#finding) | [C986 v19 other factors](../../claims/Yin_C_G0986_v19.md#other) | I checked (4) for the larger divisor and (5) for irreducibles of degree at most \(d\). |
| [Finding](#finding) | [C147 v245 divisibility](../../claims/Yin_C_G0147_v245.md#proof) | I checked primitive division and the integer resultant including a constant second polynomial. |
| [Finding](#finding) | [C926 v1 minima](../../claims/Yin_C_G0926_v1.md#filtration) | I checked attainment by exterior vectors and the projection and saturation inequality (3). |
| [Finding](#finding) | [C917 v156 averaging](../../claims/Yin_C_G0917_v156.md#fiber) | I checked the fundamental cell mean and the difference argument in the lattice span. |
| [Finding](#finding) | [Den09 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability mean and natural logarithms in the record of Section 1 of v1. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local Jensen deduction with all multiplicities and the absolute leading coefficient. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the center hypothesis, signs and integrable boundary zeros in Part I, Section 1.2, (1.2). |
| [Finding](#finding) | [Sha23 circle convention](../literature/Sha23/readme.md#fourier-scope) | I checked the May 2023 full period at the top of page 97 for coefficient inner products. |
| [Finding](#finding) | [R1835 source check](Yin_R_G1835_v1.md#source-completeness-and-prior-evidence) | I checked the page 97 normalization and the identified error in the limits below (8.1). |
| [Finding](#finding) | [Bel17 cyclotomic polynomials](../literature/Bel17/Yin_U001.md#bel17-u001) | I used the April 2017 statements on pages 3 and 6–7 for every positive order, including irreducibility. |
| [Finding](#finding) | [JT26 resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the Section 2 convention of v1 for a monic first polynomial. |
| [Finding](#finding) | [Ked07 prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked the use of Theorem 4 at modulus one at both endpoints for sufficiently large degree. |
| [Finding](#finding) | [Fuk19 attribution](../literature/Fuk19/readme.md#edition) | I checked the recorded attribution of translation and subtraction to Section 1.3, Theorems 1.3.1–1.3.2. |
| [Finding](#finding) | [Yam24 attribution](../literature/Yam24/readme.md#oppenheim) | I checked the identification of the local tensor row estimate with Theorem 1.1(ii) on page 711. |
| [Finding](#finding) | [R3274](Yin_R_G3274_v1.md#finding) | I compared the C1025 v4 shift bounds and fixed length basis calculation with their reviewed scopes. |
| [Finding](#finding) | [R3275](Yin_R_G3275_v1.md#finding) | I checked coverage of the v4 volume increments and mean square rounding at the same width. |
| [Finding](#finding) | [R3268](Yin_R_G3268_v1.md#finding) | I checked the v3 feasibility coverage for nominal degrees and unit pivots. |
| [Finding](#finding) | [R3269](Yin_R_G3269_v1.md#finding) | I checked the v3 division coverage and the scope of the qualification about distinct positions. |
| [Finding](#finding) | [R2743](Yin_R_G2743_v1.md#finding) | I checked the C986 v25 selection, shortening and terminal basis evidence. |
| [Finding](#finding) | [R2735](Yin_R_G2735_v1.md#finding) | I compared the v17 quotient, minimizing space, basis and initial cofactor arguments with the reviewed inputs. |
| [Finding](#finding) | [R2737](Yin_R_G2737_v1.md#finding) | I checked the v19 power sum argument and the two exceptions to (5). |
| [Finding](#finding) | [R2720](Yin_R_G2720_v1.md#finding) | I checked coverage of the v2 upper bound in the recurrence coordinates. |
| [Finding](#finding) | [R2297](Yin_R_G2297_v1.md#finding) | I matched the reviewed C933 v172 statement to the product convention used here. |
