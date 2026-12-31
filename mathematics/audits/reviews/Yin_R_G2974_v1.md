---
author: Yin
---

# Independent review of rigidity for rescaled divided differences

## Finding

At 2026-12-30T22:59 UTC I found the full mathematical argument of [C1005 v1](../../claims/Yin_C_G1005_v1.md#statement) sound at its stated scope, including the two controls and the sign in (10).
The fixed working file had SHA-256 `E52D6A0B5E258077517654A4E490FBCB312A1E470FCAE47C1C9FD326DCABC887`.
The upper estimate (11) remains unproved.
This is an intermediate proof review and supplies no Task verdict.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh context with no role in developing or repairing this proof.
The assignment supplied the fixed candidate, review questions, scope and background on the ongoing work, including earlier adoption notices.
I formed my initial findings from the candidate and the mathematical passages of its inputs with assessment histories withheld, without proposer dialogue or defenses.
I then compared the relevant fixed decisions, source inspection limits and prior findings with the interfaces used here.

### The two rescalings

Both generators separate the same list of all embeddings, so all off-diagonal slopes are finite and nonzero.
The two products of weights are separately one, and (1) counts ordered pairs with normalization \(d^{-2}\).
A single \(C\) strictly above the finite limsup allows approximate minimizers throughout a tail, even if an infimum is unattained.
The discriminant calculation uses \(d-1\) columns from \(F_y\) and \(d\) from \(F_y'\).
The top row is divisible by \(A_y\), and reduction of the derivative columns leaves a block with determinant \(\prod_i F_y'(y_i)\) by evaluation at the roots.
The other block contributes \(A_y^{d-1}\) up to sign, giving \(A_y|\operatorname{disc}F_y|\) in absolute value.
Thus the discriminant has absolute value at least one.
The ordered sum of logarithmic differences counts each unordered pair twice.
The positive logarithms contribute at most \(d(d-1)\log 2+2(d-1)\sum_i\log^+|y_i|\).
Including the discriminant term \(2(d-1)\log A_y\) gives \(d(d-1)(\log 2+2h(y))\) in (5), even when \(y\) is nonintegral.
Adding the positive logarithms of the \(x\)-differences controls the negative logarithms of the slopes.

For the centered log weights, the sum of the positive parts of \(u_i+v_j\) is at most \(Cd^2+2\sum_{i\ne j}\log^-|L_{ij}|\).
The signed sum vanishes even after removing the diagonal, so doubling this bound controls \(S\).
The row and column sums \((d-1)u_i-v_i\) and \((d-1)v_i-u_i\) give \((d-2)(\|u\|_1+\|v\|_1)\le 2S\).
This gives (6) uniformly over all admissible choices of cost at most \(C\) on the tail \(d\ge3\).
The argument needs no estimate at \(d=2\).

### Phase averages and deletion

Under the stated degree, height and energy assumptions, the representation \(y_n=\epsilon_n x_n^{k_n}\) has quantifiers \(\exists J\ge1\,\exists n_0\,\forall n\ge n_0\,\exists(\epsilon_n,k_n)\) for each sequence, with \(1\le |k_n|\le J\).
The sign \(\epsilon_n\in\{1,-1\}\) and integer exponent can both vary within this bound.
Negating (2) permits a subsequence whose \(r\)-th term excludes all such representations up to exponent magnitude \(r\).
Further diagonal extraction preserves these exclusions and settles every fixed \(m\) for \(yx^m\).
If no fixed torsion value recurs infinitely, every proper algebraic subgroup of \(\mathbb G_m\) meets only finitely many indexed terms because it is finite and torsion.
Degree growth gives this strictness for \(x\) as well.
The height bound \(h(yx^m)\le h(y)+|m|h(x)\) suffices separately for each fixed \(m\).
Every embedding of the smaller field extends with the same multiplicity to \(K\), so Bilu's orbit average uses exactly the required weights.
The phase is bounded and continuous on \(\mathbb C^\times\), yielding uniform angular distribution for \(x\) and zero limiting mean for each strict product.

Two exceptional exponents would fix a nonzero power of \(x\) and bound its degree.
At the sole possible exception \(m_0\), a value \(\pm1\) would give an excluded signed power or \(y=\pm1\) when \(m_0=0\).
The conjugates of any remaining fixed root of unity have mean \(c\) of modulus strictly less than one.
The sign in \(g(z)=cz^{-m_0}\) gives \(\int z^m g(z)\,d\omega=c\,\mathbf 1_{m=m_0}\), including the possibility \(c=0\).
With no exception \(g=0\) works.
These first moments suffice for the squared differences.

The Fejér kernels have unit mass and decay uniformly outside any neighborhood of \(1\), so convolution approximates continuous functions uniformly.
The unweighted average of the difference between the continuous majorant and minorant bounds the arc approximation error in the complex average since \(|w_i|=1\).
The same bound holds in the limiting integral since \(|g|\le1\).
For fixed \(M\), the finitely many endpoint errors can therefore be made arbitrarily small after passing to the limit.
Expanding the ordered squares gives twice the difference of the squared count and squared modulus of the sum in each arc.
Since \(\rho=\|g\|_\infty<1\), each \(|\int_{I_s}g\,d\omega|\le\rho/M\), giving the lower bound \(2\kappa/M\) in (8) with \(\kappa=1-\rho^2\).

With \(\eta=\kappa/32\), the threshold \(\delta=\exp(-2K_C/\eta)\) removes at most \(\eta d/2\) indices for the union of both weight failures.
The product formula and the height of the inverse give \(\sum_i|\log|t_i||\le2dh(t)\).
Each radial failure costs at least \(\log(1+1/M)\), so for fixed \(M\) the two radial deletions together cost \(o(d)\) indices.
Eventually every arc contains at most \(2d/M\) indices, so each deleted index affects at most \(4d/M\) ordered pairs.
Removing the common exceptional set from both positions loses at most \(4(4d/M)\eta d=16\eta d^2/M\), even if all failures concentrate in a few arcs.
The remaining sum is at least \(\kappa d^2/(2M)\) and its diagonal is zero.
The lower bound \(1/2\) on both \(y\)-radii gives the factor \(1/4\) in the squared numerator, while the denominator is at most \((2+2\pi)^2/M^2\) after squaring.
This recovers (9) with \(\delta^2\kappa/[8(2+2\pi)^2]\) independent of \(M\).
One can choose a single sufficiently large \(M\) and then enter its tail.

### Records and the two controls

For each degree \(d\) the coefficient bound \(2\binom di\) when \(m(P)\le\log 2\) gives finiteness, and the constant two provides this ceiling.
Failure of a uniform positive gap therefore forces infinitely many strict drops with degrees tending to infinity.
Below \(\log 2\) a minimizer at a drop has unit extreme coefficients after exclusion of a removable zero root, and additivity rules out a proper factorization.
Smyth's strict multiplicative threshold eventually gives reciprocity, hence constant coefficient one and even degree by inverse pairing without fixed points.
For \(L=\mathbb Q(\alpha^r)\subseteq K=\mathbb Q(\alpha)\), all extensions of a given embedding of \(L\) have the same modulus on \(\alpha\).
Consequently the unit \(\gamma=N_{K/L}\alpha\) satisfies \(m(P)=[L:\mathbb Q(\gamma)]m(F_\gamma)\).
A proper \(L\) would give a lower-degree positive competitor even at equality.
This checks the descent for all positive integers \(r\).

For every varying pair \(1\le j<q\) with \(q\mu/d\to0\), both powers therefore generate \(K\) and their heights \(q\mu/d\) and \(j\mu/d\) tend to zero.
Failure of divergence gives a bounded subsequence, where (2) forces \(\alpha^{2(j-qk)}=1\).
Positive measure and irreducibility exclude torsion, and \(j=qk\) is impossible.
At \((q,j)=(2,1)\) the squares are distinct and cancellation yields exactly (4).

The unit norm bounds every \(|\log|x_i||\) by \(\mu\) in the dyadic example.
The slopes \(1+(x_i+x_j)/2^n\) tend uniformly to one, giving distinct images of \(y\) on a tail and the upper estimate with unit weights.
The product of the off-diagonal weights is one, so the geometric mean gives the matching lower estimate with factor \(d(d-1)/d^2\).
Above two the summands of \(y\) have unequal absolute values \(1,2^n\), and all other finite places contribute zero to the height.
The local degrees above two sum to \(d\), giving exactly \(n\log 2\) from the finite places and excluding every signed power of the unit.
This control presupposes the hypothetical records.

For the even-index control, the increasing hyperbolic product in C926 v54 gives a unique positive exterior root tending to one.
Equality in the first reverse triangle inequality at its modulus forces the positive real ray.
A collision of powered conjugates could be transported to this maximal root and is impossible.
The primitive relation \((N,1-N)\) has sup norm \(N\), so qualitative specialization and the fixed integral comparison give the eventual strict ceiling below \(\log\theta<3/10\), where \(\theta^3=\theta+1\) and \(\theta>1\).
This permits Smyth's theorem on the selected factor.
For even \(N\), substitution of \(-z^2\) gives the fixed pair \(z^2+1,z\) at exponent \(2N-1\).
Each root has two preimages with half its radial logarithm, so the total measure of \(R_N\) is preserved.
Additivity supplies a rational irreducible factor of positive measure to which the uniform floor of C879 v1 applies.
For this factor \(f\) of degree \(e=O(N)\), the bound \(e\sum u_i^2\ge1/10\) for the logarithms of its root moduli combines with \((\sum u_i^2)^2\le2m(f)\sum |u_i|^3\) and \(\sum |u_i|^3=O(N^{-2})\).
Bounded measure and the exterior root tending to one from above force \(d_N\to\infty\) by coefficient finiteness.
The Weil height used in (2) is \(m(R_N)/d_N\to0\).
Thus the same nontorsion contradiction proves (4) even with \(m(R_N)\ge c_0>0\).

### Inversion and the remaining estimate

The residues at the simple roots are \(c_j\), and even degree gives constant part one.
At \(-\alpha_i\) the derivative of \(P(-z)/P(z)\) is \(-P'(\alpha_i)/P(-\alpha_i)=-1/c_i\).
The partial fractions give \(-\sum_j c_j/(\alpha_i+\alpha_j)^2\) there.
The two minus signs cancel, giving \(+1\) in (10) and \(1-c_i^2/(4\alpha_i^2)\) after diagonal removal.
The triangle inequality gives only a lower bound for the absolute row sum.

The missing estimate is \(\sum_{i\ne j}|c_i c_j|/|\alpha_i+\alpha_j|^2=O(d^2B^2)\) along some infinite subsequence of every shrinking sequence of strict records.
Simplicity and the absence of opposite roots ensure \(B>0\).
The choice \(a_i=b_i=|c_i|/B\) has both products one and would contradict (4) on that subsequence.
The even-index family rules out this estimate along every infinite subsequence of that family.
Its positive measure floor leaves the proposed estimate on shrinking records undecided.

### Source scope

I found the cited evidence sufficient for the uses above.
I accepted Bilu's published Theorem 1.1 at the recorded statement and applicability level in dimension one.
I checked the height normalization, discriminant formula, qualitative kernel approximation, strict Smyth threshold and specialization against the cited local evidence.
The disputed quantitative Fejér rate is unused.
The Cauchy reference identifies the classical formula, and the residue computation verifies the sign directly.
I reused the established unit square bound at its full rational degree and did not re-audit its complete proof or the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G1005_v1.md#origin) | I checked the scope of the comparison with powered nodes and rational recovery. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1005_v1.md#statement) | I checked (1)–(4), the full orbit, the height hypotheses and the order of the quantifiers. |
| [Finding](#finding) | [Rescalings](../../claims/Yin_C_G1005_v1.md#weights) | I checked discriminant integrality, the finite contribution, (5) and the missing diagonal in (6). |
| [Finding](#finding) | [Angular averages](../../claims/Yin_C_G1005_v1.md#phases) | I checked diagonal extraction, strictness, orbit multiplicities and the sole possible exceptional frequency in (7). |
| [Finding](#finding) | [Fixed partition](../../claims/Yin_C_G1005_v1.md#arcs) | I checked approximation at both endpoints and the exact ordered variance in (8). |
| [Finding](#finding) | [Common deletion](../../claims/Yin_C_G1005_v1.md#deletion) | I checked both weight tails, both radial tails and the constant independent of the partition in (9). |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G1005_v1.md#records) | I checked the field equality, variable exponents, divergence along every admissible sequence and cancellation for squares. |
| [Finding](#finding) | [Dyadic control](../../claims/Yin_C_G1005_v1.md#dyadic) | I checked generation, both energy bounds and the contribution above two. |
| [Finding](#finding) | [Positive measure control](../../claims/Yin_C_G1005_v1.md#control) | I checked the even-index family, degree growth and application of (2) to its roots and squares. |
| [Finding](#finding) | [Inversion](../../claims/Yin_C_G1005_v1.md#inversion) | I checked both signs, the removed diagonal, normalization by the geometric mean and the unresolved quantifier in (11). |
| [Finding](#finding) | [Smy08 (3)–(5)](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I matched the primitive leading coefficient, local degrees and invariance under field extension. |
| [Finding](#finding) | [Smy08 §9](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I matched the leading power and the conversion from unordered squares to ordered logarithms. |
| [Finding](#finding) | [Bil97 Theorem 1.1](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | I checked strictness, absolute height, full orbit probability and bounded continuous tests in dimension one. |
| [Finding](#finding) | [Bil97 inspection](../literature/Bil97/Yin_U001.md#bil97-u001) | I verified the published edition and statement-level coverage on pages 465–467. |
| [Finding](#finding) | [Tao10 Proposition 9](../literature/Tao10/Yin_U001.md#fejer-rate) | I used the one-dimensional kernel in the proof only for qualitative approximation. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all integer competitors, reciprocity and the exact norm multiplicity for every power. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I confirmed coverage of the record selection and norm descent. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold on page 169 for the integral generators in both applications. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded proof coverage and the harmless constant endpoint qualification. |
| [Finding](#finding) | [C926 v56 classes](../../claims/Yin_C_G0926_v56.md#inverse) | I checked which hypotheses define the larger class with power degrees preserved. |
| [Finding](#finding) | [C926 v56 example](../../claims/Yin_C_G0926_v56.md#control) | I checked membership of the selected minima, the positive floor and the degree limit. |
| [Finding](#finding) | [R2026](Yin_R_G2026_v1.md#finding) | I confirmed the reviewed hypotheses and scope of the second family. |
| [Finding](#finding) | [C926 v54 family](../../claims/Yin_C_G0926_v54.md#families) | I matched the even indices and the asserted bounds for the second family. |
| [Finding](#finding) | [C926 v54 maximal root](../../claims/Yin_C_G0926_v54.md#counterfamily) | I checked (21), strict maximality and the exclusion of power collisions. |
| [Finding](#finding) | [C926 v54 ceiling](../../claims/Yin_C_G0926_v54.md#specialization) | I checked the primitive relation and the transfer of the strict upper bound to the factor. |
| [Finding](#finding) | [C926 v54 substitution](../../claims/Yin_C_G0926_v54.md#quadratic) | I checked the parity in (22) and the positive factor after substitution. |
| [Finding](#finding) | [Den09 Theorem 14](../literature/Den09/Yin_U002.md#den09-u002) | I matched the qualitative specialization in the recorded statement on page 12, including torus zeros. |
| [Finding](#finding) | [C345 v306 integral](../../claims/Yin_C_G0345_v306.md#limit) | I checked the quadratic fiber and strict comparison for the common Laurent polynomial. |
| [Finding](#finding) | [C879 v1 statement](../../claims/Yin_C_G0879_v1.md#statement) | I checked the fixed pair and the rational factor hypothesis. |
| [Finding](#finding) | [C879 v1 radial bounds](../../claims/Yin_C_G0879_v1.md#root-moments) | I checked the radial cutoff for the poles of the fixed template. |
| [Finding](#finding) | [C879 v1 moments](../../claims/Yin_C_G0879_v1.md#angular-count) | I checked the passage from sector counts to the unnormalized cubic moment in (2). |
| [Finding](#finding) | [C879 v1 floor](../../claims/Yin_C_G0879_v1.md#factor-bounds) | I checked the rational factor estimate with its own degree and unit product. |
| [Finding](#finding) | [R1104](Yin_R_G1104_v1.md#fixed-template-whole) | I checked the recorded rational factor calculation and scope of its arithmetic input. |
| [Finding](#finding) | [C855 v2 Part A](../../claims/Yin_C_G0855_v2.md#statement) | I checked the unit specialization with all embeddings at the factor degree. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | I reused the reviewed raw square bound from Part A only. |
| [Finding](#finding) | [C917 v146](../../claims/Yin_C_G0917_v146.md#inverse) | I checked the Cauchy attribution and the diagonal derivative convention for comparison. |
| [Finding](#finding) | [R1744](Yin_R_G1744_v1.md#finding) | I checked the entry comparison for ZP24, arXiv:2305.02837v1, §1, (1.1) and (1.3). |
| [Finding](#finding) | [C901 v4](../../claims/Yin_C_G0901_v4.md#determinant) | I checked the derivative diagonal at powered nodes as context only. |
| [Finding](#finding) | [C345 v1010](../../claims/Yin_C_G0345_v1010.md#statement) | I checked the cited recovery degree and cost comparison as context only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the total measure and unrestricted polynomial domain for context only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited continuation as assignment context only. |
