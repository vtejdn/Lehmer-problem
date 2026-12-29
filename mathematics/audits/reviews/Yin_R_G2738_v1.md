---
author: Yin
---

# Independent review of the bounds on regularized cyclotomic means

<a id="finding"></a>
## Exceptional orders and the two growth examples

On 2026-12-29T19:30 UTC I checked the full mathematical statement and argument of [C986 v20](../../claims/Yin_C_G0986_v20.md#statement) for Yin as an isolated agent with no role in developing the proof.
The supplied revision had SHA-256 `C1ADD906A0677AA52E935846817E95812DAB9E45E3D9D90F0E47F1DEE519D76B`.
I formed and reported initial findings from that text before consulting the mathematical inputs, their assessments and the source records.
I used no prior review conclusions or development discussion to judge the proof.
I find all the stated bounds and examples valid, with the necessary inputs resolved at the scopes below.

### The determinant and its two parameter choices

Irreducibility and positive measure exclude every common root with a cyclotomic polynomial.
The product over a complete primitive orbit is therefore a nonzero integer before taking absolute values, so truncation gives a nonnegative orbit sum even for \(m=1\).
Jensen's formula for a translated linear factor gives (4) in either order of the centers.
At equality of distance and radius the logarithmic singularity is integrable and the zero contributes zero to the correction.
The power matrix on the unit circle has row norms \(\sqrt K\), and reversal gives the exterior bound of degree \(\sum_{1\le j<K}j(K-j)=(K^3-K)/6\).
After substitution the multiplicities count precisely the multiples of \(q_a(m)\) since \(m\mid aj\) exactly for those \(j\).
The sums are finite because \(m\le a q_a(m)\).
The radial cost is at most \(aD_K(\mu+d\log(1+\epsilon))\le aD_K\tau\).
For \(q\le K/2\), the retained multiples contribute at least \(K^2/(8q)\), including at \(K=2\).
Thus multiplication by \(8/K^2\) gives both constants in (1).

Taking \(a=m=n\) in the retained term gives (5) with \(R_n=n/\varphi(n)\).
For \(u=d/(n\tau)>0\) the first choice satisfies \(K\asymp 1+\sqrt{u\log(2+u)}\) and \(\log K\ll\log(2+u)\), covering arbitrarily small \(u\) in (2).
For (3), the local factors of \(\varphi(n)^2/n\) give \(n\le2d^2\) under the totient cutoff.
The factorial estimate and Euler product comparison in C901 v511 bound the factors from primes up to \(\log n\) by \(O(\log\log n)\), with bounded remaining product.
Including bounded orders gives \(R_n\ll\log\log d\).
Voutier applies to a nonzero degree-\(d\) root of infinite order, with \(d\,h(\alpha)=\mu>2/\log^3(3d)\).
Since \(\mu\le\tau\le2\) for any varying \(C\ge1\), the second choice \(K=\lceil\log d/(R_n\tau)\rceil\) tends to infinity and is \(O(\log^4 d)\).
In (5) its cost \(R_n K\tau\) is \(O(\log d)\), while \(\log K=O(\log\log d)\).
After division by \(\log d\), divergence forces \(d\tau R_n^2\log\log d/(n\log^2 d)\to\infty\), giving both little-\(o\) bounds and the weaker stated consequence.
For \(C\ge2\) the extra cost \(d\epsilon\le1/d\) is \(o(\mu)\) uniformly.

### Growth on the two families

For the odd prime \(k\), a real \(k\)-th root of \(\lambda\) in the quadratic field would be integral of norm one, with integer trace strictly between two and three.
A relative degree \(s<k\) would yield such a root by the norm identity and \((s,k)=1\).
Since \(\beta^k\) generates the quadratic field, the absolute degree is \(2k\), and the \(k\) expanding roots give precisely \(\log\lambda\in(0,1)\).
For each fixed \(0<C<1\), the radial errors are \(o(\epsilon)\) and equal spacing puts \(\gg k\epsilon\) root arguments within \(\epsilon/4\) of any prescribed angle.
The corresponding distances to the sampling point are at most \(\epsilon/2\), so each term gains at least \(\log 2\) under truncation.
The original sum is nonnegative pointwise since \(|P(\zeta)|\ge1\).
The circle bound and (4) give the matching upper order for every \(n\).

For \(h=14+5418j\), the cited positive completion has one exterior root tending to \(\theta\), as follows also from the sign at \(\theta\) and eventual positivity at every fixed \(b>\theta\).
The squarefree cofactor table gives bounded degree and includes \(\Phi_{18}\) since \(18\mid5418\) and \(h\equiv14\bmod18\).
Thus \(d=h+O(1)\) and \(m(P_h)\to\log\theta\in(0,1)\).
At any primitive eighteenth root the term \(h\zeta^{h-1}f(\zeta)\) dominates the bounded remaining derivative terms, and the finitely many possible nonzero \(B_h'(\zeta)\) give \(|P_h(\zeta)|\asymp h\).
For the upper bound, \((1+1/d)^{h+3}=O(1)\) controls all six terms and gives the \(O(d)\) derivative estimate.
The disk is convex, so the segment to an actual cofactor zero stays in the derivative bound's domain.
Division there cancels the simple zero, and compactness away from the zero disks works uniformly over the finite cofactor list.
Thus every translated Jensen circle for \(C\ge1\) gives a sum at most \(\log d+O(1)\), while order eighteen attains the matching lower bound and eventually satisfies the cutoff.

### Evidence and limits

I checked the cited project arguments at their used steps and confirmed their selected proved decisions.
I used the recorded primary-source inspections for the conventions, centered Jensen formula and Voutier's Corollary 2, including the recorded clarifications of the height normalization and boundary formula.
I found no missing source support for these uses.
I did not re-audit the original publications, unrelated parts of the input claims or the full upstream computations.
Both examples have positive limiting measure.
This intermediate review leaves the general \(O_C(\log d)\) question for fixed \(C\ge1\) open and makes no Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0986_v20.md#statement) | Hypotheses, all constants and quantifiers in (1)–(3), consequences and limits of the examples. |
| [Finding](#finding) | [Averaging](../../claims/Yin_C_G0986_v20.md#average) | Orbit signs, translated Jensen identity, determinant multiplicities and truncation cost. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0986_v20.md#orders) | Both choices of length, uniformity, forced divergence and replacement of the measure parameter. |
| [Finding](#finding) | [Two circles](../../claims/Yin_C_G0986_v20.md#examples) | Irreducibility, measure and both growth bounds for all orders at fixed \(0<C<1\). |
| [Finding](#finding) | [Order eighteen](../../claims/Yin_C_G0986_v20.md#salem) | Salem factors, derivative and disk bounds, primitive mean and maximum uniformly for \(C\ge1\). |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Monic root sum with natural logarithms and multiplicities. |
| [Finding](#finding) | [Height normalization](../literature/Den09/Yin_U001.md#height-normalization-finding) | Degree factor distinguishing total logarithmic measure from absolute height. |
| [Finding](#finding) | [Resultants](../literature/JT26/Yin_U001.md#polynomial-conventions) | Monic first argument and full primitive orbit product. |
| [Finding](#finding) | [Centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Nonzero center, sign of the interior term and boundary zeros. |
| [Finding](#finding) | [Height bound](../literature/Vou96/Yin_U001.md#height) | Corollary 2 at statement scope for the exact degree and total measure. |
| [Finding](#finding) | [Vandermonde estimate](../../claims/Yin_C_G0147_v6.md#harmonic) | Polynomial, degree, unit-circle determinant bound and reversal. |
| [Finding](#finding) | [Totient estimate](../../claims/Yin_C_G0901_v511.md#average) | Elementary prime product estimate for arbitrary large integers. |
| [Finding](#finding) | [Salem minima](../../claims/Yin_C_G0147_v53.md#cubic) | Original progression, cofactor and primitive eighteenth-root derivative before power substitution. |
| [Finding](#finding) | [Positive completion](../../claims/Yin_C_G0147_v26.md#plastic) | Identification of the cubic, limiting root and applicable cofactor residues. |
| [Finding](#finding) | [Exterior root](../../claims/Yin_C_G0222_v1.md#sparse-salem-delay-family) | Cubic roots and sign argument for convergence. |
| [Finding](#finding) | [Factorization](../../claims/Yin_C_G0248_v1.md#argument) | Root count and Salem factor for exponents greater than three. |
| [Finding](#finding) | [Cofactor table](../../claims/Yin_C_G0248_v1.md#family-cyclotomic-factors) | Finiteness, simplicity for large exponents and the residue for order eighteen. |
