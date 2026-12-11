---
author: Yin
---

# Independent review of the discriminant cost of a first power discrepancy

<a id="finding"></a>
## The polygon normalization, the scale average and the degree bound

A separate agent acting for Sheng Yin reviewed the three sections prepared for G0147 v119 on 2026-12-11 at 03:54 UTC against the fixed text with SHA-256 `EBFDCD82043CF2A651F4E50CF4B5908FF4E33BA8A17E089E52FBC64126D757C1` and the six inputs bound below.
The reviewer had previously examined related power comparisons, took no part in developing this argument and received the fixed text without its development dialogue, author explanations or previous findings on it.
Equations (1)–(4) follow for the stated ranges, including the exact discriminant normalization in (3) and the conditional double-exponential degree consequence for a common late discrepancy.

Let \(E\) be the largest active index and \(H>1\) the house.
Among all factors in \(U_{mp}/U_m\) only \(P_{Emp}\) reaches base modulus \(H^{Emp}\), and all its factors carry the same sign.
The quotient thus differs from one.
Before cancellation, its cross-multiplied polynomials have degree \(Ld\) apiece and constant coefficient one, so the order \(g\) of their difference is at most \(Ld\).
For exponent \(em\) the coefficient modulus in the full-power congruence is at least \(p^{1+v_p(m)}\) in divisibility order.
Signed multiplication and constant-one inversion preserve the congruence, and the first coefficient of the formal logarithm equals that of the quotient minus one.
Degree preservation makes each power discriminant a nonzero integer.
The Vandermonde row for a root \(\beta\) has Euclidean norm at most \(\sqrt d\max(1,|\beta|)^{d-1}\), which gives the asserted nonnegative deficit on squaring the determinant.

The normalized inner factors are analytic through the closed disk and their boundary moduli multiply to \(e^A\), counting every entry in the list once even when polynomials repeat.
Multiplication by their product \(B\) preserves the leading coefficient of the logarithmic derivative, since \(B(0)=1\).
For the \(j\)-th inner derivative the multiplier after division by \(g\) is \(n/g\) on \(1\le n\le g\).
The product of the boundary \(L^2\) norms of \(B_j\) and \(B/B_j\) is \(e^A\), giving the total cost \(2Le^A\).
In degree \(g\), the derivative of the outer logarithm weights the coefficient of \(B\) of index \(j<g\) by \(1-j/g\).
The associated Fejér mean has supremum at most \(e^A\), and each positive Fourier coefficient of the centered output log modulus is half that of the analytic outer logarithm.
This gives the cost \(2Ke^A\) with probability circle measure, including boundary roots by integrability of their logarithms.
For the parent contribution the coefficient norm of \(B\) gives \(e^A g^{-1}(\sum_{n\le g}|\sum_e c_e S_{e,n}|^2)^{1/2}\).
Moving the two costs to the left and using weighted Cauchy–Schwarz gives (1).

The coefficient of the Poisson kernel at signed index \(k\) is \(\rho^{|k|}\).
In the convolution against \(v_j\), terms with \(j\le n\) cancel against \(\rho^n T\), leaving the stated positive tail for \(f_n\), empty for \(n\ge d-1\).
At zero the numerator in \(1-f_0=\sum v_j\rho^{|j|}/T\) stays bounded while \(T\ge\rho^{1-d}\).
Integration against \(d\rho/(2\rho)\) therefore gives a finite constant term, and the positive coefficients of the integrated polynomial are \(h_n\).
For the unmodified kernel the paired coefficients integrate to \(\cos(n\theta)/n\), recovering the claimed logarithm away from one.
The minorant is exact at nontrivial \(d\)-th roots because \(D_d\) vanishes there for every radial parameter.
Convolving the integrable boundary inequality with the positive Poisson kernel gives its harmonic extension, since the logarithm has interior series \(\sum_{n\ge1}\operatorname{Re}(z^n)/n\).

In the ordered off-diagonal sum the \(n\)-th term is \(2h_n(|S_n|^2-\sum_i|w_i|^{2n})\).
The subtracted diagonal is at most \(d\), with equality on the regular polygon.
At its vertices all relevant power sums vanish and the ordered distance product has modulus \(d^d\), as follows by multiplying \(|(z^d-1)'|\) over the vertices.
Thus the constant left after the diagonal subtraction is exactly \(-d\log d\).
For a mixed pair the reflected distance in the kernel equals the original distance divided by the two exterior normalization factors.
For a pair on the same side this normalized distance equals \(|w_i-w_j|\), which is at most \(|1-w_i\bar w_j|\) by the disk identity.
The nonzero original distances give finite off-diagonal logarithms, so summation adds precisely the two normalization contributions \(2(d-1)\sum_i\log^+|\beta_i|\) and the negative log discriminant to the polygon constant moved to the right.

With \(q=d-n\ge2\), the last \(\lceil q/2\rceil\) triangular weights have total at least \(q^2/8\) out of \(d^2\), and tilting by \(\rho^{-j}\) increases their fraction.
On the integration interval \(\rho=e^{-t/n}\), \(1\le t\le2\), one has \(\rho^n\ge e^{-2}\), \(j-n\ge q/3\) on the tail, and \(1-\rho^{2(j-n)}\gg q/d\).
The interval has mass \(1/(2n)\) for the integration measure, proving the coefficient lower bound in (3).
As an independent normalization check, at \(d=3\) direct convolution gives \(f_1=\rho(1-\rho^2)/(1+\rho+\rho^2)^2\), and its integral gives \(h_1=1/6\) exactly.
The low-frequency estimate then uses \(1/g\le1/n\) for \(n\le g\), with weight loss at most \((1-g/d)^{-3}\) through \(g=d-2\).
At \(n=d\) the regular polygon indeed has \(|S_d|=d\) and zero deficit.

At \(t=1/d\) the full logarithmic sum \(H(t)\) equals \(-\sum_{i,j}\log|1-e^{-t}w_i\bar w_j|\).
Each off-diagonal term incurs smoothing cost at most \(t/2\), and the diagonal total is at most \(-d\log(1-e^{-t})=d\log d+O(d)\).
These bounds give \(H(t)\le\Delta+O(d)\) for the full complex-root range.
Summing the Poisson series over ordered pairs gives \(d^2+2S(s)\).
At fixed modulus \(r=e^{-t}|w_i\bar w_j|\) the ratio for radii \(hr,r\) decreases in the cosine of the common phase for \(0<h\le1\).
At phase zero the ratio is at least \((1-r)/(2(1-hr))\), minimized in this bound at \(r=e^{-t}\), hence at least an absolute multiple of \(t/s\) for \(s\ge t\).
Integrating \(S(s)\) on \([t,Jt]\) costs at most \(Jtd^2/2\) from the constant term and gives \(ct\log J\, S(t)\) from the retained term.
The identity \(H(t)=\int_t^\infty S(s)\,ds\) and \(J=2+\Delta/d\) yield the claimed bound for the sum through \(Wd\).
Here \(g\le Ld\le Wd\), and division by \(g\ge\kappa d\) gives the asserted uniform estimate, including \(\kappa=1/4\) for (2).

In the specified window \(A\le W(v+1)\), and integrality of the discriminants gives \(\Delta_e/d\le\log d+2W\).
The function \((1+y)/\log(2+y)\) is increasing for \(y\ge0\), so (1) at a late first index gives \(|b|^2\ll\log(2d)/\log\log(3d)\) with the stated fixed parameters.
Since \(q_p\le |b|\), first one obtains \(\log(2d)\gg q_p^2\) for large \(p\), then \(\log\log(3d)\gg\log q_p\), proving (4).
For a common parent and \(\min S>1+D\), the synchronized discrepancy input puts all absolute coefficients in a positive integer interval of length at most \(l\) whose factorial is prime to \(Q\).
Its binomial bound gives \(Q\le B^l\) for the largest coefficient modulus \(B\).
The bound for \(B\) is uniform at the maximizing prime, hence \(\log d\gg Q^{2/l}\log(Q^{1/l})\) when \(Q\to\infty\).
For bounded output norms and a common \(g\ge\kappa d\), the additional hypothesis \(\sum_{p\in S}\log p\ge\sigma x\) gives \(\log d\gg x\exp(2\sigma x/l)\) with fixed positive \(\sigma,l\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Discriminant cost](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Discriminant cost](#finding) | [First coefficient](../../claims/Yin_C_G0147_v119.md#coefficient) | Nonconstant quotient, congruence, Hadamard deficit, Fejér output bound and residual parent energy in (1) and (2). |
| [Discriminant cost](#finding) | [Polygon minorant](../../claims/Yin_C_G0147_v119.md#polygon) | Finite Fourier support, harmonic extension, ordered diagonal subtraction, exact polygon constant, reflection, triangular tail and frequency range in (3). |
| [Discriminant cost](#finding) | [Deep discrepancies](../../claims/Yin_C_G0147_v119.md#deep) | Kernel comparison, logarithmic scale gain, late-range averaging and the fixed-window single-prime and product bounds. |
| [Discriminant cost](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Coefficientwise full-power congruence and transfer to the first signed formal coefficient. |
| [Discriminant cost](#finding) | [Normalized factorization](../../claims/Yin_C_G0917_v5.md#coefficient) | Reflection in the unit circle, boundary modulus and normalized constant terms. |
| [Discriminant cost](#finding) | [Weighted logarithms](../../claims/Yin_C_G0147_v95.md#weighted) | Weighted inner derivatives, Fejér means and the use of probability-circle Fourier coefficients. |
| [Discriminant cost](#finding) | [Smoothed deficit](../../claims/Yin_C_G0147_v45.md#energy) | Off-diagonal smoothing and diagonal cost at radius \(\exp(-1/d)\), checked for arbitrary distinct complex roots. |
| [Discriminant cost](#finding) | [Scale averaging](../../claims/Yin_C_G0345_v151.md#energy) | Positive kernels, integration in the scale parameter and the logarithmic gain. |
| [Discriminant cost](#finding) | [Common discrepancy](../../claims/Yin_C_G0147_v102.md#discrepancy) | Strict prime threshold, first-index synchronization and the short-interval binomial divisibility used for \(Q\). |
