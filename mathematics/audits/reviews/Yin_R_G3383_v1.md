---
author: Yin
---

# Independent review of inverse Frobenius representatives and the numerator over \(P(X^p)\)

## Finding

I found no mathematical gap in (1)–(5) or the accompanying assertions of C1036 v2 under their stated hypotheses.
The deletion argument works for every prescribed omitted set satisfying the strict size bound.
The coefficient estimate concerns the auxiliary numerator \(R\) with its exponent span.
The argument gives no upper bound for the joint circle integral of \((F,PQ)\).
This intermediate review makes no Task decision.

I reviewed the entire working file `mathematics/claims/Yin_C_G1036_v2.md` at `2027-01-01T17:28` UTC for Sheng Yin.
The SHA-256 digest of its complete bytes was `2F06767CC008D9A6369782F293240C3E43BC15F2E564AB0B4F96A6C46711E693`.
I worked as a separate agent in a fresh context and took no part in developing or repairing the proof.
I formed my initial findings from the candidate and the mathematical passages of its inputs with assessment histories withheld.
I then checked the relevant input decisions, source inspection records and earlier findings on normalization and degree minima.
I used no proposer dialogue, author defense or earlier verdict on this candidate.
The review covers the anchored uses below and excludes later revisions.

### Heights and ordered products

For a prime \(\mathfrak q\) of a number field \(L\) above \(p\), write \(e_{\mathfrak q},f_{\mathfrak q}\) for its ramification index and residue degree.
The finite logarithm of a nonzero scalar \(a\) is \(-f_{\mathfrak q}\operatorname{ord}_{\mathfrak q}(a)\log p\).
This equals the logarithm with \(|p|=p^{-1}\) weighted by \(e_{\mathfrak q}f_{\mathfrak q}\).
The weights sum to \([L:\mathbb Q]\) above \(p\), as follows by counting the successive residue quotients modulo \(p\).
Relative weights likewise sum to the extension degree, and every complex embedding extends with that multiplicity.
The ideal norm of a principal fractional ideal equals the absolute product over the embeddings, counting both members of each complex pair.
This gives scalar invariance of \(H\), field invariance and \(h(a^{-1})=h(a)\).
The local maxima also give \(h(ab)\le h(a)+h(b)\) and \(h(y)=h(x)/p\).

Every lift is a unit at every prime above \(p\), since \(t^p=\bar x\) is a unit even in the possibly nonreduced quotient.
Thus the residue rule survives negative exponents.
Two expressions \(y^rv\) for the same product have exponents equal modulo \(p\), since otherwise Bézout's identity puts \(y\) in \(K\).
For \(r=pm\) the product \(w=x^mv\) reduces to one modulo the full ideal \(p\).
If \(w\ne1\), then \(\operatorname{ord}_{\mathfrak q}(w-1)\ge e_{\mathfrak q}\) above \(p\), so these primes alone give \(h((w-1)^{-1})\ge\log p\).
The triangle inequalities give \(h(w-1)\le h(w)+\log 2\).
Consequently a nonidentity kernel element has positive height for every odd \(p\).
The \(p\)th power of a torsion element lies in the kernel, so that power equals one.
The equation \(x^r=v^{-p}\) then forces \(p\mid r\), so the element itself is trivial.

Torsion freeness makes the integral relation lattice saturated, which justifies the injection into the ordered rational quotient.
Distinct nonzero labels distinguish the factors from one another and from the identity, even at tied heights.
The increasing chain in the two ordered sets has \((j+1)+(p-j+1)-1=p+1\) products, including at the endpoints \(j=1,p-1\).
Two distinct products share a label, and their quotient has height at most \(2(q_j+q_{p-j})\).
Thus \(2(q_j+q_{p-j})\ge\log(p/2)\) for every \(1\le j<p\).
Summation counts every height twice, giving mean height at least \(\tfrac14\log(p/2)\) for the nonzero indices.
Using \(h(b_i)\le h(v_i)+(i/p)h(x)\) and averaging \(i/p\) over \(1\le i<p\) gives the loss \(h(x)/2\).
The lift \(v_0\) is unrestricted beyond its stated residue and integrality.

### Minors with omitted indices

Fix \(E=A^c\) and \(1\le k\le p\) with \(3k^3|E|<p\).
If the maximal \(I\) has size \(k\), its rank on the columns allowed by \(J=I\) supplies the desired minor.
Otherwise, for each new row \(i\) a failing \(J_i\) contains \(I\cup\{i\}\) and has size at most \(k\).
The universal quantifier over \(J\) gives independence of the old rows on the columns remaining for this same \(J_i\).
Dependence therefore expresses \(u_i\) there in their span.
One may take \(Z_i=\bigcup_{a\in J_i}(E-a)\) and use empty errors on the selected rows.
This also covers an initially empty \(I\).

The rules \(Z_{i+p}=Z_i\) and \(c_{i+p}=x^{-1}c_i\) extend (7) to every integer index because \(u_{i+p}=x^{-1}u_i\).
At each deletion the surviving coordinate rows of the coefficient array are still the standard basis.
They suffice even if restriction to fewer columns has lowered the rank of the actual rows.
For \(s>0\), the recurrence \(c_{i+1}=c_iB\) for all indices would give \(B^p=x^{-1}\operatorname{Id}_s\) by applying it \(p\) times to those coordinate rows.
Its determinant would make \(x^{-s}\) a \(p\)th power in \(K\), impossible since \(1\le s\le k-1<p\).
Choose an index with \(\lambda=c_{i+1}-c_i B\ne0\).

The shifted equality fails at most on \((Z-1)\cup(Z_i-1)\), since output column \(p-1\) uses input column zero with the same factor \(x^{-1}\) on both sides.
Substitution for \(u_{i+1}\) and the \(u_{a+1}\) can introduce errors only in \(Z\cup Z_{i+1}\cup\bigcup_{a\in I'} Z_{a+1}\).
Taking the union with the shifted errors gives \(Z'\) in (8).
On its complement one has \(\lambda U=0\).
For \(\lambda_g\ne0\), eliminating row \(g\) replaces each surviving coefficient by
\[
 c'_{jb}=c_{jb}-c_{jg}\lambda_b/\lambda_g,\qquad b\in I'\setminus\{g\}.
\]
This linear substitution preserves \(c'_{j+p}=x^{-1}c'_j\) and the remaining coordinate rows.
Every representation holds outside \(Z_j\cup Z'\), including that of the deleted row.
No independence assumption enters the next deletion.

The fixed list of successor errors contributes at most \(k|I|\le k^2\) original translates throughout.
The two index-dependent errors contribute at most \(2k\) per deletion, counting the initial shift of \(Z_i\) here.
After \(m\) further deletions a translate can have only the shifts \(0,-1,\ldots,-m\), since each update takes the union with its shift by minus one.
Repeated insertions from the fixed list obey the same bound measured from their first insertion.
There are at most \(k-1\) deletions, so adding one last \(Z_j\) costs at most \(k(k^2+2k(k-1))+k\le3k^3\) translates altogether.
At size zero a column survives on which \(u_j\) must vanish, contradicting nonvanishing of every entry.
This includes \(k=1\) with no deletions and \(k=p\) with \(E\) empty.

As a check with actual rank loss, take \(p=89\), \(k=3\), \(E=\{0\}\), \(x=(1+\sqrt5)/2\) in \(\mathbb Q(\sqrt5)\) and \(v_i=x^{-i}\).
Here \(81<89\), and \(19^2\equiv5\bmod89\) gives distinct linear factors of \(X^2-X-1\), so \(t=\bar x\) works.
A root \(a\) in this field with \(a^{89}=x\) would be a unit of norm \(-1\) with \(1<a<x\), forcing its integral trace \(a-a^{-1}\) strictly between zero and one.
For rows \(0,3,6\), scaling entry \(f_{i+j}\) by \(x^i x^j\) gives a matrix of ones of rank one on columns \(1,\ldots,82\).
Columns \(1,85,87\) avoid the deleted residue in every row and give the scaled matrix
\[
 \begin{pmatrix}1&1&1\\1&1&x^{88}\\1&x^{88}&x^{88}\end{pmatrix}
\]
with determinant \(-(x^{88}-1)^2\ne0\).

### Determinant at all places

For \(i+j=mp+r\) with \(0\le r<p\), the entry \(x^{-m}v_r\) reduces to \(t^{-i}t^{-j}\).
This outer product identity uses \(t^p=\bar x\) even across the wrap at \(i+j=p\).
The first pivot is invertible at every prime above \(p\).
Clearing with the exact first-column ratios therefore makes each other row zero modulo the full ideal \(p\), giving a determinant divisible locally by \(p^{k-1}\).
In \(L=K(y)\), scaling by the row and column powers of \(y\) gives entries \(b_r\) and preserves every finite determinant modulus since \(y\) is a unit.

Let \(M_v\) be the maximum modulus over all of \(A\) at a place or embedding \(v\).
The finite determinant bound is \(M_v^k\) by ultrametricity, with the extra factor \(|p|_v^{k-1}\) above \(p\) where \(M_v=1\).
At an embedding, orthogonalizing the rows expresses the absolute determinant as a product of lengths each at most \(\sqrt{k}M_v\).
Above \(p\) the sum of \(\log|p|_v\) is \(-[L:\mathbb Q]\log p\).
Summing and normalizing the product formula for this nonzero determinant gives \(0\le kH+(k/2)\log k-(k-1)\log p\), proving (2).
Comparing two choices of \(y\) in a common field multiplies each coordinate by a root of unity of modulus one everywhere.

### Poles and the exact residue condition

For the application, the probability circle integral and the centered Jensen formula give the total natural logarithmic measure with \(\log|c|\) and root multiplicities.
Removing factors at zero preserves the integral, and boundary zeros have integrable logarithms and zero correction.
For the monic minimal polynomial of a nontorsion unit this gives \(\mu=d h(x)>0\) by the height normalization and the zero-height criterion.
A \(p\)th root in \(K\) would be a unit of degree \(d'\le d\) and positive measure \(d'\mu/(pd)\le\mu/p\).
At a strict record below \(\log 2\), this violates minimality even for \(d'=d\).
For a general input the nonpower hypothesis remains explicit.

A common root \(z\) of \(P,Q\) would give conjugates \(z,z^p\) of unequal heights.
Since \(z\ne0\) and \(P'(z)Q(z)\ne0\) at every root of \(P\), the coefficient at \(u^{-1}\) is \(F(z)/(zP'(z)Q(z))\).
Its required value \(1/p\) at all roots is equivalent to divisibility of \(pF-XP'Q\) by \(P\).
Clearing Laurent powers and using monic division gives the integral quotient \(R\).
Conversely, for integral \(R\), integrality of the numerator in (3) is equivalent to (9) by cancellation of \(\bar P\) in the Laurent domain, since \(\bar Q=\bar P^p\).
This gives the required coefficient at every root.

The Laurent decomposition is direct over the \(p\) residue classes, so the full section polynomial congruences together are necessary and sufficient for (9).
At \(Z=\gamma^p\) in the splitting field, every other root summand contains \(Z-\gamma^p\).
The remaining product over other roots is \(\bar P'(\gamma^p)\) because Frobenius permutes the simple roots.
For \(1\le i<p\) the section of \(-X\bar P'\bar P^{p-1}\) has value \(-\gamma^{p-i}\bar P'(\gamma^p)\).
For \(i=0\) the exponent \(p\) contributes \(Z\), giving \(-\gamma^p\bar P'(\gamma^p)\).
Thus division by \(-Z\bar P'(Z)\) gives \(\gamma^{-i}\) for every \(i\), with value one for \(i=0\).
All roots are nonzero and the divisor is a unit in the reduced algebra.
In this finite reduced algebra Frobenius is bijective and its inverse sends \(Z\) to an element taking the value \(\gamma\) at \(Z=\gamma^p\).
By squarefreeness the section identities at all roots therefore give \(t^{-i}\) and pass to \(\mathcal O_K/p\mathcal O_K\) by evaluation.
This proves integrality above \(p\) of the stated lifts and nonvanishing of every \(R_i(x)\).
The converse from evaluated residues alone would fail in any chosen class \(i\), since adding \(X^iQ\) preserves the evaluations and changes (9).
The proof uses only the forward implication at that step.

### Coefficient bounds and scope

Multiplication by the common scalar \(-xP'(x)y^{-j_0}\) sends \(b_i\) to \(\sum_{j\equiv i\bmod p}a_jy^{j-j_0}\) with exponents between zero and \(D\), including for Laurent input.
For nonempty \(A\) the finite logarithmic maxima are nonpositive by integrality.
At each embedding the maximum is at most \((\max_{i\in A} C_i)\max(1,|\sigma y|)^D\).
Averaging gives the claimed upper bound on the projective height with \(D h(y)=D\mu/(pd)=W\).

For each \(k\) let \(N\) count the indices at or above \(p^{1-1/k}/\sqrt k\) after scaling by \(e^W\).
If \(N<p/(3k^3)\), the complementary set is nonempty and its strict upper bound contradicts (2).
Equality at the threshold is counted, and an empty complementary set already gives \(N=p\).
Summing the counted terms gives \(e^W\|R\|_1\ge p^{2-1/k}/(3k^{7/2})\), as in (4).
For \(p\ge3\), \(k=\lceil2\log p\rceil\le p\), \((\log p)/k\le1/2\) and \(\log k=\log\log p+O(1)\) with absolute constants.
This gives the full-set consequence of (2) and the loss \((7/2)\log\log p+O(1)\) in (5).

The degree of \(X\bar P'\bar P^{p-1}\) is at most \(1+(d-1)+(p-1)d=pd\), even if the derivative loses degree.
Centering (9) requires at most \(pd+1\) coefficients in degrees zero through \(pd\), each of modulus at most \((p-1)/2\).
This admissible choice gives \(W\le\mu\) and cost at most \(2\log p+O_P(1)\).
Together with (5) this proves the fixed-\(P\) infimum asymptotic along the specified primes.
These primes are unbounded since the discriminant excludes finitely many primes and roots in \(K\) with distinct positive heights \(h(x)/p\) are finite in number by bounded degree and height.
The lower estimates are uniform in the allowed inputs.
Cancellation in \(F\) remains uncontrolled.

### Source evidence

I found the cited evidence sufficient for the uses above.
I accepted the inspected height and valuation conventions of Smy08 and BGH21 and the probability integral of Den09 with the root calculation from Hay59 (1.2).
The factor \(d\) in \(\mu=d h(x)\) avoids the normalization problem recorded for Den09.
The centered corollary and its boundary argument supply the needed signs and boundary case despite the display issue recorded for Hay59.
I checked the local source units at the specified editions and passages without reauditing the original publications or their proofs.
The prior reviews listed below were compared only after the mathematical checks and supply no verdict on C1036 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin and scope](../../claims/Yin_C_G1036_v2.md#origin) | I checked the stated role of deleting indices for each fixed minor size. |
| [Finding](#finding) | [Individual and joint heights](../../claims/Yin_C_G1036_v2.md#statement) | I checked the hypotheses, full ideal, order statistics, uniformity in the omitted set and independence of the root. |
| [Finding](#finding) | [Application](../../claims/Yin_C_G1036_v2.md#application) | I checked the polynomial hypotheses, pole equivalence, bounds (4) and (5), existence and fixed-input infimum. |
| [Finding](#finding) | [Ordered products](../../claims/Yin_C_G1036_v2.md#products) | I checked the label kernel, torsion exclusion, product count and averaging in (1). |
| [Finding](#finding) | [Minor](../../claims/Yin_C_G1036_v2.md#minor) | I checked all extensions of the selected row set, successive eliminations, shifted errors and the final translate count. |
| [Finding](#finding) | [Determinant](../../claims/Yin_C_G1036_v2.md#determinant) | I checked divisibility, unit scaling, local maxima and the normalized product formula in (2). |
| [Finding](#finding) | [Sections](../../claims/Yin_C_G1036_v2.md#sections) | I checked (9) in both directions and each evaluated section including residue zero. |
| [Finding](#finding) | [Length](../../claims/Yin_C_G1036_v2.md#length) | I checked scalar cancellation, Laurent span, threshold counts, logarithmic losses and the limit of the conclusion. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked the product formula and the extension rule for projective maxima. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local degree count and scalar norm identity in (16) underlying the place formulas. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | I checked the projective specialization of (1) and the finite weights under common scaling. |
| [Finding](#finding) | [C904 v274](../../claims/Yin_C_G0904_v274.md#orbit) | I checked the underlying normalization of fractional ideal orders and height in (6) and (7). |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked minimality among all positive competitors of degree at most the record degree in (9). |
| [Finding](#finding) | [C1028 v20](../../claims/Yin_C_G1028_v20.md#statement) | I checked the definition of the joint circle integral for comparison only. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked absolute height, total measure, bounded-degree finiteness and the zero-height criterion in arXiv v2, Sections 1–4, pp. 322–327. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked ideal orders, residue degrees and ramification weights in arXiv v5, Section 2, p. 4. |
| [Finding](#finding) | [Den09 U001 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and natural logarithm conventions of arXiv v1, Section 1, pp. 1–2. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction retaining the leading coefficient, multiplicities and circle zeros. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded centered Jensen formula and boundary argument in the TIFR electronic edition, Part I, Section 1.2, (1.2), pp. 3–4. |
| [Finding](#finding) | [R2875 v1](Yin_R_G2875_v1.md#finding) | I compared the finding on extension weights and the scalar product formula for C904 v313. |
| [Finding](#finding) | [R2203 v1](Yin_R_G2203_v1.md#finding) | I compared the local degree and norm calculation for C904 v275 at (16). |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I compared the record minimum and degree-preserving power comparison for C933 v35. |
