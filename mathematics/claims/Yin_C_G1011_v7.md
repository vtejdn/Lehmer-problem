---
author: Yin
---

# Inverse construction and extreme roots for finite free multiplication at unequal ranks

<a id="origin"></a>
## The extent of the construction

On 31 December 2026 UTC I developed this argument as a delegated proof writer for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [finite free multiplication strategy](../strategies/Yin_S_G0075.md#mechanism) seeks a construction of small positive total logarithmic measures from two nonscalar inputs.
The [equal rank bound](Yin_C_G1011_v1.md#statement) charges a large denominator when the two equal ranks grow sublinearly and the largest output root approaches four.
The [prime overlap test](Yin_C_G1011_v2.md#statement) has hypotheses on positive multiplicities of order the ambient degree.
The [factor test](Yin_C_G1011_v3.md#statement) addresses extraction from rational outputs.
Here I examine integrality of the whole monic output when the smaller rank grows sublinearly and the larger rank is arbitrary.
I give an exact inverse construction with prescribed output and a restriction on how much of the second input sum can lie in one entry.

<a id="statement"></a>
## Realization of positive traces and bounds on the largest input entry

Fix integers \(1\le r\le s\le n\).
Use a list \(a=(a_1,\ldots,a_r)\) of positive real numbers and a list \(b=(b_1,\ldots,b_n)\) of nonnegative real numbers with exactly \(s\) positive entries.
Count multiplicities throughout.
The degree \(n\) inputs and the reduced output are
\[
 P_a(X)=X^{n-r}\prod_{i=1}^r(X-a_i),\qquad
 P_b(X)=\prod_{j=1}^n(X-b_j),\qquad
 f(X)=\sum_{\ell=0}^r(-1)^\ell
          \frac{e_\ell(a)e_\ell(b)}{\binom n\ell}X^{r-\ell},
\]
where \(e_\ell\) is elementary symmetric and \(e_0=1\).
Thus \(P_a\boxtimes_n P_b=X^{n-r}f\) by [MSS15, arXiv v2, Definition 1.4, p. 3, (4)](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions).
The \(r\) roots \(\lambda_i\) of \(f\) are positive by the [polarization and sign argument](#slots).
A scalar input has all \(n\) roots equal, including the zero entries in this comparison.

For a monic polynomial \(U\) of degree \(d\) with all roots strictly positive and real put
\[
 \mathcal L_U(z)=z^d U(2+z+z^{-1}),\qquad
 \mathcal E(U)=\sum_{U(\lambda)=0,\ \lambda>4}
                       \operatorname{arcosh}((\lambda-2)/2).
\]
Then \(m(\mathcal L_U)=\mathcal E(U)\) for total logarithmic Mahler measure with natural logarithms.
For monic integral \(U\), positive cost is equivalent to the existence of a nontorsion root of the lift, meaning a root of infinite multiplicative order.

**Realization and gap.**
Every squarefree monic integer polynomial \(U\) of degree \(r\ge2\) with all roots strictly positive and real occurs as \(f\) with two nonscalar monic integer inputs.
One can take any sufficiently large \(s\) depending on \(U\), with \(b\) consisting of \(s\) ones and \(n-s\) zeros at the dimension
\[
                 n=(s)_r,\qquad (v)_j=v(v-1)\cdots(v-j+1),\qquad (v)_0=1 .
\]
When all roots are at most five, one can fix the dimensions and \(b\) before choosing \(U\) by taking
\[
                   s=s_r=1+4r^2\,11^r\,5^{r^3},\qquad n=n_r=(s_r)_r .
\]
The following assertions are equivalent.

* There is a constant \(\eta>0\) such that \(\mathcal E(U)\ge\eta\) whenever \(\mathcal E(U)>0\) for any nonconstant monic integer polynomial \(U\) of unrestricted degree with all roots strictly positive and real.
  This includes reducible polynomials and arbitrary multiplicities.
* There is no sequence with \(r\to\infty\), \(r=o(n)\), \(r\le s\le n\), both degree \(n\) inputs nonscalar and integral, the entire \(f\) integral and \(0<\mathcal E(f)\to0\).
* There is no such sequence even with the prescribed \(s_r,n_r,b\) above and \(f\) irreducible over \(\mathbb Q\).

**Finite bounds.**
Write
\[
 \begin{aligned}
 S&=\sum_{j=1}^n b_j,\qquad x_i=(S/n)a_i,\qquad y_j=(n/S)b_j,\\
 u&=\frac1r\sum_i a_i,\qquad v=\frac Ss,\qquad
 \mu=\frac1r\sum_i\lambda_i=\frac1r\sum_i x_i=\frac{suv}{n},\\
 L&=\max_i\lambda_i,\qquad \rho=r/n,\qquad H=\max_j y_j,\qquad
 \Delta=\rho H=\frac{r\max_j b_j}{S},\qquad G(t)=\frac{f'(t)}{r f(t)} .
 \end{aligned}
\]
The equality of means follows from the coefficient at degree \(r-1\).
These bounds hold for real input lists as above without integrality or any prescribed upper bound on their entries.
For every real \(t>L\),
\[
 \boxed{\quad \mu G(t)\le
       \frac{1+\rho(tG(t)-1)}{\Delta}+\frac{L}{r(t-L)} .\quad}        \tag{1}
\]
For \(x_i,\lambda_i\) each ordered increasingly,
\[
 \max_i x_i\le L,\qquad \mu\Delta\le L,\qquad
 (1-2\sqrt\Delta-\rho)x_i\le\lambda_i\le(1+\sqrt\Delta)^2 x_i .        \tag{2}
\]

**Integral sequences.**
Suppose \(P_a,P_b,f\) are integral, the inputs are nonscalar, \(r\to\infty\), \(\rho\to0\), \(L>4\) and \(L\to4\).
These hypotheses on \(L\) hold whenever \(0<\mathcal E(f)\to0\).
Then
\[
                  r/s\longrightarrow0 .                            \tag{3}
\]
Along all squarefree outputs we have \(\Delta\to0\), \(\mu\to2\) and \(\max_i|\lambda_i/x_i-1|\to0\) in the ordering of (2).
In particular these conclusions hold along \(s\le n-r\).

Along the outputs with a repeated root, for all sufficiently large indices the number of copies of \(1\) in \(b\) is \(n-k\) with \(1\le k<r\).
Write \(m_\alpha\) for the multiplicity of each distinct value \(\alpha\) in \(a\).
Put
\[
 D(X)=\prod_\alpha(X-\alpha)^{(m_\alpha-k)_+},\qquad
 F=f/D,\qquad B=\prod_\alpha(X-\alpha)^{\min(m_\alpha,k)},\qquad
 h=\sum_\alpha\min(m_\alpha,k),
\]
where \(w_+=\max(w,0)\).
Then \(F,B\) are monic integral of degree \(h\), \(F\) is squarefree and
\[
             h\longrightarrow\infty,\qquad k=o(h),\qquad
             \rho\sum_j(b_j-1)_+=o(h).                              \tag{4}
\]
Both residual root distributions tend to the law of \(2+2\cos\theta\) at uniform angle on \([0,2\pi]\).
On every subsequence with \(\Delta\) bounded below by a positive constant, eventually the repeated case holds and \(h=o(r)\).

<a id="lift"></a>
## Cost and integrality of the whole lift

I use the Haar probability integral in [Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
The [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
 m\left(c\prod_j(z-\beta_j)\right)=\log|c|+\sum_j\log\max(1,|\beta_j|),
 \qquad c\ne0 .
\]
The cited derivation includes circle zeros.
Each \(\lambda>0\) supplies \(z^2+(2-\lambda)z+1\), whose two roots lie on the circle for \(\lambda\le4\) and are \(\exp(\pm\operatorname{arcosh}((\lambda-2)/2))\) for \(\lambda>4\).
The \(n-r\) omitted zeros supply \((z+1)^{2(n-r)}\).
This gives the cost formula and \(4<L\le2+2\cosh\mathcal E(f)\) for positive cost.

For the torsion assertion I use the elementary argument for the [Kronecker characterization reported in Smy08, arXiv v2, p. 322](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
If \(\mathcal E(U)=0\) and \(U\) is integral, all the roots of the monic integral lift have modulus one.
For each positive integer power the list of powered roots still has a monic integral polynomial, since its coefficients are symmetric integer polynomials in the original roots.
Equivalently one can take the characteristic polynomial of that power of the integer companion matrix.
The binomial coefficient bounds at the fixed degree give only finitely many such polynomials.
Thus each root has finitely many powers and is a root of unity.
An exterior root always has infinite order.
Integrality matters in the zero cost implication.

For \(U(X)=\sum_{\ell=0}^d c_\ell X^{d-\ell}\), the lift has terms \(c_\ell z^\ell(1+z)^{2(d-\ell)}\).
Successive coefficients starting at degree zero recover all \(c_\ell\) by integral triangular subtraction, also after a common scalar multiplication.
For the full convolution the exponent becomes \(2(n-\ell)\) with \(0\le\ell\le r\), giving the same recovery as in [C1011 v1](Yin_C_G1011_v1.md#lift).
For integral inputs \(f\) is rational, and a scalar making either monic lift integral must be a nonzero integer if the result is nonzero.
If \(f\) has any nonintegral coefficient, this costs at least \(\log 2\) in the leading coefficient.

<a id="inverse"></a>
## Choosing the integer inputs

Write \(U(X)=\sum_{j=0}^r(-1)^j p_j X^{r-j}\), with \(p_0=1\).
For \(s>r\) and \(n=(s)_r\) take
\[
 A(X)=\sum_{j=0}^r(-1)^j p_j\frac{(n)_j}{(s)_j}X^{r-j},
 \qquad P_a=X^{n-r}A,\qquad P_b=X^{n-s}(X-1)^s .                     \tag{5}
\]
For \(1\le j\le r\) we have \((s)_j\mid n\mid(n)_j\), so \(A\) is integral.
Since \(e_j(b)=\binom sj\), the multiplier from the second list cancels the ratio in (5) at every coefficient.
As \(r\ge2\) and \(s>r\), both \(s\) and \(r\) are strictly below \(n\).

The coefficient of \(X^{r-j}\) in \((s/n)^rA(nX/s)\) is \((-1)^jp_j M_j\), where
\[
              M_j=\prod_{\ell=0}^{j-1}\frac{1-\ell/n}{1-\ell/s}.
\]
For fixed \(U\) these coefficients tend to those of \(U\) as \(s\to\infty\).
Take disjoint intervals in the positive half-line around its simple roots on which the two endpoint values have opposite signs.
For all large \(s\) the signs persist, giving exactly one root in each interval and hence all the required positive roots of \(A\).

For the uniform choice assume the roots \(\xi_i\) of \(U\) are at most five.
From \(\prod_i\xi_i\ge1\) every \(\xi_i\ge5^{1-r}\).
The [discriminant product in Smy08, arXiv v2, §9](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) is a nonzero integer here.
Indeed the matrix \((\sum_i \xi_i^{p+q})_{0\le p,q<r}\) has integral entries given by traces of powers of the companion matrix.
It is the product of the transpose of \((\xi_i^p)_{1\le i\le r,\,0\le p<r}\) with that matrix.
The latter determinant is the product of the differences \(\xi_j-\xi_i\) for \(i<j\), since as a polynomial in the last root it vanishes at every earlier root and has leading coefficient the determinant of size one less.
Induction from size one and squaring give the assertion.
Bounding the other pairwise differences by five gives \(|\xi_i-\xi_j|\ge5^{1-\binom r2}\) for \(i\ne j\).
Both lower bounds exceed \(2d_0\) for \(d_0=5^{-r^2}\).
At each \(\xi_i\pm d_0\) the modulus of \(U\) is at least \(d_0^r\) and the two signs differ.
For \(s\ge s_r\) we have \(s\ge2r^2\), so
\[
 0\le\log M_j\le\sum_{\ell<j}2\ell/s\le r^2/s,\qquad
 0\le M_j-1\le 2r^2/s
\]
by integrating \(1/(1-u)\) for \(0\le u\le1/2\) and using \(e^v-1\le2v\) on the same interval.
At these endpoints \(|X|\le6\), so the change in polynomial value is bounded by
\[
       (2r^2/s)\sum_j p_j6^{r-j}
          =(2r^2/s)\prod_i(6+\xi_i)
          \le (2r^2/s)11^r < d_0^r .
\]
Thus (5) works simultaneously for the whole bounded class at the fixed dimensions.

For example \(r=2,\ s=8,\ n=56\) gives \(A=X^2-35X+165\) for \(U=X^2-5X+3\).
The discriminant of \(A\) is \(565\), its roots are positive, and \(35\cdot8/56=5\), \(165\binom82/\binom{56}2=3\).
The larger output root is \((5+\sqrt{13})/2>4\), so this checks a positive exterior cost at one finite choice.

<a id="gap"></a>
## Passage to the positive trace gap

The first assertion about the gap implies the second by positivity of the output roots, and the second implies the third since \(r/s_r\to0\) and \(n_r>s_r\).
For the converse, failure of the first gives polynomials with shrinking positive cost.
In each take a monic irreducible factor over \(\mathbb Q\) containing a root above four.
Such factors are integral by the [primitive product rule of Hun74, Lemma III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products).
Indeed after clearing and removing contents the primitive factors multiply to a primitive polynomial, so the rational scalar is a sign and all positive leading coefficients must be one.
The factor is squarefree in characteristic zero and its cost is positive and at most the original cost.
Its roots are eventually at most five since its contribution at the largest root tends to zero.
Its degree tends to infinity, as bounded degree and bounded roots allow only finitely many integer coefficient lists.
Now (5) with the fixed choices \(s_r,n_r\) realizes these very factors and contradicts the third assertion.
The construction preserves the total cost with every exterior pair counted.

<a id="slots"></a>
## Polarization with two fixed list lengths

For arbitrary lists \(x\) of length \(r\) and \(y\) of length \(n\), keep the lengths fixed and put
\[
 \Phi(t,x,y)=\frac1{n!}\sum_{\pi\in\mathfrak S_n}
                      \prod_{i=1}^r(t-x_i y_{\pi(i)}).
                                                                    \tag{6}
\]
A fixed subset of \(\ell\) positions in the product receives each \(\ell\)-element subset of the second list with probability \(1/\binom n\ell\).
Expansion gives the coefficients defining \(f\), for the original lists \(a,b\) and also for their reciprocal scalings \(x,y\) in the statement.
In all partial derivatives below the entries are independent coordinates of (6).
In particular no normalization is recomputed during a variation.

Here is the half-plane version of the [successive specialization in C999 v2](Yin_C_G0999_v2.md#composition).
A symmetric polynomial affine in each of \(m\) variables with diagonal \(Q(z)\) has diagonal \(Q(z)+(w-z)Q'(z)/m\) after fixing one variable at \(w\).
Indeed on the diagonal its equal partial derivatives sum to \(Q'\).
Suppose \(Q\) is nonzero and all its finite zeros have strictly positive imaginary part.
If \(\Im w\le0,\ \Im z\le0\), vanishing after specialization would require \(w\ne z\) and
\[
                    \frac1{z-w}=\frac1m\sum_{Q(\gamma)=0}\frac1{z-\gamma}.
\]
A constant \(Q\) gives no zero.
Otherwise pad the right side with zeros to \(m\) terms and set \(\beta=-\Im z\).
Each nonzero term \(q=1/(z-\gamma)\) has \(\Im q>\beta|q|^2\).
The average satisfies the same strict inequality since the squared modulus of an average is at most the average squared modulus.
The left side has imaginary part \((\Im w-\Im z)/|z-w|^2\le\beta/|z-w|^2\).
This contradiction allows successive specialization, including the real boundary.
Conjugation gives the reversed signs.

For nonnegative \(x\) and \(\Im t>0\) the diagonal in \(y\) is \(\prod_i(t-x_i z)\), which meets this condition even with zero entries of \(x\).
Thus (6) is nonzero when every \(\Im y_j\le0\).
For real \(y\) all its zeros in \(t\) are real by conjugation.
Interchanging the roles of the lists also works when \(y\) is nonnegative.
Indeed padding \(x\) with \(n-r\) zeros gives the length \(n\) expression \(t^{n-r}\Phi\), symmetric between the lists by permutation inversion.
This proves the same nonvanishing for \(\Im t>0,\ \Im x_i\le0\).
With both lists nonnegative, every summand of (6) has sign \((-1)^r\) for \(t<0\).
For the original lists, \(e_r(a)e_r(b)>0\) excludes a root at zero.
This proves positivity directly, in agreement with the nonnegative root assertion of [MSS15, arXiv v2, Theorem 1.6, p. 4](../audits/literature/MSS15/Yin_U001.md#mss15-u001), checked at statement level.

<a id="interlace"></a>
## Moving one coordinate and averaging two

Fix the nonnegative opposite list and allow the list being varied to have arbitrary real entries.
For a coordinate \(w\) in this latter list put \(R_w(t)=-\Phi_w/\Phi\), where a subscript denotes a partial derivative.
For \(\Im t>0\) we have \(\Im R_w(t)\le0\).
Indeed a nonzero \(R_w\) gives the zero \(1/R_w\) in the increment of \(w\) by affinity, so this increment must have positive imaginary part by [the preceding argument](#slots).
The rational function \(R_w\) is real on the real axis away from poles and is \(O(1/t)\) at infinity.
Its poles are real and simple with positive residues.
For a pole of order \(d\) at a real \(\xi\), the leading term at \(t=\xi+\epsilon e^{i\theta}\) has imaginary part \(-C\epsilon^{-d}\sin(d\theta)\) with real \(C\ne0\).
For \(0<\theta<\pi\) the sign condition forces \(d=1\) and \(C>0\).
Consequently
\[
               R_w(t)=\sum_{\xi}\frac{c_\xi}{t-\xi},
                      \qquad c_\xi>0,                               \tag{7}
\]
allowing an empty sum.
In particular \(\Phi_w\) vanishes at every multiple root of \(\Phi\).

Increasing \(w\) by \(d_1>0\) gives \(\Phi(1-d_1R_w)\).
At each pole this removes one copy of the old root.
The equation \(R_w=1/d_1\) contributes one new root in each open gap between successive poles and one to the right of the last pole, since the sum strictly decreases from positive infinity to negative infinity in each gap and to zero on the last interval.
There is no new root to the left of the first pole.
Every removed copy can thus be paired with a larger root, with the other copies unchanged.
The empty sum leaves all roots unchanged.
This proves monotonicity of every ordered root, also under successive coordinate increases.

For two distinct coordinates \(w_i,w_j\) in the same list, \(\Phi_{w_iw_j}(t)\ge0\) above the largest root.
Indeed decreasing both entries by \(M>0\) leaves a positive value there by monotonicity and monicity.
Divide by \(M^2\) and let \(M\to\infty\).
The inequality extends to the largest root by continuity.
For a pair replaced by its mean, separate affinity and symmetry give the old value as the new value minus \((w_i-w_j)^2\Phi_{w_iw_j}/4\).
The mixed derivative is independent of these two coordinates.
At the new largest root the old value is therefore nonpositive, so the old largest root is at least the new one.
Repeated averaging of the largest and smallest entries converges to the constant mean, since the sum of squared deviations decreases by half their squared difference.
The ordered roots converge under this coefficient convergence.
Indeed bounded coefficients bound all roots by comparison of the leading term with the others outside a sufficiently large disk, and every convergent subsequence of ordered lists factors the same limiting monic polynomial.

For the normalized \(y\), averaging to its mean one leaves roots \(x_i\), proving \(\max x_i\le L\).
Keeping only an entry \(H\) and decreasing the others to zero gives \(t^{r-1}(t-H\sum_i x_i/n)\) by (6).
Its largest root \(\mu\Delta\) is at most \(L\).
This also gives \(r u\max_j b_j/n\le L\) in the original coordinates.

<a id="shift"></a>
## A uniform shift of the second list

For any two nonnegative lists let \(L_0\) be the largest root of (6) and \(M_x=\max_i x_i\).
Adding \(q\ge0\) to every entry of \(y\) increases the largest root by at most \(qM_x\).
For \(t>L_0+qM_x\), factor each term in (6) to obtain
\[
 \Phi(t,x,y+q\mathbf 1)=
       \prod_i(1-qx_i/t)\ \Phi(t,x',y),\qquad
             x'_i=\frac{t x_i}{t-qx_i}.
\]
Each \(x'_i\le t x_i/(t-qM_x)\).
By monotonicity and common scaling the largest root on the right is at most \(tL_0/(t-qM_x)<t\).
The prefactor is positive, which proves the bound for all such \(t\).
The same bound holds when each increment lies in \([0,q]\).

<a id="outlier"></a>
## Comparing the largest entry with the logarithmic derivative

Return to the normalized lists and fix \(t>L\).
Set
\[
 D_j=-\Phi_{y_j}/\Phi,\qquad E_i=-\Phi_{x_i}/\Phi,\qquad
 T=\frac1r\sum_{j=1}^n D_j,\qquad W=tG(t)-1 .
\]
By (7) the \(D_j,E_i\) are nonnegative.
In fact each \(D_j>0\), since the coefficient at \(t^{r-1}\) in \(-\Phi_{y_j}\) equals \(\sum_i x_i/n>0\), so its sum in (7) is nonempty.
Homogeneity in \((t,x)\) and separately in \((t,y)\) gives
\[
                  \sum_i x_i E_i=\sum_j y_j D_j=rW .
\]
In each permuted product the derivative in the common \(y\) direction differentiates one factor with multiplier \(-x_i\).
Also \(\Phi-x_i\Phi_{x_i}\) equals \(t\) times the average with that factor omitted.
Consequently
\[
                 T=\frac1{rt}\sum_i x_i(1+x_i E_i)\ge\mu G(t).        \tag{8}
\]
To see the inequality, symmetry and affinity give \(E_i-E_\ell=(x_i-x_\ell)\Phi_{x_ix_\ell}/\Phi\) for \(i\ne\ell\).
Hence \(x_i E_i\) are ordered like \(x_i\), by nonnegativity and the mixed derivative bound.
Summing \((x_i-x_\ell)(x_iE_i-x_\ell E_\ell)\ge0\) over all pairs gives \(\sum_i x_i^2E_i\ge\mu\sum_i x_iE_i=\mu rW\).
Now \(\mu(1+W)/t=\mu G(t)\).

Fix \(p\) with \(y_p=H\), put \(\omega_j=H-y_j\) for \(1\le j\le n\) and consider the rational function
\[
            g(w)=D_p(t,x,y+w\omega).
\]
In particular \(\omega_p=0\).
For \(\Im w>0\) this function has nonnegative imaginary part wherever defined.
Indeed first replace \(t\) by \(t-i\epsilon\) with \(\epsilon>0\).
Every entry of \(y+w\omega\) has nonnegative imaginary part.
The reversed half-plane conclusion of the [polarization argument](#slots) excludes a zero even after any further increment in entry \(p\) of nonnegative imaginary part.
The reciprocal of a nonzero logarithmic derivative with the displayed minus sign is the unique vanishing increment, so this derivative has positive imaginary part when nonzero.
Letting \(\epsilon\downarrow0\) proves the asserted weak inequality.
An uncancelled pole inside the upper half-plane would give both signs around a small circle, and real coefficients exclude poles in the lower half-plane as well.

For real \(w\le0\) the largest root stays at most \(L\) by monotonicity, even when some entries become negative.
Thus \(g(w)\ge0\) there by (7).
For \(0\le w<(t-L)/(HL)\) all increments are at most \(wH\), so the [shift estimate](#shift) keeps the largest root at most \(L+wHL<t\).
It follows that all poles \(q_\ell\) of \(g\) satisfy \(q_\ell\ge(t-L)/(HL)>0\).
The same sign calculation as in (7), with the opposite half-plane sign, gives simple poles with negative residues.
The polynomial part has degree at most one with nonnegative linear coefficient, since a higher leading power has imaginary parts of both signs along large upper half-plane rays.
Nonnegativity as \(w\to-\infty\) forces the linear coefficient to vanish and the remaining constant to be nonnegative.
Thus
\[
 g(w)=c_0+\sum_\ell\frac{c_\ell}{q_\ell-w},\qquad
 c_0\ge0,\quad c_\ell>0,\qquad
 0\le g'(0)=\sum_\ell\frac{c_\ell}{q_\ell^2}
       \le \frac{HL}{t-L}g(0)=\frac{HL}{t-L}D_p .                   \tag{9}
\]
This covers a constant \(g\) as well.

For \(j\ne p\), symmetry gives \(D_p-D_j=(H-y_j)\Phi_{y_py_j}/\Phi\).
The \(p\)-term vanishes on both sides when included in the sum because \(\omega_p=0\).
Differentiation in the fixed direction therefore gives
\[
 \begin{aligned}
 g'(0)
   &=D_p\sum_j (H-y_j)D_j-
                 \sum_j(H-y_j)\Phi_{y_py_j}/\Phi\\
   &=D_p(HrT-rW)-(nD_p-rT),\\
 rT(1+HD_p)&=(n+rW)D_p+g'(0).
 \end{aligned}
\]
Since \(T\ge0\) and \(HD_p>0\), dropping \(rT\) on the left and dividing by \(rHD_p\) yields
\[
 \mu G(t)\le T\le
 \frac{n+rW}{rH}+\frac{g'(0)}{rHD_p}
 \le\frac{1+\rho W}{\Delta}+\frac{L}{r(t-L)} .
\]
This proves (1).

<a id="projection"></a>
## Projection to rank \(r\) and the edge at zero

Let \(p(X)=\prod_{j=1}^n(X-y_j)\) and form the monic polynomial
\[
               Q(X)=\frac{r!}{n!}p^{(n-r)}(X).
\]
Its coefficient at \(X^{r-\ell}\) is \((-1)^\ell e_\ell(y)\binom r\ell/\binom n\ell\) by differentiation.
In (6) this is the output for the length \(r\) list of ones and the same length \(n\) list \(y\).
In dimension \(n\) the first list has \(n-r\) additional zeros, so this is multiplication by a rank \(r\) projection followed by removal of zero roots.
The zeros of the second input are included in \(p\).
All roots of \(Q\) are positive by [the sign and constant coefficient test](#slots), since \(s\ge r\).
If \(q_1,\ldots,q_r\) are those roots, coefficient comparison gives
\[
                  f(X)=\sum_{\ell=0}^r(-1)^\ell
                    \frac{e_\ell(x)e_\ell(q)}{\binom r\ell}X^{r-\ell}.
                                                                    \tag{10}
\]
Thus estimates on the lower edge for \(Q\) apply at the actual rank of \(f\).

For clarity I prove the derivative bound used here.
It is the inequality direction of [MSS15, arXiv v2, Lemma 4.4, p. 22, (18)](../literature/pdf/MSS15--arxiv-v2.pdf#page=22) for positive shift, with \(U_\alpha p=p-\alpha p'\) as in [§1.5, p. 10](../literature/pdf/MSS15--arxiv-v2.pdf#page=10).
I checked the notation and statement in the [local preprint](../audits/literature/MSS15/readme.md#yin-arxiv-v2).
The following calculation uses no equality characterization or proof from that lemma.

For a polynomial \(p_0\) of degree \(m\ge2\) with all roots \(\gamma_i\) real, put
\[
 K(z)=\frac{p_0(z)}{p_0'(z)}=\frac1{\sum_i(z-\gamma_i)^{-1}}
                       \qquad(z>\max_i\gamma_i).
\]
This function is increasing and concave.
Indeed with \(M_\ell=\sum_i(z-\gamma_i)^{-\ell}\),
\[
 K'=M_2/M_1^2,\qquad K''=2(M_2^2-M_1 M_3)/M_1^3\le0
\]
since \(M_1M_3-M_2^2=\sum_{i<j} w_i w_j(w_i-w_j)^2\) for \(w_i=1/(z-\gamma_i)\).
For \(\alpha>0\) the equation \(K(z)=\alpha\) has exactly one solution above all the roots since \(K\) increases from zero to infinity.
This is the largest root of \(U_\alpha p_0\).
At that solution \(w=z-\alpha>\max_i\gamma_i\), since the sum defining \(1/\alpha\) exceeds the single largest summand.
The tangent bound \(K(z)\le K(w)+\alpha K'(w)\) from concavity gives
\[
                 \frac{p_0''(w)}{p_0'(w)}
                    =\frac{1-K'(w)}{K(w)}\le\frac1\alpha .
\]
The derivative has only real roots in the original interval.
In fact each distinct root loses one copy and there is a derivative root between consecutive distinct roots by an interior extremum, exhausting the degree.
Its logarithmic derivative strictly decreases above its roots.
The largest root of \(U_\alpha p_0'\) is therefore at most \(w\).
Iteration with this same \(\alpha\) shows that the largest root of \(p^{(n-r)}\) is at most \(z-(n-r)\alpha\) whenever \(z>H\) and \(\alpha=p(z)/p'(z)\).
This includes \(n=r\) without differentiating.
Reflection of the original roots gives the corresponding lower bound.

Write \(A_+(z)=n^{-1}\sum_j(z-y_j)^{-1}\) for \(z>H\) and \(A_-(z)=n^{-1}\sum_j(z+y_j)^{-1}\) for \(z>0\).
Since \(0\le y_j\le H\) and \(n^{-1}\sum_j y_j=1\),
\[
 A_+(z)\le\frac1z\left(1+\frac1{z-H}\right),\qquad
 A_-(z)\le\frac1z\left(1-\frac1{z+H}\right).
\]
These follow by expanding \(z/(z-y_j)=1+y_j/(z-y_j)\) and \(z/(z+y_j)=1-y_j/(z+y_j)\).
For \(z=H+\sqrt{H/\rho}\) the upper estimate gives
\[
 \max_i q_i\le z-\frac{1-\rho}{A_+(z)}
 \le \rho z+(1-\rho)\frac{z}{z-H+1}
 \le \Delta+\sqrt\Delta+1+\sqrt\Delta ,
\]
where \(z/(z-H+1)\le z/(z-H)=1+\sqrt\Delta\).
For \(z=\sqrt{H/\rho}\) apply the reflected estimate above the reflected largest root, which can be zero.
As \(H\ge1\),
\[
 \min_i q_i\ge -z+\frac{1-\rho}{A_-(z)}
 \ge -\rho z+(1-\rho)\frac{z}{z+H-1}
 \ge -\sqrt\Delta+\frac{1-\rho}{1+\sqrt\Delta}
 \ge 1-2\sqrt\Delta-\rho .
\]
The last step uses \(1/(1+w)\ge1-w\) for \(w\ge0\).
In (10) replace all \(q_i\) first by their actual minimum and then by their maximum.
Monotonicity and comparison with constant lists give \((\min_j q_j)x_i\le\lambda_i\le(\max_j q_j)x_i\) after ordering.
This proves (2) even when the displayed lower estimate is negative.
In particular its relative control when \(\Delta\to0\) holds for the smallest positive root without a lower bound on that root.

<a id="arcsine"></a>
## Integral root distributions at the upper edge

Let \(\mathcal A\) be the law of \(2+2\cos\theta\) at uniform angle.
For squarefree monic integer polynomials of degree tending to infinity with roots in \([0,4+o(1)]\), the equally weighted root distributions tend weakly to \(\mathcal A\).
I use the [large irreducible factor argument of C1003 v2, (5)](Yin_C_G1003_v2.md#integer), with its [review of the integral limits](../audits/reviews/Yin_R_G2963_v1.md#finding).
Translation of the roots by \(-2\) gives the interval required there and preserves monicity and integrality.
The cited argument gives the unshifted cosine law for every sequence of irreducible factors of growing degree in the translated interval.
For each fixed degree cutoff the possible factors form a finite list by the root and coefficient bounds, and each occurs at most once.
Their total proportion thus tends to zero.
For any continuous test function the large-degree errors tend uniformly to zero as the cutoff grows along the sequence, since a contrary choice would give factors of growing degree violating the cited limit.
Translating back proves the assertion.

If \(f\) is squarefree this gives \(\mu\to2\) and for each fixed \(t>4\),
\[
           G(t)\longrightarrow G_{\mathcal A}(t)
          =\int\frac{d\mathcal A(x)}{t-x}=\frac1{\sqrt{t(t-4)}} .
\]
Eventually all roots are below \((t+4)/2\), so the integrand is bounded on their common interval.
For the last identity use symmetry and \(w=\tan(\theta/2)\) on \([0,\pi]\) to obtain \((2/\pi)\int_0^\infty (t-4+tw^2)^{-1}dw\).
For every integral \(f\) here we also have \(\mu\ge|f(0)|^{1/r}\ge1\) by positivity and the arithmetic and geometric mean inequality.
On any subsequence with \(\Delta\ge\epsilon>0\), (1) would give
\[
                    \limsup G(t)\le 1/\epsilon\qquad(t>4)             \tag{11}
\]
because \(0<G(t)\le1/(t-L)\), \(\rho\to0\) and \(r\to\infty\).
The divergence of \(G_{\mathcal A}\) as \(t\downarrow4\) excludes this on squarefree outputs.
Thus \(\Delta\to0\) there, and (2) gives the claimed relative convergence.
Also \(H\ge n/s\) because the \(s\) positive entries sum to \(n\), so \(r/s\le\Delta\).

<a id="multiple"></a>
## A repeated root and the projective derivative calculation

Work in the original coordinates \(a,b\) and suppose \(t_0>0\) is a multiple root of \(f\).
The second list is nonscalar, so choose two positions \(i,j\) with \(b_i\ne b_j\).
All first partial derivatives in \(b\) vanish at \(t_0\) by (7).
Since \(\Phi_{b_i}-\Phi_{b_j}=(b_j-b_i)\Phi_{b_i b_j}\), the mixed derivative vanishes too.
Thus the polynomial at \(t_0\) is identically zero as a polynomial of these last two entries with all others fixed, by its expansion in their two increments.

The homogeneous form for the original diagonal in \(b\) is
\[
                  Y^{n-r}\prod_{\ell=1}^r(t_0Y-a_\ell X).
\]
Its roots on the real projective line are the point \([1:0]\) with multiplicity \(n-r\) when \(n>r\) and the points \([t_0/a_\ell:1]\) with their multiplicities.
For a form \(J\) of degree \(d\) at any stage, fixing a slot at \(b_\ell\) gives \((b_\ell\partial_X+\partial_Y)J/d\).
Indeed at \((z,1)\) this is \(J(z,1)+(b_\ell-z)\partial_X J(z,1)/d\) by homogeneity, precisely the diagonal specialization.
Choose the order leaving the two selected positions last.
By the time the remaining degree is two the form has become identically zero.

Here are the multiplicity details for a nonzero form \(J\) of degree \(d\) with all projective roots real.
Use the direction vector \(e=(b_\ell,1)\) and the independent vector \(e'=(1,0)\), and write
\[
              J(T e+V e')=V^d p_0(T/V).
\]
The direction \([e]\) is now the point at infinity, with multiplicity \(d-\deg p_0\).
The old point \([1:0]\) is the finite point \(T/V=0\) in these coordinates.
The unscaled directional derivative is \(V^{d-1}p_0'(T/V)\).
It vanishes identically exactly when \(p_0\) is constant, so all \(d\) roots then coincide at \([e]\).
Otherwise the multiplicity at \([e]\) stays \(d-\deg p_0\).
Every finite root of \(p_0\) of multiplicity \(m\) retains exactly \(m-1\) copies in \(p_0'\).
Between successive distinct roots, \(p_0\) has fixed nonzero sign and attains a nonzero extremum in the interior, where \(p_0'\) vanishes.
This is Rolle's argument, and counting the degree leaves exactly one simple root in each such gap and no others.
This also covers a linear \(p_0\) with constant derivative.
Consequently every surviving form has only real projective roots.
Tracing a multiple root backwards preserves its multiplicity at a coinciding direction and adds one at any different direction, including when a coordinate change moves a root to or from infinity.

Just before the first zero form there are \(d\ge3\) remaining slots, and all \(d\) roots equal the direction \([c:1]\) of the annihilating slot.
Tracing backwards through the \(n-d\) earlier slots shows that the initial multiplicity \(m\) of \([c:1]\) was \(d\) plus the number of earlier slots different from \(c\).
In particular \(c=t_0/\alpha>0\) for some value \(\alpha\) in \(a\), and \(m=m_\alpha\le r\).
Exactly \(n-m\) earlier slots were equal to \(c\), and the annihilating slot contributes another one.
Thus \(b\) contains at least \(n-m+1\ge n-r+1\) copies of this positive value.
This proves squarefreeness when \(s\le n-r\).

For large indices \(n-r+1>n/2\), so the value \(c\) is unique and is the same for every multiple output root.
Its irreducible factor in \(P_b\) must have degree one since every other conjugate would have the same multiplicity.
Thus \(c\) is a positive integer by the monic factor rule.
Write the multiplicity as \(n-k\).
Nonscalarity and the count just proved give \(1\le k<r\).
Since \(s\ge n-k\), we have \(r/s\le r/(n-k)\to0\) also along the repeated outputs.
Together with the squarefree case this proves (3).

<a id="residual"></a>
## Removing the common roots

Continue on the repeated outputs, retaining \(c\) until its value is determined.
Write \(z_j=b_j-c\), so exactly \(k\) of the \(z_j\) are nonzero.
Expansion of (6) at the constant list \(c\) gives
\[
 f(X)=\sum_{\ell=0}^k
     \frac{(-1)^\ell e_\ell(z)}{\binom n\ell}
     \sum_{\substack{I\subseteq\{1,\ldots,r\}\\ |I|=\ell}}
           \prod_{i\in I}a_i\prod_{i\notin I}(X-ca_i).                \tag{12}
\]
Indeed the chosen \(\ell\) positions receive a uniformly distributed subset from the list of deviations.
If \(m_\alpha\ge k\), each term vanishes to order at least \(m_\alpha-k\) at \(c\alpha\).
Only \(\ell=k\) with all chosen positions among the copies of \(\alpha\) can contribute at exactly that order.
The coefficient there in the expansion in \(X-c\alpha\) is
\[
       \frac{(-1)^k e_k(z)}{\binom nk}\binom{m_\alpha}{k}\alpha^k
                  \prod_{i:a_i\ne\alpha}(c\alpha-ca_i)\ne0
\]
since \(e_k(z)\) is the product of the nonzero deviations.
Every multiple root arises this way by the [backwards count](#multiple), which gives \(k\le m_\alpha-1\) for its \(\alpha\).

Define
\[
 \begin{aligned}
 P_c(X)&=\prod_i(X-ca_i),&
 D_c(X)&=\prod_\alpha(X-c\alpha)^{(m_\alpha-k)_+},\\
 F_c&=f/D_c,&
 B_c&=P_c/D_c=\prod_\alpha(X-c\alpha)^{\min(m_\alpha,k)} .
 \end{aligned}
\]
Here \(P_c\) is integral by integer scaling of the monic integral positive part of \(P_a\).
The multiplicity functions defining \(D_c,B_c\) are constant on complete irreducible factors.
Thus these polynomials are integral by [the primitive product rule](../audits/literature/Hun74/readme.md#primitive-products), and \(F_c\) is integral by monic division.
The orders just computed remove every multiple root in full, so \(F_c\) is squarefree.
Both residual degrees equal \(h=\sum_\alpha\min(m_\alpha,k)\), which is at least \(k\) since \(r\ge k\).

We have
\[
               c\max_i a_i\le \frac{L}{1-k/n}                       \tag{13}
\]
because \(S\ge(n-k)c\) and \(\max_i (S/n)a_i\le L\).
Thus the roots of \(B_c\) and \(F_c\) are positive and at most \(4+o(1)\).
Every root removed by \(D_c\) still occurs in \(B_c\) since \(k\ge1\).
If \(h\) were bounded on a subsequence, both monic integer residuals would come from finite sets by the coefficient bounds.
Their combined roots include every distinct root of \(f\), contrary to \(L\) tending to four from above.
This is where strict exterior occurrence is needed for the residual degree.
Now \(h\to\infty\), and the [squarefree limit](#arcsine) applies to \(F_c\).

<a id="log"></a>
## The logarithm at the lower edge of the residual spectrum

Increase every \(b_j<c\) to \(c\), keeping the original \(a\) and the original dimension \(n\), and call the resulting output \(f_+\).
It has at most \(k\) deviations from \(c\), so (12) gives \(D_c\mid f_+\).
The constant second list gives \(P_c\).
Before division the ordered roots of \(f_+\) dominate those of both \(f\) and \(P_c\).
After division the same comparisons hold between \(f_+/D_c\) and \(F_c,B_c\).
Indeed the number of roots at or below any given threshold decreases by the identical count from \(D_c\) in each list.

Write \(\tau_i^+,\tau_i,\beta_i\), respectively, for the three increasingly ordered residual lists.
All are positive, and eventually all are at most \(15\).
For \(f_+\) the [shift estimate](#shift) applied to \(a,b\) with \(q=c\) gives maximum at most \(L+c\max_i a_i\).
This is at most \(15\) by (13) once \(L\le5\) and \(k/n\le1/2\).
Using the degree \(r-1\) coefficient before division and cancelling the common traces gives
\[
 \begin{aligned}
 0\le \sum_{i=1}^h(\tau_i^+-\tau_i)
     &=\rho u\sum_j(c-b_j)_+
       \le \rho u c k \le \frac{\rho Lk}{1-k/n}=o(h),\\
 0\le \sum_{i=1}^h(\tau_i^+-\beta_i)
     &=\rho u\sum_j(b_j-c)_+ .
 \end{aligned}                                                       \tag{14}
\]
The two identities compare with \(f\) and \(P_c\), respectively.
The first estimate uses \(0\le(c-b_j)_+\le c\) on at most \(k\) positions, (13), \(h\ge k\) and \(\rho\to0\).
Thus \(\tau^+\) has limiting distribution \(\mathcal A\) as well.
Indeed for any fixed distance \(\epsilon>0\) the fraction of indices differing by at least \(\epsilon\) tends to zero by the first line of (14), and continuous test functions are uniformly continuous on the common compact interval.

The polynomial with roots \(\beta_i/c\) is monic integral by truncating the multiplicities of the original \(a_i\) at \(k\) on each irreducible factor.
Its constant coefficient is a nonzero integer.
Hence
\[
               \frac1h\sum_i\log\beta_i\ge\log c\ge0 .               \tag{15}
\]
The integral \(\int\log x\,d\mathcal A(x)\) equals zero, since \(2+2\cos\theta=|1+e^{i\theta}|^2\) and the [circle formula](#lift) gives \(m(1+z)=0\), including integrability at \(-1\).
For fixed \(\epsilon>0\) we have
\[
 \begin{aligned}
 \log c+\frac1{h(15+\epsilon)}\sum_i(\tau_i^+-\beta_i)
 &\le \frac1h\sum_i\log(\epsilon+\tau_i^+)\\
 &\longrightarrow\int\log(\epsilon+x)\,d\mathcal A(x).
 \end{aligned}                                                       \tag{16}
\]
Indeed \(\log(\epsilon+\beta_i)\ge\log\beta_i\), and the derivative of \(\log(\epsilon+x)\) is at least \(1/(15+\epsilon)\) on the comparison interval.
As \(\epsilon\downarrow0\) the last integral tends to zero, since for \(0<\epsilon\le1\) the integrand lies between the integrable \(\log x\) and \(\log5\) almost everywhere.
Both terms on the left are nonnegative.
Taking upper limits first at fixed \(\epsilon\) and then decreasing \(\epsilon\) to zero proves \(\log c\to0\) and \(\sum_i(\tau_i^+-\beta_i)=o(h)\).
The integer \(c\) is therefore eventually one.
The same comparison of test functions now gives convergence of the distribution of \(B_c\) to \(\mathcal A\).
With \(c=1\), \(D_c,F_c,B_c\) are exactly \(D,F,B\) in the statement.
Since \(u\ge1\) by the nonzero integral product of the \(a_i\), the second line of (14) gives the last bound in (4).

Every repeated output has an \(\alpha\) with \(m_\alpha>k\), so \(B_c\) has at least \(k\) equal roots at \(c\alpha\).
If \(k/h\) stayed bounded below on a subsequence, these points would have a convergent subsequence by (13).
Every neighborhood of the limit would then carry at least that fixed fraction in the limit law, as seen by a continuous function supported there and equal to one near the point.
This contradicts the absence of atoms of \(\mathcal A\), proving \(k=o(h)\).

Finally suppose \(\Delta\ge\epsilon>0\) along a subsequence.
The squarefree case has already been excluded there.
For every fixed \(t>4\), eventually
\[
 G(t)\ge\frac hr\,\frac{F'(t)}{h F(t)}
\]
since all the removed roots contribute positively.
If \(h/r\) were bounded below by \(c_1>0\) along a further subsequence, (11) would give \(c_1 G_{\mathcal A}(t)\le1/\epsilon\) for every \(t>4\).
The divergence at four proves \(h=o(r)\).

<a id="coefficients"></a>
## A remaining arithmetic condition on the exceptional entries

For the repeated case after \(c=1\), let \(A(X)=\prod_i(X-a_i)\) and retain \(z_j=b_j-1\).
A necessary condition for integrality can be expressed using only \(A\) and \(k\) on one side.
Define \(D_k(A)\) as the least positive integer clearing \(d_k\) for every rational vector \((d_1,\ldots,d_k)\) satisfying
\[
            e_\ell(a)\sum_{j=1}^k\binom{\ell}{j}d_j\in\mathbb Z
                          \qquad(1\le\ell\le r).
\]
Here \(\binom{\ell}{j}=0\) for \(j>\ell\).
This integer exists because the first \(k\) rows form a triangular integer matrix with nonzero diagonal \(e_1(a),\ldots,e_k(a)\), whose determinant clears all coordinates by the adjugate formula.
The actual vector
\[
                     d_j=e_j(z)/\binom nj
\]
is rational since translation of the integer polynomial \(P_b\) by one gives the polynomial with roots \(z_j\).
It meets every condition by expanding \(e_\ell(b)\) about the list of ones.
Each product of \(j\) deviations occurs \(\binom{n-j}{\ell-j}\) times, so
\[
    \frac{e_\ell(b)}{\binom n\ell}
         =1+\sum_{j=1}^k\binom{\ell}{j}d_j .
\]
Multiplying by \(e_\ell(a)\) and subtracting that integer leaves precisely the required integral difference.

For large indices \(L\le5\) and \(u\ge1\), so \(r u\max b_j/n\le L\) gives \(|z_j|\le 5n/r\).
The last nonzero symmetric sum \(e_k(z)\) is a product of \(k\) nonzero entries.
Hence \(D_k(A)\,|d_k|\ge1\), and
\[
           D_k(A)\ge\frac{\binom nk}{|e_k(z)|}
                    \ge \left(\frac r{5k}\right)^k ,                 \tag{17}
\]
using \((n-j)/(k-j)\ge n/k\) for \(0\le j<k\) and \(|e_k(z)|\le(5n/r)^k\).
An upper bound \(D_k(A)^{1/k}=o(r/k)\) for first lists satisfying the residual degree and distribution restrictions with \(h=o(r)\) would exclude the remaining possibility of \(\Delta\) staying bounded away from zero.
Whether such a bound follows from those restrictions remains open here.

<a id="scope"></a>
## Limits of the construction and of the exclusion

The finite estimates allow unbounded original lists.
For the spectral limits the largest root tending to four from above suffices, even if the total exterior cost has no small upper bound.
Shrinking positive total cost implies this edge condition and is essential to the stated equivalence of gap questions.
The existence of a nontorsion lift root alone gives positivity for the monic integral output and supplies no quantitative upper estimate.
The fixed inverse construction has \(\Delta=r/s\to0\) and permits a prescribed positive trace factor to constitute the entire reduced output.
It requires that polynomial in advance.
The relative comparison in (2) gives no positive lower bound on the total exterior cost of those prescribed traces.

For a rational output, extracting a monic integral factor can discard the denominator as well as many roots.
The [extraction criteria of C1011 v3](Yin_C_G1011_v3.md#statement) have their own hypotheses.
The integral limit and residual arguments here require the whole \(f\) to be integral, and the differential estimates use all its roots.
They give no general exclusion for a separately extracted factor.
The gap equivalence concerns the stated positive real trace domain only.
The [common question](../tasks/Yin_T_G0002_v1.md#contract) allows all nonzero integer polynomials and remains outside this equivalence.

## Assessment history

### Decision inverse-unequal

| Field | Value |
| --- | --- |
| date | 2026-12-31T07:02 |
| status | proved |
| reason | I adopt the realization, all implications of the positive trace equivalence and estimates (1) through (17) after R3062 and R3063. The dimensions can be fixed before the output for the indicated interval. I checked the integral coefficients at each index, the scale of the inverse roots, the dependence on the largest second entry and the distinction between the residual distributions and the full lists. The equivalence concerns only positive real traces. It still needs an output or a separate obstruction. No upper estimate opposing (17) has been proved here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1011 v7](#statement) | Any squarefree monic integer polynomial of degree at least two with all roots real and positive occurs from two nonscalar integer inputs. At small first rank, a whole integral output approaching four from above requires a still larger second rank. The exceptional entries satisfy further restrictions. |
| argument | [Reciprocal lift](#lift) | Total positive cost and integer coefficients. |
| argument | [Dimension](#inverse) | Uniform inverse construction under the stated root bound. |
| argument | [Positive traces](#gap) | Reduction to irreducible factors and the three equivalent statements. |
| argument | [Polarization](#slots) | Placement of roots and zeros. |
| argument | [Interlacing](#interlace) | Effects of changing one coordinate and averaging two. |
| argument | [Second list](#shift) | Effect of a simultaneous translation. |
| argument | [Upper end](#outlier) | Logarithmic derivative and a single large entry. |
| argument | [Ordered comparison](#projection) | Two bounds at every index including the smallest. |
| argument | [Integral limits](#arcsine) | Arcsine limit of squarefree outputs. |
| argument | [Repeated roots](#multiple) | Forced coincidences counted with multiplicity. |
| argument | [Residual polynomials](#residual) | Removal of the inherited part and comparison of the two remaining laws. |
| argument | [Lower end](#log) | Integrability and the size of the exceptional part. |
| argument | [Exceptional entries](#coefficients) | Necessary divisibility without the opposing bound. |
| argument | [Scope](#scope) | Restrictions on the inverse construction and the limiting statements. |
| dependency | [MSS15](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions) | Product convention. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Torus integral. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Root sum via Jensen. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Circle identity. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Integral measure and torsion. |
| dependency | [C1011 v1](Yin_C_G1011_v1.md#lift) | Root cost of a single factor. |
| dependency | [Smy08 U003](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Separation of the simple roots. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Primitivity and factorization. |
| dependency | [C999 v2](Yin_C_G0999_v2.md#composition) | Polarization. |
| dependency | [MSS15](../audits/literature/MSS15/Yin_U001.md#mss15-u001) | Root and barrier comparisons. |
| dependency | [C1003 v2](Yin_C_G1003_v2.md#integer) | Integral root laws. |
| support | [R2963](../audits/reviews/Yin_R_G2963_v1.md#finding) | Reviewed reach of the distribution argument. |
| review | [R3062](../audits/reviews/Yin_R_G3062_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3063](../audits/reviews/Yin_R_G3063_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-inverse-unequal)
