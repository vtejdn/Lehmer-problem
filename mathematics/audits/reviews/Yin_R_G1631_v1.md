---
author: Yin
---

# Independent whole-proof review of the large minors and rational projections in C858 v24

<a id="finding"></a>
## Whole-proof finding

**I recommend a proved assessment of the exact [C858 v24 statement](../../claims/Yin_C_G0858_v24.md#statement), including (7)–(11), the growing-length conclusions and both applications at their stated scopes.**
I found no mathematical gap or unresolved necessary premise.
The source notes below supply additional classical attributions.
This finding makes no adoption decision.

At 2026-12-13T04:16 UTC I completed this review for Sheng Yin, the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with the fixed candidate, review instructions and project context, without proposer discussion or defense.
I examined lines 1–585 of the 33,264-byte working file, SHA-256 `BEF8014ED508D891B6B5AA4E191819062F42B7B590ABC2D184B4F807EDDE772C`.
I formed my findings from the proof and the required mathematical inputs before consulting other project findings.
I checked the necessary portions of C858 v22 and v23 directly, irrespective of their separate reviews.
This is a mathematical proof review without proof-assistant verification.

The arithmetic statements have distinct quantifiers.
The conclusions for Salem numbers tending to one are conditional on such a family.
The construction over \(\mathbb Z[1/3]\) is unconditional and gives a **one-sided** estimate for the corrected difference.
Both alternatives remain open in the [G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract) and the [unrestricted integer question](../../tasks/Yin_T_G0002_v1.md#contract).

### The slit input to (7)

For the use of [C858 v23](../../claims/Yin_C_G0858_v23.md#statement) I get the following bounds for every positive length \(n\), with \(\ell=h/2\), \(R_n=nh\) and \(E_n=n(n-1)L/4\).
The auxiliary square root here is \(v=(\phi_a\phi_c)^{1/2}\).
Only for this comparison do we take both characters of a double cover.

* In [v22](../../claims/Yin_C_G0858_v22.md#rows) take order two, two positive branches and no negative ones.
  The distinct points of the exterior set are \(e^h,e^{h/2}\), and \(M_+=h+\ell\).
  The positive sheet and the coordinate at zero agree with [v21](../../claims/Yin_C_G0858_v21.md#green-constant).
  In this case the compact double has four simple branch values, first Betti number two and one independent holomorphic differential \(dt/Y\) in the notation of v21.
  Vanishing real periods would give a constant real harmonic primitive, so the two real period corrections exist.
  The opposite unit residues and reflection give the zero boundary values and the normalized logarithmic pole.
  Summing over the two poles gives \(-\log|t|\), so the regular part is \(-C_2\).
* In the upper row estimate a zero of order at least \(j\) cancels \(jG(\cdot,P)\) in the log modulus.
  In the dual estimate retaining the constant Laurent term gives \(2t^{-j}\) to leading order on the chosen sheet and \(O(t)\) on the other, including \(j=0\).
  Each possible simple pole above a positive branch costs its depth divided by two.
  The sheet sum is subharmonic even at ramification by the even and odd series decomposition, and the two boundary signs give twice the squared coefficient norm.
  The resulting row distances lie between \(\sqrt2 e^{(j+1)C_2-(h+\ell)/2}\) and \(\sqrt2 e^{j C_2}\).
* For [v21's capacity identification](../../claims/Yin_C_G0858_v21.md#capacity), the Green difference has constant term \(-2C_2\) after subtracting \(\log|z|\) at infinity.
  The positive sheet gives the even winding condition.
  On regular levels \(s\) the flux probability has constant log-distance potential \(s+2C_2\) on the sublevel compactum.
  The opposite lifts of the thickened competitor's positive Green part give the reverse bound by nonnegative difference energy, \(l_\epsilon+s\ge2C_2\).
  Decreasing compact continuity allows both limits.
  In [C855 v8](../../claims/Yin_C_G0855_v8.md#radial), a missed intervening radius would separate the two points with odd winding.
  Choosing a point on each required radius cannot shorten distances along the original ray, so the exterior Green energy cannot increase.
  The swept charge stays dominated by circle measure since each Poisson density is bounded by its unrotated value at angle zero and the integrated bound there follows by lower semicontinuity.
  The segment itself is admissible.
  Thus \(2C_2=L\) without any arithmetic assumption.
  The Joukowski image consists of \([-2,2]\) and \([2\cosh\ell,2\cosh h]\).
  Its total length divided by four bounds capacity below by closing the gap, and inclusion in the attached slit gives the upper bound.
  Hence \(3h^2/32\le L\le 2\log\cosh(h/2)\le h^2/4\).

Write \(D_n(f)=\log J_n(f)-(n/2)\log2\).
Multiplying the row bounds gives
\[
 E_n+nC_2-n(h+\ell)/2\le D_n(v)\le E_n .
\]
Inversion adds \(n(h+\ell)/2\) by triangularity, giving \(E_n\le D_n(1/v)\le E_n+R_n\).
This use of v22 requires no estimate for a subcollection of characters at larger order.

On the upper bank of \((a,c)\) the numerator has argument \(-\pi\) and the denominator has argument zero.
The upper bank is traversed from \(a\) to \(c\) on the clockwise inner boundary.
For each of the two germs the banks give identical values beyond \(c\), and endpoint arcs cost \(O(\sqrt\eta)\) at fixed data for radius \(\eta\).
Thus reversal gives a contraction minus a positive moment matrix for \(w,v\), with the plus sign for the reciprocals.
The exponent \(i+j-n\) includes the triangular zeros.
Subtracting the two constant terms uses equal boundary means by conjugation and unit modulus.
For each reciprocal pair the combined jump mass with weight \(1/x\) is \(2\sinh d_f\), with \(d_w=(h-\ell)/b,\ d_v=(h+\ell)/2\).
The diagonal weights relative to that mass sum to \(\sinh(nt)/\sinh t\) at \(x=e^{-t}\), increasing up to \(h\) by pairing exponents.
This proves the \(2\sinh R_n/b\) trace bound for \(w,1/w\) and \(2\sinh R_n\) for the comparison pair.

For \(R_n<1\) the trace suffices for (6) of v23.
Otherwise \(p=\lceil8R_n\rceil\le9R_n\) directions suffice up to a residual trace at most \(R_n\).
Indeed the Taylor polynomial of degree \(p-1\) for \(e^{-jt}\) on \(0\le jt\le R_n\) gives the bound \(3R_ne^{R_n}(e/8)^{2p}\le R_n\), with no tail if \(p\ge n\).
The sum of eigenvalues clipped at one is therefore at most \(10R_n\).
A perturbation of norm at most one changes each positive-part log by at most the corresponding clipped eigenvalue of the positive matrix.
The further passage from \(\Lambda(T_n(f))\) to \(D_n(f)\) costs at most \(10R_n\) by bounding the loss per singular value by \(\min(1,|\log s|)/2\) and applying the clipping bound to \(f\) and \(1/f\).
On the slit the modulus powers give
\(\sin(\pi/b)K_v\le K_f\le\sin(\pi/b)K_{1/v}\) for \(f=w,1/w\).
Only eigenvalues above one can lose positive log under this scaling, with loss at most \(\log b\) each.
This gives
\[
 E_n-(21+10\log b)R_n\le\Lambda(K_f)\le E_n+21R_n
\]
and verifies both uses of (2) of v23 with its \(41R_n\) allowance.

### First columns and analytic transfer, lines 103–182

The block factorization gives \(A_f=F_fC_f^{-1}\), hence (7b) with the subtraction of \(k\log|f(0)|\).
In v23 (6c), \((1-az)/(1-cz)\) describes a circle with radius to center ratio \((c-a)/(1-ac)=c/(1+c+c^2)\le1/3\).
The boundary quotient is its conjugate divided by itself, with the continuous argument chosen to vanish at \(z=-1\).
The squared distance bound for the multiplier from one is \(2-2\sqrt{8/9}<0.35^2\).
Consequently both diagonal blocks of \(V\) have norm at most \(0.35\), and \(V_{21}\) is that close to the reversal.
The reversed lower right Taylor block vanishes, giving \(K_{22}=V_{22}\).
If \(\|F_wp\|\le0.1\) for a unit vector, positivity gives
\(\|K_{21}p\|\le\sqrt{0.35\cdot0.45}\), so \(\|C_wp\|\ge0.65-\sqrt{0.1575}>0.1\).
Otherwise the other block suffices.
The Gram matrix dominates \(F_w^*F_w\), so the lower product loses at most \(k\log10\) and the upper product is bounded by the largest exterior norm of the full section.

Padding the principal eigenvalues with zeros gives entrywise domination and total difference \(\operatorname{tr}K_{22}\le3kh\) since \(2j-N\ge0\) on this diagonal.
The function \(x\mapsto\log\max(1,x)\) is 1-Lipschitz on the nonnegative axis and the compressed perturbation costs at most \(10R\) as above.
The combined lower error coefficient is \(21+3/2+10=32.5\) before \(10\log b\).
The center correction \(kh/(2b)\) is positive and at most \(R/8\), so \(41+1/8<42\) suffices above.

For [C917 v86 (9)](../../claims/Yin_C_G0917_v86.md#outer), put \(t=\int u_+\,d\nu\).
The exponential with log modulus \(-\mathcal P u_+\) and center \(e^{-t}\) makes both itself and its product with \(O\) contractive.
The integral defining its analytic logarithm converges locally uniformly by \(L^1\) domination.
Circle orthogonality at radii increasing to one gives contractions on every Taylor section.
The inverse of the first contraction costs precisely \(nt\) in \(\Lambda\) by its determinant, and replacing \(O,u\) by \(1/O,-u\) gives the other sign.
Triangular multiplication is exact modulo \(z^n\).
Thus the log volume of the first \(k\) columns varies by at most \(N\delta\) in either direction and the center term by at most \(k\delta\), proving (7).
For (9a) the multiplier on the full graph is \(\operatorname{diag}(I_N,T_N(O))\), with the same \(N\delta\) bound and no center term.
These proofs of (9) and the analytic least-squares upper estimate need only the Poisson hypothesis.

### Short interval and transpose test, lines 184–303

Since \(|Q(0)|\ge1\), every removed zero is nonzero.
The center identity gives both \(\sum t_\gamma\le\log B\) and \(0\le\log B-\log|H(0)|\le\log B\).
Taking Poisson means first on strictly smaller circles avoids any boundary zero of \(H\).
The upper kernel bound tends to \(1+2/(e^x-1)\le4/h\).
At fixed depth the positive real zero maximizes the Green kernel by minimizing the denominator in the squared-modulus identity.
The two outer ranges give \(t(1+5/h)\le6t/h\) and \(x+4x/t\le3\), respectively.
In the middle range \((x+t)/2\le1.475h\), so convexity gives \(\sinh((x+t)/2)<4h\).
The full positive logarithmic integral \(2h\) divided by \(h/20\) gives \(40\).
Thus \(\log8+40<50\le100t/h\).
The total loss is at most \(104\log B/h\), within (10), including \(B=1\) and zeros on the interval.

For (11), \(q=S_kv=z^{k-m}Q\) gives \(Q(0)=v_{m-1}\), and \(\|Q\|_2=\|v\|_2\).
The reversed block selects degree \(2k-1\) of \(Gq^2\), hence degree \(2m-1\) of \(GQ^2\).
This accounts for both shifts, the exponent \(-2m\) and the Jacobian giving \(2m-1\) in the real integral.
The upper-minus-lower sign gives the outer integral minus \(Z\).
Real coefficients, zero-freeness and \(O(0)>0\) give positivity of \(O\) along the cut, so the real square has no cancellation.

The Poisson bound through \(r_0\) costs at most \((1+16/h)\delta\le20\delta/h\).
The two lower bounds for \(|\phi_c|\) from the hyperbolic ratios are \(3/10,3/14\), giving \(|w|\le\sqrt{14/3}<3\).
On \(I_h\) the numerator factor \(\phi_a\) has modulus at least \(1/80\), so the root of the ratio is at least \(1/\sqrt{80}>1/10\).
Using \(\sin(\pi/b)/\pi\ge1/(2b)\), \((2m-1)x\ge9mh/5-1\) and \(\|Q\|_\infty\le\sqrt k L_v\) on the disk yields exactly the exponent \(9mh/5-20\delta/h-(220/h)\log(\sqrt k L_v)\), with prefactor \(h/(400eb)\ge h/(1200b)\).

The outer circle costs \(3e^{mh/4+20\delta/h}L_v^2\).
The other term uses \(F_G=AC_G\), with \(C_Gq\) the shift of the first \(m\) coefficients of \(GQ\).
Only the latter output requires unweighting on the inner circle, at cost \(r_1^{-(m-1)}\).
The combined upper bound is \(6e^{5mh/4+20\delta/h}L_v^2\).
Subtracting \(5/4\) from \(9/5\) leaves \(11/20\), giving line 301 including \(40\delta\) and \(h\log(7200b/h)\).
Now \(\log L_v\ge0\), \(11/(20\cdot222)>1/500\) and \(h\log7200\le7\log(2N)\) even at \(k=1\).
After division by \(222\) all losses fit in \(2D_0\).

### The lattice and (8), lines 305–350

The multiple test makes \(U\cap\mathbb Z^k\) saturated and the first vector of any lattice basis primitive in the ambient lattice.
After integral row reduction and clearing the first coordinate in the other columns the remaining lattice is saturated in the remaining coordinates, which justifies induction and extension of the specified basis.
The last \(s\) columns of \(V^{-\top}\) then give the entire orthogonal integer kernel.
The bottom inverse Gram block has determinant \(\det(Z_U^\top Z_U)/(\det V)^2\) by elimination.
Thus the covolume of the complementary lattice is \(H(U)\), including \(U=0\) by the empty determinant convention.
In orthonormal coordinates on \(U^\perp\) the squared graph factor is \(\det(I_s+Y_0^\top AA^\top Y_0)=\exp(2\Gamma(B_U))\).
The graph lattice is discrete by its first coordinates and full in its real span, with one factor of \(H(U)\).

Among \(i\) independent pairs at the \(i\)-th minimum some first component has \(m\ge i\).
The pair length dominates \(L_v\) even for nonintegral \(A\).
The ball in the span contains the cube of volume \((2/\sqrt{s})^s\), so Minkowski gives the factor \(s^{s/2}\).
Summing (11) and losing at most \((s/2)\log2\) on the nonzero singular values gives
\[
 \log H(U)+\Lambda(B_U)
 \ge \frac{s(s+1)h^2}{1000}-2sD_0-\frac{s}{2}\log(2s).
\]
Since \(\frac12\log(2s)\le D_0\) this implies (8).
Integral maximal minors give \(H(U)\ge1\), justifying the positive part.
For \(s=0\) both sides are zero without invoking a zero-dimensional minima theorem.

### Growing lengths and extraction, lines 69–92 and 352–413

Condition (7a) forces \(Nh^2\to\infty\), hence \(N,R\to\infty\), and gives \(D_0=o(Nh^2)\) because \(h\log(1/h)\le1\).
In particular \(N,N\delta,R(1+\log b)=o(R^2)\) termwise.
The capacity bounds give \(3(1-1/N)R^2/128\le E_N\le R^2/16\).
This absorbs the \(N\log2/2\) in \(\log J_N(w)\), the \(k\log10\) in (7) and the \(k\log2/2\) in converting \(\Gamma\) to \(\Lambda\).
For \(s\ge\vartheta k\) the loss in (8) divided by \(s^2h^2\) tends uniformly to zero.
The lower bound concerns the sum including \(\log H(U)\) and imposes no upper bound on the height.

The two right singular subspace constraints have total codimension at most \(2i-2\).
They yield the product bound for \(2i-1\) and then \(2i\), including zero values.
Summing positive logs beyond \(2j\) gives the two factors of two in the tail bound.
At lengths \(N,k\) the cutoff \(j_0=\lceil10R\rceil\) removes all eigenvalues above one from the relevant moment matrices.
The remaining log tail is bounded by the clipped sum because \(s_i\le1+\lambda_i\).
The full trace gives the separate operator bound \(2e^{nh}\).
These estimates include an empty tail when the cutoff exceeds the dimension.
Compression and two applications of the product bound give
\[
 Z_{4j_0}(A)\le4(N+k)\delta+80R=6N\delta+80R=o(R^2).
\]
For the opposite estimate on the leading \(l\) positive logs, maximizing over exterior orders up to \(l\) charges the analytic factors only \((N+k)\delta\) in total.
The other two factors contribute at most \(l((N+k)h+2\log2)\).
Thus the selected \(m\) is eventually positive and satisfies \(m\gg R\), while \(m\le4\lceil10R\rceil\).
There are \(\binom{k}{m}^2\) entries of the exterior matrix.
Its operator norm lies between the largest absolute entry and \(\binom{k}{m}\) times that entry.
This loses at most \(k\log2=o(R^2)\) in logarithms, proving the claimed existence for each input.
These are ordinary coordinate minors of \(A\), of order \(o(N)\) when \(h\to0\).
No prescribed minor or integral minor of a rationally projected matrix is asserted.

### Full powers and the discriminant, lines 415–475

No conjugate other than the unique largest one can have a power of the same modulus at the same positive exponent.
A Galois permutation sends its whole fiber to that of any conjugate, proving degree preservation.
The reciprocal pairs give the monic constant-one convention, and the two irreducible lists cannot intersect since their maximum moduli differ.
None of their entries is torsion.
The simple positive exterior order survives arbitrary cyclotomic products and is indivisible by \(b\), ruling out a rational germ.

In [C917 v25 (16)](../../claims/Yin_C_G0917_v25.md#mixed), the reversed characteristic polynomials for the integral companion matrix at powers \(2^{j+1},2^j\) agree modulo \(2^{j+1}\).
One can also use \(F_{2i}(z^2)=F_i(z)F_i(-z)\), whose coefficient map is coordinatewise squaring modulo two and gains one digit on vectors already congruent modulo two or higher powers.
The constant-one units permit either quotient direction.
For \(l\ge1\),
\[
 v_2\left(2^{(j+1)l}\binom{1/2^j}{l}\right)=l-v_2(l!)\ge1 .
\]
At every odd prime the recursion divides by a unit.
Thus the unique constant-one root over \(\mathbb Q[[z]]\) is integral and multiplication by \(A_0/B_0\) preserves integrality.
The inverse is also integral, so \(F_G C_G^{-1}\) and all the extracted minors are integral.

The sole exterior factors give \(\phi_a,\phi_c\) in that order.
The reflected quotient has no open-disk zero or pole, and \(O(0)=e^{h/(2b)}\).
For a boundary base the bound \(\sqrt\lambda|1-z|\le|1-\lambda z|\le2\) after rotation for \(1/2\le\lambda<1\) gives \(L^1\) convergence of the logs.
This proves the Poisson identity even with circle poles, with \(u\) as in line 445.
A common cyclotomic factor cancels without affecting this identity.

I checked [C147 v45 (2)](../../claims/Yin_C_G0147_v45.md#energy) on each new degree-\(d\) polynomial separately.
Reciprocity and conjugation match the reflected bases as multisets.
In the ordered-pair expansion of the smoothed energy, the diagonal contributes at most \(d\log(1/(1-r))\).
Off the diagonal \(|1-rz|\ge\sqrt r\,|1-z|\) for \(|z|\le1\).
For distinct indices the reflected factors satisfy
\[
 |1-\eta_i\overline{\eta_j}|
 \ge\frac{|\gamma_i-\gamma_j|}
 {\max(1,|\gamma_i|)\max(1,|\gamma_j|)} .
\]
This follows from the disk inequality for two bases on the same side and by equality for a mixed pair.
Thus the ordered distances give \(-\log|\operatorname{disc}|\le0\), the modulus denominators cost at most \(2(d-1)\) since \(m(F_i)\le1\), and smoothing costs \(d-1\).
With \(r=\rho^2=e^{-2/d}\), orthogonality for the real part gives the stated factor \(1/2\) and the extra \(1/j\) in the squared norm.
The signed smoothing error has mean zero and is at least \(-1/2\) almost everywhere, so its \(L^1\) norm is at most one.
The mean and two \(L^1\) bounds, plus the single-factor cost for each cyclotomic degree, give (9b) uniformly.

### Degree scales, divergence and least squares, lines 477–505

Write \(D=\log(3d)\).
Voutier applies to the original nontorsion Salem unit and gives the total measure \(\mu>2/D^3\).
Hence \(h>4b/D^3,\ b<D^3/4\), and any shrinking family has \(d\to\infty\).
With the fixed length comparisons and \(N\gg d\), the ratios of \(\log(2N)\) and \(\sqrt{d\log(2d)}/b\) to \(Nh^2\) are respectively
\(O(D^7/(db^2))\) and \(O(D^{13/2}/(\sqrt d\,b^3))\).
The first uses monotonicity of \(\log(2x)/x\) on the relevant range, so no upper bound for the correction degrees is implicit.
Also \(\log b/(Nh)\ll D^3\log b/(db)\to0\).
For the remaining loss it suffices that \(d_c=o(Nh^2)\), automatic if \(bh^2\to\infty\) since \(N\gg b d_c\).

At the first crossing \(u_0\le b\mu<2u_0\) eventually, giving \(3b\mu<6u_0<(\log2)/8\).
At the second choice \(\mu^{-3/4}\le b<2\mu^{-3/4}\), so \(bh^2=4b^3\mu^2\gg\mu^{-1/4}\), while \(3b\mu\to0\).
Both choices therefore permit arbitrary corrections and admit a fixed strict measure bound for [C917 v41](../../claims/Yin_C_G0917_v41.md#statement).
On the original lists the base \(e^{h/2}\) with negative sign squares to the base \(e^h\) with positive sign.
All coefficients of the formal root are integral and a nontorsion divisor survives.
These hypotheses give \(m(X-Y)/b\to\infty\) along every sequence of corrections.

I checked v41's passage from a bounded subsequence to its contradiction.
The rank deletion in v29 is fixed before the tested rank.
At \(N'=n_{k_0+1}\) the retained list is nonempty, \(D'=N'/\log b>1\) eventually, and for each fixed \(T>k_0\) one has \(n_T-N'=O_T(D')\).
Fixed occupancy meets v28's condition through \(N'\) for interpolation through \(2N'\).
Removing lower harmonic columns before translating leaves just the integral exponents on the window of length \(\lfloor\sqrt{N'D'}\rfloor\), which is \(o(N')\) and much larger than \(D'\).
The shallow terms have cost \(O(b^{\alpha_0(1+o(1))-1})\) for each fixed \(0<\alpha_0<1\).
The shift in (8) of v41 then gives the precise derivative weight of v40, with bounded numerator norm, at most \(M_0D'/\alpha_0\) Blaschke factors and pole mass at most \(M_0\).
The angular estimate in v34 applies at order \(v_-N'/R'\) for \(1\le R'=o(D')\) on any subsequence and at \(R'=D'\) for \(v_->1\).
Below the line one can choose \(\alpha_0>v_+\) separately for each rectangle as allowed by v40.
Its bound \(L_*\) is independent of the fixed window multiple.
Choosing \(T>k_0+L_*\) and then a sufficiently large fixed multiple contradicts the occupied count.
No growing-rank uniformity is being borrowed.

Let \(r\) be the reduced maximum degree and \(t=\int u_+\,d\nu\).
The upper bound \(m(X-Y)\le bt+m(Y)+\log2\) forces \(t\to\infty\).
In [v77](../../claims/Yin_C_G0917_v77.md#corner) the last \(r\) rows of each half vanish on the first \(N-2r\) columns and give the padded Sylvester determinant on the rest.
Coprimality with at least one degree \(r\) excludes a relation with both multipliers of degree below \(r\).
The reduced constant-one pair is integral, so the determinant has modulus at least one.
The remaining full multiplication columns have successive distances at least \(e^{h_2}\) by the monic mean bound.
The Gram expansion therefore gives the lower estimate of [v86](../../claims/Yin_C_G0917_v86.md#comparison) on the rational power.
The inner quotient costs at most \(NM_-\) in \(\Lambda\), with \(M_-\le m(Y)\).
The determinant-one shifts of any admissible \(q\) bound the reflected graph volume above by the \(N\)-th power of its pair norm.
Consequently
\[
 (1-2r/N)t-\frac{2rM_-/N+(\log2)/2}{b}
 \le \frac{\Lambda(T_N(O))}{N}
 \le \frac{\log J_N(O)}{N}
 \le\log\rho_N(O).
\]
This diverges for every \(N\ge4r\) at both choices.
The estimate concerns \(O\), and its finite form retains the additive term.

Here \(1\le r\le d_{\rm tot}\) and the distinct reduced divisor count \(d_*\le d_{\rm tot}\).
For \(N=8d_{\rm tot}\), [v85](../../claims/Yin_C_G0917_v85.md#scales) uses the unreduced \(V=d_{\rm tot}/b\), so \(k\ge4d_*\) and \(V/N=1/(8b)\).
Only the second choice forces \(M\to0\), hence small \(\delta_N\) there by (13).
In v85 the rank lower bound follows because a column dependence through index \(l\) gives contact to order at least \(k+l+1\) and a nonzero cleared logarithmic derivative discrepancy of degree at most \(d_*+2l\).
Choosing columns independent after projection and adjoining a basis of \(U\cap\mathbb Z^k\) to the original columns gives an independent integral list of volume at least one.
The weighted estimate (14) controls the product of the remaining small positive singular values in (16).
This explains the comparison at lines 98–100.
The direct minor argument in v24 uses neither the derivative statistic nor that rank bound.

### The one-prime family, lines 507–585

In [C917 v23](../../claims/Yin_C_G0917_v23.md#statement) take its dyadic parameter equal to \(n\) and its degree threshold equal to \(n^4\).
To distinguish its variables from v24 write \(p\) for the auxiliary odd prime and \(q\) for the degree of its trace block \(Q\).
I checked the following features of the construction on the same sequence.

* The seed logarithm cancels the reciprocal pair through \(2L\).
  The zero-free truncation and the positive winding derivative yield exactly \(2p-2\) simple circle roots away from \(\pm1\), in addition to the pair at depths \(\pm3/(2n)\).
  The squared error in (5) tends to zero since \(4L\eta\le(3/10)\log\log n\), and the real log correction has mean \(\eta\).
* After fixing the seed and \(p\), the primes \(1\bmod p\) in the prescribed intervals suffice as the multiplicity parameter grows through multiples of \(p\).
  The distinct large prime \(\ell_{s,i}\) in each block forces disjointness, and \(p\nmid s\ell_{s,i}\) ensures separability modulo \(p\).
  A block with exponent prime to three gives \(Q'\not\equiv0\bmod3\).
  The triangular lift and Frobenius give the required zero residues through index \(p\).
  The mesh \(O_p(q^{-6})\) leaves a constant coefficient outside \(q\) excluded intervals of length \(2q^{-3}\) in a range of length \(2/q\).
* Invertibility of \(Q'\) modulo \((Q,p^2)\) permits the Eisenstein prescription, compatible with \(W\equiv1\bmod3\).
  The remainder perturbation retains the leading coefficients and some coefficient of the cleared trace is a unit at three since \(v>v_0\).
  At endpoints of the disjoint intervals of radius \(q^{-6}\), the partial fractions bound the perturbation divided by \(Q\) by \(6p^2q^{-12}\), smaller than the bounds of orders \(q^{-3}\) or \(q^{-6}\) for the seed approximation there.
  This gives one exterior trace and all remaining traces in \((-2,2)\).
  A real embedding taking the trace root to \((-2,2)\) makes the discriminant of the lifting quadratic negative, excluding a square.
  The lift has degree \(d=2(q+p)\), exact denominator \(3^v\), and \(\deg C=2q<d\).
  Taking the multiplicity large enough for each \(n\) meets \(d>n^4\) and \(1<n\mu<2\) simultaneously with the logarithmic estimates.
* In (19)–(20), the one-third power integral of the pole error is \(O(p^{2/3}q^{-16/3})\) by the two chord factors and integrability of exponent \(2/3\).
  The comparison modulus \(|1+z^{2p}|\) has a common law with integrable negative log.
  This and the vanishing positive log errors give uniform integrability of the positive part of the log difference.
  Convergence in probability therefore makes the positive-part integral \(o(1)\).
  Subtracting the signed mean \(\mu=o(1)\) from twice this integral gives \(\epsilon_n=o(1)\).
  This is the norm in (18), before the factor two used for a different sum in v23.

Eventually \(2b\le L/2\), so for \(j=b,2b\) averaging over \(j\)-th roots costs \(j\epsilon_n\) and the model term costs at most \(2\|\log|1-z|\|_1\) since \(\gcd(2p,j)\le2\).
In (22) the two multiplicities for an exponent \(s\) are \(\gcd(s,b)\) and \(\gcd(s,2b)\).
They coincide when \(b\nmid s\), and otherwise both are divisible by \(b\).
The resulting quotient is \(C_b/C_{2b}=(A_0/B_0)^b\) in the direction required for \(A_0^b C_{2b}=B_0^b C_b\).
After reduction \(A_0^b\mid C_b,\ B_0^b\mid C_{2b}\).
Both full cyclotomic lists retain degree \(2q\), even with collisions.
Thus \(2d\le d_{\rm tot}\le2d+4q<4d\).

The divided terms have measures \(2b\mu,b\mu\) and distinct exterior bases.
The common polynomial has measure zero and all logarithms used off the finite divisor set are integrable.
Writing \(c_1=\|\log|1-z|\|_1\), the two norms sum to at most \(3b\epsilon_n+4c_1\).
This gives the stated upper bound for \(m(X-Y)\) after adding \(\log2\), and the stated bound for \(\delta\) after division by \(b\).
It gives \(\limsup m(X-Y)/b\le0\), without an absolute-value or matching lower estimate.
Since \(h\asymp n^{-1/4}\) and \(N\asymp d\), the ratios in (7a) are controlled by \(O(n^{1/2}\log(2d)/d)\), \(o(n^{1/2}/d)\) and \(O(n^{1/4}\log n/d)\).
All vanish even for arbitrarily large degrees above the threshold.
Reflection works over the reals as before.
Truncating \(e^t q_*\) from v86 gives a constant-one trial with both coefficient norms at most \(e^t\) at every length.
Thus \(\rho_N(O)\le\sqrt2 e^\delta\) regardless of the graph growth of \(G\).

Equality \(P\equiv C\bmod z^{2L+1}\) and the product over \(j\)-th roots of unity imply agreement through \(\lfloor2L/j\rfloor\) after powering.
Division and the unique constant-one root preserve agreement through \(\lfloor L/b\rfloor\to\infty\).
The squaring congruence over \(\mathbb Z_{(2)}\) and recursion at odd primes other than three also explain the single allowed denominator prime for the germ.

For its failure of global integrality, reciprocity gives \(P=F_1\).
The product of \(P_0(\omega z)\) over \(\omega^j=1\) equals \(3^{vj}F_j(z^j)\) and has integral coefficients by Galois invariance and algebraic integrality.
Writing \(a_l\) for the first coefficient of \(P_0\) prime to three, the term of degree \(jl\) reduces to \(a_l^j(-1)^{(j-1)l}\).
Every competing selection uses an earlier coefficient.
This term is a unit even in the cyclotomic ring modulo three, with no assumption that this ring is a field.
It gives exact denominator \(3^{vj}\).
After clearing, multiplication by a constant-one integral correction preserves nonvanishing in \(\mathbb F_3[z]\).
Hence \(3^{vb}Y\) is integral and \(3^{vb}X\) is not, excluding an integral \(G\) by the formal identity.
In fact the same contradiction excludes integrality of \(X/Y\) itself, hence any representation of this quotient by two integral polynomials with constant one.
The integral determinant lower bound of v86 therefore lacks its hypothesis here, and v41 cannot use the long prefix in place of its full premise.
The primitive original multiple costs \(v\log3+\mu\).

### Source completeness and decision scope

I checked the following established inputs at statement, normalization and application depth.
I accept them at those scopes without a new audit of the original proofs.

* In [Hen02, pp. 1–2, Definition 1.1 and Theorem 1.3](../literature/Hen02/Yin_U001.md#minima) I checked the full-rank and symmetric-body hypotheses and the \(2^s\) numerator against the retained preprint.
  In [Vou96, pp. 1 and 4, Corollary 2](../literature/Vou96/Yin_U001.md#height) I checked \(d\) times absolute height and the strict lower bound with \(3d\) inside the logarithm.
* [ABR01, pp. 12–15, 1.15–1.17 and 1.20–1.21](../literature/ABR01/readme.md#selected-poisson-attribution) gives the probability kernel and continuous reproduction in dimension two.
  I also checked [3.4, p. 47](../../literature/pdf/ABR01.pdf#page=54) for the Harnack bound at lines 206–208, with the identically zero case immediate.
  I use [Den09, §1](../literature/Den09/Yin_U001.md#mahler-measure) for the total measure convention and [Hay59, Part I, §1.2, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) for the centered polynomial mean allowing boundary zeros.
* I checked the exponent \(j+1\) in [MP10, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2).
  The [root test](../../claims/Yin_C_G0858_v4.md#root-test) identifies PS24 v1, Theorem 1.1 and Proposition 1.2, for which the binomial calculation above suffices here.
  For the prime supply I use [Ked07, Theorem 4, p. 3](../literature/Ked07/Yin_U001.md#siegel-walfisz) with error exponent three at each fixed \(p\).

The following are attributions for calculations proved in the argument.
I recommend retaining the additional locators for lines 310–324 and 366–377 when selecting the proof.

* [Tropp, Winter 2022, Propositions 2.34 and 2.36, p. 18](https://tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=31) give exterior composition and singular products for square operators.
  The rectangular inclusions and projections in v24 have norm at most one on exterior powers by orthonormal coordinates.
* [Horesh and Karasik, Appendix B, Definition B.1 and Corollary B.6, pp. 1290–1291](https://research-explorer.ista.ac.at/download/14717/14720/2023_QuarterlyJourMath_Horesh.pdf#page=39) give exactly the complementary covolume identity for a primitive sublattice of the standard integer lattice.
  The principal inverse block calculation also matches Jacobi's identity in [Bapat and Sivasubramanian, Theorem 1 (1), p. 3](https://www.isid.ac.in/~rbb/identities.pdf#page=3), using the [R1620 source check](Yin_R_G1620_v1.md#finding) also for the Cauchy–Binet expansion.
* [Sjöstrand, monograph draft 160722, Corollaries 8.2.2–8.2.3, (8.2.5)](https://sjostrand.perso.math.cnrs.fr/160722bokextrakt.pdf#page=148) gives the product and perturbation estimates for compact operators.
  I use the product statement only for positive indices \(m=n=i\), numbering singular values from one.
  Zero padding embeds compatible finite rectangular factors in square operators.

After my own examination I compared the following earlier findings and their bindings.

* [R1629](Yin_R_G1629_v1.md#finding) and [R1630](Yin_R_G1630_v1.md#finding) cover the inspected v22 and v23 proofs, respectively.
  I verified that their 15,688-byte and 23,616-byte inputs remain exact prefixes after the [v22 decision](../../claims/Yin_C_G0858_v22.md#decision-cyclic-characters) and [v23 decision](../../claims/Yin_C_G0858_v23.md#decision-two-block-slit) were appended.
  Their SHA-256 values are `B6D6F332F8ADCAFAFF5F0FDF003C51AF2497B9E1C93BF4292BFFDD026EF75881` and `9FEB701C16AAE7296585C092EBBBFEBEFCD91FBE7B36318A4DBEF86B8BF23149`.
  I use [R1619](Yin_R_G1619_v1.md#finding) and [R1533](Yin_R_G1533_v1.md#finding) for the earlier Green, equilibrium and capacity source checks and R1630 for its contour and compression references.
  I found no need for the averaged Green formula questioned in the v21 review.
* I checked the actual passages in [C917 v86](../../claims/Yin_C_G0917_v86.md#decision-reflected-least-squares), [v85](../../claims/Yin_C_G0917_v85.md#decision-small-rank-large-minor) and [v77](../../claims/Yin_C_G0917_v77.md#decision-finite-taylor-volumes) against [R1626](Yin_R_G1626_v1.md#finding), [R1624](Yin_R_G1624_v1.md#finding) and [R1607](Yin_R_G1607_v1.md#finding).
  The additive qualification in v86 is explicit and the cited matrix and degree arguments agree at the uses above.
* I verified that the reviewed byte prefixes of C858 v21 and C917 v41, v25 and v23 match R1619, [R1563](Yin_R_G1563_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding) and [R1523](Yin_R_G1523_v1.md#finding), respectively.
  I reuse R1563 for the deeper proofs behind the fixed-rank, angular and derivative-removal inputs of v41, R1544 for the root attribution and R1523 for source checks on the seed construction.
  [R1297](Yin_R_G1297_v1.md#finding) agrees on the ordered-pair energy used here.
  I did not repeat all of those upstream proofs or inspect unrelated conclusions as premises.

For adoption the responsible decision should select the exact statement, all argument sections through the denominator test and the dependencies at the scopes below.
In particular, retain the two-block proof of C858 v23 and its two-sheet input from v22 with their applicable findings.
The all-character estimate at order \(b>2\) by itself would not suffice.
The v23 estimates use no downstream projection bound from v24, and v86's analytic multiplier argument is independent of the slit estimate.
I found no outstanding source issue affecting validity or need for mathematical repair.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Finite estimates](../../claims/Yin_C_G0858_v24.md#statement) | Entire v24 statement including hypotheses, definitions, (7), (8), the positive part, consequences and the scopes of both applications. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0858_v24.md#projection) | Block orientation, dimensions, norms, both singular sums, rationality, height and empty conventions. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0858_v24.md#consequences) | Every assertion under (7a), including uniformity, order and value of the coordinate minors and the two arithmetic regimes. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0858_v24.md#origin) | Role of previous arguments, integral and real settings and limits relative to G0001. |
| [Finding](#finding) | [First columns](../../claims/Yin_C_G0858_v24.md#graph) | Full proof of (7b)–(7c), both block tests, moment compression, constants and (7) for the bare slit. |
| [Finding](#finding) | [Analytic factor](../../claims/Yin_C_G0858_v24.md#transfer) | Both signs of (9), all lengths, (7) for the product, (9a) and exterior norms. |
| [Finding](#finding) | [Interval](../../claims/Yin_C_G0858_v24.md#interval) | Entire (10), interior and boundary zeros, Poisson bound, all radial ranges and constants. |
| [Finding](#finding) | [Transpose test](../../claims/Yin_C_G0858_v24.md#vector) | Entire (11), shifts, orientations, endpoint singularities, radii, signs, exponential rates, prefactors and final losses. |
| [Finding](#finding) | [Lattice](../../claims/Yin_C_G0858_v24.md#lattice) | Full deduction of (8), primitivity, basis, complementary height, graph covolume, minima, both extreme subspaces and clipping. |
| [Finding](#finding) | [Concentration](../../claims/Yin_C_G0858_v24.md#minors) | All implications of (7a), cutoff and leading product bounds with varying parameters, both binomial counts and minor asymptotics. |
| [Finding](#finding) | [Salem inputs](../../claims/Yin_C_G0858_v24.md#salem) | Full arithmetic specialization, genuine degrees, disjointness, integrality, nonrationality, integral minors, reflection and (9b). |
| [Finding](#finding) | [Boundary proof](../../claims/Yin_C_G0858_v24.md#discriminant) | Discriminant of each actual power, reflected bases, smoothing, means, real Fourier norm and uniform error. |
| [Finding](#finding) | [Lengths and corrections](../../claims/Yin_C_G0858_v24.md#scales) | All scale and correction choices, degree growth, both power regimes, divergence, least squares and comparison to v85. |
| [Finding](#finding) | [One-prime control](../../claims/Yin_C_G0858_v24.md#control) | Complete construction interface, compatibility, degrees, one-sided difference, boundary norm, increasing lengths, real estimates and every-length witness. |
| [Finding](#finding) | [Denominator](../../claims/Yin_C_G0858_v24.md#denominator) | Prefix, exact valuation for every positive power, reductions, corrected denominators, failure of integrality and limits of the example. |
| [Finding](#finding) | [C858 v23 decision](../../claims/Yin_C_G0858_v23.md#decision-two-block-slit) | Selected input and proof correspondence for the bounds used at half depth. |
| [Finding](#finding) | [C858 v23 bounds](../../claims/Yin_C_G0858_v23.md#statement) | (2) for the signed pair at half depth, both signs and both statistics at every length. |
| [Finding](#finding) | [Slit](../../claims/Yin_C_G0858_v23.md#slit) | Positive germ, order, normalization, depths and capacity. |
| [Finding](#finding) | [Jumps](../../claims/Yin_C_G0858_v23.md#jump) | (3)–(4) for all four functions on this slit, boundary contraction and positive moment comparison. |
| [Finding](#finding) | [Moment sums](../../claims/Yin_C_G0858_v23.md#trace) | Jump masses, (5), (6), both lengths and the clipped sum for principal blocks. |
| [Finding](#finding) | [Spectral estimates](../../claims/Yin_C_G0858_v23.md#volumes) | Perturbation and compression, (6a)–(6b), the two-sheet input and constants in (2). |
| [Finding](#finding) | [Capacity bounds](../../claims/Yin_C_G0858_v23.md#limits) | Two-sided comparison at half depth only. |
| [Finding](#finding) | [Phase](../../claims/Yin_C_G0858_v23.md#phase) | (6c) without a transition hypothesis. |
| [Finding](#finding) | [C858 v22 decision](../../claims/Yin_C_G0858_v22.md#decision-cyclic-characters) | Selected input and reviewed proof of the required two-sheet specialization. |
| [Finding](#finding) | [C858 v22 estimate](../../claims/Yin_C_G0858_v22.md#statement) | (1) at order two with both branches positive. |
| [Finding](#finding) | [Disk factors](../../claims/Yin_C_G0858_v22.md#cover) | Complex zero factors in (10), real double cover and selected sheet. |
| [Finding](#finding) | [Row bounds](../../claims/Yin_C_G0858_v22.md#rows) | Upper bound and Gram product at order two. |
| [Finding](#finding) | [Dual bound](../../claims/Yin_C_G0858_v22.md#dual) | Cancellation, weights and lower bound in (1a) for the same cover. |
| [Finding](#finding) | [Two sheets](../../claims/Yin_C_G0858_v22.md#specializations) | Identification with the positive double cover. |
| [Finding](#finding) | [C858 v21 constant](../../claims/Yin_C_G0858_v21.md#green-constant) | (1), coordinate, sign and factor of two for the two real exterior points. |
| [Finding](#finding) | [Green comparison](../../claims/Yin_C_G0858_v21.md#capacity) | Descent, regular levels and admissible competitors for the constant used here. |
| [Finding](#finding) | [C855 v8 ray](../../claims/Yin_C_G0855_v8.md#radial) | Winding and comparison without arithmetic realization. |
| [Finding](#finding) | [Real image](../../claims/Yin_C_G0855_v8.md#real) | Joukowski capacity and length lower bound. |
| [Finding](#finding) | [C855 v2 slit](../../claims/Yin_C_G0855_v2.md#a-disk-and-one-radial-slit) | SC1 at unit radius. |
| [Finding](#finding) | [C855 v9 kernel](../../claims/Yin_C_G0855_v9.md#kernel) | Radial kernel identification only. |
| [Finding](#finding) | [C855 v7 powers](../../claims/Yin_C_G0855_v7.md#signed) | Singleton fiber and largest-modulus comparison only. |
| [Finding](#finding) | [C917 v86 comparison](../../claims/Yin_C_G0917_v86.md#statement) | Analytic estimates and the divergence case of (12) with its additive terms. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0917_v86.md#reflection) | Both factorizations including circle factors and positive centers. |
| [Finding](#finding) | [Least squares](../../claims/Yin_C_G0917_v86.md#least-squares) | Affine norm minimum for the analytic factor and reduced degree threshold. |
| [Finding](#finding) | [Contractions](../../claims/Yin_C_G0917_v86.md#outer) | General Poisson input, (9), boundary logarithms and upper estimate at all lengths. |
| [Finding](#finding) | [Integral comparison](../../claims/Yin_C_G0917_v86.md#comparison) | Shifts, rational pair determinant, sharper lower bound and why its arithmetic justification does not transfer. |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G0917_v86.md#criterion) | Divergence at every length at least four times the reduced maximum degree in the two applications to Salem families. |
| [Finding](#finding) | [C917 v77 conventions](../../claims/Yin_C_G0917_v77.md#statement) | Sections, norms, graph volume and hypotheses of the lower half of (1). |
| [Finding](#finding) | [Sylvester block](../../claims/Yin_C_G0917_v77.md#corner) | Actual lower-bound proof including the padded degree and full remaining columns. |
| [Finding](#finding) | [C917 v85 hypotheses](../../claims/Yin_C_G0917_v85.md#statement) | Meaning of the integral projection comparison and actual degrees. |
| [Finding](#finding) | [Conjugation](../../claims/Yin_C_G0917_v85.md#projections) | Graph block and orientation. |
| [Finding](#finding) | [Singular sums](../../claims/Yin_C_G0917_v85.md#singular-sums) | Definitions and the scale implication of (13). |
| [Finding](#finding) | [Rational projection](../../claims/Yin_C_G0917_v85.md#rational-projection) | Lattice and projection conventions and scope of (16). |
| [Finding](#finding) | [Rank comparison](../../claims/Yin_C_G0917_v85.md#rank) | Nonrational branch of (15) and its use in the earlier arithmetic argument only. |
| [Finding](#finding) | [Arithmetic comparison](../../claims/Yin_C_G0917_v85.md#arithmetic) | Projected volume and unaugmented exterior count. |
| [Finding](#finding) | [Degree comparison](../../claims/Yin_C_G0917_v85.md#scales) | Small parameters for the second dyadic choice with all degrees retained. |
| [Finding](#finding) | [C147 v45 energy](../../claims/Yin_C_G0147_v45.md#energy) | (2) and its proof for each actual powered Salem polynomial. |
| [Finding](#finding) | [C917 v25 arithmetic](../../claims/Yin_C_G0917_v25.md#mixed) | (16), division, inversion and extraction at two. |
| [Finding](#finding) | [C911 v1 congruence](../../claims/Yin_C_G0911_v1.md#digits) | Coefficient map and gain of one digit. |
| [Finding](#finding) | [C858 v4 local roots](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one for a dyadic denominator. |
| [Finding](#finding) | [C917 v41 divergence](../../claims/Yin_C_G0917_v41.md#statement) | Hypotheses and (2)–(4) for the unrotated integral lists with arbitrary corrections. |
| [Finding](#finding) | [Starting index](../../claims/Yin_C_G0917_v41.md#indices) | Fixed rank and twice-endpoint interpolation interfaces. |
| [Finding](#finding) | [Translated witnesses](../../claims/Yin_C_G0917_v41.md#witness) | Shallow terms, derivative weight, norms, agreement and pole mass. |
| [Finding](#finding) | [Exclusion](../../claims/Yin_C_G0917_v41.md#exclusion) | Angular and meromorphic hypotheses, fixed windows and contradiction. |
| [Finding](#finding) | [Arithmetic application](../../claims/Yin_C_G0917_v41.md#applications) | Orders of choices, dyadic threshold and uniformity. |
| [Finding](#finding) | [C917 v23 example](../../claims/Yin_C_G0917_v23.md#statement) | Assertions 1, 2 and the power multipliers of 4 for the same family. |
| [Finding](#finding) | [Seed](../../claims/Yin_C_G0917_v23.md#seed) | Initial segment, signature and convergence (5)–(6). |
| [Finding](#finding) | [Cyclotomic block](../../claims/Yin_C_G0917_v23.md#block) | (7)–(8), prime choices and separability. |
| [Finding](#finding) | [Trace approximation](../../claims/Yin_C_G0917_v23.md#mesh) | Rounding, residue restrictions and separation. |
| [Finding](#finding) | [Perturbation](../../claims/Yin_C_G0917_v23.md#perturbation) | Simultaneous residues, primitivity and irreducibility. |
| [Finding](#finding) | [Lift](../../claims/Yin_C_G0917_v23.md#roots) | Signs, signature, degrees, measure, valuation and initial coefficients. |
| [Finding](#finding) | [Power identity](../../claims/Yin_C_G0917_v23.md#costs) | (14) and clearing only. |
| [Finding](#finding) | [Log approximation](../../claims/Yin_C_G0917_v23.md#integral) | (18)–(20), signed mean and absolute error. |
| [Finding](#finding) | [Corrections](../../claims/Yin_C_G0917_v23.md#targets) | (21)–(22), multiplicities and direction of the quotient. |
| [Finding](#finding) | [Simultaneous choice](../../claims/Yin_C_G0917_v23.md#limits) | Degree threshold and order of choices. |
| [Finding](#finding) | [Prefix](../../claims/Yin_C_G0917_v23.md#residues) | Local squaring and full-power agreement only. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel, mass and harmonic reproduction. |
| [Finding](#finding) | [Hen02](../literature/Hen02/Yin_U001.md#minima) | Successive minima in the span, Theorem 1.3 and cube constant. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2, strict bound and height normalization. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure against probability arclength. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered means of linear factors with possible boundary zeros. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Prime count at each fixed auxiliary modulus. |
