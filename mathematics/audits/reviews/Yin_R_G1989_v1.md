---
author: Yin
---

# Unequal return blocks, repeated prime ideals and simultaneous denominators in C933 v49

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T22:16 UTC I found the full [statement and argument of C933 v49](../../claims/Yin_C_G0933_v49.md#statement) supported at the stated scope, including the countertest, the denominator minima and the conditional implication of (26).
For each selected block in one return, simple prime ideals also occurring in at least \(r\) other blocks account for \(H+o(H)\) of its normalized weight, with \(r\to\infty\).
The excess inside each selected value is \(o(H)\).
The proposed supply of witnesses in (26) remains open, as does the unrestricted Mahler gap.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue, development summary or defense.
I received the fixed locator, digest, scope and Task instructions and verified the working SHA-256 `4D868877CB2EBA7F9AA884B44EC6D76D2A384B4FE09142F46AB6B8C0630A9483` before inspecting the candidate.
I checked all 1,050 lines, 69,553 bytes, before any assessment append.
I read the applicable rules and Task materials, worked through the text and its necessary mathematical inputs, and formed my first findings before consulting prior project verdicts.
The candidate itself names earlier checks of its inputs.
I then compared the selected dependency decisions, findings, relationships, bindings and source evidence with the actual uses.
There was no local `mathematics/erratum.md`.
This review makes no Claim or Task decision.

### Arithmetic and uniformity

The last column of multiplication by the marked generator recovers the negatives of all nonleading coefficients, hence detects each of the \(g\) free reciprocal coefficients, including the middle one.
The arithmetic retains the entire polynomial and uses prime ideals of \(O\) even if the power basis spans a proper order.
Each complex pair counts twice and a prime of residue degree \(f\) over \(p\) contributes \(f\log p/d\) per integer order.
The height inequalities in (5) use the projective pair of integral carries, whose finite correction is nonpositive.
Locally the pole order of \(r_i-1\) is \((v(a_i)-v(c_i))_+\).
Subtracting it from \(v(a_i)\) leaves the minimum of the two carry orders, proving (6) even at primes dividing both carries.

I checked the use of v45 (9) on \(x=\alpha^m c-a\) with all three entries of \((\alpha^m c,-a,-x)\) nonzero.
Write \(H_m=mh(\alpha)\) and \(T=T(a,c)\).
The first two entries give a projective height at least \(H_m-T\), and every charged prime divides at least one of \(a,c,x\).
Thus the radical is at most \(2T+R(x)\).
In relative Theorem B the identity extension has ratio degree one and zero relative charge, and the exceptional polynomial for triples is one.
The constant for fixed positive \(\varepsilon,u\) precedes the field and the tuple.

For fixed \(\kappa'>0\), \(m\ge d^{1+\kappa'}\) gives \(d/m\le m^{-\gamma}\) with \(\gamma=\kappa'/(1+\kappa')\).
Voutier applies since \(d\ge2\) and gives \(H_m\ge 2m^\gamma/\log^3(3m)\).
Hadamard on the power basis gives \(\delta_K\le\log d+2\mu\) after dropping the nonnegative index term.
For \(u=\kappa'/4\), \(d^u\le m^{\gamma/4}\) and \(\mu/H_m=d/m\), so \(d^u(1+\delta_K)=o(H_m)\) even for unbounded \(\mu\).
For \(T=o(H_m)\) the lower limit of \(R(x)/H_m\) is therefore at least \(1/(1+\varepsilon)\) for each fixed \(\varepsilon>0\).
Letting \(\varepsilon\) decrease and using \(R(x)\le L(x)\le H_m+T+\log2\) proves the required uniform asymptotics.
The degree and the weights stay in \(K\) through any power degree drop.
The estimates apply to any moving index satisfying the same bounds, with no increase of arity.
Taking \(m=n\) also gives \(\log(2n)=o(H)\).

### Power comparison, intersections and extra orders

The half-open intervals in (7) give a strict residual less than \(n/Q\) even after reduction, with \(q\ge0\).
The congruence uses only inverses of the unit.
The residual costs at most \(H/Q\) for either sign of its exponent, and the two pairs of carries cost at most \((p+q)B\).
Taking fixed \(Q>2/\eta\) makes \(D_Q<\eta H\) eventually, uniformly over the list, forcing \(z=0\) under (2).
Then \(q=0\) would force \(p=1\) and \(x_i=0\).
With \(q>0\), the equality gives \(r_i^p=r_0^q\) and bounds the displacement by taking the height of \((a_i/c_i)^p(c_0/a_0)^q\).
The bound \(h(r_0)\ge H-B>0\) gives uniqueness of the reduced fraction.

The Bézout element in (8) has the two required powers.
Simultaneous congruence to one at a prime power makes these powers local units, so integer exponents of either sign recover the congruence for the element itself.
The two removed carry ideals cost at most \(2B\).
The finite preliminary ranges for \(p,q\) then give both floor bounds from (8), allowing equality at integral endpoints and excluding an empty range.
Consequently \(n_i/n=q_i/p_i+O_{C,\eta}(B/H)\) stays bounded away from zero.
All these lengths eventually meet the exponent \(\kappa/2\) in v45.
For each prime dividing \(M\), a denominator attaining its full order gives a \(w_i\) coprime to that prime.
Together with \(w_0=M\) this justifies the common Bézout choice, \(t^M=r_0\), \(\epsilon_i^{p_i}=1\) and the height in (4), including the singleton convention.

For a nonempty sublist the Bézout product \(Y=\omega t^g\) tests compatibility at all prime powers.
Incompatibility forces the reduced gcd to divide a nonzero difference of a root of unity from one, costing at most \(\log2\).
In the compatible case exactly \(g\) roots survive and the reduced gcd is \(\mathfrak n(Y-1)\).
For \(k=w_j/g\), removing the geometric sum in \(Y^k-1\) costs at most \((k-1)g h(t)+\log k\) in radical weight.
This leaves \(g h(t)+o(H)\), matching the log norm upper bound to that precision, also for \(k=1\).
Removing duplicate types before restoring the carries bounds the increase of a gcd by \(O_{C,\eta}(B)\).
For a pair with the reference there are \(M/p_i\) roots, giving (3) and the positive subsequential limits by restriction to that pair.
For the whole list the normalized Bézout product has \(\omega=1\), so a large common ideal removes every twist.
Conversely, with trivial twists the full gcd has both weights \(H/M+o(H)\) since \(g=1\), bounding the weight of every common divisor.
Equal reference lengths force \(p_i=q_i=1\), giving the stated adjacent carry identity.

For the reduced lcm the expansion of the union at each positive order uses only boundedly many types.
Restoring the carries costs at most the weight \(D_A\) of their lcm, which need only be bounded by \(\#A\,B\).
Thus the product radical has the additional \(O(D_A)\) error and the product excess has error \(o(\#A\,H)\), with duplicates counted in the log norm.
The scaling by distinct prime powers with coprime bases realizes a log norm increase \(H+O(b\log l_b)\sim H\) since \(H\ge b^2\log l_b\), while \(T_*\le H/b+h(\alpha)\) and \(\log(bn)=o(H)\) for this fixed polynomial.
It supplies no analogous lower bound on new prime support.
Scaling instead by \(2^l\) gives at least \((l-1)\log2\) excess and a comparable height cost when \(l\) grows proportionally to \(H\).

In (12) the two divisibilities give exactly the minimum defining \(E_{0i}\).
Increasing the two orders by the carry orders can increase it by at most their sum, so the maximum charges the reference once and the other carry ideals through their lcm.
For a positive reduced contribution the smaller order is \(k=v_{\mathfrak p}(y-1)>0\).
The excess of the larger order is the order of the geometric sum congruent to \(p_i\) modulo \(\mathfrak p^k\).
Truncating at \(k\) bounds the maximum by the order of the integer lcm of the \(p_i\).
This works without any radical lower estimate and gives no bound on equally deep shared orders.
For \(Q=\lfloor\sqrt{H/(1+B)}\rfloor\) the factorial costs at most \(Q\log Q=o(H)\).
The \(k\) remaining comparisons cost at most \(kD_Q=O_C(k\sqrt{H(1+B)})\), negligible for \(k=o(\sqrt{H/(1+B)})\).
The total estimate also needs the separate small carry lcm hypothesis.

### Polynomial arguments

In (13)–(14) the absolute coefficient sum after substitution costs at most the support size times the largest conjugate coefficient times the local exponential in \(A(F)\).
At finite places integrality preserves the lower bound by the minimum coefficient order.
The root inequality at each place, followed by cancellation of the leading coefficient by the product formula, gives \(h(F)+\log\#S+A(F)\) as an upper bound on \(h(t)\) for a nonzero substituted polynomial vanishing at \(t\).
Here \(A(F)\le D(\log2+T_*)\) by taking the maximum over all carries before averaging, with no factor for the univariate degree.
A nonzero constant cannot vanish.
The example gives \((Z-1)(t-Z)\) at cost \(H+O(1)\), so a fixed enlargement of the leading scale fails.
Expansion at \(b+Y\) gives every order in (15).
At the common zero \(1\) the first slopes are \(w_i a_i\ne0\), proving (16) and excluding a lone lowest monomial within the bound.
With integral coefficients a quadratic representation in the common ideal would indeed give \(x_0\in J^2\) and \(\Delta(x_0)\ge L(J)\).

For (18), an order at most \(e\) uses at most \(e\) nonconstant factors, leaving at least the sum after the indicated deletions.
The worst coefficient pole at each prime costs in total at most \(B'\).
Writing \(u=v(c_0)\), \(l=v(w_0)\), the constant term suffices if \(v(x_0)\le u+2l\).
Otherwise a constant replacing a linear term costs strictly more than \(l\), whereas a higher term saves at most \(l\) and requires at least one such constant per higher term.
The all-linear choice is uniquely minimal at order \(e\).
At \(e=1\) the linear coefficient alone gives \(u+l\).
This gives \(B'+e(L(c_0)+2\log w_0)\) after summation, with a single \(\log w_0\) at \(e=1\).
In (4) the first bound is \(o(H)\) if \(B'=o(H)\) and \(e(1+B)=o(H)\).

In (18a) positivity forces \(2D\tau<1\).
Distinct rounded groups have a gap of at least \((1-2D\tau)n/m\) in their original exponents.
Dividing at the upper endpoint of a cut uses the upper sum at contracting or neutral embeddings and gains the gap from the lower sum at expanding embeddings.
The absolute sum before collecting terms costs \(\log\#S+D(T_*+\log2)\) in addition to the projective coefficient height, including all binomial multiplicities.
The finite minimum persists, so the product formula forbids a nonzero cut sum.
Successive differences, or the original equality for one group, give (18b).
Only the target needs positive exponent for deletion.
The box argument for \(k\) distinct other lengths pays \(m\le(4D)^k\) with \(\tau=1/(4D)\), including \(m=1\) for \(k=0\).
Close lengths permit all exponents one but need not have a common zero.

For (19) the signed norm contribution and the denominator loss for each factor are each bounded in absolute size by \(h(\lambda)\).
Each factor costs at least \((\delta-o(1))H\), whereas their total is \(H+o(H)\).
Hence \(s\) is bounded before using (13), and every reference overlap is eventually at least \(\delta H/2\).
Simple roots and the constant term give both directions of the partition criterion.
Taking root ratios forces \(w_i\mid M\), hence \(q_i=1\) and the reciprocal sum is one.
Two factors require two halves with opposite twists, and their displayed linear combination bounds the gcd by \(2B+\log2\).
For bounded \(s\) the alternative rounding argument has \(m\le Q^s\), positive \(u_i\) and \(2s/Q<1/2\).
The partition then forces \(u_i\mid m\) and \(r_i^{m/u_i}=r_0\), independently of the radical lower bound.

### One word and the order of the limits

The two carry expressions follow from the return and \(\alpha^{-1}\in\mathbb Z[\alpha]\).
Choosing the nonexpanding expression at each embedding gives the joint bound \(\log(NA)\), even for many words with the same bounds.
Two nonzero carries cannot give a vanishing long block with this cost \(o(H)\).
For a common start the difference of two values is a unit multiple of the intervening value, giving the stated gcd bound only when that value is nonzero.

The binary count uses half-open real cells of length one and two axes of step \(1/\sqrt2\) per complex pair.
A nonzero same-cell difference would have absolute norm less than one.
The centered radii in C281 give at most \((4L_0)^d\exp((L_0-1)\mu)\) values.
Since \(\mu_*\!<\log2\) and \(d\log(4L_0)=o(L_0)\), two binary words coincide in value.
Trimming and choosing the sign give constant term one and retain divisibility by the monic \(P\).
For a fixed eligible \(P\) the same strict inequality holds for large enough \(L_0\).
The translated copies have disjoint supports, and each marked prefix contains only completed copies and one initial digit.
This gives (21) with either sign, allowing zero carries elsewhere.
In the four-cut example the two outside values have ratios \(U,-U\), their product is \(-\alpha^{-1}\) times the combined first two blocks, and their gcd divides \(2O\).
The ideal of the shorter positive-sign block at spacing \(m\) divides that of the block at spacing \(pm\), giving the claimed reciprocal limits for fixed \(p\), with repetition allowed at \(p=1\).

For (25), omitting one prime per logarithmic interval has finite reciprocal cost.
The bounded ratio in each pair therefore leaves divergent weight on the larger primes.
Integrating the induced edge weights gives at least \(aVS/4\) against vertex integral \(aV\).
Maximizing the indicated difference on a suitable interval leaves a nonempty set with each incident weight at least \(S/8\).
The distinct replaced primes at a vertex have reciprocal sum exceeding \(r(1+\log(r/\delta))\).
Greedy grouping pays at most one overshoot per group.
Divisibility of the root index by any subset of these primes has exactly the reciprocal product frequency, so the union of the \(r\) missed sets costs at most \(\delta m\).
This works at every retained vertex.

For the \(2r+2\) repetitions with error \(\delta/3\), disjoint prime lists give pairwise coprime minima.
The simultaneous residues allow arbitrarily large \(N\).
The scaling map has constant fiber size on each root set and preserves membership in the other scaled sets of that copy.
Taking the union preserves each copy's distinct witnesses despite coincidences across copies.
The width is at most \(\delta N\) for large \(N\), with the first \(2r+2\) integers consecutive.

For fixed \(\mathcal M\), \(b=\lceil X/m_0\rceil\) has \(b\ge d^{1+\kappa/2}\) eventually, \(n_0=X+O(m_0)\) and \(L_0=\lceil X^{(1+\kappa/2)/(1+\kappa)}\rceil=o(b)\).
The binary count is uniform since \(d\le X^{1/(1+\kappa)}\).
The last copy fits by \(n_s+L_0\le2n_0\).
All selected \(x_i\) occur in this one word of length \(3n_0\) with the same starting cut \(n_0\) and joint carry height \(h(\alpha)\).
Nontorsion excludes zero between any distinct marked cuts.
To use the three equal blocks for target \(i\), padding by \(n_i-n_0\) on the left and twice that on the right moves its cuts to \(n_i,2n_i\) and the total length to \(3n_i\).
The two outside values are \(\alpha^{n_i-1}\) and \(-\alpha^{-1}\).
This middle-third placement is target dependent.
The simultaneous assertion concerns the original overlapping blocks, without imposing simultaneous middle-third placements or nonzero carries at every cut.

For each nonempty sublist the prime-power calculation gives the gcd generated by \(\alpha^{b g_A}-1\), matching \(g_A\) common roots.
The power \(b g_A\) satisfies the required lower bound.
For each exact nonempty incidence pattern the alternating sum of radical weights therefore equals \(b h(\alpha)\) times its root count up to \(o_{\mathcal M}(H)\).
Removing primes repeated inside any block and bounding the lcm excess each cost at most \(\sum_i\Delta(x_i)=o_{\mathcal M}(H)\).
A pair costs at most \(\delta H+o_{\mathcal M}(H)\) by the difference of the distinct relative lengths.

The finite sums, including all inclusion-exclusion losses, precede the choice of thresholds.
For \(\delta=1/j,\ r=j\), each threshold may depend on the whole finite set, \(\kappa,\mu_*\) and the prescribed \(f\).
Uniform divergence of \(H_X\) and \(f(X)\to\infty\) allow \(m_s\le\min(f(X),\log H_X)\) and every needed total error at most \(H/j\) above that threshold.
Thus \(s+1\le m_s\), \(s\to\infty\), \(n_s/X\le(1+1/j)^2\to1\), and (22)–(23) hold uniformly on this diagonal.
No rate for arbitrary growing lists is inferred.
For each target the other \(r\) indices can vary with the prime.
This gives the squarefree \(J_i\) and its power in the product of the other ideals without requiring one fixed set of \(r\) blocks.
Charging the high multiplicities at \(1/(r+1)\) of the incidence sum and the rest to the uniform missed weights proves (24).

### What the simultaneous relations cost

With target \(i\), every exponent \(m_i/\gcd(m_i,m_j)\) on \(r_j\) divides \(m_i\), and the carry ideals are trivial.
Thus even the maximum over the other selected blocks costs at most \(\log m_i\le\log\log H_X\) in normalized weight.
At each prime in \(\mathcal P_i\) every pair contributes zero to this maximum.
The untwisted substitution has \(h(t)=H/m_0\ge H/\log H_X\).
A linear target has a simple zero at one and each higher product has order at least two, so (13) rules out any such equation below its strict cost threshold.

In (25a) the two linear forms give respectively \((z_j-z_k)x_i\) and \(a(z_j-z_k)\).
Disjoint pairs avoiding \(i\) exist for \(2l\le s\) and give \(2^l\) distinct formal monomials with nonzero coefficients.
For arbitrary such pairs the common embedding bound on the cleared tuple costs \((l-1)h(\alpha)+l(\log2+\rho)\).
The condition \(l(1+\rho)=o(H)\) allows \(l\to\infty\), makes the log support and degree costs negligible and gives \(l\tau=o(1)\) in (18a).
The common linear rescaling of \(U\) preserves the equations.
The substitution using powers \(m_j\) fails by the simple zero test, so the cost in (13) must reach \(H/m_0\).
These facts are consistent with cost \(o(H)\).
Projective rescaling one equation at a time gives no bound on the combined denominators of arbitrary pair choices.

For (25c) every product of degree at least \(l\) lies in \((t-1)^lO\).
The gcd of all targets is \((t-1)O\) by consecutiveness, so clearing all equations forces the denominator ideal to be contained in \((t-1)^{l-1}O\).
Among \(r+1\) disjoint consecutive pairs at least \(r\) avoid any target.
For the first pair \(v\ne0,1\), \(A_v+B_v=1\) and \(A_v+tB_v=t^v\), also for negative \(v\) since \(t\) is a unit.
The other forms give \(a(1-t)\) each.
This attains the lower bound with \(l\) distinct other indices per monomial.
The terms obtained by selecting \(-x_{j+1}\) in each remaining pair show that the numerators include \(A_v,B_v\) up to sign.

The powers \(\beta_l O\) are nested, so \(\beta_r O\) clears the whole indicated family sharply.
Its weight is \((r-1)(1+o(1))H/m_0\) by v45 at power \(b\).
Even at degree two the minimum common denominator has weight tending to infinity since \(m_0\le\log H_X\) and \(H\sim H_X\).
For \(w=m_s-m_0\), \(2r+1\le w=o(m_0)\) and \(m_s\le\log H_X\).
After clearing to \(\beta_r\), the Laurent sums cost at most \((w+1)V^w\) per embedding, and the other factors and remaining powers of \(a(1-t)\) fit the bound in (25e).
Averaging \(\log V\) gives \(2h(t)\) by the unit norm.
Consequently
\[
 \log(w+1)+(r-1)(\log2+h(\alpha))+2(w+r)H/m_0=o(H).
\]
The bound is on the normalized joint tuple with coordinate one, over all degrees through \(r\), targets and indicated consecutive pair choices.
The log support per equation is at most \((l+1)\log2\), and \(l(\log2+T_*)\le r(\log2+h(\alpha))=o(H)\).
This estimate does not require \(r(1+\rho)=o(H)\).

For a single target the local shortfall in (25f) is necessary and is attained by the stated scalar times a product of \(l\) pair forms, whose expanded coefficients before scaling are units.
Here the coefficient may involve \(x_i\) and has no height constraint.
At order \(k>0\) on \(t-1\), the geometric sum is \(m_i\) modulo \(\mathfrak p^k\).
The saving from the simultaneous denominator is therefore at most \((l-1)\log m_i\) in weight.
Dividing by \((l-1)H/m_0\) gives a uniform vanishing error even at the largest degree.

### Record quantifiers

At bounded degree the coefficient bounds at \(M(P)\le2\) give attainment, so failure of the unrestricted gap forces strict records of increasing degrees with positive logarithms tending to zero.
Below \(\log2\) integrality, removal of zero roots and additivity give a monic irreducible unit after a sign choice.
Smyth gives reciprocity below \(\log\theta_0\).
If \(L=\mathbb Q(\alpha^j)\) were proper in \(K\), the extensions of each embedding of \(L\) would have equal modulus on \(\alpha\).
Their product gives the norm \(\xi\), with \(m(P)=[L:\mathbb Q(\xi)]m(\xi)\), contradicting the strict decrease even at equality.
This checks the precise use of v35.

In (26) a witness includes a length \(d^2\le n\le2d^2\), an admissible ternary return and a finite comparison list on that return.
The empty list contributes zero.
The two outer nonzero values ensure the two nonzero middle carries.
The maximum at each prime is at most \((v_{\mathfrak p}(x_0)-1)_+\), so the left side is at most \(d\Delta(x_0)=o(n\mu)\) by v45 (3) at \(\kappa=1\).
Thus (26) implies v45 (21) and is excluded throughout the window at sufficiently large eligible degrees.
The countertest at \(X=d^2\) concerns specified choices on a supplied input.
It defeats an inference from repeated simple occurrences, product excess and small normalized relations to proportional excess in a selected block.
It supplies no records of arbitrarily small positive measure and no integral normalized system of these relations.
The example alone does not exclude other choices of returns or a separate argument forcing the proposed witnesses from record minimality.

Negating supply on every eligible record requires one such record with strict failure for every admissible length, return and list.
A length without an admissible choice contributes vacuously.
Negating infinitely many successes on every shrinking sequence requires an actual shrinking sequence with that universal failure on a whole tail.
Such a sequence would itself refute the positive gap.
Failure for one constructed word or even one record does not supply it.

### Source completeness and prior evidence

I found adequate identification and applicability for the mathematical inputs.
I accept Ope26u family 383 at revision `0a7d702ba75db81ba09de7600adeefcd637588c1` at the recorded external statement scope for equal-field triples.
I read the retained solution declaration and the definitions of the inequality, radical and field costs and reused the recorded normalization and external comparison evidence.
The portion comprising lines 1–81 and 109–151 of the inspected U001 reproduces the digest in R1812.
The additional bounded-extension and Jacobian sections are outside this use.
I did not build Lean, replay the external comparisons or independently audit the external proof.
The power comparison through (8), the finite estimate (12) and the polynomial tests (13)–(18b) given their hypotheses require no radical lower bound.

The mathematical prefixes of v45, v35, C917 v191 and C910 v16 match the reviewed digests in R1978, R1890, R1887 and R1668 respectively.
I used these findings only for the indicated interfaces.
R535, R509 and R515 are self-reviews.
I checked the cell count, Euler product argument and norm descent directly.
I also compared the returning-state and integer remainder uses with R800 and R1833.

I checked the cited passages of Sut21c, Hun74, Mah64, Vou96, EPF26 and AD22 directly, and reused the other source inspections below at the stated scopes.
The Dirichlet boxes and the gap argument are proved locally.
AD22 displays the individual gap inequality and identifies [Corvaja and Zannier](https://onlinelibrary.wiley.com/doi/10.1002/mana.200810300) in reference 7.
I checked [their appendix, arXiv:0711.1487v2, Lemma 2, p. 19](https://arxiv.org/pdf/0711.1487#page=19).
It gives a full-span estimate with a constant depending on the number of terms under the nonvanishing initial-sum hypothesis.
I did not verify the journal lemma numbering or a sharper journal estimate, and neither supplies a premise here.
[DLMF 27.11.8](https://dlmf.nist.gov/27.11.E8) confirms the divergence used in the prime selection, for which the finite Euler products in C220 already suffice.
The fixed-field comparisons in CZ05 and Xia24 provide no varying-field estimate used here.
No assertion of novelty or whole external proof review is made.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v49 statement](../../claims/Yin_C_G0933_v49.md#statement) | Full hypotheses (1)–(2), conclusions (3)–(4), empty comparison list, varying inputs, uniformity and all subsequent assertions. |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v49.md#provenance) | Fixed mathematical question and relation to v45 only. |
| [Finding](#finding) | [Power comparison](../../claims/Yin_C_G0933_v49.md#proof) | Projective normalization, (5)–(8), vanishing of the comparison element under (2), uniqueness, floor endpoints and normalized Bézout construction. |
| [Finding](#finding) | [Intersections and unions](../../claims/Yin_C_G0933_v49.md#union) | Both weights, multiplicities and all uniform error scales in (9)–(11). |
| [Finding](#finding) | [Simultaneous congruence](../../claims/Yin_C_G0933_v49.md#the-weight-of-one-simultaneous-congruence) | Compatibility, local gcd, geometric sum, bounded representatives, pair limits, equal lengths and common ideal. |
| [Finding](#finding) | [Union calculation](../../claims/Yin_C_G0933_v49.md#passing-from-intersections-to-a-union) | Levelwise counting, carry lcm cost and product excess. |
| [Finding](#finding) | [Extra orders](../../claims/Yin_C_G0933_v49.md#additional) | Exact two divisibilities, truncation, lcm in (12), residual case and growing parameters. |
| [Finding](#finding) | [Polynomial test](../../claims/Yin_C_G0933_v49.md#identities) | Finite hypotheses, coefficient sums, product formula, both directions in (14) and sharp leading scale. |
| [Finding](#finding) | [Orders at a common zero](../../claims/Yin_C_G0933_v49.md#orders) | All expansion orders, lowest homogeneous part, single monomial and ideal-square implication. |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_G0933_v49.md#deletion) | Orders zero through e in (17), deleted factors, denominator budget and both constants in (18). |
| [Finding](#finding) | [Length test](../../claims/Yin_C_G0933_v49.md#rounding) | Gaps, support and degree costs, (18a)–(18b), zero comparison exponents and both rounding choices. |
| [Finding](#finding) | [Single product](../../claims/Yin_C_G0933_v49.md#products) | Bounded factor count, multiplier costs, equivalence (19), two factors and independent bounded-count argument. |
| [Finding](#finding) | [Returns](../../claims/Yin_C_G0933_v49.md#returns) | Both expressions at each cut, (20), bounded integer digits, nonvanishing and common-start exception. |
| [Finding](#finding) | [Ternary prescription](../../claims/Yin_C_G0933_v49.md#ternary) | Binary collision, all spacings and signs in (21), adjacent example, two twists and reciprocal limits. |
| [Finding](#finding) | [Carry costs](../../claims/Yin_C_G0933_v49.md#content) | Scaled alphabet and disjoint-pair examples, joint height, lcm increase and radical limitation. |
| [Finding](#finding) | [Simultaneous assertions](../../claims/Yin_C_G0933_v49.md#many) | Every quantifier, (22)–(24), record window, target-specific padding and claimed relation and denominator ranges. |
| [Finding](#finding) | [Relative lengths](../../claims/Yin_C_G0933_v49.md#lengths) | Prime pairing, averaging, vertex selection and the simultaneous incidence bound (25). |
| [Finding](#finding) | [Consecutive indices](../../claims/Yin_C_G0933_v49.md#consecutive) | Coprimality, simultaneous prescription, fiber counts, possible overlaps and width. |
| [Finding](#finding) | [One return](../../claims/Yin_C_G0933_v49.md#realization) | Spacing and fit, common starting cut, gcd identities, transfer of all nonempty patterns and cost of higher orders. |
| [Finding](#finding) | [Diagonal choice](../../claims/Yin_C_G0933_v49.md#the-order-of-the-limits) | Fixed finite estimates, thresholds, arbitrary diverging cap, uniform errors and product radical. |
| [Finding](#finding) | [Countertest](../../claims/Yin_C_G0933_v49.md#test) | All reference choices, finite extra-order bound, untwisted height scale and failure of fixed proportional overlaps. |
| [Finding](#finding) | [Arbitrary pairs](../../claims/Yin_C_G0933_v49.md#relations) | Both identities (25a), distinct products, (25b), separate normalizations and compatibility of the polynomial tests. |
| [Finding](#finding) | [Least denominators](../../claims/Yin_C_G0933_v49.md#denominator) | Simultaneous and individual minima (25c)–(25f), joint normalized height, growing degrees and uniform savings. |
| [Finding](#finding) | [Strict record implication](../../claims/Yin_C_G0933_v49.md#records) | Record reduction, full witness quantifiers, (26), contradiction, both negations and limits of the example. |
| [Finding](#finding) | [Attribution and limits](../../claims/Yin_C_G0933_v49.md#inputs) | Source roles, CZ11 appendix and journal distinction, DLMF attribution, comparisons and actual external reliance. |
| [Finding](#finding) | [Task selection](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active individual objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original total measure, primitive reduction and completion boundaries. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted inputs and both alternatives, without a completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 full arithmetic observation requirement, for context only. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#observations) | Rational reciprocal perturbations and rank convention only. |
| [Finding](#finding) | [Observation decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selection of the convention and reviewed version. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the observation space only. |
| [Finding](#finding) | [v45 hypotheses](../../claims/Yin_C_G0933_v45.md#statement) | Unit, degree, unrestricted measure and moving-input uniformity. |
| [Finding](#finding) | [v45 weights](../../claims/Yin_C_G0933_v45.md#weights) | Prime ideals, orders and both normalized weights. |
| [Finding](#finding) | [v45 heights](../../claims/Yin_C_G0933_v45.md#proof) | Product formula and generated ideal in the triple. |
| [Finding](#finding) | [v45 field error](../../claims/Yin_C_G0933_v45.md#field) | Equal-field triples in (4), power-basis determinant in (5) and uniform costs in (6). |
| [Finding](#finding) | [v45 differences](../../claims/Yin_C_G0933_v45.md#difference) | Integral moving pair, nonzero triple, bounds and order of limits for (9). |
| [Finding](#finding) | [v45 middle value](../../claims/Yin_C_G0933_v45.md#middle) | All three nonzero values and unnormalized estimate (3) at exponent one. |
| [Finding](#finding) | [v45 cuts](../../claims/Yin_C_G0933_v45.md#returns) | Equation (17), prefix and suffix, boundary carries and use of (9). |
| [Finding](#finding) | [v45 equal lengths](../../claims/Yin_C_G0933_v45.md#several) | Comparison with (19) and its restrictions on growing lists. |
| [Finding](#finding) | [v45 proposal](../../claims/Yin_C_G0933_v45.md#records) | Precise three-block requirements and threshold in (21), sufficiency and failure conditions only. |
| [Finding](#finding) | [v45 dependencies](../../claims/Yin_C_G0933_v45.md#inputs) | Triple use distinguished from other arities and the separate record reduction. |
| [Finding](#finding) | [v45 selection](../../claims/Yin_C_G0933_v45.md#decision-cost-of-a-progression) | Adopted argument and R1978 for the preceding scopes. |
| [Finding](#finding) | [R1978](Yin_R_G1978_v1.md#finding) | Independent coverage of v45 moving differences, field costs, returns and record implications only. |
| [Finding](#finding) | [R1978 source scope](Yin_R_G1978_v1.md#source-completeness-and-review-limits) | Norm conventions, triple reliance and limits on external verification. |
| [Finding](#finding) | [v35 records](../../claims/Yin_C_G0933_v35.md#records) | Minima over all integer competitors, (9), unit and reciprocal restrictions and norm descent. |
| [Finding](#finding) | [v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selected record reduction only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent relationship, reviewed version and bindings for the record reduction. |
| [Finding](#finding) | [R1890 records](Yin_R_G1890_v1.md#records-and-the-variable-rank) | Attainment and all-power descent, excluding the code estimates. |
| [Finding](#finding) | [C231](../../claims/Yin_C_G0231_v1.md#statement) | Part D for the norm of an algebraic unit under a degree drop. |
| [Finding](#finding) | [C231 argument](../../claims/Yin_C_G0231_v1.md#argument) | Retained norm calculation only. |
| [Finding](#finding) | [C231 descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), degree, embedding multiplicity and positive measure. |
| [Finding](#finding) | [C231 selection](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Adoption of the descent argument with self-review. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the relative norm argument. |
| [Finding](#finding) | [C212](../../claims/Yin_C_G0212_v1.md#statement) | Part B for returning paths at a unit. |
| [Finding](#finding) | [C212 argument](../../claims/Yin_C_G0212_v1.md#argument) | Retained inverse carry expressions only. |
| [Finding](#finding) | [C212 carry](../../claims/Yin_C_G0212_v1.md#carry-state-bound) | Two endpoint formulas and integrality. |
| [Finding](#finding) | [C212 selection](../../claims/Yin_C_G0212_v1.md#decision-isolated-whole-review-20261023-m04) | Selection of the returning-state argument and R800. |
| [Finding](#finding) | [R800](Yin_R_G0800_v1.md#fresh-c212-whole) | Independent coverage restricted to the returning-state identity. |
| [Finding](#finding) | [C281](../../claims/Yin_C_G0281_v1.md#statement) | Binary support bound at arbitrary positive length. |
| [Finding](#finding) | [C281 argument](../../claims/Yin_C_G0281_v1.md#argument) | Retained proof of (1) only. |
| [Finding](#finding) | [C281 grid](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Centered coordinate radii, half-open cells, both complex axes and absolute constant. |
| [Finding](#finding) | [C281 selection](../../claims/Yin_C_G0281_v1.md#decision-complete-retained-proof-adoption) | Selected grid argument and self-review. |
| [Finding](#finding) | [R535](Yin_R_G0535_v1.md#current-effective-height-one-finding) | Self-review of the support and collision calculation. |
| [Finding](#finding) | [C917 v191](../../claims/Yin_C_G0917_v191.md#proof) | Same norm count, with unrestricted mask sufficient here. |
| [Finding](#finding) | [C917 selection](../../claims/Yin_C_G0917_v191.md#decision-spectral-gap-cost) | Selection of the input count and R1887 only. |
| [Finding](#finding) | [R1887](Yin_R_G1887_v1.md#finding) | Independent coverage of the norm count only. |
| [Finding](#finding) | [C220](../../claims/Yin_C_G0220_v1.md#statement) | Identification of the elementary divergence step only. |
| [Finding](#finding) | [C220 argument](../../claims/Yin_C_G0220_v1.md#argument) | Finite Euler products versus the harmonic partial sums. |
| [Finding](#finding) | [C220 divergence](../../claims/Yin_C_G0220_v1.md#discriminant-divergence) | Prime reciprocal divergence and DLMF 27.11.8 attribution, without a distribution rate. |
| [Finding](#finding) | [C220 selection](../../claims/Yin_C_G0220_v1.md#decision-complete-retained-proof-adoption) | Adoption of the elementary argument with self-review. |
| [Finding](#finding) | [R509](Yin_R_G0509_v1.md#current-reciprocal-family-finding) | Self-review of the divergence argument only. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total root product, multiplicities, leading coefficient and absolute height in any containing field. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | Integer prime orders, residue degrees and absolute prime norms. |
| [Finding](#finding) | [Sut21c norms](../../literature/pdf/Sut21c.pdf#page=4) | Lecture 6, Propositions 6.6–6.7 on principal and multiplicative ideal norms. |
| [Finding](#finding) | [Sut21c absolute norm](../../literature/pdf/Sut21c.pdf#page=8) | Remark 6.13 on positive generators and absolute field norms. |
| [Finding](#finding) | [AD22](../literature/AD22/Yin_U001.md#lacunary) | Projective coefficient convention and proof of Proposition 3.3 as gap attribution only. |
| [Finding](#finding) | [AD22 gap](../../literature/pdf/AD22--author.pdf#page=9) | Manuscript p. 8, displayed estimate at an individual cut. |
| [Finding](#finding) | [AD22 reference](../../literature/pdf/AD22--author.pdf#page=10) | Manuscript p. 9, reference 7 identifying the journal work. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | CZ11 identification and corresponding appendix, used for attribution only. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for a nontorsion unit of degree at least two at statement scope. |
| [Finding](#finding) | [Voutier manuscript](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Page 4, strict lower bound on total logarithmic measure. |
| [Finding](#finding) | [Mah64](../../literature/pdf/Mah64--reprint.pdf#page=2) | Lemma 1, original p. 257, determinant inequality on the transposed embedding matrix. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published edition and retained scope for pp. 169–175. |
| [Finding](#finding) | [Smy71 statement](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict threshold at the plastic number for a monic irreducible minimum. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Applicability of the main theorem independently of the constant endpoint qualification. |
| [Finding](#finding) | [Hun74 Bézout](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | Selected principal ideal and finite gcd statements over the integers. |
| [Finding](#finding) | [Euclidean integers](../../literature/pdf/Hun74.pdf#page=165) | Printed p. 139, integer example and III.3.9. |
| [Finding](#finding) | [Integer combinations](../../literature/pdf/Hun74.pdf#page=166) | Printed p. 140, III.3.11 for finite lists. |
| [Finding](#finding) | [Simultaneous residues](../../literature/pdf/Hun74.pdf#page=157) | Printed p. 131, III.2.25 for pairwise comaximal moduli in the integers. |
| [Finding](#finding) | [R1833](Yin_R_G1833_v1.md#finding) | Prior independent source check of III.2.25 on integer prime powers only. |
| [Finding](#finding) | [EPF26](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | One and several coordinates, attribution only. |
| [Finding](#finding) | [Dirichlet slide](../../literature/pdf/EPF26.pdf#page=8) | Common denominator and error convention, with strict integer box estimates checked locally. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383 revision and distinction between specification and solution. |
| [Finding](#finding) | [Ope26u unit](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Equal-field triple statement and original evidence scope only. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Equation (1) with relative degree bound one, exceptional polynomial one and arbitrary positive rate. |
| [Finding](#finding) | [Height and radical](../literature/Ope26u/Yin_U001.md#normalization) | Equation (2), projective finite minimum and one normalized charge per unequal-order prime. |
| [Finding](#finding) | [Acceptance limits](../literature/Ope26u/Yin_U001.md#evidence) | Recorded outside verification and scope of reliance without local replay. |
| [Finding](#finding) | [Solution declaration](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 11–25, relative Theorem B and its proof entry. |
| [Finding](#finding) | [Inequality](../../literature/pdf/Ope26u/HigherAbc-HeightInequality.lean) | Lines 11–30, ratio field, nonvanishing and order of quantifiers. |
| [Finding](#finding) | [Projective terms](../../literature/pdf/Ope26u/ProjectiveRadical.lean) | Lines 12–22, single division by the degree and valuation test. |
| [Finding](#finding) | [Costs](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, relative charge and base-field cost. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, normalized logarithmic discriminant. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Prior independent equal-field unit triple and normalization evidence, without extending it to the moving carries. |
| [Finding](#finding) | [v4 root estimate](../../claims/Yin_C_G0933_v4.md#curves) | Local leading-coefficient comparison in (10) only. |
| [Finding](#finding) | [C901 v501](../../claims/Yin_C_G0901_v501.md#one) | One-point derivative deletion for comparison only. |
| [Finding](#finding) | [C912](../../claims/Yin_C_G0912_v1.md#compression) | Integral gap argument for comparison only. |
| [Finding](#finding) | [C345 v221](../../claims/Yin_C_G0345_v221.md#supply) | Different prime pairing with order restrictions, for comparison only. |
| [Finding](#finding) | [C94](../../claims/Yin_C_G0094_v1.md#oriented-row-bound-failure) | Single-row construction and its use of divergent reciprocal sums, for comparison only. |
| [Finding](#finding) | [CZ05](../literature/CZ05/Yin_U001.md#s-unit-gcd) | Proposition 2, fixed field and places, for comparison only. |
| [Finding](#finding) | [Xia24](../literature/Xia24/Yin_U001.md#all-places) | Theorem 1.3, fixed data and exceptional set, for comparison only. |
