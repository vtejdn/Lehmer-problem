---
author: Yin
---

# Independent whole-proof review of the order-six exclusion

<a id="finding"></a>
## Whole-proof finding

At 2026-12-12T19:26 UTC I completed an independent review for Yin of [G0345 v908](../../claims/Yin_C_G0345_v908.md#statement), lines 1–184, SHA-256 `09F2A685A6204F3076B3AF4F6AB3562413328E279BBF1E30462B5A0C47569B82`.
**I recommend acceptance of (1) and the qualified two-class consequence.**
I found no mathematical gap or failed arithmetic check.
This finding makes no adoption decision.

I was a separate Codex reviewer outside proof development and repair.
I received the fixed input, review instructions and requested checks without proposer discussion, defenses or prior verdicts on the argument.
I first checked the statement, proof, native computation and mathematical premises, including the proof of the finite tests, before comparing earlier findings at the scopes given below.
I checked the order-six applications independently of the verdicts for larger orders.

### Scope and reduction

Every \(P_\zeta=A+\zeta B\) has constant term one, so each total logarithmic mean is nonnegative by Jensen, including when there are circle zeros.
Failure of (1) gives a sequence outside the signed translates with all six means tending to zero, allowing zero throughout.
No degree bound, coprimality or support condition enters this reduction.
For the leading coefficient \(u=[z^b]B\), either \(|u|\ge2\) gives \(M=0,\ J=b,\ c=u\), or \(u=\pm1\) gives \(M=u z^b\) and a first discrepancy \(B-MA=c z^J+O(z^{J+1})\) with \(J>b\) and \(c\ne0\).
In the latter case \(H=B/(u z^b A)\) has integral formal coefficients since \(A(0)=1\), and its first correction has index \(k=J-b\) and coefficient \(c_1=c/u\).
Common positive power substitution preserves Haar means, coefficients at the indicated orders and the exclusion, and multiplies the orders by the same factor.
We can thus take \(J\to\infty\), fix the alternative and the unit sign when present, and in the unit case pass to \(b/J\to\beta\in[0,1]\).

### Analytic inputs at six

I checked [v904 (A)](../../claims/Yin_C_G0345_v904.md#area) for two coordinates.
After division by the gcd there are no common zeros, each form is nonzero as a function, and any pair among three distinct sixth-root forms has determinant of modulus at least one.
In the mass contradiction the disk chosen within a factor two of the supremum has mass \(M_*\) at least half the target mass and doubled mass \(O(M_*)\) by the half-radius cover.
Subtracting the common harmonic majorant and dividing by \(M_*\) gives a locally \(L^1\)-bounded envelope by the integrable logarithmic Green kernel.
Each of the three potential errors tends to zero locally in \(L^1\) because its zero count is \(o(M_*)\).
The harmonic parts admit simultaneous subsequences converging locally uniformly to harmonic functions or to \(-\infty\) by Harnack.
Every pair has the same limiting maximum by norm equivalence, and no pair can have both limits minus infinity.
Thus some pair attains the maximum together on an open set and agrees everywhere by harmonicity.
The common maximum is harmonic, contradicting normalized mass at least one on the unit disk against a smooth cutoff.
This uses only the fixed forms.
Applying (A) at twice the radius, testing the bounded log-norm difference by a cutoff with bounded Laplacian integral and restoring the common zero counts gives v906 (5) with enlargement sixteen.

For either dilation in [v906](../../claims/Yin_C_G0345_v906.md#area), reflection of each interior root increases the factor modulus inside and preserves it on the circle.
A boundary root has an integrable logarithm with square-summable Fourier coefficients.
The common Poisson denominator is therefore zero-free, has the stated positive value at zero and bounds both rows, with boundary modulus their maximum almost everywhere.
This uses only the analytic part of [G0147 v199](../../claims/Yin_C_G0147_v199.md#separation).
Write \(H_*(t)\) for the radial mean denoted by \(H(t)\) in v906 and \(H_0=H_*(1/J)\).
Division and Schwarz at the discrepancy give (6), and Jensen for \(P_1\) gives the bound \(\log 2+H_0\) in (7).

I checked the absorption giving v906 (4).
Eventually all six forms are zero-free through \(7/8\), giving bounded mass through \(3/4\).
The Harnack lower factor \(1/5\) for two forms from \(3/4\) to \(1/2\) bounds the central mean since the mean difference costs at most this mass times \(\log(3/2)\).
On a layer of depth \(t\) the enlarged disks have depths between \(0.84t\) and \(2.16t\) and bounded overlap over all layers.
The zero counts and constants on disks seeing zeros thus cost \(O(\mu)\) in Jensen weight at this fixed order.
The shallow layers meeting the radius have \(1/4\le Jt\le K\) and cost \(O(1+\log K)\).
Deeper bad disks each use \(\gg t^2 Jt\) of the available \(O(t(1+H_0))\) integral of \(W\), giving weighted cost \(O((1+H_0)/(Jt))\) per layer.
On a good double disk the lower bound \(2e^{-Jt/8}\) for the normalized sum dominates the discrepancy \(2e^{1-0.98Jt}\).
Thus \(A\) is zero-free there and the log maximum differs exponentially little from \(\log|A|\), giving exponentially small mass by cutoff.
The dyadic sum permits absorption of \(O(H_0/K)\).
With \(H_0\) bounded, Harnack through \(5/8\) and (6) make the centered Jensen integral there exponentially small, including the full weight through \(1/2\) by \(\log((5/8)/(1/2))>0\).
At radius \(e^{-s/J}\) only layers with \(Jt\ge s/4\) remain outside the center for large inputs at fixed large \(s\).
Hence \(\limsup H_*(s/J)=O(1/s)\).

In the [charts](../../claims/Yin_C_G0345_v906.md#charts) each visible zero costs at least \(1/(JL)\) and removes an arc of length at most \(2L/J\).
Taking \(L\to\infty\) slowly loses \(O(\mu L^2)=o(1)\).
A value \(\xi\) of the cancelled ratio with \(\xi^6=1\) forces \(P_{\xi^{-1}}=0\), even at a cancelled point.
The dyadic \(W\) exclusions cost \(O(S_0^{-1/2})\) by (7).
Harnack on the disks of radius \(3s/4\) gives the factor five on the intervals \([s/2,3s/2]\) about each dyadic \(s\), eventually on each fixed compact portion of the ray.
Combining with (6) gives error \(O(e^{-s+O(\sqrt s)})\).
Montel and Hurwitz give spherical limits omitting all six points, since the ray bound excludes constant infinity and constant deleted values after restricting stationary phases to compact regular arcs.
Poles elsewhere are allowed.
The continuous test on the sphere in [v906 (11)](../../claims/Yin_C_G0345_v906.md#transfer) is bounded by two, and Jensen on the discrepancy after removing \(z^J\) gives exactly \(\log|c|-H_*(s/J)\) as the lower bound since \(r^J=e^{-s}\).

### The inverse covering and the constants

The target includes infinity and has six punctures, so the normalized disk cover and lift are available.
The peripheral cyclic quotient in [v905](../../claims/Yin_C_G0345_v905.md#cover) must be parabolic by freeness and nonzero winding, since a map into a finite-modulus annulus would extend with zero winding.
Winding one in the punctured disk quotient gives the logarithmic coordinate.
For \(x=z^6,\ q=1/6\) the two ordinary covered points give exponent \(q\) and the cusp gives exponent zero.
The resulting Schwarzian is
\[
 \frac{1-q^2}{2x^2}+\frac1{2(x-1)^2}-\frac1{2x(x-1)} .
\]
This follows from the double poles and the expansion at infinity, and agrees with \(2Q-P'-P^2/2\) for \(P=(1-q)/x+1/(x-1)\) and \(Q=(1-2q)/(4x(x-1))\).
The beta integrals converge since \(1/2-q>0\).
Their recursions give the basis \(H_-,x^q H_+\), and vanishing and monodromy at zero leave only a scalar in the quotient.
The unnormalized integrals diverge with bounded difference at one, giving \(\phi(z)=z h(z^6)/R\) with \(h=H_+/H_-\) and the gamma ratio of v905.
Here \(h\) denotes the series in J0202 until the moving tests below.

For upper half-plane \(x\) the kernel argument increases with the integration variable \(t\), with derivative \(\Im x/(2|1-tx|^2)\).
Pairing it with the increasing weight \(t^{2q}\) gives \(\Im\psi>0\), while \(0<\psi<1\) on the real axis below one.
The real disk automorphism defining \(\Phi(x,1)\) has positive determinant.
In the [Poisson representation](../../claims/Yin_C_G0345_v905.md#coefficients) the finite measure is consequently positive and supported on \([1,\infty]\).
Finite points contribute \((1+t^2)t^{-m-1}\) and infinity only a nonnegative linear coefficient.
This proves the full monotonicity \(0\le B_{m+1}\le B_m\) for \(m\ge1\), including the use of \(B_3\) for every \(m\ge3\).

For [v905 (6)](../../claims/Yin_C_G0345_v905.md#decay) the quadrant damping has real part before negation at least \(\epsilon |w|^{3/2}\cos(3\pi/8)\).
After boundedness of \(e^{cw}f\) for \(0<c<\eta\), Poisson reproduction from \(\Re w=\epsilon\) bounds it by \(e^{c\epsilon}\|f\|_\infty\).
Letting \(\epsilon\downarrow0\) and \(c\uparrow\eta\) gives the uniform bound independent of where the ray estimate starts.
This is needed even at test points \(s<S_0\).
The former strict moving estimate cannot be imported since \(R-1/R>1.0109\) here.

### Exact arithmetic

I read the [J0202 README](../../computations/programs/Yin_J_G0202/readme.md) and [entire native program](../../computations/programs/Yin_J_G0202/order_six.py).
Their SHA-256 values in that order are `9EDA1FE8E3447C62508E8E992CB349CBC751EEBBD2E3505C7DF90742B6ED2987` and `682422B2F778F76F0D062710CEA2C5CD0E9922E7E0D8E1625CC55750C1DE49AC`.
I independently ran `python -B mathematics/computations/programs/Yin_J_G0202/order_six.py` from the repository root with Python 3.13.15.
It exited zero and printed all three lines.

```text
1.62596 < R < 1.62597
stationary logarithmic mean < -1/5000
tau, g, linear term, three model and two resonance bounds verified
```

All bound operations use integers or `Fraction`, including reciprocal endpoints, powers, divisions and comparisons.
There are no external data, tolerance tests, random choices or disabled assertions.
Duplication and the log gamma expansion at \(\pm q,\pm2q\) give \(4q\log2\) plus the odd terms with weights \(2(2^j-2)q^j/j\).
The positive log series through degree 23 leaves at most \(2t^{25}/(25(1-t^2))\) for \(t=(x-1)/(x+1)\).
For odd \(3\le j\le13\) the sum includes 256 and the integral remainder is at most \(256^{1-j}/(j-1)\).
Since \(\zeta(j)\le3/2\), the tail from 15 is bounded by \((2q)^{15}/(1-4q^2)\).
With \(L=1.62596,\ U=1.62597\), the two log comparisons have positive slack exceeding \(0.00000214\) and \(0.00000378\), respectively.
The program brackets \(\log R\) between an upper bound for \(\log L\) and a lower bound for \(\log U\).

I checked the rising-factorial recursion at both signs, division by a series of constant one, multiplication back and truncated convolution through degree 14.
Starting from one and multiplying fourteen times tests every \(1\le m\le14,\ 0\le j\le14\).
The upper endpoint \(U\) both increases the logarithm and decreases the subtracted squares.
For an independent rational check I used the Wronskian of the two ODE solutions for the first identity below and differentiated \(h^m\) for the second.
\[
 qh+xh'=\frac{q}{(1-x)H_-^2},\qquad
 j p_j=\sum_{i=1}^j ((m+1)i-j) h_i p_{j-i},\quad p_j=[x^j]h^m,\quad p_0=1 .
\]
Indeed the Wronskian is \(q x^{q-1}/(1-x)\) by its logarithmic derivative \(-P\) and its leading term at zero.
Using \([x^j]H_-=\binom{2j}{j}4^{-j}\prod_{i=0}^{j-1}\frac{6i+2}{6i+5}\) gave \(h_1=3/35,\ h_2=138/3575,\ h_3=10542/444125\) and agreement with \(H_-h=H_+\) through 14.
The finite sum with denominator \(mU^{2m}\) exceeds \(0.486410529544\) and exceeds the upper log bound for \(U\) by more than \(0.000305968773\).
I also confirmed \(L<R<U\) using odd exponents through 17, zeta sums through 384 with integral tails and logarithms through degree 37.

With \(t=yh(xy^6)-1\), direct division gives \(\Phi=\tau t/(1-gt)\), so \(\Phi(0,1+t)=\tau t/(1-gt)\).
At \(y=1\) the recursion has positive \(h_1,h_2,h_3\) and increases with both parameters.
Differentiating gives \(D_1=\tau h_1(7+2g)\).
At \(y=1-x\) the terms \(h_i x^i(1-x)^{6i+1}\) give \(t_1=-32/35,\ t_2=-2007/3575,\ t_3=587097/444125\).
Thus the second coefficient before multiplication by \(\tau\) is negative and increases with \(g\).
For the third the terms \(2gt_1t_2\) and \(g^2t_1^3\) require opposite endpoints, and the lower sum is positive.
The program checks these signs and reverses the \(\tau\) endpoints only for the negative sum.
Independent interval multiplication using \(g=1/(R^2-1)\) and \(\tau=R/(R^2-1)\) gave the following outward bounds, in units of \(10^{-9}\).
Each row lies strictly within the corresponding interval of (2).

| Quantity | Lower | Upper |
| --- | ---: | ---: |
| \(g\) | 608354492 | 608366529 |
| \(\tau\) | 989166154 | 989179641 |
| \(D_1\) | 696659180 | 696670719 |
| \(B_1\) | 84785670 | 84786827 |
| \(B_2\) | 42604317 | 42604987 |
| \(B_3\) | 27692040 | 27692507 |
| \([x^2]\Phi(x,1-x)\) | −52291901 | −52281235 |
| \([x^3]\Phi(x,1-x)\) | 1645543210 | 1645588938 |

### Zero model and endpoints

For \(M=0\), delay one applied to the lift based at zero gives \(|g(s)|\le e^{-s}\), hence \(e^s|F(s)|\le R+O(e^{-s})\) uniformly by the covering derivative.
A larger limiting supremum on selected angles would contradict the chart subsequence at that fixed \(s\).
The discarded cost per unit probability in the log upper bound is at most \(s+\log2\).
Take the input upper limit, let \(S_0\to\infty\) at fixed \(s\), then let \(s\to\infty\).
The resulting \(\log R<\log2\) contradicts (11) since \(|c|\ge2\).

For \(\beta=0\) the initial phase \(v_x=-u e^{ibx}\) is uniform before exclusions.
Centering the lift at \(\phi(v)\) gives the [v905 stationary representation](../../claims/Yin_C_G0345_v905.md#stationary) on the disk of radius \(e^{-s}\) with derivative modulus \(L(v)\).
The scaled spherical maximum \(D_s^*(v)\) of v906 tends to \(L(v)\) on regular arcs.
It is uniformly bounded for \(s\ge1\) since the centered maps omit three fixed values and are finite of modulus one at zero, so Montel gives a common small disk of Euclidean boundedness and Cauchy controls differences there.
For the remaining bounded range use \(d_v\le2\).
At fixed \(s\) use \(\log(D_s^*+\epsilon)\) on compact regular subarcs.
After the input upper limit and \(S_0\to\infty\), exhaust those arcs with \(\epsilon>0\) fixed, using the bounded comparison and the discarded cost above.
Dominated convergence as \(s\to\infty\) and then monotone convergence from an upper bound as \(\epsilon\downarrow0\) give an upper bound equal to the integral of \(\log L\).

At a puncture, with distance \(\rho\), the logarithmic coordinate gives \(|\phi'|\asymp1/(\rho\log^2(1/\rho))\) and \(1-|\phi|^2\asymp1/\log(1/\rho)\).
The logarithms have integrable angular domination, so the boundary mean of \(\log|\phi'|\) is \(\log|\phi'(0)|=-\log R\).
Expanding \(-\log(1-|\phi|^2)\) with positive terms and applying Parseval separately to each \(\phi^m\) retains the squares at the distinct powers \(m+6j\) for that \(m\).
Radial passage is valid by boundedness and regular boundary values almost everywhere.
This proves (3) with the strict margin above, contradicting (11) for \(|c|\ge1\).

For \(\beta=1\) the full chart again has delay one.
The functions \(C,D\) of [v906](../../claims/Yin_C_G0345_v906.md#coalescing) have \(D/u=C H(rz)\) as germs and \(|D|=r^{-b}\min(1,|F_x(s)|)\) almost everywhere on the boundary.
Here \(r^{-b}\to e^s\) at fixed \(s\).
For a norm-one input supported on at most three monomials the pointwise squared modulus is at most three.
Thus the additional squared cost on angles of probability \(p\) is at most \(3e^{2s}p\), which vanishes after the input upper limit and \(S_0\to\infty\) at fixed \(s\).
The selected part gives \(R+o(1)\) in norm as \(s\to\infty\), also for input one.
In this order \(C(0)=e^{-H_*(s/J)}\to1\), and every nonconstant coefficient is bounded by \(\sqrt{1-C(0)^2}\).
Since \(r^k\to1\) at fixed \(s\), the coefficient at \(k\) bounds the integer \(c_1\) already at one sufficiently large fixed \(s\).

If infinitely often there is a next term \(c_2 z^l\) with \(k<l\le2k\), take the first.
At \(l\) the magnitude is at least \(r^l C(0)-|C_l|-|c_1|r^k|C_{l-k}|\) since \(|c_2|\ge1\).
This gives lower limit one or more even without an upper bound on \(c_2\), as do the entries at \(0,k\).
Otherwise fix \(c_1\) on a subsequence and compress at \(0,k,2k\).
The corner tends to zero since the \(2k\) coefficient of \(H\) vanishes and \(C_{2k},C_k\) tend to zero.
The limiting unit-input test in v908 gives squared norm \((1+2(1+|c_1|)^2)/3\ge3\).
Both alternatives contradict \(R^2<1.62597^2<3\).

### The finite tests and nearby frequencies

I checked [v907](../../claims/Yin_C_G0345_v907.md#statement), lines 1–263, SHA-256 `76BDB3534B08A76CB4F7404CF4B4DE61FFDE2C4506A94C354A2C0AC13FBCDD0C`, at the full input range needed here.
For \(0<\beta<1\) write \(h=6b\), so \(h/J\to6\beta,\ k/J\to1-\beta\), and \((-u)^6=1\).
These are the exact sign, scale and series conventions of v907.
For a proposed violation start on the offending subsequence, keeping the finite test sizes, orders, equality patterns and sign fixed.
Every moving positive index used below is bounded above and below by positive multiples of \(J\).
Take simultaneous convergent normalized subsequences, including for any first additional nonzero coefficient selected by its location.
Bounded integral prefixes have bounded numbers of terms and finitely many coefficient choices.
The finitely many product exponents for each fixed Taylor truncation can also be ordered, collected and normalized on a common subsequence.
Equality of normalized limits does not justify merging distinct indices.

I checked the following points in the proof of the transfer.

* The rectangle restriction loses \(o(1)\) probability and gives relatively compact chart families by diagonal Montel, including the compact family at any one fixed input after cancellation.
  Append the finitely many circle phases and normalize the retained mass for weak subsequence selection.
  The closed tail sets of good angles in the space of charts and phases inherit probability at least \(1-O(S_0^{-1/2})\) by continuous approximation of their indicators from above.
  Intersect the successive closed tails and let \(S_0\) increase.
  This gives the ray properties almost surely.
  For a prefix below \(l\) with sum of absolute coefficients \(K\), the normalized remainder of \(B-u z^b H_{<l}A\) is bounded by \(1+K\) and vanishes to order at least \(b+l\).
  The Schwarz factor \(e^{(1-s)(b+l)/J}\), division by the good-ray lower bound for \(|A/O|\) and multiplication by \(e^{bs/J}\) give v907 (6) at \(\lambda=\lim l/J\).
* Translation \(x\mapsto x-t/J\) on the full input circles passes to the law, since the discarded probability vanishes and phase rotations converge uniformly.
  Distinct original frequencies retain zero cross expectation.
  The lift chosen on the terminal ray is measurable by countable local continuation and translates with the chart because delay \(\beta\) forces it to zero also on translated rays.
  The phase of \(v=-u\eta_b\) cancels the effect of translation on the exponential normalization.
  Thus \(U,Z\) are contractions with the stated covariance.
  Boundedness permits integrating the analytic functions on compact contours under expectation.
  Multiplying the phase coefficient by \(e^{\rho_l w}\) makes it invariant under imaginary translations and hence constant.
  Boundedness kills negative frequencies and decay kills frequency zero.
* Put \(\theta=\min(6\beta,1-\beta)>0\) and take a fixed Taylor degree \(m\) with \(m\theta>\lambda\) for all tests in that list.
  Every omitted monomial has order at least \((m+1)\min(h,k)>l\) eventually.
  The collected lower prefix \(Q=V_{<l}\) therefore has bounded length.
  Delay one for the difference between the lift and \(\phi(v e^{-\beta w})\) gives the uniform bound \(Y(s)-1=O(e^{-(1-\beta)s})\) after using the bounded derivative of the cover near zero.
  Hence the Taylor error is \(O(e^{-(m+1)\theta s})\).
  Substitution of the stabilized prefix in v907 (6) leaves only terms of normalized order at least \(\lambda\) after subtracting \(Q_\infty\), with error \(O(e^{-\lambda s+O(\sqrt s)})\).
  Applying v905 (6) to the bounded analytic difference \(Z-Q_\infty\) makes the bound \(O(e^{-\lambda s})\) uniform.
* On the original circle \(C_i^m\) clears every denominator of the Taylor polynomial, since its \(y\)-degree is at most \(m\) and \(D_i/z^b\) is a contraction in v907.
  At fixed \(s\), \(r^{-b}\le e^s\) gives a uniform bound even at poles after clearing.
  Subtracting the entire lower prefix before coefficient extraction leaves exactly \(r^l V_l C_i(0)^m\).
  Both scalar factors stay bounded away from zero at one sufficiently large fixed \(s\).
  Thus \(V_l\) is bounded and so is \([z^l]H\) since its multiplier is \(\tau>0\) and all remaining contributions are bounded.
  Integrality and the fixed finite patterns allow stabilization.
* At each large fixed \(s\) the limiting \(F(s)\) is uniformly finite by lift decay, so the cutoff outside a larger disk removes probability tending to zero at bounded cleared cost.
  In the auxiliary joint limit, \(\|C_*^m-1\|_2=O(s^{-1/2})\) by the constant term and the radial mean bound.
  The uniform difference estimate just proved makes its removal cost \(O(e^{-\lambda s}/\sqrt s)\).
  Original phase orthogonality annihilates \(Q_\infty\) even at coincident limiting frequencies.
  Dividing by \(e^{-\lambda s}\) and sending \(s\to\infty\) identifies the coefficient in the fixed marginal law with \(V_l\), independently of the auxiliary subselection.
  Only after this identification does \(s\downarrow0\) in the Bessel and multiplication tests.
  The input and output phases are each orthonormal lists, and the matrix entries use their original differences.
  No disk extension of the formal \(V\) is needed.

### Exhaustion of the moving cases

The test at \(k\) has prefix one and \(V_k=\tau c_1+B_{k/h}\), with the model term zero off the grid.
For \(|c_1|\ge2\) the magnitude exceeds \(1.893\), so eventually \(|c_1|=1\) and \(|V_k|>0.904\).
A first term \(c_2z^l\) with \(k<l<\min(2k,k+h)\) would see just \(1+c_1z^k\) below it.
No square or shifted linear term can enter yet, hence \(V_l=\tau c_2+B_{l/h}\) and the two squares exceed \(2(0.904)^2=1.634432\).
This rules out infinitely many such inputs, even for \(l-k=o(J)\).
Thus in the next tests the entire strict prefix has absolute coefficient sum at most two.

* For \(k<h\) the next index is \(2k\).
  The pure quadratic gives \(\tau g c_1^2\) and the remaining terms are \(\tau d+B_{2k/h}\).
  Even if \(2k=h\), the distance of \(g\) from the integers gives magnitude greater than \(0.989(1-0.609)-0.085=0.301699\).
  Here \(V_k=\tau c_1\), so the squared sum exceeds \(0.989^2+0.300^2=1.068121\).
* For \(k>h\) the next index is \(k+h<2k\).
  The sole shifted contribution from the prefix is \(D_1c_1\), giving \(\tau d+D_1c_1+B_{k/h+1}\).
  For \(d=0\) the magnitude exceeds \(0.696-0.085\), and otherwise it exceeds \(0.989-0.697-0.085=0.207\).
  If \(h\nmid k\) or \(c_1=1\), the pair of squares exceeds \(0.989^2+0.207^2=1.020970\).
  Otherwise \(m=k/h\ge2\) is integral and may be fixed since \(k/h\) has a finite limit.
  Here \(0.611<D_1-B_{m+1}<0.697\), strictly between \(\tau/2\) and \(\tau\).
  The closest multiple is \(\tau\), so the lower bound is \(\tau-D_1+B_{m+1}\).
  For \(m=2\) the additional index \(h<k\) has prefix one and \(V_h=B_1\).
  The three distinct indices \(h,k,k+h\) give more than \(0.084^2+0.946^2+0.319^2=1.003733\).
  For every \(m\ge3\), monotonicity and positivity give more than \(0.961^2+0.292^2=1.008785\) from the pair.
* For \(k=h\), the positive sign gives \(V_k>1.073\), leaving \(c_1=-1\).
  At \(2k\) only \(\tau d\) adds to \([x^2]\Phi(x,1-x)\).
  If \(d\ne0\) the squared sum with \(k\) exceeds \(0.904^2+0.936^2=1.693312\).
  Thus \(d=0\) eventually.
  For a first further term with \(2k<l<3k\) all earlier contributions lie on the grid, so \(V_l=\tau c_2\) and the analogous sum exceeds \(0.904^2+0.989^2=1.795337\).
  All terms strictly below \(3k\) are now accounted for.
  The coefficient there is \([x^3]\Phi(x,1-x)+\tau e\).
  For \(e\le-2\) its magnitude exceeds \(1.978-1.646=0.332\), and for \(e\ge-1\) it exceeds \(1.645-0.990=0.655\).

In the last case \(k/J=6/7\) exactly.
The inputs \(0,2k\) and outputs \(k,3k\) are distinct within each list and \(O(J)\).
Their differences are \(k,-k,3k,k\), with admissible positive prefixes and the negative difference separated from zero on the \(J\) scale.
After stabilizing \(e\) by v907, (2) there makes the limiting lower triangular matrix a contraction.
For diagonal \(v=V_k\) and lower entry \(w=V_{3k}\), the determinant of identity minus the Gram matrix is \((1-|v|^2)^2-|w|^2\).
Consequently \(|w|\le1-|v|^2\le0.182784\), impossible.
All splits are by actual integer comparisons, so sequences with \(k/h\to1\) but \(k\ne h\) are already covered.
These contradictions exhaust failure of (1).

### Uniformity and qualifications

Under the [two-class hypotheses](../../claims/Yin_C_G0345_v906.md#statement), rotating by \(\omega^d=1\) replaces \(B\) by \(\omega^b B\), and these factors fill the group of order \(n=d/\gcd(d,b)\).
At \(n=6\) every mean in (1) is therefore \(m(A+B)\).
Take the minimum of the resulting gap and the uniform v906 gap for \(n\ge7\).
The latter uses [v903 (1)](../../claims/Yin_C_G0345_v903.md#statement) for unbounded orders, where the absolute error tends to zero against \(\log\theta>0\) for the real root \(\theta>1\) of \(X^3-X-1\).
I checked the finite coefficient argument through \(2k\), its scaling cost \(r^{-b-2k}\), the equal absolute annular costs for zeros and poles, and the centered Wronskian estimate with first correction \(Ja_k/b\).
Only the closest grid point needs that estimate, and the iterated remainder in v903 (8) vanishes for each input before setting \(s=1/(nJ)\).
For the remaining fixed orders the v905 bounds \(R<1.54\) and \(R-1/R+q/(2(1-q^2))<1.54-1/1.54+7/96<1\) suffice in v906, including the two-coordinate threshold \((1+\sqrt5)/2\) for coalescence.
These larger-order arguments require no premise from v908.

The signed translate gives \(A+B=A(1\pm z^b)\) and can have all six means zero, for example \(A=1,\ B=z\).
An arbitrary common factor is allowed outside this exception.
Inside it a unit row gcd forces zero measure.
For the [padded irreducible minimum](../../claims/Yin_C_G0345_v903.md#consequences) with support differences of gcd one, the nontorsion root multiset of \(A\) in the exceptional case would consist exactly of the minimum's roots.
Invariance under every \(d\)-th root rotation and nonzero constant would force every support difference divisible by \(d\).
Cyclotomic padding and monomial shifts preserve the total measure, and a nonunit nonzero constant after shifting already gives at least \(\log2\).
There is no asserted gap for an arbitrary factor of a sum with uncontrolled cofactor, no effective value of \(\delta\), and no conclusion for orders two through five.
In particular the even and odd decomposition has effective order two when both classes occur, leaving the [unrestricted Task](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth) open.

### Dependency findings, sources and limits

After the direct checks I compared [R1473](Yin_R_G1473_v1.md#finding) for the common denominator, [R1494](Yin_R_G1494_v1.md#finding) for the growing-order bound and padding, [R1503](Yin_R_G1503_v1.md#finding) for the fixed forms and centered formula, [R1504](Yin_R_G1504_v1.md#finding) for the covering argument, and [R1505](Yin_R_G1505_v1.md#finding) for the two-class theorem and the radial estimates.
I verified that removing only the added source pointer at line 38 and the appended assessment from the updated v906 recovers the original 301 lines with SHA-256 `BA1B02FEECA32C87CD20674B1C5317AF31FDF56928E29B281C811BD1FD9609AB`.
The checked v905 includes the corrected KRS11 comparison locator.
I used the larger-order findings for their unchanged inputs only.

I subsequently compared [R1508](Yin_R_G1508_v1.md#finding) on the same v907 proof.
Its closed-disk qualification at line 229 is correct.
The updated v907 at SHA-256 `0466F19C2D320515C982340EE8D64713EA69B95BC98A67546851AE373420DDD5` explicitly gives the closed unit disk there.
I checked that restoring the initial wording of this one line in memory recovers the original hash for lines 1–263, with only the assessment appended beyond them.
The auxiliary variable belongs to \(\overline{\mathbb D}\) since \(|C_i|=1/\max(1,|F_x(s)|)\) almost everywhere and this expression extends continuously to zero at infinity.
In fact \(|C_*|=1\) almost surely for sufficiently large fixed \(s\) by the uniform smallness of \(F(s)\).
All steps require only the closed disk and the \(L^2\) estimate above.
There is no dependence on an open-disk assertion.

I found no outstanding substantive source issue at the scope used here.
I accept the following established inputs at statement and applicability depth from the indicated prior inspections.

* [Den09 §1](../literature/Den09/Yin_U001.md#mahler-measure), [Hay59 Part I §1.2 (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) and [Bel17 pp. 3, 6–7](../literature/Bel17/Yin_U001.md#bel17-u001) give the probability logarithmic normalization, zero counts with multiplicity including boundary weight zero, and cyclotomic conventions.
  The [Smy71 §§2–5 calculations](../literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) enter through v903 at strictly interior constant coefficient.
* I used the source checks in R1503 and R1505 for CE11 §3, Theorems 3.1–3.2 with \(\sigma=\Delta/(2\pi)=2dd^c\), and ABR01, 1.15, 1.20–1.21, 3.4, 6.12, 6.15, 6.39, 7.3 and 7.5 for the harmonic bounds, boundary recovery and Poisson representations.
  Here the envelopes are subharmonic near the closed disks, and the shifted half-plane functions are bounded up to the shifted line.
* The checks in R1504 and R1505 cover Hat02 §1.3, McMullen Theorem 4.39, Zal75 §5 and Ryzhik Theorem 8.30 for the covering, normality and omission steps.
  Six punctures suffice, including for meromorphic charts.
  The NIST DLMF identities 5.12.1, 5.5.1, 5.5.5, 5.7.3 and 5.8.2 checked there have positive beta arguments and \(2q=1/3<1\) here.
  KRS11 and KR14 are comparisons only.
* [Wal18 Proposition 7.2.4](../literature/Wal18/Yin_U001.md#wal18-u001) applies on the compact metric closure.
  I used the source checks in R1508 for Sha23 Theorem 6.31 on continuous averages with zero triangle integrals and Keh25 Lemma 5.20 for finite projections, and the [R1498 source check](Yin_R_G1498_v1.md#source-completeness-and-limits) of Keh25 Lemma 5.27 on the closed span of the circle monomials.
  The bounded analytic functions here have square-summable coefficients by orthogonality on increasing radii, giving the \(L^2\) boundary values used in the coefficient identities.

This is a mathematical review with exact finite computation.
The program verifies the bounds only, while the analytic reduction and exhaustive cases supply the exclusion.
I did not re-audit the original publications, perform proof-assistant verification or review any later substantive revision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [G0345 v908](../../claims/Yin_C_G0345_v908.md) | Entire fixed statement, proof, computations and interfaces at the hash above. |
| [Finding](#finding) | [Six forms](../../claims/Yin_C_G0345_v908.md#statement) | All quantifiers of (1), sequence reduction, effective orders at least six and qualifications. |
| [Finding](#finding) | [Constants](../../claims/Yin_C_G0345_v908.md#constants) | Normalization, monotonicity and every interval in (2). |
| [Finding](#finding) | [Zero and stationary cases](../../claims/Yin_C_G0345_v908.md#stationary) | Delay one, derivative mean, finite Parseval bound (3), integration and contradictions. |
| [Finding](#finding) | [Coalescence](../../claims/Yin_C_G0345_v908.md#coalescing) | Norm on three monomials, iterated limits, next coefficient and triangular alternative. |
| [Finding](#finding) | [Moving cases](../../claims/Yin_C_G0345_v908.md#moving) | First indices, all prefix and subsequence hypotheses, exact inequalities for both strict orderings. |
| [Finding](#finding) | [Exact resonance](../../claims/Yin_C_G0345_v908.md#resonance) | Both signs, all integers and intervening terms through three times the first index, compression and determinant. |
| [Finding](#finding) | [J0202 README](../../computations/programs/Yin_J_G0202/readme.md) | Entire fixed description, rational bounds, method, reproduction and finite scope. |
| [Finding](#finding) | [J0202 bounds](../../computations/programs/Yin_J_G0202/readme.md#bounds) | Radius, stationary sum and eight open coefficient intervals. |
| [Finding](#finding) | [J0202 verification](../../computations/programs/Yin_J_G0202/readme.md#verification) | All tails, recursions, signs and endpoint directions. |
| [Finding](#finding) | [J0202 run](../../computations/programs/Yin_J_G0202/readme.md#run) | Root command, success lines and computational limits. |
| [Finding](#finding) | [J0202 native program](../../computations/programs/Yin_J_G0202/order_six.py) | Entire file at the stated hash, exact code inspection, independent Python rerun and rational cross-check. |
| [Finding](#finding) | [v907 tests](../../claims/Yin_C_G0345_v907.md#statement) | Boundedness and both finite tests for order six with positive interior ratio. |
| [Finding](#finding) | [v907 law](../../claims/Yin_C_G0345_v907.md#laws) | Finite stabilizations, compactness, covariance, original orthogonality and refined ray estimate. |
| [Finding](#finding) | [v907 lift](../../claims/Yin_C_G0345_v907.md#lift) | Measurability, translation, contraction, decay and averaged phases. |
| [Finding](#finding) | [v907 recovery](../../claims/Yin_C_G0345_v907.md#recovery) | (8)–(13), cleared denominators, closed disk, coincident normalized orders and order of limits. |
| [Finding](#finding) | [v907 compression](../../claims/Yin_C_G0345_v907.md#compression) | Scalar tests and the matrix of original differences used at resonance. |
| [Finding](#finding) | [v906 theorem](../../claims/Yin_C_G0345_v906.md#statement) | Existing uniform gap for orders at least seven, rotations and exceptional translates. |
| [Finding](#finding) | [v906 models](../../claims/Yin_C_G0345_v906.md#models) | Both discrepancies, substitution and radial means at six. |
| [Finding](#finding) | [v906 area](../../claims/Yin_C_G0345_v906.md#area) | (4)–(8), central contribution, common factors and dyadic absorption. |
| [Finding](#finding) | [v906 charts](../../claims/Yin_C_G0345_v906.md#charts) | Both discarded sets, spherical compactness, omissions and (9)–(10). |
| [Finding](#finding) | [v906 transfer](../../claims/Yin_C_G0345_v906.md#transfer) | (11), zero comparison, regular arcs and stationary limits with the new mean. |
| [Finding](#finding) | [v906 coalescence](../../claims/Yin_C_G0345_v906.md#coalescing) | Analytic contractions, boundary and selected angles with the new three-term test. |
| [Finding](#finding) | [v905 hypotheses](../../claims/Yin_C_G0345_v905.md#test) | Meromorphic target, distance, radius and distinction between the two order ranges. |
| [Finding](#finding) | [v905 covering](../../claims/Yin_C_G0345_v905.md#cover) | Cusp, Schwarzian, normalization through (4) and odd zeta expansion at one sixth. |
| [Finding](#finding) | [v905 coefficients](../../claims/Yin_C_G0345_v905.md#coefficients) | Positive measure and monotonicity at all positive indices. |
| [Finding](#finding) | [v905 decay](../../claims/Yin_C_G0345_v905.md#decay) | (6) at every required delay, with norm independent of ray onset. |
| [Finding](#finding) | [v905 moving lift](../../claims/Yin_C_G0345_v905.md#moving) | Delay one and lift differences at six, strict moving bound only for the older range. |
| [Finding](#finding) | [v905 stationary lift](../../claims/Yin_C_G0345_v905.md#stationary) | Disk representation, derivative, uniform control and logarithmic integrability. |
| [Finding](#finding) | [v904 local mass](../../claims/Yin_C_G0345_v904.md#area) | Fixed forms (A) for three forms in two coordinates only. |
| [Finding](#finding) | [v904 Jensen formula](../../claims/Yin_C_G0345_v904.md#height) | Centered subharmonic identity (6) with the stated normalization. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Harmonic majorization and boundary recovery after dilation. |
| [Finding](#finding) | [v903 growing orders](../../claims/Yin_C_G0345_v903.md#statement) | Absolute error and same exception in the unbounded-order input to v906. |
| [Finding](#finding) | [v903 padding](../../claims/Yin_C_G0345_v903.md#consequences) | Unit row gcd and irreducible nontorsion minimum with primitive support differences. |
