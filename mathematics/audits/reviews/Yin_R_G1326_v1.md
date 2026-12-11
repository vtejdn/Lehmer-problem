---
author: Yin
---

# Review of residue growth at the conjugates of a Salem family

On 11 December 2026 at 00:03 UTC a reviewing agent examined the complete fixed text prepared for G0147 v73 on behalf of Yin.
The agent had no part in its development, received no development discussion or previous verdict about it, and worked from the text and its cited inputs.
The fixed-interval argument in v62 had previously been independently reviewed by the same agent.

<a id="finding"></a>
## Residue asymptotics and the rate bound

The three cases of (1) hold with the stated constants, and \((X+1)^2\) has the least possible degree among nonzero fixed integer multipliers giving bounded residue mass on this family.
The rate bounds (4) and (5) hold on the larger class specified in the last section.

### The Salem factor and the two sides of the pole

The rational root test and the critical values give one real root \(\theta>1\) of \(f\), and the product of its roots gives modulus \(\theta^{-1/2}<1\) for the nonreal pair.
The fixed-seed theorem therefore applies with degree three and positive completion sign, including the bound \(288\) on torsion orders and eventual simplicity.
Every candidate torsion root gives the same value of \(A_n\) as of \(A_3\).
Division of \(A_3\) by \(X^2+1\) leaves the trace quadratic \(t^2-t-3\) in the reciprocal quartic.
Its irreducibility and its root greater than two exclude torsion in the quartic.
Thus removing \(X^2+1\) leaves precisely the irreducible degree-\(n+1\) Salem factor.
The exterior root exceeds \(\theta\) because \(A_n(\theta)=f^*(\theta)<0\), and its convergence to \(\theta\) gives the asserted measure limit.
Every power of the exterior root has a singleton fiber among the original conjugates by strict dominance, so the common embedding-fiber size is one for all positive powers. [Fixed Pisot completion](../../claims/Yin_C_G0147_v26.md#seed)

On the circle \(f\) never vanishes, so the logarithmic derivative of \(R=-f^*/f\) gives a bounded angular derivative for its phase.
At a root \(e^{it}\), angular differentiation of \(f(e^{it})(e^{int}-R(e^{it}))\) gives the modulus \(|f(e^{it})|(n-\psi'(t))\) for large \(n\).
The phase at \(t=\pi\) is an odd multiple of \(\pi\), halfway between consecutive values in \(2\pi\mathbb Z\).
On each side the mean value theorem thus gives the distances \((2k+1)\pi/n\) with the same relative \(O(1/n)\) error throughout a fixed neighborhood.
It also gives order \(n\) roots per side there, none removed with the cofactor.

The two roots of \(C\) both square to \(-1\), giving the full-square cofactor \((X+1)^2\).
At a retained root near \(-1\), choose \(w^2=e^{it}\) with \(w\) near \(i\), and write \(s=|t-\pi|\).
Since \((w^n)^2=1+O(s)\), one of \(1,-1\) is within \(O(s)\) of \(w^n\).
The other factor in the difference of squares is bounded away from zero there.
With that sign denoted by \(\sigma\), the evaluations at \(i,-i\) and the oddness of \(n\) give the same leading value \(1-i\sigma\) for \(A_n(w)\) and \(A_n(-w)\).
Their product has modulus \(2+O(s)\).
Combining \(|C(-1)|=2\), \(|f(-1)|=3\), the derivative estimate, and \(|1+e^{it}|/s=1+O(s^2)\) gives exactly \(4|V_0(-1)|s^{h-2}/(3n)\) times \(1+O_V(s+1/n)\).
Away from this neighborhood the numerator factors are uniformly bounded, and each retained summand is \(O_V(1/n)\).

For \(h=0\), summing the leading terms gives \(4|V(-1)|n/(3\pi^2)\) times the two-sided sum of inverse odd squares, \(\pi^2/4\).
Truncation and the spacing error each cost \(O_V(1)\), while the relative \(O_V(s)\) term costs \(O_V(\log n)\).
For \(h=1\), the harmonic sum over odd indices on each side contributes \(\tfrac12\log n+O(1)\), yielding the coefficient \(4|V'(-1)|/(3\pi)\).
The relative \(O_V(s)\) error costs \(O_V(1)\) in this case.
For \(h\ge2\) every local term is \(O_V(1/n)\).
These sums use the actual zeros of \(F\).
The cited signed-cycle statistic evaluates on an externally chosen grid. [Signed-cycle comparison](../../claims/Yin_C_G0147_v63.md#cycles)

### The exterior pair

At the exterior zero \(\lambda\), \(f(\lambda)=-\lambda^{-n}f^*(\lambda)\) makes \(A_n'(\lambda)/\lambda^n\) tend to \(f'(\theta)\ne0\).
In \(A_n(\sqrt\lambda)A_n(-\sqrt\lambda)/\lambda^n\), each mixed term is \(O_f(\lambda^{-n/2})\) and the term with two starred factors is \(O_f(\lambda^{-n})\).
The remaining term tends to \(-f(\sqrt\theta)f(-\sqrt\theta)\ne0\).
The factors \(C(\lambda)\) and \((1+\lambda)^2\) in the derivative and square-power quotients have finite nonzero limits.
Differentiating reciprocity at \(\lambda\) gives the factor \(-\lambda^{-2}\) for the residue at its inverse.
Since \(V\) is fixed, both weighted residues are bounded.

### Residue mass and circle measure

Reciprocity gives \(|F^2+G^2|=|F|^2+|G|^2\) on the circle.
The ratio \(G/F\) has polynomial part one and only simple poles at zeros of \(F\), with zero residue at a removable zero.
After separating interior and exterior poles, the exterior residues are scaled by \(1/\alpha\) with modulus at most one.
Splitting the complex coefficients into positive and negative real and imaginary parts gives at most eight positive-weight kernels with total weight at most \(\sqrt2\,T\).
The common factor \(z^{-1}\) in the interior group and its reversed angular variable preserve the relevant boundary integrals.
For each nonempty kernel sum \(H\), \(\operatorname{Re}H>0\) in the disk.
Thus \(\cos(\pi s/2)|H|^s\le\operatorname{Re}H^s\) with the positive branch at zero.
The mean-value identity inside the disk and Fatou's lemma bound the boundary \(s\)-moment by \(H(0)^s/\cos(\pi s/2)\), including poles on the boundary.
Subadditivity followed by the concavity bound on the eight weights gives exactly \(c_s=8^{1-s}2^{s/2}/\cos(\pi s/2)\).
Applying concavity of the logarithm to \(1+|U|^s\) gives (4).
On true reciprocal degree-preserving powers in a bounded positive interval, exponentiation gives \(T_1^s\ge(e^{s(j\log2-\mu)}-1)/c_s\).
This yields the asserted lower growth for large \(j\) and the conditional interval criterion. [Dyadic lower rate](../../claims/Yin_C_G0147_v58.md#limit) and [fixed-interval construction](../../claims/Yin_C_G0147_v62.md#depth)

For the corrected quotient the same moment bound applies to \(VG/F-J\), which has residue mass \(T_V\).
The integral of \(\log^-|V|\) is at most \(\log\ell(V)\) because the nonzero integer polynomial has nonnegative logarithmic measure.
Combining this with \(|J|\le\ell(J)\) and the logarithmic moment bound proves (5), with the zero polynomial part allowed.
The reversed leading coefficients of \(F\) are \(1,-1,-1,0,1\).
Newton's identities give power sums \(1,3,4,3\), so the first two nonconstant reversed coefficients of \(G\) are \(-3\) and \((3^2-3)/2=3\).
Division yields \(G/F=1-2X^{-1}+2X^{-2}+O(X^{-3})\), giving exactly \(J=X^2-1\) for \(V=(X+1)^2\).
The separate sparse-parent comparison applies because \(A_n\) has bounded coefficient length, \(F\) is its entire noncyclotomic quotient, and \(m(F)\) stays bounded.
Its Haar exponential bounds control the positive logarithmic means at both powers one and two. [Sparse-parent Haar estimate](../../claims/Yin_C_G0147_v33.md#sparse)
The computed family approaches the positive measure \(\log\theta\) and compares the first two powers.
The unrestricted gap criterion still requires a uniform bound on the specified interval of eligible minima.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Family and statement](../../claims/Yin_C_G0147_v73.md#family) | Exact cofactor, progression, degree and measure of all-power-degree-preserving Salem minima, and the three alternatives for fixed nonzero multipliers. |
| [Finding](#finding) | [Circle residues](../../claims/Yin_C_G0147_v73.md#circle) | Phase spacing, square-power numerator, local relative error, both leading constants and bounded double cancellation. |
| [Finding](#finding) | [Exterior residues](../../claims/Yin_C_G0147_v73.md#exterior) | Exterior limits, reciprocal derivative and bounded contribution of the two noncircle conjugates. |
| [Finding](#finding) | [Rate bounds](../../claims/Yin_C_G0147_v73.md#rate) | Kernel moment for boundary and exterior poles, both bounds, conditional dyadic growth, exact polynomial quotient and family scope. |
| [Finding](#finding) | [Seed theorem](../../claims/Yin_C_G0147_v26.md#seed) | Positive-sign Pisot completion, exterior convergence, simple torsion roots and order bound \(32D^2\). |
| [Finding](#finding) | [Signed-cycle calculation](../../claims/Yin_C_G0147_v63.md#cycles) | Comparison only with signed external grids and their choice of dimension. |
| [Finding](#finding) | [Lower rate](../../claims/Yin_C_G0147_v58.md#limit) | Dyadic depth lower bound on the same \(L\) for actual full powers in the indicated reciprocal class. |
| [Finding](#finding) | [Fixed interval](../../claims/Yin_C_G0147_v62.md#depth) | Actual powered reciprocal minima of unbounded dyadic depth in a prescribed positive interval under gap failure. |
| [Finding](#finding) | [Sparse parent](../../claims/Yin_C_G0147_v33.md#sparse) | Alternative Haar bound on the complete noncyclotomic quotient of this sparse completion and its square-power polynomial. |
