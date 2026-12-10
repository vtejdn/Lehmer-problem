---
author: Yin
---

# Review of short prime fibers and the plastic Salem transition

On 2026-12-10T20:11 UTC I independently reviewed the three sections of the completed G0147 version 29 candidate.
I previously reviewed the bounded-length small-value and sampling estimates, the cyclotomic removal estimate, and the plastic eighth-order example.
I did not develop the short-fiber method, the logarithmic prime cutoff or the transition estimate in this version.
For version 28 I checked the stated family, counting and remainder interfaces and compared its candidate with the matching registered mathematical text.

<a id="finding"></a>
## The short fiber gives logarithmic prime detection and resolves the isolated transition term

All pair differences of exponents occur among the tested short characters, using either a single coordinate of \(b\) or a difference of two coordinates.
For primitive \(z\) of order \(r\) and an unexcluded \(p\mid r\), every phase from a nonzero pair difference \(h\) has reduced denominator \(r/(r,h)\) divisible by \(p\).
Each exceptional tuple of the small-value descent has at most \(B-1\) coordinates, whose denominators are at most \(X\) and each have at most \(1/\sigma\) prime factors of size at least \(X^\sigma\).
Removing these primes excludes the small-value alternative for every ordered sublist, proving nonvanishing and the common floor \(X^{-C}\).
It does not require a polynomial degree bound in terms of \(X\).

Fix a primitive value of \(z^p\), of exact order \(r/p\).
The \(p\) complex lifts form a rotated \(p\)-grid.
If \(p^2\mid r\) all have order \(r\), and if \(p\parallel r\) exactly one has order \(r/p\), including the lift \(1\) when \(r=p\).
The box division produces a nonzero index difference \(u\bmod p\) and simultaneous signed residues \(c_j\equiv ub_j\bmod p\) with \(|c_j|=O_B(p^{1-1/t})\).
This also works for \(t=1\), giving bounded representatives in that case.
Multiplying grid indices by \(u\) is a permutation and simply changes which index is omitted.
After removal of the monomial \(z^{e_1}\), the resulting Laurent polynomial is exactly the displayed \(U\).
If \(v\cdot b=0\), then \(p\mid v\cdot c\) and \(|v\cdot c|=O_{B,H}(p^{1-1/t})<p\) eventually.
If \(v\cdot b\ne0\), the prime exclusions give \(p\nmid v\cdot c\).
This proves the resonance equivalence on the whole fixed frequency box, including distinctness and nonvanishing of the new frequencies.

The degree span of \(U\) bounds the trigonometric degree of \(|U|^2\).
Unless this squared modulus is constant, its derivative has at most twice that span many zeros on one circle, by the degree of the corresponding ordinary polynomial.
Summing the oscillations of the clipped log on the resulting monotonicity intervals gives variation \(O_{B,C}(p^{1-1/t}\log(2X))\).
Quadrature on the full grid therefore costs \(O_{B,C}(p^{-1/t}\log(2X))\), and deleting one point costs a further \(O_{B,C}(\log(2X)/p)\), even if the deleted point is a zero.
These errors tend uniformly to zero for \(p\ge X^\sigma\), and the retained grid logarithms coincide with their clipped values.
For either continuous parametrization the frequencies are distinct and the absolute value of a Fourier coefficient is at least one.
The measurable-set Turán–Nazarov inequality with pure imaginary frequencies gives sublevel mass \(O_B(v^{1/(s-1)})\), valid for the rotated complex coefficients as well.
Integration against \(dv/v\) below either clipping level gives exactly the exponent \(1/(s-1)\) in the two continuous tail estimates.

The original and rotated short parametrizations have identical Haar means for every character through \(H\).
In the resonant case the rotated factor equals \(z_0^{v\cdot b}=1\); in the nonresonant case both means vanish.
The truncated phase-torus logarithm has Lipschitz constant \(O_B(1/\tau)\), so convolution by the product Fejér kernel costs \(O_B(\log(2H)/(\tau H))\), with no coefficient-sum error because the character means match exactly.
Taking \(\tau=H^{-1/3}\) makes this error and both continuous tails vanish as \(H\to\infty\).
The continuous comparison contributes a fixed-accuracy error independent of \(X\), and the discrete averaging is uniform in the base point of every fiber.
This verifies the order of limits and the stated uniformity in (1).

For \(X=M^{K+1}\) in the prime band, each tested nonzero frequency has size at most \(BHd\) and therefore supplies at most \(O(\log(2+BHd)/\log M)\) excluded primes.
For fixed \(H\), their combined count is \(o(M/\log M)\) when \(M/\log(2d)\to\infty\).
The denominator exceptions also have this size since \((K+1)\xi<1/2\).
Every lift order for \(\Phi_p(X^a)\) is divisible by \(p\) and at most \(ap\le X\).
The deletion estimate applies at each of these orders using the same prime, with error \(O_B(\log(2X)/p)=o(1)\), uniformly over all cyclotomic subproducts.
The nonvanishing and degree identity in the power factorization give the required convex weights \(\varphi(r)/(a\varphi(p))\), without a monicity assumption on the parent.
Thus all powers and residual polynomials are covered by one prime set, and a slow diagonal choice of \(H\) gives vanishing relative exception count and error along the prescribed rate.

For the sharper first-power conclusion, Dobrowolski's theorem applied to the full parent supplies a positive lower bound depending on \(B\) alone.
With \(H\) then fixed and \(M=C_B\log(2d)\), the frequency exception bound divided by the number of band primes is \(O_{B,H}(1/C_B)\).
Choosing \(C_B\) large leaves a positive fraction after the denominator exceptions, and the errors are smaller than half the positive measure for all sufficiently large parent degrees.
A monomial has the claimed primitive logarithms exactly.
For sharpness, \(X^n-X-1\) with \(n=1+\operatorname{lcm}(1,\ldots,Y)\) is a degree-\(n\) irreducible Selmer unit taking value \(-1\) at every root of order at most \(Y\), and \(Y\sim\log n\).
The bound concerns the degree of the bounded-length parent.

For the transition put \(M=Y e^w\).
Since \(M<Y^2\) eventually, each rough order \(m\le M\) has exactly one prime factor \(p>Y\), occurring once, and \(m=pu\) with \(u<Y\).
Partial summation of the prime number theorem yields \(\sum_{Y<p\le M}1/p\sim w/\log Y\): the endpoint and floor terms are \(O(1/\log Y)\), and the prime-number-theorem relative error in the integral is uniformly \(o(1)\) above \(Y\).
In the weighted count \(\varphi(pu)/(pu)=(1-1/p)\varphi(u)/u\).
One may sum first over \(u\le e^w\), using \(\sum_{u\le e^w}\varphi(u)/u^2=w/\zeta(2)+O(1)\), the uniform relation \(\log(M/u)\sim\log Y\), and a lower-end subtraction of at most \(e^w\pi(Y)/M=O(1/\log Y)\).
The factor \(1-1/p\) has relative error \(O(1/Y)\).
This gives weighted mass \((1/\zeta(2)+o(1))w/\log Y\) for every allowed \(w\to\infty\).

At \(X=M^2\) the prime threshold \(X^\sigma<Y\) holds eventually for fixed \(\sigma<1/2\).
The six-term parent's frequency exceptions above \(Y\) cost \(O_{B,H}(\log(2d)/(Y\log Y))=O_{B,H}(1/\log Y)\) in the proportion of multiples.
The exceptional denominators cost \(O(X^\xi/Y)=Y^{-1+2\xi+o(1)}\) with \(\xi<1/4\).
Both errors are \(o(w/\log Y)\) for each fixed \(H\).
On all retained rough conductors each powered lift has this same good prime divisor and lies below \(X\), uniformly for \(a\le Y\).
The exceptional rough logarithms are bounded by \(\log6\) after division by \(a\varphi(m)\), since none of their lifts can have order eight.
Consequently the fixed-\(H\) approximation error is multiplied by the rough mass, and sending \(H\to\infty\) after the limit gives the claimed first-order coefficient.
Choosing a single sufficiently large \(H\) instead gives positivity for every indicated power on every retained rough conductor.

The smooth orders failing to divide the least common multiple have fraction \(O(Y^{-1/2})\) and each has bounded normalized logarithm, since every divisor of eight belongs to the least common multiple eventually.
On its divisors the only exceptional order at exponent \(a\) is \(m_a=8/(8,a)\), with exact full log norm \(E\).
Hence it contributes exactly \(E/(a m_a M)\) in (3).
The union of these exceptional smooth orders over all powers has just four possible elements, so it does not change either relative count at the scale \(w/\log Y\).
The full normalized harmonic sum retains that contribution, and for \(a=1\) it is asymptotic to \(e^{-w}\) because \(E\sim 8Y\).
For example \(w=\log\log\log Y\) makes it dominate \(w/\log Y\).
The simultaneous prime-band conclusion also applies here with \(K=1\) since \(Y<M\) and \(M/\log(2d)\to\infty\).
I found no gap in the three sections under the stated cutoffs and fixed-parameter assumptions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Short primitive fibers](../../claims/Yin_C_G0147_v29.md#fibers) | Denominator exclusions, signed short frequencies, full and punctured grid errors, invariant Haar means and iterated limits. |
| [Finding](#finding) | [Logarithmic prime detection](../../claims/Yin_C_G0147_v29.md#primes) | Prime exceptions, diagonal accuracy, arbitrary cyclotomic deletion, polynomial power range, constant-multiple detection and logarithmic sharpness. |
| [Finding](#finding) | [Plastic transition](../../claims/Yin_C_G0147_v29.md#transition) | Exact isolated term, first-order weighted and natural rough masses, all powers, both natural counts and arbitrarily slow divergence of \(w\). |
| [Finding](#finding) | [Small-value descent](../../claims/Yin_C_G0147_v11.md#small) | Coefficient sublists, denominator count and common finite lower floor without a degree restriction. |
| [Finding](#finding) | [Fejér comparison](../../claims/Yin_C_G0147_v11.md#sampling) | Product smoothing estimate on the continuous phase curves. |
| [Finding](#finding) | [Measurable-set inequality](../literature/BS13/Yin_U001.md#bs13-u001) | Complex coefficients, pure imaginary frequencies and uniform sublevel law. |
| [Finding](#finding) | [Cyclotomic deletion](../../claims/Yin_C_G0147_v15.md#small-primes) | Control for every removed subproduct on lift orders containing the same good prime. |
| [Finding](#finding) | [Power-factorization identity](../../claims/Yin_C_G0147_v15.md#powers) | Nonvanishing and total convex normalization at every power. |
| [Finding](#finding) | [Mahler support gap](../literature/Dob06/Yin_U001.md#dob06-u001) | Positive full-parent lower bound from its number of terms. |
| [Finding](#finding) | [Selmer logarithmic run](../../claims/Yin_C_G0147_v11.md#primes) | Matching order of growth for genuine length-three minima. |
| [Finding](#finding) | [Plastic grid evaluations](../../claims/Yin_C_G0147_v26.md#prefix) | Unique eighth-order image and common least-common-multiple cancellation. |
| [Finding](#finding) | [Plastic parent and normalization](../../claims/Yin_C_G0147_v28.md#slope) | Degree scale, positive limiting measure, eighth-order asymptotic and normalized harmonic sum. |
| [Finding](#finding) | [Bound on the remaining values](../../claims/Yin_C_G0147_v28.md#families) | Uniform boundedness outside the isolated image and smooth excess counts. |
| [Finding](#finding) | [Transition prime counts](../../claims/Yin_C_G0147_v28.md#transition) | Unweighted and harmonic totient counts for unique large prime divisors, with the errors checked in the extended range. |
