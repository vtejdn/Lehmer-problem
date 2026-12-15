---
author: Yin
---

# Sharp radical minima for two linear forms at even periods

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T19:21 UTC I found the full argument of [C933 v43](../../claims/Yin_C_G0933_v43.md#statement) supported at its stated scope.
For either cost, the two limits in (4) are \(1+a\) and \(1+2a\) for each fixed \(0\le a<b<\infty\).
They give \(5/4\) and \(3/2\) on the proposed interval.
The proof excludes (14) for every sufficiently large eligible record, conditional on such records existing.
It proves the implication from the proposed selection assertion and identifies its negation.
It establishes neither the assertion nor its negation and leaves the unrestricted Lehmer problem open.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, a development discussion or an author defense.
I received the fixed locator, digest, scope and requested tests.
Before inspection I verified working-file SHA-256 `A9295679A6DE3D93EB930CDDC20BCFE1C6A018162FD868D27DDDF15AC67E4A3A`.
The review covers all 24,763 bytes through line 433 before any decision append.
I read the applicable rules and Task context, examined the candidate and the necessary mathematical statements and arguments, and formed my first findings before reading earlier project verdicts.
The candidate itself identified prior evidence.
I then compared the relevant decisions, findings, relationships and bindings and inspected the source passages below.
The mathematical prefixes of C933 v4, v35, v40 and v42 and C910 v16 match the digests in R1818, R1890, R1947, R1952 and R1668 respectively.
Ope26u-U001 matches the digest in R1818 and R1947.
There was no local `mathematics/erratum.md`.
This finding makes no Claim or Task decision.

### Field, scale and exceptional equation

In the rational power basis, the last column of multiplication by \(\alpha\) recovers every nonleading coefficient.
This observation is injective on the reciprocal perturbation space of dimension \(d/2\).
Monic division gives the unique integer remainder for each polynomial value.
All ideals are taken in \(O\), without assuming that this basis generates \(O\) integrally.
The heights are absolute, the radical uses \(K\) throughout, and \(S=d\mu,\ H=2kS\) hold even when powers generate smaller fields.

For (5) the identity extension has ratio-field degree one and zero relative charge.
The polynomial for each arity is fixed before the fields and coordinates, and for triples it is one.
The lattice determinant in v40 with constant field \(\mathbb Q\) gives normalized log discriminant at most \(2\log d+2(d-1)h(\alpha)\), since the index occurs squared in the lattice discriminant.
Voutier applies to the original nontorsion unit of degree at least two.
Thus \(S>2d/\log^3(3d)\) dominates both \(\sqrt d\) and the entire \(O_\delta(\sqrt d(1+\log d))\) field cost.
For \(w=s,U\), the triple has height at least \(h(w)\ge S\) and radical exactly \(R(w-1)\).
The primes over two cost at most \(\log 2\) without multiplicity.
The odd radical divided by \(h(w)\) has lower limit at least \(1/(1+\delta)\) at fixed \(\delta\), while \(L(w-1)\le h(w)+\log 2\).
Letting \(\delta\) decrease afterwards leaves only \(o(h(w))\) between these two weights.
This difference covers the whole dyadic multiplicity and at least one charge for every repeated odd prime.
It proves (6) and (7) uniformly, including the full odd ideal \(J\).

The two forms reduce to \(2\) at \(J\), which is proper eventually.
The difference of their squares is \(4v(U-1)\), so (8) sums to zero with every entry nonzero.
Simplifying before reduction gives \(B=4v/X_-^2\equiv\alpha\) to every prescribed odd depth, independently of poles elsewhere.
The three arguments of \(\Pi_3\) parametrize the part of the plane of sum \(-1\) where the second coordinate is nonzero.
Rescaling covers a dense open set, so homogeneity both proves nonzero pullback and permits the factor \(X_-^2\) in (8).
Removing the maximal power of \(x-1\) preserves the zero test at \(U\ne1\) and leaves \(f=Q_0(1,\cdot)\ne0\).
An exceptional point would give \(f(\alpha)\in J\) by local reduction of the integral polynomial.
Even for constant \(f\), once \(d>\deg f\) this is a nonzero algebraic integer with \(L(f(\alpha))\le\log\ell(f)+(\deg f)/d\), contradicting \(L(J)\to\infty\).
For fixed tolerance this excludes one equation simultaneously for all \(k,v\), with no size bound on \(v\).

### The two costs

At each embedding the half sum and half difference bound the larger modulus from below by \(\max(1,|v|)|U-1|/(2\max(1,|t|))\).
Taking twice the logarithm and averaging gives \(A\ge 2h(v)+2L(U-1)-H-2\log2\), since \(2h(t)=H\).
The signed mean in (7) accounts for losses even near either sign on the circle.
Bounding each form above by \(4\max(1,|t|)\max(1,|v|)\) gives (10).

The orders \(m,m,2x_+,2x_-\) contribute their minimum \(g\) with a minus sign to the height and a single charge \(i\) for inequality of orders.
At a prime dividing \(D_v\) we have \(i+g\le1+m\).
Otherwise \(g=0\) and \(i\le m\).
This gives the first line of (11) with the full \(L(4v)\), even at a shared prime.
For the second, unequal orders require a prime of \(D_v\), \(v\) or \(2\).
Consequently \(G+\operatorname{rad}_K\) costs at most \(R(D_v)+L(v)+\log4\) or \(C(v)+R(v)+\log2\), respectively.
The remaining \(\delta\operatorname{rad}_K\) costs at most \(\delta(H+3h(v)+\log32)\).
Choosing \(\delta=\epsilon/8\) before the degree cutoff proves both lines of (3) uniformly for unbounded \(h(v)/H\).

### Attainment and the height interval

For bounded height the inverse embedding matrix bounds the integer coefficients at fixed input.
Without that bound, \(\exp(dF)\) is a positive integer for each cost, so a nonempty set has a minimum for fixed \(k\).
Writing \(x=h(v)/H\), the lower bounds are \((1-\epsilon)(1+x)\) and, for units, \(1+2x-\epsilon(1+x)\).
Both increase for \(0<\epsilon<1\).
Without height restrictions \(v=\alpha\) gives \(x=1/(2kd^2)\) and \(G\le\log4\), so both minima tend to one uniformly for each allowed \(k\).
The first lower bound forces \(x\to0\) whenever \(F/H\to1\).

For fixed positive rational \(\lambda\), the chosen multiple \(k\) of \(q\) tends to infinity and \(lk<r\le(l+1)k\) eventually, including \(r=lk+1\) when \(2\lambda\) is integral.
The polynomial sum reduces to \(1+2l+c=\alpha\) modulo \(J\), and the unit choice reduces to \(\alpha\) as well.
Both give admissible representatives eventually.
For the polynomial sum, the first terms cost at most \(M|s|^{lk}\) at an expanding embedding.
When \(|c||s|^{r-lk}\ge2M\), the height loss is at most \(\log2+\log^+|c|^{-1}\).
Otherwise the factor \(r/(r-lk)\) in the loss is at most \(r\).
Since \(c\ne0\) and \(h(c^{-1})=h(c)=O_\lambda(1)\), averaging gives the claimed \(O_\lambda(r)\) lower error, with no positive loss on \(|s|\le1\).
The upper error is \(O_\lambda(1)\).
As \(r=O_\lambda(\sqrt d)=o(S)\), the excess \(S\) in \(rS=\lambda H+S\) covers that loss, and \(S/H=1/(2k)\to0\).

Telescoping gives the stated \(X_+/u\) with exponent \((l+1)k-r\) between zero and \(k\), also for the empty sum.
Dividing by the unit \(u\) preserves the norm.
The two embedding bounds cost \(kS\) and \((k+r)S\) up to \(O_\lambda(1)\), proving (13).
At every prime the sum of the forms gives \(g\le2\nu(2(t+1))\).
Combining this with \(g\le\nu(4v)\) leaves at most \(2\nu(\mathfrak b)\) after subtracting \(\nu(4)\), including above two.
Modulo \(\mathfrak b\) the initial sum equals \((-1)^l\), so \(cu\equiv(-1)^{l+1}\).
Raising to \(q\) and using \(qr=pk+q\) gives the displayed element of \(\mathfrak b\).
It cannot vanish since \(h(cs)\ge S-h(c)>0\) eventually.
Its height bounds \(L(\mathfrak b)\) by \(q(S+h(c))+\log2\), giving \(G=O_\lambda(S)=o(H)\) for these same values.

For the unit \(\alpha s^r\) the height is exactly \(rS+h(\alpha)\), and (10) with \(G\le\log4\) gives the upper limit \(1+2\lambda\).
The first construction gives \(1+\lambda\) even with \(G\) included.
For fixed \(a<b\), a rational \(\lambda\) strictly between them ensures eventual membership.
Taking the upper limit in \(d\) first and then letting \(\lambda\downarrow a\) works also for \(a=0\).
The lower height estimate permits the stated direct choice at \(a=1/4,\ b=1\).
The restricted sharpness is joint in \(k,v\), with no uniformity asserted in shrinking intervals.
If \(C/H\to1+a\) in a fixed interval, squeezing \(R(D_v)/H\) forces \(x\to a\) and \(G/H\to0\).
The second line of (3) then forces \(R(v)/H\to a\) since \(R(v)\le h(v)\).

### Controls and the scope on records

Without the residue condition \(v=1\) has product \(4t\), common ideal \(4O\) and \(B=1\).
This tests the unrestricted estimate only and fails the residue eventually by the norm of \(\alpha-1\).
The monic irreducible rational perturbations with a genuine denominator have no integral root, and clearing that denominator adds its logarithm to the total measure.
Cyclotomic padding preserves the measure while increasing degree and cannot produce a strict record.
The degree test on \(f(\alpha)\) uses the marked irreducible factor.

The coefficient box at multiplicative measure at most two gives attainment in each bounded degree.
Failure of the full gap would force infinitely many strict decreases to zero.
Below \(\log2\) the leading coefficient has modulus one, a zero root is removable, and the nonzero constant term has modulus one.
Additivity would give a lower-degree positive competitor from a proper factorization.
Thus after choosing the monic sign the records give nontorsion units, with no use of reciprocity or preservation of power degrees.
Conjugation transports the full optimization by field isomorphism.

In the stated height interval (3) gives \(C/H\ge(9/10)(1+1/4)=9/8\) eventually.
A selection satisfying (14) on every record below \((\log2)/4\), or even along a subsequence of every hypothetical shrinking record sequence, would contradict that bound in unbounded degree and imply a gap.
The exact negation of the universal assertion requires one such record with \(C(v)>H\) for every allowed \(k\) and every admissible value in its corresponding interval.
The tail estimate supplies no such record, and one failure would supply no shrinking sequence.
No effective threshold follows.

### Source completeness and limits

I found the source identifications and applicability sufficient at the scopes bound below.
I accept relative Theorem B of Ope26u, family 383 at revision `0a7d702ba75db81ba09de7600adeefcd637588c1`, at the external mathematical scope of U001.
I compared the retained solution declaration and height definitions, including the single degree division, complex multiplicities and finite ideal minimum, with (5).
I reused the recorded external comparison evidence for this revision.
Neither a minimal exceptional set nor an effective equation enters the proof.
I checked the cited pages of Sut21c, PM26b and Vou96 and used the remaining source inspections at their recorded depths.
I did not re-audit the external proofs, run Lean or replay the kernels.
The earlier reviews support only the unchanged interfaces identified below.
Neither the lift classifications nor any supply of representatives enters this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Full candidate](../../claims/Yin_C_G0933_v43.md) | All 433 lines at the digest above, including the opening special case and qualifications. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v43.md#statement) | Unit, measure, fields, periods, quantifiers and all conclusions (1)–(4). |
| [Finding](#finding) | [Provenance](../../claims/Yin_C_G0933_v43.md#provenance) | Origin of the substitution and distinctions from the other lifting problems and scalar congruence. |
| [Finding](#finding) | [Auxiliaries](../../claims/Yin_C_G0933_v43.md#auxiliaries) | Every condition in (2), full observation, both objectives, uniform errors in (3) and unbounded heights. |
| [Finding](#finding) | [Minima](../../claims/Yin_C_G0933_v43.md#minima) | Joint and fixed-period domains, empty sets, finiteness, attainment, both limits and rigidity. |
| [Finding](#finding) | [Field estimates](../../claims/Yin_C_G0933_v43.md#proof) | Both arities of (5), normalizations, field cost and choice of tolerance. |
| [Finding](#finding) | [Simple divisors](../../claims/Yin_C_G0933_v43.md#simple) | Both exponents in (6), discarded multiplicity, dyadic primes and (7). |
| [Finding](#finding) | [Residue](../../claims/Yin_C_G0933_v43.md#residue) | Nonzero entries in (8), local fractions, homogeneous substitution, factor removal and uniform exclusion. |
| [Finding](#finding) | [Places](../../claims/Yin_C_G0933_v43.md#places) | Signed embedding average, (9)–(11), common ideal, unequal orders and both error estimates. |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_G0933_v43.md#sharp) | Lower limits, the unrestricted unit witness for every period and necessity of small relative height. |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G0933_v43.md#construction) | All choices and inequalities in (12)–(13), the two height endpoints, ideal cost, unit witness and special interval. |
| [Finding](#finding) | [Near equality](../../claims/Yin_C_G0933_v43.md#near) | All three necessary limits with the common ideal included. |
| [Finding](#finding) | [Controls](../../claims/Yin_C_G0933_v43.md#controls) | Missing congruence, denominators, integral rescaling and cyclotomic padding. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0933_v43.md#records) | Strict minima, root choice, conditional force of (14), subsequence quantifier, exact negation and existence caveat. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and completion boundary. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All integer polynomials and the two alternatives against which the implication is tested. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | December 15 requirement to retain the original arithmetic data, for context only. |
| [Finding](#finding) | [v40 statement](../../claims/Yin_C_G0933_v40.md#statement) | Unit, field, height and exponent conventions. |
| [Finding](#finding) | [v40 lists](../../claims/Yin_C_G0933_v40.md#lists) | Integral-lift restrictions and exponent range for comparison. |
| [Finding](#finding) | [v40 inequality](../../claims/Yin_C_G0933_v40.md#proof) | The projective conventions and relative input (7). |
| [Finding](#finding) | [v40 cost](../../claims/Yin_C_G0933_v40.md#cost) | Discriminant and uniform (8) with constant field \(\mathbb Q\) and \(\kappa=1\). |
| [Finding](#finding) | [v40 substitution](../../claims/Yin_C_G0933_v40.md#pullback) | Nonzero homogeneous pullback only, without the integral-lift conclusion. |
| [Finding](#finding) | [v40 simple primes](../../claims/Yin_C_G0933_v40.md#simple) | Estimate (9) with \(q=c=1\), exponents \(d^2,2kd^2\) and all primes above two omitted. |
| [Finding](#finding) | [v40 decision](../../claims/Yin_C_G0933_v40.md#decision-uniform-small-lifts) | Selected arguments and review for the preceding uses. |
| [Finding](#finding) | [R1947](Yin_R_G1947_v1.md#finding) | Independent coverage and bindings for the v40 field estimate, pullback and simple divisors. |
| [Finding](#finding) | [R1947 sources](Yin_R_G1947_v1.md#source-completeness-and-prior-coverage) | Prior inspection of the ideal norm, scalar height and degree bound. |
| [Finding](#finding) | [v4 weights](../../claims/Yin_C_G0933_v4.md#weights) | Normalized finite and archimedean conventions behind v40. |
| [Finding](#finding) | [v4 lattice](../../claims/Yin_C_G0933_v4.md#cost) | Lattice index and determinant in (7) only. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Independent coverage of the v4 interfaces and source evidence. |
| [Finding](#finding) | [R1818 field](Yin_R_G1818_v1.md#uniform-cost-and-avoidance-of-fixed-curves) | Basis, index and field discriminant only. |
| [Finding](#finding) | [R1818 source](Yin_R_G1818_v1.md#relative-theorem-b-and-its-evidence) | External comparison scope for the two arities at the specified revision. |
| [Finding](#finding) | [v35 records](../../claims/Yin_C_G0933_v35.md#records) | Bounded-degree attainment, strict decreases in (9), all competitors and irreducible unit reduction only. |
| [Finding](#finding) | [v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the record argument and its evidence. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent relationship and binding to v35 (9). |
| [Finding](#finding) | [R1890 records](Yin_R_G1890_v1.md#records-and-the-variable-rank) | Coefficient bounds and the reduction below log two, without the stronger power or code statements. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Domain and denominator of the monic irreducible comparison family. |
| [Finding](#finding) | [Coefficient space](../../claims/Yin_C_G0910_v16.md#observations) | Dimension and injectivity of the full observation. |
| [Finding](#finding) | [Perturbation line](../../claims/Yin_C_G0910_v16.md#irreducibility) | Irreducibility along the prescribed tail for the control. |
| [Finding](#finding) | [Denominator](../../claims/Yin_C_G0910_v16.md#powers) | Primitive direction, exact denominator and scaling of the measure. |
| [Finding](#finding) | [C910 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selected argument and evidence for the denominator comparison. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the original-degree rank and rational control. |
| [Finding](#finding) | [v42 statement](../../claims/Yin_C_G0933_v42.md#statement) | Original field and period convention for comparison. |
| [Finding](#finding) | [v42 weights](../../claims/Yin_C_G0933_v42.md#weights) | Poles, partial congruences and strict-record hypotheses for comparison. |
| [Finding](#finding) | [v42 comparison](../../claims/Yin_C_G0933_v42.md#comparison) | Projective four-term setup allowing poles. |
| [Finding](#finding) | [v42 descent](../../claims/Yin_C_G0933_v42.md#descent) | Use of primality and strict minimality for comparison only. |
| [Finding](#finding) | [v42 limits](../../claims/Yin_C_G0933_v42.md#limits) | Even-period half-power example only. |
| [Finding](#finding) | [v42 decision](../../claims/Yin_C_G0933_v42.md#decision-partial-agreement) | Scope of the prime-period comparison. |
| [Finding](#finding) | [R1952](Yin_R_G1952_v1.md#finding) | Independent coverage of these v42 comparisons only. |
| [Finding](#finding) | [Samuels](../literature/Sam07/Yin_U001.md#sam07-u001) | Scalar divisor condition on a power minus one for comparison. |
| [Finding](#finding) | [Smyth](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root product, leading coefficient, absolute height, multiplication and fixed-degree coefficient box. |
| [Finding](#finding) | [Bilu, Gun and Hong](../literature/BGH21/Yin_U001.md#normalization) | Integer prime orders and absolute prime norms. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the original unit. |
| [Finding](#finding) | [Voutier edition](../literature/Vou96/readme.md#edition) | Author manuscript and page numbering. |
| [Finding](#finding) | [Voutier p. 4](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Strict lower bound on degree times absolute height. |
| [Finding](#finding) | [Sutherland edition](../literature/Sut21c/readme.md) | Lecture 6, Fall 2021. |
| [Finding](#finding) | [Sutherland p. 4](../../literature/pdf/Sut21c.pdf#page=4) | Propositions 6.6 and 6.7 on principal ideals and multiplicativity. |
| [Finding](#finding) | [Sutherland p. 5](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and Corollary 6.11 on prime norms and extension. |
| [Finding](#finding) | [Sutherland p. 7](../../literature/pdf/Sut21c.pdf#page=7) | Proposition 6.12 on the additive index. |
| [Finding](#finding) | [Sutherland p. 8](../../literature/pdf/Sut21c.pdf#page=8) | Remark 6.13 on the positive absolute norm. |
| [Finding](#finding) | [Pineda Montoya edition](../literature/PM26b/readme.md#edition) | Hexagon 2612.01833v1 and page correspondence. |
| [Finding](#finding) | [Pineda Montoya pp. 8–9](../../literature/pdf/PM26b.pdf#page=8) | Lemma 2.1 on change of field, inversion, powers, products and differences. |
| [Finding](#finding) | [Height inequalities](../../literature/pdf/PM26b.pdf#page=9) | Conclusion of the proof of Lemma 2.1. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383 revision and separation of statement and solution. |
| [Finding](#finding) | [Ope26u-U001](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Relative Theorem B for triples and quadruples. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Relative degree one, zero charge, unrestricted absolute degree and uniform quantifiers. |
| [Finding](#finding) | [Projective conventions](../literature/Ope26u/Yin_U001.md#normalization) | Single degree division, complex multiplicities, finite minimum and distinct prime weights. |
| [Finding](#finding) | [External evidence](../literature/Ope26u/Yin_U001.md#evidence) | Acceptance and reported comparison limits for this revision. |
| [Finding](#finding) | [Other formulations](../literature/Ope26u/Yin_U001.md#comparisons) | Distinction from statements with an absolute degree bound. |
| [Finding](#finding) | [Solution entry](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 11–25, declaration and immediate proof term. |
| [Finding](#finding) | [Inequality](../../literature/pdf/Ope26u/HigherAbc-HeightInequality.lean) | Lines 11–30, field of ratios and first coordinates. |
| [Finding](#finding) | [Cost and charge](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, absolute degree cost and relative charge. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, normalized logarithmic discriminant. |
| [Finding](#finding) | [Tuple and radical](../../literature/pdf/Ope26u/ProjectiveRadical.lean) | Lines 12–22, tuple height and unequal valuations. |
| [Finding](#finding) | [Mathlib edition](../literature/The26c/readme.md#edition) | Revision of the height definitions. |
| [Finding](#finding) | [Tuple height](../../literature/pdf/The26c/Basic.lean) | Lines 231–240 and 271–274, logarithm of the product of local maxima. |
| [Finding](#finding) | [Number field height](../../literature/pdf/The26c/NumberField.lean) | Lines 50–64, 126–133 and 197–201, infinite multiplicities and reciprocal finite norm for integral tuples. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Identification of the cited source entries only. |
