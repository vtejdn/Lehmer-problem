---
author: Yin
---

# Independent review of the pole conditions and the Salem polynomials in C963 v3

<a id="finding"></a>
## Validity and scope of the argument

At 2026-12-29T00:36 UTC I found the full argument of C963 v3 valid for the stated signed sums.
I reviewed the working revision with SHA-256 `E7B6EA817F27A45BF08E88038FD9A8AC5B1DEE61C5BED9B350136B45C92E9190` before any assessment was appended.
I was an isolated agent for Sheng Yin and took no part in developing the proof.
I checked the statement, proof and three mathematical comparisons with C963 v1 and reported my initial findings before reading any prior assessment or source review.
I then checked the source evidence for the monic factor property and the setting of the comparisons.
I used no earlier project verdict to justify a step.

### Pole values and multiplicities

For any nonempty finite set of odd positive indices of even cardinality, the sum of the signs is even, so the displayed expression for \(E/2\) is integral.
At a primitive \(2d\)-th root precisely the denominators with \(d\mid n\) vanish, each simply.
Differentiating the product for \(D_d\) before reduction gives \(-zD_d'/n=D_d/(z^n+1)\) in \(A_d\otimes\mathbb Q\), with the polynomial quotient formed before reduction.
For each prime dividing \(L_d\), some \(n\) attains its full exponent, so the \(L_d/n\) generate the unit ideal of \(\mathbb Z\).
This makes \(-zD_d'/L_d\) integral in the quotient, and differentiating the product for \(z^{L_d}+1\) gives its inverse.
Each extra simple factor of \(D\) occurs in at least one of the proposed quotients with the common roots removed.
For that quotient the order of \(x=\xi^g\) divides \(2n/g\) and exceeds two, so the odd exponent \(m/g\) acts invertibly on the roots of this order and both geometric quotients are defined.
Their product is one at every primitive root, proving the unit assertion by monic division.
This proves (1), including cancellation when \(s_d=0\) and the unit conclusion when \(I_d\) is a singleton.

For \(s_d\ne0\), integral divisibility forces \(P^k\mid s_d\) in the quotient, so \(P\) cannot vanish at any of the primitive roots.
The determinant test therefore concerns a nonzero resultant.
The root order identity and reduction in characteristic \(\ell\) give the stated exponent \(e\), including \(e=1\) for \(j=0\) and for the prime two.
The squarefree factorization of \(\overline\Phi_h\) makes the chosen \(B\) nonzero modulo \(f\), while \((PB)^e\) vanishes modulo \(\ell\) in \(A_d\).
If \(k>ev\), cancellation of \(\ell^v\) in this free abelian group leaves a factor \(P^{k-ev}\) on the right and a nonzero residue modulo \((\ell,f)\) on the left, even for \(v=0\).
This proves (2).
The coprimality assumption excludes primes dividing \(d\), and \(|s_d|<2^k\) excludes all remaining primes since their exponent \(e\) is one.

### Construction and separation

For each \(k\ge1\) the choices through \(R,N,S\) and the signs precede the choice of \(M\).
The moment count uses \(\sum_{j=0}^{2k-1}(j+1)=k(2k+1)\) and \(\log_2(k+1)\le k\), giving the strict pigeonhole inequality even at \(k=1\).
Equal cardinalities leave at least one index of each sign in the symmetric difference.
The harmonic sum bound persists up to a fixed positive factor after discarding finitely many primes, allowing every disjoint \(U_i\).
The congruences for \(a\) have pairwise coprime moduli, and the two prescriptions for odd primes in \(R\) concern disjoint size ranges.
Taking larger representatives preserves both sets of congruences.
For unequal \(q,q'\), the term \(a(q'-q)\) dominates the other part of \(\Delta_{ij}\), whose absolute value is at most \(4Q\).
For equal \(q\), the two indices differ by two.
The small prime residues and the distinct residues \(q+\delta\) at any possible larger common prime prove pairwise coprimality.
The interval bounds and paired differences give the claimed range and greatest common divisor.
There are at most \(Q/2\) signs, giving the logarithmic cost, and each totient is below \(3RQ/(16Q^2)\), proving (5).

At each \(R\)-th root the odd order prevents any pole, and the Taylor coefficient of degree \(j\) for a fixed \(\delta\) is a common scalar times a signed sum of \((a+\delta+Rq)^j\).
This yields (6) at every root by (4) and the invertible local change of variable.
The unique least index gives the unique leading term after sign balance, and even one remaining \(n-1\) exceeds \(4kR\).
Thus (7) gives the strict degree inequality and (8) gives the required divisibility modulo every \(M\mid L\), including composite moduli.

The lifts of the roots of \(A_0,C_b,C_R-2\) have orders twice odd integers, multiples of four and odd integers respectively.
The first two sets avoid the branch points, and (5) ensures \(b\ge1\), so \(G\) has \(R-1\) simple interior roots and is coprime to \(C_R-2\).
The perturbation in (8) has powers between \(1\) and \(2R-1\), preserving monicity, reciprocity and the constant term.
At each occupied primitive orbit the odd order \(n/\gcd(n,R)>1\) makes the displayed geometric sum an inverse of \(1-\xi^R\), hence its square inverts \(P_L\).
Disjoint intervals around the interior roots and one root above any fixed \(T>5/2\) exhaust the degree of \(F_L\) for all sufficiently large \(L\).
Lifting gives a simple real root \(\alpha>2\) tending to infinity, its simple inverse and all other roots on the circle.
Two different parameters cannot share any root by the coprimality just checked.
Reducibility would give a monic integral factor missing the simple root \(\alpha\).
Its degree is bounded by the fixed \(2R\) and each coefficient by \(2^{2R}\), so only finitely many parameters are exceptional.
Infinitely many multiples of each \(M\ge2\) remain, and the polynomial may depend on \(M\).

Each \(U_i\) must contain at least two primes by its totient bound.
For a proper divisor \(d>1\) of \(n_i\), the orbit has one contributing index and avoids both zero sets of the perturbation.
The absolute determinant thus grows without bound, contradicting the unit condition for a single integral copy.
At \(-1\) reduction at a prime of \(n_0\) gives \(s_1\ne0\), and (6) gives \(4^k\mid s_1\), consistent with the congruence even as \(|P_L(-1)|\) grows.
On the real ray \(x\ge2\) the normalized tail is at most \(1/(x^2-1)\le1/3<1/2\), so no such \(\alpha\) is a zero of \(E\).

### Sources and limits

I accept Keith Conrad's monic rational factor theorem in the undated author notes, Theorem 2.1 on pages 2–3, at the scope checked in Con26d-U001.
Normalizing a rational factorization of the monic integral \(P_L\) gives precisely the two monic rational factors required there.
I relied on the recorded source inspection and did not re-audit the original proof.
The comparisons in v1 concern its primitive unit test, the prime exponent restriction and its subset moment count.
The extension concerns shared poles of the signed odd family and makes no assertion for arbitrary coefficients of the more general sums in v1.
The construction excludes sufficiency of the occupied primitive tests together with any prescribed finite list of modular tests.
It leaves open whether actual multiplicities at least \(k\) at nontorsion points are attainable with logarithmic coefficient cost \(o(k)\) as \(k\to\infty\).
This review covers the intermediate claim only and excludes development history, unrelated arguments in v1 and Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0963_v3.md#origin) | Primitive tests, preassigned congruences and separation in characteristic zero. |
| [Finding](#finding) | [Pole values](../../claims/Yin_C_G0963_v3.md#poles) | All divisor orbits of the finite signed odd family, including cancellation and singleton cases. |
| [Finding](#finding) | [Multiplicity](../../claims/Yin_C_G0963_v3.md#valuation) | Every resultant prime for nonzero signed sum, including conductor primes and the unit corollary. |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G0963_v3.md#construction) | All choices and estimates in (3)–(8), quantifier order, root distribution and irreducibility. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0963_v3.md#separation) | Proper divisors, the shared pole, the real exclusion and the remaining existence question. |
| [Finding](#finding) | [Occupied primitive orbits](../../claims/Yin_C_G0963_v1.md#units) | Comparison with the unit condition for incomparable indices and even support size. |
| [Finding](#finding) | [Maximal index](../../claims/Yin_C_G0963_v1.md#resultants) | Comparison with the prime exponent bound (9) in the original normalization. |
| [Finding](#finding) | [Moment count](../../claims/Yin_C_G0963_v1.md#torsion) | Comparison of the odd moment collision with all degrees below twice the requested order parameter. |
| [Finding](#finding) | [Monic factors](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 2.1 for monic rational factors of a monic integer polynomial. |
