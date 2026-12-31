---
author: Yin
---

# Independent review of concavity in the logarithm of the circle density bound

## Finding

At 2026-12-31T01:48 UTC I found no mathematical gap in the full argument of [C1004 v25](../../claims/Yin_C_G1004_v25.md#statement), including (1), (2) and both sharp endpoint limits.
I reviewed the working file with SHA-256 `324B99CDDF9E46AC0D9295589253FCA6833F50B295B8AAB6BF816A1CF057161B`.
Sheng Yin is the human record author.
I worked as a separate AI reviewer outside proof development.
The assignment identified the fixed candidate, the points to challenge and the status of earlier work.
I formed my initial findings from the candidate and the relevant mathematical passages of C933 v227 with assessments withheld.
I then checked the selected input decision, its review at the interfaces used and the cited source evidence.
I received no earlier verdict on this candidate, proposer dialogue or defense.

### Normalization and comparison

I used finite positive Borel measures of mass \(d>0\), arbitrary real \(\mu\), probability length in radians and both signs of the Fourier index.
The radial logarithm series converges in squared norm by summability of \(j^{-2}\), and its pointwise limit off zero identifies the kernel.
Convolution against the finite measure preserves the \(L^2\) bound up to the factor \(d\), even if the potential equals \(-\infty\) at exceptional points.
The coefficient \(-1/(2|j|)\) gives \(2\Lambda f=d\nu-\sigma\), including the cancelling zero mode.
Averaging the positive Poisson kernels consequently gives \(2L_s f\le d\).

The symmetric difference form contracts under upper truncation, so the closed convex order interval bounded by \(f\) and \(\mu+d\log 2\) suffices.
It is bounded in \(L^2\), and weak lower semicontinuity follows from finite Fourier sums.
Strict convexity fixes the nonconstant modes and the positive penalty fixes the mean.
The mean excess lies in \([0,d\log 2]\) on this interval, so varying the penalty gives uniform control of the finite objectives.
Weak limit points therefore minimize at the limiting positive penalty, and convergence of the means gives continuity of \(\delta_R\).
Using each minimizer at the other penalty now gives (3).

For \(a=(f-v)_+\), the form increment is \(2\langle a,L_s(v+a)\rangle-\langle a,L_sa\rangle\).
On \(\{a>0\}\) positivity of the Poisson kernel gives \(L_s(v+a)\le L_s f\), so the increment is at most \(d\bar a\).
This bound persists for finite energy \(v\) in the limit and the positive part penalty is unchanged by raising \(v\) to \(v+a\).
On feasible functions the unconstrained functional equals \(d\) times the objective minus \(d\mu\).
The two right derivatives bound \(d\nu-2\Lambda H_b\) on smooth tests by \(b\|\phi\|_1\) in absolute value.
Extension in \(L^2\) and the two inequalities on indicators give the density, its saturation and the bounds in (4), with mass \(d\) from the zero mode.
For \(z=H_b-\tilde H\) and any admissible majorant \(\tilde H\) of density \(q\), one has \(2\Lambda z=q-p_b\le0\) on \(\{z>0\}\).
The positive part inequality gives \(\mathcal E(z_+)\le\langle z_+,\Lambda z\rangle\le0\), since \(L_s z\to\Lambda z\) in \(L^2\).
A positive constant would force saturation on the whole circle despite \(b>d\).
The continuous representatives from convolution thus give pointwise least majorization.

### Components and the limit of the variations

For trigonometric polynomial density \(w\), translating the majorant and compensating by \(\|f'\|_\infty\) times the translation distance gives the common Lipschitz bound in both directions.
At differentiability points of the zero set of \(u=H_b-f\) its derivative vanishes.
On the positive set \(\Omega\), saturation makes the real part of \(W=b-p_b-2iu'\) vanish almost everywhere.
Thus \(W^2\) is real, while the symbol of \(\Lambda-i\partial_x\) is \(|j|+j\).
The lower frequency bound \(-N\) for \(W\) gives \(-2N\) for its square by \(L^2\) approximation and \(L^1\) convergence of squares.
Reality gives the upper bound and \(\bar W=b-d>0\) excludes an identically zero square.

The same convergence on radial circles identifies \(G^2=T\) coefficient by coefficient.
Near any nonzero boundary value of \(T\), the analytic square root fixes \(G\) up to one sign on the connected interior overlap.
The radial trace thus gives a continuous \(W\) there, and absolute continuity recovers a continuous derivative of \(u\).
Negative \(T\) forces nonzero derivative and hence positivity of \(u\).
Positive \(T\) gives a neighborhood incompatible with any open part of \(\Omega\).
The boundary lies among finitely many zeros, and \(\nu(\Omega)\le d/b<1\) leaves genuine exterior arcs after filling isolated contacts to obtain \(O\).
If \(\Omega\) is empty, comparison keeps the excess zero for all larger caps.

For nonempty \(\Omega\), the nonnegative quotient \(\tau_\epsilon\) vanishes on its complement.
The sign in \(\Lambda\tau_\epsilon=(p_{b+\epsilon}-p_b)/\epsilon\) gives an upper bound of one on \(\Omega\).
On the complement \(L_s\tau_\epsilon\le0\), and convergence in \(L^2\) for each fixed \(\epsilon\) preserves the inequality.
The Cauchy-Schwarz bound \(\bar\tau_\epsilon^2\le(d/b)\|\tau_\epsilon\|_2^2\) and (5) give \(\|\tau_\epsilon\|_2\le(1-d/b)^{-1}\) and bounded energy at fixed \(b\).
The Fourier tail estimate then yields strong subsequential \(L^2\) convergence and finite energy of the limit.

The measures \((1-\Lambda\tau_\epsilon)\nu\) are positive with mass one.
The monotone quantile extraction gives convergence almost everywhere in the quantile variable, sufficient for bounded continuous periodic tests.
Testing the multiplier against smooth functions identifies the weak measure limit as \(\eta=\nu-\Lambda\tau\).
This step needs no uniform bound on the densities of these probabilities.
The estimate on \(\tau_\epsilon\) makes the unscaled differences tend to zero in \(L^2\), hence uniformly by equicontinuity.
Both densities saturate on compact subarcs of \(\Omega\) for small \(\epsilon\), so \(\eta\) vanishes there.
The regularized logarithmic integral equals \(\sum_{j>0} r^j j|\widehat\tau(j)|^2\le\mathcal E(\tau)/2\).
Any atom would force divergence on its diagonal since the rest is bounded below by \(-\log 2\).
This removes the possible mass at filled contacts and proves (6) by inversion, with the positive sign in \(\tau=\bar\tau+2K*\eta\).

### The nonlocal calculation

The cosine integral on the positive half-line is \(\pi/2\) after inserting \(t^{-2}=\int_0^\infty s e^{-st}\,ds\) against \(1-\cos t\).
Thus with weight \(t^{-2}\) the symmetric second difference integrates to \(\pi|j|\) on mode \(j\) after removing the exponential factor, and the squared first difference integrates to \(2\pi|j|\) on the full line.
This verifies the factors in (7) and (8).
For locally smooth periodic \(L^1\) data, symmetric truncation transfers to smooth tests by translation.
The small omitted part is \(O(\rho)\) on compact interior arcs by the second derivative bound, and summing the integrals over distant periods bounds the tail by \(O(1/L)\).
These estimates justify (7) locally even for the integrable derivatives and products below.

On compact subarcs of \(O\) the support of \(\eta\) stays a positive distance away.
Differentiating \(2K\) twice gives \(-\tfrac12\csc^2((x-y)/2)\), so the probability mass gives strict concavity.
Nonnegativity and an interior tangent bound the one-sided limits, which exist by monotonicity near the ends.
A positive limit across from an exterior zero arc would contribute a multiple of \(\int_0^a\int_0^a(s+t)^{-2}\,ds\,dt=\infty\) to (8).
Thus both endpoint values are zero.
On each component the integral of \(|\tau'|\) is twice the value of \(\tau\) at its unique interior maximum.
Integrating from the endpoints on the finitely many pieces per period proves local absolute continuity of the lift.

In (9) the derivative in \(y\) of \((\tau(x)-\tau(y))/(x-y)\) equals \((\tau(x)-\tau(y))/(x-y)^2\) minus \(\tau'(y)/(x-y)\).
The two inner boundary quotients tend to the same \(\tau'(x)\), and each far quotient is \(O(1/L)\).
This proves the positive sign in (9) and controls each conditional tail separately.
The centered product \(V=-(x-c_i)\tau'\) is nonnegative and integrable, and its integral on each whole interval equals that of \(\tau\) by the zero endpoint values.

For \(x\in I_i\), I cut the outer integrals in gaps, keeping whole lifted intervals.
After division by \(\pi(x-y)^2\), the difference term \(-(x-c_i)(\tau'(x)-\tau'(y))\) integrates to zero because \(|j|\) commutes with \(ij\) and \(\Lambda\tau=1\) on \(O\).
The term \((y-x)\tau'(y)\) integrates to \(-\Lambda\tau(x)=-1\) by (9).
The remaining numerator on \(I_j\) is \(-(c_j-c_i)\tau'(y)\).
For \(j\ne i\), the derivative of \((x-y)^{-2}\) in \(y\) is \(2(x-y)^{-3}\), so integration by parts gives exactly
\[
 -\frac{c_j-c_i}{\pi}\int_{I_j}\frac{\tau'(y)}{(x-y)^2}\,dy
 =-\frac{2(c_j-c_i)}{\pi}\int_{I_j}\frac{\tau(y)}{(y-x)^3}\,dy .
\]
The two signed differences \(c_j-c_i\) and \(y-x\) agree in sign even for other lifts of \(I_i\).
At distance \(k\) periods the center factor has size \(O(k)\) and the cubic denominator supplies \(O(k^{-3})\) against a fixed integral per period.
This justifies summation after integration by parts and gives \(\Lambda V(x)\le-1\) in (11).

### Testing and passing to all measures

The cutoff removes the mollified values outside \(O\) and leaves a nonnegative test compactly supported in \(O\).
Near each endpoint the mollified excess is \(O(\rho)\), its first derivative is bounded and its second derivative is \(O(1/\rho)\).
The product rule gives the same bounds for the discarded part \(a_\rho\).
Splitting (7) at \(\rho\) bounds \(\Lambda a_\rho\) uniformly by a constant times \(\rho\|a_\rho''\|_\infty+\|a_\rho\|_\infty/\rho\).
At every point away from the endpoints the support of \(a_\rho\) eventually stays a fixed distance away, giving convergence to zero.
The mollification of \((w-p_b)/2\) is uniformly bounded and converges on \(O\) to \((w-b)/2\) since the filled points have length zero.
Dominated convergence against \(V\,d\nu\) therefore transfers the interior inequality without any boundary pairing assumption.
Together with \(w\ge0\), this gives
\[
 -b\bar\tau/2\ \le\ \int_O V(w-b)/2\,d\nu\ \le\ -D(b).
\]

Every sequence of increments decreasing to zero has a subsequence with \(\bar\tau_\epsilon\to\bar\tau\ge2D(b)/b\).
A smaller lower limit would give a sequence violating this property.
The forward quotient of \(bD(b)\) is \(D(b+\epsilon)-b\bar\tau_\epsilon/2\), so continuity of \(D\) gives a nonpositive upper right limit.
If a secant had positive slope, subtracting a linear function of smaller positive slope would force a minimum before the right endpoint and contradict that derivative bound.
This proves the desired comparison since \(bD(b)=d(1+R)\delta_R\).

The nonnegative kernels \(F_m\) preserve mass, order and means and contract the energy by their triangular multipliers.
Thus smoothing the true minimizer gives the upper bound on the smoothed minima.
Strong \(L^2\) convergence of the obstacles and the common upper bound control the minimizers in \(L^2\).
Every weak limit is feasible by nonnegative tests, and finite Fourier sums give the reverse lower bound.
Uniqueness gives convergence of the means along the full sequence.
This passes the comparison at each fixed pair of penalties to arbitrary positive measures, including singular measures, without a uniform estimate in the smoothing degree.

Consequently \(Y'(t)=e^t\delta_{e^t-1}\) is nonnegative and nonincreasing on \(t>0\).
The constant trial \(M=\operatorname*{ess\,sup} f\) yields continuous extension to zero and the upper bound on slopes from zero.
Concavity now gives both secant bounds in (1) and the quotient comparison (2).
The bound \(\mathcal E(h_R)\le dR(M-\mu)\) forces any limiting mean at zero to be the value of a constant majorant at most \(M\), hence equal to \(M\).
For a constant obstacle the cost and excess both vanish.

### Single atom, sources and scope

For one atom the essential supremum is attained at the antipode in the continuous part of the potential, so \(M-\mu=d\log 2\).
I also checked the single-atom use of C933 v227, (14), directly.
The substitution from turns to radians preserves normalized length and \(|j|\).
In that construction the derivative of the boundary real part on \(0<|t|<1\) is \(-\sqrt{1-t^2}/t\).
The pole of residue \(-1\) gives the boundary term \(-K\), contributing \(\delta_0^{\rm pt}-\nu\) to twice the multiplier.
The regular part has continuous derivative at the branch endpoints and the antipode.
Off zero the angular derivative of \(\operatorname{Im}\Phi\) equals \(-p_A/2\) by \(d(\tan(x/2))/dx=(1+\tan^2(x/2))/2\).
Thus the singular coefficient in (11) of C933 v227 is one.
Integration by parts gives \(\int_{-1}^1 V(t)\,dt=\pi/2\) in its notation since \(tV(t)\to0\) at zero, yielding mean \(1/(2A)+O(A^{-3})\).

For an atom translated to zero the lower comparison uses \(A=b/d\), since \(d\,p_A\ge b\) wherever \(v_A>0\).
The positive part argument applies to \(d\,v_A-u_b\) because the two point masses cancel and a positive constant is excluded off the support.
For the upper comparison \(A=(b-1)/d\) gives \(d\,p_A\le d(A+1/A)=b-1+d^2/(b-1)\le b\) for large \(b\).
Least majorization against \(f+d\,v_A\) gives the other bound.
The means squeeze \(D(b)\) to \(d^2/(2b)+O_d(b^{-2})\).
Translation and shifting \(\mu\) preserve the cost and excess.
Substitution gives \(\delta_R=d/(2(1+R))+O_d((1+R)^{-2})\), so integrating (3) gives the claimed constant term and \(O_d((1+R)^{-1})\) tail.
Both scaled quantities therefore have limits \(d\log 2\) at zero and \(d/2\) at infinity.
The ratios for \(S=2R\) tend to one, establishing sharpness in the stated limiting sense.

I matched the SHA-256 of the pre-assessment text of C933 v227 with one final LF to the digest in [R2808](Yin_R_G2808_v1.md#finding) and checked its adoption and relevant coverage.
I found the source evidence adequate for these uses.
I checked the maximum replacement and density argument in Rin26, Hexagon 2612.06106v1, Lemma I.1.3, pages 7 and 8, against the public edition identified by the recorded digest.
The candidate proves the one-circle adaptation locally and uses no higher-dimensional conclusion.
For ABR01 I used the recorded inspection of pages 12 through 15, (1.15), (1.16) and Proposition 1.20 for the disk kernel and unit mass, also obtained directly by the geometric series.
I did not re-audit the external sources in full.
This finding covers the intermediate analytic result alone.
It supplies no arithmetic control at a reference penalty for varying root measures and makes no Task determination.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G1004_v25.md#origin) | I checked the scope of the comparison with C933 v227 and the role of the variation. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1004_v25.md#statement) | I checked the quantifiers, normalization, concavity, (1), (2) and the two limits for a point mass. |
| [Finding](#finding) | [Least majorant](../../claims/Yin_C_G1004_v25.md#obstacle) | I checked the minimum, (3), the unconstrained variation, (4) and the pointwise comparison. |
| [Finding](#finding) | [Components](../../claims/Yin_C_G1004_v25.md#intervals) | I checked the frequency bound, the analytic square root, finite boundary and filled contacts. |
| [Finding](#finding) | [Cap variation](../../claims/Yin_C_G1004_v25.md#variation) | I checked (5), compactness, saturation on compact subarcs, the absence of atoms and (6). |
| [Finding](#finding) | [Lifted operator](../../claims/Yin_C_G1004_v25.md#kernel) | I checked the constants, distributional passage, principal value and energy identity in (7) and (8). |
| [Finding](#finding) | [Endpoints](../../claims/Yin_C_G1004_v25.md#boundary) | I checked strict concavity, zero traces, absolute continuity and the tails in (9). |
| [Finding](#finding) | [Centered test](../../claims/Yin_C_G1004_v25.md#centers) | I checked (10), differentiation, the sign of each lifted contribution and convergence in (11). |
| [Finding](#finding) | [Boundary pairing](../../claims/Yin_C_G1004_v25.md#test) | I checked the cutoff estimates, convergence against the integrable test and both inequalities in (12). |
| [Finding](#finding) | [Right derivative](../../claims/Yin_C_G1004_v25.md#slope) | I checked the subsequence quantifier, (13), the zero case and monotonicity on the full open range. |
| [Finding](#finding) | [General measures](../../claims/Yin_C_G1004_v25.md#limit) | I checked smoothing, feasibility of weak limits, convergence of minima and means, and transfer at two penalties. |
| [Finding](#finding) | [Logarithmic growth](../../claims/Yin_C_G1004_v25.md#growth) | I checked the chain rule, secant bounds, extension to zero and the limiting mean. |
| [Finding](#finding) | [Point mass](../../claims/Yin_C_G1004_v25.md#atom) | I checked the endpoint constants, integrated remainder and sharpness for a fixed penalty ratio. |
| [Finding](#finding) | [C933 v227 conventions](../../claims/Yin_C_G0933_v227.md#statement) | I matched normalized coordinates, the variational problem and the earlier comparison in (2). |
| [Finding](#finding) | [C933 v227 obstacle](../../claims/Yin_C_G0933_v227.md#obstacle) | I checked (6) and (7) for the least majorant and the positive part comparison used for one atom. |
| [Finding](#finding) | [C933 v227 model](../../claims/Yin_C_G0933_v227.md#atom) | I checked the primitive, singular mass, density bounds and mean in (10) and (11). |
| [Finding](#finding) | [C933 v227 asymptotic](../../claims/Yin_C_G0933_v227.md#limit) | I checked (12) and (14) for one atom of mass \(d\) with zero residual density. |
| [Finding](#finding) | [C933 v227 selection](../../claims/Yin_C_G0933_v227.md#decision-atoms) | I verified the selection of the obstacle and atomic arguments and the corresponding review. |
| [Finding](#finding) | [R2808 evidence](Yin_R_G2808_v1.md#finding) | I matched the reviewed text and checked the independent coverage of the specific C933 v227 interfaces. |
| [Finding](#finding) | [Rin26 edition](../literature/Rin26/readme.md#edition) | I matched the public Hexagon version and its recorded SHA-256. |
| [Finding](#finding) | [Rin26 method](../literature/Rin26/readme.md#obstacle) | I checked the method attribution for maximum replacement and the contact density in Lemma I.1.3. |
| [Finding](#finding) | [ABR01 kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | I checked the recorded disk specialization and probability normalization against the series used here. |
