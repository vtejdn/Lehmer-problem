---
author: Yin
---

# Integral Taylor series forced by small measures in a polynomial pencil

<a id="origin"></a>
## From the first coefficient to an entire sequence of coefficients

In the [quadratic families in S52](../strategies/Yin_S_G0052.md#families) one asks whether several polynomials \(A-y_iB\) with the same integral Taylor series \(B/A\) can all have small logarithmic Mahler measure.
The [first coefficient estimate](Yin_C_G0965_v5.md#statement) tests the derivative of a covering at zero.
Here the integrality of all the coefficients leads to a stronger necessary condition on maps into the same punctured sphere.
I developed this argument as a research delegate for Sheng Yin on 29 December 2026 UTC under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The main researcher proposed applying the [finite coefficient method](Yin_C_G0345_v907.md#laws) to the lift itself at the order of the first nonzero term and testing the first exponent outside its multiples by a \(2\times2\) matrix.

<a id="statement"></a>
## An integral germ on the punctured sphere

Use the [pencil hypotheses](Yin_C_G0965_v5.md#statement) with fixed \(q\ge3\).
Along a sequence let \(y_i\in\mathbb C\) tend to distinct finite limits \(a_i\), for \(1\le i\le q\).
Write
\[
 X=\widehat{\mathbb C}\setminus\{1/a_i:1\le i\le q\},\qquad
 \pi:\mathbb D\longrightarrow X,\qquad
 \pi(0)=0,\quad\pi'(0)=R>0,
\]
where \(1/0=\infty\) and \(\pi\) is the universal covering.
Let \(\psi\) be its local inverse fixing zero.
Take \(A,B\in\mathbb C[z]\) depending on the input with \(A(0)=1\) and
\[
 h=B/A=\sum_{j\ge b}h_jz^j\in\mathbb Z[[z]],\qquad
 b\ge1,\qquad v=h_b\ne0 .
\]
Assume that \(\mu=\max_i m(A-y_iB)\to0\), with \(m\) the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure).

If \(R<\varphi=(1+\sqrt5)/2\), then \(R\ge1\) and eventually \(v=\pm1\).
Every subsequence admits a further subsequence and a meromorphic map
\[
 F:\mathbb D\longrightarrow X,\qquad F(0)=0,\qquad F'(0)=1,\qquad
 F(t)\in\mathbb Z[[t]]\ \text{at zero}                              \tag{1}
\]
such that for each fixed integer \(N\ge1\), eventually on that further subsequence,
\[
                     h(z)\equiv F(vz^b)\pmod {z^{Nb+1}}.           \tag{2}
\]
The same \(F\) works for all \(N\).
The sign is in the argument of \(F\), which covers even \(b\) and does not change the punctures.
Only the germ at zero enters (2), since \(F\) may have poles inside the disk.

For \(R\le (1+\sqrt{17})/4\) there is at most one map (1), so (2) holds along the full sequence.
For \(R<\varphi\) and \(X=-X\), every map (1) is odd.
In general uniqueness can fail below \(\varphi\).
For \(R<\varphi\) with no map (1), there are \(\epsilon,\delta>0\) depending only on the limiting tuple such that \(\max_i |y_i-a_i|<\epsilon\) implies \(\mu\ge\delta\) for every such pair \(A,B\).
The gap follows by contradiction, taking both bounds to zero if it fails.
No converse from the existence of (1) to small measures is claimed.

<a id="tests"></a>
## Finite contractions in the original exponents

First we prove a test without the restriction \(R<\varphi\).
Write \(V=\psi(h)\) formally and set \(V_l=[z^l]V\), with negative coefficients read as zero.
Choose lists of fixed finite sizes of distinct nonnegative input indices \(m_j\) and distinct nonnegative output indices \(t_i\), each \(O(b)\) and allowed to vary with the pair.
For each positive difference \(l=t_i-m_j\), assume
\[
                   \ell(h_{<l})=\sum_{k<l}|h_k|=O(1).
\]
Then each such \(h_l\) is bounded and
\[
                     \limsup\big\|(V_{t_i-m_j})_{i,j}\big\|\le1      \tag{3}
\]
in Euclidean operator norm.
A fixed finite collection of these tests is allowed.
No separation is required between the normalized indices.

Cancel common factors and, if necessary, substitute \(z\mapsto z^d\) with \(d\to\infty\) as in the [radial estimates](Yin_C_G0965_v5.md#cost).
The ratio is unchanged by cancellation and all indices including \(b\) are multiplied by \(d\) in the substitution.
Thus the tested coefficients and prefix lengths are preserved and we can suppose that \(A,B\) are coprime and \(b\to\infty\).

Take subsequences to stabilize comparisons and let \(\rho_j=\lim j/b\) for each index \(j\) needed below.
Include every input, output and signed difference, and write \(\lambda=\rho_l\) for a difference under consideration.
Fix an integer \(M\ge2\) larger than every limiting rate of the tested differences.
For every positive difference with \(\lambda\ge1\), include the occupied indices of \(h_{<l}\) and all their sums with up to \(M\) summands, allowing repetition.
The lengths and integrality allow us to stabilize all support sizes and coefficients of the prefixes and the equality and ordering patterns of these finite lists.
If \(0<l\) and \(\lambda<1\), then \(h_l=V_l=0\) eventually.

<a id="laws"></a>
## Limiting phases and the lift at zero

For a uniform angle \(x\) record the phases \(\eta_j=e^{ijx}\) for the selected indices and the meromorphic function
\[
                   G_x(w)=h(e^{ix-w/b}),\qquad \Re w>0.
\]
Use the [rectangle deletion and dyadic estimates](Yin_C_G0965_v5.md#limit) together with the [joint law argument](Yin_C_G0345_v907.md#laws).
For clarity, the rectangle deletion costs \(o(1)\) in probability and gives compact closure in the topology of locally uniform spherical convergence together with the finite phase torus.
Indeed Montel applies on expanding rectangles after normalizing three moving punctures, and each fixed input gives a continuous family on the circle.
Normalize the restricted laws and extract a weak limit, denoted by \((G,(\eta_j))\) with the same symbols for the limiting phases.
The original laws have this limit on bounded continuous tests.

For each fixed large dyadic \(S_0\) the extra deletion in the radial argument costs \(O(S_0^{-1/2})\).
For each tail of the sequence take the closure of the union of the retained sets of charts and phases over that tail.
These closed sets decrease and each has probability at least \(1-O(S_0^{-1/2})\) under the limit law by the upper bound for closed sets in weak convergence.
Their intersection has the same lower bound.
Each point of this intersection comes from a convergent sequence of retained charts and phases.
Letting \(S_0\) run through arbitrarily large dyadic values therefore gives, almost surely,
\[
                G(\{\Re w>0\})\subset X,\qquad
                G(s)=O(e^{-s+O(\sqrt s)})\quad(s\to+\infty).
\]
This includes the constant zero limit.

As in the [lifting argument](Yin_C_G0345_v907.md#lift), take the analytic lift \(g\) with \(\pi\circ g=G\) agreeing with \(\psi(G(s))\) on the terminal real ray.
The same measurability proof applies by testing on a countable dense subset of the ray for eventual membership in a fixed closed disk inside the inverse chart, then lifting along segments using countably many subdivisions and inverse sheets.
The [half-plane estimate (6)](Yin_C_G0345_v905.md#decay) with delay one yields
\[
                       |g(w)|\le e^{-\Re w}.                        \tag{4}
\]
In particular \(G(s)=O(e^{-s})\) and \(g(s)=\psi(G(s))\) for large \(s\) with uniform constants and threshold.

For every fixed real \(\tau\), replacing \(x\) by \(x-\tau/b\) gives invariance of the limit under translation \(G(w)\mapsto G(w+i\tau)\) and simultaneous phase multiplication \(\eta_j\mapsto e^{-i\rho_j\tau}\eta_j\).
Translation is continuous and the phase rotations converge uniformly.
The lift translates as well, since (4) identifies its inverse sheet along the translated ray.
Consequently
\[
                \mathbb E(\overline{\eta_l}g(w))
                           =c_l e^{-\rho_l w},\qquad
                c_l=0\quad\text{if }\rho_l<1.                        \tag{5}
\]
Indeed the average is holomorphic by boundedness and Morera's theorem, and multiplication by \(e^{\rho_l w}\) makes it invariant under imaginary translations.
The vanishing follows from (4).
All recorded phase identities pass to the limit, including
\(\mathbb E(\overline{\eta_j}\eta_k)=0\) for distinct original indices, even when \(\rho_j=\rho_k\).

<a id="recovery"></a>
## Recovering coefficients at coincident limiting rates

Fix a positive difference \(l\) with \(\lambda=\rho_l\ge1\).
Let \(P\) be the Taylor polynomial of \(\psi\) through degree \(M\).
Since \((M+1)b>l\) eventually,
\[
                 V\equiv P(h)\pmod{z^{l+1}},\qquad
                 Q=V_{<l}=P(h_{<l})_{<l}.                           \tag{6}
\]
In particular \(\ell(Q)=O(1)\).
Let \(E(w),Q_\infty(w)\) be the limiting sums obtained from \(h_{<l},Q\), respectively, by replacing each occupied \(z^j\) by \(\eta_j e^{-\rho_j w}\).
The stabilization of sums of indices gives these expressions with fixed coefficients.

For the same retained charts as above, one has on the real ray
\[
                    G(s)-E(s)=O(e^{-\lambda s+O(\sqrt s)}).
\]
Indeed take the denominator \(O\) from the [cost argument](Yin_C_G0965_v5.md#cost) at radius \(e^{-1/b}\).
The function \((B-Ah_{<l})/O\) has norm at most \(1+\ell(h_{<l})\) and vanishes to order at least \(l\).
At \(e^{ix-s/b}\) for \(s>1\) the Schwarz lemma gives the additional factor \(e^{(1-s)l/b}\).
On the retained angles the [dyadic Harnack bound](Yin_C_G0965_v5.md#limit) gives \(|A/O|\gg e^{-O(\sqrt s)}\) eventually for each fixed sufficiently large \(s\).
Dividing and passing to the limit at fixed \(s\) gives the assertion.

In \(P(E(s))\) collect terms by original index before taking their limiting rates.
Those outside \(Q_\infty(s)\) all have rates at least \(\lambda\), since their original indices were at least \(l\).
As \(G(s)\) and \(E(s)\) tend to zero, \(|P(G(s))-P(E(s))|\ll |G(s)-E(s)|\) along the ray.
By (4), \(g(s)-P(G(s))=O(e^{-(M+1)s})\) uniformly.
It follows that \(g(s)-Q_\infty(s)=O(e^{-\lambda s+O(\sqrt s)})\) almost surely.
This analytic difference has norm at most \(1+\sup\ell(Q)\) on the half-plane, so the [half-plane estimate (6)](Yin_C_G0345_v905.md#decay) now at delay \(\lambda\) gives the uniform bound
\[
                |P(G(s))-Q_\infty(s)|\ll e^{-\lambda s}              \tag{7}
\]
for large \(s\).

We adapt the [coefficient extraction](Yin_C_G0345_v907.md#recovery) by taking the common denominator on a slightly larger circle.
For large fixed \(s\), put \(r=e^{-s/b}\) and let \(O_s\) be zero-free and analytic inside \(\sqrt r\), positive at zero, with logarithmic modulus the harmonic extension from that circle of \(\log\max(|A|,|B|)\).
Then
\[
 C(z)=\frac{A(rz)}{O_s(rz)},\qquad D(z)=\frac{B(rz)}{O_s(rz)}
\]
are contractions analytic on a neighborhood of the closed unit disk.
Writing \(H\) for the radial mean in [the pencil estimate (2)](Yin_C_G0965_v5.md#cost), we have
\[
 C(0)=e^{-H(s/(2b))},\qquad
 \limsup H(s/(2b))\ll1/s,\qquad
 \|C^M-1\|_2^2\le2(1-C(0)^M).                                      \tag{8}
\]
The norm uses probability arclength and the last bound follows by taking the mean of \(C^M\).

The cleared expression
\[
                    T=C^M\big(P(h(rz))-Q(rz)\big)
\]
is analytic near the closed disk and uniformly bounded on \(|z|\le1\), since \(C^Mh(rz)^k=C^{M-k}D^k\) for \(0\le k\le M\).
Taking the Fourier coefficient on \(z=e^{ix}\) before passing to the limit gives
\[
                 \mathbb E_x(\overline{\eta_l}T)
                         =C(0)^M r^l V_l .                          \tag{9}
\]
All lower coefficients vanished before multiplication by \(C^M\) by (6).
The factors \(C(0)^M,r^l\) stay bounded away from zero at this fixed \(s\).
Thus \(V_l\) is bounded and so is \(h_l\), since \(V_l=h_l/R+[z^l]P(h_{<l})\).
Integrality and the stabilized index patterns allow a further subsequence on which both coefficients are fixed.

To compare (9) with (5), take a continuous cutoff \(0\le\chi\le1\) on the sphere, equal to one on a neighborhood of zero containing all limiting \(G(s)\) for sufficiently large \(s\) and vanishing near infinity.
At fixed such \(s\), the contribution of \((1-\chi(G_x(s)))T\) tends to zero by boundedness of \(T\) and weak convergence.
The expression
\[
                U_x=\chi(G_x(s))\big(P(G_x(s))-Q(re^{ix})\big)
\]
is evaluated as zero at poles.
Its correlation with \(\eta_l\) and its squared norm pass to the limit by continuity after cutoff, using the recorded phases in \(Q\).
Thus \(\limsup\|U_x\|_2\ll e^{-\lambda s}\) by (7).
Removing \(C^M\) from \(C^M U_x\) in the correlation costs at most \(O(s^{-1/2}e^{-\lambda s})\) in the upper limit by (8) and Cauchy–Schwarz.
In the remaining limit \(\mathbb E(\overline{\eta_l}Q_\infty(s))=0\) by orthogonality at the original indices.
Replacing \(P(G(s))\) by \(g(s)\) costs \(O(e^{-(M+1)s})\).
Together (5), (8) and (9) yield
\[
                 |V_l-c_l|\ll |V_l|/s+s^{-1/2}+e^{-(M+1-\lambda)s}.
\]
The law and \(V_l\) are fixed independently of \(s\) after using one large value to obtain boundedness.
Sending \(s\to\infty\) proves \(c_l=V_l\), also for \(\lambda=1\).

<a id="compression"></a>
## The first exponent outside the multiples of the leading order

As in the [finite compression argument](Yin_C_G0345_v907.md#compression), multiply by \(g(s)\) on the limiting probability space and compress from the input phases to the output phases.
Each list is separately orthonormal, so (4) gives operator norm at most one.
The entries are \(c_l e^{-\rho_l s}\) at the corresponding differences \(l\) by (5).
For \(\rho_l<1\) both \(c_l\) and eventually \(V_l\) vanish.
Letting \(s\downarrow0\) in the fixed finite matrix proves (3) along the extraction.
Any subsequence on which the norm exceeds one by a fixed amount or a tested coefficient diverges in modulus would admit the same argument.
This proves the test.

Now take \(R<\varphi\).
By the first coefficient estimate and integrality, \(R\ge1\) and eventually \(v=\pm1\).
For each fixed \(N\) we show on the original sequence that eventually \(h\) through degree \(Nb\) is supported on multiples of \(b\) and has bounded coefficient length.
This holds for \(N=1\).
Suppose it holds for \(N\).
If infinitely often some \(h_j\ne0\) for \(Nb<j<(N+1)b\), take the first such \(j\) on that subsequence.
The prefix strictly below \(j\) has bounded length, so (3) applies to inputs \(0,j-b\) and outputs \(b,j\).
Since \(2b-j<b\) and all lower nonzero terms of \(h\) have indices divisible by \(b\), the matrix is
\[
             \begin{pmatrix} V_b&V_{2b-j}\\ V_j&V_b\end{pmatrix}
                 =\frac1R\begin{pmatrix}v&0\\h_j&v\end{pmatrix}.
\]
Its norm is \((\sqrt{4+|h_j|^2}+|h_j|)/(2R)\ge\varphi/R>1\), a contradiction even when \(j/b\to1\).
The prefix below \((N+1)b\) now has bounded length.
The single difference \((N+1)b\) bounds \(h_{(N+1)b}\) by the same test.
This completes the induction.

<a id="series"></a>
## From finite Toeplitz matrices to a disk map

Starting with any subsequence, extract diagonally so that each \(v^n h_{nb}\) is eventually a fixed integer \(f_n\).
Put \(f(t)=\sum_{n\ge1}f_nt^n\) formally, with \(f_1=1\), and write \(D(t)=\psi(f(t))=\sum_{n\ge1}d_nt^n\).
The induction gives (2) formally with \(f\) in place of \(F\).
For each fixed \(N\) use the same list \(0,b,\ldots,Nb\) for inputs and outputs in (3).
The matrix has entries \(v^{i-j}d_{i-j}\) eventually, with \(d_k=0\) for \(k\le0\).
Removing the diagonal signs gives
\[
                  \big\|(d_{i-j})_{0\le i,j\le N}\big\|\le1.        \tag{10}
\]

In particular \(\sum |d_n|^2\le1\) and \(D\) is analytic in the disk.
For any polynomial \(p\), (10) as \(N\to\infty\) bounds the square sum of the coefficients of \(Dp\) by that of \(p\).
For \(|u|<1\), take \(p(t)=\sum_{j=0}^k(\bar u t)^j\).
Cauchy–Schwarz at \(u\) gives
\[
                   |D(u)|p(u)\le\sqrt{p(u)/(1-|u|^2)}.
\]
Let \(k\to\infty\) to obtain \(|D(u)|\le1\), with strict inequality since \(D(0)=0\).
Hence \(F=\pi\circ D\) is meromorphic into \(X\) and its Taylor series at zero is \(f\).
This proves (1) and (2) with the stated subsequence quantifiers.

Conversely, the lift fixing zero of any map (1) satisfies (10) for its Taylor coefficients.
Indeed on each circle of radius \(r<1\) multiplication by the lift contracts the mean square of a polynomial.
Keep the first \(N+1\) output coefficients with their radial weights and let \(r\uparrow1\).
Thus absence of a map (1) is equivalent to failure at some finite \(N\) to find integers \(f_2,\ldots,f_N\) satisfying (10) with \(f_1=1\).
For the nontrivial direction, if prefixes exist for every \(N\), then each prefix admits only finitely many next integers because \(|d_n|\le1\) and \(d_n-f_n/R\) depends only on earlier coefficients.
A diagonal extraction produces all of (10), and the preceding construction gives (1).

<a id="uniqueness"></a>
## A uniqueness range including its endpoint

Suppose \(F_+,F_-\) are distinct maps (1) with first Taylor difference in degree \(m+1\), \(m\ge1\).
Their lifts fixing zero have the form \(g_\pm(z)=z u_\pm(z)\), where the \(u_\pm\) are analytic contractions by Schwarz and \(u_\pm(0)=a=1/R\).
Their first difference is in degree \(m\) of the \(u_\pm\), with
\[
          1\le |[z^{m+1}](F_+-F_-)|=R\,|[z^m](u_+-u_-)|
                        \le2R(1-a^2)=2(R-1/R).                     \tag{11}
\]
Indeed for such a contraction \(u\) write \([z^m]u=\omega c\) with \(c\ge0\), \(|\omega|=1\).
The sum of squared coefficients of \((1+a\omega z^m)u\) is at most \(1+a^2\) by the same circle argument.
Degrees zero and \(m\) alone contribute \(a^2+(c+a^2)^2\).
Thus \(c\le1-a^2\), with equality only if \(u=(a+\omega z^m)/(1+a\omega z^m)\).
When \(X=-X\), comparing \(F(z)\) and \(-F(-z)\) would give a first difference of modulus at least two unless \(F\) is odd.
This is impossible for \(R<\varphi\) by (11).

If \(R<(1+\sqrt{17})/4\), (11) already gives a contradiction.
At equality in the radius, \(R-1/R=1/2\), so every inequality in (11) is an equality.
Interchanging the two maps if needed, their first difference is \(+1\).
The extremal coefficients must point in opposite real directions, hence
\[
                      g_\pm(z)=z\frac{a\pm z^m}{1\pm a z^m}.
\]
The germ \(H=F_+^{-1}\circ F_-=g_+^{-1}\circ g_-\) has integer coefficients because formal inversion of a series with linear coefficient one determines each new coefficient by subtraction of integers.
Both \(g_\pm\) commute with multiplication by \(m\)-th roots of unity, so \(H(z)=z h_*(z^m)\) with \(h_*(0)=1\) and integral coefficients.
Write \(x=z^m\) and \(h_*=1+p_1 x+p_2 x^2+p_3 x^3+\cdots\).
Since \(1/a-a=1/2\), the identity \(g_+(H(z))=g_-(z)\) divided by \(az\) reads
\[
 h_*+\tfrac12 x h_*^{m+1}-\tfrac a2 x^2 h_*^{2m+1}
     +\tfrac{a^2}2 x^3 h_*^{3m+1}
 =1-\tfrac12x-\tfrac a2x^2-\tfrac{a^2}2x^3+O(x^4).
\]
Thus \(p_1=-1\), and the cubic coefficient gives
\[
 p_3=-\tfrac12\left((m+1)p_2+\binom{m+1}{2}\right)
                 -\tfrac{2m+1}{2}a-a^2
   =-\tfrac12\left((m+1)p_2+\binom{m+1}{2}\right)-1-ma,
\]
since \(a^2=1-a/2\).
This contradicts integrality because \(a=(\sqrt{17}-1)/4\) is irrational.
Uniqueness therefore holds at the endpoint too.
Whenever (1) has a unique solution, any infinite sequence of failures of (2) at a fixed \(N\) contradicts the further subsequence result.

<a id="example"></a>
## Why the subsequence can be necessary

There exist finite puncture sets with \(R<\varphi\) for which the two pencils
\[
                  (A,B)=(1,z),\qquad (A,B)=(1-z,z)
\]
both have \(\mu=0\).
Take the punctures in the compact spherical set
\[
       K=\{w\in\mathbb C:|w|\ge1,\ \Re w\le-1/2\}\cup\{\infty\}.
\]
For \(w\in K\) the parameter \(y=1/w\) satisfies \(|y|\le1\) and \(|1+y|\le1\), so both \(1-yz\) and \(1-(1+y)z\) have measure zero.
The two ratios \(z\) and \(z/(1-z)\) are distinct maps (1) into the complement of any such puncture set.

To obtain the required radius, let nested finite subsets of \(K\) of size at least three have dense union in \(K\).
The maximal derivatives for their complements decrease to that for
\(\Omega=\widehat{\mathbb C}\setminus K=\mathbb D\cup\{\Re w>-1/2\}\).
Indeed they are at least the maximum for \(\Omega\), which is at least one.
The normalized coverings omit a fixed triple, so Montel gives a subsequential spherical limit, finite at zero with derivative equal to the limiting maximum.
This limit is nonconstant and omits \(K\) by Hurwitz for moving punctures approaching each point of \(K\).

Put \(p=e^{2\pi i/3}\).
The transformation \(L(w)=(w-p)/(w-\bar p)\) sends \(\Omega\) onto the sector \(-4\pi/3<\arg L<0\).
The two vertical boundary rays map to the positive ray and the circular boundary arc through \(-1\) maps to the ray of argument \(2\pi/3\).
The point \(L(0)=e^{-2\pi i/3}\) lies on the bisector and \(|L'(0)|=\sqrt3\).
Rotating the bisector to the positive ray and taking the power \(3/4\) maps this sector to the right half-plane, taking \(L(0)\) to one.
The Cayley map from there to the disk taking one to zero has derivative of modulus \(1/2\) at one.
By Schwarz and the inverse map, the maximal derivative for \(\Omega\) is \(8/(3\sqrt3)<\varphi\).
Thus a finite subset already gives \(R<\varphi\).
Alternating the two inputs for this fixed set makes (2) fail on the full sequence at \(N=2\) for any single \(F\).
The example does not determine the optimal threshold for uniqueness.

<a id="sources"></a>
## Scope of the analytic inputs

The radial estimates, the moving punctures and the normalized covering use [C965 v5](Yin_C_G0965_v5.md#statement) and the [source checks in R2578](../audits/reviews/Yin_R_G2578_v1.md#source-scope-and-limits), including Schwarz, Montel and Hurwitz for the example.
The transfer adapts the method of [C345 v907](Yin_C_G0345_v907.md#statement) without its restriction to roots of unity or an interior ratio of two orders.
For weak compactness on a compact metric space, Morera's theorem and finite orthogonal projection I use the [source checks in R1508](../audits/reviews/Yin_R_G1508_v1.md#source-completeness-and-review-limits).
Those reviews concern the cited inputs and methods.
The induction, integral series, uniqueness and example here require their own assessment.
The argument supplies a necessary test for the pencil and leaves its application to particular families and the general Lehmer problem open.

## Assessment history

### Decision integral

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:47 |
| status | proved |
| reason | I accept the transfer in the original exponents and the restrictions on possible integral series, including uniqueness at the stated endpoint. The alternating example shows why the general statement needs subsequences. The scalar contraction criterion and Wiener estimate in the proof have the attributions given in the review. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Origin](#origin) | Quadratic motivation and relationship to the leading coefficient and phase arguments. |
| statement | [Integral germ](#statement) | Finite contraction tests, agreement at multiples, oddness, uniqueness up to the stated endpoint, the nonunique examples and the local gap criterion. |
| argument | [Tests](#tests) | Full finite scope of (3), substitutions, stabilization and low rates. |
| argument | [Laws](#laws) | Compactness, tail probabilities, lift, shifts, phase identities and (4)–(5). |
| argument | [Recovery](#recovery) | (6)–(9), coincident rates, cutoff at poles, norm errors and successive limits. |
| argument | [Compression](#compression) | Proof of (3), first intervening exponent and induction at each fixed order. |
| argument | [Series](#series) | Sign normalization, (10), both directions of the disk criterion and finite obstruction. |
| argument | [Uniqueness](#uniqueness) | (11), oddness, endpoint inversion and full-sequence implication. |
| argument | [Example](#example) | Zero measures, finite puncture approximation, sector radius and failure at second order. |
| support | [Sources](#sources) | Analytic references, method comparison and scope of the necessary condition. |
| support | [Quadratics](Yin_C_G0965_v2.md#statement) | Forms (3)–(4) for motivation only. |
| dependency | [Pencil](Yin_C_G0965_v5.md#statement) | Parameter hypotheses, extremal derivative and leading coefficient estimate. |
| dependency | [Cost](Yin_C_G0965_v5.md#cost) | Cancellation, powers, radial bound (2) and normalized denominator. |
| dependency | [Charts](Yin_C_G0965_v5.md#limit) | Both deletions, moving omissions and dyadic lower bound for the denominator. |
| dependency | [Delay](Yin_C_G0345_v905.md#decay) | (6) for the lift and the analytic difference at delays one and \(\lambda\). |
| support | [Earlier test](Yin_C_G0345_v907.md#statement) | Roots of unity and interior order ratio as limits of the comparison. |
| dependency | [Earlier laws](Yin_C_G0345_v907.md#laws) | Joint compactness, stationary phases and original indices. |
| dependency | [Earlier lift](Yin_C_G0345_v907.md#lift) | Measurability, translation and averaged coefficients. |
| dependency | [Earlier recovery](Yin_C_G0345_v907.md#recovery) | Prefix subtraction, exact extraction and cutoff comparison. |
| dependency | [Earlier compression](Yin_C_G0345_v907.md#compression) | Matrix of multiplication on the two lists of phases. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm and probability mean. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen with zeros on the circle. |
| dependency | [Wal18](../audits/literature/Wal18/Yin_U001.md#wal18-u001) | Weak sequential compactness on compact metric spaces. |
| dependency | [Pencil sources](../audits/reviews/Yin_R_G2578_v1.md#source-scope-and-limits) | Classical inputs for the pencil and the moving omissions in the example. |
| dependency | [Transfer sources](../audits/reviews/Yin_R_G1508_v1.md#source-completeness-and-review-limits) | Weak compactness, Morera and finite orthogonal projection. |
| review | [R2582](../audits/reviews/Yin_R_G2582_v1.md#finding) | Isolated independent review of the entire proof, complex analytic inputs, example and attribution of (10) and (11). |

## Current assessment

[Selected decision](#decision-integral)
