---
author: Yin
---

# Review of denominators of monic interlacers of Salem powers

<a id="finding"></a>
## Descent, counting and simultaneous Pisot representations

At 2026-12-11T12:16 UTC an agent for Yin independently checked the four sections of the frozen proof of G0914 v25.
The reviewer received the proof, its references and the scope of the assignment without participating in its development or consulting its development discussion, author explanations or earlier findings on this proof.
The denominator minimum, prime obstruction, effective period test, asymptotic count, limiting distribution and positive-density construction all hold under the stated hypotheses.

The unique exterior image of \(M_n\) among the \(m\) embeddings proves that its multiplicity \([K:\mathbb Q(M_n)]\) is one.
The powered codifferents thus lie in one field, and interpolation in each power basis identifies strict monic interlacers with positive elements of trace one.
The quadratic relation for \(\tau\), its unit property and the relative degree two give the direct decomposition \(R=O+\tau O\), so that reduction modulo \(h\) embeds \(O/hO\) in \(R/hR\).
On a multiple of \(L_t\), every \(x\in O_n\) has the form \(d+tu\) with \(d\in\mathbb Z\) and \(u\in O\).
Then \(\operatorname{Tr}((a/t)x)=d+\operatorname{Tr}(au)\) is integral.
For every candidate the least denominator is bounded below by \(t\) by taking its trace after clearing that denominator, giving equality on the progression, including all exponents when \(t=1\).

For the bound \(B\), a witness with least denominator at most \(B\) occurs in the enumeration at its least denominator.
Conversely every successful test at \(h\le B\) gives a witness whose least denominator divides \(h\).
Each trace slice used here is bounded and the lattice and signs can be calculated in the real algebraic field.
If \(\gcd(n,L)=\gcd(s,L)=d\), reducing modulo \(L/d\) makes \(n/d,s/d\) units, giving positive multipliers in both directions modulo \(L\), including when \(L/d=1\).
The power polynomials consequently give identical generated subrings modulo each \(h\), so the test applies on the entire indicated class.

A prime dividing the order of the class of \(c\) divides the lattice index by trace duality.
Surjectivity of \(O_\ell\to O/pO\) would exclude \(p\) from that index, so the polynomial recovery of \(M_1\) forces \(\ell\mid L_p\).
In characteristic \(p\) the nilpotent kernel on units is a \(p\)-group, and the reduced ring is a product of the residue fields of the distinct irreducible factors of the reduced minimum.
When \(\ell\ne p\), a field factor must therefore contain an image of \(\tau\) whose order is divisible by \(\ell\).
Frobenius to the degree of its trace fixes its inverse pair, giving \(\ell\mid p^f-1\) or \(\ell\mid p^f+1\), with \(f\le m\).
Either alternative implies \(p^m\ge\ell-1\), and the same bound holds if \(p=\ell\).
When \(t>1\) every finite denominator has a prime divisor and an empty set of witnesses gives \(H_\ell=\infty\).
In the quartic example \(D_5(M_1)=4M_1+6\), since \(M_1^2=M_1+3\).
Thus \(O_5\subset\mathbb Z+2O\) and \(c=1/2\) pairs integrally there, while \(\operatorname{Tr}(M_1/2)=1/2\) and \(2c=1\in O^\vee\).
Reduction modulo two has a primitive fifth root as the image of \(\tau\), giving the asserted equality for this witness.

The trace functional on numerators over \(S'_n(M_n)\) is the leading coefficient in degree \(m-1\), hence is onto \(\mathbb Z\).
Deleting its final power-basis vector gives a full basis of the trace-zero lattice.
At a neutral embedding the denominator has magnitude \((M_n-y)|G'_n(y)|\), and the numerator of each trace-zero basis vector has absolute value at most \(2^{k-1}\).
At the exterior embedding the numerator is \(O(M_n^{k-1})\) and the denominator is comparable to \(M_n^k\).
The cited polynomial separation applies to the powered traces because all distinct neutral lifts, including the two lifts of each trace, have nontorsion ratios.
For \(k=1\) the neutral derivative and the compact Vandermonde are empty products equal to one.
Thus the sum of the lengths of the trace-zero basis vectors is \(O_T(n^Ce^{-n\mu})\).
The trace-one affine lattice has the same fundamental cells, independently of the position of its base point.
The spacing \(1/\sqrt m\) between adjacent integral trace planes gives covolume \(\sqrt m/\sqrt{\operatorname{disc}S_n}\) in the plane.
The edge Gram matrix of the coordinate simplex is \(I_k+\mathbf1\mathbf1^{\mathsf T}\), of determinant \(m\).
Dividing its volume by the covolume gives the main term in (2).
For cell diameter \(\delta_n\), the boundary layers of the simplex have volume \(O_m(\delta_n)\), and applying the same argument to each fixed subpolytope gives weak convergence after normalization.
The exterior Vandermonde factors give \(e^{kn\mu}\) up to constant factors, and the neutral factors contribute at most \(O_T(\log(2n))\) to its logarithm in absolute value.

The index formula follows by changing between two bases of the same field, and the dual quotient has order \(I_n\), so every denominator divides \(I_n\).
For fixed \(h\) the map \(c\mapsto hc\) is injective on witnesses of exact denominator \(h\).
Counting in a translate of the original rank-\(k\) lattice gives \(O_T((1+h)^k)\), uniformly in the translate, by disjoint translates of a bounded fundamental cell.
The divisor estimate at arbitrary fixed \(\gamma>0\), together with \(\log I_n=kn\mu+O_T(\log(2n))\), gives \(\log d(I_n)=o_T(n)\), where \(d(I)\) counts positive divisors.
The logarithm of the fraction below the stated cutoff is at most \(-\epsilon kn\mu+o_T(n)\) whenever the numerator is nonzero.

The minimizing exterior coordinate satisfies \(0<w<1\), since \(m\ge2\) and the weights are positive and sum to one.
Restricting the independent neutral phases to multiples of \(L_t\) preserves every nontrivial character cancellation.
For each coordinate the open condition \(y<-2(1-w)\) has probability \(\arccos(1-w)/\pi\).
The product of these probabilities divided by \(L_t\) is the natural density of the displayed sufficient set.
On it the compact contribution to \(-\operatorname{Tr}(c/M_n)\) is strictly below \((1-w)/(2(1-w))\), and the exterior contribution is negative.
This gives the strict positive-sign test at the fourth roots, and \((x-2)/x>0\) at every embedding gives the other required sign.
For the negative-sign test the difference \(2/(2-x)+1/x=(x+2)/(x(2-x))\) is strictly negative both for \(-2<x<0\) and for \(x>2\).
Taking the trace with positive weights gives the strict endpoint inequality for \(2c\), whose trace is exactly two.
The two criteria then give their respective Pisot minima with constants \(1\) and \(-1\) on the same exponents.
The denominator \(t\) belongs to the fixed trace-one profile \(c\).
The checks of the cited project inputs concern their stated interfaces, including the fixed-input separation estimate, and do not constitute a new proof audit of the underlying linear-forms theorem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Denominator statements](../../claims/Yin_C_G0914_v25.md#denominators) | Global minimum, equality progression, both values of \(t\), prime restriction and denominator growth in proportion. |
| [Finding](#finding) | [Periods and primes](../../claims/Yin_C_G0914_v25.md#periods) | Dual criterion in both directions, effective union of gcd classes, prime divisors of the order index, congruence and quartic example. |
| [Finding](#finding) | [Distribution](../../claims/Yin_C_G0914_v25.md#count) | Basis, quantitative mesh, affine covolume, count and logarithm, weak limit and divisor-weighted bound on small denominators. |
| [Finding](#finding) | [Simultaneous representations](../../claims/Yin_C_G0914_v25.md#profiles) | Density, positivity of the fourth-root weight, strict negative-constant endpoint and the common optimal profile. |
| [Finding](#finding) | [Trace pairing](../../ledger/Yin_L_G0462_v135.md#minimum) | Monogenic codifferent and strict interlacer residues, trace and leading coefficient. |
| [Finding](#finding) | [Powered fields](../../claims/Yin_C_G0904_v160.md#powered) | Preservation of both degrees, distinct powered roots and the comparison with transferred numerators. |
| [Finding](#finding) | [Eventual existence](../../claims/Yin_C_G0914_v24.md#powers) | Monic interlacers of every sufficiently large power of each fixed input. |
| [Finding](#finding) | [Neutral separation](../../claims/Yin_C_G0914_v24.md#all) | Fixed-input polynomial lower bounds for neutral gaps and the derivative of the neutral factor. |
| [Finding](#finding) | [Power on the circle](../literature/Wus02/Yin_U001.md#unit-circle) | Nontorsion quotient of two distinct neutral lifts, at statement and specialization scope. |
| [Finding](#finding) | [Quartic input](../../claims/Yin_C_G0914_v23.md#quartic) | Trace polynomial, irreducibility of its lift and its reduction modulo two. |
| [Finding](#finding) | [Coefficient volume](../../claims/Yin_C_G0904_v138.md#discriminant) | Volume of the real interlacer simplex and the scope of the translated-count comparison. |
| [Finding](#finding) | [Neutral phases](../../claims/Yin_C_G0345_v52.md#powers) | Multiplicative independence modulo torsion and the product arcsine law for labeled traces. |
| [Finding](#finding) | [Positive-constant criterion](../../claims/Yin_C_G0914_v23.md#lattice) | Strict embedding signs, fourth-root weight and trace equal to the constant. |
| [Finding](#finding) | [Negative-constant criterion](../../claims/Yin_C_G0914_v22.md#negative) | Positive codifferent element of trace two with strict trace inequality for the endpoint. |
