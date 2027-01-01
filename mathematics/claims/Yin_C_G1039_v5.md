---
author: Yin
---

# Simultaneous interlacing and the denominator of the last coefficient

<a id="origin"></a>
## Positive weights on a prescribed trace set

On 1 January 2027 UTC I proposed the construction and the finite moment test as a strategy delegate for Sheng Yin and developed this proof on assignment in [S104](../strategies/Yin_S_G0104.md#moments) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common question](../tasks/Yin_T_G0002_v1.md#contract).
The starting point is the [one-coordinate theorem of C1039 v4](Yin_C_G1039_v4.md#statement) under its [selected decision](Yin_C_G1039_v4.md#decision-one-coordinate-and-the-scalar-square-exception).
The [integral residue test in C904 v138](Yin_C_G0904_v138.md#discriminant) multiplies the weights on the whole trace orbit.
Here we estimate the weight of an individual retained trace from a finite list of moments and allow arbitrary additional torsion traces.
On a particular grid we construct a monic interlacer with integral coefficients in every positive degree.
We determine the cost of the missing coefficient even when the other integral coefficients are free.

<a id="statement"></a>
## The surviving poles and the cost of a finite list of moments

All logarithms are natural.
Use probability arclength \(\nu\) on the unit circle as in [Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial \(P(Z)=a\prod_i(Z-\alpha_i)\) we use the [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001),
\[
 m(P)=\int\log|P|\,d\nu=\log|a|+\sum_i\log\max(1,|\alpha_i|).
\]
The sum counts multiplicities.
Write \(h(\alpha)\) for the [absolute logarithmic height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) of Smy08, arXiv v2, §§1–4, pp. 322–327, given by dividing the logarithmic measure of the primitive integer minimum by its degree.

Let \(K\) be a number field and let \(\mathbb E_\sigma\) denote uniform average over the embeddings into \(\mathbb C\), counting both members of a complex pair.
We enlarge \(K\) to include any finite list of algebraic data in use.
For a nonzero polynomial \(H\) over \(K\) put
\[
 B_f(H)=\frac{1}{[K:\mathbb Q]}\sum_{\mathfrak p}
          \log\max(1,\|H\|_{\mathfrak p}),\qquad
 \|H\|_{\mathfrak p}=\max_j |[X^j]H|_{\mathfrak p},\qquad
 |a|_{\mathfrak p}=(\mathrm N\mathfrak p)^{-\operatorname{ord}_{\mathfrak p}(a)}
 \quad(a\ne0).
\]
Here \(|0|_{\mathfrak p}=0\), and \(\mathfrak p\) runs through the nonzero prime ideals.
We use the [integer valuation convention of BGH21, arXiv v5, §2, p. 4](../audits/literature/BGH21/Yin_U001.md#normalization) and the [product formula and extension invariance of C904 v313](Yin_C_G0904_v313.md#places) under its [selected decision](Yin_C_G0904_v313.md#decision-whole-blocks).
In particular \(B_f\) is the quantity \([K:\mathbb Q]^{-1}\log\mathrm N\mathfrak d\), where \(\mathfrak d=\{a\in\mathcal O_K:aH\in\mathcal O_K[X]\}\).

Let \(D(X)=\prod_y(X-y)\) have degree \(n\ge1\) on distinct algebraic integer nodes \(y\), all real at every embedding.
For a monic polynomial \(H\in K[X]\) of degree \(n-1\) we require
\[
 \frac{H(X)}{D(X)}=\sum_y\frac{w_y}{X-y},\qquad
 w_y=\frac{H(y)}{D'(y)},\qquad \sigma w_y>0
                    \quad\text{for every }y,\sigma.                 \tag{1}
\]
Thus \(\sum_y w_y=1\).
We call (1) simultaneous strict interlacing.
We always use the reduced fraction, allowing cancellation from the original monic pair.
Write \(c_j=\sum_y w_y y^j\) for \(j\ge0\), and use
\[
 Q_0=2,\qquad Q_1=X,\qquad Q_{j+1}=XQ_j-Q_{j-1},\qquad
 Q_j(z+z^{-1})=z^j+z^{-j}.
\]
The last identity follows by induction as in [C917 v221](Yin_C_G0917_v221.md#spectral).
A torsion trace is \(\zeta+\zeta^{-1}\) for a root of unity \(\zeta\).
Integral means algebraically integral.

**Integral interlacers.**
There is an absolute \(\delta>0\) such that if \(H\) is integral, all node images belong to \([-2-\delta,2+\delta]\) and at least one lies outside \([-2,2]\), then the reduced pair is one of
\[
 \begin{array}{c|c|c}
 D & H & \text{weights}\\ \hline
 X-y & 1 & 1\\
 X^2-r & X & 1/2,\ 1/2 .
 \end{array}                                                        \tag{2}
\]
In the second row \(r\) is a totally positive algebraic integer and the two nodes are opposite.
Both rows suffice under the given spectral conditions.
If every image belongs to \([-2,2+\delta]\) and one exceeds two, only the first row is possible.

**A finite list of integral moments.**
Let \(P\in\mathbb Z[Z]\) be monic irreducible reciprocal of degree \(d\), with \(\mu=m(P)>0\) sufficiently small.
Suppose all traces \(\alpha+\alpha^{-1}\) of its roots are real and every positive power of a root retains degree \(d\).
Take any nonempty subset of its distinct traces together with any finite set of torsion traces as the nodes of \(D\).
For \(n\ge2\) and an integer \(L\ge0\) suppose \(c_1,\ldots,c_L\) are integral.
Put \(W=\min(1+L,\mu^{-1})\).
Uniformly in all these data and the field, each retained trace \(t\) from \(P\) satisfies
\[
 \boxed{\quad
     \mathbb E_\sigma \sigma w_t\ll W^{-1},\qquad
     B_f(H)+\mathbb E_\sigma\log|\sigma D'(t)|\ge\log W-O(1).
 \quad}                                                             \tag{3}
\]
An integral \(H\) on this same set of nodes, allowing \(n=1\), forces \(D=X-t\).

Let \(M(j)\) be the least positive logarithmic measure through degree \(j\) among all nonzero integer polynomials.
Retain the hypotheses of (3), in particular \(n\ge2\) and integrality through index \(L\).
Suppose \(P\) ranges along a sequence of [strict records](Yin_C_G0933_v35.md#records) with \(\mu\to0\) and the extra selection
\[
 \mu=M(d)<M(d-1),\qquad
 M(\lfloor\sqrt d\rfloor)>e^{1/\log d}\mu .
\]
If \(B_f(H)\le B\) for a fixed \(B\ge0\), the number of retained traces from \(P\) is \(O_B(1)\) and
\[
                    \log W\ll_B 1+n\mu/d .                          \tag{4}
\]
In particular \(L\to\infty\) forces \(n\gg_B(d/\mu)\log W\).
There is no a priori bound on the number or orders of the torsion traces.

**A Salem trace and one grid.**
Let \(\lambda=e^\mu>1\) be a Salem number of degree \(2m\ge4\), with \(t=\lambda+\lambda^{-1}\) of degree \(m\).
Its reciprocal minimum has logarithmic measure \(\mu\) since only \(\lambda\) is exterior.
We call the trace images in \([-2,2]\) compact.
Thus the other trace conjugates are in \((-2,2)\).
For each integer \(N\ge2\) put
\[
 D=(X-t)Q_N,\qquad
 H_0=(X-t)\frac{Q_N'}{N}+\frac{Q_N(t)}{4N}.                           \tag{5}
\]
If \(N\mu\le1\), then \(H_0\) satisfies (1), every coefficient except the constant is integral and the constant is nonintegral.
For sufficiently small \(\mu>0\), every \(H\) satisfying (1) on this grid with all nonconstant coefficients integral satisfies
\[
 \boxed{\qquad B_f(H)=B_f(H(0))\ge
             \log N-\frac{\log(1+N\mu)}m-O(1).\qquad}                 \tag{6}
\]
Here and below the finite cost of the scalar zero is zero.
The constant in (6) is absolute.
For \(N\mu\le1\) the minimum cost in each fixed admissible coefficient field containing \(t\) is \(\log N+O(1)\), even with the integral coefficients free.
The example (5) lies in each such field and the possible norms of the finite denominator ideals are positive integers, so a minimum exists there.
The same uniform bounds hold for the infimum over these fields, without an assertion of attainment across fields.
For every fixed Salem input there are arbitrarily large \(N\) admitting such \(H\) with
\[
                    B_f(H)\le (1-1/m)\log N+O_t(1).                 \tag{7}
\]
These examples have the same nonconstant coefficients as \(H_0\).
Consequently a uniform lower bound \(\log N-O(1)\) needs a restriction on the grid length.

<a id="reduction"></a>
## Reduction and the opposite pair

Start over a coefficient field \(K_0\) with monic polynomials \(\widetilde H,\widetilde D\) of consecutive degrees, the denominator of larger degree and integral.
Divide both by their monic greatest common divisor to obtain \(H,D\).
The common divisor and \(D\) are integral since their roots are algebraic integers.
Monic division shows that integrality of \(\widetilde H\) is equivalent to that of \(H\).
For a positive atomic representation we require simple poles after cancellation.
A pole with zero weight disappears, and the same cancellations hold at every embedding since embeddings preserve polynomial identities and nonvanishing.
For distinct ordered real poles, (1) is equivalent to having one simple zero of the numerator in each open gap at every embedding.
Indeed \(H(y)\) then has the sign of \(D'(y)\) by monicity, and conversely these signs force all \(n-1\) zeros by the intermediate value theorem.
The expansion at infinity is
\[
             H/D=\sum_{j\ge0} c_j X^{-1-j},\qquad c_0=1 .
\]
Multiplication by \(D\) gives the coefficient at \(X^{n-1-j}\) of \(H\) as \(c_j\) plus an integral linear combination of earlier moments for \(0\le j<n\).
All later moments follow by the monic recurrence of \(D\).
Consequently integrality of \(H\) is equivalent to integrality of all moments and already follows from the first \(n-1\) after \(c_0\).

Choose \(\delta\) no larger than the three constants in the [probability and matrix assertions of C1039 v4](Yin_C_G1039_v4.md#statement).
At each embedding use the probability measure with masses \(\sigma w_y\) at \(\sigma y\).
The one-sided assertion gives a point mass when it applies.
In the symmetric case the square has constant value on each support.
Distinctness and strict positivity leave at most two nodes, and if there are two then \(D=X^2-r\) with \(r\in K_0\) totally positive and integral.
Write \(a=c_1\).
The variance \(r-a^2\) is strictly positive at every embedding.
The matrix
\[
 A=\begin{pmatrix}a&\sqrt{r-a^2}\\ \sqrt{r-a^2}&-a\end{pmatrix}
\]
is connected and real symmetric at all embeddings, with \(A^2=rI\).
Its diagonal moments are integral since they are \(r^j\) and \(\pm a r^j\) in even and odd degrees, respectively.
The largest absolute eigenvalue over all embeddings is greater than two and at most \(2+\delta\).
Equation (4) of C1039 v4 therefore gives \(a=0\).
The two weights have to be equal, giving (2).
Conversely, a surviving linear factor over \(K_0\) requires \(y\in K_0\), and the quadratic case requires \(r\in K_0\) with both opposite roots present.
For either such divisor of \(\widetilde D\), multiplication of the indicated numerator by \(\widetilde D/D\) gives the required integral numerator over \(K_0\).

For the inputs of (3) the roots of \(P\) are units, and every trace image has absolute value at most \(2\cosh\mu\) by reciprocity and the root formula.
Some image of each retained original trace has absolute value greater than two by irreducibility, reality of the traces and \(\mu>0\).
The trace of a nontorsion root cannot be a torsion trace since the two lifts are determined by their quadratic.
If two original traces were opposite, some two distinct roots of \(P\) would agree after squaring, contrary to degree preservation.
Thus (2) leaves just the single original trace once \(\mu\) is small enough.
For a Salem number degree preservation follows directly.
If two distinct conjugates had the same positive power, an automorphism carrying the first to \(\lambda\) would carry the second to another conjugate of modulus \(\lambda\), which is unique.
The Salem trace has degree half the degree of the reciprocal minimum since exactly the inverse pairs have equal traces.

<a id="short"></a>
## An absolute finite set for short moments

Write \(\mu_\sigma\) for the probability in (1) at \(\sigma\), and put \(b_j=\sum_y w_y Q_j(y)\).
In particular \(b_0=2\) and \(b_j\) is integral for \(j\le L\).
For some absolute \(\eta>0\) there is a fixed finite set of totally real algebraic integers, excluding \(2,-2\), containing \(b_j\) whenever
\[
                 1\le j,\qquad 4j\le L,\qquad j\mu\le\eta .           \tag{8}
\]
We give the finite range argument since the [short moments of C1039 v4](Yin_C_G1039_v4.md#short) were taken from an infinite integral sequence.

At an embedding with an expanding original trace, its \(Q_j\) value has absolute value greater than two.
The square of this value differs from that at every other retained node.
Indeed equality at another original node would identify their \(2j\)-th powers up to inversion by \(Q_j^2=2+Q_{2j}\), contradicting degree preservation on distinct inverse pairs.
Torsion traces give values of absolute value at most two.
Hence the variances of both \(Q_j\) and \(Q_j^2\) are nonzero integral elements, strictly positive at all embeddings.

We use the following observation also for longer grids.
If \(b\) is an algebraic integer with all images real of modulus at most \(2+o(1)\) and its degree tends to infinity, then
\[
       \mathbb E_\sigma \sigma(b^2)=2+o(1),\qquad
       \mathbb E_\sigma (\sigma(b^2)-2)^2=2+o(1).                    \tag{9}
\]
This is [C1039 v1, (4)](Yin_C_G1039_v1.md#means) under its [selected decision](Yin_C_G1039_v1.md#decision-connected-hermitian-matrices-over-varying-fields) applied to \(b^2-2\), of degree at least half that of \(b\).
Suppose \(4-b^2=v+h_0\) with two nonzero integral elements of bounded real images and the mean of the negative part of each tending to zero.
Their mean moduli are each at least one by the integer norm and have sum \(2+o(1)\) by (9).
Each modulus therefore tends to one in mean square.
Indeed on a fixed bounded interval \(0<u\le C\) we have \((u-1)^2\ll_C u-1-\log u\) by continuity of the ratio away from one and its finite limits at zero and one.
The mean logarithm of each modulus is nonnegative.
Boundedness and the estimates on the negative parts give the same convergence for the signed values.
This contradicts the second assertion of (9).

To prove (8), consider any sequence with \(4j\le L\) and \(j\mu\to0\).
Put \(U=2+b_{2j}\), \(v=U-b_j^2\) and \(h_0=4-U\).
Then \(\sigma U=\int Q_j^2\,d\mu_\sigma\le4+\epsilon\), where \(\epsilon=4\sinh^2(j\mu)\to0\).
If \(h_0=0\), the variance of \(Q_j^2\) at every embedding is at most \((4+\epsilon)4-16=4\epsilon\), impossible by its norm.
If \(b_j=\pm2\), the variance \(v\) is at most \(\epsilon\) everywhere, also impossible.
Since \(v\) is positive and \(\sigma h_0\ge-\epsilon\), (9) rules out degrees tending to infinity.
Failure of a common degree bound for any positive \(\eta\) would give such a sequence by taking \(\eta\downarrow0\).
The same reasoning excludes the two endpoints for some common \(\eta\).
Bounded degree and bounded conjugate moduli give finiteness by bounding the integer coefficients of the minimal polynomials.

<a id="weight"></a>
## An individual weight from a square of a polynomial

For any fixed number field \(F\) and \(t=\alpha+\alpha^{-1}\) as in (3), condition on \(\sigma|_F=\tau\) after adjoining \(F\).
Uniformly over \(\tau\) and integers \(l\ge1\) with \(l\mu\le1\),
\[
 \left|\mathbb E_{\sigma\mid\tau} Q_l(\sigma t)\right|
                       \ll_F \sqrt{\log(2d)/d}.                       \tag{10}
\]
In fact the [relative phase bound of C904 v271, (3)](Yin_C_G0904_v271.md#phases) under its [selected decision](Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) applies to \(a=\alpha^{\pm l}\) with base \(F\).
Its relative degree \(e\) is between \(d/[F:\mathbb Q]\) and \(d\) by degree preservation, and \(h(a)=l\mu/d\le1/d\).
The mean over \(\tau\) of the squared conditional phase mean is at most \(6h(a)+3\log(2e)/e\).
All conditional means use equally repeated images, and the number of \(\tau\) is fixed.
Also \(|\log|\sigma a||\le1\) and \(\mathbb E_\sigma|\log|\sigma a||=2h(a)\) by the unit norm.
Replacing each phase by the actual image thus costs \(O_F(1/d)\) even conditionally, since \(|\exp(u)-1|\le3|u|\) for \(|u|\le1\).
Adding the two bounds gives (10).

Take \(F\) generated by the finite set of (8).
For unbounded \(W\) take \(r=\lfloor\min(L/8,\eta/(2\mu),1/(2\mu))\rfloor\), so \(r\asymp W\) for large \(W\).
For bounded \(W\), (3) follows from \(\sigma w_t\le1\), nonnegativity of \(B_f\) and the nonzero integer norm of \(D'(t)\).
For real \(u\) put \(S_r(u)=\sum_{j=1}^r Q_j(u)^2\).
Then \(S_r(u)\gg r\) for \(r\ge2\), since \(z^2+(z^2-2)^2\ge7/4\) and one can sum over \(j,2j\) for \(1\le j\le r/2\), using each index at most twice.
At each embedding,
\[
 \begin{aligned}
 (\sigma w_t) S_r(\sigma t)^2
 &\le\int\left(\sum_{j=1}^r Q_j(\sigma t)Q_j(x)\right)^2d\mu_\sigma(x)\\
 &=\sum_{j,k=1}^r Q_j(\sigma t)Q_k(\sigma t)
                          \,\sigma(b_{j+k}+b_{|j-k|}).
 \end{aligned}                                                       \tag{11}
\]
The product identity in the last line follows by expanding the two reciprocal powers.
The \(b\)'s used there lie in \(F\) and have bounded images.
After taking the mean the diagonal contributes \(O(r)\).
Each off-diagonal term contributes \(O(\sqrt{\log(2d)/d})\) by conditioning on \(F\), applying the product identity again and using (10) at the two positive frequencies.
By [C219 v10](Yin_C_G0219_v10.md#bound) under its [selected decision](Yin_C_G0219_v10.md#decision-simultaneous-twists-and-overshoot), \(\mu^{-1}\le\exp(O(\sqrt{\log(2d)}))\), since the absolute polynomial discriminant is at least one.
Thus \(r\sqrt{\log(2d)/d}=o(1)\) as \(\mu\to0\), which forces \(d\to\infty\).
Dividing the averaged (11) by a constant times \(r^2\) proves the weight bound.

At every finite prime the integrality of \(t\) gives \(|H(t)|_{\mathfrak p}\le\|H\|_{\mathfrak p}\).
Since \(H(t)\ne0\), the product formula gives
\[
  -B_f(H)\le\mathbb E_\sigma\log|\sigma H(t)|
       =\mathbb E_\sigma\log|\sigma D'(t)|+\mathbb E_\sigma\log(\sigma w_t).
\]
The last summand is at most \(\log\mathbb E_\sigma\sigma w_t\).
This proves (3).

<a id="padding"></a>
## Additional torsion traces on selected records

Use the [record reduction of C933 v35, (9)](Yin_C_G0933_v35.md#records) under its [selected decision](Yin_C_G0933_v35.md#decision-dyadic-code-transfer).
It gives irreducibility, reciprocity, unit roots and degree preservation at all positive powers on the tail of the shrinking sequence.
The real trace and selection hypotheses in (4) are imposed separately.

Put \(G(Z)=Z^nD(Z+Z^{-1})\) and \(F_1(Z)=Z^{n-1}H(Z+Z^{-1})\).
They have no common zero since both have constant term one and \(H,D\) are coprime.
The only nontorsion poles of \(F_1/G\) are the two lifts of each retained original trace.
For the [joint torus height of C904 v284, (1)](Yin_C_G0904_v284.md#statement) the finite part is at most \(B_f(H)\) by the integral substitution and monicity of \(G\).
The infinite part is the mean of
\[
 m(G^\sigma)+\int\log^+|H^\sigma(z+z^{-1})/D^\sigma(z+z^{-1})|\,d\nu(z),
 \qquad \log^+u=\log\max(1,u).
\]
Here \(m(G^\sigma)\le\mu\) since the nontorsion roots form a subset of those of \(P\).
The integral is absolutely bounded by the [positive residue calculation in C904 v226](Yin_C_G0904_v226.md#measure) under its [selected decision](Yin_C_G0904_v226.md#decision-weak-pencil-record-drops-adopted).
Indeed for a positive sum of simple fractions on the real line with mass one, the sets above \(s>0\) and below \(-s\) have length \(1/s\) each.
This is the finite atomic identity proved there by comparing the second coefficients at the level crossings, with [AW15, arXiv v2, Proposition 2.6, (2.16), PDF p. 7](../audits/literature/AW15/readme.md#edition) for attribution.
The angular probability of a real set of length \(a\) is \(O(\sqrt a)\) by the density \(1/(\pi\sqrt{4-x^2})\) on \((-2,2)\).
Integration of the resulting \(O(e^{-s/2})\) bound for the tail of the positive logarithm suffices.
Hence \(T(F_1,G)\le B+O(1)\).

The [pole count of C904 v310, (2)](Yin_C_G0904_v310.md#statement) under its [selected decision](Yin_C_G0904_v310.md#decision-selected-poles) now bounds the number of retained original traces by \(O_B(1)\).
For a given \(t\), the other original traces contribute \(O_B(1)\) to the mean logarithm of \(|D'(t)|\) since all differences have bounded conjugate moduli.
For the torsion traces use [C904 v284, (2)](Yin_C_G0904_v284.md#statement) under its [selected decision](Yin_C_G0904_v284.md#decision-first-independent-rows).
It gives nonzero Laurent polynomials \(U,V\) with \(F_1V=GU\), bounded term count in terms of \(B\) and exponents \(O_B(n)\) in absolute value since the original supports lie in \([0,2n]\).
Every lifted torsion pole is a zero of \(V\).
The [torsion zero set argument in C147 v126](Yin_C_G0147_v126.md#torsion) under its [selected decision](Yin_C_G0147_v126.md#decision-cyclotomic-free-sparse-corrections) expresses these zeros of \(V\) on roots of unity as a union of \(O_B(1)\) whole sets \(\{\xi:\xi^a=\omega\}\).
Here \(\omega\) is a root of unity and \(1\le a\ll_B n\) since each such set lies in the zero set and its size is bounded by the exponent span.

For \(t=\alpha+\alpha^{-1}\) and \(s=\xi+\xi^{-1}\),
\[
                  t-s=\alpha^{-1}(\alpha-\xi)(\alpha-\xi^{-1}).
\]
Each difference on the right has nonnegative mean log modulus by its nonzero integral norm, and \(\alpha\) is a unit.
Each lift occurs at most twice, including the coincident lifts of the endpoints.
We may therefore sum over twice the whole covering, as in the [grid argument of C904 v288](Yin_C_G0904_v288.md#torsion).
Each complete set contributes at most
\[
  \mathbb E_\sigma\log|\sigma(\alpha^a-\omega)|
                   \le\log 2+a h(\alpha)=\log 2+a\mu/d .
\]
This proves (4) by (3), including when the extra torsion set is empty.

<a id="grid"></a>
## Inserting one trace while keeping the grid moments

Write \(\theta_i=(2i-1)\pi/(2N)\) and \(s_i=2\cos\theta_i\) for \(1\le i\le N\).
These are the simple zeros of \(Q_N\), and
\[
             Q_N'(s_i)=(-1)^{i-1}N/\sin\theta_i .
\]
Indeed \(Q_N(2\cos\theta)=2\cos(N\theta)\).
The polynomial \(Q'_N/N\) is monic integral by differentiating \(Q_N(z+z^{-1})\), since the quotient
\((z^N-z^{-N})/(z-z^{-1})\) is a polynomial in \(z+z^{-1}\) with initial values \(1,X\) at \(N=1,2\) and the same recurrence as \(Q_j\).
Its ratio to \(Q_N\) gives the uniform weights \(1/N\).

For every \(1\le j<2N\), summing \(Q_j(s_i)\) gives zero by taking all the \(2N\) roots of \(z^{2N}=-1\) and summing their \(j\)-th powers.
The product identity in (11) gives orthogonality of \(1,Q_1,\ldots,Q_{N-1}\) for the uniform grid measure, with squared norms \(1,2,\ldots,2\).
Expanding the polynomial equal to one at \(s_i\) and zero at the other nodes in this basis yields
\[
 L_i(T)=\frac{Q_N(T)}{(T-s_i)Q_N'(s_i)}
       =\frac{1+\tfrac12\sum_{j=1}^{N-1}Q_j(s_i)Q_j(T)}{N}.          \tag{12}
\]
In particular \(|L_i(T)|\le2\) for \(T\in[-2,2]\) and \(|L_i(\sigma t)|\le2\cosh1<4\) if \(N\mu\le1\).
No image of \(t\) is a grid point.
At an embedding with \(T=\sigma t\), (5) gives weights
\[
                    \frac1{4N}\ \text{at } T,\qquad
                    \frac1N-\frac{L_i(T)}{4N}\ \text{at }s_i .
\]
They are strictly positive and sum to one.
The added constant is nonzero and has all images of modulus at most \(2\cosh(1)/(4N)<1\), so its norm rules out integrality.
The common denominator \(4N\) gives \(B_f(H_0)\le\log(4N)\).

Adding any constant to \((X-t)Q'_N/N\) preserves the uniform grid moments through index \(N-1\), since the change in the quotient begins at \(X^{-N-1}\) at infinity.
Conversely these moments determine every nonconstant coefficient by monic division.
For these prescribed moments take \(r=\lfloor(N-1)/2\rfloor\) in (11).
If \(r\ge2\), the integral equals \(2S_r(T)\) by grid orthogonality since its integrand has degree at most \(N-1\).
Thus the weight of \(T\) is at most \(2/S_r(T)\).
For arbitrary integral moments through \(N-1\), (3) already gives an upper bound \(O(1/N)\) for the mean weight when \(N\mu\le1\).
In fact \(D'(t)=Q_N(t)\), whose images are bounded by \(2\cosh1\) in this range, so (3) yields \(\log N-O(1)\) for the denominator cost.
Bounded \(N\) is absorbed in the absolute constant.

<a id="example"></a>
## A unit at the degree-ten Lehmer input

The polynomial is the one in the [Lehmer benchmark of C345 v291](Yin_C_G0345_v291.md#benchmark-proof) under its [selected decision](Yin_C_G0345_v291.md#decision-cyclotomic-comparison-encoding-reviewed).
We give the calculation here.
Put
\[
 S=X^5+X^4-5X^3-5X^2+4X+3 .
\]
Expanding \(Z^5S(Z+Z^{-1})\) gives \(Z^{10}+Z^9-Z^7-Z^6-Z^5-Z^4-Z^3+Z+1\).
Over \(\mathbb F_2\) we have \(S(0)=S(1)=1\) and \(S(X)\equiv X\bmod(X^2+X+1)\).
This proves irreducibility over the rationals, since a proper monic factorization would reduce to one with a linear or irreducible quadratic factor.
The values at \(-2,-1,2\) are all \(-1\), and the remainder modulo \(X^2+X-1\) is \(X+2\).
Thus \(S\) is positive at the two roots of that quadratic, one in \((-2,-1)\) and the other in \((-1,2)\).
Finally \(16^5 S(33/16)=1604529>0\).
These signs give four roots in \((-2,2)\) and a fifth \(t\) in \((2,33/16)\).
Since \(t^2-4\) is negative at a real embedding, the reciprocal quadratic over \(\mathbb Q(t)\) is irreducible.
Hence the lift is a Salem minimum, and \(2\cosh(1/4)>33/16\) gives \(\mu<1/4\).

For \(N=4\), \(Q_4=X^4-4X^2+2\) satisfies the exact identity
\[
        Q_4(X)\big(Q_4(X)-X\big)-(X^3-X^2-2X+1)S(X)=1 .              \tag{13}
\]
Thus \(Q_4(t)\) is a unit.
To check the sign as well, take as rows the coefficients in increasing order of \(X^j Q_4\bmod S\) for \(0\le j<5\), obtained by multiplication by \(X\) and replacing \(X^5\) by \(-X^4+5X^3+5X^2-4X-3\).
The multiplication determinant gives
\[
  \operatorname{Res}(S,Q_4)=
  \det\begin{pmatrix}
  2&0&-4&0&1\\
  -3&-2&5&1&-1\\
  3&1&-7&0&2\\
  -6&-5&11&3&-2\\
  6&2&-15&1&5
  \end{pmatrix}=1 .
\]
Indeed evaluation at the five distinct roots of \(S\) diagonalizes multiplication with eigenvalues \(Q_4(y)\).
For any integral \(H\) the weight \(H(t)/Q_4(t)\) would be integral even over an extension.
All its images would lie strictly between zero and one by (1), which is impossible by the norm.
This excludes every integral simultaneous interlacer on these five nodes.
The example (5) has finite cost exactly \(\log16\) by (13).

<a id="horizon"></a>
## The exterior contribution through the last integral moment

We prove (6) on arbitrary sequences with \(\mu\to0\) and \(N\to\infty\).
A failure of the absolute bound for all sufficiently small \(\mu\) would give such a sequence, since the finite cost is nonnegative.
By the triangular relation at infinity, the hypothesis gives integrality through \(L=N-1\).
We claim
\[
  \max_{\sigma:\,\sigma t>2} 2(\sigma w_t)(\cosh(L\mu)-1)=o(1).
                                                                         \tag{14}
\]
We detail the finite range needed in the [crossing argument of C1039 v4](Yin_C_G1039_v4.md#crossing).

If (14) fails, pass to a subsequence on which the left side exceeds \(2a\) for a fixed \(0<a<1/10\).
By (8) every fixed positive index eventually gives a moment in the same finite set excluding \(2,-2\).
Use diagonal extraction as in the [circle limit argument](Yin_C_G1039_v4.md#limit), adjoining the field generated by that set.
Split the mass of each compact node equally between its two circle lifts and place any exterior mass at one, giving probabilities \(\nu_\sigma\).
For \(0\le j\le L\) we have
\[
 \sigma b_j=2\int z^j\,d\nu_\sigma(z)+E_\sigma(j),\qquad
 E_\sigma(u)=
 \begin{cases}
  2(\sigma w_t)(\cosh(u\mu)-1),&\sigma t>2,\\
  0,&\sigma t\in(-2,2).
 \end{cases}
\]
The errors tend uniformly to zero at each fixed \(j\).
Consequently the limits for each embedding of the fixed field satisfy (6) of C1039 v4, with uniform weak convergence within each type.
The [atomic mass argument there](Yin_C_G1039_v4.md#atoms) uses only these limiting moments.
It gives common atomic mass \(w\in\{0,1/2\}\) and a fixed positive integer \(l\) taking every limiting atom to one under \(z\mapsto z^l\).

Apply the [shrinking arc decomposition of C1039 v4](Yin_C_G1039_v4.md#windows) to the images under this map.
Its estimate (9) uses only uniform weak convergence and the absence of atoms in the limiting remainder.
Writing \(\kappa_\sigma\) for the part on the arc and \(\rho_\sigma\) for the remainder gives
\[
 \sigma b_{lj}=A_\sigma(j)+F_\sigma(j)+2\int z^j\,d\rho_\sigma(z),
 \qquad
 A_\sigma(j)=2\int z^j\,d\kappa_\sigma(z),\qquad F_\sigma(u)=E_\sigma(lu)
\]
for \(0\le j\le\lfloor L/l\rfloor\).
Here \(A_\sigma(0)=2w+o(1)\), \(|A_\sigma(j)|\le A_\sigma(0)\) and the one-step changes of \(A_\sigma\) are uniformly \(o(1)\).
Also \(0\le F_\sigma'\le l\mu(F_\sigma+2)\) and \(F_\sigma(2u)\ge4F_\sigma(u)\) for \(u\ge0\), by the hyperbolic double angle formula.
The maximum at \(\lfloor L/l\rfloor\) exceeds \(a\) eventually, since \(F_\sigma+2\) grows by at most \(e^{l\mu}\) in one step and the maximum at \(L/l\) exceeds \(2a\).
Thus the first integer \(J\) where the maximum reaches \(a\) lies within the available indices.
We have \(J\to\infty\) and \(\max_\sigma F_\sigma(J)=a+o(1)\).

For clarity, put \(f_\sigma=A_\sigma+F_\sigma\) on \([0,J]\) at the integers.
Its range lies in \([-1-o(1),1+a+o(1)]\).
Take lengths tending to infinity so slowly that the oscillation of every \(f_\sigma\) on intervals of this length is \(o(1)\), using the uniform one-step bound.
For each \(\sigma_0,j\) choose such an interval inside \([0,J]\) containing \(j\).
By (9) of C1039 v4 there is a \(k\) in it where the squared modulus of the remainder moment at \(\sigma_0\) plus the average of these squared moduli over all \(\sigma\) is \(o(1)\), uniformly.
All \(\sigma b_{lk}\) have modulus at most three eventually.
Since \(p(X)=X(X^2-1)\) has modulus below \(1/2\) on \([-1,11/10]\) by its two critical points and endpoints, the bounded derivative on \([-3,3]\) gives \(\mathbb E_\sigma|p(\sigma b_{lk})|\le1/2+o(1)\).
The integer norm forces \(b_{lk}\in\{0,1,-1\}\).
At \(\sigma_0\) the same choice of \(k\) puts \(f_{\sigma_0}(j)\) within \(o(1)\) of this set.
The nearest value stays constant through \(J\) by the one-step bound, so \(f_\sigma(j)=2w+o(1)\) uniformly.

At a maximizing embedding at \(J\), \(w=0\) would contradict \(F_\sigma(J)=a+o(1)\).
For \(w=1/2\) put \(j=\lfloor J/2\rfloor\) and suppress \(\sigma\).
The one-step bound gives \(F(2j)=a+o(1)\), whence \(F(j)\le a/4+o(1)\).
Then \(A(2j)=1-a+o(1)\) and \(A(j)\ge1-a/4-o(1)\).
The variance of \(\Re z^j\) under the normalized arc measure gives
\[
 A(2j)\ge 2A(j)^2/A(0)-A(0)
                \ge 1-a+a^2/8-o(1),
\]
a contradiction proving (14).

<a id="reflection"></a>
## Bounding the degrees of the moments near the end of the grid

By (14), all \(b_j\) through \(N-1\) have conjugates of modulus at most \(2+o(1)\).
We show that all these integral moments belong to one fixed finite set for sufficiently small \(\mu\) and large \(N\).
Otherwise bounded conjugate moduli allow us to choose a sequence with \(1\le j<N\) and \(\deg_{\mathbb Q} b_j\to\infty\).
Write
\[
 U_j=
 \begin{cases}
  2+b_{2j},&2j<N,\\
  2,&2j=N,\\
  2-b_{2N-2j},&2j>N ,
 \end{cases}
 \qquad v_j=U_j-b_j^2,\qquad h_j=4-U_j .
\]
On the grid \(Q_{2N-k}=-Q_k\) because the lifts satisfy \(z^{2N}=-1\).
Thus at a compact image \(T=\sigma t\) the difference between \(\sigma U_j\) and \(\int Q_j^2\,d\mu_\sigma\) is at most \(4\sigma w_t\) in modulus.
By (3) the mean weight tends to zero.
The exceptional embeddings have proportion \(1/m\to0\) and all images of \(v_j,h_j\) are bounded.
It follows that the mean negative parts of \(v_j,h_j\) tend to zero.
Also \(h_j\ne0\) since at a compact embedding the original nontorsion trace gives \(|Q_k(T)|<2\) at every positive index and has strictly positive mass.
By (9) and its consequence, \(v_j=0\) eventually, since any subsequence with \(v_j\ne0\) gives a contradiction.

For \(2j<N\) we have \(v_j=\int Q_j^2\,d\mu_{\rm id}-b_j^2>0\) since at the exterior embedding \(Q_j(t)>2\) while the grid values have modulus at most two.
For \(2j=N\) the equation \(b_j^2=2\) has bounded degree.
This proves a uniform degree bound in the lower half.
For \(2j>N\) the identity \(b_j^2=2-b_{2N-2j}\) now forces \(N/2<j<3N/4\) eventually, since the degree on the right must tend to infinity.
Put \(k=|3j-2N|<N/2\).
On the grid \(Q_3(Q_j)=Q_{3j}=-Q_k\), also for \(k=0\).
At compact embeddings the variance of \(Q_j\) is at most \(4\sigma w_t\) since \(v_j=0\).
The derivative of \(Q_3(X)=X^3-3X\) is bounded on \([-2,2]\).
Replacing \(Q_3(\sigma b_j)\) by the integral of \(Q_3(Q_j)\) costs at most a constant times the square root of the variance by the derivative bound and Cauchy–Schwarz.
It follows that
\[
 |Q_3(\sigma b_j)+\sigma b_k|
                 \ll \sqrt{\sigma w_t}+\sigma w_t .
\]
The last term accounts for the off-grid node.
At the exceptional embeddings the left side is bounded by (14).
Averaging and using (3) again gives \(o(1)\), so the integer norm forces \(Q_3(b_j)=-b_k\).
This bounds the degree of \(b_j\) by three times the bounded degree of \(b_k\), a contradiction.

<a id="slots"></a>
## Finding small grid weights near each conjugate

Divide \(H\) by \(X-t\) to write \(H=(X-t)A+c\), with \(c=H(t)\ne0\).
The monic quotient \(A\) is integral by the nonconstant coefficient hypothesis and integrality of \(t\), and \(B_f(H)=B_f(c)\).
The expansion of \(A/Q_N\) gives the same moments through \(N-1\).
Thus the coefficients of \(A\) belong to the fixed totally real field \(F\) generated by the finite set just obtained.
Indeed the ordinary moments through that index are integral combinations of \(1,b_1,\ldots,b_{N-1}\) by monicity of \(Q_j\) for \(j\ge1\), and multiplication by \(Q_N\) recovers \(A\).

For each embedding \(\tau\) of \(F\) put \(p_{\tau,i}=A^\tau(s_i)/Q_N'(s_i)\), with sum one over \(i\).
For any extension \(\sigma\) of \(\tau\), writing \(T=\sigma t\), positivity at the numerical node \(s_i\) gives
\[
           p_{\tau,i}+\frac{\sigma c}{(s_i-T)Q_N'(s_i)}>0,\qquad
                  \sigma c=(\sigma w_t)Q_N(T).                       \tag{15}
\]
For each \(\tau\) and \(s_i\) there is such an extension with \(T\) compact and \(|s_i-T|\ge1\).
Indeed (10) with \(l=1,2\) gives conditional first and second moments of \(T\) equal to \(o(1)\) and \(2+o(1)\), respectively.
The conditional proportion of exterior images is at most \([F:\mathbb Q]/m=o(1)\), and \(T\) is bounded.
The conditional mean of \((T-s_i)^2\) over all extensions is \(2+s_i^2+o(1)\), which proves the assertion.
For that extension \(|\sigma c|\le2\), so (15) gives \(p_{\tau,i}\ge-2/N\) and hence \(\sum_i|p_{\tau,i}|\le5\).

On \(\mathbb Z/(4N)\) define
\[
 f(j)=\sum_{\tau,i}p_{\tau,i} Q_j(s_i),\qquad \xi_i=e^{\mathrm i\theta_i}.
\]
It is well defined since \(\xi_i^{2N}=-1\).
For \(0\le j<N\) it equals \(\operatorname{Tr}_{F/\mathbb Q}(b_j)\) by the expansion of \(A/Q_N\).
It vanishes at \(N\), is even and changes sign under translation by \(2N\), hence is integer-valued everywhere.
With the [finite Fourier convention](../audits/literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm), the coefficient at the character \(j\mapsto\xi_i^j\) is \(\sum_\tau p_{\tau,i}\), since all the \(\xi_i,\xi_i^{-1}\) are distinct.
The sum of the moduli of the Fourier coefficients is at most \(10[F:\mathbb Q]\).
We use [San20, arXiv v5, §1, pp. 1–2, Theorem 1.1](../audits/literature/San20/Yin_U001.md#san20-u001) at the inspected statement level, with the original proof outside that inspection.
As in the [bounded field argument of C345 v79](Yin_C_G0345_v79.md#product), this gives a sum of at most a fixed integer \(C\ge1\) signed congruence indicators for \(f\).

Put \(J=2C+2\).
In any \(J\) consecutive grid indices, at most \(C\) exceptions suffice for
\[
                         |p_{\tau,i}|\ll 1/N\quad\text{for all }\tau. \tag{16}
\]
Indeed an indicator of a class modulo \(q\mid4N\) has Fourier coefficients of modulus \(1/q\) on indices divisible by \(4N/q\) and zero elsewhere, by a geometric sum.
The indices corresponding to our characters are \(2i-1\).
When \(4N/q>2J\), at most one such index in the given run contributes per indicator.
All other indicators have Fourier coefficients of modulus at most \(2J/(4N)\).
Away from the exceptions this bounds \(|\sum_\tau p_{\tau,i}|\) by \(O(1/N)\).
The individual lower bounds \(-2/N\) give (16).

For compact \(T=2\cos\theta\) take the nearest \(J\) consecutive grid angles on one side of \(\theta\) with room for that many.
For \(N\ge 2J\) such a side exists since \(T\) is off the grid.
The derivatives \(Q_N'(s_i)\) alternate in sign.
Since \(\sigma c\ne0\) and \(s_i-T\) has constant sign on this run, the second term in (15) is negative at \(C+1\) indices.
At least one of these satisfies (16).
At this index
\[
 |\sigma c|\ll |s_i-T|/\sin\theta_i\ll 1/N .                          \tag{17}
\]
For the last bound \(|\theta-\theta_i|\le J\pi/N\), and the difference of the cosines is at most \(\sin\theta_i|\theta-\theta_i|+|\theta-\theta_i|^2/2\), with \(\sin\theta_i\ge1/N\).
At \(T=2\cosh\mu\) take the first \(J\) angles at least \(\mu\), which exist for sufficiently small \(\mu\) and large \(N\).
The same choice of sign gives \(|\sigma c|\ll\mu+1/N\), since \(\sin\theta_i\gg\mu+1/N\) and \(T-s_i\ll(\mu+1/N)^2\).
The latter case occurs with proportion \(1/m\).
By the product formula \(B_f(c)\ge-\mathbb E_\sigma\log|\sigma c|\), proving (6).

<a id="length"></a>
## Why the length matters even for the uniform grid moments

Fix \(t\) and denote its conjugates by \(t_1=t,t_2,\ldots,t_m\).
For each large positive integer \(R\) there is a nonzero \(u\in\mathbb Z[t]\) with images
\[
              |u_1|\ll_t R,\qquad |u_i|\ll_t R^{-1/(m-1)}
                                           \quad(2\le i\le m).
\]
Indeed use the \((R+1)^m\) distinct sums \(\sum_{j=0}^{m-1}a_jt^j\) with \(0\le a_j\le R\) integral.
In each compact coordinate the images lie in an interval of length \(O_t(R)\).
Divide each interval into \(\lfloor R^{m/(m-1)}\rfloor\) equal parts, assigning endpoints consistently.
There are at most \(R^m\) boxes, so a difference of two sums in the same box suffices.

Put \(Y=R^{2m/(m-1)}\).
For all sufficiently large \(R\) there exists an integer \(Y\le N\le2Y\) with \(Q_N(t_i)>1\) for all \(i\ge2\).
To see this take a tuple of circle lifts of the compact traces.
Cover its nonnegative powers by finitely many balls of radius \(1/2\) in the maximum coordinate distance centered at powers of the tuple, using total boundedness.
Subtract a center exponent from \(\lfloor 2Y\rfloor\) for a ball containing that power.
The resulting exponent lies in the required interval and every coordinate of its power has distance less than \(1/2\) from one.

Choose \(q=\lceil C_t R^2\rceil\) with a sufficiently large fixed \(C_t\), and use
\[
             c=u^2/q,\qquad H=(X-t)Q'_N/N+c .
\]
Write \(\gamma_i=u_i^2/q>0\) for the corresponding images of \(c\).
We have \(\gamma_1\ll_t1/C_t\) and \(\gamma_i\ll_t1/(C_t Y)\) for \(i\ge2\).
Thus we may require \(\gamma_i<1/(2N)\) at every compact image and \(\gamma_1<2\mu\).
At each embedding the weight \(\gamma_i/Q_N(t_i)\) of the original node is positive.
At any grid angle \(\theta_j\), positivity of the grid weight follows if
\[
                      \gamma_i< |s_j-t_i|/\sin\theta_j .
\]
For \(i\ge2\), (12) gives \(|s_j-t_i|/\sin\theta_j=|Q_N(t_i)|/(N|L_j(t_i)|)>1/(2N)\).
For \(i=1\), \(t-s_j\ge\mu^2+\sin^2\theta_j\ge2\mu\sin\theta_j\).
This verifies all embeddings.
Finally \(B_f(H)\le\log q=(1-1/m)\log N+O_t(1)\), proving (7).
Even along a hypothetical shrinking Salem sequence one could choose each \(N\) so large that \(\log N-B_f(H)\) tends to infinity, since (7) holds at arbitrarily large lengths for each fixed input.

<a id="limits"></a>
## Scope of the obstruction

The two opposite traces in (2) give a reciprocal lift \(Z^4-(r-2)Z^2+1\), a square substitution in the scalar trace problem.
A single pole can be obtained by passing to a field containing that trace.
Both operations leave open the supply of useful arithmetic data for the original problem.
Under the stated power degrees, (2) excludes a probability with all moments integral on two distinct original traces of a sufficiently small real-trace record.
The selection for (4) makes no assertion that a shrinking sequence with real traces has a subsequence satisfying the extra comparison.
The construction (5) leaves a genuine finite denominator, and (6) concerns one specific family of auxiliary torsion sets.
These results do not give a representation with the required integral coefficients on arbitrary inputs or treat a nonreal trace as a real node.
They leave both alternatives of the unrestricted problem open.

## Assessment history

### Decision integral-interlacers-and-the-final-coefficient

| Field | Value |
| --- | --- |
| date | 2027-01-01T21:55 |
| status | proved |
| reason | I accept (1) through (7) under their stated conditions after R3472 and R3473. Cancellation leaves a probability measure supported on the actual poles. The short integral moments give an upper estimate for each retained trace weight on average. The transfer at the last grid coefficient uses the whole family of embeddings and does not prescribe the other integral coefficients. The length restriction matters even for the grid example. The bound for arbitrary torsion padding retains its separate record selection. The reviewed body has SHA-256 `A801F3BFBD9D0D166EC93C506ABC75D0D1E2A85549BB4E676E9AB5654FAF130B`. Before adoption I made explicit the fixed-field attainment, the infimum over fields and the direction of the general weight bound verified by the reviewers. The clarified body has SHA-256 `614735FCA3C56A9973E1E6C8D5660CE58050AC03CBBF7AD7C19FCFC50455559E`. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1039 v5](#statement) | Restrictions on simultaneous interlacing after cancellation, finite-prefix weight bounds, the selected-record degree condition and the cost of the missing coefficient for Salem traces on a Chebyshev grid. |
| argument | [Surviving nodes](#reduction) | Point support or two opposite nodes. |
| argument | [Short moments](#short) | Uniform degree bound. |
| argument | [One trace](#weight) | Averaged weight and finite cost. |
| argument | [Additional nodes](#padding) | Arbitrary torsion on selected records. |
| argument | [Insertion](#grid) | Prescribed initial coefficients and positivity. |
| argument | [Lehmer trace](#example) | Exact unit obstruction. |
| argument | [Terminal moment](#horizon) | Exterior contribution through the available prefix. |
| argument | [Final indices](#reflection) | Uniform bounds on the degree. |
| argument | [Grid weights](#slots) | Restrictions at conjugate traces. |
| argument | [Long grids](#length) | Sharp order at a fixed input. |
| argument | [Scope](#limits) | Unresolved construction problem. |
| dependency | [C1039 v4](Yin_C_G1039_v4.md#statement) | One-coordinate alternatives. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute heights. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Finite norms. |
| dependency | [C904 v313](Yin_C_G0904_v313.md#places) | Product formula and finite contributions. |
| dependency | [C917 v221](Yin_C_G0917_v221.md#spectral) | Integer trace polynomials. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Degree preservation on strict records. |
| dependency | [C1039 v4](Yin_C_G1039_v4.md#short) | Short-moment variance. |
| dependency | [C1039 v1](Yin_C_G1039_v1.md#means) | Large degree and the first two moments. |
| dependency | [C904 v271](Yin_C_G0904_v271.md#phases) | Relative phase estimate. |
| dependency | [C219 v10](Yin_C_G0219_v10.md#bound) | Degree-dependent measure bound. |
| dependency | [C904 v284](Yin_C_G0904_v284.md#statement) | Sparse multipliers of bounded joint height. |
| dependency | [C904 v226](Yin_C_G0904_v226.md#measure) | Distribution estimate for the weighted resolvent. |
| dependency | [C904 v310](Yin_C_G0904_v310.md#statement) | Pole count with record selection. |
| dependency | [C147 v126](Yin_C_G0147_v126.md#torsion) | Cover of torsion zeros. |
| dependency | [C904 v288](Yin_C_G0904_v288.md#torsion) | Derivative contribution of complete grids. |
| dependency | [C345 v291](Yin_C_G0345_v291.md#benchmark-proof) | Degree-ten benchmark. |
| dependency | [C1039 v4](Yin_C_G1039_v4.md#crossing) | Control at the first increase. |
| dependency | [C1039 v4](Yin_C_G1039_v4.md#limit) | Convergence at fixed embeddings. |
| dependency | [C1039 v4](Yin_C_G1039_v4.md#atoms) | Atomic mass. |
| dependency | [C1039 v4](Yin_C_G1039_v4.md#windows) | Translated intervals. |
| dependency | [San20](../audits/literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Fourier coefficient convention. |
| dependency | [San20](../audits/literature/San20/Yin_U001.md#san20-u001) | Signed decomposition at statement scope. |
| dependency | [C345 v79](Yin_C_G0345_v79.md#product) | Congruence indicators over a fixed field. |
| support | [C904 v138](Yin_C_G0904_v138.md#discriminant) | Comparison with previous interlacing obstructions. |
| support | [AW15](../audits/literature/AW15/readme.md#edition) | Attribution of the atomic distribution formula. |
| support | [C1039 v4](Yin_C_G1039_v4.md#decision-one-coordinate-and-the-scalar-square-exception) | Exact scope of the moment input. |
| review | [R3472](../audits/reviews/Yin_R_G3472_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3473](../audits/reviews/Yin_R_G3473_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-integral-interlacers-and-the-final-coefficient)
