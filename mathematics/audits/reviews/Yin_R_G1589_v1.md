---
author: Yin
---

# Independent whole-proof review of exceptional depths for the rotated difference without tightness

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of [C0917 v60](../../claims/Yin_C_G0917_v60.md#statement) for the stated alternative, (1) with both hypotheses on every limit, and (2) with the strict cutoff, including the arithmetic example.**
I found no mathematical gap in the deduction at this scope.
I read the last example on line 44 with the nonatomicity requirement of line 40.
The density condition by itself only excludes arc domination.

At 2026-12-13T01:06 UTC I reached this finding as an independent Codex reviewer for Yin, the human record author.
I took no part in proposing, developing or repairing the proof and received no proposer discussion or defense.
I read the fixed text and mathematical inputs, checked the dependency premises and formed my findings before consulting the corresponding project reviews.
This finding covers lines 1–295 of the 20,587-byte working text with SHA-256 B65D845D3780EC0BBF6D3B5521FCC24BAD487E175509E65BE297109900DC3455.
It selects no Claim or Task decision.

**The prerequisite on v59 is satisfied.**
The [selected v59 decision](../../claims/Yin_C_G0917_v59.md#decision-first-failure-at-smaller-scale) of 2026-12-13T01:04 UTC marks the claim proved and selects [R1588](Yin_R_G1588_v1.md#finding).
The first 18,326 bytes of v59, lines 1–256 before the appended assessment, retain the independently reviewed SHA-256 A14990819ADCD9EEDE3E1DA4429C478C059051E5AE7003563459DA9F043CDDC1.
I checked the use of both alternatives, the exact translation and the limits of the clearing bounds against that proof.
I rely on R1588 for the full existence argument, including the modified rank inductions and entropy collision.
Without resolved support for those same conclusions, v60 would remain conditional and could not be adopted as proved.
A changed argument or weaker version of that premise would require rechecking the affected interfaces.

### From the corrected difference to the scale alternative (lines 10–97)

The [v51 hypotheses](../../claims/Yin_C_G0917_v51.md#statement) match the entire conjugate list, the dyadic powers and the two independent corrections.
The house of each input is greater than one since \(\mu_i>0\).
Within a power, equality up to sign would give a collision after squaring, contrary to preservation of degree.
Across powers an equality up to sign would give equal conjugacy orbits after squaring with distinct houses.
Thus the signed centers are distinct, and the largest upper bases survive every cyclotomic correction.
The differences are nonzero integral polynomials of nonnegative logarithmic measure.
Corrections within one of each infimum cost at most \(C_0 a_i\) on the chosen bounded subsequence.

Writing \(a=a_i\), the [dyadic extraction](../../claims/Yin_C_G0917_v22.md#power) uses \(F_a/F_{2a}\in1+2az\mathbb Z[[z]]\).
The binomial expansion is integral at two by \(v_2(j!)\le j\), and the root recursion divides by a unit at every odd prime.
For the resulting root \(G_a\), the corrected root is \((A/B)G_a(-z)/G_a(z)\).
Successive removal of binomials gives integral \(e_n\), infinitely many nonzero by the surviving divisor.
The positive centers are \(Z_\beta,-W_\beta\) and the negative centers are \(-Z_\beta,W_\beta\), where \(W_\beta=\beta^{-a}\).
The two depths are \(u_\beta,u_\beta/2\), so the total over occurrences is \(6a\mu_i\), whereas \(\sum_\beta u_\beta=2a\mu_i\le M_0/3\).

In [v29 (A)](../../claims/Yin_C_G0917_v29.md#bounds) the power parameter is \(a\), the measure budget is \(M_0\) and \(\Lambda=e^{M_0}\).
The common deletion \(k_0\) precedes the choice of any fixed rank \(T>k_0\).
The nonempty list at rank \(k_0+1\) gives \(D_i\ge1/(10M_0)>1\) eventually.
At rank \(T\), \(J_T\le10M_0n_T/\log a_i\) and \(n_T-N_i<C_TJ_T\), so \(n_T\le2N_i\) eventually.
This gives \(n_T-N_i=O_T(D_i)\) without using the minimum with the exterior count.
The horizon satisfies \(m_i/D_i\ge\sqrt{\log a_i}-1/D_i\) and \(m_i/N_i\le1/\sqrt{\log a_i}\).

At the fixed rank the [v28 interpolation](../../claims/Yin_C_G0917_v28.md#reflection) applies since \(k_0+1\le a_i/\log(2+\log(2+a_i))\) eventually.
The bounded earlier columns strictly below \(N_i\) are removed for the Taylor witness.
No second harmonic of a retained index occurs below \(N_i+m_i\).
At each fixed \(0<\alpha<1\), omitted depths cost at most \(2M_0 a_i^{\alpha(1+m_i/N_i)-1}=o(1)\).
The multiplier \(n/N_i\) after shifting gives exactly \(1+j/N_i\).
Conjugation preserves signs and the cutoff.
The smoothed kernel has bounded integral norm and each Blaschke logarithmic derivative costs \(1/(a_iN_i)\).
Thus [v51 (2)](../../claims/Yin_C_G0917_v51.md#witness) gives real entries, bounded numerator Hardy norm, \(|B_{*,i}(0)|\ge e^{-M_0}\), at most \(M_0D_i/\alpha\) factors and pole sum at most \(M_0\).
For the angular witness one instead uses the columns through \(N_i\), interpolating the exterior sum there.
Neither use requires the powering hypothesis of v34 or tightness.

Fix \(\alpha=1/2\), so the factor bound is \(2M_0D_i\).
For the resulting \(H\), choose a fixed integer \(T>k_0+2(1+H)e^{26H}\), then \(C\ge1\) large enough for strict inclusion \(n_T-N_i<CD_i\).
There are \(T-k_0\) occupied entries including \(j=0\), each of absolute value at least one.
This proves the strict length hypothesis of v59.
For a constant denominator this threshold agrees with [v40](../../claims/Yin_C_G0917_v40.md#length), where distinct integer frequencies and the single-period bound give \(\log((n+2)/2)\le26H\) for \(n\) terms, each coefficient bounded by \(H\).
The extraction preserves the specified circle limit.

### What survives at the two scales (lines 89–122)

The [v59 pair](../../claims/Yin_C_G0917_v59.md#statement) is fixed, nonzero, rationally coprime and integral.
Eventual strict signs give order preservation on each finite support and its differences, ordinary specializations of degree \(O(R_i)\) and a nondecreasing \(\lambda\).
The denominator constant is \(\pm1\).
The zero face has logarithmic Mahler measure zero by divisibility, additivity and nonnegativity in the kernel Laurent ring, with Haar restriction onto the kernel torus.
In particular \(m(Q')>0\) excludes a constant denominator and excludes all weights being zero.

Use \(h_i,N_i'=N_i+l_i,R_i\) in [v37](../../claims/Yin_C_G0917_v37.md#statement).
Since \(0\le l_i<m_i=o(N_i)\), one has
\[
  \frac{N_i'}{N_i}\to1,\qquad
  t_i=\frac{N_i'}{R_i}\ge\log a_i\to\infty,\qquad
  \rho_i'=\frac{\log a_i}{t_i}=\frac{R_i}{D_i}\frac{N_i}{N_i'}\to\rho.
\]
Also \(h_i/R_i\to\infty\), and \(\partial\) preserves the congruence ideal.
The holomorphic bounds in v59 suffice for the residual and first moment even for bounded \(R_i\).
The phases converge in law to Haar since every fixed nontrivial Fourier mode eventually has zero mean.
Along converging phases the finite sums converge locally uniformly.

For a real test \(\phi\) and imaginary weight \(\psi\) as in v60, the plane logarithm at an order \(k\) zero contributes \(2\pi k\).
The separating circle coordinate in [v37](../../claims/Yin_C_G0917_v37.md#means) retains a coefficient of modulus one and bounded degree on any bounded real interval, including across zero.
The centered root logarithms have uniformly bounded square integrals there.
This gives continuity by truncation and permits Fubini.
Haar translation removes the imaginary derivative since \(\int\psi''=0\).
Thus \(\int\phi\,dU''=2\pi\int X_f\,d\chi\) on the real line, extending to Borel sets by local majorants and increasing approximation.
Reciprocity adds an affine term under \(v\mapsto-v\), so \(U''\) is symmetric.
The positive-ray first moment is \(m(Q')-m(Q'_0)=m(Q')>0\) by [v37 (9)](../../claims/Yin_C_G0917_v37.md#mass), regardless of a possible atom at zero.

* For \(R_i=D_i\) take the untranslated choice of v59 part 3.
  The absolute quotient integral is finite.
  A zero on the imaginary axis would give a nonintegrable pole on a bounded segment by simultaneous coprimality almost surely, contradicting Haar averaging over countably many such segments.
  For a rectangle with real maximum \(v_+<1\) and positive real minimum, any fixed \(v_+<\alpha<1\) leaves all scaled poles at depth at least \(\alpha\).
  The same \(K_i,N_i,m_i\) work, so agreement modulo \(z^{h_i}\) persists for this witness and [v37 part 1](../../claims/Yin_C_G0917_v37.md#exclusion) excludes the open strip.
  If there were no mass above one, countably many depth intervals and imaginary weights positive on increasing segments would exclude every zero above one almost surely.
  Every positive pole would then have real part one.
  All hypotheses of [v36 part 2](../../claims/Yin_C_G0917_v36.md#statement) hold, including the strict measure bound, forcing \(Q'=\pm1\), a contradiction.
* For \(R_i=o(D_i)\), strict positivity of the first moment already proves (3).
  The lower cutoff in scaled depths is \(\alpha R_i/D_i\to0\) for each fixed \(\alpha\).
  The original Taylor data remain common to these cutoffs, but they give no fixed positive strip here.
  The translated clearing factors need only be bounded with constants bounded away from zero.
  Neither an \(O(R_i)\) Blaschke degree bound nor boundary integrability nor exclusion of axis zeros is available from this comparison.
  No cutoff tending to one or equal to one is required.

### Signed poles at the translated orders (lines 124–170)

Equation (5) of v59 divides the subtracted germ by \(z^{l_i}(1+l_i/N_i)\).
The product rule gives this scalar exactly, including under successive translations.
Every subtraction is holomorphic on the open disk, and the shifted germ is regular at zero by agreement below \(l_i\).
Away from zero the divisor is a local unit.
Clearing a rational subtraction with denominator \(W\) in [v59](../../claims/Yin_C_G0917_v59.md#translations) multiplies the old factor by \(W^2\), with no interior zeros added.
The derivative cost is controlled by the bounded coefficient lengths and degrees \(O(m_i)\) divided by a parameter at least \(N_i\).
Removing the vanishing monomial preserves the Hardy norm by radial means.
Even for a clearing factor with extra zeros, each retained center is an actual simple pole by distinctness and the nonzero signed residue, so its lift must be a zero of that factor.

For the sequences of lines 132–134, division by \(b_i^*q_i^2\) is uniform on the chosen boundary, giving convergence of \(F_i^\circ\) there.
One can take radius less than both \(\pi/2\) and \((\Re s_0-\rho)/3\) and avoid all other limiting zeros.
Rouché on concentric disks bounds the lift count and forces all these lifts towards \(s_0\).
The map has nonzero derivative and period \(2\pi\mathrm i R_i\), so the small disk sees at most one copy per occurrence.
Since \(-z_i D_l'(z_i)/D_l(z_i)=R_i\partial_s\log D_l(z_i)\), the translated multiplier is exactly
\[
   \frac{R_i z_i^{-N_i-l_i}}{a_iN_i(1+l_i/N_i)}
      =\frac{\exp(t_i s-\mathrm iN_i'\theta)}{a_i t_i}.
\]
This verifies both signs and the holomorphic remainder in (4).
The ratio \(N_i'/N_i\to1\) would not justify dropping \(l_i\) in the exponential.

After multiplication by the inverse multiplier and \(s^j\), residues bound each fixed signed power sum by \(O_j(t_i e^{-t_i(v_--\rho_i')})=O_j(\Delta_i)\).
The integer difference at \(j=0\) vanishes eventually.
Pass to constant common degree \(m\), possibly zero.
For monic coefficients \(c_j\) and power sums \(S_j\), \(j c_j=-\sum_{k=1}^j c_{j-k}S_k\) with \(c_0=1\).
Bounded roots give coefficient differences \(O(\Delta_i)\) inductively.
The limiting negative polynomial is separated from zero on the boundary, so \(H_i,H_i'=O(\Delta_i)\) there.
Linearizing \(H_i'/(1+H_i)\) costs
\[
 O\left(\frac{e^{t_i v_+}\Delta_i^2}{a_it_i}\right)
   =O\left(t_i e^{t_i(\rho_i'+v_+-2v_-)}\right)=o(1).
\]
Both exponent margins are strict and give no comparison on the transition itself.

The finite inverse of \(1+\partial_s/t_i\) on polynomials gives bounded \(g_i\to(s-s_0)^mf\).
Integration by parts against \(L_i'/t_i-L_i\) leaves \(-C_i^-f L_i\) under the integral, holomorphic because \(C_i^-H_i=C_i^+-C_i^-\).
The original holomorphic remainder integrates to zero and the uniform error tends to zero.
If the limiting order were \(k>m\), choosing \(f=(s-s_0)^{k-m-1}\) would detect its nonzero highest principal coefficient.
Thus the number of negative lifts alone bounds the full order, including for repeated factors of \(Q'\).

### Counting without tightness (lines 175–243)

Extract \(\pi(R_i)\to r_0\) and a limit of \(\eta_i'\) on \([0,\infty]\) without changing \(\Xi\).
The mass bound \(M_0/3\) suffices on compact metric spaces, by extracting total masses and normalizing for a positive limit.
For \(f\ge0\) continuous on the circle, multiply \(f\circ\pi\) by a compact interior cutoff between zero and one.
The result extends continuously by zero to both endpoints.
Its integral is bounded by the translate of \(\Xi_i\) tested against \(f\), since \(\pi(R_i u)=\pi(R_i)+\pi(u)\).
The translated tests converge uniformly.
Passing to the limit and then increasing the cutoffs proves (5) with \(\eta^\circ\).
This gives no projection of an endpoint atom.

For the rectangle \(J\), \(N_i v_l/\log a_i\ge v_- D_i/R_i\).
Take \(0<\epsilon\le1\) with \(v_->(1+\epsilon)R_i/D_i\) eventually, possible also when \(\rho=0\).
Thus all lifts in the test exceed the **original** threshold and belong to the list retained at \(1/2\).
A negative upper lift requires a half-turn to see \(Z_\beta\).
Squaring the center of a negative lower lift doubles both the depth and the bound on angular error, so the chosen aperture \(\max(1,T_0/(2\pi v_-))\) suffices in both cases.
Requiring \(x,x+1/2,2x\in G_A\) costs \(O(1/A)\), by the weak maximal estimate and the sum of \(1/(A(3/2)^j)\).
The set \(I_i\) consists of all starts with some witnessing angle and is fixed before averaging.

I checked the [v51 matching](../../claims/Yin_C_G0917_v51.md#matching) at these parameters.
Its contour uses \(\mathcal W\) with the original \(N_i\).
For \(A_j=A(3/2)^j\), \(r_j=a_i^{-2\delta}4^{-j}\), the relative diameter bound is \(O(A_jr_j)\), summable in \(j\) with sum \(O_A(a_i^{-2\delta})\).
In the signed count with \(y\ge(1+\epsilon/2)2^j\log a_i\), the loss \(A_j\log(2/r_j)/y\) is \(O(A(3/4)^j(\delta+(1+j)/\log a_i))\).
One small fixed \(\delta>0\) and then large \(i\) suffice for the integer count to vanish uniformly.
Common bijections within balanced components give injection at each fixed stopping step.
A stop pairs with a different upper label and meets the required \(a_i^{-\delta}u_\beta\) bound.
A continuation squares a lower center, so multiplying the successive depth ratios gives \(u_{\rm end}=2^j u_{\rm start}(1+O_A(a_i^{-2\delta}))\) uniformly.
The errors preserve the angular and depth margins, and the bounded total depth forces termination.
No injectivity across different stopping steps is presumed.

For the translated Taylor witness, clearing the derivative congruence by \((Q_i')^2\) costs \(O(R_i/N_i')\) for the differentiated polynomials.
The remaining analytic error vanishes to order at least \(h_i\) with bounded Hardy norm.
The [v37 residual estimate](../../claims/Yin_C_G0917_v37.md#residual) is therefore \(O(e^{-v h_i/R_i}+R_i/N_i')\) in mean at real part \(v>0\).
Disk averaging on a slightly larger compact set makes the expected supremum on \(J\) tend to zero.
Discarding residuals above a slowly vanishing threshold costs \(o(1)\).
For \(\|B_i^\circ\|_\infty\le D_*\), \(D_*\ge1\), and \(|B_i^\circ(0)|\ge c_*>0\), centered Jensen at radius \(e^{-1/R_i}\) bounds the remaining exclusion by
\[
  \Pr\{|b_i^*(1)|<\epsilon_0\}\le
       \frac{\log(D_*/c_*)}{\log(D_*/\epsilon_0)}.
\]
Cauchy estimates and extraction give a holomorphic limit nonzero at one.
This uses no inner property of the translated factors.

At a good limiting phase with \(X_f>u\), the finitely many positive-weight zeros admit disjoint disks in \(J\) whose minima of \(f\) times orders still sum to more than \(u\).
Along any contrary sequence of retained angles, extract the clearing limit first and then choose these disks.
The signed order bound forces \(Y_{i,f}^I>u\) eventually on that extraction.
Thus there is a neighborhood with an eventual index for each such phase.
Increasing unions by that index allow the open-set lower bound for the unconditioned phase laws, subtracting only the discarded probabilities.
The exceptional characters are null by [v36](../../claims/Yin_C_G0917_v36.md#coprime).
Let \(\epsilon_0\downarrow0\) and integrate over \(0\le u\le L\) by Fatou.
This proves the truncation with loss \(O(L/A)\), without independence of the angle events or control of the discarded expectations.

The imaginary coordinates \(R_i(\theta-\arg z_l+2\pi n)\) tile the real line as \(\theta\) runs through a period and \(n\) varies.
The mean weight is \(1/(2\pi R_i)\) even at bounded scale.
The zero formula cancels \(2\pi\), leaving the two terms in \(g(v)=\phi(v)+\phi(v/2)\) with factor \(1/R_i\).
At step \(j\), a nonzero test or its perturbed counterpart requires a terminal depth of at least \(c_g2^j/R_i\) for some \(c_g>0\).
The mass bound gives \(O_g(2^{-j}R_i)\) such endpoints.
Thus uniform continuity gives normalized error \(o(1)\) for fixed \(j\), and the entire step costs \(O_g(2^{-j})\) uniformly for large \(i\).
The one exponent fixed above ensures eventual inclusion in \(E_i^*\) for all these steps.

For each fixed \(j\), \(g(2^{-j}v)/v\) extends continuously by zero at both endpoints.
Its integral against \(\eta_i'\) equals the normalized endpoint sum.
The geometric tail permits summation after passing to these fixed-step limits, even if some mass escapes to infinity.
The upper bound is independent of \(A\).
Send \(A\to\infty\) before \(L\to\infty\).
The resulting positive test inequality extends to Borel sets since the dilated measures have summable first moments and hence locally finite sum on \((0,\infty)\).
This proves (6) and \(\eta^\circ\ne0\) by (3), with no comparison involving the exterior count.
For \(v\,d\sigma=d\eta^\circ\), weighting a dilation by \(v\) multiplies the pushed mass by its scale.
Projection removes every dyadic shift.
Hence \(\sum_{j\ge0}(2^{-j}+2^{-j-1})=3\) gives (7) with the sign of the translation in (5).

### Variation, reflection and the mass at a fixed real part (lines 248–277)

Normalize each absolutely irreducible factor \(H=\sum a_\gamma X^\gamma\) with least exponent zero and initial coefficient one.
Write \(\tau\) for its greatest exponent and \(b=a_\tau\).
First consider \(w=\lambda(\tau)>0\).
The weighted derivative keeps the last term and loses the initial term, so its ordered exponent range is shorter.
It cannot be divisible by \(H\).
The complex coprimality lemma applies on the whole plane, giving simultaneous simplicity almost surely for this factor.
Both extreme weight sums are nonzero almost surely.
A zero-free restriction would have an entire logarithm with real part bounded above by \(C+w|s|\).
As in [v36](../../claims/Yin_C_G0917_v36.md#reflection), Fourier coefficients of the nonnegative deficit on large circles force that logarithm to be affine, impossible with slopes \(0,-w\) at the two real ends.

For a simple zero, Rouché and the contour formula give a local analytic branch in the angles.
If its real part varies, some partial derivative stays nonzero on a smaller box where the real part has fixed nonzero sign, even if the original branch crosses zero.
As in [v56](../../claims/Yin_C_G0917_v56.md#variation), the absolute real part sweeps a common interval in one coordinate with derivative bounded above and separated from zero.
Choose \(\psi\) bounded below by a positive constant on the imaginary projection of the disk.
Integration over the transverse box then yields \(\omega(B)\ge c_1|B|\) for Borel subsets of the interval, using symmetry for negative real parts.
The null set of identically zero restrictions and any atom at zero do not affect this interval.
By (3) there is a subinterval above \(\rho\) on which \(\pi\) is injective.
With lower endpoint \(a_*>0\) the derivative of \(\pi\) is at most \(1/(a_*\log 2)\).
By (7), \(\Xi\) then dominates length on a translated arc with constant at least \(c_1 a_*^2\log 2/3\), a contradiction.

Each simple branch therefore gives a fixed line \(\Re s=c\) on an open set of positive Haar measure.
For this real \(c\), the irreducible
\[
  H^{[c]}=\sum_\gamma\overline{a_\gamma}e^{-2c\lambda(\gamma)}X^{-\gamma}
\]
restricts to \(\overline{H_\chi(2c-\bar s)}\).
The common zero forces association by the complex coprimality lemma.
Comparing the unique ordered endpoints gives
\[
 H^{[c]}=dX^{-\tau}H,\qquad d=\bar b e^{-2cw},\qquad db=1,
 \qquad c=\log|b|/w .
\]
At \(c=0\) the scaling is the identity and \(|b|=1\).
There is no division by \(c\) and no need for the nonzero-line restriction used earlier in v52.
The value is unique for this factor, so almost surely all its zeros lie on this line.

Apply the full-line zero formula separately to \(H\), using its initial coefficient one for the local logarithm bound.
It shows that \(U_H''\) is supported on \(\{c\}\).
The two-end Jensen bound and the sum of absolute coefficients give
\[
 \max(0,\log|b|-wv)\le U_H(v)
      \le \log\sum_\gamma |a_\gamma|+\max(0,-wv).
\]
The two affine pieces have slopes \(-w,0\), hence \(U_H''=w\delta_c\), including at zero.
Zero-width factors contribute constant means.
Logarithmic means add over all occurrences, including repeats.

By (3) some factor has \(c>\rho\), so its last coefficient \(b\) has modulus greater than one.
One late specialization preserves all ordered supports.
The normalized factors reverse to monic divisors of the monic integral reversal up to the overall sign, making all coefficients algebraic integers.
In a finite normal closure, Galois permutes normalized factors by unique factorization, preserving their supports and widths.
Each distinct conjugate \(x\) of \(b\) thus gets a distinct occurrence.
The two-end estimate on these and every remaining factor gives \(0<m(b)\le m(Q')\le M_0\).
The nonzero integer norm has modulus below two.
Since \(b\ne0,1\) and \(e^{M_0}<2^{1/8}<5/4\) lies below the real root of \(X^3-X-1\), Smyth gives reciprocity.

Each chosen occurrence contributes \(w\delta_{u_x/w}\) to \(U''\), with coincident locations counted additively.
For positive \(u_x\), (3) gives \(u_x\ge t=w\rho\), with strict inequality for the original \(b\).
For \(t>0\) the axis exclusion rules out neutral conjugates.
Weighting at \(u_x/w>\rho\) gives exactly \(u_x\), and translating (7) by \(\pi(w)\) proves (2) with \(r=r_0+\pi(w)\).
At least one atom is forced.
For \(t=0\) the left mass is \(m(b)\), and applying (2) to its finite support bounds it by three times the atomic mass of \(\Xi\).
There is no charge required at a positive transition.

### The arithmetic example and the limits of divergence (lines 38–58 and 279–295)

Two projected locations in one coset have positive representatives in rational ratio, since an integral shift in \(\log_2\) multiplies the ratio by a power of two.
Translation preserves the number of cosets.
Hence (2) gives at most \(s\) rational classes above \(t\), and a positive transition adds at most one.
For \(t>0\) the unit has no neutral conjugates and has exactly half its roots exterior.
In [C0345 v916](../../claims/Yin_C_G0345_v916.md#statement) conjugate pairing within a class gives two injective lists and exact powers of a common algebraic unit by clearing denominators of the log ratios.
The row estimate uses the raw square floor \(1/10\) at both actual degrees and gives \(1/10\le2z^2(2+\sqrt{80}z)\) for \(z=m(b)\sqrt{\deg(b)/\ell}\) with class size \(\ell\).
At \(z=1/8\) the right side equals \((4+\sqrt5)/64<1/10\).
Thus the largest class satisfies \(\deg(b)/(2(s+1))\le\ell<64\deg(b)m(b)^2\).
This excludes \(t>0\) even at \(M_0=1/\sqrt{128(s+1)}\).

For \(t=0\), [compression](../../claims/Yin_C_G0345_v61.md#fibers) multiplies each distinct log by the common class size and preserves the total measure and reciprocal orbit.
A torsion quotient of class products would already identify the original classes.
The compressed degree \(d\) tends uniformly to infinity as \(M_0\downarrow0\), by finiteness of the integral coefficient lists at bounded degree and measure at most one.
The [multiplicative labels](../../claims/Yin_C_G0345_v264.md#labels) are inverse pairs even with neutral conjugates.
Distinct exterior roots therefore use distinct labels.
At bound one [v270](../../claims/Yin_C_G0345_v270.md#statement) gives \(O((\log(3d))^{212})\) equal blocks among \(d/2\) labels, hence each block eventually has more than four labels.
For any chosen set of at most four exterior roots we can omit an unused label in each block.
The global independence conclusion allows arbitrary representatives of the remaining labels.
A rational ratio between logs of distinct exterior places would give an integer relation between disjoint groups of roots after doubling the logs and exponentiating, using real squares and nonreal conjugate products.
This contradicts independence and leaves at most \(s\) exterior places.
The additional smallness requirement for this step is qualitative.

Failure of divergence gives a bounded subsequence and then a weak limit on the compact circle.
Singular nonatomic measures, including zero, fail the arc condition by removing a null carrier.
If \(\Xi=h\,dx+\Xi_s\) with \(\Xi_s\) singular and \(\operatorname{ess\,inf}_I h=0\) on each open arc \(I\), removing that carrier still leaves a positive-length subset of \(I\) where \(h\) is below half any proposed positive lower bound.
This proves failure of the arc condition.
Applying the sufficient criterion for (1) also requires that the singular part be atomless in every such weak limit.
For example, adding a point mass to length restricted to a positive-length nowhere dense closed set preserves this density condition while introducing an atom.
This tests the wording of line 44 and asserts no realization by arithmetic inputs.
The proof gives no divergence criterion based solely on that density condition for measures with atoms.
A single atom could supply the projected support of one exterior place if the mass bound permits it.
No realization, general exclusion of arcs, determinant upper bound or resolution of [G0001](../../tasks/Yin_T_G0001_v1.md#contract) follows.

### Evidence and source limits

I found adequate source support at the stated uses.
I checked the retained source records and the scopes identified below, accepting established results at statement and applicability depth.
The total logarithm uses Haar probability throughout, without dividing by the algebraic degree.
For the translated clearing factors the Jensen circles lie inside the disk and allow zeros on those circles.
The Rouché comparisons have strict boundary margins and Newton's recurrence is used over \(\mathbb C\).
For Fatou, nonnegative monotone limits and the product integrals I used the [source checks in R1572](Yin_R_G1572_v1.md#sources-and-limits-of-reliance) for Keh25, pp. 36–40, with each outer differential taken in its own space.
The full-line Laplacian normalization follows directly from the local logarithm calculation in v37.
The Ronkin reference there now points to §2, equation (1), as required by R1559.

The independent findings below supply earlier evidence only at their unchanged mathematical scopes.
In particular the hypotheses on tightness in the conclusions of v51 and v56 and the nonzero-line setting of v52 are not inferred for v60.
The argument uses their specified calculations with the premises verified above.
The rational-class definition used in v916 creates no dependence on v60.
I did not re-audit every upstream proof, the original external proofs or the entire Lehmer Task, and performed no proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0917 v60 statement](../../claims/Yin_C_G0917_v60.md#statement) | All hypotheses, definitions, fixed-limit quantifiers, (1)–(2), both cases of t and the examples with the line 44 qualification. |
| [Finding](#finding) | [v60 scale choice](../../claims/Yin_C_G0917_v60.md#choice) | Lines 66–122, both witnesses, strict constants, all scale substitutions, full-line formula, cutoff range and (3). |
| [Finding](#finding) | [v60 signed orders](../../claims/Yin_C_G0917_v60.md#orders) | Lines 124–170, translated (4), clearing, multiplicities, both exponential margins and polynomial tests. |
| [Finding](#finding) | [v60 weighted counts](../../claims/Yin_C_G0917_v60.md#transfer) | Lines 172–243, compactifications, (5)–(7), original matching, phase truncation, periodic normalization and summable tail. |
| [Finding](#finding) | [v60 extreme coefficient](../../claims/Yin_C_G0917_v60.md#arithmetic) | Lines 245–286, simple branches, zero-line reflection, slope jump, full orbit, (2), strict class threshold and compression. |
| [Finding](#finding) | [v60 limits](../../claims/Yin_C_G0917_v60.md#limits) | Lines 288–295, subsequence contradiction, smaller-scale boundary limitation, one-atom possibility and unrestricted scope. |
| [Finding](#finding) | [v59 scale alternative](../../claims/Yin_C_G0917_v59.md#statement) | All hypotheses, (3) and conclusions 1–3 on a further subsequence of the prescribed indices. |
| [Finding](#finding) | [v59 translation](../../claims/Yin_C_G0917_v59.md#translations) | Product rule, composition, horizon, holomorphic subtraction, norm bounds and exact pole preservation. |
| [Finding](#finding) | [v59 stopping test](../../claims/Yin_C_G0917_v59.md#stop) | Both scales, zero face, positive first moment, measure budget and reciprocity. |
| [Finding](#finding) | [v59 original scale](../../claims/Yin_C_G0917_v59.md#top) | Untranslated agreement, original Blaschke bound and Haar estimate only here. |
| [Finding](#finding) | [v59 selection](../../claims/Yin_C_G0917_v59.md#decision-first-failure-at-smaller-scale) | Selected statement, arguments and independent evidence for the unchanged premise. |
| [Finding](#finding) | [v51 data](../../claims/Yin_C_G0917_v51.md#statement) | Full powers, degree preservation, corrected infimum and exterior labels. |
| [Finding](#finding) | [v51 orders](../../claims/Yin_C_G0917_v51.md#scales) | Integral root, distinct signed list, fixed deletion and (1) relaxed to the larger scale. |
| [Finding](#finding) | [v51 witnesses](../../claims/Yin_C_G0917_v51.md#witness) | Every fixed cutoff in (0,1), common original data, (2) and the separate angular interpolation at one half. |
| [Finding](#finding) | [v51 matching](../../claims/Yin_C_G0917_v51.md#matching) | Fixed starts, weak maximal bound, balanced components and uniform exponent. |
| [Finding](#finding) | [v51 paths](../../claims/Yin_C_G0917_v51.md#iteration) | Terminal labels, injectivity at each step and uniform relative error in (5). |
| [Finding](#finding) | [v51 boundary argument](../../claims/Yin_C_G0917_v51.md#denominator) | Axis and strip exclusion only with the original-scale premises obtained here. |
| [Finding](#finding) | [v51 signed lifts](../../claims/Yin_C_G0917_v51.md#multiplicity) | Formula (9), original residues and the restriction to strict depths, checked anew after translation. |
| [Finding](#finding) | [v51 zero counts](../../claims/Yin_C_G0917_v51.md#moments) | Local logarithm control, Borel identity and symmetry, allowing an atom at zero in the new use. |
| [Finding](#finding) | [v51 rectangles](../../claims/Yin_C_G0917_v51.md#probability) | Angle maps, deterministic starts, phase neighborhoods and truncation with the new residual. |
| [Finding](#finding) | [v51 charges](../../claims/Yin_C_G0917_v51.md#charges) | All lifts, stepwise injection and uniform tail before the old tightness argument. |
| [Finding](#finding) | [v22 dyadic root](../../claims/Yin_C_G0917_v22.md#power) | Formal root at two and at odd primes, with the rotated orientation in v51. |
| [Finding](#finding) | [v25 powers](../../claims/Yin_C_G0917_v25.md#dyadic) | Integral corrected quotient, full lists and the survival of the largest bases. |
| [Finding](#finding) | [v28 interpolation](../../claims/Yin_C_G0917_v28.md#reflection) | Fixed-rank hypotheses, earlier coefficient sum and the real list through twice the endpoint. |
| [Finding](#finding) | [v29 rank estimate](../../claims/Yin_C_G0917_v29.md#bounds) | Rank-independent deletion, nonempty list and constants for each fixed rank. |
| [Finding](#finding) | [v34 contours](../../claims/Yin_C_G0917_v34.md#meromorphic) | Original angular interpolation and signed residue before any powering premise. |
| [Finding](#finding) | [v41 construction](../../claims/Yin_C_G0917_v41.md#witness) | Taylor agreement for each fixed cutoff and the two analytic bounds. |
| [Finding](#finding) | [v40 length](../../claims/Yin_C_G0917_v40.md#length) | Integer coefficient length bound in the constant denominator case. |
| [Finding](#finding) | [v37 hypotheses](../../claims/Yin_C_G0917_v37.md#statement) | Additive maps, ordinary supports, both diverging ratios, analytic bounds and rectangle-specific exclusion. |
| [Finding](#finding) | [v37 residual](../../claims/Yin_C_G0917_v37.md#residual) | Compact comparison and Jensen loss (4)–(5) for bounded clearing factors. |
| [Finding](#finding) | [v37 logarithms](../../claims/Yin_C_G0917_v37.md#means) | Separating coordinate and squared-logarithm estimates on bounded real intervals. |
| [Finding](#finding) | [v37 first moment](../../claims/Yin_C_G0917_v37.md#mass) | Plane normalization, Borel projection and endpoint calculation (8)–(9). |
| [Finding](#finding) | [v37 phases](../../claims/Yin_C_G0917_v37.md#coprime) | Haar convergence and uniform convergence on compact sets along converging phases. |
| [Finding](#finding) | [v37 strip](../../claims/Yin_C_G0917_v37.md#exclusion) | Different fixed witnesses for different rectangles. |
| [Finding](#finding) | [v37 lifts](../../claims/Yin_C_G0917_v37.md#lifts) | All periodic copies and the factor from averaging in angle. |
| [Finding](#finding) | [v37 boundary](../../claims/Yin_C_G0917_v37.md#blaschke) | Degree cost at the original scale in v59. |
| [Finding](#finding) | [v36 part 2](../../claims/Yin_C_G0917_v36.md#statement) | Ordered normalized pair, divisibility, integrability, strict window and the positive pole line. |
| [Finding](#finding) | [v36 coprimality](../../claims/Yin_C_G0917_v36.md#coprime) | Rational and complex pairs for the full plane, including a derivative and a factor reflected at zero. |
| [Finding](#finding) | [v36 extremes](../../claims/Yin_C_G0917_v36.md#means) | Jensen bounds, nonnegativity and additivity over occurrences. |
| [Finding](#finding) | [v36 zero existence](../../claims/Yin_C_G0917_v36.md#reflection) | Extreme weight sums and the entire logarithm argument for positive width. |
| [Finding](#finding) | [v56 definition](../../claims/Yin_C_G0917_v56.md#statement) | Arc domination on every Borel subset for unit circle length. |
| [Finding](#finding) | [v56 projection](../../claims/Yin_C_G0917_v56.md#projection) | Borel formula (18) and the sum of dilation weights in (19) only. |
| [Finding](#finding) | [v56 branches](../../claims/Yin_C_G0917_v56.md#variation) | Simplicity, local analytic branch, change of variables, both signs and the arc lower bound. |
| [Finding](#finding) | [v52 reflection](../../claims/Yin_C_G0917_v52.md#reflection) | Association from positive probability and both coefficient identities, checked here also at zero. |
| [Finding](#finding) | [v52 coefficients](../../claims/Yin_C_G0917_v52.md#arithmetic) | Specialization, integrality, Galois support, distinct occurrences and total measure. |
| [Finding](#finding) | [C0345 v916](../../claims/Yin_C_G0345_v916.md#statement) | Strict (3) for the reciprocal unit without neutral conjugates before compression. |
| [Finding](#finding) | [v916 constant](../../claims/Yin_C_G0345_v916.md#rows) | Bounded entries, row estimate and strict evaluation at one eighth. |
| [Finding](#finding) | [C0855 v2](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | SC17–SC20 for both nontorsion units at their actual degrees in v916. |
| [Finding](#finding) | [C0345 v61](../../claims/Yin_C_G0345_v61.md#fibers) | Torsion classes at any exterior count, preserving measure and log ratios. |
| [Finding](#finding) | [v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Compressed conjugates, inverse pairs and distinct exterior labels. |
| [Finding](#finding) | [v270 omissions](../../claims/Yin_C_G0345_v270.md#statement) | Fixed bound one at large compressed degree, growing block size and arbitrary representatives. |
| [Finding](#finding) | [v270 global relations](../../claims/Yin_C_G0345_v270.md#rank) | Independence after simultaneous omissions, including neutral labels and multiple blocks. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm, probability arclength and the monic root sum. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), centered Jensen including zeros on the circle. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 with multiplicities on disks. |
| [Finding](#finding) | [Mas12](../literature/Mas12/readme.md#newton-identity-selected-attribution) | Problem 7(a), general Newton recurrence for the signed power sums. |
| [Finding](#finding) | [Wal18](../literature/Wal18/Yin_U001.md#wal18-u001) | Proposition 7.2.4 applied after normalization on the two compact metric spaces. |
| [Finding](#finding) | [JKS24](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i), integer-period form and the constant 26 in the length threshold. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict multiplicative threshold for the selected algebraic integer. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-house) | Dim19 v1, Theorem 1 at the reciprocal minimum in v36 part 2. |
| [Finding](#finding) | [R1588 v1](Yin_R_G1588_v1.md#finding) | Whole v59 scale alternative on the specified digest, including translations and applicability at the two scales. |
| [Finding](#finding) | [R1572 v1](Yin_R_G1572_v1.md#finding) | v51 fixed ranks, interpolation, contours, paths, local formulas and source checks at their unchanged scopes. |
| [Finding](#finding) | [R1559 v1](Yin_R_G1559_v1.md#finding) | v37 phase laws, residual, pole exclusion, logarithmic means and first moment. |
| [Finding](#finding) | [R1558 v1](Yin_R_G1558_v1.md#finding) | v36 coprimality, means, reflection, arithmetic and the one-line contradiction. |
| [Finding](#finding) | [R1580 v1](Yin_R_G1580_v1.md#finding) | v56 projection weights and variation of a simple branch away from zero. |
| [Finding](#finding) | [R1575 v1](Yin_R_G1575_v1.md#finding) | v52 association and coefficient calculation on its original domain. |
| [Finding](#finding) | [R1579 v1](Yin_R_G1579_v1.md#finding) | C0345 v916 exact rational-class estimate. |
| [Finding](#finding) | [R1086 v1](Yin_R_G1086_v1.md#raw-p2-whole) | C0855 v2 raw norm floor, including the reciprocal endpoint and norm descent. |
| [Finding](#finding) | [R0562 v61](Yin_R_G0562_v61.md#four-exterior-radii) | General class-product descent only. |
| [Finding](#finding) | [R0562 v264](Yin_R_G0562_v264.md#finding) | Compressed labels and uniform block-size input. |
| [Finding](#finding) | [R0562 v268](Yin_R_G0562_v268.md#finding) | Primitive alternatives at fixed measure in v270. |
| [Finding](#finding) | [R0562 v269](Yin_R_G0562_v269.md#finding) | Separate exclusion of all three classical action types used by v270. |
| [Finding](#finding) | [R0562 v270](Yin_R_G0562_v270.md#finding) | Partition and global independence under omissions at fixed measure. |
