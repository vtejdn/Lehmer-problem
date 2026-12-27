---
author: Yin
---

# Geometric sums of minimum coefficient length with bounded power means and large sampled maxima

<a id="origin"></a>
## Why compare the two averages

I proposed this example for Sheng Yin in a strategic comparison on 27 December 2026 UTC and began developing this proof draft at 2026-12-27T18:05 UTC.
It concerns the [sampling question in S35](../strategies/Yin_S_G0035.md#sampling) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The question is whether control of a fixed power mean over a distribution of blocks can give an absolute bound on the joint height of many independent samples.
The example keeps the prescribed coefficientwise mean and minimum length, while the logarithmic Mahler measure of the whole polynomial tends to infinity.

I use the [fixed common-zero theorem](../audits/literature/AAS25/Yin_U001.md#number-field) to transfer a length bound through specialization.
A separate application of [Nguyen-Dang's Theorem A](Yin_C_G0345_v1004.md#source) gives irreducibility of the resulting one-variable polynomial.
The length bound uses AAS25 without ND26, and the estimates of the two averages follow directly from the geometric sums.

<a id="statement"></a>
## A family of reciprocal integer polynomials and a law on their terms

Use natural logarithms and Haar probability \(\nu\) on the circle, with product probability on higher-dimensional tori.
For an integral Laurent polynomial \(G\) write \(\ell(G)\) for the sum of the absolute values of its coefficients after collecting terms.
For \(G\ne0\) let \(m(G)=\int\log|G|\) be its [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure).
A signed monomial multiplier preserves both quantities.
Put \(\log^+ x=\log\max(1,x)\) for \(x\ge0\).

For each integer \(t\ge4\) put
\[
  D_l(Z)=\sum_{k=0}^{l-1}Z^k\quad(l\ge1),\qquad
  M_j=2^{t-j}+2\quad(1\le j\le t),\qquad
  S_t=\sum_j M_j=2^t+2t-1,\qquad \Lambda_t=2S_t .
\]
In independent variables \(Y_1,Z_1,\ldots,Y_t,Z_t\) form
\[
 W_t(Y,Z)=\sum_{j=1}^t
      \left(Y_jD_{M_j}(Z_j)+Y_j^{-1}D_{M_j}(Z_j^{-1})\right).          \tag{1}
\]
There are positive integers \(a_j,b_j\), depending on \(t\), such that for \(d_t=\max_j(a_j+(M_j-1)b_j)\) the polynomial
\[
       F_t(z)=z^{d_t}\sum_{j=1}^t
       \left(z^{a_j}D_{M_j}(z^{b_j})+
             z^{-a_j}D_{M_j}(z^{-b_j})\right)
\]
is monic reciprocal of degree \(2d_t\), with constant term one and precisely \(\Lambda_t\) nonzero coefficients, all one.
The coefficient gcd and the gcd of the support differences are both one, and \(F_t\) has no root of unity.
For every root \(\alpha\) of \(F_t\),
\[
 \min\{\ell(G):0\ne G\in\mathbb Z[z,z^{-1}],\ G(\alpha)=0\}
     =\ell(F_t)=\Lambda_t,\qquad
                       m(F_t)\sim\log t\quad(t\to\infty).             \tag{2}
\]
In particular every nonzero integral Laurent multiple of \(F_t\) has length at least \(\Lambda_t\).
With the additional factorization input specified [below](#factorization), the same choices can make \(F_t\) irreducible over \(\mathbb Q\).

Use the \(2t\) blocks in the displayed order for \(F_t\).
Take \(j\) in increasing order.
For each \(j\) list the terms of \(z^{a_j}D_{M_j}(z^{b_j})\) first and those of \(z^{-a_j}D_{M_j}(z^{-b_j})\) second, each in increasing order of the summation index \(k\).
Apply the shift by \(d_t\) to all terms.
For each integer \(1\le s\le t\), take a uniformly random starting position and let \(B\) be the sum of the next \(s\) terms including that position, reading cyclically.
Then
\[
                 \ell(B)=s,\qquad \mathbb E B=(s/\Lambda_t)F_t        \tag{3}
\]
coefficientwise.
For \(0<p<\infty\) and an integer \(r\ge1\) take independent copies \(B_1,\ldots,B_r\) and write
\[
 P_p(z)=(\mathbb E|B(z)|^p)^{1/p},\qquad
 P_{p,r}(z)=\left(\frac1r\sum_{i=1}^r|B_i(z)|^p\right)^{1/p}.
\]
For every fixed \(p\) in this range, uniformly in \(t,s,r\),
\[
        \int\log^+ P_p\,d\nu+
             \mathbb E\int\log^+ P_{p,r}\,d\nu\le C_p<\infty .         \tag{4}
\]
In particular this holds for \(s=t\) and for each fixed \(s\) once \(t\ge s\).

For every \(H\ge0\) and \(0<\eta<1\) there are positive integers \(s_0,t_0,r_0\) such that whenever \(t\ge t_0,\ s_0\le s\le t,\ r\ge r_0\),
\[
 \Pr\left\{\int\log\max(1,|B_1|,\ldots,|B_r|)\,d\nu>H\right\}
                         \ge 1-\eta .                                \tag{5}
\]
All these conclusions use one choice of \(F_t\) for each \(t\), independent of \(p,H,\eta\).
The proof of (5) uses the windows in (3) directly.
The bounds (4) and (5) also hold for sampling one full block with probability \(M_j/\Lambda_t\) for each of the two blocks of index \(j\), dropping the parameter \(s\) in that comparison.
Those draws have varying lengths.

<a id="length"></a>
## A lower bound before specialization

Fix \(t\) throughout the algebraic arguments.
We prove that
\[
 \ell(W_t A)\ge 2 S_t
 \quad\text{for every nonzero integral Laurent polynomial }A
                         \text{ in the same variables}.              \tag{6}
\]
Choose a subset \(I\) of the \(Z\)-indices of minimum cardinality \(v\) such that the substitution \(Z_j=1\) for \(j\notin I\) leaves \(A\) nonzero.
Write \(A_I,W_I\) for the two specialized polynomials.
The substitution cannot increase coefficient length by the triangle inequality.
Each \(Z_j-1\) with \(j\in I\) divides \(A_I\) by minimality, and the factors are pairwise nonassociate primes.
Consequently every nonzero coefficient of \(A_I\) as a polynomial in the \(Y\)-variables is a Laurent polynomial divisible by \(\prod_{j\in I}(Z_j-1)\).

Every nonzero integral Laurent polynomial divisible by this product has length at least \(2^v\).
For \(v=0\) this is integrality.
For \(v>0\), group the coefficients in powers of one of these \(Z_j\).
Their sum is zero, so at least two are nonzero, and each is divisible by the remaining product.
Induction gives the assertion.

Consider the \(Y\)-exponents \(\pm e_j\) of \(W_I\), where \(e_j\) is the corresponding coordinate vector.
For each such exponent choose a real linear functional making it the unique maximizer among these exponents.
A small perturbation within this open set also gives a unique maximizing \(Y\)-exponent of \(A_I\), by avoiding finitely many proper hyperplanes.
At the sum of the two maximizing exponents the coefficient of \(W_I A_I\) is exactly the product of the two coefficients.
Indeed any decomposition of this sum must maximize the chosen functional on each of the two supports.
In particular different choices of the maximizing exponent of \(W_I\) yield distinct output exponents, since the decomposition for each is unique.

When \(v<t\), the two coefficients of \(W_I\) for each \(j\notin I\) are both \(M_j\).
The corresponding output coefficients therefore contribute at least
\[
 2^{v+1}\sum_{j\notin I} M_j
       \ge 2^{v+1}\sum_{j=v+1}^t M_j
       =2\left(2^t+2^v(2(t-v)-1)\right)\ge 2S_t .
\]
For the last inequality, the successive ratios of \(2^v(2(t-v)-1)\) on \(0\le v\le t-1\) decrease, so its minimum is at an endpoint.
The endpoint values are \(2t-1\) and \(2^{t-1}\), with \(2^{t-1}\ge2t-1\) for \(t\ge4\).
When \(v=t\), all \(2t\) selected output coefficients are nonzero multiples of \(\prod_{j\in I}(Z_j-1)\).
Their total length is at least \(2t\,2^t\ge 2S_t\).
This proves (6).

<a id="powers"></a>
## Irreducibility after adjoining roots of all the variables

For each integer \(q\ge1\) substitute \(Y_j^q,Z_j^q\) in (1).
We prove that the resulting Laurent polynomial is irreducible over \(\mathbb C\).
Put
\[
 A_j=D_{M_j}(Z_j^q),\qquad C_j=D_{M_j}(Z_j^{-q})=Z_j^{-q(M_j-1)}A_j,
 \qquad B=\sum_{j=2}^t(A_jY_j^q+C_jY_j^{-q}).
\]
After multiplication by \(Y_1^q\) the polynomial is \(f(Y_1^q)\), where
\[
              f(X)=A_1X^2+BX+C_1 .
\]
Let \(K\) be the rational function field over \(\mathbb C\) of all variables except \(Y_1\).
First \(f\) is irreducible over \(K\).
To see this consider its discriminant as a rational function of \(Y_2\) over an algebraic closure of the field of the other variables in \(K\).
It factors as
\[
             (B-2\sqrt{A_1C_1})(B+2\sqrt{A_1C_1}).
\]
Writing \(B=A_2Y_2^q+C_2Y_2^{-q}+B'\), each factor times \(Y_2^q\) is quadratic in \(Y_2^q\) with nonzero constant term.
Both discriminants \((B'\pm2\sqrt{A_1C_1})^2-4A_2C_2\) are nonzero since the coefficient of \(Y_3^{2q}\) in each is \(A_3^2\).
Thus the two factors have only simple nonzero roots in \(Y_2\), using characteristic zero.
Their difference is a nonzero constant in \(Y_2\), so the discriminant of \(f\) has simple zeros and is not a square in \(K\).

To control the further root extraction choose \(\omega\ne0\) with \(\omega^q\) a nontrivial \(M_1\)-th root of unity.
At \(u=Z_1-\omega=0\) the functions \(A_1,C_1\) have simple zeros and \(B\) is a nonzero element of the field \(E\) of rational functions in all variables except \(Y_1,Z_1\).
Expand \(K=E(Z_1)\) in \(E((u))\).
The equation \(f(X)=0\) has a power series solution \(X=x\) with constant term zero and order one.
Indeed the coefficient of \(u^n\) for \(n\ge1\) determines the next coefficient of \(x\) linearly with multiplier \(B\), and the linear coefficient of \(C_1\) is nonzero.
By irreducibility \([K(x):K]=2\).

Set \(u=v^q\) and choose \(y\in\overline E((v))\) with \(y^q=x\) and order one in \(v\).
Such \(y\) is \(v\) times a power series root of the unit \(x/v^q\), obtained by choosing a nonzero constant root and solving successively with nonzero linear multiplier.
Every nonzero element of \(K(x)\) has order divisible by \(q\) in \(v\).
The nonzero terms of a linear combination of \(1,y,\ldots,y^{q-1}\) over \(K(x)\) have distinct orders modulo \(q\), so the term of least order cannot cancel.
Thus \([K(y):K(x)]=q\), using \(y^q=x\) for the upper bound.
The tower law gives \([K(y):K]=2q\), proving irreducibility of \(f(Y_1^q)\) over \(K\) since it has degree \(2q\) and vanishes at \(y\).
Its coefficients are relatively prime in the Laurent ring of the other variables since any irreducible divisor of \(A_1\) is associated to a linear factor in \(Z_1\) and \(B\) is independent of \(Z_1\).
By [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products) the polynomial is irreducible over that ring as well.
Its constant term in \(Y_1\) is nonzero, so inverting \(Y_1\) preserves the conclusion.

<a id="lattice"></a>
## Enlarging the exponent lattice and projecting to cosets

Let \(L=\mathbb Z^{2t}\) be the exponent lattice of (1) and embed \(L\) in any free abelian group \(\Gamma\) of finite rank.
We identify its image with \(L\) and use the Laurent group rings with these exponents.
Extend the images of the coordinate basis of \(L\) to a basis of \(\Gamma\otimes_{\mathbb Z}\mathbb Q\).
Choose \(q\ge1\) clearing the denominators of the coordinates of a fixed integral basis of \(\Gamma\) in this rational basis.
The lattice generated by the rational basis vectors divided by \(q\) contains \(\Gamma\).
In its coordinates the image of \(W_t\) is the polynomial just considered with all variables raised to \(q\), with possible extra independent Laurent variables.
Its irreducibility persists on adjoining those variables since quotienting by this prime Laurent polynomial gives a domain, and a Laurent extension of a domain is a domain.
Every nonunit factor in \(\mathbb C[\Gamma]\) would still have at least two terms in the larger lattice, since the map on exponents is injective.
Hence \(W_t\) is irreducible in \(\mathbb C[\Gamma]\), including when \(\Gamma/L\) has torsion.

Moreover any nonzero \(U\in\mathbb Z[\Gamma]\) divisible by \(W_t\) in \(\mathbb Q[\Gamma]\) has length at least \(\Lambda_t\).
Indeed the quotient is integral by primitivity of \(W_t\).
Explicitly, clearing a least positive integer denominator greater than one and reducing the product identity modulo a prime dividing that denominator would give a product of two nonzero elements equal to zero in a Laurent ring over a field.
Write the integral quotient as a finite sum of monomials times nonzero elements of \(\mathbb Z[L]\), choosing one monomial for each occupied coset of \(L\) in \(\Gamma\).
Multiplication by \(W_t\) preserves these cosets, so the lengths of the resulting products add.
Each product has length at least \(\Lambda_t\) by (6).

<a id="transfer"></a>
## A shortest relation at each nontorsion root

For a nonzero column \(a\in\mathbb Z^n\) define
\[
 \rho(a)=\min\{\|h\|_\infty:0\ne h\in\mathbb Z^n,\ h\cdot a=0\},
 \qquad \min\varnothing=+\infty .
\]
For \(a=(a_1,b_1,\ldots,a_t,b_t)^\top\) write \(W_{t,a}(z)=W_t(z^{a_1},z^{b_1},\ldots,z^{a_t},z^{b_t})\).
We claim that for fixed \(t\) and sufficiently large \(\rho(a)\), every nontorsion root of \(W_{t,a}\) has minimum relation length \(\Lambda_t\).
All support points of \(W_t\) remain distinct on specialization for sufficiently large \(\rho(a)\), since their nonzero differences form a fixed finite set.
This gives the upper bound.

Suppose there are columns \(a^{(i)}\) with \(\rho(a^{(i)})\to\infty\) and for each \(i\) a nontorsion root \(\alpha_i\) of \(W_{t,a^{(i)}}\) which also annihilates a nonzero integral Laurent polynomial \(G_i\) of length less than \(\Lambda_t\).
Write the terms of \(G_i\) in increasing exponent order.
After taking a subsequence their number \(k\) and ordered nonzero integer coefficients \(c_1,\ldots,c_k\) are fixed, by the length bound for this \(t\).
Append their exponents to \(a^{(i)}\) to obtain the column \(u_i\) of length \(2t+k\).

Use the [subsequence argument of C345 v999](Yin_C_G0345_v999.md#cancellation).
Enumerate the integer vectors \(h\) of this length and successively take infinite subsequences on which \(h\cdot u_i=0\) either always holds or always fails.
On a diagonal subsequence each answer is eventually constant.
Let \(K_0\) consist of the vectors with eventual equality.
It is a saturated subgroup, since any nonzero integral multiple giving equality implies equality for the vector itself.
Thus \(\Gamma=\mathbb Z^{2t+k}/K_0\) is free abelian of finite rank.
The first \(2t\) basis vectors embed \(L\) in \(\Gamma\), since a nonzero relation among them would contradict \(\rho(a^{(i)})\to\infty\).
The last \(k\) basis vectors have distinct images by distinctness of the exponents in each \(G_i\).
Let \(U\in\mathbb Z[\Gamma]\) have these last images as exponents with coefficients \(c_j\).
In particular \(\ell(U)<\Lambda_t\).

A finite generating set of \(K_0\) is annihilated by all sufficiently late \(u_i\).
The induced integral linear functionals on \(\Gamma\) then have coordinate columns \(v_i\) in a fixed basis.
Each fixed nonzero element of \(\Gamma\) pairs nontrivially with \(v_i\) eventually by the diagonal choice.
Since every bounded box is finite, \(\rho(v_i)\to\infty\).
The map from the original exponent lattice into \(\Gamma\), followed by evaluation against \(v_i\), agrees with evaluation against \(a^{(i)}\).
Likewise the last \(k\) images recover exactly the exponents in \(G_i\).
Writing \(\alpha_i^{v_i}\) for the point of the algebraic torus with coordinates \(\alpha_i^{(v_i)_j}\), we have
\[
        W_t(\alpha_i^{v_i})=W_{t,a^{(i)}}(\alpha_i)=0,\qquad
                  U(\alpha_i^{v_i})=G_i(\alpha_i)=0 .
\]

By the [lattice argument](#lattice), \(W_t\) is irreducible and cannot divide \(U\) in \(\mathbb Q[\Gamma]\).
The [coprime case of AAS25, Théorème 1.2](../audits/literature/AAS25/Yin_U001.md#number-field) excludes these common zeros for all sufficiently late \(i\).
The equations are fixed over \(\mathbb Q\) in the basis of \(\Gamma\), the \(\alpha_i\) are nonzero algebraic numbers of infinite order and the direction parameter tends to infinity.
We use this theorem at the [recorded statement and applicability depth](../audits/literature/AAS25/Yin_U001.md#scope).
This proves the claim without any irreducibility assumption on the one-variable sections.

<a id="torsion"></a>
## Directions with no torsion zeros

We construct a sequence of positive directions with \(\rho(a)\to\infty\) for each fixed \(t\).
Let \(e_j,f_j\) be the coordinate vectors of \(Y_j,Z_j\) in \(L\) and put
\[
  \mathcal E=\{\pm(e_j+k f_j):1\le j\le t,\ 0\le k<M_j\},
  \qquad v=e_t+f_t,\qquad x_0=e_t .
\]
Since \(M_t=3\), the values of \(x\cdot v\) on the last pair of blocks are \(\pm1,\pm2,\pm3\), and the other blocks give zero.
In particular \(x_0\) is the unique support point with value one.
For a positive integer \(N\) let \(w(N)\) have zero in the \(e_t\) coordinate and the distinct powers \(N,N^2,\ldots,N^{2t-1}\) in the other coordinates in their original order.

For every \(x\in\mathcal E\) different from \(x_0\) put \(d=x_0-x\).
Choose the least index \(j\) outside the at most two pairs of coordinates supporting \(d\).
For each \(y\in\mathcal E\) different from \(e_j\) put \(g=e_j-y\) and consider
\[
          \Delta_{x,y}(N)=(d\cdot v)(g\cdot w(N))-(g\cdot v)(d\cdot w(N)).
\]
Here \(j\) is determined by \(x\).
The \(j\)-th coordinate pair of \(g\) is nonzero and \(d\cdot v\ne0\).
Thus the vector \((d\cdot v)g-(g\cdot v)d\) has a nonzero coordinate away from \(e_t\).
The distinct powers in \(w(N)\) make \(\Delta_{x,y}(N)\) a nonzero polynomial.
Take \(N\) sufficiently large that all these finitely many integers are nonzero and set
\[
 Q_t=\prod_{p\le\Lambda_t,\ p\ {\rm prime}}p,\qquad
 n=2Q_t\prod_{x,y}|\Delta_{x,y}(N)|,\qquad a=v+n w(N),              \tag{7}
\]
where the product uses exactly the pairs just specified.
For a fixed nonzero integer vector \(h\) supported on the \(e_t\) coordinate we have \(h\cdot a=h\cdot v\ne0\).
Otherwise \(|h\cdot w(N)|\to\infty\), so \(h\cdot a\ne0\) eventually.
This gives \(\rho(a)\to\infty\) and the coordinate \(a_t=1\) gives a primitive direction.

If \(\zeta\) of order \(h\) were a zero, partition the sum of the \(\Lambda_t\) terms \(\zeta^{x\cdot a}\) into nonempty minimal vanishing subsums by removing one at a time.
Each subsum has at least two terms.
By the [rational minimal-relation bound of C262 v2](Yin_C_G0262_v2.md#minimal-vanishing-order), the ratio of any two terms in a subsum raised to \(Q_t\) is one, even when values repeat.
Choose \(x\ne x_0\) in the subsum containing \(x_0\).
For the index \(j\) specified by \(x\), choose \(y\ne e_j\) in the subsum containing \(e_j\).
Thus \(h\) divides both \(Q_t(d\cdot a)\) and \(Q_t(g\cdot a)\).
Multiplying the first by \(g\cdot w(N)\) and subtracting the second times \(d\cdot w(N)\) shows \(h\mid Q_t\Delta_{x,y}(N)\).
By (7), \(h\mid n\).
It follows that
\[
 W_{t,a}(\zeta)=W_{t,v}(\zeta)=
        2(S_t-3)+\sum_{k=1}^3(\zeta^k+\zeta^{-k})>0 ,
\]
since the last six terms sum to at least \(-6\).
This contradicts vanishing.

For all sufficiently large \(N\) the terms have distinct exponents.
Opposite support points give opposite exponents, so taking \(d_t\) equal to the largest exponent gives the stated monic reciprocal polynomial with constant term one and coefficient gcd one.
Its support differences include \(2\) from \(\pm e_t\) and the odd integer \(b_t=1+n\,w(N)_{f_t}\) from \(e_t+f_t,e_t\).
Their gcd is one.
All its roots now satisfy the hypotheses of the [minimum length argument](#transfer).

<a id="factorization"></a>
## The additional one-variable irreducibility statement

Only this paragraph uses [Nguyen-Dang, Theorem A, first assertion over the rationals](../audits/literature/ND26/Yin_U005.md#nd26-u005-statement) at the [verification scope of C345 v1004, (4)](Yin_C_G0345_v1004.md#source), including its external kernel and correspondence assumptions.
The polynomial \(W_t\) is absolutely irreducible by the [power substitution argument](#powers) for \(q=1\).
It has more than two terms, so it has no geometric torsion factor.
For any nonsingular integral square matrix \(U\), substitution by the monomials with exponent rows \(U\) embeds the exponent lattice by \(U^\top\).
The [enlarged lattice argument](#lattice) shows that the resulting polynomial is still absolutely irreducible.
For \(\rho(a)\) sufficiently large at this fixed \(t\), the theorem gives a factorization \(a=Ub\) for which each rational irreducible factor after the first substitution gives one irreducible nonunit after the second substitution and removal of torsion.
There is just one factor after the first substitution, and (7) excludes all torsion zeros after the second.
Thus \(W_{t,a}\) is irreducible over the rational Laurent ring.
Its shifted polynomial with constant term one is irreducible over \(\mathbb Q\).
With this input \(F_t\) is the minimal polynomial of each of its roots.
It already minimizes length among its cyclotomic multiples by (2), with the empty product realizing the minimum.

<a id="measures"></a>
## The whole logarithmic measure grows like the logarithm of the number of pairs

For \(0<q<1\) the geometric sum satisfies
\[
 \int |D_l|^q\,d\nu\le I_q:=\int (2/|1-z|)^q\,d\nu<\infty
                        \qquad(l\ge1),                              \tag{8}
\]
by the geometric series identity and integrability of \(|\theta|^{-q}\) near zero.
Also \(m(D_l)=0\), since \(D_l=(1-z^l)/(1-z)\) and both binomials have measure zero.
The integral of \(\log^+|D_l|\) is at most \(\log2\), by the same upper bound \(2/|1-z|\ge1\).
For \(A\ge1,\ l\ge32 A\) we have
\[
              \nu\{|D_l|>A\}\ge 1/(48A).                            \tag{9}
\]
Indeed on \(0<x\le1/(16 A)\) the denominator of
\(|D_l(e^{2\pi i x})|=|\sin(\pi lx)|/|\sin(\pi x)|\) is at most \(1/(4A)\).
The complete periods of \(x\mapsto|\sin(\pi lx)|\) in that interval have total length \(\lfloor l/(16A)\rfloor/l\ge 1/(32A)\).
On two thirds of each such period this function is at least \(1/2\), giving a quotient at least \(2A\) there.

By (8), subadditivity of the \(q\)-th power of absolute values and concavity of the logarithm give \(m(W_t)\le q^{-1}\log(2t I_q)\).
For a lower bound fix \(Z\) outside the null set where some \(D_{M_j}(Z_j)\) vanishes.
For each \(j\), multiplication by \(Y_j\) gives a polynomial in that variable of degree two with leading coefficient \(D_{M_j}(Z_j)\).
By [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001), integration of the logarithm over \(Y_j\) gives at least \(\log|D_{M_j}(Z_j)|\) for all the other phases.
After integration over all \(Y\) the same mean dominates each such lower bound.
The [integrability of the logarithm](../audits/literature/Den09/Yin_U001.md#mahler-measure) permits these iterated integrals, giving
\[
               m(W_t)\ge\int\log\max_{j\le t}|D_{M_j}(Z_j)|\,d\nu^t(Z).
\]
The negative part on the right has integral at most \(\log2\) by comparison with \(D_3(Z_t)\), whose positive and negative logarithmic parts have equal integrals.
For fixed \(0<\gamma<1\) take \(A=t^\gamma\).
For large \(t\) the first \(\lfloor t/2\rfloor\) lengths exceed \(32A\).
By independence and (9) the probability that none of these moduli exceeds \(A\) is at most \(\exp(-\lfloor t/2\rfloor/(48A))=o(1)\).
Therefore \(m(W_t)\ge(1-o(1))\gamma\log t-\log2\).
Letting \(\gamma\) and \(q\) approach one in the lower and upper bounds gives \(m(W_t)\sim\log t\).

<a id="choice"></a>
## Choosing one direction for each \(t\)

Along (7) with \(t\) fixed, [Lawton's theorem as recorded in Den09, Theorem 14](../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) gives \(m(W_{t,a})\to m(W_t)\) since \(\rho(a)\to\infty\).
Here the multiplicative measures in the source are positive, so taking logarithms preserves the limit.
For \(1\le J,s\le t\) consider the continuous functions
\[
       g_{J,s}(Z)=\log\max(1,|D_s(Z_1)|,\ldots,|D_s(Z_J)|),\qquad
       g_{J,*}(Z)=\log\max(1,|D_{M_1}(Z_1)|,\ldots,|D_{M_J}(Z_J)|).
\]
Their means at \(Z_j=z^{b_j}\) tend to the means on the product torus.
Indeed this holds for a trigonometric polynomial, since each fixed nonconstant character has zero specialized mean eventually by the same condition on \(\rho(a)\).
Uniform approximation of a continuous function here follows by convolution with products of the kernels \(K^{-1}|1+z+\cdots+z^{K-1}|^2\).
They have integral one by orthogonality and mass tending to zero outside every neighborhood of one by the geometric series bound, so uniform continuity gives the approximation.

For each \(t\) choose a single sufficiently large \(N\) making all the algebraic conclusions above hold and satisfying
\[
 \left|m(F_t)-m(W_t)\right|\le 1/t,\qquad
 \left|\int g(z^{b_1},\ldots,z^{b_t})\,d\nu(z)
              -\int g(Z)\,d\nu^t(Z)\right|\le 1/t                     \tag{10}
\]
for every \(g\) in the finite list of both kinds.
One can include the additional threshold for [irreducibility](#factorization) when using that input.
This proves the measure assertion of (2) and fixes the polynomials before choosing a sample.
The thresholds may depend on \(t\).

<a id="windows"></a>
## Power means of the cyclic windows

Each window has length \(s\) since all terms have coefficient one and distinct exponents.
Each term occurs in exactly \(s\) of the \(\Lambda_t\) possible windows, proving (3).
If a window lies in either block of index \(j\), its boundary modulus equals \(|D_s(z^{b_j})|\), since reversal and monomial shifts preserve this modulus.
The probability of that event is
\[
      \pi_j=\frac{\max(M_j-s+1,0)}{S_t}\le\frac{M_j}{S_t}\le 3\cdot 2^{-j}.
\]
Each boundary between consecutive blocks, including the cyclic boundary, is crossed by at most \(s-1\) windows.
The probability of crossing at least one boundary is at most \(2t(s-1)/\Lambda_t\), including when a single window meets several short blocks.
On this event \(|B(z)|\le s\).
It follows that
\[
          \mathbb E|B(z)|^p
          \le \sum_{j=1}^t 3\cdot2^{-j}|D_s(z^{b_j})|^p
                         +\frac{2t(s-1)s^p}{\Lambda_t}.              \tag{11}
\]

Fix any \(0<p<\infty\) and choose \(0<q<\min(1,p)\).
Raising (11) to \(q/p<1\), using subadditivity for nonnegative summands and applying (8) under the measure preserving maps \(z\mapsto z^{b_j}\) yields
\[
 \int P_p^q\,d\nu
 \le I_q\sum_{j\ge1}(3\cdot2^{-j})^{q/p}
      +\left(\frac{2t^{p+2}}{\Lambda_t}\right)^{q/p}\le C_{p,q}.
\]
The series is geometric and \(\Lambda_t\ge 2^{t+1}\).
This argument includes \(p\le1\).
For the full blocks the two signs at index \(j\) together have probability \(M_j/S_t\).
The same bound follows using \(D_{M_j}\) in place of \(D_s\) and omitting the boundary term.
Each individual full block has measure zero and integral of the positive logarithm at most \(\log 2\).
There are \(2t=o(\Lambda_t)\) such blocks.

For the empirical mean, concavity of the \(q/p\)-th power gives \(\mathbb E P_{p,r}^q\le P_p^q\) pointwise.
Now \(\log^+ x\le x^q/q\) gives (4), for example with \(C_p=2C_{p,q}/q\) and \(q=\min(1,p)/2\).
In particular no uniformity as \(p\to\infty\) is asserted.

<a id="maximum"></a>
## Lower bound from the first pairs of blocks

Fix \(H\ge0,\ 0<\eta<1\) and set \(A=\exp(2(H+2))\).
Choose an integer \(J\ge48A\log 2\) and \(s_0=\lceil32A\rceil\).
For \(s\ge s_0\) the first \(J\) independent circle coordinates give, by (9),
\[
 \int g_{J,s}(Z)\,d\nu^t(Z)
      \ge \big(1-\exp(-J/(48A))\big)\log A\ge H+2
                     \qquad(t\ge J).
\]
For \(t\) sufficiently large take \(s_0\le s\le t\).
By (10) the corresponding one-variable integral exceeds \(H\).

Choose \(t_0\ge\max(J,s_0)\) large enough that \(2^{t-J}\ge 2t\) for all \(t\ge t_0\).
For \(1\le j\le J\), \(M_j-s+1\ge 2^{t-j-1}\), so \(\pi_j\ge2^{-j-2}\) since \(S_t\le2^{t+1}\).
For each of these indices we seek at least one draw contained in either of its two blocks.
By independence across draws and the union bound across indices the probability of missing any index is at most
\[
            \sum_{j=1}^J(1-\pi_j)^r\le J\exp(-r\,2^{-J-2}) .
\]
Choose \(r_0\) so that this is at most \(\eta\) for \(r\ge r_0\).
If all these indices occur, the maximum in (5) dominates the maximum defining the specialized \(g_{J,s}\) at every angle.
This proves (5) for the cyclic law.
For the full blocks, enlarge \(t_0\) so that \(M_J\ge32 A\) for every \(t\ge t_0\).
The same use of (9) and (10) with \(g_{J,*}\) gives a specialized integral above \(H\).
The probability \(M_j/S_t\) of each index \(j\le J\) is at least \(2^{-j-2}\), so the same sampling bound applies.

<a id="limits"></a>
## Which estimates the example tests

For each fixed \(p>0\), Markov's inequality and (4) bound the empirical logarithmic power mean by \(C_p/\eta\) with probability at least \(1-\eta\).
In the range of (5) this bound and a sampled logarithmic maximum above \(H\) hold on the same draws with probability at least \(1-2\eta\).
Thus the fixed power mean estimates permit arbitrarily large sampled joint heights even for minimum length and the exact mean (3).

The separate sampling theorem [C943 v1, (5)](Yin_C_G0943_v1.md#statement) for the question in [S35](../strategies/Yin_S_G0035.md#sampling) applies to \(F_t\) since (2) gives \(\ell(DF_t)\ge\Lambda_t\) for every finite product \(D\) of binomials \(1-z^n\) with \(n\ge1\).
It gives, for each fixed \(H\), a sample size and a lower threshold for \(s\) independent of \(t\), with exceedance probability at least \(1/2\) for every finitely supported law of length at most \(s\) and mean \(sF_t/\Lambda_t\) up to \(s=\Lambda_t\).
The proof of (5) here uses the specified cyclic law for \(s_0\le s\le t\).
The calculation for individual full blocks concerns a separate distribution.
The two direct calculations make no assertion about the maximum for an arbitrary law with the mean in (3).

The [original test on shrinking strict records](Yin_C_G0933_v35.md#records) requires the small positive total measure of a whole cyclotomic completion.
Our whole measures tend to infinity, and the inputs cannot be strict records for large \(t\) since the constant polynomial \(2\) gives a ceiling of \(\log 2\) for the minimum up to any degree.
The example gives no estimate for the best law on shrinking records and no sequence of positive whole measures tending to zero.

## Assessment history

### Decision cyclic-sampling-example

| Field | Value |
| --- | --- |
| date | 2026-12-27T18:56 |
| status | proved |
| reason | I accept (1) through (5) after R2360. AAS25 suffices for the minimum length and ND26 supplies only the indicated additional irreducibility claim. I clarify the background comparison raised in R2360 by identifying the separate theorem C943 v1, (5) for arbitrary admissible laws. The direct estimates here concern the specified cyclic law and the separate full-block distribution. The whole measures diverge. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C943 v2](#statement) | Minimum lengths and sampled maxima of special geometric sums, with a separate irreducibility input. |
| argument | [Length](#length) | The lower bound before specialization. |
| argument | [All variables](#powers) | Irreducibility after adjoining roots of all variables. |
| argument | [Projection](#lattice) | Cosets in the enlarged exponent lattice. |
| argument | [Common zeros](#transfer) | Transferring the minimum to every nontorsion root. |
| argument | [Torsion](#torsion) | Avoidance of all roots of unity. |
| argument | [Irreducibility](#factorization) | The additional conclusion from the fixed factorization theorem. |
| argument | [Total measure](#measures) | The asymptotic on the high dimensional torus. |
| argument | [Selection](#choice) | One specialization for each member. |
| argument | [Power means](#windows) | The cyclic law and the full-block calculation. |
| argument | [Maximum](#maximum) | Simultaneous coverage of the first pairs of blocks. |
| argument | [Scope](#limits) | Different sampling statements and exclusion from the shrinking regime. |
| dependency | [AAS25](../audits/literature/AAS25/Yin_U001.md#number-field) | The fixed common-zero statement. |
| dependency | [AAS25](../audits/literature/AAS25/Yin_U001.md#scope) | Scope of the common-zero transfer. |
| dependency | [C345 v999](Yin_C_G0345_v999.md#cancellation) | Cancellation in a monomial specialization. |
| dependency | [C262 v2](Yin_C_G0262_v2.md#minimal-vanishing-order) | The torsion restriction at the chosen direction. |
| dependency | [C345 v1004](Yin_C_G0345_v1004.md#source) | The factorization theorem and its verification scope for the separate irreducibility conclusion. |
| dependency | [ND26 U005](../audits/literature/ND26/Yin_U005.md#nd26-u005-statement) | The precise assertion for a fixed equation. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The total measure convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen's formula. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | The strict record comparison. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Products and contents. |
| dependency | [Den09 U002](../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | The fixed specialization limit. |
| support | [C943 v1](Yin_C_G0943_v1.md#statement) | The separate result covering all the laws in its hypotheses. |
| review | [R2360](../audits/reviews/Yin_R_G2360_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-cyclic-sampling-example)
