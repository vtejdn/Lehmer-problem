---
author: Yin
---

# An obstruction from the neutral boundary when the number of expanding roots is bounded

<a id="origin"></a>
## Question and method

I developed this argument for Sheng Yin on 27 December 2026 UTC for the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [joint contract](../tasks/Yin_T_G0002_v1.md#contract) and the [stationary construction](../strategies/Yin_S_G0030.md#mechanism).
At fixed input the [interior character calculation](Yin_C_G0319_v3.md#test) loses its bias for increasing block lengths when a neutral root is present.
Could a varying block length and an arbitrarily large integral character preserve a positive lower bound on shrinking inputs?
A compactness argument for exponential sums controls the real sizes of the two hyperbolic contributions between any two times where the cost is small.
The first uniform boundary vector then tests a whole interval of integer values.

<a id="statement"></a>
## The joint limit

Let \(P\) run through monic irreducible integer polynomials with \(|P(0)|=1\), degree \(d\) and total logarithmic Mahler measure
\(\mu=\sum_{P(\alpha)=0}\log^+|\alpha|\to0^+\).
Suppose the number of roots of modulus greater than one is bounded by a fixed integer \(m_0\).
The degrees tend to infinity, since for bounded degree the coefficient bounds from the root product and bounded measure would leave only finitely many polynomials.
By [Smyth's nonreciprocal bound](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions), the polynomials are eventually reciprocal.
Write \(r\) for the number of roots of modulus one.
Thus \(d-r\le2m_0\) eventually and \(r\to\infty\).

Use the [companion coordinates](Yin_C_G0319_v3.md#state) of C319 v3.
In particular \(T\) is the state matrix for the forward recurrence of \(P\), \(b\) is its last standard vector, and \(b_-,b_0,b_+\) are its projections along the spectral decomposition for moduli below, equal to and above one.
For any nonzero integral row \(\ell\) of length \(d\) and \(h\in\mathbb Z\), write
\[
  u_h^+=\ell T^h b_+,\quad u_h^-=\ell T^h b_-,\quad
  z_h=\ell T^h b_0,\qquad
  a_h=u_h^++u_h^-+z_h=\ell T^h b\in\mathbb Z.
\]
Integrality for negative times uses the unit constant term.
Put \(f(t)=1-\cos(2\pi t)\) and \(\operatorname{sinc}(t)=\sin(\pi t)/(\pi t)\) with value one at zero.
For an integer \(j\) define
\[
       D_j=\sum_{h<j}f(u_h^+)+\sum_{h\ge j}f(u_h^-),\qquad
       V_j=\prod_{h=j}^{j+r-1}|\operatorname{sinc}(z_h)|^2.            \tag{1}
\]
The two tails converge by exponential decay.

**Proposition.**
For any integer intervals \(I\) of length \(L\) with
\[
                 \mu L\to\infty,\qquad r/L\to0,
\]
and all choices of \(\ell\) as above, one has
\[
                 \frac1L\sum_{j\in I}V_j\exp(-\mu D_j/2)\to0 .        \tag{2}
\]
In particular no choice of block length and integral character can produce a strictly positive limiting excess over the correction term in [C319 v3, (13)](Yin_C_G0319_v3.md#test) under the bounded exterior count hypothesis.
This includes the Salem case.
The proof of (2) uses no pressure bound.
The [control without the boundary](#control) shows the exponential term alone can be made arbitrarily close to one throughout any finite interval.

<a id="escape"></a>
## Recovering real size from an initial modular cost

We first prove a uniform assertion about exponential sums.
Here \(\mu\to0^+\) can be any parameter.
Consider real sequences
\[
           w_h=\sum_{i=1}^{m} c_i\beta_i^h,\qquad h\in\mathbb Z ,
\]
where \(m\le m_0\), the \(\beta_i\) are distinct, the pairs of coefficients and bases are closed under conjugation, and \(0<\log|\beta_i|\le\mu\).
For a fixed \(C>0\), assume
\[
                         \mu\sum_{h\le H} f(w_h)\le C .               \tag{3}
\]
Then whenever \(\mu(H-h_*)\to\infty\), we have \(w_{h_*}\to0\) as real numbers.
In particular if \(\mu q\to\infty\), then \(\sup_{h\le H-q}|w_h|\to0\), by selecting a violating index otherwise.
There is no bound on the coefficients, separation of the angles or positive lower bound on the relative depths.

Suppose the assertion fails.
After extraction fix \(0<\epsilon<1/4\) with \(|w_{h_*}|\ge\epsilon\).
At each input the sequence tends to zero at negative infinity.
Translate the first index at which its modulus reaches \(\epsilon\) to zero, absorbing the shift into the coefficients.
Now \(|w_h|<\epsilon\) for \(h<0\), \(|w_0|\ge\epsilon\) and the translated endpoint \(H\) satisfies \(\mu H\to\infty\).
In particular
\[
                   \mu\sum_{h<0}|w_h|^2\le C/8                      \tag{4}
\]
by \(1-\cos(2\pi t)\ge8t^2\) for \(|t|\le1/2\).

<a id="limit"></a>
## The limit on both sides of the first crossing

We adapt the [fast angles](Yin_C_G0933_v90.md#fast) and [basis for merging exponents](Yin_C_G0933_v90.md#modes) of C933 v90.
Here we must keep all bases at the outset, even if \(\log|\beta_i|/\mu\to0\).
We give the details of the extension.

After extraction assume the count and conjugation involution are fixed.
Write \(\beta_i=\exp(\mu l_i)e(\theta_i)\) with \(e(t)=\exp(2\pi i t)\), \(0<l_i\le1\) and \(\theta_i\in\mathbb T=\mathbb R/\mathbb Z\).
Take limits \(l_i\to\lambda_i\).
For every \(v\in\mathbb Z^m\) take diagonal limits of the centered representative of \(v\cdot\theta\) divided by \(\mu\) in the extended real line.
The vectors with finite limit form a subgroup \(\Gamma\), since for each fixed pair of finite limits addition eventually has no wrapping.
Write these limits as \(v\cdot\omega\) on \(\Gamma\), extending the additive functional first to its rational span and then to a rational basis of the ambient space.
Antisymmetrize \(\omega\) under conjugation of the indices, which negates the limits.
The adjusted angles \(\phi_i=\theta_i-\mu\omega_i\) satisfy
\[
        \|v\cdot\phi\|_{\mathbb T}=o(\mu)\quad(v\in\Gamma),\qquad
        \|v\cdot\phi\|_{\mathbb T}/\mu\to\infty\quad(v\notin\Gamma).
\]
Make \(\phi_i\) identical for indices whose coordinate vectors differ by a member of \(\Gamma\), changing each by \(o(\mu)\).
Use opposite angles on conjugate classes and, for a class fixed by conjugation, the nearer of zero and \(1/2\), which is at distance \(o(\mu)\) since \(2\phi_i=o(\mu)\) modulo one.
These changes preserve both estimates.
Thus \(\theta_i=\phi_i+\mu\omega'_i\) modulo one with \(\omega'_i\to\omega_i\) and conjugate indices having opposite corrections.

Let \(G=\{g\in\mathbb T^m:v\cdot g=0\text{ for all }v\in\Gamma\}\) with Haar probability \(dg\), and \(\chi_i(g)=e(g_i)\).
For a compact interval \([a,b']\) and continuous \(F\) on its product with \(\mathbb T^m\),
\[
  \mu\sum_{a\le\mu h<b'} F(\mu h,h\phi)
                \longrightarrow\int_a^{b'}\int_G F(t,g)\,dg\,dt .    \tag{5}
\]
Indeed the proof of [C933 v90, (4)](Yin_C_G0933_v90.md#fast) uses only the two estimates on the angles.
For \(v\in\Gamma\) the character tends uniformly to one on the indicated time interval.
For all other fixed characters the geometric sum over any subinterval times \(\mu\) is at most \(\mu/(2\|v\cdot\phi\|_{\mathbb T})\) in modulus.
These are also the character integrals on \(G\), by the argument there, which uses [compact weak convergence](../audits/literature/Wal18/Yin_U001.md#wal18-u001) and [trigonometric approximation](../audits/literature/Tao10/Yin_U001.md#fejer-rate).
Continuous time weights follow by step approximation, including on negative time intervals.
In particular \(\chi_i=\chi_j\) exactly on the angle classes chosen above.

Group the terms further by the pair \((\chi_i,\eta_i)\), \(\eta_i=\lambda_i+2\pi\mathrm i\omega_i\), and use a subscript \(B\) for such a group.
Within it list the relative exponents \(l_i+2\pi\mathrm i\omega'_i\) as \(\xi_0,\ldots,\xi_{m_B-1}\), all converging to \(\eta_B\).
Use the functions
\[
      E_{B,0}(t)=\exp(\xi_0t),\qquad
      E_{B,j}(t)=j\int_0^t\exp(\xi_j(t-s))E_{B,j-1}(s)\,ds .
\]
They converge uniformly on compact intervals to \(t^j\exp(\eta_B t)\) by induction.
The relative exponents at each finite stage are distinct within the group since the original bases were distinct and the adjusted angle is common.
Integration shows that each function is a linear combination of the exponentials from its group.
These facts use no lower bound for \(\lambda_i\).

For every \(B,j\) consider the complex columns \(e(h\phi_B)E_{B,j}(\mu h)\) on \(-1\le\mu h<0\), with squared norm weighted by \(\mu\).
By (5) their Gram matrix tends to the Gram matrix of
\(\chi_B(g)t^j\exp(\eta_B t)\) on \([-1,0]\times G\).
This matrix is positive definite.
Distinct characters are orthogonal, and for each character the indicated polynomials times exponentials are linearly independent on every interval.
Indeed powers of differentiation minus the appropriate exponent kill all terms of one exponent and act invertibly on the polynomial coefficients at the other exponents.
Isolating each exponent this way proves independence.

Consequently the finite columns are independent eventually.
They are combinations of the \(m\) original exponential columns and there are exactly \(m\) of them.
They thus give a basis for that span, with the change of coefficients valid on every integer time since the combinations were identities of functions.
By (4) and the uniform positive Gram bound, the coordinates of \(w\) in these bases are bounded.
Pass to a further subsequence where they converge to \(x_{B,j}\).
Then, uniformly for \(\mu h\) in each fixed compact interval,
\[
   w_h=F(\mu h,h\phi)+o(1),\qquad
   F(t,g)=\sum_{B,j}x_{B,j}\chi_B(g)t^j\exp(\eta_B t).                \tag{6}
\]
In particular \(|F(0,0)|\ge\epsilon\).
Since \(w_h\) is real, (5) applied to the square of the imaginary part gives reality of \(F\) on \(\mathbb R\times G\).
Indeed the function is continuous and Haar probability has full support on \(G\), as finitely many translates of any nonempty relatively open set cover \(G\) by compactness.

<a id="divergence"></a>
## Excluding all limiting depths

The bounds (3) and (4), the real part of (6), and (5) on successively larger compact intervals imply
\[
  \int_G\int_{-\infty}^{0}|F(t,g)|^2\,dt\,dg\le C/8,\qquad
  \int_G\int_{0}^{\infty} f(F(t,g))\,dt\,dg\le C .                     \tag{7}
\]
The translated endpoint tends to positive infinity in scaled time.
The integrands are nonnegative, so the passage to the two half-lines and the order of integration are valid by [Tonelli's theorem](../audits/literature/Tao11/Yin_U001.md#fubini) and increasing limits.
Choose \(g\) for which both inner integrals are finite and \(F(0,g)\ne0\), possible by continuity at \(g=0\) and full support.
Write \(F(t,g)=\sum_\eta p_\eta(t)\exp(\eta t)\) for distinct exponents with nonzero polynomial coefficients, \(\Re\eta\ge0\).

On any unit interval starting at an integer \(a\), the coefficient for the exponent \(\eta\) after shifting to \([0,1]\) is the polynomial \(\exp(\eta a)p_\eta(t+a)\).
If \(\Re\eta=0\), its leading coefficient has constant positive modulus.
By the positive Gram bound on the fixed family of functions \(t^j\exp(\eta t)\) on \([0,1]\), the integral of the square over each negative unit interval is then bounded below by a fixed positive number.
This contradicts the first integral.
Thus every surviving exponent has strictly positive real part.

Now the maximum modulus of the translated coefficients tends to infinity as \(a\to+\infty\), by the leading coefficient of any surviving polynomial.
The [unit interval oscillation argument of C933 v90](Yin_C_G0933_v90.md#oscillation) gives
\[
                     \int_a^{a+1} e(F(t,g))\,dt\to0 .
\]
Indeed on any subsequence divide the translated function by this maximum and choose a convergent subsequence of the coefficient vectors.
The functions and their first two derivatives converge uniformly on \([0,1]\).
The real limit is nonconstant because the coefficient vector is nonzero and the earlier independence proof also allows the constant function.
The derivative of the analytic limit has finitely many zeros on the compact interval.
Outside neighborhoods of arbitrarily small total length about them, the normalized derivatives have a positive lower bound in absolute value and the second derivatives are bounded.
Integration by parts on the finitely many complementary intervals makes the original integrals there tend to zero.
This proves the assertion and forces the integral of \(f(F)\) on positive unit intervals to tend to one, contradicting (7).
This completes the proof of real recovery from (3).

<a id="integer"></a>
## The constraint of consecutive integer observations

We now prove (2).
It suffices for each fixed \(0<\delta<1\) to show that the set
\[
                \mathcal A=\{j\in I: V_j\exp(-\mu D_j/2)\ge\delta\}
\]
has size \(o(L)\).
Suppose it is nonempty and write \(l=\min\mathcal A,\ k=\max\mathcal A\).
As \(V_j\le1\), we have
\[
       \mu\sum_{h<k} f(u_h^+)\le2\log(1/\delta),\qquad
       \mu\sum_{h\ge l}f(u_h^-)\le2\log(1/\delta).                    \tag{8}
\]
Choose integers \(q\) with \(q=o(L)\) and \(\mu q\to\infty\), for instance \(\lceil\sqrt{L/\mu}\rceil\).
The [real recovery assertion](#escape) with endpoint \(k-1\) gives \(\sup_{h\le k-1-q}|u_h^+|\to0\).
For \(u_h^-\) reverse the indices and use the endpoint \(-l\), obtaining \(\sup_{h\ge l+q}|u_h^-|\to0\).
These applications are valid by diagonalization and reciprocity, since the expanding roots and inverses of contracting roots have at most \(m_0\) entries apiece and logarithmic moduli at most \(\mu\).

Discard the \(O(q+r+1)\) indices within \(q+r\) places of the two ends of \([l,k]\).
For every remaining \(j\in\mathcal A\) and every \(j\le h<j+r\) we have
\[
        z_h=a_h+o(1),\qquad
                       |\operatorname{sinc}(z_h)|\ge\sqrt\delta.
\]
The error is uniform and the second inequality follows from \(V_j\ge\delta\), since every factor has modulus at most one.
If \(a_h\ne0\), then \(|z_h|\ge1-o(1)\) and
\(|\sin(\pi z_h)|\le\pi|z_h-a_h|=o(1)\), a contradiction.
Thus the integer sequence \(a_h\) vanishes on the whole interval \([j,j+r-1]\).

There cannot be \(d\) successive zeros of \(a_h\).
Indeed \(b,Tb,\ldots,T^{d-1}b\) are a basis and every integer power of \(T\) is invertible.
Consequently any run of consecutive or overlapping zero intervals of length \(r\) covers at most \(d-1\) positions.
Each connected component of their union on the integer line has at most \(d-r\le2m_0\) starting positions and at least \(r\) indices.
There are at most \((L+r)/r\) components.
It follows that \(|\mathcal A|\le O(q+r+1)+2m_0(L+r)/r=o(L)\).
This proves (2).

<a id="application"></a>
## The correction test

In [C319 v3, (11)](Yin_C_G0319_v3.md#test), at a time \(0\le j<L,\ j\le L-r\), put \(h=j-1-i\).
For \(h<0\), \(H_{ji}=-u_h^+\).
For \(0\le h<j\), \(H_{ji}=u_h^-+z_h=a_h-u_h^+\).
For \(h\ge j\), \(H_{ji}=u_h^-\).
Since \(f\) is even and periodic of period one, \(T_j=D_j\).
The factors from \(\ell R^jD\) there are precisely the factors of \(V_j\) in reverse order, so \(J_j\le V_j\).
The loss \(E_j\) is nonnegative.

If the correction term \(r(1+\log(1+2K_L))/(L\mu)\) in (13) is at least one, a positive excess is impossible since the left side is at most one.
On the remaining inputs \(L\mu>r\).
Thus the hypotheses of (2) hold on any such infinite subsequence and the left side tends to zero.
This excludes a strictly positive limiting excess without a restriction on the growth of the character.
It concerns the lower estimate of the character in that test.
It does not replace the exact expectation in (10) by its approximation when the loss from the hyperbolic directions is large.

<a id="control"></a>
## What the boundary prevents

For fixed \(P\) with \(r>0\), any finite block length \(L\) and any \(\epsilon>0\), there is a nonzero integral row \(\ell\) for which \(D_j\le\epsilon\) and the loss \(E_j\) in C319 v3 is at most \(\epsilon\) at all the indicated times in that block.
To see this, project the row by restriction to \(E_-\oplus E_+\) and use fixed real coordinates on that space.
The restrictions of rows with entries \(0,\ldots,N\) lie in a box of side \(O_P(N)\) in dimension \(d-r\).
Partition this box into cubes of arbitrarily small fixed side.
For large \(N\) there are fewer cubes than rows since \(r>0\).
The difference of two rows in one cube has nonzero integer coefficients as a vector and arbitrarily small restriction norm \(\eta\).

For fixed \(P,L\), the sums of squares of the column norms of \(T^h b_+\) for \(h<j\) and of \(T^h b_-\) for \(h\ge j\) are bounded uniformly over the finitely many \(j\) by exponential decay at the two ends.
Hence \(D_j=O_{P,L}(\eta^2)\) using \(f(t)\le2\pi^2 t^2\).
Also \(E_j=O_{P,L}(\eta)\) by the absolute convergence of the hyperbolic column norms and the finite \(K_L\).
This proves the assertion.

In particular on any shrinking sequence in the statement one can first choose \(L\) so large that the [correction allowance](Yin_C_G0319_v3.md#rate) divided by \(\mu\) tends to zero, then choose such rows with \(\epsilon\to0\).
Omitting the uniform boundary factors would make the proposed lower estimate tend to one.
Keeping them makes it tend to zero.
This identifies a failure of that particular construction on a branch the unrestricted problem must address.
It proves neither existence nor nonexistence of such shrinking inputs.

## Assessment history

### Decision neutral-boundary

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:04 |
| status | proved |
| reason | I accept the proof after R2267. The first crossing fixes an amplitude before taking the limit, and the negative half-line rules out zero limiting real parts. On the surviving modes the positive half-line gives the contradiction. Consecutive integer observations then eliminate the proposed positive excess for bounded exterior count. This conclusion concerns the lower estimate in v3, not the exact expectation when its error is large. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C319 v4](#statement) | The joint limit for varying rows and intervals with boundedly many expanding roots, including the Salem case. |
| argument | [Real recovery](#escape) | The first crossing and uniform assertion for bounded exponential sums. |
| argument | [Colliding frequencies](#limit) | Limiting modes, independence and normalization. |
| argument | [Two half-lines](#divergence) | Elimination of vanishing depths and the remaining exponential polynomials. |
| argument | [Consecutive zeros](#integer) | The two real tails force zeros at the good times. |
| argument | [Comparison](#application) | Substitution into the stationary lower estimate. |
| argument | [Without the boundary](#control) | Small hyperbolic costs are possible at every fixed length. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Eventual reciprocity. |
| dependency | [C319 v3](Yin_C_G0319_v3.md#state) | The companion basis and decomposition. |
| dependency | [C933 v90](Yin_C_G0933_v90.md#fast) | The fast angular average. |
| dependency | [C933 v90](Yin_C_G0933_v90.md#modes) | Confluent functions on compact intervals. |
| dependency | [Wal18](../audits/literature/Wal18/Yin_U001.md#wal18-u001) | Compactness of probabilities at the scope used in the fast average. |
| dependency | [Tao10](../audits/literature/Tao10/Yin_U001.md#fejer-rate) | Qualitative trigonometric approximation. |
| dependency | [Tao11](../audits/literature/Tao11/Yin_U001.md#fubini) | Nonnegative integration. |
| dependency | [C933 v90](Yin_C_G0933_v90.md#oscillation) | Oscillation after translation and normalization. |
| dependency | [C319 v3](Yin_C_G0319_v3.md#test) | The expression in the stationary comparison. |
| dependency | [C319 v3](Yin_C_G0319_v3.md#rate) | The upper allowance for the correction. |
| review | [R2267](../audits/reviews/Yin_R_G2267_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-neutral-boundary)
