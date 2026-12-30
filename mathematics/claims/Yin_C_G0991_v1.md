---
author: Yin
---

# A reflection and a cyclic shift for a circulant Lorentz form

<a id="origin"></a>
## Choosing the form before the polynomial

On 30 December 2026 UTC I proposed this construction as a strategy delegate for Sheng Yin.
I developed the proof under [Yin's continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) for the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [construction question in S41](../strategies/Yin_S_G0041.md#lattice-choice) asks for integer data that give an exterior root and a small upper bound on the total measure together.
The [estimate on a negative space in C959 v6](Yin_C_G0959_v6.md#bound) suggests using the displacement of a single negative line when the form has negative index one.
Here the cyclic shift fixes that line and the choice of a positive coordinate subspace determines the second isometry.
The construction takes no polynomial as an input.

<a id="statement"></a>
## The measure bound and the restrictions on the integer data

Index the coordinates by \(\mathbb Z/n\mathbb Z\), where \(n\ge2\), and let \(S e_i=e_{i+1}\) on the standard basis.
Write \(v\) for the column of \(n\) ones.
Take a symmetric integral circulant matrix \(G\) satisfying
\[
           Gv=-hv,\qquad h>0,\qquad
           x^\top Gx>0\quad(0\ne x\in v^\perp),                        \tag{1}
\]
where \(v^\perp\) denotes the ordinary Euclidean orthogonal complement.
Write \([x,y]=x^\top Gy\) on the real space.
By (1), \([v,x]=-hv^\top x\), so \(v^\perp\) is also the \(G\)-orthogonal complement of \(v\).

Choose a nonempty proper subset \(I\) of the coordinates, put \(J=I^c\), \(k=|I|\), and require \(B=G_{II}>0\).
For a set of coordinates \(E\), let \(\mathbf1_E\) be the column of ones on \(E\) and \(v_E\) its extension by zero to all \(n\) coordinates.
We denote the restriction of any other vector \(x\) to \(E\) by \(x_E\).
In the block order \(I,J\) set
\[
 \begin{aligned}
 C&=-2B^{-1}G_{IJ},&
 R&=\begin{pmatrix}-\mathrm{Id}_I&C\\0&\mathrm{Id}_J\end{pmatrix},\\
 A&=SR,& P(z)&=\det(z\mathrm{Id}-A),\\
 u_I&=2hB^{-1}\mathbf1_I,\qquad u_J=0,&
 s&=v^\top u,\qquad t=1+s/n .
 \end{aligned}                                                         \tag{2}
\]
Here \(s=2h\mathbf1_I^\top B^{-1}\mathbf1_I>0\).
Multiplying a rational form satisfying (1) by a positive integer clearing its denominators changes \(G,h,B\) by the same factor and leaves \(C,R,A,P,u,s,t\) unchanged.

We use the [root formula in the common contract](../tasks/Yin_T_G0002_v1.md#original-question) with natural logarithms, also for rational coefficients.
For a nonzero polynomial \(F\) the total logarithmic Mahler measure is
\[
         m(F)=\log|\operatorname{lc}F|
                  +\sum_{F(\alpha)=0}\log\max(1,|\alpha|),
\]
counting algebraic multiplicities.
This agrees with the [torus convention of Deninger](../audits/literature/Den09/Yin_U001.md#mahler-measure), Den09, arXiv:0905.0604v1, §1, pp. 1–2.
We use only the measure convention from that source.
Let \(q\) be the least positive integer for which \(qP\) has integer coefficients.

**(i)** Both \(S\) and \(R\) preserve \(G\), and \(Rv=v+u\).
If \(C\) is integral then \(A\) is integral and unimodular.
Every input in (1)–(2) satisfies
\[
  0\le m(P)\le\operatorname{arcosh}t,\qquad
  P(1)\ne0\ \Longrightarrow\ m(P)>0,\qquad
  m(qP)=\log q+m(P).                                                    \tag{3}
\]
Thus integral characteristic polynomials with \(P(1)\ne0\) and \(s/n\to0\) would give arbitrarily small positive total measures.

**(ii)** Suppose \(k\) is odd and \(G=a\mathrm{Id}-bvv^\top\) with positive integers \(a,b\) satisfying \(bk<a<bn\).
Then \(P(1)<0\) and
\[
               t-1\ge\frac{1}{2q(q+1)}.                               \tag{4}
\]
For every positive integer \(q\) and every odd \(k\ge1\) the [equally spaced sets](#equality) attain (4) with that least denominator.
They have \(0<m(P)\le\log(1+1/q)\).
In the entire scalar family of (ii) an absolute positive lower bound for \(m(P)\) holds when \(q=1\).

**(iii)** Consider any sequence of inputs in (1)–(2) with \(C\) integral and \(s/n\to0\).
For any choice of shifts \(j\) along the sequence such that \(S^jRv\ne Rv\), one has
\[
 \begin{aligned}
      \operatorname{rank}(R S^j R S^{-j}-\mathrm{Id})
          &\longrightarrow\infty,\\
      \operatorname{rank}(R S^j R S^{-j}-\mathrm{Id})
          &\le 2|\{i\in I:i+j\notin I\}| .
 \end{aligned}                            \tag{5}
\]
In particular the number of cyclic runs of \(I\) tends to infinity.

**(iv)** If \(C\) is integral and all off-diagonal entries of \(G\) are nonpositive, then \(s/n\) is bounded below by an absolute positive constant.
Parts (iii) and (iv) allow every \(k\) in (2) and impose no condition on \(P(1)\).

<a id="projection"></a>
## The reflection in the orthogonal complement of the chosen coordinates

Let \(E_I\) be the subspace supported on \(I\).
Its \(G\)-orthogonal projection \(\Pi_I\) is defined since \(B>0\).
For \(x\) the equations \([e_i,x-\Pi_Ix]=0\) for \(i\in I\) give
\[
           (\Pi_Ix)_I=x_I+B^{-1}G_{IJ}x_J,\qquad
           (\Pi_Ix)_J=0.
\]
Thus \(R=\mathrm{Id}-2\Pi_I\) negates \(E_I\) and fixes its \(G\)-orthogonal complement.
The two summands are orthogonal, so \(R^2=\mathrm{Id}\) and \(R^\top G R=G\).
Circulant symmetry gives \(S^\top G S=G\).
If \(C\) is integral then \(R\) and \(S\) have integral inverses, which proves the assertion about \(A\).

The rows of (1) on \(I\) give \(B\mathbf1_I+G_{IJ}\mathbf1_J=-h\mathbf1_I\).
Multiplying by \(-2B^{-1}\) gives the row sums of \(C\).
Using \(Bu_I=2h\mathbf1_I\) for the last equality yields
\[
 C\mathbf1_J=2\mathbf1_I+u_I,\qquad Rv=v+u,\qquad
 [v,u]=-hs,\qquad [u,u]=u_I^\top B u_I=2hs.                            \tag{6}
\]
Since \(Sv=v\) and \([v,v]=-nh\), we have
\[
              -\frac{[v,Av]}{nh}=-\frac{[v,Rv]}{nh}=t .
\]

<a id="expansion"></a>
## Displacement of the negative line and all exterior roots

Put \(e=v/\sqrt{nh}\) and use coordinates \(x=\alpha e+y\), \(y\in v^\perp\).
Write \(|y|_G^2=[y,y]\) there and give the full space the Euclidean norm with square \(\alpha^2+|y|_G^2\).
In these coordinates the form has square \(-\alpha^2+|y|_G^2\).
The future timelike cone is \(\alpha>|y|_G\) and its closure is \(\alpha\ge|y|_G\).
An isometry \(Q\) of \(G\) with \(c_Q=-[e,Qe]>0\) preserves the future cone, since this cone is the connected component of \([x,x]<0\) containing both \(e\) and \(Qe\).
Write \(Qe=c_Qe+w\) with \(w\in v^\perp\).
Then \(c_Q^2=1+|w|_G^2\), so \(c_Q\ge1\) with equality exactly when \(Qe=e\).
We measure the displacement of \(e\) by \(\operatorname{arcosh} c_Q\).

We give the one-dimensional negative block calculation of the [hyperbolic cosine-sine decomposition](../audits/literature/Hig03/Yin_U001.md#compression) directly.
It is the case \(p=1\), \(q=n-1\) of Higham, Hig03, [Manchester edition](../audits/literature/Hig03/readme.md#edition), Theorem 3.2 and (3.2)–(3.3), pp. 6–7, upon reversing the sign of the form.
Here \(p,q\) refer only to Higham's block sizes.
For \(w\ne0\) the isometry acting on the ordered pair \(e,w/|w|_G\) by
\[
                   \begin{pmatrix}c_Q&|w|_G\\|w|_G&c_Q\end{pmatrix}
\]
and fixing the orthogonal complement takes \(e\) to \(Qe\).
It preserves the form on the plane because \(c_Q^2-|w|_G^2=1\).
For \(w=0\) use the identity.
Composing \(Q\) on the left with the inverse of this isometry gives an isometry fixing \(e\), hence an orthogonal map for the chosen Euclidean norm.
The displayed matrix has positive eigenvalues \(c_Q\pm\sqrt{c_Q^2-1}\), so
\[
                 \|Q\|=\|Q^{-1}\|=\exp(\operatorname{arcosh}c_Q).       \tag{7}
\]

Consider the real invariant subspace of \(Q\) corresponding to all eigenvalues of modulus greater than one.
It is totally isotropic by the [expanding subspace argument of C959 v6](Yin_C_G0959_v6.md#signature).
Indeed inverse powers tend to zero on it, so invariance makes every pairing on it zero.
Its dimension is the exterior root count with multiplicity, since its complexification is the conjugation-invariant sum of the corresponding generalized eigenspaces.
Projection onto \(\mathbb R e\) is injective there by positivity on \(v^\perp\).
Hence there is at most one exterior root counted with multiplicity.
Applying (7) to \(A\) with \(c_A=t\) bounds the full sum in (3).

<a id="fixed"></a>
## A fixed vector when the spectrum is on the circle

Suppose the \(G\)-isometry \(Q\) preserves the future cone and has no eigenvalue outside the unit circle.
Taking determinants in \(Q^\top GQ=G\) gives \(|\det Q|=1\), forcing every eigenvalue to have modulus one.
For \(0<\rho<1\) take
\[
                b_\rho=\sum_{l\ge0}\rho^l Q^l e,\qquad
                a_\rho=-[e,b_\rho].
\]
The series converges because the powers of each Jordan block grow at most polynomially in \(l\) for this fixed matrix.
Every \(Q^l e\) belongs to the future cone and has square \(-1\), so its coefficient of \(e\) is at least one.
Thus \(a_\rho\ge(1-\rho)^{-1}\), and the triangle inequality puts \(b_\rho/a_\rho\) in the compact set \(\{e+y:y\in v^\perp,\ |y|_G\le1\}\).
Taking a convergent subsequence as \(\rho\) tends up to one in
\[
               (\mathrm{Id}-\rho Q)b_\rho/a_\rho=e/a_\rho
\]
gives a vector \(f=e+y\) in that set with \(Qf=f\).
If \(x=\alpha e+z\) with \(z\in v^\perp\) satisfies \([x,f]=0\), then \(\alpha=[z,y]\) and \(\alpha^2\le |z|_G^2|y|_G^2\le |z|_G^2\).
Thus \([x,x]\ge0\).
Since \([f,(Q-\mathrm{Id})x]=[Q^{-1}f-f,x]=0\) for all \(x\), the form is nonnegative on \(\operatorname{im}(Q-\mathrm{Id})\).
This includes the case \([f,f]=0\).

For \(Q=A\), the fixed vector would imply \(P(1)=0\), proving the strict positivity test in (3).
The root formula gives the last identity of (3) since \(P\) is monic.
In fact \(qP\) is primitive because any common divisor greater than one would divide \(q\) and reduce the clearing integer.

<a id="scalar"></a>
## The value at one and the coefficient below the leading term

Assume the hypotheses of (ii).
On \(v^\perp\) the matrix \(G\) acts by \(a\), and \(h=bn-a>0\).
The block \(B=a\mathrm{Id}_I-b\mathbf1_I\mathbf1_I^\top\) acts by \(a-bk>0\) on \(\mathbf1_I\) and by \(a\) on its orthogonal complement.
It follows that
\[
  C=c\mathbf1_I\mathbf1_J^\top,\qquad c=\frac{2b}{a-bk},\qquad
  u_I=\frac{2(bn-a)}{a-bk}\mathbf1_I.
\]
Let \(D\) be diagonal with entries \(-1\) on \(I\) and \(1\) on \(J\).
For \(T=SD\) one has
\[
             A=T+cS v_I v_J^\top,\qquad T^n=-\mathrm{Id}.
\]
Indeed a full turn of the signed shift encounters exactly \(k\) minus signs.
The vectors \(e_0,Te_0,\ldots,T^{n-1}e_0\) form a signed coordinate basis, with \(T^n e_0=-e_0\), so \(\det(z\mathrm{Id}-T)=z^n+1\).

For the rank-one formula see the matrix determinant lemma in [Klee and Stamps, KS20](../audits/literature/KS20/readme.md#rank-one), arXiv:1903.04973v2, §2, p. 4, immediately before Lemma 1.
For an invertible matrix \(M\), factoring out \(M\) and expanding in columns gives
\[
          \det(M+xy^\top)=\det M\,(1+y^\top M^{-1}x),
\]
since replacing just column \(i\) of the identity contributes \(y_i(M^{-1}x)_i\) and all terms with two columns proportional to \(M^{-1}x\) vanish.
Take \(M=z\mathrm{Id}-T\), \(x=-cSv_I\) and \(y=v_J\) for real \(z\) with \(z^n+1\ne0\).
The identity
\[
  (z\mathrm{Id}-T)\sum_{d=0}^{n-1}z^{n-1-d}T^d
              =z^n\mathrm{Id}-T^n=(z^n+1)\mathrm{Id}
\]
gives the inverse after division by \(z^n+1\).
Since the calculation holds for infinitely many \(z\), substitution gives the polynomial identity
\[
          P(z)=z^n+1-c\sum_{d=0}^{n-1}z^{n-1-d}v_J^\top T^d S v_I .   \tag{8}
\]
At \(z=1\) we have \((\mathrm{Id}-T)v=2S v_I\), so the inverse in the determinant formula sends \(S v_I\) to \(v/2\).
Consequently \(P(1)=2(1-c v_J^\top v/2)\).
The coefficient at \(z^{n-1}\) in (8) uses exactly the \(r=|\{i\in I:i+1\in J\}|\) ends of the cyclic runs.
This gives
\[
 \begin{aligned}
 P(1)&=2-c(n-k)=-x_0,\qquad x_0=\frac{2(bn-a)}{a-bk}>0,\\
 \bigl[z^{n-1}\bigr]P&=-cr,\qquad t-1=\frac{kx_0}{n}.
 \end{aligned}                                                         \tag{9}
\]
In particular \(P(1)<0\) and \(P(z)\to+\infty\) as \(z\to+\infty\), so \(P\) has a real root greater than one.

Both \(qx_0\) and \(qcr\) are positive integers.
Using \(r\le k\) gives \(1/c\le qk\), hence \(n-k=(x_0+2)/c\le qk(x_0+2)\).
It follows that
\[
          t-1\ge\frac{x_0}{1+q(x_0+2)}
                \ge\frac{1}{2q(q+1)},
\]
since the middle expression increases with \(x_0\) and \(x_0\ge1/q\).

<a id="equality"></a>
## Equally spaced sets at each denominator

Fix integers \(q\ge1\) and odd \(k\ge1\).
Set
\[
  L=2q+2,\qquad n=Lk,\qquad a=(L-1)k,\qquad b=1,\qquad
  I=\{0,L,\ldots,(k-1)L\}.
\]
Then \(k<a<n\), \(h=k\), \(c=1/(qk)\), \(x_0=1/q\) and \(t-1=1/(qL)\).
To see that \(q\) is the least clearing integer, write \(d=lL+j\) in (8), with \(0\le l<k\) and \(0\le j<L\).
Starting at \(i\in I\), the vector \(T^d S e_i\) ends at \(i+1+d\) with sign \((-1)^l\), since exactly \(l\) indices among \(i+1,\ldots,i+d\) lie in \(I\).
Its endpoint lies in \(J\) precisely when \(j<L-1\).
Thus the inner scalar in (8) is \(k(-1)^l\) for \(0\le j\le L-2\) and zero otherwise.
For each \(l\) the powers \(n-1-d\) with a nonzero contribution range from \(L(k-1-l)+1\) to \(L(k-1-l)+L-1\).
The polynomial \(\sum_{l=0}^{k-1}(-1)^l z^{L(k-1-l)}\) equals \((z^n+1)/(z^L+1)\) since \(k\) is odd.
Collecting powers of \(z\) gives
\[
         P(z)=\left(z^L+1-\frac1q\sum_{j=1}^{L-1} z^j\right)
                                \frac{z^n+1}{z^L+1}.                    \tag{10}
\]
The quotient is monic integral with all roots on the unit circle.
Consequently \(qP\) is integral, and \(P(1)=-1/q\) forces every clearing integer to be divisible by \(q\).
This proves attainment in (4).
Since \(\cosh\log(1+1/q)=1+1/(2q(q+1))\), (3) gives
\[
         0<m(P)\le\log(1+1/q),\qquad
         \log q<m(qP)\le\log(q+1).
\]
Here \(\operatorname{arcosh}t=\log(1+1/q)\) is the displacement of \(e\) under \(A\).
The estimate of \(m(P)\) in (3) may lose information.
For \(q=1\) and \(k>1\), this gives integral coefficients of \(P\) with nonintegral entries \(1/k\) in \(C\).

<a id="comparison"></a>
## The lower bound for integral characteristic polynomials in the scalar family

For all the data of (ii) with \(q=1\), apply the [periodic comparison in C904 v185](Yin_C_G0904_v185.md#statement) to \(A,T\) with respective forms \(G,a\mathrm{Id}\).
The [adopted argument](Yin_C_G0904_v185.md#decision-finite-order-rank-adopted) allows different nonsingular Hermitian forms and monic integral characteristic polynomials, as checked in [R562 v1886](../audits/reviews/Yin_R_G0562_v1886.md#finding).
Both matrices are invertible, \(T^{2n}=\mathrm{Id}\), and \(T\) preserves the indicated positive form as a signed permutation.
The difference \(A-T=cS v_I v_J^\top\) and the form difference \(-bvv^\top\) each have rank one.
The negative indices are one and zero.
Equation (9) and the expanding subspace argument give exactly one exterior root.
The parameters in that estimate are therefore \(K=1+3+2+4=10\) and \(J=1\), where \(J\) there denotes the exterior count.
Writing \(b_*,s_*>0\) for its absolute constants gives
\[
      m(P)\ge \min\left\{e^{-\max\{s_*,100\}},\,\frac{b_*}{100\log 2}\right\}.
\]
This lower bound on the measure is independent of \(t\).

<a id="rank"></a>
## The displacement and spectrum of the commutator

Consider a sequence as in (iii), allowing all the matrices and the shift \(j\) to vary.
Write \(U=R S^j R S^{-j}\).
The isometries \(R,S\) preserve the future cone by (6) and \(Se=e\).
Writing \(Re=te+w\) as in the [expansion calculation](#expansion), we obtain
\[
  c_U=-[e,Ue]=-[Re,S^j Re]=t^2-[w,S^j w],\qquad |w|_G^2=t^2-1 .
\]
Since \(S^j Rv\ne Rv\), the two vectors \(w,S^j w\) differ and have equal length in the positive space \(v^\perp\).
Their inner product is strictly less than \(|w|_G^2\) and at least \(-|w|_G^2\).
Since \(t=1+s/n\), this gives
\[
                         1<c_U\le 2t^2-1\longrightarrow1.               \tag{11}
\]

Suppose along a subsequence that \(\ell=\operatorname{rank}(U-\mathrm{Id})\le b_0\) for a fixed integer \(b_0\).
The matrix \(U\) is integral with integral inverse.
The eigenspace at one has dimension \(n-\ell\), so
\[
                    \frac{\det(z\mathrm{Id}-U)}{(z-1)^{n-\ell}}
\]
is an integral monic polynomial of degree \(\ell\) by division by a monic polynomial.
All its roots have moduli between \(\exp(-\operatorname{arcosh}c_U)\) and \(\exp(\operatorname{arcosh}c_U)\) by (7) for \(U\) and its inverse.
For large indices the moduli are at most two, bounding every coefficient in terms of \(b_0\) by the elementary symmetric sums.
Only finitely many such integer polynomials can occur.
By (11) every root of every polynomial that occurs infinitely often lies on the unit circle.
Hence eventually every eigenvalue of \(U\) lies on that circle.

<a id="atom"></a>
## An integer moment sequence with a mass approaching one from below

For the remaining indices of the subsequence put \(W=2\mathrm{Id}-U-U^{-1}\).
Using \(U^\top G=GU^{-1}\) and the [fixed vector argument](#fixed) gives
\[
              GW=(U-\mathrm{Id})^\top G(U-\mathrm{Id})\ \ge0.          \tag{12}
\]
Indeed the image of \(U-\mathrm{Id}\) lies in a subspace on which \(G\) is nonnegative.
At most \(\ell\) eigenvalues of \(U\), counted with multiplicity, differ from one.
Triangularization gives \(0\le\operatorname{tr} W\le4b_0\), since each eigenvalue \(\lambda\) contributes \(2-2\operatorname{Re}\lambda\).
Neither step requires diagonalizability.

Use the ordinary coordinate Hermitian product \(x^*y\) on \(\mathbb C^n\) in the following trace calculation, with a star denoting conjugate transpose.
For each \(\zeta^n=1\), let \(F_\zeta\) be the orthogonal projector onto the \(\zeta\)-eigenspace of the full shift \(S\).
The projectors sum to the identity since \(S\) is unitary, and all the eigenspaces have dimension one since \(\det(z\mathrm{Id}-S)=z^n-1\).
Write \(w_\zeta=\operatorname{tr}(W F_\zeta)\).
For \(\zeta\ne1\) choose a vector \(x\) on this complex line with \(x^*x=1\), so \(F_\zeta=xx^*\).
Then \(v^\top x=v^\top Sx=\zeta v^\top x\), so the real and imaginary parts of \(x\) lie in \(v^\perp\).
As \(G\) commutes with \(S\), one has \(Gx=\gamma_\zeta x\), with \(\gamma_\zeta=x^*Gx>0\) by (1).
Hence
\[
                  w_\zeta=x^*Wx=\gamma_\zeta^{-1}x^*GWx\ge0
\]
by (12).
At \(\zeta=1\), \(F_1=vv^\top/n\) and
\[
     \frac{v^\top Uv}{n}=-\frac{[v,Uv]}{nh}=c_U,\qquad
     \frac{v^\top U^{-1}v}{n}=c_U,\qquad w_1=2-2c_U .
\]
Here \(Gv=-hv\) gives the first identity and \([v,U^{-1}v]=[Uv,v]\) gives the identity for the inverse.

With \(\delta_\zeta\) the unit point mass at \(\zeta\), form
\[
       \nu=\delta_1+\sum_{\zeta^n=1}w_\zeta\delta_\zeta,\qquad
       \int z^l\,d\nu(z)=1+\operatorname{tr}(W S^l)\in\mathbb Z
                          \quad(l\in\mathbb Z).                        \tag{13}
\]
The identity follows from \(S^l=\sum_\zeta\zeta^l F_\zeta\) and integrality from the integer entries of \(W\) and every \(S^l\).
The measure has mass \(1+\operatorname{tr}W\le1+4b_0\).
Its atom at one has mass \(1-2(c_U-1)\), which is eventually positive and tends to one strictly from below by (11).
Thus for all sufficiently late indices \(\nu\) is a positive measure.

Apply [C345 v6](Yin_C_G0345_v6.md#statement) with mass bound \(1+4b_0\) and endpoint one.
The [one-sided isolation result](Yin_C_G0345_v6.md#decision-atom-reviewed) supplies an \(\eta>0\) depending only on \(b_0\) such that these positive measures with integer moments have no identity mass in \((1-\eta,1)\), uniformly in \(n\).
This contradicts (11) and (13).
The [review in R562 v6](../audits/reviews/Yin_R_G0562_v6.md#atom-isolation-review) covers those quantifiers and the Fourier convention.
The underlying external input in [the coset argument](Yin_C_G0345_v6.md#cosets) is [Sanders, San20, Theorem 1.1](../audits/literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm), arXiv:1610.07092v5, §1, pp. 1–2.
The recorded inspection compares the preprint and published statements and uses the signed sum of coset indicators with a uniform bound on the number of terms.
That inspection leaves the proof of Sanders's theorem outside its scope.

<a id="runs"></a>
## Counting indices that leave a set

The isometry \(S^j\) carries \(E_I\) onto \(E_{I+j}\), so \(S^j R S^{-j}=\mathrm{Id}-2\Pi_{I+j}\).
Consequently \(U-\mathrm{Id}=2R(\Pi_I-\Pi_{I+j})\).
The intersection \(E_{I\cap(I+j)}\) is positive definite for \(G\).
Split it off \(G\)-orthogonally inside each of \(E_I,E_{I+j}\).
Its \(G\)-orthogonal projection occurs as the same summand of both projections.
After subtracting it, each remaining projection has rank \(k-|I\cap(I+j)|\).
Translation by \(j\) identifies \(\{i\in I:i+j\in I\}\) with \((I+j)\cap I\).
Subadditivity of rank now gives the upper bound in (5).
For \(j=1\) the vector \(u\) is nonzero and supported on a proper set, so \(Rv=v+u\) is not fixed by \(S\).
The number of indices counted for this shift equals the number of cyclic runs, proving the last assertion of (iii).

<a id="components"></a>
## Signs of the boundary columns on a connected component

Assume the hypotheses of (iv).
Join \(i\) to \(j\) when \(i\ne j\) and \(G_{ij}<0\).
The graph on all \(n\) coordinates is connected.
Otherwise each component indicator would be an eigenvector of \(G\) with eigenvalue \(-h\), since all entries between components vanish and each row sums to \(-h\).
Subtracting two such indicators after dividing each by the size of its component would give a nonzero vector in \(v^\perp\) with eigenvalue \(-h\), contrary to (1).

Fix a connected component \(K\) of the induced graph on \(I\).
Write \(p=|K|\), let \(\partial K\) be the set of its neighbours outside \(K\), and put \(b=|\partial K|\).
Then \(\partial K\subseteq J\), and \(b\ge1\) by connectedness of the full graph.
Use (2) with \(K\) in place of \(I\), writing
\[
  \begin{aligned}
    B_K&=G_{KK},& C_K&=-2 B_K^{-1}G_{K,K^c},\\
    y_K&=2h B_K^{-1}\mathbf1_K,& y_{K^c}&=0,\qquad s_K=v^\top y.
  \end{aligned}
\]
Write \(R_K\) for the corresponding reflection.
The matrix \(B\) is block diagonal over these components, and \(G_{K,I\setminus K}=0\).
Thus \(B_K>0\), \(C_K\) consists of the rows of \(C\) on \(K\) and zero columns on \(I\setminus K\), and \(R_K\) is integral.
Also \(u\) is the sum of the vectors \(y\) from the components, and every \(s_K\) is positive by (2).
In particular \(s_K\le s\).

Every entry of \(B_K^{-1}\) is strictly positive.
Indeed take \(\lambda\) larger than the largest eigenvalue of \(B_K\) and set \(N=\mathrm{Id}_K-B_K/\lambda\).
Its off-diagonal entries are nonnegative, and \(N_{ii}>0\) since the Rayleigh quotient of \(B_K\) at each coordinate vector is less than \(\lambda\).
The eigenvalues of \(N\) lie in \((0,1)\) by positivity of \(B_K\), so \(B_K^{-1}=\lambda^{-1}\sum_{l\ge0}N^l\).
A path inside \(K\) gives a positive term in the corresponding entry of a power of \(N\), and the zeroth power covers the diagonal.

It follows that \(y_i>0\) for \(i\in K\).
Every column of \(C_K\) on \(\partial K\) has strictly positive integer entries, since the corresponding column of \(-G_{K,K^c}\) is nonnegative and nonzero.
All other columns vanish.
By (6) on \(K\), the entries of \(y_K=C_K\mathbf1_{K^c}-2\mathbf1_K\) are integers satisfying
\[
                         y_i\ge\max(1,b-2)\quad(i\in K).                \tag{14}
\]
Put \(w=-Gy/h\).
The equation for \(B_K y_K\) gives \(w_i=-2\) on \(K\), and symmetry gives
\[
       w_{K^c}=-2G_{K^c,K}B_K^{-1}\mathbf1_K=C_K^\top\mathbf1_K .
\]
Thus \(w_j\ge p\) on \(\partial K\) and \(w_j=0\) outside \(K\cup\partial K\).
Since \(v^\top w=v^\top y=s_K\) by (1), the sum on \(\partial K\) is \(s_K+2p\).

<a id="crossings"></a>
## Counting crossings of the boundary by one shift

Write \(y=(s_K/n)v+z\) with \(z\in v^\perp\).
By (6) on \(K\), \([y,y]=2hs_K\), so \([z,z]=2hs_K+hs_K^2/n\).
Since \(S\) fixes \(v\) and acts isometrically on the positive complement, for every shift \(l\) we have
\[
      [y,S^l y]=-\frac{hs_K^2}{n}+[z,S^l z]
                          \ge-2hs_K-\frac{2hs_K^2}{n}.
\]
Since \(w=-Gy/h\), we have
\[
  \sum_i y_i w_{i+l}=(S^l y)^\top w=-[y,S^l y]/h .
\]
Thus
\[
   \sum_{i\in K}y_i(2+w_{i+l})
       =2s_K-\frac{[y,S^l y]}{h}
       \le D s_K,\qquad D=4+2s_K/n .                                  \tag{15}
\]
All summands are nonnegative.
Choose \(l\) sending an index of maximal \(y_i\) on \(K\) to an index of maximal \(w_j\) on \(\partial K\).
The maxima are at least the respective means \(s_K/p\) and \((s_K+2p)/b\).
Keeping that term in (15) gives
\[
       \frac{s_K}{p}\left(2+\frac{s_K+2p}{b}\right)\le D s_K,
                      \qquad s_K\le Dpb.                              \tag{16}
\]

Now choose an edge from \(i_0\in K\) to \(i_0+j\notin K\).
By circulant symmetry every pair \(i,i+j\) is an edge.
For \(r=|\{i\in K:i+j\notin K\}|\) we therefore have \(r\ge1\), and every one of these \(r\) endpoints lies in \(\partial K\).
By (14)–(16),
\[
        r\,\max(1,b-2)(p+2)\le D s_K\le D^2pb,\qquad r\le3D^2,
\]
where \(b\le3\max(1,b-2)\) for every positive integer \(b\).
Also \(S^j R_Kv\ne R_Kv\) because \(R_Kv=v+y\) and the support of \(y\) is exactly \(K\).

If (iv) failed, a sequence with \(s/n\to0\) would have \(s_K/n\to0\) for any choice of one component at each index.
The chosen shifts would give ranks at most \(2r\le6D^2\), with \(D\to4\), contradicting (5) for these integral reflections.
The moment argument uses the full shift \(S\) in (13) even when the edge step \(j\) has a common divisor with \(n\).
This proves (iv).

<a id="limits"></a>
## What remains for a signed form

The sufficient condition in (3) requires integrality of \(P\), an exterior root and a vanishing displacement bound on the same inputs.
The choice \(P(1)\ne0\) certifies the exterior root.
The scalar examples in (10) with \(q\to\infty\) lose the small measure on clearing denominators.
For integral reflections, (iii) and (iv) obstruct small displacement without giving a lower bound on \(m(P)\) from a lower bound on \(s/n\).
With positive off-diagonal entries the argument supplies no general sign for the inverse of the principal block or for the boundary columns used in (14)–(16).
For such forms the arithmetic choice of \(B,G_{IJ}\) giving integral \(C\), \(s/n\to0\) and \(P(1)\ne0\) remains open here.
Integrality of \(P\) alone also leaves the integrality of the commutator moments in (13) to be justified.

## Assessment history

### Decision circulant-reflection

| Field | Value |
| --- | --- |
| date | 2026-12-30T06:47 |
| status | proved |
| reason | I adopt parts (i) through (iv) after R2823. I checked the cone argument, the scalar polynomial and its least denominator, the two distinct uses of integrality and the component argument. The scalar comparison uses the adopted periodic estimate with rank one in the two differences. The other obstructions use an integral reflection. A lower bound for displacement alone gives no lower bound for the measure. I have no general exclusion of a signed form or construction with integral characteristic polynomial and vanishing displacement. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C991 v1](#statement) | Sufficient conditions for small positive total measure, an attained denominator bound and obstructions to shrinking displacement. |
| argument | [Reflection](#projection) | Orthogonal splitting and displacement vector. |
| argument | [Exterior spectrum](#expansion) | Norm after changing the sign on the negative line and the dimension of the expanding space. |
| argument | [Fixed vector](#fixed) | Resolvent argument allowing a nondiagonalizable isometry. |
| argument | [Scalar form](#scalar) | Two necessary coefficient constraints and their joint lower bound. |
| argument | [Sharpness](#equality) | Explicit characteristic polynomial for each least denominator. |
| argument | [Integral scalar outputs](#comparison) | Periodic comparison with two rank-one differences. |
| argument | [Commutator](#rank) | Bounded rank and finiteness of possible spectra. |
| argument | [Moments](#atom) | Nonnegative weights away from one and exclusion by isolation. |
| argument | [Translation](#runs) | The shared orthogonal summand and the upper bound for the rank. |
| argument | [Signs](#components) | Individual integral reflections and the boundary columns. |
| argument | [Exit count](#crossings) | An edge step with bounded rank moving the negative line. |
| argument | [Scope](#limits) | Integral matrices, integral polynomials and signed entries. |
| dependency | [C904 v185](Yin_C_G0904_v185.md#statement) | Rank estimate for a finite-order comparison with integral characteristic polynomials. |
| dependency | [C345 v6](Yin_C_G0345_v6.md#statement) | Isolation of the identity mass for a prescribed mass bound. |
| support | [C959 v6](Yin_C_G0959_v6.md#signature) | Expanding subspace argument proved directly in this setting. |
| support | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Root formula with leading coefficient and multiplicities. |
| support | [Hig03](../audits/literature/Hig03/Yin_U001.md#compression) | Attribution for the two-dimensional block calculation. |
| support | [KS20](../audits/literature/KS20/readme.md#rank-one) | Attribution for the determinant identity proved in the scalar calculation. |
| support | [R562 v1886](../audits/reviews/Yin_R_G0562_v1886.md#finding) | Review of the periodic estimate with the stated prior contribution to underlying material. |
| support | [R562 v6](../audits/reviews/Yin_R_G0562_v6.md#atom-isolation-review) | Independent review of the mass theorem. |
| support | [San20](../audits/literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Uniform finite-group theorem used by the mass bound at the inspected statement scope. |
| review | [R2823](../audits/reviews/Yin_R_G2823_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-circulant-reflection)
