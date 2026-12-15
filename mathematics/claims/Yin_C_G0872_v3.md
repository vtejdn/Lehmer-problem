---
author: Yin
---

# Binomial coefficient arrays of small height over arbitrary number fields

A small height for a binary form can force a linear factor of very high multiplicity.
We use the Mahler measure at infinity and the coefficient array **after division by the binomial coefficients** at finite places.
The coefficients may have arbitrarily large field degree.
The structure below is uniform in that degree and uses the product formula for the same array throughout.

For a real integral array, a large central binomial coefficient relative to the measure forces the normalized linear factors to concentrate near one of two directions.
The [integral differences of v2](Yin_C_G0872_v2.md#differences) use that sign to prove rigidity.
In a general number field the direction can have arbitrary phase at each embedding.
We first obtain a recurrence of low order by applying differences to the columns of a matrix.
We then show that every root of the minimal recurrence must approximate the chosen local phase.
Their separation by the product formula forces just one root.

<a id="statement"></a>
## The height and the two alternatives

Let \(K\) be any number field of degree \(D\).
For \(b=(b_0,\ldots,b_d)\in K^{d+1}\setminus\{0\}\), \(d\ge1\), put
\[
  W_b(X,Y)=\sum_{i=0}^d \binom di b_i X^{d-i}Y^i,\qquad
  M_\sigma=M\big((\sigma W_b)(X,1)\big),\qquad
  B_{\mathfrak p}=\max_i |b_i|_{\mathfrak p}.
\]
Use the [multiplicative Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) with the actual leading coefficient and ordinary complex modulus.
Here \(\sigma\) runs through every embedding into \(\mathbb C\), and \(|z|_{\mathfrak p}=(\mathrm N\mathfrak p)^{-v_{\mathfrak p}(z)}\) with integer order at each nonzero prime ideal of the ring of integers.
Use \(|0|_{\mathfrak p}=0\), natural logarithms and
\[
    \mathcal H(b)=\frac1D\left(\sum_\sigma\log M_\sigma+
                       \sum_{\mathfrak p}\log B_{\mathfrak p}\right),
          \qquad A=\mathcal H(b)+\log(d+1).                            \tag{1}
\]
This is a logarithmic height.
The finite maximum is taken **before** multiplying the entries by \(\binom di\).
For a primitive integral array over \(\mathbb Q\) it gives \(\log M(W_b(X,1))\).
Write \(h\) for ordinary absolute logarithmic projective height, using the maximum at every place, and \(h(z)=h([1:z])\).
By the [product formula and extension weights](Yin_C_G0933_v4.md#weights), (1) is invariant under scaling and field extension.
The same is true of \(h\).
In particular \(\mathcal H(b)\ge h([b])\ge0\), since \(|\sigma b_i|\le M_\sigma\) by the root product.

**Theorem.**
Suppose
\[
                              A\le d/128 .                            \tag{2}
\]
One of the following descriptions holds.

* The array vanishes for \(d/3\le i\le2d/3\).
  Put \(r=\max_{b_i\ne0}\min(i,d-i)\).
  If \(r>0\), then
  \[
               \mathcal H(b)\ge\log\binom{\lfloor2d/3\rfloor}{r}
                   \ge r\log(\lfloor2d/3\rfloor/r).                   \tag{3}
  \]
* For some \(\lambda\in K^\times\) and a polynomial \(p\in K[T]\) of degree \(r<3A\),
  \[
            b_i=\lambda^i p(i)\quad(0\le i\le d),\qquad
                   (X+\lambda Y)^{d-r}\mid W_b(X,Y).                  \tag{4}
  \]
  The multiplicity at this linear factor is exactly \(d-r\).
  If \(r=0\) then \(\mathcal H(b)=d h(\lambda)\).
  If \(r>0\), for each integer \(r\le L\le d/2\),
  \[
       \mathcal H(b)\ge (d-2L)h(\lambda)
                            +r\log\left(\frac{\lfloor L/r\rfloor}{2}\right). \tag{5}
  \]

In particular, for \(\mathcal H(b)=o(d)\), \(r=o(d)\) and for \(r>0\) one has \(r\log(d/r)\le\mathcal H(b)+O(r)\).
If \(\mathcal H(b)\le C\log d+O(1)\) with fixed \(C\ge0\), then \(r\le\lfloor C\rfloor\) eventually.
We give a [consequence at height below \(\log d\)](#low) and its precise relation to the unrestricted Lehmer problem.

<a id="local"></a>
## Local concentration and differences

If all central entries vanish, the [window argument of v2](Yin_C_G0872_v2.md#windows) at each embedding, applied to the first \(\lfloor2d/3\rfloor+1\) entries or to the reversed list, gives
\[
                  M_\sigma\ \ge\ \binom{\lfloor2d/3\rfloor}{r}
                                                |\sigma b_j|
\]
for a fixed extremal entry \(b_j\ne0\) at distance \(r\) from its nearer end.
The argument uses normalized differentiation for actual degree at most the grade and no integrality.
Since \(B_{\mathfrak p}\ge|b_j|_{\mathfrak p}\), summing logs gives (3) by the product formula and the elementary binomial product bound.

For the rest of the proof fix \(b_j\ne0\), \(d/3\le j\le2d/3\).
For each embedding write
\[
             \sigma W_b=\eta M_\sigma\prod_{\nu=1}^d(u_\nu X+v_\nu Y),
      \qquad |\eta|=1,\quad 0\le u_\nu\le1,\quad |v_\nu|\le1.
\]
Use \((1,-z)/\max(1,|z|)\) for a root \(z\) and \((0,1)\) for a missing degree.
Choose \(z_\sigma\in\mathbb C\) of modulus one so that \(\overline{z_\sigma}\sum u_\nu v_\nu\) is real nonnegative, and put
\[
         x_\sigma=\frac1d\sum_\nu |v_\nu-z_\sigma u_\nu|^2 .
\]
For \(\rho=j/(d-j)\), \(1/2\le\rho\le2\), the estimate in [v2, (6)](Yin_C_G0872_v2.md#concentration) becomes
\[
 \frac{|\sigma b_j|}{d+1}
 \le M_\sigma\left(1-\frac{\rho}{(1+\rho)^2}x_\sigma\right)^{d/2}.
\]
Indeed at \(|Z|=\rho\) the sum of \(|u_\nu+v_\nu Z|^2\) is at most \(d(1+\rho)^2-\rho d x_\sigma\) by the maximizing phase.
Bound the product by the arithmetic-geometric mean inequality for these squares and extract the coefficient of \(Z^j\).
Its binomial factor times \(\rho^j/(1+\rho)^d\) is at least \(1/(d+1)\), since the index is a mode.
Hence \(x_\sigma\le (9/d)\log((d+1)M_\sigma/|\sigma b_j|)\), using \(\log(1-t)\le-t\).
The product formula applied to \(b_j\) gives
\[
                   \frac1D\sum_\sigma x_\sigma\le 9 A/d.              \tag{6}
\]

Write \(T\) for forward translation of an array, so all indices of \((T-z)^k b\) are restricted to \(0,\ldots,d-k\).
For \(0\le k\le d\),
\[
             \left|((T-z_\sigma)^k\sigma b)_i\right|
                              \le M_\sigma x_\sigma^{k/2}.             \tag{7}
\]
At \(k=0\) take the final factor as one.
For positive \(k\) average the products over all ordered permutations of the pairs, using the first \(i\) factors \(v_\nu\), the next \(k\) factors \(v_\nu-z_\sigma u_\nu\) and the remaining factors \(u_\nu\).
Expansion gives the left side before taking modulus and after multiplication by \(\eta M_\sigma\).
Cauchy–Schwarz and the elementary symmetric mean bound on the \(k\) selected squared differences give (7), with the same [Maclaurin inequality and proof](Yin_C_G0872_v2.md#differences) as in v2.

<a id="rank"></a>
## A relation of small degree

For \(0\le l\le d\) let
\[
                   H_l=(b_{i+j})_{0\le i\le d-l,\ 0\le j\le l}.
\]
Set \(l=\lceil 2A\rceil\le3A\).
Here and below (2) implies \(d\ge128\), since \(d/\log(d+1)\) is increasing and is less than \(128\) at \(d=128\).
In particular \(A>1\) and \(2l<d\).
Consider a square minor of \(H_l\) using all \(l+1\) columns.
At \(\sigma\), change the columns of shifts \(T^j\) to \((T-z_\sigma)^j\).
The transformation has determinant one.
By (7) the resulting determinant has modulus at most
\[
                 (l+1)!\, M_\sigma^{l+1} x_\sigma^{l(l+1)/4}.
\]
The bound at each finite prime is \(B_{\mathfrak p}^{l+1}\) by the original matrix.
If the minor is nonzero, no \(x_\sigma\) vanishes.
Apply the product formula, divide by \(l+1\) and use (6) and concavity of the logarithm.
This gives
\[
            0\le\mathcal H(b)+\log(l+1)+\tfrac l4\log(9A/d)
              \le A+\tfrac A2\log(9/128)<0,
\]
a contradiction.

Let \(s\) be the smallest degree such that \(H_s\) has a nonzero kernel vector.
Then \(1\le s\le l\).
Identify a vector \((q_0,\ldots,q_s)\) in this kernel with a form \(Q=\sum q_i X^{s-i}Y^i\), and fix such a nonzero \(Q\) over \(K\).
Let \(V_j\) be the vector space of degree-\(j\) binary forms, with \(V_j=0\) for \(j<0\).
The functional on \(V_d\) given by \(X^{d-i}Y^i\mapsto b_i\) vanishes on \(Q V_{d-s}\).
All ranks and the minimal degree remain the same over any extension field by the minor criterion.

Put \(m=\lfloor d/2\rfloor\).
We claim
\[
                        \ker H_m=Q V_{m-s}.                            \tag{8}
\]
For any nonzero \(R\in\ker H_m\), let \(G\) be the homogeneous gcd of \(Q,R\), of degree \(g\).
The space \(Q V_{d-s}+R V_{d-m}\) is contained in \(G V_{d-g}\).
Its dimension is \(d-g+1\), since the intersection consists of the multiples of \(QR/G\) in degree \(d\) and \(s+m\le d\).
Here we use unique factorization over a field in two variables, as in [Hungerford, III.6.11–14, pp. 162–164](../literature/pdf/Hun74.pdf#page=188).
Thus the functional vanishes on \(G V_{d-g}\), so \(g=s\) by minimality.
This proves one inclusion in (8), and multiplication of the relation proves the reverse inclusion.

For comparison this kernel is the degree-\(m\) part of the apolar ideal of \(W_b\).
Differentiating by \(\partial_X^{m-j}\partial_Y^j\) at coefficient index \(i\) of the output gives \((d!/(d-m)!)\binom{d-m}i b_{i+j}\).
The kernel statement agrees with the catalecticant description and Sylvester's theorem as given by [Dimca and Sticlaru, arXiv:2105.12016v4, (2.1) and Theorem 2.3, p. 4](https://arxiv.org/pdf/2105.12016v4#page=4).
We used only the preceding dimension argument.

<a id="relation-height"></a>
## Height of the minimal relation

For a nonzero binary form \(R\) of grade \(n\), define a different height
\[
  h_M(R)=D^{-1}\left(\sum_\sigma\log M((\sigma R)(X,1))
                      +\sum_{\mathfrak p}\log\|R\|_{\mathfrak p}\right),
\]
where \(\|R\|_{\mathfrak p}\) is the maximum of the finite absolute values of its **ordinary** coefficients.
These quantities can be evaluated after a field extension.
This height is additive on products.
At finite primes divide each factor locally by a coefficient of maximum modulus and reduce modulo the prime.
The two nonzero reduced forms have nonzero product, proving multiplicativity of the maximum.
At infinity use multiplicativity of Mahler measure.
For a linear form \(vX-uY\) we get \(h([u:v])\), including either coordinate zero.
Splitting into linear factors shows \(h_M(R)\ge0\), and the root product bounds the projective coefficient height by
\[
                     h([\operatorname{coeff} R])\le h_M(R)+n\log2 .   \tag{9}
\]

We show \(h_M(Q)\le2A\).
Let \(t=m-s+1\ge d/3\).
Form the \((m+1)\)-by-\(t\) matrix whose columns are the coefficients of \(X^{t-1-j}Y^jQ\), \(0\le j<t\).
By (8) they span the kernel of \(H_m\), which has rank \(s\) as a matrix map since its nullity is \(t\).
Choose \(s\) independent rows of \(H_m\).
The list of maximal minors of the column matrix has the same projective height as the list of maximal minors of these rows.
Indeed they correspond by complementary index sets, up to signs and a common nonzero factor.
To see this permute coordinates, change the row basis to \([I_s\ B]\) and take the kernel basis with blocks \(-B,I_t\) stacked vertically.
Expansion along unit rows or columns gives matching minors of \(B\) up to sign.
Each basis change scales its entire list by one determinant.
This also explains the use of complementary minors in the [rational calculation of C345 v461](Yin_C_G0345_v461.md#volume).

By the determinant expansion on the selected rows, their minors have projective height at most \(s\mathcal H(b)+\log(s!)\).
At a finite prime the maximum modulus of the column minors equals \(\|Q\|_{\mathfrak p}^t\).
Indeed after locally scaling \(Q\) to maximum one, its reduction is nonzero and the indicated multiples remain independent by polynomial multiplication.
At an embedding the square root of the sum of squared moduli of the column minors is the product of successive distances of the columns from the spans of earlier ones.
This follows by orthogonalization and [Cauchy–Binet, Knill, (1), p. 1](https://arxiv.org/pdf/1306.0062v3#page=1) for the Gram determinant.
Each distance is at least \(M((\sigma Q)(X,1))\).
In fact subtracting any combination of previous columns gives the coefficients of \(\sigma Q\) times a form whose dehomogenization at \(Y=1\) has **lowest** nonzero coefficient one.
This factor has measure at least one.
The coefficient Euclidean norm dominates the measure by orthogonality on the circle and the arithmetic-geometric mean inequality for squared moduli.
This is Landau's inequality, as in the [integer case recorded in MV226, Section 2](../audits/literature/MV226/Yin_U001.md#mv226-graeffe-transform), with the same integral proof for complex coefficients.
Thus the maximum modulus of the minors at the embedding is at least \(M((\sigma Q)(X,1))^t/\sqrt{\binom{m+1}t}\).
Combining the two estimates gives
\[
 t h_M(Q)\le s\mathcal H(b)+\log(s!)+\tfrac12\log\binom{m+1}t
                         \le s A+\tfrac12(m+1)\log 2 .
\]
This implies \(h_M(Q)\le 2A\) using \(s\le3A,\ t\ge d/3,\ m+1\le d,\ A>1\) and (2).

<a id="single"></a>
## The phases force one root of the relation

Work now in a splitting field containing \(K\), retaining the notation \(D\) for the degree of the field used in each average.
All previous inequalities persist, and (6) averages the same data with repetitions.
Take any projective root \(q=[u:v]\) of \(Q\), so
\[
             Q=(vX-uY)C,\qquad C=\sum_{j=0}^{s-1} c_j X^{s-1-j}Y^j .
\]
By (9) and additivity, \(h([c])\le2A+(s-1)\log2\le5A\).
Put \(N=d-s+1\) and
\[
                      w_i=\sum_{j=0}^{s-1} c_j b_{i+j},
                                      \qquad 0\le i\le N .
\]
Minimality of \(s\) makes \(w\ne0\).
The relation gives \(v w_i-u w_{i+1}=0\).
Thus \(w_i=a u^{N-i}v^i\) for some \(a\ne0\), also for a zero coordinate with zeroth powers one.
Consequently
\[
                     h([w])=N h(q).
\]

At an embedding use the maximum norm of vectors and put
\[
       B_\sigma(q)=\frac{s\|\sigma c\|_\infty M_\sigma}{\|\sigma w\|_\infty}
                \ge1,\qquad E_\sigma(q)=B_\sigma(q)^{1/N}.
\]
At a finite place use the analogous ratio with \(s\) omitted and \(M_\sigma\) replaced by \(B_{\mathfrak p}\).
This ratio is at least one by the ultrametric inequality.
Adding the logarithms and using (1) on the original array gives
\[
 h(q)+\frac1D\sum_\sigma\log E_\sigma(q)
 \le \frac{\log s+h([c])+\mathcal H(b)}{N}
 \le \frac{6A}{d-3A}\le\frac{6}{125}<\frac1{16}.                       \tag{10}
\]
In particular a product of large local linear combinations cannot obstruct the next comparison.

Apply (7) at order \(N\) to the \(s\) shifts of \(b\) defining \(w\).
At \(\sigma\), writing \(u,v\) in the next formula for their embedded values, the explicit geometric sequence gives
\[
 \left(\frac{|v-z_\sigma u|}{\max(|u|,|v|)}\right)^N
    =\frac{|((T-z_\sigma)^N\sigma w)_0|}{\|\sigma w\|_\infty}
    \le B_\sigma(q)\,x_\sigma^{N/2}.                                   \tag{11}
\]
If one coordinate is zero the fraction on the left before taking the power is one.
Equations (6), (10) and the geometric mean bound then imply
\(1\le e^{1/16}\sqrt{9/128}<1\), impossible.
In particular both coordinates are nonzero.

If \(q'=[u':v']\) is a distinct root, take
\[
               \Delta_\sigma(q,q')=
        \frac{|uv'-u'v|}{\max(|u|,|v|)\max(|u'|,|v'|)}
\]
at the same embedding, and define the analogous quantity at finite places.
At finite primes this is at most one.
The product formula applied to the nonzero determinant gives
\[
              \frac1D\sum_\sigma\log\Delta_\sigma(q,q')
                        \ge -h(q)-h(q').
\]
At infinity expand the determinant as \(u(v'-z_\sigma u')-u'(v-z_\sigma u)\).
Using (11) at the **same** phase for both roots and \(E_\sigma\ge1\) gives
\[
                \Delta_\sigma(q,q')
                  \le 2 E_\sigma(q)E_\sigma(q')\sqrt{x_\sigma}.
\]
If any \(x_\sigma\) is zero this is already impossible.
Otherwise take logarithmic means and use (6) and (10) for both roots to get
\[
                    1\le2e^{1/8}\sqrt{9/128}<1 .
\]
The two strict numerical comparisons follow for instance from \(e^{1/8}\le8/7\).

Thus \(Q\) is a scalar times \((Y-\lambda X)^s\), with \(\lambda=v/u\ne0\).
The ratio of its coefficient at \(XY^{s-1}\) to its coefficient at \(Y^s\) is \(-s\lambda\), so \(\lambda\in K\) in the original field.
The relation states that the \(s\)-th differences of \(\lambda^{-i}b_i\) vanish.
Interpolation as in [v2, (9)–(10)](Yin_C_G0872_v2.md#differences) gives a polynomial \(p\) of degree \(r=s-1\), since a smaller degree would give a shorter relation.
Substitution of \(\lambda Y\) for \(Y\) in the corresponding homogeneous binomial expansion gives exact multiplicity \(d-r\) at \(X+\lambda Y\), proving (4).

<a id="cost"></a>
## Cost of the degree and the remaining phase

If \(r=0\) the identity \(\mathcal H(b)=d h(\lambda)\) follows immediately from (1), the product formula for \(p(0)\) and the pure power.
For \(r>0\) put \(a=\Delta^r p(0)\ne0\) and \(k=\lfloor L/r\rfloor\).
At each embedding apply the \(r\)-th difference with step \(k\) to \(p\) on indices in \([0,L]\) if \(|\sigma\lambda|\le1\), and on \([d-L,d]\) otherwise, starting at the left endpoint of the chosen interval.
The absolute value of this difference is \(k^r|\sigma a|\).
Since \(b_i=\lambda^i p(i)\) we have
\[
 M_\sigma\ge (k/2)^r|\sigma a|\,|\sigma\lambda|^L
                                 \max(1,|\sigma\lambda|)^{d-2L}.
\]
At a finite prime use step one in the same choice of intervals.
All integer coefficients in the difference have modulus at most one there.
Thus
\[
 B_{\mathfrak p}\ge |a|_{\mathfrak p}\,|\lambda|_{\mathfrak p}^L
                                \max(1,|\lambda|_{\mathfrak p})^{d-2L}.
\]
Taking logarithms, the product formula cancels \(a\lambda^L\), proving (5).

For \(\mathcal H(b)=o(d)\), (3) and \(r<d/3\) in the first case give \(r=o(d)\) since \(\lfloor2d/3\rfloor/r\) is bounded away from one.
The second case gives \(r<3A=o(d)\).
Choosing \(L=\lfloor d/2\rfloor\) in (5) now gives the claimed asymptotic cost and the assertion for \(C\log d+O(1)\) by the same increasing-function argument as in [v2](Yin_C_G0872_v2.md#shapes).
For \(r>0\) one may instead take \(L=\lfloor d/4\rfloor\) to retain at least \(d h(\lambda)/2\) in that estimate.

<a id="low"></a>
## The exact gap outside endpoints and pure powers

The elementary forms over \(K\) are the nonzero forms of the following two types.
\[
                 aX^d+bY^d,\qquad a(X+\lambda Y)^d
                       \quad(a,b,\lambda\in K).
\]
For \(d\ge4096\) every nonelementary form has
\[
 e^{\mathcal H(b)}\ \ge\
            \begin{cases}
              d/2,& d\ \text{even},\\[2pt]
              \sqrt{d^2+3}/2,&d\ \text{odd}.
            \end{cases}                                                \tag{12}
\]
Both bounds are attained over number fields.
The equality cases in (12), up to a nonzero scalar, are
\[
                  b_i=\lambda^i(y+i),\quad 0\le i\le d,
 \qquad
 \lambda\ \text{a root of unity},\qquad
 2y+d=\begin{cases}0,&d\ \text{even},\\ \pm\sqrt{-3},&d\ \text{odd}.
                       \end{cases}                                    \tag{13}
\]
Here \(i\) is the integer index.
The formula for odd degree allows a smaller minimum over general fields than over rational coefficients in [v2, (2)](Yin_C_G0872_v2.md#statement).

To prove the bound and necessity suppose \(e^{\mathcal H(b)}\le(d+1)/2\).
Then \(A\le 2\log(d+1)\le d/128\) at \(d\ge4096\), by the inequality at 4096 and monotonicity of \(\log(d+1)/d\).
In (3) the binomial coefficient at \(r>0\) is at least \(\lfloor2d/3\rfloor>(d+1)/2\).
In (4) the case \(r=0\) is elementary.
If \(r\ge2\), (5) with \(L=\lfloor d/2\rfloor\) gives
\[
                e^{\mathcal H(b)}\ge (d/(8r))^r\ge(d/16)^2>(d+1)/2.
\]
Here \(\lfloor L/r\rfloor=\lfloor d/(2r)\rfloor\ge d/(4r)\) for the stated \(L=\lfloor d/2\rfloor\), and the function \(r\log(d/(8r))\) is increasing up to \(3d/128\).
Thus \(r=1\).

After scaling we have \(p(i)=y+i\), so
\[
              W_b=(X+\lambda Y)^{d-1}\big(yX+(y+d)\lambda Y\big).
\]
In each complex embedding we omit \(\sigma\) from \(y,\lambda\) when taking moduli.
Then
\[
 M_\sigma\ge
    |\lambda|\max(1,|\lambda|)^{d-2}
                \max(|y|,|y+d|).
\]
This follows from the exact measure of the two linear factors, including \(y=0\) or \(y+d=0\).
At a finite prime
\[
 B_{\mathfrak p}\ge |\lambda|_{\mathfrak p}
       \max(1,|\lambda|_{\mathfrak p})^{d-2}\max(1,|y|_{\mathfrak p}).
\]
Use the first two entries when \(|\lambda|_{\mathfrak p}\le1\) and the last two otherwise.
In either case the maximum of the two corresponding \(|y+i|_{\mathfrak p}\) is \(\max(1,|y|_{\mathfrak p})\), since the indices differ by one.

Put \(Z=\exp(D^{-1}\sum_{\mathfrak p}\log^+|y|_{\mathfrak p})\) and let \(\mathcal G\) denote the geometric mean over embeddings.
The product formula gives
\[
             e^{\mathcal H(b)}\ge e^{(d-2)h(\lambda)}
                          Z\,\mathcal G\big(\max(|y|,|y+d|)\big).       \tag{14}
\]
At each embedding set \(w=2y+d\).
The larger squared modulus is \((d^2+|w|^2+2d|\Re w|)/4\).
This gives (12) in even degree, with equality requiring \(w=0\), \(Z=1\) and \(h(\lambda)=0\).

For odd \(d\), \(w=\pm1\) gives the strictly larger lower bound \((d+1)/2\).
Otherwise
\[
                     z=(w^2-1)/4=y^2+dy+(d^2-1)/4
\]
is nonzero and the polynomial on the right has integral coefficients.
Thus \(\mathcal G(|z|)\ge Z^{-2}\) by the product formula, and \(\mathcal G(1+|w|^2)\ge4Z^{-2}\).
Convexity of \(t\mapsto\log(d^2-1+e^t)\) gives
\[
  4 Z^2\,\mathcal G\big(\max(|y|,|y+d|)\big)^2
     \ \ge\ Z^2\big(d^2-1+\mathcal G(1+|w|^2)\big)
     \ \ge\ Z^2(d^2-1)+4\ \ge\ d^2+3 .
\]
This proves (12).
Equality in odd degree requires \(h(\lambda)=0\), \(Z=1\), every \(\Re w=0\) and \(1+|w|^2\) constant by strict convexity, necessarily equal to four.
Hence \(w^2=-3\).

In both cases \(\lambda\ne0\) of height zero is torsion by [Kronecker's theorem](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
Conversely in (13) \(y\) is integral over \(\mathbb Z\).
For odd \(d\) it satisfies \(y^2+dy+(d^2+3)/4=0\).
Each finite maximum is one since the first two entries after removing the unit phase differ by one.
At every embedding the exact linear factors have product measure as in (12).
These arrays have a nonzero interior entry and the multiplicity \(d-1\) is exact, proving the equality claim.

<a id="operators"></a>
## Consequences for coefficient multipliers and the remaining degree issue

For \(b_0=1\), the archimedean cost in (1) is the mean log of the optimal multiplicative constants of the maps
\[
           \sum_i p_i X^{d-i}\longmapsto
                           \sum_i (\sigma b_i)p_i X^{d-i}.
\]
This follows from the [multiplier argument of v2](Yin_C_G0872_v2.md#multipliers) using the [de Bruijn–Springer inequality for complex coefficients](../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels).
The test \((X+1)^d\) works at every embedding.
The finite contribution is the log of the norm of the ideal of common denominators divided by \(D\).
Indeed the condition \(t b_i\in\mathcal O_K\) at every \(i\) is \(v_{\mathfrak p}(t)\ge-\min_i v_{\mathfrak p}(b_i)\) at each prime, with the right side nonnegative because \(b_0=1\).
Thus (12) charges both the average loss and all denominators, even when the field varies.

If \(b_d\) is a root of unity and the height is below (12), the multiplier either deletes the interior or has \(b_i=\lambda^i\) with \(\lambda\) a root of unity.
Indeed in the second case \(\lambda^d=b_d\).
Hence on a monic integer unit polynomial the output has measure one in the first case and exactly the original measure in the second.

One can also keep arbitrary endpoints and exclude the endpoint family.
Consider a uniform positive lower bound on positive \(\mathcal H(b)\) for \(d\ge4096\), \([K:\mathbb Q]\le d\), and at least one nonzero interior entry.
This assertion is equivalent to the [unrestricted positive-gap alternative](../tasks/Yin_T_G0002_v1.md#contract).
In fact (12) leaves only pure powers to treat.
For those the height is \(d h(\lambda)\ge [\mathbb Q(\lambda):\mathbb Q]h(\lambda)\), with positive left side forcing positive right side.
Conversely take \(K=\mathbb Q(\alpha)\), \(d=[K:\mathbb Q]\) and \(b_i=\alpha^i\) for a nontorsion algebraic number \(\alpha\ne0\) of degree at least 4096.
Then \(\mathcal H(b)=m(P_\alpha)\) for its primitive integer minimal polynomial.
The degrees below 4096 have a positive gap by [coefficient finiteness at bounded measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
Factoring a nonzero integer polynomial into its content and primitive irreducible factors gives the full implication by additivity, with any content of modulus at least two already contributing \(\log 2\).
This equivalence preserves the entire original number in \(b_1\) and leaves exactly the original difficulty in the pure powers.
Without the field degree restriction the same pure powers for \(d\) fixed and \(\lambda=2^{1/n}\) have positive heights \(d\log 2/n\to0\), by the height of powers.

<a id="origin"></a>
## Sources and scope

This is a deduction by the coordinating researcher for Sheng Yin begun at 2026-12-15T19:31 UTC under [G0001](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace), its [joint contract](../tasks/Yin_T_G0002_v1.md#contract) and the [coefficient questions in S1](../strategies/Yin_S_G0001.md#adaptive-allocation).
The [integral estimate and its selected argument](Yin_C_G0872_v2.md#decision-binomial-threshold) were [reviewed in R1956](../audits/reviews/Yin_R_G1956_v1.md#finding) in the rational setting.
The maximizing phase, the height of the relation, the simultaneous comparison of its roots and the odd-degree minimum above are derived here.
The references on binary forms and complementary minors are for comparison and attribution.
For the determinant formula we use the statement in [Knill, arXiv:1306.0062v3, (1), p. 1](https://arxiv.org/pdf/1306.0062v3#page=1) on an adjoint pair, as in [the plane calculation of C934 v9](Yin_C_G0934_v9.md#plane) and [its attribution](Yin_C_G0934_v9.md#origin).
The other source inputs are used at their recorded statement and applicability scopes.
No small value of (1) for a nonelementary array is inferred from low-dimensional rational data of the [original reciprocal input](Yin_C_G0910_v16.md#observations).
In particular, the denominator test concerns the operator on all inputs and does not exclude cancellation on a single polynomial.

## Assessment history

### Decision number-field-binomial-arrays

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:48 |
| status | proved |
| reason | Simultaneous local concentration bounds the rank. Complementary minors control the minimal relation and the product formula forces one projective root. The exact odd-degree minimum uses the finite cost of the translated coefficient. Pure powers retain the unrestricted difficulty. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C872 v3 statement](#statement) | The field-uniform alternatives (2)–(5), asymptotic loss, [sharp lower bounds and equality](#low) and [multiplier and degree consequences](#operators). |
| argument | [Local estimates](#local) | Empty middle and (3), missing slots, phase choice, binomial mode, product formula and every difference in (6)–(7). |
| argument | [Rank](#rank) | Numerical cutoff, maximal minors, minimal order, homogeneous gcd, (8), extension and apolar comparison. |
| argument | [Relation height](#relation-height) | Ordinary coefficient norms, (9), complementary minors, finite equality, Gram determinant, distances and the bound by \(2A\). |
| argument | [Single root](#single) | Splitting field, (10)–(11), zero coordinates, shared phase, determinant, descent, recurrence sign and exact multiplicity in (4). |
| argument | [Costs](#cost) | Pure powers, both intervals, different steps at finite and infinite places, (5), both choices of \(L\) and all asymptotic conclusions. |
| argument | [Sharp gap](#low) | All hypotheses and estimates for (12)–(14), threshold 4096, parity, equality necessity, converse and attainment. |
| argument | [Operators](#operators) | Optimal constants, denominator ideal, torsion endpoints, equivalence in both directions and failure without the degree constraint. |
| argument | [Scope](#origin) | Source roles, prior scope, determinant locator, full array and single-input qualification. |
| dependency | [Height conventions](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root product, constants, leading term, circle zeros, multiplicativity, degree times height, coefficient finiteness, powers and Kronecker. |
| dependency | [C933 v4 weights](Yin_C_G0933_v4.md#weights) | Product formula, extension, normalized orders, zero coordinates and projective heights only. |
| dependency | [Windows](Yin_C_G0872_v2.md#windows) | Normalized differentiation, reversal, edge coefficients, missing degrees and normalized factors. |
| dependency | [Concentration](Yin_C_G0872_v2.md#concentration) | Coefficient integral, maximizing sign, squared factors and mode before the complex adaptation. |
| dependency | [Differences](Yin_C_G0872_v2.md#differences) | Permutation averages, smoothing, interpolation, stepped differences and binomial expansion in (8)–(10). |
| dependency | [Shapes](Yin_C_G0872_v2.md#shapes) | End distance and increasing-function argument with the v3 constants checked separately. |
| dependency | [Multiplier argument](Yin_C_G0872_v2.md#multipliers) | Kernel test, optimality and universal versus individual denominators. |
| dependency | [Integral selection](Yin_C_G0872_v2.md#decision-binomial-threshold) | Selected arguments, source scope and adoption of R1956. |
| dependency | [R1956](../audits/reviews/Yin_R_G1956_v1.md#finding) | Independent v2 coverage of the integral statements, inequalities and multiplier interfaces used above. |
| dependency | [Pri08](../audits/literature/Pri08/readme.md) | [Printed pp. 255–256](https://math.okstate.edu/people/igor/multineq.pdf#page=1), complex polynomials of degree at most the grade, (1.1), Theorem 1.1 and Corollary 1.2. |
| dependency | [Composition](../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | Unsigned de Bruijn–Springer inequality with general complex kernel. |
| dependency | [Factorization](../literature/pdf/Hun74.pdf#page=188) | III.6.11–14, printed pp. 162–164, content, primitive products, irreducibility and polynomial unique factorization. |
| dependency | [Cauchy–Binet](../literature/references.bib) | [Kni14, arXiv:1306.0062v3, (1), p. 1](https://arxiv.org/pdf/1306.0062#page=1) for the full column size and a conjugated first matrix. |
| support | [C872 v2 statement](Yin_C_G0872_v2.md#statement) | Grade convention, elementary integral families and rational minimum after primitive scaling. |
| support | [Apolar comparison](../literature/references.bib) | [DS22, arXiv:2105.12016v4, (2.1) and Theorem 2.3, p. 4](https://arxiv.org/pdf/2105.12016#page=4), kernel and generator degrees over the complex numbers. |
| support | [Symmetric means](../literature/references.bib) | [Tao23 v1 abstract](https://arxiv.org/abs/2310.05328v1), classical inequality at indices one and \(k\) on a nonnegative list, attribution only. |
| support | [Circle convention](../literature/references.bib) | [DM16, arXiv:1508.05556v1, (1)–(3), p. 1](https://arxiv.org/pdf/1508.05556#page=1), complex normalization, multiplicativity and zero convention. |
| support | [Landau comparison](../audits/literature/MV226/Yin_U001.md#mv226-graeffe-transform) | Inspected integer coefficient bound and proof by the circle integral, attribution only. |
| support | [Rational minors](Yin_C_G0345_v461.md#volume) | Complementary projective coordinates only, without using the lattice limit. |
| support | [Plane calculation](Yin_C_G0934_v9.md#plane) | Location of the two-column minor expansion, comparison only. |
| support | [Plane attribution](Yin_C_G0934_v9.md#origin) | Location of the Knill citation. |
| support | [Observations](Yin_C_G0910_v16.md#observations) | Rational affine maps, combined rank and limits of a deficient projection. |
| support | [Individual decision](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected objective and contract. |
| support | [Joint contract](../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and both alternatives for comparison with the array equivalence. |
| support | [Allocation](../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 UTC full arithmetic observation and individual factor questions, for scope only. |
| review | [R1959](../audits/reviews/Yin_R_G1959_v1.md#finding) | Independent whole-proof review of (1)–(14), both sharp examples and the equivalence. The floor identity checked in R1959 is now explicit at (12), the C934 v9 comparison points to the plane calculation and its attribution, and the coefficient norm inequality names Landau. |

## Current assessment

[Selected decision](#decision-number-field-binomial-arrays)
