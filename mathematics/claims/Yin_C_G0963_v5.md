---
author: Yin
---

# Bounding the order of a nontorsion zero by the number and size of the weights

<a id="origin"></a>
## Removing the scale of the frequencies

On 29 December 2026 UTC I investigated the [zero construction in S49](../strategies/Yin_S_G0049.md#poles) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [progression argument](Yin_C_G0963_v4.md#progression) retains the multiplicity in a degree bound.
I use a minor of a possibly singular matrix to retain the multiplicity in a height bound as well.
A research delegate investigated the faces and poles when the lifted frequencies have distinct directions.
Here a derivative in a direction normal to a face handles parallel frequencies too.
This allows the lift to come from simultaneous approximation with no restriction on the support.

<a id="statement"></a>
## Uniform bounds

Take distinct positive integers \(n_1<\cdots<n_s\), \(s\ge2\), signs \(\epsilon_i\in\{1,-1\}\) and nonzero integer weights \(c_i\).
Write
\[
 J(t)=\sum_{i=1}^s c_i\frac{t^{n_i}-\epsilon_i}{t^{n_i}+\epsilon_i},
 \quad B=\sum_i |c_i|,\quad N=n_s,\quad
 r=\lfloor(s+2)/2\rfloor .
\]
Divide all frequencies by their common greatest divisor before defining \(N\) and \(J\).
This does not change the possible orders at nonzero points of infinite multiplicative order, since powering is onto there and has nonzero derivative.
For any such zero of order \(k\) we have, with absolute implied constants,
\[
 \begin{split}
 k &\ll s^3\log(2B),\\
 \log(2N)&\ll s\log\left(2s+\frac{\log(2B)}{k-r}\right)
                                      \qquad(k>r).                    \tag{1}
 \end{split}
\]
Thus in a sequence with \(k\to\infty\) and \(\log B=o(k)\), the number of frequencies tends to infinity.
If in addition \(k>r\), then the reduced frequencies are all at most \((2s)^{Cs}\) for an absolute \(C\).
The estimate still allows the support to grow fast enough to make the [sufficient condition for gap failure](Yin_C_G0963_v1.md#criterion) possible.

<a id="projection"></a>
## The cost of projecting repeated factors onto one coordinate

Let \(f\in\mathbb Z[X,Y]\) have \(X\)-degree \(l\) and \(Y\)-degree \(m\ge1\).
Take coprime integers \(g,a\), with \(g>0\), for which \(f(t^g,t^a)\ne0\) as a Laurent polynomial.
Let \(P\) run over distinct primitive irreducible integer factors of this specialization with positive leading coefficients, nonzero roots of infinite order and multiplicities \(k_P>b\), for a positive integer \(b\).
A subcollection is allowed.
Assume that at every \((\beta^g,\beta^a)\) for \(P(\beta)=0\), each complex irreducible factor of \(f\) through that point has multiplicity at most \(b\) in \(f\).

Use \(\ell\) for coefficient length, \(m(P)\) for total logarithmic Mahler measure and \(D\) for the difference between the largest and smallest weights \(gi+aj\) of monomials \(X^iY^j\) in \(f\).
Then
\[
 \begin{split}
  \sum_P(k_P-b)\deg P&\le 2ml,\\
  g\sum_P(k_P-b)m(P)&\le
              2m\log\big(2mb(1+D)^b\ell(f)\big).                    \tag{2}
 \end{split}
\]
The two uses of \(m\) are distinguished by the polynomial argument.
In particular the height estimate does not charge the first degree \(l\) separately.

### Making all relevant factors disappear from a greatest common divisor

Assume the collection is nonempty.
Let \(\Delta=gX\partial_X+aY\partial_Y\), and subtract the least monomial weight \(w\) to form \(\Theta=\Delta-w\).
Use an indeterminate \(T\) and put
\[
                 G=\sum_{j=1}^b T^{j-1}\Theta^j f.
\]
Every irreducible complex factor \(Q\) through a specified point satisfies \(Q\nmid\Delta Q\).
Otherwise total degrees force \(\Delta Q=\lambda Q\) for a scalar \(\lambda\), so all its terms have weight \(\lambda\).
Its vanishing at that point would give \(Q(t^g,t^a)=0\) identically.
If \(Q\) occurs \(e\le b\) times in \(f\), then
\[
                \Theta^e f\equiv e!(\Delta Q)^e(f/Q^e)\pmod Q
\]
by the product rule.
Consequently \(G\ne0\) and none of these \(Q\) divides \(G\).
Also for every specified \(x=\beta^g\), at least one of \(f(x,Y)\) and \(G(x,Y)\) is nonzero, by applying this argument to \(X-x\) if needed.

Work over \(K=\mathbb C(T)\).
Take a greatest common divisor of \(f,G\) in \(K(X)[Y]\) in the form \(H\in\mathbb C[X,Y]\), primitive over \(\mathbb C[X]\).
Indeed the positive \(Y\)-degree factors of \(f\) over \(\mathbb C(X)\) can be taken primitive by [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products), and adjoining a transcendental variable preserves irreducibility by the same lemma and degree zero in \(T\).
In particular \(H\) is nonvanishing at the specified points.
Write \(h=\deg_Y H\).

<a id="minor"></a>
### A minor retaining repeated powers even when the determinant vanishes

Over \(K[X]\) take the matrix of
\[
       (A,B')\longmapsto Af+B'G,\qquad
       \deg_Y A,\deg_Y B'<m,
       \qquad\deg_Y(Af+B'G)<2m.
\]
Over \(K(X)\) its kernel consists of multiples of \((G/H,-f/H)\) by polynomials of \(Y\)-degree below \(h\), since \(\deg_Y f=m\) and \(\deg_Y G\le m\).
Thus the rank is \(q=2m-h\), and the image over that field consists of all multiples of \(H\) in the target by dimension.
Write \(I\) for the image over \(K[X]\) and \(I'\) for the intersection of its \(K(X)\)-span with the target over \(K[X]\).
In particular \(HY^j\in I'\) for \(0\le j<q\).

The quotient \(I'/I\) is precisely the part of the cokernel killed elementwise by nonzero polynomials in \(X\), by clearing denominators.
As in the [degree argument](Yin_C_G0963_v4.md#progression), Euclidean operations on rows and columns over \(K[X]\) diagonalize the matrix, with \(q\) nonzero entries \(d_i(X)\) on the diagonal.
Thus the quotient is the sum of the \(K[X]/(d_i)\), on each of which multiplication by \(X\) has characteristic polynomial the monic associate of \(d_i\), as seen in the power basis.
The product of these characteristic polynomials divides every \(q\)-rowed minor of the original matrix.
Indeed this holds on the diagonal and is preserved on undoing the operations by multilinearity.

Evaluate \(X=t^g,\ Y=t^a\) in
\[
                      R=K[t]\big/\left(\prod_P P^{k_P-b}\right).
\]
Here \(t\) is a unit.
The image \(I\) maps to zero since \(\Theta\) becomes \(t\,d/dt-w\) and each application loses at most one copy of any factor.
The induced map \(I'/I\to R\) is onto.
In fact, modulo \(X-x\) for a specified \(x\), the quotient of \(R\) consists of separate evaluations at the roots \(\beta\) with \(\beta^g=x\), since \(t^g-x\) has simple roots.
The values \(\beta^a\) are distinct by coprimality.
They are common roots of \(f(x,Y),G(x,Y)\), at least one of which is nonzero of degree at most \(m\).
Hence \(HY^j\) for \(0\le j<m\le q\) span these values by interpolation.
If there were any nonzero quotient of \(R\) left over, multiplication by \(X\) on it would have an eigenvalue among these \(x\), since the characteristic polynomial on \(R\) splits over \(K\).
This would contradict the surjectivity modulo that \(X-x\).

Consequently every minor of size \(q\) is divisible in \(K[X]\) by
\[
              \prod_P\prod_{\beta:\ P(\beta)=0}
                           (X-\beta^g)^{k_P-b}.                        \tag{3}
\]
This is the characteristic polynomial on \(R\), by using powers of \(t-\beta\) in each local summand.
In particular coincidences of powered roots retain all the copies.
The polynomial (3) is monic rational, so division shows that every coefficient in \(T\) of the minor is divisible by (3) in \(\mathbb Q[X]\).
Choose one nonzero such coefficient of a nonzero minor.
It is integral of degree at most \(2ml\) and length at most
\[
                 (2m)!\big(b(1+D)^b\ell(f)\big)^{2m},
\]
by the determinant expansion and the monomial weights in each \(\Theta^j f\).

The [height normalization](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) gives total measure \(g\,m(P)\) for the primitive integral normalization of \(\prod_{P(\beta)=0}(X-\beta^g)\).
Indeed this is the minimal polynomial of one powered root with repetition equal to the ratio of the two degrees, and the absolute logarithmic height scales by \(g\).
By Gauss's lemma the primitive normalization of (3) divides the chosen coefficient integrally.
The cofactor has nonnegative measure, and the circle formula bounds the measure of the coefficient by its log length.
Together with the degree this proves (2).

<a id="faces"></a>
## Multiplicities on a two-dimensional lift

Take vectors \(w_i=(u_i,v_i)\in\mathbb Z^2\) of rank two and \(g,a\) as in (2), with \(g u_i+a v_i=n_i\).
Write
\[
 M_i=X^{u_i}Y^{v_i},\qquad
 \mathcal J=\sum_i c_i\frac{M_i-\epsilon_i}{M_i+\epsilon_i},
 \qquad F=\mathcal J\prod_i(M_i+\epsilon_i).
\]
Shift \(F\) by a Laurent monomial to obtain \(f\) with both coordinate minima zero.
This polynomial is nonzero, since after specialization the coefficient of \(t^{n_1}\) in \(J\) at zero is \(2c_1/\epsilon_1\).
We have
\[
 \deg_X f\le U=\sum_i|u_i|,\quad
 \deg_Y f\le V=\sum_i|v_i|,\quad
 D\le\sum_i n_i\le sN,\quad \ell(f)\le 2^s B .
\]
I show that \(b=r\) works in (2).

### Excluding lines of exponents

Take any irreducible factor \(Q\) through one of the specified points.
It divides no denominator, since every \(M_i\) takes the value \(\beta^{n_i}\) of infinite order.
If its exponents were collinear, a change of Laurent monomials by a unimodular integer matrix would make it \(X-x\) up to a unit, by factoring a polynomial in one primitive monomial over \(\mathbb C\).
Here and below the notation for the two coordinates can be reused after a change.
At the specified point the new \(X\) is a power of \(\beta\).
If \(x\) were torsion this power would be one with exponent zero, making the specialized \(f\) identically zero.
Thus \(x\) has infinite order.

On \(X=x\) the denominators with \(v_i=0\) are nonzero constants.
Among the remaining denominators, two can have a common root only for parallel vectors, since otherwise a nonzero power of \(x\) would be a sign.
In a parallel group all vectors are distinct positive multiples of one primitive vector, oriented using the positive original \(n_i\).
In its monomial \(Z\), the sum for this group is a nonconstant rational function by the nonzero coefficient at its least positive exponent at zero.
It is finite at zero and infinity, so it has a pole in \(\mathbb C^\times\).
On \(X=x\), the monomial \(Z\) is a constant times a nonzero integral power of \(Y\), hence attains this pole.
Other groups cannot cancel it.
At least one such group exists by rank two.
This contradicts identical vanishing on \(X=x\), and excludes collinearity.

### Differentiating normal to an edge

The convex hull of the exponents of \(Q\) now has two edges with independent primitive inward integral normals \(b_1,b_2\).
For either normal \(b'\), choose monomial coordinates \(Z,T'\) so that the exponent of \(Z\) is the scalar product with \(b'\), by completing this primitive row to a unimodular matrix.
Put \(p_i=b'\cdot w_i\), \(p=\min_{p_i\ne0}|p_i|\) and \(I(b')=\{i:|p_i|=p\}\).
At least one \(p_i\) is nonzero.
Let \(e\) be the multiplicity of \(Q\) in \(f\).

Apply \(Z\partial_Z\) to \(\mathcal J\).
The result has order at least \(e-1\) along \(Q\), by the product rule and the absence of a denominator factor there.
Terms with \(p_i=0\) disappear.
For each negative \(p_i\), invert \(M_i\) and negate \(c_i\), which preserves the summand.
Write the oriented monomials as \(Z^{|p_i|}(T')^{q_i}\) and the weights as \(c_i'\).
After clearing only the remaining squared denominators, the coefficient of the lowest possible \(Z\)-power, namely \(Z^p\), is
\[
                 \sum_{i\in I(b')} 2p\,c_i'\epsilon_i(T')^{q_i}.
\]
It is nonzero since the vectors were distinct even up to sign.
The least \(Z\)-coefficient of \(Q\) contains at least two terms from the edge and hence has a nonzero complex root in \(T'\).
Least coefficients multiply, so this root has multiplicity at least \(e-1\) in the displayed sum.
A nonzero Laurent polynomial with \(j\) terms has order at most \(j-1\) at a nonzero point by applying the first \(j\) powers starting at zero of the Euler operator and using the Vandermonde determinant on the exponents.
Thus \(e\le |I(b')|\).
The intersection of the two sets \(I(b_1),I(b_2)\) has at most two indices, since the two scalar products are prescribed in absolute value, and opposite vectors cannot both occur.
This gives \(2e\le s+2\), as claimed.

Whenever there is a specified zero, \(\deg_Y f\ge1\) by the exclusion of collinear factors.
Consequently (2) gives
\[
 \begin{split}
 \sum_{k_P>r}(k_P-r)\deg P&\le 2UV,\\
 g\sum_{k_P>r}(k_P-r)m(P)&\le
                2V\log\big(2Vr(1+sN)^r2^s B\big).                    \tag{4}
 \end{split}
\]
The denominators introduce no nontorsion factors on specialization.

<a id="approximation"></a>
## Locating two coordinates by simultaneous approximation

Let \(L=\lfloor(N-1)^{1/(s-1)}\rfloor\ge1\).
Partition the unit cube in dimension \(s-1\) into \(L^{s-1}<N\) equal half-open cubes.
Use the fractional parts of the vectors \(j(n_i/N)_{i<s}\) for \(0\le j<N\).
Two in one cube give integers \(0<q<N\) and \(t_i\) with
\[
                   |q n_i-Nt_i|<N/L\qquad(i<s).
\]
Set \(d_0=\gcd(q,N)\), \(g=N/d_0>1\), \(v_s=0\) and \(v_i=(qn_i-Nt_i)/d_0\) for \(i<s\).
Take \(1\le a<g\) inverse to \(q/d_0\) modulo \(g\), and \(u_i=(n_i-a v_i)/g\).
These are integral.
Some \(v_i\ne0\) since the frequencies have greatest common divisor one, and \(w_s=(d_0,0)\), so the vectors have rank two.
In particular
\[
                        1\le V\le sg/L\le sN .
\]

Let \(P\) correspond to the zero in (1), and write \(x=\log(2sN)\).
Its degree is at most \(sN\) by clearing the original denominators.
Use [Voutier's Theorem and Corollary 2](../audits/literature/Vou96/Yin_U001.md#height) for large and bounded degrees respectively, with \(m(P)\ge\log 2\) in degree one.
This gives
\[
                     m(P)^{-1}\ll (x/\log(2+x))^3 .                  \tag{5}
\]
For \(k>r\) put \(A=\log(2B)/(k-r)\).
Then (4) gives
\[
                       L\ll s(A+sx)x^3 .
\]
Since \(N\le 1+(L+1)^{s-1}\), this implies \(x/s\ll\log(2s+A)+\log(1+x/s)\), by bounding the right side for \(L\) by a fixed power of \((2s+A)(1+x/s)\) times an absolute constant.
Absorbing the last logarithm for large \(x/s\) proves the second estimate of (1).

Finally, if \(k\le r+\log(2B)\) the first estimate of (1) already holds.
Otherwise \(A\le1\), so \(x\ll s\log(2s)\) and (5) gives \(m(P)^{-1}\ll s^3\).
The [cost after reducing the frequencies](Yin_C_G0963_v4.md#cost) is \(k\,m(P)\le2\log(3\sqrt2 B)\).
This proves (1).

## Assessment history

### Decision uniform-order

| Field | Value |
| --- | --- |
| date | 2026-12-29T01:13 |
| status | proved |
| reason | The independent review confirms the singular projection argument and the multiplicity estimate with parallel vectors. I clarified the label of the cited Voutier bounds at the same input and the reviewer checked both texts. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Question](#origin) | Removing the dependence on frequency scale. |
| statement | [Orders and frequencies](#statement) | Both uniform estimates in (1), the asymptotic restrictions and the general projection estimate (2). |
| argument | [Projection](#projection) | General hypotheses, weighted derivatives and the primitive common factor. |
| argument | [Minor](#minor) | Saturation, projection to all specified powers and the degree and length of the resulting integral polynomial. |
| argument | [Faces](#faces) | Parallel groups, exclusion of collinear factors, the derivative normal to an edge and the simultaneous estimate (4). |
| argument | [Approximation](#approximation) | Rank two by simultaneous approximation, the bound (5) and absorption for the two regimes of weight size. |
| dependency | [Gauss](../audits/literature/Hun74/readme.md#primitive-products) | Primitive products, divisibility and scalar extension by an indeterminate. |
| dependency | [Height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Power scaling with repetition, integral normalization, positivity and the circle formula. |
| dependency | [Voutier](../audits/literature/Vou96/Yin_U001.md#height) | Theorem for sufficiently large degrees and Corollary 2 for the remaining degrees at least two. |
| dependency | [Cost](Yin_C_G0963_v4.md#cost) | The estimate on total measure times the order after frequency reduction. |
| support | [Earlier interpolation](Yin_C_G0963_v4.md#progression) | Comparison with the nonsingular case and the Euclidean diagonalization argument. |
| support | [Criterion](Yin_C_G0963_v1.md#criterion) | The sufficient construction for failure of the gap. |
| review | [R2540](../audits/reviews/Yin_R_G2540_v1.md#finding) | Isolated independent review including all powers in (3), the two distinct face normals and the degree ranges in (5). |

## Current assessment

[Selected decision](#decision-uniform-order)
