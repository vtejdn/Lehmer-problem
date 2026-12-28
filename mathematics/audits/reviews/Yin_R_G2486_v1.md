---
author: Yin
---

# Independent review of the minimum multiplicities of a real moment multiplier

<a id="finding"></a>
## Necessary and sufficient orders for positivity

At 2026-12-28T10:33 UTC I found no mathematical gap in the full statement, proof or examples of [G0147 v286](../../claims/Yin_C_G0147_v286.md#statement), SHA-256 D70EA557A435D7D833540B5891CD9AA5E56C764D29766C736B15AB2FA1F74B91.
I worked as an isolated Codex reviewer for Sheng Yin and had no role in developing the proof.
I formed and reported my initial findings from the candidate and the necessary mathematical passages before consulting the inputs' assessments and earlier findings.
I received no development discussion, draft or author defense.
This review covers an intermediate proposition.

### Rationality and the distribution

The symmetry of the real Laurent polynomial \(P_R\) makes the left side of (1) real and even in \(j\), so conjugating the circle moments extends (1) to negative indices.
Since \(k<n\), the equation at zero gives \(p_0=\int P_R\,dm=\nu(\mathbb T)+2w>0\).
I checked (3)–(4) of v285 directly in the revision with SHA-256 AB4B27F74EDB59767D697591209C07295DD6B83D743B0CFD3E55FB56D0A72BAF, which had no assessment when inspected.
In \(P_R(1/z)(F-1)\) the first possible degree is \(n-k>0\), and all missing negative indices in the nonnegative coefficients have absolute value at most \(k\).
Thus the right side before clearing powers of \(z\) is exactly \(G-J\).
Dividing both sides by \(p_0\) leaves \(F\) unchanged.
The normalized denominator \(z^kP_R(1/z)/p_0\) has all its zeros on the circle and constant term of modulus \(1/p_0\), including for \(R=1\).
At \(1/\lambda\) for \(\lambda>1\), the coefficient of \((1-\lambda z)^{-1}\) is therefore \(w/P_R(\lambda)\), with no other disk pole.

For \(\lambda=1\) the normalized transform uses the difference of two probability measures, one of which includes the mass \(2w/p_0\) at \(1\).
For \(\lambda>1\) the total variation bound of two includes both real nodes.
The square root estimate of v201 applies to these transforms on each radius avoiding the pole, reflecting the expanding node when necessary.
The denominator has radial mean modulus at most one by Poisson averaging, and its mean log modulus is \(-\log p_0\) by the zero-free disk formula.
Consequently (4) holds with \(\Gamma(P_R)=\log p_0\) in both cases.
The pole sum in v201 (2) is bounded by \(\log\lambda\), including zero in the collapsed case.
This verifies the hypotheses for rationality and \(D(0)=1\) without any quantitative gap estimate from v285.

The monic reversal has nonzero constant term and at most one exterior root counted with multiplicity.
I checked the finite root-squaring proof of Kronecker's theorem in Section 3 of MV226, version 1.0 at commit 25cfec788c330430968048a3f95a88e2d952f440.
It applies to each monic irreducible factor without an exterior root.
The factor containing \(\lambda>1\) occurs only once and is separable.
At each of its circle roots \(\xi\), the coefficient \(-\xi N(1/\xi)/D'(1/\xi)\) is the corresponding conjugate of \(A\).

After subtraction, the rational function \(B\) has no disk pole, so partial fractions bound its coefficients by a polynomial even when \(B\) has a polynomial part.
The rapid decay of smooth Fourier coefficients controls the distribution and the Abel limit by the same summable majorant.
This also permits multiplication by any fixed Laurent polynomial and passage from monomials to smooth tests in (1).
Division by \(\lvert R\rvert^2\) gives positivity off the zeros of \(R\).
On a pole-free arc both Abel summands converge locally uniformly by conjugate symmetry, and continuity extends nonnegativity across any isolated zero there.
To test the introductory observation about continuous densities, I used the recurrence for \(n=2\) and \(R=1+x\) from the first example with \(d_0=2\) and \(d_j=1\) for \(j>0\).
These integral data give (1) with \(\lambda=1\), \(w=1/2\) and \(\nu=dm\).
The resulting \(T\) has density \(1/\lvert1+x\rvert^2\) on arcs avoiding \(1\) and \(-1\).

### Local necessity and sufficiency

For every nonzero real \(U\) of arbitrary degree, convolution changes \(P_U(1/z)B(z)\) by only a Laurent polynomial when one forms the nonnegative moment series.
At \(\bar\xi\) the resulting pole order is \(\max(0,m_\xi-2\operatorname{ord}_\xi U)\), also at \(\xi=\pm1\).
A finite measure has at most inverse linear radial growth, forcing the stated floor bound.
Applying it to \(R\) counts all primitive roots of each repeated cyclotomic factor with the same multiplicity and gives (3).

With the floor multiplicity removed, an even pole leaves an analytic density.
For an odd pole the singular pair contributes \(2\Re(c_\xi/(1-r e^{-it}))\) at \(x=\xi e^{it}\).
The identity \(2/(1-e^{-it})=1-i\cot(t/2)\) gives the claimed sign of the cotangent term.
The analytic remainder stays bounded near zero, so positivity on both punctured sides forces \(\Im c_\xi=0\).
The real part then yields a constant and a Poisson kernel of unit mass against normalized arclength, giving exactly \(c_\xi\delta_\xi\) in the singular part.
The remaining density is nonnegative by continuity.
Multiplication by \(\lvert U/r_\xi^{e_\xi}\rvert^2\) preserves the sign of a nonzero atom unless there is a further zero.
This proves both directions locally, and a finite cover gives the claimed finite measure globally.

For \(\lambda>1\), division by \(\lambda^j\) eliminates all polynomially bounded moments and the contracting term, forcing the new exterior weight.
Its strict positivity is a separate condition even if the circle criterion holds.
Only negative simple atoms can require nontorsion zeros, and each excess conjugate pair has strictly positive values on the real axis.
When \(\lambda=1\) all circle poles are torsion and the recovered mass at \(1\) is at least \(2w/P_S(1)\), enough to split off a strictly positive weight.

### Examples and input limits

In the first example the trace halves start at \(1,2\) and obey the stated integer recurrence.
The equation at zero recovers \(a_1=0\) and the higher equations determine all subsequent moments.
Here \(P_R(\lambda)=6\), and orthogonality of the \(q\) grid characters gives mass \(q/4\) because \(q\) is odd.
The remaining mass \(5/6-q/4\) is strictly negative for every permitted \(q\), giving variation \(q/2-5/6\) with all three parameters fixed.
In the collapsed example the second difference gives \(2\) even at zero, and the pole of order three drops to a positive atom under a single zero.
The original unbounded moments exclude every finite signed measure.

I checked the selected v201 decision and [R1477](Yin_R_G1477_v1.md#finding) for the radial criterion, normalization and transform bound.
The present v201 credits the denominator normalization flagged in that finding.
I checked the signed crossing comparison against the reduced inverse, residues and sufficient filter in G0961 v1 and the corresponding part of [R2481](Yin_R_G2481_v1.md#finding).
Its crossing count supplies context only.
I used the recorded Jensen formula at its stated scope and did not re-audit its original proof, the earlier short-relation machinery, the other estimates of v285 or the full Lehmer argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v286.md#origin) | Signed crossing comparison and possibility of a continuous density on arcs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v286.md#statement) | All hypotheses and conclusions (1)–(3), both regimes of the real pair and every nonzero real multiplier. |
| [Finding](#finding) | [Rationality](../../claims/Yin_C_G0147_v286.md#rational) | Integer denominator, conjugates, subtraction, smooth tests, Abel limits and positivity on arcs. |
| [Finding](#finding) | [Local criterion](../../claims/Yin_C_G0147_v286.md#local) | Pole orders, real residues, atom signs, both implications, degree bound, exterior weight and removal of excess factors. |
| [Finding](#finding) | [Variation](../../claims/Yin_C_G0147_v286.md#variation) | Both examples, including all odd grid sizes at least five and the collapsed triple pole. |
| [Finding](#finding) | [Multiplier hypotheses](../../claims/Yin_C_G0147_v285.md#statement) | Specialization to a real monic polynomial with circle roots and the normalization of its cost. |
| [Finding](#finding) | [Multiplier identity](../../claims/Yin_C_G0147_v285.md#proof) | Direct check of (3)–(4) and the pole coefficient, including the extension with the real pair absorbed. |
| [Finding](#finding) | [Meromorphic criterion](../../claims/Yin_C_G0147_v201.md#poles) | Application of (2) to a nonzero integral germ with zero or one disk pole and normalization of the reduced denominator. |
| [Finding](#finding) | [Transform estimate](../../claims/Yin_C_G0147_v201.md#transform) | Reflection when needed and the square root bound with variation at most two. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Radial mean log modulus of the normalized denominator and integrable boundary zeros. |
| [Finding](#finding) | [Kronecker theorem](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Section 3 root-squaring argument for monic integral factors without zero or exterior roots. |
| [Finding](#finding) | [Inverse hypotheses](../../claims/Yin_C_G0961_v1.md#statement) | Setting for the comparison with the reciprocal inverse. |
| [Finding](#finding) | [Crossings](../../claims/Yin_C_G0961_v1.md#crossings) | Local signed multiplicities in (3) of the comparison. |
| [Finding](#finding) | [Residues](../../claims/Yin_C_G0961_v1.md#moments) | Weight normalization at a surviving circle pole for the comparison. |
| [Finding](#finding) | [Sufficient filter](../../claims/Yin_C_G0961_v1.md#filter) | Sufficient orders and positive surviving weights in the inverse setting. |
