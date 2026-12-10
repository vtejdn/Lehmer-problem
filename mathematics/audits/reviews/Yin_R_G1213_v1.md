---
author: Yin
---

# Review of the cyclotomic grid comparisons for bounded type IV limits

At 2026-12-10T15:18 UTC the reviewer checked the four submitted sections for physical version 14 and the source interfaces listed below.
The reviewer earlier examined the endpoint and prefix results in physical versions 9 and 10, and did not participate in developing the present limit or grid construction.
The new argument was supplied without a development discussion.
For the two sign conditions the reviewer inspected the corresponding sections submitted for physical version 13 and compared them with the registered text.

<a id="finding"></a>
## Positive limits, integral odd grids and the optimal degree

The result holds for the locally uniform limit of each convergent subsequence specified in the statement.
It gives strict endpoint comparisons for arbitrary finite prefixes of that limit.
For a genuine witness on the subsequence the pole at \(1/\tau_i\) survives in \(U_i\), since its numerator has its sole open-disk zero at \(1/r_{P,i}<1/\tau_i\).
Thus \(H_i=\operatorname{ord}_0(U_i-U_*)\) is finite, and stabilization of every fixed integral coefficient gives \(H_i\to\infty\).
At \(H=H_i\) the comparison agrees with the witness up to degree \(H_i-1\).
The earlier absolute prefix inequality applies eventually and gives \(H_i\log\tau_i=O(1)\).
The constructed outputs are cyclotomic throughout.
Existence of a sequence of genuine witnesses with \(\tau_i\to1\) remains a hypothesis.

For each genuine input the signed residues give \(m_{0,i}=\sum c_{i,\xi}-\gamma_i\) and \(m_{1,i}=\sum \xi c_{i,\xi}-\lambda_i\gamma_i\).
Hence \(\lambda_i m_{0,i}-m_{1,i}\) is the mass of the positive measure with weights \((\lambda_i-\xi)c_{i,\xi}\), and its Cauchy transform is \((\lambda_i-y)(M_i-1)+m_{0,i}\).
The first two Laurent coefficients stabilize as integers under the integral change of local coordinate.
The delay-one Pisot formula for sufficiently small output gives \(m_{0,i}=1-|H_i^{\rm Pis}(0)|\le0\), with \(H_i^{\rm Pis}\) the Pisot minimum.
Also \(4m_{0,i}-m_{1,i}=\sum(4-\xi)c_{i,\xi}+(\lambda_i-4)\gamma_i>0\), so its eventual integral value \(B\) is at least one.
Bounded mass on \([0,4]\) gives weak compactness.
At fixed \(y\) outside the cut the inner branch eventually avoids the exterior pole, and convergence identifies the limiting Cauchy transform.
All moments on the compact interval determine the measure uniquely.
On \(y=-s<0\) the two polynomials \(Q_i,F_i\) have the same sign on the inner branch \(-1<z<0\), by their constant terms and absence of roots there.
The identity \(2M_i-1=(1+z)Q_i/F_i\) gives \(M_*(-s)\ge1/2\).
Consequently \(-K(-s)=(4+s)(1-M_*(-s))-m_0\le(4+s)/2-m_0\).
Monotone convergence proves the inverse-moment bound and excludes an atom at zero.

The symmetric circle lift preserves the mass, also at the two branch points.
The generating identity gives constant term \(B\) and coefficients \(2\widehat\nu_j\) at positive indices.
After substituting \(y=2+z+z^{-1}\), the pole at zero is removable and the integral formal series for \(M_*\) gives integral coefficients of the transform.
All its other finite poles are torsion points by rationality of the bounded-input limit.
Partial fractions on each residue class of a common order and the bound \(2B\) make the positive-frequency coefficients eventually periodic.
The Cesàro average of \(v^j\widehat\nu_j\) extracts the actual nonnegative atom at \(v\), for every root \(v\) of that period.
Subtracting these masses leaves a positive symmetric measure with finitely supported Fourier coefficients, hence a continuous nonnegative trigonometric polynomial times Haar measure.
Periodicity extends integrality of twice the atomic Fourier coefficients to every integer, and subtraction gives the same for twice the density coefficients, including at zero.
Writing the symmetric density as a polynomial in \(x\), finiteness of the inverse moment forces it to vanish at \(w=-1\), where \(x\) vanishes quadratically in the angle.
The quotient \(g=L/x\) is therefore a polynomial in \(x\), including when \(L=0\).

On the odd grid the Fourier coefficients of the sampled density are precisely the alias sums of its coefficients at indices congruent modulo \(n\).
This proves the half-integrality at every index, exact agreement for \(|j|<n-b\), and preservation of mass for \(n>b\).
The grid omits \(-1\) and integrates \(g(x)\) exactly once its frequencies are smaller than \(n\), so it preserves the full inverse moment including the fixed atoms.
Formula (2) recovers \(K_n\) in \(z\mathbb Z[[z]]\).
Both \(1/(y-4)=z/(1-z)^2\) and the solution at zero of \(z=y^{-1}(1+z)^2\) have integral coefficients, giving the claimed series of \(M_n\) in \(y^{-1}\).
The Galois-stable grid traces and the full orbits of the fixed torsion atoms supply a monic integral denominator, with an extra copy of \(y-4\) permitted.
After multiplication the remaining polynomial has integral Laurent coefficients at infinity, so it is integral and monic.
Gauss's lemma gives the reduced monic pair of equal degree.
There are \((n+1)/2\) grid traces and only a fixed number of additional denominator factors.

At an interior support point the residue of \(M_n\) is \(\rho_n(\{x\})/(4-x)>0\).
At \(4\) the leading double-pole coefficient is \(-\rho_n(\{4\})\) if that mass is positive.
Otherwise the simple residue is \(m_0-\sum_{x<4}\rho_n(\{x\})/(4-x)<0\), using \(B>0\).
Thus \(M_n(4+)=-\infty\) in both cases and \(M_n(4-)=-\infty\) in the double case.
The inverse moment gives \(M_n(0)\ge1/2\).
For each level \(0,1/2\), one finds a root above \(4\), one in each interval ending at an interior pole, and a further compact root just before \(4\) in the double case, allowing the first compact root at zero for the upper level.
These are distinct locations numbering the full degree of the level polynomial, so each root is simple and there are no others.
The level order reverses between the compact intervals and the exterior interval.
It yields strict alternation on the semicircle and the larger exterior root in \(Q\).
At equality \(M_n(0)=1/2\), \(2A-C\) has a simple root at \(y=0\), which lifts via \(y=(z+1)^2/z\) to a double root at \(-1\).
The other input has only its forced simple root there.
Since \(A,2A-C\) are coprime and both are nonzero at \(4\), \(z+1\) is the entire common factor in this case.
After cancellation \(Q\) has both circle endpoints as simple roots and the intervening roots alternate.
In each case direct subtraction gives the stated complete output and preserves both quotients.

Taking the first odd order beyond the required cutoffs gives \(n=H+O_{U_*}(1)\).
Frequency matching and \(2(1-z)U-(1+z)V=1\) then give the asserted order of agreement for both functions.
If the density vanishes, the atomic construction yields an exact finite endpoint.
Conversely a finite endpoint makes \(K\) rational in \(y\).
For a polynomial \(D\) clearing its poles, the vanishing moments of \(D(x)d\rho(x)\) imply \(\int D^2\,d\rho=0\), so the density must vanish.
Otherwise \(PD_*+FA_*\) is a nonzero polynomial of degree at most \(d+\max(\deg D_*,1+\deg A_*)\) divisible by \(z^H\).
This supplies the lower bound \(d\ge H-O_{U_*}(1)\) for every eligible finite comparison and proves the claimed optimal leading constant.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Finite prefixes of a bounded limit](../../claims/Yin_C_G0914_v14.md#prefix) | Hypothetical shrinking sequence, rational limit, finite witness versus endpoint, optimal degree and witness prefix bound. |
| [Finding](#finding) | [Positive trace measure](../../claims/Yin_C_G0914_v14.md#measure) | Signed residues, mass, uniqueness of the weak limit, negative-axis inequality and endpoint at zero. |
| [Finding](#finding) | [Torsion atoms and density](../../claims/Yin_C_G0914_v14.md#density) | Integral Chebyshev series, periodic coefficients, atomic masses, symmetry, positivity and removal of the zero of \(x\). |
| [Finding](#finding) | [Odd-grid realization](../../claims/Yin_C_G0914_v14.md#grid) | Exact moments, inverse moment, integrality, degree, pole signs, both interlacing parities, cancellation, finite realization and matching lower bound. |
| [Finding](#finding) | [Bounded-input limits](../../claims/Yin_C_G0914_v8.md#limits) | Locally uniform normalized limits, integer coefficients, rationality and torsion poles. |
| [Finding](#finding) | [Absolute prefix bound](../../claims/Yin_C_G0914_v10.md#prefix) | Definition of strict endpoint and \(H_i\log\tau_i\) bound, allowing either endpoint parity. |
| [Finding](#finding) | [Signed resolvent](../../claims/Yin_C_G0914_v10.md#index-one) | Finite rational trace representation, positive compact residues and single negative exterior residue. |
| [Finding](#finding) | [Chebyshev moments](../../claims/Yin_C_G0914_v12.md#moments) | Normalization of the lifted Fourier coefficients and the generating identity. |
| [Finding](#finding) | [Integral initial moments](../../claims/Yin_C_G0914_v13.md#criterion) | Positivity and eventual integrality of \(4m_0-m_1\). |
| [Finding](#finding) | [Initial Pisot coefficient](../../claims/Yin_C_G0914_v13.md#trigger) | Eventual sign \(m_0=1-q\le0\) on the genuine near-one sequence. |
