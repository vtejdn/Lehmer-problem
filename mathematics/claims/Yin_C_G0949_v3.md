---
author: Yin
---

# How many roots can an integral factor retain after contraction?

<a id="origin"></a>
## The cost of discarding roots

On 28 December 2026 UTC I coordinated this test for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [common problem](../tasks/Yin_T_G0002_v1.md#contract) and [S37](../strategies/Yin_S_G0037.md#mechanisms).
In working draft D40 a strategy delegate excluded bounded cofactors at bounded total displacement by a periodicity test and an integral quotient.
The same delegate suggested applying the line argument for the largest real part to sums of roots.
I use that suggestion to control the total displacement and extend the moment comparison to a logarithmic interval.
Given those two estimates, a second delegate developed the integer determinant and denominator argument in D41, including the use of both signs of the moment index.
I give the combined argument with a variable displacement exponent, allowing the integral divisor to include other factors and repetitions.
This version retains the [earlier contraction](Yin_C_G0949_v1.md#test) and strengthens its cofactor test.
The [reverse construction](Yin_C_G0949_v2.md#equivalence) starts with a different input and does not require the hypotheses here.

<a id="statement"></a>
## Displacements, distinct roots and integral factors

Let \(P=Q^\sharp\) range over monic irreducible reciprocal integer polynomials of degree \(2g\) with constant coefficient one and positive [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) \(\mu=m(P)\to0\).
Here \(U^\sharp(Z)=Z^{\deg U}U(Z+Z^{-1})\) and \(Q\) is monic integral by expansion of the symmetric Laurent polynomial \(Z^{-g}P(Z)\).
We have \(g\to\infty\) by [bounded degree finiteness](Yin_C_G0933_v35.md#records).
Write \(x_1,\ldots,x_g\) for the roots of \(Q\).
Take arbitrary real \(0<a<1\), \(\delta=1-a\) and \(|b_i|\le2\delta\) with the \(b_i\) real.
Use the [finite free addition of v1](Yin_C_G0949_v1.md#test)
\[
 A(T;u,b)=\frac{1}{g!}\sum_{\pi\in S_g}\prod_i(T-u_i-b_{\pi(i)}),
 \qquad H(T)=A(T;ax,b),\qquad R=g\delta .
\]
Let \(K\) be any monic integral factor of \(H\) over \(\mathbb C\), and set \(k=g-\deg K\).
An empty product is allowed.
Use natural logarithms and count all roots with multiplicities except when distinct roots are specified.

* If \(R\le g^{\rho+o(1)}\) for fixed \(0\le\rho<1/2\), then
  \[
               \liminf\frac{k\log\log g}{\log g}
                        \ge \frac14-\frac{\rho}{2}.                      \tag{A}
  \]
  No exterior root condition is needed for this assertion.
* Suppose \(H\) has a monic integral factor with a root outside \([-2,2]\).
  Let \(h\) count the distinct roots other than \(2,-2\) in the union of **all** monic integral factors of \(H\).
  Then
  \[
      h\to\infty,\qquad
      \delta\ll\frac{\log(2h)}h+\left(\frac{\mu^2}{h}\right)^{2/3}.      \tag{B}
  \]
  In particular if \(h\ge g^{\lambda+o(1)}\) for a fixed \(3/4<\lambda\le1\), every \(K\) as above satisfies
  \[
               \liminf\frac{k\log\log g}{\log g}
                        \ge\frac{\lambda}{3}-\frac14 .                 \tag{C}
  \]
  Indeed (B) gives \(\rho=1-2\lambda/3\) in (A).
  A single irreducible exterior factor of degree \(g^{1+o(1)}\) thus gives the constant \(1/12\), even after retaining the other integral factors.
* If \(R\le g^{-u+o(1)}\) for fixed \(u>0\), there is the further bound
  \[
               \liminf\frac{k}{\log g}
                          \ge\frac{\min(u,1/2)}{2\log 2}.              \tag{D}
  \]

These conclusions require no minimality hypothesis on \(P\).
For a shrinking [strict record](Yin_C_G0933_v35.md#records), existence of an exterior integral factor would already give a contradiction by v1.
The tests above concern the possibility of producing such factors from the more general input.

<a id="subsets"></a>
## The cost of many roots near one endpoint

For complex \(u\) and real \(b\), write \(y_1,\ldots,y_g\) for the roots of \(A(T;u,b)\) in decreasing order of real part, and \(r_1,\ldots,r_g\) for the decreasing real roots at \((\Re u,b)\).
I claim that
\[
      \sum_{i=1}^l\Re y_i\le\sum_{i=1}^l r_i\qquad (1\le l\le g).       \tag{E}
\]
Use the monic polynomial \(A_l\) on the list of sums of \(l\) different root occurrences.
Its coefficients are polynomial in \(u,b\) by symmetry in the roots, and the coefficient at index \(j\) in descending order is homogeneous of degree \(j\) by simultaneous scaling.
At real inputs the ordered subset sums are Lipschitz with constant \(l\) for the sum of the two maximum norms.
Indeed the [individual ordered roots](Yin_C_G0949_v1.md#real) satisfy this bound with constant one, and ordering preserves a uniform matching bound.

Apply [the line comparison of v1](Yin_C_G0949_v1.md#edge) to \(A_l\).
For clarity write \(u=U+\mathrm iV\), take \(t>\sum_{i=1}^l r_i\) and \(\eta\) real.
In the real variable \(w\) the polynomial
\[
                       A_l(tw+\eta;wU+V,wb)
\]
has degree \(\binom gl\) with leading coefficient \(A_l(t;U,b)\ne0\).
The ordered real roots in the first argument move by at most \(l\|V\|_\infty\) from the list with \(V=0\).
The latter list is obtained by multiplying the subset sums of the \(r_i\) by \(w\).
The line is below the entire list for large negative \(w\) and above it for large positive \(w\).
Every ordered branch crosses it, and \(j\) simultaneous crossings force multiplicity at least \(j\) by the Lipschitz bound and the product formula for the polynomial.
This accounts for its entire degree.
At \(w=-\mathrm i\) homogeneity therefore gives \(A_l(t+\mathrm i\eta;u,b)\ne0\), proving (E).

Let \(\sigma\in\{1,-1\}\) be chosen so that at most half the entries of \(\sigma b\) are positive.
Under the exterior hypothesis in (B), [v1, (2)](Yin_C_G0949_v1.md#factor) applied to a monic irreducible integral factor with an exterior root gives \(\delta\to0\).
In \(\sigma\Re x\) replace each entry above two by two.
At most \(g/4\) entries exceed \(7/4\) eventually by [the phase estimate in v1](Yin_C_G0949_v1.md#angles).
Apply the binary comparison in [v1, (7)](Yin_C_G0949_v1.md#edge) to the clipped list scaled by \(a\), with second list \(\sigma b\).
The top entry bound there is now \(2a\), and \(\min(a/4,2\delta)=2\delta\) eventually.
Hence all the real output roots are at most \(2-c_1\delta\) with \(c_1=1/64\).

Restoring the clipped entries moves every ordered root weakly upward.
Their total movement is the change in the sum of the entries, by the coefficient of degree \(g-1\).
For the [radial cost](Yin_C_G0949_v1.md#test) \(v_i=\operatorname{arcosh}((|x_i-2|+|x_i+2|)/4)\), we have \(|\Re x_i|\le2\cosh v_i\) and \(\sum v_i=\mu\).
The total movement is therefore \(O(\sum v_i^2)=O(\mu^2)\).
The sum of positive parts above a threshold equals the maximum over prefix lengths, including zero, of the prefix sum minus the length times the threshold.
Applying (E) with the signed lists \(a\sigma x,\sigma b\) gives
\[
                \sum_{H(y)=0}(\sigma\Re y-2+c_1\delta)_+
                          \ll\mu^2 .                                  \tag{F}
\]

<a id="density"></a>
## Counting distinct roots at the same endpoint

Let \(U\) be the product of the distinct monic integral irreducible factors under consideration, omitting \(T-2,T+2\).
Equivalently take once every monic irreducible factor over \(\mathbb Q\) of every monic integral divisor of \(H\), with those omissions.
These factors are integral by [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products).
They divide \(H\) simultaneously since distinct irreducibles have disjoint root lists.
Thus \(\deg U=h\), the lift \(U^\sharp\) is squarefree and \(m(U^\sharp)\le m(H^\sharp)<\mu\) by [v1, (1)](Yin_C_G0949_v1.md#test).
The exterior hypothesis gives \(h\to\infty\) by bounded degree finiteness.

Put \(D=2h\).
For the \(D\) roots \(\beta_j=e^{t_j+\mathrm i\theta_j}\) of \(U^\sharp\) use the reflected sums \(S_n=\sum_j e^{-n|t_j|+\mathrm i n\theta_j}\).
The [discriminant argument of C147 v45, (2)](Yin_C_G0147_v45.md#energy) works here even at torsion roots.
Indeed for \(r=e^{-2/D}\), \(z_j=e^{-|t_j|+\mathrm i\theta_j}\) one has
\[
 \sum_{n\ge1} r^n|S_n|^2/n=-\sum_{i,j}\log|1-rz_i\bar z_j|.
\]
Diagonal factors are at least \(1-r\).
Off the diagonal,
\[
 |1-rz_i\bar z_j|\ge\sqrt r\,|1-z_i\bar z_j|
  \ge\frac{\sqrt r\,|\beta_i-\beta_j|}
            {\max(1,|\beta_i|)\max(1,|\beta_j|)}
\]
by reflection and \(|1-u\bar v|\ge|u-v|\) on the closed disk.
Consequently the sum is \(O(D\log(2D))\) by the nonzero integer discriminant and the bound on the measure.

For \(0<v\le1\) use the periodic triangle of height one and half-width \(v\) centered at zero if \(\sigma=1\) and at \(\pi\) otherwise.
Its sum over the \(D\) phases is
\[
      \frac{Dv}{2\pi}+O\left(\sqrt{D\log(2D)}
                                      +\frac{\log(2D)}{v}\right).
\]
Indeed [the triangular test in v1](Yin_C_G0949_v1.md#angles) uses coefficients bounded by \(O(\min(v,1/(vn^2)))\), Cauchy–Schwarz up to \(D\), phase replacement at cost at most \(2n\) per frequency, and the trivial bound \(D\) thereafter.
Take \(v=\sqrt{c_1\delta/2}\).
If \(\delta\le C\log(2h)/h\) for a sufficiently large absolute \(C\), (B) already holds.
Otherwise the triangle detects \(\gg h\sqrt\delta\) phases by domination of the error.
Each inverse pair gives at most two of them.
Each corresponding trace satisfies \(\sigma\Re y\ge2\cos v\ge2-c_1\delta/2\).
Equation (F) now gives \(h\delta^{3/2}\ll\mu^2\), completing (B).

<a id="interval"></a>
## Moment comparison through a logarithmic interval

Now assume \(R\le g^{\rho+o(1)}\) with \(0\le\rho<1/2\), and set \(\sigma_0=1/2-\rho>0\).
For a monic polynomial \(U\), let \(S_{2n}(U)\) denote the sum of the \(2n\)-th powers of the roots of \(U^\sharp\), counting multiplicities.
Equivalently it is the sum over roots of \(U\) of the polynomial \(T_{2n}\), where \(T_j(2\cos\theta)=2\cos(j\theta)\).
Use the recurrence in [v1, (4)](Yin_C_G0949_v1.md#angles).
For any fixed \(c\ge4\), put \(N=\lfloor c\log g\rfloor\).
I claim
\[
 S_{2n}(H)-S_{2n}(Q)=-4nR+e_n,\qquad
 \max_{1\le n\le N}|e_n|\le Rg^{-1/2+o(1)}
                         \le g^{-\sigma_0+o(1)}.                   \tag{1}
\]

Write \(b_i=\delta c_i\), \(\bar c=g^{-1}\sum_i c_i\), and use
\(H_s(T)=A(T;(1-s)x,sc_{\rm list})\) for \(0\le s\le1\), where \(c_{\rm list}=(c_i)_i\).
The [moment argument in v1](Yin_C_G0949_v1.md#moments) gives a polynomial \(B(s)=S_{2n}(H_s)\) of degree at most \(2n\) and
\[
                  B'(0)=\sum_i T_{2n}'(x_i)(\bar c-x_i).
\]
Here the \(x_i\) are distinct since \(P\) is irreducible in characteristic zero.
By [contraction](Yin_C_G0949_v1.md#test), including the endpoints by continuity, \(|B(s)|\le2g\exp(2n\mu)\) on that interval.
To bound the second derivative, expand \(B(s)\) in \(T_j(4s-2)\) for \(0\le j\le2n\).
The coefficients are bounded by the supremum of \(|B|\) by Fourier integration at \(4s-2=2\cos\theta\).
For \(j\ge1\),
\[
 T_j'(2\cos\theta)=j\frac{\sin(j\theta)}{\sin\theta}
         =j\sum_{l=0}^{j-1}e^{\mathrm i(j-1-2l)\theta}.
\]
Thus \(\sup_{[-2,2]}|T_j'|\le j^2\), and grouping opposite terms expresses this derivative as a sum of at most \(j\) polynomials \(T_m\) or constants with coefficients at most \(j\).
Consequently \(\sup_{[-2,2]}|T_j''|\le j^4\), and \(\sup_{[0,1]}|B''|\ll g n^5\exp(2n\mu)\).

Uniformly for \(1\le j\le2N\) the sum of \(T_j\) over \(Q\) is \(O(\sqrt{jg\log(2g)}+j\mu e^{j\mu})\).
Indeed the reflected energy used above at degree \(2g\) bounds the reflected sum by the first term, since \(j\le 2g\) eventually.
Changing the reflected radii to the original ones costs at most \(2j\mu e^{j\mu}\) by the mean value theorem and the sum of the positive logarithms.
In \(T_{2n}'\) only the odd cosine frequencies occur, with coefficients as in [v1, (9)](Yin_C_G0949_v1.md#moments).
Multiplication by \(2\cos\theta\) contributes the constant \(4n\), and the sum of the absolute coefficients on all other frequencies in \((\bar c-x)T_{2n}'(x)\) is \(O(n^2)\).
Since \(\exp(2N\mu)=g^{o(1)}\), we have \(B'(0)=-4ng+O(g^{1/2+o(1)})\).
Taylor's formula at \(s=\delta\) gives (1), as
\(\delta^2 g^{1+o(1)}=R^2g^{-1+o(1)}\le Rg^{-1/2+o(1)}\).

<a id="quotient"></a>
## Keeping the discarded traces in a formal quotient

Fix \(0<C_0<\sigma_0\).
To prove (A), suppose along a subsequence that
\[
 V=H/K,\qquad d=2\deg V=2k\le C_0\frac{\log g}{\log\log g}.           \tag{2}
\]
Every violation of (A) gives such a subsequence for some \(C_0\).
Let \(\lambda_1,\ldots,\lambda_d\) be the squares of all roots of \(V^\sharp\).
They form inverse pairs and [the contraction in C949 v1](Yin_C_G0949_v1.md#test) gives
\[
 \sum_j\log^+|\lambda_j|\le 2\mu,\qquad
 \sum_j\big|\log|\lambda_j|\big|\le4\mu.
\]
Consequently \(C(z)=\prod_j(1-\lambda_j z)\) has constant term and leading coefficient one and sum of absolute coefficients at most \(2^d e^{2\mu}\).
Define the integers \(D_n=S_{2n}(K)-S_{2n}(Q)\) for \(n\ge1\).
By (1),
\[
 D_n=-4nR-\sum_j\lambda_j^n+e_n
 \quad(1\le n\le N).
\]
For a monic integral \(U\) the product \(W_U(z)=\prod_{U(x)=0}(1-(x^2-2)z+z^2)\) is integral by symmetry and has constant term one.
Its two factors at a given trace use the two squared roots of the lift.
In particular
\[
 J(z)=\exp\left(\sum_{n\ge1}D_n z^n/n\right)
     =W_Q(z)/W_K(z)\in 1+z\mathbb Z[[z]].                            \tag{3}
\]

<a id="matrix"></a>
## Recovering an integer near eight times the displacement

Extend \(D\) and \(e\) evenly to negative indices and put \(D_0=-d\), \(e_0=0\).
By inverse pairing \(D_n=-4R|n|-\sum_j\lambda_j^n+e_n\) for \(|n|\le N\).
Form the \(N\times N\) integer matrix
\[
 A_{uv}=D_{u-v+1}-2D_{u-v}+D_{u-v-1},\qquad 1\le u,v\le N .
\]
Thus
\[
 A=-8R I+E+\sum_{j=1}^{d} B_j,\qquad
 (B_j)_{uv}=-(\lambda_j+\lambda_j^{-1}-2)\lambda_j^{u-v},
 \qquad
 \|E\|_{\rm op}\le4N\max_{1\le n\le N}|e_n|
                  \le g^{-\sigma_0+o(1)}.
\]
The norm estimate follows from the maximum entry bound.
Each \(B_j\) has rank at most one, and each of its columns has Euclidean norm at most
\(9\sqrt N\exp(N\big|\log|\lambda_j|\big|)\) eventually, since the moduli tend uniformly to one.

Let \(M\) be a nearest integer to \(8R\).
Write \(A+MI=G+\sum B_j\), where \(G=(M-8R)I+E\) has operator norm at most \(0.51\) eventually.
For \(0\le i\le d\), the coefficient of \(t^i\) in \(\det(tI+A+MI)\) is a sum of at most \(N^d\) principal minors of order \(N-i\).
Expand each minor by multilinearity in its columns.
A term selecting two columns from the same \(B_j\) vanishes.
There are at most \((d+1)(N\max(1,d))^d\) choices for the at most \(d\) columns taken from the \(B_j\) and their distinct labels.
Every remaining column has norm at most \(0.51\).
Bounding the absolute determinant by the product of column norms gives the coefficient bound
\[
 N^d(d+1)(N\max(1,d))^d(9\sqrt N)^d
       \exp(4N\mu)\,0.51^{\,N-2d}.
\]
The logarithm is at most
\[
 \bigl((7/2)C_0+c\log(0.51)+o(1)\bigr)\log g,
\]
which tends to minus infinity.
Here the sum of absolute logarithmic radii is used only once, even when \(\mu\log g\) is unbounded.

These integer coefficients therefore vanish.
The real symmetric matrix \(A+MI\) has nullity at least \(d+1\), so over the complex numbers its kernel meets the kernel of \(\sum B_j\) in a nonzero vector.
Applying \(G\) to that vector gives
\[
             |M-8R|\le \|E\|_{\rm op}\le g^{-\sigma_0+o(1)}.              \tag{4}
\]

<a id="denominators"></a>
## The denominators of coefficients beyond the discarded degree

Put \(B=M/2\), \(w=z/(1-z)\) and \(F=J\exp(Bw)\).
Modulo \(z^{N+1}\) we have
\[
 F=C\exp\left((B-4R)w+\sum_{n=1}^{N}e_n z^n/n\right).
\]
In this truncated ring the sum of absolute coefficients is submultiplicative.
The exponent has norm at most \(N|B-4R|+N\max|e_n|\le g^{-\sigma_0+o(1)}\) by (1) and (4).
Since \(2^d e^{2\mu}=g^{o(1)}\), we have
\[
           |f_n|\le g^{-\sigma_0+o(1)},\qquad
           f_n=[z^n]F,\qquad d<n\le N.                              \tag{5}
\]
For \(0\le j\le n\) write \(a_{nj}=[z^n]Jw^j\in\mathbb Z\).
We have \(a_{nn}=1\) and
\[
                         f_n=\sum_{j=0}^n a_{nj} B^j/j!.
\]
For \(n=d+1\), \(2^n n! f_n\) is an integer congruent to \(M^n\) modulo two.
The multiplier is at most \(g^{C_0+o(1)}\), so (5) forces that integer to vanish.
Thus \(B\) is integral.

We show in increasing order that each prime \(p\le N\) divides \(B\).
Use the least multiple \(n\) of \(p\) strictly greater than \(d\).
For \(p\le d\) we have \(n\le d+p\le 2d\le N\) eventually, and for \(p>d\) we have \(n=p\).
In all cases
\[
                          n! f_n\equiv B^n\pmod p,                  \tag{6}
\]
since every term except \(j=n\) contains the factor \(n\) after clearing \(n!\).
It suffices to force \(f_n=0\).

For every prime \(q<p\), the inductive divisibility \(q\mid B\) cancels the entire \(q\)-part of \(j!\) in \(B^j/j!\), because \(\sum_{l\ge1}\lfloor j/q^l\rfloor\le j\).
Hence a common denominator for \(f_n\) is the part of \(n!\) supported on primes at least \(p\).
For \(p>d\) this denominator is just \(p\), so (5) suffices.
For \(p\le d\), fix \(0<\eta<1\) with \((1+\eta)C_0<\sigma_0\).
If \(p\le\eta d\), the whole factorial is bounded by \(g^{(1+\eta)C_0+o(1)}\) since \(n\le(1+\eta)d\).
If \(\eta d<p\le d\), then for sufficiently large \(d\) each prime \(q\ge p\) satisfies \(q^2>2d\) and occurs in \(n!\) at most \(2/\eta\) times.
The product of all primes up to \(2d\) is \(\exp(O(d))\), since the primes in \((m,2m]\) divide \(\binom{2m}{m}\le4^m\) in product and one may sum over dyadic \(m\) up to \(2d\).
Thus the remaining denominator is \(\exp(O_\eta(d))=g^{o(1)}\), also for bounded \(d\) by enlarging the constant.
In each case (5) makes the cleared coefficient an integer of absolute value less than one.
This proves the induction by (6).

The primes through \(N\) satisfy
\[
                \prod_{p\le N}p\ge\frac{2^N}{(N+1)N^{\sqrt N}}.
\]
Indeed \(\binom{N}{\lfloor N/2\rfloor}\ge2^N/(N+1)\), and its valuation at \(p\) is at most the number of powers \(p^l\le N\), by the factorial formula.
The contribution beyond the first copy of each prime is bounded by \(N^{\sqrt N}\).
Since \(|B|=O(g^{1/2})\) and \(c\ge4\), divisibility by the whole prime product gives \(B=M=0\).

<a id="small"></a>
## The residual displacement

By (4) we now have \(0<R\le g^{-\sigma_0+o(1)}\).
Through degree \(N\), (3) and (1) give
\[
                 J=C\exp\left(-4Rw+\sum_{n=1}^{N}e_n z^n/n\right).
\]
Replacing the exponential by \(1-4Rw\) in \((1-z)J\) costs at most
\[
 O\left(2^d e^{2\mu}
       \bigl(N Rg^{-1/2+o(1)}+N^2 R^2\bigr)\right)=o(R)
\]
in the truncated coefficient norm, by the exponential series and \(NR=o(1)\).
Since \([z^d]C=1\), this yields
\[
                      [z^{d+1}](1-z)J=-1-4R+o(R).
\]
The left side is integral and the right side is strictly between \(-2\) and \(-1\) eventually.
This contradiction also covers \(d=0\).

This proves (A).
For (D), suppose instead that \(R\le g^{-u+o(1)}\) with \(u>0\) and
\(d\le C_1\log g\) along a subsequence, for fixed \(C_1<\min(u,1/2)/\log2\).
Use (1) with \(\rho=0\) and \(c>\max(4,C_1+1)\).
We can apply (3) and the residual displacement argument immediately, without (4) or the denominator estimates.
Indeed the error divided by \(R\) is now bounded by \(g^{C_1\log2-\min(u,1/2)+o(1)}\), which tends to zero.
The same nonintegral coefficient proves (D).

<a id="limits"></a>
## What the factor test leaves open

One can take for \(K\) the product of all monic irreducible integral factors of \(H\) with their full multiplicities.
The lower bounds then count only what remains outside that product.
They exclude using the entire output, or keeping all but boundedly many roots, throughout the displacement range in (A).
For an exterior irreducible integral factor with bounded complementary degree, (C) itself gives a contradiction for every choice of shifts and \(0<a<1\).
The hypotheses still allow a smaller integral factor with many discarded roots.
The argument supplies no construction of such a factor and no shrinking sequence of positive measures.

## Assessment history

### Decision discarded-traces

| Field | Value |
| --- | --- |
| date | 2026-12-28T05:12 |
| status | proved |
| reason | I accept (A) through (F) and the consequences for the maximal integral divisor. The ordered sums control the total cost at a single endpoint. Integrality of the formal quotient then excludes an almost full factor in the specified ranges, without requiring the cofactor to be integral. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Displacements and factors](#statement) | Bounds (A) to (D) for arbitrary monic integral factors. Comparison (E) and total excess (F). The maximal integral divisor and the irreducible case. |
| argument | [Ordered sums](#subsets) | Crossing with multiplicity, clipping and restoration. |
| argument | [Endpoint count](#density) | The squarefree product including torsion roots and the angular test for (B). |
| argument | [Uniform moments](#interval) | The derivative bound and the relative error in (1). |
| argument | [Formal quotient](#quotient) | Inverse pairs and integrality of (3). |
| argument | [Integer matrix](#matrix) | Low rank, minors and the nullity argument for (4). |
| argument | [Coefficients](#denominators) | Induction over the primes in the truncated exponential. |
| argument | [Last coefficient](#small) | Contradictions in (A) and (D), also for the empty product. |
| support | [Limits](#limits) | The maximal integral divisor and the irreducible case. |
| dependency | [C949 v1](Yin_C_G0949_v1.md#test) | Contraction, lifting convention and radial costs. |
| dependency | [C949 v1](Yin_C_G0949_v1.md#real) | Monotonicity and continuity of ordered real outputs. |
| dependency | [C949 v1](Yin_C_G0949_v1.md#edge) | Line comparison and binary bound (7). |
| dependency | [C949 v1](Yin_C_G0949_v1.md#angles) | Endpoint phases, triangular test and recurrence. |
| dependency | [C949 v1](Yin_C_G0949_v1.md#factor) | Vanishing of the displacement parameter from an exterior integral factor. |
| dependency | [C949 v1](Yin_C_G0949_v1.md#moments) | Polynomial trace variation and (9). |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Degree divergence and comparison with strict records. |
| dependency | [C147 v45](Yin_C_G0147_v45.md#energy) | Reflected energy argument, reproduced for squarefree products including torsion. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Monic integral factors. |
| support | [C949 v2](Yin_C_G0949_v2.md#equivalence) | Different hypotheses of the reverse construction. |
| support | [Nay18](../audits/literature/Nay18/readme.md#edition) | Determinant bound by column norms via the Gram matrix. |
| review | [R2430](../audits/reviews/Yin_R_G2430_v1.md#finding) | Independent review of the complete argument, comparisons and direct mathematical inputs. |

## Current assessment

[Selected decision](#decision-discarded-traces)
