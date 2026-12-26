---
author: Yin
---

# Sparse recurrence errors at prime periods of a degree record

## Finding

At 2026-12-26T06:17 UTC I found the full [C933 v115 statement](../../claims/Yin_C_G0933_v115.md#statement) and proof supported under the stated hypotheses.
The interval count (1) holds uniformly over the indicated points, centered lifts and covers for each admissible sequence of \(T\).
The divergence (3) uses the additional length hypothesis (2).
I found no unresolved mathematical step in this argument.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context with no role in developing or repairing the proof.
I received the fixed input, the review questions, the original objective, the startup and allocation facts and the predecision digest for v114.
I verified SHA-256 `4A2951648D1A28D6404CFCCD94BED4261738D6F8BFA688352042E967107248B1` for all 7,904 bytes of the working v115, lines 1–146.
I formed my initial findings from the candidate and the relevant mathematical arguments before consulting earlier decisions, review findings and source inspection evidence.
I used no development dialogue, author defense, drafts, profiles or coordination lists.
I checked the interval input directly on the 9,500-byte v114 with SHA-256 `6CD63C0908B64EB53A312922B11EC6A02928D000E07E20A2C2CAC8A988E54746`, independently of any assessment appended to that text.

### Record minimum and substitution

In v35 (9) the minimum includes competitors of degree exactly \(d\).
Below \(\log 2\) the monic record has no zero root by strict decrease, and its nonzero integral constant term has modulus at most \(e^\mu<2\).
A proper factorization would give a factor \(F\) of lower degree with \(0<m(F)\le\mu\), by additivity and nonnegativity.
Thus the eventual unit and irreducibility assumptions hold, and a torsion root is impossible since \(\mu>0\).

For every \(r\ge1\), choose \(\beta^r=\alpha\).
Then \(\beta\) is integral as a root of the monic \(P(X^r)\), and \(K=\mathbb Q(\alpha)\subseteq\mathbb Q(\beta)\).
The relative norm \(\gamma=N_{K(\beta)/K}\beta\) is integral and satisfies \(\gamma^r=\alpha^e\) for \(e=[K(\beta):K]\le r\).
Counting all embeddings of \(K\) gives
\[
 [K:\mathbb Q(\gamma)]m(\gamma)
   =\sum_{\sigma:K\hookrightarrow\mathbb C}\log^+|\sigma\gamma|
   =\frac er\sum_\sigma\log^+|\sigma\alpha|
   =\frac er\mu .
\]
Integrality removes the leading-coefficient term, and the index counts the repetitions of each conjugate.
Hence \(e<r\) would yield a positive competitor of degree at most \(d\) with measure strictly below \(\mu\), even if \(\gamma\) generated all of \(K\).
It follows that \(\beta\) has degree \(rd\) and its monic minimal polynomial is \(Q=P(X^r)\).
Each nonzero root of \(P\) contributes \(r\) preimages, each with \(1/r\) of its positive logarithmic contribution.
This proves (4) for arbitrary positive integers, including composite \(r\).

### Pressure at all lengths

If \(X^j\equiv B_j(X)\pmod P\) with \(\deg B_j<d\), the substituted remainder \(X^iB_j(X^r)\) has degree at most \(r(d-1)+i<rd\) for \(0\le i<r\).
It uses only the \(d\) coordinates congruent to \(i\) modulo \(r\).
The \(r\) disjoint coordinate groups have product Haar law.
For length \(rN+h\), \(0\le h<r\), exactly \(h\) groups have \(N+1\) observations and the rest have \(N\).
In particular \(h=0\) gives the unnormalized identity in (5).

For fixed \(P,r,t\) with \(t\ge0\), the normalized integral \(e^{-Nt}Z_N(P,t)\) is a positive probability by the Poisson expansion of v90.
Zero residues concatenate because the second residue is multiplied by \(X^N\) after a first block of length \(N\).
The resulting superadditivity of \(\log Z_N\) and the upper bound \(Nt\) give convergence per observation to the supremum for both polynomials.
Taking the limit along multiples of \(r\) thus suffices, without requiring \(r\mid n\) at the periodic length or uniform convergence in \(r\).
The exact equality of pressures can then be used for \(r\) depending on the cover.
For a shrinking Salem input, v90 Theorem 1 with exterior count one and \(t=\mu\) gives \(\Psi(P,\mu)/\mu\to1\), hence \(p_P(\mu)=\mu-\Psi(P,\mu)=o(\mu)\).
For general records this is a hypothesis.
No exterior-count bound is imposed on \(Q\).

### The permutation and the size of the containing interval

Since \(R/n=\mu/(d\log(2n))\to0\) and \(R\to\infty\), we have \(n\to\infty\) and eventually \(1\le T<n\).
The cyclic shift has the \(n\)-th roots of unity as eigenvalues, so \(P(S)\) is invertible over the reals.
The error vector is integral by reduction modulo one and cannot vanish for \(x\ne0\).
Thus at least one interval is needed, and discarding empty intervals preserves any violation of (1).

Suppose \(M^{k-1}\le T\).
For \(k>1\) the \(M^{k-1}+1\) vectors in \(M^{k-1}\) half-open boxes give a positive index difference \(r\le M^{k-1}\) with every residual strictly below \(1/M\).
Coincident starts cause no exception, and \(r=1\) works for \(k=1\).
Primality makes \(r\) invertible modulo \(n\).
The coordinate permutation \(U\) defined by \((Uu)_{rj}=u_j\) satisfies \(US=S^rU\), hence \(Q(S)U=UP(S)\) over the reals and modulo one.
It preserves centering and energy, sends \(x\ne0\) to \(Ux\ne0\) and carries \(H_x\) onto \(H_{Ux}\) because the powers of \(S^r\) exhaust the shifts.

Relative to \(rj_1\) choose integer representatives of the transformed starts in \((-n/M,n/M)\).
For an original interval of \(a\) positions, its offsets become \(r q\) with \(0\le q<a\), hence \(0\le rq\le r(a-1)\le cn/4\).
This represents even the wrapped intervals inside one real interval of span at most \(2n/M+cn/4\) before reduction.
Counting integer positions and projecting modulo \(n\) gives a containing interval of \(w\le cn/2+3\) positions, since \(2/M<c/4\).

### The interval rate for the substituted polynomial

Write \(D=rd\), \(y=Ux\), \(v=Uu\) and \(\Delta=\sum_j(1-\cos(2\pi y_j))\).
The polynomial \(Q\) is monic irreducible with nonzero constant term and
\[
 \frac{D\log(2n)}{n\mu}=\frac rR\le\frac TR\longrightarrow0,
 \qquad \frac{p_Q(\mu)}{\mu}=\frac{p_P(\mu)}{\mu}\longrightarrow0 .
\]
In particular \(D/n\to0\).
In v113 (1) the two logarithmic terms of \(B_{n,D}\) are \(O(D\log(2n))\) eventually, and the other terms divided by \(n\mu\) are \(D/n\) and \(\pi^2/(128n)\).
The character average there tests \(F(S)y=0\) on the translates of \(y\), and the disjoint neighborhoods use \(n+D\) observations for separation but \(n\) for the cosine sum.
Thus the estimate uses exactly the subgroup of the point in question and gives
\[
 \frac{\log |H_y|}{n\mu}
 \le 1-e^{-\mu\Delta/2}+o(1)\le 1-c+o(1),
\]
since \(\Delta\le2\pi^2 E(v)\) and \(\mu E(v)\le C\).

I checked the lower bound on this same order implicit in v114 (1).
Translating the point and lift together preserves \(H_y\) and \(E(v)\).
The initial \(D\) entries of the lift determine the point by the monic recurrence modulo one and are rational by finiteness of the periodic group.
Their real recurrence defines a nonzero functional on the field \(\mathbb Q[X]/(Q)\), so its product pairing has nonsingular Hankel matrix \(A\).
The image of \(z\mapsto Az\bmod1\) on \(\mathbb Z^D\) is the initial-coordinate image of \(H_y\) by monic division.
Multiplying \(A\) by a basis matrix of the kernel lattice gives a nonsingular integer matrix, whence \(|\det A|\ge |H_y|^{-1}\).

Suppose the first \(L\) entries agree with the real recurrence, where \(2D\le L\le n\), and set \(b=\lfloor L/(2D)\rfloor\).
Simultaneous unitary triangularization of the \(D\)-row blocks of the first \(bD\) remainder rows preserves the Gram determinant.
In each upper triangular block, row \(i\) vanishes in every column preceding column \(i\), so orthogonalization leaves that diagonal coordinate unchanged.
The determinant of the Gram matrix \(G\) is at least \(b^{D-s}e^{2(b-1)D\mu}\), retaining all \(b\) terms at the circle roots and the appropriate end term elsewhere, with \(s\) the number off the circle.
The larger Hankel matrix uses indices at most \(2bD-2<L\), with each entry of the lift counted at most \(bD\) times.
The isometric factorization and determinant bound of v114 therefore give \(bD E(v)\ge D(|\det A|\det G)^{2/D}\).
Using \(2(b-1)D\ge L-4D\), \(1-2s/D\ge-1\) and \(b\le n\) yields
\[
 \frac Ln\le\frac{\log |H_y|}{n\mu}+\frac{4D}n
       +\frac{D}{2n\mu}\big(\log E(v)+\log n\big)\le 1-c+o(1).
\]
Here \(0<E(v)\le n/4\), so the last error is bounded above by a term tending to zero even with varying \(D\).

If \(w\le n-D\), translating the containing interval to the end leaves \(n-w\) initial zero errors.
One may take \(L=\min(n,n-w+D)\ge2D\), since \(L-D\le n-w\) and eventually \(n\ge2D\).
Thus \(w/n\ge1-L/n\ge c-o(1)\).
If \(w>n-D\), already \(w/n>1-D/n\).
Along any subsequence of violations one can choose one offending point, lift and cover at each index.
The derived lower bound contradicts \(w/n\le c/2+3/n\) for fixed \(c>0\), proving the asserted uniformity without a subgroup size hypothesis.

### Support, minima and scope

With \(T=\sqrt R\) the ratio \(T/R\) tends to zero and the allowed length is at least \(c\sqrt n/4\) eventually.
Taking singletons and logarithms gives \(|\operatorname{supp}(P(S)u)|>1+\log R/(2\log M)\).
Every nonzero integral error contributes at least one to the squared norm, and every cyclic shift preserves the Euclidean norm.
Thus a lift under the cap has at most \(C\ell(P)^2/\mu=o(\log R)\) errors under (2), a contradiction for each fixed \(C>0\) and corresponding fixed \(M\).
The finite group supplies a minimizer whenever its nonzero part is nonempty.
Either centered choice at a tie realizes the squared distance, so any failure of (3) would give such a bounded subsequence, with empty sets excluded by the convention in the statement.

Changing the lift by an integer vector \(z\) adds \(P(S)z\) to its errors, so a support prescribed before centering need not persist.
The result gives no construction at the support threshold, no exclusion at shorter periods without the needed estimates and no decision on the unrestricted Lehmer problem.
It is an intermediate proof review without formal verification or adoption of a Claim or Task decision.

### Source and review evidence

I checked the height convention against the Smy08 unit for arXiv:math/0701397v2, equations (3)–(5), and verified the needed integral case by the embedding count above.
The EPF26 inspection note for Lecture 10, PDF page 8, attributes the simultaneous approximation bound with denominator at most \(M^{k-1}\).
The strict residual follows from the local half-open boxes.
I used the retained source evidence at these scopes without a new inspection of the original PDFs or reliance on the slide's lattice proof.
I found no unresolved source issue affecting these uses.

I checked the selected decisions and the applicable findings, relationships and bindings in R1890, R2039, R2122 and R2128.
The respective first 27,255, 27,933, 21,886 and 12,705 bytes of v35, v90, v107 and v113 match the predecision hashes recorded in those reviews.
I rely on the reviewed fixed-exterior-count transition only for the Salem observation.
The record comparison, pressure identity, invertibility and use of the interval estimate were checked directly here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v115 statement](../../claims/Yin_C_G0933_v115.md#statement) | Full hypotheses, natural total logarithmic measure, quantifiers, (1), the singleton bound and (2)–(3). |
| [Finding](#finding) | [Substitution](../../claims/Yin_C_G0933_v115.md#substitution) | Relative norm, embedding multiplicities, irreducibility for every positive integer, total measure, remainders and (4)–(5). |
| [Finding](#finding) | [Permutation](../../claims/Yin_C_G0933_v115.md#permutation) | Common multiplier, shifts, centered lift, subgroup, cyclic offsets, length rounding, interval rate and uniform contradiction. |
| [Finding](#finding) | [Large periods](../../claims/Yin_C_G0933_v115.md#large) | Integral support, coefficient length, both centered choices and divergence of the minimum. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v115.md#scope) | Dependence on the actual centered errors, absence of an upper construction and remaining scope. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Minimum in (9) including equal degree, irreducible unit reduction and the norm comparison. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height versus total logarithmic measure of an algebraic integer, with repetitions over a larger field. |
| [Finding](#finding) | [C933 v90 Theorem 1](../../claims/Yin_C_G0933_v90.md#statement) | Normalized integral at the measure for the original Salem record with one exterior root. |
| [Finding](#finding) | [C933 v90 limit](../../claims/Yin_C_G0933_v90.md#elementary) | Poisson expansion, concatenation and the limit for each fixed polynomial and intensity without an exterior-count restriction. |
| [Finding](#finding) | [C933 v107 integral](../../claims/Yin_C_G0933_v107.md#statement) | Ascending coefficients, probability Haar measure, unnormalized cosine integral and order of limits only. |
| [Finding](#finding) | [C933 v113 finite estimate](../../claims/Yin_C_G0933_v113.md#statement) | Single-frequency convention, generated subgroup, finite (1) and the full error at degree \(rd\). |
| [Finding](#finding) | [C933 v113 characters](../../claims/Yin_C_G0933_v113.md#dual) | Character test, Poisson means and the two appearances of the same subgroup sum. |
| [Finding](#finding) | [C933 v113 neighborhoods](../../claims/Yin_C_G0933_v113.md#volume) | Extra observations, separation, determinant, symmetric integration and the error in the finite estimate. |
| [Finding](#finding) | [C933 v113 order](../../claims/Yin_C_G0933_v113.md#order) | Real invertibility and finiteness from (6) at every period without the exceptional-prime estimate. |
| [Finding](#finding) | [EPF26 attribution](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | Lecture 10, PDF page 8, simultaneous approximation only. The strict inequality is proved locally. |
| [Finding](#finding) | [C933 v114 recurrence](../../claims/Yin_C_G0933_v114.md#statement) | General irreducible input, length range and (1) with all signatures. |
| [Finding](#finding) | [C933 v114 interval bound](../../claims/Yin_C_G0933_v114.md#cost) | Exact hypotheses of (3) and centered consequence (4) applied to the permuted lift. |
| [Finding](#finding) | [C933 v114 initial matrix](../../claims/Yin_C_G0933_v114.md#initial) | Rational pairing, trivial kernel and the subgroup index in (6). |
| [Finding](#finding) | [C933 v114 Gram determinant](../../claims/Yin_C_G0933_v114.md#gram) | Triangular blocks, surviving diagonal entries and (7) for arbitrary exterior multiplicity. |
| [Finding](#finding) | [C933 v114 Hankel bound](../../claims/Yin_C_G0933_v114.md#hankel) | Index range, multiplicity, determinant and rounding in the derivation of (1). |
| [Finding](#finding) | [C933 v114 support](../../claims/Yin_C_G0933_v114.md#support) | Pressure error, logarithmic energy term, cosine constant and both interval-length cases for (4). |
| [Finding](#finding) | [G0001 objective](../../tasks/Yin_T_G0001_v1.md#contract) | Original measure and scope for comparison only. No completion assessment. |
| [Finding](#finding) | [v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the record statement and its review. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Finding and binding for the record minimum and degree comparison. |
| [Finding](#finding) | [v90 decision](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale) | Selection of Theorem 1 and the elementary limit at their respective scopes. |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | Finding and bindings for the fixed exterior count, evaluation at the measure and fixed-input convergence. |
| [Finding](#finding) | [v107 decision](../../claims/Yin_C_G0933_v107.md#decision-determinant-of-cosine-means) | Selected normalization and limit convention only. |
| [Finding](#finding) | [R2122](Yin_R_G2122_v1.md#finding) | Finding and bindings for the two pressure conventions and order of limits. |
| [Finding](#finding) | [v113 decision](../../claims/Yin_C_G0933_v113.md#decision-periodic-generators-and-pressure) | Selected finite subgroup estimate and periodic order calculation. |
| [Finding](#finding) | [R2128](Yin_R_G2128_v1.md#finding) | Finding and bindings for invertibility, character averaging, packing and the finite error. |
