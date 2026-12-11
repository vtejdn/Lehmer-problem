---
author: Yin
---

# Review of the cyclotomic and discriminant bounds for small Mahler measure

<a id="finding"></a>
## Degree-losing primes, the cubic estimate and its exceptions

At 2026-12-11T12:48 UTC an agent for Yin independently reviewed the whole statement and proof of G0219 v7.
The reviewer received the fixed candidate and its scope, took no part in its development, and received no development discussion, author explanation or previous verdict on this candidate.
The review used the cited finding on G0147 v184 as evidence on the earlier multiplicity calculation and checked the prime sums and optimization directly for the present application.
The uniform lower bound, the two limiting constants under the stated hypotheses, and the necessary conditions for a subcubic sequence all follow.

At a prime dividing the exponent gcd, the intermediate minimum is irreducible because a factorization after taking the power would factor the preceding minimum by substitution.
Its degree drops by the full factor \(p\), so the common fibre multiplicity preserves \(\mu\), and the full-fibre discriminant formula preserves \(D\) for units.
The final minimum has exponent gcd one, excluding any further full prime fibre.
At a remaining drop the orbit of the label zero has size \(1<h<p\), so its barycenter in \(\mathbb F_p\) is defined and fixed by every affine Galois transformation.
The associated root \(x\zeta_p^j\) lies in \(F\), and \(j\ne0\) since \(x\notin F\).
The ratio with \(x\) generates the group of \(p\)-th roots of unity, giving \(K=F(\zeta_p)\) and \(h\mid p-1\).
The twisted root is again an algebraic unit, but the determinant continues to use the untwisted \(x\).
In particular \(p=2\) cannot be exceptional.

For the distinct exceptional primes the field of their roots of unity has degree \(\prod_{p\in E}(p-1)\) and is contained in \(H=\mathbb Q(\zeta_{w(K)})\).
In Delsinne's theorem the single coordinate \(x\) has infinite order, the exponent is \(3\cdot16=48\), and its relative degree is at most \([K:H]\) because \(H\subseteq\mathbb Q^{\rm ab}\).
Multiplying the height bound by \(n\) gives \(\mu\ge c_0[H:\mathbb Q]/\log^{48}(3n)\), with the sign of \(\log\mu\) in (3) as stated.
A real conjugate of the original input induces a real embedding of \(K\), which excludes all the possible exceptional prime orders.
In the alternative bounded-prime-divisor hypothesis the inclusion of the two groups of roots of unity bounds the number of exceptions without bounding their sizes.

Degree preservation gives \(\mathbb Q(x^{p_i})=K\), hence the index of the two power orders multiplies the discriminant by its square.
The heights \(h(x),p_1h(x),\ldots,p_sh(x)\) are positive and distinct, so all cross resultants are nonzero.
The full powered conjugate set gives \(Q_i\equiv Q\bmod p_i\), and taking the norm of \(Q_i(x)\in p_i\mathcal O_K\) supplies a factor \(p_i^n\).
In the squared confluent product the internal discriminant exponents sum to \(v\), and the initial-to-prime resultant at \(i\) has exponent \(2km_i\).
The other cross factors group into positive powers of absolute integer resultants.
At a node of multiplicity \(m\), summing \(2j+1\) over the divided-derivative rows gives \(m^2\), while the sum of the logarithms of the exterior moduli with multiplicities is \((k+g)\mu\).
The logarithmic cost after division by \(n\) is \(v(\log(nu)-n^{-1}\log|\operatorname{disc}Q|)=v\log(uD)\), valid for either sign of \(\log D\).

On a shrinking sequence the bounded-parameter gap gives \(L=\log D\to\infty\).
Ordering the exceptions gives \(p_j-1\ge j\), so \(B\ge\log(r!)\), and \(r\ge\delta T\) along a subsequence would contradict \(B=o(T\log T)\).
The degree little-oh condition gives the latter estimate by (3), since \(T\log T\sim2L^2/\log L\).
When \(r=o(T)\), the prime-index sandwich and the ordinary prime number theorem give uniform asymptotics away from zero on the index scale \(T\).
For fixed \(\epsilon>0\), the first \(\epsilon T\) terms contribute at most a constant times \(\epsilon T\log T\) to \(f\) and \(\epsilon^2 T^2\log T\) to \(g\) in the limit.
The integer profile stays bounded while \(k\) tends to infinity, so the multiplicities are admissible and rounding \(k\) preserves all four leading terms.
Using \(\sqrt T\log T\sim2L\) and \(\log(uD)\sim L\) in (4) gives the displayed quotient with denominator \(4a^3UJ\).
The choices \(b=2aU\), \(a=W/(2U^2)\) give \(U^3/(WJ)\).
The triangular profiles have \(U/j\to1/2,\ W/j^2\to1/3,\ J/j\to1/6\), which gives \(9/4\) by first taking the lower limit at each fixed \(j\).
For every \(0<c'<9/4\) the eventual inequality \(L\ge(c'/\mu)^{1/3}\log L\) implies \(\log L\ge\tfrac13\log(1/\mu)+O(1)\), yielding the stated inversion constant.

In the uniform estimate each excluded prime in the dyadic interval costs at least \(\log(X_0-1)\) of \(B\).
Taking \(A\) sufficiently large leaves at least \(X_0/(4\log X_0)\) primes and makes this number at least \(k^2\), since \(X_0/\log X_0\to\infty\) uniformly in \(L,B\) as \(A\to\infty\) and \(X_0\log X_0\ge A L^2\).
The two bounds \(L,\log(k+k^2)\le k\log X_0/4\) leave at least \(k^3\log X_0\) in (4), giving the intrinsic estimate since \(k\ll1+L/\log X_0\).
For \(\mu\le1\) one may choose the interval directly from (3) with \(n\) or \(d\) in place of the intrinsic cost.
The lower bound \(\mu\ge\log2\) handles all nonunits with a uniform decrease of the constant.
Under the big-oh degree condition \(X\asymp L^2/\log L\) and \(L/\log X\to\infty\), giving the cubic order with its stated dependence.

If \(\mu(L/\log L)^3\to0\), any subsequence with bounded \(B\log L/L^2\) contradicts the intrinsic cubic estimate.
Thus \(X_0\asymp B\), and \(\mu B\gg(\log B)^2/(L+\log B)\gg1/L\).
Subcubic decay implies \(\mu\le L^{-2}\) eventually, hence \(\log B\ge\tfrac12\log(1/\mu)-O(1)\).
The unrestricted G0219 v6 estimate gives \(\log(1/\mu)=o(L)\), so monotonicity of \(v^2/(L+v)\) gives the asserted lower bound for \(B\), including when \(\log B\) itself exceeds \(L\).
Equation (3) gives the remaining lower bound for \(\log\log(3n)\).
The external height theorem and the prime number theorem enter at their recorded statement and applicability scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Degree and discriminant bounds](../../claims/Yin_C_G0219_v7.md#bound) | Uniform inequality, both degree conditions, both limiting constants, alternative field hypotheses and reduced degree. |
| [Finding](#finding) | [Partial fibres](../../claims/Yin_C_G0219_v7.md#torsion) | Complete removal of full fibres, partial-drop twist, field equality, height normalization and cyclotomic cost. |
| [Finding](#finding) | [Confluent determinant](../../claims/Yin_C_G0219_v7.md#determinant) | Full powered orbits, order inclusions, resultant divisibility, integer multiplicities and both determinant bounds. |
| [Finding](#finding) | [Sparse exclusions](../../claims/Yin_C_G0219_v7.md#sparse) | Factorial cost, changing prime indices, initial segments, step functions, triangular limits and inversion. |
| [Finding](#finding) | [Dyadic choice](../../claims/Yin_C_G0219_v7.md#uniform) | Uniform count, admissibility, multiplicity estimates, intrinsic and degree bounds, nonunits and cubic order. |
| [Finding](#finding) | [Subcubic decay](../../claims/Yin_C_G0219_v7.md#escape) | Subsequences, the lower bound on the logarithm of the exceptional cost and both necessary growth conditions. |
| [Finding](#finding) | [Bounded discriminant parameter](../../claims/Yin_C_G0219_v2.md#gap) | Divergence of the logarithmic parameter on shrinking sequences. |
| [Finding](#finding) | [Full prime fibres](../../claims/Yin_C_G0219_v2.md#partial) | Preservation of measure and normalized discriminant for a full drop of a unit. |
| [Finding](#finding) | [Unrestricted estimate](../../claims/Yin_C_G0219_v6.md#bound) | The upper bound on the logarithm of the inverse measure at growing discriminant parameter. |
| [Finding](#finding) | [Matveev's partial twist](../literature/Mat96/Yin_U001.md#reductions) | Root-of-unity twist at a partial drop, with the field conclusion also derived in the reviewed proof. |
| [Finding](#finding) | [Delsinne's theorem](../literature/Del09/Yin_U001.md#del09-u001) | Nontorsion rank-one specialization, relative degree and exponent 48. |
| [Finding](#finding) | [Abelian relative degree](../../claims/Yin_C_G0345_v77.md#dependent) | Bounding the relative degree over the maximal abelian extension by the degree over a cyclotomic subfield. |
| [Finding](#finding) | [Multiplicity determinant](../../claims/Yin_C_G0147_v184.md#determinant) | Frobenius and normalized-derivative bounds applied to degree-preserving prime blocks. |
| [Finding](#finding) | [Divided-derivative formula](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | Exact exponents in the determinant product on distinct nodes with integer multiplicities. |
| [Finding](#finding) | [Integer profiles](../../claims/Yin_C_G0147_v184.md#profile) | Weighted prime sums and triangular choices with degree ratio one. |
| [Finding](#finding) | [Varying exclusions](Yin_R_G1447_v1.md#finding) | Earlier finding on varying exclusions and the discriminant specialization for degree-preserving primes. |
| [Finding](#finding) | [Prime number theorem](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Ordinary prime asymptotics at modulus one for prime indices and dyadic intervals. |
