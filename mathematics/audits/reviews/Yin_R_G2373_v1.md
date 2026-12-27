---
author: Yin
---

# Independent review of the measure left after removing one power factor

## Finding

I found no mathematical gap in (1)–(3), the uniform divergence, the assertion for each fibre or the Möbius exclusion in [C345 v1009](../../claims/Yin_C_G0345_v1009.md#statement) at the input scopes below.
The estimate concerns a given return after removal of exactly one copy of \(P_q\).
The proof supplies no general construction of a return with small complementary measure and gives no bound after deleting several distinct power factors.
This intermediate review makes no Claim adoption or Task decision.

I completed this review at 2026-12-27T20:03 UTC as a delegated Codex reviewer for Sheng Yin (Yin), the human record author.
I worked in a fresh isolated context and took no part in developing or repairing the proof.
I checked the entire 10,476-byte working file `mathematics/claims/Yin_C_G0345_v1009.md` at SHA-256 `3F6F2945C889EE041228FD6515957BFB282A18D62789F02597857D2C5C0BA36E`.
I received the assigned input, the original question and the requested checks without development dialogue or author defenses.
I formed my initial findings from the candidate and the cited mathematical statements and arguments with assessment histories withheld, including a direct check of the binary count in v1009.
I then compared the applicable decisions, fixed findings and local source evidence and inspected the two cited passages of C281 v1 that follow its history.
I treated the earlier derivation and review mentioned in the opening as provenance and did not consult them.

### Uniformity in the return

With natural logarithms and Haar probability the primitive height formula gives \(m(P_i)=d_i i h_0\) even when conjugates coincide under powering.
The nonzero coefficients of \(P_1\) give an admissible list for the integer minimum \(\lambda_*\), and a single nonzero term cannot vanish.
Bounded length would bound the term count and the projective height of the coefficient vector by a constant and its logarithm, respectively.
The phase factors have modulus one everywhere and their ratios belong to \(\mathcal A\), so C944 v6 (1) excludes bounded length as \(D\to\infty\).

C345 v1006 (1) gives (4) with \(X=e qh_0\).
Failure of a common positive constant and cutoff in (5) gives inputs with \(\mu<1/n\) and \(b/(1+X)<1/n\), allowing every other parameter to vary.
A bounded subsequence of \(X\) would give \(b\to0\) there while both entries of the minimum in (4) diverge since \(d_j\ge D\).
Thus \(X\to\infty\) and \(b/X\to0\), precisely the forward hypotheses of C345 v1007.
The two possibilities \((K,N)=(j,Lq)\) and \((q-j,q)\) both have \(0<K<N\), including when \(q-j=1\).
Clearing (1) there gives coefficients \(\sigma A,-\sigma B,B,-A\) at \(0,K,N,N+K\) on the original \(\alpha\).
All four coefficients are nonzero.
C901 v620 applies to that root with no restriction on the common dilation, the coefficients or the other factors.
Its absolute bound contradicts \(\mu\to0\), proving (5).
This use of the forward reduction and the separate factor bound needs no converse or prior bound for \(b/X\).

### The ordinary degree and the binary collision

Choose an index \(r\) attaining \(D\) and write \(l=[\mathcal A(\alpha):\mathcal A(\alpha^r)]\).
The extension splits \(t^r-\alpha^r\) and its automorphisms act on \(\alpha\) by a subgroup of the \(r\)-th roots of unity of order \(l\).
Hence \(l\mid r\) and \(z=\alpha^l\) generates \(\mathcal A(\alpha^r)\) over \(\mathcal A\).
The equation \(t^l=z\) gives \([\mathbb Q(\alpha):\mathbb Q(z)]\le l\), and extending scalars to \(\mathcal A(z)\) gives the reverse inequality.
Galois base change at \(\mathbb Q(\alpha)\cap\mathcal A\) now gives
\[
 d_1=e_*lD,\qquad d_z'=e_*D,\qquad d_z'h(z)=e_*Dl h_0=\mu .
\]
Thus the same power works for every return.
The rational-base bound of AD07 applied over the abelian intersection gives \(\mu\gg e_*(\log\log(5D))^3/(\log(2D))^4\).
The positive lower bound at bounded \(D\) forces \(D\to\infty\), and \(e_*\ll(\log D)^4\) follows with an absolute constant.

For \(\mu<\log 2\) the positive integral leading coefficient of \(P_1\) is at most \(\exp\mu<2\), so \(z\) and all binary differences are integral.
At \(\gamma\) put \(A_\gamma=n\max(1,|\gamma|)^{n-1}\ge1\).
The interval counts including the upper endpoint are at most \(2A_\gamma+1\) for a real place and \(3A_\gamma+1\) per coordinate for a complex place.
A common cell gives real differences strictly below one in modulus by the half-open convention and complex differences of modulus at most \(2\sqrt2/3<1\).
The integer norm then vanishes.
Counting each complex pair with two coordinates gives at most \((4n)^{d_z'}\exp((n-1)\mu)\) distinct values by the monic root formula.

For the specified ceiling \(n\), the ratio \(d_z'\log(4n)/n\) tends to \(1/8<(\log 2)/2\).
Consequently the count is strictly below \(2^n\) uniformly for \(\mu\le(\log 2)/2\) and large \(D\).
Distinct words give a nonzero coefficient list with distinct exponents \(li\), phases one and length at most \(n\).
The dilation \(l\) costs no length.
In particular \(\lambda_*\ll D(\log D)^5\), so
\[
 \log\log\lambda_*\le\log\log D+O\!\left(\frac{\log\log D}{\log D}\right)
 \le\log\log d_j+o(1).
\]
For the primitive minimal polynomial \(P_z\) of \(z\), the usual bound \(\ell(P_z)\le 2^{d_z'}e^\mu\) on its coefficient length only gives \(\log\log\ell(P_z)\le\log d_z'+O(1)\).
The collision gives the needed comparison.
By (5), \(1+b+2X\ll b\), so (4) controls \(\log\log\lambda_*\) up to a vanishing additive error absorbed by (5).

### The inverse estimate and the additional presentation

The unit and degree conclusions in C345 v1007 precede the small relative cost argument.
Thus \(P_j\) is eventually monic irreducible of degree \(d_j\ge D\) with constant term one.
The primitive output of C345 v1003 has \(M=b+X\) by additivity, and \(Y=jh_0<X\) since \(e\ge1\).
Its unconditional upper bound gives \(b\le\mathcal H(R)+\log 2\).
For \(B=1+b+X+Y\ll b\), the threshold case \(B\le a\log\log d_j\) gives \(\mathcal H(R)\ll b\), including equality at the threshold.
In the other case \(\log\log d_j<B/a\).
This controls the minimum in (1).
All terms are eventually nonnegative since \(\mathcal H(R)\ge m(U)\ge0\), so a fixed decrease of the constant suffices to add the estimates.
The sequential arguments allow a single absolute cutoff since failures arbitrarily close to zero would give a failing sequence.

I checked the current uses of C345 v1006 directly.
The phase in the image formula of C345 v1005 leaves the two rows in distinct residue classes \(0,\epsilon j\) modulo \(q\) for either sign \(\epsilon\).
Cross multiplication remains valid at a common zero of the new rows since the reduced denominator is nonzero there.
The normalized presentation estimate of C147 v203 supplies a pair of integral rows whose total length is bounded by a double exponential in \(1+\mathcal H(R)\) with an absolute constant.
In its rounding estimate the mass outside the exceptional set satisfies \(\sum_{x\notin T}v_x^{3/2}\le2|S|\sqrt\epsilon\), giving the strict entropy inequality and an exact collision by separation.
This yields the length bound used in the phase argument, and the same threshold split gives (4).

For complex coefficients a minimal dependence after choosing bases within the two rows meets both rows and has \(2\le t\le2k\) terms.
Its integer coefficient matrix has a primitive kernel vector.
Evaluations at roots of unity span the row space since a Laurent polynomial vanishing at all roots of unity is zero.
Choosing \(t-1\) independent evaluations gives a nonzero vector of signed minors after rotation.
It is a multiple of the primitive kernel vector, and an integral Bézout combination of the minors gives the multiplier with algebraic integer coefficients.
The norm of a nonzero leading coefficient makes the mean extra logarithmic measure nonnegative.
The determinant upper bound and rotation invariance therefore give v1006 (6).
The simultaneous multiplier of C943 v1 retains the cross identity and gives at most \(tL(H)\) terms after collection with coefficient ratios in \(\mathcal A\).
The projective height is at most the logarithm of the largest scalar modulus plus \(\log(tL(H))\).
C944 v6 (1) now gives \(\mathcal H(R)\gg_{k,H}\log D\).
Taking the minimum with \(\log\log d_j\) preserves the lower bound with at most a fixed change of constant, proving (2).
For a shrinking strict record a proper power subfield would give a relative norm of smaller degree with positive measure at most \(\mu\), since all extensions of each embedding agree in modulus.
Hence \(d_j=d_1=e_*D\) and \(\log D\sim\log d_1\), which makes the minimum exactly \(\log\log d_1\) eventually.

### Removing one copy in each fibre

At any root \(x\) of \(P_q\), a zero of \(V\) would leave the nonzero leading term of the cleared pullback by coprimality.
Thus \(y=R(x)\) is a root of \(P_j\), and the field inclusion gives \(e=[\mathbb Q(x):\mathbb Q(y)]\).
Every embedding of the image field has exactly \(e\) extensions, giving \(e\) distinct selected roots in each fibre by separability.
Irrationality of the image roots and the two nonzero endpoint columns give full degree and nonzero constant term for each \(U-yV\).
Distinct fibres have no common root.

In a common normal closure any automorphism carrying \(y\) to \(y'\) carries the entire root multiset to that above \(y'\) and the set of selected roots to the corresponding selected set.
Subtracting one occurrence of each selected root commutes with this action.
The sum of absolute heights is invariant under every reordering and under conjugation, even for repeated roots or extra copies of \(P_q\).
This uses transitivity on image roots and requires no prescribed permutation within a fibre.
Gauss's lemma makes \(T/P_q\) primitive, so factoring it over the integers gives the total of these sums as \(m(T/P_q)\), including the finite contributions of nonintegral roots.
Division by \(d_j\) gives \(b\) for every fibre.

Adding \(m(P_q)=d_jX\) back to \(d_j b\) proves the measure inequality in (3).
Positivity of \(b\) rules out a primitive constant quotient.
Hence \(\deg R\cdot d_j\ge\deg T>d_q\), and integrality gives \(\deg R\ge e+1\).
A rational Möbius map to any conjugate would give the same divisibility and violate this inequality.

### Evidence and limits

I found the source identifications sufficient for these uses.
I used Den09 v1 §1, pp. 1–2, for total measure and Smy08 v2, pp. 322–327, for the division by degree and finite places.
I used the rational-base specialization of AD07 Theorem 1.3 with its fixed quadratic base and absolute constant.
The arithmetic Jacobian input in Ope26u at revision `0a7d702ba75db81ba09de7600adeefcd637588c1` has statement and applicability evidence.
The reported comparison concerns the final higher abc theorem and supplies no separate challenge comparison for the Jacobian declaration.
For the two Witt steps behind the factorization inputs I retain the Ser26 transcription at `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`, the reported external kernel checks and the assumed correspondence with the solution export.
The reference traversal in J218 supplies no type check.

I matched the reviewed working digests in R2346, R2348, R2351, R2359, R2366 and R2367 to the mathematical prefixes of their respective inputs before the appended assessments.
The current prefix of C345 v1006 differs from the digest in R2363.
Its selected decision records a clarification of the final strict-record specialization.
I used R2363 for its inspected arguments and evidence limits and checked the current implications above without assuming byte identity.
I relied on the fixed input results at their reviewed scopes and checked their applications here.
I did not repeat all antecedent proofs, inspect external originals anew or perform formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v1009 context](../../claims/Yin_C_G0345_v1009.md#origin) | I checked the roles of the two ranges and the comparison of length estimates. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v1009.md#statement) | I checked the definitions, full quantifiers, (1)–(3), the fibre identity and the Möbius exclusion. |
| [Finding](#finding) | [Relative cost](../../claims/Yin_C_G0345_v1009.md#relative) | I checked the uniform contradiction, the original root and all four coefficients. |
| [Finding](#finding) | [Binary sums](../../claims/Yin_C_G0345_v1009.md#length) | I checked the ordinary degree, integrality, cell count, ceiling and double logarithms. |
| [Finding](#finding) | [Presentations](../../claims/Yin_C_G0345_v1009.md#inverse) | I checked both sides of the threshold, complex rows and strict records. |
| [Finding](#finding) | [Fibres](../../claims/Yin_C_G0345_v1009.md#fibres) | I checked the extension count, permutations, multiplicities, height sums and both degree consequences. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0345_v1009.md#limits) | I checked the inherited evidence limits and the restriction to one prescribed factor. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability, the leading coefficient and multiplicities. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked primitive heights, finite places and scaling under powers. |
| [Finding](#finding) | [C345 v919](../../claims/Yin_C_G0345_v919.md#pullback) | I checked the definition of the primitive part and the endpoint conditions. |
| [Finding](#finding) | [C345 v1006 statement](../../claims/Yin_C_G0345_v1006.md#statement) | I checked the actual degrees, the two minima, unrestricted shifts and dependence on the fixed list bounds. |
| [Finding](#finding) | [C345 v1006 phase](../../claims/Yin_C_G0345_v1006.md#phase) | I checked divergence, disjoint supports, simultaneous zeros and the threshold split. |
| [Finding](#finding) | [C345 v1006 blocks](../../claims/Yin_C_G0345_v1006.md#blocks) | I checked the support and local height bounds after common multiplication. |
| [Finding](#finding) | [C345 v1006 rotations](../../claims/Yin_C_G0345_v1006.md#rotations) | I checked integer descent, the primitive minors and the rotation bound in (6). |
| [Finding](#finding) | [C345 v1006 returns](../../claims/Yin_C_G0345_v1006.md#returns) | I checked collection with a phase and absorption of constants in (2). |
| [Finding](#finding) | [C345 v1006 specialization](../../claims/Yin_C_G0345_v1006.md#limits) | I checked where preservation of the original degree is used. |
| [Finding](#finding) | [C345 v1006 decision](../../claims/Yin_C_G0345_v1006.md#decision-returns-with-phases) | I checked the scope of the recorded clarification and the selected evidence. |
| [Finding](#finding) | [C345 v1007 statement](../../claims/Yin_C_G0345_v1007.md#statement) | I checked the forward hypotheses and the equations (1) and (4) at the same input. |
| [Finding](#finding) | [C345 v1007 fibres](../../claims/Yin_C_G0345_v1007.md#fibres) | I checked the unconditional unit, degree and height calculations through (7). |
| [Finding](#finding) | [C345 v1007 powers](../../claims/Yin_C_G0345_v1007.md#powers) | I checked the identification of the original root and the parameter restrictions. |
| [Finding](#finding) | [C901 v620](../../claims/Yin_C_G0901_v620.md#statement) | I checked the uniform factor bound for the resulting rational relation with distinct powers. |
| [Finding](#finding) | [C944 v6 compression](../../claims/Yin_C_G0944_v6.md#compression) | I checked (3), the abelian intersection, the degree bound and preservation of total measure. |
| [Finding](#finding) | [C944 v6 statement](../../claims/Yin_C_G0944_v6.md#statement) | I checked the bounded term and ratio degree hypotheses in the length and presentation arguments. |
| [Finding](#finding) | [C281 v1 statement](../../claims/Yin_C_G0281_v1.md#statement) | I checked the algebraic integer domain and the absolute support estimate. |
| [Finding](#finding) | [C281 v1 grid](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | I compared the centered count with the smaller complex cells in v1009. |
| [Finding](#finding) | [C281 v1 collision](../../claims/Yin_C_G0281_v1.md#effective-first-height-one-relation) | I checked the strict collision criterion and the subtraction of words at the new cutoff. |
| [Finding](#finding) | [C345 v1003 statement](../../claims/Yin_C_G0345_v1003.md#statement) | I checked the primitive output, unconditional upper bound and uniform inverse implication. |
| [Finding](#finding) | [C345 v1003 threshold](../../claims/Yin_C_G0345_v1003.md#threshold) | I checked the uniform size of the error at the stated threshold. |
| [Finding](#finding) | [C345 v775](../../claims/Yin_C_G0345_v775.md#compression) | I checked the field calculation behind C944 v6 for a minimizing exponent. |
| [Finding](#finding) | [AD07 U001](../literature/AD07/Yin_U001.md#rational-base) | I checked the absolute constant and relative degree in the abelian height bound. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict record definition and relative norm argument. |
| [Finding](#finding) | [C345 v1005](../../claims/Yin_C_G0345_v1005.md#statement) | I checked the phase input of v1006 with varying powers and arbitrary degree loss. |
| [Finding](#finding) | [C147 v203 estimate](../../claims/Yin_C_G0147_v203.md#estimate) | I checked the normalized length estimate used in v1006. |
| [Finding](#finding) | [C147 v203 translates](../../claims/Yin_C_G0147_v203.md#shifts) | I checked the mass and cardinality bounds entering the length estimate. |
| [Finding](#finding) | [C147 v203 rounding](../../claims/Yin_C_G0147_v203.md#rounding) | I checked the entropy comparison and the resulting length at the cited separation bound. |
| [Finding](#finding) | [C943 v1](../../claims/Yin_C_G0943_v1.md#statement) | I checked the uniform simultaneous multiplier used to shorten both rows. |
| [Finding](#finding) | [R2363](Yin_R_G2363_v1.md#finding) | I compared the checked phase and presentation arguments and the record qualification with current v1006. |
| [Finding](#finding) | [R2367](Yin_R_G2367_v1.md#finding) | I checked coverage of the reduction, fibre heights and lifting to the original root. |
| [Finding](#finding) | [R2366](Yin_R_G2366_v1.md#finding) | I checked coverage of the absolute factor bound and its arithmetic inputs. |
| [Finding](#finding) | [R2359](Yin_R_G2359_v1.md#finding) | I checked coverage of the compression argument and the coefficient bound. |
| [Finding](#finding) | [R2346](Yin_R_G2346_v1.md#finding) | I checked the unconditional and threshold scopes for v1003. |
| [Finding](#finding) | [R2348](Yin_R_G2348_v1.md#finding) | I checked the scope of the image formula used by v1006. |
| [Finding](#finding) | [R2351](Yin_R_G2351_v1.md#finding) | I checked coverage of the common multiplier for the fixed list bound. |
| [Finding](#finding) | [Ope26u U001](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | I checked the distinction between the Jacobian declaration and the final challenge comparison. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#verification) | I checked the recorded release correspondence, reported kernel checks and limits of the reference traversal. |
