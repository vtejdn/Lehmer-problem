---
author: Yin
---

# Review of primitive cyclotomic norms in irreducible radical extensions

On 2026-12-10T19:01 UTC a reviewer outside the development of G0147 physical version 14 independently checked all four prepared sections and the fixed interfaces below.
The reviewer had developed the elementary conductor-mean calculation in G0147 version 7 and previously reviewed the G0916 version 16 tower.
For the present review the reviewer used the candidate and its cited inputs, without its proof-development discussion or a previous verdict on it.

<a id="finding"></a>
## The radical transfer, uniform slope and prime-deletion bounds hold

Over each original image \(\gamma\) there are \(N\) distinct radicals, and irreducibility makes their union over the \(e\) images exactly the embeddings of \(\beta\).
Their log-positive moduli sum to \(\log^+|\gamma|\) over that fiber.
If \(a=tk\) and \(N=tQ\) with \((k,Q)=1\), taking \(a\)-th powers gives each root of \(X^Q-\gamma^k\) with multiplicity \(t\).
Evaluating this monic polynomial at each primitive \(m\)-th root and interchanging the products gives (1), since the \(Q\)-th power map on this orbit has image the primitive \(s=m/(m,Q)\) orbit with constant fiber size \(\varphi(m)/\varphi(s)\).
This follows also by lifting invertible classes from modulus \(s\) to \(m\) and multiplying them modulo \(s\) by the unit \(Q/(m,Q)\).
Signs disappear on taking absolute values, and nontorsion prevents intersection with every primitive orbit, including order one.
This proves the equality at the level of entire integers, including at powers with repeated images, so applying any rational-prime valuation preserves it.

For the normalized conjugate \(z\), inversion preserves degree and absolute logarithmic height, giving \(e\) and \(\mu/e\) at each occurrence.
The Wüstholz source specialization applies also to a conjugate strictly inside the disk and permits all positive exponents \(v\).
Its coefficient is \(O(e^4\log(2e))\); the product of the two height factors is \((\mu+\pi)\pi/e^2\).
Together with the elementary upper bound \(\log|1-z^v|\le\log 2\), summing over all original embeddings gives the stated \(O(e^3(1+\mu)\log(2e)\log(2v))\) error.
The exact relation \(C_{ks}=\prod_{r\mid s}R_{k,r}(\alpha)\) gives the main term \(k\varphi(s)\mu\) on Möbius inversion, and at most \(\tau(s)\) terms each with logarithm bounded by \(\log(2ks)\) in the error estimate.
Transferring this main term gives \(a\varphi(m)\mu\).
The corresponding error after division by \(am\) is at most \(B_e\tau(s)\log(2ks)/(ks)\) up to an absolute constant, since \(\varphi(m)/\varphi(s)\le m/s\).
For each \(b\mid Q\) the summands are nonnegative upper bounds, so dropping the restriction \((bs,Q)=b\) and enlarging \(s\le M/b\) is legitimate.
The bounds on \(\log(2kM)/k\) and \(\sum_{s\le M}\tau(s)/s\) give the uniform triple-logarithmic error.
The conductor mean contributes \(O(\mu\log(2M)/M)\), with the appropriate floor when \(M\) is real.
For fixed seed and \(M\ge N^\delta\), one can use \(\tau(Q)\le\tau(N)\ll_\epsilon N^\epsilon\) with \(\epsilon<\delta/2\); then \(\tau(Q)\log^3(2M)/M\to0\) uniformly even if \(M\) is much larger than \(N\).
Prime \(N\) gives \(\tau(Q)\le2\) without a relation between \(M\) and \(N\).

At a place above \(p\), the order of the residue of \(\alpha^k\) is prime to \(p\), and the fixed decomposition supports that place exactly on its initial order \(s\) and the subsequent \(sp^j\).
For a common \(s\), the sum of the early contributions at \(sp^j\) is bounded by the full logarithm of \(C_{ksp^j}\): each nonnegative increment is at most the final valuation and all other places also contribute nonnegatively.
The elementary upper bound is \(ksp^j\mu+e\log2\).
There are at most \(e\) distinct orders, with reciprocal sum at most \(1+\log e\).
Thus the first \(J+1\) stages cost at most \(e(J+1)\mu+2e\log2(1+\log e)\) after division by \(k\) and the conductor, as required.
In the normalized local valuation, the terms of \((1+x)^p-1\) have valuations at least \(\min(pv,v+e_{\mathfrak p})\), and the linear term is uniquely minimal once \(v>e_{\mathfrak p}/(p-1)\).
At the boundary of equality cancellation only increases the valuation.
Starting from \(v\ge1\), failure to cross the threshold earlier forces growth by at least \(p\) per step, so the valuation after \(J\) steps is above it even in residue characteristic two.
The tail increments are \(e_{\mathfrak p}\), with \(\sum_{j>J}p^{-j}=p^{-J}/(p-1)\); the identity \(\sum_{\mathfrak p\mid p}e_{\mathfrak p}f_{\mathfrak p}=e\) then gives the displayed uniform tail bound.
Grouping the nonnegative valuation transfer by \(b\mid Q\) costs at most \(\tau(Q)\) copies of the one-prime estimate, and arbitrary finite deletion sets add their respective upper bounds.
For fixed seed and prime \(N\), every rational prime therefore costs \(O_P(1)\) in \(S_a/a\).
Subtracting the two initial-segment estimates gives positive mass of order \(M\) on a fixed fractional terminal interval, forcing the stated lower bound on the number of distinct rational primes there.
The modulus-one prime count implies \(\pi(z)=o(M)\) for \(z=o(M\log M)\), by separating \(z<\sqrt M\) from \(z\ge\sqrt M\).

The tower theorem supplies arbitrarily large admissible odd primes for every prescribed seed and preserves reciprocal symmetry on substitution.
With a fixed seed the critical cutoff is eventually smaller than \(\ell\), so \(b=(m,Q)=1\) at all relevant conductors for both \(t=1\) and \(t=\ell\).
This gives the exact claimed integer comparison and all of its valuation comparisons when \(\ell\nmid a\).
For changing seeds, the diagonal choice is legitimate because the seed, its positive measure, its degree and the fixed scale multiplier are held fixed while choosing that stage's prime, and the slope error is uniform in \(a\).
This choice does not imply the existence of a vanishing-measure seed sequence.
A common factor of \(a,N\) merges distinct radicals within each fiber.
If all quotients of distinct seed conjugates are nontorsion, equality after powering forces equality of the seed images and then injectivity on their fiber when \((a,N)=1\).
This proves precisely the eventual fixed-power interpretation and retains original-field multiplicities throughout.
I found no gap in the four stated sections; the logarithmic-form and prime number theorems were checked at their stated interfaces.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Radical norm transfer](../../claims/Yin_C_G0147_v14.md#transfer) | Original embeddings, fiber multiplicity, primitive roots and exact positive integer. |
| [Finding](#finding) | [Uniform slope](../../claims/Yin_C_G0147_v14.md#slope) | Height factors, Möbius inversion, conductor mean, divisors and uniformity in the power. |
| [Finding](#finding) | [Deleting rational primes](../../claims/Yin_C_G0147_v14.md#deletion) | Early and stable valuation increments, order multiplicities, terminal windows and number of primes. |
| [Finding](#finding) | [Critical scale](../../claims/Yin_C_G0147_v14.md#critical) | Prime radical windows, relative diagonalization and the exact power-collision qualifications. |
| [Finding](#finding) | [Original-field norm](../../claims/Yin_C_G0147_v6.md#harmonic) | Original embedding and conductor weights even when powers lose degree. |
| [Finding](#finding) | [Local decomposition](../../claims/Yin_C_G0147_v6.md#places) | Initial residue order, subsequent \(p\)-power increments and logarithmic norm weight. |
| [Finding](#finding) | [Original critical scale](../../claims/Yin_C_G0147_v6.md#scale) | Necessary small-measure test at degree \(d\). |
| [Finding](#finding) | [Primitive-root power map](../../claims/Yin_C_G0004_v1.md#exact-damped-polynomial) | Image and fiber size on the full primitive orbit. |
| [Finding](#finding) | [Power distance](../literature/Wus02/Yin_U001.md#unit-circle) | Quantitative lower bound, modified heights, nonvanishing and degree factors. |
| [Finding](#finding) | [Conductor mean](../../claims/Yin_C_G0147_v7.md#sampling) | Mean of \(\varphi(m)/m\), its error and the elementary divisor bound. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Modulus-one estimate for the number of discarded small primes. |
| [Finding](#finding) | [Radical tower](../../claims/Yin_C_G0916_v16.md#tower) | Arbitrarily large admissible primes for a prescribed nontorsion unit seed. |
| [Finding](#finding) | [Fixed-power criterion](../../claims/Yin_C_G0916_v16.md#powers) | Nontorsion quotients and injectivity over a prescribed finite range of powers. |
