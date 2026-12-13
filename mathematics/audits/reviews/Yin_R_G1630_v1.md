---
author: Yin
---

# Independent review of the two Taylor blocks across a signed radial slit

<a id="finding"></a>
## Whole-proof finding on C858 v23

I completed this review for Sheng Yin at 2026-12-13T04:11 UTC.
I checked [C858 v23](../../claims/Yin_C_G0858_v23.md#statement), lines 1–436, SHA-256 `9FEB701C16AAE7296585C092EBBBFEBEFCD91FBE7B36318A4DBEF86B8BF23149`.
The [v22 input](../../claims/Yin_C_G0858_v22.md#statement) I inspected was lines 1–287, SHA-256 `B6D6F332F8ADCAFAFF5F0FDF003C51AF2497B9E1C93BF4292BFFDD026EF75881`.
I worked as a separate reviewing agent outside proof development and repair, with the fixed assignment, local rules and mathematical inputs, without proposer discussion.
I formed my findings from the proofs and their required premises before consulting the earlier dependency findings identified below.

**I recommend a proved assessment of v23 at its stated scope.**
I found no mathematical gap in (2)–(6d), the four limiting assertions for both germs or the varying configuration.
I checked the required part of v22 directly, including the unrestricted single depth in (6d).
The decision prerequisites are recorded below.
This review makes no adoption or Task decision.

### Which two-sheet estimate is available

The monomial basis is orthonormal for probability arclength.
Multiplication in the quotient by \(z^N\) preserves products and inverses of units, and the triangular determinant is \(f(0)^N\).
The row Gram determinant in v21 and v22 at \(b=2\) equals the column Gram determinant of v23 by singular values.
A lower bound for all the blocks at a larger order would give no such lower bound on retaining just two.

In v22 take root order two, \(F_-=\varnothing\) and \(F_+=\{e^h,e^\ell\}\) for \(\ell>0\), omitting the second point for \(\ell=0\).
When both points are present their depths are distinct.
The positive germ is exactly \(v\), and \(M_+=h+\ell\).
I also checked the single point for arbitrary \(h>0\).
There is no use of a pole branch of the cyclic cover in this substitution.

For these data the reflected equation has \(2r\) distinct simple branch values with \(r=1,2\), unbranched fibers at zero and infinity, and a connected disk cover by a branch circuit.
The two coordinates have unit modulus on the boundary, fixed by reflection.
The lifted triangulation has Euler characteristic \(4-2r\), hence first real Betti number \(2r-2\) by connectedness and orientation.
The forms \(t^j w\,dt/A\) of v22 have order zero at either type of branch and \(r-2-j\) at infinity.
Their real period map is injective by constancy of a global harmonic real primitive on the compact surface, and the real dimensions agree, including the empty basis.
The bracket in the displayed differential in v22 is two at the chosen lift over zero and zero at the other, with the same selection over infinity by \(w_\infty\).
Thus the residues are \(-1,+1\), with no other poles.
Small puncture loops contribute purely imaginary periods.
After correcting real periods, the reflected sum of the real primitive is harmonic on the compact surface and constant.
Subtracting half this constant gives zero boundary values, and the minimum principle and removability give positivity and uniqueness.
The **sum** of the two unit-pole Green functions is \(-\log|t|\).
In the coordinate \(t\) the regular part at \(P\) is \(-C_2\), and \(G(P,A_*)=-\tfrac12\log|a_*|\) at a branch over \(a_*\) since \(\phi_{a_*}\circ t\) vanishes twice there.

For the \(k\)-th row distance \(r_k\) the identity block guarantees independence.
The row norm on the common kernel of earlier rows is the distance by Hermitian duality.
The squared modulus of a local representative \(u(s^2)+s d(s^2)\) has fiber sum \(2(|u(x)|^2+|x||d(x)|^2)\) for \(x=s^2\).
This gives continuity and the submean inequality at ramification.
On the boundary the opposite values of \(w\) cancel cross terms, giving twice the sum of the two squared coefficient norms after integration.
Vanishing of the earlier jets cancels the pole in the upper weight, leaving \(e^{-2kC_2}\) times the squared coefficient at \(P\).
Hence \(r_k\le\sqrt2 e^{kC_2}\).

For the dual row combination, \(Q_0=H\) and \(Q_1=[Hw]_{\le0}\) retain precisely the entries at columns \(0,\ldots,k\) in reverse Laurent powers.
All later columns vanish.
Consequently \(Q_0+Q_1/w\) equals \(2H+O(t)\) at \(P\) and \(O(t)\) at the opposite lift, including \(k=0\).
Keeping the constant term is essential for the latter zero.
The three weights cancel the pole of order \(k\), divide out that zero and cancel at most a simple pole at each positive branch.
At \(P\) the resulting value is \(4e^{2(k+1)C_2-M_+}\), bounded above by twice the squared norm of the row combination.
Taking the infimum gives \(r_k\ge\sqrt2 e^{(k+1)C_2-M_+/2}\).
Gram–Schmidt therefore gives the extra \(NC_2\) in the lower bound of v22 (1).
All these comparisons are at fixed data with constants independent of branch separation.

### Identifying the capacity

I checked [v21 (1)](../../claims/Yin_C_G0858_v21.md#green-constant) in the same coordinate, including the comparison with arbitrary disk competitors.
With regular part \(c_0=-C_2\), the difference of the two Green functions is odd and has expansion \(\log|z|+2c_0+O(1/|z|)\) at the positive lift, \(z=1/t\).
Its absolute value descends, vanishes at ramification and extends by zero over the disk.
The positive sheet on the complement of the zero set gives the required even winding after subtracting the disk index for each denominator.
For regular level \(s>0\) the outer flux is \(2\pi\), and Green's identity gives constant log-distance potential \(s-2c_0\) for the normalized level measure on the sublevel compact set.
Smooth compact levels give mass \(O_s(\delta)\) in disks of radius \(\delta\), sufficient for continuity and finite energy.
Decreasing the levels gives log capacity \(-2c_0\).

For a thickened competitor the log-distance equilibrium potential minus log capacity is nonnegative by [C855 v7 (5)](../../claims/Yin_C_G0855_v7.md#energy) with kernel reversed.
It vanishes inside by area tests and the submean inequality, and on the frontier by the interior disk of fixed positive area fraction at each small scale and upper semicontinuity.
The exterior sheets split by parity.
The two opposite lifts above a positive regular level extend continuously by zero off their regions after subtracting the level before applying the signs.
With \(l_\epsilon\) the thickened log capacity, the Dirichlet integral of the difference from the odd Green function tends to \(4\pi(2c_0+l_\epsilon+s)\) as the two pole disks shrink.
The mixed term puts the normal derivative on the odd function, so there is no contribution on the level edges.
Taking the level to zero and then the thickening to zero proves the converse inequality.
Both compact limits follow from fixed-size Vandermonde maxima on nested compact sets and then the infimum over sizes.

For [C855 v8 (3)](../../claims/Yin_C_G0855_v8.md#radial), the projected argument only uses exterior points and parity.
After filling bounded holes, a missed circle between the two prescribed radii would have exactly one exterior point farther out.
For one point the inner radius is one.
The segment itself pairs the indices, including the disk index in the one-point case.
In the reverse comparison the exterior equilibrium mass on the segment can be placed at the same radii of the filling by the least-angle selection.
Distances increase weakly and the swept density is bounded by the original density at \(1\), at most one by lower semicontinuity and the circle measure identity.
This covers contact with the disk.
The single-source correction in [v7 (10)](../../claims/Yin_C_G0855_v7.md#disk) is \(-\log|w|\), which cancels against the mass-zero difference.
The Green energy decreases weakly at fixed radii, while the cross term with circle measure remains \(-2L(h,\ell)\).
The transported probability thus has energy at most \(-L(h,\ell)\).
This proves the one-ray equality without an arithmetic hypothesis, and gives \(2C_2=L(h,\ell)\).

For the kernel \(\log(1/|z-w|)\), the Joukowski identity adds \(+L(h,\ell)\) to the sum of the equilibrium potentials evaluated at \(z,1/z\).
Both lifts of the real equilibrium used in v8 have finite energy by the factor-two Lipschitz bound and bounded denominators in inversion.
The mutual test on the real image uses the general v7 (5), since the image contains \([-2,2]\).
Closing gaps gives a total length \(4+2(\cosh h-\cosh\ell)\), and reopening them can only increase distances for the arcsine trial measure.
For \(\ell=0\) the image is one interval, giving [SC1](../../claims/Yin_C_G0855_v2.md#a-disk-and-one-radial-slit) with log capacity \(2\log\cosh(h/2)\) for every \(h>0\).
No simply connected exterior formula is needed for the detached segment.
At the separately specified cancellation \(\ell=h\), an isolated point has zero mass for every finite-energy probability, and \(T_N(1)=I\) gives zero excess.

### The four jumps and the comparison matrices

Beyond its zero on the real radius, each nonconstant factor has upper and lower bank arguments \(-\pi,+\pi\), since the real Möbius map reverses half-planes.
On \(c<x<1\) the quotient phases cancel and both square-root product phases give multiplier \(-1\).
The radicands there are regular and nonzero, so the continuations agree locally.
On \(a<x<c\) only the first factor contributes a phase.
Writing \(A=|\phi_a(x)|,\ B=|\phi_c(x)|\) and \(\gamma=\sin(\pi/b)\), the upper minus lower jumps divided by \(2\pi i\), in the order \(w,1/w,v,1/v\), are
\[
  \frac1\pi\left(-\gamma(A/B)^\alpha,\ \gamma(B/A)^\alpha,\ -(AB)^{1/2},\ (AB)^{-1/2}\right).
\]
Here \(B=1\) for the single branch.
On the deleted slit the upper bank runs from \(a\) to \(c\), so these terms add to the outer Fourier integral.
At fixed data the small endpoint arcs cost \(O(\sqrt\eta)\) at worst.
For \(c=1\) the circle limit uses bounded branches in the two sides of a collar and an integrable cut, with no uniform collar required.
The inner contour gives zero for \(n<0\) by regularity, and the Taylor coefficient otherwise.
Row reversal sets \(n=N-1-i-j\), giving exactly \(x^{i+j-N}\) even at the triangular zeros.

The boundary symbol has unit modulus almost everywhere, so multiplication is unitary and both the compression and its row reversal have norm at most one.
Integration against \(x^{-N}\left|\sum_j u_jx^j\right|^2\) gives positivity and transfers the scalar bounds on both \((A/B)^{\pm\alpha}\) to (4), since \(A,B\in(0,1]\) and \(\alpha\le1/2\).
Conjugation symmetry makes the means real, and the inverse boundary functions have the conjugate means.
Subtracting the two constant terms therefore gives total paired mass \(2\sinh d_f\) in \(d\nu/x\), with \(d_w=(h-\ell)/b,\ d_v=(h+\ell)/2\).
Pairing the exponents in the diagonal sum shows it increases weakly from \(N\) to \(\sinh R/\sinh h\).
Convexity gives (5) for both signs, and \(2\sinh R\) suffices for both comparison matrices.

For \(R<1\) the last trace bound is at most \(3R\).
For \(R\ge1\) set \(m=\lceil8R\rceil\le9R\).
If \(m\ge N\), the clipped sum is at most \(N\le9R\).
Otherwise the polynomial vectors have rank \(m\) by evaluation at distinct integers.
The real Taylor remainder at \(js\) is at most \(R^m/m!\), and \(m!\ge(m/e)^m\).
In the trace outside this span, \(x^{1-N}\le e^R\) and the mass is at most \(3h\).
The resulting bound is \(3R e^R(e/8)^{16R}\le R\) since \(\log3+(17-16\log8)R<0\).
The trace inside the span is at most the sum of the top \(m\) eigenvalues by weights in \([0,1]\) of sum \(m\).
Thus the eigenvalue tail has sum at most \(R\), proving the full clipped bound \(10R\) separately for each of the four matrices.

### Losses in the graph volume

The intersection of the last \(N-j+1\) right singular directions of one matrix with the first \(j\) of the perturbed one gives the upper perturbation bound, and exchange gives the lower bound.
This applies to either sign of \(K_f\) after reversal, giving \(|s_j-\lambda_j|\le1\).
For \(\lambda_j\le1\) use \(\log(1+\lambda_j)\le\lambda_j\).
For \(\lambda_j>1\) clipping both arguments below at one bounds their ratio in either direction by two.
This proves both pointwise estimates preceding (6a), hence the \(10R\) error for \(\Lambda\).

For \(u=|\log s|\), the scalar loss from \(\log^+s\) to the normalized graph logarithm is \(\tfrac12\log(2/(1+e^{-2u}))\le\tfrac12\min(1,u)\) by the arithmetic-geometric mean inequality and \(\log2<1\).
The inverse section has reciprocal singular values in reverse order.
Summing the positive and negative clipped logarithms thus costs at most \((10R+10R)/2\) in this loss.
This proves the \(20R\) error for \(D_N\), and the determinant gives (6b) exactly.

The row bounds above give
\[
 E_N+NC_2-N(h+\ell)/2\le D_N(v)\le E_N,\qquad
 E_N+NC_2\le D_N(1/v)\le E_N+N(h+\ell)/2.
\]
Only the eigenvalues of \(K_v\) above one can lose anything on multiplication by \(\gamma\).
Their number is at most \(10R\), and each loses at most \(-\log\gamma\le\log b\) by sine concavity.
Positive order implies ordered eigenvalue comparison by the same dimension argument for quadratic forms.
Applying (4) and (6a) therefore gives the two \(21R\) allowances for \(\Lambda(K_f)\) with the extra \(10R\log b\) only below.
The final transfer gives \(41R\) for \(D_N\) and even \(31R\) for \(\Lambda(T_N(f))\), with the same lower loss.
This includes \(N=1\), \(b=2\) and arbitrarily close distinct endpoints.

### The three quadratic-scale tests

For \(h\le1\), \(y=(\cosh h-\cosh\ell)/2\) lies in \([0,1]\) and is at least \((h^2-\ell^2)/4\).
Using \(\log(1+y)\ge y/2\), inclusion in the attached slit and \(\tanh t\le t\) gives the two bounds \((h^2-\ell^2)/8\) and \(h^2/4\) for \(L\).
Thus for either prescribed ratio and \(N\ge2\), \(3R^2/256\le E_N\le R^2/16\).
Since \(N\ge R\), (2) proves part 1, including varying orders.
For example \(h=1,\ \ell=0,\ b=N\to\infty\) contradicts either proposed decaying coefficient with a remainder \(o(E_N)\).

In part 2 the chosen \(m=\lfloor\varepsilon N/2\rfloor\) is eventually at least two.
The shorter slit lies inside the original one.
On it \((A/B)^\alpha\ge\sqrt A\ge\sqrt{A|\phi_{c'}|}\), and the gain from the different section lengths after paying for \(\gamma\) is at least \(2\exp((\varepsilon/4+\varepsilon^2/8)R)\).
Integrating the common rank-one forms gives positive order on the principal block, whose ordered eigenvalues are bounded by those of the full matrix.
The two graph comparisons and the shorter two-sheet bound cost \(20R+21mh\).
Since \(m\ge\varepsilon N/4,\ m-1\ge m/2\) eventually and \(h^2-(\ell')^2\ge\varepsilon h^2/4\), the lower bound \(\varepsilon^3R^2/4096-41R\) follows.
The inverse gains \(N(h-\ell)/b\).

In part 3, (5) bounds the largest eigenvalue by \(e^R/b\).
At most \(10R\) exceed one, giving the asserted \(10R(R-\log b)_++20R\) upper bound.
Independently, \(\log^+s_j\le\lambda_j\) gives the trace upper bound, and \((1+s_j^2)/2\ge s_j\) gives the determinant lower bound \(-N(h-\ell)/(2b)\).
These squeeze the normalized excess in the first regime and the absolute excess when \(e^R/b\to0\), since then \(R/b\to0\).
Equation (6b) preserves both conclusions.
The two fixed ratios ensure the quadratic lower scale in parts 1 and 2, which the estimates need not supply as \(\ell/h\to1\).

### Uniformity at bounded transition parameter

Let \(R\to\infty\) with \(0<\tau\le T\), allowing \(\tau\to0\) and either endpoint ratio at each length.
Since \(R\le N\sinh h\le2R\), \(b\ge e^R/(4TR)\).
Writing \(x=e^{-s}\) converts \(d\nu/x\) to the positive density in \(ds\) with the endpoints exchanged.
The two absolute Möbius factors are \(\sinh((h-s)/2)/\sinh((h+s)/2)\) and \(\sinh((s-\ell)/2)/\sinh((s+\ell)/2)\), the latter one for \(\ell=0\).
The diagonal sum supplies the remaining factor of \(d\eta\).

Up to \(3h/4\) the trace mass is bounded by \(2\sinh((h-\ell)/b)\sinh(3R/4)/\sinh(3h/4)\).
After division by \(\tau\) this is \(O(R e^{-R/4})\), including the possible singularity at the shallower endpoint.
On the other interval \(s-\ell\ge h/4\) and the quotient of the Möbius moduli is between fixed positive multiples of \((h-s)/h\).
For \(y=N(h-s)\) division by \(\tau\) cancels the Jacobian and leaves exactly the density in lines 321–327.
For each fixed \(y>0\) the log of the quotient is \(\log(y/R)+O(1)\), negligible after division by \(b\).
Also \(\sinh h/\sinh s=1+O(y/R)\) there by the mean value theorem, uniformly down to \(h=0\) as a limit.
Extending by zero beyond \(R/4\) gives domination by \(Ce^{-y}\) and pointwise convergence to \(e^{-y}\).
This works along every admissible sequence, so the mass is uniformly \(\tau(1+o(1))\).

On the latter interval \(\|y_s\|^2=(1-e^{-2Ns})/(1-e^{-2s})\gg1/h\), and \(\sum_{j\ge0}j^2e^{-2js}=u(1+u)/(1-u)^3\) for \(u=e^{-2s}\).
Normalization thus gives \(\|p'_s\|\ll1/h\).
The trace norm of a rank-one map is the product of its vector norms.
Splitting the projection difference gives \(O(y/R)\), costing \(O(\tau/R)\) by the first moment of the majorant.
The interval below \(3h/4\) contributes at most twice its mass in this comparison.
Together with the scalar mass error this proves \(\|K_w-\tau pp^*\|_1=o(\tau)\), \(p=p_h\).
For a singular decomposition \(D=V\Sigma W^*\), the unitary \(WV^*\) attains \(\sup_{Q\ {\rm unitary}}|\operatorname{tr}(QD)|=\operatorname{tr}\Sigma\) since all diagonal entries of \(W^*QV\) have modulus at most one.
Taking this supremum after integration proves the trace norm inequality.

Reversal gives \(M=U_w-\tau q p^*\), \(q=S_Np\).
The shear on the graph columns is unitarily equivalent to the direct sum of shears with entries \(s_j(E)\).
Each pair of singular values is reciprocal, with larger value \(\sqrt{1+s_j(E)^2/4}+s_j(E)/2\) by trace and determinant of its Gram matrix.
The product of the largest \(N\) thus costs at most \(\|E\|_1/2\) in the logarithm, also for the inverse.
The resulting error is \(o(1)\) without a factor \(N\).

On the circle \(\phi_a(z)=-z\,\overline{(1-az)}/(1-az)\).
For \(c<1\), \(|1-D|=|a-cD|\) gives the claimed center and radius of the image circle, which lies in the open right half-plane.
Hence its maximum absolute argument is \(\arcsin((c-a)/(1-ac))\).
Continuation from \(-1\) fixes the argument of the quotient as \(-2\arg D\).
For \(c=1\) the two half-planes give absolute argument at most \(\pi\).
The boundary chord lengths and compression prove both bounds in (6c) without a transition hypothesis.

With \(U=U_w\), the sign of the constant term gives \(\operatorname{Re}\widehat g_w(0)\ge w(0)\).
Expanding \(\|I-U\|_{\mathrm{HS}}^2\ge0\) therefore bounds \(N-\operatorname{tr}(U^*U)\) between zero and \(2R/b=o(1)\).
For each squared singular value \(d\in[0,1]\), \(-\log((1+d)/2)\le1-d\).
This controls the whole baseline determinant even for \(N\) arbitrarily large relative to \(b\).

Finally the geometric sum gives \(p^*q=Na^{N-1}(1-a^2)/(1-a^{2N})=N\sinh h/\sinh R=o(1)\).
Equation (6c) gives \(U=I+o(1)\) in norm, hence \(H=I/\sqrt2+o(1)\).
Conjugating by \(H\) divides the squared graph volumes and leaves the stated rank-two update with vectors \(Hp,HU^*q\).
Their Gram matrix tends to \(I_2/2\), so orthonormalization is uniformly stable.
The determinant on their span is \(1+\tau^2/2-\tau^2/4+o(1)\) uniformly on bounded intervals, and the complementary determinant is one.
Taking half the logarithm is stable since the leading determinant is at least one.
The inverse shift is at most \(R/b=o(1)\).
This proves part 4 with an absolute error, without a relative assertion at vanishing \(\tau\) or an extension to unbounded \(\tau\).

### Products and changing configurations

For \(\rho e^{i\theta}\) the normalized factor equals \(\phi_\rho(e^{-i\theta}z)\), giving diagonal unitary conjugation including for the inverse germ.
Finite products pass to products modulo \(z^N\).
The determinant gives the signed lower bound of (6d), and the scalar graph inequality gives its middle bound.
Maximizing the log exterior norm over orders including zero gives \(\Lambda\) and hence product subadditivity.
For depth \(h>1\) the fixed-data contour and positive comparisons persist for a single point.
Using \(N\) for each clipped sum gives losses at most \(N\) and \(2N\) in (6a).
Thus \(\Lambda(T_N(f))\le D_N(1/v)+3N\le E_N+Nh/2+3N\le E_N+41Nh\) for either sign.
This checks the unrestricted depth, with no small-depth trace estimate used there.
Summation proves (6d) with repetitions, cancellations and the empty product allowed.

For the \(q\)-th roots of \(a\), multiplying the normalized factors gives \((a-z^q)/(1-az^q)\) by the roots of unity product.
The same applies to \(c<1\), and the positive germs fix the root phases.
When \(\ell=h/2\) and \(q\) is odd, doubling the angular indices permutes them and squaring the negative exterior radii gives the positive radii.
The residue subspaces are orthogonal and reduce the section, with the block of length \(n_j\) on each.
Their graph logarithms and the subtracted baselines add, with zero for empty blocks.
Writing \(N=qk+r,\ 0\le r<q\), one gets \(\sum n_j^2=N^2/q+r(1-r/q)\) even for \(q>N\).
The relative errors against \(N^2L/(4q)\) for the stated ratios are bounded by a constant times
\[
  (q/N)^2+q/N+(q/R)(1+\log b).
\]
They vanish under the two stated hypotheses.
For instance odd \(q\to\infty,\ N=q^2,\ h=1,\ \ell=1/2,\ b=q\) realizes increasing numbers of distinct branches and increasing orders.
These are exterior examples only.
The two dyadic powers of the unique exterior Salem conjugate give depths in ratio \(2:1\), with both assignments of signs covered.
There is no assertion of an integral Taylor root, a specified square minor, a relative asymptotic for every collection in (6d), or [completion of G0001](../../tasks/Yin_T_G0001_v1.md#contract).

### Source completeness and decision scope

I checked the following at statement and applicability depth, without a whole-proof audit of the external works.

- [Sha23, §6.4, Theorems 6.22–6.23, pp. 46–47](../../literature/pdf/Sha23.pdf#page=46) supplies contour cancellation on simple pieces of the excised region.
  Extra dividing edges cancel in pairs, with the bank and endpoint limits justified above.
  The [two intervals of C855 v7](../../claims/Yin_C_G0855_v7.md#intervals) are a comparison only.
  [Tao10c, Theorem 17](https://terrytao.wordpress.com/2010/09/25/245a-notes-3-integration-on-abstract-measure-spaces-and-the-convergence-theorems/) applies both to the fixed-data boundary limit and to the extended normalized densities on the positive half-line with the majorants above.
- In Tropp's Winter 2022 notes I checked [Problem 4, parts 1 and 3, pp. 187–188](https://tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=201) for the Ky Fan bound and Hermitian dilation, [Project 2, Theorem 2.2, p. 218](https://tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=231) for principal compression after reversing the increasing order, and [Propositions 2.34(1) and 2.36, p. 18](https://tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=31) for exterior composition and singular products.
  [Corollary 9.9, p. 76](https://www.tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=89) matches positive order and gives the singular perturbation bound on dilations by comparison with the two scalar shifts \(\pm\|E\|I\).
  [Example 6.30, p. 52](https://www.tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=65) gives the trace and operator norm dual pair.
  These identify the matrix facts checked directly or in [C917 v86](../../claims/Yin_C_G0917_v86.md#outer).
- [Dim19, §3, pp. 12–13](../../literature/pdf/Dim19.pdf#page=12) confirms transfinite diameter, capacity and the interval normalization.
  I accept the standard inputs at these scopes and reuse the source checks in [R1619](Yin_R_G1619_v1.md#source-completeness-and-limits-of-reliance) for the topology, Green conventions and equilibrium identities and [R1533](Yin_R_G1533_v1.md#finding) for the sweep, projection and real-image comparisons.
  The averaged Green identity flagged in Sta75 is unused.

After my own checks I compared [R1086 v1](Yin_R_G1086_v1.md#raw-p2-whole), [R1530](Yin_R_G1530_v1.md#finding), [R1533](Yin_R_G1533_v1.md#finding) and [R1619](Yin_R_G1619_v1.md#finding) at the capacity interfaces above, and [R1624](Yin_R_G1624_v1.md#finding) and [R1626](Yin_R_G1626_v1.md#finding) at the singular-value and exterior-power passages.
Their relevant findings and bindings agree.
The separate [R1629 finding](Yin_R_G1629_v1.md#finding) became available after my initial conclusions and covers the same v22 hash, including both row bounds and the two-sheet identification.
My v22 coverage is limited to the uses specified here.
I found no outstanding source issue affecting v23.

Neither inspected candidate contains an assessment decision.
For adoption, identify resolved proof support for the v22 specialization above, including the unrestricted single depth, with R1629 available for the full v22 decision.
The weaker lower estimate of v21 (2) alone would lose the baseline \(N\log2/2\), which need not be \(O(R)\).
To adopt v23 on this evidence, the responsible decision must select its actual statement, complete argument including the phase and product sections, applicable dependencies and this finding at the reviewed scope.
No substantive repair or additional mathematical premise is indicated.
This finding gives no review of a downstream application or proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C858 v23 statement](../../claims/Yin_C_G0858_v23.md#statement) | Entire fixed result, all quantifiers, (2) for both quantities and signs, four limits and the obstruction to a decaying coefficient. |
| [Finding](#finding) | [Slit data](../../claims/Yin_C_G0858_v23.md#slit) | Positive germs, endpoint conventions, capacity, normalization, dyadic ratio and cancellation. |
| [Finding](#finding) | [Relation to v22](../../claims/Yin_C_G0858_v23.md#origin) | Two-block versus all-character scope and comparison only. |
| [Finding](#finding) | [Coefficient contour](../../claims/Yin_C_G0858_v23.md#jump) | All four continuations, endpoint limits, negative indices, reversal, contraction and positive order in (3)–(4). |
| [Finding](#finding) | [Mass and spectrum](../../claims/Yin_C_G0858_v23.md#trace) | Constant terms, diagonal weights, (5), polynomial projection and (6) for the four matrices. |
| [Finding](#finding) | [Graph volumes](../../claims/Yin_C_G0858_v23.md#volumes) | Perturbation, compression, clipping, (6a)–(6b), two-sheet substitution and both constants in (2). |
| [Finding](#finding) | [Quadratic scales](../../claims/Yin_C_G0858_v23.md#limits) | Capacity inequalities, parts 1–3, shorter principal block, explicit lower constant, vanishing and inverse. |
| [Finding](#finding) | [Bounded transition](../../claims/Yin_C_G0858_v23.md#transition) | Full part 4 including normalized densities, uniform domination, trace norm approximation and graph shear. |
| [Finding](#finding) | [Boundary and determinant](../../claims/Yin_C_G0858_v23.md#phase) | Both bounds in (6c) at every length, deficit, overlap, determinant and uniform logarithmic limit. |
| [Finding](#finding) | [Changing configurations](../../claims/Yin_C_G0858_v23.md#products) | Entire (6d), all depths, rotations and signs, repeated and empty lists, substitution by powers, block sum and asymptotic. |
| [Finding](#finding) | [C858 v22 estimate](../../claims/Yin_C_G0858_v22.md#statement) | (1) for order two with one or two positive points as specified above, every length and arbitrary single depth. |
| [Finding](#finding) | [Disk factors](../../claims/Yin_C_G0858_v22.md#cover) | Complex normalization and chosen germs for both signs, with the cover used only for the positive comparison. |
| [Finding](#finding) | [Block convention](../../claims/Yin_C_G0858_v22.md#volume) | Identity and one nonconstant block at order two. |
| [Finding](#finding) | [Green construction](../../claims/Yin_C_G0858_v22.md#green) | Two-sheet topology, periods, residues, reflection, unit poles and branch weights. |
| [Finding](#finding) | [Fiber sum](../../claims/Yin_C_G0858_v22.md#mean) | Local cancellation, multiplicities and boundary means for two sheets. |
| [Finding](#finding) | [Row estimates](../../claims/Yin_C_G0858_v22.md#rows) | Gram distances, upper bound and product in the specialization. |
| [Finding](#finding) | [Dual rows](../../claims/Yin_C_G0858_v22.md#dual) | All combinations, constant Laurent term, zero at the other lift and lower error. |
| [Finding](#finding) | [Two sheets](../../claims/Yin_C_G0858_v22.md#specializations) | Identification with v21 for the all-positive data only. |
| [Finding](#finding) | [C858 v21 disk problem](../../claims/Yin_C_G0858_v21.md#statement) | Competitor class and parity for the distinct exterior set. |
| [Finding](#finding) | [Taylor sections](../../claims/Yin_C_G0858_v21.md#coefficient-volume) | Quotient product, metric and equality of row and column determinants. |
| [Finding](#finding) | [Green constant](../../claims/Yin_C_G0858_v21.md#green-constant) | Regular term in the base coordinate and (1). |
| [Finding](#finding) | [Green poles](../../claims/Yin_C_G0858_v21.md#existence) | Existence, uniqueness, symmetry and (3) at the two lifts. |
| [Finding](#finding) | [Extremal compact set](../../claims/Yin_C_G0858_v21.md#capacity) | Odd descent and exterior winding. |
| [Finding](#finding) | [Level sets](../../claims/Yin_C_G0858_v21.md#levels) | Flux, energy, potential and compact limit in (4). |
| [Finding](#finding) | [All competitors](../../claims/Yin_C_G0858_v21.md#comparison) | Thickening, signed lifts, Dirichlet comparison and limits. |
| [Finding](#finding) | [C855 v8 estimate](../../claims/Yin_C_G0855_v8.md#statement) | Only the exterior disk problem and (3) for one ray, with zero padding for a singleton. |
| [Finding](#finding) | [Circle sweep](../../claims/Yin_C_G0855_v8.md#disk) | Interior potential, moments and domination. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0855_v8.md#radial) | Parity, selection, contact, energy and ray equality without arithmetic data. |
| [Finding](#finding) | [Real image](../../claims/Yin_C_G0855_v8.md#real) | Joukowski transform, mutual tests and length bound. |
| [Finding](#finding) | [C855 v7 equilibrium](../../claims/Yin_C_G0855_v7.md#energy) | General (5), signs, finite-energy probabilities and atomlessness. |
| [Finding](#finding) | [Single sweep](../../claims/Yin_C_G0855_v7.md#disk) | Poisson potential and (10) at each exterior point. |
| [Finding](#finding) | [C855 v6 continuity](../../claims/Yin_C_G0855_v6.md#continuity-for-this-decreasing-compact-sequence) | AC4 and capacity continuity for nested compacts. |
| [Finding](#finding) | [C855 v2 convention](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | Capacity and transfinite diameter. |
| [Finding](#finding) | [Attached slit](../../claims/Yin_C_G0855_v2.md#a-disk-and-one-radial-slit) | SC1 at unit radius for all positive depths. |
| [Finding](#finding) | [C917 v85 convention](../../claims/Yin_C_G0917_v85.md#singular-sums) | Definition of the clipped logarithmic sum. |
| [Finding](#finding) | [Singular directions](../../claims/Yin_C_G0917_v85.md#volume) | Subspace intersection and compression comparison only. |
| [Finding](#finding) | [C917 v86 exterior powers](../../claims/Yin_C_G0917_v86.md#outer) | Lines 131–136 for arbitrary square matrices, exterior norm, subadditivity and truncated multiplication. |
