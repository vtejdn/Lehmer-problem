---
author: Yin
---

# Review of simultaneous Frobenius excess on the prime-conductor Salem family

At 2026-12-10T17:23 UTC the reviewer independently examined the fixed three-section candidate for G0905 physical version 6.
The reviewer previously reviewed power resultants for the negative plastic family in version 5 and did not develop the prime-conductor construction or its norm calculations.
The review used the candidate text without its development discussion.

<a id="finding"></a>
## Irreducibility at each conductor, both signed norms and the angular count

The construction and both exact norm formulas hold for every prime \(n\ge5\).
The simultaneous lower bound for the excess has the stated range \(n\ge7\), \(p\ne n\).
In fact the compact roots of \(W_k\) have angles \(j/(2k+1)\) in turns and those of \(W_{k-1}\) have angles \(j/(2k-1)\).
Their strict order alternates, and the signs of the monic numerator and denominator derivative at each pole give negative residues.
The derivative of their ratio is therefore one plus a sum of positive inverse squares, giving one root at each of the levels zero and two per pole interval, including the two exterior intervals.
The level-two root is to the right of the level-zero root in each interval, and the ratio at two is \(n/(n-2)<2\).
Exactly the final level-two root exceeds two, and every other trace stays strictly between minus two and two.
The full polynomial is monic reciprocal with unit constant term and only simple roots.
The completion identity gives \(P_n(1)=4-n\) and \(P_n(2)=3\), and its exponentially dominant term at each fixed \(b\in(1,2)\) is eventually negative.
The unique exterior root is consequently between one and two and tends to two.

Modulo two the full polynomial is the separable \(\Phi_n\), supported only at elements of order \(n\).
The odd part of the conductor of any cyclotomic factor must equal \(n\), and a \(2\)-part of at least four would introduce repeated roots.
The remaining possibilities \(\Phi_n,\Phi_{2n}\) each already have degree \(n-1\) and cannot account for an exterior root.
All monic factors have unit constant term, forcing the exterior root and its reciprocal into the same irreducible factor.
Kronecker excludes any remaining factor after the cyclotomic check.
The degree is at least four.
The fiber over the powered largest root consists of one conjugate, so equality of fiber sizes proves degree preservation for all positive powers, including powers divisible by \(n\).

For every odd prime \(p\ne n\), reduction at two permutes the primitive \(n\)-th roots by powering, and reduction at \(p\) fixes the coefficient list by Frobenius.
The coefficient difference is therefore divisible by \(2p\) without any upper bound on \(p\).
Evaluating at the \(n-1\) conjugates gives divisibility of the absolute resultant by \((2p)^{n-1}\).
Positive height gives nonvanishing, the two positive real roots have their powered values outside the interval they span, and the nonreal pairs contribute positive absolute squares.
The signed norm is positive.

I multiplied the eliminants for \(p=2,3\) and obtained respectively \(6(z-1)^3(z+1)\) and \(-6(z-1)^3(z+1)^3\).
The evaluation denominator is \((\alpha^p-1)(\alpha-2)^p\).
For the square, cancellation leaves \(6(\alpha-1)^2/(\alpha-2)^2\), giving \(6^d(n-4)^2/9\).
For the cube, the absolute norm of \((\alpha+1)^3\) cancels that of \((\alpha-2)^3\), since \(P_n(-1)=P_n(2)=3\).
The remaining factor in the denominator is the norm at \(\Phi_3\).
The values at a primitive cube root are \(3\) in class one and \(1+\omega\) in class two, giving \(9\) and \(1\), respectively.
For \(n=5\) the two exact norms are \(144\) and \(1296\).
For \(n\ge7\) the square formula alone gives \(D_2\ge6^d\), while each odd \(p\ne n\) uses the divisibility bound.
The normalized excess tends to \(\log3\) for two and \(\log2\) for three, so containment of three suffices for the stated limit of the minimum over a fixed finite set.

On the positive half-circle there is one compact angle between each pair of consecutive primitive angles.
The difference of cumulative counts including the two new projected roots at zero takes values one and two in that half and zero and one in the reflected half.
Its oscillation is at most two also with half-open endpoints, giving the same bound for a wrapping arc by equal total masses.
The inverse image of a proper arc under multiplication by \(p\) consists of \(p\) half-open arcs, and the primitive reference measure is invariant for \(p\ne n\).
This gives \(2(p+1)\) for the signed imbalance.
The centered count bound applies to the coprime reciprocal powered lists, with their total logarithmic measure below \((1+p)\log2\).
Hence the normalized full resultant has an upper bound for each fixed \(p\), concurrently with the positive excess on a fixed finite prime set.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Prime-conductor family](../../claims/Yin_C_G0905_v6.md#family) | Strict interlacing, localization and limit of the exterior root, reduction modulo two, absence of cyclotomic factors and degree of all powers. |
| [Finding](#finding) | [Congruences and exact norms](../../claims/Yin_C_G0905_v6.md#norms) | Signs, range of the two-prime divisibility, both eliminants, cancellation factors, conductor-three norm and simultaneous excess. |
| [Finding](#finding) | [Arc bounds](../../claims/Yin_C_G0905_v6.md#arcs) | Cumulative counts, projected positive pair, power pullback and a uniform upper bound at a fixed prime. |
| [Finding](#finding) | [Kronecker's theorem](../literature/Smy08/Yin_U001.md#smy08-u001) | A monic unit factor with all roots on the circle is cyclotomic. |
| [Finding](#finding) | [Full power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Coefficient congruence modulo the odd prime at the first power step. |
| [Finding](#finding) | [Signed arc inequality](../../claims/Yin_C_G0911_v16.md#counts) | Upper control of the normalized resultant from total Mahler measure and root-count imbalance. |
