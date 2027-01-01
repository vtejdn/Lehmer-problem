---
author: Yin
---

# Signed trace residues and a sharp bound for the critical points of all fibers

<a id="origin"></a>
## Combining the levels

I developed this argument on 31 December 2026 UTC for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [critical level test](../strategies/Yin_S_G0083.md#inverse) was motivated by the [uniform estimate for a trace plus the variable](Yin_C_G1019_v1.md#uniform).
The [positive trace residue theorem](Yin_C_G0904_v31.md#statement) compares the zeros of a positive weighted derivative with the poles.
I wanted a quantitative allowance for negative weights and a way to control the combined contribution of repeated roots at different levels.
The proof below uses a reflection on two copies of the coordinate space and keeps the individual singular values, in the spirit of the [exterior norm](Yin_C_G0926_v31.md#angle-cost).
The allowance will be the sum of positive log singular values of an involution.
It is distinct from the covolume expression for an integral splitting in that reference.

<a id="statement"></a>
## A compression with arbitrary complex coefficients

Write \(m\) for the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) with probability arclength and natural logarithms.
For a polynomial \(Q\ne0\) put \(Q^\sharp(z)=z^{\deg Q}Q(z+z^{-1})\) and define
\[
  \rho(t)=m(z^2-tz+1),\qquad \mathcal E(Q)=\sum_{Q(t)=0}\rho(t).
\]
Use multiplicities unless a set of distinct points is specified.
By the [root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001), \(\rho(t)\) is the logarithm of the larger of the moduli of the two reciprocal roots and
\(m(Q^\sharp)=\log|\operatorname{lc} Q|+\mathcal E(Q)\).
In particular \(\rho(t)=0\) precisely on \([-2,2]\).

Let \(T=\operatorname{diag}(t_1,\ldots,t_n)\) for any complex numbers, possibly repeated.
Let \(U,V\in\mathbb C^{n\times r}\), \(1\le r\le n\), satisfy \(V^*U=I_r\).
Write \(P=UV^*\), an idempotent, and let \(s_1\ge\cdots\ge s_r\ge1\) be its nonzero singular values.
Define
\[
       W(X)=\det(XI_n-T)\det\big(V^*(XI_n-T)^{-1}U\big).              \tag{1}
\]
It is a monic polynomial of degree \(n-r\).
Write \(a_i\) for the decreasing rearrangement of the \(n\) values \(\rho(t_j)\), and \(b_i\) for the decreasing rearrangement of the values \(\rho(w)\) over the roots of \(W\).
Extend the lists \(a_i,b_i\) by zeros.
Then for each \(h\ge1\)
\[
       \boxed{\quad \sum_{i=1}^h b_i
            \le\sum_{i=1}^h a_i+
                     \sum_{i=1}^{\min(h,r)}\operatorname{arcosh}s_i .\quad}     \tag{2}
\]
For \(h\ge n\), the inequality is strict if for some \(i\) with \(\rho(t_i)>0\) at least one of \(P e_i,P^*e_i\) is nonzero.
Here \(e_i\) denotes a standard coordinate column.
The allowance in (2) is attained for all \(h\) simultaneously with any prescribed singular values \(s_i\ge1\) and \(n=2r\).

For complex weights \(w_i\) of sum one, set
\[
       H(X)=\sum_{i=1}^n w_i\prod_{j\ne i}(X-t_j),\qquad
       L=\sum_i |w_i|.
\]
Then the total bound is
\[
       \mathcal E(H)\le\sum_i\rho(t_i)+\operatorname{arcosh} L,       \tag{3}
\]
strict if \(w_i\ne0\) at any \(t_i\) off \([-2,2]\).
The normalized positive weights of C904 v31 have \(L=1\).

<a id="fibers"></a>
## The combined cost of repeated roots

Let \(A,B\in\mathbb C[X]\) be nonzero of degrees \(a>b\ge0\), and \(\mathcal S\) the set of distinct zeros of \(AB\).
Write \(u_i,v_i\) for the respective multiplicities at \(t_i\in\mathcal S\), \(d_0=\deg\gcd(A,B)\).
For \(c\in\mathbb C^\times\) put
\[
                   m_c(y)=\operatorname{ord}_{X=y}(A-cB).
\]
Then
\[
 \boxed{\quad
   \sum_{c\in\mathbb C^\times}
        \ \sum_{\substack{y\notin\mathcal S\\ m_c(y)\ge2}}
                 (m_c(y)-1)\rho(y)
       \le \sum_{t\in\mathcal S}\rho(t)
             +2\operatorname{artanh}\sqrt{\frac{b-d_0}{a-d_0}} .
       \quad}                                                     \tag{4}
\]
Only finitely many terms occur.
The inequality is strict if \(u_i\ne v_i\) at any point off the segment.
The two inputs need not be coprime.
In particular the first sum on the right charges a point only once, whatever its multiplicities.
The degree term is sharp even for powers of two linear polynomials with integer coefficients.
In (4) the points of \(\mathcal S\) are excluded at every level, so a fixed divisor common to all levels never contributes to the left side.

<a id="records"></a>
## A restriction on actual strict records

Let \(Q\in\mathbb Z[X]\) be monic of degree \(d\ge1\) with \(Q^\sharp\) a [strict record](Yin_C_G0933_v35.md#records) of degree \(2d\) and positive measure \(\mu\).
Use \(M(j)\) for the least positive logarithmic measure of a nonzero integer polynomial of degree at most \(j\).
In particular \(\mu=M(2d)<M(2d-1)\).
Let
\[
          A=Q^p T_0,\qquad p\in\mathbb Z_{\ge1},\qquad
          T_0,B\in\mathbb Q[X]\setminus\{0\}
\]
with all roots of \(T_0,B\) in \([-2,2]\), and keep \(a=\deg A>b=\deg B\).
Allow arbitrary multiplicities, leading coefficients and padding degrees.
For every \(1\le D\le d\), if
\[
               2\operatorname{artanh}\sqrt{b/a}
                         \le M(2D)-\mu,                           \tag{5}
\]
then **no** \(A-cB\) for **any complex** \(c\ne0\) has a repeated root outside \([-2,2]\) that is an algebraic integer of degree at most \(D\).
In particular a constant \(B\) permits \(D=d\) on every such record.
This assertion uses a repeated root of the specified degree, with no bound on the field of \(c\).

For example on the [selection of C904 v321, (1)](Yin_C_G0904_v321.md#statement), along shrinking records one may eventually take \(D=\lfloor d/2\rfloor\) simultaneously for
\[
                \frac ba\le\frac{(\log\log(2d))^2}{1024\log^8(2d)}.   \tag{6}
\]
If the unrestricted gap fails, this [selection is available](Yin_C_G0904_v321.md#comparison).
All these conclusions are obstructions to the indicated arithmetic multiplicities.
They supply no such multiplicities on an arbitrary record.

<a id="reflection"></a>
## The determinant on the two lifts

Choose \(z_i\ne0\) with \(t_i=z_i+z_i^{-1}\), arranging \(|z_i|\ge1\).
Write
\[
  Z=\operatorname{diag}(z_1,\ldots,z_n,z_1^{-1},\ldots,z_n^{-1}),
 \qquad L_0 x=(x,x)^\top/\sqrt2,\qquad J=I_{2n}-2L_0 P L_0^* ,
\]
where \(L_0\) stacks two copies of a column and is an isometry.
Since \(P^2=P\), \(J\) is an involution.
The determinant in (1) expands as
\[
 W(X)=\sum_{\substack{I\subseteq\{1,\ldots,n\}\\ |I|=r}}
             \overline{\det V_I}\det U_I
                       \prod_{j\notin I}(X-t_j),
\]
where the subscripts select rows in increasing order.
Indeed expand the determinant of the product by multilinearity, discarding repeated row choices and collecting the permutations of each subset.
The leading coefficient is \(\det(V^*U)=1\) by the same expansion with all diagonal factors one.

There is an exact identity
\[
                     \det(I-z ZJ)=(1-z^2)^r W^\sharp(z).             \tag{7}
\]
To see this first divide by \(\det(I-z Z)\) for small nonzero \(z\).
The result is
\[
 \begin{split}
 \det\left(I_r+2V^*L_0^*(I-zZ)^{-1}zZ L_0 U\right)
   &=\det\left(V^*L_0^*(I+zZ)(I-zZ)^{-1}L_0 U\right)\\
   &=\left(\frac{1-z^2}{z}\right)^r
          \det\big(V^*(XI_n-T)^{-1}U\big),\qquad X=z+z^{-1}.
 \end{split}
\]
Here interchanging factors in \(\det(I+AB)=\det(I+BA)\) follows by eliminating either identity block in
\(\left(\begin{smallmatrix}I&A\\-B&I\end{smallmatrix}\right)\).
The last equality uses the scalar identity
\[
    \frac12\left(\frac{1+zz_i}{1-zz_i}
                         +\frac{1+z/z_i}{1-z/z_i}\right)
                 =\frac{1-z^2}{1-t_i z+z^2}.
\]
Multiplying by \(\det(I-zZ)=z^n\prod_i(X-t_i)\) proves (7) as a polynomial identity, including repeated parameters and both endpoints.
The eigenvalues of \(ZJ\) are the reciprocals of the roots of the left side with multiplicities.
By the right side they consist of the reciprocal pairs over the roots of \(W\) and \(r\) extra copies of each of \(1,-1\).

<a id="volumes"></a>
## Volumes, the angle term and the strict case

On the orthogonal sum of its range and the perpendicular of the range the idempotent has matrix
\(P=\left(\begin{smallmatrix}I&C\\0&0\end{smallmatrix}\right)\).
The nonzero singular values of \(P\) are \(\sqrt{1+\gamma^2}\) for the singular values \(\gamma\) of \(C\), using the \(r\) eigenvalues of \(CC^*\) for the squared list.
On \(\operatorname{im}L_0\), \(J\) identifies with \(I-2P\), and on the perpendicular space it is the identity.
Each positive singular value \(\gamma\) of \(C\) gives the block
\(\left(\begin{smallmatrix}-1&-2\gamma\\0&1\end{smallmatrix}\right)\) of \(I-2P\) in orthonormal coordinates.
The singular values of this block are \(\sqrt{1+\gamma^2}\pm\gamma\), as follows from their product one and the sum of squares \(2+4\gamma^2\).
All remaining singular values of \(J\) are one.
Its positive log singular values are precisely the positive entries of \((\operatorname{arcosh}s_i)_i\).

For a matrix with singular values \(\sigma_1\ge\cdots\ge\sigma_m>0\), its volume ratio on any \(k\)-dimensional subspace is at most \(\prod_{j=1}^k\sigma_j\).
Indeed the squared volume of an orthonormal frame after application is a sum of the products of \(k\) squared singular values weighted by the squared absolute minors of that frame in right singular coordinates.
The weights sum to one by the determinant expansion for its Gram matrix.
If the ratio equals \(\prod_{j=1}^m\max(1,\sigma_j)\), the subspace contains all the right singular directions of singular values above one and is orthogonal to all those below one.
In fact every nonzero minor must then include all the first directions and exclude all the second.
For a given coordinate the sum of the weights containing it is the squared norm of the corresponding row of the frame.
This follows by multiplying that coordinate's squared scale by \(1+t\) in the Gram determinant and comparing coefficients of \(t\), using a rank one addition.
Thus the squared projection lengths are one and zero as claimed.
These statements include the zero-dimensional subspace by the empty product convention.

Let \(k\) be the smaller of \(h\) and the number of eigenvalues of \(ZJ\) outside the unit circle.
Take an invariant subspace of dimension \(k\) carrying the \(k\) largest moduli, using initial segments of Jordan chains in case of ties.
The log volume ratio on it is the logarithm of the absolute determinant of the restriction, equal by (7) to \(\sum_{i=1}^h b_i\).
The ratios for \(J\) on this subspace and \(Z\) on its image multiply to the ratio for \(ZJ\).
Bounding each by its first \(k\) singular values, and increasing the resulting sums of nonnegative logarithms up to the indicated cutoffs, gives (2).

Suppose now that \(h\ge n\) and equality holds in (2), and denote the expanding subspace just used by \(E\).
Both volume ratios attain the respective products of all singular values above one.
For any \(i\) with \(|z_i|>1\), \(JE\) contains the first lift \(f_i=(e_i,0)^\top\) and is orthogonal to the second lift \(g_i=(0,e_i)^\top\).
The same holds for \(E=ZJE\) since \(Z\) is diagonal.
In particular
\[
                 0=g_i^*J f_i=-e_i^*P e_i .                       \tag{8}
\]
Every right singular vector of \(J\) for a singular value different from one lies in \(\operatorname{im}L_0\).
For a value above one this vector belongs to \(E\) and is orthogonal to \(g_i\).
For a value below one it is orthogonal to \(E\) and hence to \(f_i\).
The two coordinates of each such vector at the two lifts of \(i\) agree, so both vanish.
Consequently \(e_i\) is orthogonal to all the two-dimensional blocks arising from positive \(\gamma\).
In the remaining orthogonal summand \(P\) acts as an orthogonal projection, since the nonzero part of \(C\) and that of its adjoint are entirely in the preceding blocks.
Equation (8) now gives \(Pe_i=P^*e_i=0\).
This proves the strict assertion.

<a id="sharp"></a>
## A scalar row and exact costs

In dimension \(r=1\) write \(w_i=u_i\overline{v_i}\) with \(|u_i|=|v_i|=\sqrt{|w_i|}\), using two zeros when \(w_i=0\).
For the corresponding columns \(V^*U=1\) and the only nonzero singular value of \(P\) is \(\|U\|\|V\|=L\).
Thus (1) gives \(H\), and (2) gives (3) including strictness.
For any \(s\ge1\), use \(t_1=2,t_2=-2\) and weights \((1+s)/2,(1-s)/2\).
The single output zero is \(-2s\), of cost \(\operatorname{arcosh}s\), and both inputs have zero cost.
Putting such examples on disjoint pairs, with one column for each pair, realizes any ordered list \(s_1,\ldots,s_r\) of the stated kind and equality throughout (2).

<a id="derivative"></a>
## One polynomial for the critical points at every level

Use the notation of (4), list \(\mathcal S=\{t_1,\ldots,t_n\}\) without repetition, and take
\[
  w_i=\frac{u_i-v_i}{a-b},\qquad
  H(X)=\prod_i(X-t_i)\sum_i\frac{w_i}{X-t_i}.
\]
The logarithmic derivative of \(A/B\) is \((a-b) H(X)/\prod_i(X-t_i)\).
At \(y\notin\mathcal S\) the only possible level is \(c=A(y)/B(y)\).
The order of \(H\) there is exactly \(m_c(y)-1\), since \(A/B-c\) has order \(m_c(y)\) and division of its derivative by \(A/B\) preserves the order of the derivative.
Thus all terms on the left of (4) are counted by the single polynomial \(H\).
Its weights sum to one and their absolute values sum to
\[
       L=\frac{a+b-2d_0}{a-b}
         =\frac{1+\epsilon}{1-\epsilon},\qquad
       \epsilon=\frac{b-d_0}{a-d_0}.
\]
Since \(\operatorname{arcosh} L=2\operatorname{artanh}\sqrt\epsilon\), (3) proves (4), with the asserted strictness.
For \(A=(X-2)^a,\ B=(X+2)^b\), \(0<b<a\), the zero \(-2(a+b)/(a-b)\) in the two-point example is outside \(\mathcal S\) and gives equality.
For \(b=0\) the degree term is zero and \(A=(X-2)^a,\ B=1\) also gives equality.

<a id="degree"></a>
## The arithmetic comparison

For the data of (5), \(Q^\sharp\) cannot be reducible by degree minimality and additivity, so \(Q\) is irreducible and has at least one root off the segment.
Its roots are simple and no root can lie in the zeros of \(T_0 B\).
Indeed such a common root would give the factor \(Q\) over the rationals and force all its roots onto the segment.
The distinct input points in (4) thus have total cost \(\mu\), and some point of positive cost has nonzero weight.
The left side of (4) is therefore strictly less than
\[
                  \mu+2\operatorname{artanh}\sqrt{b/a}
                               \le M(2D),                           \tag{9}
\]
where \((b-d_0)/(a-d_0)\le b/a\).

Suppose now that \(y\notin[-2,2]\) is a repeated root at some nonzero level and is an algebraic integer of degree at most \(D\).
It cannot be a zero of \(B\), hence neither of \(A\).
All its rational conjugates are outside \(\mathcal S\) and zeros of \(H\), since \(A,B\) and their logarithmic derivative have rational coefficients.
They may occur at different levels.
Their total cost is the measure of the reciprocal lift of the monic integer minimal polynomial of \(y\), of degree at most \(2D\) after lifting.
This cost is positive because of \(y\), and is at least \(M(2D)\), contrary to (9).
This proves (5).

Finally write \(d'=2d\) and use
\[
          \kappa=\min\left(1,\log\frac{M(d)}{\mu}\right)
              \ge\frac1{\log d'(\log\log d')^2}
\]
on the indicated selection.
At the [recorded scope of Voutier's lower bound](../audits/literature/Vou96/Yin_U001.md#height) the nontorsion root of the irreducible monic \(Q^\sharp\) has degree \(d'\ge2\) and gives
\(\mu>\tfrac14(\log\log d'/\log d')^3\).
For \(D=\lfloor d/2\rfloor\) we get
\[
      M(2D)-\mu\ge M(d)-\mu\ge\kappa\mu>
                        \frac{\log\log d'}{4\log^4 d'} .
\]
Under (6) the left side of (5) is at most \(4\sqrt{b/a}\le(\log\log d')/(8\log^4 d')\) for large \(d'\).
This proves the simultaneous assertion.

The bound uses the degree and algebraic integrality of a point with all its conjugates, regardless of integrality of its critical value.
The presence of roots on the segment alone gives no positive cost.
In particular (4) and (5) leave the existence of shrinking strict records unresolved.

## Assessment history

### Decision critical-levels

| Field | Value |
| --- | --- |
| date | 2027-01-01T02:00 |
| status | proved |
| reason | I accept (1) through (9) after R3125 and R3126. The expanding subspace at equality would force both projections to vanish on the exterior coordinates. This gives strictness even at equality in the numerical degree comparison. Accounting for all levels permits the conjugates of the critical value to differ. No occurrence of the required multiple root is asserted. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1019 v3](#statement) | The partial sums and total costs for an arbitrary idempotent and a scalar signed derivative. |
| argument | [Repeated roots](#fibers) | The total contribution away from the support over every nonzero level and sharpness. |
| argument | [Arithmetic exclusion](#records) | The comparison at the selected degree with unrestricted padding and the explicit range of denominator degrees. |
| argument | [Two lifts](#reflection) | The polynomial determinant identity including repeated points. |
| argument | [Volume comparison](#volumes) | The singular values, all partial sums and the equality condition. |
| argument | [Scalar specialization](#sharp) | Complex weights and simultaneous sharp examples. |
| argument | [Logarithmic derivative](#derivative) | The exact multiplicities and the absolute sum of the signed weights after cancellation. |
| argument | [Comparison with earlier minima](#degree) | The conjugate argument and the quantitative bound on the selected sequence. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The probability convention for total measure. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | The derivation and applicable boundary convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | The centered formula behind the lift. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | The minimum through each degree and the strict comparisons. |
| dependency | [C904 v321](Yin_C_G0904_v321.md#statement) | The quantitative selection through half the original degree. |
| dependency | [C904 v321](Yin_C_G0904_v321.md#comparison) | The existence of the selection if the gap fails. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | The degree bound at statement scope on the selected sequence. |
| support | [C904 v31](Yin_C_G0904_v31.md#statement) | The earlier normalized positive scalar case. |
| support | [C926 v31](Yin_C_G0926_v31.md#angle-cost) | The earlier exterior comparison motivating the volume argument. |
| support | [C1019 v1](Yin_C_G1019_v1.md#uniform) | The estimate for critical points of a shifted trace in the original problem. |
| review | [R3125](../audits/reviews/Yin_R_G3125_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3126](../audits/reviews/Yin_R_G3126_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-critical-levels)
