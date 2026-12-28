---
author: Yin
---

# Denominators of unitary comparisons in the presence of arbitrary extra factors

<a id="origin"></a>
## A derivative with one controlling measure

On 28 December 2026 UTC I investigated the [rational isometry test in S40](../strategies/Yin_S_G0040.md#fixed-spectra) in working draft D76 as a research delegate for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [the common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [first coefficient in C933 v198](Yin_C_G0933_v198.md#involution) gives a lower bound of one for a denominator times a perturbation norm.
The stronger estimates there charge for extra factors when applying a determinant bound to one irreducible orbit.
Here we keep the whole rational quotient, whose poles may have high multiplicities.
After differentiating, a bounded analytic multiplier permits all the tests in the [integer moment argument of C917 v224](Yin_C_G0917_v224.md#proof) to use the same positive measure.
This does not require the residues of the original quotient to have bounded variation.
The coordinating agent added a [polar factor estimate](#polar) that also permits nonnormal operators at arbitrary rank.

<a id="statement"></a>
## Growth beyond the first coefficient bound

Use finite dimensional complex Hilbert spaces, writing \(\|\cdot\|\) for the operator norm, \(\|\cdot\|_1\) for the trace norm and \(F_A(z)=\det(I-zA)\).
Let \(A\) have integral characteristic polynomial of positive [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure).
Let \(U,V\) be unitary on the same space, with \(q\chi_U\in\mathbb Z[X]\) for a positive integer \(q\).
Neither \(A\) nor the comparison matrices need preserve a common lattice.
Suppose
\[
 \frac{F_U(z)}{F_V(z)}
      =1+t(z),\qquad
 t(z)=\sum_\xi c_\xi\frac{z\xi}{1-z\xi},\qquad
             |\xi|=1,\quad \sum_\xi|c_\xi|\le b                       \tag{1}
\]
with a finite sum.
One can take \(b=\|U-V\|\) if \(\operatorname{rank}(U-V)\le1\), including \(b=0\) at \(U=V\).
Put \(\sigma=\|A-V\|_1>0,\ r=\operatorname{rank}(A-V)\).

Along every sequence of such inputs, with natural logarithms,
\[
 \boxed{\quad \sigma\log(1+r/\sigma)\to0
               \quad\Longrightarrow\quad q(\sigma+b)\to\infty .\quad}  \tag{2}
\]
If \(A\) is invertible with \(|\det A|=1\), \(V\) its unitary polar factor and \(E=\sum_j\log^+s_j(A)\to0\), then
\[
                           q(E+b)\to\infty                            \tag{3}
\]
without the rank condition in (2).
A second version holds with \(E\) replaced by \(\mu=m(\chi_A)\to0^+\) if the spectrum of \(V\) is the radial projection of the spectrum of an invertible \(A\) of determinant of modulus one, including multiplicities.
Indeed in this case one can replace \(A\) by a normal operator with the original spectrum in an eigenbasis of \(V\).

There is no bound required on the degree, the number or multiplicities of cyclotomic factors, or the number of exterior roots.
In particular, at \(V=U\) the conclusion in (2) holds if \(\|A-U\|_1\to0\) and the rank of the difference stays bounded or grows at most polynomially in \(1/\|A-U\|_1\).
We give explicit [rank one consequences](#rankone) for both determinant signs, including the two involutions.

<a id="test"></a>
## The analytic test for integer coefficients

We first record exactly the part of [C917 v224](Yin_C_G0917_v224.md#kernel) needed here.
For a series \(a(z)=\sum_{n\ge1}a_n z^n\) and an analytic test \(P\) in the disk put
\[
 \begin{aligned}
 T_m(P)&=\frac1m[z^m]P(z)z a'(z)
          =\sum_{k=0}^{m-1}(1-k/m)a_{m-k}P_k,\qquad P_k=[z^k]P,\\
 K_m(z)&=m^{-1}|1+z+\cdots+z^{m-1}|^2\qquad(|z|=1).
 \end{aligned}
\]
Write \(\|T_m\|\) for the supremum on analytic polynomials of circle supremum norm at most one.
Use Haar probability \(\nu\) on the circle, and convolution \((K_m*f)(x)=\int K_m(x\bar z) f(z)\,d\nu(z)\).
For a bounded analytic test one still has \(|T_m(P)|\le\|T_m\|\|P\|_\infty\) by dilating inside the disk and using uniform Taylor approximation there.

**Test.**
There is no sequence of inputs with all the following properties.

* For each input all \(a_n\) are integers and \(\sup_n|a_n|=\infty\).
* There is an analytic \(B\) on the disk of norm at most one with \(B(0)\to1\) along the sequence.
* For every input one positive measure \(\tau\) of mass at most a fixed \(S\ge1\) satisfies, simultaneously for all \(m\ge1\) and all analytic polynomials \(P\),
\[
                |T_m(BP)|\le\int (K_m*|P|)\,d\tau .                    \tag{4}
\]

Here is the reduction to the interval and localization arguments of C917 v224.
The coefficient norm satisfies
\[
                  G=\|1-B\|_2^2\le2(1-\operatorname{Re} B(0))\to0 ,
\]
by integrating squared absolute values on inner circles.
For each fixed \(m\), replacing \((1-B)P\) by its first \(m\) coefficients costs no change in \(T_m\), and the supremum of this truncation is at most \(\sqrt{mG}\|P\|_\infty\).
Consequently \(\|T_m\|\le S+\sqrt{mG}\|T_m\|\).
The first \(N\) with \(\|T_N\|>R=20S+1\) exists by \(T_m(1)=a_m\), and tends to infinity by this fixed length inequality.
At that index the identity \(T_N(zP)=(1-1/N)T_{N-1}(P)\) and (4) for \(P=1\) give
\[
                   |B(0)a_N|\le S+2R .
\]
Indeed \((B-B(0))/z\) has norm at most two.
Splitting off the constant in a test of norm one now bounds \(\|T_m\|\) for \(1\le m\le N\) by \(4S+6R\) once \(|B(0)|\ge1/2\).

We detail which hypotheses are used in transferring the rest of that proof.
From this last bound and integrality, [the interval proof after (5)](Yin_C_G0917_v224.md#crossing), [the sliding argument](Yin_C_G0917_v224.md#sliding) and [the exception estimate through (11)](Yin_C_G0917_v224.md#exceptions) give, on a subsequence,
\[
 a_n=d(n)+e(n)\quad(1\le n\le N),\qquad
 \sup_{m\le N}\sum_{n=1}^m(n/m)\big(|e(n)|+|e(n)|^2\big)=O(1).        \tag{5}
\]
Here \(d\) is a sum of a bounded number of congruence indicators of periods \(o(N)\), each with a bounded integer coefficient.
Those arguments use only the estimates on \(\|T_m\|\) up to \(N\) to supply the approximate moment representations on the finite intervals and the bound on the test at the right endpoint.
In particular each indicator has the exact representation by a uniform grid with phases in (8) there.

Group the grids as in [C917 v224, (12) and (13)](Yin_C_G0917_v224.md#scales), writing \(D_i\) for the combined measures in each group, and \(d(n)=\sum_i\int x^{-n}\,dD_i(x)\).
The proof of [the localized estimates (14) through (18)](Yin_C_G0917_v224.md#localization) gives
\[
                        \sum_i\|D_i\|_{\rm TV}\le4S+o(1).              \tag{6}
\]
For precision, take the auxiliary integer \(C\to\infty\) in (13) there with \(CG\to0\) and with the same small bounds relative to period ratios and \(N\).
The estimate on \(T_m(BP)\) for the localized polynomial on group \(i\) follows from (4) and the bounds (15) there on \(K_m*|P|\), giving at most \(2\tau(U_i)+o(1)\) on the disjoint neighborhoods \(U_i\).
For smaller periods the exact grid formula bounds each contribution by \(\int(K_m*|P|)\,d|D_j|\) since \(|B|\le1\).
This bound follows also by first using \(B(\rho z)\) and taking \(\rho\uparrow1\), since the coefficient test is finite.
For the remaining periods and exceptions the replacement of \(BP\) by \(P\) costs \(O(\sqrt{CG})=o(1)\) by the squared coefficient estimate (18) there.
These are all uses of the analytic multiplier in that proof.
The peak evaluation then gives \(\tfrac12\|D_i\|_{\rm TV}+o(1)\) as in the same argument, proving (6).

Finally for \(\|P\|_\infty\le1\) the difference \(T_N((1-B)P)\) costs at most \(2\sum_i\|D_i\|_{\rm TV}+O(\sqrt G)\) by the grid formula and (5).
With (4) and (6) this gives \(\|T_N\|\le9S+o(1)<R\), a contradiction.
This proves the test, using neither a boundary lower bound on \(|B|\) nor a prescribed factorization of \(B\).

<a id="factor"></a>
## A common multiplier for the determinant and its cofactors

Factor \(A-V=XY^* V\) with \(X,Y\) having \(r\) columns and \(\|X\|_F^2=\|Y\|_F^2=\sigma\) by putting the square roots of the singular values of \((A-V)V^*\) on both sides.
Here \(\|\cdot\|_F\) denotes the Frobenius norm.
Use the unitary spectral projections \(E_\xi\) of \(V\) and set
\[
  S(z)=Y^*zV(I-zV)^{-1}X=\sum_\xi M_\xi\frac{z\xi}{1-z\xi},
    \qquad M_\xi=Y^*E_\xi X,\qquad
  f(z)=\frac{F_A(z)}{F_V(z)}=\det(I-S(z)).
\]
The determinant identity follows by exchanging the two rectangular factors.
Also \(\sum_\xi\|M_\xi\|_1\le\sigma\) by \(\|Y^*E_\xi X\|_1\le\|E_\xi Y\|_F\|E_\xi X\|_F\) and Cauchy–Schwarz.
The individual trace norm bound follows by decomposing the product into the sum over corresponding rows and applying Cauchy–Schwarz again.
The same calculation for \(U-V\) of rank one proves (1) with \(b=\|U-V\|\), by expanding the scalar determinant.

We seek a scalar analytic \(D\) in the disk such that
\[
        D(0)\longrightarrow1,\qquad
   |D|,\quad |Df|,\quad \|D\,\operatorname{adj}(I-S)\|\ \le1 .         \tag{7}
\]
For \(r=1\) the adjugate is \([1]\).
Under the hypothesis of (2) we have \(\sigma\to0\), since \(r\ge1\) and \(\sigma\log(1+1/\sigma)\) is bounded away from zero for \(\sigma\) bounded below by a positive constant.
We work with \(\sigma<1\).

Write \(W=[X\ Y]\) and define
\[
 H(z)=W^*(I+zV)(I-zV)^{-1}W,\qquad
             S=(H_{21}-Y^*X)/2 .
\]
The Hermitian part of \(H\) is nonnegative in the disk by the spectral theorem, and \(H\) is skew-Hermitian on the circle away from its finitely many possible poles.
In the disk \(|\det(I+tH)|\ge1\) for each \(t>0\), by the real parts of its eigenvalues.
At regular boundary points write \(s_j(H)\) for its decreasing singular values.
Then
\[
                |\det(I+tH)|=\prod_{j=1}^{2r}(1+t^2s_j(H)^2)^{1/2}.
\]
At the same points,
\[
     \max\{1,|f|,\|\operatorname{adj}(I-S)\|\}
               \le e^{\sigma/2}\prod_{j=1}^{2r}(1+s_j(H)).           \tag{8}
\]

To prove (8), consider any determinant of \(L^*(I-S)R\), where \(L,R\) are isometries from the same \(k\)-dimensional space into \(\mathbb C^r\), \(1\le k\le r\).
By choosing bases on both sides we can make \(L^*H_{21}R/2\) diagonal with its singular values.
Each of these is at most the corresponding \(s_j(H)/2\) by compression, as follows also by compressing a best approximation of rank less than \(j\) in a singular value decomposition.
Every matching principal minor of \(L^*(I+Y^*X/2)R\) has modulus at most \(e^{\sigma/2}\).
Indeed it is a determinant of a contraction plus a matrix of trace norm at most \(\sigma/2\), by the same row estimate used for \(M_\xi\).
Diagonalize the second matrix by left and right unitaries and expand along the diagonal.
Each complementary minor of the resulting contraction has modulus at most one by Hadamard, so the determinant is bounded by the product of one plus the singular values of the second matrix, at most \(e^{\sigma/2}\).
Expanding along the first diagonal now gives (8) for all these compressed determinants.
For \(k=r-1\) the largest absolute compressed determinant is the product of the largest \(r-1\) singular values of \(I-S\), equal to the norm of its adjugate by the singular value decomposition and continuity.
The empty product covers \(r=1\).

Put \(J=\lceil\log_2(2r/\sigma)\rceil\).
Use the analytic logarithm of each determinant with real value at zero to define
\[
 D(z)=\exp(-\sigma/2-2r\,2^{-J})
       \prod_{j=0}^J\det(I+2^j H(z))^{-8\cdot2^{-j}} .                \tag{9}
\]
In the disk \(|D|\le1\).
Since \(H(0)=W^*W\) has trace \(2\sigma\), we have
\[
       0\le-\log D(0)\le\sigma/2+2r\,2^{-J}+16(J+1)\sigma=o(1).
\]
For every \(s\ge0\),
\[
 \log(1+s)\le 2^{-J}+
                 4\sum_{j=0}^J2^{-j}\log(1+2^{2j}s^2).
\]
For \(s<2^{-J}\) the first term suffices, and for \(s\ge1\) use \(j=0\).
Otherwise take \(j=\lceil\log_2(1/s)\rceil\), so \(s\le2^{1-j}\) and the corresponding logarithm is at least \(\log 2\).
Consequently (8) gives the other two bounds in (7) on the regular part of the boundary.
For any unit vectors \(u,v\) the function \((D u^*\operatorname{adj}(I-S)v)^{2^J}\) is rational by (9), as is \((Df)^{2^J}\).
These rational functions have no poles in the disk and cannot have a boundary pole since their moduli are at most one on the adjacent regular arcs.
The maximum principle and then the supremum over unit vectors prove (7) everywhere in the disk.

<a id="polar"></a>
## The polar factor at arbitrary rank

Suppose now that \(A\) is invertible and \(V\) is its unitary polar factor.
Write \(A=(I+T)V\), with \(T=T^*\) and \(\|T\|_1=\sigma\to0\).
Here we prove (7) with the last bound relaxed to \(\sqrt{\mathrm e}\), independently of rank.
We compare the Gram determinant with the determinant of a positive definite matrix.
Its commutator term then drops out of the trace.
One additional rank one term handles all cofactors at once.

On the range of \(T\) use the positive diagonal matrix \(\Lambda\) of its absolute nonzero eigenvalues and the diagonal matrix \(J\) of their signs.
For the matrix \(Q\) of the corresponding orthonormal eigenvectors take \(X=Q\Lambda^{1/2}\), \(Y=XJ\), so \(XY^*=T\).
In this subsection use the smaller matrix
\[
  H(z)=\tfrac12 X^*(I+zV)(I-zV)^{-1}X,\qquad
  S=J(H-\Lambda/2),\qquad
  D=\frac{\exp(-\sigma/2-\sigma^2/8)}{\det(I+H)} .
\]
As before, the Hermitian part of \(H\) is nonnegative, so \(D\) is analytic with \(|D|\le1\).
Since \(H(0)=\Lambda/2\), we have \(D(0)\to1\).

At a regular point on the circle write \(H=iB\), where \(B=B^*\), and put \(C=J+\Lambda/2,\ P=I+B^2\).
Then
\[
      Z=(I-S)^*(I-S)=(C+iB)(C-iB)
        =P+J\Lambda+\Lambda^2/4+i(BC-CB).
\]
For \(Z'\ge0\), the scalar bound \(u\le e^{u-1}\) on the eigenvalues of \(P^{-1/2}Z'P^{-1/2}\) gives
\[
           \det Z'\le \det P\,
                \exp\big(\operatorname{tr}(P^{-1}(Z'-P))\big).
\]
For \(Z'=Z\) the trace of the commutator term vanishes by cyclicity and \(BP^{-1}=P^{-1}B\).
The remaining trace is at most \(\sigma+\sigma^2/4\) by \(P^{-1}\le I\), \(-\Lambda\le J\Lambda\le\Lambda\) and \(\operatorname{tr}\Lambda=\sigma\).
Since \(\det P=|\det(I+H)|^2\), this proves \(|Df|\le1\) on the regular arcs.
For a unit eigenvector \(v\) of \(Z\) for its least eigenvalue use \(Z'=Z+vv^*\).
The extra trace is at most one, and \(\det Z'\) is at least the product of the largest \(r-1\) eigenvalues of \(Z\).
Thus \(\|D\,\operatorname{adj}(I-S)\|\le\sqrt{\mathrm e}\).
As in the [preceding argument](#factor), the scalar functions obtained by testing against fixed unit vectors are rational, so possible boundary poles are removable and the bounds hold in the disk.

For \(|\det A|=1\) the sum of absolute logarithms of the singular values is \(2E\).
Thus \(\sigma\le 2E e^E\).
In the normal case one has \(E=m(\chi_A)\).
This proves all the multiplier assertions needed for (3), which is stated using only the singular value cost and the polar factor.

<a id="normal"></a>
## A shorter multiplier for a normal operator

In the normal case, diagonalize \(A\) and its polar factor \(V\) together and write the eigenvalues as \(\rho_j\xi_j,\xi_j\), respectively, with \(\rho_j>0,\ |\xi_j|=1\).
Use diagonal columns on the differing coordinates in the factorization above, assigning a sign to one column for \(\rho_j<1\).
The diagonal entries of \(I-S\) on those coordinates are
\[
                f_j(z)=\frac{1-\rho_j\xi_j z}{1-\xi_j z} .
\]
Set \(t_j=\min(\rho_j,\rho_j^{-1})\) and
\[
                 D_j(z)=t_j\frac{1-\xi_j z}{1-t_j\xi_j z},
                    \qquad D=\prod_j D_j ,
\]
omitting unchanged coordinates.
Then \(|D_j|\le1\), since the boundary maximum is \(2t_j/(1+t_j)\), and \(|D_j f_j|\le1\) since the boundary modulus is \(t_j\) for \(\rho_j<1\) and one for \(\rho_j>1\).
Thus the product bounds every diagonal cofactor and the determinant as in (7).
Here \(\sum_j|\log\rho_j|=2\mu\) by the unit determinant in modulus.
Therefore \(D(0)=e^{-2\mu}\to1\), and \(\sigma=\sum_j|\rho_j-1|\le2e^\mu\mu\to0\).
This construction has no rank penalty.

<a id="quotient"></a>
## Differentiating the integral quotient

Assume in either case that \(q(\sigma+b)\) stays bounded along a subsequence.
The series
\[
               a(z)=q\left(\frac{F_U(z)}{F_A(z)}-1\right)
                    =q\left(\frac{1+t(z)}{f(z)}-1\right)
\]
has integral coefficients because \(F_A\) is integral with constant one and \(qF_U\) is integral.
It has an interior pole, since positive measure for the monic characteristic polynomial gives an exterior eigenvalue of \(A\) and \(F_U\) has no interior zero.
Thus its coefficients are unbounded.

We use one further scalar factor \(D_0\) to control the term \(t f'\).
For \(b=0\) take \(D_0=1\).
Otherwise decompose \(c_\xi/b\) into real and imaginary parts, each as a difference of nonnegative parts.
This writes \(c_\xi/b=\sum_{l=1}^4 u_l m_{l,\xi}\) with \(u_l\in\{1,-1,i,-i\}\), \(m_{l,\xi}\ge0\) and \(\sum_{l,\xi}m_{l,\xi}\le2\).
Set
\[
 H_l(z)=\sum_\xi m_{l,\xi}\frac{1+z\xi}{1-z\xi},\qquad
             D_0(z)=\prod_l(1+\sqrt\sigma H_l(z))^{-1}.
\]
Since \(\operatorname{Re}H_l\ge0\), we have \(|D_0|\le1\), \(D_0(0)\to1\), and \(|D_0 H_l|\le1/\sqrt\sigma\).
Also \(t=(b/2)\sum_l u_l(H_l-H_l(0))\), whence \(|D_0 t|\le 3b/\sqrt\sigma\) for \(\sigma<1\).

Put \(B=(D_0 D f)^2\).
By (7), this analytic function has norm at most one and \(B(0)\to1\).
As a power series at zero, differentiation of the quotient and the determinant gives
\[
 B a'=qD_0^2D^2\left(
            f t'+(1+t)\operatorname{tr}\big(\operatorname{adj}(I-S)S'\big)
                      \right).                                       \tag{10}
\]
The identity holds even if \(f\) has multiple zeros.
The analytic multiplier of \(t'\) after removing \(q\) has modulus at most one by (7).
The matrix multiplier of \(S'\) inside the trace has norm at most \(\sqrt{\mathrm e}(1+3b/\sqrt\sigma)\), allowing the relaxed cofactor bound in the polar case.

For a bounded analytic scalar function \(L\) of norm at most \(A_0\), the derivative of a single summand in (1) satisfies
\[
 \left|\frac1m[z^m]P(z)L(z)\frac{z\xi}{(1-z\xi)^2}\right|
                         \le A_0(K_m*|P|)(\bar\xi).
\]
Indeed the coefficient is \(\xi^m\) times the Fejér mean of \(PL\) at \(\bar\xi\), first for functions analytic near the closed disk and then by dilation of \(L\).
For a matrix multiplier \(L\), the trace pairing with \(M_\xi\) uses the same bound multiplied by \(\|M_\xi\|_1\), by expansion in singular vectors.
Thus (10) gives (4) with one positive measure
\[
           \tau=q\sum_\xi
                \left(|c_\xi|+\sqrt{\mathrm e}(1+3b/\sqrt\sigma)\|M_\xi\|_1\right)
                   \delta_{\bar\xi},
\]
using zero entries for missing terms in either list.
Its mass is at most \(q(b+\sqrt{\mathrm e}(\sigma+3b\sqrt\sigma))\), bounded by hypothesis.
The analytic test gives a contradiction.
This proves (2), and also (3) since bounded \(q(E+b)\) implies bounded \(q(\sigma+b)\) for the polar comparison, including the normal representation.

<a id="rankone"></a>
## Both determinant signs and the two involutions

Suppose now that \(U\) is unitary, \(q\chi_U\) is integral, \(|\det A|=1\), \(\chi_A\) is integral of positive measure and \(\operatorname{rank}(A-U)=1\).
Put \(E=\sum_j\log^+s_j(A)\) for singular values of \(A\).
Then
\[
       E\to0\quad\Longrightarrow\quad q\|A-U\|\to\infty .             \tag{11}
\]
Indeed write \(AU^*=I+v w^*\) with \(v\) a unit vector, and put \(\xi=1+w^*v=\det(AU^*)\) of modulus one.
Take \(V=(I+(\xi-1)vv^*)U\).
Then \(b=\|U-V\|=|\xi-1|\) is available in (1), and
\[
       AV^*=I+v\big(w^*-(\xi-1)v^*\big),\qquad
       \sigma^2+b^2=\|A-U\|^2 .
\]
The row added with column \(v\) annihilates \(v\) and has norm \(\sigma\) because \(A-V\) has rank at most one.
It cannot be zero since \(A\) has positive measure.
On the plane of the two orthogonal directions the singular values are \(s,s^{-1}\), \(s\ge1\), with \(s^2+s^{-2}=2+\sigma^2\) by the Frobenius norm.
Thus \(\sigma=2\sinh E\to0\).
Apply (2) with \(r=1\) and \(\sigma+b\le\sqrt2\|A-U\|\) to obtain (11).
If \(\xi=1\), the comparison is directly with \(V=U\).
If \(\xi=-1\), the conclusion still rules out bounded denominators although the norm itself is at least two.

For the [comparison of two involutions in C933 v198](Yin_C_G0933_v198.md#involution) use its notation \(A=ST_0,\ U=S'T_0,\ K=H_0+vv^\top,\ h=h_++h_-\).
The norm below is in the metric of \(K\).
For any positive integer \(q\) clearing the coefficients of \(\chi_U\), positive measure and \(h\to0\) imply
\[
           \boxed{\qquad
        \frac{2q\sqrt{h_+h_-}}{\sqrt{1+h}}
                     =q\|A-U\|\longrightarrow\infty .\qquad}          \tag{12}
\]
Indeed (10) of that comparison gives the stated norm and \(E\to0\), and unitarity at \(A=U\) is excluded.
Thus \(qh\to\infty\) also.
This applies to the whole presentation, including arbitrary extra cyclotomic factors and nontrivial Jordan blocks.
The argument gives no rate in (12), and the mere existence of a rational comparison does not impose an upper bound on its denominator.

<a id="attribution"></a>
## The matrix estimates in the multiplier

The [bound on compressed determinants](#factor) uses Hadamard's inequality for the complementary minors of a contraction.
It follows directly by bounding the volume by the product of the column lengths.
For the positive Gram matrix version see [Nayak, Theorem 1.1](../audits/literature/Nay18/readme.md#edition) with singleton blocks and then continuity at singular matrices.
The rank one computation there is the [matrix determinant lemma](../audits/literature/KS20/readme.md#rank-one) with identity as the unchanged matrix.
Its expansion uses only the single replaced columns, since two such columns are dependent.
These references identify the standard inequalities and identity used in the direct argument.

## Assessment history

### Decision unitary-denominators

| Field | Value |
| --- | --- |
| date | 2026-12-28T09:36 |
| status | proved |
| reason | I accept the multiplier proof and independent review. The prefix argument needs only the common positive measure for all tests. The cofactor estimate in the polar case has an absolute constant, regardless of rank. The conclusion imposes no rate beyond divergence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Denominator growth](#statement) | Arbitrary extra factors, the general trace norm hypothesis, the polar comparison and radial spectra. Both determinant signs and the two involutions with any additional factors. |
| argument | [Denominator growth](#statement) | Reduction to normal operators for the radial spectrum comparison. |
| argument | [Analytic test](#test) | Crossing index, signed grids and concentration with one measure. |
| argument | [Cofactors](#factor) | A trace norm decomposition and the multiplier from dyadic scales. |
| argument | [Polar factor](#polar) | Rank independent bound for a Hermitian perturbation of the identity times a unitary. |
| argument | [Normal case](#normal) | Alternative diagonal multiplier for radial changes. |
| argument | [Quotient](#quotient) | Integral unbounded sequence, derivative and common controlling measure. |
| argument | [Alignment](#rankone) | Polar direction of the changed line, the orthogonal shear and its singular values. |
| dependency | [C917 v224](Yin_C_G0917_v224.md#proof) | Integer moment argument being adapted. |
| dependency | [C917 v224](Yin_C_G0917_v224.md#kernel) | Triangular coefficient tests and the kernel. |
| dependency | [C917 v224](Yin_C_G0917_v224.md#crossing) | Bounded prefix and interval representations. |
| dependency | [C917 v224](Yin_C_G0917_v224.md#sliding) | Common grids from overlapping intervals. |
| dependency | [C917 v224](Yin_C_G0917_v224.md#exceptions) | Weighted errors on all shorter intervals. |
| dependency | [C917 v224](Yin_C_G0917_v224.md#scales) | Grouping by period. |
| dependency | [C917 v224](Yin_C_G0917_v224.md#localization) | Simultaneous variation bound by localized polynomials. |
| dependency | [C933 v198](Yin_C_G0933_v198.md#involution) | Rational comparison, exact norm and expansion for two forms. |
| support | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| support | [Matrix identities](#attribution) | Familiar determinant inequalities and identities for the multiplier. |
| review | [R2476](../audits/reviews/Yin_R_G2476_v1.md#finding) | Independent review of all implications, hypotheses on the analytic multiplier, source evidence and the two rank one applications. |

## Current assessment

[Selected decision](#decision-unitary-denominators)
