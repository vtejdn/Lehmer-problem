---
author: Yin
---

# Changing the parity parts of a trace polynomial by factor reversal

<a id="origin"></a>
## Which changes are available on a record?

I tested this construction as a strategy delegate for Sheng Yin on 29 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common question](../tasks/Yin_T_G0002_v1.md#contract).
The [parity combinations in C904 v13](Yin_C_G0904_v13.md#positive) try to reduce the degree.
Here I keep the degree and change both parts, preserving a sum of squares.
Under [the comparison in S52](../strategies/Yin_S_G0052.md#competitors) a second research delegate for Sheng Yin on the same date obtained the finite test at real nodes and the exclusions for arbitrary positive real weights below.

<a id="exchange"></a>
## Which competitors preserve the sum of squares?

For the initial comparison let \(P\) be a [strict record](Yin_C_G0933_v35.md#records) of sufficiently small positive total logarithmic Mahler measure \(\mu\), with degree \(d=2g\).
Write \(P=T^\sharp=z^g T(z+z^{-1})\) in [integral trace coordinates](Yin_C_G0933_v8.md#statement), with
\[
 T(t)=\sum_{j=0}^g c_jt^{g-j}=E(t)+O(t),\qquad c_0=1,
\]
where \(E\) uses the even indices \(j\) and \(O\) the odd indices.
The sign change \(T^\dagger(t)=(-1)^gT(-t)=E(t)-O(t)\) gives the equally good \(P(-z)\).
These two trace polynomials are coprime since a common root would give opposite roots of \(P\), contradicting [degree preservation under squaring](Yin_C_G0345_v1010.md#images).

For \(s\in\mathbb Q_{>0}\), set
\[
 F(x)=\sum_{j=0}^g(-1)^{\lfloor j/2\rfloor}s^{j\bmod2}c_jx^{g-j}.
\]
Then \(F(it)=i^g(E(t)-isO(t))\), so \(F(it)F(-it)=E(t)^2+s^2O(t)^2\).
For a monic polynomial \(A\) write \(A^\dagger(x)=(-1)^{\deg A}A(-x)\).
Choose any monic factorization \(F=AB\) over \(\mathbb Q\).
Replace \(F\) by \(G=A^\dagger B\) and undo the coefficient transformation to obtain \(U=E'+O'\), with primes denoting the new parts.
Thus \(E'^2+s^2O'^2=E^2+s^2O^2\).
The operation is reversible and at \(s=1\) every output has integer coefficients by monic factorization.
For general \(s\) keep only integral \(U\).

This lists every monic rational \(U\) of degree \(g\) satisfying the identity.
Indeed the identity gives \(GG^\dagger=FF^\dagger\).
The factors \(F,F^\dagger\) are coprime since a common root would give a common zero of \(E,O\).
In each pair of monic irreducibles interchanged by the dagger, the total multiplicity in \(G\) equals that in \(F\), which originally uses just one of the two.
Moving the desired number of copies to the opposite member gives the stated factorization.

<a id="comparison"></a>
## An exact test for the change in measure

With \(t=2\cos\theta\), define
\[
 \Delta=\frac12\int_0^{2\pi}
      \log\left|\frac{E'(t)^2-O'(t)^2}{E(t)^2-O(t)^2}\right|
              \frac{d\theta}{2\pi}.
\]
By the [circle formula](../audits/literature/Den09/Yin_U001.md#mahler-measure), this is \(m(U^\sharp)-\mu\) since the two products inside the quotient are \(U U^\dagger\) and \(T T^\dagger\).
Their logarithms are integrable even at zeros in the sense of the circle integral.
On a strict record, if \(U^\sharp\) has \(k\ge1\) irreducible factors of positive measure counted with multiplicity, then \(\Delta\ge(k-1)\mu\), strictly if \(U^\sharp\) is reducible.
Indeed each positive factor in a reducible output has degree less than \(d\), so each costs strictly more than \(\mu\).
An output of zero measure does not test this bound.

The operation also applies algebraically to other monic integral traces, and a positive decrease can occur off the record class.
For \(s=1\) and \(T=t^2-t+2\), changing \(x+1\) to \(x-1\) in \(F=(x-2)(x+1)\) gives \(U=t^2-3t-2\).
The [trace identity](Yin_C_G0948_v6.md#traces) assigns to each trace root \(w\) a contribution \(\operatorname{arcosh}((|w-2|+|w+2|)/4)\).
The two roots \((1\pm i\sqrt7)/2\) of \(T\) contribute equally, and only the larger root \((3+\sqrt{17})/2\) of \(U\) contributes positively.
Consequently
\[
  1<\cosh m(U^\sharp)=\frac{3+\sqrt{17}}4
      <\frac{1+2\sqrt2}2=\cosh m(T^\sharp).
\]

<a id="controls"></a>
## Two tests for the available factors

For \(s=1\), reduction modulo two leaves \(T\) unchanged in passing to \(F\).
If \(T\) is irreducible modulo two, there is no output except \(T,T^\dagger\).
This happens for both [records of degrees eight and ten](Yin_C_G0901_v377.md#records), using their recorded catalogue scope for record status.
Their trace polynomials, obtained by expanding \(z^j+z^{-j}\), are
\[
 t^4-4t^2-t+1,\qquad t^5+t^4-5t^3-5t^2+4t+3 .
\]
Neither reduction has a linear factor, and division by \(t^2+t+1\) gives the remainders \(1,t\), respectively.
This suffices in degrees four and five.

Even varying \(s>0\) cannot give an integral output by changing a single real linear factor on either example.
If \(F(a)=0\) for real \(a\), then \(a\ne0\) by the constant term.
Replacing \(x-a\) by \(x+a\) changes \(c_1\) by \(h=2a/s\), which must be integral.
With \(v=a^{-2}>0\), the equation \(F(a)=0\) gives
\[
 h=-2\,\frac{\sum_j c_{2j+1}(-v)^j}{\sum_j c_{2j}(-v)^j}.
\]
The two sums cannot both vanish by coprimality.
For degree eight the ratio before multiplication by \(-2\) is \(v/(1+4v+v^2)\in(0,1/4)\).
For degree ten it is \((1+5v+3v^2)/(1+5v+4v^2)\in(3/4,1)\).
Neither interval permits integral \(h\).
Changing the complementary factor gives the same test by the dagger operation.

<a id="nodes"></a>
## Finitely many candidates from real roots

For the remainder let \(T(t)=\sum_{j=0}^g c_jt^{g-j}\) be any monic polynomial in \(\mathbb Z[t]\) with \(g\ge2\).
Write \(T=E+O\), where \(E\) uses the even indices \(j\) and \(O\) the odd indices.
For a monic \(U\in\mathbb Z[t]\) use \(E',O'\) for the corresponding parts, again counting indices from the leading term.
Consider all real \(\lambda>0\) and all such \(U\) satisfying
\[
 E'^2+\lambda O'^2=E^2+\lambda O^2. \tag{1}
\]
The leading terms force \(\deg U=g\).
The two trivial choices \(U=T,T^\dagger\), with \(T^\dagger(t)=(-1)^gT(-t)\), correspond to \(O'=\pm O\), since monicity then forces \(E'=E\).

Suppose \(E\) has \(g\) distinct real roots.
Write \(g=2n+e\) with \(e\in\{0,1\}\) and put \(x=t^2\).
Then
\[
 E=t^e A(x),\qquad E'=t^e V(x),\qquad
 O=t^{1-e} B(x),\qquad O'=t^{1-e} W(x),
\]
where \(A,V\) are monic of degree \(n\), and \(B,W\) have degree less than \(n+e\).
All four polynomials have integer coefficients.
The roots of \(A\) are distinct and positive.
At each such root \(a\), taking \(t=\sqrt a\) in (1) gives
\[
 |W(a)|\le |B(a)|.
\]
For \(e=1\) there is the additional constraint \(W(0)=\pm B(0)\).
These \(n+e\) nodes bound every coefficient of \(W\) independently of \(\lambda\).
Indeed, if \(S\) is the node set and \(L_a(x)=\prod_{b\in S\setminus\{a\}}\frac{x-b}{a-b}\), then
\[
 |[x^j]W|\le \sum_{a\in S}|B(a)|\,|[x^j]L_a|.
\]
Thus only finitely many integer polynomials \(W\) need be tested.

<a id="units"></a>
## A stronger restriction for a unit resultant

If in addition \(|\operatorname{Res}(A,B)|=1\), every monic irreducible factor \(H\) of \(A\) over \(\mathbb Q\) satisfies one of
\[
 H\mid W,\qquad H^2\mid W-B,\qquad H^2\mid W+B. \tag{2}
\]
Indeed \(\prod_{H(a)=0}|B(a)|=1\), since each such product is the absolute value of an integer resultant and their product is one.
If \(H\nmid W\), the same product for \(W\) is a positive integer bounded above by one.
Equality at every root of \(H\) follows.
At any one of these roots \(W(a)=\pm B(a)\), so irreducibility fixes the same sign modulo \(H\) at all of them.
Equation (1) gives \(H\mid V\) and
\[
 \lambda x^{1-e}(W^2-B^2)=x^e(A^2-V^2).
\]
Since \(H\) divides neither \(x\) nor \(B\), the congruence with the chosen sign holds modulo \(H^2\).

If \(A\) has \(r\) distinct irreducible factors, (2) and the possible extra node at zero leave at most \(2^e3^r\) polynomials \(W\) by interpolation.
Every nontrivial solution has \(H\mid W\) for at least one of the factors, since otherwise \(A\mid V\), hence \(V=A\).
For instance, when \(e=0\) and \(A\) is irreducible, the sole possibility for a nontrivial solution is \(W=0\).

<a id="weights"></a>
## Recovering the weights

For any fixed \(O'\ne\pm O\) put \(D=O^2-O'^2\).
Every solution has rational \(\lambda\) by comparison of a nonzero coefficient of \(D\) in \(E'^2-E^2=\lambda D\).
Set \(h=2g-\deg D\ge2\) and \(k=\lfloor g/h\rfloor+1\).
There are at most \(k-1\) positive weights for this \(O'\).

Indeed the formal Laurent expansion at infinity of the square root with leading term \(t^g\) is
\[
 \sqrt{E^2+\lambda D}
 =\sum_{j\ge0}\binom{1/2}{j}\lambda^j D^j E^{1-2j}.
\]
The \(j\)-th summand starts at degree \(g-jh\).
The coefficient of \(t^{g-kh}\) is therefore a polynomial in \(\lambda\) with leading term \(\binom{1/2}{k}\operatorname{lc}(D)^k\lambda^k\).
Its constant term vanishes since \(g-kh<0\) and the zeroth summand is \(E\).
This coefficient must vanish for a polynomial square root, proving the bound.
At each positive rational root of this coefficient, take the polynomial part of the expansion and check its integrality, parity and identity (1).
This recovers exactly the solutions for this \(O'\).
In particular \(\deg D<g\) is impossible, also directly from \(\deg(E'+E)=g\).

<a id="examples"></a>
## The two record examples

For
\[
 T_4=t^4-4t^2-t+1,\qquad
 T_5=t^5+t^4-5t^3-5t^2+4t+3
\]
the lifts \(z^gT_g(z+z^{-1})\) are the [two specified polynomials](Yin_C_G0901_v377.md#statement).
Indeed, with \(s_j=z^j+z^{-j}\) and \(t=z+z^{-1}\), one obtains \(T_4=s_4-s_1-1\) and \(T_5=s_5+s_4-s_2-s_1-1\).
Their [record status](Yin_C_G0901_v377.md#records) uses the stated catalogue coverage.
Only the displayed coefficients enter the following exclusions.

For \(T_4\), one has \(A=x^2-4x+1\) and \(B=-1\).
Write \(W=cx+d\).
Both values \(W(2\pm\sqrt3)\) lie in \([-1,1]\), so subtraction gives \(2\sqrt3|c|\le2\).
Thus \(c=0\) by integrality.
Now \(D=(1-d^2)t^2\) must vanish by the degree bound, giving only the trivial choices.

For \(T_5\), one has \(A=(x-1)(x-4)\) and \(B=x^2-5x+3\).
After replacing \(U\) by \(U^\dagger\) if necessary, take \(W(0)=3\).
The other two nodes give \(|W(1)|,|W(4)|\le1\).
Since \(W(4)\equiv W(0)\pmod4\), one has \(W(4)=-1\).
Since \(W(1)\equiv W(4)\pmod3\), one has \(W(1)=-1\).
These three values force \(W=B\) by interpolation, as both polynomials have degree at most two.

Thus even simultaneous factor changes and unrestricted positive real weights give no nontrivial integral output in either example.
The two trivial lifts are related by \(z\mapsto-z\) and have equal Mahler measure.
The remaining question is whether, under the hypothesis of strict records with positive measures tending to zero, one could force a competitor violating the factor bound in the comparison above.

## Assessment history

### Decision exchange

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:03 |
| status | proved |
| reason | I accept the parameterization and the tests since reversal accounts for all multiplicities in a reflected pair and interpolation treats all real weights in the two examples. The last sentence was clarified before assessment to state the contradiction target under a shrinking sequence. The record labels retain the cited catalogue scope. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Question](#origin) | Simultaneous changes of the two parity parts at the original degree. |
| statement | [Competitors](#exchange) | Factor reversal and its converse at rational scales, the comparison for strict records, the real node and resultant tests, the weight count and both examples at unrestricted positive real weights. |
| argument | [Measure](#comparison) | Circle formula, cost per positive factor, strict inequality when reducible and a decrease outside the record setting. |
| argument | [First tests](#controls) | Modulo two and one real linear factor. |
| argument | [Real nodes](#nodes) | Integral coefficient bounds independent of the positive weight. |
| argument | [Unit resultant](#units) | Equality at all roots of an irreducible factor and divisibility by its square. |
| argument | [Weights](#weights) | Rationality and the first necessary vanishing in the formal Laurent expansion. |
| argument | [Examples](#examples) | The two trace identities and all positive real weights. |
| support | [Prior test](Yin_C_G0904_v13.md#positive) | Degree of a different polynomial built from parity parts. |
| dependency | [Records](Yin_C_G0933_v35.md#records) | Degree and strict minimality hypotheses. |
| dependency | [Trace coordinates](Yin_C_G0933_v8.md#statement) | Integral monic representation. |
| dependency | [Power degrees](Yin_C_G0345_v1010.md#images) | No opposite pair of roots for the indicated small strict records. |
| dependency | [Circle formula](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Normalization and integrable logarithms. |
| dependency | [Trace contribution](Yin_C_G0948_v6.md#traces) | Evaluation of the example with a strict decrease. |
| dependency | [Inputs](Yin_C_G0901_v377.md#statement) | The two displayed polynomials. |
| dependency | [Catalogue scope](Yin_C_G0901_v377.md#records) | Their record labels with the previously specified coverage. |
| review | [R2574](../audits/reviews/Yin_R_G2574_v1.md#finding) | Isolated independent review of the entire comparison, both finite tests and both fingerprints with the scope clarification. |

## Current assessment

[Selected decision](#decision-exchange)
