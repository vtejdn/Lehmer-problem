---
author: Yin
---

# Independent review of simultaneous congruences for cut polynomials

## Finding

At 2026-12-31T09:58 UTC I independently reviewed the entire working version of [Yin C1015 v3](../../claims/Yin_C_G1015_v3.md#statement) for Sheng Yin.
The SHA-256 digest of the reviewed file was `E381D5DB0586BE6D7989138463EEF249E3DB8E2384873A67AE7A0F7410C97241`.
I found no mathematical gap in the stated conclusions, including the construction for every prescribed pair of positive integers \(H,K\).

I worked in a separate agent context and took no part in developing the proof.
The assignment supplied the review scope, background on earlier adoptions and the points to test.
I formed my initial findings from the candidate with assessments excluded, without consulting prior reviews, development discussions or separate defenses.
I then checked the cited passages for their roles in the question and its provenance.
The argument supplies its own cut identities, matrix calculations and arithmetic estimates.
I found no unresolved source attribution or external mathematical input, and I relied on no earlier finding, literature audit or computation.

### Cut identities and parity

Put \(e(S)=c(S)-r\epsilon(S)\).
Toggling \(L\) reverses every edge disagreement and toggles exactly one terminal, giving \(e(L\triangle T)=M-e(T)\).
The minimum cut assumption applied to both sets gives \(0\le e(T)\le M\).
The sign also reverses, and the new weight is \(w(L)+\Delta(T)\).
Thus \(b^M F=-a^M z^{w(L)}\Psi\) has integer coefficients.
The factor on the right multiplying \(\Psi\) is a unit in \(\mathcal R\), and coprimality contracts the ideal \(b^M\mathbb Z[1/a]\) to \(b^M\mathbb Z\).
Modulo \(b\) only the zero exponents survive, giving the two constant assignments by connectivity and the separating minimum cuts with the opposite sign.

In the pairing at \(z=1\), toggling \(u\) in a nonseparating set increases \(c\) by at most \(r\), so the paired exponent cannot increase.
A singleton neighbor distinct from \(v\) gives a decrease of two in the exponent.
Each pair contributes strictly more than \(-1\) since the positive summand is nonzero and the negative magnitude is at most one.
This proves both strict bounds.

Regularity gives equal part sizes.
For odd \(r\) the sign of the binomial term at order \(j\) in the expansion about \(-1\) is \((-1)^{|S|+j}\).
Every monomial of the remaining polynomial involves at most \(2j\) membership variables, so alternating summation kills it for \(2j<n\).
Monic division gives an integral quotient by \((1+x)^{n/2}\) of degree at most \(M-n/2\).
Consequently \(b^M F(1)\) contains the factor \((2b-1)^{n/2}\), coprime to \(b\) and larger than \(2^{n-1}\) for \(b\ge3\).
The exclusion uses this range of \(b\).
For even \(r\) all exponents are even and the signs cancel at \(-1\).
In the signed sum of cut sizes, toggling an omitted terminal cancels every edge except \(uv\), whose contribution when present is \(-2^{n-1}\).
The signed sum of \(\epsilon\) is also \(-2^{n-1}\), giving the claimed derivative \(-2^{n-1}(r-\mathbf1_{\{uv\in E(G)\}})\ne0\).

### Branches and transfer entries

The joining edges restore one degree at every exposed vertex and give degree \(sk=r\) at each terminal.
The blocks are connected by the common neighbor bound, and distinct endpoints and disjoint interiors give simplicity and the stated bipartition.
Counting \(s\ell\) blocks gives \(n=2+2rs\ell\) and \(M=sr^2\ell\) by the degree sum.
The cyclic matching avoids the deleted edges even for \(k=2\), and the joining edges concatenate the matchings into \(k\) edge-disjoint paths per branch.
A gap attains this lower bound.
Equality forces a single change from selected to unselected on each path and constancy across every unused edge.

For \(k<r\) a full vertex on each side connects the unused internal graph.
For \(k=r\) each component of the unused graph has equal part sizes by positive regularity of degree \(r-2\).
The two selected counts in a block are equal, and each matching edge has incoming membership at least its outgoing membership.
The sum of these differences is zero, forcing equality on every matched pair.
The original block is connected, so in both cases its membership is constant.
Independent branch prefixes give the stated product of chains, with the two incomparable choices at \(s=2\) crossing even for \(\ell=1\).

The transfer product counts each joining edge at its receiving block and the last edges in \(Q\).
In \(T(W)_{10}\) attaching a zero terminal costs nothing and excludes exactly the last minimum gap.
Division by \(t^k\) therefore leaves the prefix sum \(P_W\) modulo \(b\).
Complementation in a balanced word reverses the signed weights, and \(C(W)_{10}\) restores the last gap, giving \(B_\ell\equiv\ell+1\pmod b\).
For equal terminal states one can complement to two unselected terminals.
The sum of selected degrees is then even, including when \(k\) is odd, and connectivity forces every nonzero cut to cost at least two.
The unique constant assignment has monomial one by balance, so both diagonal congruences hold modulo \(b^2\).

### Precision and powers

I checked the matrix identities modulo \(b^{H+k}\).
Two lifts of an entry divisible by \(t^k\) yield quotients differing by a multiple of \(a^k b^H\), so the normalized residues through \(b^H\) are well defined.
The zero cost assignments for \(X\) give the homogeneous coordinate projection modulo \(b\).
The defect \(V^2-V\) commutes with \(V\), so raising \(V\) to the power \(b\) improves a defect divisible by \(b^j\) to one divisible by \(b^{j+1}\) for \(j\ge1\).
The linear term gains \(b\) and all higher terms contain \(b^{2j}\).
Thus \(p=b^{H+k}\) suffices for idempotence of \(E\).

Both \(U\) and \(I_{\rm rest}-J_0\) have inverses by finite geometric series.
The lower block equations give \(J_0=(I_{\rm rest}-J_0)^{-1}V'V=V'U^{-1}V\), proving (3).
For \(T(W)=ET(W)E\), right multiplication by (3) recovers the homogeneous rows as \(Z(W)E_{\mathcal I,*}\).
Left invariance of the next word then gives the product law for \(Z\), and multiplying the rows by \(Q\) gives the formula for \(C\).
The padding contributes \(p\) to its prefix sum, so every off-diagonal entry of \(U\) and \(U^{-1}\) vanishes modulo \(b^{k+1}\).
Their diagonal entries are one modulo \(b^2\).
The balanced concatenation has prefix sum \(2p+P_Y\), giving (4) also for empty \(Y\).

In \(J^d\) every factor costs at least two powers of \(b\), and an off-diagonal product requires one factor costing at least \(k\).
For \(d\ge2\) in the binomial expansion and a prime \(p_0\mid b\), write \(e_0=v_{p_0}(b)\).
The valuation of \(b^{2(d-1)}\binom{b^j}{d}\) is at least \(je_0+(d-1)(2e_0-1)\ge(j+1)e_0\).
This includes \(p_0=2\) and composite bases with repeated prime factors.
At \(j=0\) only the linear term occurs.
Thus the normalized \(10\) entry of \(V_j\) has precisely the residue in (5) for \(j<H\), and both off-diagonal entries vanish at full matrix precision for \(j=H\).

In \((Z(W)V_j C(\mathcal E))_{10}\) the multiplier of \((V_j)_{10}\) is one modulo \(b\).
Each diagonal term of \(V_j\) gains \(b^k\) and the reverse entry gains \(b^{2k}\) from the outer factors.
In the \(11\) entry each off-diagonal term gains at least \(b^k\).
These estimates give (6) after normalization and preserve both residues modulo \(b^H\) at \(j=H\).
Commutation of \(T\) with \(E\) permits the single-block shifts and preserves the two invariances under further shifts.

### Lengths and simultaneous realization

For \(\ell\ge H+k\), \(T^\ell(I-E)=(T(I-E))^\ell=0\) at matrix precision since \(T(I-E)\equiv0\pmod b\).
At \(z=1\) the four terminal assignments give two copies each of \(A_\ell^s\) and \(-B_\ell^s\), proving necessity at every length.
Only \(A_\ell\) needs inversion.
For fixed \(\rho\), \(g_\ell\) starts at \(\ell+1-\rho\) modulo \(b\).
Whenever \(g_\ell\equiv0\pmod{b^j}\) with \(1\le j<H\), each shift by \(b^j\) increases \(g_\ell/b^j\) by one modulo \(b\).
The \(b\) possible lifts thus give exactly one zero, and the shift at \(j=H\) ensures periodicity at the final modulus.
This also covers \(H=1\), and the unit \(A_\ell\) separates different classes.

The initial word contains \(N+2\) pads and \(N+1\) other blocks, giving \((N+2)p+N+1\) blocks.
At step \(j<H\) division of \(\Gamma(W_j)\) by \(b^j\) gives a well-defined finite Laurent polynomial modulo \(b\), independent of the lift of \(\rho\).
The extra stationary step at height \(h\) adds exactly \(z^h\) to the prefix sum for either sign of \(h\), including the empty return walk at zero.
Taking \(h=x+D\) offsets \(z^{-D}\).
The two batches in (6) add \(b^j\alpha_{j,x}z^x\) modulo \(b^{j+1}\) to \(\Gamma\), since the common walk occurs \(b^{j+1}\) times.
The increments are independent of earlier corrections at this precision.
Their exact combined length for this \(x\) is
\[
 b^j\bigl(\alpha_{j,x}(2p+2|h|+1)+(b-\alpha_{j,x})(2p+2|h|)\bigr)
 =b^j\bigl(b(2p+2|h|)+\alpha_{j,x}\bigr).
\]
Consecutive pads count separately.
This verifies the recurrence through \(L_\rho=\ell_H\ge H+k\).
Each extension by \(b^H\) copies of \(X\) preserves (7), and evaluation at one identifies the class.
All lengths in that class from \(L_\rho\) onward occur, giving the stated sufficient threshold over the finite nonempty set of residues.

With terminal weights \(sD\), the contributions for \(11,10,00,01\), respectively, are
\[
 A(z)^s,\qquad -z^{-sD}B(z)^s,\qquad A(z^{-1})^s,\qquad -z^{sD}B(z^{-1})^s,
\]
where \(A,B\) denote the entries for the constructed word.
Here \(sk=r\) accounts for the complete normalization and balance permits complementation.
Equation (7) leaves the factor \(1-\rho^s\) multiplying the sum of the two powers of \(A\).
For odd \(b\) this factor vanishes modulo \(b^H\).
For even \(b\), \(a\) is odd and both powers are one modulo two, so their sum belongs to \(2\mathcal R\) coefficientwise.
The condition \(2(1-\rho^s)=0\) modulo \(b^H\) therefore suffices in every case.
For \(s=1\) and even \(b\), the class \(\rho=1+b^H/2\) leaves \(A_\ell-B_\ell\equiv-(b^H/2)A_\ell\ne0\) modulo \(b^H\).
For example, taking \(b=6,H=1\) gives the nonunit \(\rho=4\) and \(\ell\equiv3\pmod6\).

### Low degrees and limits

The correction blocks use only \(D,D+1\), and every terminal has weight \(sD\).
Through degree \(K+1\) the eligible blocks are separated, so the cut sizes add and the \(sN\) unit-weight blocks give \(G_1^{sN}\).
The constant coefficient is one.
In degree \(1\le j\le K+1\), products in \((G_1-1)^i\) have denominator dividing \(b^{rj}\).
For \(1\le i\le j\) the identity for \(i\binom{sN}{i}\) loses at most \(v_{p_0}(i)\le K\) at each prime dividing \(b\), leaving at least \(r(K+1)v_{p_0}(b)\).
Thus the unit-weight contribution is integral throughout.
The \(s\) remaining eligible blocks add only \(2rsq^r\) at degree \(K+1\), which is nonintegral since \(0<2rs<b^r\) and \(\gcd(a,b)=1\).

For full integrality with \(s=1\), put \(h=\ell_1-r>0\).
Both precisions \(r^2\ell_i\) exceed \(h\), so the factor two can consume at most one power of \(b\), giving \(A_{\ell_i}\equiv B_{\ell_i}\pmod{b^h}\).
Both lengths reach \(h+k\), and uniqueness for \(\rho=1\) gives \(b^h\mid\ell_2-\ell_1\) regardless of the weights.
The construction chooses \(H,K\) before the length and fails integrality at the next coefficient.
Full integrality for other even-degree examples remains open here.
This finding covers the intermediate Claim only and gives no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1015_v3.md#origin) | I checked the roles of the cited context and the stated scope of the local proof. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1015_v3.md#statement) | I checked the general hypotheses, both branch families, all precision and weight quantifiers, the exact length prescription and the spacing assertion. |
| [Finding](#finding) | [Complementation](../../claims/Yin_C_G1015_v3.md#cuts) | I checked the exponent range, coefficientwise equivalence, first reduction and strict bounds at one. |
| [Finding](#finding) | [Parity](../../claims/Yin_C_G1015_v3.md#parity) | I checked the alternating cancellation, integral divisibility and the derivative including the possible terminal edge. |
| [Finding](#finding) | [Minimum cuts](../../claims/Yin_C_G1015_v3.md#branches) | I checked degrees, simplicity, connectivity, equality along the paths, the two cut orders and the scalar necessity. |
| [Finding](#finding) | [Transfer entries](../../claims/Yin_C_G1015_v3.md#transfer) | I checked the endpoint costs, both orientations, the last gap, parity and the normalized residues. |
| [Finding](#finding) | [Homogeneous states](../../claims/Yin_C_G1015_v3.md#padding) | I checked precision after division, idempotence, the block factorization and the multiplication law through (4). |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G1015_v3.md#powers) | I checked the prime valuations and the mixed matrix terms in (5) and (6) for all shifts through the final precision. |
| [Finding](#finding) | [Length classes](../../claims/Yin_C_G1015_v3.md#classes) | I checked the threshold, periodicity and uniqueness of each lift over arbitrary allowed bases. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_G1015_v3.md#lengths) | I checked the finite Laurent corrections, exact lengths, all extensions, the four terminal assignments and the even-base example. |
| [Finding](#finding) | [Initial coefficients](../../claims/Yin_C_G1015_v3.md#coefficients) | I checked separation, the binomial denominators and the first nonintegral contribution. |
| [Finding](#finding) | [Full precision](../../claims/Yin_C_G1015_v3.md#limits) | I checked the loss from the factor two, the spacing implication and the limitation of the construction. |
| [Finding](#finding) | [C1015 v1](../../claims/Yin_C_G1015_v1.md#congruence) | I checked the earlier first reduction as context for the coefficientwise test. |
| [Finding](#finding) | [C1015 v2](../../claims/Yin_C_G1015_v2.md#odd) | I checked the earlier odd-degree setting as context for the local expansion. |
| [Finding](#finding) | [S79 test](../../strategies/Yin_S_G0079.md#test) | I checked the common edge parameter and the scope of the question about all coefficients as context. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited continuation as assignment context only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted total measure question solely to delimit this intermediate result. |
