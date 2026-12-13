---
author: Yin
---

# First deviations of meromorphic half-plane maps omitting the vertices of a regular polygon

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-12T19:10 UTC, I completed an independent mathematical review for Yin of [Yin_C_G0345_v905](../../claims/Yin_C_G0345_v905.md#test), lines 1–264, SHA-256 `DE9761FCE779EF0C31B13B0974C50656BC03BBE01C6400D25D84ABFC4AC0FA91`.
I was a separate Codex reviewer outside proof development, with no proposer discussion.
I read the fixed text and checked the necessary premises before consulting related source notes or downstream uses.
I relied on no previous project proof finding.

**Mathematical verdict.** The argument supports all three estimates, including the uniformity and strict inequalities in the statement, for every integer \(n\ge7\).
I found no unresolved mathematical premise.
The source locators need attention as detailed below.
This finding is available for a separate assessment decision and makes no adoption.
It covers neither a polynomial application nor completion of G0001.
The [v903 comparison](../../claims/Yin_C_G0345_v903.md#statement) indeed has a loss \(C\log(2n)/n\) that need not leave a positive bound at a given fixed order.
It supplies no premise to this proof.

### Cover, cusps and Schwarzian

The punctured sphere is a connected surface with simply connected coordinate neighborhoods.
Its simply connected cover inherits holomorphic charts, cannot be compact by surjectivity, and cannot be the plane since sending one missing point to infinity would give an entire covering omitting at least two finite values.
Uniformization therefore gives the disk, with local inverse charts also over infinity.
The inclusion of the open disk lifts injectively since its composite with \(\pi\) is the identity.
Uniqueness after fixing zero and the positive derivative gives conjugation symmetry and rotation equivariance, as one sees by conjugating the covering by either symmetry.
The real derivative of \(\phi\) on \([0,1)\) stays positive by local univalence.
The increasing limit must be one, since an interior limit would map to one.
Evenly covered neighborhoods give the asserted continuation across regular arcs.

A peripheral loop has winding one in a plane chart sending another puncture to infinity.
Its class thus injects the local infinite cyclic group into the deck group.
In the intermediate cyclic cover the lifted inclusion induces an isomorphism on fundamental groups by the lifting criterion and injectivity for coverings.
A nonidentity deck map has no interior fixed point.
In upper half-plane coordinates its real fractional linear form therefore has either two boundary fixed points or a repeated one.
Sending those points to \(0,\infty\) in the first case gives a dilation by \(\lambda>1\) up to inversion.
The logarithm gives a strip of height \(\pi\) modulo period \(\log\lambda\), hence an annulus of inner radius \(e^{-2\pi^2/\log\lambda}>0\) and outer radius one.
Removability of the bounded lift would give winding zero.
In the repeated case the generator can be taken as translation by one, whose quotient coordinate \(e^{2\pi i\tau}\) gives a punctured disk.
The bounded lift extends with a simple zero since the winding has absolute value one and its order is nonnegative.

Write \(\rho=|z-\zeta|\), \(h_0=\log(1/\rho)\).
Taking a logarithm of the simple zero gives \(\tau=(\log(z-\zeta)+h(z))/(2\pi i)\) with \(h\) holomorphic.
On the inward sector the argument stays bounded, so \(\Re\tau=O(1)\), \(\Im\tau=h_0/(2\pi)+O(1)\) and \(|\tau'|\asymp1/\rho\).
For a half-plane to disk map \(e^{i\theta}(\tau-p)/(\tau-\bar p)\), \(\Im p>0\), this gives both (3) and
\[
  1-|\phi|^2=\frac{4\Im p\,\Im\tau}{|\tau-\bar p|^2}\asymp_n h_0^{-1}.
\]
The bounds extend to the adjacent arcs and the finitely many punctures cause no loss for fixed \(n\).

Changing root or sheet postcomposes the local inverse with a lifted rotation or deck automorphism, so its Schwarzian is single-valued.
With \(u=x\) at zero and \(u=1/x\) at infinity, the chain rule for a univalent germ composed with \(u^q\) gives leading term \((1-q^2)/(2u^2)\) and remainder \(O(|u|^{2q-2})\).
Single-valuedness reduces this remainder to at most a simple pole.
At one we may drop the outer Möbius map and use the logarithmic germ \(f\), for which \(f''/f'=-1/(x-1)+O(1)\), giving coefficient \(1/2\).
Inversion contributes the factor \(x^{-4}\) and zero Schwarzian, so the difference of two candidates is \(O(x^{-3})\).
Multiplication by \(x(x-1)\) makes that difference entire and vanishing at infinity.
This proves uniqueness, including the condition at the regular value infinity of the original covering.

### Gamma normalization and numerical margin

Both beta parameters \(1/2\pm q\) are positive.
The binomial expansion integrates termwise on \(|x|\le r<1\), and on compact subsets of the slit plane \((1-tx)^{-1/2}\) is bounded with strictly positive real part.
In particular \(H_-\ne0\) there.
For the exponent \(d=0\) or \(q\), substitution of \(x^d\sum c_jx^j\) gives
\[
 \frac{c_j}{c_{j-1}}
 =\frac{(j+d-1/2)(j+d-1/2-q)}{(j+d)(j+d-q)},\qquad j\ge1 .
\]
This matches \(H_-\) and \(x^qH_+\) respectively, with independence from distinct exponents.
For their quotient \(Y=x^qH_+/H_-\) the Wronskian gives \(Y''/Y'=-P-2H_-'/H_-\).
Substituting \(P=(1-q)/x-1/(1-x)\) and \(Q=-(1/2)(1/2-q)/(x(1-x))\) gives
\[
  2Q-P'-P^2/2=
  \frac{1-q^2}{2x^2}+\frac1{2(1-x)^2}+\frac1{2x(1-x)} .
\]
This has exactly the required behavior at all three points.
The chain rule gives zero Schwarzian for \(W=D\circ Y^{-1}\) locally, hence a Möbius map by solving \(u'=u^2/2\) for \(u=W''/W'\).
It fixes zero and commutes with multiplication by \(e^{2\pi iq}\ne1\), forcing a scalar.

Let \(I_\pm\) be the unnormalized integrals and \(A_\pm=I_\pm(0)\).
Both integrals diverge at \(1^-\) by monotone convergence, while \(1-t^{2q}=O(1-t)\) at one makes the difference bounded.
Thus \(Y(1^-)=A_-/A_+=R\) by the beta integral.
It follows that \(\psi=I_+/I_-=R^{-1}H_+/H_-\) and \(\pi'(0)=R\), with the scalar determined on the positive ray and the identity extended throughout the disk.

Duplication at \(1/2\pm q\) yields the stated \(2^{4q}\) formula.
Expanding the log gamma factors at \(\pm q,\pm2q\) is absolutely convergent.
The linear and even contributions from those factors cancel and the odd coefficients are \(2(2^m-2)\zeta(m)/m\).
For \(m\ge3\), \(\zeta(m)\le1+\int_1^\infty t^{-3}\,dt=3/2\), giving the stated geometric tail.
The odd logarithm series at \(1/3\) gives \(\log2\le25/36<0.7\), and at \(t=27/127\) gives \(\log(1.54)>2(t+t^3/3)>0.426\).
Thus \(0<\log R<2/5+8/315=134/315<0.426\).
Since \(1.54^2-1.54-1<0\), the golden ratio comparison follows.
Both summands on the right of (1) increase with their positive arguments \(R,q\), whence
\[
 R-R^{-1}+\frac{q}{2(1-q^2)}
 <\frac{77}{50}-\frac{50}{77}+\frac7{96}
 =\frac{178067}{184800}<1 .
\]

### Coefficients

Schwarz applied to \(\phi\) and surjectivity of \(z\mapsto z^n\) on the disk give \(|\psi|\le1\), so \(B\) is a disk contraction with \(B(0)=0\).
For \(\Im x>0\) the phase \(\theta(t)\) of the kernel has derivative \(\Im x/(2|1-tx|^2)>0\) and lies in \((0,\pi/2)\) for \(0<t<1\).
The paired double integral has positive weights times \((t^{2q}-u^{2q})\sin(\theta(t)-\theta(u))\), positive off the diagonal.
Absolute integrability follows from the same beta bounds.
On \(x<1\) the ratio \(I_+/I_-\) is strictly between zero and one.
The real fractional linear map has positive determinant \(1-a^2\), so \(B\) preserves the upper half-plane and continues as a real function on that interval.

The radial measures for \(\Im B\) in disk coordinates have common mass \(\Im B(i)\).
The Poisson kernels for smaller disks converge uniformly in the integration variable at each fixed interior point, so a weak limit represents the function.
Continuous zero boundary values on compact subarcs exclude any measure below one.
Substituting \(\xi=(x-i)/(x+i)\) into \((1-|\xi|^2)/|\xi-\omega|^2\) gives \((1+t^2)\Im x/|x-t|^2\) for \(\omega=(t-i)/(t+i)\) and \(\Im x\) for \(\omega=1\).
The holomorphic kernel \((1+tx)/(t-x)\) is locally uniformly bounded off the cut even as \(t\to\infty\), and matching imaginary parts leaves a real constant.
Thus for \(j\ge1\)
\[
 b_j=c\,\mathbf1_{j=1}+\int_{[1,\infty)}(1+t^2)t^{-j-1}\,d\mu(t),\qquad c\ge0 .
\]
The integrands are bounded by two and nonincreasing in \(j\), including at \(t=1\).
Since \(H_+'(0)-H_-'(0)=q/(2(1-q^2))\), division of \(\psi'(0)\) by \(1-a^2\) gives exactly (5).

### Real-ray decay, moving values and resonances

For \(0<c<\eta\), the ray hypothesis bounds \(e^{cw}H\) there, allowing a constant depending on \(H,c\).
The rotated \(3/2\) power has argument in \([-3\pi/8,3\pi/8]\) in each corresponding quadrant.
Its damping beats \(e^{c|w|}\) uniformly at infinity.
The limsup bound on the imaginary axis includes the vertex by boundedness of \(H\).
Applying the maximum principle and then removing the damping gives a bounded analytic function on the half-plane.
On \(\Re w=\epsilon>0\) its norm is at most \(e^{c\epsilon}\|H\|_\infty\).
Poisson reproduction to the right of that line gives the same bound inside.
Sending \(\epsilon\downarrow0\) and then \(c\uparrow\eta\) proves (6) with no ray-dependent constant.

For (7) only the bounded \(D\) needs to be reproduced.
The \(V\) part of its boundary values costs at most \(e^{\eta\epsilon}\) by positivity and mass one.
For \(\lambda=\eta-t>0\) the bounded extension of \(e^{\lambda(\epsilon+iy)}\) is \(e^{\lambda(2\epsilon-\bar w)}\), giving the asserted cost at \(s>\epsilon\).
Taking the limit proves (7) even for an empty sum.

In all three cases the local branch at a sufficiently large real point determines a unique global lift.
Uniqueness along the remaining ray gives agreement with that branch wherever the tail stays in its chart.
Poles cause no obstruction.
In the zero case (6) puts \(g(s)\) in \(|z|\le e^{-s}\), giving the scaled bound \(R+O_n(e^{-s})\).
In the moving case the model lies in the disk even if \(v^n=1\).
Both lifts decay at rate \(\beta\), so (6) gives the two contractions tending after normalization to \(a\).
Analyticity of \(\phi\) near zero and of the disk automorphism near \(a\) gives the ray rate \(1-\beta\) for \(V-V_0\).
Its norm is at most two, giving (8), and (4) gives \(V_0=B(v^n e^{-n\beta w})\).

Set \(h=n\beta\) and \(\eta=1-\beta\).
After subtraction of the terms \(jh<\eta\), the scaled tail of \(V_0\) is bounded by the geometric series from (5) for \(\Re w\ge1\) and by boundedness and finite subtraction in the other strip.
Thus (8) supplies the boundedness required in (7).
Combining (7) and the remaining tail gives, for \(s>0\),
\[
 e^{\eta s}|V(s)-V_0(s)|\le 1+\sum_{j\ge1} b_j e^{-|jh-\eta|s}.
\]
Only \(j\) with \(\beta=1/(jn+1)\) can contribute a nonvanishing term, and then there is just one, of size at most \(b_1\).
The rest tends uniformly to zero in \(F,v\) by geometric domination for \(s\ge1\) at fixed \(n,\beta\).
Both arguments of the inverse automorphism tend uniformly to zero by (8) and the formula for \(V_0\).
Its divided difference is \((1-a^2)/((1+aV)(1+aV_0))\), while that of \(\pi\) tends uniformly to \(R\) since both lifts have modulus at most \(e^{-\beta s}\).
These divided differences also apply by continuity at coincidence.
Restoring \(e^{-\beta s}\) gives (1) since \(R(1-a^2)b_1=q/(2(1-q^2))\).
No uniform passage in a varying \(\beta\) is needed or certified.

### Stationary values and the mean

For each regular \(v\), the centered disk automorphism applied to the lift has the ray decay of \(F-v\) and is bounded by one.
Equation (6) therefore gives the stated \(\Pi_v\) representation for every \(s>0\).
Differentiation at zero gives \(|\Pi_v'(0)|=(1-|\phi(v)|^2)/|\phi'(v)|\), with uniform Taylor control on compact subarcs.
For the whole family, if no common small disk had a Euclidean bound one could choose \(|z_k|\le1/k\) and \(|\Pi_{v_k}(z_k)|>k\), allowing poles.
Since the family omits three fixed points, Montel gives a subsequence converging locally uniformly in the spherical metric.
Its limit has modulus one at zero, contradicting divergence at \(z_k\to0\).
Cauchy estimates on a smaller disk give the fixed-\(n\) bound for large \(s\).
The remaining bounded range uses \(d_v\le2\), including \(d_v(\infty)=1\).

The cusp estimates above dominate both absolute logarithms by \(O_n(1+|\log\rho|)\).
For \(z=r\zeta e^{it}\), \(1/2\le r<1\), \(|t|\le\pi\), the identity \(\rho^2=(1-r)^2+4r\sin^2(t/2)\) gives integrable angular domination.
Since \(\phi'\) never vanishes, the radial means of \(\log|\phi'|\) equal \(-\log R\) and so does their boundary limit.
The first Fourier coefficient of \(\phi(r\,\cdot)\) is \(r/R\), hence bounded convergence and Cauchy–Schwarz give \(\int|\phi|^2\,d\nu\ge R^{-2}\).
The tangent-line inequality for \(\log\) now gives (2) with upper bound \(\log(1-R^{-2})+\log R=\log(R-R^{-1})<0\).
The excluded vertices have zero arclength and are never used as lift centers.

### Source completeness and reliance

The candidate names several classical inputs without precise source locations.
For this review I checked and accept the following established statements at the uses above.
I inspected the statements, conventions and applicability without undertaking independent audits of the original proofs.

* [Hat02, author electronic edition, §1.3](../../literature/pdf/Hat02--author-electronic.pdf#page=70), Propositions 1.31, 1.33–1.34, 1.36 and 1.39–1.40, supplies the covering, lifting, subgroup and quotient facts for the locally path-connected surfaces here.
  The lifts are holomorphic by local inversion.
  [Lukas Geyer, *Complex Dynamics*, draft of 16 November 2016, Theorems 6.7–6.8](https://www.math.montana.edu/geyer/2016-fall-m597/materials/s2016-complex-dynamics-notes.pdf#page=13) gives the simply connected alternatives and free Möbius action.
  [Tsogtgerel Gantumur, *Normal Families and the Theorems of Picard*, 7 December 2010, Theorem 1, Definition 8 and Theorem 12](https://www.math.mcgill.ca/gantumur/math566f10/notes/notes6.pdf) gives constancy for entire functions omitting two finite values and normality for meromorphic families omitting three fixed values.
* [ABR01, second edition, 17 July 2020 copy](../../literature/pdf/ABR01.pdf) gives the mean and boundary maximum principles (1.4, 1.10–1.11), disk kernel and reproduction (1.15, 1.20–1.21), weak limits and positive representation (6.9, 6.12, 6.15), the holomorphic Schwarz lemma (p. 123), and half-space Poisson bounds and reproduction (7.3, 7.5).
  Here the disk uses probability arclength, and the shifted half-plane functions are bounded and continuous up to the shifted line.
  The Phragmén–Lindelöf argument is proved locally and agrees with [Leszek F. Demkowicz, *Lecture Notes on Non-Self Adjoint Operators and Related Topics*, 4 December 2024, Theorem 3.9 and note 24](https://oden.utexas.edu/media/pending_reports/book.pdf#page=50), with opening \(\pi/2\), log growth \(O(r)\) and finite boundary limsups.
* Nat26, NIST DLMF, [5.12.1](https://dlmf.nist.gov/5.12.E1), [5.5.1 and 5.5.5](https://dlmf.nist.gov/5.5), [5.7.3](https://dlmf.nist.gov/5.7.E3) and [5.8.2](https://dlmf.nist.gov/5.8.E2), checked online 2026-12-12 UTC, gives the beta integral, recurrence, duplication, log expansion and product at the positive arguments or shifts of modulus below one used here.

**Locator correction.** In [KRS11, arXiv:0911.0758v1](https://arxiv.org/pdf/0911.0758#page=8) the cited pages 8–11 are relevant, but §3 ends on p. 8.
The Schwarzian equation in Theorem 3.2 is followed by the rational and hypergeometric calculations in §4.1, Lemmas 4.5–4.6 and (4.2)–(4.4), pp. 10–11.
Formula (2.1) sends the orders \((1-q,1,1-q)\) to the parameters \((1/2,1/2-q,1-q)\).
One cannot directly invoke Theorem 2.1 in that ordering since it requires the second order to be below one.
[KR14, arXiv:1405.0383v1, Theorem 1.1](https://arxiv.org/pdf/1405.0383#page=2) treats analytic disk maps omitting the roots, so it does not supply the meromorphic estimate.
Both references are comparisons.
For source completeness the consuming record should distinguish §§3 and 4.1 of KRS11 and retain precise locations for the classical inputs above.
These are citation issues only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v905.md#test) | All three ray hypotheses and conclusions, meromorphic target, fixed parameters, uniformity, distance and constants. |
| [Finding](#finding) | [Covering](../../claims/Yin_C_G0345_v905.md#cover) | Universal cover, cusp estimates, unique Schwarzian, quotient, gamma factors and numerical bounds. |
| [Finding](#finding) | [Coefficients](../../claims/Yin_C_G0345_v905.md#coefficients) | Disk and upper half-plane maps, representing measure and every coefficient in (5). |
| [Finding](#finding) | [Decay](../../claims/Yin_C_G0345_v905.md#decay) | Ray-to-half-plane estimate (6) and removal of finite lower frequencies in (7). |
| [Finding](#finding) | [Moving values](../../claims/Yin_C_G0345_v905.md#moving) | Zero and moving lifts, (8), all resonances and restoration of the scaled constant in (1). |
| [Finding](#finding) | [Stationary values](../../claims/Yin_C_G0345_v905.md#stationary) | Disk representation, compact and global bounds, logarithmic integrability and both parts of (2). |
