---
author: Yin
---

# Integral kernels for a single nonzero trace

<a id="origin"></a>
## Integer coefficients with repetitions

A research delegate for Sheng Yin examined the [single trace construction](Yin_C_G0949_v2.md#equivalence) in working draft D44 on 28 December 2026 UTC under [S37](../strategies/Yin_S_G0037.md#mechanisms) and [Yin's participation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) in the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
I suggested using positive rational weights on complete cyclotomic trace orbits.
In this account I use the reciprocal expansion to describe those orbits.
Allowing repetitions and unrestricted degree, the integral kernel realizes every Salem trace polynomial.
For exterior trace \(2+e\) the optimal order of \(t^2\) as \(e\downarrow0\) is \(\sqrt e/\log\log(1/e)\), so the linear scale in the [rational construction](Yin_C_G0949_v2.md#rational) is lost.
The argument takes the Salem polynomial as input and supplies no sequence tending to one.

<a id="criterion"></a>
## The cost of the exterior root

Let \(K\) be monic irreducible in \(\mathbb Z[T]\) of degree \(h\ge2\) with roots \(y=2+e>2\) and \(y_i=2\cos\theta_i\), \(0<\theta_i<\pi\), \(1\le i<h\).
For a monic \(B\in\mathbb Z[T]\) of degree \(g\ge1\) with roots \(b_j\in[-2+2a,2-2a]\), take \(0<a<1\), \(N>0\) and set
\[
 q=aN,\qquad H=B-\frac{q}{g}B',\qquad F_B(T)=\frac{B'(T)}{gB(T)} .
\]
We seek \(K\mid H\).
Since \(B(y)\ne0\), irreducibility makes \(B\) coprime to \(K\).
Hence divisibility is equivalent to
\[
        F_B(y_i)=F_B(y)=1/q\qquad(1\le i<h).                         \tag{1}
\]
All embeddings of \(F_B(y)\in\mathbb Q(y)\) then agree, so \(q\) is rational even if the parameters were initially real.
Also \(q\ge e+2a\) by averaging \(1/(y-b_j)\), whence \(N>2\) and \(t^2=2q-4a\) in [C949 v2](Yin_C_G0949_v2.md#equivalence).

For \(n\ge3\) define the monic \(A_n\) by the roots \(2\cos(2\pi j/n)\) with \(j\) running over reduced residues modulo \(n\) up to sign.
These \(\varphi(n)/2\) roots are distinct since two nonzero complex numbers with the same trace are equal or reciprocal.
The lift \(A_n^\sharp\) is the cyclotomic polynomial \(\Phi_n\), and \(A_n\) is integral by expanding the reciprocal Laurent polynomial \(Z^{-\varphi(n)/2}\Phi_n(Z)\) in \(Z^k+Z^{-k}\) and the constant term.
Indeed \(Z^k+Z^{-k}\) is an integral polynomial in the trace by the two-term recurrence, and integrality of \(\Phi_n\) follows inductively by monic division of \(Z^n-1\) by the factors for proper divisors.
The lift \(Z^g B(Z+Z^{-1})\) is monic integral with constant term one and all roots on the unit circle.
By [Kronecker's theorem with multiplicities](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), \(B\) is a product of the \(A_n\), allowing repetitions and excluding the endpoint orders one and two.
Thus \(F_B\) is a convex combination of the \(F_{A_n}\) with weights proportional to degree times multiplicity.
Put
\[
         M(y)=\sup_{n\ge3}F_{A_n}(y),\qquad 0<M(y)\le1/e .
\]
We will show that for every such \(K\),
\[
 \inf_{\substack{K\mid H,\ B\ {\rm integral}\\ a\in\mathbb Q,\ N\in\mathbb Z}} q
       =\frac{1}{M(y)}.                                               \tag{2}
\]
The lower bound holds for all real admissible parameters.
In the reverse direction we may require strict endpoint inequalities and take \(N\) arbitrarily large.

This asks only for an integral factor of a rational output.
The [integral interlacing certificate](Yin_C_G0904_v209.md#statement) concerns an integral numerator with strict interlacing after cyclotomic padding.
The [sign cone computation](Yin_C_G0904_v208.md#calculation) varies the numerator on the original Salem roots.
Here the variable weights are multiplicities at complete torsion orbits, and no integrality of \(H\) or [complete norm](../strategies/Yin_S_G0031.md#comparison) is required.

<a id="realization"></a>
## Correcting all embeddings with arbitrarily little mass

For any such kernel \(A\) with roots in \((-2,2)\), set
\[
       D(A)=\big(F_A(y_i)-F_A(y)\big)_{1\le i<h}\in\mathbb R^{h-1}.
\]
Define \(U_0=1,\ U_1=T,\ U_{j+1}=TU_j-U_{j-1}\) for \(j\ge1\).
For \(m\ge2\), \(U_{m-1}\) is monic integral and \(U_{m-1}(2\cos\theta)=\sin(m\theta)/\sin\theta\).
Its roots are \(2\cos(j\pi/m)\), \(1\le j<m\), hence comprise complete trace orbits with the endpoints removed.
Write \(y=2\cosh r\) with \(r>0\).
Logarithmic differentiation of the sine identity and its hyperbolic version gives
\[
 F_{U_{m-1}}(y_i)=\frac{\cot\theta_i-m\cot(m\theta_i)}{2(m-1)\sin\theta_i},
 \qquad
 F_{U_{m-1}}(y)=\frac{m\coth(mr)-\coth r}{2(m-1)\sinh r}
                \longrightarrow \frac1{2\sinh r}.
\]
The lift of \(K\) is the minimal polynomial of a Salem number by the [quadratic extension argument](Yin_C_G0949_v2.md#equivalence).
Apply [joint phase density in C417 v3](Yin_C_G0417_v3.md#salem-joint-phase-density) with power two to the representatives \(\exp(i\theta_i)\).
The proof uses only the Salem signature and \(\exp r>1\), with [classical attribution in Dub23](../audits/literature/Dub23/Yin_U001.md#dub23-u001).
Thus \((m\theta_i\bmod\pi)_i\) approaches every point of \((0,\pi)^{h-1}\) along arbitrarily large indices.
Since cotangent maps \((0,\pi)\) onto \(\mathbb R\), the vectors \(D(U_{m-1})\) are dense in \(\mathbb R^{h-1}\).
This density is used for each fixed input with no uniform bound on the indices.

Fix any orbit \(A_n\) and any rational \(0<\epsilon<1\).
Choose \(h\) of the \(U_{m-1}\), denoted by \(V_1,\ldots,V_h\), whose vectors form a simplex containing
\[
                         -\frac{1-\epsilon}{\epsilon}D(A_n)
\]
in its interior.
Indeed the translates by this point of the coordinate vectors and the negative of their sum have that property, which persists under small perturbations by continuity of the inverse matrix of affine coordinates.
There are therefore unique positive real \(\lambda_j\) with
\[
   \sum_{j=1}^h\lambda_j=\epsilon,\qquad
   (1-\epsilon)D(A_n)+\sum_{j=1}^h\lambda_j D(V_j)=0 .               \tag{3}
\]
In fact all these weights are rational.
Expand \(F_A(y)=\sum_{k=0}^{h-1} c_k(A)y^k\) with rational coefficients and write \(c(A)=(c_k(A))_{1\le k<h}\).
Then \(D(A)=Wc(A)\) for the same real matrix \(W_{ik}=y_i^k-y^k\).
This matrix is invertible since a polynomial of degree less than \(h\) taking the same value at all \(h\) roots is constant.
Applying \(W^{-1}\) to the vector equation in (3) gives a rational linear system with a unique solution.

For the list \(A_n,V_1,\ldots,V_h\) and weights \(1-\epsilon,\lambda_1,\ldots,\lambda_h\), take a positive integer \(g\) clearing the denominators of each weight divided by its polynomial degree.
Raise each polynomial to the resulting integral multiplicity and let \(B\) be the product.
Its degree is \(g\) and \(F_B\) is the corresponding weighted sum, even for overlapping factors.
Thus (3) gives (1) with \(q=1/F_B(y)\in\mathbb Q_{>0}\), and
\[
                 \frac1{M(y)}\le q\le\frac1{(1-\epsilon)F_{A_n}(y)} .
\]
After forming \(B\), put \(\delta_B=\min_j(2-|b_j|)>0\).
Every integer \(N>\max\{2,2q/\delta_B\}\) gives a rational \(a=q/N\) in \((0,1)\) with \(2a<\delta_B\).
The same \(q\) still gives \(K\mid H\), now with all the required parameters simultaneously.
Taking \(F_{A_n}(y)\) arbitrarily close to \(M(y)\) and \(\epsilon\) arbitrarily small proves (2).

<a id="cost"></a>
## The largest orbit average near two

Write \(X=e^{-1/2}\).
For \(X\) sufficiently large we have
\[
                        M(2+e)\asymp X\log\log X .                  \tag{4}
\]
Let \(f(u)=(e+4\sin^2(\pi u))^{-1}\) on \(0\le u\le1/2\).
It decreases and \(f(u)\le(e+16u^2)^{-1}\), so \(\int_0^{1/2}f(u)\,du\ll X\).
For \(3\le n\le X^2\), dropping the coprimality restriction gives
\[
 F_{A_n}(y)
   =\frac{2}{\varphi(n)}
       \sum_{\substack{1\le j\le n/2\\(j,n)=1}} f(j/n)
   \le \frac{2n}{\varphi(n)}\int_0^{1/2} f(u)\,du
   \ll X\log\log X .
\]
Indeed \(n/\varphi(n)\ll\log\log(3n)\) by the [prime product estimate in C917 v88](Yin_C_G0917_v88.md#harmonic), using the primes through \(\max(3,\log n)\) and a bounded extra product.
There are at most \(\log n/\log 2\) further prime divisors, each contributing \(O(1/\log n)\) to the logarithm.
This uses the modulus-one case of [Williams, Theorem 1](../audits/literature/Wil74/Yin_U001.md#prime-product) at the inspected statement level.

For \(n>X^2\), inclusion and exclusion give
\[
       \#\{1\le j\le nu:(j,n)=1\}=\varphi(n)u+O(2^{\omega(n)})
          \qquad(0\le u\le1/2),
\]
where \(\omega(n)\) counts distinct prime factors.
Partial summation against decreasing \(f\) gives
\[
 F_{A_n}(y)=2\int_0^{1/2}f(u)\,du+
                  O\left(\frac{2^{\omega(n)}}{\varphi(n)}X^2\right)\ll X .
\]
Indeed \(2^{\omega(n)}\sqrt n/\varphi(n)\) is bounded since its factor at \(p^k\) is at most \(2\sqrt p/(p-1)\), below one for \(p\ge7\).

For the lower bound take \(z=\sqrt{\log X}\), \(P=\prod_{p\le z}p\) over primes and \(n=P\lceil X/P\rceil\).
Since \(P\le z^z=o(X)\), we have \(X\le n\le2X\) for large \(X\).
The Euler product gives
\[
      n/\varphi(n)\ge\prod_{p\le z}(1-1/p)^{-1}
            \ge\sum_{j\le z}1/j\gg\log\log X .
\]
The term \(j=1\) has \(f(1/n)\ge X^2/(1+4\pi^2)\), so it alone proves the lower bound in (4).

<a id="scale"></a>
## The endpoint restriction and the equivalence

For every sequence of these \(K\) with \(e\downarrow0\), the degree \(h\) tends to infinity since bounded roots and bounded degree allow only finitely many monic integral polynomials.
Any realization then has \(a\to0\).
Indeed \(F_B\) has one simple pole at each distinct root of \(B\), and clearing these poles in (1) gives a polynomial of degree equal to their number with all \(h\) roots of \(K\).
If \(a\) were bounded below, the largest root \(2\cos(2\pi/n)\le2-2a\) of every contributing \(A_n\) would bound all orders \(n\), leaving only finitely many distinct poles.

For \(2-b_j\ge2a\) we have \(1/(y-b_j)\le2/(2+2a-b_j)\).
Consequently \(2a/q\le4aM(2+2a)=o(1)\) by (4).
Thus \(t^2=(2+o(1))q\) uniformly as \(e\downarrow0\), even allowing real parameters.
Equations (2) and (4) yield
\[
        \inf t^2=\frac{2+o(1)}{M(2+e)}
                    \asymp\frac{\sqrt e}{\log\log(1/e)} .
\]
This holds both for real parameters and for rational \(a\) and integral \(N\).
In particular \(t^2/e\to\infty\) along any such sequence.

Given Salem numbers tending to one, take the minimal polynomials of their traces and use the explicit orbit in the lower bound of (4), \(\epsilon=1/2\) in (3) and the indicated integer \(N\) after clearing denominators.
Then \(g\ge h\to\infty\), \(a\to0\) and \(t\to0\).
Conversely [C949 v2](Yin_C_G0949_v2.md#equivalence) already gives Salem numbers tending to one from any successful sequence.
Thus the integral kernel preserves the equivalence when arbitrary multiplicities and degrees are available.
The proof gives no bound on \(g/h\) and no realization with all roots of \(B\) simple.

## Assessment history

### Decision integral-kernel

| Field | Value |
| --- | --- |
| date | 2026-12-28T05:13 |
| status | proved |
| reason | I accept the integral realization for any prescribed Salem trace polynomial, the exact infimum over the kernel and the asymptotic cost. The construction permits repeated roots and takes the trace polynomial as input. It supplies neither a uniform degree ratio nor a shrinking sequence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Cost](#criterion) | Exact infimum (2) with the two parameter classes and unrestricted multiplicities. |
| argument | [Cost](#criterion) | Rationality, cyclotomic decomposition and the lower bound. |
| argument | [Realization](#realization) | Simultaneous phase approximation, a rational simplex system and integral multiplicities. |
| statement | [Orbit maximum](#cost) | Order of growth in (4). |
| argument | [Orbit maximum](#cost) | Reduced residue sums and an orbit containing all small prime divisors. |
| statement | [Scale](#scale) | The asymptotic infimum and the equivalence with a shrinking Salem sequence. |
| argument | [Scale](#scale) | Pole count, uniform endpoint estimate and both directions for sequences. |
| dependency | [C949 v2](Yin_C_G0949_v2.md#equivalence) | Single trace equation, scale and Salem lift. |
| dependency | [Smy08 U001](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Kronecker characterization allowing repeated factors. |
| dependency | [C417 v3](Yin_C_G0417_v3.md#salem-joint-phase-density) | Joint density for the squares of the unit conjugates using the Salem signature alone. |
| dependency | [C917 v88](Yin_C_G0917_v88.md#harmonic) | Prime product estimate. |
| dependency | [Wil74 U001](../audits/literature/Wil74/Yin_U001.md#prime-product) | Theorem 1 for modulus one at statement scope. |
| support | [Dub23 U001](../audits/literature/Dub23/Yin_U001.md#dub23-u001) | Classical attribution of the joint independence. |
| support | [C949 v2](Yin_C_G0949_v2.md#rational) | Smaller scale with rational coefficients and simple roots. |
| support | [C904 v209](Yin_C_G0904_v209.md#statement) | Comparison with integral interlacing. |
| support | [C904 v208](Yin_C_G0904_v208.md#calculation) | Comparison with the sign cone. |
| review | [R2431](../audits/reviews/Yin_R_G2431_v1.md#finding) | Independent review of the entire argument, including the source limits and the comparisons. |

## Current assessment

[Selected decision](#decision-integral-kernel)
