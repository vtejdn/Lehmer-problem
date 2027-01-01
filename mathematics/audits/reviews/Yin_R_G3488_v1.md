---
author: Yin
---

# Independent review of the two coefficient maps in C933 v255

## Finding

I found no mathematical gap in (1)–(13) or in the conditional consequences and examples of [C933 v255](../../claims/Yin_C_G0933_v255.md#statement).
This finding covers the entire working proof with SHA-256 `B7FDA4182709F78E14F598B5E4BEC779D603F70C9E31961F006A63158D46D32C` at 2027-01-01T22:44 UTC.
Sheng Yin is the human author of this record.
I reviewed the proof as a delegated Codex agent in an isolated context and took no part in developing it.
The assignment identified C933 v253 as adopted.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then checked the applicable fixed decisions, supporting passages, review findings and local source records at the interfaces below.
I used no proposer discussion, author defense or other new candidate.
This is an intermediate proof review and leaves adoption and the Task decision to their responsible authors.

### Reduction and the two determinants

For the integral basis, finite generation and a common denominator put the additive group inside a free group of rank \(s\), and clearing denominators of monic equations gives full rational span.
The finitely many pairwise differences of embeddings on the proposed polynomial in \(t\) are nonzero since the basis spans \(K\).
Evaluation on the powers of a separating element therefore gives an invertible matrix and proves invertibility of \(E\).
The input and output each use \(2k\) copies of this change, so the absolute determinant survives even when the coefficient maps mix embeddings.

Evaluation at the simple roots gives \(Q_{[p]}=\det(XI-C^p)\) over the integral coefficient ring.
Modulo \(p\), the commuting summands of \(XI-C\) give \((XI-C)^p=X^pI-C^p\), including at \(p=2\).
Comparing the coefficients of \(X^{pi}\) gives coefficientwise Frobenius.
It preserves the division identity with \(X\) fixed, and monicity gives uniqueness even over the nonreduced quotient.
This proves (7) without an inverse to Frobenius.

The integral row subtraction makes the last \(N\) constant rows divisible by \(p\).
Every determinant term of degree \(l\) in the row expansion retains at least \((N-l)_+\) such rows.
If \(l<m_0\), it also retains more than \(2N-m_0\) constant rows, forcing dependence.
Coprimality makes the common kernel of the two remainders in degree below \(2k\) zero.
Thus the leading coefficients of \(f\) and \(g\) are respectively \(\det M(I,I)\) and \(\det M(I,I)(\det A)^{2k}\) in degrees \(2N\) and \(N\) under their stated hypotheses.
The orders satisfy \(j\ge m_0\) and, for invertible \(A\), \(m_0\le a\le N\).

### Volume, singularities and rank

The orthonormal singular vector calculation works for complex rectangular maps with the adjoint taken after passing to embedding coordinates.
The \(2N\) row singular values of \(\mathcal D\) are at least one by the initial identity columns.
Their product has logarithm \(\tfrac12\sum_\sigma(\log D_{2k}(Q^\sigma)+\log D_{2k}(Q_{[p]}^\sigma))=NJ\).
The \(2k\) copies of \(G\) in the column Gram matrix of \(\mathcal C\) give volume \((\det G)^k\).
This gives (8) by composition on exterior powers, and invertibility forces \(G>0\).
The constant coefficient bound and \(k/N=1/s\) give (1).

On the circle of radius \(u>0\) the mixed linear terms of \(G(z)\) average to zero.
The tangent inequality at \(G+2u^2I>0\) bounds the mean log determinant from above.
By (8) its integrand is bounded below almost everywhere by \((\log|f(z)|-NJ)/k\), which is integrable since \(f\) is a nonzero polynomial.
The centered Jensen formula applies to \(f/z^j\) with center value \(c_j\ne0\), including when zeros lie on the circle.
Restoring \(j\log u\) gives (2) with the positive part even for \(j>N\).

For \(\rho=2N-m_0\) a nonzero integral minor of order \(\rho\) has at most \(N\) independent rows modulo \(p\), giving the factor \(p^{(\rho-N)_+}\) by integral row subtraction.
It is an entry of the exterior matrix in integral coordinates.
The two changes of coordinates cost the ratio of the largest to the smallest \(\rho\)-fold singular products of \(E^{\oplus 2k}\).
Taking complementary products gives the same ratio at order \(m_0\), hence a bound \(\chi^{m_0}\).
Increasing every squared column singular value by \(\epsilon\) gives full product \(\det(G+\epsilon I)^k\), and the omitted \(m_0\) factors cost at most \(\epsilon^{-m_0/2}\) upon division.
These exponents give (3), also for the empty minor of value one.
For \(G\ge I\) every omitted original length is at least one, justifying both replacements together.

### Elimination and order at zero

For invertible \(A\), the rational factorization uses \(T=BA^{-1}\) on the left of \(A\).
All coefficient divisibility comes from the original integral pencil.
The monic input basis has determinant one and exposes the identity in the first \(N\) columns, giving (9) with remaining constant block \(D=\mathcal R_{Q_{[p]}}\widehat T W_Q\) of rank \(N-m_0\).
For \(A=I\), (7) on \(W_Q\) gives \(D\equiv0\bmod p\).
The leading block \(S=\mathcal R_{Q_{[p]}}W_Q\) is invertible by the same coprimality test.
Thus \(a\) is the algebraic multiplicity of zero for \(S^{-1}D\), whose kernel has dimension \(m_0\).

At each embedding \(W_Q\) has blocks \(-C_0U,U\) with \(\det U=1\), giving Gram determinant \(\det(I+C_0^*C_0)=D_{2k}(Q^\sigma)\).
Together the outer maps in (9) contribute \(\exp(NJ)\) in exterior degree \(N\).
The row factor of the middle map contributes at most \((1+u^2)^{N/2}\).
The graph factor has every singular value at least one, so its full product bounds its top \(N\) product.
Multiplying by the absolute determinant of \(\widehat A\) gives \(|\det A|^{2k}\det(I+T^*T)^k=(\det G)^k\).
Applying Jensen to \(g/z^a\) thus leaves \(v\log u-\tfrac12\log(1+u^2)\) for \(v=a/N\).
At \(u^2=v/(1-v)\) this is \(-\mathcal H(v)/2\), with limit zero at the respective choices \(u\downarrow0\) and \(u\to\infty\) for \(v=0,1\).
This verifies (4).

### Lengths and shrinking records

Substitution descends from \(K[X]/(Q_{[p]})\) to \(K[X]/(Q)\) since \(Q\) divides \(Q_{[p]}(X^p)\).
A kernel representative of degree below \(k\) vanishes at all \(k\) distinct powered nodes, proving injectivity.
The nonzero integral determinant therefore gives \(b_p\ge0\), while the unit \(\det C\) has mean log modulus zero.
The \(p\) blocks \(C^iU_pR_{2k}(Q_{[p]})\) cover each exponent below \(2pk\) exactly once.
Concavity on their positive definite Gram matrices gives the term \(\log p\) after rescaling and \(2b_p\) from the squared determinant in (10).
Consecutive blocks give the other lower bound.
Since \(H(Q_{[p]})=pH(Q)\), the two correction losses in (11) are \(4(p-1)H(Q)\) and \(2(p-1)H(Q)\).
Averaging before the correction retains \(J+b_p\) in addition to \(\log p\).
For \(q=\lfloor h/(2pk)\rfloor\ge1\) full blocks, extra columns contribute a positive semidefinite matrix and \(\log(pq)-\log(h/k)=-\log2-\log(h/(2pkq))\), as required in (5).

Below \(\log2\), strict minimality among all integer competitors excludes a zero root and a positive-measure proper factor and forces unit constant term.
The strict Smyth threshold eventually gives reciprocity.
For any degree drop over \(L=\mathbb Q(x^n)\), all extensions of a fixed embedding of \(L\) give \(x\) the same modulus.
The relative norm \(\gamma\) of \(x\) would then have total measure \(\mu/[L:\mathbb Q(\gamma)]>0\) in smaller degree, contradicting strictness even at equality with \(\mu\).
This works for all \(n\) on the same tail.
It separates every powered list, and a common root with the initial list would equate two monic irreducibles of measures \(p\mu\) and \(\mu\).

The selected coefficients are integral by closure under polynomial expressions.
Each selected root contributes \(\mu/d\) by equal extension counts in a common splitting field, also after enlarging the coefficient field.
At \(h=2pk\), (5) now costs \(2(2pk-k)\mu/d\) in measure and at most \(3\log2/2\) in combined constant and entropy losses after (4).
This gives (6).
In the conditional example \(p\le r\), the rounding ratio is less than two and \(4r\mu\to0\), while the assumed bounds give \(J\ge(\log p)/4-(\log2)/2\to\infty\).

For every \(h\ge k\) the factorization \(V_h=V_kR_h\) at the selected nodes has invertible \(V_k\).
The mean log modulus of \(\det V_k\) is nonnegative by integrality in the splitting field.
Orthogonalizing the evaluation rows gives \(L_h(Q)\le\log h+2(h-1)\mu/d\).
Removing \(2(h-k)\mu/d+\log(h/k)\) gives (12), which excludes every bounded subsequence of \(k\) under the divergence hypothesis.

### Cyclotomic examples and limits

For prime \(p\ge5\) the integral power basis gives reduction modulo \((X-1)^{p-1}\) over \(\mathbb F_p\).
The recurrence makes each \(q_i\) an integer and the nonzero sum of the \(q_i\) recovers \(\zeta\) from the subleading coefficient.
The unit nodes have distinct moduli and are nonreal, and their powers are distinct positive reals.
The integer remainder matrix for \(Q_{[p]}\) commutes with coefficientwise action in the input and output lengths.
The invertible right factor \(M(I,I)\) in (13) therefore gives both the determinant and the nullity formulas.

On the power basis negative trace takes \(1\) to \(-s\) and the other basis elements to one, all congruent to their \(p\)-th powers.
Its embedding matrix has one nonzero eigenvalue \(-s\) and one positive singular value \(s\).
Thus \(\theta=\log(1+s^2)/s\to0\) and \(a=m_0=k(s-1)\), leaving only \((\log p)/s\) as prime contribution.
The second integral lift has the same reduction and sends \(w_1\) to zero and \(w_i\) to \(spw_{i-1}\) for \(i\ge2\).
In the stated rational basis this is a single nilpotent chain of length \(s-1\) alongside the eigenvalue \(-s\).
It gives \(m_0/N=1/s\) and \(a/N=1-1/s\), so identifying these two losses would fail.
Each embedding has measure \(\sum_{i=1}^n i\log\alpha=n(n+1)\log\alpha/2\).
These examples leave open the existence of suitable lifts on shrinking records and a contradictory upper bound on the same determinants.

### Source scope

I found the source identifications adequate for the uses checked here.
I used the recorded inspections and did not re-audit the original source proofs.
Den09 supplies the Haar integral, and the root formula follows from Hay59 after removing zeros at the origin and retaining \(\log|c|\).
The degree divisor enters only in passing to the mean contribution of one conjugate.
Hay59's centered formula and boundary argument supply the needed signs and integrability despite the recorded display issue in the general formula.
I accept The26b, Tag 032L, for the Noetherian normal domain \(\mathbb Z\) and the finite separable extension \(K/\mathbb Q\).
I accept Bel17 at statement scope for cyclotomic irreducibility, degree and the full integer ring.
The Nay18 edition note identifies the diagonal inequality for a positive definite matrix, and the projection argument proves this use directly.
The strict threshold in Smy71 and the monic factor property in Con26d enter through the fixed record and embedding arguments.
The proof uses none of the special block assumptions of the earlier transport comparison.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v255.md#statement) | I checked all hypotheses, normalizations, inequalities (1)–(6) and their quantifiers. |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0933_v255.md#origin) | I checked the mathematical comparisons that motivate the two maps. |
| [Finding](#finding) | [Integral reduction](../../claims/Yin_C_G0933_v255.md#algebra) | I checked the basis, (7), coefficient divisibility, orders and leading terms. |
| [Finding](#finding) | [Joint volume](../../claims/Yin_C_G0933_v255.md#volume) | I checked (8), the mean inequality and the centered integral giving (1) and (2). |
| [Finding](#finding) | [Rank bound](../../claims/Yin_C_G0933_v255.md#rank) | I checked the minor, complementary products and regularization in (3). |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_G0933_v255.md#pencil) | I checked (9), the order, volume factors and entropy endpoints in (4). |
| [Finding](#finding) | [Lengths](../../claims/Yin_C_G0933_v255.md#transfer) | I checked substitution, both partitions, (10)–(11) and the loss in (5). |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v255.md#records) | I checked (6), the conditional limit and the upper bound (12). |
| [Finding](#finding) | [Cyclotomic lifts](../../claims/Yin_C_G0933_v255.md#example) | I checked the field, nodes, reduction, factorization (13) and both lifts. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v255.md#limits) | I checked the growing measure and the remaining conditions for shrinking records. |
| [Finding](#finding) | [C933 v253](../../claims/Yin_C_G0933_v253.md#heights) | I checked uniform embedding counts, integrality and the nonzero and unit cases of (13). |
| [Finding](#finding) | [C933 v253](../../claims/Yin_C_G0933_v253.md#limits) | The bound \(4^k\) on the count explains the comparison in the introduction. |
| [Finding](#finding) | [C933 v178](../../claims/Yin_C_G0933_v178.md#powers) | I checked the monic triangular basis and the substitution columns adapted in (9) and (10). |
| [Finding](#finding) | [C933 v234](../../claims/Yin_C_G0933_v234.md#statement) | The comparison concerns conjugate blocks or oriented halves. |
| [Finding](#finding) | [C933 v234](../../claims/Yin_C_G0933_v234.md#index) | I checked the integral basis convention and the separate change on each coefficient. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | I checked the universal coefficient congruence reproduced by the companion matrix. |
| [Finding](#finding) | [C926 v1](../../claims/Yin_C_G0926_v1.md#statement) | I checked the singular product rule and its extension here to Hermitian spaces. |
| [Finding](#finding) | [C904 v331](../../claims/Yin_C_G0904_v331.md#statement) | I checked the ascending columns, row Gram determinant and measure correction. |
| [Finding](#finding) | [C904 v331](../../claims/Yin_C_G0904_v331.md#hankel) | I checked (9) for evaluation and the following shift Gram identity for multiplication by the modulus. |
| [Finding](#finding) | [C904 v331](../../claims/Yin_C_G0904_v331.md#subset) | I checked the mean measure of a subset by uniform embedding multiplicity. |
| [Finding](#finding) | [C904 v334](../../claims/Yin_C_G0904_v334.md#blocks) | I checked log determinant concavity, rescaling and the unit contribution. |
| [Finding](#finding) | [C904 v339](../../claims/Yin_C_G0904_v339.md#lengths) | I checked (5) after dividing by the polynomial degree and taking complete blocks of length \(2pk\). |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), strict degree minimality, reciprocity and the argument for every positive power. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | The recorded arXiv 0905.0604v1, Section 1, pp. 1–2, supplies Haar probability and natural logarithms. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local derivation of the root sum with multiplicities and leading coefficient. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | The recorded TIFR edition, Part I, Section 1.2, (1.2), pp. 3–4, covers the nonzero centers and boundary zeros. |
| [Finding](#finding) | [The26b U006](../literature/The26b/Yin_U006.md#the26b-u006) | I checked the recorded trace argument scope for Commutative Algebra, revision ed88ff78, Lemma 161.8, Tag 032L, p. 442. |
| [Finding](#finding) | [Nay18](../literature/Nay18/readme.md#edition) | I checked the attribution of the singleton diagonal bound to arXiv 1704.05421v2, Theorem 1.1, p. 2. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the degree and integral power basis at the statement scope of the author notes of 12 April 2017, pp. 6–7. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked the extension count used in the embedding averages of C933 v253. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked Theorem 2.1, pp. 2–3, for monic rational factors of a monic integer equation in C933 v253. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17)–(19) at the norm descent used for strict records in C933 v35. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed p. 169 for the eventual irreducible unit in C933 v35. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the inspection scope on pp. 169–175 and the inapplicability of the constant endpoint issue. |
