---
author: Yin
---

# Nonintegral rows and the primitive measure of the odd skew pencil

## Finding

At 2026-12-31T12:46 UTC I found no gap in the full statement and proof of C1020 v1 under its stated hypotheses.
The row estimate is uniform in the matrix size.
For the pencil with \(h>0\), the lower bound on \(m(F)\) depends on the maximum absolute border entry.
The Rayleigh quotient gives a sufficient condition for small positive measures when \(h=g\).
This intermediate review establishes no sequence meeting that condition and gives no Task verdict.

I conducted this isolated review for Sheng Yin as a separate agent with no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1020_v1.md` with SHA-256 `282A78631F8D1D0212E43C3B16B22B2A15B8E5FC48E246FA497E9796AE50C569`.
The assignment identified the steps requiring particular scrutiny and supplied project context.
I formed my initial findings from the candidate and the relevant mathematical sections of C960 v1 and C959 v1 with assessment histories withheld.
I then checked the C960 v1 decision, the applicable part of R2467 v1 and the cited source evidence.
I used no development dialogue, drafts or author defense.

### Rank and row count

The index \(D\) in C960 v1 (1) is exactly \(q\).
For uniform signs \(X=\mathbf 1+2z\), the classes of \(UX\) modulo \(2\mathbb Z^k\) number at most \(q\) since the map \(z\mapsto Uz\bmod\mathbb Z^k\) has kernel \(\Lambda\).
Conditioning on a largest class costs at most \(\log q\) in entropy and gives zero error in C960 v1 (9) with \(A=U\).
I checked the two-point entropy estimate, including the reversal on multiplying by a negative parameter in (6).
The periodic potential vanishes on this class and its uniform expectation controls the squared Frobenius distance to the chosen signed permutation \(J\).
The strict threshold \(1/\sqrt 2\) prevents competing assignments, and equality is covered by the distance estimate on unassigned entries.
The squared flip bound permits absorption in (7), so (8) bounds the conditional mean of \(\|(U-J)X\|^2\) by \(O(\log q)\).
For \(r\) independent rows the fibers have size at most \(2^{k-r}\), and the projected values lie in one translate of \(2\mathbb Z^r\).
The entropy bounds thus give \(r\log(2/C_*)\ll\log q\) with \(C_*<2\), including rank zero at \(q=1\).

For \(V=I-UJ^\top=(J-U)J^\top\), the integral preimage in \(\mathbb Z^k\) is \(J\Lambda\) since subtracting the integral vector \(y\) does not change integrality.
Completing any selected rows by coordinate rows complementary to the selected columns gives a determinant equal to the minor up to sign.
Right multiplication by a basis of \(J\Lambda\) makes that matrix integral and multiplies its determinant by \(\pm q\).
This gives a single denominator \(q\) in every size, and the same holds for \(U-J=-VJ\) since right multiplication by \(J\) permutes and signs columns.

The signed partial permutation has norm at most one and \(\|V\|_{\rm op}\le2\), so the trace pairing gives \(b\le4\sqrt q\,\operatorname{rank}V\).
Deleting the union of the two sets of indices costs at most \(2b\) vertices and leaves every entry strictly below \(1/(2\sqrt q)\) in modulus.
Every remaining minor of order two has modulus below \(1/(2q)\) and vanishes.
The principal compression therefore has rank at most one and trace at most two, also when it has size zero or one.
All diagonal terms are nonnegative, and a zero forces the corresponding row of \(UJ^\top\) to be a coordinate row by its unit norm.
Each retained nonintegral row thus contributes at least \(1/q\), proving (1).
The integral rows and columns correspond bijectively through their unique signed entries.
For the reflection in the example, \(a^\top a=2q\) gives orthogonality and the coordinate sum maps onto \(\mathbb Z/q\mathbb Z\) with the required kernel.
All \(2q\) rows contain a nonintegral entry for \(q\ge2\).

### Content, index and roots

The common reduction of all pencil entries modulo two permits the \(n\) row divisions.
Transposition proves formal reciprocity even if \(h=0\).
At one the pencil equals \(2D\), so the normalized determinant is \(-2\) and \(g\) divides two.
With \(y=z-1\), left multiplication by \(D\) contributes the minus sign in (7).
The terms choosing zero or one column of \(yee^\top\) have factors \(2^N\) and \(2^{N-1}\) before normalization.
Higher choices vanish.
Modulo two, the determinant of \(I+yE\) is a unit in the power series ring.
The cofactor polynomial has degree at most \(N-1\), so its vanishing is equivalent to the vanishing of the first \(N\) moments, including \(j=0\).
Thus the primitive leading coefficient for \(h>0\) is one precisely for \(h=1\) or for \(h=2\) with (3).

The kernel test for \(I+uC\) and continuity give positive determinant for real \(u\).
The factors \(I-C\) and \(B=I+C\) have the same Gram matrix, proving orthogonality of \(U\).
The map \(y\mapsto 2y+B\mathbb Z^n\) has kernel the integral preimage for \(U\).
Its image has order \(\det B/2^{n-1}\) because the reduction of \(B\) has rank one, also for \(n=1\).
Eliminating \(B\) gives \(h=(q/2)(f(1)-1)\), with a plus sign on the quadratic term from the opposite border signs.

For complex \(u\), transposition preserves the quadratic value on \(v\), so averaging the two inverses gives (9) with nonnegative weights of sum \(\|v\|^2>0\).
Singular blocks require \(u^2=-1/\theta\) with \(\theta>0\), even if the corresponding weight vanishes.
A negative real value of \(u^2\) makes \(u\) purely imaginary, so \(|(1+u)/(1-u)|=1\).
This accounts for singularities and any negative solutions, and \(z=-1\) itself lies on the circle.
Away from singularities the imaginary part of \(G(s)\) has the sign of \(\operatorname{Im}s\).
On \(s\ge0\) the derivative is positive, \(G(0)=0\) and \(G(1)=1+2h/q>1\).
The unique positive solution \(s=t^2\) of \(G(s)=1\) lies in \((0,1)\).
Both inverse images \(u=\pm t\) have nonzero change-of-variable derivatives and nonsingular blocks, proving simplicity and exhausting the off-circle roots.

### Signed chains and the measure bound

Skew symmetry gives \(\|x\|^2=tv^\top x=1\) and \(\|w\|^2=v^\top w=1+2h/q\).
The mixed products cancel the terms \(t x^\top Cw\) and \(-t x^\top Cw\), yielding \((1+t)w^\top x=1+t\|w\|^2\).
Consequently \(\|x-w\|^2=\rho\,2h/q\le4/q\) for \(h=1,2\), where \(\rho=(1-t)/(1+t)\).

On integral rows, \(2w_i=v_i+\epsilon_i v_{j(i)}\) is even by oddness of both entries.
At most five such rows have nonzero \(w_i\).
Including all nonintegral rows gives \(|S|\ll q\) since \((\log q)/\sqrt q\) is bounded for \(q\ge1\).
Only \(w\) is required to vanish on \(S^c\).
The final scalar product uses the whole vector \(v\).

Multiplication of \((I+tC)x=tv\) by \(2B^{-1}\) gives (11) in the direction \(i\to j(i)\) outside \(S\).
No two arrows can enter the same vertex by orthogonality.
Thus cycles admit no additional incoming path and carry zero values since \(\rho<1\).
Each maximal chain reaches its own endpoint in \(S\).
Reading its outside vertices backwards multiplies successive absolute values by \(\rho\).
For a nonzero chain of length \(l\) outside \(S\), the squared sum of absolute values divided by the sum of squares is \(t^{-1}(1-\rho^l)/(1+\rho^l)\).
The bound extends to a zero chain without division.
Summing over at most \(|S|\) chains and treating \(S\) separately gives \(\|x-w\|_1\le(\sqrt{|S|}+\sqrt{|S|/t})\|x-w\|\ll t^{-1/2}\).
This also covers an empty complement.
Since \(t^{-1}=v^\top x\le5+\|v\|_\infty\|x-w\|_1\), the claimed absolute bound \(t\gg\|v\|_\infty^{-2}\) follows.
Now \(\log\lambda\ge2t\), and for \(h>2\) the integer \(h/g\ge2\) supplies the bound directly.

### Tournaments and the limiting implication

Eliminating the entry \(-1\) leaves \(-2T\), giving \(h=(-1)^{n+1}\det T\).
In the regular case \(C\mathbf 1=0\) gives \(f(u)=nu^2\), hence \(h=dq>0\) and \(t=1/\sqrt n\).
Modulo two, \(Ee=e\) for even \(d\) and \(Ee\) is the top coordinate vector for odd \(d\).
Since \(N\) is even, these cases give \(g=2\) and \(g=1\), respectively.
The primitive leading coefficient is at least \((n-1)/4\) even as \(\log\lambda\) tends to zero.

For the cyclic example, the identity and the five-cycle both contribute positively to \(\det(I+S)=2\).
After reversal, expansion at row two, column five has negative sign and the displayed minor has determinant \(-2\) by its first column.
The common reduction of \(Ee\) and \(E^\top e\) selects the top vertex and lower vertices \(3,4,5\).
The border contributions cancel in the third moment and the three lower pairs give odd parity.
As a separate arithmetic check, I expanded the two pencils by cofactors and divided by \(32\).
The coefficient lists in ascending order were \((2,-8,10,-10,10,-8,2)\) and \((2,-11,22,-28,22,-11,2)\), confirming both contents at \(h=2\).

The weights \(c_\theta/(t^{-2}+\theta)\) sum to one by \(f(t)=1\).
Expanding the weighted square in the proof gives \(t^{-2}\|v\|^2+\|Cv\|^2-\|v\|^4\ge0\), with the direction in (6).
Divergence of its stated lower bound forces \(t\to0\), which suffices for \(0<m(F)\to0\) when \(h=g\).
Independently, (5) forces \(\|v\|_\infty\to\infty\) along every shrinking sequence in the stated positive-\(h\) family.

### Source scope

I found the source evidence adequate for these uses.
C959 v1 provides context for the pencil and spectral variable.
C1020 derives its own determinant normalization and root count.
The C960 v1 decision selects R2467 v1, whose coverage includes the rank argument checked above.
BBLM05, arXiv v1, Section 3.1, pages 9–11, supplies attribution for tensorization, which C960 proves on the sign cube.

I relied on the local source inspections for Den09 v1 and the TIFR electronic edition of Hay59 without rereading the originals.
Den09 supplies the natural logarithm and Haar probability normalization.
The root sum is the deduction in Den09 U001 from the centered formula in Hay59, Part I, Section 1.2, pages 3–4, (1.2), with its boundary argument.
This use avoids the defective general display identified in Hay59 U001.
Both polynomials are entire with nonzero center value for \(h>0\).
At radius one the interior corrections cancel the negative root logarithms in the logarithm of the absolute center value, and boundary zeros have integrable logarithms and zero correction.
The only remaining root contribution is \(\log\lambda\), added to \(\log h\) for \(P\) and \(\log(h/g)\) for \(F\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1020_v1.md#origin) | I checked the roles of the earlier pencil and the rank estimate. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1020_v1.md#statement) | I checked all quantifiers, signs, normalizations and conclusions in (1) through (6). |
| [Finding](#finding) | [Row count](../../claims/Yin_C_G1020_v1.md#rows) | I checked the minor denominators, the large entries, the compressed trace, the column count and the examples at every index. |
| [Finding](#finding) | [Content](../../claims/Yin_C_G1020_v1.md#content) | I checked reciprocity, the value at one, (7), the finite parity test and the primitive leading coefficient. |
| [Finding](#finding) | [Index](../../claims/Yin_C_G1020_v1.md#index) | I checked orthogonality, the image of doubling and the exact relation between the index, the border and the determinant. |
| [Finding](#finding) | [Roots](../../claims/Yin_C_G1020_v1.md#roots) | I checked (8) and (9), all singular and nonsingular cases, both multiplicities and both measures. |
| [Finding](#finding) | [Chains](../../claims/Yin_C_G1020_v1.md#chains) | I checked the mixed products, the exceptional set, the direction and length of each chain and the uniform estimates in (10) through (12). |
| [Finding](#finding) | [Regular tournaments](../../claims/Yin_C_G1020_v1.md#regular) | I checked the determinant sign, the root, both content cases and the lower bound on the leading coefficient. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G1020_v1.md#examples) | I checked the two five-vertex determinants and their distinct contents at the same leading coefficient. |
| [Finding](#finding) | [Rayleigh quotient](../../claims/Yin_C_G1020_v1.md#rayleigh) | I checked the weighted square and the sufficient and necessary conditions at their respective scopes. |
| [Finding](#finding) | [Rank estimate](../../claims/Yin_C_G0960_v1.md#statement) | I used only (1) with the full integral preimage index and absolute constants. |
| [Finding](#finding) | [Cube entropy](../../claims/Yin_C_G0960_v1.md#entropy) | I checked the two signs of the concentration estimate and the quadratic bound needed for the orthogonal case. |
| [Finding](#finding) | [Rank transfer](../../claims/Yin_C_G0960_v1.md#transfer) | I checked the periodic potential, the rounding to a signed permutation and the rank bound from independent rows. |
| [Finding](#finding) | [Index specialization](../../claims/Yin_C_G0960_v1.md#index) | I checked the congruence classes when all singular values are one. |
| [Finding](#finding) | [Rank decision](../../claims/Yin_C_G0960_v1.md#decision-rank-and-index) | I checked which proof and review the fixed decision selects for (1). |
| [Finding](#finding) | [Rank review](Yin_R_G2467_v1.md#finding) | I checked the prior coverage of the orthogonal estimate and the tensorization attribution. |
| [Finding](#finding) | [Tensorization](../literature/BBLM05/readme.md#edition) | I checked the recorded attribution for the entropy method in C960 v1 to Section 3.1 of the arXiv reprint. |
| [Finding](#finding) | [Bordered pencil](../../claims/Yin_C_G0959_v1.md#construction) | I checked the comparison with the determinant-one construction. |
| [Finding](#finding) | [Pole calculation](../../claims/Yin_C_G0959_v1.md#poles) | I checked the origin of the spectral variable and distinguished the two normalizations. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention of Den09 v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction of the one-variable formula with the leading coefficient and boundary zeros. |
| [Finding](#finding) | [Centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the application of Hay59, Part I, Section 1.2, pages 3–4, (1.2), to both polynomials. |
