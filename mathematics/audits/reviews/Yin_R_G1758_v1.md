---
author: Yin
---

# Independent whole-proof review of the first lacunary zero disk for G0917 v162

## Finding

At 2026-12-13T12:44 UTC, a separate Codex reviewer for Yin found **no mathematical gap** in the [statement and complete proof](../../claims/Yin_C_G0917_v162.md#statement) of Yin_C_G0917_v162, SHA-256 `BB4911598A1F981978FF70A7958E847AB3D85DA321D4E3FA3B81545D385DC9AB`.
The reviewer took no part in development, received no proposer discussion and formed the findings from the fixed text, direct calculations and the cited originals before consulting the Sha23 source unit.
No prior project verdict is used.
The finding supports adoption of this precise statement and argument, with the source qualification below.
It makes no assessment decision.

### Source scope and radius

I checked [VG24, arXiv:2401.05843v1](../../literature/pdf/VG24--arxiv-v1.pdf), p. 12, (4.1)–(4.3), and pp. 15–18, Lemma 4.7, Theorem 4.8, (4.11)–(4.20) and Corollary 4.9.
The gap convention, upper half-plane root of least argument, circle and geometric comparison agree with the source.
The local proof treats arbitrary allowed exponent sequences, proves the estimates at finite \(n\) and uses neither the asymptotic comparison nor any Salem-number conclusion.
For \(Y=e^{\pi/a}\) the derivative of \((Y-1)/(Y(2Y-1))\) has numerator \(1-2(Y-1)^2\) over a positive square.
There is just one maximum on \(1<Y\le e^\pi\), at \(Y=1+1/\sqrt2\), giving \(\pi/a_{\max}=c\).
The maximum value is \(3-2\sqrt2\), between \(0.17157286\) and \(0.17157288\) by squaring bounds on \(\sqrt2\).
VG24 p. 15 prints \(0.171784\ldots\) for that value.
This discrepancy does not affect the maximizer or enter v162.

The sole substantive theorem input is the [disk form of Rouché's theorem](../literature/Sha23/Yin_U001.md#rouche-disk).
I checked [Shapiro's notes of 14 May 2023](../../literature/pdf/Sha23.pdf), Theorem 7.43 on p. 81 and Corollary 7.44 with its proof on pp. 83–84.
For functions holomorphic near a closed disk, strict domination of the difference by the base modulus on its circle keeps the straight interpolation nonzero there.
The argument-principle integral is continuous in the interpolation parameter and counts interior zeros by order, hence is constant.
I accept the argument principle at its statement without auditing its underlying proof.
The source unit agrees at this scope and the cited passages suffice for the actual uses.

### Branch and center estimates

For \(0<\theta<\pi/3\) and \(\rho\ge1\), \(1-2\rho\cos\theta<0\) excludes a root.
The ratio \(\rho^n/|1-z|\) on \(0<\rho\le1\) crosses one exactly once, since its endpoint limits are zero and \(1/(2\sin(\theta/2))>1\) and its interior logarithmic derivative is positive by
\[
 \Re\frac{z}{1-z}+\frac12=\frac{1-|z|^2}{2|1-z|^2}>0.
\]
Strict crossing and continuity give continuous dependence on the angle.
Here \(1-z\) is in the fourth quadrant, so \(0<A<\pi/2\) puts \(n\theta+A\) strictly below and above \(2\pi\) at \(3\pi/(2n)\) and \(2\pi/n\), respectively.
At an intermediate angle the radial and phase equations therefore give \(z^n=1-z\).
On \(\Re v<0\), \(1-e^v\) stays in the right half-plane.
The difference quotient of the principal-log map in the proof is an average of \(n+e^v/(1-e^v)\) on a segment, with real part greater than \(n-1/2\).
Thus the value \(2\pi i\) occurs only once.
At any positive angle up to \(2\pi/n\) the phase is in \((0,5\pi/2)\), so a root there must give that value.
This proves minimality, uniqueness and the identification needed for both small disks.

I checked the numerical inequalities by integer and rational arithmetic.
The bounds \(3.14<\pi<3.142\) follow, for instance, by truncating the two arctangent series for \(\pi/4=\arctan(1/2)+\arctan(1/3)\) at degrees seven and nine.
Squaring gives \(1.7071<e^c<1.7072\).
In the exponential test the successive ratios after the first omitted term are at most \(t/10\).
The degree-eight sum with the stated tail at \(0.5347\) is below \(1.70694\), and the sums alone at \(0.535\) and \(1.78\) exceed \(1.70744\) and \(5.9292\), respectively.
These certify the logarithm bounds.

For \(n\ge34\) both positive factors of the lower bound for \((n-1)\log(1+1.9/n)\) increase, and their product at 34 exceeds \(1.7925\).
Thus \(b\ge0.170\) forces \(1<U<1+1.9/n<1.056\).
The cubic bound gives \(\sin\theta>0.99\theta\), while \(n(U-\cos\theta)<1.9+2\pi^2/34\).
Even using \(3.14\) in the numerator and \(3.142\) in the denominator gives \(\tan A>1.879\), whereas \(\sin 1\le1-1/6+1/120<0.85\) and \(\cos 1>1/2\).
Hence \(A>1\), and substituting \(n\theta<2\pi-1\) into the exact expression for \(b^2\) gives \(b^2<0.02863<0.170^2\), a contradiction.

For the two rational centers put \(d=10^6\) and \(u=A_0+iB_0\).
After step \(j\) in (6) the represented Gaussian integer is \(d^{l-j}\sum_{k=j}^l L_k v^{k-j}\), proving the simultaneous update and denominator.
I also expanded \(u^n+(u-d)d^{n-1}\) and \(d^{n-1}+nu^{n-1}\) by the binomial formula, taking squared norms with denominators \(d^{2n}\) and \(d^{2n-2}\).
The floors agree with (6) after scaling the squared moduli of \(G_n(v)\) and \(G_n'(v)\) by \(10^{12}\) and \(10\), respectively.
The last column is \(d^2(r-\epsilon)^2-|u|^2\).

| \(n\) | \((A_0,B_0)\) | Floor for \(G_n\) | Floor for \(G_n'\) | Squared margin |
| --- | --- | --- | --- | --- |
| 32 | \((933136,150875)\) | 3 | 350 | 67123979 |
| 33 | \((934644,146532)\) | 5 | 352 | 55254340 |

Both disks lie in the first quadrant with slopes between \(0.156\) and \(0.162\) by the coordinate bounds of ten units in this scale.
Thus \(n\arg z\) lies between \(32(0.156-0.162^3/3)>3\pi/2\) and \(33(0.162)<2\pi\).
On each circle the constant and Taylor remainder together are bounded by \(3\cdot10^{-6}+1056\epsilon^2/2<5\epsilon\), since the entire disk has modulus below one.
The linear term exceeds \(5\epsilon\) by the derivative floors, so Rouché isolates one root, necessarily \(w\).
The resulting modulus bounds give \(0.9453^{31}<0.17485\) and \(0.9461^{32}<0.16982\).
Bernoulli's inequality gives \(\cos^{n-1}\theta\ge1-2\pi^2(n-1)/n^2>0.402\) for all \(n\ge32\).
Thus \(\rho<\cos\theta\) and \(\Re a>0\).
Since \(1/a=1/w-1\), the formula for \(\Re a\) in the proof of (5) is exact and its lower bound for \(n=32\) exceeds \(1.444\).

### Closed disk, comparison and counts

The vertical distance of \(w\) from the real axis is \(\rho\sin\theta>3\rho/n>c\rho/n\).
On the closed disk the bounds for \(|z|^{n-1}\) are strictly below \(0.29260\) at 32 and \(0.170\cdot1.7072=0.290224\) thereafter.
This gives a neighborhood inside the unit disk for every series and its sections.

Dividing by \(1-w=w^n\) gives exactly \(ah+(1+h)^n-1\).
Rotation by \(e^{-it}\) leaves the \(a\)-term with real part \((c/n)\Re a\) and gives cosine frequencies \(j-1\).
The telescoping bound on these frequencies yields (7), with the exponential majorant for \(D_n\) obtained by summing \(j(j-1)-j+1\) against \(c^j/j!\) from \(j=1\).
Since \(c>1/2\), the stated upper substitution gives \(D_n\le0.28249132<0.283\).
The products \(\prod_{k=0}^{j-1}(1-k/n)/j!\) increase weakly for \(n\ge j\), giving \(E\ge(1+0.5347/32)^{32}>1.69941\).

The gaps give \(m_j\ge n+j(n-1)\), hence the geometric bound in (3) even for a truncated or empty tail.
After division by \(\rho^n\) the numerator is \(b|1+h|^{2n-1}\).
The denominator is at least \(1-bJ^{n-1}>0\).
Raising \(1-2c\Delta/(nJ^2)\) to the power \((2n-1)/2\) gives a factor at most \(e^{-\Delta}\) because \((2-1/n)c/J^2>1.0183\).
The rational upper substitutions in (8) give \(B_{32}<0.70311\) and \(B_n<0.69807\) for \(n\ge33\).
At \(\Delta=0\) the affine lower bound exceeds \(0.699+0.5347/32\) for \(n=32\) and \(0.699\) otherwise.
At \(\Delta=2\) it exceeds \(0.133>0.704e^{-2}\), using \(e^2>19/3\).
The affine bound therefore strictly dominates the chord of \(B_ne^{-\Delta}\) on \([0,2]\), which proves the strict comparison everywhere by convexity.

In the normalized polynomial the linear term has modulus \((c/n)|n+a|\ge c\) and all higher terms together have modulus at most \(e^c-1-c<c\).
Rouché gives count one first for \(G_n\), then for \(f\) and every section through degree \(s\ge n\), including multiplicity.
Uniform convergence on the compact closed disk follows from the geometric majorant.
Every cluster point of the section zeros is therefore a zero of \(f\), and the strict boundary inequality leaves only the unique interior zero.
Compactness gives convergence of the entire sequence.

### Simplicity and limits

For any zero with \(q=|z|^{n-1}\le0.2928\), \(0<|z|<1\) and \(q<1/3<e^{-1}\).
With \(l=n-1\), the derivative of \(t|z|^t\) has the sign of \(1+t\log|z|<0\) for \(t\ge l\).
Termwise differentiation inside the unit disk and \(m_j-n\ge jl\) give both bounds on \(H\) and \(zH'\).
In particular \(|1+H|\ge(1-2q)/(1-q)>0\).
The decreasing polynomial \(1-4q+2q^2\) on this interval has endpoint value \(103/390625>0\), so \(|zH'/(1+H)|<l\) even at equality.
Substitution of the zero equation into \(zf'/(1-z)\) gives the displayed identity and real part greater than \(n-1/2-l=1/2\).
This also applies to every allowed finite section.

The finding covers the analytic conclusions and their stated ranges only.
It identifies no algebraic conjugate, verifies no later consumer proof and supplies no completion review of [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v162.md#statement) | All hypotheses and conclusions for every integer \(n\ge32\), the radius derived from Lemma 4.7, (1)–(3), all sections, convergence and simplicity including the endpoint. |
| [Finding](#finding) | [Branch](../../claims/Yin_C_G0917_v162.md#branch) | Radial solution, principal logarithm, least positive argument and uniqueness in (4). |
| [Finding](#finding) | [Center bounds](../../claims/Yin_C_G0917_v162.md#bounds) | Full proof of (5), both isolating disks, recurrence (6), all rational checks and real-part bounds. |
| [Finding](#finding) | [Boundary and counts](../../claims/Yin_C_G0917_v162.md#circle) | Closed disk, constants, (7)–(8), strict comparison, multiplicity counts and section convergence. |
| [Finding](#finding) | [Simplicity](../../claims/Yin_C_G0917_v162.md#simple) | All zeros in the stated modulus range for finite and infinite series, including equality. |
| [Finding](#finding) | [Sha23 disk theorem](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44, multiplicity convention of Theorem 7.43 and applicability for the isolating disks, trinomial count and perturbations. |
