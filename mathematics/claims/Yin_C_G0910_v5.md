---
author: Yin
---

# Large simultaneous power resultants with long integral trace agreement and one denominator prime

<a id="statement"></a>
## Which finite tests can hold when integrality fails at one prime

Let \(Q\) be the monic minimal polynomial of a Salem number \(\tau\), of degree \(d_0\).
For example one may take the [degree-ten Lehmer polynomial](Yin_C_G0345_v131.md#minus).
Fix a finite nonempty set \(S\) of primes and a prime \(q\notin S\).
There are monic, reciprocal, irreducible \(P\in\mathbb Z[1/q][z]\) of unbounded even degree \(d\), with exactly one positive exterior root \(\lambda\), its inverse and all other roots on the unit circle, such that
\[
 \begin{split}
 &|\log\lambda-\log\tau|\le 1/d,\qquad
     \sum_{P(\alpha)=0}\alpha^k=\sum_{Q(\beta)=0}\beta^k
                    \quad(1\le k\le c_S d/\log d),\\
 &\min_{p\in S}\ d^{-1}\log|\operatorname{Res}(P,P_{[p]})|
                     \ge c_S\log d,\qquad
         |\operatorname{disc}(P_{[b]})|>1\quad(b\in\{1\}\cup S).
 \end{split}                                                           \tag{1}
\]
The constant may be decreased and the degree threshold may depend on the fixed data.
Every positive power of \(\lambda\) generates the same field, since \(\lambda\) is its only conjugate of that modulus.
Here \(m(P)=\log\lambda\) is the logarithmic Mahler measure of the monic rational polynomial.
Clearing its denominator adds the logarithm of the positive leading coefficient to this measure.
The constructed roots are not algebraic integers.

One may prescribe any integer modulus \(M\ge1\) prime to \(q\), even after choosing the degree, and also require
\[
              P(z)\equiv Q(z)(1+z^{d-d_0})\pmod M
                       \quad\hbox{in }\mathbb Z[1/q][z].
\]
Thus the preserved trace values and finite-prime data do not suffice to establish the [uniform full-resultant bound](Yin_C_G0911_v1.md#window) at the chosen Salem value.
The conclusion concerns tests that permit the indicated denominator.
For comparison, with the discriminant bounds in (1), the order \(\log d\) of the normalized excess is maximal up to constant factors.
Indeed the discriminant of \(P P_{[p]}\) is the product of the two discriminants and the squared resultant in absolute value.
The Vandermonde determinant of a degree-\(D\) monic polynomial \(H\) is bounded by \(D^{D/2}e^{(D-1)m(H)}\), by dividing each row by \(\max(1,|\alpha|)^{D-1}\) and applying Hadamard's inequality.
Apply this with \(D=2d\) and \(m(H)=(p+1)m(P)\).

<a id="energy"></a>
## A distribution with positive logarithmic interaction under each chosen power

Use angles in turns, \(e(t)=e^{2\pi i t}\), and put
\[
       w(t)=1+\epsilon\left(\cos(2\pi t)-\sum_{p\in S}\cos(2\pi p t)\right)
\]
with a fixed \(\epsilon>0\) so small that \(1/2\le w\le3/2\).
For independent angles \(t,u\) of this density one has, for every \(p\in S\),
\[
                  \mathbb E\log|e(pt)-e(u)|=\epsilon^2/4 .              \tag{2}
\]
Indeed the nonconstant Fourier coefficients of \(\log|1-e(t)|\) are \(-1/(2|k|)\), as in the [circle logarithm calculation](Yin_C_G0917_v2.md#angular).
The expectation is \(-\sum_{k\ge1}\widehat w(pk)\widehat w(k)/k\).
Only \(k=1\) contributes, since the product of two primes is absent from the Fourier support.
The integrations are legitimate by the integrability of the logarithmic kernel and the finite Fourier expansion of the density.

Draw \(m\) independent angles \(t_i\) of density \(w\), and let \(H(y)=\prod_i(y-e(t_i))(y-e(-t_i))\).
As \(m\to\infty\), with probability tending to one, simultaneously
\[
 \log|\operatorname{Res}(H,H_{[p]})|\ge c_0 m^2\quad(p\in S),\qquad
 \log|\operatorname{disc}H_{[b]}|\ge-C_0 m^2\quad(b\in\{1\}\cup S),
                                                                    \tag{3}
\]
where \(c_0>0,C_0<\infty\) depend only on \(S\).
For the mixed product the four choices of signs for each ordered \(i\ne j\) all have expectation (2), by evenness.
All independent-index kernels, including \(\log|e(\pm b t_i)-e(\pm b t_j)|\) in the discriminants, have uniformly bounded second moments for the fixed powers, since the squared logarithm is integrable and the input densities bounded.
For the sum over \(i\ne j\), terms using disjoint index sets have zero covariance.
Only \(O(m^3)\) terms in its variance can remain, each bounded absolutely, so division by \(m^2\) gives concentration about the correspondingly scaled expectation.
The mixed same-index terms involve only \(p\pm1\ne0\), and the remaining distinct-point terms in a discriminant involve \(2b\ne0\).
Their absolute logarithms have bounded expectations per term and their totals are \(o(m^2)\) in probability.
All assertions concern finitely many powers, and collisions have probability zero.

<a id="blocks"></a>
## Keeping initial coefficients and the discriminants while amplifying the mixed products

Let \(L\) run through large primes outside \(S\), take \(m=\lfloor\eta\log L\rfloor\) with \(\eta>0\) small enough that \(C_0\eta<1\), and put \(n=1+Lm\prod_{p\in S}p\).
Use the two reciprocal real blocks
\[
       V(z)=H(z^L),\qquad
       U(z)=(z^n-e(\phi))(z^n-e(-\phi)).
\]
Choose \(\phi\) independently with uniform density on a fixed short interval on which all \(|e(b\phi)-e(-b\phi)|\) and \(|e(p\phi)-e(\pm\phi)|\) in use are bounded below by a positive constant.
There are only finitely many forbidden angles.
The real comparison polynomial \(P_0=QUV\) has degree \(d=d_0+2n+2Lm\).
Its first \(L-1\) coefficients after the constant term agree with \(Q\), since \(U(0)=V(0)=1\) and both blocks have zero coefficients at indices \(1,\ldots,L-1\).
This also gives the stated power-sum agreement by logarithmic differentiation of the reciprocal polynomials.

Each \(b\in\{1\}\cup S\) is coprime to \(n,L\), so powering the roots simply raises the polygon parameters to their \(b\)-th powers.
Hence the logarithmic mixed resultant between \(V\) and \(V_{[p]}\) is \(L\log|\operatorname{Res}(H,H_{[p]})|\).
The logarithmic discriminant of \(V_{[b]}\) is \(2Lm\log L+L\log|\operatorname{disc}H_{[b]}|\).
These formulas follow by evaluating one binomial at the roots of another and using \(|\operatorname{disc}(z^L-u)|=L^L\) for \(|u|=1\).
The mixed log resultant of \(U,U_{[p]}\) is bounded below by \(-O_S(n)\), and \(\log|\operatorname{disc} U_{[b]}|=2n\log n+O_S(n)\).

For clarity, all cross terms between distinct blocks in the discriminants or mixed resultants can be bounded below by \(-O_S(Lm)\) simultaneously with (3), for some choice of the angles.
For \(U\) against \(V\), the coprimality of \(n,L\) reduces the absolute resultant of \(z^n-u,z^L-v\) to \(|u^L-v^n|\).
There are \(O(m)\) terms in each comparison.
The expected negative part of each logarithm is bounded uniformly, even conditionally on \(\phi\), since the distribution of any nonzero integer multiple of \(t_i\) has uniformly bounded density.
For the fixed block \(Q\) against \(V\), each term from a unit-circle conjugate is controlled in the same way.
For \(Q\) against \(U\), the transformed density of \(b\phi\) is uniformly bounded for these finitely many \(b\).
The two real conjugates off the circle give bounded negative parts for large \(L\), since their powered moduli tend either to infinity or to zero upon evaluation at a binomial.
The finitely many self-comparisons of \(Q\) are simple, and the two different powered lists have no common root by the positive height of its root.
Thus the expected sum of the negative parts of all cross terms is \(O_{Q,S}(m+1)\), and the probability of exceeding \(Lm\) tends to zero.
Repeated roots, circle roots at \(\pm1\), and coincidences with the fixed block occur with probability zero.
Combining these facts with (3) gives, for large \(L\),
\[
   \log|\operatorname{Res}(P_0,(P_0)_{[p]})|\ge c_1 Lm^2,\qquad
                \log|\operatorname{disc}((P_0)_{[b]})|>1 ,
\]
where in the second expression the discriminant is that of the powered polynomial.
The inequalities have room for a sufficiently small perturbation.
Since \(d\asymp_S L\log L\), this yields the sizes in (1).
One can equally take any \(m\to\infty\) with \(m\le\eta\log L\), retaining a prefix of length \(L-1\asymp_S d/m\) and mixed normalized logarithms at least \(c_S m\).

<a id="arithmetic"></a>
## Rational approximation with one prescribed denominator prime

Write \(P_0=z^g T_0(z+z^{-1})\), \(g=d/2\).
All \(g\) roots of the monic trace polynomial \(T_0\) are real and simple, with one greater than two and all the others strictly between \(-2\) and \(2\).
The displayed signature, the strict bounds on all finitely many discriminants and resultants, and \(|m(P)-\log\tau|<1/d\) persist in an open neighborhood of \(T_0\).
Keep the first \(L-1\) nonleading trace coefficients fixed.
They are integers because the lift is triangular over the integers in its leading coefficients, and the reference \(Q(z)(1+z^{d-d_0})\) has the same required prefix and an integral trace polynomial.
Fixing these coefficients preserves the exact trace agreement.

Approximate each remaining nonconstant coefficient by an element of \(\mathbb Z[1/q]\) congruent modulo \(M\) to the corresponding coefficient of the integral reference trace polynomial.
This is possible since for arbitrarily large \(h\), numerators in the required residue class modulo \(M\) give mesh \(M/q^h\).
For the constant coefficient choose \(a/q^J\) with \(J\) arbitrarily large, \(\gcd(J,g)=1\), and \(a\) prime to \(q\), still in the required neighborhood and residue class.
The numerator is prescribed modulo \(M\) and can be prescribed to be one modulo \(q\), leaving mesh \(Mq/q^J\).
Choose \(J\) after the nonconstant coefficients, so that every coefficient \(t_i\) at degree \(1\le i<g\) satisfies \(v_q(t_i)>-J(1-i/g)\), with the zero coefficient allowed.
Then every \(q\)-adic root of \(T\) has valuation exactly \(-J/g\).
Otherwise either the constant term or the leading term has strictly smaller valuation than every other term of \(T\) at that root.
The constant coefficient of any monic rational factor must have integral valuation, forcing its degree to be a multiple of \(g\).
Thus \(T\) is irreducible over \(\mathbb Q\).
At any real embedding taking its root \(x\) into \((-2,2)\), \(x^2-4\) is negative.
It is therefore not a square in \(\mathbb Q(x)\), and the inverse quadratic lift is irreducible of degree \(2g\).
The negative \(q\)-adic valuation of \(x\) confirms that the lifted root cannot be an algebraic unit integral together with its inverse.
In fact an integral lifted root would have a monic integer minimum, whereas its monic reciprocal rational minimum has nonintegral trace constant by construction.
This proves all assertions of (1), including the congruence after lifting.

For the [angular upper bound](Yin_C_G0911_v16.md#counts), (1) forces unbounded root-mean-square signed arc counts simultaneously at all \(p\in S\) despite the exact long trace prefix.
The [trace-quotient correction estimate](Yin_C_G0911_v15.md#correction) likewise forces unbounded integrated logarithmic error at every such prime for every sequence of real approximants of degree \(O(d)\).
Both geometric inequalities apply to these monic reciprocal lists with constant coefficient one.
The missing global integrality is precisely at the stipulated prime \(q\).

## Assessment history

### Decision one-denominator-resultants

| Field | Value |
| --- | --- |
| date | 2026-12-10T17:24 |
| status | proved |
| reason | The simultaneous construction preserves the stated long traces with a genuine denominator at the chosen prime and has the claimed discriminants and mixed resultants. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Simultaneous conclusions](#statement) | Simultaneous conclusions. |
| argument | [Angular expectations](#energy) | Angular expectations. |
| argument | [Reciprocal blocks](#blocks) | Reciprocal blocks. |
| argument | [Arithmetic perturbation](#arithmetic) | Arithmetic perturbation. |
| dependency | [Full-resultant criterion](Yin_C_G0911_v1.md#window) | Full-resultant criterion. |
| dependency | [Fourier kernel](Yin_C_G0917_v2.md#angular) | Fourier kernel. |
| dependency | [Bound from signed counts](Yin_C_G0911_v16.md#counts) | Bound from signed counts. |
| dependency | [Real trace-quotient correction](Yin_C_G0911_v15.md#correction) | Real trace-quotient correction. |
| dependency | [Degree-ten seed](Yin_C_G0345_v131.md#minus) | Degree-ten seed. |
| review | [Independent review of one-prime denominators](../audits/reviews/Yin_R_G1237_v1.md#finding) | Independent review of one-prime denominators. |

## Current assessment

[Selected decision](#decision-one-denominator-resultants)
