---
author: Yin
---

# Strict contraction of root moduli and coefficient bounds for Szegő composition

<a id="origin"></a>
## Which roots remain after common division?

On 30 December 2026 UTC I developed this argument for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [pencil construction](../strategies/Yin_S_G0068.md#mechanism) asks for two integral outputs on a line with a cyclotomic multiple of a shrinking record, with small measure at every embedding and a nontorsion root left after common division.
A search delegate proposed specializing a polarization at the extremal directions, comparing products on disjoint subsets and testing the denominators of two cyclotomic parameters.
I develop these arguments for the [real reciprocal kernels of C917 v193](Yin_C_G0917_v193.md#operators) in the [setting of C999 v2](Yin_C_G0999_v2.md#statement).
The provenance is mixed, using the [multiplier estimate in Pri08](../audits/literature/Pri08/readme.md#composition) and project deductions.

<a id="statement"></a>
## Extremal roots, integral coefficients and the cost of a denominator

Use probability arclength \(\nu\) on \(\mathbb T=\{z:|z|=1\}\) and [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) with natural logarithms,
\[
 m(U)=\int_{\mathbb T}\log|U|\,d\nu
     =\log|a|+\sum_i\log^+|\alpha_i|,
 \qquad U=a\prod_i(X-\alpha_i)\ne0.
\]
Count roots with multiplicity and put \(\log^+t=\log\max(1,t)\) for \(t\ge0\).
Write \(h(U,V)=\int_{\mathbb T}\log\max(|U|,|V|)\,d\nu\) for the joint integral.
Let \(P\in\mathbb Z[X]\) be monic irreducible reciprocal of even degree \(d\ge2\) with \(P(0)=1\) and \(0<\mu=m(P)\le1\).
Let \(C\) be any monic reciprocal product of cyclotomic polynomials, possibly one.
Require
\[
 R=PC=\sum_{l=0}^N r_l X^l,\qquad N=2n,\qquad
 \rho=\max_{R(\alpha)=0}|\alpha|>1.
\]
There is no bound on the degree or multiplicities of \(C\).
A kernel \(K\) is monic and real of degree \(N\), satisfies \(X^N K(1/X)=K(X)\) and has all roots on \(\mathbb T\).
Set
\[
 \lambda_l(K)=\frac{[X^l]K}{\binom Nl},\qquad
 B=R\star_N K=\sum_{l=0}^N r_l\lambda_l(K) X^l,\qquad
 K_+=(1+X)^N,\quad K_-=(1-X)^N .
\]

**Radius and equality.**
The output is monic reciprocal with constant one and \(0\le m(B)\le\mu\).
For \(K\notin\{K_+,K_-\}\) every root \(\beta\) of \(B\) satisfies
\[
                \rho^{-1}<|\beta|<\rho .                              \tag{1}
\]
The two pure powers give \(R(X)\) and \(R(-X)\), respectively, with equality at both radii.
Writing \(K=\prod_{l=1}^n((1+X)^2-s_l X)\) with \(0\le s_l\le4\), we have
\[
 h(R,B)\le \mu+h(K_+,K)
 \le\mu+\sum_{l=1}^n 2\operatorname{arsinh}(\sqrt{s_l}/2)
 \le\mu+\sum_{l=1}^n\sqrt{s_l}.                                      \tag{2}
\]

**Coefficient fields.**
Let \(F\subset\mathbb C\) be a number field and let \(B\in F[X]\) admit a realization \(B^\sigma=R\star_N K^\sigma\) at each embedding \(\sigma:F\hookrightarrow\mathbb C\).
The kernels \(K^\sigma\) may be chosen separately, with no algebraic relation required between the choices.
Equality at either radius at any embedding forces \(B=R(X)\) or \(B=R(-X)\) over \(\mathbb Q\).
More precisely,
\[
 \gcd(P,B)\ne1
 \quad\Longleftrightarrow\quad
 B=R\quad\text{or}\quad
 \big(B=R(-X)\ \text{and}\ P(-X)=P(X)\big).                           \tag{3}
\]
If every positive power of each root of \(P\) has degree \(d\), then for every \(B\ne R\) and every \(\sigma\) we have \(\gcd(P,B^\sigma)=1\).
In that case all roots of \(P\) survive as simple poles of \(B^\sigma/R\), with total contribution \(\mu\) in [the pole sum](#survival).
If a root \(x\) of \(B\) satisfies \(x^q=\eta a^p\) for a root \(a\) of \(P\), a root of unity \(\eta\) and positive integers \(p,q\), then \(p\le q\).
Equality requires a pure output \(B=R(\varepsilon X)\) with \(\varepsilon=\pm1\), in which case degree preservation for every power also forces \(x=\varepsilon a\) when \(p=q\).

**Two outputs.**
Take \(B_i\in F[X]\), \(i=1,2\), realized by kernels \(K_i^\sigma\) at every embedding.
Require \(R,B_1,B_2\) pairwise distinct and
\[
               B_2-R=t(B_1-R),\qquad t\in F\setminus\{0,1\}.           \tag{4}
\]
The monic common divisor of greatest degree is \(G=\gcd(B_1,B_2)\).
Suppose every positive power of each root of \(P\) retains degree \(d\).
Then \(G\mid C\), and dividing all three entries by \(G/G(0)\) preserves the constant terms, every embedded measure and integrality when present.
In particular the sum of the three reduced measures at each embedding lies in \([\mu,3\mu]\).

For the coefficient conclusions alone, \(R\) may be any monic reciprocal integer polynomial of even degree \(N\ge2\) with (4), distinctness and the same realization hypotheses.
Call \(l\) occupied if \(r_l\ne0\) and put \(a_l=[X^l]\,(B_1-B_2)\).
At every occupied \(0<l<N\), both deficits \(1-\lambda_l(K_i^\sigma)\) are positive and the second divided by the first equals \(\sigma(t)>0\).
A realization by \(K_-\) requires all occupied interior indices to be odd.
For positive \(j,k\) with \(j+k<N\) and \(j,k,j+k\) occupied, put
\[
 A_{jk}=\operatorname{sgn}(r_jr_k)a_j a_k,\qquad
 U_{jk}=\frac{16jk|r_jr_k|}{(N-j)(N-k)}.
\]
Then at every embedding
\[
  \boxed{\quad 0<\sigma(A_{jk})< U_{jk},\qquad
           |\sigma(a_j)|<\frac{4j|r_j|}{N}\quad\text{if }k=j.\quad}  \tag{5}
\]

If both outputs belong to \(\mathcal O_F[X]\), then \(A_{jk}\) is a totally positive algebraic integer and \(U_{jk}>1\).
For \(U_{jk}\le4\) we have \(A_{jk}=2+\xi+\xi^{-1}\) for a root of unity \(\xi\), of bounded order in terms of \(\epsilon>0\) if \(U_{jk}\le4-\epsilon\).
When \(2j<N\) and \(r_jr_{2j}\ne0\), we have \(|r_j|>N/(4j)\).
If also \(|r_j|\le N/(2j)\), then \(a_j=\xi+\xi^{-1}\) for some root of unity \(\xi\).

**Cyclotomic parameters.**
Return to \(R=PC\).
For an odd prime \(p\ge5\) and a primitive \(p\)-th root \(\zeta\) take
\[
 \begin{aligned}
 F&=\mathbb Q(\zeta+\zeta^{-1}),\qquad s_i=2+\zeta^i+\zeta^{-i}
                  \quad(i=1,2),\\
 K(s)&=(1+X)^{N-2}\big((1+X)^2-sX\big),\qquad
 H_N=N(N-1),\\
 L&=\sum_{l=0}^N r_l l(N-l)X^l,\qquad
 B(s)=R\star_N K(s)=R-\frac{s}{H_N}L .
 \end{aligned}
\]
The parameters \(s_1,s_2\) are distinct totally positive units in \(\mathcal O_F\).
The outputs \(B(s_1),B(s_2)\) satisfy (4), distinctness and the realization hypotheses.
They satisfy (1) at all embeddings and have no root of \(P\) even without the power degree hypothesis.
For each one and for the pair together, the ideal of elements of \(\mathcal O_F\) clearing the coefficients is \(Q\mathcal O_F\), where
\[
 Q=\operatorname{lcm}_{r_l\ne0}
       \frac{H_N}{\gcd(H_N,r_l l(N-l))}
   =\frac{H_N}{\gcd(H_N,\operatorname{cont}L)} .                      \tag{6}
\]
Here \(\operatorname{cont}L\) is the positive gcd of the integer coefficients of \(L\).
Uniformly for sufficiently small \(\mu>0\),
\[
                 Q\gg \mu^{-1/12}\big(\log(1/\mu)\big)^{1/4}.          \tag{7}
\]
The implied constant is absolute.

<a id="proof"></a>
## Composition and the open disk

We use the unsigned normalization in [C917 v193, (2)](Yin_C_G0917_v193.md#operators) and its [measure comparison](Yin_C_G0917_v193.md#transfer), selected in [the degree and heat decision](Yin_C_G0917_v193.md#decision-degree-penalty-and-heat) with [R1897](../audits/reviews/Yin_R_G1897_v1.md#finding).
Both end coefficients equal one and the multipliers are reciprocal.
The measure bound follows since \(m(C)=m(K)=0\).
For the intermediate degrees we use the de Bruijn–Springer inequality in [Pri08, printed pp. 255–256, (1.1) and Theorem 1.1 (1.2)](../audits/literature/Pri08/readme.md#composition),
\[
                  m(U\star_m V)\le m(U)+m(V).                         \tag{8}
\]
Here the composition uses \(\binom ml\) at index \(l\), the two complex polynomials have degree at most \(m\), and both inputs and the output are nonzero.
We use the recorded reading of the original text at statement level and [the coefficient conversion in L461](../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels).
The section “Sources and scope” in that account records the limits of inspection, which did not include an audit of the original proof.
For the nonzero constant terms used here there is also a [direct proof in C999 v2](Yin_C_G0999_v2.md#composition), selected in [the width and separation decision](Yin_C_G0999_v2.md#decision-width-and-separation) with [R2851](../audits/reviews/Yin_R_G2851_v1.md#finding).

For a polynomial \(Q\) of degree at most \(m\) let
\[
 \mathcal P_m Q(w_1,\ldots,w_m)
 =\sum_{l=0}^m \frac{[X^l]Q}{\binom ml}e_l(w_1,\ldots,w_m),
\]
where \(e_l\) is the elementary symmetric polynomial and \(e_0=1\).
This is the unique symmetric polynomial affine in each variable with diagonal \(Q\), since symmetry makes the coefficients of all squarefree monomials of the same degree equal.
For \(R=\prod_{\nu=1}^N(1+c_\nu X)\) we have
\[
                B(z)=\mathcal P_N K(c_1z,\ldots,c_Nz).                \tag{9}
\]

Suppose \(Q\ne0\) has all roots on \(\mathbb T\) and \(|w_i|<1\) for every \(i\).
Choose \(r>1\) with \(r|w_i|<1\) for all \(i\).
The two polynomials \(Q/Q(0)\) and \(\prod_i(1+r w_i X)\) have constant one and measure zero.
Their composition also has constant one and by (8) has measure at most zero.
By [Jensen's formula at zero, Hay59, Part I, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) its measure is the sum of \(\log(1/|\gamma|)\) over its interior roots \(\gamma\), counted with multiplicity.
Thus it has none.
Its value at \(1/r\) is \(\mathcal P_m Q(w_1,\ldots,w_m)/Q(0)\), proving nonvanishing.
This also covers odd \(m\) and any loss of degree in the product from zero parameters.

<a id="boundary"></a>
## Specializing distinct points of the unit circle

For \(m\ge2\), fixing one variable of \(\mathcal P_m Q\) at \(u\in\mathbb T\) changes the diagonal to
\[
                D_u Q(z)=Q(z)+\frac{u-z}{m}Q'(z).                     \tag{10}
\]
Indeed the \(m\) partial derivatives along the diagonal agree and sum to \(Q'\), and the dependence on that variable is affine.
The remaining polynomial is \(\mathcal P_{m-1}(D_u Q)\) by uniqueness.
We need the exact degree and the possible pure powers after this operation.

Suppose \(Q(z)=a\prod_{i=1}^m(z-\gamma_i)\) with \(a\ne0\) and all \(|\gamma_i|=1\).
The term of degree \(m\) cancels and the coefficient at degree \(m-1\) is
\[
                     a\left(u-\frac1m\sum_i\gamma_i\right).
\]
Its vanishing forces every \(\gamma_i=u\) by equality in the triangle inequality.
For \(Q=a(z-v)^m\) the result is \(a(u-v)(z-v)^{m-1}\), which vanishes identically precisely at \(u=v\).
In every other case (10) has degree \(m-1\).
A zero at \(|z|\ne1\) would give
\[
                    \frac1{z-u}=\frac1m\sum_i\frac1{z-\gamma_i}.
\]
All points averaged and the point on the left lie on the same circle \(|zw-1|=|w|\) in the \(w\)-plane.
Indeed this equation is \((|z|^2-1)|w|^2-2\Re(zw)+1=0\), with nonzero quadratic coefficient.
A mean of points on a circle lies on it only when the points coincide, by translating its center to zero.
Thus every \(\gamma_i=u\), already excluded.
In particular the new diagonal has only unit circle roots and its constant coefficient is nonzero.

Now suppose \(m\ge3\), \(Q\) has at least two distinct roots, and \(D_u Q\) is a pure power up to a nonzero scalar, with root \(v\).
We claim \(v=u\).
If \(v\ne u\), then (10) sends \((z-v)^m\) to \((u-v)(z-v)^{m-1}\).
Its kernel on polynomials of degree at most \(m\) is spanned by \((z-u)^m\), since on \((z-u)^l\) it acts by \(1-l/m\).
Consequently
\[
                    Q(z)=A(z-v)^m+D(z-u)^m,\qquad AD\ne0 .
\]
Here \(A+D\ne0\) since \(Q\) has degree \(m\).
The \(m\) solutions of \(w^m=-D/A\) are distinct, nonzero and different from one.
Each comes from a finite root \(z\ne u\) of \(Q\) via \(w=(z-v)/(z-u)\).
Since \(|z|=|u|=|v|=1\), conjugating gives \(\bar w=(u/v)w\).
This puts the \(m\) points on one real line through the origin and one circle centered there, impossible for \(m\ge3\).
This proves the claim without any simplicity assumption on the roots of \(Q\).

<a id="radius"></a>
## All directions of largest modulus

Reciprocity permits the \(c_\nu\) in (9) to be the negatives of the roots of \(R\) in some order.
For \(|z|<1/\rho\) all arguments are strictly inside the disk, so (9) is nonzero by the [open disk calculation](#proof).
At every \(|z|=1/\rho\) exactly the arguments from \(|c_\nu|=\rho\) are on the boundary.
Their number \(b\) satisfies \(1\le b\le N/2\), since the inverses of those roots have modulus \(1/\rho\).
They are pairwise distinct since all the corresponding roots belong to \(P\), simple by irreducibility in characteristic zero and disjoint from the roots of \(C\).

Start with \(K\notin\{K_+,K_-\}\).
It has at least two distinct roots because a real monic pure power with unit circle root has that root at \(1\) or \(-1\).
Fix the \(b\) boundary arguments first, in any order, using [the specialization calculation](#boundary).
Before a step with another boundary step still to come, the degree is at least \(N-b+2\ge3\).
If a pure power first occurs at such a step, its root is the argument just fixed.
Every subsequent boundary argument is different from that root and preserves a nonzero pure power with the same root.
At the last step the entering degree is at least \(N-b+1\ge2\).
A quadratic with two distinct roots may give a linear form with a root different from the argument just fixed.
At that stage no further boundary specialization is required.
Thus even for \(N=2\) the residual diagonal is nonzero of exact degree \(N-b\), has all roots on \(\mathbb T\) and has nonzero constant term.
The remaining arguments are strictly interior, so (9) is again nonzero.
Reciprocity of \(B\) now gives (1).
The coefficients of \(K_+\) and \(K_-\) give exactly the two equality cases, using even \(N\) for monicity of \(K_-\).

<a id="angles"></a>
## The joint integral at one embedding

Use the [factorization in C999 v1](Yin_C_G0999_v1.md#statement), selected in [the initial coefficient decision](Yin_C_G0999_v1.md#decision-initial-coefficients) with [R2850](../audits/reviews/Yin_R_G2850_v1.md#finding).
Conjugate nonreal roots pair, the constant term forces even multiplicity at \(1\), and even degree then gives even multiplicity at \(-1\).
A pair \(e^{\pm i\theta}\) gives \(s=2+2\cos\theta\), including both endpoints.

For \(|u|=1\) and \(u\ne-1\), the multiplier \(K_++uK\) and its output \(R+uB\) both have nonzero constant \(1+u\).
Averaging (8) in \(u\) gives the first inequality of (2) by [the phase integral in C999 v2](Yin_C_G0999_v2.md#composition).
Indeed the mean of \(\log|U+uV|\) at a fixed circle point equals \(\log\max(|U|,|V|)\) away from common zeros by the linear factor formula.
The positive part is bounded and the latter mean dominates the integrable \(\log|U|\), so both orders of integration agree.
The omitted phase is a null set.

Since \(m(K_+)=0\), we have \(h(K_+,K)=\int\log^+|K/K_+|\,d\nu\).
Each pair contributes at most \(\log(1+s/|1+X|^2)\) to the pointwise upper bound for this integrand away from \(-1\).
On the circle \(|1+X|^2+s=|X^2+(2+s)X+1|\).
The integral of the bound for that pair is therefore
\[
 m(X^2+(2+s)X+1)-2m(1+X)
 =\log\frac{2+s+\sqrt{s^2+4s}}2
 =2\operatorname{arsinh}(\sqrt{s}/2)\le\sqrt{s}.
\]
This holds also at \(s=0\) and proves (2).
For the field realizations, averaging over all embeddings with complex conjugates counted separately gives
\[
 \mathbb E_\sigma h(R,B_i^\sigma)
       \le\mu+\mathbb E_\sigma\sum_{l=1}^n\sqrt{s_{i,l,\sigma}}
\]
separately for each output, using its own parameters.

<a id="survival"></a>
## Transporting a shared root

If a realization attains either extreme radius, (1) gives \(B^\sigma=R(\varepsilon X)\) for \(\varepsilon\in\{1,-1\}\).
The right side is rational, so injectivity of \(\sigma\) gives \(B=R(\varepsilon X)\).
In particular all realizations of any other output obey (1).
If \(B\) vanishes at a root \(\alpha\) of \(P\), irreducibility over \(\mathbb Q\) gives an embedding of \(\mathbb Q(\alpha)\) carrying \(\alpha\) to a root of modulus \(\rho\).
Extend it to \(F(\alpha)\) and restrict to \(F\) to obtain the required \(\sigma\).
At that embedding \(B^\sigma\) has this extremal root.
For the negative sign to give a shared root, \(P\) must share a root with \(P(-X)\), since the zeros of \(C(-X)\) are torsion and every root of \(P\) is nontorsion by irreducibility and \(\mu>0\).
The two polynomials are monic irreducible of the same degree, so this is equivalent to equality.
Both alternatives in (3) suffice.

For a root \(\alpha\) whose square retains degree \(d\), the two distinct roots \(\alpha,-\alpha\) cannot both occur, since the \(d\) images of \(\alpha\) would give fewer than \(d\) images of its square.
Thus under power degree preservation \(R\) and \(R(-X)\) differ, and every \(B\ne R\) is coprime to \(P\).
The same reasoning applies to \(B^\sigma\) over \(\sigma F\) since all embeddings of \(\sigma F\) compose with \(\sigma\) to give embeddings of \(F\).
Consequently the finite nontorsion poles of \(B^\sigma/R\) are exactly the roots of \(P\), each once.
In particular their sum of positive logarithms, also after averaging, is
\[
 \Lambda(B/R):=\mathbb E_\sigma
   \sum_{\substack{\alpha\ \mathrm{nontorsion}\\
                    \alpha\ \mathrm{pole\ of}\ B^\sigma/R}}
                 \log^+|\alpha|=m(P)=\mu .                            \tag{11}
\]
This identity only counts the specified poles.

From (4), \((1-t)R=B_2-tB_1\), so \(G\mid R\) in \(F[X]\).
By (3) with power degree preservation it divides \(C\).
All roots of \(G\) are roots of unity, so \(G(0)\) is a unit of \(\mathcal O_F\) of modulus one at every embedding.
All coefficients of \(G\) are integral as symmetric functions of integral roots.
The monic quotients of integral entries by \(G\) are integral by monic division, and multiplying by \(G(0)\) preserves integrality.
The divisor \(G/G(0)\) has constant one and measure zero at each embedding.
This proves the assertion about the reduced measures by additivity.
The reduced entries have no common nonconstant factor, and division preserves (4) and distinctness.
In fact coprimality holds for any two reduced entries by the relation with three nonzero scalars.

<a id="powers"></a>
## Rational powers of individual roots

If \(x^q=\eta a^p\) as in the statement, extend a rational embedding sending \(a\) to a root of modulus \(\rho\) to the compositum containing \(x,\eta,F\).
The resulting root of \(B^\sigma\) has modulus \(\rho^{p/q}\).
Thus \(p\le q\), with strict inequality for any output other than \(R(\pm X)\).
For \(p=q\) under power degree preservation, \(B=R(\varepsilon X)\) and \(\varepsilon x=a\).
Indeed \(\varepsilon x\) is a nontorsion root of \(R\) and its quotient by \(a\) is torsion.
Two distinct roots of \(P\) with torsion quotient would coincide after a positive power, violating degree preservation.

For the application take [strict records as in C933 v35, (9)](Yin_C_G0933_v35.md#records), with [the selected descent](Yin_C_G0933_v35.md#decision-dyadic-code-transfer) and [R1890](../audits/reviews/Yin_R_G1890_v1.md#finding).
These attain the least positive measure among all nonzero integer polynomials of degree at most \(d\), strictly below the minimum through \(d-1\).
Along any such sequence with \(\mu\to0^+\), we have \(d\to\infty\), and eventually \(P\) satisfies our hypotheses including degree preservation for every positive power of each root.

Suppose now that both outputs are integral and that \(E=\mathbb Q(\mu_\infty)\), the field of all roots of unity, satisfies \([FE:E]\le D\) for a fixed \(D\).
Apply [C995 v1](Yin_C_G0995_v1.md#statement) with base \(FE\), using [the relative orbit decision](Yin_C_G0995_v1.md#decision-relative-orbits) and [R2840](../audits/reviews/Yin_R_G2840_v1.md#finding).
Each reduced output has algebraic integer coefficients, constant one and mean measure at most \(\mu\).
By [the polynomial consequence](Yin_C_G0995_v1.md#polynomial), eventually every nontorsion root in the class of radicals of products of record roots, allowing integer exponents and torsion twists, lies on an individual line modulo torsion.
Thus it satisfies \(x^q=\eta a^p\) with \(p,q>0\) coprime, choosing an inverse root for a negative exponent.
For an output different from both pure outputs we have just proved \(p<q\), since a root of the reduced output was already a root before division.

Write \(e_a=[FE(a):FE]\), and let \(t_a\) be the largest positive integer \(t'\) for which \(a\) has a \(t'\)-th root in \(FE(a)\).
By [C995 v1, (6)](Yin_C_G0995_v1.md#scale) and [its embedding formula (14)–(15)](Yin_C_G0995_v1.md#cost), each copy of the full \(FE\)-orbit of \(x\) contributes exactly
\[
                     \frac{e_a\mu p}{d\,\gcd(q,t_a)}
\]
to the mean.
Indeed the orbit has \(e_a q/\gcd(q,t_a)\) members of absolute logarithmic height \(p\mu/(qd)\).
The [supported alternating actions](Yin_C_G0995_v1.md#actions) give \(e_a\ge b_0\) for the size \(b_0\) of a canonical block of inverse pairs, since the orbit meets every pair in the block of \(a\).
These conclusions use the bounded relative degree for C995.
The strict exponent inequality itself has no such restriction.

<a id="signs"></a>
## Signs at occupied indices

Fix an embedding and abbreviate \(\lambda_{i,l}=\lambda_l(K_i^\sigma)\), \(t_\sigma=\sigma(t)\).
Write a kernel as \(K=\prod_{v=1}^N(1+u_vX)\) with \(|u_v|=1\).
Then \(\lambda_l(K)\) is the mean of \(\prod_{v\in S}u_v\) over all \(l\)-subsets \(S\) of \(\{1,\ldots,N\}\).
In particular it is real and belongs to \([-1,1]\).
As in [the equality argument of C999 v2](Yin_C_G0999_v2.md#endpoint), modulus one for \(0<l<N\) forces all these products to agree.
Exchanging two indices while fixing \(l-1\) others forces all the \(u_v\) to coincide, and the linear coefficient is real.
Thus equality requires \(K_+\) or \(K_-\).

There is an occupied interior index since otherwise all outputs equal \(R\).
At each such index (4) gives
\[
           d_l=1-\lambda_{1,l},\qquad 1-\lambda_{2,l}=t_\sigma d_l .
\]
If either deficit vanishes, both vanish because \(t_\sigma\ne0\).
Both kernels must then be pure powers, and distinctness from \(R\) forces both to be \(K_-\), contradicting distinctness from each other.
Here distinctness persists under every embedding by injectivity.
Thus \(d_l>0\), \(t_\sigma d_l>0\) and \(t_\sigma\) is real and positive.
In particular \(K_-\) is possible only when every occupied interior index is odd, since its even multipliers equal one.
For the three indices in (5) at least one is even.
In all cases at occupied interior indices
\[
             \sigma(a_l)=r_l(t_\sigma-1)d_l,\qquad t_\sigma\ne1.       \tag{12}
\]
This gives the positive sign in (5), even when the sign of \(t_\sigma-1\) varies with \(\sigma\).

<a id="operator"></a>
## Averaging over disjoint subsets

Let \(j,k\ge1\) and \(j+k<N\), without an occupancy assumption for this calculation.
For each size \(s\) let \(\Omega_s\) denote the \(s\)-subsets with the uniform probability measure.
Choose an ordered disjoint pair \((J,S)\in\Omega_j\times\Omega_k\) uniformly.
Each marginal is uniform, and
\[
 T:L^2(\Omega_k)\longrightarrow L^2(\Omega_j),\qquad
 (Tf)(J)=\mathbb E(f(S)\mid J)
\]
has adjoint given by averaging in the reverse direction, by summing over the same pairs.
Both operators preserve constants and means.
We show that on the orthogonal complement of constants the norm of \(T\) is
\[
                    \gamma=\sqrt{\frac{jk}{(N-j)(N-k)}} .             \tag{13}
\]

By symmetry of the adjoint pair assume \(k\le j\).
On each space of functions on \(\Omega_s\) let \(V_l^{(s)}\) be spanned by the indicators \(f_I^{(s)}(S')=\mathbf1_{\{I\subseteq S'\}}\) for \(|I|\le l\).
Thus \(V_0^{(s)}\) consists of the constants and \(V_s^{(s)}\) is the whole space by the point indicators.
For \(|I|=l\le k\), counting the choices among the \(N-j\) available positions gives
\[
 T f_I^{(k)}
   =\frac{(k)_l}{(N-j)_l}\mathbf1_{\{I\cap J=\varnothing\}}
   =\frac{(k)_l}{(N-j)_l}
                 \sum_{H\subseteq I}(-1)^{|H|} f_H^{(j)}
\]
as functions of \(J\), where \((s)_l=s(s-1)\cdots(s-l+1)\) and \((s)_0=1\).
The second identity is inclusion-exclusion.
For \(T^*\) the same formula interchanges \(j,k\).
In particular each map sends the indicated filtration level into the corresponding one.
Only \(H=I\) contributes at level \(l\) modulo level \(l-1\), and the two factors \((-1)^l\) cancel.
For \(1\le l\le k\) this gives
\[
 (T^*T-\theta_l\,\mathrm{Id}) V_l^{(k)}\subseteq V_{l-1}^{(k)},
 \qquad
 \theta_l=\frac{(j)_l(k)_l}{(N-j)_l(N-k)_l}.
\]
Self-adjointness preserves the orthogonal complement of the invariant space \(V_{l-1}^{(k)}\).
Hence on \(V_l^{(k)}\cap (V_{l-1}^{(k)})^\perp\) the displayed difference takes values in both \(V_{l-1}^{(k)}\) and its orthogonal complement and vanishes.
These orthogonal differences exhaust the mean-zero space.
The ratio \(\theta_{l+1}/\theta_l=(j-l)(k-l)/((N-j-l)(N-k-l))\) is less than one for \(1\le l<k\), since \(j<N-k\) and \(k<N-j\).
The first difference is nonzero by centering any singleton indicator.
This proves (13) since \(\theta_1=\gamma^2\).

For the same kernel on both subsets write \(Y(S')=\prod_{v\in S'}u_v\) and \(\lambda_l=\lambda_l(K)\).
The union is uniform of size \(j+k\) and \(Y(J)Y(S)=Y(J\cup S)\).
Thus, by conditioning on \(J\) and applying Cauchy–Schwarz and (13),
\[
 \begin{aligned}
 |\lambda_{j+k}-\lambda_j\lambda_k|
 &=\left|\mathbb E\big[(Y(J)-\lambda_j)(Y(S)-\lambda_k)\big]\right|\\
 &\le \gamma\sqrt{(1-\lambda_j^2)(1-\lambda_k^2)} .
 \end{aligned}                                                       \tag{14}
\]
The product in the expectation has no complex conjugation.
The absolute value of its mean is at most \(\|Y-\lambda_j\|_{L^2(\Omega_j)}\|T(Y-\lambda_k)\|_{L^2(\Omega_j)}\).
The second factor is bounded by \(\gamma\|Y-\lambda_k\|_{L^2(\Omega_k)}\) since \(Y-\lambda_k\) has mean zero on \(\Omega_k\).
Each squared norm before applying \(T\) is \(1-\lambda_l^2\) at its respective size \(l\), by \(|Y|=1\) and reality of the mean.

<a id="bounds"></a>
## Subtracting the two covariances

Return to occupied \(j,k,j+k\) with \(j+k<N\).
At these indices write \(u=t_\sigma\) and \(D_l=|\sigma(a_l)|/|r_l|=|u-1|d_l\).
Put \(E_i=\lambda_{i,j+k}-\lambda_{i,j}\lambda_{i,k}\).
Then
\[
 \begin{aligned}
 E_1&=d_j+d_k-d_{j+k}-d_jd_k,\\
 E_2&=u(d_j+d_k-d_{j+k})-u^2d_jd_k,\\
 E_2-uE_1&=u(1-u)d_jd_k .
 \end{aligned}
\]
Using (14) twice, the triangle inequality and division by \(u\sqrt{d_jd_k}>0\) give
\[
 \begin{aligned}
 \sqrt{D_jD_k}
 &\le\gamma\big(\sqrt{(2-u d_j)(2-u d_k)}
                  +\sqrt{(2-d_j)(2-d_k)}\big)\\
 &\le\gamma\sqrt{(4-(1+u)d_j)(4-(1+u)d_k)}
 <4\gamma .
 \end{aligned}                                                       \tag{15}
\]
Indeed \(1-(1-u d_l)^2=u d_l(2-u d_l)\), and the second inequality is Cauchy–Schwarz for the two square roots at each index.
Both deficits at each index lie in \((0,2]\), giving strictness at the last step.
Squaring and applying (12) proves the product bound with the factor \(16\).
For \(j=k\), (15) gives
\[
       D_j\le\frac{j}{N-j}\big(4-(1+u)d_j\big)
             <\frac{j}{N-j}(4-D_j),
\]
since \(1+u>|1-u|\) and \(d_j>0\).
Rearranging gives \(N D_j<4j\), the second inequality in (5).

<a id="norms"></a>
## Integer norms and real cyclotomic values

For integral outputs the nonzero \(A_{jk}\) belongs to \(\mathcal O_F\) and is positive at every embedding by (12).
The absolute norm is at least one and strictly less than \(U_{jk}^{[F:\mathbb Q]}\), so \(U_{jk}>1\).
The same norm argument applied to \(a_j\) in the diagonal case gives \(|r_j|>N/(4j)\).

For an algebraic integer \(y\) with all conjugates in \((-2,2)\), each root \(\xi\) of \(Z^2-yZ+1\) is integral by transitivity.
Every conjugate of \(\xi\) solves a conjugate quadratic whose roots are nonreal conjugates of product one.
Thus the minimal polynomial of \(\xi\) has measure zero and nonzero constant term.
By [Kronecker's theorem in Smy08, p. 322](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), \(\xi\) is a root of unity, so \(y=\xi+\xi^{-1}\).
We use the recorded irreducible case of the theorem.
Every conjugate of a member of \(F\) occurs under an embedding of \(F\).
Thus for \(U_{jk}\le4\) this applies to \(y=A_{jk}-2\).
If \(\xi\) has order \(m\), one conjugate of \(A_{jk}\) is \(2+2\cos(2\pi/m)\), by conjugacy of primitive \(m\)-th roots.
This tends to four, so \(U_{jk}\le4-\epsilon\) bounds \(m\) in terms of \(\epsilon\).
Finally, when \(|r_j|\le N/(2j)\) and the diagonal test applies, (5) puts every conjugate of \(a_j\) in \((-2,2)\).
The same quadratic argument applies to \(a_j\) itself.

<a id="units"></a>
## Two cyclotomic units on the same line

Every embedding of \(F=\mathbb Q(\zeta+\zeta^{-1})\) extends to the cyclotomic field and carries \(\zeta\) under that extension to a primitive \(p\)-th root.
We have
\[
             s_i=(1+\zeta^i)(1+\zeta^{-i}),\qquad 0<\sigma(s_i)<4 .
\]
The bounds follow from the squared modulus since neither \(1\) nor \(-1\) occurs as the image of \(\zeta^i\).
For \(w=\zeta^{\pm i}\) the product of \(1+w\) and \(\sum_{h=0}^{(p-1)/2}w^{2h}\) equals \(\sum_{a=0}^p w^a=1\).
Thus \(s_i\) and its inverse are algebraic integers in \(F\).
Equality of \(s_1,s_2\) would make \(\zeta^2\) one of the two roots \(\zeta,\zeta^{-1}\) of \(Z^2-(\zeta+\zeta^{-1})Z+1\), impossible for \(p\ge5\).

As in [the quadratic change in C999 v2](Yin_C_G0999_v2.md#content), at \(0<l<N\) the ratio \(\binom{N-2}{l-1}/\binom Nl\) is \(l(N-l)/H_N\).
The end coefficients are unchanged, proving the displayed formula for \(B(s)\).
Equivalently \(L=(X\partial_X)(N-X\partial_X)R\).
If \(L=0\) then every interior coefficient of \(R\) vanishes, forcing \(R=1+X^N\) of measure zero.
Hence \(L\ne0\).
The three outputs for \(s=0,s_1,s_2\) are distinct and (4) holds with \(t=s_2/s_1\).
For \(i=1,2\) at every embedding the quadratic factor of \(K(\sigma(s_i))\) has two distinct nonreal roots on \(\mathbb T\).
Thus neither of these two kernels is a pure power, so (1) and the embedding argument give coprimality with \(P\).
The field satisfies \(FE=E\) and each output has measure at most \(\mu\) at every embedding.

<a id="denominator"></a>
## The exact ideal and its growth

For \(c\in\mathcal O_F\) the condition \(cB(s_i)\in\mathcal O_F[X]\) is equivalent to \(cL/H_N\in\mathcal O_F[X]\), since \(R\) is integral and \(s_i\) is a unit.
It is also equivalent to \(cB(1)\in\mathcal O_F[X]\).
Write \(g=\operatorname{cont}L>0\) for the positive gcd of its integer coefficients.
By an integer linear combination of those coefficients giving \(g\), the condition is precisely \(cg/H_N\in\mathcal O_F\).
Reducing \(g/H_N\) to \(g'/Q\) gives \(\gcd(g',Q)=1\).
An integer linear combination of \(g'\) and \(Q\) giving one now shows \(c/Q\in\mathcal O_F\), and the converse follows by multiplication.
Taking the same test for one coefficient at a time gives the least common multiple in (6), since over \(\mathbb Z\) each such condition asks for divisibility by its reduced denominator.
This proves the ideal equality even at ramified primes.
Here \(G\mid C\) follows directly from coprimality with \(P\), without any degree assumption on powers.
The ideal equality persists after common division, since \(G/G(0)\) is integral with unit leading coefficient and polynomial division by it preserves integrality of every cleared multiple.
Conversely any scalar clearing a quotient also clears its product with \(G/G(0)\).

For the rational member, (2) gives \(h(R,B(1))\le\mu+1\le\mu+\log4\).
The polynomials \(Q B(1),R\) have rational integer coefficients and nonconstant quotient since \(B(1)\ne R\) and both unscaled polynomials have constant one.
At each root of \(P\) the quotient has a simple pole, by the same argument as for \(s_i\) since \(0<1<4\).
All other finite poles are torsion.
Thus the entire polynomial of simple nontorsion poles in [C147 v304, (2)](Yin_C_G0147_v304.md#models) is \(P\).
Use [the bounded pole models decision](Yin_C_G0147_v304.md#decision-bounded-pole-models) with [R2547](../audits/reviews/Yin_R_G2547_v1.md#finding).
Here the denominator measure is \(\mu\le1\).
The identity matrix gives joint integral at most \(\mu+\log4+\log Q\), so that estimate gives \(\mu\gg Q^{-24}\), or \(Q\gg\mu^{-1/24}\).
With the determinant-one matrix \(\operatorname{diag}(Q^{-1/2},Q^{1/2})\) the row values become \(\sqrt Q B(1),\sqrt Q R\).
The joint integral is now \(h(R,B(1))+\tfrac12\log Q\), giving \(\mu\gg Q^{-12}\).

Finally [C999 v2, (4)](Yin_C_G0999_v2.md#statement) applies to this same \(P,C,N,L\) and gives
\[
          \frac1Q=\frac{\gcd(H_N,g)}{H_N}
                \le\frac{g}{H_N}
                \ll\mu^{1/12}\big(\log(1/\mu)\big)^{-1/4}.
\]
This proves (7) using only the integral content estimate for the rational direction.

<a id="limits"></a>
## What the tests leave open

On shrinking strict records the two cyclotomic choices give the required line, small measures at all embeddings and all the original nontorsion roots in the reduced input.
The ideal (6) prevents integrality for sufficiently small \(\mu\).
The covariance test requires occupation at the sum as well as both summands, with \(j+k<N\).
It imposes no such bound from an unoccupied sum.
The angular upper bound (2) supplies no growing lower bound on the joint integral over general coefficient fields.
The argument gives no classification of roots outside the radical class and no general relative estimate for poles.
For the [unrestricted question](../tasks/Yin_T_G0002_v1.md#contract) it remains open whether every hypothetical shrinking record sequence admits, on a subsequence, a choice of padding and two distinct outputs in a pencil with simultaneous algebraic integrality, kernel realizations at every embedding and bounded degree over the field of roots of unity.

## Assessment history

### Decision extremal-directions

| Field | Value |
| --- | --- |
| date | 2026-12-30T10:53 |
| status | proved |
| reason | I adopt (1)–(7) and the associated statements after R2859. I checked the treatment of tied extremal moduli, the transport to another embedding, and the factors in the covariance and denominator inequalities. The proof of the required estimates is internal, and no separate bibliographic conclusion about the two comparisons mentioned in R2859 is being adopted. The example fails the integral coefficient requirement for sufficiently small measures. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C999 v8](#statement) | Strict radius contraction for a padded irreducible input, constraints on coefficients for an integral pair and the cost of the cyclotomic unit family. |
| argument | [Open disk](#proof) | Composition and the elementary nonvanishing estimate. |
| argument | [Distinct boundary slots](#boundary) | Specialization preserving circle roots. |
| argument | [Extremal directions](#radius) | Exclusion at both radii including ties. |
| argument | [Joint integral](#angles) | Contribution of the angular parameters. |
| argument | [Transport](#survival) | Disjointness and the surviving common factor. |
| argument | [Rational powers](#powers) | Individual radical roots and the equality case. |
| argument | [Deficits](#signs) | Strict signs on occupied indices. |
| argument | [Disjoint subsets](#operator) | The norm of the averaging operator. |
| argument | [Covariances](#bounds) | Comparison at three occupied positions. |
| argument | [Conjugate estimates](#norms) | Integer norm consequences and root of unity values. |
| argument | [Two parameters](#units) | A line with cyclotomic unit parameters. |
| argument | [Denominators](#denominator) | Exact ideal and the quantitative cost of integrality. |
| argument | [Scope](#limits) | Restrictions on the coefficient tests and heights. |
| dependency | [C917 v193](Yin_C_G0917_v193.md#operators) | Normalization and kernels. |
| dependency | [C917 v193](Yin_C_G0917_v193.md#transfer) | Composition bound for reciprocal kernels. |
| dependency | [C999 v2](Yin_C_G0999_v2.md#statement) | The quadratic direction and arithmetic content. |
| dependency | [C999 v2](Yin_C_G0999_v2.md#composition) | The complex inequality and direct argument. |
| dependency | [C999 v2](Yin_C_G0999_v2.md#endpoint) | Modulus one for a normalized coefficient. |
| dependency | [C999 v2](Yin_C_G0999_v2.md#content) | Cost of a common denominator. |
| dependency | [C999 v1](Yin_C_G0999_v1.md#statement) | Joint integral convention. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Degree preservation under powers. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#statement) | The relative orbit restrictions. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#polynomial) | Polynomial heights for the complete list. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#scale) | The scale of an exponent. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#cost) | Cost of the individual orbit. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#actions) | The Galois action on the parameters. |
| dependency | [C147 v304](Yin_C_G0147_v304.md#models) | The bound from a rational pole model. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen's formula for one variable. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Measure and height convention and Kronecker's theorem. |
| dependency | [Pri08](../audits/literature/Pri08/readme.md#composition) | Complex composition estimate. |
| support | [L461](../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | Earlier composition argument. |
| review | [R2859](../audits/reviews/Yin_R_G2859_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-extremal-directions)
