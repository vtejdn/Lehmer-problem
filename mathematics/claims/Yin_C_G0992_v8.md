---
author: Yin
---

# Active orders of periodic power traces and a quantitative test on every grid

<a id="origin"></a>
## Can the active poles be spread over many orders?

On 30 December 2026 UTC I investigated this question for Sheng Yin as a strategy delegate and developed the argument under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [periodic trace construction in S68](../strategies/Yin_S_G0068.md#trace-pencils) asks for small total logarithmic expansion after a choice of integral representatives.
The [grid test of C992 v5](Yin_C_G0992_v5.md#statement) bounds the joint height when a grid of comparable size retains a positive fraction of its points.
We make the dependence on the grid order, the reduced degree and the discriminant of the input explicit.
The [prescribed residues of C992 v6](Yin_C_G0992_v6.md#model) give small expansion without a trace recurrence.
Here we construct Salem polynomials and split their actual power traces in different ways on different residue classes.
The resulting lifts spread the poles over many orders even at the least period modulo five to the power of the degree.
Some of the same lifts have large expansion.

<a id="statement"></a>
## The grid bound and the Salem family

Use natural logarithms, probability arclength \(\nu\) on the unit circle and [total logarithmic Mahler measure, Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial \(F(X)=c\prod_j(X-\alpha_j)\) put
\[
 m(F)=\int\log|F|\,d\nu=\log|c|+\sum_j\log^+|\alpha_j|,
 \qquad \log^+ t=\log\max(1,t).
\]
We count roots with multiplicity and use [Jensen's formula, Hay59, TIFR electronic edition, Part I, §1.2, (1.2), pp. 1–4](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including zeros on the circle.
For rational functions take the difference of the two polynomial means.

Let \(P\in\mathbb Z[X]\) be monic, irreducible and reciprocal of degree \(d=2g\ge2\), with \(P(0)=1\) and \(0<\mu=m(P)\le2\).
Set \(t_n=\sum_{P(\alpha)=0}\alpha^n\) for \(n\in\mathbb Z\).
Take any integer \(D>2d\), any positive period \(T\) of \(t_n\bmod D\) and integers \(r_{n+T}=r_n=r_{-n}\) with \(r_0=d\) and \(r_n\equiv t_n\bmod D\).
For odd \(D\) denote the representative in \([-(D-1)/2,(D-1)/2]\) by \(c_D\).
When we require the three choices, each nonzero orbit of \(n\mapsto-n\bmod T\) takes its common value in \(c_D(t_n)+D\{-1,0,1\}\).

Use the [pencil of C992 v1](Yin_C_G0992_v1.md#statement) and the [notation of C992 v5](Yin_C_G0992_v5.md#statement) with \(\partial=X\,d/dX\).
Write
\[
\begin{gathered}
 H=1-X^T,\qquad Y=-g(1+X^T)-\sum_{n=1}^{T-1}r_nX^n,\qquad
 A=PH,\qquad L=(H(\partial P-gP)-PY)/D,\\
 B_\pm=A\pm iL,\qquad b=m(B_+)=m(B_-),\qquad
 h=\int\log\max(|A|,|L|)\,d\nu,\\
 \boldsymbol\mu_m=\{\xi:\xi^m=1\},\qquad
 \mathcal A=\{\xi\in\boldsymbol\mu_T:Y(\xi)\ne0\},\qquad N=|\mathcal A|,\\
 E=\max\{0,\log d-d^{-1}\log|\operatorname{disc}P|\},
 \qquad J=N+d(1+E).
\end{gathered}
\]
Write \(\Phi_m\) for the monic cyclotomic polynomial of order \(m\).
Call \(m\) active if all the roots of \(\Phi_m\) belong to \(\mathcal A\).
With the [finite Fourier convention of San20, arXiv v5, §1, pp. 1–2](../audits/literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm), the coefficient for \(n\mapsto\xi^{-n}\) of \(r_n/D\) is
\[
 b_\xi=\frac1{DT}\sum_{n=0}^{T-1}r_n\xi^n=-\frac{Y(\xi)}{DT}
 \qquad(\xi^T=1).
\]
These numbers are real by symmetry.
Rationality and [Mil22, Kea Books edition, Theorem 5.10, pp. 83–84](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) make \(\mathcal A\) a union of complete primitive orbits.

For \(\delta=\sqrt{g/D}\) put \(S_\delta=(1+i\delta)H-iY/D\) and \(c_\delta=1+i(\delta+g/D)\).
Let \(U_0e_j=e_{(j+1)\bmod T}\) on the standard basis indexed from zero and let \(w^\top e_j=r_{j+1}\).
By [C992 v1, (5)](Yin_C_G0992_v1.md#matrix) and its [circle estimate](Yin_C_G0992_v1.md#circle),
\[
 \begin{gathered}
 V_\delta=U_0-\frac{i}{Dc_\delta}e_0w^\top,\qquad
 \mathcal E_\delta=\sum_{\lambda\in\operatorname{spec}V_\delta}\log^+|\lambda|
       =m(S_\delta)-\log|c_\delta|,\\
 b\le\mu+\log|c_\delta|+\mathcal E_\delta+\log(1+\delta).
 \end{gathered} \tag{1}
\]
The sum counts eigenvalues with algebraic multiplicity.

**Every grid.**
For fixed \(0<\rho\le1\) and every integer \(M\ge2\),
\[
 \boxed{\quad
 |\mathcal A\cap\boldsymbol\mu_M|\ge\rho M
 \quad\Longrightarrow\quad
 h\ll_\rho 1+b+J/M .
 \quad} \tag{A}
\]
No restriction on \(J/M\), divisibility of \(T\) by \(M\) or bound on the representatives is needed.

For any sequence of the stated inputs with \(D=5^d\), \(\mu\to0^+\) and \(x=\log(1/\mu)\), we obtain uniformly in \(M\)
\[
 \boxed{\quad
 b=o(x),\qquad |\mathcal A\cap\boldsymbol\mu_M|\ge\rho M
 \quad\Longrightarrow\quad M\ll_\rho N/x .
 \quad} \tag{B}
\]
The same conclusion holds if \(\mathcal E_\delta=o(x)\).
Write \(T=W5^a\) with \(5\nmid W\).
If in addition \(\varphi(W)/W\ge c>0\), either small cost assumption forces every active order to be \(O_c(N/x)\) and the number of distinct prime-to-five parts of active orders to be \(\gg_c x\).
In particular the number \(\tau(W)\) of divisors of \(W\) must be \(\gg_c x\).
Here \(\varphi\) is Euler's totient.

**Salem inputs.**
Let \(k\to\infty\) and take distinct primes \(p_1,\ldots,p_k,\ell>5\) in \([y,2y]\) with \(k/y\to0\).
Set \(U=\prod_i p_i\), \(W=U\ell\), \(d=U+\ell=2g\), \(D=5^d\) and \(q=5^{d-1}\).
The polynomial
\[
 \boxed{\displaystyle
 P(X)=(X^U-1)(X^\ell-1)-5X\frac{X^d-1}{X^2-1}
 } \tag{C}
\]
is the minimal polynomial of a Salem number \(\lambda\in(5,6)\).
It satisfies \(\log5<\mu=\log\lambda<\log6<2\), and every positive power of each root has degree \(d\).
The least trace period modulo \(D\) is \(T=Wq\).

Let \(t^{(u)}\) be the sum of the powers of the roots whose reductions at five have order \(u\), using the [primary components of C992 v4](Yin_C_G0992_v4.md#components).
Use these sequences modulo \(D\).
Put \(B_i^*=\sum_{p_i\mid u}t^{(u)}\) and \(A_i^*=t-B_i^*\).
For each \(c\bmod q\) choose an index \(i=i(c)\) and an offset \(s_c\bmod D\), with \(i(-c)=i(c)\), \(s_{-c}=s_c\) and \(s_0=0\).
Define
\[
 r_n=c_D(A_i^*(n)+s_c)+c_D(B_i^*(n)-s_c)
                 \qquad(n\equiv c\bmod q). \tag{D}
\]
All such lifts satisfy the trace congruences, the symmetry, the three choices and \(|r_n|<D\).
Every one has
\[
 \mathcal A\subseteq
 \boldsymbol\mu_{T/\ell}\cup
            \bigcup_{i=1}^k\boldsymbol\mu_{T/p_i}. \tag{E}
\]
For all sufficiently large parameters we can attain equality in (E) simultaneously at every level.
Equivalently, the exact set of active orders for these choices is
\[
 \boxed{\quad \{5^j u:0\le j\le d-1,\ u\mid W,\ u<W\} .\quad} \tag{F}
\]
Every lift with (F) satisfies
\[
 \begin{gathered}
 N=q(W-\varphi(W))\asymp kT/y,\qquad
 \max_{m\ {\rm active}}\frac{\varphi(m)}N\ll k^{-1},\\
 \sup_{m\ge1}\frac{|\mathcal A\cap\boldsymbol\mu_m|}{\max(N,m)}
                   \ll k^{-1}+k/y=o(1).
 \end{gathered} \tag{G}
\]
Among the lifts (D) with (F) there are choices with \(h\asymp b\asymp\mathcal E_\delta\asymp d\).
The lower bounds of order \(d\) here are existential.
The full reduction in (C) itself imposes \(\mu\ge\log(5/4)\) on every monic irreducible input of positive measure with this reduction.

<a id="samples"></a>
## Sampling the logarithmic derivative after division

We track the constants in [C992 v5, (4)–(10)](Yin_C_G0992_v5.md#reduction), whose fixed-ratio argument was checked in [R2834](../audits/reviews/Yin_R_G2834_v1.md#finding).
Fix \(M\) satisfying the density hypothesis of (A).
Put \(\Lambda=\lceil J/M\rceil\) and \(K=\Lambda M\).
In particular \(\Lambda\ge1\), \(K\ge J\) and \(K<J+M\).

By [C992 v1, (3)](Yin_C_G0992_v1.md#period), \(L\) is integral and \(L/A=\sum_{n\ge1}(r_n-t_n)X^n/D\) at zero.
By [the common divisor calculation](Yin_C_G0992_v1.md#division), \(G=\gcd(H,Y)\) normalized at zero is the common divisor of \(A,L\).
In fact \(D L(\alpha)=H(\alpha)\alpha P'(\alpha)\ne0\) at any root of \(P\), since \(P\) is separable and has no torsion root.
At \(\xi\in\boldsymbol\mu_T\) one has \(D L(\xi)=-P(\xi)Y(\xi)\).
Thus \(Q=H/G\) has simple roots exactly at \(\mathcal A\), and \(G,Q\) are integral with unit endpoints and measure zero.
The reduced entries
\[
 A_0=PQ,\qquad L_0=L/G,\qquad C_\pm=A_0\pm iL_0
\]
are Gaussian integral with \(A_0,L_0\) integral.
The polynomials \(A_0,C_+,C_-\) have degree \(n=N+d\le K\), constant one and leading coefficient of modulus one.
Division leaves the measures and \(h\) unchanged, so \(\mu\le h\) and \(0\le b\le h+\log 2\).

Let
\[
 R=C_+/A_0,\qquad f=\partial R/R,\qquad
 Z=(1-X^M)f,\qquad v=\log|Z/M|,\qquad v_\pm=\max(\pm v,0).
\]
Here \(R\) is nonconstant and \(C_-/A_0=2-R\).
The [three derivatives in C992 v2](Yin_C_G0992_v2.md#loss) give \(h\le b+\log n-m(f)+O(1)\).
This comparison uses the unit constants, the common degree bound and the equal measures of the conjugate entries.
Since \(m(f)=\log M+\int v\,d\nu\), we can combine this comparison with the [positive part estimate in v3](Yin_C_G0992_v3.md#comparison) to get
\[
 h\le b+\int v_-\,d\nu+O(1+\log\Lambda),
 \qquad \|v_+\|_2\ll1+\log\Lambda . \tag{2}
\]
Indeed the bound for \(\log^+|f/n|\) in \(L^2\) is absolute and \(|Z/M|\le2\Lambda|f/n|\) on the circle.

For \(0<s\le1\) let \(\mathcal P_s\) be the circle Poisson kernel of radius \(e^{-s}\) for probability arclength.
Use the [radial error of v3, (6)](Yin_C_G0992_v3.md#poisson),
\[
 E_s(F;\theta)=(\mathcal P_s*\log|F|)(\theta)
                 -\log|F(e^{i\theta})|+s\deg F/2 .
\]
Each nonzero root with depth \(u=|\log|\alpha||\) and argument \(\phi\) contributes the nonnegative quantity
\[
 \tfrac12\log\frac{\cosh(u+s)-\cos(\theta-\phi)}
                        {\cosh u-\cos(\theta-\phi)}.
\]
Let \(\Omega=A_0 C_+C_-=A_0(A_0^2+L_0^2)\).
It is integral of degree \(3n\) and measure \(\mu+2b\).
Remove all its roots on \(\boldsymbol\mu_M\) with multiplicity to form \(\Omega_0\), retaining the leading coefficient.
By [integral grid division in v2](Yin_C_G0992_v2.md#grid), \(\Omega_0\) is integral and its absolute product on \(\boldsymbol\mu_M\) is at least one.
All finite poles of \(f\) are simple and lie among the roots of \(A_0 C_+\).
Consequently \(\Omega_0 Z\) is polynomial of degree at most \(\deg\Omega_0+M\), since \(f\) is bounded at infinity.

Write \(\theta_j=2\pi j/M\) and \(S=\{j\bmod M:e^{i\theta_j}\in\mathcal A\}\).
At these points a simple pole of \(R\) gives \(Z(e^{i\theta_j})=M\).
Subtracting the radial errors for \(\Omega_0 Z\) and \(\Omega_0\) as in [v5, (5)](Yin_C_G0992_v5.md#reduction) yields
\[
 \begin{aligned}
 (\mathcal P_s*v_-)(\theta_j)&\le
   (\mathcal P_s*v_+)(\theta_j)+Ms/2+E_s(\Omega_0;\theta_j)
                                                   &&(j\in S),\\
 M^{-1}\sum_{j\bmod M} E_{1/M}(\Omega_0;\theta_j)
   &\le \mu+2b+(3n/M)(\log2+1/2)\ll b+\Lambda .
 \end{aligned} \tag{3}
\]
For the second line the unsmoothed logarithms sum to a nonnegative number.
Each smoothed root term beyond its constant contributes \(M^{-1}\log|1-e^{-Mu-1-iM\phi}|\le M^{-1}\log2\) to the grid average.

<a id="loads"></a>
## Counting roots in the arcs between consecutive grid points

For \(1/M\le s\le1\) we have
\[
 \|E_s(P)-sd/2\|_2^2\ll Ks,\qquad
 \|E_s(Q)-sN/2\|_2^2\ll(Ks)^{9/8}. \tag{4}
\]
The estimates concern the entire circle, so we can use the cutoff \(K\) in place of \(M\) in [v5, (6)–(8)](Yin_C_G0992_v5.md#discriminant).
For clarity, let \(p_j=\sum_\alpha(\alpha/\max(1,|\alpha|)^2)^j\) over the roots of \(P\).
For \(R_0\ge K\) the reflection calculation in (7) there gives
\[
 \sum_{j\ge1}\frac{e^{-j/R_0}}{j}|p_j|^2
 \le 2(d-1)\mu+\frac{d(d-1)}{2R_0}
       +d\log(2R_0)-\log|\operatorname{disc}P|
 \ll K+d\log(R_0/K).
\]
Indeed \(\mu\le2\), \(d,dE\le K\) and \(d\log(2K/d)\ll K\).
In the Parseval sum \(\tfrac12\sum_{j\ge1}(1-e^{-sj})^2|p_j|^2/j^2\), the remaining weight \((1-e^{-sj})^2/j\) is at most \(s\) up to \(K\) and at most \(2^{-l}/K\) on \(2^lK<j\le2^{l+1}K\).
The latter blocks cost \(O(\sum_{l\ge0}2^{-l}(1+l))\), absorbed by \(Ks\ge1\).
For \(Q\), [v5, the primitive fractions estimate](Yin_C_G0992_v5.md#cyclotomic) uses only the union of complete primitive orbits, with the [variance in C345 v934, (3)](Yin_C_G0345_v934.md#variance) at exponent \(1/8\).
It gives \(O((Ns)^{1/2}+(Ns)^{9/16})\) for the norm, proving (4) since \(N\le K\) and \(Ks\ge1\).

Divide the circle into \(M\) consecutive half-open cells starting at the \(\theta_l\).
Let \(a_l\) count the arguments in cell \(l\) of all roots of \(\Omega\), with multiplicity.
Use probability \(1/M\) for cell norms and counts.
We show
\[
 \Pr(a_l\ge\Lambda\lambda)
 \ll (1+h/\Lambda)\lambda^{-2}+\lambda^{-15/8}\quad(\lambda\ge1),
 \qquad
 \|a/\Lambda\|_{7/4}\ll(1+h/\Lambda)^{4/7}. \tag{5}
\]
Follow [v5, the cell estimate](Yin_C_G0992_v5.md#clusters) with threshold \(\Lambda\lambda\).
Take \(s=c_1\lambda/M\) for a sufficiently small absolute \(c_1>0\).
It suffices to treat \(4\pi/c_1\le\lambda\le3M\), by the trivial probability bound below this interval and the degree bound above it.
Here \(1/M\le s\le1\).
The total depth is \(2\mu+4b\ll1+h\) by the unit endpoints.
Cells containing at least \(\Lambda\lambda/2\) roots of depth greater than \(s\) have proportion \(O((1+h)/(\Lambda\lambda^2))\).

Let \(B\) count cells containing at least \(\Lambda\lambda/2\) roots of depth at most \(s\).
Let \(I\) be the union of the arcs of angular radius \(s/2\) about their centers.
On each such arc the angular distances to the corresponding roots are at most \(\pi/M+s/2\le3s/4\).
The denominator in the radial error formula is \(O(s^2)\) and the numerator exceeds it by at least \(s^2/2\).
Each root occurrence contributes on its own arc and all contributions are nonnegative, so overlaps are allowed.
Hence \(c_2 B\Lambda\lambda s\le\int_I E_s(\Omega)\,d\nu\) and \(\nu(I)\le Bs/(2\pi)\), with \(c_2>0\) absolute.

Write \(\log|\Omega|=3\log|P|+3\log|Q|+U_1\), where \(U_1=\log|C_+/A_0|+\log|C_-/A_0|\).
Each ratio logarithm has mean \(b-\mu\) and integral of its positive part at most \(h+\log2-\mu\).
Thus the convolution difference of \(U_1\) costs \(O(1+h)\) in \(L^1\).
By (4) and Cauchy–Schwarz,
\[
 c_2 B\Lambda\lambda s\le
 O(1+h)+\frac{3c_1}{4\pi}B\Lambda\lambda s
              +O\big((Ks)^{9/16}\sqrt{Bs}\big).
\]
Choose \(c_1\le1/3\) so the middle term is at most a quarter of the left side.
Absorbing another quarter by the inequality \(2ab\le a^2+b^2\) leaves \(O((Ks)^{9/8}/(\Lambda\lambda))=O((\Lambda\lambda)^{1/8})\) from the last term.
Dividing by \(M\Lambda\lambda s=c_1\Lambda\lambda^2\) gives
\[
 B/M\ll (1+h)/(\Lambda\lambda^2)+\Lambda^{-7/8}\lambda^{-15/8}.
\]
Together with the deep roots this gives the tail in (5), using \(\Lambda\ge1\).
Both tail exponents exceed \(7/4\), giving the stated moment by dyadic summation.

<a id="averaging"></a>
## Passing to the circle and counting the orders

For roots of \(\Omega\) in cell \(l\) put \(c_l=\sum(1+Mu)\) and \(w_l=\sum(1+Mu)^{1/6}\), using their individual depths \(u\).
Then
\[
 \|c/\Lambda\|_1=\frac{3n/M+2\mu+4b}{\Lambda}\ll1+h/\Lambda,
 \qquad
 \|w\|_{3/2}\ll\Lambda(1+h/\Lambda)^{9/14}.
\]
Indeed \(w_l/\Lambda\le(a_l/\Lambda)^{5/6}(c_l/\Lambda)^{1/6}\) and \((5/6)(4/7)+1/6=9/14<2/3\), so (5) and Hölder give the second bound.

For arbitrary \(1\le t_j^*\le M\) the [single-root comparison in v3, (11)](Yin_C_G0992_v3.md#larger) bounds the increase from \(1/M\) to \(t_j^*/M\) at \(\theta_j\) by
\[
 O\left(\frac{(t_j^*)^{7/6}(1+Mu)^{1/6}}{(1+r)^{7/6}}\right)
\]
for a root of \(\Omega_0\) in cell \(l\) at cyclic cell distance \(r\) from \(j\).
This bound only uses the two radii, the depth and the angular separation.
There are at most two translates at each positive distance and the weights are summable.
Taking all roots of \(\Omega\) in the majorant and using Hölder with exponents \(3,3/2\) and (3) gives
\[
 \frac1M\sum_{j\bmod M} E_{t_j^*/M}(\Omega_0;\theta_j)
 \ll b+\Lambda+\|t^*\|_{7/2}^{7/6}\Lambda(1+h/\Lambda)^{9/14}. \tag{6}
\]

Membership of \(j\) in \(S\) depends only on \(\gcd(j,M)\) because \(M/\gcd(j,M)\) is the order at that index.
The [block construction of v3, (12)–(13)](Yin_C_G0992_v3.md#blocks) therefore applies at density at least \(\rho\).
Its consecutive blocks have active fraction at least \(\rho/16\) and their lengths \(t_j^*\), assigned to each contained index, satisfy
\(\Pr(R_0\le t_j^*<2R_0)\ll_\rho R_0^{-4}\) for dyadic \(R_0\ge1\).
In particular \(\|t^*\|_{7/2}\ll_\rho1\).

For a block of length \(t\), the kernel at scale \(t/M\) centered at any sample in that block is bounded below by an absolute multiple of \(M/t\) on the block.
Average (3) over its active samples and enlarge the sum of nonnegative terms to the whole block as in [v3, (14)](Yin_C_G0992_v3.md#sampling).
This bounds the integral of \(v_-\) there by \(O_\rho(1/M)\) times the sum over its indices of
\[
  (\mathcal P_{t/M}*v_+)(\theta_j)+t+E_{t/M}(\Omega_0;\theta_j).
\]
In each length class \([R_0,2R_0)\) shifting the center within its cell and taking scale \(R_0/M\) changes the kernel by at most an absolute factor.
By \(L^2\) contraction and Cauchy–Schwarz the first terms after averaging cost \(O_\rho(R_0^{-2}\|v_+\|_2)\) in that class.
The lengths have bounded mean and (6) controls the final terms.
Combining with (2) gives
\[
 h\ll_\rho b+\Lambda+\Lambda(1+h/\Lambda)^{9/14}.
\]
Divide by \(\Lambda\) and absorb the sublinear power of \(h/\Lambda\) above a threshold depending only on \(\rho\).
Since \(\Lambda\le1+J/M\), this proves (A).

On the shrinking sequence, \(d\to\infty\) by finiteness of the bounded-degree coefficient boxes at bounded measure.
Eventually \(\mu\le1\) and \(\log D=d\log5\ge\log^2(2d)\).
The [height lower bound in v5, (1)](Yin_C_G0992_v5.md#statement) and [degree comparison following (11)](Yin_C_G0992_v5.md#periods) yield \(x\ll1+h\) and \(J\ll N\).
Thus \(b=o(x)\) in (A) implies (B).
Equation (1) gives the same implication from \(\mathcal E_\delta=o(x)\) since \(\delta\to0\) and \(\log|c_\delta|\to0\).

If \(\varphi(W)/W\ge c\), every active order \(m\mid T\) has \(\varphi(m)/m\ge4c/5\).
For \(m\ge2\) use (B) at \(M=m\).
Since \(N\to\infty\) by [v5, (11)](Yin_C_G0992_v5.md#periods), at least one such order exists on a tail, giving \(1\ll_c N/x\) as well.
For a given prime-to-five part \(u\), let \(j_u\) be its largest active level.
The total contribution at \(u\) is at most
\[
 \varphi(u)\sum_{j=0}^{j_u}\varphi(5^j)
     =\varphi(u)5^{j_u}\le u5^{j_u}\ll_c N/x .
\]
Summing to \(N\) proves the count of distinct parts.
In particular \(\tau(W)=o(x)\) with this totient hypothesis excludes both small cost conditions uniformly over the lifts.
These implications apply to [shrinking strict records, C933 v35, (9)](Yin_C_G0933_v35.md#records), which attain the least positive measure through their degree and strictly improve on smaller degrees.
They eventually meet the hypotheses here and retain the degree under every positive power by the reduction checked in [R1890](../audits/reviews/Yin_R_G1890_v1.md#finding).

<a id="salem"></a>
## A single exterior root between five and six

The prime choices exist by the elementary product argument of [C992 v6](Yin_C_G0992_v6.md#model).
Indeed \(\prod_{5<p\le z}(1-1/p)^{-1}\) over primes contains in its expansion all \(1/n\) with \(n\le z\) and \(n\equiv1\bmod30\).
These sums diverge, so \(\sum_{p>5}1/p\) diverges by \(-\log(1-1/p)\le2/p\).
This is also the elementary case of the [fixed-progression divergence in Sut21, Lecture 18, §18.4, pp. 7–8](../audits/literature/Sut21/Yin_U001.md#sut21-u001).
If dyadic intervals had bounded prime counts on any tail, their reciprocal sums would be bounded by a convergent geometric series.
For each \(k\) we can therefore choose \(y\ge k^2\) with at least \(k+1\) primes in the required interval.

Put \(F=(X^U-1)(X^\ell-1)\) and \(D_0=X(1+X^2+\cdots+X^{d-2})\).
Both are reciprocal in grade \(d\), so (C) is monic reciprocal with constant one.
We adapt the [circle signs and norm argument of C904 v269](Yin_C_G0904_v269.md#arbitrary-jets), checked there in [R1459](../audits/reviews/Yin_R_G1459_v1.md#finding).
For \(z=e^{i\theta}\), \(0<\theta<\pi\), the number \(z^{-g}F(z)\) is real of modulus at most four, and
\[
 z^{-g}D_0(z)=\frac{\sin(g\theta)}{\sin\theta}.
\]
At \(\theta=(j+1/2)\pi/g\) for \(0\le j<g\), the second term in \(z^{-g}P(z)\) has alternating signs and modulus at least five.
The \(g-1\) open intervals between consecutive points and their complex conjugates supply \(d-2\) distinct circle roots.
For real \(z>1\) we have
\[
 z^{-d}P(z)=(1-z^{-U})(1-z^{-\ell})
                     -\frac{5z}{z^2-1}(1-z^{-d}).
\]
At five this is at most \(1-(25/24)(1-5^{-d})<0\), since \(d>2\).
At six it is at least \((1-6^{-2})^2-30/35>0\).
A root \(\lambda\in(5,6)\) and its inverse exhaust the remaining degree, so all roots are simple.

Every conjugate of a root is an algebraic integer among these roots.
If the minimal polynomial of some root missed \(\lambda\), all its conjugates would have modulus at most one.
Their nonzero integral product in absolute value forces all moduli to equal one.
At each such conjugate \(z\) we have \(|D_0(z)|=|F(z)|/5\le4/5\).
The integral norm of \(D_0(z)\) then vanishes.
A common root of \(D_0,F\) would satisfy \(z^d=1\) and either \(z^U=1\) or \(z^\ell=1\), hence \(z=1\) by coprimality.
But \(D_0(1)=g\).
Thus every root is conjugate to \(\lambda\), proving irreducibility and the stated bounds on \(\mu\).
For every positive integer \(m\), all conjugates of \(\lambda\) above \(\lambda^m\) have the same modulus as \(\lambda\).
Its uniqueness outside the unit circle implies \([\mathbb Q(\lambda):\mathbb Q(\lambda^m)]=1\) by separability, and conjugation gives the same degree assertion at every root.

<a id="period"></a>
## The least period of each component

Use a fixed embedding into \(\overline{\mathbb Q}_5\), with valuation \(v_5(5)=1\) and \(v_5(0)=+\infty\).
The reduction \(\bar P=(X^U-1)(X^\ell-1)\) has a double root at one.
All other roots are simple because \(5\nmid W\) and \(\gcd(U,\ell)=1\).
Their orders are the divisors \(u>1\) of \(U\) and the order \(\ell\).
By [the coprime factor lifting and projections of C992 v4](Yin_C_G0992_v4.md#components), including the repeated factor as in [R2833](../audits/reviews/Yin_R_G2833_v1.md#finding), each \(t^{(u)}\) is \(\mathbb Z_5\)-valued.
Every period of the sum modulo \(D\) is a period of each component by the polynomial projections in the shift.
Inversion preserves each order, so all these sequences are even.

For \(1/4<v_5(z-1)<\infty\) and any nonzero integer \(m\) we use
\[
 v_5(z^m-1)=v_5(z-1)+v_5(m).
 \tag{7}
\]
Indeed powers prime to five preserve the valuation by the geometric sum.
In the fifth power expansion the linear term \(5(z-1)\) has strictly smaller valuation than all higher terms.
Inversion preserves the valuation.

Let \(\alpha\) lie above a residue root of order \(u>1\).
There is a unique \(u\)-th root of unity \(\omega\) with the same reduction, since distinct \(u\)-th roots have distinct reductions by separability and the product factorization.
As \(u\) is odd and \(\gcd(u,d)=1\), both \(\omega^2-1\) and \(\omega^d-1\) are units at five.
Thus \(v_5(P(\omega))=v_5(-5D_0(\omega))=1\).
All factors except \(\omega-\alpha\) in \(P(\omega)\) are units, giving
\[
 v_5(P'(\alpha))=0,\qquad v_5(\alpha-\omega)=1,\qquad
 v_5(\alpha^m-1)=
 \begin{cases}
 0& u\nmid m,\\
 1+v_5(m)&u\mid m
 \end{cases}
 \quad(m\ge1)
 \tag{8}
\]
by (7) for \(\alpha/\omega\).
In particular \(uq\) is a period for \(t^{(u)}\) modulo \(D\).
For a period \(m\) of this component, multiply the differences at \(n=0,\ldots,d-1\) by the respective coefficients of \(P(X)/(X-\alpha)\) and sum.
The coefficients are integral at five and evaluation kills all other roots, yielding
\(v_5(P'(\alpha)(\alpha^m-1))\ge d\), as in [v4, (10)](Yin_C_G0992_v4.md#contact).
Thus \(uq\mid m\).

The two roots above one are an inverse pair \(\beta,\beta^{-1}\), since inversion preserves the residue and neither root is one or minus one.
Let \(e=v_5(g)\).
From \(P(1)=-5g\) and the units from all other roots,
\[
 v_5(\beta-1)=v_5(\beta^{-1}-1)=(1+e)/2.
\]
At step \(m\ge1\) the trace difference on this pair is
\[
 (\beta^m-1)(\beta^n-\beta^{-n-m}).
\]
Its valuation is \(1+e+v_5(m)+v_5(2n+m)\) by (7), with infinite valuation when \(2n+m=0\).
The last summand has minimum zero as \(n\) varies.
Hence the least period of \(t^{(1)}\) is \(5^{d-1-e}\), since \(g<5^{d-1}\).
The least common multiple of the component periods is exactly \(Wq\).

<a id="levels"></a>
## Orders forced for every lift of these traces

Let \(\mathsf E\) denote forward shift.
The [annihilation congruence of C992 v4, (8)](Yin_C_G0992_v4.md#pencil) gives \(Q(\mathsf E)t\equiv0\bmod D\), since the active set is closed under inversion and \(Q(\mathsf E)r=0\).
For each root \(\alpha\) of \(P\), write \(P(X)/(X-\alpha)=\sum_{j=0}^{d-1}c_j X^j\).
The \(c_j\) are integral at five, so
\[
 \sum_{j=0}^{d-1}c_j(Q(\mathsf E)t)_j
   =\sum_{P(\alpha')=0}Q(\alpha')\sum_{j=0}^{d-1}c_j(\alpha')^j
   =Q(\alpha)P'(\alpha)
\]
has valuation at least \(d\).
In particular
\[
 v_5(P'(\alpha))+v_5(Q(\alpha))\ge d . \tag{9}
\]
For \(5\nmid v\), the roots of \(\Phi_{v5^j}\bmod5\) have order \(v\) at every \(j\ge0\), by [the reduction in v4](Yin_C_G0992_v4.md#levels).
Thus at a simple residue root of order \(u>1\) only the factors with \(v=u\) contribute.
The valuation of \(\Phi_u(\alpha)\) is one by factoring \(\alpha^u-1\).
For \(j\ge1\) the quotient
\[
 \frac{\alpha^{u5^j}-1}{\alpha^{u5^{j-1}}-1}
            =\prod_{v\mid u}\Phi_{v5^j}(\alpha)
\]
has valuation one by (8), and only \(v=u\) contributes.
The squarefree \(Q\) has at most \(d\) such factors, at levels \(0,\ldots,d-1\).
By (9) all \(d\) are compulsory for every \(u>1\) dividing \(U\) and for \(u=\ell\).

At the double residue root, put \(t_*=(1+e)/2\).
Here \(v_5(P'(\beta))=v_5(\beta-\beta^{-1})=t_*\), \(v_5(\Phi_1(\beta))=t_*\), and \(v_5(\Phi_{5^j}(\beta))=1\) for \(j\ge1\) by (7).
Consequently (9) requires
\[
 t_*(1+\mathbf1_{\{1\in\mathcal A\}})
       +\#\{1\le j\le d-1:5^j\text{ is active}\}\ge d.
\]
For \(e=0\) this forces every pure five-power order including one.
For arbitrary \(e\) we will arrange all of them by the choice of offsets.

We can also check the depth required for the [phase and sign estimates of C992 v6](Yin_C_G0992_v6.md#statement) despite \(\mu>1\) here.
Put \(s=\lceil\log_5 d\rceil\), \(u_0=W5^s\), \(\Delta=\mathsf E^{u_0}-I\) and \(l_0=\min_{0\le n<d}v_5((\Delta^2t)_n)\).
Since \(\bar P\mid X^{u_0}-1\), \(\Delta\) maps the integral recurrence module into five times itself.
The [coefficient identity in v6, (5)](Yin_C_G0992_v6.md#depth) at any of the simple residue roots gives by (8)
\[
 2\le l_0\le v_5(P'(\alpha))+2v_5(\alpha^{u_0}-1)=2+2s .
\]
Thus \(5^{d-l_0}\gg5^d/d^2\).
The normalized sequence \(5^{-l_0}\Delta^2t\) is integral at five by the invertible recurrence and has a unit entry in every block of \(d\) consecutive indices.
The [mixed differences](Yin_C_G0992_v6.md#differences), [phase computation](Yin_C_G0992_v6.md#phase), [cubic identity](Yin_C_G0992_v6.md#cubic) and [sign argument](Yin_C_G0992_v6.md#signs) checked in [R2843](../audits/reviews/Yin_R_G2843_v1.md#finding) use this depth, \(u_0\mid T\), the recurrence and the three choices, with no further measure ceiling.
In particular the mixed difference at shifts \(T/u_0,1\) gives \(5^{d-l_0}\mid T/u_0\) on taking a starting index where the normalized sequence is a unit.
Thus the signed conclusions (1)–(2) of v6 apply with its prime-to-five part equal to \(W\) and its support size equal to \(N\).
This use of the argument replaces the depth bound that used \(\mu\le1\) there.

<a id="slices"></a>
## Splitting the actual trace on each residue class

Identify \(n\bmod T\) with \((c,x)\) modulo \(q,W\) by the Chinese remainder theorem.
Write \(U_i=U/p_i\).
The periods just proved show that for fixed \(c\), \(A_i^*(n)\bmod D\) depends only on \(x\bmod U_i\ell\), and \(B_i^*(n)\bmod D\) only on \(x\bmod U\).
The component traces are even under simultaneous negation of the coordinates.
The opposite offsets in the two summands of (D) cancel modulo \(D\), giving \(r_n\equiv t_n\bmod D\).
At \(n=0\) the two traces are cardinalities between zero and \(d<D/2\), so \(s_0=0\) gives \(r_0=d\).
The equality of choices at \(c,-c\) gives \(r_{-n}=r_n\).
Since \(|r_n|\le D-1\), its difference from \(c_D(t_n)\) is a multiple of \(D\) of modulus less than \(2D\).
Thus \(r_n\) lies among the three permitted representatives.
The least period of \(r\) is \(T\) since any period would descend to a period of the residues.

On a fixed slice, extend each of its two summands by zero to the other slices.
The first extension has period \(qU_i\ell=T/p_i\), and the second has period \(qU=T/\ell\).
A sequence with a period \(m\mid T\) has Fourier support in \(\boldsymbol\mu_m\) by translation of its defining sum.
Adding over slices gives (E) at every five-power level.
Since \(W\) is squarefree, the orders on the right of (E) are exactly those in (F).

To see how an offset changes the support we use one more property of these traces.
Modulo five the sum over the complete \(v\)-th roots of unity for \(v\mid W\) is \(v\mathbf1_{\{v\mid n\}}\) after taking \(n\)-th powers, by the geometric sum.
The component of order one includes both occurrences of one.
Removing the orders divisible by \(p_i\) from the \(U\)-th roots leaves exactly the \(U_i\)-th roots.
Thus, on every slice,
\[
 \begin{aligned}
 A_i^*(n)&\equiv U_i\mathbf1_{\{U_i\mid x\}}+
                          \ell\mathbf1_{\{\ell\mid x\}}\pmod5,\\
 B_i^*(n)&\equiv U\mathbf1_{\{U\mid x\}}-
                          U_i\mathbf1_{\{U_i\mid x\}}\pmod5.
 \end{aligned} \tag{10}
\]

<a id="offsets"></a>
## Changes at an opposite pair of slices

Fix \(c\ne0\bmod q\) and use the same \(i\) on \(c,-c\).
These slices are distinct since \(q\) is odd.
Let \(s\) run modulo \(D\) and put \(z=(D-1)/2-s\bmod D\).
On the slice \(c\), changing \(s\) to \(s+1\) changes \(r_n/D\) by
\[
 f_z(x)=\mathbf1_{\{B_i^*(n)\equiv-z\bmod D\}}
                -\mathbf1_{\{A_i^*(n)\equiv z\bmod D\}} . \tag{11}
\]
Indeed the first centered summand increases by one except for a subtraction of \(D\) at its upper endpoint.
The second decreases by one except for an addition of \(D\) at its lower endpoint.
On the opposite slice the change is \(f_z(-x)\) by evenness.

Write the multiplier in the transform as \(\xi^n=\gamma^c\eta^x\), with \(\gamma\in\boldsymbol\mu_q\) and \(\eta\in\boldsymbol\mu_W\), so \(\xi=\gamma\eta\).
The change in \(b_\xi\) from this pair is
\[
 \frac2q\Re\left(\gamma^c\frac1W\sum_{x\bmod W} f_z(x)\eta^x\right).
 \tag{12}
\]
For each \(0\le j\le d-1\) take \(\gamma\) of order \(5^j\).
In particular \(\Re\gamma^c\ne0\), since a purely imaginary unit has order four.

First take \(\eta\) of order \(\ell u\) with \(1<u<U\), \(u\mid U\).
Choose \(i\) with \(p_i\nmid u\), so \(u\mid U_i\).
In (11) the first indicator has zero coefficient at \(\eta\) since it is independent of \(x\bmod\ell\).
Sum the second indicators over \(z\equiv U_i+\ell\bmod5\).
By (10) the resulting function of the two coordinates modulo \(U_i,\ell\) is the indicator that both coordinates are zero, with the additional indicator that both are nonzero if \(U_i+\ell\equiv0\bmod5\).
Indeed the two single nonzero summands in (10) are units modulo five and neither equals their sum modulo five.
The character is nontrivial on each coordinate and trivial on the omitted \(p_i\)-coordinate.
Its sum over the nonzero elements of either coordinate group is \(-1\).
Thus the summed coefficient of \(f_z\) is \(-1/(U_i\ell)\) or \(-2/(U_i\ell)\), real and nonzero.

For \(\eta=1\) take any \(i\) and sum (11) over \(z\equiv0\bmod5\).
The first indicator after summation has mean at least \(1-1/U_i\), since \(B_i^*\) vanishes modulo five whenever \(U_i\nmid x\).
The second has mean at most \(1-1/U_i-1/\ell+2/(U_i\ell)\), by the two possible simultaneous cases in (10).
The difference is at least \((1-2/U_i)/\ell>0\) for \(k\ge2\).

In both cases the corresponding sum of (12) is nonzero.
Hence for the given pair of slices and target \(\xi\) some two consecutive offsets give distinct real coefficients at \(\xi\).
This statement allows the successful offsets to depend on the pair and on the target.

<a id="simultaneous"></a>
## Choosing the offsets simultaneously at every level

The [compulsory orders](#levels) already include \(5^j u\) for \(u>1\) dividing \(U\) and for \(u=\ell\).
For each level \(0\le j\le d-1\) and each \(v\) in the following set take one target \(\xi\) of order \(5^jv\), including the pure five-power orders even when compulsory.
The set is
\[
 \{1\}\cup\{\ell u:u\mid U,\ 1<u<U\}.
\]
The number of targets is \(m_0=d(2^k-1)\le d^2\) since \(2^k\le U\).
There are \((q-1)/2\) opposite pairs of nonzero slices.
Reserve disjoint groups of \(m_0\) pairs for each target, using \(m_0^2\le d^4=o(q)\) pairs in all.

For each pair in a group use the index and two offsets from (12) for its own target.
Order those two choices so that the change at this target is strictly positive.
Arrange the pairs in that group in any fixed order.
Choose an integer \(a\in\{0,\ldots,m_0\}\) and make the second choice on the first \(a\) pairs and the first choice on the rest.
With all other choices fixed the full coefficient at this target strictly increases with \(a\), so at most one value gives zero.

Fix arbitrarily all choices outside the reserved groups subject to (D).
Among the \((m_0+1)^{m_0}\) vectors of group choices, at most a fraction \(1/(m_0+1)\) fail at any one specified target by fixing the other coordinates.
The union of all failures has fraction at most \(m_0/(m_0+1)<1\).
Thus every choice outside the groups admits a simultaneous completion.
Cyclotomic irreducibility extends each nonvanishing coefficient to its complete primitive orbit.
Together with (E) this proves (F).

<a id="distribution"></a>
## Counting the points on arbitrary grids

At level \(j\) in (F) there are \(\varphi(5^j)(W-\varphi(W))\) points by summing \(\varphi(u)\) over proper divisors of \(W\).
Summing over \(j\) gives \(N=q(W-\varphi(W))\).
Write \(\sigma=\sum_{p\mid W}1/p\) over primes.
Then \((k+1)/(2y)\le\sigma\le(k+1)/y=o(1)\) and
\[
 1-e^{-\sigma}\le1-\varphi(W)/W\le\sigma .
\]
This gives \(N\asymp kT/y\).
Every active order divides some \(T/p\) for \(p\mid W\) prime and therefore contributes at most \(T/y\) points.

For any \(m\ge1\) put \(m'=\gcd(m,T)\).
The intersection with \(\boldsymbol\mu_m\) is exactly the intersection with \(\boldsymbol\mu_{m'}\).
If \(W\nmid m'\), then \(m'\le T/y\) and the desired ratio is \(O(1/k)\).
If \(W\mid m'\), the intersection of \(\boldsymbol\mu_{m'}\) with each \(\boldsymbol\mu_{T/p}\) has \(m'/p\) elements since \(W\) is squarefree.
Thus (E) bounds the count by \(m'\sigma\), proving (G).

<a id="cost"></a>
## Large cost for some lifts with the prescribed support

Fix \(i(0)=1\) and \(s_0=0\) on the zero slice and use the first offset on every reserved pair.
On each of the remaining \((q-1)/2-m_0^2\) nonzero pairs choose two consecutive offsets with a nonzero change, using (12) at the target \(\xi=1\).
We use a single index for both choices on each pair.
In this argument a pair is indexed by \(1\le c\le(q-1)/2\).
Outside the zeros of \(P\) consider the rational function
\[
 Z_r=HL/A=L/P=(H(\partial P-gP)/P-Y)/D .
\]
Changing only pair \(c\) from its first offset to its second changes \(Z_r\) by the polynomial
\[
 F_c(X)=\sum_{\substack{1\le n<T\\n\equiv\pm c\bmod q}}
                          \frac{r_n^{(2)}-r_n^{(1)}}D X^n .
\]
The end coefficients of \(Y\) are fixed.
By (11) this polynomial has at most \(2W\) nonzero coefficients, each \(1\) or \(-1\), and is nonzero by the change at the target.
Different pairs use disjoint sets of indices and each \(F_c\) is independent of every other choice.

For \(t>0\) put \(\log^-t=\max(0,-\log t)\).
By the root formula \(m(F_c)\ge0\), including a possible zero at zero.
Thus
\[
 \int\log^-|F_c|\,d\nu\le \int\log^+|F_c|\,d\nu\le\log(2W).
\]
Since \(W\le d^2\) and \(\log q=(d-1)\log5\), the proportion of the circle with \(|F_c|<q^{-1/4}\) is \(O(\log d/d)\) uniformly in \(c\).
There are at least \(q/4\) free pairs eventually, and the mean number failing the threshold is \(O(q\log d/d)\).
Hence the set with more than \(q/8\) failures has measure \(o(1)\).
On its complement at least \(q/8\) free pairs satisfy \(|F_c|\ge q^{-1/4}\).

Give the two choices on each free pair equal probability, independently between pairs.
At a fixed point of this set away from the poles,
\[
 Z_r=Z_0+\tfrac12\sum_c \epsilon_c F_c,\qquad
 V_*=\mathbb E|Z_r|^2=|Z_0|^2+\tfrac14\sum_c|F_c|^2\ge q^{1/2}/32,
\]
where \(Z_0\) is the mean and the \(\epsilon_c\) are independent uniform signs.
Multiplication by one additional independent uniform sign leaves the modulus unchanged and gives independent signs on all terms including the constant.
For coefficients \(a_i\) equal to \(Z_0\) and the \(F_c/2\), expansion gives
\[
 \mathbb E|Z_r|^4
   =V_*^2+4\sum_{i<j}(\Re(a_i\overline{a_j}))^2\le3V_*^2 .
\]
In the mean of \(|Z_r|^2\) the part below \(V_*/2\) contributes at most \(V_*/2\).
By Cauchy–Schwarz the remaining part contributes at most
\(\sqrt3 V_*\Pr(|Z_r|^2\ge V_*/2)^{1/2}\).
The probability is therefore at least \(1/12\).
Averaging over the circle gives a fixed choice on the free pairs with \(|Z_r|\ge q^{1/4}/8\) on a set of measure at least \(1/24\) for all sufficiently large parameters.

Now complete the reserved groups to attain (F).
Any change of their offsets at the fixed indices alters \(Z_r\) on the circle by at most \(4Wm_0^2\), since each pair contains \(2W\) terms and each \(|r_n|/D<1\).
This bound is \(O(d^6)=o(q^{1/4})\).
Hence on the same set the completed choice satisfies \(|Z_r|\ge q^{1/4}/16\) eventually.
As \(|H|\le2\) and \(m(A)=\mu\),
\[
 h=\mu+\int\log^+|L/A|\,d\nu
       \ge\mu+\tfrac1{24}\log(q^{1/4}/32)\gg d .
\]

Take \(M=T/p_1\).
Every point of this grid is active by (F).
Moreover \(E\le\log d\) by integrality of the nonzero discriminant, and \(d(1+\log d)=o(M)\) since \(M\ge q\).
By (G), \(J/M=O(k)\) and \(k\le\log d/\log2=o(d)\).
Applying (A) with \(\rho=1\) gives \(b\gg d\).
By (1), \(\mu<2\) and \(\delta\to0\), the same lift has \(\mathcal E_\delta\gg d\).
Conversely \(|Y|/D\le d/D+T-1\) on the circle for all lifts (D).
Thus \(m(S_\delta)\le\log(2|1+i\delta|+d/D+T)=O(d)\), since \(T=Wq\) and \(W\le d^2\).
Equation (1) gives \(b,\mathcal E_\delta=O(d)\), and (A) gives \(h=O(d)\) whenever (F) holds.
The random choices and the subsequent completion establish the claimed simultaneous existence.

<a id="limits"></a>
## Why the reduction excludes shrinking measures

Consider any monic irreducible integer polynomial \(P_0\) of positive measure with \(P_0\equiv F=(X^U-1)(X^\ell-1)\bmod5\).
Its degree is \(d=U+\ell\) and it has no torsion root, so \(P_0,F\) are coprime.
Write \(F=P_0+5R_0\) with \(R_0\) integral.
In the product over the \(d\) roots of \(P_0\) the values \(F(\alpha)\) equal \(5R_0(\alpha)\).
The product of the \(R_0(\alpha)\) is a nonzero integer by the multiplication determinant on \(\mathbb Z[X]/(P_0)\), as in [C992 v2](Yin_C_G0992_v2.md#period).
Consequently
\[
 5^d\le|\operatorname{Res}(P_0,F)|
     \le\prod_{P_0(\alpha)=0}4\max(1,|\alpha|)^{U+\ell}
     =4^d\exp(d\,m(P_0)).
\]
This proves \(m(P_0)\ge\log(5/4)\) even though \(F\) has a repeated root at one.

The family (C) has the actual integral recurrence, least period, degree under powers and three choices used in the trace pencil.
Its measure ceiling here is two, and its measures exceed \(\log5\), so these polynomials cannot be strict records since the constant polynomial two is already a competitor.
The construction rules out forcing a dominant primitive orbit from those bounded-measure hypotheses alone.
It leaves open the existence of diffuse support with small cost on shrinking records.
The high cost of the selected lifts supplies no lower bound of order \(d\) for the other choices.
On shrinking records (B) allows many distinct prime-to-five parts.
The lower bound on their number used the additional hypothesis \(\varphi(W)/W\ge c>0\).

Take \(D=5^d\), the least period and the three choices on shrinking strict records.
A further test is whether the lower bound
\[
 \int\log^+\left|\sum_{n=0}^{T-1}(r_n/D)X^n\right|\,d\nu\gg_\rho d
\]
holds uniformly when \(|\mathcal A\cap\boldsymbol\mu_M|\ge\rho M\) and \(N/M=o(d)\) along the sequence for some \(M\ge2\) depending on the input and fixed \(\rho>0\).
Indeed the polynomial in the integral equals
\(H(L/A+g/D-(\partial P-gP)/(DP))\).
Using \(|H|\le2\) and [the circle estimate of v1, (10)](Yin_C_G0992_v1.md#circle) with auxiliary parameter one gives an upper bound \(h+O(1)\) for this integral.
To see this, the factor \(\sqrt{1+|(\partial P-gP)/P|^2/D^2}\) has logarithmic mean at most \(\log(1+g/D)\), and a constant times its product with \(\max(1,|L/A|)\) majorizes the polynomial in modulus.
The proposed lower bound would give \(h\gg_\rho d\) and then \(b\gg_\rho d\) by (A) and \(J\ll N\).
This would exclude \(b=o(x)\) in that range since (B) would also imply \(x\ll_\rho N/M=o(d)\).
The proof of large cost above uses the freedom to choose the offsets and leaves this uniform estimate unresolved.

## Assessment history

### Decision diffuse-support

| Field | Value |
| --- | --- |
| date | 2026-12-30T10:17 |
| status | proved |
| reason | I adopt (A) through (G) and the additional cost and reduction estimates after R2848. I checked the normalization with the ratio of the two scales, the double residual root, the choice of opposite slices and simultaneous activation at all primary levels. The high cost is proved for some lifts in this example. Its full reduction keeps the input measure away from zero. It gives no low-cost construction for a shrinking sequence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C992 v8](#statement) | A quantitative estimate for the scale of a full grid and an explicit family with many active orders and a genuine trace recurrence. |
| argument | [Reduced derivative](#samples) | Bounds with the ratio of the degree scale to the grid scale. |
| argument | [Root counts](#loads) | Normalized estimates of the loads on the cells. |
| argument | [Grid estimates](#averaging) | Variable radii, interpolation and the count of orders. |
| argument | [Salem polynomial](#salem) | Interlacing signs, root locations and irreducibility. |
| argument | [Period](#period) | Least period including the two roots above one. |
| argument | [Primary frequencies](#levels) | Levels forced by simple residue components. |
| argument | [Partial traces](#slices) | Symmetric representatives with opposite offsets. |
| argument | [Changing the offsets](#offsets) | Activation of each specified projection. |
| argument | [All levels](#simultaneous) | Simultaneous selection by disjoint slice pairs. |
| argument | [Distribution](#distribution) | Exact density and comparison with all grids. |
| argument | [Cost of a lift](#cost) | Randomization on the free pairs and consequences for some choices. |
| argument | [Scope](#limits) | Positive measure forced by the prescribed reduction. |
| dependency | [C992 v1](Yin_C_G0992_v1.md#statement) | Trace pencil and expansion. |
| dependency | [C992 v1](Yin_C_G0992_v1.md#matrix) | Cyclic shift determinant. |
| dependency | [C992 v1](Yin_C_G0992_v1.md#circle) | Comparison at the stated displacement. |
| dependency | [C992 v1](Yin_C_G0992_v1.md#period) | Integral recurrence. |
| dependency | [C992 v1](Yin_C_G0992_v1.md#division) | Surviving poles. |
| dependency | [C992 v2](Yin_C_G0992_v2.md#loss) | Three derivatives and the polar height estimate. |
| dependency | [C992 v2](Yin_C_G0992_v2.md#grid) | Integral division at grid points. |
| dependency | [C992 v2](Yin_C_G0992_v2.md#period) | Period product. |
| dependency | [C992 v3](Yin_C_G0992_v3.md#comparison) | Positive part of the logarithm. |
| dependency | [C992 v3](Yin_C_G0992_v3.md#poisson) | Single-root kernel and positivity. |
| dependency | [C992 v3](Yin_C_G0992_v3.md#larger) | Difference of the radial errors. |
| dependency | [C992 v3](Yin_C_G0992_v3.md#blocks) | Partition into blocks. |
| dependency | [C992 v3](Yin_C_G0992_v3.md#sampling) | Sampling and averaging. |
| dependency | [C992 v4](Yin_C_G0992_v4.md#components) | Primary decomposition at five. |
| dependency | [C992 v4](Yin_C_G0992_v4.md#contact) | Period criterion at a single root. |
| dependency | [C992 v4](Yin_C_G0992_v4.md#pencil) | Power sum recurrence and Fourier expansion. |
| dependency | [C992 v4](Yin_C_G0992_v4.md#levels) | Forced frequencies. |
| dependency | [C992 v5](Yin_C_G0992_v5.md#reduction) | Degree and measure after division. |
| dependency | [C992 v5](Yin_C_G0992_v5.md#discriminant) | Discriminant estimate. |
| dependency | [C992 v5](Yin_C_G0992_v5.md#cyclotomic) | Variation of the cyclotomic factor. |
| dependency | [C992 v5](Yin_C_G0992_v5.md#clusters) | Counts of roots at a fixed scale. |
| dependency | [C992 v5](Yin_C_G0992_v5.md#periods) | Residual degree and modulus. |
| dependency | [C345 v934](Yin_C_G0345_v934.md#variance) | Arc count with all numerators. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Input hypotheses for shrinking records. |
| dependency | [C992 v6](Yin_C_G0992_v6.md#depth) | First nonzero second difference. |
| dependency | [C992 v6](Yin_C_G0992_v6.md#differences) | Mixed differences. |
| dependency | [C992 v6](Yin_C_G0992_v6.md#phase) | Character orthogonality. |
| dependency | [C992 v6](Yin_C_G0992_v6.md#cubic) | Three permitted choices. |
| dependency | [C992 v6](Yin_C_G0992_v6.md#signs) | Signed samples. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total measure. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen with circle zeros. |
| dependency | [San20](../audits/literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Fourier convention. |
| dependency | [Mil22](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) | Complete primitive orbit. |
| dependency | [C992 v6](Yin_C_G0992_v6.md#model) | Elementary product argument for the prime choices. |
| support | [C904 v269](Yin_C_G0904_v269.md#arbitrary-jets) | Origin of the sign test. |
| support | [Sut21](../audits/literature/Sut21/Yin_U001.md#sut21-u001) | Prime reciprocal sum. |
| support | [R2843](../audits/reviews/Yin_R_G2843_v1.md#finding) | Review of the phase and sign estimates. |
| support | [R2834](../audits/reviews/Yin_R_G2834_v1.md#finding) | Review of the grid comparison. |
| review | [R2848](../audits/reviews/Yin_R_G2848_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-diffuse-support)
