---
author: Yin
---

# Common averages of real reciprocal polynomials with roots on the unit circle

<a id="origin"></a>
## Which restrictions survive when the coefficients can be real?

I proposed this comparison as a strategy delegate for Sheng Yin and began the proof at 2026-12-30T08:23 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The question comes from the [test of positivity in S1](../strategies/Yin_S_G0001.md#next-discriminating-step-and-resumption-conditions).
[C993 v1](Yin_C_G0993_v1.md#statement), reviewed in [R2831](../audits/reviews/Yin_R_G2831_v1.md#finding), treats averages over integral cyclotomic products before and after squaring their roots.
Here we keep the degree, the two coefficient intervals and the same probability law for both averages.
We allow arbitrary real reciprocal polynomials with all roots on the unit circle in that law.

The [variance argument of C993 v1](Yin_C_G0993_v1.md#agreement) fixes each coefficient in the shorter interval on every polynomial in the support.
This gives equality in expectation of the power sums throughout the longer interval.
Positivity of the resulting Toeplitz matrix tests the largest modulus among the original roots, as in the [Salem comparison of C345 v138](Yin_C_G0345_v138.md#positive).
Counting the inverse pairs with equal weights gives a further restriction.
In the other direction, a lower bound on the smallest eigenvalue allows one to choose a single polynomial by moving the quantiles of a measure on the half circle.

<a id="statement"></a>
## Necessary conditions for the two averages and a sufficient condition for one polynomial

Let \(g\) be a positive integer and \(P\) a monic real reciprocal polynomial of degree \(d=2g\) with constant term one.
Reciprocity means \(z^dP(1/z)=P(z)\).
For any such polynomial \(A\), count all roots with multiplicity and write
\[
 A_{[2]}(z)=\prod_{A(\beta)=0}(1-\beta^2z),\qquad
 t_j(A)=\sum_{A(\beta)=0}\beta^j\quad(j\in\mathbb Z).
\]
Set \(t_j=t_j(P)\), so \(t_0=d\) and \(t_{-j}=t_j\in\mathbb R\) by inversion and complex conjugation.
Use the [intervals of C993 v1](Yin_C_G0993_v1.md#statement) at the first power, with
\[
 0<\delta<1,\qquad a=\lceil\delta g/2\rceil,\qquad
 k=g-2a\ge2,\qquad h=\lfloor k/2\rfloor .
\]
Write \(\mathcal U_d\) for the set of such \(A\) whose roots all have modulus one.
We ask for a Borel probability law of \(C\) on \(\mathcal U_d\), in the coefficient topology, satisfying
\[
 \mathbb E C(z)\equiv P(z)\pmod {z^{k+1}},\qquad
 \mathbb E C_{[2]}(z)\equiv P_{[2]}(z)\pmod {z^{h+1}}.  \tag{1}
\]
The congruences refer to equality of coefficients at zero.

**Power sums and equal weights.**
If (1) holds, every \(C\) in the support agrees with \(P\) through degree \(h\), and
\[
 \mathbb E t_j(C)=t_j\quad (|j|\le k),\qquad
 T_k=(t_{i-j})_{0\le i,j\le k}\succeq0.  \tag{2}
\]
Let \(f\) be a real Laurent polynomial with \(f(z)=f(z^{-1})\), nonnegative on the unit circle and supported on exponents of absolute value at most \(\lfloor k/3\rfloor\).
For \(\ell=1,2,3\) set
\[
                      S_\ell=\frac12\sum_{P(\alpha)=0} f(\alpha)^\ell .
\]
Under (1) we have \(S_\ell\ge0\) for \(\ell=1,2,3\) and, for every integer \(r\ge1\),
\[
 \boxed{\quad r(r+1)S_3-(2r+1)S_1S_2+S_1^3\ge0 .\quad}  \tag{3}
\]

**Exterior roots.**
Use natural logarithms and the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure)
\[
 m\left(b_0\prod_i(z-\alpha_i)\right)
       =\log|b_0|+\sum_i\log\max(1,|\alpha_i|),\qquad b_0\ne0 .
\]
Put \(\mu=m(P)\) and \(b=\max_{P(\alpha)=0}\log|\alpha|\).
If \(T_k\succeq0\) and \(0<\mu\le M\) for fixed \(M\), then
\[
 kb\ll_M\log(2d)+\mu/b,\qquad
 b\ll_{M,\delta}\frac{\log(2d)}d+\sqrt{\frac{\mu}{d}}.  \tag{4}
\]
The second estimate is for fixed \(\delta\) and sufficiently large \(d\).
The hypotheses impose no separate bound on the number of exterior roots.

**Arithmetic inputs.**
A monic [strict record in C933 v35, (9)](Yin_C_G0933_v35.md#records) of degree \(d\) attains the smallest positive measure among all nonzero integer polynomials of degree at most \(d\), strictly below the corresponding minimum through \(d-1\).
Along a shrinking sequence of these records, \(0<\mu\to0\), the degrees tend to infinity and eventually each record is irreducible and reciprocal, with every positive power of each root a unit of degree \(d\).
For fixed \(\delta\), on any such sequence with \(T_k\succeq0\) we have
\[
 \#\{\alpha:P(\alpha)=0,\ |\alpha|>1\}\ \ge\ \mu/b
                  \gg_\delta \sqrt{d\mu}\ \longrightarrow\infty .  \tag{5}
\]
Independently of (1) and (2), on every shrinking record sequence with \(db=O(1)\) the left side of (3) is eventually strictly positive simultaneously for all integers \(r\ge1\) and all the polynomials
\[
            f_n(z)=2-z^n-z^{-n},\qquad 1\le n\le\lfloor k/3\rfloor .
\]

**An example of the extra restriction in (3).**
For \(\delta=9/16\) and every \(n=257^j\), \(j\ge1\), the [polynomial \(P_n\) in (10)](#example) of degree \(16n\) is monic, integral, irreducible and reciprocal.
Every positive power of a root retains degree \(16n\).
It has \(8n\) exterior roots and \(\log 7\le m(P_n)\le\log475\).
Its \(T_k\) is positive semidefinite, and (3) fails for \(f_n\) and \(r=\lfloor16n/5\rfloor\).
Consequently it admits no law in (1).

**A single polynomial.**
For any real symmetric list \(t_{-j}=t_j\) through \(k\) with \(t_0=d=2g\),
\[
 \boxed{\quad \lambda_{\min}(T_k)>\pi k
     \quad\Longrightarrow\quad
     \exists\, C\in\mathcal U_d\quad t_j(C)=t_j\quad (|j|\le k).\quad} \tag{6}
\]
For the list of \(P\), the point mass on this \(C\) satisfies (1).

For a sufficient condition in terms of the roots of \(P\), write \(\alpha=|\alpha|\exp(2\pi i x_\alpha)\) with \(x_\alpha\in\mathbb R/\mathbb Z\).
Suppose the largest cyclic gap among the \(x_\alpha\) is at most \(D/d\) in turns.
Assume also that every half-open arc \(I\) of length \(1/d\) in turns satisfies
\[
            \sum_{\substack{|\alpha|>1\\x_\alpha\in I}}
                        (d\log|\alpha|)^2\le B .
\]
With \(c=k/d\), one has
\[
 \boxed{\quad
 \frac{\lambda_{\min}(T_k)}d\ge
    \frac1D-2\pi c-2(1+2\pi c)\bigl(\cosh(c\sqrt B)-1\bigr).
 \quad}  \tag{7}
\]
In particular, for fixed \(D\ge1\) and \(B\ge0\) there is a \(c_0>0\) depending only on them such that \(k/d\le c_0\) suffices for the point mass conclusion.
This includes any fixed \(0<\delta<1\) with \((1-\delta)/2\le c_0\) once \(g\) is large enough.

<a id="means"></a>
## Vanishing variances and the logarithm at zero

Inversion preserves the multiset of roots of \(A\).
The product of all roots is one and each pair off \(\{1,-1\}\) has product one.
Hence \(-1\) has even multiplicity, and the even degree gives the same conclusion for \(1\).
Thus the roots form \(g\) inverse pairs, allowing repetitions.
In particular \(\mathcal U_d\) is the continuous image of \([0,\pi]^g\) by the map
\[
             (\theta_i)_{i=1}^g\longmapsto
                 \prod_{i=1}^g(1-2\cos(\theta_i)z+z^2).
\]
The coefficients are consequently bounded on \(\mathcal U_d\).
The series for the logarithm at constant term one and all products used in the expectations have coefficients polynomial in the input coefficients.
We can therefore take their expectations coefficient by coefficient.

Reciprocity gives \(A(z)=\prod_\beta(1-\beta z)\), whence
\[
             A(z)A(-z)=A_{[2]}(z^2),\qquad
             \log A(z)=-\sum_{j\ge1}t_j(A)z^j/j .  \tag{8}
\]
The logarithm is the formal one with constant term zero.
Put \(R=C-P\).
Expanding the product in (8) and using (1) gives
\[
 \mathbb E[R(z)R(-z)]
   =\mathbb E C_{[2]}(z^2)-P_{[2]}(z^2)
      -P(z)\mathbb E R(-z)-P(-z)\mathbb E R(z)
   =O(z^{k+1}),
\]
since \(2h+2\ge k+1\).
Here and below \(O(z^s)\) at zero means vanishing in all degrees less than \(s\).
Assume inductively that the coefficients of \(R\) below \(j\) vanish almost surely, starting with the constant term.
For \(1\le j\le h\) the coefficient at \(2j\) on the left is then \((-1)^j\mathbb E\bigl[([z^j]R)^2\bigr]\).
It vanishes since \(2j\le k\).
The coefficients are real, so \([z^j]R=0\) almost surely.
These finitely many equalities hold together on a closed set of full measure and hence throughout the support.

The order of \(R\) now gives
\[
             \log C-\log P=\log(1+R/P)=R/P+O(z^{2h+2}).
\]
Taking expectations and using \(\mathbb E R=O(z^{k+1})\) proves the moment equalities in (2) by (8) and inversion.
For \(v=(v_0,\ldots,v_k)\in\mathbb C^{k+1}\) we obtain
\[
        v^*T_k v=\mathbb E\sum_{C(\beta)=0}
                       \left|\sum_{j=0}^k v_j\beta^j\right|^2\ge0
\]
because \(\bar\beta=\beta^{-1}\) and \(t_{-j}=t_j\).
Conversely, if a single \(C\in\mathcal U_d\) matches the \(t_j\) through \(k\), exponentiating (8) gives \(C-P=O(z^{k+1})\).
The product identity in (8) gives agreement after squaring at every index \(\ell\) with \(2\ell\le k\).

<a id="cubic"></a>
## The restriction from equal weights on inverse pairs

On each spectrum in the support write \(y_i=f(\beta_i)\), with one \(\beta_i\) from each inverse pair.
Both members give the same value and \(y_i\ge0\).
The power sums agree individually through \(h\) by (8).
Since \(\lfloor k/3\rfloor\le h\), we have \(\sum_i y_i=S_1\) on each such spectrum.
The powers \(f^\ell\) for \(\ell=1,2,3\) use exponents of absolute value at most \(k\), so (2) gives
\[
                 \mathbb E\sum_{i=1}^g y_i^\ell=S_\ell .
\]
These sums are symmetric in the pairs and equal half the corresponding sums over all roots.
This also gives their measurability and \(S_\ell\ge0\).

If \(S_1=0\), every \(y_i\) vanishes and (3) follows.
Otherwise put \(p_i=y_i/S_1\).
On the compact simplex \(\{p_i\ge0,\ \sum_i p_i=1\}\) minimize
\[
                 \sum_i\bigl(r(r+1)p_i^3-(2r+1)p_i^2+p_i\bigr)
\]
and among all minimizers choose one with the fewest positive coordinates.
For two entries \(u,v\) of sum \(s\), their contribution is affine in \(uv\), since \(u^2+v^2=s^2-2uv\) and \(u^3+v^3=s^3-3suv\).
If both entries are positive and unequal, then \(0<uv<s^2/4\), and varying \(u\) from \(0\) to \(s/2\) gives the whole interval of products.
An affine function minimized there is constant on the interval, so replacing them by \(s,0\) contradicts the choice of minimizer.
The positive entries therefore all equal \(1/m\) for some integer \(m\ge1\).
The minimum is \((m-r)(m-r-1)/m^2\ge0\).
Multiply by \(S_1^3\) and take expectations to obtain (3).

<a id="powers"></a>
## A lower bound for a sum of powers

We give the special case of Turán's second main theorem needed for (4).
For attribution see [MV25-U001](../audits/literature/MV25/Yin_U001.md#mv25-u001), Theorem K.3 on printed p. 350 of the [author manuscript](../literature/pdf/MV25.pdf#page=358), with \(M=N=H\) and all weights one.
The following direct proof uses a rational function with one summand per occurrence and permits coincident bases.

Take \(H\ge1\) complex numbers \(w_i\) with \(\max_{1\le i\le H}|w_i|=1\) and put \(s_j=\sum_i w_i^j\).
We claim
\[
                L=\max_{H<j\le2H}|s_j|\ge 2(16e)^{-H}.  \tag{9}
\]
Choose \(1/2\le R\le1\) with
\[
                      \prod_i\bigl|R-|w_i|\bigr|\ge 2\cdot8^{-H}.
\]
Indeed, the monic polynomial \(\prod_i(x-|w_i|)\) on \([1/2,1]\) has supremum norm at least that of \(2\cdot8^{-H}T_H^{\mathrm{Ch}}(4x-3)\), where \(T_H^{\mathrm{Ch}}(\cos\theta)=\cos(H\theta)\).
The cosine recurrence gives leading coefficient \(2^{H-1}\) before rescaling, hence the comparison polynomial is monic.
A strictly smaller supremum norm would force their difference of degree at most \(H-1\) to have a zero between each successive pair of the \(H+1\) alternating extrema.
At a maximum of the absolute value of the product, \(R\) differs from every \(|w_i|\) and in particular from one.

Set
\[
      A(z)=\prod_i(z-w_i),\qquad
      V(z)=\sum_i\frac{w_i^{H+1}}{z-w_i}.
\]
The polynomial \(AV\) has degree at most \(H-1\).
At infinity \(V(z)=\sum_{\ell\ge0}s_{H+1+\ell}z^{-\ell-1}\).
Thus for \(0\le m<H\) we have
\[
  \bigl|[z^m]\bigl(A(z)V(z)\bigr)\bigr|
   =\left|\sum_{j=m+1}^H ([z^j]A)s_{H+j-m}\right|
   \le L\prod_i(1+|w_i|)\le 2^H L .
\]
On \(|z|=R\) we have \(|A(z)|\ge 2\cdot8^{-H}\).
The circular mean of \(z^{-H}V(z)\) there is minus the number of occurrences with \(|w_i|>R\).
For an outside occurrence the expansion of \(w_i^{H+1}/(z-w_i)\) is \(-w_i^H\sum_{\ell\ge0}(z/w_i)^\ell\), with coefficient \(-1\) at \(z^H\).
For an inside occurrence the expansion has only negative powers.
Both expansions converge absolutely on this circle, and at least one occurrence is outside.
Consequently
\[
   1\le R^{-H}\max_{|z|=R}|V(z)|
     \le \frac{16^H L}{2}\sum_{j=1}^H R^{-j}
     \le \frac{16^H L}{2}(2^{H+1}-2).
\]
For \(H=1,2\) one has \(2^{H+1}-2\le e^H\) directly, and for \(H\ge3\) use \((e/2)^3>2\).
This proves (9).

<a id="house"></a>
## The largest modulus and the number of exterior roots

Assume \(T_k\succeq0\) and \(0<\mu\le M\), so \(0<b\le\mu\).
The principal submatrices of \(T_k\) on \(0,j\) give \(|t_j|\le d\) for \(1\le j\le k\).
In the [stride argument of C904 v190](Yin_C_G0904_v190.md#phases) the corresponding traces vanish.
Here select the \(H\) roots with \(\log|\alpha|>b/2\), so \(1\le H\le2\mu/b\).
If \(k\ge4H\), take \(u=\lfloor k/(2H)\rfloor\ge k/(4H)\).
Apply (9) to the selected bases \(w_i=(e^{-b}\alpha_i)^u\), whose largest modulus is one.
For some \(H<j\le2H\) the index \(n=uj\) lies in \([k/4,k]\) and
\[
      2(16e)^{-H}e^{nb}
       \le\left|\sum_{i=1}^H\alpha_i^n\right|
       \le d+(d-H)e^{nb/2}\le2d e^{nb/2}.
\]
Thus \(kb\le8(\log d+H\log(16e))\).
If \(k<4H\), use \(kb<4MH\) since \(b\le\mu\le M\).
This proves the first bound of (4) since \(H\le2\mu/b\).
For fixed \(\delta\) we have \(k/d\to(1-\delta)/2\).
Either the term with \(\log(2d)\) or the term with \(\mu/b\) accounts for at least half the upper bound for \(kb\), giving the second estimate.

For shrinking records the [reduction in C933 v35](Yin_C_G0933_v35.md#records) gives the arithmetic properties in the statement.
A root is nonzero and nontorsion since the polynomial is irreducible of positive measure.
Its minimal polynomial has degree \(d\) and total logarithmic measure \(\mu\).
We use [Voutier's Corollary 2](../audits/literature/Vou96/Yin_U001.md#height) at the statement scope checked there, with the normalization on p. 1 and the bound on [p. 4 of the author edition](../literature/pdf/Vou96--arxiv-v1.pdf#page=4).
For \(d\ge2\) this gives \(\mu>2/(\log(3d))^3\).
Hence \(\log(2d)=o(\sqrt{d\mu})\).
Taking \(M=1\) eventually in (4) gives \(b\ll_\delta\sqrt{\mu/d}\).
Each exterior root contributes at most \(b\) to \(\mu\), proving (5).

<a id="example"></a>
## A positive semidefinite matrix without a common law

Take \(n=257^j\) with \(j\ge1\), \(g=8n\) and \(\delta=9/16\).
Since \(n\equiv1\pmod4\), we have \(a=(9n+3)/4\), \(k=(7n-3)/2\) and \(3n\le k<4n\).
Define \(P_n\) by
\[
 P_n(-z)=z^{8n}\left[
 -241+2(z+z^{-1})+
 \sum_{i=0}^5 b_i\bigl(z^{(8-i)n}+z^{-(8-i)n}\bigr)
 \right],\qquad (b_i)_{i=0}^5=(1,8,30,74,1,1).  \tag{10}
\]
It is monic reciprocal of degree \(16n\) with integer coefficients and constant term one.
On the unit circle the terms other than \(-241\) in the brackets have total absolute value at most \(4+2\sum_i b_i=234\).
Thus \(7\le |P_n|\le475\) there.
The [circle mean of the logarithm](../audits/literature/Den09/Yin_U001.md#mahler-measure) gives the claimed bounds on \(m(P_n)\).
There are no circle roots, so inverse pairing gives exactly \(8n\) exterior roots.

Through degree \(k\) the polynomial is \(1-8z^n+30z^{2n}-74z^{3n}\), since \(n\) is odd.
Writing \(t_m=t_m(P_n)\), (8) gives
\[
        t_n=8n,\qquad t_{2n}=(8^2-2\cdot30)n=4n,\qquad
        t_{3n}=(8^3-3\cdot8\cdot30+3\cdot74)n=14n .
\]
All other \(t_m\) with \(1\le m\le k\) vanish.
Choose \(\zeta\) on the unit circle with \(\zeta+\zeta^{-1}=-1/2\).
Give weight \(48/5\) to each \(n\)-th root of one and \(16/5\) to each \(n\)-th root of \(\zeta\) or \(\zeta^{-1}\).
This positive measure has mass \(16n\).
Its moments vanish off the multiples of \(n\), and at \(\ell n\) the moment equals
\[
                \frac n5\bigl(48+16(\zeta^\ell+\zeta^{-\ell})\bigr).
\]
For \(\ell=1,2,3\) the values of \(\zeta^\ell+\zeta^{-\ell}\) are \(-1/2,-7/4,11/8\), respectively.
The measure therefore represents all required moments and \(T_k\succeq0\).

For \(f_n\) the expansion of \((1-z^n)^\ell(1-z^{-n})^\ell\) gives, for any of the input polynomials,
\[
 S_1=d-t_n,\qquad
 S_2=3d-4t_n+t_{2n},\qquad
 S_3=10d-15t_n+6t_{2n}-t_{3n}.  \tag{11}
\]
Here these values are \(8n,20n,50n\), so \(S_1S_3=S_2^2\).
With \(m_*=S_1^2/S_2=16n/5\), the left side of (3) is
\[
                     S_1^3(1-r/m_*)(1-(r+1)/m_*).
\]
Since \(5\nmid n\), the choice \(r=\lfloor m_*\rfloor\) makes it negative.

<a id="field"></a>
## Irreducibility and the degrees of the powers in (10)

Modulo two the reduction of \(P_n\) is \(B_0(z^n)\), where
\[
 B_0(X)=X^{16}+X^{12}+X^{11}+X^8+X^5+X^4+1
       =X^8 Q(X+X^{-1}),\qquad Q(T)=T^8+T^4+T^3+T+1 .
\]
We verify the order of its roots in characteristic two.
In \(\mathbb F_2[T]\) we have
\[
 \begin{aligned}
      T^8+T    &= Q(T)+T^4+T^3+1,\\
      T^{16}+T &= Q(T)^2+Q(T)+T^2(T+1)(T^3+T^2+1).
 \end{aligned}  \tag{12}
\]
Indeed \(Q(T)^2=T^{16}+T^8+T^6+T^2+1\) and the last product in (12) expands to \(T^6+T^4+T^3+T^2\).
Neither zero nor one is a root of \(Q\).
If a root \(t\) satisfies \(t^8=t\), then \(t^7=1\) and \(t^4+t^3+1=0\).
Dividing by \(t^3\) gives \(t+1+t^4=0\), hence \(t^3=t\), which is impossible.
If \(t^{16}=t\), the second identity in (12) and \(t\ne0,1\) give \(t^3=t^2+1\).
Then \(t^4=t^3+t=t^2+t+1\), so squaring gives \(t^8=t^4+t^2+1=t\), again impossible.
Any irreducible factor of degree \(1,2,3\) or \(4\) would give a root with \(t^8=t\) or \(t^{16}=t\) by the order of the finite field.
Every reducible polynomial of degree eight over \(\mathbb F_2\) has such a factor, proving irreducibility of \(Q\).

For a root \(x\) of \(B_0\) we have \(x\ne0\), so put \(t=x+x^{-1}\) and \(v=x/t\).
The field generated by \(t\) over \(\mathbb F_2\) has \(256\) elements, so \(t^{256}=t\).
The product of \(T-y\) over the distinct elements \(y\) in the squaring orbit of \(t\) is fixed by squaring its coefficients.
It belongs to \(\mathbb F_2[T]\) and vanishes at \(t\), so its degree is at least eight.
Thus the eight distinct roots of \(Q\) are \(t^{2^i}\), \(0\le i<8\).
Their reciprocals sum to one by the linear and constant coefficients of \(Q\).
Since \(x^2+tx=1\), we have \(v^2+v=t^{-2}\).
Successive squaring and addition give
\[
 v^{256}+v=\sum_{i=0}^7 (v^2+v)^{2^i}
          =\left(\sum_{i=0}^7 t^{-2^i}\right)^2=1,\qquad
 x^{256}=t(v+1)=x^{-1}.
\]
Thus \(x^{257}=1\) and \(x\ne1\).
Trial division by the primes through \(13\) proves \(257\) prime, so \(x\) has order \(257\).

If \(y^n=x\) then \(y^{257^{j+1}}=1\) and \(y^{257^j}\ne1\), so every root of \(B_0(z^n)\) has order \(257^{j+1}\).
The order of \(2\) modulo \(257\) is \(16\), since \(2^8\equiv-1\pmod{257}\), and \(2^{16}-1=255\cdot257\).
For \(w=1+257^s u\), \(s\ge1\), \(257\nmid u\), the binomial expansion gives \(w^{257}\equiv1+257^{s+1}u\pmod{257^{s+2}}\).
If \(257\nmid m\), \(m\ge1\), it gives \(w^m\equiv1+m\cdot257^s u\pmod{257^{s+1}}\).
Starting with \(w=2^{16}\) gives \(v_{257}(2^{16m}-1)=1+v_{257}(m)\) for every \(m\ge1\), with \(v_{257}\) denoting the exponent of \(257\).
Every exponent giving one modulo \(257^{j+1}\) is a multiple of \(16\), so the order is \(16\cdot257^j=16n\).
The orbit of any root under squaring thus has size \(16n\), exhausting the degree.
This proves irreducibility modulo two and hence irreducibility of the monic \(P_n\) over the rationals.

We use the [unique modulus argument of C917 v126](Yin_C_G0917_v126.md#roots) at the smallest exterior modulus.
For real \(s>1\) the sum of the terms other than \(-241\) inside the brackets of (10) at \(z=s\) increases strictly from \(234\) to infinity.
Let \(s_*\) be the unique radius where this sum equals \(241\).
At any zero of \(P_n(-z)\) with \(|z|>1\), the triangle inequality gives \(|z|\ge s_*\).
For equality every term of the sum must be positive real because their sum is \(241\).
The term \(2z\) forces \(z=s_*\).
Thus \(-s_*\) is the unique root of \(P_n\) of that modulus.
If two distinct roots had equal positive powers, a Galois automorphism sending the first to \(-s_*\) would send the second to another root of the same modulus.
All \(16n\) images of every positive power are consequently distinct, proving degree preservation.

<a id="records"></a>
## The single frequency test at bounded \(db\)

Now take shrinking strict records with \(db=O(1)\).
For \(1\le j\le d\) put
\[
             s_j=\sum_\alpha \left(\frac{\alpha}
                                 {\max(1,|\alpha|)^2}\right)^j .
\]
The [estimate on multiples in C933 v194, (10)](Yin_C_G0933_v194.md#cost) at divisor \(j\), retaining just its first term, gives
\[
                   |s_j|^2\ll d(j\mu+\log(2d)).
\]
Indeed the \(j\)-th powers form the full list of a monic irreducible integer polynomial of degree \(d\) and measure \(j\mu\) by degree preservation.
At each power this polynomial has nonzero integer discriminant, whose absolute value is therefore at least one.
Reflection into the disk commutes with powering, so retaining the first frequency in [C345 v987, (1)](Yin_C_G0345_v987.md#layers) on this single squarefree layer gives
\[
           e^{-2/d}|s_j|^2\le d\bigl(2j\mu+1+\log(2d)\bigr).
\]

Every exterior root \(\alpha=e^{u+i\theta}\) contributes \(2e^{\mathrm i j\theta}\sinh(ju)\) to \(t_j-s_j\).
The remaining roots contribute zero.
Since \(\sinh(ju)\le ju e^{jb}\) and \(\sum_{|\alpha|>1}\log|\alpha|=\mu\), we get
\[
 \max_{1\le j\le d}\frac{|t_j|}{d}
     \ll \sqrt{\mu+\frac{\log(2d)}d}+\mu e^{db}=o(1).
\]
Consequently \((S_1,S_2,S_3)/d\to(1,3,10)\) uniformly over the indicated \(f_n\) by (11).
After dividing the left side of (3) by \(d^3\) and setting \(x=r/d\) we obtain the quadratic
\[
      \frac{S_3}d x^2+
      \frac{S_3-2S_1S_2}{d^2}x+
      \frac{S_1^3-S_1S_2}{d^3}.
\]
Its coefficients converge uniformly to those of \(10x^2-6x+1\).
The limiting discriminant is \(-4\), so eventually every one of these quadratics has positive leading coefficient and negative discriminant.
This proves strict positivity simultaneously for all \(r\).

<a id="bernstein"></a>
## An integral derivative bound in radians

We need an estimate for derivatives with respect to the angle in radians.
For a trigonometric polynomial \(F\) of degree at most \(k\) write
\[
           \|F\|_1=\frac1{2\pi}\int_0^{2\pi}|F(x)|\,dx .
\]
Then \(\|F^{(j)}\|_1\le k^j\|F\|_1\) for every integer \(j\ge0\).
Here is the passage from the [supremum bound in QZ19-U001](../audits/literature/QZ19/Yin_U001.md#qz19-u001) to the integral.
The input is Bernstein's inequality for trigonometric polynomials with both signs of frequency, [QZ19, Theorem 1.1, p. 3](../literature/pdf/QZ19--arxiv-v1.pdf#page=3).
It is accepted at statement scope in that unit.
I checked this statement on p. 3 and read the Riesz interpolation proof on pp. 4–5 of that version.

Choose \(a(y)=\overline{F'(y)}/|F'(y)|\) where \(F'(y)\ne0\) and zero elsewhere.
The function
\[
          V(x)=\frac1{2\pi}\int_0^{2\pi} F(x+y)a(y)\,dy
\]
is a trigonometric polynomial of degree at most \(k\), with \(\|V\|_\infty\le\|F\|_1\).
Thus \(\|F'\|_1=V'(0)\le k\|F\|_1\).
Iteration gives the asserted estimate.
For real even \(p\) of degree at most \(k\), apply it to \(p-b'\) for any real \(b'\).
By symmetry of both absolute values,
\[
                 \int_0^\pi |p'(x)|\,dx
                       \le k\int_0^\pi |p(x)-b'|\,dx .  \tag{13}
\]

<a id="measure"></a>
## A measure on the half circle

For (6) take \(\pi k<\lambda<\lambda_{\min}(T_k)\).
Since the diagonal of \(T_k\) is \(d\), we have \(\lambda<d\).
Apply the [finite Gram construction in C147 v173](Yin_C_G0147_v173.md#threshold) to \(T_k-\lambda I\).
Since this matrix is positive definite, it is the Gram matrix of vectors \(u_0,\ldots,u_k\) spanning a finite-dimensional complex Hilbert space, with
\[
           \langle u_i,u_j\rangle=t_{i-j}-\lambda\mathbf1_{i=j},
\]
using the inner product linear in the second variable.
The two lists \(u_0,\ldots,u_{k-1}\) and \(u_1,\ldots,u_k\) have identical Gram matrices.
Sending one to the other therefore preserves the norm of every linear combination, giving a well-defined isometry between their spans.
The orthogonal complements of the two spans have equal dimension.
Choose a unitary between those complements to extend the isometry to a unitary \(U\) of the whole space.

For each eigenvalue \(w\) put mass \(\|E_w u_0\|^2\) at \(w\) on the unit circle, where \(E_w\) is the corresponding orthogonal projection.
The masses sum to \(\|u_0\|^2=d-\lambda\).
Since \(U^j u_0=u_j\) for \(1\le j\le k\), the moment of order \(j\) is \(\sum_w w^j\|E_w u_0\|^2=\langle u_0,U^j u_0\rangle=t_{-j}=t_j\).
Adding \(\lambda\) times uniform probability on the circle restores the mass to \(d\) and preserves these moments.
Let \(\nu\) be half the pushforward of this measure under \(w\mapsto\arccos(\operatorname{Re}w)\).
This map takes each semicircle onto \([0,\pi]\), sending uniform probability on the full circle to \(dx/\pi\).
Since \(\cos(j\arccos(\operatorname{Re}w))=\operatorname{Re}(w^j)\) for \(|w|=1\), we have
\[
 \nu([0,\pi])=g,\qquad
 \nu\ge\frac{\lambda}{2\pi}\,dx,\qquad
                  \int_0^\pi\cos(jx)\,d\nu(x)=t_j/2
                  \quad(1\le j\le k).  \tag{14}
\]
The factor \(1/2\) applies also to atoms at the two endpoints.

<a id="nodes"></a>
## Moving the quantiles to match all the moments

Choose \(A\) with \(k/2<A<\lambda/(2\pi)\).
For \(v\in\mathbb R^k\) put \(p_v(x)=\sum_{j=1}^k v_j\cos(jx)\).
There is a unique \(b_v\in\mathbb R\) such that
\[
        \int_0^\pi\tanh(p_v(x)-b_v)\,dx=0 .
\]
For fixed \(v\) the integral is continuous and strictly decreasing in the scalar being subtracted, with limits \(\pi\) and \(-\pi\) at \(-\infty\) and \(+\infty\), respectively.
Comparison of the integrands gives \(|b_v-b_w|\le\|p_v-p_w\|_\infty\).
The measure
\[
       d\nu_v=d\nu+A\tanh(p_v-b_v)\,dx
\]
has mass \(g\) and dominates \(\rho\,dx\) for \(\rho=\lambda/(2\pi)-A>0\).

Put \(F_v(x)=\nu_v([0,x])\).
For \(i=1,\ldots,g\), define
\[
      x_i(v)=\inf\{x\in[0,\pi]: F_v(x)\ge i-1/2\}.
\]
Since \(F_v(\pi)=g\) and \(F_v\) is right continuous, \(F_v(x_i(v))\ge i-1/2\).
By the defining infimum and continuity of the measure from below, \(\nu_v([0,x_i(v)))\le i-1/2\), with an empty interval at zero.
The distribution functions depend continuously on \(v\) in the uniform norm, since the densities of the added signed measures do so.
If \(x=x_i(v)<y=x_i(w)\), then
\[
  F_w(x)+\rho(y-x)\le \nu_w([0,y))\le i-1/2\le F_v(x).
\]
Exchanging \(v,w\) gives \(\rho|x_i(v)-x_i(w)|\le\|F_v-F_w\|_\infty\) in all cases.
This proves continuity even for coincident quantiles and endpoint atoms.

For \(0\le x\le\pi\) we have \(x_i(v)\le x\) exactly when \(i-1/2\le F_v(x)\).
The count of such indices is \(\lfloor F_v(x)+1/2\rfloor\).
It differs from \(F_v(x)\) by at most \(1/2\).
For \(\eta_v=\sum_i\delta_{x_i(v)}-\nu_v\) we thus have \(\eta_v([0,\pi])=0\) and \(|\eta_v([0,x])|\le1/2\).
Writing \(p_v(x)=p_v(\pi)-\int_x^\pi p_v'(y)\,dy\) and integrating gives
\[
 \left|\int p_v\,d\eta_v\right|
   =\left|\int_0^\pi p_v'(y)\eta_v([0,y])\,dy\right|
   \le\frac{k}{2}\int_0^\pi |p_v-b_v|\,dx  \tag{15}
\]
by (13).

Define the continuous map \(H:\mathbb R^k\to\mathbb R^k\) by
\[
          H_j(v)=\sum_i\cos(jx_i(v))-\int\cos(jx)\,d\nu(x),
                              \qquad 1\le j\le k.
\]
Use the zero integral of the perturbation to subtract \(b_v\) in the second term below.
By (15) and \(s\tanh s\ge |s|-1\), we have
\[
 \begin{aligned}
   v\cdot H(v)
     &=\int p_v\,d\eta_v
        +A\int_0^\pi(p_v-b_v)\tanh(p_v-b_v)\,dx\\
     &\ge (A-k/2)\int_0^\pi |p_v-b_v|\,dx-A\pi .
 \end{aligned}
\]
Indeed \(|s|-s\tanh s=2|s|/(e^{2|s|}+1)\le1\).
By cosine orthogonality the integral of \(|p_v-b_v|\) is at least \(\pi |v_j|/2\) for every \(j\).
As \(\max_j |v_j|\ge\|v\|_2/\sqrt{k}\) and \(A>k/2\), we have \(v\cdot H(v)>0\) on a Euclidean sphere of sufficiently large radius \(R\) centered at zero.

We use Brouwer's fixed point theorem in the [electronic edition of Hat02](../audits/literature/Hat02/readme.md#edition), [Corollary 2.15, printed pp. 114–115, PDF pp. 123–124](../literature/pdf/Hat02--author-electronic.pdf#page=123).
I checked the corollary and its application to continuous self-maps of a closed ball, as in [C858 v21](Yin_C_G0858_v21.md#inputs).
I use the statement without a new audit of the homology calculation.
If \(H\) had no zero on the closed ball of radius \(R\), the map \(v\mapsto-RH(v)/\|H(v)\|_2\) would be a continuous self-map of this ball.
The corollary applied after rescaling to the unit ball yields a fixed point of the original map.
It must lie on the sphere and satisfy \(v\cdot H(v)=-R\|H(v)\|_2<0\), a contradiction.

At a zero of \(H\), choose the \(g\) angles \(x_i(v)\) in the [product of quadratic factors](#means).
Equation (14) gives \(t_j(C)=2\sum_i\cos(jx_i(v))=t_j\) for \(1\le j\le k\).
This proves (6) and hence the point mass assertion by (8).

<a id="angles"></a>
## Sampling the projected roots and estimating the radial change

Take \(v\in\mathbb C^{k+1}\) with \(\sum_{j=0}^k|v_j|^2=1\).
Extend the trigonometric polynomial \(F(\theta)=|\sum_{j=0}^k v_j e^{\mathrm i j\theta}|^2\) by
\[
           F(w)=\sum_{i,j=0}^k\bar v_i v_j e^{\mathrm i(j-i)w}
                                       \quad(w\in\mathbb C).
\]
On the real axis it is nonnegative with \(\|F\|_1=1\) by orthogonality.
Writing \(\theta_\alpha=2\pi x_\alpha\) in radians and using \(t_{j-i}=t_{i-j}\), we have
\[
          v^*T_k v=\sum_\alpha F(\theta_\alpha-\mathrm i\log|\alpha|).
\]

In cyclic order each consecutive interval of angles has length at most \(2\pi D/d\).
Integrate \(F\) on each interval using its left endpoint value plus the integral of \(|F'|\) over the interval as an upper bound.
Allowing intervals of zero length, we get
\[
       2\pi\le\frac{2\pi D}{d}
        \left(\sum_\alpha F(\theta_\alpha)+\int_0^{2\pi}|F'|\right),
 \qquad
       \sum_\alpha F(\theta_\alpha)\ge d/D-2\pi k .
\]

Partition the circle into \(d\) half-open intervals \(I\) of length \(2\pi/d\) in radians.
For every continuously differentiable periodic \(V\), the supremum of \(|V|\) on \(I\) is at most its average there plus the integral of \(|V'|\) there.
Applying this observation to each even derivative and using the [integral estimate](#bernstein) gives
\[
       \sum_I\sup_I|F^{(2\ell)}|
             \le d\|F^{(2\ell)}\|_1+2\pi\|F^{(2\ell+1)}\|_1
             \le(d+2\pi k)k^{2\ell}.
\]
For each exterior root put \(u_\alpha=\log|\alpha|\).
Its inverse conjugate is an interior root with the same angle and opposite logarithmic modulus.
These pairs exhaust the roots off the circle by reality and reciprocity.
In \(F(\theta_\alpha-\mathrm i u_\alpha)+F(\theta_\alpha+\mathrm i u_\alpha)-2F(\theta_\alpha)\) the odd Taylor terms cancel.
The absolute value of this difference is at most
\[
                2\sum_{\ell\ge1}\frac{u_\alpha^{2\ell}}{(2\ell)!}
                                    |F^{(2\ell)}(\theta_\alpha)|.
\]
For \(\ell\ge1\) the sum of \(u_\alpha^{2\ell}\) over the exterior roots in each \(I\) is bounded by the \(\ell\)-th power of their sum of squares, hence by \((B/d^2)^\ell\).
Summing the absolutely convergent bounds gives
\[
 \left|v^*T_k v-\sum_\alpha F(\theta_\alpha)\right|
    \le2(d+2\pi k)\bigl(\cosh(k\sqrt B/d)-1\bigr).
\]
Taking the minimum over unit vectors proves (7).
At \(c=0\) the right side of (7) exceeds \(\pi c\) by \(1/D\).
Continuity gives the claimed range \(0<c\le c_0\) for (6), and \(k/d\le(1-\delta)/2\) by the choice of \(a\).

<a id="limits"></a>
## The remaining question about shrinking records

The example has measure bounded away from zero.
For shrinking records (4) leaves open the case of many exterior roots, and the [single frequency calculation](#records) concerns only the indicated \(f_n\).

Since the mean eigenvalue of \(T_k\) is \(d\), the hypothesis in (6) requires \(k<d/\pi\).
For fixed \(\delta<1-2/\pi\) this hypothesis fails eventually.
It remains open here whether a shrinking record sequence can satisfy both the gap and the radial bounds in (7) with fixed \(D,B\).
Such bounds would give a real completion for a sufficiently short fixed linear fraction of the degree.
The construction gives no integrality of its coefficients.
Whether positivity or the equal-weight restrictions already exclude (1) on every shrinking strict record sequence remains open.
Even such an exclusion would leave the [problem of obtaining a common law](Yin_C_G0993_v1.md#limits) from the arithmetic of the records.

## Assessment history

### Decision common-real-law

| Field | Value |
| --- | --- |
| date | 2026-12-30T09:18 |
| status | proved |
| reason | I adopt (1) through (7) with the example and the stated tests after R2839. I checked the passage from vanishing variances to moment equality, the equal weights on inverse pairs, the strict eigenvalue threshold and the limitation from the mean eigenvalue. The example stays at positive distance from zero measure. No real completion for every shrinking record or integral lift follows. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C993 v3](#statement) | Restrictions on a common real law for the initial coefficients and the squared roots, and a sufficient condition for realization by one real polynomial. |
| argument | [Moments](#means) | Support of a Borel law, variance and the logarithm. |
| argument | [Cubic test](#cubic) | Equal weights for the inverse pairs. |
| argument | [Power sums](#powers) | A bound in a prescribed range. |
| argument | [Root moduli](#house) | Bounds on the largest modulus and on the number of exterior roots. |
| argument | [Separation](#example) | Toeplitz positivity without the cubic inequality. |
| argument | [Example fields](#field) | Irreducibility and all power degrees. |
| argument | [Single frequencies](#records) | Uniform positivity for the indicated test on records of bounded scaled largest logarithm. |
| argument | [Variation](#bernstein) | Integrated derivative estimate in radians. |
| argument | [Representation](#measure) | Half-circle measure with a lower density bound. |
| argument | [Quantiles](#nodes) | Equal weights from moving the sampling points in a closed ball. |
| argument | [Input spectrum](#angles) | Quantified control by angular gaps and radial second moments on arcs. |
| argument | [Scope](#limits) | Necessary size constraint for the sufficient condition. |
| dependency | [C993 v1](Yin_C_G0993_v1.md#statement) | Common-law problem and agreement intervals. |
| dependency | [C993 v1](Yin_C_G0993_v1.md#agreement) | Earlier variance argument for a finite law. |
| dependency | [C345 v138](Yin_C_G0345_v138.md#positive) | Unit-circle moment test. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Reduction to reciprocal strict records. |
| dependency | [C933 v194](Yin_C_G0933_v194.md#cost) | Folded sums through the degree. |
| dependency | [C345 v987](Yin_C_G0345_v987.md#layers) | Squarefree root energy with damping. |
| dependency | [C904 v190](Yin_C_G0904_v190.md#phases) | Stride in the phase estimate. |
| dependency | [C917 v126](Yin_C_G0917_v126.md#roots) | Uniqueness for one modulus and transitivity. |
| dependency | [C147 v173](Yin_C_G0147_v173.md#threshold) | Finite truncated moment representation. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| dependency | [MV25](../audits/literature/MV25/Yin_U001.md#mv25-u001) | Turán power sum estimate. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Absolute height lower bound. |
| dependency | [QZ19](../audits/literature/QZ19/Yin_U001.md#qz19-u001) | Derivative estimate for a trigonometric polynomial. |
| dependency | [Hat02](../audits/literature/Hat02/readme.md#edition) | Brouwer fixed point theorem in the stated edition. |
| support | [C858 v21](Yin_C_G0858_v21.md#inputs) | Earlier fixed point application. |
| support | [R2831](../audits/reviews/Yin_R_G2831_v1.md#finding) | Prior finite-law review. |
| review | [R2839](../audits/reviews/Yin_R_G2839_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-common-real-law)
