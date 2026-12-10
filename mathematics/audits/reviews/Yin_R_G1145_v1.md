---
author: Yin
---

# Cyclotomic multiplicities, exact coefficient depth and Fourier energy

An agent outside proof development independently reviewed the four sections of \(G0911\), physical version 8, on 2026-12-10T10:18 UTC.
The inputs were the fixed proof, the requested scope and its cited mathematical interfaces.
No proof-development dialogue, additional author explanation or previous finding on this version was supplied or consulted.

<a id="finding"></a>
## Exact depth at every prime and the energy of the surviving levels

The two equalities in (1) and the characterization of the image of \(p^j\)-th powering hold at every prime, including \(2\).
The coefficient and positive-part estimates (2) and (3), the normalized layer estimate (4), and its quantitative tail consequence follow under the stated hypotheses.

### Primitive orbits and the coefficient valuation

For a root of order \(up^d\), \(p\nmid u\), raising to \(p^j\) preserves \(u\) and leaves \(p\)-part \(p^{\max(d-j,0)}\).
Thus a target orbit of order \(up^e\) with \(e>0\) has only one possible source order.
The primitive roots of order \(up^{e+j}\) map onto that orbit with constant fiber cardinality \(\varphi(up^{e+j})/\varphi(up^e)=p^j\).
The target multiplicity must therefore be divisible by \(p^j\).
Conversely, lift each such target to \(c_{u,e}/p^j\) copies of its source orbit and keep the multiplicities at orders prime to \(p\), which are permuted by powering.
This proves both directions, including \(j=0\), products supported only at orders prime to \(p\), and \(C=1\).

In the Gauss valuation on \(\mathbb Q_p(X)\), the value of a product is the sum of the values since the reductions of primitive polynomials multiply without vanishing in \(\mathbb F_p[X]\).
The monic \(D\) has value zero, and the residue of each \(\Phi_u\) for \(p\nmid u\) has simple zeros at precisely the primitive \(u\)-th roots.
The Frobenius identity applied to the quotient of cyclotomic polynomials gives \(\Phi_{up^e}\equiv\Phi_u^{\varphi(p^e)}\bmod p\).
For any one of those residue roots, its lift \(\zeta\) of order \(u\) exists in the unramified extension by simplicity in \(X^u-1\).
Both \(\zeta^{p^e}\) and \(\zeta^{p^{e-1}}\) are still primitive.
Differentiating the numerator and denominator in the defining quotient gives their derivative ratio as \(p\) times the stated quotient of units.
Hence \((\Phi_{up^e}-\Phi_u^{\varphi(p^e)})/p\) evaluates to a unit at \(\zeta\).
Its reduction is nonzero at the chosen residue root, so \(\overline{T}_{u,e}\) has a pole there of order exactly \(\varphi(p^e)\), with no pole at the roots for a different \(u\).
In particular \(v_p(T_{u,e})=0\).

When \(\ell<\infty\), at least one exponent \(c_{u,e}/p^\ell\) survives in the residue of \(T=(F-1)/p\).
For its fixed \(u\), the largest surviving level has strictly greater pole order than every lower level, since \(\varphi(p^{e+1})=p\varphi(p^e)\) for \(e\ge1\).
The pole persists in the sum, proving \(v_p(T)=0\) and \(v_p(F-1)=1\).
For \(Y=1+z\) with \(v_p(z)=t\ge1\), the term \(pz\) has the unique least value \(1+t\) when \(p\) is odd or when \(p=2,\ t\ge2\).
For \(p=2,\ t=1\) in the first squaring here, \((F^2-1)/4=T+T^2\) has nonzero reduction because a pole of order \(h>0\) of \(\bar T\) becomes a pole of order \(2h\) in \(\bar T^2+\bar T\).
This gives exact value two after that squaring, and subsequent squarings increase it by one each.
When \(\ell=0\) no powering step is needed.
Since \(C/D=F^{p^\ell}\), the value of \(C-D\) is \(\ell+1\).
The degrees of \(C,D\) agree termwise, and the integral coefficient contraction at this positive depth gives \(v_p(C_{[p]}-D_{[p]})\ge\ell+2\).
As \(D_{[p]}=D\), subtraction yields the same exact value \(\ell+1\) for \(C_{[p]}-C\).
When \(\ell=\infty\) both differences vanish identically.

### Successive powers of the corrected polynomial

After powering by \(p^k\), a target order still divisible by \(p\) comes uniquely from a level \(e>k\) and has multiplicity \(p^kc_{u,e}\).
All original levels \(e\le k\) now have order prime to \(p\).
Consequently the correction difference has value \(k+1+\ell_k\), interpreted as infinite for an empty tail.
The other difference, for \(P\), has value at least \(j+k+1\).
Expanding the difference for \(Q=P_a C\) multiplies each difference by a monic factor of Gauss value zero.
This proves the lower bound given by the smaller depth and gives equality when \(\ell_k<j\), where cancellation at that depth is impossible.
The full polynomial means \(ap^k m(P)\) strictly increase, so the actual difference is nonzero for every \(k\).
Factoring out its coefficient content gives logarithmic measure at least the claimed depth times \(\log p\).
The pointwise triangle inequality contributes \(\log2\), and transfer to the two consecutive powers costs at most \(p^k+p^{k+1}\) in positive-part integrals.
These constants give (2), including the case when no divisible order remains.

### Orthogonality and normalization

Cyclotomic inversion gives a finite rational product, so the logarithm is \(\sum_n b_nL_n\) almost everywhere and belongs to \(L^2\) even for signed exponents.
On a term \(L_{p^eu}\), \(p\nmid u\), each transfer removes one available power of \(p\) and multiplies by \(p\), then fixes \(L_u\).
Consequently \(p^{-k}(S_p-I)S_p^k\) kills levels \(e\le k\) and sends the term at \(e>k\) to the dilation of \(pL_u-L_{pu}\) by \(p^{e-k-1}\).
With normalized circle measure the complex coefficient of \(L_u\) at \(n\ne0\) is \(-u/(2|n|)\) when \(u\mid n\) and zero otherwise.
The zero-frequency coefficient vanishes.
Subtracting \(L_{pu}\) from \(pL_u\) cancels exactly the surviving frequencies divisible by \(p\).
After dilation distinct levels have disjoint Fourier supports, also at \(p=2\).
For \(u,v\) prime to \(p\), put \(d=\operatorname{lcm}(u,v)\).
At one level, Parseval and invariance under common dilation give the inner product
\[
 \frac{p^2uv}{4d^2}\sum_{\substack{m\ne0\\p\nmid m}}\frac1{m^2}
 =\frac{(p^2-1)\pi^2}{12}\,\frac{\gcd(u,v)^2}{uv}.
\]
This includes both signs of the frequency and uses normalized total mass one.
In particular \(G_e\ge0\) for signed \(b_n\), and the squared norm is \((p^2-1)\pi^2\sum_{e>k}G_e/12\).
Applying the correction bound at exponent \(ap^k\) to \(C_{[p^k]}\), dividing by \(p^k\), and using \(\|\cdot\|_1\le\|\cdot\|_2\) gives the coefficient \(\pi\sqrt{p^2-1}/(4\sqrt3)\) in (4).
For the specified floor defining \(k\), \(p^k\le j^{1-\varepsilon}\), and the right side of (4) is at least \(j^\varepsilon\log p\) for \(j\ge1\).
Subtracting the fixed \((p+1)B\) and squaring proves the stated \(j^{2\varepsilon}\) tail bound for all sufficiently large \(j\).
The prescribed-interval question remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Exact coefficient depth](../../claims/Yin_C_G0911_v8.md#depth) | Equality of both valuations in (1), empty products and both directions of the cyclotomic power-image criterion. |
| [Finding](#finding) | [Detection at primitive roots](../../claims/Yin_C_G0911_v8.md#poles) | Unit evaluations, exact pole orders, Gauss valuation, exceptional first squaring and contraction. |
| [Finding](#finding) | [Corrected powers](../../claims/Yin_C_G0911_v8.md#powered-correction) | Surviving multiplicities, exactness condition in (3), nonvanishing and constants in (2). |
| [Finding](#finding) | [Energy of the surviving levels](../../claims/Yin_C_G0911_v8.md#layer-energy) | Signed exponents, Fourier supports, normalized Gram matrix, estimate (4) and its quantitative tail. |
| [Finding](#finding) | [Coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits) | Gain of one digit for the two monic polynomials congruent at positive depth. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Coefficient divisibility for consecutive full powered polynomials of \(P\). |
| [Finding](#finding) | [Positive-part transfer](../../claims/Yin_C_G0911_v7.md#difference) | Transfer along full powered lists and bounds on their positive logarithmic means. |
| [Finding](#finding) | [Correction inequality](../../claims/Yin_C_G0911_v7.md#multipliers) | Half of the change in boundary log and the earlier maximum-order estimate. |
| [Finding](#finding) | [Prescribed exponent window](../../claims/Yin_C_G0911_v6.md#powers) | Scope of the remaining question about corrections at highly divisible exponents. |
