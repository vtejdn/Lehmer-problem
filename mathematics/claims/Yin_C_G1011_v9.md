---
author: Yin
---

# Exceptional roots in integral finite free products near four

<a id="origin"></a>
## Concentration and the two input spectra

On 31 December 2026 UTC I developed this project deduction as a delegated proof writer for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [finite multiplication construction](../strategies/Yin_S_G0075.md#mechanism) seeks a small positive exterior contribution to the whole reciprocal lift.
For two positive rank fractions [C1011 v4](Yin_C_G1011_v4.md#statement) forces one of the inputs to concentrate at a positive integer.
The number of exceptions can still grow.
I compare the divisibility of minors of translated coefficients with the distribution of zeros of a high derivative.
When the other input has few distinct roots, a correction for sampling without replacement gives a different way to use the prime distribution in [C1011 v6](Yin_C_G1011_v6.md#distribution).

<a id="statement"></a>
## A uniform separation and necessary conditions for approaching four

Let \(P,Q\) be monic integer polynomials of degree \(n\ge1\) with nonnegative real root lists \(a,b\), counted with multiplicity.
Write \(A_j=e_j(a)\), \(B_j=e_j(b)\) for the ordinary elementary symmetric functions, with \(A_0=B_0=1\).
Use [MSS15, arXiv v2, Definition 1.4, p. 3, (4)](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions) and put
\[
 F(X)=(P\boxtimes_n Q)(X)=\sum_{j=0}^n(-1)^j\frac{A_jB_j}{\binom nj}X^{n-j},
 \qquad \rho=\max\{x:F(x)=0\}.
\]
The roots of \(F\) are real and nonnegative by [C1011 v4](Yin_C_G1011_v4.md#bounds).
An input is scalar if all its roots coincide.
Its rank is the number of positive roots with multiplicity.
All logarithms are natural.

**Separation when one input has few distinct roots.**
For every \(0<\delta\le1\) and positive integer \(D\) there is an \(\epsilon>0\) with the following property.
Suppose both inputs are nonscalar and have rank at least \(\delta n\), and \(F\in\mathbb Z[X]\).
If at least one input has at most \(D\) distinct roots, then
\[
                     \rho\le4\quad\text{or}\quad\rho\ge4+\epsilon.       \tag{1}
\]
In particular, under the same rank, nonscalarity and integrality assumptions, if \(n\to\infty\), \(\rho\le4+o(1)\) and one input has \(n-o(n)\) roots at a fixed integer \(c\ge2\), then eventually \(\rho\le4\).

**Necessary conditions without a bound on the number of distinct roots.**
Keep the same rank, nonscalarity and integrality assumptions and suppose \(4<\rho\to4\).
Then \(n\to\infty\) and both numbers of distinct roots tend to infinity.
At each index interchange the inputs if needed to have
\[
  k=n-\operatorname{ord}_1P\le l=n-\operatorname{ord}_1Q,\qquad
  \mu=\frac1n\sum_i b_i,\qquad V=\frac1n\sum_i(b_i-\mu)^2 .
\]
Then
\[
       k\to\infty,\qquad k=o(n),\qquad k=o(l),\qquad nV/k\to\infty.       \tag{2}
\]
For every subsequential weak limit \(\nu\) of the empirical laws of \(b\), pass further so that \(\max_i a_i\to a_*\).
Then \(a_*\ge4\), the law \(\nu\) is purely atomic on \([0,4]\), and
\[
          (a_*-1)\int\frac{x}{4-x}\,d\nu(x)\le1 .                       \tag{3}
\]
If \(\nu\) has no atom at zero, it is the point mass at one, \(l=o(n)\) on that subsequence and both input maxima tend to four there.
If it has exactly the atoms zero and \(\beta>0\), with mass \(\gamma\) at \(\beta\), then \(\beta\in\{1,2,3\}\) and \(\gamma\le(4-\beta)/(3\beta)\).

**An arithmetic restriction at any positive integer.**
Keep the monic integral inputs with nonnegative real roots and use \(\mu,V\) for the mean and variance of the second list as above, with no ordering of the lists.
Suppose both lists are uniformly bounded, \(F\in\mathbb Z[X]\), \(\mu\) is bounded below by a positive constant, and
\[
     k=n-\operatorname{ord}_c P\to\infty,\qquad k=o(n),\qquad
     nV/k\to\infty
\]
for a fixed positive integer \(c\).
Put \(N=n/k\), \(J=\lfloor9k/8\rfloor\).
For each prime \(p>4k\) dividing \(\binom nk\), let
\[
 t_p=n\bmod p,\qquad e_p=v_p\binom nk,\qquad
 h_p=\#\{i:t_p<i\le J,\ p\mid A_i\}.
\]
Here \(v_p(p)=1\) and residues are least nonnegative residues.
Then
\[
 \boxed{\quad
     \liminf \frac{\sum_{p>4k,\ p\mid\binom nk} e_p(\log p) h_p}
                      {k^2\log N}>0 .
 \quad}                                                               \tag{4}
\]
For every fixed finite set, a positive proportion of the \(k\) exceptions in \(a\) must lie outside it, in the sense of a strictly positive limit inferior.
Also, the number of distinct entries in \(b\) must tend to infinity.
The first exclusion follows from a zero count for \(A_i\bmod p\).
The second uses a correction for sampling distinct labels and primes at which the positive multiplicities of \(Q\) are constrained.
In particular (4) and the first exclusion apply in (2) with \(c=1\).

<a id="inputs"></a>
## Bounds, repeated roots and a single large entry

Use the [permutation formula, monotonicity and inequalities (5) of C1011 v4](Yin_C_G1011_v4.md#bounds), interchanging the lists for the rank ordering there.
With \(\bar a=n^{-1}\sum_i a_i\), these give
\[
 F(X)=\mathbb E_\pi\prod_i(X-a_i b_{\pi(i)}),\qquad
 \rho\ge a_i\mu,\qquad \rho\ge b_i\bar a .                              \tag{5}
\]
The permutation \(\pi\) is uniform.
Each mean is at least the rank fraction because the product of the positive roots is a positive integer.
Thus in the setting of (1) with \(\rho\le4+o(1)\) the two lists stay bounded.
Under these bounds, for \(n-\operatorname{ord}_cP=k=o(n)\) with fixed \(c>0\), we have \(\bar a\to c\) and \(\max_i b_i\le4/c+o(1)\).

We use two finiteness consequences.
Monic rational factors of monic integer polynomials are integral by [Hun74, Lemma III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products), applied after clearing each factor to a primitive polynomial.
In a bounded list a bounded number of distinct roots therefore restricts all entries to a fixed finite set, since the product over the distinct roots is monic integral with bounded degree and coefficients.
The same conclusion holds when all roots lie in a fixed interval of length less than four.
Indeed [the determinant bound of C1003 v4](Yin_C_G1003_v4.md#edge) gives \(1\le(2\sqrt s)^s r^{s(s-1)/2}\) for the \(s\) distinct roots in an interval of length \(4r\) with \(0<r<1\).
This bounds \(s\).
In particular \(c\ge2\) above forces a finite set for \(b\).

If \(b\) has a fixed finite set of possible values and \(k\) stays bounded, (5) leaves at least \((v_\beta-k)_+\) copies of \(c\beta\) in \(F\) for each value \(\beta\) of multiplicity \(v_\beta\) in \(b\).
Here \(x_+=\max(x,0)\).
The product of the corresponding monic linear factors is integral, by grouping conjugates of equal multiplicity and scaling their roots by the integer \(c\).
The monic quotient is integral by division and has degree at most \(k\) times the size of the set.
If \(\rho\le4+o(1)\), its possible coefficients form a finite set.
Thus \(\rho\le4\) eventually.

For the comparison giving (3), averaging two entries of \(a\) cannot increase \(\rho\).
By separate affinity and symmetry in these entries, the original polynomial is the averaged one minus one quarter of their squared difference times their mixed coefficient.
At the largest root of the averaged polynomial the mixed coefficient is nonnegative.
Indeed replace both entries by \(-T\), use monotonicity for real parameters from [C1011 v4](Yin_C_G1011_v4.md#bounds), divide the resulting nonnegative value by \(T^2\) and send \(T\to\infty\).
This proves the comparison by monicity.
Repeatedly averaging a largest and a smallest entry in any selected sublist takes that sublist to its mean, since the sum of squared deviations decreases by half the squared range at each step.
The largest root bound passes to the limit by continuity, or by taking limits of the ordered bounded roots.

Keep \(a_{\max}=\max_i a_i\) and average the others to \(c_n\to c>0\).
For fixed \(X>4\), the resulting polynomial is eventually positive there and equals
\[
 c_n^n Q(X/c_n)
   \left(1-\frac{a_{\max}-c_n}{n}\sum_i\frac{b_i}{X-c_nb_i}\right).
\]
The prefactor is positive eventually by (5).
On a subsequence with \(a_{\max}\to a_*>c\) and empirical law of \(b\) tending to \(\nu\), the denominators are bounded away from zero at this \(X\).
Take the limit and then increase the nonnegative integrand by letting \(X\downarrow4\).
This gives
\[
                (a_*-c)\int\frac{x}{4-cx}\,d\nu(x)\le1.                \tag{6}
\]
The endpoint value of the integrand is infinite.
For \(c=1\), [C1011 v4, (7)–(8)](Yin_C_G1011_v4.md#integral) decomposes this integral input law into atoms and a multiple of the arcsine probability on \([0,4]\).
The latter has infinite integral in (6), so its coefficient vanishes.

<a id="bounded"></a>
## Bounded numbers of exceptions

Assume \(n\to\infty\), \(1\le k=n-\operatorname{ord}_cP=O(1)\), \(c\) a fixed positive integer, \(F\) integral and \(\rho\le4+o(1)\) with both rank fractions bounded below.
We prove \(\rho\le4\) eventually.
It suffices to argue on subsequences with fixed \(k\) and fixed exceptional entries, since the exceptional polynomial \(P/(X-c)^{n-k}\) is monic integral of bounded degree with bounded roots.
Write \(d_1,\ldots,d_k\) for the exceptional entries minus \(c\) and \(d=(d_1,\ldots,d_k)\).
Their elementary symmetric functions are integers and \(e_k(d)\ne0\).
Use \((x)_j=\prod_{h=0}^{j-1}(x-h)\) with \((x)_0=1\).
Expanding each entry about \(c\) in a uniformly chosen subset of \(i\) labels gives
\[
  \frac{A_i}{\binom ni}
    =\frac{c^{i-k}}{(n)_k} C_i(n),\qquad
  C_i(X)=\sum_{r=0}^k e_r(d)c^{k-r}(i)_r(X-r)_{k-r}.                  \tag{7}
\]
Indeed \(r\) prescribed labels occur together with probability \((i)_r/(n)_r\).

First let \(k\ge2\).
For each \(0\le t<k\), \(C_i(t)\) is a polynomial of degree \(k\) in \(i\) with leading coefficient \(e_k(d)\).
Fix \(j_0\ge k\) beyond all their nonnegative integer zeros.
Fix \(m>j_0\).
For \(j_0\le i\le2m\), integrality implies
\[
                 (n)_k\mid c^{i-k}C_i(n)B_i
\]
for all large \(n\).
The greatest common divisor of \((n)_k\) with \(c^{i-k}C_i(n)\) divides the fixed nonzero integer
\(\prod_{0\le t<k} c^{i-k} C_i(t)\), since \(C_i(n)\equiv C_i(t)\pmod{n-t}\).
Multiplying the absolute values of these fixed integers over \(i\) gives a constant \(K\).
Hence \(D_n=(n)_k/\gcd((n)_k,K)\gg n^k\) divides all the \(B_i\) in this range.

Put \(s_h=\sum_i b_i^h\) and \(U(z)=\prod_i(1-b_i z)\).
The series \(-U'/U=\sum_{h\ge0}s_{h+1}z^h\) has integer coefficients by division at zero.
Modulo \(D_n\), through degree \(2m-2\), it agrees with \(-U_0'/U_0\) for the truncation \(U_0\) through degree \(j_0-1\).
Thus the columns of \((s_{i+j+1})_{0\le i,j<m}\) with \(j\ge j_0\) satisfy the recurrence from \(U_0\) modulo \(D_n\).
Subtract the indicated combinations of earlier columns in descending order of \(j\).
The determinant is divisible by \(D_n^{m-j_0}\).
It is \(O_m(n^m)\) by boundedness.
Choose \(m\) with \(k(m-j_0)>m\), so the determinant vanishes eventually.
The matrix is the sum of the outer products of \((1,b_i,\ldots,b_i^{m-1})^{\mathsf T}\) with themselves weighted by \(b_i\).
Any \(m\) distinct positive entries would span by polynomial interpolation.
Thus the number of distinct entries in \(b\) is bounded, as required by the [repeated root argument](#inputs).

For \(k=1\), the same finiteness argument already covers \(c\ge2\).
For \(c=1\) the exceptional entry is a nonnegative integer.
If it is zero, \(F=XQ'/n\) and [C1011 v5](Yin_C_G1011_v5.md#statement) applies with order one since \(Q'/n\) is integral and \(\max b_i\le4+o(1)\).
Otherwise \(d_1>0\).
Let \(\nu_n\) be the empirical probability of \(b\).
The identity
\[
                  F(X)/Q(X)=1-d_1\int\frac{x}{X-x}\,d\nu_n(x)
\]
and formal division at infinity give \(d_1\int xW(x)\,d\nu_n(x)\in\mathbb Z\) for every \(W\in\mathbb Z[X]\).
Along a weakly convergent subsequence the limit \(\nu\) is purely atomic by (6), and the same integer condition holds in the limit.

Use the [simultaneous approximation argument of C1003 v5](Yin_C_G1003_v5.md#support) with the weight \(x\).
Put \(H_0=2,\ H_1=X,\ H_{j+1}=XH_j-H_{j-1}\), so \(H_j(2\cos\theta)=2\cos(j\theta)\).
Select finitely many atoms leaving mass less than \(1/(32d_1)\).
There is \(j\ge1\) for which \(W(x)=2-H_j(x-2)\) is less than \(1/(8d_1)\) at all selected atoms.
Indeed represent each \(x-2\) by \(2\cos\theta\) and put two of sufficiently many successive multiples of the vector of angles modulo \(2\pi\) in the same small cube.
Their index difference works.
Since \(0\le W\le4\) on \([0,4]\), the integer \(d_1\int xW\,d\nu\) is nonnegative and below one.
It vanishes, and \(d_1\int xW^2\,d\nu_n\) is a nonnegative integer tending to zero.
Eventually all positive \(b_i\) are roots of this fixed nonzero \(W\).
This gives the required finiteness on every such subsequence and finishes the bounded case.

<a id="matrix"></a>
## Divisibility and size of translated coefficients

We now work under the arithmetic hypotheses of (4).
For \(p>4k\) in its sum, \(t=t_p<k\) and \(e_p=v_p(n-t)\).
Indeed the factors of \((n)_k\) include just this one multiple of \(p\), and \(k!\) is prime to \(p\).
For \(t<i\le J\) we also have \(v_p\binom ni=e_p\).

The total log weight satisfies
\[
                    \sum_{p>4k,\ p\mid\binom nk}e_p\log p
                               =(1+o(1))k\log N .                       \tag{8}
\]
In fact \(N^k\le\binom nk\le(\exp(1)N)^k\) by the product formula and integral comparison for \(\log(k!)\).
At each prime power the factorial floor difference is at most one, so each prime contributes at most \(\log n\).
The [elementary prime count of C1003 v4](Yin_C_G1003_v4.md#large) bounds the loss through \(4k\) by \(O(k\log n/\log k)=o(k\log N)\), since \(\log n=\log k+\log N\).

Suppose (4) fails and take a subsequence on which the displayed fraction there tends to zero.
There are integers \(L\to\infty\) with \(L=o(k)\) and
\[
                \sum_{p>4k,\ p\mid\binom nk}e_p(\log p)h_p
                              =o(Lk\log N).
\]
For example, writing that fraction as \(\eta_n\), take \(L=\lceil k\sqrt{\eta_n}+\sqrt k\rceil\).
Choose integers \(u,v\) with \(1\le u\le N^{1/4}\) and \(|u\mu-v|\ll N^{-1/4}\) by partitioning the unit interval into \(\lfloor N^{1/4}\rfloor\) equal intervals and comparing the fractional parts of the first \(\lfloor N^{1/4}\rfloor+1\) multiples of \(\mu\), starting with zero.
Consider the integer matrix with \(0\le r<L,\ k\le j\le J\) given by
\[
 \begin{aligned}
 M_{rj}
 &= [w^r]e_j\bigl(v-u(1+w)b_i,\ 1\le i\le n\bigr)\\
 &=\sum_{i=0}^j\binom ir(-u)^i B_i\binom{n-i}{j-i}v^{j-i}.
 \end{aligned}                                                         \tag{9}
\]
For \(i\le t\), \(\binom{n-i}{j-i}\) is divisible by \(p^{e_p}\), since \(j>t\), \(j<p\) and the numerator contains \(n-t\).
For \(t<i\le J\), [integrality of the convolution coefficients](../audits/literature/MSS15/Yin_U001.md#rationality-divisibility-and-denominators) forces \(p^{e_p}\mid B_i\) unless \(p\mid A_i\).
Consequently \(M\) is a sum of at most \(h_p\) integer outer products and a matrix divisible by \(p^{e_p}\).
The outer product for \(i\) separates \(\binom ir\) from all factors depending on \(j\), with zero entries for \(j<i\).
By column multilinearity every square minor of size \(L\) is divisible by \(p^{e_p(L-h_p)_+}\).
Indeed taking more than \(h_p\) columns from the sum of outer products gives zero over the rationals.
By (8) every nonzero such minor \(\Delta\) satisfies
\[
                        \log|\Delta|\ge(1-o(1))Lk\log N.               \tag{10}
\]

On \(|w|=N^{-1/2}\) the numbers \(y_i=v-u(1+w)b_i\) have moduli \(O(N^{1/4})\) and their mean has modulus \(O(N^{-1/4})\).
On \(|z|=N^{-3/4}\), use \(\log|1+zy_i|\le\Re(zy_i)+|zy_i|^2/2\) and sum to get
\(\log|\prod_i(1+zy_i)|\le O(n/N)=O(k)\).
Integrating the two polynomial expansions against their corresponding circle frequencies gives
\[
             |M_{rj}|\le\exp(O(k))N^{3j/4+r/2}.
\]
Expansion into \(L!\) products now yields
\[
                        \log|\Delta|\le(27/32+o(1))Lk\log N.           \tag{11}
\]
Here \(3J/4\le27k/32\), \(L=o(k)\), and \(\log(L!)\le L\log L=o(Lk\log N)\).
We show next that a nonzero minor exists.

<a id="derivative"></a>
## The zeros of the derivative of degree \(J\)

Write
\[
  q_J(X)=\frac{J!}{n!}Q^{(n-J)}(X),\qquad
  \sigma=\sqrt{JV/n},\qquad
  g(y)=\sigma^{-J}q_J(\mu+\sigma y).
\]
We have \(J\to\infty\), \(J=o(n)\), \(nV/J\to\infty\) and \(\sigma\to0\).
The roots of the monic \(g\) belong to a fixed real interval \([-C,C]\), and every weak limit of their empirical probabilities has no atoms.

For the interval assertion I use [MSS15, arXiv v2](../audits/literature/MSS15/readme.md#yin-arxiv-v2), [§1.5, p. 10](../literature/pdf/MSS15--arxiv-v2.pdf#page=10) and [Lemma 4.4, p. 22, (18)](../literature/pdf/MSS15--arxiv-v2.pdf#page=22).
I checked the notation and statement in the retained original and use the inequality at statement level without a review of its proof.
For \(U_\alpha f=f-\alpha f'\), \(\alpha\ge0\), it gives
\[
       \operatorname{maxroot}(U_\alpha f')
        \le \operatorname{maxroot}(U_\alpha f)-\alpha
\]
for a real-rooted polynomial of degree at least two with positive leading coefficient.
Take the monic polynomial \(f\) on \(b_i-\mu\), \(T=\sqrt{nV/J}\to\infty\), and \(\alpha=f(T)/f'(T)>0\).
The logarithmic derivative is strictly decreasing to the right of the roots, so \(\operatorname{maxroot}(U_\alpha f)=T\).
The same observation puts the largest root of each successive derivative below that of its image by \(U_\alpha\).
Repeated roots lose one copy under differentiation and there is a root between successive distinct roots, exhausting the degree.
Thus each application through degree \(J\) meets the hypotheses.
Expanding the reciprocals at \(T\), using centering and boundedness, gives
\[
   \frac1\alpha=\frac nT+O(nV/T^3),\qquad
   T-(n-J)\alpha=O(JT/n+V/T)=O(\sigma).
\]
Using the monic polynomial on the reflected centered list supplies the lower bound as well.

For the limit assertion put \(p_m=\sum_i(b_i-\mu)^m\), let \(\xi_i\) denote the \(J\) roots of \(g\), and write
\[
 E(z)=\prod_{i=1}^J(1-\xi_i z),\qquad
 D_z=z\frac d{dz},\qquad U=\frac{D_z E}{JE}.
\]
The coefficient of \(z^i\) in \(E\) equals that in \(\prod_h(1-(b_h-\mu)z)\) multiplied by \((J)_i/((n)_i\sigma^i)\).
Logarithmic differentiation of the latter product and this coefficient relation give, through degree \(J\),
\[
 D_zE=-\sum_{m=2}^J p_m\sigma^{-m}z^m
                     \frac{(J-D_z)_m}{(n-D_z)_m}E.                    \tag{12}
\]
Indeed the coefficient recurrence multiplies the coefficient of index \(i-m\) by the ratio of the two normalization factors at \(i\) and \(i-m\).
The ratio of operators in (12) acts on monomials before multiplication by \(z^m\) and needs degrees only through \(J-m\).
The first power sum vanishes.

Pass to a weakly convergent subsequence of the bounded root laws as in [C1011 v4](Yin_C_G1011_v4.md#atoms).
All fixed coefficients of \(U\) converge since \([z^j]U=-J^{-1}\sum_i\xi_i^j\) for \(j\ge1\) and the constant term is zero.
Write \(U_\infty\) for the limit.
On dividing (12) by \(JE\), conjugation by multiplication with \(E\) replaces \(D_z/J\) by \(T_0=D_z/J+U\).
Thus the \(m\)-th summand on the right, with its sign and \(z^m\) omitted, becomes
\[
 \frac{p_m}{J}\left(\frac J{n\sigma}\right)^m
       \prod_{h=0}^{m-1}
         \frac{1-h/J-T_0}{1-h/n-(J/n)T_0}\,1 .                         \tag{13}
\]
The final \(1\) denotes the constant series to which the operators apply.
For any fixed truncation the denominator operators tend to the identity, and \(T_0\) tends to multiplication by \(U_\infty\).
Only finitely many \(m\) occur at each fixed degree.
The prefactor in (13) is one for \(m=2\).
For \(m>2\) it is \(O_m((J/(nV))^{m/2-1})=o(1)\), using \(|p_m|\le C_0^{m-2}nV\) for a fixed bound \(C_0\) on the centered entries.
We get
\[
                  U_\infty=-z^2(1-U_\infty)^2 .
\]
In the [AP16 convention, arXiv v2, §2.3, p. 5](../audits/literature/AP16/Yin_U001.md#transforms), the Cauchy transform \(G(x)\) of the limit equals \((1-U_\infty(1/x))/x\) near infinity by the convergent geometric expansion.
It follows that \(G(x)^2-xG(x)+1=0\) throughout the upper half-plane.
Indeed the integral of \(1/(x-t)\) is holomorphic there by local uniform expansion away from the real support, and the difference vanishes on an open set.
I use the identity theorem at the scope of the statement checked in [Sha23, Princeton notes of 14 May 2023, Theorem 7.16, p. 69](../literature/pdf/Sha23.pdf#page=69) on this connected open half-plane.
I did not review its proof.
The quadratic bounds \(|G|\) on every bounded part of the upper half-plane.
An atom of mass \(w>0\) at \(x_0\) would give \(-\Im G(x_0+\mathrm i s)\ge w/s\) for \(s>0\), a contradiction.

<a id="rank"></a>
## Full row rank after translation

We show that the matrix in (9) has rank \(L\) for every \(1\le L=o(k)\) eventually.
Suppose there is a nontrivial row relation along a subsequence.
Let \(\Theta=X\,d/dX\).
The operator \(\binom{n-\Theta}r\) multiplies the term \(X^{n-i}\) of \(Q\) by \(\binom ir\).
Consequently \(M_{rj}\) is \(u^j\) times the coefficient of \(X^{n-j}\) in \((\binom{n-\Theta}r Q)(X+v/u)\), by (9).
A relation therefore gives a nonzero polynomial \(P_0\) of degree below \(L\) such that the coefficients at \(X^{n-j}\) of \((P_0(n-\Theta)Q)(X+v/u)\) vanish for \(k\le j\le J\).

Differentiating \(n-J\) times intertwines \(n-\Theta\) with \(J-\Theta\), as is seen on each monomial.
The vanished coefficients say that \(P_0(J-\Theta)q_J\) has a zero of order at least \(J-k+1\) at \(v/u\).
In the basis \((\Theta)_r=X^r(d/dX)^r\), after the change \(X=\mu+\sigma y\) and rescaling the coefficients, this gives a polynomial
\[
  h(y)=\sum_{r=0}^{L-1} c_r(\mu+\sigma y)^r\frac{g^{(r)}(y)}{(J)_r},
  \qquad \max_r|c_r|=1,\qquad
  y_0=\frac{v/u-\mu}{\sigma}                                         \tag{14}
\]
vanishing to order at least \(J-k+1\) at \(y_0\).
The basis change is invertible since \(L\le J\) and \(\sigma>0\).

Consider \(H=h/g\) on the sphere off \([-C,C]\), using the interval just proved.
On every compact subset \(K\) of this domain one has
\[
                          \sup_K|H|\le\exp(O_K(L)).
\]
Indeed \(g^{(r)}/((J)_r g)\) is the mean of products of \(r\) distinct labeled reciprocals \(1/(y-\xi_i)\) by the product rule.
Each factor \((\mu+\sigma y)/(y-\xi_i)\) stays bounded there, including at infinity.

There is a matching lower bound \(\sup_{|w|\le r_0}|H(1/w)|\ge\exp(-O(L))\) for every sufficiently small fixed \(r_0>0\).
To see this put
\[
 V_r(w)=w^{J-r}g^{(r)}(1/w)/(J)_r,\qquad R_r=V_{r+1}/V_r .
\]
The value \(V_r(0)\) is one.
On this disk \(R_r\) is the average of \(1/(1-\xi w)\) over the roots \(\xi\) of \(g^{(r)}\), all in \([-C,C]\).
Taking \(Cr_0<1/4\) bounds \(|R_r-1|\le1/3\).
Writing \(H_0(w)=H(1/w)\), (14) gives the finite recursion
\[
   H_r(w)=c_r+(\mu w+\sigma)R_r(w)H_{r+1}(w),
   \qquad H_L=0 .
\]
These functions are holomorphic on a neighborhood of the closed disk.
At \(w_0=-\sigma/\mu\) inside the disk we recover \(c_r=H_r(w_0)\).
On the boundary \(|\mu w+\sigma|\) is bounded below by a positive constant since \(\inf\mu>0\).
It follows that \(\|H_{r+1}\|_\infty\le C_1\|H_r\|_\infty\) on the disk with \(C_1\) fixed, by the maximum modulus principle.
Since some \(|c_r|=1\), this proves the lower bound and also \(h\ne0\).

For clarity, these bounds preclude \(\sup |H|\le\exp(-\eta J)\) on any fixed closed disk of positive radius in the domain along a subsequence, for any fixed \(\eta>0\).
We use [Sha23, Corollary 7.52, p. 88](../audits/literature/Sha23/readme.md#polynomials) at the checked statement level for holomorphic functions, with no source proof review.
On concentric circles of radii \(r,2r,4r\) in a disk of holomorphy the middle maximum is at most the geometric mean of the other two.
Indeed apply the maximum principle on the annulus to \(H(z)^q(z-z_0)^m\), with \(z_0\) its center, \(q\) a positive integer and \(m\) any integer.
Choose \(m/q\) tending to the real exponent that equalizes the two boundary bounds after taking the \(q\)-th root.
This gives the assertion, including constant functions.
Thus an exponentially small bound on a disk propagates to a neighboring disk of the same radius with center at distance at most that radius, using the bound \(\exp(o(J))\) on the disk of four times the radius.
A compact path in the domain can be covered in finitely many such steps with a sufficiently small fixed radius.
To reach infinity first go to a large finite point and then work in the coordinate \(w=1/y\), starting with a disk inside the image of the last neighborhood.
This gives exponential smallness on some fixed disk about \(w=0\), contradicting the lower bound.

Pass further so \(y_0\) tends to infinity on the sphere or to a finite real point \(y_*\).
In the first case \(H(1/w)\) has a zero of order at least \(J-k+1\) at \(1/y_0\) near zero.
On a fixed disk centered at that zero, division by its vanishing factor and the boundary maximum bound give a factor \(2^{-(J-k+1)}\) on the disk of half the radius.
The latter contains a fixed neighborhood of zero eventually.
Since \((J-k+1)/J\to1/9\), this is impossible.

In the finite case take a subsequence with convergent empirical laws for \(g\).
On any fixed bounded \(y\)-disk, (14) gives \(|h|\le\exp(O(J))\), since each normalized derivative is an average of products of \(J-r\) factors \(y-\xi_i\).
On the closed disk of radius \(\tau/2\) about \(y_*+2\mathrm i\tau\), for small fixed \(\tau>0\), the zero at \(y_0\) gives
\[
           J^{-1}\log|h(y)|\le C_2+\tfrac1{10}\log\tau .
\]
Indeed apply the division argument on the unit disk about \(y_0\) and use \(|y-y_0|\le3\tau\) eventually.
The constant \(C_2\) is independent of \(\tau\).
For any fixed \(0<\eta<1/10\), the absence of an atom at \(y_*\) leaves at most \(\eta J\) roots in a sufficiently small fixed neighborhood of \(y_*\) eventually, by a continuous majorant of its indicator.
For all sufficiently small fixed \(\tau\) these roots have distance at least \(\tau\) from the disk points and the other roots have distance bounded below independently of \(\tau\).
Hence
\[
            J^{-1}\log|g(y)|\ge -C_\eta+\eta\log\tau .
\]
Choosing \(\tau\) small now gives the forbidden exponential smallness of \(H\).
This proves full row rank, so (10) and (11) contradict one another.
The weighted lower bound (4) follows.

<a id="zeros"></a>
## Reduction when most exceptions take finitely many values

Assume all but \(o(k)\) exceptional roots of \(P\) lie in a fixed finite set.
We show that the quotient in (4) tends to zero, using only the first input.
Pass to a subsequence on which each fixed exceptional multiplicity divided by \(k\) has a limit.
Retain the positive exceptional values with positive limiting ratios and the value \(c\).
The remaining positive exceptional roots number \(e=o(k)\).
Zero entries contribute the factor one to \(\sum A_i z^i\).

First discard those \(p\) in (4) with \(t_p\ge k-e\).
For \(e>0\) the product of their \(p^{e_p}\) divides \(\binom{n-k+e}e\), since \(p>4k\) and \(n-t_p\) occurs among its numerator factors.
Their log weight is at most \(e\log(\exp(1)n/e)=o(k\log N)\), using \((e/k)\log(k/e)\to0\).
For \(e=0\) nothing is discarded.
Since \(h_p\le J\), these primes are negligible in (4).

Fix a remaining prime and put \(t=t_p\).
Use the [common reduction for fixed algebraic integers in C1011 v2](Yin_C_G1011_v2.md#reduction).
The distinct retained positive numbers \(\lambda_1=c,\ldots,\lambda_s\) remain distinct and nonzero for all large \(p\).
After removing their original factors by division from the constant coefficient upwards, the residual polynomial \(W\) has coefficients in the ring generated by these numbers, constant coefficient one and degree at most \(e\).
Powers of \((1+cz)^p=1+c^p z^p\) can be omitted for indices through \(J<p\).
The reduced coefficients \(A_i\) in this range therefore equal those of
\[
  U(z)W(z),\qquad U(z)=\prod_{\alpha=1}^s(1+\lambda_\alpha z)^{m_\alpha},
  \qquad m_1=p+t-k,
\]
where the other \(m_\alpha\) are the original multiplicities.
Put \(d_0=\deg U\).
We have \(p-k\le d_0\le p+t\).
At each \(-1/\lambda_\alpha\) the exact order of \(UW\) is at least a fixed positive multiple of \(k\) and strictly less than \(p\).
For \(\lambda_1\) the upper bound uses \(t<k-e\), and for the others it follows from \(m_\alpha+e\le k+e\).

Here are the details of the [recurrence in C1011 v2](Yin_C_G1011_v2.md#recurrence) at these parameters.
Write \(u_i=[z^i]U\), extended by zero, and set
\[
 T(z)=\prod_\alpha(1+\lambda_\alpha z),\qquad
 I(z)=\sum_\alpha m_\alpha\lambda_\alpha\prod_{\beta\ne\alpha}(1+\lambda_\beta z).
\]
From \(TU'=IU\) we get
\[
             \sum_{j=0}^s ((i-j)T_j-I_{j-1})u_{i-j}=0,
             \qquad I_{-1}=0,                                        \tag{15}
\]
using subscripts for coefficients.
The extreme coefficients \(i\) and \((i-s-d_0)T_s\) are invertible for \(t+s<i\le\min(d_0,p-1)\) since \(-p<i-s-d_0<0\).
The successive vectors \((u_i,\ldots,u_{i-s+1})^{\mathsf T}\) are thus connected by invertible steps starting at \(i=t+s\).
None vanishes on this interval including its initial index.
Otherwise all coefficients from \(t+s\) to \(\min(d_0,p-1)\) would vanish, and the indices at least \(p\) fold into residues at most \(t\).
This permits at most \(t+s\) residues, whereas [the multiplicity bound in C1011 v2](Yin_C_G1011_v2.md#reduction) at \(-1/c\) requires at least \(p+t-k+1\).

Fix an integer \(B>s\) and \(s\) distinct offsets in \(\{0,\ldots,B\}\).
For \(t+s+e\le i\le J-B\) the simultaneous vanishing of the \(s\) coefficients of \(UW\) at these offsets from \(i\) holds for at most \(O_{s,B}(e+1)\) indices.
To verify the change of range in [the shifted rows of C1011 v2](Yin_C_G1011_v2.md#shifts), note that \(J<\min(d_0,p-1)\) and that all required steps start no earlier than \(i-e\).
Using (15) forward and backward expresses the coefficients by rows acting on the vector at \(i\).
Clearing a common product of the affine step denominators gives polynomial rows of degree \(O_s(e+B+1)\) in \(i\).
The cleared identities hold at all integers since each step before division holds everywhere.
A nonzero row determinant proves the count by its degree and the nonvanishing vector.

If the determinant were identically zero, clearing a maximal nonzero minor as in [C1011 v2, (6)–(7)](Yin_C_G1011_v2.md#shifts) would give a relation
\[
                  \sum_h R_h(i)[z^{i+h}]\bigl(UW\bigr)=0
                   \qquad(i\in\mathbb Z)
\]
with polynomials on the chosen offsets, not all zero, of maximum degree \(d=O_{s,B}(e+1)=o(k)\).
Multiplication by \(z^{i+B}\) and summation give \(\sum_h z^{B-h}R_h(z\,d/dz-h)(UW)=0\).
The coefficient of the highest operator power is \(\sum_h [X^d]R_h(X) z^{B-h}\).
At each \(-1/\lambda_\alpha\) it must vanish, since the order there lies strictly between \(d\) and \(p\), so only that derivative can give the lowest local power.
The [evaluation determinant in C1011 v2](Yin_C_G1011_v2.md#leading) is nonzero for these fixed offsets and distinct positive numbers, and remains so modulo all sufficiently large primes.
This contradicts the choice of \(d\).

Partition the indices from \(t+1\) to \(J\) into blocks of length \(B\), losing \(O_s(e+B+1)\) indices at the ends.
Only \(O_{s,B}(e+1)\) blocks contain at least \(s\) zeros by the count over the finitely many offset sets.
The rest contain at most \(s-1\) each.
Divide by \(k\), take the limit superior and then let \(B\to\infty\).
This proves \(h_p=o(k)\) uniformly over the remaining primes.
By (8) and the discarded weight, the quotient in (4) tends to zero.
If the proportion outside some fixed finite set had limit inferior zero, one could apply this calculation on a subsequence realizing that limit, contradicting (4).
This proves the first exclusion.

<a id="sampling"></a>
## A correction for sampling distinct labels

We turn to the second exclusion in (4).
Suppose the number of distinct entries in \(b\) is bounded.
Pass to a subsequence with a fixed set of positive values \(\mathcal B\) and limiting proportions of all the values including zero.
The set is finite by the [factor argument](#inputs) and nonempty since \(\inf\mu>0\).
The polynomial
\[
                       D(X)=\prod_{\beta\in\mathcal B}(X-c\beta)
\]
is fixed, monic and integral by grouping conjugates.
The number of distinct entries in \(a\) must tend to infinity by the first exclusion and the same factor argument.

We first show that \(n=O(k^C)\) for some fixed \(C\) along this subsequence.
The proof uses the coefficients of a quotient at infinity.
With \(d_i\) as in (7), write
\[
 \begin{aligned}
  E_0(u)&=\prod_{i=1}^k(1-d_i u),&
  R(X)&=\frac{F(X)}{\prod_{i=1}^n(X-cb_i)},\\
  y_i&=\frac{b_i}{X-cb_i},&
  T(X)&=\frac1n\sum_i y_i,&
  S(X)&=\frac1n\sum_i(y_i-T)^2 .
 \end{aligned}
\]
Both \(E_0\) and the denominator of \(R\) are integral by integer translation and scaling.
Thus \(R\) has integer coefficients as a formal series in \(Z=1/X\) by monic division.
Here and below a coefficient estimate through a fixed degree \(M\) applies separately to every coefficient of \(Z^j\) for \(0\le j\le M\).
In such estimates \(C\) may increase by a fixed amount and constants may depend on \(M\), the input bounds and \(c\).

The permutation formula in (5) gives
\[
 R=\sum_{r=0}^k(-1)^r e_r(d)\,
       \frac1{(n)_r}\sum_{i_1,\ldots,i_r\ {\rm distinct}} y_{i_1}\cdots y_{i_r}.
\]
Through any fixed degree \(M\), we have
\[
              R=E_0(T)-\frac{S E_0''(T)}{2(n-1)}
                               +O_M(k^C V/n^2).                       \tag{16}
\]
To see this put \(z_i=y_i-T\).
Each coefficient of \(y_i\) through degree \(M\) is bounded and is a polynomial in \(b_i\) with bounded derivative on the common interval.
Thus the mean square of each coefficient of \(z_i\) is \(O_M(V)\), by the identity for variance as half the mean squared pairwise difference.
In particular \(S=O_M(V)\) and \(\sum_i z_i^h=O_M(nV)\) for \(2\le h\le M\) by bounding all but two factors and using the product inequality \(2|xy|\le |x|^2+|y|^2\).

In the distinct-label mean of a product of \(r\) copies of \(T+z_i\), the terms with one \(z_i\) average to zero.
Each chosen pair contributes \(-S T^{r-2}/(n-1)\) since \(\sum_i z_i=0\).
For \(h\ge3\) chosen centered factors their mean uses \(h\) distinct labels.
Expand the indicator of distinctness as the product over pairs of one minus the indicator of equality.
Each term identifies blocks of equal indices and its sum factors into products of the power sums just bounded.
A singleton block gives zero.
At most \(\lfloor h/2\rfloor\) blocks remain, giving \(O_M(V/n^2)\) after division by \((n)_h\), since \(V\) is bounded.
Only \(r\le M\) can enter and \(|e_r(d)|=O_M(k^r)\).
This proves (16), retaining the factor \(V\) even when the variance tends to zero.

<a id="inverse"></a>
## Recovering coefficients at infinity with bounded denominators

There is a formal series \(\widehat T\) of constant term zero satisfying \(E_0(\widehat T)=R\).
If \(E_0'(0)\ne0\), solve successively by division by this nonzero integer.
Otherwise write \(h_2=[u^2]E_0=-\sum_i d_i^2/2<0\), using \(\sum_i d_i=0\).
Then \([Z]R=0\) and
\[
                q=\frac{[Z^2]R}{h_2}=\mu^2-\frac{V}{n-1}
\]
by the exact two-label mean.
For large \(n\), \(q\) is bounded away from zero.
Choose \([Z]\widehat T=\sqrt q>0\) and solve for \([Z^j]\widehat T\), \(j\ge2\), using the coefficient of degree \(j+1\) and the nonzero divisor \(2h_2\sqrt q\).

For every fixed \(M\), the first \(M\) coefficients of \(R\) and \(E_0\) have size \(O_M(k^C)\) by the permutation expansion and boundedness.
The preceding recursion shows that any fixed integral linear combination of the first \(M\) coefficients of \(\widehat T\), if nonzero, has modulus at least \(k^{-C}\) for large \(k\).
Indeed the number of field operations is bounded in terms of \(M\), using also degree \(M+1\) in the second case.
In the rational case the numerators and denominators are bounded by a fixed power of \(k\).
In the other case \(q\) is a positive rational with the same bounds and each result has the form \(r+s\sqrt q\) with \(r,s\) rational of this size, since \(1/\sqrt q=\sqrt q/q\).
If the square root is rational the same rational bound applies.
Otherwise multiply a nonzero result by \(r-s\sqrt q\) and bound the nonzero rational product below and the second factor above.

The expansion of this inverse through every fixed degree is
\[
      T-\widehat T=\frac{S}{2(n-1)}
                       \frac{E_0''(T)}{E_0'(T)}
                       +O_M(k^C V/n^2).                              \tag{17}
\]
Here the quotient can have a simple pole at \(Z=0\).
For detail let \(h=1\) if \(E_0'(0)\ne0\), and \(h=2\) otherwise.
The divided difference polynomial
\[
       B(U,W)=\sum_{j=1}^k [u^j]E_0
                          \sum_{i=0}^{j-1} U^i W^{j-1-i}
\]
satisfies \(E_0(T)-R=(T-\widehat T)B(T,\widehat T)\).
Both \(Z^{1-h}B(T,\widehat T)\) and \(Z^{1-h}E_0'(T)\) have constant terms bounded away from zero.
For \(h=2\) these are \(h_2(\mu+\sqrt q)\) and \(2h_2\mu\).
Their reciprocals have coefficients through any fixed degree bounded by \(O_M(k^C)\) by successive division.
Equation (16) thus gives \(T-\widehat T=O_M(k^C V/n)\).
The two scaled denominators differ by \(O_M(k^C V/n)\) by the displayed polynomial, so replacing the first reciprocal by the second costs \(O_M(k^C V/n^2)\) in (17).
These finite computations use (16) to the additional orders needed for a shift by one power of \(Z\).

<a id="poles"></a>
## The sign of the correction at the finite poles

Since \(D^2 T\) is a polynomial, (17) gives
\[
 -[X^{-1}]D^2\widehat T
   = \frac{1}{2(n-1)}[X^{-1}]D^2 S\frac{E_0''(T)}{E_0'(T)}
                                      +O(k^C V/n^2).                  \tag{18}
\]
Only a fixed number of coefficients is needed since \(D\) is fixed.
We show that on the current subsequence
\[
                [X^{-1}]D^2 S\frac{E_0''(T)}{E_0'(T)}
                                     \le -c_0 V                       \tag{19}
\]
for some \(c_0>0\) and all sufficiently large indices.

The zeros \(\omega\) of \(E_0'\) are real by differentiation of the polynomial with real zeros \(1/d_i\).
Writing \(m_\omega\) for their multiplicities gives
\[
             \frac{E_0''(T)}{E_0'(T)}
                    =\sum_\omega\frac{m_\omega}{T-\omega}.
\]
The possible poles at \(c\beta\), \(\beta\in\mathcal B\), are removed by \(D^2\), since \(S\) has at most double poles and the displayed sum tends to zero at a pole of \(T\).
The remaining finite poles can only occur at solutions \(\xi\) of \(T(\xi)=\omega\).
They are real since the imaginary part of \(T\) has strict sign opposite to that of a nonreal argument.
On the real line away from its poles,
\[
                     T'(X)=-\frac1n\sum_{b_i>0}\frac{b_i}{(X-cb_i)^2}<0 .
\]
Throughout these rational functions a zero entry contributes the identically zero function, also at \(X=0\).
The coefficient of \((X-\xi)^{-1}\) in the full expression is
\[
                     m_\omega D(\xi)^2 S(\xi)/T'(\xi)\le0 .
\]
This includes removable singularities by allowing a zero coefficient.
After subtracting all these simple fractions the remaining rational function is a polynomial.
Their coefficients therefore sum to the coefficient in (19).

It remains to find one contribution of size at least \(c_0 V\).
Let \(T_\infty\) be the sum defining \(T\) with the limiting proportions.
It has at least one pole because \(\inf\mu>0\).
Form a finite forbidden set of real values consisting of zero, \(T_\infty(0)\), and \(T_\infty(c\beta)\) for \(\beta\in\mathcal B\) where \(T_\infty\) is regular.
There are zeros \(\omega_n\) of \(E_0'\) staying in a fixed compact subset disjoint from this set.
Indeed the number of distinct entries in \(a\) tends to infinity.
Thus the largest degree of an irreducible factor of \(P\) tends to infinity, by finiteness of bounded-degree factors with bounded roots.
For such factors the [discriminant estimate of C1011 v4](Yin_C_G1011_v4.md#atoms) puts less than half their roots in sufficiently small fixed neighborhoods of \(c\) and of the finitely many \(c+1/\omega\) for nonzero forbidden \(\omega\).
This follows by summing the estimate over the fixed number of neighborhoods.
The complement in the common bounded interval consists of finitely many closed intervals.
In one of them there are at least two distinct roots for large \(n\).
Their images by \(x\mapsto1/(x-c)\) are zeros of \(E_0\) in the same compact interval avoiding the forbidden set.
A zero of the derivative lies between them.

To prove (19) it suffices to rule out a subsequence on which the negative of its left side divided by \(V\) tends to zero.
Pass further so that \(\omega_n\to\omega\) outside the forbidden set.
For \(\omega>0\) solve \(T_\infty(\xi)=\omega\) to the right of its largest pole, where it decreases from positive infinity to zero.
For \(\omega<0\) use the interval to the left of its smallest pole, where it decreases from zero to negative infinity.
The chosen \(\xi\) is nonzero and avoids every root of \(D\).
On a fixed neighborhood of \(\xi\) the functions \(T\) and \(T'\) converge uniformly to the corresponding limiting functions and \(T_\infty'(\xi)<0\).
Thus there are real \(\xi_n\to\xi\) with \(T(\xi_n)=\omega_n\).
There \(D(\xi_n)^2\) is bounded below by a positive constant and \(|T'(\xi_n)|\) is bounded above.
Finally
\[
 S(\xi_n)=\frac1{2n^2}\sum_{i,j}
       \left(\frac{\xi_n(b_i-b_j)}
                   {(\xi_n-cb_i)(\xi_n-cb_j)}\right)^2
                  \gg \frac1{2n^2}\sum_{i,j}(b_i-b_j)^2=V .
\]
This contradicts the assumed subsequence and proves (19).

If \(n\) had no polynomial upper bound in \(k\), pass to a subsequence with \(n\) growing faster than every fixed power of \(k\).
By (18) and (19) the left side of (18) is nonzero eventually, since \(V>0\) and the error is \(o(V/n)\).
Its modulus is \(O(k^C V/n)\) by (17) and the fixed coefficient bounds for the scaled reciprocal of \(E_0'(T)\).
But it is a fixed integral combination of coefficients of \(\widehat T\), so the [lower bound from the inverse](#inverse) contradicts this estimate.
This proves \(n=O(k^C)\) for some fixed \(C\).

<a id="primes"></a>
## A positive multiplicity at primes dividing the denominator

Choose \(\beta\in\mathcal B\) with limiting proportion \(\alpha>0\), and let \(v\) be its exact multiplicity in \(b\).
We have
\[
             v/n\to\alpha,\qquad (n-v)/k\to\infty ,
\]
since \(V\le n^{-1}\sum_i(b_i-\beta)^2\ll(n-v)/n\).
For \(p>4k\) with \(n\bmod p<k\), formula (7) applies for every \(0\le i\le n\).
At such large \(p\) the factor \(c^{i-k}\) is a unit also for negative exponents.
If \(p\nmid e_k(d)\), then \(C_i(n)\) as a polynomial in \(i\) modulo \(p\) has degree \(k\).
By integrality of \(F\) and \(p\mid(n)_k\), the nonzero \(B_i\bmod p\) occupy at most \(k\) residue classes of indices.

Use [C1011 v2, reduction and support](Yin_C_G1011_v2.md#reduction) at the finitely many fixed positive roots of \(Q\).
The reduced \(\sum_i B_i z^i\) has exact order \(v\) at \(-1/\beta\) for all sufficiently large \(p\).
Removing \((1+\beta z)^{p\lfloor v/p\rfloor}\) preserves the occupied residue classes, since this factor is a nonzero polynomial in \(z^p\) and multiplication is injective on each residue component.
If \(v\bmod p\ge k\), the remaining order is at least \(k\) and below \(p\), forcing at least \(k+1\) occupied classes.
We conclude
\[
       p>4k,\qquad n\bmod p<k,\qquad v\bmod p\ge k
                        \quad\Longrightarrow\quad p\mid e_k(d).        \tag{20}
\]
The nonzero integer on the right has modulus at most \(C_2^k\) by boundedness.

We show that the primes on the left have total log weight divided by \(k\) tending to infinity.
Apply [C1011 v6, (7)](Yin_C_G1011_v6.md#distribution) with \(X=k\) in that formula.
Its polynomial growth requirement follows from the [bound just proved](#poles).
The variables \(x=p/k\) and the indicated fractional parts of the frequencies divided by \(p\) have product length as their limit on each fixed interval of \(x\), with weights \((\log p)/k\), when every nonzero fixed integral combination of the frequencies divided by \(k\) tends to infinity in modulus.

If every such combination of \(n,v\) meets the condition, use these two frequencies.
On \(5<x\le B\) the limiting weight of (20) is
\[
                            \int_5^B x^{-1}(1-x^{-1})\,dx .
\]
This is unbounded as \(B\) increases.
Otherwise, along a further subsequence some nonzero integral combination is \(O(k)\).
The limit \(v/n\) must then be rational and strictly less than one, since \((n-v)/k\to\infty\).
Write it as \(a_0/b_0\) with \(0<a_0<b_0\) relatively prime.
Pass further so \((b_0v-a_0n)/k\to d_0\) is finite.
Use the single real frequency \(n/b_0\), which meets the condition since \(n/k\to\infty\).
For \(y=\{n/(b_0p)\}\), take
\[
                    \frac1{b_0}\le y<\frac{1+1/x}{b_0}.
\]
Then \(\{n/p\}<1/x\).
Also \(\{v/p\}\) is the fractional part of \(a_0 y+(d_0+o(1))/(b_0x)\).
For \(x\ge A\) with \(A>4\) sufficiently large and fixed this argument stays strictly between \(1/x\) and one, since \(a_0/b_0\in(0,1)\).
The limiting weight on \(A<x\le B\) from this strip alone is \(\log(B/A)/b_0\).
Both uses of the distribution formula have boundaries of volume zero.
If the normalized weight were bounded on any subsequence, applying this dichotomy there and taking \(B\) sufficiently large would give a contradiction.
This proves the assertion and contradicts (20) by the size of \(e_k(d)\).
The second exclusion in (4) follows.

<a id="two"></a>
## Two inputs concentrated at positive integers

We need the case of two comparable numbers of exceptions.
Let \(n-k\) entries of \(a\) equal \(c\) and \(n-l\) entries of \(b\) equal \(d\) for fixed positive integers \(c,d\).
Assume uniformly bounded input roots, \(k,l\to\infty\), \(k,l=o(n)\) and \(k/l\) bounded above and below by positive constants.
In the permutation formula (5) at least \(n-k-l\) positions pair \(c\) with \(d\).
If any exceptional positions pair with each other, there are strictly more such constant pairs.
Thus
\[
  \left.\frac{F(X)}{(X-cd)^{n-k-l}}\right|_{X=cd}
     =\frac{\binom{n-k}l}{\binom nl}
        d^k c^l\prod_{a_i\ne c}(c-a_i)\prod_{b_i\ne d}(d-b_i).         \tag{21}
\]
Indeed the binomial ratio is the probability that the two sets of exceptional positions are disjoint, and the remaining factors then have exactly the displayed values.
The product after the ratio is a nonzero integer of modulus at most \(C^{k+l}\), by monic division of the inputs at the repeated integer roots.
The left side is integral when \(F\) is integral.

Set \(s=\min(k,l)\), \(h=\max(k,l)\).
The ratio is \(\binom{n-h}s/\binom ns\).
For \(p>h+s\), a factor of \((n)_s\) and a factor of \((n-h)_s\) cannot both be multiples of \(p\), since the intervals are disjoint and their union has diameter below \(p\).
Thus the logarithm of the reduced denominator is at least
\[
      s\log(n/s)-O(s\log n/\log s)=(1-o(1))s\log(n/s)
\]
by the small prime estimate of (8) with \(h+s=O(s)\).
This contradicts (21) because \(k+l=O(s)\).
The argument uses no assumption on which of the exceptional roots exceed the two integers.

<a id="finish"></a>
## Consequences at macroscopic ranks

Assume both inputs are nonscalar, their ranks are at least \(\delta n\), \(F\) is integral and \(4<\rho\to4\).
Bounded degree would leave finitely many monic integral \(F\) by boundedness of the roots, so \(n\to\infty\).
By [C1011 v4, (2)](Yin_C_G1011_v4.md#statement), pass to a subsequence and exchange the inputs so \(P\) has \(n-k\) entries at a fixed positive integer \(c\) with \(k=o(n)\).
The integer can be fixed by (5).
We have \(k\to\infty\) by the [bounded case](#bounded).

Suppose one of the inputs has a bounded number of distinct roots along a subsequence.
If \(nV/k\to\infty\) along a further subsequence, the two exclusions in (4) and the [finiteness consequence of integrality](#inputs) give a contradiction.
We can therefore take \(nV=O(k)\).
Then \(V\to0\) and a subsequential limit of the empirical laws of \(b\) is a point mass at a positive number by \(\mu\ge\delta\).
By [C1011 v4, exact atomic multiplicities](Yin_C_G1011_v4.md#atoms) this number is an integer \(d\) and the number \(l\) of exceptions there is \(o(n)\).
Indeed its conjugates have the same mass, so its degree is one.
We have
\[
 nV=\sum_i(b_i-d)^2-\frac1n\left(\sum_i(b_i-d)\right)^2
                  \ge(1-l/n)\sum_i(b_i-d)^2\ge(1-l/n)l .             \tag{22}
\]
The first inequality uses the \(l\) nonzero differences.
For the second, their product is a nonzero integer up to sign by monic division, so their squared moduli have geometric mean at least one.
Thus \(l=O(k)\).
Nonscalarity and the bounded case with inputs interchanged give \(l\to\infty\).
Comparable counts are impossible by (21), leaving \(l=o(k)\).
Applying (22) to \(a,c,k\) gives \(n\operatorname{Var}(a)/l\to\infty\).
Now (4) with the inputs interchanged excludes a bounded number of distinct roots on either side.
This proves divergence of both counts and proves the uniform assertion (1) by contradiction.
The consequence for \(c\ge2\) follows from \(\max b_i\le4/c+o(1)\) and the fixed interval argument.

Consequently any positive integer of concentration supplied by C1011 v4 must eventually be one, since a subsequence with a fixed larger integer is impossible.
Order the inputs by their numbers \(k\le l\) of exceptions at one as in (2).
Then \(k=o(n)\), \(k\to\infty\), and (21) for \(c=d=1\) gives \(k=o(l)\).
If \(nV/k\) were bounded on a subsequence, (22) would again give \(O(k)\) exceptions at a positive integer \(d\), which must be one.
This contradicts \(k=o(l)\).
This proves (2).

The unbounded numbers of distinct roots and the fixed interval argument give \(\liminf\max_i a_i\ge4\) and likewise for \(b\).
Apply (6) at \(c=1\) to obtain (3) and pure atomicity.
If there is no atom at zero, the fraction of positive roots in \(b\) tends to one by [C1011 v4, exact masses](Yin_C_G1011_v4.md#atoms), so the limiting mean is at least one.
The function \(x/(4-x)\) is strictly convex and increasing on \([0,4)\).
Its tangent at one has value \(1/3\) there and strictly positive slope.
By (3) the integral is at most \(1/3\), forcing equality and the point mass at one.
The exact mass at one gives \(l=o(n)\) there and (5) now bounds both maxima by \(4+o(1)\), proving their convergence to four.
If zero and \(\beta>0\) are the only atoms, \(\beta\) is an algebraic integer with all conjugates present at equal mass by [C1011 v4](Yin_C_G1011_v4.md#atoms).
A nonzero algebraic number has no zero conjugate, so \(\beta\) is a positive integer.
The finite integral excludes four, and \(\gamma\beta/(4-\beta)\le1/3\) gives the asserted bound.

<a id="example"></a>
## Equality at four and the cost of changing one entry

Take \(n=2s\) and one entry three in \(a\), with all others one.
Let \(b\) have \(r\) copies of two and \(n-r\) zeros.
Equation (5) gives
\[
             F(X)=X^{n-r}(X-2)^{r-1}(X-2-4r/n)
             \qquad(1\le r\le n).
\]
For \(r=s\) both inputs are nonscalar, \(F\) is integral and \(\rho=4\).
The left side of (6) is \(2\cdot\tfrac12\cdot2/(4-2)=1\).
Thus a positive exceptional entry can attain the endpoint.
Changing one zero to two gives \(r=s+1\) and \(\rho=4+4/n\).
For \(n>4\) the last root is rational and nonintegral, so \(F\) cannot be monic integral.
Indeed its coefficient at \(X^{n-1}\) is \(-2r-4r/n\).

<a id="limits"></a>
## The whole lift and the remaining weighted estimate

For the monic lift \(L_F(Z)=Z^n F(2+Z+Z^{-1})\) use the [Haar probability normalization of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
The [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows from [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including zeros on the circle.
As in [C1011 v1](Yin_C_G1011_v1.md#lift), each root \(x\) of \(F\) supplies \(Z^2-(x-2)Z+1\) and for any nonzero scalar \(u\)
\[
      m(uL_F)=\log|u|+
           \sum_{F(x)=0,\ x>4}\operatorname{arcosh}((x-2)/2).
\]
The sum counts multiplicity and uses no degree normalization.
The least clearing denominator is the same for \(F\) and its lift by the triangular coefficient recovery there.
Thus an integral whole lift with positive total logarithmic measure tending to zero requires \(|u|=1\) eventually, \(F\) integral and \(4<\rho\to4\).
In the example with \(r=s+1\) the unscaled exterior sum is \(\operatorname{arcosh}(1+2/n)\to0\) and every integral clearing costs at least \(\log 2\) for \(n>4\).

For the remaining case of (2) a sufficient exclusion would be the estimate
\[
       \sum_{p>4k,\ p\mid\binom nk}e_p(\log p)h_p
                              =o\bigl(k^2\log(n/k)\bigr)               \tag{23}
\]
for the first lists allowed by the spectral and input conditions, before using integrality of \(F\).
This bound is open here for general moving exceptional roots.
The [zero count](#zeros) proves it when all but \(o(k)\) exceptions come from a fixed finite set.
Equation (4) identifies the opposite requirement for integral outputs.
The point mass at one for the second limiting law still permits \(k=o(l)\) and \(l=o(n)\).

A scalar input can copy another polynomial and is excluded in (1)–(3).
For \(P=X^k(X-1)^{n-k}\) with \(2\le k=o(n)\), [C1011 v6](Yin_C_G1011_v6.md#statement) already forces \(Q\) to be scalar when the whole product is integral and the input range is bounded.
Indeed division by \(X^k\) gives the integral normalized derivative in its equation (1).
The separation argument here requires the two positive rank fractions and integrality of the whole product.
It supplies no bound for an individual monic integral factor of a rational product or for unrestricted integer polynomials in the common Lehmer contract.

## Assessment history

### Decision exceptional-entries

| Field | Value |
| --- | --- |
| date | 2026-12-31T07:42 |
| status | proved |
| reason | I adopt (1) through (4) and the whole-lift implications after R3066. I checked the divisibility of translated minors, the ranks at a moving real center, the finite spectrum argument and the strict inequalities needed for the atomic alternatives. I resolved the attribution question separately using Theorem 1.1 in the A502 report of Miklyukov, Rasila and Vuorinen. The three circles comparison is also proved locally here. The opposite estimate (23) is open and the conclusions impose no cost on a separately extracted factor. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1011 v9](#statement) | At macroscopic ranks the entire integral product of two nonscalar lists cannot approach four from above if either number of distinct roots is bounded. The remaining cases have separated exception counts and a large weighted set of modular zeros. |
| argument | [Ordering](#inputs) | Original spectra and the single large entry. |
| argument | [Bounded count](#bounded) | Arithmetic obstruction with a fixed number of exceptions. |
| argument | [Translated coefficients](#matrix) | Divisibility and the size of their minors. |
| argument | [Retained roots](#derivative) | The rescaled limiting law has no atoms. |
| argument | [Full rank](#rank) | Nonvanishing of a minor at a moving center. |
| argument | [Modular zeros](#zeros) | Scarcity for a fixed finite set up to small errors. |
| argument | [Distinct sampling](#sampling) | First correction from excluding repeated labels. |
| argument | [Expansion at infinity](#inverse) | Rational recovery at bounded degree. |
| argument | [Poles](#poles) | Sign of the correction. |
| argument | [Multiplicity](#primes) | Restriction on nonzero residue roots. |
| argument | [Concentration](#two) | Interactions between two positive atoms. |
| argument | [Positive rank fractions](#finish) | Separation and the remaining limits. |
| argument | [Boundary example](#example) | Equality at four and loss of integrality. |
| argument | [Whole lift](#limits) | The additional estimate needed at moving exceptions. |
| dependency | [C1011 v4](Yin_C_G1011_v4.md#statement) | Concentration of one input. |
| dependency | [C1011 v6](Yin_C_G1011_v6.md#distribution) | Prime phases. |
| dependency | [MSS15](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions) | Product definition. |
| dependency | [C1011 v4](Yin_C_G1011_v4.md#bounds) | Root bounds and monotonicity. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integral factors. |
| dependency | [C1003 v4](Yin_C_G1003_v4.md#edge) | Distinct roots in a short interval. |
| dependency | [C1011 v4](Yin_C_G1011_v4.md#integral) | Limit of the empirical laws. |
| dependency | [C1011 v5](Yin_C_G1011_v5.md#statement) | First derivative. |
| dependency | [C1003 v5](Yin_C_G1003_v5.md#support) | Integral moments. |
| dependency | [C1003 v4](Yin_C_G1003_v4.md#large) | Prime count. |
| dependency | [MSS15](../audits/literature/MSS15/Yin_U001.md#rationality-divisibility-and-denominators) | Divisibility of the product coefficients. |
| dependency | [MSS15](../audits/literature/MSS15/readme.md#yin-arxiv-v2) | Derivative barrier. |
| dependency | [C1011 v4](Yin_C_G1011_v4.md#atoms) | Atomic masses. |
| dependency | [Sha23](../audits/literature/Sha23/readme.md#polynomials) | Maximum modulus. |
| dependency | [C1011 v2](Yin_C_G1011_v2.md#reduction) | Modular support. |
| dependency | [C1011 v2](Yin_C_G1011_v2.md#recurrence) | Logarithmic derivative recurrence. |
| dependency | [C1011 v2](Yin_C_G1011_v2.md#shifts) | Short relations. |
| dependency | [C1011 v2](Yin_C_G1011_v2.md#leading) | Highest derivative. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | One-variable mean. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Circle identity. |
| dependency | [C1011 v1](Yin_C_G1011_v1.md#lift) | Integral lift. |
| dependency | [C1011 v6](Yin_C_G1011_v6.md#statement) | Sublinear derivatives. |
| support | [AP16](../audits/literature/AP16/Yin_U001.md#transforms) | Transform convention. |
| support | [MRV07](../audits/literature/MRV07/readme.md#circles) | Attribution for the three circles theorem proved here at the needed radii. |
| support | [C345 v940](Yin_C_G0345_v940.md#rates) | Earlier annulus proof. |
| review | [R3066](../audits/reviews/Yin_R_G3066_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-exceptional-entries)
