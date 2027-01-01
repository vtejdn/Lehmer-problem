---
author: Yin
---

# Additive translations of elements of small excess in an order

<a id="origin"></a>
## Can the differences of small units bound their number?

On 1 January 2027 UTC the coordinating researcher for Sheng Yin proposed testing additive translations in [S88](../strategies/Yin_S_G0088.md#one-group) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
I proposed the overlap and packing arguments as a strategy delegate and developed this project deduction for Yin.
The [weighted sum in C1023 v1](Yin_C_G1023_v1.md#statement) counts the excess of each squared modulus separately.
[C1023 v2, (3)](Yin_C_G1023_v2.md#orders) bounds the contribution outside one group of powers times roots of unity on strict records.
Here we ask how many pairs can realize one nonzero difference after Gaussian smoothing, and whether simultaneous restrictions on all the differences force a bound on the number of units.

<a id="statement"></a>
## Overlap bounds and a sufficient packing condition

Use natural logarithms and the [integral normalization of Den09 v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) with Haar probability measure.
For a nonzero integer polynomial \(P(X)=a\prod_j(X-\beta_j)\), the [one-variable deduction](../audits/literature/Den09/Yin_U001.md#root-formula-scope) from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
 m(P)=\log|a|+\sum_j\log\max(1,|\beta_j|).
\]
Roots count with multiplicity, including zero roots with zero contribution.
The sum is empty for a constant.

Let \(K\) be a number field of degree \(d\) and \(R\) an order in \(K\).
Write \(N=N_{K/\mathbb Q}\), let \(w_R\) count the roots of unity in \(R\), and put \(u_+=\max(u,0)\).
Use the [coordinates of C1023 v1](Yin_C_G1023_v1.md#statement) for \(\iota\).
A real embedding gives one coordinate and a complex pair gives \(\sqrt2\) times the real and imaginary parts at one member.
With \(b_v=1,2\) respectively for these blocks, put
\[
 \mathcal D(y)=\sum_v(\|y_v\|^2-b_v)_+,\qquad
 D(x)=\mathcal D(\iota x)=\sum_{\sigma:K\to\mathbb C}(|\sigma x|^2-1)_+ .
\]
All sums over embeddings count both members of a complex pair.
Fix \(s>1\) and let \(G\) be a standard Gaussian vector in \(\mathbb R^d\).
At time \(t=d^{-2}\) write
\[
 f(x)=\mathbb E\exp\left(-s\mathcal D\left(\iota x+\frac{G}{d\sqrt{2\pi}}\right)\right),
 \qquad B(d^{-2})=\sum_{x\in R}f(x).
\]
We will restrict the overlap calculation to
\[
 S=\{x\in R\setminus\{0\}:D(x)\le d/16\}.
\]

**Translations.**
For \(0\ne h\in R\) let
\[
 C(h)=\sum_{x\in R\setminus\{0,-h\}} f(x)f(x+h).
\]
There is at most one unordered pair \(a,b\in S\), allowing repetition, with \(a+b=h\).
Set \(M(h)=0\) if there is none, and otherwise put \(M(h)=(2-\mathbf1_{\{a=b\}})f(a)f(b)\).
With \(c_s=(s-1)/64\) we have the following estimate uniformly in \(K,R,h\) as \(d\to\infty\), together with an exact identity for the full sum.
\[
 \begin{aligned}
 0&\le C(h)-M(h)\ll_s e^{-c_sd},\qquad M(h)\le2,\\
 \sum_{x\in R} f(x)f(x+h)&=C(h)+2f(0)f(h).
 \end{aligned}                                                    \tag{1}
\]
If \(h\) is a unit of \(R\) and \(D(h)\le d/16\), then
\[
 M(h)=
 \begin{cases}
  2f(h)^2 & \text{if } R \text{ contains a primitive cube root of unity},\\
  0 & \text{otherwise}.
 \end{cases}                                                       \tag{2}
\]
The two possible ordered pairs in (2) arise from the two primitive cube roots.
For each fixed \(T>0\), \(f(x)\) has a positive lower bound depending only on \(s,T\) whenever \(D(x)\le T\).

**Packing condition.**
For \(d\ge2\) and \(x,y\in R^\times\) define
\[
 Q(x,y)=\sup_{\theta\in\mathbb R}\sum_\sigma
             (|\sigma x-e^{i\theta}\sigma y|^2-4)_+ .
\]
A single angle is used at all embeddings.
Changing \(\theta\) to \(-\theta\) and multiplying the difference by \(-e^{i\theta}\) shows \(Q(x,y)=Q(y,x)\).
For fixed \(T>0\), consider finite sets \(A\subset R^\times\) in which every two distinct elements \(x,y\) have nontorsion quotient and satisfy
\[
 Q(x,y)\le 4T,\qquad
 \max_{\pm}\log|N(x\pm y)|\le(2+2T)\sqrt{d\log d}.                 \tag{3}
\]
Both inequalities hold whenever \(x/y\) is nontorsion and \(D(x),D(y)\le T\).

Let \(\theta_0>1\) solve \(\theta_0^3-\theta_0-1=0\).
Take the [monic strict records of C933 v35, (9)](Yin_C_G0933_v35.md#records) with \(0<\mu=m(P)<\log\theta_0\).
These attain the least positive measure through degree \(d=\deg P\), strictly improving on the minimum through degree \(d-1\).
Suppose there are fixed \(T>0\) and \(H\ge1\) such that each of these records has a root \(\alpha\) for which every set \(A\) as in (3) in \(R=\mathbb Z[\alpha]\) has \(|A|\le H\).
Then every nonzero integer polynomial \(F\) with \(m(F)>0\) satisfies
\[
                 m(F)\ge\min\{\log\theta_0,\log(1+T)/(2H)\}.      \tag{4}
\]
Under this hypothesis \(B(d^{-2})/w_R\) is bounded on these orders for each fixed \(s>1\).

**A family with growing sets.**
Let \(n=2^k\), \(k\ge1\), and take the largest real root \(\alpha_n>1\) of
\[
 P_n(X)=X^{2n}-2X^{n+1}-2X^{n-1}+1,\qquad R_n=\mathbb Z[\alpha_n].
\]
Here \(K=\mathbb Q(\alpha_n)\), \(d=2n\), \(w_{R_n}=2\), and all positive powers of \(\alpha_n\) have degree \(2n\).
For integers \(1\le L\le n^{1/3}\) and \(0\le j<p\le L\) we have
\[
 Q(\alpha_n^p,\alpha_n^j)\ll\frac{L^{3/2}}{\sqrt n},\qquad
 0\le\log|N(\alpha_n^p\pm\alpha_n^j)|\le(p-j)\log6                 \tag{5}
\]
with an absolute implied constant.
For every fixed \(T>0\), the sets \(\{\alpha_n^j:0\le j\le L\}\) satisfy (3) for \(L=\lfloor c_T n^{1/3}\rfloor\) with \(c_T>0\) sufficiently small and \(n\) sufficiently large.
Even the maximum of \(Q\) over distinct pairs tends to zero if \(L=o(n^{1/3})\).
The sum of \(f\) over all nonnegative powers stays bounded as \(n\to\infty\).
Thus the packing hypothesis fails on the larger class of orders generated by reciprocal units whose positive powers all have full degree.

<a id="smoothing"></a>
## The contribution outside the set of small excess

Write \(Z=G/(d\sqrt{2\pi})\) and \(y=\iota x\).
The inequality \(\mathcal D(y+Z)\ge\|y+Z\|^2-d\) gives a Gaussian majorant for \(f\).
Indeed, completing the square with \(v_d=1/(2\pi d^2)\) gives
\[
 f(x)\le e^{sd}(1+2sv_d)^{-d/2}
                \exp\big(-s\|y\|^2/(1+2sv_d)\big).
\]
Since [\(\iota(R)\) is a full lattice](Yin_C_G1023_v1.md#lattice), this proves convergence for every \(d\).
Also \(0<f\le1\), and multiplication by a root of unity in \(R\) preserves \(f\) because it acts orthogonally on each block and preserves the law of \(Z\).

For a lower bound use
\[
 \mathcal D(y+Z)\le D(x)+2\|y\|\|Z\|+\|Z\|^2 .
\]
This follows by bounding the change of each positive part by the absolute change of its argument and summing over the blocks.
Since \(\|y\|^2\le d+D(x)\) and \(\mathbb E\|Z\|^2=1/(2\pi d)\), convexity of \(u\mapsto e^{-su}\) gives, for \(D(x)\le T\),
\[
 f(x)\ge \exp\left(-s\left(T+2\sqrt{\frac{1+T}{2\pi}}+\frac1{2\pi}\right)\right)>0.            \tag{6}
\]

For the upper bound keep the blocks where \(\|y_v\|^2>b_v\).
On these blocks use
\(\|y_v+Z_v\|^2\ge(1-1/d)\|y_v\|^2-(d-1)\|Z_v\|^2\).
Since the sum of their \(b_v/d\) is at most one,
\[
 \mathcal D(y+Z)\ge(1-1/d)D(x)-1-(d-1)\|Z\|^2.
\]
For \(d\) sufficiently large in terms of \(s\), Gaussian integration gives
\[
 f(x)\le e^s\left(1-\frac{s(d-1)}{\pi d^2}\right)^{-d/2}
             e^{-s(1-1/d)D(x)}
       \ll_s e^{-s_0D(x)},\qquad s_0=(s+1)/2>1.                    \tag{7}
\]
Indeed \(s(d-1)/(\pi d^2)=O_s(1/d)\), so the logarithm of the prefactor is bounded in terms of \(s\), and \(s(1-1/d)\ge s_0\) eventually.

Use the [absolute logarithmic Weil height of BGH21 v5, §2, p. 4](../audits/literature/BGH21/Yin_U001.md#normalization), denoted by \(h_{\rm W}\).
By [C1023 v2, the integral case](Yin_C_G1023_v2.md#tails), for \(0\ne x\in R\) we have
\[
 d h_{\rm W}(x)=\sum_\sigma\log^+|\sigma x|\le D(x)/2 .
\]
The [determinant bound in C1023 v2, (5)](Yin_C_G1023_v2.md#count) therefore counts at most \(O(d\log(2d)e^u)\) such elements with \(D(x)\le u\) for \(u\ge0\).
Apply (7) on the intervals \((d/16+j,d/16+j+1]\) for \(j=0,1,\ldots\).
Summing the geometric series gives
\[
 \sum_{\substack{x\in R\\D(x)>d/16}} f(x)
   \ll_s d\log(2d)e^{-(s_0-1)d/16}
   \ll_s e^{-c_sd}.                                                \tag{8}
\]

<a id="inversion"></a>
## Small additive relations and their reciprocals

We use the zero-sum case of [Beukers and Zagier, BZ97, Corollary 2.1, p. 105](../audits/literature/BZ97/readme.md#sum).
With their normalization on p. 103, \(\log H=h_{\rm W}\).
For nonzero algebraic numbers \(z_1,\ldots,z_r\) of sum zero, a nonzero sum of their reciprocals implies
\[
             U=\sum_j h_{\rm W}(z_j)\ge\tfrac12\log\varphi,
             \qquad \varphi=(1+\sqrt5)/2.                          \tag{9}
\]
The citation identifies the established inequality.
For nonzero algebraic integers \(z_j\in K\) of sum zero we give the argument for both \(r=3\) and \(r=4\), adapting [C904 v272, (5)–(6)](Yin_C_G0904_v272.md#height).

Suppose the reciprocal sum is nonzero.
Then \(\Delta=(\prod_j z_j)\sum_j z_j^{-1}\) is a nonzero algebraic integer in \(K\), so \(|N(\Delta)|\ge1\).
For an embedding \(\sigma\), write \(u_j=\sigma z_j\), \(t_j=|\log|u_j||\), and \(t_\sigma=\sum_j t_j\).
As \(\sum_j\overline{u_j}=0\), we have
\[
 0<\frac{|\sigma\Delta|}{\prod_j\max(1,|u_j|)^2}
   =e^{-t_\sigma}\left|\sum_j(u_j^{-1}-\overline{u_j})\right|
   \le 2e^{-t_\sigma}\sum_j\sinh t_j
   \le 1-e^{-2t_\sigma}.
\]
Here \(|u_j^{-1}-\overline{u_j}|=2\sinh t_j\) and the addition formula makes \(\sinh\) superadditive on the nonnegative axis.
In particular \(t_\sigma>0\).
For each \(j\), \(\sum_\sigma\log|\sigma z_j|=\log|N(z_j)|\ge0\), so the average of \(t_\sigma\) is at most \(2U\).
Taking logarithms and averaging, the norm bound on \(\Delta\) and the increasing concave function \(t\mapsto\log(1-e^{-2t})\) give
\[
                    -2U\le\log(1-e^{-4U}).
\]
Thus \(e^{4U}-e^{2U}-1\ge0\), proving (9).
Each element of \(S\) has height at most \(1/32\).
Any list of at most four such terms, with repetitions and changes of sign allowed, satisfies \(U\le1/8<\tfrac12\log\varphi\), since \(e^{1/4}\le4/3<\varphi\).
Every vanishing sum of three or four of these terms therefore remains zero after inversion.

<a id="overlap"></a>
## Counting the representations of a nonzero shift

If \(a+b=c+e=h\ne0\) with all entries in \(S\), apply the preceding conclusion to \(a,b,-c,-e\).
It yields \(h/(ab)=h/(ce)\), hence \(ab=ce\), as in [C904 v272, (4)](Yin_C_G0904_v272.md#reciprocal).
Both pairs are the roots with multiplicity of \(X^2-hX+ab\).
This proves uniqueness up to order.

The terms of \(C(h)\) with \(x,x+h\in S\) correspond bijectively to ordered pairs \((a,b)=(x+h,-x)\) in \(S\) of sum \(h\).
Their total is \(M(h)\) by evenness of \(f\).
In the other terms at least one entry has excess greater than \(d/16\).
Bounding the other factor by one and translating the summation variable for the second entry bounds their total by twice (8).
The omitted terms at \(x=0,-h\) give the second identity in (1).

Suppose now that \(h\in S\cap R^\times\).
If \(x\) and \(y=x+h\) lie in \(S\), applying inversion to \(x,h,-y\) gives \(1/x+1/h=1/y\), hence \(y/(xh)=1/y\).
Thus \(y^2=xh\), or \((x/h)^2+x/h+1=0\).
Since \(h^{-1}\in R\), the quotient must be a primitive cube root of unity in \(R\).
Conversely, for either primitive cube root \(\omega\in R\), the pair \(x=\omega h,\ y=-\omega^2 h\) has \(y-x=h\) and both entries have the excess and weight of \(h\).
The two choices of \(\omega\) occur together because each is the square of the other.
This proves (2).

<a id="packing"></a>
## Applying both restrictions to the same powers

For complex \(u,v\) and any \(\theta\),
\[
 (|u-e^{i\theta}v|^2-4)_+
      \le 2(|u|^2-1)_++2(|v|^2-1)_+ .
\]
This follows from \(|u-e^{i\theta}v|^2\le2|u|^2+2|v|^2\).
Summation gives \(Q(x,y)\le 2D(x)+2D(y)\).

For the norm restriction let \(x,y\) be units as in the statement with \(D(x),D(y)\le T\) and \(x/y\) nontorsion.
Each \(z=\pm x/y\) is a nontorsion algebraic unit.
The height formula and invariance under inversion give
\[
 h_{\rm W}(z)\le h_{\rm W}(x)+h_{\rm W}(y)\le T/d.
\]
Use [C345 v730, (1)](Yin_C_G0345_v730.md#statement) for \(t=1\) in its cyclotomic sum.
The [unit specialization](Yin_C_G0345_v730.md#auxiliary) counts all embeddings of \(K\), including the multiplicity if \(z\) lies in a proper subfield.
For every integer \(m\ge2\) it gives
\[
 \log|N(1-z)|\le \frac{d\log m}{m-1}+\frac{m+1}{3}T .
\]
Take \(X=\sqrt{d\log d}\) and \(m=1+\lceil X\rceil\).
For \(d\ge2\), \(1\le X\le d\), so \(m\le2d\), \(m-1\ge X\) and \(m+1\le4X\).
Since \(\log(2d)\le2\log d\), the right side is at most \(2X+4TX/3\).
Since \(|N(y)|=1\), the two signs give (3).

For a strict record as in the statement, [C933 v35](Yin_C_G0933_v35.md#records) supplies an irreducible reciprocal unit polynomial of even degree \(d\ge2\).
In particular \(\alpha^{-1}\in\mathbb Z[\alpha]\).
By [C1023 v1, (1)](Yin_C_G1023_v1.md#powers),
\[
 2j\mu\le D(\alpha^j)\le e^{2j\mu}-1\qquad(j\ge0).
\]
With the same \(T\) as in the packing hypothesis, set
\[
 J=\left\lfloor\frac{\log(1+T)}{2\mu}\right\rfloor,\qquad
 A=\{\alpha^j:0\le j\le J\}.
\]
Each element has excess at most \(T\), and every quotient from distinct indices is nontorsion since some conjugate of \(\alpha\) has modulus greater than one.
Thus all pairs satisfy (3) simultaneously.
By (6) these powers and their disjoint sets of \(w_R\) torsion multiples contribute \(\gg_{s,T}w_R(J+1)\) to \(B(d^{-2})\).
The assumed bound \(J+1\le H\) forces \(\mu>\log(1+T)/(2H)\).
For \(0<m(F)<\log\theta_0\), the [first strict decrease reaching at most \(m(F)\)](Yin_C_G1023_v1.md#powers) gives such a record with \(\mu\le m(F)\), retaining content and the leading coefficient.
This proves (4).

By (7), in large degree we have
\[
 \frac{B(d^{-2})-f(0)}{w_R}
          \le C_s \frac1{w_R}\sum_{0\ne x\in R}e^{-s_0D(x)} .
\]
Here \(C_s\) depends only on \(s\).
The right side is bounded under (4) by [C1023 v2, (3) and its gap implication](Yin_C_G1023_v2.md#gap), since \(s_0>1\).
The finitely many remaining degrees give only finitely many record polynomials by the [coefficient bound in C933 v35](Yin_C_G0933_v35.md#records), and convergence was proved above.
Together with \(f(0)\le1\) this gives the stated normalized bound.

<a id="arcs"></a>
## Counting the embeddings near opposite phases

Use the [reciprocal family in C147 v179](Yin_C_G0147_v179.md#family) from [C1023 v1, (3)](Yin_C_G1023_v1.md#shallow).
In particular the field embeds in \(\mathbb R\) through \(\alpha_n\), so its only roots of unity are \(\pm1\).
Write \(\beta=e^{r_\beta+i\phi_\beta}\) for each root.
We use
\[
 |r_\beta|\le\frac{\log4}{n-1},\qquad
                  \sum_\beta\beta^\ell=0 \quad (1\le\ell<n-1).    \tag{10}
\]
The second assertion follows from the [power sums in C147 v179](Yin_C_G0147_v179.md#windows).
Indeed \(P_n(z)=\prod_\beta(1-\beta z)\) by reciprocity, and \(-zP_n'(z)/P_n(z)\) starts in degree \(n-1\).

Fix \(0\le j<p\le L\le n^{1/3}\), put \(q=p-j\), and let \(\theta\) be arbitrary.
Write \(a=L\log4/(n-1)\) and restrict first to \(n\) large enough that \(a\le1\).
The radii \(u=e^{p r_\beta}\) and \(v=e^{j r_\beta}\) lie in \([e^{-a},e^a]\).
Let \(\delta_\beta\in[-\pi,\pi]\) represent \(q\phi_\beta-\theta-\pi\) modulo \(2\pi\).
Then
\[
 \begin{aligned}
 |\beta^p-e^{i\theta}\beta^j|^2
   &=(u+v)^2-4uv\sin^2(\delta_\beta/2)\\
   &\le4+8e^2a-4e^{-2}\sin^2(\delta_\beta/2).
 \end{aligned}
\]
The bound uses \(e^{2a}-1\le2e^2a\).
Each positive excess over four is \(O(L/n)\), and \(|\sin(\delta_\beta/2)|\ge|\delta_\beta|/\pi\) puts it in the arc
\[
             |\delta_\beta|\le b\sqrt{L/n},\qquad b=2\pi e^2\sqrt{\log4}.                       \tag{11}
\]

Set \(M=\lfloor(\pi/b)\sqrt{n/L}\rfloor\).
Uniformly in the stated range, for large \(n\) we have \(M\ge2\), \(M\asymp\sqrt{n/L}\) and \(Mq\le(\pi/b)\sqrt{nL}<n-1\).
For \(1\le m<M\), subtracting the vanishing trace in (10) gives
\[
 \left|\frac1{2n}\sum_\beta e^{imq\phi_\beta}\right|
  =\left|\frac1{2n}\sum_\beta e^{imq\phi_\beta}(1-e^{mq r_\beta})\right|
  \ll\frac{mq}{n}.                                                 \tag{12}
\]
Indeed \(|mq r_\beta|\le\log4\), so the real exponential has derivative at most four throughout the required interval.

Use the [Fejér kernel of DTU17 v3, §2.1, p. 15](../audits/literature/DTU17/readme.md#edition) of index \(M-1\) in radians.
Expanding the square by differences of indices gives
\[
 K_M(t)=\frac1M\left|\sum_{\ell=0}^{M-1}e^{i\ell t}\right|^2
       =1+2\operatorname{Re}\sum_{m=1}^{M-1}(1-m/M)e^{imt}.
\]
Since translation by \(-\theta-\pi\) changes each Fourier term by a factor of modulus one, (12) gives
\[
 \frac1{2n}\sum_\beta K_M(\delta_\beta)
       \le 1+O(M^2q/n)\ll1.
\]
For \(0<|t|\le\pi/M\) the geometric sum gives
\[
 K_M(t)=\frac{\sin^2(Mt/2)}{M\sin^2(t/2)}
        \ge\frac{(M|t|/\pi)^2}{M(|t|/2)^2}
        =\frac{4M}{\pi^2},
\]
and \(K_M(0)=M\).
The definition of \(M\) gives \(b\sqrt{L/n}\le\pi/M\), so the lower bound holds on the whole arc in (11).
By nonnegativity at the other embeddings, at most \(O(n/M)\) roots contribute positive excess.
The total is \(O(L/M)=O(L^{3/2}/\sqrt n)\), uniformly in \(\theta\).
This gives the first estimate in (5) after taking the supremum.
Increasing the absolute constant covers the finitely many smaller \(n\), since the moduli are bounded for each of those finite families.

<a id="norms"></a>
## Norms and weights on the reciprocal family

Since \(\alpha_n\) is a unit, factoring out \(\alpha_n^j\) gives
\[
 |N(\alpha_n^p\pm\alpha_n^j)|
    =\left|\prod_\beta(\beta^q\pm1)\right|
    =\prod_{\zeta^q=\mp1}|P_n(\zeta)|,\qquad q=p-j>0 .
\]
The last equality expands each \(\beta^q\pm1\) into linear factors and reverses the order of the products.
Each \(|P_n(\zeta)|\le6\) by the triangle inequality.
The norm is a nonzero integer since \(\alpha_n>1\), which proves the other bounds in (5).

Let \(C\) be an absolute constant for the bound on \(Q\) in (5).
Take \(0<c_T\le1\) with \(Cc_T^{3/2}\le4T\).
For \(L=\lfloor c_Tn^{1/3}\rfloor\) we also have \(L\log6=o(\sqrt{2n\log(2n)})\).
Every quotient of two distinct powers is nontorsion, so the sets of \(L+1\) powers meet all requirements of (3) for large \(n\).
The estimate on \(Q\) tends to zero uniformly for \(L=o(n^{1/3})\).

For the individual weights, [C147 v179](Yin_C_G0147_v179.md#measure) gives \(\mu_n=m(P_n)\to\log2\).
By (7) and the [lower cost of powers in C1023 v1](Yin_C_G1023_v1.md#powers),
\[
 \sum_{j\ge0}f(\alpha_n^j)
      \ll_s\sum_{j\ge0}e^{-2s_0j\mu_n}
      =\frac1{1-e^{-2s_0\mu_n}}=O_s(1)
\]
as \(n\to\infty\).
For \(L=\lfloor c_Tn^{1/3}\rfloor\), the individual excess \(D(\alpha_n^L)\ge2L\mu_n\) tends to infinity.

<a id="cyclotomic"></a>
## The effect of dividing by the number of roots of unity

Take \(d=2^k\), \(k\ge1\), and \(R=\mathbb Z[\zeta]\) for a primitive \(2d\)-th root of unity.
By [C1023 v1, (4) and its proof](Yin_C_G1023_v1.md#cyclotomic), \(w_R=2d\), and every nonzero element outside these roots has \(\|\iota x\|^2\ge2d\).
Hence \(D(x)\ge d\) there, and \(S\) consists exactly of the roots of unity in \(R\).
There is no primitive cube root in this group, so (2) gives \(M(h)=0\) for each \(h\in S\).
All members of \(S\) lie in a single torsion class.
Their common weight \(f(1)\) is bounded below by (6).
By (7) and the same cyclotomic estimate at \(s_0\), the remaining nonzero elements give
\[
       \frac{B(d^{-2})-f(0)}{w_R}=f(1)+O_s(de^{-s_0d}).
\]
The unnormalized sum therefore grows proportionally to \(d\) even at zero Mahler measure.

<a id="limits"></a>
## What the overlap estimates leave open

Equation (1) controls the weight at each nonzero difference.
It leaves open how many different shifts together carry appreciable weight.
The reciprocal examples in (5) defeat a bound based on (3) and preservation of the degree of powers alone.
Their limiting logarithmic measure is above \(\log\theta_0\), and the weight estimate on this family concerns the indicated powers only.
The packing hypothesis on strict records and the uniform bound for their normalized smoothed sums remain open.

## Assessment history

### Decision one-shift-and-many-shifts

| Field | Value |
| --- | --- |
| date | 2027-01-01T08:02 |
| status | proved |
| reason | I accept (1) through (12) and their stated limitations after R3220 and R3221. For a fixed nonzero shift the inversion argument leaves at most two ordered terms from the restricted set. A unit shift in that set has the further cube root restriction. The two simultaneous tests hold for small powers but also for growing sets in the stated reciprocal family. That family is outside the strict record range. The conditional implication on strict records remains available and the required bound on set size remains unproved. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1023 v5](#statement) | Uniform control at each fixed nonzero translation, the simultaneous packing implication, and reciprocal and cyclotomic tests of its scope. |
| argument | [Smoothing](#smoothing) | Decay of the total omitted weight and lower bound in the fixed inner region. |
| argument | [Reciprocal relations](#inversion) | Small heights of three or four terms force the inverted sum to vanish. |
| argument | [One shift](#overlap) | Uniqueness for unordered pairs and classification for small unit shifts. |
| argument | [All shifts](#packing) | One rotation for all embeddings and both norm bounds on the same set of powers. |
| argument | [Arc counts](#arcs) | Location and spacing for the reciprocal example. |
| argument | [Norms of differences and sums](#norms) | Control of the simultaneous tests and the indicated smoothed weights. |
| argument | [Torsion normalization](#cyclotomic) | Exact small set and size of the smoothed sum after excluding the origin. |
| argument | [Open implication](#limits) | Separation between the packing hypothesis on records and its extension to the control family. |
| dependency | [C1023 v1](Yin_C_G1023_v1.md#statement) | Embedding coordinates and weights. |
| dependency | [C1023 v1](Yin_C_G1023_v1.md#lattice) | Full rank of the embedded order and convergence. |
| dependency | [C1023 v1](Yin_C_G1023_v1.md#powers) | Weight of a record power. |
| dependency | [C1023 v1](Yin_C_G1023_v1.md#shallow) | Reciprocal control family. |
| dependency | [C1023 v1](Yin_C_G1023_v1.md#cyclotomic) | Explicit example with many roots of unity. |
| dependency | [C1023 v2](Yin_C_G1023_v2.md#orders) | Order family and sum on strict records. |
| dependency | [C1023 v2](Yin_C_G1023_v2.md#tails) | Convergence of the tail estimate. |
| dependency | [C1023 v2](Yin_C_G1023_v2.md#count) | Uniform counting bound at fixed height. |
| dependency | [C1023 v2](Yin_C_G1023_v2.md#gap) | Criterion for bounded normalized sums. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Integral convention. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure in one variable. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Boundary values in the circular mean. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Minima at strict decreases. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Absolute logarithmic height. |
| dependency | [../audits/literature/BZ97/readme.md](../audits/literature/BZ97/readme.md#sum) | Zero sum with a nonzero inverse sum. |
| dependency | [C904 v272](Yin_C_G0904_v272.md#height) | Height bounds for short additive relations. |
| dependency | [C904 v272](Yin_C_G0904_v272.md#reciprocal) | Inversion of the small additive relation. |
| dependency | [C345 v730](Yin_C_G0345_v730.md#statement) | Consecutive powers at both signs. |
| dependency | [C345 v730](Yin_C_G0345_v730.md#auxiliary) | Positive terms of the auxiliary estimate. |
| dependency | [C147 v179](Yin_C_G0147_v179.md#family) | Polynomial, degree and torsion. |
| dependency | [C147 v179](Yin_C_G0147_v179.md#windows) | Positions of the roots of the reciprocal examples. |
| dependency | [C147 v179](Yin_C_G0147_v179.md#measure) | Limiting measure. |
| dependency | [../audits/literature/DTU17/readme.md](../audits/literature/DTU17/readme.md#edition) | Index and angular normalization of the kernel. |
| review | [R3220](../audits/reviews/Yin_R_G3220_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3221](../audits/reviews/Yin_R_G3221_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-one-shift-and-many-shifts)
