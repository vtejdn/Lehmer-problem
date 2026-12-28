---
author: Yin
---

# Small trace returns and large two-row degrees in the same reciprocal fields

<a id="origin"></a>
## What information about the traces is needed?

This project deduction for Sheng Yin on 28 December 2026 UTC tests the [proposed trace and modular constructions](../strategies/Yin_S_G0037.md#mechanisms) for the [common question](../tasks/Yin_T_G0002_v1.md#contract) through [Yin's participation](../tasks/Yin_T_G0001_v1.md#contract).
The family in [C147 v179](Yin_C_G0147_v179.md#concentration) was used there for sparse power sums.
Here it separates two notions of trace confinement and permits an exact calculation of the largest simultaneous modulus of [C948 v5](Yin_C_G0948_v5.md#statement).
It also separates recovery of the original trace from recovery of the original root.

<a id="statement"></a>
## The comparison

Let \(g\ge 2\) be a power of two, let \(q\ge2\) divide \(g\), and put \(h=g/q,\ d=2g\).
For a root \(\alpha\) of
\[
          P(Z)=Z^{2g}-2Z^{g+1}-2Z^{g-1}+1
\]
write \(x=\alpha^q\), \(\theta_a=\alpha^a+\alpha^{-a}\).
The [family theorem](Yin_C_G0147_v179.md#concentration) gives irreducibility, degree \(d\) at every positive power and \(m(P)\to\log 2\) for the total natural logarithmic Mahler measure.
The following assertions hold.

1. For \(q\to\infty\), \(q=O(\log g)\), uniformly over \(1\le a\le q\), the \(g\) distinct conjugates of \(\theta_a\) satisfy
   \[
     \max_i|\theta_a^{(i)}|\le 2+O(h^{-2}),\qquad
     \sum_{i=1}^g\operatorname{arcosh}\max(1,|\theta_a^{(i)}|/2)
          =O(qh^{-2/3})=o(1).
                                                                    \tag{1}
   \]
   Replacing \(|w|/2\) by \((|w-2|+|w+2|)/4\) in the sum gives \(a\,m(P)\), which diverges at \(a=q\).

2. Use rational functions over \(\mathbb Q\) defined at the argument, with degree the maximum of the two degrees after cancellation.
   The least degree sending \(\theta_q\) to \(\theta_1\) is \(h\).
   For \(1\le j<q\), let \(n_j\) be the least degree sending \(x\) to \(\alpha^j\), as in [C345 v1017](Yin_C_G0345_v1017.md#statement).
   Set \(b_j=2^{v_2(j)}\).
   Then
   \[
         g\ge n_j\ge g-\min\{2h(b_j-1),\,h\min(j,q-j)+\mathbf 1_{j>q/2}\}.
                                                                    \tag{2}
   \]
   In particular \(n_j=g\) for every odd \(j\), and the mean of the \(n_j\) is at least \(g(1-(\log_2 q)/(q-1))\).
   As \(q\to\infty\) the mean is \((1/2-o(1))d\).

3. Fix \(1\le j<q\), and let \(l\ge0\) be an integer.
   Use the support
   \[
              S_l=\{iq,iq+j:0\le i\le l\}.
   \]
   Let \(d\Delta_p\) be the maximum degree of the gcd of \(\bar P\) and a nonzero polynomial supported in \(S_l\) over \(\mathbb F_p\), counting multiplicities.
   For an integer \(Q\ge1\) require, separately at each prime power \(p^b\) exactly dividing \(Q\), a polynomial in \((P,p^b)\subset\mathbb Z[Z]\) on this support with some coefficient prime to \(p\).
   Then
   \[
      d\Delta_2=\min(d,lq+b_j),\qquad
      d\Delta_p\le g+2l+3\quad(p\ \text{odd}).
                                                                    \tag{3}
   \]
   For \(2l+3<g\), the exact largest \(Q\) is
   \[
                             Q_{\max}=2^{\lfloor lq/d\rfloor}.
                                                                    \tag{4}
   \]
   In the range of (1), at every \(l\to\infty\) with \(l=o(d)\), this is \(l^{o(1)}\).
   For every fixed \(\delta>1/2\), the product of primes for which \(\Delta_p\ge\delta\) is then at most two eventually.
   These conclusions are simultaneous in the targets and include lengths with \(lq/d\to\infty\).

<a id="traces"></a>
## Radial information in a trace

For \(u\ne0\) and \(w=u+u^{-1}\), we have
\[
          |w-2|+|w+2|
          =\frac{|u-1|^2+|u+1|^2}{|u|}=2(|u|+|u|^{-1}).
\]
Thus the inverse hyperbolic cosine of one quarter of this sum is \(|\log|u||\).
The full degree at every positive power and reciprocity pair the roots \(\beta\) exactly in inverse pairs under \(\beta\mapsto\beta^a+\beta^{-a}\).
There are \(g\) different values since two arguments with equal trace are equal or inverse.
Summing the identity once per pair with \(u=\beta^a\) gives \(a\,m(P)\).

Write \(\beta=\exp(t+i\phi)\).
By [the annular bound](Yin_C_G0147_v179.md#family), \(|t|\le\log(4)/(g-1)\).
We have
\[
       |\beta^a+\beta^{-a}|^2/4=\cos^2(a\phi)+\sinh^2(at).
\]
This gives the maximum in (1), and each summand is at most \(|at|=O(1/h)\).
It can be positive only if \(|\sin(a\phi)|=O(1/h)\).

Take \(H=\lfloor h^{2/3}\rfloor\) and average over all \(d\) roots.
For \(1\le r<H\) we have \(2ra<g-1\) eventually, so [the initial traces](Yin_C_G0147_v179.md#windows) at \(2ra\) vanish.
Pairing the inverse roots in the real part gives
\[
  \mathbb E[\cosh(2rat)\cos(2ra\phi)]=0,\qquad
  |\mathbb E\cos(2ra\phi)|\ll (r/h)^2 .
\]
Expanding a square now gives
\[
       \mathbb E\left|\frac1H\sum_{b=0}^{H-1} e^{2iba\phi}\right|^2
             \ll H^{-1}+(H/h)^2\ll h^{-2/3}.
\]
On the indicated small-sine set the average inside the absolute value differs from one by \(O(H/h)\), by telescoping the powers of \(e^{2ia\phi}\).
The proportion of this set is therefore \(O(h^{-2/3})\).
Its contribution to the sum is \(O(g h^{-1-2/3})\), proving (1).

Define \(T_0(t)=2,\ T_1(t)=t,\ T_{i+1}(t)=tT_i(t)-T_{i-1}(t)\), so \(T_i(u+u^{-1})=u^i+u^{-i}\).
The equation of the family gives \(2\theta_1=T_h(\theta_q)\).
A rational representation of degree less than \(h\) would yield a nonzero cross difference of degree at most \(2h-1<g\) vanishing at \(\theta_q\).
The leading term of the product with the nonzero denominator precludes the zero polynomial.
This proves the assertion for the trace.

<a id="norm"></a>
## A quadratic norm retaining the degree of the common factor

Let \(k\) be \(\mathbb Q\) or any field \(\mathbb F_p\) of odd characteristic.
With \(s=j\) for \(j\le q/2\) and \(s=j-q\) otherwise, put \(\epsilon=\mathbf 1_{s<0}\).
Write a nonzero test as \(A(Z^q)+Z^s B(Z^q)\), absorbing one factor of \(X\) into \(B(X)\) if \(s<0\).
The degrees in \(X\) are at most \(l+\epsilon\).
Use the free rank two algebra
\[
   R=k[X^{\pm1}],\qquad
   D=R[Z]/(Z^2-tZ+1),\qquad t=(X^h+X^{-h})/2.
\]
Here \(Z\) is invertible.
Imposing \(X=Z^q\) gives precisely \(k[Z^{\pm1}]/(P)\) since \(Z^2-tZ+1\) becomes \(-Z^{1-g}P(Z)/2\).
The determinant of multiplication by \(A+Z^sB\) on \(D\) is
\[
                   N=A^2+T_{|s|}(t)AB+B^2.
\]
Indeed the reciprocal pair of roots of the quadratic gives the two eigenvalues over a splitting field of \(k(X)\).

If \(N\ne0\), the dimension over \(k\) of \(D/(A+Z^sB)\) is the width of \(N\), the difference between its highest and lowest exponents.
To see this, reduce the first column by the Euclidean algorithm over \(R\) to its gcd followed by zero, using invertible row operations.
The two diagonal entries of the resulting triangular matrix multiply to \(N\) up to a Laurent unit.
Projection of the cokernel to the second coordinate modulo the second diagonal entry is onto.
Its kernel is the first coordinate modulo the first diagonal entry since the second diagonal entry is nonzero.
Each quotient has dimension the width of its defining Laurent polynomial, and widths add.
The additional equation \(X=Z^q\) can only decrease this dimension.
The resulting dimension is the degree of the gcd in question because \(P(0)=1\).
Thus the gcd degree is at most
\[
                          2(l+\epsilon)+2h|s|.                       \tag{5}
\]

In characteristic zero or \(p\ge5\), \(t^2-4\) has simple zeros over the algebraic closure.
Indeed \(X^h+X^{-h}=\pm4\) has nonzero solutions, and a simultaneous derivative zero would require \(X^{2h}=1\), since \(h\) is a power of two.
This would give \(\pm2=\pm4\), which is excluded.
Thus \(t^2-4\) is not a square.
The identity
\[
 T_b(t)^2-4=(t^2-4)U_{b-1}(t)^2,\qquad
 U_{b-1}(v+v^{-1})=(v^b-v^{-b})/(v-v^{-1})
\]
holds for \(b\ge1\) by substitution, with \(U_{b-1}\) monic of degree \(b-1\) by the same recurrence starting at \(1,t\).
Consequently \(N=0\) is impossible, since for \(AB\ne0\) it would make \(T_{|s|}(t)^2-4=(2A/B+T_{|s|}(t))^2\).
With one term zero the other square is nonzero.

Over \(\mathbb Q\) a rational return of degree \(l\) gives a test divisible by \(P\).
Equation (5) gives the bound \(n_j\ge g-h|s|-\epsilon\) in (2).
It gives (3) at every odd prime when \(N\ne0\).

In characteristic three, \(t=-(X^h+X^{-h})\), and the quadratic splits with roots \(-X^{\pm h}\).
If \(N=0\), one of \(A+(-X^{\pm h})^sB\) vanishes identically.
The other is nonzero, and has width at most \(2(l+\epsilon)\), since the width of \(B\) plus \(h|s|\) is at most \(l+\epsilon\) by the first identity.
Upon setting \(X=Z^q\), the equations \(Z=-X^{\pm h}\) give the factors \(Z^{g-1}+1\) and \(Z^{g+1}+1\) of \(\bar P\), with product \(\bar P\).
Charge the full degree at most \(g+1\) for the factor corresponding to the zero expression.
For the other factor the map from \(R\) sending \(X\) to \(Z^q\) in its quotient is onto.
Indeed \(\gcd(q,g\pm1)=1\) and \(Z^{g\pm1}=-1\), so a signed power of \(X\) recovers \(Z\).
Thus the gcd contribution there is at most the width of the nonzero expression.
The gcd degree for a product is at most the sum of the two gcd degrees, including common or repeated roots.
This proves the odd prime estimate in (3).

<a id="dyadic"></a>
## Dividing the two rows at two

Modulo two, \(P=(Z+1)^d\).
Set \(v=Z+1\), so \(Z^q=1+v^q\).
A test becomes
\[
               C(1+v^q)+\big((1+v)^j-1\big)B_0(1+v^q),
\]
with \(C,B_0\) arbitrary polynomials of degree at most \(l\).
The first nonzero term of the bracket has degree \(b_j\), by first taking a power of two.
The two possible initial exponents are distinct modulo \(q\).
The greatest order is attained with \(C=0,\ B_0=(X-1)^l\).
This gives the first equality of (3).

Now work integrally in \(\mathbb Z[Z]/(P)\), where \(Z\) is a unit.
Put \(U=Z^g,\ T=Z+Z^{-1}\), so
\[
                         U+U^{-1}=2T .
\]
In each of the two rows write the exponents as \(qi+e\) with \(e=0,s\).
The first index interval is \(0\le i\le l\) and the second is \(\epsilon\le i\le l+\epsilon\).
For a residue \(0\le r<h\), write \(i=r+hk\).
In a nonempty group the column list, with common factor \(Z^{qr+e}\) suppressed, is
\[
              U^a,\ldots,U^{a+K},\qquad m=\lfloor K/2\rfloor .
\]
Replace the list by the two rows
\[
       U^{a+m}(2T)^t\quad (0\le t\le m),\qquad
       U^{a+m+1}(2T)^t\quad (0\le t\le K-m-1).                       \tag{6}
\]
Indeed for increasing \(t\), taking the first entry at that level before the second when both occur, expansion introduces the low endpoint \(a+m-t\) and then the high endpoint \(a+m+1+t\), each with coefficient one.
This also covers \(K=0\).

Divide each column in (6) by \(2^t\) and restore the common factors.
For \(2l+3<g\) the resulting columns are linearly independent modulo two.
To prove this, put \(M=\lfloor l/(2h)\rfloor\), so every \(t\le M\) since \(K\le\lfloor l/h\rfloor\).
Modulo two \(U^2=1\), and each divided column becomes
\[
               Z^{q(r+hb)+e} T^t,\qquad b\in\{0,1\}.
\]
Within each group the two lists occupy opposite parities \(b\).
For each center \(q(r+hb)\) all the Laurent exponents have offsets between \(\min(0,s)-M\) and \(\max(0,s)+M\).
The difference of the extremes is at most \(q/2+2M<q\), so the intervals for the \(2h\) centers are disjoint modulo \(2g\).
Within one interval a relation must be a Laurent polynomial identity \(A_0(T)+Z^s B_1(T)=0\) over \(\mathbb F_2\), since distinct exponents in the interval stay distinct modulo \(2g\).
Replacing \(Z\) by \(Z^{-1}\) and subtracting forces \(B_1=0\), since \(s\ne0\) and substitution of \(Z+Z^{-1}\) is injective by the highest exponent.
Then \(A_0=0\) as well.

The maximum \(t=M\) occurs for the group \(e=r=0\).
Independence modulo two of the divided columns implies that an integral combination of them lies in \(2^b(\mathbb Z[Z]/(P))\) only if each coefficient is divisible by \(2^b\), by induction on \(b\) in the free abelian group.
In the undivided list a coefficient odd at two therefore permits at most \(b=M\), attained by a column with that \(t\) when \(M>0\).
Unimodularity preserves primitivity at two.
All odd primes are excluded by (3) for \(2l+3<g\), proving (4).

<a id="full"></a>
## Almost maximal mean return degree

For arbitrary \(j\) return to the original offsets \(0,j\) and take \(l=g-2h(b_j-1)-1\).
Put \(L=q/2-b_j+1\ge1\), so \(l+1=2hL\).
Every residue group has \(a=0,\ K=2L-1\) and the two lists in (6) both have \(0\le t<L\).
Divide again by \(2^t\) and reduce modulo two.
Since \(U^2=1\) after reduction, the entire family becomes
\[
           Z^{qb+e}T^t,\qquad 0\le b<2h,\quad
                       e\in\{0,j\},\quad 0\le t<L.
\]
Replace the powers of \(Z^q\) by powers of \(Z^q+1=v^q\), an invertible operation.
It suffices to prove independence of the \(2L\) terms at \(b=0\) modulo \(v^q\).
Indeed a relation modulo \(v^d\) would give one modulo \(v^q\) after dividing by \(v^{qb}\) for the least block index with a nonzero coefficient.

In \(\mathbb F_2[v]/(v^q)\) the elements \(T^t,vT^t\), \(0\le t<q/2\), form a basis, since \(T=v^2/(1+v)\) and their orders run from zero to \(q-1\).
Using \(Z^2=TZ-1\) write
\[
                 Z^j=C_j(T)+vU_{j-1}(T)
\]
for a polynomial \(C_j\), with \(U_{j-1}\) as in the quadratic norm argument.
Before truncation, \(U_{j-1}(T)\) has \(T\)-order \(b_j-1\).
Indeed in characteristic two the numerator \(Z^j-Z^{-j}=Z^{-j}(Z^j-1)^2\) has \(v\)-order \(2b_j\), and the denominator \(Z-Z^{-1}\) has order two.
A putative relation \(A(T)+Z^jB(T)=0\) with both degrees less than \(L\) therefore forces \(B=0\).
Otherwise its \(v\)-component would have coefficient \(U_{j-1}(T)B(T)\) of \(T\)-order at most \(b_j-1+L-1=q/2-1\), nonzero in the displayed basis.
Then \(A=0\) too.
This gives independence modulo two after division and hence independence over \(\mathbb Q\) before division.
No return at this target has degree below \(g-2h(b_j-1)\).
For degree \(g\) the two rows have \(2g+2>d\) columns, so a dependence exists, and neither row alone is dependent since \(x\) has degree \(d\).
It gives a rational return.
This finishes (2).

For each \(0\le i<\log_2 q\), exactly \(q/2^{i+1}\) targets have \(b_j=2^i\).
Thus \(\sum_j b_j=(q/2)\log_2 q\), giving the stated mean by (2).
Finally, whenever \(Q_{\max}>1\) in (4), \(l\ge d/q\).
For \(q=O(\log g)\) this gives \(\log l\sim\log d\), while \(\log Q_{\max}\le (l/d)q\log 2=o(\log d)\) if \(l=o(d)\).
The partial test follows directly from (3).

<a id="limits"></a>
## Implication for the proposed upper bounds

The same inputs have trace return degree \(g/q\), root return degree \(g\) at target one, and uniformly small products of moduli in the stated range.
They obey (1) even at all earlier powers.
Thus integrality, full power degrees, reciprocity and the two estimates on trace moduli in (1) alone cannot supply either of the proposed improved two-row estimates in that range.
In fact all odd target degrees are as large as dimension permits.
The exact elliptic expression in the first part measures the loss in replacing the total radial bound by (1).
The family has positive limiting logarithmic measure and fails strict minimality for large \(g\), since the degree-two polynomial \(Z^2-Z-1\) has measure \((1+\sqrt5)/2<2\).
This comparison leaves open an argument using the full radial sum or minimality.
It also leaves open the choice of other input exponents.

## Assessment history

### Decision reciprocal-controls

| Field | Value |
| --- | --- |
| date | 2026-12-28T04:03 |
| status | proved |
| reason | I accept (1) through (4) and the scope of the comparison after the self-review in R2423. The trace degree, the two distinct radial estimates, the split prime and the divided integral bases are checked there. The conclusion concerns an intermediate control family and does not assume that a shrinking sequence exists. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Comparison](#statement) | Trace confinement and recovery, ordinary return degrees and prime power bounds. |
| argument | [Trace calculation](#traces) | The exact radial sum, the weaker sum and trace degree. |
| argument | [Norm](#norm) | Return degree and odd prime tests including multiplicity. |
| argument | [Divided rows](#dyadic) | The partial gcd and exact exponent at two. |
| argument | [Mean](#full) | Long rows, the mean and asymptotic moduli. |
| argument | [Scope](#limits) | Information lost by the weaker hypotheses. |
| dependency | [C147 v179](Yin_C_G0147_v179.md#concentration) | The fixed reciprocal family. |
| dependency | [Family](Yin_C_G0147_v179.md#family) | Full power degrees and annular bound. |
| dependency | [Initial traces](Yin_C_G0147_v179.md#windows) | Vanishing up to degree \(g-2\). |
| dependency | [Limit](Yin_C_G0147_v179.md#measure) | Only convergence of the measure to two. |
| support | [C948 v5](Yin_C_G0948_v5.md#statement) | Prime power convention. |
| support | [C345 v1017](Yin_C_G0345_v1017.md#statement) | Ordinary degrees. |
| review | [R2423](../audits/reviews/Yin_R_G2423_v1.md#finding) | Self-review of this intermediate comparison. |

### Decision independently-reviewed-reciprocal-controls

| Field | Value |
| --- | --- |
| date | 2026-12-28T04:31 |
| status | proved |
| reason | I retain (1) through (4) and the scope of the comparison after checking R2425 against the unchanged argument. The independent review covers the two radial sums, the dyadic and odd prime tests and the mean degree. These examples test the proposed use of trace data on a family of fixed limiting positive measure. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Comparison](#statement) | Trace confinement and recovery, ordinary return degrees and prime power bounds. |
| argument | [Trace calculation](#traces) | The exact radial sum, the weaker sum and trace degree. |
| argument | [Norm](#norm) | Return degree and odd prime tests including multiplicity. |
| argument | [Divided rows](#dyadic) | The partial gcd and exact exponent at two. |
| argument | [Mean](#full) | Long rows, the mean and asymptotic moduli. |
| argument | [Scope](#limits) | Information lost by the weaker hypotheses. |
| dependency | [C147 v179](Yin_C_G0147_v179.md#concentration) | The fixed reciprocal family. |
| dependency | [Family](Yin_C_G0147_v179.md#family) | Full power degrees and annular bound. |
| dependency | [Initial traces](Yin_C_G0147_v179.md#windows) | Vanishing up to degree \(g-2\). |
| dependency | [Limit](Yin_C_G0147_v179.md#measure) | Only convergence of the measure to two. |
| support | [C948 v5](Yin_C_G0948_v5.md#statement) | Prime power convention. |
| support | [C345 v1017](Yin_C_G0345_v1017.md#statement) | Ordinary degrees. |
| review | [R2425](../audits/reviews/Yin_R_G2425_v1.md#finding) | Independent review of the full intermediate comparison and its limits. |

## Current assessment

[Selected decision](#decision-independently-reviewed-reciprocal-controls)
