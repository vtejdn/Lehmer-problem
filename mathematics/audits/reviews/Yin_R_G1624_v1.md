---
author: Yin
---

# Independent review of the spectral projection and integer minors in C917 v85

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of (13)–(17), the rational case, the stated limiting consequences and the one-denominator control.**
I found no mathematical gap or unresolved necessary premise in [C917 v85](../../claims/Yin_C_G0917_v85.md#statement), lines 1–314, SHA-256 `01043F14CCF7EBC367B71460AF05E8BAB96261E7163241237580D28339206BE3`.
The rational rank assertion has an exact earlier source, and the classical matrix steps have the attributions identified below.
I recommend adding those references when maintaining the claim.
These are citation matters only.
This finding makes no adoption decision.

At 2026-12-13T03:09 UTC I completed the review as a separate Codex agent for Yin, the human record author.
I took no part in development or repair and received the fixed candidate and review scope without proposer discussion or defense.
I worked through the proof and the required earlier arguments before consulting their project review findings.
I checked the cited sources at the uses specified below.
This is a mathematical review without proof-assistant verification.

### Logarithmic derivative and all lengths in (13)

I use [Den09, §1, p. 1](../../literature/pdf/Den09.pdf#page=1) for the integral against Haar probability and accept [Hay59, Part I, §1.2, (1.2), p. 4](../../literature/pdf/Hay59--tifr17.pdf#page=8) for centered Jensen.
I checked the centered signs and the treatment of boundary points on pp. 1–4 of the electronic edition.
A constant-one polynomial contributes \(\log(1/|\rho|)\) per interior root with multiplicity, zero per boundary root, and has integrable log modulus.
In particular \(M\ge0\), without degree normalization.

For \(t>0\) write \(L/t=C_t/D_t\) in lowest terms with \(D_t(0)=1\).
An order \(a_\rho\ne0\) of the quotient at a finite point contributes \(a_\rho z/(bt(z-\rho))\).
All such points are nonzero and the residues are nonzero.
Thus \(D_t\) uses one normalized factor per surviving point, \(m(D_t)\le M\), and boundedness at infinity gives numerator degree at most \(d_*\).
Cancellation in the quotient can only reduce the required pole cost.
The zero derivative uses \((0,1)\).

In [v79, proof of (4)](../../claims/Yin_C_G0917_v79.md#actual) the two formulas for \(z/(z-\rho)\) follow by expanding \(J(w)=(1+w)/(1-w)\).
The interior-root term uses \(J(\rho/z)=\overline{J(\bar\rho z)}\) on the circle.
The disk arguments \(z/\rho\) for \(|\rho|\ge1\) and \(\bar\rho z\) for \(|\rho|<1\) have modulus below one in the open disk and \(\Re J(w)=(1-|w|^2)/|1-w|^2\).
The four unsigned sums at zero total \(d/(2bt)\), and the absolute constant adds \(|\deg X-\deg Y|/(2bt)\).
This counts even the common factors allowed in \(M,d\).
With these five groups, almost everywhere
\[
 1+|L/t|^2\le 1+5\sum_i |Z_i|^2
 \le\prod_i(1+5|Z_i|^2)\le\prod_i|1+\sqrt5 Z_i|^2 .
\]
Each \(1+\sqrt5 Z_i\) has no open-disk zero or pole.
Subtracting the polynomial Jensen identities deals also with circle poles, whose logarithmic singularities are integrable.
Keeping the logarithms before the linear estimate in v79 gives
\[
 h_2(C_t,D_t)\le M+\sum_i\log(1+\sqrt5 Z_i(0))
 \le M+5\log(1+V/(\sqrt5 t))
\]
by concavity and \(\sum_i Z_i(0)\le V/t\).

In [v77 after (8)](../../claims/Yin_C_G0917_v77.md#corner) the upper estimate holds for every \(N\ge1\).
The degree restriction on its Sylvester lower estimate plays no role.
Indeed the coprime pair gives the strictly positive boundary polynomial \(|C_t|^2+|D_t|^2\).
At power one in [C345 v366](../../claims/Yin_C_G0345_v366.md#factor), clearing extreme Laurent orders \(\pm r\) gives \(2r\) nonzero roots in reciprocal conjugate pairs with multiplicities.
Taking the exterior half and adjusting the positive constant gives a factor \(W\) zero-free on the closed disk, with the positive square root in the constant case.
This agrees with [DR10, §1, p. 2](../../literature/pdf/DR10--author-survey.pdf#page=2) and gives \(\log|W(0)|=h_2(C_t,D_t)\).
The two multipliers divided by \(W\) have squared boundary moduli summing to one, so orthogonality and truncation give a contraction.
Restoring \(T_N(W)\) costs \(|W(0)|^N\) in volume.
Also \(C_N(C_t,D_t)=C_N(L/t,1)T_N(D_t)\) with \(\det T_N(D_t)=1\).
The normalized graph logarithm in v85 is therefore bounded by this height even for \(N<2d_*\).
No integrality enters this estimate.

For \(s=s_j(L_N/N)\le1\), \(\log(1+s^2)\ge s^2/2\), so Cauchy–Schwarz bounds the contribution to the average by \(2\sqrt{h_N}\).
For \(s>1\), \(\log(1+s)\le\log(1+s^2)\) gives \(2h_N\).
Conversely \(h_N\le\delta_N\) since \(1+s^2\le(1+s)^2\).
At \(t=Nx\) each summand of the graph logarithm before averaging is \(\tfrac12\log(1+s^2/x^2)\).
Integration by parts gives \(\tfrac12\log(1+s^2)+s\arctan(1/s)\) for \(s>0\).
Its derivative is \(\arctan(1/s)\ge1/(1+s)\) by the displayed integrand comparison in v85, and the integral is zero at \(s=0\) by continuity.
This dominates \(\log(1+s)\).
Only a finite sum is integrated, with at most logarithmic growth at \(x=0\).
Integrating \(\log(x+a)-\log x\) gives \(\Phi(a)\), including \(a=0\), proving the second bound with \(a=V/(\sqrt5 N)\).

### The spectral and orthogonal projections

The Euler derivation preserves \((z^N)\), so \([D,G_N]=L_NG_N\) gives \(D-L_N=G_NDG_N^{-1}\) with the indicated sign.
Both triangular factors are real and integral by constant-one inversion.
The block product gives \(A=FC^{-1}\) and range \(G_NE=\{(x,Ax)\}\).
The conjugate kills the second coordinate block, hence differs from the orthogonal projection whenever \(A\ne0\), for instance at \(k=1,\ G=1+z,\ b=1\).
The two binomial factors of \(p_k(i)\) require \(j\le i\) and \(j\ge i\) on the spectrum, giving the desired indicator.
The negative-integer binomial identity gives integer values off the spectrum as well.
Integrality of the matrix follows from conjugation and does not require the polynomial to have integral coefficients.

In the basis \(G_N e_i\), \(i<k\), the restriction of \(T+L_N/N\) is diagonal with entries \(t_i\).
In the orthonormal basis \(U_1\) its determinant is unchanged, so right multiplication by \(R_1^{-1}\) gives exactly the volume ratio in v85.
Since \(I\le R_1^2\le4I\), \(U_1R_1^{-1}\) is contractive and \(TU_1R_1^{-1}\) is isometric.
After retaining \(j-1\) singular directions of \(L_N/N\) and composing on the right, the approximation has rank below \(j\) and the residual norm is at most \(s_j(L_N/N)\).
The kernel of the approximation meets the span of the first \(j\) right singular directions of the entire sum.
Testing a unit vector there gives the bound \(1+s_j(L_N/N)\), so the log ratio is at most \(N\delta_N\).

The image under \(U_1\) of the first \(j\) eigendirections of \(R_1^2\) meets the span of the last \(N-j+1\) coordinate vectors nontrivially.
The Rayleigh quotient there gives \(\lambda_j(R_1^2)\le t_{j-1}^2\) in decreasing order.
Pairing the eigenvalues and using \((\tfrac12\log x)'\ge1/8\) on \([1,4]\) bounds the log ratio below by \(\operatorname{tr}(T^2(P_0-P))/8\).
With \(c=k-1/2\) and \(w_i=(P_0-P)_{ii}\) we have \(\sum_iw_i=0\) and \((c-i)w_i\ge0\).
Thus \(\Delta=\sum_i(c-i)w_i\ge0\).
Subtracting \((2-c/N)^2\) from the weights and using slope at most \(-2/N\) gives trace at least \(2\Delta/N\), hence \(\Delta\le4N^2\delta_N\).

The graph isometry gives two positive semidefinite diagonal blocks, one from \(I-P\) above the cut and one from \(P\) below it.
Singular bases for \(A\) give the same eigenvalue list \(\lambda_j=s_j(A)^2/(1+s_j(A)^2)\) in both, zeros included.
For diagonals \(b_j\) ordered outwards from the cut, the first \(h\) entries sum to at most the first \(h\) eigenvalues, by weights in \([0,1]\) of sum \(h\).
Equality of totals gives
\[
 \sum_j(j-\tfrac12)b_j
 =\tfrac12\sum_j b_j+\sum_{h=1}^{k-1}\sum_{j>h}b_j
 \ge\sum_j(j-\tfrac12)\lambda_j .
\]
Adding both blocks proves (14), including \(k=1\).

### Finite rank and rational approximation

Reversal takes \(F_{ij}=g_{k+i-j}\) to \(g_{i+j+1}\) in zero-based coordinates and preserves the rank of \(A\) since \(C\) is invertible.
If \(s=\operatorname{rank}A<k\), the first \(s+1\) columns are dependent.
Taking the last nonzero coefficient at \(h\le s\) makes \(Q(0)=a_h\ne0\).
The row with index \(i\) gives exactly \([z^{h+1+i}]QG=0\), up to \(h+k\le2k-1\).
Consequently \(P_1(0)=Q(0)\) and \(GQ/P_1=1+O(z^{k+h+1})\), also for \(h=0\).
Only a complex rational approximant is required.
No coprimality, integral coefficients or continuation of a finite recurrence is assumed.

The Euler derivative preserves this order of agreement.
The polynomial on line 216 equals \(R_2P_1Q\,\partial\log(GQ/P_1)\), with a unit multiplier at zero.
It can vanish identically only when the formal unit is constant in characteristic zero, forcing \(G=P_1/Q\).
Otherwise its degree is at most \(d_*+2h\) by the pole calculation, hence \(k+h+1\le d_*+2h\).
This gives (15).
For full rank the bound follows from \(d_*\ge1\), since empty finite support forces the quotient and its normalized root to be one.

Taking orders and conversely dividing all signed orders by \(b\) gives exactly the rationality test.
The order at infinity is determined by the finite ones.
The reconstructed root agrees formally by uniqueness at constant one.
For reduced \(G=S/T_0\) of degree \(p\), the reduced powered degrees are \(b\deg S,b\deg T_0\), so \(p\le V\) even with unreduced input.
For every column \(j\ge p\), each coefficient of \(T_0G\) at \(i+j+1>p\) vanishes, expressing that column via earlier columns since \(T_0(0)\ne0\).
The bound is automatic when \(k<p\).
For \(s<p\le k\), \(SQ-T_0P_1\) has degree at most \(p+h\) and order at least \(k+h+1\), hence vanishes identically.
This would give \(G=P_1/Q\) of degree at most \(h<p\), a contradiction.
This proves equality also at \(k=p>0\).
A constant root gives zero rank.
For example \(X=(1-z^p)^b,\ Y=1\) gives the rational root \(1-z^p\) of degree \(p>0\) with zero block when \(2k\le p\).
Thus the threshold matters even for purely torsion support.

### Lattice projection and both minor counts

Clearing denominators gives \(u\) independent integer vectors in \(U\).
A subgroup of \(\mathbb Z^k\) is free by induction on coordinates, splitting off a lift of a generator of a nonzero coordinate image.
The lattice rank cannot exceed \(u\) by the minor criterion.
A basis change is unimodular, and the sum of squared integral maximal minors gives \(H(U)^2\ge1\), with the empty convention.
Rank-nullity on \(\operatorname{im}A\) gives the claimed intersection formula and \(\operatorname{rank}A-u\le R\le k-u\).

Left orthogonal projection of a rank approximation gives \(s_j(B)\le s_j(A)\).
For \(j\le m\) the fraction in (14) for \(B\) exceeds \(1/2\), giving \(m^2=\sum_{j=1}^m(2j-1)\le2\Delta\).
For \(m<j\le R\) it is at least \(s_j(B)^2/2\), including equality at one, and \(2j-1\ge j\).
Thus \(\sum_{j=m+1}^R j s_j(B)^2\le2\Delta\).
For \(q>0\) arithmetic-geometric mean gives the product bound with divisor \(R!/m!\ge q!\ge(q/e)^q\), the last inequality following from \(\int_1^q\log x\,dx\le\log(q!)\).
In particular both denominators in (16) are positive in this case.

For any column set \(J\) of size at most \(R\), projecting off \(Z\) by column subtraction gives
\[
 \operatorname{vol}[Z,A_{:,J}]=H(U)\operatorname{vol}(B_{:,J}).
\]
Choose \(R\) columns independent after projection.
The augmented columns are independent and integral before subtraction, so some full column minor is a nonzero integer.
This gives a volume of at least one even though \(B\) may have denominators.
The exterior norm in degree \(R\) now gives
\[
 1\le H(U)\prod_{j\le R}s_j(B)
 \le H(U)e^{\Lambda(B)}(2e\Delta/q^2)^{q/2}
 \qquad(q>0).
\]
Taking logs and using (13) gives exactly (16), with the covolume counted once.

In degree \(m\), the coordinate wedges give \(\binom{k}{m}\) squared image norms summing to the squared Hilbert–Schmidt norm.
In singular bases that sum includes \(e^{2\Lambda(B)}\).
Selecting one column set, restoring \(Z\) and expanding its squared volume over \(\binom{k}{u+m}\) row sets gives (17) after square roots.
These sets exist because \(u+m\le k\).
For \(U=0\) the denominator reduces to \(\binom{k}{m}\).
For \(q=0\), \(H(U)e^{\Lambda(B)}\ge1=e^K\) suffices.
Degree zero gives the scalar identity for \(m=0\), including \(R=0\) and \(u=k\).
If \(\Delta=0\), (14) forces \(A=0\), and \(\delta_N=0\) implies this same case by (13).

### Limits, powers and torsion

In the nonrational regime \(k\ge4d_*\), (15) gives rank at least \(3k/4+1\), so (14) and then (13) give \(\Delta>0\) and \(\delta_N>0\).
For every projection \(m\le\sqrt8 N\sqrt{\delta_N}=4\sqrt2\,k\sqrt{\delta_N}\).
If \(k\) stayed bounded on a subsequence with \(\delta_N\to0\), taking \(U=0\) would give \(m=0,\ q\ge1\) eventually there, with zero left side and diverging positive lower bound in (16).
Thus \(k\to\infty\).

Uniformly for \(u\le k/4\) we have \(q\ge3k/4+1-u-m\).
Eventually \(q/k\) is bounded away from zero, and
\[
 K=\tfrac q2\big(\log(1/\delta_N)+2\log(q/k)-\log(32e)\big).
\]
The two binomial factors together cost at most \(k\log2\) after taking the square root and logarithm.
The resulting errors divided by \(k\log(1/\delta_N)\) tend to zero independently of \(U\).
This gives \(1/4-o(1)\) with the covolume and for the augmented minor, and \(3/8-o(1)\) for \(U=0\).
In the latter case \(H(U)=1\) forces \(m>0\) eventually, while the bound on \(m\) above gives \(m=o(k)\).
For general \(U\) the size can come from \(H(U)\), and \(u+m\) need not be sublinear.

Continuity of \(\Phi\) at zero gives the stated sufficient conditions for small \(\delta_N\).
At \(k=4d,\ d>0\), \(d_*\le d\), \(N=8d\) and \(V/N=1/(8b)\).
Using \(\Phi(x)=O(x\log(1/x))\) as \(x\downarrow0\) gives the claimed rate for \(\eta\).
When \(M\to0,\ b\to\infty\), \(0<\delta_N\le\eta\to0\) in the nonrational case, so one may use the smaller logarithm \(\log(1/\eta)\) in the lower bounds.

For [v79's unrotated lists](../../claims/Yin_C_G0917_v79.md#powers) write \(\ell\) for the prime and \(b=\ell^j>1\).
If the unit minimum has degree \(D_0\) and measure \(\mu>0\), the reversed characteristic polynomial \(F_i\) of the \(i\)-th companion-matrix power has constant one, integer coefficients, degree \(D_0\) and measure \(i\mu\) with all repetitions.
Thus \(X=F_{\ell b},\ Y=F_b\) have \(M=(\ell+1)b\mu,\ d=2D_0\) before padding.
The application uses only the arithmetic in [v41](../../claims/Yin_C_G0917_v41.md#applications), without its positive-window hypothesis or difference estimate.

I checked [v25 (16)](../../claims/Yin_C_G0917_v25.md#mixed) in both orientations.
In [MP10, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2) the integral companion matrix and exponent parameter \(j+1\) give \(F_{\ell b}\equiv F_b\bmod\ell^{j+1}\) after reversal.
The [closed-walk proof](../../claims/Yin_C_G0345_v206.md#congruence) also works.
After reduction to nonnegative entries, based closed walks of length \(\ell^{j+1}\) with proper period repeat walks of length \(\ell^j\), and every other orbit has size \(\ell^{j+1}\).
Applying this to each integral exterior power yields the signed characteristic coefficients.
Equivalently, in [C911 (3)](../../claims/Yin_C_G0911_v1.md#digits) the universal coefficient map has entries \(c_i^\ell+\ell H_i(c)\) with integral \(H_i\) by elementary symmetry and reduction in the formal roots.
It fixes integral inputs modulo \(\ell\), and the binomial expansion gains one digit on differences already divisible by \(\ell\), also at two.
Iterating \(j\) times proves the required modulus without separability.

Since \(F_b(0)=1\), division yields \(F_{\ell b}/F_b=1+\ell^{j+1}Z_0\) with \(Z_0\in z\mathbb Z[[z]]\).
The [witness-one calculation](../../claims/Yin_C_G0858_v4.md#root-test) gives
\[
 v_\ell\left(\ell^{(j+1)n}\binom{1/b}{n}\right)
 =n-v_\ell(n!)\ge1\qquad(n\ge1)
\]
because the factors \(1-ib\) are units and the sum of the floors \(\lfloor n/\ell^r\rfloor\) over \(r\ge1\) is strictly below \(n\).
Each coefficient involves finitely many terms and at other primes the recursion divides by a unit.
The unique rational-coefficient root is consequently integral.
I checked [Pomerat and Straub, PS24 v1, Theorem 1.1 and Proposition 1.2, pp. 1–2](https://arxiv.org/pdf/2406.12010v1#page=1) for this attribution.
The series extracted at indices divisible by \(b\) is itself one modulo \(\ell^{j+1}\), so the stated extraction criterion applies.

Under preservation of the algebraic degree, each powered list consists of distinct conjugates of one minimum.
Their measures differ, so the two irreducibles over \(\mathbb Q\) cannot share a root.
The surviving orders are \(1\) and \(-1\), indivisible by \(b\).
For constant-one integral cyclotomic products \(A_0,B_0\), padding by \(A_0^b,B_0^b\) multiplies the root by the integral unit series \(A_0/B_0\).
Every order changes by a multiple of \(b\), including at shared factors.
The measure stays fixed, while the unreduced degree sum increases by \(b(\deg A_0+\deg B_0)\).
The test always uses the actual reduced orders, with no inference of simplicity from the length of a list with collisions.
Degree preservation alone gives no smallness of \(M\).

### The one-denominator example

For \(b=2^j\to\infty,\ K_0=b^2\), the two values of \(z^{K_0}\) are distinct positive reciprocals \(e^{\pm u_0}\) with \(2\cosh u_0=2+1/b\).
Each has \(K_0\) simple preimages, so the exterior contribution is \(K_0(u_0/K_0)=u_0\to0\), \(d_*=2K_0\) and \(V=2K_0/b\).
The signed order one excludes rationality.
Recursion stays in \(\mathbb Z[1/2]\), but the first nonconstant coefficient is \(-(2b+1)/b^2\).
The primitive integer multiple \(bX\) costs an additional \(\log b\).

Along every \(V/N\to0\) the analytic bounds give \(h_N\le\delta_N\to0\).
Specifically at \(N=16K_0\) one has \(k=8K_0=4d_*\) and rank at least \(6K_0+1\).
For each exponent \(\pm1/b\), only binomial orders 1 through 15 enter the nonconstant terms below \(N\).
Their coefficients are uniformly \(O(1/b)\) by the first falling-factorial factor and the bounded remaining factors.
The sum of absolute coefficients of each polynomial power is bounded by \((3+1/b)^{15}\).
The shift norm bound gives \(\|F\|=O(1/b)\) and \(\|C^{-1}\|\le1+O(1/b)\), hence \(\|A\|=O(1/b)\).
For \(U=0\) eventually \(m=0,\ q=R\ge6K_0+1\), and even an independent set of \(R\) columns has volume at most \(\|A\|^R<1\).
Thus the integer-column bound fails to extend to these rational columns.
Indeed \(K\to\infty\) whereas the left side of (16) is zero and the only order-zero minor in (17) is one.
This distinguishes the analytic and arithmetic hypotheses without supplying a small positive integer-polynomial measure.

### Attribution, comparison and limits

**Citation follow-up for lines 74 and 225–229.**
I checked Heinig and Rost, *Bezoutians*, Chemnitz preprint [HR08, §7.1, p. 39](../../literature/pdf/HR08.pdf#page=39) and [§7.5, Proposition 7.17, p. 45](../../literature/pdf/HR08.pdf#page=45).
For \(p>0\), \(f(t)=G(1/t)\) is proper with reduced denominator of degree \(p\).
Indeed reversing both entries to degree \(p\) introduces no common zero at zero, and \(T_0(0)\ne0\) gives the denominator its full degree.
Their \(h_{i+j-1}\) with indices starting at one is exactly \(g_{i+j+1}\) with indices starting at zero.
Their proposition states the rank equality for every \(k\ge p\), including repeated poles.
The printed proof uses \(t^k u,t^k v\) for degree \(n\) and a size-\(k\) matrix in (7.12).
For \(n>0\) this gives degree \(n+k\), incompatible with that size.
The common shift for degree \(k\) would be \(k-n\), with nullity \(k-n\).
I use the statement for attribution only.
The direct recurrence and cross determinant in v85 establish the equality independently.

For comparison I checked Bell, Nguyen and Zannier, BNZ22 v3, [Lemma 2.1, p. 5](../../literature/pdf/BNZ22.pdf#page=5) and [Lemma 2.5, pp. 7–8](../../literature/pdf/BNZ22.pdf#page=7).
The first with \(\ell=1,\ m=h\) gives the square dependence mechanism on the first \(h+1\) rows.
Here the dependence uses all \(k\) rows and the last active column \(h\) to retain both the nonzero constant and order \(k+h+1\) instead of just \(2h+2\).
The second compares a differential equation with a rational approximant.
For \(R_2G'-(C_1/z)G=0\) the coefficient degree bound is \(d_*\), since \(C_1(0)=0\).
Its general first-order threshold \(3h+d_*+1\) does not give the degree count \(2h+d_*\) in (15).
Neither lemma is needed as a premise.

The standard matrix arguments on lines 178, 195 and 257–263 match the results in Tropp, Tro22, Winter 2022, [Project 2, Theorem 2.2, p. 218](https://www.tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=231), [Theorem 3.20(1), p. 29](https://www.tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=42) and [Proposition 2.36, p. 18](https://www.tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=31), respectively.
I checked the principal compression after extending \(U_1\) to a unitary, Schur's diagonal inequality for the two Hermitian blocks, and the singular products for the square matrix \(B\).
All three are justified directly in v85.
My external checks cover the identified statements, conventions and applications, without a full audit of the source proofs.

After forming my findings I compared [R1609](Yin_R_G1609_v1.md#finding), [R1607](Yin_R_G1607_v1.md#finding) and the [boundary factor review](Yin_R_G0562_v371.md#sylvester-row-integral-review) on the height and finite volume interfaces.
I checked the actual v79 and v77 passages, including the length and minor conventions, independently of the earlier candidate hashes.
The inspected files have SHA-256 `255ECD4D63A055653F61905E585823757275D12E6742C1FDC48B5D08461A6908` for v79 and `A03EBC05B0CAE63DB2E6B419E3FE6F7756AED7BFF254C1865CF555E2B195FE4D` for v77.
The rational normalization discussed in R1609 is unused here.
For the powers I compared [R1563](Yin_R_G1563_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding), [R1126](Yin_R_G1126_v1.md#finding), the [first digit](Yin_R_G0562_v1960.md#finding), [contraction](Yin_R_G0562_v1967.md#finding) and [matrix congruence](Yin_R_G0562_v206.md#uniform-radical-bound) checks, and [R1497](Yin_R_G1497_v1.md#finding) for extraction.
The bindings restrict these comparisons to the actual mathematical uses.
No result on rational discrepancy, growth of differences or simultaneous approximation is required.

The lower bounds do not supply a competing upper bound on the same minors for shrinking families.
Both alternatives of the [G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract) remain open here, as do the equivalent alternatives of the [full integer question](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v85 statement](../../claims/Yin_C_G0917_v85.md#statement) | All hypotheses, normalizations, unreduced degrees, finite conclusions (13)–(17), rational and limiting assertions. |
| [Finding](#finding) | [v85 projections](../../claims/Yin_C_G0917_v85.md#projections) | Formal quotient, invariant range, real matrices, spectral and orthogonal projections, trace. |
| [Finding](#finding) | [v85 singular sums](../../claims/Yin_C_G0917_v85.md#singular-sums) | Both graph bounds, spectral weights and rank statements at every even length. |
| [Finding](#finding) | [v85 rational projection](../../claims/Yin_C_G0917_v85.md#rational-projection) | All rational subspaces, lattice normalization, ranks, strict cutoff, (16) and zero cases. |
| [Finding](#finding) | [v85 large minors](../../claims/Yin_C_G0917_v85.md#large-minors) | Existence, sizes, both binomial factors and the unaugmented limit in (17). |
| [Finding](#finding) | [v85 derivative](../../claims/Yin_C_G0917_v85.md#derivative) | All positive scales, both bounds for the singular sum, constants, singularities and integration at zero. |
| [Finding](#finding) | [v85 volume](../../claims/Yin_C_G0917_v85.md#volume) | Complete conjugation, integer-valued polynomial, restricted determinant, compression, trace and both block inequalities. |
| [Finding](#finding) | [v85 rank](../../claims/Yin_C_G0917_v85.md#rank) | Shift and dependence, contact order, polynomial degree, (15), signed orders, recurrence and sharp rational threshold. |
| [Finding](#finding) | [v85 arithmetic](../../claims/Yin_C_G0917_v85.md#arithmetic) | Projected rank, weighted product, integer volume, both exterior powers and minor selection including empty sets. |
| [Finding](#finding) | [v85 scales](../../claims/Yin_C_G0917_v85.md#scales) | All limiting quantifiers, uniformity, coefficients, degree scale, unrotated powers and cyclotomic padding. |
| [Finding](#finding) | [v85 control](../../claims/Yin_C_G0917_v85.md#one-denominator) | Full dyadic example, measure, nonintegrality, analytic bounds, rank, shift norm and failed volume extension. |
| [Finding](#finding) | [v79 conventions](../../claims/Yin_C_G0917_v79.md#statement) | Constant-one formal roots, total measures and the unreduced degree sum only. |
| [Finding](#finding) | [v79 actual height](../../claims/Yin_C_G0917_v79.md#actual) | Proof of (4) through the five logarithms for every positive scale, including the zero derivative. |
| [Finding](#finding) | [v79 full powers](../../claims/Yin_C_G0917_v79.md#powers) | Unrotated pair, full multiplicities, integrality, measures and degree-preserving nonrationality only. |
| [Finding](#finding) | [v77 sections](../../claims/Yin_C_G0917_v77.md#statement) | Truncated multiplication, Euclidean height and graph volume. |
| [Finding](#finding) | [v77 upper bound](../../claims/Yin_C_G0917_v77.md#corner) | Upper half of (1) at all positive lengths and the full column minor identity. |
| [Finding](#finding) | [C345 v366](../../claims/Yin_C_G0345_v366.md#factor) | Positive scalar factor at power one, including constant boundary data. |
| [Finding](#finding) | [v41 full lists](../../claims/Yin_C_G0917_v41.md#statement) | Unit minimum and definition of the full power polynomials. |
| [Finding](#finding) | [v41 application](../../claims/Yin_C_G0917_v41.md#applications) | Arithmetic input, orientation, full measures and constant-one cyclotomic products. |
| [Finding](#finding) | [v25 prime powers](../../claims/Yin_C_G0917_v25.md#mixed) | Congruence (16) and root extraction for adjacent prime powers. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Full characteristic polynomial congruence (3) after reversal. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Universal coefficient contraction with repeated roots and its iteration. |
| [Finding](#finding) | [C904 v239](../../claims/Yin_C_G0904_v239.md#frobenius) | Initial integrality and Frobenius calculation only. |
| [Finding](#finding) | [C345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | Matrix specialization and closed-walk argument for every prime. |
| [Finding](#finding) | [C858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one, binomial valuation and integrality at the other primes. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Total natural logarithm with probability measure and multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered (1.2) with boundary roots and subtraction for rational functions. |
| [Finding](#finding) | [DR10 U001](../literature/DR10/Yin_U001.md#dr10-u001) | Scalar Fejér–Riesz statement and reciprocal conjugate pairing for attribution. |
| [Finding](#finding) | [MP10](../../literature/pdf/MP10.pdf#page=2) | Theorem 1.1(ii), printed p. 184, for the reversed integral matrix powers. |
| [Finding](#finding) | [HR08 convention](../../literature/pdf/HR08.pdf#page=39) | Proper degree and shifted indexing in §7.1 for comparison. |
| [Finding](#finding) | [HR08 rational rank](../../literature/pdf/HR08.pdf#page=45) | Proposition 7.17 for attribution only, with the dimension issue in (7.12). |
| [Finding](#finding) | [BNZ22 Hankel comparison](../../literature/pdf/BNZ22.pdf#page=5) | Lemma 2.1, square dependence and coefficient reversal only. |
| [Finding](#finding) | [BNZ22 differential comparison](../../literature/pdf/BNZ22.pdf#page=7) | Lemma 2.5, threshold compared with the direct first-order estimate. |
