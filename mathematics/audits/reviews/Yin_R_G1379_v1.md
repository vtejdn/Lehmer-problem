---
author: Yin
---

# Independent review of sparse complex factorizations with cyclotomic corrections

At 2026-12-11T04:47 UTC a reviewer for Yin independently checked all four sections of the fixed G0147 v126 claim.
The reviewer previously reviewed the truncated first-coefficient estimate in v123 and received the present proof after its development.

<a id="finding"></a>
## The torsion divisor of a complex factor and its cost at the genuine first index

I find (1)–(3) valid for the stated full power lists, arbitrary integer multiplicities and complex Laurent factors.
The rotation orders need no uniform bound, including when the correcting factor has poles on the circle.

After shifting a factor \(H\) to nonnegative powers, its torsion-root evaluation rows lie in the hyperplane cut out by its complex coefficient vector.
Their span has rank \(l<s\).
Membership in that span is necessary and sufficient among torsion points, since the full span lies in the hyperplane.
After selecting \(l\) pivot columns, the \(s-l\) indicated bordered minors characterize membership by solving in the pivot columns.
The coefficient of the test row's nonpivot power in its own minor is the nonzero pivot determinant up to sign.
Distinct exponents thus exclude an identically zero minor, even if terms in its expanded determinant cancel.

Each uncollected minor has at most \((l+1)!\le s!\) signed terms with torsion scalar.
At a torsion zero a partition into minimal vanishing blocks exists, and G0262 v2 applies also with repeated root-of-unity parts and rational signs.
For each partition use one prescribed base per block and retain exactly the normalized ratios whose signed block sum is zero.
This bounds the number of lists by \({\rm Bell}(s!)D_{s!}^{\,s!}\).
If every exponent difference is zero in a consistent list, the block cancellations are identities, contradicting nonvanishing of the minor.
Otherwise a single solution is torsion since a nonzero power of it is torsion.
Dividing by that solution identifies the entire fiber with the roots of unity of order dividing the gcd of the nonzero absolute differences.
Conversely every point of the fiber satisfies the minor.
Distributing intersection over the at most \(s-l\) unions gives at most \(U_s\) cosets, including the possibility of the empty set.
I also checked Evertse’s theorem and the formulation up to proportionality on pp. 1–3 of the retained paper as a comparison for arbitrary complex coefficients. [Theorem in the retained manuscript](../../literature/pdf/Eve99.pdf#page=2)
The determinant argument uses the rational minimal-relation bound directly.

The first \(t\) Euler derivatives characterize multiplicity at least \(t\) at each nonzero root.
The Vandermonde determinant on the distinct exponents precludes multiplicity \(s\), and the positive-order Euler derivatives of a shifted nonmonomial retain at least one term.
Hence the \(t\)-th layer has at most \(U_s^t\) cosets.
Inclusion–exclusion takes at most \(2^{U_s^t}-1\) signed binomials, even with coincident cosets.
Summing the layers realizes the full divisor.
Normalizing every factor at zero fixes the scalar, and the products have no support at zero.

For the trinomial, the two circles for \(w=bz^u\) have radii \(|b|,|c|>0\) and distinct centers \(0,-a\).
Each intersection fixes both \(z^u\) and \(z^v\), with each nonempty torsion fiber a single coset of \(\mu_{\gcd(u,v)}\).
If the derivative vanishes then \(ubz^u=-vcz^v\), forcing collinearity with \(a\) by the trinomial equation.
An intersection on the line of centers is a tangency, so there is only one such pair and its multiplicity is at most two throughout the fiber.
Indeed substitution of another point in that fiber leaves both monomial values unchanged and preserves multiplicity.
In the two-intersection case both fibers are simple.
The example \((1-z^k)^2\) needs two binomials when counted with repetition, since a single binomial has simple nonzero roots.
Thus \(J_1=0,\ J_2=1,\ J_3=2\) work and the bound for \(s\ge4\) increases with \(s\).

Collecting the torsion divisors of the factors with their signed multiplicities recovers exactly the divisor of \(C\) because \(F\) is torsion-free.
For \(1-\omega z^k\), summing the first \(g\) squared logarithmic-derivative coefficients gives \(k^2\lfloor g/k\rfloor\).
Under the \(p\)-th power map, the \(k\) bases give \(k/t\) distinct values of multiplicity \(t=\gcd(k,p)\) with rotation \(\omega^{p/t}\).
The normalized truncated Euclidean norm of the difference is therefore at most \(1+t\le1+p\), also when \(k>g\) but \(k/t\le g\).
Triangle inequalities over the signed factors give the input \(\sqrt{E_{p,g}(C)}\le(p+1)\sum_i|e_i|J_{s_i}\) in v123 at the first index of \(F_{[p]}/F\).
This gives (1), and \(J_s=s-1\) up to three terms gives the coefficient \(4\log2+1\) in (2).
For the qualitative alternative, expansion gives at most \(2^K\) terms on each side of the quotient.
Cross multiplication imposes a rational homogeneous linear system on these supports, whose kernel complexifies to the complex kernel.
Each coordinate is nonzero somewhere in the rational kernel, since it is nonzero on the given complex solution.
Avoiding finitely many proper hyperplanes over \(\mathbb Q\) preserves both supports and the quotient, including any common factors of the two representatives.

At the least dyadic \(m\), \(m\mu\in[u,2u)\).
The first logarithmic coefficient equals the first coefficient difference because both constant terms are one and all lower positive coefficients agree.
Reversal preserves the full power congruence, so \(|b|\ge2m\ge2u/\mu\).
Inserting \(p=2\) into (1), using \(e^{-3m\mu}\ge e^{-6u}\) and dividing by three yields (3) with the stated additive \(-2/3\).
A bound on \(K\) bounds each active nonmonomial support by \(K+1\) and its total absolute factor multiplicity by \(K\).
Bounded support size separately makes the right-hand cost linear in \(K\).
In the final example the roots of \(1-z^2\) contribute \(0\) and \(2\) to the first two power sums, while the quadratic contributes \(3\) and \(7\).
The first logarithmic coefficient is therefore \(-4-2t\) with fixed positive measure and corrected cost two.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Uniform coefficient bound](../../claims/Yin_C_G0147_v126.md#coefficient) | Genuine uncorrected first index, signed Laurent factorization, absolute multiplicities, fixed-cost bound and three-term constant. |
| [Finding](#finding) | [Torsion divisor](../../claims/Yin_C_G0147_v126.md#torsion) | Complex row span, nonzero minors, minimal block lists, exact torsion cosets, crossing intersections, multiplicity layers and all cases through three terms. |
| [Finding](#finding) | [Rotated binomial cost](../../claims/Yin_C_G0147_v126.md#cost) | Signed cancellation, full power with rotated coefficient and multiplicity, normalized Euclidean costs and rational-kernel alternative. |
| [Finding](#finding) | [Dyadic measure window](../../claims/Yin_C_G0147_v126.md#window) | Divisibility, scaling constants, fixed and variable support bounds and the torsion-root counterexample. |
| [Finding](#finding) | [Rational minimal relation](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | Repeated roots of unity, signed terms and product of primes bounded by the length of one minimal block. |
| [Finding](#finding) | [Rational cosets](../../claims/Yin_C_G0345_v330.md#cosets) | Fixed rational coefficients, admissible normalized patterns and translations of gcd root groups. |
| [Finding](#finding) | [Multiplicity layers](../../claims/Yin_C_G0345_v330.md#multiplicity) | Euler derivatives, Vandermonde truncation and inclusion–exclusion. |
| [Finding](#finding) | [Evertse's theorem](../literature/Eve99/Yin_U001.md#eve99-u001) | Checked the complex nondegenerate-solution statement and its homogeneous normalization for the cited comparison. |
| [Finding](#finding) | [Truncated comparison](../../claims/Yin_C_G0147_v123.md#coefficient) | Bound with \(4(p+1)K\log2\), the additive two and the normalized energy at the uncorrected first index. |
| [Finding](#finding) | [Complete sparse parent](../../claims/Yin_C_G0147_v33.md#sparse) | Earlier integral parent and full cyclotomic part used for comparison. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0147_v57.md#compression) | Earlier monic integral parent, rational normalization condition and complete cofactor, compared with complex signed factors. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Full lists, coefficientwise modulus \(2m\) and degree independence. |
| [Finding](#finding) | [Irreducible window](../../claims/Yin_C_G0147_v118.md#coefficient) | Least dyadic choice and interpretation as powered minima when degree is retained. |
