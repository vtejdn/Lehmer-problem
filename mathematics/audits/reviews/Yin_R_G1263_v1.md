---
author: Yin
---

# Review of primitive conductor sampling for moving bounded-length polynomials

At 2026-12-10T19:02 UTC the reviewer completed independent examination of all five sections prepared for G0147 physical version 11, including the two final sharpness qualifications.
The reviewer did not develop this argument or receive its derivation before reading the completed candidate.
The reviewer previously developed the distinct individual-conductor comparison for a fixed two-variable input in G0147 version 10 and independently reviewed the threshold section of version 9.
The following checks concern the comparison with each original one-variable polynomial and do not assume convergence to a fixed exponent graph.

<a id="finding"></a>
## Moving exponents, exceptional primitive orbits and the sharpness range

The exceptional-set and approximation conclusions hold uniformly in the indicated polynomial classes, with the exceptional orders allowed to depend on the individual polynomial.
Both sharpness assertions in the final candidate specify \(B\ge3\) for their examples of coefficient length three.
For \(2\le B<3\) each polynomial with two terms has both coefficient moduli one and logarithmic Mahler measure zero, while a monomial \(aX^j\) has \(V_m=m(P)=\log|a|\) at every conductor.
Thus the positive-measure sharpness example and the lower example for the initial run apply starting at three.

I compared Habegger's count, distance inequality and use of a vanishing proper subsum with the retained preprint, pp. 2, 9 and 33–34, at the precise statement and applicability level.
On the closed cube take the real definable function \(|G|\), whose zero set is compact.
Its empty-zero-set case has a positive minimum and otherwise the truncated distance is at most \(c|G|^\kappa\).
A rational vector of anchored angles has degree one and height the largest reduced coordinate denominator, at most \(M\) even when it is smaller than the original conductor.
For each fixed coefficient list Theorem 2 with exponent \(\eta\) has only \(O(M^\eta)\) vectors in the small neighborhood of the zero set outside the enlarged open neighborhood of its algebraic part.
In the latter neighborhood there actually exists a point closer than the threshold even if the algebraic part is not closed.
At that point the cited subsum vanishes, so at the rational vector it is bounded by \(2\pi B M^{-\theta\lambda}\).
For two terms the anchored zero set in one angle is finite or empty and its algebraic part is empty.
At higher lengths choose \(\theta\lambda\) larger than every exponent already required for a proper sublist, and then choose \(C\) with \(C\kappa>\lambda\), absorbing the fixed constants for large \(M\).
Induction descends through exact zeros as well as nonzero small values, since both satisfy the same strict smallness test and a singleton has modulus at least one.
Only finitely many signed integer coefficient lists and orderings occur for fixed \(B\), so this step never requires uniform definable-family constants.
For every exceptional tuple take one difference \(h\ne0\) from its own anchor.
If the corresponding coordinate denominator is \(t\), its value is exactly \(m/\gcd(m,h)\) at any primitive \(m\)-th root, including \(t=1\).
Thus \(m\mid t|h|\), and \(t|h|\le M^{1+A}\) in the polynomial-degree range.
The divisor bound absorbs the cost of converting tuples to all original conductors, giving \(O_{A,B,\eta}(M^{2\eta})\) exceptions.
This controls the minimum over every primitive point of each surviving original order.

For the image measures of the actual exponent vector, every integer relation \(k\cdot e=0\) gives identical character integrals.
For \(h=k\cdot e\ne0\), the absolute normalized Ramanujan sums cost \(M^{o(1)}\) summed over conductors through \(M\) when \(1\le|h|\le M^{O(1)}\).
Indeed the factor \(m/\varphi(m)\) is bounded by \(\tau(m)\), and grouping terms from the divisor formula with \(m=jv\), \(j\mid h\), leaves \(\sum_{j\mid h}\sum_{v\le M/j}1/v\).
Markov's inequality at \(M^{-\epsilon/4}\) followed by the union bound over the \(O_B(H^s)\) characters costs \(M^{bs+\epsilon/4+o(1)}\).
The choices \(bB<\min(\epsilon/16,1/16)\) and \(2\eta<\epsilon/2\) leave room in the asserted \(O(M^\epsilon)\) count and in \(H^sM^{-\epsilon/4}\).

The product Fejér kernel has first coordinate moments \(O(\log(2H)/H)\), positive mass one and Fourier support in the indicated box.
The two truncation tests are Lipschitz with constant \(O_B(t^{-1})\), and every Fourier coefficient after convolution is bounded by the respective supremum norm.
With \(t=M^{-b/3}\) the smoothing part in each error is \(O_B(M^{-2b/3}\log M)\).
Turán–Nazarov on the actual original frequencies, with \(\|P\|_\infty\ge1\), gives sublevel mass \(O_B(v^{1/(s-1)})\) and continuous logarithmic truncation cost \(O_B(t^{1/(s-1)})\) by integration against \(dv/v\).
The majorant supported up to \(2t\) bounds the sampled sublevel mass by the corresponding continuous mass plus the Fejér discrepancy.
Multiplication by \(C\log M\) suffices on every retained primitive orbit because of the pointwise minimum just proved.
The logarithmic factors can therefore be absorbed in a common positive power saving over \(2\le s\le B\).
Integer resultants and Jensen give \(0\le V_m,m(P)\le\log B\), including the stipulated zero convention.
A monomial can be checked directly, without a sublevel exponent.

For finite \(u>1\), fix \(1<v<u\) before taking limits and put \(Y=(\log d)^v\).
For each tested nonzero \(h\), the large-prime multiples occupy proportion at most \(\log(2+|h|)/(Y\log Y)\).
The union cost is \(M^{b s+(1-v)/u+o(1)}\), which tends to zero as a power with the stated margin.
The large-prime multiples from the rational-coordinate denominators have proportion \(O_{B,\eta}(M^\eta\log M/(Y\log Y))\).
Every pair difference is a tested nonzero character frequency once \(H\ge1\).
Thus a surviving \(p>Y\) dividing the conductor divides no pair difference and must divide the reduced denominator of *each* anchored difference, excluding every exceptional tuple.
For a tested nonzero \(h\), the \(p\)-part of the normalized Ramanujan sum has modulus \(1/(p-1)\) at exponent one and zero at all higher exponents, with the coprime part bounded by one.
The new Fourier term is \(O_B((1+\log M)M^{bs}/(Y-1))\) and the same cutoff and lower bound apply.
The missed weighted mass between \(y=\log d\) and \(Y\) tends to \((\rho(u/v)-\rho(u))/\zeta(2)\) by the moving-parameter smooth count.
Boundedness of both logarithmic means permits first the limsup and then \(v\downarrow1\).
For \(u\le1\) the chosen rough set already has limiting weight zero, also at the endpoint.
These statements hold for every sequence with the specified ratio limit, without requiring a rate for that convergence or fixing the exponent list along a subsequence.
The full-sum lower bound uses nonnegativity at all omitted conductors.
For \(B\ge3\) the Selmer sequence at shifts zero or one has the equality limit from version 9 and \(m(P_n)\to c_*>0\) from the trinomial interface.
When the ratio tends to infinity, fixed \(Y=M^\gamma\) for \(0<\gamma<1\) makes the two exclusions negligible since \(\log d=M^{o(1)}\).
The discarded smooth proportion tends to \(\rho(1/\gamma)\) in unweighted counting, and \(\gamma\downarrow0\) gives the claimed full unweighted mean.

For the dyadic prime interval the nonzero frequencies exclude \(O_B(H^B\log(2+BHd)/\log M)\) primes.
With \(H=\lfloor(\log M)^{4(B+2)}\rfloor\), the extra four logarithmic powers in \(J\) make this \(o_B(M/\log M)\) throughout the claimed range.
Each exceptional coordinate denominator at most \(M\) has at most one prime divisor greater than \(M/2\) for large \(M\), so all tuples cost \(O_B(M^{1/2})\) more primes.
For \(t=(\log M)^{-2B}\), the smoothing contribution is \(O_B((\log M)^{-2B-8}\log\log M)\), while the Fourier term is a fixed power of \(\log M\) times \(O_B((1+\log\log M)/M)\).
Both are \(o_B(1/\log M)\), and \((\log M)t^{1/(s-1)}\to0\) uniformly in the allowed lengths.
The Frobenius bound with any fixed prime \(\ell>B\) gives a positive uniform lower bound on \(m(P)\) for the irreducible nontorsion unit minima, hence a uniform exponential lower bound in \(\varphi(p)\) on the surviving primes.
The prime number theorem leaves such a prime in the dyadic interval, and \(M=2\log(2d)(\log\log(3d))^J\) satisfies the required inequality for large \(d\) because \(J\) is fixed.
For \(d=\operatorname{lcm}(1,\ldots,Y)+1\) every \(m\le Y\) has central specialization \(-1\) in the Selmer example and \(Y\sim\log d\), proving the stated lower side of the initial-run comparison.
The review covers the imported theorem statements and their precise interfaces, without reauditing the internal proofs of o-minimal counting, Ax's theorem, Turán–Nazarov or the prime number theorem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Original conductors](../../claims/Yin_C_G0147_v11.md#orders) | Individual moving input, actual degree window, bounded norm, nonvanishing and polynomial-rate statement. |
| [Finding](#finding) | [Small values](../../claims/Yin_C_G0147_v11.md#small) | Fixed-list induction, algebraic locus, exact zeros, and lift from all primitive points to original orders. |
| [Finding](#finding) | [Sampling comparison](../../claims/Yin_C_G0147_v11.md#sampling) | Resonant character identities, union bound, Fejér error and both logarithmic tails. |
| [Finding](#finding) | [Logarithmic powers](../../claims/Yin_C_G0147_v11.md#rough) | Positive finite ratio, endpoint, weighted exceptional share, Selmer sharpness range and full unweighted mean at infinite ratio. |
| [Finding](#finding) | [Prime interval](../../claims/Yin_C_G0147_v11.md#primes) | Both exclusions, logarithmic cutoff, irreducible minimum, an existing good prime and length-three lower example. |
| [Finding](#finding) | [Habegger source unit](../literature/Hab18/Yin_U001.md#hab18-u001) | Fixed-set counting, height convention, compact definable distance and proper subsum interface in the retained edition. |
| [Finding](#finding) | [Measurable-set inequality](../literature/BS13/Yin_U001.md#bs13-u001) | Distinct imaginary frequencies, integer Fourier coefficient, and frequency-independent sublevel bound. |
| [Finding](#finding) | [Ramanujan sampling](../../claims/Yin_C_G0147_v7.md#sampling) | Divisor expansion, divisor growth and conductor weights. |
| [Finding](#finding) | [Smooth density](../../claims/Yin_C_G0147_v9.md#smooth) | Weighted and unweighted counts for converging ratios and continuity of the Dickman function. |
| [Finding](#finding) | [Selmer conductor limits](../../claims/Yin_C_G0147_v9.md#resultants) | Equality for shifts zero and one at finite positive logarithmic powers. |
| [Finding](#finding) | [Selmer minima](../../claims/Yin_C_G0147_v7.md#trinomial) | Irreducible unit examples, positive limiting measure and initial conductor divisibility. |
| [Finding](#finding) | [Degree window](../../claims/Yin_C_G0147_v6.md#scale) | Applied polynomial-degree range at a fixed positive multiple of the stated cutoff. |
| [Finding](#finding) | [Bounded-length Frobenius inequality](../../claims/Yin_C_G0217_v2.md#statement) | Uniform positive lower bound for monic irreducible nontorsion minima. |
