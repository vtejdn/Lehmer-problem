---
author: Yin
---

# Small conjugate angles and interior values of Salem polynomials after cyclotomic division

<a id="origin"></a>
## Two tests for the spatial bound

On 1 January 2027 UTC I developed these arguments for Sheng Yin in the [investigation of the spatial block](../strategies/Yin_S_G0084.md#bounds) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The starting point is [C1020 v3, (4)](Yin_C_G1020_v3.md#statement) and its [two proposed tests on the Salem polynomial itself](Yin_C_G1020_v3.md#limits).
For bounded exterior root, either a conjugate angle of order \(o(1/d)\) or an interior value of order \(o(d^{-2})\) at the specified fixed point would exclude a uniform spatial entry bound for the integral direct sums there.
The first argument below controls both quantities when a multiple with few terms exists.
The second tests products of complete grids in a construction of Gross and McMullen and isolates a question about deleting selected roots of unity.

<a id="statement"></a>
## Bounds for the minimum and a conditional construction

Use the [Salem polynomial convention of C1020 v3](Yin_C_G1020_v3.md#statement).
Thus \(S\) is monic, irreducible, reciprocal and integral, and its only roots off the unit circle are a real pair \(\lambda,\lambda^{-1}\) with \(\lambda>1\).
Write \(d=\deg S\).
For a polynomial \(W\) let \(\#W\) count its nonzero coefficients.

Fix an integer \(s\ge2\) and a real number \(\Lambda>1\).
Suppose \(1<\lambda\le\Lambda\) and there exist an integer \(e\ge1\) and a monic product \(C\) of cyclotomic polynomials, possibly empty, such that
\[
                        W=C S^e,\qquad \# W\le s.                      \tag{1}
\]
All multiplicities are included in (1).
The degree of \(C\) is unrestricted.
Equivalently one can start with a rational Laurent polynomial of at most \(s\) terms having exactly \(S^e\) as its monic noncyclotomic part after removal of a monomial and a scalar.
Then
\[
 \begin{aligned}
 |\theta|&\gg_{s,\Lambda} d^{-1}
      &&(-\pi\le\theta\le\pi,\ S(e^{i\theta})=0),\\
 |S(x_0)|&\gg_{s,\Lambda,x_0}1
      &&(0<x_0<1/\Lambda).
 \end{aligned}                                                       \tag{2}
\]
These estimates apply in particular to the [three interlacing classes of C914 v3](Yin_C_G0914_v3.md#interlacing-boundary) under the hypotheses there.
The degree and both estimates refer to the irreducible polynomial after division by the entire cyclotomic part and removal of the exponent \(e\).

For the second assertion put
\[
 V_n(2\cos t)=\frac{\sin(nt)}{\sin t}\quad(0<t<\pi),\qquad n\ge1.
\]
These are the Chebyshev polynomials \(U_{n-1}(y/2)\) in the variable \(y\).
Indeed \(V_1=1,\ V_2=y,\ V_{n+1}=yV_n-V_{n-1}\), so they are monic integral of degree \(n-1\).
For a monic integral polynomial \(B\) of even degree \(b\) with all roots in \((-2,2)\) and an integer \(a\ge3\), write
\[
 F(y)=(4-y^2)(a-y)B(y),\qquad R(y)=F(y)-1,\qquad
 D=b+3,\qquad S_B(z)=z^D R(z+z^{-1}).                               \tag{3}
\]
Suppose \(B=\prod_{i=1}^{r}V_{n_i}\) with integers \(n_i\ge2\), allowing repetitions and common roots.
If \(R\) has \(b+2\) distinct roots in \((-2,2)\), then \(r\) is bounded in terms of an upper bound for \(a\).
In this case \(S_B\) is itself a Salem polynomial.
Consequently all Salem outputs of (3) from these complete grids with \(\lambda\le\Lambda\) satisfy (2) with constants depending only on \(\Lambda\) and, for the second estimate, \(x_0\).
When \(b=4k-2\), these outputs have \(d=8k+2,\ S_B(1)=-1,\ S_B(-1)=1\).

For a conditional test of the angle estimate required by C1020 v3, suppose along even \(N\to\infty\) there are monic integral polynomials \(Q_N\) of odd degree \(m_N=o(N)\) dividing \(V_N\) and containing the traces of all primitive \(2N\)-th roots among their zeros.
Let \(I\) run over the open intervals between consecutive zeros of \(\sin t\,Q_N(2\cos t)\) in \([0,\pi]\), with \(0,\pi\) included as zeros.
Suppose
\[
           \inf_N\ \min_I\ \max_{t\in I}
                     |\sin t\,Q_N(2\cos t)|>0.                       \tag{4}
\]
Then one fixed \(a\ge3\) in (3) with \(B=Q_N^2\) gives irreducible Salem polynomials of degree \(d=4m_N+6\equiv2\pmod8\), having the stated endpoint values, \(\lambda<a+1\), and a positive conjugate angle below \(\pi/N=o(1/d)\).
This includes the proposed test with \(Q_N(-y)=-Q_N(y)\), for which the parity of the degree is automatic.
The existence of such a sequence satisfying (4) remains open here.

<a id="values"></a>
## A uniform lower bound at an interior point

Write \(\nu\) for Haar probability on the unit circle.
Use natural logarithms, \(m(P)=\int\log|P|\) on the appropriate torus with Haar probability, and \(M(P)=\exp m(P)\) as in [Den09 v1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial \(P(z)=c\prod_i(z-\alpha_i)\) we use the [one-variable deduction](../audits/literature/Den09/Yin_U001.md#root-formula-scope) from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001),
\[
                  m(P)=\log|c|+\sum_i\log\max(1,|\alpha_i|).
\]
Multiplicity is retained, circle zeros have integrable logarithms, and multiplication by a Laurent monomial leaves the integral unchanged.

Put \(\log^\pm t=\max(0,\pm\log t)\) for \(t>0\), with \(\log^+0=0\) and \(\log^-0=+\infty\).
The [boundary estimate for a complete multiple in C914 v3](Yin_C_G0914_v3.md#torsion-nodes) gives
\[
         \int\log^+|S|\,d\nu
            \le \log\Lambda+(s-1)\log 2+K_s/2=B_0,                  \tag{5}
\]
where \(B_0\) denotes the displayed upper bound and \(K_s\) is the [bound in C345 v330, (1)](Yin_C_G0345_v330.md#statement).
Indeed (1) gives \(e(\log|S|-m(S))=\log|W|-m(W)-\log|C|\) almost everywhere.
The [centered estimate in C912 v2, (4)](Yin_C_G0912_v2.md#centered-logs) bounds the integral of the positive part of \(\log|W|-m(W)\) by \((s-1)\log 2\).
The integral of \(\log^-|C|\) is at most \(K_s/2\) since \(m(C)=0\).
Use \(e\ge1\) and \(m(S)=\log\lambda\) to obtain (5).

Choose \(x_0<r_0<1/\Lambda\).
The same upper bound (5) holds on radius \(r_0\).
In fact \(\log^+|S(z)|=\int\log|S(z)-w|\,d\nu(w)\) by the linear factor formula.
For fixed \(w\) the mean of \(\log|S(z)-w|\) on radius \(r_0\) is at most its mean on radius one, since each root \(\alpha\) contributes \(\log\max(r_0,|\alpha|)\) on the smaller circle.
Both integrations can be interchanged since the positive part is bounded on these compact sets and the mean in \(w\) is nonnegative, bounding the integral of the negative part as well.

The disk \(|z|\le r_0\) contains no zero of \(S\), since the smallest root modulus is \(\lambda^{-1}\ge1/\Lambda\).
The mean of \(\log|S|\) on its boundary is \(\log|S(0)|=0\), so the mean of \(\log^-|S|\) there is at most \(B_0\).
The [zero-free Poisson formula in Hay59, Part I, §1.2, p. 2](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
 \log|S(x_0)|=\int\frac{r_0^2-x_0^2}{|r_0 z-x_0|^2}\log|S(r_0 z)|\,d\nu(z)
      \ge -\frac{r_0+x_0}{r_0-x_0}B_0 .
\]
This proves the second estimate of (2).

<a id="factor"></a>
## Selecting one fixed Laurent factor

Assume the first estimate in (2) fails.
By complex conjugation there is a sequence as in (1) with \(S_j(e^{i\theta_j})=0,\ 0<\theta_j\le\pi\) and \(d_j\theta_j\to0\).
Here \(d_j\to\infty\), since for bounded degree the root bound \(\Lambda\) bounds all integral coefficients and no \(S_j\) vanishes at one.
Pass to a subsequence with \(\lambda_j\to\lambda_*\in[1,\Lambda]\).

By the [multiplicity bound in C345 v330](Yin_C_G0345_v330.md#multiplicity), \(e_j\le s-1\) and each cyclotomic factor of \(W_j\) has multiplicity at most \(s-1\).
The indexed coefficient inequality of [Akhtari and Vaaler, AV19 v1, Theorem 1.1, p. 2](../audits/literature/AV19/Yin_U001.md#av19-u001) applies to the ordered nonzero terms of \(W_j\).
It gives
\[
           \|W_j\|_1\le 2^{s-1}M(W_j)
                        =2^{s-1}\lambda_j^{e_j}
                        \le 2^{s-1}\Lambda^{s-1},
\]
where the norm is the sum of absolute coefficients.
The one-variable argument is also given in [C912 v2](Yin_C_G0912_v2.md#centered-logs).
We may therefore fix the number \(l\) of terms and their ordered integer coefficient list along a subsequence.

Let \(k_j\in\mathbb Z^l\) list the exponents and consider the maps \(\pi_j(c)=c\cdot(1,k_j)\) on \(\mathbb Z^{l+1}\).
By successively taking subsequences for the countably many \(c\) and then taking a diagonal subsequence, each \(\pi_j(c)\) is eventually constant or tends to infinity in absolute value.
Indeed a bounded subsequence of integers has a constant subsequence.
Let \(L\) be the subgroup of eventual zero relations.
The maps \(\pi_j\) eventually vanish on all of \(L\) simultaneously since \(L\) is finitely generated.
The quotient \(\Gamma=\mathbb Z^{l+1}/L\) is torsion-free since \(h\pi_j(c)=0\) for \(h\ne0\) implies \(\pi_j(c)=0\).
Here we use [Hun74, IV.6.1 and IV.6.5, pp. 218–221](../audits/literature/Hun74/Yin_U005.md#main-proof-chain) for subgroups of finite rank free modules and finitely generated torsion-free modules over \(\mathbb Z\).

The image of the first basis vector is primitive in \(\Gamma\), since its value under every induced map is one.
In a free basis its coordinates have greatest common divisor one, so integer elementary operations extend it to a basis.
In this basis the induced maps are given by \((1,n_j)\) with \(n_j\in\mathbb Z^\ell\), and
\[
           |b\cdot n_j|\longrightarrow\infty
                    \qquad(0\ne b\in\mathbb Z^\ell).                 \tag{6}
\]
Indeed an eventual constant would give a relation with the first basis vector.
Represent each of the original \(l\) exponent coordinates by its image in this basis.
The fixed sum of the corresponding Laurent monomials with the chosen coefficient list specializes at \((x,Y)=(x,x^{n_j})\) to \(W_j(x)\).
Here \(Y=(Y_1,\ldots,Y_\ell)\), \(Y^b=\prod_iY_i^{b_i}\), and \(x^v=(x^{v_1},\ldots,x^{v_\ell})\) for a vector \(v\).

Factor this fixed sum into primitive integral Laurent factors irreducible over \(\mathbb Q\), up to a sign and a monomial.
The sum has a coefficient one by monicity of \(W_j\).
For the content argument of [Gauss's lemma, Hun74, III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products), clear monomials and choose each factor primitive over \(\mathbb Z\).
Their product stays primitive since its reduction modulo each prime is a product of nonzero polynomials over a field.
The rational scalar relating two primitive integer polynomials is a sign, by clearing its denominator in lowest terms.
By (6) distinct monomials in each of these finitely many factors specialize to distinct powers for all sufficiently large \(j\).
Remove the lowest power of \(x\) in each specialization.
The resulting polynomials have product \(\pm W_j\) since \(W_j(0)\ne0\).
Each has both leading and constant coefficients of absolute value one, by the two end coefficients of the product.

Some fixed irreducible Laurent factor \(P\) supplies \(S_j\) along a subsequence.
Its normalized specialization \(T_j\) consequently has the exact factorization
\[
 T_j=\pm C'_j S_j^f,\qquad
 1\le f\le e_j,\qquad D_j=\deg T_j\ge d_j,                           \tag{7}
\]
with \(f\) fixed after extraction and \(C'_j\) a monic cyclotomic product.
This uses unique factorization over \(\mathbb Q\) in one variable and the [cyclotomic irreducibility statement in Bel17, pp. 6–7](../audits/literature/Bel17/Yin_U001.md#bel17-u001).
Any other noncyclotomic factor would also divide \(W_j\), contrary to (1).

<a id="degree"></a>
## Loss in the degree of the selected factor

We claim that
\[
                  \deg C'_j=o(D_j),\qquad D_j\sim f d_j.             \tag{8}
\]
The term count of \(T_j\) is fixed.
By [C345 v330, torsion zero sets](Yin_C_G0345_v330.md#cosets), its distinct torsion roots form a union of boundedly many sets \(z_j\mu_{g_j}\), where \(\mu_g\) denotes the group of \(g\)-th roots of unity and \(z_j\) is torsion.
Each such set consists entirely of zeros.
The [same multiplicity bound](Yin_C_G0345_v330.md#multiplicity) bounds their multiplicities by the term count minus one.
Thus failure of the first assertion along a subsequence supplies one such set of size \(g_j\gg D_j\).

Write \(X=(x,Y)\) and \(P(X)=\sum_\alpha c_\alpha X^\alpha\).
Partition its exponents by the residues of \(k_{\alpha,j}=\alpha\cdot(1,n_j)\) modulo \(g_j\).
At \(z_j\omega\) for every \(\omega\in\mu_{g_j}\) the sum vanishes, since the monomial used in normalization is nonzero there.
Multiplying by the inverse of each residue character and averaging over \(\omega\) gives
\[
                   \sum_{\alpha\in E}c_\alpha z_j^{k_{\alpha,j}}=0
\]
for each block \(E\).
Every block therefore has at least two elements.
Pass to a subsequence fixing the partition and each integer \((k_{\alpha,j}-k_{\beta,j})/g_j\) within a block, possible since its absolute value is at most \(D_j/g_j\).
For any two nonzero within-block differences \(u,u'\), even from different blocks, write their specialized differences as \(hg_j,h'g_j\).
Both \(h,h'\) are nonzero.
The vector \(h'u-hu'\) evaluates to zero for all these \(j\), hence vanishes by (6) and the constant coordinate.
All within-block differences thus belong to the same rank-one group \(\mathbb Z v_0\) for a primitive integral vector \(v_0\).

Each block sum in \(P\) has the form \(X^{\alpha_E}G_E(X^{v_0})\) for an integral Laurent polynomial \(G_E\).
Fixing one of the chosen indices \(j\) gives the common torsion zero \(z_j^{v_0\cdot(1,n_j)}\) of all \(G_E\).
Its minimal polynomial \(\Phi\) divides every \(G_E\) in the rational Laurent ring.
Thus the nonunit \(\Phi(X^{v_0})\) divides \(P\).
Irreducibility makes \(P\) an associate of this factor.
Its specializations for large \(j\) have only torsion zeros off zero since \(v_0\cdot(1,n_j)\ne0\).
This contradicts (7), proving (8).
The original multiple \(W_j\) can have much larger degree than \(T_j\).

<a id="cone"></a>
## One-variable sections with all roots on the circle

Group \(P\) by the exponents of \(Y\).
After a subsequence and multiplication by a fixed monomial write
\[
  P(x,Y)=\sum_{i=0}^h A_i(x)Y^{b_i},\qquad
  b_0=0,\qquad 0<b_1\cdot n_j<\cdots<b_h\cdot n_j .
\]
There are at least two groups since \(D_j\to\infty\).
By (6) each successive gap tends to infinity.
Choose the power of \(x\) in the monomial so that \(A_0\) is a polynomial with lowest exponent zero.
The other \(A_i\) may be Laurent polynomials.
If \(p_h\) is the highest exponent of \(A_h\), then for large \(j\)
\[
 \begin{gathered}
 T_j(x)=P(x,x^{n_j}),\qquad D_j=b_h\cdot n_j+p_h,\\
 |A_0(0)|=|[x^{p_h}]A_h|=1 .
 \end{gathered}                                                       \tag{9}
\]
These equalities follow because the groups have fixed finite widths and are eventually disjoint in the displayed order.

On compact subsets of the open unit disk \(T_j\to A_0\) and \(x^{D_j}T_j(1/x)\to x^{p_h}A_h(1/x)\) uniformly, since all other exponents tend to positive infinity after the respective normalizations.
Both limits are nonzero polynomials with unit constant coefficient.
Each of the two sequences has precisely \(f\) roots inside the disk counted with multiplicity, all at \(\lambda_j^{-1}\).
We use [Rouché's theorem in the 14 May 2023 notes Sha23, Corollary 7.44, pp. 83–84](../audits/literature/Sha23/Yin_U001.md#rouche-disk) with its disk and multiplicity convention.
On a small circle around any interior limit zero avoiding the other zeros, the uniform error is eventually smaller than the positive minimum modulus of the limit.
If \(\lambda_*>1\), this leaves only \(\lambda_*^{-1}\) as a possible interior zero.
Both limits vanish there by uniform convergence on a compact neighborhood containing \(\lambda_j^{-1}\) for large \(j\).
The same comparison on a small circle around that point gives multiplicity \(f\).
If \(\lambda_*=1\), there are no interior limit zeros.
The centered root formula, including possible circle zeros, now gives
\[
                       m(A_0)=m(A_h)=f\log\lambda_* .                \tag{10}
\]
Reversal and the monomial factor preserve the integral for \(A_h\).

We use [Lawton's theorem as stated in Den09 v1, Theorem 14, p. 12](../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) at the inspected statement level, including torus zeros.
For a fixed complex Laurent polynomial it gives convergence of the multiplicative measures if the least sup norm of a nonzero integral relation on the specialization vector tends to infinity.
For \((1,n_j)\) this follows from (6) by excluding each of the finitely many nonzero relations of any bounded norm.
Taking logarithms gives \(m(P)=\lim_j m(T_j)=f\log\lambda_*\).
The original proof of Lawton's theorem is outside the source inspection.

Consider the open cone
\[
   \mathcal K=\{w\in\mathbb R^\ell\mid
                  0<b_1\cdot w<\cdots<b_h\cdot w\}.
\]
It contains \(n_j\) for all large \(j\).
For each integral \(v\in\mathcal K\) put \(H=b_h\cdot v\).
For \(|x|=1\) and \(Y\in\mathbb T^\ell\), the polynomial
\[
                  p_{x,Y}(u)=P(x,Yu^v)
\]
has degree \(H\), constant coefficient \(A_0(x)\) and leading coefficient \(A_h(x)Y^{b_h}\) whenever both coefficients are nonzero.
Products of vectors here and below are coordinatewise.
The integral of \(m(p_{x,Y})\) over \(x,Y\) equals \(m(P)\) by invariance under \(Y\mapsto Yu^v\) for \(|u|=1\) and integrability of the logarithm.
The differences of \(m(p_{x,Y})\) from \(\log|A_0(x)|\) and from \(\log|A_h(x)|\) are nonnegative almost everywhere.
They count respectively the interior and exterior logarithmic contributions.
Both have integral zero by (10), so almost every section has all its roots on the unit circle.

In these sections the elementary symmetric sums give
\[
        |A_i(x)|\le \binom{H}{b_i\cdot v}|A_0(x)|,\qquad
        |A_0(x)|=|A_h(x)|.
\]
Continuity gives the same relations for every \(|x|=1\).
A zero of either extreme coefficient there would be a common algebraic zero of all the \(A_i\).
Its minimal polynomial in \(x\) would divide \(P\), contradicting irreducibility since \(h\ge1\).
The degree and nonzero constant coefficient therefore persist for every pair \(x,Y\) on the tori.
Any zero off the circle would persist in a small disk disjoint from the circle for all nearby parameters by the same strict boundary comparison.
This contradicts the almost everywhere conclusion.
We have proved the assertion for every integral \(v\in\mathcal K\).

<a id="annulus"></a>
## Comparing the moduli near the circle

Fix one integral \(v\in\mathcal K\) for the rest of the proof.
Choose \(0<\rho<1\) such that \(A_0,A_h\) have no zeros on a neighborhood of \(\rho\le |x|\le1\).
There is a constant \(c\ge0\), independent of \(Y\in\mathbb T^\ell\), such that all roots \(u\) of \(p_{x,Y}\) satisfy
\[
             r^c\le |u|\le r^{-c}\qquad(\rho\le |x|=r\le1).          \tag{11}
\]

In fact the roots and their reciprocals on \(|x|=\rho\) have a common bound \(B_1\ge1\).
Dividing by the leading coefficient bounds the monic coefficients uniformly by compactness, and for modulus at least one the root equation bounds the modulus by the sum of the lower coefficient moduli.
Reversal gives the reciprocal bound.
For each fixed \(Y\) the power sums \(s_k(x)\) of the \(H\) roots with multiplicities, and likewise those of the reciprocals, are holomorphic in this annulus and across its two boundaries.
This follows by symmetry from the monic coefficients of the polynomial and its reversal, including at multiple roots.
For \(k\ge1\) their moduli are at most \(H B_1^k\) on the inner boundary and \(H\) on the outer one.

We use the three circles comparison attributed to Hadamard in [MRV07, report A502, Theorem 1.1, p. 3](../audits/literature/MRV07/readme.md#circles).
Here is the annulus argument for the required bound, as in [C345 v940](Yin_C_G0345_v940.md#rates).
Set \(c=\log B_1/\log(1/\rho)\).
For positive integers \(q\) choose integers \(p\) with \(p/q\to ck\).
Apply the [maximum modulus principle, Sha23, Corollary 7.52, p. 88](../literature/pdf/Sha23.pdf#page=88) to \(x^p s_k(x)^q\) on the closed annulus, including the constant case by equality.
The boundary bounds give
\[
             r^{p/q}|s_k(x)|\le H\max(1,\rho^{p/q} B_1^k).
\]
Taking limits yields \(|s_k(x)|\le H r^{-ck}\).
For the roots \(u_i\) the power series \(\sum_{k\ge1}s_k(x)t^k\) thus converges for \(|t|<r^c\).
Near zero it equals \(\sum_i u_i t/(1-u_i t)\).
At a pole the equal summands add with their positive multiplicity and all other summands are regular.
Hence no \(1/u_i\) lies in that disk.
The reciprocal power sums give the other half of (11).

For every integral \(w\in\mathcal K\) we obtain
\[
 \begin{aligned}
 P(x,Yu^v z^w)&\ne0 &&(|u|<r^c,\ |z|\le1),\\
 P(x,Yu^v z^w)&\ne0 &&(|u|>r^{-c},\ |z|\ge1).
 \end{aligned}                                                       \tag{12}
\]
The first expression is interpreted by its nonnegative powers of \(u,z\) at zero.
For \(|z|=1\) absorb \(z^w\) in \(Y\) and use (11).
As \(u\) runs from zero to any point of \(|u|<r^c\), the zero count in the \(z\)-disk stays constant by the [boundary homotopy in Sha23](../audits/literature/Sha23/Yin_U001.md#rouche-disk).
At \(u=0\) the polynomial is the nonzero constant \(A_0(x)\).
For the second assertion divide by \(u^H z^{b_h\cdot w}\) and use the same proof in \(1/u,1/z\), with nonzero constant \(A_h(x)Y^{b_h}\) at \(1/u=0\).

<a id="motion"></a>
## Direction and speed of the arguments

Choose a fixed integer \(L_0>c\) and put \(J_j=b_h\cdot n_j+1\).
For large \(j\) both \(n_j-L_0v\) and \(J_jv-n_j\) belong to \(\mathcal K\).
Indeed each successive gap for \(n_j\) diverges and is at most \(J_j-1\), while every corresponding gap for \(v\) is a fixed positive integer.
Also \(J_j=O(d_j)\) by (8) and (9).

Write
\[
                   Q_j(u,x)=P(x,x^{n_j}u^v).
\]
For \(\rho<|x|=r<1\), each root in \(u\) satisfies
\[
                      r^{c-L_0}\le |u|\le r^{-c-J_j}.               \tag{13}
\]
For the lower bound substitute \(ux^{L_0}, x, n_j-L_0v\) for \(u,z,w\) in the first exclusion of (12) with \(Y=(1,\ldots,1)\).
For the upper bound substitute \(ux^{J_j}, x^{-1}, J_jv-n_j\) in the second.
In both cases the vector argument is \(x^{n_j}u^v\).
On \(|x|=1\) all \(H\) roots are on the circle by the [section argument](#cone).

We justify following a continuous root on \(x=e^{it}\), \(0\le t\le\theta_j\), ending at \(u=1\), which is a root since \(Q_j(1,x)=T_j(x)\).
For this fixed \(j\), take the product of the distinct monic irreducible factors in \(u\) over \(\mathbb C(x)\).
It has nonzero discriminant in characteristic zero.
Outside finitely many parameter values its coefficients and those in the factorization have no poles, the discriminant is nonzero and the product has exactly the distinct roots of \(Q_j\).
On the corresponding open arcs each simple root of this product is locally holomorphic in \(x\).
Indeed on a small circle enclosing just that root, the integral of \(u\,\partial_u G/G\) divided by \(2\pi i\) for the product \(G\) gives the root and varies holomorphically as long as the circle separates it.
This formula follows by factoring \(G\) and integrating the simple fractions.
The strict boundary comparison used above keeps the enclosed count equal to one.

Throughout the closed parameter arc the leading coefficient of \(Q_j\) stays nonzero.
Disjoint small disks about its distinct roots at any parameter contain the same respective counts with multiplicity at all nearby parameters, by Rouché's theorem.
They account for all \(H\) roots.
Thus the local branches continue on each open arc without collision, and each has a limit at either end.
Indeed a continuous branch near the end must stay in one of the disjoint disks, which can be taken arbitrarily small.
Every end root is attained as a limit from each available side since its disk contains roots throughout that side and there are only finitely many branches.
This permits joining branches backwards from the prescribed final root, including through persistent or isolated multiple roots.

Lift the argument continuously as \(u(e^{it})=e^{i\phi(t)}\) with \(\phi(\theta_j)=0\), choosing local arguments to agree on overlaps.
At each regular point the local holomorphic branch stays nonzero and remains a root of \(Q_j\) for complex \(x\) nearby by the factorization.
Differentiation there gives
\[
       \phi'(t)=\Re\frac{x u'(x)}{u(x)}
             =\left.\frac{d}{dh}\log|u(e^{h+it})|\right|_{h=0},
             \qquad x=e^{it}.
\]
For \(\log\rho<h<0\) sufficiently close to zero, the logarithms in (13) bound the numerator of the difference quotient between \((c-L_0)h\) and \((-c-J_j)h\), since the boundary logarithm is zero.
Division by \(h<0\) reverses the inequalities and yields
\[
                       -c-J_j\le\phi'(t)\le c-L_0<0.
\]
Use the mean value theorem inside each open arc, pass to the endpoints by continuity and sum over the finite partition.
We get
\[
            0<(L_0-c)\theta_j\le\phi(0)\le(J_j+c)\theta_j\to0 .
\]
But \(e^{i\phi(0)}\) is a zero of \(Q_j(u,1)=P(1,u^v)\), a fixed polynomial of degree \(H\) with nonzero constant coefficient.
Its finite root set admits no such sequence of strictly positive arguments tending to zero.
This proves the first estimate in (2).

<a id="classes"></a>
## The extent of the interlacing obstruction

For the three classes in [C914 v3](Yin_C_G0914_v3.md#interlacing-boundary) the input used here is precisely its conclusion about the complete noncyclotomic part.
For the [single circular pair and types I and II](Yin_C_G0914_v3.md#single-pairs) the construction retains the actual multiplicity of the Salem minimum, at most three in the indicated Salem cases.
For the [two CC pairs](Yin_C_G0914_v3.md#two-pairs) the even product in the square-root variable gives \(S^2\) after removing all cyclotomic factors and normalizing the scalar and monomial.
The term counts depend only on \(\Lambda\).
The applications to Salem numbers retain the respective hypotheses of [MS05, preprint v2, Proposition 5(a)](../audits/literature/MS05/Yin_U001.md#ms05-circular-interlacing) and [MS12b, preprint v2, Theorems 3.2 and 7.3](../audits/literature/MS12b/Yin_U002.md#ms12b-u002).
The reciprocal quadratic alternatives in the source constructions are outside this application.
A representation of type III or IV alone supplies no such term bound in this argument.
More generally the [torsion node argument](Yin_C_G0914_v3.md#torsion-nodes) gives (1) with a term bound depending on the two indicated bounds whenever the complete monic reciprocal input has noncyclotomic part \(S^e\), bounded measure, and a monic integral polynomial on distinct torsion trace nodes separating all but a bounded number of trace roots as specified there.

<a id="trace"></a>
## The trace construction at a bounded parameter

Formula (3) is the construction of Gross and McMullen in [GM02, author copy of 1 January 2002](../audits/literature/GM02/readme.md#trace), [Theorem 7.3, pp. 19–20 and the remark on double roots on p. 21](../literature/pdf/GM02--author-2002.pdf#page=20).
The theorem takes a fixed separable \(B\) and sufficiently large \(a\) depending on \(B\).
The remark permits double roots with positive second derivative of \(B\).
At a zero of \(B\) the displayed construction gives \(R=-1\), correcting the sign \(+1\) in the nonvanishing argument on p. 20.
We use the formula and give the root and factor arguments for the parameters in this question directly.

Since \(R\) is monic integral of odd degree \(D=b+3\), its lift \(S_B\) is monic reciprocal integral of degree \(2D\) with constant term one.
We have \(R(2)=R(-2)=-1\), hence \(S_B(1)=-1,\ S_B(-1)=1\).
There is a trace root in \((a,a+1)\) since \(F(a)=0\) and \(F(a+1)=((a+1)^2-4)B(a+1)>1\), every factor \(a+1-\beta\) for a root \(\beta\) of \(B\) being greater than two.
If \(R\) has \(b+2\) distinct compact roots in \((-2,2)\), these and that exterior trace exhaust its degree.
The quadratic \(z^2-yz+1\) gives two distinct circle roots for each compact trace and a positive reciprocal pair for the exterior trace.
Conversely a Salem polynomial \(S_B\) has simple roots in characteristic zero and no endpoint roots.
The inverse pairs on the circle therefore give exactly \(D-1=b+2\) distinct compact traces.
In either case
\[
             a<\lambda+\lambda^{-1}<a+1,\qquad
             \lambda<a+1,\qquad
             a<\Lambda+\Lambda^{-1}\quad(\lambda\le\Lambda),         \tag{14}
\]
using strict increase of \(x+x^{-1}\) on \(x>1\).

For every \(B\) in (3) there is no torsion root of \(S_B\).
Indeed if \(y=\zeta+\zeta^{-1}\) for a root of unity \(\zeta\) and \(R(y)=0\), then \(a-y\) has algebraic integer inverse \((4-y^2)B(y)\).
All conjugates of \(y\) lie strictly between \(-2\) and \(2\) since the two endpoints have been excluded and conjugation takes \(\zeta\) to a root of the same order.
Thus every conjugate of \(a-y\) is strictly greater than one, even for \(a=3\).
Its norm cannot be a unit.

With the compact root count, the monic irreducible factor containing \(\lambda\) has integral coefficients and constant term of absolute value one, by integral factorization and the constant term of \(S_B\).
Its root moduli multiply to one, so it contains the only interior root \(\lambda^{-1}\).
Every remaining factor would have all roots on the circle.
For this use of [Kronecker's criterion, Smy08 v2, p. 322](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), the monic polynomials on the positive powers of those roots have integral coefficients by symmetry and uniformly bounded coefficients by fixed degree.
Only finitely many occur, so each root has a finite set of powers and is torsion.
This contradicts the preceding exclusion and proves irreducibility.
The degree for \(b=4k-2\) is \(2(b+3)=8k+2\).

<a id="intervals"></a>
## Counting the positive intervals with multiplicities

Let \(B=\prod_{i=1}^r V_{n_i}\) and suppose the compact root count holds.
Between consecutive distinct zeros of \(F\) on \([-2,2]\) call an interval positive if \(F>0\) there.
All zeros of \(F\) are real, including \(a\), so on a positive interval
\[
               (\log F)''(y)=-\sum_{\beta}\frac{1}{(y-\beta)^2}<0
\]
with each zero \(\beta\) counted with multiplicity.
Thus each positive interval contains at most two distinct roots of \(R\), and two require a maximum of \(F\) strictly greater than one.

Count the two ends of each positive interval.
A simple interior zero meets exactly one positive interval by the sign change, a multiple zero meets at most two, and each endpoint meets at most one.
These contributions are bounded by the respective multiplicities, which sum to \(b+2\) on \([-2,2]\).
If \(P_+\) counts the positive intervals, then \(b+2\le2P_+\le b+2\).
Every zero there consequently meets a positive interval, every multiplicity is at most two, and each positive interval has maximum greater than one.
In particular at most two of the \(n_i\) are even since each such grid vanishes at \(y=0\).
No frequency occurs more than twice, since each grid has at least one root.

<a id="grids"></a>
## Two bounds for a maximum near the zero trace

Fix an upper bound \(A\) for \(a\) and suppose \(r\) is large.
Set \(q=\max_i n_i\) and let \(p\) be the lower median of the list of odd frequencies counted with repetition.
There are at least \(r-2\) odd frequencies and each occurs at most twice, so \(p\gg r\) and \(\gg r\) distinct odd frequencies lie in \([p,q]\).
Write \(t=\pi/2+\delta\).
On \(0\le\delta\le5\pi/p\) the change \(y=2\cos t\) is strictly decreasing for large \(r\), and
\[
 |F(2\cos t)|\le 4(A+2)(\cos\delta)^{-r}
          \prod_{i=1}^r|\sin(n_i(\pi/2+\delta))|.
\]
The denominator factor is bounded absolutely since \(-\log\cos\delta=O(\delta^2)\) near zero and \(r/p^2=O(1/r)\).
For odd \(n_i\) the corresponding absolute sine equals \(|\cos(n_i\delta)|\).

At \(\delta_0=\pi/(2p)\) the \(p\)-factor vanishes.
The interval \([\delta_0,\delta_0+4\pi/q]\) is contained in the indicated range.
It contains at least three distinct interior zeros of the \(q\)-factor, by its spacing \(\pi/q\).
The middle one of three such zeros has neighboring zeros on both sides within this interval, even if other grids add zeros between them.
At least one adjacent interval is positive by the incidence count.
Throughout the larger interval the \(p\)-factor is bounded by \(4\pi p/q\).
Thus the least maximum on a positive interval is \(O_A(p/q)\).

Next take the distinct points \(\pi/(2n_i)\) from odd frequencies in \([p,q]\).
They lie in \([0,\pi/(2p)]\) and number \(\gg r\).
Three consecutive points in their increasing order have span \(O(1/(pr))\), since the sum of all consecutive triple spans is at most twice the total length.
A positive interval incident to the middle zero lies within this span.
Its middle frequency is at most \(q\), so the corresponding absolute cosine throughout the span is \(O(q/(pr))\) by the derivative bound.
This gives a second bound for the least maximum.
Together they give
\[
      1<\min_{I\ {\rm positive}}\max_{y\in I}F(y)
                  \ll_A \min\left(\frac pq,\frac{q}{pr}\right)
                  \le r^{-1/2}.                                     \tag{15}
\]
Here the final inequality for the minimum follows from the geometric mean.
This bounds \(r\) in terms of \(A\), which can be taken to be \(\Lambda+\Lambda^{-1}\) by (14).

<a id="clearing"></a>
## Exact factors on clearing the complete grids

For every \(n\ge2\) we have
\[
 z^{n-1}V_n(z+z^{-1})
       =\frac{z^{2n}-1}{z^2-1}
       =\prod_{\substack{m\mid 2n\\m>2}}\Phi_m(z).
\]
The first identity follows from the sine formula, and the second from [Bel17, pp. 3 and 6–7](../audits/literature/Bel17/Yin_U001.md#bel17-u001).
In the lift of \(B\) alone an order \(m>2\) has multiplicity \(\sum_{i=1}^{r}\mathbf 1_{m\mid 2n_i}\), and orders one and two have multiplicity zero.
For \(k_0=\max(r-2,0)\), \(k_1=\max(2-r,0)\), direct substitution in (3) gives
\[
 (z^2-1)^{k_0} S_B(z)
   =(z^2-az+1)(z^2-1)^{k_1}\prod_{i=1}^{r}(z^{2n_i}-1)
                   -z^D(z^2-1)^{k_0}.                               \tag{16}
\]
Indeed \(4-(z+z^{-1})^2=-(z^2-1)^2/z^2\) and \(a-z-z^{-1}=-(z^2-az+1)/z\).
The exponent \(D=3+\sum_i(n_i-1)\) cancels every negative power in the first term.
The polynomial on the left has degree \(2D+2k_0\) and nonzero constant coefficient \((-1)^{k_0}\).
By the [torsion exclusion](#trace) its full cyclotomic part is exactly \(\Phi_1^{k_0}\Phi_2^{k_0}\), with exponent zero at every other order.
Thus (16) introduces no cyclotomic factor for \(r\le2\) and precisely the two endpoint powers \(r-2\) for \(r\ge3\).
The right side has at most \(3(k_1+1)2^r+k_0+1\) terms.
Under the compact root count, (15) and (16) give (1) with \(e=1\) and a term bound depending only on \(\Lambda\).
This concludes the proof of (2) for the complete grids.

<a id="deletion"></a>
## Removing selected orbits before the trace construction

Assume the hypotheses of (4).
The zeros of \(V_N\) are the distinct \(2\cos(j\pi/N)\) for \(1\le j<N\), so \(Q_N\) is squarefree with all its zeros in \((-2,2)\).
Lifting the integral divisibility \(Q_N\mid V_N\) and using the [grid factorization](#clearing) shows that \(z^{m_N}Q_N(z+z^{-1})\) is the product of a subset of the \(\Phi_m\) with \(m\mid 2N,\ m>2\), each once.
The retained primitive orbit means that \(\Phi_{2N}\) occurs.
The first positive zero in the angle variable is exactly \(\pi/N\), since \(e^{i\pi/N}\) has order \(2N\) and its trace is retained.
There are \(m_N+1\) intervals in (4).

Take \(0<\eta\) at most the infimum in (4) and choose a single integer \(a\ge3\) with \(4(a-2)\eta^2>1\).
For \(B=Q_N^2\) the trace expression satisfies
\[
             F(2\cos t)=4(a-2\cos t)
                          \big(\sin t\,Q_N(2\cos t)\big)^2 .
\]
It vanishes at the ends of each interval and exceeds one somewhere in each interval.
There are at least two distinct roots of \(R(2\cos t)\) per interval, giving \(2m_N+2=b+2\) distinct compact trace roots.
Together with the trace root in \((a,a+1)\) they exhaust the degree.
The [factor argument for (3)](#trace) gives the irreducible Salem polynomial itself, with no division left to perform.
Its degree is \(4m_N+6=8((m_N+1)/2)+2\) since \(m_N\) is odd, and its values at \(1,-1\) are respectively \(-1,1\).
One of its circle conjugates has argument \(0<\theta_N<\pi/N\), hence \(d\theta_N\to0\).
The degrees must tend to infinity by finiteness at bounded degree and bounded exterior root.
The bound \(\lambda<a+1\) is uniform.

<a id="limits"></a>
## Remaining conditions

Condition (4) requires a lower bound in every interval after deleting the other trace orbits.
Keeping one early zero and decreasing the degree alone gives no such estimate here.
Any successful sequence must escape every fixed term bound in (1), by (2).
It would exclude a uniform spatial entry bound for the [specified integral direct sums of C1020 v3](Yin_C_G1020_v3.md#statement), leaving the case of unrestricted additional factors and integral gluings open.
In the classes covered by (2), the angle estimate implies the cotangent bound in C1020 v3 by \(|\cot(\theta/2)|\le2/|\theta|\) for \(0<|\theta|\le\pi\).
The constant lower bound for \(|S(x_0)|\) in (2) strengthens the \(d^{-2}\) lower bound required there for these classes.
Neither spectral test supplies an integral basis.
The exterior trace in (14) exceeds three, so the conditional construction itself has total logarithmic Mahler measure bounded away from zero.

## Assessment history

### Decision conjugate-angles

| Field | Value |
| --- | --- |
| date | 2027-01-01T02:39 |
| status | proved |
| reason | I accept (1) through (16) with the conditional scope of the final construction after R3132 and R3136. The specialization argument controls the degree after the complete torsion contribution has been accounted for. The annular bounds survive collisions of branches. The zero count in the preprint comparison of R3132 is replaced by the two symmetric matrices and the direct exterior count there. The deletion hypothesis is separate from the unconditional exclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1020 v4](#statement) | The angle and value bounds for bounded term multiples, the obstruction for complete grids and the conditional construction by removing orbits. |
| argument | [Interior values](#values) | The disk bound after removing the full cyclotomic factor. |
| argument | [Selecting one factor](#factor) | The fixed Laurent polynomial and its specialization. |
| argument | [Cyclotomic division](#degree) | The degree comparison for the selected irreducible factor. |
| argument | [Sections on the circle](#cone) | The measure identities, extreme coefficients and all torus sections. |
| argument | [Two directions](#annulus) | The moduli in the annulus and the exclusions for the two cones. |
| argument | [Root motion](#motion) | The signs of the derivatives and the argument bound across collisions. |
| argument | [Scope of interlacing](#classes) | The bounded term representatives and exact factors after the square map. |
| argument | [Trace construction](#trace) | The sign, root count and degree at the specified parameter. |
| argument | [Positive intervals](#intervals) | The necessary count with multiplicities. |
| argument | [Complete grids](#grids) | The two conflicting estimates for the small maxima. |
| argument | [Exact factors](#clearing) | Removing the sine denominators and accounting for endpoints. |
| argument | [Conditional example](#deletion) | The sufficient uniform interval bound and the proposed sequence. |
| argument | [Scope](#limits) | The spectral consequences and remaining restriction. |
| dependency | [C345 v330](Yin_C_G0345_v330.md#cosets) | The exact torsion zero sets. |
| dependency | [C345 v330](Yin_C_G0345_v330.md#multiplicity) | The multiplicity bound. |
| dependency | [C345 v330](Yin_C_G0345_v330.md#statement) | The centered integral for the complete torsion part. |
| dependency | [C345 v940](Yin_C_G0345_v940.md#rates) | The annular rate computation. |
| dependency | [C912 v2](Yin_C_G0912_v2.md#centered-logs) | The bound with the center removed. |
| dependency | [C914 v3](Yin_C_G0914_v3.md#interlacing-boundary) | The statement at the selected classes. |
| dependency | [C914 v3](Yin_C_G0914_v3.md#single-pairs) | The single pair and two types. |
| dependency | [C914 v3](Yin_C_G0914_v3.md#torsion-nodes) | The short multiple and its mean. |
| dependency | [C914 v3](Yin_C_G0914_v3.md#two-pairs) | The calculation in the square root variable. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The measure normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | The formula including boundary zeros. |
| dependency | [Den09 specialization](../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | The recorded Lawton theorem. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | The centered Jensen formula. |
| dependency | [AV19](../audits/literature/AV19/Yin_U001.md#av19-u001) | The integral length from a fixed term bound. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | The cyclotomic factorization. |
| dependency | [Hun74](../audits/literature/Hun74/Yin_U005.md#main-proof-chain) | The integral module argument. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Primitive factorization after monomial normalization. |
| dependency | [Sha23](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | The strict disk comparison and zero counting. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Kronecker’s criterion for the remaining factors. |
| dependency | [MS05](../audits/literature/MS05/Yin_U001.md#ms05-circular-interlacing) | The scope of the single pair. |
| dependency | [MS12b](../audits/literature/MS12b/Yin_U002.md#ms12b-u002) | The specific monicity and endpoint conditions, with the root count separately justified. |
| support | [C1020 v3](Yin_C_G1020_v3.md#statement) | The two spectral necessities. |
| support | [C901 v575](Yin_C_G0901_v575.md#product) | The symmetric matrix proof checked by R3132. |
| support | [MS12b comparison](../audits/literature/MS12b/readme.md#product-count) | The source count qualification and its scope. |
| support | [GM02](../audits/literature/GM02/readme.md#trace) | The attribution of the formula and the double root remark. |
| support | [MRV07](../audits/literature/MRV07/readme.md#circles) | The attribution for the three circles argument. |
| review | [R3132](../audits/reviews/Yin_R_G3132_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3136](../audits/reviews/Yin_R_G3136_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-conjugate-angles)
