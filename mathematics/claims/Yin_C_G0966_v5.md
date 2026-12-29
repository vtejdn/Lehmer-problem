---
author: Yin
---

# The capacity of a cut and the cost of a trace multiplier

<a id="origin"></a>
## The same cut occurs in two estimates

I developed this argument as a research delegate for Sheng Yin on 29 December 2026 UTC for [S53](../strategies/Yin_S_G0053.md#remainder) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher proposed bounding a Gram determinant in the norm of the multiplier times the square root.
The [branched disk calculation](Yin_C_G0858_v21.md#statement) gives both a necessary cost for each multiplier and an upper bound for the increase in that determinant when Taylor coefficients are included.
The lower bound comes from evaluating the error on the other sheet over zero.
The determinant comparison works in every polynomial subspace, including the reciprocal subspace used in the trace coordinate.
Estimating the original Gram determinant and finding a short integral vector are separate steps.

<a id="statement"></a>
## The cost of an individual multiplier

Use the [trace notation](Yin_C_G0966_v1.md#statement) for a monic irreducible reciprocal \(P\in\mathbb Z[z]\) of degree \(2g\ge2\), with \(0<\mu=m(P)\le1\) and every positive power of a root of degree \(2g\).
Use natural logarithms, probability arclength \(d\omega\) and [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) \(m\).
Write
\[
 S=P_2P_4=(Q_2Q_4)^\sharp,\qquad
 H^\sharp(z)=z^{\deg H}H(z+z^{-1}),\qquad
 \rho(H)=m(H^\sharp)-\log|\operatorname{lc}H| .
\]
Here \(P_j\) has as roots the \(j\)-th powers of the roots of \(P\), and \(S\) is squarefree with constant term one and \(m(S)=6\mu\).
For any nonzero \(U\in\mathbb C[X]\) put
\[
 N=g+\deg U,\qquad
 A=[U\sqrt{Q_2Q_4}]_{\infty,+},\qquad
 B=(A^2-Q_2Q_4U^2)/4,\qquad b=2N-\deg B .
\]
The square root starts with \(X^g\) and the brackets retain all nonnegative powers.
By [the trace construction](Yin_C_G0966_v1.md#trace), \(\deg A=N\), \(B\ne0\) and \(N<b\le2N\).
These conclusions use only nonsquareness and degrees, so they hold also for complex \(U\).

Let \(F\) be the set of exterior roots of \(S\).
Write \(L(F)\) for the [minimum log capacity](Yin_C_G0858_v21.md#statement) of a compact set \(K\) containing the closed unit disk, with the following condition on its unbounded complementary component.
The component avoids \(F\) and every closed piecewise smooth curve \(\gamma\) in it satisfies
\[
          \sum_{\xi\in F}(\operatorname{ind}_\gamma\xi-
                    \operatorname{ind}_\gamma0)\in 2\mathbb Z .
\]
Capacity here equals transfinite diameter.
Let \(\mathcal Z\) be the distinct zeros and poles in the open disk of the reduced quotient \(R=(A^\sharp)^2/(S(U^\sharp)^2)\).
With absolute implied constants, we obtain
\[
 \boxed{\begin{aligned}
   \rho(B)+\rho(U)&\ge \tfrac b2 L(F)-O(1),\\
   \rho(A)+\rho(U)+6\mu
      &\ge\sum_{x\in\mathcal Z}\log(1/|x|)
       \ge(b-1)L(F)-O(\log(2N)).
 \end{aligned}}                                                     \tag{1}
\]
In particular \(m(U^\sharp)\) can replace \(\rho(U)\) for a nonzero integral multiplier.
The [comparison with odd root counts](#odd) below shows that \(L(F)\) bounds both \(J(S)\) and \(E(P)\) of [C966 v3](Yin_C_G0966_v3.md#statement) up to absolute factors.
For distinct points the error in (1) can be larger than the error there.

<a id="factor"></a>
## The part of the square root that branches in the disk

For the general estimates take any \(S\in\mathbb C[z]\) with \(S(0)=1\).
Now set \(F=\{1/x:|x|<1,\ \operatorname{ord}_x S\text{ odd}\}\), with each point taken once.
This agrees with the trace convention by reciprocity and squarefreeness.
Put
\[
 \lambda=\sum_{\xi\in F}\log|\xi|,\qquad
 \mathcal B(z)=e^{-\lambda}\prod_{\xi\in F}
              \frac{1-\xi z}{1-\bar\xi^{-1}z},\qquad
 w^2=\mathcal B,\qquad w(0)=e^{-\lambda/2}.
\]
Let \(\phi=\sqrt S\) denote the germ with \(\phi(0)=1\).
Then
\[
              \phi=wO,\qquad O^2=S/\mathcal B,\qquad O(0)=e^{\lambda/2}.
\]
Indeed \(S/\mathcal B\) is a polynomial with all open disk zeros of even multiplicity.
Its indicated square root \(O\) is holomorphic in the disk and continuous on the closed disk.
For a boundary zero \(\zeta\) one uses the continuous factor \((1-z/\zeta)^{1/2}\) obtained from the square root in the closed right half-plane, with value zero at \(z=\zeta\).
The remaining factors either occur to even order or have no zero in the closed disk.
On the boundary \(|O|^2=|S|\) since \(|\mathcal B|=1\).
If \(S\) is real then \(F\) is stable under conjugation, and \(\mathcal B,w,O\) all have real Taylor coefficients by the chosen positive constants.

<a id="height"></a>
## Evaluating the error on the other sheet

Take \(a,M\in\mathbb C[z]\) with \(a(0)=M(0)\ne0\) and \(a^2\ne SM^2\).
Replacing \(a\) by \(-a\) permits the other choice of sign at zero.
Set
\[
 b=\operatorname{ord}_0(a^2-SM^2),\qquad
 h=\int\log\max(|a|^2,|S||M|^2)\,d\omega .
\]
Then
\[
                  h-2\log|M(0)|\ \ge\ bL(F).                      \tag{2}
\]
When \(F\) is empty, \(L(F)=0\) and the inequality follows from \(h\ge2m(a)\).
Otherwise use the [surface \(W\) and Green function of C858 v21](Yin_C_G0858_v21.md#green-constant).
On the double cover \(w^2=\mathcal B(z)\) of the disk, \(P_\pm\) are the two points over zero with \(w=\pm e^{-\lambda/2}\).
The Dirichlet Green function has singularity \(-\log|z|\) at \(P_+\) and satisfies \(2G(P_-,P_+)=L(F)\).
The holomorphic function \(f=a-MwO\) has order \(b\) at \(P_+\), since the factor \(a+MwO\) there is nonzero.
At \(P_-\) we have \(f=2M(0)\).

For \(\epsilon>0\) take the Poisson extension to the disk of the continuous boundary function
\[
     \log 2+\tfrac12\log\big(\epsilon+\max(|a|^2,|S||M|^2)\big).
\]
Its pullback is harmonic even at ramification points.
On the boundary it dominates \(\log|f|\) on both sheets.
By the maximum principle it dominates \(\log|f|+bG(\cdot,P_+)\) throughout \(W\), since the latter extends subharmonically across \(P_+\) and the Green function vanishes on the boundary.
Evaluate at \(P_-\) and let \(\epsilon\downarrow0\).
The limiting boundary logarithm is integrable by comparison from below with \(\log|a|\) and boundedness from above.
Thus \(\log|2M(0)|+bL(F)/2\le\log 2+h/2\), proving (2).

For the trace application take \(a=A^\sharp\) and \(M=U^\sharp\).
Their constant terms both equal \(\operatorname{lc}U\), and
\[
                    (a^2-SM^2)/4=z^bB^\sharp .
\]
Apply [C966 v1, (3)](Yin_C_G0966_v1.md#wronskian) to \(a/M(0)\) and \(M/M(0)\).
The degree parameter there is \(4N\), so its ratio to \(b\) is less than four.
Since \(m(S)=6\mu\le6\), dropping the nonnegative Wronskian term gives
\[
             \tfrac12 h-\log|M(0)|\le\rho(B)+\rho(U)+O(1).
\]
This proves the first inequality of (1).

<a id="compression"></a>
## Adding arbitrary Taylor sections to a weighted Gram matrix

Return to the [general polynomial \(S\)](#factor).
For any independent polynomials \(M_1,\ldots,M_k\in\mathbb C[z]\) of arbitrary degrees and any integer \(p\ge1\) define the \(k\times k\) matrix \(H\) and the \(p\times k\) matrix \(C\) by
\[
 H_{ij}=\int\overline{M_i}M_j|S|\,d\omega,\qquad
 C_{\ell j}=[z^\ell](\phi M_j)\quad(0\le\ell<p).
\]
The matrix \(H\) is positive definite since the weight is positive almost everywhere.
Let \(E\) be any \(q\times p\) matrix with \(E^*E\le\alpha^2 I_p\), where \(\alpha\ge0\).
There is no ordering condition on \(k,p,q\).
With \(T_p(w)\) denoting multiplication by \(w\) modulo \(z^p\) in the monomial basis, one has
\[
 \boxed{\begin{aligned}
 \frac12\log\frac{\det(H+C^*E^*EC)}{\det H}
   &\le \frac12\log\det(I_p+\alpha^2 T_p(w)T_p(w)^*)\\
   &\le \frac{p(p-1)}4 L(F)+\frac p2\log 2
                            +p\log\max(1,\alpha).
 \end{aligned}}                                                     \tag{3}
\]
For the empty section \(p=0\) the log ratio is zero.

Indeed let \(D_{\ell j}=[z^\ell](OM_j)\) over the same \(p\) rows.
For any column \(v\in\mathbb C^k\) the squared norm of \(Dv\) is bounded by the squared boundary norm of \(O\sum_j v_j M_j\).
This follows by orthogonality on circles of radius less than one and continuity up to the boundary.
Since \(|O|^2=|S|\) there, \(D^*D\le H\).
Thus \(X=DH^{-1/2}\) is a contraction and \(XX^*\le I_p\).
We have \(C=T_p(w)D\) by multiplication of the germs.
Writing \(T=T_p(w)\) and using monotonicity of the determinant on positive definite matrices, we obtain
\[
 \begin{aligned}
 \frac{\det(H+C^*E^*EC)}{\det H}
   &=\det(I_k+X^*T^*E^*ETX)\\
   &\le\det(I_k+\alpha^2X^*T^*TX)\\
   &=\det(I_p+\alpha^2TXX^*T^*)\le\det(I_p+\alpha^2TT^*).
 \end{aligned}
\]
The change of size uses equality of the nonzero squared singular values of a matrix and its adjoint.
Monotonicity follows by conjugating by the inverse square root of the smaller positive matrix and multiplying eigenvalues.
Now \(I_p+\alpha^2TT^*\le\max(1,\alpha)^2(I_p+TT^*)\).
The [upper estimate of C858 v21, (2)](Yin_C_G0858_v21.md#determinant) gives (3) for every \(p\), including \(F=\varnothing\).
For real \(S,M_j,E\), all the matrices are real since the boundary weight is invariant under conjugation and the series have real coefficients.
The same square root of the determinant measures the real Euclidean volume in those coordinates, with no doubling of the logarithm.

<a id="padding"></a>
## The trace section at a prescribed degree bound

In the trace setting fix any integer \(n\ge0\), take \(p=g+n+1\), and use
\[
          M_U(z)=z^n U(z+z^{-1})\qquad (\deg U\le n).
\]
The images of \(1,X,\ldots,X^n\) are independent polynomials by their distinct lowest powers.
For \(U\ne0\) put \(a_U=z^{g+n}A(z+z^{-1})\), and take \(a_0=0\).
Then \(a_U\) is reciprocal with respect to degree \(2p-2\), allowing zero padding at both ends.
Also
\[
                    a_U\equiv M_U\phi\pmod{z^p}.
\]
Indeed \(\phi=z^g\sqrt{Q_2Q_4}(z+z^{-1})\) as germs at zero, and every negative power of \(X=z+z^{-1}\) vanishes there.
Consequently one can take for \(E\) the reflection
\[
       (y_0,\ldots,y_{p-1})\longmapsto
           (y_0,\ldots,y_{p-1},y_{p-2},\ldots,y_0).
\]
Its squared operator norm is at most two.
For any real basis of the trace polynomials of degree at most \(n\), (3) gives
\[
       \frac12\log\frac{\det H_1}{\det H}
          \le\frac{(g+n+1)(g+n)}4L(F)+(g+n+1)\log 2 ,             \tag{4}
\]
where \(H,H_1\) represent \(\int |M_U|^2|S|\,d\omega\) and \(\int (|M_U|^2|S|+|a_U|^2)\,d\omega\), respectively.
For \(\deg U<n\), the common padding factor \(z^{n-\deg U}\) leaves both boundary norms unchanged.

<a id="distinct"></a>
## A cut obtained from the logarithmic derivative

Use the [general assumptions of (2)](#height).
Put \(R=a^2/(SM^2)\), \(d=\max(2\deg a,\deg(SM^2))\), and let \(\mathcal Z\) be the distinct open disk zeros and poles of the reduced \(R\).
We claim
\[
        (b-1)L(F)\le
          \sum_{x\in\mathcal Z}\log(1/|x|)+\log(400e d^3).          \tag{5}
\]
This is immediate for \(b=1\), so assume \(2\le b\le d\).
The logarithmic derivative \(Y=R'/R\) has order \(b-1\) at zero since \(R-1\) has order \(b\).
It is a sum of simple fractions with residues the signed orders of \(R\), of total absolute value at most \(2d\).
In particular \(Y(\infty)=0\).
The odd residues in the open disk occur exactly at the reciprocals of the points of \(F\).

Set \(r=1-1/(2d)\) and choose \(\eta\) between \(1/(100d)\) and \(1/(50d)\) avoiding the finitely many moduli of critical values of \(Y\).
On the sphere in the variable \(z\) put
\[
       K'=\{|z|\ge r\}\cup\{|Y(z)|\ge\eta\},\qquad
       K=\{1/z:z\in K'\}.
\]
Thus \(K\) is compact in the plane since \(0\notin K'\), and \(K\) contains the closed unit disk and \(F\).
Each component of \(K'\) disjoint from \(\{|z|\ge r\}\) has boundary consisting of smooth closed curves on the level \(|Y|=\eta\).
Indeed the level is a compact regular real analytic one-dimensional manifold in the plane with finitely many components, and such a component of \(K'\) is a whole component of the superlevel set.

The total length of these boundaries is at most \(16d\).
To see this, write \(Y=P_0/Q_0\) in reduced form with both degrees at most \(2d\), by the simple fractions.
The level has real polynomial equation \(|P_0|^2-\eta^2|Q_0|^2=0\) of degree at most \(4d\).
Almost every vertical or horizontal line therefore meets it at most \(4d\) times.
The total variation of the first coordinate along the indicated boundaries is bounded by the integral of the vertical intersection counts over \([-1,1]\), hence by \(8d\).
Indeed split each analytic curve at the finitely many extrema of that coordinate and add the lengths of its projected monotone arcs.
No closed regular component can lie on a line.
The same estimate applies to the second coordinate, and the sum bounds arclength.

On the oriented boundary of each such component the integral of \(Y\,dz\) is \(2\pi i\) times the sum of the enclosed residues, with holes excluded.
Its modulus is bounded by \(16d\eta<2\pi\), so the sum vanishes.
In particular each component away from the outer ring contains an even number of the points \(1/\xi\), \(\xi\in F\).
For a closed curve \(\gamma\) in the complement of \(K\) the winding number is constant on each component of \(K\).
The component containing the disk contributes zero after subtracting the winding at zero, and each other component contains an even number of points of \(F\).
This proves admissibility of \(K\).

Now put
\[
             W(z)=\prod_{x\in\mathcal Z}\frac{z-x}{1-\bar xz}.
\]
As in [the odd contour argument](Yin_C_G0966_v3.md#contours), \(WY\) is holomorphic in the disk and on \(|z|\le r\) its modulus is at most \(4d^2\).
For each interior pole use its factor of \(W\) to cancel the denominator of its simple fraction, leaving a denominator of modulus at least \(1-r\).
The same lower bound holds directly for poles on or outside the unit circle.
The zero at the origin therefore gives
\[
             |WY(z)|\le 4d^2(|z|/r)^{b-1}\le 4e d^2|z|^{b-1}
                       \qquad(|z|\le r),
\]
since \((b-1)\log(1/r)\le1\).
At points of \(K'\) with \(|z|<r\) we have \(|Y|\ge\eta\), so
\[
        (b-1)\log(1/|z|)\le -\log|W(z)|+\log(400e d^3).
\]
At a pole the right hand side is infinite.
The inequality also holds for \(r\le |z|<1\) by the bound on \((b-1)\log(1/r)\).

Let \(\omega_K\) denote the equilibrium probability on \(K\) and \(U_K(v)=\int\log(1/|v-u|)\,d\omega_K(u)\).
By [C855 v8, (4)–(5)](Yin_C_G0855_v8.md#disk), \(U_K\le-\log\operatorname{cap}K\) everywhere with equality in the open disk, \(\omega_K\) has no mass in that disk, and \(\int\log|u|\,d\omega_K(u)=\log\operatorname{cap}K\).
For each \(x\in\mathcal Z\) we have
\[
 \int\log\left|\frac{u-\bar x}{1-xu}\right|\,d\omega_K(u)
   =\log(1/|x|)+U_K(1/x)-U_K(\bar x)\le\log(1/|x|).
\]
Integrate the preceding bound for \(z=1/u\) against \(\omega_K\), including the unit circle where both logarithms involving \(z,W\) vanish.
This proves (5) since \(L(F)\le\log\operatorname{cap}K\).
For trace multipliers \(d=4N\) and every point of \(\mathcal Z\) is a root of \(A^\sharp U^\sharp S\).
The root formula then gives the second line of (1).

<a id="odd"></a>
## From odd root counts to capacity

Return to the [trace assumptions](#statement).
For each open disk root \(x\) of \(S\) put \(t_x=1-|x|\) and let \(\Delta_x\) be its distance to the nearest other open disk root, taking \(\Delta_x=1\) if there is none.
Set \(k_x=1+\log^+(t_x/\Delta_x)\).
For any subset \(I\) of these roots with \(|x-y|\ge\max(t_x,t_y)\) whenever \(x\ne y\) belong to \(I\), we have
\[
       \boxed{\quad \sum_{x\in I}\frac{t_x^2}{k_x}\ll L(F)
                    \le \frac14\sum_{\xi\in F}\log^2|\xi| .\quad}     \tag{6}
\]
The upper bound follows by adjoining one radial slit for each point to the closed disk, using [C855 v2, (SC1)–(SC2)](Yin_C_G0855_v2.md#argument) and \(2\log\cosh(v/2)\le v^2/4\).
Each slit joins its endpoint to the disk, so the resulting compact set satisfies the winding condition.

For the lower bound use the [minimizer of C858 v21](Yin_C_G0858_v21.md#capacity), denoted by \(K_0\).
Let \(K'_0\) be its inverse image under \(z\mapsto1/z\) on the sphere.
On the complement of \(K'_0\) in the open disk there is a continuous choice of \(w\), including at zero, by the sign of the difference of the Green functions.
For \(r_x=\min(t_x/4,\Delta_x/2)\) each circle \(|z-x|=s\), \(0<s\le r_x\), meets \(K'_0\).
Otherwise the winding of \(\mathcal B\) on it would be even although it encloses exactly one simple zero and no poles.
By compactness the center belongs to \(K'_0\) as well.
On \(K'_0\cap\{|z-x|\le r_x\}\) choose a probability \(\nu_x\) whose image under \(z\mapsto|z-x|\) is uniform on \([0,r_x]\).
This uses the [probability lifting argument](Yin_C_G0855_v9.md#power) for a continuous surjection of compact sets.

Under inversion the exterior Green kernel in the [variational formula of C855 v9, (5)](Yin_C_G0855_v9.md#variation) becomes
\[
             G(z,u)=\tfrac12\log\left(1+
                 \frac{(1-|z|^2)(1-|u|^2)}{|z-u|^2}\right).
\]
On the support of \(\nu_x\) the depth \(1-|z|\) is between \(3t_x/4\) and \(5t_x/4\).
Hence its Green energy is \(O(k_x)\).
Indeed \(|z-u|\ge\big||z-x|-|u-x|\big|\), so after scaling the two radii by \(r_x\) the kernel is bounded by \(O(1)+\log(t_x/r_x)+\log(1/|s-v|)\) for \(s,v\in[0,1]\).
The last logarithm has finite integral on the square.
For \(x\ne y\) in \(I\) the mutual energy is \(O(t_x t_y/|x-y|^2)\), since points in the two supports are at distance at least \(|x-y|/2\).

Use \(\nu=\sum_{x\in I}(t_x/k_x)\nu_x\) and \(Q=\sum_{x\in I}t_x^2/k_x\).
We claim its Green energy is \(O(Q)\).
The diagonal terms sum to \(O(\sum_{x\in I}(t_x/k_x)^2 k_x)=O(Q)\).
For the cross terms it suffices to show
\[
                \sum_{\substack{y\in I,\ y\ne x\\t_y\le t_x}}
                    \frac{t_y^2}{|x-y|^2}\ll1 .
\]
In a shell \(R\le |x-y|<2R\), \(R=2^j t_x\), \(j\ge0\), the disks centered at these \(y\) of radii \(t_y/4\) are disjoint.
They lie within \(3R\) of \(x\) in the boundary strip \(0<1-|z|\le5t_x/4\).
Its area inside that ball is \(O(Rt_x)\), by integrating in the radial coordinate since the length of any centered circle inside a ball of radius \(3R\) is \(O(R)\).
For radius at most \(6R\) the whole circumference is \(O(R)\), and at larger radius the intercepted arc is shorter than a semicircle and has chord at most \(6R\).
Thus the shell contributes \(O(t_x/R)\), which sums to a constant.
Charging each cross term to the deeper center proves the claim.

The image of \(\nu\) under inversion is carried by \(K_0\) outside the disk, with logarithmic moment \(\int\log(1/|z|)\,d\nu(z)\ge 3Q/4\).
For \(Q>0\) the moment squared is at most \(L(F)\) times its Green energy by the variational formula.
This proves (6), with the empty subset immediate.
In particular a singleton recovers the term \(J(S)\) of [C966 v3](Yin_C_G0966_v3.md#statement).
If the whole list satisfies the stated separation, all \(k_x=1\) and \(t_x\) is comparable to \(\log(1/|x|)\) since \(\log(1/|x|)\le6\).
Then \(L(F)\) is comparable to the full sum of squared depths.

For the real exterior roots of \(P\) let \(\beta_1>\cdots>\beta_m>0\) list their logarithmic moduli.
They are distinct because opposite roots would coincide after squaring.
Set \(E(P)=\sum_{j=1}^m(-1)^{j-1}\beta_j^2\) also when \(\mu>1/4\), using zero for an empty list.
One has
\[
                         L(F)\ge\log(1+3E(P)).                     \tag{7}
\]
In fact, let \(f(s)\) be the parity of the number of \(\beta_j>s\) and \(q(s)\) the parity of the number of \(\xi\in F\) with \(\log|\xi|>4s\), both in \(\{0,1\}\).
The [parity calculation before squaring](Yin_C_G0966_v3.md#real) gives \(q(s)\ge f(s)-f(2s)\) for all \(s>0\), since the nonreal roots occur in conjugate pairs.
Thus \(\int_0^\infty s q(s)\,ds\ge(3/4)\int_0^\infty s f(s)\,ds=3E(P)/8\).
Apply the [radial comparison of C855 v8, (3)](Yin_C_G0855_v8.md#statement) to the monic squarefree \(S=P_2P_4\), with exterior germ \(\sqrt{P_2/P_4}\) equal to one at infinity.
The rational function has a simple zero or pole at each root of \(S\) and no other finite zeros or poles.
The comparison bounds \(L(F)\) below by
\[
      \log\left(1+\tfrac12\int_0^\infty 4\sinh(4s)q(s)\,ds\right)
            \ge\log\left(1+8\int_0^\infty s q(s)\,ds\right).
\]
Indeed the odd intervals pair successive exterior depths in descending order, appending zero if needed.
This proves (7).
For Salem inputs, (6) and (7) give \(\log(1+3\mu^2)\le L(F)\le5\mu^2\).
The comparison identifies a cost in the multiplier construction without excluding shrinking records.

## Assessment history

### Decision capacity

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:24 |
| status | proved |
| reason | I accept the bounds from the other point over zero and from the level set of the logarithmic derivative. The norm on multipliers makes the coefficient map for the unbranched factor a contraction. This accounts for the rectangular matrices and the possible padding of a shorter multiplier. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Origin](#origin) | Shared capacity, separate determinant and multiplier questions, project attribution links. |
| statement | [Statement](#statement) | All trace assumptions, every nonzero complex multiplier, both lines of (1), integral replacement and comparison scope. |
| argument | [Factorization](#factor) | All complex polynomials with constant term one, interior multiplicities, boundary zeros and real symmetry. |
| argument | [Height](#height) | Both signs, nonzero error, (2), empty branch set, Poisson limit and normalized Wronskian application. |
| argument | [Compression](#compression) | Every polynomial basis of a subspace, rectangular map, norm bound, all section lengths, (3) and real volume. |
| argument | [Padding](#padding) | Every nonnegative degree bound, lower degrees, zero, reflection, real bases and (4). |
| argument | [Distinct points](#distinct) | Reduction, regular levels, length, residue parity, equilibrium integral, (5) and the trace specialization. |
| argument | [Odd counts](#odd) | Every separated subset, both bounds of (6), the real list, (7), normalization, Salem specialization and limits. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms, probability integral, Jensen formula and unit roots. |
| dependency | [Trace notation](Yin_C_G0966_v1.md#statement) | Input powers, measures, trace lift, reciprocal roots and truncation. |
| dependency | [Trace identity](Yin_C_G0966_v1.md#trace) | Degree, nonvanishing, lifted error and order for arbitrary complex coefficients. |
| dependency | [Wronskian](Yin_C_G0966_v1.md#wronskian) | Equation (3) on the normalized complex pair, degree ratio and common factors. |
| dependency | [Earlier costs](Yin_C_G0966_v3.md#statement) | Definitions of both root quantities and comparison of the distinct point errors. |
| dependency | [Contour estimate](Yin_C_G0966_v3.md#contours) | Simple fractions, Blaschke cancellation and vanishing of the logarithmic derivative. |
| dependency | [Real parity](Yin_C_G0966_v3.md#real) | Parity before the small-radius estimate and the alternating integral. |
| dependency | [Disk problem](Yin_C_G0858_v21.md#statement) | Finite distinct exterior set, capacity and corrected winding condition. |
| dependency | [Exterior germ](Yin_C_G0858_v21.md#exterior-germ) | Constant factor, branch points and signs over zero. |
| dependency | [Volume convention](Yin_C_G0858_v21.md#coefficient-volume) | Truncated multiplication and square root of the determinant. |
| dependency | [Green constant](Yin_C_G0858_v21.md#green-constant) | Unit logarithmic pole, equality (1) and attainment. |
| dependency | [Finite determinant](Yin_C_G0858_v21.md#determinant) | Upper half of (2) at every positive length, including the empty set. |
| dependency | [Minimizer](Yin_C_G0858_v21.md#capacity) | Projected zero set and choice of sheet throughout its complement. |
| dependency | [Capacity convention](Yin_C_G0855_v2.md#sources-and-proof-interfaces) | Transfinite diameter and Green normalization at infinity. |
| dependency | [Slits](Yin_C_G0855_v2.md#argument) | SC1 and SC2 with common disk of radius one and repeated directions allowed. |
| dependency | [Disk potentials](Yin_C_G0855_v8.md#disk) | Equations (4) and (5), interior constancy and vanishing interior mass. |
| dependency | [Radial comparison](Yin_C_G0855_v8.md#statement) | Hypotheses, parity, endpoint convention and lower bound (3). |
| dependency | [Probability lift](Yin_C_G0855_v9.md#power) | Continuous surjection between compact plane sets. |
| dependency | [Variational formula](Yin_C_G0855_v9.md#variation) | Inversion of the kernel and the moment bound from (5) for arbitrary finite positive mass. |
| review | [R2597](../audits/reviews/Yin_R_G2597_v1.md#finding) | Isolated independent review of the individual inequalities, determinant comparison, cuts, energy estimates and consequences for real roots. |

## Current assessment

[Selected decision](#decision-capacity)
