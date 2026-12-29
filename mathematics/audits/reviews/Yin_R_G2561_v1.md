---
author: Yin
---

# Independent review of the periodic test at one for the trace selection

<a id="finding"></a>
## The periodic test holds at each fixed precision

At 2026-12-29T02:53 UTC I found the full [statement and argument of C964 v2](../../claims/Yin_C_G0964_v2.md#statement) valid at SHA-256 `27DFCAE27DB88B5B2E28650FB5527B9D6583836F708656FC4D4DE4DE125C2946`.
I was a separate reviewing agent for Yin with no role in developing the proof or programs.
I formed and reported my first findings from the unassessed text, the mathematical input in v1 and the two programs before consulting prior assessments, reviews or source inspections.
I received no development discussion or author defense.
I then checked the input evidence and independently recomputed the finite data.

### The local factor and the logarithm

The trace polynomial is separable, its kernel contains \(0,1\) for even \(k\), and squaring and \(y\mapsto y+1\) give the two permutations required on the selected set.
The \(d\) images and zero determine the monic polynomial in v1 (4).
The odd exponent \(D\) gives simple residue roots of \(F\), so the coprime factor correction in v1 applies at every precision.
Monic rational division and the monic factor property give integral factors under descent.
Then the odd \(Q(1)\) divides \(2(-1)^b\).

In the indicated free complete ring every nonzero element is a power of two times a unit by reduction after removing its maximal power of two.
The simple-root correction therefore works for both \(X^D-1\) and \(Q\), with distinct reductions ensuring unit differences.
Since \(N\) is odd, \(F(-u)=B(u^q)-u^D B(u^{-q})\).
Squaring gains at least one digit per step and evaluating \(B\) gains one further digit on congruent arguments.
In particular \(rk+1\ge r+2\) suffices for the factor \(u^{q^k}\) in the root formula.
All \(1\pm t\) on the selected set are units, and squaring cancels the product of \(1+t\) exactly.
The logarithm identities converge by the bound \(n-\nu_2(n)\) on the terms of degree \(n\) in the difference from one.
On \(1+4\mathcal O\) the linear term dominates, so the product congruence transfers to logarithms and the sign choice for an odd scalar is valid for all \(h\ge3\).

### The moment comparison

Reversing v1 (4) leaves just the \(i=0,1\) terms below degree \(q^2-1\) over the residue field.
The quotient \(G_{\mathcal T}(z)(1-z^q)/G_{\mathcal T_0}(z)\) thus has even nonconstant coefficients in this range.
Its logarithm retains evenness since \(n-\nu_2(n)\ge1\).
At degree \(a2^{H-1}\) for \(a>0\), the logarithmic derivative with the factor \(-z\) gives divisibility by \(2^H\), and \(2^H\mid q\) removes the extra contribution of \(1-z^q\).
Squaring, inversion and the cardinality difference cover all signed indices including zero.

For weight \(m\), logarithmic differentiation in \(x\) clears the denominator \(m\) and the support lies in \([-mbq,mbq]\).
The bound \(m2^{\nu_2(m)-m}\le1\) puts the entire support strictly inside the moment range at \(H=h-m+\nu_2(m)>0\).
The multiplier \(2^m/m\) restores exactly the lost precision.
On the smaller set the two logarithms agree at the added point \(1\).
For surviving weights \(mb\le 2^{h-1}b\le q-1\), and equality would make \(q-1\) even.
Hence summing over the group leaves only the constant term of \(\log R_b\) multiplied by \(q-1\equiv-1\bmod 2^h\).

### Recurrence and indices

The subset product formula obeys the add-or-omit recurrence including \(\ell>b\), and reflection supplies the second numerator term.
For each product the pole multiplicities at \(1,-1\) are at most \(m\) and those at order \(d'>2\) at most \(\lfloor m/d'\rfloor\).
The denominator \(P_M\) also covers these multiplicities at every divisor order.
Each numerator offset lies between \(1\) and \(\ell(\ell+1)/2\) per factor, so their sum lies strictly between zero and \(\deg P\).
Backward solution of the homogeneous recurrence for the extended partial fractions uses the nonzero leading coefficient of \(P\) and the zero positive-degree coefficients of \(P/P\).
It gives zero throughout the necessary negative range, including the indices occurring at \(b=0\).
Passing to an arithmetic progression in coefficient indices can only lower the root orders by divisibility and cannot raise the polynomial degrees.
Thus (5) holds from \(b=e\), and both end coefficients are units, making the finite shift invertible.

For \(b=\lfloor q/r\rfloor\) the stated threshold gives (1) since \(q^2/r>1\), and \(k=q^2\) satisfies \(4s\le2q(q+1)<q^3-2\le d\).
For each modulus, choosing \(v\) odd is possible also for \(c=0\).
For large \(\ell\), taking \(\ell\equiv-n_0\) modulo the full power of two in \(j!\) settles the congruence at two.
At each odd prime power the previously imposed moduli determine \(\ell\) modulo \((p-1)p^{i-1}\), hence determine \(2^\ell\bmod p^i\).
The prescribed residue reduces to the preceding one at that prime, and the final prime powers are pairwise coprime.
This yields arbitrarily large \(\ell\), including when the odd part is trivial.
The powers \(2^{r-\ell}\) and \(2^{n_0}\) then differ by a multiple of \(p_0v\), so division by \(v\) and taking floors preserve the desired congruence.
Taking residue zero works separately for each fixed precision since \(\lambda_0=0\).
For large powers of two \(r\), the index is a power of two divisible by \(32\) and prime to three, leaving precisely the two possibilities excluded at \(h=7\).

### Exact finite checks

I inspected and ran both programs with Python 3.14.3 using the linked reproduction commands.
The SHA-256 of [main.py](../../computations/programs/Yin_J_G0220/main.py) was `A70FAD7DB7D6B06D61AACF9AEF84EB5FCC58DADEB40C77793F28426C27B814F8`.
The SHA-256 of [verify.py](../../computations/programs/Yin_J_G0220/verify.py) was `833E293D25EF17759474908EB95B25ACDAC6B4CA64265AD00A5D2E6CFA7379E7`.
The first retains the extra bit needed for division by two, uses centered symmetry for constant terms and removes powers of two before modular inversion.
The second computes signed subset sums and the coefficients of \(xR'/R\) exactly, then reconstructs the series from the numerator of degree below 40 by successive factor divisions.
In both truncations \(m-\nu_2(m)\ge9\) for \(m\ge9\).
At \(M=8\) the degree is \(36+4=40\).

As a cross-check I divided the Laurent numerator directly by \(1+t\) over the integers for \(0\le b<40\).
With \(E=R_b(t,2)^2-1\) divisible coefficientwise by four, I computed
\[
  \lambda_b\equiv [t^0]\sum_{j=1}^4\frac{(-1)^{j-1}E^j}{2j}\pmod{512}.
\]
Indeed \(2j-1-\nu_2(j)\ge9\) for \(j\ge5\).
Convolution modulo \(4096\) retains enough bits for every division, and each unreduced coefficient in packed multiplication was at most \(3121\cdot4095^2<2^{48}\).
All 40 entries matched the printed vector.
I expanded \(P_8\) by subsets and binomial coefficients, generated through \(b=1959\), verified the entire return at 1920 and compared all overlapping entries at successive shifts through the first return for each precision.
The least periods and zero counts for \(h=4,\ldots,9\) were \((1,1),(8,4),(48,12),(96,12),(960,60),(1920,60)\).
Every zero list agreed with both programs, including exactly \(0,1,6,9,15,40,55,80,86,89,94,95\) at \(h=7\).

### Limits and source checks

The mathematical text of v1 before its assessment matches the revision reviewed in R2560.
I checked the trace and lifting arguments and the use of the monic factor theorem at one.
The simple-root step is proved locally and agrees with the unit-derivative specialization in Con26e after inverting two in the complete ring.
I used the recorded source inspections without reopening the originals.
I did not recheck the other measure or period results of v1, reconstruct the large local factors numerically, or audit the development history.
Passing at one gives a necessary condition for rational descent and establishes neither descent nor a resolution of the full Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0964_v2.md#origin) | Limitation of any fixed precision at one. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0964_v2.md#statement) | All admissible trace parameters, \(h\ge3\), (1)–(2), auxiliary \(b=0\), periods and both assertions on indices. |
| [Finding](#finding) | [Roots](../../claims/Yin_C_G0964_v2.md#roots) | Simple lifts, (3), product, logarithm and the scalar sign. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0964_v2.md#moments) | Both signs and zero in (4), coefficient support, truncation and the character sum. |
| [Finding](#finding) | [Period](../../claims/Yin_C_G0964_v2.md#period) | Subset formula, pole orders, negative indices and (5) from the first state. |
| [Finding](#finding) | [Finite case](../../claims/Yin_C_G0964_v2.md#finite) | All initial terms, six periods and counts, residues at seven, threshold and powers of two. |
| [Finding](#finding) | [Indices](../../claims/Yin_C_G0964_v2.md#indices) | Every positive modulus and every residue in (6), and infinite survival separately at each precision. |
| [Finding](#finding) | [Trace selection](../../claims/Yin_C_G0964_v1.md#statement) | Definitions, hypotheses, local factor, necessary value at one and admissibility for \(k=q^2\). |
| [Finding](#finding) | [Trace identity](../../claims/Yin_C_G0964_v1.md#lift) | Kernel, permutations, (4), simple reduction and unique monic lift. |
| [Finding](#finding) | [Endpoint](../../claims/Yin_C_G0964_v1.md#integers) | Integrality under descent and the odd divisor of \(F(1)\). |
| [Finding](#finding) | [Coprime lifts](../../claims/Yin_C_G0345_v216.md#lifts) | Degree-bounded correction for coprime monic reductions at two. |
| [Finding](#finding) | [Monic factors](../literature/Con26d/Yin_U001.md#con26d-u001) | Recorded Theorem 2.1, pp. 2–3, for the factor and monic complement. |
| [Finding](#finding) | [Simple roots](../literature/Con26e/Yin_U001.md#con26e-u001) | Recorded Theorem 9.1, p. 18, as a comparison for the unit-derivative case. |
| [Finding](#finding) | [Earlier review](Yin_R_G2560_v1.md#finding) | Applicability of the selection, trace, lifting and integrality checks to the v1 input. |
| [Finding](#finding) | [Calculation](../../computations/programs/Yin_J_G0220/readme.md#statement) | Initial range and conditional use of the recurrence through 1920 shifts. |
| [Finding](#finding) | [Programs](../../computations/programs/Yin_J_G0220/readme.md#run) | Both linked native programs, their exact arithmetic, finite coverage and reproduction. |
| [Finding](#finding) | [Cycles](../../computations/programs/Yin_J_G0220/readme.md#results) | All six least periods, counts and complete zero lists. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | Distinction between the test at one and the unrestricted gap question. |
