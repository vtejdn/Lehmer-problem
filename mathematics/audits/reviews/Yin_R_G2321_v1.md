---
author: Yin
---

# Independent review of the bounds for exceptional depths on rays

## Finding

I found no mathematical gap in the full argument of [C917 v242](../../claims/Yin_C_G0917_v242.md#statement) for (1)–(4), the simultaneous cutoff and the stated supplementary estimates.
The bounds hold for each fixed choice of the data, with absolute constants independent of the coefficients, exponents, pole locations and masses.
The lower bound for the polynomial uses its coefficient sum at the same depth.
The estimate leaves the order of contact in the rational approximation problem and the unrestricted Mahler measure question unresolved.

I performed this review at 2026-12-27T13:47 UTC as an isolated agent for Sheng Yin with no role in developing the proof.
I checked the entire working file with SHA-256 `4514D69CEAD0ED18A02799A357B92F492A2AAF72EEE86860FEDDDDA788C494D6`.
I first read the candidate and the mathematical sections of its cited inputs, limiting BS13 to the theorem statement in the source unit.
I formed my findings before reading the crossing estimate's decision or the source unit's assessment and inspection notes.
I then checked the [selected decision in C345 v956](../../claims/Yin_C_G0345_v956.md#decision-rational-prefix) for the scope of its radius estimate and inspected the displayed theorem on the cited journal page.
I used no earlier project proof review as evidence.
This finding covers the intermediate claim only.

### The Green function and the crossing radius

The strip in the introduction has area \(\varepsilon\) for probability arclength and reaches depth \(R+\varepsilon\) as a supremum on every ray.
This verifies the distinction between the area in C917 v236 and the quantity bounded in (1).
The kernel formulas agree with the area calculation in that section.

For \(0<y\le1\) the denominator of \(K_y\) is at least \(y^2/2+2d^2/\pi^2\), and for \(y\ge1\) the kernel is at most \(\coth(1/2)\).
If \(y>2\lambda\), the logarithmic derivative on the integration interval is \(K_v\), with \(v/(v^2+d^2)\le6y/(y^2+d^2)\).
The factor \(1/2\) in \(G\) gives the weight \(\lambda\) after integration over length \(2\lambda\).

For the whole range \(0<y\le2\lambda\), the difference of the two hyperbolic cosines is \(2\sinh y\sinh\lambda\le4\lambda^2e^{3\lambda}\).
For \(d>0\) the quotient inside the logarithm is therefore at most \(e^{3\lambda}(1+2\pi^2\lambda^2/d^2)\).
This estimate remains uniform as \(y\) approaches \(\lambda\), including when a pole occurs at the endpoint of a depth interval.
At \(d=0\) the infinite majorant is allowed.
The angular distance has density \(1/\pi\) on \([0,\pi]\) under \(\nu\).
Substitution of \(d=\lambda t\) gives the prefactor \(\lambda/(2\pi)\) in the integral of \(L_\lambda\).
The integrand is bounded by a constant times \(1+|\log t|\) at zero and by \(2\pi^2/t^2\) for \(t\ge1\).
Thus the bound costs \(O(\lambda)\) even for a pole close to the boundary, and repeated poles contribute additively.

I checked (3) of C345 v956 directly with its probability Haar measure and angular distance in radians.
For nonzero \(\sigma\), continuity, strict decrease in depth and decay to zero give equality at every positive crossing and \(r_\rho\le\sqrt{M/\rho}\).
At positive \(s\) the condition \(r_\rho\ge s\) is equivalent to \(J_\sigma(\theta,s)\ge\rho\), giving measurability.
If every dyadic ball failed the mass test (4) there, the annular sum would give \(\rho\le(\rho/4)\sum_{j\ge0}(j+1)^{-2}<\rho\).
For a fixed \(j\), the disjoint selection covers the qualifying centers by tripled balls with \(r_\rho\le 2^{1-j}r_i\) for the corresponding selected radius \(r_i\).
Indeed each discarded radius is at most twice the selected one, and infinitely many disjoint balls have radii tending to zero, so every positive radius is eventually handled.
The probability of a tripled ball is at most \(3r_i/\pi\), also when it fills the circle.
The integral cost is \(O(2^{-j}\sum_i r_i^2)\), bounded by \(O(2^{-j}(j+1)^2M/\rho)\) by the mass test and disjointness even for atoms.
Summation proves the required first moment, and zero mass gives zero radius.

With \(\sigma=f+\sum_j\lambda_j\delta_{\phi_j}\), either \(y<2C_0(M+L)/g\) or \(J_\sigma(\theta,y)>g/(2C_0)\) at each exceptional depth.
The sum of the two resulting upper bounds on depth has integral \(O(M/g)\), proving (1).

### Growth and interpolation

I accept the Turán–Nazarov inequality as stated in BS13, Theorem 2.1, printed page 556, page 3 of the retained author-hosted journal edition.
I checked the formula visually against [BS13 U001](../literature/BS13/Yin_U001.md#bs13-u001), whose inspected file has SHA-256 `B6E4D515DCBE6EFE991060373B664C6D92B2EB8F4AB3E99FC9C5D7423E3DF506`.
It allows complex exponents and coefficients on a real interval, ordinary suprema, a measurable subset of positive length, exponent \(m-1\) and an absolute \(A\).
The exponential factor uses the largest absolute real part.
My source inspection covers the statement and both uses.
I did not audit Nazarov's original proof.

Removing \(z^{n_0}\) multiplies the numerator and denominator of the defining ratio by the same \(e^{n_0y}\).
For \(k\ge1\), distinct integer exponents give \(D\ge k\).
On one period the exponential factor is one, and Fourier extraction gives a supremum at least \(\ell_a/m\).
Thus a sublevel set of positive length has probability at most \(A m^{1/k}e^{-t/k}\le2A e^{-t/k}\), proving (5) with the zero-length case automatic.
The comparison with C917 v240 concerns extraction of a coefficient on a fixed circle.
Here the largest weighted coefficient controls the full sum up to the factor \(m\).

On each segment \(x\xi\) with \(|\xi|=1\), \(0\le x\le5\), the exponents \(hn_j\xi\) have absolute real parts at most \(hD=k\).
Using \([0,1]\) inside \([0,5]\) gives (6) with \(C_1=5Ae^5\) for every center and direction.
The disk maximum \(M_1\) is positive since the exponential image of the disk contains infinitely many points and \(B\) has finitely many zeros.

For \(q=Qk\) the first \(j-1\) choices exclude length at most \((j-1)|E|/q<|E|\) at step \(j\le q\).
Sorting the chosen imaginary parts gives \(|w_j-w_l|\ge |j-l||E|/(2q)\) regardless of the real parts.
Only finitely many witnesses are needed, so there is no measurable selection assumption on their depths.
Strict smallness and \(t\ge0\) keep the maximizing \(u\) distinct from every node.
The residues of the rational factor in (8) are \(1\) at \(u\) and \(-A_j(u)\) at \(w_j\), and its partial fraction difference vanishes at infinity.
The entire power series and the geometric series converge absolutely and uniformly on the contour, justifying the stated integration.

The contour length and distance to \(u\) give the factor \(5/4\), and each product factor costs at most \(1/2\).
Consequently the error is at most \((5/4)4^{-k}M_1\le5M_1/16\) once \(2^Q\ge4C_1\).
The product of the node separations supplies \((j-1)!(q-j)!\) in the denominator after factoring out \((|E|/(2q))^{q-1}\).
Summing and applying the factorial bound gives \(\sum_j|A_j(u)|\le(8q/|E|)^{q-1}/(q-1)!\le(16e/|E|)^{q-1}\), since \(q\ge2\).
Hence \(|E|\le16e\,2^{1/(q-1)}e^{-t/(q-1)}\le32e\,e^{-t/(Qk)}\), establishing (7) with an absolute rate.

### Short intervals and the two tails

With \(h=k/D\), each rectangle over an angular interval \(J\) maps to \(|\Re w|,|\Im w|\le1/2\).
If \(M_1<e^{-t/2}\ell_a\), the entire interval belongs to the event in (5) at level \(t/2\), so one application of (5) bounds the union of all such intervals.
Otherwise \(\ell_y\le\ell_a\) gives \(|F(w)|<e^{-t/2}M_1\) at any witness.
The angular event is a union of open sets intersected with \(J\), and its affine image is measurable.
Rescaling (7) costs \(h\) in length, which cancels against at most \((2\pi+1)/h\) intervals.
This proves (9) including \(a=0\) and either endpoint.
For \(n=\lceil p\rceil\) the tail integral gives \(C n!(k/c)^n\) for the \(n\)-th moment.
Probability normalization, \((n!)^{1/n}\le n\) and \(n\le2p\) yield the stated \(L^p\) bound.

A strict exceedance of \(u\) by the supremum supplies a witness \(y>u\), including for an infinite supremum.
Summing (9) from \(u\) with thresholds \(g(u+jh)\) gives ratio \(e^{-cg/D}\).
The reciprocal denominator is at most \(1+D/(cg)\), proving (10).

For (11), fix \(t\ge4k\).
Each index is retained on an intersection of closed half-lines in the depth variable.
There are at most \(2m\) finite endpoints from these intervals, and separating them and zero into singletons still leaves \(O(m)\) pieces including the last unbounded one.
The discarded sum is at most \(m e^{-2t}\ell_y\le e^{-t}\ell_y\) because \(m\le2^k\).
Thus the retained ratio at a witness is at most \(2e^{-t}/(1-e^{-t})<e^{-t/2}\), since \(2e^{-t/2}+e^{-t}<1\) for \(t\ge4\).
This rules out a single retained term.

For \(p+1\ge2\) retained terms the two extreme log magnitudes both lie within \(2t\) below the maximum.
Their difference stays in \([-2t,2t]\) and has slope of modulus \(D_S\), giving length at most \(4t/D_S\).
This excludes an unbounded piece with two or more retained terms.
At most \(1+4t/p\) intervals of length \(p/D_S\) cover each such piece, including a singleton.
On every covering interval one uses the same fixed polynomial \(B_S\), even if the cover extends past the piece.
The implication from a witness is needed only inside the piece.
After the monomial shift, (9) applies with \(D_S\ge p\ge1\) and threshold \(t/2\).
Boundedness of \((1+4x)e^{-cx/4}\) for \(x=t/p\ge0\) absorbs the count of intervals and leaves the bound \(C e^{-ct/(4k)}\) since \(p\le k\).
This use of (9) precedes any use of (11) and needs no induction.
Summing over pieces proves (11), with \(t<4k\) covered by enlarging an absolute constant.

Taking the smaller bound from (10) and (11) at the common smaller rate gives (3) because \(\min(1+D/g,m)=1+\min(D/g,k)\).
For \(x=\min(k,D/g)\) and \(A_0=C(1+x)\ge1\), integration of the tail capped at one gives \(k(1+\log A_0)/(cg)\).
Since \(1+\log A_0\ll\log(2+x)\), \(k\le s\) and \(D\le N\le sN\), both bounds in (2) follow.
A monomial has \(Z=0\) identically.

### Simultaneous depths and scope

The convolution is continuous on compact positive depth intervals by uniform kernel continuity and finite mass.
At a pole the Green numerator remains positive as the denominator vanishes, and at a polynomial zero the strict modulus inequality persists locally.
Thus both strict exceptional conditions are open.
Rational depths suffice for the suprema, and a finite positive supremum cannot be exceptional since openness would give a larger witness.
Together with the empty-set convention this proves (4) including equality at the cutoff.
The integrals imply finiteness almost everywhere, and using \(g/2\) in both bounds gives the claimed sum estimate.

For \(M>0\), Markov's inequality at \(2CM/(g\delta)\) costs at most \(\delta/2\).
For \(k\ge1\), substitution of \(k\log(2C(1+x)/\delta)/(cg)\) into (3) costs at most \(\delta/2\).
The logarithm is bounded by an absolute multiple of \(\log((2+x)/\delta)\) for \(0<\delta<1\).
Zero mass and monomials require no removal, so a single enlarged constant gives the prescribed simultaneous depth on a set of probability at least \(1-\delta\).

For \((1-z)^k\) and \(g\ge k\), the stated arc has probability \(1/(4\pi)\).
At \(y=k/(4g)\) one has \(|1-z|\le1/2\) and \(\ell_y\ge1\), giving \(Z\ge k\log 2>gy\) and mean exceptional depth at least \(k/(16\pi g)\).
This checks the claimed linear scale for \(D/g\le1\).
The example leaves the logarithmic loss for growing \(k\) and \(D/g\) undecided, and scalar invariance of \(Z\) leaves the size of \(\ell_y\) unrestricted.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C917 v242 statement](../../claims/Yin_C_G0917_v242.md#statement) | I checked the quantifiers, normalizations, degenerate cases, bounds (1)–(4) and simultaneous cutoff. |
| [Finding](#finding) | [C917 v242 motivation](../../claims/Yin_C_G0917_v242.md#origin) | I checked the strip example and distinguished the two proof inputs from the contextual comparisons. |
| [Finding](#finding) | [Ray cutoffs](../../claims/Yin_C_G0917_v242.md#rays) | I checked openness, measurability, inclusion of the cutoff, both probability thresholds and the sum estimate. |
| [Finding](#finding) | [Green majorant](../../claims/Yin_C_G0917_v242.md#green) | I checked both depth ranges, angular integration at the singularity and the crossing argument for the combined measure. |
| [Finding](#finding) | [Disk growth](../../claims/Yin_C_G0917_v242.md#growth) | I checked the monomial shift, Fourier extraction and both exponential polynomial estimates (5) and (6). |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0917_v242.md#nodes) | I checked selection at variable depths, identity (8), its remainder and the uniform constants in (7). |
| [Finding](#finding) | [Short intervals](../../claims/Yin_C_G0917_v242.md#sparse) | I checked the two cases for each angular interval, change of scale, endpoints, (9) and the moment estimate. |
| [Finding](#finding) | [Depth summation](../../claims/Yin_C_G0917_v242.md#tail) | I checked the witness implication and the geometric sum in (10). |
| [Finding](#finding) | [Term restriction](../../claims/Yin_C_G0917_v242.md#terms) | I checked the partition, omitted mass, reduced spans, covering count, (11), the minimum in (3) and tail integration for (2). |
| [Finding](#finding) | [Scale and limitations](../../claims/Yin_C_G0917_v242.md#limits) | I checked the example and the scope of the relative lower bound. |
| [Finding](#finding) | [C345 v956 normalization](../../claims/Yin_C_G0345_v956.md#statement) | I matched the probability Haar convention used in the radius integral. |
| [Finding](#finding) | [C345 v956 crossing estimate](../../claims/Yin_C_G0345_v956.md#radius) | I checked the proof of (3) for finite positive measures and its use with the atomic additions and threshold \(g/(2C_0)\). |
| [Finding](#finding) | [BS13 U001](../literature/BS13/Yin_U001.md#bs13-u001) | I verified Theorem 2.1 on printed page 556 and its hypotheses for the circle and the complex directions. |
| [Finding](#finding) | [C917 v236 area estimate](../../claims/Yin_C_G0917_v236.md#area) | I checked the kernel conventions and the area interpretation of (11)–(13) as context only. |
| [Finding](#finding) | [C917 v240 circle estimate](../../claims/Yin_C_G0917_v240.md#sparse) | I checked the fixed-circle coefficient comparison as context only. |
