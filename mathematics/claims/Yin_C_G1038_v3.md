---
author: Yin
---

# Integral coefficients at both ends of a rational orbit satisfying every monomial norm inequality

<a id="origin"></a>
## Growing the number of exact conditions

I developed this construction for Sheng Yin on 1 January 2027 UTC in [S103](../strategies/Yin_S_G0103.md#arithmetic) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common question](../tasks/Yin_T_G0002_v1.md#contract).
A strategy delegate drew attention to [C984 v5](Yin_C_G0984_v5.md#statement), which already satisfies all the monomial size tests on one rational orbit, and to [C910 v15](Yin_C_G0910_v15.md#statement), which protects initial traces and cyclotomic specializations of arbitrarily large fixed lengths.
I use the [two types of frequency in C1038 v1](Yin_C_G1038_v1.md#density) to let the number of integral coefficients grow as a power of the degree.
The main issue is simultaneous separation for integer relations involving any number of the angles after imposing the exact equations.
I use a variation of two adjacent samples in opposite directions to estimate a second derivative on the constrained set.

<a id="statement"></a>
## One denominator and integral ends of length almost the square root of the degree

Use [natural logarithms and the one variable measure](Yin_C_G1036_v9.md#statement)
\[
                 m\left(c\prod_i(X-z_i)\right)
                   =\log|c|+\sum_i\log\max(1,|z_i|),\qquad c\ne0 .
\]
This includes multiplicities and circle zeros.
Fix \(0<\mu<1/10\), a prime \(p\) and \(0<\xi<1/4\).
For every sufficiently large even \(d=2b=2n+2\) put
\[
           a=\tfrac12-\xi,\qquad K=\lfloor d^a\rfloor,\qquad J=d^9 .
\]
Choose any integer \(1\le m_0\le d^{\xi/32}\) prime to \(p\).
For \(m_0>1\) prescribe any monic reciprocal polynomial of degree \(d\) with constant term one over \(\mathbb Z/m_0\mathbb Z\).

There is a monic reciprocal \(P\in\mathbb Z[1/p][X]\) of degree \(d\) with that reduction, irreducible over \(\mathbb Q\), having the following properties.

* The first \(K\) coefficients after the leading coefficient and their reciprocal partners are integers.
  Consequently the first \(K\) power sums are integers as well.
  The denominator is exactly \(p^J\), with
  \[
                          p^J P(X)\equiv X^b\pmod p.                 \tag{1}
  \]
* There is one exterior root \(x_0=\exp\sigma\), where \(|\sigma-\mu|<1/d\).
  The remaining roots are \(x_0^{-1}\) and \(n\) distinct nonreal inverse pairs on the unit circle.
  The Galois action is by all permutations of the pairs and all independent inversions.
  With one representative \(x_i\) of each pair, no nontrivial monomial is torsion.
  All positive powers of any root have degree \(d\).
* Write \(\Phi_j(X,Y)\), \(W_j(r)\), \(B_j(r,s)\) as in [C1038 v1](Yin_C_G1038_v1.md#statement).
  Thus \(W_j(r)\) sums \(\log|\Phi_j(x^r)|\) over all roots, and \(B_j(r,s)\) sums \(\log|\Phi_j(x^r,y^s)|\) over all ordered roots in distinct inverse pairs and divides by \(d\).
  With \(M=\max(r,s)\), for every \(j,r,s\ge1\) simultaneously,
  \[
   \begin{aligned}
                 W_j(r)&\ge \tfrac14\mu r\varphi(j),\\
                 B_j(r,s)&\ge \tfrac14\mu M\varphi(j),\\
                 B_1(r,s)&\ge \log M+\mu M/16\qquad (r\ne s).
   \end{aligned}                                                     \tag{2}
  \]
  In particular all the discriminant and mixed resultant comparisons in (1) through (3) of that claim hold.
* For every nonzero \(v\in\mathbb Z^b\), put \(Y=\prod_i x_i^{v_i}\), and use the mean over the complex embeddings of \(\mathbb Q(Y)\).
  Simultaneously for all such \(v\) and \(j\ge1\),
  \[
      \boxed{\quad \mathbb E_\rho\log|\Phi_j(\rho Y)|
        \ge \tfrac1{16} H,\qquad
                   H=\frac{\sigma\varphi(j)}d\sum_i |v_i| .\quad}     \tag{3}
  \]
  The left side is \((1+o(1))H\) uniformly when at least three coordinates occur or \(j\|v\|_\infty>d^{40}\).

The primitive integer polynomial has measure \(J\log p+\sigma\).
For each root of unity \(\zeta\) and every place over \(p\), (1) gives \(v_p(P(\zeta))=-J\), with \(v_p(p)=1\).
Thus the growing integral block and even the prescribed reductions away from \(p\) still fail the test at one.
The statement prescribes coefficient residues and integrality of a block.
The actual integers in that block may depend on the construction.

<a id="local"></a>
## Finite reductions to be imposed before sampling

Use the trace variable \(Z=X+X^{-1}\) and write \(P=X^b F(Z)\).
For a monic polynomial \(F\) of degree \(b\), this gives a monic reciprocal polynomial with constant term one.
Conversely the top \(b\) coefficients after the leading one determine those of \(F\), successively by triangular substitution with ones on the diagonal, over any commutative ring.
This applies to a prefix as well.

Choose four distinct primes \(q_i\ge7\), coprime to \(m_0p\), of size \(O(\log^2 d)\).
The [prime interval bound](Yin_C_G1036_v10.md#frequencies) on \((\log^2 d,8\log^2 d]\) provides them since the number of prime divisors to avoid is \(O_p(\log d)\).
Write \(m_1=m_0\prod_{i=1}^4q_i\), so \(m_1\le d^{\xi/16}\) eventually.
Set the reduction of \(F\) modulo \(m_0\) by the prescribed polynomial if \(m_0>1\).
Specify four monic squarefree reductions of \(F\), with no root at \(2,-2\), as follows.

1. At \(q_1\) take an irreducible polynomial of degree \(b\).
2. At \(q_2\) take irreducible degrees \(b-1,1\).
3. At \(q_3\) take a quadratic factor, and take the other irreducible degrees to be \(b-2\) for odd \(b\) and \(1,b-3\) for even \(b\).
4. At \(q_4\) take one linear factor with root \(t\) for which \(t^2-4\) is a nonsquare.
   Take another linear factor with nonzero square discriminant if \(b\) is odd.
   Use the remaining degree \(h\), which is odd, for a single irreducible factor whose roots split into pairs over the field of size \(q_4^h\).

For the first three choices use the [finite field argument of C984 v5](Yin_C_G0984_v5.md#approximation).
For \(q=q_4\), the \((q-3)/2\) inverse pairs in \(\mathbb F_q^\times\setminus\{1,-1\}\) give exactly as many traces of nonzero square discriminant, leaving \((q-1)/2\) traces of nonsquare discriminant.
For the last factor take an element \(x\) of degree \(h\) in the field of size \(q^h\) and the minimum polynomial of \(x+x^{-1}\).
The degree of \(x\) over its trace field is at most two and divides \(h\), so it is one.
In particular that trace has degree \(h\).
Here \(b\) is sufficiently large to keep all the long factors distinct from the short ones.

Use simultaneous residues modulo \(m_1\) by the Chinese remainder theorem.
Write \(b_i\bmod m_1\) for the corresponding coefficient of \(X^{d-i}\) for \(1\le i\le K\).
Once these residues and integral coefficients are attained we can preserve them in the rational approximation.

<a id="density"></a>
## Adjusting the means before imposing the equalities

We first construct a real polynomial with exterior root \(e^\mu\).
Use the notation of [C1038 v1, (4)–(6)](Yin_C_G1038_v1.md#plan), including \(U(t)=\log|1-e(t)|\) where \(e(t)=\exp(2\pi\mathrm i t)\), in turns.
We retain its pair estimates (6).
Choose the constants \(Q,B,\delta,\eta,A\) as in its [inversion argument](Yin_C_G1038_v1.md#inversion), with a strict margin in the choices of \(\delta,\eta\).
Keep the [finite instructions there for the quadratic sums](Yin_C_G1038_v1.md#profiles), with approximation error at most \(\delta M^{3/4}/8\), where \(M=\max(r,s)\).
Constants in the estimates below may depend on \(\mu,\xi,p\) and these fixed choices.

Put \(\epsilon=\xi/200\).
We use \(\tau(k)\ll_\epsilon k^\epsilon\) and \(\varphi(k)\ge k/\tau(k)\) by the [elementary prime product argument](Yin_C_G1038_v1.md#plan) using threshold \(2^{1/\epsilon}\).
Here \(\tau(k)\) counts the positive divisors.
Set
\[
 R=\lfloor d^{a+\xi/2}\rfloor,\qquad
 L=d^{a+\xi/8},\qquad T_k=L\mathbf1_{k\le R}\sum_{l\mid k}l^\epsilon .
\]
For \(1\le i\le R\) start with
\[
       c_i^0=-\frac1{d-2}
                \sum_{l\le R/i}\frac{\mu_{\rm M}(l)}{l}T_{il},       \tag{4}
\]
where \(\mu_{\rm M}\) denotes the Möbius function.
Their contribution to \(-(d-2)\sum_{j\ge1}c^0_{kj}/j\) is \(T_k\), by interchanging the divisor sums.
The expected \(i\)-th trace at \(i\le K\) before rounding would be
\[
                     u_i=2\cosh(i\mu)+(d-2)c_i^0 .
\]

Choose integers \(A_i\equiv b_i\pmod {m_1}\) and desired traces \(s_i\) successively for \(1\le i\le K\), taking \(A_0=1\).
The identity
\[
                  s_i=-i A_i-\sum_{j=1}^{i-1} A_j s_{i-j}           \tag{5}
\]
comes from multiplying the negative logarithmic derivative of \(\prod_x(1-xZ)\) by \(Z\) and comparing coefficients after clearing the product.
Thus choosing \(A_i\) in its progression makes \(|s_i-u_i|\le im_1/2\), however large \(u_i\) may be.
Use \(c_i=c_i^0+(s_i-u_i)/(d-2)\) for these \(i\) and \(c_i=c_i^0\) for \(K<i\le R\).
The change in the sum giving \(T_k\) is bounded by \(K m_1\) for every \(k\), since the contribution of the index \(kj\le K\) is at most \(k m_1/2\).
In particular, writing \(C_d=\max_{1\le i\le R}|c_i|\),
\[
   C_d\ll d^{-1}(L R^{2\epsilon}\log(2R)+K m_1)
            =O(d^{-1/2-3\xi/4}),\qquad
   R C_d=o(1).                                                       \tag{6}
\]

Use [the paired prime construction](Yin_C_G1038_v1.md#density) for the other frequencies with
\[
         P_0=d^{2/3},\qquad H_0=2\left\lfloor
                         \frac{P_0}{2\log^2 d}\right\rfloor
\]
primes per instruction in place of its \(H\).
There are enough primes by the same prime interval estimate.
For each instruction of weight \(\lambda\), on each pair \(q,q'\) of its primes the two amplitudes are \(cq,-cq'\) with a common choice of sign, where \(c^2=2\lambda/(dH_0(q+q'))\).
Assign these amplitudes at the first frequencies \(qi,q'i\) and their negatives at the second ones if present, with \(i\) replaced there by the second instruction index.
All the frequencies used here exceed \(R\).
The amplitudes \(u_q\) satisfy
\[
       \sum_q u_q/q=0,\qquad d\sum_q u_q^2/q=\lambda,\qquad
       |u_q|\ll d^{-1/2}\log d.                                      \tag{7}
\]
Take zero coefficients elsewhere.
The same sign argument gives an even probability density
\[
                 w(t)=1+2\sum_{j\ge1}c_j\cos(2\pi jt),
                         \qquad \|w-1\|_\infty=o(1).
\]
Indeed the sum of squares of the sign multipliers at any one point is \(O(P_0/d)\).
The twenty-fourth moment bound and the grid of size \(d^2\) in that argument apply unchanged since the derivative of the high frequency terms is \(O(P_0 H_0 d^{-1/2}\log d)=O(d)\).
Use (6) for the low terms directly.
Fix such signs.

The quadratic sum \(T_{rs}=\sum_{j\ge1}c_{rj}c_{sj}/j\) still satisfies (13) of C1038 v1.
For \(M<P_0\) an equality of ratios using distinct prime indices, or using a prime index and a low frequency, would force a prime exceeding \(P_0\) in the reduced ratio.
For one common prime the proof there uses exactly the quadratic identity in (7).
The two low frequencies contribute at most \(O(d C_d^2\log(2R))=o(1)\) to \(dT_{rs}\).
For \(M\ge P_0\) at most two terms survive, because \(M\mid qi\) requires \(q\mid M\) with \(i\) bounded by a fixed constant.
The prime \(q\) is determined by \(M\), and \(d|T_{rs}|\ll\log^2 d=o(M^{3/4})\).
The target quadratic sums are uniformly bounded.

Similarly the linear sum \(\sum_{j\ge1}c_{kj}/j\) has zero contribution from high frequencies for \(k<P_0\), by (7).
For \(k\ge P_0\) its multiple by \(d\) has modulus \(O(\sqrt d\log d)=o(k^{17/20})\).
Finally, uniformly in \(s\),
\[
       \sum_{j\ge1}|c_{sj}|/j\ll
       \begin{cases}
           C_d\log(2R)+d^{-1/2}/\log d=o(d^{-1/2}) & s<P_0,\\
           d^{-1/2}\log d & s\ge P_0 .
       \end{cases}                                                  \tag{8}
\]
For \(s<P_0\) a term at \(sj=qi\) requires \(s\mid i\) and \(j\ge q\).
This gives the first line using \(O(H_0)\) primes.

<a id="sampling"></a>
## Selection before the correction

On \([0,1/2]\) use the law of density \(2w\), one independent sample \(t_i\) from each of \(n\) successive intervals of equal mass, conditioned on that interval.
As in [C1038 v1](Yin_C_G1038_v1.md#sampling), the lengths are \((1+o(1))/(2n)\) and the conditional densities are at most \(3n\).
Use \(e(t_i),e(-t_i)\) and \(e^\mu,e^{-\mu}\) for the initial list.
Write \(Z_{rs}\) for the logarithm of the absolute mixed resultant of the two powered lists divided by \(d\), using the discriminant at equal powers, also divided by \(d\).
Put \(W(k)=\sum_x\log|1-x^k|\).

With probability tending to one the estimates [C1038 v1, (6)](Yin_C_G1038_v1.md#plan) hold simultaneously with error coefficient \(\delta/2\).
Here and below the asymptotics concern even \(d\to\infty\) with the fixed data in the statement.
To verify the use of this calculation, the [mean estimate (20)](Yin_C_G1038_v1.md#means) uses the uniform density limit, the interval lengths and the logarithmic tail from the conditional density bound.
All three are unchanged.
The term involving \(dT_{rs}\) was checked above.
In the [centered estimates (21)–(22)](Yin_C_G1038_v1.md#deviations), the fourth moment of the part with both conditional means subtracted uses only the bounded average density.
Its variance tends to zero at fixed powers by the same truncation on intervals of vanishing length.
For the remaining independent terms use (8) in the formula
\[
           J_{rs}(t)=-2\sum_{j\ge1}c_{sj}\cos(2\pi rjt)/j .
\]
Thus the variance tends to zero at fixed powers and the fourth moments in the two ranges are \(O(1)\) and \(O(\log^4 d)\), respectively, since the relevant bound is a constant times \(n^2\max(\|J_{rs}\|_\infty,\|J_{sr}\|_\infty)^4+1\).
The terms with one sample and the omitted intervals have the same bounds as there.
The [union estimate](Yin_C_G1038_v1.md#simultaneous) now has tail \(O_\delta(\log^4 d/P_0)\) for \(M\ge P_0\).
For \(M<P_0\) the bounded fourth moments give a summable majorant \(O_\delta(M^{-2})\) after summing at each \(M\), and each fixed pair has vanishing deviation in probability.
These estimates give the stated coefficient of error by using \(\delta/8\) for the deviations and taking \(d\) large in all uniform remainders.

With probability at least \(3/4\) the following also holds for all \(k\ge1\),
\[
                W(k)=k\mu+T_k+O\big(k^{17/20}+K m_1\big).          \tag{9}
\]
Indeed [the single sum bound (15)–(16)](Yin_C_G1038_v1.md#linear) uses just the two density bounds.
The expectations follow from (4) and the linear estimates above, with error \(2\log(1-e^{-k\mu})=O_\mu(1)\) from the real pair.

For later use the sample can also be required to satisfy
\[
       \max_{1\le k\le d^{1000}}
             \left|\sum_i\cos(2\pi kt_i)\right|\ll\sqrt d\log d .     \tag{10}
\]
The expectation of each sum is \(n c_k\), of this size by (6) and (7).
For any independent centered real variables bounded by two, the exponential moment of the sum of \(n\) of them is at most \(\cosh(2u)^n\le\exp(2nu^2)\) at parameter \(u\), by linear interpolation at the endpoints and the series of the hyperbolic cosine.
Applying this for both signs with \(u=(\sqrt d\log d)/(4n)\) and summing the resulting tail probabilities proves (10) with probability tending to one.

<a id="correction"></a>
## Correcting the first power sums

Define a vector function on the half circle by
\[
                     f_m(t)=\frac{2\cos(2\pi mt)}m,\qquad
                                  1\le m\le K .
\]
Use the Euclidean vector norm and the corresponding operator norm.
For the centered error vector \(E=\sum_i f(t_i)-\mathbb E\sum_i f(t_i)\) one has
\[
                   \mathbb E\|E\|^2\ll K/d .
\]
Indeed each component has bounded derivative and each of the \(n\) independent terms varies by \(O(1/d)\) in that component.
Choose a fixed \(C\) so large that \(\|E\|\le C\sqrt{K/d}\) with probability at least \(7/8\).
Call this event \(\mathcal E\).
The expectations multiplied in component \(m\) by \(m\), with the real pair included, are exactly \(s_m\).

Reserve one sample for each
\[
                         y_j=\frac{j}{2(K+1)},\qquad 1\le j\le K ,
\]
using a stratum containing it, with a fixed choice at ties.
Their indices form a set \(I\) and are distinct and nonadjacent for large \(d\).
All other samples will stay in their strata.
We replace the reserved samples by \(z=(z_j)_{j=1}^K\) near \(y\), to solve
\[
          \Psi(z):=\sum_{j=1}^K f(z_j)
                 =\mathbb E\sum_i f(t_i)-\sum_{i\notin I} f(t_i).     \tag{11}
\]
At \(y\) the derivative matrix is \((-4\pi\sin(\pi mj/(K+1)))_{m,j}\).
All singular values equal \(4\pi\sqrt{(K+1)/2}\).
Indeed summing the product of two sines over the full period of length \(2(K+1)\) gives \(K+1\) for equal indices and zero otherwise by finite geometric sums.
The two half periods have equal sums.
The matrix difference at \(z,z'\) satisfies
\[
             \|D\Psi(z)-D\Psi(z')\|
                   \le C' K^{3/2}\|z-z'\|                          \tag{12}
\]
by summing squared column differences.

On \(\mathcal E\) the right side of (11) differs from \(\Psi(y)\) by \(O(\sqrt{K/d})\).
In fact the initial reserved vector differs from \(y\) by \(O(\sqrt K/d)\), so (12) bounds the effect of replacing it by \(y\) by \(O(K/d)\).
These estimates also hold throughout the two full strata of any two unreserved samples if the other samples are fixed at values admitting \(\mathcal E\) somewhere in those two strata.
Changing two samples costs \(O(\sqrt K/d)\).

For a sufficiently large fixed \(C''\), the map \(z\mapsto z+D\Psi(y)^{-1}(\mathrm{rhs}-\Psi(z))\), with \(\mathrm{rhs}\) the right side of (11), carries the closed ball of radius \(C''/\sqrt d\) about \(y\) into itself.
Its displacement at \(y\) is at most half the radius by choice of \(C''\).
Its derivative on the ball has norm \(O(K/\sqrt d)=o(1)\) by (12).
Iteration converges there by a geometric series and the fixed point is unique in the ball.
The corrected reserved angles are interior and distinct from one another since \(K/\sqrt d\to0\).
The derivative of \(\Psi\) on the ball has norm \(O(\sqrt K)\) and inverse norm \(O(1/\sqrt K)\).
Thus the solution is smooth in any two remaining samples throughout the indicated rectangle.
Indeed the contraction comparison gives local Lipschitz dependence, and Taylor expansion of (11) followed by multiplication by the inverse derivative gives differentiability, which can then be iterated.
We have imposed (5) exactly.

<a id="separation"></a>
## Separation after the correction

Write \(t'_i\) for the full list of \(n\) circle angles after (11), including the unchanged angles.
We prove that with failure probability \(o(1)\) on \(\mathcal E\) one has, for all nonzero \(v\in\mathbb Z^n\) at once,
\[
           \left|1-e\left(\sum_i v_it'_i\right)\right|
                         \ge (dA)^{-10r},\qquad
             A=\|v\|_\infty,\quad r=\#\{i:v_i\ne0\}.                \tag{13}
\]
The same estimate holds for the original samples outside an event of probability \(o(1)\).
Here failure probability on an event means the probability of the intersection with that event.

Fix \(v\), put \(V=\sum_i v_i t'_i\) and consider distance from \(V\) to an integer below \(0<\lambda<1/4\).
When the subvector \(v_I\) vanishes, conditioning on all but one sample with nonzero coefficient gives probability \(O(d\lambda)\), since the conditional density is at most \(3n\) and the preimage under multiplication by a nonzero integer on the circle has Lebesgue measure \(2\lambda\).
This also proves the corresponding estimate before correction for all \(v\).

Suppose \(v_I\ne0\).
At a solution define a column vector \(w_*\) and a real trigonometric polynomial \(G\) by
\[
           D\Psi(z)^{\mathsf T} w_*=v_I,\qquad
                    G(t)=w_*^{\mathsf T}f'(t).
\]
Thus \(G(z_j)\) equals the corresponding entry of \(v_I\).
Write \(B_*=\sup_t|G'(t)|\).
The cosine terms in \(G'\) are orthogonal, so
\[
     B_*\gg\|w_*\|\gg K^{-1/2},\qquad
                   \|G''\|_\infty\ll K^{3/2}B_* .                  \tag{14}
\]
The first bound uses \(\|v_I\|\ge1\).
The second follows by Cauchy–Schwarz on the derivative of the cosine series and the bound on its squared coefficient sum by \(2 B_*^2\).
A maximum of \(|G'|\) occurs on \([0,1/2]\) by evenness.

At every point of \(\mathcal E\) choose two adjacent unreserved strata within \(O(1/d)\) of such a maximum, including when it occurs at an endpoint.
This is possible since the reserved strata are separated by a number of intervals tending uniformly to infinity.
By (14), \(G'\) on these two strata has the sign at the maximum and modulus at least \(3B_*/4\) for large \(d\).
There are at most \(n\) choices of the pair.
For each fixed pair condition on all other samples.
Write \(u,v'\) for the two free variables in the rectangle.
Slice along lines of constant \(u+v'\) and differentiate in the direction \((1,-1)\), denoting this derivative by a dot.
If such a segment contains a point where the pair can be chosen as above, (11) gives a smooth solution throughout the segment.
Along it we have
\[
         \|\dot z\|
            \le O(K^{-1/2})\|f'(u)-f'(v')\|
            \ll K/d                                                   \tag{15}
\]
since \(|u-v'|\ll1/d\).
We check that the choice still controls the second derivative on the entire segment.

Fix the values of \(G,B_*,w_*\) at the point where the pair was chosen, using subscript \(0\) for these reference values.
By (15) the total change of \(z\) is \(O(K/d^2)\).
Using (12) in the two linear equations for \(w_*\) shows
\[
  \|w_*-w_{*,0}\|\ll (K^2/d^2)\|w_{*,0}\|,\qquad
  \|G'-G_0'\|_\infty\ll(K^{7/2}/d^2)B_{*,0}=o(B_{*,0}).
\]
Here \(\sup_t\|f''(t)\|\ll K^{3/2}\).
Twice differentiating (11), then multiplying by the current \(w_*^{\mathsf T}\), gives
\[
                \ddot V=-G'(u)-G'(v')-\sum_j G'(z_j)\dot z_j^2.      \tag{16}
\]
The original free terms of \(V\) are linear along that segment.
The last term in (16) is \(O(B_{*,0}K^2/d^2)=o(B_{*,0})\).
Thus \(\ddot V\) has constant sign and modulus at least \(c K^{-1/2}\) on the segment with an absolute \(c>0\).

For a twice differentiable function with second derivative of constant sign and modulus at least \(\beta>0\), its inverse image of an interval of length \(2\lambda\) has length \(O(\sqrt{\lambda/\beta})\).
The part where the first derivative has modulus at most \(\sqrt{\beta\lambda}\) has this length bound by monotonicity and the derivative lower bound.
On each of the at most two other intervals use the lower bound on the first derivative in modulus.
This proves the assertion.

On the segment \(|V|\le nA\).
There are \(O(dA)\) possible integers and each contributes length \(O(K^{1/4}\sqrt\lambda)\) in \(u\).
Use coordinates \((u,u+v')\) with Jacobian of absolute value one.
The sum coordinate varies over length \(O(1/d)\) and the original joint density is \(O(d^2)\).
Segments where the choice never occurs can be ignored in bounding this part of the event.
Summing over the pairs gives the bound
\[
       \Pr(\mathcal E,\ \operatorname{dist}(V,\mathbb Z)<\lambda)
                  \ll d^3 A K^{1/4}\sqrt\lambda .
\]
This bound also covers the case \(v_I=0\).
At each \(A,r\) there are at most \((2dA)^r\) vectors.
For \(\lambda=(dA)^{-10r}\) the sum of the bounds is
\[
               \ll d^3 K^{1/4}
                       \sum_{A\ge1} A\sum_{r\ge1}
                                     (2(dA)^{-4})^r=o(1).
\]
Using \(|1-e(t)|\ge4\operatorname{dist}(t,\mathbb Z)\) proves (13).
The argument on the original samples needs only the earlier linear bound.

<a id="stability"></a>
## Effect on all the powers at once

The events in (9) and \(\mathcal E\) have probabilities summing to more than one, and all other required estimates have failure probability \(o(1)\).
Fix samples in their intersection with (10), (13) for both lists and the simultaneous estimates for \(Z_{rs}\).
In this section a change refers to the replacement (11).
Each logarithm \(U(kt_i)\) before and after the change has modulus \(O(\log(2dk))\) by (13).
The same bound with \(k\) replaced by \(M\) holds for each \(U(rt_i\pm s t_l)\) at distinct indices.
It also holds at one index for a nonzero combined multiplier.
In particular \(W(k)\) changes by \(O(K\log(2dk))\).

For every \(j\ge1\), summing (9) with this extra error by Möbius inversion gives the lower bound for the new list
\[
 \begin{split}
 W_j(1)\ge {}&\mu\varphi(j)
   +\begin{cases}
           L j^\epsilon,& j\le R,\\
           -O(L j^{3\epsilon}),& j>R
     \end{cases}\\
    &-O\left(\tau(j)\big(j^{17/20}+K m_1+K\log(2dj)\big)\right).
 \end{split}                                                        \tag{17}
\]
Indeed for \(j\le R\) the inversion of the divisor sum in \(T_k\) is exact.
At larger \(j\), \(\tau(j)^2j^\epsilon\ll j^{3\epsilon}\) gives the bound.
The term involving \(j^{17/20}\) is at most \(\mu\varphi(j)/4\) for all sufficiently large \(j\) independently of \(d\).
For \(j\le R\) the other errors are \(o(L j^\epsilon)\), using \(m_1\le d^{\xi/16}\), and the bounded \(j\) cost is absorbed as well.
For \(j>R\) all errors together are \(o(\varphi(j))\) uniformly.
For instance \(L j^{-1+4\epsilon}=o(1)\) there by \(R=\lfloor d^{a+\xi/2}\rfloor\), and \(\log d\ll_\xi\log(2j)\) in this range.
Thus \(W_j(1)\ge\mu\varphi(j)/2\).
The factorization of \(\Phi_j(X^r)\) in [C1038 v1](Yin_C_G1038_v1.md#inversion) has factors of total degree \(r\varphi(j)\), so
\[
                          W_j(r)\ge\tfrac12\mu r\varphi(j).          \tag{18}
\]

We show that the change of \(Z_{rs}\) is \(o(M^{3/4})\) uniformly.
Terms involving two reserved indices cost \(O(K^2\log(2dM)/d)\) in total.
Terms involving a single reserved index and its own inverse, or the real pair, cost \(O_\mu(K\log(2dM)/d)\) apart from the unchanged leading powers of the real moduli.
For the real pair the remaining terms have the form \(\log|1-e^{-l\mu}e(t)|\) with \(l\ge1\).

For each reserved angle \(t\), old or new, treat its interaction with all unreserved angles as a sum of
\[
                   U(rt-su)+U(rt+su)
\]
and its version with \(r,s\) interchanged.
At the sample points truncate each \(U\) below at \(-100\log(2dM)\), which leaves the terms unchanged by (13).
In the conditional integral for the average law of \(u\) the change from truncation is \(O((2dM)^{-90})\), since that law has bounded density after multiplication by any integer \(s\ge1\) modulo one.
The full untruncated integral is \(o(d^{-1/2})\) for \(s<P_0\) and \(O(d^{-1/2}\log d)\) otherwise by (8).
The variation of the truncated function on the half circle is \(O(s\log(2dM))\), by the two monotone pieces of the chord length in each period.
The sum of its oscillations on the intervals is bounded by that variation.
With the average divided by \(n\), the absolute error between the sum at the unreserved samples and the full integral is at most
\[
                O\left(\left(\min(1,M/d)+K/d\right)
                                      \log(2dM)\right)
                       +O((2dM)^{-90}).
\]
Here each omitted interval costs \(O(\log(2dM)/n)\) and for \(M>d\) the supremum bound suffices.
Summing over \(K\) angles gives \(o(M^{3/4})\) including the integral terms.
In fact \(K d^{-1/2}\log d=o(1)\), \(K^2 d^{-1}\log d=o(1)\), and
\[
             \sup_{M\ge1}
               \frac{\min(1,M/d)\log(2dM)}{M^{3/4}}
                                  \ll d^{-3/4}\log d .
\]
This proves the assertion and leaves [C1038 v1, (6)](Yin_C_G1038_v1.md#plan) valid with error coefficient \(\delta\).

For its inversion formula (9), the required control of the removed pairs now follows from
\[
      |W(k)-k\mu|\ll L k^{2\epsilon}+k^{17/20}
                                + K m_1+K\log(2dk).
\]
Dividing the divisor sum of the errors at \(k=l(r+s)\) or \(l|r-s|\), \(l\mid j\), by \(d\) gives \(o(M\varphi(j))\) uniformly.
Indeed the right side is \(O((1+L)k^{17/20})\) for \(k\ge1\), with \(L=o(d)\), and \(\tau(j)j^{17/20}\ll\varphi(j)\).
Use zero for the omitted term at \(r=s\).
The divided main terms are \(2M\mu\varphi(j)/d\).
The [bounds (7)–(9) and the equal power case](Yin_C_G1038_v1.md#inversion) therefore give
\[
        B_j(r,s)\ge \tfrac12\mu M\varphi(j),\qquad
          B_1(r,s)\ge\log M+\mu M/8\quad (r\ne s).                   \tag{19}
\]

Finally (10) still holds because at most \(K\) terms changed.
Choose one of the two signs at each angle so that
\[
          \max_{1\le k\le d^{1000}}
                        \left|\sum_i e(\pm k t'_i)\right|
                                    \ll \sqrt d\log d,              \tag{20}
\]
where the sign at each \(i\) is fixed for all \(k\).
The imaginary parts with independent fair signs satisfy the same exponential moment bound used for (10).
Thus a choice exists, and the bound (13) is invariant under these signs.

<a id="mesh"></a>
## Rational approximation and the Galois action

Let \(P_*=X^b F_0(X+X^{-1})\) denote the corrected real polynomial.
The trace roots are distinct, separated from one another and from \(\pm2\) by at least \(d^{-60}\) for large \(d\).
Indeed use (13) on two indices with coefficients \(\pm1\), or on one index with coefficient two, in the identities
\[
    x+x^{-1}-y-y^{-1}=(x-y)(1-1/(xy)),\qquad
                     |x+x^{-1}\mp2|=|x\mp1|^2
                         \quad(|x|=1).
\]
In the second comparison use \(|1-x^2|\le2|x\mp1|\).
The exterior trace is fixed above two.

Keep the first \(K\) coefficients after the leading one of \(F_0\) exactly, which are integral and have the desired reductions by triangularity and (5).
For every other coefficient choose one in \(p^{-J}\mathbb Z\) with the required residue modulo \(m_1\).
Prescribe its numerator to vanish modulo \(p\) except at the constant term, where it is one modulo \(p\).
These choices are possible by simultaneous congruences since \(p\) is coprime to \(m_1\).
Nearest choices give error \(O_p(m_1p^{-J})\) per coefficient.
This gives \(F\) and \(P=X^bF(X+X^{-1})\) with (1), since \(p^J F\) reduces to the constant one.
The coefficient of \(X^b\) proves the exact denominator.

The [root estimate for this approximation in C984 v5](Yin_C_G0984_v5.md#approximation) applies directly.
On either side of each trace root at distance \(\exp(-d^7)\) the absolute value of \(F_0\) is at least \(\exp(-d^7)d^{-61(b-1)}\).
The error there is \(O_p(b\,m_1\,5^b p^{-J})\), smaller than this lower bound, so the two signs are preserved.
The \(b\) disjoint intervals contain all roots of \(F\), each with the same location relative to \([-2,2]\) as its original trace.
Inverting the trace map gives changes at most \(\exp(-d^6)\) in the circle angles and the exterior logarithm, since the inverse derivatives cost \(O_\mu(d^{30})\) on the indicated intervals.

At \(q_i\) the reductions of \(P\) are squarefree because distinct traces give disjoint pairs, with two distinct members since the trace avoids \(\pm2\).
Use the [residue Frobenius lift](../audits/literature/The26b/Yin_U001.md#the26b-u001) as in [C984 v5](Yin_C_G0984_v5.md#group).
All roots are integral there since \(P\) is monic over the local ring, and their reductions are distinct, so the action on the reduced roots determines the permutation.
On pairs we obtain a transitive group with a cycle of length \(b-1\).
A point stabilizer is therefore transitive on the other points and the group is doubly transitive.
At the third prime an odd common multiple of the other cycle lengths leaves only a transposition on pairs when used as a power of Frobenius.
Conjugating gives all transpositions.
At the last prime taking the \(h\)-th power fixes every root of the long factor lifted to \(P\) in the residue field, since both members over each trace are in the field of size \(q_4^h\).
It fixes the additional split linear pair if present and swaps precisely the pair above the nonsquare discriminant.
Thus the Galois group contains individual inversions and projects onto all permutations, which proves the full action and irreducibility.
Dividing any torsion monomial relation by the image under inversion at a nonzero exponent would make that representative torsion.
Transitivity and \(x_0>1\) exclude this.
It follows in particular that distinct roots have distinct positive powers at each common exponent, so the degrees are preserved.

<a id="transfer"></a>
## Transfer to all monomials

The bound (20) survives the angular perturbation because \(d^{1001}\exp(-d^6)\to0\).
The separation argument in [C984 v5](Yin_C_G0984_v5.md#separation) applies, using (13) and the same approximation error, denominator and degree.
Explicitly, up to \(A=\exp(d^4)\) the change of a circle monomial of support \(r\) is at most \(2\pi r A\exp(-d^6)=o((dA)^{-10r})\) uniformly.
For larger \(A\) that argument uses only nontorsion, at most \(b\) logarithms including the one at \(-1\), field degree at most \(d!\), and the [absolute height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \((J\log p+\sigma)/d=O_p(d^8)\) of the roots.
The [Baker–Wüstholz estimate](../audits/literature/Wus02/Yin_U001.md#logarithmic-form) enters at the inspected statement and normalization scope.
The order of magnitude of its multiplier is bounded above by \(\exp(O_p(d^2\log d))\) as in that proof, uniformly even in growing support.
Thus the two bounds for the negative logarithm of the distance from one in [C984 v4, (2)](Yin_C_G0984_v4.md#statement) hold with \(12r\log(dA)\) and \(\exp(d^3)\log(dA)\), respectively.

Now [C984 v4, (3)](Yin_C_G0984_v4.md#statement) applies with its \(s=\mu\), by (20) and these separation bounds.
It gives precisely the asymptotic formula after (3), since the group acts by all signed permutations and the extension multiplicities in the mean are equal as in [C984 v5](Yin_C_G0984_v5.md#norms).
In particular, for \(j>d^{40}\), \(W_j(1)=(1+o(1))\sigma\varphi(j)\).
For \(Mj>d^{40}\),
\[
             B_j(r,s)=(1-1/b)(1+o(1))\sigma(r+s)\varphi(j).
\]
Indeed there are \(4b(b-1)\) ordered choices from distinct pairs.
After removing the factor \(y^{s\varphi(j)}\), which has logarithmic mean zero by inversion, the ratio \(x^r/y^s\) gives the two-coordinate monomial.
The factor \(4b(b-1)/d^2\) equals \(1-1/b\).
These estimates imply (2) in the indicated ranges, using \(\log M=o(M)\) at large \(M\).

For \(j\le d^{40}\) in \(W_j(1)\), and \(Mj\le d^{40}\) in \(B_j(r,s)\), the perturbation changes the sums by \(o(1)\) uniformly.
Expand by the [divisor formula](Yin_C_G0984_v5.md#transfer) into logarithms at the powers indexed by the divisors of \(j\).
For terms involving only circle angles each original distance from one is at least \((d^{41})^{-20}\) by (13) and the change is \(O(d^{40}\exp(-d^6))\).
For a real root against a circle root, or for a single real root, remove the larger modulus first.
The remaining distance is bounded below by \(1-e^{-\mu/2}\) and both the logarithm of the removed modulus and the remaining term change by \(O_\mu(d^{40}\exp(-d^6))\).
There are at most \(d^2 j\) terms before normalization.
This proves the assertion and transfers (18) at \(r=1\) and (19) with the margins in (2).
For arbitrary \(r\) use the same factorization of \(\Phi_j(X^r)\) as in (18), now for the rational polynomial.
This finishes (2).
The complete product consequences follow by [adding the removed pairs](Yin_C_G1038_v1.md#inversion).

For support one, divide the bound on \(W_j(r)\) by \(d\), where \(r\) is the absolute exponent.
For support two, divide the bound on \(B_j(r,s)\) by \(d-2\), where \(r,s\) are the absolute exponents.
Since \(M\ge(r+s)/2\) and \(\sigma<2\mu\) these give (3).
The larger supports have already been treated.
Finally \(p^J P\) is primitive by (1) and has integral leading coefficient \(p^J\), proving the measure assertion.

<a id="limits"></a>
## The remaining arithmetic condition

The degree threshold may depend on the prescribed small real measure but is uniform in the indicated moduli and residues.
One can take smaller and smaller \(\mu\), increasing the even degree separately at each step.
The monic measures then tend to zero.
The integral ends of the polynomials and the monomial size inequalities survive on this sequence, but the primitive measures grow.
The test misses a denominator at the central coefficient, already visible in every value at a root of unity by (1).
The construction does not exclude an argument using exact integral product values, and the original question for integer polynomials remains open.

## Assessment history

### Decision growing-integral-ends-on-a-rational-orbit

| Field | Value |
| --- | --- |
| date | 2027-01-01T19:25 |
| status | proved |
| reason | I accept (1) through (3) and their simultaneous scope after R3421 and R3424. The triangular choice of the desired traces makes the correction small independently of the size of the integers selected. The sine matrix keeps the derivative invertible throughout the required ball. On each relevant conditional segment the second derivative has one sign with a quantitative lower bound, which supplies the separation estimate for every integer relation. The variation estimate for a truncated logarithm gives stability at all powers. The rational mesh retains the corrected blocks, the prescribed reductions and the signed action. The estimate for the largest exponents invokes the stated logarithm theorem at the recorded statement scope. Both the unprescribed integer coefficients and the polynomial may depend on the requested reduction. There is a genuine central denominator and its full cost remains in the primitive measure. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1038 v3](#statement) | Integral ends of length given by a power arbitrarily close to one half, prescribed reductions and simultaneous monomial inequalities on one rational orbit. |
| argument | [Local data](#local) | Four primes ensuring the full action. |
| argument | [Target traces](#density) | Coefficients in prescribed residue classes and two frequency ranges. |
| argument | [Angular estimates](#sampling) | Controlled errors before imposing the equalities. |
| argument | [Correction](#correction) | Uniform inverse bound and displacement. |
| argument | [Curvature](#separation) | Conditional segments and simultaneous separation. |
| argument | [All powers](#stability) | Single and mixed logarithms after correction. |
| argument | [Rational orbit](#mesh) | Exact denominator, field and root signature. |
| argument | [All monomials](#transfer) | Uniform estimates at short and long exponents. |
| argument | [Scope](#limits) | Cost of the primitive normalization. |
| dependency | [C1036 v9](Yin_C_G1036_v9.md#statement) | One-variable normalization. |
| dependency | [C1038 v1](Yin_C_G1038_v1.md#statement) | Single and paired products. |
| dependency | [C1036 v10](Yin_C_G1036_v10.md#frequencies) | Prime intervals. |
| dependency | [C984 v5](Yin_C_G0984_v5.md#approximation) | Choice of finite fields and perturbation in the trace variable. |
| dependency | [C1038 v1](Yin_C_G1038_v1.md#plan) | Uniform error targets. |
| dependency | [C1038 v1](Yin_C_G1038_v1.md#inversion) | Passage to primitive orders. |
| dependency | [C1038 v1](Yin_C_G1038_v1.md#profiles) | Fixed quadratic instructions. |
| dependency | [C1038 v1](Yin_C_G1038_v1.md#density) | Paired prime construction. |
| dependency | [C1038 v1](Yin_C_G1038_v1.md#sampling) | Stratified laws and expectations. |
| dependency | [C1038 v1](Yin_C_G1038_v1.md#means) | Correction from the omitted intervals. |
| dependency | [C1038 v1](Yin_C_G1038_v1.md#deviations) | Conditional variance and moment argument. |
| dependency | [C1038 v1](Yin_C_G1038_v1.md#simultaneous) | Union over all powers. |
| dependency | [C1038 v1](Yin_C_G1038_v1.md#linear) | Single-variable fourth moments. |
| dependency | [The26b](../audits/literature/The26b/Yin_U001.md#the26b-u001) | Residue Frobenius in a finite Galois field. |
| dependency | [C984 v5](Yin_C_G0984_v5.md#group) | Signed action and conjugates. |
| dependency | [C984 v5](Yin_C_G0984_v5.md#separation) | Change of angles and very large exponents. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height with primitive leading coefficient. |
| dependency | [Wus02](../audits/literature/Wus02/Yin_U001.md#logarithmic-form) | Linear form in complex logarithms at statement level. |
| dependency | [C984 v4](Yin_C_G0984_v4.md#statement) | Estimate for arbitrary supports and large exponents. |
| dependency | [C984 v5](Yin_C_G0984_v5.md#norms) | Galois mean and normalization. |
| dependency | [C984 v5](Yin_C_G0984_v5.md#transfer) | Divisor expansion on bounded ranges. |
| support | [C984 v5](Yin_C_G0984_v5.md#statement) | Prior rational example. |
| support | [C910 v15](Yin_C_G0910_v15.md#statement) | Earlier fixed prefix and cyclotomic specializations. |
| review | [R3421](../audits/reviews/Yin_R_G3421_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3424](../audits/reviews/Yin_R_G3424_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-growing-integral-ends-on-a-rational-orbit)
