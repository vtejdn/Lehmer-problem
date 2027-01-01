---
author: Yin
---

# A gap for fixed points of a rational function of a low degree inner polynomial

<a id="origin"></a>
## Allowing an entire denominator

I developed this argument on 1 January 2027 UTC for Sheng Yin in the [rational outer function test](../strategies/Yin_S_G0083.md#inverse) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
For a polynomial outer function with denominator one, [C1019 v1](Yin_C_G1019_v1.md#statement) uses the critical values of the outer polynomial.
When both numerator and denominator vary, I use the first two blocks of coefficients at infinity.
In the degree class one above a multiple of the inner degree there is an extra linear polynomial, with an initially unrestricted integer root.
Reciprocity will force a relation between its third coefficient after taking a fractional power and a coefficient near twice the inner degree.
After identifying the inner polynomial I use the [three rotations of C1019 v4](Yin_C_G1019_v4.md#rotation).

<a id="statement"></a>
## Rigidity of the inner polynomial

Put \(x=z+z^{-1}\), \(Q^\sharp(z)=z^{\deg Q}Q(x)\) for \(Q\ne0\), and define \(C_0=2,C_1=X,C_{j+1}=XC_j-C_{j-1}\).
Thus \(C_j(x)=z^j+z^{-j}\), and \(C_j\) is monic integral for \(j\ge1\).
Use the [total logarithmic measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) with probability arclength \(\nu\),
\[
 m(P)=\int\log|P|\,d\nu=\log|c|+\sum_i\log\max(1,|\alpha_i|),
                 \qquad P=c\prod_i(z-\alpha_i)\ne0,
\]
by the [one variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [centered Jensen including the circle](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
Logarithms are natural and the roots count with multiplicities.

There are absolute \(K>0,\epsilon>0\) with the following properties.
Suppose \(Q\in\mathbb Z[X]\) is monic of degree \(N\ge1\) and
\[
    Q(X)=A(U(X))+X B(U(X)),\qquad
    U\in\mathbb Z[X]\ \text{monic of degree }n\ge3,\qquad
    A,B\in\mathbb C[Y].
                                                                    \tag{1}
\]
Put \(s=\max(\deg A,\deg B)\), with degree \(-\infty\) for the zero polynomial.
Then \(N=sn+e\) for \(e=0\) or \(1\), and \(A,B\) have integer coefficients.
Indeed the leading degrees of the \(U^j,XU^j\) are distinct, and one can subtract the corresponding monic terms successively.
Write \(P=Q^\sharp,\ D=2N\) and let \(l\) be the largest multiplicity of a root of \(P\).
If
\[
            m(P)\le 1/100,\qquad s\ge K\sqrt{l D\log D},
                                                                    \tag{2}
\]
then
\[
                           \boxed{U=C_n+b,\qquad b\in\mathbb Z.}    \tag{3}
\]
There are no size bounds on the coefficients in (1).

If \(B\ne0\) and \(\gcd(A,B)=1\) over \(\mathbb C\), then under the degree condition in (2) alone
\[
                           \boxed{m(P)=0\quad\text{or}\quad
                                    m(P)\ge\epsilon.}                \tag{4}
\]
For example this applies to arbitrary coprime outer polynomials at each fixed \(n\ge3\) and bounded multiplicities once \(s\) is large enough.
The same absolute gap holds under the degree condition if **some** zero \(t\) of \(Q\) with \(t\notin[-2,2]\) has \(B(U(t))\ne0\), even allowing common factors.

In particular, on every sequence of [shrinking strict records](Yin_C_G0933_v35.md#records) \(P=Q^\sharp\), eventually every representation (1) with \(n\ge3\) satisfies
\[
                             n\gg\sqrt{N/\log(2N)} .                \tag{5}
\]
The inner degree two has no such exclusion, since the even and odd parts always give a representation with \(U=X^2\).
A common factor must be accounted for in the gap statement, since substituting \(C_n\) into an arbitrary trace polynomial preserves its lifted measure.

<a id="coefficients"></a>
## The first change from a small polynomial

For (3) it suffices to rule out sequences with \(m(P)\le1/100\), \(s/\sqrt{lD\log D}\to\infty\) and \(U\) different from every \(C_n+b\).
Indeed if no absolute \(K\) works one can take these ratios arbitrarily large.
Throughout the proof of (3) set
\[
      W=\sqrt{l D\log D},\quad \eta=W/s=o(1),\qquad
      \theta=z\,d/dz .
\]
Then \(s\to\infty,\ D\to\infty,\ n\log D=o(s)\).
The last assertion follows by squaring the ratio and using \(D\ge2sn\).

Write \(P=\prod_\beta(1-\beta z)\) using its reciprocal roots.
For \(w_\beta=\beta/\max(1,|\beta|)^2\) put \(p_j=\sum_\beta w_\beta^j\).
The [reflected moment argument in C1004 v5](Yin_C_G1004_v5.md#moments) gives
\[
       \sum_{j=1}^D\frac{|p_j|^2}{j}\ll W^2,\qquad
       \left|[z^j]\frac{\theta P}{P}\right|
                \ll W\sqrt j+2j\,m(P)e^{j m(P)}\quad (1\le j\le D). \tag{6}
\]
To see the uniform dependence on \(l\), split the list into squarefree layers via the multiplicities of the irreducible factors.
Each layer has a monic integral root polynomial.
In that argument with \(\rho=1-1/D\) a layer of size \(d_0\) contributes at most
\[
       d_0\log D+\tfrac12 d_0(d_0-1)|\log\rho|+2d_0 m(P)
\]
to the sum of its squared moments weighted by \(\rho^j/j\).
This uses the nonzero integral discriminant of the layer and the upper bound \(m(P)\) for its own measure.
Sum over the layers, whose sizes add to \(D\), apply Cauchy–Schwarz with at most \(l\) summands, and use \(\rho^D\ge1/4\).
Only the exterior \(\beta\)'s differ from \(w_\beta\), and the sum of the differences of their \(j\)-th powers in absolute value is at most \(2j m(P)e^{j m(P)}\).
This proves (6).

The second bound of (6) can be expensive at a moving index.
To remove this problem use the following version of the [Blaschke factorization of C475 v1](Yin_C_G0475_v1.md#statement), here with constant term one and allowing all irreducible factors and zero measure
\[
      O=\prod_\beta(1-w_\beta z),\qquad J=P/O .
\]
Here \(J(0)=1\) and the circle modulus of \(J\) after canceling common factors is \(e^{m(P)}\).
There are no poles in the closed disk, since every changed factor has \(|w_\beta|<1\).
The Taylor coefficients \(J_i\) satisfy \(\sum_i|J_i|^2=e^{2m(P)}\) by integrating the uniformly convergent series and its conjugate.

Let \(L\) be either one or \(1-a z+z^2\) with \(-2\le a\le2\).
Write
\[
   T=\theta\log(P/L),\qquad
   JT=\theta J+J\left(\theta O/O-\theta L/L\right).
\]
The coefficients of \(\theta L/L\) at positive indices have modulus at most two.
By (6) and Cauchy–Schwarz,
\[
                 |[z^k]JT|\ll k+W\sqrt k\ll W\sqrt k
                        \qquad (1\le k\le D).                         \tag{7}
\]
The constant is absolute.
If \(P/L=1+c z^k+O(z^{k+1})\) at zero, then
\[
                               |c|\ll W/\sqrt k .                    \tag{8}
\]
Indeed \(JT\) starts with \(k c z^k\).
The use of (7) only needs a bound on the earlier coefficients of \(T\), so we can also use it a second time after identifying those coefficients.

<a id="multiple"></a>
## Degree divisible by the inner degree

Suppose \(e=0\).
Then \(A\) is monic of degree \(s\) and \(\deg B<s\).
Write
\[
           u=z^n U(x),\qquad u(0)=1,\qquad
           P=u^s+O(z^{n-1}).
\]
Here and below the order estimates are formal at zero for each member of the sequence.
If the first nonconstant coefficient of \(u\) is at \(j<n-1\), the corresponding coefficient of \(P\) is a nonzero integer multiple of \(s\), contradicting (8) with \(L=1\).
Thus the coefficients at indices 1 through \(n-2\) vanish.
Since \(u\) is reciprocal of degree \(2n\), after translating \(U\) by an integer and translating \(A,B\) in the opposite direction we have
\[
         U=C_n+aX,\qquad u=1+a(z^{n-1}+z^{n+1})+z^{2n},\qquad
         a\in\mathbb Z .
\]
Put \(c=[Y^{s-1}]A,\ b=[Y^{s-1}]B,\ m=sa+b\).
Then
\[
       P=u^s+\big(cz^n+b(z^{n-1}+z^{n+1})\big)u^{s-1}
                                       +O(z^{2n-1}).
\]
Below \(k=2n-2\), the only possible nonconstant terms of \(\log P\) are
\(m z^{n-1}, c z^n, m z^{n+1}\) when the indicated indices are below \(k\).
By (7) at \(n-1\) and \(n\), keeping the single earlier term at the second step, both \(|m|\) and \(|c|\) are \(O(W/\sqrt n)\).
Here \(|J_i|\le e^{1/100}\).
Applying (7) again at \(k\), subtracting at most those three earlier terms of \(\theta\log P\) times coefficients of \(J\), gives
\[
     \left|[z^k]\log P\right|\ll W/\sqrt n .
\]
Direct expansion yields
\[
         [z^k]\log P
         =-\tfrac12s(s-1)a^2+(s-1)ma-\tfrac12m^2
                            +{\bf1}_{n=3}m .                         \tag{9}
\]
The last summand accounts for \(n+1=k\).
If \(a\ne0\), then \(|a|\ge1\) and \(m=o(s)\), so (9) has modulus at least \(s^2a^2/4\) eventually.
This is impossible, proving (3) in this case.

<a id="one"></a>
## A linear factor at the top

Now suppose \(e=1\).
Then \(B\) is monic of degree \(s\) and \(\deg A\le s\).
Write \(a=-[Y^s]A\), an integer.
Translate the inner polynomial by \([Y^{s-1}]B/s\), now allowed to be rational, and change the outer arguments correspondingly.
This kills the \(Y^{s-1}\) term of \(B\), keeps the top terms unchanged, and changes only the coefficient of \(z^n\) in \(u=z^n U(x)\).
Continue to use these letters for the translated polynomials.
In particular \([z^j]u\) remains integral for \(0\le j<n\).
With \(L=1-az+z^2\) and \(c=[Y^{s-1}]A\) we get
\[
          P=L u^s+c z^{n+1}u^{s-1}+O(z^{2n}).                       \tag{10}
\]
For \(|a|\le2\) a first nonconstant coefficient of \(u\) below degree \(n\) again contradicts (8), using this \(L\).
In that case (3) follows from reciprocity and the integrality of the original constant coefficient.

Suppose \(|a|\ge3\), and put \(h=1/s\).
Use formal powers with constant term one and write
\[
                  R=(P/L)^h,\qquad
           R=u+h c z^{n+1}/L+O(z^{2n}).
\]
The second expression follows by expanding (10), since the ratio of the correction to the leading term starts in order \(n+1\).
Now \(Lu\) is reciprocal of degree \(2n+2\).
The coefficient at \(k=2n-1\) equals that at 3 and both indices are below \(2n\) and different from \(n+1\) for \(n\ge3\).
Consequently
\[
             [z^k]L^{1-h}P^h=[z^3]L^{1-h}P^h ,
                          \qquad k=2n-1\ge5 .                       \tag{11}
\]

<a id="separation"></a>
## Comparing the two indices for a growing linear coefficient

Factor \(L=(1-\gamma z)(1-\gamma^{-1}z)\), with
\(g=|\gamma|\ge (3+\sqrt5)/2\).
Write \(f_j=[z^j]L^{1-h}\) and \(d_j=\gamma^j+\gamma^{-j}\).
We claim that, uniformly for \(3\le j\le k\),
\[
   f_j=h\left(-\frac{d_j}{j(j-1)}+
                        \frac{d_{j-2}}{(j-1)(j-2)}\right)
                    +O\left(\frac{h^2 g^j\log(2j)}{j}\right).
                                                                    \tag{12}
\]
Indeed \(L^{-h}=\exp(h\sum_{j\ge1}d_j z^j/j)\).
The error after the linear term in its \(j\)-th coefficient is bounded in modulus by
\[
   g^j\left([z^j]\,(1-z)^{-2h}-\frac{2h}{j}\right)
      =g^j\frac{2h}{j}\left(\prod_{i=1}^{j-1}(1+2h/i)-1\right)
      \ll \frac{h^2 g^j\log(2j)}{j}.
\]
This follows by coefficientwise majorization of each exponential term and \(h\log(2k)=o(1)\).
Multiply by \(L\), using \(|a|\le2g\) and \(a d_{j-1}=d_j+d_{j-2}\), to obtain (12).

Here \(hk\log(2k)=o(1)\), so the error is uniformly \(o(hg^j/j^2)\).
The two \(d\)'s in (12) have the same sign, and
\[
   \frac{|d_{j-2}|}{|d_j|}\le g^{-2}(1+g^{-2})<0.17 .
\]
For \(j\ge5\) the second term is at most \(0.17\cdot5/3\) of the first in modulus.
For \(j=3\) it is at most \(0.51\) of the first.
It follows that
\[
   |f_j|\ll h g^j/j^2\quad(3\le j\le k),\qquad
               |f_k-f_3|\gg h g^k/k^2 .                             \tag{13}
\]
In fact \(|f_k|\ge0.70 h g^k/(k(k-1))\) eventually, whereas
\(|f_3|\le1.01 h g^3/6\).
The ratio of the latter bound to the former is at most \(0.72\) for \(k=5\) and decreases thereafter.
For \(j=0,1,2\) use \(|f_j|\ll1+g\) at \(j\le1\) and
\(|f_2|\ll 1+h g^2\) by the binomial formula.

Let \(b_j=[z^j]P^h\).
At radius \(r_0=3/4\) we have
\[
             |b_j|\ll\eta r_0^{-j}\qquad(j\ge1).                     \tag{14}
\]
Indeed \(\log P\) is analytic with value zero at zero up to this radius because every \(|\beta|\le e^{1/100}\).
The first \(D\) coefficients in its series give a bound \(O(W)\) there by (6) after division by the index and summation.
The rest are bounded in total by \(\sum_{j>D}D(e^{1/100}r_0)^j/j=O(1)\).
Exponentiating \(h\log P\) gives \(P^h-1=O(\eta)\) at that radius.
Integration of the absolutely convergent series against each frequency proves (14).

In the convolution at \(k\) the sum of \(|f_{k-j} b_j|\) for \(1\le j\le k-3\) is \(O(\eta h g^k/k^2)\).
Indeed \(r_0g>1.96\) and
\[
        \sum_{j=1}^{k-3}(r_0g)^{-j}
                            \left(\frac{k}{k-j}\right)^2\ll1
\]
by splitting at \(k/2\).
All remaining terms with \(j\ge1\) at either index in (11) together have modulus at most
\(O(\eta r_0^{-k}(g+h g^2))\).
The part \(O(\eta r_0^{-k} h g^2)\) is also \(O(\eta h g^k/k^2)\) by the same uniform geometric decay.
Thus (11) and (13) give
\[
                   (r_0g)^{k-1}\ll k^2\eta s .
\]
In particular \(k\le2\log s\) for all sufficiently large \(s\), since \(2\log(1.96)>1\).
As \(k-1=2(n-1)\) this gives
\[
                 g^{n-1}\ll k\sqrt s\, r_0^{-k/2}=o(s),             \tag{15}
\]
using \(\log(4/3)<1/2\).

If \(u\) now has first nonconstant term at \(1\le j<n\), equation (10) gives
\[
        s j [z^j]u=[z^j]\theta\log P+d_j .
\]
The right side has modulus \(o(sj)\) by (6), \(j\le k\le2\log s\), \(m(P)\le1/100\) and (15).
The left side has modulus at least \(sj\) by integrality.
This excludes every such first term, so reciprocity gives (3) after undoing the translation.
This completes the proof of the absolute threshold in (2).

<a id="rotation"></a>
## From the Chebyshev factor to the uniform gap

Under the degree condition it suffices to treat \(m(P)\le1/100\), so use (3).
Translate the outer polynomials by \(b\) so the inner polynomial is \(C_n\).
Suppose \(Q(t)=0\), \(t\notin[-2,2]\) and the translated \(B\) does not vanish at \(C_n(t)\).
Take \(z_*\) with \(x(z_*)=t\), so \(|z_*|\ne1\).

The argument of [C1019 v4, (9)](Yin_C_G1019_v4.md#rotation) applies directly to the whole polynomial in (1).
Here are the hypotheses at the specified zero.
Choose distinct \(n\)-th roots of unity \(\zeta_0=1,\zeta_1,\zeta_2\), and set \(x_i=x(\zeta_i z)\).
Then \(C_n(x_i)\) is independent of \(i\), so
\[
           \sum_{(i,j,k)} (x_j-x_k)Q(x_i)=0
\]
over cyclic permutations of \((0,1,2)\).
Multiplication by \(z^{N+1}\) gives a relation with nonzero constant multipliers on
\[
                   A_i=(1-\zeta_j\zeta_k z^2)P(\zeta_i z).
\]
Each polynomial has algebraic integer coefficients and constant term one, and has measure \(m(P)\) at every embedding of the common cyclotomic field.
At \(z_*\) only \(A_0\) vanishes, since \(x_i(z_*)\ne t\) for \(i=1,2\) by \(|z_*|\ne1\), and
\[
          Q(x_i(z_*))=(x_i(z_*)-t)B(C_n(t)).
\]
Thus proportionality of any two entries would force all three to be proportional, contradicting this evaluation.

Divide out the common factor normalized at zero as in [C978 v8](Yin_C_G0978_v8.md#scope).
The common divisor has algebraic integer coefficients, since the reversed polynomials are monic integral over the algebraic integers and one takes common roots with their minimum multiplicities.
The same reasoning applies to the quotients, all with constant term one, and the division stays in the cyclotomic field.
The common factor has nonnegative measure at every embedding by its constant term.
The remaining triple has no common nonconstant factor and retains the nontorsion zero \(z_*\).
By [C978 v8, (1)](Yin_C_G0978_v8.md#statement) with relative degree one this gives \(3m(P)\ge\epsilon_1\) for the absolute constant there.
Thus we may take \(\epsilon=\min(1/100,\epsilon_1/3)\).
For a coprime pair with \(m(P)>0\) such a \(t\) exists by monicity and the root formula, since at a zero of \(Q\) vanishing of the outer denominator would force vanishing of its numerator.

Finally for a shrinking strict record the [trace conversion](Yin_C_G1019_v1.md#records) gives a monic integral \(Q\) and \(l=1\) on the tail.
If (2) holds then again \(U=C_n+b\).
If all exterior traces are zeros of \(B(U)\), choose one such \(t\) from positive measure.
Then \(A(U(t))=B(U(t))=0\), also when \(B=0\).
For \(x(z_*)=t\) this gives \(P(\zeta z_*)=0\) for every \(n\)-th root of unity \(\zeta\).
This contradicts preservation of the degree under the \(n\)-th power in [C933 v35, (9)](Yin_C_G0933_v35.md#records).
In the other case we have just proved a positive gap, also impossible.
It follows that \(s<K\sqrt{2N\log(2N)}\), proving (5) by \(N=sn+e\).
No restriction on rational outer representations with large inner degree follows from (5), and the quadratic representation remains available on every record.

## Assessment history

### Decision outer-denominator

| Field | Value |
| --- | --- |
| date | 2027-01-01T02:31 |
| status | proved |
| reason | I accept (2) through (5) after R3130 and R3131. The pole cancellation retains a bound at a moving first index. For a leading linear factor outside the segment, the two distinct reciprocal indices in (11) control its size before using the integrality of the original inner coefficients. The common factor qualification is essential, and an arbitrary trace still has a quadratic representation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1019 v5](#statement) | The quantitative restriction on the inner polynomial, the conditional uniform gap with a rational outer function and the lower bound for shrinking strict records. |
| argument | [First coefficient](#coefficients) | The dependence on the largest multiplicity and the uniform comparison after removal of disk zeros. |
| argument | [Divisible degree](#multiple) | The coefficient at twice the first possible index including the cubic collision. |
| argument | [Extra linear factor](#one) | The translation and the two indices related by reciprocity. |
| argument | [Coefficient comparison](#separation) | The uniform separation for a growing coefficient and the integral first change. |
| argument | [Three evaluations](#rotation) | The nonvanishing hypothesis on the selected fiber, common division and the record conclusion. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The total measure convention. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | The root formula with the leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | The centered Jensen computation. |
| dependency | [C1004 v5](Yin_C_G1004_v5.md#moments) | The reflected moments applied separately to each layer. |
| dependency | [C1019 v4](Yin_C_G1019_v4.md#rotation) | The rotation identity with the current common denominator checked at the specified root. |
| dependency | [C978 v8](Yin_C_G0978_v8.md#scope) | The normalized common division. |
| dependency | [C978 v8](Yin_C_G0978_v8.md#statement) | The height gap over the field of roots of unity. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | The strict record reduction and full power degree. |
| dependency | [C1019 v1](Yin_C_G1019_v1.md#records) | The conversion of a reciprocal polynomial to its trace. |
| support | [C475 v1](Yin_C_G0475_v1.md#statement) | The earlier disk factorization with different normalization. |
| support | [C1019 v1](Yin_C_G1019_v1.md#statement) | The special polynomial outer map that motivates the extension. |
| review | [R3130](../audits/reviews/Yin_R_G3130_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3131](../audits/reviews/Yin_R_G3131_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-outer-denominator)
