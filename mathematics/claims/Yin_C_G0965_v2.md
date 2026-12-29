---
author: Yin
---

# All weights of a parity change and the infinite families

<a id="origin"></a>
## Can the supply escape through very small or very large weights?

I studied this question for Sheng Yin on 29 December 2026 UTC in [S52](../strategies/Yin_S_G0052.md#competitors) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [finite test at real nodes](Yin_C_G0965_v1.md#nodes) requires simple real roots of the leading parity part.
Here the first coefficient change after squaring the roots gives a height bound for the weight with no restriction on the roots.
I also classify the infinite families before imposing a measure bound.
A research delegate independently observed the two interpolation ranges and suggested using a derivative to enumerate squares in the remaining pencil.

<a id="statement"></a>
## A linear bound on the height of a useful weight

Let \(T=E+O\in\mathbb Z[t]\) be monic of degree \(g\ge2\), with \(E\) containing the powers congruent to \(g\) modulo two and \(O\) all other powers.
For a second such monic polynomial \(U=E'+O'\) of degree \(g\) consider the [identity of v1](Yin_C_G0965_v1.md#nodes)
\[
                 E'^2+\lambda O'^2=E^2+\lambda O^2,\qquad \lambda>0.
                                                                         \tag{1}
\]
Only nontrivial changes \(O'\ne\pm O\) are counted.
Write \(P=T^\sharp=z^g T(z+z^{-1})\), \(Q=U^\sharp\), \(d=2g\), and use the total logarithmic Mahler measure \(m\).

Then \(\lambda=a/b\) for coprime positive integers \(a,b\).
Write \(2j=2g-\deg(O^2-O'^2)\), so \(1\le j\le g/2\).
There is a nonzero integer \(u\) with
\[
  \operatorname{lc}(O^2-O'^2)=bu,\qquad
  \boxed{\quad j(a+b)|u|\le 2d\exp(2m(P)+2m(Q)).\quad}                \tag{2}
\]

In particular for \(m(P),m(Q)\le M\) there are \(O_M(d^2)\) possible weights in total, even for varying inputs of this degree.
For any fixed input and weight there are only finitely many outputs.
These statements allow repeated roots.

Without a measure bound suppose \(\gcd(E,O)=1\) over \(\mathbb Q\).
This holds for the [small strict records of v1](Yin_C_G0965_v1.md#exchange).
The set of changes is infinite exactly when \(g=2n\) and
\[
  T=A^2+hAB+cB^2, \qquad
  c\in\mathbb Z_{>0},\quad h\in\mathbb Z\setminus\{0\},                  \tag{3}
\]
where \(A\) is monic integral of degree \(n\), \(B\) is nonzero primitive integral of degree less than \(n\) with positive leading coefficient, and
\[
                 A(-t)=(-1)^n A(t),\qquad B(-t)=(-1)^{n+1}B(t).
\]
For each such representation one obtains
\[
 U=A^2+lAB-cB^2,\qquad
       l\in\mathbb Z,\quad |l|>|h|,\qquad
       \lambda=\frac{4c}{l^2-h^2}.                                    \tag{4}
\]
There are only finitely many representations, and all changes outside (4) form an effectively enumerable finite set.
For an output in (4) let \(r=n-\deg B\), \(b_0=\operatorname{lc}(B)\).
Then
\[
       r\,(l^2-h^2+4c)b_0^2\le 2d\exp(2m(P)+2m(Q)).                   \tag{5}
\]

If \(P\) is irreducible of positive measure less than \(\log(3/2)\), (3) forces \(h^2-4c\) to be positive and nonsquare.
If in addition \(P\) is a [strict record](Yin_C_G0933_v35.md#records), then (3) forces at least one root on the unit circle.
Thus in particular all changes on strict records without such roots are finite in this range.

<a id="height"></a>
## The coefficient of the squared roots

Put \(D_0=O^2-O'^2\ne0\).
The identity \(E'^2-E^2=\lambda D_0\) gives rationality and the asserted divisibility by \(b\).
The degree of the left side is at least \(g\) because \(E'+E\) has degree \(g\).
Also \(D_0\) is even of degree at most \(2g-2\).

Let \(P_{[2]}\) be the monic polynomial of the squares of all roots with their original multiplicities, and similarly for \(Q\).
Since \(d\) is even, \(P_{[2]}(z^2)=P(z)P(-z)\).
Using the parity parts,
\[
 (Q_{[2]}-P_{[2]})(z^2)
      = z^{2g}(1+\lambda)D_0(z+z^{-1}).
\]
Thus the first differing coefficient of the two monic polynomials of degree \(d\) is at index \(j\) from the top and the difference there is \((a+b)u\).
Their measures are \(2m(P)\) and \(2m(Q)\) directly from the roots.
The [first coefficient estimate (4)](Yin_C_G0345_v624.md#coefficient) proves (2).
It suffices to count positive pairs \(a,b\) with sum at most \(2de^{4M}\) in the bounded case.
For a fixed weight the values of both \(E',O'\) at \(g+1\) distinct integer nodes are bounded by (1).
This gives finitely many integer choices by interpolation, without a coprimality assumption.

<a id="pencil"></a>
## Enumerating the isolated changes

For \(\lambda\ge1\), at the same nodes \(|O'|^2\le E^2+O^2\), with no dependence on the weight.
For each candidate \(O'\) the [formal coefficient test](Yin_C_G0965_v1.md#weights) gives all positive weights by finite rational tests.

For \(0<\lambda<1\), instead \(|E'|^2\le E^2+O^2\) at the nodes.
Fix \(E'\) from this finite list and put \(C=E^2-E'^2\ne0\).
We need
\[
                        O'^2=O^2+\lambda^{-1}C.                      \tag{6}
\]

Assume \(\gcd(E,O)=1\) from now on, so \(O\ne0\).
If \(O^2,C\) are linearly independent over \(\mathbb Q\), then
\[
          W=C\,\frac{d}{dt}O^2-O^2\,\frac{d}{dt}C
\]
is nonzero, since \(O^2/C\) is nonconstant in characteristic zero.
By (6) one can replace \(O^2\) by \(O'^2\) in \(W\), so \(O'\ne0\) divides \(W\) over \(\mathbb Q\).
For each monic divisor \(J\) of \(W\), the equation \(qJ^2=O^2+xC\) has at most one pair \(q,x\) of rational solutions by independence.
Test whether \(x>1\), \(q\) is a positive rational square and \(\pm\sqrt q J\) have the required parity and integral coefficients.
This enumerates this case.

If \(C=\kappa O^2\), the constant \(\kappa\) is rational and nonzero.
Equation (6) gives \(O'=vO\) with \(v\in\mathbb Q\), including the possibility \(v=0\), and \(\lambda(v^2-1)=\kappa\).
Integrality requires and suffices that \(v\) times the positive content of \(O\) be integral, by the integer linear combination giving that content.
For \(\kappa<0\) we must have \(|v|<1\), leaving only finitely many choices.
The case \(\kappa>0\) always supplies infinitely many, since \(|v|\) can grow without bound.

<a id="forms"></a>
## The positive proportional case

Suppose \(E^2-E'^2=\kappa O^2\) with \(\kappa>0\).
Then \(E\) cannot have a real zero, since there \(O\ne0\).
In particular \(g=2n\).
The factors \(E+E'\) and \(E-E'\) are coprime over \(\mathbb Q\), since a common root would annihilate both \(E\) and \(O\).
By unique factorization
\[
                      E+E'=2 A^2,\qquad E-E'=2c B^2,
\]
with \(A\) monic rational, \(B\) primitive integral with positive leading coefficient and \(c>0\) rational.

Writing \(A=A_0/m_0\) with \(A_0\) primitive integral and \(m_0\) a positive integer shows \(m_0^2\mid 2\).
Indeed the square of a primitive polynomial is primitive by reduction modulo each prime.
Thus \(A\) is integral and \(c\) is an integer since \(E-A^2=cB^2\).
The degrees and parities follow from the even squares, \(\deg(E-E')<g\), and the fact that \(AB\) is proportional to the odd polynomial \(O\).
Primitivity now gives \(O=hAB\) and \(O'=lAB\) with integers \(h\ne0,l\).
Equation (1) is exactly \(\lambda(l^2-h^2)=4c\).
Conversely, (3) and (4) give (1) with all the required parities and degrees.

Each representation occurs from one of the finitely many \(E'\) enumerated at \(0<\lambda<1\), by taking \(|l|\) sufficiently large.
That \(E'\) determines \(A,B,c,h\) by the displayed factorizations and normalizations.
Thus all representations can be found, including their changes with \(\lambda\ge1\).
In (2) we have \(j=r\) and
\[
          (a+b)|u|=(1+\lambda)(l^2-h^2)b_0^2,
\]
giving (5).

<a id="records"></a>
## Excluding the infinite case on records without circle roots

If \(h^2-4c\) is a square, (3) splits over \(\mathbb Z\) into two monic factors \(A+xB\) of degree \(n\), contradicting irreducibility of \(P\) after lifting.
Suppose it is negative.
Reversing the sign of \(B\) for the comparison if necessary, take \(h>0\).
For \(h=2k\) the trace is \((A+kB)^2+(c-k^2)B^2\).
For \(h=2k+1\), writing \(C_1=A+kB\), the trace is
\[
         \tfrac12\big(C_1^2+B^2+(C_1+B)^2\big)+(c-k(k+1)-1)B^2.
\]

In the even case \(c-k^2\ge1\), and in the odd case the last coefficient is nonnegative.
At \(t=2\cos\theta\) apply the arithmetic-geometric mean to the two or three squares retained.
Each nonzero integer polynomial in \(t\) has nonnegative mean logarithm of its modulus here by lifting and the [circle formula](../audits/literature/Den09/Yin_U001.md#mahler-measure).
Isolated zeros are integrable logarithmic singularities.
Thus \(m(P)\ge\log2\) in the even case and \(m(P)\ge\log(3/2)\) in the odd case.
For comparison see the [bound for nonnegative integral summands](Yin_C_G0345_v635.md#statement), which also allows cancellation in the highest coefficients.

Now \(h^2-4c\) is positive and nonsquare.
Keep \(h>0\) by choosing the sign of \(B\).
Write
\[
 T=(A+\alpha B)(A+\beta B),\qquad \alpha>\beta>0,
                 \qquad \alpha+\beta=h,\quad \alpha\beta=c .
\]
There is an integer \(q\) strictly between \(\beta\) and \(\alpha\) since their difference exceeds one.
Suppose \(P\) has no roots on the unit circle.
Neither factor vanishes on \([-2,2]\), so by parity neither does its reflection \(A-\alpha B\) or \(A-\beta B\).
Consequently \(A^2-\alpha^2 B^2\) and \(A^2-\beta^2 B^2\) have constant signs on this interval.
Those signs agree at zero since \(A,B\) have opposite parity and no common zero.
It follows that \(A^2-x^2B^2\) has the same strict sign for every \(\beta\le x\le\alpha\).

By the reflection \(t\mapsto-t\) and the circle formula, the logarithmic measure \(f(x)\) of the lift of \(A+xB\) equals
\[
     \frac12\int_0^{2\pi}\log|A(t)^2-x^2B(t)^2|\,\frac{d\theta}{2\pi},
                 \qquad t=2\cos\theta .
\]

It is strictly monotone on that interval because the sign is fixed and \(B\) has only finitely many zeros.
All these lifts are monic with constant term one and no circle roots, so they have positive measure.
Hence
\[
           0<f(q)<\max(f(\alpha),f(\beta))
                    \le f(\alpha)+f(\beta)=m(P).
\]
The lift at \(q\) is integral of degree \(2n<d\), contradicting strict minimality.
This proves the exclusion.
An isolated exchange, or an infinite family when a circle root is present, would still need a separate comparison yielding a smaller positive measure or enough positive factors.

## Assessment history

### Decision weights

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:16 |
| status | proved |
| reason | I accept the first change bound, the classification and the exclusion under the stated extra hypotheses. The classification permits finitely many isolated changes in addition to the displayed families. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Question](#origin) | Control of weights beyond the real node test. |
| statement | [Heights and infinite families](#statement) | The first change bound, the count at bounded measure, classification and enumeration for coprime parts, and the restrictions on small irreducibles and strict records. |
| argument | [Coefficient change](#height) | Squaring the roots and reading the first different coefficient. |
| argument | [Divisors](#pencil) | Finite possibilities for the leading part and a pencil of squares. |
| argument | [Square forms](#forms) | Classification, enumeration and converse. |
| argument | [Small inputs](#records) | Lower bounds by sums of squares and a strictly better factor in the absence of circle roots. |
| dependency | [Parity identity](Yin_C_G0965_v1.md#nodes) | Definition of the change and prior real test. |
| dependency | [Record conditions](Yin_C_G0965_v1.md#exchange) | Coprimality for the indicated small strict records. |
| dependency | [Weights](Yin_C_G0965_v1.md#weights) | Formal coefficient test for each candidate. |
| dependency | [Strict records](Yin_C_G0933_v35.md#records) | Minimality including all smaller positive degrees. |
| dependency | [First difference](Yin_C_G0345_v624.md#coefficient) | Coefficient bound with both logarithmic measures. |
| dependency | [Circle formula](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Probability normalization, root formula and integrable singularities. |
| support | [Sums of squares](Yin_C_G0345_v635.md#statement) | Comparison with a more general bound. |
| review | [R2575](../audits/reviews/Yin_R_G2575_v1.md#finding) | Isolated independent review of the entire argument, including enumeration, input scope and comparison. |

## Current assessment

[Selected decision](#decision-weights)
