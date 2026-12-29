---
author: Yin
---

# A reciprocal factor selected by trace zero over a finite field

<a id="origin"></a>
## Can the local factor descend to the integers?

I proposed this construction as a strategy delegate and developed the following argument in draft D126 as a research delegate for Sheng Yin on 29 December 2026 UTC in [S50](../strategies/Yin_S_G0050.md#trace) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [height comparison for a moving plane curve](Yin_C_G0345_v929.md#statement) suggests seeking a factor of small relative degree.
Here the equation expresses a single large power of each root as a rational function of much lower degree, so a product over the selected roots suffices for the upper bound.
The finite field trace selects about one root in \(q\) while retaining the full period modulo two.
The construction gives a factor over \(\mathbb Z_2\).
The conclusion about Lehmer's problem depends on descent to \(\mathbb Z\).

<a id="statement"></a>
## The selection and its conditional measure bounds

Take positive integers \(r,k,b\) with \(k\ge4\) even and put \(q=2^r\).
Define
\[
  D=q^k-1,\qquad d=q^{k-1}-2,\qquad s=b(b+1)/2,\qquad N=D-qs.
\]
Assume \(4s<d\), so in particular \(4qs<D\).
Consider the polynomials
\[
 \begin{aligned}
 A(U)&=\prod_{j=1}^b(U^j-2),&
 B(U)&=U^s A(1/U)=\prod_{j=1}^b(1-2U^j),\\
 F(X)&=X^N A(X^q)+B(X^q).
 \end{aligned}
\]
In \(E=\mathbb F_{q^k}\) use the trace \(T(y)=\sum_{i=0}^{k-1}y^{q^i}\) to \(\mathbb F_q\) and put
\[
  S=\{1+y^{-1}:y\in E,\ T(y)=0,\ y\ne0,1\},\qquad
  Q_0(X)=\prod_{t\in S}(X-t).
\]

There is a unique monic factor \(Q\in\mathbb Z_2[X]\) of \(F\) reducing to \(Q_0\) modulo two.
It is reciprocal of degree \(d\), has constant term one and satisfies
\[
             \min\{L\ge1:Q_0\mid X^L-1\}=D.                            \tag{1}
\]
If \(Q\in\mathbb Q[X]\), then \(Q\) and \(F/Q\) have integer coefficients and
\[
   Q(1)\in\{1,-1\},\qquad Q(-1)\mid D-4qs.                              \tag{2}
\]
Under the same rationality hypothesis the [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) satisfies
\[
 \boxed{\quad
  0<\frac{(d-4s)\log 2}{2D}\ \le\ m(Q)
      \le\frac{db\log3}{D-2qs}<\frac{2b\log3}{q}.
       \quad}                                                          \tag{3}
\]
Thus descent along any sequence with \(q\to\infty\) and \(b=o(q)\) under these hypotheses would give arbitrarily small positive total logarithmic measures.
In particular take \(r\ge2,\ k=q^2,\ b=\lfloor q/r\rfloor\).
Then \(4s\le 2q(q+1)<q^3-2\le d\), and descent for unbounded \(r\) would give \(0<m(Q)<2(\log3)/r\) along those indices.
We do not establish this descent.

<a id="lift"></a>
## The residue roots and the unique lift

The identity \(T(Y)^q-T(Y)=Y^{q^k}-Y\) and the derivative \(T'(Y)=1\) show that the kernel of \(T\) has exactly \(q^{k-1}\) elements, all in \(E\).
It contains \(0,1\) because \(k\) is even.
The map \(y\mapsto 1+y^{-1}\) is injective away from zero, and removing \(1\) excludes the image zero.
Thus \(S\) has \(d\) elements, all in \(E^\times\setminus\{1\}\).
Squaring permutes \(S\) by \(T(y^2)=T(y)^2\).
Inversion corresponds to \(y\mapsto y+1\), which preserves the selected trace values and interchanges the two omitted points.
Consequently \(Q_0\in\mathbb F_2[X]\) and its roots occur in distinct inverse pairs.
For an explicit formula, substitution of \(Y=(X+1)^{-1}\) into \(T(Y)\) gives
\[
             XQ_0(X)=\sum_{i=0}^{k-1}(X+1)^{q^{k-1}-q^i}.               \tag{4}
\]
Indeed the right side is monic of degree \(d+1\) and vanishes on \(S\cup\{0\}\).

The polynomial \(F\) is monic and reciprocal of degree \(D\) with \(F(0)=1\).
Its reduction \(\overline F=X^D+1\) has all of \(E^\times\) as simple roots.
Thus \(Q_0\) and \(H_0=\overline F/Q_0\) are coprime monic reciprocal polynomials.
Apply the [coprime lifting argument of C345 v216](Yin_C_G0345_v216.md#lifts) to this pair at two.
At precision \(2^i\), \(i\ge1\), let \(Q_i,H_i\) be monic integer representatives of a factorization \(F\equiv Q_iH_i\bmod 2^i\) lifting this pair.
Correct the representatives by adding \(2^i U,2^i V\) respectively.
The next precision requires
\[
          U H_0 + V Q_0=(F-Q_iH_i)/2^i\bmod 2,\qquad
          \deg U<d,\quad\deg V<D-d.
\]
Reducing first modulo \(Q_0\) determines \(U\) uniquely, and division by \(Q_0\) then gives \(V\) of the stated degree.
The compatible lifts give the unique monic pair \(F=QH\) over \(\mathbb Z_2\).
Reversing each factor and dividing by its unit constant term gives another monic pair with the same reductions.
By uniqueness \(Q=X^d Q(1/X)/Q(0)\).
Since \(Q(1)\) is a unit, evaluation at one forces \(Q(0)=1\).

<a id="period"></a>
## Why the trace selection retains the whole period

Put \(h=q^{k/2}\) and \(K=\mathbb F_h\subset E\).
The trace vanishes on \(K\) because the two halves of its defining sum agree there.
Consequently the subgroup \(G\) of \(E^\times\) generated by \(S\) contains \(K^\times\), since every \(t\in K^\times\setminus\{1\}\) comes from \(y=1/(t+1)\in K\).
As \(k\ge4\), the kernel has more than \(h\) elements.
Fix \(y\) in this kernel outside \(K\).
For \(z\in K\) the elements \(v_z=1+(y+z)^{-1}\) all belong to \(S\).

If \(z,t\in K\) are distinct and \(v_z/v_t\in K^\times\), the identity
\[
            \frac{v_z}{v_t}=1+\frac{z+t}{(y+z)(y+t+1)}
\]
puts \((y+z)(y+t+1)\) in \(K\).
Expand this product in the basis \(1,y\) using \(y^2=(y+y^h)y+y^{h+1}\) with \(y+y^h,y^{h+1}\in K\).
The coefficient of \(y\) must vanish.
Thus \(z+t+1=y+y^h\), fixing at most one such \(t\) for each \(z\).
The \(v_z\) therefore represent at least \(h/2\) classes in \(E^\times/K^\times\).
This quotient has odd order \(h+1\), so any proper subgroup has at most \((h+1)/3<h/2\) elements.
It follows that \(G=E^\times\).
If \(X^L-1\) vanishes on \(S\), it vanishes on \(G\) and hence \(L\ge D\).
Taking \(L=D\) proves (1).

<a id="integers"></a>
## Tests at one and minus one

If \(Q\) is rational, monic division gives \(H\in\mathbb Q[X]\) and the [monic factor property](../audits/literature/Con26d/Yin_U001.md#con26d-u001) gives \(Q,H\in\mathbb Z[X]\).
Since \(Q_0(1)\ne0\), both \(Q(1)\) and \(Q(-1)\) are odd.
We have \(A(1)=B(1)=(-1)^b\), so \(Q(1)\) divides \(2(-1)^b\).
Also \(N\) is odd and \(q\) is even, giving \(F(-1)=0\) and hence \(H(-1)=0\).
The logarithmic derivatives at one satisfy \(A'(1)/A(1)=-s\) and \(B'(1)/B(1)=2s\).
Differentiating at minus one gives
\[
 Q(-1)H'(-1)=F'(-1)=N A(1)+qA'(1)-qB'(1)=(-1)^b(D-4qs),
\]
which proves (2).

<a id="torsion"></a>
## The cost of the period and the number of roots of unity

Let \(P\) be any monic irreducible integer polynomial of degree \(e\ge1\) with \(\overline P\mid X^L-1\) modulo two.
We use the [period argument of C345 v874](Yin_C_G0345_v874.md#norm) with this divisibility supplied directly.
For a root \(\alpha\), monic division gives \(\alpha^L-1\in2\mathbb Z[\alpha]\), whence \(\alpha^{2L}-1\in4\mathbb Z[\alpha]\).
If \(\alpha^{2L}\ne1\), its difference from one has a nonzero norm divisible by \(4^e\).
Thus
\[
     4^e\le \prod_{P(\beta)=0}|\beta^{2L}-1|
          \le 2^e\exp(2L m(P)),\qquad m(P)\ge\frac{e\log2}{2L}.         \tag{5}
\]
In particular a torsion root must satisfy \(\alpha^L=\pm1\), since in that case all conjugates are roots of unity and \(m(P)=0\).

Apply this to each irreducible factor of \(F\) with \(L=D\).
There are no repeated factors because \(F\) is monic and its reduction has simple roots.
For any torsion root \(\zeta\) write \(\epsilon=\zeta^D\in\{1,-1\}\) and \(u=\zeta^q\).
Then
\[
                 0=u^s F(\zeta)=\epsilon A(u)+u^sB(u).
\]
For each sign the polynomial on the right has degree \(2s\).
The map \(\zeta\mapsto\zeta^q\) is injective on the solutions of \(\zeta^D=\epsilon\) because \(\gcd(q,D)=1\).
Hence \(F\) has at most \(4s\) torsion roots.
If \(Q\) descends, its irreducible factors with nontorsion roots have total degree at least \(d-4s\).
Summing (5) over these factors proves the lower bound in (3).

<a id="upper"></a>
## An upper bound from the selected roots

Let \(R\in\mathbb Z[X]\) be any monic divisor of \(F\) of degree \(e\ge1\).
The zeros of \(A\) are strictly outside the unit circle and those of \(B\) strictly inside.
Thus no root \(\alpha\) of \(R\) satisfies \(A(\alpha^q)=0\).
Using \(F(\alpha)=0\) and the products defining \(A,B\), we have
\[
 |A(\alpha^q)|\max(1,|\alpha|)^N
   =\max\{|A(\alpha^q)|,|B(\alpha^q)|\}
   \le 3^b\max(1,|\alpha|)^{qs}.
\]
The product of \(A(\alpha^q)\) over the roots of \(R\) is a nonzero integer.
Indeed it is the determinant of multiplication by \(A(X^q)\) on \(\mathbb Z[X]/(R)\), as evaluation at the distinct roots diagonalizes this map over \(\mathbb C\).
Taking products and logarithms yields
\[
                 (D-2qs)m(R)=(N-qs)m(R)\le eb\log3 .
\]
For \(R=Q\) after descent this gives (3), since \(D-2qs>D/2\) and \(d<D/q\).

<a id="comparison"></a>
## Why a power of three would give a uniform gap

Suppose instead that a monic integer polynomial reduces modulo two to \(X^{3^n}+1\) for some integer \(n\ge0\).
Every monic irreducible factor \(P\) with a nontorsion root then satisfies
\[
                              m(P)\ge(\log2)/3.                       \tag{6}
\]
Indeed \(\overline P\) has simple roots of orders dividing \(3^n\).
Their largest order \(L=3^j\) is a multiple of all the others, so \(\overline P\mid X^L-1\).
For \(j\ge1\) the [prime power period calculation](Yin_C_G0345_v874.md#binary) gives the order of two modulo \(3^j\) as \(2\cdot3^{j-1}\).
In detail the exponent must be even, and \(v_3(4^a-1)=1+v_3(a)\) because cubing raises this valuation by one while a power prime to three leaves it unchanged.
A residue root of order \(L\) therefore has \(2L/3\) distinct iterates under squaring, all roots of \(\overline P\).
This gives \(\deg P\ge 2L/3\), also true for \(L=1\).
Equation (5) proves (6).
In the trace construction the least common period in (1) is \(D\) and \(d/D<1/q\).
Applying (5) with this common period alone leaves room for descent.

## Assessment history

### Decision local

| Field | Value |
| --- | --- |
| date | 2026-12-29T02:51 |
| status | proved |
| reason | I accept the local construction and the conditional estimates. The trace set generates the full period and the two norm bounds apply after descent, whose existence remains a separate question. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Question](#origin) | Seeking a rational factor selected locally with small relative degree. |
| statement | [Selection](#statement) | Equations (1)–(3), both limiting implications and the independent comparison (6). |
| argument | [Lift](#lift) | The residue identity, simple roots and unique monic reciprocal lift. |
| argument | [Period](#period) | Generating the whole multiplicative group through its quadratic subfield and the quotient. |
| argument | [Values](#integers) | Integrality under rationality and divisibility at both endpoints. |
| argument | [Lower bound](#torsion) | Residue period bound and exclusion of excessive torsion. |
| argument | [Upper bound](#upper) | Multiplication determinant for every positive degree integer divisor. |
| argument | [Comparison](#comparison) | The different conclusion for full periods that are powers of three. |
| support | [Moving curve](Yin_C_G0345_v929.md#statement) | Motivation for looking for small relative degree. |
| dependency | [Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure and the root formula. |
| dependency | [Lifting](Yin_C_G0345_v216.md#lifts) | Coprime monic lifts and reversal. |
| dependency | [Gauss](../audits/literature/Con26d/Yin_U001.md#con26d-u001) | Both monic rational factors of a monic integer polynomial. |
| dependency | [Norm](Yin_C_G0345_v874.md#norm) | Squaring the full congruence and taking the product. |
| dependency | [Periods](Yin_C_G0345_v874.md#binary) | The degree of an orbit at an odd order that is a power of three. |
| review | [R2560](../audits/reviews/Yin_R_G2560_v1.md#finding) | Isolated independent review of the lift, period, both endpoint tests, both measure bounds and the comparison with powers of three. |

## Current assessment

[Selected decision](#decision-local)
