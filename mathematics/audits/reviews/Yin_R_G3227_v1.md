---
author: Yin
---

# Independent review of the differential and the index of a generated order

## Finding

At 2027-01-01T08:18 UTC I found no mathematical gap in the full statement and proof of [C1022 v12](../../claims/Yin_C_G1022_v12.md#statement), including the local estimates for every differential order, both divisibilities in (1), the small-measure bound (2) and the examples.
The SHA-256 of the entire working file I reviewed is `5BA771D7DA5F636FE7ACF22B0C07CAC3462FCE72474073C1DA7B8E72BEC9CB6D`.
Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context and took no part in developing the proof.
I received the fixed candidate, the requested checks and the scope of the underlying problem.
I formed my initial findings from the candidate and the relevant mathematical texts of its inputs before consulting the selected input decisions, earlier findings and source inspection limits.
I received no proof development discussion or author defense.
This finding covers the intermediate Claim alone.

### Integral bases, differentials and the local index

The completion and trace calculations in C1022 v8 use only a number field and its places.
Factoring the powers of \(p\) and taking inverse limits of the Chinese remainder decompositions gives the product of the local integer rings because the exponents \(je_w\) are cofinal at each place.
The degree sum counts all places with weights \(e_w f_w\).
In a completion \(M\), the lift of a simple residue generator has degree \(f\) by the matching residue and polynomial bounds.
Its powers form a basis of \(R\) over \(\mathbb Z_p\) by successive lifting, and separability modulo \(p\) makes the trace pairing unimodular.
The \(e\) powers of \(\pi\) through degree \(e-1\) have distinct orders modulo \(e\) over \(M_0\).
The term of least order determines integrality of a linear combination coefficient by coefficient, giving the asserted basis of \(\mathcal O_M\).
The conjugates of \(\pi\) all have order one, so the nonleading coefficients of \(g\) lie in \(pR\) and its constant coefficient has \(p\)-valuation one.

Interpolation at the roots of \(g\) gives the coefficient of degree \(e-1\) as the relative trace after dividing by \(g'(\pi)\) for representatives of degree below \(e\).
Monic reduction handles higher powers, giving a triangular pairing with diagonal one against the reversed basis scaled by \(1/g'(\pi)\).
Testing absolute traces on all \(R\)-multiples gives the same dual since \(R\) is self-dual.
Thus \(\delta=\operatorname{ord}_w g'(\pi)\), and each step of the dual quotient contributes \(f\) to \(v_p(D_K)\).
In \(g'(\pi)\) the leading term has order \(e-1+e v_p(e)\), the other nonzero terms have order at least \(e\), and their distinct residues modulo \(e\) exclude cancellation.
This gives both bounds for \(\delta\).

The differential of the lifted residue generator vanishes because its defining polynomial has unit derivative there.
The relation \(g'(\pi)d\pi=0\) is sufficient since differentiation of representatives modulo \(g'(\pi)\) defines a derivation sending \(\pi\) to the class of one.
Consequently \(dx=q'(\pi)d\pi\) has annihilator exponent \(a=\max(0,\delta-\operatorname{ord}_w q'(\pi))\).
This gives \(r=\min(\delta,\operatorname{ord}_w q'(\pi))\), including \(r=\delta\) when \(dx=0\) and \(r=0\) for a unit derivative.
For \(e=1\) the representative is constant and \(\delta=a=r=i_w=0\).

The finite extension \(\mathbb Q_p(x)\) of \(\mathbb Q_p\) is closed in \(M\) and contains the dense image of \(K\).
Hence \(M_0(x)=M\), so the \(e\) images of \(x\) over \(M_0\) are distinct.
The monic minimal polynomial of \(x\) over \(M_0\) has coefficients in \(R\) since the conjugates are integral and \(R\) is integrally closed.
Division by this polynomial gives the power basis of \(R[x]\).
Diagonalizing the change of basis over \(R\) gives index \(p^{f i_w}\) because \(p\) generates the maximal ideal and the residue field has size \(p^f\).
The change of global basis over \(\mathbb Z_p\) gives index \(p^{v_p(I)}\) for the lattice spanned by the global powers.
Its containment in \(\prod_{w\mid p}R_w[x]\) proves (3) at every prime, allowing for relations between projections.

The root product gives \(\sum_j U_j=\delta\), and integrality of the divided differences gives \(W_j\ge0\).
The ratio of evaluation determinants is the basis change determinant, of order \(e i_w\) in the extended valuation.
It counts each unordered pair once.
Transitivity over \(M_0\) and uniqueness of the extended valuation give equal row sums, so \(e\sum_j W_j=2e i_w\).
This accounts for both normalization factors in (4) even for fractional pair orders.

### Odd residue characteristic

For \(e=2\) one has \(\delta=1\) and \(W_2=\operatorname{ord}_w c_1\) with \(c_1\ne0\).
Since \(c_1\in R\), its order is zero or at least two, giving \(2i_w\ge2r\) in both cases.
For \(e\ge3\), a term \(U_j>\delta/2\) would exceed one and every other term of its row.
Then \(\pi_1/\pi_j\) and every quotient \((\pi_1-\pi_k)/(\pi_j-\pi_k)\) for \(k\ne1,j\) reduce to one.
The reversed pair contributes a minus sign to \(g'(\pi_1)/g'(\pi_j)\).
The unique least derivative monomial is the same at both roots, even when \(p\mid e\), and gives residue one for this ratio.
Odd characteristic excludes equality of these residues, proving \(2U_j\le\delta\).

In powers of \(X-Y\), the coefficients through degree two of \(2(q(X)-q(Y))\) agree with those of \((X-Y)(q'(X)+q'(Y))\) by the binomial formula.
Their difference divided by \(X-Y\) is therefore a multiple of \((X-Y)^2\) over \(R\), of order at least \(2U_j\) at the pair.
Both derivatives have order at least \(r\) by conjugacy, so invertibility of two gives \(W_j\ge\min(r,2U_j)\).
Since \(r\) and \(2U_j\) both belong to \([0,\delta]\), their minimum is at least \(2rU_j/\delta\).
Summing gives \(2i_w\ge2r\).

### All orders at two

The integral Taylor expansion after division by the root difference gives \(W_j\ge\min(r,U_j)\).
For nonnegative summands the sum of the truncated values dominates the truncated sum, here \(r\).
Thus \(i_w\ge\lceil r/2\rceil\), which implies \(i_w\ge r-\lfloor e/2\rfloor\) whenever \(\lfloor r/2\rfloor\le\lfloor e/2\rfloor\).
This covers \(r=e+1\) for even \(e\), every odd \(e\) since \(\delta=e-1\), and \(e=2\) since \(\delta\le3\).

For even \(e\ge4\) and \(r\ge e+2\), the nonconstant terms form a nonempty set because \(x\) generates \(M\) over \(M_0\).
Their derivative orders \(B_k+e v_2(k)\) are distinct modulo \(e\), so each is at least \(r\).
Every summand of the divided difference of \(c_kT^k\) has order \(B_k\), giving the minimum bound in (6).
Odd indices have \(B_k\ge r\), while \(B_2\ge2\) forces \(B_2\ge e+1\) by congruence whenever present.
All larger even indices give \(B_k\ge3\).
Hence \(2i_w\ge3(e-1)\ge2r-e\) through \(r=2e-2\).
For \(e=4\) the only possible positive even index is two, giving a minimum of at least five through \(r=9\).
For \(10\le r\le11\) any such \(B_2\) is at least six and congruent to one modulo four, hence at least nine.
The row bounds \(15\) and \(27\) dominate the respective maxima \(14\) and \(18\) of \(2r-4\), and \(\delta\le11\).

For even \(e\ge6\) and \(2e-1\le r\le2e+3\), the even divided difference contains \(\pi_1+\pi_j=2\pi_1-(\pi_1-\pi_j)\), of order at least \(\min(e+1,U_j)\).
The other factor has order at least \(k-2\), giving the bound \(B_k+\min(e,U_j-1)\) after multiplication by \(c_k\).
The odd terms already have order at least \(e+3\).
The sum of \(U_j-1\) is \(\delta-e+1\ge e\), so truncating each at \(e\) still gives a sum at least \(e\).
Thus \(2i_w\ge4e-3\), which rounds to \(4e-2\) because \(i_w\) is integral.
For \(e\ge8\) we have \(4e-2\ge3e+6\ge2r-e\), with equality throughout at \(e=8,\ r=19\).
For \(e=6\) the different bound forces \(r=11\), so the target is only \(16\).

In the remaining range \(r\ge2e+4\), the different bound and the completed case \(e=4\) force \(4\mid e\) and \(e\ge8\).
For \(b=v_2(k)=0\) the right side of (8) is negative, and for \(b=1\) one has \(B_k\ge e+4\).
For \(b=2\), \(B_4\ge4\) forces \(B_4\ge e+3\), and the other possible indices are at least twelve.
Both give \((e-3)B_k\ge3e\) since \(B_k\ge11\) and \(e\ge8\).
For \(b\ge3\), \(e>k\ge8\) forces \(e\ge12\), so \((1-3/e)B_k\ge3(2^b-1)/4\).
This exceeds \(2b-1\) at \(b=3\) and increases by at least six per step.
Adding \(2B_k\) in (8) yields \((e-1)B_k\ge2(B_k+eb)-e\ge2r-e\).
Taking the minimum before summing over the other roots completes the last range.

### Global bounds and controls

The inequality \(0\le a_w\le\delta_w\) gives \(A\mid D_K\) and finite support.
Summing the local bounds with weights \(f_w\) leaves a loss of at most \(E\) at two and zero elsewhere.
The local degree sum gives \(2E\le d\).
Squaring \(D_K\mid2^EAI\) and multiplying by \(D_K\) gives the second divisibility since the trace determinant scales by \(I^2\) and the power basis has absolute discriminant \(\Delta(P)\).
In degree one the quantities \(D_K,\Delta(P),I\) equal one, with \(A=1\) and \(E=0\).

For \(x=2i\), integrality of both doubled coordinates follows from the two traces, and the norm forces both doubled coordinates to be even because their squares sum to zero modulo four.
Hence \(1,i\) give the full integral basis and \(I=2\).
At \(\pi=1+i\), the Eisenstein derivative \(2i\) and the representative derivative \(2\) both have order two, giving \(a=0\).
Thus \(D_K=4,\ E=1,\ A=1\) and \(P=X^2+4\) gives \(4^E\Delta(P)=64=D_K^3\).
For \(\sqrt5\), the Eisenstein polynomial at five accounts for the full quadratic degree and gives a local integral basis, so \(v_5(I)=0\).
The representative derivative is one and the different has order one, giving \(a=1\) and the required factor five in \(A\).

For the ring in C1022 v8, substitution of the integral critical points gives derivative zero in the larger completion by the chain rule.
In the notation of its descent argument, \(s<se\) forces the first unit coefficient of \(J\) to occur in degree \(s\) by distinct term orders.
Reducing \(a(J)=gW\) modulo \(p\) then makes \(W(\rho)\) a unit.
The identity \(a'(\pi)J'(\rho)=g'(\rho)W(\rho)\ne0\) permits cancellation in \(g'(\rho)\mid q'(\pi)J'(\rho)\) even in wild ramification.
Thus \(q'(\pi)/a'(\pi)\) is integral in the larger field and belongs to the smaller integer ring by restriction of valuation.
The constant representative covers \(e=1\).
Thus every such element has \(A=1\) in its own field, giving \(4^E\) in place of \(4^{d-1}\).
Whenever \(I=1\), the local bounds force \(r_w=0\) everywhere, so \(A=D_K\), confirming the stated odd-part limitation.

### Small positive measure and input evidence

The local valuation in JT26b, arXiv v1, page 7, multiplies \(\operatorname{ord}_w\) by \((\log p)/e_w\).
An algebraic integer uses the coordinate \(x\) at every finite place.
The weight \(e_w f_w/d\) in section 3.2 on page 8 therefore gives \(f_w a_w\log p/d\), summing to \(J(x)\).
The value at zero is the stated extension and agrees with the vanishing differential of zero.
The local presentation above verifies the annihilator formula directly.
No extension invariance or spectral estimate is needed.

Under the convention recorded for Smy08, arXiv v2, the primitive minimal polynomial of an algebraic unit is monic integral and irreducible with constant term of modulus one.
The total logarithmic measure \(\mu=m(P)\) includes the log of the absolute leading coefficient, which contributes zero here.
The absolute logarithmic height is \(\mu/d\).
C933 v233 (1) applies to \(0<\mu\le\mu_0\) with absolute constants and allows all power degrees.
Its induction fixes the weight threshold before the saving constant and the smallness threshold, and the final powering step uses the original parameter \(1/\mu\).
Consequently
\[
 3\log\operatorname{rd}(K)-2J(x)
 \le \frac{\log\Delta(P)}d+\frac{2E}d\log2
 \le \log(2d)-c\mu^{-1/3}\log(1/\mu).
\]
The term \(\log d\) remains, and (2) alone gives no uniform positive lower bound for \(\mu\).

I checked the selected decisions of C1022 v8 and C933 v233 against the cited passages and the bindings of R3218, R3219 and R2817.
The two mathematical texts ending with one newline before their assessment histories match the respective candidate hashes in those findings.
I verified the local arguments directly and used the reviewed bound of C933 v233 at (1), relying on R2817 for the earlier power and remainder estimates within its recorded scope.
The cited source units supply adequate evidence for the conventions and local formula used here.
I did not re-audit the original papers or the earlier chain of discriminant estimates.
This review makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1022 v12 origin](../../claims/Yin_C_G1022_v12.md#origin) | I checked the comparison with the zero differential case. |
| [Finding](#finding) | [C1022 v12 statement](../../claims/Yin_C_G1022_v12.md#statement) | I checked the hypotheses for every algebraic integer, the local contributions, both divisibilities and the separate unit bound. |
| [Finding](#finding) | [Local index](../../claims/Yin_C_G1022_v12.md#index) | I checked the two power bases, annihilator, lattice containment, valuation factors and pair count in (3) and (4). |
| [Finding](#finding) | [Odd primes](../../claims/Yin_C_G1022_v12.md#odd) | I checked the quadratic case, the two derivative residues and the cubic cancellation for every odd prime. |
| [Finding](#finding) | [Prime two](../../claims/Yin_C_G1022_v12.md#two) | I checked (5) and (6), the ceiling, the coefficient congruences and all small ramification indices. |
| [Finding](#finding) | [Higher orders](../../claims/Yin_C_G1022_v12.md#wild) | I checked the truncated sum, parity at the upper endpoint and every exponent case in (7) and (8). |
| [Finding](#finding) | [Global estimates](../../claims/Yin_C_G1022_v12.md#global) | I checked the weighted sums, squared index, power of two and absolute constants in (2). |
| [Finding](#finding) | [Controls](../../claims/Yin_C_G1022_v12.md#controls) | I checked both quadratic examples, the ring of values, the integral basis case and the remaining degree dependence. |
| [Finding](#finding) | [C1022 v8 statement](../../claims/Yin_C_G1022_v8.md#statement) | I checked the precise ring and the earlier cubic estimate for elements in their own fields. |
| [Finding](#finding) | [C1022 v8 local basis](../../claims/Yin_C_G1022_v8.md#local) | I checked (7) and (8) for arbitrary completions, including the trace dual, different bounds and degree sum. |
| [Finding](#finding) | [C1022 v8 index](../../claims/Yin_C_G1022_v8.md#dyadic) | I checked the lattice comparison at (14) for any prime and the trace determinant identity before (15). |
| [Finding](#finding) | [C1022 v8 descent](../../claims/Yin_C_G1022_v8.md#descent) | I checked the unit quotient and cancellation yielding (9) in the smaller field. |
| [Finding](#finding) | [JT26b local formula](../literature/JT26b/Yin_U001.md#jt26b-u001) | I checked the local differential presentation, annihilator and change of valuation on page 7. |
| [Finding](#finding) | [JT26b global sum](../literature/JT26b/Yin_U001.md#global) | I checked the integral coordinate and local degree weights on page 8 for nonzero elements. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial, leading term and total logarithmic measure. |
| [Finding](#finding) | [C933 v233 statement](../../claims/Yin_C_G0933_v233.md#statement) | I checked (1) for every monic irreducible unit polynomial of sufficiently small positive total measure. |
| [Finding](#finding) | [C933 v233 induction](../../claims/Yin_C_G0933_v233.md#induction) | I checked uniformity of the constants and coverage of the power degrees used in (1). |
| [Finding](#finding) | [R3218](Yin_R_G3218_v1.md#finding) | I checked the recorded coverage of the local basis, descent and index in C1022 v8. |
| [Finding](#finding) | [R3219](Yin_R_G3219_v1.md#finding) | I checked the independent coverage of the same local passages and their input version. |
| [Finding](#finding) | [R2817](Yin_R_G2817_v1.md#finding) | I checked the reviewed scope of the uniform estimate and its supporting power and remainder arguments. |
