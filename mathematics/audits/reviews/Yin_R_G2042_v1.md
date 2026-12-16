---
author: Yin
---

# Independent review of forced multiplicities in short multiples of an annular polynomial

<a id="finding"></a>
## Whole-proof finding on C147 v228

At 2026-12-16T03:58 UTC I found the full [statement and argument of C147 v228](../../claims/Yin_C_G0147_v228.md#statement), estimates (1)–(6) and the stated limitations mathematically supported.
The short multiple exists unconditionally under the annular hypotheses.
The lower bound on multiplicity assumes the specified resultant threshold, and the negligible removal estimate assumes sublinear multiplicity at fixed \(F\).
Neither hypothesis is established for a new family here.

I reviewed for Yin as a separate Codex agent outside proof development and repair, with no collaborator dialogue.
I verified the supplied working-file SHA-256 `7CAC5695BD39B2A3FEBE02772970B305FF6B797E5C3992406AAD187DC7C864FD` before inspection.
This finding covers lines 1–223 before any subsequent decision append.
I received the fixed input and the requested checks, read the applicable rules and Task scope, then examined the claim, its mathematical inputs and the source conventions.
I formed my first findings before consulting the earlier Claim assessments and review conclusions on those inputs.
I then compared the applicable findings and bindings and checked the primary passages specified below.
I found no project erratum on these inputs.
This review makes no Claim or Task decision.

### The determinant and the length bound

The last \(n\) rows of \(B\) form a triangular block with unit diagonal by monicity of \(Q\), and separability gives an invertible first block of \(W\).
Thus the columns of \(B\) span the complex kernel of \(W\) by dimension and \(WB=0\).
For a right inverse \(S\), the selector identity gives
\[
 |\det B_J|=|\det[S\ B]|\,|\det W_{:,J^c}|
\]
even at vanishing minors.
For the last \(n\) rows the complementary determinant is a Vandermonde of modulus \(\sqrt{|\operatorname{disc}Q|}\), including the empty product for \(n=1\).
Consequently \(|\det[S\ B]|^2=1/|\operatorname{disc}Q|\).
Complementation permutes the index sets, so Cauchy–Binet with \(\overline X,X\) for \(X=B,W^*\) gives exactly (5).
Since \(B\) is real, its Gram determinant is the square of the covolume in its real \(n\)-dimensional span.

Multiplication by \(Q'\) modulo the monic \(Q\) gives the nonzero integral discriminant up to sign.
The positive definite \(WW^*\) admits the diagonal product bound.
Summing the squared moduli in each row backwards gives ratio \(|\gamma_i|^{-2}<e^{-2/d}\), and taking the square root gives the exponent \(2n-1\) on each \(|\gamma_i|\).
The half cube has volume \(2^n\) in lattice coordinates, so overlap modulo the unit lattice gives a nonzero difference in the original cube.
Its integral coordinates in the column basis give \(C\) of degree below \(n\).
The Euclidean bound \(2\sqrt n\,V^{1/n}\) incurs a factor \(\sqrt{2n}\) in the ambient coefficient norm.
This gives (1) with the displayed \(E_d(n)\), since \(m(Q)=\sum_i\log|\gamma_i|<2n/d\).
For fixed \(F\), \(dE_d(n)/n\to0\) independently of \(Q\).

### The quantitative obstruction

A common root would force the irreducibles to coincide, impossible by inversion of roots of \(F\) and the strict inner radius for \(Q\).
Monic division gives an integral \(D\) with \(F\nmid D\) and \(kd\le\deg C<n\).
At each simple root \(\alpha\) of \(F\) the first nonzero Taylor coefficient of \(P\) is \(F'(\alpha)^k Q(\alpha)D(\alpha)\) at order \(k\), with no factorial.
The product in modulus is \(|\operatorname{disc}F|^k e^{nR}|\operatorname{Res}(F,D)|\).
The last factor is at least one by the integral multiplication matrix and nonvanishing at every conjugate, also for constant \(D\).
The coefficient bound uses \(j<2n\) and \(j-k\le 2n-k\), so multiplying over the roots gives exactly (6).

For \(k>0\), the indicated binomial term bounds \(\binom{2n}{k}\) by \((2en/k)^k\).
After division by \(n\) the combined binomial and discriminant contribution is at most
\[
 s\log(2e/s)+s\bigl(\log d-d^{-1}\log|\operatorname{disc}F|\bigr).
\]
Replacing the parenthesis by its positive part and dropping \(-km(F)/n\) gives (2).
For \(k=0\) both contributions vanish.
On \(0\le s\le1\) the continuous extension of \(s\log(2e/s)\) increases to \(1+\log 2\).
Thus along every sequence in (3),
\[
 s\Delta_F\ge 10+\eta-(9+\log 2+o_F(1))
             =\eta+1-\log 2-o_F(1).
\]
The fixed positive margin gives the full eventual bound \(k\ge\eta n/(d\Delta_F)\) when \(\Delta_F>0\).
If \(\Delta_F=0\), choosing a multiplier from (1) at each degree contradicts this lower bound on \(s\Delta_F\) without dividing by zero.

### Removal and scope

For a factor \((x-\alpha)^k\) in degree \(N\), only inverse coefficients through \(N-k\) enter the quotient.
For \(|\alpha|\ge1\) their moduli are bounded by \(\binom{k+j-1}{j}\) even on the unit circle, since the inversion is formal.
For \(|\alpha|<1\) reversal preserves the norm and supplies the same bound with the factor \(|\alpha|^j\).
The sum is bounded by \(\binom Nk\) by Pascal's identity.
Every intermediate degree stays below \(2n\), so the \(d\) divisions give (4), with equality for \(k=0\).
For \(u=k/n>0\) the extra logarithmic cost divided by \(n/d\) is at most \(d^2u\log(2e/u)\), tending to zero for fixed \(d\) and \(u\to0\).
This preserves the same sequence and gives no such guarantee at linear multiplicity or uniformly in growing \(d\).

The coefficients in degrees \(1,\ldots,g\) read off the \(g\) perturbation coordinates of C910 v16 directly.
The proof uses the actual integral quotient and its norm, with no reconstruction from two scalar data and no use of power preservation.
Interchanging the monic inputs preserves the absolute resultant, so \(R=n^{-1}\sum_i\log|F(\gamma_i)|\) is at most the logarithm of the maximum of \(|F|\) on the closed annulus.
The threshold in (3) therefore asserts no attainment.
For the proposed avoiding multiplier, evaluation with degree at most \((1+A)n\) gives \(R\le B+(1+A)m(F)\).
To negate the construction one needs, for each \(A,B>0\), some fixed \(F\) and arbitrarily large degrees with an admissible \(Q\) for which every nonzero avoiding multiplier of degree at most \(An\) exceeds the cost bound.
Exceeding every constant bound on \(R\) at arbitrarily large degrees for some \(F\) depending on the bound would suffice, since \(m(F)<2\).
The implication supplies no converse, and isolated degrees can be absorbed into \(N(F)\).
Failure of the construction alone settles neither alternative of the unrestricted Lehmer contract.

### Source and dependency checks

I checked the selector and strict volume arguments anew for these matrices and this lattice.
The earlier findings apply only to their indicated inputs.
The class in v225 is used as stated, while its optimization and omitted test supply motivation only.
No argument from v226 is needed.
I accepted the cited elementary source statements at the indicated scope, reusing Den09, Smy08 and Mat96 source inspections and directly checking the retained Kni14, Nay18, Fuk19 and Mil22 passages.
Fuk19 and Mil22 give attribution for the strict volume argument and the product identities also verified locally.
I found no unresolved source use or missing attribution for the reviewed steps.
I did not undertake a general audit of the external proofs or a proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C147 v228 statement](../../claims/Yin_C_G0147_v228.md#statement) | All hypotheses, definitions, constants, quantifiers and conclusions (1)–(4). |
| [Finding](#finding) | [Provenance](../../claims/Yin_C_G0147_v228.md#origin) | The motivating question and the distinction between motivation and logical inputs. |
| [Finding](#finding) | [Covolume](../../claims/Yin_C_G0147_v228.md#proof) | Complementary minors, (5), row estimate, real volume, coefficient norm and (1), including degree one. |
| [Finding](#finding) | [Multiplicity](../../claims/Yin_C_G0147_v228.md#multiplicity) | Nonzero divided derivatives, both products in (6), (2)–(3), zero multiplicity, exact margin and zero discriminant difference. |
| [Finding](#finding) | [Removal](../../claims/Yin_C_G0147_v228.md#removal) | Both inversions, norm and degree control at every division, (4) and the fixed-degree limit. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0147_v228.md#limits) | Arithmetic input, annulus maximum, conditional bound, quantifier order and limits of the obstruction. |
| [Finding](#finding) | [C147 v224 minors](../../claims/Yin_C_G0147_v224.md#proof) | Right inverse and selector argument in (5) only, with the normalization recomputed for the evaluation matrix. |
| [Finding](#finding) | [C147 v224 volume](../../claims/Yin_C_G0147_v224.md#convex) | Strict half-body overlap on the unit lattice after the change of coordinates. |
| [Finding](#finding) | [C147 v225 class](../../claims/Yin_C_G0147_v225.md#criterion) | Monicity, irreducibility, reciprocity, degree preservation and the half-open interval for total measure. |
| [Finding](#finding) | [C147 v225 cost](../../claims/Yin_C_G0147_v225.md#cost) | The exceptional factor in the admissible triples as motivation only. |
| [Finding](#finding) | [C147 v225 weights](../../claims/Yin_C_G0147_v225.md#weights) | Which lower test omits multiples of the prescribed factor, without invoking duality. |
| [Finding](#finding) | [C926 v12](../../claims/Yin_C_G0926_v12.md#discriminant-error) | Definition of the total positive difference and its division by \(d\) here. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#observations) | Perturbation basis and rank of the full lower half of the variable coefficients. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | One-variable total logarithm with leading coefficient and multiplicities, including circle zeros. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Polynomial discriminant with squared unordered differences for degree at least two. |
| [Finding](#finding) | [Mat96 U001](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | Printed pp. 416–417, divided derivatives and Lemma 4 with all multiplicities one. |
| [Finding](#finding) | [Kni14 edition](../literature/Kni14/readme.md#edition) | Identification of arXiv:1306.0062v3 and the transpose convention. |
| [Finding](#finding) | [Kni14 p. 1](../../literature/pdf/Kni14--arxiv-v3.pdf#page=1) | Equation (1) for the two tall matrices with the first factor conjugated. |
| [Finding](#finding) | [Nay18 edition](../literature/Nay18/readme.md#edition) | Identification of arXiv:1704.05421v2. |
| [Finding](#finding) | [Nay18 pp. 1–2](../../literature/pdf/Nay18--1704.05421v2.pdf#page=2) | Theorem 1.1 at singleton principal blocks of the positive definite complex Gram matrix. |
| [Finding](#finding) | [Fuk19 edition](../literature/Fuk19/readme.md#edition) | Spring 2019 Math 195 notes, section 1.3. |
| [Finding](#finding) | [Fuk19 pp. 10–11](../../literature/pdf/Fuk19.pdf#page=14) | Theorems 1.3.1–1.3.2 at strict volume for the transformed symmetric cube. |
| [Finding](#finding) | [Mil22 edition](../literature/Mil22/readme.md#editions) | Kea Books edition and printed page correspondence. |
| [Finding](#finding) | [Mil22 pp. 72–73](../../literature/pdf/Mil22.pdf#page=82) | Propositions 4.35(a)–(b) and 4.36 on swapping inputs, the monic product and the derivative resultant. |
| [Finding](#finding) | [R1984](Yin_R_G1984_v1.md#finding) | Prior coverage of the v224 minor and strict volume arguments only. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Earlier v225 class, asymmetric tests and coefficient observation at their reviewed scope. |
| [Finding](#finding) | [R1625](Yin_R_G1625_v1.md#finding) | Earlier C926 v12 discriminant and total measure conventions only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Earlier C910 v16 observation space, prefix coordinates and rank threshold. |
| [Finding](#finding) | [R1645 source passage](Yin_R_G1645_v1.md#source-completeness-and-prior-evidence) | Earlier Kni14 v3 transpose check only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected individual scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original polynomial question and criteria distinguishing an obstruction from resolution. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted total measure alternatives for scope comparison only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | The 16 December 2026 allocation and full arithmetic observation requirement as context only. |
