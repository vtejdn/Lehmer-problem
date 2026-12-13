---
author: Yin
---
# Independent review of the fixed-dimensional bound for rectangular Witt decoders in C928 v19

<a id="finding"></a>
## Whole-proof finding

**The argument proves the stated uniform bound.**
I found no unresolved mathematical premise in [Yin_C_G0928_v19](../../claims/Yin_C_G0928_v19.md#statement), including the rank alternative on a component and the height estimate for the ordinary Taylor maps.
This finding supports adoption of the fixed statement and proof at their stated scope.
It makes no Claim or Task decision.

At `2026-12-13T07:01` UTC I completed this review for Sheng Yin as an independent Codex reviewer outside proof development, with no proposer discussion.
I inspected all 481 lines of v19, SHA256 `3AF30DCD45E55005E5E04509CF31996A3FC17909CE39CCE038066A1DF7A71D99`.
I first examined the candidate, the actual mathematical inputs and the Ope26l passages and formed findings before consulting the earlier project reviews.
I then compared [R1674](Yin_R_G1674_v1.md#finding), [R1671](Yin_R_G1671_v1.md#finding) and [R1679](Yin_R_G1679_v1.md#finding) with the v4, v11 and v12 arguments respectively.
The first 357, 269 and 508 lines of those files reproduce the respective reviewed hashes.
I checked the required v18 arguments directly on lines 1–368, SHA256 `21EBF77F82EA27AE6BA406FF427366201232546E303061E89FC5139C30352CB2`, without assuming a verdict on that draft.
After these checks I also compared [R1681](Yin_R_G1681_v1.md#finding) with that same v18 text.
It covers the rational-base coefficient rows and valuation lemma.
The present finding checks the finite-extension argument, the changed Taylor maps and the entire descent separately.
This is a mathematical review without proof-assistant verification.

### Statement and scope of the inputs

Fix \(f,s\ge1\) integral, \(C,A_0\ge1\) and \(0<\rho,\zeta\le1\) before \(k_*,N_*\).
For \(k\ge k_*\), the count concerns successful **indices** in any one finite ordered list with (1)–(2), positive integral \(T,a,r\) and \(a\le r\le A_0a\).
It allows repetitions, rational coordinates of height measured on reduced numerators and denominators, and variable finite menus of nonzero integral probes.
All these data precede the primes.
Each successful target has its own unbounded set of primes.
The formal \(a\times r\) decoder over \(\mathbb F_p\) may vary with both target and prime, subject to the entrywise weighted degree bound \(CTP\), where \(P=p^{s-1}\).
The required output condition is rank \(a\) for \(G_i(z_i)S_i\), and the difference equations at \(i\) force the same value for every alternative there.
That decoder must annihilate all prefix differences through weight \(\rho TP\) at their respective labels, including the target.
The strict index in (3) implements this even at an integral cutoff.
A common unbounded set of primes with all-label constraints and identity jets suffices by restriction.

The v18 rank alternative applies to rational data, but its height corollary assumes integral labels and additional lower bounds on \(k,H_1,T\).
The introductory comparison in v19 applies to successful labels under that corollary's hypotheses.
The proof in v19 obtains the needed exclusion anew in (11)–(13).
The v11 determinant calculation needs neither the degree count for its decoders nor a bound on the number of alternatives once the required row bounds are proved.
The proof uses the cover constructions in v12 independently of its scalar separation, condition \(\rho T_i\ge2\), constancy criterion and generic spanning endpoint (10).
In particular no estimate on early growth of a constant row space is assumed.
The projection input is the pointwise part of v4 (5), which has no assumption \(\rho T\ge2r\) from the separate bounded-row theorem.

### Rational and finite-field branches

Monic division from the last dependent variable backwards preserves the total degree bound since \(\deg F_j=d_j=\deg_{Y_j}F_j\).
Successive free extensions give the \(D\) basis monomials, hence dimension \(Q=D\binom{n+\ell}{\ell}\) with free degree at most \(n\).
The ordinary jets in \(\ell\) increments have dimension \(J=\binom{h+\ell}{\ell}\) per output coordinate for \(h=\lfloor\rho T/2\rfloor\).
For multiplication by a polynomial of degree \(b_0\) the entry from \(I\) to \(I'\) costs at most \(b_0+|I|-|I'|\) in free degree.
The shifts cancel in determinant terms, giving \(\deg\Delta\le DL\le2DL\).
Interpolation proves nonvanishing on a full simple fibre.
Conversely monicity extends every partial solution, so an invertible multiplication matrix for \(\det\mathcal J\) rules out any repeated root at any stage.
The empty system gives \(D=1,L=0,\Delta=1\).

A rational linear form separating each of the finitely many fibres exists by avoiding finitely many proper linear conditions.
Its powers give a basis there and generically, and its monic characteristic polynomial \(\Phi\) has total degree \(D\) by the same shift cancellation.
All monic factors over the rational function field are polynomial by primitivity and have total degree equal to their degree in the characteristic variable by additivity.
The distinct roots on each fibre assign each rational label to exactly one factor \(\phi\), giving at most \(D\) classes.

For \(e=\deg_X\phi\), a simple rational root lifts at \(U=u_i+Z\) by division by the same nonzero rational \(\phi_X\) at each new degree.
Only finitely many primes enter the denominators.
The substituted monomials of total degree below \(e\) are independent over \(\mathbb Q\) by minimality over \(\mathbb Q(U)\) and injectivity of free translation.
A finite coefficient minor witnesses this and survives all sufficiently large reductions.
A proper monic factorization after reduction would give a polynomial of total degree below \(e\) vanishing on that root in a series domain, contradicting the minor.
Separability follows from the simple fibre and adjoining the independent higher slots preserves irreducibility.
This argument needs a rational label on the factor and does not require irreducibility on every specialized fibre.

The nonzero fibre and basis determinants persist at all the indicated labels outside finitely many primes.
Witt translation of the free slots by a constant is a polynomial automorphism, and the formal branch satisfies \(\phi\) since all other factors are units at its constant term.
It thus embeds \(E\) into the fraction field of the increment series at every retained label **of this class**.
Regular representatives expand there without poles.
This is the scope of the earlier labels in (9)–(10) and of the branch index comparison.
The ordinary Taylor recursion uses the invertible rational \(\mathcal J(u_i,y_i)\), so the truncations reduce correctly.
For each sublist the additional rank is the rank of the stacked differences and output minus that of the differences alone.
Nonzero maximal minors and vanishing larger minors preserve these two ranks simultaneously for all the finitely many sublists at sufficiently large primes.

### Lift, derivatives and field of definition

In v4 the congruence of consecutive ghosts under substitution of \(p\)-th powers, together with the gain of a power of \(p\) on raising congruent inputs to \(p\)-th powers, gives integral laws.
The triangular recursion gives homogeneous addition and separately homogeneous multiplication in level \(j\) of weight \(p^j\).
Comparing ghosts modulo \(p^{j+1}\) gives multiplication by \(p\) as shift of the slotwise \(p\)-th powers.
The unit has order \(p^s\), so cardinality gives the integer isomorphism.
Rational labels, changes of coordinates and coefficients of ring equations thus use reduction modulo \(p^s\) away from their denominators, while constant probe entries reduce modulo \(p\).

In the expression bound of v12 the adjugate of multiplication by \(\det\mathcal J\), the basis monomials, the adjugate of \(\mathcal J\) and the inverse symbol cost at most \(2L(D-1),L,L,1\) respectively.
This gives \(c=2DL+1\) for the inverse Jacobian.
With lower slots fixed, a change in slot \(j>0\) is multiplied by the other factor's base raised to \(p^j\), and two such changes have zero product in that slot.
Thus the new dependent coordinates have matrix \(\mathcal J^{(p^j)}\).
The previous terms cost at most \(d C_{j-1}p^j\) and inversion costs \(cp^j\), giving precisely (4).
Uniqueness recovers the ring images at rational solutions.
The inverse linear coordinate change has ring degree one, so the restricted decoder has expression bound \(gTP\) and the required target value.

The order estimate uses **Witt differences**.
In the difference of the equations each summand contains an increment.
With the new dependent differences set to zero, homogeneity and the lower-level bounds give increment weight at least \(p^j\) in level \(j\).
Restoring them uses the twisted Jacobian at the translated base, with invertible constant term.
Its inverse cannot lower the minimum weight.
The same estimate holds under the inverse linear change and proves preservation of the original index inequality.

Translation fixes the field idempotents since idempotent series over a field equal their constant terms.
Uniqueness in two sets of variables gives composition by Witt addition, hence the convolution rule and additive weights in v12 (5).
For ordinary base degree \(v\ge1\) the implicit change costs at most \((d+c)(2v-1)\) in its coefficients.
After the linear unknown is removed, a lone free increment costs zero and a product of at least two increments costs at most \((d+c)(2v-2)\) before expansion and inversion.
The reciprocal series for \(\Delta\) costs at most \(1+cv\) in degree \(v\).
Distributing weight over the factors gives the increase \(2(d+c)w\) for a derivative of weight \(w\).
The prime threshold in (6) gives \(rP/p<P\) and \(rP/p<\rho TP/4\).
Thus \(gTP+2(d+c)rP/p\le(g+d+c)TP=g_1TP\), and composition bounds the loss of index by \(rP/p\), leaving the differentiated differences strictly above \(3\rho TP/4\).

The target rank implies \(\dim_E V_0\ge a\) by the branch embedding.
There must be an equality \(V_j=V_{j+1}\) with \(j<r\).
Composition on generators and the product rule on arbitrary field coefficients give stability through weight \(P/p\).
Every positive derivative in this range of a normalized row is in the space and vanishes on the pivot columns, hence is zero.
For \(s\ge2\), identifying the parameters of \(p\) successive pure translations cancels cyclic orbits of size \(p\) in characteristic \(p\).
At order \(pn\) only the constant exponent tuple \((n,\ldots,n)\) survives.
The shift formula for \(p\) gives \(D_{u,n}^p=D_{u+1,n}\), so all pure **ordinary orders** \(1,\ldots,P/p\) vanish in every free slot.

Descending through the positive levels, a pure change fixes \(U,Y\) and acts by ordinary translation once higher slots have been eliminated.
For a reduced nonzero quotient the first derivative identity forces both polynomial derivatives to vanish by coprimality and degree.
Repeating at successive powers of \(p\) through \(p^{s-2}\) forces divisibility by \(P\) of every exponent, with the first derivative sufficient when \(s=2\).
The pivot minor quotients have individual degrees at most \(rg_1TP/p^u<P\) in slot \(u>0\) since \(\Delta\) uses only the base.
This eliminates those variables even over an imperfect coefficient field.

Now \(E_0/E_0^P(U)\) is both separable and purely inseparable and therefore trivial.
The \(P\)-th power map identifies the degrees over \(k_0(U)\) and \(k_0(U^P)\) of the respective fields \(E_0,E_0^P\).
The rational function field has degree \(P^\ell\) over its power field by separation of exponents, so \([E_0:E_0^P]=P^\ell\).
The span of \(U^I\), \(0\le I_v<P\), over \(E_0^P\) is closed under multiplication since the \(U_v^P\) are in that field.
As a finite-dimensional domain it is a field, hence all of \(E_0\), and the dimension count proves independence.
Powered coefficients contribute no positive weight below \(P\).
At order \(p^{j'}\), \(0\le j'\le s-2\), the binomial digit formula in a base variable selects exactly the indices with nonzero corresponding digit, with distinct resulting basis monomials.
Vanishing removes all \(I\ne0\).
For \(s=1\) the cutoff \(r/p<1\) admits only order zero and \(E_0^P=E_0\).

### Two basis changes and the actual coefficient rows

In the full free quotient, clearing by \(\Delta^{M_0}\) with \(M_0=\lfloor gTP\rfloor\) costs at most \(cM_0\) in total weight including the original numerator.
The new columns \(Y^{PI}\) reduce to coefficients of free degree at most \(LP\).
On each simple fibre their evaluation matrix is the entrywise \(P\)-th power of the invertible original evaluation matrix.
Its determinant is still nonzero over the algebraic closure, even when individual points move under Frobenius.
Consequently \(q=\det R\) is a unit at every retained label.
Multiplication by \(q\) permits the adjugate change of coordinates at cost at most \((D-1)LP\).

Separating free base exponents modulo \(P\) gives (7) over the prime field.
After division by \(P\) the free degree is at most \(cgT+(D-1)L\) and restoring the dependent powers costs at most \(L\).
Thus \(cgT+DL\le K_1T\) since \(T\ge1\).
This controls polynomial representatives before projection to the chosen field.

On that field write the normalized basis as \(N\) with pivot columns \(I_0\).
The identity \(\widetilde G=\widetilde G_{I_0}N\) follows from \(G\in V_j\) row by row.
The monomials \(U^I U_+^\beta\) are independent over \(E_0^P\) by the basis just proved and algebraic independence of the positive slots over \(E_0\).
Comparing coefficients places every row of \(B^{(P)}\) in \(V_j\).
Conversely derivatives through \(rP/p<P\) of (7) divided by \(q\Delta^{M_0}\) can act only on the scalar multipliers, proving (9) in both directions.
No independence of the rows of \(B\), constancy over \(k_0\), or equality of row spaces on different components follows or is needed.
The coefficient comparison in v18 over a purely rational base alone would not justify this step.

### Earlier losses and exact target recovery

The chosen derivative minor is nonzero over \(E\) and remains nonzero in each relevant fraction field, even when it has zero constant term.
Least weighted order is additive on products by multiplication of nonzero initial forms and extends by subtraction to that fraction field.
All actual rows being tested have regular expansions.
For \(B'=B^{(P)}\) the expansion is precisely \(B(u_j+\Xi_0^P,Y_j(\Xi_0^P))\), since the ordinary branch coefficients are in \(k_0\) and the higher slots do not affect the base.

For the pivot submatrix \(A\) of \(M\), row inclusion gives
\[
  B'D_j=B'_{\rm piv} A^{-1}MD_j .
\]
Successive least-valuation pivots diagonalize \(A\) by invertible operations over the valuation ring.
The diagonal valuations are nonnegative and sum to \(\nu_j\).
Terms from valuations at most \(\rho TP/4\) have order strictly above \(\rho TP/2\ge hP\) by (6).
Each remaining diagonal term has rank at most one and spends more than \(\rho TP/4\) of the valuation sum.
The remaining matrix has rank at most \(q_j=\min(t,\lfloor4\nu_j/(\rho TP)\rfloor)\).
Choose a nonzero minor of least valuation among those of size equal to the actual rank.
Determinant ratios on its rows express every column in the selected columns with coefficients in the valuation ring.
Rank zero needs no columns.
The discarded error stays above \(hP\) under arbitrary integral row combinations.
For ordinary series multipliers substituted at \(\Xi_0^P\), orders multiply by \(P\).
Projection to those columns is therefore injective on the ordinary jet image, which has dimension at most \(q_jJ\).
This argument uses fraction-field elimination before truncation.

At the target \(q\Delta^{M_0}\) is a unit, so neither the value rank nor the difference vanishing is lost.
In the extraction with zero positive-slot exponents and base exponents \(P\gamma\), every powered coefficient row passes through as its ordinary branch expansion.
All other contributions, including carries from translation, enter \(L_i\).
Since \(hP\le\rho TP\), the extracted \(W_iD_i\) is zero through \(h\) and \(W_iS_i\) is invertible in the truncated ring by its constant term.
For a desired output \(b\) take the degree-\(h\) truncation of \(b(W_iS_i)^{-1}L_i\) after multiplication.
Replacing \(Z\) by \(U-u_i\) and multiplying by \(B\) costs at most \(h+\lfloor K_1T\rfloor=n\) in free degree after monic reduction.
This gives a linear right inverse for the output with zero target differences.
Imposing all earlier selected differences loses at most \(J\sum_{j<i}q_j\) dimensions on its \(aJ\)-dimensional image, proving (10) with no loss from \(\nu_i\).
The argument includes \(h=0\) and empty difference matrices.

### Norm, projection and primes

The minor has expression bound \(t g_1TP\le rg_1TP\).
For \(m_0=\lfloor rg_1TP\rfloor\) its cleared representative has weight at most \(H=cm_0\).
In the full multiplication characteristic polynomial, giving the characteristic variable weight \(H\) yields degree \(DH\) by cancellation of the basis shifts and the monic term.
The monic field factors have polynomial coefficients by primitivity.
Their weighted degrees add and their leading terms already exhaust \(DH\), giving the bound \(eH\le Dcrg_1TP\) for the selected norm.
It is nonzero because the minor is nonzero **on that field**.
A determinant over the full algebra could vanish.
On the translated fibre the distinct roots lift and the interpolation determinant is a unit.
The component norm is a product of regular expansions including the chosen branch, with the clearing power a unit, so its index is at least \(\nu_j\).

I checked the ratio dependence in v4 (5).
At length at least two, with degree scale \(A\) and index scale \(\delta\) in units of \(P\), remove a last slot \(Y\) of degree \(b\le A<p\).
The penultimate derivation \(\partial_x-x^{p-1}\partial_Y\) has \(p\)-th iterate \(\partial_Y\) by evaluation on generators and \(-(p-1)!=1\) in \(k_0\).
A first dependence through iterate \(b\) would give a stable span of dimension at most \(b\) containing \(b+1\) ordinary \(Y\)-derivatives of distinct degrees.
The coefficient determinant is therefore nonzero and translation in \(Y\) is a unit triangular column change.
Its degree scale is at most \((b+1)A\).
With \(b/p\le\delta/2\), the first \(n_0=\min(b+1,1+\lfloor\delta/4\rfloor)\) columns use derivative weight \((j+i/p)P\le3\delta P/4\) in row \(i\), column \(j\), counting from zero.
Each determinant term therefore has index at least \(n_0\delta P/4\).
The ratio is bounded by \(4A/\delta\) when \(n_0=b+1\), including \(b=0\).
Otherwise \(b+1\le2A\) and \(n_0\ge\delta/4\) give \(32(A/\delta)^2\).

Truncation preserves addition in the remaining slots while the other vectors keep their own lengths.
After \(\ell\) removals at the same scale, use the updated \(A,\delta\) and power \(k'=\lceil2\ell/\delta\rceil\).
The triangular slot differences and their inverse preserve the ideal of individual increment \(p\)-th powers, and ordinary shifts give an invertible basis change.
Thus the separated coefficient powers cost at most \(\ell(P-1)\) of the index \(k'\delta P\).
Taking a nonzero Frobenius root divides both weight and index by \(p\).
Since \(k'\delta\ge2\ell\), its degree is at most \(k'A P/p\) and its index at least \((k'\delta/2)P/p\).
This gives the doubling after the \(\ell\) updates \(x\mapsto32x^2\) in each of \(s-1\) rounds.
At length one \(k'=\lceil\ell p/\delta\rceil\) gives \(k'\delta>\ell(p-1)\) and degree at most \(\ell A/\delta+A/p\), giving the final ceiling for \(p>A\).
Only finitely many intermediate last-slot degrees can occur for the fixed initial scales.

Here \(A=Dcrg_1T\) and \(\delta=a\rho T/(8m)\), so the ratio is at most \(8mA_0Dcg_1/\rho\).
For a fixed target the exceptional indices with \(\nu_j\ge\delta P\) are constant on an unbounded subset of its primes by finiteness of the list.
The projected polynomial may vary with the prime.
A full-column-rank rational evaluation matrix would have a nonzero minor surviving almost all reductions, so there is a rational polynomial of the same degree bound covering those indices.
For the empty set use \(1\).
Off its zero set \(q_j<a/(2m)\), giving at least \(aJ/2\) by (10) on every chosen prefix of size at most \(m\).
Choosing latest remaining targets and removing their earlier zero sets ensures this on reversing the selection.
If fewer than \(m\) survive selection, multiplying their polynomials with one linear factor per chosen point gives exactly the bound (5).
No intersection of prime sets, positive density or arithmetic progression of primes is required.

### Common denominators and the rank sum

For rationals, multiplication adds at most the two heights, addition costs at most their sum plus \(\log 2\), and nonzero inversion preserves height.
With degrees and dimension fixed, the shifted equations after solving the linear dependent terms thus have boundedly many coefficients of height \(O(w_i)\), including the inverse Jacobian cost.
A term of positive degree \(v\) in the implicit series has \(v\) free leaves.
A unary vertex terminates at a free leaf and there are at most \(v-1\) branching vertices by counting edges.
Thus at most \(2v\) coefficient factors occur.
The ordered, decorated trees have at most \(3v\) vertices and their preorder words over a bounded alphabet specify the arities, giving at most exponentially many terms including multiplicities.

For a basis monomial there are at most \(n+L\) factors and \(2^{n+L}\) constant or variable choices.
The remaining forests have at most \(3h\) vertices in total.
Take \(d_z\) and \(d_0\) to be the products of the coordinate denominators and of the solved equation coefficient denominators respectively.
Then \(d_z^{n+L}d_0^{2h}\) clears all coefficients through \(h\) simultaneously and their cleared log sizes are at most
\[
  (n+L)(\log 2+\log d_z+\lambda(u_i,y_i))+O(hw_i).
\]
Both denominator logs are \(O(w_i)\).
This verifies (11), including constant terms and the empty cover, without a separate denominator for each monomial or alternative.

Each coefficient row has \(rQ\) entries, each the product of one cleared Taylor coefficient and one probe entry.
The extra log cost over the log maximum entry norm of the probe at infinity is therefore at most
\[
  \tfrac12\log r+\tfrac12\log Q+O((n+h+1)w_i).
\]
The first term is at most \(\zeta TH_i/8\) by (1).
The other terms together are \(o(TH_i)\) uniformly by (12), since \(\log Q=O(T)\) and \(n+h+1=O(T)\) for every \(T\ge1\) with the degrees fixed.
Eventually the full cost is at most \(\zeta TH_i/2\).
A nonzero difference row costs at most \((3+\zeta/2)TH_i+\log 2\le5TH_i\).
At finite places the cleared scalar factors are integral, hence entries are bounded by the probe norm and differences by one.

Only independent new difference rows persist, with \(\sum e_i\le rQ\).
In a nonzero minor after appending the \(c_i(I)\) output rows, changing all these rows to one alternative adds combinations of the retained difference rows on the very same columns.
Common clearing at that label makes the determinant identical, and the actual replacement rows are integral regardless of denominators in the linear combinations.
The finite menus have attained minima, and their nonzero integral matrices have norm one outside finitely many finite places.
Use the minimizing alternative at each place, the product of Euclidean lengths at infinity by orthogonalization, and the maximum determinant-term bound at finite places.
Prime factorization gives zero for the sum of log moduli of this same integer, also for the empty determinant \(1\).
Thus
\[
 c_i(I)\le\frac{10}{\zeta}\sum_{j\le i,\ j\in I}e_j H_j/H_i,
 \qquad
 \sum_{i\in I}c_i(I)\le\frac{20}{\zeta}rQ
\]
by geometric spacing.
Since \(n+\ell\le(K_1+1+\ell)T\) and \(h+1>\rho T/2\), we have
\[
  \frac QJ=D\prod_{v=1}^\ell\frac{n+v}{h+v}
  \le D\left(\frac{2(K_1+1+\ell)}{\rho}\right)^\ell=R_0.
\]
A sublist of size \(m\) with all ranks at least \(aJ/2\) would force \(m\le40A_0R_0/\zeta\), excluded by the floor plus one in (13).
The argument is uniform for bounded or unbounded \(T\) and for growing matrix sizes subject to (1).
It needs no joint choice of decoders along a progression of \(T\)'s.

### Descent with small coefficients and simple full fibres

Negating existence of the two uniform bounds permits choosing \(k\ge n'\) and more than \(n'\) successes for every \(n'\), and conversely such a sequence contradicts any proposed pair.
Passing to successes preserves the required prefix equations.
Deleting the first \(\lfloor N/2\rfloor\) leaves (14) by doubling from \(H_1\ge1\).
For a sublist of identical rational tuples each target value annihilates its entire selected prefix of differences and gives output rank \(a\).
Reduction of the constant maps therefore forces additional rank \(a\) over \(\mathbb Q\).
With \(Q=1\) the only length overhead is \(\sqrt r\), giving at most \(\lfloor20A_0/\zeta\rfloor\) occurrences by the same rank sum.
Keeping one per tuple leaves lengths tending to infinity and gives distinct free projections in the empty cover.
Here \(w_i/H_i\le1/H_i+2/k\), so (12) holds.

At each stage a largest field class still has length tending to infinity.
Its projected equation has bounded degree by (5) and (13).
In one variable this contradicts distinctness.
In higher dimension the polynomial obtained from varying primes has no supplied height bound.
Among \(R\) monomials through \(B_*\) the evaluation rank is at most \(R-1\).
At most \(R-1\) row increases leave at most \(R\) intervening runs, so a longest run has length tending to infinity.
Its rows lie in the span of the earlier increases, of which there is at least one by the constant column.
An invertible minor with one extra column supplies a nonzero kernel polynomial vanishing there, necessarily of positive degree.
Fixed-size determinant arithmetic bounds its height by \(O(1+\max_{\rm earlier}\lambda(u_j))\), uniformly \(o(H_i)\) on the run since \(H_j\le H_i\) and (12) holds.
No later large coordinate enters this estimate.

For the factor bound, primitive integral representatives of the factor and cofactor have primitive product by reduction at every prime.
The cleared polynomial is an integer multiple of it.
At grid points in \(\{0,\ldots,2B_*\}^\ell\) where the cleared polynomial is nonzero, its absolute value bounds that of each primitive factor.
Evaluation on that subset is injective through degree \(B_*\), since a kernel polynomial times the given polynomial would vanish on the entire grid through twice the degree.
Successive univariate interpolation and a bounded grid minor give the asserted \(O(1+H)\) height.
For \(O((N+1)^2)\) bounded-degree nonvanishing conditions the product has degree \(O((N+1)^2)\), so a grid through that degree provides a direction of height \(O(1+\log(N+1))\).

Choose the first direction outside the zero sets of the lowest nonzero homogeneous Taylor parts at the retained points.
At order \(a'\) the directional derivative of order \(a'-1\) vanishes simply along the line in characteristic zero.
Precisely one irreducible factor vanishes, once and with nonzero gradient.
There are at most \(B_*^2\) groups and a largest one still has diverging length.
Bounded-degree differentiation, (14) and the factor estimate give \(F\) of height \(o(H_i)\) uniformly there.

For the next direction use indeterminate \(V\).
After inverting \(t\), the change \(U=u_i+tV\) is invertible.
The prime \(F\) cannot divide \(\Delta\) since \(\Delta(u_i)\ne0\).
Further localization to \(\mathbb Q(V)[t,t^{-1}]\) makes \(F\) a unit or preserves its primality and nondivisibility of \(\Delta\).
The missing root \(t=0\) is simple by \(\nabla F(u_i)\cdot V\ne0\) and avoids \(\Delta\).
Characteristic zero gives squarefreeness, including the linear case.
Thus multiplication by the line derivative and by the old \(\Delta\) modulo the line polynomial has nonzero determinant in each case.
Clearing powers of the leading form gives bounded-degree polynomial exclusions because all degrees and matrix sizes are bounded.
Keep the leading form nonzero and for each pair avoid one hyperplane containing the line of their difference, possible for \(\ell>1\).
The grid bound applies simultaneously and guarantees distinct projections.

Completing \(v\) with coordinate columns gives an invertible change whose inverse has the same logarithmic height order by minors.
Monic scaling divides by the nonzero leading form at \(v\).
The old degrees and leading dependent terms persist.
All \(d'\) roots above each new projection are simple and avoid \(\Delta=0\), so each carries all \(D\) simple old points.
The new rational coordinates and equations still have height \(o(H_i)\) by bounded arithmetic and (14), proving (12) again.
Pass to an infinite subsequence with \(1\le d'\le B_*\) fixed.
The degrees and all constants are fixed at each stage and lengths still tend to infinity.
Restrict the original decoder anew after fixing the rational data at that stage.
Every list may incur new finite prime exclusions at each target.
After at most \(f-1\) reductions the univariate contradiction proves the assertion.

### Source completeness and limits

I checked the retained [Ope26l edition](../literature/Ope26l/readme.md) of 11 December 2026 at [§§2.1–2.3, pp. 9–12](../../literature/pdf/Ope26l.pdf#page=9).
Theorem 2.1, (2.1)–(2.2) and the surrounding text confirm the norms, jet convention and order of choices.
That model asks for probes for every sufficiently large multiple of \(T_0\), common certificate places, all-label constraints and identity jets.
The ring laws and integer map occur around Lemma 2.2.
[§3.3, Lemma 3.4, pp. 15–16](../../literature/pdf/Ope26l.pdf#page=15) gives the determinant and Frobenius method with separate scale dependence.
The proof in v4 establishes the ratio estimate used here.
[§5.3, p. 25](../../literature/pdf/Ope26l.pdf#page=25) also records the binomial digit identity used in the base calculation.

For the algebraic background I checked the retained Stacks Project revision `ed88ff78` of 14 July 2026.
[Tag 0BC1, p. 290](../../literature/pdf/The26b--algebra-20261002.pdf#page=290) covers unique factorization over fields and over \(\mathbb Z\).
[Tag 04GM, p. 416](../../literature/pdf/The26b--algebra-20261002.pdf#page=416) gives simple-root lifting over complete local rings, applicable to the field-valued series branches.
[Tag 0BD2, p. 36](../../literature/pdf/The26b--divisors-20260930.pdf#page=36) gives the multiplication determinant and base change for finite locally free algebras.
[Tag 030W, p. 103](../../literature/pdf/The26b--algebra-20261002.pdf#page=103) identifies preservation of linear independence under \(p\)-th powers for a separable extension, consistent with iteration on a basis of \(E_0/k_0(U)\).
The specific tower, localized translation, component norm estimates and height bounds are justified locally.
I found the source identifications adequate at the uses checked.
I did not audit the external papers or their full proof chains.

In Ope26l the threshold for \(k\) precedes the dimension and aspect bounds.
The [v2 digit example](../../claims/Yin_C_G0928_v2.md#order) allows \(1+12(4k+1)\) coordinates, outside the uniformity proved here.
The proof in v19 gives existence of \(k_*,N_*\) at fixed parameters without numerical values.
It uses no external obstruction theorem or tensor result and establishes no number-field analogue or implication resolving [Yin's Lehmer Task](../../tasks/Yin_T_G0001_v1.md#contract) or the [common contract](../../tasks/Yin_T_G0002_v1.md#contract).
The finding covers the v19 proof and the specified inputs only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Theorem](../../claims/Yin_C_G0928_v19.md#statement) | Full hypotheses (1)–(3), successful indices, rational labels, quantifiers, simultaneous special case and equivalent sequence formulation. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_G0928_v19.md#height-convention) | Reduced scalar height, maxima and fixed arithmetic costs. |
| [Finding](#finding) | [Inputs](../../claims/Yin_C_G0928_v19.md#inputs) | Source comparison, provenance and actual logical scope of the earlier versions. |
| [Finding](#finding) | [Proof on covers](../../claims/Yin_C_G0928_v19.md#cover) | Complete argument from the triangular system through the final descent, including all constants in (4)–(14). |
| [Finding](#finding) | [Taylor maps](../../claims/Yin_C_G0928_v19.md#taylor) | Full quotient basis, ordinary branches, additional ranks and simultaneous reduction of the finite family of maps. |
| [Finding](#finding) | [Rank alternative](../../claims/Yin_C_G0928_v19.md#alternative) | Both outcomes for each class and integer \(m\ge2\), with the degree in (5) independent of the height assumptions. |
| [Finding](#finding) | [Field factor](../../claims/Yin_C_G0928_v19.md#component) | Stable reduction, branch embeddings, restricted rank, expression and strict index estimates in (6). |
| [Finding](#finding) | [Derivative span](../../claims/Yin_C_G0928_v19.md#saturation) | Stabilization, iteration on the lift, positive-slot elimination and the power-field basis including length one. |
| [Finding](#finding) | [Polynomial rows](../../claims/Yin_C_G0928_v19.md#powers) | Full quotient clearing, fibre basis change, bounds (7)–(8) and both inclusions in (9) on the component. |
| [Finding](#finding) | [Earlier and target ranks](../../claims/Yin_C_G0928_v19.md#transfer) | Valuation, ordinary series, target extraction, truncated right inverse, degree budget and (10). |
| [Finding](#finding) | [Exceptional labels](../../claims/Yin_C_G0928_v19.md#projection) | Selected norm, projection constants, target-specific primes, rational descent and backwards selection proving (5). |
| [Finding](#finding) | [Coefficient bound](../../claims/Yin_C_G0928_v19.md#cost) | Full proof of (11), forest counts, common denominator, coefficient sizes and degenerate cases. |
| [Finding](#finding) | [Rank sum](../../claims/Yin_C_G0928_v19.md#charge) | Uniform use of (12), dimension estimate (13), placewise determinant, geometric sum and strict exclusion. |
| [Finding](#finding) | [Dimension descent](../../claims/Yin_C_G0928_v19.md#descent) | Tails (14), repeated values, initial cover, largest class and univariate contradiction. |
| [Finding](#finding) | [Small equation](../../claims/Yin_C_G0928_v19.md#selection) | Earlier independent rows, longest run, determinant heights, primitive factors and simultaneous grid choices. |
| [Finding](#finding) | [New projection](../../claims/Yin_C_G0928_v19.md#directions) | Simple factors, localization, degree of exclusions, coordinate heights, every root of each fibre, subsequences and termination. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0928_v19.md#limits) | Parameter order, absent numerical or dimension-uniform bounds, comparison with the digit construction and limits for Lehmer. |
| [Finding](#finding) | [v18 data](../../claims/Yin_C_G0928_v18.md#statement) | Rational reduction convention and scope of the ordinary rank comparison. |
| [Finding](#finding) | [v18 targets](../../claims/Yin_C_G0928_v18.md#targets) | Prefix conditions (1), index, rank and distinction from simultaneous hypotheses. |
| [Finding](#finding) | [v18 ranks](../../claims/Yin_C_G0928_v18.md#ordinary-ranks) | Definition (2) with the domain and dimensions replaced by v19 (4). |
| [Finding](#finding) | [v18 corollary](../../claims/Yin_C_G0928_v18.md#heights) | Scope of (4)–(5) for comparison only. |
| [Finding](#finding) | [v18 stabilization](../../claims/Yin_C_G0928_v18.md#saturation) | Product and composition on a stable span and normalization by pivot columns. |
| [Finding](#finding) | [v18 coefficient rows](../../claims/Yin_C_G0928_v18.md#coefficients) | Rational-base decomposition and coefficient comparison in (7)–(8), with the extension checked in v19. |
| [Finding](#finding) | [v18 iteration](../../claims/Yin_C_G0928_v18.md#iteration) | Cyclic identity (10), ordinary orders, variable elimination and minor degrees. |
| [Finding](#finding) | [v18 valuation](../../claims/Yin_C_G0928_v18.md#valuation) | Least weighted order and its extension to the fraction field. |
| [Finding](#finding) | [v18 minor lemma](../../claims/Yin_C_G0928_v18.md#loss) | Integral operations, strict error threshold, residual rank and a single set of testing columns. |
| [Finding](#finding) | [v18 jet rank](../../claims/Yin_C_G0928_v18.md#jet-rank) | All ordinary series multipliers and the dimension bound after substitution. |
| [Finding](#finding) | [v18 translated rows](../../claims/Yin_C_G0928_v18.md#target-projection) | Row inclusion and role of a generically nonzero minor on each branch. |
| [Finding](#finding) | [v18 extraction](../../claims/Yin_C_G0928_v18.md#extraction) | Pure base coefficients in (12) and passage of powered factors through extraction. |
| [Finding](#finding) | [v18 codimension](../../claims/Yin_C_G0928_v18.md#rank-transfer) | Target inverse and earlier losses in (13) with the new multiplier truncation checked in v19. |
| [Finding](#finding) | [v18 selection](../../claims/Yin_C_G0928_v18.md#exceptional) | Rank specialization, fixed exceptional indices and rational evaluation minors. |
| [Finding](#finding) | [v18 prefixes](../../claims/Yin_C_G0928_v18.md#prefix) | Reverse selection and polynomial product for separate prime sets. |
| [Finding](#finding) | [v18 repetitions](../../claims/Yin_C_G0928_v18.md#charge) | Value-only specialization to one rational tuple and the constant-row rank count. |
| [Finding](#finding) | [v12 triangular equations](../../claims/Yin_C_G0928_v12.md#cover) | System (3), basis, degrees, simple fibres, separating element and separability. |
| [Finding](#finding) | [v12 classes](../../claims/Yin_C_G0928_v12.md#stable) | Monic factors, rational simple branch, finite coefficient minor and irreducibility after reduction. |
| [Finding](#finding) | [v12 expressions](../../claims/Yin_C_G0928_v12.md#field) | Localized algebra, independent slots, field degree and inverse Jacobian bound. |
| [Finding](#finding) | [v12 lifting](../../claims/Yin_C_G0928_v12.md#lift) | Witt linearization, (4), rational specialization, translation and preservation of order. |
| [Finding](#finding) | [v12 derivatives](../../claims/Yin_C_G0928_v12.md#derivatives) | Branch injection, product and composition laws, index and expression bounds (5)–(6). |
| [Finding](#finding) | [v12 norm](../../claims/Yin_C_G0928_v12.md#norm) | Clearing, component norm degree, regular factors and labelled branch index only. |
| [Finding](#finding) | [v12 directions](../../claims/Yin_C_G0928_v12.md#next-cover) | Directional multiplicities, generic line, avoidance of the old determinant and full simple fibres. |
| [Finding](#finding) | [v11 ranks](../../claims/Yin_C_G0928_v11.md#ranks) | Nested difference spans, output rank on their common kernel and dimension bound. |
| [Finding](#finding) | [v11 determinant](../../claims/Yin_C_G0928_v11.md#determinant) | Invariant minor and summation in (10), with the cleared row costs verified in v19. |
| [Finding](#finding) | [v4 degree function](../../claims/Yin_C_G0928_v4.md#statement) | Definition of the monotone degree recurrence only. |
| [Finding](#finding) | [v4 ring laws](../../claims/Yin_C_G0928_v4.md#witt) | Ghost recursion, homogeneity, shift, integer map and truncation. |
| [Finding](#finding) | [v4 index](../../claims/Yin_C_G0928_v4.md#derivatives) | Formal jets, product and composition (3), degree and index losses. |
| [Finding](#finding) | [v4 projection](../../claims/Yin_C_G0928_v4.md#projection) | Pointwise consequence of (5) at both fixed scales for each list. |
| [Finding](#finding) | [v4 last slots](../../claims/Yin_C_G0928_v4.md#columns) | Coefficient determinant, low columns, mixed lengths and the factor 32. |
| [Finding](#finding) | [v4 shortening](../../claims/Yin_C_G0928_v4.md#shortening) | Truncated basis, Frobenius extraction, doubling, length one and thresholds. |
| [Finding](#finding) | [v4 normalization](../../claims/Yin_C_G0928_v4.md#span) | Pivot and quotient arguments only, with the reduced weight range justified separately. |
| [Finding](#finding) | [v2 digit count](../../claims/Yin_C_G0928_v2.md#order) | Dependence of the tuple dimension on \(k\) for comparison only. |
