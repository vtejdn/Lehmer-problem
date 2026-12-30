---
author: Yin
---

# Cyclotomic multiples with only odd interior exponents

<a id="origin"></a>
## The two opposite arguments of one polynomial

On 30 December 2026 UTC I developed this test for Sheng Yin as a research delegate under [the resumed individual Task](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) and [the common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher proposed keeping a given record \(P\) and making the even part of a cyclotomic multiple equal to the sum of its endpoint monomials.
This asks for a particular identity among [the surviving factors in S68](../strategies/Yin_S_G0068.md#surviving-factors).
The roots of \(P(z)\) and \(P(-z)\) lie on the individual lines considered in [C995 v1](Yin_C_G0995_v1.md#cost).
Here the choice of the cyclotomic factors has to work on all the surviving primitive orbits at once.
The argument uses no gap theorem for a sum or for three lines in a pencil.

<a id="statement"></a>
## An exact test for one input

Use natural logarithms and the [total logarithmic Mahler measure and absolute logarithmic height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), denoted by \(m\) and \(h\).
Thus \(m(c\prod_j(z-\alpha_j))=\log|c|+\sum_j\log\max(1,|\alpha_j|)\) for \(c\ne0\), with multiplicities.
Let \(P\in\mathbb Z[z]\) be monic, irreducible and reciprocal of even degree \(d\ge2\), with \(P(0)=1\) and \(\mu=m(P)>0\).
Assume \([\mathbb Q(\alpha^j):\mathbb Q]=d\) for a root \(\alpha\) of \(P\) and every \(j\ge1\).
These hypotheses hold eventually on any sequence of [strict records](Yin_C_G0933_v35.md#records) with \(\mu\to0^+\).
Such a record attains the least positive total measure through degree \(d\), strictly below the minimum through degree \(d-1\).
The test itself only needs the displayed algebraic hypotheses.

Write \(F_-(z)=F(-z)\), and let \(E(F)\) and \(O(F)\) retain the even and odd powers respectively.
A cyclotomic product is a product of monic cyclotomic polynomials, with repetitions and the empty product allowed.
We seek a monic reciprocal cyclotomic product \(C\) such that \(R=PC\) has even degree \(N\) and
\[
                    R+R_-=2(1+z^N).                                  \tag{1}
\]
We impose no upper bound on \(N/d\).
Any such \(C\) preserves the measure \(m(PC)=\mu\) because all its roots have modulus one.

For odd \(r\ge1\) put \(F_1=1-z\) and \(F_r=\Phi_r\) for \(r>1\), where \(\Phi_j\) is the cyclotomic polynomial of order \(j\).
Use the integer bound
\[
              X_d=\max\{2(2^d-1),3^{452}d^{67},2d^2\}.
\]
A product satisfying (1) exists if and only if the following finite test succeeds for some choices.

1. Choose \(e_r\in\{0,1,2\}\) for odd \(r\le X_d\), with \(e_1\) even, and put all other \(e_r=0\).
   Set \(I=\{r:e_r>0\}\), \(A_0=P\prod_{r\in I}F_r^{e_r}\) and \(n=d+\sum_{r\in I}e_r\varphi(r)\), where \(\varphi\) is Euler's totient.
2. With bars denoting reduction modulo two, require
   \[
             E(\bar A_0)=\prod_{b\in B}\bar\Phi_b^{\,2^a}               \tag{2}
   \]
   for an integer \(a\ge1\) and a finite nonempty set \(B\) of positive odd integers.
   These data are unique if they exist.
   Put \(q_b=2^{a+1}b\) and \(H=\prod_{b\in B}\Phi_{q_b}\).
   In particular \(n=\sum_{b\in B}\varphi(q_b)\).
   Require \(e_r\le1+\mathbf1_{r\in B}\) for \(r\in I\).
3. Choose \(\epsilon_r\in\{1,-1\}\) for \(r\in I\), and set
   \[
              C_0=\prod_{r\in I}F_r(\epsilon_r z)^{e_r},
              \qquad A=PC_0.
   \]
   The last test is
   \[
                              E(A)=H.                                 \tag{3}
   \]
   Equivalently, for one primitive \(q_b\)-th root \(\zeta_b\) at each \(b\in B\), require
   \[
       U_b=\frac{A(\zeta_b)}{A(-\zeta_b)}<0,\qquad
       2h(U_b)<\log\frac{1+\sqrt5}{2}.                                \tag{4}
   \]
   The ratios are real and nonzero.
   The [height formula](#height) separates a finite-place term depending only on \(P,q_b\) from a mean of absolute values of affine functions of the signed multiplicities.

For each choice in step 1 that passes step 2, the [binary linear equations](#simple) through modulus sixteen leave at most two sign choices to check in (3).
At most one choice gives equality over \(\mathbb Z\).
The [resultants](#orders) and the [odd prime ideals](#collisions) give additional necessary conditions.
In particular, if \(x\) and \(-x\) are roots of the reduction of \(P\) in odd characteristic, then \(v_2(\operatorname{ord}(x))=a+1\).
The same \(a\) works at every such place.

<a id="division"></a>
## The common divisor and all lifts

The roots of \(P\) are nontorsion units by irreducibility, positive measure and the unit endpoints.
The \(d\) embeddings of \(\mathbb Q(\alpha)\) give distinct images of \(\alpha^2\) by the power hypothesis.
Hence \(P\) and \(P_-\) have no common root.
For the cyclotomic factorizations we use [Bell, pp. 3 and 6–7](../audits/literature/Bel17/Yin_U001.md#bel17-u001) and [Milne, Theorem 5.10](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree).

Suppose (1) holds and take the monic \(G=\gcd(R,R_-)\).
It divides \(1+z^N\) and is squarefree.
Writing \(N=2^a u\) with \(u\) odd gives
\[
                       1+z^N=\prod_{b\mid u}\Phi_{2^{a+1}b}.
\]
Indeed the orders divide \(2N\) and fail to divide \(N\).
Since \(a\ge1\), negation permutes the primitive roots of each of these orders.
Their cyclotomic polynomials are even and reciprocal with constant term one.
Thus \(G\) has the same properties and divides \(C\).
With \(C_0=C/G\), \(A=R/G\) and \(H=(1+z^N)/G\) we have \(E(R)=GE(A)\) and \(R_-=GA_-\).
Thus (3) holds, \(\gcd(A,A_-)=1\) and \(B\) consists of the divisors of \(u\) whose corresponding factors remain in \(H\).
The leading term of the even-degree \(A\) survives in \(E(A)\), so \(\deg H=\deg A\ge d\) and \(B\ne\varnothing\).

A factor of \(C_0\) of order divisible by four would also divide \((C_0)_-\).
Negation exchanges the primitive orbits of orders \(r\) and \(2r\) for odd \(r\).
At most one member of each pair occurs.
The representatives \(F_r(z),F_r(-z)\) have constant term one and agree with these monic factors up to the sign of \(F_1\).
For \(r>1\) their degrees are even.
Since \(\deg C_0\) is even, the multiplicity of the selected linear factor, if present, is even.
Thus the normalized product is monic and reciprocal also at this pair.
This gives the form in step 3 before bounding the indices and multiplicities.

Conversely every choice of that form has \(\gcd(A,A_-)=1\) by disjointness of the nontorsion roots, the two choices at each odd index and the separation of torsion from nontorsion.
Every \(q_b\) is divisible by four, so \(A\) and \(A_-\) are nonzero at all roots of \(H\).
Given (3), take any positive odd multiple \(u\) of \(\operatorname{lcm}_{b\in B}b\) and put
\[
        N=2^a u,\qquad G=\frac{1+z^N}{H},\qquad C=C_0G.
\]
Then \(G\) is an even monic reciprocal cyclotomic product and \(PC=AG\) has degree \(N\).
Equation (1) follows from (3), and its monic common divisor is exactly \(G\).
The forward argument shows that these choices give all lifts of the reduced data.
In particular the bounds below apply after common division.

<a id="orders"></a>
## Norms at the remaining cyclotomic roots

For \(r\in I\) let \(j_r=r\) for \(\epsilon_r=1\) and \(j_r=2r\) for \(\epsilon_r=-1\).
Let \(k_r\) be the other member of the pair.
At a primitive \(j_r\)-th root \(\xi\), the point \(-\xi\) has order \(k_r\), and (3) gives
\[
                        P(-\xi)C_0(-\xi)=2H(\xi).                      \tag{5}
\]
The two orbits generate the same field of degree \(\varphi(r)\).
In this section write \(\mathcal N\) for the absolute value of the field norm to \(\mathbb Q\).

The [cyclotomic resultant formula, including index one](../audits/literature/Lou97/Yin_U001.md#lou97-u001) gives
\[
 \mathcal N(H(\xi))=2^{\varphi(r)\mathbf1_{r\in B}},
 \qquad
 \mathcal N(F_r(-\epsilon_r\xi))=2^{\varphi(r)}.
\]
Indeed \(q_b\) and \(j_r\) have different powers of two, so their ratio in either order can be a positive integral prime power only for \(b=r\).
Then \(q_b/j_r\) is a positive power of two.
The second norm compares \(r\) with \(2r\).
For \(s\in I\setminus\{r\}\) the norm of \(F_s(-\epsilon_s\xi)\) compares \(j_s\) with \(k_r\).
Their odd parts differ, so that norm is odd.
Taking norms in (5) shows that each of these odd norms divides a power of two, so each equals one.
In particular two opposite signs are impossible if the larger of their odd indices is the smaller times a positive power of an odd prime.
In that case \(j_s,k_r\) would have equal powers of two and an odd prime power ratio.

Since \(\mathcal N(P(-\xi))\) is a positive integer, we obtain
\[
 \boxed{\quad e_r\le1+\mathbf1_{r\in B},\qquad
 |\operatorname{Res}(P,\Phi_{k_r})|
          =2^{\varphi(r)(1+\mathbf1_{r\in B}-e_r)}.\quad}              \tag{6}
\]
There is also an equality up to units in \(\mathbb Z[\xi]\).
The chosen factor \(F_r(-\epsilon_r\xi)\) belongs to \(2\mathbb Z[\xi]\) since \(F_r(\epsilon_r\xi)=0\).
Its norm shows that division by two leaves a unit.
For \(r\in B\) the factor \(\Phi_{q_r}(\xi)\) also belongs to \(2\mathbb Z[\xi]\).
In fact \(\Phi_{2^{a+1}b}(z)=\Phi_{2b}(z^{2^a})\) for odd \(b\), by the orders of its roots, and \(\Phi_{2r}(z)=F_r(-z)\) also for \(r=1\).
Now \(\xi^{2^a}\) has order \(r\), so \(\Phi_{2r}(\xi^{2^a})\equiv0\bmod 2\).
Again the norm shows that division of \(H(\xi)\) by two leaves a unit.
For \(r\notin B\), \(H(\xi)\) itself is a unit.
These assertions use that multiplication by an element of norm \(\pm1\) on the integral power basis has an integral inverse.

It follows from (5) that \(P(-\xi)\) is \(2^{1+\mathbf1_{r\in B}-e_r}\) times a unit.
When the exponent is one, division of \(P\) by the monic \(\Phi_{k_r}\) gives a remainder with all coefficients even, since \(\mathbb Z[-\xi]=\mathbb Z[\xi]\) has the power basis on \(-\xi\).
Thus \(\bar\Phi_r=\bar\Phi_{k_r}\) divides \(\bar P\), and \(\varphi(r)\le d\).
When the exponent is zero, reduction of an inverse of \(P(-\xi)\) gives \(\gcd(\bar P,\bar\Phi_r)=1\).

<a id="bounds"></a>
## A finite bound before selecting the signs

If the exponent in (6) is \(\varphi(r)\), then \(\varphi(r)\le d\).
We have \(\varphi(r)^2\ge r\) since \(r\) is odd and \(\varphi(p^j)^2/p^j=p^{j-2}(p-1)^2\ge1\) for odd primes \(p\) and \(j\ge1\).
Hence \(k_r\le2d^2\).
In the unit case \(\Phi_{k_r}(\alpha)\) has absolute norm one in \(K=\mathbb Q(\alpha)\) by (6).
Apply [Stewart, Theorem 1, p. 79](../audits/literature/Ste77/Yin_U001.md#ste77-theorem-one) in the full ring of integers of \(K\) to \(\alpha,1\).
Their ideals are coprime and their ratio is a nontorsion unit of degree \(d\).
For \(k_r>\max\{2(2^d-1),\exp(452)d^{67}\}\) there would be a prime ideal where the residue order of \(\alpha\) is exactly \(k_r\).
Such an ideal divides \(\alpha^{k_r}-1\) and none of the factors \(\Phi_\ell(\alpha)\) for proper divisors \(\ell\) of \(k_r\).
It would divide \(\Phi_{k_r}(\alpha)\), contrary to the unit condition.
This uses Stewart's prime ideal conclusion at the recorded statement scope.
Rounding up with \(\exp(452)<3^{452}\) gives \(r\le k_r\le X_d\) in both cases.

For a sharper asymptotic bound, [C933 v2, (1)](Yin_C_G0933_v2.md#statement) applies to this same unit and field, uniformly at indices \(k\ge d^{1+\delta}\) as \(k\to\infty\) for each fixed \(\delta>0\).
It gives \(d^{-1}\log|N_{K/\mathbb Q}\Phi_k(\alpha)|\sim\varphi(k)\mu/d\).
The right side is positive, so sufficiently large indices in this range cannot occur in the unit case.
In the other case use \(\varphi(r)\le d\) and \(r/\varphi(r)\le\tau(r)=r^{o(1)}\), where \(\tau\) counts divisors as in [C933 v2, the size estimates](Yin_C_G0933_v2.md#size).
Thus for every \(\delta>0\),
\[
             \max(\{1\}\cup I)\ll_\delta d^{1+\delta},
             \qquad n\ll_\delta d^{2+\delta}.                         \tag{7}
\]
The second bound sums \(2\varphi(r)\le2r\) up to the first bound with \(\delta/2\).
The use of C933 v2 here and in [the bound on the surviving orders](#large) retains its [equal-field input](Yin_C_G0933_v2.md#inputs) at the [external scope recorded for Ope26u](../audits/literature/Ope26u/Yin_U001.md#evidence) and the [scope of R1812](../audits/reviews/Yin_R_G1812_v1.md#finding).
Stewart's bound suffices for the finite test independently of those asymptotics.

<a id="parity"></a>
## Recovering the even polynomial in characteristic two

Since the sign choices agree modulo two, \(E(\bar A)=E(\bar A_0)\).
The substitution above gives
\[
              \bar\Phi_{2^{a+1}b}=\bar\Phi_b^{\,2^a}.
\]
For each odd \(b\), the polynomial \(z^b-1\) is separable in characteristic two.
Its factorization over the divisors of \(b\) shows inductively that the roots of \(\bar\Phi_b\) are exactly the points of order \(b\), all simple.
Thus distinct odd indices have disjoint root sets.
Equation (3) implies (2), and the common root multiplicity and the orders of the roots of \(E(\bar A_0)\) determine \(a\) and \(B\).
One must check the full \(\bar\Phi_b\) for each order, even when it is reducible.
The leading term of \(E(\bar A_0)\) has degree \(n\ge2\), so there is at least one root and no ambiguity from an empty product.

For an elementary finite search in (2), \(2^a\le n\) and \(\varphi(b)\le n/2^a\) give \(b\le(n/2^a)^2\).
Comparing factors in this range and testing equality in (2) also checks the common multiplicity.
The degrees on both sides agree with the degrees before reduction.
Together with the common divisor calculation and (6), this proves the finite equivalence using (3).

<a id="simple"></a>
## Choosing the signs at multiplicity one

Fix a pattern passing (2) and the multiplicity bound.
Put \(I_i=\{r\in I:e_r=i\}\) for \(i=1,2\).
We start with \(A_0\) and switch selected arguments from \(z\) to \(-z\).
All congruences of series are coefficientwise at zero.
Denominators used in the switches have constant term one, so the series have integral coefficients.
The projections \(E,O\) are defined by the exponents also in characteristic two.

On \(\mathbb F_2(z)\) put \(D=z\,d/dz\).
On Taylor series in this characteristic \(D=O\), \(D^2=D\) and \(E=1+D\) with \(1\) denoting the identity operator.
Define
\[
  T_r=\frac{O(F_r)}{F_r},\qquad
  t_r=\bar T_r=\frac{D\bar F_r}{\bar F_r},\qquad
  t_A=\frac{D\bar A_0}{\bar A_0}.
\]
The functions \(t_r\) are linearly independent over \(\mathbb F_2\).
Each has a simple pole at every root of \(\bar\Phi_r\), since these are simple nonzero roots, and the pole sets are disjoint.
Differentiating the quotient gives \(Dt_r=t_r+t_r^2\).

For a subset of switches in \(I_1\) let \(f\) be the sum of its \(t_r\).
Since \(F_r(-z)/F_r(z)=1-2T_r\), the multipliers from \(I_2\) are one modulo four.
For any completion \(A\) of the chosen signs on \(I_1\) we have
\[
 \overline{\frac{E(A)-E(A_0)}2}
    =E(\bar A_0 f)=\bar A_0(f^2+t_A f).
\]
Here \(Df=f+f^2\) and the product rule applies to \(D\).
The equation for (3) modulo four is therefore
\[
                 \bar A_0(f^2+t_A f)
                    =\overline{\frac{H-E(A_0)}2}.                      \tag{8}
\]
The right side exists by (2).
This equation is linear over \(\mathbb F_2\) in the indicators of the switches because squaring is additive in that field.
The kernel requires \(f(f+t_A)=0\) in a field.
By independence there are at most two solutions and at most one if \(t_A=0\).

<a id="double"></a>
## Choosing the signs at multiplicity two

For each solution of (8), let \(A_1\) include these switches and leave \(I_2\) unchanged.
Write
\[
  w_r=T_r^2-T_r=-\frac{E(F_r)O(F_r)}{F_r^2},\qquad
  g_r=\bar w_r=t_r^2+t_r .
\]
The \(g_r\) have disjoint sets of double poles, so they too are linearly independent.
Since \(g_r=Dt_r\), the series \(g_r\) has only odd powers.
Let \(g\) be their sum over the selected switches in \(I_2\).
Each multiplier is \((1-2T_r)^2=1+4w_r\), hence
\[
 \overline{\frac{E(A)-E(A_1)}4}
      =E(\bar A_0 g)=O(\bar A_0)g.
\]
There are no mixed terms after this division and reduction.
The equation modulo eight is
\[
           O(\bar A_0)g=\overline{\frac{H-E(A_1)}4}.                   \tag{9}
\]
Its right side exists by (8).
When \(O(\bar A_0)\ne0\), multiplication by it is injective, so each choice in (8) leaves at most one choice in (9).

Suppose \(O(\bar A_0)=0\).
Now \(t_A=0\), so there was at most one solution of (8).
Equation (9) requires \(H-E(A_1)\) to be divisible by eight.
If so, put \(K_1=\overline{O(A_1)/2}\), which exists because \(\bar A_1=\bar A_0\).
For \(V=E(F_r)\), \(W=O(F_r)\) one has
\[
 E(w_r)=\frac12\left(-\frac{VW}{(V+W)^2}+\frac{VW}{(V-W)^2}\right)
       =\frac{2V^2W^2}{(V^2-W^2)^2},\qquad
 \overline{E(w_r)/2}=g_r^2 .
\]
In the full product the terms containing two or more factors \(4w_r\) vanish modulo sixteen.
Using \(E(A_1w_r)=E(A_1)E(w_r)+O(A_1)O(w_r)\) and \(\overline{O(w_r)}=g_r\) gives
\[
           \overline{E(A_1w_r)/2}=\bar H g_r^2+K_1g_r .
\]
Summing over the switches gives the equation modulo sixteen
\[
        \bar H g^2+K_1g=\overline{\frac{H-E(A_1)}8}.                   \tag{10}
\]
The kernel requires \(g(\bar H g+K_1)=0\), so there are at most two solutions, including when \(K_1=0\).

Equations (8)–(10) can be solved by clearing their fixed denominators in \(\mathbb F_2(z)\) and comparing polynomial coefficients.
An empty index set gives the single sum zero, which must still satisfy the equation.
An inconsistent right side eliminates that choice.
In the injective case of (9) one can check modulus sixteen directly on the remaining choices.
In all cases at most two candidates remain for the exact check.

For uniqueness, if two exact choices differed, write the resulting polynomials as \(JT\) and \(JT_-\) with \(T\) the nonempty product of the changed factors with their full multiplicities.
The factor \(J\) contains \(P\) and the unchanged factors.
Then
\[
                  E(JT)-E(JT_-)=2O(J)O(T).
\]
The polynomial \(T\) is coprime to \(T_-\) and nonconstant, so \(O(T)\ne0\).
Also \(P\mid J\) and \(P\nmid J_-\), so \(O(J)\ne0\).
This contradicts (3).

<a id="height"></a>
## How small a height forces equality on one orbit

Fix \(b\in B\) and abbreviate \(q=q_b\), \(\zeta=\zeta_b\), \(L=\mathbb Q(\zeta)\).
For complex conjugation \(c\), reciprocity gives
\[
  c(U_b)
     =\frac{\zeta^{-n}A(\zeta)}{(-\zeta)^{-n}A(-\zeta)}=U_b
\]
since \(n\) is even.
The same reasoning applies to every conjugate, so \(\mathbb Q(U_b)\) is totally real.
All evaluations here are nonzero by the [order separation](#division).

For a polynomial \(V\) nonzero on this orbit put
\[
       u_V(x)=V(x)/V(-x),\qquad \ell_V(x)=\log|u_V(x)|
                    \quad(\operatorname{ord}(x)=q).
\]
Each \(u_{F_r}(\zeta)\) is an algebraic unit.
Indeed by inversion of the divisor factorization of \(1-z^r\) it is a product of integer powers of \((1-\eta)/(1+\eta)\) with \(\eta=\zeta^j\), \(j\mid r\).
Every such \(j\) is odd, so \(l=\operatorname{ord}(\eta)\) is divisible by four.
Then \(-\eta=\eta^{1+l/2}\) has order \(l\) since \(1+l/2\) is relatively prime to \(l\).
The geometric sum for that exponent proves integrality of \((1+\eta)/(1-\eta)\), and applying the same argument to \(-\eta\) proves integrality of its inverse.
Indeed \(l/2\) is even, so \((-\eta)^{1+l/2}=\eta\).

Write \(\mathbb E_q\) for the uniform mean over the primitive \(q\)-th roots and use the local absolute values extending \(|p|_p=p^{-1}\).
We obtain
\[
 \begin{aligned}
 2h(U_b)
 &=\frac{1}{\varphi(q)}
       \sum_{p}\sum_{v\mid p}[L_v:\mathbb Q_p]\,
                   \big|\log |u_P(\zeta)|_v\big|\\
 &\quad+\mathbb E_q\left|
        \ell_P(x)+\sum_{r\in I}\epsilon_r e_r\ell_{F_r}(x)
                                    \right|.
 \end{aligned}                                                        \tag{11}
\]
The first term sums over rational primes \(p\) and places \(v\) of \(L\) above \(p\), with only finitely many nonzero contributions.
Indeed \(h(U_b^{-1})=h(U_b)\) by reversing the primitive minimal polynomial.
Adding the two local height formulas in \(L\) gives absolute logarithms at every place, with the complex places counted by both embeddings.
The cyclotomic units contribute zero at finite places and switching an argument inverts the corresponding ratio.
This proves (11).

If \(U_b\ne\pm1\), apply [Schinzel's corrected Theorem 2 for a linear polynomial](../audits/literature/Sch73/Yin_U001.md#linear-height) in \(\mathbb Q(U_b)\).
The hypothesis holds since \(U_b\) is real and \(U_b^2\ne1\).
The bound \(2h(U_b)\ge\log((1+\sqrt5)/2)\) includes nonintegral elements.
Thus (4) forces \(U_b=-1\), and this value satisfies (4).
The sign at the chosen embedding distinguishes the two possibilities \(1\) and \(-1\).

For every \(b\), the equality \(U_b=-1\) gives \(E(A)(\zeta_b)=0\), hence \(\Phi_{q_b}\mid E(A)\) by irreducibility.
These factors are distinct, and \(H\) and \(E(A)\) are monic of the same degree \(n\).
This gives (3).
Conversely (3) gives \(U_b=-1\) on every selected orbit.
The integer test avoids any need to decide a near equality between approximate heights.

<a id="collisions"></a>
## Opposite roots at odd residue characteristics

Suppose (3) holds.
Let \(\mathfrak p\) be any prime ideal of \(K=\mathbb Q(\alpha)\) over an odd prime \(p\), and normalize \(v_{\mathfrak p}\) to have value group \(\mathbb Z\).
Write \(o_{\mathfrak p}(\alpha)\) for the order of the nonzero reduction of \(\alpha\).
We claim
\[
 \begin{aligned}
 v_{\mathfrak p}(C_0(-\alpha))&=0,\\
 v_{\mathfrak p}(P(-\alpha))
    &=\sum_{b\in B}v_{\mathfrak p}(\Phi_{q_b}(\alpha)),\\
 v_{\mathfrak p}(P(-\alpha))>0
    &\quad\Longleftrightarrow\quad
       o_{\mathfrak p}(\alpha)
           \in\{q_b/p^{v_p(q_b)}:b\in B\}.
 \end{aligned}                                                        \tag{12}
\]
Here \(v_p\) denotes the ordinary exponent of \(p\) in an integer.

For \(k=p^j t\) with \(p\nmid t\), the roots of \(\Phi_k\) in characteristic \(p\) are the elements of order \(t\).
For \(j=0\) this follows by separability and divisor factorization of \(z^t-1\).
For \(j\ge1\) use
\[
          \Phi_{p^j t}(z)\Phi_t(z^{p^{j-1}})=\Phi_t(z^{p^j}),
\]
which follows by listing the orders over the primitive \(t\)-th roots in characteristic zero.
After reduction modulo \(p\) and cancellation, \(\Phi_{p^j t}\) becomes the reduction of \(\Phi_t\) raised to \(p^j-p^{j-1}\).
This argument allows \(p\mid b\).

At the root \(\alpha\), (3) gives
\[
                   P(-\alpha)C_0(-\alpha)=2H(\alpha).
\]
All three evaluations are nonzero algebraic integers.
If \(H(\alpha)\) is a unit at \(\mathfrak p\), each factor on the left has valuation zero.
Otherwise the order of the reduction of \(\alpha\) is \(q_b/p^{v_p(q_b)}\) for some \(b\in B\).
Its power of two is \(2^{a+1}\) because \(p\) is odd.
An element \(x\) of order \(l\) divisible by four in this residue field satisfies \(-x=x^{1+l/2}\), also of order \(l\).
The order of every root of the reduction of \(C_0\) has \(2\)-adic valuation at most one by the same calculation of the roots of \(\Phi_k\).
Hence \(C_0(-\alpha)\) is a unit at \(\mathfrak p\) in this case too.
Taking valuations proves (12), including simultaneous contributions of several \(b\) at the same prime.
No equality at a prime over two is asserted in (12).

In fact for every root \(x\) of \(P\) in \(\overline{\mathbb F}_p\) the identity gives
\[
               P(-x)=0\quad\Longleftrightarrow\quad
      \operatorname{ord}(x)\in\{q_b/p^{v_p(q_b)}:b\in B\}.             \tag{13}
\]
If \(P(-x)=0\), then \(2H(x)=0\), and the reverse direction follows from \(C_0(-x)\ne0\) when \(H(x)=0\).
Thus the occurrence of opposite roots at a fixed odd prime is the same for all roots of any one order.
The presence of two different powers of two among the orders of opposite roots, even at different odd primes, rules out every choice in (1).
A single such order with \(2\)-adic valuation below two also suffices.
Only odd primes dividing the nonzero integer \(\operatorname{Res}(P,P_-)\) can have such a pair, since a common root forces the resultant to vanish modulo the prime.

<a id="large"></a>
## How large can a surviving order be?

For \(0<\mu\le1\) and every fixed \(\delta>0\), the same input as in (7) gives
\[
                           \max_{b\in B}q_b\ll_\delta d^{1+\delta}.   \tag{14}
\]
To see this take \(q=q_b\).
Every prime ideal of \(K\) at which \(\alpha\) has order exactly \(q\) has odd residue characteristic, since \(q\) is even.
Its characteristic is also prime to \(q\).
By (12) the prime ideal divides \(P(-\alpha)\).
Consequently the normalized weight \(S_q(\alpha)\) of the simple primitive divisors in [C933 v2](Yin_C_G0933_v2.md#statement) satisfies
\[
 S_q(\alpha)\le d^{-1}\log|N_{K/\mathbb Q}P(-\alpha)|
                 =d^{-1}\log|\operatorname{Res}(P,P_-)|.
\]
This uses the comparison of the radical with the norm in [C933 v2](Yin_C_G0933_v2.md#transfer).
Indeed the product of the distinct residue fields is a quotient of the ring of integers modulo \(P(-\alpha)\) by the Chinese remainder theorem, and the latter has cardinality given by the absolute determinant of multiplication by \(P(-\alpha)\).

Use the Vandermonde matrix on the \(2d\) distinct roots of \(PP_-\).
The absolute determinant is the product of the absolute resultant and the two absolute Vandermonde determinants on the separate root sets.
Each separate determinant has square a nonzero integer, since its square is symmetric in the roots of a monic integral polynomial.
The row at a root \(\gamma\) has Euclidean norm at most \(\sqrt{2d}\max(1,|\gamma|)^{2d-1}\).
Bounding the volume by the product of the row lengths gives
\[
           S_q(\alpha)\le\log(2d)+2(2d-1)\mu/d .
\]
If \(q\ge d^{1+\delta}\) tends to infinity, [C933 v2, (1) and (4)](Yin_C_G0933_v2.md#size) gives \(S_q(\alpha)\sim\varphi(q)\mu/d\) and \(\varphi(q)\mu/d\ge q^{\delta/(1+\delta)-o(1)}\).
The power lower bound there uses [Voutier's Corollary 2](../audits/literature/Vou96/Yin_U001.md#height) for the nontorsion unit of degree \(d\ge2\).
This contradicts the preceding logarithmic bound and proves (14).
The estimate applies separately to the orders and gives no such bound for the arbitrary odd multiples used in lifting (3).

<a id="examples"></a>
## Two tests of the exact conditions

Take the [degree-ten Lehmer polynomial](Yin_C_G0883_v8.md#lehmer)
\[
                P=z^{10}+z^9-z^7-z^6-z^5-z^4-z^3+z+1.
\]
It is the [irreducible member at delay eight](../ledger/Yin_L_G0462_v3.md#minus-delay-progression) with one simple exterior root.
For the exterior root \(\gamma\), every embedding of \(\mathbb Q(\gamma)\) fixing \(\gamma^j\) sends \(\gamma\) to a root of the same modulus.
Uniqueness of the exterior root then gives \([\mathbb Q(\gamma):\mathbb Q(\gamma^j)]=1\) for every \(j\ge1\).
Thus the algebraic hypotheses hold.
Direct multiplication gives
\[
 \begin{aligned}
 A=P\Phi_6&=1-z^5-z^6-z^7+z^{12},\\
 E(A)&=1-z^6+z^{12}=\Phi_{36},\\
 A(z)(1+z^6)&=1-z^5-z^7-z^{11}-z^{13}+z^{18}.
 \end{aligned}
\]
Here \(I=\{3\}\), \(e_3=1\), \(\epsilon_3=-1\), \(a=1\), \(B=\{9\}\) and \(G=1+z^6\).
At a point \(i\) of order four in characteristic zero, \(A(i)=A(-i)=3\) and \(\Phi_6(\pm i)=\mp i\).
In characteristic three the two points of order four are therefore opposite roots of \(P\).
Their order is \(36/3^2\), illustrating the removal of the full power of the residue characteristic in (13).

For an example with a double factor, take
\[
                     P_*=1+4z-9z^2+4z^3+z^4 .
\]
With \(t=z+z^{-1}\) its trace polynomial is \(t^2+4t-11\), with roots \(-2\pm\sqrt{15}\).
At \(t=-2+\sqrt{15}\) the discriminant \(t^2-4\) is negative, so it cannot be a square in the real field \(\mathbb Q(t)\).
A root of \(z^2-tz+1\) thus has degree four over \(\mathbb Q\), proving irreducibility.
The other trace is below \(-2\), giving one simple exterior root and its reciprocal, while the first trace gives two unit circle roots.
As above, powers retain the degree.
Direct calculation gives
\[
 \begin{aligned}
 P_*(z)(1+z)^2 &=1+6z-10z^3+6z^5+z^6,\\
 E(P_*(z)(1-z)^2)&=1-16z^2-16z^4+z^6 .
 \end{aligned}
\]
Here \(e_1=2\), \(H=1+z^6=\Phi_4\Phi_{12}\), and both signs satisfy the even coefficient congruences through modulus sixteen.
Only the first sign satisfies the exact equation.
The second sign also fails (6), since \(P_*(-1)=-15\) while \(P_*(1)=1\).
This example tests the congruence calculation on a reciprocal unit without a record assumption.

<a id="limits"></a>
## What remains to be selected

The test starts with the actual coefficients of one input and terminates with finitely many integer identities.
It gives no practical bound on the number of unsigned patterns.
The first unresolved implication for the construction is that a subsequence of every hypothetical shrinking sequence of strict records admits such patterns with simultaneous success in (4).
Before choosing a sign or a common degree one can test the necessary agreement of the \(2\)-adic valuations in (13) on the odd prime divisors of \(\operatorname{Res}(P,P_-)\).
A uniform violation there would exclude this particular construction.
Passing that test still leaves the valuation sizes in (12), the conditions at two and the simultaneous archimedean terms in (11).
The unrestricted Lehmer problem concerns all nonzero integer polynomials and requires a separate argument beyond the decision for any fixed input.

## Assessment history

### Decision finite-criterion

| Field | Value |
| --- | --- |
| date | 2026-12-30T10:53 |
| status | proved |
| reason | I adopt the exact test, necessary conditions, examples and estimates at the scopes checked by R2857. I checked the common division, recovery modulo two, both sign systems and the valuations at odd places. The sharper bounds (7) and (14) retain the external assumptions of C933 v2. This tests each specified input without giving uniform existence of the multiplier on a sequence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1000 v1](#statement) | Finite selection of a cyclotomic multiple with only odd interior exponents, constraints at opposite roots, and an equivalent height test. |
| argument | [Common factors](#division) | Reduction to the two signs and all lifts. |
| argument | [Norms](#orders) | Allowed orders and multiplicities. |
| argument | [Finite range](#bounds) | Cutoff and the stronger asymptotic estimate. |
| argument | [Characteristic two](#parity) | Uniqueness of the surviving even polynomial. |
| argument | [Simple factors](#simple) | First sign system. |
| argument | [Double factors](#double) | Other two moduli and uniqueness over the integers. |
| argument | [Primitive orbits](#height) | Finite and archimedean costs and the height criterion. |
| argument | [Opposite roots](#collisions) | Odd residue characteristics and the common valuation. |
| argument | [Order size](#large) | Bound for the surviving orders. |
| argument | [Boundary tests](#examples) | A reduced identity and two signs agreeing to modulus sixteen. |
| argument | [Remaining question](#limits) | Simultaneous success for a varying input. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Measure and height. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Power degrees for records. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic factorizations. |
| dependency | [Mil22](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) | Degree of a primitive cyclotomic orbit. |
| dependency | [Lou97](../audits/literature/Lou97/Yin_U001.md#lou97-u001) | Resultants of cyclotomic polynomials. |
| dependency | [Ste77](../audits/literature/Ste77/Yin_U001.md#ste77-theorem-one) | Finite degree cutoff. |
| dependency | [C933 v2](Yin_C_G0933_v2.md#statement) | Sharper upper bounds for unit orders. |
| dependency | [C933 v2](Yin_C_G0933_v2.md#size) | Size of the order. |
| dependency | [C933 v2](Yin_C_G0933_v2.md#inputs) | Limits on the external assertions. |
| dependency | [C933 v2](Yin_C_G0933_v2.md#transfer) | Radical and norm comparison. |
| dependency | [Ope26u](../audits/literature/Ope26u/Yin_U001.md#evidence) | Underlying evidence for the sharper estimates. |
| dependency | [Sch73](../audits/literature/Sch73/Yin_U001.md#linear-height) | The height test for a totally real value. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Height lower bound. |
| dependency | [C883 v8](Yin_C_G0883_v8.md#lehmer) | The degree ten example. |
| support | [C995 v1](Yin_C_G0995_v1.md#cost) | Context of the two opposite directions. |
| support | [R1812](../audits/reviews/Yin_R_G1812_v1.md#finding) | Review scope for the sharper input. |
| support | [L462 v3](../ledger/Yin_L_G0462_v3.md#minus-delay-progression) | Earlier example using the same multiple. |
| review | [R2857](../audits/reviews/Yin_R_G2857_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-finite-criterion)
