---
author: Yin
---

# Independent review of the Mahler bound from a parameter disk

## Finding

I find both inequalities (1) and (2), the uniform family consequence and the two illustrations valid under the stated hypotheses of [C1013 v5](../../claims/Yin_C_G1013_v5.md#statement).
The stronger estimate uses only roots inside the unit circle and retains the full coefficient contribution to the logarithmic measure.
The existence of suitable parametrizations with uniform control for the general Lehmer problem remains outside this finding.

I conducted this isolated review for Sheng Yin at 2026-12-31T08:26 UTC as a fresh agent with no role in developing the proof.
I checked the entire working candidate with SHA-256 `681DFB64DB414DD9A0EC52D0FC475D76C5C2574C09E99F47D2ADB431FD4CF522`.
The assignment supplied project context and earlier adoption identifiers.
I formed my initial findings from the candidate and the polynomial calculation in [C1013 v2, (5)](../../claims/Yin_C_G1013_v2.md#chart) before consulting the relevant v2 decision and the cited source inspections.
I used no prior proof review, development dialogue or author defense as evidence.

### Inversion and repetitions

Each Laurent term with exponent pair \((k,\ell)\) becomes \(t^{Ak+B\ell}\) times a holomorphic unit up to its coefficient.
A common power clears every pole, so the germ identity extends throughout the punctured disk for either sign of \(B\) and for \(B=0\).
Continuity on the closed disk, when assumed, gives the same supremum by density.
For each \(|s|<R'\) one can choose \(|s|e^{M/A}<b<R\), even when \(M=0\).
On every circle of radius \(b'\) with \(b\le b'<R\), the lower bound \(b'e^{-M/A}>|s|\) gives the strict comparison required by Rouché.
The count of one with multiplicity gives simplicity and rules out additional solutions anywhere in the disk.
The same compact disk works for nearby values of \(s\), so uniqueness gives continuity.
The forward difference quotient tends to \(\phi'(t(s))\ne0\), and its reciprocal gives \(t'(s)\).
Since \(\phi'(0)=1\), composition preserves \(c_j\), and \(t=s\exp(-U(t)/A)\) gives both identities in (3).

Equal first coordinates force a rotation by an \(A\)-th root of unity.
The quotient of the second coordinates extends across zero with value \(\omega^B\), including when the coordinates have poles there.
An identical quotient of one therefore forces \(\omega^B=1\) and a continuous difference \(H(\omega s)-H(s)\) in \(2\pi i A\mathbb Z\) with value zero at zero.
Conversely the germ equality extends throughout the inverse disk.
Comparison of the degree \(j\) terms gives \(\omega^j=1\).
By Bézout's identity these symmetries form a subgroup of the \(\gcd(A,B,j)\)-th roots of unity even for \(B\le0\), so \(h\mid\gcd(A,B,j)\).
Their action is free on nonzero parameters and preserves each radius.
Each other rotation admits only isolated coincidences, finitely many on each smaller closed disk.
Their projected exceptional phases are countable even if coincidences accumulate at the outer boundary.

### Polynomial roots and normalization

The determinant is \(-(Bu+Ar)/d=-1\), and substituting the displayed inverse recovers both coordinates.
This preserves Haar probability on the torus, and the clearing monomial has modulus one there.
The first varying term of \(Z\) is \(Z_0c_js^j/d\), so a nonzero polynomial in \(Z\) alone cannot vanish on this image.
Shifting the extreme exponents therefore yields \(n>0\) with both extreme coefficients nonzero as polynomials.
Their zeros exclude only finitely many phases, including every identically zero specialization and every loss of degree or of the nonzero constant term.

At every remaining phase the two circle means for \(Q\) and its reversal agree by inversion.
Jensen's root formula subtracts the logarithms of the respective leading coefficient moduli from these means to give the sums for \(w\) and \(1/w\), counting multiplicities.
The integrated sums are \(m(P)-m(a_n)\) and \(m(P)-m(a_0)\), respectively.
Each coefficient measure is nonnegative by its nonzero integral leading coefficient, including for constant coefficients.
The slice identities give measurable integrable sums by logarithmic integrability on the tori, without a choice of ordering of roots.
Adding gives the absolute logarithm estimate in (5), with \(4\pi m(P)\) in v2 divided by \(2\pi\) for probability measure.
The reversal alone gives (6), with unit roots contributing zero.

### Counting and averaging

For \(0<\rho<R'\) each fiber in the closed disk is finite by nonconstancy and analyticity past that circle.
The critical points of \(Z\) are isolated, so their values add only a countable set to the excluded phases.
Omitting these values, \(Z_0\), the exceptional coincidences and the coefficient exceptions leaves simple preimages with \(s\ne0\).
For a fixed \((\zeta,w)\) the inverse monomials recover one pair \((f,g)\), so at most \(h\) such parameters give this root.
On \(|Z|=1\) we have \(\Re H=0\) and \(|W|=|s|^d<1\).
Thus \(d\log(\rho/|s|)\le\log(1/|W|)\), and a repeated polynomial root can only increase the available sum in (7).
No count of parameters outside the disk is needed.

For \(\zeta\ne Z_0\) the center value of \(Z-\zeta\) is nonzero.
Centered Jensen gives the boundary mean minus the center logarithm with positive weights \(\log(\rho/|s|)\).
Even a multiple zero on the circle has an integrable logarithmic singularity and weight zero.
For each fixed \(z\) on the unit circle the polynomial \(Z(\rho z)-\zeta\) in \(\zeta\) has leading coefficient of modulus one and mean log modulus \(\log^+|Z(\rho z)|\ge0\).
Consequently the integral of the negative part is at most that of the positive part, bounded by \(\log(1+\max_{|s|=\rho}|Z(s)|)\).
Tonelli on both Borel parts gives absolute integrability and justifies the exchange even near singular phases.
The center logarithm is integrable with mean zero since \(|Z_0|=1\), and assigning \(N_\rho(Z_0)=0\) changes no integral.
The real part of \(H\) has mean zero, so its positive part has half its absolute integral.
This gives the factor \(1/(2d)\) in (8).

Uniform convergence on each inner circle gives Fourier coefficient \(c_j\rho^j/2\) for \(\Re H\) at frequency \(j>0\), since the conjugate series has only negative frequencies.
It follows that
\[
  \frac{|c_j|\rho^j}{4}
  \le d\int_{\mathbb T}N_\rho\,d\lambda
  \le h\bigl(m(P)-m(a_0)\bigr)\le h\,m(P).
\]
Using (5) instead in (7) gives the upper bound \(2h\,m(P)\).
Only the numerical lower bound needs a limit as \(\rho\uparrow R'\), so no uniform bound on the boundary integrals as the radius increases is required.
The divisibility of \(h\) gives the second inequality of (1), and the family assumptions give \(|c_j|\ge d\ge h\) and \((R')^j\ge e^{-C}\) in (2).

### Examples and limits

In both examples \(s=t\), \(H=NV\), \(d=j=c_j=N\) and \((R')^N=e^{-1}\).
For \(1+t^N\) all \(N\) rotations preserve \(H\), and omission of \(h\) in (1) would force \(N/(8e)\le\log 3\) for every \(N\).
For the second logarithm the perturbation has modulus at most \(2/e<1\) on the closed disk.
Since \(N+1<2N\) even at \(N=2\), the coefficient \(N\) in degree \(N+1\) forces the stabilizer to be trivial.
Substitution gives \((g-1-f)^N=f^{N+1}=t^{N(N+1)}\), and the torus supremum of the polynomial is at most \(3^N+1\).
Thus \(N/(4e)\le m(P)\le\log(3^N+1)\) and \(\gcd(A,B,j)/h=N\).
When \(J\equiv0\), the constant \(Z\) removes the counting argument and \(Y-X\) has measure zero by its unit root in each slice.

### Source coverage

I accept the inputs at the editions and passages in the bindings below after checking their hypotheses and normalization against the local source inspections.
The polynomial root sum is the deduction from centered Jensen recorded in the Den09 unit.
The centered corollary and boundary argument in Hay59 suffice despite the recorded display issue in its general theorem.
Tao11, Theorem 1.7.15, applies directly to the nonnegative parts on two probability circles, independently of the duplicated order printed in Theorem 1.7.21.
I found no unresolved source issue for these uses.
I did not reinspect original editions or audit the external proofs.
This review makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Local coordinate](../../claims/Yin_C_G1013_v5.md#origin) | I checked the stated use of the earlier phase average and the role of the local coordinate. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1013_v5.md#statement) | I checked the Laurent germ, all orders and phases, the disk hypotheses, both bounds and the family quantifiers. |
| [Finding](#finding) | [Inverse disk](../../claims/Yin_C_G1013_v5.md#inverse) | I checked the strict comparison, uniqueness, simplicity, holomorphic inverse and first coefficient in (3). |
| [Finding](#finding) | [Repetitions](../../claims/Yin_C_G1013_v5.md#fibers) | I checked the exact stabilizer action, divisibility and countable exceptional images. |
| [Finding](#finding) | [Interior roots](../../claims/Yin_C_G1013_v5.md#roots) | I checked the unimodular substitution, specialization, reversal and coefficient terms in (4) through (6). |
| [Finding](#finding) | [Parameter average](../../claims/Yin_C_G1013_v5.md#average) | I checked the exceptional phases, multiplicities, Jensen weights, boundary zeros and exchange of integrals in (7) and (8). |
| [Finding](#finding) | [Coefficient](../../claims/Yin_C_G1013_v5.md#coefficient) | I checked Fourier extraction, both constants, the numerical radius limit and the uniform consequence. |
| [Finding](#finding) | [Illustrations](../../claims/Yin_C_G1013_v5.md#examples) | I checked both logarithms, equations, stabilizer sizes and measure comparisons for every integer \(N\ge2\). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1013_v5.md#limits) | I checked the constant case, repeated factors and the restriction to parametrizations satisfying the hypotheses. |
| [Finding](#finding) | [C1013 v2](../../claims/Yin_C_G1013_v2.md#chart) | I independently checked the polynomial calculation through (5) and its conversion to Haar probability. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the strict disk comparison with multiplicity in Corollary 7.44 of the 14 May 2023 notes, pages 83–84. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, Haar probability and Laurent integrability in arXiv v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including leading coefficients, removal of zero roots and roots on the unit circle. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked both uses of centered Jensen and the boundary convention in the TIFR electronic edition, Part I, Section 1.2, pages 3–4, (1.2). |
| [Finding](#finding) | [Tao11](../literature/Tao11/Yin_U001.md#fubini) | I checked both orders for nonnegative Borel parts under Theorem 1.7.15 of the preliminary edition, pages 200–201. |
