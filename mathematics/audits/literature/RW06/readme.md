# Rasmussen and Williams, Gaussian Processes for Machine Learning, Appendix A

<a id="overview"></a>
## Unaudited discovery overview

The [retained eight-page PDF](../../../literature/pdf/RW06--appendix-A.pdf#page=1) contains [Appendix A, “Mathematical Background”](https://gaussianprocess.org/gpml/chapters/RWA.pdf), from *Gaussian Processes for Machine Learning* by C. E. Rasmussen and C. K. I. Williams (MIT Press, 2006, ISBN 026218253X).
Its SHA-256 is `7bb3e4e072a6f6e9f209747015551c74974f2223982da5b6b5478d1adb0a51bf`.
Only this appendix was inspected.

Sections A.1–A.2 give the joint, marginal and conditional density conventions and the conditional Gaussian law in terms of covariance or precision blocks.
Sections A.3–A.4 cover matrix identities, including block inversion, and Cholesky decomposition.
Section A.5 gives differential entropy and Kullback–Leibler divergence, including the Gaussian formulas.
Sections A.6–A.9 cover limits, measure and integration, Fourier transforms and convexity.
The [attribution below](#conditional) uses the covariance form of the conditional law and the entropy of a nonsingular Gaussian.

<a id="conditional"></a>
## Yin’s attribution for the conditional Gaussian law and entropy

At 2026-12-26T09:31 UTC a Codex agent for Sheng Yin checked the statements and conventions on the rendered pages cited below.
The inspection did not include a review of the source proofs.

For jointly Gaussian real vectors \(x,y\) with means \(\mu_x,\mu_y\) and positive definite covariance
\[
 \begin{pmatrix} A&C\\ C^{\mathsf T}&B\end{pmatrix},
\]
[§A.2, (A.4)–(A.6), printed p. 200, PDF p. 2](../../../literature/pdf/RW06--appendix-A.pdf#page=2) gives
\[
 x\mid y\sim N\bigl(\mu_x+CB^{-1}(y-\mu_y),\,A-CB^{-1}C^{\mathsf T}\bigr).
\]

In [C933 v126, Lemma 1](../../../claims/Yin_C_G0933_v126.md#innovation), \(D\) is an invertible contraction on a finite-dimensional real Hilbert space \(E\).
Put \(H=DD^*\), \(Q=I_E-H\), \(F=\operatorname{ran}Q\) and \(r=\dim F\).
Suppose first that \(r>0\).
Take independent \(W\sim N_F(0,Q|_F)\) and \(G\sim N_E(0,I_E)\), and let \(U=W+DG\), using the inclusion \(F\subseteq E\).
In orthonormal coordinates on \(F\oplus E\), the centered jointly Gaussian pair \((x,y)=(W,U)\) has blocks
\[
 A=Q|_F,\qquad B=Q+H=I_E,\qquad C=Q:E\longrightarrow F.
\]
The Schur complement of \(B\) is \((Q-Q^2)|_F=(QH)|_F\).
On \(F\) each eigenvalue \(h\) of \(H\) lies in \((0,1)\), so \(h(1-h)>0\).
Thus the joint covariance is positive definite on \(F\oplus E\), and (A.6) gives
\[
 W\mid U=u\sim N_F\bigl(Qu,(QH)|_F\bigr).
\]
Since \(Z\) is independent of \((W,U)\) and \(O\) is a measurable function of \((U,Z)\), the same law holds given \((U,Z,O)\) and hence given \((U,O)\).
Conditioning on \(O\) alone need not give this law.

With natural logarithms, [§A.5, (A.19)–(A.20), printed p. 203, PDF p. 5](../../../literature/pdf/RW06--appendix-A.pdf#page=5) gives the differential entropy of \(N_F(m,V)\) for positive definite \(V\) as
\[
 h_F\bigl(N_F(m,V)\bigr)=\tfrac12\log\det_F V+\tfrac r2\log(2\pi e).
\]
The entropy of \(W\mid U=u\) is independent of \(u\) because the conditional covariance is constant and the mean does not enter this formula.
Write \(\varphi_V\) for the density of \(N_F(0,V)\) with respect to Lebesgue measure on \(F\).
Subtracting the conditional entropy from the marginal entropy cancels the dimension term and gives, in nats,
\[
 \begin{aligned}
 I(W;U)
 &=\mathbb E\log\frac{\varphi_{QH}(W-QU)}{\varphi_Q(W)}
   =h_F(W)-h_F(W\mid U)\\
 &=\tfrac12\log\frac{\det_F Q}{\det_F(QH)}
   =-\tfrac12\log\det_E H
   =-\log|\det_E D|=b_D .
 \end{aligned}
\]
Indeed, \(\det_F(QH)=\det_F Q\det_F H\), and \(\det_F H=\det_E H\) because \(H\) acts as the identity on \(F^\perp=\ker Q\).
Finally, \(\det_E H=(\det_E D)^2\).

The appendix supplies attribution for the conditional normal and entropy formulas only.
The entropy subtraction above gives the information identity directly.
[C933 v126, (6)–(7)](../../../claims/Yin_C_G0933_v126.md#conditioning) computes the expected log ratio locally.
At \(v=U\), (7) gives \(b_D+T(U)\) for fixed \(U,Z\), and averaging gives \(b_D\) since \(\mathbb E T(U)=0\).

If \(F=\{0\}\), then \(Q=0\), \(H=I_E\) and \(W=0\) almost surely.
The marginal and conditional laws both have density one relative to unit mass at zero.
With the empty determinant equal to one, the log ratio and \(b_D\) both vanish.
