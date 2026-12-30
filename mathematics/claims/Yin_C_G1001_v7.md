---
author: Yin
---

# A lower bound for the number of norm directions and exclusion of all pairs of lifts

<a id="origin"></a>
## Can the differences of the selected lifts suffice?

On 30 December 2026 UTC I proposed this project deduction as a strategy delegate for Sheng Yin and developed the argument as a proof delegate under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The question comes from the [ordered returns in S1](../strategies/Yin_S_G0001.md#ordered).
The [necessary number of directions in C1001 v6, (14)](Yin_C_G1001_v6.md#pairs) has exponential rate below \(\log 2\) per input digit.
The number of pairs of the selected lifts could therefore meet that bound.

We estimate the distribution of the relative norm modulo five under an auxiliary product law and pay for the change back to the original digit law.
This raises the necessary rate above \(\log 2\).
A separate estimate for each trace coordinate uses the distribution of differences of disjoint digit pairs.
The earlier reviews [R2896](../audits/reviews/Yin_R_G2896_v1.md#finding) and [R2905](../audits/reviews/Yin_R_G2905_v1.md#finding) concern the inputs from C1001 v5 and v6, respectively.

<a id="statement"></a>
## Direction counts for a positive probability of small measure

Use natural logarithms and the [one-variable formula of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure),
\[
 m\left(a\prod_j(X-\gamma_j)\right)
   =\log|a|+\sum_j\log\max(1,|\gamma_j|),\qquad a\ne0,
\]
with multiplicities.
Take a sequence of monic irreducible reciprocal \(P\in\mathbb Z[X]\) with \(P(0)=1\), \(d=\deg P=2g\to\infty\) and \(0<\mu=m(P)\to0\).
For a root \(\alpha\) put
\[
 t=\alpha+\alpha^{-1},\qquad F_0=\mathbb Q(t),\qquad
 P(X)=X^g S(X+X^{-1}),\qquad N=d^2 .
\]
Use the [length \(d\) experiment of C1001 v5](Yin_C_G1001_v5.md#statement).
For independent uniform sign words \(x,y\) of length \(N\) in ascending powers, condition on \(x(\alpha)=y(\alpha)\) and write \(W=(x-y)/2\).
Independently choose \(k\) uniformly from \(1,\ldots,d-1\).
Given \(k\) and the digits of \(W\) in \([0,(k-1)d)\cup[kd,(k+1)d)\), draw \(W'\) conditionally independently with the same conditional law as \(W\).
Let \(\sigma\) be the law of \(B\) and \(\mathcal S_d\) its support, where
\[
 B_p=W_{kd-1-p}-W'_{kd-1-p}\qquad(0\le p<d).
\]
Write \(\mathcal A=\{-2,-1,0,1,2\}\), \(\rho=(1,4,6,4,1)/16\) in this order and \(h(\rho)=-\sum_z\rho(z)\log\rho(z)\).

For \(b\in\mathcal A^d\) set \(b(X)=\sum_{p=0}^{d-1}b_pX^p\) and \(n_b=b(\alpha)b(\alpha^{-1})\).
Represent elements of \(F_0\) by polynomials \(H\in\mathbb Q[T]\) of degree below \(g\) evaluated at \(t\).
Test either \(H\) in its own variable or its lift
\[
                   \mathcal L(H)=X^{g-1}H(X+X^{-1}).
\]
A small output means a nonzero polynomial whose primitive integer representative with positive leading coefficient has measure at most
\[
                         B_d=\tfrac14\log d-\log\log d .
\]
This includes measure zero.
Removing an initial monomial preserves the test.
All tests here precede common polynomial division.

For a finite set \(\mathcal D\subset F_0^\times/\mathbb Q^\times\) chosen before sampling, let \(\mathcal H(\mathcal D)\) consist of the \(b\ne0\) for which some \([v]\in\mathcal D\) gives a small output from \(v n_b\) in either presentation.
The test is independent of the representative of \([v]\).
Define
\[
 \omega(z)=\frac{1+(49/100)\cos(2\pi z/5)}5,\qquad
 K=\sum_{z\in\mathcal A}\rho(z)\log\frac{\rho(z)}{\omega(z)},\qquad
 \gamma=\tfrac12\log5-2K .
\]
If \(\sigma(\mathcal H(\mathcal D))\) stays bounded below by a positive constant on a subsequence, then on that subsequence
\[
 \boxed{\quad \log|\mathcal D|\ge d(\gamma-o(1)),\qquad
                     \gamma>\log2+\frac1{50} .\quad}                \tag{1}
\]

Take the common power of two \(q\) and family \(\mathcal W\) of more than \(2^g\) lifts of distinct new characters from C1001 v5, writing \(q\) for its modulus \(m\).
Fix any \(\mathcal F\subseteq\mathcal W\) of size \(2^g\) before choosing the input.
For one \(\beta_i\) of modulus at most one from each reciprocal pair put \(t_i=\beta_i+\beta_i^{-1}\), \(\delta_i=\beta_i-\beta_i^{-1}\) and \(\ell_i=-\log|\beta_i|\).
Use the [polynomials and readings of C1001 v6, (1)–(3)](Yin_C_G1001_v6.md#statement),
\[
 \begin{aligned}
 w_i&=\overline{f_w(t_i)/(\delta_i S'(t_i))},
       & f_w&\in\mathbb Z[T],\qquad \deg f_w<g,\\
 (U_d(w))_{jp}&=\Re\sum_i\overline{w_i}
          (\beta_i^{j+p+1}-\beta_i^{-j-p-1}),
       & 0&\le j,p<d .
 \end{aligned}
\]
Keep the original event
\[
 \begin{aligned}
 \tau_d&=\frac1d\sum_i\min\{1,1/d+d\ell_i\},\\
 \mathcal B_0&=\left\{b\in\mathcal S_d:
          2^{-g}\sum_{w\in\mathcal F}\|U_d(w)b/q\|_2^2
                           \le(256/\pi)\tau_d\right\}.
 \end{aligned}                                                       \tag{2}
\]
For \(w\ne w'\) in \(\mathcal F\) write \(f=f_w-f_{w'}\).
Define the integral polynomials \(A_f,C_f,R_f\) of degree below \(g\), allowing zero, by
\[
 \begin{aligned}
 \alpha^{1-g}f(t)b(\alpha)&=A_f(t)+\alpha C_f(t),\\
 R_f&=(A_f^2+T A_f C_f+C_f^2)\bmod S .
 \end{aligned}                                                       \tag{3}
\]
Let \(\mathcal E_{\rm pair}\subseteq\mathcal A^d\) consist of the inputs giving a small output from at least one of the three polynomials in (3) in either presentation for some pair.
The pair, polynomial and presentation can all depend on the input.
Uniformly for these subfamilies there is an absolute \(c>0\) such that eventually
\[
 \boxed{\begin{aligned}
 \rho^{\otimes d}(\mathcal E_{\rm pair})&\le e^{-cd},
 \qquad \sigma(\mathcal E_{\rm pair})=o(1),\\
 \sigma(\mathcal B_0\setminus\mathcal E_{\rm pair})&\ge\tfrac12-o(1),\\
 \log|\mathcal B_0\setminus\mathcal E_{\rm pair}|
      &\ge d(h(\rho)-o(1))>d\log4 .
 \end{aligned}}                                                     \tag{4}
\]
The necessary bound (1) also holds when the probability in its hypothesis is conditional on \(\mathcal B_0\).

<a id="lines"></a>
## Rational directions and residues of the norm

By [C1001 v6, recovery of the coordinates](Yin_C_G1001_v6.md#order), \(S\) is the monic minimal polynomial of \(t\) of degree \(g\), and
\[
 \mathbb Z[\alpha]=\mathbb Z[t]\oplus\alpha\mathbb Z[t],
 \qquad \mathbb Z[t]\simeq\mathbb Z[T]/(S).
\]
Write \(A^{(0)}(t),C^{(0)}(t)\) for the coordinates of \(\alpha^{1-g}b(\alpha)\).
The map from the \(d\) digits to these two coefficient lists is unimodular.
The involution interchanging \(\alpha\) and \(\alpha^{-1}\) gives
\[
 n_b=A^{(0)}(t)^2+tA^{(0)}(t)C^{(0)}(t)+C^{(0)}(t)^2 .
\]
In particular \(n_b\in\mathbb Z[t]\), and \(n_b\ne0\) for \(b\ne0\) since \(\deg b<d\).

The number of possible small output directions is \(\exp(o(d))\) by [C1001 v6, (7)](Yin_C_G1001_v6.md#count), which allows repetitions and degrees up to \(d\).
The degrees in our two presentations are at most \(g-1\) and \(d-2\).
The lift is injective, so each output direction determines at most one rational line in \(F_0\) in each presentation.
As in [C1001 v6, (10)](Yin_C_G1001_v6.md#directions), divide that line by \(v\) in \(F_0\) before reducing modulo five.
Its intersection with \(\mathbb Z[t]\) is generated by a primitive coefficient vector, since a rational multiple of such a vector is integral only for an integral multiplier.
Thus the residues of \(n_b\) for \(b\in\mathcal H(\mathcal D)\) lie in a set of size at most
\[
                       5|\mathcal D|\exp(o(d))                      \tag{5}
\]
in \(R=\mathbb F_5[T]/(\bar S)\), where the bar denotes reduction modulo five.
The bound is uniform even when an integral representative of a multiplier reduces to a zero divisor.

<a id="rank"></a>
## Ranks of the quadratic forms over the five-element field

The alphabet maps bijectively onto \(\mathbb F_5\).
After the unimodular change above, write \(a,c\in R\) for the two residues.
The invertible change \(u=a+Tc/2,\ v=c/2\) gives
\[
                        n_b\bmod5=u^2-(T^2-4)v^2 .
\]
For an \(\mathbb F_5\)-linear functional \(L\) on \(R\), let
\[
 I_L=\{x\in R:L(xy)=0\text{ for every }y\in R\}.
\]
This is an ideal because \(L((zx)y)=L(x(zy))\).
Its inverse image in \(\mathbb F_5[T]\) is generated by a unique monic divisor \(D_L\) of \(\bar S\).
Put \(h=\deg D_L\).
The symmetric pairing \(L(xy)\) has radical \(I_L\) and induces a nondegenerate pairing on the \(h\)-dimensional quotient \(R/I_L\).

For \(J=T^2-4\), the radical of \(L(Jxy)\) consists of the \(x\) for which \(Jx\in I_L\).
On \(R/I_L\) the kernel of multiplication by \(J\) consists of multiples of \(D_L/\gcd(D_L,J)\) modulo \(D_L\).
It has dimension \(\deg\gcd(D_L,J)\).
Since two is invertible, the rank \(r_L\) of the symmetric matrix of the form \(L(n_b\bmod5)\) in the original digits is therefore
\[
             r_L=2h-\deg\gcd(D_L,T^2-4)\ge2h-2 .                    \tag{6}
\]
This formula also covers \(L=0\) and arbitrary multiplicities in \(\bar S\).

For a given \(D_L\) there are at most \(5^h\) choices of \(L\), since \(I_L\subseteq\ker L\).
The number of possible divisors is \(\exp(o(d))\) uniformly in \(\bar S\).
Indeed if \(\bar S=\prod_\pi \pi^{e_\pi}\) is its factorization into monic irreducibles, their contribution to the logarithm of the divisor count is \(\sum_\pi\log(e_\pi+1)\).
For a fixed integer \(a\ge1\) the finitely many possible factors of degree at most \(a\) contribute \(O_a(\log(2g))\).
The others contribute at most \(g\log2/(a+1)\) since \(e+1\le2^e\).
First let \(g\) and then \(a\) tend to infinity.

<a id="sums"></a>
## A second moment for the norm under the auxiliary law

Let \(\psi(s)=\exp(2\pi\mathrm i s/5)\) on \(\mathbb F_5\), using any integer representative.
The density of \(\omega\) relative to uniform measure is
\[
       5\omega(z)=1+\frac{49}{200}\bigl(\psi(z)+\psi(-z)\bigr).
\]
Its Fourier coefficients have absolute sum \(M=149/100\).
The bound \(5\omega(z)\ge51/100\) gives positivity, and summing the two nonconstant characters gives zero, so the masses sum to one.

We bound the mean of \(\psi(L(n_b\bmod5))\) under \(\omega^{\otimes d}\).
Choose \(r_L\) standard coordinate vectors whose classes form a basis modulo the radical of the symmetric form in (6).
The restriction to their span is nonsingular, since the induced form on the quotient is nondegenerate.
Fix the other digits.
The phase is now a quadratic polynomial in \(r_L\) variables with nonsingular quadratic part, and the remaining digits still have product law \(\omega^{\otimes r_L}\).

For a symmetric invertible matrix \(A\) of size \(r\) over \(\mathbb F_5\) and an affine linear function \(\ell\), the normalized sum for \(Q(x)=x^{\mathsf T}Ax+\ell(x)\) satisfies
\[
 \left|5^{-r}\sum_x\psi(Q(x))\right|^2
  =5^{-2r}\sum_y\psi(Q(y)-Q(0))\sum_x\psi(2x^{\mathsf T}Ay)
  =5^{-r}.
\]
The first equality uses the difference \(Q(x+y)-Q(x)\), and only \(y=0\) survives in the second.
This is the elementary differencing argument for quadratic Gauss sums attributed to [Sou07, Winter 2007 notes, p. 15, in C143 v1](Yin_C_G0143_v1.md#projection-jump-source-and-contribution-boundary).
The [finite-field calculation in L462 v8](../ledger/Yin_L_G0462_v8.md#odd-prime-count) also uses this magnitude.
The displayed proof includes the affine term and all dimensions needed here.

Expand the product of the \(r_L\) densities in additive characters.
The shifts only change the linear term in the phase, and the absolute sum of the coefficients is \(M^{r_L}\).
Averaging over the fixed digits gives
\[
 \left|\mathbb E_{\omega^{\otimes d}}\psi(L(n_b\bmod5))\right|
                      \le (M/\sqrt5)^{r_L}.                         \tag{7}
\]
This includes rank zero.

Let \(p(z)=\Pr_{\omega^{\otimes d}}(n_b\bmod5=z)\) for \(z\in R\).
Summing \(\psi(L(z-z'))\) over all \(L\) gives \(5^g\) when \(z=z'\) and zero otherwise.
Consequently
\[
 \begin{aligned}
 5^g\sum_{z\in R}p(z)^2
    &=\sum_L\left|\mathbb E_{\omega^{\otimes d}}
                          \psi(L(n_b\bmod5))\right|^2\\
    &\le (M/\sqrt5)^{-4}
       \sum_{D\mid\bar S,\ D\ {\rm monic}} (M^4/5)^{\deg D}
     \le \exp(o(d)).
 \end{aligned}                                                       \tag{8}
\]
Indeed (6) and (7) bound the contribution of a single divisor of degree \(h\) by \(5^h(M/\sqrt5)^{4h-4}\).
Here \(M^4/5=492884401/500000000<1\), so the divisor count suffices.
Applying Cauchy–Schwarz to (5) and (8) yields
\[
 \omega^{\otimes d}(\mathcal H(\mathcal D))
               \le |\mathcal D|^{1/2}5^{-g/2}\exp(o(d)).             \tag{9}
\]

<a id="margin"></a>
## The cost of returning to the digit law

Under \(\rho\) the variable \(\log(\rho(z)/\omega(z))\) has mean \(K\) and is bounded.
For each fixed \(\varepsilon>0\), its sum on \(d\) independent digits exceeds \(d(K+\varepsilon)\) with probability at most \(e^{-c_\varepsilon d}\) for some \(c_\varepsilon>0\).
Indeed the logarithm of the moment generating function of the centered variable is \(O(s^2)\) near zero by Taylor expansion, so exponential Markov with a sufficiently small fixed \(s>0\) gives the bound.
On the complement the density of \(\rho^{\otimes d}\) relative to \(\omega^{\otimes d}\) is at most \(\exp(d(K+\varepsilon))\).
Thus (9) gives
\[
 \rho^{\otimes d}(\mathcal H(\mathcal D))
 \le e^{-c_\varepsilon d}
   +|\mathcal D|^{1/2}\exp\bigl(-d\gamma/2+d\varepsilon+o(d)\bigr).
                                                                    \tag{10}
\]

We verify the strict margin in (1) with rational bounds.
Write \(u_j=5\omega(j)\) for \(j=0,1,2\).
The masses of the absolute digits under \(\rho\) are \(3/8,4/8,1/8\), giving
\[
 e^{8K}=\frac{(15/8)^3(5/4)^4(5/16)}{u_0^3u_1^4u_2}.
\]
The identities \(2\cos(2\pi/5)=(\sqrt5-1)/2\) and \(2\cos(4\pi/5)=-(1+\sqrt5)/2\) follow by pairing inverse fifth roots in the sum of all fifth roots.
Squaring shows \(2236/1000<\sqrt5<2237/1000\), whence
\[
 u_0=\frac{149}{100},\qquad u_1>\frac{1151}{1000},\qquad
 u_2>\frac{603}{1000},\qquad
 u_0^3u_1^4u_2>
 \frac{3500881509272416824447}{10^{21}}>\frac72 .
\]
It follows that
\[
 e^{4(\gamma-\log2)}
   =\frac{25}{16}e^{-8K}>
     \frac{458752}{421875}>\frac{25}{23},
\]
where the last cross products differ by \(4421\).
Since \(\log x>1-1/x\) for \(x>1\), this proves \(\gamma-\log2>1/50\).

By the [entropy comparison of C1001 v5, (18) and (20)](Yin_C_G1001_v5.md#entropy) and its [application to the reversed difference](Yin_C_G1001_v5.md#inputs),
\[
 \sigma(E)\log\frac1{\rho^{\otimes d}(E)}
   \le \mathsf D(\sigma\Vert\rho^{\otimes d})+\log2
   \le\frac{4\mathcal R}{d-1}+\log2=o(d),                            \tag{11}
\]
for each nonempty \(E\subseteq\mathcal A^d\), where \(\mathcal R\) is the negative logarithm of the unconditioned return probability.
Here \(\mathcal R\le d\log(4N)+(N-1)\mu=o(N)\) by [C1001 v1, (1)](Yin_C_G1001_v1.md#endpoints).
If the conclusion about \(|\mathcal D|\) in (1) failed, a further subsequence would have \(\log|\mathcal D|/d\le\gamma-\delta\) for some fixed \(\delta>0\).
Taking \(\varepsilon=\delta/4\) in (10) would give exponentially small reference probability and hence actual probability \(o(1)\) by (11).
This proves (1).

<a id="pairs"></a>
## Applying the bound to the relative norms

Each \(f=f_w-f_{w'}\) in (3) is nonzero at \(t\) by distinctness of the lifts and the representation in degrees below \(g\).
Linearity in the lift and the [trace recovery in C1001 v6](Yin_C_G1001_v6.md#order) give (3) from the difference of the integer readings.
The same recovery from the readings divided by \(q\) gives \(A_f/q,C_f/q\) and relative norm \(R_f/q^2\).
These scalars preserve the primitive directions.
The involution gives \(R_f(t)=f(t)^2 n_b\).
We use the original family only to form the differences, with no character selection assumption on a difference itself.

The set \(\mathcal D_{\mathcal F}=\{[(f_w(t)-f_{w'}(t))^2]:w,w'\in\mathcal F,\ w\ne w'\}\) has at most \(\binom{2^g}{2}<2^d\) elements.
The norm event is \(\mathcal H(\mathcal D_{\mathcal F})\).
Taking \(\varepsilon=1/200\) in (10) gives an exponential upper bound with an absolute positive exponent by the strict margin just proved.

<a id="digits"></a>
## Applying the digit distribution to each trace coordinate

Use the polynomials \(V_0=0,V_1=1,V_{j+1}=TV_j-V_{j-1}\).
By [C1001 v6, (11)](Yin_C_G1001_v6.md#divisors) the unweighted coordinates are
\[
 \begin{aligned}
 A^{(0)}&=\sum_{j=1}^g (b_{g-j}-b_{g+j})V_j,\\
 C^{(0)}&=\sum_{j=1}^g (b_{g-1+j}-b_{g-1-j})V_j,
 \end{aligned}
\]
with zero extension of \(b\).
For \(1\le j\le g\) the \(V_j\) form a basis by their successive degrees and leading coefficient one.
For either coordinate separately, its first \(g-1\) entries in this basis are differences of disjoint digit pairs.

Multiplication by \(f(t)\) on \(F_0\) is invertible over \(\mathbb Q\).
A prescribed small direction for a coordinate in (3), undoing the lift when needed, therefore specifies at most one rational line for its unweighted coordinate.
Projection onto the first \(g-1\) entries gives a line or zero.
Its intersection with \(\{-4,\ldots,4\}^{g-1}\) has at most nine points, by projection onto any nonzero component of a generator in the line case.
The two presentations, the output count in [C1001 v6, (7)](Yin_C_G1001_v6.md#count) and the unordered pair count give at most \(2^d\exp(o(d))\) possible vectors for either coordinate.
Switching the order of the pair only changes its sign.

Under \(\rho^{\otimes d}\) each of these \(g-1\) entries independently has the difference law
\[
              \xi=(1,8,28,56,70,56,28,8,1)/256 .
\]
This follows by convolving the symmetric digit law with itself.
We have \(\sum_j\xi(j)^2=12870/65536<1/4\).
By Cauchy–Schwarz the reference probability for each coordinate is at most
\[
     \left(2^d\exp(o(d))(12870/65536)^{g-1}\right)^{1/2}
                          =\exp(-\Omega(d))
\]
since \(d=2g\).
Summing the two coordinate bounds and the norm bound proves the first assertion of (4).
Equation (11) gives the second.

<a id="support"></a>
## The common set of actual differences

For every chosen lift, [C1001 v5, (3)](Yin_C_G1001_v5.md#statement) bounds the mean squared norm of the real readings \(U_d(w)B/q\) by \((128/\pi)\tau_d\).
Averaging over \(\mathcal F\) on the same input and applying Markov's inequality gives \(\sigma(\mathcal B_0)\ge1/2\).
In particular a fixed positive conditional probability in (1) gives a fixed positive unconditional probability.
Removing \(\mathcal E_{\rm pair}\) leaves mass at least \(1/2-o(1)\).
By [C1001 v6, (13)](Yin_C_G1001_v6.md#law), every such event has logarithmic cardinality at least \(d(h(\rho)-o(1))\).
Here \(h(\rho)-\log4=\log(32/27)/8>0\), giving (4).

<a id="limits"></a>
## Scope on strict records

The probability bound holds for every prescribed subfamily with uniform error.
The surviving inputs may depend on the subfamily.
The argument leaves open success on exceptional inputs of vanishing actual probability and makes no estimate for a pair after common polynomial division.

For [shrinking strict records](Yin_C_G0933_v35.md#records) write \(M(n)\) for the minimum positive total logarithmic measure through degree \(n\), so \(\mu=M(d)<M(d-1)\).
On the [selection of C904 v321, (1)](Yin_C_G0904_v321.md#statement), put \(\kappa=\min(1,\log(M(g)/\mu))\).
As in [C1001 v6, comparison with earlier degrees](Yin_C_G1001_v6.md#limits), a primitive output \(Q\) with \(\deg Q\le g\) and \(0<m(Q)<e^\kappa\mu\) would contradict minimality.
For \(g<\deg Q<d\), \(0<m(Q)\le\mu\) would suffice.
Both tests lie within the threshold \(B_d\) eventually.
The proof of (4) requires no comparison with earlier degrees.
It supplies no upper bound of the kind proposed in [C1001 v5, (21)](Yin_C_G1001_v5.md#limits).

## Assessment history

### Decision all-prescribed-pairs

| Field | Value |
| --- | --- |
| date | 2026-12-30T17:25 |
| status | proved |
| reason | I adopt (1)–(11) after R2928. I checked the multiplication pairing at repeated factors, the exact entropy cost from the auxiliary digit law, the rational lower estimate on the margin, and the number of rational lines available over all pairs. The family is chosen before the input. The output choice may depend on the input. The bounds precede common polynomial division and leave support of vanishing actual probability open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1001 v7](#statement) | A necessary rate above log two for directions of small relative norms, with simultaneous exclusion of small nonzero primitive coordinates and norms from all pairs on the stated large set. |
| argument | [Rational directions](#lines) | Lines and residues before reducing modulo five. |
| argument | [Quadratic forms](#rank) | Rank over the trace quotient with repeated factors. |
| argument | [Digit weights](#sums) | Quadratic estimates and the second moment. |
| argument | [Reference law](#margin) | Rational margin and entropy transfer to actual inputs. |
| argument | [Relative norms](#pairs) | Directions available to lift pairs. |
| argument | [Two coordinates](#digits) | Counting prescribed directions with disjoint digit pairs. |
| argument | [Actual support](#support) | Uniformity over prescribed families. |
| argument | [Scope](#limits) | Restrictions on the small measure test. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| dependency | [C1001 v5](Yin_C_G1001_v5.md#statement) | Lifts and sampling experiment. |
| dependency | [C1001 v6](Yin_C_G1001_v6.md#statement) | Original threshold and two presentations. |
| dependency | [C1001 v6](Yin_C_G1001_v6.md#order) | Coordinates and relative norm. |
| dependency | [C1001 v6](Yin_C_G1001_v6.md#count) | Number of small output directions. |
| dependency | [C1001 v6](Yin_C_G1001_v6.md#directions) | Rational lines and the reduction test. |
| dependency | [C1001 v5](Yin_C_G1001_v5.md#entropy) | Entropy transfer. |
| dependency | [C1001 v5](Yin_C_G1001_v5.md#inputs) | Reference law of a difference. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#endpoints) | Endpoint probability. |
| dependency | [C1001 v6](Yin_C_G1001_v6.md#divisors) | Counting divisors. |
| dependency | [C1001 v6](Yin_C_G1001_v6.md#law) | Block law and support. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record convention. |
| dependency | [C904 v321](Yin_C_G0904_v321.md#statement) | Earlier degree selection. |
| dependency | [C1001 v6](Yin_C_G1001_v6.md#limits) | Positive measure comparison. |
| support | [C1001 v6](Yin_C_G1001_v6.md#pairs) | Earlier direction count. |
| support | [C143 v1](Yin_C_G0143_v1.md#projection-jump-source-and-contribution-boundary) | Attribution of differencing. |
| support | [L462 v8](../ledger/Yin_L_G0462_v8.md#odd-prime-count) | Odd prime comparison. |
| support | [C1001 v5](Yin_C_G1001_v5.md#limits) | Earlier proposed upper bound. |
| support | [R2896](../audits/reviews/Yin_R_G2896_v1.md#finding) | Earlier signed reading estimates. |
| support | [R2905](../audits/reviews/Yin_R_G2905_v1.md#finding) | Earlier trace order estimate. |
| review | [R2928](../audits/reviews/Yin_R_G2928_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-all-prescribed-pairs)
