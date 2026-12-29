---
author: Yin
---

# The cost of a repeated zero when the weights at the primitive poles have few distinct magnitudes

<a id="origin"></a>
## How much symmetry can the residues have?

I developed this comparison on 29 December 2026 UTC for Sheng Yin in [S49](../strategies/Yin_S_G0049.md#poles) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [integer weights on whole orbits](Yin_C_G0963_v1.md#criterion) put strong [arithmetic restrictions at the last poles](Yin_C_G0963_v1.md#resultants).
Here I allow conjugate weights at a single orbit of poles, starting from an integral table.
I first impose a condition only on the moduli, allowing arbitrary phases compatible with the table.
The cost will be measured both by the largest weight and by the geometric mean.
The [two rows with a prescribed sign](Yin_C_G0345_v417.md#statement) give a different finite approximation to the Lehmer infimum.

<a id="statement"></a>
## A test at one prime

Take an odd prime \(p\), put \(\zeta=e^{2\pi i/p}\), and use a nonzero polynomial
\[
 F(X)=\sum_{j=1}^{p-1} c_j X^j,\qquad c_j\in\mathbb Z,\qquad F(1)=0 .
\]
Use the nonzero classes \(a\bmod p\) to form
\[
 b_a=F(\zeta^a),\qquad
 H(Z)=\sum_a b_a\,\frac{Z+\zeta^a}{Z-\zeta^a},\qquad
 B=\max_a |b_a|,\qquad B_0=\Big(\prod_a|b_a|\Big)^{1/(p-1)} .
\]
Let \(r(F)\) count the distinct \(|b_a|\) and put \(s(F)=(p-1)/(2r(F))\).
Write
\[
 k=\lfloor p^{3/4}\rfloor,\qquad S=\left\lfloor p^{1/4}/(\log p)^2\right\rfloor .
\]
The following estimates are uniform as \(p\to\infty\).

* Suppose \(H\) has a zero of order at least \(k\) at some nonzero \(\alpha\) of infinite multiplicative order.
  Let \(P\) be its primitive integer minimal polynomial with positive leading coefficient, \(d=\deg P\), and \(\mu=m(P)>0\) its total logarithmic Mahler measure.
  Then \(s(F)\) is a positive integer and
\[
       \frac{\log B}{k}\ \ge\ \frac{\log B_0}{k}
       \ \ge\ \left(1-O((\log p)^{-2})\right)\min(s(F),S)\,\mu .       \tag{1}
\]
* For a subgroup \(G\le\mathbb F_p^\times\) containing \(-1\), write \(2s=|G|\), and take any character \(\chi:G\to\{1,-1\}\), including the trivial character.
  One may require either the modulus condition or the stronger signed condition
\[
 |b_{ga}|=|b_a|\quad(g\in G),\qquad\qquad
 c_{gj}=\chi(g)c_j\quad(g\in G),                                    \tag{2}
\]
  respectively, with all table indices taken modulo \(p\).
  The former gives \(s(F)\ge s\).
  Under the latter, for nonreciprocal \(P\) the right side of (1) can also be replaced by
  \((1-O((\log p)^{-2}))\,2\min(s,S)\mu\).
* Fix \(1\le s\le S\), an available group and character as above, and an arbitrary \(P\) as in the first assertion, with
\[
 d\le D_{p,s}:=\left\lfloor\min\left(\frac{p^{1/4}}{s\log p},
                                      \frac{p^{1/4}}{(\log p)^5}\right)\right\rfloor .
\]
  Under the signed condition and with that prescribed zero, for either \(B_*=B\) or \(B_*=B_0\),
\[
 \min_F\frac{\log B_*}{ks}
    =\big(1+O(1/\log p)\big)
       \begin{cases}
           \mu &\text{if }P\text{ is reciprocal},\\
           2\mu &\text{otherwise}.
       \end{cases}                                                    \tag{3}
\]
  There is no assumption of integrality or unit norm on the zero.

Let \(\lambda\) be the infimum of all positive total logarithmic measures in the [joint contract](../tasks/Yin_T_G0002_v1.md#contract) and \(\lambda_D\) the minimum in degrees at most \(D\).
For \(1\le s\le S\), minimize \(\log B_* /(ks)\) under either one of (2) and the zero condition, leaving the zero unspecified.
Write \(E_D\) for the minimum with \(d\le D\), and \(E\) for the unrestricted minimum.
For all sufficiently large \(p\),
\[
 \begin{aligned}
   E_D&=(1+O(1/\log p))\lambda_D && (10\le D\le D_{p,s}),\\
 (1-O((\log p)^{-2}))\lambda_{\lfloor(p-1)/k\rfloor}
   &\le E\le(1+O(1/\log p))\lambda_{D_{p,s}} .
 \end{aligned}                                                       \tag{4}
\]
In particular \(E\to\lambda\) uniformly in these choices.
For \(B_*=B\) the finite test can just search \(|c_j|\le 2^{ks}\), including the fallback value \(\log 2\), for the same values in (4) eventually.
No rate for \(\lambda_D\to\lambda\) is asserted.

There are such tables and zeros along a sequence of primes tending to infinity with
\[
                    s(F)\to\infty,\qquad \log B=o(k)                   \tag{5}
\]
if and only if \(\lambda=0\).
Every sequence with these zeros and \(\log B_0=o(k)\) necessarily satisfies
\[
             s(F)\mu=o(1),\qquad
             s(F)=o\big((\log p/\log\log p)^3\big).                    \tag{6}
\]
Thus even when the weights have many coincident moduli, one still needs \(\log r(F)/\log p\to1\) at small cost.

<a id="table"></a>
## The rational function and the stabilizer

The polynomial \(\Phi_p(X)=1+\cdots+X^{p-1}\) is irreducible by [Eisenstein's criterion](../audits/literature/Hun74/readme.md#eisenstein) after replacing \(X\) by \(1+X\).
The zero constant coefficient excludes a nonzero multiple of \(\Phi_p\) of the permitted degree.
Thus all weights are nonzero and \(B\ge B_0\ge1\) by the nonzero integral norm.
Their sum is \(-F(1)=0\), and summing the geometric series after multiplication by \(Z^p-1\) gives
\[
                       H(Z)=\frac{2pF(Z)}{Z^p-1}.                     \tag{7}
\]
Indeed in \(2\zeta^a(Z^p-1)/(Z-\zeta^a)\) the coefficient of \(Z^j\) is \(2\zeta^{-aj}\) for \(0\le j<p\).
The absent term \(a=0\) has weight zero.
This Fourier inversion also gives \(|c_j|\le B\).
By separability and [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products), the zero condition is exactly \(P^k\mid F\) in \(\mathbb Z[X]\), implying \(d\le(p-1)/k\).

The numbers \(|b_a|^2\) are the conjugates of \(F(\zeta)F(\zeta^{-1})\) under \(\zeta\mapsto\zeta^a\).
The stabilizer \(G_F\) contains \(-1\) and has size \(2s(F)\), by counting its cosets.
In (2) the signed condition gives \(b_{ga}=\chi(g)b_a\) by reindexing.
Either condition gives \(G\subseteq G_F\).

<a id="index"></a>
## Charging several divisibilities to one norm

Work in \(A=\mathbb Z[\zeta]\) and write \(\ell(I)=\log[A:I]\) for a nonzero ideal.
For \(x\ne0\) in \(A\), \(\ell((x))=\log|N(x)|\) by the determinant of multiplication on the integral power basis of this order, with \(N\) the field norm.
For nonzero \(x_1,\ldots,x_h,c\) in \(A\) and a positive integer \(l\) such that \(x_i^l\mid c\) for every \(i\), we have
\[
  \log|N(c)|\ge l\left(\sum_i\log|N(x_i)|
                        -\sum_{i<j}\ell((x_i,x_j))\right).            \tag{8}
\]

Here are the index details without an assumption about the full ring of integers.
Put \(M=|N(c)|\), so \((M)\subseteq(c)\) by the adjugate.
If \(M=1\) every \(x_i\) is a unit.
Otherwise work modulo \(M^2\).
For a rational prime \(q\ne p\), reduction of \(\Phi_p\) modulo \(q\) is squarefree as a divisor of \(X^p-1\).
Thus \((q)\) is a product of pairwise comaximal maximal ideals \(\mathfrak q\), by taking the kernels of the projections to the distinct field factors.
For \(q=p\) the quotient by \(t=1-\zeta\) is \(\mathbb F_p\) and \((p)=(t)^{p-1}\).
Indeed \(\prod_{a=1}^{p-1}(1-\zeta^a)=p\), and every factor divided by \(t\) is a unit by the geometric series with the inverse exponent modulo \(p\).

By the Chinese remainder identity, \(A/(M^2)\) is the product of the rings \(A/\mathfrak q^{2a}\), with \(\mathfrak q^a\) running over the prime powers just obtained in \((M)\).
In each component the maximal ideal is generated by \(\pi=q\) if \(q\ne p\), since all other prime factors of \((q)\) become units as ideals, and by \(\pi=t\) if \(q=p\).
Every element outside that ideal is a unit, by lifting an inverse from the residue field and summing a finite geometric series.
Every element is therefore a unit times a power of \(\pi\), counting zero as exponent \(2a\).
Each successive quotient between powers up to exponent \(2a\) has size at most \(|A/\mathfrak q|\), being generated by one element over the residue field.
All these sizes are exact, since multiplying the bounds gives \(M^{2(p-1)}\), the actual order of \(A/(M^2)\).

In this component \(M\) has exponent \(a\), so \(c\) has exponent at most \(a\).
If \(x_i\) has exponent \(v_i\), the exponent of \(c\) is at least \(l\max_i v_i\), with no truncation possible.
This maximum before multiplying by \(l\) is at least \(\sum_i v_i-\sum_{i<j}\min(v_i,v_j)\), by pairing one largest term with all others.
The pair ideal has exponent \(\min(v_i,v_j)\).
Every ideal whose index is used contains \((M^2)\).
Multiplying the exponent inequalities by \(\log|A/\mathfrak q|\) and adding proves (8).

<a id="collision"></a>
## Distinct powers at one pole

Set \(x_a=P(\zeta^a)\).
For \(a\ne b\) allow \(b=-a\) only if \(P\) is nonreciprocal.
I claim
\[
                  \ell((x_a,x_b))\le d^2\log 2+2d\sqrt p\,\mu .       \tag{9}
\]
Choose nonzero coprime signed integers \(u,v\) with \(|u|,|v|\le\sqrt p\) and \(bu=av\bmod p\).
Indeed there are more than \(p\) lattice points \((i,j)\in[0,\lfloor\sqrt p\rfloor]^2\), with only \(p\) possibilities for \(bi-aj\bmod p\).
Subtract a colliding pair and divide by the greatest common divisor, which is invertible modulo \(p\).
Neither coordinate can be zero.
Writing \(\tau=\zeta^{a/u}\) with division in the residue field gives \(\zeta^a=\tau^u,\ \zeta^b=\tau^v\).

For a negative exponent replace \(P\) by its reversal \(X^d P(1/X)\), which preserves the measure and primitivity.
This gives \(f=P_1(X^{|u|}),\, g=P_2(X^{|v|})\), whose values at \(\tau\) generate the same two ideals as before, respectively.
They have no common root.
In fact the [absolute height and power rule](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) would give \(|u|=|v|\) since both powers of that root have height \(\mu/d>0\).
The remaining possibility \(b=-a\) uses the polynomial and its reversal, which are relatively prime by irreducibility and nonreciprocity.

For clarity, let \(m=\deg f,\ n=\deg g\).
The integral coefficient map
\[
     (J,K)\longmapsto Jf+Kg,\qquad
      \deg J<n,\quad \deg K<m,\quad \deg(Jf+Kg)<m+n
\]
has determinant of absolute value
\[
   \Delta=|\operatorname{lc} f|^n \prod_{f(\gamma)=0}|g(\gamma)|.
\]
To see this, use \(1,\ldots,X^{m-1},f,\ldots,X^{n-1}f\) as output basis over \(\mathbb C\), with change of determinant of absolute value \(|\operatorname{lc} f|^n\).
The remaining block is multiplication by \(g\) modulo \(f\), diagonal on evaluation at its distinct roots.
Evaluation at \(\tau\) induces a surjection from the cokernel onto \(A/(x_a,x_b)\).
Indeed modulo any rational prime \(q\) the target becomes the polynomial quotient by the greatest common divisor of \(\Phi_p,f,g\) over \(\mathbb F_q\), of degree at most \(m\) by primitivity.
Thus the first \(m+n\) powers suffice modulo \(q\).
A nonzero finite additive cokernel of the evaluation map would have a nonzero quotient modulo some prime, a contradiction.

Consequently \(\ell((x_a,x_b))\le\log\Delta\).
Put \(U=|u|,\ V=|v|\).
As \((U,V)=1\), the \(V\)-th powers of the \(U\) roots of \(X^U=\alpha_i\) are exactly the roots of \(X^U=\alpha_i^V\).
Writing \(\alpha_i,\beta_j\) for the respective roots of \(P_1,P_2\) gives
\[
 \Delta=|\operatorname{lc} P_1|^{dV}|\operatorname{lc} P_2|^{dU}
             \prod_{i,j}|\alpha_i^V-\beta_j^U| .
\]
Each difference is at most \(2\max(1,|\alpha_i|)^V\max(1,|\beta_j|)^U\), proving (9).

<a id="lower"></a>
## Loss from the repeated absolute values

Each \(x_a\) has the same logarithmic norm \(J\).
For the roots \(\gamma_i\) of \(P\),
\[
 \begin{aligned}
 J&=(p-1)\log \operatorname{lc}P+
          \sum_i\log\left|\frac{1-\gamma_i^p}{1-\gamma_i}\right|\\
  &\ge (p-1)\mu-C(1+\mu)d^3\log(2d)\log(2p) .                         \tag{10}
 \end{aligned}
\]
In each numerator extract the factor of modulus \(\max(1,|\gamma_i|)^p\).
Apply the [distance estimate](../audits/literature/Wus02/Yin_U001.md#unit-circle) from the [Baker–Wüstholz bound](../audits/literature/Wus02/Yin_U001.md#logarithmic-form) to \(\gamma_i\) or its inverse of modulus at most one, of degree \(d\) and absolute height \(\mu/d\).
No such power equals one.
This costs \(O((1+\mu)d^2\log(2d)\log(2p))\) per root, while the denominator is at most \(2\max(1,|\gamma_i|)\).

If \(P\) is reciprocal, take \(h=\min(s(F),S)\) representatives from distinct pairs \(\{a,-a\}\) in \(G_F\).
The common value \(c=F(\zeta)F(\zeta^{-1})=F(\zeta^a)F(\zeta^{-a})\) is divisible by \(x_a^{2k}\) since \(P(\zeta^{-a})\) and \(x_a\) are associates.
If \(P\) is nonreciprocal take both members of these pairs, with exponent \(k\) for each.
In both cases (8)–(10) and \(\log|N(c)|=2(p-1)\log B_0\) give
\[
 \frac{\log B_0}{kh}\ge \mu-
 O\left(\frac{(1+\mu)d^3\log(2d)\log(2p)+h(d^2+d\sqrt p\,\mu)}p\right).
\]
Here \(d=O(p^{1/4})\), \(h\le S\), and \(1/\mu=O((\log p)^3)\) by [Voutier's Corollary 2](../audits/literature/Vou96/Yin_U001.md#height) for \(d\ge2\) and \(\mu\ge\log 2\) for \(d=1\).
The relative error is \(O((\log p)^{-2})\).
This proves (1).
Under signed symmetry, \(F(\zeta)\) itself is divisible by each \(x_a^k\) for \(a\in G\).
For nonreciprocal \(P\) use \(2\min(s,S)\) distinct indices in \(G\) in (8) with this single value instead of the product.
This proves the stronger bound.

<a id="upper"></a>
## Constructing a table with a prescribed character

Let \(\rho=1\) for reciprocal \(P\) and \(\rho=2\) otherwise.
Use \(P\) in the former case and \(P(X)X^d P(1/X)\) up to sign in the latter.
The resulting primitive reciprocal polynomial with positive leading coefficient has the form
\[
           X^e R(X+X^{-1}),\qquad 2e=\rho d,\qquad
           R\in\mathbb Z[t],\qquad A_0=\operatorname{lc}R>0.
\]
Indeed \(P\) has no roots at \(0,\pm1\), and the roots of this polynomial are distinct and in inverse pairs.
Pairing the coefficients after division by \(X^e\) uses the integral polynomials \(S_i(t)=X^i+X^{-i}\) in \(t=X+X^{-1}\), by the recurrence \(S_{i+1}=tS_i-S_{i-1}\).
All the traces are conjugate since each pair contains a root of \(P\).
Thus \(R\) is irreducible over \(\mathbb Q\).
Write its roots as \(t_i=\alpha_i+\alpha_i^{-1}\), choosing \(|\alpha_i|\ge1\).
Then
\[
                  \log A_0+\sum_{i=1}^{e}\log|\alpha_i|=\rho\mu .       \tag{11}
\]

Put \(w=(p-1)/(2s)\), \(L=(p-1)/2\) and \(\varepsilon=\chi(-1)\).
Assign independently an integer from \([0,T]\) to a representative of each of the \(w\) cosets of \(G\).
Extend using the character in (2), reserving \(F(1)=0\) for the final difference.
For each temporary table write
\[
                   F(X)=X^L(1+\varepsilon X)U_F(t).
\]
In fact the pair \(X^j+\varepsilon X^{p-j}\), \(1\le j\le L\), yields after division
\[
                \frac{X^{-m}+\varepsilon X^{m+1}}{1+\varepsilon X}
                     =\sum_{b=-m}^m(-\varepsilon)^{m-b}X^b,
                   \qquad m=L-j .
\]
This is symmetric and \(U_F\in\mathbb Z[t]\) has degree at most \(L\).

Count the possible divided derivatives of orders \(0\le j<k\) at the \(t_i\), as in the [integral construction in C345 v362](Yin_C_G0345_v362.md#jets), now retaining the leading coefficient.
For an absolute \(C\),
\[
             \left|\frac{U_F^{(j)}(t_i)}{j!}\right|
                         \le C T p^{2j+4}|\alpha_i|^L .                 \tag{12}
\]
Indeed \(\sum_{b\ge0}S_b(t)Y^b=(2-tY)/(1-tY+Y^2)\).
For \(j\ge1\) its coefficient of \((t-t_i)^j\) is
\[
     \frac{Y^j(1-Y^2)}
          {((1-\alpha_iY)(1-\alpha_i^{-1}Y))^{j+1}} .
\]
Expanding \(2j+2\) geometric series bounds the coefficient at \(Y^b\) by \(2(b+1)^{2j+2}|\alpha_i|^b\).
For \(j=0\) use the definition directly.
Summing at most \(p^2\) terms, with a constant allowed for the middle monomial, gives (12).

For each \(j\) use one real coordinate for a real root and both real coordinates for one member of each conjugate pair.
Divide their ranges into intervals of length at most \(A_0^{-L/e}/3\).
If two vectors occupy the same cell, let \(V\) be the difference of the corresponding divided derivative polynomials.
It is integral of degree at most \(L\).
If its values do not all vanish, irreducibility gives no common root with \(R\), so
\[
                1\le A_0^{\deg V}\prod_i |V(t_i)|<1 ,
\]
using the integral determinant as in (9), or the direct power for a constant.
Thus equal cells force exact equality.
The logarithm of the number of cells needed for this derivative is at most
\[
       e\log T+C_1 e(j+1)\log(2p)+L\rho\mu
\]
by (11) and (12), counting a complex pair twice.
Include the integer \(F(1)\), which has at most \(2pT+1\) possibilities.
The full count has logarithm at most
\[
          (ek+1)\log T+C_2 e k^2\log(2p)+kL\rho\mu .
\]

For \(d\le D_{p,s}\) one has \(w\ge2(ek+1)\) for all sufficiently large \(p\), uniformly.
Take
\[
       T=1+\left\lfloor
             \exp\left(\frac{kL\rho\mu+C_2 e k^2\log(2p)}{w-ek-1}\right)
                 \right\rfloor .
\]
The number \((T+1)^w\) of inputs strictly exceeds this bound on the number of outputs.
Their collision gives a nonzero difference table with the required zero sum and with \(U_F\) divisible by \(R^k\) over \(\mathbb Q\).
Hence \(P^k\mid F\) by the displayed trace identity and primitivity.
This table has \(B_0\le B\le pT\), so
\[
 \frac{\log B}{ks}
   \le \frac{(p-1)\rho\mu}{p-1-2s(ek+1)}
      +O\left(\frac{e k\log(2p)}p+\frac{\log(2p)}{ks}\right).          \tag{13}
\]
The two restrictions in \(D_{p,s}\) control \(s e k/p\) and \(e k(\log p)^4/p\), respectively, by \(O(1/\log p)\).
The earlier bound on \(1/\mu\) now gives the relative error in (3).
The minima exist since the coefficient bound makes sublevel sets finite for \(B\), and \(B_0^{p-1}\) takes positive integer values.

<a id="limit"></a>
## The infimum and the number of magnitudes

By the [bounded degree comparison](Yin_C_G0345_v417.md#comparison), for \(D\ge10\) the minimum \(\lambda_D<\log(6/5)\) is attained at a monic reciprocal irreducible polynomial.
Apply (13) to such a polynomial, with \(D\) or \(D_{p,s}\) as appropriate.
The resulting upper bounds are strictly below \(\log 2\) eventually, including when only the modulus is constrained.
The lower bounds follow from (1), the inclusion of \(G\) in the stabilizer and \(d\le(p-1)/k\).
This proves (4), including the finite restriction for \(B\) by Fourier inversion.
The conditions are finite algebraic tests.
For instance one can factor \(F\) over \(\mathbb Q\), check multiplicities and exclude zero and roots of unity by the positive total measure of each primitive irreducible factor with nonzero constant term.
Both degree cutoffs tend to infinity uniformly, giving the limit.

If \(\log B_0=o(k)\), (1) forces \(\min(s(F),S)\mu\to0\).
The theorem and corollary of [Voutier](../audits/literature/Vou96/Yin_U001.md#height) give \(1/\mu=O((\log p/\log\log p)^3)\) in our degree range, using the eventual decrease of \(\log\log d/\log d\) and the separate bound at degree one.
This proves (6) and shows that (5) implies \(\lambda=0\).
Conversely, if \(\lambda=0\), take \(s\) through positive powers of two tending to infinity.
For fixed such \(s\), arbitrarily large odd primes have a subgroup of order \(2s\) containing \(-1\).
Indeed take any prime divisor of \((N!)^s+1\) for \(N\ge2\).
It exceeds \(N\), and \(N!\) has order \(2s\) modulo that prime.
By (4) take such a prime larger than the preceding one with \(S\ge s\) and \(E<1/s^2\) for \(B\) and the trivial character.
The minimizing table has \(s(F)\ge s\) and \(\log B/k<1/s\).
This proves (5) under the assumed vanishing of the infimum.
The construction gives no independent proof of that assumption.

## Assessment history

### Decision symmetric-cost

| Field | Value |
| --- | --- |
| date | 2026-12-29T00:37 |
| status | proved |
| reason | I accept (1) through (6) after R2534. The index estimate retains the full exponent on the individual norms while the pair losses are uniform in the chosen subgroup. The trace construction pays the missing leading coefficient in the size of the cells. This gives the same limiting infimum even for the geometric mean and does not determine its positivity. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Question](#origin) | Symmetry of an integral table on a single orbit of primitive poles. |
| statement | [Cost and infimum](#statement) | Both costs in (1) through (6), the extra nonreciprocal factor for signed symmetry and all choices of group and character in the stated ranges. |
| argument | [Fourier inversion](#table) | Pole identity, integral divisibility and stabilizer. |
| argument | [Indices](#index) | Several principal ideal divisibilities, including the prime of the conductor. |
| argument | [Pair losses](#collision) | The short exponent pair, integral quotient and resultant bound for all primitive inputs. |
| argument | [Lower estimates](#lower) | Primitive norm, squared absolute values and the separate signed estimate. |
| argument | [Upper estimates](#upper) | Character extension, trace derivatives, cell widths for nonmonic inputs and the uniform degree ranges. |
| argument | [Limit](#limit) | Minima, the finite test, necessity and the diagonal sequence of primes. |
| support | [Whole orbits](Yin_C_G0963_v1.md#criterion) | Comparison with the earlier zero criterion. |
| support | [Last poles](Yin_C_G0963_v1.md#resultants) | The earlier restriction at a maximal index. |
| support | [Two rows](Yin_C_G0345_v417.md#statement) | Comparison with the previous finite approximation. |
| support | [Divided derivatives](Yin_C_G0345_v362.md#jets) | Precedent for the counting method, whose full version needed here is proved above. |
| dependency | [Eisenstein](../audits/literature/Hun74/readme.md#eisenstein) | Irreducibility of the prime cyclotomic polynomial after translation. |
| dependency | [Gauss](../audits/literature/Hun74/readme.md#primitive-products) | Integral factors and primitive products. |
| dependency | [Absolute height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Power scaling, measurement of a primitive factor and zero height. |
| dependency | [Baker and Wüstholz](../audits/literature/Wus02/Yin_U001.md#logarithmic-form) | The theorem with the field degree in both modified heights. |
| dependency | [Distance](../audits/literature/Wus02/Yin_U001.md#unit-circle) | Individual bounds for conjugates or their inverses in the closed disk. |
| dependency | [Voutier](../audits/literature/Vou96/Yin_U001.md#height) | Uniform lower estimates in degrees at least two. |
| dependency | [Minimum](Yin_C_G0345_v417.md#comparison) | A reciprocal minimizing factor through each degree cutoff at least ten. |
| review | [R2534](../audits/reviews/Yin_R_G2534_v1.md#finding) | Isolated independent review of the full estimates, minima and limits at the specified source scopes. |

## Current assessment

[Selected decision](#decision-symmetric-cost)
