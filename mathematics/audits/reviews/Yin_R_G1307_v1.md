---
author: Yin
---

# Review of discriminant and positive-moment bounds for a single primitive orbit

On 2026-12-10 at 22:11 UTC I independently reviewed the complete four-section G0147 version 55 candidate.
I previously reviewed the separate G0147 versions 45 and 53 and developed other results using the plastic families.
I had no role in deriving the version 55 estimates or preparing its proof.
The author supplied the completed text and identified the assigned scope.

<a id="finding"></a>
## The single-orbit estimates and the logarithmic lower examples have the stated ranges

At radius \(e^{-1/d}\), the right side of the reflected energy bound is \(\Delta+O(d)\), since \(d\log(1/(1-e^{-1/d}))=d\log d+O(1)\) and the remaining radius term is \(O(d)\).
In the squared Fourier coefficient at frequency \(k>0\), one factor \(e^{-ak/d}\) absorbs \(k^{2s-1}\) at cost \(O(d^{2s-1})\), uniformly for \(1/2<s\le3/4\).
The other factor supplies the reflected energy at index \(ak\), with \(1/k=a/(ak)\) and \(a\le2\).
Negative frequencies give the same squares.
For the difference integral, splitting at \(1/|k|\) bounds the upper comparison constants by absolute multiples of \(1/s+1/(1-s)\), and the stated subinterval gives an absolute lower constant also for \(|k|=1\).
The coordinate Lipschitz bound therefore applies before the energy estimate and permits nonconvex tests and power collisions.

For \(u=2s>1\) and \(q=p^j\), the square of the normalized character mean is \(1,(p-1)^{-2},0\) for valuations at least \(j\), exactly \(j-1\), and smaller, respectively.
Dividing its positive-frequency Dirichlet sum by \(\zeta(u)\) consequently gives \(q^{-u}(1+(p^u-1)/(p-1)^2)\).
The coprime factors multiply by the Chinese remainder theorem even though the raw characters acquire unit twists, since their normalized means depend only on the local valuations.
Including both signs yields exactly (2).
Each correction is bounded for \(u\le3/2\), and the product is uniformly bounded for at most two distinct primes, including \(q=2\).
The test of smoothed logarithms is continuous with absolutely summable Fourier series when \(s>1/2\), justifying its pointwise sampling.
The choice of \(s\) bounds \(x^{s-1/2}\) for \(x\le1\) as well as \(x>1\), and \(\zeta(2s)\ll\log(2+x)\).

For each coordinate the smoothing error \(e=u_a-f_a\) is bounded below by \(-a\).
Its absolute mean is at most its signed mean plus \(2a\), pointwise integrated with either measure.
The Haar signed mean is zero, while the sample signed mean is at most the sample mean of \(u_a\) because the resultant of \(P_{[a]}\) and \(\Phi_q\) is a nonzero integer.
Using the smoothed estimate on this coordinate gives (3) after summing the replacement costs.
This does not require \(P_{[2]}\) to be squarefree.
Under the hypothetical divergence and \(\Delta/d=O(1)\), \(x\le s_i\) and the assumed asymptotic on \(s_i\log(2+s_i)\) make the error \(o(u_i)\), uniformly over the stated conductors.
At a collision the positive-part test vanishes on the primitive orbit and the Haar lower bound forces \(u_i^2\ll x\log(2+x)\) for all sufficiently large \(i\).
When \(x<u_i^2\), replacing the latter logarithm by \(O(\log(2+u_i))\) gives the claimed upper bound for \(q\); when \(x\ge u_i^2\) the conclusion holds directly.

For the positive exponential moment, the full power logarithm is the sum over the \(a\) preimages.
Subtracting \(a\mu\) and using Jensen on their average transfers the original moment with exponent \(c/a\), since normalized Haar integration over all fibers returns Haar.
At common smoothing radius \(e^{-1/d}\) the one-sided cost is one for either full degree-\(d\) polynomial.
Monotone convex Jensen followed by convolution duality then costs at most \(K\|P_\rho*\sigma_q\|_\infty\).
The spacing is \(1/q\), each primitive point has mass \(O(1/q)\) for the stipulated \(q\), and summing the positive kernel majorant away from the two nearest nodes costs \(O(q)\) before division by \(q\).
The nearest-node bound \(O(d)\) supplies the remaining \(O(d/q)\).
Applying Jensen to the resulting exponential bound controls the sampled positive log mean.
The nonnegative signed resultant mean bounds the negative part by this positive part, and the Haar comparison uses its signed mean \(a\mu\).
These facts imply (4) for arbitrary tests with the stated Lipschitz bound, without assuming squarefreeness or a discriminant bound.

For the examples, multiplying \(hX^{h-1}S_n'(X^h)\) over the \(h d_n\) roots gives \(h^d|\operatorname{disc}S_n|^h\) in absolute value, since the roots are units with total product of modulus one.
Inserting the fixed-seed discriminant asymptotic and \(d=h d_n\) cancels the \(d\log d\) term up to \(O(d)\), uniformly even for varying \(h\).
The numerator of the positive plastic completion has circle modulus at most six.
Each of its finitely many possible cofactors is squarefree with only circle roots, so its negative \(c\)-th power is integrable for every fixed \(0<c<1\), uniformly over that finite list.
This gives the required full positive exponential moment after bounding the exponential of a positive part by one plus the original exponential and using preservation of Haar by \(X\mapsto X^h\).
The primitive ninth- and eighth-order seed evaluations in version 53 transfer respectively to the prescribed positive and negative parts, while their Haar means stay bounded.
The two-prime example retains its stated initial interval of actual power degrees.
Together these verify logarithmic sharpness for bounded measure and a uniform positive exponential moment, and only logarithmic lower versus square-root-logarithmic upper growth under the discriminant assumption alone.
I found no mathematical gap in the four sections.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Fractional norm and orbit Fourier weights](../../claims/Yin_C_G0147_v55.md#fractional) | Reflected energy, uniform fractional seminorm comparison, exact Dirichlet factors and their prime support. |
| [Finding](#finding) | [Single-conductor estimate](../../claims/Yin_C_G0147_v55.md#orbit) | Optimization, unsmoothing, all Lipschitz tests, collision bound and simultaneous-order quantifiers. |
| [Finding](#finding) | [Positive exponential moments](../../claims/Yin_C_G0147_v55.md#moment) | Folded moment, positive kernel, separation, integral norm and logarithmic error. |
| [Finding](#finding) | [Irreducible lower examples](../../claims/Yin_C_G0147_v55.md#examples) | Discriminant under substitution, simple cofactors, signed lower examples and the two different sharpness statements. |
| [Finding](#finding) | [Reflected energy](../../claims/Yin_C_G0147_v45.md#energy) | Original squarefree discriminant energy at radius \(e^{-1/d}\), reflected powers and smoothing. |
| [Finding](#finding) | [Fixed-seed discriminants](../../claims/Yin_C_G0147_v45.md#salem) | Uniform \(d_n\log d_n+O(d_n)\) for the actual Salem minima of the fixed seed. |
| [Finding](#finding) | [Regular-grid comparison](../../claims/Yin_C_G0147_v52.md#orbit) | Existing convex-test range and the conductors with at most two distinct prime factors. |
| [Finding](#finding) | [Diverging hypothetical minima](../../claims/Yin_C_G0147_v52.md#sublinear) | Positive and negative Haar lower bounds for the same minima, bounded measure and diverging parameters. |
| [Finding](#finding) | [Full power folding](../../claims/Yin_C_G0917_v7.md#transfer) | Signed logarithmic fiber sum including all root multiplicities. |
| [Finding](#finding) | [Poisson comparison](../../claims/Yin_C_G0147_v33.md#transfer) | One-sided pointwise smoothing and the positive Poisson sampling mechanism. |
| [Finding](#finding) | [Scale of the examples](../../claims/Yin_C_G0147_v53.md#scale) | True minimal polynomials, bounded Haar quantities, positive limiting measure and diverging \(d/q\). |
| [Finding](#finding) | [Cubic substitutions](../../claims/Yin_C_G0147_v53.md#cubic) | Positive signed discrepancy and the finite simple cofactor list. |
| [Finding](#finding) | [Dyadic substitutions](../../claims/Yin_C_G0147_v53.md#dyadic) | Negative signed discrepancy, including the repeated square-power roots. |
| [Finding](#finding) | [Two-prime examples](../../claims/Yin_C_G0147_v53.md#twoprimes) | Positive signed lower bound on these conductors and the genuine initial range of degree preservation. |
