---
author: Yin
---

# Comparing the exterior roots in a type IV Salem representation

On 2026-12-10T13:34 UTC a reviewer outside the development of G0914 physical version 8 independently checked its three fixed sections against the cited material.
The review used the formal claim and the earlier mathematical interfaces listed below.

<a id="finding"></a>
## Two interior evaluations determine the separation and constrain bounded limits

Both comparisons in (1) hold for every monic type IV Salem representation in the stated orientation, with absolute constants.
The near-one assumption enters the absolute lower bound for the first gap, the multiplicative separation of the two input radii and the arithmetic limit argument.

The fixed ordering puts \(s=1/\theta\) and \(t=1/r_P\) in \((0,1/\rho_0]\) and strictly below the first positive zero \(1/\tau\) of \(F\) in the disk.
The constant terms and the defining equation for \(F\) give \(U(0)=V(0)=1\) and \(2(1-z)U-(1+z)V=1\), including both signs.
For a reciprocal pair \(r,1/r\), its constant-one factor divided by \(I_r\) is \((1-z/r)^2\).
After this replacement the other factors are normalized circle factors, with multiplicities preserved, so each \(O_J\) and its inverse are holomorphic in the disk and \(O_J(t)\) is positive on the real interval.
On the boundary \(|I_r|=r\), hence the log of the quotient after removing these factors is exactly the difference of centered logs for the full polynomials.
The earlier full arc comparison bounds its \(L^2\) norm absolutely for every radius: the projected part is a Hilbert transform of a bounded counting primitive, and each conjugate radial pair changes the nonzero Fourier coefficients by \(O(1/j)\).
The near-one cutoff in the separate tail conclusion of that earlier argument is unnecessary for this estimate.
Each remaining linear factor has logarithmic Taylor coefficients of absolute value at most \(1/j\), so its real logarithm is the Poisson extension even for repeated boundary zeros or poles.
The zero boundary mean removes the constant Fourier mode of the Poisson kernel, and Parseval gives \(\|P_z-1\|_2^2=2|z|^2/(1-|z|^2)\) for probability measure.
In particular \(O_J(u)\) and \(1/O_J(u)\) both equal \(1+O(u)\) throughout \(0\le u\le1/\rho_0\).

With \(D=Q/(z-1)\), the equality \(P(\theta)=D(\theta)\) and the reciprocal degrees \(d,d-1\) give \(P(s)=sD(s)\).
The linear identity then yields \(V(s)=-1/(1-s)\) and \(U(s)=-s/(1-s)^2\), whereas \(U(t)=0\) gives \(V(t)=-1/(1+t)\).
Substituting \(I_{r_P}/I_\tau\) at \(s\) and \(I_{r_Q}/I_\tau\) at \(t\) gives exactly (4), including the factors \(1-s/\tau\) and \(1-t/\tau\) in the denominators.
All right-hand factors and reciprocals stay bounded on the stated interval, independently of \(\theta-\tau\), and the errors when multiplied are \(O(s)\) and \(O(t)\).
Taking, for example, \(\tau\le(1+\rho_0)/2\) bounds \(1-\tau/\theta\) and \(1-\tau/r_P\) below by \((\rho_0-1)/(2\rho_0)\).
The second ratio therefore gives the asserted bounds on \(r_Q/r_P\).
If \(\tau\) stays bounded and \(r_P\) escapes, the first comparison bounds \(r_P-\theta\), whence \(\theta\) escapes and the relative formulas yield \(r_P=\theta+1+O(1/\theta)\) and \(r_Q=2r_P+O(1)\).

On a convergent bounded-radius subsequence the compact estimates for \(O_J\) and its inverse give simultaneous normalized, zero-free limits after extraction.
The possible poles at \(1/\tau_i\) eventually leave each closed subdisk, and \(I_{\tau_i}\) and its inverse converge there to one.
Each limiting quotient thus has just the specified simple interior zero, satisfies the common linear identity, and has eventually constant integer Taylor coefficients at each fixed order by Cauchy's formula.
Poisson contraction bounds all radial \(L^2\) norms of the real logarithm of the limiting \(O_J\).
Since \(|I_r|\le r\), the radial means of the positive log of each limiting quotient are bounded, as required for Cantor's theorem.
The shift-lattice result applies to each resulting rational series itself and gives a cyclotomic denominator normalized at zero.
The numerator is integral by multiplication of formal series and has constant coefficient one.
Its reversal is therefore monic and has only one exterior zero, simple and real, even if the numerator's leading coefficient has magnitude greater than one.
If a conjugate of that root lies on the circle, it is nonreal by irreducibility, and its complex conjugate is its inverse.
The irreducible minimum and its reversal then share a root, so reciprocal pairing forces all conjugates other than the exterior root and its inverse onto the circle.
In the remaining case the exterior root is Pisot, including the possible integer case.
This applies separately to both bounded limiting radii and imposes no existence assertion on the near-one branch.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Input separations](../../claims/Yin_C_G0914_v8.md#radii) | Universal relative comparison, near-one absolute and multiplicative separation, and the unbounded-input asymptotics. |
| [Finding](#finding) | [Disk evaluations](../../claims/Yin_C_G0914_v8.md#outer) | Normalizations, full-factor boundary estimate, Poisson constant and both exact ratio identities. |
| [Finding](#finding) | [Bounded limits](../../claims/Yin_C_G0914_v8.md#limits) | Moving pole, simultaneous extraction, integral coefficients, rationality and the two arithmetic possibilities. |
| [Finding](#finding) | [Type IV order](../../claims/Yin_C_G0904_v189.md#statement) | Monic orientation, placement of the output and intermediate root, and the Pisot lower bound. |
| [Finding](#finding) | [Intermediate polynomial](../../claims/Yin_C_G0904_v189.md#pisot) | Exterior Pisot zero of the difference and evaluation after reciprocal substitution. |
| [Finding](#finding) | [Complete factors](../../claims/Yin_C_G0914_v4.md#core-moments) | Simple exterior pairs of both inputs and the output with complete circle factors. |
| [Finding](#finding) | [Full log comparison](../../claims/Yin_C_G0914_v7.md#input-tail) | Unconditional absolute centered \(L^2\) distance from angular comparison and radial-pair correction. |
| [Finding](#finding) | [Bounded characteristic](../literature/Can63/Yin_U001.md#bounded-characteristic) | Holomorphic positive-log radial criterion. |
| [Finding](#finding) | [Integer series rationality](../literature/Can63/Yin_U001.md#cantor-rationality) | Bounded characteristic and integral Taylor coefficients. |
| [Finding](#finding) | [Possible finite poles](../../claims/Yin_C_G0345_v104.md#classification) | Integral shift lattice, roots of unity and normalized cyclotomic denominator. |
