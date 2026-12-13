---
author: Yin
---
# Independent whole-proof review of ordinary Taylor ranks from Witt jets

<a id="finding"></a>
## Whole-proof finding

**Pass for the rank alternative, the simultaneous refinement and the integer-probe corollary of [Yin_C_G0928_v18](../../claims/Yin_C_G0928_v18.md#statement).**
I found no gap in (1)–(14) or unresolved premise at the stated scope.
This finding supports a separate decision to adopt the fixed proof.
It makes no Claim or Task decision.

At `2026-12-13T06:57` UTC I reviewed the entire 368-line candidate for Yin as a Codex reviewer outside proof development, with no proposer discussion.
The inspected SHA-256 was `21EBF77F82EA27AE6BA406FF427366201232546E303061E89FC5139C30352CB2`.
I formed my findings from the candidate, the actual v4 and v11 arguments and the relevant original source passages before consulting the [v4 review](Yin_R_G1674_v1.md#finding), the [v11 review](Yin_R_G1671_v1.md#finding) and the [source unit](../literature/Ope26l/Yin_U001.md#ope26l-u001).
The two earlier R findings bind the exact v4 and v11 sections used below.
I rechecked those interfaces directly, including the projection proof and determinant costs.
Neither earlier finding covers the new argument of v18.
This is a mathematical proof review without proof-assistant verification.

### Hypotheses and scope of recovery

Fix \(f,s,T,r,a\ge1\) integral with \(a\le r\), \(C\ge1\), \(0<\rho\le1\) and \(A_0\ge r/a\).
The finite ordered rational data, including each \(r\times a\) matrix \(S_i\) and each \(r\)-rowed \(D_i\) of arbitrary finite width, precede the prime.
Outside finitely many denominator primes, a rational label reduces modulo \(p^s\) since the denominator is a unit.
Its Witt base is the ordinary reduction modulo \(p\).
The matrices reduce modulo \(p\).
For \(P=p^{s-1}\), each successful \(i\) has an unbounded set of primes with an \(a\times r\) matrix \(G_i\) of formal polynomials of weighted degree at most \(CTP\).
The strict index in (1) kills every coefficient of \(G_iD_j\) through weight \(\rho TP\) at \(z_j\) for \(j\le i\), including equality at an integral cutoff.
At \(z_i\) the value \(G_i(z_i)S_i\) has rank \(a\).
Simultaneous recovery requires unbounded common primes and, for each target, differences at every retained label.
The matrices may depend on both prime and target.
A zero-width difference matrix imposes no constraint.

The identity jet mentioned after (1) is an admissible strengthening of the hypothesis.
Only value rank is required and it need not yield an identity jet within the degree bound.
For example take \(f=s=a=1,\ r=T=2,\ C=1,\ \rho=1/2\), labels \(0,1\), and \((D_1,S_1)=(e_1,e_2),\ (D_2,S_2)=(e_2,e_1)\) with the two coordinate columns.
The row \((X^2,(X-1)^2)\) works at both targets with all differences.
At the second target the first entry must be a multiple of \(X^2\) by the first difference condition and the degree bound.
Value one forces \(X^2\), whose linear Taylor coefficient at \(1\) is nonzero for odd \(p\).

### The translation operators and (8)

In [v4's Witt laws](../../claims/Yin_C_G0928_v4.md#witt) the ghost congruence with the preceding ghost under slotwise powering has precision \(p^j\) in slot \(j\).
The earlier integral slots satisfy \(\phi(A_i)\equiv A_i^p\bmod p\), and raising to \(p^{j-1-i}\) gains \(j-1-i\) powers of \(p\) by binomial expansion.
The factor \(p^i\) gives the required precision for division by \(p^j\).
Triangularity over \(\mathbb Q\) gives the group laws as polynomial identities and the recursion gives weighted homogeneous addition with diagonal terms \(X_j+Y_j\).
Comparing the ghosts of \(pX\) and the shift of the slotwise \(p\)-th powers leaves \(p^{j+1}X_j\).
Induction using the same powering estimate gives equality of the slots modulo \(p\).
The unit therefore has order \(p^s\), giving the asserted integer map by cardinality.

Associativity gives [v4 (3)](../../claims/Yin_C_G0928_v4.md#derivatives) by two coefficient extractions.
Homogeneity adds their weights, while the product rule splits a weight among the factors.
These identities apply over \(K\) because a translated denominator has invertible constant term at the generic point.
A derivative of weight \(w\) lowers the degree bound by \(w\) and loses at most \(w\) in index.
For a basis chosen among the defining derivative rows of \(V_r\), (6) gives
\[
  w\le rP/p<P,\qquad w<\rho TP/4 .
\]
This proves the degree assertion and (9) since \(D\) is constant.
When \(s=1\), only order zero occurs and (7) has \(B_G\) equal to the nonzero rows of \(G\).

For \(s\ge2\), \(r\) strict increases from a nonzero \(V_0\) would give dimension greater than \(r\).
At an equality \(V_j=V_{j+1}\) the two rules give stability through weight \(P/p\) even for rational linear combinations of the defining rows.
Normalize a basis chosen among the generators on invertible columns.
Positive derivatives through that weight lie in \(V_j\) and vanish on those columns, hence vanish by injectivity.
This uses the argument of [v4 (8)](../../claims/Yin_C_G0928_v4.md#span) at a different weight.
Equality at one step alone would not justify stabilization at every later step.

For (10) the successive translations of a rational function define one series over \(K\) in \(p\) independent parameters.
Extracting the coefficient of \(x_1^n\cdots x_p^n\) gives the composition \(D_{u,n}^{\,p}\).
The series is cyclically invariant by the group laws.
On the diagonal only finitely many terms contribute to degree \(pn\).
Every nonconstant exponent tuple of that degree has orbit size \(p\) and cancels in characteristic \(p\).
The unique fixed tuple is \((n,\ldots,n)\).
The diagonal translation is by \(p\) times a pure increment, hence by \(x^p\) in slot \(u+1\) alone.
Its coefficient of degree \(pn\) is \(D_{u+1,n}\).
This works for all \(n\ge1\), including multiples of \(p\), without factorials.

Thus for each normalized entry the vanishing for the base orders \(1\) through \(P/p=p^{s-2}\) propagates to those very same orders in every slot.
Once higher slots are absent, the increment in \(y\) acts by ordinary translation.
For a reduced nonzero quotient \(A/B\) over the other variables, \(A'B=AB'\) implies \(A\mid A'\) and \(B\mid B'\), forcing both derivatives to vanish by degree.
The exponents in both polynomials are divisible by \(p\).
Repeating at orders \(p,\ldots,p^{s-2}\) in successive powers of \(y\) yields rational dependence only on \(y^P\), including \(s=2\) by the first step alone.
This argument needs no perfection of the coefficient field.
In a positive slot \(u\) both minors have individual degree at most \(rCTP/p^u<P\), also after reduction, so the variable disappears.
Successively retaining the previous base powers in the coefficient field gives the normalized matrix \(R\) over \(k_0(X_0^P)\).

The base exponent remainders in (7) give unique coefficients of degree at most \(\lfloor CT\rfloor\).
Clearing denominators preserves independence of \(X_0^I X_+^\beta\) over \(k_0(X_0^P)\) by disjoint exponents.
Comparing \(G=G_{I_0}R\) term by term puts every coefficient row in \(V_j\).
Conversely the increment in \(X_0^P\) starts at weight \(P\), so derivatives through \(rP/p\) differentiate only the monomial factors in (7).
This proves both inclusions in (8).
Changing invertible columns normalizes by an inverse over the same field.
The dimension bound \(r\) holds irrespective of how many rows are stacked.

### Valuation, column selection and ordinary jets

Positive weights give finite lowest homogeneous parts for nonzero series, and their products are nonzero.
The resulting additive valuation extends to fractions by subtraction.
For \(A=M_{I_0}\) the row-span hypothesis gives \(B'=B'_{I_0}A^{-1}M\).
A least-valuation pivot divides every entry of its current block in \(\mathcal O\).
Clearing its row and column leaves an integral smaller block, and all changes and inverses are integral with unit determinants.
Consequently \(UAV=\operatorname{diag}(d_j)\) has \(v(d_j)\ge0\) with sum \(\nu\).

In \(B'_{I_0}V\operatorname{diag}(d_j^{-1})UMD\) the terms with \(v(d_j)\le\rho TP/4\) have valuation strictly above \(\rho TP/2\ge hP\).
Each remaining term has rank at most one and uses more than \(\rho TP/4\) of the valuation sum \(\nu\).
There are at most \(q=\min(t,\lfloor4\nu/(\rho TP)\rfloor)\) such terms.
Their sum \(R\) has rank \(q'\le q\).
For \(q'>0\), take a nonzero minor of size \(q'\) of least valuation.
The selected columns span over the fraction field, and restricting to those rows expresses each other column using determinant ratios in \(\mathcal O\).
The columns are fixed before the testing row \(u\) is chosen.
Since \(u\) is integral the discarded error remains above \(hP\).
Thus there exists a set of at most \(q\) testing columns, empty when \(q'=0\), also when \(\nu=0\).

For \(B'=\mathcal H(\Xi_0^P)\) and \(u=w(\Xi_0^P)\), distinct monomials remain distinct and ordinary order is multiplied by \(P\).
Vanishing of the selected ordinary jets through \(h\) therefore forces vanishing of every output jet.
Projection on these columns is injective on the image over \(k_0\), so its dimension is at most \(qJ\), including \(h=0\).
No dimension bound on a quotient of the full valuation ring is used.

### The target and (13)

Translate at \(z_j\) by the Witt automorphism in the increments.
This embeds \(K\) into the series fraction field and keeps \(F=\det A\) nonzero even when \(F(z_j)=0\).
Its valuation is exactly \(\nu_j\) of (11) and its weighted degree is at most \(tCTP\le rCTP\).
The base of the label lies in \(k_0\) and is fixed by the \(P\)-th power.
Thus (8) supplies the required translated row inclusion for \(B_G(z_j+\Xi_0^P)\) and (9) supplies the strict bound for \(MD_j\).
The jet estimate applies to all ordinary polynomial row combinations, since their multipliers at \(z_j+Y\) are permitted series.

In (12), multiplying by a translated coefficient row from (7) cannot change base residues modulo \(P\) or remove a positive-slot increment.
That factor therefore comes out of the extraction as \(B_{b,I,\beta}(Z)\).
Translation by the fixed label does not increase weighted degree, so \(E_i(G)\) has degree at most \(\lfloor CT\rfloor\).
The constant term gives \(G(z_i)\), and a retained term of ordinary degree at most \(h\) comes from weight at most \(hP\le\rho TP\).
This gives zero difference jet at \(i\) itself, independently of \(\nu_i\).

Multipliers through degree \(h\) keep that jet zero and give degree at most \(\lfloor CT\rfloor+h\le n\).
Their translated jets exhaust the truncated polynomial ring.
The rank-\(a\) value provides a square minor of \(E_i(G)S_i\) with unit determinant in this ring, since the positive-degree ideal is nilpotent.
Hence the target map has image dimension \(aJ\) even for a taller \(G\).
In the space of polynomial combinations of the extracted rows with these multipliers, the earlier equations together cost at most \(J\sum_{j\in I,\ j<i}q_j\) in codimension by the coefficient-row inclusion.
Restriction loses at most that much rank, giving (13) with the zero lower bound when necessary.
There is no term for \(q_i\).

### Projection with its actual parameters

I checked [v4 (5)](../../claims/Yin_C_G0928_v4.md#projection) as a statement for arbitrary fixed \(A,\delta>0\) and all nonzero polynomials within its degree bound.
The condition \(\rho T\ge2r\) in v4's separate constant-matrix result is unnecessary here.
For clarity, the following are the estimates that determine the dependence on the ratio.

* In [last-slot removal](../../claims/Yin_C_G0928_v4.md#columns), the ghost formula gives the penultimate derivation \(\partial_x-x^{p-1}\partial_Y\).
  Its \(p\)-fold iterate is \(\partial_Y\) by the pure-increment calculation, also directly by its action on coordinates.
  For \(b=\deg_Y F\le A<p\), a first dependence among its iterates through \(b\) would make the preceding span stable, since the coefficient field omitting \(Y\) is preserved.
  It would contain all \(b+1\) ordinary derivatives in \(Y\) of distinct degrees \(b,\ldots,0\).
  Thus the coefficient determinant is nonzero and independent of \(Y\), since translating its coefficient basis is unit triangular.
* With \(l=\min(b+1,1+\lfloor\delta/4\rfloor)\) and \(b/p\le\delta/2\), the first \(l\) columns each use derivative weight at most \(3\delta P/4\).
  In a determinant term receiving additional weight below \(l\delta P/4\), some such column receives less than \(\delta P/4\).
  This proves the strict ideal inclusion with new scales \((b+1)A,l\delta/4\).
  For \(l=b+1\) the ratio is \(4A/\delta\), including \(b=0\).
  Otherwise \(b+1\le2A\) and \(l\ge\delta/4\), giving at most \(32(A/\delta)^2\).
  Truncation commutes with addition, permitting \(f\) such removals at the same scale \(P\).
* In [shortening](../../claims/Yin_C_G0928_v4.md#shortening), use the updated \(A,\delta\) and \(k=\lceil2f/\delta\rceil\).
  Modulo individual increment \(p\)-th powers, the triangular change to slot differences and its inverse preserve the ideal by Frobenius.
  Subsequent ordinary shifts are an invertible triangular basis change.
  Extraction in \(F^k\) therefore costs at most \(f(P-1)\) in derivative weight.
  Since \(k\delta/2\ge f\), the total after further differentiation of weight below \(k\delta P/2\) is strictly below \(k\delta P\).
  In each product of \(k\) derivatives at least one receives weight below \(\delta P\), which puts the product in \(I_{\delta P}(F)\).
  The \(p\)-th powers of the shorter ideal's generators are such combinations by Frobenius, giving scales \(kA,k\delta/2\) at \(P/p\).
  The ratio at most doubles.
* At length one, \(k=\lceil fp/\delta\rceil\) gives \(f(p-1)<k\delta\) and degree at most \(fA/\delta+A/p\) for a nonzero extracted coefficient.
  Taking \(p>A\) here gives the final ceiling in \(\mathcal B\).
  With the preceding shortenings this gives the power \(p^s\) in v4 (5).
  The bounded integral choices of \(b\) at each removal give only finitely many intermediate scales for fixed initial data.

Thus (14) is admissible even at equality because the ideal uses derivatives strictly below its cutoff.
With \(A=rCT\) and \(\delta=a\rho T/(8m)\), the ratio \(8mrC/(a\rho)\) lies between \(1\) and \(8mA_0C/\rho\).
The monotone updates \(x\mapsto32x^2\) repeated \(f\) times and then \(x\mapsto2x\) at each shortening give exactly the bound (3) after the final ceiling \(\lceil fx+1\rceil\).
The threshold for \(p\) can depend separately on both scales.

### Prefix and simultaneous quantifiers

Each rank in (2) is the joint rank with the target equations minus the rank of the difference equations through \(i\).
Both ranks persist modulo all sufficiently large primes by clearing denominators and retaining nonzero maximal minors, with larger minors identically zero.
This holds for all sublists at once by finiteness.
Only the difference rows persist in computing the next rank.

Fix \(m\ge2\).
At one target, pass to an unbounded subset of its primes with the same exceptional index set.
The polynomial from v4 (5) gives a nonzero kernel vector modulo each such prime for the evaluation matrix of monomials through degree \(B\).
Full column rank over \(\mathbb Q\) would persist almost everywhere.
This yields \(b_i\) over \(\mathbb Q\), with \(1\) available for an empty set.
A previous index off its zero set is outside the fixed exceptional set, so \(q_j<a/(2m)\) by (11) and (14).
At most \(m-1\) such costs sum to less than \(a/2\), giving the required rational rank by (13).
No intersection of prime sets across targets is needed.

After deletion from the latest remaining index backwards, the reversal of \(m\) choices has precisely these avoidance properties for every selected prefix.
If fewer are chosen, each \(b_i\) covers the earlier zeros removed with \(i\) and \(Z_1-z_{i,1}\) covers \(i\).
The product is nonzero of degree at most \((m-1)(B+1)\), including the empty product for an empty list.
Coincident labels cause no difficulty.

For a nonempty simultaneous list, at each sufficiently large common certificate prime every row of the stack obeys every retained difference condition.
Each target block secures rank \(a\), so a single choice of \(M,A,F\) works across the list.
Any \(m\) nonexceptional indices would give the first alternative over \(\mathbb Q\) by the same rank preservation.
If this fails, fixing the exceptional set along unbounded common primes gives one nonzero polynomial of degree at most \(B\) with at most \(m-1\) omitted indices.
Adding one linear factor per omission gives degree at most \(B+m-1\).
The empty list needs only \(1\).
To see why common primes alone do not ensure stacking, take two equal labels, \(r=2,\ a=1,\ D_1\) empty, \(S_1=D_2=e_1,\ S_2=e_2\).
The two coordinate rows work on their respective prefixes at every prime.
An all-label first row would have to kill its own target column at that same label.

### The integer costs and multiplicities

For the ordinary calculation of [v11 (10)](../../claims/Yin_C_G0928_v11.md#determinant) take \(d=a,\ \eta=\rho,\ s=1\).
Its \(l_0,n,J,Q\) then equal \(h,n,J,Q\) here.
This uses \(T\ge4f/\rho\) independently of the actual Witt length.
The argument needs neither v11 (5) nor the decoder lower bound in v11 (9).
The hypotheses (4) still hold on a nonempty ordered sublist since gaps only increase and its initial height is at least \(H_1\).

Keep \(e_i\) new independent difference rows and append \(c_i(I)\) independent target rows modulo their accumulated span only for this step.
Full row rank gives columns on which these rows form a nonsingular square matrix.
On its fixed columns every simultaneous replacement by corresponding rows of one alternative adds combinations of retained difference rows, including those at \(i\).
The determinant is the same nonzero integer at all places.
Bounds use the actual replacement rows, so rational coefficients in those combinations cause no denominator cost.

The Taylor entry factor \(\binom{\gamma}{\alpha}z_i^{\gamma-\alpha}\) for \(\alpha\le\gamma\) is integral and bounded by \(2^n\exp(2nH_i/k)\) at infinity.
With \(rQ\) columns, \(n\le2CT,\ f\le T/4,\ Q\le2^{n+f}\), the logarithmic row costs satisfy
\[
 \tfrac12\log r\le\zeta TH_i/8,\qquad
 \tfrac12\log Q+n\log2\le(25/8)CT\log2\le4CT\le\zeta TH_i/8,\qquad
 2nH_i/k\le4CTH_i/k\le\zeta TH_i/8 .
\]
Their sum is at most \(\zeta TH_i/2\).
Each difference row from \(b\) costs at most \(3TH_b+\log2+\zeta TH_b/2\le5TH_b\).
At infinity choose an alternative minimizing the maximum entry norm there and bound the determinant by the product of row lengths by orthogonalization.
At a prime \(q\) the other rows are integral and each term contains \(c_i(I)\) factors bounded by the minimizing matrix norm there.
The ultrametric inequality adds no factor.
Finite nonempty menus of nonzero matrices ensure attained minima and only finitely many contributing primes.
Summing the logarithms for the same determinant gives zero by prime factorization, so (4) implies
\[
  0\le 5T\sum_{b\in I,\ b\le i}e_bH_b-c_i(I)\zeta TH_i/2 .
\]
This includes zero gains and the empty minor.
Division by \(TH_i\) and \(\sum_{i\in I,\ i\ge b}H_b/H_i\le2\) give
\(\sum c_i(I)\le(20/\zeta)\sum e_i\le20rQ/\zeta\).
Also \(h\ge\rho T/4,\ n+f\le9CT/4\), so every factor \((n+j)/(h+j)\) of \(Q/J\) is at most \(9C/\rho\).
The first alternative would force \(maJ/2\le20rQ/\zeta\), hence \(m\le(40A_0/\zeta)(9C/\rho)^f\), strictly excluded by (5).

For occurrences of one tuple, the target values annihilate every preceding and current difference on that sublist.
Their products with \(S_i\) have rank \(a\), giving additional rank exactly \(a\) on constant rows by the same reduction argument.
The determinant proof on values alone has \(r\) columns, no Taylor factor and length cost at most \(\sqrt r\) times the matrix norm.
Thus the occurrence count times \(a\) is at most \(20r/\zeta\), proving the floor \(L\).
For \(f=1\), the number of distinct roots is at most the degree, giving \(L(m-1)(B+1)\) indices, or \(LB+m-1\) since the simultaneous omissions already count indices.
No row disjointness or menu-size factor enters.
Uniformity in \(r,a,T\) holds with the displayed parameters fixed and (4) in force, without a uniform certificate prime threshold.

### Source completeness and remaining limits

I checked the [registered 11 December 2026 edition](../literature/Ope26l/readme.md) of OpenAI, *The abc conjecture*, [§§2.1–2.3, pp. 9–12](../../literature/pdf/Ope26l.pdf#page=9).
Theorem 2.1 (2.1)–(2.2) fixes probes before the certificate primes and uses a common place for all targets, all-label differences and identity jets.
It also has number-field, full-rank, disjoint-support and varying-\(T\) hypotheses.
It supplies the model only.
The Witt recursion, integer map, multiplication by \(p\) and jet conventions agree at the cited passages.
[§3.3, Lemma 3.4, pp. 15–16](../../literature/pdf/Ope26l.pdf#page=15) matches the determinant and Frobenius method credited in v4.
The ratio bound used here is proved in v4.
I found the identification adequate for these uses.
No external obstruction theorem, tensor estimate or unverified source assertion supplies a missing step.
I did not audit the entire source or its associated code.

For \(f>1\) a hyperplane alone can contain arbitrarily many distinct labels.
The [Witt jet question](../../strategies/Yin_S_G0015.md#target-and-mechanism) still requires actual probe and decoder constructions for a Lehmer application.
This finding establishes neither a multivariate list bound nor a resolution of the [individual](../../tasks/Yin_T_G0001_v1.md#contract) or [common](../../tasks/Yin_T_G0002_v1.md#contract) Lehmer problem.
It covers no later proof version.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0928_v18.md#statement) | Entire theorem and corollary (1)–(5), fixed rational data, all parameter ranges, both alternatives and the simultaneous refinement. |
| [Finding](#finding) | [Targets](../../claims/Yin_C_G0928_v18.md#targets) | Prefix and simultaneous quantifiers, rational reduction, strict index, value rank and optional stronger jet. |
| [Finding](#finding) | [Ordinary ranks](../../claims/Yin_C_G0928_v18.md#ordinary-ranks) | Taylor cutoffs, dimensions, (2), deletion of target rows after each step and degree function (3). |
| [Finding](#finding) | [Integer probes](../../claims/Yin_C_G0928_v18.md#heights) | All assumptions (4), choice (5), uniformity, multiplicity and both one-variable bounds. |
| [Finding](#finding) | [Origin and inputs](../../claims/Yin_C_G0928_v18.md#inputs) | Source identification, model versus premises and exact v4 and v11 uses. |
| [Finding](#finding) | [Saturation](../../claims/Yin_C_G0928_v18.md#saturation) | Full proof of (6)–(10), arbitrary finite row count, length one, stabilization and field of definition. |
| [Finding](#finding) | [Coefficient rows](../../claims/Yin_C_G0928_v18.md#coefficients) | Expansion, normalized bases, both inclusions in (8) and the defining derivative rows in (9). |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_G0928_v18.md#iteration) | Cyclic coefficient identity (10) at every order, rational descent and minor bounds. |
| [Finding](#finding) | [Valuation](../../claims/Yin_C_G0928_v18.md#valuation) | Weighted series, fraction field and valuation ring. |
| [Finding](#finding) | [Loss](../../claims/Yin_C_G0928_v18.md#loss) | Integral pivot operations, strict error, rank count and one testing subset for every row. |
| [Finding](#finding) | [Jet rank](../../claims/Yin_C_G0928_v18.md#jet-rank) | Substitution, injectivity on ordinary jets and the factor \(qJ\). |
| [Finding](#finding) | [Target projection](../../claims/Yin_C_G0928_v18.md#target-projection) | Translated minor (11), nonvanishing over fractions and all coefficient-row combinations. |
| [Finding](#finding) | [Extraction](../../claims/Yin_C_G0928_v18.md#extraction) | (12), degree, polynomial membership, target value and exact difference jet. |
| [Finding](#finding) | [Rank transfer](../../claims/Yin_C_G0928_v18.md#rank-transfer) | Truncated inverse, multiplier degrees and codimension in (13) with no target loss. |
| [Finding](#finding) | [Exceptional indices](../../claims/Yin_C_G0928_v18.md#exceptional) | Rank preservation, (14), projection parameters and rational descent for a fixed exceptional set. |
| [Finding](#finding) | [Prefixes](../../claims/Yin_C_G0928_v18.md#prefix) | Separate prime sets, reversed selection, exceptional product and degree. |
| [Finding](#finding) | [Simultaneous recovery](../../claims/Yin_C_G0928_v18.md#simultaneous) | All-label stacking, common minor, exceptional indices and both degree bounds. |
| [Finding](#finding) | [Height and repetition](../../claims/Yin_C_G0928_v18.md#charge) | Full determinant estimate, constants, sublists, value-only specialization and root counts. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0928_v18.md#limits) | Dependence of prime thresholds, multivariate limitation and relation to Lehmer's problem. |
| [Finding](#finding) | [v4 degree function](../../claims/Yin_C_G0928_v4.md#statement) | Definition and monotonicity of \(\mathcal B\) only. |
| [Finding](#finding) | [v4 Witt laws](../../claims/Yin_C_G0928_v4.md#witt) | Ghost recursion, translation, weights, multiplication by \(p\) and integer map. |
| [Finding](#finding) | [v4 derivatives](../../claims/Yin_C_G0928_v4.md#derivatives) | Product and composition including rational functions, index and degree costs, strict ideals and powers. |
| [Finding](#finding) | [v4 projection](../../claims/Yin_C_G0928_v4.md#projection) | (5), arbitrary positive fixed scales, prime threshold and projected zero set. |
| [Finding](#finding) | [v4 last slots](../../claims/Yin_C_G0928_v4.md#columns) | Determinant, derivative ideal inclusion and ratio factor \(32\). |
| [Finding](#finding) | [v4 shortening](../../claims/Yin_C_G0928_v4.md#shortening) | Frobenius extraction, ratio doubling, terminal ceiling and quantifier order. |
| [Finding](#finding) | [v4 normalization](../../claims/Yin_C_G0928_v4.md#span) | Stabilization and pivot argument used as a method at the new weight only. |
| [Finding](#finding) | [v11 parameters](../../claims/Yin_C_G0928_v11.md#statement) | Hypotheses (1)–(3) for the ordinary determinant calculation. |
| [Finding](#finding) | [v11 degree condition](../../claims/Yin_C_G0928_v11.md#degrees) | Comparison with (5) only. |
| [Finding](#finding) | [v11 ranks](../../claims/Yin_C_G0928_v11.md#ranks) | Ordinary maps, persistent difference rows, rank identity and dimension bound only. |
| [Finding](#finding) | [v11 determinant](../../claims/Yin_C_G0928_v11.md#determinant) | (10), same integer at every place, constants, summation and dimension ratio used in v18. |
