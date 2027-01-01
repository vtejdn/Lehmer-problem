---
author: Yin
---

# Independent review of quadratic denominators over prescribed fields and extensions

## Finding

I found no mathematical gap in the full [statement and proof of C1022 v13](../../claims/Yin_C_G1022_v13.md#statement).
The two trace conditions characterize the denominators over the value field, the index formula holds over every prescribed finite extension, and the minimum over extensions is attained.
This finding concerns the intermediate Claim alone and makes no Task decision.

I completed this isolated independent review for Sheng Yin at 2027-01-01T08:28 UTC.
I worked in a fresh context and had no role in developing the proof.
I checked the entire working file with SHA-256 `C16CC7C3C1CEA5AAB5A24219BE78BEAFDB4A3E0F0995E1873BF11F62533DE5B4`.
I formed my initial findings from the candidate and the necessary mathematical passages with assessment histories withheld.
The assignment identified the spacing change in v10 in advance.
I received no development discussion, author defense or prior verdict on v13.
Only after forming those findings did I compare the relevant decisions, earlier reviews and local source evidence.

### Integral forms and the trace dual

Homogenization gives the last coordinates of \((U-yV)C=0\) from the derivatives.
The value equation makes the pairing with \(C^{\mathsf T}\) zero, so \(C_0=1\) gives the remaining coordinate.
Conversely the even diagonals of the symmetric integer matrices give integral coefficients in \(X^{\mathsf T}UX/2\) and \(X^{\mathsf T}VX/2\).
Equation (5) then gives both values and the gradient identity.
The construction allows singular matrices, constants and disjoint sums in any finite number of blocks.
Negation gives inverses, and the zero matrices account for the adjoined zero without evaluating a quotient there.

Over \(K\), symmetry makes the pairing through \(U\) of two embedded columns equal to the pairing through \(V\) multiplied by either embedded value of \(y\).
Distinct embeddings differ on \(y\), so both mixed pairings vanish.
For \(t\in R^\vee\) the identity embedding paired with the integral column \(C_t\) therefore gives \(C^{\mathsf T}VC_t=zt\), where \(z=2b\).
Thus \(zR^\vee\subseteq R\), precisely \(z\in\mathfrak D\).
Expanding both copies of \(C_t\) leaves the sums of \(\sigma(zt^2)\) and \(\sigma(zyt^2)\) over embeddings.
Evenness of both integral forms gives both tests in (2).

In the reverse direction \(zt_i^*\) and \(zyt_i^*\) lie in \(R\).
The coefficient of \(t_j\) in the first element is its trace product with \(t_j^*\), giving row \(i\) of \(V\), and the second gives row \(i\) of \(U\).
The tests give the two even diagonals.
For the embedding matrices \(W,W_*\) with embeddings indexing the rows, trace duality gives \(W^{\mathsf T}W_*=I_d\).
The identity entry of \(W_*W^{\mathsf T}=I_d\) gives \(\sum_i t_i^*t_i=1\).
Consequently \(UT=yVT\) and \(T^{\mathsf T}VT=z\), with no degree factor.
This also proves \(z/2\in R\) for any \(z\in\mathfrak D\) passing the tests, before imposing integrality on the half.
The calculation includes \(K=\mathbb Q\) and \(y=0\).

### The extension formula

The splitting in v11 uses invertible fractional ideals to write the identity on the finite torsion-free \(R\)-module \(S\) as \(\sum_\ell s_\ell\lambda_\ell\).
Each ideal summand admits this expansion since finitely many products of elements of the ideal and its inverse can be chosen to sum to one.
Thus no relative integral basis is required.
Applying the maps entrywise preserves \(UC_\ell=yVC_\ell\) since \(y\in R\).
In the expansion of \(C^{\mathsf T}VC/2\) each diagonal contribution is a square times a base denominator or zero.
For each pair the two equal off-diagonal contributions cancel the factor \(1/2\).
Both gradient equations for the bilinear pairing at \((C_\ell,C_j)\) hold by symmetry, so each mixed coefficient lies in \(\mathfrak D\), including zero.
Conversely the bilinear construction at \((bT^*,T)\) realizes every nonzero \(b\in\mathfrak D S\), and the scaling and direct sum operations realize every nonzero sum in (3).

### The two local tests

Changing \(z\) by \(2\mathfrak D\) or \(t\) by \(2R^\vee\) preserves the trace parities because \(\mathfrak D R^\vee=R\) and \(y\in R\).
The completion product in v8 depends here only on the number field, by cofinal prime powers and the Chinese remainder theorem.
The trace is a sum on that product, and the inverse trace matrix identifies the completed dual with the product of the duals.
Reduction of each lattice modulo two is unchanged by completion over \(\mathbb Z_2\).
In particular, one can test \(t\) on any single component while it vanishes modulo twice the dual on all the others.

In \(M\), the distinct valuations modulo \(e\) of the first \(e\) powers of \(\pi\) give the integral power basis over \(R_0\).
Interpolation extracts the last coefficient of \(h\) as the relative trace of \(h/g'(\pi)\).
The reversed scaled basis therefore pairs triangularly with unit diagonal, and self-duality of \(R_0\) identifies the absolute dual with \(g'(\pi)^{-1}\mathcal O_M\).
For \(z=g'(\pi)v\) and \(t=u/g'(\pi)\) the two numerators are \(vu^2\) and \(yvu^2\).
The Eisenstein relation reduces to \(T^e=0\), and reduction of the unramified trace gives the residue field trace.
For \(\bar u=cT^j\), (6) tests the field trace of \(c^2 W_{e-1-2j}\) for each nonnegative index.
The squares cover \(k\) and its trace pairing is nonsingular, even when \(f\) is even.
Every tested coefficient vanishes, and additivity of squaring proves sufficiency for every \(\bar u\).

### Parity and the ideal

The derivative of the defining polynomial at the unramified generator is a unit, so \(dR_0=0\).
The derivation \(q(\pi)\mapsto q'(\pi)\bmod g'(\pi)\) shows that the relation \(g'(\pi)d\pi=0\) accounts for the entire annihilator of \(d\pi\).
Hence \(\operatorname{ord}_w\mathfrak a=(\delta-\operatorname{ord}_w q'(\pi))_+\), with a zero derivative giving exponent zero.
This also gives \(\mathfrak D\subseteq\mathfrak a\) at every prime.
At odd primes \(H\) and \(\mathfrak D\) coincide.

Thus \(r=\min(e,\delta,\operatorname{ord}_w q'(\pi))\) above two.
The first test leaves only exponents of parity \(e\).
The even part of \(\bar y\) preserves this parity, so the second test says exactly that its odd part annihilates \(\bar v\).
If the first odd exponent is \(\ell\), that part is \(T^\ell\) times a unit.
The cutoff \(e-\ell\) has the wrong parity, so the first permitted exponent is \(e-\ell+1\).
The derivative starts at \(\ell-1<e\) modulo two, giving \(r=\ell-1\) since \(\delta\ge e-1\).
In particular \(\ell=1\) leaves no terms.
With no odd exponent the derivative has order at least \(e\).
For odd \(e\) the leading term of \(g'\) has order \(e-1\) and all others have order at least \(e\).
For even \(e\) all terms have order at least \(e\).
Thus the absence of odd terms gives \(r=2\lfloor e/2\rfloor\), including \(r=0\) for \(e=1\).

In both cases the allowed exponents are \(e-r,e-r+2,\ldots,e-2\), with the list empty for \(r=0\).
Taking square roots of the coefficients in \(k\) gives (8) after multiplication by \(g'(\pi)/2\), which carries the ambiguity \(2\mathcal O_M\) into the different.
The order of \(\lambda_w\) is \(\delta-r=\max(\delta-e,\operatorname{ord}_w\mathfrak a)\), precisely the exponent of \(H\), also for \(r=e\).

### Simultaneous lifting and counting

For each \(w\mid2\) take the class of \(2\lambda_w=g'(\pi)\pi^{e-r}\) modulo twice the local different.
These choices satisfy both tests, including the zero class when \(r=0\).
The product decomposition of \(\mathfrak D/2\mathfrak D\) lifts the tuple to a single \(z_0\in\mathfrak D\).
The matrix argument makes \(b_0=z_0/2\) integral and puts it in \(\mathcal B_K\).
Its congruences are exactly \(b_0\equiv\lambda_w\) modulo the respective local differents.

At \(W\mid w\), extension multiplies both ideal exponents by \(e'\), giving difference \(m=e'r_w\le \operatorname{ord}_W2\).
Every summand in the extension formula reduces to \(\lambda_w\) times a square modulo \(\mathfrak D S_W\), and sums preserve this condition since \(2\lambda_w\in\mathfrak D S_W\).
Conversely, lift the local arguments \(u_W\) of the squares in (9) simultaneously to \(s\in S\) modulo all \(\mathfrak P_W^m\) with \(m>0\).
Completion preserves these finite quotients and the distinct global prime powers are coprime, even for several \(W\) over one \(w\).
Then \(s^2b_0\) realizes the entire tuple.
Adding \(\mathfrak D S\) supplies all representatives, with no missing odd component.

For \(m>0\) the class of \(\lambda_w\) attains the valuation of \(H S_W\), and for \(m=0\) the extended different already does so.
This proves the assertion about the generated ideal.
After division by \(\lambda_w\) the local group is the square image in \(S_W/\mathfrak P_W^m\).
Each successive quotient in its filtration has size \(2^{f_w f'}\).
The ring is killed by two, and \(2\operatorname{ord}_W u\ge m\) describes the kernel of squaring.
Since \(m\) is even the image has size \(2^{f_w f'm/2}\), including size one at \(m=0\).
The degree sum \(\sum_{W\mid w}e'f'=n\) gives both indices in (3).
They show that \(\mathcal B_L=HS\) exactly when all \(r_w=0\), equivalently \(H=\mathfrak D\).

### Attainment and checks

Write \(0\ne b\in HS\) as \(\sum_j u_j b_j\) with \(u_j\in S\) and \(b_j\in\mathcal B_L\).
A single finite extension contains square roots of all the finitely many \(u_j\), integral by their monic equations and transitivity.
Scaling the homogeneous columns separately and summing realizes the original \(b\ne0\) there.
For any nonzero denominator, \(bS\subseteq HS\) gives the absolute norm lower bound \([R:H]^n\), since each of the \(n\) ideal summands of \(S\) has quotient of size \([R:H]\) upon multiplication by \(H\).
The proof in v10 applies to any nonzero integral ideal \(H\).
For \(M=[R:H]\), the box with integral basis coordinates between zero and \(\lfloor M^{k/d}\rfloor\) has more than \(M^k\) points.
A nonzero difference \(a_k\in H^k\) has absolute norm at most a fixed basis constant times \(M^k\), by multiplication over the embeddings.
Thus \((a_k)H^{-k}\) has bounded index, and only finitely many such ideals occur since an ideal of index \(q\) contains \(qR\).
Repetition gives \(H^h=(a_{k+h}/a_k)\).
After adjoining an \(h\)-th root \(b\) of \(a_{k+h}/a_k\), the ideals \(bS\) and \(HS\) have equal \(h\)-th powers, hence equal prime exponents.
The equality persists in the further extension realizing \(b\) as a denominator.
Dividing the logarithm by the full absolute degree gives \(\log[R:H]/d\).
At \(n=1\), (3) gives \(\log[H:\mathfrak D]=(\log 2)\sum_{w\mid2}f_wr_w\), yielding (4).

For \(\pi=1+i\) one has \(g'(\pi)=2i\), and the derivatives for \(i,2i\) are \(1,2\) with orders zero and two.
The first case gives the full different over every extension and cost \(\log 2\).
In the second case \(\lambda_w=i\), giving precisely \(0,i\) modulo \(2R\), with \(1\) excluded.
The values at \(i\) are \(-2,i\) and the derivatives are \(2i,1\).
Thus the unit \(i\) attains zero cost over \(K\), and scaling by a square root of \(-i\) gives denominator one.
For the cubic comparison, the test polynomial \(X^3+9X\) has derivative zero at \(\sqrt{-3}\) and value \(6\sqrt{-3}\) with denominator one.
The value field has ramification at three by the Eisenstein polynomial \(X^2+3\), so the loss of the odd part can be nontrivial.

Since \(\sum_{w\mid2}f_we_w=d\), the saving from the bilinear minimum is at most \(\log 2\).
The total natural logarithmic measure in v11 includes \(\log|a|\) for the leading coefficient and counts multiplicities.
Below \(\log 2\) the leading coefficient has absolute value one, and any chosen monic minimal factor of positive measure has unit constant term and all roots of modulus below two.
Bounded degree would allow only finitely many such factors, so the degrees diverge as the positive measures shrink to zero.
Passing from the chosen root to its sum with its inverse loses at most a factor two in degree.
The discriminant estimate gives \(\operatorname{rd}(K)\ge(\pi/4)(d^d/d!)^{2/d}\), whose right side tends to \(\pi\exp(2)/4\).
The resulting lower bound \(\log(\pi\exp(2)/8)>0\) on the limit inferior holds uniformly over the auxiliary fields in v11.
These estimates impose a cost on presentations and supply no upper estimate forcing a Mahler gap.

### Input evidence and limits

I checked the mathematical inputs from v8, v10 and v11 and compared their applicable review findings.
Taking each body through its final newline before assessment history recovered the v8 digest in [R3218](Yin_R_G3218_v1.md#finding) and [R3219](Yin_R_G3219_v1.md#finding) and the v11 digest in [R3224](Yin_R_G3224_v1.md#finding) and [R3225](Yin_R_G3225_v1.md#finding).
For v10 I reproduced the digest in [R3222](Yin_R_G3222_v1.md#finding) and [R3223](Yin_R_G3223_v1.md#finding) by reversing only the documented TeX spacing change in memory.
The change leaves the local differential module and ideal unchanged.
The principalization attribution raised in the v10 findings is supplied by the selected Mil96 passage.
The current Sut18 citation supplies the signature bound used through C904 v296.

I found adequate source evidence for these uses.
I checked the local annihilator calculation in JT26b U001 using \(\operatorname{ord}_w=e_w\nu/\log p\).
The cited ideal factorization applies to these rings of integers because they are Dedekind domains.
I used the recorded edition-specific inspections for the foundational results and checked the deductions at the indicated interfaces.
I did not re-audit the original publications.
The calculation requires no spectral inequality or claim of nondegeneracy.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1022 v13 statement](../../claims/Yin_C_G1022_v13.md#statement) | I checked all hypotheses, the zero convention, (1) through (4) and the two extension quantifiers. |
| [Finding](#finding) | [Integral forms](../../claims/Yin_C_G1022_v13.md#forms) | I checked homogenization, the trace pairings, the converse matrices and integrality of the half. |
| [Finding](#finding) | [Prescribed extension](../../claims/Yin_C_G1022_v13.md#extension) | I checked both inclusions using integral splitting and the bilinear cross terms. |
| [Finding](#finding) | [Local trace tests](../../claims/Yin_C_G1022_v13.md#local) | I checked the separate completed duals and the two coefficient tests in (6). |
| [Finding](#finding) | [Parity](../../claims/Yin_C_G1022_v13.md#parity) | I checked the derivative orders, the cutoff and all cases of (7) and (8). |
| [Finding](#finding) | [Simultaneous classes](../../claims/Yin_C_G1022_v13.md#classes) | I checked the global lift, the square image in (9), the generated ideal and both indices. |
| [Finding](#finding) | [Minimum](../../claims/Yin_C_G1022_v13.md#norm) | I checked realization after further extension and attainment of the normalized lower bound. |
| [Finding](#finding) | [Examples and consequences](../../claims/Yin_C_G1022_v13.md#checks) | I checked both Gaussian examples, the cubic comparison and the uniform limiting estimate. |
| [Finding](#finding) | [Question at two](../../claims/Yin_C_G1022_v13.md#origin) | I checked the distinction between an obstruction in a prescribed field and realization after extension. |
| [Finding](#finding) | [C1022 v11 question](../../claims/Yin_C_G1022_v11.md#scope) | I identified the remaining dyadic ambiguity addressed by v13. |
| [Finding](#finding) | [C1022 v11 conventions](../../claims/Yin_C_G1022_v11.md#statement) | I checked the full integer ring, the different and the absolute discriminant normalization. |
| [Finding](#finding) | [C1022 v11 Hessians](../../claims/Yin_C_G1022_v11.md#quadratic) | I checked the extra homogeneous coordinate, doubled diagonals and Gaussian example. |
| [Finding](#finding) | [C1022 v11 trace argument](../../claims/Yin_C_G1022_v11.md#tensor) | I checked the embedding test giving divisibility by the different. |
| [Finding](#finding) | [C1022 v11 bilinear forms](../../claims/Yin_C_G1022_v11.md#bilinear) | I checked (8), mixed divisibility and realization of the extended different. |
| [Finding](#finding) | [C1022 v11 splitting](../../claims/Yin_C_G1022_v11.md#modules) | I checked the finite module expansion (5) with possibly nonprincipal summands. |
| [Finding](#finding) | [C1022 v11 indices](../../claims/Yin_C_G1022_v11.md#norm) | I checked (9) for arbitrary integral ideals and the principal norm identity. |
| [Finding](#finding) | [C1022 v11 bilinear minimum](../../claims/Yin_C_G1022_v11.md#upper) | I checked attainment and persistence of ideal equality after extension. |
| [Finding](#finding) | [C1022 v11 small measures](../../claims/Yin_C_G1022_v11.md#records) | I checked the root and trace choices, the diverging degrees and the lower limit. |
| [Finding](#finding) | [C1022 v10 differential](../../claims/Yin_C_G1022_v10.md#statement) | I checked the integral chart, the annihilator definition and the comparison with the cubic minimum. |
| [Finding](#finding) | [C1022 v10 local exponents](../../claims/Yin_C_G1022_v10.md#local) | I checked the positive part formula and the zero derivative convention. |
| [Finding](#finding) | [C1022 v10 principalization](../../claims/Yin_C_G1022_v10.md#minimum) | I checked application of the bounded index and root construction to the ideal \(H\). |
| [Finding](#finding) | [C1022 v8 local calculation](../../claims/Yin_C_G1022_v8.md#local) | I checked the field hypotheses, completion product, power basis, interpolation and different bounds in (7) and (8). |
| [Finding](#finding) | [JT26b U001](../literature/JT26b/Yin_U001.md#jt26b-u001) | I checked the local differential formula for the integral representative in arXiv v1, page 7, with uniformizer valuation one. |
| [Finding](#finding) | [Sut21d Lecture 3](../literature/Sut21d/readme.md#edition) | I checked the use of Corollary 3.13 on page 4 for prime factorization and inverse ideals in Dedekind domains. |
| [Finding](#finding) | [Sut21e Lecture 5](../literature/Sut21e/readme.md#edition) | I checked the scope of Corollary 5.27 and Theorem 5.35 for integer rings and the relative degree sum. |
| [Finding](#finding) | [Con26g U001](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked Definition 4.1 and Theorem 4.8 for the inverse trace dual and the absolute determinant. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the finite separable degree sum in Tag 09E8. |
| [Finding](#finding) | [ND26 U002 local sources](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I checked the use of Tags 04GM and 04GG for lifting a simple residue root in a complete valuation ring. |
| [Finding](#finding) | [Mil96 U001](../literature/Mil96/Yin_U001.md#principalization) | I checked the single ideal construction in version 4.03, Chapter V, Remark 3.20. |
| [Finding](#finding) | [C904 v296 discriminant bound](../../claims/Yin_C_G0904_v296.md#degree) | I checked the volume and covolume calculation in (6) for arbitrary signature. |
| [Finding](#finding) | [Sut18 Lecture 14](../literature/Sut18/readme.md#discriminant) | I checked the first inequality of Corollary 14.20 and its complex pair exponent. |
| [Finding](#finding) | [Den09 U001 conventions](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability normalization. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient, zero roots and multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula (1.2) with integrable boundary zeros. |
