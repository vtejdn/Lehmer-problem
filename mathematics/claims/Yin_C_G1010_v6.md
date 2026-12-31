---
author: Yin
---

# Separation by integer-valued polynomials in many trace coefficients

<a id="origin"></a>
## The cost of nonvanishing

I developed this argument on 31 December 2026 UTC as Sheng Yin's strategy delegate and then as the proof developer under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [question in S74](../strategies/Yin_S_G0074.md#rate) asks how much ordinary degree is needed for one small integer-valued polynomial to be nonzero on every integral input above a prescribed positive threshold.
[C1010 v2, (2)–(3)](Yin_C_G1010_v2.md#statement) gives a rate arbitrarily close to that threshold with an exponential degree bound in the number of trace coefficients.
Its [scalar construction](Yin_C_G1010_v2.md#powers) has a corresponding degree obstruction when the outer polynomial takes integer values on all integers.
For thresholds at most one we obtain a fixed positive multiple of the threshold by testing many coefficients together.
We use the definitions, powering calculation, binomial basis and strict upper bound of that version within the scope of [R3034](../audits/reviews/Yin_R_G3034_v1.md#finding).

The construction uses a large space of small integer-valued polynomials on monic polynomials of an auxiliary degree.
To keep at least one evaluation nonzero we vary two polynomial multiples, one of a powered input and one of a linear combination of its derivatives.
A bound for the sizes of their images under linear projections gives enough independent evaluation conditions.
The order of differentiation controls how much of a repeated factor can enter this bound.

<a id="statement"></a>
## Uniform separation with a bound on the ordinary degree

**Definition.**
For an integer \(g\ge1\) and \(c=(c_1,\ldots,c_g)\in\mathbb R^g\) use the [trace coordinates of C1010 v2](Yin_C_G1010_v2.md#statement)
\[
 d=2g,\qquad F_c(x)=x^g+\sum_{i=1}^g c_i x^{g-i},\qquad
 P_c(z)=z^g F_c(z+z^{-1}).
\]
Write \(K_g\) for the real coefficient vectors with every root of \(F_c\) in \([-2,2]\), and set
\[
 \mathcal I_g=\{H\in\mathbb Q[c_1,\ldots,c_g]\mid H(\mathbb Z^g)\subseteq\mathbb Z\},
 \qquad \|H\|_{K_g}=\sup_{c\in K_g}|H(c)|.
\]
All logarithms are natural.
For a nonzero polynomial \(P=a\prod_i(z-\alpha_i)\) we take total logarithmic Mahler measure
\[
 m(P)=\int_{|z|=1}\log|P(z)|\,d\nu(z)
      =\log|a|+\sum_i\log\max(1,|\alpha_i|),
\]
where \(\nu\) is Haar probability and the list includes multiplicities.
The integral normalization is from [Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
The [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows by removing the monomial at zero and using the centered formula in [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including integrability at boundary zeros.
For complex factorization we use [Sha23, May 2023 notes, Theorem 6.33 and Corollary 6.34, p. 54](../audits/literature/Sha23/readme.md#polynomials).
For a monic polynomial \(P\) and an integer \(J\ge1\) put
\[
 \mu_J(P)=\sum_{\alpha\ {\rm distinct}}
       \min(J,\operatorname{mult}_P(\alpha))\log\max(1,|\alpha|).
\]
Thus \(\mu_J\) counts each root at most \(J\) times.

**Separation.**
There are absolute constants \(\eta>0\) and \(C>0\) with the following property.
For every integer \(g\ge1\), every integer \(1\le J\le d\) and every \(0<\sigma\le1\), there is one \(H\in\mathcal I_g\) of ordinary total degree \(\ell\) in \(c\) such that
\[
 \begin{gathered}
  1\le\ell\le \sigma^{-1}\exp(CJ\log d),\qquad
  \|H\|_{K_g}\le e^{-\eta\sigma\ell},\\
  H(c)\ge1\qquad
       (c\in\mathbb Z^g,\ \mu_J(P_c)\ge\sigma).
 \end{gathered}                                                        \tag{1}
\]
In particular \(J=1\) gives a polynomial degree bound at fixed threshold whenever counting each distinct root once supplies the threshold.
Arbitrary multiplicities of cyclotomic factors are allowed, with \(d\) always the full degree.

**All inputs.**
For every \(\tau>0\) set \(\sigma=\min(1,\tau)\).
For each integer \(g\ge1\) there is one \(H\in\mathcal I_g\) of ordinary degree \(\ell\) with \(\|H\|_{K_g}\le e^{-\eta\sigma\ell}\) and
\[
 \begin{gathered}
 1\le\ell\le \sigma^{-1}\exp\!\left(C'(1+\sigma\log^3(3d))\log d\right),\\
 H(c)\ge1\qquad(c\in\mathbb Z^g,\ m(P_c)\ge\tau)
 \end{gathered}                                                        \tag{2}
\]
for an absolute \(C'>0\).
In particular \(\ell\le\exp(O_\tau((\log(2g))^4))\) for fixed \(\tau\).
The proof allows different factors to acquire common roots after powering.
For the [substitutions (13)](#derivatives), the [projection bound (18)](#fibres) holds for every complex linear quotient of the indicated rank once (12) holds.
For fixed \(J,\tau\), repetitions of hypothetical shrinking strict records reaching total measure at least \(\tau\) instead give the [upper bound (26)](#repetitions) for the number of evaluation points with \(\sigma=\min(1,\tau)\).
The [lower bound (27)](#limits) concerns the cost on \(K_g\) of letting \(J\) grow in (13).
The polynomial degree question for all inputs remains open here.

<a id="parameters"></a>
## Choice of the auxiliary degree

Take a sufficiently large absolute integer \(D_0\) and put
\[
 \begin{gathered}
 D=\max(d,D_0),\qquad G=D^5,\qquad h=G-d,\qquad N=2h,\\
 L=D^{2000J},\qquad M=\lfloor L^{4/5}\rfloor,\qquad
 s=\lfloor0.96L\rfloor,\qquad \epsilon=L^{-0.90L},\\
 m_0=D^3,\qquad w=m_0+d .
 \end{gathered}                                                        \tag{3}
\]
Here \(G\) is the degree of the auxiliary monic polynomial, \(L\) bounds the degree of a polynomial in its coefficients and \(w\) bounds the degrees of the two multipliers in (20).
All requirements of sufficiently large \(D\) in the proof of (1) and (2) are absolute and uniform for \(2\le d\le D\), \(1\le J\le d\) and \(0<\sigma\le1\).
In particular
\[
   2000\log D\le\log L\le2000D\log D,\qquad
   w\log(L+G)=o(G),\qquad G^2/L=o(1)
\]
as \(D\) increases.
The choice of \(D_0\) in (3) will also cover small \(g\).

<a id="space"></a>
## The dimension of a space of small polynomials

Write \(Y(z)=z^G+\sum_{i=1}^G y_i z^{G-i}=\prod_{i=1}^G(z-\beta_i)\), and write \(Q(Y)\) for \(Q(y_1,\ldots,y_G)\).
Let \(\mathcal D_u=\binom{u+G}{G}\) be the dimension in total degree at most \(u\).
Use the symmetric monomial sums \(M_\lambda\), each the sum of the distinct monomials obtained by permuting a weakly decreasing list \(\lambda\) of \(G\) nonnegative exponents with \(\lambda_1\le L\), applied to the roots \(\beta_i\).
For a multi-index \(a\in\mathbb Z_{\ge0}^G\) with \(|a|=\sum_i a_i\le L\), let
\[
                 \lambda_i(a)=\sum_{j\ge i}a_j,\qquad a!=\prod_i a_i!.
\]
Order the lists by decreasing lexicographic order.
Since \(y_j=(-1)^j e_j(\beta_1,\ldots,\beta_G)\), the largest root monomial of \(y^a\) has exponent list \(\lambda(a)\) and coefficient \((-1)^{\sum j a_j}\).
Successive differences recover \(a\), taking \(\lambda_{G+1}=0\).
Thus the expansion of the \(y^a\) in the \(M_\lambda\) is triangular with integral entries and diagonal signs.
This is the leading term argument of [C1010 v2](Yin_C_G1010_v2.md#roots) before inverse pairing, with the symmetric polynomial comparison in [Mil22, Kea Books, Theorem 5.36, pp. 99–101](../audits/literature/Mil22/readme.md#symmetric).

By [C1010 v2, the binomial basis and (9)](Yin_C_G1010_v2.md#binomial), the polynomials \(\prod_i\binom{y_i}{a_i}\) give an integral basis for the integer-valued lattice in this space.
Each term of lower degree in one such product has exponents componentwise at most \(a\) with a strict decrease in some coordinate, so its largest list is strictly smaller.
The lattice in orbit coordinates is therefore triangular with absolute diagonal entries \(1/a!\).

Let \(W\) be the complex span of the lattice vectors with every orbit coefficient of modulus at most \(\epsilon\).
We claim
\[
                        \operatorname{codim} W\le100\mathcal D_s.               \tag{4}
\]
For a lattice of covolume \(v\) in its Euclidean span, the average number of its points in a translate of a bounded measurable set of volume \(u\) is \(u/v\).
Indeed integrate the sum of the translated indicators over a fundamental parallelepiped with probability measure and use its lattice tiling.
We use this calculation as in [C1010 v2](Yin_C_G1010_v2.md#binomial) and [Fuk19, Spring 2019, §1.3, Theorems 1.3.1–1.3.2, pp. 10–11](../audits/literature/Fuk19/readme.md#edition).
In particular a translate of the cube of side \(\epsilon\) contains at least \(\prod_a(\epsilon a!)\) lattice points.
Every difference of two of them belongs to \(W\).

Take the coordinate indices \(I\) at which restriction to the successive initial coordinates increases the dimension of the image of \(W\).
There are \(\dim W\) such indices.
In the translated cube each coordinate outside \(I\) is determined among those lattice points by the preceding coordinates, by applying this rank condition to differences.
For a fixed prefix, differences at the next coordinate indexed by \(a\) are integer multiples of \(1/a!\), since the preceding triangular lattice coefficients in the difference must vanish.
The available interval still has length \(\epsilon\).
Putting \(x_a=\epsilon a!\) gives
\[
               \prod_a x_a\le\prod_{a\in I}(1+x_a),\qquad
               \sum_{a\notin I}\log(1+x_a)
                   \le\sum_a\log(1+1/x_a).                            \tag{5}
\]
For \(|a|>s\), the integral bound \(\log(k!)\ge k\log k-k\) and convexity with \(0\log0=0\) give
\[
 \log(a!)\ge |a|\log\frac{|a|}{eG}
       \ge0.96L\log\frac{0.96L}{eG}\ge0.95L\log L.
\]
Write \(Z=L\log L\).
Each missing coordinate of this size contributes at least \(0.05Z\) on the left of (5).
The right side is at most \(\mathcal D_s(\log2+0.90Z)+\mathcal D_L e^{-0.05Z}\), since \(a!\ge1\).
Here \(\mathcal D_L\le(L+1)^G\) and \(\log \mathcal D_L=o(Z)\).
Adding at most \(\mathcal D_s\) missing low coordinates proves (4).

Fix a basis \(\mathcal Q\) of \(W\) from these small lattice vectors.
For every complex monic \(Y\) of degree \(G\) and every \(Q\in\mathcal Q\),
\[
                 |Q(Y)|\le \mathcal D_L G!\,\epsilon\, e^{L m(Y)}.             \tag{6}
\]
Each orbit has at most \(G!\) terms and each individual root exponent lies between zero and \(L\).

<a id="primes"></a>
## A short list of exponents for every threshold

Put \(X=100\log L/\sigma\).
Fix a set \(\mathcal P\) of primes depending only on \(d,J,\sigma\) with
\[
       X<p\le8X\quad(p\in\mathcal P),\qquad
       \sum_{p\in\mathcal P}\log(p-1)>4\log d,\qquad
       |\mathcal P|\le 1+\lceil4\log d\rceil.                         \tag{7}
\]
We give the elementary estimates ensuring this choice.
Use \(\vartheta(x)=\sum_{p\le x}\log p\) and \(\psi(x)=\sum_{p^a\le x,\ a\ge1}\log p\), with the conventions of [Dus10, arXiv v1, pp. 1 and 4](../audits/literature/Dus10/readme.md#prime-powers).
In \(\log\binom{2n}{n}\) each \(p^a\le2n\) contributes \(\log p\) times \(\lfloor2n/p^a\rfloor-2\lfloor n/p^a\rfloor\) by counting the multiples in each factorial.
This multiplier is zero or one and equals one for \(n<p^a\le2n\).
Thus
\[
 \psi(2n)-\psi(n)\le\log\binom{2n}{n}\le2n\log2,\qquad
 \psi(2n)\ge\log\binom{2n}{n}\ge 2n\log2-\log(2n+1)
\]
by the largest binomial coefficient.
Summing at dyadic endpoints gives \(\psi(x)\le4x\log2\) for \(x\ge1\).
Grouping powers of exponent at least two by their base gives \(\psi(x)-\vartheta(x)\le\sqrt x\log x\).
Taking \(n=\lfloor x/2\rfloor\) in the lower bound now gives \(\vartheta(8X)-\vartheta(X)\ge (4\log2-o(1))X\).
Since \(\log(p-1)\ge\tfrac12\log p\) for these primes, the interval supplies more than \(4\log d\) in (7).
Keep primes only through the first strict crossing of that value in increasing order.
Each term exceeds one, proving the cardinality bound even when \(d\) is fixed and \(X\) is arbitrarily large.

<a id="collisions"></a>
## Controlling coincidences of powers with multiplicities

For the powered list let \(E_p=P_c^{[p]}=\prod_{P_c(\alpha)=0}(z-\alpha^p)\), counting all multiplicities.
By [C1010 v2, powered coefficients](Yin_C_G1010_v2.md#powers), these coefficients belong to \(\mathbb Z[c_1,\ldots,c_g]\) and have ordinary degree at most \(p\).
We prove that for every integral \(c\) with \(\mu_J(P_c)\ge\sigma\), some \(p\in\mathcal P\) satisfies
\[
                          \mu_J(E_p)\ge p\sigma/2.                    \tag{8}
\]

For each \(1\le j\le J\) let \(A_j\) consist of the distinct roots of \(P_c\) of multiplicity at least \(j\).
These sets are stable under the automorphisms of the splitting field over \(\mathbb Q\).
Write \(\omega(\alpha)=\log\max(1,|\alpha|)\).
In a nonempty layer \(A=A_j\) put \(r_p(\alpha)=|\{\beta\in A\mid\beta^p=\alpha^p\}|\).
Every root is nonzero.
For each \(p\in\mathcal P\) with \(r_p(\alpha)>1\), choose a different root \(\beta_p\) in this fibre.
Then \(\beta_p/\alpha\) has order \(p\).
The product of these ratios has order \(\prod_{r_p(\alpha)>1}p\) by coprimality.
It has exactly \(\prod_{r_p(\alpha)>1}(p-1)\) conjugates in the splitting field by [Mil22, Lemma 5.9 and Theorem 5.10, pp. 83–84](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) and the [finite Galois orbit description, Theorem 3.10 and Remark 3.14, pp. 44–46](../audits/literature/Mil22/readme.md#finite-splitting-field).
We use these results at the inspected statement scope for a splitting field in characteristic zero and a primitive root of unity it contains, including the empty product of order one.
There are at most \(d\) choices for the image of \(\alpha\), and for each image at most \(r_p(\alpha)-1\) choices for the image of each \(\beta_p\) because the automorphism preserves the fibre sizes.
Thus \(\prod_{r_p(\alpha)>1}(p-1)\le d\prod_{r_p(\alpha)>1}(r_p(\alpha)-1)\), with both products over \(\mathcal P\).
Taking logarithms yields
\[
       \sum_{p\in\mathcal P,\ r_p(\alpha)>1}\log(p-1)
               \le\log d+\sum_{p\in\mathcal P}\log r_p(\alpha).       \tag{9}
\]

To average the last sum, partition \(A\) by equality of the powers with exponent \(\prod_{p\in\mathcal P}p\).
Within each class \(B_0\) the weights \(\omega\) are equal.
Dividing by a fixed member identifies \(B_0\) with a subset of a product of the groups of \(p\)-th roots of unity for \(p\in\mathcal P\).
Indeed multiplication identifies this product with the roots of unity of order dividing \(\prod p\) by injectivity and equal cardinalities.
A \(p\)-fibre in the class consists of the choices of just the \(p\)-coordinate with all other coordinates fixed.

Order the coordinates and let \(n_i(x)\) count the points of \(B_0\) agreeing with \(x\) through coordinate \(i\), with \(n_0=|B_0|\).
Within one prefix of length \(i-1\) and size \(n\), let \(n_a\) count the occurrences of the next digit \(a\).
For a fixed suffix after that digit let \(T\) be the set of possible digits with this prefix and suffix.
Its contribution to the sum of \(r_p(x)n_i(x)/n\) over the prefix is \(|T|\sum_{a\in T}n_a/n\le |T|\), where \(p\) indexes coordinate \(i\).
The sum of these bounds over suffixes is \(n\).
Applying \(\log u\le u-1\) to \(u=r_p(x)n_i(x)/n\) and summing over prefixes gives
\[
         \sum_{x\in B_0}\log r_p(x)
               \le\sum_{x\in B_0}\log\frac{n_{i-1}(x)}{n_i(x)} .
\]
Summing over coordinates telescopes to \(|B_0|\log |B_0|\) on the right, since the last count is one.
Multiplying (9) by \(\omega(\alpha)\) and summing over the classes and layers therefore gives
\[
 \sum_{p\in\mathcal P}\log(p-1)
       \sum_{j=1}^J\sum_{\substack{\alpha\in A_j\\r_{p,j}(\alpha)>1}}
             \omega(\alpha)
       \le 2\log d\,\mu_J(P_c),                                       \tag{10}
\]
where \(r_{p,j}\) denotes the fibre size in \(A_j\).
This use of equal weights is confined to each class of roots of equal modulus.

Since \(\sum_j\sum_{\alpha\in A_j}\omega(\alpha)=\mu_J(P_c)\), (7) and (10) give a \(p\in\mathcal P\) for which at least half the total weight remains after removing the indicated entries.
For each image \(\beta=\alpha^p\), the starting roots over \(\beta\) have a common weight, and the image has \(p\) times this weight.
In each layer at most one entry over \(\beta\) survives.
The number of layers in which any such entry occurs is at most
\[
       \min\!\left(J,\max_{\alpha^p=\beta}\operatorname{mult}_{P_c}(\alpha)\right)
       \le\min\!\left(J,\sum_{\alpha^p=\beta}\operatorname{mult}_{P_c}(\alpha)\right).
\]
The right side is the multiplicity counted at \(\beta\) in \(\mu_J(E_p)\), with the sum and maximum over the distinct preimages among the roots of \(P_c\).
This proves (8) even with coincidences between irreducible factors and unequal multiplicities.

<a id="derivatives"></a>
## Two polynomial multiples

For each \(p\in\mathcal P\) write \(E=E_p\) and take all
\[
           B_t=\sum_{j=1}^J t^j E^{(j)}/j!,\qquad
           t\in\{1,\ldots,dJ+1\}.                                     \tag{11}
\]
The coefficient of \(z^{i-j}\) in \(E^{(j)}/j!\) for \(i\ge j\) is \(\binom ij[z^i]E\), an integral polynomial in \(c\) of degree at most \(p\).
Fix temporarily a qualifying \(c\) and an exponent satisfying (8).
At a root \(\beta\) of \(E\) of multiplicity \(a\), all the summands in (11) vanish to order at least \((a-J)_+=\max(0,a-J)\).
The coefficient of \((z-\beta)^{(a-J)_+}\) in \(B_t\) is a nonzero polynomial in \(t\) of degree at most \(J\).
Its term of degree \(\min(a,J)\) comes from the first nonzero Taylor coefficient of \(E\) at \(\beta\) multiplied by \(\binom{a}{\min(a,J)}\).
At most \(dJ\) values of \(t\) are exceptional in total.
For a remaining \(t\), form the monic greatest common divisor \(R\) in \(\mathbb Q[z]\) and put
\[
 R=\gcd(E,B_t),\quad U=E/R,\quad V=B_t/R,\qquad
                 b=m(U)=\mu_J(E)\ge50\log L.                          \tag{12}
\]
Indeed the multiplicity in \(R\) at \(\beta\) is exactly \((a-J)_+\), so the multiplicity in \(U\) is \(\min(J,a)\).
Here (7)–(8) give the last inequality.
The monic factors \(R,U\) are integral by [Mil22, Proposition 1.14, pp. 7–8](../audits/literature/Mil22/readme.md#editions), and division by monic \(R\) gives integral \(V\).
We have \(\gcd(U,V)=1\) and \(U(0)=\pm1\), since \(E(0)=1\).
The identity \(V/U=B_t/E\) holds in the rational function field.

Use the whole family of monic polynomials
\[
 \begin{gathered}
      Y=z^h E+AE+BB_t,\qquad A,B\in\mathbb Z[z],\quad \deg A,\deg B<h,\\
      [z^i]A,[z^i]B\in\{0,\ldots,(G+1)M\}\quad(0\le i<h).
 \end{gathered}                                                        \tag{13}
\]
Zero choices are allowed.
The degree is \(G\) because \(\deg E=d\) and \(\deg B_t<d\).
Every coefficient of \(Y\) is an integral polynomial in \(c\) of ordinary degree at most \(p\).
Only the proof of nonvanishing selects \(p,t\) depending on the input.

<a id="circle"></a>
## Uniform control on the circle

For arbitrary \(c\) write \(E=\prod_{i=1}^d(z-\beta_i)\).
Expansion of \(E(z+x)\) gives the rational identity
\[
          \frac{E^{(j)}(z)}{j!\,E(z)}
               =\sum_{|I|=j}\prod_{i\in I}(z-\beta_i)^{-1},           \tag{14}
\]
where the subsets use labelled indices.
Now take \(c\in K_g\), so all \(|\beta_i|=1\) by the inverse pairs of \(P_c\).
Off the roots put \(\Delta(z)=\min(1,\min_i|z-\beta_i|)\).
Since \(t\le dJ+1\le2D^2\), we have \(|B_t/E|\le (4D^3)^J\Delta^{-J}\) on the circle by summing the bounds \((2D^3)^j\Delta^{-j}\).
For \(0<u\le1\) the fraction of a unit circle within distance \(u\) of one point of the circle is at most \(u\), by the chord formula.
The union bound and integration of the tail give
\[
       \int\log(1/\Delta)\,d\nu
             \le\int_0^\infty\min(1,de^{-v})\,dv=1+\log d.
\]
In (13), \(m(E)=0\) and \(|A|,|B|\le h(G+1)M\) on the circle, so
\[
 |Y/E|=|z^h+A+B B_t/E|
       \le (1+2h(G+1)M)(4D^3)^J\Delta^{-J}.
\]
The roots of \(E\) form a null set and both polynomial logarithms are integrable.
It follows that
\[
 \begin{aligned}
 m(Y)&\le\log(1+2h(G+1)M)+J\big(\log(4D^3)+1+\log d\big)\\
     &\le 0.82\log L,
 \end{aligned}                                                         \tag{15}
\]
since \(\log M\le0.8\log L\) and \(\log L=2000J\log D\).
This estimate is simultaneous for the whole family.

<a id="multiple"></a>
## A common multiplier of controlled coefficient norm

Use the Euclidean norm \(\|\cdot\|_2\) of the coefficient vector of a polynomial.
For the pair \(U,V\) in (12) we need a nonzero \(C_0\in\mathbb Z[z]\) of degree less than \(m_0\) such that
\[
   \left(\|C_0U\|_2^2+\|C_0V\|_2^2\right)^{1/2}
                        \le e^b D^{20J}\le e^b L^{0.1}.               \tag{16}
\]
The following proof works without the lower bound on \(b\) whenever \(U\) is the monic divisor of \(E\) retaining multiplicity \(\min(J,a)\) at each root of multiplicity \(a\) of \(E\), \(b=m(U)\) and \(V/U=B_t/E\).
In this case \(V\) is integral by (14) and division by the monic common factor \(E/U\), and \(U\) may contain more factors than the denominator after cancellation.

Take the coefficient columns of \(z^iU\) for \(0\le i<m_0\), padded to length \(m_0+f\) where \(f=\deg U\).
The Gram entry in row \(i\) and column \(j\) is the circle integral of \(z^{j-i}|U(z)|^2\) by orthogonality.
Replace \(U\) by a polynomial \(U_*\) with the same boundary modulus of the form
\[
                   U_*(z)=e^b\prod_{a=1}^f(1-\gamma_a z),
                   \qquad |\gamma_a|\le1 .
\]
For a root \(\alpha\) of modulus at most one use \(\gamma_a=\overline\alpha\), since \(|z-\alpha|=|1-\overline\alpha z|\) on the circle.
For an exterior root use \(\gamma_a=1/\alpha\) and the extra factor \(|\alpha|\).
The product of the extra factors is \(e^b\) by monicity.
This preserves the Gram matrix by integration of monomials, as in the reflection argument of [C1010 v2](Yin_C_G1010_v2.md#powers).

In the new column matrix let \(T_0\) comprise the first \(m_0\) rows indexed from degree zero and \(T_1\) the last \(f\) rows.
The square triangular matrix \(T_0\) has determinant \(e^{m_0 b}\).
Its inverse represents truncated multiplication by \(1/U_*\) modulo \(z^{m_0}\).
Each entry has modulus at most \(e^{-b}(m_0+1)^d\), by the geometric series in each factor.
Each entry of \(T_1\) has modulus at most \(e^b 2^d\).
Consequently \(T_2=T_1T_0^{-1}\) has operator norm at most \(m_0^2(4m_0)^d\), by bounding each entry and then the sum of squares.
Factoring \(T_0\) on the right of the new column matrix leaves the identity block above \(T_2\).
The real lattice generated by the original columns has squared covolume equal to their Gram determinant
\[
 e^{2m_0b}\det(I+T_2^*T_2)\le
 e^{2m_0b}\big(1+m_0^4(4m_0)^{2d}\big)^d ,
\]
since \(T_2\) has rank at most \(d\).
The \(m_0\)-th root of the covolume is at most \(e^b\exp(O(d^2\log D/m_0))\).
In orthonormal coordinates in the real span use the [translate count](#space) with a cube of side twice this root.
Two distinct points in one translate give a nonzero integer combination \(C_0U\) of norm at most \(2\sqrt{m_0}\) times this root, hence at most \(e^bD^3\).

Every product of \(j\le J\) labelled factors in the denominator of (14) divides \(U\) over \(\mathbb C\), including all repetitions in that product.
If \(Q_0=(z-\alpha)Q_1\) has degree at most \(w\), then \(\|Q_1\|_2\le(w+1)\|Q_0\|_2\).
Indeed for \(|\alpha|\le1\) solve the coefficient equations from the highest degree downward and for \(|\alpha|>1\) start at degree zero and divide by \(-\alpha\).
Each resulting coefficient is bounded by the sum of the absolute coefficients of \(Q_0\), at most \(\sqrt{w+1}\|Q_0\|_2\) by Cauchy–Schwarz.
There are at most \(w+1\) coefficients, proving the bound.
Using (14) in \(C_0V=(C_0U)B_t/E\) therefore gives
\[
        \|C_0V\|_2\le \|C_0U\|_2\sum_{j=1}^J
                      \binom dj (2D^2)^j(w+1)^j .
\]
Since \(w+1\le 2D^3\) for large \(D\), the sum is at most \(J(4D^6)^J\).
Multiplying \(1+J(4D^6)^J\) by \(D^3\) costs at most \(D^{20J}\), proving (16).

<a id="volume"></a>
## Lattice volumes in orthogonal subspaces

We record the volume facts needed to pass from few projected values to a short integral polynomial identity.
All covolumes use Euclidean volume in the real linear span, with value one in dimension zero.
For an orthonormal column matrix with \(a\) columns in \(\mathbb R^N\), the sum of the squares of its \(a\)-row minors is one.
This is the real Gram case of [Kni14, arXiv v3, (1), p. 1](../audits/literature/Kni14/readme.md#edition).
Indeed expansion of the determinant of the product with the transpose groups the terms by their row indices, with repeated indices giving a zero determinant and each set of distinct indices giving the corresponding squared minor.

Let \(W_0\) be a real subspace of \(\mathbb R^N\) spanned by integer vectors, of codimension \(r\).
Then
\[
  \Lambda=W_0\cap\mathbb Z^N,\qquad
  \Lambda^\perp=W_0^\perp\cap\mathbb Z^N,\qquad
  \operatorname{covol}\Lambda=\operatorname{covol}\Lambda^\perp
       =H_0\ge1.                                                      \tag{17}
\]
To see this, choose a basis for \(\Lambda\) extendible to an integer basis of \(\mathbb Z^N\).
Such a choice follows by induction.
If \(W_0\ne0\), divide a nonzero integer vector in it by the greatest common divisor of its coordinates.
Swapping coordinates, changing signs and adding integer multiples of one coordinate to another reduce this primitive vector to the first coordinate vector by the Euclidean algorithm.
In these coordinates split off its line and apply induction in the remaining coordinate space, since subtraction of the first component preserves the transformed subspace and its integer points.
Undo the integral changes of basis.

The orthogonal projections of the remaining \(r\) basis vectors onto \(W_0^\perp\) form a basis for the projection of \(\mathbb Z^N\) there.
The determinant in orthonormal coordinates adapted to \(W_0\) is block triangular, so the projected lattice has covolume \(1/\operatorname{covol}\Lambda\).
Its dual within \(W_0^\perp\) consists of vectors there pairing integrally with all of \(\mathbb Z^N\), hence equals \(\Lambda^\perp\).
The inverse transpose basis for the dual gives (17), and the Gram determinant of an integral basis of \(\Lambda\) is a positive integer.

If a linear equation with integer normal \(a\) cuts the rank of an integral lattice \(\Gamma\) by one, the lattice in its kernel has covolume at most \(\|a\|_2\operatorname{covol}\Gamma\).
In fact the image under the equation is \(m\mathbb Z\) with \(m\ge1\).
Choose a vector mapping to \(m\) and complete it by a basis of the kernel, using the same integer reduction on the equation in lattice coordinates.
The height over the kernel span equals \(m/\|a'\|_2\), where \(a'\) is the orthogonal projection of \(a\) to the span of \(\Gamma\).
Multiplying the kernel covolume by that height gives the original covolume.
An equation vanishing on the whole lattice leaves both the rank and volume unchanged.

Finally a lattice of rank \(q\ge1\) whose nonzero vectors have norm at least \(R_0>0\) has covolume at least \((R_0/\sqrt q)^q\).
A cube in orthonormal coordinates of side strictly less than \(R_0/\sqrt q\) contains at most one point of every lattice translate.
Average by the [translate count](#space) and let the side increase to \(R_0/\sqrt q\).

<a id="fibres"></a>
## Counting integer points in fibres of a complex projection

Identify the polynomials of degree less than \(G\) with \(\mathbb C^G\) in increasing order of powers.
Reversing the order converts this to the lower coefficient list used in (6).
For the pair from (12) use the complex linear map
\[
  T\colon\mathbb C^N\longrightarrow\mathbb C^G,\qquad
  (A,B)\longmapsto EA+B_t B,\qquad
  S=T(\{0,\ldots,M\}^N),
\]
where each block has \(h\) coefficients.
We prove the bound
\[
       |\pi(S)|>L^k\qquad
       \text{for every surjective complex linear }\pi\colon
             \mathbb C^G\longrightarrow\mathbb C^k,\quad k\ge30w.     \tag{18}
\]
Assume the reverse inequality for one such \(\pi\).
Write \(j=\operatorname{rank}_{\mathbb C}(\pi T)\).
The \(h\) shifts of \(E\) in the first block are linearly independent since \(E\ne0\), so the image of \(T\) has codimension at most \(d\).
Passing to the quotient by \(\ker\pi\) gives \(j\ge k-d\).

Starting from the zero subspace, adjoin integer vectors in \(\ker(\pi T)\) outside the current real span whose Euclidean distance to it is at most \(\rho=M/N^3\), until there is no such vector.
This terminates since the real dimension strictly increases.
Let \(W_0\) be the resulting real span and use \(r,H_0\) from (17).
Its complex span still lies in the kernel, and columns with real entries that are linearly independent over \(\mathbb R\) remain so over \(\mathbb C\) by taking real and imaginary parts.
Thus \(j\le r\).
The projections onto \(W_0^\perp\) of the integer points in any one fibre inside the cube \([0,M]^N\) have mutual distance greater than \(\rho\) whenever distinct.
Otherwise their difference before projection could be adjoined.
These projections have norm at most \(\sqrt N M\).
Disjoint balls of radius \(\rho/2\) in the \(r\)-dimensional space give at most
\[
                  (1+2\sqrt N M/\rho)^r\le N^{5r}
\]
distinct projections.

Points with one such projection lie in a translate of \(\Lambda\) within an affine slice parallel to \(W_0\).
The adjoined vectors have successive orthogonal lengths at most \(\rho\).
For any point of \(W_0\), subtract integer multiples of the vectors in reverse order, rounding the component along the new orthogonal direction at each step.
Earlier vectors leave the already treated orthogonal directions unchanged.
The resulting norm is at most \(\sqrt N\rho/2\le M/N^2\).
This gives a covering radius bound for \(\Lambda\) since all the vectors used belong to it.
The region of points of \(W_0\) having zero as a nearest point of \(\Lambda\) lies in the ball of radius \(M/N^2\).
Its translates tile up to sets of measure zero, since ties lie on countably many bisecting hyperplanes, and integrating the tiling over a fundamental parallelepiped gives its volume \(H_0\).

For every lattice point of the slice in the cube, the corresponding translated region lies in the same slice of \([-M/N^2,M+M/N^2]^N\).
Some projection onto \(N-r\) coordinate axes has absolute volume factor at least \(\binom Nr^{-1/2}\) on \(W_0\), by the sum of squared minors above.
It is injective there, so the volume of this enlarged slice is at most
\[
     \binom Nr^{1/2} (M+2M/N^2)^{N-r}\le e^2 N^{r/2}M^{N-r}.
\]
The estimate includes a zero-dimensional slice with the empty minor convention.
Combining the number of fibres, their projected points and the slice bound yields
\[
     (M+1)^N\le L^k N^{5r}e^2N^{r/2}M^{N-r}/H_0,\qquad
     1\le H_0\le e^2N^{6r}L^k M^{-r}\le L^{\,k-0.75r}.                 \tag{19}
\]
For the last inequality use \(r\ge k-d\ge1\), \(M\ge L^{0.8}/2\), \(N\le2D^5\) and (3).
In particular \(r\le4k/3\).

<a id="equations"></a>
## From the row space to an identity of polynomials

Write \(U_0=C_0U\), \(V_0=C_0V\) with (16), padding the coefficient lists by zeros through degree \(w\).
A vector in the complex row space of \(T\) has blocks \(u,v\) of length \(h\) given by
\[
 u_i=\sum_{a=0}^d E_a\lambda_{i+a},\qquad
 v_i=\sum_{a=0}^d (B_t)_a\lambda_{i+a}
                \qquad(0\le i<h)
\]
for a complex row \((\lambda_0,\ldots,\lambda_{G-1})\), with subscripts on polynomials denoting coefficients in increasing order.
After substitution the coefficient of \(\lambda_{i+l}\) on the left of (20) is \([z^l]\big(V_0E-U_0B_t\big)=0\), so we obtain
\[
          \sum_{a=0}^w (V_0)_a u_{i+a}
           -\sum_{a=0}^w (U_0)_a v_{i+a}=0
                         \qquad(0\le i<h-w).                          \tag{20}
\]
The ranges keep all the indices in the two blocks and in the original row.
Each equation has an integral normal of length at most \(e^b L^{0.1}\).

Impose (20) on \(\Lambda^\perp\).
The complex row space of \(\pi T\) lies in the complexification of \(W_0^\perp\), since every row annihilates \(W_0\) under ordinary matrix multiplication and \(W_0\) has a real basis.
Explicitly, a row \(a+ib'\) with real \(a,b'\) vanishes on \(W_0\) precisely when both \(a\) and \(b'\) are orthogonal to \(W_0\).
The row space also lies in the solution space of (20), being contained in the row space of \(T\).
In an integral basis of \(\Lambda^\perp\) the matrix of the equations is integral, so its rank over \(\mathbb Q\) equals its rank over \(\mathbb C\) by the minor criterion.
A rational kernel basis can be scaled to integral vectors, hence the lattice of solutions has rank at least \(j\).
No arithmetic condition on \(\pi\) enters this argument.

Require also that the first and last \(w\) coordinates of each of \(u,v\) vanish.
By the [volume estimates](#volume), the resulting lattice has rank \(q\ge j-4w>0\) and covolume at most
\[
                        H_0(e^b L^{0.1})^{r-j}.                       \tag{21}
\]
Indeed at most \(r-j\) of the equations in (20) decrease the rank and each additional coordinate equation has a unit normal.

For any vector of this lattice take \(u(z)=\sum_{i=0}^{h-1}u_i z^i\) and likewise \(v(z)\).
The coefficient at \(z^i\) of \(V_0(z^{-1})u(z)-U_0(z^{-1})v(z)\) is zero by (20) for \(0\le i<h-w\).
All possible powers lie in that range because \(u,v\) are supported in \([w,h-1-w]\).
Thus the Laurent polynomial vanishes identically.
Cancelling \(C_0(z^{-1})\ne0\) gives
\[
                           V(z^{-1})u(z)=U(z^{-1})v(z).
\]
For a nonzero vector we have \(u\ne0\) since \(U\ne0\).
The coprime polynomials \(U,V\) remain coprime after inversion in the Laurent ring over \(\mathbb Q\), by substituting in their polynomial identity expressing one.
It follows that \(U^\vee(z)=z^{\deg U}U(z^{-1})\) divides \(u(z)\) in that ring.
As \(U^\vee(0)=1\), clearing powers of \(z\) gives divisibility in \(\mathbb Q[z]\).
Its leading coefficient is \(U(0)=\pm1\), so the quotient belongs to \(\mathbb Z[z]\).

On the unit circle inversion preserves the integral, so \(m(U^\vee)=b\).
The quotient has nonnegative measure by the root formula including the leading coefficient.
For any nonzero polynomial \(u\), concavity of the logarithm applied to \(|u|^2\) and orthogonality of circle monomials give \(e^{m(u)}\le\|u\|_2\), the Landau bound recorded for integer polynomials in [MV226, version 1.0 at 25cfec7, §2](../audits/literature/MV226/Yin_U001.md#mv226-graeffe-transform).
Every nonzero vector here consequently has norm at least \(e^b\).
Using \(q\le N\) and \(b>\tfrac12\log N\), the lower volume bound together with (19) and (21) implies
\[
       (j-4w)(b-\tfrac12\log N)
          \le k\log L+(r-j)(b+0.1\log L).                             \tag{22}
\]
We have \(2j-r-4w\ge 2k/3-2d-4w\ge k/3\) for \(k\ge30w\).
Moving the terms in \(b\) to the left of (22) gives at least \(kb/3\), and the other terms on the right sum to at most \(2k\log L\) by \(j\le k\), \(r\le4k/3\) and (3).
This contradicts \(b\ge50\log L\) and proves (18).

<a id="components"></a>
## A degree bound for common zero sets

We need the following consequence of the hypersurface argument in [ND26 U004](../audits/literature/ND26/Yin_U004.md#nd26-u004-degree).
For a nonempty common zero set in \(\mathbb C^G\) of polynomials of degree at most \(L\), the number of irreducible components of dimension \(a\) is at most \(L^{G-a}\).
We give the passage to arbitrarily many equations, including components contained in some of the hypersurfaces.

I checked the following statements and the degree calculation in the [21 October 2025 draft of Vak25](../audits/literature/Vak25/readme.md#edition), with the printed page numbers of that draft.
I use the indicated foundational results at statement scope, without a full review of their proofs.
Over \(\mathbb C\) the weak Nullstellensatz 3.2.5 on p. 107 identifies closed affine points with complex tuples.
These points are dense in each algebraic set, since a nonempty principal open subset has a nonzero finitely generated coordinate algebra after localization and a maximal ideal there gives such a point.
Proposition 3.6.15 and the Hilbert basis theorem 3.6.17 on pp. 124–126 give finite irreducible decomposition, since descending chains of closed sets stabilize by the ascending chain condition on their vanishing ideals.
For irreducible varieties Theorems 12.2.1 and 12.2.9 on pp. 338 and 342 give dimension by transcendence degree and the dimension plus codimension formula.
In particular closure from the affine chart preserves dimension, and proper closed subsets of an irreducible variety have smaller dimension.

Give an affine component the degree of its projective closure.
For an integral projective variety \(Z_0\) of dimension \(a>0\) cut by a homogeneous equation of degree \(l>0\) not vanishing identically, each component of the intersection has dimension \(a-1\).
Indeed the local equation is a nonzero divisor on the intersected affine charts of \(Z_0\), so the principal ideal theorem 12.3.2–12.3.3 on p. 347 gives codimension one, and the dimension formula applies.
By Theorem 18.6.1 and the definition of degree on pp. 518–520, the Hilbert polynomial has degree equal to dimension and leading coefficient \(\deg(Z_0)/a!\).
A nonempty projective variety has positive integral degree, since the polynomial is eventually positive and its \(a\)-th forward difference is that degree.
The hypersurface equation acts injectively from \(\mathcal O_{Z_0}(-l)\) to \(\mathcal O_{Z_0}\) with cokernel the structure sheaf of the section.
Additivity of Euler characteristics gives the Hilbert polynomial \(P(n)-P(n-l)\) for the section if \(P\) is that of \(Z_0\).
Its leading coefficient is \(l\deg(Z_0)/(a-1)!\), as in Exercise 18.6.J on p. 520.
The structure sheaf of the reduced union is a quotient of that of the section.
The kernel has an eventually nonnegative Hilbert polynomial, so the degree of the reduced union is at most that of the section, as in Exercise 18.6.E on pp. 519–520.
For two unions \(Z',Z''\) of disjoint lists of these components, both given their reduced structures, use
\[
  0\longrightarrow\mathcal O_{Z'\cup Z''}
   \longrightarrow\mathcal O_{Z'}\oplus\mathcal O_{Z''}
   \longrightarrow\mathcal O_{Z'\cap Z''}\longrightarrow0 .
\]
The two maps are restriction and difference of restrictions, exact on each affine chart by using the intersection of ideals for the union and the sum of ideals for the intersection.
The intersection has smaller dimension, so this gives additivity in top degree.
Induction bounds the sum of degrees of the distinct resulting components by \(l\deg(Z_0)\), also after discarding components at infinity.

Start with \(\mathbb C^G\) of degree one and impose the equations successively, taking a finite basis of their linear span if needed.
At each step retain contained components and cut each other positive-dimensional component as above by the homogenized equation.
Discard points on which the equation does not vanish, duplicates and components contained in others.
A nonzero constant leaves the empty set.
Each step preserves or decreases the sum of \(\deg Z_0\cdot L^{\dim Z_0}\) over the current components, because each proper cut lowers dimension by one and costs a factor at most \(L\) in the sum of degrees.
The initial sum \(L^G\) proves the asserted bound.

<a id="rank"></a>
## Independent evaluation conditions on the sums

Write \(iS\) for the set of sums of \(i\) members of \(S\) and put \(0S=\{0\}\).
Let \(X_i\subseteq\mathbb C^G\) be the common zero set of all complex polynomials of degree at most \(L\) vanishing on \(iS\).
It contains \(iS\).
Because \(0\in S\), these nonempty sets increase with \(i\).
For \(s'\in S\) one has \(X_i+s'\subseteq X_{i+1}\), since translating any defining polynomial for \(X_{i+1}\) by \(s'\) gives a polynomial of degree at most \(L\) vanishing on \(iS\).

Among \(X_0,\ldots,X_{G+1}\) two consecutive dimensions agree, say at \(i,i+1\) with common value \(a\).
Choose an irreducible component \(Z_1\) of \(X_i\) of dimension \(a\).
Each \(Z_1+s'\) is irreducible and closed of the same dimension inside \(X_{i+1}\), hence is a component there.
The [component bound](#components) gives at most \(L^{G-a}\) distinct translates.
The stabilizer \(V_1=\{v\in\mathbb C^G\mid Z_1+v=Z_1\}\) is a complex vector subspace.
It is an additive group, and for \(x\in Z_1\), \(v\in V_1\), every defining equation of \(Z_1\) vanishes at \(x+nv\) for every integer \(n\).
Univariate polynomial vanishing gives \(x+\lambda v\in Z_1\) for all complex \(\lambda\), with the reverse inclusion for translations obtained using \(-\lambda\).
Thus \(Z_1\) contains \(x+V_1\) and \(\dim V_1\le a\).

Take the quotient \(\pi\colon\mathbb C^G\to\mathbb C^G/V_1\) and identify its target linearly with \(\mathbb C^k\), \(k=G-\dim V_1\).
Two translates coincide precisely when their shifts have the same quotient image.
Hence \(|\pi(S)|\le L^{G-a}\le L^k\).
By (18) we must have \(k<30w\).
Consequently \(X_{G+1}\) contains an affine subspace of dimension at least \(G-30w\).

The kernel of evaluation on \((G+1)S\) in degree at most \(L\) is contained in the kernel of restriction to that affine subspace by the definition of \(X_{G+1}\).
Every polynomial of degree at most \(L\) in affine coordinates on the subspace extends with the same bound, by extending its coordinate functions affinely.
The evaluation rank is therefore at least
\[
                \binom{L+G-30w}{G-30w}>100\mathcal D_s.                        \tag{23}
\]
For the strict inequality divide by \(\mathcal D_s\), first comparing \(\binom{L+G}{G}\) with \(\mathcal D_s\) and then removing \(30w\) dimensions.
The logarithm of the ratio is at least
\[
                   G\log\frac{L}{s+G}-30w\log(L+G),
\]
which grows as \((\log(1/0.96)+o(1))G\) by (3).
Translating by the lower coefficients of \(z^hE\) and reversing the coefficient order preserve the evaluation rank because these affine changes induce invertible maps on the space of polynomials of degree at most \(L\).
The resulting points all occur in (13) since the sum of \(G+1\) coefficient vectors from \(\{0,\ldots,M\}^N\) lies in \(\{0,\ldots,(G+1)M\}^N\).
If all \(Q\in\mathcal Q\) vanished on the family for these \(p,t,c\), their span would lie in an evaluation kernel of codimension greater than \(100\mathcal D_s\), contradicting (4).

<a id="uniform"></a>
## One polynomial for the full set of inputs

Define
\[
           H(c)=\sum_{p\in\mathcal P}\sum_{t=1}^{dJ+1}
                   \sum_{A,B}\sum_{Q\in\mathcal Q}
                     Q\big(z^hE_p+AE_p+BB_t\big)^2,                  \tag{24}
\]
with precisely the coefficient boxes of (13) and \(B_t\) formed from \(E_p\).
All choices in the sum precede the input \(c\).
By (11) and (13), substitution at any integral \(c\) gives monic polynomials with integral coefficients, so \(H\in\mathcal I_g\).
For a qualifying input, (8) and (12) supply one pair \(p,t\) for which (23) ensures a nonzero summand.
It is the square of a nonzero integer, so \(H(c)\ge1\).

By (6) and (15), on \(K_g\) the absolute value before squaring is at most
\[
                \mathcal D_L G!\exp(-0.08L\log L)\le\exp(-0.07L\log L).
\]
There are at most
\[
     (1+\lceil4\log d\rceil)(dJ+1)((G+1)M+1)^N \mathcal D_L
\]
summands.
The logarithm of this bound is \(O(G\log L)=o(L\log L)\) with absolute constants by (3) and (7), independently of \(\sigma\).
Thus
\[
          \|H\|_{K_g}\le e^{-0.10 L\log L},\qquad
          \ell=\deg H\le 2L\max_{p\in\mathcal P}p
                         \le 1600 L\log L/\sigma .                   \tag{25}
\]
Here each substitution coefficient has degree at most \(p\) and each \(Q\) has degree at most \(L\).
There is always a qualifying input, for example \(F_c(x)=x^{g-1}(x-5)\), since the larger root of \(z^2-5z+1\) has logarithm greater than one.
The value bound there and the strict norm bound on the nonempty set \(K_g\) ensure \(\ell\ge1\).
The actual degree in (25) gives (1) with \(\eta=1/16000\).
For the degree estimate, \(1600 L\log L\le L^2=D^{4000J}\) for large \(D_0\).
Since \(d\ge2\) and \(D_0\) is absolute, \(\log D\le\max(1,\log D_0/\log 2)\log d\).
This absorbs the logarithmic factor in (25) and is uniform even for arbitrarily small \(\sigma\).

<a id="cutoff"></a>
## Removing the condition on multiplicities

For (2) put
\[
           \sigma=\min(1,\tau),\qquad
           J=\min\left(d,\left\lceil
                    \tfrac{\sigma}{2}\log^3(3d)\right\rceil\right).
\]
If \(J=d\), the measure is unchanged.
Otherwise factor the integral monic \(P_c\) over \(\mathbb Q\) into monic irreducibles, which are integral by Mil22, Proposition 1.14 as above.
The constant coefficient is one, so each factor has constant coefficient of modulus one.
Every linear factor therefore has root \(1\) or \(-1\).
In characteristic zero the distinct roots of each irreducible factor are simple in that factor and have the same multiplicity in \(P_c\).
Any factor containing a root of unity has only roots of unity and contributes zero.

For every remaining irreducible factor \(P_0\) of degree \(d'\ge2\), use [Vou96, author edition arXiv v1, §1, pp. 1 and 4, Corollary 2](../audits/literature/Vou96/Yin_U001.md#height).
A root \(\alpha\) of \(P_0\) is nonzero and is not a root of unity, with primitive minimal polynomial \(P_0\).
The established bound at the inspected statement scope is
\[
           m(P_0)=d'h(\alpha)>2/\log^3(3d')\ge2/\log^3(3d).
\]
Here \(h(\alpha)\) denotes absolute logarithmic height.
I use the author edition at the verification depth of that source unit, without rechecking the determinant proof or its numerical inputs.
If one such factor has multiplicity at least \(J\), it supplies \(Jm(P_0)>\sigma\) to \(\mu_J(P_c)\).
Otherwise \(\mu_J(P_c)=m(P_c)\).
This includes \(J=1\) when the positive threshold is below the available height bound.
In either case \(m(P_c)\ge\tau\) implies \(\mu_J(P_c)\ge\sigma\).
Substituting \(J\le1+\sigma\log^3(3d)/2\) into (1) proves (2).

<a id="repetitions"></a>
## Evaluation rank on repetitions of hypothetical shrinking records

Take the [strict records of C933 v35, (9)](Yin_C_G0933_v35.md#records) at the scope of [R1890](../audits/reviews/Yin_R_G1890_v1.md#finding).
Under failure of the unrestricted gap, there are monic minimizers \(P_0\) of the least positive total logarithmic measure through their degree, strictly below the minimum through the preceding degree, with \(\mu=m(P_0)\to0^+\).
They are eventually irreducible reciprocal units of even degree with every positive power of a root retaining that degree.
The reduction uses all integer competitors, including their leading coefficients.

Fix \(\tau>0\) and an integer \(J\ge1\), and set \(\sigma=\min(1,\tau)\).
Set
\[
                 r_0=\lceil\tau/\mu\rceil,\qquad P=P_0^{\,r_0},
                 \qquad d=\deg P=2g.
\]
Use the parameters (3) and (7) for this full degree, eventually with \(r_0>J\).
The product of \(r_0\) copies of \(P_0\) has \(m(P)=r_0\mu\ge\tau\) and \(\mu_J(P)=J\mu\to0\).
It has the form \(P_c\) with \(c\in\mathbb Z^g\), since pairing opposite powers after division by \(z^g\) expresses any such monic reciprocal polynomial using the [monic Chebyshev polynomials of C1010 v2](Yin_C_G1010_v2.md#powers).
For every \(p\in\mathcal P\), let \(f=P_0^{[p]}\).
Since the powered root still has degree \(\deg P_0\), its conjugates fill the list of roots of \(f\) without repetition.
The root formula gives \(m(f)=p\mu\).
Thus \(E=f^{r_0}\).
For every \(t\) in (11), \(B_t\) is divisible by \(f^{r_0-J}\), since each differentiated term removes at most \(J\) copies at a root.
Use the pair
\[
              U=f^J,\qquad V=B_t/f^{r_0-J},\qquad
              b=Jp\mu=o(\log L)
\]
uniformly by \(p\le800\log L/\sigma\).
Division is integral by monicity.
The proof of (16) applies also for exceptional \(t\) because this \(U\) contains the required multiplicities and \(V/U=B_t/E\).

For each fixed \(p,t\), division of \(Y\) in (13) by \(f^{r_0-J}\) and multiplication by the nonzero \(C_0\) from (16) preserve distinctness.
The resulting integer polynomial
\[
                 (z^h+A)C_0U+B C_0V
\]
has degree at most \(G+m_0\).
Each coefficient has modulus at most
\[
              (1+2h(G+1)M)e^b D^{20J}\le L^{0.83}
\]
eventually, by (3) and \(b=o(\log L)\).
The number of possible outputs in (13), even after summing the counts over all \(p,t\), is at most
\[
       |\mathcal P|(dJ+1)(2L^{0.83}+1)^{G+m_0+1}
                    \le \exp\big((0.85+o(1))G\log L\big).              \tag{26}
\]
Meanwhile \(\mathcal D_s\ge(s/G)^G\) and \(\log \mathcal D_s\ge0.99G\log L\) eventually by (3).
Thus the evaluation rank of the whole family in (13) is smaller than \(\mathcal D_s\) on these inputs.
The sufficient comparison in (23) with the upper bound (4) on codimension fails.
This counting argument leaves open whether the actual space \(W\) has a nonzero evaluation there.
It gives no universal degree lower bound for \(\mathcal I_g\).

<a id="limits"></a>
## The cost of higher derivatives and the remaining gap

At the integral point of \(K_g\) with \(F_c(x)=(x-2)^g\) one has \(E=(z-1)^d\) for every \(p\).
In (13) let \(A=0\) and take a nonzero constant \(B\) from the box.
Since \(h>0\),
\[
                Y(0)=B\sum_{j=1}^J(-1)^{d-j}\binom dj t^j .
\]
When \(J=o(d)\) and \(t\ge1\), the ratio of each preceding term in absolute value to the next is at most \(J/(d-J+1)=o(1)\).
The earlier terms together are eventually at most half the last term by the geometric series.
Since \(|Y(0)|\le e^{m(Y)}\) and \(\binom dJ\ge(d/J)^J\), we have
\[
             m(Y)\ge \log|B|+J\log(d/J)-\log2 .                       \tag{27}
\]
Hence if \(J\to\infty\) with \(J=o(d)\), replacing the choice of \(L\) in (3) by any \(1\le L\le d^\kappa\) with fixed \(\kappa>0\) cannot maintain (15) on this family.
Indeed \(J\log(d/J)/\log d\to\infty\), by separating \(J\le\sqrt d\) and \(J>\sqrt d\).

There is also a limit on how much smallness a bound using only the ordinary degree and the supremum of \(Q\) on unit roots can supply.
For any nonzero integer-valued \(Q\) of degree \(l\) in the \(G\) free coefficients of a monic polynomial, \(l!Q\) has integral coefficients by [C1010 v2, (9)](Yin_C_G1010_v2.md#binomial).
The root expansion of \(l!Q\) is nonzero by triangularity, so its supremum on the product of unit circles is at least one by integration against the conjugate of a monomial of nonzero coefficient.
Writing \(S_Q\) for the corresponding supremum of \(Q\), we have \(S_Q\ge1/l!\).
The estimate \(|Q(Y)|\le S_Q e^{l m(Y)}\) follows by maximizing one root variable at a time on the closed disk, replacing the polynomial in a variable \(z\) for an exterior root by \(z^l Q(\ldots,1/z,\ldots)\) in root coordinates.
The separate degree is at most \(l\), so the latter expression is polynomial and the [disk maximum principle, Sha23, Corollary 7.52, p. 88](../audits/literature/Sha23/readme.md#polynomials) applies.
If \(m(Y)>\log L\) and \(1\le l\le L\), this upper estimate has right side greater than one.
The obstruction concerns the estimate and allows further cancellation in \(Q(Y)\).

For the irreducible reciprocal factors in [C1005 v2, (1)](Yin_C_G1005_v2.md#statement) with the positive lower bound there at the scope of [R3020](../audits/reviews/Yin_R_G3020_v1.md#finding), (1) applies with \(J=1\) and a fixed \(\sigma\) at most that bound and at most one.
These factors are separable, have the integral trace representation above and may be multiplied by cyclotomic factors whenever the product still has that representation.
The linear degree question of [S74](../strategies/Yin_S_G0074.md#separation) remains open here.
The polynomial degree bound is compatible with the [small house lower bounds in C1010 v3, (3)–(6)](Yin_C_G1010_v3.md#statement) on the original factors, at the scope of [R3033](../audits/reviews/Yin_R_G3033_v1.md#finding) and its [source clarification](../audits/reviews/Yin_R_G3033_v1.md#confirmation-of-the-source-clarification).

For the strict records themselves the [strict maximum estimate of C1010 v2, (8)](Yin_C_G1010_v2.md#roots) forces the rate of every nonvanishing positive-degree test to be strictly less than the input measure.
The choice \(\sigma=m(P_0)\) in (1) eventually applies with \(J=1\) to the hypothetical sequence.
The rate guaranteed by (1) then tends to zero.
Equations (1) and (2) require an independently supplied threshold and give no absolute positive lower bound on those records.

## Assessment history

### Decision mixed-separation

| Field | Value |
| --- | --- |
| date | 2026-12-31T05:29 |
| status | proved |
| reason | I adopt (1) through (27) under the displayed hypotheses after R3047 and R3048. I checked the triangular count of small tests, weighted losses from powering, the dimension and volume argument in a projected fibre and the use of the degree bound on components before choosing one nonzero evaluation. The same test works for all qualifying inputs for each fixed set of parameters. The degree bound is polynomial for a bounded cutoff and fixed threshold. With no cutoff the argument gives the stated larger degree. The rank obstruction on repeated records concerns this method and preserves the distinction between evaluation rank and actual nonvanishing. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1010 v6](#statement) | Mixed integer-valued tests separate all integral inputs above a prescribed truncated measure threshold, with polynomial degree for fixed cutoff and threshold. The unrestricted multiplicity case has a quasipolynomial estimate. |
| argument | [Parameters](#parameters) | Dimension and auxiliary degree. |
| argument | [Small tests](#space) | Counting pivots in a triangular basis. |
| argument | [Exponents](#primes) | A short list independent of the particular input. |
| argument | [Coincidences](#collisions) | Powering under a multiplicity cutoff. |
| argument | [Polynomial pairs](#derivatives) | Controlling the reduced denominator. |
| argument | [Boundary](#circle) | Uniform cost on the real compact set. |
| argument | [Common multiplier](#multiple) | Bounding the two products at the same time. |
| argument | [Orthogonal subspaces](#volume) | Projection and covolume identities. |
| argument | [Projection](#fibres) | Counting the integral points in the box over a complex quotient. |
| argument | [Polynomial identity](#equations) | Lower bound for the cost of the projected row space. |
| argument | [Common zeros](#components) | The bound on components in a fixed dimension. |
| argument | [Evaluation rank](#rank) | Translates and independent conditions on sums. |
| argument | [Separation](#uniform) | One sum of squares for the full input set. |
| argument | [All inputs](#cutoff) | Allowing a growing cutoff. |
| argument | [Repeated records](#repetitions) | The conditional rank limitation. |
| argument | [Degree cost](#limits) | The effect of higher derivatives and the remaining threshold. |
| dependency | [C1010 v2](Yin_C_G1010_v2.md#statement) | Trace convention and powered polynomial. |
| dependency | [C1010 v2](Yin_C_G1010_v2.md#roots) | Triangular order and the strict upper estimate. |
| dependency | [C1010 v2](Yin_C_G1010_v2.md#binomial) | Finite differences. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Integral normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Root sum with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| dependency | [Sha23](../audits/literature/Sha23/readme.md#polynomials) | Complex factorization and maximum modulus. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#symmetric) | Symmetric polynomials. |
| dependency | [Fuk19](../audits/literature/Fuk19/readme.md#edition) | Volume argument. |
| dependency | [Dus10](../audits/literature/Dus10/readme.md#prime-powers) | Prime sums. |
| dependency | [Mil22](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) | Degree of cyclotomic fields. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) | Conjugates and splitting fields. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#editions) | Integral monic factors. |
| dependency | [Kni14](../audits/literature/Kni14/readme.md#edition) | Gram identity. |
| dependency | [ND26 U004](../audits/literature/ND26/Yin_U004.md#nd26-u004-degree) | Hypersurface argument for the degree bound. |
| dependency | [Vak25](../audits/literature/Vak25/readme.md#edition) | Algebraic degree and components. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Height bound for the multiplicity cutoff. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record reduction. |
| dependency | [C1005 v2](Yin_C_G1005_v2.md#statement) | Specified calibration family. |
| dependency | [C1010 v3](Yin_C_G1010_v3.md#statement) | Small house restriction. |
| support | [MV226](../audits/literature/MV226/Yin_U001.md#mv226-graeffe-transform) | Attribution of the Landau bound proved directly. |
| support | [R3034](../audits/reviews/Yin_R_G3034_v1.md#finding) | Review scope for the trace results. |
| support | [R1890](../audits/reviews/Yin_R_G1890_v1.md#finding) | Review scope for the strict record reduction. |
| support | [R3020](../audits/reviews/Yin_R_G3020_v1.md#finding) | Review scope for the calibration. |
| support | [R3033](../audits/reviews/Yin_R_G3033_v1.md#finding) | Review scope for the small house restriction. |
| support | [R3033](../audits/reviews/Yin_R_G3033_v1.md#confirmation-of-the-source-clarification) | Attribution clarification. |
| review | [R3047](../audits/reviews/Yin_R_G3047_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3048](../audits/reviews/Yin_R_G3048_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-mixed-separation)
