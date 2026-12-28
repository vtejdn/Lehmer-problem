---
author: Yin
---

# Finite places for isometries mixing several classes of roots

<a id="origin"></a>
## Which denominators can survive mixing?

On 28 December 2026 UTC I continued the study of [changes of the root operator in S39](../strategies/Yin_S_G0039.md#returns) in working draft D58 as a research delegate for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and [the common contract](../tasks/Yin_T_G0002_v1.md#contract).
I start from the [normal form of C957 v4](Yin_C_G0957_v4.md#statement) with \(q=2u\), \(a\ne0\), \(0<\mu\le1/10\) and sufficiently large \(d\).
Write
\[
 V_0=T(D|_L)^{-1},\qquad B=DA,\qquad
 Q(z)=\det(I-zUA),\qquad UA=(I+(V_0-I)\Pi)B .
\]
I assume \(Q\) integral throughout the applications.
In particular its constant coefficient is one and its leading coefficient is a unit.
The class factors are \(f_I(z)=\prod_{x\in I}(1-xz)\) of common degree \(n=d/q\).
All constants implicit in estimates below are absolute.

I give a lower bound for denominators of \(V_0\) at a finite place where the largest absolute value among the \(a_I\) exceeds one and occurs once.
It applies also to the mixed case \(ab\ne0\).
For changes of rank one the bound on the denominators of \(V_0\) can be removed in both cases.
For \(b=0\) I also treat some ties at the largest value and permutations with arbitrary nonzero weights.

<a id="value"></a>
## A power cannot be a short rational function

Let \(H\) be any number field and let \(x\ne0\) have degree \(m=[H(x):H]\ge2\).
Use the absolute logarithmic Weil height \(h\) and suppose that \(mh(x)\le 1/10\) and \(x^j\notin H\) for \(j>0\).
Then
\[
 x^m\ne R(x)\qquad
 \left(R\in H(z)^\times,\quad \deg R\le \frac{m}{1000\log(2m)}\right).     \tag{1}
\]
Degree means the larger of the two polynomial degrees after cancelling common factors.
For a scalar monomial \(R=c z^k\) this follows from \(m-k>0\).

For every other \(R=G/F\) take coprime polynomials \(F,G\) and put
\[
 \mathcal H(F,G)=\frac{1}{[H:\mathbb Q]}
 \left(\sum_{\sigma:H\hookrightarrow\mathbb C}
      \int_{\mathbb T}\log\max(|F^\sigma|,|G^\sigma|)\,d\nu
       -\sum_{\mathfrak p}\min_j\operatorname{ord}_{\mathfrak p}(c_j)
                        \log\mathrm N\mathfrak p\right).
\]
Here \(\nu\) is Haar probability measure on the unit circle, both complex embeddings of a conjugate pair count, \(c_j\) ranges over the nonzero coefficients of both polynomials and the orders are integer exponents of prime ideals.
The height \(h(y)\) uses the same local maxima on the pair of constants \(1,y\) over a field containing \(y\).
By [C904 v282 (2)](Yin_C_G0904_v282.md#statement), \(\mathcal H(F,G)\ge \tfrac12\log((1+\sqrt5)/2)\).
With \(s=\deg R\) and \(\ell=\lceil16\log(2m)\rceil\), we have \(2\ell s/m\le 34/1000\).
By [C904 v279 (4)](Yin_C_G0904_v279.md#statement),
\[
 h(R(x))\ge (1-2\ell s/m)\mathcal H(F,G)
             -\frac{\log(2(m-\ell s))+2(m-\ell s-1)h(x)}{2\ell}
         > 0.18 .
\]
This proves (1) since \(h(x^m)\le1/10\).
No bound on the heights of the polynomial coefficients before or after cancellation is needed.

<a id="rank"></a>
## A lower bound for the error in a differential relation

Fix one class, identify its field with \(L\) and write \(f=f_I=\sum f_j z^j\).
Then \(f\) is irreducible over \(L\), has integral coefficients, and \(f_n\) is a unit.
Inversion gives \(J(f)(z)=z^n f(1/z)/f_n\), with \(J\) acting on coefficients.
Put
\[
                         r=\left\lfloor\frac{n}{10000\log(2n)}\right\rfloor .
\]
The following map on triples of polynomials of degree at most \(2r\) over \(L\) is injective.
\[
                 (E,H,C)\longmapsto Ef+Hzf'-C .                       \tag{2}
\]
Indeed if \(H=0\) the assertion follows by degree.
If \(C=0\), coprimality of \(f,zf'\) gives \(f\mid H\), again forcing \(H=0\).
In the remaining case take a root \(x\) of \(f\).
It has degree \(n\) over \(L\), so \(C(x)H(x)\ne0\).
Writing \(J\) also for inversion in \(L(x)\), apply it to \(H(x)xf'(x)=C(x)\) and differentiate the reciprocal identity to obtain
\[
             x^n=-\frac{C(x)J(H)(x^{-1})}{f_n H(x)J(C)(x^{-1})}.
\]
After clearing negative powers the rational function has degree at most \(4r\).
Since \(x\) is a reciprocal conjugate of \(\alpha\), we have \(nh(x)=\mu/q\) and each \(x^j\) for \(j>0\) has absolute degree \(d>q\).
This contradicts (1).

At a finite place use the absolute value on \(\overline{\mathbb Q}_p\) normalized by \(|p|_p=p^{-1}\), and write \(\|\cdot\|_p\) for the largest coefficient absolute value, also on tuples.
For every embedding of \(L\) there and every triple of polynomials of degrees at most \(r\) over a finite extension of \(\mathbb Q_p\) containing its image, one has
\[
       \|Ef+Hzf'-C\|_p
           \ge \exp(-O(q\sqrt d\log(3d)))\,\|(E,H,C)\|_p .              \tag{3}
\]
To see this take a nonzero maximal minor \(\Delta\) of (2) using all \(M=3(2r+1)\) columns in monomial bases.
It is an algebraic integer and by [C957 v4 (3)](Yin_C_G0957_v4.md#estimates) we have
\[
            -\log|\Delta|_p\le \log|N_{L/\mathbb Q}\Delta|
                      \ll qM\sqrt d\log(3d).
\]
The first inequality uses the integrality of all other local images.
For a nonzero triple normalize its largest coefficient to one and call its error norm \(\varepsilon\).
Its multiples by \(1,z,\ldots,z^r\) reduce to independent triples over the residue field, since the reduced triple has a nonzero polynomial component.
Extend them to an integral basis of the local free module of rank \(M\) by lifting a completion over the residue field.
Right multiplication of the chosen square submatrix by this basis preserves the determinant norm and makes its first \(r+1\) columns bounded by \(\varepsilon\), with all other columns integral.
Thus \(|\Delta|_p\le\varepsilon^{r+1}\), proving (3).
In particular no degree of the auxiliary local extension enters the loss.

<a id="separation"></a>
## A unique largest class for a multiplier

Suppose first \(b=0\).
Identify all classes in one finite extension of \(\mathbb Q_p\).
For a nonempty set \(S\) of classes take a square matrix \(V_S\) on their coordinates.
Assume the polynomial
\[
  Q_S=\left(\prod_{i\in S}G_i\right)
           \det(I+(V_S-I)\operatorname{diag}(X_i)_{i\in S}),\qquad
  G_i=f_i(a_i z),\qquad X_i=\frac{zG_i'}{nG_i}                         \tag{4}
\]
has integral coefficients at this place.
This holds for the full \(V_0\) by [C957 v4 (5)](Yin_C_G0957_v4.md#denominators).
It holds also for any diagonal block in a block triangular form obtained by a permutation of the class coordinates.
Indeed each polynomial factor has constant term one and its reciprocal roots are algebraic integers by integrality of \(Q\).

Index the largest class in \(S\) by \(1\) and suppose that
\[
        \lambda=\log\frac{|a_1|_p}{\max(\{1\}\cup\{|a_i|_p:i\in S,\ i\ne1\})}
                   >0 .
\]
Then
\[
       \max_{R\subseteq S}\log^+|\det V_S[R,R]|_p
          \ \ge\ (r+1)\lambda-O(q\sqrt d\log(3d))
          \ \gg\ \frac{n\lambda}{\log(2n)} .                            \tag{5}
\]
Here and below use \(\log^+0=0\).
The second estimate holds because \(\lambda\ge(\log p)/q^2\) by the ramification indices of the two images of \(L\) and \(q\ll(\log(3d))^{212}\).

Write \(A_i=G_i-zG_i'/n\) and \(B_i=zG_i'/n\).
The determinant in (4) after absorbing the product has columns \(A_i e_i+B_i V_S e_i\).
Expand using the principal minors and set \(z=w/a_1\).
Collecting the two possible columns at \(1\) gives
\[
              E(w) f_1(w)+H(w)w f_1'(w)=C(w)=Q_S(w/a_1),\qquad E(0)=1 .
\]
If \(D_p\) denotes the left hand side of (5), the coefficients at degree \(k\) of \(E,H,C\) are bounded in absolute value at \(p\) by
\[
                    \exp(D_p+q\log |n|_p^{-1}-k\lambda).
\]
In fact each other class contributes a factor \((a_i/a_1)^j\) in degree \(j\) and each column costs at most one division by \(n\).
For \(C\) use the local integrality assumption directly.
Truncating all three series after degree \(r\) leaves a triple of norm at least one with error at most \(\exp(D_p+q\log |n|_p^{-1}-(r+1)\lambda)\), since \(f_1,wf_1'\) are integral.
Now (3) and \(|n|_p^{-1}\le n\) give (5).

<a id="mixed"></a>
## A unique largest class for a mixed main term

Suppose \(ab\ne0\) and define \(\lambda>0\) as in (5) with all classes included.
By [the alternatives of C957 v4](Yin_C_G0957_v4.md#alternatives), \(aJ(a)-bJ(b)=1\).
Use a diagonal similarity \(S^{-1}DS\) constant on the coordinates in each class to arrange
\[
              |b_i|_p,\ |b_{Ji}|_p\le \max(1,|a_i|_p,|a_{Ji}|_p)
\]
for the transformed off-diagonal entries, denoted again by \(b_i,b_{Ji}\).
This is possible independently on each pair because \(b_i b_{Ji}=a_i a_{Ji}-1\).
The similarity commutes with \(\Pi,A\).
Write \(V=S^{-1}V_0S\) in class coordinates, and let \(D_p=q\log^+\max_{i,j}|V_{ij}|_p\).
For every such similarity one has
\[
                 D_p\ge \frac{r+1}{2}\lambda
                            -O(q\lambda+q\sqrt d\log(3d))
                     \gg \frac{n\lambda}{\log(2n)} .                   \tag{6}
\]
In particular a similarity with all entries of \(V\) of absolute value at most \(\exp(d^{9/10})\) precludes this place for sufficiently large \(d\).
The same entry bound on \(V_S\) suffices in (5).
The distinction is that the mixed case requires control in coordinates balancing the two off-diagonal entries of each pair.

Continue to write \(B\) for the conjugated \(DA\).
Factoring \(I-zB\) and interchanging rectangular factors gives
\[
           Q(z)=\det(I-zB)\det(V+(I-V)R(z)),\qquad
           R(z)=\Pi(I-zB)^{-1}|_L .
\]
The space \(L\) here is extended to the local field and consists of vectors constant on each class.
The matrix \(R\) is block diagonal, with each block the average of \(n\) inverses of two-by-two matrices.
Set
\[
 \eta=a_{J1}/a_1,\quad \rho=a_1^{-2},\quad
 \beta=b_1/a_1,\quad\gamma=b_{J1}/a_1,\qquad
 z=w C(w)/a_1 ,
\]
where the formal series \(C\) is determined recursively by
\[
                   C(1+\eta w^2)=1+\rho w^2 C^2 .
\]
It has constant term one.
Here \(\max(|\eta|_p,|\rho|_p)\le e^{-\lambda}\), \(|\beta|_p,|\gamma|_p\le1\) and \(\beta\gamma=\eta-\rho\).
For series use the weighted bound \(\|g\|_*=\sup_k |[w^k]g|_p e^{k\lambda/2}\), taking a maximum over entries for matrices.
It is submultiplicative by the ultrametric inequality, even without convergence on the boundary.
The recursion gives \(\|C\|_*,\|C^{-1}\|_*\le1\).
For every pair of classes except \(1,J1\), the entries of \(zB\) have bound at most one and zero constant term by the balancing condition.
Thus the determinants of their factors of \(I-zB\) and their formal inverses have bound at most one before averaging.

On the pair \(x,x^{-1}\) with \(x\) in class \(1\) the determinant of \(I-zB\) is
\[
            1-wC(x+\eta/x)+\rho w^2 C^2
                         =C(1-wx)(1-\eta w/x).
\]
Consequently \(\det(I-zB)=f_1(w)D_*(w)\) with \(\|D_*\|_*\le1\).
The inverse on this pair is
\[
  \frac{N_x}{C(1-wx)(1-\eta w/x)},\qquad
  N_x=\begin{pmatrix}1-\eta wC/x&\beta wC/x\\
                      \gamma wCx&1-wCx\end{pmatrix}.
\]
It is the sum of \(P(w)/(1-wx)\) and a matrix of bound at most \(e^\lambda\), where
\[
                P(w)=\frac{N_{1/w}}{C(1-\eta w^2)} .
\]
Indeed \(N_{1/w}\) has bound at most \(e^\lambda\), and \((N_x-N_{1/w})/(1-wx)\) has bound at most \(e^{\lambda/2}\) since \(|x|_p=1\).
The remaining difference of the two factors \((1-\eta w/x)^{-1}\) and \((1-\eta w^2)^{-1}\), divided by \(1-wx\), has numerator \(\eta w/x\) over their common denominator, of bound at most one.
Also \(\det P=0\) by the factorization of the determinant at \(x=1/w\).

Extend \(P\) by zero to the other classes.
Averaging gives
\[
       R=R_*+P\left(1-\frac{w f_1'}{n f_1}\right),\qquad
       \|R_*\|_*\le |n|_p^{-1}e^\lambda .
\]
Since \(P\) has rank one over the field of formal Laurent series, the second determinant in the formula for \(Q\) is affine in the scalar \(w f_1'/(n f_1)\).
Expanding the constant and linear terms by columns and absorbing \(D_*\) gives
\[
         Q(wC/a_1)=E(w) f_1(w)+H(w) w f_1'(w),\qquad E(0)=1 ,
\]
where
\[
         \max(\|E\|_*,\|H\|_*)\le
                \exp(D_p+q\lambda+(q+1)\log |n|_p^{-1}).
\]
The left side of the identity has bound at most one because \(Q\) is integral and \(\|wC/a_1\|_*\le1\).
Truncation after degree \(r\) and (3) now give (6).

<a id="rank-one"></a>
## A change of rank one with unrestricted denominators

Return to (4) and suppose \(\operatorname{rank}(V_S-I)\le1\).
Then no class can be uniquely largest with \(\lambda>0\), without any bound on the entries of \(V_S\).

Indeed if such a class exists, put \(z=w/a_1\) and \(s=e^{\lambda/2}>1\).
Use the norm \(\|\sum c_jw^j\|_s=\max_j|c_j|_p s^j\) for Laurent series whose weighted coefficients tend to zero in both directions.
For a rational function \(g\) with no poles at this radius use its Laurent expansion there.
Each linear factor of each \(G_i\) is invertible in this ring by a geometric series.
Since the first polynomial has norm \(s^n\) and all others have norm one with their constant term dominant, we have
\[
        \left\|\frac{Q_S}{\prod_{i\in S}G_i}\right\|_s\le s^{-n}.
\]
The ratio equals \(1+\sum_{i\in S}c_i X_i\), with \(c_i=(V_S-I)_{ii}\).
At this radius each \(X_i\) for \(i\ne1\) has only strictly positive powers, while \(X_1-1\) has only strictly negative powers.
Hence \(|1+c_1|_p\le s^{-n}\), giving \(|c_1|_p=1\), and \(\|X_1-1\|_s\le s^{-n}\).
Multiplication by \(f_1(w)\) gives
\[
                      |(1-j/n) [w^j]f_1(w)|_p\le s^{-j}.              \tag{7}
\]
Every nonzero coefficient \(f_j\) of each class satisfies
\[
                    -\log|f_j|_p\ll q\sqrt d\log(3d)                  \tag{8}
\]
by its norm and [the class bound](Yin_C_G0957_v4.md#estimates).
As \(|1-j/n|_p\ge1/n\) for \(0\le j<n\), (7) and (8) force all coefficients with \(n/2\le j<n\) to vanish.
The reciprocal identity forces the remaining intermediate coefficients to vanish too.
A binomial is impossible because two distinct conjugates of \(\alpha\) would then have torsion quotient.

<a id="mixed-one"></a>
## A mixed main term with a change of rank one

Under the hypotheses of (6), if \(\operatorname{rank}(V_0-I)=1\) then \(\lambda>0\) is impossible even with arbitrary denominators.
Use the notation of [the mixed case](#mixed) and set \(s=e^{\lambda/4}\).
Every series of finite weighted bound \(\|\cdot\|_*\) converges in the Laurent norm of radius \(s\).
The factors of \(\det(I-zB)\) other than \(f_1\) have constant term one and weighted bound at most one, so their inverses have norm one at \(s\).
As \(Q\) is integral and \(\|z\|_s<1\), we have
\[
  \left\|\frac{Q}{\det(I-zB)}\right\|_s\le s^{-n}.
\]
For \(N=V-I\) of rank one, the second determinant reduces to
\[
  \frac{Q}{\det(I-zB)}=K-hY,\qquad
  K=1+\operatorname{tr}(N(I-R_*)),\quad h=\operatorname{tr}(NP),\quad
  Y=1-\frac{w f_1'}{n f_1}.
\]
Here \(K,h\) have no negative powers and \(K(0)=1+h(0)\) by \(R(0)=I\).
The series of \(Y\) has only strictly negative powers, with coefficients bounded by \(|n|_p^{-1}\) by geometric expansion over the roots.

The crucial bound on \(h\) uses only its first five coefficients.
Indeed
\[
 C-1=(\rho-\eta)w^2 C_*,\qquad C_*=(1-w^2(\rho(C+1)-\eta))^{-1},
 \qquad \|C_*\|_*\le1 .
\]
Since \(C^{-1}=1+\eta w^2-\rho w^2C\), the displayed formula for \(P\) gives
\[
                 (1-\eta w^2)h=A_0+A_2 w^2+A_4 w^4 C_*
\]
for three scalars.
With \(M=\max_{j=0,2,4}|[w^j]h|_p\), all three scalars have norm at most \(M\).
It follows by expanding the denominator that
\[
                   |[w^j]h|_p\le M e^{-\max(0,j-4)\lambda/2}.
\]
Write \(hY=L_++L_-\) for its nonnegative and strictly negative powers at radius \(s\).
Projection of \(K-hY\) gives \(\|L_-\|_s\le s^{-n}\), and convolution gives
\[
               |[w^j] L_+|_p\le |n|_p^{-1}M
                                  e^{-\max(0,j-3)\lambda/2}
                      \qquad(j\ge0).
\]
The constant term of \(K-hY\) has absolute value less than one.
Since it equals \(1+h(0)-L_+(0)\), this forces \(M\ge |n|_p\).

Multiplication by \(f_1\) gives
\[
              (h-L_+) f_1-(h/n)w f_1'= f_1 L_- .
\]
The right hand side is a polynomial of degree less than \(n\), since the left has no negative powers and \(L_-\) has only negative ones.
Its norm at \(s\) is at most one.
Truncate the triple of coefficients \(h-L_+,-h/n,f_1 L_-\) after degree \(r\).
The triple has norm at least \(M/|n|_p\ge1\).
Relative to this norm the error is bounded by the maximum of \(e^{-(r-3)\lambda/2}\) and \(s^{-(r+1)}\).
This contradicts (3).

<a id="ties"></a>
## Classes tied at the largest value

Suppose \(b=0\) in the full determinant (4).
Let \(D_0\) be the entire set of classes attaining the largest \(|a_i|_p>1\), including class \(1\), and define
\[
           \lambda=\log\frac{|a_1|_p}
                     {\max(\{1\}\cup\{|a_i|_p:i\notin D_0\})}>0 .
\]
Assume the ratios \(a_i/a_1\) for \(i\in D_0\) are roots of unity.
This includes the case where a single embedding of \(\mathbb Q(a)\) gives the largest value, regardless of its number of extensions to \(L\).

Assume further that every principal minor of \(V_0-I\) using at least two indices from \(D_0\) vanishes.
It suffices that the rows indexed by \(D_0\), or the columns indexed by \(D_0\), of \(V_0-I\) span a space of dimension at most one.
Under these hypotheses
\[
      \max_{R}\log^+|\det V_0[R,R]|_p
               \ge(r+1)\lambda-O(q^3\sqrt d\log(3d))
               \gg\frac{n\lambda}{\log(2n)} .                          \tag{9}
\]
If \(\operatorname{rank}(V_0-I)\le1\) then such a set \(D_0\) is impossible regardless of the size of the minors.

Choose \(e>0\) with \(a_i^e=a_1^e\) for every \(i\in D_0\).
Identify \(L\) with the field at class \(1\), and write \(H_0=\mathbb Q(a^e)\).
The classes in \(D_0\) correspond exactly to the embeddings \(\sigma_i\) of \(L\) over \(H_0\), so \(t=|D_0|=[L:H_0]\).
Choose an \(H_0\)-basis \(v_1,\ldots,v_t\) of \(L\) from the products of at most \(t-1\) coefficients of \(f_1\), allowing the empty product.
Indeed the coefficients separate these embeddings since the class polynomials have disjoint roots.
The products span \(L\) because the algebra generated by the coefficients is \(L\), and the span of products of length at most \(k\) must grow in dimension at each step until that algebra is reached.
All these basis elements are integral with logarithmic absolute values at infinity bounded above by \(O(t\sqrt d\log(3d))\).

In the variable \(z\) put
\[
 F^\circ=\prod_{i\in D_0}G_i,\qquad
 W_l^\circ=\sum_{i\in D_0}\sigma_i(v_l)\,zG_i'
                                      \prod_{j\in D_0\setminus\{i\}}G_j .
\]
These are polynomials over \(H_0\) by invariance under the automorphisms fixing \(H_0\).
Write \(F(w)=F^\circ(w/a_1)\) and \(W_l(w)=W_l^\circ(w/a_1)\).
These scaled polynomials have integral coefficients in \(L\), since each \(a_i/a_1\) in the products is torsion.
Each coefficient at every archimedean embedding is bounded in absolute value by \(\exp(O(t\sqrt d\log(3d)))\) by multiplication of the class polynomials and the basis bound.

The map
\[
       (E,H_1,\ldots,H_t,C)\longmapsto
                       EF+\sum_l H_l W_l-C                            \tag{10}
\]
on polynomials of degrees at most \(2r\) is injective over \(L\).
Indeed reversing the scaling preserves rank, and the unscaled matrix over \(H_0\) has the same rank over \(L\).
Test the unscaled kernel over \(H_0\) at \(y=1/(a\alpha)\) to obtain
\[
               H(y)y (F^\circ)'(y)= C(y),\qquad H=\sum_l v_l H_l .
\]
The root \(y\) is simple because a coincidence between two transformed roots would make their original ratio torsion.
Also \(y\) has degree \(n\) over \(L\).
If \(C=0\), this forces \(H=0\), then every \(H_l=0\) by the basis property and finally \(E=0\).
If \(C\ne0\), use \(J(y)=y^{-1}\), \(J(H_0)=H_0\) and
\[
                 J(F^\circ)(z)=z^{tn}F^\circ(1/z)/F^\circ_{tn},
                 \qquad F^\circ_{tn}=[z^{tn}]F^\circ .
\]
The last formula follows by taking the norm of \(1-a\alpha z\) to \(H_0\).
As for (2) we obtain \(y^{tn}=-C(y)J(H)(y^{-1})/(F^\circ_{tn}H(y)J(C)(y^{-1}))\).
Hence \(x^{tn}\) for \(x=\alpha^{-1}\) equals a rational function of \(x\) over \(L\) of degree at most \(4r\).
The proof of (1) with \(m=n\) still applies to the exponent \(tn\), since \(tn\ge n\), \(h(x^{tn})=t\mu/q\le1/10\) and no positive power of \(x\) lies in \(L\).

Now apply the minor argument of (3) to (10) with \((t+2)(2r+1)\) columns.
The determinant norm estimate acquires a factor \(O(t^2)\) from the number of columns and the coefficient bound.
For degree at most \(r\) we obtain the lower bound of (3) on the error relative to the input tuple with loss \(O(qt^2\sqrt d\log(3d))\) in the exponent.

To apply this estimate expand the determinant of (4) in principal minors of \(V_0-I\), whose norms are at most the maximum of the principal minor norms of \(V_0\), including the empty minor.
By hypothesis at most one factor \(X_i\) with \(i\in D_0\) occurs in each nonzero term.
After multiplication by \(\prod G_i\) and the change \(z=w/a_1\) the identity has the form
\[
           EF+\sum_{i\in D_0} U_i Z_i=C,\qquad
           Z_i(w)=\left(z G_i'\prod_{j\in D_0\setminus\{i\}}G_j
                    \right)_{z=w/a_1},
           \quad C=Q(w/a_1),\quad E(0)=1 .
\]
The coefficients of \(E,U_i,C\) have exactly the bounds used in (5), now with the left hand side of (9) in place of \(D_p\).
Truncate these polynomials after degree \(r\), then express the truncated \(U_i\) in the invertible matrix \((\sigma_i(v_l))_{i,l}\) to rewrite their sum against \(Z_i\) as \(\sum H_l W_l\).
The error estimate is taken before the change of basis and the tuple still has norm at least one from \(E(0)\).
This proves (9).

If \(\operatorname{rank}(V_0-I)\le1\), use the Laurent series argument of (7) at \(s=e^{\lambda/2}\).
With \(c_i=(V_0-I)_{ii}\) it gives
\[
       \left|1+\sum_{i\in D_0}c_i\right|_p\le s^{-tn},
       \qquad
       \left\|\sum_{i\in D_0}c_i(X_i-1)\right\|_s\le s^{-tn}.
\]
Thus \(\left|\sum_{i\in D_0}c_i\right|_p=1\).
Multiplying the series by \(F\) gives a polynomial
\[
              C=-\left(\sum_{i\in D_0}c_i\right)F
                              +\sum_{i\in D_0}(c_i/n)Z_i
                         \qquad\text{with}\quad \|C\|_s\le1 .
\]
Express the constant vector \((c_i/n)\) in the same basis as before.
Truncating only \(C\) after degree \(r\) now gives an error at most \(s^{-(r+1)}\) while the coefficient of \(F\) has norm one.
This contradicts the estimate for (10).

<a id="cycles"></a>
## Permutations with arbitrary weights

Suppose \(b=0\) and \(V_0\) has a single nonzero entry in each row and column.
These entries may have arbitrary finite denominators.
Let \(j_0\) be the least positive index of a nonzero coefficient of a class polynomial \(f_i\), the same for all classes by conjugacy.
For any prime \(p\) and any cycle \(S\) of this permutation containing some \(|a_i|_p>1\), we have the following restrictions.

* The product of \(|a_i|_p\) over the cycle equals one, and both the largest and the smallest values occur at least twice.
* The spread satisfies
  \[
                \left(\frac{\max_{i\in S}|a_i|_p}
                                 {\min_{i\in S}|a_i|_p}\right)^{j_0}
                              < |n|_p^{-1}.                           \tag{11}
  \]
  In particular \(p\mid n\).
  If \(p\) is unramified in \(\mathbb Q(a)\), then \(p^{2j_0+1}\mid n\).

In particular cycles of length at most three throughout imply that \(a\) is torsion.
For arbitrary cycle lengths the same conclusion holds, for example, if \(n\) is cube-free and coprime to the discriminant of \(\mathbb Q(a)\).
Indeed if \(a\) is integral everywhere, its conjugates have absolute value one at infinity, so its powers have bounded minimal polynomial coefficients and it is torsion.
In either case [C957 v4 (4)](Yin_C_G0957_v4.md#torsion) then applies for sufficiently small \(\mu\).

For the proof put \(c=\det V_0[S,S]\).
The corresponding factor of (4) is
\[
                      Q_S=\prod_{i\in S} A_i+c\prod_{i\in S} B_i .
\]
This polynomial has constant term one, all coefficients algebraic integers and leading coefficient a unit, since the product of the leading coefficients of these integral factors is a unit.
Choose real radii \(s<1\) arbitrarily close to one, avoiding ties between monomials in the norms of any of the polynomials \(A_i,B_i,G_i\).
For an index with \(|a_i|_p>1\), take a nonzero coefficient of \(f_i\) in some degree \(j\) with \(n/2\le j<n\).
Such a coefficient exists by the reciprocal and binomial argument after (8).
Then \(\|A_i\|_s>1\) by (8), \(|1-j/n|_p\ge 1/n\) and \(\log|a_i|_p\ge(\log p)/q\).
All other \(A_i\) have norm at least one.
Thus \(\|\prod A_i\|_s>1\) and \(\|Q_S\|_s=1\).
The two products must have equal norms and the same dominant degree, meaning the unique degree attaining the norm.

For each \(i\), the dominant degree of \(G_i=A_i+B_i\) is \(0\) or \(n\) according as \(s|a_i|_p<1\) or \(s|a_i|_p>1\).
In the first case \(A_i\) alone has the constant coefficient and in the second \(B_i\) alone has the top coefficient.
If both norms are at most \(\|G_i\|_s\), the dominant degree of \(B_i\) is therefore strictly larger than that of \(A_i\).
Otherwise their dominant degrees must agree and their norms must be equal and strictly larger than \(\|G_i\|_s\).
Dominant degrees add in a product.
Equality of the two totals thus forces the latter case for every \(i\), and \(|c|_p=1\).

The leading coefficient of \(Q_S\) has absolute value \(|c|_p\prod_{i\in S}|a_i|_p^n=1\), giving the asserted product.
The largest value cannot occur once by (5), since the only nonzero principal minors on the cycle are \(1,c\).
There is a value below one by the product.
Reverse the polynomial and divide by its original leading coefficient.
Reversing each \(G_i\) with this normalization replaces its roots in the product representation by their inverses and replaces \(a_i\) by \(a_i^{-1}\).
The normalized reversals of \(A_i,B_i\) with the same divisor as \(G_i\) exchange their roles, so the new cycle formula has coefficient \(c^{-1}\).
Its coefficients are integral and \(|c^{-1}|_p=1\).
Applying (5) again excludes a unique minimum.

Write \(M=\max_{i\in S}|a_i|_p>1\) and \(m=\min_{i\in S}|a_i|_p<1\).
For an index attaining \(M\), the inequality \(\|A_i\|_s>\|G_i\|_s=(sM)^n\) near one forces \(\|A_i\|_{1/M}>1\), since every nonconstant term of \(A_i\) has degree less than \(n\).
Consequently one can take a generic \(s<1/M\) with \(\|\prod A_i\|_s>1\).
The same comparison of dominant degrees at this new radius forces \(\|B_i\|_s>\|G_i\|_s=1\) for every \(i\).
At an index attaining \(m\) we have \(\|B_i\|_s\le |n|_p^{-1}(sm)^{j_0}\), proving (11).
For an unramified prime the two extreme absolute values are integral powers of \(p\) on opposite sides of one.
This proves the divisibility assertion.

<a id="limits"></a>
## What remains open

For \(b=0\) the denominator bounds apply only when \(a\) is nonintegral.
For \(ab\ne0\) the strict archimedean inequalities \(|a_i|<1\) force a denominator because \(a\ne0\).
A denominator need not produce a unique largest class, even in the multiplier case.
For example if \(a\) lies in a proper subfield of \(L\), each value repeats on every extension of an embedding of that subfield.
The argument of (9) addresses this repetition under a restriction on the principal minors involving the largest classes.
Also the isometry condition by itself gives no finite denominator bound in (5) or (6).
The argument by truncation requires either control of these denominators or a way of retaining information after cancellation between several classes.

## Assessment history

### Decision local-mixing

| Field | Value |
| --- | --- |
| date | 2026-12-28T07:47 |
| status | proved |
| reason | I accept the bounds and the stated exclusions with the hypotheses on class sizes, ranks, local maxima and cycle structure retained. The argument leaves unrestricted ties and mixing open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Scope](#origin) | Normal form with nonzero multiplier term, integral output and the indicated shrinking or bounded measure assumptions. Restrictions on multiple maxima and arbitrary mixing retained. |
| argument | [Low degree functions](#value) | Height comparison over a number field for (1). |
| argument | [Differential identity](#rank) | Injectivity of the coefficient map and the uniform local error bound. |
| argument | [Single maximum](#separation) | Local determinant on a subset of classes in the absence of the mixed term. |
| argument | [Mixed pair](#mixed) | Bound after any balancing similarity satisfying the stated conditions. |
| argument | [Rank one](#rank-one) | Laurent coefficient argument at a separated radius for a multiplier. |
| argument | [Mixed rank one](#mixed-one) | Corresponding exclusion for a mixed main term. |
| argument | [Ties](#ties) | Estimate for the indicated sets at maximal modulus, including the arithmetic restriction on cancellation. |
| argument | [Weighted cycles](#cycles) | Restrictions on the extreme degrees and prime divisors for a weighted permutation. |
| support | [Limits](#limits) | Restrictions on multiple maxima and arbitrary mixing retained. |
| dependency | [C957 v4](Yin_C_G0957_v4.md#statement) | Normal form, fields, projection and quantitative assumptions. |
| dependency | [C957 v4](Yin_C_G0957_v4.md#estimates) | Class coefficient bound (3). |
| dependency | [C957 v4](Yin_C_G0957_v4.md#denominators) | Reciprocal class identity and full determinant formula. |
| dependency | [C957 v4](Yin_C_G0957_v4.md#alternatives) | Paired determinant and sizes in the mixed case. |
| dependency | [C957 v4](Yin_C_G0957_v4.md#torsion) | Consequence of torsion for a shrinking sequence. |
| dependency | [C904 v279](Yin_C_G0904_v279.md#statement) | Independent powers in the height comparison. |
| dependency | [C904 v282](Yin_C_G0904_v282.md#statement) | Uniform lower bound outside scalar Laurent monomials. |
| review | [R2453](../audits/reviews/Yin_R_G2453_v1.md#finding) | Isolated independent review of (1) through (11), the local applications, direct inputs and their source conventions. |

## Current assessment

[Selected decision](#decision-local-mixing)
