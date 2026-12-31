---
author: Yin
---
# Simultaneous Smith orders and the endpoint coefficients of the corner minor

## Finding

At 2026-12-31T04:07 UTC I independently reviewed the whole working text of [C1008 v3](../../claims/Yin_C_G1008_v3.md#statement) for Sheng Yin.
The SHA-256 of the entire file as read was `F194E7ABF868F179866ECA3ECD18B319A15D9A5F466AA46B5319102C9BDBD75C`.
I found the construction, both bounds in (3), the stronger endpoint estimate and the stated limitations valid.
I found the source attributions sufficient for these uses.

I was a fresh isolated agent delegated by the main agent and had no role in developing the proof or the additional estimate credited in the text to an earlier reviewer.
The assignment supplied the research scope, adoption metadata and the request to check that estimate.
I formed my initial findings from the candidate and the relevant mathematical inputs with assessment histories withheld.
I then checked the cited context, the selection and relevant review evidence for C1008 v1, the source records and the specified passages in the local editions.
I read no separate review of v3 and relied on no earlier verdict for its proof.

### The sign matrices and the tensor product

The displayed $F$ gives $Fp=(2,2,-2,2)^{\mathsf t}$, $Fw=2p$ and $p^{\mathsf t}w=0$.
Thus $PW=0$, $FW=PF=2pw^{\mathsf t}$ and $FWF=4P$.
Multiplication gives $GJ=4I_8$, hence also $JG=4I_8$.
In $SJS$ the two diagonal blocks are $2F^3=8F$ and the upper and lower off-diagonal blocks are $-8P$ and $8P$ respectively.
It follows that $(JS/4)^2=J(8G)/16=2I_8$ and that $G(JS/4)=S$.
This verifies the order of the factors in (4) and the sign condition on each possible tensor factor.

Each common grid cell contributes $2I_8$, each cell in the symmetric difference contributes $R$, and every other cell contributes the identity.
There are exactly $ij$ common cells, including zero when either index is zero.
Consequently the $(i,j)$ block in (2) is $(z/2)^{ij}G_*R_{U_i}R_{\mathcal V_j}=z^{ij}C_{ij}$ with $C_{ij}$ a tensor product of $G$ and $S$.
The two constant changes of basis are invertible, each block has size $8^{s^2}$, and repeating each index $K$ times gives the required nonnegative exponent lists.

### Orders and constant vectors

The tensor permutation acts on both indices, so the determinant of the middle factor is $\det(V_s(x))^K$.
For independent nodes the alternating determinant and the product of their pairwise differences have the same total degree $s(s+1)/2$.
The monomial with successive exponents $0,\ldots,s$ has coefficient one on both sides, fixing the sign before specialization.
Thus (6) is a nonzero polynomial identity.
At a nonzero point the factor $x^i(x^{j-i}-1)$ contributes one precisely when $(\alpha/\gamma)^{j-i}=1$, since the derivative of the second factor there is nonzero.
There are $s+1-h$ pairs of difference $h$.
All the pairs contribute at $\gamma$, giving the maximum $Ks(s+1)/2=ns/2$.

In $\mathbb C[[t]]$ the normalized pivot of least order divides every entry and continues to divide the residual entries after clearing its row and column.
The determinant excludes zero pivots in the successive full-rank blocks.
Reduction modulo $t^q$ preserves the invertible operations, and multiplication by $t^\nu$ has complex nullity $\min(q,\nu)$ on this quotient.
The difference from the preceding nullity, starting with zero, counts exactly the orders at least $q$.
Summing these counts gives the determinant order by the diagonal factorization.

At $\gamma$ the triangular row change to $(Y-1)^i$ extracts $(x-1)^i$ from row $i$.
The remaining matrix at $x=1$ has distinct nodes $0,\ldots,s$ and first row all ones, so its determinant is a unit.
Since $x-1=(z-\gamma)/\gamma$, each order from zero through $s$ occurs precisely $K$ times.
This gives (1), including $N_q=0$ for $q>s$.
At $q=\lfloor(s+1)/2\rfloor$ the ratio $qN_q/n$ is asymptotic to $s/4$, disproving the proposed absolute bound at the fixed nontorsion point $2$.
The identity $\log n=s^2\log 8+\log(s+1)$ gives $r_2\sim n\sqrt{\log n}/(2\sqrt{\log 8})$.

The assertion about constant vectors needs its own calculation because a local change of basis can depend on $t$.
At nonzero $\alpha$ the Euler derivatives through order $q-1$ are a triangular transform of the ordinary derivatives with diagonal $\alpha^h$.
Entrywise differentiation gives $A^hM(\alpha)B^h$.
In the constructed factorization the exterior block matrices commute with their respective exponent matrices.
At $2$ the middle blocks are all identities, so block $i=1$ for columns and block $j=1$ for rows yield exactly (8), and those moments force all the other block equations.
The zeroth moment includes the index zero with coefficient one.
For $1\le q\le s+1$ the first $q$ nodes give rank $qK$ on either side and dimension $(s+1-q)K$ for each solution space.
Multiplication by $B^h$ on columns or by $A^h$ on rows shifts the required moments by $h$, leaving at least the zeroth when $h<q$.
Each joint span therefore lies in a space of dimension $sK$, and $sK/(q\dim E_q)=s/(q(s+1-q))$ tends to zero at the stated middle index.

### Arbitrary exterior matrices and the corner

Equation (2) gives rank $K$ at $\gamma$ for arbitrary constant invertible exterior matrices.
The first block column and first block row are constant and have full column and row rank respectively at any point where $D$ is nonzero.
Their ranks persist at $\gamma$.
The first $K$ columns form a basis of the image there, and projection of the image onto the first $K$ coordinates is surjective by the row rank.
Its matrix in this basis is $C_{00}$, proving invertibility.
Reading the first block of each column expansion now gives (9).
A left kernel of $C_{i0}$ or right kernel of $C_{0j}$ would persist across its entire block row or column by (9) and the scalar monomial factors, contradicting $D\ne0$.
The resulting factors $L_i=C_{i0}$ and $T_j=C_{00}^{-1}C_{0j}$ are invertible.
In $C_{10}^{-1}C_{11}C_{01}^{-1}C_{00}$ the adjacent factors cancel to $\gamma^{-1}I_K$.
All four blocks are rational, so $\gamma=u/v$ in lowest terms with $v>0$ and $H=\max(|u|,v)\ge2$ by infinite order.

For $e=s^2$ the determinant of the two-by-two block matrix after removal of these factors reduces by row subtraction to $((z/\gamma)^e-1)^K$.
The polynomial $Q$ is nonzero and integral, so comparison of its leading coefficient with $v^{eK}$ gives a nonzero rational scalar $c$ in (10).
Its reduced denominator divides both $v^{eK}$ and $|u|^{eK}$ and hence equals one.
The same coprimality gives content $|c|$.
The binomial has $e$ simple roots of modulus $|u|/v$, each contributing with multiplicity $K$ in $Q$.
The leading term contributes $\log|c|+eK\log v$, giving $m(Q)=\log|c|+eK\log H$ even when $|u|<v$.

For a nonzero minor of size $p$, the row Gram matrix on the circle has diagonal $p$ and determinant equal to the squared absolute determinant of the submatrix.
The singleton comparison gives the upper bound $p^p$ at full rank, and the determinant vanishes at lower rank.
Taking the logarithmic mean gives $m(P_0)\le(p/2)\log p$.
With $p=2K$ this yields $e\log H\le\log(2K)$, which together with $H\ge2$ and the maximum order proves (3).

I checked the stronger estimate by tracking the two extreme coefficients separately.
Only the lower right block carries $z^e$.
Degree $eK$ forces every bottom row into the last $K$ columns and leaves the top rows in the first $K$ columns, giving coefficient $\det C_{00}\det C_{ss}$.
Degree zero forces the opposite allocation, giving $(-1)^{K^2}\det C_{0s}\det C_{s0}$ by a swap of the column blocks.
Each product has modulus at most $(K^{K/2})^2=K^K$ by the same Gram comparison on the individual sign matrices.
Equation (10) makes the larger modulus $|c|H^{eK}$, so $|c|\ge1$ gives $s^2\log H\le\log K$.
This also excludes $K=1$ under the infinite-order hypothesis and covers $s=1$, when the corner is the full matrix.

### Scope and source evidence

The maximum over finite families in the disjoint-minor question satisfies $\mathcal H(M)\le n\log n/2$ since the selected sizes sum to at most $n$.
The corner alone gives $\mathcal H(M)\ge Ks^2\log 2\ge r_\gamma\log 2$ in (2) because $2s^2\ge s(s+1)$.
A uniform affirmative answer would imply $r_\alpha=O(n\log n)$.
The constructed examples have $r_2/(n\log n)\to0$.
The unrestricted order estimate and the disjoint-minor question remain open here.
This finding covers the intermediate claim only and gives no Task verdict.

Kra99 (2.1) has the nodes on rows, and transposition followed by $X_{j+1}=x^j$ gives the determinant used here.
Sta16b Theorem 2.1 (4) and (5) apply because the series ring is a principal ideal domain and hence an associate ring.
The candidate proves the particular determinant and Smith reductions locally, so these two citations serve as attribution.
Nay18 Theorem 1.1 supplies the inequality for positive definite complex Gram matrices with disjoint singleton principal blocks.
I checked its hypotheses in both determinant estimates.

Den09 defines the integral with Haar probability measure and mentions Jensen's formula.
The one-variable root sum in the Den09 audit is a deduction from Hay59 (1.2).
I checked the centered display and its boundary treatment in the TIFR electronic edition.
After removing the power of $z$, the polynomial is analytic across the closed unit disk and nonzero at zero.
Adding $\log(1/|\beta|)$ for each interior root $\beta$ to the log modulus at zero cancels exactly the negative root logarithms and retains the leading coefficient.
A circle zero contributes an integrable logarithmic singularity and zero correction.
I accepted the cited established inputs at this scope without a full audit of the original Smith, Hadamard or Jensen proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Multiplicity question](../../claims/Yin_C_G1008_v3.md#origin) | I checked which proposed count the examples test and the role of the signed determinant. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1008_v3.md#statement) | I checked the quantifiers, allowed repetitions, all counts, both constant spaces, the exact translation hypothesis and (1) through (3). |
| [Finding](#finding) | [Sign matrices](../../claims/Yin_C_G1008_v3.md#signs) | I verified both matrix products, invertibility and the quotient square in (4). |
| [Finding](#finding) | [Tensor grid](../../claims/Yin_C_G1008_v3.md#grid) | I checked the intersection count, sign entries, exponent lists and exterior factors in (5). |
| [Finding](#finding) | [Local orders](../../claims/Yin_C_G1008_v3.md#orders) | I checked (6), the maximum multiplicity, Smith exponents, the count for every threshold and both asymptotics. |
| [Finding](#finding) | [Constant vectors](../../claims/Yin_C_G1008_v3.md#moments) | I verified (7) and (8) on both sides, the singular exponent case, ranks and overlap of translates. |
| [Finding](#finding) | [Corner minor](../../claims/Yin_C_G1008_v3.md#corner) | I checked (9) through (11), rationality, content, the integrated bound and the stronger bound from both extreme coefficients. |
| [Finding](#finding) | [Disjoint minors](../../claims/Yin_C_G1008_v3.md#limits) | I checked the general upper estimate, the single corner lower estimate and the conditional implication. |
| [Finding](#finding) | [Source roles](../../claims/Yin_C_G1008_v3.md#sources) | I checked the attribution of the local reductions and the use of the Gram inequality and logarithmic mean. |
| [Finding](#finding) | [C1008 v1 conventions](../../claims/Yin_C_G1008_v1.md#statement) | I checked total measure, leading coefficient, multiplicities and probability arclength. |
| [Finding](#finding) | [C1008 v1 proposal](../../claims/Yin_C_G1008_v1.md#limits) | I checked the signed determinant class and the growth threshold as context. |
| [Finding](#finding) | [Kra99 v3](../../literature/pdf/Kra99--arxiv-v3.pdf#page=5) | I checked page 5, (2.1), its factor argument and the transpose convention for attribution. |
| [Finding](#finding) | [Sta16b v2](../../literature/pdf/Sta16b--arxiv-v2.pdf#page=2) | I checked pages 1–2 and Theorem 2.1 (4) and (5) for Smith equivalence, existence and uniqueness up to units. |
| [Finding](#finding) | [Nay18 edition](../literature/Nay18/readme.md#edition) | I verified the edition and the singleton specialization used for both minor and block bounds. |
| [Finding](#finding) | [Nay18 v2](../../literature/pdf/Nay18--1704.05421v2.pdf#page=2) | I checked pages 1–2, Theorem 1.1, for positive definite complex matrices and disjoint principal blocks. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability convention and the logarithmic integral for nonzero polynomials. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the audit's deduction from centered Jensen and the attribution of the integral definition. |
| [Finding](#finding) | [Den09 v1](../../literature/pdf/Den09.pdf#page=1) | I verified the definition and the scope of the reference to Jensen in section 1, pages 1–2. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the nonzero center, correction signs and treatment of boundary zeros in the cited audit. |
| [Finding](#finding) | [Hay59 TIFR edition](../../literature/pdf/Hay59--tifr17.pdf#page=8) | I checked Part I, section 1.2, printed pages 1–4, including the boundary argument and (1.2). |
| [Finding](#finding) | [R3025](Yin_R_G3025_v1.md#finding) | I checked the selected v1 review only for its coverage of the signed proposal and source interfaces. |
| [Finding](#finding) | [S73 second test](../../strategies/Yin_S_G0073.md#first) | I checked the stated question about simultaneous orders as context. |
| [Finding](#finding) | [S73 multiplicity criterion](../../strategies/Yin_S_G0073.md#mechanism) | I checked the proposed growth comparison as context for the final implication. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited individual decision as context for the assignment. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted normalization and the scope of the two alternatives for context. |
