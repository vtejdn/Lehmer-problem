---
author: Yin
---

# Independent review of the sparse complex equation and the Mahler gap

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of [C0917 v100](../../claims/Yin_C_G0917_v100.md#statement) for (1)–(6) and the stated consequences within their hypotheses.**
I found no mathematical gap, incorrect quantitative dependence or unresolved necessary premise.
The first discrepancy estimate (3) is uniform in the order and in \(V\).
The global estimate (2) requires the bounds on \(M,V/N\) and retains the displayed dependence on \(b\).
The gap in (1) is restricted to the specified polynomial class.

I made this finding at 2026-12-13T06:15 UTC as a separate Codex reviewer for Sheng Yin, the human record author.
I took no part in development or repair and received no proposer discussion or defense.
I examined the fixed statement and proof, reconstructed the necessary dependency arguments and formed my findings before consulting earlier project review conclusions.
I checked the required parts of v99 independently of its assessment and of [R1660](Yin_R_G1660_v1.md#finding).
This is a mathematical review without proof-assistant verification, adoption or a Task decision.

| Working input | Extent identified by the digest | SHA-256 |
| --- | --- | --- |
| [C0917 v100](../../claims/Yin_C_G0917_v100.md#statement) | Entire candidate, lines 1–268, 16,628 bytes | 61A51607F533B0253AC8D6D1B11E51579CF57007D122DA2B3FD40F3CF7FC81E5 |
| [C0917 v99](../../claims/Yin_C_G0917_v99.md#statement) | Mathematical text through line 770, 45,015 bytes | 5CB74C0D5434E8EDFAB84B9F0D1C52C2B45F238BCAFF045DFF4A6A0825B39022 |

The [v99 decision](../../claims/Yin_C_G0917_v99.md#decision-arbitrary-extreme-coefficients) appeared during this inspection.
I verified that the original 45,015 bytes remain an identical prefix.
My v99 finding covers the proof of (1) through line 684, including the independent hypotheses and proof of (11), at the uses below.
Its later applications supply no premise for v100.

### Normalizations and first discrepancy (lines 10–83)

The measure is total logarithmic Mahler measure with natural logs and probability arclength.
Since \(X(0)=Y(0)=1\), the choice \(G(0)=1\) specifies a unique germ with \(G^b=X/Y\).
The raw quantities are \(M=m(X)+m(Y)\), \(V=(\deg X+\deg Y)/b\) and \(T=b^{-1}\int|\log|X/Y||\,d\nu\).
Common factors may be kept.
All boundary logarithms are integrable by linear factorization, even with circle zeros.
The finite problem requires \(X,Y\) to be integral polynomials and the Taylor coefficients of \(G\) to be integral only below \(N\).
Its hypothesis on \(H\) includes a nonzero polynomial \(H(0,w)\), and \(H(0,1)=0\) follows since \(N\ge1\).
Thus the case \(S=1\) is vacuous for the two main assertions.
Neither extreme coefficient needs to be invertible at zero.

For (3) let the original order be \(n_0\) and the common \(z\)-power be \(z^h\).
Then \(h\le n_0\), the new order is \(n=n_0-h\) and the coefficient \(a\) is unchanged.
The available integrality through \(n_0\) suffices through \(n\).
At \(n=0\) one has \(|a|\le\ell(Q)\), and \(\ell(Q)\ge1\).
At \(n>0\) discarding higher terms preserves every rotated coefficient through \(n\), since all the rotated germs are units.
The reduced specialization is nonzero and has 1 as a root.

Only the at most \(r\) distinct roots of that specialization among the \(b\)-th roots of unity can have positive order.
For each such rotation, if there is an earlier nonzero coefficient, it survives every correction.
Otherwise only the negative of its degree-\(n\) coefficient can be forbidden, including zero for contact beyond \(n\) or an exact solution.
One of \(1,\ldots,r+1\) therefore works simultaneously.
The order at 1 is exactly \(n\) with coefficient \(a+c\ne0\).
For \(b=1\), zero also works.
The length bound \(L=\ell(Q)+r+1\) uses the original length and costs only \(O_r(1)\) beyond \(\log\ell(Q)\) in the logarithm.
Dividing \(P_1\) by its common \(w\)-power for the domain leaves the order at 1 unchanged.
The resulting \(F\) has nonzero extreme polynomials, \(1\le k=\deg_w F\le r\), \(\deg_z F\le n\) and at most \(S+1\) terms.
The later product uses \(P_1\) itself.

### The circle of radius \(\lambda=e^{-1/n}\) (lines 85–107)

I checked [v86's reflection](../../claims/Yin_C_G0917_v86.md#reflection) before cancellation.
For either input \(A\), the normalized Blaschke product \(D_A\) has \(|D_A|\le1\) in the disk and \(D_A(0)=e^{-m(A)}\).
The reflected quotient has a holomorphic logarithm after taking its positive-at-zero root.
Its real part is the Poisson extension of \(u=b^{-1}\log|X/Y|\) on the circle.
For a unit base \(\beta\), the bounds \(\sqrt t\,|1-\beta z|\le |1-t\beta z|\le2\) on the circle for \(1/2\le t<1\) give integrable domination of the logarithms as \(t\uparrow1\).
This verifies the boundary case of [v86](../../claims/Yin_C_G0917_v86.md#outer), also for reciprocal factors.

The Euler derivative commutes with the dilation.
The analytic Poisson kernel has Euler derivative \(2z\zeta/(\zeta-z)^2\).
Differentiation on compact subdisks and integration of its absolute value on the smaller circle give an upper bound
\[
  \frac{2\lambda T}{1-\lambda^2}=\frac{T}{\sinh(1/n)}\le nT
\]
for the mean absolute value of the reflected derivative.
The logarithmic derivatives of \(D_X,D_Y\) enter with opposite signs and multiplier \(1/b\).
The Cauchy circle of radius \((1-\lambda)/2\) is strictly inside the disk.
For either \(D=D_A\) the resulting bound is
\[
 \left|\frac{\partial_z D}{D}\right|
 \le\frac{2\lambda}{(1-\lambda)|D|}\le\frac{2n}{|D|}
 \quad (|z|=\lambda),
\]
almost everywhere, since \(e^{1/n}-1\ge1/n\).
Centered Jensen at radius \(\lambda\) gives \(\int-\log|D(\lambda z)|\,d\nu\le m(A)\), including zeros on this circle.
Bounding the sum by three times the largest modulus and using concavity on the reflected term gives, for example,
\[
 \int\log^+|R_\lambda/n|\,d\nu\le\log 12+M+\log(1+T).
\]
A zero \(x\) of an original entry with \(|x|<\lambda\) now has depth \(\log(\lambda/|x|)\le\log(1/|x|)\).
Even counting both original lists with multiplicities costs at most \(M\).
The logarithmic derivative has at most simple poles there, regardless of residues or cancellations.
In particular (4) has no degree cost.

### The resultant and the two uses of the majorant (lines 109–165)

I checked [v99 (2)–(6)](../../claims/Yin_C_G0917_v99.md#resultant) with general scale \(m\ge1\) and \(w\)-degree \(k\).
For its own theorem \(m=N\), discarding terms above \(N\) and dividing by a \(w\)-power preserve agreement modulo \(z^N\).
For the pivot \(m=n\) and the degree-\(n\) terms must be allowed.
In both cases the equation has \(z\)-degree at most \(m\).

In the two slots of size \(k\), division of the second block of shifted rows by the perturbed first entry leaves a triangular block of determinant \(A_k^k\) and the multiplication matrix modulo the first entry up to transposition.
At simple roots the multiplication matrix has determinant equal to the product of the evaluations, including when the second entry has smaller degree.
Taking the leading coefficient in \(v\) uses \(wF_w\) in every row of the second block.
Thus the denominator contains no \(1/m\).
At a full-degree specialization a generic constant perturbation avoids both zero and all multiple roots, so the first nonzero perturbation coefficient \(D_0\) of that denominator exists and is integral for the original integral equation.
Lengths in the two blocks are at most \(2L,(1+k)L\), using \(i/m\le1\) on every \(z^i\).
Consequently one can take
\[
 \Lambda=C_rL^{2k},\qquad C_r=(2r)![2(1+r)]^r,\qquad
 \deg_z D_0\le 2km .
\]
The same length bound holds for the numerator, of \(v\)-degree at most \(k\).

At a nonzero root of multiplicity \(q\), substitution \(\epsilon=\delta^q,\ w=h+\delta v\) yields \(q\) simple nonzero limiting values of \(v\).
Each derivative factor has order \(q-1\) in \(\delta\), giving order \(q-1\) in \(\epsilon\) for the group.
Off the zeros of the extremes and \(D_0\), the distinct count is therefore constant.
Disjoint root disks retain their counts with multiplicity and each contains just one distinct root.
The \((q-1)\)-st derivative has a simple root there, giving local analytic labels.
Factoring out \((w-h(z))^q\) shows that \(\partial_z F/F_w\) tends to \(-\partial_z h\) at the root.
The finite coefficientwise limit of the perturbed ratio rules out earlier numerator terms at generic \(z\), hence identically.
In particular I read lines 127–130 with the scale **inside every factor**, as fixed by v99 (4),
\[
 \mathcal E=\prod_{i=1}^k\frac{R-R_i}{m}
            =m^{-k}\prod_{i=1}^k(R-R_i).
\]
A single division by \(m\) after multiplication would lose a factor \(m^{k-1}\).

On \(z=t^{k!}\) the permutation of the distinct local labels around zero becomes trivial.
The polynomial root bound and its reversal give at most pole growth for the roots and inverses, so the lifted roots are meromorphic there.
For their orders \(v_i\) in \(z\), the \(R_i\) have values \(v_i\) on the cover at zero.
The circle mean of \(\log|F(z,w)|\) in \(w\) stays bounded above by \(\log L\) and below by \(\log\sum|A_j(z)|-k\log2\), using the linear factors and \(F(0,w)\not\equiv0\).
Thus \(\operatorname{ord}_0 A_k+\sum_i\min(v_i,0)=0\).
Negative orders cancel the leading coefficient order in \(F(z,G)\), and positive orders give no contact.
For order-zero roots a positive finite contact \(p/k!\) is preserved by the Euler logarithmic derivative of \(G/h_i\), whose first coefficient acquires the nonzero multiplier \(p/k!\).
The other differences are regular.
This proves order at least \(m\) for the product with all multiplicities, since the assumed contact of the equation is at least \(m\).
If the product vanishes identically its exponential majorant holds directly.

Write \(q_0=\operatorname{ord}_0D_0\).
For \(m=n\), write \(K=1+M+\log L+\log(1+T)\) as in v100.
The identity after dilation is
\[
 D_*(\lambda z)\mathcal E(\lambda z)
   =(\lambda z)^{-q_0}\mathcal N(\lambda z,R_\lambda/n).
\]
The left side retains the central order since \(D_*(0)\ne0\).
Its remaining poles have orders at most \(k\) at the indicated input zeros.
On the unit circle the cost of the extracted monomial in the logarithm is \(q_0/n\le2k\).
For a rational function the [v94 factor calculation](../../claims/Yin_C_G0917_v94.md#discrepancy) adds the interior pole Green functions and subtracts the zero Green functions from the Poisson extension of its boundary log modulus.
This follows one linear factor at a time, with the preceding domination for circle factors.
Keeping the central contribution \(-ns\) and dropping the other zero terms therefore gives (5) after the division by \(D_*(\lambda z)\).

The polynomial logarithms in \(U\) are nonnegative by their lengths and have center values bounded above by the logs of the respective numerators by integrality before dilation.
For \(h_j=\operatorname{ord}_0 A_j\), the normalized dilated coefficient is \(\lambda^{h_j}A_{j,*}(\lambda z)\).
The extra cost in v99 (10) is \(h_j/n\le1\), so the enlargement by \(k+1\) suffices.
All singularities are positive logarithmic ones away from zero, also at coincidences.
In particular the enlarged value satisfies
\[
 U_0\le 1+(k+1)+2\log\Lambda+2k+(k+1)\log L
       + k\big(\log12+2M+\log(1+T)\big)\ll_r K.
\]
No integrality of dilated coefficients is needed.

### Independent check of v99 (11) and the passage to (6)

Use scale \(m\), support bound \(s_0\) and \(U_0=U(0)\).
The proof after [v99 (10)](../../claims/Yin_C_G0917_v99.md#post-majorant) requires the product comparison, local labels off the listed points and zero, the coefficient controls and the stated analytic data.
For v100 the labels are \(y_i(\lambda z)\), with Euler derivatives \(R_i(\lambda z)\).
The rational \(R_\lambda\) is holomorphic off the excluded set and zero at zero.
The real function \(u_\lambda\) is single-valued harmonic there, vanishes at zero and satisfies \(|z||\nabla_{\rm plane}u_\lambda|=|R_\lambda|\) by local analytic logarithms.
Thus the holes require no global choice of a root.

* **Levels and cutoffs.**
  In any compact positive parameter band the levels \(U=as\) stay away from the circle, the center and the singularities.
  At a critical point of \(U/s\) the nonconstant harmonic difference \(U-as\) has leading homogeneous harmonic term of degree \(l\ge2\).
  Its gradient has size comparable to distance to the power \(l-1\), and dividing by \(s\) introduces only a higher order error after the leading scaling.
  Hence critical points are isolated and finite in this compact band.
  A regular sublevel \(D_a\) contains the entire large-\(s\) end, and a separate component would contradict the maximum principle for \(as-U\).
  The boundary is smooth with finitely many components and \(g_a=s-U/a\) decreases strictly outwards on all of them.
  In cylinder measure \(ds\,d\theta\) the cap at \(s=B\) contributes \(O((1+aB)e^{-B})\) when testing harmonic \(U\) against \(U-as\), for each fixed input.
  Integration of \(\partial_s(U-as)\) leaves just the cap integral of \(U-aB\).
  These give
  \[
    \int_{D_a}|\nabla U|^2=a\int_{D_a}U_s
       =2\pi aU_0-a^2|D_a^c|.
  \]
  The three bands in v99 have \(m/16<a_i<3m/8\) and gaps at least \(m/16\).
  On a cutoff transition \(s|\nabla\xi|\ll|\nabla U|/m+1\).
  Using the energy on the larger domain and the complement area of the smaller gives (13)–(14), in particular \(\int s^2|\nabla\xi|^2\ll U_0/m\).

* **Ordered moduli.**
  For the sum \(F_l\) of the leading log modulus and the largest \(l\) root logarithms, a supporting slope \(\alpha\) of the lower hull gives \(n_j+(k-j)\alpha\ge\mu_l+(k-l)\alpha\).
  Comparing the factor mean and coefficient sum at radius \(|z|^\alpha\) gives \(W_l\ge0\), including negative slopes.
  At hull vertices the elementary symmetric bound gives \(W_l\le U+k\log2\), and concavity of \(F_l\) interpolates this between vertices.
  Replacing the local maximum by \(\delta\log\big(\binom{k}{l}^{-1}\sum_I e^{f_I/\delta}\big)\) increases \(W_l\) by at most \(\delta\log\binom{k}{l}\).
  The variance formula gives the required superharmonic sign.
  Testing the smoothed \(W\) against \(\eta^2(cU-W)\ge0\) bounds \(\|\eta\nabla W\|_2\) by \(c\|\eta\nabla U\|_2+2c\|U\nabla\eta\|_2\).
  Here \(U\le ms\) on the outer domain and the extra end cutoff costs \(O(B^{-2}\int_{B<s<2B}U^2)=o(1)\) at each fixed input.
  Fatou first removes that cutoff and then the smoothing.
  Distinct harmonic expressions tie only on a null set unless identical, in which case their gradients agree.
  Taking consecutive differences gives (17) since the gradient of \(\log|h|\) is \((-\Re R_h,-\Im R_h)\).
  The subtracted slopes are real and their absolute values are at most \(m\), including equality.

* **Rays.**
  Away from finitely many exceptional rays, the labels and argument lifts continue along the interval.
  At one fixed radius a common root of the two rotated conjugate polynomials requires \(h_i=e^{2i\beta}\overline{h_j}\), excluding only finitely many directions \(\beta\).
  For all remaining directions the resultant is nonzero and has at most \((2k)!s_0^{2k}\) terms.
  Its distinct positive zeros number at most one less, by taking a nonzero real component, dividing out the least monomial and applying Rolle inductively.
  Each such radius accounts for at most \(k\) labels.
  Integrating counts of intervening translates of \(\beta\) over one turn recovers absolute increments, with disjoint interval interiors for each label and null endpoint exceptions.
  Taking the supremum over partitions and exhausting the ray proves (18) with bound \(2\pi k(2k)!s_0^{2k}\).
  On \(D'\) the product comparison gives a pointwise distance at most \(m e^{-ms/(2k)}\) to some derivative.
  The exponential upper bound has integral \(4\pi k\) and squared integral \(2\pi km\) over the whole half-cylinder.
  Hence (19)–(20) hold with \(\int_{D'}|\Im R|\ll_r 1+s_0^{2r}\) and \(|R|\le m+B_1,\ \int_{D'}B_1^2\ll_r mU_0\).
  No consistent choice of a nearest label is required.

* **Cylinder and Green estimates.**
  For \(y=-\theta\) the coordinate \(s+iy\) makes \(z\) holomorphic.
  The vanishing mean angular derivative gives \(M_x'(\rho)=2\,\mathrm{avg}_\alpha(e^{-i\alpha}\bar\partial F)\) on the lifted circles.
  For \(|v|\le1/2\) the map \(x\mapsto x+sv\) on the cylinder has Jacobian \(1+v_1\) and comparable first coordinate.
  Thus radial averaging costs \(O(\int s|\bar\partial F|)\) in \(L^1\).
  For \(F=A+iB_2\), substituting \(A_s=(B_2)_y+2\Re\bar\partial F\) and \(A_y=-(B_2)_s+2\Im\bar\partial F\) in \(s\partial_s A^\circ\) moves the derivatives of \(B_2\) onto the compact kernel by integration in \(v\).
  The same Jacobian bound and integration back from infinity give (21).
  For \(F=\chi R\) the zero at the center gives exponential decay of the function and cylinder derivatives.
  The cutoff error is at most a constant times \((U_0/m)^{1/2}(mU_0)^{1/2}\), since \(m^2|\Omega^c|\ll mU_0\) controls the constant slope on the transition.
  This gives \(\int_\Omega |R|\ll_r U_0+s_0^{2r}\).
  Absorbing half of \(|R|^2\) in \(|R|^2\le m|R|+B_1|R|\) gives the second bound of (23).
  Excision at the center gives inward radial derivative \(1/\epsilon+O(1)\) there for the outward normal of the punctured region.
  Consequently the measure \(-\partial_{\mathbf n}g\,d\ell/(2\pi)\) is positive and reproduces harmonic values, with the two signs in (24).
  The Dirichlet pairing is unchanged by the cylinder coordinates.
  On the boundary \(s=U/a_0\), and testing (24) with \(\sqrt{u^2+\epsilon^2}\) costs at most
  \[
     \epsilon+\frac{1}{2\pi}\left(\int_\Omega |R|
             +a_0^{-1}\|\nabla U\|_2\|R\|_2\right).
  \]
  The second term in parentheses is \(O_r(\sqrt{U_0(U_0+s_0^{2r})})\).
  Uniform boundary convergence gives the claimed absolute first moment.

In particular \(m\int s\,d\omega=mU_0/a_0\le16U_0\) and \(\int|u|\,d\omega\ll_r U_0+s_0^{2r}\).
Taking \(m=n,\ s_0=S+1\) gives exactly (6) since \(K\ge1\).
The constants require neither \(V=O(n)\) nor a lower bound on \(n\) beyond one.

### All rotations and the coefficient bound (lines 179–211)

The product in a free variable \(w\) is invariant under \(w\mapsto\zeta w\) for every \(b\)-th root of unity.
Only powers divisible by \(b\) survive, so substitution gives a rational function of the dilated variable with possible poles only at zeros of the dilated denominator \(Y\).
It is holomorphic near the closure of the chosen domain.
This holds even if continuation around holes permutes the branches or the orbit of the chosen germ contains fewer than \(b\) branches.

Write \(a_\zeta\) for each first coefficient before dilation.
The germ product has order \(j=\sum n_\zeta\le bn\) and leading coefficient \(\lambda^j\prod a_\zeta\) after dilation.
Each \(a_\zeta\) is a polynomial in \(\zeta\) with integer coefficients, using Taylor data only through \(n_\zeta\le n\).
Every automorphism of the splitting field of \(t^b-1\) carries the entire truncated series to the corresponding rotated one, hence transports its order and first coefficient.
It fixes 1 and permutes all other roots, including the nonprimitive ones.
Thus \(\prod_{\zeta\ne1}a_\zeta\) is rational and lies in \(\mathbb Z[\zeta_b]\) for a primitive \(\zeta_b\).
Every element of this ring is integral, as seen by multiplication by an integer polynomial in \(t\) on the free module \(\mathbb Z[t]/(t^b-1)\) and evaluation of the resulting monic characteristic relation at \(\zeta_b\).
A rational root of a monic integer polynomial is integral by clearing its reduced denominator.
The product is nonzero, so its modulus is at least one.
For \(b=1\) the empty product gives this without Taylor integrality.

Set \(f=J/z^j\), with the center value filled in.
Every boundary factor has modulus at most \(L\exp(r|u_\lambda|)\).
The function \(\tfrac12\log(|f|^2+\epsilon)\) has Laplacian \(2\epsilon|f'|^2/(|f|^2+\epsilon)^2\ge0\).
The nonnegative majorant \(js+b\log L+br|u_\lambda|\) therefore suffices with the additional \(\tfrac12\log(1+\epsilon)\) before passage to the limit.
Using \(j\log\lambda=-j/n\ge-b\) yields
\[
 \log|a+c|\le b+b\log L+16bU_0+O_r\big(br(U_0+(S+1)^{2r})\big).
\]
Since \(1+|a|\le(r+3)\max(1,|a+c|)\), this proves (3) for the original coefficient.
The argument controls an arbitrarily late first discrepancy and also one far below \(V\).

### Integer elimination and the undilated theorem (lines 213–249)

Dropping shifts at least \(N\) preserves the specialization and the prescribed congruence.
Work over \(\mathbb C\) in the remaining coordinate span, starting with length-one integer monomials.
At the first failing index \(n<N\), every nonzero \(a_i\) is the first discrepancy of that basis element and is integral.
The combinations \(a_lQ_i-a_iQ_l\) for \(i\ne l\) lie in the kernel and their coordinates outside \(l\) form a nonzero scalar diagonal matrix.
They span that codimension-one kernel, and their supports remain in the original set.
The given complex solution survives, so the dimension stays positive and at termination some basis vector specializes nontrivially at zero.
This needs no assertion that the integral basis spans every integral point of the kernel over \(\mathbb Z\).

Put \(B=1+M+\log(1+T)\).
The triangle inequality gives \(L_{j+1}\le2L_j\max_i|a_i|\), hence \(B+\log L_{j+1}\le C_{r,S} b(B+\log L_j)\) by (3).
Since \(L_0=1\) and there are at most \(S-1\) eliminations, \(\log\ell(Q_*)\ll_{r,S} b^{S-1}B\).
An exact identity at termination is allowed.

I checked the second use of v99 from its own [majorant](../../claims/Yin_C_G0917_v99.md#majorant) through [the transfer](../../claims/Yin_C_G0917_v99.md#transfer).
Here the equation is \(Q_*\), the scale is \(N\), and the input pair is the original integral pair.
Write \(L_*=\ell(Q_*)\) and \(k\) for the reduced equation degree.
For [v94 (7)](../../claims/Yin_C_G0917_v94.md#green) the [five groups](../../claims/Yin_C_G0917_v79.md#actual) come from the constant and the two signs on either side of the circle.
Indeed \(z/(z-x)\) equals \((1-J(z/x))/2\) for \(|x|\ge1\) and \((1+\overline{J(\bar x z)})/2\) for \(|x|<1\) on the circle, where \(J(w)=(1+w)/(1-w)\).
Up to signs and conjugation the groups \(Z_l\) have nonnegative real part and their center values sum to at most \(V/N\).
The bound \(\max(1,|R/N|)^2\le\prod_l|1+\sqrt5 Z_l|^2\) follows by Cauchy–Schwarz and expansion.
Rational Jensen and concavity give \(5\log(1+V/(\sqrt5N))\) as an upper bound for the positive log integral.
No vanishing of \(R\) to order \(N\) is assumed.
Thus v99 (7)–(9) give
\[
 U_0\le 1+\log C_r+(3k+1)\log L_*+5k\log(1+V/N)+kM .
\]
The product argument above applies with no dilation cost and (11) applies with support at most \(S\).

Reflection adds one Green function per interior zero with the sign of its entry and weight \(1/b\).
Reproduction at zero bounds the additional absolute first moment by \(M/b\).
For \(j=\max(1,\lceil V\rceil)\) the last row distance of \([I\ T_j(f)]\) from earlier rows is the norm on their common kernel.
Reversal of each block of a row difference gives exactly the coefficients of \(D,T_j(f)D\) with \(D(0)=1\), also over complex scalars.
This verifies [v94 (10)](../../claims/Yin_C_G0917_v94.md#row).
For \(f=O^{\pm1}\), the quotient \((P+fQ)/z^{j-1}\) in that test is holomorphic throughout the disk.
Poisson majorization of \(|P|^2+|Q|^2\) gives boundary mean at most one by the coefficient norm constraint.
The regularized logarithm and concavity therefore give
\[
 \log\rho_j(f)\le\tfrac12\log2+(j-1)U_0/a_0+
                 O_r(U_0+S^{2r}+M/b).
\]
Here \(a_0>N/16\) and \(j-1\le V\).

For the reverse inequality I checked the [v87 weighted estimate](../../claims/Yin_C_G0917_v87.md#energy) at both weights \(1/b\).
The following details fix the sign and factor of its loss.

* In the smooth problem the normalized pair \(A,B=OA\) has \(|A|^2+|B|^2=1\).
  The positive row product \(Z\) is an invertible contraction.
  Lower triangularity gives \(\det Z_j=e^{2j(\bar q-\bar F)}J_j(O)^2\) and the successive Schur complements are in \((0,1]\).
  The identity \(A/B+\overline{B/A}=1/(\bar A B)\) gives the multiplicative commutator before finite compression.
  With \(L=T(\beta),\ M'=-T(\alpha)^*\) in that argument, the missing negative positions give \(\operatorname{tr}(LM'-M'L)=\sum_{k\ge1} k\beta_k\bar\alpha_k\), with real part \(2[p-F,q-F]\).
  The commutator entries decay exponentially in the sum of indices.
  Multiplication by the exponentials with decay in the difference preserves that summability uniformly on the parameter interval.
  The compressed path extended by the identity and its derivative converge to the full path and derivative in absolute entry error.
  Uniform invertibility for large sizes follows by the geometric series.
  Integrating the finite real log determinant derivative therefore gives the stated trace limit.
  Halving the log determinant and using monotonicity gives the lower bound at every fixed length.
* For smoothing at radius \(e^{-s}\) the positive factor coefficient is \(-(e^{-s}u)^k/(2k)\), giving evaluation at \(e^{-s}\bar u\) in v87 (9).
  For bases \(x,y\) with reflections \(u,v\), squaring gives \(|1-e^{-2s}u\bar v|\ge e^{-s}|1-u\bar v|\).
  On the same side of the circle \(|1-u\bar v|\ge|u-v|\), and on opposite sides the undamped comparison with \(|x-y|/(\max(1,|x|)\max(1,|y|))\) is equality.
  Summing gives \(\Sigma_Qp_s\ge\mathcal R-V_P\bar q-sV_PV_Q\) with the actual degrees.
  In the pairing the \(V_P\bar q\) cancels, leaving the half resultant, half damping loss and nonnegative energy in v87 (11).
  At fixed length the two moduli have no simultaneous circle zero, so their log Euclidean norm converges uniformly.
  The Taylor matrices converge and the energy is lower semicontinuous by its nonnegative series.
  Reverse column distances give \(J_j=\prod_{i=1}^j\rho_i\le\rho_j^j\) by truncation.

Primitive cancellation over \(\mathbb Z\) with factors normalized at zero preserves \(O\) and decreases or preserves each degree and measure.
The reduced pair has nonzero integer resultant, so \(\mathcal R=b^{-2}\log|\operatorname{Res}|\ge0\).
For reduced weighted degree \(V'\) one has \(V'/(2j)\le1/2\).
Consequently v87 (4) gives \(b^{-1}\int\log^+|X/Y|\le2\log\rho_j(O)+m(Y)/b\), and the reverse orientation costs \(m(X)/b\).
Constants, including \(V=0,\ j=1\), are allowed.
Adding the two estimates proves \(T\ll_{C,r}1+\log L_*+S^{2r}\) under \(M\le C,\ V\le CN\).
The sign of the log resultant is used only for the reduced integral pair.

Substituting the elimination estimate gives \(T\le A(1+\log(1+T))\) for \(A=C'_{C,r,S}b^{S-1}\ge1\).
With \(x=(1+T)/A\) this implies \(x\le2+\log A+\log x\), hence \(x\le4+2\log A\) since \(\log x-x/2\le\log2-1\).
This gives (2) with exactly the asserted dependence.

For the comparison at \(r=1\), write \(H=Bw-A\).
Then \(A(0)=B(0)\ne0\) and the total support is at most \(S\).
In [v97](../../claims/Yin_C_G0917_v97.md#coefficient) the product \(D\) of the removed factors is normalized by \(D(0)=1\) and has boundary modulus \(e^M\).
The coefficient of \(D\,\partial\log G\) costs \(k e^M(1/b+2T)\) at index \(k\), by the weights \(2j-k\) in the convolution and the Fejér weights \(1-j/k\) on the reflected part.
For an integer pair in the elimination, first divide by the common monomial and write \(a\) for the first coefficient of \(GB-A\).
If its index \(j\) is positive, the common constant \(q\) is a nonzero integer.
The coefficient at \(j\) of \(DAB\,\partial\log(GB/A)\) is \(jqa\), and the polynomial derivative term costs at most \(je^M\ell(A)\ell(B)\).
This gives the stated quadratic discrepancy bound, including the trivial order-zero case.
Thus the length recurrence is at most \(2e^M(1+T)L_j^3\).
After normalization by a nonzero integer constant the rational approximant has degree sum at most \(2N\) and height at most the log length.
The [v94 pair estimate](../../claims/Yin_C_G0917_v94.md#statement) uses the same row and resultant comparison.
On its domain \(|\partial\log(GB/A)|\le Ne^{-Ns/2}\), giving the second moment bound \(2N^2\int_0^1\log(1/t)t^{N-1}\,dt=2\).
The approximant depths cancel against its reflected boundary cost \(2h-m(A)-m(B)\).
This gives \(T\ll_C1+h\) and the logarithmic absorption in v97 gives \(T\ll_C S3^S\), independent of \(b\).

### The arithmetic contradiction and scope (lines 251–268)

Failure of (1) with fixed \(\eta,r,S\) gives \(0<m(P)\to0\) within this class, since \(m(P)\ge0\).
For \(X=P,\ Y=1,\ b=1,\ N=\lceil\eta d\rceil\), eventually \(M\le1\) and \(V/N\le1/\eta\).
Thus (2) bounds \(\|\log|P|\|_1\) with \(C=\max(1,1/\eta)\), even if \(N>d\).
I checked the opposing [v96 (3)](../../claims/Yin_C_G0917_v96.md#boundary) only for the required first divergence.
Its two main polynomials are both one, its auxiliary integer can tend to infinity freely, and its sole additional factor \(P\) has weight one and an integral entire Taylor series.
The main powering condition is empty.
By Jensen, \(m(P)>0\) with \(P(0)=1\) forces an interior zero, necessarily nonzero and nontorsion.
At this zero \(P'/P\) has residue equal to its positive multiplicity.

In detail, successive division by the determined binomials gives integral Euler exponents \(a_n\).
A finite list would give a rational identity whose logarithmic derivative has poles only at roots of unity.
For \(u=\log|P|\) the coefficient calculation is
\[
  \sum_{d\mid n}a_{n/d}/d
    =-[z^n]\log P=-2\widehat u(n)
       +\sum_{|\gamma|>1}\frac{\gamma^n-\bar\gamma^{-n}}{n}
       \quad(n\ge1)
\]
for the factors \(1-\gamma z\).
The sign and factor two come from taking the real part of the reflected logarithm.
The additional list is conjugation invariant with unweighted total depth \(m(P)\to0\).
A bounded subsequence of the norms supplies the same real even measure \(-2u\,d\nu\) at every horizon for each input, with a common variation bound.

I checked the [v95 infinite-list implication](../../claims/Yin_C_G0917_v95.md#lists) at this specialization.
Once \(b\ge b_0,\ \log b>A\) and \(\delta\le\delta_0\) in that notation, one can send the horizon to infinity at the fixed input.
The resulting absolute mass bound contradicts infinite support.
In fact the needed case already follows at v95 (10), as can be seen directly from its proof.

* With empty main list and total depth \(\delta\), omitting \(mu_j<1\) at scale \(m\) costs at most \(2e\delta\) by integrating the two modulated Poisson kernels.
  Each retained logarithmic derivative has boundary norm one and multiplication by the constant-one product clears all interior poles.
  The retained count divided by \(m\) is at most \(\delta\).
  Removing earlier columns costs a constant times their absolute mass by the square-summable coefficients \(1/d\).
  Reading the first remaining coefficient in (4) thus bounds the mass through the \(t\)-th occupied index \(N_t\) by \(W_t\) for each fixed \(t\).
* On the dyadic scales from \(N_t\), the omitted bands telescope for each occurrence, costing \(O(\delta)\) in \(L^1\).
  The retained counts satisfy \(\sum_m J_m/m\le2\delta\).
  The cutoff with a first derivative jump has kernel \(O(m/(1+m\|x\|)^2)\), and the smooth band kernel has power five in that denominator.
  Moving the first center uses two powers, leaving power three.
  The integrated translation difference of the product is at most \(2\pi e^\delta J_m\|x\|\).
  Hence the commutator is bounded by the common maximal function times a function of \(L^1\) norm \(O(\delta)\) after summation.
  The maximal function has a weak bound for fixed \(t\) by the disjoint-arc covering in v29.
  Thus the exterior part tends to zero in measure.
  On the exceptional set the smoothed full list has \(L^2\) norm \(O(W_t)\), so its contribution tends to zero at fixed \(t\).
  This gives a variation bound independent of \(t\) eventually for the first quarter and [v25 (7)](../../claims/Yin_C_G0917_v25.md#interpolation) bounds its absolute mass.
* For the remainder there are at most three harmonics per retained column.
  In v95 (9) the main Fejér polynomial is exactly one of degree zero and \(\|D-1\|_2^2\le e^{2\delta}-1\).
  Thus the end multiplier recovers every coefficient through \(N_t\) with error \(O(W_t\sqrt\delta)\) and variation bounded independently of \(t\).
  The tolerance of [v25 (9)](../../claims/Yin_C_G0917_v25.md#approximation) is fixed at that variation bound.
  This gives a mass bound \(K_*\) independent of \(t\) eventually for each fixed \(t\).
  Choosing \(t>K_*\) contradicts integrality on the occupied indices.
  No uniform convergence in growing rank, angular exclusion or derivative transfer for a nonempty main list is needed.

For the two finite interpolation inputs I followed the [v25 finite argument](../../claims/Yin_C_G0917_v25.md#finite) through its uses of C0147 v210–211.
The constant mode is removed from the smoothed interpolant.
Möbius inversion with the tail beyond \(t^4\) costing at most \(2A/t\) bounds the maximum exponent \(A\).
The one-sided test controls all frequencies through each endpoint, including negative frequencies, so the damping with nonpositive frequencies is admissible.
Six halvings leave \(\log t_{N/64}=L/32-o(L)\).
The divisibility witnesses give \(O(H^2L^9)\) covering primes and errors \(O(HL/t^2+H^3L^{11}/Z)\) at the two cutoffs.
In the notation of v211 the small-doubling extraction and finite-group transfer allow Sanders's estimates with \(\delta=\kappa=1/(128M)\), \(p_*=\lceil500X\rceil\).
The added interval costs \(O(\log B)\) in log covering number and the total cost is \(o(L)\).
The resulting small shifts give a period by their gcd, since reordering steps towards the target keeps the path inside the rounding interval.
This gives \(J\ge e^{L/40}\) and the progression errors in v211 (11).
Both sieves act on the same polynomial, so all multiples of \(d\) regroup to \(d^{-1}\Delta_d u\) before truncation.
The other classes have step \(h\) after division and zero complete pairing with primitive characters.
The tail and incomplete periods give \(o(1/d)\) uniformly up to \(d=e^X\).
For primes \(p>y\) dividing \(h\), the commuting projections remove at most \(O(L^{-4})\) of the squared norm per nonexceptional prime, with at most \(L^{11}\) exceptions by conditional entropy.
The reciprocal sum lower bound \(\gg X/\log L\) contradicts \(\|U\|_1\ll X/(\log L)^2\) since the reduced fractions are separated by \(e^{-2X}\) and \(e^{4X}/J=o(1)\).
For stability, at a fixed rank exceeding the exact bound at variation \(H_0+1\), the bounded shift sets in v25 make the three positive-frequency errors at most \(1/10\) each.
Even reflection costs at most \(3\sqrt2/10<1\), so the small uniform tolerance suffices irrespective of the horizon.

This proves the required contradiction and hence (1), without an effective numerical gap.
For the example the distinct exponent pairs give a nonzero polynomial in \(z,w\) and any nonzero unshifted coefficient gives the required specialization.
After removing the least occupied shift \(h\), the remaining integer length \(N-h\ge\eta'd\) is at least \(\lceil\eta'd\rceil\).
The exclusion concerns families with **positive** measure tending to zero, with the powers and term count bounded.
For growing \(b\), [v41 (2)](../../claims/Yin_C_G0917_v41.md#statement) yields divergence of \(T\) under its own hypotheses by \(m(X-Y)\le\log2+m(Y)+bT\).
Divergence alone does not contradict a growing upper bound in (2).
That comparison and the [v98 extreme-coefficient restriction](../../claims/Yin_C_G0917_v98.md#equation) supply no premise for the nonlinear bound.
The change from v98 concerns the allowed zeros, with a different quantitative estimate.
No step constructs suitable equations on every shrinking family or resolves the [full G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract).

### Sources, prior coverage and decision scope

I found adequate identification and support for the mathematical inputs at the scopes used.
I accept the classical results below at statement and application depth, with the indicated direct checks and earlier source evidence.
I have not re-audited the complete external proofs or investigated priority.

* [Den09](../literature/Den09/Yin_U001.md#mahler-measure) fixes the measure convention.
  [Hay59, Part I, §1.2, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) applies at a nonzero center value after removing initial monomials, including zeros on the circle.
  The [ABR01 kernel](../literature/ABR01/readme.md#selected-poisson-attribution) applies to continuous harmonic data before the radial limit.
  I checked [ABR01, second edition, p. 4, (1.1)–(1.2)](../../literature/pdf/ABR01.pdf#page=12) directly for the outward normal and smooth excised domains.
* I checked Shapiro's May 2023 notes, [Theorem 6.26, p. 50](../../literature/pdf/Sha23.pdf#page=50), [Theorem 6.30, p. 53](../../literature/pdf/Sha23.pdf#page=53) and [Corollary 6.34, p. 54](../../literature/pdf/Sha23.pdf#page=54).
  The first derivative estimate uses a closed disk strictly inside the unit disk.
  The [disk count](../literature/Sha23/Yin_U001.md#rouche-disk) applies on disjoint circles by strict boundary domination for nearby parameters.
  For a simple root the contour integral of \(wf_w/f\) divided by \(2\pi i\) gives its unique local holomorphic label.
  I compared [R1660's source checks](Yin_R_G1660_v1.md#source-completeness-earlier-reviews-and-decision-scope) for removability after clearing pole growth, harmonic level sets, the Sylvester convention and the sparse zero count.
  The latter also follows by the induction in [C0345 v479](../../claims/Yin_C_G0345_v479.md#gaps).
* I checked Hungerford's *Algebra*, [III.6.11–14, pp. 162–164](../../literature/pdf/Hun74.pdf#page=188), for primitive factorization and rational coprimality.
  For the fixed-field step at lines 194–197 I checked [V.2.2 and Definition V.2.4, pp. 244–245](../../literature/pdf/Hun74.pdf#page=270) and [Theorem V.3.11, pp. 262–263](../../literature/pdf/Hun74.pdf#page=288).
  The cyclotomic field is the splitting field of \(t^b-1\), separable over \(\mathbb Q\) since the derivative is nonzero at every root.
  The fixed field of the full group is therefore \(\mathbb Q\).
  The Cauchy and fixed-field locators here make explicit the classical inputs at the two new uses.
* I compared [R1628](Yin_R_G1628_v1.md#finding) and [R1647](Yin_R_G1647_v1.md#finding) after checking the actual v87 and v94 arguments.
  The commutator method has the DIK13 §3 through (81) attribution recorded in R1628.
  The determinant limit used here is proved in v87.
  [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) gives the actual-degree root product.
  The padded slots in v99 were checked separately above.
  The v94 and v97 proof prefixes of 17,655 and 12,105 bytes agree with [R1650](Yin_R_G1650_v1.md#finding).
  For the comparison alone I used [R1563](Yin_R_G1563_v1.md#finding) on the matching 13,546-byte v41 proof, without repeating its general powered-list argument.
* The 15,703-byte v96 proof agrees with [R1649](Yin_R_G1649_v1.md#finding).
  Reversing only the two locator changes at v95 lines 84 and 340 in memory reproduces the 25,757-byte input of [R1648](Yin_R_G1648_v1.md#finding).
  I compared their bindings for the infinite list and the initial estimates through v95 (10).
  The 35,016-byte v25 proof and full C0147 v210 and v211 digests agree with [R1544](Yin_R_G1544_v1.md#finding).
  I use its unchanged finite-argument and source coverage, including the local reversed-frequency damping, graph construction, primitive sums and conditional entropy.
  The [GMR18 formula](../literature/GMR18/Yin_U001.md#gmr18-u001) is unchanged by constant rescaling, and [Ked07, Theorem 4](../literature/Ked07/Yin_U001.md#siegel-walfisz) at modulus one gives the prime reciprocal estimate by partial summation.
* I checked [San20 v5](../literature/San20/Yin_U001.md#local-regularity), Lemmas 2.4, 3.5, 3.7, 3.8, 4.2 and Propositions 7.1 and 8.1 on pp. 5–6, 10–12, 15, 22 and 27 directly.
  The finite prime group, the nonempty set with small doubling and the normalized Fourier algebra norm meet their hypotheses before any global near-integrality requirement.
  I retain the [R1516 qualifications](Yin_R_G1516_v1.md#source-checks-and-limits) and [R1544 checks](Yin_R_G1544_v1.md#source-completeness-earlier-findings-and-limits) on dilation, growth, the threshold using \(m_G(lX)\) and the restricted difference law.
  These preserve the covering and density bounds used here.

For a decision on v100 the statement and all six argument sections below belong together.
The pivot uses v86, the factor and Green calculations of v94 and the resultant and analytic parts of v99.
The elimination uses v99 (1) on an integral equation at the original scale, and the gap additionally uses the specified part of v96 (3).
The \(r=1\) improvement uses v97.
No adoption, extension to a later text or completion of either [the Task](../../tasks/Yin_T_G0001_v1.md#contract) or [the unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract) follows from this finding alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v100 statement](../../claims/Yin_C_G0917_v100.md#statement) | Entire fixed candidate, hypotheses, (1)–(6), both sets of quantifiers, allowed degeneracies and all comparisons and consequences. |
| [Finding](#finding) | [v100 first coefficient](../../claims/Yin_C_G0917_v100.md#pivot) | Complete argument for reduction to positive order, simultaneous correction, lengths and Taylor integrality through the discrepancy. |
| [Finding](#finding) | [v100 dilation](../../claims/Yin_C_G0917_v100.md#dilation) | Full (4), analytic kernel, Blaschke derivatives, Jensen at the chosen circle and distinct pole depths. |
| [Finding](#finding) | [v100 domain](../../claims/Yin_C_G0917_v100.md#domain) | Full (5)–(6), degree endpoint, product normalization, dilated denominator and coefficients, every hypothesis and constant of v99 (11). |
| [Finding](#finding) | [v100 rotation product](../../claims/Yin_C_G0917_v100.md#rotations) | All branches, correction, orders, first coefficients, Galois action, submean with holes, the case b = 1 and completion of (3). |
| [Finding](#finding) | [v100 elimination](../../claims/Yin_C_G0917_v100.md#elimination) | Whole argument from complex support to an integer equation, all pivots, length growth, undilated application and absorption in (2). |
| [Finding](#finding) | [v100 gap](../../claims/Yin_C_G0917_v100.md#gap) | Whole proof of (1), auxiliary parameter, positive measure, translated powers, least shift, growing b and remaining scope. |
| [Finding](#finding) | [v99 equation bound](../../claims/Yin_C_G0917_v99.md#statement) | Finite theorem (1), all costs, common factors, integral equation, arbitrary extremes, support and exact identities. |
| [Finding](#finding) | [v99 resultant](../../claims/Yin_C_G0917_v99.md#resultant) | Truncation inclusive of the scale, padded determinant, integral denominator, lengths and degrees. |
| [Finding](#finding) | [v99 local labels](../../claims/Yin_C_G0917_v99.md#roots) | Perturbed orders, multiplicities, exceptional set and coefficient limit in (4). |
| [Finding](#finding) | [v99 contact](../../claims/Yin_C_G0917_v99.md#contact) | Permutation cover, cancellation of pole orders and full order in (6). |
| [Finding](#finding) | [v99 majorant](../../claims/Yin_C_G0917_v99.md#majorant) | Undilated (7)–(9), original depth and degree bounds and applicability of the rational factor calculation after dilation. |
| [Finding](#finding) | [v99 analytic hypotheses](../../claims/Yin_C_G0917_v99.md#post-majorant) | All assumptions and conclusions of (11) at both scales including complex coefficients. |
| [Finding](#finding) | [v99 levels](../../claims/Yin_C_G0917_v99.md#levels) | Regular values, all boundary curves, area identity, level bands and both cutoffs. |
| [Finding](#finding) | [v99 slopes](../../claims/Yin_C_G0917_v99.md#slopes) | Hull, ordered sums, superharmonic regularization, energies and real slopes through (17). |
| [Finding](#finding) | [v99 argument variation](../../claims/Yin_C_G0917_v99.md#rays) | Sparse resultant, exceptional directions, counting with repeated labels, partitions and (18)–(20). |
| [Finding](#finding) | [v99 cylinder estimates](../../claims/Yin_C_G0917_v99.md#cylinder) | Averaging, derivative signs, Jacobian, cutoff transition and both integrals in (23). |
| [Finding](#finding) | [v99 first moment](../../claims/Yin_C_G0917_v99.md#first-moment) | Green probability, normalization, regularization and both bounds in (11). |
| [Finding](#finding) | [v99 integral pair](../../claims/Yin_C_G0917_v99.md#transfer) | Reflection, minimum, both orientations after cancellation and the conclusion (1). |
| [Finding](#finding) | [v86 integral pair](../../claims/Yin_C_G0917_v86.md#statement) | Raw pair, primitive cancellation and reflected normalization. |
| [Finding](#finding) | [v86 reflection](../../claims/Yin_C_G0917_v86.md#reflection) | Blaschke constants, zeros and boundary modulus with multiplicities. |
| [Finding](#finding) | [v86 Poisson logarithm](../../claims/Yin_C_G0917_v86.md#outer) | Damped boundary factors, analytic kernel, convergence and Taylor convention. |
| [Finding](#finding) | [v86 minimum](../../claims/Yin_C_G0917_v86.md#least-squares) | Affine constraint and complex Euclidean norm for truncated multiplication. |
| [Finding](#finding) | [v94 rational comparison](../../claims/Yin_C_G0917_v94.md#statement) | Finite (2) at the truncated length for the linear comparison only. |
| [Finding](#finding) | [v94 factor estimate](../../claims/Yin_C_G0917_v94.md#discrepancy) | Rational factor proof of (5), orders, signs and circle singularities. |
| [Finding](#finding) | [v94 Green formula](../../claims/Yin_C_G0917_v94.md#green) | Green identity (6), second moment for the rational case and five groups in (7). |
| [Finding](#finding) | [v94 reflection charges](../../claims/Yin_C_G0917_v94.md#transfer) | Multiplicities, signs and approximant height in (8)–(9). |
| [Finding](#finding) | [v94 last row](../../claims/Yin_C_G0917_v94.md#row) | Extremum (10), holomorphic quotient, regularized submean and boundary norm estimate. |
| [Finding](#finding) | [v94 cancellation](../../claims/Yin_C_G0917_v94.md#arithmetic) | Actual reduced degrees and denominator loss in the lower comparison. |
| [Finding](#finding) | [v79 derivative groups](../../claims/Yin_C_G0917_v79.md#actual) | Five groups, conjugation, nonnegative real parts and constants. |
| [Finding](#finding) | [v87 reflection](../../claims/Yin_C_G0917_v87.md#statement) | Reflected bases and positive holomorphic powers. |
| [Finding](#finding) | [v87 weighted data](../../claims/Yin_C_G0917_v87.md#weighted-entries) | Coprime entries of weights 1/b, actual degrees and resultant. |
| [Finding](#finding) | [v87 lower bound](../../claims/Yin_C_G0917_v87.md#energy) | Lower sides of (2) and (4), both orientations and the loss for the denominator. |
| [Finding](#finding) | [v87 smooth problem](../../claims/Yin_C_G0917_v87.md#smooth) | Normalized row, compression, monotonicity and factorization on the infinite space. |
| [Finding](#finding) | [v87 trace argument](../../claims/Yin_C_G0917_v87.md#commutator) | Sign, summability, inverse convergence and determinant limit. |
| [Finding](#finding) | [v87 root evaluations](../../claims/Yin_C_G0917_v87.md#arithmetic) | Damping, cross distances, resultant, limit at fixed length and energy. |
| [Finding](#finding) | [v87 minima](../../claims/Yin_C_G0917_v87.md#minima) | Reverse column distances and comparison with the last minimum. |
| [Finding](#finding) | [v97 linear case](../../claims/Yin_C_G0917_v97.md#statement) | Data and support-only estimate (1) when the equation degree is one. |
| [Finding](#finding) | [v97 discrepancy](../../claims/Yin_C_G0917_v97.md#coefficient) | Fejér kernel, cleared derivatives and quadratic bound independent of b. |
| [Finding](#finding) | [v97 span](../../claims/Yin_C_G0917_v97.md#span) | Kernel step over complex scalars, integer basis vectors and recurrence. |
| [Finding](#finding) | [v97 height](../../claims/Yin_C_G0917_v97.md#bound) | Normalization, degree sum and logarithmic absorption. |
| [Finding](#finding) | [v96 hypotheses](../../claims/Yin_C_G0917_v96.md#statement) | First conclusion in (3) with empty main lists and one additional polynomial. |
| [Finding](#finding) | [v96 conventions](../../claims/Yin_C_G0917_v96.md#costs) | Boundary logarithm, unrestricted auxiliary integer and infinite support. |
| [Finding](#finding) | [v96 divergence](../../claims/Yin_C_G0917_v96.md#boundary) | First divergence only, including Euler recursion, reflection signs and all horizons. |
| [Finding](#finding) | [v95 interpolation](../../claims/Yin_C_G0917_v95.md#statement) | Uniform mass conclusion for empty main list and small additional depth. |
| [Finding](#finding) | [v95 list conditions](../../claims/Yin_C_G0917_v95.md#lists) | Weights, signs, multiplicities, threshold order and infinite-list consequence. |
| [Finding](#finding) | [v95 early estimates](../../claims/Yin_C_G0917_v95.md#cutoff) | Modulation, clearing and fixed-rank bounds in the empty-main case. |
| [Finding](#finding) | [v95 first quarter](../../claims/Yin_C_G0917_v95.md#smoothing) | Dyadic summation, maximal estimate and removal of rank dependence in (8). |
| [Finding](#finding) | [v95 final interval](../../claims/Yin_C_G0917_v95.md#spacing) | Main degree zero, endpoint error, fixed tolerance and (10) through the chosen index. |
| [Finding](#finding) | [v25 finite argument](../../claims/Yin_C_G0917_v25.md#finite) | Finite contradiction at the inputs used for (7), with the source coverage specified above. |
| [Finding](#finding) | [v25 exact interpolation](../../claims/Yin_C_G0917_v25.md#interpolation) | Free mean, kernel, inversion and uniform mass for exact interpolation. |
| [Finding](#finding) | [v25 stability](../../claims/Yin_C_G0917_v25.md#approximation) | Bounded shift sets and fixed accuracy for approximate interpolation. |
| [Finding](#finding) | [v22 binomials](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursive expansion and uniqueness. |
| [Finding](#finding) | [v29 dyadic kernels](../../claims/Yin_C_G0917_v29.md#scales) | Telescoping, low cutoff and reciprocal scale sums as specialized in v95. |
| [Finding](#finding) | [v29 boundary derivative](../../claims/Yin_C_G0917_v29.md#derivative) | Poisson normalization and differentiated product. |
| [Finding](#finding) | [v29 maximal calculation](../../claims/Yin_C_G0917_v29.md#commutator) | Circle covering, kernel decay and integrated translation error. |
| [Finding](#finding) | [v41 comparison](../../claims/Yin_C_G0917_v41.md#statement) | Only the relation between the normalized difference divergence and a growing upper bound. |
| [Finding](#finding) | [v98 comparison](../../claims/Yin_C_G0917_v98.md#statement) | Earlier equation estimate as context only. |
| [Finding](#finding) | [v98 extremes](../../claims/Yin_C_G0917_v98.md#equation) | Zero-free extreme coefficient condition and different quantitative scope. |
| [Finding](#finding) | [C0345 v479](../../claims/Yin_C_G0345_v479.md#gaps) | Rolle induction for distinct positive zeros only. |
| [Finding](#finding) | [C0147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Fourier sign, square summability and divisor inversion. |
| [Finding](#finding) | [C0147 v134](../../claims/Yin_C_G0147_v134.md#divisibility) | Reciprocal primes by partial summation. |
| [Finding](#finding) | [C0147 v208](../../claims/Yin_C_G0147_v208.md#energy) | Graph and minimal-growth extraction of the small-doubling subset. |
| [Finding](#finding) | [C0147 v210 blocks](../../claims/Yin_C_G0147_v210.md#occupancy) | One-sided damping with errors through the current endpoint. |
| [Finding](#finding) | [C0147 v210 witnesses](../../claims/Yin_C_G0147_v210.md#witnesses) | Interior cutoff, divisibility projections and signed sums. |
| [Finding](#finding) | [C0147 v210 sieves](../../claims/Yin_C_G0147_v210.md#sieve) | Cover of divisors and uniform errors at both prime cutoffs. |
| [Finding](#finding) | [C0147 v211 inputs](../../claims/Yin_C_G0147_v211.md#inputs) | Finite hypotheses (2)–(3) and occupied set only. |
| [Finding](#finding) | [C0147 v211 energy](../../claims/Yin_C_G0147_v211.md#energy) | Energy and prime cyclic transfer without identification of frequencies. |
| [Finding](#finding) | [C0147 v211 shifts](../../claims/Yin_C_G0147_v211.md#smoothing) | Finite-group hypotheses, intersection, dimension and covering losses. |
| [Finding](#finding) | [C0147 v211 period](../../claims/Yin_C_G0147_v211.md#period) | Rounding, integer lifts, gcd and progression lengths. |
| [Finding](#finding) | [C0147 v211 pairing](../../claims/Yin_C_G0147_v211.md#ramanujan) | Regrouping all multiples before truncation, errors and complete means. |
| [Finding](#finding) | [C0147 v211 projections](../../claims/Yin_C_G0147_v211.md#fibers) | Entropy, exceptional primes and projection norm loss. |
| [Finding](#finding) | [C0147 v211 summation](../../claims/Yin_C_G0147_v211.md#summation) | Reciprocal sum, separation and final contradiction. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, natural logarithm and total measure. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered (1.2) with multiplicities and circle zeros. |
| [Finding](#finding) | [ABR01 disk](../literature/ABR01/readme.md#selected-poisson-attribution) | Unit mass and harmonic reproduction before passage to singular boundary data. |
| [Finding](#finding) | [ABR01 Green identity](../../literature/pdf/ABR01.pdf#page=12) | Printed p. 4, (1.1)–(1.2), outward normals on excised domains. |
| [Finding](#finding) | [Sha23 integral](../../literature/pdf/Sha23.pdf#page=50) | Theorem 6.26 for the circular Cauchy formula. |
| [Finding](#finding) | [Sha23 derivative](../../literature/pdf/Sha23.pdf#page=53) | Theorem 6.30 at order one on the interior disk. |
| [Finding](#finding) | [Sha23 polynomial roots](../../literature/pdf/Sha23.pdf#page=54) | Corollary 6.34 with multiplicities. |
| [Finding](#finding) | [Sha23 disk count](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict boundary comparison in the local root disks. |
| [Finding](#finding) | [Hun74 factorization](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–14 on primitive factors and coprimality. |
| [Finding](#finding) | [Hun74 root action](../../literature/pdf/Hun74.pdf#page=270) | V.2.2 on the roots of unity. |
| [Finding](#finding) | [Hun74 fixed field](../../literature/pdf/Hun74.pdf#page=271) | Definition V.2.4 for the full automorphism group. |
| [Finding](#finding) | [Hun74 splitting field](../../literature/pdf/Hun74.pdf#page=288) | V.3.11 for the separable polynomial of the rotations. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Absolute resultant with actual degrees. |
| [Finding](#finding) | [GMR18](../literature/GMR18/Yin_U001.md#gmr18-u001) | Boundary derivative in the additional-list argument. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Prime count at modulus one for the partial summation. |
| [Finding](#finding) | [San20 regularity](../literature/San20/Yin_U001.md#local-regularity) | Propositions 7.1 and 8.1 and Lemmas 3.8 and 4.2 with the recorded qualifications. |
| [Finding](#finding) | [San20 covering](../../literature/pdf/San20--arxiv-v5.pdf#page=5) | Lemma 2.4 on difference covering numbers and intersections. |
| [Finding](#finding) | [San20 dimension](../../literature/pdf/San20--arxiv-v5.pdf#page=10) | Lemmas 3.5 and 3.7 on intersection and dimension. |
