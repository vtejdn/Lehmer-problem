---
author: Yin
---

# Many biased characters on one new power of two for ordered quadratic sums

<a id="origin"></a>
## Locating the failure of uniform lifting

I developed this argument on 30 December 2026 UTC for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The ordered statistic of [C1001 v1](Yin_C_G1001_v1.md#statement) gives a compulsory cumulative excess of the probabilities of congruences over a range of powers of two.
I ask which characters must contribute, and how the discriminant enters the range.
The signs remaining at the zero positions of the difference word give a product of cosines.
Averaging this signed product over the returns gives a nonnegative number for each frequency.
We use this positivity twice, first to locate many frequencies in a small region of the dual space and then to pass to a single modulus at which they are new.

<a id="statement"></a>
## A range of moduli and simultaneous bounds on the characters

Take any sequence of monic irreducible reciprocal polynomials
\(P(X)=\sum_{k=0}^d p_kX^k\in\mathbb Z[X]\) with \(p_0=1\), even degrees \(d=2g\to\infty\) and \(0<\mu=m(P)\to0\).
Use natural logarithms and the total logarithmic Mahler measure, including the logarithm of the modulus of the leading coefficient, as in [C1001 v1](Yin_C_G1001_v1.md#statement).
Put \(n=d^2\), let \(\Omega\) be the root set of \(P\) and choose \(\alpha\in\Omega\).
Write
\[
 t=\alpha+\alpha^{-1},\qquad \delta=\alpha-\alpha^{-1},
 \qquad P(X)=X^g S(X+X^{-1})
\]
with \(S\) monic of degree \(g\).
For a monic polynomial \(F\) with distinct roots use
\(|\operatorname{disc} F|=\prod_{F(z)=0}|F'(z)|\).
Put
\[
 \Delta=|\operatorname{disc} P|^{1/d},\qquad
 D=\big(|\operatorname{disc}P|\cdot|P(1)P(-1)|\big)^{1/(2d)}.
\]

For independent uniform sign words \(x,y\) of length \(n\), indexed from zero, let
\[
 \mathcal E=\{x(\alpha)=y(\alpha)\},\qquad
 R(x)=\sum_{0\le j<i<n}x_jx_i\alpha^{i-j},\qquad
 Z=(R(x)-R(y))/4 .
\]
Regard each word as a polynomial with the displayed index convention.
All expectations and probabilities in the rest of the statement are conditional on \(\mathcal E\).
Let \(W=(x-y)/2,\ U=(x+y)/2,\ J=\{j:W_j=0\}\).
Use \(q_i=[X^i](W/P)\), extended by zero off the support, and the columns \(v_j\) of the matrix
\[
 V_{hj}=
 \begin{cases}
 q_{j-h}+q_{j-d+h}, &1\le h<g,\\
 q_{j-g}, &h=g
 \end{cases}
 \quad (j\in J).
\]
Write \(U_J=(U_j)_{j\in J}\) as a column, and set
\[
 \rho_m=\Pr(VU_J\equiv0\bmod 2m),\qquad
 \rho_\infty=\Pr(VU_J=0).
\]
For \(\beta\in\Omega\) put \(r_\beta=\min(|\beta|,|\beta|^{-1})\) and
\[
 T_\beta=\sum_{i\ne j}\Pr(i,j\in J)r_\beta^{2|i-j|},
 \qquad L=\left(\prod_{\beta\in\Omega}T_\beta\right)^{1/(2d)}.
\]
Use all ordered pairs of distinct indices in the sum.

For each \(m\ge1\) and \(a\in\mathbb Z^g\) let
\[
 \phi_m(a)=\mathbb E\prod_{j\in J}
              \cos(\pi a\cdot v_j/m),\qquad
 B_m(a)=\frac{1}{n}\sum_{j\in J}[a\cdot v_j]_m^2,
\]
where \([s]_m\) is a centered representative modulo \(m\), with either choice in a tie.
The cosine product depends only on
\[
          a\in\mathcal A_m=(\mathbb Z/m\mathbb Z)^{g-1}
                                       \times(\mathbb Z/2m\mathbb Z).
\]
We have
\[
 \boxed{\quad \phi_m(a)\ge0,\qquad
 2m^g\rho_m=\sum_{a\in\mathcal A_m}\phi_m(a).
 \quad}                                                               \tag{1}
\]
In particular \(m^g\rho_m\) is nondecreasing under divisibility of \(m\).
We also have
\[
 \boxed{\qquad
 \rho_\infty\ge
    \frac{1-o(1)}{2}
       \left(\sqrt{\frac{2}{\pi e}}\frac D L\right)^g .
 \qquad}                                                              \tag{2}
\]
Here and below the small quantities refer to \(d\to\infty\) in the indicated regime.

Let \(m\) be even.
Call a character new at \(m\) if its index in \(\mathcal A_m\) is outside the image of doubling from \(\mathcal A_{m/2}\).
Equivalently, at least one of the \(g\) coordinates is odd.
For all sufficiently large \(d\) there is a power of two \(m\) such that
\[
 \boxed{\quad
     \frac{L}{2\Delta}\le m<\frac{16L}{D},
 \quad
     \#\left\{a\in\mathcal A_m:
       \begin{array}{l}
        a\text{ is new at }m,\quad \phi_m(a)\ge e^{-g},\\
        \mathbb E B_m(a)\le 2gm^2/(\pi n)
       \end{array}\right\}
     \ \ge\ 2^g .
 \quad}                                                               \tag{3}
\]
The lower endpoint divided by \(\sqrt{n/g}\) tends to infinity.
The upper endpoint can be reduced by a large discriminant.
No separation or signature assumption on the roots is required.
The mean bound in (3) is for the same law of the returned difference word as the signed cosine product.

<a id="coordinates"></a>
## The lattice for the order and the parity of the central coordinate

The construction in [C1001 v1](Yin_C_G1001_v1.md#packing) gives \([\mathbb Q(t):\mathbb Q]=g\).
Since \(t\) is an algebraic integer, its monic minimal polynomial is integral.
The \(g\) distinct values \(t_i=\beta_i+\beta_i^{-1}\), using one \(\beta_i\) from each reciprocal pair, are all its roots.
Indeed equal traces give the same quadratic \(X^2-t_iX+1\), and no root of \(P\) is \(1\) or \(-1\) by irreducibility.
The minimal polynomial is therefore \(S\) as in the statement.
Put \(\delta_i=\beta_i-\beta_i^{-1}\).

Use the real space \(\mathcal V\) of vectors
\((\delta_i b_i)_{1\le i\le g}\) with \(b_i\) real when \(t_i\) is real and \(b_{i'}=\overline{b_i}\) when \(t_{i'}=\overline{t_i}\).
The inner product is \(\langle w,z\rangle=\Re\sum_i\overline{w_i}z_i\).
This space of dimension \(g\) is the space on which inversion acts by minus one, with one coordinate per reciprocal pair.
We identify its elements coming from the number field with their images at \(\beta_i\).
Use the lattice
\[
                        \Lambda=\delta\mathbb Z[t]\subset\mathcal V .
\]
For \(1\le h\le g\) let
\[
 e_h=\sum_{k=1}^{h}p_{d-h+k}(\alpha^k-\alpha^{-k}).
\]
Each \((\alpha^k-\alpha^{-k})/\delta\) is a monic integral polynomial in \(t\) of degree \(k-1\).
The initial polynomials are \(1,t\) and each subsequent one is \(t\) times the previous one minus its predecessor.
Since \(p_d=1\), the \(e_h\) form a basis of \(\Lambda\) over \(\mathbb Z\).

In [C1001 v1](Yin_C_G1001_v1.md#basis) put \(b_h=\sum_{k=h+1}^d p_k\alpha^{k-h}\) and write \(\iota\) for the inversion of \(\alpha\).
Then \(e_h=b_{d-h}-\iota b_{d-h}=b_h-\iota b_h\), using \(\iota b_h=-p_h-b_{d-h}\).
By (7)–(9) of that claim and its [parity calculation](Yin_C_G1001_v1.md#parity),
\[
 Z=\frac12\sum_{j\in J}U_j z_j,\qquad
 z_j=\sum_h V_{hj} e_h,\qquad
              (VU_J)_h\in2\mathbb Z\quad(1\le h<g).                 \tag{4}
\]
Indeed the two coefficients with indices \(h,d-h\) add when \(h<g\), and the index \(g\) occurs just once.
Consequently \(Z\) lies in the lattice \(\Lambda'=\Lambda+\mathbb Z e_g/2\), for which \([\Lambda':\Lambda]=2\).
This containment also holds when the central coefficient is always even.
The two return events are exactly \(Z\in m\Lambda\) and \(Z=0\).

For each \(a\in\mathbb Z^g\) let \(w\) be the unique element of \(\Lambda^*\) with
\(\langle w,e_h\rangle=a_h\), using the real inner product dual.
The characters of \(\Lambda'/m\Lambda\) are
\[
            Z\longmapsto \exp(2\pi\mathrm i\langle w,Z\rangle/m),
       \qquad w\in\Lambda^*/m(\Lambda')^* .
\]
Their indices are precisely \(\mathcal A_m\), since the last coordinate of an element of \((\Lambda')^*\) is even in the dual basis.
Given \(W\), the \(U_j\) on \(J\) are independent uniform signs.
Thus the conditional mean of a character given \(W\) is exactly the product defining \(\phi_m(a)\).
Changing a representative of the index preserves the product by (4).

Given the common endpoint \(x(\alpha)=y(\alpha)\) with its value fixed, the two words are independent and have identical conditional laws.
Choose one word on this fiber as a reference and subtract its \(R/4\) value from each \(R/4\).
The two resulting elements are in \(\Lambda'\) by (4), and \(Z\) is their difference.
The conditional mean of each character is the squared modulus of its mean on one of these elements.
Averaging over the common endpoint proves nonnegativity in (1).
Orthogonality on the finite quotient proves the equality in (1).
Multiplication of the index by any positive integer \(k\) embeds \(\mathcal A_m\) into \(\mathcal A_{km}\) with the same character values on \(\Lambda'\).
This gives monotonicity.

<a id="discriminant"></a>
## Covolume and separation in the dual space

The real volume of the parallelepiped on \(1,t,\ldots,t^{g-1}\) in the \(g\) trace embeddings is \(|\operatorname{disc}S|^{1/2}\).
Indeed the real Gram matrix is the complex Vandermonde matrix conjugate-transposed times itself, since conjugate rows occur in pairs for nonreal embeddings.
Multiplication by \(\delta_i\) on each row preserves the reality of this Gram matrix calculation because \(|\delta_i|^2=|t_i^2-4|\).
Consequently
\[
 \operatorname{vol}\Lambda
    = |\operatorname{disc}S|^{1/2}\prod_i|\delta_i|
    = D^g .                                                         \tag{5}
\]
Here \(\prod_i|\delta_i|^2=|S(2)S(-2)|=|P(1)P(-1)|\).
Differentiating \(P(X)=X^g S(X+X^{-1})\) at \(\beta_i,\beta_i^{-1}\) shows that the product of the two derivative moduli is \(|\delta_i|^2 |S'(t_i)|^2\).
This gives
\[
 |\operatorname{disc}P|=|P(1)P(-1)|\,|\operatorname{disc}S|^2,
\]
which proves the last equality of (5).

The dual lattice consists of
\[
       w_i=\overline{\frac{b(t_i)}{\delta_i S'(t_i)}},
                      \qquad b\in\mathbb Z[X],\quad \deg b<g          \tag{6}
\]
including \(b=0\).
These vectors lie in \(\mathcal V\), as is seen by dividing each coordinate by \(\delta_i\).
Pairing with \(\delta f(t)\) for \(f\in\mathbb Z[X]\) gives \(\sum_i b(t_i)f(t_i)/S'(t_i)\).
The sum is real and equals the coefficient of degree \(g-1\) in the remainder of \(bf\) upon division by \(S\), by interpolation at the \(t_i\).
It is integral.
On the monomials of degrees \(0,\ldots,g-1\) on both sides, the resulting matrix has zero entries for degree sums below \(g-1\) and ones for degree sums equal to \(g-1\).
Reversing one list gives a triangular matrix of determinant one, proving exhaustion of the dual.

If \(w\ne0\), the product of the \(b(t_i)\) is a nonzero rational integer by irreducibility and integrality.
Therefore
\[
       \prod_i|w_i|\ge |\operatorname{disc}P|^{-1/2},\qquad
       \|w\|\ge\sqrt g/\Delta.                                      \tag{7}
\]
Let \(K\) be the real positive operator on \(\mathcal V\) multiplying the \(i\)-th coordinate by \(T_{\beta_i}\).
These numbers agree on inverse and conjugate pairs.
Then \((\det K)^{1/(2g)}=L\), and the arithmetic and geometric mean inequality in (7) gives
\[
                   \|K^{1/2}w\|\ge\sqrt g\,L/\Delta
                            \quad(0\ne w\in\Lambda^*).               \tag{8}
\]

The Vandermonde determinant on all roots of \(P\) has absolute value at most
\(d^{d/2}\exp((d-1)\mu)\) by the product of the row lengths.
Also \(|P(1)P(-1)|\le 2^d e^{2\mu}\) from the product of \(1-\beta^2\).
Both the discriminant and the product at \(1,-1\) are nonzero integers.
Hence
\[
       1\le\Delta\le d e^{2\mu},\qquad
       \sqrt\Delta\le D\le\sqrt{2\Delta}\,e^{\mu/d}.
\]
By [C1001 v1, (12)–(13)](Yin_C_G1001_v1.md#radii),
\[
 L\gg n/\sqrt{1+2n\mu/d},\qquad
               (L/\Delta)/\sqrt{n/g}\longrightarrow\infty,           \tag{9}
\]
since \(n=d^2\) and \(\mu\to0\).

<a id="localization"></a>
## Positive Fourier mass on a small ellipsoid

Write \(C=\mathbb E(Z\otimes Z)\) for the second moment operator on the real space, so \(\langle w,Cw\rangle=\mathbb E\langle w,Z\rangle^2\).
Continue to condition on \(\mathcal E\).
The estimate [C1001 v1, (11)](Yin_C_G1001_v1.md#moment) gives
\[
           \operatorname{tr}(K^{-1}C)=
               \mathbb E\sum_i |Z(\beta_i)|^2/T_{\beta_i}\le g/4.    \tag{10}
\]
Take any positive definite real self-adjoint operator \(A\ge K\) in the sense of quadratic forms.
Put \(L_A=(\det A)^{1/(2g)}\), \(\lambda=\sqrt{2/\pi}\) and
\[
    \Phi(w/m)=\mathbb E\exp(2\pi\mathrm i\langle w,Z\rangle/m),
       \qquad
    H_m(w)=\exp\left(-\pi\|A^{1/2}w\|^2/(\lambda m)^2\right)
                    \quad(w\in\Lambda^*).
\]
Thus \(\Phi(w/m)=\phi_m(a)\in[0,1]\) for the index of \(w\).
Write \(\Theta=\sum_{w\in\Lambda^*}H_m(w)\).
By [Gaussian summation in C345 v917, (3)](Yin_C_G0345_v917.md#gaussian) with the linear change by \(A^{-1/2}\) in the original space,
\[
 \sum_{w\in\Lambda^*} H_m(w)\Phi(w/m)
    =\frac{(\lambda m)^gD^g}{\sqrt{\det A}}\,
      \mathbb E\sum_{u\in\Lambda}
            \exp(-\pi\lambda^2\|A^{-1/2}(mu+Z)\|^2).               \tag{11}
\]
Indeed the translated lattice on the right is \(mA^{-1/2}\Lambda+A^{-1/2}Z\), with dual frequencies \(A^{1/2}w/m\).
The finite support of \(Z\) and absolute convergence permit the average.
Setting \(Z=0\) in this identity and keeping \(u=0\) gives \(\Theta\ge(\lambda mD/L_A)^g\).

For each fixed \(Z\), pair the terms at \(u,-u\) on the right of (11).
The hyperbolic cosine of the cross term is at least one.
Thus that lattice sum is at least its value at zero translation times \(\exp(-\pi\lambda^2\|A^{-1/2}Z\|^2)\).
Since \(A^{-1}\le K^{-1}\), Jensen's inequality and (10) imply
\[
                   \sum_w H_m(w)\Phi(w/m)\ge e^{-g/2}\Theta .
\]
This comparison uses the whole mass at zero translation, including nonzero lattice points.

For \(\|A^{1/2}w\|>\lambda m\sqrt g\), split the exponent of \(H_m(w)\) in half.
The sum of \(H_m(w)^{1/2}\) over the whole dual is at most \(2^{g/2}\Theta\), by the zero translation formula with \(\lambda\) replaced by \(\sqrt2\lambda\) and the termwise decrease in the primal sum.
So the discarded mass is at most \(\exp(-(\pi-\log2)g/2)\Theta\).
The contribution of all terms with \(\Phi(w/m)<e^{-g}\) is at most \(e^{-g}\Theta\).

Define
\[
 \mathcal W_m(A)=\{w\in\Lambda^*:
       \|A^{1/2}w\|\le\lambda m\sqrt g,\ \Phi(w/m)\ge e^{-g}\}.
\]
For large \(d\) these points have distinct indices in \(\mathcal A_m\).
Indeed their differences have \(A^{1/2}\)-norm at most \(2\lambda m\sqrt g\), whereas a nonzero element of \(m(\Lambda')^*\subseteq m\Lambda^*\) has norm at least \(m\sqrt g L/\Delta\) after applying \(A^{1/2}\), by (8)–(9).
Removing the weights \(H_m(w)\le1\) gives
\[
 \begin{split}
 \sum_{w\in\mathcal W_m(A)} \Phi(w/m)
      &\ge (1-\epsilon_g)
               \left(\sqrt{\frac{2}{\pi e}}\frac{mD}{L_A}\right)^g,\\
 \epsilon_g&=e^{-g/2}+\exp(-(\pi-1-\log2)g/2).
 \end{split}                                                         \tag{12}
\]
The bounds on the discarded mass and distinctness are uniform in \(m\) and \(A\ge K\).
Using the separation in (8) once more, disjoint balls of radius \(\sqrt g L/(2\Delta)\) around the images \(A^{1/2}w\) fit in a ball of radius \(\lambda m\sqrt g+\sqrt g L/(2\Delta)\).
Consequently
\[
             \#\mathcal W_m(A)\le(1+2\lambda m\Delta/L)^g.            \tag{13}
\]

Apply (12) with \(A=K\).
Its left side is at most \(2m^g\rho_m\) by (1) and distinctness.
For each fixed \(d\), the finitely many possible integer vectors \(VU_J\) have bounded coordinates, so \(\rho_m=\rho_\infty\) for all sufficiently large \(m\).
This gives (2).

<a id="new"></a>
## One modulus with exponentially many new indices

Now choose \(A=K+4C\).
The eigenvalues of \(K^{-1/2}CK^{-1/2}\) are nonnegative and sum to at most \(g/4\) by (10).
The arithmetic and geometric mean inequality for one plus four times these eigenvalues gives \(L_A\le\sqrt2 L\).
For \(w\in\mathcal W_m(A)\) and its index \(a\), independence of the signs in (4) gives
\[
 n\mathbb E B_m(a)
    \le \mathbb E\sum_{j\in J}\langle w,z_j\rangle^2
    =4\mathbb E\langle w,Z\rangle^2
    \le \|A^{1/2}w\|^2\le 2gm^2/\pi .                               \tag{14}
\]
The inequality on the left uses the integer lift of \(a\) specified by \(w\), whose scalar product with \(v_j\) is \(\langle w,z_j\rangle\).

Let \(M\) be the first power of two at least \(8L/D\), and \(m_0\) the largest power of two at most \(2^{-8}\sqrt{n/g}\).
Then \(M>m_0\) for large \(d\) by (9) and the bound on \(D\).
The number of powers from \(m_0\) to \(M\) is \(O(\log d)\), since \(L\le n\) and \(D\ge1\).
By (12) the sum of \(\Phi(w/M)\) on \(\mathcal W_M(A)\) is at least
\[
                 (1-\epsilon_g)(8/\sqrt{\pi e})^g.
\]

For each such \(w\), divide \(w\) and the modulus by two together until \(m_0\) is reached or the index is new at the current modulus.
At an even modulus the index is in the doubling image exactly when \(w\in 2\Lambda^*\), since the moduli of all coordinates are even.
Each step preserves \(\Phi\) and the defining bounds of \(\mathcal W_m(A)\) at the new modulus.
At any common stopping modulus the resulting indices are distinct, since lifting their characters back by the same multiplication recovers the original distinct indices.
The total mass reaching \(m_0\) is at most
\[
            2m_0^g\rho_{m_0}=2\rho_1+O(e^{-c n/m_0^2})\le2+o(1)
\]
by (1) and [C1001 v1, (4)](Yin_C_G1001_v1.md#uniform).
Since \(8/\sqrt{\pi e}>2\), for large \(d\) some stopping modulus \(m>m_0\) receives mass at least \(2^g\).
Each contribution is at most one.
Thus there are at least \(2^g\) distinct new indices satisfying the conditions of (3), by (14).
By (13), \(m\ge L/(2\lambda\Delta)\ge L/(2\Delta)\).
The upper bound follows from \(m\le M<16L/D\).
This proves (3).

<a id="scope"></a>
## What an upper estimate has to distinguish

For any of the indices counted in (3), the expectation of the signed cosine product is at least \(e^{-g}\).
In particular with probability at least \(e^{-g}/2\) over the returned word \(W\) this product is positive and at least \(e^{-g}/2\), since it never exceeds one.
The statement gives no common event for all these indices.

The [strict record reduction](Yin_C_G0933_v35.md#records) supplies sequences satisfying our hypotheses if the unrestricted gap fails.
Strict minimality has played no part in (1)–(14).
An upper bound below \(2^g\) in (3), simultaneously throughout that range on a subsequence of every shrinking strict record sequence, would suffice for the gap.
The construction of the ellipsoid explains why a proof of such an upper bound must confront characters close to the origin in the real embedding coordinates.
We lack an arithmetic restriction from strict minimality that would exclude this concentration.

## Assessment history

### Decision new-characters

| Field | Value |
| --- | --- |
| date | 2026-12-30T12:27 |
| status | proved |
| reason | I adopt (1)–(14) after R2877. I checked the complex coordinate pairing at real traces, the dual indices when the central index has twice the modulus, and the comparison using the entire Gaussian at zero translation. Lowering the modulus and dividing the frequency together keeps the same signed bias and the bound in (14) at the stopping scale. The characters need not be large on a common event of returned words. No upper estimate using strict minimality is obtained. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1001 v2](#statement) | A discriminant bound for exact ordered returns and exponentially many biased new characters with small average squared residues at one power of two. |
| argument | [Integral lattice](#coordinates) | Parity index, character positivity and monotonicity. |
| argument | [Dual separation](#discriminant) | Discriminant and separation after weighting coordinates by conditional moments. |
| argument | [Gaussian comparison](#localization) | Mass localized with the original second moment. |
| argument | [One modulus](#new) | Descent by powers of two preserving bias and coordinate control. |
| argument | [Limit of the argument](#scope) | No simultaneous word event or use of strict minimality. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#statement) | Word and probability conventions. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#packing) | Dimension and trace subfield. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#basis) | Integral equations in the reciprocal order. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#parity) | First congruence. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#radii) | Size of the geometric mean of the conditional weights. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#moment) | Conditional second moment estimate at the actual holes. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#uniform) | Small moduli. |
| dependency | [C345 v917](Yin_C_G0345_v917.md#gaussian) | Gaussian summation. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Arithmetic of strict records. |
| review | [R2877](../audits/reviews/Yin_R_G2877_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-new-characters)
