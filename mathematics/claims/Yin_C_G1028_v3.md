---
author: Yin
---

# Preserving the residues of a logarithmic derivative while shortening a cyclotomic correction

<a id="origin"></a>
## Which trace periods can have small signed cost?

On 1 January 2027 UTC I proposed this argument as a strategy delegate for Sheng Yin and developed the proof draft on assignment for [S94](../strategies/Yin_S_G0094.md#mechanism) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [model in C147 v312](Yin_C_G0147_v312.md#statement) keeps the nontorsion poles and nearly the same joint height.
The reduction required here also prescribes the residue at every original pole.
I impose a derivative identity separately on the blocks moved in [C147 v311](Yin_C_G0147_v311.md#vector).
The coordinating researcher pointed out the need for a span bound on the sparse pair before common division.
This bound controls the least trace period even when the initial correction has many different cyclotomic factors.

The [signed test of C992 v27](Yin_C_G0992_v27.md#period) uses values on the grid of the least period for a periodic representative of period prime to the modulus.
Here a local residue of the signed quotient detects the reduced roots on any translated grid, with an exceptional set from auxiliary roots of unity of order divisible by the modulus.
This gives a restriction on the number of roots covered by several short periods.

<a id="statement"></a>
## A short integral correction and two restrictions on the reduced roots

Use natural logarithms and probability arclength \(\nu\) on the unit circle \(\mathbb T\) as in [Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial \(F(X)=c\prod_i(X-\alpha_i)\) and a rational function \(Z\) put
\[
 m(F)=\int_{\mathbb T}\log|F|\,d\nu
     =\log|c|+\sum_i\log^+|\alpha_i|,
 \qquad I(Z)=\int_{\mathbb T}\log^+|Z|\,d\nu,
 \qquad \log^+x=\log\max(1,x)\quad(x\ge0).
\]
The [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows from [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) after removal of zeros at the origin.
Roots count with multiplicity, boundary singularities are logarithmically integrable and multiplication by a Laurent monomial leaves both integrals unchanged.
Write \(\ell(F)\) for the sum of absolute coefficients and \(\operatorname{span}(F,G)\) for the diameter of the union of the two exponent supports.
For a rational function use the span of a coprime Laurent pair as its degree.

Let \(P\in\mathbb Z[X]\) be monic, irreducible and reciprocal of degree \(d=2g\ge2\), with \(P(0)=1\) and \(\mu=m(P)>0\).
Take any prime \(p>d\), put \(R=dP-XP'\) and denote reduction modulo \(p\) by a bar.
An admissible pair consists of \(E\in\mathbb Z[X^{\pm1}]\) and a product \(C\) of cyclotomic polynomials, allowing a sign, repetitions and the empty product, satisfying
\[
 \frac{\bar E}{\bar C}=\frac{\bar R}{\bar P}\quad\text{in }\mathbb F_p(X).
 \tag{1}
\]
Put
\[
 A=\frac{E}{pC},\qquad f=A-\frac{R}{pP},\qquad
 H=\mu+I(f),\qquad k=e^{4H},\qquad L=\log\big(3d(1+\log p)\big).
\]
For a signed sum we take the modulus after summing and then integrate its positive logarithm.
Write \(\Lambda\) for the distinct roots of \(\bar P\) in \(\overline{\mathbb F}_p^\times\), \(r=|\Lambda|\), \(m_z\) for the multiplicity at \(z\) with value zero off \(\Lambda\), and \(\mathcal A\) for the set of their multiplicative orders.
Let \(T_0\) be the least positive period modulo \(p\) of the power sums \(t_j=\sum_{P(\alpha)=0}\alpha^j\), \(j\in\mathbb Z\).

**Finite inputs.**
There is an absolute constant \(c\ge1\) with the following properties.
For each admissible pair and \(0<\epsilon\le1/2\) there is another admissible pair \(E_*,C_*\) for the same \(P,p\).
Using stars for its functions, we have
\[
 \boxed{\begin{aligned}
 |I(f)-I(A)|&\le\log 3, &
 |I(f_*)-I(f)|&\le\epsilon, &
 |I(A_*)-I(A)|&\le 2\log 3+\epsilon .
 \end{aligned}}                                                     \tag{2}
\]
The new function admits integral Laurent presentations
\[
 f_*=\frac{U_*}{V_*}=\frac{Y_*}{PC_*},\qquad
 Y_*=\frac{PE_*-C_*R}{p},\qquad \gcd(Y_*,PC_*)=1 .
\]
Here \(V_*\) is primitive, \(C_*\) is monic and the first pair can have a common polynomial factor.
For
\[
             N=d(1+\log p)\exp(c k^2)(L/\epsilon)^{c k}
\]
we have simultaneously
\[
 \boxed{\begin{aligned}
 \deg f_*&=\operatorname{span}(Y_*,PC_*)\le
                   \operatorname{span}(U_*,V_*)\le N,\\
 \log\big(\ell(U_*)+\ell(V_*)\big)&\le c k^2,\\
 \operatorname{supp} U_*\cup\operatorname{supp} V_*
   &\subseteq b_0+\{w_*\cdot u:u\in\mathbb Z^n,\ \|u\|_\infty\le R_0\},
 \qquad n,\log(2R_0)\le c k .
 \end{aligned}}                                                     \tag{3}
\]
Here \(n,R_0\) are positive integers, \(b_0\in\mathbb Z\) and \(w_*\in\mathbb Z^n\).
With \(\varphi\) denoting Euler's totient function, the period and orders satisfy
\[
 \boxed{\qquad T_0=\operatorname{lcm}_{a\in\mathcal A}a,\qquad
      \log T_0\le \exp(c k^2)L,\qquad
      \sum_{a\in\mathcal A}\varphi(a)\le \deg C_*\le N-d .\qquad}      \tag{4}
\]

**Shrinking records.**
Let \(\mathfrak m_j\) be the least positive total logarithmic Mahler measure through degree \(j\) over all nonzero integer polynomials.
Consider any sequence of monic [strict records, C933 v35, (9)](Yin_C_G0933_v35.md#records) with \(0<\mu=\mathfrak m_d<\mathfrak m_{d-1}\) and \(\mu\to0\).
Then \(d\to\infty\), the finite hypotheses on \(P\) hold eventually and all positive powers of each root have degree \(d\).
Allow \(p\) and the admissible pair to vary at every step.
Assume
\[
                           I(A)=o(\log\log d).                       \tag{5}
\]
Fix \(0<\delta<1\) and write \(B_d=\exp((\log d)^{1-\delta})\).
For \(p\nmid T\) let \(\boldsymbol\mu_T\) denote the group of \(T\)-th roots of unity in the residue field.
Uniformly for all integers \(1\le T\le dB_d\) prime to \(p\) and all \(\omega\in\overline{\mathbb F}_p^\times\),
\[
 \boxed{\quad |\Lambda\cap\omega\boldsymbol\mu_T|
             \le\max\left\{d/B_d,\ (2+o(1))d\mu/\log p\right\} .\quad} \tag{6}
\]
In particular any bounded number of these grids covers only \(o(r)\) points, and \(T_0>dB_d\) eventually.
If also \(p\le d^D\) for fixed \(D>1\), then for every fixed \(\rho>0\) eventually
\[
 \boxed{\quad \max\mathcal A\le d\exp((\log d)^\rho),\qquad
        |\mathcal A|\ge (1/2-o(1))\,\frac{r\log p}{d\mu} .\quad}        \tag{7}
\]
Hypothesis (5) concerns the signed integral of the entire correction, regardless of the number of terms or periods used to present it.

<a id="poles"></a>
## The rational function with prescribed residues

The polynomial \(P\) has simple roots, all nontorsion units, by irreducibility, positive measure and the end coefficients.
By (1), \(Y=(PE-CR)/p\) is an integral Laurent polynomial and \(f=Y/(PC)\).
At a root \(\alpha\) of \(P\),
\[
                 pY(\alpha)=C(\alpha)\alpha P'(\alpha)\ne0 .
\]
Thus \(f\) has a simple pole of residue \(\alpha/p\) at each such \(\alpha\).
Cancel the common factors of \(Y,PC\) and choose a common shift to obtain a coprime ordinary integral pair \(Y_0,D_0\) for \(f\).
The denominator \(PC\) is primitive and the cancelled factors, apart from units, are cyclotomic.
Here and below we use [Gauss's lemma, Hun74, Lemma III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products) for multiplicativity of content, also after clearing Laurent shifts.
We use cyclotomic integrality and factorization from [Bel17, author notes of 12 April 2017, pp. 3, 6–7, Theorem 7](../audits/literature/Bel17/Yin_U001.md#bel17-u001) and irreducibility over the rationals from [Mil22, Kea Books edition, Theorem 5.10, pp. 83–84](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree).
The linked inspections cover the content proof, cyclotomic integrality and the first proof of irreducibility.
In particular \(D_0\) is primitive, \(m(D_0)=\mu\) and the ordinary joint height is
\[
             \int\log\max(|Y_0|,|D_0|)\,d\nu=\mu+I(f)=H .
\]

Use [C992 v1, the boundary calculation preceding (10)](Yin_C_G0992_v1.md#circle) with \(W=XP'-gP\).
The rational function \(K\) there has positive real part in the open disk, \(K(0)=1\) and nonnegative real part at regular boundary points.
On the circle \(W/P\) is purely imaginary of modulus \(g|\Im K|\).
Since \(R/P=g-W/P\), putting \(q=g/p<1/2\) gives
\[
 \max(1,|R/(pP)|)^2
    =\max(1,q^2(1+(\Im K)^2))
    \le 1+q^2(\Im K)^2\le |1+qK|^2 .
\]
The same calculation gives \(\int\log|1+qK|\,d\nu=\log(1+q)\).
Thus \(I(R/(pP))\le\log(3/2)\).
Using \(I(F+G)\le\log2+I(F)+I(G)\) in both directions proves the first bound of (2) for every admissible pair.

<a id="rows"></a>
## A common multiplier and the leading terms at the poles

Apply [C147 v310, (8)](Yin_C_G0147_v310.md#rounding) with the coefficient conclusion of [C147 v293, (5)](Yin_C_G0147_v293.md#upper) to \(Y_0,D_0\) with the identity matrix.
The quotient is nonconstant by its poles.
Coprimality gives an integral polynomial multiplier, which we divide by its content.
Let \(U,V\) be the resulting pair, so \(V\) is primitive.
After a common Laurent shift we may put the combined support in \(\{w\cdot u:u\in\mathbb Z^n,\ \|u\|_\infty\le R_0\}\) for a vector \(w\in\mathbb Z^n\).
With \(s\) the size of the support union we have
\[
 n\ll k,\qquad \log(2R_0)\ll k,\qquad \log(2s)\ll k^2,\qquad
                  \log(\ell(U)+\ell(V))\le J\ll k^2 .               \tag{8}
\]
Indeed each original entry has measure at most \(H\), so the coefficient bound and the support count give the last estimate.
Choose \(J\ge 1+H\), increasing the absolute constant if needed.

Write \(\partial=X\,d/dX\), and set \(l=\operatorname{ord}_P V\ge1\).
Then \(\operatorname{ord}_P U=l-1\).
In the coordinate \(X=\alpha e^t\) the leading term of \(f\) is \(1/(pt)\), because \(X-\alpha=\alpha t+O(t^2)\).
Comparing the first nonzero coefficients of the rows in this coordinate gives
\[
           \partial^l V(\alpha)=pl\,\partial^{l-1}U(\alpha)
                          \quad(P(\alpha)=0).                      \tag{9}
\]
In fact the ratio of \(\partial^{l-1}U(\alpha)/(l-1)!\) to \(\partial^l V(\alpha)/l!\) is \(1/p\).

We use [Vou96, author manuscript, §1, pp. 1, 3–4, Corollary 2](../audits/literature/Vou96/Yin_U001.md#height) at the inspected statement scope.
For a nonzero nontorsion algebraic number of degree \(h\ge2\) its primitive minimal polynomial has logarithmic measure greater than \(2/\log^3(3h)\).
The original determinant proof and numerical choices lie outside that inspection.
A primitive linear polynomial with a nonzero nontorsion root has measure at least \(\log 2\).
In particular \(\mu\gg\log^{-3}(3d)\) and \(l\mu\le m(V)\le J\), so \(l\ll J\log^3(3d)\).

<a id="blocks"></a>
## Preserving the derivative identity separately on each block

Take a sufficiently large absolute \(C_1\) and set
\[
          T_1=\left\lceil C_1 d J^2(1+\log p)\log^7(3dJ)\right\rceil .
\]
Cut the ordered union of the two supports at every gap greater than \(T_1\).
With \(a_i\) the least exponent in the \(i\)-th block, write
\[
                  (U,V)=\sum_i X^{a_i}(U_i,V_i).
\]
Each nonzero entry inside a block is an ordinary polynomial of degree at most \(T_1 e^J\), since \(s\le e^J\).
The [minimum of the orders in C147 v311, (3)](Yin_C_G0147_v311.md#gaps) at degree cutoff \(d\) applies separately to \(U,V\).
Our larger cutoff and the union of supports can only merge blocks of the individual rows.
Each merged block therefore vanishes to at least the original order, and at least one attains that order by summation.
Give a zero block entry infinite order.
In particular \(P^l\mid V_i\) and \(P^{l-1}\mid U_i\).

In (9) every term involving a derivative of \(X^{a_i}\) vanishes by these divisibilities.
Consequently
\[
  \sum_i\alpha^{a_i}W_i(\alpha)=0,\qquad
                  W_i=\partial^l V_i-pl\,\partial^{l-1}U_i .
\]
Each shifted \(W_i\) stays within its original block.
Unless they all vanish identically, we have
\[
 \log\sum_i\ell(W_i)
 \le J+\log(2pl)+l\log(1+T_1e^J)< T_1\mu/d .                       \tag{10}
\]
For the strict inequality the upper bound is
\(O((1+\log C_1)J^2(1+\log p)\log^4(3dJ))\), by the bound on \(l\) and \(\log(1+\log p)\le\log p\).
The right side is at least an absolute positive constant times \(C_1J^2(1+\log p)\log^4(3dJ)\).

Use the [unit case of the gap estimate in C345 v250](Yin_C_G0345_v250.md#cuts), which applies the argument of [Len99a, author copy, Proposition 2.3, printed p. 270](../audits/literature/Len99a/readme.md).
For a cut between two blocks, a nonzero prefix value at \(\alpha\) has nonzero integral norm since \(\alpha\) is a unit.
Bound this prefix using its own terms at conjugates of modulus at least one and the negative suffix at the other conjugates.
If the intervening gap is \(G\), the logarithm of the norm in absolute value is at most \(d\log\sum_i\ell(W_i)-G\mu\), since the sums of logarithmic radii outside and inside are \(\mu\) and \(-\mu\).
This is negative by (10).
A cut with an empty side already gives zero.
Consecutive differences of the vanishing prefixes, including the total sum, give
\[
             \boxed{\quad P\mid W_i\quad\text{for every }i.\quad}    \tag{11}
\]
The identity thus holds after a separate monomial translation of each block, provided both entries in that block move together.

<a id="move"></a>
## One substitution for the residue, height and support constraints

Fix \(0<\eta\le1/2\), to be chosen below.
Lift each occupied exponent once to the box of (8), using the same representative for both entries.
By [the comparison in C147 v311](Yin_C_G0147_v311.md#comparison) with precision \(\eta\) and length parameter \(J\), one can take a radius \(R_1\ge 10\sqrt n R_0\) with
\[
                      \log(2R_1)\ll\log(2nR_0J/\eta).
\]
For every vector \(w_*\) with the same zero relations as \(w\) on integer vectors of Euclidean length at most \(R_1\), the two reduced pairs satisfy the order class and height comparisons of [C147 v311](Yin_C_G0147_v311.md#statement).
In particular, for the identity matrix the old reduced height is \(H\le J\).
The sum of measures of the nonzero nontorsion factors in the new reduced denominator, with multiplicities, is at most \(e^\eta\mu\).
Indeed the denominator row is among the integral forms there by (8), and its order after division is its original order minus the smaller of the orders of the two entries.
This is a nonnegative weight on each common class.
The old sum with that weight is \(\mu\).

In [C147 v311, (6) and its integer solution](Yin_C_G0147_v311.md#vector) use our cutoff \(T_1\) for the values to preserve.
For all \(b\in\mathbb Z^n\) with \(\|b\|_2\le R_1\) the resulting vector satisfies
\[
 \begin{aligned}
 w_*\cdot b&=w\cdot b &&\text{if }|w\cdot b|\le T_1,\\
 |w_*\cdot b|&>T_1 &&\text{if }|w\cdot b|>T_1,\\
 \|w_*\|_\infty&\le T_1(2nR_1)^{O(n)} .
 \end{aligned}                                                       \tag{12}
\]
The bound in that argument holds for an arbitrary positive integer cutoff.
The bounds for the minors used to solve the equalities depend only on \(n,R_1\).
The prescribed right sides have size at most \(T_1\), and the number of excluded hyperplanes is at most \((2T_1+1)(1+2\lceil R_1\rceil)^n\).
Thus the enlarged cutoff enters the bound linearly.

Write \(U_*,V_*\) for the substituted rows before division.
All support differences use vectors of length at most \(2\sqrt n R_0\).
The zero relations in (12) preserve distinct occupied positions and their two coefficient lists, hence nonvanishing, linear independence and primitivity of \(V_*\).
The other relations in (12) preserve the graph joining positions at distance at most \(T_1\), including signed differences on its edges.
Its connected components are exactly the blocks of the combined support, so each pair \((U_i,V_i)\) receives a single common shift.
Translation preserves the order of every block entry at each \(\alpha\).
Apply the minimum formula again at the new positions with the unchanged lengths, first on the individual supports and then merging into the combined blocks as before.
It gives the order of each translated sum as the minimum of the orders of its block entries.
In particular
\[
          \operatorname{ord}_\alpha V_*=l,\qquad
          \operatorname{ord}_\alpha U_*=l-1 .
\]
This prevents cancellation of the leading terms in the translated sums.
Using (11) and the vanishing lower derivatives in the translated blocks proves (9) for \(U_*,V_*\).
Thus \(f_*=U_*/V_*\) still has residue \(\alpha/p\) at each \(\alpha\).

The support bound before cancelling anything is
\[
   S_*=\operatorname{span}(U_*,V_*)\le 2nR_0\|w_*\|_\infty
        \le T_1(2nR_0J/\eta)^{O(n)} .                                \tag{13}
\]
For Laurent polynomials the two extreme exponents add under multiplication.
A common factor of span \(h\) therefore adds \(h\) to the combined span as well.
Hence the degree of the reduced pair is at most \(S_*\).

<a id="precision"></a>
## Excluding additional poles and restoring the integral pair

Use the precision argument of [C147 v312](Yin_C_G0147_v312.md#precision) with the size bound (13).
Set
\[
       B=L+k^2+k\log(1/\epsilon),\qquad
       \eta=\frac{c_0\epsilon}{(1+\mu)B^4}
\]
for a sufficiently small absolute \(0<c_0<1/2\).
By (8), (13) and \(0<\mu\le H\),
\[
 \log(2+S_*)\le\log(d(1+\log p))
       +O\big(k^2+k\log L+k\log(1/\epsilon)+k\log(1/c_0)\big)
       \ll (1+\log(1/c_0))B .
\]
Here \(k\log B\ll k\log L+k^2+k\log(1/\epsilon)\) by bounding \(B\) by a constant times \(L(1+k^2)(1+\log(1/\epsilon))\), and \(k\log L\ll k^2+L\).
The first inequality gives \(S_*\le N\) for a sufficiently large absolute \(c\) once \(c_0\) is fixed.

The old orbit already contributes \(\mu\) to the reduced denominator after substitution.
Additional nonzero nontorsion factors would have total measure at most \((e^\eta-1)\mu\le 2c_0/B^4\).
Each would have degree at most \(S_*\) and measure at least
\[
                 \frac{c_2}{(1+\log(1/c_0))^3 B^3}
\]
for an absolute \(c_2>0\) by the same individual degree estimate used for (9).
Choosing \(c_0\) small excludes every such factor.

Divide \(U_*,V_*\) by their integral Laurent gcd.
The denominator remains primitive by multiplicativity of content.
After removing its initial monomial and choosing its sign, its irreducible factors are \(P\) once and cyclotomic polynomials with their multiplicities.
Indeed any irreducible with a root of unity is associate over \(\mathbb Q\) to the corresponding monic cyclotomic polynomial, and primitivity fixes the scalar up to sign.
Thus we obtain an integral Laurent numerator \(Y_*\) and denominator exactly \(PC_*\) with \(C_*\) monic.
In particular
\[
                (U_*,V_*)=D_*(Y_*,PC_*)
\]
for a primitive integral Laurent polynomial \(D_*\), absorbing the common Laurent unit.
The orders of \(D_*\) and \(Y_*\) at \(\alpha\) are exactly \(l-1\) and zero respectively.
The reduced pair has height \(\mu+I(f_*)\), and the height comparison from the zero relations preserved in (12) gives \(|I(f_*)-I(f)|\le\eta\le\epsilon\).

At each \(\alpha\) the preserved residue gives
\[
 pY_*(\alpha)=\alpha P'(\alpha)C_*(\alpha)=-R(\alpha)C_*(\alpha).
\]
Since \(P\) is monic we have
\[
        E_*=(pY_*+C_*R)/P\in\mathbb Z[X^{\pm1}]
\]
by clearing any negative exponents before division.
This proves (1) for the new pair and \(f_*=E_*/(pC_*)-R/(pP)\).
Applying the circle comparison to both pairs proves (2), and (8), (12) and (13) prove (3).
At fixed \(P,p\), a bound on \(H\) and a positive precision thus restrict the search for the new pair to finitely many integer coefficient lists and exponent positions after a common shift.
The approximation to precision \(\epsilon\) concerns \(I(f)\).

<a id="period"></a>
## An upper bound for the least period from the sparse denominator

By [C992 v27, the least grid](Yin_C_G0992_v27.md#grid), the traces are integral and reduce to \(\sum_{z\in\Lambda}m_z z^j\).
For \(z\in\Lambda\) we have \(1\le m_z\le d<p\).
The first \(r\) differences at a period \(h\) give a homogeneous system with entries \(z^i\), \(0\le i<r\), and unknowns \(m_z(z^h-1)\).
Its determinant is nonzero because the \(z\) are distinct, giving \(z^h=1\) on \(\Lambda\).
The converse follows by substitution.
This gives the first assertion of (4).
Also \(\bar R/\bar P=d-X\bar P'/\bar P\) has a simple pole at every such \(z\), forcing \(\bar C_*(z)=0\).

For \(p\nmid a\), the roots of \(\bar\Phi_a\) are simple of exact order \(a\), by factorization of \(X^a-1\) and separability.
For \(h\ge1\),
\[
                \bar\Phi_{ap^h}=\bar\Phi_a^{\varphi(p^h)} .
\]
Indeed \(\Phi_a(X^{p^h})/\Phi_a(X^{p^{h-1}})=\Phi_{ap^h}(X)\) by the exact orders of the complex roots, and reduction gives the displayed power.
Thus each \(a\in\mathcal A\) requires a factor \(\Phi_{ap^h}\) of \(C_*\) for some \(h\ge0\), of degree at least \(\varphi(a)\).
Different \(a\) require different factors.
Summing and using (3) gives the last bounds in (4).

For the middle bound use (3) at \(\epsilon=1/2\), since \(T_0\) is determined by \(P,p\).
Every required factor also divides \(V_*\) by the integral proportionality above.
Fix an exponent \(e_0\) of \(V_*\) and write the others as \(e_i\).
At a primitive \(ap^h\)-th root where \(V_*\) vanishes, partition its terms into minimal vanishing subsums.
The subsum containing the term at \(e_0\) contains another term at some \(e_i\).
By the [rational relation argument in C345 v204](Yin_C_G0345_v204.md#orders), every ratio of roots of unity within that subsum has order dividing \(Q_s=\prod_{q\le s,\ q\ {\rm prime}}q\).
The attribution to Mann's Theorem 1 and the all-pairs calculation are checked in [Eve99, published edition, §2, pp. 46–48, following (2.1) and in (2.2)–(2.5)](../audits/literature/ND26/Yin_U005.md#nd26-u005-mann).
We use the local proof for rational coefficients, including coincident roots of unity.
The inspection in C345 v204 did not include Mann's original proof.

Consequently \(a\mid Q_s|e_i-e_0|\) for some \(i\) at every occupied order.
Since the differences are nonzero and bounded by \(S_*\) before division,
\[
 T_0\mid Q_s\prod_i|e_i-e_0|,\qquad
           \log T_0\le s\log(2s)+(s-1)\log N .
\]
With the absolute constant already fixed in (3), we have \(\log(2s)\ll k^2\) and \(\log N\ll L+k^2+k\log L\) at this precision.
This proves (4) on enlarging \(c\) once for both bounds.

<a id="residue"></a>
## Local residues at auxiliary poles of arbitrary multiplicity

For the grid argument take the compressed pair at precision \(1/2\).
Use the complete unramified discrete valuation ring \(\mathcal O\) of [Bui15, journal edition, §1, p. 246](../audits/literature/Bui15/Yin_U001.md#bui15-u001), with uniformizer \(p\) and residue field \(\overline{\mathbb F}_p\).
We use the description of this ring and its roots of unity at statement scope without a review of its construction, as in [C992 v27](Yin_C_G0992_v27.md#collisions).
For \(p\nmid T\) its \(T\)-th roots of unity reduce bijectively to \(\boldsymbol\mu_T\), since the factorization into linear factors reduces to a separable polynomial.
Every nonzero residue has finite order prime to \(p\), so has a unique lift of order prime to \(p\) by this bijection and passage to a common multiple.
We also use \(\boldsymbol\mu_T\) for the lifted group when working in characteristic zero.

Let \(\mathcal B\) consist of all residues of exact order \(a\) for which \(p\nmid a\) and \(C_*\) contains some \(\Phi_{ap^h}\) with \(h\ge1\).
The degree paid by such a factor is \(\varphi(a)p^{h-1}(p-1)\), whence
\[
                        |\mathcal B|\le\frac{N}{p-1}.                \tag{14}
\]
For \(z\notin\mathcal B\) nonzero and \(\xi\) its lift, define
\[
       D(\xi)=p\,\operatorname{Res}_{X=\xi}
                              \left(f_*(X)\frac{dX}{X}\right).
\]
The residue of \(Z(X)\,dX\) is the coefficient of \((X-\xi)^{-1}\) in the Laurent expansion of \(Z\).
We claim
\[
                  D(\xi)\in\mathcal O,\qquad
                  \overline{D(\xi)}=-m_z .                          \tag{15}
\]
Over characteristic zero \(P(\xi)\ne0\), so the residue comes entirely from \((E_*/C_*)\,dX/X\).
For \(z\notin\mathcal B\), if \(C_*=(X-\xi)^j C_1\) with \(C_1(\xi)\ne0\), then \(C_1(\xi)\) is a unit in \(\mathcal O\).
Indeed the factors of order prime to \(p\) keep distinct roots after reduction, and the formula for \(\bar\Phi_{ap^h}\) excludes any other contribution there.
The local series of \(E_*/(XC_1)\) therefore has integral coefficients, also for negative powers in \(E_*\) since \(\xi\) is a unit.
Taking the residue commutes with reduction of this differential, including the case \(j=0\) with residue zero.
By (1) the reduction of \((E_*/C_*)\,dX/X\) equals \((d/X-\bar P'/\bar P)\,dX\).
Writing \(\bar P=(X-z)^{m_z}P_1\) with \(P_1(z)\ne0\) gives \(\bar P'/\bar P=m_z/(X-z)+P_1'/P_1\), so the residue is \(-m_z\).
This proves (15).

<a id="example"></a>
## A double pole at one and simple poles at primitive thirteenth roots

Take the [quartic example of C992 v27](Yin_C_G0992_v27.md#example) with
\[
 \begin{aligned}
 P&=X^4-X^3-X^2-X+1,\qquad p=13,\qquad G=1-X^7,\\
 E_0&=4+X+3X^2+7X^3+7X^4+3X^5+X^6 .
 \end{aligned}
\]
Here \(P\) is irreducible of fixed positive measure and \(\bar P=(X^2-7X+1)^2\) has two distinct roots of order seven.
The identity \(PE_0-GR=-13X^5(1+X)\) gives the initial congruence.
Choose
\[
          \frac EC=\frac{E_0}{G}+\frac{13}{G^2}+\frac{13}{1-X^{13}}
\]
with common denominator \(G^2(1-X^{13})\), a cyclotomic product up to sign.
The last two terms preserve (1).
At \(X=1\), the first differential after multiplication by \(dX/X\) has residue \(-E_0(1)/7=-26/7\).
For the second use \(y=X^7\), so \(dX/X=dy/(7y)\) and the coefficient of \((y-1)^{-1}\) in \(1/(y(1-y)^2)\) is \(-1\).
Its residue is \(-13/7\).
The final term gives residue \(-1\) by the same change with \(y=X^{13}\) and a simple pole.
Thus the total residue reduces to \(-1\) although \(m_1=0\).
The pole at each primitive thirteenth root survives since the first two terms are regular there, so the exceptional class of one persists after common division.
This example shows the need for the exclusion in (15) for general admissible pairs.
It makes no assertion about shrinking records.

<a id="cosets"></a>
## Compressing the values of the residues on a coset

We now assume (5) along the sequence in the statement.
By (2), \(H=o(\log\log d)\), so \(k=(\log d)^{o(1)}\).
In particular (14) gives
\[
                   |\mathcal B|\le\exp((\log d)^{o(1)})              \tag{16}
\]
uniformly even for arbitrarily large \(p\).
To see this put \(u=\log p\ge\log d\), so \(L=\log(3d)+\log(1+u)\).
The logarithmic derivative in \(u\) of \(e^{-u}(1+u)L^{ck}\), holding \(k\) fixed, is
\[
                       -1+\frac{1+ck/L}{1+u}<0
\]
eventually throughout that range.
Use \(1/(p-1)\le2e^{-u}\) and the value at \(u=\log d\) in (14).
The logarithm of the resulting bound is \(O(k^2+(1+k)\log\log(3d))\), proving (16).

Fix an allowed grid of size \(T\) in (6), and write \(b=|\Lambda\cap\omega\boldsymbol\mu_T|\).
It suffices to treat \(b\ge d/B_d\).
Remove the common shift \(b_0\) from \(U_*,V_*\) without changing \(f_*\).
Take
\[
          Q=\left\lceil 64nR_0s(T/b)\log d\right\rceil .
\]
Then \(\log(Q^n)\ll k^3+k\log\log(3d)+k\log B_d=o(\log d)\) by (8), \(T/b\le B_d^2\) and fixed \(\delta>0\).
Use [the simultaneous approximation of C904 v10](Yin_C_G0904_v10.md#cosets) on the generators as in [C992 v27](Yin_C_G0992_v27.md#period).
Two of the \(Q^n+1\) vectors of fractional parts of \(i w_*/T\), \(0\le i\le Q^n\), lie in the same half-open cube of side \(1/Q\).
Subtracting gives \(1\le q\le Q^n\) and an integer vector \(v\) with \(\|q w_*-Tv\|_\infty<T/Q\).
Put
\[
          c_1=\gcd(q,T),\qquad M=T/c_1,\qquad a=q/c_1 .
\]
Then \(\gcd(a,M)=1\), \(M\ge d^{1-o(1)}\) and \(\|a w_*-Mv\|_\infty<M/Q\).

Split the lifted grid into \(c_1\) cosets of \(\boldsymbol\mu_M\).
On each use the bijection \(\xi=\gamma Z^a\) for \(Z^M=1\) and a fixed lift \(\gamma\) on the coset.
Every exponent \(e=w_*\cdot u\) in either row has \(ae\bmod M\) represented by \((a w_*-Mv)\cdot u\), of absolute value at most
\[
                       W=nR_0M/Q .
\]
Form the series at each such \(\xi\)
\[
 \frac{U_*(\xi(1+t))}{1+t}=\sum_{i\ge0}u_i(\xi)t^i,\qquad
          V_*(\xi(1+t))=\sum_{i\ge0}v_i(\xi)t^i .
\]
Each coefficient as a function of \(Z\) on the grid is represented by an integral Laurent polynomial over \(\mathcal O\) supported in \([-W,W]\).
Indeed \(\xi^e(1+t)^e\) contributes scalar integer binomial coefficients times \(\gamma^e Z^{ae}\), with the same conclusion for \(e-1\) in the power of \(1+t\) in the numerator.
This argument includes all negative integer exponents.

Let \(j\) be the least index with \(v_j\) nonzero somewhere on this coset.
If \(V_*\) has \(s_V\le s\) terms, its order at every nonzero point in characteristic zero is at most \(s_V-1\).
Otherwise evaluation of its first \(s_V\) Euler derivatives starting at order zero would annihilate the nonzero coefficient vector scaled by the monomial values, contradicting invertibility of the square matrix of powers of the distinct exponents.
Thus \(0\le j<s\).

<a id="values"></a>
## Reduction of the ratio after common zeros on a coset

Where \(v_j(\xi)\ne0\), the coordinate \(X=\xi(1+t)\) gives \(dX/X=dt/(1+t)\).
For \(j\ge1\) set
\[
 F_j=\sum_{h=0}^{j-1}(-1)^h v_j^{\,j-1-h}
          \sum_{\substack{i+i_1+\cdots+i_h=j-1\\ i\ge0,\ i_1,\ldots,i_h\ge1}}
                           u_i\prod_{\lambda=1}^h v_{j+i_\lambda}.
\]
The term for \(h=0\) uses \(u_{j-1}\) and the empty product.
Expanding the inverse of \(v_j+\sum_{a'\ge1}v_{j+a'}t^{a'}\) through degree \(j-1\) gives \(D(\xi)=p F_j(\xi)/v_j(\xi)^j\).
For \(j=0\) put \(F_0=0\), since the ratio is regular wherever \(v_0\ne0\).
Use the representatives from the preceding section and set
\[
                 F=p v_jF_j,\qquad G=v_j^{\,j+1},\qquad
                 D_1=2sW\le\frac{bM}{32T\log d}.
\]
Each of \(F,G\) is supported in \([-sW,sW]\), since every term uses \(j+1\le s\) factors.
By the choice of \(j\), the polynomial \(G\) is nonzero at some grid point.
Wherever \(G\ne0\) on this grid we have \(D(\xi)=F(Z)/G(Z)\), including the case \(j=0\).

Divide both polynomials by one coefficient of \(G\) of minimum valuation and call the results \(\widetilde F,\widetilde G\).
The reduction of \(\widetilde G\) is nonzero and has at most \(D_1\) zeros among the distinct reduced grid points by the exponent span.
Let \(e_\gamma\) count the points of the coset reducing into \(\mathcal B\).
By (16) and the lower bound on \(M\), \(e_\gamma=o(M)\) uniformly.
At least \(M-D_1-e_\gamma\) points have \(\overline{\widetilde G}(\bar Z)\ne0\) and \(\bar\xi\notin\mathcal B\).
At each of them \(\widetilde F(Z)=D(\xi)\widetilde G(Z)\) is integral by (15).
If a coefficient of \(\widetilde F\) had negative valuation, dividing \(\widetilde F\) by a coefficient of minimum valuation would give a nonzero reduction vanishing at all these points.
Their number exceeds \(D_1\) eventually, a contradiction.
This proves coefficient integrality and allows the use of
\[
        \overline{\widetilde F}(\bar Z)
           =-m_{\bar\xi}\overline{\widetilde G}(\bar Z)               \tag{17}
\]
at all those points.
The normalization can depend on the coset.

Let \(b_\gamma\) count the points of \(\Lambda\) in the reduced coset.
If \(\overline{\widetilde F}\) is identically zero, (17) and \(p>d\) give \(b_\gamma\le D_1+e_\gamma\).
Otherwise \(\overline{\widetilde F}\) has at most \(D_1\) zeros, so \(b_\gamma\ge M-2D_1-e_\gamma\).
Summing the first bound over the cosets of the first kind accounts for at most
\[
               (T/M)D_1+|\mathcal B|\le b/(32\log d)+o(b)=o(b)
\]
points of \(\Lambda\), since \(b\ge d/B_d\).
Each coset of the second kind contains \((1-o(1))M\) points of \(\Lambda\).
All error bounds here are uniform over the allowed grids, for the given sequence in (5).

<a id="collisions"></a>
## Counting equal powers in the original reduction

Put \(\Delta=\max(0,\log d-d^{-1}\log|\operatorname{disc}P|)\) and \(x=r\log p/d\).
We use [C992 v27, (8)–(10)](Yin_C_G0992_v27.md#collisions) on the distinct reduced roots, allowing repeated factors of \(\bar P\).
Those comparisons concern \(P,p\) alone and hold for every positive exponent \(M\).
The index comparison uses preservation of the degree by the \(M\)-th power, available on our records.
In particular for \(b_y=\#\{z\in\Lambda:z^M=y\}\) we have
\[
             \Delta\le x,\qquad
             \log p\sum_y b_y(b_y-1)\le d\Delta+2M(d-1)\mu .         \tag{18}
\]
This use retains the local factorization scope of that proof, including its statement-level use of the complete unramified ring and of [The26b, retained HTML of 17 November 2026, §59.32, Theorems 59.32.3 and 59.32.4](../literature/pdf/The26b/03QD--20261117.html) for lifting coprime factors.
The argument there counts a collision across distinct residual factors even when their individual multiplicities exceed one.

Two nonzero residues have equal \(M\)-th powers exactly when they lie in the same coset of \(\boldsymbol\mu_M\).
The cosets of the second kind therefore contribute at least \((1-o(1))b M\) ordered pairs of distinct residues to (18).
Since \(\Delta\le\log d\), \(M\ge d^{1-o(1)}\) and \(\mu\gg\log^{-3}(3d)\), we have \(\Delta/M=o(\mu)\).
It follows that
\[
                (1-o(1))\,\frac{b\log p}{d}
                     \le\frac{\Delta}{M}+2(1-1/d)\mu
                     =(2+o(1))\mu .
\]
This proves (6).

As in [C992 v27, (2) and (8)](Yin_C_G0992_v27.md#collisions), we have \(r\gg d/\log d\) and \(x\to\infty\) uniformly for \(p>d\).
Indeed [C933 v233, (1)](Yin_C_G0933_v233.md#statement) for the irreducible unit polynomial gives \(\Delta\gg\mu^{-1/3}\log(1/\mu)\).
Thus \(x\ge\Delta\to\infty\), giving \(r\ge d/(2\log d)\) eventually for \(p\le d^2\).
For \(p>d^2\), the bound \((d-r)\log p\le\log|\operatorname{disc}P|\le d\log d\) eventually gives \(r>d/2\).
Consequently both terms on the right of (6) are \(o(r)\).
The union bound proves the assertion about any bounded number of grids.
The group \(\boldsymbol\mu_{T_0}\) contains all of \(\Lambda\) and \(p\nmid T_0\), proving the lower restriction on \(T_0\).
In particular, for a denominator made of a fixed number of factors \(1-X^{n_i}\) with prime-to-\(p\) parts of \(n_i\) at most \(dB_d\), (1) would place all of \(\Lambda\) on that many grids.
This excludes (5) for that construction even allowing repeated factors and arbitrary Laurent numerators.

<a id="orders"></a>
## How many different orders are needed for polynomially bounded primes?

Assume \(p\le d^D\) with \(D>1\) fixed.
At \(\epsilon=1/2\), (3) gives \(\log(N/d)\ll_D k^2+(1+k)\log\log(3d)=(\log d)^{o(1)}\).
For \(a\in\mathcal A\), (4) gives \(\varphi(a)\le N\).
List the distinct prime divisors of \(a\) as \(q_1<\cdots<q_j\).
Counting residue classes avoiding their multiples by inclusion and exclusion gives
\[
       \frac a{\varphi(a)}
          =\prod_{i=1}^j\left(1+\frac1{q_i-1}\right)
          \le\prod_{i=1}^j(1+1/i)=j+1\le 1+\frac{\log a}{\log 2}.
\]
Here \(q_i\ge i+1\), \(a\ge 2^j\), and the empty product also gives the formula at \(a=1\).
Thus \(a\le N(1+\log a/\log 2)\).
The parenthesis is \(O(\sqrt a)\), giving \(a\ll N^2\) first and then \(a\ll N\log(2N)\).
This proves the upper bound in (7) for every fixed \(\rho>0\).

Use the first part of (7) with \(\rho=1/2\) and (6) with \(\delta=1/2\).
Each order \(a\) is prime to \(p\), so the corresponding points are counted in (6) with \(T=a\) and \(\omega=1\).
Here \(d/B_d=o(d\mu/\log p)\) by the lower bound on \(\mu\) and \(\log p\le D\log d\).
The sets of points of each exact order partition \(\Lambda\).
Summing the uniform bound gives \(r\le|\mathcal A|(2+o(1))d\mu/\log p\), proving the lower bound in (7).

<a id="limits"></a>
## The two scales of logarithmic cost

For the rational integral pair \(Y,PC\) the joint torus height in [C904 v309](Yin_C_G0904_v309.md#statement) is \(H\), since \(PC\) is primitive and \(m(PC)=\mu\).
Every original root survives and all other nonzero poles are torsion.
Thus [C904 v309, (10)](Yin_C_G0904_v309.md#shortening) gives \(\mu\gg(1+H)^3 e^{-36H}\).
Together with (2) this already excludes \(I(A)=o(\log(1/\mu))\) along shrinking records.
The lower bound \(\mu\gg\log^{-3}(3d)\) gives \(\log(1/\mu)=O(\log\log d)\), so (5) can be a weaker requirement when the measures shrink slowly.
A bound on the number of binomial factors alone supplies no estimate of the form (5).

The compression preserves a prescribed reduction with the original orbit of poles.
The period tests impose necessary conditions on the same reduction.
They leave open the existence of low-cost integral corrections in the remaining range of (5), including growing collections of orders meeting both bounds in (7) and the least common multiple bound in (4).

## Assessment history

### Decision compression-at-the-same-prime

| Field | Value |
| --- | --- |
| date | 2027-01-01T11:56 |
| status | proved |
| reason | I accept (2) through (7) after R3298 and R3299. The derivative identity holds on each combined block before translation. Preserving the short differences and the actual orders at the original orbit then preserves its residues. The precision choice excludes any additional nontorsion pole, and primitive divisibility restores an integral numerator for the same reduction. The bound on the unreduced span is essential to the period argument. Repeated auxiliary poles are allowed, with the indicated exceptional residue classes removed before using reduction of the local residues. The asymptotic restrictions have the stated cost and prime hypotheses. I retain the reported scopes on the degree estimate, valuation ring and lifting inputs. The local rational relation argument suffices without checking the original paper of Mann. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1028 v3](#statement) | Simultaneous compression preserving a specified reduction, the sparse span and degree, period bounds, the exceptional example and the two conditional estimates on reduced roots. |
| argument | [Integral pair](#poles) | Joint height, pole residues and comparison on the circle. |
| argument | [Sparse representation](#rows) | Primitive denominator, length and leading logarithmic derivatives. |
| argument | [Individual blocks](#blocks) | Height cutoff and preservation of the identity on every block. |
| argument | [Substitution](#move) | Short differences, positions, least orders and integral presentations. |
| argument | [Other poles](#precision) | Exclusion by mass, passage to coprime entries and recovery of the original residue constraint. |
| argument | [Torsion orders](#period) | Cover by differences of exponents, degree budget and least period. |
| argument | [Local expansion](#residue) | Laurent residues outside the specified exceptional set. |
| argument | [Residue at one](#example) | Separate effects of the repeated pole and the extra thirteenth roots. |
| argument | [Parameterization](#cosets) | Simultaneous approximation and a common order of expansion on each coset. |
| argument | [Reduction](#values) | Ratio after collecting exponents and dividing out the minimum valuation. |
| argument | [Power map](#collisions) | Count of the occupied points and the discrimination between two regimes. |
| argument | [Total number of orders](#orders) | Use of the degree bound and the polynomial range of primes. |
| argument | [Scope](#limits) | Distinction between the two logarithmic hypotheses. |
| dependency | [C147 v311](Yin_C_G0147_v311.md#vector) | Controlled replacement of exponent generators. |
| dependency | [C147 v311](Yin_C_G0147_v311.md#statement) | Simultaneous height and order comparison. |
| dependency | [C147 v311](Yin_C_G0147_v311.md#gaps) | Minimum of the orders at the retained points. |
| dependency | [C147 v311](Yin_C_G0147_v311.md#comparison) | Relative errors after common division. |
| dependency | [C147 v312](Yin_C_G0147_v312.md#precision) | Excluding extra factors by an individual lower bound. |
| dependency | [C147 v310](Yin_C_G0147_v310.md#rounding) | Sparse integral rows with a common multiplier. |
| dependency | [C147 v293](Yin_C_G0147_v293.md#upper) | Coefficient and integrality conclusions for both entries. |
| dependency | [C345 v250](Yin_C_G0345_v250.md#cuts) | Unit gap estimate. |
| dependency | [C992 v1](Yin_C_G0992_v1.md#circle) | Comparison at the logarithmic derivative. |
| dependency | [C992 v27](Yin_C_G0992_v27.md#grid) | Least period and visible multiplicities. |
| dependency | [C345 v204](Yin_C_G0345_v204.md#orders) | Rational relation within the torsion orbit. |
| dependency | [../audits/literature/ND26/Yin_U005.md](../audits/literature/ND26/Yin_U005.md#nd26-u005-mann) | Attribution and statement in the inspected Evertse paper. |
| dependency | [C904 v10](Yin_C_G0904_v10.md#cosets) | Simultaneous approximation in the generator coordinates. |
| dependency | [C992 v27](Yin_C_G0992_v27.md#period) | Collection on a cyclic coset. |
| dependency | [C992 v27](Yin_C_G0992_v27.md#collisions) | Discriminant bound after powering. |
| dependency | [C992 v27](Yin_C_G0992_v27.md#example) | Quartic example and reduction at thirteen. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Minima and degree preservation. |
| dependency | [C933 v233](Yin_C_G0933_v233.md#statement) | Discriminant deficit. |
| dependency | [C904 v309](Yin_C_G0904_v309.md#statement) | Height of the joint pair. |
| dependency | [C904 v309](Yin_C_G0904_v309.md#shortening) | Existing lower bound on the whole pole class. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [../audits/literature/Hun74/readme.md](../audits/literature/Hun74/readme.md#primitive-products) | Integral contents and primitive divisibility. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic factorization and integrality. |
| dependency | [Mil22](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) | Cyclotomic irreducibility. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Individual degree estimate at the recorded statement scope. |
| dependency | [Bui15](../audits/literature/Bui15/Yin_U001.md#bui15-u001) | Unramified valuation ring and roots of unity. |
| dependency | [The26b Theorem 59.32.3](../literature/pdf/The26b/03QD--20261117.html#03QG) | Henselianity for the complete ring at statement scope. |
| dependency | [The26b Theorem 59.32.4](../literature/pdf/The26b/03QD--20261117.html#03QH) | Coprime lifting at statement scope. |
| support | [C147 v312](Yin_C_G0147_v312.md#statement) | Earlier compression without the specified residue. |
| review | [R3298](../audits/reviews/Yin_R_G3298_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3299](../audits/reviews/Yin_R_G3299_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-compression-at-the-same-prime)
