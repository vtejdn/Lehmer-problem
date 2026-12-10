---
author: Yin
---

# Review of simultaneous residue-degree exclusions at the Lehmer and plastic values

On 2026-12-10T16:24 UTC a reviewer outside the development of G0916 physical version 15 independently examined its three fixed sections and the inputs identified below.
The reviewer worked from the fixed proof and its cited mathematics and derived the finite-field and number-field comparisons independently.
The reviewer had previously examined other local degree and ramification results in this Claim family.

<a id="finding"></a>
## Residue-degree exclusions hold simultaneously at every prescribed prime

The two infima in the first section agree, the Lehmer substitutions retain the exact measure, and the Salem progression approaching the plastic number satisfies the stronger assertion for every least-degree representative.

For each prime \(p\), a nonzero root has degree at most \(b_p\) over \(\mathbb F_p\) exactly when it belongs to one of the multiplicative groups \(\mathbb F_{p^k}^{\times}\) for \(1\le k\le b_p\).
Each such element has \(M\)-th power one, and zero is excluded by the unit constant term.
Every monic integral factor of \(P(z^M)\) therefore avoids all these fields simultaneously and still takes a nonzero value at one modulo each \(p\).
A torsion root in a factor would give a torsion root of the irreducible \(P\) upon taking the \(M\)-th power.
Each irreducible factor is a nontorsion unit and has positive logarithmic measure.
Above each root \(\alpha\) of \(P\), the \(M\) complex roots of \(z^M=\alpha\) contribute a total of \(\log^+|\alpha|\), so some irreducible factor has measure at most that of \(P\).
This proves the required infimum inequality, and inclusion gives the reverse inequality.
At every place above \(p\) the residue of the chosen root generates a subfield of the full residue field, which gives the lower bound on the local and global degrees even when the power basis has nontrivial index.
For \(t=z+z^{-1}\), the residue of \(z\) satisfies \(X^2-\bar t X+1=0\), so its degree is at most twice the residue degree of any trace place, after choosing a place above it.
This gives the strict trace bound with cutoff \(2b_p\), also in characteristic two.
If \(P(1)\) vanishes modulo \(p\), the substitution continues to have the residue root one.

For the displayed degree-ten polynomial I get \(L(1)=-1\).
The record input identifies its exterior root \(\rho\) as a Salem unit of degree ten with minimum measure through that degree.
A positive \(a\)-th root of \(\rho\) in \(\mathbb Q(\rho)\), for \(a>1\), would be a unit generating that same field and have strictly smaller positive logarithmic measure.
Writing \(z=\rho^{1/M}>0\) and \(k=[\mathbb Q(z):\mathbb Q(\rho)]\), the conjugates in the relative norm are root-of-unity multiples of \(z\), giving norm \(\pm z^k\) in the chosen real embedding.
Bézout's identity then places \(z^{\gcd(M,k)}\) in \(\mathbb Q(\rho)\), forcing \(M\mid k\), and \(k\le M\) gives equality.
The minimal polynomial of \(z\) thus has the full degree \(10M\) of \(L(z^M)\).
The root formula gives multiplicative measure \(\rho\), and taking the \(M\)-th power drops the degree to ten whenever \(M>1\).
Requiring divisibility by all the group orders in each successive finite list allows the exponents to increase while the least trace residue degree at each fixed prime tends to infinity.

For \(F_n=z^nf-g\), the negative-completion input applies to all \(n\ge8\), including the odd indices used in the progression.
On the unit circle the seed and its reciprocal have the same nonzero modulus, so the perturbed polynomial \(z^nf-tg\), \(0<t<1\), has one exterior zero.
Passing to the limit gives at most one exterior zero with multiplicity.
The signs \(F_n'(1)=7-n<0\) and \(F_n(\theta)>0\) locate that zero in \((1,\theta)\), and anti-reciprocity provides the unique interior zero.
The two belong to the same irreducible unit factor by the product of root moduli, and a reciprocal quadratic factor is excluded by \(\theta+\theta^{-1}<3\).
At this exterior root \(F_{n+1}(\beta_n)<0\), so strict increase follows, and \(f(\beta_n)=\beta_n^{-n}g(\beta_n)\) forces its limit to equal \(\theta\).
For each \(h\ge1\), every embedding above the identity on \(\mathbb Q(\beta_n^h)\) sends \(\beta_n\) to a conjugate of modulus \(\beta_n\).
There is just one such conjugate, and separability gives relative degree one.

Direct expansion gives \(B=z^6+z^5-z-1=(z+1)(z^5-1)\), which divides \(z^{10}-1\) since \(z+1\mid z^5+1\).
The finitely many divisibility and valuation requirements on \(N\) hold for all multiples of a suitable common multiple.
In \(z^3F_n=B+(z^N-1)f\) one may cancel \(z^3\) for divisibility by \(B\), since \(B(0)=-1\).
In characteristic \(p\), writing \(N=p^a u\) with \(p\nmid u\) gives \(z^N-1=(z^u-1)^{p^a}\) with separable \(z^u-1\).
Each tested nonzero residue is a root of \(z^N-1\), hence has multiplicity exactly \(p^a\).
Because \(B\) is monic of degree six, division leaves multiplicity at least \(p^a-6>0\), including at 2 and 5.
The resulting identity gives \((F_n/B)(\xi)=\xi^{-3}\), which is nonzero.
The exterior root lies outside the zeros of \(B\), so its monic minimal polynomial divides this integral quotient and inherits all the exclusions.

The distinct increasing \(\beta_n\) have bounded measure, and the elementary symmetric bounds give finitely many monic integer polynomials of each bounded degree in this measure range.
Consequently their degrees tend to infinity even along the progression.
The bounded-measure classification applies with fixed \(H=\log\theta\) and eventually large half-degree, and it covers all integer polynomials attaining least degree at each individual measure.
Changing the sign of the variable preserves every tested finite field, and the trace generator changes at most by sign.
Increasing the finite lists and their cutoffs, and choosing indices beyond the classification threshold at each stage, proves the simultaneous diagonal assertion.
The positive logarithmic measures converge to \(\log\theta>0\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Finite residue sieve](../../claims/Yin_C_G0916_v15.md#sieve) | Both infimum inequalities, all factors, the condition at one and the local and trace degree bounds. |
| [Finding](#finding) | [The exact Lehmer value](../../claims/Yin_C_G0916_v15.md#lehmer) | Irreducibility and degree at every radical, exact measure, diagonal trace exclusions and power degree loss. |
| [Finding](#finding) | [The plastic-limit family](../../claims/Yin_C_G0916_v15.md#plastic) | All positive powers, simultaneous progressions, repeated modular roots, signed least-degree representatives and diagonal limits. |
| [Finding](#finding) | [Degree-ten positive radicals](../../claims/Yin_C_G0901_v413.md#powers) | Relative degree over the real Salem field for every positive radical exponent. |
| [Finding](#finding) | [Degree-ten record](../../claims/Yin_C_G0901_v377.md#records) | Identification and fixed degree record used in the radical argument, taking the reported catalogue coverage as input. |
| [Finding](#finding) | [Negative Salem completions](../../claims/Yin_C_G0345_v131.md#minus) | Unique exterior conjugate, Salem property, monotonicity and plastic limit, including odd indices. |
| [Finding](#finding) | [Bounded-measure classification](../../claims/Yin_C_G0916_v14.md#equality) | Fixed logarithmic measure bound and sufficiently large half-degree give every least-degree representative. |
