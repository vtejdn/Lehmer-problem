---
author: Yin
---

# Independent review of the exceptional cut weight in C1015 v2

## Finding

I found no mathematical gap in (1) through (8) or the stated consequences for the exceptional edge construction.
Estimate (2) retains the hypothesis that every nonterminal has odd degree.
The sign condition at one enters the lower bound (1) and its consequences.
The divisibility (3) and the implication (8) hold without that condition.

At 2026-12-31T09:47 UTC I reviewed the entire working version of [C1015 v2](../../claims/Yin_C_G1015_v2.md#statement) for Sheng Yin as a separate Codex agent with no role in developing the proof.
The SHA-256 of the file was `8F4503F9AAC088F0E3F197CCDA49529A9E0FE9F8701D12E82421ED5532B7188C`.
The assignment included project context and adoption information for other claims.
I formed my initial findings from the candidate and the mathematical content of the cited Hun74 passage with assessment histories withheld.
I then checked the input locators and the recorded source evidence.
I used no prior review of this candidate, proposer discussion or author defense.
This finding covers the intermediate claim only.

### The terminal coefficient and its denominators

Every separating set contains exactly one terminal, and each additional vertex strictly increases its weight.
At the smaller terminal weight the coefficient of \(B\) is therefore positive, so comparison with the corresponding coefficients of \(A\) and integral \(F\) forces \(\lambda\in\mathbb Q\).
Both \(a\) and \(b\) are coprime to \(T\), so all coefficients of \(A\) lie in \(\mathcal R\) and powers of \(q\) are units there.
For unequal weights either terminal can be lighter, and its single power of \(q\) gives \(K=1\) for every degree parity and every parity of the weights.

For equal weights, whether both odd or both even, removing the smaller power of \(q\) leaves \(1+q^s\) with \(s=|r_u-r_v|\).
Two even or two odd degrees give even \(s\), including zero.
The factor reduces to \(2\) at every odd prime dividing \(T\).
If \(2\mid T\), odd \(a,b\) give \(a^s+b^s\equiv2\pmod4\), so \(K=2\) suffices.
Either ordering of opposite degree parities gives odd \(s\).
For \(p\mid T\), \(x=-q\) satisfies \(v_p(1-x)=v_p(T)\).
The geometric sum for the part of \(s\) prime to \(p\) is a unit.
For odd \(p\) and \(v_p(y)=t\ge1\), the linear term in \((1+y)^p-1\) has valuation \(1+t\), and the other terms have valuations at least \(\min(1+2t,pt)>1+t\).
At \(p=2\) the odd exponent needs only the geometric sum.
Thus \(v_p(1+q^s)=v_p(T)+v_p(s)\) for odd \(s\), which accounts for the full \(Ts\) in (4).

### Cancellation and the strict bound

The parity of \(\sum_i r_i x_i\) is that of the cut size because internal edges count twice.
Each crossing contributes \(-q\) inside the product in (5), which verifies the sign.
Fixing the terminal memberships keeps the multiplier constant while summing over an untouched nonterminal gives (6).
At \(z=(-1)^\varepsilon\) this factor vanishes exactly for odd \(r_i+\varepsilon d_i\).
The terminal weights impose no parity restriction on this count.
An edge set \(J\) touches at most \(2|J|\) nonterminals, so a nonzero coefficient at order \(j\) requires \(|J|\ge\lceil(o_\varepsilon-j)_+/2\rceil\).
The scalar \((-T/b)^{|J|}\) and the multipliers \(K,-K\lambda\) leave only denominators coprime to \(T\).
The shifted sum is integral, so clearing those denominators proves (3) for composite \(T\) as well, including the trivial exponent when \(j\ge o_\varepsilon\).

Deleting edges off a spanning tree increases or preserves each summand since \(0<q<1\).
A root membership and the tree crossing bits determine every membership uniquely, giving \(2(1+q)^{n-1}\).
In the spin expansion of \(A(1)-B(1)\), every surviving term has positive coefficient and spin sum \(2^n\).
A simple terminal path supplies odd incidence at precisely the two vertices carrying the extra spin factors.
This proves strict positivity, and a singleton proves \(B(1)>0\).
Consequently \(B(1)<(1+q)^{n-1}\).
For \(F(1)<0\) the identity \(|F(1)|=(\lambda-1)B(1)-(A(1)-B(1))\) gives the strict upper estimate in (1), while (3) bounds the nonzero integer \(K|F(1)|\) from below.

### Uniformity in the graph and parameters

The even degree sum gives \(o\equiv r_u+r_v\pmod2\).
When \(o=n-2\), matching terminal parities give even \(n\), including \(n=2\).
The bound in (1) then equals \((b/\sqrt T)^{n-2}/(K(1+q))\) on the right.
Here \(K\le2\), \(1+q<2\), and \(3b^2-4T\ge(3b-2)(b-2)\ge0\), proving (2).
Opposite parities give odd \(n\ge3\), \(\lceil o/2\rceil=(n-1)/2\) and \(1\le s\le n-2\).
Even for unequal weights \(K\le Ts\), so the lower bound is at least \((b/T)^2(b/\sqrt T)^{n-3}/s\).
Since \(b/T>1/2\), this exceeds \((4/3)^v/(4(2v+1))\) for \(v=(n-3)/2\).
The successive ratio minus one has the sign of \(2v-5\), giving the minimum \(16/189>1/16\) at \(v=3\).
These estimates allow arbitrary positive weights and arbitrary multiplicity of minimum separating cuts, and cover all odd regular degrees at once.

For general \(o\), take a fixed upper bound \(L>1\) on \(\lambda\).
Using \(K\le Tn\) in (1) yields
\[
 \frac{o}{n}\le\frac2n+
 \frac{2((n-1)\log 2+\log n+\log(L-1))}{n\log T}.
\]
This tends to zero when both \(n\) and \(T\) diverge at any relative rates.
Only an upper bound on \(\log(\lambda-1)\) is needed.

### Roots of unity and scope

I checked the use of [Hun74, Lemma III.6.11](../literature/Hun74/readme.md#primitive-products) against the recorded inspection of pages 162–163 and the least-index proof there.
For each prime the product of the first coefficients nonzero modulo that prime survives at the sum of their indices.
I accept this primitive-product input over \(\mathbb Z\).
In the monic rational factorization of \(z^\ell-1\) by the minimal polynomial \(M\), write each factor as a primitive integral polynomial divided by its positive leading coefficient.
Their primitive product equals \(z^\ell-1\) times the product of the leading coefficients, forcing both leading coefficients to be one.
I did not reinspect the original book or rely on another project claim.

All roots of \(M\) are distinct and have modulus one, and any factor (6) vanishing at \(\xi\) is divisible by \(M\) over \(\mathbb Q\).
Expanding at \(\xi+y\) gives \(K F_j(\xi)\in T^e\mathcal R[\xi]\) for \(e=\lceil(h(\xi)-j)_+/2\rceil\) by the same count of untouched vertices.
Binomial coefficients give \(F_j\in\mathbb Z[z]\) without derivative denominators.
Monic division and minimality give the same power basis over \(\mathbb Z\) and \(\mathcal R\).
The denominators from \(b^{|J|}\) and \(K\lambda\) are coprime to \(T\), so each coordinate belongs to \(T^e\mathcal R\cap\mathbb Z=T^e\mathbb Z\).
This proves divisibility in \(\mathbb Z[\xi]\) itself.

For \(m=\deg M\), multiplication by nonzero \(K F_j(\xi)\) is injective and its integral matrix has every column divisible by \(T^e\).
Its determinant has modulus at least \(T^{em}\).
Evaluation at the \(m\) distinct roots is invertible over \(\mathbb C\) by interpolation, so the determinant is the product of the \(K F_j(\eta)\).
Each subset contributes a binomial factor at most \(\binom Dj\) since \(w(S)\le D\), with zero contribution for \(w(S)<j\).
The triangle inequality gives \(K\lambda(A(1)+B(1))\binom Dj\) as an upper bound per root, proving (8) by (7) and the \(m\)-th root.

For even regular degree \(o=0\), and the right side of (1) tends to zero for fixed \(q\) as \(n\) grows.
At \(-1\) the count then uses the odd nonterminal weights, and the nonvanishing condition matters.
For example, the triangle with unit weights, \(q=1/2\) and \(\lambda=9/2\) gives \(F=1-2z-2z^2+z^3\), with \(F(1)=-2\) and \(F(-1)=0\).
The argument supplies no uniform control of the first nonzero order or the combined binomial costs and gives no general Mahler measure gap.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G1015_v2.md#origin) | I checked the interpretation of cancellation at the negative edge weight and the role of the tree bound. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1015_v2.md#statement) | I checked the hypotheses, all cases of \(K\), estimates (1) and (2), divisibility (3) and the stated exclusions. |
| [Finding](#finding) | [Terminal coefficient](../../claims/Yin_C_G1015_v2.md#denominator) | I checked the smallest separating weight and the valuations at every prime of \(T\) in (4). |
| [Finding](#finding) | [Untouched vertices](../../claims/Yin_C_G1015_v2.md#expansion) | I checked (5) and (6), the two shifts, the order count and integral divisibility. |
| [Finding](#finding) | [Strict comparison](../../claims/Yin_C_G1015_v2.md#sign) | I checked both inequalities in (7) and the strict deduction of (1). |
| [Finding](#finding) | [Odd degrees](../../claims/Yin_C_G1015_v2.md#odd) | I checked both parity bounds, the discrete minimum and the two diverging parameters with bounded coupling. |
| [Finding](#finding) | [Roots of unity](../../claims/Yin_C_G1015_v2.md#torsion) | I checked the power basis of the generated ring, all denominator factors, the determinant and the binomial cost in (8). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1015_v2.md#limits) | I checked the even regular case and the nonvanishing restriction. |
| [Finding](#finding) | [Hun74, Lemma III.6.11](../literature/Hun74/readme.md#primitive-products) | I checked primitive multiplication over the integers and its use for the monic factors of \(z^\ell-1\). |
