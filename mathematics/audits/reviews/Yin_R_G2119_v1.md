---
author: Yin
---

# Independent review of factor isolation and rational expressions in balanced returns

## Finding

At 2026-12-26T04:42 UTC I found both theorems and the application to the auxiliary polynomials in [C933 v104](../../claims/Yin_C_G0933_v104.md#statement) supported at their stated scope.
I found no mathematical gap in (1)–(14).
I reviewed the entire working candidate with SHA-256 `5C406BEA3C8F1CC64D0F30E2A122F616C8A9191958421D42E902F90A24425B48`.
The first theorem recovers the common nontorsion factor on the indicated sequences.
The second gives lower bounds on presentation length for each allowed list fixed before sampling.
This is an intermediate proof review and supplies no completion finding for G0001.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh context and took no part in developing or repairing the proof.
I received the fixed input, review scope, human requirements and startup information, including notice that the Mil22 inspection was available.
I formed my initial findings from the candidate and the mathematical statements and arguments of its inputs before consulting their decisions, source inspection accounts or earlier review findings.
I used no development dialogue, author defense or prior verdict on this candidate.

### Records and the conditional law

For \(A=a\prod_j(X-\alpha_j)\) I used \(m(A)=\log|a|+\sum_j\log^+|\alpha_j|\), with multiplicities and \(\log^+0=0\).
Passing from primitive to arbitrary nonzero integer polynomials does not change the question of failure of the gap, since nonunit content costs at least \(\log 2\).
Finiteness at bounded degree below this ceiling forces the first attaining degree \(d\) to tend to infinity when the minima tend to zero.
At that degree a strict decrease gives irreducibility by additivity and the unit conditions by the leading and constant coefficients, after excluding a removable zero root.
The strict reciprocity threshold in v35 applies eventually.
Voutier's Corollary 2 gives the lower bound in the candidate at degree \(d\), hence also at any larger bound \(D\) with the same minimum.

For \(D_j=D_0^{4^j}\) the lower bound is at least \(2\cdot64^{-j}/\log^3(3D_0)\).
Eventual decreases by a factor exceeding \(128\) at every fourth power contradict this estimate.
Passing from a successful \(D\) to the first attaining \(d\le D\) increases or preserves the minimum at the fourth power.
For **any** sequence in (2), the ratio in (7) is at most \(\log(2d)\log^3(3d)/(2d)\), which tends to zero.

For either theorem \(P(1)\ne0\) eventually by irreducibility and positive measure.
Equality of the two bit sums at \(1\) and modulo \(P\) gives precisely (1), since \(W=PF\) and \(W(1)=0\) imply \(F(1)=0\).
Monic division is integral.
The support estimate in v101 includes the \(n+1\) possible weights and the exponent \((n-1)\mu\).
The reciprocal support size bounds the collision probability from below by Cauchy–Schwarz.
The largest unconditioned word mass is \(2^{-n}\), since each difference digit has maximum mass \(1/2\) at zero.
Dividing this by the lower bound (8) adds \((n-1)\mu+d\log(4n)+\log(n+1)=o(n)\) to its logarithm on both sequences.

For (10) the intersection of (1) with divisibility by \(PQ\) is contained in the unconditioned collision modulo \(PQ\).
The sum of squared residue masses is at most the largest mass.
Theorem 1 of v62 applies to the whole monic modulus, including \(P^2\), on the mask \(\{0,\ldots,n-1\}\).
Its even series gives \(g(\sqrt p)\ge p/2\).
For \(t=129\mu/128\), monotonicity in \(m(PQ)\ge t\) bounds the conditional log probability above by
\[
 -n(1-e^{-2t})/2+(n-1)\mu+d\log(4n)+\log(n+1)
 \le -n\mu/128+O(n\mu^2)+o(n\mu).
\]
This gives (10) uniformly even for large \(m(Q)\).
The choice \(Q=P\) includes the zero word.

### Free exponents and the number of draws

Removing the initial power of \(X\) from a nonzero signed word leaves both end coefficients of modulus one.
The polynomial and its reverse show that every remaining root is a unit with all conjugate moduli in \([1/2,2]\).
The same bounds hold for the record roots.
The compositum has degree at most \(n^{d+s}\) by successive adjunction.
Every nontorsion unit \(z\) has degree \(e\ge2\) since the only rational units are \(\pm1\).
Extending embeddings gives the lower bound \(m(z)/e\) for the sup norm of its logarithm vector.
Corollary 2 applied to quotients of units therefore separates distinct vectors by at least \(\delta\) and shows that the kernel consists of torsion.

A violation of (3) retains a nonzero extra coefficient after expressing the record vectors in a real basis chosen from them.
In the resulting span of dimension \(r<k\), volume comparison uses the norm restricted to this span.
The number of separated sums is at most
\[
 (1+2kH/\delta)^r\le (3kH/\delta)^{k-1}<H^k .
\]
Two equal sums give an integral relation with coefficients of modulus at most \(H\).
It must involve an extra vector because the retained record vectors are independent.
The new product has zero log vector, so it is a root of unity in the same field.
Its order \(l\) satisfies \(l\le2\varphi(l)^2\le2D_K^2\), since only the exact prime power \(2\) contributes a factor below one to \(\varphi(l)^2/l\).
This bounds a witness even when the original exponents and torsion multiplier were chosen after sampling.

Before exposing any word, replace \(k\) and \(D_K\) in the formula for \(H\) by their upper bounds \(2d\) and \(n^{2d}\).
Then \(\log H=O(d^2\log(2d))\).
For each ordered tuple of distinct draw indices, sum over all possible positions of a nonzero extra coefficient.
For one fixed position, expose only the other draws and use all exponent lists, padding omitted record entries with zeros.
The remaining root has at most
\[
 n^{s-1}(2H+1)^{2d}(2n^{4d})^2H
\]
possibilities, including the count over all allowed orders.
Negative powers give the same count by inversion.
One may discard impossible candidates, in particular nonunits, torsion and roots of \(P\).
A surviving root that occurs has a monic minimal polynomial of positive measure and degree below \(n\), distinct from \(P\), so its occurrence forces the product divisibility in (10).

There is no conditioning on success of the other conclusions or on which position works.
The remaining draw still has its original conditional law.
Summing (10) over the \(M\) tests for \(P^2\) and the lists (11) for at most \(d^2M^d\) choices of indices and position gives a total failure probability at most
\[
 \exp\big((-15/4096+o(1))n\mu\big)
\]
since \(d\log M\le n\mu/4096\) and (7) absorbs (11).
This tends to zero.

For positive integer powers a common root involving any extra root contradicts (3) with one or two draw indices.
Equality of two powered record roots forces \(h\mu/d=l\mu/d\) by averaging \(\log^+|\cdot|\) over all embeddings of the splitting field.
For \(E=\mathbb Q(\alpha)\) and \(F=\mathbb Q(\alpha^h)\), all extensions of a given embedding of \(F\) have the same modulus on \(\alpha\).
Thus \(\gamma=\mathrm N_{E/F}\alpha\) satisfies \(m(\gamma)=\mu/[F:\mathbb Q(\gamma)]\).
If \(F\ne E\), this gives a lower-degree unit with positive measure at most \(\mu\), contradicting strict minimality.
Thus the record roots stay distinct and occur once in each powered list on the stated event.
This establishes (4) simultaneously, with no union bound over powers and no assertion of independence between two extra roots of one word.

### Reconstruction without a degree bound in \(X\)

Distinct word values in \(\mathbb Q(X)\) have nonnegative order and differences of order at most \(n-1\).
We can take \(D\) integral by rounding a degree bound down, which only strengthens (5).
Each Lagrange basis polynomial at \(D+1\) such nodes loses at most \(D(n-1)\) in coefficient order.
This proves (12), including zeros of the polynomial, and tensoring the basis loses at most \(2Dn\) on a square.
The cross difference \(T\) is nonzero by formal nonconstancy and has degree at most \(D\) in each of its two variables.

The at most \(D\) exceptional inputs for \(Q\) include every word value at which the presented denominator vanishes.
For any two remaining inputs the denominator orders sum to a number in \([2a,2a+2Dn]\).
The upper endpoint gives the common lower bound \(m\) for the order of every output difference.
If \(D+1\) inputs had identical windows relative to the same reference, all pair differences would have order at least \(m+4Dn+1\).
The lower endpoint then gives order at least \(b+2Dn+1\) for \(T\) on the entire square, including its zero diagonal.
Interpolation would raise every coefficient order above \(b\).
Including the last exponent in the window gives the strict inequality with the quoted \(2Dn\) loss.

One short reference can be fixed for the whole set of admissible inputs of the specialized function whenever the set is nonempty.
Shifting both entries of each presentation by minus the order of its denominator preserves the lengths and makes both denominators units of the power series ring.
For the reference \(A_0/B_0\) and another output \(A/B\), the numerator \(AB_0-BA_0\) therefore vanishes below \(m\), even if the two summands separately have earlier terms.
Writing \(I=[m,m+J)\cap\mathbb Z\), division in this window only needs the numerator on \(I\) and \(BB_0\) through \(J-1\).
The unknown entries lie in \(I-\operatorname{supp}B_0\) for \(A\) and in \((I-\operatorname{supp}A_0)\cup[0,J)\) at integer indices for \(B\).
The reference supports have at most \(L\) elements each, so the two index sets each cost at most \((L+1)J\) positions even for arbitrarily negative numerator exponents.
Encoding repeated signed positions and padding to \(L\) accounts for every integer coefficient list.
Multiplying the two counts by the input multiplicity \(D\) and restoring the exceptions gives (13).
No enumeration of reference locations, common factors or coefficient heights is needed.

### Reduced degree, specialization and the list

If the reduced degree is at most \(H\), the order \(j\) has \(2H+1\) possible values.
Stripping each entry separately in any presentation gives the same normalized quotient \(X^{-j}R\).
For reduced presentations the normalized cross difference has degree at most \(2H\), so vanishing through degree \(2H\) identifies the quotient.
For a possibly unreduced short presentation the two lists through that degree determine the required series coefficients by division at a nonzero constant.
Distributing \(L\) units among \(2H+1\) absolute coefficients and a slack entry, with at most \(L\) signs, gives (14).
A fixed value \(r\) has at most \(D\) preimages because \(N-rQ\) is a nonzero polynomial for a nonconstant specialization.

For each list member, replacing one variable at a time between disjoint copies identifies a variable with nonzero formal cross difference.
Choose a nonzero coefficient in its two copies before sampling.
Its degree in the remaining variables is at most \(2D\).
In the induction for a polynomial of total degree \(l\) and last degree \(k\), the exceptional leading coefficient costs at most \((l-k)\pi_n\), and otherwise the roots cost at most \(k\pi_n\).
Consequently specialization fails with probability at most \(2D\pi_n\), independently of the finite number of variables, which may grow without a prescribed rate.
On the complement the remaining word is independent of the specialization and has atom bound (9).
This justifies applying the counts even for coefficients depending on all the other words.

For (5), \(\log D=o(n)\) implies \(L\to\infty\), and (13) costs at most \(8n/500+o(n)\) in logarithms.
For fixed \(B_0\), (14) with \(L=\lfloor cn\rfloor\) costs at most \(2cn\log(2e(2B_0+c)/c)+o(n)\) by the factorial bound.
The coefficient of \(n\) tends to zero with \(c\), so it can be made less than \(1/20\) using only \(B_0\).
The preimage factor \(D\) costs \(o(n)\) in logarithms.
Counting lengths through \(\lfloor cn\rfloor\) suffices for (6) by integrality.
The joint failure exponent per digit is bounded above by \(1/8+1/20-\log 2+o(1)<-1/3\) eventually.
The event holds for the entire prescribed list, so selection inside it may use the sample.
The threshold for sufficiently late inputs may depend on the sequence.

### What recovering the factor permits

Eventually \(M\ge2\), and (4) at \(h=l=1\) recovers \(P\) after removing zeros at the origin and roots of unity.
Since \(P(1)\ne0\), its multiplicity one in the nonzero \(W_i\) gives \(C_i\ne0\) and \(P\nmid C_i\).
The functions \((X-1)P^2/W_i\) and \(W_i/W_j\) for distinct indices are formally nonconstant of word degree at most one, with \(P\) fixed before the draws.
There are at most \(M+M^2=\exp(o(n))\) entries and their reduced degrees are at most \(2n\).
Intersecting the two success events thus gives the simultaneous linear lower bound for all their presentations.
For each fixed height ceiling the pair estimate in C147 v199 would give a length ceiling independent of the degrees and common factors.
Eventually the linear lower bound exceeds it, and even (5) tends to infinity for a general allowed list.
This excludes bounded joint height along successful samples for the corresponding nonzero outputs.

The conclusion leaves open other ways of choosing a comparison polynomial.
Coefficient operations such as computing the gcd, formally constant expressions, unlisted sample-dependent functions and exceptional words lie outside the asserted obstruction.
In particular a fixed list may be tested after sampling, but the probability estimate makes no simultaneous assertion over every possible list.

### Evidence and limits

I checked the selected decisions and the applicable parts of the findings below against the cited versions.
The qualification in R2003 about \(P=X\) concerns the support citation for its input's (2) and does not affect the largest-fiber lower bound used here.
The pair estimate is used in the forward direction for arbitrary nonzero integer pairs, without the coprimality hypotheses of its converse.
I checked the earlier arguments and reviews only at the indicated interfaces.

I used the recorded Den09 v1 measure convention, Vou96 author manuscript Corollary 2 and Mil22 Kea Books Lemma 5.9 and Theorem 5.10 at the indicated passages.
For a unit \(z\), division by its degree converts total measure to the mean of \(\log^+|\sigma z|\) over all embeddings of \(\mathbb Q(z)\).
I relied on the local source inspections and did not independently inspect the originals or audit their full proofs.
Nat26 records the finite interpolation formula for real or complex nodes, and the Sch80 inspection has an incomplete display.
The candidate justifies the formula over \(\mathbb Q(X)\) by polynomial uniqueness and proves the independent atom estimate directly.
These attributions and the comparison with v55 add no unverified extension to the proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v104 statement](../../claims/Yin_C_G0933_v104.md#statement) | Both theorems, (1)–(6), conditioning, selection, powers, presentation lengths and all asymptotic quantifiers. |
| [Finding](#finding) | [Degrees and conditioning](../../claims/Yin_C_G0933_v104.md#plateau) | Fourth-power subsequence, (7)–(10), both regimes and uniformity in the additional factor. |
| [Finding](#finding) | [Relations](../../claims/Yin_C_G0933_v104.md#relations) | Units, packing in the real span, torsion order and the list (11) independent of the last draw. |
| [Finding](#finding) | [Simultaneous isolation](../../claims/Yin_C_G0933_v104.md#union) | All labels, growing sample, product divisibility, exponents, conjugate powers and multiplicities in (4). |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0933_v104.md#interpolation) | Orders, denominator exceptions, square interpolation, Laurent window and length count (12)–(13). |
| [Finding](#finding) | [List](../../claims/Yin_C_G0933_v104.md#list) | Reduced reconstruction (14), total degree induction, unrestricted finite variable count, constants and simultaneous probability. |
| [Finding](#finding) | [Extraction](../../claims/Yin_C_G0933_v104.md#extraction) | Recovery by gcd, both lists of ratios, joint height and limits on rational operations. |
| [Finding](#finding) | [G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original polynomial objective and normalization only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, pp. 1–2, natural logarithm, leading coefficient, multiplicities and circle probability. |
| [Finding](#finding) | [Den09 height qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | Degree divisor for the mean over embeddings of a unit. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | Author manuscript, Section 1, pp. 1, 3–4, Corollary 2 at the degree of the minimizer and of each nontorsion unit. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | Kea Books, Chapter 5, pp. 83–84, Lemma 5.9 and Theorem 5.10 over the rationals for a root in the compositum. |
| [Finding](#finding) | [Nat26 interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 1.2.8, (3.3.1)–(3.3.2), finite product basis attribution only. |
| [Finding](#finding) | [Sch80 induction](../literature/Sch80/readme.md#edition) | Lemma 1, p. 702, leading coefficient method and limit of the available display. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | (9), all degree competitors, strict decrease, reciprocal units and preservation of degree at every positive power. |
| [Finding](#finding) | [v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the record reduction and its proof. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Record minima, reciprocity threshold and norm descent in v35. |
| [Finding](#finding) | [C933 v101 statement](../../claims/Yin_C_G0933_v101.md#statement) | Small positive measure, monic irreducible input, nonzero root and balanced returns. |
| [Finding](#finding) | [v101 columns](../../claims/Yin_C_G0933_v101.md#signs) | Kernel of weight and remainder, and collision of two binary sums. |
| [Finding](#finding) | [v101 collision](../../claims/Yin_C_G0933_v101.md#collision) | Full support count with exponent \(n-1\) and its reciprocal lower bound. |
| [Finding](#finding) | [v101 decision](../../claims/Yin_C_G0933_v101.md#decision-balanced-returns-and-zero-law) | Selection of the balanced kernel and finite support estimate. |
| [Finding](#finding) | [R2116](Yin_R_G2116_v1.md#finding) | Balanced kernel, extra coordinate and finite collision lower bound. |
| [Finding](#finding) | [C933 v62 statement](../../claims/Yin_C_G0933_v62.md#statement) | Theorem 1, (1), largest binary residue mass at arbitrary monic products including squares. |
| [Finding](#finding) | [v62 series](../../claims/Yin_C_G0933_v62.md#proof) | Even expansion and the quadratic lower bound. |
| [Finding](#finding) | [v62 residues](../../claims/Yin_C_G0933_v62.md#application) | Repeated exterior roots and conditioning a residue fiber. |
| [Finding](#finding) | [v62 decision](../../claims/Yin_C_G0933_v62.md#decision-largest-fiber-through-cubic-order) | Selection of the uniform largest-fiber estimate. |
| [Finding](#finding) | [R2003](Yin_R_G2003_v1.md#finding) | Series, masks, repeated factors, residue bound and scope of the zero-root qualification. |
| [Finding](#finding) | [C933 v55 separation](../../claims/Yin_C_G0933_v55.md#separated) | Comparison with the exceptional coefficient step in (14) only. |
| [Finding](#finding) | [v55 decision](../../claims/Yin_C_G0933_v55.md#decision-incidences-on-one-return) | Identification of the comparison argument. |
| [Finding](#finding) | [R1995](Yin_R_G1995_v1.md#finding) | Exceptional prefixes in v55, with no transfer of its sampling law. |
| [Finding](#finding) | [C147 v199 pair estimate](../../claims/Yin_C_G0147_v199.md#height) | (1)–(2), bounded joint height implies a uniformly short integer presentation. |
| [Finding](#finding) | [v199 separation](../../claims/Yin_C_G0147_v199.md#separation) | Common denominator and integer separation in (3). |
| [Finding](#finding) | [v199 entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Rounding bounds and order of choices for fixed height. |
| [Finding](#finding) | [v199 shifts](../../claims/Yin_C_G0147_v199.md#supports) | Uniform number of shifts independent of the support locations. |
| [Finding](#finding) | [v199 collision](../../claims/Yin_C_G0147_v199.md#collision) | Exact relation and length ceiling depending only on the height bound. |
| [Finding](#finding) | [v199 criterion](../../claims/Yin_C_G0147_v199.md#criterion) | Meaning of the first comparison condition for irreducible inputs only. |
| [Finding](#finding) | [v199 decision](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Selection of the uniform pair theorem and comparison condition. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Uniformity of the forward pair estimate, common factors and the irreducible comparison interface. |
