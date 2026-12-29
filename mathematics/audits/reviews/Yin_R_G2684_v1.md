---
author: Yin
---

# Independent review of the denominator bound for consecutive weights

<a id="finding"></a>
## The unit comparison and the sharp lower bound

At 2026-12-29T14:55 UTC an isolated agent for Sheng Yin reviewed the entire [statement and proof](../../claims/Yin_C_G0980_v3.md#statement) before assessment, at SHA-256 `72021C156E7154D8F3FFB0D62F4EA56D5BA9949F190737B084C785A3F69BCDE2`.
The reviewer had no role in developing the proof and reported initial findings from the fixed text and its mathematical inputs before checking their assessment status.
No prior verdict, strategy discussion or author defense informed the review.

The proof establishes all three restrictions in (1) and the sharp bound \(\lambda\ge4/3\) for every integer \(h\ge1\), every choice of positive integers \(d_i,k,l\) and every real \(\lambda>1\) giving integral \(F\).
In the more general signed case \(0<|c_i|<b_i\) with each pair coprime, \(A(1)\) is positive and rational, so \(F(1)\) determines rational \(\lambda\).
Clearing \(sB\) gives (4) at each full prime power dividing \(sB\).

For \(R=\mathbb Z/p^e\mathbb Z\), reduction modulo \(p\) first fixes \(j\) in (3) because the surviving power series has nonzero constant term after the shift.
In \(R((z))\), dividing two expressions with this shift gives a series in nonnegative powers on one side and a polynomial in nonpositive powers with constant coefficient one on the other.
Indeed \((V-1)^e=0\), and each \(U\) has constant term one.
Comparing constant terms fixes the unit, and comparing the remaining coefficients fixes both factors.
This argument imposes no restriction on collisions of subset sums.
The factors \(b_i+c_i z^{d_i}\) and \(c_i+b_i z^{d_i}\) contribute the same unit when either coefficient vanishes modulo \(p\), and otherwise contribute the ratio \(b_i/c_i\).
The right outer unit divided by the left is \(-1\) when \(p\) divides \(s\) or \(t\), and \(t/s\) otherwise.
The corresponding differences of outer orders, including \(z^l\), are \(l-k,l+k,l\) in the three cases of the earlier order condition.

For consecutive weights \(K_2=1\), so \(K_2\equiv-1\bmod 2^e\) is impossible when \(e\ge2\).
This excludes even \(s\) for every \(h\) and even \(t\) for \(h\ge3\), when (2) forces \(t\equiv s\bmod 2^{v_2(B)}\).
For odd \(p\mid s\), telescoping between multiples of \(p\) gives \(K_p\equiv(-1)^{\lfloor H/p\rfloor}H\bmod p\).
If \(H=h+1\), this forces \(p\mid h\) or \(p\mid h+2\), while \(H=h\) already means \(p\mid h+1\).
Only one of these three consecutive numbers can be a multiple \(n=pq\).
For \(H=n+1\) the last denominator \(1+pq\) cancels \(H\), while for \(H=n-1\) the factor \(H\) supplies the last numerator \(pq-1\).
Both cases give (5), and reducing it modulo \(p\) forces \(q\) odd.

For \(a=v_p(n)\), the block induction in (6) works already at \(b=1\) since \(2b\ge b+1\) and \(p\) divides \(\sum_{u=0}^{p-1}u\).
Translating by \(p^{a-1}\) leaves the denominators unchanged modulo \(p^a\), including when \(a=1\).
Expanding (5) now gives \(1+K_p\equiv nq\bmod p^{2a}\), with \(v_p(nq)=2a-1\).
Thus (2) requires \(v_p(s)+v_p(B)\le2a-1\).
Counting multiples of \(p\) in \((h+1)!\) gives at least \(q\ge3^{a-1}\ge2a-1\) for \(n\le h+1\), leaving no room for \(p\mid s\).
For \(n=h+2\) it gives at least \(q-1\ge2a-2\), forcing \(v_p(s)=1\).
Thus \(s\mid h+2\).

For \(h=1,2\), the odd denominator satisfies \(s\le3\) and \(s=1\), respectively, giving \(\lambda-1\ge1/3\) and \(\lambda-1\ge1\).
For \(h\ge3\) the lower bound \(2^{\lfloor(h+1)/2\rfloor}/(h+2)\) for the gap starts at \(4/5,4/6\) and grows without bound on each parity, with two-step ratio \(2(h+2)/(h+4)\).
Direct substitution at \(h=1,\ d_1=2k,\ l=k,\ \lambda=4/3\) gives \(1-2y+y^2-2y^3+y^4\) for \(y=z^k\).

The [earlier version](../../claims/Yin_C_G0980_v1.md#arithmetic) had no assessment at inspection.
The reviewer verified the polynomial formula, congruence, order comparison and equality example directly and checked the proposed list with its original restriction \(l=k\).
The present argument permits arbitrary positive \(l\) and needs neither an estimate from that proposal nor an external theorem.
The review identified no missing source for these steps.
This finding leaves the earlier analytic estimate, other exclusions, literature comparisons and the full Lehmer problem outside its scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Unit comparison](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Unit comparison](#finding) | [Statement](../../claims/Yin_C_G0980_v3.md#statement) | All positive lengths and exponents, arbitrary positive delays, rationality, restrictions (1), sharp bound and growth. |
| [Unit comparison](#finding) | [Units](../../claims/Yin_C_G0980_v3.md#units) | General signed weights, full modulus, uniqueness, unit ratios and order comparison. |
| [Unit comparison](#finding) | [Consecutive list](../../claims/Yin_C_G0980_v3.md#chain) | Both endpoint cases, reciprocal sums, exact valuations, factorial bounds, small lengths and equality. |
| [Unit comparison](#finding) | [Polynomial](../../claims/Yin_C_G0980_v1.md#construction) | Formula (1) and evaluation at one for the binomial products. |
| [Unit comparison](#finding) | [Congruence](../../claims/Yin_C_G0980_v1.md#arithmetic) | Signed weights and the direct derivation of (3) and (4). |
| [Unit comparison](#finding) | [Example](../../claims/Yin_C_G0980_v1.md#common) | Equality polynomial for the single weight \(1/2\). |
| [Unit comparison](#finding) | [Proposed list](../../claims/Yin_C_G0980_v1.md#next) | Consecutive weights and comparison of the delay hypotheses only. |
