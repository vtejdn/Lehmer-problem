---
author: Yin
---

# Repeated factors and intersections of binomial poles in two variables

<a id="origin"></a>
## Can a repeated factor survive all the pole tests?

In draft D116 I investigated the [construction in S49](../strategies/Yin_S_G0049.md#poles) for Sheng Yin on 29 December 2026 UTC as a research delegate under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [face argument for arithmetic progressions](Yin_C_G0963_v4.md#progression) leaves an exception in two variables when several signed vectors lie on the same line.
I give necessary conditions at the faces and at every component of every pole, with a squarefree example in which both the face polynomials and the first local forms have repeated roots.
The case of a repeated factor with a Newton polygon of positive area remains open in general.

Work in the complex Laurent polynomial ring in two variables.
Write \(Z=(X,Y)\), \(Z^w=X^{w_1}Y^{w_2}\) and take \(s\ge2\) pairwise nonproportional integer vectors \(w_i\) satisfying \(p\cdot w_i>0\) for some real vector \(p\).
For nonzero integers \(c_i\) and signs \(\epsilon_i\), set
\[
 M_i=Z^{w_i},\qquad h_i=\frac{M_i-\epsilon_i}{M_i+\epsilon_i},
 \qquad D=\prod_i(M_i+\epsilon_i),\qquad H=\sum_i c_i h_i,\qquad F=DH.
\]
Each component of \(M_i=-\epsilon_i\) meets the other denominators in only finitely many points.
At all other points of that component only the \(i\)-th summand of \(F\) survives and it is nonzero.
Thus \(F\ne0\) and \(F\) shares no factor with \(D\).

<a id="faces"></a>
## Necessary conditions in two distinct directions

An irreducible factor with a segment as Newton polygon is a binomial \(Z^w-\xi\) up to a unit, with \(w\) primitive and \(\xi\ne0\).
Indeed, after a monomial coordinate change it is a univariate Laurent polynomial up to a unit.
In coordinates with \(Z^w=X\), write \(M_i=X^{a_i}Y^{b_i}\).
If \(\xi\) has infinite order, terms with \(b_i=0\) have no pole on \(X=\xi\), and at least one \(b_i\) is nonzero.
Two indices with \(b_i b_j\ne0\) cannot have a common pole there, since this would give \(\xi^{a_i b_j-a_j b_i}=\pm1\).
Hence \(H(\xi,Y)\) has a pole and cannot vanish identically.
This excludes every nontorsion translate even as a simple factor.

Let \(Q\) be an irreducible Laurent polynomial with \(Q^r\mid F\) for an integer \(r\ge2\).
Take a primitive integer vector \(n\) for which the least values of \(n\cdot w\) on the support of \(Q\) occur at two or more exponents \(w\).
Such \(n\) include the inward normals of all edges for a polygon of positive area.
Choose monomial coordinates \(U,T\) in which the \(U\)-exponent of \(Z^w\) is \(n\cdot w\).
This is possible by completing the primitive row \(n\) to a unimodular matrix.
Replace \(w_i,c_i\) by \(\sigma_i w_i,\sigma_i c_i\), with \(\sigma_i=\operatorname{sgn}(n\cdot w_i)\) for a nonzero projection and \(\sigma_i=1\) otherwise.
This preserves \(H\) and changes \(F\) only by a unit.
Write the new monomials as \(U^{d_i}T^{a_i}\), where \(d_i=|n\cdot w_i|\).

The lowest \(U\)-coefficient of \(Q\) has at least two terms in \(T\) and thus a nonzero root.
The lowest \(U\)-coefficients multiply, so that of \(F\) has a nonzero root of multiplicity at least \(r\) in \(T\).
If \(d_i=0\), this is the only vanishing projection.
Up to a nonzero constant the lowest coefficient is then
\[
 c_i(T^{a_i}-\epsilon_i)-\left(\sum_{j\ne i}\sigma_jc_j\right)(T^{a_i}+\epsilon_i).
\]
It is a nonzero monomial or binomial and has no repeated nonzero root.
Consequently every \(d_i>0\), and \(\sum_i\sigma_i c_i=0\) since otherwise the lowest coefficient would be constant.
Expanding \(H\) at \(U=0\) now gives the lowest coefficient of \(F\) up to a nonzero constant as
\[
 L_n(T)=\sum_{i\in I_n}\epsilon_i\sigma_i c_i T^{a_i},
 \qquad I_n=\{i:d_i=\min_j d_j\}.
\]
The exponents in this sum are distinct.
The Vandermonde matrix obtained by applying \((T\,d/dT)^j\) for \(0\le j<|I_n|\) at any nonzero root shows that \(|I_n|\ge r+1\).

If the Newton polygon of \(Q\) has positive area, choose two nonparallel such normals \(n,n'\).
There are at most two indices in \(I_n\cap I_{n'}\), since fixing the two absolute projections determines at most four vectors in opposite pairs.
It follows that \(2r\le s\).
In particular, at least two nonparallel directions must each supply a balanced signed sum and a lowest coefficient with a repeated root.
When all \(|c_i|\) are equal, each of these directions needs at least four terms.
Indeed, after a monomial shift a trinomial has exponents \(0<a<b\) besides its constant term.
Solving the equations for its value and derivative to vanish with all coefficient moduli equal gives \(|T|^a=b/(b-a)\) and \(|T|^b=a/(b-a)\), which is impossible.

<a id="intersection"></a>
## Counting the intersections separately on every pole component

Write \(w_i=g_i u_i\) with \(g_i>0\) and \(u_i\) primitive.
Fix any \(i\) and any \(\rho\) with \(\rho^{g_i}=-\epsilon_i\), and take the component \(C=\{Z^{u_i}=\rho\}\).
The normal test above excludes every edge parallel to \(u_i\) for a repeated factor, including a segment in that direction.
Hence both extrema in
\[
 W_i(Q)=\max_{w\in\operatorname{supp}Q}\det(u_i,w)
             -\min_{w\in\operatorname{supp}Q}\det(u_i,w)
\]
are attained uniquely.
In monomial coordinates \(Z^{u_i},T\) given by an oriented lattice basis, the second exponent is \(\det(u_i,w)\).
Thus \(Q|_C\) has exactly \(W_i(Q)\) roots counted with multiplicity on the torus.
This width is at least one, and at least two for a polygon of positive area since a third exponent must then lie strictly between the two extremes.

At any such root \(P\), write \(I(P)=\{j:M_j(P)=-\epsilon_j\}\).
At least two denominators vanish there, so \(P\) is torsion by the nonzero determinant of their exponent vectors.
Use the local coordinates \(Z=P\exp z\) componentwise and put \(\ell_j(z)=w_j\cdot z\).
Up to a nonzero scalar the lowest homogeneous form of \(F\) is
\[
 K_P(z)=\sum_{j\in I(P)} c_j
                 \prod_{k\in I(P)\setminus\{j\}}\ell_k(z).
\]
In fact each polar term has leading part \(2c_j/\ell_j(z)\), and \(D\) has lowest form proportional to \(\prod_{j\in I(P)}\ell_j\).
On the line \(\ell_j=0\) only the term indexed by \(j\) survives in \(K_P\) and it is nonzero away from the origin.
This proves that \(K_P\ne0\) and it has no factor \(\ell_j\) with \(j\in I(P)\).

Write \(Q_P\) for the lowest homogeneous form of \(Q(P\exp z)\) and \(m_P(Q)=\deg Q_P\), with \(m_P(Q)=0\) if \(Q(P)\ne0\).
Then \(Q_P^r\mid K_P\), so \(r m_P(Q)\le |I(P)|-1\).
The restriction to \(\ell_i=0\) has order exactly \(m_P(Q)\) because \(Q_P\) is nonzero along that direction.
In particular
\[
 W_i(Q)=\sum_{P\in C,\ |I(P)|\ge r+1}m_P(Q).                     \tag{1}
\]
The sum is finite.
For instance, a single component on which no three denominators vanish together rules out all repeated factors.

<a id="signs"></a>
### How many changes of sign are needed?

Choose a real vector \(q\) independent of \(p\), and order the indices by the distinct slopes \(\tau_j=(q\cdot w_j)/(p\cdot w_j)\).
Let \(\nu_P\) count the sign changes of the weights in the subsequence \(I(P)\).
For any list of pairwise nonassociate irreducible factors \(Q\) with \(Q^r\mid F\) one has
\[
              2\lfloor r/2\rfloor\sum_Q m_P(Q)\le\nu_P .
\]
Indeed, on the line \(z=q+tp\) the quotient \(K_P(z)/\prod_{j\in I(P)}\ell_j(z)\) is
\[
              \sum_{j\in I(P)}\frac{c_j}{(p\cdot w_j)(t+\tau_j)} .
\]
Between consecutive poles with residues of the same sign its endpoint limits have opposite signs.
Each of these \(|I(P)|-1-\nu_P\) intervals supplies a distinct root of odd multiplicity.
The multiplicity of the direction \(p\) at infinity is \(|I(P)|-1-\deg_t K_P(q+tp)\).
Including that direction, the multiplicities of all complex linear factors sum to \(|I(P)|-1\).
Rounding each down to an even integer loses at least one for every interval just counted, so the resulting sum is at most \(\nu_P\).
For each linear factor \(L\) of \(K_P\), let \(e_L(G)\) denote its multiplicity in a homogeneous binary form \(G\).
The product of the \(Q_P^r\) divides \(K_P\), giving
\[
  2\lfloor e_L(K_P)/2\rfloor \ge 2\lfloor r/2\rfloor\sum_Q e_L(Q_P).
\]
This counts common tangents with their full combined multiplicities, even for several branches of one factor.
Summing over \(L\) proves the bound.
By (1), a single component with \(\nu_P\le1\) at all its intersections suffices for squarefreeness.
In particular this holds if the full ordered sequence of weights has at most one sign change.

<a id="regular"></a>
## A second local test from the regular part

At each intersection \(P\) separate the poles by writing
\[
 H(P\exp z)=A(z)+B(z),\qquad
 A(z)=\sum_{j\in I(P)}\frac{2c_j}{\ell_j(z)},\qquad
 B(z)=\sum_{k\ge0}B_k(z),
\]
where \(B\) is analytic and \(B_k\) is homogeneous of degree \(k\).
The expansion of \((e^x+1)/(e^x-1)\) starts with \(2/x+x/6\).
It follows that
\[
 B_0=\sum_{j\notin I(P)}c_j h_j(P),\qquad
 B_1=\frac16\sum_{j\in I(P)} c_j\ell_j
       +\frac12\sum_{j\notin I(P)} c_j(1-h_j(P)^2)\ell_j.
\]
All multipliers of \(c_j\ell_j\) in \(B_1\) are positive real numbers since the finite \(h_j(P)\) are purely imaginary.

Let \(B_k\) be the first nonzero homogeneous term, whose existence is shown below.
For any list of pairwise nonassociate irreducible factors \(Q\) with \(Q^r\mid F\), one has
\[
                \prod_Q Q_P^{r-1}\mid B_k.                         \tag{2}
\]
Indeed, for the radial operator \(E=z_1\partial_{z_1}+z_2\partial_{z_2}\), one has \((E+1)H=(E+1)B\) since \(A\) is homogeneous of degree \(-1\).
In the local coordinates,
\[
 D^2(E+1)H=D(E+1)F-F\,ED
\]
is divisible by \(\prod_Q Q^{r-1}\) by the product rule.
On the left the lowest form is proportional to \((\prod_{j\in I(P)}\ell_j)^2(k+1)B_k\).
Each \(Q_P\) is coprime to this product of linear denominators, proving (2).
In particular a repeated factor through \(P\) requires \(B_0=0\), and \(r\ge3\) requires \(B_1=0\) as well.

The search for \(k\) can stop at the least positive odd integer \(d\) at least as large as the number of sign changes in the full ordered sequence.
For every positive odd \(d\) the form \(B_d\) is
\[
          (-1)^{(d-1)/2}\sum_j c_j \gamma_{j,d}\ell_j^d,
          \qquad \gamma_{j,d}>0.
\]
For a polar term write \((e^x+1)/(e^x-1)=2/x+\sum_{a\ge1}b_a x^{2a-1}\).
The differential equation \(h'=(1-h^2)/2\) for this function gives \(b_1=1/6\) and
\[
          (2a+1)b_a=-\tfrac12\sum_{j=1}^{a-1}b_j b_{a-j}\qquad(a\ge2),
\]
so the signs alternate strictly.
For a finite term use the same differential equation for \(h(x)=(M_j(P)e^x-\epsilon_j)/(M_j(P)e^x+\epsilon_j)\).
The function \(g(t)=-\mathrm{i}h(\mathrm{i}t)\) has real initial value and \(g'=(1+g^2)/2\).
Every odd derivative of \(g\) at zero is positive, since starting with the polynomial \(u\) and iterating \((1+u^2)(d/du)/2\) gives nonnegative coefficients and lowest degree zero at odd steps and one at even steps.
This proves the asserted signs.

If \(B_d=0\), expanding on \(z=tp+u q\) gives
\[
       \sum_j c_j\gamma_{j,d}(p\cdot w_j)^d f(\tau_j)=0
       \qquad(\deg f\le d).
\]
Choose a polynomial with a simple root between each successive pair of slopes where the weights change sign, no other roots and overall sign chosen so \(c_j f(\tau_j)>0\) for all \(j\).
At the indicated odd degree bound this contradicts the displayed equality.

For each pole intersection define
\[
 U_r(P)=\sum_{L\mid K_P}
 \min\left\{
        \left\lfloor\frac{e_L(K_P)}r\right\rfloor,
        \left\lfloor\frac{e_L(B_k)}{r-1}\right\rfloor
      \right\},
\]
summing once over each distinct linear factor up to scalar, including the direction at infinity.
One may omit the second entry in the minimum when the checked coefficients of \(B\) all vanish.
The product of all \(Q_P^r\) divides \(K_P\).
Combining this with (1) and (2) gives the simultaneous tests
\[
                 \sum_Q W_i(Q)\le
                 \sum_{P\in C,\ |I(P)|\ge r+1} U_r(P)               \tag{3}
\]
for every \(i\) and every component \(C\) of its denominator.
A right side below two excludes positive area, and a zero right side excludes all factors of multiplicity at least \(r\).
These tests keep the same weights, signs and vectors for all local forms and all components.

<a id="smooth"></a>
### If the linear term does not vanish

Suppose \(Q(P)=0\), \(r\ge2\) and \(B_1\ne0\).
Then (2) forces \(r=2\), \(Q_P\) proportional to \(B_1\) and \(Q\) smooth at \(P\).
Choose \(v\ne0\) with \(B_1(v)=0\) and \(u\) with \(b=B_1(u)\ne0\).
Write
\[
 A(v+hu)=a_m h^m+O(h^{m+1}),\qquad a_m\ne0.
\]
Here \(m\ge2\) is finite since no polar line contains \(v\), and \(K_P\) is nonzero and divisible by \(B_1^2\).
In coordinates \(z=tv+yu\) there is a formal solution \(y=y(t)\) of \(Q=0\) of order at least two, obtained successively since the coefficient of \(y\) is nonzero.
Both \(H\) and \(\partial_y H\) vanish on this solution in the Laurent series field by \(Q^2\mid F\), since the denominator has a nonzero leading term there.
The solution cannot be \(y=0\), since \(\partial_y A(tv)=0\) and \(\partial_y B(tv)=b+O(t)\).
Write \(y(t)=a t^\lambda+O(t^{\lambda+1})\) with \(a\ne0\).
The identity \(A(tv+yu)=t^{-1}A(v+(y/t)u)\) shows that the leading term of \(\partial_y A\) has exponent \((m-1)(\lambda-1)-2\).
Cancellation with \(b\) therefore requires
\[
 (m,\lambda)\in\{(2,3),(3,2)\},
 \qquad m a_m a^{m-1}+b=0.
\]
Now \(A\) has order \(\lambda\) on the solution with leading coefficient \(a_m a^m\).
The equation \(H=0\) further requires
\[
 B_j(v)=0\quad(0\le j<\lambda),\qquad
 B_\lambda(v)=-\frac{m-1}{m}ba.
\]
These conditions can discard a possible tangent even after it passes the two lowest-form tests.

<a id="example"></a>
## Two repeated faces and repeated tangent directions without a repeated factor

Take all \(\epsilon_i=1\), put weight \(18\) on \((1,1)\) and use the following weights on each listed vector and its coordinate swap.

| Vector | Weight |
| --- | ---: |
| \((1,2)\) | \(-36\) |
| \((1,3)\) | \(18\) |
| \((2,3)\) | \(-105\) |
| \((4,3)\) | \(175\) |
| \((4,5)\) | \(-61\) |

All eleven vectors are pairwise nonproportional, the total weight is zero and each coordinate normal gives \(L_n(T)=18T(T-1)^2\).
On \(XY=-1\) all other denominators can vanish only at \(P=(1,-1)\) or its swap, since their exponent differences have absolute value one or two.
At \(P\) the seven polar indices are those with odd second coordinate.
Substitution into the formula for \(K_P\) gives
\[
 K_P(1,t)=t^2(2313t^4+14823t^3+35077t^2+33933t+11294).
\]
The quartic is squarefree.
Modulo eleven the successive nonzero remainders in the Euclidean algorithm starting with the quartic and its derivative are \(5t^2-t,-3t-2,-2\), with no degree loss on reduction of the quartic.
Its constant term is nonzero and the full form has degree six in \(t\), so the only repeated direction is \((1,0)\).
The sums of the weights times the first coordinates are \(264\) at polar indices and \(-131\) at the remaining indices, where each \(h_j(P)=0\).
Thus \(B_1(1,0)=264/6-131/2=-43/2\ne0\).
The repeated direction fails (2), and the same exclusion holds at the swapped point by symmetry.
Consequently the right side of (3) on \(XY=-1\) is zero for \(r=2\) and \(F\) is squarefree.

The nontorsion qualification for binomial factors is necessary.
For \(w_i=(1,1),(2,1),(3,1)\), weights \(1,-2,1\) and all signs positive, both \(H\) and \(X\partial_X H\) vanish identically on \(X=1\) as rational functions of \(Y\).
Indeed the weights and their products with the first coordinates both sum to zero.
Thus \((X-1)^2\mid F\).
Neither this torsion example nor the preceding exclusions settle the [cost of high multiplicity at varying nontorsion points](Yin_C_G0963_v1.md#criterion).

## Assessment history

### Decision component-tests

| Field | Value |
| --- | --- |
| date | 2026-12-29T01:13 |
| status | proved |
| reason | I accept the combined restrictions after independent verification of the simultaneous local divisibilities and both examples. Existence of a repeated positive area factor remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Question](#origin) | The pole components and pairwise nonproportional vectors under a positive functional. |
| statement | [Face restrictions](#faces) | Exclusion of nontorsion translates and the simultaneous restrictions on all repeated factors including (1) through (3) and the smooth branch conditions. |
| argument | [Directions](#faces) | Inversion, the lowest coefficients, the intersection of two sets of minimal projections and the equal modulus case. |
| argument | [Intersections](#intersection) | Counting every pole component, tangent exclusion and equality (1). |
| argument | [Signs](#signs) | Real intervals, the direction at infinity and combined multiplicities at common tangents. |
| argument | [Regular part](#regular) | Radial differentiation, the sign pattern in odd degree, finite stopping rule and the simultaneous local tests. |
| argument | [Smoothness](#smooth) | The two possible pairs of orders and the necessary identities in the formal expansion. |
| argument | [Examples](#example) | Squarefreeness in the presence of two repeated faces and directions, and a repeated torsion binomial. |
| support | [Progressions](Yin_C_G0963_v4.md#progression) | Earlier special geometry of the least coefficients. |
| support | [Cost criterion](Yin_C_G0963_v1.md#criterion) | Distinction between torsion examples and the required varying nontorsion zeros. |
| review | [R2541](../audits/reviews/Yin_R_G2541_v1.md#finding) | Isolated independent review of all seven sections and both comparisons, including a separate calculation for the eleven vectors. |

## Current assessment

[Selected decision](#decision-component-tests)
