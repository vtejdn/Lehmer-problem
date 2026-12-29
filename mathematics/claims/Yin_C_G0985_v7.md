---
author: Yin
---

# Concentration and the odd part of a real product in the cyclic trace obstruction

On 29 December 2026 UTC I investigated [the trace construction](../strategies/Yin_S_G0061.md#cycle) in draft D216 as a research delegate for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is whether the [separate orbit obstruction](Yin_C_G0985_v3.md#statement) extends to a positive trace at one when the squared mass tends to infinity.
For a positive endpoint the exceptional factor can have its negative sign precisely when the [conditioning argument](Yin_C_G0985_v3.md#positive) must activate many coordinates of small weight.
Instead we separate the even part of a univariate product into two polynomials with high multiplicities at opposite endpoints.
The discarded odd part can have arbitrarily large degree, but its high derivatives have too few zeros near the endpoint to account for the original real roots.

<a id="statement"></a>
## An exponential denominator bound

Let \(I=\mathbb Z/n\mathbb Z\), \(n\ge3\), and let \(G\) be the group of \(2n\) maps \(i\mapsto t\pm i\).
Take real parameters \(a_0=-1-\varepsilon\), \(0<\varepsilon\le1\), and \(|a_i|\le1\) for \(i\ne0\).
Write
\[
 E=\sum_i a_i^2,\qquad
 A(S)=\sum_{g\in G}\prod_{i\in S}a_{g(i)},\qquad
 d=\max\{ |S|: |S|\text{ even},\ A(S)\ne0\}.
\]
The empty set is allowed in this maximum.
For the [trace polynomial](Yin_C_G0985_v1.md#product), the endpoint formula, valid also in even degree by the same two common eigenvectors, is
\[
 Z(t)=\prod_i(1+t a_i),\qquad R(t)=\frac{Z(t)+Z(-t)}2,\qquad
 F(1)=2R(1).
\]
Fix \(0<\alpha,\gamma<1\) and assume at most \((1-\gamma)E\) of the parameters have absolute value exactly one.
Suppose a positive integer \(q\) satisfies
\[
           q A(S)\in\mathbb Z\quad (|S|\text{ even},\ |S|\ge \alpha E).
 \tag{1}
\]
There are constants \(c>0\) and \(E_0\), depending only on \(\alpha,\gamma\), such that for \(E\ge E_0\) and \(F(1)\ne0\),
\[
                 \log q+\max(0,-\log |F(1)|)\ge c E.
 \tag{2}
\]
In particular \(F(1)\) a nonzero integer and all separate even orbit sums integral force bounded \(E\) if at most one ordinary parameter equals \(1\) or \(-1\).
This conclusion does not use small \(\varepsilon\), nonzero measure, or the other trace coefficients.

We argue along a sequence contradicting the assertion, so \(E\to\infty\), \(\log q=o(E)\) and \(|F(1)|\ge\exp(-o(E))\).
All zero counts below include multiplicity.

<a id="degree"></a>
## The imaginary axis forces a large even degree

Some \(s\in\{1,-1\}\) has \(|Z(s)|\ge |F(1)|/2\), and the exceptional factor has modulus at most three.
For ordinary entries use \(\log(1+s a_i)\le s a_i-a_i^2/4\), since a zero factor is excluded in the chosen product.
As in the [high degree test](Yin_C_G0985_v3.md#denominators), this gives \(s\sum_i a_i\ge E/5\) eventually.
The [imaginary segment interpolation](Yin_C_G0985_v3.md#degree) on \([-i,i]\) gives
\[
                 |R(t)|\le e^{E/2}(e(1+|t|))^{\deg R}
                 \qquad(t\in\mathbb C).
\]
Indeed each Lagrange numerator is bounded by \((1+|t|)^{\deg R}\), and \(|Z(iu)|\le e^{E/2}\) for \(|u|\le1\).
When \(\deg R=O(E)\), evaluation at \(1/3\) and positivity of both summands of \(R(1/3)\) imply \(\left|\sum_i a_i\right|=O(E)\) as in [estimate (5)](Yin_C_G0985_v3.md#degree).

We claim \(\deg R\ge E-o(E)\), before using any denominator assumption.
Otherwise take a subsequence with \(\deg R\le(1-\delta)E\) for some fixed \(\delta>0\).
Concavity in \(v\in[0,1]\) gives \(\log(1+x^2v)\ge v\log(1+x^2)\), so for real \(x\)
\[
        |Z(ix)|\ge(1+x^2)^{(E-4)/2},\qquad
        R(ix)=|Z(ix)|\cos\theta(x),\qquad
        \theta(x)=\sum_i\arctan(xa_i).
\]
On a fixed interval \([B,B+1]\) with \(B\) sufficiently large depending on \(\delta\), interpolation now gives \(|\cos\theta(x)|\le e^{-c_0 E}\) for some \(c_0>0\).
Indeed \(\tfrac12\log(1+x^2)-(1-\delta)\log(e(1+x))-\tfrac12\) tends to infinity.
Continuity confines \(\theta\) throughout the interval to a single component of the set where the cosine has this bound.
In particular \(\theta(x)-\theta(B)=o(1)\) there uniformly.

Put \(v=4x^2/(1+4x^2)\) and expand
\[
 \frac{\theta'(x)}{E}=\frac1E\sum_i a_i
       -\sum_{b\ge1} v^b\frac{1}{4E}
                       \sum_i a_i^3(1-a_i^2/4)^{b-1}.
\]
This follows by expanding \(x^2/(1+x^2a_i^2)=v/(4-(4-a_i^2)v)\).
All nonconstant coefficients have modulus at most \(1/2\), while the constant coefficient is bounded and has modulus at least \(1/5\).
After a diagonal subsequence the coefficients converge, and geometric domination gives uniform convergence on compact subsets of \(|v|<1\) to an analytic function of \(v\).
Integrating \(\theta'/E\) from \(B\) to each point of \([B,B+1]\) forces this limit to vanish on the corresponding \(v\)-interval.
The identity theorem contradicts its nonzero constant coefficient.
This proves the claim.
Since \(\deg R\le d\) by summing orbits, (1) applies at \(d\) for every fixed \(\alpha<1\) eventually.

<a id="concentration"></a>
## Concentration and the signed sum of the remaining entries

We use the [top derivative estimates](Yin_C_G0985_v3.md#concentration) in their [common denominator form](Yin_C_G0985_v3.md#denominators).
For the \(d\) largest absolute values, indexed by \(J\), these give
\[
 d=E+o(E),\qquad \sum_{i\notin J}a_i^2=o(E),\qquad
 \sum_{i\in J\setminus\{0\}}(1-|a_i|)=o(E).
 \tag{3}
\]
Indeed a nonzero orbit sum of degree \(d\) has modulus at least \(1/q\), so the arithmetic-geometric mean bound there gives \(d\le E+4\log(2Eq)\).
The derivative of the multiaffine orbit polynomial at that set is the same nonzero constant.
Evaluating the remaining variables at independent fair signs and taking square roots gives
\[
 q^{-1/2}\le C E\exp\left(-\tfrac18\sum_{i\notin J}a_i^2\right).
\]
The cited estimates (6) and (7) allow \(|a_i|=1\) and use neither the sign of \(F(1)\) nor strictness in this step.
Subtracting the mass on \(J\) from \(d\) now gives the last bound in (3) and \(d\ge E-o(E)\).

Now \(\deg R\le d=O(E)\), so \(\left|\sum_i a_i\right|=O(E)\) by the preceding interpolation.
The signed sum off \(J\) is therefore \(O(E)\), so those factors contribute at most \(\exp(O(E))\) to \(|Z(s)|\).
If \(h\) ordinary indices in \(J\) have \(s a_i<0\), their product of factors there is at most \((o(E)/h)^h\) for \(h>0\) by (3).
All other factors together are bounded by \(\exp(O(E))\).
The lower bound on \(|Z(s)|\) implies \(h=o(E)\).
Changing all signs if necessary, which preserves \(R\) and the separate even sums, we can thus choose a set \(H\) of ordinary indices with
\[
        |H|=E+o(E),\qquad \max_{i\in H}|1+a_i|=o(1),\qquad
        \sum_{i\notin H}a_i^2=o(E).
 \tag{4}
\]
For example, discard the wrong signs and those with defect above the square root of the mean defect plus \(E^{-1/2}\) in (3).
In particular \(Z\) has at least \(E-o(E)\) real roots in \([1,1+o(1)]\).

In fact \(T=\sum_{i\notin H}a_i=o(E)\).
For any fixed nonreal \(t\), the function \(\log|1+ta|-a\operatorname{Re}t\) is \(O_t(a^2)\) for real \(|a|\le2\).
By (4),
\[
          \log |Z(t)|=E\log|1-t|+T\operatorname{Re}t+o(E).
 \tag{5}
\]
The interpolation bound above gives \(|R(t)|\le e^{E/2}(e(1+|t|))^d\).
If \(T/E\) had a nonzero limit on a subsequence, take \(t=B+i\) for a sufficiently large fixed \(B>0\).
In (5) for \(t\) and \(-t\), the larger logarithm would exceed the logarithm of this upper bound by a fixed positive multiple of \(E\), since the extra term grows linearly with \(B\).
The other logarithm would be smaller than the larger one by a fixed positive multiple of \(E\), so cancellation in \(2R(t)\) could not give the bound.
Since \(T=O(E)\), this proves the assertion.
Consequently, for every fixed \(B>0\),
\[
 \sup_{|t|\le B}\left|\prod_{i\notin H}(1+t a_i)\right|\le e^{o(E)},
 \qquad
 \sup_{|t|\le B}|Z(t)|\le (1+B)^E e^{o(E)}.
 \tag{6}
\]
The first bound uses \(|1+w|\le\exp(\operatorname{Re} w+|w|^2/2)\), and the second uses (4).

<a id="growth"></a>
## Relative growth of high derivatives

We will need a bound relative to the size of a possibly very small derivative.
First there is an index \(j=E+o(E)\) such that
\[
                          |[t^j]Z(t)|\ge e^{-o(E)}.
 \tag{7}
\]
To see this, fix \(0<\delta<1/2\), let \(B=10/\delta\), and evaluate at \(iB\).
By (5) the modulus there is \((1+B^2)^{E/2}e^{o(E)}\).
By (6) and Cauchy's coefficient bound on radii \(B/2\) and \(2B\), the absolute contributions of the ranges \(j\le(1-\delta)E\) and \(j\ge(1+\delta)E\) are bounded respectively by
\[
 2^{1+(1-\delta)E}(1+B/2)^E e^{o(E)},\qquad
 2^{1-(1+\delta)E}(1+2B)^E e^{o(E)}.
\]
Both are at most \(B^E\exp(-c_0\delta E)\) eventually for an absolute \(c_0>0\).
One of the remaining \(O(E)\) coefficients therefore has modulus at least \(B^{-\delta E}e^{-o(E)}\).
Take \(\delta\) to zero sufficiently slowly to obtain (7), since \(\delta\log(10/\delta)\to0\).

For any nonzero derivative \(p=Z^{(b)}\) and fixed \(B>0\), put
\[
                  N_b(B)=\sum_{p(\beta)=0}\frac{B^2}{B^2+\beta^2}.
\]
The roots are real by Rolle's theorem.
For \(j\) in (7), the supremum of \(|Z^{(j)}|/j!\) on any fixed disk of radius \(B\) is at most \(\exp(o(E))\).
Indeed a Cauchy circle of radius \(L\) about each point gives the upper bound \((1+B+L)^E e^{o(E)}L^{-j}\) for every fixed \(L>0\).
Take the upper limit of the logarithm divided by \(E\), then let \(L\to\infty\).
The value at zero is bounded below in modulus by (7), so
\[
 N_j(B)\le\sum_\beta\log(1+B^2/\beta^2)
          =2\log\left|\frac{Z^{(j)}(iB)}{Z^{(j)}(0)}\right|=o(E).
\]
By real interlacing the number of roots in any interval can increase by at most one upon differentiation.
Integrating the counts for the superlevel intervals of \(B^2/(B^2+x^2)\) over levels from zero to one gives \(N_{b+1}(B)\le N_b(B)+1\) whenever the next derivative is nonzero.
Thus for \(b\ge j\), \(b=E+o(E)\), we have \(N_b(B)=o(E)\) whenever \(Z^{(b)}\ne0\).
In particular for any fixed \(B\ge1\),
\[
 \left|\frac{Z^{(b)}(iB)}{Z^{(b)}(i)}\right|\le e^{o(E)} .
 \tag{8}
\]
This follows by integrating \(N_b(u)\), the derivative of \(\log|Z^{(b)}(iu)|\) with respect to \(\log u\), between \(1\) and \(B\) and using monotonicity of \(N_b\).

<a id="separation"></a>
## Exact separation of the even part

Put \(\ell=2\lceil\alpha E/2\rceil\) and
\[
                  U=Z^{(\ell)}/\ell!,\qquad V=R^{(\ell)}/\ell!.
\]
Since \(\ell\) is even, \(2V(t)=U(t)+U(-t)\).
All coefficients of \(V\) have a common denominator at most \(e^{O(E)}\).
Indeed, for each even degree \(b\ge\ell\) a sum over distinct images of a \(b\)-set is its orbit sum divided by a stabilizer order at most \(2b\).
Thus \(q\operatorname{lcm}(1,\ldots,2d)\) clears the coefficients of \(R\) from degree \(\ell\) onwards by the [orbit and least common multiple estimates](Yin_C_G0985_v3.md#degree).
Normalized differentiation discards the lower degrees and multiplies the rest by integers.

There are polynomials \(P_0\) of degree \(E+o(E)\) divisible by \((1-t)^{m_0}\) with \(m_0=E+o(E)\) such that on \(|t|\le2\) the error \(Z-P_0\) is smaller than \(e^{-K E}\) for every fixed \(K>0\) eventually.
For the factors off \(H\), truncate their product in powers of \(t\) at degree \(\lfloor\delta E\rfloor\) for fixed \(\delta>0\).
By (6) and Cauchy's bound on any fixed radius \(B>2\), the error on \(|t|\le2\) is at most \(e^{o(E)}(2/B)^{\lfloor\delta E\rfloor+1}/(1-2/B)\).
For the factors on \(H\), expand \(\prod_{i\in H}((1-t)+(1+a_i)t)\) and keep terms choosing the second summand at most \(\lfloor\delta E\rfloor\) times.
The discarded terms have total modulus bounded by \(6^{|H|}(2\max_{i\in H}|1+a_i|)^{\lfloor\delta E\rfloor+1}\) for late inputs.
Both errors beat any fixed exponential, the first by choosing \(B\) sufficiently large, and the factors retained have at most exponential size.
Multiply the two truncations and take \(\delta\to0\) sufficiently slowly.
More explicitly, one can take \(\delta=1/r\) for successive integers \(r\ge3\), advancing to the next value only beyond a threshold after which the corresponding error is at most \(e^{-r E}\).
The retained product has constant coefficient one, degree at most \(|H|+\lfloor\delta E\rfloor\) and divisibility exponent \(m_0=|H|-\lfloor\delta E\rfloor\).

Choose an even \(D=E+o(E)\) at least \(d,j,\deg P_0\).
Let \(2k=D-\ell\), \(m=m_0-\ell\), so that
\[
                  2k=(1-\alpha)E+o(E),\qquad m=2k+o(E).
\]
The polynomial \(P_0^{(\ell)}/\ell!\) has degree at most \(2k\), is divisible by \((1-t)^m\), and approximates \(U\) on \(|t|\le1\) with error smaller than any fixed exponential by Cauchy's bound with radius one.
The even part of this approximation has the same accuracy for \(V\).
Transform \(V\) to
\[
                    W(y)=(1+y)^{2k}V\left(\frac{1-y}{1+y}\right).
\]
Under this transform the approximation to \(U\) has only degrees at least \(m\), while its reflection has only degrees at most \(2k-m\).
Each coefficient of the transformed error is smaller than \(e^{-K E}\) eventually for every fixed \(K>0\).
Indeed the coefficients before transformation are so bounded by Cauchy's estimate, and each transformed monomial has coefficient sum in absolute value at most \(2^{2k}\).
The denominator bound therefore forces
\[
                        [y^b]W=0\qquad(2k-m<b<m).
 \tag{9}
\]
Since \(V\) is even, \(W(y)=y^{2k}W(1/y)\).
Separate twice the terms of degrees at least \(m\) and invert the transform, using \(y=(1-t)/(1+t)\) and the multiplier \(((1+t)/2)^{2k}\).
This gives a real polynomial \(B\) satisfying
\[
        2V(t)=B(t)+B(-t),\qquad B(t)=(1-t)^m C(t),\qquad
        \deg C\le2k-m=o(E).
 \tag{10}
\]
If \(V=0\) we take \(B=C=0\).
The argument below includes this possibility.

<a id="local"></a>
## Counting real zeros of a sum near a high multiplicity

We give the local analytic estimate needed to use (10).
Suppose \(G\) is analytic on a neighborhood of a fixed disk \(|z|\le R_0\) about zero, with
\[
        \sup_{|z|\le R_0}|G(z)|\le e^{A E},\qquad
        |[z^j]G|\ge e^{-A E}\quad\text{for some }j=o(E).
 \tag{11}
\]
Here \(A>0\) is fixed and \(G,j\) may depend on the input.
For each fixed sufficiently small \(r>0\), Cauchy's bound gives a point \(|z_*|\le r\) where \(|G(z_*)|\ge e^{-(A+1)E}\) eventually.
If \(N\) zeros lie in \(|z|\le r\), divide out their monic linear factors and bound the quotient on \(|z|=R_0\).
The maximum principle gives
\[
          e^{-(A+1)E}\le e^{A E}\left(\frac{2r}{R_0-r}\right)^N.
 \tag{12}
\]
Thus on disks of radius tending to zero the number of zeros is \(o(E)\), by first using fixed \(r\) and then taking \(r\) to zero.

For two such functions \(G_1,G_2\), real on the real axis, let \(M\) be an integer with \(0<c_1 E\le M\le c_2 E\) for fixed constants \(c_1,c_2\).
For any nonzero real \(\lambda_1,\lambda_2\), possibly depending on the input, we claim that
\[
             \lambda_1 G_1(z)+\lambda_2 z^M G_2(z)
 \tag{13}
\]
has only \(o(E)\) real zeros on \(0<z\le\eta\) for any \(\eta=o(1)\).
The case of just one term already follows from (12).

Take any sufficiently small fixed \(r<R_0/128\) so (12) bounds the number of zeros of each \(G_i\) in \(|z|\le 8r\) by \(c_1 E/4\).
There is a common radius \(r\le\rho\le2r\) where
\[
                 \min_{|z|=\rho}|G_i(z)|\ge e^{-O(E)}
                 \qquad(i=1,2).
 \tag{14}
\]
The constant in \(O(E)\) is independent of \(r\), though the threshold for \(E\) may depend on \(r\).
Indeed, for each function divide out the zeros \(\beta\) in \(|z|\le R_0/8\), obtaining a zero-free function \(g\) there.
There are \(O(E)\) removed factors by (12) at \(R_0/8\).
The maximum principle on \(|z|\le R_0\) bounds \(|g|\) by \(e^{O(E)}\), since each removed factor has modulus at least \(7R_0/8\) on the boundary.
At the corresponding \(z_*\) with \(|z_*|\le r\) we have \(|g(z_*)|\ge e^{-O(E)}\), since each removed factor has modulus at most \(R_0/4\) there.
For sufficiently large fixed \(C_0\), the nonnegative harmonic function \(C_0 E-\log|g|\) is therefore \(O(E)\) on \(|z|\le 2r\) by [Harnack's inequality on a disk](../audits/reviews/Yin_R_G1505_v1.md#finding), using ABR01, 3.4.
For this comparison one can also average the function over the disk of radius \(r\) about any such \(z\).
That disk lies in the disk of radius \(4r\) about \(z_*\), so nonnegativity and the mean value property bound its average by \(16\) times the value at \(z_*\).
The product of the removed factors at \(z_*\) has modulus at least \(e^{-O(E)}\), using the upper bound on \(|g(z_*)|\).
On \(|z|=\rho\) the ratio \(|z-\beta|/|z_*-\beta|\) is at least \(2/5\) for \(|\beta|\ge4r\).
Otherwise it is at least \(|\rho/r-|\beta|/r|/5\).
The mean of the negative logarithm of this latter bound on \([r,2r]\) is at most \(\log5+2\), by scaling to \([1,2]\) and integrating the logarithmic singularity.
Summing the losses over the zeros of both functions and taking a radius where the sum is no larger than its mean proves (14).

Now put
\[
       W_0(z)=z(G_1'G_2-G_1G_2')-M G_1G_2.
\]
By the [argument principle with multiplicities](../audits/literature/Sha23/Yin_U001.md#rouche-disk), the mean of \(W_0/(G_1G_2)\) around \(|z|=\rho\) is the difference of the two zero counts inside that circle minus \(M\).
Its absolute value is at least \(c_1 E/2\).
Thus (14) gives a point of this circle where \(|W_0|\ge e^{-O(E)}\) with the same uniformity in \(r\).
Cauchy's bound gives \(|W_0|\le e^{O(E)}\) on \(|z|\le R_0/2\).
Repeating the factor estimate (12) there, now using the lower bound within \(2r\), shows that \(W_0\) has only \(o(E)\) zeros in shrinking disks.
In particular \(W_0\) is not identically zero.

On the positive interval in question, remove common zeros of the two terms in (13) with their common multiplicities.
The total lost multiplicity is \(o(E)\) by (12).
The reduced quotient \(G_1/(z^M G_2)\) has at most \(o(E)\) poles on the interval.
Between poles the derivative of this quotient is \(W_0/(z^{M+1}G_2^2)\), with removable singularities interpreted by continuity.
Every zero of that derivative contributes at least the same multiplicity to \(W_0\).
Rolle's theorem on each interval of continuity bounds the count of solutions to \(G_1/(z^M G_2)=-\lambda_2/\lambda_1\) by the total derivative zero count plus the number of intervals.
This proves the claim about (13).

<a id="odd"></a>
## The transformed odd part

By (10) the polynomial \(U-B\) is odd, so write \(U(t)-B(t)=t h(t^2)\).
With \(x=1+z\) and the analytic square root equal to \(1\) at \(x=1\), put
\[
 f(x)=\frac{U(\sqrt x)}{\sqrt x}
     =h(x)+(x-1)^m A_0(x-1),\qquad
 A_0(z)=\frac{(-1)^m C(\sqrt{1+z})}{\sqrt{1+z}(1+\sqrt{1+z})^m}.
\]
Then
\[
 \frac{f^{(k)}(1+z)}{k!}=H_0(z)+z^{m-k} Q_0(z),\qquad
 H_0(z)=\frac{h^{(k)}(1+z)}{k!},\qquad
 [z^j]Q_0=\binom{m+j}{k}[z^j]A_0 .
 \tag{15}
\]
Each nonzero function \(H_0,Q_0\) satisfies (11) after its own nonzero real rescaling.

First suppose \(C\ne0\) and normalize the largest modulus of a coefficient of \(C(1+t)\) to one.
This only normalizes \(Q_0\) for the estimate.
As \(\deg C=o(E)\), we have \(|A_0|\le e^{O(E)}\) on \(|z|\le1/2\).
Inverting the substitution gives
\[
       C(1+t)=(-1)^m(1+t)(2+t)^m A_0(2t+t^2).
\]
Up to degree \(\deg C\) the coefficients on the right involve only the coefficients of \(A_0\) up to that degree, with total absolute multipliers bounded by \((1+\deg C)2\cdot3^{m+\deg C}\).
Thus some coefficient of \(A_0\) in this range has modulus at least \(e^{-O(E)}\), and the corresponding coefficient of \(Q_0\) is at least as large in modulus.
By Cauchy's bound and \(\binom{m+j}k\le2^{m+j}\), \(Q_0\) is at most \(e^{O(E)}\) on \(|z|\le1/8\), as required.

For \(H_0\) the degree of \(h\) can be arbitrarily large compared with \(E\).
If \(H_0\ne0\), put
\[
              p(t)=\frac{U^{(2k+1)}(t)}{(2k+1)!}
                   =\frac{Z^{(D+1)}(t)}{\ell!(2k+1)!}.
\]
Since \(\deg B\le2k\), this is a nonzero even real-rooted polynomial.
Up to a common sign the coefficients \(b_j\) of \(p(i\sqrt y)\) are all nonnegative, by pairing the real roots and retaining any even multiplicity at zero.
Writing \(b_j\) for their absolute values, the coefficients of \(h^{(k)}(-y)/k!\) have the same common sign and absolute values \(b_j\rho_j\), where
\[
        \rho_j=\frac{\binom{k+j}k}{\binom{2k+1+2j}{2k+1}},
        \qquad \frac{\rho_{j+1}}{\rho_j}=\frac{2j+1}{2k+2j+3}.
\]
Indeed both coefficients come from \([t^{2k+1+2j}]U=[x^{k+j}]h\).
For any fixed \(L\ge1\) the decreasing \(\rho_j\) give
\[
 \frac{\sum_j b_j\rho_j L^j}{\sum_j b_j\rho_j}
       \le\frac{\sum_j b_j L^j}{\sum_j b_j}
       =\left|\frac{p(i\sqrt L)}{p(i)}\right|\le e^{o(E)}.
 \tag{16}
\]
The inequality follows by cross multiplication and pairing indices, since \((\rho_j-\rho_l)(L^j-L^l)\le0\).
The last step is (8) at order \(D+1\).
Normalize \(H_0\) by the nonzero number \(H_0(-2)=h^{(k)}(-1)/k!\).
Equation (16) with \(L=5\) now bounds its modulus by \(e^{o(E)}\) on \(|z|\le4\).
The normalized value at \(-2\) is one, so some Taylor coefficient of order \(o(E)\) has modulus at least \(e^{-o(E)}\).
Indeed if \(e^v\), \(v=o(E)\), \(v\ge0\), bounds that supremum, the tail beyond \(s=\lceil(v+\log 4)/\log2\rceil\) has modulus at most \(e^v2^{-s}\le1/4\) at \(-2\).
Among the first \(s+1\) terms one has modulus at least \(3/(4(s+1))\).
This proves (11) for the normalized \(H_0\).

<a id="contradiction"></a>
## The roots on one side of the endpoint

Let \(p_1\) count the roots of \(Z\) at \(1\), and let \(p_2\) count those in \((1,1+\eta]\) with \(\eta=o(1)\) chosen from (4).
Thus \(p_1\le(1-\gamma)E\) and \(p_1+p_2\ge E-o(E)\).
During the first \(\ell\) differentiations, each step can lose at most one root in the half-open interval, and it loses none while a root remains available at the left endpoint.
This is Rolle's theorem between successive roots, including the first gap from the endpoint, together with the multiplicities retained at repeated roots.
The map \(t=\sqrt x\) and division by \(\sqrt x\) preserve these multiplicities on the corresponding interval for \(f\).
Applying the same argument for \(k\) further differentiations leaves at least
\[
   p_2-\max(0,\ell+k-p_1)
   \ \ge\ \min\big(\gamma,(1-\alpha)/2\big) E-o(E)
 \tag{17}
\]
zeros of \(f^{(k)}\) in \(1<x\le(1+\eta)^2\).
Here the derivative is not identically zero.
Indeed \(\deg Z\ge E-o(E)>\ell\), so \(f\ne0\), and if \(f\) were a polynomial of degree less than \(k\), its already established \(\ge E-\ell-o(E)>k\) zeros including the endpoint would be impossible.

In (15) we have \(m-k=(1-\alpha)E/2+o(E)\).
The estimate for (13) therefore gives only \(o(E)\) zeros on this same interval, including when one of the terms vanishes identically.
The real rescalings used in verifying (11) can be absorbed into \(\lambda_1,\lambda_2\).
This contradicts (17) and proves (2).

<a id="scope"></a>
## Scope of the denominator bound

The proof uses the separate high degree orbit sums twice, first to concentrate the parameters and then to give the transformed coefficients a common denominator of at most exponential size.
It allows zeros, repetitions and arbitrary length relative to \(E\).
It also allows either sign of the endpoint.
The allowance for exact endpoints in (17) requires a positive fraction of the concentrated parameters to be strict.
For example a long list consisting almost entirely of \(-1\) has no such supply of roots in the open interval.
The argument gives no bound on a sequence with \(E\) bounded, and it does not replace (1) by [integrality of the grouped trace coefficients](Yin_C_G0985_v1.md#remaining).
In particular it does not settle the unrestricted gap.

## Assessment history

### Decision phases

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:55 |
| status | proved |
| reason | I accept the bound for every fixed positive fraction below one. The local zero count applies after the two independent normalizations, and the clarification of the integral consequence retains at most one ordinary endpoint. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All quantified hypotheses, (1) and (2), either endpoint sign, integral consequence and sequence reduction. |
| argument | [Degree](#degree) | Interpolation, phase confinement, analytic subsequence and applicability of (1) at the top degree. |
| argument | [Concentration](#concentration) | Top derivative, sign selection, tail cancellation and uniform bounds (3)–(6). |
| argument | [Growth](#growth) | Coefficient choice, weighted real-root counts, interlacing and (7)–(8). |
| argument | [Separation](#separation) | Denominator, diagonal truncation, transform, exact vanishing and inversion in (9)–(10). |
| argument | [Local zeros](#local) | (11)–(14), uniform common radius, angular mean, cancellation and Rolle counts. |
| argument | [Odd part](#odd) | Both normalizations in (15), real-root coefficient comparison and (16). |
| argument | [Contradiction](#contradiction) | Endpoint multiplicities, nonvanishing, (17) and both one-term cases. |
| argument | [Scope](#scope) | Strict fraction, arbitrary length, bounded mass and grouped-coefficient limitation. |
| support | [Trace](Yin_C_G0985_v1.md#product) | Matrix and word formula, simultaneous eigenvectors and endpoint identity. |
| support | [Grouped coefficients](Yin_C_G0985_v1.md#remaining) | Grouping by number of ones compared with separate orbit sums. |
| support | [Earlier obstruction](Yin_C_G0985_v3.md#statement) | Strict ordinary entries, negative sign and earlier conclusion for comparison. |
| support | [Conditioning](Yin_C_G0985_v3.md#positive) | Exceptional sign and tilted activation probabilities for comparison only. |
| dependency | [Orbit and interpolation estimates](Yin_C_G0985_v3.md#degree) | Multiaffine normalization, degree bound, stabilizers, common multiple and interpolation through (5). |
| dependency | [Top derivative](Yin_C_G0985_v3.md#concentration) | (6)–(8) including equality at the ordinary endpoints and the sign count. |
| dependency | [Common denominator](Yin_C_G0985_v3.md#denominators) | Endpoint logarithm, top coefficient lower bound and square-root estimate with factor \(q^{-1/2}\). |
| support | [Harnack source record](../audits/reviews/Yin_R_G1505_v1.md#finding) | ABR01 edition and 3.4 for positive harmonic functions on a disk only. |
| dependency | [Argument principle](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Sha23 Theorem 7.43, counterclockwise circle with no boundary zeros and counts by order. |
| review | [R2717](../audits/reviews/Yin_R_G2717_v1.md#finding) | Independent check of the phase argument, truncation, local analytic estimate, multiplicities and direct inputs including the two minor text corrections. |

## Current assessment

[Selected decision](#decision-phases)
