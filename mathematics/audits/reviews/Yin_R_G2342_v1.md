---
author: Yin
---

# Independent review of the additional poles and the congruence in C345 v999

## Finding

At 2026-12-27T17:16 UTC I found no mathematical gap in the full working candidate [C345 v999](../../claims/Yin_C_G0345_v999.md#statement).
This finding covers the file with SHA-256 `78F71CC83500F108C9099BE618DB15D5CD3E61AA755C2950117C0B928FBF5285`, including (1)–(11), the subsequence assertions and the periodic construction.
It gives no Task verdict.
The argument supplies a necessary distribution of poles under bounded joint height and leaves the existence of suitable auxiliary polynomials in general open.

Sheng Yin is the human record author.
I worked as an isolated Codex reviewer outside proof development.
I received the fixed candidate, review instructions and points to test.
I first examined the mathematical bodies of the candidate and its cited inputs with assessment histories withheld.
After forming my findings I checked the relevant decisions, earlier input reviews and recorded source inspections.
I used no development dialogue, defense, prior verdict on v999 or input from ND26.

### The pair and its actual poles

In C147 v199 the input integral is exactly \(\mathcal H(A,B)\).
The common analytic denominator has value \(e^{\mathcal H(A,B)}\) at zero, so the first surviving integer coefficient gives separation at least \(e^{-M}\).
The energy bound of two permits the small intermediate band after choosing the digit range.
The sumset bound depends only on the number of large coefficients.
The entropy collision costs at most \(e^{-M}/4\) per coordinate and restoring the tails costs less than \(e^{-M}/2\).
Thus the relation is exact, both rows are nonzero and the length bound survives arbitrary degrees and common factors.

After fixing the coefficient lists, let \(e_j\) denote the corresponding basis vector of the free lattice on their terms.
The quotient map sends \(e_j\) to its class modulo the eventual relations \(K\).
If a nonzero integer multiple of a vector belongs to \(K\), the integer dot product of the vector itself must eventually vanish, proving saturation.
A finite basis of \(K\) gives simultaneous descent on a tail, and each nonzero quotient vector lifts to a relation that eventually fails by the diagonal choice.
Rank zero would prevent a pole.

The Laurent gcd has nonzero specialization as a polynomial, so its removal preserves the rational function even at points where that factor vanishes.
Clearing both scalar denominators by one multiplier preserves the ratio and bounds both specialized lengths by the fixed Laurent lengths.
This works for a nonmonic reduced denominator.
A shared geometric factor of a coprime rational pair would yield a shared rational nonunit by multiplying its distinct normalized conjugates.
The remaining intersection has codimension at least two or is empty.
For each fixed pair a nontorsion common root would therefore give one of finitely many nonzero orthogonal characters, excluded on a tail.
In one variable coprimality excludes a common torus point directly.
This reasoning applies simultaneously to the residual pair and all distinct denominator factors.

At any nontorsion denominator zero the residual numerator is consequently nonzero.
The pole order is the full specialized denominator order, including repeated factors.
One fixed irreducible factor through \(\alpha\) recurs on a subsequence.
All its nontorsion zeros survive, and a simple pole forces a simple residual denominator zero.
A common monomial shift preserves these orders at nonzero points and makes both rows integral polynomials.

### Width, multiplicities and heights

For a basis \(b_j\) of the support difference subgroup, the inclusion sends \(a\) to \(\sum_j a_j b_j\) and the induced direction has entries \(b_j\cdot v_i\).
Injectivity preserves distinct monomials, hence nonunit factors and eventual avoidance of each fixed nonzero relation.
This requires no saturation of the support subgroup.
Its coordinates give full real span, hence positive width in the limiting unit direction.
Translation by a minimizing support point fixes the radial normalization even when the minimum is tied.
After the lowest monomial is removed, distinctness on a tail gives the stated width limit and primitive content.

I checked the hypotheses of C345 v997 for this fixed rationally irreducible equation.
Its simplicity argument uses the stabilized kernel on the support, since the derivative coefficients vary with the direction.
A repeated nontorsion root would make the derivative relation proportional to the equation, forcing equal projected exponents.
The radial limit retains the leading coefficient contribution \(N_i\log(\operatorname{lc} P_\beta)/\deg P_\beta\) before multiplication by \(w\).
The estimates take the limit in the section index at fixed box size first.
Arbitrary root selections on subsequences and the Lipschitz bound in the radial parameter give the two uniformities in (8).

The whole specialization has a nontorsion root at every index, excluding the zero-measure case of v997.
The torsion degree is \(o(W_i)\) with multiplicities, while the designated orbit occupies \(d/W_i=\mu/(W_i h_0)\to0\).
Removing it leaves \((1+o(1))W_i\) distinct poles in full orbits.
Division by \(W_i h_0\to m(F)>0\) gives the uniform height ratio, and summation gives (3).
Each orbit contributes its own degree times its height, including the scalar of a primitive nonmonic polynomial.
Interchanging the rows preserves the joint height and exchanges zeros and poles.
For strict degree records below \(\log 2\), the leading and nonzero constant coefficients have absolute value one, and removal of a zero root or passage to a proper positive-measure factor would contradict minimality.
A proper power subfield \(E=\mathbb Q(\alpha^j)\) would give a lower-degree unit \(\gamma=N_{\mathbb Q(\alpha)/E}(\alpha)\) with \(m(P_\gamma)=\mu/[E:\mathbb Q(\gamma)]>0\), since all extensions of each embedding of \(E\) have equal modulus on \(\alpha\).
This also contradicts strict minimality.

### One set for every translate

Every nonempty proper subsum has widths at most those of \(F\) in each coordinate.
Divisibility by \(F\) would force a monomial quotient by additivity of extremes, contradicting the term count.
There are finitely many such subsums, so the common-zero exclusion works simultaneously for every nontorsion root and every ordering of the exponents.

The divided exponents give a nonzero integral annihilator of \(\alpha^{a_i^*}\) of length \(\ell(F)\ge2\).
The unit and field hypotheses of C345 v208 hold at this very exponent.
In particular its bound on \(\log(2a_i^*)\) controls the entire gcd by \(B_F\), including prime powers.
For each fixed translate the coefficients \(-f_jx^{m_j}/f_0\) are nonzero and the subsum check gives exactly the nondegeneracy in ESS02.
The image of \(\Gamma\) under \(y\mapsto(y^{m_1},\ldots,y^{m_k})\) has rational rank at most \(r\) by surjectivity onto the image after tensoring.
This includes rank zero and infinitely generated groups.
Theorem 1.1 over \(\mathbb C\) gives at most \(e^{A_k(r+1)}\) tuples for \(A_k=(6k)^{3k}\), and for \(k=1\) the equation fixes the tuple.
By Bézout the kernel lies in the \(a_i^*\)-th roots of unity, so each fiber has at most \(B_F\) elements.

Taking \(C\ge\max(A_k,B_F e^{A_k})\) absorbs (9) for every \(r\ge0\) at once.
The set was chosen before the group or translate.
On a putative failure sequence with \(c=1/n\), \(C=n\) and \(\mu_0=1/n\), this fixed threshold is eventually met on the extracted subsequence.
Both \(h_0|\Omega|\) and the height sum converge to the same positive finite limit, and the prescribed relative window holds eventually.
This contradicts failure and gives the asserted dependence only on \(M,\epsilon\), without an effective threshold.

### The residue and the two logarithmic bounds

The congruence gives integrality and \(D L(\alpha)=\alpha H(\alpha)P'(\alpha)\ne0\).
Dividing by \((PH)'(\alpha)=P'(\alpha)H(\alpha)\) gives residue \(\alpha/D\).
In the short presentation this is \(U_1(\alpha)/V_1'(\alpha)\), proving (10) since the derivative of the shifting monomial multiplies a zero term.

Opposite reversals in the same grade make \(H\overline Y\) purely imaginary on the circle, also allowing \(Y=0\).
Thus the Euclidean norm of \((H,Y/D)\) is \(|Z|\), with \(Z\) nonzero.
Reciprocity makes \(R\) purely imaginary at regular boundary points.
For \(|\beta|\le1\) the summand \(z/(z-\beta)\) is the conjugate of \(1/(1-\bar\beta z)\), and for \(|\beta|>1\) it is \(1-1/(1-z/\beta)\).
Both give the negative imaginary part of the corresponding reciprocal kernel.
Writing each summand in \(K\) as \(2/(1-\overline{w_\beta}z)-1\) gives \(\Im R=-(d/2)\Im K\).
Since \(D\ge g\) and \(\Re K\ge0\) there, \(|1+K|\ge\sqrt{1+|R/D|^2}\).
Inside the disk \(1+K\) is regular and zero-free with value two at zero.
Centered Jensen on numerator and denominator gives mean logarithm \(\log2\), including any integrable boundary singularities.

Writing \(J=\max(|PH|,|L|)\), Cauchy–Schwarz gives \(J\le |PZ||1+K|\).
The identity \((PH,PY/D)=(PH,PHR/D)-(0,L)\) gives \(|PZ|\le 2J|1+K|\).
Continuity bounds \(J\) above on the circle, and \(\log J\ge\log|PH|\) almost everywhere with an integrable right side.
The two comparisons therefore give the upper cost \(\log2\) and lower loss \(\log4\) in (5).

### Covers, periods and traces

For \(P\nmid A\) every pole selected off the designated orbit for \(A/(PH)\) is a zero of \(H\).
This gives the degree bound and summing the intersection bounds gives (11) even with overlaps.
An upper-bounded subsequence of \(m(Z)\) would give bounded joint height by (5), contradicting (11) for the proposed small cover in any fixed relative window.
For each conjugate the group of all radicals of its cyclic group is closed under quotients by taking common exponents and has rank one by its torsion quotient.
Raising (7) to the order of the twist proves membership even for negative \(q\).
Thus \(d=o(d/\mu)\) groups suffice there regardless of multiplicities or added cyclotomic factors.

Power-degree preservation gives all \(d\) distinct powered conjugates in inverse pairs, so \(P_{\alpha^q}\) is monic reciprocal with constant term one.
The substitution preserves its measure \(q\mu\) and each new root has height \(qh_0/s<h_0\).
In the finite quotient the unit \(z\) satisfies \(z^s=z^q\), giving \(H=PS\) modulo \(D\) by monic division.
Monicity allows cancellation after reversal even for composite \(D\).
The product \(SW\) has negative reversal in grade \(sd\), with zero central coefficient since \(D\) is odd.
Opposite integral representatives and zero at the center give an actual lift for every \(k\ge1\).

The nonzero element \(\alpha^T-1\) belongs to \(D\mathbb Z[\alpha]\).
The lower norm bound \(D^d\) and the upper bound \(2^d e^{T\mu}\) give \(T\mu\ge d\log(D/2)\).
Using \(s\ge T\) and \(q\mu\le1+\mu\) gives the claimed vanishing ratio uniformly in \(k\) and \(D>d\), since bounded degree would allow only finitely many inputs of bounded measure.

In the expansion of \(W/P\) at zero, the coefficient of \(z^n\) for \(n\ge1\) is \(-\sum_\beta\beta^{-n}=-t_n\) by reciprocity.
The constant term of \(P\) permits formal division modulo \(D\).
At index \(is+r\) with \(1\le r<s\) the constant \(-g\) contributes nothing and precisely \(j\le i\) contribute.
The trace of \(\alpha^n(\alpha^T-1)\) is divisible by \(D\), so each index \((i-j)s+r\) reduces to \((i-j)q+r\) modulo the trace period.
Since \(c_0=1\), a block of zero residues of length \(d\) in the first \(s-1\) positive indices would propagate backwards by the unit constant term of the recurrence, contradicting \(t_0=d\not\equiv0\pmod D\).
Each disjoint full block thus contributes at least \(1/D^2\) to the squared norm of \(Y/D\).
This proves the stated floor bound at fixed input, while the logarithmic divergence for varying inputs follows from the covering argument.

### Source scope

I found the local source evidence sufficient for the uses above.
I accepted the cited external statements at their recorded scope and checked the hypotheses and normalizations using the cited local inspections.
I used the local source records for the cited passages and did not reopen the original publications or re-audit their proofs.
Den09 supplies the torus convention and Smy08 supplies the degree divisor in absolute height.
The current v997 link points to the specialization table for Lawton's theorem.
Replacing that one fragment in memory by the earlier locator and removing the assessment appendix and trailing blank line reproduces the candidate digest recorded in R2333.
The mathematical use is unchanged.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and motivation](../../claims/Yin_C_G0345_v999.md#origin) | I checked how the proposed lift and the factor comparison enter the mathematical question. |
| [Finding](#finding) | [Pole theorem](../../claims/Yin_C_G0345_v999.md#statement) | I checked (1)–(3), simultaneous quantifiers, orbit sums, the zero case and the subsequence claim. |
| [Finding](#finding) | [Congruence theorem](../../claims/Yin_C_G0345_v999.md#congruence) | I checked (4)–(7), the grading hypotheses, the small-cover condition and the scope for general pairs. |
| [Finding](#finding) | [Common factors](../../claims/Yin_C_G0345_v999.md#cancellation) | I checked the joint quotient lattice, Laurent gcd, nonmonic scalars, residual zeros and pole orders. |
| [Finding](#finding) | [Individual factors](../../claims/Yin_C_G0345_v999.md#heights) | I checked support reduction, positive limiting width, (8), removal of the designated orbit and both sums. |
| [Finding](#finding) | [Translate bound](../../claims/Yin_C_G0345_v999.md#cosets) | I checked proper subsums, the gcd, tuple rank, fiber size, (9) and the uniform constants. |
| [Finding](#finding) | [Boundary estimates](../../claims/Yin_C_G0345_v999.md#boundary) | I checked (10), both signs of the kernel calculation, boundary singularities and both inequalities in (5). |
| [Finding](#finding) | [Cover obstruction](../../claims/Yin_C_G0345_v999.md#cover) | I checked (11), the subsequence argument and the rank-one groups with variable torsion twists. |
| [Finding](#finding) | [Periodic construction](../../claims/Yin_C_G0345_v999.md#period) | I checked integral lifts, the norm estimate, coefficient residues, trace periodicity and the squared-norm bound. |
| [Finding](#finding) | [Limits of the claim](../../claims/Yin_C_G0345_v999.md#limits) | I checked the restriction to bounded joint height and the remaining freedom in auxiliary roots. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked the unit and power-field hypotheses for shrinking strict degree records as context. |
| [Finding](#finding) | [Short pair](../../claims/Yin_C_G0147_v199.md#height) | I checked (2) for arbitrary nonzero integral rows with the same probability normalization. |
| [Finding](#finding) | [Joint descent](../../claims/Yin_C_G0147_v154.md#descent) | I checked the residual-pair construction and the scope of its monicity condition. |
| [Finding](#finding) | [Bounded characters](../../claims/Yin_C_G0345_v236.md#source) | I checked BMZ07 Theorem 4.1 on fixed algebraic components with trivial torsion twists. |
| [Finding](#finding) | [Individual limit](../../claims/Yin_C_G0345_v997.md#statement) | I checked (1)–(4) there with the reduced lattice, primitive coefficients, radial shift and arbitrary root selection. |
| [Finding](#finding) | [Proper subsums](../../claims/Yin_C_G0345_v997.md#generic) | I checked rational descent, dimension one and simultaneous exclusion for finitely many fixed equations. |
| [Finding](#finding) | [Simple roots](../../claims/Yin_C_G0345_v997.md#kernel) | I checked the varying derivative relation on the fixed support and its consequence for multiplicities. |
| [Finding](#finding) | [Exceptional factors](../../claims/Yin_C_G0345_v997.md#limits) | I checked the torsion degree with multiplicities and the zero-measure alternative. |
| [Finding](#finding) | [Power bound](../../claims/Yin_C_G0345_v208.md#statement) | I checked (1) for the full exponent gcd with the field equality at that exponent. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability integral, logarithmic integrability, monomial invariance and leading scalar. |
| [Finding](#finding) | [Absolute height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial convention, finite places and degree normalization. |
| [Finding](#finding) | [Fixed systems](../literature/AAS25/Yin_U001.md#aas25-u001) | I checked the recorded consequence of Théorème 1.2 in arXiv v2 for an infinite-order algebraic parameter and arbitrary nonzero integer direction. |
| [Finding](#finding) | [Coprime pairs](../literature/AAS25/Yin_U001.md#number-field) | I checked exclusion of common nontorsion zeros for the finitely many fixed rational pairs. |
| [Finding](#finding) | [Unit equation](../literature/ESS02/Yin_U001.md#ess-exact-counting-bound) | I checked the recorded statement of Theorem 1.1 from printed pages 807–808 for finite rank, nondegeneracy and the coefficient-independent exponential bound. |
| [Finding](#finding) | [Centered Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, Section 1.2, formula (1.2) for both polynomials with possible boundary zeros. |
| [Finding](#finding) | [Specialization in v997](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | I checked the whole-polynomial limit in Theorem 14 under escape from every bounded box of relations. |
| [Finding](#finding) | [Fixed term count in v997](../literature/Dob06/Yin_U001.md#sparse-measure) | I checked Theorem 1 on the collected polynomial for the zero-measure alternative. |
| [Finding](#finding) | [Lattice estimate in v997](../literature/Hen02/Yin_U001.md#minima) | I checked the first minimum consequence in the span of the scaled boundary lattice. |
| [Finding](#finding) | [Review of the pair bound](Yin_R_G1473_v1.md#finding) | I compared the coverage of separation, entropy, shifts and exact recovery in C147 v199. |
| [Finding](#finding) | [Review of joint descent](Yin_R_G1408_v1.md#finding) | I compared the monic conclusion and the preceding coprime residual construction in C147 v154. |
| [Finding](#finding) | [Bounded-character inspection](Yin_R_G0562_v236.md#finding) | I checked the recorded field convention and Theorem 4.1 on published pages 20–21. |
| [Finding](#finding) | [Review of the radial limit](Yin_R_G2333_v1.md#finding) | I checked applicability to the mathematical body used here and the precise location of the Lawton statement. |
| [Finding](#finding) | [Review of the power estimate](Yin_R_G0562_v208.md#short-power-exponent) | I compared the prime-power and exponent bounds at the single field equality used here. |
| [Finding](#finding) | [Review of strict records](Yin_R_G1890_v1.md#finding) | I checked the scope of the strict minimum and power-field argument only. |
