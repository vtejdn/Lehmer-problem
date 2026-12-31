---
author: Yin
---

# Optimal separation by rational Laurent polynomials under two nonvanishing conditions on unit tuples

<a id="origin"></a>
## Nonvanishing without a prescribed measure threshold

On 31 December 2026 UTC I developed this project deduction as Sheng Yin's delegated strategy agent and proof writer under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The question in [S74](../strategies/Yin_S_G0074.md#independence) is whether a property of the unit tuple can guarantee nonvanishing without a supplied lower bound on its measure.
The [specialization in C1010 v8](Yin_C_G1010_v8.md#specialization) that produces a multiplicatively independent zero allows nonunits.
Here the coordinates of every tuple on which nonvanishing is required are algebraic units.

The optimum in a fixed dimension is the least total logarithmic measure among the monic integral reciprocal polynomials of degree twice the dimension whose inverse pairs satisfy the chosen condition.
For the construction I use several small integer-valued polynomials at once.
Their common zeros modulo large primes can be covered by one integral polynomial that never vanishes on the permitted tuples.
This permits division by a large common divisor of the values of an entire product.
A separate prime guarantees nonvanishing of the remaining factor on all unit tuples.

<a id="statement"></a>
## The two exact suprema and the gap question

Fix \(b\ge4\).
Let \(W_b\) act by permutations and independent inversions on \(z=(z_0,\ldots,z_{b-1})\) with all \(z_i\ne0\).
For \(a\in\mathbb Z^b\) put \(z^a=\prod_i z_i^{a_i}\).
Define \(c(z)\) by the identities
\[
 F_c(Y)=Y^b+\sum_{j=1}^b c_jY^{b-j}=\prod_{i=0}^{b-1}(Y-z_i-z_i^{-1}),
 \qquad
 P_c(X)=X^b F_c(X+X^{-1})=\prod_{i=0}^{b-1}(X-z_i)(X-z_i^{-1}).
\]
Thus a vector \(c\) determines the tuple up to \(W_b\), including multiplicities.
Let \(K_b\) be the set of real \(c\) for which all the roots of \(F_c\) belong to \([-2,2]\).

Use natural logarithms and the total logarithmic Mahler measure
\[
 m\left(A\prod_j(X-\alpha_j)\right)
       =\log|A|+\sum_j\log\max(1,|\alpha_j|),\qquad A\ne0 .
\]
This counts roots with multiplicity and includes constants by the empty product.
The integral convention is [Den09, arXiv v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) with Haar probability measure.
The [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows by removing the monomial at zero and applying the centered formula in [Hay59, TIFR electronic edition, Part I, Section 1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
I use the recorded normalization and derivation, including the treatment of boundary zeros, at the indicated inspection scopes.

Take \(\mathcal A_b\) to be either of the following two sets of tuples of algebraic units in \(\overline{\mathbb Q}\).
Here a nonzero algebraic number is a unit if it and its inverse are algebraic integers.
The field containing a tuple is unrestricted and the coordinates need not be conjugate.

1. For \(\mathcal D_b\), at every integer \(n\ge1\) the \(2b\) entries \(z_i^{\epsilon n}\) indexed by \(0\le i<b\) and \(\epsilon\in\{1,-1\}\) are pairwise distinct.
   Comparing the two signs at the same index shows that each coordinate is nontorsion.
2. For \(\mathcal M_b\), the tuple is multiplicatively independent, meaning \(z^a=1\) implies \(a=0\).

Both conditions are invariant under \(W_b\), and \(\mathcal M_b\subseteq\mathcal D_b\).
Set
\[
 \lambda_b(\mathcal A_b)=
   \min\{m(P_c)\mid c\in\mathbb Z^b,\ c=c(z)\text{ for some }z\in\mathcal A_b\}.
\]
This minimum includes reducible polynomials and imposes no Galois group condition.

Use the [Laurent normalization and first condition of C1010 v8](Yin_C_G1010_v8.md#statement).
For a nonzero rational Laurent polynomial \(H(Z)=\sum_a h_a Z^a\) of finite support put
\[
 L(H)=\max_{h_a\ne0}\|a\|_\infty,\qquad
 \|H\|_{\mathbb T^b}=\max_{|z_i|=1}|H(z)|,\qquad
 R(H)=\frac{-\log\|H\|_{\mathbb T^b}}{L(H)}\quad(L(H)>0).
\]
Require \(L(H)>0\) and impose both of the following conditions.

1. For every monic irreducible reciprocal \(P\in\mathbb Z[X]\) of degree \(2b\) with constant coefficient one, nontorsion roots and Galois action \(W_b\) on the roots in inverse pairs, \(H(z)\) is an algebraic integer for every ordering of the pairs and every choice of representatives.
2. For every \(z\in\mathcal A_b\) one has \(H(z)\ne0\).

Let \(R_b(\mathcal A_b)\) be the supremum of \(R(H)\) under these conditions.
Allow arbitrary Laurent degree and rational coefficients, including common denominators justified by the values of the whole expression.
For either choice of \(\mathcal A_b\) the minimum exists and
\[
 \boxed{\displaystyle
  0<\lambda_b(\mathcal A_b)=R_b(\mathcal A_b)
     =\sup_D\frac{-\log\|D\|_{K_b}}{\deg D}<\infty .}                \tag{1}
\]
Here \(D\in\mathbb Q[c_1,\ldots,c_b]\) has positive ordinary total degree, takes integer values on \(\mathbb Z^b\), and satisfies \(D(c(z))\ne0\) for every \(z\in\mathcal A_b\).
Each individual test in either supremum has rate strictly less than the minimum.
For every \(0<\tau<\lambda_b(\mathcal A_b)\) one such \(D\) gives a rate greater than \(\tau\) simultaneously with nonvanishing on the entire indicated set.

For the first choice one has the equivalence
\[
 \boxed{\displaystyle
  \liminf_{b\to\infty}R_b(\mathcal D_b)>0
  \quad\Longleftrightarrow\quad
  \inf_{\substack{0\ne f\in\mathbb Z[X]\\m(f)>0}}m(f)>0 .}          \tag{2}
\]
The left side asks for some absolute positive rate available in every sufficiently large dimension, with the test allowed to depend on the dimension.

<a id="minimum"></a>
## Integral inputs and the least measure

Every monic reciprocal polynomial of degree \(2b\) with integral coefficients and constant coefficient one has the form \(P_c\) for integral \(c\).
After division by \(X^b\), grouping opposite powers uses the integral polynomials \(C_j\) with \(C_0=2,\ C_1=Y,\ C_{j+1}=YC_j-C_{j-1}\).
They satisfy \(C_j(X+X^{-1})=X^j+X^{-j}\) and are monic for \(j\ge1\).
Conversely every integral \(c\) gives a monic integral \(P_c\) with constant coefficient one, so each root and its inverse are algebraic integers.

The [density argument of C1010 v8](Yin_C_G1010_v8.md#density), adopted in the [decision on independent coordinates](Yin_C_G1010_v8.md#decision-independent-coordinates) after [R3070](../audits/reviews/Yin_R_G3070_v1.md#finding), supplies inputs of condition 1 in every residue class of trace coefficients modulo every prime power for \(b\ge4\).
The full signed action makes their representatives independent.
Indeed applying the inversion of just coordinate \(i\) to a relation gives \(z_i^{2a_i}=1\) on division, so \(a_i=0\) by nontorsion.
Thus both sets in the definition of the minimum are nonempty.

For integral \(c\) write
\[
 P_c^{[n]}(X)=\prod_{P_c(\alpha)=0}(X-\alpha^n)
             =\sum_{j=0}^{2b} a_{n,j}(c)X^j\qquad(n\ge1),
\]
listing all the roots with multiplicity.
By [C1010 v2, powers and (6)](Yin_C_G1010_v2.md#powers), with \(g=b\), each \(a_{n,j}\) is an integral polynomial in \(c\) of ordinary degree at most \(n\), and
\[
 \begin{split}
 m(P_c^{[n]})&=n m(P_c),\\
 |a_{n,j}(c)|&\le \binom{2b}{j}e^{n m(P_c)},\\
 e^{2n m(P_c)}&\le\sum_{j=0}^{2b}|a_{n,j}(c)|^2 .
 \end{split} \tag{3}
\]
These estimates also hold for real \(c\), including collisions of powered roots.
The middle bound comes from expanding the coefficient into products of roots.
The last bound uses reflection of the exterior roots in the circle and the squared coefficient norm.
I use these facts, the degree comparison and the lattice estimate below under the [adoption of C1010 v2](Yin_C_G1010_v2.md#decision-optimal-rate) with the corresponding checks in [R3034](../audits/reviews/Yin_R_G3034_v1.md#finding).

If \(m(P_c)=0\) for integral \(c\), (3) gives only finitely many possible integral \(P_c^{[n]}\).
All positive powers of each fixed root then belong to a finite set and that root is torsion.
This excludes zero measure for either choice of \(\mathcal A_b\).
At \(n=1\) the coefficient bound gives only finitely many integral \(P_c\) below any fixed measure bound.
Taking the measure of one eligible example as the bound proves existence and positivity of the minimum.

<a id="upper"></a>
## The upper bound for a single test

Let \(H\) satisfy the two conditions and abbreviate \(\lambda=\lambda_b(\mathcal A_b)\).
Write \(s=|W_b|\).
The product
\[
                    \prod_{w\in W_b}H(wZ)=D_*(c(Z))
\]
is a nonzero polynomial in the trace coefficients over \(\mathbb Q\) by [C1010 v8, (3) and its proof](Yin_C_G1010_v8.md#density).
The same argument gives \(D_*(\mathbb Z_p^b)\subseteq\mathbb Z_p\) for every \(p\) using only condition 1.
Indeed the product is a rational algebraic integer on the dense set above and \(D_*\) is continuous there and on all of \(\mathbb Z_p^b\).
For \(c\in\mathbb Z^b\) this eliminates every possible prime in the denominator of \(D_*(c)\).
In particular \(D_*\) takes integer values on the entire lattice.

By the [leading exponents and disk bound of C1010 v2](Yin_C_G1010_v2.md#roots), the ordinary degree of any nonzero trace polynomial equals the maximum absolute Laurent exponent of its pullback, and its norm on \(K_b\) equals the torus norm of that pullback.
Consequently
\[
                 \deg D_*\le sL(H),\qquad
                 \|D_*\|_{K_b}\le\|H\|_{\mathbb T^b}^s .
\]
At a minimizing \(c\) all labelings belong to \(\mathcal A_b\), so condition 2 gives \(|D_*(c)|\ge1\).
If \(\deg D_*>0\), the strict form of [C1010 v2, (8)](Yin_C_G1010_v2.md#roots) applies because \(m(P_c)=\lambda>0\) and \(D_*(c)\ne0\).
It yields
\[
       1\le |D_*(c)|<e^{\lambda\deg D_*}\|D_*\|_{K_b}
                     \le e^{sL(H)\lambda}\|H\|_{\mathbb T^b}^s .
\]
If \(D_*\) is constant, its norm is at least one.
In both cases \(R(H)<\lambda\).
Every \(D\) in (1) gives a test \(H(Z)=D(c(Z))\) with the same rate by the integral trace representation and the degree and norm identities.
It therefore suffices to construct the trace tests.

<a id="grid"></a>
## Small polynomials in the original and powered coefficients

Fix \(0<\tau<\rho<\lambda\).
Choose an integer \(r\ge1\) with \(r\rho/(r+1)>\tau\).
For a large integer \(N\) let
\[
 \begin{gathered}
 M=\lfloor e^{N\rho}\rfloor,\quad k=M^2-1,\quad E=\{0,\ldots,M-1\},
 \quad B=4^b,\quad R=(M-1)(B+1),\\
 d_0=Nk,\qquad d_r=\binom{k+r}{r}.
 \end{gathered}
\]
Take \(M\ge2\).
Use [C1010 v2, (10)](Yin_C_G1010_v2.md#binomial) at \(r,k,R\) to obtain a nonzero rational polynomial \(Q\) of total degree at most \(k\) taking integer values on \(\mathbb Z^r\) with
\[
 \|Q\|_{[-R,R]^r}
 \le 2d_r\left(\frac{e(r+1)(B+1)}{M+1}\right)^{kr/(r+1)}
 =\delta .                                                         \tag{4}
\]
Here \(R/k=(B+1)/(M+1)\).
This invokes the lattice estimate with its strict volume argument in that Claim.

Use the [affine substitutions of C1010 v2](Yin_C_G1010_v2.md#grid) individually.
Form a list \(G_1,\ldots,G_J\) consisting of
\[
 Q(u+vt),\qquad u,v\in E^r,\qquad
 t\in\{c_1,\ldots,c_b,\ a_{N,0}(c),\ldots,a_{N,2b}(c)\}.
\]
The vector has entries \(u_i+v_i t\).
Keeping all repetitions gives \(J=(3b+1)M^{2r}\).
All the \(G_i\) take integer values on \(\mathbb Z^b\) and have ordinary degree at most \(d_0\).
On \(K_b\), each \(|c_j|\le\binom bj2^j\le3^b\), and (3) gives \(|a_{N,j}|\le4^b\) since all roots have modulus one.
Thus \(\|G_i\|_{K_b}\le\delta\) by (4).

With \(b,r,\rho\) fixed, \(d_r\le(k+1)^r\), so
\[
 \frac{-\log\delta}{d_0}
 =\frac{r}{r+1}\frac{\log(M+1)-\log(e(r+1)(B+1))}{N}
      -\frac{\log(2d_r)}{Nk}
 \longrightarrow \frac{r\rho}{r+1}.
\]
Fix \(N\) large enough for both
\[
     \frac{-\log\delta}{d_0}>\tau,\qquad
     \frac{\log M+\tfrac12\log(2b+1)}{N}<\lambda .                   \tag{5}
\]
In particular \(0<\delta<1\).
The list and its size are fixed from now on.

<a id="residues"></a>
## A polynomial vanishing at all common residue zeros

We construct a nonzero \(U\in\mathbb Z[c_1,\ldots,c_b]\) and a finite set \(S\) of primes such that
\[
 \begin{split}
 &U(c(z))\ne0\qquad (z\in\mathcal A_b),\\
 &p\notin S,\quad c\in\mathbb Z^b,\quad
      G_i(c)\equiv0\pmod p\ \ (1\le i\le J)
         \quad\Longrightarrow\quad U(c)\equiv0\pmod p .
 \end{split} \tag{6}
\]
Choose a positive integer \(C\) clearing the coefficients of \(Q\), hence also of all \(G_i\).
Exclude in \(S\) the primes at most \(M\), those dividing \(C\), and those dividing every coefficient of \(CQ\).
These sets are finite since \(CQ\ne0\).

Fix a prime outside \(S\) and a vector \(c\) with all \(G_i(c)\) zero modulo \(p\).
For each listed scalar \(t=t(c)\), consider the residues \(u_0+v_0t\) for \(u_0,v_0\in E\).
If all \(M^2=k+1\) were distinct, the nonzero reduction of \(Q\) would vanish on the Cartesian product of \(r\) copies of this set.
A polynomial of degree at most \(k\) in each variable over a field cannot do this unless it is zero.
Indeed fixing the other coordinates forces each coefficient in the first variable to vanish on the remaining product by the univariate root bound, and induction gives the assertion.
Thus two distinct choices give the same residue.
Their second digits differ since \(p>M\), so division by their difference gives
\[
        t\equiv u/d\pmod p,\qquad
        u/d\in\mathcal F=
          \{u/d\mid u,d\in\mathbb Z,\ |u|<M,\ 1\le d<M,\ \gcd(u,d)=1\}.
                                                                    \tag{7}
\]

Include in \(U\) all factors \(dc_j-u\) for \(1\le j\le b\) and \(u/d\in\mathcal F\) with \(d>1\).
Each \(c_j(z)\) is an algebraic integer on unit tuples, so it cannot equal the nonintegral rational \(u/d\).
Here we use closure of algebraic integers under sums and products as in [C1010 v8](Yin_C_G1010_v8.md#density), and a rational root of a monic integral polynomial has denominator one by clearing its reduced denominator.
These factors prove the congruence in (6) whenever any original coefficient has a nonintegral representative in (7).

In the remaining case \(c\equiv c^0\pmod p\) with \(c^0\in\mathbb Z^b\) and \(|c_j^0|<M\) for every \(j\).
Enlarge \(S\) by the prime divisors of all the nonzero integers
\[
                   d\,a_{N,j}(c^0)-u
\]
for every vector in this finite box, \(0\le j\le2b\), and \(u/d\in\mathcal F\).
This choice is independent of \(p\) and \(c\).
For \(p\) outside the enlarged set, integrality of the coefficients of \(a_{N,j}\) and (7) force \(a_{N,j}(c^0)=u/d\) for some such fraction for each \(j\).
In particular \(|a_{N,j}(c^0)|<M\) for all \(j\).

<a id="relations"></a>
## Signed collisions and multiplicative relations

For every \(c^0\) in the box satisfying these last bounds, (3) and (5) give
\[
                m(P_{c^0})\le
             \frac{\log M+\tfrac12\log(2b+1)}N<\lambda .             \tag{8}
\]
Thus a tuple \(z^0\) over \(c^0\) consists of units and lies outside \(\mathcal A_b\).
For \(\mathcal A_b=\mathcal D_b\), choose two distinct signed positions \((i,\epsilon),(j,\epsilon')\) and \(n\ge1\) giving equal powers.
With \(e_i\) denoting the coordinate vectors, take \(a=n(\epsilon e_i-\epsilon'e_j)\ne0\).
For \(\mathcal A_b=\mathcal M_b\), choose any nonzero relation vector \(a\in\mathbb Z^b\) with \((z^0)^a=1\).
In either case \((z^0)^a=1\) and \((wz)^a\ne1\) for all \(w\in W_b\) and all \(z\in\mathcal A_b\).

Include in \(U\) for this \(c^0\) the factor \(V_a\) given by
\[
                     V_a(c(Z))=\prod_{w\in W_b}((wZ)^a-1).
\]
It is nonzero since each Laurent factor is nonzero and the Laurent ring is a domain.
The product is invariant under \(W_b\).
Grouping opposite powers in each variable by the recurrence for \(C_j\) gives a symmetric polynomial over \(\mathbb Z\) in the traces \(Z_i+Z_i^{-1}\).
Symmetry follows also from uniqueness of this expression, since distinct trace monomials have distinct leading Laurent vectors.
The [integral subtraction argument of C1010 v2](Yin_C_G1010_v2.md#roots) expresses it as a polynomial over \(\mathbb Z\) in \(c\).
The source for this symmetric polynomial identity is [Mil22, Kea Books edition, Theorem 5.36, pp. 99–101](../audits/literature/Mil22/readme.md#symmetric), used here for attribution at the recorded statement and leading term inspection scope.

The factor \(V_a\) vanishes at \(c^0\) and is nonzero on the required tuples.
Take \(U\) to be the product of the indicated factors over the two finite lists, with empty products equal to one.
Since \(c\equiv c^0\pmod p\) implies \(V_a(c)\equiv V_a(c^0)\pmod p\), this finishes (6).
The use of the original coefficients in (7) allows all nonintegral fractions to be handled regardless of the size of \(\rho\).

<a id="divisor"></a>
## A common divisor of the values of a product

Fix a prime \(q\nmid C\) and add \(q\) to \(S\).
Fix a positive integer \(K\).
For a positive integer \(\ell\) put
\[
 e_p=\left\lfloor\frac{\ell}{p-1}\right\rfloor,\qquad
 D_\ell=\prod_{p\notin S}p^{e_p},\qquad h=K\ell,\qquad d=h+J\ell .
\]
Only primes up to \(\ell+1\) occur.
For each \(p\notin S\) with \(e_p>0\), use \(J\) indeterminates \(T=(T_1,\ldots,T_J)\) and form
\[
 B_p(T)=\prod_{i=1}^J(1-T_i^{p-1})^{e_p},\qquad
 A_p(T)= B_p(T)\,[B_p(T)^{-1}]_{<h},
\]
where the brackets keep the terms of total degree below \(h\) in the formal power series.
The constant term of \(B_p\) is one, so the inverse has integral coefficients by successive comparison of homogeneous parts.
Multiplication by \(B_p\) restores the constant term one and gives zero in all degrees from \(1\) to \(h-1\).
Since \(\deg B_p=J(p-1)e_p\le J\ell\), the degree of \(A_p\) is at most \(d-1\).

Choose
\[
 A(T)=1+\sum_{h\le|\nu|\le d} b_\nu T^\nu,\qquad
 \nu\in\mathbb Z_{\ge0}^J,\quad |\nu|=\sum_i\nu_i ,
\]
so that
\[
 A\equiv A_p\pmod{p^{e_p}}\quad(p\notin S,\ e_p>0),\qquad
 q\mid b_\nu,\qquad |b_\nu|\le qD_\ell .                              \tag{9}
\]
For each coefficient the moduli are pairwise coprime.
To combine the residues, for each modulus multiply its prescribed residue by the product of the other moduli and by an inverse of that product modulo the given modulus.
The sum has the required residues, and reduction modulo \(qD_\ell\) gives the bound.

Write \(G=(G_1,\ldots,G_J)\) and define the rational trace polynomial
\[
                   H_\ell(c)=\frac{U(c)^\ell A(G(c))}{D_\ell}.       \tag{10}
\]
For every integral \(c\), the list \(G(c)\) is integral.
Fix \(p\notin S\) with \(e_p>0\).
If some \(G_i(c)\) is nonzero modulo \(p\), multiplication by this residue permutes the nonzero residues modulo \(p\), so taking their product gives \(G_i(c)^{p-1}\equiv1\pmod p\).
It follows that \(p^{e_p}\mid B_p(G(c))\), hence \(p^{e_p}\mid A_p(G(c))\), and (9) gives \(p^{e_p}\mid A(G(c))\).
If all \(G_i(c)\) vanish modulo \(p\), (6) gives \(p\mid U(c)\) and \(e_p\le\ell\) gives \(p^{e_p}\mid U(c)^\ell\).
The choice of the factor supplying the divisibility can depend on both \(c\) and \(p\).
Thus the single integer \(D_\ell\) divides every value of the numerator in (10), and \(H_\ell(\mathbb Z^b)\subseteq\mathbb Z\).

<a id="units"></a>
## The extra prime and nonvanishing

For any tuple of algebraic units, \(c=c(z)\) has algebraic integer entries and every \(CG_i(c)\) is an algebraic integer.
Since \(A\) has degree at most \(d\), (9) gives
\[
                      C^d A(G(c))=C^d+q\beta
\]
with \(\beta\) an algebraic integer.
Vanishing would force \(\beta=-C^d/q\), a nonintegral rational since \(q\nmid C\).
This proves nonvanishing of \(A(G(c))\) on all unit tuples, without any condition on their powers.
The first part of (6) now gives \(H_\ell(c(z))\ne0\) on \(\mathcal A_b\).

In fact \(C^d A(G(c(Z)))\) is an integral Laurent polynomial reducing to the nonzero constant \(C^d\) modulo \(q\).
Dividing by its integral content preserves a nonzero constant reduction since the content is prime to \(q\).
Thus an integral factor with monomial reduction is compatible with simultaneous division at the other primes.
The estimates below compare the cost of the full product with that division.

<a id="rate"></a>
## Growth of the degree, the denominator and the norm

For every prime \(p\) the exponent of \(p\) in \(\ell!\) is
\[
          v_p(\ell!)=\sum_{j\ge1}\left\lfloor\ell/p^j\right\rfloor
                     \le\left\lfloor\ell/(p-1)\right\rfloor=e_p
\]
by counting the multiples of each power and summing the geometric series.
Since \(S\) is fixed, this gives
\[
 \log D_\ell\ge\log(\ell!)-\ell\sum_{p\in S}\frac{\log p}{p-1},
 \qquad
 \frac{\log D_\ell}{\ell}\longrightarrow+\infty .                   \tag{11}
\]
For the limit it suffices to use the factors of \(\ell!\) at least \(\ell/2\).
Also \(e_p\le\lfloor2\ell/p\rfloor\) for each prime, so \(D_\ell\) divides \((2\ell)!\).
In particular \(\log D_\ell\) has order \(\ell\log\ell\) for fixed \(S\).

Let \(u=\deg U\) and \(V=\|U\|_{K_b}>0\), using injectivity of the Laurent pullback and the norm identity above.
From (4), (9) and (10) we have
\[
 \begin{split}
 \deg H_\ell&\le \ell u+(K+J)\ell d_0,\\
 \|H_\ell\|_{K_b}
     &\le V^\ell
       \left(D_\ell^{-1}+q\binom{d+J}{J}\delta^{K\ell}\right).
 \end{split} \tag{12}
\]
Indeed each nonconstant term in \(A\) has total degree at least \(K\ell\), and there are at most \(\binom{d+J}{J}\) monomials of degree at most \(d\) in \(J\) variables by adjoining a slack exponent.
Each \(b_\nu/D_\ell\) has modulus at most \(q\).
The constants \(u,V,J,q,d_0,\delta\) are independent of \(K,\ell\).
For fixed \(K\), \(d=(K+J)\ell\) and the binomial coefficient grows at most polynomially in \(\ell\).
By (11) the term \(D_\ell^{-1}\) is eventually at most \(\delta^{K\ell}\).
Consequently
\[
      \liminf_{\ell\to\infty}
        \frac{-\log\|H_\ell\|_{K_b}}{\ell}
                     \ge K\log(1/\delta)-\log V .                   \tag{13}
\]

Choose \(K\) large enough that
\[
           \frac{K\log(1/\delta)-\log V}{u+(K+J)d_0}>\tau .         \tag{14}
\]
The ratio tends to \(\log(1/\delta)/d_0>\tau\) by (5).
With this fixed \(K\), all sufficiently large \(\ell\) give norm below one.
The polynomial is nonzero by nonvanishing on the nonempty set \(\mathcal A_b\), and a nonzero constant taking integer values has norm at least one.
Thus \(\deg H_\ell>0\) eventually.
Now (12)–(14) give \(-\log\|H_\ell\|_{K_b}>\tau\deg H_\ell\) for all sufficiently large \(\ell\).
The choices were made for one \(b\) and one target rate, before any evaluation tuple.
Taking the supremum over tests for each such rate proves (1).

<a id="records"></a>
## Passing to all degrees and coefficients

A uniform positive gap for the [common contract](../tasks/Yin_T_G0002_v1.md#contract) bounds both minima in (1) below by the same positive constant.
For the converse in (2), suppose that the positive values of total logarithmic measure have infimum zero among all nonzero integer polynomials.
Use [C933 v35, (9) and the strict record reduction](Yin_C_G0933_v35.md#records) at the [adopted scope](Yin_C_G0933_v35.md#decision-dyadic-code-transfer) checked in [R1890](../audits/reviews/Yin_R_G1890_v1.md#finding).
There is a sequence of monic irreducible reciprocal integer polynomials with algebraic units as roots and increasing degrees \(2b\) whose measures tend to zero.
Each attains the least positive measure through its degree and strictly improves on every smaller degree.
Here the minimization includes all integer competitors with the leading coefficient term.
Every positive power of a root retains degree \(2b\).
Indeed the cited reduction uses the norm to the field generated by a power of smaller degree to obtain a positive measure no larger than the record at a smaller degree.

Each such polynomial has an integral trace vector by the [reciprocal representation](#minimum).
The conjugates of a powered root occur among the powers of the \(2b\) original roots, so degree preservation forces all those powers to be distinct for each common exponent.
Thus the corresponding tuples belong to \(\mathcal D_b\) irrespective of their Galois groups.
In these dimensions \(\lambda_b(\mathcal D_b)\) equals the record measure, since every competitor in that minimum is an integer polynomial of degree \(2b\) with positive measure.
Equation (1) now gives a subsequence of rates tending to zero, proving (2).
Only a subsequence of dimensions is obtained by this argument.
For the second choice, (1) gives \(R_b(\mathcal M_b)\ge R_b(\mathcal D_b)\) by inclusion of the minimizing classes.
The pairwise comparison of powers leaves open whether every shrinking record sequence supplies multiplicatively independent tuples.

<a id="limits"></a>
## Where a uniform lower bound enters

For either class the nonvanishing conclusion concerns every eligible unit tuple with no measure restriction.
To choose the tests for a target rate \(\tau\), the proof first assumes that a number \(\rho\) strictly between \(\tau\) and \(\lambda_b(\mathcal A_b)\) is available.
The step requiring that separation is the inference from the small powered coefficients in (8) to the existence of a prohibited relation.
Without such a relation the factor \(V_a\) used in (6) is unavailable.
The fixed divisors and the extra prime address the subsequent integrality and nonvanishing requirements.
They supply no uniform positive choice of \(\rho\).

For a concrete test of this missing implication, fix \(\sigma>0\) and put \(n_b=\lceil4b/\sigma\rceil\).
Consider the assertion that for all sufficiently large \(b\), every integral \(c\) satisfying
\[
                   \max_{0\le j\le2b}|a_{n_b,j}(c)|
                                  \le e^{n_b\sigma}                  \tag{15}
\]
has a collision among the signed coordinates at some common positive power.
A counterexample has \(0<m(P_c)\le\sigma+\log(2b+1)/(2n_b)<2\sigma\) by (3) and [positivity](#minimum).
For fixed \(b,\sigma\) the resulting bound and (3) at \(n=1\) leave only finitely many integral polynomials to consider.
A uniform gap greater than \(2\sigma\) would therefore suffice for the assertion.
Conversely every strict record above with \(m(P_c)<\sigma/2\) satisfies (15), since \(4^b e^{n_b\sigma/2}<e^{n_b\sigma}\), and it has no such collision.
Thus the existence of some positive \(\sigma\) giving this assertion would already settle the gap direction of (2).
The construction leaves that uniform implication open.
In particular an extension of the [vanishing rate in C1010 v8](Yin_C_G1010_v8.md#statement) to \(\mathcal D_b\) would imply the existence of arbitrarily small positive total measures by (2).

## Assessment history

### Decision unit-rate

| Field | Value |
| --- | --- |
| date | 2026-12-31T08:22 |
| status | proved |
| reason | I adopt (1), (2) and the finite test after R3077 and R3078. I checked the order of the finite exceptions before the common denominator is chosen, the test at a separate prime, strictness at a minimizer, the limiting order of the degree and truncation parameters, and the use of distinct powers in both directions. The unrestricted equivalence uses the distinct-power class. The independent class has an exact rate formula of its own. No positive lower bound uniform in the dimension is adopted. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1010 v9](#statement) | For each of two conditions on algebraic unit tuples the best rate equals the least total measure in the corresponding class of integral trace vectors. It is not attained. For pairwise distinct signed powers the uniform lower bound is equivalent to the full Lehmer gap. |
| argument | [Admissible minima](#minimum) | Positive minimum and existence under both conditions. |
| argument | [Signed product](#upper) | Universal integrality and strict upper bound. |
| argument | [Small tests](#grid) | Simultaneous use of the original and powered coefficients. |
| argument | [Finite reductions](#residues) | Covering all common zeros beyond finitely many primes. |
| argument | [Prohibited relations](#relations) | Construction of a polynomial nonzero on the required unit tuples. |
| argument | [Common denominator](#divisor) | Simultaneous congruences after a truncated inverse. |
| argument | [Unit evaluation](#units) | Nonvanishing via another prime. |
| argument | [Limiting arithmetic](#rate) | Control of degree and norm with parameters chosen in order. |
| argument | [All degrees](#records) | Both directions of the equivalence. |
| argument | [Threshold](#limits) | Equivalent finite test and the missing uniform estimate. |
| dependency | [C1010 v8](Yin_C_G1010_v8.md#statement) | Laurent normalization. |
| dependency | [C1010 v8](Yin_C_G1010_v8.md#density) | Signed products and integral trace values. |
| dependency | [C1010 v2](Yin_C_G1010_v2.md#powers) | Powered coefficients. |
| dependency | [C1010 v2](Yin_C_G1010_v2.md#roots) | Norm and degree of the pullback. |
| dependency | [C1010 v2](Yin_C_G1010_v2.md#binomial) | Small integer-valued tests. |
| dependency | [C1010 v2](Yin_C_G1010_v2.md#grid) | Nonzero evaluation on a Cartesian grid. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#symmetric) | Symmetric polynomials. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records and distinct powers. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Torus integral. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | One-variable convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| support | [C1010 v8](Yin_C_G1010_v8.md#specialization) | Earlier obstruction on tuples without the unit hypothesis. |
| support | [R3070](../audits/reviews/Yin_R_G3070_v1.md#finding) | Scope of the signed orbit product. |
| support | [R3034](../audits/reviews/Yin_R_G3034_v1.md#finding) | Scope of the trace coefficient constructions. |
| support | [R1890](../audits/reviews/Yin_R_G1890_v1.md#finding) | Scope of the record statement. |
| review | [R3077](../audits/reviews/Yin_R_G3077_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3078](../audits/reviews/Yin_R_G3078_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-unit-rate)
