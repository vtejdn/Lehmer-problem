---
author: Yin
---

# Integral cofactors for rational recovery on Chebyshev fibers

<a id="origin"></a>
## Recovering a trace from its powers

I developed this argument for Sheng Yin on 31 December 2026 UTC as the delegated proof developer for [the rational outer maps in S83](../strategies/Yin_S_G0083.md#inverse) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [complete polynomial equation in C1019 v1](Yin_C_G1019_v1.md#scope) leaves a cofactor when one prescribes just one factor of the fixed point equation.
The [shifted quadratic in C1019 v2](Yin_C_G1019_v2.md#statement) tests integral polynomial recovery.
Here the inner polynomial is a Chebyshev polynomial and the outer function is a quotient with both degrees below the trace degree.
The same weights give an exact quadratic representation and a cubic divided difference.
The question is how much integral division is available in the latter and how much survives when several maps use the same weights.

<a id="statement"></a>
## Signed weights, integral division and the cost of the cofactor

Use natural logarithms and the [Haar probability convention of Den09, arXiv:0905.0604v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure), with \(d\omega(e^{i\theta})=d\theta/(2\pi)\).
For a nonzero polynomial use the [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001),
\[
 m(F)=\int_{\mathbb T}\log|F(z)|\,d\omega(z)
     =\log|c|+\sum_j\log\max(1,|\beta_j|),
 \qquad F(z)=c\prod_j(z-\beta_j).
\]
Multiplicities count, the logarithmic singularities on the circle are integrable and removing a monomial at zero preserves the integral.
For a rational function different from zero take the difference of the two logarithmic integrals.
With the [trace convention of C345 v952](Yin_C_G0345_v952.md#statement) put
\[
 x=x(z)=z+z^{-1},\qquad H^\sharp(z)=z^{\deg H}H(x),\qquad
 C_0=2,\quad C_1=X,\quad C_{j+1}=XC_j-C_{j-1}.
\]
Thus \(C_j(x)=z^j+z^{-j}\), \(C_{-j}=C_j\) by convention, and \(C_j\) is monic integral for \(j\ge1\).

Let \(Q\in\mathbb Z[X]\) be monic of degree \(N\ge2\).
Suppose \(P=Q^\sharp\) is irreducible over \(\mathbb Q\), has \(\mu=m(P)>0\) and every positive power of a root has degree \(2N\).
These hypotheses hold eventually on every sequence of [strict records in C933 v35, (9)](Yin_C_G0933_v35.md#records) with \(\mu\to0^+\), by that reduction and the [trace conversion in C1019 v1](Yin_C_G1019_v1.md#records).
Such a monic record minimizes positive total logarithmic measure among all nonzero integer polynomials through its degree, strictly below the minimum through the preceding degree.
Along such a sequence \(N\to\infty\).

Write \(a_1,\ldots,a_N\) for the roots of \(Q\), \(t=a_1\), \(K=\mathbb Q(t)\), \(\mathcal A=\mathbb Z[t]\) and \(\mathcal B_n=\mathbb Z[C_n(t)]\).
Take \(r\in K\) with images \(r_i\) under \(t\mapsto a_i\).
The weights can have either sign at real embeddings and can be nonreal at the other embeddings.
For an additive subgroup \(H\subseteq\mathcal A\) write
\[
 H^\vee=\{r\in K\mid \operatorname{Tr}_{K/\mathbb Q}(rH)\subseteq\mathbb Z\},
 \qquad \Lambda_n=(\mathcal B_n+t\mathcal B_n)^\vee .
\]
For \(n\ge2\) set
\[
 \begin{aligned}
 y_i&=C_n(a_i), & M_n(Y)&=\prod_i(Y-y_i),\\
 K_{n,i}(X)&=\frac{C_n(X)-y_i}{X-a_i},&
 W_n(X)&=\prod_i K_{n,i}(X),\\
 D_n(Y)&=\sum_i r_i\frac{M_n(Y)}{Y-y_i},&
 E_n(Y)&=\sum_i a_i r_i\frac{M_n(Y)}{Y-y_i},\\
 T_{n,r}(X)&=-\sum_i r_i\prod_{j\ne i}K_{n,j}(X).
 \end{aligned}                                                    \tag{1}
\]

**Representation and measure.**
For \(r\ne0\) one has
\[
 \begin{aligned}
 Q(X)T_{n,r}(X)&=E_n(C_n(X))-XD_n(C_n(X)),\\
 \deg E_n,\deg D_n&<N,\qquad \deg T_{n,r}\le(n-1)(N-1),\\
 m(T_{n,r}^\sharp)&=(n-1)\mu+
  \int_{\mathbb T}\log\left|\sum_i\frac{r_i}{K_{n,i}(x(z))}\right|d\omega(z).
 \end{aligned}                                                     \tag{2}
\]
The three polynomials \(E_n,D_n,T_{n,r}\) are integral exactly for \(r\in\Lambda_n\).
Either integrality of \(T_{n,r}\) or joint integrality of \(E_n,D_n\) suffices.
All nonzero integral equations of this form with the two outer degree bounds arise uniquely in this way.
For \(0\ne r\in\Lambda_n\) the bounds are
\[
 \begin{aligned}
 \mu+m(T_{n,r}^\sharp)&\ge \min(\log 2,\epsilon_1/3) &&(n\ge3),\\
 \log\left(2\sum_i|r_i|\right)&\ge
 c_*(n\mu)^{-1/3}\log(1/(n\mu))-4 &&(n\ge2,\ 0<n\mu\le1).
 \end{aligned}                                                     \tag{3}
\]
Here \(\epsilon_1\) comes from [C978 v8, (1)](Yin_C_G0978_v8.md#statement) and \(c_*\) from [C933 v245, (1)–(2)](Yin_C_G0933_v245.md#statement).
In particular, when the images \(r_i\) are all real of one sign, \(m(T_{n,r}^\sharp)\) tends to infinity as \(n\mu\to0^+\).

**Arithmetic of a common weight.**
One has \(\Lambda_2=\mathcal A^\vee=Q'(t)^{-1}\mathcal A\).
For \(r=h(t)/Q'(t)\), \(h\in\mathbb Q[X]\) of degree below \(N\), the quadratic cofactor is \((-1)^Nh(-X)\).
The cubic cofactor is the [divided difference below](#cubic).
Write \(d(r)\) for the least positive integer with \(d(r)r\in\Lambda_2\).
For each of
\[
               (J,L)=(\{3\},3),\quad(\{3,4\},12),\quad(\{3,4,5\},60)
\]
expand \(Q(X)=\sum_{j=0}^{L-1} X^j q_j(C_L(X))\) with \(q_j\in\mathbb Z[Y]\) and put \(I_L=(q_0,\ldots,q_{L-1})\).
Then
\[
 \begin{aligned}
 H_L&=\sum_{j=0}^{L-2}t^j\mathcal B_L,\qquad
 \bigcap_{n\in J}\Lambda_n=H_L^\vee,\\
 \mathcal A/H_L&\simeq \mathbb Z[Y]/I_L,\qquad
 H_L^\vee/\Lambda_2\simeq
 \operatorname{Hom}(\mathbb Z[Y]/I_L,\mathbb Q/\mathbb Z).
 \end{aligned}                                                     \tag{4}
\]
The quotients are additive and finite.
The maximum \(d(r)\) on this intersection is the positive generator of \(I_L\cap\mathbb Z\).
It equals the largest possible common content of the list \(T_{n,h(t)/Q'(t)}\), \(n\in J\), for primitive integral \(h\) of degree below \(N\).

A prime \(p\) divides this maximum precisely when the reduction of \(Q\) contains a complete fiber \(C_L(X)-b\) over \(\overline{\mathbb F}_p\), with all its multiplicities.
Let \(\mathcal P\) be a finite set of primes \(\ell\ge7\).
Suppose \(r\in\Lambda_n\) for every \(n\in\{3,4,5\}\cup\mathcal P\), and let \(p\mid d(r)\) be prime and \(k=|\mathcal P\setminus\{p\}|\).
For \(L=60\) and \(g=\gcd_j\overline q_j\) monic over \(\mathbb F_p\) one has
\[
                   N\ge60\deg g,\qquad 2\deg g\ge4^k.              \tag{5}
\]
The [progression conditions](#progressions) and [recurrence](#recurrence) give an exact test at \(p\).
The [calibration](#calibration) permits arbitrarily large common denominators at positive measure bounded away from zero.
The [finite cubic minimum](#finite) tests the missing signed upper estimate with an error tending to zero.

<a id="representation"></a>
## The bounded outer polynomials

An integral or rational factorization of \(Q\) into nonconstant factors gives such a factorization of \(P\) by lifting, so \(Q\) is irreducible.
Choose one \(\alpha_i\) above each \(a_i\), with \(a_i=x(\alpha_i)\).
The \(2N\) roots \(\alpha_i^{\pm1}\) are distinct units, none a root of unity.
Indeed a torsion root of the irreducible polynomial would give measure zero.
The monic product over the \(2N\) powers \(\alpha_i^{\pm n}\) is the characteristic polynomial of multiplication by \(\alpha_1^n\) on \(\mathbb Q(\alpha_1)\), as seen by evaluation at the roots of \(P\).
The minimal polynomial of \(\alpha_1^n\) divides this product and has degree \(2N\), so the powers are distinct by separability.
Thus \(y_i=x(\alpha_i^n)\) are pairwise distinct and \(C_n(t)\) generates \(K\).
In particular \(\mathcal B_n\) has full rank in \(\mathcal A\).
Multiplication by \(C_n(t)\) in the basis \(1,t,\ldots,t^{N-1}\) has an integer matrix.
Evaluation at the distinct \(a_i\) diagonalizes it over \(\mathbb C\), giving its characteristic polynomial \(M_n\).
Consequently
\[
 M_n\in\mathbb Z[Y],\quad M_n^\sharp(z)=
 \prod_i(z-\alpha_i^n)(z-\alpha_i^{-n}),\quad
 m(M_n^\sharp)=n\mu .
\]

For each \(i\) put \(M_{n,i}=M_n/(Y-y_i)\).
The coefficient of \(Y^{N-1-j}\) in \(M_{n,i}\) is \(y_i^j\) plus an integral linear combination of its lower powers, by monic division.
The coefficients of \(D_n,E_n\) are therefore rational, with simultaneous integrality equivalent to
\[
             \sum_i r_i y_i^j,\quad\sum_i a_i r_i y_i^j\in\mathbb Z
                          \quad(0\le j<N).                           \tag{6}
\]
The two triangular changes of coordinates have diagonal one.
The sums are the traces pairing \(r\) with \(C_n(t)^j,tC_n(t)^j\).
These elements span \(\mathcal B_n+t\mathcal B_n\) over \(\mathbb Z\), because \(M_n\) is monic integral.

Substitution in (1) gives
\[
 E_n(C_n(X))-XD_n(C_n(X))
 =\sum_i r_i(a_i-X)\prod_{j\ne i}\big((X-a_j)K_{n,j}(X)\big)
 =Q(X)T_{n,r}(X).
\]
Here \(D_n(y_i)=r_iM_n'(y_i)\ne0\) for \(r\ne0\), since every field embedding is injective.
In \(\mathbb Z[X]\) the polynomials \(X^j C_n(X)^b\), \(0\le j<n,\ b\ge0\), are monic with one in each degree.
Successive subtraction of the leading term gives an integral basis, also a basis over \(\mathbb Q\) for \(\mathbb Q[X]\).
This proves nonvanishing of the right side for \(r\ne0\) and integrality of \(E_n,D_n\) whenever \(T_{n,r}\) is integral.
The other implication follows by monic division by \(Q\).
The degrees in (2) follow from (1).

Conversely, an equation \(QT=E(C_n)-XD(C_n)\) with rational coefficients and \(\deg E,\deg D<N\) gives \(E(y_i)=a_iD(y_i)\).
Take \(r=D(C_n(t))/M_n'(C_n(t))\).
The two polynomials in (1) agree with \(D,E\) at the \(N\) distinct points \(y_i\), so the degree bounds force equality.
This proves uniqueness and also excludes a nonzero equation with \(D=0\).
The denominator is nonzero at every prescribed image, so \(E_n/D_n\) recovers \(a_i\) there.

Finally \(QW_n=M_n(C_n)\), with \(W_n\) monic integral, and \((M_n(C_n))^\sharp(z)=M_n^\sharp(z^n)\).
The power map preserves probability arclength, giving \(m(W_n^\sharp)=(n-1)\mu\).
Divide \(T_{n,r}\) in (1) by \(W_n\) and integrate to obtain the last identity of (2).
It counts all zeros and poles by subtraction of their logarithmic integrals, including any cancellations at the same point.

<a id="cubic"></a>
## A common integral lattice and the cubic divided difference

For any \(f\in\mathbb Q[X]\), interpolate its remainder modulo \(Q\) on the \(N\) distinct complex nodes \(a_i\).
The [finite interpolation formula of Nat26, DLMF 1.2.8, (3.3.1)–(3.3.2)](../audits/literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) has basis \(Q(X)/((X-a_i)Q'(a_i))\) here.
Each basis polynomial takes value one at its own node and zero at the other nodes, which proves the formula by the degree bound.
Taking the leading coefficient gives
\[
 \operatorname{Tr}_{K/\mathbb Q}\frac{f(t)}{Q'(t)}
             =\sum_i\frac{f(a_i)}{Q'(a_i)}
             =\bigl[X^{N-1}\bigr]\bigl(f\bmod Q\bigr).               \tag{7}
\]
For \(f=X^{i+j}\), \(0\le i,j<N\), the integer matrix on the right has zeros for \(i+j<N-1\) and ones for \(i+j=N-1\).
Reversing the columns makes it triangular with determinant one.
Thus \(r=h(t)/Q'(t)\), with the unique \(h\) of degree below \(N\), pairs integrally with \(\mathcal A\) exactly when \(h\) is integral.
This direct calculation uses the indicated order, without any maximal order hypothesis.
For comparison, the [monogenic different formula of Sut19, Lecture 12, Proposition 12.23, p. 9](../audits/literature/Sut19/readme.md#power-basis) concerns an integral closure.
Since \(C_2=X^2-2\), the even and odd powers give \(\mathcal B_2+t\mathcal B_2=\mathcal A\).
In particular the weights \(1/Q'(a_i)\) work integrally for every \(n\).

The same interpolation gives \(h(X)/Q(X)=\sum_i r_i/(X-a_i)\).
For \(n=2\), \(K_{2,i}=X+a_i\) and \(W_2=(-1)^NQ(-X)\).
Substitution in (1) gives \(T_{2,r}=(-1)^Nh(-X)\).
For \(n=3\) put \(Y=C_3(X)=X^3-3X\).
Over \(\mathbb Q(X)\) let \(u,v\) be the two roots besides \(X\) of \(C_3(Z)-Y\) in a splitting field.
Then \(u+v=-X,\ uv=X^2-3\) and
\[
 K_{3,i}=X^2+a_iX+a_i^2-3=(u-a_i)(v-a_i),\qquad W_3=Q(u)Q(v).
\]
Subtract the partial fractions at \(u,v\) and multiply by \(W_3/(u-v)\) to obtain
\[
             T_{3,r}(X)=\frac{h(u)Q(v)-h(v)Q(u)}{u-v}.               \tag{8}
\]
The polynomial identity extends through coincident points by (1).
For \(Q=A(Y)+XB(Y)+X^2C(Y)\) the choice \(h=1\) gives \(-B(Y)+XC(Y)\).
More generally, with \(h=h_0(Y)+Xh_1(Y)+X^2h_2(Y)\), expansion gives
\[
 T_{3,r}=(h_1 A-h_0 B)-X(h_2 A-h_0 C)
                          +(X^2-3)(h_2 B-h_1 C).
\]
By the integral basis above, for integral \(h\) and any integer \(b\ge1\), divisibility of \(T_{3,r}\) by \(b\) is equivalent to the vanishing of all three minors modulo \(b\).
This gives a congruence test including prime powers.

<a id="rotation"></a>
## Three rotations with the same outer denominator

Take \(n\ge3\), \(0\ne r\in\Lambda_n\), \(F=QT_{n,r}\), \(d=\deg F\) and \(a=\operatorname{lc}(F)\).
If \(|a|\ge2\), the leading coefficient of \(F^\sharp\) gives the first bound of (3).
Otherwise \(a=\pm1\).
Use three distinct \(n\)-th roots of unity \(\zeta_0=1,\zeta_1,\zeta_2\) and \(x_j=x(\zeta_j z)\).
All \(C_n(x_j)\) coincide.
As \(F(x_j)\) is affine in \(x_j\) with common coefficients, one has
\[
                  \sum_{(i,j,k)} (x_j-x_k) F(x_i)=0,                \tag{9}
\]
where the triples are cyclic permutations of \((0,1,2)\).
This uses the rotation idea of [C1019 v1](Yin_C_G1019_v1.md#rotation) with three evaluations of the equation.
Since \(z(x_j-x_k)=(\zeta_j^{-1}-\zeta_k^{-1})(1-\zeta_j\zeta_k z^2)\), multiplying by \(z^{d+1}\) and separating the nonzero scalars gives a relation of full support on
\[
               A_i(z)=(1-\zeta_j\zeta_k z^2)F^\sharp(\zeta_i z)/a .
\]
The coefficient of \(A_i\) in this relation is \(a\zeta_i^{-d}(\zeta_j^{-1}-\zeta_k^{-1})\).
The \(A_i\) have algebraic integer coefficients and constant term one in the field \(\mathbb Q(\mu_n)\) of the \(n\)-th roots of unity.
At every embedding of this field the sum of their measures is \(3m(F^\sharp)\), because the extra factors have measure zero and all rotations preserve the integral.

At \(z=\alpha_s\) one has \(F(x_0)=0\), while for \(i=1,2\)
\[
                 F(x_i)=(a_s-x_i)D_n(y_s)\ne0 .
\]
Indeed \(x_i=a_s\) would give \(\zeta_i=1\) or \(\zeta_i\alpha_s=\alpha_s^{-1}\), both impossible.
The binomial factors are also nonzero there.
Thus \(A_0\) has a nontorsion zero absent from both other entries.
Proportionality of any pair would force proportionality of all three by (9).

Divide by the common gcd normalized at zero as in [C978 v8, common factors](Yin_C_G0978_v8.md#scope).
The quotients remain integral over \(\mathbb Z\) coefficientwise, have constant term one and belong to the same cyclotomic field by that calculation.
The gcd has nonnegative measure at each embedding by its constant term.
The residual entries retain the three directions and the indicated nontorsion zero.
Their joint relative degree over the field of all roots of unity is one.
The zero case of [C978 v8, (1)](Yin_C_G0978_v8.md#statement) is therefore excluded and the maximum over embeddings of their summed measures is at least \(\epsilon_1\).
It is at most \(3m(F^\sharp)=3(\mu+m(T_{n,r}^\sharp))\), proving the first part of (3).
The quadratic case has only two rotations and \(h=1\) gives a constant cofactor there.

<a id="residues"></a>
## The absolute sum of the weights

Apply [C933 v245, (2)](Yin_C_G0933_v245.md#statement) with denominator \(M_n^\sharp\) of degree \(2N\), logarithmic measure \(n\mu\) in \((0,1]\), and numerator
\[
                       B(z)=z^N(1-z^{-2})D_n(x(z)).
\]
The denominator is monic squarefree integral with constant term one and no root of unity by the power calculation above.
The numerator belongs to \(\mathbb Z[z,z^{-1}]\) by (6).
Its coefficient field can be taken to be \(\mathbb Q\), so the embedding average has one term.
At either \(\beta=\alpha_i^{\pm n}\),
\[
 (M_n^\sharp)'(\beta)=\beta^N(1-\beta^{-2})M_n'(y_i),\qquad
 \frac{B(\beta)}{(M_n^\sharp)'(\beta)}=r_i .
\]
Neither factor \(1-\beta^{-2}\) nor \(D_n(y_i)\) vanishes, proving coprimality.
The sum indexed by all \(2N\) roots is \(2\sum_i|r_i|\), giving the second part of (3).
Each product in the last line of (1) is monic of degree \((n-1)(N-1)\).
When the \(r_i\) are real of one sign, the modulus of the coefficient at that degree is \(\sum_i|r_i|\).
The leading coefficient then gives \(m(T_{n,r}^\sharp)\ge c_*(n\mu)^{-1/3}\log(1/(n\mu))-4-\log 2\).
For signed or complex weights the estimate of the absolute sum alone gives no such leading coefficient bound.

<a id="progressions"></a>
## Which trace moments can remain nonintegral?

Let \(\phi\) be an additive map on \(\mathcal A\) with values in an abelian group.
We will use \(\phi(f)=\operatorname{Tr}_{K/\mathbb Q}(rf)\bmod\mathbb Z\) and also functionals with values in \(\mathbb F_p\).
Write \(u_j=\phi(C_j(t))\) for \(j\in\mathbb Z\), so \(u_{-j}=u_j\).
Whenever we test vanishing on \(\mathcal B_n+t\mathcal B_n\), impose \(\phi(1)=\phi(t)=0\) separately.
In particular no division by two is needed at \(j=0\).
The remaining conditions are exactly
\[
             u_{nm}=0,\qquad u_{nm-1}+u_{nm+1}=0
                       \quad(m\in\mathbb Z).                        \tag{10}
\]
Indeed \(1,C_1,C_2,\ldots\) form a monic basis of \(\mathbb Z[X]\), \(C_m(C_n)=C_{nm}\) for \(m\ge1\), and \(C_j C_k=C_{j+k}+C_{j-k}\) by the Laurent formula.
This proves both directions of (10).

For each pair \((J,L)\) in (4), imposing (10) for \(n\in J\) is equivalent, with the two initial values above, to
\[
 u_j=0\quad(j\not\equiv\pm1\bmod L),\qquad
                  u_{Lm-1}+u_{Lm+1}=0\quad(m\in\mathbb Z).         \tag{11}
\]
For \(L=3\) this is (10).
For \(3,4\), the classes \(0,3,4,6,8,9\) modulo 12 vanish from the first condition.
Using the second condition at centers congruent to \(3,9\) kills \(2,10\), and the centers \(4,8\) kill \(5,7\).
Only the pairs about multiples of 12 remain.
For the additional map 5 consider a center \(12m\).
If \(12m\equiv\pm1\bmod5\), one member of its pair is a multiple of 5.
If \(12m\equiv\pm2\bmod5\), one member pairs about a multiple of 5 with \(12m+3\) or \(12m-3\), both zero positions.
In either case both original members vanish, leaving the pairs about multiples of 60.
Conversely each \(n\in J\) divides \(L\) and is at least three.
No multiple of \(n\) lies in a class \(\pm1\bmod L\).
A neighbor of such a multiple can lie there only if its center is congruent to \(0,2,-2\bmod L\), and only zero is possible since \(n\nmid2\).
This gives (10) from (11).

Vanishing on \(H_L\) is equivalent to (11) with the same initial conditions.
Indeed \(H_L\) is spanned by the products of an element of \(1,C_1(t),\ldots,C_{L-2}(t)\) with one of \(1,C_L(t),C_{2L}(t),\ldots\).
Thus (11) annihilates this span by the product identity, using the pair condition for products with \(C_1(t)\).
Conversely vanishing on this span gives the central values and pair conditions and also
\[
                  u_{Lm+e}=-u_{Lm-e}\quad(2\le e\le L-2).
\]
The values \(u_e\) at these initial indices are zero.
Induction on \(m\ge1\) works because \(Lm-e=L(m-1)+(L-e)\) with \(2\le L-e\le L-2\).
Evenness supplies the negative indices.
This proves the first equality of lattices in (4).

Suppose now that \(L=60\) and (11) holds.
Put \(v_j=u_{60j+1}\) for \(j\in\mathbb Z\), so \(v_0=0\) and \(v_{-j}=-v_j\).
For any further integer \(n\ge3\), the additional condition (10) is equivalent to
\[
                   v_j=0\quad\text{if}\quad
                    60j\equiv 1,-1,2,-2\pmod n.                    \tag{12}
\]
For the residues \(\pm1\), one entry of the pair at \(60j\) is a multiple of \(n\).
For \(\pm2\), the other neighbor of the relevant multiple of \(n\) is at \(60j\pm3\) and vanishes.
Conversely (12) kills every entry at a multiple of \(n\) that could survive (11).
If a neighbor of a multiple of \(n\) lies at \(60j\pm1\), the multiple is \(60j\) or \(60j\pm2\).
In the first case the pair sums to zero by (11), and in the second both neighbors vanish by (12) and (11).
This proves sufficiency even when some of the specified classes coincide.

<a id="saturation"></a>
## Integral division and complete fibers

Set \(Y=C_L(X)\) and regard \(\mathbb Z[X]\) as free over \(\mathbb Z[Y]\) on \(1,X,\ldots,X^{L-1}\).
Project onto the last coefficient.
The kernel maps onto \(H_L\) after passage to \(\mathcal A=\mathbb Z[X]/(Q)\).
The image of the ideal \((Q)\) is generated over \(\mathbb Z[Y]\) by the projections of \(X^iQ\), \(0\le i<L\).
For each \(i\) the projection is \(q_{L-1-i}\) plus a \(\mathbb Z[Y]\)-linear combination of \(q_j\) with \(j>L-1-i\).
Indeed the products with smaller indices have degree in \(X\) below \(L-1\) before reduction by \(C_L(X)-Y\).
Induction gives the image \(I_L\), proving the middle isomorphism of (4).
The quotient is finite because \(H_L\) contains \(\mathcal B_L\) of full rank.

The map \(r\mapsto(f\mapsto\operatorname{Tr}_{K/\mathbb Q}(rf)\bmod\mathbb Z)\) from \(H_L^\vee\) to the additive characters of \(\mathcal A/H_L\) has kernel \(\Lambda_2\).
Every character lifts by choosing rational representatives of its values on the power basis of \(\mathcal A\).
The invertible matrix in (7) realizes that lift by an \(r\in K\), proving surjectivity.
The order of this character is \(d(r)\).

Write \(e_L\) for the positive generator of \(I_L\cap\mathbb Z\).
The class of one in the quotient ring has additive order \(e_L\), which also kills every other class by multiplication.
There is a character of order \(e_L\).
Send the class of one to \(1/e_L\bmod\mathbb Z\), then extend across one generator at a time.
If the new element \(w\) has order \(s\) modulo the subgroup already covered, choose its value \(b\in\mathbb Q/\mathbb Z\) solving \(sb=\phi(sw)\).
This is possible by dividing a rational representative by \(s\), and it respects every relation since the coefficient of \(w\) in such a relation is divisible by \(s\).
The finite quotient is exhausted after finitely many steps.
This proves the assertion about the largest denominator, including \(e_L=1\).

For primitive \(h\) integral of degree below \(N\), let \(r_0=h(t)/Q'(t)\).
The common content of the list in the statement is the positive gcd of all its coefficients.
An integer \(b\ge1\) divides it exactly when \(r_0/b\in H_L^\vee\), by (2), (6) and (4).
Primitivity and (7) give \(d(r_0/b)=b\), so the content divides \(e_L\).
Choose a nonzero \(r\) attaining \(e_L\) and write \(e_L r=h(t)/Q'(t)\) with \(h\) integral of degree below \(N\).
The content of \(h\) is coprime to \(e_L\), since a prime common to the two would reduce \(d(r)\).
Dividing \(h\) by its content preserves divisibility of all the resulting cofactors by \(e_L\), by linearity and coprimality.
This proves attainment for primitive \(h\).
For \(J=\{3\}\), (8) with integral \(h\) gives a lattice of cofactors whose saturation in \(\mathbb Z[X]\) is precisely the image of \(\Lambda_3\).
Indeed every rational combination has the form (8) with rational \(h\), and (6) together with the integral basis in the representation proof decides integrality of that cofactor.

For a prime \(p\) let \(g\) be the monic gcd of the reductions of the \(q_j\).
At least one reduction is nonzero by monicity of \(Q\).
Reducing the quotient ring modulo \(p\) gives \(\mathbb F_p[Y]/(g)\).
This ring is nonzero exactly when \(p\mid e_L\).
If \(p\nmid e_L\), multiplication by \(p\) on the quotient before reduction is invertible by the integer identity between \(p\) and \(e_L\).
If \(p\mid e_L\), the element given by the class of \(e_L/p\) is nonzero and killed by \(p\), so multiplication by \(p\) on the finite group is not surjective.
A root \(b\) of \(g\) in \(\overline{\mathbb F}_p\) gives divisibility by \(C_L(X)-b\), and conversely reduction modulo that monic polynomial leaves precisely \(\sum_{j<L}\overline q_j(b)X^j\).
The remainder has degree below \(L\) and must vanish coefficientwise for divisibility.
This argument works for an inseparable fiber, including every repeated factor.
In fact \(g(C_L(X))\) divides \(\overline Q(X)\), giving \(L\deg g\le N\).

<a id="recurrence"></a>
## The recurrence at a denominator prime

Take the maps \(3,4,5\) and a finite set of additional degrees \(n\ge3\).
If \(p\mid d(r)\) for a common weight, the functional
\[
            \phi(f)=d(r)\operatorname{Tr}_{K/\mathbb Q}(rf)\bmod p
\]
is nonzero by minimality and vanishes on all the required subgroups.
Conversely a nonzero such \(\mathbb F_p\)-valued functional yields a common weight of denominator exactly \(p\).
Lift its values on the power basis to integers, use (7) for the integral functional and divide the representing element by \(p\).
The vanishing conditions give integral pairings where required and some pairing on \(\mathcal A\) has denominator \(p\).

Here \(L=60\).
Put \(b=\deg g\), necessarily positive for a nonzero functional.
By the projection in (4), such a functional for the first three maps is uniquely specified by a nonzero linear functional \(\lambda\) on \(\mathbb F_p[Y]/(g)\).
Explicitly \(\lambda(f)=\phi(C_{59}(t)\widetilde f(C_{60}(t)))\) for any integral polynomial representative \(\widetilde f\) of \(f\), since \(C_{59}\) is monic of degree 59.
In the following identities \(Y\) acts by \(C_{60}(t)\).
Set \(S_{-1}=0,\ S_0=1,\ S_{i+1}=Y S_i-S_{i-1}\) for \(i\ge0\).
The product identity gives
\[
 C_{60j-1}(t)=S_{j-1}(Y)C_{59}(t)-S_{j-2}(Y)C_1(t)\quad(j\ge1)
\]
by the initial cases \(j=1,2\) and the recurrence with multiplier \(C_{60}(t)\).
The term with \(C_1\) pairs to zero.
Thus \(v_j=-\lambda(S_{j-1})\) for \(j\ge1\) by (11), and
\[
 \begin{aligned}
 V(z)&=\sum_{j\ge0}v_jz^j=-z\lambda\big((1-Yz+z^2)^{-1}\big),\\
 g^\sharp(z)V(z)&=z^b H(x(z)),\qquad
 H(X)=-\lambda\left(\frac{g(X)-g(Y)}{X-Y}\right),\quad\deg H<b .
 \end{aligned}                                                     \tag{13}
\]
Apply \(\lambda\) coefficientwise, using the formal inverse at zero.
The second identity follows by \(g(Y)=0\) in the quotient and \(1-Yz+z^2=z(x(z)-Y)\).
It uses no separability.
Since the first \(b\) polynomials \(S_0,\ldots,S_{b-1}\) form a basis modulo \(g\), \(V\ne0\).

Explicitly, write \(g^\sharp(z)=\sum_{i=0}^{2b}c_i z^i\), with \(c_0=c_{2b}=1\).
Then
\[
              \sum_{i=0}^{2b} c_i v_{j-i}=0\quad(j\ge2b).
\]
The initial condition is that \(v_0=0\) and the coefficients of \(g^\sharp V\) in positions \(i,2b-i\) agree for \(1\le i<b\).
These conditions are sufficient as well.
Indeed the recurrence makes \(g^\sharp V\) a polynomial of degree at most \(2b-1\).
The initial condition makes its quotient by \(z^b\) a symmetric Laurent polynomial with exponents from \(1-b\) to \(b-1\), hence a polynomial \(H(x(z))\) of degree below \(b\) in \(x(z)\).
The map \(\lambda\mapsto H\) in (13) is injective by the basis argument and both spaces have dimension \(b\).
It is therefore onto.
Consequently a nonzero sequence satisfying this recurrence, its initial condition and (12) for each additional degree gives a weight of denominator \(p\), and every such functional gives such a sequence.
Testing (12) at nonnegative indices suffices by oddness of the extension to negative indices.
The test is finite because the last \(2b\) entries and the index modulo the product of the additional degrees determine the next state over a finite field.

<a id="degree"></a>
## The number of independent prime coordinates

Keep only the additional prime degrees \(\ell\ge7\) with \(\ell\ne p\) for this bound.
Over \(\overline{\mathbb F}_p\) let \(\mu_\ell\) denote the \(\ell\)-th roots of unity.
They are distinct and \(\ell\) is invertible.
For any residue class \(a\bmod\ell\) the identity
\[
 \frac1\ell\sum_{\xi\in\mu_\ell}\xi^{-a}V(\xi z)
                   =\sum_{j\equiv a\bmod\ell,\ j\ge0} v_j z^j       \tag{14}
\]
follows by summing a geometric progression.
Thus (12) for this prime is equivalent to vanishing of the four rational functions on the left with \(60a\equiv\pm1,\pm2\bmod\ell\).

By (13), \(V\) is nonzero and proper with denominator of degree at most \(2b\) and no pole at zero.
Let \(\mathcal S\) be the nonempty set of poles of largest order \(s\) after cancellation.
At \(w\in\mathcal S\) denote the coefficient of \((1-z/w)^{-s}\) by \(d_w\), and put \(d_w=0\) at other nonzero points.
Taking that coefficient at a fixed \(w\in\mathcal S\) in the four zero functions in (14) gives
\[
                       \sum_{\xi\in\mu_\ell}\xi^{-a}d_{\xi w}=0 .
\]
The local parameter at \(\xi w\) evaluated on \(\xi z\) is \(1-z/w\), so this works even for a pole order divisible by \(p\).
Choose an inverse \(e\) of 60 modulo \(\ell\).
The frequencies \(\xi^{-e}\) for \(d_{\xi w}\ne0\) have vanishing weighted moments at \(-2,-1,1,2\).

At least four such frequencies are necessary.
Indeed absorb the power \(-2\) into the nonzero weights and denote the resulting moments by \(m_j\).
Now \(m_0=m_1=m_3=m_4=0\).
One or two distinct frequencies are excluded by the first two equations.
For three frequencies the determinant on powers \(0,1,2\) is the product of the three pairwise differences up to sign, so \(m_2\ne0\).
Writing \(e_i\) for their elementary symmetric functions, their monic cubic gives
\[
 m_3=e_1m_2-e_2m_1+e_3m_0,\qquad
 m_4=e_1m_3-e_2m_2+e_3m_1 .
\]
Hence \(e_1=e_2=0\), making all ratios cube roots of unity.
They are also \(\ell\)-th roots, so all are one, a contradiction in every allowed characteristic.

Thus each occupied coset of \(\mu_\ell\) contains at least four points of \(\mathcal S\).
For the \(k\) different primes the multiplication map from the product of their groups is injective, since raising a relation to the product of all the other primes isolates each coordinate.
In one occupied coset of the product group, every nonempty line parallel to one coordinate therefore has at least four points.
For \(k\ge1\) there are at least four nonempty slices at the first coordinate, and each retains the same condition in the remaining coordinates.
Induction starting with one point for \(k=0\) gives \(|\mathcal S|\ge4^k\).
Since \(|\mathcal S|\le2b\), this proves (5).
The estimate uses only the highest pole order for necessity.
The full recurrence and progressions in (12)–(13) supply the converse test, including the prime \(p\) itself if it is an additional degree.

<a id="calibration"></a>
## A zero cubic cofactor cost with large denominators

Let \(L\) be a common multiple of 3 and any further specified finite list of degrees at least three, and take an integer \(B\ge3\).
Put
\[
  Q=C_L-BC_{L-1},\qquad P=z^{2L}-B(z^{2L-1}+z)+1,\qquad
                   r=\frac{1}{B Q'(t)} .
\]
At \(X_j=2\cos(j\pi/(L-1))\), \(0\le j\le L-1\), the sign of \(Q\) is \((-1)^{j+1}\) since \(C_{L-1}(X_j)=2(-1)^j\) and \(|C_L(X_j)|\le2\).
Thus there are \(L-1\) different roots in \((-2,2)\) and one above two by monicity and the sign at two.
The lift has a single exterior root \(\alpha>1\), its inverse and all other roots on the circle.
At \(X=x(\alpha)\) one has
\[
                B=\alpha\frac{1+\alpha^{-2L}}{1+\alpha^{-2(L-1)}}<\alpha,
                \qquad m(P)=\log\alpha>\log B .
\]

A torsion root \(\xi\) would make every conjugate of the algebraic integer \(C_{L-1}(x(\xi))\) have modulus at most \(2/B<1\), since each conjugate of \(\xi\) is again torsion.
The product of these values over the embeddings of \(\mathbb Q(\xi)\) is an integer, being the determinant of multiplication on \(\mathbb Z[\xi]\).
Its modulus is below one, so \(C_{L-1}(x(\xi))=C_L(x(\xi))=0\), impossible by the backward recurrence ending at \(C_0=2\).
Every monic rational factor of \(P\) is integral by the [primitive product property of Hun74, Lemma III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products) after clearing denominators and contents.
Any factorization into two monic nonconstant factors would leave one with no exterior root.
Its measure would be zero, hence it would have a torsion root by [Kronecker's criterion in Smy08, arXiv:math/0701397v2, p. 322](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), since its constant term is nonzero.
Here we use the recorded statement with multiplicities, without a new inspection of its original proof.
Thus \(P\) is irreducible.
For \(j\ge1\) the monic product over all \(j\)-th powers of the roots is the characteristic polynomial of multiplication by \(\alpha^j\) on \(\mathbb Q(\alpha)\).
Using a basis over \(\mathbb Q(\alpha^j)\) shows it is the minimal polynomial of \(\alpha^j\) to the power \([\mathbb Q(\alpha):\mathbb Q(\alpha^j)]\).
Its unique exterior root has multiplicity one, so this index is one.

For each specified \(n\mid L\), reduce \(Q\) modulo \(B\) to \(C_L=C_{L/n}(C_n)\).
Divide the two outer polynomials of any \(A(C_n)+XD(C_n)\) by the monic \(C_{L/n}\) before substitution.
Modulo \(B,Q\) this gives a representative of degree at most \(L-n+1\le L-2\).
Monic reduction commutes with reduction modulo \(B\), so (7) gives \(r\in\Lambda_n\).
Pairing with \(t^{L-1}\) gives \(1/B\) by (7), so \(d(r)=B\).
For \(n=3\) take \(u=x(\zeta z),v=x(\zeta^{-1}z)\) with \(\zeta\) a primitive cube root of unity.
Equation (8) with \(h=1/B\) gives
\[
 T_{3,r}(x(z))
   =\frac{C_{L-1}(u)-C_{L-1}(v)}{u-v}
   =-\frac{z^{L-1}-z^{1-L}}{z-z^{-1}},\qquad
 T_{3,r}^\sharp(z)=-\frac{z^{2L-2}-1}{z^2-1}.
\]
Here \(3\mid L\) makes the \(C_L\) terms equal and \(L-1\equiv-1\bmod3\) gives the sign.
The last quotient is a polynomial of measure zero.
The example allows arbitrary \(B\) and full power degree while the initial measure stays above \(\log 3\).

<a id="finite"></a>
## A finite test for the signed cubic minimum

For a fixed input \(Q\) let
\[
 \eta(Q)=\min_{0\ne r\in\Lambda_3}m(T_{3,r}^\sharp).
\]
Write \(\ell(F)\) for the sum of absolute coefficients and take \(K_0=2^s\) with \(N^2\le K_0<2N^2\).
For \(F(z)=U(z^2)+zV(z^2)\) of degree \(d\) put \(G(F)(y)=(-1)^d(U(y)^2-yV(y)^2)\).
Use the [Graeffe transform and coefficient estimate in MV226, version 1.0 at 25cfec7, §2(a)–(g)](../audits/literature/MV226/Yin_U001.md#mv226-graeffe-transform).
Indeed \(G(F)(z^2)=(-1)^d F(z)F(-z)\), so squaring retains every multiplicity, squares the leading coefficient and doubles the total logarithmic measure.
For a nonzero polynomial \(F\) one has
\[
       e^{m(F)}\le\ell(F)\le 2^{\deg F}e^{m(F)}.
\]
The lower bound follows from the circle supremum and the upper bound follows by multiplying the coefficient lengths of the linear factors with the leading coefficient included.
Write \(G^s\) for \(s\) iterations of this transform.
For
\[
 \mathcal L(Q)=\min_{0\ne r\in\Lambda_3}\ell(G^s(T_{3,r}^\sharp))
\]
one has
\[
          0\le K_0^{-1}\log\mathcal L(Q)-\eta(Q)
                              \le (4N-4)K_0^{-1}\log 2 .             \tag{15}
\]

To justify the minima and the finite calculation, let \(B_0\) be the length after \(s\) iterations for \(r=1/Q'(t)\).
The initial candidate and every cofactor that can improve either objective satisfy
\[
                    \ell(T_{3,r}^\sharp)^{K_0}
                         \le 2^{(4N-4)K_0} B_0 .
\]
Indeed their initial measure is at most \((\log B_0)/K_0\), and their lifted degree is at most \(4N-4\).
Enumerate the nonzero integer polynomials of degree at most \(4N-4\) satisfying this length bound.
A lift \(F\) has even degree \(2d\), satisfies \(z^{2d}F(1/z)=F(z)\) and has nonzero constant coefficient.
Conversely these conditions recover its integral trace polynomial \(T\) by expanding the centered Laurent polynomial in \(1,C_1,\ldots,C_d\).
Retain exactly those \(T\) for which \(QT\) in the basis over \(\mathbb Z[C_3]\) has zero \(X^2\) coefficient and both remaining outer degrees below \(N\).
The representation proof identifies this test with membership in the full image of \(\Lambda_3\).
Taking the least integer length after iteration gives \(\mathcal L(Q)\) and proves (15).
No complexity bound is asserted.

<a id="scope"></a>
## The missing upper estimate

On a hypothetical shrinking sequence of strict records the error in (15) tends to zero.
Producing \(0\ne r\in\Lambda_3\) with \(m(T_{3,r}^\sharp)\to0\) on a subsequence is equivalent to \(\liminf K_0^{-1}\log\mathcal L(Q)=0\) along that sequence.
By (2) this is also equivalent to finding these weights with
\[
     \int_{\mathbb T}\log\left|
        \sum_{i=1}^N \frac{r_i}{x(z)^2+a_i x(z)+a_i^2-3}
                        \right|d\omega(z)\longrightarrow0 .
\]
An upper estimate of this kind on a subsequence of every shrinking sequence of strict records would suffice.
The first inequality of (3) would give a contradiction.
The lattice and congruences give no such signed upper bound.
The compatibility restrictions concern one weight used at several degrees, and the cubic minimum uses all of \(\Lambda_3\).
The representation and its converse concern Chebyshev inner polynomials and the stated outer degree bounds.
They leave general rational outer maps and the [unrestricted alternatives](../tasks/Yin_T_G0002_v1.md#contract) open.

## Assessment history

### Decision integral-fibers

| Field | Value |
| --- | --- |
| date | 2027-01-01T02:03 |
| status | proved |
| reason | I accept (1) through (15) after R3121 and R3123. The trace pairings give both directions of integral division. The progression tests still require full fibers with multiplicities in positive characteristic. Taking the leading polar coefficient along a prime orbit proves the support bound even when its pole order vanishes modulo the characteristic. The same weight must serve each of the degrees in a simultaneous restriction. The results leave the signed upper estimate open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1019 v4](#statement) | The rational reconstruction, cofactor bounds, integral quotient and degree restrictions under the stated outer degree bounds. |
| argument | [Trace pairings](#representation) | The two outer polynomials and the necessary and sufficient integral pairings. |
| argument | [Cubic divided difference](#cubic) | The power basis dual and the second and third degrees. |
| argument | [Rotated evaluations](#rotation) | Three distinct directions with an original nontorsion root after common division. |
| argument | [Absolute weights](#residues) | The discriminant estimate and the one sign case. |
| argument | [Progression tests](#progressions) | The common restrictions for the degrees three through five. |
| argument | [Saturation](#saturation) | The exact additive quotient and the reduction of complete fibers. |
| argument | [Recurrence at a prime](#recurrence) | The proper rational function and the restrictions on its coefficients. |
| argument | [Prime coordinates](#degree) | The support count from the top polar coefficients. |
| argument | [Calibration](#calibration) | The extra denominators at measure bounded away from zero. |
| argument | [Finite test](#finite) | The search with controlled approximation error for the cubic minimum. |
| argument | [Limits](#scope) | The sufficient signed estimate and the absence of an upper construction. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The total measure convention. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | The one variable normalization. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | The centered formula including boundary roots. |
| dependency | [C345 v952](Yin_C_G0345_v952.md#statement) | The trace lift convention. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | The reduction for shrinking strict records. |
| dependency | [C1019 v1](Yin_C_G1019_v1.md#records) | The trace conversion on those records. |
| dependency | [C978 v8](Yin_C_G0978_v8.md#statement) | The three line bound over the field of roots of unity. |
| dependency | [C978 v8](Yin_C_G0978_v8.md#scope) | The common division and its normalization. |
| dependency | [C933 v245](Yin_C_G0933_v245.md#statement) | The lower bound from the discriminant including the degree and measure restrictions. |
| dependency | [MV226](../audits/literature/MV226/Yin_U001.md#mv226-graeffe-transform) | The squaring operation in the finite calculation. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Kronecker's criterion for the integral factor with nonzero constant term in the calibration. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Primitive products and divisibility. |
| dependency | [Nat26](../audits/literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | Interpolation with simple nodes. |
| support | [C1019 v1](Yin_C_G1019_v1.md#rotation) | The earlier rotation argument for fixed points. |
| support | [C1019 v2](Yin_C_G1019_v2.md#statement) | The comparison with recovery for a shifted quadratic. |
| support | [Sut19](../audits/literature/Sut19/readme.md#power-basis) | The power basis comparison. |
| review | [R3121](../audits/reviews/Yin_R_G3121_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3123](../audits/reviews/Yin_R_G3123_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-integral-fibers)
