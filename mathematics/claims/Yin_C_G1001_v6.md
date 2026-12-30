---
author: Yin
---

# Mahler measure of the two trace coordinates and the relative norm of a short block

<a id="origin"></a>
## Can small readings produce a polynomial of smaller degree?

On 30 December 2026 UTC I investigated [the ordered sums in S1](../strategies/Yin_S_G0001.md#ordered) as a strategy delegate for Sheng Yin and developed the following argument as a proof delegate under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher asked whether the many short inputs in [C1001 v5](Yin_C_G1001_v5.md#inputs) yield competitors for the least positive measure through an earlier degree.
The [selection in C904 v321](Yin_C_G0904_v321.md#comparison) allows a quantitative increase in measure through half the original degree.

The earlier reviews [R2896](../audits/reviews/Yin_R_G2896_v1.md#finding) and [R2890](../audits/reviews/Yin_R_G2890_v1.md#finding) cover the inputs from C1001 v5 and C904 v321, respectively.
The trace pairing gives two integral coordinates and their relative norm.
We estimate the denominator of the normalized norm and count the inputs giving small total measure after primitive normalization.
We also allow arbitrary common division of the two coordinates.
The remaining inputs still satisfy the lower count for small readings with the original characters.

<a id="statement"></a>
## Three polynomials from the same readings

Use natural logarithms and the [one-variable formula of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure),
\[
 m\left(a\prod_j(X-\gamma_j)\right)
   =\log|a|+\sum_j\log\max(1,|\gamma_j|),\qquad a\ne0,
\]
with multiplicities.
Take a sequence of monic irreducible reciprocal \(P\in\mathbb Z[X]\) with \(P(0)=1\), \(d=\deg P=2g\to\infty\) and \(0<\mu=m(P)\to0\).
For a root \(\alpha\) put
\[
 \begin{gathered}
 F=\mathbb Q(\alpha),\quad O=\mathbb Z[\alpha],\quad
 t=\alpha+\alpha^{-1},\quad F_0=\mathbb Q(t),\quad P(X)=X^g S(X+X^{-1}),\\
 N=d^2,\quad \Delta=|\operatorname{disc}P|^{1/d},\quad
 \eta=\log(d/\Delta),\quad
 D=\bigl(|\operatorname{disc}P|\,|P(1)P(-1)|\bigr)^{1/(2d)},\quad
 \lambda=\sqrt{2/\pi}.
 \end{gathered}
\]
Choose one \(\beta_i\) of modulus at most one from each reciprocal pair and set \(t_i=\beta_i+\beta_i^{-1}\), \(\delta_i=\beta_i-\beta_i^{-1}\) and \(\ell_i=-\log|\beta_i|\).
Thus \(\sum_i\ell_i=\mu\).

Use the length \(d\) experiment of [C1001 v5, (1)–(8)](Yin_C_G1001_v5.md#statement).
For independent uniform sign words \(x,y\) of length \(N\) in ascending powers, condition on \(x(\alpha)=y(\alpha)\) and denote this law by \(\Pr_N\).
Write \(W=(x-y)/2\) and \(J=\{j:W_j=0\}\).
Independently choose \(k\) uniformly from \(1,\ldots,d-1\).
Given \(k\) and the digits of \(W\) in \([0,(k-1)d)\cup[kd,(k+1)d)\), sample \(W'\) conditionally independently with the same conditional law as \(W\).
Let \(\sigma\) be the law of \(B\) and \(\mathcal S_d\) its support, where
\[
 B_p=W_{kd-1-p}-W'_{kd-1-p}\quad(0\le p<d).
\]
Use the alphabet \(\mathcal A=\{-2,-1,0,1,2\}\) and the reference law \(\rho=(1,4,6,4,1)/16\) in that order.
Write \(h(\rho)=-\sum_z\rho(z)\log\rho(z)\).

Define the weights and geometric mean by
\[
 T_i=\sum_{v\ne j}\Pr_N(v,j\in J)|\beta_i|^{2|v-j|},
 \qquad L_N=\left(\prod_{i=1}^g T_i\right)^{1/(2g)},
 \qquad \tau_d=\frac1d\sum_{i=1}^g\min\{1,1/d+d\ell_i\},
\]
using ordered pairs of positions in \([0,N)\).
Take the common power of two \(q\) and the family \(\mathcal W\) of more than \(2^g\) lifts of distinct new characters supplied by C1001 v5, writing \(q\) for its modulus \(m\).
Fix any \(\mathcal F\subseteq\mathcal W\) with \(|\mathcal F|=2^g\) before choosing the input.
For \(w\in\mathcal F\), the [dual coordinates of C1001 v2, (6)](Yin_C_G1001_v2.md#discriminant) give a unique nonzero \(f_w\in\mathbb Z[T]\) of degree below \(g\) with
\[
 w_i=\overline{\frac{f_w(t_i)}{\delta_iS'(t_i)}},\qquad
 \sum_i T_i|w_i|^2\le\lambda^2 q^2 g,\qquad
 \frac{L_N}{2\Delta}\le q<\frac{16L_N}{D}.                         \tag{1}
\]
For \(b\in\mathcal A^d\), write \(b(X)=\sum_{p=0}^{d-1}b_pX^p\).
The readings before reduction modulo one are \(U_d(w)b/q\), where
\[
 (U_d(w))_{jp}=\Re\sum_i\overline{w_i}
       (\beta_i^{j+p+1}-\beta_i^{-j-p-1})\qquad(0\le j,p<d).
\]
Keep the original set of small readings on the support,
\[
 \mathcal B_0=\left\{b\in\mathcal S_d:
 \frac1{2^g}\sum_{w\in\mathcal F}\|U_d(w)b/q\|_2^2
                         \le(256/\pi)\tau_d\right\}.                 \tag{2}
\]

Define \(A_w,C_w,R_w\in\mathbb Z[T]\) of degree below \(g\), allowing zero, by
\[
 \begin{aligned}
 \alpha^{1-g} f_w(t)b(\alpha)&=A_w(t)+\alpha C_w(t),\\
 R_w&=(A_w^2+T A_w C_w+C_w^2)\bmod S.
 \end{aligned}                                                       \tag{3}
\]
We suppress \(b\) from these polynomials.
Use either \(H\) itself in its own variable or the reciprocal lift
\[
                      \mathcal L(H)=X^{g-1}H(X+X^{-1}).
\]
Their degrees are at most \(g-1\) and \(d-2\), respectively.
For a nonzero polynomial over \(\mathbb Q\) take the primitive integer representative of its rational line with positive leading coefficient.
We may also remove initial monomial factors in the output variable, which preserves the measure.
Call an output small if it is nonzero and its primitive representative has measure
\[
               m\le B_d=\tfrac14\log d-\log\log d.
\]
This test includes measure zero.

Let \(\mathcal E_0\subseteq\mathcal A^d\) consist of inputs for which some \(w\in\mathcal F\) gives a small output from one of \(A_w,C_w,R_w\) in either presentation.
Enlarge it to \(\mathcal E\) by also testing either quotient after division of \(A_w,C_w\) by any nonzero common divisor over \(\mathbb Q[T]\), and either quotient after division of \(\mathcal L(A_w),\mathcal L(C_w)\) by any nonzero common divisor over \(\mathbb Q[X]\).
A quotient taken in \(T\) can also be lifted.
The choice of character, divisor and output may depend on \(b\).

**Finite denominator.**
For \(b\ne0\) and every \(w\in\mathcal F\), \(R_w\ne0\).
Write \(c_w>0\) for its content.
The least positive integer clearing the coefficients of \(R_w/q^2\) or its lift is \(q^2/\gcd(q^2,c_w)\).
Eventually
\[
 \begin{aligned}
 \frac{c_w}{q^2}
 &\le 8\lambda^2 e^{4\mu}\frac{d^2\Delta}{L_N^2}
 \le 40\lambda^2 e^{4\mu}e^{-\eta}(1/d+2\mu),\\
 c_w&\le 2048\lambda^2 e^{4\mu}d^2,\qquad
 \frac{q^2}{\gcd(q^2,c_w)}\gg\frac{e^\eta}{\mu+1/d}.
 \end{aligned}                                                       \tag{4}
\]

**Counts and probabilities.**
Uniformly for the fixed subfamilies above,
\[
 \begin{aligned}
 |\mathcal E_0|&\le 10^g\exp(o(d)),\\
 \rho^{\otimes d}(\mathcal E)&\le (63/64)^g\exp(o(d)),
 &\sigma(\mathcal E)&=o(1),\\
 \sigma(\mathcal B_0\setminus\mathcal E)&\ge 1/2-o(1),
 &\log|\mathcal B_0\setminus\mathcal E|&\ge d(h(\rho)-o(1))>d\log4 .
 \end{aligned}                                                       \tag{5}
\]
In particular the first estimate counts the entire alphabet before common polynomial division.
The last estimate concerns actual resampled differences after all the indicated tests.
A [necessary count of directions](#pairs) also applies to the norm formed from a difference of two lifts.

<a id="order"></a>
## Recovering the coordinates and the norm

By [C1001 v2, trace coordinates](Yin_C_G1001_v2.md#coordinates), \(S\) is the minimal polynomial of \(t\), monic of degree \(g\) with distinct roots \(t_i\).
In particular \([F:F_0]=2\).
Since \(P(0)=1\), \(\alpha\) is a unit in \(O\), and \(\alpha^2=t\alpha-1\) gives
\[
 O=\mathbb Z[t]\oplus\alpha\mathbb Z[t],
 \qquad \mathbb Z[t]\simeq\mathbb Z[T]/(S).
\]
The sum is direct because \(1,\alpha\) are independent over \(F_0\).
We always use the remainder of degree below \(g\) in the second identification.

The [trace formula of C1001 v5](Yin_C_G1001_v5.md#integral) gives
\[
 (U_d(w)b)_j=\operatorname{Tr}_{F/\mathbb Q}
       \left(\frac{\alpha^j\alpha^g f_w(t)b(\alpha)}{P'(\alpha)}\right).
\]
The pairing with entries \(\operatorname{Tr}_{F/\mathbb Q}(\alpha^{j+p}/P'(\alpha))\) is unimodular by [C1001 v4, (8) and the coefficient pairing](Yin_C_G1001_v4.md#trace).
Indeed the trace extracts the coefficient of degree \(d-1\) from the remainder of \(X^{j+p}\) modulo \(P\), so reversing the columns gives a triangular matrix with diagonal one.
Thus from the integer readings one recovers \(\alpha^g f_w(t)b(\alpha)\) in \(O\).
Multiplication by the unit \(\alpha^{1-d}\) gives (3).
Applying the same linear operations to the readings divided by \(q\) gives coordinates \(A_w/q,C_w/q\) evaluated at \(t\).

Write \(A^{(0)},C^{(0)}\) for the coordinates of \(\alpha^{1-g}b(\alpha)\).
The map from \(\mathbb Z^d\) to their two coefficient lists is unimodular by the two integral bases and the unit multiplication.
For the weighted coordinates it is followed on each list by multiplication by \(f_w(t)\) in the trace order.
This multiplication is invertible over \(\mathbb Q\) since \(f_w(t)\ne0\) in \(F_0\).
In particular each coordinate separately has rational rank \(g\).

The nontrivial automorphism of \(F/F_0\) takes \(\alpha\) to \(\alpha^{-1}\).
Multiplying the two conjugates in (3) gives
\[
  R_w(t)= f_w(t)^2 n_b,\qquad
  n_b=b(\alpha)b(\alpha^{-1})
      =N_{F/F_0}(\alpha^{1-g}b(\alpha)).
                                                                    \tag{6}
\]
If \(b\ne0\), its degree is below \(\deg P\), so \(n_b\ne0\).
The relative norm after normalization of the readings therefore has representative \(R_w/q^2\).
The map \(\mathcal L\) is integral and injective, with an integral inverse on its image.
Indeed the coefficient of \(X^{g-1+j}\) determines the coefficient of \(T^j\) after subtraction of the terms of higher degree, in descending order.
This also proves preservation of content.

<a id="cost"></a>
## The finite cost of normalization

The product of the \(g\) numbers \(|\delta_i S'(t_i)|\) is \(\Delta^g\) by [C1001 v2, (5)–(7)](Yin_C_G1001_v2.md#discriminant).
Apply the arithmetic and geometric mean inequality in (1) to obtain
\[
 |N_{F_0/\mathbb Q} f_w(t)|^{1/g}
       =\Delta\left(\prod_i|w_i|\right)^{1/g}\le\lambda q\Delta/L_N.
\]
Use [C1001 v4, (11)](Yin_C_G1001_v4.md#norm) with the length \(d\) input, \(s\le d-1\) and \(\|b\|_2\le2\sqrt d\).
It gives
\[
 |N_{F/\mathbb Q} b(\alpha)|^{1/d}
       \le\sqrt{2d/\Delta}\,e^{2\mu}\,2\sqrt d .
\]
Since \(R_w(t)/c_w\) is a nonzero algebraic integer, (6) yields
\[
 \frac{c_w}{q^2}\le
 \frac{|N_{F_0/\mathbb Q}R_w(t)|^{1/g}}{q^2}
 =\frac{|N_{F_0/\mathbb Q} f_w(t)|^{2/g}}{q^2}
           |N_{F/\mathbb Q}b(\alpha)|^{2/d}
 \le 8\lambda^2e^{4\mu}\frac{d^2\Delta}{L_N^2}.
\]
Here the exponent \(2/d\) comes from \(1/g\) and transitivity of the norm.

By [C1001 v5, (10)](Yin_C_G1001_v5.md#scales), eventually \(T_i\ge N^2/(5(1+N\ell_i))\) for every \(i\).
Taking the geometric mean and using \(\sum_i\ell_i=\mu\) gives
\[
 L_N^2\ge\frac{d^4}{5(1+2d\mu)}.
\]
Substitution and \(\Delta=d e^{-\eta}\) give the second bound in the first line of (4).
Using instead \(q<16L_N/D\) in the first bound gives the estimate for \(c_w\), since \(D^2=\Delta |P(1)P(-1)|^{1/d}\ge\Delta\).
A positive integer \(a\) clears the coefficients exactly when \(q^2\mid ac_w\), by the definition of content.
The least such integer is at least \(q^2/c_w\), proving (4).
The [deficit estimate of C933 v233, (1)](Yin_C_G0933_v233.md#statement) applies to these monic irreducible units and gives \(\eta\gg\mu^{-1/3}\log(1/\mu)\).
The denominator thus tends to infinity.
Passing to the primitive representative changes the logarithmic measure of \(R_w/q^2\) by \(\log(q^2/c_w)\).
A bound on the resulting total measure also requires control of the original archimedean logarithm.

<a id="count"></a>
## Counting the possible primitive outputs

Let \(Z_d=\exp(B_d)=d^{1/4}/\log d\), which eventually exceeds one.
We show that the number of all nonzero integer polynomials of degree at most \(d\) with \(\exp m\le Z_d\) is
\[
                     \exp\bigl(O(d/(\log d)^{3/2}+(\log d)^2)\bigr)
                      =\exp(o(d)).                                   \tag{7}
\]
First fix degree \(1\le k\le d\), positive integral leading coefficient \(a\le Z_d\) and squarefree polynomials.
Apply [C345 v1020, (2)–(4)](Yin_C_G0345_v1020.md#statement) with measure bound \(Z_d\) and coefficient modulus one.
The [scope of R2509](../audits/reviews/Yin_R_G2509_v1.md#finding) includes that count with no restriction on the number of exterior roots.
The logarithm of the size of a nonempty family is at most \(8\sqrt V\), where
\[
 V=\frac{18 Z_d^4}{a^2}
 \left(\mathrm e\bigl(k\log(2k)+(k-1)/2+2(k-1)\log Z_d\bigr)+k\right)
 \ll Z_d^4 k\log d .
\]

Write a general polynomial as signed content times a product of primitive irreducible integer polynomials with positive leading coefficients.
For each bit \(j\ge0\), take the product \(H_j\) of those irreducibles whose multiplicity has bit \(j\) equal to one.
The primitive part up to sign is \(\prod_j H_j^{2^j}\).
Every factor has nonnegative logarithmic measure, so \(H_j\) is squarefree with \(\exp m(H_j)\le Z_d\) and degree at most \(d/2^j\).
An empty layer is one, and the factor \(X\) is allowed.
Only \(0\le j\le\lfloor\log_2 d\rfloor\) need be counted.
The choices of degrees and leading coefficients, together with sign and content of absolute value at most \(Z_d\), cost \(O((\log d)^2)\) in the logarithm.
The remaining logarithm is at most a constant times
\[
          Z_d^2\sqrt{d\log d}\sum_{j\ge0}2^{-j/2}
                  \ll d/(\log d)^{3/2}.
\]
This proves (7), also for constant polynomials.
It bounds the number of small rational directions in either presentation, since each has a unique primitive representative with positive leading coefficient.
We may count it before removing any monomial since that removal preserves measure.

<a id="linear"></a>
## One coordinate at a time

Fix \(w\) and a possible small output direction for \(A_w\) or \(C_w\).
In the lifted case the inverse image of the direction under \(\mathcal L\) has dimension at most one.
The inverse image in \(\mathbb Q^d\) under the coordinate map then has dimension at most \(d-g+1=g+1\).
A rational subspace of dimension \(r\) contains at most \(5^r\) points of \(\mathcal A^d\), by projecting injectively onto \(r\) coordinates using a nonsingular minor of a basis matrix.
The same bound holds for an affine translate.
By (7) the two coordinates in both presentations together account for at most \(5^{g+1}\exp(o(d))\) inputs for this \(w\).

<a id="five"></a>
## Norm fibers modulo five

We claim that for every rational line \(\ell\subset F_0\),
\[
             \#\{b\in\mathcal A^d:n_b\in\ell\}
                          \le 5^{g+1}\exp(o(d)),                     \tag{8}
\]
uniformly in \(\ell\) and \(S\).
The intersection of \(\ell\) with \(\mathbb Z[t]\) is generated over \(\mathbb Z\) by a primitive coefficient vector in the power basis.
Indeed one clears denominators of any generator and divides by the gcd of its coefficients.
Any rational multiple of the resulting vector with integral coefficients has integer multiplier.
The intersection therefore reduces to at most five values modulo five.

The five digits map bijectively to \(\mathbb F_5\).
By the unimodular change to \(A^{(0)},C^{(0)}\), the inputs run once through all pairs in \(R^2\), where \(R=\mathbb F_5[T]/(\bar S)\) and the bar denotes reduction modulo five.
The residue of \(n_b\) is the value of \(a^2+Tac+c^2\) on this pair.
Writing \(x=a+Tc/2,\ y=c/2\) is an invertible linear change over \(R\).
The form becomes \(x^2-(T^2-4)y^2\).

Factor \(\bar S=\prod_\pi\pi^{e_\pi}\) into distinct monic irreducibles with their multiplicities.
By the Chinese remainder theorem the fiber sizes multiply over these factors.
Fix one \(\pi\), write \(Q=5^{\deg\pi}\), and use \(R_e=\mathbb F_5[T]/(\pi^e)\) at exponent \(e\ge1\).
We bound the number of solutions of
\[
                        x^2-hy^2=z\quad\text{in }R_e                 \tag{9}
\]
for each target \(z\) and \(h=T^2-4\).

**Unit coefficient.**
If \(\pi\nmid h\), the solutions modulo \(\pi\) with at least one unit coordinate number at most \(2Q\), by fixing \(y\).
At such a solution at least one of \(2x,-2hy\) is a unit.
At a step from exponent \(j\) to \(j+1\), adding \(\pi^j\) times two residue digits to the coordinates imposes a single nonzero linear equation on those digits.
Thus each such solution lifts in exactly \(Q\) ways per step for the prescribed target.
There are at most \(2Q^e\) solutions of this type.

At exponent one the remaining pair is \((0,0)\) if \(z=0\).
For \(e\ge2\) a pair divisible by \(\pi\) in both coordinates requires \(z\in\pi^2R_e\).
Dividing the equation by \(\pi^2\) after writing the coordinates as \(\pi x',\pi y'\) gives exponent \(e-2\), with one free last digit for each of \(x',y'\).
The number of such pairs is at most \(Q^2\) times the maximum fiber size at \(e-2\), taking the size at exponent zero to be one.
The recurrence and the bound \(2Q+1\) at exponent one give at most \(2(e+1)Q^e\) solutions in total.

**Ramification.**
The factors \(T-2,T+2\) are distinct in characteristic five.
At either one write \(h=\pi u\) with \(u\) a unit.
The argument applies to every such \(u\).
A unit target forces \(x\) to be a unit and gives at most \(2Q^e\) solutions by the same lifting argument.
For a target divisible by \(\pi\), \(x\) is divisible by \(\pi\).
At exponent one this leaves \(Q\) choices for \(y\).
For \(e\ge2\), write \(x=\pi x'\), divide by \(\pi\) and multiply by \(-1/u\) to get
\[
                 y^2-\pi u^{-1}(x')^2=-z/(\pi u)
                            \quad\text{in }R_{e-1}.
\]
Here \(x'\) is determined modulo \(\pi^{e-1}\) and \(y\) has one free last digit on lifting.
Induction bounds this fiber by \(2Q^e\), including arbitrary repeated factors of \(\bar S\) at these two primes.

Thus a single value in \(R\) has at most
\[
                5^g\prod_{\pi\mid\bar S}2(e_\pi+1)
                          =5^g\exp(o(g))
\]
preimages.
For fixed \(K\) the finitely many monic irreducibles of degree at most \(K\) cost \(O_K(\log(2g))\) in the logarithm.
For the other factors use \(2(e+1)\le4^e\) and \(\sum_{\deg\pi>K}e_\pi\le g/(K+1)\).
Divide the logarithm by \(g\), let \(g\) increase and then let \(K\) increase.
The five possible residues of the line now give (8).

<a id="directions"></a>
## Applying the norm count to the characters

For any finite set \(\mathcal D\) of directions in \(F_0^\times/\mathbb Q^\times\), consider the nonzero inputs \(b\) for which some \([v]\in\mathcal D\) makes the polynomial of degree below \(g\) representing \(v n_b\) small in either presentation.
Denote this set by \(\mathcal H(\mathcal D)\).
Changing \(v\) by a nonzero rational factor preserves the test.
For each direction of \(v\) and each allowed output direction, evaluation at \(t\) after undoing the lift when necessary specifies at most one rational line in \(F_0\).
This uses injectivity of evaluation in degrees below \(g\).
Dividing that line by \(v\) over \(F_0\) specifies the line for \(n_b\).
We take its primitive integral generator only after this division, so (8) applies even if \(v\) is integral and its reduction modulo five is a zero divisor.
Together with (7) this proves
\[
               |\mathcal H(\mathcal D)|
                       \le |\mathcal D|\,5^{g+1}\exp(o(d)).          \tag{10}
\]
The error is uniform in the directions and their number.
For (6) use \(\mathcal D=\{[f_w(t)^2]:w\in\mathcal F\}\), of size at most \(2^g\).
Adding the [linear estimate](#linear) over the same \(2^g\) choices gives the first line of (5), since \(2^g5^{g+1}=5\cdot10^g\).
In particular \(10^g\exp(o(d))<4^d\) eventually.

<a id="divisors"></a>
## How many common divisors can occur?

We need a uniform bound on the number of divisors up to rational scalars of either nonzero coordinate in either presentation.
For a polynomial \(H\) let \(\|H\|_1\) be the sum of its absolute coefficient values.
Define \(V_0=0,V_1=1,V_{j+1}=TV_j-V_{j-1}\) for \(j\ge1\).
Then \(V_j(t)=(\alpha^j-\alpha^{-j})/(\alpha-\alpha^{-1})\) and \(V_j\) is monic of degree \(j-1\) for \(j\ge1\).
With \(b_i=0\) outside \(0\le i<d\), the unweighted coordinates are
\[
 \begin{aligned}
 C^{(0)}&=\sum_{j=1}^g (b_{g-1+j}-b_{g-1-j})V_j,\\
 A^{(0)}&=\sum_{j=1}^g (b_{g-j}-b_{g+j})V_j .
 \end{aligned}                                                       \tag{11}
\]
Indeed for \(z=\alpha^{1-g}b(\alpha)=A^{(0)}(t)+\alpha C^{(0)}(t)\) and its image \(z'\) under \(\alpha\mapsto\alpha^{-1}\), the two numerators are \(z-z'\) and \(\alpha z'-\alpha^{-1}z\), respectively, with common denominator \(\alpha-\alpha^{-1}\).
Expanding gives (11) in degrees below \(g\).

Let \(H^{(0)}\) be either coordinate and \(H_w\) its weighted version.
Eventually \(|t_i|,|\delta_i|\le3\), since \(\ell_i\le\mu\to0\).
The recurrence gives \(|V_j(t_i)|\le4^{j-1}\) for \(j\ge1\), whence \(|H^{(0)}(t_i)|\le4\sum_{j=1}^g4^{j-1}\).
Also \(L_N\le N\) by the definition of the weights and \(D\ge1\), so \(q<16N\).
The lower bound for \(T_i\) in the [denominator estimate](#cost) gives \(T_i\ge1\) eventually.
Hence (1) gives \(|w_i|\le16\lambda N\sqrt g\).
Interpolate \(H_w\) at the distinct traces, using \(H_w(t_i)=f_w(t_i)H^{(0)}(t_i)\) and (1), to obtain
\[
 H_w(T)=\sum_{i=1}^g
   \delta_i\overline{w_i}H^{(0)}(t_i)\prod_{j\ne i}(T-t_j).
\]
Each product has coefficient norm at most \(4^{g-1}\).
Consequently \(\|H_w\|_1\le\exp(O(g))\), and \(\|\mathcal L(H_w)\|_1\le2^{g-1}\|H_w\|_1\).
The circle integral for the measure gives \(m(G)\le\log\|G\|_1\) for either nonzero presentation \(G\).

We adapt the [divisor argument of C990 v14](Yin_C_G0990_v14.md#reflection) using the bound \(\deg G+m(G)=O(g)\).
For a fixed \(K>0\) only finitely many primitive irreducible integer polynomials \(H\) of positive degree and positive leading coefficient satisfy \(\deg H+m(H)\le K\).
Indeed the coefficient in position \(i\) from the leading term has absolute value at most \(\binom{\deg H}{i}\exp m(H)\) by the root formula.
These factors cost \(O_K(\log(2g))\) in the logarithm of the number of divisors.
By additivity and nonnegativity on integer factors, the total multiplicity of the remaining factors is \(O(g/K)\).
Labeling their copies gives at most \(2^{O(g/K)}\) choices.
Letting \(g\) and then \(K\) increase proves a uniform \(\exp(o(g))\) bound for the number of rational divisor directions.

<a id="division"></a>
## Cancelling a common factor of the two coordinates

First test a quotient of \(A_w\), fixing \(w\) and the entire list \(C^{(0)}\).
If \(C^{(0)}\ne0\), this fixes a nonzero \(C_w\).
In the ordinary presentation there are \(\exp(o(g))\) possible common divisors up to scalars since each divides \(C_w\).
For a division of the lifted pair use the same bound on divisors of \(\mathcal L(C_w)\).
For each divisor direction, (7) gives at most \(\exp(o(g))\) small quotient directions.
Multiplying back and using injectivity of the lift gives at most one direction for \(A_w\) per choice.
This also covers lifting a quotient formed in \(T\), since that lift can be undone first.

Multiplication by \(f_w(t)\) is invertible over \(\mathbb Q\), so a prescribed direction for \(A_w\) fixes one for \(A^{(0)}\).
Together with the fixed \(C^{(0)}\) this confines \(b\) to an affine line, with at most five points in the alphabet.
Thus there are at most \(\exp(o(g))\) successful inputs for each fixed nonzero \(C^{(0)}\) and \(w\).

Under \(\rho^{\otimes d}\), (11) specifies \(C^{(0)}\) equivalently by \(g-1\) differences of disjoint digit pairs and the single digit \(b_{d-1}\), leaving \(b_{g-1}\) free.
The equivalence uses the distinct degrees and leading coefficients of the \(V_j\).
For a pair of independent digits,
\[
 \sum_{r=-4}^4\max_{x-y=r}\rho(x)\rho(y)
  =\frac{36+2(24+16+4+1)}{256}=\frac{63}{128}.
\]
The five numerators correspond to \(|r|=0,1,2,3,4\).
Summing the maximum mass of one input over the possible fixed lists therefore costs at most \((63/128)^{g-1}\).
The specified single digit contributes a sum of one and the free digit contributes a maximum of \(6/16\).
The exceptional case \(C^{(0)}=0\) has probability at most \((70/256)^{g-1}\), since \(\sum_x\rho(x)^2=70/256\).
For a quotient of \(C_w\), fix \(A^{(0)}\) instead.
Its \(g-1\) disjoint differences leave the specified digit \(b_0\) and free digit \(b_g\), with the same estimates.

Taking the union over both coordinates and all \(2^g\) characters gives at most
\[
 2^{g+1}\left(\exp(o(g))(63/128)^{g-1}+(70/256)^{g-1}\right)
                 \le (63/64)^g\exp(o(g)).
\]
By Cauchy–Schwarz and the first line of (5),
\[
 \rho^{\otimes d}(\mathcal E_0)
 \le |\mathcal E_0|^{1/2}(70/256)^{d/2}
 \le (70\sqrt{10}/256)^g\exp(o(d)).
\]
Since \(70\sqrt{10}<252\), this is absorbed in the same bound for \(\mathcal E\).

<a id="law"></a>
## Returning to the resampled differences

Let \(\mathcal R\) be the negative logarithm of the unconditioned return probability.
The [endpoint bound of C1001 v1, (1)](Yin_C_G1001_v1.md#statement) gives \(\mathcal R\le d\log(4N)+(N-1)\mu=o(N)\).
The [relative entropy calculation of C1001 v5, (20)](Yin_C_G1001_v5.md#inputs) uses the resampling above with \(d-1\) possible choices of \(k\).
By its [binary comparison (18)](Yin_C_G1001_v5.md#entropy), for every event \(E\) of positive reference probability,
\[
 \sigma(E)\log\frac1{\rho^{\otimes d}(E)}
 \le \mathsf D(\sigma\Vert\rho^{\otimes d})+\log2
 \le 4\mathcal R/(d-1)+\log2=o(d).                                  \tag{12}
\]
The exponential estimate for \(\mathcal E\) now gives \(\sigma(\mathcal E)=o(1)\).

For every \(w\in\mathcal F\), C1001 v5 (3) bounds the mean of \(\|U_d(w)B/q\|_2^2\) by \((128/\pi)\tau_d\).
Averaging with the same \(B\) and applying Markov's inequality at twice this bound gives \(\sigma(\mathcal B_0)\ge1/2\).
Here \(0<\tau_d\le1/(2d)+\mu\) by its definition.
This proves the probability assertion for \(\mathcal B_0\setminus\mathcal E\).

For any events \(E\) with \(\sigma(E)\) bounded below by a fixed positive constant, (12) gives \(\rho^{\otimes d}(E)\ge\exp(-o(d))\).
For fixed \(\varepsilon>0\), the atoms of reference mass exceeding \(\exp(-d(h(\rho)-\varepsilon))\) together have exponentially small reference probability.
Indeed \(h(\rho)+\log\rho(z)\) for \(z\) of law \(\rho\) is bounded with mean zero, so its log moment generating function is \(O(s^2)\) near zero.
Exponential Markov at sufficiently small fixed \(s>0\) bounds the probability that the sum of \(d\) independent copies exceeds \(d\varepsilon\) by \(\exp(-c_\varepsilon d)\) with \(c_\varepsilon>0\).
Removing those atoms and dividing the remaining mass by the maximum remaining atom gives
\[
              \log|E|\ge d(h(\rho)-o(1)).                            \tag{13}
\]
The bound follows by letting \(\varepsilon\) decrease and is uniform for each fixed positive probability threshold.
Apply it to \(\mathcal B_0\setminus\mathcal E\).
Since \(h(\rho)=\tfrac32\log2+\tfrac38\log(8/3)=\log4+\tfrac18\log(32/27)\), this completes (5).
We may also discard the zero input, whose reference probability is \((6/16)^d\) and whose actual probability is \(o(1)\) by (12).
For every remaining input both coordinates are nonzero for every selected character, since a single nonzero coordinate paired with zero could be divided by itself to give measure zero.

<a id="pairs"></a>
## A necessary number of directions for differences of lifts

For distinct \(w,w'\in\mathcal F\), subtracting their readings replaces \(f_w(t)\) by \(f_w(t)-f_{w'}(t)\) in (3).
This difference is nonzero by (1) and distinctness of the lifts.
Its norm construction in (6) uses the directions
\[
 \mathcal D_{\mathcal F}
 =\{[(f_w(t)-f_{w'}(t))^2]:w,w'\in\mathcal F,\ w\ne w'\}
             \subset F_0^\times/\mathbb Q^\times.
\]
If on a subsequence the probability under \(\sigma\) of a small norm output from some such pair stays bounded below by a positive constant, (10) and (13) give on that subsequence
\[
          \log|\mathcal D_{\mathcal F}|
                 \ge d\bigl(h(\rho)-\tfrac12\log5-o(1)\bigr).        \tag{14}
\]
This includes success with probability bounded below conditional on \(\mathcal B_0\), since \(\sigma(\mathcal B_0)\ge1/2\).
The count concerns the norm up to rational scaling and its lift.
The estimate (10) allows unrestricted directions, so it requires no selection property for the difference of the two lifts.
The upper bound \(\binom{2^g}{2}\) still permits (14), since \(2^{13}<3^3 5^4\) gives \(h(\rho)-\tfrac12\log5<\log2\).
Estimating the actual number of directions and deciding whether they can give the required small positive measures remain open.

<a id="limits"></a>
## Comparison with earlier degrees

Write \(M(n)\) for the least positive total logarithmic measure of a nonzero integer polynomial of degree at most \(n\).
The [strict records of C933 v35](Yin_C_G0933_v35.md#records) have \(\mu=M(d)<M(d-1)\).
If the gap fails, [C904 v321, (1)](Yin_C_G0904_v321.md#statement) supplies a shrinking sequence satisfying our hypotheses with
\[
 \kappa=\min(1,\log(M(g)/\mu))\ge\frac1{\log d\,(\log\log d)^2}.
\]
For \(\deg Q\le g\) it would suffice to produce \(0<m(Q)<e^\kappa\mu\), since \(e^\kappa\mu\le M(g)\).
For \(g<\deg Q<d\), \(0<m(Q)\le\mu\) suffices by strictness.
The first range covers all ordinary coordinates and remainders and any lifted outputs of sufficiently small degree after division and trimming.
Both measure thresholds are eventually below \(B_d\).

Even on this selection, (5) leaves more than \(4^d\) actual inputs with the required small average of squared readings for which every tested nonzero output exceeds \(B_d\) after primitive normalization.
Common polynomial division here concerns the two coordinates only.
The estimates apply to the prescribed subfamily chosen in advance and allow a different member on each input.
They do not give simultaneous exclusion for every possible subfamily on one common set of inputs.
The [opposing count in C1001 v5, (21)](Yin_C_G1001_v5.md#limits) remains open.
The missing arithmetic implication is a way to force an exceptional input with a positive measure in the required range, or to obtain a competitor by another construction.

## Assessment history

### Decision coordinate-count

| Field | Value |
| --- | --- |
| date | 2026-12-30T15:25 |
| status | proved |
| reason | I adopt (1)–(14) and the final comparison after R2905. I checked the content bound, local norm fibers over the factors of the trace algebra modulo five including ramification, and the reference probability after allowing common division. The subfamily is chosen in advance, with the character allowed to depend on the input. The large set of surviving inputs gives no automatic selection of an exceptional one. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1001 v6](#statement) | A cost for normalizing the relative norm, an upper count for small primitive outputs of the trace coordinates and norm, and an exclusion after common division for most resampled inputs. |
| argument | [Trace coordinates](#order) | Recovery in the integral order. |
| argument | [Finite normalization](#cost) | Norm and content bounds. |
| argument | [Small outputs](#count) | Counting also repeated factors. |
| argument | [One coordinate](#linear) | Dimensions over a rational line. |
| argument | [Norm fibers](#five) | Local counts at five including repeated factors. |
| argument | [Projective norm](#directions) | Rational lines before reduction at five. |
| argument | [Common factors](#divisors) | Uniform divisor count in both presentations. |
| argument | [Cancellation](#division) | Conditional count on the paired digits. |
| argument | [Actual differences](#law) | Transfer from the reference law and retention of many inputs. |
| argument | [Two lifts](#pairs) | Necessary count of directions for differences. |
| argument | [Scope](#limits) | Selection through half the original degree. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total measure. |
| dependency | [C1001 v5](Yin_C_G1001_v5.md#statement) | Lifts and small inputs. |
| dependency | [C1001 v2](Yin_C_G1001_v2.md#discriminant) | Discriminant normalization. |
| dependency | [C1001 v2](Yin_C_G1001_v2.md#coordinates) | Trace coordinates. |
| dependency | [C1001 v5](Yin_C_G1001_v5.md#integral) | Integral pairing and determinant. |
| dependency | [C1001 v4](Yin_C_G1001_v4.md#trace) | Trace representation. |
| dependency | [C1001 v4](Yin_C_G1001_v4.md#norm) | Bounds on the relevant norms. |
| dependency | [C1001 v5](Yin_C_G1001_v5.md#scales) | Scale estimates. |
| dependency | [C933 v233](Yin_C_G0933_v233.md#statement) | Discriminant deficit. |
| dependency | [C345 v1020](Yin_C_G0345_v1020.md#statement) | Counting small squarefree polynomials. |
| dependency | [C990 v14](Yin_C_G0990_v14.md#reflection) | Divisor count with a bound on degree plus measure. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#statement) | Return law. |
| dependency | [C1001 v5](Yin_C_G1001_v5.md#entropy) | Relative entropy. |
| dependency | [C1001 v5](Yin_C_G1001_v5.md#inputs) | Reference law for the resampled input. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Arithmetic of strict records. |
| dependency | [C904 v321](Yin_C_G0904_v321.md#statement) | Quantitative selection. |
| dependency | [C904 v321](Yin_C_G0904_v321.md#comparison) | Allowable earlier degrees. |
| support | [R2896](../audits/reviews/Yin_R_G2896_v1.md#finding) | Reviewed two-length statement. |
| support | [R2890](../audits/reviews/Yin_R_G2890_v1.md#finding) | Reviewed earlier selection. |
| support | [R2509](../audits/reviews/Yin_R_G2509_v1.md#finding) | Review of the counting bound. |
| support | [C1001 v5](Yin_C_G1001_v5.md#limits) | Remaining upper test. |
| review | [R2905](../audits/reviews/Yin_R_G2905_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-coordinate-count)
