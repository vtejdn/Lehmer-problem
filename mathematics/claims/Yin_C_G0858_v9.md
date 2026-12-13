---
author: Yin
---

# The good-prime growth of the square determinants equals a canonical height

<a id="statement"></a>
## A limit over all nonzero indices

Use the [square window](Yin_C_G0858_v8.md#statement).
Thus \(P\) is a monic irreducible reciprocal integer polynomial of degree \(d\) with constant term one and positive total logarithmic Mahler measure \(\mu\), and every positive power of a root preserves degree \(d\).
Write
\[
  P_e(x)=\prod_{P(\alpha)=0}(1-\alpha^e x),\quad A=P_2,\quad B=P_4,\quad
  \sqrt{A/B}=\sum_{i\ge0}a_i x^i,\quad a_0=1,\quad
  \Delta_m=\det(a_{i+j+1})_{0\le i,j<m}.
\]
The curve \(X:y^2=AB\) has genus \(g=d-1\).
Write \(H=\infty_++\infty_-\) for the fibre over infinity, \(Q_\pm=(0,\pm1)\), and \(D_B\) for the ramification divisor over the roots of \(B\), with each geometric point counted once.
Put
\[
        J=\operatorname{Pic}^0(X),\qquad
        Z=[Q_--Q_+],\qquad L_0=\mathcal O_X(D_B-H).
\]
We write \(L_0+W\) for the degree \(g-1\) class given by tensoring \(L_0\) with a representative of \(W\in J\).
Let \(\Theta_0\) be the reduced divisor on \(J\) given geometrically by \(h^0(L_0+W)>0\).
It is a symmetric theta divisor and \(0\notin\Theta_0\), as checked below.
The point \(Z\) itself is allowed to be on the divisor.

**Definition.**
Use the logarithmic Néron–Tate height \(\widehat h_{\Theta_0}\) for one copy of this divisor, with no division by the dimension, as in the [local and global conventions](../audits/literature/dJM14/Yin_U001.md#normalization).
Call \(p\) good if \(p\nmid 2\operatorname{disc}(AB)\).
For a nonzero integer \(n\), its good part is the positive integer \(|n|_{\rm good}=\prod_{p\ {\rm good}}p^{v_p(n)}\).
With the [section counts and quadratic radial sum](Yin_C_G0858_v8.md#test) we have
\[
 \boxed{
 \begin{split}
 \lim_{\substack{m\to\infty\\\Delta_m\ne0}}
       \frac{\log|\Delta_m|_{\rm good}}{m^2}
 &=\lim_{\substack{m\to\infty\\\Delta_m\ne0}}
       \frac{\displaystyle\sum_{p\ {\rm good}}(\log p)
                    \sum_{s\ge1} b_{p,s}(m)}{m^2}\\
 &=T(P)=\widehat h_{\Theta_0}(Z)
       \le 5 E_2(P)\le 5\mu^2,
 \qquad E_2(P)=\sum_{P(\alpha)=0}(\log^+|\alpha|)^2 .
 \end{split}}                                                       \tag{1}
\]
The indices in both limits run over the entire infinite set of positive indices where the determinant is nonzero.
They are the same at every prime.
There is no uniform rate of convergence asserted in \(P\).

The main research agent for Yin developed this proof on 2026-12-12 UTC from the [height question](Yin_C_G0858_v8.md#height) raised by the simultaneous-cover delegate and the [earlier Jacobian proposal](../drafts/Yin_D_G0019.md#original-curve-costs).
The bridge is a fixed-size restriction map on the relative Jacobian.
Its determinant measures the same lifting depths as the growing square map, and its divisor has multiplicity one.
The fixed-place argument uses de Jong and Müller's presentation of Faltings's approximation theorem.
We need none of the formulas identifying division polynomials for their odd-degree pointed models.

<a id="translate"></a>
## A symmetric theta divisor avoiding the origin

The [model computation](Yin_C_G0858_v8.md#model) gives
\[
     \operatorname{div} B=2D_B-dH,\qquad
     \operatorname{div} x=Q_++Q_--H,\qquad
     \pi_*\mathcal O_X(D_B)=\mathcal O_{\mathbf P^1}^{\oplus2}
\]
for the double cover \(\pi\).
These formulas hold over \(\mathbb Q\) and on the good integral models over \(\mathbb Z_p\).
For the latter use the same two chart bases \(1,y/B\) and identities, since \(2\) and the discriminant are units.
The branch divisor is étale over the base there, and the geometric fibres are integral since \(AB\) has simple roots.
All classes, sections and identifications used below are made also over each such base.
In particular \(L_0\) has degree \(g-1\), and \(h^0(L_0)=0\) in every geometric fibre by the direct image \(\mathcal O(-1)^{\oplus2}\).
We have
\[
         L_0+mZ\simeq
         \mathcal L_m=\mathcal O_X((m-1)H+D_B-2mQ_+)                 \tag{2}
\]
by the divisor of \(x\).

In characteristic zero the canonical class is \((d-2)H\).
Indeed \(dx/y\) is regular and nonvanishing at finite unramified points and at simple branch points, where \(y\) is a parameter.
At either infinity it is \(-t^{d-2}dt/y'\) with \(t=1/x\), \(y'=t^dy\) a unit.
Thus \(L_0^{\otimes2}\) is canonical by the divisor of \(B\).
[Riemann–Roch and duality](../audits/literature/The26b/Yin_U006.md#the26b-u006) give \(h^0(L_0+W)=h^0(L_0-W)\) on geometric points.
The effective locus with its reduced structure is a translate of \(W_{g-1}\) and is an irreducible ample divisor giving the [principal polarization](../audits/literature/Mil86/Yin_U001.md#polarization).
Together these facts give the stated symmetry, ampleness and exclusion of the origin.

<a id="family"></a>
## Restricting a family at a fixed number of jets

Take the base \(S=\operatorname{Spec}\mathbb Q\) or \(\operatorname{Spec}\mathbb Z_p\) at a good prime.
The two-chart model \(\mathcal X\) is finite over the projective line, projective and smooth over \(S\), with section \(Q_+\).
Use [Milne, Theorem 8.1 and the smooth case following it](../audits/literature/Mil86/Yin_U001.md#jacobian).
The relative degree-zero Jacobian \(\mathcal J\) is an abelian scheme, and there is a family \(\mathscr L\) on \(\mathcal X\times_S\mathcal J\) representing \(L_0+W\).
Indeed take a family representing the identity map and tensor by \(L_0\).
Changing the chosen representative tensors it with a line bundle from \(\mathcal J\).

Set \(r=g+1\), write \(R=rQ_+\), and let \(q\) denote projection to \(\mathcal J\).
Use the restriction
\[
        \Phi:q_*(\mathscr L(R))\longrightarrow
              q_*\big(\mathscr L(R)|_R\big).                        \tag{3}
\]
Here \(R\) is pulled back on products.
Both modules are vector bundles of rank \(r\), and formation of both commutes with base change.
For the target, \(R\) is finite flat of degree \(r\), with local coordinate \(x\) along the section.
For the source, each geometric fibre has degree \(2g>2g-2\), so its first cohomology vanishes and its space of sections has dimension \(r\) by Riemann–Roch.

Here is a direct base-change check for the source.
Over a noetherian affine open \(\operatorname{Spec} C\) of \(\mathcal J\) take the direct image under the finite double cover to \(\mathbf P^1_C\).
This is a vector bundle because the cover is finite locally free and the input is invertible.
Its modules on the two charts are finite projectives over \(C[x]\) and \(C[x^{-1}]\), with the same localization on the overlap.
The difference map from their direct sum to that localization has kernel the sections and cokernel the first cohomology by the [affine Čech comparison](https://stacks.math.columbia.edu/tag/01XD), Stacks Project, Lemma 30.2.6, or the two-open sequence in the [proof of Lemma 30.4.2](https://stacks.math.columbia.edu/tag/01XI).
Each term is \(C\)-flat and its construction commutes with tensoring the base.
The cokernel is finite over \(C\), since for each generator on the first chart all sufficiently negative powers of \(x\) times that generator belong to the second chart, and nonnegative powers belong to the first.
It vanishes by the fibre calculation and Nakayama's lemma.
The kernel is therefore flat over \(C\) and commutes with arbitrary tensoring by the exact sequence with flat quotient.
It is also finite over \(C\).
Indeed embed the first chart module as a summand of a finite free module.
The images of the finitely many second-chart generators on the overlap have bounded highest Laurent degree, a bound retained under multiplication by polynomials in \(x^{-1}\).
Sections thus lie in a bounded polynomial range, and \(C\) is noetherian.
This proves the claim on both bundles.

The determinant in (3) is a section of the determinant of the target tensored with the inverse determinant of the source.
Twists by a line bundle from the parameter space cancel, by equality of ranks.
On every field its vanishing is equivalent to \(h^0(\mathscr L_W)>0\) by the restriction sequence.
Thus on the generic fibre its support is exactly \(\Theta_0\).
It has no vertical component at a good prime, since the special fibre is integral and the determinant is nonzero at its origin.
In particular it remains to check the generic multiplicity, since support alone does not determine the intersection number.

<a id="simple"></a>
## The multiplicity is one

Work over an algebraic closure of \(\mathbb Q\).
Choose one point \(P_0\) of \(D_B\) and put \(E=D_B-P_0\).
This is a reduced effective divisor of degree \(g\).
The global sections of \(\mathcal O_X(D_B)\) have basis \(1,y/B\).
As sections of this bundle, the first vanishes simply at every point of \(D_B\) and the second is nonzero there, since \(y/B\) as a rational function has a simple pole.
It follows that \(H^0(\mathcal O_X(E))\) is generated by the section represented by \(1\), with zero divisor \(E\).

Take a point \(P_1\) of \(E\), available also for \(g=1\).
Use the family \(U\mapsto\mathcal O_X(E-U)\) of degree \(g-1\) line bundles parametrized by \(X\), using the diagonal for the moving point.
After subtracting \(L_0\) it gives a morphism to \(J\).
Take the first-order motion of \(U\) at \(P_1\) that sends a parameter to \(\epsilon\) over \(k[\epsilon]/(\epsilon^2)\), where \(k=\overline{\mathbb Q}\).
At the closed point the kernel of (3) has dimension one, since the section of \(\mathcal O_X(E)\) vanishes at \(P_1\).
No nonzero member of this kernel lifts to a kernel section over the dual numbers.
Such a lift would be a section of the constant bundle \(\mathcal O_X(E)\) vanishing on the moving point and reducing to a nonzero multiple of \(1\).
Its sections over the dual numbers are exactly scalar multiples of that same section by flat base change from the field.
A scalar with nonzero reduction cannot cancel the simple zero evaluated at \(\epsilon\).
Any twist from the parameter space is trivial over this local ring.

For a square matrix of corank one on the closed fibre, invertible row and column operations over the dual numbers reduce it to an identity block and one scalar in \((\epsilon)\).
Failure of such a kernel lift means that the last scalar is nonzero, so the determinant is a nonzero multiple of \(\epsilon\).
Since \(J\) is smooth and \(\Theta_0\) geometrically irreducible, multiplicity greater than one would give zero under every such first-order motion at a point of the support.
This proves multiplicity one.
Over each good \(\mathbb Z_p\) the determinant therefore cuts out the closure of \(\Theta_0\) with its correct multiplicity.
Indeed \(\mathcal J\) is regular and the only possible additional prime divisor in the special fibre was already excluded.

<a id="local"></a>
## Local intersections from the original integral matrix

Normalize the local functions of \(\Theta_0\) as [in the height note](../audits/literature/dJM14/Yin_U001.md#normalization), using the single rational function with divisor \([2]^*\Theta_0-4\Theta_0\) scaled to have value one at zero.
It is regular and invertible there because zero avoids the support.
In particular \(\lambda_v(0)=0\) at every place.

At a good prime the [smooth proper model](../audits/literature/BLR90/Yin_U001.md#good) \(\mathcal J\) is the Néron model and has connected special fibre.
The closure of \(\Theta_0\) misses the zero section in this fibre.
Thus by [de Jong and Müller, Proposition 3.2](../audits/literature/dJM14/Yin_U001.md#normalization), the local function on the complement of \(\Theta_0\) is exactly the intersection valuation, since its additive constant is zero.

Fix \(m\ge1\) with \(\Delta_m\ne0\).
By [the jet criterion](Yin_C_G0858_v8.md#lifting) and (2) we have \(mZ\notin\Theta_0\).
At its integral section the two rank-\(r\) bundles in (3) become free \(\mathbb Z_p\)-modules.
Over \(\mathbb Z/p^s\mathbb Z\) the kernel of their reduced map is the space of sections of \(\mathcal L_{m,s}\), compatibly in \(s\), by the restriction sequence and the base-change calculation.
The chosen line bundle on the section represents (2) up to a free rank-one factor from the local base.
The number of Smith exponents at least \(s\) in (3) there is therefore \(b_{p,s}(m)\), by reduction of the kernel to depth one.
This is the same intrinsic image dimension as for the original \(2m\) columns, even when \(2m<r\).
The valuation of the determinant in (3) consequently gives
\[
              \lambda_p(mZ)=\sum_{s\ge1}b_{p,s}(m)=v_p(\Delta_m)
                   \qquad(p\ {\rm good}).                            \tag{4}
\]
This comparison does not choose bases of global sections at different values of \(m\) compatibly.

<a id="limit"></a>
## Omitting finitely many places

With weight \(n_\infty=1\) and \(n_p=\log p\), let \(S_0\) consist of infinity and the primes dividing \(2\operatorname{disc}(AB)\).
This is fixed for the input.
By the [global height sum](../audits/literature/dJM14/Yin_U001.md#normalization), quadraticity and (4),
\[
         \log|\Delta_m|_{\rm good}
            =m^2\widehat h_{\Theta_0}(Z)
                   -\sum_{v\in S_0} n_v\lambda_v(mZ) .               \tag{5}
\]
For each \(v\in S_0\) the summand before weighting is \(o_P(m^2)\) along the stated indices.
If \(Z\) is torsion only finitely many points outside the divisor occur.
Otherwise the multiples are distinct and the canonical height for this symmetric ample divisor is an ample Weil height.
Apply [Faltings's approximation theorem in the form of de Jong and Müller, Theorem 4.1](../audits/literature/dJM14/Yin_U001.md#approximation) with this height.
For every \(\epsilon>0\) it bounds \(\lambda_v(mZ)\) above by \(\epsilon m^2\widehat h_{\Theta_0}(Z)\) apart from finitely many indices.
The local function is bounded below because the divisor is effective.
This proves the assertion even if \(Z\in\Theta_0\).
Letting \(m\) tend to infinity in (5) now proves the equalities in (1).
The [complex bound on the same integral determinants](Yin_C_G0858_v8.md#test) gives the two inequalities.

The limit superior alone has a shorter explanation.
In the compact group \(\prod_{v\in S_0}J(\mathbb Q_v)\) there exist positive integers \(m_j\to\infty\) with \(m_j Z\to0\), by taking sufficiently widely separated differences of a convergent subsequence of multiples.
Compactness follows by projectivity over each local field.
Since the origin misses \(\Theta_0\), for large \(j\) these multiples miss it too and the continuous local functions are bounded near the origin.
Thus (5) realizes the displayed height on that subsequence.
The lower bounds for the finitely many local functions give the opposite bound on the limit superior.

In particular the [proposed linear lower bound](Yin_C_G0858_v8.md#test) would require a lower bound of order \(\mu\) for this specific canonical height.
Its upper bound is quadratic in \(\mu\) even if an arbitrary number of good primes is used.
The comparison proves neither such a lower bound nor nontorsion of \(Z\), and it does not resolve [the unrestricted problem](../tasks/Yin_T_G0002_v1.md#contract).

## Assessment history

### Decision canonical-height

| Field | Value |
| --- | --- |
| date | 2026-12-12T20:54 |
| status | proved |
| reason | The fixed restriction has multiplicity one and its local determinant has the same lifting counts at every good depth. Normalization at the origin removes the local constants. Approximation at the finitely many remaining places proves the limit even when the initial point lies on the divisor. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Height identity](#statement) | Both full-index limits, one theta divisor, all good primes and the quadratic bound for each fixed input. |
| argument | [Translate](#translate) | Canonical class, symmetry, principal polarization and the nonvanishing at zero. |
| argument | [Relative restriction](#family) | Base-change proof, rank and the determinant line, with the direct Čech locator supplied. |
| argument | [Multiplicity](#simple) | A first-order motion at a branch point and exclusion of higher multiplicities. |
| argument | [Local identity](#local) | Néron intersection and the original Smith depths. |
| argument | [Limit](#limit) | The finite set of places, the two types of points and the separate argument for the limit superior. |
| dependency | [Square window](Yin_C_G0858_v8.md#statement) | Curve and class, infinite admissible index set, exact Smith interpretation and complex upper bound. |
| dependency | [Riemann–Roch](../audits/literature/The26b/Yin_U006.md#the26b-u006) | Smooth geometric fibres and canonical class. |
| dependency | [Relative Picard scheme](../audits/literature/Mil86/Yin_U001.md#jacobian) | Pointed family over each good local base. |
| dependency | [Principal polarization](../audits/literature/Mil86/Yin_U001.md#polarization) | Effective locus and translation. |
| dependency | [Good reduction](../audits/literature/BLR90/Yin_U001.md#good) | Proper smooth extension as Néron model. |
| dependency | [Local heights](../audits/literature/dJM14/Yin_U001.md#normalization) | Intersection, functional equation and weighted sum. |
| dependency | [Approximation](../audits/literature/dJM14/Yin_U001.md#approximation) | Fixed-place estimate for all multiples avoiding the support. |
| review | [Independent finding](../audits/reviews/Yin_R_G1524_v1.md#finding) | Whole proof, sources and the alternative direct Čech reference. |

## Current assessment

[Selected decision](#decision-canonical-height)
