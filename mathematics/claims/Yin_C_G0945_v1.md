---
author: Yin
---

# Signed torsion translates and the angular power sums of a strict record

<a id="origin"></a>
## Question and provenance

How small can a signed sum of translates of the boundary logarithm be when the same integers must work at every embedding of the roots of unity?
A finite quadratic form in the signed multiplicities gives a sufficient upper bound for the joint height of two products of translates.
The argument allows dense input polynomials and arbitrary orders of the translations.

I proposed this test in a strategic comparison for Sheng Yin on 27 December 2026 UTC and began developing this proof draft at 2026-12-27T19:20 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The question comes from the [allocation in S1](../strategies/Yin_S_G0001.md#adaptive-allocation) and the [relations over the abelian closure in S19](../strategies/Yin_S_G0019.md#pullbacks).
The coordinating researcher asked in particular for a finite set of possible orders, a cutoff valid after the change of length and a check of the coefficient field in the mixed differences.

<a id="statement"></a>
## A quadratic form and a finite choice of translations

Use natural logarithms and Haar probability \(\nu\) on the unit circle.
Let \(P\in\mathbb Z[z]\) be monic, irreducible and reciprocal of degree \(d\ge 1\), with \(P(0)=1\) and a root \(\alpha\) of infinite multiplicative order.
Assume that \([\mathbb Q(\alpha^j):\mathbb Q]=d\) for every \(j\ge1\).
Write
\[
 \mu=m(P)=\int\log|P|\,d\nu=\sum_{P(\beta)=0}\log^+|\beta|,
 \qquad
 Z_n=\sum_{P(\beta)=0}(\beta/|\beta|)^n,\qquad
 t_n=\sum_{P(\beta)=0}\beta^n .
\]
Here \(m\) is the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure).
A strict record is a monic polynomial attaining the smallest positive total logarithmic measure among all nonzero integer polynomials of degree at most its own, strictly below the minimum through the preceding degree.
Failure of the unrestricted positive gap supplies a sequence of strict records with \(\mu\to0\) satisfying the hypotheses on \(P\) after finitely many omissions by [C933 v35, (9) and the degree descent](Yin_C_G0933_v35.md#records).

Let \(\boldsymbol\mu_m\) denote the group of \(m\)-th roots of unity, \(\zeta_m=\exp(2\pi i/m)\) and \(\boldsymbol\mu_\infty\) the group of all roots of unity.
Take a nonzero finitely supported integer family \(a=(a_\xi)_{\xi\in\boldsymbol\mu_\infty}\), collecting equal positions with their signs before computing
\[
 L(a)=\sum_\xi |a_\xi|,\qquad A_a(n)=\sum_\xi a_\xi\xi^n,\qquad
 R_a(n)=\mathbb E_\sigma|\sigma A_a(n)|^2,\qquad
 E_N(a)=\sum_{n=1}^N \frac{|Z_n|^2}{n^2} R_a(n) .
\]
The mean is uniform over all embeddings of a common cyclotomic field.
The period \(M\) of the family will mean the least common multiple of the orders in its support, including \(M=1\) for support at one alone.
We use positive integral cutoffs \(N\).
Write \(\delta_\xi\) for the unit mass at \(\xi\) and use convolution \(\delta_\xi*\delta_\eta=\delta_{\xi\eta}\).
An empty product under convolution is \(\delta_1\).
For a finite set \(H\) of distinct primes put
\[
 \Delta_H=\mathop{*}_{p\in H}(\delta_1-\delta_{\zeta_p}),\qquad
 h=|H|,\qquad m_H=\prod_{p\in H}p .
\]

**Angular sums.**
On every sequence of shrinking strict records, for each fixed \(c,C>0\),
\[
 \boxed{\quad E_N(a)\longrightarrow\infty
        \quad\text{uniformly for }L(a)\mu\le C,\quad N\ge c dL(a).\quad}  \tag{1}
\]
The argument also applies to every sequence satisfying the hypotheses on \(P\) with \(\mu\to0\).

**Finite reduction.**
For integers \(B,N\ge1\), put
\[
 D=D(B,N)=\prod_{p\le 2B,\ p\ {\rm prime}}p^{1+\lfloor\log_p N\rfloor}.
\]
Given any \(a\) with \(1\le L(a)\le B\), there exist a nonzero integer family \(b\) on \(\boldsymbol\mu_D\) and a set \(H\) of primes in \((2B,N]\) such that \(a'=b*\Delta_H\) satisfies
\[
 \begin{split}
  1\le L(a')&=2^h L(b)\le 2B,\\
  E_N(a')&=\frac{2^h m_H}{\varphi(m_H)}
       \sum_{\substack{1\le n\le N\\(n,m_H)=1}}
                      \frac{|Z_n|^2}{n^2}R_b(n)
       \le 2\exp(1) E_N(a).
 \end{split}  \tag{2}
\]
Here \(\varphi\) is Euler's totient and \(\varphi(1)=1\).
This reduction works with any nonnegative weights in place of \(|Z_n|^2/n^2\).
It keeps the original cutoff.
For the application take \(N=2dB\), so \(N\ge dL(a')\) even at the upper length in (2).

**Two costs of deleting multiples.**
For any finite prime set \(H\), suppose \(A_a(n)=0\) on all positive multiples of each \(p\in H\).
Let \(q\) be the least positive index with \(A_a(q)\ne0\).
Then
\[
 (q,m_H)=1,\qquad L(a)\ge q2^h,\qquad
 R_a(q)\ge q^2\,2^h m_H/\varphi(m_H).  \tag{3}
\]
Both bounds are attained simultaneously for each \(q\) coprime to \(m_H\).
For integer multiplicities invariant under all cyclotomic automorphisms, deletion alone costs at least \(\prod_{p\in H}2(p-1)\) in length.

For the height cost write
\[
 U_a(z)=\prod_{a_\xi>0} P(\xi z)^{a_\xi},\qquad
 V_a(z)=\prod_{a_\xi<0} P(\xi z)^{-a_\xi},\qquad F_a=U_a/V_a .
\]
For polynomials \(U,V\) with algebraic integer coefficients and constant terms one, use the [joint height of C904 v284, (1)](Yin_C_G0904_v284.md#statement)
\[
 T(U,V)=\mathbb E_\sigma\int \log\max(|U^\sigma|,|V^\sigma|)\,d\nu .
\]
At every finite place the coefficients have modulus at most one, with equality at the constants, so the finite terms vanish.
The mean uses all embeddings of a containing number field, including both members of each complex pair.
We obtain
\[
  2T(U_a,V_a)\le 3L(a)\mu+3\pi dL(a)/N+\sqrt{E_N(a)/2}.  \tag{4}
\]
If \(a=b*\Delta_H\) with \(b\ne0\) supported on roots of order prime to \(m_H\), then for absolute \(c_0,C_0>0\)
\[
                     T(U_a,V_a)\ge c_0\sqrt h-C_0 .  \tag{5}
\]
In particular, for \(N=2dB\) and \(B\mu=O(1)\), bounded input energy would force \(h=O(1)\) in (2) by (4) and (5) alone.
For arbitrary \(U,V\) as above with \(F=U/V\ne1\), let \(g\) be the least positive index with \([z^g]\log F\ne0\) in the formal logarithm at zero.
We also have
\[
       \sum_{\substack{p\ {\rm prime}\\{[z^{gp}]\log F}=0}}
          \frac{\log p}{p}\le T(U,V)+\log 2 .  \tag{6}
\]

<a id="averages"></a>
## Averaging the phases

By the [cyclotomic degree formula](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree), the embeddings send \(\zeta_M\) to \(\zeta_M^u\) once for each unit \(u\) modulo \(M\).
The actions on the prime-power components are independent by the Chinese remainder theorem.
Passing to a multiple of \(M\) leaves the mean unchanged since every unit lifts and the fibres have equal sizes.
We use the trivial action at order one.

For a root of unity \(\eta\) of order \(s\), put \(r(s)=\mathbb E_\sigma\sigma\eta\).
This is multiplicative in \(s\), with
\[
        r(1)=1,\qquad r(p)=-1/(p-1),\qquad r(p^j)=0\quad(j\ge2).
\]
Indeed at a prime subtract one from the sum of all roots, and at a higher prime power subtract the sum at the preceding power from the sum at the given power.
Consequently
\[
 R_a(n)=\sum_{\xi,\eta}a_\xi a_\eta
                r\big(\operatorname{ord}((\xi/\eta)^n)\big).  \tag{7}
\]
Translation of all positions by a common root of unity preserves \(R_a(n)\).
If \(A_a(n)\ne0\) then \(R_a(n)\ge1\) by the arithmetic and geometric mean inequality and the nonzero integral norm.

The sums \(A_a(n)\) multiply under convolution.
For families on two groups of coprime orders the products of positions identify the two coordinates uniquely, so lengths multiply and the embedding averages of the squared moduli factor.
In particular
\[
 R_{\delta_1-\delta_{\zeta_p}}(n)
  =\begin{cases}
     0 & p\mid n,\\
     2p/(p-1) & p\nmid n .
   \end{cases}  \tag{8}
\]
This proves the equalities in (2) for the indicated form of \(a'\).

<a id="angular"></a>
## From angular moments to a joint height

Put \(L=L(a)\).
Each embedding permutes \(\boldsymbol\mu_M\), although it can change the support of \(a\).
For every \(\xi\) and every embedding, the polynomial \(P((\sigma\xi)z)\) has measure \(\mu\) by invariance of \(\nu\).
The identity \(2\max(x,y)=x+y+|x-y|\) therefore gives
\[
  2T(U_a,V_a)=L\mu+\mathbb E_\sigma\|\log|F_a^\sigma|\|_1 .  \tag{9}
\]
Logarithmic singularities on the circle are integrable by [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
All norms in this section use \(\nu\).

Write \(k(z)=\log|1-z|\) for \(|z|=1\).
For \(r>0\), the difference \(\log|1-rz|-k(z)\) has mean \(\log^+r\) and is at least \(\tfrac12\log r\) since
\[
                         |1-rz|^2=r|1-z|^2+(1-r)^2 .
\]
For \(r\ge1\) its norm in \(L^1\) is \(\log r\).
For \(r<1\) its mean is zero, so twice the integral of its negative part bounds the norm by \(-\log r\).
Reciprocity gives \(P(z)=\prod_\beta(1-\beta z)\) and the unit constant term gives \(\sum_\beta|\log|\beta||=2\mu\).
Thus the function
\[
 W_\sigma(z)=\sum_\xi a_\xi\sum_\beta
                  k\big((\sigma\xi)(\beta/|\beta|)z\big)
\]
approximates \(\log|F_a^\sigma|\) in \(L^1\) with error at most \(2L\mu\).

Apply [C147 v225, (16)](Yin_C_G0147_v225.md#smoothing) with its bandwidth parameter \(d\) replaced by \(N\).
The even probability kernel proportional to \(|\sum_{j=0}^{s-1}z^j|^4\), \(s=\lfloor N/2\rfloor+1\), has degree \(2s-2\le N\) and satisfies \(\|J_s*k-k\|_1\le3\pi/N\).
Only this single logarithm estimate enters here.
Adding the errors over the \(dL\) translates gives
\[
                  \|W_\sigma-J_s*W_\sigma\|_1\le3\pi dL/N .
\]
For \(n\ge1\) the coefficient of \(z^n\) in \(k\) is \(-1/(2n)\), by taking real parts in the series for \(\log(1-rz)\) and using the \(L^1\) limit just proved as \(r\uparrow1\).
The constant coefficient is zero.
Thus the Fourier coefficient of \(W_\sigma\) at \(n\ge1\) is \(-Z_n\sigma A_a(n)/(2n)\), with its conjugate at \(-n\).
All multipliers of \(J_s\) have modulus at most one.
Orthogonality in the finite sum gives
\[
 \mathbb E_\sigma\|J_s*W_\sigma\|_2^2\le E_N(a)/2 .
\]
Cauchy–Schwarz for the circle and the embeddings, followed by (9), proves (4).

<a id="relation"></a>
## A surviving root and the relation over the abelian closure

Two different roots of \(P\) cannot have a torsion quotient, since otherwise two embeddings would agree on a positive power of \(\alpha\) of degree \(d\).
Hence \(P(\xi z)\) and \(P(\eta z)\) have disjoint zero sets for \(\xi\ne\eta\).
In particular \(F_a\ne1\) for every nonzero family after collection, and at \(z=\alpha/\xi\) with \(a_\xi\ne0\) precisely one of \(U_a,V_a\) vanishes.

Suppose along a subsequence in (1) that \(E_N(a)\) stays bounded.
Then (4) gives a uniform bound \(T(U_a,V_a)\le H_0\) on this subsequence, with \(H_0\) allowed to depend on \(c,C\) and the energy bound.
Apply [C904 v284, (2)](Yin_C_G0904_v284.md#statement) in one variable over \(K=\mathbb Q(\zeta_M)\).
It gives nonzero Laurent polynomials \(X,Y\) over \(K\) with
\[
 U_aY=V_aX,\qquad
 |\operatorname{supp}X|+|\operatorname{supp}Y|\le N(H_0),\qquad
 h_{\rm coeff}(X,Y)\le N(H_0)(H_0+1),
\]
where \(N(H_0)\) is the bound in that result, independent of \(K\) and of the Fourier cutoff.
We use the pair conclusion reviewed in [R2221](../audits/reviews/Yin_R_G2221_v1.md#finding).
There is no need to evaluate a quotient of two possibly vanishing polynomials.
If \(a_\xi>0\) the identity gives \(X(\alpha/\xi)=0\), and if \(a_\xi<0\) it gives \(Y(\alpha/\xi)=0\).
Both evaluations are defined because \(\alpha\ne0\).

Taking the coefficients of the vanishing member decreases or preserves their joint projective height by the local maxima.
Replacing its variable by \(z/\xi\) preserves the height since every local modulus of \(\xi\) is one.
We obtain a nonzero Laurent polynomial vanishing at \(\alpha\), with at least two terms and at most \(N(H_0)\), and with all coefficient ratios in \(\mathbb Q^{\rm ab}\).
By [C944 v6, (1)](Yin_C_G0944_v6.md#statement) with relative degree bound one and this fixed term bound, its projective height tends to infinity.
Indeed the minimum degree over the abelian closure in that statement tends to infinity as \(\mu\to0\).
This contradicts the preceding bound and proves (1).

The [selection of C944 v6](Yin_C_G0944_v6.md#decision-relations-over-the-abelian-closure) uses [R2359](../audits/reviews/Yin_R_G2359_v1.md#finding) for the synthesis and separate checks of the relative, geometric and plane estimates.
The [scope of the ND26 inputs](../audits/literature/ND26/readme.md#independent) and the [external verification limits on the Witt input](../audits/literature/Ser26/Yin_U001.md#verification) carry over to (1).

<a id="large"></a>
## Reduction at primes above twice the budget

Fix \(B,N\) and the input in (2).
Process the primes \(p>2B\) of its period in a fixed order.
At each stage keep a product of differences already selected and a nonzero remaining family \(x\) on the unprocessed coordinates, including the small primes.
Initially \(x=a\).
The remaining length is at most \(B\), even if multiplying back the selected differences has increased the full length.

At \(p\) write
\[
        x=\sum_{j=1}^m\delta_{\omega_j}*x_j ,
\]
where the \(\omega_j\) are the distinct occupied \(p\)-primary components and the \(x_j\) are nonzero families of order prime to \(p\).
Thus \(1\le m\le L(x)\le B\) and \(\sum_j L(x_j)=L(x)\).
When \(m=1\) drop the common translation and continue with \(x_1\).
Otherwise select \(j\) uniformly among the \(m\) choices, keep \(\delta_1-\delta_{\zeta_p}\) as a new factor and continue with \(x_j\).
Each selected factor occupies a separate prime coordinate, and the remaining family uses only the other coordinates.
Distinct tuples of positions have distinct products, so lengths multiply and every path produces a nonzero family.

At a step with \(m\ge2\) take \(p\nmid n\), fix the action on all components other than \(p\) and put \(y_j=\sigma A_{x_j}(n)\).
Averaging over the \(p\)-component, the diagonal entries in the quadratic form for \(|\sum_j(\sigma\omega_j)^n y_j|^2\) are one.
By (7) the other entries are zero or \(-1/(p-1)\).
Using \(2|y_i y_j|\le |y_i|^2+|y_j|^2\) and then averaging the remaining embeddings gives
\[
                   R_x(n)\ge\frac{p-m}{p-1}\sum_j R_{x_j}(n).
\]
By (8) the new contribution is zero when \(p\mid n\).
At the other frequencies its conditional mean is at most
\[
             \frac{2p}{m(p-m)} R_x(n)\le\frac{p}{p-2}R_x(n),
\]
since \(2\le m\le B<p/2\).
The same bound holds after multiplying back the earlier factors, whose squared averages factor out.
Because \(\sum_jL(x_j)=L(x)\), the conditional expected full length is \(2/m\) times the old one at this step.
When \(m=1\), dropping the common translation preserves both length and energy.
The conditional bound holds separately at every frequency, hence for any fixed nonnegative weights.

A step with \(m\ge2\) decreases the remaining length by at least one.
There are at most \(B-1\) such steps along a path.
Put \(r_B=(2B+1)/(2B-1)\).
If \(s\) such steps have occurred, the full energy divided by \(r_B^s\) has conditional expectation at the next step at most its present value, since \(p/(p-2)\le r_B\).
Iteration and \(r_B^{B-1}\le\exp(1)\) bound the final expected energy by \(\exp(1)E_N(a)\).
The expected length is at most \(B\).
When \(E_N(a)>0\), the sum of the final length divided by \(B\) and the final energy divided by \(\exp(1)E_N(a)\) has expectation at most two.
Choose a path on which this sum is at most two.
When \(E_N(a)=0\), every path of positive probability has zero energy and one has length at most \(B\).
This also handles \(B=1\), when every step is a common translation.

<a id="orders"></a>
## Bounding every remaining order at the same cutoff

For each retained \(p>N\), (8) multiplies the squared average by \(2p/(p-1)>1\) at every tested frequency.
Remove that factor, decreasing the length and weakly decreasing the energy.
The set \(H\) of retained primes now lies in \((2B,N]\), possibly empty.

The remaining family \(x\) has orders supported on primes at most \(2B\).
Partition its support into cosets of \(\boldsymbol\mu_D\) in \(\boldsymbol\mu_\infty\).
For positions in different cosets, the order of their ratio has a prime-power part \(p^j\) with \(j\ge2+\lfloor\log_p N\rfloor\).
For \(1\le n\le N\) the \(n\)-th power of that ratio still has order divisible by \(p^2\).
By (7) the corresponding cross term vanishes.
Thus \(R_x(n)\) is the sum of the squared averages of its coset restrictions throughout the tested range.
The same decomposition holds after multiplying by \(\Delta_H\), by independence of the prime components.

Keep any nonempty coset restriction and translate it by the inverse of one of its positions.
This gives a nonzero \(b\) supported on \(\boldsymbol\mu_D\), preserving its squared averages and its length.
The result \(b*\Delta_H\) satisfies (2).
The comparison is at the original \(N\) only.
In particular \(E_{dL(a')}(a')\le E_N(a')\) when \(N=2dB\).
For fixed \(B,N\) the choices of \(H\), the positions and the bounded integer coefficients now form a finite set.

<a id="multiples"></a>
## The first surviving index and complete progressions

For an integer family \(a\), deletion of every multiple of \(p\) is equivalent to
\[
                     \sum_{\xi^p=\eta}a_\xi=0
                      \qquad(\eta\in\boldsymbol\mu_\infty).  \tag{10}
\]
Indeed the power sums of these fibre sums are \(A_a(pn)\).
On finitely many distinct nonzero positions the positive power sums through the number of positions determine the coefficients by the Vandermonde determinant.
This also gives existence of \(q\le|\operatorname{supp}a|\).
If \(p\nmid M\), the map \(\xi\mapsto\xi^p\) is injective on \(\boldsymbol\mu_M\), so every \(p\in H\) divides \(M\).
By the choice of \(q\) we have \((q,m_H)=1\).

Write \(M=JM_0\) with \(J\) the full part of \(M\) supported on \(H\).
For \(\omega\in\boldsymbol\mu_J\) set
\[
                b_\omega=\sum_{\rho\in\boldsymbol\mu_{M_0}}
                                   a_{\omega\rho}\rho^q .
\]
Then \(A_a(q)=\sum_\omega b_\omega\omega^q\ne0\).
For every \(p\in H\), (10) gives zero sums of the \(b_\omega\) along the cosets of \(\boldsymbol\mu_p\) in \(\boldsymbol\mu_J\).
Indeed the \(M_0\)-coordinate stays fixed on each fibre.
There are at least \(2^h\) nonzero entries.
To see this, for one prime in \(H\) fix the other coordinates at a nonzero entry.
The zero sum requires a second occupied value of this prime coordinate.
Each of the two corresponding slices on the remaining coordinates is nonzero and satisfies all the remaining zero sums.
Induction starting with one nonzero entry for \(h=0\) proves the count.

Consider the formal series \(\prod_\xi(1-\xi z)^{a_\xi}\) with integral coefficients in \(\mathbb Q(\zeta_M)\) and constant term one.
Its logarithm is \(-\sum_{n\ge1}A_a(n)z^n/n\).
The first nonconstant coefficient of the series is therefore \(-A_a(q)/q\), so \(A_a(q)/q\) is an algebraic integer.
Since \(q\) is coprime to \(J\), finite Fourier inversion gives
\[
 J b_\omega=\sum_{u\bmod J}\omega^{-qu}
                    \sum_{\theta\in\boldsymbol\mu_J} b_\theta\theta^{qu}.
\]
For \(u\) divisible by some \(p\in H\), the inner sum vanishes by the zero sums on that coordinate.
For a unit \(u\) it is a conjugate of \(A_a(q)\) under the automorphism acting by \(u\) on \(\boldsymbol\mu_J\) and fixing \(\boldsymbol\mu_{M_0}\).
This proves integrality of \(J b_\omega/q\), hence of \(b_\omega/q\) by Bézout's identity.
For \(J=1\) this is just integrality of \(A_a(q)/q\).

For every nonzero \(b_\omega\), the geometric mean of \(|\sigma(b_\omega/q)|\) is at least one by the integral norm, so
\[
 \sum_\rho |a_{\omega\rho}|\ge\max_\sigma|\sigma b_\omega|\ge q,\qquad
                  \mathbb E_\sigma|\sigma b_\omega|^2\ge q^2 .
\]
The length bound follows by summing.
For the second bound average first over the units modulo \(J\), inserting the vanishing terms at nonunits.
Orthogonality of all the characters and then the average on \(\boldsymbol\mu_{M_0}\) give
\[
 R_a(q)=\frac{J}{\varphi(J)}
              \sum_\omega\mathbb E_\sigma|\sigma b_\omega|^2 .
\]
Since \(J/\varphi(J)=m_H/\varphi(m_H)\), this proves (3).
The family \((\sum_{\eta\in\boldsymbol\mu_q}\delta_\eta)*\Delta_H\) has length \(q2^h\).
Its first factor has sum \(q\mathbf1_{q\mid n}\) at \(n\), and (8) gives equality in the second bound.

For the comparison under Galois invariance, fix all coordinates except the \(p\)-primary coordinate for \(p\in H\).
The entries in this coordinate are constant on each exact order by the independent automorphisms.
At order \(p^j\) with \(j\ge2\), multiplication by \(\boldsymbol\mu_p\) preserves the order, so (10) makes every such entry zero.
At order \(p\) let the common entry be \(v\).
Then the entry at one is \(-(p-1)v\).
The length in this coordinate is \(2(p-1)|v|\).
The array of values \(v\) on the remaining coordinates is nonzero, invariant there and still satisfies the other zero sums.
Iterating proves the asserted lower bound.

<a id="first"></a>
## The first coefficient of an integral quotient

Let \(K\) be a number field and let \(U,V\in\mathcal O_K[z]\) have constant term one and \(F=U/V\ne1\).
The series of \(F\) at zero lies in \(1+z\mathcal O_K[[z]]\).
Let \(g\) be as in (6) and put \(c_g=[z^g]\log F\).
Then \(c_g\ne0\) is the initial nonzero coefficient of both \(F-1\) and \(U-V\), so is integral.
Apply [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) to \((U^\sigma-V^\sigma)/z^g\).
The boundary modulus of the numerator is at most twice the maximum of the two moduli.
The mean logarithm of this maximum is nonnegative since \(U^\sigma(0)=1\).
Consequently
\[
           \mathbb E_\sigma\log^+|\sigma c_g|\le T(U,V)+\log 2 .  \tag{11}
\]

Write \(F=\prod_{j\ge1}(1-u_jz^j)\) as a formal product.
At each step divide out the factors already determined and take \(u_j\) to be the negative of the coefficient at index \(j\) in the remaining series.
This gives integral \(u_j\), with \(u_j=0\) for \(j<g\) and \(u_g=-c_g\).
For a prime \(p\),
\[
                [z^{gp}]\log F
                    =-\sum_{\substack{k\mid gp\\ k\le p}}
                                      \frac{u_{gp/k}^{\,k}}{k}.
\]
If this vanishes, multiplication by \(p!\) shows that \((p-1)!\,u_g^p\in p\mathcal O_K\) since all terms with \(k<p\) acquire a factor \(p\).
Thus \(u_g^p\in p\mathcal O_K\).
Taking norms shows that the exponent of \(p\) in the absolute norm of \(c_g\) is at least \([K:\mathbb Q]/p\).
Summing these contributions to \(\mathbb E_\sigma\log|\sigma c_g|\) and using (11) proves (6).
In the case \(F=F_a\) we have \([z^n]\log F_a=-t_n A_a(n)/n\).
The index \(g\) can be larger than \(q\) in (3) because the ordinary trace can vanish.

<a id="mixed"></a>
## A product of differences at independent primes

Let \(Q\) be a quotient of two polynomials with algebraic integer coefficients and constant terms one in \(\mathbb Q(\zeta_m)\), with \((m,m_H)=1\).
Consider
\[
 F(z)=\prod_{I\subseteq H}
       Q\left(z\prod_{p\in I}\zeta_p\right)^{(-1)^{|I|}} .
\]
Assume \(F\ne1\), and use any presentation \(U/V\) as in (11).
Work in a common number field containing the coefficients and phases.
The embedded values of the cyclotomic data have the same distribution as in \(\mathbb Q(\zeta_{m m_H})\), since every embedding of the latter has equally many extensions.

The logarithmic coefficient at \(n\) is \([z^n]\log Q\) multiplied by \(\prod_{p\in H}(1-\zeta_p^n)\).
Hence \(g\) is the first index coprime to \(m_H\) with \([z^g]\log Q\ne0\).
Every proper positive divisor of \(g\) is also coprime to \(m_H\).
In the preceding formal product for \(Q\), the factors indexed by these proper divisors all have \(u_j=0\), by induction on the divisors using the logarithm.
It follows that \(\gamma=[z^g]\log Q=-u_g\) for this product is a nonzero algebraic integer.
Therefore
\[
       c_g=\gamma\prod_{p\in H}(1-\zeta_p^g),\qquad
                  \mathbb E_\sigma\log|\sigma\gamma|\ge0 .  \tag{12}
\]
The integrality here uses only the proper divisors of \(g\).
Earlier coefficients of \(Q\) at indices sharing primes with \(m_H\) are allowed.

Let \(X_p=\log|1-\sigma(\zeta_p)^g|\).
These variables are independent of one another and of \(\log|\sigma\gamma|\) by coprimality and the Chinese remainder theorem.
Each \(X_p\) has the distribution of \(\log(2\sin(\pi j/p))\) for \(j\) uniform on \(1,\ldots,p-1\).
Its mean is \(\log p/(p-1)\) since \(\prod_{j=1}^{p-1}(1-\zeta_p^j)=p\).
The fourth absolute moments are bounded uniformly.
Indeed for \(1\le j\le p/2\) the chord is between \(4j/p\) and two, and the average of \((\log(p/j))^4\) on this range is bounded by comparison with \(\int_0^1|\log x|^4\,dx\).
Reflection treats the other half.
For all sufficiently large \(p\) the variance is bounded below by an absolute positive constant.
The intervals \(j/p\in[1/12,1/6]\) and \(j/p\in[1/3,1/2]\) each have probability bounded below and give chord lengths at most one and at least \(\sqrt3\), respectively.

For \(Y=\sum_{p\in H}(X_p-\mathbb E X_p)\) we have \(\mathbb E Y^2\gg h\) for sufficiently large \(h\).
Independence and centering leave just individual fourth moments and products of two second moments in the fourth moment expansion, so \(\mathbb E Y^4\ll h^2\).
Hölder's inequality gives
\[
 \mathbb E Y_+=\tfrac12\mathbb E|Y|
          \ge\frac{(\mathbb E Y^2)^{3/2}}{2(\mathbb E Y^4)^{1/2}}
          \gg\sqrt h .
\]
Condition on the \(X_p\) and use convexity of the positive part in (12).
The nonnegative mean of \(\log|\sigma\gamma|\) and the nonnegative means of the \(X_p\) give
\(\mathbb E_\sigma\log^+|\sigma c_g|\ge\mathbb E Y_+\).
Now (11) proves (5) for this product, enlarging the additive constant to cover bounded \(h\), including zero.

For \(a=b*\Delta_H\) take \(Q=F_b\) and \(m\) the period of \(b\).
Expanding the product and adding signed multiplicities gives exactly \(F_a\).
Coprime orders ensure \(L(a)=2^h L(b)>0\).
The [disjointness of the translated zero sets](#relation) gives \(F_a\ne1\), even if some individual traces \(t_n\) vanish.
In (2) we can take \(m=D\) since the period of \(b\) divides \(D\) and each \(p\in H\) exceeds \(2B\).
Thus the required independence holds for the actual reduced family.
If primes of \(H\) occur in the field of the initial quotient, the averaging step in (12) would need a separate justification.

<a id="composite"></a>
## Cancellations at pairwise coprime composite indices

Take any \(s\ge1\) pairs \((p_i,q_i)\) of primes with all \(2s\) primes distinct.
Let \(u_i\in\{1,\ldots,q_i-1\}\) be the inverse of \(p_i\) modulo \(q_i\) and put \(v_i=(1-u_i p_i)/q_i\).
Take the following integer multiplicities, with zero elsewhere,
\[
 a_1=1-\sum_{i=1}^s(u_i+v_i),\qquad
 a_\xi=-u_i\quad(\operatorname{ord}\xi=p_i),\qquad
 a_\xi=-v_i\quad(\operatorname{ord}\xi=q_i).
\]
The coefficient at one includes all overlaps.
Using the full root groups gives
\[
 A_a(n)=1-\sum_{i=1}^s
       \big(u_i p_i\mathbf1_{p_i\mid n}+v_i q_i\mathbf1_{q_i\mid n}\big).
\]
Thus \(A_a(1)=1\) and \(A_a(p_iq_i)=0\) for every \(i\).
At a prime the value is either one or one minus a multiple of that prime, hence is nonzero.
Any cover of these \(s\) specified zeros by sets of multiples of integers at least two needs at least \(s\) sets since the indices are pairwise coprime.
This already occurs with invariant multiplicities.

The exact length is \(|a_1|+\sum_i((p_i-1)|u_i|+(q_i-1)|v_i|)\).
At a prime \(p_i\) the squared weight equals \(|1-u_i p_i|^2\), which can be large.
For example \(s=1\) and \((p_1,q_1)=(3,5)\) give \(u_1=2,v_1=-1\), length eight and weight \(25\) at three.
This example establishes the failure of a bounded cover of the zeros.
Whether the weights save anything in \(E_N\) or \(T\) depends on the input.

<a id="limits"></a>
## The upper bound still needed

For each hypothetical sequence of shrinking strict records, seek on an infinite subsequence integers \(B\ge1\) with \(B\mu=O(1)\), nonzero integer families \(b\) on \(\boldsymbol\mu_{D(B,2dB)}\) and sets \(H\) of primes in \((2B,2dB]\) with
\[
  2^h L(b)\le 2B,\qquad h=O(1),\qquad
  \frac{2^h m_H}{\varphi(m_H)}
    \sum_{\substack{1\le n\le 2dB\\(n,m_H)=1}}
                   \frac{|Z_n|^2}{n^2} R_b(n)=O(1).
\]
The constants must stay bounded along that subsequence.
The choices may depend on the record and must work together.
This would contradict (1) with \(a=b*\Delta_H\) and \(N=2dB\).
Conversely, an upper construction with arbitrary phase orders, length at most \(B\) and bounded energy through \(2dB\) would give these data by (2), (4) and (5).
This is a reduction allowing a factor two in length.
It supplies no bound at additional frequencies beyond the original cutoff.

For comparison with [S34](../strategies/Yin_S_G0034.md#arithmetic), take the [angular assertion of C933 v194, (2)–(3)](Yin_C_G0933_v194.md#statement) with all cyclotomic weights zero and its prime set empty.
Then its \(L_*\) is at most one, and its remaining deletions may be all multiples of each of a bounded number of integers at least two.
Indeed its determinant excess \(G\) tends to infinity, so its lower cutoff is eventually at most \(d\) and its extra angular condition follows from \(\mu\to0\).
With cutoff \(d\) the lower bound for the sum with denominator \(n^2\) tends to infinity.
Where \(A_a(n)\ne0\) the integral norm gives \(R_a(n)\ge1\).
Thus the comparison already precludes bounded energy through \(2dB\) if every zero of \(A_a\) there is covered by boundedly many such progressions.
The composite example explains the need to examine other sets of indices.
One can test whether the costs at the surviving divisors of many composite indices absorb the saving at the zeros, using the same \(b\) throughout.
Neither that comparison for general \(b\) nor an upper construction on the actual angular sums has been obtained.

## Assessment history

### Decision angular-sums-with-signed-translates

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:55 |
| status | proved |
| reason | I accept (1) through (6) and the finite reduction after R2368. The evaluation uses disjointness of the translated zero sets and the coefficient bound over the abelian closure. I checked the length and energy budgets on the same path, the unchanged cutoff and the coprimality that permits the independent averages in (12). The coefficient bound retains the recorded source limits. No upper construction on the actual records has been obtained. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C945 v1](#statement) | Divergence of angular energies of signed translates, finite reduction at a fixed cutoff and the costs of deleting multiples. |
| argument | [Cyclotomic averages](#averages) | The exact squared weights and their factorization. |
| argument | [Joint height](#angular) | Control by the energy and length. |
| argument | [Short relation](#relation) | Passing through a translated root to a relation over the abelian closure. |
| argument | [Large primes](#large) | One path controlling both the energy and the length. |
| argument | [Order bound](#orders) | Reduction at the same finite cutoff. |
| argument | [First index](#multiples) | Sharp costs of deleting complete prime progressions. |
| argument | [Prime multiples](#first) | Norm bound using the first nonzero logarithmic coefficient. |
| argument | [Independent primes](#mixed) | Height cost from the joint distribution of the differences. |
| argument | [Composite indices](#composite) | Unbounded covering number for zeros of invariant multiplicities. |
| argument | [Scope](#limits) | The simultaneous upper bound and the previously excluded masks. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The total logarithmic Mahler measure. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | The strict record reduction and degree preservation. |
| dependency | [C904 v284](Yin_C_G0904_v284.md#statement) | Joint height and simultaneous sparse presentation in the cyclotomic field. |
| dependency | [Mil22](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) | The cyclotomic embedding distribution. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen's formula at the center. |
| dependency | [C147 v225](Yin_C_G0147_v225.md#smoothing) | The boundary approximation with an arbitrary cutoff. |
| dependency | [C944 v6](Yin_C_G0944_v6.md#statement) | Lower bound for the projective coefficient height over the abelian closure. |
| dependency | [C933 v194](Yin_C_G0933_v194.md#statement) | Angular comparison under deletions for the last paragraph. |
| support | [R2221](../audits/reviews/Yin_R_G2221_v1.md#finding) | Review of the simultaneous presentation. |
| support | [R2359](../audits/reviews/Yin_R_G2359_v1.md#finding) | Review of the coefficient height theorem. |
| support | [ND26](../audits/literature/ND26/readme.md#independent) | Verification scope of the relative estimates. |
| support | [Ser26](../audits/literature/Ser26/Yin_U001.md#verification) | Verification limits for the two-step input. |
| review | [R2368](../audits/reviews/Yin_R_G2368_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-angular-sums-with-signed-translates)
