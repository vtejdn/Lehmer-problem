---
author: Yin
---

# The cost of placing localized packets at small Mahler measure

A placement argument can certify a positive collision entropy deficit by allowing many spacings between copies of an orbit with a short interval of integer forcing.
We bound how large a deficit this calculation can certify as the total logarithmic Mahler measure \(\mu\) tends to zero.
For Salem numbers the localized action of every packet admissible in the placement argument costs at least a constant times \(\mu^{-1}\log(1/\mu)\log\log(1/\mu)\) when \(\mu\) is sufficiently small.
The proof allows several expanding roots and gives the dependence on their number.
The actual collision probability includes other orbits.

<a id="origin"></a>
## Question and provenance

This is a project deduction for Sheng Yin under [the individual Lehmer Task](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) and its [joint contract](../tasks/Yin_T_G0002_v1.md#contract).
On 2026-12-16 UTC the research delegate for Yin developed the first forcing estimate and the Salem obstruction in response to the coordinating researcher's question about the size of an arithmetic entropy deficit.
The delegate then developed the quantitative argument below with a weighted norm on the past, a common shift and several orders of differences.
Following the [independent objection in R2009](../audits/reviews/Yin_R_G2009_v1.md#finding), the coordinating researcher replaces [the level argument in v3](Yin_C_G0798_v3.md#intervals).
The weighted past need not increase at every step.
Here each interval ends immediately before a first crossing and is shortened from the left if necessary.
The exact discounted sum then controls the contribution inside the shortened interval.
The estimates in the other parts of v3 are retained, with the time bound in (22) taken directly from the new choice of interval.
[Version 2, ST2–ST4](Yin_C_G0798_v2.md#multiple-neutral-packet-definition) gives a sufficient criterion at each fixed Salem input.
Here the question is how much that criterion can yield uniformly as the input varies.
The fixed-input argument and its hypotheses remain unchanged.

<a id="statement"></a>
## Bounds for the action

Let \(P(z)=\sum_{j=0}^d p_j z^j\) be the monic minimal polynomial of an algebraic unit of positive [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure).
Write
\[
 \mathcal B=\{\beta\in\mathbb C:P(\beta)=0,\ |\beta|>1\},\qquad
 m=|\mathcal B|,\qquad \mu=\sum_{\beta\in\mathcal B}\log|\beta|>0 .
\]
All logarithms are natural unless a base is displayed.
The roots are distinct, and a nonreal conjugate pair in \(\mathcal B\) contributes two to \(m\).
There is no bound on the number of roots on the unit circle.

Let \((SY)_i=Y_{i+1}\) and take a real bilateral sequence \(Y\) such that, for some integer \(\ell\ge1\),
\[
 Y_i\longrightarrow0\quad(i\to-\infty),\qquad
 0\ne\kappa=P(S)Y\in\mathbb Z^{\mathbb Z},\qquad
 \operatorname{supp}\kappa\subset[0,\ell-1].
 \tag{1}
\]
Intervals of indices are intersected with \(\mathbb Z\).
Put \(j_*=d+\min\operatorname{supp}\kappa\).
For a real bilateral sequence \(H\) with \(|H_i|<1/2\), use
\[
 V(x)=-\log\cos^2(\pi x)\quad (|x|<1/2),\qquad
 E=\sum_i V(H_i),\qquad w=\sup_i|Y_i-H_i|.
\]
We allow infinite action.

**First forcing.**
If \(|Y_{j_*}|\le1/2\), then
\[
                 \sum_{i<j_*}Y_i^2\ge\frac1{4(e^{2\mu}-1)}.          \tag{2}
\]
Suppose in addition that \(Y_i=H_i\) for \(i<\ell\), \(|H_i|\le1/2-2\eta\) for all \(i\), \(0<\eta<1/4\), and \(w\le u<\eta\).
For any integer \(N\ge d\) the cost used in [v2, MP4](Yin_C_G0798_v2.md#mp4-many-genuine-placements-with-bounded-combined-neutral-waves) satisfies
\[
 C_N=E+u\sum_i|V'(H_i)|+2\pi^2\csc^2(\pi\eta)Nu^2
       \ \ge\ \frac{\pi^2}{4(e^{2\mu}-1)}.                           \tag{3}
\]
Here and below a zero perturbation incurs zero correction.

**Dependence on the expanding roots.**
For \(0<\mu<1\) set
\[
              X=\frac{\log(1/\mu)}{m+1},\qquad Q=\lfloor e^X\rfloor .
\]
There are absolute \(c>0\) and \(X_0>1\) such that for every input (1) with \(X\ge X_0\),
\[
 w\le1/8,\quad \sqrt m\,w\le Q^{1/32}
       \quad\Longrightarrow\quad
 \boxed{\quad \sum_i H_i^2\ \ge\ c\,\frac{X\log X}{\mu}.\quad}        \tag{4}
\]
In particular \(E\ge\pi^2\sum_i H_i^2\).
Only the uniform error \(w\) enters (4).
Under the additional hypotheses of (3) the same lower bound \(cX\log X/\mu\) holds for \(C_N\) for all \(X\ge X_0\), after adjustment of the absolute constants, without either smallness condition on \(w\) in (4).
The last extension uses a degree bound only when the error itself is large.

<a id="salem"></a>
### Consequences for Salem numbers

For **every** sequence of Salem numbers \(\beta\in(1,2)\) with \(\mu=\log\beta\to0^+\), choose at each term **any** [v2 packet](Yin_C_G0798_v2.md#multiple-neutral-packet-definition) for the corresponding minimal polynomial.
Write \(d=2s+2\), \(\Delta=2\|\gamma\|_2\) as in that definition and assume \(\sqrt{s}\Delta\le1/8\) eventually.
There are absolute \(c_1,\mu_0>0\) such that at every term satisfying this wave bound and \(0<\mu<\mu_0\) we have
\[
   E\ \ge\ c_1\,\frac{\log(1/\mu)\log\log(1/\mu)}{\mu}.              \tag{5}
\]
In particular \(\mu E/\log(1/\mu)\to\infty\) along every such sequence.
The degree, core length, margin, tail constant, forcing and neutral coefficients may all vary.
Every packet used with an admissible spacing in v2, ST2 satisfies the wave bound in (5).
No existence of a shrinking sequence is presumed.

More generally, (4) gives the same divergence whenever \(m\) stays bounded, \(\mu\to0^+\) and \(w\le1/8\).
For growing \(m=o(\log(1/\mu))\) it gives \(\mu E\to\infty\) under the two error bounds in (4), and (3) with its extension gives \(\mu C_N\to\infty\) under the hypotheses of (3).
The [placement estimate below](#placement) converts these action bounds into upper bounds on the **certified gain**.

<a id="proof"></a>
## The expanding solution and the first integer forcing

Let \(Z\) solve \(P(S)Z=0\) on the whole line and agree with \(Y\) on \([j_*-d,j_*-1]\).
The leading coefficient is one and \(p_0=\pm1\), so these data determine the solution in both directions.
By (1) we have \(Z_i=Y_i\) for every \(i<j_*\).
The difference \(Y_{j_*}-Z_{j_*}=\kappa_{j_*-d}\) is a nonzero integer.
Forward induction using all the coefficients of \(P\) gives
\[
                  Y_i-Z_i\in\mathbb Z\qquad(i\in\mathbb Z).            \tag{6}
\]
This is where the arithmetic of the original polynomial enters.
The recurrence uses the full coefficient row \((p_0,\ldots,p_{d-1})\).
At even reciprocal degree \(d\) the map sending \(P\) to this row is injective on the [reciprocal perturbations in C910 v16](Yin_C_G0910_v16.md#observations), hence has rank \(d/2\) there.

The Vandermonde matrix on the \(d\) distinct roots expresses the solution as a sum of their exponential modes.
Applying its inverse to \((Z_i,\ldots,Z_{i+d-1})\) shows that each coefficient times its root to the power \(i\) tends to zero as \(i\to-\infty\).
Hence
\[
                       Z_i=\sum_{\beta\in\mathcal B}a_\beta\beta^i .
 \tag{7}
\]
This solution is nonzero under either hypothesis of interest.
In (2) we have \(|Z_{j_*}|\ge1/2\).
In (4) we have \(|Y_{j_*}|\le1/2+w<1\), so the nonzero integer difference again precludes \(Z_{j_*}=0\).

For any sum \(F\) of the modes in (7) and any \(a\ge0\), form the vector
\[
      U_i(F)=(e^{-an}F_{i-n})_{n\ge0}\in\ell^2(\mathbb N_0).
\]
Its ambient space here is the \(m\)-dimensional complex span of the sequences \(((e^{-a}/\beta)^n)_{n\ge0}\) for \(\beta\in\mathcal B\).
The left shift \(T\) on this space satisfies
\[
 \|Tx\|^2=\|x\|^2-|x_0|^2,\qquad
 |\det T|=e^{-\mu-ma},\qquad U_{i-1}(F)=e^a T U_i(F).                 \tag{8}
\]
Indeed the displayed sequences are independent eigenvectors.
The first identity gives at most one singular value different from one, and the determinant fixes that value.
Thus with \(p=1-e^{-2(\mu+ma)}\),
\[
             |F_i|\le\sqrt p\,\|U_i(F)\|.                             \tag{9}
\]
This adapts the one-dimensional defect calculation of [C345 v570](Yin_C_G0345_v570.md#matrix) to a weighted past.
At \(a=0\) apply (9) to \(Z\) at \(j_*\) and subtract \(|Z_{j_*}|^2\) from \(\|U_{j_*}(Z)\|^2\).
The lower bound \(|Z_{j_*}|\ge1/2\) proves (2).

On \((-1/2,1/2)\) one has \(V(0)=V'(0)=0\) and \(V''(x)=2\pi^2\sec^2(\pi x)\), giving \(V(x)\ge\pi^2 x^2\).
For (3) the assumptions imply \(|Y_i|\le1/2-\eta\).
Only the indices \(\ell\le i<j_*\) can require a correction in the sum of \(V(Y_i)\) over \(i<j_*\).
There are at most \(d\) of them since \(j_*\le d+\ell-1\).
Taylor's formula at \(H_i\) bounds each such term by
\(V(H_i)+u|V'(H_i)|+\pi^2\csc^2(\pi\eta)u^2\).
Consequently \(C_N\ge\sum_{i<j_*}V(Y_i)\), and (2) gives (3).

<a id="intervals"></a>
## A common shift and disjoint intervals of time

We prove (4).
All estimates from here to the [summation](#summation) hold for sufficiently large \(Q\), with absolute thresholds.
All limits in that argument are uniform as \(Q\to\infty\), including over the orders \(k\) specified below.

Take \(a=\mu/m\) in (8), so \(p=1-e^{-4\mu}\) and \(2\mu\le p\le4\mu\) for small \(\mu\).
We seek a short shift whose difference is small on the entire space in (8), even if some expanding roots are very close together.
The unitary \(U=T(T^*T)^{-1/2}\) satisfies
\[
                  \|T-U\|=1-e^{-2\mu}\le2\mu .
\]
This follows by diagonalizing the positive factor of \(T\) and using (8).
Write the \(m\) eigenvalues of \(U\) as \(\exp(2\pi i\theta_\nu)\).
Place the vectors \(j(\theta_\nu)_{\nu=1}^m\bmod1\), \(0\le j\le Q^m\), into the \(Q^m\) half-open cubes of side \(1/Q\) in the unit cube.
The difference \(q\) of two indices in the same cube, taken positive, satisfies
\[
       1\le q\le Q^m,\qquad
       \|\mathrm{Id}-U^q\|\le2\pi/Q,\qquad \mu q\le 1/Q .
\]
The middle bound uses unitary diagonalization and the last uses \(Q^{m+1}\le1/\mu\).
This is the integer-parameter argument for [Dirichlet's simultaneous approximation theorem, EPF26, PDF p. 8](../audits/literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution).

Set \(R=e^{a q}T^q\), \(D=\mathrm{Id}-R\).
Telescoping \(T^q-U^q\) gives
\[
 \|D\|\le e^{a q}-1+2\mu q+2\pi/Q\le 12/Q=:\rho.                  \tag{10}
\]
On sequences let \((\nabla F)_i=F_i-F_{i-q}\).
By (8), \(U_i(\nabla F)=D U_i(F)\).
For \(k\ge0\) put
\[
 F^{(k)}=\nabla^k Z,\qquad
 A_k(i)=\sqrt p\,\|U_i(F^{(k)})\|.
\]
Every \(F^{(k)}\) is nonzero since each mode is multiplied by \((1-\beta^{-q})^k\).
The past vectors are therefore nonzero at every time.
Equations (8)–(10) give
\[
 \begin{split}
 |F^{(k)}_i|&\le A_k(i),\qquad A_{k+1}(i)\le\rho A_k(i),\\
 e^{-a}&\le A_k(i)/A_k(i-1)\le e^{2\mu-a}\le e^{3\mu},\\
 A_k(i)^2&=e^{-2a}A_k(i-1)^2+p|F^{(k)}_i|^2 .
 \end{split}                                                         \tag{11}
\]
In the second line we used the singular values in \([e^{-2\mu},1]\) from (8) and \(U_{i-1}=e^a T U_i\).
In particular no monotonicity of \(A_k\) is asserted.
It tends to zero as \(i\to-\infty\) and to infinity as \(i\to+\infty\).
Indeed the vectors \(((e^{-a}/\beta)^n)_{n\ge0}\) are linearly independent and the coordinates of the past in that basis have moduli \( |a_\beta|\,|1-\beta^{-q}|^k|\beta|^i\), with at least one nonzero coefficient.

Take the orders and levels
\[
 1\le k\le K=\left\lfloor\frac{\log\log Q}{2\log 2}\right\rfloor,
 \qquad v=4^b Q^{-1/4}\le Q^{-1/8},\qquad b\in\mathbb Z_{\ge0}.
 \tag{12}
\]
Fix a pair \(k,v\), write \(f=F^{(k)}\), and let \(t+1\) be the first integer time with \(A_k(t+1)\ge7v/4\).
The upper ratio bound in (11) gives
\[
                        7v/4>A_k(t)\ge(7v/4)e^{-3\mu}>5v/4
\]
for sufficiently small \(\mu\).
Let \(s_0\) be the last integer before \(t\) with \(A_k(s_0)<5v/4\).
Both times exist by the two limits.
Put
\[
 \begin{split}
   L&=\lfloor(\log 2)/a\rfloor,\quad s=\max(s_0,t-L),\quad
               I=I_{k,v}=[s+1,t]\cap\mathbb Z,\\
   B&=B_{k,v}=[s+1-q\lfloor Q^{1/2}\rfloor,t]\cap\mathbb Z .
 \end{split}
\]
Here \(L\ge1\) eventually.
On \(I\) one has \(5v/4\le A_k(i)<7v/4\).
On \(B\) one has \(v\le A_k(i)<2v\).
Indeed all its times precede the first crossing of \(7v/4\), and the ratio upper bound backwards from \(s+1\) gives the lower estimate on the added part, since
\[
                (5v/4)\exp(-3\mu q Q^{1/2})\ge v
\]
for large \(Q\) by \(\mu q\le 1/Q\).
All intervals \(B_{k,v}\) are pairwise disjoint.
For fixed order this follows from the factor four between levels.
For larger orders at any time in \(B_{k,v}\) we have \(A_{k'}(i)\le2\rho Q^{-1/8}<Q^{-1/4}\) when \(k'>k\).

The length and the mass satisfy
\[
 |B|\le L+q\lfloor Q^{1/2}\rfloor\le\frac{2m}{\mu},
 \qquad
 \sum_{i\in I}|f_i|^2\ge\frac{v^2}{4\mu}.                            \tag{13}
\]
The length bound follows from \(a=\mu/m\) and \(\mu q\le1/Q\).
For the mass, iterate the last identity of (11) to obtain
\[
   p\sum_{i=s+1}^t |f_i|^2
       \ge p\sum_{i=s+1}^t e^{-2a(t-i)}|f_i|^2
       = A_k(t)^2-e^{-2a(t-s)}A_k(s)^2 .
\]
When \(s=s_0\), the subtracted term is at most \((5v/4)^2\).
When \(s=t-L>s_0\), it is at most \((7v/4)^2 e^{2a}/4\), since \(aL\ge\log2-a\).
In both cases the difference is at least \(v^2\) for sufficiently small \(\mu\), by the lower bound on \(A_k(t)\) and \(a\le\mu\).
Now \(p\le4\mu\) proves (13).
By construction, for \(i\in I\) and integers \(0\le j\le Q^{1/2}\),
\[
                             i-jq\in B.                              \tag{14}
\]

We will show that \(\sum_{i\in B}H_i^2\ge c_2/\mu\) with an absolute \(c_2>0\) for **each** pair.
The proof separates indices where \(f_i\) is large enough to give oscillation along a short progression from indices where a longer difference can be taken without crossing a half-integer.

<a id="oscillation"></a>
## Cancellation along the short progressions

Put \(J=\lfloor Q^{1/(2k)}\rfloor\) and write \(\mathrm e(t)=\exp(2\pi i t)\).
We first establish the uniform estimate
\[
 \left|\frac1J\sum_{j=0}^{J-1}\mathrm e(P_0(j))\right|=o(1)
 \quad\text{for}\quad
 P_0(t)=\frac{\lambda}{k!}t^k+\sum_{l=0}^{k-1}c_l t^l,
 \quad Q^{-3/8}\le|\lambda|\le2Q^{-1/8}.                            \tag{15}
\]
The lower coefficients are arbitrary real numbers.
We give details of the dependence on \(k\) because the number of orders in (12) grows.

Use the shifted-average argument of [C927 v4](Yin_C_G0927_v4.md#differences), following [Tao, Tao08b, Lemma 1, (3) and its proof](https://terrytao.wordpress.com/2008/06/14/the-van-der-corputs-trick-and-equidistribution-on-nilmanifolds/).
Choose
\[
 W=\lceil|\lambda|^{-1/k}\rceil,\qquad
 D_0=\lfloor Q^{1/(64k^2)}\rfloor .
\]
For a sequence \(z_j\) of modulus one on the integers, replacing its mean over \(0\le j<J\) by the mean also averaged over translations \(uW\), \(0\le u<D_0\), changes it by at most \(2D_0W/J\).
The squared moduli therefore differ by at most \(4D_0W/J\).
Cauchy–Schwarz in \(j\) and expansion of the translation average bound the original squared modulus by
\[
 \frac1{D_0}+\frac{4D_0W}{J}+
 \max_{0\le u<u'<D_0}
 \left|\frac1J\sum_{j=0}^{J-1} z_{j+u'W}\overline{z_{j+uW}}\right|.    \tag{16}
\]
The diagonal contributes \(1/D_0\) and the off-diagonal weights sum to less than one.

Starting from \(z_j=\mathrm e(P_0(j))\), iterate (16) \(k-1\) times.
A difference at shifts \(uW,u'W\) reduces the degree by one and multiplies the coefficient in the factorial normalization by \((u'-u)W\).
At degree one the absolute slope \(b_1\) consequently satisfies
\[
 Q^{-3/(8k)}\le|\lambda|^{1/k}\le b_1
 \le (2D_0)^{k-1}|\lambda|^{1/k}<1/2 .
\]
For the last inequality the logarithm of the upper bound is at most
\(k\log2+(\log 2)/k-(7/64)(\log Q)/k\), tending uniformly to \(-\infty\) by (12).
These bounds include \(k=1\) with no differencing.
The geometric sum has mean of modulus at most \(1/(2J b_1)\le Q^{-1/(8k)}\).
Also \(D_0W/J\le4Q^{-7/(64k)}\).
Thus the final mean and the sum of the first two terms of (16) are each bounded by \(\epsilon=20Q^{-1/(64k^2)}<1\) for large \(Q\).
Iterating the square-root bound in (16) gives at most \(2\epsilon^{1/2^{k-1}}\) for the initial modulus, since \(\sqrt{\epsilon+2\epsilon^t}\le2\epsilon^{t/2}\) for \(0<t\le1\).
This tends uniformly to zero because \(2^k\le\sqrt{\log Q}\) and \(k^2=O((\log\log Q)^2)\).
This proves (15).

For \(i\in I\) with \(|f_i|\ge v Q^{-1/8}\) use the polynomial
\[
            L_i(t)=\sum_{l=0}^k(-1)^l\binom{t}{l}F^{(l)}_i .
\]
Its leading coefficient multiplied by \(k!\) is \((-1)^k f_i\), of modulus between \(Q^{-3/8}\) and \(2Q^{-1/8}\).
The binomial expansion of \(R^j=(\mathrm{Id}-D)^j\) gives
\[
 |Z_{i-jq}-L_i(j)|
 \le 2v\sum_{l=k+1}^{j}\binom jl\rho^{l-k}
 \le 2v\rho J^{k+1}e^{J\rho}=o(1)
 \qquad(0\le j<J).                                                    \tag{17}
\]
Indeed \(|F^{(l)}_i|\le\rho^{l-k}A_k(i)\) by (11), and \(J^{k+1}\le Q\).
An empty sum is zero.
By (6), (15), (17) and the Lipschitz bound \(2\pi\) for \(\mathrm e\), the mean of \(\mathrm e(Y_{i-jq})\) tends uniformly to zero.
Since \(\sin^2(\pi x)=(1-\Re\mathrm e(x))/2\) has Lipschitz constant \(\pi\), the hypothesis \(w\le1/8\) yields
\[
 \frac{\pi^2}{J}\sum_{j=0}^{J-1} H_{i-jq}^2
 \ \ge\ \frac1J\sum_{j=0}^{J-1}\sin^2(\pi H_{i-jq})
 \ \ge\ \frac12-\frac{\pi}{8}-o(1)\ \ge\ \frac1{16}.                \tag{18}
\]

Let \(I_+=\{i\in I:|f_i|\ge v Q^{-1/8}\}\).
If \(\sum_{i\in I_+}|f_i|^2\ge v^2/(8\mu)\), then \(|I_+|\ge1/(32\mu)\) because \(|f_i|\le2v\).
All indices in (18) lie in \(B\) by (14).
A given index occurs at most \(J\) times when summing over \(i\in I_+\), once for each possible \(j\).
Consequently
\[
                  \sum_{i\in B}H_i^2\ge \frac1{512\pi^2\mu}.          \tag{19}
\]

<a id="small"></a>
## When small differences carry most of the squared norm

It remains to consider \(I_-=I\setminus I_+\) with
\[
                        \sum_{i\in I_-}|f_i|^2\ge v^2/(8\mu),
\]
which covers the other case by (13).
Increase the stride by the factor
\[
      h=\left\lfloor (Q^{1/16}/v)^{1/k}\right\rfloor,\qquad
      g=(1-S^{-hq})^k Z .
\]
Then \(h\le Q^{5/(16k)}\), \(kh\le Q^{1/2}\) and
\[
                  \tfrac12 Q^{1/16}\le h^k v\le Q^{1/16}.            \tag{20}
\]
Indeed the number being rounded down is at least \(Q^{3/(16k)}\), so raising the relative rounding factor to the \(k\)-th power costs at most a factor two for large \(Q\), uniformly by (12).

Write \(M_h=h^{-1}\sum_{l=0}^{h-1}R^l\).
On past vectors the exact factorization \(\mathrm{Id}-R^h=h M_h D\) gives
\[
        U_i(g-h^k f)=h^k(M_h^k-\mathrm{Id})U_i(f).
\]
Since \(\|R-\mathrm{Id}\|\le\rho\),
\[
 \|M_h-\mathrm{Id}\|\le e^{h\rho}-1,\qquad
 \|M_h^k-\mathrm{Id}\|\le e^{kh\rho}-1=:\epsilon_h .
\]
The bounds follow by expanding powers around the identity and using the triangle inequality.
In particular \(\epsilon_h=O(kh/Q)\) and \(Q^{1/16}\epsilon_h=o(1)\).
Equation (9) gives
\[
          |g_i-h^k f_i|\le2v h^k\epsilon_h \qquad(i\in I).
\]
For \(i\in I_-\) it follows that
\[
                |g_i|\le Q^{-1/16}+2Q^{1/16}\epsilon_h<1/2.          \tag{21}
\]

We also need the error in the \(\ell^2\) norm, since the number of small terms may grow with \(m\).
Let \(t=\max I\).
By the choice of \(I\), \(e^{a(t-i)}\le e^{aL}\le2\) for \(i\in I\).
Thus the weights in \(U_t\) on this interval are at least \(1/2\), giving
\[
 \begin{split}
 \|g-h^k f\|_{\ell^2(I)}
  &\le2\|U_t(g-h^k f)\|
   \le4h^k v\epsilon_h/\sqrt p
   =o(h^k v/\sqrt\mu),\\
 \|g\|_{\ell^2(I_-)}
  &\ge h^k v/\sqrt{8\mu}-o(h^k v/\sqrt\mu)
   \ge Q^{1/16}/(8\sqrt\mu).
 \end{split}                                                         \tag{22}
\]
Here the lower bound uses (20) and the mass on \(I_-\).

The coefficients in \((1-S^{-hq})^k\) are integers, so by (6) and (21) the distance of \(((1-S^{-hq})^kY)_i\) to the nearest integer equals \(|g_i|\) on \(I_-\).
All the translated indices lie in \(B\) by (14) and \(kh\le Q^{1/2}\).
The triangle inequality in \(\ell^2(I_-)\) and the sum \(2^k\) of the absolute binomial coefficients now give
\[
 \frac{Q^{1/16}}{8\sqrt\mu}
   \le 2^k\|Y\|_{\ell^2(B)}
   \le 2^k\left(\|H\|_{\ell^2(B)}+w\sqrt{2m/\mu}\right).               \tag{23}
\]
We used (13) in the last step.
As \(2^k\le\sqrt{\log Q}\) and \(\sqrt m\,w\le Q^{1/32}\), (23) implies \(\|H\|_{\ell^2(B)}\ge1/\sqrt\mu\) for large \(Q\).
In particular (19) holds in this case too.

<a id="summation"></a>
## Summation and the cost of the wave

There are at least \((\log Q)/(8\log4)\) levels in (12), and at least \((\log\log Q)/(4\log2)\) orders for large \(Q\).
Summing (19) over the disjoint intervals gives (4), since \(\log Q\sim X\).
This reasoning uses neither a lower bound on a single radial exponent nor any separation of arguments.

To extend the estimate to \(C_N\) under the hypotheses of (3), the only remaining case is \(w>1/8\) or \(\sqrt m\,w>Q^{1/32}\).
Then \(w^2\ge 1/(64m)\) and \(C_N\ge d w^2\ge d/(64m)\).
For this case use [Voutier, Vou96, Corollary 2, author edition p. 4](../audits/literature/Vou96/Yin_U001.md#height) at the statement scope recorded there.
A root of \(P\) is nonzero, of degree \(d\ge2\) and nontorsion by \(\mu>0\), so
\[
              \mu>2/(\log(3d))^3,\qquad
              d>\tfrac13\exp((2/\mu)^{1/3}).
\]
For \(X>1\) both \(m\) and \(X\) are at most \(\log(1/\mu)\).
It follows that \(d/(64m)\) exceeds \(X\log X/\mu\) for sufficiently small \(\mu\), which is assured by a sufficiently large absolute \(X_0\).
This completes the extension.
Voutier's bound is unnecessary for (2)–(5) with their displayed hypotheses.

For (5), \(m=1\) and in the notation of v2
\[
    Y_i-H_i=\mathbf1_{\{i\ge\ell\}}\,2\Re\sum_{\nu=1}^s
                      \gamma_\nu\zeta_\nu^{\,i-\ell}.
\]
Cauchy–Schwarz gives \(w\le\sqrt s\,\Delta\).
Condition (1) holds by the forcing condition and the left tail in v2.
In ST2, \(16s^{3/2}\Delta\le u_N<\eta<1/4\), so \(\sqrt s\,\Delta<1/(64s)\).
For all the packets in (5), (4) therefore applies as soon as \(\mu\) is sufficiently small, independently of the packet, with \(X=\frac12\log(1/\mu)\).
This proves (5) and the same substitution with bounded \(m\) gives the asserted bounded-mode conclusion.

<a id="direct"></a>
## A direct argument for divergence on the Salem branch

The original one-mode argument for the limit following (5) avoids the weighted norms and the growing number of difference orders.
It separates the divergence from the explicit extra factor \(\log\log(1/\mu)\).
It uses (6)–(7) and the elementary shifted-average inequality (16).
For a Salem number the expanding solution is \(Z_i=b\exp(\mu i)\) for a nonzero real \(b\).

Put \(M=\lfloor1/\mu\rfloor\).
For a fixed positive integer \(l\) and any \(A>0\) varying with \(\mu\), we have
\[
  A\mu^{l-1}\to\infty,\quad A\mu^l\to0
  \quad\Longrightarrow\quad
  \frac1M\sum_{j=0}^{M-1}\mathrm e(Ae^{\mu j})\to0.
\]
For \(l=1\) the error from replacing the mean by the normalized integral on \([0,M\mu]\) of \(\mathrm e(Ae^t)\) is \(O(A\mu)\) by the derivative bound.
That integral is \(O(1/A)\) by substituting \(x=e^t\) and integrating by parts.
For \(l>1\) use (16) with \(J=M\), \(W=1\) and \(D_0\ge2\) fixed.
The amplitude of each difference is \(A(e^{\mu u'}-e^{\mu u})\sim (u'-u)\mu A\), so the assertion at \(l-1\) applies for every pair \(u<u'\).
The limit superior of the original squared modulus is at most \(1/D_0\).
Let \(D_0\to\infty\).

Take the consecutive indices satisfying
\[
        \mu^{-(l-3/4)}\le |b|e^{\mu i}\le\mu^{-(l-1/4)}.
\]
There are \(\log(1/\mu)/(2\mu)+O(1)\) of them, independently of \(b\).
On every complete consecutive block of \(M\) of these indices the amplitude at the first site satisfies the preceding two limit conditions uniformly, since \(A\mu^{l-1}\ge\mu^{-1/4}\) and \(A\mu^l\le\mu^{1/4}\).
Failure of uniform cancellation would select a sequence of such amplitudes contradicting the implication just proved.
A negative sign only conjugates the mean.
As in (18), each block costs at least \(M/16\) in \(E\).
Partition the interval into these blocks and discard fewer than \(M\) remaining indices.
The intervals for different \(l\) are disjoint, so using \(l=1,\ldots,L_0\) for any fixed \(L_0\) gives \(\liminf\mu E/\log(1/\mu)\ge L_0/32\).
This proves the divergence.

<a id="placement"></a>
## What placement can certify

For a fixed Salem input let \(p_n^{\mathrm{col}}\) be the probability that \(\sum_{j=0}^{n-1}\xi_j\beta^j\) agrees with an independent copy, where the digits are independent fair bits.
The collision entropy rate is \(h_2=\lim_n -n^{-1}\log p_n^{\mathrm{col}}\).
In [v2, MP1–MP5](Yin_C_G0798_v2.md#multiple-neutral-packet-argument) the digits are the differences of the two bits, and \(\log R\) there is \(h_2\).
Use \(N>2\ell+d\), \(b_N=\lfloor N/L\rfloor\ge1\) with the steering length \(L\) of v2, and \(u=u_N<\eta\) as in [v2, ST2](Yin_C_G0798_v2.md#multiple-neutral-packet-definition).
When \(\log b_N>C_N\), ST3 gives the lower bound \((\log b_N-C_N)/(2N)\) on \(\mu-h_2\).
Write the positive contribution as zero if this test yields no positive bound.
For every such choice,
\[
 G_N=\frac{(\log b_N-C_N)_+}{2N}
 \le \frac1{2e}\exp\left(-\frac{\pi^2}{4(e^{2\mu}-1)}\right),           \tag{24}
\]
and along the sequences in (5) we have for each fixed \(c_0>0\)
\[
      \sup_{\text{admissible packets and spacings}}G_N
      \ \le\ \frac1{2e}
        \exp\left(-c_1\frac{\log(1/\mu)\log\log(1/\mu)}{\mu}\right)
      \ =\ o(e^{-c_0/\mu}).                                           \tag{25}
\]
Use zero for an empty collection of gains.

Indeed, for \(B_0\ge1\) and \(A\ge0\),
\[
        \sup_{x>0}\frac{(\log(B_0x)-A)_+}{2x}
                       =\frac{B_0}{2e}e^{-A},                         \tag{26}
\]
by differentiation on the positive part, with maximum at \(x=e^{1+A}/B_0\).
Use \(b_N\le N\) and (3) for (24), then \(C_N\ge E\) and (5) for (25).
In particular the supremum is taken **after** allowing the packet and the spacing to depend on the input.
This leaves the order of the fixed-input limit in the number of placements in v2 intact.

The same calculation bounds any estimate of the displayed form with at most \(B_0 N\) choices per placement and a common action charge at least \(A\) per placement.
For weights \(|\cos(\pi x)|^r\) with fixed \(r>0\) and \(|x|<1/2\), the individual negative logarithm is \(r V(x)/2\).
For any collection of packets satisfying (5), take \(A\) to be \(r/2\) times their common lower bound for \(E\).
If the estimate charges at least \(rE/2\) for each packet, (26) gives \(o(e^{-c_0/\mu})\) for every fixed \(c_0>0\) whenever \(\log B_0=o(\mu^{-1}\log(1/\mu)\log\log(1/\mu))\) on the Salem sequence.
For example [C345 v677, placement and integration](Yin_C_G0345_v677.md#collision) uses a charge \(k(E+C)\), with \(C\ge0\), for the squared Fourier modulus of \(k\) convolutions.
The comparison applies to that calculation whenever its packet satisfies the wave bound in (5).
It does not establish a placement construction for a new digit law or for several types of packets.

<a id="many-modes"></a>
### A necessary number of expanding roots

For general inputs under the hypotheses of (3) and \(0<\mu<1\), combining (3) with the [extension of (4)](#summation) gives an absolute \(c_3>0\) such that
\[
                C_N\ge \frac{c_3}{\mu}\bigl(1+X\log(1+X)\bigr).
                \tag{27}
\]
Indeed \(e^{2\mu}-1\le(e^2-1)\mu\) by convexity, so (3) suffices on any bounded interval of \(X\).
For large \(X\) use \(X\log(1+X)\sim X\log X\).
Consider a proposed gain \(G\) satisfying
\[
         G\le\frac{(\log(B_0N)-\tau C_N)_+}{2N}
\]
with fixed \(\tau>0\) and \(B_0\ge1\).
If \(G\ge e^{-c_0/\mu}\) and \(\log B_0\le c_4/\mu\) for fixed \(c_0,c_4>0\), (26)–(27) imply
\[
          \tau c_3\bigl(1+X\log(1+X)\bigr)\le c_0+c_4 .
\]
Hence \(X\) is bounded in terms of these constants.
On any shrinking sequence admitting these estimates one must have \(m+1\gg_{\tau,c_0,c_4}\log(1/\mu)\).
This necessary condition concerns the displayed calculation only.

<a id="limits"></a>
## Inputs and limits of the obstruction

The packet convention and interpretation of ST3 come from [v2](Yin_C_G0798_v2.md#statement).
The quartic antecedent is Cheng, Fang, Ma and Zhang, [CFMZ26, arXiv v1, Definition 3.2 and Proposition 3.4](../audits/literature/CFMZ26/Yin_U002.md#cfmz26-u002), in the unpaginated HTML edition.
No quartic dimension theorem enters the action estimates.
The singular-value argument in (8) uses the method of Breuillard and Varjú, [BV20, arXiv v4, pp. 15–16](../audits/literature/BV20/Yin_U001.md#reusable-theorem-and-checked-proof-structure), also used for binary fibers in [C933 v62](Yin_C_G0933_v62.md#application).
Here (8), the simultaneous approximation and the differencing estimate are proved directly.
The cited sources for these three methods give attribution.
The degree comparison after (23) uses the external statement recorded in Vou96-U001, whose determinant proof was outside that inspection.

The [hyperbolic estimates of C345 v620](Yin_C_G0345_v620.md#statement), [v638](Yin_C_G0345_v638.md#statement) and [v663](Yin_C_G0345_v663.md#statement) concern integral Laurent quotients with no unit-circle root in the denominator.
The present proof can use a nonzero outgoing neutral wave.
The [periodic maximum in C345 v579](Yin_C_G0345_v579.md#statement) concerns a single character as the period grows at fixed input.
It supplies no count of the packets considered here.

In the [strict record reduction of C933 v35](Yin_C_G0933_v35.md#records) the small records are reciprocal.
A hyperbolic reciprocal record has \(m=d/2\), hence \(X\to0\) along any such shrinking sequence by the degree bound above.
In general (4) requires \(X\) large and gives no such improvement for arbitrarily many expanding roots relative to \(\log(1/\mu)\).
Equation (3) still applies without the restriction on \(m\).

These estimates bound the lower certificate obtained by paying the stated action for each placement.
They give no upper bound on the actual deficit, no positive lower bound on it and no estimate of the contribution of all other orbits.
They are compatible with a strict positive deficit at a fixed input.
The existence of a uniform positive Mahler gap and the existence of a shrinking sequence both remain unresolved.

## Assessment history

### Decision first-crossing-for-packet-costs

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:45 |
| status | proved |
| reason | Stopping at the first crossing and truncating the interval gives the required mass without assuming monotone growth of the weighted past. This closes the issue in v3 for the new version only. The estimates limit the stated placement certificate and leave the actual entropy deficit open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full domain, error and margin conditions, costs (1)–(4), large-error case, [Salem consequences](#salem), [placement bounds](#placement) and [mode requirement](#many-modes). |
| argument | [Question](#origin) | The comparison with the fixed-input criterion and the change of proof after v3. |
| argument | [Salem consequences](#salem) | Every quantifier in (5), ST2 admissibility, bounded and growing mode counts and their limits. |
| argument | [First forcing](#proof) | Full row, integral congruence, bilateral modes, weighted evaluation, (6)–(9) and the charges in (2)–(3). |
| argument | [Time intervals](#intervals) | The common shift, two time limits, first crossing, last lower exit, cutoff, both mass estimates, enlargement and disjointness in (10)–(14). |
| argument | [Large differences](#oscillation) | All orders including one, rounding, slopes, uniform differencing, phase errors and multiplicity in (15)–(19). |
| argument | [Small differences](#small) | Stride rounding, factorization, half-integer test, terminal norm comparison and translated indices in (20)–(23). |
| argument | [Total charge](#summation) | Counting, absolute constants, the degree comparison and the Salem wave estimate. |
| argument | [Second Salem proof](#direct) | Fixed-order induction, block endpoints, sign, uniformity, discarded sites and order of limits. |
| argument | [Placement](#placement) | Original law, ST2–ST3, (24)–(26), optimization, empty choices, general weights and fixed convolutions. |
| argument | [Number of expanding roots](#many-modes) | All positive measures below one in (27) and necessity conditional on the specified gain and choice bounds. |
| argument | [Scope](#limits) | Method attribution, hyperbolic and periodic comparisons, shrinking records and the precise limits of the certificate. |
| dependency | [V2 statement](Yin_C_G0798_v2.md#statement) | Salem roots, digit law, radius, state and block quantifiers, frequency set and steering constants. |
| dependency | [V2 packet](Yin_C_G0798_v2.md#multiple-neutral-packet-definition) | Localized part, wave, tails, forcing, margin, action and exact ST2–ST4 hypotheses and conclusions. |
| dependency | [V2 proof scope](Yin_C_G0798_v2.md#complete-argument) | Argument supporting the used interfaces, with MP3 and MP6 read only to distinguish the existence and sequence claims. |
| dependency | [V2 selected argument](Yin_C_G0798_v2.md#multiple-neutral-packet-argument) | The complete dependence of ST2 and ST3 on MP1, MP2, MP4 and MP5. |
| dependency | [MP1](Yin_C_G0798_v2.md#mp1-the-exact-torus-formula-and-original-radius) | Companion characters, probability normalization, bilateral recurrence and existence of the rate. |
| dependency | [MP2](Yin_C_G0798_v2.md#mp2-a-simultaneous-steering-lemma-with-its-full-cost) | All product and ratio frequencies, moment bounds, ceiling and state-dependent timing. |
| dependency | [MP4](Yin_C_G0798_v2.md#mp4-many-genuine-placements-with-bounded-combined-neutral-waves) | Every emitting prefix, two geometric tails, time range, Taylor costs, distinct words and count at a common length. |
| dependency | [MP5](Yin_C_G0798_v2.md#mp5-the-full-d-dimensional-box-and-logarithmic-comparison) | Canonical perturbations, disjoint volume, logarithmic losses and division at positive numerator. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of arXiv v1, total natural logarithm with multiplicities and unit-circle roots. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Corollary 2, strict bound for degree times height at the stated hypotheses, used for large errors and records. |
| dependency | [C345 v570](Yin_C_G0345_v570.md#matrix) | Comparison with the contracting realization and single exceptional singular value. |
| dependency | [EPF26](../audits/literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | PDF p. 8, simultaneous approximation denominator and error as method attribution. |
| dependency | [C927 v4](Yin_C_G0927_v4.md#differences) | Shifted averaging and stride comparison only. |
| dependency | [Integration](Yin_C_G0345_v677.md#collision) | The charge \(k(E+C)\), common length, number of choices and fixed-packet limit. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Only (9), attainment, strict decrease, irreducibility, units and reciprocity of small records. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict threshold for a nonzero algebraic integer different from one. |
| support | [R2009](../audits/reviews/Yin_R_G2009_v1.md#finding) | The v3 objection in the 16 December erratum and its affected estimates, consulted after the initial findings. |
| support | [Previous intervals](Yin_C_G0798_v3.md#intervals) | The unsupported growth and duration assertions in (11)–(14) for comparison only. |
| support | [Previous norm bound](Yin_C_G0798_v3.md#small) | The failed weight comparison in (22) and its use in (23). |
| support | [Previous consequence](Yin_C_G0798_v3.md#many-modes) | Dependence of the old general root-count inference on the defective estimate. |
| support | [V2 adoption](Yin_C_G0798_v2.md#decision-whole-reviewed-2026-10-26) | Exact version and selection of the v2 proof and its independent review. |
| support | [R1019](../audits/reviews/Yin_R_G1019_v1.md#whole-v2-multiple-neutral-packet-finding) | V2 steering, packet, torus law and fixed-input amplification at the inspected quantifiers. |
| support | [CFMZ26](../audits/literature/CFMZ26/Yin_U002.md#cfmz26-u002) | Unpaginated arXiv v1, Definition 3.2 and Proposition 3.4 as antecedents only. |
| support | [Quartic definition](../audits/literature/CFMZ26/Yin_U002.md#positive-torus-and-localized-packet) | Single-wave convention, margin, decay and localized action. |
| support | [Quartic comparison](../audits/literature/CFMZ26/Yin_U002.md#positive-torus-formula-and-amplification) | Placement charge and four-dimensional count as background only. |
| support | [BV20](../audits/literature/BV20/Yin_U001.md#reusable-theorem-and-checked-proof-structure) | ArXiv v4, pp. 15–16, cyclic form and loss in one direction as attribution. |
| support | [R562 v707](../audits/reviews/Yin_R_G0562_v707.md#finding) | Earlier coverage of that singular-value calculation only. |
| support | [C933 v62](Yin_C_G0933_v62.md#application) | Comparison with the normalized input vector and defect determinant. |
| support | [R2003](../audits/reviews/Yin_R_G2003_v1.md#finding) | Coverage of that normalization and BV20 attribution, independent of the zero-root issue. |
| support | [C910 v16](Yin_C_G0910_v16.md#observations) | Perturbation basis and rational rank convention for the original coefficient row. |
| support | [R1668](../audits/reviews/Yin_R_G1668_v1.md#finding) | Prior coverage of the observation space and rank convention. |
| support | [R1519](../audits/reviews/Yin_R_G1519_v1.md#finding) | Earlier review of the translation error, diagonal weights and Tao attribution. |
| support | [Bibliography](../literature/references.bib) | Source identifications including Tao08b, Lemma 1, (3) and proof at the June article linked above. |
| support | [C345 v677](Yin_C_G0345_v677.md#statement) | Fixed convolution power and packet conditions of the example. |
| support | [Spacing](Yin_C_G0345_v677.md#spacing) | Integer spacing at inverse squared amplitude, margin, tail and per-copy error allowance. |
| support | [R562 v814](../audits/reviews/Yin_R_G0562_v814.md#finding) | Prior verification of the charged comparison, excluding the separate construction of frequencies here. |
| support | [C345 v581](Yin_C_G0345_v581.md#integral) | Exact Haar integrand with exponent \(2k\) and entropy limit for fixed convolution power. |
| support | [R562 v718](../audits/reviews/Yin_R_G0562_v718.md#finding) | Earlier verification of that law and limit. |
| support | [R1890](../audits/reviews/Yin_R_G1890_v1.md#finding) | Previous coverage of the reduction to reciprocal strict records. |
| support | [C345 v620](Yin_C_G0345_v620.md#statement) | Scope comparison only. Hyperbolic denominator and integral Laurent quotient. |
| support | [C345 v638](Yin_C_G0345_v638.md#statement) | Scope comparison only. Absence of unit-circle roots for the unrestricted-width comparison. |
| support | [C345 v663](Yin_C_G0345_v663.md#statement) | Scope comparison only. Hyperbolicity in the angular comparison. |
| support | [C345 v579](Yin_C_G0345_v579.md#statement) | Scope comparison only. Fixed-input maximum over individual characters. |
| support | [Individual decision](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected active scope for the review. |
| support | [Joint contract](../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted positive total measure alternatives for comparison only. |
| review | [R2012](../audits/reviews/Yin_R_G2012_v1.md#finding) | Independent whole-proof verification through (27), including the correction to (11), the new bounds in (13) and (22), both Salem proofs and all exponents in the placement comparison. |

## Current assessment

[Selected decision](#decision-first-crossing-for-packet-costs)
