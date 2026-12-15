---
author: Yin
---

# The height of selection between two powers on rational trace labels

At a sufficiently large dyadic order relative to the degree, the rational trace labels [determine a monic polynomial under degree and measure bounds](Yin_C_G0933_v6.md#labels) from any fixed positive fraction of their weight.
Can one use different fractions to choose different powers while keeping the degree and the height small?
Suppose both parts have relative weights bounded away from zero and allow errors of negligible weight.
At the original degree the optimal height for selecting between two adjacent powers is asymptotic to the heavier of the two weights divided by the trace degree.
There is also a uniform bound on the number of small rational functions agreeing with prescribed values on three images of the labels.

This proof draft is a project deduction developed by a research delegate for Yin on 2026-12-15T07:23 UTC for [G0001](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) and its [joint contract](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher proposed using the redundancy of one order in Chinese remainder lattices or in a search for many small solutions in [S6](../strategies/Yin_S_G0006.md#route) and [S8](../strategies/Yin_S_G0008.md#signed-frobenius).
The delegate developed the selection problem, the sharp estimate, the list bound and the example below.
The [overlap bound in C933 v6](Yin_C_G0933_v6.md#overlap) treats a monic competitor.
Here the vanishing polynomials may be nonmonic and of growing measure.
Estimating the mixed term in the resultant separately gives the leading constant in the height cost.

<a id="statement"></a>
## Labels, presentations and the two conclusions

Let \(P\in\mathbb Z[z]\) be monic, irreducible and reciprocal of degree \(d=2g\ge2\), with a nontorsion root \(\alpha\) such that \([\mathbb Q(\alpha^e):\mathbb Q]=d\) for every positive integer \(e\).
Write \(\mu=m(P)\), where \(m\) is [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure), and suppose \(0<\mu\le1\).
All logarithms are natural.
Use the [full powers](Yin_C_G0911_v1.md#digits) and [integral trace coordinates](Yin_C_G0910_v16.md#rank)
\[
 \begin{aligned}
 F_e(z)&=\prod_{P(\beta)=0}(z-\beta^e)=z^g Q_e(z+z^{-1}),\\
 D_0(X)&=2,\qquad D_1(X)=X,\qquad D_{k+1}(X)=XD_k(X)-D_{k-1}(X).
 \end{aligned}
\]
Thus \(D_k(z+z^{-1})=z^k+z^{-k}\).
Each \(Q_e\) is monic integral of degree \(g\).

For a power of two \(N\ge4\), take the [rational labels of C933 v6](Yin_C_G0933_v6.md#labels)
\[
 \mathcal A=\{(p,t): p\ \text{prime},\ t\in\mathbb F_p,\quad
 \exists a\in\overline{\mathbb F}_p^\times,\quad
 t=a+a^{-1},\ \operatorname{ord}(a)=N,\ P(a)=0\}.
\]
The set is finite since every such prime divides the nonzero integer \(\operatorname{Res}(P,z^{N/2}+1)\).
Indeed \(p\) is odd and \(a^{N/2}=-1\), whereas \(P\) has no torsion root in characteristic zero.
Each pair is counted once, with weight \(\log p\).
Write \(w(S)\) for the sum of the weights in a set \(S\), and put
\[
 \mathcal A_e=\{(p,D_e(t)):(p,t)\in\mathcal A\},\qquad
 W_e=w(\mathcal A_e),\qquad W=W_1,\qquad L=W/g .
\]
Coincident images over the same \(p\) count once in \(\mathcal A_e\).
The two roots of \(Z^2-tZ+1\) are distinct inverses.
The [arithmetic Frobenius](../audits/literature/Hun74/Yin_U006.md#hun74-u006) either fixes both or exchanges them, giving \(p\equiv1\bmod N\) or \(p\equiv-1\bmod N\), respectively.
In the latter case the two roots have degree two and the trace still has degree one.

**Definition.**
For \(R\in\mathbb Z[X]\setminus\{0\}\) put \(R^*(z)=z^{\deg R}R(z+z^{-1})\) and \(m_{\rm tr}(R)=m(R^*)\).
For \(U,V\in\mathbb Z[X]\) not both zero set
\[
 H_{\rm tr}(U,V)=
 \int_{|z|=1}\log\max\{|U(z+z^{-1})|,|V(z+z^{-1})|\}\,d\nu(z),
\]
where \(\nu\) is probability arclength.
For trace degrees at most \(g\), multiply both substituted coordinates by \(z^g\) to obtain the polynomial pair with this [circle pair height](Yin_C_G0147_v199.md#height).
Both resulting polynomial degrees are at most \(d\).
We allow a zero coordinate, with the height then given by the other coordinate's measure.
The integrals are finite by [Jensen's formula including boundary zeros, Hay59, Part I, §1.2, (1.2), pp. 1–4](../audits/literature/Hay59/Yin_U001.md#hay59-u001), and \(H_{\rm tr}\ge m_{\rm tr}(R)\ge0\) for either nonzero coordinate \(R\).
The height refers to the given integral presentation, including its content.

Fix \(\kappa>0\) and \(C\ge4\).
Let \(d\to\infty\), take any such \(N\ge d^{1+\kappa}\), and allow the indices \(e\) below to vary with \(e\mu\le C\).
The asymptotic input is
\[
                2W\sim\varphi(N)\mu .                                  \tag{1}
\]
The [application to every shrinking sequence](#scale) uses (1) from the selected proof of C933 v6.
The [finite estimate on mergers](#powers) and [finite estimate on zeros](#zeros) do not require (1).

**Selection.**
Let \(j\ge2\) be dyadic with \(j\mu\le C\) and put \(h=j/2\).
Partition \(\mathcal A_e=S\sqcup T\) with \(w(S),w(T)\ge\eta W_e\) for fixed \(0<\eta\le1/2\).
Put \(w_*=\max(w(S),w(T))\).
An integral pair \(U,V\) of trace degrees at most \(g\) succeeds at a label \((p,x)\) if \(V(x)\ne0\bmod p\) and
\[
             U(x)/V(x)=
             \begin{cases}
               D_h(x)&\text{on } S,\\
               D_j(x)&\text{on } T
             \end{cases}
             \quad\text{in }\mathbb F_p .
\]
For every sequence of pairs failing on weight \(o(W_e)\),
\[
                 H_{\rm tr}(U,V)\ \ge\ (1-o(1))\,w_*/g .                \tag{2}
\]
For every such sequence of partitions there are pairs failing on weight \(o(W_e)\) with
\[
                 H_{\rm tr}(U,V)\ \le\ (1+o(1))\,w_*/g .                \tag{3}
\]
In particular (2) holds for exact selection.
The construction for (3) allows an exceptional set.
No hypothesis guarantees that a given label set has a partition of the specified weights.

**Lists of rational functions.**
Take any three distinct positive indices \(e_1,e_2,e_3\) with \(e_i\mu\le C\).
For each \(i\) prescribe a value in \(\mathbb P^1(\mathbb F_p)\) at each \((p,x)\in\mathcal A_{e_i}\).
The assignments may vary with the input.
Fix \(0<\theta\le1\) and take any nonnegative height bound \(B=o(L)\).
Count distinct elements of \(\mathbb P^1(\mathbb Q(X))\) admitting an integral presentation \([U:V]\) of trace degrees at most \(g\) and height at most \(B\) that agrees with the prescribed values on weight at least \(\theta W_{e_i}\) for each \(i\).
Agreement requires that the two reduced coordinates do not both vanish.
The same presentation must witness all three agreements, but their sets of labels may differ.
Eventually the number is at most
\[
                         \boxed{\lfloor\theta^{-3}\rfloor}.             \tag{4}
\]
This holds also when each assignment is indexed by the original \((p,t)\in\mathcal A\), tested at \(x=D_{e_i}(t)\), and weighted before merging, with threshold \(\theta W\).
In particular \(1,2,4\) are permissible indices and any fixed multiple of \(j\) is a permissible height bound.

<a id="powers"></a>
## Passing to distinct traces of a power

The roots of \(P\) form inverse pairs.
Choose \(\beta_i\) of modulus at least one in each pair, \(1\le i\le g\), so \(\sum_i\log|\beta_i|=\mu\).
The \(e\)-th powers of all \(d\) roots are distinct by the degree hypothesis.
Thus \(F_e\) is the minimal polynomial of \(\alpha^e\), is reciprocal with constant term one and has \(m(F_e)=e\mu\).
Reciprocity also gives \(F_e(z)=\prod_{P(\beta)=0}(1-\beta^e z)\).
The integral expansion of \(z^{-g}F_e(z)\) in \(1,D_1,\ldots,D_g\) gives the claimed \(Q_e\), with distinct roots
\[
        \xi_{e,i}=\beta_i^e+\beta_i^{-e}=D_e(\xi_{1,i}).
\]
Since \(\alpha^e\) has degree at most two over its trace field, its trace has degree at least \(g\).
Hence \(Q_e\) is irreducible.
Two indices with the same \(Q_e\) would give the same \(F_e\) and the same positive measure \(e\mu\), so the indices would be equal.
Also \(Q_1\) divides \(Q_e(D_e(X))\) over \(\mathbb Z\) by evaluation and monic division.
Consequently \(Q_e(x)=0\bmod p\) at every \((p,x)\in\mathcal A_e\).

For every \(e\ge1\),
\[
  0\le W-W_e\le\log|\det M_e|
            \le g\log(2\sqrt g)+(g-1)e\mu ,                            \tag{5}
\]
where \(M_e\) sends the coefficient column of \(R\) of degree below \(g\) to that of \(R(D_e(X))\bmod Q_1\) in the basis \(1,D_1,\ldots,D_{g-1}\).
This basis is integral and unitriangular in the monomial basis.
Write \(v(x)=(1,D_1(x),\ldots,D_{g-1}(x))\) and let \(V_e\) have rows \(v(\xi_{e,i})\).
The [Vandermonde quotient argument of C231 v1](Yin_C_G0231_v1.md#powered-order-index) here gives \(V_1 M_e=V_e\).
The [Vandermonde identity, Kra99, (2.1), p. 5](Yin_C_G0917_v80.md#determinant) gives \(|\det V_1|^2=|\operatorname{disc}Q_1|\ge1\) and \(\det V_e\ne0\).
Each row of \(V_e\) has Euclidean norm at most \(2\sqrt g\,|\beta_i|^{e(g-1)}\).
Multiplying the row bounds gives the last inequality of (5), as in the [determinant estimate of Mah64, Lemma 1, pp. 257–258](../literature/pdf/Mah64--reprint.pdf#page=2).

For a prime \(p\) let \(s_p\) and \(s_{e,p}\) count the original and the distinct image labels over \(p\).
The \(s_p\) rows \(v(t)\) are independent modulo \(p\), by their first \(s_p\) columns and \(s_p\le g\).
Their images \(v(t)M_e=v(D_e(t))\) span dimension \(s_{e,p}\) by the same reasoning.
Thus \(M_e\bmod p\) has corank at least \(s_p-s_{e,p}\).
An integral square matrix of corank at least \(l\) modulo \(p\) has determinant divisible by \(p^l\).
Indeed, lift a row change invertible modulo \(p\) that leaves at least \(l\) rows zero modulo \(p\), then factor \(p\) from each of these rows.
Summation proves the middle inequality of (5).

<a id="scale"></a>
## The weight compared with the height window

For the application of [C933 v6, (3)–(4)](Yin_C_G0933_v6.md#labels) take \(q=2\), \(b=1\), \(k=2\) in its notation.
Degree is preserved at \(k\) and \(kd/\varphi(N)=4d/N\to0\).
This gives (1) at the single chosen order, with no averaging over orders.
Here we use the [selected decision on v6](Yin_C_G0933_v6.md#decision-one-order-trace-reconstruction) at the scope of [R1817](../audits/reviews/Yin_R_G1817_v1.md#finding), including its reliance on [C933 v2](Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) and the [accepted external input there](Yin_C_G0933_v2.md#inputs).
Alternatively the deductions below hold conditionally with (1) supplied directly.

By [Voutier's Corollary 2, author edition p. 4](../audits/literature/Vou96/Yin_U001.md#height) at the nontorsion root of degree \(d\ge2\), \(\mu>2/\log^3(3d)\).
This uses the checked statement with \(\mu=d\,h_{\rm abs}(\alpha)\).
Consequently \(e,j=O_C(\log^3(3d))\), and
\[
 L\sim N\mu/(2d),\qquad
 \frac{L}{j+\log(2d)}\longrightarrow\infty,\qquad
 0\le W-W_e\ll_C g\log(2d)=o(W).                                       \tag{6}
\]
The middle limit follows from \(N/d\ge d^\kappa\) and the last estimate from (5).
The element \(a^e\) at an original label has order \(N/\gcd(N,e)\ge N/e>j+h\) eventually.
Hence \(D_j(x)\ne D_h(x)\) at every image label.
Equality would make the two powers of \(a^e\) equal or inverse, forcing its order to divide \(j-h\) or \(j+h\).

In particular every hypothetical sequence of [degree-preserving reciprocal minima with \(\mu\to0^+\)](Yin_C_G0911_v1.md#digits) has \(d\to\infty\), by the same height bound.
For the [pair in C917 v183](Yin_C_G0917_v183.md#pair) take the largest dyadic \(j\) with \(3j\mu/2\le M_0\) for fixed \(0<M_0<(\log2)/8\).
Then \(M_0/(3\mu)<j\le2M_0/(3\mu)\) eventually.
Selection at \(e=1\) uses the two traces of these powers directly.
One can also first pass to \(\mathcal A_{j/2}\) and use the exponents \(1,2\) there, accounting for the mergers by (5).

<a id="zeros"></a>
## The leading coefficient of the weight bound

Suppose \(e\mu\le C\) and \(N/\gcd(N,e)>2\).
Let \(R\in\mathbb Z[X]\setminus\{0\}\) have degree at most \(2g\) with \(Q_e\nmid R\).
Write \(w_e(R)\) for the weight in \(\mathcal A_e\) on which \(R\) vanishes, \(m_R=m_{\rm tr}(R)\) and \(\ell=\log(2d)\).
Then
\[
             \frac{w_e(R)}g
             \le m_R+O_C\!\left(\sqrt{\ell(\ell+m_R)}\right).          \tag{7}
\]
For \(m_R/\ell\to\infty\), the error is \(o(m_R)\).

Let \(c>0\) be the content of \(R^*\).
Take \(B_0\) to be the product of the distinct primitive irreducible factors of \(R^*/c\) with positive leading coefficients, using one for the empty product.
By [Gauss's lemma, Hun74, III.6.11–6.13, pp. 162–163](../literature/pdf/Hun74.pdf#page=188), the original primitive part is their product with multiplicities up to sign.
In particular \(m(B_0)+\log c\le m_R\), since every omitted integral factor has nonnegative measure.
The condition \(Q_e\nmid R\) implies \(R(\alpha^e+\alpha^{-e})\ne0\), so \(F_e\) is coprime to \(B_0\).
We claim
\[
               w_e(R)\le g\log c+
                   \tfrac12\log|\operatorname{Res}(F_e,B_0)| .          \tag{8}
\]
Primes dividing \(c\) cost at most \(g\log c\) as \(Q_e\) has at most \(g\) roots modulo each prime.
At the other primes both roots of \(Z^2-xZ+1\) are common zeros of \(F_e\) and \(B_0\) when \(R(x)=0\).
They are distinct by the order hypothesis, and different traces use disjoint pairs.
If there are \(s\) such labels over \(p\), evaluate on their \(2s\) roots over \(\overline{\mathbb F}_p\).
These evaluations are independent on polynomials of degree below \(d\) by the Vandermonde identity, and all annihilate the image of multiplication by \(B_0\) modulo \(F_e\).
The multiplication matrix on \(\mathbb Z[z]/(F_e)\) therefore has corank at least \(2s\) modulo \(p\), since field extension preserves rank.
Its determinant is the [resultant](Yin_C_G0919_v1.md#finite-quotient), as is also seen by evaluating at the \(d\) distinct complex roots of \(F_e\).
Applying the divisibility argument of (5) proves (8) for both splitting types.

If \(B_0=1\), (8) suffices.
Otherwise put \(r=\deg B_0\le 2d\) and \(\rho=\exp(-1/d)\).
For a polynomial \(A\) with root list \(Z_A\), write \(a_y=\max(1,|y|)\), \(u_y=y/a_y^2\), and use the [reflected sums of C926 v18](Yin_C_G0926_v18.md#energy) in the vector
\[
           v_A=\left(\frac{\rho^{k/2}}{\sqrt k}
                       \sum_{y\in Z_A}u_y^k\right)_{k\ge1}.
\]
We adapt [its distance estimates (3)–(4)](Yin_C_G0926_v18.md#distances) to unequal degrees and a possibly nonmonic second polynomial.
For any two roots,
\[
 |1-\rho u_y\overline{u_z}|
     \ge \sqrt\rho\, |1-u_y\overline{u_z}|
     \ge \sqrt\rho\,\frac{|y-z|}{a_y a_z}.
\]
The first inequality follows by squaring and subtracting, which gives \((1-\rho)(1-\rho|u_y\overline{u_z}|^2)\ge0\).
For roots on opposite sides of the circle the second comparison is equality.
For roots on the same side the normalized distance is \(|u_y-u_z|\), and the difference of the squared moduli is \((1-|u_y|^2)(1-|u_z|^2)\ge0\).

For \(A\in\{F_e,B_0\}\) of degree \(n\), the absolutely convergent series for \(-\log|1-\rho u_y\overline{u_z}|\) gives
\[
        \|v_A\|^2=-\sum_{y,z\in Z_A}\log|1-\rho u_y\overline{u_z}|.
\]
The diagonal contributes at most \(n\log(1/(1-\rho))\).
Off the diagonal apply the displayed distance comparison and use the [discriminant convention of Smy08, §9, (33)](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation).
This gives
\[
 \|v_A\|^2\le n\log\frac1{1-\rho}+\frac{n(n-1)}{2d}
              +2(n-1)m(A)-\log|\operatorname{disc} A| .               \tag{9}
\]
Indeed the product of the unnormalized off-diagonal distances is \(|\operatorname{disc} A|/|\operatorname{lc} A|^{2n-2}\), so the leading coefficient enters \(m(A)\) with the same factor as the radial terms.
Both discriminants are nonzero integers, taking the linear discriminant to be one.
Since \(1-\rho\ge1/(2d)\), (9) yields
\[
         \|v_{F_e}\|^2\ll_C d\ell,\qquad
         \|v_{B_0}\|^2\ll d(\ell+m(B_0)).
\]
For the mixed sum there are \(dr\) distances, with product \(|\operatorname{Res}(F_e,B_0)|/|\operatorname{lc} B_0|^d\).
The same expansion gives
\[
 \Re\langle v_{F_e},v_{B_0}\rangle
    \le \frac r2 + r e\mu + d\,m(B_0)-\log|\operatorname{Res}(F_e,B_0)|.
\]
Bound the inner product below by \(-\|v_{F_e}\|\|v_{B_0}\|\) and insert the resulting upper bound for the log resultant into (8).
Division by \(g=d/2\) and \(m(B_0)+\log c\le m_R\) give (7).

<a id="lower"></a>
## Why each part of the partition costs height

For a pair as in (2) put \(H=H_{\rm tr}(U,V)\) and
\[
                   R_h=U-D_hV,\qquad R_j=U-D_jV .
\]
Each polynomial is nonzero modulo \(Q_e\).
Indeed each has a successful label in the opposite part of the partition, since the total failure weight is \(o(W_e)\).
At this label the two prescribed values differ and \(V\) is nonzero, while a multiple of \(Q_e\) would vanish.
The degrees are at most \(g+j\le2g\) eventually by (6).
As \(|D_k(z+z^{-1})|\le2\) on the circle, \(m_{\rm tr}(R_k)\le H+\log3\) for \(k=h,j\).
Use (7) for the polynomial on the heavier part, and let \(E\) be the total weight of failures.
Then
\[
           \frac{w_*-E}{g}
                \le H+\log3+O_C\!\left(\sqrt{\ell(\ell+H+\log3)}\right).
\]
If \(H\ge w_*/g\) the desired bound already holds.
Otherwise \(H\le W_e/g\le L\), so the error is \(o(L)\) by (6).
Since \(w_*\ge W_e/2\) and \(W_e\sim W\), this proves (2).

<a id="construction"></a>
## Short polynomials with prescribed zeros

For \(J\subseteq\mathcal A_e\), evaluation maps the integral trace polynomials of degree below \(g\) onto \(\prod_{(p,x)\in J}\mathbb F_p\).
Each prime has at most \(g\) distinct traces, so interpolation there requires degree below \(g\).
Combine the coefficients at different primes by the [Chinese remainder theorem, Hun74, III.2.25, p. 131](../literature/pdf/Hun74.pdf#page=157).
Thus the lattice of polynomials vanishing on \(J\) has index \(\exp(w(J))\) in the full coefficient lattice.
In particular exact selection is possible with \(V=1\) if no height bound is imposed.

For any finite coefficient list put
\[
 \lambda\left(c_0+\sum_{k\ge1} c_kD_k\right)
                   =|c_0|+2\sum_{k\ge1}|c_k|.
\]
This is the sum of absolute coefficients of the Laurent polynomial obtained by substituting \(X=z+z^{-1}\).
For the height estimate leave room for the power polynomials by taking \(q=g-j+1>0\) on the tail.
There is a nonzero polynomial \(A_J\) of degree below \(q\) vanishing on \(J\) with
\[
                    \lambda(A_J)\le 2q\exp(w(J)/q).                     \tag{10}
\]
Take all \(q\) coefficients in the basis \(1,D_1,\ldots,D_{q-1}\) from \(\{0,\ldots,\lfloor\exp(w(J)/q)\rfloor\}\).
There are more than \(\exp(w(J))\) vectors and at most that many residue tuples.
Subtract two with the same tuple.
This argument needs no surjectivity in the smaller degree range.

The number of extra zeros is controlled in weight.
Since \(\deg A_J<g\), the integer \(\operatorname{Res}(Q_e,A_J)\) is nonzero.
Each vanishing trace contributes a factor \(p\) by the evaluation and corank argument of (8), now in the trace variable with one row per trace.
At each complex trace,
\[
                |A_J(\xi_{e,i})|\le \lambda(A_J)|\beta_i|^{e(q-1)}.
\]
Taking the product and using (10) gives
\[
 \begin{aligned}
 w_e(A_J)&\le \log|\operatorname{Res}(Q_e,A_J)|
              \le g\log(2q)+\frac gq w(J)+(q-1)e\mu ,\\
 w_e(A_J)-w(J)&\le g\log(2q)+\frac{j-1}{q}w(J)+(q-1)e\mu
                     =o(W_e).
 \end{aligned}                                                         \tag{11}
\]
The last step uses \(j=o(g)\), \(e\mu\le C\) and (6).

Take \(A_S,A_T\) as in (10) and set
\[
              U=D_h A_T+D_j A_S,\qquad V=A_T+A_S .
\]
Both degrees are at most \(g\).
On \(S\) the condition holds unless \(A_T\) also vanishes, and on \(T\) it holds unless \(A_S\) also vanishes.
The weight of these exceptions is \(o(W_e)\) by (11), so in particular \(V\ne0\) as a polynomial eventually.
On the circle the maximum of the two absolute values is bounded by \(2(\lambda(A_S)+\lambda(A_T))\).
It follows that
\[
                H_{\rm tr}(U,V)\le w_*/q+\log(8q)
                                      =(1+o(1))w_*/g .
\]
This proves (3) with the same pair on both parts.

<a id="lists"></a>
## Agreement at three powers

For two distinct projective rational functions counted in (4), choose witnessing presentations \([U:V]\), \([U':V']\).
Their cross determinant
\[
                        R=UV'-U'V
\]
is nonzero of degree at most \(2g\).
Pointwise its modulus is bounded by twice the product of the two coordinate maxima.
Hence \(m_{\rm tr}(R)\le 2B+\log2\).
A label at which both presentations agree with the prescribed value is a zero of \(R\) modulo that prime, including for the value at infinity.

The three \(Q_{e_i}\) are distinct irreducibles of degree \(g\).
As \(3g>2g\), at least one of them does not divide \(R\).
For this \(i\), (7) bounds the common agreement weight divided by \(W_{e_i}\) by
\[
 O_C\left(\frac{1+B+\sqrt{\ell(\ell+B)}}{L}\right)=o(1).
\]
Here (6) also ensures \(N/\gcd(N,e_i)>2\).
For assignments indexed before merging, all original labels mapping to these zeros have weight at most \(w_{e_i}(R)+W-W_{e_i}\), still \(o(W)\) by (5)–(6).
The estimate is uniform over the two candidates and the assignments.
The index \(i\) may depend on the pair.

Normalize the weights in each of the three spaces to have total mass one.
For each candidate take the Cartesian product of its three agreement sets in the product probability space.
Each product has mass at least \(\theta^3\), and any two such products intersect in mass \(o(1)\) by the preceding estimate on at least one coordinate.
If there were \(k=\lfloor\theta^{-3}\rfloor+1\) candidates, the union of their products would have mass at least \(k\theta^3-\binom{k}{2}o(1)>1\) eventually.
This proves (4), including when the three spaces are copies of the original labels.
The product measure here counts triples of choices and imposes no independence assumption on the actual residue data.

<a id="example"></a>
## An exact quartic example at order 128

Take
\[
          P=z^4-z^3-z^2-z+1,\qquad Q_1=X^2-X-3 .
\]
The two traces are \(u=(1+\sqrt{13})/2\in(2,5/2)\) and \(u'=(1-\sqrt{13})/2\in(-2,2)\).
The discriminant \(u^2-4\) is negative at the embedding sending \(u\) to \(u'\), so it is not a square in the real quadratic field \(\mathbb Q(u)\).
The larger root \(\alpha\) of \(z^2-uz+1\) therefore has degree four and minimum \(P\).
The other quadratic has its two roots on the circle, and \(1<\alpha<u<5/2<\exp(1)\), giving \(0<\mu<1\).
Every power retains degree four since the exterior root of the powered list occurs just once, whereas every distinct conjugate of a power occurs with the same multiplicity by the [embedding count of C231 v1, (1)](Yin_C_G0231_v1.md#powered-order-index).

Modulo \(Q_1\), doubling sends \(D_k=aX+b\) to
\[
              D_{2k}=(a^2+2ab)X+3a^2+b^2-2 .
\]
For \(k=1,2,4,8,16,32\) this gives successively
\[
 (1,0),\quad (1,1),\quad (3,2),\quad (21,29),\quad
 (1659,2162),\quad (9925797,12931085).
\]
For the last pair \((a,b)\),
\[
 \operatorname{Res}(Q_1,D_{32})=b^2+ab-3a^2=-54278657=-127\cdot257\cdot1663.
\]
Use \(A=105X+4\), \(B_1=23X-19\).
Integer division gives the following table, with least nonnegative residues in the last three columns.

| \(p\) | \(t\) | \(Q_1(t)/p\) | \((at+b)/p\) | \(a\bmod p\) | \(A(t)\bmod p\) | \(B_1(t)\bmod p\) |
| --- | --- | --- | --- | --- | --- | --- |
| 127 | 81 | 51 | 6432446 | 112 | 0 | 66 |
| 257 | 115 | 51 | 4491820 | 200 | 0 | 56 |
| 1663 | 1230 | 909 | 7349165 | 1013 | 1103 | 0 |

For any prime divisor \(l\) of a first-column entry, the displayed trace satisfies \(Q_1(t)=D_{32}(t)=0\bmod l\).
A root \(y\) of \(Z^2-tZ+1\) then satisfies \(P(y)=0\) and \(y^{64}=-1\).
Since all three entries are odd, \(y\) has order 128.
The Frobenius calculation gives \(l\equiv\pm1\bmod128\), hence \(l\ge127\).
Every first-column entry is less than \(127^2\), so each is prime.
Conversely every order-128 label gives a common zero of \(Q_1,D_{32}\) and therefore a prime dividing the displayed resultant.
The nonzero residues of \(a\) give just one such trace per prime.
The first and last labels are nonsplit, and the middle one is split.

Let \(S\) consist of the first two labels and \(T\) of the last one.
The polynomials \(A,B_1\) minimize \(\lambda(cX+b')=2|c|+|b'|\) among nonzero integral linear or constant polynomials vanishing on \(S,T\), respectively.
For \(S\), the determinant \(105b'-4c\) is divisible by \(127\cdot257\).
If the length is at most \(\lambda(A)=214\), its modulus is at most \(105\cdot214<127\cdot257\).
For \(T\), the determinant \(23b'+19c\) is divisible by \(1663\), and length at most \(\lambda(B_1)=65\) bounds its modulus by \(23\cdot65<1663\).
In each case the determinant vanishes, and primitivity of the displayed coefficient pair forces an integral multiple.

For \(e=1\), \(h=1\), \(j=2\), use \(D_2(X)\equiv X+1\bmod Q_1\) to stay within trace degree two.
The pair
\[
              V=A+B_1=128X-15,\qquad
              U=XV+A=128X^2+90X+4
\]
has denominator residues \(66,56,1103\).
Thus \(U/V\) equals \(D_1\) on \(S\) and \(D_2\) on \(T\).
This example verifies exact selection on these three labels and the two linear minima only.
Optimality of the pair height and asymptotic behavior do not follow from the example.

<a id="limits"></a>
## Consequences for the signed estimate

By (6) the cost in (2) divided by \(j\) tends to infinity for every allowed partition.
Thus selecting between the two trace values on parts of positive relative weight cannot itself provide a presentation of height \(O(j)\).
The list bound also rules out arbitrarily many distinct rational functions of that height meeting the three fixed assignments at fixed positive proportions.
It allows many presentations of one function, many choices of assignments, and cancellation between large individual terms.

The actual pair \([Q_j:Q_h]\) has height \(H(F_j,F_h)\), but the selection problem does not impose its residue values.
Neither conclusion estimates that height from above or supplies the [signed bound for the actual tower in C147 v214](Yin_C_G0147_v214.md#scope).
For comparison, realizing the [modified torsion values of C147 v215](Yin_C_G0147_v215.md#degree) on a sufficiently large grid requires increased degree.
The arguments here neither produce a shrinking sequence nor decide whether the unrestricted positive Mahler gap holds.

## Assessment history

### Decision selection-on-trace-labels

| Field | Value |
| --- | --- |
| date | 2026-12-15T07:40 |
| status | proved |
| reason | The trace comparison controls the leading term for the two prescribed values, and the constructed pair attains it allowing negligible failure weight. Agreement on three powered images bounds the number of distinct rational functions of low height. Neither test gives the required upper estimate for the actual pair. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All hypotheses, normalization, labels, indices, admissible presentations, (1)–(4) and both weighting conventions. |
| argument | [Power traces](#powers) | Full degree, distinct irreducibles, reduction, integral matrices, coranks and both inequalities in (5). |
| argument | [Scale](#scale) | Single-order input, (6), uniform growth, separation and the two choices for the adjacent powers. |
| argument | [Zeros](#zeros) | Every case of (7)–(9), collisions, content, multiplicities, leading coefficients and mixed error. |
| argument | [Lower bound](#lower) | Opposite successes, nondivisibility and the relative error in (2). |
| argument | [Construction](#construction) | Exact interpolation, smaller box, (10)–(11), common exceptions, degrees and sharp constant in (3). |
| argument | [Lists](#lists) | Projective agreement, pair-dependent nondivisor, merger loss, weighted product and rounding in (4). |
| argument | [Quartic](#example) | Degree persistence, order, table, exhaustiveness, two linear minima and exact selection. |
| argument | [Limits](#limits) | Height window, assignments, actual pair, signed test and limitations for G0001. |
| dependency | [Single-order decision](Yin_C_G0933_v6.md#decision-one-order-trace-reconstruction) | Selected statement, arguments and R1817 at the uses in v8. |
| dependency | [Unit and exponent](Yin_C_G0933_v6.md#statement) | Reciprocal unit, preserved degree at two and derivative loss in (2). |
| dependency | [Single-order labels](Yin_C_G0933_v6.md#labels) | Identical rational labels, hypotheses (3), relative asymptotic (4) and introductory reconstruction. |
| dependency | [Weight comparison](Yin_C_G0933_v6.md#count) | Residue layers, split and nonsplit multiplicities, simple weights and loss in (9)–(10). |
| dependency | [Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, probability measure, leading coefficient and boundary zeros. |
| dependency | [Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), pp. 1–4, centered formula after removing zero roots. |
| dependency | [Height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, absolute height, field extension and multiplicativity. |
| dependency | [Voutier](../audits/literature/Vou96/Yin_U001.md#height) | Corollary 2, author edition p. 4, strict lower bound for all degrees at least two. |
| dependency | [Discriminant](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Section 9, (33), leading coefficient and squared Vandermonde convention. |
| dependency | [Finite fields](../audits/literature/Hun74/Yin_U006.md#hun74-u006) | Arithmetic Frobenius and its fixed field, including the quartic prime test. |
| dependency | [Primitive factors](../literature/pdf/Hun74.pdf#page=188) | III.6.11–6.13, pp. 162–163, contents, associates and primitive irreducible factors. |
| dependency | [Polynomial discriminant](../literature/pdf/Mah64--reprint.pdf#page=6) | Theorem 1, p. 261, bound on the derivative loss in v6. |
| dependency | [Power convention](Yin_C_G0911_v1.md#digits) | Full powers, preservation of measure scaling and conditional extraction of reciprocal endpoints. |
| dependency | [Power multiplicities](Yin_C_G0231_v1.md#powered-order-index) | Equal embedding fibers in (1) for the example and the evaluation matrix argument in (2). |
| dependency | [Trace basis](Yin_C_G0910_v16.md#rank) | Integral triangular change of variables, including the constant basis element. |
| dependency | [Pair height](Yin_C_G0147_v199.md#height) | Definition for two nonzero polynomials and the role of the given presentation. |
| dependency | [Vandermonde](Yin_C_G0917_v80.md#determinant) | Kra99 (2.1), p. 5, and the polynomial identity applicable over residue fields. |
| dependency | [Multiplication determinant](Yin_C_G0919_v1.md#finite-quotient) | Resultant convention with monic first polynomial, nonmonic second case checked here. |
| dependency | [Reflection](Yin_C_G0926_v18.md#energy) | Reflected sums, convergent series and inclusion of the diagonal. |
| dependency | [Distances](Yin_C_G0926_v18.md#distances) | Damping, normalized distances and ordered products (3)–(4) before adaptation. |
| dependency | [Adjacent pair](Yin_C_G0917_v183.md#pair) | Dyadic choice, full powers, pair-height convention and window for the comparison. |
| support | [R1817](../audits/reviews/Yin_R_G1817_v1.md#finding) | Independent coverage of v6 through line 263, used for (4) and the monic comparison. |
| support | [Genuine tower](Yin_C_G0147_v214.md#tower) | First dyadic entry, original polynomial and uncorrected row. |
| support | [Signed weights](Yin_C_G0147_v214.md#weights) | Meaning of the weighted average in (11). |
| support | [Signed test](Yin_C_G0147_v214.md#scope) | Subsequence and bounded-row quantifiers for comparison only. |
| support | [Degree restriction](Yin_C_G0147_v215.md#degree) | Strict grid threshold and failure of realization at the original degree. |
| review | [R1822](../audits/reviews/Yin_R_G1822_v1.md#finding) | Independent whole-proof review of the asymptotic and finite estimates, exact integer example, powered images and weighting conventions, including the distinction between exact selection and a negligible error. |

## Current assessment

[Selected decision](#decision-selection-on-trace-labels)
