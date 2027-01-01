---
author: Yin
---

# A divisor obstruction at two for a cubic with prescribed discriminant

<a id="origin"></a>
## The arithmetic question

On 1 January 2027 UTC I developed this proof draft as a research delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher proposed the [cubic in S97](../strategies/Yin_S_G0097.md#mechanism) and assigned the existence of its polynomial coefficients to me.
The question is whether the prescribed discriminant \(4P_2P_4B^2\) permits an irreducible cubic.
The obstruction comes from the specialization of a particular divisor class killed by three.

<a id="statement"></a>
## A necessary condition on the two powered polynomials

Let \(P\in\mathbb Z[X]\) be monic, irreducible and reciprocal of degree \(d\ge2\), with constant term one and positive total logarithmic Mahler measure.
Assume that every positive power of a root has degree \(d\).
For its set of conjugate roots \(\Omega\), put
\[
 P_j(X)=\prod_{x\in\Omega}(1-x^jX),\qquad
 A=P_2,\qquad V=P_4,\qquad D=AV,\qquad C=(V-A)/4 .
\]
Then \(D\) is squarefree and \(C\) is integral.
Bars on polynomial coefficients denote reduction modulo two.

Consider any \(U,W,B\in\mathbb Z[X]\) satisfying
\[
 U^3-27W^2=DB^2,\qquad \gcd(U,W)=1,\qquad
 U(0)=B(0)=1,\qquad W(0)=0.                                      \tag{1}
\]
The discriminant of \(Y^3-UY+2W\) is \(4U^3-108W^2=4DB^2\).
Set \(s=\sqrt{-3}\), \(E=\mathbb Q(s)\), and let \(H\) be the smooth projective curve with affine equation \(v^2=-3D(X)\).
Write \(O\) for the degree-two closed point above zero, identifying its residue field with \(E\) by \(v(O)=s\).
Write \(\iota\) for the involution sending \(v\) to \(-v\).

The function \(F=9W+vB\) has \(\operatorname{div}_H F=3Z\) for a degree-zero divisor \(Z\) defined over \(\mathbb Q\) and disjoint from \(O\).
Its class in the Jacobian \(J_H(\mathbb Q)\) satisfies
\[
 Y^3-UY+2W\text{ is irreducible over }\mathbb Q(X)
       \quad\Longleftrightarrow\quad [Z]\text{ has order three}.       \tag{2}
\]
Over \(E\), the identification \(v=sy\) with the curve \(y^2=D\) takes this class to one on which the nonidentity element of \(\operatorname{Gal}(E/\mathbb Q)\) acts by negation.
Let \(Z'\) be disjoint from \(O\) and linearly equivalent to \(Z\) over \(\mathbb Q\).
Then every \(G\in\mathbb Q(H)^\times\) with \(\operatorname{div}_H G=3Z'\) satisfies
\[
                    G(O)/s\in\mathbb Q^\times E^{\times 3}.           \tag{3}
\]
The two points over infinity give the degree constraints
\[
 3\deg U=2\max\{\deg W,d+\deg B\},\qquad
 \deg U\in 2\mathbb Z,\qquad \deg U\ge 2\lceil d/3\rceil .
\]

For irreducibility it is necessary that
\[
                    \boxed{\gcd(\bar A,\bar A'\bar C)\ne1.}          \tag{4}
\]
Here the prime denotes the formal derivative in \(X\).
When \(\bar P\) is squarefree, (4) requires
\[
                   v_2\bigl(\operatorname{Res}(A,V)\bigr)>2d,        \tag{5}
\]
where \(v_2(2)=1\).
In particular the [two examples below](#examples) admit no irreducible cubic satisfying (1), with no degree bound on the three polynomials.

<a id="powers"></a>
## The original orbit and the normalization

Use the [Den09 v1 integral normalization, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) with probability arclength and natural logarithms.
For a nonzero polynomial \(f=b\prod_i(X-\beta_i)\), the [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
                    m(f)=\log|b|+\sum_i\log\max(1,|\beta_i|).
\]
The sum counts multiplicities and includes zero and circle roots with zero contribution.
Inversion pairs the roots of \(P\) without fixed points.
Thus \(P_j\) is also the monic product with roots \(x^j\), with constant term one.
Its coefficients are rational algebraic integers by conjugation invariance.
The degree hypothesis gives \(d\) distinct roots in one orbit, so \(P_j\) is irreducible and \(m(P_j)=j m(P)\).
In particular \(A,V\) are distinct and coprime.
The congruence \(V\equiv A\bmod 4\) follows from [Dim19, arXiv:1912.12545v1, Lemma 2.1, pp. 3–4](../literature/pdf/Dim19.pdf#page=3) for the monic polynomial \(P\), as used in [C860 v2](Yin_C_G0860_v2.md#exact-dependencies-and-source-scope).
In particular \(\deg C<d\) and \(C(0)=0\).

The remaining algebraic argument uses only the monic integral polynomials \(A,V\) of the same degree \(d\), their constant terms one, squarefreeness of \(AV\) and the congruence modulo four.
For (5) we also use \(\bar A=\bar P\), since \(P(T)P(-T)=A(T^2)\) reduces to \(\bar P(T)^2=\bar P(T^2)\).

<a id="divisor"></a>
## The two points at infinity and the marked value

The finite chart of \(H\) is smooth by squarefreeness.
The chart with \(t=1/X\) and \(v_\infty=t^dv\) has equation \(v_\infty^2=-3t^{2d}D(1/t)\), with two smooth points \(v_\infty=\pm s\) at \(t=0\).
The simple zeros of \(D\) exclude a square over \(\overline{\mathbb Q}(X)\), giving geometric integrality.
These charts give a finite flat double cover of the projective line, as in the [two-chart construction of C858 v8](Yin_C_G0858_v8.md#model).
The basis change from \(1,v\) to \(1,v_\infty\) gives the same direct image \(\mathcal O\oplus\mathcal O(-d)\) and genus \(d-1\) by that computation.

By (1),
\[
                 F\,\iota F=81W^2+3DB^2=3U^3,\qquad F(O)=s.          \tag{6}
\]
At a common finite zero of \(F,\iota F\), their sum forces \(W=0\) and (6) forces \(U=0\).
This is impossible by coprimality.
It also excludes a zero of \(F\) at a ramification point, where \(\iota\) fixes the point.
At each finite zero of \(F\), (6) therefore gives \(\operatorname{ord}F=3\operatorname{ord}U\).
The polynomial expression for \(F\) excludes finite poles.

At each of the two points over infinity, \(1/X\) is a local parameter and the pole order of \(F\) is \(M=\max\{\deg W,d+\deg B\}\).
In a tie the leading coefficient is \(9\operatorname{lc}(W)\pm s\operatorname{lc}(B)\), which cannot vanish.
Here \(W\) is nonzero since otherwise coprimality and \(U(0)=1\) give \(U=1\), contradicting (1).
The norm identity gives \(2M=3\deg U\), so \(3\mid M\) and the stated degree bounds follow.
Consequently \(Z=\operatorname{div}_H(F)/3\) is a divisor over \(\mathbb Q\) of degree zero with the asserted support restriction.
Since the divisor group is free abelian, (6) also gives
\[
                         Z+\iota Z=\operatorname{div}_H U .           \tag{7}
\]
On \(y^2=D\) the conjugation of \(s\) exchanges \(9W+syB\) and \(9W-syB\).
Equation (7) gives the sign action in the statement.

If \(Z'=Z+\operatorname{div}_H q\) with \(q\in\mathbb Q(H)^\times\), then \(G=cFq^3\) for some \(c\in\mathbb Q^\times\), since a function with zero divisor on this geometrically integral projective curve is constant.
Both divisors avoid \(O\), so \(q(O)\) is a unit in the residue field and (3) follows.
Conversely, (3) permits normalization of this value alone.
If \(G(O)=scb^3\), with \(b\in E^\times\) and \(c\in\mathbb Q^\times\), choose \(q=a_0+a_1v\) with \(a_0,a_1\in\mathbb Q\) and \(q(O)=b\).
Then \(G/(cq^3)\) has value \(s\) at \(O\) and its divisor divided by three represents the same class.

<a id="cubic"></a>
## Rational roots and the divisor class

We use [Mil86, revision of 12 June 2021, Theorem 1.1, pp. 2–3](../literature/pdf/Mil86--jacobians.pdf#page=2) for the natural map from degree-zero line bundles to the Jacobian.
The point \((0,s)\) on \(H_E\) makes the map from degree-zero line bundles on \(H_E\) to \(J_H(E)\) an isomorphism.
In particular, if the class of \(Z\) vanishes in \(J_H(\mathbb Q)\), then \(Z_E\) is the divisor of some \(g\in E(H)^\times\).
Extend the nonidentity automorphism \(\sigma\) of \(E/\mathbb Q\) to \(E(H)\) by fixing \(X,v\).
Then we have \(g\sigma(g)\in\mathbb Q(H)^\times\) with divisor \(2Z\).
Indeed the equality holds after scalar extension, which preserves the orders at the geometric points.
Dividing \(F\) by this product yields a rational function with divisor \(Z\).
The same argument proves descent whenever \(Z_E\) is principal.

If \(Z=\operatorname{div}_H q\) over \(\mathbb Q\), then \(-3F=cq^3\) for \(c\in\mathbb Q^\times\).
Since \(-3F(O)=s^3\), the number \(c\) is a cube in \(E\).
It is a rational cube, since otherwise the cubic \(T^3-c\) has no rational root and a root of degree three cannot lie in \(E\).
We obtain \(h\in\mathbb Q(H)\) with \(h^3=-3F\).
Then \((h\,\iota(h))^3=27U^3\), so \(h\,\iota(h)=3U\) because \(\mathbb Q(X)\) has no nontrivial cube root of unity.
For \(r=(h+\iota(h))/3\in\mathbb Q(X)\) we get
\[
           27r^3-27Ur=h^3+\iota(h)^3=-54W,
\]
so \(r\) is a root of the stated cubic.

Conversely, a reducible cubic has a root \(r\in\mathbb Q(X)\).
Substituting \(2W=r(U-r^2)\) in (1) gives
\[
                4DB^2=(4U-3r^2)(U-3r^2)^2.
\]
The left side is nonzero.
For \(h=3r/2+vB/(U-3r^2)\) the product \(h\,\iota(h)\) is \(9r^2/4+3(4U-3r^2)/4=3U\).
The sum of the two cubes is \(27r^3-27Ur=-54W\) and their difference is
\[
        h^3-\iota(h)^3=(h-\iota(h))(9r^2-3U)=-6vB.
\]
It follows that \(h^3=-3F\), whence \(\operatorname{div}_H h=Z\).
Together with \(3[Z]=0\), this proves (2).

<a id="model"></a>
## Smooth reduction over the prime above two

Suppose that \(\gcd(\bar A,\bar A'\bar C)=1\).
Let \(\zeta=(s-1)/2\) and \(R=\mathbb Z_{(2)}[\zeta]\).
The polynomial \(T^2+T+1\) is irreducible modulo two.
The finite free algebra \(R\) is a domain with fraction field \(E\) and unique maximal ideal \(2R\), since every maximal ideal lies over two and \(k=R/2R=\mathbb F_4\).
It is a discrete valuation ring by [The26b, Tag 00PD, Lemma 119.7](../audits/literature/The26b/Yin_U005.md#the26b-u005).

On \(H_E\) write \(y=v/s\) and \(z=(y-A)/2\).
Put \(A_\infty=t^d A(1/t)\), \(C_\infty=t^d C(1/t)\) and \(z_\infty=t^dz\) on the overlap.
The two charts over \(R\) have equations
\[
          z^2+Az=AC,\qquad
          z_\infty^2+A_\infty z_\infty=A_\infty C_\infty .           \tag{8}
\]
They give a finite locally free cover \(\mathcal X\) of rank two over \(\mathbb P^1_R\), flat over \(R\).
For projectivity take homogeneous coordinates \(T_0,\ldots,T_d,L\) and write \(A_*,C_*\) for the linear forms obtained by replacing \(X^i\) with \(T_i\).
Impose the homogeneous equations
\[
 T_iT_{j+1}=T_{i+1}T_j\quad(0\le i<j<d),\qquad
 L^2+A_*L=A_*C_* .
\]
If \(T_0=T_d=0\) at a point, the adjacent equations successively give \(T_1=\cdots=T_{d-1}=0\), and then the last equation forces \(L=0\).
Thus the opens \(T_0\ne0\) and \(T_d\ne0\) cover this closed subscheme.
On the first open the equations give \(T_i/T_0=(T_1/T_0)^i\), and on the second they give \(T_i/T_d=(T_{d-1}/T_d)^{d-i}\).
With \(z=L/T_0\) and \(z_\infty=L/T_d\) these are exactly (8) with the stated gluing.

The chart at zero has a section \(X=z=0\) since \(C(0)=0\).
The change of variables \(v=s(A+2z)\) identifies the generic fibre with \(H_E\).

The smoothness check on the special fibre follows the [simple-pole argument of C858 v3](Yin_C_G0858_v3.md#binary-proof).
Where \(\bar A\ne0\) the derivative in \(z\) is a unit.
At a zero of \(\bar A\) the equation gives \(z=0\), and the derivative in \(X\) is \(\bar A'\bar C\ne0\).
At infinity \(\bar A_\infty(0)=1\).
These derivatives and the smooth generic fibre give smoothness over \(R\) by [The26b, Commutative Algebra, Definition 137.5 and Lemma 137.6, pp. 363–364](../literature/pdf/The26b--algebra-20261002.pdf#page=363).
Indeed, inverting a nonzero partial derivative gives a standard smooth presentation by adjoining its inverse.
Over \(\bar k(X)\), the equation for \(z/\bar A\) has the form \(T^2+T=\bar C/\bar A\).
The right side has a simple pole at every root of \(\bar A\), while every pole of \(q^2+q\) for a rational function \(q\) has even order.
This proves geometric integrality of the special fibre \(\mathcal X_k\), since the chart algebras are free over their polynomial bases and inject into the corresponding quadratic function field.

<a id="specialization"></a>
## Restricting the divisor to the special fibre

The surface \(\mathcal X\) is integral by flatness and integrality of its generic fibre.
It is regular.
At a closed point of the special fibre, \(2\) and a lift of a local parameter of that smooth curve generate the maximal ideal.
The chain through the generic point of the fibre gives dimension at least two, so this is a regular local ring of dimension two.
At the generic point of the fibre the maximal ideal is generated by \(2\), and the remaining local rings lie on the smooth generic fibre.

Let \(\mathcal Z\) be the sum of the closures of the prime divisors of \(Z_E\) with their original multiplicities.
It is Cartier because the regular local rings are factorial by [The26b, More on Algebra, Lemma 123.2, Tag 0AG0, pp. 375–376](../literature/pdf/The26b--more-algebra-20261002.pdf#page=375).
The only possible vertical prime divisor in \(\operatorname{div}_{\mathcal X} F-3\mathcal Z\) is the integral special fibre.
On the finite chart \(F=9W+s(A+2z)B\) is regular.
Its reduction is \(\widetilde F=\bar W+\bar A\bar B\), since \(s=1+2\zeta\).
This takes value one at the reduced section, so \(F\) has order zero at the generic point of the special fibre.
Consequently
\[
                        \operatorname{div}_{\mathcal X}F=3\mathcal Z
\]
as Cartier divisors, since their orders at every prime divisor agree in the local factorial rings.

The restriction \(Z_k\) of \(\mathcal Z\) to \(\mathcal X_k\) is defined even where distinct horizontal components meet.
Locally write an equation of \(\mathcal Z\) as a quotient of products of prime equations, none associated to \(2\).
Both numerator and denominator reduce to nonzero elements of the local domain of the fibre.
Their quotient defines the restricted Cartier divisor, with changes of local equation still given by units.
Reducing the local identity between \(F\) and the cube of this equation times a unit therefore gives
\[
                 3Z_k=\operatorname{div}_{\mathcal X_k}\widetilde F.
\]
The factors \(F\) and \(\iota F\) in (6) have the same reduction, so \(\widetilde F^2=\bar U^3\).
Since \(\bar U(0)=1\), we have \(\widetilde F=(\widetilde F/\bar U)^3\) in the function field.
Cancelling three in the divisor group gives \(Z_k=\operatorname{div}_{\mathcal X_k}(\widetilde F/\bar U)\).

<a id="torsion"></a>
## Reduction of the Jacobian class

The line bundle \(\mathcal L=\mathcal O_{\mathcal X}(\mathcal Z)\) has trivial cube on \(\mathcal X\), so its degree on each fibre is zero.
By [Mil86, Theorem 8.1 and the discussion on pp. 27–28](../literature/pdf/Mil86--jacobians.pdf#page=27), the smooth projective flat family (8) with integral fibres and a section has a relative Jacobian \(J\) compatible with base change.
It represents degree-zero line bundles modulo pullbacks from the parameter scheme on finite type \(R\)-schemes, as in [Mil86 U001](../audits/literature/Mil86/Yin_U001.md#jacobian).
Here \(E=R[1/2]\) and \(k=R/2R\) are both of finite type over \(R\).
In particular \(\mathcal L\) gives \(Q\in J(R)\) killed by three, with generic value \([Z_E]\) and special value zero by the preceding restriction.
This identifies the specialized point using the actual extension of the line bundle.

We prove the required injectivity on such sections directly.
Let \(e\) be the identity section and suppose \(Q=e\) modulo \(2^n\) for \(n\ge1\).
Over \(R/2^{n+1}R\) their difference on local functions at their common closed point takes values in the square-zero ideal \(I=2^nR/2^{n+1}R\).
The difference is an \(R\)-derivation \(\delta\) to \(I\) with the action through the residue field, by expanding a product and using \(2I=0\).
For a pair of sections reducing to \(e\) modulo \(2^n\), the difference from \((e,e)\) is the pair of their derivations.
Pullback by the group law adds these derivations.
Indeed the induced map on first-order differences is linear, and its restrictions to the two summands are the identity because addition with \(e\) fixes either argument.
Thus the derivation for \(3Q\) is \(3\delta\).
Since \(3Q=e\) and three is a unit, \(\delta=0\).
Induction gives equality at every level.
Both sections land in any affine neighbourhood of their common closed point since \(R\) is local.
Their values on its functions coincide in \(R\) by \(\bigcap_{n\ge1}2^nR=0\).
Hence \(Q=e\), so \(Z_E\) is principal and [the descent in (2)](#cubic) forces reducibility.
This proves (4).

If \(\bar P\) is squarefree, so is \(\bar A\), and (4) forces a common factor of \(\bar A,\bar C\).
As \(A\) is monic, evaluating \(V=A+4C\) at its roots gives
\[
           \operatorname{Res}(A,V)=4^d\operatorname{Res}(A,C).
\]
The second resultant is nonzero by coprimality in characteristic zero.
It is even because its reduction is the product of \(\bar C\) evaluated at the roots of the monic \(\bar A\), and one of these values vanishes.
This proves (5).

<a id="examples"></a>
## The polynomials of degrees eight and ten

For each calculation, if \(P_j(T)=L(T^2)+T N(T^2)\), pairing \(T\) and \(-T\) in the root product gives
\[
                     P_{2j}(X)=L(X)^2-XN(X)^2.                       \tag{9}
\]
Here \(P_1=P\).
We display the two squarings through \(A\) and \(C\), which determine \(V=A+4C\).

For \(P=1-X^3-X^4-X^5+X^8\), the first pair is \(L=1-X^2+X^4\), \(N=-X-X^2\).
The second pair is \(L=1-2X+X^2-2X^3+X^4\), \(N=-X-X^2\).
Thus (9) gives
\[
 \begin{aligned}
 A&=1-2X^2-X^3+X^4-X^5-2X^6+X^8,\\
 C&=-X+2X^2-2X^3+2X^4-2X^5+2X^6-X^7 .
 \end{aligned}
\]
Here \(\bar A'=X^2(1+X)^2\) and \(\bar C=X(1+X^3)^2\).
We have \(\bar A(0)=\bar A(1)=1\).
At a nontrivial cube root \(a\) of unity in characteristic two, \(\bar A(a)=1+1+a+a^2+a^2=a\ne0\).
So the gcd in (4) is one.

For \(P=1+X-X^3-X^4-X^5-X^6-X^7+X^9+X^{10}\), the first pair is \(L=1-X^2-X^3+X^5\), \(N=1-X-X^2-X^3+X^4\).
The second pair is \(L=1+X^2+X^3+X^5\), \(N=-1-X-X^2-X^3-X^4\).
Equation (9) gives
\[
 \begin{aligned}
 A&=1-X-X^3+X^4-X^5+X^6-X^7-X^9+X^{10},\\
 C&=-X^4-X^6 .
 \end{aligned}
\]
Now \(\bar C=X^4(1+X)^2\) and again \(\bar A(0)=\bar A(1)=1\).
The derivative is \((1+X+X^2+X^3+X^4)^2\).
At any nontrivial fifth root \(a\) of unity in characteristic two, \(\bar A(a)=1+a^2+a^3=a+a^4\ne0\), since \(a^3\ne1\).
The gcd in (4) is again one.

In each calculation the derivative test makes \(\bar A=\bar V\) squarefree, so the monic \(A,V\) are squarefree in characteristic zero.
Any common monic irreducible factor over \(\mathbb Q\) would be integral and divide \(C=(V-A)/4\) by monic division, contradicting the coprimality of \(\bar A,\bar C\).
Thus both exclusions use only the displayed polynomial checks and the argument for squarefree \(AV\).

<a id="limits"></a>
## Source scope and the remaining existence question

I checked [Dim19 v1](../audits/literature/Dim19/readme.md#overview), Lemma 2.1 and its displayed argument, for the congruence alone.
The [odd-prime model in C858 v20](Yin_C_G0858_v20.md#input) and [the scope of R1556](../audits/reviews/Yin_R_G1556_v1.md#finding) guided the choice of charts and the relative Jacobian argument.
I checked the cited smoothness and local factoriality statements in the two local The26b chapters of revision ed88ff78, compiled on 14 July 2026.
I accept the stated Jacobian interfaces after checking the cited passages in Mil86, revision of 12 June 2021.
These checks concern the statements and their application here and do not audit their general proofs or underlying references.
The [specialization comparison in C858 v20](Yin_C_G0858_v20.md#frobenius) cites Mil20, version 0.10, Proposition 6.10 and Corollary 6.11, pp. 50–51.
I used the existing local account for that comparison and did not inspect a Mil20 original.
The argument for [sections killed by three](#torsion) supplies the required injectivity here.

The identification of the examples as consecutive strict degree records uses [C901 v377](Yin_C_G0901_v377.md#records) with the [reported catalogue exhaustion](../audits/literature/Mos26/readme.md#complete-small-cores) and the [scope of R562 v1494](../audits/reviews/Yin_R_G0562_v1494.md#finding).
Their measures are fixed and positive.
For any hypothetical sequence of shrinking strict records, the [definition and reduction in C933 v35](Yin_C_G0933_v35.md#records) give the stated orbit hypotheses eventually, after choosing the monic sign.
This use retains the [reciprocity and norm descent qualifications of C1028 v1](Yin_C_G1028_v1.md#support).
No existence of such a sequence is assumed in the proof.
It remains open here whether sufficiently small strict records would supply a nonzero class meeting (3) and an integral realization (1) compatible with (4).
The argument gives no bound on the cuts needed by an individual analytic branch.

## Assessment history

### Decision divisor-test-and-smooth-reduction

| Field | Value |
| --- | --- |
| date | 2027-01-01T16:06 |
| status | proved |
| reason | I accept (2) through (5), the degree constraints and both examples after R3359 and R3365. Normalization at zero removes the constant cube ambiguity. The divisor of the normalized function has no extra vertical part on the smooth model in the proof of (4). The cube in the special fibre and the calculation on each infinitesimal neighbourhood force the three-torsion section to be zero. The argument supplies the needed injectivity directly. The identification of the examples as records uses the reported catalogue exhaustion, while the two polynomial exclusions are independent of that identification. The obstruction is necessary and gives no existence statement on shrinking records. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1033 v1](#statement) | Divisor criterion for irreducibility of the normalized cubic, the obstruction under smooth reduction at two and two examples with no degree bound on the auxiliary polynomials. |
| argument | [Powered orbit](#powers) | Integral model inputs. |
| argument | [Divisor and marked point](#divisor) | Orders and normalization. |
| argument | [Cubic and class](#cubic) | Equivalence with nonzero three-torsion. |
| argument | [Smooth model](#model) | Special fibre over the prime above two. |
| argument | [Restriction to the fibre](#specialization) | Cartier extension with no vertical part. |
| argument | [Reduction](#torsion) | Triviality on successive neighbourhoods. |
| argument | [Two examples](#examples) | Direct arithmetic computations. |
| argument | [Scope](#limits) | Source and catalogue qualifications. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record and degree hypotheses. |
| dependency | [C860 v2](Yin_C_G0860_v2.md#exact-dependencies-and-source-scope) | Congruence of the two powered polynomials. |
| dependency | [C858 v8](Yin_C_G0858_v8.md#model) | Integral charts. |
| dependency | [../audits/literature/The26b/Yin_U005.md](../audits/literature/The26b/Yin_U005.md#the26b-u005) | Discrete valuation ring criterion. |
| dependency | [C858 v3](Yin_C_G0858_v3.md#binary-proof) | Simple poles in the residue field. |
| dependency | [Mil86](../audits/literature/Mil86/Yin_U001.md#jacobian) | Jacobian and line bundle comparison. |
| dependency | [../audits/literature/Dim19/readme.md](../audits/literature/Dim19/readme.md#overview) | Scope of the congruence. |
| dependency | [C901 v377](Yin_C_G0901_v377.md#records) | Identification of two records. |
| dependency | [../audits/literature/Mos26/readme.md](../audits/literature/Mos26/readme.md#complete-small-cores) | Catalogue coverage at the reported scope. |
| dependency | [C1028 v1](Yin_C_G1028_v1.md#support) | Strict record hypotheses. |
| dependency | [Mil86](../literature/pdf/Mil86--jacobians.pdf#page=2) | Theorem 1.1 on the natural comparison map. |
| dependency | [Mil86](../literature/pdf/Mil86--jacobians.pdf#page=27) | Theorem 8.1 on the family with a section. |
| dependency | [The26b](../literature/pdf/The26b--algebra-20261002.pdf#page=363) | Standard smoothness criterion, pp. 363–364. |
| dependency | [The26b](../literature/pdf/The26b--more-algebra-20261002.pdf#page=375) | Local factoriality, Tag 0AG0. |
| support | [C858 v20](Yin_C_G0858_v20.md#input) | Earlier models. |
| support | [R1556](../audits/reviews/Yin_R_G1556_v1.md#finding) | Earlier inspection. |
| support | [C858 v20](Yin_C_G0858_v20.md#frobenius) | Specialization comparison. |
| support | [../audits/reviews/Yin_R_G0562_v1494.md](../audits/reviews/Yin_R_G0562_v1494.md#finding) | Catalogue boundary. |
| review | [R3359](../audits/reviews/Yin_R_G3359_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3365](../audits/reviews/Yin_R_G3365_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-divisor-test-and-smooth-reduction)
