---
author: Yin
---

# Optimal coefficient costs for cyclotomic quotients with a common polynomial denominator

<a id="statement"></a>
## The cost of one quotient

Let \(\alpha\) be a nontorsion algebraic unit of degree \(d\), with monic minimal polynomial \(P\), field \(K=\mathbb Q(\alpha)\) and ring of integers \(\mathcal O=\mathcal O_K\).
Write \(h=h(\alpha)\) for its [absolute logarithmic height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) and \(\mu=m(P)=dh\) for the total logarithmic Mahler measure.
Use natural logarithms, all \(d\) embeddings \(\sigma:K\to\mathbb C\), and [integer valuations and absolute ideal norms](../audits/literature/BGH21/Yin_U001.md#normalization).
Write \(\langle f\rangle=d^{-1}\sum_\sigma f_\sigma\), \(\lambda_\sigma=\log|\sigma\alpha|\), \(r_\sigma=\max(0,\lambda_\sigma)\) and \(R=(d-1)h\).
Thus \(\langle r\rangle=h\) and \(\langle\lambda\rangle=0\).

<a id="pair-cost"></a>
**Definition.**
For \(x\in K^\times\) put
\[
\begin{aligned}
 C_\alpha(x)&=\min_{G(\alpha)=xF(\alpha)}
                  \log(\|F\|_1\|G\|_1),\\
 V(x)&=\frac1d\sum_{\mathfrak p}|v_{\mathfrak p}(x)|\log N\mathfrak p,
 & D(y)&=\min_{t\in\mathbb R}\langle |y-t|\rangle .
\end{aligned}
\]
The minimum for \(C_\alpha\) ranges over nonzero integer polynomials \(F,G\) of degree less than \(d\), with \(\|\cdot\|_1\) the sum of absolute coefficients.
The sum for \(V\) uses all nonzero prime ideals of \(\mathcal O\), and \(y\) in \(D\) is any real list indexed by the embeddings.
For \(y_\sigma=\log|\sigma x|\) one has
\[
 \boxed{V(x)+D(y)-2R\ \le C_\alpha(x)
          \le V(x)+D(y)+2R+3\log d+\log 2.}                         \tag{1}
\]
Any median of the list minimizes the expression for \(D\).

Let \(A,B\) be coprime products of [monic cyclotomic polynomials](../audits/literature/Bel17/Yin_U001.md#bel17-u001), allowing repetitions and the empty product.
Write \(a=\deg A,\ b=\deg B,\ W=a+b>0\).
Suppose all orders are at least \(T\), where \(T\ge d^{1+\kappa}\) for fixed \(\kappa>0\).
For \(\eta\in\mathcal O^\times\), \(\ell\in\mathbb Z\), set \(x=\eta\alpha^{-\ell}A(\alpha)/B(\alpha)\).
As \(T\to\infty\),
\[
 \boxed{
 C_\alpha(x)=hW+
   D\big((a-b)r_\sigma-\ell\lambda_\sigma+\log|\sigma\eta|\big)
       +o_\kappa(hW).
 }                                                                    \tag{2}
\]
The error is uniform in the unit \(\alpha\), products, multiplicities, shift and unit \(\eta\), even if the term involving \(D\) is much larger than \(hW\).
No assumption on the degrees of powers of \(\alpha\) is needed.

For \(\eta=1\) and \(\ell\ge0\), the equation for \(C_\alpha(x)\) means exactly \(P\mid AF-X^\ell BG\) in \(\mathbb Z[X]\), by monic division.
For all sufficiently large \(T\) this difference is nonzero for every admissible pair.
In particular, at every odd prime \(p\ge d^{1+\kappa}\), as \(p\to\infty\),
\[
 \min_{P\mid\Phi_p F-\Phi_{2p}G}\log(\|F\|_1\|G\|_1)
             =(2+o_\kappa(1))(p-1)\mu/d                              \tag{3}
\]
with the same degree and nonvanishing conditions.

<a id="tuple"></a>
## Several quotients with one denominator

<a id="tuple-cost"></a>
**Definition.**
Fix an integer \(m\ge1\) and \(x_0=1,\ x_1,\ldots,x_m\in K^\times\).
Use indices \(0\le j\le m\) unless otherwise specified.
Consider the nonzero integer polynomials \(F_j\) of degree less than \(d\) satisfying simultaneously
\[
          F_j(\alpha)=x_jF_0(\alpha)\qquad(1\le j\le m).
\]
Thus \(F_0(\alpha)\) is a single multiplier for all the \(x_j\).
Put \(u_j=\log\|F_j\|_1\).
For real \(t_j\) with \(t_0=0\), and positive weights \(\mathbf w=(w_0,\ldots,w_m)\) with \(w=\sum_j w_j\), define
\[
 C(t)=\min_{\mathbf F}\max_j(u_j-t_j),
 \qquad C_{\mathbf w}=\min_{\mathbf F}\sum_j w_j u_j .
\]
Taking \(w_j=1\) for all \(j\) counts the denominator once.
Taking \(w_0=m\) and \(w_j=1\) for \(j>0\) counts it in every equation.
The admissible set is nonempty since one may clear the rational power-basis coordinates of all \(x_j\) by the same positive integer \(F_0\).
The minima exist since a bound on either objective bounds every coefficient, using \(u_j\ge0\).

Write \(Y_{\sigma j}=\log|\sigma x_j|\), \(v_{\mathfrak p j}=v_{\mathfrak p}(x_j)\), and let
\[
\begin{aligned}
 \mathfrak b&=\{c\in\mathcal O:c x_j\in\mathcal O\text{ for every }j\},
 \qquad B_*=d^{-1}\log N\mathfrak b,\\
 H(t)&=B_*+\big\langle\max_j(Y_{\sigma j}-t_j)\big\rangle,\\
 E_m&=mR+(1+m/2)\log d+\tfrac12\log(m+1),\\
 V_{\mathbf w}&=\frac1d\sum_{\mathfrak p}
      \sum_j w_j(v_{\mathfrak p j}-\min_k v_{\mathfrak p k})\log N\mathfrak p .
\end{aligned}
\]
For any real array \(Z=(Z_{\sigma j})\), put
\[
 D_{\mathbf w}(Z)=\min_{t_0=0}
 \left\langle\sum_j w_j
 \left(\max_k(Z_{\sigma k}-t_k)-(Z_{\sigma j}-t_j)\right)\right\rangle .
\]
The minimum exists by [the optimization below](#optimization).
The bounds for the tuple are
\[
 \boxed{\begin{aligned}
 H(t)-R &\le C(t)\le H(t)+E_m,\\
 V_{\mathbf w}+D_{\mathbf w}(Y)-wR &\le C_{\mathbf w}\le V_{\mathbf w}+D_{\mathbf w}(Y)+wE_m .
 \end{aligned}}                                                       \tag{4}
\]

<a id="high"></a>
## High orders in a tuple

For a finite set of orders \(s\ge T\) choose integers \(c_{js}\ge0\) with \(\min_j c_{js}=0\) for each \(s\).
Take
\[
 \begin{aligned}
 z_j&=\eta_j\alpha^{-\ell_j}\prod_s\Phi_s(\alpha)^{c_{js}},
 & x_j&=z_j/z_0,\\
 a_j&=\sum_s c_{js}\varphi(s), & L&=\sum_j a_j>0,\\
 Z_{\sigma j}&=a_j r_\sigma-\ell_j\lambda_\sigma+\log|\sigma\eta_j|,
 \end{aligned}
\]
where \(\eta_j\in\mathcal O^\times\) and \(\ell_j\in\mathbb Z\).
This covers arbitrary signed exponents \(b_{js}\) in the quotients by taking \(b_{0s}=0\) and \(c_{js}=b_{js}-\min_k b_{ks}\).
In particular \(a_0\) counts the degree of the least common cyclotomic denominator after cancellation.

Fix the positive integer \(m\) and \(\kappa>0\).
Uniformly as \(T\to\infty\) with \(T\ge d^{1+\kappa}\),
\[
 \boxed{\begin{aligned}
 C(t)&=\big\langle\max_j(Z_{\sigma j}-t_j)\big\rangle
                                    +o_{\kappa,m}(hL),\\
 C_{\mathbf w}&= h\sum_j w_j a_j+D_{\mathbf w}(Z)+o_{\kappa,m}(whL).
 \end{aligned}}                                                       \tag{5}
\]
The estimates hold for all the displayed data, including arbitrary \(t\), weights, unit factors and integer shifts.
A common unit multiple of all \(z_j\) leaves the formulas unchanged.
A unit multiplying only \(x_1,\ldots,x_m\) relative to \(x_0\) must be retained in the archimedean terms.

<a id="inputs"></a>
## Origin and scope of the inputs

This proof draft is a project deduction for Sheng Yin on 2026-12-15T07:24 UTC under [G0001](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) and its [joint contract](../tasks/Yin_T_G0002_v1.md#contract).
I proposed the two-polynomial calculation as the strategy delegate and developed the proof and simultaneous extension in the subsequent technical assignment.
The question is how much of the lower bound in [C933 v3, (2)](Yin_C_G0933_v3.md#statement) can be attained using residual polynomials of degree below the degree of the given root.
We use the entire power basis and every embedding and ideal valuation of the original field.
In particular the calculation does not assume recovery from the [deficient observations of C910 v16](Yin_C_G0910_v16.md#observations).

For (1) and (4) we adapt the [kernel volume argument of C345 v787](Yin_C_G0345_v787.md#kernel) to a scaled lattice with its actual image index.
The [decision for that argument](Yin_C_G0345_v787.md#decision-joint-kernel-gaussian-reviewed) covers the unscaled calculation.
We give the scaled calculation here.
We use the [ideal norm formulas of Sutherland, Sut21c, Lecture 6, pp. 4–5](../literature/pdf/Sut21c.pdf#page=4), Definition 6.5, Propositions 6.6–6.7 and Theorem 6.10, for the extension \(K/\mathbb Q\).
They identify the positive norm of an integral ideal with its index and give, for \(z\in K^\times\),
\[
 L_K(z):=\langle\log|\sigma z|\rangle
    =d^{-1}\log|N_{K/\mathbb Q}z|
    =d^{-1}\sum_{\mathfrak p}v_{\mathfrak p}(z)\log N\mathfrak p .       \tag{6}
\]
The first equality follows from the product of the embeddings, and the second uses multiplicativity and the norm of the principal fractional ideal.
We use the cited statements and the [Euclidean minimum bound in Hen02-U001](../audits/literature/Hen02/Yin_U001.md#minima) at statement scope.
The relevant pages were checked without an independent audit of the source proofs.

The high-order estimates use [C933 v2, (1)](Yin_C_G0933_v2.md#statement), [its coefficient and degree bounds](Yin_C_G0933_v2.md#size) and [the simple-prime calculation](Yin_C_G0933_v2.md#simple) at the scope of [its selected proof](Yin_C_G0933_v2.md#decision-uniform-primitive-divisors).
This carries the [equal-field triple input of Ope26u](../audits/literature/Ope26u/Yin_U001.md#equal-field) at the [recorded external scope](../audits/literature/Ope26u/Yin_U001.md#evidence).
We extend the [separation by order in C933 v3](Yin_C_G0933_v3.md#orders) to the minimum valuation over several coordinates.
Neither the primitive divisor theorem nor the external triple estimate enters (1) or (4).

<a id="lower"></a>
## The denominator ideal and the lower estimate

At every prime the definition of \(\mathfrak b\) gives
\[
 v_{\mathfrak p}(\mathfrak b)=-\min_j v_{\mathfrak p j}\ge0,
 \qquad
 V_{\mathbf w}=wB_*+\sum_j w_j\langle Y_{\sigma j}\rangle .                     \tag{7}
\]
Indeed a nonzero \(c\in K\) belongs to \(\mathfrak b\) exactly when \(v_{\mathfrak p}(c)\ge-\min_j v_{\mathfrak p j}\) at every prime, since \(x_0=1\).
The second equality follows from (6).
In any simultaneous representation write \(f=F_0(\alpha)\).
The degree bound gives \(f\ne0\), and integrality of all \(x_j f\) gives \(f\in\mathfrak b\).
Consequently \(L_K(f)\ge B_*\).
For every \(j,\sigma\),
\[
 \log|\sigma f|+Y_{\sigma j}
     =\log|F_j(\sigma\alpha)|
     \le u_j+(d-1)r_\sigma .
\]
Subtract \(t_j\), maximize over \(j\) and average over \(\sigma\).
This gives \(C(t)\ge H(t)-R\).
The same argument works with any common degree bound \(b'\) in place of \(d-1\) if nonvanishing at \(\alpha\) is imposed separately.
Using the individual degree \(\deg F_j\) in the pointwise bound and averaging before maximizing gives
\[
             u_j+h\deg F_j\ge B_*+\langle Y_{\sigma j}\rangle .        \tag{8}
\]

<a id="index"></a>
## The image index of the simultaneous equations

Choose an integer \(q>0\) such that \(qx_j\in\mathcal O\) for all \(j\).
In an integral basis of \(\mathcal O\) let \(M\) be the \(md\) by \((m+1)d\) integer matrix of
\[
 (F_0,\ldots,F_m)\longmapsto
              \big(qx_i F_0(\alpha)-qF_i(\alpha)\big)_{i=1}^m
\]
on coefficient vectors of length \(d\).
Its image \(J\) contains \(q\mathbb Z[\alpha]^m\), of full rank in \(\mathcal O^m\).
Its kernel \(\Lambda\) over the integers has rank \(d\).
If any coordinate polynomial of a kernel vector vanishes at \(\alpha\), the equations and \(x_j\ne0\) force every coordinate to vanish there, so all are zero by their degrees.
Thus the admissible vectors are exactly \(\Lambda\setminus\{0\}\).

Write \(\mathbf x'=(x_1,\ldots,x_m)\).
We have
\[
 J\subseteq I=q\mathcal O^m+q\mathbf x'\mathcal O\subseteq\mathcal O^m,
 \qquad
 [\mathcal O^m:J]\ge[\mathcal O^m:I]
                    =\frac{q^{md}}{N\mathfrak b}.                    \tag{9}
\]
In fact \(c\mapsto q\mathbf x' c\bmod q\mathcal O^m\) maps \(\mathcal O\) onto \(I/q\mathcal O^m\) with kernel \(\mathfrak b\).
The quotient therefore has size \(N\mathfrak b\), and \([\mathcal O^m:q\mathcal O^m]=q^{md}\).
The inclusion in (9) suffices even when \(\mathbb Z[\alpha]\) is a proper suborder.

<a id="volume"></a>
## Scaling the graph lattice

Let \(S\) act on coefficient block \(j\) by \(e^{-t_j}\), and put \(M_t=MS^{-1}\).
The covolume \(\Delta_t\) of \(S\Lambda\) in its Euclidean span is
\[
 \Delta_t=\frac{e^{-d\sum_j t_j}\sqrt{\det(M_t M_t^{\mathsf T})}}
                  {[\mathcal O^m:J]}.                                \tag{10}
\]
To see this, complete an integral basis of \(\Lambda\) by lifts of a basis of \(J\).
These vectors form a basis of the domain over \(\mathbb Z\), since their images span \(J\) freely and the remaining vectors span the kernel freely.
After applying \(S\) the combined volume is \(\det S=e^{-d\sum_j t_j}\).
Project the scaled lifts orthogonally to \((\ker M_t)^\perp\).
Their volume times \(\Delta_t\) is the combined volume.
On this complement \(M_t\) multiplies volume by \(\sqrt{\det(M_tM_t^{\mathsf T})}\), the product of its nonzero singular values, and takes the projected lifts to the chosen basis of \(J\).
That basis has volume \([\mathcal O^m:J]\) in the integral output coordinates, proving (10).

Let \(U\) be the matrix of all embeddings of the integral basis, one row per embedding.
It is invertible since the power basis has an invertible Vandermonde matrix and the two bases differ by a rational change of basis.
As \(U^{\mathsf T}U\) is the integral trace matrix, \(|\det U|^2=|\det(U^{\mathsf T}U)|\ge1\).
Multiplying the \(m\) output blocks of \(M_t\) by \(U\) multiplies the Hermitian row volume by \(|\det U|^m\).
Here the row volume of a complex full row rank matrix \(D\) means \(\sqrt{\det(DD^*)}\).
This procedure counts both complex embeddings of each conjugate pair and uses no real-coordinate rescaling.

Group these transformed rows by \(\sigma\) and write
\[
 v_\sigma=(1,\sigma\alpha,\ldots,(\sigma\alpha)^{d-1}).
\]
The \(m\) rows at \(\sigma\) are the rows of
\[
 q\left[\ (e^{t_0}\sigma x_i)_{i=1}^m\ \big|\quad
                 -\operatorname{diag}(e^{t_1},\ldots,e^{t_m})\ \right]
                   \otimes v_\sigma ,
\]
where the first block is one column.
Their row volume is
\[
 q^m\|v_\sigma\|_2^m e^{\sum_j t_j}
          \left(\sum_j e^{2(Y_{\sigma j}-t_j)}\right)^{1/2}.           \tag{11}
\]
Indeed, after factoring \(e^{t_i}\) from row \(i\) of the bracketed matrix, its Gram matrix is \(I_m+bb^*\) with \(b_i=e^{t_0-t_i}\sigma x_i\).
The rank-one term acts by \(\|b\|_2^2\) on the line spanned by \(b\) and vanishes on its orthogonal complement.
Thus the determinant is \(1+\sum_{i=1}^m|b_i|^2\), giving (11) since \(x_0=1\).
Tensoring every row with \(v_\sigma\) multiplies the Gram matrix by \(\|v_\sigma\|_2^2\).

The volume of all the rows together is at most the product of the volumes in (11).
In orthogonalizing consecutive groups, each distance to the span of preceding rows can only decrease when earlier groups are included.
This is the grouped form of the determinant bound used for Vandermonde matrices in [Mah64, Lemma 1, pp. 257–258](../literature/pdf/Mah64--reprint.pdf#page=2).
Use \(\|v_\sigma\|_2\le\sqrt d\,e^{(d-1)r_\sigma}\) and bound the square root in (11) by \(\sqrt{m+1}\exp(\max_j(Y_{\sigma j}-t_j))\).
After multiplication over \(\sigma\), the exponential of \(d\sum_j t_j\) cancels the scaling in (10), and \(q^{md}\) cancels against (9).
We obtain
\[
 \frac{\log\Delta_t}{d}
    \le H(t)+mR+\frac m2\log d+\frac12\log(m+1).                      \tag{12}
\]

The [successive minima inequality, Hen02, Theorem 1.3, p. 2](../literature/pdf/Hen02--arxiv-v1.pdf#page=2), applies to the Euclidean unit ball in the \(d\)-dimensional span of \(S\Lambda\).
That ball contains a cube of side \(2/\sqrt d\) in orthonormal coordinates.
The first minimum is therefore at most \(\sqrt d\,\Delta_t^{1/d}\), by bounding its \(d\)-th power by the product of the minima.
For the corresponding nonzero vector, Cauchy–Schwarz bounds each \(e^{-t_j}\|F_j\|_1\) by \(\sqrt d\) times the Euclidean norm of the whole scaled vector.
Thus \(C(t)\le\log d+d^{-1}\log\Delta_t\), proving the first line of (4).

<a id="optimization"></a>
## From the maximum to the product of lengths

For any array \(Z\), the objective defining \(D_{\mathbf w}(Z)\) is continuous.
For a fixed \(\sigma\) the weighted sum of gaps from the maximum dominates \(\min_j w_j\) times the range of the numbers \(Z_{\sigma j}-t_j\).
This range is at least the range of the \(t_j\) minus the range of the \(Z_{\sigma j}\).
With \(t_0=0\) the range of the \(t_j\) tends to infinity as \(\max_j|t_j|\to\infty\), proving attainment.

For any admissible tuple,
\[
 \sum_j w_j u_j\le w\max_j(u_j-t_j)+\sum_j w_jt_j,
\]
with equality for \(t_j=u_j-u_0\).
For fixed \(t\), use a tuple attaining \(C(t)\) on the right to bound \(C_{\mathbf w}\) from above.
Conversely, for a tuple attaining \(C_{\mathbf w}\), these particular offsets give equality before minimizing the maximum over tuples.
We obtain
\[
 C_{\mathbf w}=\min_{t_0=0}\left(w C(t)+\sum_j w_j t_j\right).
\]
Replacing \(C(t)\) by \(H(t)\) on the right gives exactly \(V_{\mathbf w}+D_{\mathbf w}(Y)\) by (7).
The first line of (4) is uniform in \(t\), so the second follows.
The lower bound also holds with \(R\) replaced by \(b'h\) for any common degree bound \(b'\) and nonzero evaluations, by [the same lower estimate](#lower).

For \(m=1\), \(x_1=x\), \(w_0=w_1=1\), the two finite gaps at a prime sum to \(|v_{\mathfrak p}(x)|\).
The two archimedean gaps sum to \(|Y_{\sigma1}-t_1|\).
Thus (4) gives (1), with \(2E_1=2R+3\log d+\log 2\).
For the median assertion, order the \(d\) real entries and pair the smallest with the largest, the next smallest with the next largest, and so on.
A pair \(a\le b\) contributes \(b-a+2\operatorname{dist}(t,[a,b])\).
In odd degree the middle entry occurs once and contributes its distance to \(t\).
The minimizers are exactly the middle entry in odd degree and the closed interval between the two middle entries in even degree, including ties.
This uses the pairing argument of Schwertman, Gilks and Cameron, [theorem and proof on p. 38](https://tommasorigon.github.io/StatI/approfondimenti/Schwertman1990.pdf#page=1) of [their 1990 article](https://doi.org/10.1080/00031305.1990.10475690), with the middle entry counted separately here.

<a id="orders"></a>
## The finite cost after simultaneous cancellation

In the setting of (5), put \(\mathfrak a=\sum_j z_j\mathcal O\) and \(g=d^{-1}\log N\mathfrak a\).
Since \(x_j=z_j/z_0\), taking valuations in the denominator ideal gives
\[
 \mathfrak b=(z_0)\mathfrak a^{-1},
 \qquad B_*=L_K(z_0)-g,\qquad
 H(t)=\big\langle\max_j(\log|\sigma z_j|-t_j)\big\rangle-g .           \tag{13}
\]
In particular the right side of (8) equals \(L_K(z_j)-g\).

For each \(s\) write \(L_s=L_K(\Phi_s(\alpha))\) and use the [weight \(S_s(\alpha)\) of the simple primes of order \(s\)](Yin_C_G0933_v2.md#statement).
These primes have valuation one in \(\Phi_s(\alpha)\), and the sets for different \(s\) are disjoint.
At a prime \(\mathfrak p\), split the vector of valuations of the \(z_j\) into retained and remaining contributions, retaining for each \(s\) only its simple primes of order \(s\).
The retained vector is zero or one column \((c_{js})_j\).
In either case its minimum is zero.
All remaining entries are nonnegative, so \(\min_j v_{\mathfrak p}(z_j)\) is at most the sum of those remaining entries, even if another order contributes at a retained prime.
Consequently
\[
 0\le g\le \sum_{j,s}c_{js}(L_s-S_s(\alpha))=o_\kappa(hL),
 \qquad
 \sum_j|L_K(z_j)-a_j h|=o_\kappa(hL).                                  \tag{14}
\]
Both estimates follow by summing the uniform relative errors from C933 v2 over \(s\ge T\).
In particular no estimate on the number of active orders or their multiplicities is required.

<a id="profiles"></a>
## The archimedean terms and uniformity

Let \(\rho=\kappa/(1+\kappa)\).
By [C933 v2, (4) and the proof of (5)](Yin_C_G0933_v2.md#size), for every \(s\ge T\),
\[
 \varphi(s)h\ge s^{\rho-o(1)},\qquad
 \log\|\Phi_s\|_1\ll \tau(s)\log(2s)=s^{o(1)},
\]
where \(\tau\) is the divisor function.
The first estimate uses \(d\le s^{1-\rho}\) and [Voutier's Corollary 2, p. 4](../audits/literature/Vou96/Yin_U001.md#height), which gives \(\mu>2/\log^3(3d)\) since \(d\ge2\) and \(\alpha\) is nonzero and nontorsion.
For \(e_{\sigma s}=\log|\Phi_s(\sigma\alpha)|-\varphi(s)r_\sigma\), we have \(e_{\sigma s}\le\log\|\Phi_s\|_1\).
Thus the positive part is uniformly \(o_\kappa(\varphi(s)h)\).
Since \(\langle e_{\sigma s}\rangle=L_s-\varphi(s)h=o_\kappa(\varphi(s)h)\), the identity \(|e|=2\max(e,0)-e\) gives
\[
 \langle |e_{\sigma s}|\rangle=o_\kappa(\varphi(s)h),\qquad
 \left\langle\sum_j\bigl|\log|\sigma z_j|-Z_{\sigma j}\bigr|\right\rangle
                \le\sum_{j,s}c_{js}\langle|e_{\sigma s}|\rangle
                =o_\kappa(hL).                                       \tag{15}
\]
The shifts and units enter both lists exactly.
A maximum changes by at most the largest absolute coordinate error, independently of any offsets \(t_j\).
By (13)–(15) we can therefore replace \(H(t)\) by \(\langle\max_j(Z_{\sigma j}-t_j)\rangle\) with error \(o_\kappa(hL)\) uniform in \(t\).

For any active \(s\), \(L\ge\varphi(s)\ge s^{1-o(1)}\), so \(R/(hL)\le d/L\le s^{-\rho+o(1)}\).
Also \(\log(2d)/(hL)=o_\kappa(1)\) by the degree estimate above.
This absorbs both errors in the first line of (4) for fixed \(m\), giving the first line of (5).
Minimizing the offset formula for \(C_{\mathbf w}\) changes the uniform error by at most the factor \(w\).
Since the units have absolute norm one, \(\langle Z_{\sigma j}\rangle=a_j h\), giving the second line of (5).
Adding the same \(\log|\sigma u|\), \(u\in\mathcal O^\times\), to every coordinate of \(Z\) leaves all gaps unchanged and shifts the mean maximum by zero.
An identical shift of the integer exponents \(\ell_j\) is included in this invariance.

Take \(m=1\), \(z_0=B(\alpha)\), \(z_1=\eta\alpha^{-\ell}A(\alpha)\) and \(w_0=w_1=1\).
Coprimality gives the required column minima, \(L=W\), and the difference of the two profiles is exactly the list in (2).
For \(\eta=1,\ \ell\ge0\), an identity \(AF=X^\ell BG\) would force \(A\mid G\) and \(B\mid F\) because \(A,B\) are coprime and \(A(0)\ne0\).
Since \(W>0\), some \(\Phi_s\) divides \(A\) or \(B\), and \(\varphi(s)\ge s^{1-o(1)}>d-1\) for all sufficiently large \(T\).
This contradicts the degree bound on \(G\) or \(F\), respectively.
The choices \(A=\Phi_p,\ B=\Phi_{2p},\ \ell=0\) have equal degrees \(p-1\) and give (3) by taking \(T=p\).

<a id="simultaneous"></a>
## What sharing the denominator costs

Suppose \(a_j=a>0\) for all \(j\), with all \(\eta_j\) equal and all \(\ell_j\) equal.
Then the profiles agree, so (5) at \(t=0\) supplies one tuple with every \(u_j\le ah+o_{\kappa,m}(ah)\).
Conversely (8), (13) and (14) imply for every representing tuple, even with unrestricted degrees and nonzero evaluations,
\[
                  u_j+h\deg F_j\ge ah-o_{\kappa,m}(ah)
                    \quad\text{for every }j.                          \tag{16}
\]
Since \(d/a=(m+1)d/L=o_{\kappa,m}(1)\), the degree costs of the constructed tuple are negligible.
Thus all these bounds are attained simultaneously to leading order, and allowing degrees \(o(a)\) cannot save a fixed proportion of any one coefficient cost.

For example, take distinct odd primes \(p_1,\ldots,p_m\ge T\) and
\[
        x_i=\Phi_{p_i}(\alpha)/\Phi_{2p_i}(\alpha)
                  \quad(1\le i\le m),\qquad a=\sum_{i=1}^m(p_i-1).
\]
The common denominator is the product of all \(\Phi_{2p_i}\), and each numerator replaces exactly one factor by \(\Phi_{p_i}\).
The column minima are zero and all degrees are \(a\).
Every equation \(P\mid\Phi_{p_i}F_0-\Phi_{2p_i}F_i\) has a nonzero difference by the degree argument above.
Counting \(F_0\) once gives minimum total log length \((m+1+o_{\kappa,m}(1))ah\).
Counting it in every equation gives \((2m+o_{\kappa,m}(1))ah\), whereas summing the separate minima in (3) gives \((2+o_{\kappa,m}(1))ah\).
The factor \(m\) in the latter comparison uses distinct denominator orders.
If all the quotients coincide, one optimal pair can be repeated, giving exactly the sum of the separate minima when the denominator is charged in every equation.

<a id="limits"></a>
## Limits for the Lehmer problem

Any sequence of integer polynomials with positive total log Mahler measures tending to zero supplies a sequence of such units.
Indeed, once the log measure is below \(\log 2\), the leading coefficient has absolute value one, and the same holds for the constant term after removing zero roots, by the root product.
By [multiplicativity of the Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) one can choose an irreducible monic factor of positive log measure at most the original one.
Its roots are nontorsion units and the degrees tend to infinity by Voutier's bound.

For any such sequence and any odd primes \(p\ge d^{1+\kappa}\), (3) gives genuine polynomial relations of residual degrees below \(d\) with log length sum \(o(p/d)\).
Their cost divided by \(2(p-1)\mu/d\) tends to one.
Thus a degree saving by itself leaves no contradiction with [C933 v3, (2)](Yin_C_G0933_v3.md#statement).
For a fixed number of quotients, (5) includes the cost of choosing the same polynomial multiplier and allows the residuals to depend on the entire input.
It imposes no prescribed coefficients, congruences, or rule for constructing the multiplier from an initial segment of the polynomial.
The bounds do not force a relation with unit residuals or decide whether such a shrinking sequence exists.
The high-order asymptotics leave orders comparable to \(d\) untreated.

## Assessment history

### Decision cost-of-common-denominators

| Field | Value |
| --- | --- |
| date | 2026-12-15T07:37 |
| status | proved |
| reason | The true image lattice and its ideal index give the scaled covolume bounds for the coupled representatives. The degree constraint and one common multiplier attain the finite and archimedean costs up to the stated errors. Their existence alone forces no saving over the primitive weight. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Nontorsion units, all embeddings, (1)–(3), uniformity, divisibility and nonidentity. |
| statement | [Pair cost](#pair-cost) | Admissible polynomials, valuation mass, median, empty products and arbitrary shifts and units. |
| statement | [Common denominator](#tuple) | One simultaneous multiplier and both bounds in (4). |
| statement | [Tuple costs](#tuple-cost) | Attainment, positive weights, offsets, denominator ideal, weighted gaps and constants. |
| statement | [High orders](#high) | Signed exponents, column normalization, both formulas in (5), fixed tuple size and invariances. |
| argument | [Inputs](#inputs) | Formula (6), source roles, earlier arguments and observation scope. |
| argument | [Lower bounds](#lower) | Valuation minima, norm direction, pointwise and individual estimates (7)–(8). |
| argument | [Image index](#index) | Full rank, integral kernel, quotient and suborder inequality (9). |
| argument | [Covolume](#volume) | Projection, determinant scaling, complex rows, (10)–(12), minima and coefficient conversion. |
| argument | [Optimization](#optimization) | Coercivity, both directions of the minimum identity, (4), general degree bound, (1) and medians. |
| argument | [Simultaneous cancellation](#orders) | Ideal and norm identities in (13), disjoint retained columns and both bounds in (14). |
| argument | [Archimedean profiles](#profiles) | Absolute error (15), uniform minimization, shifts, units, (2), (3) and nonzero differences. |
| argument | [Sharing the denominator](#simultaneous) | All coordinates in (16), degree savings, distinct primes and repeated quotients. |
| argument | [Lehmer scope](#limits) | Unit extraction, growing degree, conditional ratio and remaining restrictions. |
| dependency | [C933 v2](Yin_C_G0933_v2.md#statement) | Relative limits (1) for the original field, all admissible indices and unrestricted unit height. |
| dependency | [Degree and coefficients](Yin_C_G0933_v2.md#size) | Lower scale (4) and the coefficient length estimate in the proof of (5). |
| dependency | [Simple primes](Yin_C_G0933_v2.md#simple) | Exact order, valuation one, disjoint supports and bad characteristics. |
| dependency | [Selected v2 proof](Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) | Unchanged argument, adopted external inputs and R1812. |
| dependency | [C933 v3](Yin_C_G0933_v3.md#statement) | Inequality (2) for the residual degree and length comparison. |
| dependency | [Separation by order](Yin_C_G0933_v3.md#orders) | Retained and discarded valuations in the one-quotient calculation. |
| dependency | [Selected v3 proof](Yin_C_G0933_v3.md#decision-largest-cyclotomic-order) | Selection of the comparison and order calculation only. |
| dependency | [C345 v787](Yin_C_G0345_v787.md#kernel) | Unscaled projection of integral lifts as the source of the method. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root product, multiplicativity, total measure, absolute height and embedding multiplicities. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Integer prime orders and absolute norms including residue degrees. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Roots, degrees, monicity, integrality, irreducibility and divisor factorization. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Corollary 2 for nonzero nontorsion numbers of degree at least two. |
| dependency | [Sut21c](../literature/pdf/Sut21c.pdf#page=4) | Lecture 6, pp. 4–5, Definition 6.5, Propositions 6.6–6.7, Theorem 6.10 and Corollary 6.11 for norms and residue degrees. |
| dependency | [Module index](../literature/pdf/Sut21c.pdf#page=3) | Lecture 6, pp. 1 and 3–4, Definitions 6.1 and 6.5 and Theorem 6.4 over the integers. |
| dependency | [Euclidean minimum](../audits/literature/Hen02/Yin_U001.md#minima) | Successive minima in the span and the inscribed cube. |
| support | [R1812](../audits/reviews/Yin_R_G1812_v1.md#finding) | Independent review of v2, including (1), the primary triple statement, normalization and external comparison evidence. |
| support | [R1813](../audits/reviews/Yin_R_G1813_v1.md#finding) | Independent coverage of v3 (1)–(2) at the preceding scope. |
| support | [R562 v928](../audits/reviews/Yin_R_G0562_v928.md#finding) | Independent coverage of the unscaled kernel identity only. |
| support | [External evidence](../audits/literature/Ope26u/Yin_U001.md#evidence) | Scope of accepted source and comparison checks through R1812. |
| support | [Mah64](../literature/pdf/Mah64--reprint.pdf#page=2) | Lemma 1 and the Vandermonde application on pp. 257–258, for attribution. |
| support | [Observation rank](Yin_C_G0910_v16.md#observations) | Rational affine data on the reciprocal perturbations. |
| review | [R1821](../audits/reviews/Yin_R_G1821_v1.md#finding) | Independent whole-proof review of the finite estimates, simultaneous optimization and large-order comparison, with the adopted scope of C933 v2 and v3. |

## Current assessment

[Selected decision](#decision-cost-of-common-denominators)
