---
author: Yin
---

# Detecting total logarithmic Mahler measure on the trace order modulo 1024

<a id="statement"></a>
## A fixed pair of congruence events

Let \(\alpha\) be a nontorsion reciprocal algebraic unit of degree \(2n\), with minimum \(P\) and [total logarithmic Mahler measure](../tasks/Yin_T_G0002_v1.md#contract) \(0<\mu=m(P)\le3/10\).
Write
\[
 K=\mathbb Q(\alpha),\qquad \tau=\alpha+\alpha^{-1},\qquad
 F=\mathbb Q(\tau),\qquad R=\mathbb Z[\tau],\qquad O=\mathbb Z[\alpha].
\]
Let \(T\) act by multiplication by \(\alpha\) on \(O\).

**Definition.**
Set \(q=1024\), \(M=R+qO\) and \(TM=\alpha R+qO\).
For a Euclidean metric \(g\) on \(K\otimes_{\mathbb Q}\mathbb R\) making \(T\) [normal](Yin_C_G0926_v1.md#statement), use the [Gaussian mass](Yin_C_G0926_v5.md#gaussians) in that metric and put
\[
 D_g=\log\frac{\Theta_{1,g}(M)}{\Theta_{1,g}(TM)} .
\]
This is the log ratio of two positive probabilities under the same centered discrete Gaussian on \(O\), for the events that the residue modulo \(qO\) belongs to the image of \(R\) or of \(\alpha R\), respectively.
The supremum below allows all normal metrics, including common rescaling.

Both subgroups have index \(q^n\) and
\[
                 \boxed{\displaystyle
                  \frac35\mu<\sup_g D_g\le\mu .}                 \tag{4}
\]
In fact the mean of \(D_{g_r}\) over the [explicit segment of metrics](#metrics) exceeds \(3\mu/5\).
The conclusion uses the original order in degree \(2n\) and allows repeated roots modulo two.
It does not require preservation of degree under powers.

<a id="variation"></a>
## Variation of a sublattice mass

Fix a metric and put \(H=\log|T|\), where \(|T|=(T^*T)^{1/2}\).
The orthogonal factor of \(T\) leaves Gaussian weights unchanged.
For any sublattice \(J\subseteq O\), differentiation along \(e^{tH}J\) gives
\[
 \log\frac{\Theta_1(J)}{\Theta_1(TJ)}
   =\int_0^1\operatorname{tr}\big(HC(e^{tH}J)\big)\,dt.            \tag{5}
\]
Here \(C\) is \(2\pi\) times the centered covariance at scale one, extended by zero off the span.
Indeed the derivative of \(\|e^{tH}x\|^2\) is \(2\langle He^{tH}x,e^{tH}x\rangle\), and the law is symmetric.
On this compact time interval the singular values of \(e^{tH}\) are bounded above and away from zero, so polynomial multiples of summable Gaussians dominate the differentiated sum.
We use ordinary real traces throughout.

Normality gives the logarithms of the conjugate moduli as the eigenvalues of \(H\).
Writing \(H=H_+-H_-\) for its positive and negative parts, we have
\(\operatorname{tr}H_+=\operatorname{tr}H_-=\mu\), since the unit has absolute norm one.
The [covariance bounds](Yin_C_G0926_v5.md#duality) give \(0\preceq C\preceq I\), so the absolute value of (5) is at most \(\mu\).

<a id="metrics"></a>
## Embeddings and the choice of metrics

Reciprocity gives a nonidentity automorphism of \(K\) taking \(\alpha\) to \(\alpha^{-1}\) and fixing \(F\).
The two values differ since \(\alpha\ne\pm1\), and the equation \(z^2-\tau z+1=0\) gives \([K:F]=2\).
Consequently the monic minimum \(S\) of \(\tau\) has degree \(n\) and \(P(z)=z^nS(z+z^{-1})\).
The unit condition gives \(\alpha^{-1}\in O\), and the quadratic equation and linear independence over \(F\) give \(O=R\oplus\alpha R\) as additive groups.
This proves the two index assertions since \(TO=O\).

Index the embeddings \(\sigma_j:F\to\mathbb C\) separately, including both members of every conjugate pair.
Write \(x_j=\sigma_j(\tau)\), and let \(z_j^+,z_j^-\) denote the two images of \(z\in K\) extending \(\sigma_j\), ordered so that \(|\alpha_j^+|\ge1\).
Put
\[
 \ell_j=\log|\alpha_j^+|,\qquad
 b_j=|\alpha_j^+-\alpha_j^-|,\qquad d_j=|S'(x_j)|.
\]
All \(b_j,d_j\) are positive by separability, and \(\sum_j\ell_j=\mu\).
For a nonreal pair of trace embeddings, choose conjugate labels, so each complex coordinate is counted with its conjugate.
At a real trace there are two real extensions or a conjugate pair.
In the latter case \(\ell_j=0\) and the two extension weights must agree.
We use the real Euclidean structure on conjugation-compatible coordinates, with squared norm the sum of squared absolute values over all embeddings.
Thus a complex coordinate and its conjugate contribute twice its squared modulus.

**Definition.**
Take \(p_j=9/10\) for \(\ell_j>0\) and \(p_j=1/2\) for \(\ell_j=0\), and put \(a_j=\sqrt{p_j(1-p_j)}\ge3/10\).
For \(-1\le r\le1\) take the positive \(c_j\) in
\[
 \begin{split}
 w_j&=r(n\ell_j/\mu-1),\qquad c_j^2=\frac{e^{2w_j}}{q a_j b_j d_j},\\
 \|z\|_{g_r}^2
   &=\sum_j c_j^2\big(p_j|z_j^+|^2+(1-p_j)|z_j^-|^2\big).
 \end{split}                                                       \tag{6}
\]
These are positive definite normal metrics, since multiplication is diagonal in the embedding coordinates and each complex plane has a scalar Euclidean weight.
The weights satisfy \(\sum_jw_j=0\).
In these coordinates \(H\) acts by \(\ell_j,-\ell_j\) on the two extensions.

<a id="projection"></a>
## The trace lattice, its dual and the perpendicular projection

Fix \(r,t\), with \(0\le t\le1\), and write
\[
 L_t=e^{tH}M,\qquad B_t=e^{tH}R,\qquad
 W_t=\operatorname{span}_{\mathbb R} B_t,\qquad
 Y_t=\pi_{W_t^\perp}L_t .
\]
Denote the orthogonal projection onto \(W_t\) by \(P_t\).
The direct sum for \(O\) gives \(M=R\oplus q\alpha R\), hence \(B_t\) is primitive in \(L_t\).
Use the dual of \(B_t\) inside \(W_t\) and that of \(Y_t\) inside \(W_t^\perp\).

Put \(u_j^2=p_je^{2t\ell_j}+(1-p_j)e^{-2t\ell_j}\), with \(u_j>0\).
Write \(\sigma(z)=(\sigma_j(z))_{j=1}^n\) for \(z\in F\).
In the real span of \(\sigma(F)\), consisting of the conjugation-compatible coordinates, the two lattices have the isometric descriptions
\[
 \begin{split}
 B_t^*&\simeq
   \operatorname{diag}\left(\frac{e^{-w_j}}{u_j}
              \sqrt{\frac{q a_j b_j}{d_j}}\right)\sigma(R),\\
 Y_t&\simeq
   \operatorname{diag}\left(\frac{e^{w_j}}{u_j}
              \sqrt{\frac{q a_j b_j}{d_j}}\right)\sigma(R).
 \end{split}                                                       \tag{7}
\]
These isometries preserve the decomposition by real trace places and conjugate pairs of complex trace places.

Indeed the image of a trace coordinate of \(B_t\) has length factor \(c_j u_j\).
The trace dual of \(R\) is \(S'(\tau)^{-1}R\) by the [remainder coefficient argument in L462 v135](../ledger/Yin_L_G0462_v135.md#minimum).
For \(f\in\mathbb Q[X]\), interpolation at the distinct \(x_j\) gives
\[
 \operatorname{Tr}_{F/\mathbb Q}\big(f(\tau)/S'(\tau)\big)
  =\sum_j f(x_j)/S'(x_j)
  =\left[X^{n-1}\right]\big(f\bmod S\big).
\]
The last equality takes the leading coefficient in degree \(n-1\) of the interpolation formula with basis polynomials \(S(X)/((X-x_j)S'(x_j))\).
Pairing a polynomial of degree below \(n\) with \(1,\tau,\ldots,\tau^{n-1}\) this way recovers its coefficients from highest to lowest by an integral triangular matrix with diagonal one.
This proves the formula also for nonreal embeddings.
Indeed \(\langle\sigma(z),\overline{\sigma(y)}\rangle=\operatorname{Tr}_{F/\mathbb Q}(zy)\) for \(z,y\in F\).
Nondegeneracy of the trace pairing identifies all rational dual functionals this way, including those integral on \(R\).
Consequently Euclidean duality adds conjugation, and removing the phases of the derivative by orthogonal maps leaves the factor \(1/(c_j u_j d_j)\), the first formula in (7).

For the second formula the two columns belonging to \(1\) and \(\alpha\) after inserting the metric square roots and \(e^{tH}\) form the matrix
\[
 c_j\begin{pmatrix}
 \sqrt{p_j}e^{t\ell_j}&\sqrt{p_j}e^{t\ell_j}\alpha_j^+\\
 \sqrt{1-p_j}e^{-t\ell_j}&\sqrt{1-p_j}e^{-t\ell_j}\alpha_j^-
 \end{pmatrix}.
\]
Their determinant has absolute value \(c_j^2 a_j b_j\) because the two time factors cancel.
Dividing by the length \(c_j u_j\) of the first column and multiplying by \(q\) gives the length factor of the projected second column.
For a real trace with conjugate extensions, the Hermitian inner products of the columns are real, so the same Gram determinant gives their real area.
For a nonreal trace this is the complex projection calculation, paired with its conjugate.
All resulting length factors are positive, so the projection of \(q\alpha R\) is a full lattice in \(W_t^\perp\).
This gives (7).

<a id="error-lattices"></a>
## A common lower bound for both least slopes

Give \(O\) either of the auxiliary normal metrics
\[
   \sum_j\frac{e^{\pm2w_j}}{b_j d_j}
                    \big(|z_j^+|^2+|z_j^-|^2\big).
\]
Before inserting the weights the power basis has covolume
\(|\operatorname{disc}P|^{1/2}=\prod_j b_jd_j\).
Indeed the real Gram matrix is the conjugate transpose of the embedding matrix times that matrix.
The product of the within-pair differences is \(\prod_j b_j\) in absolute value, and the four differences between two distinct pairs contribute \(|x_i-x_j|^2\), by evaluating one quadratic at the roots of the other.
Their product over \(i<j\) is \(\prod_j d_j\).
The real volume multiplier is \(\prod_j\big(e^{\pm2w_j}/(b_j d_j)\big)\), since a complex plane contributes its length multiplier twice.
Thus both covolumes are one.

Irreducibility of \(P\) and [C926 v1, (2)](Yin_C_G0926_v1.md#statement) bound the slope range by \(\mu\).
The mean slope is zero, so every sublattice has slope at least \(-\mu\).
This applies to all sublattices of \((\alpha-\alpha^{-1})R\subset O\), whose trace coordinate length factors are \(e^{\pm w_j}\sqrt{2b_j/d_j}\).
To pass to (7), the additional length multipliers are \(\sqrt{q a_j/2}/u_j\).
Since \(u_j\le e^{t\ell_j}\le e^\mu\), a rank-\(k\) volume increases by at least the \(k\)-th power of \(\sqrt{3q/20}\,e^{-\mu}\), by the smallest singular value bound.
Therefore
\[
 \lambda(B_t^*),\ \lambda(Y_t)\ \ge\log\gamma,\qquad
 \gamma^2=\frac{3q}{20}e^{-4\mu}\ge153.6e^{-1.2}>46.              \tag{8}
\]
For the last inequality, summing the exponential series for \(e^{6/5}\) through degree six and bounding the remaining terms by a geometric series with ratio \(3/20\) gives \(e^{6/5}<10/3\).

<a id="averaging"></a>
## Averaging the covariance error in the expansion directions

By the [inclusion and duality bounds](Yin_C_G0926_v5.md#duality),
\[
             P_t-C(B_t^*)\preceq C(L_t)
                       \preceq P_t+C(Y_t).                        \tag{9}
\]
For the lower bound use \(B_t\subseteq L_t\) and \(C(B_t)+C(B_t^*)=P_t\).
For the upper bound note that \(Y_t^*=L_t^*\cap W_t^\perp\), since pairing with a vector in \(W_t^\perp\) factors through orthogonal projection.
Thus \(C(L_t^*)\succeq C(Y_t^*)=I-P_t-C(Y_t)\), and \(C(L_t)=I-C(L_t^*)\).

Taking the trace against \(H_+\) and \(H_-\) separately in (9) yields
\[
 \operatorname{tr}(HC(L_t))
 \ge \operatorname{tr}(HP_t)
          -\operatorname{tr}\big(|H|(C(B_t^*)+C(Y_t))\big).
\]
Here \(|H|\) acts by \(\ell_j\) on the entire pair, including the perpendicular direction.
The trace of \(H\) on the projected trace directions is
\[
 \operatorname{tr}(HP_t)
   =\sum_j\ell_j\frac{p_je^{2t\ell_j}-(1-p_j)e^{-2t\ell_j}}
                        {p_je^{2t\ell_j}+(1-p_j)e^{-2t\ell_j}}
   \ge\frac45\mu .
\]
This follows by normalizing the first column in the projection calculation.
For each nonzero \(\ell_j\) the fraction is increasing in \(t\) and equals \(4/5\) at zero.

For a fixed \(t\), let \(Z_r\) be either lattice on the right of (7) and let \(D\) multiply the trace coordinates by \(\ell_j\).
Then \(\operatorname{tr}(DC(Z_r))\) is exactly the corresponding error trace against \(|H|\).
With \(G(r)=\log\Theta_1(Z_r)\), differentiation of (7) gives
\[
  G'(r)=\mp\left(\frac n\mu\operatorname{tr}(DC(Z_r))
                              -\operatorname{tr}C(Z_r)\right),
\]
with a minus for \(e^{w_j}\) and a plus for \(e^{-w_j}\).
Each \(Z_r\) is a positive diagonal image of the same trace lattice.
On the compact rectangle of \(r,t\) the length factors have positive minima and finite maxima for the given input, justifying differentiation and integration by Gaussian domination.
The resulting [bounds (3)](Yin_C_G0926_v5.md#slope) with (8) are uniform in the input,
\[
       0\le G(r)\le n/(2\gamma^2),\qquad
       \operatorname{tr}C(Z_r)\le4n/\gamma^2.
\]
Writing \(\mathbb E_r\) for integration against \(dr/2\) on \([-1,1]\), we obtain
\[
 \mathbb E_r\operatorname{tr}(DC(Z_r))
 \le\frac{\mu}{n}
       \left(\frac{4n}{\gamma^2}+\frac{|G(1)-G(-1)|}{2}\right)
 \le\frac{17\mu}{4\gamma^2}.
\]
Using both errors in (5) gives
\[
 \mathbb E_r D_{g_r}\ge
 \left(\frac45-\frac{17}{2\gamma^2}\right)\mu>\frac35\mu,
\]
as required.
The averaging takes place before any estimate replacing a weighted trace by a multiple of the rank.
It works even if a single pair supplies all of \(\mu\).

<a id="scope"></a>
## Provenance and limitation

This project deduction was developed by Yin's research delegate and prepared at 2026-12-13T00:44 UTC for the [unrestricted Lehmer question](../tasks/Yin_T_G0002_v1.md#contract).
It uses the original irreducible slope range and the Gaussian mass and covariance arguments identified above.
The [full-law example](Yin_C_G0926_v5.md#family) motivates taking a ratio of two possibly small probabilities.
The relative lower bound in (4) tends to zero with \(\mu\).
An absolute positive lower bound for this optimized ratio in logarithmic units on a subsequence of every hypothetical shrinking family would exclude such families by (5) and the [degree-preserving reciprocal reduction](Yin_C_G0911_v1.md#digits).
The present argument gives no such absolute bound.

## Assessment history

### Decision trace-order-gaussian-events

| Field | Value |
| --- | --- |
| date | 2026-12-13T01:09 |
| status | proved |
| reason | The two trace-field lattices have a common lower bound for all their slopes. Averaging the covariance errors in the explicit normal metrics retains total expansion even when only one pair contributes. This is a relative estimate for the original order. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Congruence events](#statement) | Indices, probability ratio, optimized bounds and the mean on the given segment. |
| argument | [Variation](#variation) | Differentiation for normal realizations. |
| argument | [Metrics](#metrics) | Archimedean extensions, weights and neutral pairs. |
| argument | [Trace lattices](#projection) | Dual, projection, conjugations and volume factors. |
| argument | [Slopes](#error-lattices) | Both choices of sign on the covolume-one lattice. |
| argument | [Averaging](#averaging) | Covariance comparison, endpoint terms and numerical constants. |
| argument | [Limits](#scope) | Conditional use under a stronger absolute bound. |
| dependency | [C926 v1](Yin_C_G0926_v1.md#statement) | Irreducible normal slope range. |
| dependency | [C926 v5](Yin_C_G0926_v5.md#duality) | Gaussian duality, covariance under inclusion, and both mass estimates. |
| dependency | [L462 v135](../ledger/Yin_L_G0462_v135.md#minimum) | Remainder calculation for the dual of the trace order. |
| dependency | [C911 v1](Yin_C_G0911_v1.md#digits) | Degree-preserving reciprocal reduction in the conditional consequence. |
| review | [Independent finding](../audits/reviews/Yin_R_G1586_v1.md#finding) | Full proof, constants and source inspection limits. |

## Current assessment

[Selected decision](#decision-trace-order-gaussian-events)
