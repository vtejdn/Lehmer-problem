---
author: Yin
---

# Mahler gaps from a diagonal metric or a rational sum of squared root moduli

The first result extends the [Hermitian Laurent determinant argument](Yin_C_G0934_v1.md#statement) to integral matrices that are normal in a positive diagonal metric with rational function entries.
A nonreal eigenvalue gives a separate lower bound.
For real spectrum, products of opposite entries replace the squared absolute values in the Hermitian argument.
The second result applies directly to polynomials, including determinants of arbitrary integral Laurent polynomial matrices.
It requires a rationality condition on the roots in one variable and allows nonmonic fibres.

<a id="statement"></a>
## Two sufficient conditions for a uniform bound

Let \(r\ge0\), \(X=(X_1,\ldots,X_r)\), \(\mathcal R=\mathbb Z[X_1^{\pm1},\ldots,X_r^{\pm1}]\) and \(\mathcal K=\mathbb Q(X)\).
Write \(f^*(X)=f(X^{-1})\) for \(f\in\mathcal K\) and include transposition for matrices.
At torus points these operations give complex conjugation and the adjoint wherever defined.
All variables, including \(z\), are independent.
We use the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) \(m(P)=\int\log|P|\) on the full torus with Haar probability measure and natural logarithms.
The zero-dimensional torus is a point.
Root and eigenvalue lists count algebraic multiplicities unless we explicitly sum over distinct eigenvalues using their spectral projections.

<a id="matrix"></a>
### A reciprocal determinant

Let \(A\in M_n(\mathcal R)\), \(n\ge1\), and put
\[
 F(z,X)=\det\big((1+z^2)I_n-zA(X)\big).
\]
Assume that a diagonal \(H=H^*\in M_n(\mathcal K)\) is positive definite at almost every torus point and that
\[
 A A^\dagger=A^\dagger A,\qquad A^\dagger=H^{-1}A^*H .
\]
Thus \(H\) is invertible over \(\mathcal K\).
There is no uniform bound on the condition number in this hypothesis.
With the [second choice of constants in C934 v1](Yin_C_G0934_v1.md#alternative), set
\[
 b=2^{-11}e^{-8\pi},\qquad
 k=1+\left\lfloor\frac{\operatorname{arcosh}2}{b}\right\rfloor,\qquad
 \gamma=\frac{\log(11/4)}{12},\qquad c=\frac{\gamma}{2k}.
\]
Then
\[
                    m(F)=0\quad\text{or}\quad m(F)\ge c.              \tag{1}
\]
If \(A(x)\) has a nonreal eigenvalue at even one \(x\in\mathbb T^r\), then \(m(F)\ge\operatorname{arsinh}(1/4)\).
For example, the hypothesis allows the nonsymmetric constant matrix with rows \((0,1)\) and \((q,0)\) for any positive integer \(q\), with \(H=\operatorname{diag}(q,1)\).

<a id="roots"></a>
### A rational function of the base variables

Take any nonzero integral Laurent polynomial in \(z,X\).
Multiply by a power of \(z\) to write it as
\[
             P(z,X)=\sum_{j=0}^d a_j(X)z^j,\qquad
              a_j\in\mathcal R,\qquad a_0a_d\ne0 .
\]
This preserves its measure.
If \(d=0\) the measure is just \(m(a_0)\), so take \(d\ge1\).

<a id="root-sum"></a>
**Definition.**
At a regular point \(x\in\mathbb T^r\), meaning \(a_0(x)a_d(x)\ne0\), let
\[
  S_P(x)=\sum_{j=1}^d|\alpha_j(x)|^2,\qquad
  P(z,x)=a_d(x)\prod_{j=1}^d(z-\alpha_j(x)).
\]
The rationality hypothesis is that there is a single pair \(U,V\in\mathcal R\), with \(V\ne0\), such that
\[
                 V(x)S_P(x)=U(x) \quad\text{for almost every regular }x.       \tag{2}
\]
This concerns a single rational function over \(\mathbb Q\) throughout the base.

If (2) holds and some regular fibre has a root off the unit circle, then
\[
            \boxed{\displaystyle m(P)\ge \tfrac12\log\varphi},
            \qquad \varphi=(1+\sqrt5)/2.                              \tag{3}
\]
If every regular fibre has only unit-circle roots, then \(m(P)=m(a_d)\).
In particular, when \(m(a_d)=0\), (2) gives the alternative of zero or the bound (3).
No restriction on the numbers of real, nonreal, interior or exterior roots is imposed separately.
For a matrix polynomial this assertion uses the entire nonzero determinant as \(P\), including its leading coefficient and every factor.

<a id="proof"></a>
## Proof of the matrix bound

We use the [scalar estimate and integrability argument in C934 v1](Yin_C_G0934_v1.md#scalar), including [the conclusion in the rational identity case](Yin_C_G0934_v1.md#identity).
In particular nonzero Laurent polynomials have null zero sets and integrable logarithms of their moduli, and integral ones have nonnegative logarithmic measure.
A rational identity on a full-measure part of the torus therefore holds in \(\mathcal K\) after clearing denominators.

For \(\lambda\in\mathbb C\), choose a solution of \(w+w^{-1}=\lambda\) with \(|w|\ge1\), and write \(g(\lambda)=\log|w|\).
The two solutions are reciprocal, so this value is unambiguous.
For real \(\lambda\) it equals the function \(a(\lambda)\) of C934 v1, zero for \(|\lambda|\le2\) and \(\operatorname{arcosh}(|\lambda|/2)\) otherwise.
For the eigenvalues \(\lambda_j(x)\) of \(A(x)\), put
\[
 G(x)=\sum_{j=1}^n g(\lambda_j(x)).
\]
The factorization into \(z^2-\lambda_j(x)z+1\) and the [one-variable Jensen formula in Den09, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) give
\[
                          m(F)=\int_{\mathbb T^r}G(x)\,dx .           \tag{4}
\]
The logarithm is integrable as above.
The root multiset of a polynomial varies continuously where the leading coefficient stays nonzero.
Indeed, surround its distinct roots at a given point by disjoint arbitrarily small disks.
On each boundary the perturbation is uniformly smaller than the original modulus for nearby coefficients, so [Sha23, Corollary 7.44, pp. 83–84](../audits/literature/Sha23/Yin_U001.md#rouche-disk) preserves each count.
The counts exhaust the degree.
This applies both to the eigenvalues and to the reciprocal quadratic, so \(G\) is continuous.

<a id="defect"></a>
### Detecting nonreal eigenvalues

Work first on the full-measure open set where the entries of \(H\) are regular and \(H(x)>0\).
Let \(B=H^{1/2}AH^{-1/2}\) pointwise there.
The same similarity carries \(A^\dagger\) to \(B^*\), hence \(B\) is normal.
Its Hermitian real and imaginary parts commute.
Diagonalize the first and then the second on each invariant eigenspace of the first, using the [Hermitian spectral resolution in Tro22, Notation, PDF p. 12](https://www.tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=12).
This gives a common orthonormal eigenbasis and
\[
                  S=\operatorname{tr}(AA^\dagger)\in\mathcal K,\qquad
                  S(x)=\sum_j|\lambda_j(x)|^2 .
\]

In fact \(S\in\mathcal R\).
To see integrality without choosing algebraic branches, let \(L=A\otimes A^*\) and on the \(n\)-fold tensor power of its space sum the \(n\) matrices acting as \(L\) on one factor and as the identity on the others.
This sum has entries in \(\mathcal R\).
At the points under consideration \(L(x)\) has eigenvalues \(\lambda_i(x)\overline{\lambda_j(x)}\) by tensoring eigenvectors.
Taking one eigenvector for each paired value \(|\lambda_j(x)|^2\) in its own tensor factor shows that the sum has \(S(x)\) as an eigenvalue.
Thus its monic characteristic polynomial vanishes at \(S\) in \(\mathcal K\).
In the unique factorization ring \(\mathcal R\) a prime in the reduced denominator of \(S\) would divide its numerator on clearing this monic equation.
We use here [the Laurent factorization argument of C934 v1](Yin_C_G0934_v1.md#identity).

Consequently
\[
 D=2S-\operatorname{tr}(A^2)-(\operatorname{tr}(A^2))^*\in\mathcal R,\qquad
 D(x)=4\sum_j(\Im\lambda_j(x))^2 .
\]
Continuity extends the last equality to the entire torus.
Writing \(w=e^{g+i\theta}\) gives \(|\Im\lambda|\le2\sinh g\).
Since \(\sinh(u+v)\ge\sinh u+\sinh v\) for \(u,v\ge0\), we have \(D(x)\le16\sinh^2G(x)\).
If \(D\ne0\), then \(G>0\) almost everywhere and
\[
 0\le m(D)\le \log16+2\int\log\sinh G
             \le\log16+2\log\sinh m(F).                              \tag{5}
\]
Indeed \(G\) is bounded on the compact torus, so \(\log\sinh G\) is bounded above.
It has the integrable lower bound \((\log D-\log16)/2\) almost everywhere.
The tangent line at the positive mean (4) majorizes \(\log\sinh t\) because its second derivative is \(-1/\sinh^2t\).
This gives the asserted bound for nonreal spectrum, which exceeds \(c\) since \(c<1/12\) and \(\operatorname{arsinh}(1/4)\ge1/\sqrt{17}\) by integration.

<a id="opposite"></a>
### Bounding a Hermitian matrix without integral entries

Suppose \(0<m(F)<c\).
By (5) all eigenvalues of \(A(x)\) are real everywhere and \(B\) is Hermitian wherever constructed.
Write \(C_j(w+w^{-1})=w^j+w^{-j}\) for the integral [trace Chebyshev polynomials of C934 v1, (4)](Yin_C_G0934_v1.md#scalar).
Set \(T=C_k(A)\), \(Q=C_k(B)\), and \(f_i=(C_{2k}(A))_{ii}\).
Diagonal similarity preserves diagonal entries of all powers.
Thus \(f_i\in\mathcal R\) agrees almost everywhere with the \(i\)-th diagonal entry of \(C_{2k}(B)\).
In a unitary diagonalization \(B=U_B\operatorname{diag}(\lambda_j)U_B^*\) this entry is the convex combination of the \(C_{2k}(\lambda_j)\) with weights \(|(U_B)_{ij}|^2\).
In particular \(f_i=f_i^*\) since it is real almost everywhere.
Monotonicity of \(a(y)\) in \(|y|\), the identity \(a(C_{2k}(y))=2k\,a(y)\) for real \(y\), and (4) give
\[
  \int a(f_i(x))\,dx
       \le 2k\int\max_j g(\lambda_j(x))\,dx
       \le 2k\,m(F)<\gamma.
\]
Use [C934 v1, (5)](Yin_C_G0934_v1.md#scalar) with denominator one and \(p=11\), including [the identity case](Yin_C_G0934_v1.md#identity).
It follows that \(|f_i|\le2\) everywhere.

For each \(i,j\) define \(q_{ij}=T_{ij}T_{ji}\in\mathcal R\).
The diagonal ratios cancel, and Hermitian symmetry of \(Q\) gives
\[
 q_{ij}(x)=Q_{ij}(x)Q_{ji}(x)=|Q_{ij}(x)|^2,\qquad
 \sum_j q_{ij}(x)=(T^2)_{ii}(x)=2+f_i(x)\le4.                       \tag{6}
\]
The middle polynomial identity is \(C_k^2=2+C_{2k}\).
Every \(q_{ij}\) is nonnegative by continuity and its integral is its integer constant coefficient.
If it is nonzero, this integral is at least one.
Integrating (6) leaves at most four nonzero polynomials in each row.
Wherever \(B\) is defined, each row of \(Q\) therefore has at most four nonzero entries and Euclidean norm at most two.
Its absolute row sum is at most four.
Using a component of largest modulus in each eigenvector yields \(|C_k(\lambda_j(x))|\le4\).
Since \(k g(\lambda_j)=a(C_k(\lambda_j))\) for real \(\lambda_j\), this gives
\[
          \max_j g(\lambda_j(x))\le\frac{\operatorname{arcosh}2}{k}<b .          \tag{7}
\]
The left side extends continuously across the exceptional set.

<a id="moments"></a>
### Integral diagonal moments after averaging

For each coordinate \(i\), give each distinct eigenvalue \(\lambda\) of \(B(x)\) the weight
\(w_{i,\lambda}(x)=\|\Pi_\lambda(x)e_i\|^2\), with \(\Pi_\lambda\) its orthogonal spectral projection.
These weights sum to one.
They may be integrated without any choice of eigenvectors.
Indeed the ordered real eigenvalues are continuous, and on each Borel set with a fixed pattern of equalities the projection equals
\[
               \Pi_\lambda=\prod_{\mu\ne\lambda}\frac{B-\mu I}{\lambda-\mu},
\]
over the other distinct eigenvalues.
We integrate on the full-measure set where \(B\) is defined.

By (4) a set of positive measure has an eigenvalue outside \([-2,2]\).
The sum over coordinates of the weights at any such eigenvalue is the trace of its orthogonal projection, hence its multiplicity.
Choose \(i\) for which the integral of the total exterior weight is positive.
Following [C917 v221, spectral argument](Yin_C_G0917_v221.md#spectral), form two positive measures by integrating the following point masses against \(dx\).
For \(|\lambda|>2\), put mass \(w_{i,\lambda}\) at \(2g(\lambda)\) in \(\tau\).
For \(\lambda=2\cos\theta\in[-2,2]\), with \(0\le\theta\le\pi\), put mass \(w_{i,\lambda}\) at each of \(e^{2\mathrm i\theta}\) and \(e^{-2\mathrm i\theta}\) in \(\rho\), adding coincident masses.
Then \(\tau\) has mass \(0<W\le1\) on \((0,g_0]\), with \(g_0=2\operatorname{arcosh}(2)/k\), and \(\rho\) has mass \(V\le2\) on \(\mathbb T\).
For every integer \(\ell\ge0\), the even powers in the Chebyshev formula remove the exterior sign and give
\[
 \int (e^{\ell u}+e^{-\ell u})\,d\tau(u)+\int z^\ell\,d\rho(z)
 =\int (C_{2\ell}(B(x)))_{ii}\,dx
 =\int (C_{2\ell}(A(x)))_{ii}\,dx\in\mathbb Z .
\]
The last equality uses diagonal similarity, and the last integral extracts a constant coefficient.
Apply the [measure estimate in C917 v221, (1)](Yin_C_G0917_v221.md#statement) directly to these averaged measures.
It gives
\[
 g_0\ge\min\{1/16,1/(32W),2^{-10}e^{-4\pi V}\}
       \ge 2^{-10}e^{-8\pi}=2b,
\]
contradicting (7).
This proves (1).

<a id="polynomial-proof"></a>
## Proof for a rational sum of squared root moduli

We adapt the [whole-fibre height comparison and truncation in C345 v156](Yin_C_G0345_v156.md#grid).
Here the grid can contain many Galois orbits.
We keep them together in one integer polynomial, so that its primitive factors account for all finite places.

<a id="regular"></a>
### A single exceptional set defined over the rationals

The root continuity argument following (4) applies on the open regular set, including fibres with repeated roots.
Thus \(VS_P-U\) is continuous there and vanishes everywhere there by (2), since each nonempty open set has positive Haar measure.
In particular the rational formula holds at every regular torsion point with \(V\ne0\).
For \(r>0\) the union of the torsion grids has measure zero, so the passage from almost everywhere to every regular point is essential here.

If all roots on a regular fibre have modulus one, then both
\[
                U-dV,\qquad a_0a_0^*-a_da_d^*                        \tag{8}
\]
vanish at that point.
Conversely, if both Laurent polynomials vanish identically, then at regular points with \(V\ne0\) the \(d\) positive numbers \(|\alpha_j|^2\) have arithmetic mean one and product \(|a_0/a_d|^2=1\).
Equality of arithmetic and geometric means makes every modulus one.
Continuity gives the same conclusion at the remaining regular points.
Whenever all regular fibres have only unit-circle roots, integration of the one-variable Jensen formula gives \(m(P)=m(a_d)\), since the excluded end-coefficient zeros have measure zero.

Suppose now that some regular fibre has a root off the circle.
Choose a nonzero polynomial \(J\) from (8) and let \(E=a_0a_dVJ\in\mathcal R\setminus\{0\}\).
For \(N\ge1\) put
\[
 \mu_N=\{\zeta\in\mathbb C:\zeta^N=1\},\qquad
 \Omega_N=\{x\in\mu_N^r:E(x)\ne0\},\qquad L_N=|\Omega_N|.
\]
Every retained fibre has degree \(d\), has no zero root and has at least one root off the circle.
Since \(E\) has rational coefficients, every automorphism of the cyclotomic field \(\mathbb Q(\mu_N)\) permutes \(\Omega_N\).
We never discard individual fibres by testing their archimedean root moduli.

We have \(L_N/N^r\to1\).
Indeed the indicator of \(E=0\) is bounded above by \(\max(0,1-t|E|)\) for every \(t>0\).
For each fixed \(t\), the full rectangular grid mean of this continuous function converges by Riemann sums to its integral, which tends to zero as \(t\to\infty\) by the null zero set property.
Thus the mean over \(\Omega_N\) of any fixed continuous function also tends to its Haar integral.
For \(r=0\) the retained grid is always the single point.

<a id="conjugation"></a>
### Complex conjugation on the splitting field

For \(N\) large enough that \(L_N>0\), form
\[
                        P_N(z)=\prod_{x\in\Omega_N}P(z,x).
\]
Its coefficients belong to \(\mathbb Z[\zeta_N]\) for a primitive \(N\)-th root \(\zeta_N\).
Every element \(f(\zeta_N)\) of this ring is an algebraic integer, since it is an eigenvalue of \(f(C)\) for an integer polynomial \(f\) and the permutation matrix \(C\) of an \(N\)-cycle.
The coefficients are fixed by the full Galois group of \(\mathbb Q(\mu_N)/\mathbb Q\), hence they are rational algebraic integers and \(P_N\in\mathbb Z[z]\).
Write its roots as \(\beta_1,\ldots,\beta_{dL_N}\).
The same permutation of the grid gives
\[
              s=\sum_j|\beta_j|^2=\sum_{x\in\Omega_N}U(x)/V(x)\in\mathbb Q.      \tag{9}
\]
Rationality comes from summing the rational function over the grid.
We have yet to show that conjugation commutes with the Galois action on the roots.

In fact for any nonconstant rational polynomial this rationality of the sum is equivalent to centrality of complex conjugation on its splitting field \(K\subset\mathbb C\).
Let \(\iota\) denote complex conjugation on \(K\).
Both \((\sigma\beta_j)_j\) and \((\sigma\iota\beta_j)_j\) permute the multiset of roots for \(\sigma\in\operatorname{Gal}(K/\mathbb Q)\).
If \(s\) is rational, then
\[
 \sum_j\big|\sigma\iota\beta_j-\overline{\sigma\beta_j}\big|^2
       =2s-2\Re\sum_j(\sigma\iota\beta_j)(\sigma\beta_j)
       =2s-2\Re\sigma(s)=0 .
\]
Thus \(\sigma\iota=\iota\sigma\) on every root, hence on \(K\).
Conversely, centrality gives \(\sigma(s)=\sum_j|\sigma\beta_j|^2=s\) for every \(\sigma\), so \(s\in\mathbb Q\).

If \(\iota\) is trivial, then \(K\) is totally real since all its embeddings permute the roots.
Otherwise \(K\) has no real embedding, since every embedding has image \(K\).
Its fixed field \(K^+=K^\iota\) is totally real because each embedding of \(K^+\) extends to an automorphism of \(K\), which commutes with \(\iota\).
For \(t=u-\iota u\ne0\) in \(K\), every \(v\in K\) has the decomposition
\[
                v=\frac{v+\iota v}{2}
                    +t\,\frac{v-\iota v}{2t}\in K^++tK^+ .
\]
As \(t\notin K^+\), this makes \(K\) a totally imaginary quadratic extension of a totally real field, hence a [CM field](../audits/literature/Sch75/Yin_U001.md#sch75-self-inversive).
The Galois facts used here apply to the splitting fields of \(z^N-1\) and of the squarefree part of \(P_N\) in characteristic zero.
We use the [fixed-field facts in Hun74, V.2.2, V.2.4 and V.3.11, pp. 244–245 and 262–263](../audits/reviews/Yin_R_G1661_v1.md#sources-prior-coverage-and-decision-scope) and [extension of embeddings in V.3.8, pp. 260–261](../audits/reviews/Yin_R_G1779_v1.md#source-completeness-and-scope).
Indeed, on extending an embedding of \(K^+\) the two splitting fields over the identified subfields are both generated by the roots of the same rational polynomial.

<a id="heights"></a>
### Absolute heights including finite places

For each root \(\beta_j\) with \(|\beta_j|\ne1\), apply [Schinzel, Theorem 2, pp. 385–386, with the correction on p. 331 of the 1975 addendum](../audits/literature/Sch73/Yin_U001.md#theorem-2) to \(z-\beta_j\) over \(K\).
The constant coefficient is nonzero and \(1-\overline{\beta_j}z\) is not proportional to \(z-\beta_j\).
The [linear specialization in Sch73-U001](../audits/literature/Sch73/Yin_U001.md#linear-height) gives
\[
                         h_{\rm abs}(\beta_j)\ge\tfrac12\log\varphi.
\]
Indeed, write \((\beta_j)=\mathfrak a/\mathfrak b\) with coprime integral ideals and denote absolute ideal norms by \(\mathrm N\).
The content of \(z-\beta_j\) is \(\mathfrak b^{-1}\).
For \(D_K=[K:\mathbb Q]\) and \(b_0=(1-1/\sqrt5)/2\), the corrected first case of the theorem gives
\[
 \begin{aligned}
 \exp(D_K h_{\rm abs}(\beta_j))
 &=\mathrm N\mathfrak b\prod_{\sigma:K\hookrightarrow\mathbb C}
                               \max(1,|\sigma\beta_j|)\\
 &\ge\varphi^{D_K/2}
        (\mathrm N\mathfrak a\,\mathrm N\mathfrak b)^{b_0}
 \ge\varphi^{D_K/2}.
 \end{aligned}
\]
The exponent of \(\mathrm N\mathfrak b\) in the archimedean lower bound alone is \(-(1-b_0)\), and the finite places contribute the factor \(\mathrm N\mathfrak b\).
We use the corrected statement at the scope checked in that unit, without a new audit of Schinzel's proof.
The argument gives no such height bound for elements of a CM field having modulus one.

Factor \(P_N=c_N\prod_\nu p_\nu^{e_\nu}\) with \(c_N\) a nonzero integer and \(p_\nu\) distinct primitive irreducible integer polynomials with positive leading coefficients.
Here and in the Laurent factorization above we use [Hun74, III.6.11–14, pp. 162–164](../literature/pdf/Hun74.pdf#page=188) at the [primitive factorization scope checked in R1626](../audits/reviews/Yin_R_G1626_v1.md#finding).
By [Smy08-U001, pp. 322–327, absolute height normalization](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), each root of \(p_\nu\) has absolute logarithmic height \(m(p_\nu)/\deg p_\nu\).
Hence
\[
 \begin{aligned}
 \sum_{x\in\Omega_N}m_z(P(z,x))
     &=m(P_N)=\log|c_N|+\sum_\nu e_\nu m(p_\nu)\\
     &=\log|c_N|+\sum_{j=1}^{dL_N}h_{\rm abs}(\beta_j)
        \ \ge\ L_N\,\tfrac12\log\varphi .                            \tag{10}
 \end{aligned}
\]
Here \(m_z\) integrates only in \(z\).
The last step counts at least one off-circle root per retained fibre and uses nonnegativity of the other heights.
The leading coefficients of the primitive factors are included even when the roots are nonintegral.

<a id="limit"></a>
### An upper bound for the limiting mean

For \(T>0\) set
\[
            u_T(x)=\int_{\mathbb T}\log\max\{|P(z,x)|,e^{-T}\}\,dz
\]
with Haar probability measure in \(z\).
This is continuous on the whole base by uniform continuity of the truncated integrand on the compact product.
It majorizes the fibre measure at every retained point.
Therefore
\[
 \tfrac12\log\varphi
 \le \limsup_{N\to\infty}\frac1{L_N}\sum_{x\in\Omega_N}m_z(P(z,x))
 \le \int_{\mathbb T^r}u_T(x)\,dx .
\]
Subtract the truncated integrands from \(\log\max(1,\sup|P|)\) and apply monotone convergence as \(T\to\infty\).
The last integral decreases to \(m(P)\), which proves (3).
Only an upper bound for the limit superior is needed.
In particular the argument does not assert convergence of the untruncated grid means.

<a id="characteristic"></a>
### Ordinary characteristic polynomials in a rational metric

For \(A\in M_n(\mathcal R)\) consider instead \(P(z,X)=\det(zI_n-A(X))\).
In this application of (3) the metric \(H=H^*\in M_n(\mathcal K)\) may be **any** almost everywhere positive definite matrix satisfying \(AA^\dagger=A^\dagger A\) with \(A^\dagger=H^{-1}A^*H\).
Indeed, at each point of positivity the Hermitian spectral resolution gives a positive square root of \(H\).
The [similarity and trace calculation](#defect) then gives \(S_P=\operatorname{tr}(AA^\dagger)\) almost everywhere, since removing any common power of \(z\) removes only zero summands.
This proves (2) without requiring the square root to have rational entries.
The remaining polynomial is monic, so its measure is zero or at least \(\tfrac12\log\varphi\), including the case where removing zero roots leaves the constant one.
For the reciprocal determinant \(F\), diagonality is used in (6) and in the diagonal moments, and this application to \(P\) does not remove that hypothesis from (1).

<a id="obstruction"></a>
## A quartic obstruction and the remaining scope

For
\[
                        P_0(z)=z^4-z^3-z^2-z+1
\]
the substitution \(y=z+z^{-1}\) gives \(z^{-2}P_0(z)=y^2-y-3\).
Of the two roots \(y_\pm=(1\pm\sqrt{13})/2\), the larger exceeds two and the smaller lies in \((-2,2)\).
The real reciprocal pair contributes \(y_+^2-2\) to \(S_{P_0}\) and the unit-circle pair contributes two.
Thus
\[
                        S_{P_0}=\frac{7+\sqrt{13}}2\notin\mathbb Q .
\]
For \(r=0\) this contradicts (2), and multiplying by any product of cyclotomic polynomials only adds its degree to the sum.
The example concerns the roots in \(z\).
The diagonal metric in (1) concerns the matrix whose eigenvalues are the traces \(z+z^{-1}\), a different condition.

For comparison, [C228 v1](Yin_C_G0228_v1.md#normal-integral-gap) gives the sharp \(\log\varphi\) bound for the positive logarithmic measure of the ordinary characteristic polynomial of a normal unimodular integer matrix.
Its [mixed-conjugate obstruction](Yin_C_G0228_v1.md#mixed-conjugate-normal-obstruction) excludes a rational positive normalizing metric for a rational matrix with an irreducible factor having both real and nonreal roots, occurring once with coprime complementary factor.
It applies to the matrix's own characteristic roots.
Neither assertion of C228 is a premise here.
In particular the [conjugation calculation](#conjugation) uses all roots with their multiplicities and requires no matrix realization or simplicity hypothesis.

Both tests retain the full integral polynomial or determinant.
The rationality condition on \(S_P\) alone does not determine the coefficients or detect arbitrary denominators.
For example multiplying by a nonzero integer leaves \(S_P\) unchanged and adds the logarithm of its absolute value to the measure.
The arithmetic argument uses all coefficients in \(P_N\), consistent with the [limitation on linear observations in C910 v16](Yin_C_G0910_v16.md#statement).
When every regular fibre has only unit-circle roots, even \((z-1)a_d(X)\) leaves the unrestricted measure of \(a_d\).
Neither transfer supplies the required representations of arbitrary shrinking inputs or refutes either alternative of the unrestricted question.

<a id="origin"></a>
## Provenance and source scope

2026-12-15T17:29 UTC.
This proof draft is a project deduction by the assigned research agent for Sheng Yin under [G0001](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace), its [joint contract](../tasks/Yin_T_G0002_v1.md#contract) and the [current allocation](../strategies/Yin_S_G0001.md#adaptive-allocation).
The coordinating researcher's scalar argument in C934 v1 supplies the threshold in (1).
The present extension uses opposite entries and the averaged form of [C917 v221, (1)](Yin_C_G0917_v221.md#statement).
Only the original Laurent coordinates need be integral.
The proof of (3) uses (9) to obtain the field hypothesis for Schinzel's bound and adapts the [grid argument of C345 v156](Yin_C_G0345_v156.md#grid) to a union of orbits.
The cited source units and source checks supply the statements at the indicated scopes.
For Tro22 the passage checked is the self-adjoint spectral resolution, with the commuting-parts argument given above.
A bounded search on 2026-12-15 UTC for Mahler bounds on normal and symmetrizable integer matrices, rational sums of squared conjugate moduli, and Schinzel bounds on torsion specializations did not settle priority for these transfers.

## Assessment history

### Decision diagonal-and-root-sum

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:43 |
| status | proved |
| reason | Opposite entries control a diagonal change of metric and allow the direct use of integral moments. In the second assertion a rational sum at the regular torsion fibres forces the conjugation condition in the height estimate. The residual measure of the leading coefficient is retained in full. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both the [matrix assertion](#matrix) for a positive diagonal metric and the [polynomial assertion](#roots) with a single [rational sum](#root-sum), including the alternatives and the characteristic polynomial application. |
| argument | [Reciprocal determinant](#matrix) | Diagonal metric, exact constants in (1), any nonreal witness and the nonsymmetric example. |
| argument | [Laurent polynomial](#roots) | Nonzero end coefficients, monomial shift, nonmonic fibres and width zero. |
| argument | [Root sum](#root-sum) | Regular points, one rational expression in (2), (3), the leading coefficient alternative and determinant scope. |
| argument | [Matrix proof](#proof) | Integrability, reciprocal factors, (4), root continuity at collisions and exceptional points. |
| argument | [Nonreal spectrum](#defect) | Similarity, rational trace, tensor eigenvalue, Laurent integrality, continuity, logarithms and (5). |
| argument | [Opposite entries](#opposite) | Scalar threshold, diagonal preservation, (6), row support, eigenvalue bound and strict rounding in (7). |
| argument | [Moments](#moments) | Measurable weights, visibility, all integral moments, both signs, doubled lifts, masses and contradiction. |
| argument | [Polynomial proof](#polynomial-proof) | Whole product over a union of orbits and the complete argument through the limit. |
| argument | [Regular set](#regular) | Extension of (2), both tests (8), exceptional set, Galois stability, density and retained means. |
| argument | [Conjugation](#conjugation) | Integer product, rationality (9), both directions of centrality, embeddings and field alternatives. |
| argument | [Heights](#heights) | Corrected linear case, nonintegral roots, content, primitive factors, multiplicities and (10). |
| argument | [Limit](#limit) | Continuous majorants, order of limits, singular fibres and direction of the limsup inequality. |
| argument | [Characteristic polynomial](#characteristic) | Normality in a general rational metric, removal of zero roots, monicity and constant residual. |
| argument | [Obstruction](#obstruction) | Quartic computation, cyclotomic padding, comparisons, full arithmetic input and residual measure. |
| argument | [Provenance](#origin) | Roles of the scalar, moment and grid arguments and external statements, without a priority determination. |
| dependency | [Hermitian setting](Yin_C_G0934_v1.md#statement) | Involution, variables and normalization for the extension. |
| dependency | [Scalar lemma](Yin_C_G0934_v1.md#scalar) | Direct check of integrability, recurrence, (4), all hypotheses of (5), clearing and strict bound. |
| dependency | [Scalar identity](Yin_C_G0934_v1.md#identity) | Direct check of the zero case, divisibility, support and denominator arguments and everywhere conclusion. |
| dependency | [Second constant](Yin_C_G0934_v1.md#alternative) | Values of the rate, integer cutoff and threshold only. |
| dependency | [Positive rates](Yin_C_G0917_v221.md#statement) | Exact minimum in (1), arbitrary positive rates and every nonnegative moment. |
| dependency | [Curvature](Yin_C_G0917_v221.md#curvature) | Crossing, interval length, all twists, convolution and constants for general measures. |
| dependency | [Spectral construction](Yin_C_G0917_v221.md#spectral) | Even trace powers, positive weights and coincident lifts only. |
| dependency | [Measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Section 1, pp. 1–2, Haar probability, monomials and the one-variable root formula. |
| dependency | [Boundary zeros](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula (1.2) with monomials removed and zeros on the circle. |
| dependency | [Disk counts](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44, pp. 83–84, strict boundary comparison with multiplicities. |
| dependency | [First-kind convention](Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | DLMF 18.5.1 under \(C_j(Y)=2T_j(Y/2)\), attribution only. |
| dependency | [Tonelli](../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15, pp. 200–201, nonnegative Borel functions on finite product spaces. |
| dependency | [Dominated convergence](../literature/pdf/Tao11--author-preliminary.pdf#page=127) | Theorem 1.4.49, p. 111, decay of the integral of the exceptional-set majorants. |
| dependency | [Monotone convergence](../literature/pdf/Tao11--author-preliminary.pdf#page=123) | Theorem 1.4.44, p. 107, increasing differences from the uniform upper bound. |
| dependency | [Factorization](../literature/pdf/Hun74.pdf#page=188) | III.6.11–14, pp. 162–164, content and primitive irreducibles over the fraction field. |
| dependency | [Polynomial rings](../literature/pdf/Hun74.pdf#page=190) | III.6.14, unique factorization before Laurent localization. |
| dependency | [Root action](../literature/pdf/Hun74.pdf#page=270) | V.2.2, p. 244, automorphisms preserving roots. |
| dependency | [Fixed field](../literature/pdf/Hun74.pdf#page=271) | V.2.4, p. 245, fixed field of the full Galois group. |
| dependency | [Extension](../literature/pdf/Hun74.pdf#page=286) | V.3.8, pp. 260–261, extending the identification with the image of the fixed subfield. |
| dependency | [Splitting fields](../literature/pdf/Hun74.pdf#page=288) | V.3.11, pp. 262–263, separable irreducible factors for both full groups. |
| dependency | [R1626](../audits/reviews/Yin_R_G1626_v1.md#finding) | Prior Hun74 primitive factorization check only. |
| dependency | [R1661](../audits/reviews/Yin_R_G1661_v1.md#sources-prior-coverage-and-decision-scope) | Prior Hun74 checks on roots of unity and fixed fields. |
| dependency | [R1779](../audits/reviews/Yin_R_G1779_v1.md#source-completeness-and-scope) | Prior Hun74 extension check only. |
| dependency | [Field convention](../audits/literature/Sch75/Yin_U001.md#sch75-self-inversive) | CM fields and coefficientwise conjugate reciprocity. |
| dependency | [Corrected theorem](../audits/literature/Sch73/Yin_U001.md#theorem-2) | Theorem 2, first case, all embeddings and both ideal exponents. |
| dependency | [Linear height](../audits/literature/Sch73/Yin_U001.md#linear-height) | Exact degree-one specialization, denominator ideal and field-normalized inequality. |
| dependency | [Absolute height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive minimal polynomial, extension invariance, finite places and degree normalization. |
| support | [Earlier grid](Yin_C_G0345_v156.md#grid) | Single-orbit heights and upper truncation as precedent only. |
| support | [Normal comparison](Yin_C_G0228_v1.md#normal-integral-gap) | Sharp ordinary unimodular bound only. |
| support | [Mixed roots](Yin_C_G0228_v1.md#mixed-conjugate-normal-obstruction) | Single mixed factor and coprime complement for a rational metric, comparison only. |
| support | [Rank comparison](Yin_C_G0910_v16.md#statement) | Reciprocal input and degree-preserving hypotheses only. |
| review | [R1934](../audits/reviews/Yin_R_G1934_v1.md#finding) | Independent whole-proof review of the scalar argument, the matrix constants, the torsion sampling, the nonmonic case and the obstruction. |

## Current assessment

[Selected decision](#decision-diagonal-and-root-sum)
