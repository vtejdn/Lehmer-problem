---
author: Yin
---

# Independent whole-proof review of the target bound for growing Witt matrices in C928 v17

<a id="finding"></a>
## Whole-proof finding

**Pass for (1)–(5), the nearly square application and its stated v2 specialization.**
I found no unresolved mathematical premise or missing factor in the bounds.
This finding supports adoption of the [fixed candidate](../../claims/Yin_C_G0928_v17.md#statement) at that scope and makes no Claim or Task decision.

At `2026-12-13T06:57` UTC I completed this review for Sheng Yin as a separate Codex reviewer outside proof development, with no proposer discussion or defense.
I inspected all 225 lines of v17, SHA-256 `6257C74AFBA5BC77B50FACAFEDA5A55E4A225A23F07603B364D6956B89B40329`.
I formed my findings from the candidate and the requisite mathematical passages of v12, v16, v4, v11, v2, C911 v1 and C904 v244 before consulting the earlier findings.
I then compared the relevant decisions, bindings and source evidence.
This is a mathematical proof review without proof-assistant verification.

### What must be uniform

For fixed positive integers \(f,s\), \(C\ge1\) and \(0<\rho,\epsilon\le1\), both \(\kappa>0\) and \(N_0\) must precede the finite ordered rational list.
Each target \(i\) fixes its own \(1\le a\le r\), integer \(T\ge4m_0/\rho\) with \(m_0=fs(s+1)/2\) and spaces for its entire prefix satisfying (1).
At each witnessing prime one \(a\times r\) polynomial matrix of entry degrees at most \(CTP\), \(P=p^{s-1}\), must satisfy all those inclusions through weight \(\rho TP\) and have rank \(a\) at \(i\).
The prime set must be unbounded for each target, and the matrices can change with the prime.
Bases and their stacks with the target basis retain their ranks outside finitely many primes, hence all the required intersection dimensions survive.
A repeated label would force the later value space of dimension \(a\) into an intersection of dimension at most \((1-\epsilon)a\).
Thus the full hypothesis forces distinct labels.

The tree is well founded.
At each node \(D\ge1,L\ge0,d\ge1\) give finite \(C_j,A,Q,J,M\) and \(0<c\le\epsilon/2\) by (3), with no dependence on \(\kappa\).
The ratio defining \(B\) exceeds one and the v4 recurrence gives a positive integer.
Branching is finite and \(l\) decreases, so the minimum of \(c/2\) over all nodes is positive.
This permits \(\kappa\le c/2\) at every subsequent restriction with no loss depending on the list.

### The field component and its reduction

I checked [v12 (3)](../../claims/Yin_C_G0928_v12.md#cover) on nonempty retained lists.
Successive monic division gives the \(D\) basis monomials \(Y^I\), and reduction in reverse order preserves the total degree bound since \(\deg F_j=d_j\).
A multiplication entry from \(I\) to \(I'\) for degree \(m\) costs at most \(m+|I|-|I'|\).
The triangular Jacobian determinant \(J_0\) has degree at most \(L\), and the shifts cancel in determinant terms, giving \(\deg\Delta\le DL\) for \(\Delta=\det m_{J_0}\).
Simplicity of all \(D\) points makes \(\Delta\) nonzero by successive interpolation.
Conversely a repeated root at any stage extends by monicity to a point killing \(J_0\), impossible if \(\Delta\ne0\).

Avoiding finitely many proper linear conditions gives a rational \(Z=\ell(Y)\) separating every specified fibre.
Its powers through \(D-1\) are a basis on these fibres and hence generically.
The multiplication estimate gives total degree \(D\) for the characteristic polynomial \(\Phi\), monic of degree \(D\) in \(X\).
The basis determinant, discriminant and \(\Delta\) stay nonzero at the labels for all sufficiently large primes.
The empty system has \(D=1,L=0,\Delta=1,\Phi=X\).

The unique monic irreducible factor \(\phi\) through a label has polynomial coefficients and total degree \(e=\deg_X\phi\).
Indeed primitive products stay primitive by reduction at every prime divisor, and the monic terms exhaust the total degree of the product.
The formal root through the rational label requires only the original denominators and the inverse of the same nonzero derivative \(\phi_X\) at every step.
Substituting this root and \(U=u_i+V\) in the monomials of total degree below \(e\) gives independent series over \(\mathbb Q\) by minimality over \(\mathbb Q(U)\).
The kernels of finite coefficient truncations are nested in a finite-dimensional space with zero intersection, so one finite minor suffices.
It survives all sufficiently large reductions and every subsequent extension of constants.
A proper monic factorization there would give a factor of total degree below \(e\) vanishing on the root in a series domain.
This proves both the fixed partition into at most \(D\) classes and the irreducibility over enlarged constants required below.
Adjoining the higher free slots as independent indeterminates preserves irreducibility.
The component field \(E\) thus has degree \(e\le D\) over the rational function field in the free slots.

### Lifting, specialization and the cost of differentiation

The [v4 laws](../../claims/Yin_C_G0928_v4.md#witt) follow by the ghost recursion.
Raising congruent inputs modulo \(p^u\), \(u\ge1\), to the \(p\)-th power gains a digit, giving divisibility by \(p^j\) in the recursion for slot \(j\).
The resulting integral identities give triangular homogeneous addition and separate homogeneity of multiplication.
The ghosts of \(pX\) and the shifted slotwise \(p\)-th powers differ by \(p^{j+1}X_j\) at level \(j\), hence their slots agree modulo \(p\).
Thus the unit has order \(p^s\), giving the integer isomorphism by cardinality and the map on \(\mathbb Z_{(p)}\).
Its base is ordinary reduction, including at \(s=1\).

Write \(\mathcal J\) for the triangular Jacobian to distinguish it from the integer \(J\) in (3).
In the localized algebra its inverse costs at most \(2L(D-1)+L+L+1=2DL+1\), from the adjugate column of multiplication by \(J_0\), the basis monomials, the adjugate of \(\mathcal J\) and the inverse symbol.
For two Witt inputs agreeing below level \(j>0\), their change at that level is additive and multiplication by a vector of base \(x\) scales it by \(x^{p^j}\), by the product ghost.
Two changes have zero product there.
The new dependent slots therefore have matrix \(\mathcal J^{(p^j)}\) with entrywise powers.
The known terms cost at most \(d C_{j-1}p^j\) and inversion costs \((2DL+1)p^j\).
This gives the \(C_j\) of (3).
Uniqueness gives the prescribed rational images at labels.
The inverse rational linear substitution has ring degree one, so the restricted entries have bound \(ATP\).

Free translation lifts by solving the base equations in each positive degree with \(\mathcal J^{-1}\).
It extends to the generic algebra since nonzero base denominators there have invertible constant term.
Factor idempotents remain constant in the product of series domains, and uniqueness with two sets of increments gives composition by Witt addition.
At a label the free translation is a polynomial automorphism and the lifted root satisfies \(\phi\) since all other factors are units there.
This embeds the selected \(E\) into the fraction field of the series ring and identifies expansions of regular representatives.
A nonzero target minor therefore gives generic rank \(a\).

The relevant changes are **Witt differences**.
In the difference of the equations each summand contains an increment.
With the unknown level-\(j\) increments set to zero, separate homogeneity in one increment factor and homogeneity of addition give minimum weight at least \(p^j\) by induction from the base level.
Restoring them uses the Jacobian at the translated base raised entrywise to \(p^j\).
Its inverse has nonnegative increment weights because the constant matrix is invertible.
The inverse linear transformation preserves the minima, so the original jet constraints survive substitution.
The coefficient operators satisfy convolution and v12 (5), with exactly the sum of weights in a composition.
Thus taking a derivative of weight \(w\) uses at most \(w\) of the jet budget.

Put \(g=d+2DL+1\).
In positive base increment degree \(q\), solving for the change in \(Y\) costs at most \(g(2q-1)\).
After the linear unknown is removed, a lone free increment costs zero and a term with \(n\ge2\) increments costs at most \(g(2q-n)\) by induction, before paying at most \(g\) for the equation coefficients and inversion.
The reciprocal series for \(\Delta^{-1}\) costs at most \(1+(2DL+1)q\) in that degree.
Distributing weight over the generators, using joint homogeneity on free slots, gives \(ATP+2gw\) in v12 (6).
In particular \(w\le\rho TP/2\) gives the bound \((A+g\rho)TP=MTP\).

### Cleared norms and the generic span

For expression bound \(R\), put \(m=\lfloor R\rfloor\) and \(H=(2DL+1)m\).
A term with \(q\) inverse symbols has remaining weight at most \(m-q\), so multiplication by \(\Delta^m\) clears it at cost at most \((2DL+1)(m-q)\).
In the full free algebra the characteristic polynomial has weighted degree \(DH\) with characteristic variable of weight \(H\), by cancellation of the basis shifts and the monic term.
Its monic factors for the component fields are polynomial by primitivity.
Their weighted degrees add and their monic terms exhaust \(DH\).
The selected determinant therefore has degree at most \(eH\), also for \(H=0\), and is nonzero for a nonzero field element.
After translation all simple fibre roots lift over the algebraic closure of the coefficient field.
Interpolation in \(Z\) splits the multiplication determinant on the component into the product over the roots of \(\phi\).
All factors are regular, the specified branch occurs and its clearing multiplier is a unit.
Thus the norm has at least the index of that branch.

For [v12 (10)](../../claims/Yin_C_G0928_v12.md#full-span), use \(R=ATP\) and a column \(v\) over \(E\) annihilating the rows through \(eH\).
Keep \(v\) fixed in the first copy and form the second copy with independent free slots \(\mathbf U'\) over constants \(E\).
The map from \(E\otimes_k E\), \(k=\mathbb F_p\), to this field is injective.
Before adjoining the second root it is localization of \(E[\mathbf U']\) at nonzero \(k\)-polynomials followed by inclusion into \(E(\mathbf U')\).
The powers of the second root through \(e-1\) remain independent there by the finite minor above.

If a row of the second copy paired nontrivially with \(v\), the pairing would have a nonzero cleared norm of degree at most \(eH\) in the new slots since \(v\) has weight zero there.
The first generic point has nonzero fibre and basis determinants by algebraic independence of its free slots over \(k\).
The branch through it in the translated second copy gives \((\tau_\Xi G_b)v\), of index strictly greater than \(eH\).
The norm would have that index bound too, impossible under the invertible degree-nonincreasing substitution \(\mathbf U'=\mathbf U+\Xi\) over \(E\).
Hence all pairings vanish.
Expanding the second-copy entries in a \(k\)-basis of their finite span and using the injection shows that \(v\) kills every constant coefficient row.
These rows span the minimal \(W\) for this restriction.
Conversely all constant equations on \(W\) persist under translation, including at the regular labelled branches.
Writing \(V(x)\) for the \(E\)-span of all derivative rows through weight \(x\), equality of annihilators and inclusion in \(EW\) give
\[
 V(QTP)=EW,\qquad eH\le D(2DL+1)ATP=QTP .
\]
This argument allows an infinite translated series and a smaller \(W\) after restriction.
The link from v12 to v16 describes a use of (10) and creates no circular premise.
Neither scalar interpolation nor the stabilization test v12 (7) enters.

### Independence through the cutoff and simultaneous index loss

Order pairs \((\alpha,b)\) through \(QTP\) by weight, ordinary order, lexicographic index and row number as in [v16](../../claims/Yin_C_G0928_v16.md#growth).
Mark a row exactly when it lies outside the \(E\)-span of its predecessors.
For an unmarked pair differentiate its dependence by \(\partial^{[\beta]}\) where \(\alpha+\beta\) is carry-free and still in range.
The sole term of highest ordinary order on the left has index \(\alpha+\beta\) and coefficient \(\prod_\nu\binom{\alpha_\nu+\beta_\nu}{\alpha_\nu}\).
Indeed each nonlinear Witt summand uses lower slots and at least two ordinary factors.
The digit factorization of \((1+x)^n\) gives a nonzero product of binomials modulo \(p\) for a carry-free sum.
On the right, differentiating a field coefficient with positive weight leaves strictly smaller derivative weight.
Otherwise adding the same \(\beta\) preserves the first strict comparison of pairs, and corrections have lower ordinary order at the same weight.
All required rows remain within the cutoff.
Thus unmarked pairs propagate upward under these additions, proving digitwise downward closure of marks at fixed row number.

There are exactly \(a\) marks at zero and \(w_0-a\) positive marks, where \(w_0=\dim W\).
For \(p>QT\) the cutoff is below \(p^s\), allowing \(s-j\) digits per slot of level \(j\) and at most \(ls(s+1)/2\le m_0\) positions in all.
A digit unit costs at most \(P\).
Rounding each digit \(v\) to \(\lceil v/J\rceil\) preserves positive marks and the row number, has at most \(J^{m_0}\) preimages per pair and gives weight
\[
 QTP/J+m_0P\le \rho TP/4+\rho TP/4=\rho TP/2 .
\]
Hence \(\dim_E V(\rho TP/2)-a\ge J^{-m_0}(w_0-a)\), proving (5) even at the lower bound on \(T\).

If \(w_0\ge(1+\epsilon/2)a\), (5) gives at least \(ca\) extra dimensions.
Thus \(t=a+\lceil ca\rceil\le\min(r,2a)\) independent rows through half the jet weight exist.
Choose one nonzero minor on those rows.
At every earlier label of this class their translations through the other half lie in the column projection of the reduced \(U_j\), by composition.
Over the fraction field of the increment ring any determinant with more than \((1+\kappa)a\) truncated rows vanishes.
Each surviving term needs at least \(t-(1+\kappa)a\ge ca/2\) remainder rows, each above the half cutoff.
This accounts for both factors of two in \(ca\rho TP/4\).

If \(w_0<(1+\epsilon/2)a\), take the target value plane \(W_*\subseteq W\cap\overline U_i\).
The quotient of \(W\cap\overline U_j\) by \(W_*\cap\overline U_j\) injects into \(W/W_*\), so by (1)
\[
 \dim(W\cap\overline U_j)\le w_0-a+(1-\epsilon)a<(1-\epsilon/2)a .
\]
The coefficient rows of the restricted \(G\) through the full cutoff lie in this intersection before projection to the columns.
Any nonzero maximal minor needs more than \(\epsilon a/2\) remainders above that cutoff, sufficient since \(c\le\epsilon/2\).
Both arguments use a single minor for the entire earlier set at this prime.
The respective expression bounds \(tMTP\) and \(aATP\) are at most \(2aMTP\).

### Projection, rational descent and separate prime sets

For [v4 (5)](../../claims/Yin_C_G0928_v4.md#projection) the degree and index factors in units of \(P\) for the nonzero cleared norm are
\[
 A'=2aD(2DL+1)MT,\qquad \delta'=ca\rho T/4,\qquad
 A'/\delta'=\frac{8D(2DL+1)M}{c\rho}.
\]
Index at least \(\delta'P\) suffices because the ideal uses weights strictly below that threshold.
Only its projected zero set is needed.

I checked the ratio estimate with current factors \(A_1,\delta_1>0\) on \(l\) vectors.
For length at least two the pure penultimate increment gives \(D_x=\partial_x-x^{p-1}\partial_Y\) by the last ghost.
Its \(p\)-th iterate is a derivation by the characteristic-\(p\) product rule, sending \(Y\) to \(-(p-1)!=1\) by inverse pairing and killing the other generators.
The coefficient field omitting \(Y\) is stable under \(D_x\).
For \(b_0=\deg_Y F\le A_1<p\), a first dependence among \(D_x^iF\), \(0\le i\le b_0\), would make the preceding span stable.
It would then contain \(\partial_Y^jF=D_x^{pj}F\) for \(0\le j\le b_0\), impossible since their degrees \(b_0-j\) are distinct.
The coefficient determinant is nonzero and unchanged by the unit triangular shift to expansion at \(Y\).
Its degree factor is at most \((b_0+1)A_1\).
Entry \(i,j\) uses weight \((j+i/p)P\), so for \(b_0/p\le\delta_1/2\) each of the \(n=\min(b_0+1,1+\lfloor\delta_1/4\rfloor)\) low columns retains index at least \(\delta_1P/4\).
The determinant retains \(n\delta_1P/4\), also after truncating that vector.
The new ratio is at most \(4A_1/\delta_1\) if \(n=b_0+1\), including \(b_0=0\).
Otherwise \(b_0+1\le2A_1\) and \(n\ge\delta_1/4\), giving at most \(32(A_1/\delta_1)^2\).

After all \(l\) removals at the same scale, use the updated factors and \(k'=\lceil2l/\delta_1\rceil\).
In the residue decomposition \(F^{k'}=\sum_I U^I H_I^p\), translation modulo individual increment \(p\)-th powers fixes \(H_I^p\).
The triangular change to slot differences preserves that ideal in both directions and ordinary shifts give an invertible basis change.
Thus each \(H_I^p\) is a polynomial combination of derivatives through \(l(P-1)\) of \(F^{k'}\).
Its index is at least \(k'\delta_1P-l(P-1)\ge k'\delta_1P/2\).
A nonzero \(H_I\) therefore gives factors \(k'A_1,k'\delta_1/2\) at scale \(P/p\).
This verifies \(l\) updates \(x\mapsto32x^2\) followed by doubling in each shortening.
At length one \(k'=\lceil lp/\delta_1\rceil\) gives \(l(p-1)<k'\delta_1\).
The resulting nonzero component has degree at most \(lA_1/\delta_1+A_1/p\) and vanishes at all indicated points.
For \(p>A_1\) this gives the final ceiling in \(\mathcal B\).
There are finitely many possible intermediate last-slot degrees for fixed initial factors, so the threshold is uniform over the varying polynomials.
The separate bounded-row hypothesis of v4 is unused.

For a nonempty class take its last index \(i\).
The rational cover and class are fixed before using arbitrarily large primes for \(i\).
Only finitely many exclusions arise from denominators, ranks, simple fibres, the component minor and the size thresholds, which may depend on \(a,T\) and this node.
Every such good witness gives a nonzero polynomial of degree at most \(B\) vanishing on the same earlier projections modulo \(p\).
A nonzero full column minor of the rational monomial evaluation matrix through degree \(B\) would persist at all sufficiently large primes.
Thus there is a nonzero rational polynomial with the desired zeros even if the dimension case, minor and projected polynomial all change with \(p\).

For \(l=1\) this gives at most \(B\) earlier points per class by distinctness.
For \(l>1\) and a nonempty earlier set choose one rational direction where the first nonzero homogeneous Taylor part at each point is nonzero.
At multiplicity \(h\) the directional derivative of order \(h-1\) has simple zero there, hence a unique vanishing irreducible factor with nonzero gradient.
There are at most \(B\) possible orders and \(B\) factors per order.

For such a factor \(F_0\) and a retained point \(u\), \(\Delta(u)\ne0\) excludes divisibility by \(F_0\).
With \(t\) inverted the substitution \(U=u+tV\) is an isomorphism.
Further localization to \(\mathbb Q(V)[t,t^{-1}]\) makes \(F_0\) a unit or keeps it prime and coprime to \(\Delta\).
The omitted root \(t=0\) is simple by the gradient condition and avoids \(\Delta\).
Characteristic zero gives squarefreeness, and the two univariate coprimality identities persist off finitely many denominator zero sets.
Avoid also the zero set of the leading form and the lines parallel to differences of projected points, possible over \(\mathbb Q\) since \(l>1\).
The resulting monic equation has degree \(1\le d'\le B\), and all \(d'\) roots above each projection carry \(D\) old simple points.
The old degrees and leading monic terms survive the linear change.

Each of at most \(D\) classes therefore contributes one last label and at most \(B^2\) groups eligible for the child bound, giving exactly (4) with base \(D(1+B)\).
Empty sets need no cover.
In every child the prefix of a retained target is a sublist of its original prefix.
Its own original data and unbounded prime set apply afresh through the entire fixed system.
No common prime, uniform prime threshold or bound on the number of positive-slot degrees is implicit here.
This proves (2).
For the single-target limitation take \(f=2,s=a=r=\rho=\epsilon=1,C=2,T=8\), earlier points \((0,j)\) with zero spaces and last point \((1,0)\) with full space.
At every prime the scalar \(G=X_{1,0}^9\) has degree \(9\le16\), value one at the last label and index \(9>8\) at every earlier point, regardless of the list length.

### Rectangular matrices

Use the maximum entry norms and both height inequalities of [v11 (3)](../../claims/Yin_C_G0928_v11.md#statement), and [v11 (4)](../../claims/Yin_C_G0928_v11.md#degrees) with output dimension \(a\), the present rational labels and the present \(T\).
The \(ba\) independent columns at a label remain independent on replacing the other blocks by differences from the first.
Thus \(D_i\) has rank \((b-1)a\), its left kernel \(U_i\) has dimension \((1+\delta)a\), and the map by \(S_{i,1}\) on \(U_i\) has kernel of dimension \(\delta a\).
These kernels reduce correctly outside finitely many primes by the rank minors.
The difference equations are equivalent to row membership through the cutoff, including at the target.
The identity jet implies rank at the target already at weight zero and is stronger than that rank condition.

For \(j<i\) and \(u=\dim(U_j\cap U_i)\), the combined difference span has dimension \(r-u\).
Its basis uses \((b-1)a\) columns from \(D_j\) and \((1+\delta)a-u=a-v\) from \(D_i\), with \(v=u-\delta a\).
The further rank \(k\) from \(S_{i,1}\) equals the rank of the map on \(U_j\cap U_i\), hence \(u\ge k\ge\max(0,v)\).
Take a nonzero minor of size \(r-u+k\), possibly smaller than \(r\).
Each replacement of the final \(k\) columns by corresponding columns of one alternative adds combinations of the selected difference columns, since these span both lists before row restriction.
The same nonzero integer determinant works at every place.

At a finite prime \(q\), integrality of the differences gives absolute value at most \((\min_\ell\|S_{i,\ell}\|_q)^k\).
At infinity the product of column lengths bounds the volume, and deleting rows only decreases lengths.
Each difference column at label \(h\) costs at most \(3TH_h+\log2+\tfrac12\log r\le4TH_h\) in logarithms, using \(H_h\ge32\) and \(\tfrac12\log r\le\zeta TH_h/8\).
The last columns cost the minimizing log entry norm plus at most \(\tfrac12\log r\) each.
Summing by prime factorization and dividing by \(TH_i\) gives
\[
 (7\zeta/8)v\le(7\zeta/8)k
 \le4(b-1)aH_j/H_i+4(a-v)
 \le\zeta a/8+4(a-v).
\]
Here \(H_j/H_i\le\zeta/(32b)\).
Consequently \(a-v\ge6\zeta a/(32+7\zeta)\ge\zeta a/16\), valid also for \(v\le0\) or \(k=0\).
Adding back \(\delta a\) gives \(u\le(1-\zeta/32)a\) because \(\delta\le\kappa_0\le\zeta/32\).
The other part of (1) follows from \(\delta\le\kappa\).
Taking \(\epsilon=\zeta/32\) therefore gives the same \(N_0\) for the application.
For large \(a\) even one extra row is allowed since \(\kappa_0>0\).
Combined rank suffices even for overlapping supports, with no label size bound or v11 (5).

### The three probes of v2

I checked the integral, torsion-free case for the monic reciprocal polynomial of [v2](../../claims/Yin_C_G0928_v2.md#statement), of degree \(d\ge1\) and total logarithmic measure \(\mu\le1/6\).
For \(N\ge5\), \(m_*\ge1\), the v2 schedule (3) allows successive ratios at least \(\max(100m_*,192)\) by the unbounded choice of multipliers prime to six.
All powered coefficients and traces are integral by symmetry with multiplicities, so \(B_{i\ell}=1\).
For \(q=2,3\) the coefficient map for powering by \(q\) has entries \(c_j^q+qP_j(c)\) with integral \(P_j\) by reduction in the elementary symmetric functions.
It fixes residues and gains one digit on differences divisible by \(q^u\), \(u\ge1\), by the binomial theorem.
In [C911 v1 (3)](../../claims/Yin_C_G0911_v1.md#digits) take exponent \(q^{H_i-1}\).
The next-to-leading coefficient is minus the trace, so the positive representative \(u_{iq}\) is divisible by \(q^{H_i}\) and at most \(q^{2H_i}\), including the zero class.
This uses [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) without a simple-root assumption.

Each underlying determinant \(P_{[s_\ell H_i]}(1)\) is nonzero by absence of torsion.
Substitution by the inverse gives invertibility on degree \(t\), and nonzero scaling and disjoint supports give combined rank \(3(t+1)\).
Here \(a=t+1,r=3a,T=t\), with \(b=3,\delta=0\) and \(s_0=6,s_2=7,s_3=8\) in the probe exponents.
For \(h=tH_i\), the coefficient one-norm bound \(2^d e^{s_\ell H_i\mu}\) controls the selected coefficient and evaluation at one.
Each degree-\(t\) column has one-norm bounded by the \(t\)-th power of twice the underlying maximum entry.
The sum of the two terms in the lower right entry of \(V_{i\ell}\) costs at most another factor two since \(B_{i\ell}=1\).
Including the column bound and \(\log(t+1)\le t\log2\), the overhead in v2 (10) is at most \(t(d+3)\log2\le0.01h\) by v2 (3).
Thus the largest log entry norm is at most \((8/6+2\log3+0.01)h<3.6h\).
At the designated prime \(q\) all entries in its block are divisible by \(q^{tH_i}\) by homogeneity.
Choosing block zero at infinity and each designated block at its prime therefore gives a sum of local minima at most
\[
 (6\mu+0.01-\log6)h<-5h/8 .
\]
Other finite places cost at most zero.
Both bounds give v11 (3) with heights \(5H_i/4\) and \(\zeta=1/2\), including the first label.
These heights preserve spacing and the lower bound, and \(\log(3(t+1))=o(t)\) gives the row bound along with the required lower bound on \(T\) for sufficiently large \(t\).
For fixed \(f,s,C,\rho\), \(N>N_0\) and all sufficiently large \(t\), recovery at every target is impossible even if each target has its own unbounded prime set and the rational labels are arbitrary but fixed before the primes.
The obstruction uses only the rank and height properties once verified.
It imposes no further condition on the symmetric-power representation or subsequent transport.

### Evidence, source completeness and limits

The mathematical texts before assessment history, with one terminal LF, reproduce the reviewed hashes for [v4 in R1674](Yin_R_G1674_v1.md#finding), [v11 in R1671](Yin_R_G1671_v1.md#finding), [v12 in R1679](Yin_R_G1679_v1.md#finding) and [v16 in R1678](Yin_R_G1678_v1.md#finding).
In particular the 508-line v12 input has SHA-256 `3775F28493454F067C7B8B1A4DA38058673AD176CCBEEC2F99632D2D74FFA08D`.
Their findings agree at the interfaces checked above.
The component estimate (10) supplies the endpoint, while the count of independent rows over \(E\) and the loss for excess dimension require the v17 reasoning.

The inspected v2 file has SHA-256 `68D2F05C853C7D34BEEC12D9F5244EB0BFA43A705B463BDC8C2C35560E90EFD5`.
Its pre-assessment body with one terminal LF has 19,903 bytes and SHA-256 `BC0E8F90FF21708497101FEB99C5FF2A5C5B91E7B2B0D5C5E5B83E06349B6982`.
I could not reproduce [R1672's digest](Yin_R_G1672_v1.md#finding) on that body or on the 19,871-byte prefix described in [R1673](Yin_R_G1673_v1.md#finding).
This establishes a byte difference only.
I verified the current v2 passages in the bindings directly and draw no conclusion about the cause of the difference or coverage of the entire v2 file.
The trace step agrees with [R1126](Yin_R_G1126_v1.md#finding) and [R562 v1967](Yin_R_G0562_v1967.md#finding).

I checked source applicability separately from the local proof.

* I checked the [11 December 2026 Ope26l edition](../literature/Ope26l/readme.md) at [§§2.1–2.3, pp. 9–12](../../literature/pdf/Ope26l.pdf#page=9) for (2.1)–(2.2), the laws around Lemma 2.2, integer map and inclusive jets.
  [Lemma 3.4, pp. 15–16](../../literature/pdf/Ope26l.pdf#page=15) gives the last-slot determinant and Frobenius method with separate scale dependence.
  [§§5.3–5.4, pp. 25–26](../../literature/pdf/Ope26l.pdf#page=25) identify Lucas's digit congruence and weights for additive slots.
  The uniform ratio, implicit solutions and ordering with Witt corrections were checked in the local proofs.
* I checked the Stacks Project statements and constructions at [Tag 04GM](https://stacks.math.columbia.edu/tag/04GM) for lifting a simple root over a complete local ring and [Tag 0BD2](https://stacks.math.columbia.edu/tag/0BD2) for the multiplication determinant and base change on a finite locally free algebra.
  These are the v12 comparisons for series over fields and the free cover algebra.
  I accept the polynomial unique factorization input over fields in [Tag 0BC1](https://stacks.math.columbia.edu/tag/0BC1).
  [Tag 0557](https://stacks.math.columbia.edu/tag/0557) gives the related preservation of absolute irreducibility upon localization, once geometric irreducibility is known.
  Here the finite minor proves that property and its preservation directly.
* For the column estimate I used the [source check in R1613](Yin_R_G1613_v1.md#finding) for Hadamard's inequality, [Lin and Sinnamon, §1, (1), p. 1](https://arxiv.org/pdf/2007.13155v1#page=1).
  The column Gram matrix of the nonzero square minor is positive definite with squared column lengths on its diagonal, and orthogonal projection in successive column orthogonalization cannot increase lengths.
* I checked and accept [Symmetric polynomials, Theorem 1.1(a), p. 1](https://www2.math.upenn.edu/~chai/notes_clc_courses/course_notes_ugrad/symm_polynomials.pdf#page=1) over \(\mathbb Z\) and \(\mathbb F_q\) for the coefficient calculation.
  I checked [Mazur and Petrenko, Theorem 1.1, p. 184](../../literature/pdf/MP10.pdf#page=2) on the integral companion matrix with exponent parameter \(H_i\) and [§2, pp. 185–187](../../literature/pdf/MP10.pdf#page=3), especially Corollary 2.2, Theorem 2.5 and Proposition 2.6, for the power operation and congruence proved locally.

These source checks cover the stated passages and applicability without a recursive audit of their proofs or a priority claim.
I found no outstanding source issue affecting these applications.
Theorem 2.1 of Ope26l requires common witness primes and differences on the whole list, allows a general aspect bound and uses a totally imaginary number field.
No external obstruction or tensor comparison is invoked.
This finding covers neither other versions as a whole nor a mechanism producing recovery on shrinking inputs.
It leaves the [individual](../../tasks/Yin_T_G0001_v1.md#contract) and [common](../../tasks/Yin_T_G0002_v1.md#contract) Lehmer contracts open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v17 statement](../../claims/Yin_C_G0928_v17.md#statement) | Whole theorem (1)–(2), all target-specific data, rational labels, inclusive weights, quantifiers and single-target limitation. |
| [Finding](#finding) | [v17 constants](../../claims/Yin_C_G0928_v17.md#tree) | All of (3)–(4), finiteness, uniform positive excess and independence of dimensions, multipliers and list. |
| [Finding](#finding) | [v17 restriction](../../claims/Yin_C_G0928_v17.md#component) | Distinctness, stable partition, fresh restrictions, all three estimates, specialization, rank and constant span. |
| [Finding](#finding) | [v17 derivative count and minors](../../claims/Yin_C_G0928_v17.md#growth) | Complete (5) over the component field, both dimension cases, rounding, index and degree costs, projection and rational descent. |
| [Finding](#finding) | [v17 descent](../../claims/Yin_C_G0928_v17.md#induction) | Full simple fibres, groups, child hypotheses, base case, count and reuse of separate prime sets. |
| [Finding](#finding) | [v17 applications](../../claims/Yin_C_G0928_v17.md#probe) | Rectangular ranks and common minor, all height constants, identity jet implication, positive allowance, symmetric powers and limits. |
| [Finding](#finding) | [v12 conventions](../../claims/Yin_C_G0928_v12.md#statement) | Rational Witt images, base reduction and index conventions only. |
| [Finding](#finding) | [v12 sources](../../claims/Yin_C_G0928_v12.md#inputs) | Witt and projection origins and the two Stacks comparisons relevant to the covers. |
| [Finding](#finding) | [v12 triangular equations](../../claims/Yin_C_G0928_v12.md#cover) | System (3), free basis, degree shifts, full simple fibres, separating element and generic product. |
| [Finding](#finding) | [v12 partition](../../claims/Yin_C_G0928_v12.md#stable) | Polynomial factors, simple rational branch, finite coefficient minor and irreducibility after reduction and extension of constants. |
| [Finding](#finding) | [v12 field](../../claims/Yin_C_G0928_v12.md#field) | Localization, independent higher slots, component degree and inverse Jacobian cost. |
| [Finding](#finding) | [v12 implicit lift](../../claims/Yin_C_G0928_v12.md#lift) | Level equations, (4), linear coordinates, translation, idempotents and minimum weights of Witt differences. |
| [Finding](#finding) | [v12 operators](../../claims/Yin_C_G0928_v12.md#derivatives) | Branch embedding, product, composition (5), jet loss and expression estimate (6). |
| [Finding](#finding) | [v12 norm](../../claims/Yin_C_G0928_v12.md#norm) | Clearing, nonvanishing, component degree and branch index through line 320, including enlarged constants. |
| [Finding](#finding) | [v12 matrix spaces](../../claims/Yin_C_G0928_v12.md#matrices) | Minimal constant space, regular specialization and derivative spans, lines 352–358. |
| [Finding](#finding) | [v12 generic span](../../claims/Yin_C_G0928_v12.md#full-span) | Entire (10), tensor injection, frozen column, generic norm and endpoint independent of matrix dimensions. |
| [Finding](#finding) | [v12 new equation](../../claims/Yin_C_G0928_v12.md#next-cover) | Multiplicity groups, rational directions, all roots avoiding the old discriminant and full fibre update. |
| [Finding](#finding) | [v12 counting principle](../../claims/Yin_C_G0928_v12.md#recursion) | Class and child counts and fresh prime sets in (9) with the v17 node bounds. |
| [Finding](#finding) | [v16 ordering](../../claims/Yin_C_G0928_v16.md#growth) | Dependence under carry-free additions, triangular composition, digit rounding and rank count as used over E. |
| [Finding](#finding) | [v16 marked rows](../../claims/Yin_C_G0928_v16.md#rows) | Weight, ordinary order, lexicographic and row comparisons, positive marks and preimage count. |
| [Finding](#finding) | [v16 determinant argument](../../claims/Yin_C_G0928_v16.md#minor) | Whole-row truncation and the two rank regimes, with the new excess and target value plane checked separately. |
| [Finding](#finding) | [v16 separation](../../claims/Yin_C_G0928_v16.md#square) | Replacement and placewise argument for (4), with fresh rectangular rank counts and minor size. |
| [Finding](#finding) | [v4 degree function](../../claims/Yin_C_G0928_v4.md#statement) | Definition of the recurrence before (2). |
| [Finding](#finding) | [v4 attribution](../../claims/Yin_C_G0928_v4.md#origin) | Ope26l model, Witt conventions and projection method. |
| [Finding](#finding) | [v4 slots](../../claims/Yin_C_G0928_v4.md#witt) | Ghost recursion, homogeneity, integer identification, truncation and formal translation. |
| [Finding](#finding) | [v4 jets](../../claims/Yin_C_G0928_v4.md#derivatives) | Inclusive jet order, strict ideal threshold, product, composition (3) and derivative losses. |
| [Finding](#finding) | [v4 scalar estimate](../../claims/Yin_C_G0928_v4.md#projection) | Pointwise consequence of (5), scale ratio and sufficiently large prime threshold. |
| [Finding](#finding) | [v4 elimination](../../claims/Yin_C_G0928_v4.md#columns) | Basis determinant, low columns, mixed lengths and the factor 32. |
| [Finding](#finding) | [v4 Frobenius step](../../claims/Yin_C_G0928_v4.md#shortening) | Truncated basis, pointwise extraction, doubling, length one and finite intermediate choices. |
| [Finding](#finding) | [v11 heights](../../claims/Yin_C_G0928_v11.md#statement) | Integer matrices, maximum entry norms, place normalization and (3) only. |
| [Finding](#finding) | [v11 decoder](../../claims/Yin_C_G0928_v11.md#degrees) | Degree, prefix differences and target identity in (4), interpreted at the v17 rational labels and cutoff. |
| [Finding](#finding) | [v2 input](../../claims/Yin_C_G0928_v2.md#statement) | Monic reciprocal integral case, full list of roots, absence of torsion and measure range. |
| [Finding](#finding) | [v2 schedule](../../claims/Yin_C_G0928_v2.md#parameters) | (3) with the additional permitted spacing. |
| [Finding](#finding) | [v2 matrices](../../claims/Yin_C_G0928_v2.md#probes) | Integral selection, positive residues, symmetric powers, dimensions and disjoint supports. |
| [Finding](#finding) | [v2 finite norms](../../claims/Yin_C_G0928_v2.md#height) | Single-block scaling and trace valuation (8) at two and three for all labels. |
| [Finding](#finding) | [v2 archimedean bounds](../../claims/Yin_C_G0928_v2.md#archimedean) | Coefficient one-norm and (10) at every label with explicit overhead. |
| [Finding](#finding) | [v2 invertibility](../../claims/Yin_C_G0928_v2.md#torsion) | Nonvanishing of the determinants and ranks for torsion-free inputs only. |
| [Finding](#finding) | [v2 comparison](../../claims/Yin_C_G0928_v2.md#order) | Three alternatives, rescaled heights, local minima, large t and order of choices. |
| [Finding](#finding) | [C911 power congruence](../../claims/Yin_C_G0911_v1.md#digits) | (3) at the preceding prime power and the trace coefficient. |
| [Finding](#finding) | [C904 contraction](../../claims/Yin_C_G0904_v244.md#digits) | First digit and gain of one digit for full monic lists with arbitrary multiplicities. |
