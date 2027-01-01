---
author: Yin
---

# Denominators of corrections obtained from power traces

<a id="origin"></a>
## From the trace of a power to a correction in the field

On 1 January 2027 UTC I developed this test for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of [the common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [question about integral values](../strategies/Yin_S_G0087.md#mechanism) asks for one correction with small error on the conjugates and small denominator norm.
For power traces \(t_j\) of a unit, the [integrality of the divided trace difference](Yin_C_G0147_v193.md#generating) at \(p=2\) gives \((t_{2k}-t_k)/2\in\mathbb Z\).
Here we interpolate the representatives nearest zero in the parity classes of the shifted differences in a power basis.
On a family of bounded positive measure the error tends uniformly to zero for every choice, while even the smallest logarithmic denominator norm divided by the degree tends to infinity.

<a id="statement"></a>
## Two costs for the same representatives

Let \(P\in\mathbb Z[X]\) be monic and irreducible of degree \(d\ge1\), with \(P(X)=X^d P(1/X)\) and \(\mu=m(P)>0\).
We use the [natural logarithm and Haar probability integral of Den09 v1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For \(F=a\prod_i(X-u_i)\ne0\) the [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) is
\[
 m(F)=\log|a|+\sum_i\log^+|u_i|,\qquad
 \log^+s=\log\max(1,s)\quad(s\ge0).
\]
It includes multiplicities and permits zeros on the circle.
Let \(z\) be a root of \(P\), \(K=\mathbb Q(z)\), \(\mathcal O=\mathcal O_K\) and \(t_j=\operatorname{Tr}_{K/\mathbb Q}(z^j)\).
Thus \(z\) is a nontorsion unit.
The hypotheses hold eventually on every sequence of [strict records](Yin_C_G0933_v35.md#records) with \(\mu\to0\).

For each \(1\le k\le d\) put \(D_k=X^{2k}-X^k\) and
\[
 J_k=\{0\le j<d\mid t_{j+2k}-t_{j+k}\text{ is odd}\},
 \qquad w_k=|J_k|.
\]
Choose \(e_j\in\{-1,1\}\) independently on \(J_k\) and put \(e_j=0\) elsewhere in this window.
For each such choice define
\[
 B_e=\left[P(X)\sum_{j=0}^{d-1}e_j X^{-j-1}\right]_{\ge0},
 \qquad A_e=\frac{\operatorname{rem}_P(D_kP')-B_e}{2},
 \qquad \Delta=|\operatorname{disc}P|.
\]
The brackets retain the nonnegative powers and the remainder has degree below \(d\).
We suppress \(k\) in the subscripts for a fixed choice.
Then \(A_e\in\mathbb Z[X]\), and the unique \(E\in K\) with \(\operatorname{Tr}_{K/\mathbb Q}(Ez^j)=e_j\) throughout the window satisfies
\[
 E=\frac{B_e(z)}{P'(z)},\qquad y=\frac{D_k(z)-E}{2}=\frac{A_e(z)}{P'(z)}.       \tag{1}
\]

Write \(N\) for the absolute ideal norm, \(\operatorname{cont}\) for the positive gcd of integer coefficients and \(\|F\|_1\) for [coefficient length](../audits/literature/JT26/Yin_U001.md#polynomial-conventions).
The denominator ideal \(\mathfrak b_e=\{a\in\mathcal O\mid ay\in\mathcal O\}\) satisfies
\[
 \mathfrak b_e=(P'(z))(P'(z),A_e(z))^{-1},\qquad
 N\mathfrak b_e=\frac{\Delta}{c_e},\qquad
 c_e=\operatorname{cont}_T\operatorname{Res}_X(P,TP'-A_e).              \tag{2}
\]
For \(0<\rho<1\) put \(r=2\rho\) and define
\[
 a_e=\frac1d\sum_{\sigma:K\hookrightarrow\mathbb C}
             \log^+\frac{|\sigma E|}{r},
 \qquad b_e=\frac{\log N\mathfrak b_e}{d}.
\]
Thus \(a_e\) measures the error \(y-D_k(z)/2\) at radius \(\rho\).
For each integer \(q\ge1\) put \(H_q(T)=\operatorname{Res}_X(P,r^qT(P')^q-B_e^q)\).
Then
\[
 0\le \frac{\log\|H_q\|_1}{dq}-\log r-\frac{\log c_e}{d}
          -(a_e+b_e)\le\frac{\log2}{q}.                                \tag{3}
\]
Replacing \(c_e\) by \(\Delta\) and \(a_e+b_e\) by \(a_e\) gives the bounds for the archimedean cost alone.
Both errors remain bounded by \((\log 2)/q\) after taking minima over all \(k,e\).

For \(w_k>0\) every sign choice satisfies
\[
 b_e\ge \frac{\log\Delta}{d}-\log(w_k\|P\|_1)-\frac{d-1}{d}\mu.         \tag{4}
\]
For \(w_k=0\) we have \(a_e=0\) and \(b_e=\log2-o(1)\) uniformly over such \(k\) as \(\mu\to0\).

There is an infinite sequence of powers of two \(n\to\infty\) for which
\[
 P_n(X)=X^{2n}-3X^{n+1}-3X^{n-1}+1                                    \tag{5}
\]
satisfies the hypotheses with \(d=2n\), \(\log(3/2)\le m(P_n)\le\log8\) and \([\mathbb Q(z^j):\mathbb Q]=2n\) for every root \(z\) of \(P_n\) and every \(j\ge1\).
Uniformly over all \(1\le k\le2n\) and all the prescribed choices on these inputs,
\[
 1\le w_k\le10,\qquad
 \max_\sigma|\sigma E|\ll n^{-1/2},\qquad
 b_e\ge\tfrac12\log n-O(1).                                             \tag{6}
\]
In particular every \(a_e\) is zero eventually for each fixed \(\rho\).
For [Lehmer's degree-ten polynomial](#lehmer) all 142 choices have \(N\mathfrak b_e=36497^2\), and \(k=8\), \(e_8=1\) gives \(\max_\sigma|\sigma E|<1/3\).

<a id="trace"></a>
## Interpolation in the power basis

For \(W\in K\) expand at infinity to obtain
\[
 \sum_\sigma\frac{\sigma W}{X-\sigma z}
   =\sum_{j\ge0}\operatorname{Tr}_{K/\mathbb Q}(Wz^j)X^{-j-1}.
\]
Multiplying by \(P\) gives a polynomial of degree below \(d\) whose value at \(u=\sigma z\) is \(P'(u)\sigma W\).
Only the first \(d\) traces contribute to the polynomial part.
Conversely the omitted part in the definition of \(B_e\) is \(O(X^{-1})\) at infinity, so division by \(P\) gives
\[
 \frac{B_e(X)}{P(X)}=\sum_{j=0}^{d-1}e_j X^{-j-1}+O(X^{-d-1}).
\]
The simple fractions on the left have residues \(B_e(u)/P'(u)\), exactly the images of \(E=B_e(z)/P'(z)\).
Comparison with the expansion for \(W=E\) gives the asserted traces.
The evaluations determine \(W\), proving uniqueness.
This is the [power-basis trace pairing](Yin_C_G0901_v400.md#coordinate) for the order \(\mathbb Z[z]\).

Taking \(W=D_k(z)\) gives \(\operatorname{rem}_P(D_kP')\) by evaluation at all \(d\) roots.
The operation taking a trace vector to the polynomial part is integral and linear.
The trace vector of \(W\) agrees with \(e\) modulo two, proving the integrality of \(A_e\) and (1).
In particular \(y\) pairs integrally by trace with \(\mathbb Z[z]\).

<a id="ideals"></a>
## Cancellation in the ring of integers

Use the [integer prime orders and absolute norms](../audits/literature/BGH21/Yin_U001.md#normalization) with \(v_{\mathfrak p}(0)=+\infty\).
At each prime of \(\mathcal O\) the least order required for a multiplier of \(y\) is
\[
 v_{\mathfrak p}(\mathfrak b_e)
   =\max\{0,v_{\mathfrak p}(P'(z))-v_{\mathfrak p}(A_e(z))\}.
\]
This gives the ideal in (2), including at primes above two.
The norm of \((P'(z))\) is \(\Delta\), since multiplying \(P'(u)=\prod_{v\ne u}(u-v)\) over the roots gives the discriminant up to sign.

For a polynomial \(F(X,T)\) the [monic resultant](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) is \(\prod_{P(u)=0}F(u,T)\).
It is the determinant of multiplication by \(F\) modulo \(P\), since evaluation at the distinct roots identifies this operator with the diagonal matrix of the values.
In particular integral coefficients give an integral polynomial in \(T\).

Put \(\mathfrak g=(P'(z),A_e(z))\) and take a splitting field \(L\) of \(P\) over \(\mathbb Q\).
Write \(\sigma\) here for the \(d\) embeddings of \(K\) into \(L\).
The ideal generated in \(\mathcal O_L\) by the coefficients of the resultant in (2) is
\[
 c_e\mathcal O_L
  =\prod_\sigma \bigl(\sigma P'(z),\sigma A_e(z)\bigr)\mathcal O_L.
\]
Indeed the minimum coefficient order is additive on products by the [finite Gauss norm calculation](Yin_C_G0147_v322.md#places).
At each prime divide each linear factor by a coefficient of least order and multiply the resulting nonzero reductions over the residue field.
The product remains nonzero, proving the equality of orders.

By the [extension formulas for ideal norms](Yin_C_G0933_v4.md#weights), each factor on the right has absolute norm \((N\mathfrak g)^{[L:K]}\).
Here each \(\sigma K\) is isomorphic to \(K\), and the [degree sum of ramification indices times residue degrees](../audits/literature/The26b/Yin_U001.md#the26b-u001) applies to \(L/\sigma K\) since the extension is finite separable.
The norm on the left is \(c_e^{[L:\mathbb Q]}\), so \(c_e=N\mathfrak g\).
This proves (2) without requiring \(\mathbb Z[z]=\mathcal O\).

For a lower bound before imposing common signs, at fixed \(k\) set
\[
 L_k=\frac1d\sum_{\mathfrak p\mid(P'(z))}
       \min_e\max\{0,v_{\mathfrak p}(P'(z))-v_{\mathfrak p}(A_e(z))\}
                            \log N\mathfrak p.                          \tag{7}
\]
Minimizing at each prime separately gives \(L_k\le\min_e b_e\).
Even \(L_k=0\) would only guarantee cancellation with possibly different signs at different primes.

<a id="length"></a>
## Estimating both minima by coefficient lengths

The product defining \(H_q\) has leading coefficient of modulus \(\Delta^q r^{dq}\) and roots \((\sigma E/r)^q\) counted over all embeddings.
Consequently
\[
 m(H_q)=q\log\Delta+dq\log r+dq\,a_e.
\]
For a degree-\(d\) polynomial \(F\), integrating the bound \(|F|\le\|F\|_1\) on the circle gives \(m(F)\le\log\|F\|_1\).
Expanding the product of its linear factors gives the reverse estimate
\(\|F\|_1\le |a|\prod_i(1+|u_i|)\le 2^d\exp m(F)\).
These two estimates and (2) prove (3) and its version for \(a_e\).
The same additive error works for the minima because the bounds hold for each member of the same finite set.
For rational \(r>0\) the resultants and lengths before taking logarithms require only rational arithmetic.

<a id="bounds"></a>
## Nonzero representatives and the all-even case

When \(w_k>0\), (1) gives \(E\ne0\).
The identity \(E=D_k(z)-2y\) implies \(\mathfrak b_e E\subseteq\mathcal O\).
The nonzero ideal \(\mathfrak b_e(E)\) has norm at least one, whence
\[
 N\mathfrak b_e\ge\frac{1}{|N_{K/\mathbb Q}(E)|}
   =\frac{\Delta}{|N_{K/\mathbb Q}(B_e(z))|}.
\]
The polynomial \(B_e\) is a sum of \(w_k\) signed truncations, each of length at most \(\|P\|_1\) and degree at most \(d-1\).
Thus \(|B_e(u)|\le w_k\|P\|_1\max(1,|u|)^{d-1}\), giving (4) after multiplication over the roots.

If \(w_k=0\) then \(E=0\), and \(y=z^k(z^k-1)/2\).
Since \(z\) is a unit we have
\[
 N\mathfrak b_e=\frac{2^d}{N(2,z^k-1)},\qquad
 0\le \log2-b_e
 \le \frac{\log|N_{K/\mathbb Q}(z^k-1)|}{d}.
\]
Here \(N(2,z^k-1)\) denotes the norm of the ideal generated by the two entries.
The ideal contains \((z^k-1)\ne0\), which proves the upper bound.
Apply the [complete cyclic norm estimate](Yin_C_G0345_v730.md#statement) to the nontorsion unit \(z^k\) at height \(k\mu/d\le\mu\).
For every integer \(s\ge2\) it bounds the last quotient by \((\log s)/(s-1)+(s+1)\mu/3\), including any powered-field multiplicities.
Taking \(\mu\to0\) first and then \(s\to\infty\) proves the uniform assertion.

<a id="family"></a>
## A reciprocal family with all power degrees preserved

Take \(n=2^m\) with \(m\ge2\) in (5).
Modulo three the polynomial becomes \(X^{2n}+1\), separable since three does not divide \(2n\).
Each root \(v\) satisfies \(v^{4n}=1\) and \(v^{2n}=-1\ne1\), hence has order \(4n\) since \(n\) is a power of two.
The order of three modulo \(4n\) is \(n\).
In fact \(v_2(3^{2^a}-1)=a+2\) for \(a\ge1\), starting with \(3^2-1=8\) and gaining one at each squaring since \(3^{2^a}+1\equiv2\bmod 8\).
Thus the order divides \(n\) and fails to divide \(n/2\).
No power of three is \(-1\) modulo eight.
The [finite-field Frobenius action](../audits/literature/Hun74/Yin_U006.md#hun74-u006) on the roots over \(\mathbb F_3\) therefore has two orbits of size \(n\) exchanged by inversion.

On the unit circle \(P_n(e^{i\theta})/(2e^{in\theta})=\cos(n\theta)-3\cos\theta\) has opposite signs at \(0\) and \(\pi/2\).
The rational monic irreducible factor containing a root on this open arc also contains its complex conjugate, which is its inverse.
Its monic reciprocal shares this root and has the same degree, so the two factors coincide.
The factor and its cofactor are monic integral by [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products), and both have constant term a unit.
The reduction of the factor modulo three has positive degree and contains a full Frobenius orbit and its inverse.
It has degree \(2n\), proving irreducibility over \(\mathbb Q\).

For the extremal root we adapt the [two-factor comparison](Yin_C_G0147_v179.md#family) using
\[
 P_n(X)=(1-3X^{n-1})(1-3X^{n+1})-8X^{2n}.
\]
On \(0\le x\le3^{-1/(n-1)}\) the product decreases strictly from one to zero, while \(8x^{2n}\) increases strictly from zero.
Let \(s\) be the unique point of equality in this interval.
For \(|u|<s\) the reverse triangle inequality gives modulus of the product greater than \(8|u|^{2n}\).
At \(|u|=s\) equality requires both \(u^{n-1}\) and \(u^{n+1}\) to be positive real, forcing \(u=s\) since the exponents are coprime.
By reciprocity \(\alpha=s^{-1}\) is the unique root of largest modulus.
If two distinct conjugates had equal positive powers, [transitivity in the splitting field](../audits/literature/Mil22/readme.md#finite-splitting-field) would transport one of them to \(\alpha\) and the other to a distinct root of the same modulus.
Every positive power thus has \(2n\) distinct conjugates.

From \(\alpha^n+\alpha^{-n}=3(\alpha+\alpha^{-1})\) we get \(\alpha^{n-1}<6\).
Hence every root \(u\) satisfies \(\max(|u|,|u|^{-1})^{n-1}<6\).
The coefficient length gives \(m(P_n)\le\log8\).
For a root \(z\), the nonzero \(z^{2n}+1=3(z^{n+1}+z^{n-1})\) belongs to \(3\mathcal O\), so
\[
 3^{2n}\le |N_{K/\mathbb Q}(z^{2n}+1)|
          \le 2^{2n}\exp(2n\,m(P_n)).
\]
This gives the lower bound in the statement.

<a id="parity"></a>
## The supports of the actual trace differences

Modulo two we have
\[
 \overline P_n=(1+X^{n-1})(1+X^{n+1}).
\]
Reducing the [power-trace series](Yin_C_G0147_v193.md#generating)
\(\sum_{j\ge1}t_jX^j=-XP_n'(X)/P_n(X)\), valid by reciprocity and the product over the roots, gives
\[
 t_j\equiv \mathbf{1}_{n-1\mid j}+\mathbf{1}_{n+1\mid j}\pmod2\qquad(j\ge1).
\]
Both exponents are odd.
In a window of \(2n\) consecutive indices there are at most three multiples of \(n-1\) and at most two multiples of \(n+1\).
The two shifted windows therefore give \(w_k\le10\).

Each factor of \(\overline P_n\) is separable, and their only common root is one.
Let \(U\) consist of all their roots other than one over a splitting field in characteristic two.
The reduced power sums equal \(\sum_{\lambda\in U}\lambda^j\), since the common root occurs twice.
This also follows by expanding the same logarithmic derivative in linear factors, using inversion invariance of \(U\).
If \(w_k=0\) then
\[
 \sum_{\lambda\in U}(\lambda^{2k}-\lambda^k)\lambda^j=0
           \qquad(0\le j<2n).
\]
Taking \(0\le j<|U|\) already forces every coefficient to vanish, since polynomials of degree below \(|U|\) interpolate arbitrary values at the distinct nodes.
Thus \(\lambda^k=1\) on \(U\), also true at one.
Both \(X^{n-1}-1\) and \(X^{n+1}-1\) then divide \(X^k-1\) over the residue field.
Reducing \(X^k-1\) modulo each binomial shows \(n-1\mid k\) and \(n+1\mid k\).
Their product \(n^2-1>2n\) divides \(k\), a contradiction.

<a id="derivative"></a>
## A lower bound for the derivative at every root on a subsequence

Put \(\theta_0=\arccos(1/3)\).
The number \(\theta_0/\pi\) is irrational, since otherwise the sum of a root of unity and its inverse would make \(2/3\) a rational algebraic integer.
For infinitely many \(n=2^m\) we have
\[
 |\sin(n\theta_0)|\ge1/\sqrt2.
\]
Indeed whenever the distance of \(n\theta_0/\pi\) from the nearest integer is below \(1/4\), doubling \(n\) doubles this positive distance.
It cannot stay below \(1/4\) forever.

On these indices we claim \(\min_{P_n(u)=0}|P_n'(u)|\gg\sqrt n\).
At a root,
\[
 u^{1-n}P_n'(u)=n(u^n-u^{-n})-3(u-u^{-1}).
\]
If the bound failed, a subsequence of roots with \(|P_n'(u)|=o(\sqrt n)\) would satisfy \(u^n-u^{-n}=o(n^{-1/2})\) by the annular bound.
Using the equation of the root gives
\[
 9(u+u^{-1})^2-4=(u^n-u^{-n})^2=o(1/n).
\]
Multiplication by \(u^2\) gives the value of a fixed quartic with four simple zeros \(w=\pm e^{\pm i\theta_0}\).
Pass to a convergent subsequence in the annulus with limit one such \(w\).
The other three linear factors stay bounded away from zero, so \(u-w=o(1/n)\).
Factoring the difference of \(n\)-th powers and using \(\max(|u|,|u|^{-1})^{n-1}<6\) gives \(u^n-w^n=o(1)\) and \(u^{-n}-w^{-n}=o(1)\).
This contradicts \(|w^n-w^{-n}|=2|\sin(n\theta_0)|\ge\sqrt2\).

Since \(w_k\le10\), \(\|P_n\|_1=8\) and \(\max(1,|u|)^{2n-1}\le6^3\), the estimate in [the proof of (4)](#bounds) gives \(|B_e(u)|=O(1)\) uniformly.
Division by the derivative proves the asserted bound on every conjugate of \(E\).
Since \(w_k>0\), the same proof gives \(N\mathfrak b_e\ge1/|N_{K/\mathbb Q}(E)|\), proving (6).

<a id="lehmer"></a>
## An exact check in degree ten

Take
\[
 P=X^{10}+X^9-X^7-X^6-X^5-X^4-X^3+X+1.
\]
We use the [degree-ten irreducibility and root locations](Yin_C_G0399_v1.md#lehmer-infinite-core-proof) and compare with the [polynomial discriminant](Yin_C_G0399_v1.md#lehmer-compact-complete-enumeration).
The [exact computation](../computations/programs/Yin_J_G0225/readme.md#control) constructs the traces by multiplication modulo \(P\), takes all 142 choices over \(1\le k\le10\), and gives
\[
 \Delta=36497^2=1332031009,\qquad
 \prod_{k,e} N_{K/\mathbb Q}(B_e(z))\equiv807069879\pmod\Delta,
 \qquad \gcd(807069879,\Delta)=1.
\]
Thus no prime ideal containing \(P'(z)\) contains any of the \(B_e(z)\), since the underlying rational prime would divide both norms.
A prime ideal containing \(P'(z)\) and \(A_e(z)\) would contain \(B_e(z)=D_k(z)P'(z)-2A_e(z)\).
This proves \(N\mathfrak b_e=\Delta\) for every choice by (2).

The same computation gives \(J_8=\{8\}\) and \(B_e=X+1\) for \(e_8=1\).
Write
\[
 -\operatorname{Res}_X(P,TP'-X-1)=\sum_{j=0}^{10}c_j T^{10-j}.
\]
The [determinant evaluations](../computations/programs/Yin_J_G0225/readme.md#control) at the eleven integers from zero through ten give \(c_0=\Delta\) and \(\sum_{j=1}^{10}3^j|c_j|=743646186<c_0\).
At \(|T|\ge1/3\) the leading term strictly dominates the sum of the moduli of all other terms.
The roots are exactly the ten images of \(E\) counted with multiplicity.
This proves the radius bound and gives \(a_e=0\) already for \(\rho=1/6\).

<a id="limits"></a>
## What the tests leave open

For the proposed supply one needs \(a_e+b_e\to0\) for a common choice on every shrinking sequence of strict records at some fixed \(0<\rho<1\).
The all-even case cannot do this.
For the remaining exponents (7) gives the necessary condition \(\min_{k:w_k>0}L_k\to0\), with an empty minimum interpreted as \(+\infty\).
A positive lower bound for this minimum along a subsequence would exclude the supply on that sequence.
The finite example and (6) show how the archimedean error can vanish while the denominator cost persists.
Their measures stay bounded away from zero.
Whether strict minimality and shrinking total measure force sufficient cancellation for signs giving small archimedean error remains open here.

## Assessment history

### Decision nearest-representatives

| Field | Value |
| --- | --- |
| date | 2027-01-01T03:57 |
| status | proved |
| reason | I accept the statements and controls after R3156 and R3157. The content has to use the numerator of the correction, including the division at two. The all-even estimate and the nonzero examples distinguish the size of the trace representatives from the norm at finite places. J225 and the separate determinant checks give the same obstruction for all 142 choices of the degree ten example. No control with positive limiting measure supplies a shrinking sequence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1021 v6](#statement) | The coefficient test of both costs on the same representatives, the all-even bound, the uniform nonzero controls and the degree ten example. |
| argument | [Interpolation](#trace) | Power moments and the integral numerator. |
| argument | [Denominator ideal](#ideals) | The resultant content and absolute norm in the maximal order. |
| argument | [Length test](#length) | The approximation of the two costs including after minimization. |
| argument | [Denominator bounds](#bounds) | The estimates for nonempty and empty supports. |
| argument | [Reciprocal example](#family) | Irreducibility, power degrees and the annulus. |
| argument | [Actual supports](#parity) | Parity and nonvanishing throughout the window. |
| argument | [Conjugate estimates](#derivative) | The simultaneous upper bound on the error and lower bound on denominator norm. |
| argument | [Degree ten](#lehmer) | All choices and one explicit small error. |
| argument | [Scope](#limits) | The missing simultaneous upper bounds on records. |
| dependency | [C147 v193](Yin_C_G0147_v193.md#generating) | The integral difference of traces. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The logarithm convention. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | The one variable integral. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records on a shrinking sequence. |
| dependency | [JT26](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) | Coefficient length and monic resultant. |
| dependency | [C901 v400](Yin_C_G0901_v400.md#coordinate) | Power basis pairing. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Finite valuations and ideal norms. |
| dependency | [C147 v322](Yin_C_G0147_v322.md#places) | Multiplicativity of the finite Gauss norm. |
| dependency | [C933 v4](Yin_C_G0933_v4.md#weights) | Extension of norms. |
| dependency | [The26b](../audits/literature/The26b/Yin_U001.md#the26b-u001) | Degree identity with ramification. |
| dependency | [C345 v730](Yin_C_G0345_v730.md#statement) | The complete cyclic norm estimate. |
| dependency | [Hun74 U006](../audits/literature/Hun74/Yin_U006.md#hun74-u006) | Frobenius over a finite field. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Gauss lemma on monic factors. |
| dependency | [C147 v179](Yin_C_G0147_v179.md#family) | Comparison at the smallest modulus root. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) | Transitivity and power degrees. |
| dependency | [C399 v1](Yin_C_G0399_v1.md#lehmer-infinite-core-proof) | The degree ten polynomial and its roots. |
| dependency | [C399 v1](Yin_C_G0399_v1.md#lehmer-compact-complete-enumeration) | Discriminant check. |
| dependency | [J225](../computations/programs/Yin_J_G0225/readme.md#control) | Every allowed support and sign and the witness polynomial. |
| review | [R3156](../audits/reviews/Yin_R_G3156_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3157](../audits/reviews/Yin_R_G3157_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-nearest-representatives)
