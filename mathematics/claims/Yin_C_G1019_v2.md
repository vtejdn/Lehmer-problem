---
author: Yin
---

# Integral recovery from a shifted quadratic and close pairs of conjugate traces

<a id="origin"></a>
## The inverse equation and the individual factor

I developed this project deduction as a research delegate for Sheng Yin on 31 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
In [S83](../strategies/Yin_S_G0083.md#mechanism) the cost of the cofactor matters when an integral polynomial recovers a trace from its image.
Here the inner map is \(X^2+aX\) and the only initial recovery hypothesis is equality of two orders.
The proof first locates the loss in the logarithmic sum on each Galois orbit of pairs.
A separate argument uses the reflection of the full equation to bound its measure from below in proportion to its degree.
The [power recovery example in C1005 v2](Yin_C_G1005_v2.md#orders) supplies the comparison at zero shift.

<a id="statement"></a>
## Necessary pair estimates and the measure of an inverse equation

Use natural logarithms and the [Haar probability convention of Den09 v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial with roots counted with multiplicity we use the [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001),
\[
 m\left(c\prod_j(X-z_j)\right)=\log|c|+\sum_j\log\max(1,|z_j|).
\]
Removing a monomial at zero preserves the circle integral, and the centered formula allows zeros on the circle.
For \(A\ne0\) write \(A^\sharp(z)=z^{\deg A}A(z+z^{-1})\).
Fix an integer \(a\) with \(1\le b=|a|\le4\), and put
\[
 f_a(X)=X^2+aX,\qquad r_a(X)=-a-X,\qquad
 d\sigma(x)=\frac{dx}{\pi\sqrt{4-x^2}}\quad(-2<x<2).
\]
Here \(\sigma\) is the arcsine probability on \([-2,2]\).
Define
\[
 \kappa_b=\int_{-2}^2\operatorname{arcosh}\bigl(\max(1,(b+x)/2)\bigr)\,d\sigma(x)>0,\qquad
 \rho_b=2\sigma([-b/2,2-b]).
\]
In particular \(\rho_4=0\) and for \(1\le b<4\),
\[
 \rho_b=\frac2\pi\left(\arcsin\frac{2-b}{2}+\arcsin\frac b4\right)>0.
\]

Let \(P\) run through a sequence of [monic strict records](Yin_C_G0933_v35.md#records) of degree \(2d\) with \(\mu=m(P)\to0^+\).
Thus \(\mu\) is the least positive total logarithmic measure among all nonzero integer polynomials of degree at most \(2d\), strictly smaller than the corresponding minimum through degree \(2d-1\).
For all sufficiently late terms write \(P=Q^\sharp\) with \(Q\) monic irreducible of degree \(d\) and roots \(t_i=\alpha_i+\alpha_i^{-1}\), one for each inverse pair of roots of \(P\).
Take \(t=t_1\) and suppose
\[
 \mathbb Z[t]=\mathbb Z[f_a(t)].
\]
Equivalently all \(U_{ij}=a+t_i+t_j\) with \(i\ne j\) are algebraic units.

There is a set \(M\) of disjoint unordered pairs of distinct indices with \(|U_{ij}|\le d^{-2}\) on \(M\) such that, for every Galois orbit \(\mathcal O\) of unordered pairs of distinct traces,
\[
 \sum_{\{i,j\}\in M\cap\mathcal O}\log\frac1{|U_{ij}|}
       =(\kappa_b+o(1))|\mathcal O|. \tag{1}
\]
The same matching works for all orbits, with an error tending to zero uniformly after division by \(|\mathcal O|\).
For \(1\le b<4\) we have
\[
 2|M|\le(\rho_b+o(1))d,\qquad
 \max_{i<j}\log\frac1{|U_{ij}|}\ge(\kappa_b/\rho_b-o(1))d. \tag{2}
\]
For \(b=4\) we have
\[
 |M|\ll\sqrt{d\log d},\qquad
 \max_{i<j}\log\frac1{|U_{ij}|}\gg\frac{d^{3/2}}{\sqrt{\log d}}. \tag{3}
\]

For any \(S\in\mathbb Z[X]\) put \(R(X)=S(f_a(X))-X\) and \(D=\deg R\).
There are \(c_b>0\) and \(D_b\ge2\) depending only on \(b\) such that, even without the record or recovery hypotheses,
\[
                 m(R^\sharp)\ge c_bD\qquad(D\ge D_b). \tag{4}
\]
If \(S(f_a(t))=t\) for the records above, then \(R=QH\) with \(H\in\mathbb Z[X]\setminus\{0\}\) and \(D=2\deg S\ge d\) eventually.
For every such inverse and all sufficiently late terms,
\[
 \begin{aligned}
 m(H^\sharp)&\ge c_bD-\mu,\\
 m(H^\sharp)&\gg d^{3/2}/\sqrt{\log d} &&(b=4).
 \end{aligned} \tag{5}
\]
There is no upper restriction on the degree of the inverse or the multiplicities of factors in \(H\).
All asymptotics along the sequence use \(d\to\infty\).

<a id="orders"></a>
## The order and its inverse at every trace

Apply [C933 v35, (9) and the ensuing descent](Yin_C_G0933_v35.md#records) at the [scope of R1890](../audits/reviews/Yin_R_G1890_v1.md#finding).
The degrees tend to infinity and eventually \(P\) is irreducible and reciprocal.
Its roots are nontorsion algebraic units and every positive power of each root has degree \(2d\).
Its \(2d\) roots split into distinct inverse pairs since neither \(1\) nor \(-1\) is a root.
Equal traces give the same pair by the quadratic equation \(z^2-t_i z+1=0\).
The coefficients of \(Q(X)=\prod_i(X-t_i)\) are Galois invariant algebraic integers and hence integers.
Transitivity on the traces gives irreducibility over \(\mathbb Q\).
Multiplication of the quadratic equations gives \(Q^\sharp=P\).

The order equality is equivalent to the existence of \(S\in\mathbb Z[X]\) with \(S(f_a(t))=t\) since the inclusion of the smaller order always holds.
This identity holds at every trace.
For \(i\ne j\), dividing the difference of the two identities by \(t_i-t_j\) gives \(1\) as \(U_{ij}\) times the integral polynomial divided difference of \(S\) evaluated at \(f_a(t_i),f_a(t_j)\).
Conversely let \(T\) be the integer matrix expressing \(1,f_a(t),\ldots,f_a(t)^{d-1}\) in the basis \(1,t,\ldots,t^{d-1}\).
Evaluation under the \(d\) embeddings and the Vandermonde determinant formula give
\[
 \det T=\prod_{i<j}\frac{f_a(t_j)-f_a(t_i)}{t_j-t_i}
       =\prod_{i<j}U_{ij}.
\]
If every factor is a unit the integer determinant is a unit, so these columns span \(\mathbb Z[t]\).

For any recovering \(S\), the polynomial \(R\) is divisible by the monic minimal polynomial \(Q\) over \(\mathbb Z\).
The exact identity \(R(r_a(X))-R(X)=X-r_a(X)\) shows \(R\) is nonconstant.
For a constant \(S\) we have \(D=1\), which precludes divisibility by \(Q\) when \(d\ge2\).
Otherwise \(D=2\deg S\).
Set
\[
 B_a(X)=\frac{Q(r_a(X))-Q(X)}{r_a(X)-X}\in\mathbb Z[X].
\]
Taking polynomial divided differences of \(R=QH\) before evaluation gives
\[
 -1=B_a(X)H(r_a(X))+Q(X)\frac{H(r_a(X))-H(X)}{r_a(X)-X}.
\]
At \(X=t_i\), the divided difference of \(Q\) is \(\prod_{j\ne i}(r_a(t_i)-t_j)\), by factoring \(Q(Y)\) by \(Y-t_i\).
This also evaluates the polynomial divided difference if \(r_a(t_i)=t_i\).
Thus for every \(i\),
\[
 B_a(t_i)H(r_a(t_i))=-1,\qquad
 H(r_a(t_i))=(-1)^d\prod_{j\ne i}U_{ij}^{-1}. \tag{6}
\]

<a id="sign"></a>
## Reduction to positive shifts

Write \(\tau=\operatorname{sgn}(a)\).
Then \(f_b(\tau X)=f_a(X)\) and \(r_b(\tau X)=\tau r_a(X)\).
Replace \(t_i,\alpha_i,Q,S\) by \(\tau t_i,\tau\alpha_i,\tau^d Q(\tau X),\tau S\), respectively.
The new lift of the trace polynomial is \(P(\tau z)\), which preserves strict minimality since degree and measure are unchanged.
The new pair factors are \(\tau U_{ij}\), with the same orbits of indices.
The new equation is \(\tau R(\tau X)\) and its cofactor is \(\tau^{1-d}H(\tau X)\).
Substituting \(\tau z\) in each lift and multiplying by a sign preserves its measure.
The transformation of \(R\) applies to arbitrary \(S\) as well.
Henceforth take \(a=b>0\).

<a id="disk"></a>
## A discriminant bound for two uses of the logarithm

For an algebraic unit \(\lambda\) of degree \(n\), let \(P_\lambda\) be its monic minimal polynomial and \(\lambda_1,\ldots,\lambda_n\) its distinct conjugates.
Use the [absolute logarithmic height in Smy08 v2, pp. 322–327](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), so \(h(\lambda)=m(P_\lambda)/n\).
Put
\[
 A_j=\max(1,|\lambda_j|),\qquad w_j=\lambda_j/A_j^2,\qquad
 \ell_\delta(u)=\max(0,\log(\delta/|u|))\quad(\delta>0,\ u\ne0).
\]
For \(0<r<1\) we claim
\[
 \begin{aligned}
 E_r+\sum_{j\ne k}\ell_{1-r}(\lambda_j-\lambda_k)
 &\le n\log\frac1{1-r}+2(n-1)m(P_\lambda)-\frac{n(n-1)}2\log r,\\
 E_r&=\sum_{m\ge1}\frac{r^m}{m}\left|\sum_j w_j^m\right|^2 .
 \end{aligned} \tag{7}
\]
Indeed \(|\lambda_j-\lambda_k|\le A_j A_k|1-w_j\overline{w_k}|\).
When the two moduli lie on opposite sides of one this is equality.
When both lie on the same side, the left side divided by \(A_jA_k\) is \(|w_j-w_k|\), and the difference of the squared bounds is \((1-|w_j|^2)(1-|w_k|^2)\).
For \(|u|\le1\) we have \(|1-ru|\ge1-r\) and
\[
 |1-ru|^2-r|1-u|^2=(1-r)(1-r|u|^2)\ge0.
\]
It follows for \(j\ne k\) that
\[
 |1-rw_j\overline{w_k}|\ge
 \frac{\sqrt r}{A_j A_k}\max(1-r,|\lambda_j-\lambda_k|).
\]
The absolutely convergent logarithm series identifies \(E_r\) with \(-\sum_{j,k}\log|1-rw_j\overline{w_k}|\).
The diagonal costs at most \(n\log(1/(1-r))\).
For the ordered off-diagonal terms use the last inequality and \(\sum_{j\ne k}\log|\lambda_j-\lambda_k|=\log|\operatorname{disc}P_\lambda|\ge0\).
The latter follows from separability and the nonzero integer discriminant.
This proves (7).

First take \(n\ge2\) and \(r=1-1/n\).
The first term gives \(r|\sum_j w_j|^2\le E_r\), with \(r\ge1/2\) and \(-\log r\le2/n\).
Since \(\sum_j|\log|\lambda_j||=2m(P_\lambda)\) by the unit norm and \(1-|w_j|\le|\log|\lambda_j||\), replacing \(w_j\) by \(\lambda_j/|\lambda_j|\) costs at most \(2h(\lambda)\) on average.
We obtain
\[
 \left|\frac1n\sum_j\frac{\lambda_j}{|\lambda_j|}\right|
 \ll \sqrt{\frac{\log(2n)}n+h(\lambda)}+h(\lambda). \tag{8}
\]

Next choose \(|\alpha_i|\ge1\) in each pair and put \(s_i=\log|\alpha_i|\), so \(\sum_i s_i=\mu\).
Use
\[
 t_i-t_j=(\alpha_i-\alpha_j)(\alpha_i-\alpha_j^{-1})/\alpha_i .
\]
For \(0<\delta<1/4\) the loss \(\ell_\delta(t_i-t_j)\) is at most \(s_i\) plus the two losses at cutoff \(\sqrt\delta\) on the differences in the numerator.
These ordered differences occur among the ordered off-diagonal terms for the \(2d\) original roots, with no repetition of ordered indices.
Applying (7) with \(r=1-\sqrt\delta\) and dropping \(E_r\) gives
\[
 \sum_{i\ne j}\ell_\delta(t_i-t_j)
   \ll d\log(1/\delta)+d\mu+d^2\sqrt\delta. \tag{9}
\]

<a id="orbits"></a>
## Joint degrees and angular characters on a pair orbit

Fix \(\{i,j\}\in\mathcal O\) and the ordered representatives \(\alpha_i,\alpha_j\).
For a unit, its height is the average positive logarithm under all embeddings of any containing number field, since each conjugate occurs equally often.
This gives subadditivity under multiplication and \(h(\lambda^p)=|p|h(\lambda)\) for integer \(p\), using the unit norm for inversion.
Both representatives have height \(\mu/(2d)>0\).
A relation \(\alpha_i^p\alpha_j^q=1\) would give \(|p|=|q|\).
If \(|p|>0\), this contradicts distinctness of the \(|p|\)-th powers of the \(2d\) roots, since \(\alpha_i\) differs from both \(\alpha_j\) and \(\alpha_j^{-1}\).
Clearing a torsion value proves the same exclusion for every nonzero pair of exponents.

Let \(N=[\mathbb Q(\alpha_i,\alpha_j):\mathbb Q]\).
The joint orbit has size \(N\) since the two images determine an embedding and every embedding extends to the splitting field.
The map to unordered trace pairs is equivariant and onto \(\mathcal O\), with equally many preimages over each pair.
There are at most two orders and two choices of root for each trace, so
\[
 |\mathcal O|\le N\le8|\mathcal O|\le4d(d-1).
\]
We use [Amoroso and Viada, AV12, published Corollary 1.6, p. 359](../audits/literature/AV12/Yin_U002.md#product) for the two multiplicatively independent numbers in this joint field.
We accept the stated bound using the [inspection of its hypotheses, height conventions and application to conjugates](../audits/literature/AV12/Yin_U002.md#argument).
That inspection traces the source deduction without a full audit of the proof.
It gives
\[
 \left(\frac{\mu}{2d}\right)^2\ge
 N^{-1}\bigl(1050\cdot 2^5\log(3N)\bigr)^{-36},
 \qquad |\mathcal O|\gg\frac{d^2}{(\log d)^{36}} \tag{10}
\]
since \(\mu\le1\) eventually.

For \(L=\lfloor d^{1/10}\rfloor\) and integers \(p,q\) with \(0<\max(|p|,|q|)\le L\), let \(\lambda=\alpha_i^p\alpha_j^q\) and \(n=\deg P_\lambda\).
This is a nontorsion algebraic unit, so \(h(\lambda)>0\).
Indeed if its height vanished all conjugates would have modulus one by the norm, and all powers would have bounded degree and bounded integral minimal polynomial coefficients, forcing repetition.
We have \(h(\lambda)\le L\mu/d\).
If \(n<2d\), strict minimality forces \(nL\mu/d\ge n h(\lambda)>\mu\).
In either case \(d/L\le n\le N\).
In the joint orbit each conjugate of \(\lambda\) occurs \(N/n\) times, by extension of embeddings.
Thus for the two arguments \(\theta,\phi\) of the ordered conjugates, the orbit mean of \(e^{\mathrm i(p\theta+q\phi)}\) has modulus
\[
                     \ll \sqrt{L\log d/d} \tag{11}
\]
by (8), uniformly in the chosen pair and exponents.
No independence of a larger tuple enters these estimates.

<a id="cutoff"></a>
## Truncation on the actual joint orbit

For \(J\ge2\) write
\[
 K_J(z)=1+2\operatorname{Re}\sum_{h=1}^{J-1}(1-h/J)z^h .
\]
On the unit circle this is the [Fejér kernel of Smy08 v2, §4.1, p. 325](../audits/literature/Smy08/Yin_U001.md#smy08-u001) with mean one, using twice the displayed cosine sum there and \(K=J-1\).
With \(D_k(z)=\sum_{h=0}^{k-1}z^h\), direct expansion gives
\[
 J K_J(z)=|D_J(z)|^2+(1-|z|^2)\sum_{k=1}^{J-1}|D_k(z)|^2.
\]
Indeed the terms telescope upon subtracting \(|zD_k(z)|^2=|D_{k+1}(z)-1|^2\).
This proves nonnegativity in the closed disk.
The geometric sum gives \(K_J(e^{\mathrm i u})\le\min(J,\pi^2/(Ju^2))\) for \(0<|u|\le\pi\).
Consequently its first absolute angular moment is \(O(\log J/J)\) by integrating on either side of \(1/J\).

Take \(\epsilon=d^{-1/20}\) and
\[
 F_\epsilon(\theta,\phi)=\log\max(\epsilon,|b+2\cos\theta+2\cos\phi|).
\]
Its supremum norm is \(O(\log d)\) and its Lipschitz constant is \(O(1/\epsilon)\) in the sum of circular distances.
Convolving in both variables with \(K_L\) against normalized angular measure changes it uniformly by \(O(\log L/(\epsilon L))\) by the moment estimate.
The convolution preserves the constant coefficient and has fewer than \(4L^2\) frequencies with both absolute exponents below \(L\).
Each coefficient has modulus \(O(\log d)\) by the supremum bound.
Hence the difference between the joint orbit mean and the Haar mean of \(F_\epsilon\) is
\[
 O\left(\frac{\log L}{\epsilon L}
       +L^2\log d\sqrt{\frac{L\log d}{d}}\right)=o(1) \tag{12}
\]
by (11).

Each coordinate separately is uniform over the \(2d\) roots because all embeddings of its field have equally many extensions.
For a root of modulus \(e^{\pm s_k}\) and argument \(\theta\), replacing its trace by \(2\cos\theta\) incurs an error at most \(2\sinh s_k\).
As \(s_k\le\mu\to0\), the mean error in the truncated logarithm for the two coordinates is \(O(\mu/(d\epsilon))\).
The trace test is invariant under exchange and inversion, so its joint orbit mean equals the uniform mean over \(\mathcal O\).

For the limiting integral, the image of normalized angular measure under \(2\cos\theta\) is \(\sigma\) by substitution.
At each \(x\in[-2,2]\), the integral of \(\log|b+x+2\cos\phi|\) is the measure of \(z^2+(b+x)z+1\).
The [root formula including circle zeros](../audits/literature/Den09/Yin_U001.md#root-formula-scope) gives \(\operatorname{arcosh}(\max(1,(b+x)/2))\), since \(b+x\ge-2\).
This is positive on \(x>2-b\).
The positive part of the logarithm is bounded by \(\log(b+4)\), and its negative part has integral at most the same bound at every \(x\) because the integral of the logarithm is nonnegative.
Thus the two-variable logarithm is absolutely integrable and the truncated Haar means tend to \(\kappa_b\).
We have proved, uniformly in \(\mathcal O\),
\[
 \frac1{|\mathcal O|}\sum_{\{i,j\}\in\mathcal O}
       \log\max(\epsilon,|U_{ij}|)=\kappa_b+o(1). \tag{13}
\]

<a id="matching"></a>
## Assigning the logarithmic loss to disjoint pairs

The product of \(U_{ij}\) over any \(\mathcal O\) is a rational algebraic unit by Galois invariance.
The logarithm of its modulus is zero, so (13) gives
\[
 \sum_{\{i,j\}\in\mathcal O}\ell_\epsilon(U_{ij})
       =(\kappa_b+o(1))|\mathcal O|.
\]
Process all unordered edges with \(|U_{ij}|<\epsilon\) together, in nondecreasing order of modulus with ties settled arbitrarily.
Accept an edge if neither endpoint has yet been used.
For each rejected edge choose one already matched endpoint \(i\), denote its partner by \(k\) and denote the other endpoint of the rejected edge by \(j\).
Then \(j\ne k\) and
\[
 |t_j-t_k|=|U_{ij}-U_{ik}|\le2|U_{ij}|,\qquad
 \ell_\epsilon(U_{ij})\le\ell_{2\epsilon}(t_j-t_k).
\]
The ordered pair \((j,k)\) determines \(i\) from the accepted matching and thus determines the rejected edge.
Consequently (9) at \(\delta=2\epsilon<1/4\) for large \(d\) bounds the loss over all rejected edges by
\[
 O(d\log d+d\mu+d^2\sqrt\epsilon)=o\bigl(d^2/(\log d)^{36}\bigr).
\]
Among the accepted edges keep only \(|U_{ij}|\le d^{-2}\), obtaining \(M\).
Each discarded accepted edge contributes at most \(2\log d\), and replacing the truncated loss on each retained edge by \(\log(1/|U_{ij}|)\) adds \(\log(1/\epsilon)\).
Together these changes cost \(O(d\log d)\) since at most \(d/2\) edges were accepted.
These global error bounds are \(o(|\mathcal O|)\) for every orbit by (10), proving (1).
Summing with the uniform error gives
\[
 \sum_{\{i,j\}\in M}\log\frac1{|U_{ij}|}
         =(\kappa_b+o(1))\frac{d(d-1)}2. \tag{14}
\]

The empirical measure of \(\operatorname{Re}t_i\) tends weakly to \(\sigma\).
Indeed the first angular marginal in (11) has all fixed nonzero Fourier means tending to zero.
Convolution with \(K_J\) approximates every continuous circle function uniformly as \(J\to\infty\), by uniform continuity and the kernel bound away from zero.
Taking \(d\to\infty\) first at fixed \(J\) proves angular convergence.
Projecting by \(2\cos\theta\) and using the uniform trace error \(2\sinh\mu=o(1)\) gives the assertion since each trace occurs twice.
Interval proportions converge at fixed endpoints by continuous upper and lower approximations, as \(\sigma\) has no atoms.

For each matched edge choose the endpoint with larger real part, breaking ties arbitrarily.
The sum of the two real parts is \(-b+O(d^{-2})\), and both are at least \(-2\cosh\mu\).
Thus the chosen real part belongs to \([-b/2-o(1),2-b+o(1)]\).
Distinct edges supply distinct chosen indices.
Enlarging the limiting interval by a fixed positive amount on each side and then letting this enlargement vanish gives \(|M|/d\le\rho_b/2+o(1)\).
Averaging (14) over the nonempty matching proves (2) for \(b<4\).

<a id="endpoint"></a>
## The endpoint at shift four

Suppose \(b=4\) and write \(\alpha_i=e^{s_i+\mathrm i\theta_i}\) with \(s_i\ge0\).
Let \(\Delta_i\in[0,\pi]\) be the circular distance from \(\theta_i\) to \(\pi\).
On a matched edge the real part of \(4+t_i+t_j\) gives
\[
 \begin{aligned}
 2(1+\cos\theta_i)+2(1+\cos\theta_j)
 &\le d^{-2}+2(\cosh s_i-1)+2(\cosh s_j-1),\\
 \Delta_i+\Delta_j&\ll d^{-1}+s_i+s_j .
 \end{aligned}
\]
Here \(1+\cos\theta_i=1-\cos\Delta_i\ge2\Delta_i^2/\pi^2\) and \(s_i\le1\) eventually.
Apply the notation of (7) to the \(2d\) original roots and label the chosen representatives first, so \(w_i=e^{-s_i+\mathrm i\theta_i}\) for \(1\le i\le d\).
Then \(|1+w_i|\le s_i+\Delta_i\).

Take \(J=\lfloor\sqrt d\rfloor\) and choose a sufficiently small fixed \(\eta>0\).
Except on at most \(\mu J/\eta\) edges we have \(s_i+s_j\le\eta/J\) by disjointness.
On every remaining edge, both endpoints satisfy \(|1+w_i|\le1/(4J)\) for all sufficiently large \(d\), by the preceding bounds.
For \(|z|\le1\) with \(|1-z|\le1/(4J)\), we have \(|1-z^h|\le h|1-z|\le1/4\) for \(1\le h<J\).
Thus \(K_J(z)\ge 3J/4\).
Using nonnegativity on the entire disk, take \(r=1-1/(2d)\) and apply Cauchy–Schwarz to the sum of the kernels over all roots.
By (7),
\[
 \sum_{\ell=1}^{2d}K_J(-w_\ell)
 \le2d+2\sqrt{E_r}\left(\sum_{h=1}^{J-1}h r^{-h}\right)^{1/2}
 \ll d+J\sqrt{d\log d}.
\]
Indeed \(r^{-J}\) is bounded and \(\mu\le1\).
Dividing by \(3J/4\) bounds the number of counted endpoints.
Adding back the exceptional edges gives \(|M|\ll\sqrt{d\log d}\).
Equation (14) now proves (3).

<a id="moments"></a>
## Reflection forces the odd moments to vanish at small measure per degree

We prove (4) for arbitrary \(S\) by contradiction.
Failure would give a sequence with \(D\to\infty\) and \(m(R^\sharp)=o(D)\), since the measure is nonnegative.
Write \(R(X)=c\prod_{j=1}^D(X-y_j)\), counting all multiplicities.
For \(y\in\mathbb C\), choose \(z\) with \(z+z^{-1}=y\) and \(|z|\ge1\), and set \(g(y)=\log|z|\).
The two roots of \(z^2-yz+1\) are reciprocal, so
\[
             \log|c|+\sum_j g(y_j)=m(R^\sharp)=o(D). \tag{15}
\]
Every summand is nonnegative since \(c\) is a nonzero integer.
Let \(u_j\) be the nearest point of \([-2,2]\) to \(y_j\).
Writing \(z=e^{g(y_j)+\mathrm i\theta}\) and comparing \(y_j\) with \(2\cos\theta\) shows
\[
             |y_j-u_j|\le 2\sinh g(y_j),\qquad |y_j|\le2e^{g(y_j)}.
\]
Put \(h=b/2\), \(v_j=u_j+h\), and \(W(X)=R(X-h)\).
Thus \(h-2\le v_j\le h+2\), \(|v_j|\le4\), and
\[
                        W(-X)-W(X)=2X. \tag{16}
\]

Fix any real \(A\ge10\).
For both signs we have in \(L^1([A,A+1],dx)\)
\[
 \frac1D\log|W(\pm x)|=\frac1D\sum_j\log|x\mp v_j|+o(1). \tag{17}
\]
For \(g(y_j)\le1\), the distance between \(\pm x-h-y_j\) and \(\pm x-v_j\) is at most \(3g(y_j)\), and both moduli are at least \(A-7\).
The resulting error is \(O(g(y_j))\) uniformly.
There are \(o(D)\) remaining roots by (15).
For each such root the positive part of \(\log|\pm x-h-y_j|\) is at most \(g(y_j)+O_A(1)\), and the negative part has integral at most \(\int_{-1}^1-\log|s|\,ds=2\) by projecting onto the real axis.
The projected log moduli are bounded in terms of \(A\).
Together with \(\log|c|=o(D)\) these estimates prove (17).

Choose \(x_D\in[A,A+1]\) where the sum of the two absolute errors in (17) is \(o(1)\), which is possible by integration.
Both projected averages are at least \(\log(A-4)>0\).
Thus both \(|W(x_D)|\) and \(|W(-x_D)|\) grow at least exponentially in \(D\), while their difference in modulus is bounded by \(2(A+1)\) by (16).
The two normalized logarithms therefore differ by \(o(1)\).
For \(M_k=D^{-1}\sum_j v_j^k\) we obtain the absolutely convergent expansion
\[
 o(1)=\frac1D\sum_j\log\frac{x_D-v_j}{x_D+v_j}
             =-2\sum_{\substack{k\ge1\\ k\ {\rm odd}}}\frac{M_k}{k x_D^k}.
\]
It follows in increasing order of odd \(k\) that \(M_k\to0\).
Indeed after multiplying by \(x_D^k\), all lower terms tend to zero at fixed \(A\) by induction, with no lower terms at \(k=1\).
The terms above \(k\) have absolute sum \(O_k(A^{-2})\) uniformly for \(A\ge10\), since \(|M_j|\le4^j\).
Thus \(\limsup_{D\to\infty}|M_k|\ll_k A^{-2}\), and letting \(A\to\infty\) proves the assertion.

Put \(q=2-h\ge0\), so \(v_j\ge-q\).
For each fixed \(\delta>0\) and positive odd \(k\),
\[
 \frac{\#\{j:v_j>q+\delta\}}D(q+\delta)^k\le M_k+q^k .
\]
The upper limiting proportion is at most \((q/(q+\delta))^k\) for every positive odd \(k\), hence zero.
Since \(q-h=2-b\), all but \(o(D)\) projected roots lie within any fixed positive distance of \([-2,2-b]\).
By (15) and the projection bound the same holds for the actual roots, including the case \(b=4\) where the interval is a point.

<a id="atoms"></a>
## An integer polynomial on the overlap

The interval \([-2,2-b]\) lies in \([-2,1]\).
On the latter interval take
\[
 G(X)=s(s-1)(s-2),\qquad s=X(X+1).
\]
Here \(-1/4\le s\le2\).
On \([-1/4,0]\) the product of the three absolute factors is at most \((1/4)(5/4)(9/4)=45/64\).
On \([0,2]\) the product equals \((s-1)^3-(s-1)\) before taking absolute values, giving maximum modulus \(2/(3\sqrt3)\).
Thus \(|G|\le45/64<1\) on the real interval.
By continuity there is a fixed complex neighborhood of \([-2,2-b]\) on which \(|G|\le\gamma<1\).

Remove from \(R\) all copies of each monic irreducible factor of \(G\) over \(\mathbb Q\) that divides \(R\).
These factors are integral since \(G\) is monic integral, and monic division leaves an integer polynomial \(R_0\) with leading coefficient \(c\).
The resultant
\[
 \operatorname{Res}(R_0,G)=\prod_{G(y)=0}R_0(y)=c^6\prod_{R_0(z)=0}G(z)
\]
is a nonzero integer since the first product is a Galois invariant algebraic integer and there is no common root.
The product equality follows by expanding the factors and using the even degree of \(G\).
In the product formula for this resultant each remaining root in the neighborhood contributes at most \(\log\gamma\) to its logarithmic modulus.
Only \(o(D)\) roots are outside, and their total positive contribution is \(o(D)\) by \(\log^+|G(y)|\le 6g(y)+O(1)\) and (15).
The leading term contributes \(6\log|c|=o(D)\).
It follows that
\[
 0\le \log|\operatorname{Res}(R_0,G)|
       \le(\deg R_0)\log\gamma+o(D),
\]
so \(\deg R_0=o(D)\).

The roots of \(G\) are the six real roots of \(X^2+X=j\) for \(j=0,1,2\), all in \([-2,1]\).
They are unchanged by projection.
Let \(E\) be the finite set of positive values \(|y+h|\) at these roots.
For \(e\in E\) let \(p_e^\pm\) be the multiplicity in \(R\) of \(-h\pm e\), divided by \(D\).
The roots outside the six values have total multiplicity \(o(D)\), so for each fixed positive odd \(k\),
\[
                 \sum_{e\in E}e^k(p_e^+-p_e^-)=M_k+o(1)=o(1).
\]
Using \(k=1,3,\ldots,2|E|-1\) gives \(p_e^+-p_e^-=o(1)\) for every \(e\), since after factoring out the nonzero \(e\) from each column the matrix is Vandermonde in the distinct \(e^2\).
By (16) the two values at \(\pm e\) cannot both vanish, so \(p_e^++p_e^-=o(1)\).
At the center \(R'(-h)=-1\), because \(f_b'(-h)=0\), and hence its root multiplicity is at most one.
This accounts for only \(o(D)\) roots in total, a contradiction.
This proves (4).

<a id="cofactor"></a>
## The cost of the cofactor for every inverse

For recovery, \(D\ge d\to\infty\), so the threshold in (4) applies uniformly over the choices of \(S\) once \(d\ge D_b\).
Since \(R^\sharp=Q^\sharp H^\sharp\) and \(Q^\sharp=P\), additivity gives the first inequality in (5).
In particular \(m(H^\sharp)\ge c_bD/2\) eventually.

For \(b=4\), choose an edge realizing the maximum in (3).
All \(|U_{ik}|\) are bounded above by a fixed constant since \(|t_i|\le2\cosh\mu\).
At either endpoint \(i\) of the chosen edge \(\{i,j\}\), (6) gives
\[
 \log|H(r_a(t_i))|
 \ge\log(1/|U_{ij}|)-O(d)\gg d^{3/2}/\sqrt{\log d}.
\]
For any \(x\) in a fixed bounded disk, factoring \(H\) and using \(|x-y|\le(|x|+2)e^{g(y)}\) gives
\[
 \log|H(x)|\le m(H^\sharp)+(\deg H)\log(|x|+2).
\]
This holds also for constant \(H\).
Here \(x=r_a(t_i)\) stays bounded and \(\deg H\le D\le2m(H^\sharp)/c_b\) eventually.
Combining the two bounds proves the second inequality in (5).

<a id="examples"></a>
## Finite recovery and the zero shift

For \(b=1,3\) take \(Q=X^2+2X-1\).
For \(b=2,4\) take \(Q=X^2+3X+1\).
In both cases write \(Q=X^2+pX+q_0\).
At a root \(t\) we have \(f_b(t)=(b-p)t-q_0\) with \(b-p=\pm1\).
Thus \(S(Y)=(b-p)(Y+q_0)\) recovers \(t\) and \(R=(b-p)Q\).
There is just one unordered pair and \(U_{12}=b-p\).

The trace roots are \(-1\pm\sqrt2\) and \((-3\pm\sqrt5)/2\), respectively.
Each trace polynomial is irreducible of degree two, with one root below \(-2\) and the other strictly between \(-2\) and \(2\).
The trace field is totally real and the latter embedding makes \(z^2-tz+1\) have no real root.
Hence that quadratic has no root in the trace field.
Since \(t=z+z^{-1}\), adjoining a root gives degree four over \(\mathbb Q\), proving irreducibility of the monic reciprocal lift.
Its constant term is one, so all roots are algebraic units.
The trace below \(-2\) gives two negative reciprocal roots and the other trace gives two roots on the unit circle.
Thus exactly one root \(\alpha\) has modulus greater than one.
For every \(k\ge1\) only \(\alpha\) among its conjugates maps to \(\alpha^k\) by the \(k\)-th power map.
The number of such conjugates is \([\mathbb Q(\alpha):\mathbb Q(\alpha^k)]\) by separability and extension of embeddings, so every power retains degree four.
These two positive total measures have a positive minimum.
The [sign change](#sign) gives the negative shifts.

At \(a=0\) define \(C_0=2,\ C_1=X,\ C_{k+1}=XC_k-C_{k-1}\), so \(C_k(z+z^{-1})=z^k+z^{-k}\) by induction.
For each sufficiently large positive multiple \(N\) of six take \(S(Y)=C_N(Y-2)-1\).
Since \(C_N(X^2-2)=C_{2N}(X)\), the equation has degree \(2N\) and
\[
 R^\sharp(z)=z^{4N}-z^{2N+1}-z^{2N}-z^{2N-1}+1=G_{2N}(z).
\]
Its supremum norm on the unit circle is at most five, so \(m(R^\sharp)\le\log5\).
For the unique real root greater than one, [C1005 v2, (1)](Yin_C_G1005_v2.md#statement) at the [scope of R3020](../audits/reviews/Yin_R_G3020_v1.md#finding) gives a monic irreducible reciprocal minimal polynomial of degree comparable to \(N\) and total measure bounded away from zero.
Every positive power of the root retains this degree.
Its trace satisfies \(S(t^2)=t\).
Thus a zero shift permits recovery with bounded total measure of the full equation in growing degree.
The integral defining \(\kappa_b\) at \(b=0\) vanishes and the reflected overlap is the entire segment.

<a id="limits"></a>
## The remaining upper estimate

The matching estimates require the simultaneous units, and the bound on the full equation leaves open how large its cofactor can be.
In particular the argument does not exclude order equality on a shrinking sequence.
For a specific opposing test at \(|a|=4\), let \(V\) be the unique inverse of \(B_a\) modulo \(Q\) of degree below \(d\) under order equality.
Equation (6) and monic division give this integral representative by reducing \(-H(r_a(X))\) modulo \(Q\), with uniqueness since \(B_a\) is invertible there.
The proof of (5) forces \(\max_i\log|V(t_i)|\gg d^{3/2}/\sqrt{\log d}\).
A bound \(O(d\log d)\) for these same values on such records would contradict this consequence.
The estimates above leave this upper bound open.
The unrestricted question would also need a reason for records to admit the prescribed recovery or an argument covering the records without it.

## Assessment history

### Decision quadratic-recovery

| Field | Value |
| --- | --- |
| date | 2026-12-31T13:06 |
| status | proved |
| reason | I adopt (1) through (5) with their separate quantifiers and the comparisons after R3119. I checked the divided difference and sign change, the orbit degree estimates and moving cutoff, the charging of each discarded pair to a distinct ordered difference, and the extra endpoint restriction. I checked that (4) uses only the reflection and integrality with growing total degree and that (5) applies to every recovering inverse. Neither estimate excludes the existence of an inverse without an opposing upper bound for its actual cost. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1019 v2](#statement) | For each of the four nonzero absolute shifts through four, equality of orders on shrinking records requires a single matching carrying the logarithmic loss on each pair orbit. Every sufficiently large integral inverse equation has measure at least proportional to its degree. At absolute shift four there is an additional lower bound on the cofactor. |
| argument | [Integral recovery](#orders) | Vandermonde determinant and evaluation of the cofactor. |
| argument | [Negative shifts](#sign) | Change of trace variable. |
| argument | [Discriminant](#disk) | Reflected energy and logarithmic losses at close points. |
| argument | [Pair orbits](#orbits) | Independence and estimates for angular characters. |
| argument | [Moving truncation](#cutoff) | Convergence on every orbit. |
| argument | [Disjoint pairs](#matching) | Charging omitted edges and bounding the matched mass. |
| argument | [Shift four](#endpoint) | Control near the endpoint by a positive kernel. |
| argument | [Reflection](#moments) | Odd moments of the projected roots. |
| argument | [Integral obstruction](#atoms) | Small polynomial on the overlap and elimination of atoms. |
| argument | [All inverses](#cofactor) | Upper estimate at a reflected trace and lower bounds on the measure. |
| argument | [Boundary](#examples) | Finite examples and a zero shift. |
| argument | [Scope](#limits) | Unproved upper estimate and simultaneous units. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records and powering. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Probability integral. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Leading coefficient convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen comparison. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Orbit height. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-u001) | Source scope. |
| dependency | [AV12 U002](../audits/literature/AV12/Yin_U002.md#product) | Product bound on the heights of two representatives. |
| dependency | [AV12 U002](../audits/literature/AV12/Yin_U002.md#argument) | Quantitative use of the product estimate. |
| dependency | [C1005 v2](Yin_C_G1005_v2.md#orders) | Recovery for the comparison at zero. |
| dependency | [C1005 v2](Yin_C_G1005_v2.md#statement) | Positive measure family. |
| support | [R1890](../audits/reviews/Yin_R_G1890_v1.md#finding) | Strict record review. |
| support | [R3020](../audits/reviews/Yin_R_G3020_v1.md#finding) | Power order example review. |
| review | [R3119](../audits/reviews/Yin_R_G3119_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-quadratic-recovery)
