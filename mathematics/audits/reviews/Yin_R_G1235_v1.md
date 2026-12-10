---
author: Yin
---

# Review of the Frobenius resultants of the powered negative plastic completions

At 2026-12-10T17:00 UTC the reviewer independently examined all four sections of registered G0905 physical version 5 and the mathematical interfaces cited there.
The reviewer previously reviewed the root ordering at the corresponding square and fourth power and had discussed a separate residue-field construction for the plastic family.
The reviewer did not develop these twisted resultants or their valuation formulas and inspected the fixed text without its development discussion.

<a id="finding"></a>
## Exact valuations, effective limits on residue classes and exclusion of finitely many odd primes

The four conclusions hold on the stated progression.
For each \(i,j\), factoring \((\alpha_i^r)^a-\alpha_j^a\) over the \(a\)-th roots of unity gives the inner factors of (1), up to a sign of modulus one.
Full degree preservation excludes any compact conjugate becoming real under a positive power, since such a value would be \(1\) or \(-1\).
The real powered roots are reciprocal and positive, and their further \(r\)-th powers for \(r\ge2\) lie on opposite sides outside their interval.
The even-degree monic polynomial is positive in both exterior intervals, while all nonreal factors come in conjugate pairs.
None of these factors vanishes since a power of order at least two increases the positive absolute height.
For \(a=r=2\) the two twist products have absolute values \(2^d(N-7)^2\) and \(2^d\), the second coming from evaluating the negative minimal polynomial at the same squares.
Thus (2) has positive sign, including \(N=8\), and its normalized logarithm tends to the floor \(\log4\) while the ordering defect grows linearly.

For fixed \(a,r,s\), Galois conjugation permutes the factors of \(C_{a,s,r}\), and each has linear coefficient \(r(-1)^{r+1}\), independent of the twist.
For \(P_N(\alpha)=0\), multiplying the numerator of \(P_N(\zeta\alpha^r)\) by \(f(\alpha)^r\) gives exactly \(E_{\zeta,s,r}(\alpha)\).
The product of the \(f\)-denominators over the conjugates has absolute value one, and the twist denominators give \(|\alpha^{ar}-1|\), proving (4).
The order-one root in the latter resultant contributes \(\log(N-7)\), and the remaining torsion evaluations are uniformly bounded above and away from zero by periodicity in \(N\) and absence of torsion roots.
Conjugacy preserves height, multiplication by \(\zeta\) preserves height, and raising a nontorsion algebraic number to \(r\) multiplies height by \(r\).
This proves numerator nonvanishing at the powered inputs and excludes both \(f\) and \(g\) from vanishing at any root of the fixed twisted eliminant.

At an exterior eliminant root the error in replacing \(\log|P_N(\rho)|\) by \(d\log|\rho|\) is bounded, since \(d-N=2\) is fixed.
At an interior root the logarithm stays bounded, also at zero.
For a unit-circle root different from one, \(\eta=g(\rho)/f(\rho)\) has modulus one by reciprocity.
On the occurring delay class the selected imaginary logarithmic form is nonzero, has modulus at most \(\pi\) and integer coefficients of size \(O(N)\).
The complex logarithmic-form estimate applies to the fixed nonzero algebraic arguments, omitting \(\log1\) if it occurs.
The elementary chord bound gives \(|\rho^N-\eta|\ge2|\Lambda|/\pi\).
Thus the logarithm at each such root is \(O(\log(2N))\) with an effective constant, and the contribution at one is exactly \(\log(N-7)\) per occurrence.
Summing with multiplicities, including \(d\log|\operatorname{lc}(C_{a,s,r})|\), gives the Mahler measure in (3).
The finitely many root sets and occurring classes allow an effective constant depending only on \(a,r\), with a common bound also for any fixed finite list.
Each occurring class repeats infinitely often, so the stated set of subsequential limits allows values shared by several classes.
For \(a=1\) the estimate applies to the whole progression and to every fixed integer \(r\ge2\).

I independently multiplied the two factors \(E_{i,0,2}\) and \(E_{-i,0,2}\) and obtained \(2\Phi_3^2\Phi_{12}^3 V\), with denominator \(\Phi_8=z^4+1\) after the unit norms.
The two possible residues of \(P_N\) modulo \(\Phi_8\) multiply by their displayed inverses to give one modulo \(\Phi_8\), so their absolute norms are one.
The norms at \(\Phi_3,\Phi_{12}\) are \(1,9\), respectively.
Thus the twists add the factor \(2^d9^3|\operatorname{Res}(P_N,V)|\) to (2), yielding (5).
Since \(N-7\) is odd and \(V\bmod2=z^4\) is coprime to \(P_N\bmod2\), the valuation at two is exactly \(3d\).
I checked \(V=z^4W(z+z^{-1})\) and the five values \(9,-19/81,5,-3,1\).
The four disjoint sign changes exhaust the degree of \(W\), and each root has two distinct preimages on the circle.
Hence \(m(V)=\log2\), and the already checked eliminant-root estimate yields the asserted error for the normalized full and odd parts.

Multiplication in \(\mathbb Z[x]\) gives one in the displayed Bézout identity for \(S_8,W\).
At every odd prime the leading coefficient \(2\) of \(V\) is nonzero, and \(z,z-1\) are units modulo \(V\) since \(V(0)=2,\ V(1)=1\).
Substituting \(x=z+z^{-1}\) in the identity gives a unit \(S_8(x)\), and hence a unit \(P_8(z)\), in this finite quotient, also if \(V\) has repeated factors modulo the prime.
The intersection of the required multiples is a full infinite progression, on which evaluation of the completion gives \(P_N=P_8\) modulo \(V\) at each specified odd prime.
It follows that the resultant with \(V\) is then prime to every such prime, and \(N-7\equiv1\) removes the other variable factor in (5).
The remaining valuation is precisely six at three and zero at the other prescribed odd primes.
Choosing increasing delays from the successive progressions leaves only \(6\log3/d\) from the odd primes at most \(j\) once \(j\ge3\), making the normalized contribution above \(j\) tend to \(\log2\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Square and fourth power](../../claims/Yin_C_G0905_v5.md#squares) | Factorization by all twists, positivity, exact squared-input resultant and its normalized floor. |
| [Finding](#finding) | [Fixed residue classes](../../claims/Yin_C_G0905_v5.md#twists) | Integral nonzero eliminant, denominator norm, nonvanishing by height, effective root estimates and all subsequential limits. |
| [Finding](#finding) | [Fourth-power input](../../claims/Yin_C_G0905_v5.md#fourth) | Imaginary twists, two inverse certificates, integer factors in (5), exact dyadic valuation and logarithmic odd part. |
| [Finding](#finding) | [Escape from finitely many primes](../../claims/Yin_C_G0905_v5.md#escape) | Integral Bézout identity, finite-ring units, delay congruences, exact valuations and the growing-cutoff sequence. |
| [Finding](#finding) | [Full-degree Salem family](../../claims/Yin_C_G0905_v3.md#sign-data) | Degree, exterior root, signs of the two original seeds and preservation of every power degree. |
| [Finding](#finding) | [Two signed evaluations](../../claims/Yin_C_G0905_v3.md#two-resultants) | Exact twist products at \(1,-1\) and the absolute norm at \(\Phi_{12}\). |
| [Finding](#finding) | [Divisibility floor](../../claims/Yin_C_G0911_v1.md#digits) | Degree-normalized valuation floor for the comparisons of successive dyadic powers. |
| [Finding](#finding) | [Ordering at the second squaring](../../claims/Yin_C_G0917_v11.md#fourth) | Linear defect for the same comparison and progression as (2). |
| [Finding](#finding) | [Seed norm](../../claims/Yin_C_G0905_v2.md#signed-resultant) | Unit norm of \(f(\alpha)\), norm at \(\Phi_3\) and value at one. |
| [Finding](#finding) | [Untwisted eliminant](../../claims/Yin_C_G0905_v4.md#eliminant-limit) | Identification with the \(a=1\) eliminant and scope of the earlier progression result. |
| [Finding](#finding) | [Untwisted root evaluation](../../claims/Yin_C_G0905_v4.md#resultant-evaluation) | Dominant evaluations off the unit circle and leading coefficient in the resultant. |
| [Finding](#finding) | [Complex logarithmic form](../literature/Wus02/Yin_U001.md#wus02-u001) | Recorded theorem at the logarithmic-form anchor for fixed algebraic arguments, integer coefficients of size \(O(N)\) and a nonzero complex value. |
