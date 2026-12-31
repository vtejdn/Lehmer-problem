---
author: Yin
---

# How many copies of a repeated factor can a polynomial perturbation remove?

<a id="origin"></a>
## Perturbing a power of the roots

On 31 December 2026 UTC I investigated [integer-valued separation](../strategies/Yin_S_G0074.md#rate) as responsible agent for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
A strategy delegate proposed perturbing the polynomial on the powered roots by a combination of divided derivatives and asked for a substitute that could remove arbitrarily many copies of a factor at logarithmic cost.
I test that requirement directly.
The coefficients of the perturbation may be nonlinear functions of all the original trace coefficients.
The proof treats entire fibres of the power map, since several original roots can give the same powered root.

<a id="statement"></a>
## A uniform bound for all integral perturbations in the stated degree range

Use the [trace convention of C1010 v2](Yin_C_G1010_v2.md#statement).
For \(g\ge2\) take
\[
 F_c(Y)=Y^g+\sum_{j=1}^g c_jY^{g-j}=\prod_{i=1}^g(Y-y_i),\qquad
 P_c(z)=z^g F_c(z+z^{-1}).
\]
Write \(T_p(x+x^{-1})=x^p+x^{-p}\) for the monic integral polynomial at a positive integer \(p\).
It is given by the recurrence starting at \(2,Y\) with next term \(Y\) times the current term minus the preceding one.
Set
\[
 Q(z,y)=z^2-T_p(y)z+1,\qquad E_c(z)=\prod_i Q(z,y_i).
\]
Thus \(E_c=P_c^{[p]}\), with repetitions retained.
Let \(K_g\) be the real coefficient vectors with every \(y_i\in[-2,2]\).

Fix \(A\ge1\).
Let \(B_c(z)\) be a polynomial in \(z\) with coefficients in \(\mathbb Q[c_1,\ldots,c_g]\).
Use ordinary total degree in \(c\).
Suppose
\[
 \begin{gathered}
  1\le p\le A\log(2g),\qquad \deg_c B\le b\le A\log(2g),\qquad
  \deg_z B\le 2g+\Delta,\quad 0\le \Delta\le A\log(2g),\\
  H=\sup_{c\in K_g}\int_{\mathbb T}\log^+|B_c/E_c|\,d\nu
        \le A\log(2g),                                               \tag{1}
 \end{gathered}
\]
where \(b\ge1,\Delta\) are integers, \(\nu\) is probability arclength, \(\log^+t=\log\max(1,t)\) and logarithms are natural.
Let \(D\) be a positive common coefficient denominator of \(B\) and assume \(\log D\le A(\log(2g))^2\).
A common monomial shift of \(B\) is immaterial if allowed before applying the degree condition.

There is an integer
\[
              0\le j\ll_A 1+\frac{\log D}{\log(2g)}
\]
such that for **every** complex \(c\), writing \(m_y\) for the multiplicity of the distinct trace root \(y\),
\[
            \boxed{\quad\prod_{y:\,m_y>0} Q(z,y)^{(m_y-j)_+}
                                  \ \mid\ B_c(z)\quad}             \tag{2}
\]
over \(\mathbb C[z]\), where \(v_+=\max(v,0)\).
This includes \(y=\pm2\), collisions of different powered trace roots, and repeated roots of \(Q\).
In particular \(j=O_A(1)\) with integral polynomial coefficients.
If the coefficient functions take integer values on \(\mathbb Z^g\), then \(j=O_A(1+\log\log(3g))\), by taking \(D=b!\), which clears all denominators.
For this application increase the constant in the bound on \(\log D\) in terms of \(A\) if necessary.
The factorial assertion follows by taking successive finite differences at zero in each variable and expanding in products of binomial polynomials as in [C1010 v2](Yin_C_G1010_v2.md#binomial).
A product of factorials of orders summing to at most \(b\) divides \(b!\).

In particular, for \(P_c=P_0^v\) with \(P_0\) the reciprocal lift of a monic trace polynomial and \(c\) integral, the reduced denominator satisfies
\[
            m\big(E_c/\gcd(E_c,B_c)\big)
                   \le p\min(v,j)\,m(P_0) .                        \tag{3}
\]
Here the gcd is monic.
For integral polynomial coefficients, even a family of arbitrarily many perturbations satisfying (1) with the same \(A\) cannot force the left side to be \(\gg\log(2g)\) on such inputs with \(m(P_0)\to0\).
The same restriction holds for the common denominator after reducing all the fractions with the same \(p\).
These claims concern the specified polynomial perturbations.
They place no uniform positive lower bound on \(m(P_0)\).

<a id="loss"></a>
## Counting the identical arguments at which an evaluation can survive

Replace \(B\) by \(DB\).
This gives integral coefficients at cost at most
\[
                      H_0=H+\log D
\]
in (1), and does not change divisibility.
Use \(B\) for this integral polynomial until the application.
If it is identically zero take \(j=0\).
Regard it as a symmetric polynomial \(B(z;y_1,\ldots,y_g)\) of separate degree at most \(b\) in each \(y_i\), by the elementary symmetric coefficient formulas.
It remains nonzero, since every monic complex polynomial factors over \(\mathbb C\), as in [Sha23, Theorem 6.33 and Corollary 6.34](../audits/literature/Sha23/readme.md#polynomials).

For an indeterminate \(x\) set \(Y(x)=x+x^{-1}\).
Let \(j\) be the greatest \(a\in\{0,\ldots,g\}\) for which
\[
       B(x^p;\underbrace{Y(x),\ldots,Y(x)}_{a},y_{a+1},\ldots,y_g)
                                 \ne0                              \tag{4}
\]
as a Laurent polynomial with independent remaining variables.
The choice \(a=0\) works because substitution of \(x^p\) for \(z\) is injective.

For any \(m>j\), expand the first \(m\) arguments about \(Y(x)\) with \(z=x^p\).
Each nonzero term involves at least \(m-j\) distinct increments.
Indeed setting any \(j+1\) of those increments to zero kills the entire polynomial by symmetry and (4).
Setting all \(m\) trace arguments equal to \(Y(t)\), with \(t\) independent, therefore gives divisibility by \((Y(t)-Y(x))^{m-j}\).
At \(x=t\) and \(x=t^{-1}\) the change \(z=x^p\) is unramified over the field of rational functions in \(t\).
Consequently \(Q(z,Y(t))^{m-j}\) divides \(B\) after this identification.
For several independent groups of equal trace arguments, these quadratic polynomials are pairwise coprime over the rational function field in the group parameters.
The product divides there, hence also before passing to the field, by division by a monic polynomial.
Specialize the group parameters to any desired nonzero complex values, allowing all coincidences and ramification.
Every complex trace value has the form \(Y(t)\) with \(t\ne0\).
This proves (2) for the \(j\) defined by (4).
It remains to bound \(j\) when \(j\ge1\).

<a id="circle"></a>
## Estimating a leading coefficient at a boundary root

Consider any specialization of the trace arguments into groups of equal powered trace.
The first group has factor
\[
             Q_*(z)=(z-t^p)(z-t^{-p})
\]
with \(t\) an indeterminate.
Its original arguments may be \(Y(\omega^a t)\) for various \(a\), where \(\omega\) is a primitive \(p\)-th root of unity.
For \(p=1\) take \(\omega=1\).
Other groups have arguments \(Y(w_i)\) with independent variables \(w_i\), and factors \(Q_i(z)=(z-w_i^p)(z-w_i^{-p})\).
Use \(m_i\) for the group sizes, including \(m_*\).
Suppose we have established divisibility by
\[
       Q_*^{m_*-k_*}\prod_i Q_i^{m_i-k_i},\qquad
                  0\le k_i\le m_i,\qquad 1\le k_*\le m_* ,
\]
where the product is over the other groups only.
Write \(G\) for the quotient, \(K=k_*+\sum_i k_i\) and
\[
         U=\left.(B/Q_*^{m_*-k_*})\right|_{z=t^p}.
\]
Suppose \(U\) is \(N\) times a nonzero Laurent polynomial in \(t,w_i\) with coefficients in \(\mathbb Z[\omega]\), \(N\ge1\) an integer.
For every \(0<\rho<1\) we claim
\[
       \log N+k_*\log\frac1{1-\rho^2}
         \le \frac{1+\rho}{1-\rho}H_0
                          +(2K+\Delta)\log(1/\rho).                 \tag{5}
\]

First take the variables on the unit circle.
The corresponding input belongs to \(K_g\).
For \(|z|=\rho\) we have
\[
       |G(z)|\le \exp\left(\frac{1+\rho}{1-\rho}H_0\right)
                    |Q_*(z)|^{k_*}\prod_i |Q_i(z)|^{k_i}.
\]
Indeed the logarithm of \(|B/E|\) in the disk is at most the Poisson extension of its boundary values.
For a numerator root \(\alpha\) of modulus less than one, the extension of \(\log|z-\alpha|\) from the circle equals \(\log|1-\bar\alpha z|\) inside and dominates the original logarithm, since the difference of the squared moduli is \((1-|z|^2)(1-|\alpha|^2)\).
For a root on or outside the unit circle there is equality.
This is the [reflected Fourier calculation of C904 v334](Yin_C_G0904_v334.md#smoothing) and the [circle formula in Hay59, Part I, §1.2](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including integrable boundary logarithms.
All denominator roots are on the circle, and the Poisson density is at most \((1+\rho)/(1-\rho)\).
The inequality is immediate as a modulus bound if the specialized numerator vanishes identically.

For each remaining root \(\alpha\) on the circle replace \(z-\alpha\) on the right by \(z/\rho-\rho\alpha\), of the same modulus on \(|z|=\rho\).
Divide \(G\) by the product of those \(2K\) new factors and by \((z/\rho)^\Delta\).
The result is analytic on \(|z|\ge\rho\) including infinity, since \(\deg_z G\le2K+\Delta\).
The [maximum modulus principle in Sha23, Corollary 7.52](../audits/literature/Sha23/readme.md#polynomials) after inversion gives
\[
       |G(t^p)|\le
        \exp\left(\frac{1+\rho}{1-\rho}H_0\right)\rho^{-2K-\Delta}
                       \prod_{\alpha}|t^p-\rho^2\alpha|.
\]
For \(k_*\) factors we have \(\alpha=t^p\), giving \(1-\rho^2\).
Every other factor has logarithmic mean zero over the independent circle variables, including the factor with \(t^{-p}\).
Also \(U=G(t^p)\prod_i Q_i(t^p)^{m_i-k_i}\) and these additional factors have logarithmic mean zero.

Apply this calculation also to every conjugate of \(\omega\).
The average logarithmic mean of \(U\) over these conjugates is at least \(\log N\).
Indeed the product of the corresponding \(U/N\) is a nonzero integral Laurent polynomial.
Its coefficients are integral by symmetry in the roots of the monic minimal polynomial of \(\omega\), using [Mil22, Theorem 5.36](../audits/literature/Mil22/readme.md#symmetric) and [the primitive product rule in Hun74](../audits/literature/Hun74/readme.md#primitive-products) applied to \(z^p-1\).
A nonzero integral Laurent polynomial has nonnegative logarithmic mean by successively taking a leading coefficient in one variable and applying [Jensen's formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope).
The positive part is bounded and the induction on the leading coefficient bounds the integral of the negative part, so the successive integrations are legitimate.
This is the [torus normalization in Den09, Section 1](../audits/literature/Den09/Yin_U001.md#mahler-measure).
Taking means in the preceding upper estimate proves (5).

<a id="initial"></a>
## A first bound using few distinct trace arguments

If a polynomial of separate degree at most \(b\) in some variables is nonzero, those variables can be specialized to a list of at most \(b+1\) independent symbols with the polynomial still nonzero.
Indeed each variable can use the same grid of \(b+1\) distinct values by successive univariate interpolation, and the surviving choice remains nonzero upon making the grid values independent.
One can also substitute \(Y(w_i)\) for these symbols since the substitutions in separate indeterminates are injective.

Apply this observation to the remaining variables in (4) with \(a=j\).
We can use (5) with \(m_*=k_*=j,\ N=1\), at most \(b+1\) other groups and \(k_i=\min(j,m_i)\) by (2).
Thus \(K\le(b+2)j\).
Take \(\rho=1-1/(8(b+2))\).
Then \(\log(1/(1-\rho^2))\ge\log(4(b+2))\) and \(2K\log(1/\rho)\le j/2\), so
\[
                j\ll(b+2)H_0+\Delta=O_A((\log(2g))^3).             \tag{6}
\]

<a id="fibre"></a>
## Completing the set of powered preimages

Work over \(\mathbb Z[\omega]\) and take all \(p\) possible arguments \(Y(\omega^a x)\), \(0\le a<p\), in the fibre over \(Y(x^p)\).
Beginning with \(j\) copies of \(Y(x)\) in (4), add these arguments one at a time as long as the specialization at \(z=x^p\) remains nonzero with independent remaining variables.
Stop when no argument can be added.
Let \(s_a\) be the resulting counts and \(s=\sum_a s_a\).
Then \(s_0=j\) and every \(s_a\le j\), by (4) with \(x\) replaced by \(\omega^a x\).
In particular \(s\le pj\).
This is a maximal choice under adding one at a time.
We need no comparison of sizes with other maximal choices.

Put \(n_0=g-s\), which is at least \(g/2\) for all sufficiently large \(g\) by (6).
Use \(\mathbf u(x)\) for the list of the \(s\) selected arguments.
Then
\[
  B(x^p;\mathbf u(x),y_1,\ldots,y_{n_0})
     = R(x;y_1,\ldots,y_{n_0})
                      \prod_{i=1}^{n_0}\big(T_p(y_i)-Y(x^p)\big),     \tag{7}
\]
where \(R\ne0\) is a Laurent polynomial in \(x\) and a symmetric polynomial in the \(y_i\), with coefficients in \(\mathbb Z[\omega]\).
Indeed for each remaining coordinate all \(p\) distinct values \(Y(\omega^a x)\) give zero by maximality.
Their monic product of linear factors is \(T_p(y_i)-Y(x^p)\).
Divisibility first holds over the fraction field.
Successive monic divisions in the separate variables give it over the original Laurent ring.
In particular \(p\le b\) if \(j\ge1\) and \(g\) is sufficiently large, by the separate degree.

Write \(\operatorname{span}_x\) for maximum minus minimum exponent in \(x\).
On the left of (7) the span is at most \(p(2g+\Delta)+2bs\).
The product on the right has span \(2p n_0\).
Since spans add for products over an integral domain,
\[
                 \operatorname{span}_x R\le 2(p+b)s+p\Delta
                                    =O_A((\log(2g))^5).           \tag{8}
\]

<a id="many"></a>
## Adding many equal arguments after division

Put \(m=\lfloor n_0/(2(b+1))\rfloor\).
We claim the specialization of \(R\) with \(m\) arguments set to \(Y(x)\) remains nonzero.
Suppose it vanished identically.
Then in the expansion about \(Y(x)\) in all \(n_0\) arguments every nonzero term involves at least \(n_0-m+1\) distinct increments.
As in (4), this follows by setting any \(m\) increments to zero.
Use the grid argument on the original nonzero \(R\) to produce a nonzero specialization on at most \(b+1\) independent symbols.
Some group of at least \(n_0/(b+1)\) arguments has a common value \(w\).
Every term after specialization is divisible by
\[
                  (w-Y(x))^{\lceil n_0/(b+1)\rceil-m+1}.
\]
This Laurent polynomial factor has span at least \(n_0/(b+1)\), contrary to (8) for large \(g\).
This proves the claim.
Apply the grid argument again to the still independent arguments of \(R\) after setting those \(m\) arguments equal to \(Y(x)\).
Denote the remaining list by \(\mathbf v\), consisting of at most \(b+1\) groups with values \(Y(w_i)\).
We have
\[
 R(x;\underbrace{Y(x),\ldots,Y(x)}_{m},\mathbf v)\ne0.
\]

<a id="coefficient"></a>
## The coefficient contributed by all choices of identical arguments

Use the original polynomial with trace arguments
\[
        \mathbf u(t),\quad m\text{ further copies of } Y(t),
                         \quad\mathbf v .
\]
The first \(s+m\) entries give \(Q_*(z)\).
We claim that \(B\) for this input is divisible by \(Q_*^m\) and that
\[
 \left.\frac{B}{Q_*^m}\right|_{z=t^p}
   =\binom{j+m}{j}(-t^{-p})^m
          R(t;\underbrace{Y(t),\ldots,Y(t)}_{m},\mathbf v)
              \prod_{y\in\mathbf v}\big(T_p(y)-Y(t^p)\big).         \tag{9}
\]
All variables \(w_i\) are independent of \(t\), so the right side is nonzero.

To check the coefficient, substitute \(z=x^p\).
For each of the first \(s+m\) arguments write evaluation at \(Y(\omega^a t)\) as evaluation at \(Y(\omega^a x)\) plus the difference of these two evaluations, in the order \(t\) minus \(x\).
These operations commute in different arguments.
In the product expansion any term with more than \(j\) unchanged evaluations in branch zero vanishes by (4).
Since that branch has \(j+m\) entries, at least \(m\) differences are needed there.
Each difference supplies a factor \(x-t\), by applying it to each monomial.
For order \(m\) there must be exactly \(m\) differences in branch zero and none elsewhere.
There are \(\binom{j+m}{j}\) identical contributions by symmetry.
For each one, the unchanged arguments are precisely \(\mathbf u(x)\), apart from \(\mathbf v\).
Formula (7) applies with the \(m\) differing arguments still free.
In expanding those differences any evaluation at \(Y(x)\) gives zero by its own factor in (7).
Only evaluation at \(Y(t)\) on all \(m\) arguments survives.
Each of their factors is
\[
       T_p(Y(t))-Y(x^p)=-x^{-p}Q_*(x^p).
\]
Since \(x^p-t^p\) has a simple zero at \(x=t\) and \(t^p\ne t^{-p}\) over the function field, this proves order at least \(m\) at \(z=t^p\) and gives (9) after division there.
For the other root, replace \(t\) by \(t^{-1}\) and \(\omega\) by \(\omega^{-1}\) in the order assertion.
The original arguments are unchanged.
The change on coefficients is complex conjugation on the cyclotomic field.
This proves divisibility by the full \(Q_*^m\).
The other independent groups permit the divisors from (2) simultaneously, by coprimality before specialization.

<a id="bound"></a>
## Using integrality to bound the number of copies

Use (5) with \(k_*=s,\ N=\binom{j+m}{j}\) by (9), and \(k_i=\min(j,m_i)\) on the other groups.
Now \(K\le(p+b+1)j\).
By (6) and \(m\gg_A g/\log(2g)\) we have for large \(g\)
\[
                 \log N\ge j\log(m/j)\ge \tfrac12 j\log(2g).
\]
Choose a fixed \(\rho\in(0,1)\) sufficiently close to one in terms of \(A\) that
\(2(p+b+1)\log(1/\rho)\le\frac14\log(2g)\).
This is possible since \(p+b+1\le(2A+1)\log(2g)\).
Consequently (5) gives
\[
            \tfrac14 j\log(2g)\ll_A H_0+\Delta ,
\]
as required.
Increasing the constant for the remaining bounded values of \(g\) is permissible since \(j\le g\).

For (3) the multiplicity list of trace roots in \(P_c\) is \(v\) times the list for \(P_0\).
For a trace root of multiplicity \(a\ge1\) in the latter list the corresponding residual quadratic can occur at most \(\min(va,j)\le a\min(v,j)\) times before combining like factors.
Therefore the reduced denominator divides the \(\min(v,j)\)-th power of \(P_0^{[p]}\), also when several quadratic polynomials coincide or have a common root.
This is divisibility of monic polynomials.
Their root contributions are nonnegative and powering multiplies their total logarithmic measure by \(p\), using the [root formula in Smy08, Sections 1–4](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
This proves (3).
At fixed \(p\) the same power with the largest allowed \(j\) works for all the reduced denominators at once.
If \(D=1\) and \(m(P_0)\to0\), (1) makes this last cost \(o(\log(2g))\).

<a id="limits"></a>
## Scope of the restriction

The proof needs the bound on the whole real set \(K_g\), including points arbitrarily close to repeated trace roots.
It uses the separate degree and the span in the polynomial variable in (8).
A large excess of this span, a bound only at a particular input, or coefficient functions with larger denominators can change the argument.
For integer-valued coefficients the extra factor \(1+\log\log(3g)\) in (3) need not be negligible for a sequence whose measure tends to zero without a prescribed rate.
No shrinking sequence is assumed to exist.

## Assessment history

### Decision repeated-factors

| Field | Value |
| --- | --- |
| date | 2026-12-31T05:25 |
| status | proved |
| reason | I adopt (1) through (9) with the stated degree and denominator hypotheses after R3045 and R3046. I checked the separate degree reduction, the specialization to the full powered fibre, the inverse root, the coefficient contributed by all identical choices and the two uses of the Poisson estimate. The same loss bound works for every complex specialization. The integer-valued case with a factorial denominator retains its additional logarithmic factor. The obstruction for a whole family uses the same powering exponent and controls a common reduced denominator. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1010 v7](#statement) | Polynomial perturbations at logarithmic cost and the specified degrees remove only boundedly many copies when their coefficients are integral polynomials. A common denominator has an explicit effect on this bound. |
| argument | [Multiplicity](#loss) | Reduction to the largest surviving repeated argument and specialization. |
| argument | [Boundary](#circle) | Poisson extension, exterior comparison and the mean of an integral coefficient. |
| argument | [First bound](#initial) | Few independent groups of equal arguments suffice. |
| argument | [Powered preimages](#fibre) | Factoring at every branch of a maximal partial specialization. |
| argument | [Extra copies](#many) | The small remaining exponent span permits a large common group. |
| argument | [Leading coefficient](#coefficient) | The exact binomial factor and the other inverse point. |
| argument | [Integral bound](#bound) | Absorbing the remaining root costs and controlling the reduced denominator. |
| argument | [Scope](#limits) | The cost of clearing denominators and extensions left open. |
| dependency | [C1010 v2](Yin_C_G1010_v2.md#statement) | Trace and powered polynomial convention. |
| dependency | [C1010 v2](Yin_C_G1010_v2.md#binomial) | Factorial denominators from finite differences. |
| dependency | [Sha23](../audits/literature/Sha23/readme.md#polynomials) | Complex factorization and maximum modulus. |
| dependency | [C904 v334](Yin_C_G0904_v334.md#smoothing) | Reflected Fourier identity. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#symmetric) | Symmetric polynomials. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integral minimal polynomial of a root of unity. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | One-variable mean and leading coefficient. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Torus normalization. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root sum with multiplicities. |
| review | [R3045](../audits/reviews/Yin_R_G3045_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3046](../audits/reviews/Yin_R_G3046_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-repeated-factors)
