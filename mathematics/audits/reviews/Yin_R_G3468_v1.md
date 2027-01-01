---
author: Yin
---

# Independent review of consecutive Vandermonde bases and the discriminant deficit in C933 v253

## Finding

I found no mathematical gap in (1)–(8) of [C933 v253](../../claims/Yin_C_G0933_v253.md#statement) under the stated hypotheses.
The nonzero node assumption runs through (4).
The separate argument at zero proves (6) even there.
The result for selected powers gives a necessary cost for a large mean discriminant and leaves the existence of such a selection open.

I completed this intermediate review at 2027-01-01T21:45 UTC for Sheng Yin as a delegated Codex reviewer in a fresh isolated context.
I had no role in developing or repairing the proof.
I read the entire working candidate with SHA-256 `6CA966374F2248BC24DA992B6EE9CBC789C3E9ABC6FB65C0663785C35C5EE33A`, including its comparisons, examples and limits.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories and selectors withheld.
The proof of norm descent was already available in C933 v35.
I then compared the fixed decisions, relevant review scopes, the retained norm proof in C231 and the local source evidence with the uses below.
I received no prior verdict on this candidate, proposer dialogue or defense.
This review makes no Claim assessment or Task decision.

### Disjoint minors and rank

Expansion along the chosen identity columns counts each positional basis exactly once by its two index sets.
For fixed \(H=V\cap J\), full column rank first gives \(T\) from \(A_{S,H}\) and then \(U'\) from \(B_{U,T}\).
These choices need no information about the independent membership bits on \(U\), even if \(S\) meets \(U\) or \(V\).
After exposing \(G=U'\setminus J\), the rows on \(T'\) remain independent on \(H\).
A vector in the column span of \(A_{*,J}\) supported on \(T'\) maps under \(B\) to a vector supported on \(J\).
Its zero coordinates on \(G\) force the original vector to vanish by invertibility of \(B_{G,T'}\).
Thus the complementary rows span and can complete every subset of \(T'\) with its intersection unchanged.
The two successive expectations of \(2^{|G|}\) give \((3/2)^{|H|}\) and \((5/4)^r\).

In the elimination, the three correction terms in \(XY\) vanish because the corresponding blocks of \(BA\) have disjoint row and column labels.
For \(a\notin S\) the last pivots of the two enlarged minors are exactly \(X_{i,a}\) and \(Y_{a,j}\).
The new disjointness condition requires \(i\ne j\) in \(L\) and imposes no extra restriction on \(a\).
Maximality therefore proves (9) term by term, avoiding any inference from cancellation in an off-diagonal sum.
Each diagonal sum is one, so some term is nonzero even in positive characteristic.
Its row of \(Y\) is supported exactly at the chosen index, forcing distinct pivot rows for distinct indices.
The completion sends \(U\) to \(S\) and \(V\) to \(R\), leaving on rows \(S,T\) and columns \(V,L\) a block with invertible corner \(A_{S,V}\) and zero Schur complement.
Restoring \(r\) rows and \(r\) columns costs at most \(2r\) beyond rank \(r\).
For \(r=0\) the pivots already give a monomial matrix, and for empty \(L\) only the corner remains in the restriction.

An invertible \(A_{I,J}\) loses at most \(t\) in rank on replacing it by \(M_{I,J}\), so at most \(t\) positions in \(\pi(J)\) need exchanging.
For \(p=t/k>0\), bounding the binomial tail by \(p^{-t}(1+p)^k\) before squaring costs at most \(2kp(1-\log p)\) in the logarithm.
This is \(o(k)\) for \(p\to0\), and the sum equals one at \(t=0\).
The lower bound and \(t\le3r\) give the converse.
As a sharpness check, the matrix \(\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)\) has \(U=\{0\},V=\{1\},S=\{0\}\), hence \(r=1\), and exactly \(1+3+1=5\) bases.
I also searched for violations of (1) over the binary field in sizes two through four by enumerating the invertible matrices, testing the minors of each matrix and its inverse and minimizing over permutations.
I found none among \(6+168+20160\) matrices.
This finite check is supplementary.

### Consecutive windows and powers

The Vandermonde determinant has the stated sign by its leading alternating monomial.
For nonzero nodes \(C\) is invertible, \(A=C^k\), and the initial replacement of length \(n\) gives the interval from \(n\) through \(k+n-1\).
Thus every initial principal block in (10) is invertible before making the rank approximation.
For \(s=k-n\), at least \(n-t\) input indices and their images stay in range after shifting.
Commutation of \(C^s\) with \(A\) bounds the commutator rank by \(2t\), and on the retained columns the difference is exactly \(c_{i+s}e_{\pi(i+s)}-c_i e_{\pi(i)+s}\).
The two injective row assignments give at most two entries per row.
A row basis of size at most \(2t\) covers all nonzero columns since a coordinate vanishing on the basis vanishes on the whole row space.
This accounts for at most \(4t\) further losses for each \(s\).
Summing the positive parts of \(n-5t\) counts each agreeing pair at most once and yields (11).

For either sign of \(h\) the valid shift acts as \(C^h e_i=e_{i+h}\), by the evaluation formula and invertibility.
Restriction to one class gives kernel dimension at least \(b_\nu-t\), and conjugation by \(W\) counts precisely the roots with \(z_i^{k-h}=c\).
The exponent lies between one and \(2k-1\).
For \(k>5t\), dividing the doubled pair count by \(k\) and adding one gives \(b_*\ge k-10t+(25t^2+5t)/k\).
For \(k\le5t\) the weaker bound \(k-10t\) is automatic.
The class fits into \(k-|h|\) positions, which gives the error \(10t\) for the exponent and \(11t\) for the multiplicity.
Conversely \(\lambda C^{k-m}\) differs from a monomial completion in at most \(|k-m|\) columns, and its difference from \(A\) has rank exactly \(k-b(m,\lambda)\).
These estimates prove both directions of (3) with choices depending on the list.

Distinct powers give \(b_\nu\le t+1\), so twice the count in (11) is at most \(kt\).
At \(t=0\) this is impossible for \(k\ge2\).
If \(k>8t>0\), integrality gives \(k-5t-1\ge3t\) and \(k-5t>3k/8\), making their product greater than \(kt\).
Thus \(k\le8t\le24r\), as required for (4).
As a boundary test, the \(k\)-th roots of unity together give \(A=I_k\), \(N=2^k\) and zero deficit, showing the need for the power condition.

### Embedding averages and the cost of the determinant

Removing zero roots preserves the circle integral.
Jensen's interior corrections cancel the negative logarithms of root moduli, retain \(\log|a|\) and allow integrable zeros on the circle.
Each embedding extends with multiplicity equal to the relative degree by separability at each adjunction.
For an algebraic integer this gives \(h(y)=m(P_y)/d_y\) and for \(y\ne0\) the mean log modulus is \(\log|P_y(0)|/d_y\).
The latter is nonnegative and vanishes on units.
The list of additive generators of the ring includes one, so the multiplication matrix has a nonzero eigenvector even if the generators are dependent.
Consequently monic remainders and their minors are integral over the integers.

I checked (14) by taking determinants after evaluation at the nodes.
The squared modulus of the square Vandermonde determinant is the absolute discriminant, and injectivity preserves the set of nonzero remainder minors at every embedding.
Expansion of the Gram determinant pairs each selected minor with its complex conjugate.
Dividing the positive summands by their mean and applying \(\log u\le u-1\) gives the arithmetic and geometric mean step with coefficient \(2/N(z)\) on the sum of log moduli.
Each such mean log modulus is nonnegative by (13).
The upper bound uses squared row lengths after orthogonal projection, bounded by \(2k\max(1,|\sigma z_i|)^{4k-2}\).
Thus the lower term \(\log N(z)\) meets the upper term \(k\log(2k)\), giving exactly \(k^{-1}\log(N(z)/2^k)\) in the deficit and the loss \((4-2/k)H(z)\).
This proves (5) without any assumption of invariance of the list.

For \(0,1\) only the three pairs containing the first column are bases, which would violate (4) if zero were admitted there.
For \(k\ge3\), deleting zero shortens the required range to \(2k-3\).
Restoring its squared differences costs at most \(2H(z)\), bringing the total loss in \(kE(z)\) to at most \((4k-4)H(z)\).
The change of degree contributes at least \(\log k>\delta\).
For \(k=2\) the direct lower bound \(\log 2-H(z)\) suffices.
This proves (6) in both cases and gives the stated half gap and lower limit since the height coefficient is at most four.

### Strict records and the example

The definition in C933 v35 minimizes over all integer competitors of bounded degree, including constants.
Below \(\log 2\), a strict decrease forces unit extreme coefficients after removal of any sign, since a zero root could be dropped and the absolute constant coefficient is bounded by the multiplicative measure.
Additivity rules out reducibility, and the strict Smyth threshold eventually gives reciprocity.
For any positive integer \(n\), a proper inclusion \(L=\mathbb Q(x^n)\subsetneq K=\mathbb Q(x)\) would give a lower-degree unit \(\gamma=\mathrm N_{K/L}x\).
All extensions of each embedding of \(L\) agree on the modulus of \(x\), so \(m(P)=[L:\mathbb Q(\gamma)]m(P_\gamma)\).
Even equality of the two measures contradicts the strict decrease.
This excludes every degree drop on each sufficiently late record at once.
Taking \(n=qm\) separates every selected pair, and \(H=qk\mu/d\) yields (7).
At the indicated floor one has \(q\mu\ge\delta d/(4k-2)>\delta/4\) because \(k\le d\).
The loss tends to zero if \(qk\mu/d\to0\).

For \(n=k^2\) the translate reduces modulo two to \(X^{2n}\) and its constant coefficient is \(-2\).
The monic factor argument at two proves irreducibility.
The \(n\) exterior roots give total measure \(\log\gamma\), so the selected conjugates have height sum \(\log\gamma/(2k)\).
The modulus ratio \(\alpha^{2j}\) excludes parallel columns and every window is invertible.
After scaling, the last coordinate of \(v_{k+j}-v_j\) divided by that of \(\sum_{\ell=0}^{k-1}v_\ell\) is \((b-1)b^j\).
The resulting rank-one perturbation has principal minors at least \(b^k\), single exchanges of modulus \((1-b)b^j\), and all larger exchanges singular.
The count is \(2^k+k(k-1)2^{k-2}\), including six at \(k=2\).
At \(k\ge4\) the first \(k-1\) nodes collide at exponent \(k\).
The full polynomial loses degree at exponent \(n\) for every \(k\).

The field of the chosen nodes contains \(\alpha\) through the last node and then contains \(\zeta\).
Scaling by the unit \(\alpha^{-1}\) changes the mean log discriminant by zero.
Removing the root \(1\) from the \(k\)-th roots of unity divides \(k^k\) by \(k^2\), and the remaining cross differences with \(b\) are nonzero algebraic integers.
This gives \(E\le2\log(k)/k\), while (5) gives \(E\ge-(4-2/k)H\).
Both bounds tend to zero.
The example keeps positive total measure fixed.
For the comparison in C933 v245, Galois invariance gives a monic squarefree integer polynomial on the nontorsion units, and its ordered product is the absolute discriminant.
Its divergence result concerns precisely that class.
The counting term alone is at most \(\log 2\) because there are at most \(4^k\) positional choices.

### Sources and limits of reliance

I found the cited source identifications and applicability adequate at the scopes below.
I used the local inspections for the indicated editions and did not re-audit the original source proofs.
I accept the centered Jensen formula, the monic rational factor property and the strict nonreciprocal bound at their recorded scopes.
The circle normalization comes from Den09 and the explicit root calculation uses Hay59.
The degree divisor in the height comes from equal embedding counts and agrees with Smy08.
The monic Eisenstein argument, ordinary Vandermonde determinant, complex minor expansion and positive definite Gram estimate are also justified directly in the candidate.
I checked the comparison statements and the specific uses of earlier project results without extending earlier reviews to the new argument.
The mathematical prefixes of C933 v35 and v245 with one terminal line feed match the digests in R1890 and R2921 respectively.
The norm calculation above is independent of the self-review in R515.
No moment, projection or equal-minor hypothesis enters the new estimate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v253 context](../../claims/Yin_C_G0933_v253.md#origin) | I distinguished the motivating comparisons from the hypotheses of the estimate. |
| [Finding](#finding) | [C933 v253 statement](../../claims/Yin_C_G0933_v253.md#statement) | I checked all hypotheses, (1) through (8), the two equivalences, costs and limiting assertions. |
| [Finding](#finding) | [Row bases](../../claims/Yin_C_G0933_v253.md#count) | I checked positional counting, conditional independence and extension by complementary rows. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_G0933_v253.md#rank) | I checked disjoint enlargement, the diagonal pivots, the completion and the rank bound including empty blocks. |
| [Finding](#finding) | [Upper count](../../claims/Yin_C_G0933_v253.md#upper) | I checked the exchange bound and its logarithm at zero and sublinear rank. |
| [Finding](#finding) | [Windows](../../claims/Yin_C_G0933_v253.md#windows) | I checked the determinant, invertible shifts and initial principal blocks in (10). |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0933_v253.md#shift) | I checked the retained commutators, row supports and the pair count in (11). |
| [Finding](#finding) | [Common powers](../../claims/Yin_C_G0933_v253.md#powers) | I checked (12), both displacement signs, the converse completion and the constants in (2) through (4). |
| [Finding](#finding) | [Heights](../../claims/Yin_C_G0933_v253.md#heights) | I checked Jensen corrections, embedding counts, integrality and the sign in (13). |
| [Finding](#finding) | [Gram determinant](../../claims/Yin_C_G0933_v253.md#volume) | I checked monic division, (14), (15), the two logarithmic estimates and the cost in (5). |
| [Finding](#finding) | [Zero node](../../claims/Yin_C_G0933_v253.md#zero) | I checked the three bases, the shortened power interval, the extra differences and degree two. |
| [Finding](#finding) | [Record application](../../claims/Yin_C_G0933_v253.md#records) | I checked simultaneous separation, the total height and the strict floor consequence of (7). |
| [Finding](#finding) | [Fixed measure example](../../claims/Yin_C_G0933_v253.md#example) | I checked the translate, conjugates, simplicity, every minor type, unit scaling and both limiting bounds. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v253.md#limits) | I checked the comparison class and the ceiling on the contribution of the count. |
| [Finding](#finding) | [S104](../../strategies/Yin_S_G0104.md#moments) | The question about varying supports supplies context only. |
| [Finding](#finding) | [S41](../../strategies/Yin_S_G0041.md#principal) | The construction over a varying field motivates the question without imposing extra assumptions. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the scope of the unchanged objective only. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the result with the unrestricted total measure including leading coefficients and multiplicities. |
| [Finding](#finding) | [C958 v6](../../claims/Yin_C_G0958_v6.md#statement) | I checked the equal absolute determinant hypothesis in the orbit comparison. |
| [Finding](#finding) | [C904 v288 setup](../../claims/Yin_C_G0904_v288.md#statement) | I checked the projection and the meaning of the finite contribution. |
| [Finding](#finding) | [C904 v288 corollary](../../claims/Yin_C_G0904_v288.md#corollary) | I checked the comparison with the finite cost on distinct conjugates. |
| [Finding](#finding) | [C933 v234](../../claims/Yin_C_G0933_v234.md#statement) | I checked the uniform embedding average and the actual degree in the relative deficit. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked multiplicity of extension of complex embeddings under finite extension. |
| [Finding](#finding) | [C904 v331](../../claims/Yin_C_G0904_v331.md#hankel) | I checked the evaluation identity leading to (9) at width twice the degree. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), unit and irreducibility reductions, reciprocity and the degree of every positive power. |
| [Finding](#finding) | [C933 v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked the argument selected for strict records and the corresponding review. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I verified coverage of the v35 record argument including equality in the norm comparison. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#statement) | I checked the degree and measure formulas of part D used in v35. |
| [Finding](#finding) | [C231 v1 descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17) through (19) at a degree drop and the multiplicity over the norm field. |
| [Finding](#finding) | [C231 v1 selection](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | I checked the selection of the retained norm proof and its review relationship. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the self-review scope on the norm calculation. |
| [Finding](#finding) | [C933 v245](../../claims/Yin_C_G0933_v245.md#statement) | I checked the divergence comparison only for invariant sets of nontorsion units. |
| [Finding](#finding) | [C933 v245 selection](../../claims/Yin_C_G0933_v245.md#decision-all-squarefree-nontorsion) | I checked the selection for squarefree products and the review locator. |
| [Finding](#finding) | [R2921](Yin_R_G2921_v1.md#finding) | I checked coverage of the invariant set bound cited for comparison. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the recorded conventions from Sections 1–4 of math/0701397v2 for total logarithmic measure and absolute height. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the monic specialization of the polynomial discriminant in Section 9. |
| [Finding](#finding) | [Mat96 U001](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I checked the recorded formula of Lemma 4 on page 417 of the Russian edition at multiplicities one. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the recorded Haar probability convention from pages 1–2 of 0905.0604v1. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the attribution and derivation of the one-variable root sum. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded centered formula (1.2) from pages 3–4 of the TIFR edition including boundary zeros. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked the recorded statements of Theorem 2.1 for monic factors and Theorem 4.1 for the monic translate at two. |
| [Finding](#finding) | [Kni14](../literature/Kni14/readme.md#edition) | I checked the transpose convention of (1) and Corollary 8 in 1306.0062v3 and the conjugation needed here. |
| [Finding](#finding) | [Nay18](../literature/Nay18/readme.md#edition) | I checked the positive definite singleton block case of Theorem 1.1 in 1704.05421v2. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the recorded strict multiplicative threshold from page 169 for the monic irreducible record. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection scope on pages 169–175 for the reciprocity input in v35. |
| [Finding](#finding) | [Smy71 applicability](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the excluded endpoints and the unit reduction in this application. |
