---
author: Yin
---
# Inverse-degree doubling distances in an irreducible Salem family below the plastic number

<a id="statement"></a>
## The limiting count integral

Set \(f(X)=X^3-X-1\), \(g(X)=X^3f(1/X)=1-X^2-X^3\), and let \(\theta>1\) be the real root of \(f\).
For integers \(h\ge0\), put
\[
 n=60h+8,\qquad F_n(X)=X^n f(X)-g(X),\qquad
 P_n(X)=F_n(X)/(X-1),\qquad d=n+2.
\]
The polynomials \(P_n\) are irreducible and reciprocal, their unique exterior roots \(\beta_n\) strictly increase to \(\theta\), and their logarithmic Mahler measures are \(\log\beta_n\).
Their leading terms \(X^d+X^{d-1}\) exclude a representation \(Q(X^k)\) with \(k>1\).

For the \(d\) roots \(z_i\) of \(P_n\), retain all ordered pairs and put
\[
 \delta(z,w)=\frac{|z-w|}{\max(1,|z|)\max(1,|w|)},\qquad
 A_2(t)=\#\{(i,j):\delta(z_i^2,z_j)<t\},\qquad
 H(t)=\frac2\pi\arcsin(t/2).
\]
The [signed count integral](Yin_C_G0905_v1.md#certificate) is
\[
 J_2(P_n;s)=\frac1d\int_s^2 \{d^2 H(t)-A_2(t)\}\,\frac{dt}{t}
 \qquad(0<s<2).
\]
Choose the real analytic phase \(\phi\) on \(\mathbb R\) with
\(e^{i\phi(t)}=g(e^{it})/f(e^{it})\) and \(\phi(0)=0\).
For fixed \(\rho>0\), define
\[
 R(t)=2\phi(t)-\phi(2t),\qquad
 L_\rho(x)=\sum_{\ell\in\mathbb Z}\log^+\frac{\rho}{|x-2\pi\ell|},\qquad
 K(\rho)=\frac1{2\pi}\int_{-\pi}^{\pi}L_\rho(R(t))\,dt .
\]
Here \(\log^+u=\max(\log u,0)\), and \(L_\rho\) takes the extended value \(+\infty\) at multiples of \(2\pi\).
The singularities in this integral are integrable.
Then
\[
 \left|\prod_i P_n(z_i^2)\right|=2^d(n-7)^2,                                        \tag{1}
\]
\[
 \lim_{h\to\infty}\frac1d\sum_{i,j}\log^+\frac{\rho}{d\,\delta(z_i^2,z_j)}
     =K(\rho),                                                                         \tag{2}
\]
and
\[
 \lim_{h\to\infty}J_2(P_n;\rho/d)
     =\log2-3\log\theta-\rho/\pi+K(\rho).                                              \tag{3}
\]
For every \(\rho>0\), \(K(\rho)>0\), and as \(\rho\downarrow0\),
\[
 K(\rho)=\frac{3}{\pi\,180^{1/3}}\rho^{1/3}+O(\rho^{1/2}).                            \tag{4}
\]
At the specific cutoff \(s=1/d\) the limit satisfies the strict margin
\[
 \lim_{h\to\infty}J_2(P_n;1/d)
       \le \log2-\frac1\pi-\frac{\log2}{9\pi}.                                        \tag{5}
\]
The two limits in (3) and (4) are successive, with \(\rho\) fixed first in (3).

<a id="family"></a>
## The original irreducible polynomial

The [negative-completion argument](Yin_C_G0345_v131.md#minus) gives the unique exterior Salem root of \(F_n\) in \((1,\theta)\) for \(n\ge8\), its reciprocal as the unique interior root, \(F_n'(1)=7-n\), and the increasing limit \(\beta_n\to\theta\).
The [conductor calculation](Yin_C_G0345_v131.md#torsion) proves irreducibility of the quotient for even \(n\ge8\) when \(n\) avoids \(1,2,4,6\) modulo \(3,5,12,30\), respectively.
Every \(n=60h+8\) meets these four conditions.
The [path realization](Yin_C_G0904_v122.md#examples) uses the same progression for \(h\ge1\), and the negative-completion calculation separately identifies the \(h=0\) quotient as the degree-ten Lehmer polynomial.
Division by \(X-1\) removes a simple root for every such \(n\).
There is no root at \(-1\), since \(f(-1)=-1\), \(g(-1)=1\) and \(n\) is even.
All roots of \(P_n\) are simple by irreducibility in characteristic zero.
Exactly \(d-2=n\) of them lie on the unit circle.

<a id="signed-resultant"></a>
## Exact evaluation at the squares

The first identity in the [conductor calculation](Yin_C_G0345_v131.md#torsion) gives, with the sign for the indicated order,
\[
  g(X)^2f(X^2)-f(X)^2g(X^2)
      =2(X-1)^3(X+1)\Phi_3(X)^2\Phi_5(X).                                            \tag{6}
\]
If \(\alpha\) is a root of \(P_n\), then \(\alpha\ne\pm1\) and \(f(\alpha)\ne0\).
Indeed a common zero of \(f,g\) would satisfy \(g(a)=-a(a+1)=0\), whereas neither \(0\) nor \(-1\) is a zero of \(f\).
Substitute \(\alpha^n=g(\alpha)/f(\alpha)\) into \(P_n(\alpha^2)\) and cancel \(\alpha^2-1\) in (6) to obtain
\[
     P_n(\alpha^2)
       =\frac{2(\alpha-1)^2\Phi_3(\alpha)^2\Phi_5(\alpha)}{f(\alpha)^2}.              \tag{7}
\]
We evaluate each absolute norm in (7).
First, \(P_n(1)=F_n'(1)=7-n\).
At a zero \(a\) of \(f\), \(P_n(a)=-g(a)/(a-1)=a(a+1)/(a-1)\).
Each of \(\prod a,\ \prod(a+1),\ \prod(a-1)\), over the three roots of \(f\), has absolute value one by evaluating \(f\) at \(0,-1,1\).
Thus \(|\operatorname{Res}(P_n,f)|=1\) by interchange of monic resultants in absolute value.
At a primitive cube root \(\zeta\), \(n\equiv2\bmod 3\) gives \(P_n(\zeta)=\zeta+1\), whose norm has absolute value one.
At a primitive fifth root \(\zeta\), \(n\equiv3\bmod5\) gives
\[
    P_n(\zeta)=\frac{\zeta(\zeta^2+2\zeta+2)}{\zeta-1}.
\]
For either root \(r\) of \(X^2+2X+2\), direct reduction yields \(\Phi_5(r)=r-1\).
Consequently \(\prod_{\zeta}(\zeta^2+2\zeta+2)=\prod_r(r-1)=5\), and \(\prod_\zeta(\zeta-1)=\Phi_5(1)=5\).
This gives \(|\operatorname{Res}(P_n,\Phi_5)|=1\).
Taking the product of (7) proves (1), including \(n=8\), where the remaining factor \((n-7)^2\) equals one.

<a id="phase-grid"></a>
## The argument and the index of a circle root

On the unit circle \(|g|=|f|>0\).
The cubic \(f\) has two zeros inside the disk and one outside it, and \(g\) has one inside and two outside.
The argument principle gives winding number \(-1\) for \(g/f\).
Thus \(\phi(t+2\pi)=\phi(t)-2\pi\), \(\phi'\) is bounded, \(R\) is periodic, and \(\phi(-t)=-\phi(t)\) by real coefficients and \(\phi(0)=0\).
Set \(V_n(t)=nt-\phi(t)\).
Then \(V_n(t+2\pi)=V_n(t)+2\pi(n+1)\) and \(V_n'(t)=n+O(1)\) uniformly.
For sufficiently large \(n\), \(V_n\) is strictly increasing and the circle roots of \(F_n\) are \(e^{it_j}\), where
\[
    V_n(t_j)=2\pi j,\quad t_0=0,\quad
    t_{j+n+1}=t_j+2\pi,\quad j\in\mathbb Z.
\]
There are \(n+1\) angle indices modulo \(n+1\), including the root \(1\) of \(F_n\).
Deleting index zero gives exactly the \(n\) circle roots of \(P_n\).
These angle and counting arguments require only sufficiently large delays, while (1) and the polynomial identification hold from \(n=8\).
The angle spacing is \(2\pi/(n+O(1))\), and the count in a fixed arc \([a,b]\) of length at most \(2\pi\) differs from \(n(b-a)/(2\pi)\) by \(O(1)\), by subtraction of the two values of \(V_n\).

For any retained source index \(j\), one has the exact equality
\[
    V_n(2t_j)=4\pi j+R(t_j).                                                          \tag{8}
\]
Every target whose angle is within \(O_\rho(1/n)\) of \(2t_j\) has, on the corresponding lift to \(\mathbb R\), the unique index \(2j+\ell\) for some \(|2\pi\ell-R(t_j)|=O_\rho(1)\).
The number of such integers \(\ell\) is uniformly bounded, and for large \(n\) they give distinct residues modulo \(n+1\).
Choose the fixed bound in this description large enough to include all targets with chord less than \(\rho/d\), as well as every \(\ell\) with \(|2\pi\ell-R(t_j)|<\rho\).
Conversely, each index within this fixed bound gives \(|t_{2j+\ell}-2t_j|=O_\rho(1/n)\) by (8) and the lower bound on \(V'_n\).
The mean value theorem, \(d=n+2\), and the ratio of a small chord to its angle now give
\[
    d\,|e^{it_{2j+\ell}}-e^{2it_j}|
          =\bigl(1+O_\rho(n^{-1})\bigr)|2\pi\ell-R(t_j)|.                            \tag{9}
\]
This is a relative bound even when the phase difference is small.
On the circle the chord in (9) equals the normalized distance \(\delta\).
The numbers within the logarithms are nonzero for retained sources and retained targets by (1).
They are also nonzero at the extra target \(1\), since the retained sources are different from \(1,-1\).
Multiplicative perturbation by \(1+O_\rho(n^{-1})\) changes a positive logarithmic part by \(O_\rho(n^{-1})\), uniformly in its argument.

Adding the target \(1\) temporarily affects only \(O_\rho(1)\) retained sources, lying within \(O_\rho(1/n)\) of angle \(0\) or \(\pi\) modulo \(2\pi\).
Each retained source lies at angular distance at least \(c/n\) from \(0\) by the spacing and deletion of \(t_0\).
At \(\pi\) the value \(e^{iV_n(\pi)}=-1\) follows from \(n\) even and \(g(-1)/f(-1)=-1\), so the mean value theorem gives the same lower bound there.
Thus each extra term is \(O_\rho(1)\), and deleting the added target changes the sum divided by \(d\) by \(O_\rho(1/d)\).
Pairs involving the two real roots eventually contribute zero.
For a pair consisting of a circle root and a real root, their moduli, after the prescribed squaring, stay a fixed positive distance apart because \(\beta_n\to\theta>1\).
For a pair of real roots, the limiting squared moduli \(\theta^{\pm2}\) are distinct from both \(\theta^{\pm1}\), and all normalizing factors stay bounded.
Consequently (9) yields
\[
  \frac1d\sum_{i,j}\log^+\frac{\rho}{d\,\delta(z_i^2,z_j)}
      =\frac1d\sum_{t_j\ {\rm retained}}L_\rho(R(t_j))+o(1).                         \tag{10}
\]

<a id="singular-sampling"></a>
## The singularities and the limit of the sums

With \(z=e^{it}\), (6) gives
\[
    U(t):=e^{iR(t)}-1
      =\frac{2(z-1)^3(z+1)\Phi_3(z)^2\Phi_5(z)}
              {f(z)^2g(z^2)}.                                                         \tag{11}
\]
The denominator has no unit-circle zero.
The angular zeros form a fixed finite set \(T\), corresponding to \(1,-1\), the primitive third roots, and the primitive fifth roots, with orders \(3,1,2,1\), respectively.
Near each of these angles, the distance of \(R(t)\) to \(2\pi\mathbb Z\) vanishes to that order, since \(|e^{ix}-1|=2|\sin(x/2)|\).
It follows that \(L_\rho(R(t))\) is continuous away from \(T\) and bounded above near \(T\) by \(C_\rho+3|\log\operatorname{dist}(t,T)|\), where the distance is circular.

For each \(t_*\in T\) other than zero, \(V_n(t_*)\) modulo \(2\pi\) is fixed along \(n\equiv8\bmod60\), since the corresponding root orders divide \(60\).
This fixed residue is nonzero, since none of those roots is a root of \(F_8=(X-1)P_8\).
The bound \(V_n'=n+O(1)\) therefore gives circular distance at least \(c/n\) from \(t_*\) to every retained \(t_j\).
At zero the same bound follows from the deleted index and the grid spacing.
The number of retained points in an arc of radius \(u\) is \(O(nu+1)\), uniformly in its center and in \(0<u<1\).
For \(0<\epsilon<1/2\), integrating this count with \(du/u\) from \(c/n\) to \(\epsilon\) and including the boundary term at \(\epsilon\) gives
\[
 \frac1d\sum_{\operatorname{dist}(t_j,T)<\epsilon}
       |\log\operatorname{dist}(t_j,T)|
  \ \ll\ \epsilon(1+|\log\epsilon|)+\frac{\log n}{n}
\]
for fixed \(\epsilon\) and sufficiently large \(n\), the sum being over retained indices.
The analogous normalized Lebesgue integral near \(T\) is \(O(\epsilon(1+|\log\epsilon|))\).
Off these arcs the count in fixed intervals gives convergence of the Riemann sums to normalized Lebesgue integration.
Letting \(\epsilon\downarrow0\) now proves (2) from (10).

The exact [count identity](Yin_C_G0905_v1.md#certificate) at \(s=\rho/d\) gives
\[
  J_2(P_n;\rho/d)=\frac{\log|D_2(P_n)|}{d}-3\log\beta_n
         -B_d(\rho/d)+\frac1d\sum_{i,j}\log^+\frac{\rho}{d\,\delta(z_i^2,z_j)} ,
\]
where \(D_2(P_n)=\prod_iP_n(z_i^2)\) and \(B_d(\rho/d)=\rho/\pi+O_\rho(d^{-2})\).
Equations (1) and (2) prove (3).

<a id="cubic"></a>
## The contribution from the cubic zero

For \(0<\rho<\pi\), only the nearest multiple of \(2\pi\) can contribute to \(L_\rho\).
For small \(\rho\) the integrand is supported in disjoint short arcs about \(T\).
At an angular zero \(t_*\) of order \(r\), write \(x=t-t_*\) and \(R(t)-R(t_*)=a x^r(1+O(x))\) with \(a\ne0\).
The supporting arc is contained in \(|x|\le C\rho^{1/r}\).
On this arc replacing its integrand by \(\log^+(\rho/(|a||x|^r))\) has integral error \(O(\rho^{2/r})\), since the logarithm of the ratio is \(O(|x|)\) and taking the positive part is Lipschitz.
The same arc can be chosen to contain the support of the comparison integrand.
The two-sided model integral is \(2r(\rho/|a|)^{1/r}\), using \(\int_0^1-\log v\,dv=1\).
Normalized by \(2\pi\), this gives \(r(\rho/|a|)^{1/r}/\pi\) to leading order.

At \(t=0\), \(f(1)=g(1)=-1\), and \(\Phi_3(1)=3,\ \Phi_5(1)=5\).
Using (11) and \(z-1=it+O(t^2)\), one obtains \(U(t)=180it^3+O(t^4)\).
As \(R(0)=0\) and \(R\) is odd, this yields \(R(t)=180t^3+O(t^5)\).
All other zero orders are at most two, so their total contribution is \(O(\rho^{1/2})\), proving (4).
For every fixed \(\rho>0\), a punctured interval at zero has \(0<|R(t)|<\rho\), so \(K(\rho)>0\).

<a id="unit-cutoff"></a>
## The strict margin at \(\rho=1\)

Denote normalized circle integration by \(\langle\cdot\rangle\), and write \(\log^-v=\max(0,-\log v)\).
Taking logarithms in (11) and using the [circle mean of a polynomial logarithm](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) gives
\[
        \langle\log|U|\rangle=\log2-3\log\theta .
\]
Indeed the numerator factors after the constant \(2\) are cyclotomic, \(\langle\log|f|\rangle=\log\theta\), and \(|g(z^2)|=|f(z^2)|\) has the same logarithmic mean.
All logarithmic singularities at the numerator zeros are integrable.
The distance from \(R(t)\) to \(2\pi\mathbb Z\) is at least the chord \(|U(t)|\), so \(L_1(R(t))\le\log^-|U(t)|\) almost everywhere.

We have \(|U|\le2\) everywhere.
On \(|t|\le1/9\), \(|f(z)+1|=|z(z-1)(z+1)|\le2|t|\) and \(|f(z^2)+1|\le4|t|\).
In (11) the numerator is at most \(180|t|^3\), by the coefficient lengths of \(\Phi_3,\Phi_5\), the estimate \(|z+1|\le2\), and \(|z-1|\le|t|\).
Thus
\[
    |U(t)|\le\frac{180|t|^3}{(1-2|t|)^2(1-4|t|)}
            \le\frac{180}{245}<1
          \qquad(|t|\le1/9).
\]
The normalized length of this interval is \(1/(9\pi)\), giving \(\langle\log^+|U|\rangle\le(1-1/(9\pi))\log2\).
Since \(\log^-|U|=\log^+|U|-\log|U|\) away from its zeros, we obtain \(K(1)\le3\log\theta-\log2/(9\pi)\).
Substitution in (3) proves (5).
In particular, the one-sided count inequality at this cutoff certifies a limiting logarithmic measure at least \(\log2/(27\pi)\) on this family.
Its actual limiting logarithmic measure is \(\log\theta>0\).
Determining the same count integral on hypothetical irreducible units with logarithmic measure tending to zero remains open.

## Inputs and attribution

The [negative completion](Yin_C_G0345_v131.md#minus) and its [conductor test and doubled eliminant](Yin_C_G0345_v131.md#torsion) supply the arithmetic family, its limiting root, the simple root at one, and (6).
The [existing use of the progression](Yin_C_G0904_v122.md#examples) identifies the full irreducible polynomial for \(h\ge1\).
The [cutoff identity and Haar normalization](Yin_C_G0905_v1.md#certificate) supply the definition of \(J_2\), its exact relation to \(D_2\) and the omitted distances, and the asymptotic for \(B_d(\rho/d)\).
The [circle integral form of Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) is used at (11).
The [positive-completion mixed resultant](Yin_C_G0409_v1.md#retained-plastic-resultant-argument) concerns the other sign on a different progression.
The delegated derivation for Yin on 2026-12-10 gives the negative-family norm evaluation, the grid limit and its singularity estimates, and the explicit cutoff margin.

## Assessment history

### Decision primitive-profile

| Field | Value |
| --- | --- |
| date | 2026-12-10T08:17 |
| status | proved |
| reason | The phase grid, exact resultant, singular Riemann sums and explicit margin at inverse degree hold on the stated primitive Salem family. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [statement](#statement) | Exact hypotheses and conclusion. |
| argument | [family](#family) | Derivation at this section. |
| argument | [signed resultant](#signed-resultant) | Derivation at this section. |
| argument | [phase grid](#phase-grid) | Derivation at this section. |
| argument | [singular sampling](#singular-sampling) | Derivation at this section. |
| argument | [cubic](#cubic) | Derivation at this section. |
| argument | [unit cutoff](#unit-cutoff) | Derivation at this section. |
| dependency | [Signed cutoff identity](Yin_C_G0905_v1.md#certificate) | Signed cutoff identity. |
| dependency | [Salem root and reciprocal factors](Yin_C_G0345_v131.md#minus) | Salem root and reciprocal factors. |
| dependency | [Conductor exclusion and elimination](Yin_C_G0345_v131.md#torsion) | Conductor exclusion and elimination. |
| dependency | [The arithmetic progression of whole irreducible examples](Yin_C_G0904_v122.md#examples) | The arithmetic progression of whole irreducible examples. |
| review | [Independent examination](../audits/reviews/Yin_R_G1123_v1.md#finding) | The fixed statements and arguments at the stated scope. |

## Current assessment

[Selected decision](#decision-primitive-profile)
