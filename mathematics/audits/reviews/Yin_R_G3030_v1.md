---
author: Yin
---

# Independent review of simultaneous large Smith orders in C1008 v3

## Finding

At 2026-12-31T03:54 UTC I independently reviewed the entire working candidate [C1008 v3](../../claims/Yin_C_G1008_v3.md#statement) for Sheng Yin.
The SHA-256 of the reviewed file was `B4178C5B3A28E83F0F3F8AEC0B6C6296E4AB8616B78A3D0C5205984A2A19655A`.
I found no mathematical gap in (1)–(11) or in the stated implications for disjoint minors.
The family disproves the simultaneous count bound at the fixed nontorsion zero \(2\).
The growth rate for the largest nonzero root multiplicity is optimal in the class specified by (2) with the stated block exponents.
The attribution of the root formula needs the distinction below.

I worked as a delegated agent in a fresh context and took no part in developing the argument.
The assignment identified earlier adoptions including C1008 v1 and supplied no prior verdict on v3, development dialogue or defense.
I formed my initial findings from the candidate and the cited mathematical inputs with assessment histories excluded.
I then compared the relevant v1 decision, R3025 passages, source evidence and the cited Task and strategy context.
I checked the identities algebraically and cross-checked the small sign matrices and four tensor cell cases by exact arithmetic.

### Sign matrices and exponents

Direct multiplication gives \(H^2=2I_2\), \(F^{\mathsf t}=F\), \(F^2=4I_4\), \(Fp=(2,2,-2,2)^{\mathsf t}=2w\) and \(Fw=2p\).
Since \(p^{\mathsf t}w=1-1-1+1=0\), both \(PW\) and \(WP\) vanish.
Thus \(FW=PF=2pw^{\mathsf t}\) and \(FWF=4P\).
The diagonal blocks of \(GJ\) are \(4I_4+PW\) and its off-diagonal blocks are \(FW-PF\) and \(PF-FW\).
This gives \(GJ=JG=4I_8\).
Multiplying \(J\) on both sides by \(S\) gives diagonal blocks \(2F^3=8F\) and upper and lower off-diagonal blocks \(-2FWF=-8P\) and \(2FWF=8P\).
Hence \(R=JS/4\) satisfies \(GR=S\) and \(R^2=J(8G)/16=2I_8\).

In one cell the two indicators \(a,b\) give \(GR^aR^b=2^{ab}GR^{a+b-2ab}\).
After removal of the scalar, the remaining matrix is \(G\) or \(S\), each a sign matrix.
Exactly \(ij\) cells lie in both initial strips, including zero cells when either index is zero.
Thus \(L_iT_j=2^{ij}C_{ij}\), with invertible constant \(L_i=G_*R_{U_i}\) and \(T_j=R_{\mathcal V_j}\) of size \(K=8^{s^2}\).
The middle block \((z/2)^{ij}I_K\) gives precisely \(z^{ij}C_{ij}\) after multiplication.
Repeating each row label \(i\) and column label \(j\) exactly \(K\) times realizes the required products \(a_u b_v\).

### Local orders and the count

Swapping the tensor coordinates in both the row and column bases decomposes the middle matrix into \(K\) copies of the Vandermonde matrix without changing the determinant sign.
In independent nodes the alternating determinant is divisible by every node difference, and their product has the full degree \(s(s+1)/2\).
The monomial with successive exponents \(0,\ldots,s\) has coefficient one on both sides.
Substitution of \(x^j\) gives (6) with a nonzero polynomial product.
For \(\alpha\ne0\) the factor \(x^i\) is a unit and a root of \(x^h-1\) is simple since the derivative with respect to \(z\) is \(hx^{h-1}/\gamma\).
There are \(s+1-h\) pairs with difference \(h\), so the maximum occurs at \(\gamma\) with order \(Ks(s+1)/2=ns/2\).
The term \(h=1\) forces \(\alpha=\gamma\) for equality.

Over \(\mathbb C[[t]]\) a least-order pivot divides every entry, including every entry remaining after elimination.
Iteration gives ordered powers of \(t\), and the nonzero determinant excludes a zero pivot on the remaining diagonal.
On reduction modulo \(t^q\), multiplication by \(t^\nu\) has kernel of complex dimension \(\min(q,\nu)\).
The invertible basis changes descend to this quotient, so successive differences of the nullities give \(N_q\), and summing the counts gives the determinant order.

At \(\gamma\) the unit triangular row change evaluates \((Y-1)^i\) at \(Y=x^j\).
Removing \((x-1)^i\) from row \(i\) leaves the powers of \([j]_x\), with the zeroth row identically one even at \(j=0\).
At \(x=1\) the nodes are the distinct integers \(0,\ldots,s\), so the remaining matrix is invertible over the power series ring.
Since \(x-1=t/\gamma\), each order \(0,\ldots,s\) occurs \(K\) times.
This gives \(N_q(2)=K\max(s+1-q,0)\), including the zero tail.
With \(b=s+1\) and \(q=\lfloor b/2\rfloor\), the ratio \(qN_q(2)/n=\lfloor b^2/4\rfloor/b\) diverges while the zero stays fixed.
For \(s=1\) the two orders are \(0,1\) and the multiplicity is \(K\).

### Constant vectors

For \(\theta=z\,d/dz\), the multiplier on entry \(uv\) after \(h\) applications is \((a_ub_v)^h\), with multiplier one at \(h=0\).
The triangular change from ordinary derivatives has diagonal \(\alpha^h\ne0\), giving exactly (7).
In (5) the outside block diagonal matrices commute with \(A\) on the left and \(B\) on the right, respectively.
At \(2\) the middle matrix has identity blocks throughout.
In coordinates \(Tc=(y_j)\) and \(dL=(w_i)\), the equations become \(i^h\sum_j j^h y_j=0\) and \(j^h\sum_i i^h w_i=0\).
Choosing the outer index one recovers each moment, and vanishing of the moments implies every block equation, including those at index zero.
This avoids any inversion of \(A\) or \(B\).
The nodes \(0,\ldots,q-1\) give rank \(qK\) on either side for \(1\le q\le s+1\), hence dimension \((s+1-q)K\).
Multiplication by \(B^h\) or right multiplication by \(A^h\) shifts moment indices by \(h\), so the first \(q-h\) moments still vanish for \(0\le h<q\).
All translates on the respective sides therefore lie in \(E_1\) or \(F_1\).
At the indicated middle index the ratio \(sK/(q\dim E_q)=s/[q(s+1-q)]\) tends to zero.

### Arbitrary constant changes of basis and the corner

Equation (2) gives rank \(K\) at \(\gamma\) for any allowed exterior matrices.
The constant first block column has full column rank and the constant first block row has full row rank, since a dependence in either would persist for all \(z\).
The first \(K\) columns therefore span the image at \(\gamma\), whose projection to the first \(K\) coordinates is surjective by the row rank.
Their projection is \(C_{00}\), which is consequently invertible.
Solving for the coordinates of block column \(j\) in these columns gives \(C_{00}^{-1}C_{0j}\), proving (9).
A left kernel of \(C_{i0}\) or a right kernel of \(C_{0j}\) would then persist across the corresponding block row or column for every \(z\), since \(\gamma\ne0\).
Thus all the boundary blocks and hence all the blocks are invertible.

Using the recovered factors \(L_i=C_{i0}\), \(T_j=C_{00}^{-1}C_{0j}\), the products \(C_{10}^{-1}C_{11}\) and \(C_{01}^{-1}C_{00}\) are \(\gamma^{-1}T_0^{-1}T_1\) and \(T_1^{-1}T_0\).
In this order they give \(\gamma^{-1}I_K\) over \(\mathbb Q\).
This forces \(\gamma=u/v\) in lowest terms with \(v>0\), and infinite order excludes both signs of one, so \(H_\gamma=\max(|u|,v)\ge2\).

On indices \(0,s\), removing the four invertible factors and subtracting the first block row leaves the second diagonal block \(((z/\gamma)^{s^2}-1)I_K\) and zero below the first.
For \(e=s^2\) the resulting nonzero integral determinant is \(Q=c(v^ez^e-u^e)^K\).
The leading coefficient gives rational \(c\), and its denominator divides both \(v^{eK}\) and \(|u|^{eK}\).
Coprimality gives integral \(c\ne0\) and content \(|c|\).
The \(e\) distinct roots of modulus \(|u|/v\) each occur \(K\) times, so the leading coefficient contributes \(\log|c|+eK\log v\) and the root terms give \(m(Q)=\log|c|+eK\log H_\gamma\) in total.
This includes negative \(u\) and \(|u|<v\).

For any nonzero minor of size \(p\), the row Gram matrix on the circle has diagonal \(p\) and determinant the squared absolute value of the minor.
Singleton blocks in Nay18 give the bound \(p^p\) for independent rows, and dependence gives zero.
After a power of \(z\) is stripped off, the remaining polynomial is nonzero at the center and analytic on a neighborhood of the closed disk.
Each circle zero of multiplicity \(k\) at angle \(\phi_0\) contributes locally \(k\log|\phi-\phi_0|+O(1)\), which is integrable.
Thus the probability mean of the logarithm is at most \((p/2)\log p\), including \(p=1\).
Taking \(p=2K\) proves \(s^2\log H_\gamma\le\log(2K)\) and hence (3).

A term of degree \(eK\) in the corner determinant uses one entry of \(z^e C_{ss}\) in each of the last \(K\) rows, leaving the first \(K\) columns for the first \(K\) rows.
A constant term uses the first \(K\) columns in the last \(K\) rows, leaving the last \(K\) columns for the first \(K\) rows.
Thus the absolute leading and constant coefficients are \(|\det C_{00}\det C_{ss}|\) and \(|\det C_{0s}\det C_{s0}|\), respectively.
Each product is at most \(K^K\) by the same row estimate.
Their maximum is \(|c|H_\gamma^{eK}\), so even \(s^2\log H_\gamma\le\log K\) follows.
This excludes \(K=1\) and shows that the numerical bound in (3) admits improvement.
The growth order is sharp since \(\log n=s^2\log 8+\log(s+1)\) in (1), giving \(r_2=\Theta(n\sqrt{\log n})\) and \(r_2/(n\log n)\to0\).

### Scope and source completeness

A maximizing family exists because there are finitely many minors and \(D\ne0\).
Disjointness gives \(\sum_\ell p_\ell\le n\), hence \(\mathcal H(M)\le n\log n/2\).
In (2) the corner alone gives \(\mathcal H(M)\ge Ks^2\log 2\ge r_\gamma\log 2\) since \(2s\ge s+1\).
The proposed general inequality would imply \(r_\alpha=O(n\log n)\).
Both that inequality and the unrestricted order estimate remain open here.
The [simultaneous orders question](../../strategies/Yin_S_G0073.md#first) and [multiplicity test](../../strategies/Yin_S_G0073.md#mechanism) supply context only.
This finding gives no Task verdict.

I checked the cited local editions of Kra99 and Sta16b for attribution and verified the Vandermonde and Smith arguments above directly.
I accept the singleton comparison in Nay18 and the centered Jensen formula in Hay59 at the hypotheses checked above.
I inspected their statements and the treatment of boundary zeros in Hay59 without reauditing the full source proofs.
There is one attribution issue in the sentence introducing (11).
In §1 on pp. 1–2 of Den09, arXiv v1, Deninger defines the Haar probability integral and mentions Jensen's formula.
The explicit one-variable root formula appears in the linked Den09 audit as a consequence of Jensen's formula and is absent from those two source pages.
Indeed, for \(f(z)=a\prod_j(z-\beta_j)\) after removing zero roots, Hay59 (1.2) at radius one adds \(\sum_{|\beta_j|<1}\log(1/|\beta_j|)\) to \(\log|f(0)|=\log|a|+\sum_j\log|\beta_j|\).
This yields exactly the root formula with leading coefficient used in (11).
The precise attribution is to Den09 for the normalization and Hay59 for the formula via this calculation.
The linked evidence suffices for the mathematics.

### Confirmation of the two revisions

At 2026-12-31T03:59 UTC I checked the two changes in [C1008 v3](../../claims/Yin_C_G1008_v3.md#corner) at SHA-256 `F194E7ABF868F179866ECA3ECD18B319A15D9A5F466AA46B5319102C9BDBD75C`.
Each supplied replacement occurred once, and reversing just those replacements in memory recovered the exact digest recorded at the start of this finding.
The attribution concern is resolved.
The [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) specifies the probability integral, and the [root calculation](../literature/Den09/Yin_U001.md#root-formula-scope) correctly derives (11) from [Hay59, Part I, §1.2, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) with the leading coefficient retained.

The added paragraph accurately credits and reproduces my earlier corner estimate.
In each determinant term the bottom \(K\) rows select one entry apiece, all from the right block at degree \(eK\) and all from the left block at degree zero.
This forces the complementary columns in the top rows and gives the two stated determinant products up to sign.
The [singleton block inequality](../literature/Nay18/readme.md#edition) bounds each product in modulus by \(K^K\).
Equation (10) and \(|c|\ge1\) therefore give \(\max(|u|,v)^{s^2K}\le K^K\), as claimed.
I checked the incorporation of my own observation here, so the independent review above retains its original scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1008_v3.md#origin) | I checked the proposed count and the role of the signed determinant test. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1008_v3.md#statement) | I checked both quantifier ranges, repeated exponents, the fixed zero, both constant spaces and the exact hypothesis of (3). |
| [Finding](#finding) | [Sign matrices](../../claims/Yin_C_G1008_v3.md#signs) | I verified the products with the two rank-one matrices and both identities in (4). |
| [Finding](#finding) | [Tensor construction](../../claims/Yin_C_G1008_v3.md#grid) | I checked all cell states, the overlap exponent, the signs and the constant invertible factors in (5). |
| [Finding](#finding) | [Diagonal orders](../../claims/Yin_C_G1008_v3.md#orders) | I checked (6), the maximum multiplicity, the quotient nullities, the local basis change and the divergent count ratio. |
| [Finding](#finding) | [Constant columns and rows](../../claims/Yin_C_G1008_v3.md#moments) | I verified (7) and (8), the ranks on both sides and the common dimension bound for the shifts. |
| [Finding](#finding) | [Rationality and corner](../../claims/Yin_C_G1008_v3.md#corner) | I checked the rank argument for general exterior factors, the ordered scalar product, (9)–(11), the minor estimate and sharpness in order. |
| [Finding](#finding) | [Disjoint minors](../../claims/Yin_C_G1008_v3.md#limits) | I checked the upper sum, the corner lower bound and the conditional implication for unrestricted multiplicities. |
| [Finding](#finding) | [Source use](../../claims/Yin_C_G1008_v3.md#sources) | I distinguished the local proofs, the accepted external statements and the scope of the Den09 citation. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_G1008_v1.md#statement) | I checked only the total logarithmic measure convention, probability arclength and multiplicities. |
| [Finding](#finding) | [Signed determinant proposal](../../claims/Yin_C_G1008_v1.md#limits) | I checked the determinant class, the row norm estimate and the threshold used for comparison. |
| [Finding](#finding) | [Earlier decision](../../claims/Yin_C_G1008_v1.md#decision-adjugate-calibration) | I checked the conditional scope of the signed determinant test and the selected source evidence. |
| [Finding](#finding) | [R3025](Yin_R_G3025_v1.md#finding) | I compared the prior v1 finding and its bindings for normalization and the signed determinant estimate after forming my findings. |
| [Finding](#finding) | [Kra99](../../literature/pdf/Kra99--arxiv-v3.pdf#page=5) | I checked arXiv v3, p. 5, (2.1), its factor argument and the transposed node convention. |
| [Finding](#finding) | [Sta16b](../../literature/pdf/Sta16b--arxiv-v2.pdf#page=2) | I checked arXiv v2, pp. 1–2, Theorem 2.1 (4) and (5) for existence and uniqueness up to units over the local principal ideal domain. |
| [Finding](#finding) | [Den09 audit](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability integral, the natural logarithm, the leading term and the treatment of zero roots. |
| [Finding](#finding) | [Den09 text](../../literature/pdf/Den09.pdf#page=1) | I compared arXiv v1, §1, pp. 1–2 with the root formula recorded in the source unit. |
| [Finding](#finding) | [Hay59 audit](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered mean and the boundary qualification for nonzero polynomial minors. |
| [Finding](#finding) | [Hay59 text](../../literature/pdf/Hay59--tifr17.pdf#page=8) | I checked the TIFR electronic edition, Part I, §1.2, printed pp. 1 and 4 for the zero convention and (1.2). |
| [Finding](#finding) | [Nay18 edition](../literature/Nay18/readme.md#edition) | I confirmed the exact edition and singleton block specialization for complex positive definite matrices. |
| [Finding](#finding) | [Nay18 text](../../literature/pdf/Nay18--1704.05421v2.pdf#page=2) | I checked arXiv v2, pp. 1–2, Theorem 1.1 on the positive definite row Gram matrix. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited continuation as context for the intermediate result. |
| [Finding](#finding) | [Common objective](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the original unrestricted question and total measure normalization solely to delimit this finding. |
