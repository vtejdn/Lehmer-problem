---
author: Yin
---

# Independent review of discriminant costs across dyadic powers

A separate agent acting for Sheng Yin inspected the four sections prepared for G0147 v121, with SHA-256 `A60CDCB15F0FB01FB510EFDB08657D212EF96B52C4D5DEE2897084DD63C7A6C0`, and the fixed inputs bound below on 2026-12-11 at 04:17 UTC.
The reviewer had independently examined the polygon inequality used here and received the current argument separately from its development, without an author explanation or earlier findings on it.

<a id="finding"></a>
## The subset average, the optimized dyadic interval and the local contributions

I find (1)–(6) valid with degree preservation through the dyadic levels in use.
The coefficient \(3/(8\log 2)\) in (3) uses the upper portion of the available interval, and its enhancement by \(M_B\) uses a fixed cap \(B\).
The discrepancy energy in (6) is paid from the same expected discriminant deficit that remains after retaining the indices and the cross-resultants.

Degree preservation identifies the power field with the original field, so the determinant of the power-basis change has absolute value \(I_i\) and multiplies the absolute discriminant by \(I_i^2\).
Measures distinguish the irreducible \(P_i\), making any selected product squarefree.
For a fixed subset \(A\) the logarithm of its absolute discriminant is \(s\log|\operatorname{disc}P|+2\sum_{i\in A}\log I_i+2\sum_{i<j\in A}\log R_{ij}\).
Division by \(sd\) after averaging gives the two arithmetic coefficients in (1), using \(s/k\) for one inclusion and \(s(s-1)/(k(k-1))\) for two.
In the mean archimedean term the expected measure is \(\mu(s/k)\sum_{i\in J}2^i\), which gives \(2\mu(sd-1)\sum 2^i/(kd)\) after division.
Collecting the level-zero discriminant produces exactly \(\mathcal B_s(J)\).
This calculation also gives the nonnegative residual as the mean Vandermonde deficit divided by \(sd\), including when \(s=1\) or \(s=k\).

The coefficientwise congruence between levels \(i<j\) gives \(P_j(\alpha^{2^i})\in 2^{i+1}\mathbb Z[\alpha^{2^i}]\).
Taking its norm in degree \(d\) gives the claimed resultant divisibility.
For a terminal block write \(a=h-i\), the number of levels later than \(i\).
After division by \(kd/2\) the total contribution is \(2\log(2)\sum_{a=1}^{k-1} a(h+1-a)/k\), which equals the right-hand quadratic in (2).
The measure term is at most \(2^{h+2}\mu\), and retaining the order indices preserves the stated inequality.
An initial precision \(\ell\) at levels \(1,2\) propagates one digit per squaring from level one onward and gives \(\ell-2\) additional digits for each pair in a block beginning at or after one.
The ordered levels of any other \(k\)-set have each rank at most the corresponding rank in the terminal block.
The quadratic has its real maximum at \(3(h+2)/4\), and rounding \(3h/4\) down gives \(3h^2/8+O(h)\).
With \(h=\lfloor\log_2(1/\mu)\rfloor\) the measure cost is bounded, \(\log k=O(1+h)\), and the conversion to natural logs gives (3).

At a geometric residue \(z\), an individual local minimum of degree \(ef\) contributes \(ef/h_0\) roots to the fiber when \(h_0\) is the Frobenius orbit length.
Since \(h_0\mid f\), this gives \(e\le b_z\) even when other local factors contribute to the fiber.
The nonzero residue has its Teichmüller lift in the individual local field, hence \(v_2(\beta/[z]-1)\ge1/b_z\).
Starting from \(t=1/b_z\), the lower-bound recursion \(t\mapsto\min(2t,t+1)\) doubles up to the first value at least one and thereafter adds one.
This gives the two branches of \(H_i\), including \(b_z=1\).
Frobenius permutes residues, preserves their multiplicities, and selects exactly one matching original residue for the other level.
The \(b_z^2\) ordered pairs above the common image have valuation at least \(H_i(b_z)\), since their Teichmüller centers agree and \(H_j\ge H_i\).
Pairs with distinct residual images have valuation zero.
This proves the first estimate in (4).

The quotient of consecutive Vandermonde determinants has local valuation equal to the sum of \(v_2(\beta^{2^a}+\gamma^{2^a})\) over unordered pairs.
For a common residue, \(\beta/\gamma\) differs from one to depth at least \(1/b_z\), giving lower bound \(\min(1,H_a(b_z))=\min(1,2^a/b_z)\) for the valuation of the sum.
Distinct residues contribute zero at every step.
When \(2^a>b_z\) the depth exceeds one, so adding two to \((\beta/\gamma)^{2^a}-1\) gives valuation exactly one.
Multiplying adjacent indices proves the second inequality of (4) and the eventual equality (5).
For an independent check the quadratic \(X^2-4X+1\) has one residue of multiplicity two and retains degree at all dyadic powers.
Computing the discriminants of its first five levels gives adjacent index valuations \(2,1,1,1\).
Direct cross-resultants for \((i,j)=(0,1),(1,2),(2,3)\) have valuations \(2,4,12\), all consistent with (4).

For \(b\le 2^i\) the formula for \(bH_i(b)\) is piecewise linear with slope \(i-\lceil\log_2 b\rceil\ge0\), with matching limits at each change of slope.
Beyond \(2^i\) it is constant.
For \(i\ge k_B\) this proves \(bH_i(b)\ge \min(b,B)(i+1-k_B)\).
The optimized block begins at \(h/4+O(1)\), so all its levels qualify eventually for any fixed \(B\).
Multiplication by \(b_z\), summation over residues and subtraction of the fixed \(k_B\) cost per pair yield the claimed multiplier \(M_B\) of the quadratic term with error \(O_B(1+h)\).

At a genuine adjacent discrepancy the constant-one reverse polynomials differ by degree \(d\) at the latest, and their first nonzero difference coefficient equals the logarithmic coefficient and is divisible by \(2^{i+1}\).
The actual two-layer Blaschke product in the symmetric coefficient estimate has norm \(\exp(3\cdot 2^i\mu)\).
Its coefficient extraction bounds \(g_i^2 Z_i^2\) by the indicated squared differences without requiring bounds at any unused power or on their measure.
Dividing by \(g_i\) and using \(1/g_i\le1/n\) costs a factor two in splitting a squared difference and at most another two from the vertex degrees in the adjacency graph induced by \(J\).
For \(s\ge4\), every \(n\le d\) is at most \(sd/4\) and at most \(sd-2\), so the polygon inequality applies to the whole reflected union with an absolute weight bound.
Reflection commutes with forming this union, making its \(n\)-th sum \(\sum_{i\in A}S_{i,n}\).
Expanding the expected squared modulus gives a coefficient \(s/k-s(s-1)/(k(k-1))\) for the sum of individual squared moduli after the squared full sum has been isolated.
Both resulting terms are nonnegative, and the first coefficient is \(s(k-s)/(k(k-1))\).
Using the polygon inequality in the averaged deficit and dividing by \(sd\) therefore leaves the last coefficient of (6), up to an absolute positive constant.
At \(s=k\) it is zero, and taking \(s/k\) bounded away from zero and one charges both the mean adjacent energy and a fixed fraction of the full pair contribution.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Dyadic tower](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Dyadic tower](#finding) | [Average deficit](../../claims/Yin_C_G0147_v121.md#tower) | Distinct full minima, index and resultant coefficients, expected measure and the exact residual in (1). |
| [Dyadic tower](#finding) | [Optimized block](../../claims/Yin_C_G0147_v121.md#square) | Norm divisibility, enhanced digits, monotonicity of the terminal block, optimizing the quadratic and the constant in (3). |
| [Dyadic tower](#finding) | [Repeated residues](../../claims/Yin_C_G0147_v121.md#local) | Individual ramification, Frobenius fibers, both valuation estimates, the strict equality threshold in (5) and the cap \(B\). |
| [Dyadic tower](#finding) | [Discrepancy energies](../../claims/Yin_C_G0147_v121.md#energy) | Actual first indices, coefficient and edge estimates, the reflected union and the sampling contribution in (6). |
| [Dyadic tower](#finding) | [Power order indices](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Equality of the two fields, power bases and the squared index. |
| [Dyadic tower](#finding) | [Product discriminant](../../claims/Yin_C_G0904_v58.md#images) | Expansion over levels and unordered pairs. |
| [Dyadic tower](#finding) | [Previous consecutive budget](../../claims/Yin_C_G0860_v1.md#multilevel-precision-budget) | Initial contiguous block, cross-resultant divisibility and index terms. |
| [Dyadic tower](#finding) | [Squaring precision](../../claims/Yin_C_G0860_v1.md#squaring-precision-gain) | One additional digit under full squaring and iteration from levels one and two. |
| [Dyadic tower](#finding) | [Earlier depth estimate](../../claims/Yin_C_G0860_v1.md#logarithmic-depth-gap) | Previous initial-block normalization and its near-one range. |
| [Dyadic tower](#finding) | [Frobenius difference](../../claims/Yin_C_G0911_v7.md#difference) | Full-power coefficient congruences between dyadic levels. |
| [Dyadic tower](#finding) | [Local depth](../../claims/Yin_C_G0901_v260.md#discriminant) | Multiplicity versus individual ramification and Teichmüller lift in the local root field. |
| [Dyadic tower](#finding) | [Symmetric coefficient extraction](../../claims/Yin_C_G0147_v120.md#symmetric) | Actual inner modulus, two reflected layers and the coefficient norm before any measure-dependent simplification. |
| [Dyadic tower](#finding) | [Polygon energy](../../claims/Yin_C_G0147_v119.md#polygon) | Exact deficit for the squarefree union and the absolute bound through one quarter of its degree. |
