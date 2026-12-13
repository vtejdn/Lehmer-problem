---
author: Yin
---

# Independent review of rational frequencies and the sharp rotation bound in C917 v46

<a id="finding"></a>
## Whole-proof finding

**I recommend adoption of [C917 v46](../../claims/Yin_C_G0917_v46.md#statement) at its stated scope.**
At 2026-12-12T23:50 UTC I found no mathematical gap or unresolved necessary input in lines 1–176 of the 9,523-byte candidate with SHA-256 `9D2FC6CDE7842E1761AF8CE96F18E00ECAFB50D87FE0695A20FE8A450B4BB505`.
This covers (1)–(7), the consequences after (2) and (4), sharpness and the final application.
The strict excess is relative to the unrestricted squared distance.
The sharp comparison concerns the two continuous logarithmic norms.
This finding makes no adoption or Task decision.

Yin is the human record author.
I am a separate Codex reviewer who took no part in developing or repairing the proof.
I received the fixed candidate and review scope without proposer discussion, defense or a prior verdict.
I formed my findings from the proof and the necessary mathematical passages before comparing the earlier project reviews listed below.
I checked the interfaces directly and used no earlier verdict to supply a proof step.
This is a mathematical review without proof-assistant verification.

### Spaces, logarithms and the Gram matrix

Both choices of \(I\) are closed under multiplication and exact positive division.
Multiplying by any member of \(I_{\mathbb Q}\) permutes the rational basis and carries \(V_x\) to the correspondingly dilated column.
The distinct terms in each column give squared norm \(2\sum_{l\in I}l^{-2}=\kappa<\infty\).
A common multiple in \(I\) of the finitely many denominators sends all the columns and the whole integer subspace into integer frequencies.
This works for arbitrary \(f\) there by isometry, even with infinite Fourier support.

On probability arclength the two opposite modes give \(\|E_j\|_2^2=2\) for \(j>0\).
Taking real parts in the radial logarithm series gives
\[
 U_j=-\tfrac12\sum_{m\ge1}E_{mj}/m,\qquad
 U_{2j}-2U_j=\sum_{m\ {\rm odd}}E_{mj}/m=L_j .
\]
Square summability gives the quadratic limits and the radial values identify the logarithms off finitely many zeros.
Thus the all-positive column is \(-2U_j\) and the odd column is \(L_j\).
This checks the factors and signs in [C147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) and [C917 v43](../../claims/Yin_C_G0917_v43.md#operator).

For \(a,c\in I\) and \(g=(a,c)\), all positive integer solutions to \(ma=nc\) have \((m,n)=(lc/g,la/g)\), with \(l\in I\) exactly when \(m,n\in I\).
In particular both quotients are odd in the odd case.
The sum of \(2/(mn)\) is \(\kappa g^2/(ac)\).
Dilation by \(bd\) gives the first equality of (5).
For \(u=v_p(a/b)\), reduction gives \(v_p(a)=u_+\) and \(v_p(b)=u_-\), and likewise for \(v=v_p(c/d)\).
For equal signs the difference comes from one part, and for opposite signs the two magnitudes add.
Thus \(|u-v|=|u_+-v_+|+|u_--v_-|\), which factors \(K(ad,bc)\) exactly as claimed.
The integer frequencies of \(V_{a/b}\) occur at harmonic indices \(bt\) with \(t\in I\), giving projection \(V_a/b\).

### Weighted signs, parity and dilation

Give each independent \(\xi_{p,l}\) probabilities \((1\pm1/p)/2\) at \(\pm1\), sharing each factor across all denominators that use it.
This gives \(Z_1=1\), \(\mathbb E Z_b=1/b\) and \(\mathbb E(Z_bZ_d)=\prod_p p^{-|v_p(b)-v_p(d)|}=K(b,d)\) by cancellation of shared factors.
Independence in line 65 applies to the level signs \(\xi_{p,l}\).
Shared factors can correlate the products.
For example, \(\mathbb E(Z_p Z_{p^2})=1/p\) whereas the product of means is \(1/p^3\).
The projection matches the linear term against every allowed \(f\), and (5) matches each quadratic term, including equal numerators or denominators and diagonal terms.
This proves (2) for arbitrary signed integral coefficients.

Every sign is one modulo two, and adding coefficients at the same numerator preserves their total modulo two even when they cancel.
In line 94 the quantity bounded by its mean is the **squared** norm, so taking square roots gives a realization of no larger norm.
The finite probability space suffices, including the empty list.
Rounding and the reverse inclusion prove equality of all three infima without assuming attainment.
For \(q\in I\), division of indices by \(q\) takes \(f(z^q)\) back to \(f\) and an integer correction to an admissible rational one.
Dilation takes any integer correction at \(f\) to an integer one at \(f(z^q)\).
Both maps preserve total parity, proving (4) also for \(q=1\).

### Strict excess

With \(r=1/p\), let \(H_i=\prod_{l=1}^i\eta_l\) for the independent replacement trials with \(\Pr(\eta_l=1)=r\) and \(\Pr(\eta_l=0)=1-r\).
Then \(H_0=1\), \(\mathbb E H_i=r^i\) as before, and \(H_i H_j=H_{\max(i,j)}\) since every trial is idempotent.
Thus the loss in the joint moment is \(r^{|i-j|}(1-r^{\min(i,j)})\), zero if either level is zero.
Expanding the parenthesis as \(\sum_{k=1}^{\min(i,j)}(1-r)r^{k-1}\) leaves the original moment factor at every prime.
The linear terms are unchanged.
By (5) summing over ordered pairs therefore gives exactly (6), a finite sum of nonnegative terms even with mixed coefficient signs.

For \(k=1\) the restricted support is nonempty.
At the smallest reduced index in this support the basis coefficient is the nonzero integer from that column since every other selected column starts higher.
This costs at least two in squared norm.
The revised realizations are integral and have squared norm at least \(D(f)^2\), proving (3) for each eligible prime separately.
If \(q\nmid j\), then \(j/q\) has denominator \(q/(q,j)>1\), and distinct \(j\)'s remain distinct.
Hence the excess over \(D(f(z^q))^2\) is at least one, and at least \(4/3\) for odd \(I\).
A zero trial can erase a single coefficient and change parity.
Indeed for odd \(I\), \(f=0\) and sole coefficient one at \(1/3\), the squared cost is \(\kappa=D_1(0)^2\) by the minimum below.
A positive excess over the prescribed-parity distance would fail.

### Exact rotation formula and sharpness

Factoring \(z^n-1\) over the divisors of \(n\) and inverting gives
\(\log|\Phi_n(z)|=\sum_{d\mid n}\mu_{\rm M}(n/d)U_d\) almost everywhere.
Both directions use finite integral lists, allow negative exponents and ignore a global sign.
Common factors may be canceled before applying C147 v130, including the empty quotient.

For odd \(j\) and \(l\le k\), the harmonics of \(U_{2^l j}\) in the \(2^k\) layer have multipliers \(2^{k-l}m\) with \(m\) odd.
Their coefficients are \(-2^{l-k-1}/m\), and \(l>k\) contributes nothing.
Consequently the squared cost is
\[
 \|f-L(u)/2\|_2^2+
 \sum_{k\ge1}4^{-k-1}\|L(w^{(k)})\|_2^2,\qquad
 w^{(k)}=\sum_{l=0}^k 2^l c^{(l)},\quad u=c^{(0)} .
\]
The ranges of frequencies with distinct exact powers of two are orthogonal, dilation preserves the norm, and \(f\) lies entirely in the first layer.
The lists stabilize because \(c\) has finite support.
Each tail list is congruent to \(u\) **entry by entry**, so the tail is bounded below by \(1/12\) times the infimum of \(\|L(w)\|_2^2\) in that class, since \((1/16)/(1-1/4)=1/12\).
Conversely \(c^{(0)}=u,\ c^{(1)}=(w-u)/2\) and zero higher lists realize every admissible pair with constant tail \(w\).
This proves the equality in (7) without independent choices of successive layers or a minimizing list.

The identity for \(L_j\) gives \(B\le D\).
The integral corrections \(-(u\pm w)/2\) have average squared cost
\(\|f-L(u)/2\|_2^2+\|L(w)\|_2^2/4\).
This lies between \(D(f)^2\) and three times the objective for the pair, proving the upper comparison by infimization.

Here \(\kappa\) is the odd sum, bounded above by \(2(1+1/9+1/6)=23/9\) by the stated decreasing integral comparison.
A single column with a nonzero integral multiplier costs at least \(\kappa\) in squared norm.
A first multiplier of modulus at least two costs at least eight at its own frequency.
Otherwise, with two or more occupied indices, the only possible earlier contribution at the second is from an odd multiple at least three, of modulus at most \(1/3\).
The first two frequencies then cost at least \(2(1+4/9)=26/9>\kappa\).
For \(f=L_1/2\), doubling any corrected vector gives first coefficient \(1+2c_1\ne0\).
Thus \(D(f)^2=\kappa/4\), with the zero correction attaining it.
The pair \(u=w=e_1\) gives \(B(f)^2\le\kappa/12\) and the comparison forces equality, attaining the factor \(\sqrt3\).

### Application, sources and limits

In [v43](../../claims/Yin_C_G0917_v43.md#statement) the full conjugate lists give real coefficients, so inversion on the circle preserves both moduli.
Negation interchanges \(X,Y\).
Each exterior factor satisfies \(|1-\gamma z|=|\gamma|\,|1-z/\bar\gamma|\) there.
For \(|\rho|\le1\) the reflected logarithm has coefficient \(-\rho^n/(2n)\) at each positive frequency \(n\) by the same radial argument.
Thus \(f=a^{-1}\log|X/Y|\) is real and square integrable, with only odd cosine modes by the two symmetries.
The corrected logarithm divided by \(a\) is \(f+\log|A/B|\), so (7) applies with precisely the unrestricted cyclotomic quotients and the odd \(L_j\) corrections.
The comparison supplies neither a degree-uniform bound nor a comparison for \(\log|A^aX-B^aY|\).
It gives no grid estimate or completion of [G0001](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth).

I found the source coverage adequate for these uses.
In [Lewko and Radziwiłł, arXiv:1408.2334v1, p. 1, (1)](../../literature/pdf/LR17b--arxiv.pdf#page=1) the summand at \(\alpha=1\) is \(K\).
The [LR17b unit](../literature/LR17b/Yin_U001.md#lr17b-u001) computes \(K/12\) for the centered sawtooth by harmonic matching.
The candidate computes its own normalization and rational extension.
Neither the averaged normalization in (4) on p. 3 nor the maximal estimate of Theorem 5 on p. 5 enters the proof.
I did not audit those external proofs.
The rational coordinates of v43 and the continuous prime phases of C147 v212 supply motivation and comparison only.
I found no circular reliance.

After the independent checks I compared [R1383](Yin_R_G1383_v1.md#finding) and [R1566](Yin_R_G1566_v1.md#finding) on the binomial and odd expansions and [R1538](Yin_R_G1538_v1.md#finding) on the phase comparison.
I also compared the factor passages of [R1162](Yin_R_G1162_v1.md#finding), [R1483](Yin_R_G1483_v1.md#finding) and [R1551](Yin_R_G1551_v1.md#finding).
The current v43 proof before its assessment reproduces R1566's digest on omitting the single definition label line.
The current v32 prefix differs from R1551's recorded digest.
I checked the required boundary calculation directly in [v32](../../claims/Yin_C_G0917_v32.md#coordinates), file SHA-256 `712ACE98C34D00708220A2DB6E0740AF8C90F3CA06717B065928439F01A71CB6`.
No whole-proof conclusion on those other versions is needed or given here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v46 statement](../../claims/Yin_C_G0917_v46.md#statement) | Both index sets, all definitions, circle identification, (1)–(4), all infima, parity and the squared excess after dilation. |
| [Finding](#finding) | [v46 signs](../../claims/Yin_C_G0917_v46.md#signs) | Entire proof of (5), projection, joint law, (2), parity, both comparisons of infima and (4). |
| [Finding](#finding) | [v46 strict estimate](../../claims/Yin_C_G0917_v46.md#strict) | Full replacement argument, (6), least frequency, (3), the one-unit bound and loss of parity. |
| [Finding](#finding) | [v46 rotation](../../claims/Yin_C_G0917_v46.md#rotation) | Statement and proof of (7), finite signed products, exact layers, congruences, both bounds, sharp example and rotated application. |
| [Finding](#finding) | [Binomial coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Finite cyclotomic quotient inversion, signs and quadratic Fourier expansion only. |
| [Finding](#finding) | [Odd columns](../../claims/Yin_C_G0917_v43.md#operator) | Circle orthogonality, probability normalization and series for the circular-unit logarithm only. |
| [Finding](#finding) | [Rotated pair](../../claims/Yin_C_G0917_v43.md#statement) | Definitions of the products, symmetry of the real logarithm and scaling of the continuous correction. |
| [Finding](#finding) | [Circle coefficients](../../claims/Yin_C_G0917_v43.md#sampling) | Reflected linear factors and circle modes only. |
| [Finding](#finding) | [Odd ratios](../../claims/Yin_C_G0917_v43.md#joined) | Signed binomials and identification of the corrected norm only. |
| [Finding](#finding) | [Boundary expansion](../../claims/Yin_C_G0917_v32.md#coordinates) | Quadratic convergence and real parts of linear-factor logarithms in (4). |
| [Finding](#finding) | [Fourier convention](../../claims/Yin_C_G0909_v7.md#coefficients) | Reflected positive coefficients and factor of one half only. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0917_v5.md#coefficient) | Individual exterior factor and boundary modulus only. |
| [Finding](#finding) | [Gcd matrix](../literature/LR17b/Yin_U001.md#lr17b-u001) | Attribution and the harmonic matching kernel only. |
| [Finding](#finding) | [Rational coordinates](../../claims/Yin_C_G0917_v43.md#aliases) | Motivating occurrence of reduced odd fractions only. |
| [Finding](#finding) | [Multiplicative phases](../../claims/Yin_C_G0147_v212.md#rough) | Comparison with independent uniform prime variables and orthogonal monomials only. |
