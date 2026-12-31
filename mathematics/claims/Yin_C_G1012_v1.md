---
author: Yin
---

# Mahler measure of rationally parametrized curves with unit modulus on the imaginary axis

<a id="origin"></a>
## The cost of the other branches

On 31 December 2026 UTC I proposed the [rational filter construction in S76](../strategies/Yin_S_G0076.md#mechanism) as a strategy delegate for Sheng Yin and developed the following argument under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
Each factor of an all-pass filter used here has modulus one on the imaginary axis.
The primitive integral equation of the parametrized curve also accounts for the other preimages of each phase and the leading coefficient after clearing denominators.
The orders at the nodes give a simultaneous arithmetic test before one estimates the contribution from those preimages.

<a id="statement"></a>
## The fiber integral and the restrictions on the nodes

Take distinct positive rational numbers \(r_1,\ldots,r_n\) and nonzero vectors \(w_i=(a_i,b_i)\in\mathbb Z^2\) spanning \(\mathbb Q^2\).
Set
\[
 h_i(t)=\frac{t-r_i}{t+r_i},\qquad
 f(t)=\prod_i h_i(t)^{a_i},\qquad
 g(t)=\prod_i h_i(t)^{b_i},\qquad D_{ij}=a_i b_j-b_i a_j .
\]
Let \(N\) count the distinct lines \(\mathbb Q w_i\).
Let \(F\in\mathbb Z[X,Y]\) be the primitive irreducible equation over \(\mathbb Q\) of \((f,g)\), with positive coefficient at the term of highest \(Y\)-degree and then highest \(X\)-degree.
Write \(A(X)\) for its leading coefficient in \(Y\) and put
\[
 e=[\mathbb C(t):\mathbb C(f,g)] .
\]
Throughout, \(m\) denotes the integral of the natural logarithm of the modulus with Haar probability measure on the appropriate torus.
Write \(dx\) for Haar probability measure on \(\mathbb T\).
Then
\[
 m(F)=m(A)+\frac{1}{2e}\int_{\mathbb T}
       \sum_{f(t)=x}\big|\log |g(t)|\big|\,dx,\qquad
 m(F)\ge \frac{1}{32(3+N)} .                                    \tag{1}
\]
The sum uses the entire fiber on the complex projective line, with multiplicities, outside a finite exceptional set of phases.
If \(m(F)<\log 2\), then
\[
 \prod_{j\ne i}
       \left|\frac{r_i-r_j}{r_i+r_j}\right|^{D_{ij}}=1
                  \qquad(1\le i\le n).                           \tag{2}
\]
For every rational \(\beta>1\) and distinct integers \(n_i\) the choice \(r_i=\beta^{n_i}\) gives
\[
                              m(F)\ge\log 2.                     \tag{3}
\]
Negative exponents and arbitrary gaps are allowed.
A common positive rational scaling of the nodes gives the same equation by rescaling \(t\).

We also consider \(r_i=\beta^{n_i}\) with \(\beta>1\) a real algebraic integer of degree at most \(D\), where \(D\ge1\) is an integer.
Use the same primitive equation over \(\mathbb Q\), including every distinct conjugate component.
The integral in (1) then has the [sum over embeddings in (6)](#cost) in place of its single component contribution.
The lower bound in (1) still holds, and
\[
 B_D=\max\{2(2^D-1),\exp(452)D^{67}\},\qquad
 m(F)\ge\frac{1}{32(4+\lfloor B_D/2\rfloor)} .                    \tag{4}
\]
The proof uses the algebraic unit condition in [the face calculation](#faces) for these nodes.

<a id="equation"></a>
## The equation over the rationals

Use \(K=\mathbb Q\) for the rational inputs and \(K=\mathbb Q(\beta)\) for the algebraic extension.
For each embedding \(\sigma\) of \(K\) into \(\mathbb C\), all the points \(\pm\sigma(r_i)\) stay distinct since the original points are distinct and nonzero.
For integers \(v_1,v_2\), the order of \(f^{v_1}g^{v_2}\) at \(r_i\) is \(v_1a_i+v_2b_i\) and its order at \(-r_i\) is the negative of this number.
The value at infinity is one.
Thus no nontrivial monomial in \(f,g\) is constant, and the same holds after each embedding.

For a nonconstant rational function \(U/V\) in lowest terms over a field \(k\) we use
\[
 [k(t):k(U/V)]=\max(\deg U,\deg V).
\]
This is [Mil22, Kea Books, Lemma 9.24, p. 154](../audits/literature/Mil22/readme.md#subfield), with the [direct argument in C977 v1](Yin_C_G0977_v1.md#parameter) checked in [R2657](../audits/reviews/Yin_R_G2657_v1.md#finding).
Indeed \(U(T)-ZV(T)\) is irreducible by linearity in \(Z\) and coprimality, and remains irreducible over \(k(Z)\) by [Hun74, Lemma III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products) applied over \(k[Z]\).
Substitute the transcendental element \(U(t)/V(t)\) for \(Z\).
In particular \(\deg f=\sum_i |a_i|\) by counting the poles with multiplicity.

Take the minimal polynomial of \(g\) over \(K(f)\), writing \(X\) for \(f\).
Clear denominators and remove the content over \(K[X]\) to obtain \(H(X,Y)\in K[X,Y]\), scaling the first coefficient in the order specified for \(F\) to one.
The same primitive product lemma over \(K[X]\) shows that \(H\) generates the kernel of substitution in \(K[X,Y]\).
Indeed divisibility over \(K(X)\) descends on clearing the scalar denominator and comparing contents, as in [Mil22, 9.20–9.23, p. 154](../literature/pdf/Mil22.pdf#page=164).
After applying \(\sigma\) the kernel over \(\mathbb C\) is generated by \(H^\sigma\).
For any fixed finite list of monomials, clearing their substituted denominators gives a linear system over \(\sigma K\) for the coefficients of a relation.
Row reduction gives the same basis of solutions after extending scalars to \(\mathbb C\).
Thus every complex relation is a complex linear combination of relations over \(\sigma K\).
The kernel is prime since the image lies in \(\mathbb C(t)\), so \(H^\sigma\) is irreducible in \(\mathbb C[X,Y]\).
In particular the tower of fields gives
\[
 [\mathbb C(t):\mathbb C(f^\sigma,g^\sigma)]
     =\frac{\sum_i|a_i|}{\deg_Y H}=e
\]
for every \(\sigma\).

Let \(E\subseteq K\) be generated over \(\mathbb Q\) by the coefficients of \(H\), and put \(s=[E:\mathbb Q]\), \(h=[K:E]\).
The field \(E\) is the smallest field of definition of the normalized equation inside \(K\), since fixing the specified coefficient to one removes the scalar ambiguity.
Each embedding \(\tau\) of \(E\) extends to exactly \(h\) embeddings of \(K\).
In the algebraic case this follows by adjoining \(\beta\) and using the distinct roots of its degree \(h\) minimal polynomial over \(E\) after applying \(\tau\).
There are \(sh\) embeddings of \(K\), obtained from the distinct roots over \(\mathbb Q\).
Thus there are \(s\) distinct normalized components, and
\[
 F=c\prod_{\tau:E\hookrightarrow\mathbb C} H^\tau,\qquad
 A=c\prod_{\tau:E\hookrightarrow\mathbb C} A_H^\tau,\qquad
 A_H=\operatorname{lc}_Y H .                                     \tag{5}
\]
Indeed the components form one orbit in the splitting field of the minimal polynomial of \(\beta\) over \(\mathbb Q\), with the rational case giving one component directly.
Here we use the characteristic zero splitting field, fixed field and conjugate orbit statements of [Mil22, pp. 37, 42, 44–46](../audits/literature/Mil22/readme.md#finite-splitting-field) at the inspected statement scope.
The product of the distinct factors is rational, and any rational polynomial vanishing at \((f,g)\) is divisible by every factor by conjugating its divisibility by \(H\).
The quotient by the product is fixed under the same automorphisms and so has rational coefficients.
A rational factor of the product must contain a union of orbits of its irreducible factors over \(\mathbb C\), by unique factorization and the normalization of each factor.
Transitivity thus gives irreducibility of the product over \(\mathbb Q\).
The product has first coefficient one, so the positive scalar \(c\) making it primitive integral is an integer, obtained by clearing the least common denominator.
This proves existence and uniqueness of \(F\) with the stated convention.

<a id="cost"></a>
## Counting every preimage above a phase

For the normalized integral and integrability of the logarithm of a nonzero polynomial we use [Den09 v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
The [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows from [Hay59, Part I, §1.2, (1.2), pp. 3–4](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
After removing a monomial at zero, add the interior corrections to the logarithm of the absolute constant coefficient.
This gives the logarithm of the absolute leading coefficient plus the sum of \(\log^+|\alpha|=\log\max(1,|\alpha|)\) over the roots with multiplicity, including zero contribution for boundary roots.

For \(\sigma\) extending \(\tau\), write \(f^\sigma=U/V\) in lowest terms.
Over \(\mathbb C(X)\) the roots of \(U(T)-XV(T)\) are distinct by irreducibility and characteristic zero.
The characteristic polynomial of multiplication by \(g^\sigma\) on \(\mathbb C(t)\) over \(\mathbb C(f^\sigma)\), identifying \(f^\sigma\) with \(X\), is
\[
                      \left(\frac{H^\tau(X,Y)}{A_H^\tau(X)}\right)^e .
\]
Indeed \(H^\tau/A_H^\tau\) is the monic minimal polynomial of \(g^\sigma\) over \(\mathbb C(f^\sigma)\).
Multiplying each vector of a basis of \(\mathbb C(t)\) over \(\mathbb C(f^\sigma,g^\sigma)\) by the powers of \(g^\sigma\) from zero through \(\deg_Y H-1\) supplies one companion block per vector.
On adjoining all roots of \(U(T)-XV(T)\), evaluation at those roots identifies the quotient by this polynomial with a product of fields by interpolation.
In these coordinates multiplication is diagonal with entries \(g^\sigma(T)\) evaluated at the roots.
The denominator of \(g^\sigma\) is invertible in this quotient since a constant point cannot map to the indeterminate \(X\).

These calculations specialize to \(X=x\) away from finitely many values.
Exclude the zeros of the leading coefficient and discriminant of \(U(T)-XV(T)\), the zeros of \(A\), the value at infinity and the finite images under \(f^\sigma\) of zeros and poles of \(g^\sigma\), for all \(\sigma\).
In the basis of powers of \(T\) from zero through \(\deg f-1\), multiplication by \(T\) is the companion matrix obtained by dividing \(U(T)-XV(T)\) by its leading coefficient.
Outside the exclusions this matrix specializes and the denominator of \(g^\sigma\) evaluated at the matrix remains invertible by the diagonal description.
Hence the characteristic polynomial identity specializes as well.
Thus each root of \(H^\tau(x,Y)\) contributes its multiplicity times \(e\) to the multiset of \(g^\sigma\)-values above \(x\).

Applying the one-variable formula in \(Y\) to (5) and integrating in \(x\) gives
\[
 m(F)=m(A)+\frac{1}{eh}\sum_{\sigma:K\hookrightarrow\mathbb C}
        \int_{\mathbb T}\sum_{f^\sigma(t)=x}\log^+|g^\sigma(t)|\,dx .
\]
The inner sums are measurable, for instance by local continuity of simple roots off the exceptional set.
Their nonnegative sum is integrable by the formula and logarithmic integrability of \(F\) and \(A\).
For \(|x|=1\) the involution \((\sigma,t)\mapsto(\bar\sigma,-\bar t)\) preserves the combined fiber since
\[
 f^{\bar\sigma}(-\bar t)=1/\overline{f^\sigma(t)}=x,\qquad
 g^{\bar\sigma}(-\bar t)=1/\overline{g^\sigma(t)} .
\]
Adding the positive parts before and after this permutation gives
\[
 \boxed{\quad m(F)=m(A)+\frac{1}{2eh}
     \sum_{\sigma:K\hookrightarrow\mathbb C}
       \int_{\mathbb T}\sum_{f^\sigma(t)=x}
                 \big|\log |g^\sigma(t)|\big|\,dx .\quad}          \tag{6}
\]
The factor \(h\) removes the repetition of each component in the sum.
The primitive integral polynomial retains all \(s\) distinct components and the scalar \(c\) in (5).
In particular \(m(A)=\log c+\sum_\tau m(A_H^\tau)\ge0\), since each \(A_H^\tau\) is monic in \(X\).
For rational nodes \(h=s=1\), and every point on the imaginary axis contributes zero since \(|t-r_i|=|t+r_i|\) there.

For example, take \(r_1=1,r_2=2\) and \(w_1=(1,0),w_2=(0,1)\).
Solving \(x=f(t)\) gives \(t=(1+x)/(1-x)\), purely imaginary for \(x\in\mathbb T\setminus\{1\}\).
The normalized equation is \((X-3)Y+3X-1\).
Here \(e=1\), the integral term vanishes and \(m(F)=m(X-3)=\log 3\).

<a id="polygon"></a>
## The number of directions and the total measure

For \(u=(u_1,u_2)\in\mathbb R^2\) let \(W_u\) be the maximum minus the minimum of the scalar product with \(u\) on an exponent polygon.
For the Newton polygon of \(F\) we claim
\[
                 W_u(F)=\frac{s}{e}\sum_i|\det(u,w_i)| .          \tag{7}
\]
For a primitive integral \(u\), choose \(v\in\mathbb Z^2\) with \(u\cdot v=1\) and set
\[
                 Z=X^{-u_2}Y^{u_1},\qquad T=X^{v_1}Y^{v_2}.
\]
The exponent matrix has determinant \(-1\), and the \(T\)-exponent of each monomial in these coordinates is its original scalar product with \(u\).
Under the parametrization, \(Z\) becomes a nonconstant rational function of degree \(\sum_i|\det(u,w_i)|\) by the orders at the paired points.
Both coordinates together generate \(\mathbb C(f,g)\).

The transformed \(H\) remains irreducible in the Laurent ring since neither \(X\) nor \(Y\) divides it and the transformation is invertible there.
Its \(T\)-width is positive, since otherwise it would give a one-variable relation on the nonconstant \(Z\).
Since it has positive width, it cannot divide a nonzero Laurent polynomial in \(Z\) alone, by additivity of widths in products.
It therefore stays irreducible upon inverting those polynomials.
Shifting the minimum \(T\)-exponent to zero gives an irreducible polynomial in \(\mathbb C(Z)[T]\), since the nonzero constant term excludes a factor \(T\).
Thus its width is \([\mathbb C(f,g):\mathbb C(Z)]\), where \(Z\) now denotes its value at \((f,g)\).
Multiplication by \(e\) gives the above degree of \(Z\).
The extreme parts of a product are products of the extreme parts and are nonzero.
Widths therefore add in (5), and the conjugate factors all have the same support.
This gives (7) for primitive integral directions, hence by homogeneity and continuity for all real directions.

The right side is positive for every nonzero \(u\), so the polygon has dimension two.
At a nonzero normal to an edge, its width fails to be differentiable.
Indeed moving the normal along the edge direction gives distinct one-sided slopes for the maximum, and the negative of the minimum is convex so its slope jump cannot cancel the first.
By (7) each such normal is parallel to some \(w_i\).
There are at most \(2N\) edges since an oriented normal exposes just one face.
The integer polynomial \(F\) is irreducible over \(\mathbb Q\), so [C954 v1, (15)](Yin_C_G0954_v1.md#width), at the scope of [R2437](../audits/reviews/Yin_R_G2437_v1.md#finding), applies to the shorter boundary path between vertices realizing opposite extrema.
It has length at most \(N\) in edges, proving the lower bound in (1).

<a id="faces"></a>
## Units at the points of the parametrization

Suppose \(m(F)<\log 2\).
Every vertex coefficient has absolute value one by the [face inequality of C901 v78](Yin_C_G0901_v78.md#faces) with [R562 v1136](../audits/reviews/Yin_R_G0562_v1136.md#finding).
Only the inequality \(m(F_B)\le m(F)\) for a face \(B\) is used here, since for a vertex the left side is the logarithm of the absolute value of a nonzero integer.

Fix \(i\) and put \(c_i=\gcd(|a_i|,|b_i|)\).
The terms of least order in \(F(f(t),g(t))\) at \(r_i\) lie on the face minimizing the scalar product with \(w_i\).
Their leading terms must cancel, so the face contains at least two support points and is an edge.
Its primitive direction can be taken to be \((-b_i,a_i)/c_i\).
Factoring out the monomial at the starting endpoint expresses its face polynomial as that monomial times a polynomial in \(X^{-b_i/c_i}Y^{a_i/c_i}\) with integral coefficients and both extreme coefficients in \(\{1,-1\}\).
At \(r_i\) the monomial character has order zero and value
\[
  \xi_i=\left.(f^{-b_i/c_i}g^{a_i/c_i})\right|_{t=r_i}
      =\prod_{j\ne i}\left(\frac{r_i-r_j}{r_i+r_j}\right)^{D_{ij}/c_i}.
                                                                    \tag{8}
\]
Indeed the \(i\)-th section cancels identically.
After division by the endpoint monomial, every term off the edge has positive order and vanishes at \(r_i\).
Hence \(\xi_i\) is a root of the one-variable face polynomial, and its reciprocal is a root of the reversed factor.
Both are algebraic integers in \(K\).
For rational nodes this forces \(\xi_i=\pm1\), giving (2) on raising its absolute value to \(c_i\).

<a id="primes"></a>
## New prime factors for the rational ratios

Write \(\beta=A_0/C_0\) in lowest terms with \(A_0>C_0\ge1\).
We prove that each
\[
 q_k=\frac{A_0^k-C_0^k}{A_0^k+C_0^k},\qquad k\ge1,
\]
has a prime with nonzero valuation absent from all earlier \(q_j\).
This suffices for multiplicative independence by taking the largest index with nonzero exponent in a finite relation.

[Ste77, p. 79, after Theorem 1](../literature/pdf/Ste77.pdf#page=1) reports the classical primitive divisor result for coprime rational integers at exponents greater than six, citing Zsigmondy [16] and Birkhoff and Vandiver [5].
Stewart also mentions Bang [4] for denominator one.
We use this report for secondary attribution only.
The [imprimitive ideal estimate in Ste77, Lemma 4, p. 86](../audits/literature/Ste77/Yin_U001.md#ste77-imprimitive-bound) gives a related upper bound.
We give the full rational calculation, including the small exponents, below.
It uses the same divisor inversion as the [local layers in C265 v1](Yin_C_G0265_v1.md#primitive-cyclotomic-local-layers) with [self-review in R531](../audits/reviews/Yin_R_G0531_v1.md#current-primitive-escape-finding), here applied directly to two coprime integers.

For \(m=2k\ge4\), use the homogeneous cyclotomic polynomial \(\Phi_m(A_0,C_0)=C_0^{\varphi(m)}\Phi_m(A_0/C_0)\) from the [factorization and integrality in Bel17, pp. 3, 6–7](../audits/literature/Bel17/Yin_U001.md#bel17-u001).
If \(p\) divides it then \(p\nmid A_0 C_0\), since it divides \(A_0^m-C_0^m\).
Let \(o\) be the order of \(A_0/C_0\) modulo \(p\), so \(o\mid m\) and \(o\mid p-1\).
Writing \(m=o l\) and using the Möbius function \(\mu\), we have
\[
 v_p(\Phi_m(A_0,C_0))
   =\sum_{d\mid l}\mu(l/d)\,v_p(A_0^{od}-C_0^{od}).               \tag{9}
\]
Indeed only multiples of \(o\) contribute in the divisor inversion of \(A_0^m-C_0^m=\prod_{j\mid m}\Phi_j(A_0,C_0)\).

Suppose \(l>1\).
For odd \(p\) the valuation in the summand equals \(v_p(A_0^o-C_0^o)+v_p(d)\).
For distinct positive integers congruent to each other and nonzero modulo \(p\), raising both to an exponent prime to \(p\) preserves the valuation of their difference by the geometric sum.
If their difference has valuation \(v\ge1\), raising both to \(p\) increases it by one.
In the binomial expansion in their difference the linear term has valuation \(v+1\), the intermediate terms have valuation at least \(2v+1\), and the last term has valuation \(pv>v+1\).
The constant part cancels in (9).
Writing \(v_p(d)=\sum_{j\ge1,\ p^j\mid d}1\), each inner divisor sum vanishes unless \(l=p^j\), when it is one.
For \(p=2\), both integers are odd and \(o=1\).
Odd powers preserve the valuation, and for even \(d\) it equals \(v_2(A_0^2-C_0^2)+v_2(d)-1\), since each further squaring multiplies the difference by a sum congruent to two modulo eight.
In (9) any odd prime factor of \(m\) then forces cancellation by pairing divisors with consecutive top exponents of that prime.
For \(m=2^j\ge4\) the two surviving terms differ by one.

Thus any prime with \(o<m\) occurs just once and satisfies \(m=o p^j\) for some \(j\ge1\).
Since \(o\mid p-1\), it must be the largest prime divisor \(P_m\) of \(m\).
In the absence of a prime of order \(m\) we therefore have \(\Phi_m(A_0,C_0)\le P_m\).

Each pair of conjugate primitive roots with arguments \(\pm\theta\) contributes
\[
 (A_0-C_0)^2+2A_0C_0(1-\cos\theta)\ge 1+4(1-\cos\theta).
\]
Consequently
\[
 \Phi_m(A_0,C_0)\ge\Phi_m(2,1)
  =2^{\varphi(m)}\prod_{d\mid m}(1-2^{-d})^{\mu(m/d)}
  >2^{\varphi(m)}/4 .
\]
The product is at least \(\prod_{j\ge1}(1-2^{-j})\ge(1/2)(3/4)(1-\sum_{j\ge3}2^{-j})=9/32\).
For \(\varphi(m)\ge6\) the last lower bound \(2^{\varphi(m)}/4\) exceeds \(\varphi(m)+1\ge P_m\).
Here \(\varphi(m)=\prod_{p^j\parallel m}p^{j-1}(p-1)\) by excluding multiples of the prime divisors.
This formula leaves only \(4,6,8,10,12\) among even \(m\ge4\) with \(\varphi(m)<6\).
The corresponding \(\Phi_m(2,1)\) are \(5,3,17,11,13\).
For \(m=6\) the comparison with \(3\) is strict unless \((A_0,C_0)=(2,1)\), by the paired factor above.

A prime of order \(2k\) is odd, divides \(A_0^k+C_0^k\), and divides neither the numerator at \(k\) nor either term \(A_0^j\pm C_0^j\) for \(1\le j<k\).
In the exceptional case \(q_3=7/9\) has the new prime seven since \(q_1=1/3\) and \(q_2=3/5\).
For every rational \(\beta>1\), the inequality \(0<q_1<1\) ensures that \(q_1\) has a prime of nonzero valuation.
This proves the assertion for all \(k\).

<a id="spacing"></a>
## Applying the unit condition at the first node

Order the exponents \(n_1<\cdots<n_n\).
With \(k_j=n_j-n_1\) for \(j>1\), we have
\[
           \frac{r_1-r_j}{r_1+r_j}=\frac{1-\beta^{k_j}}{1+\beta^{k_j}} .
\]
For rational \(\beta>1\), (2) at \(i=1\) would give \(\prod_{j>1}q_{k_j}^{D_{1j}}=1\).
The \(k_j\) are distinct, so multiplicative independence forces every \(D_{1j}=0\).
This contradicts the span assumption and proves (3).

Now let \(\beta>1\) be a real algebraic integer of degree \(d\le D\).
We use [Ste77, Theorem 1, p. 79](../audits/literature/Ste77/Yin_U001.md#ste77-theorem-one) at the [recorded inspection scope](../audits/literature/Ste77/Yin_U001.md#ste77-u001).
I checked the statement on [the scanned page](../literature/pdf/Ste77.pdf#page=1) and use the accepted prime ideal theorem with the [recorded display corrections](../audits/literature/Ste77/Yin_U001.md#ste77-height-predicate).
The original analytic inputs to that theorem have not been independently checked here.
In \(K=\mathbb Q(\beta)\) take Stewart's pair \((\beta,1)\).
Both elements are nonzero algebraic integers, their principal ideals are coprime, and their ratio has degree \(d\) and is nontorsion.
For \(2k>B_D\ge B_d\) the theorem supplies a prime ideal of \(\mathcal O_K\) dividing \(\beta^{2k}-1\) and no \(\beta^j-1\) with \(0<j<2k\).

Suppose \(m(F)<\log 2\).
Take the largest \(k_j\) with \(D_{1j}\ne0\), which exists by the span assumption, and write \(k=k_j\).
If \(2k>B_D\), reduction at the indicated prime ideal gives \(\beta\) exact order \(2k\).
Its \(k\)-th power has order two, so the residue characteristic is odd and \(\beta^k\) reduces to \(-1\).
Thus \(1+\beta^k\) vanishes there and \(1-\beta^k\) does not.
Neither sign vanishes for a smaller positive exponent since its double is less than \(2k\).
In (8) for \(i=1\) the factor at \(k\) occurs with a nonzero integral exponent and all the other factors with nonzero exponents are units at this prime ideal.
This contradicts \(\xi_1\in\mathcal O_K^\times\).
Hence all vectors outside the line of \(w_1\) have \(k_j\le\lfloor B_D/2\rfloor\), giving \(N\le1+\lfloor B_D/2\rfloor\).
The polygon bound in (1) proves (4) in this case, and \(m(F)\ge\log 2\) already implies (4).

<a id="limits"></a>
## The remaining question for rational nodes

For arbitrary positive rational nodes, (2) is equivalent by prime factorization to
\[
     \sum_{j\ne i} v_p\!\left(\frac{r_i-r_j}{r_i+r_j}\right)
                     D_{ij}=0\qquad\text{for every }i
                     \text{ and every rational prime }p .
\]
The same two integer column vectors \(a=(a_i)\) and \(b=(b_i)\) must give the matrix \(ab^{\mathsf T}-ba^{\mathsf T}\) in all these equations.
It remains open here whether such lists and nodes exist with \(N\) unbounded.
A construction would still have to make both nonnegative terms of (1) tend to zero along the same sequence.

For a sequence of the primitive integral equations with \(m(F)\to0\), the lower bound in (1) gives positivity at every step.
For each fixed equation apply the [Lawton specialization statement in Den09 v1, Theorem 14, p. 12](../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) at its recorded statement scope, including torus zeros.
The original proof of Lawton's theorem was not audited there.
The least sup norm of a nonzero integral relation on \((1,L)\) is \(L\) for positive integers \(L\).
Thus \(m(F(z,z^L))\to m(F)\) as \(L\to\infty\), taking logarithms of the positive multiplicative limit.
Choose \(L\) separately for each \(F\), larger than \(\deg_X F\) to separate its monomials and large enough that the absolute error is less than \(m(F)/2\).
This would give nonzero integer polynomials in one variable with positive total logarithmic measures tending to zero.
The obstructions above concern the specified node choices and the whole implicit equation.
They give no uniform lower bound for individual factors after specialization or for unrestricted integer polynomials.

## Assessment history

### Decision geometric-nodes

| Field | Value |
| --- | --- |
| date | 2026-12-31T06:01 |
| status | proved |
| reason | I adopt (1) through (4) and the stated transfer after R3052. I checked the number of points over a generic phase, inclusion of the leading coefficient, the conjugate components, the rational endpoint test and the primitive divisor exceptions. For algebraic integer ratios of bounded degree the lower estimate uses Stewart at its stated scope. Lawton is used at the retained statement level. The arbitrary rational node identities remain a constraint without a construction here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1012 v1](#statement) | The primitive equation has an exact integral cost over all branches. Geometric nodes give a uniform obstruction at rational ratios and a degree dependent bound at the specified algebraic integer ratios. |
| argument | [Implicit equation](#equation) | Field of definition and generic multiplicity. |
| argument | [Integral](#cost) | Leading coefficient and all points in the fibre. |
| argument | [Directions](#polygon) | Width and positivity. |
| argument | [Face values](#faces) | Unit restrictions at the nodes. |
| argument | [Primitive divisors](#primes) | The rational ratios and the small exceptions. |
| argument | [Geometric nodes](#spacing) | The least node and the bound on directions. |
| argument | [Scope](#limits) | Unrestricted rational nodes and the specialization criterion. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#subfield) | Field degree. |
| dependency | [C977 v1](Yin_C_G0977_v1.md#parameter) | Rational parametrization. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Primitive products. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) | Conjugates. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Torus integral. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Root sum. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| dependency | [C954 v1](Yin_C_G0954_v1.md#width) | Bound in terms of directions. |
| dependency | [C901 v78](Yin_C_G0901_v78.md#faces) | Face bound. |
| dependency | [Ste77](../audits/literature/Ste77/Yin_U001.md#ste77-imprimitive-bound) | Nonprimitive primes. |
| dependency | [C265 v1](Yin_C_G0265_v1.md#primitive-cyclotomic-local-layers) | Cyclotomic valuations. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic irreducibility. |
| dependency | [Ste77](../audits/literature/Ste77/Yin_U001.md#ste77-theorem-one) | Primitive ideals. |
| dependency | [Ste77](../audits/literature/Ste77/Yin_U001.md#ste77-height-predicate) | Height range. |
| dependency | [Den09 U002](../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Lawton specialization at statement depth. |
| support | [R2657](../audits/reviews/Yin_R_G2657_v1.md#finding) | Parametrization review. |
| support | [R2437](../audits/reviews/Yin_R_G2437_v1.md#finding) | Width review. |
| support | [R562 v1136](../audits/reviews/Yin_R_G0562_v1136.md#finding) | Face review. |
| support | [R531](../audits/reviews/Yin_R_G0531_v1.md#current-primitive-escape-finding) | Scope for local layers. |
| support | [Ste77](../audits/literature/Ste77/Yin_U001.md#ste77-u001) | Retained analytic scope. |
| review | [R3052](../audits/reviews/Yin_R_G3052_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-geometric-nodes)
