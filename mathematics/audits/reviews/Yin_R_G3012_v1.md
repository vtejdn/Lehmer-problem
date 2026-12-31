---
author: Yin
---

# Independent review of concavity in the logarithm of the density bound

## Finding

I find the whole argument of Yin_C_G1004_v25 mathematically sound at the stated scope.
For every finite positive Borel measure of mass \(d>0\) on the circle and every real \(\mu\), the function \((1+R)\delta_R\) is nonincreasing for \(R>0\).
The concavity through zero, both comparisons in (1), the ratio bound (2) and the two limits for a single atom follow.
This finding concerns the fixed intermediate theorem.
An arithmetic estimate for changing root measures and the outcome of the Lehmer Task lie outside its scope.

I performed this review at `2026-12-31T01:47` UTC as a fresh isolated agent for Sheng Yin, author Yin, with no role in developing the proof.
The reviewed working file was `mathematics/claims/Yin_C_G1004_v25.md` with SHA-256 `324B99CDDF9E46AC0D9295589253FCA6833F50B295B8AAB6BF816A1CF057161B`.
The delegation supplied project context and earlier adoption identifiers.
I formed my initial findings from the candidate and the relevant mathematical sections of C933 v227 with assessment text withheld.
I then checked the selected input decision and cited source evidence.
I used no earlier review verdict, proposer discussion or defense as proof evidence.

### The obstacle and the cap

The two Fourier coefficients of \(K\) at frequencies \(\pm j\) are each \(-1/(2j)\) for \(j>0\), by the square summable radial expansion.
Integrating translates in \(L^2\) allows atoms and gives \(2\Lambda f=d\nu-\sigma\), including the zero mode.
The positive Poisson averages give \(2L_s f\le d\), and their difference forms increase to the full energy as \(s\) decreases to zero.
Truncation above preserves feasibility and bounds the search in a weakly compact order interval.
Finite Fourier sums give lower semicontinuity, strict convexity fixes the nonconstant modes and \(R>0\) fixes the mean.
The mean excess on this interval is bounded by \(d\log 2\), so varying a positive penalty preserves minimization at every weak limit.
Uniqueness gives continuity of the excess and the two trial inequalities yield \(X'_R=\delta_R\).

For \(a=(f-v)_+\), the increase in the regularized energy is \(2\langle a,L_s(v+a)\rangle-\langle a,L_sa\rangle\le d\bar a\).
This passes to the limit for finite energy \(v\) even if \(f\) has infinite energy.
With \(b=d(1+R)\), the unconstrained functional on feasible functions equals \(d\) times the trial cost minus \(d\mu\).
Its two directional bounds extend to indicators by \(L^2\) continuity and force \(0\le p_b\le b\), \(\bar p_b=d\) and saturation on the strict excess set.
For the difference \(z\) from a competing majorant, \(2\Lambda z=q-p_b\) is bounded and nonpositive where \(z>0\).
The positive part contraction therefore gives \(\mathcal E(z_+)=0\), and a positive constant would force \(d=b\).
Continuity of bounded density potentials upgrades the order to every point.
It gives both the cap ordering and, by comparison with shifted translates, the common Lipschitz bound in the polynomial case.

### Contact sets and variation

For polynomial \(w\), the case \(w\le b\) gives \(H_b=f\) by least majorization, including equality at the maximum of \(w\).
Conversely \(H_b=f\) forces \(p_b=w\) almost everywhere and the excess stays zero at every larger cap.
In the remaining case \(\nu(\Omega)\le d/b<1\).

At each contact point where \(u\) is differentiable its derivative vanishes.
Saturation gives \(\operatorname{Re}W=0\) almost everywhere on \(\Omega\).
Thus \(W^2\) is real.
The symbol of \(\Lambda-i\partial_x\) is \(|j|+j\), so passing from \(L^2\) partial sums to their squares in \(L^1\) excludes frequencies below \(-2N\).
Reality excludes those above \(2N\), and \(\bar W=b-d>0\) excludes the zero polynomial.
A measurable choice of opposite square roots on the same arc would undermine the derivative argument.
Here radial \(L^2\) convergence identifies \(G^2=T\) by Laurent coefficients, and the quotient by a local analytic root has constant sign on the connected disk intersection.
This supplies a continuous representative away from the finite zero set.
Integrating \(u'\) gives differentiability there.
A negative value of \(T\) forces a nonzero derivative and excludes contact, and a positive value excludes any open interval of strict excess nearby.
The boundary is therefore finite, \(O\setminus\Omega\) consists only of isolated contacts and successive components of \(O\) have genuine gaps.

The cap differences vanish off \(\Omega\).
There \(L_s\tau_\epsilon\le0\) passes to the \(L^2\) limit for each fixed \(\epsilon\).
On \(\Omega\) saturation gives \(\Lambda\tau_\epsilon\le1\).
Thus \(\eta_\epsilon\) is positive with mass one.
The factor \(1-d/b>0\) in (5) controls the constant mode, and the energy bound controls the squared Fourier tail by \(O_b(1/m)\) for fixed data.
The strongly convergent \(L^2\) subsequence and the further weak probability subsequence give \(\eta=\nu-\Lambda\tau\) on smooth tests.
The quantile extraction works at continuity points of the monotone limit and periodic tests identify the two endpoints.

The unscaled majorants converge uniformly by the common Lipschitz bound and (5).
Saturation at both caps on compact subarcs gives \(\eta(\Omega)=0\).
The possible residual mass at a filled contact requires a separate check.
The radial logarithmic integral is at most \(\mathcal E(\tau)/2\) by the positive frequency sum.
An atom would violate this bound because its diagonal contribution diverges and the remaining integral is bounded below by \(-\log 2\).
Consequently \(\eta(O)=0\), so \(\Lambda\tau=1\) there and Fourier inversion gives \(\tau=\bar\tau+2K*\eta\) in \(L^2\).
This argument needs no pointwise convergence of the quotients at isolated contacts.

### Periodic lifts and the test function

With Lebesgue measure on the lift, the cosine integral is \(\pi/2\) by the positive Laplace integral in (7).
With weight \(dt/t^2\), the symmetric second difference of a mode integrates on the positive half-line to \(\pi|j|\) times that mode, and its squared first difference integrates over the whole line to \(2\pi|j|\).
These give \(1/\pi\) in (7) and \(1/(2\pi)\) in (8) with probability length in the outer variable.
Truncation is symmetric on periodic tests.
Local second derivatives control the small omitted part and summing the period integrals against inverse squared distances controls the tails even for periodic \(L^1\) data.

On compact subarcs the support of \(\eta\) is separated from the evaluation points.
Differentiating \(2K*\eta\) gives the strictly negative second derivative in the candidate because \(\eta\) has mass one.
Concavity and nonnegativity give finite one-sided limits.
A positive limit across a gap of zero values would contribute the divergent integral of \((s+t)^{-2}\) over a corner in (8).
Each interval therefore has zero endpoint values and one interior maximum.
Integrating the derivative on the two monotone pieces gives total variation twice the maximum and recovers the endpoint values by limits.
Finitely many pieces per period give local absolute continuity on the lift.

In (9) the two inner boundary quotients both tend to \(\tau'(x)\), and a bounded primitive gives an \(O(1/L)\) remainder on each distant tail.
This matters because the separate tails with denominator \(x-y\) can be only conditionally convergent.
For \(V\), centering at the maximum gives \(V\ge0\), and integration by parts gives \(\bar V=\bar\tau\).
In the decomposition for (11) the first term vanishes by local differentiation of \(\Lambda\tau=1\) and the second gives \(-1\) by (9).
Taking outer cutoffs in the gaps permits integration over each whole other interval before summation.
The identity
\[
 \int_{I_j}\frac{\tau'(y)}{(x-y)^2}\,dy
 =2\int_{I_j}\frac{\tau(y)}{(y-x)^3}\,dy
\]
gives a nonpositive contribution after multiplication by \(-(c_j-c_i)/\pi\), including every other lift of the same component.
After this integration the terms sum absolutely by the \(O(k^{-2})\) bound per distant period.

The bound on \(\Lambda V\) holds inside \(O\).
The cutoff test stays compactly supported there because \(u\) vanishes outside \(O\).
Lipschitz continuity gives discarded height \(O(\rho)\) and second derivative \(O(1/\rho)\), so splitting (7) at \(\rho\) bounds \(\Lambda a_\rho\) uniformly.
It tends to zero away from the endpoints by separation from the shrinking support.
The mollified multiplier tends to \((w-b)/2\) throughout \(O\) because saturation holds there almost everywhere.
Dominated convergence uses only integrability of \(V\).
Using \(w\ge0\) and (10) in this pairing gives
\[
 -b\bar\tau/2\ \le\ \int_O V(w-b)/2\,d\nu\ \le\ -D(b).
\]
No endpoint value or global sign of the distribution \(\Lambda V\) enters this pairing.

### General measures and endpoint bounds

Every sequence of positive increments tending to zero has a subsequence giving \(\bar\tau\ge2D(b)/b\).
A sequence violating the lower limit would contradict that bound on its own subsequence.
The upper right derivative of \(bD(b)\) is therefore at most \(D(b)-b(2D(b)/b)/2=0\).
If \(g(b)=bD(b)\) had a secant of slope \(s>0\), the continuous function \(g(b)-sb/2\) would attain a minimum before the right endpoint of that secant interval.
Its upper right derivative there would be nonnegative, contradicting the bound \(-s/2\).
This proves the comparison at every \(b>d\), including changes of interval structure.

The finite Fourier kernels in the approximation preserve positivity, mass and means, contract energy and give strong \(L^2\) convergence of the obstacles.
Convolving the original minimizer gives the upper bound for each approximating minimum.
For the reverse bound the common upper bound and the uniform \(L^2\) bound on the lower obstacles give weakly convergent subsequences of minimizers.
Testing the differences against nonnegative functions preserves feasibility, and finite Fourier sums give the required lower bound.
Uniqueness identifies every weak limit and hence the means at each fixed penalty.
Passing at two fixed penalties avoids any assumption on the limiting contact set or interchange of differentiation and measure approximation.

For \(Y(t)=X_{e^t-1}\), (3) gives \(Y'(t)=bD(b)/d\) at \(b=de^t\).
The constant trial \(M=\operatorname*{ess\,sup}f\) bounds \(Y(t)\) by \((e^t-1)(M-\mu)\) and gives continuity at zero.
Concavity places secants between endpoint derivatives and makes the slopes from zero nonincreasing, giving (1) and (2).
As \(R\downarrow0\) the variance bound forces every limiting mean to be a constant majorant at most \(M\), hence equal to \(M\).
The uniform choice \(\sigma=d\,\nu\) gives zero cost throughout, and a single atom gives \(M-\mu=d\log 2\) by continuity near its antipode.

### One atom and source evidence

The change from turns \(x\) to angle \(2\pi x\) preserves the probability integral and the multiplier \(|j|\).
I checked the one-atom case of C933 v227 (14) directly from (6), (7) and (10)–(12).
The change of variable \(t=A\tan(\pi x)\) and \(\int_{-1}^1 V(t)\,dt=\pi/2\) give the mean \(1/(2A)+O(A^{-3})\) in its notation.
In the complex primitive, \(F'(z)=-1/z+O(1)\) near zero accounts for the unit atom after the disk substitution.
Adding \(\log(1-z)\) cancels the singularity and leaves a continuous first derivative up to the boundary, including the two branch points.
Differentiating the boundary imaginary part of \(\Phi\) with respect to the angle introduces the factor \(A(1+\tan^2(\pi x))/2\), giving the regular density \(-p_A\) for twice the multiplier off the atom.

For the lower comparison take \(A=b/d\).
In twice the multiplier of the centered difference \(d v_A-u_b\) the point masses cancel, leaving \(p_b-d p_A\le0\) where the difference is positive.
Equation (7) of C933 v227 forces the positive part to be constant, and it vanishes off the support of \(v_A\).
For the upper comparison \(A=(b-1)/d\) gives \(d p_A\le b-1+d^2/(b-1)\le b\) for large \(b\).
Least majorization then supplies the upper bound, and the two means squeeze \(D(b)\) to \(d^2/(2b)+O_d(b^{-2})\).
Integration of the derivative leaves an \(O_d((1+R)^{-1})\) tail after the constant term.
Both large-penalty limits equal \(d/2>0\), so both comparison ratios tend to one at \(S=2R\).
The error estimates here use fixed \(d\).

The cited local evidence supports the source attributions at their stated scope.
I checked the density argument in Rin26, Hexagon 2612.06106v1, Lemma I.1.3, pages 7–8, in the local public edition matching the recorded SHA-256.
The maximum operation and directional inequalities match the method used here.
The candidate proves the one-circle adaptation directly without importing a rank, inversion symmetry or resultant estimate.
For ABR01 I used the recorded inspection of printed pages 12–15, formulas (1.15)–(1.16) and Proposition 1.20, for the disk kernel and unit mass.
The geometric series at radius \(e^{-s}\) verifies that normalization directly.
This source check covers the stated uses and includes no independent audit of either complete original.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Comparison of penalties](../../claims/Yin_C_G1004_v25.md#origin) | I checked the distinction between the earlier large-penalty comparison and the new scaling. |
| [Finding](#finding) | [Theorem](../../claims/Yin_C_G1004_v25.md#statement) | I checked all positive masses, arbitrary real offsets, both inequalities and both atomic limits. |
| [Finding](#finding) | [Least majorant](../../claims/Yin_C_G1004_v25.md#obstacle) | I checked the Fourier normalization, minimization, derivative, density bounds and least element in (3) and (4). |
| [Finding](#finding) | [Polynomial densities](../../claims/Yin_C_G1004_v25.md#intervals) | I checked the common Lipschitz bound, analytic square root, finite boundary and filled contacts. |
| [Finding](#finding) | [Cap differences](../../claims/Yin_C_G1004_v25.md#variation) | I checked (5), both compactness arguments, the absence of atoms and the distributional and potential identities in (6). |
| [Finding](#finding) | [Periodic operator](../../claims/Yin_C_G1004_v25.md#kernel) | I checked the constants, test symmetry and local convergence in (7) and the energy identity (8). |
| [Finding](#finding) | [Endpoints](../../claims/Yin_C_G1004_v25.md#boundary) | I checked strict concavity, zero traces, absolute continuity and the two tails in (9). |
| [Finding](#finding) | [Centered test](../../claims/Yin_C_G1004_v25.md#centers) | I checked the mean in (10), the sign in (11) and summation over whole lifted intervals. |
| [Finding](#finding) | [Boundary pairing](../../claims/Yin_C_G1004_v25.md#test) | I checked the cutoff support, multiplier estimates, domination and both signs in (12). |
| [Finding](#finding) | [Monotonicity](../../claims/Yin_C_G1004_v25.md#slope) | I checked the subsequence quantifiers and the upper right derivative argument in (13). |
| [Finding](#finding) | [General measures](../../claims/Yin_C_G1004_v25.md#limit) | I checked positive convolution, weak feasibility, convergence of minima and convergence of means at fixed penalties. |
| [Finding](#finding) | [Logarithmic variable](../../claims/Yin_C_G1004_v25.md#growth) | I checked concavity through zero, the secant bounds and convergence to the essential supremum. |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_G1004_v25.md#atom) | I checked both asymptotics, the integrated error and sharpness at a fixed penalty ratio. |
| [Finding](#finding) | [C933 v227 definitions](../../claims/Yin_C_G0933_v227.md#statement) | I compared the probability length, Fourier modes, penalty and earlier derivative estimate in (2). |
| [Finding](#finding) | [C933 v227 comparison](../../claims/Yin_C_G0933_v227.md#obstacle) | I checked the saturation rule and positive part estimate in (6) and (7) for the atom comparison. |
| [Finding](#finding) | [C933 v227 profile](../../claims/Yin_C_G0933_v227.md#atom) | I checked the mean and multiplier of the single-atom profile in (10) and (11). |
| [Finding](#finding) | [C933 v227 atomic estimate](../../claims/Yin_C_G0933_v227.md#limit) | I checked (12) and (14) with one mass equal to the full mass and zero residual density. |
| [Finding](#finding) | [C933 v227 selection](../../claims/Yin_C_G0933_v227.md#decision-atoms) | I confirmed that the selected decision includes the precise one-atom estimate and its error. |
| [Finding](#finding) | [Rin26 density method](../literature/Rin26/readme.md#obstacle) | I matched the local source record to the maximum operation and directional bounds in Lemma I.1.3 of Hexagon 2612.06106v1, pages 7–8. |
| [Finding](#finding) | [ABR01 kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | I checked the recorded disk kernel and unit mass against the use of (1.15)–(1.16) and Proposition 1.20 on printed pages 12–15. |
