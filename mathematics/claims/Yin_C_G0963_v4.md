---
author: Yin
---

# Repeated zeros in arithmetic progressions and the number of pole tests needed for finiteness

<a id="origin"></a>
## Two restrictions on the choice of a zero

In draft D115 I investigated the [construction in S49](../strategies/Yin_S_G0049.md#poles) for Sheng Yin on 29 December 2026 UTC as a research delegate under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The first restriction concerns actual repeated zeros.
After removing the common divisor of the frequencies, it bounds the degree in terms of the length of an arithmetic progression containing them, independently of its first term and common difference.
The second restriction concerns varying the candidate after choosing a modulus.
It gives a threshold for the number of [pole tests of C963 v3](Yin_C_G0963_v3.md#poles) sufficient to leave only finitely many monic candidates of a given degree and constant term.
At the boundary there are false candidates for every modulus, even if the support and signs are chosen first.

<a id="progression"></a>
## Degree loss for an arbitrary translate and step

Take distinct positive integers \(n_1<\cdots<n_s\), \(s\ge2\), nonzero integer weights \(c_i\) and signs \(\epsilon_i\).
Put
\[
 J(z)=\sum_{i=1}^s c_i\frac{z^{n_i}-\epsilon_i}{z^{n_i}+\epsilon_i},
 \qquad h=\gcd_i n_i,\qquad
 n_i/h=a+g u_i,\qquad 0=u_1<\cdots<u_s .
\]
Here \(a,g\) are positive integers and the \(u_i\) are integers.
One may take \(g=\gcd_{i>1}(n_i-n_1)/h\) to minimize the last position.
In every case \(\gcd(a,g)=1\).
If \(J\) has a zero of order at least \(k\ge2\) at a nonzero \(\alpha\) of infinite multiplicative order, let \(P\) denote the minimal polynomial of \(\beta=\alpha^h\).
Then
\[
                 (k-1)\deg P\le 2s\sum_i u_i\le 2s^2u_s .            \tag{1}
\]
For \(h=1\) this bounds the degree of the zero itself.
The change \(t=z^h\) preserves the order of the zero since its derivative there is nonzero.
It suffices to treat the sum in the variable \(t\) with frequencies \(a+g u_i\).

### A polynomial with no repeated factor of positive degree in the second variable

Put
\[
 F(X,Y)=\sum_i c_i(YX^{u_i}-\epsilon_i)
                    \prod_{j\ne i}(YX^{u_j}+\epsilon_j).
\]
Replacing \(X,Y\) by \(t^g,t^a\) gives the cleared sum.
For \(0\le l\le s\) set
\[
 U_l=\sum_{i\le l}u_i,\qquad b_l=2\sum_{i\le l}c_i-\sum_i c_i .
\]
The coefficient of \(X^{U_l}Y^l\) is \(b_l\prod_{j>l}\epsilon_j\), because the first \(l\) positions uniquely minimize the sum of \(l\) positions.
No consecutive \(b_l\) vanish since their differences are \(2c_i\).
If \(0<l<s\) and \(b_l=0\), every remaining term of \(Y\)-degree \(l\) has \(X\)-degree at least \(U_l+u_{l+1}-u_l\).
This is strictly above \((U_{l-1}+U_{l+1})/2\).
A missing endpoint coefficient removes that whole \(Y\)-degree.

For any real \(v\), retain the terms of least weight \(i-vj\) in a polynomial in \(X^iY^j\).
In \(F\) only the points \((l,U_l)\) with \(b_l\ne0\) can contribute.
In the list of points with \(b_l\ne0\), the slopes between consecutive points increase strictly, since each is the average of a successive disjoint block of the increasing \(u_i\).
Thus the least terms consist of one monomial or a binomial with distinct \(Y\)-degrees.
The same is true of \(G=F/Y^j\), where \(j\) is the smallest \(Y\)-degree occurring in \(F\).

Least terms multiply, as the product of two nonzero polynomials is nonzero.
If a square of an irreducible polynomial of positive \(Y\)-degree divided \(G\) in \(\mathbb C[X,Y]\), that polynomial would contain at least two distinct \(Y\)-degrees, since \(Y\nmid G\).
For some \(v\) its least terms would have at least two \(Y\)-degrees, by varying \(v\) from a large negative to a large positive value.
At \(X=1\) these least terms have a nonzero complex root in \(Y\), since each \(Y\)-degree occurs at most once.
This would give a repeated nonzero root of a monomial or binomial at \(X=1\), which is impossible in characteristic zero.

### The differential operator and the determinant

Define \(\Delta=gX\partial_X+aY\partial_Y\).
The polynomials \(G,\Delta G\) are relatively prime in \(\mathbb C(X)[Y]\).
Indeed, by [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products), a common factor gives an irreducible \(Q\in\mathbb C[X,Y]\) of positive \(Y\)-degree dividing both.
The preceding square argument and the product rule imply \(Q\mid\Delta Q\).
Total degrees then force \(\Delta Q=\lambda Q\) for a scalar \(\lambda\).
Every term \(X^iY^j\) of \(Q\) has \(gi+aj=\lambda\).
The polynomial \(Q(1,Y)\) has at least two terms and has a nonzero root \(b\).
It follows that \(F(t^g,bt^a)\) vanishes identically.
After division by the denominators the corresponding rational sum has constant term \(-\sum_i c_i\) at zero and coefficient \(2b c_1/\epsilon_1\ne0\) at \(t^a\), a contradiction.

For every nonzero \(x\) of infinite multiplicative order, \(G(x,Y)\) is a nonzero polynomial.
Indeed the points \(-\epsilon_i x^{-u_i}\) are distinct and only summand \(i\) of \(F\) survives at the corresponding point, with nonzero value.
In particular \(m=\deg_Y G\) is positive if a zero as in (1) exists.
Also \(\deg_Y\Delta G=m\) since all terms of positive \(Y\)-degree have positive weight \(gi+aj\).

Over \(\mathbb C[X]\) take the square matrix of
\[
 (A,B)\longmapsto AG+B\Delta G,\qquad
 \deg_Y A,\deg_Y B<m,\qquad \deg_Y(AG+B\Delta G)<2m.
\]
It is invertible over \(\mathbb C(X)\) by relative primality and the degree bounds.
Its determinant has \(X\)-degree at most \(2m\sum_i u_i\).
This degree equals the complex dimension of its cokernel.
Indeed, Euclidean row and column operations diagonalize the matrix over \(\mathbb C[X]\), reducing the degree of a nonzero pivot whenever it fails to divide an entry of its row or column and clearing that row and column once it does.
The operations change the determinant by a nonzero scalar, and each diagonal entry gives a quotient of dimension equal to its degree.

### Recovering all \(k-1\) copies

Specialize \(X=t^g,\ Y=t^a\) in
\[
                  R=\mathbb C[t]/(P(t)^{k-1}) .
\]
Since the denominators and \(t\) do not vanish at \(\beta\), the rational polynomial \(G(t^g,t^a)\) is divisible by \(P^k\) by conjugacy and separability.
The specialization of \(\Delta G\) is its derivative multiplied by \(t\).
Thus evaluation induces a \(\mathbb C[X]\)-linear map from the cokernel to \(R\).
The following argument for surjectivity adapts the [evaluation argument in C963 v2](Yin_C_G0963_v2.md#collision) to a multiple zero.

In the quotient \(R/(X-x)R\), only \(x\) that are \(g\)-th powers of roots of \(P\) can contribute.
Such \(x\) have infinite order, and \(t^g-x\) has simple roots.
The quotient therefore consists of independent evaluations at the distinct roots \(t\) of \(P\) with \(t^g=x\).
Their values \(t^a\) are distinct by \(\gcd(a,g)=1\), and all are roots of the nonzero \(G(x,Y)\).
There are at most \(m\) of them, so \(1,Y,\ldots,Y^{m-1}\) span this quotient by interpolation.
If the evaluation map missed any part of \(R\), multiplication by \(X\) on the nonzero finite-dimensional quotient by its image would have an eigenvalue \(x\), contradicting surjectivity modulo \(X-x\).
The dimension of \(R\) is \((k-1)\deg P\), proving (1).

In fact, for the sum in the variable \(t\), the bound holds with the left side replaced by
\[
                \sum_P (k_P-1)\deg P ,
\]
over all distinct irreducible nontorsion factors with multiplicities \(k_P\ge2\).
Use \(\prod_P P^{k_P-1}\) in place of \(P^{k-1}\) in \(R\).
Both specializations still vanish in \(R\), and the same interpolation works because every fiber still consists of distinct evaluations among the roots of \(G(x,Y)\).
The determinant itself annihilates this quotient by the adjugate identity, so its specialization at \(X=t^g\) is divisible by the displayed product of powers.

<a id="cost"></a>
### Consequences for low cost

Write \(B=\sum_i |c_i|\).
The [measure bound in C963 v1](Yin_C_G0963_v1.md#criterion) applies to the sum after removing \(h\), since a summand with \(\epsilon_i=1\) uses \(2W_{2n}-W_n\) at its reduced frequency \(n\), and one with \(\epsilon_i=-1\) uses \(W_n\).
The coefficient of \(t^a\) is nonzero, so the resulting sum is nonzero.
Thus \(m(P)\le 2\log(3\sqrt2 B)/k\) for the primitive integral normalization.
Combining (1) with [Voutier's Corollary 2](../audits/literature/Vou96/Yin_U001.md#height) gives
\[
 k\ \ll\ \log(2B)\left[\log\left(3+\frac{6s\sum_i u_i}{k-1}\right)\right]^3 .       \tag{2}
\]
For degree one use \(m(P)\ge\log 2\).
Consequently if both \(u_s\) and \(B\) are polynomially bounded in \(k\), no such sequence exists as \(k\to\infty\), even with arbitrarily large translations and steps.
For unrestricted positions, (2) still permits \(\log B=o(k)\).

<a id="threshold"></a>
## How many poles suffice to make the candidates finite?

Use the [odd frequencies and signs of C963 v3](Yin_C_G0963_v3.md#poles).
Thus \(S\) is a finite set of odd positive integers with even positive cardinality, each \(c_n=\pm1\), and
\[
 H(z)=\sum_{n\in S}c_n\frac{z^n-1}{z^n+1},\qquad
 D=\operatorname{lcm}_{n\in S}(z^n+1),\qquad E=DH .
\]
For \(d\) dividing some frequency write \(I_d=\{n\in S:d\mid n\}\), \(L_d=\operatorname{lcm}_{n\in I_d}n\) and \(s_d=\sum_{n\in I_d}c_n L_d/n\).
The true poles are the primitive \(2d\)-th roots for \(s_d\ne0\).
Let \(p\) count them, and put \(\delta=\min S\) if \(\sum_n c_n=0\) and \(\delta=0\) otherwise.
The order of \(H\) at zero is \(\delta\) by the Taylor expansion, and its order at infinity is the same since \(H(1/z)=-H(z)\).
After canceling the other denominator factors the numerator has degree \(p-\delta\) and vanishes to order \(\delta\) at zero.
It also vanishes to order \(\nu\ge1\) at one.
Hence an irreducible nontorsion factor of degree \(r\) occurring at least \(k\) times in \(E/2\) must satisfy
\[
                           kr\le p-2\delta-\nu .                        \tag{3}
\]

Select any collection of whole orbits of true poles with a total of \(w\) points.
For each selected orbit require
\[
         P^k\mid s_d\quad\text{in } A_d=\mathbb Z[z]/(\Phi_{2d}).       \tag{4}
\]
This is necessary for \(P^k\mid E/2\) by the [pole value formula](Yin_C_G0963_v3.md#poles).
Fix \(S\), the signs and \(k\ge1\).
Among monic integral \(P\) of degree \(r\ge2\) with \(P(0)=\pm1\), the tests (4) leave only finitely many candidates if
\[
                                w>3r/2-2 .                            \tag{5}
\]
The condition counts individual points in the selected orbits.
If \(P\) is reciprocal of degree \(2e\), it suffices to have at least \(\lfloor3e/2\rfloor\) distinct traces \(\xi+\xi^{-1}\) among the selected points.
The number of traces is \((w+\mathbf 1_{\{-1\text{ selected}\}})/2\).
Apart from the orbit of \(-1\), whole orbits have even cardinality by inverse pairing.
A strict inequality in (5) may thus require adding more than one point when whole orbits must be used.

<a id="groups"></a>
### The multiplicative groups in the interpolation equations

In \(A_d\), (4) puts the principal ideal of \(P\) between \((s_d)\) and \(A_d\), so there are only finitely many possibilities since \(A_d/(s_d)\) is finite.
All the complex evaluations of \(P\) on this orbit are nonzero.
Two such elements generating the same ideal differ by a unit, since multiplication by either is injective by evaluation at the distinct roots of \(\Phi_{2d}\).
Fix one choice of ideals and one representative per ideal.
The simultaneous evaluation tuples therefore lie in one translate of the product of the evaluated unit groups.

This product has finite rank, at most \(w\).
Indeed the coordinatewise logarithms of absolute values map it into \(\mathbb R^w\) with only finitely many preimages of any bounded set.
This follows by interpolating the integral polynomial representatives of degree below \(\deg\Phi_{2d}\) on each orbit.
Take a maximal real linearly independent subset of the image.
Subtracting integer combinations of these vectors reduces the image to a bounded parallelepiped containing only finitely many image points.
Thus their span over the integers has finite index in the image, and the kernel is finite.
Also the absolute product of the evaluations on each orbit is fixed once the ideal is fixed, because multiplication by a unit has determinant \(\pm1\) on the integral power basis.

### Interpolation with a fixed leading coefficient

Use either of the following two representations of the unknown polynomial \(f\) at the indicated nodes \(x\).
Here \(V\) has degree less than \(t\), and \(l=\deg f\).

| Case | \(x\) | \(f(x)=f_0(x)+b(x)V(x)\) | \(l\) | \(t\) |
| --- | --- | --- | --- | --- |
| General, for each fixed constant \(c=\pm1\) | \(\xi\) | \(P(x)=x^r+c+xV(x)\) | \(r\) | \(r-1\) |
| Reciprocal | \(\xi+\xi^{-1}\) | \(f(x)=x^e+V(x)\), where \(P(z)=z^e f(z+z^{-1})\) | \(e\) | \(e\) |

The trace representation follows by pairing opposite powers after division by \(z^e\), using \(C_0=2,\ C_1=x,\ C_{j+1}=x C_j-C_{j-1}\) for \(C_j(z+z^{-1})=z^j+z^{-j}\).
In both cases \(b(x)\ne0\) at the nodes.
Each node value is an evaluation of \(P\) times a fixed nonzero scalar, choosing one lift per trace.

Choose exactly \(L=t+\lfloor l/2\rfloor\) distinct nodes from the tested orbits, as permitted by the stated bounds.
For the general case this is \(\lfloor3r/2\rfloor-1\).
Adjoin a coordinate \(y_*=1\) to the node values \(y_i=f(x_i)\).
The requirement that \((y_i-y_*f_0(x_i))/b(x_i)\) interpolate to degree less than \(t\) is a system of \(\lfloor l/2\rfloor\) homogeneous linear relations, using \(t\) fixed nodes to interpolate at each remaining node.
Each relation has at most \(t+2\) nonzero terms.

In each relation partition its nonzero terms into minimal vanishing subsums.
There are finitely many partitions.
For any block of \(j+1\) terms, divide by the negative of one term and absorb all fixed scalars into the coefficients.
The \(j\) ratios of variable factors belong to the image of the **same** product of unit groups under coordinate ratios and projection, with the extra coordinate equal to one.
Thus their tuple rank is at most \(w\).
By minimality the equation with right side one is nondegenerate.
The [Evertse–Schlickewei–Schmidt theorem](../audits/literature/ESS02/Yin_U001.md#ess-exact-counting-bound) bounds its number of ratio tuples by
\[
                       \exp\big((6j)^{3j}(w+1)\big) .
\]
Fix a partition and all its block ratios in each relation.
Join coordinates belonging to a common block, allowing isolated coordinates as singleton components.
Ratios inside each connected component are fixed.
The vector restricted to any one component and set to zero elsewhere still satisfies every relation, since each retained block sums to zero.

The component of \(*\) therefore gives a monic polynomial of degree \(l\) vanishing at all nodes outside that component.
There are at most \(l\) such nodes.
Each other component gives a nonzero polynomial \(bV\) vanishing at every node outside it.
Since \(b\) has no zero there, at most \(t-1\) nodes lie outside this component, so it has at least \(L-t+1\) nodes.
Since \(2(L-t+1)>l\), at most one other component exists.
If there is none, interpolation determines \(P\).

Otherwise one scalar multiplying the remaining component determines every coefficient by affine interpolation.
Choose a tested orbit containing a node in that component.
The product of \(P(\xi)\) over the **entire** orbit is a nonconstant polynomial in the scalar, since each factor is affine, at least one varies and none vanishes identically for a realized choice.
This includes the evaluations omitted when choosing the \(L\) nodes.
The product is a fixed integer up to sign by the ideal choice, so there are at most \(2\varphi(2d)\) scalar values.
This proves finiteness.

<a id="bridge"></a>
### The order of the quantifiers for congruences

For fixed \(S\), signs and \(k\ge2\), impose (3) and all tests (4) on monic irreducible nontorsion \(P\) with \(P(0)=\pm1\).
These choices satisfy (5) since \(p\ge kr\).
It follows that there is such an integral divisor \(P^k\mid E/2\) if and only if for arbitrarily large integers \(M\) one can choose such a \(P=P_M\) with
\[
                    P^k\mid E/2\quad\text{in }(\mathbb Z/M\mathbb Z)[z].       \tag{6}
\]
Indeed a single \(P\) must recur for unbounded \(M\), and the remainder from monic division must then vanish over the integers.
One fixed prime's unbounded powers suffice.
The same reasoning applies to a finite union of choices of degree and tested orbits satisfying the corresponding threshold, even if the choices depend on \(M\).
For a common upper bound on the degree one may use (5) at that upper bound.
The data \(S\), signs and \(k\) must be fixed before allowing \(M\) to grow in this argument.

This proves a restriction on the pole tests alone without a coefficient bound.
It supplies no explicit bound for a sufficient modulus.
For actual divisibility, [C963 v1](Yin_C_G0963_v1.md#criterion) already gives a finite search by bounding the absolute coefficient of \(z^i\) by \(\binom ri\exp(2\log(3\sqrt2 |S|)/k)\) via the elementary symmetric functions.

<a id="boundary"></a>
## False candidates at the threshold

For all sufficiently large integers \(k\) let \(m\) be the largest power of five at most \(k\), and set
\[
 b=2m-1,\qquad v=3m+1,\qquad R=mv,\qquad r=4m.
\]
We will choose \(S\), signs and a collection of whole true pole orbits before the modulus is given.
The collection has
\[
                    w=6m-2=3r/2-2
\]
points and \(3m-1\) traces.
For every \(M\ge2\) there are infinitely many distinct monic irreducible reciprocal \(P\) of degree \(r\) with \(P(0)=1\) that satisfy (3), are units at every chosen orbit and satisfy (6).
Nevertheless no nonzero nontorsion point has multiplicity \(k\) or more over characteristic zero for this \(H\).
Thus the strict threshold in (5) is sharp as a general count, also among reciprocal candidates, along unbounded degrees.
For these same data one further tested point would suffice in (5), and the orbit of \(-1\) will be available.
This does not assert that every smaller collection gives infinitely many candidates.

### The two sets of poles

Take the roots of
\[
 A(z)=\Phi_{10m}(z)=z^{4m}-z^{3m}+z^{2m}-z^m+1,\qquad
 B(z)=\frac{z^b+1}{z+1}.
\]
Indeed \(A=(z^{5m}+1)/(z^m+1)\) since \(m\) is a power of five.
The roots of \(B\) have orders \(2d\) for \(d\mid b,\ d>1\).
The roots of \(A\) and \(B\) are disjoint and exclude \(\pm1\), giving the counts above.
Each polynomial is a unit on every orbit of the other.
For \(B\) on the first orbit use \(y=-z\) of order \(5m\) and \(B=(1-y^b)/(1-y)\).
For \(A\) on the second use \(y=-z^m\) of order \(d\) and \(A=(1-y^5)/(1-y)\).
The exponent is coprime to the order in each case.
For order \(q>1\), the inverse of \((1-y^u)/(1-y)\) is \(\sum_{i=0}^{j-1}y^{ui}\) with \(uj\equiv1\bmod q\), \(j>0\).
The identities hold in the integral orbit rings by monic division.

Let \(\rho=(1+\sqrt5)/2,\ \rho'=1-\rho\).
For \(j\in\mathbb Z\) define integers \(a_j,b_j\) by \(\rho^j=a_j\rho+b_j\), possible since \(\rho^2=\rho+1\) and \(\rho^{-1}=\rho-1\).
Set
\[
 T=z^m+z^{-m},\qquad
 P_j(z)=A(z)-z^{m+1}B(z)(a_j T+b_j).                                \tag{7}
\]
The perturbation has exponents between \(1\) and \(4m-1\) and is symmetric about \(2m\).
Thus \(P_j\) is monic reciprocal of degree \(r\) with constant term one.
On the first orbit \(T^2-T-1=z^{-2m}A(z)=0\), so \(a_j T+b_j=T^j\) is a unit.
On the remaining orbits \(P_j=A\).
Hence all selected values are units.

For each \(M\ge2\), the image of \(\rho\) is a unit of finite order in the finite ring \(\mathbb Z[\rho]/M\mathbb Z[\rho]\).
Taking \(j\equiv-1\) modulo that order makes \(P_j\equiv P_{-1}\pmod M\) coefficientwise since \(1,\rho\) are an integral basis of the indicated additive group before reduction.
Here the decisive identity is
\[
 P_{-1}=A+z^{m+1}B(1-T)
        =\frac{(1-z^m)(1-z^{v})}{z+1}.                               \tag{8}
\]
Indeed multiplying by \(z+1\) and expanding gives \(1-z^m-z^{3m+1}+z^{4m+1}\).

### Irreducibility of the lifts

For fixed \(m\) let \(j\to+\infty\).
Then \(a_j=(\rho^j-(\rho')^j)/(\rho-\rho')\to+\infty\) and \(b_j/a_j\to-\rho'\).
In the trace variable \(x=z+z^{-1}\), the monic polynomial \(z^{-2m}P_j(z)\) of degree \(2m\), divided by \(a_j\), tends coefficientwise to
\[
                  -z^{1-m}B(z)(C_m(x)-\rho') .
\]
This polynomial in \(x\) has degree \(2m-1\) and negative leading coefficient.
The \(m-1\) traces of roots of \(B\) are simple interior roots in \((-2,2)\).
The equation \(z^m+z^{-m}=\rho'\) gives \(2m\) distinct points of the unit circle, by solving for \(z^m\) first, hence \(m\) distinct traces there.
They belong to the first orbit, so the two sets of traces are disjoint.
Sign changes at the endpoints of small disjoint intervals about these simple roots give \(2m-1\) interior roots for large \(j\).
At any fixed \(x>2\) the limit is negative, so monicity before division gives a final real root tending to \(+\infty\).
Thus \(P_j\) has exactly two roots off the circle, a positive root tending to infinity and its inverse.

As in [the irreducible lift in C963 v3](Yin_C_G0963_v3.md#construction), a reducible \(P_j\) would have a nonconstant monic integral factor missing the large root by the [monic factor property](../audits/literature/Con26d/Yin_U001.md#con26d-u001).
Its coefficients are bounded by \(2^{4m}\) by the elementary symmetric functions.
For fixed \(m\) there are only finitely many such factors.
No fixed nonzero complex number can be a root for infinitely many \(j\).
For a root of \(B\) or a point with \(T=\rho'\) the unit tests exclude it, and at every other nonzero point the perturbation in (7) tends to infinity in modulus.
This proves irreducibility for all sufficiently large \(j\).

<a id="support"></a>
### A fixed support for all the moduli

Use the [signed moments of C963 v3](Yin_C_G0963_v3.md#construction), translating the indices by their minimum via the binomial theorem.
This gives a finite set \(Q\) of nonnegative integers containing zero, with \(\max Q=O(k^4)\), and signs \(\eta_q\) satisfying
\[
                     \sum_{q\in Q}\eta_q q^i=0
                         \qquad(0\le i<2k).
\]
Choose a sufficiently large integer \(a\) with
\[
                   a\equiv0\bmod 5mb,\qquad a\equiv1\bmod v .
\]
These congruences are compatible since \(\gcd(m,v)=1,\ 5\nmid v\) and \(\gcd(b,v)\mid5\) with \(5\nmid b\).
Take the frequencies and signs
\[
               n=a+\delta+Rq,\qquad c_n=\eta_q,
               \qquad q\in Q,\quad \delta\in\{0,2\}.
\]
They are distinct and odd, their differences have greatest common divisor two, and \(\gcd(S)=1\).
They lie in \((a-1,2(a-1)]\) once \(a\ge R\max Q+4\).
The signed sum is zero and \(\log |S|=O(\log k)\).

For fixed \(k\), every nonempty subset of these labeled indices gives a nonzero rational function of \(a\) by summing \(c_n/n\) on the subset, since all its simple poles are distinct.
Exclude its finitely many zeros for each of the finitely many subsets.
Then all \(s_d\) are nonzero and \(p=\deg D\).
In particular \(n=a\) supplies all the selected pole orbits.
Put \(W=R\max Q+2\).
Any three distinct denominators have least common multiple of degree at least \(3a-3W\), since their pairwise common root sets have sizes bounded by the corresponding nonzero frequency differences.
After removing the zeros at zero and infinity this leaves at least \(a-3W\) degrees.

For the additional loss at one, \(\nu\le2|S|-1\).
Indeed \(H(e^x)=\sum_n c_n\tanh(nx/2)\).
The coefficient of each odd degree in \(\tanh x\) is nonzero with alternating sign by induction using \((\tanh x)'=1-\tanh^2 x\) and the linear coefficient one.
Vanishing of the first \(|S|\) odd moments would force all \(c_n n\) to be zero by the Vandermonde matrix on \(n^2\).
Hence \(a\) can be taken large enough for (3), with arbitrarily much additional space.

For any \(\omega^m=1\) or \(\omega^v=1\) except \(\omega=-1\), no denominator vanishes at \(\omega\).
This follows from odd \(m\) in the first case and from \(\gcd(n,v)=1\) in the second, since \(n\equiv1\) or \(3\bmod v\) and \(3\nmid v\).
For each fixed \(\delta\), the summands at \(z=\omega e^x\) before multiplication by the signs are values at \(nx\) of a single analytic function, since \(\omega^R=1\).
Their signed Taylor coefficients through degree \(2k-1\) vanish by the moments.
Thus \(E/2\) vanishes to order at least \(2k\) at each such point, including \(\omega=1\) where the two root sets meet.
Equation (8) and monic division give \(P_{-1}^k\mid E/2\) over the integers.
Together with the choice of \(j\) after \(M\) this gives (6) for the asserted infinitely many distinct \(P_j\).

Finally \(W=O(k^6)\), regardless of the choice of \(a\).
Using \(g=1\) and \(h=1\) in (2) would give \(k\ll(\log k)^4\) for an actual nontorsion zero of order at least \(k\).
This is impossible for all sufficiently large \(k\).
The construction distinguishes (4) below the threshold from the full collection even when a finite list of moduli is replaced by its least common multiple.
It leaves open the low-cost construction when the number of positions grows sufficiently rapidly and all pole tests hold.

## Assessment history

### Decision poles-and-positions

| Field | Value |
| --- | --- |
| date | 2026-12-29T01:05 |
| status | proved |
| reason | The independent review confirms that the determinant retains every excess copy and that the pole tests have a strict threshold when the candidate may vary with the modulus. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Question](#origin) | Actual zeros in a progression and the choice of a candidate after the modulus. |
| statement | [Progression and pole criteria](#progression) | Equations (1) through (6), the summed multiplicity bound and the boundary examples under the separate hypotheses below. |
| argument | [Progression](#progression) | Reduction by the frequency gcd, squarefreeness, the Euler operator and interpolation on all fibers. |
| argument | [Cost](#cost) | Position and coefficient restrictions with no bound on the first term or step. |
| argument | [Threshold](#threshold) | Degree loss at zero, infinity and one, and the general and reciprocal pole counts. |
| argument | [Groups](#groups) | Principal ideals, finite rank, interpolation and the remaining component with a fixed orbit product. |
| argument | [Congruences](#bridge) | The order of choices, finite unions and the unbounded powers of one prime. |
| argument | [Boundary](#boundary) | The two sets of poles, integrality, real root construction, irreducibility and the exact boundary count. |
| argument | [Support](#support) | Fixed data for all moduli for each sufficiently large order, degree room and failure in characteristic zero. |
| dependency | [Pole values](Yin_C_G0963_v3.md#poles) | Integral numerator and unit multiple at every orbit of odd divisors. |
| dependency | [Moments](Yin_C_G0963_v3.md#construction) | Signs with vanishing moments and polynomially bounded positions. |
| dependency | [Cost criterion](Yin_C_G0963_v1.md#criterion) | Total logarithmic measure after resolving both types of denominators. |
| support | [Earlier projection](Yin_C_G0963_v2.md#collision) | Interpolation on the fibers, with the needed multiplicity argument proved here. |
| dependency | [Gauss](../audits/literature/Hun74/readme.md#primitive-products) | Primitive products and common factors. |
| dependency | [Voutier](../audits/literature/Vou96/Yin_U001.md#height) | Lower measure through the degree bound for nontorsion points of degree at least two. |
| dependency | [Unit equations](../audits/literature/ESS02/Yin_U001.md#ess-exact-counting-bound) | Finiteness of the nondegenerate tuple ratios with the interpolation nodes fixed. |
| dependency | [Monic factors](../audits/literature/Con26d/Yin_U001.md#con26d-u001) | Integrality of monic rational factors in the irreducibility proof. |
| review | [R2538](../audits/reviews/Yin_R_G2538_v1.md#finding) | Isolated independent review of the progression estimate, interpolation and group argument, congruence criterion and full family of boundary examples. |

## Current assessment

[Selected decision](#decision-poles-and-positions)
