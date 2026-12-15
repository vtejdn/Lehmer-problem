---
author: Yin
---

# Rationality and a Mahler gap from integrals of finite quadratic minima

A power series can have integer Laurent polynomial coefficients of unbounded degree in a growing list of variables.
At each finite order we allow a separate complex multiplier at every point of the coefficient torus and measure the squared coefficients of both the multiplier and the product.
A bounded integral of the logarithm of the minimum forces one short integer quotient for the entire series.
In particular its reduced denominator has zero logarithmic Mahler measure or a uniform positive lower bound.

For integer Laurent moments of complex exponentials the hypothesis follows from a bound on the **logarithmic** mean of the total variation and the mean sum of the positive logarithms of the radii.
The expansion angles can vary with the point of the torus.
This gives a condition on an integral matrix with oblique spectral projections and no symmetry hypothesis.

<a id="statement"></a>
## Finite quadratic minima

Let \(I\) be finite or countable, possibly empty, and put
\[
 R=\mathbb Z[X_i^{\pm1}:i\in I],\qquad
       F(z,X)=\sum_{n\ge0}q_n(X)z^n\in R[[z]],\qquad F\ne0 .
\]
Each Laurent polynomial has finite support and uses only finitely many variables.
Use probability Haar measure \(dx\) in the variables actually present at each finite stage.
Write \(m\) for the integral of the natural logarithm of the modulus of a nonzero Laurent polynomial in all its variables, as in [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a polynomial \(A\) let \(\ell(A)\) be the sum of absolute coefficients.

**Definition.**
For \(N\ge0\), set
\[
 \begin{split}
 E_N(x)^2&=\min_{\substack{b_0=1\\b_1,\ldots,b_N\in\mathbb C}}
       \sum_{n=0}^N\left(|b_n|^2+
                \left|\sum_{j=0}^n q_{n-j}(x)b_j\right|^2\right),\\
 H_N(F)&=\int\log E_N(x)\,dx .
 \end{split}                                                          \tag{1}
\]
The minimum is at least one.
It is attained uniquely since the Hermitian matrix of the form is the identity plus a positive semidefinite matrix.
The minimizing coefficients depend continuously on the data by solving the positive definite system for the last \(N\) coordinates.
Truncating any candidate shows that \(E_N\) and \(H_N\) are nondecreasing with \(N\), using dummy variables where necessary.

**Theorem.**
Suppose \(H_N(F)\le H\) for all \(N\).
There are nonzero \(A,B\in R[z]\) such that, for an absolute \(C>0\),
\[
 \begin{gathered}
     B F=A,\qquad
     \ell(A),\ell(B)\le L(H):=\exp(\exp(C(1+H))),\\
     \max(\text{absolute coefficients of }A,B)\le \exp(C(1+H)).
 \end{gathered}                                                        \tag{2}
\]
Thus only finitely many coefficient variables occur in the entire series.
In lowest terms \(F=P/D\) with \(P,D\in R[z]\) coprime and \(D(0,X)=1\).
There is a positive \(\delta(H)\) independent of \(I\) such that
\[
                     m(D)=0\quad\text{or}\quad m(D)\ge\delta(H).      \tag{3}
\]
Conversely, an identity \(DF=P\) with \(D(0,X)=1\) gives
\(H_N(F)\le\log\sqrt{\ell(D)^2+\ell(P)^2}\) for all \(N\).
Indeed use the truncated \(D\) in (1), noting that an evaluation of each coefficient is bounded by its coefficient length.
A bound for the degrees or the indices of the variables is not part of (2).

<a id="moments"></a>
### Consequence for complex bases and a disk measure

Now let \(I\) be finite, and allow \(F=0\) temporarily.
At almost every \(x\) suppose we have
\[
 q_n(x)=\sum_j w_j(x)\alpha_j(x)^n+\int_{|t|\le1}t^n\,d\sigma_x(t)
                           \qquad(n\ge0),                              \tag{4}
\]
where the list of distinct bases \(|\alpha_j(x)|>1\) is finite or countable, the weights are nonzero and \(\sigma_x\) is a finite complex Borel measure.
Use \(t^0=1\) at zero.
We require only that the two nonnegative functions
\[
   V(x)=\|\sigma_x\|_{\rm TV}+\sum_j|w_j(x)|,\qquad
   G(x)=\sum_j\log|\alpha_j(x)|
\]
be measurable and finite almost everywhere, and write \(\bar G=\int G(x)\,dx\).
Empty lists are permitted.
For each finite \(J\ge0\) we have
\[
        \int\log(1+V(x))\,dx\le J,\quad \bar G>0
                    \quad\Longrightarrow\quad \bar G\ge c(J)>0.       \tag{5}
\]
When \(0<\bar G<\infty\), \(F\ne0\) and the series satisfies (2) with \(H=\bar G+J+O(1)\).
The exterior list is then finite almost everywhere and \(\bar G=m(D)\).
Here and below the gaps are qualitative.
They refer to the full sum over distinct visible expanding bases, without dividing by the size of the list.

<a id="energy"></a>
## Real coefficient arrays with a separated first coefficient

Number the indices in \(I\) in a fixed order.
Let \(\Gamma=\mathbb Z\oplus\mathbb Z^{(I)}\), where the second group consists of finitely supported integer vectors.
Use the lexicographic order, comparing the power of \(z\) first.
Translation preserves the order.
Any nonzero series in \(R[[z]]\) has a first index, by first minimizing its power of \(z\) and then taking the least index of the finite nonempty support there.

We construct real arrays \(a,b\) on \(\Gamma\), zero at negative powers of \(z\), with
\[
 \begin{split}
      &\sum_{\gamma\in\Gamma}(|a_\gamma|^2+|b_\gamma|^2)\le2,\qquad
        b_\gamma=0\quad(\gamma<0),\qquad b_0\ge e^{-H},\\
      &a=bF .
 \end{split}                                                          \tag{6}
\]
In the last line the product is convolution.
Every coefficient uses a finite sum since the powers of \(z\) in \(b\) are nonnegative and each \(q_n\) is a Laurent polynomial.
There is no assertion of well-ordered support for the arrays.

Fix \(N\).
Let \(b_j^{(N)}(x)\), \(0\le j\le N\), be the minimizing coefficients in (1).
Because the \(q_n\) have real coefficients, uniqueness shows that evaluations at \(\bar x\) are conjugates of those at \(x\), and \(f(x)=-\log E_N(x)\) is a continuous real function with \(f(\bar x)=f(x)\).
Take a real trigonometric polynomial \(p\) having the same symmetry, with
\[
              \|p-f\|_\infty\le\tfrac14\log 2,\qquad
                         \int p=\int f .
\]
For example, convolve \(f\) with a product of the kernels \(M^{-1}|1+t+\cdots+t^{M-1}|^2\).
They have integral one and their mass outside any fixed neighborhood of the identity tends to zero, by the geometric series and a union bound over the finitely many coordinates.
Uniform continuity gives the approximation, also with \(p=f\) on the point torus.
Its Fourier coefficients are real and \(p_{-k}=p_k\).

On this finite torus put
\[
                  W(x)=\exp\left(p_0+2\sum_{k>0}p_k x^k\right),         \tag{7}
\]
using the order on \(\mathbb Z^{(I)}\).
Its modulus is \(e^{p(x)}\).
All its Fourier coefficients are real, vanish at strictly negative indices, and its constant coefficient is \(e^{p_0}\).
This follows from the uniformly absolutely convergent exponential series since a nonempty sum of strictly positive indices is strictly positive.
Multiply both the minimizing list and its product list through \(N\) by this same \(W\).
Take the Fourier coefficients in \(x\) of each entry to obtain the arrays \(b^{[N]},a^{[N]}\), extended by zero at unused indices.
They are real by conjugation symmetry.
Their combined squared sum is at most
\(\int |W|^2 E_N^2\,dx\le\sqrt2\) by orthogonality, projecting first onto arbitrary finite sets of characters.
Through power \(N\) we have \(a^{[N]}=b^{[N]} F\) since multiplication by each \(q_n\) is a finite convolution.
At power zero the first list equals \(W\), so its constant coefficient is \(e^{-H_N(F)}\ge e^{-H}\), with no negative frequencies there.

Take a subsequence along which every coordinate of the two arrays converges.
This exists by countability and the uniform bound.
Passing to finite subsums of squared coefficients and to the finite convolution identities proves (6).

<a id="separation"></a>
### Separation in every direction of the exponent group

For \(U,V\in R[z]\), if \(FU+V\ne0\), some coefficient of \(aU+bV\) has magnitude at least \(e^{-H}\).
Indeed it equals \(b(FU+V)\) as an array, and at the first index of \(FU+V\) the only contribution comes from \(b_0\) times a nonzero integer.
Both the order and the full coefficient integrality matter here.
This is the analogue of [the scalar separation in C147 v199](Yin_C_G0147_v199.md#separation).
There is no projection onto a finite set of directions in the coefficient ring.

<a id="digits"></a>
## The short integer relation

We detail the group version of the [translate selection](Yin_C_G0147_v203.md#shifts) and [rounding argument](Yin_C_G0147_v203.md#rounding) of C147 v203 to keep the size bound independent of the number of variables.
Put \(w(\gamma)=a_\gamma^2+b_\gamma^2\), of total mass at most two.
For \(0<\epsilon\le1/2\) take \(D_1=\lceil 2/\epsilon\rceil,\ J_1=2D_1+2\).
There are nonempty finite \(S,T\subset\Gamma\), with nonnegative first coordinate on \(S\), such that
\[
 |T|\le\tfrac32|S|,\qquad
 \log|S|\ll\epsilon^{-2}\log(2/\epsilon),\qquad
 \sum_{s\in S}w(x-s)\le\epsilon\quad(x\notin T).                      \tag{8}
\]
To see this, for a list of \(l\) generators in \(\Gamma\) let \(B_k\) consist of all linear combinations with integer coefficients from \([-k,k]\).
Start with the empty list and \(k=1\), so \(B_k=\{0\}\).
Maintain \(l\) disjoint sets of mass greater than \(\epsilon\) in \(B_k\), giving \(l\le D_1\).
Two translates of an integer interval of radius \(J_1 k\) cover the interval of twice that radius.
Taking images of boxes yields \(|B_{2J_1 k}|\le2^l|B_{J_1 k}|\).
Since \((3/2)^{J_1}>2^{D_1}\), some \(J_1\le j<2J_1\) gives \(|B_{(j+1)k}|\le (3/2)|B_{jk}|\).
Try \(S=B_{jk}\), \(T=B_{(j+1)k}\).
If the last inequality in (8) fails at \(x\notin T\), the new heavy set \(x-S\) misses \(B_k\).
Adjoin \(x\) to the generators and replace \(k\) by \((2J_1+1)k\), enclosing all the recorded sets.
There are at most \(D_1\) additions.
At termination \(k\le(2J_1+1)^{D_1}\) and \(|S|\le(4J_1 k+1)^{D_1}\), giving (8) after a common translation in the first coordinate of \(S,T\).

Use \(q=e^{-H}/4\).
For a real linear combination of independent uniform integer digits in \([-M,M]\) with sum of squared weights \(v\le2\), the integer from dividing by \(q\) and rounding to nearest has Shannon entropy bounded by both
\[
              \log(M/q)+C_1,\qquad C_2(M/q)^4v^{3/2} .                \tag{9}
\]
These are [C147 v203, (3)](Yin_C_G0147_v203.md#rounding) for \(M\ge2\) with absolute constants and a fixed tie rule.
Take \(M=\lceil e^{C_3(1+H)}\rceil\) with \(C_3\) sufficiently large that
\[
             \tfrac32(\log(M/q)+C_1)+1<2\log(2M+1).
\]
Choose \(\epsilon=c_1(q/M)^8\le1/2\) for a sufficiently small absolute \(c_1>0\) to ensure \(2C_2(M/q)^4\sqrt{\epsilon}\le1\).

Choose two polynomials \(U,V\) on the support \(S\) from (8) with \(2|S|\) independent digits as above.
Round each coefficient of \((aU+bV)/q\).
Only finitely many output indices can be nonzero after rounding, since there are finitely many inputs and the arrays for each input are square summable.
At \(x\) the sum of squared weights is \(v_x=\sum_{s\in S} w(x-s)\le2\), and \(\sum_x v_x\le2|S|\).
By entropy subadditivity as in [C147 v199](Yin_C_G0147_v199.md#collision), using the first bound of (9) on \(T\) and the second elsewhere, the entropy of the list is at most
\[
   |T|(\log(M/q)+C_1)+C_2(M/q)^4\sqrt\epsilon\sum_x v_x
                           < 2|S|\log(2M+1).
\]
Thus two distinct inputs have the same list, as the right side is the input entropy.
For their difference \(U',V'\), every coefficient of \(aU'+bV'\) has magnitude at most \(q\).
Separation gives \(FU'+V'=0\), and both differences are nonzero since the series ring is a domain and \(F\ne0\).
Take \(A=-V'\), \(B=U'\).
The bounds \(2M\) on each coefficient and \(2M|S|\) on each length give (2) by (8).

<a id="reduction"></a>
## Normalizing the denominator

The finite set of variables in \(A,B\) suffices for \(F\).
Indeed factor off the smallest power of \(z\) in \(B\), which also divides \(A\), and divide the two polynomials as series over the rational function field in that finite set.
Uniqueness gives the original \(q_n\), since the Laurent polynomial ring embeds in the field of fractions.
A Laurent polynomial in the whole list lying in that smaller field has no terms involving other variables, by independence after clearing its denominator.

Work from now on in this finite coefficient ring \(R_0\).
It is a unique factorization domain, as is \(R_0[z]\), by [Gauss's lemma and localization as in v1](Yin_C_G0934_v1.md#identity).
Cancel the gcd of \(A,B\), obtaining \(DF=P\) with \(D,P\in R_0[z]\) coprime.
This also gives coprimality upon adjoining further coefficient variables, since a prime element stays prime in a Laurent extension by the quotient domain test.
No irreducible of \(R_0\) divides every coefficient of \(D\), since it would also divide every coefficient of \(P\).
The polynomials are coprime over the fractional coefficient field by Gauss's lemma.
Clearing a Bézout identity in \(z\) gives \(UP+VD=c\) with \(U,V\in R_0[z]\) and \(0\ne c\in R_0\).
We have
\[
                       D(UF+V)=c.
\]
For each prime factor of \(c\), the reduction of \(D\) is nonzero and the series ring over the resulting quotient domain is a domain.
Therefore all coefficients of \(UF+V\) are divisible by the prime.
Cancel one factor and repeat with multiplicity to obtain \(1/D\in R_0[[z]]\).
Thus the constant \(D(0,X)\) is a unit.
It is a signed monomial by the widths of a product in each variable and the units of \(\mathbb Z\).
Multiplying \(D,P\) by its inverse normalizes it to one.
This is the coefficient ring version of the [denominator normalization of C147 v201](Yin_C_G0147_v201.md#poles).
This conclusion is a case of Chabert's result as stated by [Berstel and Reutenauer, Chapter 7, Theorem 1.5(i)–(ii), printed pp. 123–124](../literature/pdf/BR10.pdf#page=135).
The [source check in R1939](../audits/reviews/Yin_R_G1939_v1.md#finding) gives the attribution for the completely integrally closed coefficient ring.
The prime cancellation above proves the needed normalization directly.

<a id="gap"></a>
## Keeping the denominator under specialization

Let \(r\) be the number of coefficient variables now used, writing them as \(X_1,\ldots,X_r\).
For positive integers \(k\) specialize
\[
         z=t^{k^{r+1}},\qquad X_i=t^{k^{i-1}}\quad(1\le i\le r),
                                                                         \tag{10}
\]
with no coefficient substitutions when \(r=0\).
Use subscripts \(k\) for the corresponding Laurent polynomials in \(t\).
No nonzero integer relation of bounded size persists for large \(k\), since each fixed nonzero vector would give a nonzero polynomial in \(k\).
This also ensures that all of the fixed nonzero Laurent polynomials used here remain nonzero for large \(k\).
The normalized \(D_k\) is an ordinary polynomial with constant term one, since every monomial of \(D-1\) has strictly positive power of \(z\).
We have
\[
           m(D_k)\longrightarrow m(D),\qquad
           \int_{\mathbb T}\log\max(|P_k|,|D_k|)\le\log L(H).          \tag{11}
\]
For the limit use the [Lawton statement in Den09, Theorem 14](../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) after a monomial shift, or invariance under powering for \(r=0\).
For the inequality write \(A=P C_0,\ B=D C_0\) with a nonzero integral Laurent factor \(C_0\).
Then \(m((C_0)_k)\ge0\), and both \(A_k,B_k\) are bounded by \(L(H)\) on the circle.

For large \(k\), \(P_k,D_k\) have no common nonzero root that is not a root of unity.
For \(r=0\) this follows from coprimality.
Otherwise their unspecialized common zeros on the algebraic torus lie in finitely many components of codimension at least two over \(\overline{\mathbb Q}\).
Indeed a common hypersurface factor over the algebraic closure would give one over \(\mathbb Q\) by multiplying its distinct normalized conjugates, contradicting coprimality after Laurent monomials have been discarded.
This is the [codimension argument in C147 v154](Yin_C_G0147_v154.md#descent).
For a common nontorsion root \(\alpha\) after specialization, the point consisting of its powers in (10) would lie on such a component.
The [bounded character theorem of Bombieri, Masser and Zannier in C345 v236](Yin_C_G0345_v236.md#source) would give a nonzero bounded integer relation on the vector in (10).
The bound can depend on the fixed pair and its components.
We need the uniformity in \(H\) only in (11) and the following one-variable estimate.

Multiply \(P_k\) by a power \(t^l\) to clear any negative exponents.
The rational function \(t^lP_k/D_k\) has integer Taylor coefficients at zero.
It has pole sum \(\sum_b\log(1/|b|)=m(D_k)\) over the open disk with multiplicity, since \(D_k(0)=1\) and no interior pole cancels, by Jensen's formula.
Its characteristic at every radius \(\rho<1\) avoiding pole moduli is at most \(\log L(H)\).
Indeed the pole term is the mean of \(\log|D_k(\rho t)|\), so adding the mean of the positive logarithm of the quotient gives the mean of
\(\log\max(|(\rho t)^lP_k(\rho t)|,|D_k(\rho t)|)\).
This is bounded by the boundary mean in (11).
To see monotonicity directly, first write this new mean as the double integral of
\(\log|(\rho t)^lP_k(\rho t)+Y D_k(\rho t)|\) with \(|Y|=1\) by the linear factor formula.
For each fixed \(Y\) except possibly one making the polynomial identically zero, its mean in \(t\) is nondecreasing by the ordinary polynomial root formula on increasing radii.
The double logarithms are integrable by [v1, scalar proof](Yin_C_G0934_v1.md#scalar).
At the boundary \(|t^l|=1\).

Use the [one-variable pole estimate of C147 v201, (2)–(3)](Yin_C_G0147_v201.md#poles) at \(\log L(H)\).
It gives \(m(D_k)=0\) or \(m(D_k)\ge\delta(H)>0\) with the same bound for all sufficiently large \(k\).
The limit in (11) proves (3).

<a id="transform"></a>
## From the angular data to the finite minima

For (5) suppose \(0<\bar G<\infty\), the infinite case being immediate.
Fix any point satisfying the assumptions of (4), suppressing \(x\).
The germ of \(F\) is the sum of the Cauchy kernels
\[
           \int\frac{d\sigma(t)}{1-tz}+\sum_j\frac{w_j}{1-\alpha_j z}.
\]
It converges near zero since \(|\alpha_j|\le e^G\).
It extends meromorphically to the disk with exactly the indicated simple poles, by the [transform argument of C147 v201](Yin_C_G0147_v201.md#transform).
In particular \(F\) cannot be the zero series since the integrated expansion is positive.

At each radius \(\rho<1\) avoiding pole moduli that same argument, which does not use integer coefficients in its analytic estimate, gives
\[
   \sum_{|b|<\rho}\log(\rho/|b|)
    +\int_{\mathbb T}\log^+|F(\rho t,x)|\,dt
       \le G+2\log(1+(1+8\sqrt2)\sqrt V)=:T(x).                       \tag{12}
\]
Here \(b\) ranges over the poles with multiplicity.
In particular \(T(x)\le G(x)+\log(1+V(x))+2\log(2+8\sqrt2)\).
The displayed bound counts one term per distinct visible expanding base.
It does not use the sum of the absolute logarithms of all the disk nodes.

For clarity, the following step recovers coefficients at the original radius in (1).
As in [the radial construction of C147 v201](Yin_C_G0147_v201.md#poles), take the finite Blaschke product \(I_\rho\) with zeros \(b/\rho\) at the enclosed poles and with positive value at zero.
Divide it by the exponential of the analytic Poisson integral of the continuous function \(\log^+|F(\rho t,x)|\), using real value of the integral at zero.
The resulting \(B_\rho\) and \(A_\rho=B_\rho F(\rho\,\cdot,x)\) are analytic in the disk and bounded there by one.
Indeed the Blaschke zeros cancel the poles, and the moduli at the boundary are at most one by the continuous boundary values of the real Poisson integral.
The maximum modulus bound follows on circles tending to the boundary.
Their squared Taylor coefficient sums are each at most one by orthogonality on increasing radii.
Moreover \(B_\rho(0)\ge e^{-T(x)}\) by (12).
Take a sequence of such radii increasing to one and pass to limits of the Taylor coefficients through \(N\) along a subsequence.
The product identities pass to the original \(q_0(x),\ldots,q_N(x)\).
Dividing by the limiting constant of \(B_\rho\) gives a candidate in (1), so
\[
                     \log E_N(x)\le T(x)+\tfrac12\log 2 .
\]
This construction is pointwise.
Only the continuous minima in (1) and the given measurable bounds enter the integration.
Thus (2) holds with
\(H=\bar G+J+2\log(2+8\sqrt2)+\tfrac12\log 2\).

Since \(P,D\) are coprime over the fractional coefficient field, outside a null set their specializations at \(x\) have no common root in \(z\), by the cleared Bézout identity.
The normalized denominator always has constant one.
For almost every \(x\), the meromorphic function just considered and \(P(z,x)/D(z,x)\) agree by their common germ.
There can therefore be only finitely many exterior bases and \(m_z(D(z,x))=G(x)\) by the root formula inside the circle.
Integrating proves \(m(D)=\bar G\).
For \(0<\bar G\le1\) the bound on \(H\) can be taken with \(1\) replacing \(\bar G\), so (3) gives (5) after taking the smaller of one and the resulting positive constant.

<a id="matrices"></a>
## A test on an integral matrix with arbitrary complex spectrum

Let \(I\) be finite and \(A\in M_d(R)\) be diagonalizable at almost every point of the torus.
For each such \(x\) write \(E_\lambda(x)\) for the spectral projection for a distinct eigenvalue \(\lambda\), along all the other eigenspaces.
For a coordinate \(1\le i\le d\), put
\[
             W_i(x)=\sum_\lambda |(E_\lambda(x))_{ii}|.
\]
These functions are measurable.
One can partition by the multiplicities of the distinct roots, locally label them on each stratum by disjoint disks and use
\(E_\lambda=\prod_{\xi\ne\lambda}(A-\xi I)/(\lambda-\xi)\).
The strata are Borel since the number of distinct roots is lower semicontinuous by the [disjoint disk argument of v3](Yin_C_G0934_v3.md#proof), and on each stratum with fixed number the multiplicities are locally constant.

Consider either of the polynomials
\[
  P_0(z,X)=\det(I-zA),\qquad
  P_1(z,X)=\det((1+z^2)I-zA).
\]
For \(P_0\) call an eigenvalue expanding if \(|\lambda|>1\).
For \(P_1\) use the condition that \(z^2-\lambda z+1\) has a root of modulus greater than one.
For the chosen polynomial suppose that on a set of positive measure coordinate \(i\) sees some expanding eigenvalue, meaning \((E_\lambda)_{ii}\ne0\) there.
Then
\[
   \int\log(1+W_i(x))\,dx\le J
                 \quad\Longrightarrow\quad m(P_b)\ge c(J+\log2),
                                \qquad b\text{ as chosen}.            \tag{13}
\]
Indeed use the Laurent polynomial moments \((A^n)_{ii}\) or \((C_n(A))_{ii}\) with \(C_n(t+t^{-1})=t^n+t^{-n}\), respectively, including \(C_0=2\).
They have the representations of [C917 v224](Yin_C_G0917_v224.md#matrix) at each such point, with the actual projections just specified.
For the first polynomial use the nodes \(\lambda\), and for the second use both lifted roots, repeating a double root.
Equal nodes are combined, and the disk nodes contribute a measure of variation bounded by the sum of absolute weights there.
The total variation including exterior weights is at most \(2W_i\).
At an expanding eigenvalue there is no cancellation between lifts from distinct eigenvalues, as a lift determines \(\lambda\).
The visible sum of logarithmic radii is positive on the specified set and is at most the fibre measure by the root formula, with all multiplicities of the determinant retained.
The integrals are finite for the logarithmic radii by logarithmic integrability of the determinant.
This proves (13).
If \(m(P_b)>0\), some such coordinate exists, since the trace of each spectral projection equals its positive rank.

In particular it suffices to have a measurable pointwise similarity \(A=S^{-1}NS\) to a normal matrix with
\(\int\log(1+\|S\|_{\rm op}\|S^{-1}\|_{\rm op})\,dx\le J\).
In fact if \(\Pi_\lambda\) are the orthogonal spectral projections of \(N\), then
\[
  \sum_\lambda |e_i^*S^{-1}\Pi_\lambda S e_i|
       \le \|(S^{-1})^*e_i\|\,\|S e_i\|
       \le \|S^{-1}\|_{\rm op}\|S\|_{\rm op}
\]
by orthogonality and Cauchy–Schwarz.
For this application neither a rational similarity nor a pointwise uniform bound on it is required.

<a id="transfer"></a>
### A transfer keeping the full polynomial

Let \(P\) be monic reciprocal irreducible of degree \(d\) with \(P(0)=1\) and \(m(P)>0\).
Let \(T\) be the matrix of multiplication by the class of \(t\) in the power basis modulo \(P(t)\).
Its characteristic roots are the distinct roots \(\alpha\) of \(P\) by evaluation at the roots and interpolation.
It is integral with integral inverse since \(P(0)=1\).
Take \(A(X)=XT+X^{-1}T^{-1}\) with one independent variable.
It is diagonalizable on the same eigenbasis, with distinct eigenvalues for almost every \(X\) since any equality for two different roots is a nontrivial Laurent equation.
We have
\[
 \begin{split}
 \det((1+z^2)I-zA(X))&=\prod_\alpha(1-zX\alpha)(1-z/(X\alpha))\\
                     &=P(zX)P(z/X),\\
                  m(P_1)&=2m(P).
 \end{split}                                                          \tag{14}
\]
Here reciprocity identifies both products and integration in \(z\) gives the measure.
Thus the independent variables themselves do not force a loss for general integral matrices.

For this matrix, \(W_i\) is the sum of the absolute diagonal projection entries for \(T\) almost everywhere.
In particular the first coordinate weight at \(\alpha\) is the constant coefficient of
\(P(t)/((t-\alpha)P'(\alpha))\), since that polynomial represents the projection of the constant one.
It is \(-1/(\alpha P'(\alpha))\ne0\).
There is no uniform upper estimate for \(W_i\) supplied by (14).
A transfer producing a bounded integral in (13) on even one seeing coordinate of some realization with \(0<m(P_b)\to0\) would exclude a hypothetical shrinking sequence for those inputs.
For the fixed power basis in (14) the projection question is already subject to the [full orbit obstruction of C904 v205](Yin_C_G0904_v205.md#statement).
Changing the basis or adding neutral factors must preserve both the polynomial and the actual Laurent moment integrality being used.

<a id="origin"></a>
## Provenance and source scope

This is a deduction by the coordinating researcher for Sheng Yin on 2026-12-15T17:59 UTC for [G0001](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace), its [joint contract](../tasks/Yin_T_G0002_v1.md#contract) and the [independent-variable question in S1](../strategies/Yin_S_G0001.md#adaptive-allocation).
The [finite-dimensional positive calculation of v4](Yin_C_G0934_v4.md#matrix) motivates the question of removing the real-rate restriction.
The proof of (2)–(5) does not assume v4.
The denominator in (3) measures the sum of visible logarithmic radii, while [v4, (2)](Yin_C_G0934_v4.md#statement) bounds the mean upper rate in a positive mixture, even with nonatomic expanding data.
Here integrality of each Laurent polynomial is used coefficient by coefficient, consistent with the [limitation on rational observations in C910 v16](Yin_C_G0910_v16.md#statement).

The univariate antecedents are [Cantor's bounded characteristic theorem, p. 365](../audits/literature/Can63/Yin_U001.md#cantor-rationality) and the [uniform pole and moment result in C147 v201](Yin_C_G0147_v201.md#decision-total-expansion).
For comparison the [ordered compact group argument in C147 v197](Yin_C_G0147_v197.md#limit) also uses real Fourier arrays with no negative frequencies.
Here the finite minimum and the phase choice (7) keep a first coefficient in all the Laurent directions without an analytic extension in those variables.
The bounds on the presentation adapt [C147 v203](Yin_C_G0147_v203.md#decision-quantitative-pair) with the same digit estimates.
The [bounded character input](Yin_C_G0345_v236.md#decision-sparse-reciprocal-templates-reviewed) uses BMZ07, Theorem 4.1, pp. 20–21, with the torsion twists equal to one, at the scope of [R562 v236](../audits/reviews/Yin_R_G0562_v236.md#finding).
These inputs are used at their recorded scopes, without a new proof audit of the source literature.
Neither the finite minimum bound for an unrestricted realization nor the unrestricted Lehmer conclusion is established here.

## Assessment history

### Decision finite-quadratic-minima

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:19 |
| status | proved |
| reason | The common Fourier phase preserves a nonzero initial coefficient in every Laurent direction. The entropy estimate yields a finite integer relation, and large specializations retain the full denominator pole sum. The exact transfer (14) still requires a bound on a visible projection or another realization. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Finite minima](#statement) | The finite quadratic minima, (2)–(3), the converse, [complex moment assertion](#moments) at the stated logarithmic variation budget, [both matrix tests](#matrices) and [the transfer](#transfer) for integral input. |
| argument | [Moment statement](#moments) | All of (4)–(5), measurability, empty and countable lists, finite expansion consequences under the stated budget. |
| argument | [Real arrays](#energy) | Finite systems, symmetry, mean-preserving approximation, (6)–(7), energy, countable extraction and convolution. |
| argument | [Separation](#separation) | Full exponent order and first surviving integer in every polynomial combination. |
| argument | [Short relation](#digits) | Box selection, (8)–(9), entropy deficit, nonzero differences and absolute constants. |
| argument | [Reduction](#reduction) | Finite variables, coprimality after extension, prime powers, inverse series and signed monomial unit. |
| argument | [Specialization](#gap) | Both parts of (11), (10) in all dimensions, common roots, characteristic, one-variable gap and limit. |
| argument | [Moment argument](#transform) | Pole identification, (12), coefficient limits at the original radius, almost-everywhere specialization and uniformity in (5). |
| argument | [Matrix tests](#matrices) | Both determinants, strata, all moments, multiplicities, visibility, (13) and measurable normal similarity. |
| argument | [Power basis](#transfer) | Integral reciprocal input, both factors in (14), their full measures, projection entries and obstruction. |
| argument | [Scope and attribution](#origin) | Antecedents, comparison roles, coefficient information, source limits and scope relative to G0001. |
| dependency | [Scalar separation](Yin_C_G0147_v199.md#separation) | Real lists and first surviving coefficient, compared with the group argument. |
| dependency | [Digit moments](Yin_C_G0147_v199.md#entropy) | Gaussian comparison, centering, variance, fourth moment and rounding with ties. |
| dependency | [Collision](Yin_C_G0147_v199.md#collision) | Product of marginals, entropy deficit, tail restoration in v201 and exactness. |
| dependency | [Translate selection](Yin_C_G0147_v203.md#shifts) | Box cover, disjoint masses, termination, size and translation in (2). |
| dependency | [Rounding](Yin_C_G0147_v203.md#rounding) | Both estimates in (3), absolute choices and joint entropy for the entire rounded list. |
| dependency | [Quantitative selection](Yin_C_G0147_v203.md#decision-quantitative-pair) | Scope of the Haar convention, digit estimates and R1480. |
| dependency | [Pole estimate](Yin_C_G0147_v201.md#poles) | Full (2)–(3), radial pairs, integer relation, normalized denominator and fixed-support gap. |
| dependency | [Scalar transform](Yin_C_G0147_v201.md#transform) | Simple poles, reflected kernels, positive pieces and the half-power bound without pointwise integrality. |
| dependency | [Pole selection](Yin_C_G0147_v201.md#decision-total-expansion) | Selected proof, dependencies and R1477. |
| dependency | [Common factors](Yin_C_G0147_v154.md#descent) | Geometric coprimality and the finite descent through the bounded terminal residual pair. |
| dependency | [Bounded character](Yin_C_G0345_v236.md#source) | BMZ07 Theorem 4.1 on each geometric component with torsion twists one. |
| dependency | [Character selection](Yin_C_G0345_v236.md#decision-sparse-reciprocal-templates-reviewed) | Bounded character and descent evidence in R562 v236. |
| dependency | [Laurent logarithms](Yin_C_G0934_v1.md#scalar) | Null sets, integrability over complex coefficients, integral nonnegativity and quadratic recurrence. |
| dependency | [Factorization](Yin_C_G0934_v1.md#identity) | Polynomial unique factorization, Laurent localization, units and exponent widths. |
| dependency | [Root continuity](Yin_C_G0934_v3.md#proof) | Strict disk comparison, multiplicities and continuity at collisions with fixed leading coefficient. |
| dependency | [Spectral identities](Yin_C_G0917_v224.md#matrix) | Oblique idempotents, reversal for the first determinant, both lifts for the second and total multiplicities. |
| dependency | [Trace recurrence](Yin_C_G0917_v209.md#moments) | Initial values and integral recurrence giving the reciprocal powers. |
| dependency | [Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Preprint §1, pp. 1–2, Haar probability, leading coefficient, Jensen and Laurent shifts. |
| dependency | [Lawton coverage](../audits/literature/Den09/Yin_U002.md#den09-u002) | Edition, reading depth and exclusion of unrelated determinant issues. |
| dependency | [Lawton limit](../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14 for fixed Laurent polynomials with possible torus zeros and the supremum norm of relations. |
| dependency | [Centered Jensen formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), center value one, disk multiplicities and circle zeros. |
| dependency | [Fixed support](../audits/literature/DS17/Yin_U001.md#ds17-u001) | Nonzero integral completion at bounded support in one variable and monomial case. |
| dependency | [Character statement](../literature/pdf/BMZ07.pdf#page=20) | Published pp. 20–21, ambient dimension, field, twists, nonzero character and dependence only on the variety. |
| dependency | [Gauss's lemma](../literature/pdf/Hun74.pdf#page=188) | Printed pp. 162–164, III.6.11–13 on primitive products, associates and passage to the fraction field. |
| dependency | [Polynomial rings](../literature/pdf/Hun74.pdf#page=190) | Theorem III.6.14, unique factorization before inversion of variables. |
| dependency | [Bézout](../audits/literature/Hun74/Yin_U007.md#hun74-principal-ideals) | Polynomial division over the fraction field, III.3.9 and III.3.11. |
| dependency | [Blaschke convention](../audits/literature/Smy71/Yin_U001.md#smy71-inner-products) | Factors, empty product and boundary modulus only. |
| dependency | [Continuous data](../literature/pdf/ABR01.pdf#page=20) | Printed pp. 12–15, (1.15)–(1.16), Theorem 1.17 and Proposition 1.20 for the real boundary extension. |
| dependency | [Tonelli](../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15, pp. 200–201, both orders for nonnegative Borel parts on finite tori. |
| dependency | [Fubini](../literature/pdf/Tao11--author-preliminary.pdf#page=220) | Theorem 1.7.21, pp. 204–205, absolute integrability and duplicated order in (iii). |
| dependency | [Disk counts](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 with strict boundary inequality and multiplicity. |
| dependency | [Symmetric case](../audits/literature/Bin22/Yin_U001.md#bin22-u001) | Recorded real case and lecture identification only. |
| dependency | [Hermitian decomposition](../literature/pdf/Bin22.pdf#page=1) | Lecture of 27 October 2022, §1, unitary resolution for the commuting Hermitian parts. |
| support | [Orbit bound](Yin_C_G0904_v205.md#statement) | Inequality (1) for nontrivial integer moments on one full irreducible orbit. |
| support | [Positive rates](Yin_C_G0934_v4.md#statement) | Comparison with the mean upper rate in (2), allowing nonatomic positive mixtures. |
| support | [Earlier metric](Yin_C_G0934_v4.md#matrix) | Motivating positive-metric application only. |
| support | [Ordered group](Yin_C_G0147_v197.md#limit) | Comparison with one-sided Fourier support and preservation of the central coefficient. |
| support | [Arithmetic scope](Yin_C_G0910_v16.md#statement) | Rank threshold at the specified reciprocal degree-preserving inputs only. |
| support | [Fatou normalization](../literature/pdf/BR10.pdf#page=134) | April 2010 manuscript, Chapter 7, Corollary 1.2 and Proposition 1.3, integer case and quasi-integrality criterion. |
| support | [Coefficient-ring attribution](../literature/pdf/BR10.pdf#page=135) | Chapter 7, Theorem 1.5, printed pp. 123–124, statement and relevance only. |
| support | [Cantor](../audits/literature/Can63/Yin_U001.md#cantor-rationality) | Printed p. 365, Theorem 1 for the scalar antecedent only. |
| support | [Printed display](../literature/pdf/Tao11--author-preliminary.pdf#page=221) | Visual check of p. 205 and proof by positive and negative parts. |
| support | [Lagrange basis](../audits/literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 3.3.1–2 for distinct complex nodes. |
| support | [R562 v236](../audits/reviews/Yin_R_G0562_v236.md#finding) | Independent bounded character and geometric coprimality checks at the untwisted specialization. |
| review | [R1939](../audits/reviews/Yin_R_G1939_v1.md#finding) | Independent whole-proof review of the countable coefficient group, specialization and moment estimates, directly checking the relevant earlier proofs. The later edits add the three sentences attributing the normalization to BR10 and remove one trailing space after the period in the last line of (6). |

## Current assessment

[Selected decision](#decision-finite-quadratic-minima)
