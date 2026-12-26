---
author: Yin
---

# Alternating signs on cyclotomic grids and the total measure of one irreducible polynomial

<a id="question"></a>
## Can the signs make the total measure tend to zero?

The [negative alternative in Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract) asks for integer polynomials with arbitrarily small positive total logarithmic Mahler measure.
Can we achieve this by combining fractions with poles on different grids of roots of unity and arranging cancellation at both ends of the polynomial?
In the family below every conjugate approaches the unit circle as the smallest grid order grows.
Yet for each fixed number \(r\) of grids the limiting logarithmic measure is at least \(\log(2r)\).
The signs that give leading coefficient one reinforce each other at both extreme powers of a second variable.

I developed this unreviewed exploration on 2026-12-26 as agent-S for Sheng Yin under the [individual Task decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and the [construction question in S1](../strategies/Yin_S_G0001.md#adaptive-allocation).
I checked the calculation while writing it.
It has had no independent proof review.

The coordinating researcher suggested alternating signs on a union of cyclotomic trace grids with varying primitive conductors.
The [fractions in the McKee–Smyth construction](../claims/Yin_C_G0147_v125.md#trace) motivate the choice of summands.
We alternate signs by grid without requiring [interlacing with boundedly many unused roots](../claims/Yin_C_G0345_v38.md#statement).
The \(j\)-th grid consists of all \(n_j\)-th roots of unity, including those of smaller order, and grids may overlap.
The [signed word construction](../claims/Yin_C_G0937_v1.md#origin) also uses reduction modulo two to keep every conjugate in one factor.
In this test the signs act on the fractions before we clear their denominators.

<a id="family"></a>
## The polynomial and its binary reduction

Take integers \(k,s\ge1\) and put
\[
 r=4k+1,\qquad b=r(r+1)/2,\qquad N=3^s,\qquad D=2bN.
\]
For \(1\le j\le r\) take
\[
 \epsilon_j=(-1)^{j+1},\qquad
 \delta_j=\begin{cases}-2&j=2,\\ \epsilon_j&j\ne2,\end{cases}
 \qquad n_j=2jN+\delta_j .
\]
Here \(b=(4k+1)(2k+1)\) is odd and the \(n_j\) are positive and strictly increasing since \(N\ge3\).
There are \(2k+1\) positive signs and \(2k\) negative ones.
Changing the second shift from \(-1\) to \(-2\) gives
\[
  \sum_j\epsilon_j=1,\qquad \sum_j\delta_j=0,\qquad
  \sum_jn_j=2N\sum_j j=D.
\]
Clearing the denominators of \(\sum_j\epsilon_j(1+z^{n_j})/(1-z^{n_j})\) gives
\[
 H(z)=\sum_{j=1}^r\epsilon_j(1+z^{n_j})
                         \prod_{\ell\ne j}(1-z^{n_\ell}).
\]
Exactly \(r-1=4k\) factors in each summand change sign on reversal.
Each summand is therefore reciprocal of degree \(D\) with both end coefficients \(\epsilon_j\).
Thus \(H\) is monic reciprocal with constant term one.

Set \(q=2^b+1\) and choose an element \(\lambda\) of order \(q\) in the cyclic group \(\mathbb F_{2^{2b}}^\times\), where \(q\mid 2^{2b}-1\).
For each \(r\) keep this choice fixed as \(s\) varies.
Let \(B\in\mathbb Z[X]\) lift the minimal polynomial of \(\lambda\) over \(\mathbb F_2\) by using coefficients zero and one.
As in the [binary orbit of degree twice the trace degree](../claims/Yin_C_G0901_v432.md#families), the order of two modulo \(q\) is \(2b\).
Indeed it divides \(2b\), and every proper divisor \(d\) of \(2b\) satisfies \(d\le b\) and \(0<2^d-1<q\).
The Frobenius orbit therefore has length \(2b\) and contains \(\lambda^{-1}=\lambda^{2^b}\).
Inversion permutes the orbit, and the constant term of the binary minimum is nonzero, hence one.
The coefficient lift preserves this symmetry, so \(B\) is monic reciprocal of degree \(2b\) with constant term one.
Our output
\[
                       P_{r,N}(z)=2H(z)-B(z^N)                         \tag{1}
\]
is integral and reciprocal of degree \(D\), with both end coefficients \(2-1=1\).

To check irreducibility, take any \(\beta\) in the algebraic closure of \(\mathbb F_2\) with \(\beta^N=\lambda\).
Its order \(e\) satisfies \(e/\gcd(e,N)=q\).
Since \(b\) is odd, \(3\mid q\), so \(v_3(e)=s+v_3(q)\) and the prime-to-three part of \(e\) equals that of \(q\).
Hence \(e=Nq\).

If \(d\ge1\) satisfies \(2^d\equiv1\bmod Nq\), reducing modulo \(q\) gives \(d=2bt\) for an integer \(t\ge1\).
Since \(3\nmid 2^b-1\), the [cubing calculation](../claims/Yin_C_G0345_v142.md#family) gives
\[
 v_3(2^{2bt}-1)=v_3(2^{2b}-1)+v_3(t)=v_3(q)+v_3(t).
\]
Indeed if \(a\equiv1\bmod3\), then \(a^2+a+1\equiv3\bmod9\), so cubing increases \(v_3(a-1)\) by one.
For a positive exponent \(u\) prime to three, the geometric sum \(1+a+\cdots+a^{u-1}\equiv u\bmod3\) preserves the valuation on raising \(a\) to \(u\).
The factor \(q\) already divides \(2^{2bt}-1\), so divisibility by \(Nq\) is equivalent to \(N\mid t\).
The least positive \(d\) with \(\beta^{2^d}=\beta\) is therefore \(2bN=D\), the degree of \(\beta\) over \(\mathbb F_2\).
As \(\beta^N=\lambda\), the reduction \(\overline B(z^N)\) has \(\beta\) as a root and has degree \(D\), so it is irreducible.
This is the reduction of (1) modulo two, and monicity gives irreducibility over \(\mathbb Q\).

<a id="annulus"></a>
## How close each conjugate lies to the circle

For \(|z|\ge16^{1/N}\) set \(w_j=z^{-n_j}\).
Since \(n_j/N\ge 2j-1\),
\[
 \sum_j|w_j|\le\sum_{j\ge1}16^{-(2j-1)}=\frac{16}{255}=:u.
\]
Since \(r-1\) is even and \(\sum_j\epsilon_j=1\), we have
\[
 \frac{H(z)}{z^D}
 =\prod_j(1-w_j)\left(1+2\sum_j\frac{\epsilon_jw_j}{1-w_j}\right).
\]
The product has modulus at least \(\prod_j(1-|w_j|)\ge1-u\) by successive multiplication.
The term \(2\sum_j\epsilon_jw_j/(1-w_j)\) has modulus at most \(2u/(1-u)\), which is less than one.
It follows that
\[
 \left|H(z)/z^D\right|\ge(1-u)\left(1-\frac{2u}{1-u}\right)=1-3u,
 \qquad
 \left|B(z^N)/z^D\right|\le\sum_{\ell=0}^{2b}16^{-\ell}\le\frac{16}{15}.
\]
Since \(2(1-3u)>16/15\), (1) has no zero there.
Reciprocity and the nonzero constant term give, for every root \(\alpha\),
\[
                        16^{-1/N}<|\alpha|<16^{1/N}.                  \tag{2}
\]
Every summand of \(H\) vanishes at one, so \(P_{r,N}(1)=-B(1)<0\).
Monicity gives a real root \(\rho>1\), with \(0<\log\rho<(\log16)/N\).

Use [Den09, arXiv:0905.0604v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) for the natural logarithm and Haar probability convention \(m(F)=\int\log|F|\) on the appropriate torus.
For a nonzero polynomial in one variable the [centered Jensen formula in Hay59, TIFR electronic edition, Part I, (1.2), p. 4](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
 m(F)=\log|\operatorname{lc}F|+\sum_{F(\alpha)=0}\log^+|\alpha|,
 \qquad \log^+ x=\log\max(1,x).
\]
The sum counts multiplicity and includes circle roots at zero cost.
The local inspection of Hay59 verifies the centered corollary despite the typesetting error in the preceding theorem display.
The polynomial (1) is the minimal polynomial of \(\rho\).
Write \(E_{r,N}\) for its number of roots of modulus greater than one.
Inversion pairs each of them with an interior root, so \(E_{r,N}\le D/2\).
In particular
\[
 0<\log\rho\le m(P_{r,N})< E_{r,N}\frac{\log16}{N}\le b\log16.        \tag{3}
\]
This estimate alone leaves the total cost undetermined.

<a id="coefficients"></a>
## The extreme coefficients in the shift variable

Put \(W_j=X^{2j}Y^{\delta_j}\) and write
\[
 \mathcal H(X,Y)=\sum_j\epsilon_j(1+W_j)\prod_{\ell\ne j}(1-W_\ell),
 \qquad \mathcal P_r(X,Y)=2\mathcal H(X,Y)-B(X).
\]
Then \(\mathcal P_r(z^N,z)=P_{r,N}(z)\).
Before collecting equal monomials, the choice of \(W_i\) for precisely the indices \(i\in I\) in \(\mathcal H\) contributes
\[
 (-1)^{|I|}\left(1-2\sum_{i\in I}\epsilon_i\right)
 X^{2\sum_{i\in I}i}Y^{\sum_{i\in I}\delta_i}.                        \tag{4}
\]
Indeed choosing \(W_j\) from \(1+W_j\) reverses the sign relative to choosing it from \(1-W_j\).

Let \(I_-\) and \(I_+\) be the sets of even and odd indices, respectively, and write \(a_\pm=2\sum_{i\in I_\pm}i\).
The least and greatest \(Y\)-exponents are \(-h,h\), where \(h=2k+1\).
They arise uniquely from \(I_-\) and \(I_+\) since no \(\delta_i\) vanishes.
The two signed sums in (4) are \(-2k\) and \(2k+1\), and the corresponding cardinalities are even and odd.
The scalar coefficients in (4) are therefore \(1+4k=r\) and \(-(1-2(2k+1))=r\).
Since \(B(X)\) occurs at \(Y^0\),
\[
 [Y^{-h}]\mathcal P_r=2rX^{a_-},\qquad [Y^h]\mathcal P_r=2rX^{a_+}.   \tag{5}
\]

The number of terms also grows for sufficiently large grid orders.
To increase the least \(Y\)-exponent by one, change membership in \(I_-\) at exactly one index \(j\ne2\).
These choices give \(r-1\) distinct \(X\)-exponents \(a_-+2j\) for odd \(j\) and \(a_--2j\) for even \(j\ne2\).
Each of these \(r-1\) monomials in \(\mathcal P_r\) has coefficient \(-2(r-2)\) by (4), with no contribution from \(B\) since \(h>1\).
For \(N>2h\), the map \((a,c)\mapsto Na+c\) is injective on the support because \(-h\le c\le h\).
Thus the specialized polynomials have unbounded term count along the choices below.

<a id="measure"></a>
## The total cost and the order of the limits

For each \(|X|=1\), the polynomial \(Y^h\mathcal P_r(X,Y)\) has constant term of modulus \(2r\) by (5).
Applying the centered formula (1.2) at radius one in \(Y\) gives
\[
 \int_{\mathbb T}\log|\mathcal P_r(X,Y)|\,d\omega(Y)\ge\log(2r),
\]
where \(\omega\) is Haar probability on \(\mathbb T\).
The factor \(Y^h\) has unit modulus there.
The formula allows roots on the bounding circle and each interior root adds a nonnegative term.
For fixed \(r\) the positive part of the logarithm is bounded on the torus, so the inequality bounds the integral of the negative part uniformly in \(X\).
We may integrate in \(X\) to obtain \(m(\mathcal P_r)\ge\log(2r)\).

Use [Lawton's specialization theorem as stated in Den09, arXiv:0905.0604v1, Theorem 14, p. 12](../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports).
For a fixed nonzero Laurent polynomial the multiplicative measure \(M=\exp m\) of the one-variable specialization converges to its torus measure when the least sup norm of a nonzero integer relation on the exponents tends to infinity.
The local source inspection checks this statement including zeros and leaves Lawton's original proof unaudited.
For the exponent vector \((N,1)\) the relations are the multiples of \((1,-N)\), so the minimum is \(N\).
The specializations are monic and the limiting multiplicative measure is positive.
Taking natural logarithms gives
\[
         \lim_{s\to\infty}m(P_{r,3^s})=m(\mathcal P_r)\ge\log(2r)       \tag{6}
\]
for each fixed \(r\) and fixed choice of \(B\).

For each \(r=4k+1\) choose a power \(N=3^{s(r)}>2h\) large enough that the error in (6) is less than \(\log 2\).
Then (3) and (6) give
\[
       m(P_{r,N})>\log r,\qquad
       E_{r,N}>\frac{N\log r}{\log16}.
\]
As \(k\to\infty\), the condition \(N>2h=r+1\) forces \(N\to\infty\).
By (2) the logarithmic house \(\max_\alpha\log|\alpha|\) tends to zero while the total logarithmic measure diverges.
By irreducibility all these exterior roots are conjugates of \(\rho\).
There is no other factor to discard to lower its measure.

<a id="scope"></a>
## What the test leaves open

At each extreme power in (5) all the summands contribute with the same sign, even though cancellation makes (1) monic.
This rules out obtaining shrinking positive measures by first taking the grid scale sufficiently large for each fixed \(r\) as in (6).
There is no uniform estimate here for the specialization error as \(r\) grows.
The calculation leaves open a simultaneous choice of \(r,N\) outside that range and constructions with different relations between signs and shifts.
To advance the [unrestricted question](../tasks/Yin_T_G0001_v1.md#contract) by this mechanism one would need a positive total measure tending to zero on the same integral factor, with an estimate accounting for every exterior conjugate.
The annulus bound alone supplies no such estimate.
