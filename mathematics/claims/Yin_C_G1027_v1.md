---
author: Yin
---

# A uniform Mahler gap for elementary symmetric sums with the central exponent removed

<a id="origin"></a>
## The effect of one omission

On 1 January 2027 UTC I proposed and developed [this construction](../strategies/Yin_S_G0093.md#mechanism) as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) with its [full joint scope](../tasks/Yin_T_G0002_v1.md#contract).
Taking an elementary symmetric sum of consecutive powers gives a cyclotomic product after removal of a monomial.
The [adjacent Gaussian binomial differences in L457 v3](../ledger/Yin_L_G0457_v3.md#gaussian-eight-term-full-cost) reduce to at most eight terms after cyclotomic multiplication and division.
Omitting the central power gives a correction whose number of summands can grow with the order of the symmetric sum.

The proposed construction sought positive measures tending to zero.
The argument below gives a uniform obstruction for the complete polynomial.
When both parameters grow, roots near a third or fifth root of unity give a positive total contribution even though their individual contributions tend to zero.
The argument uses the [finite integer checks in J226](../computations/programs/Yin_J_G0226/readme.md#statement), which I carried out as part of this proof development.

<a id="statement"></a>
## The complete polynomial and its individual factors

For integers \(1\le k\le n\) put \(s=n-k\) and
\[
 P_{n,k}(z)=z^{-\binom{k}{2}}[Y^k]
      \prod_{\substack{0\le i\le 2n\\i\ne n}}(1+Yz^i).
\]
Use natural logarithms and the [Haar probability normalization of Den09, arXiv:0905.0604v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial \(P(z)=A\prod_i(z-\beta_i)\), the [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
 m(P)=\int_0^1\log|P(e^{2\pi i x})|\,dx
     =\log|A|+\sum_i\log\max(1,|\beta_i|).
\]
All roots count with multiplicity, including circle roots and zero roots with zero contribution.
For \(P(0)\ne0\) the same formula gives
\[
 m(P)=\log|P(0)|+\sum_{|\beta_i|<1}\log(1/|\beta_i|).
 \tag{1}
\]

The polynomial \(P_{n,k}\) is monic, integral and reciprocal, with constant term one and degree \(k(2n-k+1)\).
There is an absolute \(\delta>0\) such that
\[
 \boxed{\quad m(P_{n,k})=0\quad\text{or}\quad m(P_{n,k})\ge\delta .\quad}
 \tag{2}
\]
Every root \(\beta\) of \(P_{n,k}\) and every monic noncyclotomic irreducible factor \(Q\) over \(\mathbb Q\) of degree \(d\) satisfy
\[
 \boxed{\quad \bigl|\log|\beta|\bigr|<\frac{\log 5}{s+1},
              \qquad m(Q)\ge\frac{s+1}{20d\log 5}.\quad}             \tag{3}
\]
The lower bound in (3) depends on the degree of the factor.
The range \(1\le k\le n\) covers the nonconstant symmetric sums up to complementation.
Indeed the unused \(2n-k\) indices have sum \(2n^2\) minus the sum of the chosen indices, and reversing the normalized polynomial leaves it unchanged.

<a id="quotient"></a>
## Division by the unperturbed sum

The least sum of \(k\) distinct allowed indices is \(\binom{k}{2}\), attained only by \(0,\ldots,k-1\).
The involution \(i\mapsto 2n-i\) gives the unique maximum \(2nk-\binom{k}{2}\) and reverses the exponents after normalization.
This proves all the polynomial assertions preceding (2).
For example \(P_{n,k}(1)=\binom{2n}{k}\), so the largest coefficient is unbounded on \(k=n\) since \(\binom{2n}{n}\ge2^n\) and the degree there is \(n(n+1)\).
We have
\[
 P_{n,1}=(1+z^{n+1})\frac{1-z^n}{1-z},\qquad
 P_{2,2}=1+z^2+2z^3+z^4+z^6.
\]
The first has measure zero.
The second divided by \(z^3\) equals \(y^3-2y+2\) at \(y=z+z^{-1}\).
The cubic has positive values at both stationary points \(\pm\sqrt{2/3}\), hence a nonreal pair of roots.
Each nonreal value of \(y\) gives a reciprocal pair off the circle, proving positivity.

Use the [finite product and recurrence of L457 v3](../ledger/Yin_L_G0457_v3.md#gaussian-finite-cancellation)
\[
 G(N,k,z)=\prod_{i=1}^{k}\frac{1-z^{N-k+i}}{1-z^i}
         =z^{-\binom{k}{2}}[Y^k]\prod_{i=0}^{N-1}(1+Yz^i)
 \qquad(0\le k\le N).
\]
For the second equality, choosing or omitting the last index gives the recurrence \(G(N-1,k,z)+z^{N-k}G(N-1,k-1,z)\) for \(0<k<N\), with both endpoint values one.
The displayed product satisfies it by cancellation.
Thus \(G\) is a polynomial with constant term one, and all its zeros are roots of unity by the product formula.

Put \(N=2n+1\).
Expanding \((1+Yz^n)^{-1}\) and taking the required coefficient gives
\[
 P_{n,k}(z)=
 \sum_{j=0}^k(-1)^j z^{js+j(j+1)/2}G(N,k-j,z).
 \tag{4}
\]
In fact the exponent is \(nj+\binom{k-j}{2}-\binom{k}{2}\).
Successive cancellation in the product for \(G\) gives
\[
 H_{n,k}(z)=\frac{P_{n,k}(z)}{G(N,k,z)}
 =\sum_{j=0}^k(-1)^j z^{js+j(j+1)/2}
       \prod_{\ell=0}^{j-1}\frac{1-z^{k-\ell}}{1-z^{2s+k+2+\ell}}.
 \tag{5}
\]
Throughout the open unit disk \(H_{n,k}\) is holomorphic and has precisely the zeros of \(P_{n,k}\) with their multiplicities.

<a id="factors"></a>
## The width of the annulus and the degree of a factor

If \(|z|^{s+1}\le1/5\), then each denominator in (5) has modulus at least \(1-1/25\), and each numerator has modulus at most two.
The absolute sum for \(j\ge1\) is at most \(\sum_{j\ge1}(5/12)^j=5/7\) since \(js+j(j+1)/2\ge j(s+1)\).
The term for \(j=0\) is one.
Reciprocity now gives the first assertion of (3).

Every root is an algebraic unit by monicity and the constant term.
For a root of \(Q\) take all \(d\) of its conjugates and write \(u_i\) for their logarithmic moduli.
Every conjugate is nontorsion since its minimal polynomial \(Q\) is noncyclotomic.
Apply [C855 v2, part A](Yin_C_G0855_v2.md#statement) in the [unit normalization (SC16)–(SC20)](Yin_C_G0855_v2.md#raw-p-two-norm-descent) at this actual degree, as in its [selected argument](Yin_C_G0855_v2.md#decision-whole-independent-review-2026-11-04).
The absolute norm of the unit is one, so \(\sum_i u_i=0\) and \(\sum_i|u_i|=2m(Q)\).
Consequently
\[
 \frac1{10}\le d\sum_i u_i^2
       \le \frac{2d\log 5}{s+1}\,m(Q).
\]
This proves (3) without requiring that taking powers preserve the degree.

<a id="fixed"></a>
## If one parameter stays bounded

Suppose (2) fails and take a sequence with \(m(P_{n,k})\to0\) through positive values.
We pass to subsequences as needed.
For bounded \(k\), multiply (4) by \(\prod_{i=1}^k(1-z^i)\).
Each summand becomes a signed monomial times \(k\) binomials.
There are at most \((k+1)2^k\) nonzero terms after collection, and the multiplication preserves the measure.
The resulting polynomial is a nonzero integer polynomial.
The [univariate consequence of DS17, arXiv:1606.04376v2, Theorem 2, p. 2](../audits/literature/DS17/Yin_U001.md#ds17-u001) gives a positive gap for each fixed term bound, excluding this case.
The source inspection covers the proof in §4 at the recorded scope, with its underlying cited results taken as inputs.

Hence \(k\to\infty\).
If \(s\) stays bounded along a subsequence, fix its value there.
On compact subsets of \(|z|<1\), (5) tends uniformly to
\[
 F_s(z)=\sum_{j\ge0}(-1)^j z^{j(s+1)+\binom j2}.
 \tag{6}
\]
Each fixed product tends to one.
On \(|z|\le r<1\) all products in (5) are bounded by \(\prod_{i\ge1}\frac{1+r^i}{1-r^i}\), finite by summability of \(r^i\), since each list of exponents uses distinct positive integers.
This gives a summable majorant for the series.

If \(F_s\) has no zero in the disk, let \(g=\log F_s\) with \(g(0)=0\), obtained by integrating the power series of \(F_s'/F_s\).
On \(|z|=r=\exp(-1/(4N))\) for a positive integer \(N\),
\[
 \Re g(z)\le\log\frac1{1-r^{s+1}}\le M_N=\log(1+4N/(s+1)).
\]
The last step uses \(e^x-1\ge x\) for \(x>0\).
The nonnegative function \(M_N-\Re g(re^{i\theta})\) has mean \(M_N\).
Its Fourier coefficient at \(N\) equals \(-r^N[z^N]g/2\), so
\[
 |[z^N]g|\le 2e^{1/4}M_N<12 \qquad(1\le N\le25(s+1)).
 \tag{7}
\]
For the strict numerical comparison use \(e^{1/4}\le 1+1/4+(1/32)/(1-1/12)<9/7\) and \(\sum_{j=0}^8(14/3)^j/j!>101\), giving \(\log101<14/3\).

For \(s\ge50\) choose \(N=12(s+1)+5\).
Write the series in (6) first in the two variables \(u,z\) as \(\sum_{j\ge0}(-u)^j z^{\binom j2}\) and then set \(u=z^{s+1}\).
In its formal logarithm the coefficient of \(u^j\) has \(z\)-degree at most \(\binom j2\), since \(\sum_i\binom{j_i}2\le\binom{\sum_i j_i}2\).
At \(j\le11\) the largest possible exponent after substitution is \(11(s+1)+55<N\).
For \(j\ge13\) the smallest is at least \(13(s+1)>N\).
The required coefficient therefore comes from \(u^{12}z^5\) in the logarithm of \(1-u+u^2z-u^3z^3+O(z^6)\).
It is
\[
 [u^{12}]\left(\frac{u^{10}}{5(1-u)^5}-\frac{u^7}{(1-u)^3}\right)
   =3-21=-18,
\]
contradicting (7).

For \(0\le s<50\) use the same \(N\) with the replacements \(19,44,78,114\) at \(s=0,1,5,8\), respectively.
For any series \(A(t)=1+\sum_{j\ge1}A_jt^j\) define
\[
 L_N(A)=[t^N]\frac{t A'(t)}{A(t)}
        =N A_N-\sum_{j=1}^{N-1}A_jL_{N-j}(A).                         \tag{8}
\]
The recursion is obtained by multiplication by \(A\).
With \(A=F_s\), the [integer checks of J226](../computations/programs/Yin_J_G0226/readme.md#results) give \(N\le25(s+1)\) and a minimum of \(18\) for \(|L_N|-12N\) over the 50 choices.
Since \(L_N=N[z^N]g\), this also contradicts (7).

Thus \(F_s\) has an interior zero.
Take a closed disk inside the unit disk around such a zero with \(F_s\) nonvanishing on the boundary, possible since \(F_s(0)=1\).
Uniform convergence gives \(|H_{n,k}-F_s|<|F_s|\) there on the boundary for large \(k\).
By [Sha23, Princeton notes of 14 May 2023, Corollary 7.44, pp. 83–84](../audits/literature/Sha23/Yin_U001.md#rouche-disk), the two functions have the same number of interior zeros counted with multiplicity.
I use this disk form of Rouché's theorem throughout, at the inspected scope of the corollary and its argument principle input.
A zero in this fixed disk already contradicts (1) and the assumed convergence of the measures.
We may henceforth take \(s,k\to\infty\).

<a id="blocks"></a>
## Summing consecutive terms near a root of unity

Take \(q\in\{3,5\}\), a primitive \(q\)-th root \(\zeta\) and
\[
 r_3=\frac{37}{50},\qquad r_5=\frac56,\qquad
             2r_q^q+r_q^{2q}<1.                                     \tag{9}
\]
Indeed \(2\cdot37^3\cdot50^3+37^6<50^6\) and \(2\cdot5^5\cdot6^5+5^{10}<6^{10}\).
For \(|w|\le r_q,\ |v|\le1\) consider the series
\[
 F_\zeta(w,v)=\sum_{j\ge0}(-1)^j\zeta^{j(j+1)/2}w^j
        \prod_{\ell=0}^{j-1}
            \frac{1-\zeta^{-\ell}v}{1-\zeta^{2+\ell} w^2v}.
 \tag{10}
\]
It describes (5) with \(w=z^s,\ v=z^k\) when the remaining powers of \(z\) of fixed exponent tend to the corresponding powers of \(\zeta\).

In (10) the term at \(j+q\) is the term at \(j\) multiplied by
\[
 B_\zeta(w,v)=-w^q\frac{1-v^q}{1-w^{2q}v^q}.
\]
Indeed \(q\) is odd, \(qj+q(q+1)/2\) is divisible by \(q\), and \(\prod_{\ell=0}^{q-1}(1-\zeta^\ell x)=1-x^q\).
The multiplicative identity holds also when a numerator vanishes.
The multiplier has modulus at most \(2r_q^q/(1-r_q^{2q})<1\).
Summing the first \(q\) terms and their translates gives
\[
 \begin{split}
 A_\zeta(w,v)&=\sum_{j=0}^{q-1}(-1)^j\zeta^{j(j+1)/2}w^j
   \prod_{\ell=0}^{j-1}(1-\zeta^{-\ell}v)
   \prod_{\ell=j}^{q-2}(1-\zeta^{2+\ell}w^2v),\\
 F_\zeta(w,v)&=
 \frac{A_\zeta(w,v)}
 {(1-B_\zeta(w,v))\prod_{\ell=0}^{q-2}(1-\zeta^{2+\ell}w^2v)}.
 \end{split}                                                         \tag{11}
\]
The denominator is nonzero throughout this range.

We need a uniform tail estimate for (5) even when the last terms have \(k-\ell\) small.
Write \(T_j\) for its \(j\)-th summand.
For \(j+q\le k\), \(0<|z|<1\), the multiplier taking \(T_j\) to \(T_{j+q}\) is
\[
 -z^{q(s+j)+q(q+1)/2}
 \frac{\prod_{i=0}^{q-1}(1-z^{-i}z^{k-j})}
      {\prod_{i=0}^{q-1}(1-z^i z^{2s+k+2+j})}.
\]
As \(z\to\zeta\), both polynomials \(\prod_{i=0}^{q-1}(1-z^{\pm i}x)\) tend uniformly for \(|x|\le1\) to \(1-x^q\), by their finitely many coefficients.
At \(|z|^s\le r_q\) the two arguments have moduli at most one and \(r_q^2\), respectively.
By (9) choose \(\epsilon>0\) small enough that
\[
 \rho=\frac{r_q^q(2+\epsilon)}{1-r_q^{2q}-\epsilon}<1
\]
with positive denominator.
In a fixed neighborhood of \(\zeta\) the multiplier has modulus at most \(\rho\).
For \(0\le j<q\) with \(j\le k\) the terms have modulus at most \((2/(1-r_q^2))^j\).
Consequently every term through the final incomplete block is bounded by \(C_q\rho^{\lfloor j/q\rfloor}\) with \(C_q=(2/(1-r_q^2))^{q-1}\).
Extending by zero for \(j>k\) preserves the bound.

<a id="branches"></a>
## Returning one zero to many disjoint disks

Pass to a subsequence on which \(k/s\to\lambda\in[0,\infty]\).
Set \(p=1+\lambda\), allowing infinity.
For \(0\le j<s\) define
\[
 \xi_j=e^{2\pi i j/s},\qquad \eta_j=e^{2\pi i jk/s},\qquad
 z_j(u)=\xi_j e^{u/s}.
\]
Thus \(z_j(u)^s=e^u\) and \(z_j(u)^k=\eta_j e^{(k/s)u}\).
For finite \(\lambda\) take \(|\eta|=1\) and put \(V(u)=\eta e^{\lambda u}\).
For \(\lambda=\infty\) put \(V(u)=0\) and impose no condition on \(\eta_j\).

It suffices to find \(\zeta\) and, when needed, \(\eta\) satisfying both conditions below.

1. For each fixed neighborhood of \((\zeta,\eta)\) in the product of the two unit circles, the proportion of indices \(j\) with \((\xi_j,\eta_j)\) in the neighborhood has positive lower limit.
   In the infinite case this condition concerns only \(\xi_j\) and \(\zeta\).
2. The function \(A_\zeta(e^u,V(u))\) has a zero in \(\Re u<\log r_q\).

To see why these suffice, write \(f(u)=F_\zeta(e^u,V(u))\) on this half-plane.
By (11) it is holomorphic and has the same zeros as the numerator.
It tends to one as \(u\) tends to \(-\infty\) along the real axis by (11), since \(A_\zeta(0,v)=1\) and \(|V(u)|\le1\).
Take a closed disk \(K\) of radius less than \(\pi\) around the indicated zero, contained in the half-plane, with boundary minimum \(m_0=\min_{\partial K}|f|>0\).

For any sequence of indices with \(\xi_j\to\zeta\) and, in the finite case, \(\eta_j\to\eta\), the functions \(H_{n,k}(z_j(u))\) converge uniformly on \(K\) to \(f(u)\).
Indeed \(z_j(u)\to\zeta\) and \(z_j(u)^k\to V(u)\) uniformly there.
In the infinite case use \(\max_K\Re u<0\).
For each fixed summation index in (5) the powers \(z^{k-\ell}\) and \(z^{2s+k+2+\ell}\) become \(z^{-\ell}z^k\) and \(z^{2+\ell}(z^s)^2z^k\), respectively.
Their limits give the factors in (10), and the [uniform tail estimate](#blocks) completes the convergence because \(|z_j(u)|^s=|e^u|<r_q\).

It follows that there is a fixed neighborhood as in condition 1 such that, sufficiently far along the subsequence, every index in this neighborhood satisfies
\[
 \max_{\partial K}|H_{n,k}(z_j(u))-f(u)|<m_0.
\]
Otherwise we could take failing indices in successively smaller neighborhoods along a further subsequence, contradicting the uniform convergence just proved.
Both functions are holomorphic on a neighborhood of \(K\) since there \(\Re u<\log r_q<0\) and \(|z_j(u)|<1\), so the [disk comparison](../audits/literature/Sha23/Yin_U001.md#rouche-disk) supplies a zero of \(H_{n,k}(z_j(u))\) inside \(K\) for each of these indices.

If \(z_j(u)=z_{j'}(u')\) for \(u,u'\in K\), taking \(s\)-th powers gives \(e^u=e^{u'}\).
The diameter of \(K\) is less than \(2\pi\), hence \(u=u'\) and \(j=j'\).
We obtain at least \(\kappa s\) distinct roots of \(P_{n,k}\) for some fixed \(\kappa>0\), each of modulus less than \(r_q^{1/s}\).
By (1),
\[
                   m(P_{n,k})\ge\kappa\log(1/r_q)>0.                 \tag{12}
\]
The constants here may depend on the subsequence and its chosen disk.

<a id="phases"></a>
## Which pairs of phases occur together?

For \(\lambda=\infty\) the equally spaced points \(\xi_j\) meet the first condition for each \(\zeta\).
Suppose now that \(\lambda\) is finite.
If \(\lambda=a/b\) in lowest terms with \(a\ge0,\ b\ge1\), pass to a subsequence on which either \(|bk-as|\to\infty\) or
\[
                         bk-as=c                                     \tag{13}
\]
for a fixed integer \(c\).
In (13) we have \(a\ge1\) since \(k\to\infty\).

If \(\lambda\) is irrational or \(|bk-as|\to\infty\) in the rational case, every pair \((\zeta,\eta)\) meets condition 1.
For fixed integers \(A,B\), the mean of \(\xi_j^A\eta_j^B\) equals the indicator of \(s\mid A+Bk\) by geometric summation.
For \((A,B)\ne(0,0)\) this indicator is eventually zero.
Indeed \(B=0\) is immediate, and for \(B\ne0\) an infinite subsequence of divisibilities would give integers \((A+Bk)/s\) tending to \(B\lambda\).
They must stabilize at that integer.
This forces rational \(\lambda=a/b\) and \(B(bk-as)=-bA\) along the subsequence.
The means therefore converge to product arclength integrals for trigonometric polynomials.
For continuous functions use [the elementary approximation in C904 v276](Yin_C_G0904_v276.md#moving).
Convolution in each variable with \(M^{-1}|1+z+\cdots+z^{M-1}|^2\) gives uniform approximation as \(M\to\infty\).
Indeed the kernels have integral one and their mass outside each neighborhood of one tends to zero by the geometric sum.
Apply this to a continuous function between zero and one supported inside the requested neighborhood and positive on a smaller open set.

In (13) precisely the pairs with \(\eta^b=\zeta^c\) meet condition 1.
Necessity follows from \(\eta_j^b=\xi_j^c\).
For sufficiency write \(\zeta=e^{2\pi i x}\) with \(0<x<1\), as applies to all our primitive third and fifth roots.
Then
\[
 \eta_j=\exp\left(2\pi i\left(\frac{aj}{b}+\frac{c}{b}\frac js\right)\right).
\]
Replacing \(j/s\) by \(x\) on the right, the choices of \(j\bmod b\) give all \(b\)-th roots of \(\zeta^c\) since \(a,b\) are coprime.
Fix a residue giving \(\eta\) and take \(j/s\) in a sufficiently small fixed interval about \(x\).
The proportion tends to the length of the interval divided by \(b\).
For \(\zeta=1\) the same reasoning uses a one-sided interval at zero.

<a id="third"></a>
## A zero near a third root of unity

Take \(q=3,\ \omega=\zeta=e^{2\pi i/3}\) and put
\[
 f_1(w)=1-\omega w+w^2,\qquad
 f_2(w)=1-\omega^2 w+w^2,\qquad R(w)=\omega f_1(w)/f_2(w).
\]
Writing out the three terms of (11) gives
\[
 \begin{aligned}
 A_\omega(w,v)
 &=(1-\omega^2 w^2v)(1-w^2v)
      -\omega w(1-v)(1-w^2v)+w^2(1-v)(1-\omega^2 v)\\
 &=(1-wv)\big(f_1(w)-\omega^2 wv f_2(w)\big).
 \end{aligned}                                                       \tag{14}
\]
In the lower half of \(0<|w|<1\), the imaginary part of \(w+w^{-1}\) is positive.
Thus \(f_2\) has no zero there.
The equation \(w+w^{-1}=\omega\) has exactly one solution \(w_0\) in the unit disk, since its two roots have product one and neither lies on the circle.
The solution lies in the lower half-plane, and
\[
 \sqrt3/2=\Im(w_0+w_0^{-1})\le |w_0|^{-1}-|w_0|.
\]
For \(r=r_3\) we have \(r^{-1}-r=1131/1850<613/1000<\sqrt3/2\), so \(|w_0|<r\).
This gives condition 2 directly for \(\lambda=\infty\).

For finite \(\lambda\) when all phase pairs are available, follow the segment from zero to \(w_0\).
The continuous function \(|R(w)|-|w|^p\) starts at one and ends at \(-|w_0|^p\).
At an interior zero choose \(u\) with \(e^u=w\) and set \(\eta=R(w)e^{-pu}\).
Then \(|\eta|=1\) and \(wV(u)=R(w)\), so (14) gives condition 2.

For finite \(p\ge6\) we can accommodate every prescribed \(|\eta|=1\), including those required by (13).
Use the logarithm with argument in \((-\pi,0)\) on the open lower half-disk of radius \(r\).
There \(w^p=\exp(p\log w)\) extends continuously to the boundary, with value zero at the origin.
On the real diameter \(|R|=1\).
On the lower circular arc write \(w+w^{-1}=x+iy\), where \(0\le y\le r^{-1}-r\).
For \(d_0=\sqrt3/2\) we get
\[
 |R(w)|^2=\frac{(x+1/2)^2+(d_0-y)^2}{(x+1/2)^2+(d_0+y)^2},
 \qquad
 |R(w)|\ge\frac{d_0-y}{d_0+y}
 >\frac{860-613}{860+613}>\frac16>r^6.                              \tag{15}
\]
Here \(d_0>860/1000\) and \(6\cdot37^6<50^6\).
The denominator \(f_2\) is nonzero on the closed half-disk, by the sign of the imaginary part and its value at zero.

For \(0\le t\le1\) the functions \(R(w)-t\eta w^p\) have no boundary zeros by (15) and the real diameter estimate.
The set of \(t\) giving an interior zero is closed by compactness of the closed half-disk and joint continuity.
For any \(t\) in the set, take a small closed disk about an interior zero, contained in the open half-disk and with no zeros on its boundary.
Such a disk exists because the function is holomorphic in the open half-disk and has nonzero boundary values, hence is not identically zero.
On this disk the difference between the two functions at parameters \(t'\) and \(t\) has modulus at most \(|t'-t|r^p\).
For \(t'\) sufficiently close to \(t\) this is less than the positive boundary minimum of \(|R(w)-t\eta w^p|\).
The [disk comparison](../audits/literature/Sha23/Yin_U001.md#rouche-disk) gives an interior zero for \(t'\), proving openness relative to \([0,1]\).
The set contains zero because of \(w_0\), so it contains one.
At a resulting zero take \(u=\log w\).
Then \(wV(u)=\eta w^p=R(w)\), as needed.

For (13) with \(a=b=c=1\) the phase \(\eta=\omega\) is forced at \(\zeta=\omega\).
Here \(v=\omega w\) and the second factor in (14) equals \((1-\omega w)(1+\omega^2w^3)\).
All its zeros lie on the circle, as do the zeros of \(1-\omega w^2\).
This is why the next test uses another root of unity.

<a id="fifth"></a>
## A polynomial test for the remaining rational slopes

Under (13) set \(h=a+b\) and take \(1<h/b\le6\), allowing the overlap at six.
For \(q=5\) take each primitive fifth root \(\zeta\) and choose any \(\psi\) with \(\psi^b=\zeta^c\).
Consider
\[
       D_{\zeta,\psi}(t)=A_\zeta(t^b,\psi t^a).
 \tag{16}
\]
It has constant term one and degree at most \(4(h+b)\).
Indeed the \(j\)-th summand in (11) has degree at most \(bj+aj+(4-j)(2b+a)\).
A root \(t_0\) of (16) with \(|t_0|^b<5/6\) suffices.
Choose any logarithm \(L\) of \(t_0\) and put \(u=bL\).
Then \(e^u=t_0^b,\ \Re u<\log r_5\), and \(\psi e^{\lambda u}=\psi t_0^a\).
Condition 1 holds for \(\eta=\psi\) by [the exact phase calculation](#phases).
Thus a root for just one allowed pair gives both conditions.

If there is no such root for any allowed pair, write each polynomial as \(\prod_i(1-\gamma_i t)\) counting multiplicities, with the empty product permitted.
Then \(|\gamma_i|\le(6/5)^{1/b}\) and (8) gives, for every integer \(J\ge1\),
\[
 \left|L_{Jb}(D_{\zeta,\psi})\right|
   =\left|\sum_i\gamma_i^{Jb}\right|
   \le4(h+b)(6/5)^J.                                                 \tag{17}
\]
The minus sign in \(L_{Jb}=-\sum_i\gamma_i^{Jb}\) disappears under the absolute value.

To sum over the four possible \(\zeta\), expand \(A_\zeta(w,v)\) and its formal logarithm in \(w,v\).
Every monomial \(w^d v^e\) in either expansion has \(0\le e\le d\).
In (11) the first product has \(v\)-degree at most \(j\) and comes with \(w^j\), while each \(v\) in the second product brings two powers of \(w\).
The constraint is preserved under products and therefore also holds for the logarithm, whose expansion in \(A_\zeta-1\) is finite at each \(w\)-degree.
In (16) a contribution at degree \(Jb\) has \(bd+ae=Jb\), hence
\[
 e=b\ell,\qquad d=J-a\ell,\qquad
            0\le\ell\le\lfloor J/h\rfloor,\qquad
 \psi^e=\zeta^{c\ell}.                                               \tag{18}
\]
Indeed with \(C_{d,e}=[w^d v^e]\log A_\zeta(w,v)\) we get
\[
 L_{Jb}(D_{\zeta,\psi})=Jb
       \sum_{\ell=0}^{\lfloor J/h\rfloor} C_{J-a\ell,b\ell}\,\zeta^{c\ell}
\]
by taking the logarithm in (16) and applying \(t\,d/dt\).
This proves that \(L_{Jb}\) depends on \(\psi\) only through \(\zeta^c\).
In particular \(c\) may be reduced modulo five for this coefficient even if the original relation (13) has negative \(c\).

<a id="counts"></a>
## The finite inequalities at fifth roots

The [program and parameters in J226](../computations/programs/Yin_J_G0226/readme.md#statement) implement (8) directly.
For a vector of five integers \(x=(x_0,\ldots,x_4)\) put
\[
 S(x)=\sum_{\substack{\zeta^5=1\\\zeta\ne1}}
           \left|\sum_{i=0}^4 x_i\zeta^i\right|^2
       =5\sum_{i=0}^4 x_i^2-\left(\sum_{i=0}^4 x_i\right)^2.          \tag{19}
\]
Indeed summing first over all five roots kills each cross term and the last square removes the value at one.
This uses the four evaluations of a single coefficient expression at the four primitive roots.

For \(h>10\) take \(J=10\) in (18).
Only \(\ell=0\) occurs, so \(L_{10b}(D_{\zeta,\psi})\) equals \(b\) times \(L_{10}\) of
\[
 A_\zeta(t,0)=\sum_{j=0}^4(-t)^j\zeta^{j(j+1)/2}.
\]
The factor \(b\) comes from differentiating after \(t\mapsto t^b\).
Applying (8) with \(\zeta^5=1\) gives the [vector in J226](../computations/programs/Yin_J_G0226/readme.md#results)
\[
 x=(-159,35,-30,95,55),\qquad S(x)=197264.
\]
We have \(5^{20}S(x)>4\cdot28^2\cdot6^{20}\).
Because \(4(h+b)\le28b\), (19) after multiplication by \(b^2\) contradicts (17).

For \(2\le h\le10\) take \(J=30\).
Run over \(1\le b<h,\ \gcd(h,b)=1,\ h\le6b\), and \(0\le c<5\).
For each triple, compute (8) in \(\mathbb Z[Q]/(Q^{5b}-1)\) with \(\zeta=Q^b,\ \psi=Q^c\) in (16).
The symbol \(Q\) here is an indeterminate.
A power \(Q^i\) shifts the array of \(5b\) coefficients by \(i\) cyclically.
In particular the substitution allows negative exponents of \(Q\).
Each primitive \(\zeta\) is obtained by evaluating \(Q\) at some \(b\)-th root of \(\zeta\).
Its \(c\)-th power then gives one allowed \(\psi\), and (18) handles every other choice at the same \(\zeta\).

For clarity, the computation starts each summand with
\[
 (-1)^j t^{bj}Q^{bj(j+1)/2}.
\]
For \(0\le i<j\) it multiplies by \(1-t^a Q^{c-bi}\), and for \(j\le i\le3\) it multiplies by \(1-t^{2b+a}Q^{c+b(2+i)}\).
These are the two products in (11).
Each monomial at degree \(Jb\) in (8) has \(Q\)-exponent divisible by \(b\) by the same exponent count as (18).
The [integer calculation](../computations/programs/Yin_J_G0226/readme.md#results) checks this support and extracts \(x_i\) at indices \(bi\) for \(0\le i\le4\).
Over the \(27\) pairs and five residues it gives
\[
 \min S(x)=32374516126\quad\text{at }(h,b,c)=(2,1,1).
\]
For each triple, \(5^{60}S(x)>4[4(h+b)]^2\,6^{60}\).
Even replacing \(4(h+b)\) by \(76\) on the right gives a strict inequality at the displayed minimum.
This again contradicts (17).
Thus at least one allowed pair gives the required zero of (16) for every slope and residue in this range.

<a id="conclusion"></a>
## Total mass and the remaining factor question

The [bounded parameter cases](#fixed) force both \(s\) and \(k\) to tend to infinity on a sequence of positive measures tending to zero.
After extraction the [phase alternatives](#phases) cover all possible limits of \(k/s\).
The [third roots](#third) give a zero when the limit is infinite, when all phase pairs are available or when \(1+\lambda\ge6\).
For the remaining exact relations the [fifth roots](#fifth) give a zero by the [integer inequalities](#counts).
In every case (12) contradicts convergence to zero on that subsequence.
This proves the existence of the absolute gap in (2) without specifying its size.

The disjoint disks count roots of the whole polynomial.
Any sequence of noncyclotomic irreducible factors with positive measures tending to zero must have \(d/(s+1)\to\infty\) by (3).
The disk argument supplies no lower bound for the fraction of these roots in a specified factor.
Its complementary factors could account for the mass in (12).
There is also no reduction of arbitrary small positive measures in the [joint problem](../tasks/Yin_T_G0002_v1.md#contract) to this family.

## Assessment history

### Decision gap-for-the-complete-sum

| Field | Value |
| --- | --- |
| date | 2027-01-01T10:45 |
| status | proved |
| reason | I accept (2) and (3) after R3278 and R3279. The quotient keeps the two phases coupled where an integer relation persists. In the coupled range the fifth root argument covers the missing cases, and disjoint branch images give positive total interior mass. I reran the fixed J226 script. Both reviewers checked its calculations independently. R3278 read the suggested verification methods in J226 before finishing its initial assessment, and R3279 omitted the suggestion section. I rely on their explicit mathematical checks and separate coefficient derivations. The attribution requests are covered by the Nat26 inspection of (17.2.27), (17.2.32) and (17.2.35) and the existing Tao10 check of the product Fejér kernel. The complete gap does not give a uniform bound for an individual factor. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1027 v1](#statement) | A uniform positive gap for the complete normalized elementary symmetric sum, with a separate degree-dependent estimate for each noncyclotomic irreducible factor. |
| argument | [Finite quotient](#quotient) | Recurrence, normalizations, polynomial properties, two controls and exact series. |
| argument | [Individual factor](#factors) | Width of the annulus and application of the second moment. |
| argument | [Bounded parameters](#fixed) | Sparse multiplication or a fixed limiting analytic function with an interior zero. |
| argument | [Blocks at a root of unity](#blocks) | Uniform tails and the limiting numerator. |
| argument | [Many inverse images](#branches) | Rescaling and the count of disjoint disks. |
| argument | [Actual phase constraints](#phases) | Independence or a fixed affine relation with the inherited phases. |
| argument | [Third roots](#third) | Independent phases and the full large slope range. |
| argument | [Fifth roots](#fifth) | Coupled rational slopes and the root sum test. |
| argument | [Exact finite inequalities](#counts) | Coefficient arrays and the cut at height ten. |
| argument | [Total mass](#conclusion) | Exhaustion of subsequences and the unresolved distribution over factors. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure in terms of roots. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula. |
| dependency | [../ledger/Yin_L_G0457_v3.md](../ledger/Yin_L_G0457_v3.md#gaussian-finite-cancellation) | Finite product identity also proved directly here. |
| dependency | [C855 v2](Yin_C_G0855_v2.md#statement) | Universal second moment estimate. |
| dependency | [C855 v2](Yin_C_G0855_v2.md#raw-p-two-norm-descent) | Use at actual degree on the root of one factor. |
| dependency | [DS17](../audits/literature/DS17/Yin_U001.md#ds17-u001) | Bounded number of terms after the indicated multiplication. |
| dependency | [Sha23](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Persistence of a zero on a comparison disk. |
| dependency | [C904 v276](Yin_C_G0904_v276.md#moving) | Approximation on the torus. |
| dependency | [../computations/programs/Yin_J_G0226/readme.md](../computations/programs/Yin_J_G0226/readme.md#statement) | Finite coefficient recurrence and input lists. |
| dependency | [../computations/programs/Yin_J_G0226/readme.md](../computations/programs/Yin_J_G0226/readme.md#results) | Exact integer comparisons at the selected indices. |
| support | [../ledger/Yin_L_G0457_v3.md](../ledger/Yin_L_G0457_v3.md#gaussian-eight-term-full-cost) | Adjacent Gaussian differences for comparison. |
| support | [../audits/literature/Nat26/readme.md](../audits/literature/Nat26/readme.md#finite-q-binomial) | Attribution of the finite product and recurrence. |
| support | [Tao10](../audits/literature/Tao10/Yin_U001.md#fejer-rate) | Qualitative Fejér approximation by a product of the kernels. |
| review | [R3278](../audits/reviews/Yin_R_G3278_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3279](../audits/reviews/Yin_R_G3279_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-gap-for-the-complete-sum)
