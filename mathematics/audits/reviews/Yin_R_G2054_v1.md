---
author: Yin
---

# Independent review of prime divisors of the trace resultant in C147 v235

<a id="finding"></a>
## Finding on the entire proposed proof

At 2026-12-20T18:24 UTC I found the [proposition](../../claims/Yin_C_G0147_v235.md#statement) and its full argument mathematically supported under both stated arithmetic hypotheses for fixed \(F,Q\).
I found no unresolved source dependency or attribution affecting this proof at the inspection depths below.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair.
I received the fixed candidate, Task requirements and review instructions without proposer discussion or defenses.
I checked lines 1–299 of the working file `mathematics/claims/Yin_C_G0147_v235.md`, SHA-256 `A3980979EB722B353E3D596D7246DFE4996CEBFFFE759B4E87CB4C316509521C`, before any appended decision.
I formed my initial findings from the mathematics, the necessary input passages and the primary statements before consulting earlier review conclusions.
I then compared the relevant source audits, decisions, independent findings and bindings with the exact uses here.

### Normalizations and the trace product

Irreducibility and \(d\ge2\) exclude the fixed points \(1,-1\) of inversion.
The constant term is one, so \(\alpha\) is a unit.
By reciprocity and irreducibility, \(\alpha\mapsto\alpha^{-1}\) extends to an automorphism of \(K\) of order two.
A common root with \(Q\) or \(Q^*\) would force divisibility by \(F\), incompatible with the inverse pairs and strict location of the roots of those two polynomials.
Positive total \(m(F)\) for monic \(F\) gives some conjugate \(z\) outside the circle.
In the modulus quotient the factors \(|Q(0)|\) cancel, conjugation permutes the roots \(w\) of \(Q^*\), and each squared numerator exceeds the squared denominator by \((|z|^2-1)(1-|w|^2)>0\).
Thus \(\xi\) is nontorsion and \(H(Q)>\log|N_{K/\mathbb Q}u|\ge0\).
Reversal makes the involution invert \(\xi\), while it fixes \(q\), the product of the root moduli of \(Q\).
Since \(q>1\), comparing \(\xi^a q^b=1\) with its image gives \(\xi^{2a}=1\) and then \(a=b=0\).
This also handles \(h=1\), when the hypothesis on distinct inverse pairs is vacuous.

The symmetric Laurent recurrence gives integral trace polynomials of the indicated degrees.
Even \(t\) removes the possible sign of \(Q(0)\) in \(c_t\).
The quadratic of a trace determines its inverse pair, so the \(h\) traces give exactly the simple roots of the monic \(f\).
In (4), multiplication by \(u_i^t+v_i^t\) converts the three terms into \(u_i^{3t}+v_i^{3t}\), giving the stated difference of sixth powers in \(u_i^t,v_i^t\).
Nontorsion excludes zero factors.
The monic resultant product counts one \(Z_i\) per pair and is a nonzero integer by integrality and Galois invariance.
The field norm of \(P_t(\alpha)\) counts both roots with cancelling monomials, hence gives \(R_t^2\).

### The radical, multiplicity and growth

Factoring the principal fractional ideal of any nonzero \(z\in L\) gives \(\Lambda(z)=\sum_{\mathfrak P}\nu_{\mathfrak P}(z)f_{\mathfrak P}\log\ell/D\), where \(\ell\) lies below \(\mathfrak P\).
Coprimality extends under each embedding by the unit ideal identity and persists for the coordinate powers.
The finite height contribution of these integral pairs is zero and each embedding of \(K\) occurs \(D/d\) times in \(L\).
Thus the absolute height of \(\xi_i^N\) is \(N\eta=NH(Q)/d\), including both embeddings at every complex pair.
At a zero or pole of \(\xi_i\) exactly one of \(u_i,v_i\) is a unit and \(W_i\) is a unit.
Elsewhere \(b_i=\nu_{\mathfrak P}(\xi_i^N-1)\).
This proves the positive-part formula for \(b_i\) and splits the radical of the triple into \(B_i\) and the fixed disjoint contribution of the zeros and poles.

The triple has nonzero coordinates, sum zero and height at least that of its first two coordinates.
In Theorem B the arity parameter is two, so the exceptional polynomial is one.
With both fields \(L\), the ratio field has relative degree one and every relative ramification index is one.
The choice of cost exponent one leaves a constant at fixed \(L,\varepsilon\).
Consequently \(\liminf B_i/N\ge\eta/(1+\varepsilon)\) for each fixed \(\varepsilon>0\).
The upper bound \(B_i\le\Lambda(W_i)\le N\eta+\log 2\) follows from integral valuations and the two terms at every embedding.
Taking \(\varepsilon\) down to zero after the limit bounds gives (6), since \(\Lambda(W_i)-B_i\) counts the excess orders exactly and \(N=6t\).

The two complementary factors in (4) cost at most \(4t\eta+2\log 2\) together and the unit has zero logarithmic norm.
The resulting lower bound \(2t\eta-o(t)\) for \(\Lambda(Z_i)\) matches the three-term upper bound \(2t\eta+\log 3\) to first order.
Additivity and \(\Lambda(R_t)=\log R_t\) give (7) with coefficient \(2h\eta=H(Q)\).

### Overlaps and descent to rational primes

The specified finite \(S\) contains all archimedean places and the finite support of every base, including \(q\).
Independence survives taking positive powers and rules out the subgroup equations in Corvaja–Zannier Proposition 2.
Nontorsion makes the successive pairs distinct, so the finite exceptional set for each fixed \(\varepsilon\) is eventually avoided.
Negating the sum outside the strict exceptional inequality (2.8) gives the upper bound in (8) because heights scale by \(N\).
At a finite prime the negated term equals \(\omega_{\mathfrak P}\) times the positive part of the smaller order of the two differences.
This is zero at a pole and dominates the required minimum also when the first order is truncated to the indicator \(b_0\).
The omitted archimedean terms are nonnegative.
All base heights are fixed, including \(\log q\), giving \(o(t)\) for each of finitely many pairs.

With \(k>0\) positive entries the excess \(s_{\mathfrak P}-1\) is the sum of individual excesses and \(k-1\).
The indicator contributes no individual excess and the pairwise minima cover at least \(\binom{k}{2}\).
The zero case contributes nothing, and \(s\le2(s-1)\) for integers \(s\ge2\) proves (9).
For every place over a divisor \(\ell\) of \(R_t\), the product identity gives \(\sum_i\nu_{\mathfrak P}(Z_i)=e_{\mathfrak P}v_\ell(R_t)\), bounded by \(\sum_{i\ge1}b_i\) by integrality in (4).
One witness with \(s_{\mathfrak P}=1\) therefore forces \(e_{\mathfrak P}=v_\ell(R_t)=1\), \(b_0=0\) and exactly one contributing index.
For a discarded prime every place above it occurs in (9), and \(\sum_{\mathfrak P\mid\ell}e_{\mathfrak P}\omega_{\mathfrak P}=\log\ell\) recovers the full rational weight with multiplicity.
Removing any further fixed finite set among the retained primes costs only \(O(1)\).
Together with \(H(Q)>0\) this gives (1) and the asserted asymptotic for the sum of the retained logarithms.

### Reduction and splitting

At the witness, \(b_0=0\) gives \(\ell\nmid q^N-1\).
The displayed factorization and \(6s\mid N\) imply \(c_s\mid q^N-1\), so \(\ell\nmid c_s\) throughout the stated range.
Away from the discriminant the \(2h\) roots remain distinct, so each inverse pair has two elements and the \(h\) traces are distinct.
Only the trace for the contributing index is common, so Frobenius fixes it.
Separability of \(\bar f,\bar F\) then gives precisely the two monic gcds in (3), irrespective of the multiplicity in \(\bar g_t\).

Both evaluations defining \(z\) are units at the witness.
In characteristic different from two and three, \(z^t\) has cube \(-1\) and differs from \(-1\), hence has order six.
The identity \(\operatorname{ord}(z^t)=\operatorname{ord}(z)/\gcd(\operatorname{ord}(z),2^r)\) forces the full order \(3\cdot2^{r+1}\).
If \(\ell\mid R_s\) at an earlier level, the product at the same place gives \(\bar g_s(\bar y_k)=0\) for some \(k\).
By (4) and coprimality both \(u_k,v_k\) are local units and their reduced quotient has order \(6s<N\).
Thus \(k\ne i\), yet \(6s\mid N\) forces \(b_k>0\), contradicting uniqueness.
For \(r=1\) the earlier product is empty.
Frobenius fixes or exchanges the quadratic roots and accordingly takes \(z\) to \(z\) or \(z^{-1}\).
Since the two congruences are disjoint modulo \(N\), this proves both directions of the splitting test.
The two nonzero differences \(x-x^{-1}\) and \(z^t-z^{-t}\) transform with the same sign and have squares \(y^2-4\) and \(-3\), giving the claimed square class.

Differentiation at the two vanishing factors leaves precisely \(x^{nt}(1-x^{-2})\bar g_t'(y)=Q^*(x)^{2t-2}B'(z)J(x)\).
The multipliers of \(\bar g_t'(y)\) and \(J(x)\) are nonzero since \(x^2\ne1\), \(Q^*(x)\ne0\), \(\ell\nmid6t\) and \((2z^t-1)^2=-3\).
If \(J(\alpha)=0\), all the conjugate values vanish.
Otherwise every possible zero reduction lies over a divisor of its fixed nonzero integral norm, justifying the stated further exclusion and both directions of the simplicity criterion.

### Source assessment and limits

I checked the total measure and monic resultant conventions directly.
The normalization issue in Den09 concerns identifying total measure with absolute height and does not enter this proof.
The first 294 lines of C147 v232 match the digest in R2050.
Only its convention and the identification of the family matter here.
The ideas credited to C345 v411 and C933 v33 supply no logical premise.

The first 632 lines of the present C933 v67 have 37,391 bytes versus 37,289 in R2011.
I used R2011 for its source qualification and checked the actual lecture passages directly without assuming identical texts.
The full ring of integers of the finite separable extension \(L/\mathbb Q\) satisfies the lecture hypotheses.
The degree sum also follows by taking norms of \((\ell)\), yielding \(\ell^D=\prod_{\mathfrak P\mid\ell}\ell^{e_{\mathfrak P}f_{\mathfrak P}}\).
The disputed use of arbitrary residue-class lifts as scalars modulo higher prime powers in Lecture 5 is unnecessary.
No integral power basis is assumed.

I accept the stated ideal facts, CZ05 Proposition 2 and the equal-field triple specialization of Ope26u at the checked scope.
For family 383 at revision `0a7d702ba75db81ba09de7600adeefcd637588c1` I checked the solution declaration, its immediate proof interfaces, the mathematical transcription and the pinned height and field definitions against the retained evidence.
The two retained challenge copies match by SHA-256.
The placeholder belongs to the challenge, whereas the solution invokes the relative Jacobian bound.
The outside report and logs support this specific comparison under propositional extensionality, quotient soundness and classical choice.
The bundled lean4lean export reader limitation is distinct from the reported module replay, and the separate four-term comparison failure concerns a different assertion.
I did not re-audit the complete external proofs, rebuild Lean or replay the kernels.

The estimates give no relative density for either splitting type, no uniform error for varying \(F,Q\), no existence assertion for the hypotheses and no control of the height relative to the indicated costs.
This independent key-step review establishes neither alternative for unrestricted positive total logarithmic Mahler measure and makes no Claim or Task decision.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v235.md#statement) | Both hypotheses, fixed polynomials, positivity, (1)–(3), simplicity, splitting, square class and the final asymptotic. |
| [Finding](#finding) | [Trace evaluations](../../claims/Yin_C_G0147_v235.md#proof) | Involution, strict modulus comparison, independence with the constant term, trace recurrence, (4) and the two norm counts. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0147_v235.md#powers) | All local weights, coprimality, (5)–(7), the triple specialization, error terms and order of limits. |
| [Finding](#finding) | [Overlaps](../../claims/Yin_C_G0147_v235.md#overlaps) | Fixed set of places, all pairs including the rational base, exceptions, signs, poles and (8). |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0147_v235.md#descent) | Excess orders, (9)–(10), full rational multiplicity, fixed exclusions, leading coefficients and both gcds. |
| [Finding](#finding) | [Splitting](../../claims/Yin_C_G0147_v235.md#splitting) | Exact orders, exclusion of all earlier levels, both Frobenius cases, square class and derivative criterion. |
| [Finding](#finding) | [External inputs](../../claims/Yin_C_G0147_v235.md#sources) | Source correspondence, inspection depth and fixed-input limitations through line 299. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted target and separate key-step review requirement only. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the active individual question only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure over all nonzero integer polynomials and the boundary of completion review. |
| [Finding](#finding) | [Height in C147 v232](../../claims/Yin_C_G0147_v232.md#statement) | Relative projective height and all embeddings with unit common ideal. |
| [Finding](#finding) | [Family in C147 v232](../../claims/Yin_C_G0147_v232.md#sequence) | Identification of the dyadic polynomials only, with no reliance on the asymptotic or irreducibility there. |
| [Finding](#finding) | [R2050](Yin_R_G2050_v1.md#finding) | Independent coverage of the v232 convention and family at the matching body digest only. |
| [Finding](#finding) | [C933 v67 sources](../../claims/Yin_C_G0933_v67.md#sources) | Only the ideal facts and exact Sutherland lecture references, checked in the original passages. |
| [Finding](#finding) | [R2011](Yin_R_G2011_v1.md#finding) | Independent lecture checks and qualification on the degree formula, with the body difference recorded above. |
| [Finding](#finding) | [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) | Total natural logarithm with multiplicities and unit-circle roots allowed. |
| [Finding](#finding) | [Den09 qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | The absolute height of the root equals total logarithmic measure divided by degree. |
| [Finding](#finding) | [Deninger](../../literature/pdf/Den09.pdf#page=1) | Section 1 on logarithmic measure and the qualified height sentence. |
| [Finding](#finding) | [JT26 convention](../literature/JT26/Yin_U001.md#polynomial-conventions) | The monic first polynomial contributes no leading factor. |
| [Finding](#finding) | [Jha and Thangadurai](../../literature/pdf/JT26--arxiv-v1.pdf#page=5) | Lemma 2.2 proof, absolute product at the roots for the first power. |
| [Finding](#finding) | [Lecture 3](../literature/Sut21d/readme.md#edition) | Fall 2021 OCW edition for ideal factorization. |
| [Finding](#finding) | [Lecture 5](../literature/Sut21e/readme.md#edition) | Fall 2021 OCW edition for the integral closure and degree sum. |
| [Finding](#finding) | [Scalar action](../literature/Sut21e/readme.md#quotient) | Limitation on arbitrary lifts in the explanation of Theorem 5.35. |
| [Finding](#finding) | [Lecture 6](../literature/Sut21c/readme.md) | Fall 2021 OCW edition for norms only. |
| [Finding](#finding) | [CZ05 edition](../literature/CZ05/readme.md#arxiv-v2) | Preprint version and page numbering for Proposition 2. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383 revision, separate solution and challenge, Lean v4.34.1. |
| [Finding](#finding) | [Mathlib edition](../literature/The26c/readme.md#edition) | Revision d13f23b723b8a846827a245b89c10fc7d3f11612 for tuple heights. |
| [Finding](#finding) | [MIT report](../literature/Sut26/readme.md#edition) | Identification of the external SharpHigherABC verification materials. |
| [Finding](#finding) | [Ideal orders](../../literature/pdf/Sut21d.pdf#page=4) | Corollary 3.13 and the rules after Remark 3.14 for products, sums and containment. |
| [Finding](#finding) | [Integral closure](../../literature/pdf/Sut21e.pdf#page=7) | Corollary 5.27 for the full ring of integers. |
| [Finding](#finding) | [Degree sum](../../literature/pdf/Sut21e.pdf#page=10) | Theorem 5.35 including ramification indices. |
| [Finding](#finding) | [Proof limitation](../../literature/pdf/Sut21e.pdf#page=11) | The quotient basis explanation excluded from reliance. |
| [Finding](#finding) | [Field and ideal norms](../../literature/pdf/Sut21c.pdf#page=4) | Propositions 6.6 and 6.7 for principal fractional ideals and products. |
| [Finding](#finding) | [Prime norm](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and residue degrees. |
| [Finding](#finding) | [Absolute index](../../literature/pdf/Sut21c.pdf#page=7) | Section 6.4 and Proposition 6.12 for integral ideals. |
| [Finding](#finding) | [Principal norm](../../literature/pdf/Sut21c.pdf#page=8) | Remark 6.13 for the positive absolute field norm. |
| [Finding](#finding) | [CZ05 sign](../../literature/pdf/CZ05.pdf#page=2) | Definition of the negative logarithmic part and direction of (1.3). |
| [Finding](#finding) | [CZ05 heights](../../literature/pdf/CZ05.pdf#page=3) | Section 2 places, S-units, product formula and absolute heights. |
| [Finding](#finding) | [CZ05 Proposition 2](../../literature/pdf/CZ05.pdf#page=7) | Strict inequality (2.8), finite exceptions and the dependence equations. |
| [Finding](#finding) | [CZ05 source unit](../literature/CZ05/Yin_U001.md#s-unit-gcd) | Proposition 2 for S-units and the weighted conversion with the positive part verified in v235. |
| [Finding](#finding) | [Equal-field Theorem B](../literature/Ope26u/Yin_U001.md#equal-field) | Length three, ratio field of relative degree one, cost exponent one and no exceptional zeros. |
| [Finding](#finding) | [Height and radical](../literature/Ope26u/Yin_U001.md#normalization) | One division by absolute degree, unequal orders and the triple at a value different from zero and one. |
| [Finding](#finding) | [External evidence](../literature/Ope26u/Yin_U001.md#evidence) | Solution entry, comparison and outside kernel reports at their stated limits. |
| [Finding](#finding) | [Solution](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 11–25, quantifiers and proof term of sharp_higher_abc. |
| [Finding](#finding) | [Ratio field](../../literature/pdf/Ope26u/HigherAbc-HeightInequality.lean) | Adjoining coordinate ratios and comparison with the solution type. |
| [Finding](#finding) | [Projective data](../../literature/pdf/Ope26u/ProjectiveRadical.lean) | Tuple height and the single weight for unequal coordinate valuations. |
| [Finding](#finding) | [Field terms](../../literature/pdf/Ope26u/FieldTerms.lean) | Base cost and vanishing relative charge in the identity extension. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, normalized logarithmic discriminant. |
| [Finding](#finding) | [Implication](../../literature/pdf/Ope26u/HigherAbc-JacobianBound.lean) | Immediate proof interface from the relative Jacobian bound to the asserted inequality. |
| [Finding](#finding) | [Jacobian input](../../literature/pdf/Ope26u/RelativeJacobian.lean) | Declaration and its use by the solution entry only. |
| [Finding](#finding) | [Toolchain](../../literature/pdf/Ope26u/lean-toolchain) | Recorded Lean version only. |
| [Finding](#finding) | [Manifest](../../literature/pdf/Ope26u/lake-manifest.json) | Mathlib revision corresponding to the inspected definitions. |
| [Finding](#finding) | [Tuple definitions](../../literature/pdf/The26c/Basic.lean) | Lines 231–240 and 271–274 on products of maxima and logarithms. |
| [Finding](#finding) | [Local factors](../../literature/pdf/The26c/NumberField.lean) | Lines 50–64, 126–133 and 169–201 on infinite multiplicities and reciprocal ideal norm. |
| [Finding](#finding) | [Specification](../../literature/pdf/Ope26u/SharpHigherABC-statement.lean) | Challenge definitions, theorem type and placeholder, compared to the solution. |
| [Finding](#finding) | [Challenge copy](../../literature/pdf/Sut26/SharpHigherABC.lean) | Digest correspondence with the specification. |
| [Finding](#finding) | [Report entry](../../literature/pdf/Sut26/index.html) | Revision, module replay, SharpHigherABC results and reader limitation. |
| [Finding](#finding) | [Comparator setup](../../literature/pdf/Sut26/SharpHigherABC.comparator.json) | Target theorem, permitted axioms and external kernels. |
| [Finding](#finding) | [Judge log](../../literature/pdf/Sut26/SharpHigherABC.judge.log) | Reported kernel acceptances and zero exit for this solution. |
| [Finding](#finding) | [Comparator log](../../literature/pdf/Sut26/SharpHigherABC.comparator-v4.34.0.log) | Separate exports, challenge warning and successful reported comparison. |
