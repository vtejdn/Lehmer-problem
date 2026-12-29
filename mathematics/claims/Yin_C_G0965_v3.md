---
author: Yin
---

# Cyclotomic factors in a change of the parity parts

<a id="question"></a>
## Can a factor of zero measure supply a competitor?

On 29 December 2026 UTC I tested this question as a research delegate for Sheng Yin under [S52](../strategies/Yin_S_G0052.md#competitors) and [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher proposed multiplying the trace by a factor whose lift is cyclotomic before the [change of parity parts in C965 v1](Yin_C_G0965_v1.md#exchange).
I find an obstruction to a single rational formula, an exclusion for the two small examples with a linear factor, and a restriction on the degrees of positive factors even when an exchange exists.

For any monic integral polynomial \(F\) of degree \(n\), write \(F^\sharp(z)=z^n F(z+z^{-1})\) and \(F^\dagger(t)=(-1)^n F(-t)\).
Fix monic \(T,H\in\mathbb Z[t]\) of degrees \(g,h\) with \(H^\sharp\) a product of cyclotomic polynomials, allowing multiplicity and the empty product.
Put \(P=T^\sharp\), \(d=2g\), \(R=TH\) and \(N=g+h\).
The [integral trace coordinates](Yin_C_G0933_v8.md#statement) give \(R^\sharp=PH^\sharp\) and hence \(m(R^\sharp)=m(P)\).
For monic integral \(U\) of degree \(N\) let
\[
 E=(R+R^\dagger)/2,\qquad O=(R-R^\dagger)/2,\qquad
 E'=(U+U^\dagger)/2,\qquad O'=(U-U^\dagger)/2.
\]
We seek \(\lambda>0\) real such that
\[
 E'^2+\lambda O'^2=E^2+\lambda O^2. \tag{1}
\]
The two trivial choices are \(R,R^\dagger\).

If \(P\) is a [strict record](Yin_C_G0933_v35.md#records) of measure \(\mu=m(P)>0\), the [comparison in C965 v1](Yin_C_G0965_v1.md#comparison) still excludes \(m(U^\sharp)<k\mu\) when all \(k\ge1\) positive-measure irreducible factors of \(U^\sharp\), counted with multiplicity, have degrees at most \(d\).
A factor of degree above \(d\) need not cost \(\mu\).
The degree of the full output is \(d+2h\).

<a id="cancellation"></a>
## Removing all pairs of opposite roots

Let \(K=\gcd(H,H^\dagger)\) be monic.
Then \(K^\dagger=K\), and every solution is \(U=K U_0\) for a solution \(U_0\) with input \(T(H/K)\) and the same weight.
Conversely every such solution lifts by multiplication.
Indeed every root of \(H\) is real since it has the form \(\zeta+\zeta^{-1}\) for a root of unity \(\zeta\).
The parts \(E,O\) are the corresponding parts of \(R/K\) multiplied by \(K\).
At a real zero of \(K\) of multiplicity \(j\), the order of the left side of (1) is twice the smaller order of \(E',O'\), by positivity of the weight.
Both orders are therefore at least \(j\).
Monic division gives integral quotients, and cancelling \(K^2\) gives the assertion.
This includes the full multiplicity of the zero root.

<a id="degree"></a>
## A residual orbit that must survive every cyclotomic factor

For a monic polynomial \(F\) write \(F_{[2]}(y)=\prod_{F(\alpha)=0}(y-\alpha^2)\), with multiplicities.
Take a nontrivial solution of (1).
We have \(O^2-O'^2\ne0\) since otherwise monicity in (1) would force \(E'=E\) and \(O'=\pm O\).
The weight is rational since a nonzero coefficient in \(\lambda(O^2-O'^2)=E'^2-E^2\) determines it.
Write \(\lambda=a/b\) in lowest terms with \(a,b>0\).
For any prime \(p\mid a+b\), and also for \(p=2\) when \(|v_2(\lambda)|=1\), one has
\[
             (U^\sharp)_{[2]}
        \equiv P_{[2]}(H^\sharp)_{[2]}\pmod p.                  \tag{2}
\]
Indeed \(p\mid a+b\) gives \(E'^2-O'^2\equiv E^2-O^2\), that is, \(UU^\dagger\equiv RR^\dagger\).
Lifting to \(z\) gives (2) evaluated at \(y=z^2\) because \(F^\sharp(z)F^\sharp(-z)=(F^\sharp)_{[2]}(z^2)\).
If \(v_2(a)=1\), reduction of (1) after clearing denominators first gives \(E'\equiv E\bmod 2\).
Then \(4\mid E'^2-E^2\) coefficientwise, so \(2\mid O^2-O'^2\) and \(O'\equiv O\bmod 2\).
For \(v_2(b)=1\) exchange the roles of the parts.
In particular \(p=2\) is available throughout \(|v_2(\lambda)|\le1\).

Write \(U^\sharp=Q C\) with \(Q\) the product of its positive-measure irreducible factors.
By the [measure-one characterization](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), \(C\) is cyclotomic since \(U^\sharp(0)=1\).
Over \(\overline{\mathbb F}_p\) let \(\nu_F(\xi)\) be the multiplicity of \(\xi\) in the reduction of \(F\).
Then
\[
    \nu_{Q_{[2]}}(\xi)-\nu_{P_{[2]}}(\xi)
\]
is constant on each set of primitive roots of a fixed order prime to \(p\).
Indeed the two cyclotomic products in (2) and in the output contribute only constants on such sets.
Squaring takes a [full cyclotomic orbit to a full orbit with uniform multiplicity](Yin_C_G0910_v1.md#smooth-resultants).
For \(p\nmid n\) reduction of \(\Phi_n\) consists of all primitive roots of order \(n\), each once, by separability of \(y^n-1\).
For \(j\ge1\), reduction of \(\Phi_{p^j n}\) gives \(\bar\Phi_n^{p^j-p^{j-1}}\) by the quotient \(\Phi_n(y^{p^j})/\Phi_n(y^{p^{j-1}})\).
Thus, on any order where \(P_{[2]}\) misses even one primitive root, the difference is nonnegative.

Suppose now that one residual root \(\xi\) of \(P_{[2]}\) has order \(n\) and satisfies
\[
 \#\{\xi^{\pm p^j}:j\ge0\}=d<\varphi(n).                         \tag{3}
\]
The reciprocal polynomial \(P_{[2]}\) then occupies exactly this orbit and misses some primitive roots.
Consequently \(Q_{[2]}\) contains \(\xi\), regardless of \(h\).
Choose an irreducible factor \(D\) of \(Q\) contributing this root after squaring.
If \(D\) is reciprocal, the reduction of \(D_{[2]}\) contains the entire orbit, so \(\deg D\ge d\).
Otherwise its distinct monic reciprocal partner occurs too since \(U^\sharp\) is reciprocal with constant term one.
Each of this pair has degree at least \(d/2\), by the size of the Frobenius orbit alone.

For a strict record suppose in addition \(h<g\), \(\mu<\log\theta_0\) where \(\theta_0^3-\theta_0-1=0\) and \(\theta_0>1\), and \(\mathfrak m_{2h}\ge2\mu\) in the [notation for degree minima](Yin_C_G0933_v35.md#records).
The last condition eventually holds for fixed \(h\) along any sequence with \(\mu\to0\).
Under (3), a solution with \(m(U^\sharp)<k\mu\) must have exactly one positive factor, reciprocal of degree strictly above \(d\).
Indeed every other factor outside the indicated factor or pair has degree at most \(2h\).
In the pair case both members have measure at least \(\log\theta_0>\mu\) by [Smyth's theorem](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions), while each further positive factor costs at least \(2\mu\).
In the single case even one further positive factor forces a total strictly above \(2(k-1)\mu\ge k\mu\).
The strict record condition then excludes degree \(d\) when \(k=1\).
The remaining possibility gives no contradiction to the original record.

The two [polynomials of degrees eight and ten](Yin_C_G0901_v377.md#statement) satisfy (3) at two.
Their roots modulo two have orders [17](Yin_C_G0904_v11.md#degree-eight) and [31](Yin_C_G0904_v54.md#periods), unchanged by squaring.
The first orbit has size eight since \(2^4\equiv-1\bmod17\) and the second has size ten since \(2\) has order five modulo \(31\) and inversion gives a disjoint orbit.
The respective full primitive sets have sizes sixteen and thirty.
Thus, for these inputs and \(|v_2(\lambda)|\le1\), every output has a positive reciprocal factor of degree at least \(d\) or two positive nonreciprocal partners of degrees at least \(d/2\), without a measure threshold.

<a id="linear"></a>
## A linear factor gives no exchange on either example

Let \(T\) be either of the [two traces in C965 v1](Yin_C_G0965_v1.md#examples).
If \(H/K\) has degree at most one, then for every real \(\lambda>0\) the only integral solutions of (1) are \(R,R^\dagger\).
The case \(H=K\) follows from cancellation and the cited exclusions.
After cancellation in the remaining case we have \(H=t+c\) with \(c\in\{-2,-1,1,2\}\) since every root lies in \([-2,2]\) and zero has already been removed.
The calculations use only the displayed traces, independently of the [catalogue coverage for record status](Yin_C_G0901_v377.md#records).

Write \(x=t^2\), \(e=N\bmod2\), and
\[
 E=t^e A(x),\qquad O=t^{1-e}B(x),\qquad
 E'=t^e V(x),\qquad O'=t^{1-e}W(x).
\]
Here \(A,V\) are monic integral of degree \(\lfloor N/2\rfloor\).
We use the [real node argument](Yin_C_G0965_v1.md#nodes) with the parts interchanged.
At each positive root \(\beta\) of \(B\) we have \(|V(\beta)|\le |A(\beta)|\).
For an irreducible quadratic \(B\) with \(A(\beta)\ne0\), equality at even one such root forces \(V=A\) in the cases below.
Indeed \(B\mid V\mp A\) in \(\mathbb Q[x]\) for one sign and (1) gives \(B\mid W\).
Thus \(B^2\mid V\mp A\) since
\[
 x^e(V^2-A^2)=\lambda x^{1-e}(B^2-W^2)
\]
and \(B\) divides neither \(x\) nor the other signed factor.
The degree of \(V\mp A\) is at most three, and monicity fixes the sign.
Then \(W=\pm B\).

For \(T=t^4-4t^2-t+1\), put \(J=x^2-4x+1\).
We have
\[
                 A=J-c,\qquad B=cJ-x.
\]
The two roots \(\alpha<\beta\) of \(B\) have product one and sum \(4+1/c\).
For the four indicated \(c\) the discriminants \((4c+1)^2-4c^2\) are positive nonsquares, so the roots are positive and irrational.
At either root \(y\),
\[
 c A(y)=y-c^2,\qquad c V(y)=q y+r,
 \qquad q\equiv1\pmod c,\quad r\equiv0\pmod c,
\]
where \(q,r\) are integers by subtracting \(B\) from \(c V\).
Hence
\[
 |q|(\beta-\alpha)\le|\alpha-c^2|+|\beta-c^2|.
\]
For \(c=-1,1,2\) the point \(c^2\) lies strictly between the roots.
Then \(|q|\le1\), and equality forces equality in the node bounds.
For \(c=-2\) one has \(3<\beta<4\) and \(|q|\le9/\sqrt{33}<2\).
Here \(q\) is odd, so it equals \(1\) or \(-1\).
The bound \(|q\beta+r|\le4-\beta<1\) with \(r\) even forces \(r=-4q\), again giving equality.

This leaves \(q=0\) with \(c=\pm1\).
Then \(|r|\le1-\alpha<1\), so \(r=0\) and \(V=B/c\).
At the larger root \(s\) of \(A\), which is \(4\) or \(2+\sqrt2\) for \(c=1\) or \(-1\), respectively, (1) yields \(W(s)^2=(1-s/\lambda)B(s)^2\).
Here \(B(s)=c^2-s\ne0\), so \(\lambda\ge s>2\).
Comparing the coefficients of \(x^4\) in \(W^2=B^2+x(A^2-V^2)/\lambda\) now gives
\[
                   ([x^2]W)^2=1+2/(c\lambda),
\]
strictly between zero and one or strictly between one and two.
This excludes integral \(W\).

For \(T=t^5+t^4-5t^3-5t^2+4t+3\), put \(J=(x-1)(x-4)\).
This gives
\[
               A=(x+c)J-c,\qquad B=(c+1)J-1.
\]
If \(c=-1\), \(A=x^3-6x^2+9x-3\) has three positive roots by its alternating signs at \(0,1,3,4\), and is irreducible by the rational root test.
Since \(B=-1\), the [unit resultant test](Yin_C_G0965_v1.md#units) forces \(W=\pm1\) or \(W=0\).
The latter gives \(V^2-A^2=\lambda x\), impossible since \(V+A\) has degree three.

For \(c=-2,1,2\) the primitive irreducible quadratic \(B\) has positive roots \((5\pm\sqrt{9+4/(c+1)})/2\).
At such a root \(y\), \(A(y)=(y-c^2)/(c+1)\).
Therefore
\[
      |\operatorname{Res}(B,A)|
        =|c+1|^3 \prod_{B(y)=0}|A(y)|=|B(c^2)|=1.
\]
The node bounds give \(|\operatorname{Res}(B,V)|\le1\), with the same leading coefficient factor because \(V\) also has degree three.
A nonzero resultant is an integer and forces equality at both nodes, already treated.
Otherwise \(B\mid V\), impossible for \(c=1,2\) by primitivity and the nonunit leading coefficient of \(B\).
For \(c=-2\) divisibility would give \(5\mid V(0)\), whereas \(V(0)=\pm A(0)=\pm6\).
This exhausts the linear factors.

<a id="formula"></a>
## No rational formula valid for every integral input

Fix \(g\ge4\) and a single \(H\) as above, of any degree.
Write \(T=t^g+\sum_{j=1}^g u_j t^{g-j}\).
Suppose the coefficients of \(U\) are rational functions over \(\mathbb Q\) in \(\mathbf u=(u_1,\ldots,u_g)\), defined and integer-valued on all of \(\mathbb Z^g\).
Suppose that at every such input \(U\) is monic of degree \(N\) and (1) holds for some positive weight, allowed to depend arbitrarily on that input.
Then the formula is identically \(R\) or identically \(R^\dagger\).

First, every coefficient is polynomial in \(\mathbf u\).
If a reduced denominator depends on one variable, specialize the other variables to integers preserving the denominator degree and coprimality in that variable.
Such a choice exists by avoiding zeros of the leading coefficient and of the nonzero univariate resultant after removing contents, also keeping any contents nonzero.
A nonzero polynomial cannot vanish on an entire integer grid, by induction on the number of variables.
After clearing constant denominators, the specialized numerator and denominator are coprime over \(\mathbb Q\).
An integral polynomial combination of them is a fixed nonzero integer by the polynomial Bezout identity with denominators cleared.
At each integer argument the specialized denominator divides that integer, contrary to its growth.
By [cancellation](#cancellation) we may assume \(\gcd(H,H^\dagger)=1\) and \(H(0)\ne0\).
Indeed division by the fixed monic \(K\) preserves the polynomial dependence, and the remainder vanishes identically since it vanishes on the integer grid.

Use \(H_+=(H+H^\dagger)/2\) and \(H_-=(H-H^\dagger)/2\).
The coefficients of \(u_j\) in \(E,O\) are respectively \(t^{g-j}H_+,t^{g-j}H_-\) for even \(j\), with the two factors interchanged for odd \(j\).
In particular, for either part \(L=E,O\) the gcd in \(\mathbb Q[t]\) of the coefficients of its linear terms in \(\mathbf u\) is \(t^\delta\), where \(\delta=0\) or \(1\) is the parity of the powers of \(t\) in \(L\).
Indeed the last two variables give both factors \(H_+,H_-\), one multiplied by \(t\), and \(\gcd(H_+,H_-)=1\).
The factor containing the constant coefficient of \(H\) has nonzero value at zero.
It follows also that \(L/t^\delta\) is irreducible in \(\mathbb Q[t,\mathbf u]\) since it is primitive and affine linear in \(\mathbf u\) over \(\mathbb Q[t]\).

Suppose the output part corresponding to one of \(E,O\) has degree at least two in \(\mathbf u\).
Call that part \(M'\) and denote the other part by \(L'\), using \(M,L\) for the corresponding inputs.
Fix any nonzero integer \(s\) outside the finite set where the highest homogeneous part of \(M'\) vanishes identically at \(t=s\).
Along \(\mathbf u=n\mathbf v\) for any integral direction where this part is nonzero, we have \(|M'(s)|>|M(s)|\) for all sufficiently large \(n\).
By (1), \(|L'(s)|<|L(s)|\) there.
Thus \(L'(s)\) is at most affine in \(\mathbf u\), since a higher homogeneous part would survive on some such direction.
Its linear part is bounded in absolute value by the absolute value of the linear part of \(L(s)\) on these directions, by division by \(n\).
Homogeneity extends the bound to rational directions where the highest homogeneous part is nonzero.
These are dense among real directions because a nonzero polynomial cannot vanish on an open set.
The linear parts are therefore proportional by containment of kernels.
The same proportionality holds for the full affine functions since \(T=(t^2-s^2)t^{g-2}\) makes \(E(s)=O(s)=0\), hence \(L'(s)=0\).

These statements for infinitely many \(s\) give \(L'=v(t)L\) over \(\mathbb Q(t)\), by vanishing of the higher coefficients and of the two-row minors of the affine coefficient vectors.
The gcd calculation after removing \(t^\delta\) shows that \(v(t)\) is polynomial.
The degrees in \(t\) of \(E,O\) are \(N,N-1\) and the corresponding output degrees are at most these, so \(v\) is constant.
If \(L=E\), monicity forces \(v=1\), giving only trivial outputs by (1).

In the remaining case \(O'=v O\), where \(v^2\ne1\) for a nontrivial output.
Then
\[
             (E'-E)(E'+E)=q(\mathbf u)O^2
\]
for a nonzero rational function \(q\), by taking the ratio of matching coefficients and using the integer grid to verify the identity.
Take \(B=O/t^\delta\) with the parity of \(O\).
It is irreducible as above and cannot divide \(E\), since the coefficients of \(u_g,u_{g-1}\) in the two input parts have determinant \(\pm t HH^\dagger\ne0\).
As \(B\) has positive \(t\)-degree, it divides no nonzero polynomial in \(\mathbf u\) alone.
Thus \(B^2\) divides one of \(E'-E,E'+E\) in \(\mathbb Q[t,\mathbf u]\).
The first has degree at most \(N-2\) in \(t\), less than \(2\deg_t B\) since \(N\ge4\).
The second has constant leading coefficient two in \(t\), whereas \(B\) has leading coefficient \(u_1+[t^{h-1}]H\), with the second summand zero for \(h=0\).
Both alternatives are impossible.
Hence both output parts are affine in \(\mathbf u\).

Now suppose the formula is nontrivial.
Then \(O^2-O'^2\) is nonzero as a polynomial, since otherwise (1) on the grid would give \(E'=E\) identically and \(O'=\pm O\) identically.
The coefficient ratio in (1) again gives a rational function \(\lambda(\mathbf u)\) and the identity over \(\mathbb Q(\mathbf u)\).
For every positive integer \(s\), the two affine functions \(E'(s),O'(s)\) vanish whenever \(T=(t^2-s^2)J\) with \(J\) monic integral of degree \(g-2\).
These inputs span the affine subspace \(T(s)=T(-s)=0\) over \(\mathbb Q\), so the output values depend only on \(T(s),T(-s)\).
Except at finitely many \(s\), \(O(s)^2-O'(s)^2\) is a nonzero polynomial in the parameters.
Evaluating (1) at any two distinct such positive integers shows that \(\lambda\) is a rational function of each of two disjoint pairs of independent variables.
Indeed the four point evaluations are independent affine coordinates by interpolation of degree at most three in the variable part of \(T\).
The two rational function fields intersect in \(\mathbb Q\), so \(\lambda\) is constant, necessarily positive by specialization.

Finally let \(\rho=i\sqrt{\lambda}\).
Over \(\mathbb C[t,\mathbf u]\) the polynomial \(E+\rho O\) is irreducible.
It is affine linear in the parameters and the coefficients of \(u_g,u_{g-1}\) are
\[
 \tfrac12\big((1+\rho)H+(-1)^g(1-\rho)H^\dagger\big),
 \qquad
 \tfrac t2\big((1+\rho)H-(-1)^g(1-\rho)H^\dagger\big).
\]
They have no common nonzero root, and the first is nonzero at zero.
Thus any factor independent of the parameters is constant.
The conjugate polynomial is likewise irreducible.
Equation (1) and monicity in \(t\) force \(E'+\rho O'\) to equal one of these two factors, proving the assertion.

<a id="limit"></a>
## What a successful choice would still need

The formula argument concerns a single rule on the entire integer coefficient space.
It leaves open a choice using a special property of strict records, including a change of \(H\) with the input.
The linear exclusion concerns the two specified traces only.
The degree argument requires an available prime satisfying (3), which is not established for arbitrary strict records or choices of the weight.
No mechanism here gives an integral nontrivial exchange with the required measure and degree control along every hypothetical sequence of shrinking records.

## Assessment history

### Decision padding

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:16 |
| status | proved |
| reason | I accept the cancellation, orbit test, linear exclusions and rigidity theorem. The degree obstruction needs the indicated prime, and the formula obstruction fixes the auxiliary factor across all inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Question](#question) | Inputs, trivial choices, measure and the limitation imposed by the output degrees. |
| statement | [Residual orbit](#degree) | The congruences, surviving factors, conditional restriction for records, cancellation, the two linear tests and rigidity of rational formulas with a fixed auxiliary factor. |
| argument | [Pairs](#cancellation) | All common opposite roots of the auxiliary polynomial with their multiplicities. |
| argument | [Linear factors](#linear) | Exhaustion for the two specified inputs after cancellation. |
| argument | [Formulas](#formula) | Integral values imply polynomials, followed by the identity on the coefficient space. |
| support | [Limits](#limit) | Dependence on the input and the need for an available prime. |
| dependency | [Exchange](Yin_C_G0965_v1.md#exchange) | The simultaneous parity change. |
| dependency | [Coordinates](Yin_C_G0933_v8.md#statement) | Integral trace lift. |
| dependency | [Records](Yin_C_G0933_v35.md#records) | Degree minima and strict inequalities. |
| dependency | [Cost](Yin_C_G0965_v1.md#comparison) | Price of each positive factor in the specified degree range. |
| dependency | [Cyclotomic products](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Factorization at measure one. |
| dependency | [Squaring](Yin_C_G0910_v1.md#smooth-resultants) | Multiplicity in a full orbit. |
| dependency | [Smyth bound](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Lower bound for a nonreciprocal pair. |
| dependency | [Examples](Yin_C_G0901_v377.md#statement) | The two polynomials. |
| dependency | [Order seventeen](Yin_C_G0904_v11.md#degree-eight) | Orbit at two for degree eight. |
| dependency | [Order thirty-one](Yin_C_G0904_v54.md#periods) | Orbit at two for degree ten. |
| dependency | [Traces](Yin_C_G0965_v1.md#examples) | The integral input pair. |
| support | [Record labels](Yin_C_G0901_v377.md#records) | Scope of prior catalogue coverage. |
| dependency | [Real test](Yin_C_G0965_v1.md#nodes) | Pointwise bounds with the parts exchanged. |
| dependency | [Units](Yin_C_G0965_v1.md#units) | Equality or vanishing in the unit resultant case. |
| review | [R2576](../audits/reviews/Yin_R_G2576_v1.md#finding) | Isolated independent review of the full claim and the necessary inputs at the stated scope. |

## Current assessment

[Selected decision](#decision-padding)
