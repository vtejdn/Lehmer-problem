---
author: Yin
---

# Frequency costs for two segments of a return in C933 v63

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-16T00:04 UTC I found [C933 v63](../../claims/Yin_C_G0933_v63.md#statement) mathematically supported throughout.
This covers (1)–(12), including the conditional estimates, the two zero quadratic coefficients in (4) and the qualifications about strict records.
The prime conclusions require the additional hypotheses of Theorem 2.
The uniform saving and the existence of shrinking records both remain open.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, without collaborator dialogue or a proposer defense.
I received the fixed locator and digest, review questions, Task and allocation limits, and the authorization concerning SharpHigherABC.
Before inspecting v63 I verified SHA-256 `1D344B31749AAC019B98896FBAE656A7C72CA72B640482D4674F6B4597945299` for the 24,109 working bytes, lines 1–435 before any decision append.
I read the applicable rules and Task materials, the complete candidate, its necessary mathematical inputs and the source statements.
I formed first findings before reading the earlier project verdicts.
I then compared the selected decisions, review relationships and bindings with the actual uses, and checked the defining source interfaces and verification evidence.
There was no local mathematics erratum or relevant pending objection.
I make no Claim or Task decision.

### The atom estimate

Monic division gives the power basis of \(\mathbb Z[\alpha]\).
Integration over the dual torus selects the target by orthogonality in each coordinate.
Taking the absolute value inside the integral removes the phase and leaves the product of the nonnegative digit transforms.
The transform of \(\widetilde p\) minus that of \(p\) is \((1-\cos t)/6\ge0\).
Replacing every factor by the larger one therefore bounds each atom by the probability of zero under \(\widetilde p\) throughout.
Targets outside the order have zero mass.
The empty mask satisfies (5) with equality at zero.

I checked the construction in v62 directly.
The inverse exterior roots form a nonempty conjugation-invariant subset of the roots of \(P\) by positivity and reciprocity.
Their polynomial \(F\) divides \(P\) over the reals.
Multiplication by \(X\) modulo \(F\) is invertible, has decaying powers and has determinant of modulus \(e^{-\mu}\).
Decay gives convergence of the sum of outer products, and the spanning orbit of the constant one makes the sum \(W\) positive definite.
Multiplying \(W-T_0WT_0^{\mathsf T}\) on both sides by \(W^{-1/2}\) gives \(I-TT^{\mathsf T}=v_0v_0^{\mathsf T}\), hence \(1-a=(\det T)^2=e^{-2\mu}\).
No bound on the conditioning of the change of basis is needed.
The inverse of \(TT^{\mathsf T}\) is \(I+v_0v_0^{\mathsf T}/(1-a)\).
Expansion gives
\[
  \|x'\|^2-\|x\|^2=(y^2-2y\xi+a\xi^2)/(1-a)
\]
for each real digit, independently of any law in v62.

Under \(\widetilde p\), the second, fourth and sixth moments of \(\sqrt3\,\delta\) are \(1,3,9\).
Averaging the exponential of minus half the energy difference gives precisely (6).
In the analytic series in \(a,t=y^2\), a term of total degree \(j\) uses moments of orders at most \(2j\).
Completing the square for a standard Gaussian gives exactly \(\sqrt{1-a}\), so all differences through degree two vanish.
At \(a=0\) the first difference is \((9-15)t^3/720=-t^3/120\).
On a fixed small rectangle the pure higher powers cost at most \(t^3/240\) and absolute convergence bounds the other terms by \(C_1(at^2+a^2t+a^3)\).
After division by \(a^3\) the upper polynomial in \(t/a\ge0\) has finite supremum.
Away from zero the strict series comparison at \(a=0\) persists on compact sets, and for \(a\le1/4\) the tails are bounded by a constant times \(\exp(-y^2/2+4\sqrt3\,|y|/3)\).
This gives an absolute uniform upper error, including when \(y\) varies with \(a\).

With initial state zero the final state is \(-T^{-n}\sum_i T^iv_0\xi_i\).
A digit polynomial vanishing at \(\alpha\) is divisible by \(P\) before the common scaling, and therefore gives final state zero in the original order of indices.
At an omitted digit the energy increment is nonnegative.
At an active digit independence permits (6) conditional on the past, with factor \(e^{-\mu}+O(a^3)=\exp(-\mu+O(\mu^3))\).
The final Gaussian weight dominates the zero-event indicator, proving (5) on arbitrary masks without invoking either entropy estimate of v62.

### The two lists and the cost of the descriptions

On a return the two boundary equations are \(X(\alpha)=\alpha^n a\) and \(Y(\alpha)=-a\) for \(a=y_n\).
The carries are integral because \(\alpha\) is a unit.
The prefix bounds the expanding conjugates and the returning suffix bounds the contracting ones, with either bound on the circle.
The half-unit cells of v59 have diameter below one also in each complex coordinate, so the integral norm separates the possible starts within the stated \((8n+1)^d\) count.
This union over deterministic data uses the original independent digit law.

Two zero times at distance at most \(d\) force every intervening digit to vanish by minimal degree.
In each row a run ending at \(n\) loses no counted zero and any other run loses just its last zero in passing to forced digits.
This gives (9), counting a double zero twice.
The complement of the zero runs has \(O(1+n/d)\) intervals of simultaneous nonvanishing.
Splits at distances greater than \(H\) add at most \(n/H\) groups.
Marking whole short gaps keeps \(J\) disjoint from both forced sets, even when a gap contains columns of type \(D\).
Only first hits and hits after gaps exceeding \(h\) can fail to contribute a distinct mark, giving (10).
Group boundaries and gaps longer than \(h\) also bound the number of marked intervals.
Greedy selection skips less than \(h\) before the last original gap of length at most \(H\), so consecutive recorded times are at distance at most \(h+H\le2H\).
Adding endpoints and the two possible anchor pairs per group only shortens these steps.
Ordered endpoint and time lists with bounded flags determine the required data, including singleton groups and absent anchors.
There is no choice of an arbitrary subset of hidden hits in this count.

Given either whole row and the common data, the norm at every recorded hit is known for the other row.
If its anchor is absent all its marked digits in the group vanish.
Otherwise each trial string on the anchor contains a nonzero digit and gives \(f\ne0\) by \(h<d\).
For its unknown starting carry \(Y_0\) the two known norms determine
\[
 Q(Y_0/f)=Q(Y_0)/Q(f),\qquad
 \operatorname{Tr}_{K/K^\iota}(Y_0/f)
     =\big(Q(Y_0+f)-Q(Y_0)\big)/Q(f)-1 .
\]
This allows at most two values even for a repeated root.
The two anchor boundaries are then fixed because the trial string fixes the end carry given the start carry.
On each new step of length \(t\), a known earlier carry is the forward translate, and a known later carry \(Y_1\) gives the backward translate \(\alpha^tY_1\) with the string negated.
Both are allowed in v59 (1) since \(Q(\alpha)=1\) and \(6(t-1)<d\) for \(1\le t\le2H\).
There is no bound required on the translate.
In v59 the dependent differences lie on a fixed-field line with nonzero quadratic coefficient.
Independent rows give an injective Laurent numerator with length at most \(16t^3\) here and autocorrelation width at most \(6(t-1)\).
The degree condition forces exact equality, after which reciprocal factor allocations, the two scalar signs, the bounded shift and Smyth's threshold give polynomially many strings.
This applies to a whole step including unmarked digits and skipped hits.
Forgetting those digits can only decrease the number of restrictions.

The anchor logarithmic cost is \(O((1+n/d)h)=O(n/h)\).
There are \(O(1+n/h)\) propagation steps with polynomially many choices each.
The binomial bound in v59 for the ordered lists of that size gives the same logarithmic cost \(O(n\log(2d)/h)\).
This includes the polynomially many frequency counts.
Voutier applies to a nonzero nontorsion root and gives \(\mu^{-1}<\log^3(3d)/2\).
Consequently (8) holds since \(d\log(4n)/n=O_\kappa(d^{-\kappa}\log d)\) by monotonicity and \(\log(2d)/h=O(d^{-1/2}\log d)\).
Both errors divided by \(\mu^3\) vanish and \(n\mu^3\to\infty\).

### Both evaluations and the two probability bounds

In (11) the two factors before squaring are the respective marked probabilities times the same square root of the product of the unmarked probabilities.
For fixed \(X\) the first list bounds the number of \(Y|_J\) before fixing any of \(Y|_{F_Y}\).
Each candidate leaves one target for the latter evaluation, with the original exponents.
After that atom bound, summing over \(X\) retains its separate target and replaces \(p_J(X)^2\) by \(q^m\) times the probability under \(\widetilde p\).
Thus each sum is at most \(q^m\exp(-(m+r_X+r_Y)\mu+O(n\mu^3))\), using the reverse list for the second sum.
This also covers empty free sets.
The square root keeps both evaluation costs, and restoring the forced digits gives a negative logarithm at least
\[
  s\log2+m\log(8/3)+(2n-s-m)\mu-O(n\mu^3),
\]
since \(r_X+r_Y=2n-s-2m\).
The coefficients of \(s,m\) after collecting terms are \(\log2-\mu,\log(8/3)-\mu>0\) eventually.
Equations (9)–(10) and the description count therefore give (2) for arbitrary varying sets, including the empty set with infinite infimum.

For the lower bound the original features impose independent per-column costs, with mass \(3/8\) for equal differences at \(B\).
Inside each old class all bits on zero labels are determined, and at \(B\) the first piece evaluation and the recorded bit differences determine the second piece evaluation.
The centered norm cells of C281 have widths \(1\) and \(1/\sqrt2\) in real and complex Cartesian coordinates respectively.
They separate distinct integral values by the norm and give \((4l)^d e^{(l-1)\mu}\) as a support bound for a piece of length \(l\ge1\).
At most ten nonempty pieces suffice and their selected lengths sum to \(n\sum_\pi l(\pi)\nu^0(\pi)\).
The split into at most \(M\) refinements retains at least \(1/M\) of each old collision mass, regardless of color dependence.
The logarithmic overhead beyond the selected lengths is at most \(n\mu^3+10d\log(4n)\), giving (12).
Equal evaluations reset the carries at all boundaries, first through the first row and then through the second.
The prescribed zero labels stay zero and the prescribed equal pair has identical trajectories.
Extra coincidences only coarsen the partitions.

Every strict merge costs at least \(\log(3/2)-\mu\) eventually, the increment from \(B\) to \(Z\).
With a sufficiently small fixed positive \(\Delta\), taking \(A_0\Delta\) above the error constant in (2) plus two makes the excluded mass \(o(1)\) times (12).
Perturbing toward \(D\) reduces the maximal possible cost by \(A_1\mu^3(2\log2-2\mu)\) before rounding.
The rounding error is \(O(1/n)=o(\mu^3)\), uniformly even at vertices with zero lengths.
With the stated margin \(4\mu^3\), the diagonal mass \(2^{-2n}\) is at most \(e^{-2n\mu^3}\) times the lower bound in (12).
Survivors lie within \(2(A_0+A_1)\mu^3+10/n\) of the target in \(\ell^1\).
This permits a fixed absolute \(C\), including at the all-zero vertex, without asserting a distinct pair at the exact vertex.
Uniform Lipschitz continuity gives both sides of (3).
At \(D\) the minimum is \(2\mu\) eventually, so (2) and (3) give \(-n^{-1}\log\Pr(\mathcal E)=2\mu+O(\mu^3)\).
Division subtracts this rate, preserving the one-sided nature of (2) and the two-sided neighborhood estimate in (3).
The constants can be absolute with onset as specified in Theorem 1.

### The arithmetic dependency and its source boundary

I checked the moving-binomial argument of v56 through (3) and its use in v59 (12).
Write \(H_*=n\mu/d\) for the height scale here, distinct from the gap cutoff in v63.
For a field of two conjugates of degree \(D\le d^2\), the rational basis of integral products and the embedding determinant in v45 give \(\delta_E\le\log D+4\mu\).
Thus \(D^{\kappa/4}(1+\delta_E)\) and \(\log(2n)\) are \(o(H_*)\) by Voutier.
For \(z=\alpha^nb-a\) with the two allowed nonzero integral coefficients, \(h(a/b)=o(H_*)\) excludes \(z=0\).
The triple \((\alpha^nb,-a,-z)\) has height at least \(H_*-h(a)-h(b)\) and radical at most \(R_K(z)+2h(a)+2h(b)\).
Relative Theorem B over equal fields has exceptional polynomial one for this triple.
Taking the limit before decreasing its tolerance and using the upper norm estimate gives \(L_K(z)\sim R_K(z)\sim H_*\) with v45's degree normalization.

I accept the equal-field theorem and (J) in Ope26u-U001 at statement and applicability depth under the supplied literature authorization.
The recorded OpenAI family 383 revision is `0a7d702ba75db81ba09de7600adeefcd637588c1`.
The inspected U has SHA-256 `62406C8761A07EA0C2B0E012BA5BBECFB3C901C6E57BFDAB0FA4BE84C778399B`.
I checked the direct declaration, its proposition, the defining conventions and its invocation by the solution.
For equal fields the relative degree is one and the relative charge vanishes.
The constant rate \(\kappa/4\) works for each function in the field-cost hypothesis because its value there is fixed.
The field generated by the two quotient classes is essentially of finite type.
Representatives preserve each fixed operation eventually along the ultrafilter, and the height bound \(O_x(H_*)\) follows for each expression by the height inequalities and survival of nonzero denominators.
The generated-field height agrees after extension by the embedding multiplicities and the local degree sum.
At a finite prime of index \(e\) and residue degree \(f\), the weight \(ef/D\) gives
\[
  w_v\log|z|_v=-v_{\mathfrak p}(z)\log N\mathfrak p/D,\qquad
  w_v s_v=\log N\mathfrak p/D .
\]
There is one step if any member of the selected tuple is a nonunit.
The infinite multiplicities are one or two and there is no step there.
For each fixed finite list with nonzero determinants and each positive tolerance, the eventual assertion permits every subsequent choice by place.

Equal embeddings compare ratios by cross multiplication and inverse embeddings replace the second ratio by its dagger.
Otherwise equality of the positive heights forces equal absolute exponents in any multiplicative dependence, contradicting degree preservation after powering or inversion.
For \(j\ne0\) the AV12 height product on \(\xi,\xi^i\psi^j\) gives the lower bound \(1/(d(33600\log(3d^2))^{36})\) for the second height.
Multiplication by \(n\) dominates the logarithmic coefficient losses, as does \(|i|H_*\) for \(j=0,\ i\ne0\).
Thus \(h(X^iY^j)\) diverges for every fixed \((i,j)\ne(0,0)\), with \(X,Y\) the moving quotients of v56.

In transcendence degree one separability gives nonzero logarithmic differentials of both generators.
Selecting the larger modulus of \(1\) and \(J=d\log Y/d\log X\) costs only \(o(H_*)\) in nonunit supports, forcing \(h(J)=o(H_*)\).
A transcendental \(J\) would give a fixed equation for \(X\) with coefficient heights \(o(H_*)\) and surviving leading coefficient, contradicting \(h(X)\sim H_*\) by the root bound.
For algebraic \(J\), differentiating a shortest relation over the algebraic constants after division by one term forces every remaining monomial to have zero differential.
Such elements are algebraic in characteristic zero here, contradicting divergence.
In dimension two the complementary determinant \(XY/((1-X)(1-Y))\) at simultaneous positive orders \(s,t\) leaves \(s+t-1\ge\min(s,t)\) after the step.
Elsewhere the original determinant is one and the nonunit cost is \(o(H_*)\).
Restoring the integral binomials costs at most the normalized log norms of the two cleared factors, also at poles.
A violating subsequence would persist along its ultrafilter.

In the normal closure the ramification divisor of each transported order cancels against the averaging weight for pair minima.
The total above each rational prime is its norm order independently of the chosen place.
At fixed degree the finitely many ramified primes have bounded truncated contribution and negligible excess.
Away from them integral excess pays for the whole offending order with factor at most \(d+1\).
The pair minima then exclude simultaneous unrelated entries up to negligible mass, including inverse pairs unless \(r=r^\dagger\).
When \(r=r^\dagger\) the mean absolute mismatch of inverse entries sums with log weights to \(2L_K(z)-2G_{\sigma K}(\sigma z,\sigma\iota z)=o(H_*)\), paying for singleton orders.
Sequential uniformity in the coefficients and finiteness of polynomials at fixed degree permit the common tolerance \(2^{-3d}\) before \(d\) grows.
This gives the ineffective \(n_*(d,3)\), with \(4^d\) only a lower bound.

### Prime events, records and remaining scope

For a return the sliding sum equals \(\alpha^n y_{n+j}-y_j\).
The conjugate bound gives carry heights at most \(\log(2n)\), within the coefficient allowance of v56.
A zero carry leaves norm at most \((2n)^d\), with score zero for a zero argument.
For nonzero carries \(r=y_j/y_{n+j}\) satisfies \(r=r^\dagger\) exactly at \(B\).
The difference between \(\log\operatorname{rad}W_j\) and \((\log W_j)/e(r)\) is bounded in absolute value by the mass of wrong orders, with \(e(r)=2\) at \(B\) and \(1\) at \(D\).
Together these estimates give v59's simultaneous error bound, which is \(o(\mu^3)\) since \(d\log(2n)/(n\mu^4)\to0\) and \(2^{-3d}/\mu^3\to0\).
The middle interval thus counts exactly \(B\) and the deficit is the mass of \(Z,L,R\) plus half the mass of \(B\) up to this error.

For the first constraint a unit of deficit costs at least \(\log2-\mu\) above the baseline \(2\mu\), with equality for \(L,R\).
The second requires mass at least \(\lambda\) on \(B\), costing \(\log(8/3)-\mu\) per unit above baseline.
Equation (2) gives the upper bounds on probability.
For either lower bound the extra \((2C+2)\mu^3\) in the chosen coordinate dominates the neighborhood loss and the uniform score error.
The centers remain feasible eventually for each fixed \(0<\lambda<1\).
Applying (3) proves (4) with normalization by \(n\), without an endpoint assertion or any claim for a product over different windows.

The working input retains the whole integral polynomial.
The last column of multiplication by \(\alpha\) in the power basis lists the negatives of all nonleading coefficients and has rank \(d/2\) on reciprocal directions, including the middle coefficient.
No reconstruction from the frequencies is used.
At bounded degree the coefficient bounds for \(M\le2\) give attainment among all integer competitors.
Strict decreases below the plastic number force monic irreducible units up to sign by multiplicativity and removal of zero roots, and reciprocity by Smyth.
For a proper \(L=\mathbb Q(\alpha^j)\), the extensions of an embedding of \(L\) agree in modulus on \(\alpha\).
Thus \(\gamma=N_{K/L}\alpha\) has lower degree and \(m(\gamma)=\mu/[L:\mathbb Q(\gamma)]>0\), contradicting strict decrease even at equality.
Failure of a gap would consequently supply the indicated records.
The choice \(n=d^2\) suffices for Theorem 1.

For fixed \(0<\lambda<1\), one color and the chosen threshold, negating v59 (15) requires for every \(\epsilon>0,d_0\) an eligible record at \(d\ge d_0\) with \(P_\lambda>\exp(-n(\lambda\log2+\epsilon))\).
The expansion on hypothetical shrinking inputs supplies no such records.
Neither alternative of G0001 follows.

### Source completeness and prior evidence

I found the source identification and applicability sufficient at the scopes bound below.
I reused the recorded primary-source checks for the measure, height and factorization results and the number-field conventions.
The cubic estimate uses elementary series, Gaussian integration and character orthogonality on the torus.
The counting steps require only finite sums and the indicated project inputs.
The mathematical prefixes of v59, v56 and v35 match R2000, R1996 and R1890 respectively.
The earlier scoped reviews below agree with their selected inputs.
R535 and R515 are self-reviews, and I checked the support count and norm descent directly.
The v62 decision appeared during this review.
Omitting only the four added source notes at lines 494–497 from its 499-line mathematical text reproduces the digest in R2003.
Its qualification at \(P=X\) is outside the nonzero unit setting here.

The retained judge and Comparator records concern the SharpHigherABC solution.
The specification contains the placeholder and the solution invokes the proved Jacobian declaration.
The comparison names only the final theorem and supplies no independent challenge comparison for (J).
I performed no local replay, transitive Lean audit or independent proof audit of the external theorems.
Only the prime application uses this external Jacobian input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Five partitions](../../claims/Yin_C_G0933_v63.md#statement) | Full hypotheses in (1), words, return, frequencies, table, coloring, event and normalization. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0933_v63.md#frequency) | Both inequalities, arbitrary sets, moving centers and colors, absolute constants, onset and conditioning. |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0933_v63.md#primes) | All powers, additional length, individual rational radicals, zero convention, both events and (4). |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v63.md#origin) | Opening claim, provenance and the comparison with v59 (13) on shrinking inputs. |
| [Finding](#finding) | [Atoms](../../claims/Yin_C_G0933_v63.md#proof) | Digit laws, normalization, mixed masks, target domain, inversion and reduction in (5). |
| [Finding](#finding) | [One step](../../claims/Yin_C_G0933_v63.md#tilt) | Matrix, energy, (6), Gaussian moments, uniform remainder, omitted digits and iteration. |
| [Finding](#finding) | [Rows](../../claims/Yin_C_G0933_v63.md#lists) | Boundary equations (7), start count, (8), zero runs and endpoint loss (9). |
| [Finding](#finding) | [Marks](../../claims/Yin_C_G0933_v63.md#groups) | Both list assertions, group count, (10), anchors, missing hits, selection and description cost. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0933_v63.md#recover) | Unknown carries, quadratic over the fixed field, both directions, unmarked digits and list sizes. |
| [Finding](#finding) | [Upper bound](../../claims/Yin_C_G0933_v63.md#upper) | Cauchy–Schwarz in (11), both evaluations, forced masses, monotonicity and the union for (2). |
| [Finding](#finding) | [Realization](../../claims/Yin_C_G0933_v63.md#lower) | Features, representatives, support, color splitting, (12), boundary resets and coarsening. |
| [Finding](#finding) | [Neighborhoods](../../claims/Yin_C_G0933_v63.md#discard) | Strict cost increment, two exclusions, mixing, rounding, vertices, both sides of (3) and conditioning. |
| [Finding](#finding) | [Prime estimates](../../claims/Yin_C_G0933_v63.md#radical-proof) | Uniform cubic-scale projection, both cost minima, shifted centers and upper and lower bounds in (4). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v63.md#limits) | Conditional records, the two length regimes, source boundary and open uniform excess. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active assignment and scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted objective and completion boundary. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial alternatives, leading coefficient and total logarithm. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 use of actual returns and the complete arithmetic input. |
| [Finding](#finding) | [Observation setting](../../claims/Yin_C_G0910_v16.md#statement) | Original reciprocal degree and power assumptions in the record comparison. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Rational rank on all reciprocal directions and the limitation of compressed data. |
| [Finding](#finding) | [Rank selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the observation requirement alone. |
| [Finding](#finding) | [v62 parameters](../../claims/Yin_C_G0933_v62.md#statement) | Monic polynomial, total logarithm and defect parameter only. |
| [Finding](#finding) | [v62 state](../../claims/Yin_C_G0933_v62.md#law) | State coordinates and recursion in (3)–(4) only. |
| [Finding](#finding) | [v62 construction](../../claims/Yin_C_G0933_v62.md#application) | Stable quotient, cyclic vector, convergent matrix sum, normalization, determinant and original-order divisibility. |
| [Finding](#finding) | [v62 energy](../../claims/Yin_C_G0933_v62.md#proof) | Inverse quadratic form and first pointwise identity for arbitrary real digits. |
| [Finding](#finding) | [v62 notes](../../claims/Yin_C_G0933_v62.md#scope) | Location of added citations and zero-root qualification outside this use. |
| [Finding](#finding) | [v62 selection](../../claims/Yin_C_G0933_v62.md#decision-largest-fiber-through-cubic-order) | Later selection compared only for the two directly checked interfaces. |
| [Finding](#finding) | [Earlier matrix](../../claims/Yin_C_G0345_v570.md#matrix) | Rank-one output defect for comparison with the input normalization only. |
| [Finding](#finding) | [v59 (1)](../../claims/Yin_C_G0933_v59.md#statement) | Norm involution, arbitrary translates and targets, integral coefficient range, strict degree condition and polynomial bound. |
| [Finding](#finding) | [v59 (2)](../../claims/Yin_C_G0933_v59.md#partitions) | Two segments, independent words, recurrence, zero class, costs and frequency scale. |
| [Finding](#finding) | [v59 rates](../../claims/Yin_C_G0933_v59.md#rates) | Earlier qualitative limits and empty-set convention for comparison. |
| [Finding](#finding) | [v59 scores](../../claims/Yin_C_G0933_v59.md#radicals) | Window identity, individual rational prime convention, three intervals and sampling law. |
| [Finding](#finding) | [v59 Laurent identity](../../claims/Yin_C_G0933_v59.md#proof) | Dependent rows, Cramer determinants, length, support, injection and the degree test in (8). |
| [Finding](#finding) | [v59 factors](../../claims/Yin_C_G0933_v59.md#allocation) | Rational factorization, multiplicities, scalar, shift and measure count in (1). |
| [Finding](#finding) | [v59 merges](../../claims/Yin_C_G0933_v59.md#cost) | Digit masses and strict coarsening of the original cost. |
| [Finding](#finding) | [v59 starts](../../claims/Yin_C_G0933_v59.md#upper) | Integral carries, two embedding bounds and half-unit cells only. |
| [Finding](#finding) | [v59 features](../../claims/Yin_C_G0933_v59.md#lower) | Single-word conditions, feature splitting, piece boundaries and coarsening. |
| [Finding](#finding) | [v59 (12)](../../claims/Yin_C_G0933_v59.md#projection) | Uniform projection of individual sliding sums including all zero cases. |
| [Finding](#finding) | [v59 (13)](../../claims/Yin_C_G0933_v59.md#records) | Scope of the previous coefficient question and the explicit simultaneous error in (12). |
| [Finding](#finding) | [v59 runs](../../claims/Yin_C_G0933_v59.md#runs) | Degree obstruction, endpoint encoding, forced positions and binomial estimate only. |
| [Finding](#finding) | [v59 prefix](../../claims/Yin_C_G0933_v59.md#prefix) | Earlier upper bound on the rate as context for the coefficient. |
| [Finding](#finding) | [v59 (15)](../../claims/Yin_C_G0933_v59.md#test) | Fixed threshold, fixed lambda, one color, exact uniform saving and its negation. |
| [Finding](#finding) | [v59 inputs](../../claims/Yin_C_G0933_v59.md#scope) | Extent of the prime dependency and separation from the earlier all-length bound. |
| [Finding](#finding) | [v59 selection](../../claims/Yin_C_G0933_v59.md#decision-norm-fibers-and-frequency-costs) | Selected translated fibers, control of returns, prime projection and comparison with the uniform test. |
| [Finding](#finding) | [Binary support](../../claims/Yin_C_G0281_v1.md#statement) | Nonzero algebraic integer and all positive lengths. |
| [Finding](#finding) | [Binary sums](../../claims/Yin_C_G0281_v1.md#argument) | Original degree and exponents beginning at zero. |
| [Finding](#finding) | [C281 (1)](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Half-open norm cells, centered bounds, complex multiplicities and constants. |
| [Finding](#finding) | [C281 selection](../../claims/Yin_C_G0281_v1.md#decision-complete-retained-proof-adoption) | Adopted support estimate only. |
| [Finding](#finding) | [v35 (9)](../../claims/Yin_C_G0933_v35.md#records) | Attainment, strict decreases, all competitors, reciprocity, degree of powers and hypothetical sequences. |
| [Finding](#finding) | [v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Record reduction alone. |
| [Finding](#finding) | [C231 descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Relative norm of a unit, degree drop and exact embedding multiplicity in (17)–(18). |
| [Finding](#finding) | [C231 selection](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Adopted norm descent only. |
| [Finding](#finding) | [Moving binomials](../../claims/Yin_C_G0933_v56.md#statement) | Coefficient heights, all powers, nonvanishing, embeddings, ratios, dagger and normalizations in (1)–(2). |
| [Finding](#finding) | [v56 (3)](../../claims/Yin_C_G0933_v56.md#long) | Ineffective common threshold for coefficient constant three, norm error and exceptional rational orders. |
| [Finding](#finding) | [v56 norms](../../claims/Yin_C_G0933_v56.md#proof) | Extension of weights, field growth, (5), equal and inverse embeddings. |
| [Finding](#finding) | [v56 quotients](../../claims/Yin_C_G0933_v56.md#escape) | Independence, (6), specialization, singletons in (J), root estimate and shortest relation. |
| [Finding](#finding) | [v56 minima](../../claims/Yin_C_G0933_v56.md#gcd) | Two logarithmic determinants, single step, nonunits, integral factors and subsequence argument. |
| [Finding](#finding) | [v56 orders](../../claims/Yin_C_G0933_v56.md#rational) | Normalized transportation, pair minima and excess in (7). |
| [Finding](#finding) | [v56 threshold](../../claims/Yin_C_G0933_v56.md#threshold) | Fixed-degree discards, mismatches, sequential uniformity and finite maximum. |
| [Finding](#finding) | [v56 source scope](../../claims/Yin_C_G0933_v56.md#sources) | Separate uses of the triple and the Jacobian estimate. |
| [Finding](#finding) | [v56 selection](../../claims/Yin_C_G0933_v56.md#decision-rational-prime-orders-on-sliding-blocks) | Selected proof through the first two bounds of (3) and its source boundary. |
| [Finding](#finding) | [Dependence](../../claims/Yin_C_G0933_v4.md#binomials) | Equal absolute exponents and the sole inverse partner. |
| [Finding](#finding) | [v4 selection](../../claims/Yin_C_G0933_v4.md#decision-common-powers-of-conjugates) | Torsion alternatives only. |
| [Finding](#finding) | [Height scale](../../claims/Yin_C_G0933_v45.md#statement) | Nontorsion units, power height and retention of the marked polynomial. |
| [Finding](#finding) | [Ideal weights](../../claims/Yin_C_G0933_v45.md#weights) | Normalized principal log norm, radical and excess. |
| [Finding](#finding) | [Ideal formulas](../../claims/Yin_C_G0933_v45.md#proof) | Generated ideal, archimedean multiplicities and extension by local degrees. |
| [Finding](#finding) | [Field cost](../../claims/Yin_C_G0933_v45.md#field) | Equal-field triple and two-generator determinant in (4)–(6). |
| [Finding](#finding) | [Moving coefficients](../../claims/Yin_C_G0933_v45.md#difference) | Bounds (8)–(9), common ideal, nonzero difference and order of limits. |
| [Finding](#finding) | [v45 selection](../../claims/Yin_C_G0933_v45.md#decision-cost-of-a-progression) | Weights, field costs and moving difference only. |
| [Finding](#finding) | [Inertia](../../claims/Yin_C_G0933_v48.md#ramification) | Distinct reductions and inertia order via finite residue fields, including the recorded Tag 09EE check. |
| [Finding](#finding) | [v48 selection](../../claims/Yin_C_G0933_v48.md#decision-prime-orders-of-three-terms) | Inertia calculation alone. |
| [Finding](#finding) | [Evaluations](../../claims/Yin_C_G0933_v51.md#proof) | Cofinite extension, representatives, fixed-expression heights and differential rules. |
| [Finding](#finding) | [v51 selection](../../claims/Yin_C_G0933_v51.md#decision-differentials-of-complementary-spaces) | Specialization and Jacobian interface only. |
| [Finding](#finding) | [Height product](../../claims/Yin_C_G0933_v54.md#degrees) | AV12 containing degree and exponent for two independent numbers. |
| [Finding](#finding) | [Discriminant](../../claims/Yin_C_G0933_v54.md#field) | Two-generator instance of (15). |
| [Finding](#finding) | [v54 selection](../../claims/Yin_C_G0933_v54.md#decision-fixed-laurent-targets-at-units) | Field estimate and degree convention only. |
| [Finding](#finding) | [R2003](Yin_R_G2003_v1.md#finding) | Independent evidence on the unchanged construction and pointwise identity, with the separate zero-root qualification. |
| [Finding](#finding) | [R2003 energy](Yin_R_G2003_v1.md#conditioning-and-the-two-digit-laws) | Inverse form and terminal state only. |
| [Finding](#finding) | [R2003 residues](Yin_R_G2003_v1.md#polynomial-residues-and-the-three-rates) | Decay, cyclic orbit, determinant, and use of the original order for reciprocal inputs. |
| [Finding](#finding) | [R2000](Yin_R_G2000_v1.md#finding) | Independent coverage of v59 for the translated bound, word interfaces, prime scores and scope of (15). |
| [Finding](#finding) | [R2000 fibers](Yin_R_G2000_v1.md#translates-and-factor-multiplicities) | Rank split, polynomial identity, multiplicities and arbitrary translates. |
| [Finding](#finding) | [R2000 words](Yin_R_G2000_v1.md#independent-segments-and-the-empirical-law) | Returning starts, support and single-word features. |
| [Finding](#finding) | [R2000 projection](Yin_R_G2000_v1.md#the-arithmetic-input-and-its-application) | Error in (12) simultaneously over returns and the actual threshold. |
| [Finding](#finding) | [R2000 comparison](Yin_R_G2000_v1.md#positive-measure-and-strict-records) | Zero runs, previous excess, record restriction and saving quantifiers. |
| [Finding](#finding) | [R2000 sources](Yin_R_G2000_v1.md#source-completeness-and-extent-of-reliance) | Recorded checks of KRW25 and Hun74 and limits on external proof evidence. |
| [Finding](#finding) | [R1996](Yin_R_G1996_v1.md#finding) | Independent v56 coverage through (3) at the moving-coefficient scope. |
| [Finding](#finding) | [R1996 heights](Yin_R_G1996_v1.md#heights-and-the-two-uses-of-the-jacobian-inequality) | AV12, field costs, both applications of (J), fixed expressions and poles. |
| [Finding](#finding) | [R1996 orders](Yin_R_G1996_v1.md#rational-orders-and-the-threshold) | Averaging, positive entries, discarded mass and threshold uniformity. |
| [Finding](#finding) | [R1996 evidence](Yin_R_G1996_v1.md#records-and-evidence-limits) | Exact scope of the Jacobian and comparison evidence. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent support of v35 (9) alone. |
| [Finding](#finding) | [R1890 records](Yin_R_G1890_v1.md#records-and-the-variable-rank) | All-degree competitors, strict decrease and relative norm including equality. |
| [Finding](#finding) | [R535](Yin_R_G0535_v1.md#current-effective-height-one-finding) | Self-review of the binary support count. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the relative norm identity. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of rank on reciprocal directions. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Independent coverage of the elementary dependence alternatives. |
| [Finding](#finding) | [R1978](Yin_R_G1978_v1.md#finding) | Independent check of v45 ideal weights, field costs and moving differences. |
| [Finding](#finding) | [R1988](Yin_R_G1988_v1.md#finding) | Independent check of trivial inertia outside the discriminant. |
| [Finding](#finding) | [R1990](Yin_R_G1990_v1.md#finding) | Independent check of the evaluation laws, height convention and (J). |
| [Finding](#finding) | [R1993](Yin_R_G1993_v1.md#finding) | Independent evidence for the containing degree, height product and discriminant. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Natural total logarithm, root product and Laurent invariance. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Product, leading coefficient, additivity and absolute height. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169 for nonreciprocal primitive monic factors and strict records. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Scope of the recorded theorem check and irrelevant constant endpoint. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2, strict bound for nonzero nontorsion inputs of degree at least two. |
| [Finding](#finding) | [Voutier edition](../literature/Vou96/readme.md#edition) | Author manuscript, Section 1, Corollary 2 on p. 4. |
| [Finding](#finding) | [Reciprocal allocation](../literature/KRW25/readme.md#edition) | ArXiv v3, rational specialization and proportional versus exact autocorrelation. |
| [Finding](#finding) | [KRW25 theorem](../../literature/pdf/KRW25--arxiv-v3.pdf#page=5) | Theorem 1.1 at the allocation scope checked in v59 and R2000. |
| [Finding](#finding) | [KRW25 proof](../../literature/pdf/KRW25--arxiv-v3.pdf#page=13) | Section 3, pp. 13–14, allocation of paired irreducibles via the same evidence. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=188) | III.6, pp. 162–164, primitive factorization over the rationals via v59 and R2000. |
| [Finding](#finding) | [AV12 edition](../literature/AV12/readme.md#published) | Published pagination of the height product. |
| [Finding](#finding) | [AV12 product](../../literature/pdf/AV12--published.pdf#page=5) | Corollary 1.6, p. 359, rank two and containing field via v56 and R1996. |
| [Finding](#finding) | [Degree and inertia](../literature/The26b/Yin_U001.md#the26b-u001) | Tags 09E8, 09EC and 09ED for separable number fields and finite residue fields. |
| [Finding](#finding) | [Orders](../literature/BGH21/Yin_U001.md#normalization) | Absolute prime norms, ramification index and integer orders. |
| [Finding](#finding) | [Principal ideals](../../literature/pdf/Sut21c.pdf#page=4) | Lecture 6, Propositions 6.6–6.7 via v45 and R1978. |
| [Finding](#finding) | [Extended ideals](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and Corollary 6.11 via the same evidence. |
| [Finding](#finding) | [Absolute norms](../../literature/pdf/Sut21c.pdf#page=8) | Remark 6.13 via the same evidence. |
| [Finding](#finding) | [Determinant bound](../../literature/pdf/Mah64--reprint.pdf#page=2) | Lemma 1, p. 257, embedding row estimate through v45 and R1978. |
| [Finding](#finding) | [OpenAI edition](../literature/Ope26u/readme.md#edition) | Family 383 revision, solution, specification and direct input. |
| [Finding](#finding) | [Relative Theorem B](../literature/Ope26u/Yin_U001.md#equal-field) | Triple, constant exceptional polynomial, degree one over the base and zero relative charge. |
| [Finding](#finding) | [Height and radical](../literature/Ope26u/Yin_U001.md#normalization) | Single degree divisor, conjugate multiplicities, generated ideal and unequal orders. |
| [Finding](#finding) | [External evidence](../literature/Ope26u/Yin_U001.md#evidence) | Recorded checks of the solution entry, challenge and verification limits. |
| [Finding](#finding) | [Relative Jacobian](../literature/Ope26u/Yin_U001.md#jacobian) | Full equal-field statement (J), hypotheses and place-selection quantifiers for both uses in v56. |
| [Finding](#finding) | [Jacobian normalization](../literature/Ope26u/Yin_U001.md#jacobian-conventions) | Constant rate, evaluation laws, heights, weights and single penalty. |
| [Finding](#finding) | [Jacobian evidence](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | Direct proof input and absence of separate challenge evidence for (J). |
| [Finding](#finding) | [MIT report](../literature/Sut26/readme.md#edition) | Identification of the retained external records for SharpHigherABC. |
| [Finding](#finding) | [Direct theorem](../../literature/pdf/Ope26u/RelativeJacobian.lean) | Lines 10–12, declaration and immediate proof term only. |
| [Finding](#finding) | [Proposition](../../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean) | Lines 42–65, negligible cost, degree, fields, heights, bases, tuples and selections. |
| [Finding](#finding) | [Evaluation and step](../../literature/pdf/Ope26u/ArithmeticJacobian-HeightCriterion.lean) | Lines 41–55, four eventual identities and one charge per selected tuple. |
| [Finding](#finding) | [Differential](../../literature/pdf/Ope26u/LogDifferential-Basic.lean) | Lines 24–40, logarithmic normalization. |
| [Finding](#finding) | [Absolute height](../../literature/pdf/Ope26u/Arith-AlgHeight-Defs.lean) | Lines 26–47, adjoining one and dividing by the generated degree. |
| [Finding](#finding) | [Weights](../../literature/pdf/Ope26u/Arith-Place-Defs.lean) | Lines 40–58, 77–83, 95–126 and 170–186, prime, index, residue degree, absolute values and weights. |
| [Finding](#finding) | [Field terms](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, cost and relative charge. |
| [Finding](#finding) | [Discriminant term](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, degree divisor. |
| [Finding](#finding) | [Projective tuple](../../literature/pdf/Ope26u/ProjectiveRadical.lean) | Lines 12–22, height and radical. |
| [Finding](#finding) | [Theorem B](../../literature/pdf/Ope26u/HigherAbc-HeightInequality.lean) | Lines 11–30, ratio field, exception, degree and inequality. |
| [Finding](#finding) | [Implication](../../literature/pdf/Ope26u/HigherAbc-JacobianBound.lean) | Lines 18–30, direct interface between the two statements. |
| [Finding](#finding) | [Solution](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 11–25, invocation of the Jacobian theorem. |
| [Finding](#finding) | [Challenge](../../literature/pdf/Ope26u/SharpHigherABC-statement.lean) | Lines 50–64, separate final statement and placeholder. |
| [Finding](#finding) | [Configuration](../../literature/pdf/Sut26/SharpHigherABC.comparator.json) | Sole theorem name, permitted axioms and external kernels. |
| [Finding](#finding) | [Judge](../../literature/pdf/Sut26/SharpHigherABC.judge.log) | Lines 1–16 and 39–41, reported solution acceptances and exit. |
| [Finding](#finding) | [Comparator](../../literature/pdf/Sut26/SharpHigherABC.comparator-v4.34.0.log) | Lines 25–45 and 68–69, challenge warning, exports, reported solution acceptance and exit. |
