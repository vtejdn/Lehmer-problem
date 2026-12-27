---
author: Yin
---

# Two projected intervals and the derivative at a selected root

## Finding

At 2026-12-27T09:31 UTC I completed an isolated independent review for Sheng Yin of all 354 lines of [C933 v164](../../claims/Yin_C_G0933_v164.md#statement).
The working file had 20,086 bytes and SHA-256 `4C862A207AFA68CCD7B121F7BD4BD26FA6A704166A7C0A676162DCDDB1261D94`.
I worked as a Codex reviewer in a fresh context and took no part in developing the candidate.
I received the fixed input, original objective, review questions and startup facts.
I formed my first findings from the candidate and the relevant mathematical bodies of its cited inputs with assessments withheld.
Only then did I check the input decisions, retained source evidence and the earlier review passages identified below.
I used no proposer dialogue or defense.

**Equations (7) and (9) fail for the second list.**
The discrepancy changes the derivative used to prove that (10) has maximal order.
My calculation of the actual residue still gives a unit at every selected factor, which confirms the stated construction.
The proof as submitted needs a substantive correction and independent reinspection of the affected steps.
This finding covers the intermediate Claim only.

### The missing term and its effect on the unit test

Work over the splitting field modulo \(p\) and put \(a=\sigma u_r=t_1-t_0\ne0\).
The initial state in the proof gives coefficient \(t_1=d+a\) at zero in \(Z_1\).
The right side of (7) has constant term \(d\), since \(k_1>0\) and \(w_1(0)=1\).
The eigenvector equation uses the two-sided sums \(u_{j-\ell}\).
The power series in (4) starts at index zero and omits the summand \(\sigma u_{-r}\) at \(j=0\).

More precisely, write \(c_j=\sum_\lambda w_i(\lambda^{-1})\lambda^j\) and \(C(z)=\sum_{j\ge0}c_jz^j\) for either list.
For the first list \(C=R\).
For the second, \(c_j=u_j+\sigma u_{j-r}\), so \(C=w_1R+a\) because \(u_{-r}=u_r\) and \(u_{-r+1},\ldots,u_{-1}\) vanish, with an empty range for \(r=1\).
As \(c_{j+k_i}=c_j\), the first \(k_i\) terms give \((1-z^{k_i})C\) and the last \(s_i\) give \(z^{k_i}t_iw_i\).
Thus subtracting the right side of (7) from the actual \(Z_1\) gives \(a(1-z^{k_1})\).
Multiplication by \(P\) clears the poles of \(R\), and \(T_n\mid 1-z^{k_i}\) since \(n\mid h\).
This verifies (8) in the cyclic quotient and then as an ordinary identity modulo \(p\) by the degree bounds in (6).

In the parameter \(u=z/\xi-1\), expansion of \(zP'/P\) gives \(u^{-1}+1+\xi P''(\xi)/(2P'(\xi))+O(u)\).
The bracket displayed in (7) has constant term \(t_i+k_i=0\) and linear coefficient \(t_i k_i-k_i C_\xi+\binom{k_i}{2}=t_i(C_\xi+(1-t_i)/2)\).
The omitted term has linear coefficient \(-ak_1=at_1\).
Since \(Z_i=P Q_i\) before folding, the linear coefficient of \(Z_i\) is \(\xi P'(\xi)Q_i(\xi)\).
Consequently the left side of (9) minus its displayed right side is \(a t_0t_1\), nonzero for every selected root.
The actual left side is
\[
 -\frac{a t_0t_1}{2}(1+\sigma\xi^r)+a t_0t_1
 =\frac{a t_0t_1}{2}(1-\sigma\xi^r).
\]
It is nonzero because \(p\) is odd, both \(t_i\) are units and \(\xi^{2r}\ne1\) by \(0<2r<n\).
This checks both choices of sign whenever allowed.
The error persists through differentiation even though its contribution to (8) vanishes.

### Projection and the one-list obstruction

Positive measure and irreducibility exclude every torsion root, so \(P(S)\) has nonzero determinant and finite torus kernel.
For ascending coefficients multiplication by \(z\) acts by \(S^{-1}\), and reciprocity makes the two kernels coincide.
The first \(d\) rows of the recurrence extension matrix form the identity, so its transpose maps the integral lattice onto \(\mathbb Z^d\).
The Gram criterion therefore realizes exactly the indicated rational projections.
The complementary space consists of ordinary multiples of \(P\) fitting in the interval, giving \(P\mid Z\) after clearing denominators by monic division.
For \(L=d\) the projection is integral.
For larger lengths the reversed recurrence gives zero coefficients of \(PZ\) from \(d\) through \(L-1\), hence (2).

An integer acting as the primary projector on the common denominator also acts on the integral input.
Removing \(p^v\) from a nonzero multiplier \(W\) modulo \(p^m\) replaces the projection by \(p^v\) times itself and the precision by \(m-v\).
If the other polynomial is nonzero, dividing out its largest common power of \(p\) gives a nonzero product with the remaining \(W\) modulo \(p\).
This proves cancellation in ordinary polynomials, which requires the degree checks below before use in the cyclic equation.
After rotation write \(D=d+w\).
For \(D\le s\le n-D\) both multiplied blocks have length at most \(D\), lie below degree \(n\) and are disjoint, including both endpoints.
Thus \(A=B=0\) and monicity gives \(Z=0\).

For \(s<D\), the degree is at most \(s+D-1<n\), giving \(A=-z^sB\).
If \(L=s\), (2) forces \(Z=0\).
Otherwise \(P(0)=1\) implies \(Z=z^sY\), with \(P\mid Y\) since \(z\) is invertible modulo \(P\).
Now \(PY=T_{L-s}B\) and \(\deg Y<L-s\).
For \(s>n-D\), multiplying by \(z^{n-s}\) gives the ordinary identity \(B=-z^{n-s}A\) by the same degree test.
Here \(PZ=-T_{L+n-s}A\) and padding with zeros preserves ordinary divisibility.
Both new lengths are positive multiples of \(n\) and at least \(d\).
The v161 remainder criterion gives closed projected classes, whose folds agree with the old fold up to the removed shift.
The v162 bound kills each by \(n\Delta^2\) regardless of the number of periods, including multiples of \(p\).
Thus the reduced primary fold vanishes for \(p\nmid n\Delta\), which suffices for the original combination even at \(p=2\).

### Factors, lengths and precision

The monic factor corrections modulo \(p\) are independent since reduction at one factor leaves just its correction times an invertible complementary product.
The unique lifts preserve \(z-1\) and are comaximal since \(1+pV\) is invertible at finite precision.
Evaluation at one is exactly the coordinate sum.
In each other free factor ring every element nonzero modulo \(p\) is invertible.
This gives (3) including \(j_D=0,m\), with kernel exponent \(p^{j_D}\).
The precision \(m=2e\) sees the entire primary subgroup, so \(\max j_D=e\).
A selected root has order \(n\) by primality and the exclusion of one, giving \(n\mid h\).

Reciprocity gives \(P(z)=\prod_\lambda(1-\lambda z)\) modulo \(p\) and hence (4).
If the first \(d-1\) positive sums vanished, both \(j\) and \(d-j\) would annihilate the coefficient of degree \(j\) for \(0<j<d\).
Since \(p\nmid d\), only \(1+z^d\) could remain, contradicting the selected order.
At least one sign gives \(t_1\ne0\) since the two choices sum to \(2d\).
Neither \(w_i\) vanishes at a selected root.

The Vandermonde change of basis is invertible by separability.
One block contributes \(hJ\) and the additional rows contribute \(U^{\mathsf T}U\).
The two corners of \(UJU^{\mathsf T}\) give eigenvalues \(d\pm u_r\), distinct from each other and from \(d\), also when \(r=1\) and there are no middle rows.
The scalar first case gives \(d\).
The block determinant identity preserves each chosen nonzero simple eigenvalue, and \(JU^{\mathsf T}v\) maps to \(t_i v\) under \(U\).
This gives rank \(d-1\) and a simple root in \(b\) since \(p\nmid h\).

In the v163 block induction the first-order corrections sum to zero modulo \(p^{j+2}\) because \(p\mid\sum_{l=0}^{p-1}l\).
For the additional blocks only conjugation modulo \(p\) remains, and \(T^{s_i}\) permutes the terms of a full period by translation.
Since \(2j\ge j+1\) for \(j\ge1\), only the linear determinant term contributes to the next digit.
The first digit is nonzero and the remaining digits are unique, giving \(1\le b_i<p^m\).
The rank gives an adjugate column nonzero modulo \(p\), and the required initial coordinates are linear combinations of power sums in the prime field.
Both vectors span the same kernel line, so a scalar unit gives the required reduction.
Its image under the Gram matrix vanishes modulo \(p^m\), and a unit coordinate gives exact denominator \(p^m\).
Folding (2) gives (6) at full precision because \(L_i=s_i+b_i h\).

### Division, translation and order

For a selected \(D\) with \(j=j_D\), reduction from \(m\) to \(2j\) preserves the exact valuation \(j\) of \(P\) there.
Equation (6) makes \(F_i\) zero in that component at precision \(2j\), so monic division gives exact ordinary quotients \(M_i\) at this precision.
In the cyclic ring, \(PY_D=M_0F_1-M_1F_0=0\) and \(DY_D=F_0 Z_1-F_1 Z_0=0\).
The latter equation removes every other component, including the sum at one.
Differentiating the ordinary equality \(F_i=D M_i\) modulo \(p\) and using (8) gives \(D'(\xi)M_i(\xi)=t_iw_i(\xi)P'(\xi)\).
Both derivatives are nonzero by \(p\nmid n\Delta\).
Thus the residue of \(M_0 Q_1-M_1 Q_0\) equals the actual left side of (9) divided by \(\xi D'(\xi)\).
Since \(Y_D=P(M_0Q_1-M_1Q_0)\), the test above shows that \(Y_D\) is \(p^j\) times a unit in the chosen component.
Taking \(j=e\) gives order \(p^e\) without choosing a target or its preimage.
A constant point here is killed by \(n\) and a power of \(p\ne n\), so this output is nonconstant.

Lifting the multipliers arbitrarily and multiplying by \(p^{m-2j}\) kills the lift ambiguity modulo \(p^m\).
The chosen component now has valuation \(m-j\), and every other component stays zero.
Multiplication by representatives of degree below \(\deg D\) generates the entire ideal in (3).
The multiplier from \(F_1\) acts with the minus sign on \(Z_0\) and has degree at most \(d+r-1\) after this multiplication.
The multiplier from \(F_0\) acts on \(Z_1\) and has degree at most \(d-1\).
Adding over factors preserves these bounds and reduction modulo \(p^m\) gives the claimed coefficient representatives.
The same two lists thus use at most \(d+r\) and \(d\) translates for every target.
For \(n>6d\) their common width \(d+r-1\) satisfies \(2(d+d+r-1)<n\), proving necessity in (1).

For any common precision \(l\), a reachable periodic numerator is a multiple of \(P\) annihilated by \(P\), so its square vanishes modulo \(T_n,p^l\).
The v163 Fourier argument gives \(p^l\mid n^2 c^2\) for each coefficient \(c\).
Thus \(p\nmid n\) bounds the order by \(p^{\lfloor l/2\rfloor}\), forcing \(l\ge2e\) for order \(p^e\).
None of the projection, block or lower precision arguments used here requires the extra resultant exclusion of v163.

### Prime periods and the energy limit

For shrinking strict records the degrees tend to infinity by coefficient finiteness.
Strict decrease excludes removable factors, and the leading and constant coefficients have modulus one eventually.
Smyth's strict threshold gives reciprocity for the monic irreducible minimizers since their multiplicative measures tend to one.
Voutier's bound gives \(\mu>2/\log^3(3d)\) for these nontorsion roots, using total logarithmic measure.
Thus \(n\mu\to\infty\) uniformly for \(d^3<n\le Qd^3\), and the two terms in v154's \(\eta_{d^3}\) are bounded together by
\[
 O_Q\!\left((\log\log(3d))^2
       \left(\frac{\log^5(3d)}{d^2}+\frac{\log(3d)}{\sqrt d}\right)\right)=o(1).
\]
The bound \(\log\Delta\le d\log d+(2d-2)\mu\) gives \(O(d)\) distinct primes dividing \(2d\Delta\) by the factorial bound.
Their root orders exclude at most \(O(d^2)\) periods, and the prime divisors of \(P(1)\) exclude \(O(d)\) more.
This is negligible among \(\gg_Q d^3/\log(2d)\) primes for sufficiently large fixed \(Q\).
At order \(p\), a nonzero zero-sum numerator must survive at some nonidentity root when \(p\ne n\).
For \(p=n\), the exclusion of divisors of \(P(1)\) makes \(P\) invertible modulo \((z-1)^n\).
This verifies the simultaneous primary exclusion.

On intersecting with the retained set of v154, the image of \(S-1\) on \(K_n\) lies in \(H_n\) and has the order of the cyclotomic module by the quotient by constants.
Its index in \(K_n\) is \(|P(1)|\) with logarithm at most \(d\log 2+\mu=o(n\mu)\).
The bounds in v154 therefore give \(\log |H_n|\sim n\mu\), so a nontrivial primary subgroup exists eventually.

At precision \(2j\) componentwise divisibility of \(Y_D\) by \(p^j\) implies coefficientwise divisibility by the product decomposition and the power basis.
Centering after division gives exactly \(E=p^{-2j}\sum_i a_i^2\).
For degree one the relation \(zY_D=\eta Y_D\) gives successive coefficients in ratio \(\eta^{-1}\), a unit, so all \(n\) divided coefficients are units since at least one is.
For any fixed \(\epsilon>0\), eventually \(d^3>d\log^{22+\epsilon}(3d)\).
Hence v151 gives \(\mu E\to\infty\) for any such sequence of nonzero constructed points.
The comparison requires nonconstancy, which follows here from the sum and primary order.
The translate counts supply no upper bound of order \(1/\mu\).

### Evidence and limits

I checked the cited local source inspections for the conventions and hypotheses used here.
I used the established v151 prime theorem at its reviewed scope.
The first 22,856 bytes of v151 match the digest in R2250 and R2251.
The first 16,388 bytes of v161, 31,091 bytes of v154 and 16,501 bytes of v163 match the respective digests in R2284, R2256 and R2287.
I checked the current v162 argument directly and compared the uniform fold estimate with R2285 at that interface only.
I did not re-audit the original source proofs or the entire transitive chain of the energy theorem.
A revision using the derivative calculation in this finding needs a separate independent reviewer.
I make no Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G0933_v164.md#origin) | I checked the distinction between choosing a factor and prescribing a target. |
| [Finding](#finding) | [Two lists](../../claims/Yin_C_G0933_v164.md#statement) | I checked the quantifiers, allowed primes, denominators, lengths and both ranges in (1). |
| [Finding](#finding) | [One list](../../claims/Yin_C_G0933_v164.md#one) | I checked primary reduction, ordinary cancellation, all support cases and both changes of length. |
| [Finding](#finding) | [Factors](../../claims/Yin_C_G0933_v164.md#factors) | I checked the unique lifts, the sum coordinate and all kernel exponents in (3). |
| [Finding](#finding) | [Lengths](../../claims/Yin_C_G0933_v164.md#lengths) | I checked (4), the first nonzero sum, both sign choices and the two simple determinant zeros. |
| [Finding](#finding) | [Lifting](../../claims/Yin_C_G0933_v164.md#lifting) | I checked the digits, adjugate normalization, exact denominators and cyclic reductions in (6). |
| [Finding](#finding) | [Residual derivative](../../claims/Yin_C_G0933_v164.md#derivative) | I found the missing constant in (7), verified (8) and computed the nonzero discrepancy in (9). |
| [Finding](#finding) | [Division and generation](../../claims/Yin_C_G0933_v164.md#construction) | I checked (10) at each precision, the actual unit test, support, order and uniform generation. |
| [Finding](#finding) | [Periods and energy](../../claims/Yin_C_G0933_v164.md#scope) | I checked the relative density, subgroup size, nonconstancy, centered coefficients and limit. |
| [Finding](#finding) | [v163 hypotheses](../../claims/Yin_C_G0933_v163.md#statement) | I distinguished its extra resultant restriction from the hypotheses used here. |
| [Finding](#finding) | [v163 projections](../../claims/Yin_C_G0933_v163.md#lists) | I checked the Gram test and ordinary divisibility for open intervals. |
| [Finding](#finding) | [v163 period block](../../claims/Yin_C_G0933_v163.md#gram) | I checked the transpose pairing and the full block sum modulo the prime. |
| [Finding](#finding) | [v163 block congruence](../../claims/Yin_C_G0933_v163.md#lifting) | I checked the odd prime induction and its application with both offsets. |
| [Finding](#finding) | [v163 precision](../../claims/Yin_C_G0933_v163.md#reach) | I checked the necessary denominator bound for arbitrary sums and the earlier preimage requirement. |
| [Finding](#finding) | [v163 exclusions](../../claims/Yin_C_G0933_v163.md#periods) | I checked the order test at every prime and the size comparison for the zero sum subgroup. |
| [Finding](#finding) | [v161 closure](../../claims/Yin_C_G0933_v161.md#statement) | I checked the criterion on both positive multiples of the shorter period. |
| [Finding](#finding) | [v161 interval lift](../../claims/Yin_C_G0933_v161.md#remainder) | I checked monic division and projection of the integral remainder. |
| [Finding](#finding) | [v161 square](../../claims/Yin_C_G0933_v161.md#order) | I checked the integrality argument and the factor of the period in Fourier inversion. |
| [Finding](#finding) | [v162 fold bound](../../claims/Yin_C_G0933_v162.md#statement) | I matched both closed classes to the uniform annihilator. |
| [Finding](#finding) | [v162 differentiated identity](../../claims/Yin_C_G0933_v162.md#square) | I checked the extra boundary factor and the order bound before folding. |
| [Finding](#finding) | [v162 primary bound](../../claims/Yin_C_G0933_v162.md#local) | I checked the binomial valuation gain for unrestricted winding numbers. |
| [Finding](#finding) | [v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked the degree, irreducibility, endpoint and reciprocity conditions. |
| [Finding](#finding) | [v154 varying polynomials](../../claims/Yin_C_G0933_v154.md#range) | I checked (21) with the cubic lower endpoint and fixed large ratio. |
| [Finding](#finding) | [v154 constants](../../claims/Yin_C_G0933_v154.md#fourier) | I checked the quotient and the order of the image of the difference. |
| [Finding](#finding) | [v113 group size](../../claims/Yin_C_G0933_v113.md#order) | I checked the determinant product and loss after removing at most one period per root. |
| [Finding](#finding) | [C219 v9 primes](../../claims/Yin_C_G0219_v9.md#selection) | I checked the prime count for a fixed sufficiently large ratio. |
| [Finding](#finding) | [v151 energy](../../claims/Yin_C_G0933_v151.md#statement) | I matched the squared distance, nonconstant minimum and prime range of (1). |
| [Finding](#finding) | [v151 prime action](../../claims/Yin_C_G0933_v151.md#prime) | I checked the prime action and final grid bound at the cited theorem interface. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and the total root product in the preprint convention. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I matched the strict threshold on printed page 169 for the eventual record roots. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope and endpoint qualification of the retained inspection. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 with the full minimal polynomial degree and total measure. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the monic discriminant convention and bound (33) for the exceptional count. |
| [Finding](#finding) | [Mat96 U001](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I matched Lemma 4 with all multiplicities one in the v162 order bound. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the degree at prime order used in the Fourier quotient and prime action. |
| [Finding](#finding) | [R2284](Yin_R_G2284_v1.md#finding) | I compared the interval criterion and square argument for v161. |
| [Finding](#finding) | [R2285](Yin_R_G2285_v1.md#finding) | I compared the uniform winding estimate for v162. |
| [Finding](#finding) | [R2287](Yin_R_G2287_v1.md#finding) | I compared the block induction, precision obstruction and period exclusions for v163. |
| [Finding](#finding) | [R2256](Yin_R_G2256_v1.md#finding) | I compared the varying polynomial estimate for v154. |
| [Finding](#finding) | [R2250](Yin_R_G2250_v1.md#finding) | I checked the scope and prime conclusion for v151. |
| [Finding](#finding) | [R2251](Yin_R_G2251_v1.md#finding) | I compared the nonconstant grid estimate and constant exception for v151. |
