---
author: Yin
---

# Roots of unity lost in a pencil from periodic power traces

<a id="origin"></a>
## How much of the grid survives common division?

On 30 December 2026 UTC I investigated this question as a strategy delegate for Sheng Yin and developed the argument under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [problem in S68](../strategies/Yin_S_G0068.md#mechanism) is to obtain from one strict record a third line of small measure after removing common factors.
Taking a binomial in the [congruence of C345 v999](Yin_C_G0345_v999.md#congruence) gives a grid of roots of unity on which to estimate a derivative.
I use [the Gaussian integer pencil of C992 v1](Yin_C_G0992_v1.md#statement) and [the grid of C992 v2](Yin_C_G0992_v2.md#statement) for context and notation.
We ask how many points the common divisor can erase.
The [calculation below](#pencil) derives the identities used here directly.

At suitable splitting primes, adding two partial traces with periods much shorter than their least common multiple can remove almost the entire grid.
At the modulus \(5^d\), a lower bound for the exponent of five in the period forces a complete rotated grid to survive.

<a id="statement"></a>
## Cancellation at split primes and the grid for the modulus \(5^d\)

Use natural logarithms and [total logarithmic Mahler measure, Den09, preprint v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) in the root convention
\[
 m\left(c\prod_j(X-\gamma_j)\right)
  =\log|c|+\sum_j\log\max(1,|\gamma_j|),\qquad c\ne0,
\]
with multiplicities.
Let \(P\in\mathbb Z[X]\) be monic, irreducible and reciprocal of degree \(d=2g\ge2\), with \(P(0)=1\) and \(\mu=m(P)>0\).
Assume \([\mathbb Q(\alpha^j):\mathbb Q]=d\) for each root \(\alpha\) of \(P\) and every \(j\ge1\).
These hypotheses hold eventually on [shrinking strict records, C933 v35, (9)](Yin_C_G0933_v35.md#records), as checked in [R1890](../audits/reviews/Yin_R_G1890_v1.md#finding).
Such a record attains the least positive measure among nonzero integer polynomials of degree at most \(d\) and improves strictly on the minimum through degree \(d-1\).

Write \(t_j=\sum_{P(\alpha)=0}\alpha^j\) for \(j\in\mathbb Z\).
Let \(D>2d\) be an integer and \(T\) the least positive period of \(t_j\bmod D\).
Take any integers satisfying
\[
  r_{j+T}=r_j=r_{-j},\qquad r_0=d,\qquad
  r_j\equiv t_j\pmod D .
\]
For odd \(D\) the three nearest choices mean \(r_j\in c_D(t_j)+D\{-1,0,1\}\) on each nonzero orbit of \(j\mapsto-j\) modulo \(T\), including the singleton at \(T/2\) if \(T\) is even.
Here \(c_D\) takes the representative between \(-(D-1)/2\) and \((D-1)/2\).
Set
\[
 H=1-X^T,\qquad Y=-g(1+X^T)-\sum_{j=1}^{T-1}r_jX^j .
\]
Write \(\mu_k\) for the group of complex \(k\)-th roots of unity.
Call \(\xi\in\mu_T\) active when \(Y(\xi)\ne0\), and put
\[
  \mathcal A=\{\xi\in\mu_T:Y(\xi)\ne0\},\qquad
  t=T-|\mathcal A|=\deg\gcd(H,Y).
\]

**Completely splitting primes.**
Choose one \(x_i\) from each of the \(g\) inverse pairs of roots of \(P\).
Let \(R\) be the largest size of a subset of these representatives multiplicatively independent modulo roots of unity.
If \(R>\lceil g/2\rceil\), then for every \(\varepsilon>0\) there are arbitrarily large primes \(D=p\) at which \(P\) splits into distinct linear factors and the three nearest choices admit a lift with
\[
  t>(1-\varepsilon)T. \tag{1}
\]
Under the same rank condition, take any primes \(\ell_1<\ell_2\) above a threshold depending only on \(P\) with \(\ell_2\not\equiv1\pmod{\ell_1}\).
Then there are arbitrarily large splitting primes \(p>2d\) with \(\ell_1\ell_2\mid T\) and a lift satisfying
\[
 \max_j |r_j|<p,\qquad
 \mathcal A\subseteq\mu_{T/\ell_1}\cup\mu_{T/\ell_2},\qquad
 \frac tT\ge \left(1-\frac1{\ell_1}\right)\left(1-\frac1{\ell_2}\right).
 \tag{2}
\]
Here \(T\mu\ge d\log(p/2)\).
The rank condition holds eventually along every sequence of the stated inputs with \(\mu\to0^+\).

**The modulus \(D=5^d\).**
Write \(T=N5^a\) with \(5\nmid N\) and put \(s=\lceil\log_5 d\rceil\).
Then
\[
 \begin{aligned}
 d-1-\frac{2\log(2d)+12(2-1/d)\mu}{\log5}
  &\le a\le d-1+s,\\
 N&\le 2\exp(1/4)5^{d/2}.
 \end{aligned} \tag{3}
\]
For \(a\ge1\) every lift has a complete rotated grid \(\xi\mu_{5^{a-1}}\subseteq\mathcal A\) for some \(\xi\in\mu_T\).
For fixed \(M>0\), \(0<\mu\le M\) and sufficiently large \(d\) depending only on \(M\), its size satisfies
\[
  5^{a-1}\gg_M
  \max\left\{\frac{5^d}{d^2},\left(\frac Td\right)^{2/3}\right\}.
 \tag{4}
\]

Let \(\mathcal H\) be the set of orders of the distinct roots of \(P\bmod5\) in \(\overline{\mathbb F}_5\).
For \(h\in\mathcal H\) take the sum of the \(n\)-th powers of all original roots reducing to elements of order \(h\) at five, for every \(n\in\mathbb Z\).
The [corresponding trace component](#components) has least period \(h5^{a_h}\) modulo \(5^d\), where \(a=\max_h a_h\) and \(N=\operatorname{lcm}_{h\in\mathcal H} h\).
If \(a>s\), then for every \(h\) with \(a_h=a\) and every \(s<j\le a\), all primitive \(h5^j\)-th roots are active.
Consequently
\[
 \boxed{\displaystyle
 \frac tT\le 1-\left(1-5^{s-a}\right)
  \frac{\sum_{h\in\mathcal H,\ a_h=a}\varphi(h)}{N}.} \tag{5}
\]
In particular, along a sequence with \(d\to\infty\) and bounded \(\mu\), the condition
\[
  N-\sum_{h\in\mathcal H,\ a_h=a}\varphi(h)
  =O(N/\log T) \tag{6}
\]
implies \(t=O(T/\log T)\) uniformly over all lifts.
The conclusions for \(5^d\) allow arbitrary sizes of the representatives.

<a id="pencil"></a>
## The common divisor and the finite Fourier expansion

Inversion permutes the roots of \(P\), so \(t_{-j}=t_j\) and \(P(X)=\prod_\alpha(1-\alpha X)\).
Taking the formal logarithmic derivative gives \(-XP'/P=\sum_{j\ge1}t_jX^j\), an integral series since \(P(0)=1\).
Together with \(t_0=d\) this gives integral traces at all indices.
For the shift \(E\) defined by \((Eu)_j=u_{j+1}\) we have \(P(E)t_\bullet=0\) by summing \(\alpha^jP(\alpha)=0\).
The shift on blocks of \(d\) successive terms modulo \(D\) is invertible since the two end coefficients of \(P\) are one.
Finiteness gives the period, and symmetry gives the required representatives.

Put \(\partial=X\,d/dX\), \(W=\partial P-gP\), \(L=(HW-PY)/D\), \(A=PH\) and \(B_\pm=A\pm iL\).
Since \(r_0=2g\), we have
\[
  Y=gH-\sum_{j=0}^{T-1}r_jX^j,\qquad
  \frac YH=-g-\sum_{j\ge1}r_j X^j,\qquad
  \frac LA=\frac{W/P-Y/H}{D}
  =\sum_{j\ge1}\frac{r_j-t_j}{D}X^j .
\]
Thus \(L\) is integral by multiplication by \(A\).
No root of \(P\) is torsion by irreducibility and \(\mu>0\).
At roots of \(P\) and \(H\), respectively,
\[
  DL(\alpha)=H(\alpha)\alpha P'(\alpha)\ne0,\qquad
  DL(\xi)=-P(\xi)Y(\xi),\qquad P(\xi)\ne0 .
\]
Since \(A\) has simple roots and \(B_\pm-A=\pm iL\), the greatest common divisor \(G\) of \(A,B_+,B_-\) over \(\mathbb C\), normalized by \(G(0)=1\), satisfies
\[
  G=\gcd(A,L)=\gcd(H,Y)
\]
with this normalization throughout.
The degree equals the number \(t\) of inactive points.

As in the [periodic correction argument of C147 v190](Yin_C_G0147_v190.md#atomic), use finite Fourier inversion.
For \(\xi\in\mu_T\) put \(a_\xi=T^{-1}\sum_{j=0}^{T-1}r_j\xi^j\).
Then \(Y(\xi)=-Ta_\xi\), and summing the geometric series over \(\mu_T\) gives
\[
  r_j=\sum_{\xi\in\mathcal A}a_\xi\xi^{-j}.
 \tag{7}
\]
Rationality of \(Y\) and [Mil22, Theorem 5.10, pp. 83–84](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) make \(\mathcal A\) a union of complete sets of primitive roots of given orders.
We use cyclotomic irreducibility over \(\mathbb Q\) at the scope of the inspected first proof in the Kea Books edition.
In particular \(\mathcal A\) is closed under inversion.
Thus \(G\) is a product of cyclotomic polynomials up to sign, and \(C(X)=\prod_{\xi\in\mathcal A}(X-\xi)\) is a product of distinct monic integral cyclotomic polynomials dividing \(X^T-1\).
Since \(E\) acts by \(\xi^{-1}\) on \(j\mapsto\xi^{-j}\), (7) and the trace congruences give
\[
  C(E)r_\bullet=0,\qquad
  C(E)t_\bullet\equiv0\pmod D . \tag{8}
\]

<a id="rank"></a>
## Why the conjugates have enough independent representatives

Distinct roots of \(P\) have nontorsion quotient.
Indeed a torsion quotient would give two equal conjugate images of some \(\alpha^j\), contradicting its degree \(d\).
Thus each [class product of C345 v264](Yin_C_G0345_v264.md#labels) consists of one root, and the labels identifying roots with torsion quotient or product are exactly the inverse pairs.
There are \(g=d/2\) of them since neither \(1\) nor \(-1\) is a root.

Along \(\mu\to0^+\) one has \(d\to\infty\), since a bounded measure in bounded degree bounds the integer coefficients by expansion of the root product and leaves only finitely many possibilities.
Use [C345 v270](Yin_C_G0345_v270.md#statement) with measure ceiling one and compressed degree \(d\).
Its [rank conclusion](Yin_C_G0345_v270.md#rank), covered by [R562 v270](../audits/reviews/Yin_R_G0562_v270.md#finding), gives \(R\ge g-u\), where the number of blocks satisfies \(u\ll(\log(3d))^{212}\).
The representatives generate the same group as the full set of roots, since the remaining roots are their inverses.
This proves \(R>\lceil g/2\rceil\) eventually.

<a id="radicals"></a>
## Two prescribed automorphisms in one splitting field

Fix \(P\) with \(R>\lceil g/2\rceil\), let \(K\) be its splitting field over \(\mathbb Q\), and partition \(\{1,\ldots,g\}\) into sets \(I_1,I_2\) of sizes \(\lfloor g/2\rfloor,\lceil g/2\rceil\).
We will arrange for the partial trace on \(I_i\) to have period dividing \(T/\ell_i\).
To achieve this, we prescribe an order containing the full \(\ell_i\)-part of \(p-1\) on the other set and exclude that full part on \(I_i\).

Choose \(R\) representatives \(y_1,\ldots,y_R\) independent modulo torsion.
For all sufficiently large primes \(q\) their classes are linearly independent in \(K^\times/(K^\times)^q\) over \(\mathbb F_q\).
Indeed a dependence gives
\[
  z^q=\prod_{j=1}^R y_j^{e_j},\qquad z\in K^\times,
  \qquad 0\le e_j<q,\quad (e_j)_j\ne0 .
\]
The right side is a unit, so \(z\) and its inverse are algebraic integers.
For every embedding \(\sigma\) we have
\[
  |\sigma z|\le\prod_{j=1}^R\max(1,|\sigma y_j|).
\]
There are only finitely many possible \(z\), since bounded degree and bounded conjugates bound the coefficients of their monic integral minimal polynomials.
If the same \(z\) occurred for two distinct primes \(q,q'\), raising the two identities to powers \(q',q\) would give \(q'e_j=qe'_j\) for each \(j\) by independence.
This would force every \(e_j=0\).

Take \(\ell_1,\ell_2\) above this threshold, with \(2<\ell_1<\ell_2\) and \(\ell_2\not\equiv1\bmod\ell_1\).
Such choices exist with \(\ell_1\) arbitrarily large, since every prime divisor of \(\ell_1!-1\) exceeds \(\ell_1\) and at least one is different from one modulo \(\ell_1\).
Put \(K_0=K(\mu_{\ell_1\ell_2})\).
The action on the roots of unity embeds \(\operatorname{Gal}(K_0/K)\) into \((\mathbb Z/\ell_1\ell_2\mathbb Z)^\times\).
Thus \([K_0:K]\mid(\ell_1-1)(\ell_2-1)\) and \(\gcd([K_0:K],\ell_1\ell_2)=1\).
For \(q\in\{\ell_1,\ell_2\}\) the independence persists over \(K_0\).
If \(b\in K^\times\) becomes a \(q\)-th power in \(K_0\), taking norms gives \(b^{[K_0:K]}\in(K^\times)^q\), and Bézout's identity gives \(b\in(K^\times)^q\).

For each \(i=1,2\), set \(q=\ell_i\), choose \(\rho_{ij}^q=x_j\) for \(1\le j\le g\), and put \(K_i=K_0(\rho_{ij}:1\le j\le g)\).
The inverses of the representatives give the other roots, and \(K_0\) contains \(\mu_q\), so \(K_i\) contains all roots of \(P(X^q)\).
In fact \(K_i\) is the splitting field over \(\mathbb Q\) of
\[
  P(X)(X^{\ell_1\ell_2}-1)P(X^q).
\]
Thus \(K_0,K_1,K_2\) and their compositum \(\Omega=K_1K_2\) are Galois over \(\mathbb Q\).
We use the group order and fixed field in [Mil22, Proposition 3.2 and Theorem 3.10, pp. 42, 44–45](../audits/literature/Mil22/readme.md#finite-splitting-field) for these splitting fields over \(\mathbb Q\) and the indicated intermediate fields.
The hypotheses of these statements hold because removing repetitions gives separable defining polynomials in characteristic zero.

Fix a primitive \(q\)-th root \(\zeta_q\).
The map given by
\[
 \operatorname{Gal}(K_i/K_0)\longrightarrow\mathbb F_q^g,\qquad
 \sigma(\rho_{ij})=\zeta_q^{c_j(\sigma)}\rho_{ij},\qquad
 \sigma\longmapsto (c_j(\sigma))_{j=1}^g
\]
is an injective homomorphism since \(\sigma\) fixes \(\zeta_q\) and the displayed radicals generate \(K_i\) over \(K_0\).
Its image is an \(\mathbb F_q\)-vector subspace since \(q\) is prime.
The projection to the coordinates of the \(y_j\) is surjective.
Otherwise a nonzero linear functional vanishing on that projection would give a product of the corresponding radicals, with exponents between zero and \(q-1\) and at least one exponent positive, fixed by the whole group.
It would lie in \(K_0\), contradicting independence there after taking its \(q\)-th power.

This is the character calculation used in [C345 v768](Yin_C_G0345_v768.md#fields) with the actual units in place of rational primes.
For attribution, the Kummer pairing appears in [Mil22, Remark 5.32, pp. 97–98](../literature/pdf/Mil22.pdf#page=107), and the general degree formula for an independent tuple over a number field appears in [PST21, Theorem 1.1, pp. 1–2](../audits/literature/PST21/readme.md#edition).
I checked the pairing and the degree statement in the retained editions, including the choice of a positive level on p. 5 of PST21.
The calculation here proves the needed projection directly.

Since the image has dimension at least \(R>|I_i|\), it contains a nonzero vector vanishing on all coordinates of \(I_i\).
Choose \(\sigma_i\in\operatorname{Gal}(K_i/K_0)\) realizing it.
The two relative degrees are powers of the distinct primes \(\ell_1,\ell_2\).
Their product divides \([\Omega:K_0]\) by the tower law and is an upper bound because products of basis elements span the compositum.
Restriction therefore identifies \(\operatorname{Gal}(\Omega/K_0)\) with the full product of the two groups, by injectivity and equality of orders.
In particular the pair \((\sigma_1,\sigma_2)\) defines one element \(\sigma\in\operatorname{Gal}(\Omega/\mathbb Q)\) fixing \(K_0\).

<a id="split"></a>
## Reduction at the same prime for both partial traces

Apply the classical Chebotarev density theorem in the counting form of [KW22, arXiv v2, §1, first display on p. 1](../audits/literature/KW22/Yin_U001.md#kw22-u001) to the conjugacy class of \(\sigma\) in \(\operatorname{Gal}(\Omega/\mathbb Q)\).
We use the checked statement for this fixed finite Galois extension, with no new inspection of its analytic proof.
The density among rational primes is \(|[\sigma]|/[\Omega:\mathbb Q]>0\), where \([\sigma]\) denotes the conjugacy class.
We use arithmetic Frobenius, and inverting a class preserves its size.
Take arbitrarily large unramified primes \(p>2d\) in that class with \(p\nmid\ell_1\ell_2\operatorname{disc}P\).
Choose a prime of \(\Omega\) over \(p\) with arithmetic Frobenius exactly \(\sigma\), since conjugating the prime conjugates Frobenius by the same element.
All reductions below use this one prime, so \(\overline{\sigma z}=\bar z^p\) for integral \(z\).

All roots of \(P\) and all \(\ell_1\ell_2\)-th roots of unity reduce into \(\mathbb F_p\) since \(\sigma\) fixes \(K_0\).
Each set has distinct reductions by the exclusions on \(p\), so \(\ell_1\ell_2\mid p-1\).
For \(q=\ell_i\) the radicals are units, and we get
\[
  \bar x_j^{(p-1)/q}
  =\bar\rho_{ij}^{\,p-1}
  =\bar\zeta_q^{\,c_j(\sigma_i)} . \tag{9}
\]
For \(j\in I_i\) this equals one, and for some \(j\notin I_i\) it has order \(q\).
Thus every \(\bar x_j\) for \(j\in I_i\) has order dividing \((p-1)/q\).
For the indicated \(j\notin I_i\) the order divides \(p-1\) and fails to divide \((p-1)/q\), so it contains the full \(q\)-part of \(p-1\).

The period \(T\) is the least common multiple of the orders of the \(\bar x_j\).
Indeed the inverse roots give the same orders.
For any period \(u\), the equations
\[
  \sum_\alpha \bar\alpha^k(\bar\alpha^u-1)=0,
  \qquad 0\le k<d,
\]
have invertible Vandermonde matrix over \(\mathbb F_p\).
Hence all \(\bar\alpha^u=1\), and the converse follows termwise.
By (9) we have \(\ell_1\ell_2\mid T\), and each \(\bar x_j\) for \(j\in I_i\) has order dividing \(\gcd(T,(p-1)/\ell_i)=T/\ell_i\).
Also \(P\) divides \(X^T-1\) modulo \(p\) by distinctness.
Monic division over \(\mathbb Z\) gives \(\alpha^T-1\in p\mathbb Z[\alpha]\).
The norm of this nonzero algebraic integer from \(\mathbb Q(\alpha)\) gives \(p^d\le\prod_\alpha|\alpha^T-1|\le2^d\exp(T\mu)\), using \(|\alpha^T-1|\le 2\max(1,|\alpha|)^T\).

Put \(u_{i,k}=\sum_{j\in I_i}(\bar x_j^k+\bar x_j^{-k})\) and take
\[
  r_k=c_p(u_{1,k})+c_p(u_{2,k}).
\]
The \(i\)-th summand is even in \(k\) and has period \(T/\ell_i\).
Their sum lifts \(t_k\), with \(r_0=d\) since \(2|I_i|\le d<p/2\).
The bound \(|r_k|\le p-1\) implies \(|r_k-c_p(t_k)|<2p\), so only the three permitted choices occur.
For \(\xi\in\mu_T\) the sum of the \(i\)-th term against \(\xi^k\) over a full period \(T\) contains the factor \(\sum_{j=0}^{\ell_i-1}\xi^{jT/\ell_i}\), which vanishes unless \(\xi^{T/\ell_i}=1\).
The two possible grids intersect in \(\mu_{T/(\ell_1\ell_2)}\).
Counting their union proves (2).
Choosing \(\ell_1,\ell_2\) with \(1/\ell_1+1/\ell_2<\varepsilon\) before choosing \(p\) gives (1).

<a id="components"></a>
## Periods of the trace components at five

Take \(D=5^d\) and fix an embedding of the splitting field of \(P(X)(X^T-1)\) into \(\overline{\mathbb Q}_5\).
Use the same notation for the images of roots and normalize the additive valuation by \(v(5)=1\) and \(v(0)=+\infty\).
All roots of \(P\) are units, and bars in this part denote reduction at five.
We detail the [primary decomposition of C147 v195](Yin_C_G0147_v195.md#local) for the ordinary traces at precision \(d\), including the repeated roots covered by [R1469](../audits/reviews/Yin_R_G1469_v1.md#finding).

For each \(h\in\mathcal H\) group the factors of \(\bar P\) over \(\overline{\mathbb F}_5\) with root order \(h\) into a monic polynomial \(f_h\), keeping full multiplicities.
Frobenius permutes these roots with their multiplicities, so \(f_h\in\mathbb F_5[X]\).
We use \(z\mapsto z^5\) over the prime field at the statement scope of [Hun74, Chapter V, §5, Lemma 5.5 and Proposition 5.10, pp. 279–281](../audits/literature/Hun74/Yin_U006.md#hun74-u006).
The \(f_h\) are pairwise coprime.
They lift to monic factors \(P_{[h]}\in\mathbb Z_5[X]\) with product \(P\).
Given monic lifts \(F_h\) with \(\prod_h F_h\equiv P\bmod5^n\) for \(n\ge1\), write
\[
  \frac{P-\prod_h F_h}{5^n}\equiv
  \sum_h b_h\prod_{k\ne h} f_k\pmod5,\qquad
  \deg b_h<\deg f_h .
\]
Reducing modulo each \(f_h\) determines \(b_h\), and equality follows from the degree bound \(<d\) on both sides.
Adding \(5^n\) times a lift of \(b_h\) of the same degree bound to \(F_h\) corrects the product modulo \(5^{n+1}\).
Iteration and completeness give the factorization.
The same proof lifts any coprime monic factorization modulo five.

Let \(U_h\) be the module of bilateral \(\mathbb Z_5\)-valued sequences killed by \(P_{[h]}(E)\).
Coordinates \(0,\ldots,d_h-1\), with \(d_h=\deg P_{[h]}\), identify it with \(\mathbb Z_5^{d_h}\) since the constant term is a unit.
Let \(t^{(h)}_j=\sum_{P_{[h]}(\alpha)=0}\alpha^j\).
These are precisely the contributions from residue roots of order \(h\) since all other factors reduce to units there.
The sequence belongs to \(U_h\) by the power recurrence, the formal logarithmic derivative of \(X^{d_h}P_{[h]}(1/X)\) for positive indices and the invertible recurrence for negative indices.
In particular \(t^{(h)}_0=d_h\) is nonzero modulo \(5^d\).
If \(B\in\mathbb Z_5[X]\) has reduction coprime to \(f_h\), multiplication by \(B\) on \(\mathbb Z_5[X]/(P_{[h]})\) has unit determinant by reduction modulo five.
Hence \(B(E)\) is invertible on \(U_h\) with polynomial inverse.
Multiply \(\prod_{k\ne h}P_{[k]}(E)\) by its polynomial inverse on \(U_h\).
The resulting polynomial in \(E\) acts identically on \(U_h\) and as zero on each \(U_k\) for \(k\ne h\).
Applying it to any annihilating congruence of \(t_\bullet=\sum_h t^{(h)}\) gives the same congruence on the component \(t^{(h)}\).
Divisibility by \(5^d\) in \(U_h\) is coordinatewise by the block description.

Any period \(u\) of \(t^{(h)}\) modulo \(5^d\) is a multiple of \(h\), since otherwise \(X^u-1\) is coprime to \(f_h\) modulo five.
On \(U_h\) one has \(E^{h5^s}\equiv I\bmod5\) because
\[
  f_h\mid (X^h-1)^{5^s}=X^{h5^s}-1
  \quad\text{over }\mathbb F_5
\]
by \(5\nmid h\) and \(5^s\ge d\).
For \(n\ge1\) the binomial theorem gives \((I+5^nV)^5\equiv I\bmod5^{n+1}\) for every integral matrix \(V\).
Thus \(h5^{s+d-1}\) is a period of this component.
Since the least period divides every period, it has the form \(h5^{a_h}\), with \(0\le a_h\le s+d-1\).
By the projections the least period of the sum is exactly the least common multiple of these periods.
This proves the formulas for \(N,a\) and the upper bound on \(a\) in (3).

<a id="orders"></a>
## Bounding the part of the period prime to five

Consider the Frobenius orbits of distinct residue roots, grouped under inversion by reciprocity.
The roots \(1,-1\), when present, contribute at most a factor two to \(N\).
A pair of different inverse orbits of length \(b\) uses \(2b\) roots with orders dividing \(5^b-1\).
On a single orbit preserved by inversion and disjoint from \(1,-1\), inversion commutes with the Frobenius cycle.
Its action on one point determines the same cyclic shift on the whole orbit, and this shift has order two.
Thus the orbit has even length \(2b\), and inversion acts by \(z\mapsto z^{5^b}\), giving orders dividing \(5^b+1\).

Let \(\mathcal B_-\) and \(\mathcal B_+\) list the distinct positive values of \(b\) for pairs and single orbits respectively.
Each entry uses at least \(2b\) roots, so \(\sum_{b\in\mathcal B_-}b+\sum_{b\in\mathcal B_+}b\le d/2\).
All orders for a given sign and \(b\) divide the same integer \(5^b\pm1\).
It follows that
\[
 N\le 2\prod_{b\in\mathcal B_-}(5^b-1)\prod_{b\in\mathcal B_+}(5^b+1)
 \le 2\cdot 5^{d/2}\exp\left(\sum_{b\ge1}5^{-b}\right)
 =2\exp(1/4)5^{d/2}.
\]

<a id="contact"></a>
## Distance to a closest root of unity

For any root \(x\) of \(P\), the period implies
\[
  v(P'(x))+v(x^T-1)\ge d . \tag{10}
\]
Indeed \(\sum_\alpha\alpha^j(\alpha^T-1)=t_{j+T}-t_j\) is in \(5^d\mathbb Z\) for \(0\le j<d\).
Take the linear combination with coefficients of \(P(X)/(X-x)\), which are integral at five.
Only the term at \(x\) survives and evaluation of the quotient there gives \(P'(x)\).
This is the [derivative calculation of C904 v303, (6)](Yin_C_G0904_v303.md#support) for \(X^T-1\).

Choose \(\omega\in\mu_T\) maximizing \(\delta=v(x-\omega)\).
For \(\eta\in\mu_T\) different from \(\omega\), we have \(v(\omega-\eta)\ge\min(\delta,v(x-\eta))=v(x-\eta)\).
The derivative of \(X^T-1\) at \(\omega\) has valuation \(a\), so
\[
 v(x^T-1)\le \delta+\sum_{\eta\ne\omega,\ \eta\in\mu_T}v(\omega-\eta)
  =\delta+a,\qquad v(P(\omega))\ge\delta. \tag{11}
\]
The second inequality uses the factor \(X-x\) in \(P\) and the integrality of all other factors at \(\omega\).

For any \(B\in\mathbb Z_5[X]\) and integral \(y,z\), the difference \(B(y)-B(z)\) is divisible by \(y-z\).
We will transfer the lower bound in (11) to another evaluation of \(P\).
For \(\tau\) of order \(u\) prime to five, let \(f\) be the minimal polynomial of \(\bar\tau\) over \(\mathbb F_5\).
Since \(X^u-1\) is separable modulo five, [coprime factor lifting](#components) gives a monic factor lifting \(f\).
It vanishes at both \(\tau\) and \(\tau^5\) since their residues are roots of \(f\) and the complementary factor reduces to a nonzero value there.
Reduce any polynomial over \(\mathbb Z_5\) modulo that lift.
If the remainder is nonzero, divide it by the largest common power of five in its coefficients.
Its reduction is then nonzero of degree \(<\deg f\) and vanishes at neither residue.
Consequently every nonzero element of \(\mathbb Z_5[\tau]\) has integer valuation.
For every \(B\in\mathbb Z_5[X]\) this also gives \(v(B(\tau))=v(B(\tau^5))\), including a zero remainder.

If \(5\nmid\operatorname{ord}(\omega)\), apply this equality to \(P\) and \(\tau=\omega\).
Since \(v(x^5-\omega^5)\ge\delta\), (11) gives
\[
  v(P(x^5))\ge\delta . \tag{12}
\]
Otherwise write \(\omega=\tau\theta\) with \(\tau\) of order prime to five and \(\theta\) primitive of order \(5^j\), \(j\ge1\).
Every primitive \(5^j\)-th root \(\theta'\) satisfies \(v(\theta'-1)=1/\varphi(5^j)\).
Indeed all such roots reduce to one, and replacing \(\theta\) by a power with exponent prime to five changes \(\theta-1\) by a unit factor by the geometric sum.
The product of \(1-\theta'\) over these roots is \(\Phi_{5^j}(1)=5\).

Divide \(P(\tau(1+Z))\) by the monic polynomial \(\Phi_{5^j}(1+Z)\).
The remainder has coefficients in \(\mathbb Z_5[\tau]\), degree less than \(\varphi(5^j)\), and is nonzero since \(P(\omega)\ne0\).
At \(Z=\theta'-1\) the nonzero term of degree \(k\) has valuation \(v(c_k)+k/\varphi(5^j)\) for its coefficient \(c_k\).
These valuations have distinct fractional parts, so the unique smallest gives \(v(P(\tau\theta'))=v(P(\omega))\) for every primitive \(\theta'\).
In particular \(\xi=\theta^{5^{j-1}}\) is a nontrivial fifth root and \(\theta\xi\) is still primitive of order \(5^j\), including when \(j=1\).
It follows from (11) and \(v(\xi x-\xi\omega)=\delta\) that
\[
  v(P(\xi x))\ge\delta . \tag{13}
\]

<a id="depth"></a>
## The discriminant of the two powered polynomials

Put \(P_5(X)=\prod_\alpha(X-\alpha^5)\).
The \(d\) images of \(x^5\) are distinct by the degree assumption, so \(P_5\) is its monic integral minimal polynomial.
It has measure \(5\mu\) by the root formula, so it is distinct from \(P\).
In particular \(F=PP_5\) is squarefree.
The integral difference quotients \((x^5-y^5)/(x-y)\) for the other roots \(y\) give \(v(P_5'(x^5))\ge v(P'(x))\).
In case (12) we obtain from (10) and (11)
\[
  d-a\le v(P_5'(x^5))+v(P(x^5)).
\]
For case (13) use the factorization
\[
 \prod_{\eta^5=1}P(\eta X)=P_5(X^5),\qquad
 P'(x)\prod_{\eta^5=1,\ \eta\ne1}P(\eta x)=5x^4P_5'(x^5).
\]
The first identity follows by multiplying the linear factors for each \(\alpha\), since the product of the fifth roots of unity is one.
The second follows by differentiation at \(x\), where \(P(x)=0\).
Since \(v(x)=0\), (13) and nonnegativity of the other valuations give \(d-a\le v(P'(x))+\delta\le 1+v(P_5'(x^5))\).

Since \(F'(x^5)=P(x^5)P_5'(x^5)\), both cases give \(d-a-1\le v(F'(x^5))\).
These \(x^5\) are distinct roots of \(F\), and the valuations at its other roots are nonnegative.
The product of all derivative values is the discriminant up to sign, giving
\[
 d(d-a-1)\log5\le v(\operatorname{disc}F)\log5
 \le \log|\operatorname{disc}F|
 \le 2d\log(2d)+12(2d-1)\mu . \tag{14}
\]
For the last inequality we use the [Vandermonde estimate of C904 v55, (4)](Yin_C_G0904_v55.md#index).
Each Vandermonde row at a complex root \(z\) has Euclidean norm at most \(\sqrt{2d}\max(1,|z|)^{2d-1}\).
The absolute determinant is at most the product of the row norms.
Squaring gives the bound on \(|\operatorname{disc}F|\) since \(m(F)=6\mu\).
This completes (3).

<a id="grid"></a>
## A complete translate and its size

If \(a\ge1\) and every active root had order dividing \(T/5\), (7) would give period \(T/5\) for the representatives and hence for the traces modulo \(5^d\).
This contradicts minimality, so for \(a\ge1\) some active \(\xi\) has order \(h5^a\) with \(h\mid N\).
Each point in \(\xi\mu_{5^{a-1}}\) has the same order, since multiplication changes the exponent of the primitive \(5^a\)-part by a multiple of five and leaves the part of order \(h\) unchanged.
The whole translate is active by cyclotomic irreducibility.

For \(\mu\le M\), (3) gives
\[
  5^a\ge \frac{5^d}{20d^2\exp(24M)},\qquad
  T\le 2\sqrt{20}\exp(1/4+12M)d(5^a)^{3/2}.
\]
Indeed the first inequality bounds \(5^{d/2}\) in the upper bound for \(N\).
This gives (4) and \(\log T\asymp_M d\) for sufficiently large \(d\).

<a id="levels"></a>
## Which primitive roots must be active?

Fix \(h\in\mathcal H\) with \(a_h=a>s\).
For \(5\nmid k\) the roots of \(\bar\Phi_k\) have order \(k\), since the cyclotomic factorization of \(X^k-1\) is separable modulo five and each proper divisor \(m\mid k\) gives \(X^m-1\) dividing the complementary factor.
For \(j\ge1\) the roots of \(\Phi_k(X^{5^j})\) have precisely the orders \(k5^i\), \(0\le i\le j\), since taking the \(5^j\)-th power must give order \(k\).
The roots are simple in characteristic zero, so division by \(\Phi_k(X^{5^{j-1}})\) gives \(\Phi_{k5^j}(X)\).
Reduction gives \(\bar\Phi_{k5^j}=\bar\Phi_k^{\varphi(5^j)}\).
Thus \(\Phi_{k5^j}(E)\) acts invertibly on \(U_h\) for \(5\nmid k\), \(k\ne h\) and \(j\ge0\).

For \(j>s\) put \(B=E^{h5^{j-1}}\) on \(U_h\).
By the [component calculation](#components), \(B=I+5V\) with \(V\) integral.
As in [C147 v195](Yin_C_G0147_v195.md#local),
\[
  \prod_{k\mid h}\Phi_{k5^j}(E)
  =I+B+B^2+B^3+B^4=5U,\qquad U\equiv I\bmod5 .
\]
Indeed the linear term in \(5V\) has coefficient ten and higher terms vanish modulo \(25\).
Removing the factors for \(k\ne h\) shows that \(\Phi_{h5^j}(E)\) is five times an automorphism commuting with \(E\).

Suppose that \(C\) in (8) omits \(\Phi_{h5^j}\) for some \(s<j\le a\).
Let \(S\) be the set of indices \(0\le j\le s\) for which \(C\) includes \(\Phi_{h5^j}\).
All orders in \(C\) divide \(T\), so the number \(e\) of included levels above \(s\) at \(h\) satisfies \(e\le a-s-1\).
On \(U_h\) we obtain
\[
 \begin{aligned}
 C(E)&=5^e V_1\prod_{j\in S}\Phi_{h5^j}(E),\\
 E^{h5^{a-1}}-I&=5^{a-s-1} V_2\prod_{j=0}^s\Phi_{h5^j}(E),
 \end{aligned}
\]
where \(V_1,V_2\) are automorphisms commuting with \(E\).
Indeed the second factorization uses all levels \(0,\ldots,a-1\) at \(h\), exactly \(a-s-1\) of them above \(s\).
The second operator equals \(C(E)\) multiplied on the left by
\[
  5^{a-s-1-e} V_2 V_1^{-1}
  \prod_{0\le j\le s,\ j\notin S}\Phi_{h5^j}(E),
\]
an integral endomorphism even when \(a=s+1\).
By (8) and the projections, \(C(E)t^{(h)}\equiv0\bmod5^d\), so \((E^{h5^{a-1}}-I)t^{(h)}\equiv0\bmod5^d\).
This contradicts the least period \(h5^a\).

For each such \(h\) we have counted \(\varphi(h)\sum_{j=s+1}^a\varphi(5^j)=\varphi(h)(5^a-5^s)\) active points.
Distinct \(h\) give disjoint sets, proving (5).
Since \(5^s<5d\), (3) gives \(5^{s-a}=O_M(d^3/5^d)=o(1/\log T)\).
Finally \(\sum_{h\in\mathcal H,\ a_h=a}\varphi(h)\le\sum_{k\mid N}\varphi(k)=N\) by counting the \(N\)-th roots of unity by order.
Substitution of (6) in (5) now gives the asserted uniform estimate.

<a id="limits"></a>
## The remaining derivative estimate

For \(\mathcal J=A\partial L-L\partial A\) we have \(\mathcal J(\xi)=TP(\xi)L(\xi)\) on \(\mu_T\) by differentiating \(H\).
At a root of \(P\), \(A\) has a simple zero and \(L\) is nonzero, so \(\mathcal J\ne0\).
Writing \(A=GA_0,\ L=GL_0\) gives
\[
 Q=\sum_{\xi\in\mu_T}\operatorname{ord}_\xi\mathcal J
   =2t+\sum_{\xi\in\mu_T}\operatorname{ord}_\xi
  (A_0\partial L_0-L_0\partial A_0)
\]
by the product rule.
The bound on \(t\) under (6) leaves the second sum uncontrolled.
We have no general proof of (6) on shrinking records.
For \(a\ge1\) the translate in (4) occupies just \(1/(5N)\) of the full grid.
By (1) the fraction \(t/T\) can approach one along a hypothetical shrinking sequence with suitably chosen splitting primes and representatives.
This construction gives no small upper bound on \(m(B_\pm/G)\).

## Assessment history

### Decision prime-selection-and-period-at-five

| Field | Value |
| --- | --- |
| date | 2026-12-30T08:23 |
| status | proved |
| reason | I adopt (1) through (5) and the stated implication of (6) after R2833. I checked the choice of one automorphism for both partial traces, distinct reduction of the original roots at the splitting primes, the primitive orders in the repeated reduction case at five and the derivative estimate at both kinds of closest root. The splitting primes can depend on the input. The rotated grid need not have positive limiting density. Neither estimate supplies a small third line. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C992 v4](#statement) | Loss at splitting primes, period bounds at five, a surviving translate and the contribution of the fastest trace components. |
| argument | [Trace period](#pencil) | Integral quotient and characterization by the active orders. |
| argument | [Multiplicative rank](#rank) | Inverse pairs and independent representatives on shrinking sequences. |
| argument | [Radical extensions](#radicals) | Prescribed simultaneous restrictions to the two extensions. |
| argument | [Splitting primes](#split) | Reduction, the least period and the choice of representatives. |
| argument | [Primary summands](#components) | Periods at five including repeated reduction. |
| argument | [Order bound](#orders) | Conjugate and inverse orbits for the prime to five part. |
| argument | [Nearest root](#contact) | Both valuation cases for a root of unity at five. |
| argument | [Discriminant](#depth) | Two powered polynomials and the lower bound for the exponent of five. |
| argument | [Surviving set](#grid) | Full primitive orbit and a complete translate. |
| argument | [Required orders](#levels) | High levels in each component and the sufficient condition for density. |
| argument | [Scope](#limits) | Remaining derivative multiplicities and the absence of an upper estimate. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record normalization and degrees of powers. |
| dependency | [C345 v264](Yin_C_G0345_v264.md#labels) | Inverse pairs and multiplicative labels. |
| dependency | [C345 v270](Yin_C_G0345_v270.md#statement) | Parameters for the rank estimate. |
| dependency | [C345 v270](Yin_C_G0345_v270.md#rank) | Rank for the chosen unit representatives. |
| dependency | [C147 v195](Yin_C_G0147_v195.md#local) | Primary decomposition of the trace recurrence. |
| dependency | [C904 v55](Yin_C_G0904_v55.md#index) | Vandermonde discriminant inequality. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Root convention. |
| dependency | [Mil22](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) | Conjugacy of primitive roots. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) | Order of Galois groups and their fixed fields. |
| dependency | [KW22](../audits/literature/KW22/Yin_U001.md#kw22-u001) | Classical Chebotarev statement with a fixed number field extension. |
| dependency | [Hun74 U006](../audits/literature/Hun74/Yin_U006.md#hun74-u006) | Frobenius over a prime field. |
| support | [C345 v999](Yin_C_G0345_v999.md#congruence) | Earlier trace congruence. |
| support | [C992 v1](Yin_C_G0992_v1.md#statement) | Pencil notation. |
| support | [C992 v2](Yin_C_G0992_v2.md#statement) | Grid orders and multiplicities. |
| support | [C147 v190](Yin_C_G0147_v190.md#atomic) | Finite Fourier method. |
| support | [C345 v768](Yin_C_G0345_v768.md#fields) | Character argument adapted to conjugate units. |
| support | [Mil22 pairing](../literature/pdf/Mil22.pdf#page=107) | Kummer pairing in Remark 5.32. |
| support | [PST21](../audits/literature/PST21/readme.md#edition) | General Kummer degree formula for context. |
| support | [C904 v303](Yin_C_G0904_v303.md#support) | Derivative argument for the period comparison. |
| support | [R1890](../audits/reviews/Yin_R_G1890_v1.md#finding) | Review of the record reduction. |
| support | [R562 v270](../audits/reviews/Yin_R_G0562_v270.md#finding) | Coverage of the rank estimate. |
| support | [R1469](../audits/reviews/Yin_R_G1469_v1.md#finding) | Review of repeated reductions. |
| review | [R2833](../audits/reviews/Yin_R_G2833_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-prime-selection-and-period-at-five)
