---
author: Yin
---
# Independent review of precision on weighted Fourier rectangles

## Finding

At 2027-01-01T04:28 UTC I found no mathematical gap in the full conditional argument of C931 v2, including both attainability assertions and the application to the two grids.
I reviewed the working file [Yin_C_G0931_v2.md](../../claims/Yin_C_G0931_v2.md#statement) with SHA-256 `856E79579D4B465AA691BA455C9408128A1BC1E5BCE24E751733E1D6F4C4B3BA`.
I worked as a separate agent for Sheng Yin in a fresh context and took no part in developing the proof.
I formed my initial findings from the candidate and the relevant mathematical bodies of its inputs with assessments withheld.
I then checked the applicable input decisions, source records and cited primary passages.
I had no proposer dialogue or author defense and used no earlier review verdict to establish a step.
C928 v29 supplies motivation only.
This finding concerns the intermediate claim and gives no Task verdict.

### Hypothesis and source scope

The quantifier is over a single price on algebraic tensors satisfying all the geometric rules and the one-place height implication for unrestricted arrays.
The field \(F\) containing the primitive root is arbitrary and fixed while the powers grow.
All errors used in the height argument are over that field.
Any larger field is fixed anew with the stated hypothesis there.
In particular the grid size may depend on the fixed local degree weight.

I checked [Ope26o of 24 November 2026, pp. 6–7](../../literature/pdf/Ope26o.pdf#page=6) for the planar rules, the copying cost, ordinary sums and the two collapsed ranks.
Multiplication by \(\log 2\) changes the base-two price to the natural units used here, so an ordinary sum of \(m\) terms costs at most the largest price plus \(w(S)\log m\).
Moving a leg uses one wire and a local contraction.
Sharing each label with the center of the rectangle costs its log dimension times the semiperimeter \((L+\sqrt{1+L^2})/2\), which also proves (3) for unequal dimensions.
I checked the exact construction in [Lemma 2.3, pp. 8–9](../../literature/pdf/Ope26o.pdf#page=8) and the supporting vectors in [Proposition 2.4, pp. 9–10](../../literature/pdf/Ope26o.pdf#page=9).
The proposition concerns a fixed format and a swap in a Zariski closure.
The growing dimensions and local norm perturbations require the separate argument below.

I checked [Ope26af of 30 December 2026, Paper I, pp. 13–15](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=13) directly.
Taking a singleton in Theorem 2.2, equations (2.3)–(2.4), gives precisely the assumed comparison for an extension of an admissible price, with the full Euclidean entry norm at infinity and maximum norm elsewhere.
The local price note serves as a locator for this statement.
My inspection covers the theorem and its conventions and leaves its proof and the construction of the spectral plane outside this review.
The conclusion assumes joint applicability and establishes neither the existence of such a common price nor equality of independently chosen functionals.

### Crossings and powers

Write \(q=N^k\) and \(l=|Y|\) with \(\log l=\log q+o(k)\).
The crossing has two diameters of length two and hence costs \(2\log(ql)\) before perturbation.
For the finite permutation, Fourier changes on the \(x\) legs diagonalize every translation by a member of \(Y\), with no closure requirement on \(Y\).
In the array each complete wire has length \(2s\).
The \(y\) labels pass through unchanged at finite places and each resulting character of their sum factors across the intersections.
At infinity one can undo the final permutation on each wire, and each intersection contributes a function of its two original wire labels.
Copying at the intersections implements both these multipliers and their reciprocals.
Thus the boundary price is \(2s^2\log(ql)\).
In the original bases there are exactly \((ql)^s\) nonzero entries, all roots of unity at every embedding, giving \(h(B)=s\log(ql)/2\).

At a finite place each summand of each entry of the all-error contraction contains \(s^2\) small factors.
At infinity two distinct input pairs differ in at least one coordinate whose independent signs cancel the off-diagonal expectation.
Independent permutations average the diagonal of \(E^*E\) to \(\|E\|_v^2/(ql)\).
In decreasing order of \(i+j\) every new pair of maps is independent of the preceding partial product.
Starting with squared entry norm \((ql)^s\) and conditioning successively gives a choice with relative error at most \(e^{-\gamma ks^2}\).
These signed maps are defined over \(F\) and preserve the preceding boundary calculation.

A deficit from four in the normalized price in (4) along a subsequence gives a linear saving \(\delta_0 k\) against the exact crossing.
The sum inequality gives \(H(E)\le H(B_0)+O(1)\).
Every term of \(Z_*\) contains a saving, so the price bounds for \(Z_*,E_*\) have only \(O_s(1)\) overhead at fixed directions.
If the all-error contraction vanishes, then \(Z_*=B\) already contradicts the saving for large \(k\).
In the \(j\)-fold product the retained words save at least \(j(\delta_0 k/2-O_s(1))\) after summation.
The omitted words have relative norm at most \(4^j e^{-j\gamma ks^2/2}\), using the triangle inequality also at the archimedean place.
Choose \(s\) with \(n_v\gamma s^2/2>s\log N\), then fix one sufficiently large \(k\) from the subsequence.
The resulting fixed \(B\) has a positive discount and weighted precision \(n_v(\gamma ks^2/2-\log 4)>sk\log N\ge h(B)\) for arbitrarily large \(j\).
This contradicts the exact one-place hypothesis and proves (4).

### One inverse and the price of the first phase

For \(Q=U^{\otimes k}\) the character sum gives \(Q\operatorname{diag}(\zeta^{-x\cdot u})Q^{-1}=S_x\).
Relabeling both row legs by negation implements this sign on the first phase.
Following this addition with the exact subtraction and negation gives \((y,x+y)\).
At infinity the scalar factors in the unitary normalizations cancel in pairs, including the final change to a weighted swap, so the error is at most \(q e^{-ka_v}\) over the given field.

At a finite place maximal pivots give integral row and column changes with integral inverses over \(F\).
Writing \(U=S\Delta R\) in such bases, \(U^2=N\) times a permutation gives mean diagonal log modulus \(-\lambda_v\).
In tensor powers the variance of the sample mean is \(O(1/k)\).
For the retained coordinate projection \(J\), the transported \(P_k=S^{\otimes k}J(S^{\otimes k})^{-1}\) has rank \(q(1-o(1))\).
In \(Q^{-1}P_k\) only the retained diagonal entries are inverted, giving (7).
The following \(Q\) is integral and the entire exact second operation is a permutation, leaving relative error at most \(e^{-k(a_v-\lambda_v-\epsilon)}\).

Reduction of \(P_k\) preserves the rank \(l\) by that same integral conjugacy.
For a unit minor with rows \(Y\) and columns \(I\), the injection \(\iota_I(P_k[Y,I])^{-1}\) followed by \(P_k\) has identity restriction to rows \(Y\).
In (6) the first output reads this very coordinate, so projection there kills all other terms and retains exactly the translation by the selected \(y\) on the last output.
Both external maps are integral, and both internal dimensions remain \(q\).

The normalized supporting sets are compact by the moving-leg bound and represent the prices by separation.
For arbitrary shared internal positions the price inequality for the contraction puts the boundary vector extended by zero in the compact convex image of the two supporting sets.
Thus the internal components cancel and separate restrictions preserve the lower bounds for the original phases.
Each exterior component has norm at most one, including on the \(l\)-dimensional legs.
Equation (4) forces all four scalar products to tend to one.
Along a subsequence realizing the first-phase lower limit, compactness gives internal limits \(u,v'\) with \(u+v'=p+r\).

Grouping the column legs of the first phase gives at most \(q\) pure terms indexed by rows, and grouping the row legs of the second gives the column version.
The triangle semiperimeter is the support function of cyclic differences of vectors of norm at most \(1/2\), by maximizing on each directed edge.
The partial sums \(0,p,p-u\) and \(0,-p,v'-p\) must then lie in disks centered at \(p/2\) and \(-p/2\), respectively.
Both \(u,v'\) lie within \(1/2\) of \(p/2\), and their midpoint lies on the boundary, forcing \(u=v'=(p+r)/2\).
Copying the original matched inputs and erasing their old copies uses a bound independent of \(k\) after normalization.
Taking the subsequence limit first at fixed \(R\), then expanding \(|Rp-X|=R-p\cdot X+o(1)\) and likewise for \(r\), leaves the two vertical lengths and the two crossed projections divided by two.
The crossed directions are nonparallel for \(L>0\), yielding (8).
The exact swap and (3) give (9) by additivity and invertible weight scalings.
This excludes a fixed discount above the unweighted thresholds.

### Weights, attainment and the grids

Since \(\log|\det U|_v/N=\log|N|_v/2\), the determinant gives (10) and the unweighted thresholds are zero at infinity and \(-\log|N|_v/2\) elsewhere.
The quadratic mean bound at infinity and maximum bound at finite places give nonnegativity.
A rate above \(A_v+3\epsilon\) permits restriction to row and column words above their respective means minus \(\epsilon\) per letter.
Each set has density tending to one.
Dividing by the two weights loses at most \(2\epsilon\) per letter beyond the means, so the error relative to the full \(\|U_k\|_v\) is at most \(e^{-k(\lambda_v+\epsilon)}\).
For \(m=\lceil\log_2 q\rceil+1\) translates the expected uncovered count is at most \(q2^{-m}<1\) in each coordinate.
Assigning each word once gives a partition, and the change in the exponent of the pairing under translation is a row term, a column term and a constant.
These unit factors, restrictions and zero extensions act separately on the matched legs.
The \(m^2\) blocks cost at most an extra \(2(1+L)\log m\) in price and a factor \(m^2\) in error.
Thus a positive discount and a rate strictly above \(\lambda_v\) survive on the same unbounded powers.

For \(d=[F:\mathbb Q]\) the finite contribution of a scalar is \(-f_{\mathfrak p}\operatorname{ord}_{\mathfrak p}(\cdot)\log p/d\), since the local degree \(ef_{\mathfrak p}\) cancels the divisor \(e\) in the valuation.
Summing these contributions cancels the normalized sum over embeddings by the norm formula, counting a complex pair twice.
The weights above infinity sum to one, and outside finitely many primes all the weights and \(N\) are units.
Summing therefore gives (2) even when the individual estimates use separate subsequences.

For \(\lambda_v=0\) the finite exponential moment estimate bounds the fraction of heavy rows or columns by \(e^{-\eta k}\) for some \(\eta>0\).
The omitted part has log norm at most \(k(B_v+C_v+2\epsilon+\chi_v\log N)\).
Counting the intersection once gives two rectangles each saving at least \(k\eta(L+\sqrt{1+L^2})/2\) when present, before the constant cost of addition.
This works for each fixed positive \(L\).
For \(\lambda_v>0\) the diagonal log mean of \(M\) is \(b_v\), and the same tail estimate gives rank at most \(q e^{-\eta k}\) with error at most \(e^{k(b_v+\epsilon)}\) after reversing the integral changes.
The error bound with positive rate ensures a nonzero approximant.
Its height-zero placement costs log rank by two-site equivalence to a wire.
Moving the four legs costs at most \(2Lk\log N\), so \(2L\log N<\eta/2\) suffices for the stated discount.
A finite list admits a common such height when needed, a common tail of powers and the minimum positive discount.
Approaching each positive bound on the finite support gives the claimed supremum, with the empty list giving zero.

For either sign the evaluation matrix has entries \(Q_0(\rho\zeta^x)(\rho\zeta^x)^y\).
The degree restriction eliminates aliasing in the sum of squared grid values, giving entry norm \(N\|Q_0\|_2\) at each embedding.
Integrality gives the finite upper bound in (12).
Rescaling by a fixed scalar uses its \(k\)-th power on every approximant and the product formula on the height.
For \(Q_0=1\) and dyadic \(N\) only places over two contribute, with total supremum \((\log N)/2\).
The result covers matched diagonal operators in split coordinates and leaves the individual endpoints undecided.
General unmatched approximants, changes mixing the sites, and the original Mahler measure problem remain outside this conclusion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0931_v2.md#origin) | I distinguished the exact swap construction from the motivational comparison with C928 v29. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0931_v2.md#statement) | I checked the powers, fields, norms, place-dependent matrices, individual rates and weighted supremum. |
| [Finding](#finding) | [Price hypotheses](../../claims/Yin_C_G0931_v2.md#axioms) | I checked the joint requirements on the price, the one-place quantifiers, wire movement and (3). |
| [Finding](#finding) | [Crossing array](../../claims/Yin_C_G0931_v2.md#grid) | I checked both perturbation estimates, the exact boundary price and height, and the fixed-tensor amplification in (4)–(5). |
| [Finding](#finding) | [Inverse transform](../../claims/Yin_C_G0931_v2.md#inverse) | I checked the conjugations, truncation, integral minor and subset restriction in (6)–(7). |
| [Finding](#finding) | [Phase price](../../claims/Yin_C_G0931_v2.md#forces) | I checked the lifting, limiting disks, copying cost and the deductions of (8)–(9). |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0931_v2.md#weights) | I checked (10)–(11), the disjoint translated cover and the product formula in (2). |
| [Finding](#finding) | [Attainability](../../claims/Yin_C_G0931_v2.md#sharp) | I checked both tail constructions and the common choices of powers, height and discount. |
| [Finding](#finding) | [Evaluation grids](../../claims/Yin_C_G0931_v2.md#grids) | I checked (12), both signs, scalar changes and the dyadic specialization. |
| [Finding](#finding) | [Place conventions](../../claims/Yin_C_G0904_v313.md#places) | I used only the scalar product formula and the local degree and embedding normalization. |
| [Finding](#finding) | [Field weights](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local degree count and the norm identity (16) underlying the normalization. |
| [Finding](#finding) | [Scalar invariance](../../claims/Yin_C_G0904_v279.md#statement) | I checked the normalization in (1) for the scalar and extension conventions cited by C904 v313. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked the conversion between integer ideal orders and valuations with value one on the rational prime. |
| [Finding](#finding) | [Earlier grids](../../claims/Yin_C_G0931_v1.md#statement) | I compared the prior dyadic range, normalization and matched labels. |
| [Finding](#finding) | [Evaluation identity](../../claims/Yin_C_G0931_v1.md#argument) | I compared the unscaled evaluation matrix with (1) and the norm scaling in (2). |
| [Finding](#finding) | [Triangle construction](../../claims/Yin_C_G0931_v1.md#prices) | I checked the collapsed rank and center construction used for comparison. |
| [Finding](#finding) | [Controls](../../claims/Yin_C_G0931_v1.md#controls) | I identified the padded and unpadded examples in (5) as context only. |
| [Finding](#finding) | [Ope26o source audit](../literature/Ope26o/Yin_U001.md#ope26o-u001) | I checked the rectangle convention and the scope of the exact character-table argument. |
| [Finding](#finding) | [Planar rules](../../literature/pdf/Ope26o.pdf#page=6) | I checked Theorem 2.1 and (2.1)–(2.4) on pages 6–7 with the change of logarithm. |
| [Finding](#finding) | [Exact swap](../../literature/pdf/Ope26o.pdf#page=8) | I checked the register operations of Lemma 2.3 on pages 8–9 in characteristic zero. |
| [Finding](#finding) | [Supporting vectors](../../literature/pdf/Ope26o.pdf#page=9) | I checked Proposition 2.4 on pages 9–10 for the fixed-format argument adapted here. |
| [Finding](#finding) | [Paper I price note](../literature/Ope26af/readme.md#price) | I checked the locator and the stated hypotheses against the original paper. |
| [Finding](#finding) | [Arithmetic implication](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=14) | I checked the norms and singleton specialization of Theorem 2.2 on pages 14–15. |
