---
author: Yin
---

# Coefficient sections and the discriminant of a polynomial solution

## Finding

At 2026-12-30T22:57 UTC I independently reviewed the entire working version of [Yin_C_G1004_v3](../../claims/Yin_C_G1004_v3.md#statement) for Sheng Yin.
The SHA-256 of the reviewed file was `90BBD2C21EF094EF93D258F598A61EDC7F93D317D0723E463BA3C1192E57FDC2`.
I found no mathematical gap in (1)–(9), the degree-eight counterexample or the stated limits.

I worked as a separate agent in a fresh context and took no part in developing the proof.
The assignment supplied project status and earlier adoption metadata.
I received no prior finding on this version, development discussion or author defense.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories excluded.
Only then did I check the relevant selections in the two cited fixed Claims and inspect the Mahler reprint.
I used no earlier review verdict as evidence.

### Reduction and the two dimensions

Clearing denominators over \(K=\mathbb F_p(z^p)\) separates the exponents in the \(p\) residue classes, and \(z^p\in K\) gives the matching degree bound.
Thus \(\theta\) is diagonal over \(K\) on the indicated basis of \(E=\mathbb F_p(z)\), with zero eigenspace precisely \(K\).
On \(z^b\) distinct shifts give distinct powers even when two exponents agree modulo \(p\).
Consequently the induced operator vanishes exactly when all the reduced \(Q_j\) vanish as functions on \(\mathbb F_p\).
Then \(g_p=p\), and primitivity forces \(p\le r\) since a nonzero reduced polynomial of degree less than \(p\) cannot vanish everywhere.

For a nonzero operator the shift by \(z^{-u}\) preserves the kernel and leaves only nonnegative shifts.
In (8) the exponent of \(t\) is the quotient on dividing \(b+j\) by \(p\), so specialization at zero retains only \(a=b+j\).
The diagonal entries that survive give a triangular minor of size \(p-s_p\) with nonzero constant term.
The nonzero solution \(\bar P\) and the nonzero value attained by \(\bar Q_u\) then give \(1\le g_p\le s_p\le\min(r,p-1)\).

The constant coefficient forces \(q_0(0)=0\) because \(c_0\) is a unit.
For \(w_p=0\) only the \(s_p\) exceptional rows can contribute.
For \(1\le w_p<p\) and \(b\ge w_p\), all the indices \(b-j\) stay in the same coefficient block, including in the last column with its zero padding.
Thus a nonzero diagonal entry expresses that row through earlier rows, and at most \(s_p-1\) exceptional rows remain after the first \(w_p\).
For \(w_p\ge p\) we have \(s_p+w_p-1\ge p\), so the row count suffices.
Combining these estimates with the matrix dimensions gives the rank bound in (2) over \(\mathbb F_p\).

### The primitive vector and the determinant

When \(g_p=1\), the rank remains \(p-1\) after scalar extension by the minor criterion.
Conjugation multiplies each term \(z^{b+j-a}\) by \(z^{a-b}\), so every entry of \(H\) has degree at most \(w_p\).
Dividing the section vector by \(G_p\) and applying \(Z\) gives the stated kernel vector \(V\).
A polynomial combination of the \(U_b(z^p)\) equals one by substitution in the gcd identity.
The factors \(z^b\) introduce only the possible common factor \(z\), excluded by \(U_0(0)\ne0\).
Distinct exponent classes prevent cancellation in the sum of the entries, whose degree is \(N-p\deg G_p\) by monicity.

A nonzero adjugate column exists and lies on the line \(EV\).
Choose a polynomial linear form taking the value one on \(V\).
Its value on the column is the scalar multiplier, so this multiplier belongs to \(\mathbb F_p[z]\).
The maximum degree of the column is therefore at least \(D_p\) and at most \((p-1)w_p\).
Multiplication by \(G_p\) preserves the dimension of the span of the sections after division, and \(b+p\deg U_b\le D_p\) for each nonzero \(U_b\).
This gives both bounds in (3), including \(D_p=0\).

For squarefree \(P\), multiplication by \(P'\) on the free integral power basis has determinant \(\prod_\alpha P'(\alpha)=(-1)^{N(N-1)/2}\Delta\ne0\) by evaluation at the distinct complex roots.
Its reduced cokernel is the quotient by \((\bar P,\bar P')\), of dimension \(e=\deg\gcd(\bar P,\bar P')\).
The derivative of \(G_p(z^p)\) vanishes, so \(e\ge p\deg G_p\), including \(e=N\) when \(\bar P'=0\).
Lifting the row reduction gives \(e\) rows divisible by \(p\) and changes the determinant by a factor prime to \(p\).
This establishes the valuation bound even for reducible squarefree polynomials.
Rounding the nonnegative lower bound on \(p\deg G_p\) up to a multiple of \(p\) gives (4).

Every positive summand in (5) comes from a divisor of the nonzero integer \(\Delta\).
The Vandermonde row at \(\alpha\) has squared norm at most \(N\max(1,|\alpha|)^{2(N-1)}\).
Multiplying these bounds after orthogonalization gives \(|\Delta|\le N^N\exp(2(N-1)\mu)\), with \(\Delta=1\) for \(N=1\).
The replacement \(w_p\le h\) weakens the degree and valuation estimates in the indicated directions.
For \(h>0\) and \(p\le1+N/(2h)\), each selected weight before \(\log p\) is at least \(N/2\), which gives exactly (7).

### Order two and coefficient degree

At an odd prime the reduced operator is nonzero by primitivity and \(2<p\).
If \(\bar A=0\), the root count for the remaining linear polynomials bounds \(g_p\) by one.
For two independent solutions the quotient \(V/U\) lies outside \(K\), so \(W=U^2\theta(V/U)\ne0\).
Differentiating cancels the mixed products and the equations cancel the terms containing \(\bar C\), giving \(\theta W=-(\bar B/\bar A)W\).
Division by \(zW\) gives (6) with the stated sign.
At a finite point of order \(m\), the singular part of \(W'/W\) is \(m/(z-a)\), which disappears when \(p\mid m\).
This proves necessity of the pole test and the dimension-one conclusion on failure.
At two, \(\theta^2=\theta\) on both basis elements.
If \(\bar A+\bar B=0\), the solution forces \(\bar C=0\), and otherwise the linear root bound gives \(g_2=1\).

The excess of unknowns over coefficient positions is \(r(h+1)-N\), first positive at \(\lfloor N/r\rfloor\).
For \(r=2\) and \(N=2d\) it vanishes at \(d-1\).
At \(h=d<N\), squarefreeness and \(P(0)\ne0\) imply \(\gcd(P,\theta P)=1\), so a first order relation would force \(P\mid A_1\) and then both coefficients to vanish.
Using \(h=d\) in (4) leaves \((3-p)d\) before taking the positive part.
This gives zero for every odd prime and \(2\lceil d/2\rceil\) at two when \(g_2=1\).

### The degree-eight test

I checked the reciprocal coefficients and the reflection \(Q_{4-j}(8-X)=-Q_j(X)\).
The contributions at degrees three through five sum to \(6648-6648\), \(6920-5208-1712\) and \(6220-6220\), respectively.
The first three coefficients vanish directly, reflection cancels the central coefficient and determines the rest, and \(\gcd(486,181)=1\).
At three the outside polynomials reduce to \(X\) and \(X-8\), so \(s_3=1\), \(w_3=4\) and \(g_3=1\).
The section matrix has determinant \(-1\) and \(P_0-P_1=1\), giving \(\rho_3=3\) and \(D_3=8\).
Thus the order fails to bound the rank of the sections of one solution, even at kernel dimension one.

For each output residue \(a\), the four shifted sections have determinant one in the basis \(1,t,t^2,t^3\) in the displayed order.
Indeed the constant and cubic coefficients isolate two columns, and the remaining pairs have independent linear and quadratic parts.
The weights \(\bar R_j(a-j)\) must all vanish.
As \(a\) varies each polynomial of degree at most two vanishes at three distinct points, contradicting primitivity after clearing denominators.
This excludes every \(h\le3\).

Modulo two, the only roots of \(\bar f'=z^2(1+z)^2\) are zero and one, and neither is a root of \(\bar f\).
The multiplication matrix is therefore invertible modulo two, proving squarefreeness over \(\mathbb Q\) and odd discriminant without assuming either.
Equation (4) would force valuation at least four at \(h=4\) if \(g_2=1\).
The only remaining dimension is two, so every such equation induces the zero operator.
In (9) the nonzero polynomial \(X+X^2\) indeed vanishes on both residues.

### Sources and scope

I verified the cited row operation directly and used only the coefficients of the earlier degree-eight example.
Neither the number field estimates nor the earlier catalogue conclusions enter the argument.
I checked the local Vandermonde calculation in DK25-U001 and the attribution to Mahler, Theorem 1 on printed page 261, reprint page 636, PDF page 6.
The source has degree \(N\ge2\) and multiplicative measure \(M(P)=\exp(\mu)\), with the leading coefficient equal to one here.
The candidate supplies the complete inequality locally.
I found no missing source support for these uses.
My source inspection covered the statement and normalization, with no review of the original source proofs.

The pole test supplies no converse.
For (5) alone to exclude a shrinking sequence, the weights from primes with \(g_p=1\) and \((p-1)w_p<N\) would have to exceed the stated upper bound in aggregate on some member.
The dimension count supplies no such guarantee.
This finding covers the intermediate Claim only and leaves the unrestricted Task undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1004 v3 question](../../claims/Yin_C_G1004_v3.md#origin) | I checked the proposed rank implication and the scope of its counterexample. |
| [Finding](#finding) | [C1004 v3 statement](../../claims/Yin_C_G1004_v3.md#statement) | I checked the integral hypotheses, all prime cases, bounds (2)–(7) and the degree-eight assertions. |
| [Finding](#finding) | [C1004 v3 sections](../../claims/Yin_C_G1004_v3.md#sections) | I checked the induced operator, matrix (8), kernel dimension and section rank over their respective fields. |
| [Finding](#finding) | [C1004 v3 cofactors](../../claims/Yin_C_G1004_v3.md#cofactors) | I checked conjugation, primitivity, the adjugate multiplier and both bounds in (3). |
| [Finding](#finding) | [C1004 v3 discriminant](../../claims/Yin_C_G1004_v3.md#primes) | I checked the derivative factor, determinant valuation, rounding, finite sum and normalized upper bound. |
| [Finding](#finding) | [C1004 v3 Wronskian](../../claims/Yin_C_G1004_v3.md#wronskian) | I checked order drops, the pole obstruction, characteristic two and the constants in (7). |
| [Finding](#finding) | [C1004 v3 degree count](../../claims/Yin_C_G1004_v3.md#width) | I checked the strict dimension threshold, exact order and the effect of replacing width by degree. |
| [Finding](#finding) | [C1004 v3 example](../../claims/Yin_C_G1004_v3.md#example) | I checked (9), both reductions, the rank and degree equalities, minimal degree and the universal assertion at two. |
| [Finding](#finding) | [C1004 v3 limits](../../claims/Yin_C_G1004_v3.md#limits) | I checked the direction of the test and the missing aggregate estimate. |
| [Finding](#finding) | [C933 v1 row argument](../../claims/Yin_C_G0933_v1.md#discriminants) | I checked the transfer of modular nullity to integral determinant divisibility. |
| [Finding](#finding) | [C901 v377 polynomial](../../claims/Yin_C_G0901_v377.md#statement) | I compared the coefficients of the first polynomial only. |
| [Finding](#finding) | [DK25-U001 normalization](../literature/DK25/Yin_U001.md#complete-finite-proof-and-normalization) | I checked the Vandermonde row estimate and the logarithmic normalization in the monic case. |
| [Finding](#finding) | [Mah64 discriminant convention](../../literature/pdf/Mah64--reprint.pdf#page=5) | I checked the discriminant convention on printed page 260. |
| [Finding](#finding) | [Mah64 Theorem 1](../../literature/pdf/Mah64--reprint.pdf#page=6) | I verified the attribution, degree range and exponent on printed page 261. |
| [Finding](#finding) | [T1 v1 objective](../../tasks/Yin_T_G0001_v1.md#contract) | I compared the scope with the unrestricted question for context only. |
| [Finding](#finding) | [T2 v1 normalization](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the total measure convention and its monic specialization. |
| [Finding](#finding) | [S71 equation](../../strategies/Yin_S_G0071.md#mechanism) | I identified the differential equation motivating the question for context only. |
| [Finding](#finding) | [S71 degree question](../../strategies/Yin_S_G0071.md#extent) | I compared the stated limit with the question about growing order and degree for context only. |
