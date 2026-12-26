---
author: Yin
---

# Coefficient rounding for a normalized Blaschke product and the first large term

A small positive total logarithmic Mahler measure gives a small coefficient two-norm after removing the constant from a normalized Blaschke product.
A signing theorem then bounds the error from rounding against this tail, simultaneously at every index.
The remaining strict threshold for the full coefficients fails even for a single real zero.
For an arithmetic application one can impose shifts and reversal at the same time.
We show that the full families of resulting large values are forced by the first crossing of a real exponential sum.

<a id="origin"></a>
## Question and provenance

I developed the coefficient test for Sheng Yin beginning on 2026-12-26 at 02:37 UTC under the [individual decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns).
The [earlier compression](Yin_C_G0475_v1.md#statement) gives the isometric multiplication identity in the normalization with circle modulus one.
Here the constant coefficient is one instead.
The [first-coefficient argument](Yin_C_G0147_v199.md#separation) suggests separating an integer polynomial divided by an outer factor from the rounded multiples.
Research delegates supplied the boundary example, terminal energy test, signing reference and the calculation with two amplitudes for a single exterior root.
I give the first crossing argument for an arbitrary number of exterior roots and compare the selected orbits with Haar probability.
The [earlier reciprocal comparison](Yin_C_G0798_v2.md#mp3-actual-integral-seeds-in-every-fixed-salem-degree) concerns related fixed Salem inputs.

<a id="statement"></a>
## The coefficient distance and its bounds

For a sequence \(f\) use \(\|f\|_\infty=\sup_j|f_j|\), the ordinary coefficient norms \(\|f\|_1,\|f\|_2\) and the convolution convention \((A f)_j=\sum_k A_k f_{j-k}\).
Extend one-sided sequences by zero at negative indices.
For polynomials and power series use these norms on coefficients unless the circle is specified.

**Definition.**
For real \(A\) analytic on a neighborhood of the closed disk with \(A(0)=1\) set
\[
 R(A)=\sup_{b\in\mathbb R[X]}\inf_{n\in\mathbb Z[X]}
                  \|A(b-n)\|_\infty,\qquad
 T=A-1,\quad \kappa=3\sqrt{2\pi}\|T\|_2 .
\]
The inner infimum permits any degree of \(n\), and the supremum norm includes the whole tail of the output.

**Proposition 1.**
One has \(R(A)\le 1+\kappa\).
Whenever \(A\) has a zero in the open disk, \(R(A)\ge1\).
There are boundary zeros giving the same obstruction, with \(R((1-X)/(1-rX))=1\) for \(0<r<1\).

For the arithmetic test suppose \(P\) is a monic irreducible reciprocal integer polynomial of degree \(d\) with constant term one and positive [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) \(\mu\), using natural logarithms.
Write
\[
 P(X)=\prod_{\beta}(1-\beta X),\qquad
 O(X)=\prod_\beta(1-u_\beta X),\qquad
 u_\beta=\frac{\beta}{\max(1,|\beta|)^2},\qquad A=P/O.
 \tag{1}
\]
Here \(\beta\) runs through the roots by reciprocity.
The polynomial \(O\) has no disk zeros and may have simple circle zeros.
Cancellation in \(A\) leaves only poles strictly outside the closed disk.
This real rational function equals \(e^\mu\) times a finite Blaschke product.
Indeed each reflected factor gives constant modulus \(|\beta|\) on the circle, and each unreflected factor cancels.
By Parseval,
\[
                 \|T\|_2^2=e^{2\mu}-1.
\]
Let \(Q=X^N(1-X^M)\) with \(N\ge0,\ M\ge1\) integral.
For \(b\in\mathbb R[X]\) put \(E=\|A b-Q/O\|_\infty\), using the Taylor expansion of \(Q/O\) at zero, even with poles on the circle.
For \(0<\delta<1/4\) use a real odd periodic Lipschitz function \(h\) of period one with
\[
 h(t)=t\quad (|t|<\delta),\qquad
              0\le t-h(t)\le1\quad(\delta\le t\le1-\delta).
 \tag{2}
\]
For example, multiply \(t\) on the centered period by a smooth even cutoff taking values in \([0,1]\), equal to one for \(|t|\le\delta\) and zero for \(|t|\ge2\delta\).
Apply \(h\) to sequences entry by entry and write \(H\) for its Lipschitz constant and \(T^*\) for the reversed convolution, with coefficients \(T_{-j}\).

**Theorem 2.**
At fixed \(P\), arbitrarily small \(E>0\) can be achieved by choosing \(M,N,b\).
For every \(M,N,b\) and every \(L\in\mathbb Z[X]\) with \(P\nmid L\),
\[
 \begin{split}
 \inf_{n\in\mathbb Z[X]}\|A(bL-n)\|_\infty
                     &\ge1-E\|L\|_1,\\
 \|T h(bL)\|_\infty &\ge\delta-\kappa-E\|L\|_1 .
 \end{split}                                                        \tag{3}
\]
Both large-value tests, forward and backward, in fact follow without any signing theorem or smallness assumption on \(\mu\).
With \(C=\|A^{-1}\|_1\) for the bilateral Laurent expansion at the unit circle, one has
\[
 \begin{split}
 \|T h(bL)\|_\infty&\ge\delta-H\|T\|_1 CE\|L\|_1,\\
 \|T^* h(bL)\|_\infty&\ge\delta-2H\|T\|_1 CE\|L\|_1 .
 \end{split}                                                        \tag{4}
\]
The constants here can depend on \(P\).
The same choice of \(Q,b\) works in both directions, simultaneously for all the indicated multipliers.
The families agree up to reflection and sign on passing to the antisymmetric approximant in (8) below.

For contrast let \(x\) have Haar law on the [recurrence torus](Yin_C_G0927_v1.md#torus)
\[
 \mathcal X_P=\{x\in(\mathbb R/\mathbb Z)^{\mathbb Z}:P x=0\bmod1\}.
\]
Reciprocity permits the convolution convention.
For \(h\) as in (2) with absolutely summable Fourier series and each fixed positive integer \(l\),
\[
 \sup_{j\in\mathbb Z,\ b'\in\mathbb R^{\mathbb Z}}
 \Pr\bigl\{|(T h(x+b'))_j|\ge\delta/2\bigr\}
                  \ll_{h,l,\delta}\mu^l\qquad(0<\mu\le1).
 \tag{5}
\]
In particular a small probability at any specified time is compatible with a compulsory first crossing for the selected arithmetic inputs.

<a id="rounding"></a>
## Signing the strictly positive indices

For a finite real sequence \(v\) one can choose an integer \(n_j\) equal to the floor or ceiling of \(v_j\) at each index, with
\[
                         \|T(v-n)\|_\infty\le\kappa .                 \tag{6}
\]
If \(T=0\) this is immediate.
Otherwise truncate the output to finitely many indices and first consider dyadic fractional parts.
At the current denominator \(2^r\) round every odd numerator by one unit up or down.
Use [Guo, Fang and Lu, Theorem 1.1](../audits/literature/GFL26/Yin_U001.md#signing) on the corresponding real columns of convolution by \(T\), divided by \(\|T\|_2\).
Every column has Euclidean norm at most one by truncation, so for a nonempty selection there are signs with error at most \(2^{-r}\kappa\).
An empty selection contributes zero.
The lower and upper integers are never crossed.
Summing down through denominator two gives (6) on the selected rows.
For general \(v\), approximate the fractional parts by dyadics, keeping all integer entries fixed, and let the number of output rows tend to infinity.
A subsequence has identical floor and ceiling choices since the input support is fixed.
Pass to the limit at every row to get (6).
The external result is used at the [inspected statement and applicability scope](../audits/literature/GFL26/Yin_U001.md#signing).

Taking \(v=b\) gives the upper estimate for \(R\).
For the lower estimate at a disk zero \(w\), fix \(0<c<1\) and \(0<\epsilon<\min(c,1-c)\).
Take \(b\) to be the Taylor polynomial of \(\epsilon/A\) through degree \(J\).
An error of at most \(c\) forces \(n_0=0\) and successively \(n_j=0\) for \(1\le j\le J\), by the constant coefficient one of \(A\).
Evaluation of \(A(b-n)\) at \(w\) would then give
\[
               \epsilon\le c |w|^{J+1}/(1-|w|),
\]
impossible for sufficiently large \(J\).
The same test rules out choosing a nonzero multiplier from a fixed finite set of integers before rounding, by making \(\epsilon\) smaller than the original bound divided by their largest absolute value.

For the boundary example \(A_r=(1-X)/(1-rX)\), nearest rounding gives \(R(A_r)\le1\) since \(\|A_r\|_1=2\).
Put \(G=(1-rX)^{-1}\) and \(b_J=(1-J^{-1}\sum_{j=0}^{J-1} X^j)/(1-X)\) for \(J\ge1\).
Then \(b_J\) is a polynomial and \(\|A_r b_J-G\|_\infty\le1/(J(1-r))\).
For every integer polynomial \(n\), the numerator \(1-(1-X)n\) in \(G-A_r n\) is nonzero at one and its first nonzero coefficient survives multiplication by \(G\).
Hence \(\|G-A_r n\|_\infty\ge1\), proving the lower bound.

In (1) there is also a limitation on terminal corrections.
With \(s=e^{-\mu}\), \(B=sA\), let \(y\) be the remaining output tail of \(B\) from a finite past input, starting at the current index.
After a new input \(u\), denote the new tail by \(y'\) and the output at this step by \(s e=y_0+su\).
Since shifts of \(B\) are orthonormal by its unit boundary modulus, \(y\) is orthogonal to the column contributed by the new input.
Consequently
\(\|y'\|_2^2-\|y\|_2^2=u^2-s^2e^2\).
If \(|e|<1\), any nonzero integer correction after the input ends increases this energy.

<a id="separation"></a>
## Approximation and integer separation

The coefficients of \(1/O\) are the sum of a sequence tending to zero and a finite sum of constant multiples of \(\xi^j\) for unit-modulus \(\xi\).
This follows by partial fractions, since the poles on the circle are simple and all other poles are outside.
Given \(\epsilon>0\), take \(M\) so large that all the \(\xi^M\) are sufficiently close to one to make the limsup of the absolute coefficients of \((1-X^M)/O\) less than \(\epsilon\).
Such \(M\) are arbitrarily large, by putting the vectors of powers in finitely many sets of arbitrarily small diameter and taking differences of indices in one infinite set.
Truncate this quotient to a real polynomial \(D\) with coefficient supremum error at most \(\epsilon\).
The inverse \(1/A\) is real rational with no poles on the circle.
Approximate its Laurent expansion there in coefficient sum norm by a finite Laurent polynomial \(J\).
Take the error less than \(\epsilon/(\|A\|_1(1+\|D\|_\infty))\).
For \(N\) large enough, \(b=X^N JD\) is a polynomial and \(\|A b-X^N D\|_\infty\le\epsilon\) by convolution.
This gives \(E\le2\epsilon\).

No root of \(P\) is zero or torsion, by irreducibility and positive measure.
For each admissible \(L\) and every integral \(n\), \(QL-Pn\) is therefore a nonzero integer polynomial.
Its first nonzero coefficient is unchanged on division by \(O\), as in [C147 v199](Yin_C_G0147_v199.md#separation).
Thus \(\|QL/O-A n\|_\infty\ge1\).
The first line of (3) follows by convolution.
In the present construction \(E=0\) is impossible directly since it would imply \(P b=Q\).

For \(f=bL\) apply (6) to \(v=f-h(f)\).
If \(f_j\) is within distance \(\delta\) of an integer, \(v_j\) is that integer.
Otherwise it lies between the adjacent integers surrounding \(f_j\), by (2).
It follows that \(\|f-n\|_\infty\le1-\delta\) and
\[
 \|A(f-n)\|_\infty\le1-\delta+\kappa+\|T h(f)\|_\infty.
\]
Comparison with the first line proves (3).

<a id="crossing"></a>
## Two descriptions of the same shift orbit

Let \(g\) be the Laurent coefficient sequence of \(Q/P\) on the annulus between the largest modulus of a strictly interior root and one.
The positive tail is bounded by the same partial fraction argument as above, and the negative tail tends to zero.
Here the negative tail consists of the simple pole contributions from the disk.
Convolution gives \(Pg=Q\) and \(A g=Q/O\).
For the second identity one may first multiply the absolutely convergent expansions inside the annulus and then read their coefficients.
Since \(g\) is bounded and the bilateral Laurent inverse of \(A\) is absolutely summable on the circle, we get \(\|g-b\|_\infty\le CE\).

For every integer \(i\) one has
\[
 g_i\equiv\sum_{P(r)=0,\ |r|<1}
           \frac{Q(r)}{rP'(r)}r^{-i}\pmod{\mathbb Z}.                 \tag{7}
\]
Indeed the Taylor expansion of \(Q/P\) at zero is integral, extended by zeros for negative indices.
Switching a simple pole \(a/(X-r)\) from its inner expansion to the expansion at \(|X|>|r|\) adds \(a r^{-i-1}\) at every integer index.
The sum in (7) is real by conjugation.

For a real sequence define \(R_c f(i)=f(c-i)\), where \(c=2N+M-d\).
Reciprocity gives \(P(R_c g)=R_{c+d}Q=-Q\).
Thus \(w=g+R_c g\) is a bounded bilateral homogeneous solution of \(P w=0\).
The distinct roots give a basis of exponentials for this recurrence since \(d\) successive values determine the solution and the Vandermonde matrix is invertible.
Only unit-modulus modes occur in a bounded bilateral solution.
For example invert the Vandermonde matrix on each translate of a window of length \(d\), so each separate mode is bounded in both directions.
By simultaneous recurrence of the unit phases, \(w\) has supremum norm equal to \(\limsup_{i\to\infty}|w_i|\), also when \(w=0\).
Since \(b\) has finite support and \(g\) tends to zero on the negative tail,
\[
 \|w\|_\infty\le CE,\quad
 \|b+R_c b\|_\infty\le3CE,\quad
 b_0'=(b-R_c b)/2,\quad \|b_0'-b\|_\infty\le3CE/2 .
 \tag{8}
\]
Multiplying \(Q,b_0'\) by a common monomial if necessary removes negative indices, increasing the reflection index by twice the shift.
Before or after this shift the additional approximation error is at most \(3\|A\|_1 CE/2\).

Convolve (7) by \(L\) and set
\[
 u_i=\sum_{P(r)=0,\ |r|<1}\frac{Q(r)L(r)}{rP'(r)}r^{-i},\qquad
 v_i=-\sum_{P(r)=0,\ |r|<1}\frac{Q(r)L(1/r)}{rP'(r)}r^{i-c}.
 \tag{9}
\]
Then \((bL)_i\) is within \(CE\|L\|_1\) modulo one of \(u_i\), and within \(2CE\|L\|_1\) of \(v_i\), using \(-R_c g\) for the second estimate.
The first sum tends to zero at negative infinity and is unbounded towards positive infinity.
Indeed every displayed coefficient is nonzero and the same Vandermonde argument as above separates its modes.
A rational polynomial vanishing at a root of \(P\) would be divisible by \(P\).
The second sum has the reversed behavior, since \(1/r\) is again a root of \(P\).

Let \(q\) be the first integer with \(|u_q|\ge\delta\).
All preceding \(u_i\) lie in the identity interval of (2).
Hence \((T h(u))_q=-u_q\), since the series for \(A\) evaluated at every \(r\) in (9) vanishes.
Using the last index with \(|v_i|\ge\delta\) instead gives the reversed assertion for \(T^*\).
The Lipschitz bound and (9) give (4).
This crossing argument uses the entire filtered past or future, including the terms beyond the support of \(bL\).

For the antisymmetric approximant let \(m=\deg L\) and \(L^\#(X)=X^m L(1/X)\).
Then
\[
            T^* h(b_0'L)=-R_{c+m}T h(b_0'L^\#).
\]
Indeed \(R_c b_0'=-b_0'\), reversal of a convolution reverses both sequences with the sum of the reflection indices, and \(h\) is odd.
Reversing twice can discard an initial monomial from \(L\), which does not affect the supremum over all indices.
The coefficient sum and the condition \(P\nmid L\) are unchanged.
This proves the assertion about the two families.

<a id="single"></a>
## The cost of returning the unit-circle phases for a single exterior root

Suppose \(P\) has exactly one exterior root \(\beta\) and \(1<\beta\le3/2\).
Put \(r=1/\beta,\ D=CE\|L\|_1\).
Then \(A=(1-\beta X)/(1-rX)\), \(\|A\|_1=\beta+2\) and \(C=(\beta+2)/\beta^2\) by the constant modulus on the circle.
Here the two sides of (9) give the additional bound
\[
 \frac{(\beta^M+\beta^{-M}-2)|L(r)L(\beta)|}
 {|P'(r)P'(\beta)|}
 \ \ge\ \frac{1}{12}
          \left(\frac{\beta}{(\beta-1)^2}\right)^k
 \quad\text{if } k\ge0\text{ is integral and } 2^k D\le1/12 .       \tag{10}
\]
To see this first take \(k=0\).
The distance of \(u_i-v_i\) to the integers is at most \(D\), by \(wL\) in (8).
Since \(|u_i|\) increases geometrically from zero by ratio \(\beta\), there is an index with \(1/3\le |u_i|<1/2\).
At that index \(|v_i|\ge1/4\).
The product \(|u_i v_i|\) equals the left side of (10) by (9), \(c=2N+M-d\) and \(P'(r)=-r^{d-2}P'(\beta)\).
Replace \(L\) by \(L(1-X)^k\) to obtain the stated bound.

For fixed \(P\) and coefficient sum budget \(W\ge1\), every admissible multiplier with \(\|L\|_1\le W\) has
\(|L(r)L(\beta)|\ge W^{-(d-2)}\) by the nonzero integer [resultant](../audits/literature/JT26/Yin_U001.md#polynomial-conventions), since all other roots have modulus one.
So taking \(M\) sufficiently large in the approximation argument meets (10) simultaneously for any prescribed finite bounds on \(W,k\).
This calculation alone does not control the cost of the necessary return of the phases.

<a id="haar"></a>
## Haar probability at a given time

For any finite real weights \(b_i\) and deterministic offsets \(t_i\),
\[
 \left\|\sum_i b_i h(x_i+t_i)\right\|_{L^{2l}(\mathcal X_P)}
                \le C_l\|\widehat h\|_1\left(\sum_i b_i^2\right)^{1/2}
 \tag{11}
\]
with a constant depending only on \(l\).
Here \(\widehat h(k)=\int_0^1 h(t)e^{-2\pi i k t}\,dt\), and \(\widehat h(0)=0\) by oddness.
By the triangle inequality and absolute convergence it suffices to treat a single nonzero frequency \(k\).
The offsets then give coefficients of unchanged modulus.
In expanding the moment, a character has nonzero integral only if
\(\sum_{j=1}^{2l}\pm\alpha^{n_j}=0\) at a root \(\alpha\) of \(P\).
Indeed the [description of the dual](Yin_C_G0927_v1.md#torus) identifies the character with the sum multiplied by \(k\) in the additive order, which has no torsion.

Separate the positions into minimal nonempty vanishing subsums as in [the partition argument](Yin_C_G0933_v87.md#statement).
Every part has at least two positions.
For a part of size \(s\) divide by the negative of a specified signed power to obtain a nondegenerate equation with \(s-1\) variables in \(\langle\alpha\rangle^{s-1}\), of rank \(s-1\) since \(\alpha\) is nontorsion.
The [Evertse–Schlickewei–Schmidt theorem](../audits/literature/ESS02/Yin_U001.md#ess-exact-counting-bound) gives a bound depending only on \(s\) on the number of possible lists of relative exponents, also for repeated indices.
For each such list sum the product of \(|b_{n_j}|\) over all common translates.
Two factors cost at most \(\|b\|_2^2\) by Cauchy–Schwarz and each other factor at most \(\|b\|_2\).
Multiply over parts and sum over the finitely many partitions to prove (11).
The external result is used only at the retained statement and applicability scope.

Apply (11) to the Taylor tail of \(A\), first on finite truncations and then by uniform convergence since the tail is absolutely summable and \(h\) is bounded.
The squared coefficient norm is \(e^{2\mu}-1=O(\mu)\) for \(0<\mu\le1\).
Markov's inequality gives (5) with the full stated uniformity.

<a id="scope"></a>
## What the two tests leave open

On [shrinking strict records](Yin_C_G0933_v35.md#records) the signing error goes to zero.
The necessary peak in (3) nevertheless follows by (4) on the arithmetic approximants when \(P,L\) are fixed before the approximation error tends to zero.
Its location may depend on the input and on \(L\).
The bound (5) does not estimate a supremum over the times of an excursion and gives no probability comparison between the selected trajectories and Haar measure.
The unrestricted positive gap remains open.

<a id="code"></a>
## How much information must be retained for all pairs?

A research delegate for Yin developed the following argument on the information needed to identify an endpoint.
One might try to record large values on the individual trajectories in (5), using the fact that their frequency is small, and deduce that differences of trajectories with identical records have no such large value.
The test below allows the entire bilateral observation, the past integer carries, two endpoint buffers and additional information of sublinear entropy.
I use a finite partition argument to pass to the entire observation.
The [earlier endpoint comparison](Yin_C_G0303_v1.md#two-endpoint-carry-lower-entropy) used a hyperbolic setting.
Here the treatment of the neutral coordinates matters.

Write \(\bar x_j\in[-1/2,1/2)\) for the centered representative on \(\mathcal X_P\) and \(P(X)=\sum_{i=0}^d p_i X^i\).
The integer carry and state are
\[
 r_j(x)=\sum_{i=0}^d p_i\bar x_{j-i},\qquad
 s_j(x)=(\bar x_{j-d},\ldots,\bar x_{j-1})^t .
\]
Let \(M_P\) be the integral matrix with ones just above the diagonal, last row \((-p_d,\ldots,-p_1)\) and remaining entries zero.
Write \(e_d\) for the last coordinate vector.
Then
\[
 s_{j+1}=M_Ps_j+e_d r_j,\qquad
 Z_N=s_N-M_P^N s_0=\sum_{j=0}^{N-1}M_P^{N-1-j}e_d r_j\in\mathbb Z^d.
 \tag{12}
\]
Use Shannon entropy in nats, denoted by \(\mathcal H\).
All random quantities in this section are functions of one Haar trajectory.
An observation \(C_j\) is obtained by applying a fixed measurable function with finite range to the trajectory shifted by \(j\).
Its entropy rate \(r_C\) is the limit of \(N^{-1}\mathcal H(C_{[0,N)})\), which exists by stationarity and subadditivity.

**Theorem 3.**
Fix \(P,h,\delta\) as in (1)–(2) with \(\mu>0\).
Suppose \(r_C<\mu\) and let \(D_N\) be any additional finite-valued measurable label with \(\mathcal H(D_N)=o(N)\).
For every sufficiently large \(N\) one can choose two trajectories \(x,y\) in any given conull set with all of the following properties.
Put \(B_N=\lfloor\sqrt N\rfloor\) and \(\eta=N^{-2}\).

* Their \(C_j\) agree for all \(j\in\mathbb Z\), their \(r_j\) agree for all \(j<0\), and their \(D_N\) agree.
* Their centered coordinates differ by at most \(\eta\) throughout \([-d,B_N)\) and \([N-B_N-d,N)\), yet their \(Z_N\) differ.
* Set \(w=\bar x-\bar y\), \(b=\sum_{j=0}^{N-1} w_j X^j\) and \(K=\sum_{j=0}^{N-1}(r_j(x)-r_j(y))X^j\).
  Then \(K\) is supported on \([B_N,N-B_N)\), \(P\nmid K\) and
  \[
               \|A b-K/O\|_\infty\le C_P\eta .                         \tag{13}
  \]
  At some \(i\in[B_N,N-B_N)\),
  \[
       |(T h(w))_i|\ge\delta,\qquad
       |(T h(b))_i|\ge\delta-O_{P,h}(\eta).                            \tag{14}
  \]
  For every integer correction \(n\) supported on \([B_N,N-B_N-d)\), the first nonzero coefficient of \(K-Pn\) occurs in \([B_N,N-B_N)\) and the absolute value of \(A(w-n)\) at that index is at least one.

The threshold for forcing different \(Z_N\) in this assertion is sharp.
The carry observation itself has rate \(\mu\) and even distinguishes full trajectories outside a Haar-null set.
No statement here forbids finding a favorable pair when only one pair is needed.

<a id="information"></a>
### Entropy of the carries and the endpoint

First,
\[
 \mathcal H(Z_N)\ge N\mu-O_P(1),\qquad
 \mathcal H(r_{[0,N)})=N\mu+O_P(\log(2N)).                             \tag{15}
\]
Indeed \(s_0\) is uniform on the centered cube by the recurrence torus description.
Use a real spectral basis of \(M_P\), which has characteristic polynomial \(P\) by reciprocity and simple spectrum.
Each complex pair uses two real dimensions and acts by a rotation times its modulus.
In a fixed fiber of \(Z_N\), projection of \(s_0\) to the expanding subspace lies in the inverse image under \(M_P^N\) of a translate of a fixed bounded set, since \(s_N\) lies in the centered cube.
The volume in that subspace is at most \(C_P e^{-N\mu}\), and the projection on the complement is bounded.
Hence this bound with an adjusted constant holds for the probability of the fiber.
This proves the lower estimate, which transfers to the carry word by (12).

For the upper estimate divide the initial cube in these spectral coordinates into boxes of widths \(N^{-2}\min(1,|\lambda|^{-N})\) for each eigenvalue \(\lambda\).
At most \(C_P N^{2d}e^{N\mu}\) boxes are needed.
Two points in one box remain within \(C_P' N^{-2}\) in each circle coordinate through time \(N\), by the linear action modulo the integer lattice.
By uniformity of each coordinate the probability that any observed coordinate from time \(-d\) up to \(N-1\) is this close to the centered cut is \(O_P(1/N)\).
Outside this event the carry word is determined by the box.
Indeed corresponding real representatives are close and the integer carry differences are of size at most \(\|P\|_1 C_P' N^{-2}<1\).
The exceptional event costs at most one binary choice and its probability times \(N\) times the logarithm of the finite carry alphabet size.
This gives (15).

For every integer \(m\ge0\), condition on
\(F_m=(r_{[-m,0)}, C_{[-m,N+m)})\).
The finite entropy chain rule gives
\[
             \mathcal H(r_{[0,N)}\mid F_m)\ge N(\mu-r_C).
\]
To see this condition the \(kN\)-word on the same past carries and on \(C_{[-m,kN+m)}\).
Its conditional entropy is at most \(k\) times the left side, since each successive block is given at least the indicated past and observations.
It is at least the unconditioned word entropy minus the entropy of the conditioning variables.
Divide by \(k\) and let \(k\to\infty\) for fixed \(m,N\), using (15).
Passing to \(Z_N\) loses at most \(\mathcal H(r_{[0,N)})-\mathcal H(Z_N)=O_P(\log(2N))\) by (12).
Adding \(D_N\) and bins of width at most \(\eta\) in the two endpoint buffers costs at most
\(\mathcal H(D_N)+2(B_N+d)\log\lceil1/\eta\rceil=o(N)\).
Thus even with these labels the conditional entropy of \(Z_N\) is bounded away from zero for all sufficiently large \(N\), uniformly in \(m\).

For each such \(N\), equality of all the indicated data cannot determine \(Z_N\) on a conull set.
Otherwise for every \(\epsilon>0\) choose a compact subset of that set of measure at least \(1-\epsilon\) on which all the countably many finite-valued maps just used are continuous, including \(Z_N\).
This follows by inner regularity of Lebesgue measure on the initial torus, approximating each cell from inside by compact sets and using a summable budget of omissions.
On this compact set two different values of \(Z_N\) must be separated by some finite \(F_m\) together with the endpoint and additional labels.
Otherwise the nested closed sets of pairs agreeing through \(m\) but with different \(Z_N\) would have a common point.
The conditional entropy for this \(m\) is then at most the entropy of membership in the compact set plus \(\epsilon\log|\operatorname{range}(Z_N)|\).
For fixed \(N\) this tends to zero as \(\epsilon\downarrow0\), a contradiction.

<a id="interior"></a>
### The neutral terms and the interior first crossing

We may impose the following additional conditions of full probability.
For every unit-modulus root \(\lambda\) of \(P\),
\[
                \frac1m\sum_{j=1}^m \bar x_{-j}\lambda^j\to0 .
\]
Distinct centered coordinates are orthogonal because the corresponding two circle variables are jointly Haar.
Indeed an integer character relation between the two powers of a root would make a nonzero power rational.
As the root is a unit, a rational power value would be a rational unit and the root torsion.
The squared mean in the last display therefore has expectation \(O(1/m)\).
Chebyshev's inequality gives a summable bound along the squares at every fixed positive tolerance, and boundedness fills the gaps.
Impose the same conditions on \(y\).

The common past carries imply that \(w_j\) for \(j<0\) agrees with a real homogeneous solution \(u_j\).
Boundedness at negative infinity excludes contracting modes by the Vandermonde argument above.
The just established means for \(x,y\) exclude neutral modes by averaging the remaining finite exponential sum.
Thus \(u\) is a sum of expanding modes, \(Au=0\) pointwise, and \(\sup_{j<0}|u_j|\le C_P'\eta\) by solving from the first \(d\) coordinates of the initial buffer.
This argument also proves that equality of all bilateral carries determines the trajectory on that conull set, since the expanding modes would be bounded at positive infinity as well.

The two endpoint bounds force the carry differences to vanish on the two buffers inside \([0,N)\), by integrality and \(\eta\|P\|_1<1\).
If \(P\mid K\), then \(M_P^{N-1}K(M_P^{-1})e_d=0\) by reciprocity and the characteristic polynomial, contradicting the different endpoints (12).
For a correction \(n\) as in the theorem put \(\ell=\operatorname{ord}_0(K-Pn)\).
By the support restriction \(B_N\le\ell<N-B_N\).
For \(j<\ell\) the recurrence gives \(w_j-n_j=u_j\), and at \(\ell\) the difference from \(u_\ell\) equals the nonzero integer coefficient of \(K-Pn\), since \(p_0=1\).
Thus the same integer is the coefficient of \(A(w-n)\) at \(\ell\) because \(Au=0\) and \(A(0)=1\).

Now take the correction given by nearest integers to \(w_j\) on the block.
It satisfies the support restriction since both endpoint buffers include the necessary \(d\) extra positions at the terminal end.
At the first mismatch \(|u_\ell|\ge1/2\).
The first \(i\) with \(|u_i|\ge\delta\) is therefore in \([B_N,\ell]\), using the small initial values.
For every earlier \(j\) we have \(h(w_j)=u_j\) by periodicity and (2).
It follows that \((Th(w))_i=-u_i\).
Replacing \(w\) by the truncation \(b\) changes that value by at most \(H\|T\|_1 C_P'\eta\), proving (14).

Finally, \(P b-K\) is supported on \([0,d)\) and \([N,N+d)\).
Only the omitted past and the last \(d\) entries of \(b\) contribute, so
\[
           \|P b-K\|_1\le 2\eta\sum_{j=1}^d j |p_j|.
\]
This gives (13) on dividing by \(O\), whose inverse Taylor coefficients are bounded.
For every integer polynomial \(n\), compare \(A(b-n)\) with \((K-Pn)/O\).
At the first nonzero coefficient of \(K-Pn\) the former has modulus at least \(1-C_P\eta\).
At the last nonzero coefficient, shifted down by \(d\), the same holds for \(A(X^{-1})(b-n)\), since \(P(X^{-1})=X^{-d}P(X)\) and the reverse series for \(1/O(X^{-1})\) has bounded coefficients and constant one.

To realize this inside (3), take another approximation \(b'\) for \(Q=X^J(1-X^M)\) with \(M>N\) and error at most \(C_P\eta/(1+\|K\|_1)\), increasing \(C_P\) to at least one.
Then
\[
             \|b'K-Qb\|_\infty\le 3 C C_P\eta
\]
by applying (13), the second approximation and the bilateral inverse of \(A\).
The first copy of \(b\) in \(Qb\) retains its crossing by causality.
The Lipschitz bound therefore gives the crossing up to \(O_{P,h}(\eta)\) at the corresponding index for \(b'K\).
Both the multiplier and the two ends of the window are accounted for.

<a id="limit"></a>
## Remaining obstruction

For example take \(C_j\) to be the indicator of the event in (5) with zero offset.
This is a finite measurable observation.
By (5) with \(l=2\), the one-symbol entropy is \(O_{h,\delta}(\mu^2\log(1/\mu))=o(\mu)\) as \(\mu\to0\), by the binary entropy formula.
Even with the whole indicator sequence, the two selected trajectories can therefore have the interior defect in (14) on every sufficiently late input.
This rules out inferring uniformly small differences just from that common observation and the allowed endpoint data.
It gives no frequency bound for special pairs selected by a different arithmetic construction.

## Assessment history

### Decision tail-rounding-and-orbit-entropy

| Field | Value |
| --- | --- |
| date | 2026-12-26T03:26 |
| status | proved |
| reason | The first crossing on the shift orbit and the entropy lost by the common observation persist under the stated two endpoint constraints. Neither result decides whether a different rule selects one favorable pair. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C475 v2](#statement) | Coefficient inequalities, simultaneous shift and reversal bounds and the fixed-time estimate. |
| argument | [Rounding](#rounding) | Finite signing, the disk zero obstruction and the energy increment. |
| argument | [Approximation](#separation) | Laurent inverse, phase returns and the first coefficient. |
| argument | [Both orientations](#crossing) | The real exponential sum and reversal under reciprocal shifts. |
| argument | [One exterior root](#single) | Lower bounds under the finite phase budget. |
| argument | [One time](#haar) | Minimal subsums, moments and the fixed-time probability. |
| argument | [Comparison](#scope) | Uniformity on a hypothetical shrinking sequence. |
| argument | [Theorem 3](#code) | Complete observations, endpoint buffers, additional labels and support of corrections. |
| argument | [Entropy](#information) | Atom sizes, conditional entropy and compact approximation. |
| argument | [Neutral and expanding modes](#interior) | Vanishing of the neutral coefficients, nondivisibility and the interior first crossing. |
| argument | [Rare observations](#limit) | Consequence for the common indicator and the limit of this obstruction. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| dependency | [C475 v1](Yin_C_G0475_v1.md#statement) | Circle normalization and analytic multiplication. |
| dependency | [C147 v199](Yin_C_G0147_v199.md#separation) | First coefficient test. |
| dependency | [GFL26](../audits/literature/GFL26/Yin_U001.md#signing) | Finite real column signing, statement and applicability. |
| dependency | [JT26](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) | Integer resultant with a monic polynomial. |
| dependency | [C927 v1](Yin_C_G0927_v1.md#torus) | Recurrence, character and quotient description. |
| dependency | [ESS02](../audits/literature/ESS02/Yin_U001.md#ess-exact-counting-bound) | Uniform count at bounded rank, applied with nondegenerate signed tuples. |
| dependency | [ESS02](../audits/literature/ESS02/Yin_U001.md#ess-normalized-power-shapes) | Translation of the minimal labeled subsums including repeated positions. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records in the stated comparison. |
| support | [C933 v87](Yin_C_G0933_v87.md#partition) | Partition by minimal vanishing blocks. |
| support | [C798 v2](Yin_C_G0798_v2.md#mp3-actual-integral-seeds-in-every-fixed-salem-degree) | Fixed-degree examples only. |
| support | [C303 v1](Yin_C_G0303_v1.md#two-endpoint-carry-lower-entropy) | Comparison with the case without neutral modes. |
| review | [R2111](../audits/reviews/Yin_R_G2111_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-tail-rounding-and-orbit-entropy)
