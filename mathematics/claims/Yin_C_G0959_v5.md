---
author: Yin
---

# Integral unimodular bilinear forms with the least possible negative index

<a id="statement"></a>
## One copy with cyclotomic factors

On 28 December 2026 UTC I investigated this extension of the [Salem realization](Yin_C_G0959_v3.md#statement) in working draft D72 as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [the common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The aim is to retain the complete Mahler measure with several exterior roots and incur only the negative directions that they force.

Let \(P\in\mathbb Z[z]\) be monic, irreducible and reciprocal of degree \(2g\), with \(P(0)=1\) and \(P(1)P(-1)\ne0\).
Let \(r\) be the number of roots outside the unit circle, \(s=g-r\) the number of inverse pairs on the circle, and \(r_-\) the number of real roots below \(-1\).
For an integral unimodular bilinear form \(K\) write
\[
        G=K+K^\top,\qquad M=-K^{-1}K^\top,\qquad
        \chi_M(z)=\det(zI-M).
\]
Unimodularity permits either determinant sign.
In each construction \(M\) is semisimple and \(G\) is nondegenerate, with negative index equal to the number of exterior roots counted with multiplicity.

1. If \(r>0\), there exists such a \(K\) with
   \[
        \chi_M=P\Phi_2^b\quad(0\le b\le4)
        \qquad\text{or}\qquad
        \chi_M=P\Phi_q\quad(q\text{ an odd prime}).
   \]
   In the case requiring the prime construction, it works for arbitrarily large \(q\).
   The first alternative always suffices with \(b\le1\) for \(s=0\) and \(b\le3\) for \(s=1\).
   For \(s\le1\), \(b=0\) is possible exactly when \(|P(-1)|\) is a square.
2. For every \(P\) as above there is such a form with \(\chi_M=P^2\Phi_2^b\), where \(b=0\) or \(2\).
   One may take \(b=0\) if every prime \(p\equiv3\bmod4\) occurs with even exponent in \(|P(-1)|\).
3. There is always such a form with \(\chi_M=P^4\).
   Four is the smallest universal multiplicity if all additional factors other than copies of \(P\) are forbidden.

When \(r=0\), \(P\) itself is cyclotomic, so the second assertion also realizes a single prescribed factor with further cyclotomic factors avoiding one.
Indeed the polynomials of all power multisets of its roots have integral coefficients bounded in terms of the degree, since every root has modulus one.
Their union of root sets is finite, making every root of \(P\) a root of unity.

<a id="index"></a>
## The lower bound and determinant sign

For any such \(K\), \(G=K(I-M)\), and \(M\) preserves \(K\) and \(G\).
The real invariant subspace coming from the exterior roots, including their generalized eigenspaces, is totally isotropic for \(G\).
Indeed \(M^{-j}\) tends to zero on it, while preserving all pairings.
Its dimension therefore bounds the negative index from below, by injectivity of projection onto the negative space of a diagonalization.
For \(\chi_M=P^a C\) with \(C\) any product of cyclotomic factors avoiding one, including the empty product, \(\operatorname{sgn}\chi_M(1)=(-1)^{a r_+}\), where \(r_+\) counts the real roots of \(P\) above one.
At negative index \(ar\) this forces
\[
                         \det K=(-1)^{a r_-},
\]
since nonreal exterior roots occur in conjugate pairs.
Thus if determinant \(+1\) is separately required, an odd \(r_-\) rules out one copy with arbitrary allowed cyclotomic additions, and two copies suffice.

<a id="real"></a>
## The signature of a trace form

Write \(P(z)=z^g T(z+z^{-1})\) for the monic integral trace polynomial \(T\), using the recurrence for \(z^j+z^{-j}\).
Fix a root \(\alpha\) of \(P\) and put \(t=\alpha+\alpha^{-1}\), \(E=\mathbb Q(\alpha)\), \(F=\mathbb Q(t)\).
The map \(\alpha\mapsto\alpha^{-1}\) gives a nontrivial involution of \(E\) with fixed field \(F\), since \([E:F]\le2\).
In particular \(T\) has degree \([F:\mathbb Q]\).
Mark precisely the \(s\) real places of \(F\) with \(-2<t<2\), which become complex in \(E\).

On \(E\) use the rational bilinear form
\[
        K_c(x,y)=\operatorname{Tr}_{E/\mathbb Q}(c x\bar y),
        \qquad c\in E^\times,\qquad \bar c=-c\bar\alpha .            \tag{1}
\]
Then \(K_c(x,\alpha y)=-K_c(y,x)\), giving multiplication by \(\alpha\) as the operator \(M\).
The symmetrization has coefficient \(c+\bar c\in F^\times\).
If this coefficient is positive at all marked places, each gives two positive directions.
At a real place where \(|t|>2\), the two real factors are exchanged by the involution and the pairing has signature \((1,1)\).
At a complex place of \(F\) the two complex factors are likewise exchanged and each is a totally isotropic real plane.
Nondegeneracy gives signature \((2,2)\) there.
Consequently the negative index is \(r\).

<a id="power"></a>
## A cyclic discriminant when at most one pair is on the circle

Take the power order \(L=\mathbb Z[\alpha]\), stable under the involution since \(\alpha\) is a unit.
For either sign \(\varepsilon=\pm1\), put
\[
       c=\varepsilon\frac{\alpha^{g-1}(1+\alpha)}{P'(\alpha)}
        =\varepsilon\frac{\alpha}{(\alpha-1)T'(t)} .
\]
The second expression follows by differentiation and verifies (1) with \(c+\bar c=\varepsilon/T'(t)\).
When \(s\le1\), a single choice of sign makes this coefficient positive at every marked place.

The [power-order trace dual](Yin_C_G0904_v31.md#arithmetic) of \(L\) is \(P'(\alpha)^{-1}L\).
Hence the left and right duals for \(K_c\) coincide with \(L^\#=(1+\alpha)^{-1}L\).
In particular \(K_c\) is integral and
\[
    L^\#/L\simeq L/(1+\alpha)L\simeq\mathbb Z/N\mathbb Z,\qquad
          N=|P(-1)|.
\]
The action is scalar \(-1\), so the induced perfect pairing modulo \(\mathbb Z\) is symmetric by (1).
The class of \(x=1/(1+\alpha)\) generates this quotient and has self-pairing
\[
     K_c(x,x)
       =\varepsilon\operatorname{Tr}_{E/\mathbb Q}
           \left(\frac{\alpha^g}{P'(\alpha)(1+\alpha)}\right)
       =\frac{\varepsilon(-1)^{g+1}}{P(-1)}.
\]
Indeed the [top-coefficient formula for the trace](Yin_C_G0904_v31.md#arithmetic) picks the coefficient of degree \(2g-1\) in the reduced representative of \(\alpha^g/(1+\alpha)\).
Division by \(z+1\) gives a polynomial part of degree \(g-1\) and a remaining term \((-1)^g/(1+\alpha)\).
The latter is represented by \((-1)^{g+1}(P(z)-P(-1))/((z+1)P(-1))\).

If \(s=0\), choose the sign so the pairing is \(-1/N\).
The positive bilinear form \([N]\) has dual quotient generated by the class of \(1/N\) with pairing \(1/N\) and operator \(-1\).
Gluing the two generators diagonally therefore suffices with \(b=1\).
We recall the precise gluing criterion [below](#ideal).

Write \(N=n u^2\) with \(n\) squarefree.
For either sign write the self-pairing of \(x\) as \(c_0/N\) with \(c_0=\pm1\).
The subgroup generated by \(nu x\) is isotropic with orthogonal complement generated by \(u x\).
Factoring it out of that complement leaves order \(n\) and coefficient \(c_0/n\).
If \(n=1\) this already gives a unimodular extension, including the trivial case \(N=1\).
Otherwise the [three-dimensional correction](#cyclic) below suffices.

Conversely an exact realization of \(P\) requires \(N\) to be a square, since \(K-K^\top=K(I+M)\) is alternating and its determinant is the [square of the integral Pfaffian](Yin_C_G0455_v1.md#nonzero-endpoint-stabilization-cost).
This proves the assertion for \(s\le1\) subject to the correction below.

<a id="ideal"></a>
## The two possible discriminant actions on a fractional ideal

For any \(s\) use a fractional ideal of \(\mathcal O_E\) and \(c=a(1-\alpha)\) with \(a\in F^\times\) positive at the marked places.
The coefficient of the symmetrization is \(a(1-\alpha)(1-\bar\alpha)\), positive at those places.
The [different calculation](Yin_C_G0959_v3.md#ideal) and [ideal norm selection](Yin_C_G0959_v3.md#norm) apply with the real-place convention just given.
To check the extension of scope, the finite calculation uses only that \(\alpha\) is a unit generating the quadratic extension and \(\bar\alpha=\alpha^{-1}\ne\alpha\).
The norm selection uses the ray class field of the modulus consisting of the marked real places and Chebotarev in its compositum with \(E\).
Neither argument uses total reality of \(F\) or the number of its split real places.
The complex places contribute no signs to this modulus.

In particular define
\[
 D=\prod_{\substack{\mathfrak P\ {\rm ramified\ in}\ E/F\\
                  v_{\mathfrak P}(1+\alpha)\ {\rm odd}}}\mathfrak P ,
 \qquad
 \mathfrak D_E(1-\alpha)=D\,\mathfrak b\mathcal O_E .
\]
Here \(\mathfrak D_E\) is the absolute different and \(\mathfrak b\) is the descended ideal in [equation (5) there](Yin_C_G0959_v3.md#ideal).
There are two alternatives for the dual quotient \(I^\#/I\) of the selected fractional ideal \(I\).

* If \(E\) is outside the ray class field or the Artin class of \(\mathfrak b\) restricts trivially to \(E\) in the containment case, the quotient is \(D^{-1}I/I\).
  It is an orthogonal sum of residue lines with scalar action \(-1\), hence of symmetric spaces over the various \(\mathbb F_p\).
* Otherwise \(E/F\) is unramified at every finite place and \(D=(1)\).
  For any prescribed inert base prime the quotient can be taken to be just a line over the residue field upstairs, with the reduced action of \(\alpha\).

We use [the gluing criterion](Yin_C_G0959_v3.md#gluing) throughout.
For a finite dual quotient \(A\), an invariant subgroup on which the induced pairing vanishes and whose order squared is \(|A|\) gives an integral unimodular overlattice with unchanged rational action.
For a symmetric pairing, passing first to \(U^\perp/U\) for an invariant isotropic \(U\) is legitimate.
The pairing is perfect there, \(|U^\perp/U|=|A|/|U|^2\), and a subgroup satisfying the criterion in the quotient lifts to one in \(A\).
This follows from perfect duality, since the annihilator of \(U\) has order \(|A|/|U|\) and its own annihilator is \(U\).
All scalar corrections below adjoin a positive definite symmetric matrix as a bilinear form, so they add only eigenvalues \(-1\) and only positive directions.

<a id="angles"></a>
## Changing the sign of a norm with dependent angles

Suppose \(r>0\) and \(s>0\).
To handle a single inert line by the [common-prime argument for Salem numbers](Yin_C_G0959_v3.md#prime), we must replace the independence of all the circle angles.
Write \(u_i=\exp(2\pi i\theta_i)\), \(0<\theta_i<1/2\), for the upper-half-plane roots on the circle, \(1\le i\le s\).
Every \(\theta_i\) is irrational by irreducibility and \(r>0\).
Taking a rational basis of the span of \(1,\theta_1/2,\ldots,\theta_s/2\) beginning with \(1\) and rescaling the remaining basis elements by a common denominator gives
\[
        \theta_i/2=b_i+m_i\cdot\xi,\qquad
        b_i\in\mathbb Q,\quad 0\ne m_i\in\mathbb Z^d,
\]
where \(1,\xi_1,\ldots,\xi_d\) are linearly independent over \(\mathbb Q\).

If \(m_i,m_j\) are parallel, take nonzero integers \(a,b\) with \(a m_i=b m_j\).
Then \(u_i^a/u_j^b\) is a root of unity.
For every automorphism \(\sigma\) of the splitting field we have
\[
    |a|\,\big|\log|\sigma u_i|\big|=|b|\,\big|\log|\sigma u_j|\big|.
\]
The two sums of absolute logarithms over the Galois group agree by conjugacy and are positive because an exterior root occurs.
Thus \(|a|=|b|\), so \(m_j=\pm m_i\).

On the torus \(\mathbb R^d/\mathbb Z^d\) consider the product
\[
          f(x)=\prod_{i=1}^s\sin(2\pi(b_i+m_i\cdot x)).
\]
At a zero of the first factor, a parallel factor cannot vanish.
Indeed \(m_j=\pm m_1\) would then give \(b_j\mp b_1\in\frac12\mathbb Z\), hence \(\theta_j\equiv\pm\theta_1\bmod1\), excluded by the choice of inverse pairs.
On the real affine hyperplane \(b_1+m_1\cdot x=0\), the nonparallel factors vanish on a countable union of proper affine hyperplanes, a set of measure zero there.
In dimension one all other factors are parallel.
We can therefore cross the zero of the first sine transversely at a point where the other factors are nonzero.
The product takes both signs on nonempty open sets.

Take a common multiple \(m\) of \(8|T(2)|\) and all denominators of the \(b_i\).
The vectors \(q\xi\) modulo one are equidistributed for primes \(q\equiv1\bmod m\), by [prime rotation in a reduced progression](../audits/literature/GT12/Yin_U001.md#gt12-u001) on every nonconstant Fourier mode and trigonometric approximation.
Thus arbitrarily large such primes have
\[
       \prod_i \sin(\pi q\theta_i)=f(q\xi)<0 .
\]
No exclusion of roots with torsion quotients is needed.

<a id="inert"></a>
## A positive cyclotomic summand for the inert line

Put \(h=(q-1)/2\) and
\[
        A_q=\prod_{j=1}^h T(2\cos(2\pi j/q)).
\]
Each real trace root above two contributes \(h\) negative factors, and each below minus two contributes none.
Each conjugate pair of nonreal trace roots gives only positive products.
The trace root corresponding to \(u_i\) contributes \(h-\lfloor q\theta_i\rfloor\) negative factors.
As \(h\) is even, the sign of \(A_q\) equals the sign of the preceding sine product.
The [norm reduction and residue argument](Yin_C_G0959_v3.md#prime) now applies unchanged.
Indeed \(A_q\) is the norm of \(T(\zeta_q+\zeta_q^{-1})\) from the real cyclotomic subfield and \(A_q\equiv T(2)^h\equiv1\bmod q\) by the choice of progression.
Its absolute value is \(-1\bmod q\), forcing a prime ideal in this norm with norm \(p^f\equiv-1\bmod q\).
The reduction \(\eta\) of \(\zeta_q\) upstairs has order \(q\), satisfies \(P(\eta)=0\), and is sent to its inverse by the \(p^f\)-power map.
The bound \(q\le p^{2g}-1\) excludes \(p=2\) and primes dividing \(\operatorname{disc}P\) once \(q\) is large enough.
As in that argument, local maximality of both power orders gives inert primes in the two quadratic extensions with identical residue actions on \(\mathbb F_p(\eta)\).

Use those primes in the respective ideal norm selections.
For the cyclotomic field the [prime-order construction](Yin_C_G0959_v3.md#norm) permits the prescribed prime and introduces no other discriminant.
The two residue lines cancel by the [graph of a residue field multiplier](Yin_C_G0959_v3.md#gluing), since their two nonzero trace coefficients have quotient fixed by the common involution.
The cyclotomic summand has positive symmetrization, giving \(\chi_M=P\Phi_q\) and negative index \(r\).

<a id="cyclic"></a>
## Three positive dimensions suffice for a squarefree cyclic quotient

Let a cyclic group of squarefree order \(n>1\) have a perfect symmetric pairing with generator coefficient \(c_0/n\bmod\mathbb Z\) and scalar action \(-1\).
Choose a prime \(l>n\) with \(l\equiv-c_0\bmod n\) and \(l\equiv1\bmod4\).
These prescriptions give a reduced class, since \(4\nmid n\) and \(c_0\) is a unit modulo \(n\).
Use [the prime progression theorem for fixed modulus](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz).

There exists an odd prime \(q\ne l\) with \(q\equiv-n\bmod l\) and with \(-l\) a square modulo \(q\).
Indeed the quadratic field \(\mathbb Q(\sqrt{-l})\) is disjoint from \(\mathbb Q(\zeta_l)\).
Complex conjugation acts trivially on every quadratic subfield of the latter since \(-1\) is a square modulo \(l\), whereas \(\mathbb Q(\sqrt{-l})\) is imaginary.
Apply [Chebotarev](../audits/literature/KW22/Yin_U001.md#kw22-u001) to the automorphism acting by exponent \(-n\) on the cyclotomic field and trivially on the quadratic field.

Take \(v^2\equiv-l\bmod q\) and form the integral symmetric matrix
\[
            A=\begin{pmatrix}
              (n+q)/l&1&0\\
              1&(l+v^2)/q&v\\
              0&v&q
            \end{pmatrix}.
\]
Its trailing principal determinants from the bottom are \(q,l,n\), so \(A\) is positive definite.
The dual class of \(A^{-1}e_1\) has self-pairing \(l/n\), hence order \(n\) and generates the full quotient.
Pair it diagonally with the given generator to obtain a subgroup of order \(n\) with zero pairing, as \(l\equiv-c_0\bmod n\).
This proves the claimed correction.

<a id="scalar"></a>
## Four positive dimensions for the scalar action

Return to the first alternative of the [fractional ideal construction](#ideal).
Combine all residue spaces above each rational prime \(p\) into one symmetric nonsingular space \(V_p\) over \(\mathbb F_p\), identifying \(j/p\bmod\mathbb Z\) with \(j\bmod p\).
The action is \(-1\), so all subspaces are invariant.
By passing to the orthogonal quotient of an isotropic line repeatedly, we can reduce the dimension to at most two for odd \(p\) and at most one for \(p=2\).
For odd \(p\) the form can be diagonalized by splitting off vectors of nonzero norm.
Any binary diagonal form \(a x^2+b y^2\) with \(ab\ne0\) represents every field element \(u\), since the two sets of values of \(a x^2\) and \(u-b y^2\) each have size \((p+1)/2\) and must intersect.
Thus a diagonal ternary form represents zero nontrivially by taking its third coordinate one.
At two the self-pairing is a linear functional, so dimension at least two also gives a nonzero isotropic vector.

Let \(d\) be the product of the primes with remaining dimension two.
If \(d>1\), adjoin the one-dimensional positive matrix \([d]\).
Its dual quotient has generator \(1/p\) in its order-\(p\) part with self-pairing \((d/p)/p\bmod\mathbb Z\).
At each such \(p\), split off from \(V_p\) a line of coefficient \(-d/p\bmod p\), possible by the binary representation argument.
This line cancels the order-\(p\) part of the new quotient by diagonal gluing.
The remaining quotient has at most one line at each \(p\) and hence is cyclic of squarefree order.
The [preceding correction](#cyclic) needs at most three further dimensions, establishing the first assertion.

<a id="copies"></a>
## Two copies and four copies

Take two identical copies of the [fractional ideal form](#ideal), before any correction.
In the inert case choose any inert prime, available by [Chebotarev](../audits/literature/KW22/Yin_U001.md#kw22-u001).
The two lines cancel directly.
In fact in the common residue field with its nontrivial involution there is a \(t\) of relative norm \(-1\).
The graph of multiplication by \(t\) is invariant and cancels the identical pairings by the same [trace computation](Yin_C_G0959_v3.md#gluing), even if the reduced operator happens to be scalar.

For the scalar case use the full spaces \(V_p\) before taking any isotropic quotients.
At \(p=2\) the diagonal in \(V_2\oplus V_2\) cancels the pairing.
At \(p\equiv1\bmod4\) use the graph of multiplication by a square root of \(-1\).
For odd \(p\), any two binary forms \(a I_2\) and \(b I_2\) with \(ab\ne0\) can be cancelled together.
Choose \(x^2+y^2=-a/b\) by the binary representation argument.
The graph of
\[
                 \begin{pmatrix}x&-y\\y&x\end{pmatrix}
\]
then has the required order and zero pairing.

For \(p\equiv3\bmod4\), diagonalize \(V_p\).
The two copies of each coordinate give one binary form \(a I_2\), so pair these off, leaving one precisely when \(\dim V_p\) is odd.
In the notation of (5) in [the different calculation](Yin_C_G0959_v3.md#ideal), this dimension is \(v_p(N_{E/\mathbb Q}D)\).
It has the parity of \(v_p(|P(-1)|)\), since \(|P(-1)|=|N_{E/\mathbb Q}(1+\alpha)|\), split primes contribute equal pairs, inert primes have even residue degree over \(\mathbb Q\), and \(D\) retains exactly the odd ramified exponents.
If there are remaining primes, take \(d\) to be their product and adjoin the positive matrix \(d I_2\).
At each of them its quotient has coefficient matrix \((d/p)I_2\) over \(\mathbb F_p\), cancelling the remaining binary form.
This proves the assertion for \(P^2\).
For four copies each scalar coordinate gives two binary forms already, so no additional matrix is needed.
The inert case uses two disjoint graphs.

<a id="obstructions"></a>
## What the extra factors can repair

First consider
\[
              P_6(z)=z^6-z^4-z^3-z^2+1,\qquad
              T_6(X)=X^3-4X-1 .
\]
The cubic has no rational root, with one real root in each of \((-2,-1),(-1,0),(2,3)\) by the endpoint signs.
The quadratic lift is irreducible over the cubic field since \(t^2-4\) is negative at a real place, so \(P_6\) is irreducible and \(r=1\).
Here \(P_6(1)=-1\) and \(P_6(-1)=1\).
No \(\chi_M=P_6\Phi_2^b\) has the minimal negative index for any \(b\ge0\).
Indeed \(P_6\) and \((z+1)^b\) generate the unit ideal over \(\mathbb Z[z]\), by inverting \(P_6\equiv1\bmod(z+1)\) with a finite geometric sum modulo \((z+1)^b\).
Thus the lattice splits integrally into the corresponding kernels by the polynomial identity and Cayley–Hamilton.
The summands are orthogonal in both orders for \(K\), since the adjoint of \(M\) is \(M^{-1}\) and \(P_6(M^{-1})\) is invertible over \(\mathbb Q\) on the other summand.
Each restricted \(K\) is then unimodular.
At negative index one the \(P_6\) summand must use that direction, and its even symmetrization is unimodular since \(|P_6(1)|=1\).
Its signature difference is four, contradicting [van der Blij's congruence](../audits/literature/vdB59/Yin_U001.md#vdb59-u001).
Thus the first assertion sometimes needs a factor other than \(\Phi_2\).

For sharpness of the copy counts take
\[
              P_4(z)=z^4-z^3-z^2-z+1,\qquad
              T_4(X)=X^2-X-3 .
\]
The quadratic has nonsquare discriminant \(13\) and roots in \((-2,2)\) and \((2,3)\), so the same lift argument gives an irreducible quartic with \(r=1\).
Now \(P_4(1)=-1\).
For an exact realization of \(P_4^a\) at negative index \(a\), \(G\) would be even unimodular with signature difference \(2a\).
The same congruence forces \(4\mid a\).
For \(P_4^2\Phi_2\) at negative index two the absolute determinant is two and the signature difference is five, contradicting the [determinant-two congruence](Yin_C_G0505_v2.md#determinant-two-signature-constraint).
Thus two extra copies of \(\Phi_2\) in the second assertion can be necessary when these are the only allowed additional factors.

<a id="limits"></a>
## Scope for the measure problem

All constructions are on integral lattices, and all additional cyclotomic factors avoid one.
The operator in each case acts on the stated rational space, so passage to the overlattice alters neither the characteristic polynomial nor the real signature.
The operators are semisimple because before gluing they act by field multiplications and copies of the scalar \(-1\), and the rational operator is unchanged by gluing.
The first assertion preserves the total logarithmic Mahler measure, while the other two multiply it by exactly two and four.
No bound on the auxiliary prime in terms of the degree or measure is needed or supplied.
The arguments use the linked project results and accepted source statements at their recorded scopes without a further audit of the analytic or class field theory inputs.
They establish the minimal negative index for the stated realizations, leaving open how to control the measure uniformly as this index grows.

## Assessment history

### Decision least-index

| Field | Value |
| --- | --- |
| date | 2026-12-28T09:08 |
| status | proved |
| reason | I accept the three realization statements and sharpness examples after the independent verification. The equivalence using the square at minus one is limited to at most one circle pair as specified. The two higher multiplicities change the measure by the indicated factors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Minimum index](#statement) | One, two and four copies with the specified cyclotomic additions, determinant signs and sharper restrictions for at most one circle pair. |
| argument | [Expansion](#index) | The negative index bound and forced determinant sign. |
| argument | [Signature](#real) | Trace form at complex, real split and marked places. |
| argument | [Power order](#power) | Cyclic discriminant and the square condition for at most one circle pair. |
| argument | [Ideals](#ideal) | Two discriminant types with arbitrary archimedean places and the finite gluing rule. |
| argument | [Angles](#angles) | Sign change on the torus even with rational dependencies. |
| argument | [Inert line](#inert) | Common residue action and a positive cyclotomic summand. |
| argument | [Cyclic correction](#cyclic) | Positive ternary lattice with a prescribed squarefree pairing. |
| argument | [Scalar correction](#scalar) | At most four positive dimensions. |
| argument | [Further copies](#copies) | The parity criterion and cancellation in four copies. |
| argument | [Obstructions](#obstructions) | Need for an odd prime option, two extra roots and the universal multiplicity. |
| argument | [Scope](#limits) | Semisimplicity, signature and total logarithmic measure. |
| dependency | [C959 v3](Yin_C_G0959_v3.md#statement) | Earlier Salem realization for comparison. |
| dependency | [C959 v3](Yin_C_G0959_v3.md#ideal) | Parity of the different and discriminant ideal. |
| dependency | [C959 v3](Yin_C_G0959_v3.md#norm) | Signed ideal selection and the cyclotomic case. |
| dependency | [C959 v3](Yin_C_G0959_v3.md#prime) | Norm congruence and matching of the two inert primes. |
| dependency | [C959 v3](Yin_C_G0959_v3.md#gluing) | Integral unimodular overlattice and residue pairing. |
| dependency | [C904 v31](Yin_C_G0904_v31.md#arithmetic) | Power-order trace dual and top coefficient. |
| dependency | [C455 v1](Yin_C_G0455_v1.md#nonzero-endpoint-stabilization-cost) | Square of the integral Pfaffian. |
| dependency | [C505 v2](Yin_C_G0505_v2.md#determinant-two-signature-constraint) | Even form of determinant two in absolute value. |
| support | [GT12](../audits/literature/GT12/Yin_U001.md#gt12-u001) | Prime rotation for the nonconstant modes. |
| support | [Ked07](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) | Primes in a fixed reduced progression. |
| support | [KW22](../audits/literature/KW22/Yin_U001.md#kw22-u001) | Chebotarev in the indicated fixed composita. |
| support | [vdB59](../audits/literature/vdB59/Yin_U001.md#vdb59-u001) | Signature congruence for even unimodular lattices. |
| review | [R2470](../audits/reviews/Yin_R_G2470_v1.md#finding) | Isolated independent review of the revised statements, proofs, examples, arithmetic inputs and source interfaces. |

## Current assessment

[Selected decision](#decision-least-index)
