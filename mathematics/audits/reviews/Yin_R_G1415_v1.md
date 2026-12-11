---
author: Yin
---

# Review of the continuous mass and endpoint distance at fixed Pisot norm

<a id="finding"></a>
## The two scales for the residual circle measure

At 2026-12-11T08:44 an agent for Yin independently reviewed the five sections of G0147 v161.
The reviewer received the frozen claim and assignment without participating in its development or receiving development discussions, author explanations or a previous finding about v161.
The review checked the moving moment estimates, the reduction to actual positive measures at both scales, the adapted recurrence and both marginal laws, and the constants in the endpoint estimate.
The continuous mean bound and both endpoint assertions follow.

At fixed norm the matched sign applies eventually, the positive exterior root is the return measure, and the limiting and individual Herglotz transforms have the normalizations in v157.
In particular \(K_i(0)=q+1+t_i/2\), while the nonzero-index coefficients of \(K_i\) are moments of twice its representing measure.
The positive continuous density \(D\) is an integral symmetric Laurent polynomial of measure greater than one.
The mean-one case gives the constant one by strict triangle inequality on an arc, and the nonconstant mean-two symbols are squared binomials of measure one.
In the remaining case \(D=2\), the atomic measure \(\gamma\) has mass \(2q\) and periodic integer moments.
Its half-normalized transform \(B\) has constant \(q\) and positive-index coefficients \(b_j\).
Thus \(S_i\) has constant one and integral higher coefficients stabilizing at zero at each fixed positive index.
At \(s_i=1/\tau_i\), the numerator of \(K_i^0\) is \((1-s_i)(1-1/s_i)\ne0\), proving that \(S_i\) has a genuine disk pole.

For the prefix estimate, the coefficient of \(z^j\) in \(z(1+z)/(1-z)^3\) is \(j^2\).
This gives the quadratic term in (2), and the model contributes \(A(j)-1\).
The rest of \(B\) vanishes at one by antisymmetry, so division by \((1-z)^2\) leaves at most simple torsion poles and a uniformly bounded coefficient error before multiplication by \(t_i\).
With \(b>0\), taking \(j=\lfloor N/2\rfloor\) gives \(t_iN^2=O(1)\) because \(A(j)\ge1\).
At \(k=\lfloor N/3\rfloor\), the indices \(\ell k+r\), for \(\ell=1,2\) and fixed \(r\), lie in the prefix eventually.
The model correction \(t_iA(\ell k+r)\) tends to zero at these indices, using \(p\to\infty\) for either nonconstant model.
Their remaining model coefficients have at most one nonzero limiting offset per \(\ell\), so contribute no atom to the first-coordinate projection.
After fixing \(k\) modulo the atomic period, the contribution of the periodic moments at \(v=1\) is \(b\).
The quadratic term there yields conditional moments \(1-u/2\) and \(1-2u\), where \(u=\lim t_i k^2\).
The expansion \(6-8(1-u/2)+2(1-2u)=0\) gives zero conditional fourth moment of \(|1-y|\), forcing \(u=0\) on every such extraction.

When \(b=0\), the finitely many atoms away from one contribute a bounded amount to the unnormalized Fejér test.
On \(N/2\le j\le3N/4\) the quantities \(A(j)-1\) are bounded below by a fixed positive multiple of \(A(N)\) eventually.
This holds for the constant model by linearity and for both signs in both other models by the scalar estimates of L0462 v124, including the plateau \(A(N)=p\) for the negative polynomial model.
In each case \(A(N)\to\infty\), so the \(O_B(t_iN^2)\) error is absorbed in the lower bound for the subtracted term, and positivity gives \(t_iN^2=O(1)\).
This estimate bounds \(N\log\tau_i\) at either scale.
The reciprocal quadratic denominator for \(J_i\) then has nondecreasing coefficients \(O_C(N)\) on \(j\le CN\).
Abel summation and the geometric sum bound yield a normalized kernel \(O_C(\min(1,1/(N|1-v|)))\).
Its integrals are \(o(1)\) uniformly on that window when \(b=0\), by weak convergence and arbitrarily small limiting mass near one.
In the case \(b>0\) the uniform boundedness of the normalized kernel suffices since \(t_iN^2\to0\).
This proves the uniform \(o(1)\) comparison with the integral coefficients, including indices beyond the original prefix.

For the normalized Fejér kernel centered at each atom, expansion through the matching prefix leaves a model contribution \(O(1/N+1/p)\), or \(2/N\) for the constant model.
The limiting integral equals the atom mass.
The sine-quotient bound gives a fixed loss away from the arc of radius \(\epsilon/N\) for each \(\epsilon>0\).
On a small fixed arc around that atom, weak convergence bounds the available mass by the atom mass plus an arbitrarily small error, and the kernel tends uniformly to zero off the fixed arc.
These estimates force convergence of the masses of the \(\epsilon/N\) arcs, allowing a common diagonal choice \(\epsilon_i\downarrow0\) at the finite conjugation-invariant set of atoms.
Across \(|j|\le CN\), the variation of \(v^j\) on each removed arc is at most \(C\epsilon_i\).
The restriction to the complement is therefore positive, has mass tending to two and satisfies (1).
On performing the construction again the two arcs about each atom are nested in one order for each input, and the absolute difference of their masses tends to zero.
The sum of these differences bounds the total variation between the two restrictions, preserving the first power marginal at the new scale.

Cauchy–Schwarz, bounded coefficient length and (1) give an exact integer recurrence on any prescribed fixed multiple of \(N\), with the required enlargement for the shifts bounded by \(d=O(N)\).
The two unit endpoints extend it in both directions, and reflection gives the same sequence by reciprocity and agreement on a block of \(d\) indices.
Using half the central term in the one-sided series produces \(S'\) with \(P_iS'\) of degree at most \(d\) and \(S'(z)+S'(1/z)=0\).
All denominator roots are on the circle.
The new inverse for the delay-one problem uses \(G=B+S'\).
Its denominator at zero is one, and inversion exchanges the numerator and denominator up to the same monomial factor.
The reduced \(F'\) consequently has unit circle modulus and no circle poles.
The delay-one difference identity preserves the jet order at zero.
Clearing the one disk pole of \(F_i\) and the \(O_B(d+1)\) disk poles of \(F'\) in both functions preserves the common jet, gives two Schur functions and makes the comparison a finite Blaschke product of degree \(O_B(d+1)\).
A sufficiently large fixed window supplies enough Taylor coefficients for Schur uniqueness, including for bounded \(d\).
This would identify \(K_i^0\) with a function analytic at \(s_i\), which excludes the proposed annihilator.

At the first positive discrepancy \(p\to\infty\), the constant prefix applies, and a doubled moment of absolute value two would give the forbidden signed binomial concentration.
The conjugation-invariant law of \(v^p\) in the limit of \(\lambda_i/2\) has mass one and integral doubled moments with first coefficient \(a=\pm1\).
A purely atomic law is supported on a fixed finite torsion set by the integer transform decomposition, and yields the forbidden binomial of exponent \(lp\).
The continuous alternatives of L0462 v123 are therefore applicable.
At off-multiple indices \(j=O(p)\), the one-harmonic marginal yields an integral Fourier polynomial divisible by \(|1+ay|^2\) and a quotient bounded by one, since the density vanishes to order two at \(-a\).
A nonzero quotient is a signed monomial by Parseval, forcing a binomial of nonzero exponent \(|j-kp|\).
In the mixed law the continuous-component moments decay, and the even tail makes the atomic coefficient integral.
A nonzero continuous coefficient forces the product of two signed binomials to concentrate at exponents \(p,|j+kp|>0\).
After their exclusion the initial gap at \(0<|j-lp|<p\) also kills the atomic contribution.
At the multiples of \(p\), weak convergence and integrality give the coefficients of the model directly.
Thus the entire first window agrees exactly with its assigned model.

The first further discrepancy \(N\) exists by the disk pole and satisfies \(N/p\to\infty\).
At this new scale every \(N+rp\), for fixed integer \(r\), is covered by (1), and is a positive prefix index for \(r<0\).
In the continuous case the nonzero discrepancy forces the monomial conditional law and a forbidden binomial with exponent \(N+O(p)>0\).
For the mixed case, the negative-tail moments equal \(c a^r\), both when \(p\mid N\) and when \(c=0\) off these multiples.
Fourier decay identifies the atomic coefficient as \(c\), leaving an \(L^\infty\) density bounded by one with integral Fourier coefficients and nonzero constant coefficient.
It equals a constant sign \(u\), forcing concentration on the roots of \((1-a v^p)(1-u v^N)\).
The product has coefficient length at most four and degree \(p+N=O(N)\), so the same recurrence exclusion applies.
This exhausts the possibilities for \(D=2\).

The endpoint profile from v157 has constant continuous density two, and the fixed-norm upper bound and compactness convert its exclusion to the asserted common \(\eta_q>0\).
The endpoint construction itself gives measure-one examples.
For the explicit distance, Jaming, Kellay and Saba's Theorem 1.1(i) on printed pages 3–4 applies to all distinct ordered integer frequencies, including the negative frequencies and zero.
Each nonzero coefficient has modulus at least one, and the long average equals the Haar integral of the nonnegative symbol.
The harmonic sum bound gives \(N_D+2\le2\exp(52(q+1))\), so there are at most \(L_q\) exceptional positive indices.
Off these indices the total atomic mass is at most \(2q-1\), and at them v157 supplies the cap \(2q\).
Moving all exceptions to the earliest indices maximizes their geometric weights at \(1/x\).
The remaining tail has weight \(x^{-L_q}/(x-1)\), giving the stated quadratic remainder and the distance after division by \(x-x_-\le\sqrt{q^2+10q+1}\).
Half the distance is a uniform seed margin for sufficiently small positive excess by compactness.
The proof gives no numerical threshold on the excess.
The ordered Littlewood inequality was checked at statement and application depth in the retained preprint, without reviewing its proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Continuous density and strict endpoint exclusion](../../claims/Yin_C_G0147_v161.md#density) | Fixed norm, both signs, every derived limit, continuous mean, compactness and simultaneous small-excess and seed margins. |
| [Finding](#finding) | [Positive residual measure](../../claims/Yin_C_G0147_v161.md#prefix) | Mass normalization, both atomic cases at one, all matching models and signs, estimates at every fixed multiple and total variation between restrictions. |
| [Finding](#finding) | [Residual recurrence](../../claims/Yin_C_G0147_v161.md#recurrence) | Exact real bilateral recurrence, reciprocal comparison, delay-one inverse, Schur uniqueness and contradiction with the genuine disk pole. |
| [Finding](#finding) | [Two discrepancy scales](../../claims/Yin_C_G0147_v161.md#two-scales) | Both power marginals, linear window, finite second departure, agreement at negative offsets and every binomial exclusion. |
| [Finding](#finding) | [Explicit endpoint distance](../../claims/Yin_C_G0147_v161.md#distance) | Ordered-frequency constant, count versus location of exceptional frequencies, geometric tail, quadratic roots and scope of effectivity. |
| [Finding](#finding) | [Fixed-norm limiting measure](../../claims/Yin_C_G0147_v157.md#density) | Sign reduction, individual and limiting normalization, meromorphic convergence, circle density and torsion remainder. |
| [Finding](#finding) | [Fixed-norm quadratic form](../../claims/Yin_C_G0147_v157.md#form) | Moment cap, evaluation at the pole and coefficientwise equality at the upper endpoint. |
| [Finding](#finding) | [Measure-one endpoint profiles](../../claims/Yin_C_G0147_v157.md#endpoint) | Derived equality profile and actual cyclotomic returns for positive seeds approaching the endpoint. |
| [Finding](#finding) | [Delay-one positive transform](../../claims/Yin_C_G0147_v155.md#measure) | Pole at the reciprocal return root, its cancellation in the positive transform and the fixed-norm specialization in v157. |
| [Finding](#finding) | [Mean-two integer symbols](../../claims/Yin_C_G0403_v1.md#integer-mean-two-classification) | Nonnegative symmetric integer Laurent polynomial and exclusion of the nonconstant alternatives by Mahler measure. |
| [Finding](#finding) | [Integer-transform decomposition](../../claims/Yin_C_G0345_v11.md#classification) | Finite torsion support for a purely atomic integral transform on the circle. |
| [Finding](#finding) | [Prefix Fejér bound](../../ledger/Yin_L_G0462_v124.md#fejer) | Lower bound for the model sums, both signs and the cases of saturation and quadratic growth. |
| [Finding](#finding) | [Bilateral recurrence](../../ledger/Yin_L_G0462_v127.md#annihilator) | Unit endpoint propagation, symmetric global extension and antisymmetry of the rational comparison. |
| [Finding](#finding) | [Finite Blaschke uniqueness](../../ledger/Yin_L_G0462_v121.md#unique) | Matching a Schur function to a finite Blaschke product through its degree after cancellation of the disk poles. |
| [Finding](#finding) | [Power-marginal laws](../../ledger/Yin_L_G0462_v123.md#laws) | Symmetric probability with nonzero continuous part, integral doubled moments and first doubled moment a sign. |
| [Finding](#finding) | [First linear window](../../ledger/Yin_L_G0462_v125.md#window) | Integrality of all mixed moments on a linear window and the exhaustion of multiples and off-multiple indices. |
| [Finding](#finding) | [First continuous marginal](../../ledger/Yin_L_G0462_v125.md#density) | Double-zero division, Parseval and the nonzero off-multiple binomial exponent. |
| [Finding](#finding) | [First mixed marginal](../../ledger/Yin_L_G0462_v125.md#atom) | Integrality on the continuous and atomic parts, two-binomial exclusion and shift into the initial gap. |
| [Finding](#finding) | [Second discrepancy](../../ledger/Yin_L_G0462_v128.md#first) | Transfer of the power marginal, stabilized disagreement and the admissible moving offsets. |
| [Finding](#finding) | [Second continuous marginal](../../ledger/Yin_L_G0462_v128.md#continuous) | A nonzero discrepancy forces a binomial of degree \(N+O(p)\). |
| [Finding](#finding) | [Second mixed marginal](../../ledger/Yin_L_G0462_v128.md#mixed) | Negative-tail coefficients, Parseval, and joint concentration on two binomial root sets. |
| [Finding](#finding) | [Ordered Littlewood inequality](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i), constant \(1/26\), ordered integer frequencies and normalized Haar measure. |
