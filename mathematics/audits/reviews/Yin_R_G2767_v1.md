---
author: Yin
---

# Independent review of period reduction for absolute residues

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T22:09 UTC I found the full mathematical statement and argument of [C986 v41](../../claims/Yin_C_G0986_v41.md#statement) supported, including the fixed-polynomial reduction, both infima and the uniform lower bound.
Sheng Yin is the human record author.
I was an isolated Codex reviewer outside proof development.
I verified the supplied unassessed file against SHA-256 463A9E71E84EED8C0937C3AA1548D100B5892B3A13AC023DEBDECF6BF76DD142 and reported my first findings from that text before consulting source records, dependency decisions or earlier reviews.

### The grid and its local limits

Irreducibility in characteristic zero gives simplicity, and a common root with \(1-z^n\) would make every conjugate torsion, contrary to positive measure.
Monicity gives integral division, so \(P\nmid F\) excludes cancellation at any root of \(P\).
At a grid point \(\zeta\) the residue is \(-\zeta F(\zeta)/(nP(\zeta))\), which vanishes at a canceled pole.
Properness excludes a polynomial part, and \(F=(1-z^n)Q\) embeds every indicated proper quotient with zero grid cost.
Since \(P(0)\ne0\), shifting Laurent exponents preserves nondivisibility and the circle integral.
A surviving simple pole on the circle forces infinite integral for every eligible \(Q\).

Every counterexample has \(n>N\) since the unchanged fraction works for \(n\le N\).
The Fourier transform of the integral coefficient function is \(g_n(\bar\zeta)/n\), so its summed absolute value is at most \(\|P\|_\infty M\).
I accept Sanders's Theorem 1.1 at the recorded statement scope, with bound enlarged to at least one, including \(M=0\).
Every coset on the cycle is a congruence class modulo a divisor of \(n\), and expanding the signed multiplicities costs only the bounded sum of their absolute values.
After passage to a subsequence the fixed moduli give a single \(p\mid n\), including \(p=1\) for an empty list.
Each growing class meets any \(m_n\) consecutive cyclic positions at most once.
This proves both sparsity bounds following (4), also when the remainder is empty.

Any translated limit has at most \(K\) terms since every fixed finite interval eventually fits inside \(m_n\) positions.
Testing against \(z^k\) selects the coefficient at \(t_n-k\) modulo \(n\), exactly the coefficient paired with \(z^k\) in the limit.
The repeated part contributes grid mean \(p^{-1}\sum_{\zeta^p=1}|R(\zeta)|\) in absolute value, giving the uniform bound needed to pass to continuous tests.
Only qualitative Fejér approximation enters here.
Vanishing at the fixed grid removes that part exactly.
For the specified cutoff test, \(h\psi=\chi|h/P|\) off the exceptional finite set and \(\|P\psi\|_\infty\le1\).
Fatou's lemma gives (5) without assuming integrability at a pole.
The strict inequality \(M<b(P)\) forces Laurent divisibility, including when \(b(P)=\infty\).

### Division on the cycle and the cost difference

The inequalities \(Kr_n+1\le m_n\) and \(Kr_n<n\) eventually force a separating gap on any nonempty support and at most \(K\) terms per block.
This also handles a single occupied position with cyclic gap \(n\).
If divisibility or a uniform quotient length failed on every tail, one could select blocks with lengths tending to infinity, counting failed divisions as infinite.
After fixing coefficients and extracting fixed or divergent gaps, the pieces cut at divergent gaps have fixed shapes.
The two outside gaps also diverge, even for a block crossing the origin, so translating any piece to zero realizes its full polynomial as a local limit.
Its quotient has no negative exponent because the least exponent is unchanged by multiplication by \(P\).
The sum of the finitely many fixed quotient lengths bounds the entire block quotient, a contradiction.
Translation and reduction modulo \(1-z^n\) cannot increase length, so \(o(n)\) blocks give (6).

The difference defining \(T_n\) is an integral multiple of \(1-z^n\) of degree below \(n+d\), giving \(\deg T_n<d\).
The identity \(F=V(1-z^n)/(1-z^p)+PH_n\) then proves admissibility and preserves all original residues.
On the \(p\)-grid the geometric sum is \(n/p\), and elsewhere on the \(n\)-grid it vanishes.
The reverse triangle inequality can lose at most \(2p\ell(H_n)/n=o(1)\) from the full grid mean of \(|H_n|\).
Fourier inversion bounds every coefficient by that mean since \(\deg H_n<n\).
Thus a nonzero \(H_n\) gives the half-unit gain eventually, whereas zero gives equality.
The same fixed \(p\) eventually lies below the proposed bounds \(N\), contradicting failure of (2).

### Infima and uniformity

Any violation of the lower limit would give a subsequence below a fixed finite \(M<b(P)\), even for infinite \(b(P)\).
With \(p\) fixed after reduction, the nonzero integral remainder of \(V\) modulo \(P\) would tend to zero in every coefficient by interpolation at the \(d\) fixed roots.
When no root lies on the circle, the factor \(\alpha^{\lfloor n/2\rfloor}/(1-\alpha^n)\) decays exponentially at every root, while the shift leaves grid moduli unchanged.
Continuity gives convergence of the grid means for each fixed \(Q\), allowing successively increasing admissible periods along an approximating sequence of \(Q\)'s.
The total costs then tend to \(b(P)\), proving \(a(P)\le b(P)\) in the finite case.
Under \(a(P)<b(P)\), reduction cannot increase the total cost, and for each bounded period interpolation at all \(d+p\) distinct roots leaves finitely many integral numerators under the chosen budget.
This gives attainment, in particular when \(b(P)=\infty\) since the proper quotient \(1/P\) has finite residue cost.

For (7), the coefficients become \(-c/\beta\) for \(|\beta|\ge1\) and remain \(c\) for \(|\beta|<1\) after removing a common unit phase and inverting the variable in the latter group.
Their combined absolute sum is at most \(A\).
For \(|\eta|\le1\) each kernel has positive real part in the open disk.
The principal square root of any positive combination has real part at least its modulus divided by \(\sqrt2\).
The interior mean value identity and Fatou's lemma apply away from the finite boundary pole set.
Splitting each coefficient into four signed real or imaginary parts costs only an absolute factor, by subadditivity and Cauchy–Schwarz over the fixed number of lists.
This verifies the extension of the argument of v40 to interior parameters.

The weight has logarithmic loss \(\Delta\ll A^{-1/2}\int\sqrt{|Y|}\,d\nu\ll1\) and energy at most \(A^2\).
The denominator has measure \(\mu\), and its entire nonzero nontorsion pole product after cancellation is \(P\).
Equation (5) of v32 separately permits finite loss and torsion factors in the denominator, without the power separation or small total loss hypotheses of its section theorem.
It gives \(A^2\gg L(\mu)^2e^{-2\Delta}\) throughout \(0<\mu\le1/2\).
Taking infima proves (3).
A strict record cannot have a zero root or a proper positive-measure factor of lower degree, so the estimate applies eventually on every stipulated shrinking sequence.
Neither the coset bound nor the block division argument supplies a period bound uniform over those records.

### Evidence and limits

I found no unresolved direct mathematical or source input.
I matched the mathematical texts before assessment of v32, v40 and C933 v35 to the digests and relevant bindings in R2755, R2765 and R1890 respectively.
I used the recorded source inspections, including the normalization in Sanders and the restriction to qualitative convergence in Tao.
I did not reread the external originals, audit Sanders's proof, recheck all transitive proofs, verify the assignment history or assess Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Two sets of residues](../../claims/Yin_C_G0986_v41.md#origin) | Mathematical motivation, threshold for a fixed polynomial and preservation of original residues. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0986_v41.md#statement) | All hypotheses and quantifiers in (1)–(3), both infima, vanishing residues, attainment and strict records. |
| [Finding](#finding) | [Cosets](../../claims/Yin_C_G0986_v41.md#cosets) | Fourier normalization, extraction of fixed classes, divisibility of the period and both sparsity bounds following (4). |
| [Finding](#finding) | [Local limits](../../claims/Yin_C_G0986_v41.md#local) | Every translated limit, continuous tests, the cutoff argument, (5) and integral Laurent divisibility. |
| [Finding](#finding) | [Blocks](../../claims/Yin_C_G0986_v41.md#clusters) | Cyclic gaps, subsequence contradiction, uniform quotient length and (6). |
| [Finding](#finding) | [Shortening](../../claims/Yin_C_G0986_v41.md#shortening) | Integrality, degrees, exact residues, grid normalization, zero case and half-unit gain. |
| [Finding](#finding) | [Infima](../../claims/Yin_C_G0986_v41.md#infimum) | Interpolation in both dimensions, infinite threshold, diagonal approximation and attainment under strict inequality. |
| [Finding](#finding) | [Uniform bound](../../claims/Yin_C_G0986_v41.md#scale) | Both groups of poles, (7), finite logarithmic loss, measure, (3) and limits on uniformity. |
| [Finding](#finding) | [Mahler measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Probability arclength, total logarithmic measure, product formula and torsion factors. |
| [Finding](#finding) | [Primitive products](../literature/Hun74/readme.md#primitive-products) | Gauss's lemma over the integers for the irreducible monic denominator. |
| [Finding](#finding) | [Sanders](../literature/San20/Yin_U001.md#san20-u001) | Theorem 1.1 in arXiv v5, pp. 1–2, on integer functions on finite abelian groups and signed expansion with repetitions. |
| [Finding](#finding) | [Fourier norm](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Average on the cycle and sum on its dual. |
| [Finding](#finding) | [Fejér kernel](../literature/Tao10/Yin_U001.md#fejer-rate) | Uniform approximation of continuous functions on one fixed circle in the proof of Proposition 9, without a rate. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Definition (9), irreducibility and nonzero constant coefficient under a strict decrease. |
| [Finding](#finding) | [Kernel estimate](../../claims/Yin_C_G0986_v40.md#frequencies) | Positive real part argument for (6), boundary limits and complex coefficient splitting. |
| [Finding](#finding) | [Weighted estimate](../../claims/Yin_C_G0986_v32.md#individual) | Equation (5) with finite logarithmic loss, measure at most one half and a surviving nontorsion pole. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G0147_v293.md#upper) | Nonnegativity for nonconstant quotients under determinant-one scaling in v32. |
| [Finding](#finding) | [Pole product](../../claims/Yin_C_G0147_v310.md#poles) | Specialization in v32 to a nonconstant product of pole classes at denominator measure at most one. |
| [Finding](#finding) | [R2755](Yin_R_G2755_v1.md#finding) | Independent coverage of the single-quotient estimate in v32. |
| [Finding](#finding) | [R2765](Yin_R_G2765_v1.md#finding) | Independent coverage of the analytic kernel argument in v40. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of the strict minimum and factor descent in C933 v35. |
