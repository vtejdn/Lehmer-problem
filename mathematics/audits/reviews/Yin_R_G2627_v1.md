---
author: Yin
---

# Limits of the positive transform for shifted type IV identities

<a id="finding"></a>
## Independent review of the three possible limits

At 2026-12-29T09:29 UTC I found the [statement](../../claims/Yin_C_G0968_v3.md#statement) and its full argument valid for every sequence in the second alternative of C968 v2.
I reviewed the unassessed version with SHA-256 `E3974DE5DD63789C2A0CA0D9C641D11125984716359940744B29486E03C7EA34`.
I was a separate reviewing agent for Yin and took no part in developing the proof.
I received the fixed object and scope without development dialogue, author defenses or prior findings.
I checked the statement, argument and necessary mathematical passages and reported my initial findings before consulting assessments, earlier reviews and source evidence.

### Uniform exclusion of congruences

The orientation of the monic witness gives \(P(0)=L(0)=F(0)=1\), with \(Q\) divisible by \(z-1\).
The shifted identity reads \(FV-P(2V-U)=czW\), giving (4) by division by \(F(2V-U)\).
Its linear coefficient makes \(c\) an integer and the shifted alternative gives \(c\to+\infty\).
All inversions in the congruence use constant term one, including over \(\mathbb Z/c\mathbb Z\) for composite \(c\).
Thus (3) implies \(U/V\equiv(2A-B)/A\).

The pair \((2A-B,A)\) has constant terms one and height at most \(B_0+\log 3\).
Taking the bound in (13) at least one, the comparison applies uniformly to varying presentations of arbitrary degrees and gives finite \(j\ge1\).
At \(s=1/j\) the logarithmic term vanishes.
The product of the two maxima dominates the maximum for \(UA,V(2A-B)\), and radial monotonicity follows from subharmonicity of the log maximum.
Jensen bounds the two individual means below by zero, so both means and the pair height on this circle are bounded in terms of \(B_0\).
The height inequality in C917 v5 uses separate reflection products, unchanged by padding either list with zero parameters.
The first nonzero coefficient of the rescaled difference is \(e^{-1}[z^j](UA-V(2A-B))\), also for \(j=1\).
Its boundedness contradicts the nonzero integer multiple of \(c\) before rescaling.
The exclusion holds eventually for each fixed height bound.

### Normalization, compactness and integrality

The complete cleared polynomial in C914 is \((z-1)F\), so its trace quotient is \(M=P/F\).
The branch \(z=y^{-1}(1+z)^2\) identifies the first Laurent coefficient at infinity with \([z]M\).
In the signed partial fractions the multiplier \(4-y\) cancels any pole at four and makes the exterior residue positive.
Adding \(m_0\) cancels the constant.
This construction applies to each genuine witness regardless of the size of its input roots.

For \(-1<z<0\), the lists of roots and the values at zero give \(L/F>0\), hence \(M>1/2\).
Consequently \(\int (s+x)^{-1}\,d\sigma(x)\le(4+s)/2-m_0\) for \(s>0\).
Monotone convergence excludes a mass of \(\sigma\) at zero and allows the missing mass of \(\rho\) there.
Then \(x\,d\rho=d\sigma\), and multiplying \(y/(y-x)\) by \((1-z)/(1+z)\) gives precisely the kernel in (5).

The annulus argument bounds \(H\) on a fixed disk about zero eventually.
Each fixed coefficient of \(Y\) is a polynomial in finitely many coefficients of \(H\) since \(2-H\) has constant one.
In particular \(a=c+2-[z]Y\), so \(a/c\to1\).
From any subsequence one can extract a weak limit of the probabilities \(\rho/a\) on \([0,5]\), supported on \([0,4]\) since \(\lambda\to4\).
For \(x\in[0,4]\) and \(|z|\le r<1\) the kernel denominator has modulus at least \((1-r)^2\) by its two unit-circle factors.
A sufficiently small extension in \(x\) preserves a positive lower bound.
Uniform continuity and a finite net in \(z\) thus give uniform convergence on each such disk, allowing the exceptional initial indices to depend on \(r\).

The symmetric lift gives the stated Fourier formula, including a single preimage at either endpoint, and the disk kernels have strictly positive real part.
In \(J_0-c(1-z)^3 Z/(1+z)\) the remaining terms use only \(Y\) and fixed factors, with a removable singularity since \(Y(0)=1\).
Along every convergent subsequence of \(J_0/a\), coefficient convergence therefore gives \(Z\to D\) coefficientwise.
Each integer coefficient stabilizes separately, and multiplication by \((1-z)^3/(1+z)\) gives \(J\) integral coefficients.
The defining equation of \(J_0\) also gives \(-M/(cz)\to D\) locally uniformly away from zero.

Both \(J/(1+J)\) and \(1/(1+J)\) have modulus at most one by positivity of the real part, and the latter never vanishes.
Cantor's theorem applies to their quotient \(J\).
The coefficients are real integers of modulus at most two.
A rational recurrence on this finite alphabet eventually repeats a block and hence its entire tail.
A polynomial has an eventually zero tail, so in every case some \(q\ge1\) makes \((1-z^q)J\) an integer polynomial of constant one.

### Exclusion of finite support

Fix a purported finite-support limit and its subsequence.
The identity \(T_*=(1-z)^2D\) gives \(R=2+(4-y)(G-1)\) with the displayed sign in the claim.
For each fixed order the coefficients of \(G=Y+cz(D-Z)\) eventually equal those of \(Y\), even after multiplication by the growing \(c\).
Since \(G(0)=1\), substitution of the inverse branch bounds every fixed coefficient of \(R\) at infinity and introduces no positive power of \(y\).

For a fixed annihilating polynomial \(B_*\), the remainder of \(yB_*^2(y)\) modulo \(y-x\) equals \(xB_*^2(x)\).
This kills the whole limiting contribution to the proper fraction and leaves a positive measure even at the endpoints.
The polynomial part and the coefficient of \(y^{-1}\) of \(B_*^2R\) require only finitely many of the bounded coefficients of \(R\).
They control all coefficients of \(p\) and the total mass of \(\eta\), respectively.

On the unit circle the exterior term has bounded weight and denominator \((1-\tau z)(1-z/\tau)\).
Each factor has bounded positive logarithmic mean and nonnegative logarithmic mean, hence bounded negative logarithmic mean uniformly as \(\tau\downarrow1\).
For the compact term, \(S\) is rational with nonnegative real part and \(S(0)=\eta([0,4])\).
Thus \(|1+S|\ge\max(1,|S|)\) almost everywhere on the boundary.
Applying Jensen separately to the reduced numerator and denominator of \(1+S\) gives mean \(\log(1+S(0))\), including possible boundary poles.
The fixed Laurent factors \(1-z^2\), \(B_*(y)\) and \(4-y\) cost only finite logarithmic integrals upon division.
The bounded coefficients of \(p\) control it on \([0,4]\), proving the asserted bound on the mean of \(\log^+|G|\).

With \(D=N/E\) as in the claim, \(A=PE+czFN\) and \(B=FE\) have integer coefficients and constant one.
Here \(m(E)=0\) and \(m(F)=\log\tau\), so \(h_0(A,B)\) stays bounded even in the presence of common zeros.
But \(A/B=M+czD\equiv M\pmod c\), contradicting the uniform exclusion for that fixed bound.
The lift has infinite support as well.

### The three forms and their scope

Averaging \(2w^n\widehat\nu_n\) recovers twice the actual mass at \(w\) by bounded convergence.
Subtracting the atoms on the \(q\)-th roots leaves a positive symmetric measure with only finitely many nonzero Fourier coefficients.
Uniqueness gives the continuous nonnegative density in the claim.
Periodicity extends integrality of twice the atomic coefficients to every integer index.
Thus the atomic mass is a half-integer below one and the cosine coefficients are integers.

For exact positive degree \(k\), rotation averaging gives \(1-m\ge |b_k|\ge1\).
Equality forces \(m=0\) and \(b_k=\pm1\).
At the \(k\) zeros of the average every summand vanishes, and nonnegativity forces zero derivative there.
Multiplication by \(w^k\) preserves the multiplicities at these nonzero points, so the resulting degree \(2k\) polynomial is proportional to the one for the average.
The common constant Fourier coefficient fixes the factor at one, including for \(k=1\).

A constant density with zero atomic mass gives \(J=1\).
At atomic mass \(1/2\) the density is constant, and a nonzero Fourier coefficient of \(2\nu_{\rm a}\) has modulus one.
Equality holds exactly when the corresponding character is constant on the support.
Such indices form a subgroup containing \(q\), so the coefficients off \(k\mathbb Z\) vanish and those at \(lk\) are \(\epsilon^l\).
This gives the geometric series in (1).
The base factor of \(D\) is \((1-z^2)/(1-z)^4\), and the additional factor costs at most two in absolute exponent sum after replacing \(1+z^k\) by \((1-z^{2k})/(1-z^k)\).
Thus seven suffices uniformly, including cancellation when exponents coincide.

### Evidence and limits

I checked the applicable arguments and their selected findings for [the shifted comparison](Yin_R_G2623_v1.md#finding), [the coefficient estimate](Yin_R_G1162_v1.md#finding), [the root lists](Yin_R_G1147_v1.md#finding), [the positive transform](Yin_R_G1217_v1.md#finding) and [the Fourier decomposition](Yin_R_G1213_v1.md#finding).
I also checked the orientation and residue signs against the [pole calculation](Yin_R_G0562_v1896.md#finding), [endpoint review](Yin_R_G0562_v1895.md#finding) and [signed resolvent](Yin_R_G1193_v1.md#finding).
Only the periodic coefficient argument from C914 v14 is needed here.
Its bounded-input assumptions and additional inverse-moment conclusion play no role.

The recorded source inspections support McKee and Smyth's type IV conventions, Deninger's logarithmic normalization, Hayman's centered formula with boundary zeros and Cantor's bounded-characteristic criterion at the scopes below.
I found no unresolved source issue for these uses.
I did not reinspect the original publications or re-audit the full transitive proofs of the established project inputs.
The result gives necessary conditions along convergent subsequences, with no bound assumed in C968 v2 (14).
It leaves existence of shifted examples and realization of the three alternatives open.
This review makes no Claim assessment or Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Three possible forms](../../claims/Yin_C_G0968_v3.md#statement) | All shifted sequences, compact convergence with eventual domains, fixed-degree stabilization, the annular limit and uniform exponent sum. |
| [Finding](#finding) | [Congruence](../../claims/Yin_C_G0968_v3.md#congruence) | Formal units, arbitrary degree, fixed height bound and uniform coefficient estimate after rescaling in (3)–(4). |
| [Finding](#finding) | [Positive measures](../../claims/Yin_C_G0968_v3.md#measure) | Trace normalization, endpoints, (5), compactness, lift, coefficient stabilization, bounded characteristic and periodicity. |
| [Finding](#finding) | [Finite support](../../claims/Yin_C_G0968_v3.md#atoms) | Fixed annihilator, bounded coefficients, positive remainder in (6), both boundary estimates and the contradictory presentation. |
| [Finding](#finding) | [Remaining measures](../../claims/Yin_C_G0968_v3.md#forms) | Atomic extraction, density, integrality, rotation zeros, subgroup and binomial forms. |
| [Finding](#finding) | [Shifted alternative](../../claims/Yin_C_G0968_v2.md#statement) | Monic witness, normalized powers and scalars, integer growth and measure hypotheses. |
| [Finding](#finding) | [Annulus](../../claims/Yin_C_G0968_v2.md#data) | Full measure of the output, escape, local bounds near zero for the shifted quotient and the linear coefficient. |
| [Finding](#finding) | [Polynomial comparison](../../claims/Yin_C_G0968_v2.md#comparison) | Eventual noncoincidence for all presentations under the fixed bound and estimate (13) at the reciprocal of the discrepancy order. |
| [Finding](#finding) | [Holomorphic comparison](../../claims/Yin_C_G0968_v2.md#analytic) | The extra measure bound in (14) is a comparison only. |
| [Finding](#finding) | [First unequal coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | Height inequality (1), rescaled constant-one polynomials and zero padding for unequal degrees. |
| [Finding](#finding) | [Positive transform](../../claims/Yin_C_G0914_v15.md#positive) | Trace coordinate, cleared polynomial, signed residues, multiplier and compact and exterior masses. |
| [Finding](#finding) | [Full roots](../../claims/Yin_C_G0914_v4.md#core-moments) | Off-circle pairs of the inputs and output, their multiplicities and absence of zeros on the open negative radius. |
| [Finding](#finding) | [Periodic decomposition](../../claims/Yin_C_G0914_v14.md#density) | Symmetric lift, atom extraction, positive trigonometric density and integrality at every frequency. |
| [Finding](#finding) | [Signed resolvent](../../claims/Yin_C_G0914_v10.md#index-one) | Localization, finite partial fractions and signs in the genuine case. |
| [Finding](#finding) | [Orientation](../../claims/Yin_C_G0904_v189.md#statement) | Reciprocity signs and exterior ordering of the monic inputs. |
| [Finding](#finding) | [Poles](../../claims/Yin_C_G0904_v189.md#poles) | Residue signs, exterior simplicity and exclusion of a pole at four. |
| [Finding](#finding) | [Witness definition](../literature/MS12b/Yin_U002.md#ms12b-u002) | Type 2 SS conventions in Theorem 7.3 and pole signs in §2.5. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1, total logarithmic measure and probability arclength. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I §1.2, centered formula (1.2), boundary zeros and the quotient application by separate polynomials. |
| [Finding](#finding) | [Bounded characteristic](../literature/Can63/Yin_U001.md#bounded-characteristic) | Printed page 362, quotient of bounded holomorphic functions. |
| [Finding](#finding) | [Rationality](../literature/Can63/Yin_U001.md#cantor-rationality) | Theorem 1 on printed page 365 applied to the full integral Taylor series. |
