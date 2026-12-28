---
author: Yin
---

# Products of integral involutions for two positive forms differing by a square

<a id="origin"></a>
## Finding a polynomial without prescribing its coefficients

On 28 December 2026 UTC I proposed this construction as a strategy delegate for Sheng Yin and developed the following argument in working draft D60 under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [strict decrease in C957 v1](Yin_C_G0957_v1.md#large) leaves the simultaneous requirements of an integral characteristic polynomial and positive measure.
Here two integral involutions preserve different positive forms, and the change of form controls the entire measure of their product.
This permits a search starting from the forms.
The [involutions of C579 v1](Yin_C_G0579_v1.md#statement) preserve one common symmetric form which may be indefinite.
The [minimum comparison of C926 v48](Yin_C_G0926_v48.md#involutions) imposes an integral sign involution for an invariant form.
Neither condition is imposed below.

<a id="statement"></a>
## The cost of the two forms

Let \(d\ge1\), let \(H\) be a positive definite symmetric integer matrix of size \(d\), and take \(v\in\mathbb Z^d\), written as a column.
Take \(S,T\in\mathrm{GL}_d(\mathbb Z)\) satisfying
\[
 S^2=T^2=I,\qquad S^\top H S=H,\qquad
 T^\top(H+vv^\top)T=H+vv^\top .                                      \tag{1}
\]
Allow the identity as an involution.
Set \(A=ST\), write \(\chi_A(X)=\det(XI-A)\), and put
\[
        h=v^\top H^{-1}v,\qquad
        c=\tfrac12\log(1+h)=\tfrac12\log\frac{\det(H+vv^\top)}{\det H}.
\]
Here \(m\) denotes the total logarithmic Mahler measure with natural logarithms and all multiplicities.
An exterior root or eigenvalue has modulus greater than one.
Then
\[
                     m(\chi_A)\le c .                                  \tag{2}
\]
For each fixed monic integral \(P\) of positive degree with \(P(0)=\pm1\) and \(X^{\deg P}P(1/X)=\pm P(X)\),
\[
                \inf_{(1),\ \chi_A=P} c=m(P).                          \tag{3}
\]
This includes reducible polynomials and arbitrary multiplicities.
The infimum is unchanged if one restricts to the [two reversals](#chain) below.
For \(m(P)>0\) the infimum in (3) is never attained with rational \(H,v\).
The infimum over (1) with \(m(\chi_A)>0\) is [exactly the infimum for all integer polynomials of positive measure](#contract).

<a id="bound"></a>
## An estimate on every exterior power

The determinant formula in the definition of \(c\) follows on factoring out \(H^{1/2}\) on both sides.
From (1),
\[
      A^\top H A=H+vv^\top-(T^\top v)(T^\top v)^\top\le H+vv^\top .
\]
Consequently \(H^{1/2}AH^{-1/2}\) has at most one singular value greater than one, and that value is at most \(\sqrt{1+h}\).
Indeed its squared norm on the orthogonal complement of \(H^{-1/2}v\) is at most one, and its squared operator norm is at most \(1+h\).
Every exterior power therefore has operator norm at most \(\sqrt{1+h}\), by the [singular value formula of C926 v1](Yin_C_G0926_v1.md#statement).
The product of all exterior eigenvalues of \(A\), counted with multiplicity, is an eigenvalue on the corresponding exterior power by triangularization.
This proves (2), even for real \(H,v\) and without any assumption of diagonalizability.
The integral characteristic polynomial and the unit determinant in absolute value follow from \(S,T\in\mathrm{GL}_d(\mathbb Z)\).
There is no implication from \(h>0\) alone to \(m(\chi_A)>0\).

For the strictness, \(e^{2m(\chi_A)}\) is the product of \(\lambda\bar\lambda\) over exterior eigenvalues \(\lambda\).
Every factor is an algebraic unit since \(A\) and \(A^{-1}\) are integral.
A rational algebraic unit is \(1\) or \(-1\).
Thus if \(m(\chi_A)>0\), this product cannot equal the rational number \(1+h\) for rational \(H,v\).

<a id="chain"></a>
## Two integral reversals and the exact infimum

Take \(P\) as in (3) and \(d=\deg P\).
In \(R=\mathbb Z[X]/(P)\) write \(x_j\) for the column of \(X^j\) in the ascending power basis and \(B\) for multiplication by \(X\).
The constant term makes \(X\) a unit.
The reciprocal identity makes substitution of \(X^{-1}\) for \(X\) an involution \(J\) of \(R\), also when \(P\) has repeated roots.
For \(N\ge d\) put
\[
  S^\top=B^{N-1}J,\qquad T^\top=B^N J,\qquad
  H_N=\sum_{j=0}^{N-1}x_jx_j^\top,\qquad v=x_N .
\]
These two involutions reverse the first \(N\) and the first \(N+1\) columns, respectively.
They satisfy (1) with \(H=H_N\), since the first \(d\) columns form a basis.
Also \((ST)^\top=B\), so \(\chi_{ST}=P\).

Set \(D_N=\det H_N\) and \(h_N=x_N^\top H_N^{-1}x_N\).
The quotient \(D_{N+1}/D_N=1+h_N\) is nonincreasing because \(H_{N+1}=BH_NB^\top+x_0x_0^\top\) and \(x_{N+1}=Bx_N\).
For squarefree \(P\), convergence to \(e^{2m(P)}\) is already [C209 v1, part B](Yin_C_G0209_v1.md#statement), with the [constructor's review](../audits/reviews/Yin_R_G0502_v1.md#orbit-gram-current-finding).
Here is a direct upper bound allowing multiple roots.
Fix a complex change of coordinates \(U\) putting \(B\) into Jordan form.
Each coordinate of \(Ux_j\) in a block with eigenvalue \(\lambda\) has absolute value at most
\[
                    C_P(1+j)^{d-1}\max(1,|\lambda|)^j
\]
by the binomial expansion of the block, since \(\lambda\ne0\).
Hadamard's inequality for the Gram matrix \(UH_NU^*\) gives
\[
   |\det U|^2D_N\le C'_P N^{d(2d-1)}\exp\big(2(N-1)m(P)\big).
\]
Thus \(\limsup_N N^{-1}\log D_N\le 2m(P)\).
By (2) the nonincreasing increments \(\log D_{N+1}-\log D_N\) are at least \(2m(P)\).
Their limit equals \(2m(P)\) by averaging, proving (3).
This argument supplies no window uniform in \(P\).

<a id="contract"></a>
## The unrestricted infimum

Write \(\ell=\inf_{0<m(f)}m(f)\) over all nonzero integer polynomials and let \(\ell'\) be the infimum of \(c\) over (1) with \(m(\chi_A)>0\).
By (2), \(\ell\le\ell'\).
For the reverse inequality one can work below \(\log\theta\), where \(\theta>1\) solves \(\theta^3-\theta-1=0\).
Indeed \(R_0(t)=t^4-4t^2-t+1\) has signs \(+,-,+,-,-,+\) at \(-2,-1,0,1,2,269/130\), respectively.
Hence it has three roots in \((-2,2)\) and one in \((2,269/130)\).
Since \(269/130=13/10+10/13\) and \(13/10<\theta\), the reciprocal lift \(X^4R_0(X+X^{-1})\) has positive measure below \(\log\theta\).
For each \(f\) with \(0<m(f)<\log\theta\), choose the smallest \(d\) at which the positive minimum through \(\deg f\) is attained.
The [record reduction of C933 v35](Yin_C_G0933_v35.md#records), checked in [R1890](../audits/reviews/Yin_R_G1890_v1.md#finding), gives a monic irreducible reciprocal unit polynomial \(P\) of degree \(d\) with \(0<m(P)\le m(f)\).
This uses [Smyth's theorem, printed p. 169](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions).
The reduction already includes scalar content, nonmonic inputs, zero roots, reducible polynomials and constants.
Taking (3) for each such \(P\) gives \(\ell'\le\ell\).

For the zero-infimum equivalence alone one can avoid the nonreciprocal bound.
When \(0<m(f)<\log2\), remove zero roots and change the sign to make the leading coefficient positive.
The leading and absolute constant coefficients of the result \(g\) are both one, by the root formula.
With \(b=\deg g\), the monic reciprocal polynomial \(g(0)g(X)X^bg(1/X)\) has measure \(2m(f)\).
Thus any shrinking sequence yields one for (1) by choosing \(N\) separately for each input.

<a id="real"></a>
## Real equality and clearing denominators

For squarefree \(P\) the real minimum in (3) is attained, allowing real \(H,v\) while retaining integral \(S,T\).
In the preceding power basis take \(A=B\), \(S=J\), \(T=JA\).
Pass to the complex coordinates given by evaluation at the roots \(\lambda_i\).
Reality means that coordinates at conjugate roots are conjugate.
Here \(A\) is diagonal and \(S\) permutes \(i\) with \(i^*\), where \(\lambda_{i^*}=\lambda_i^{-1}\).
Use \(H_{ij}\) for the matrix of the complex bilinear extension of the real form in these coordinates and \(v_i\) for the coefficients of the linear functional \(v^\top\).
The equations (1) are
\[
 H_{i^*j^*}=H_{ij},\qquad
 (\lambda_i\lambda_j-1)H_{ij}
       =v_i v_j-\lambda_i\lambda_j v_{i^*}v_{j^*}.                    \tag{4}
\]
When \(\lambda_i\lambda_j=1\) the right side vanishes for every \(v\).
For all other entries the quotient is symmetric in \(i,j\), unchanged by simultaneous inversion, and compatible with conjugation for real \(v\).

Take \(v_i=1\) on the exterior roots and zero elsewhere.
Set the free entries at exterior and interior inverse pairs to zero.
On the unit circle choose \(H_{i,i^*}=1\), including the possible real roots \(1,-1\).
There are no cross terms between the three parts.
The exterior block is
\[
 C_{ij}=\frac1{\lambda_i\lambda_j-1}
       =\sum_{n\ge1}\lambda_i^{-n}\lambda_j^{-n},
\]
and the interior block is its copy under inversion.
For a real vector in exterior coordinates \(u\) the form is \(\sum_{n\ge1}(\sum_i u_i\lambda_i^{-n})^2\), with real inner sums.
For \(k\) exterior roots the first \(k\) sums detect every nonzero vector by the Vandermonde determinant.
The unit circle block gives the sum of the squared moduli of its coordinates.
Thus \(H\) is positive definite.
On the exterior block put \(L=\operatorname{diag}(\lambda_i)\) and let \(\mathbf1\) denote the column of ones.
Then \(LCL=C+\mathbf1\mathbf1^\top\), so
\[
             1+h=\frac{\det(C+\mathbf1\mathbf1^\top)}{\det C}
                 =(\det L)^2=e^{2m(P)} .
\]
This includes the empty exterior block by the empty determinant convention.

Now approximate \(v\) in the original power basis by rational columns.
Equation (4), keeping the free entries fixed, supplies real solutions \(H\) converging to the displayed positive form.
For each rational column the equations for \(H\) in that original basis are affine linear with rational coefficients.
Row reduction gives a rational particular solution and a rational basis of the homogeneous space, so rational solutions are dense among real solutions.
Choose rational symmetric approximations close enough to preserve positive definiteness and convergence of \(h\).
A common multiple \(b\) of all denominators makes \(b^2H,bv\) integral and preserves both (1) and \(h\).
No bound on these denominators is used.

<a id="dual"></a>
## A restriction on the chosen functional

Let \(v\ne0\) in (1) and set \(G=H^{-1}\).
If \(v\) is shortest among the nonzero integer columns in the form \(G\), then \(m(\chi_A)=0\).
Indeed, for \(K=H+vv^\top\),
\[
              K^{-1}=G-\frac{Gvv^\top G}{1+h}\ \ge\ \frac{G}{1+h},
\]
with equality of the quadratic forms only on the line of \(v\), by Cauchy–Schwarz.
The nonzero integer column \(w=T^\top v\) satisfies \(w^\top K^{-1}w=h/(1+h)\).
Thus \(w^\top G w\le h\), with equality only if \(w=\pm v\).
Shortest length forces equality, so \(T\) also preserves \(H\), and then \(A\) is an isometry.
In particular a construction with positive measure must supply a strictly shorter dual vector despite the smallness of \(h\).

<a id="columns"></a>
## Two signed permutations of a common list of columns

Suppose that \(E\) is a finite list of integer columns spanning \(\mathbb Q^d\), that \(H=\sum_{x\in E}xx^\top\), and that \(S^\top\) permutes \(E\) up to signs while \(T^\top\) permutes \(E\) with one extra occurrence of \(v\) up to signs.
Each permutation is of labelled occurrences, so repetitions and parallel columns are allowed.
Assume \(m(\chi_A)>0\).
Extend the first signed permutation by fixing the extra label, and compose with the second, in that order.
The resulting signed permutation agrees with \(B=A^\top=T^\top S^\top\) on every original column.
It need not agree on the extra one.

Start just after the extra label on its cycle and finish at that label.
Choose signs backwards so that this list becomes
\[
      x_0,\ldots,x_{N-1},x_N=v,\qquad Bx_i=x_{i+1}\quad(0\le i<N).
\]
On the span \(W\) of all remaining cycles, \(B\) has finite order since a power fixes every signed label there.
Let \(C\) be the induced operator on \(V=\mathbb Q^d/W\), let \(r=\dim V\), and write \(y_i\) for the image of \(x_i\).
The lattice \(\mathbb Z^d/(\mathbb Z^d\cap W)\) is free and \(C\) acts on it by an integral automorphism, since \(BW=W\).
Hence \(P=\chi_C\) is integral with \(|P(0)|=1\), and \(m(P)=m(\chi_A)>0\).
In particular \(r>0\).
The columns \(y_0,\ldots,y_{N-1}\) span \(V\), so \(N\ge r\) and \(y_0,\ldots,y_{r-1}\) are a basis.
Otherwise the first dependence would trap the orbit in a smaller invariant space.
Extend \(y_i=C^i y_0\) to all \(i\ge0\), using this basis for coordinates.
They are exactly the power remainder columns for \(P\).

<a id="length"></a>
### The length forced by the added square

For \(n\ge r\) put \(G_n=\sum_{i<n}y_i y_i^\top\) with indices starting at zero, \(D_n=\det G_n\) and \(u_n=y_n^\top G_n^{-1}y_n\).
We have
\[
        h\ge u_N,\qquad \frac Nr\ge\frac{\log2}{\log(1+h)}.             \tag{5}
\]
Indeed, \(u_N\) is the maximum of \(f(y_N)^2/\sum_{i<N}f(y_i)^2\) over nonzero real linear functionals on the real extension of \(V\), by Cauchy–Schwarz in the Gram metric.
Lifting such functionals gives the same quotient for \(v\) and \(E\), since they vanish on \(W\).
Taking all nonzero functionals gives \(h\).
The ratios \(D_{n+1}/D_n=1+u_n\) are nonincreasing by the same rank one comparison as for the [two reversals](#chain).
As \(|\det C|=1\), we have
\[
 (1+h)^N\ge \frac{D_{2N}}{D_N}
       =\frac{\det(G_N+C^NG_N(C^N)^\top)}{\det G_N}\ge 2^r .
\]
For the last inequality multiply both summands on the left and right by \(G_N^{-1/2}\).
The second resulting matrix has positive eigenvalues \(t_i\) of product one, and \(\prod_i(1+t_i)\ge 2^r\prod_i\sqrt{t_i}\).

<a id="minors"></a>
### Principal minors and integral coefficients

Let \(Z\) have columns \(E\) followed by \(v\), and write \(M=Z^\top Z\).
For \(|I|=d\), \(\det M_{I,I}=(\det Z_I)^2\), where \(Z_I\) retains the columns in \(I\).
Writing \(*\) for the last label, Cauchy–Binet gives
\[
 h=\frac{\sum_{|I|=d,\ *\in I}\det M_{I,I}}
         {\sum_{|I|=d,\ *\notin I}\det M_{I,I}}.                      \tag{6}
\]
Choose a column basis of \(W\) from the remaining cycles and append the first \(r\) signed columns of the chain.
Write \(\delta\) for the absolute determinant of this basis of \(\mathbb Q^d\).
Let
\[
                  \Delta=\max_{|I|=d}|\det Z_I|/\delta\ge1 .
\]
Here \(\delta\ge1\) by integrality, with no primitivity assumption.
Appending any \(r\) columns from the chain to the same basis of \(W\) shows that the corresponding determinant in the \(y\) coordinates has absolute value at most \(\Delta\).
This follows by dividing the enlarged determinant by the original basis determinant.
The signs chosen on the cycle have no effect on these bounds.

For every positive integer \(a\le N/r\) let \(F_a\) be the monic minimal polynomial of \(C^a\).
It is integral by the integral lattice above and Gauss's lemma.
Then
\[
                       \max_i |[X^i]F_a|\le\Delta .                    \tag{7}
\]
Indeed \(F(C^a)y_0=0\) implies \(F(C^a)=0\) by commuting with \(C\) and using the first \(r\) orbit columns.
Thus if \(s=\deg F_a\), the first \(s\) columns \(y_0,y_a,\ldots,y_{(s-1)a}\) are independent and the next \(y_{sa}\) is their linear combination given by the lower coefficients of \(-F_a\).
All indices are at most \(N\).
Complete those \(s\) columns to a basis with columns from \(y_0,\ldots,y_{r-1}\).
The absolute determinant is at least one, since the columns are integral in the chosen coordinates by the recurrence of \(P\).
Replacing one of the first \(s\) columns by \(y_{sa}\) gives absolute determinant at most \(\Delta\).
Cramer's rule proves (7) even when \(s<r\).

<a id="collisions"></a>
## New coincidences at prime powers

For each prime \(p\) and integers \(a,j\ge1\) satisfying
\[
                 p^j>2\Delta,\qquad ap^j\le N/r ,                      \tag{8}
\]
there are distinct roots \(\lambda,\eta\) of \(P\) for which
\[
                   \lambda^a\ne\eta^a,\qquad
                   \lambda^{ap^j}=\eta^{ap^j}.                         \tag{9}
\]
In particular, at \(a=p^b\) for \(b\ge0\), some quotient of roots has order \(p^{b+i}\) with \(1\le i\le j\).
This applies after arbitrary loss of degree up to the exponent \(a\).

Write \(F_{[q]}\) for the monic full power polynomial, with the roots of \(F\) raised to \(q\) and all multiplicities retained.
If (9) fails, the distinct roots of \(F_a\) remain distinct under each of the powers \(p^i\), \(0\le i\le j\).
Consequently \(F_{ap^i}=(F_a)_{[p^i]}\).
Indeed a polynomial \(D\) annihilates \(C^{ap^i}\) exactly when \(F_a(X)\) divides \(D(X^{p^i})\).
The substitution has nonzero derivative at every root of \(F_a\), so the required orders of vanishing on distinct images are precisely the original multiplicities.
The [Frobenius congruence of C911 v1, (3)](Yin_C_G0911_v1.md#digits), checked in [R1126](../audits/reviews/Yin_R_G1126_v1.md#finding), now gives
\[
                       F_{ap^j}\equiv F_{ap^{j-1}}\pmod {p^j}.
\]
By (7) and (8) this is equality over the integers.
The spectral radius of \(C\) is greater than one since \(m(P)>0\).
Its powers at the two different exponents are different and are the largest root moduli of the two minimal polynomials, a contradiction.

Thus for bounded \(\Delta\) and \(h\to0\), (5) forces new coincidences at every fixed prime, in every block of \(j\) consecutive exponents as above that fits in the available length.
In particular, when \(\Delta=1\) and no two distinct roots of \(P\) have the same cube,
\[
                N<3r,\qquad h>2^{1/3}-1 .                             \tag{10}
\]
For example, the columns can be the oriented incidences of a connected graph with one vertex coordinate removed, and \(v\) the incidence of an added edge.
Every square minor of the resulting column matrix is \(0,1\) or \(-1\).
Expand by any column with at most one nonzero entry and use induction, since if each column has two entries the row sum is zero.
Connectedness supplies full row rank, because a potential vanishing at the removed vertex and having no differences along edges vanishes everywhere.
Then \(\Delta=1\), and \(h\) is the potential difference produced by solving \(Hu=v\) with unit current between the new endpoints in the original network with unit conductances.
The signed permutation hypotheses on both maps are still needed.

<a id="records"></a>
## The size of minors on an irreducible quotient

The [integral minor test of L446 v2](../ledger/Yin_L_G0446_v2.md#a-distinct-structural-lead-escape-from-unit-maximal-minors) forces a nonunit minor on a quadratic length for irreducible nontorsion inputs.
Here (10) uses the extra cubic hypothesis at linear length and (8) treats consecutive losses of degree.
On the smaller class of shrinking irreducible quotients preserving all power degrees there is a stronger consequence of the [estimate at twice the degree in C933 v181, (7)](Yin_C_G0933_v181.md#statement), checked in [R2306](../audits/reviews/Yin_R_G2306_v1.md#finding).

Suppose along a sequence that \(h\to0\), \(P=\chi_C\) is irreducible reciprocal with \(P(0)=1\) of even degree \(r\), and a root has degree \(r\) under every positive power.
Then \(\mu=m(P)\to0^+\) by (2), and
\[
            \log\Delta\ge (1/1024-o(1))r(2/\mu)^{1/3}.                \tag{11}
\]
Indeed (5) gives \(N\ge2r\) eventually.
Let \(\Delta_0\) be the largest absolute determinant of \(r\) columns among \(y_0,\ldots,y_{2r-1}\).
By the [remainder and shift identity](Yin_C_G0933_v178.md#inputs), \(D_{2r}\) in the [length comparison](#length) is precisely the determinant at twice the degree in that estimate.
The [conclusion for \(G\)](Yin_C_G0933_v181.md#linear) gives
\[
  (1/512-o(1))r(2/\mu)^{1/3}
    \le \log D_{2r}-2r\mu
    \le \log\binom{2r}r+2\log\Delta_0,
\]
where the right inequality uses Cauchy–Binet.
Since \(\Delta_0\le\Delta\) and \(\binom{2r}r\le4^r\), this proves (11), already for the first \(2r\) columns.
The estimate does not give a contradiction for the unrestricted [reversal construction](#chain), which has no upper bound on its minors.
Passing from a reducible \(P\) to a strict record can change all the columns, so (11) gives no such estimate for a general list.

<a id="sign"></a>
## Detecting a real exterior root from the two fixed spaces

Return to (1) without any column hypothesis and put \(K=H+vv^\top\).
Let \(U=\ker(S-I)\) and \(V=\ker(T-I)\) over the reals.
If \(U,V\) are not complementary, then \(\det(I-ST)=0\).
Indeed a nonzero common fixed vector suffices, and if \(\dim U+\dim V<d\) the two negative eigenspaces intersect nontrivially.

Otherwise let \(\Pi\) be the projection onto \(V\) along \(U\).
Then
\[
     \det(I-ST)<0\quad\Longleftrightarrow\quad
                     v^\top\Pi H^{-1}v<-1 .                         \tag{12}
\]
This certifies a real eigenvalue greater than one by continuity of the monic characteristic polynomial.
Equivalently it detects an odd number of those eigenvalues counted with multiplicity, provided \(1\) is not an eigenvalue.
An unrestricted test for positive measure would also have to handle the other signatures.

To prove (12), take any basis adapted to \(U\oplus V\), writing the forms and covector in that basis.
The scalar in (12) is invariant under this change since \(H^{-1}v\) transforms as a vector.
Use subscripts for blocks, and set \(C=H_{UU}^{-1}H_{UV}\) and \(D=K_{VV}^{-1}K_{VU}\).
The involutions are twice the respective orthogonal projections minus the identity, in the metrics \(H,K\) respectively.
Hence
\[
 S=\begin{pmatrix}I&2C\\0&-I\end{pmatrix},\qquad
 T=\begin{pmatrix}-I&0\\2D&I\end{pmatrix}.
\]
Taking determinants in \(I-ST=S(S-T)\) gives
\[
 \begin{aligned}
 \det(I-ST)
 &=2^d\det\begin{pmatrix}I&C\\D&I\end{pmatrix}\\
 &=\frac{2^d\det(H+\Pi^\top vv^\top)}
          {\det H_{UU}\det K_{VV}}
  =\frac{2^d\det H}{\det H_{UU}\det K_{VV}}\big(1+v^\top\Pi H^{-1}v\big).
 \end{aligned}
\]
In the middle expression the upper block row is taken from \(H\) and the lower from \(K\).
The prefactor is positive.

In fact a negative sign forces
\[
                         \|\Pi\|_H>1+2/h .                            \tag{13}
\]
The two summands must then be nonzero.
In an \(H\)-orthonormal basis for \(V\oplus V^{\perp_H}\) write \(\Pi=\left(\begin{smallmatrix}I&F\\0&0\end{smallmatrix}\right)\), so \(\|\Pi\|_H=\sqrt{1+\|F\|^2}\).
Writing \(H^{-1}v=(x,y)\), we obtain
\[
 v^\top\Pi H^{-1}v\ge\|x\|^2-\|F\|\|x\|\|y\|
        \ge \tfrac12(1-\|\Pi\|_H)h .
\]
The second bound uses the smaller eigenvalue of the two by two matrix with diagonal \(1,0\) and off-diagonal entries \(-\|F\|/2\).
Together with (12) this proves (13).

For an example away from small cost, take
\[
 H=\begin{pmatrix}1&1\\1&3\end{pmatrix},\qquad v=\binom51,\qquad
 S=\begin{pmatrix}1&2\\0&-1\end{pmatrix},\qquad
 T=\begin{pmatrix}-1&0\\3&1\end{pmatrix}.
\]
The two fixed spaces are the coordinate axes and \(K\) has rows \((26,6),(6,4)\).
The block formulas give \(C=1,D=3/2\), verifying (1).
We have \(H^{-1}v=(7,-2)^\top\), so \(h=33\) and \(v^\top\Pi H^{-1}v=-2\).
Directly \(\chi_{ST}(X)=X^2-4X+1\), in agreement with (12).

<a id="test"></a>
## A test with two different lists

To allow two different lists, let \(E\) be a full row rank integer matrix and set \(H=EE^\top\).
Write \(Z=[E\ v]\) and take a rational orthogonal matrix \(R\) such that \(Y=ZR\) has integer entries.
One possible choice uses disjoint blocks of the matrix
\[
       \tfrac12\begin{pmatrix}
        1&1&1&1\\ 1&-1&1&-1\\ 1&1&-1&-1\\ 1&-1&-1&1
       \end{pmatrix}
\]
and the identity elsewhere.
In each switched block the sum of the four columns must be even in every coordinate, which also suffices for integrality.
Then \(YY^\top=H+vv^\top\), and it suffices to realize \(S^\top\) and \(T^\top\) by signed involutions of the columns of \(E\) and \(Y\), respectively.
For example, if the columns in each list generate \(\mathbb Z^d\), preservation of that list's rational relations by the signed involution gives an integral involution on \(\mathbb Z^d\) by descent from the free module on the columns.
Full generation is a sufficient hypothesis for that descent.
It is dispensable if the two induced involutions are verified on the same integral lattice directly.

The first test is to arrange \(h\to0\) and the [negative sign in (12)](#sign) without first choosing a polynomial.
The fixed spaces must be complementary with projection norm exceeding the bound in (13), and the actual functional must have the required negative pairing.
If the switches merely permute the original columns up to signs, the preceding constraints still apply.
Also the [shortest dual vector test](#dual) rules out any choice with \(v\) shortest in \(H^{-1}\).
No sequence giving positive measure at arbitrarily small cost has been established.

## Assessment history

### Decision square-cost

| Field | Value |
| --- | --- |
| date | 2026-12-28T07:46 |
| status | proved |
| reason | I accept the upper bound and the reverse construction, including repeated factors, with the reviewed reduction to all integer polynomials. The additional tests constrain the construction without exhibiting a sequence of small positive measure. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Cost and infimum](#statement) | All products in (1), every reciprocal or antireciprocal unit polynomial and the unrestricted infimum. |
| argument | [Upper bound](#bound) | Exterior norms without diagonalizability. |
| argument | [Reversals](#chain) | Cyclic module with multiplicities and the limiting determinant ratio for a fixed input. |
| argument | [Unrestricted comparison](#contract) | Reduction below the reciprocal threshold and the opposite inequality. |
| argument | [Equality](#real) | Real attainment obstruction for rational data and denominator clearing. |
| argument | [Functional](#dual) | Test on the shortest dual vectors. |
| argument | [Common columns](#columns) | Signed path, periodic complement and cyclic quotient. |
| argument | [Length](#length) | Leverage of the last column and determinant ratios. |
| argument | [Minors](#minors) | Consequences of unimodular maximal minors. |
| argument | [Power coincidences](#collisions) | Conditional obstruction from the congruence at successive powers. |
| argument | [Large minors](#records) | Consequence at twice the degree for shrinking irreducible quotients with all power degrees preserved. |
| argument | [Sign](#sign) | Complementary fixed spaces, oblique projection and the stated example. |
| argument | [Two lists](#test) | Parity, integrality and sufficient conditions for descent. |
| dependency | [C957 v1](Yin_C_G0957_v1.md#large) | Earlier strict decrease for comparison. |
| dependency | [C579 v1](Yin_C_G0579_v1.md#statement) | Comparison with a common invariant form. |
| dependency | [C926 v48](Yin_C_G0926_v48.md#involutions) | Earlier sign involutions for comparison. |
| dependency | [C926 v1](Yin_C_G0926_v1.md#statement) | Norm of an exterior power. |
| dependency | [C209 v1](Yin_C_G0209_v1.md#statement) | Earlier squarefree limit for comparison. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Reduction to an irreducible reciprocal unit. |
| support | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Threshold in the nonreciprocal case. |
| dependency | [C911 v1](Yin_C_G0911_v1.md#digits) | Congruence for power polynomials with multiplicities. |
| dependency | [L446 v2](../ledger/Yin_L_G0446_v2.md#a-distinct-structural-lead-escape-from-unit-maximal-minors) | Comparison with the earlier test on a longer list. |
| dependency | [C933 v178](Yin_C_G0933_v178.md#inputs) | Remainder and shift identity. |
| dependency | [C933 v181](Yin_C_G0933_v181.md#statement) | Hypotheses and normalization of the determinant bound. |
| dependency | [C933 v181](Yin_C_G0933_v181.md#linear) | Lower bound at twice the degree. |
| review | [R2452](../audits/reviews/Yin_R_G2452_v1.md#finding) | Isolated independent review of the entire argument, examples and direct inputs. |

## Current assessment

[Selected decision](#decision-square-cost)
