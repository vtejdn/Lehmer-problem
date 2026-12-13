---
author: Yin
---

# Independent review of the two-stabilizer height bound and the selected path

<a id="finding"></a>
## Whole-proof finding

At 2026-12-13T10:44 UTC I completed the independent mathematical examination for Yin of [C930 v10](../../claims/Yin_C_G0930_v10.md#statement), lines 5–233, file SHA-256 `7C1666D27CB46E702A00056CF36EDC0389FF8FD209076CE3CDCF7F27E5B2854B`.
I was outside proof development and received the fixed candidate and the review questions without proposer discussion.
I formed my findings from the statement, argument, mathematical inputs and cited methods before consulting the earlier dependency findings below.

**I recommend acceptance of the proposition, the path example and the stated qualifications at their exact scopes.**
I found no mathematical gap or unresolved source premise at those scopes.
The proposition gives a uniform height bound \(d^{1/2+o(1)}\) for integral columns spanning each old invariant kernel over \(F\), and \(\mathcal D_+/r=o(d)\) on the subsequence with \(r>0\).
The independence assumption concerns the distinct old lines separately in each available width and sign.
The counterexample concerns selected rows with a fixed alphabet and full proper projections.
This finding makes no adoption or completion decision.

### Hypotheses and actual orbit (lines 10–30)

I used [v6, data](../../claims/Yin_C_G0930_v6.md#data) and [strata](../../claims/Yin_C_G0930_v6.md#strata) with \(0<\mu\to0\) the total logarithmic measure, \(d=2g=2ub\to\infty\), \(u\ll\log^{212}(3d)\), fixed integral \(K\ge2\), \(j=K-1\) and eventually \(b>K^2\).
Both matrices contain the full Galois orbit, the second starting from the common power \(x^m\) with \(1\le |m|\le M\) and \(M\mu=o(d)\).
Here \(P\) is the induced group on blocks.
Arbitrary \(P\) means no further group size or alternating subgroup hypothesis on this image.
The supported actions within each block are retained, and the parity kernel \(D\) over the identity permutation must contain \(D_{\rm ev}=\{d_0\in\mathbb F_2^u:\sum_p(d_0)_p=0\}\).
The comparisons at line 11 concern the rank tests of v7 and the alternating-group arguments of v8.
The separate signed \(K=2\) range of v8 already allows arbitrary \(P\).

I checked the following facts behind the [record and action input](../../claims/Yin_C_G0930_v1.md#action).
At bounded degree and bounded measure, coefficient bounds give finiteness.
Strict first attainment forces a positive-measure irreducible factor to have full degree, and below multiplicative measure two the nonzero endpoint coefficients have modulus one.
A zero root would lower degree.
Thus the records eventually give monic irreducible units and are reciprocal by [Smy71, p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions), since \(e^\mu\) tends to one and the roots are nontorsion.
For a torsion-quotient class of size \(f\), its product is a root of unity times the \(f\)-th power of any member.
Different classes have distinct products even modulo torsion, so the product has degree \(d/f\) and height \(f\mu/d\).
This preserves the measure and forces \(f=1\) by strictness.
This verifies [C904 v82](../../claims/Yin_C_G0904_v82.md#records) directly by [C345 v264](../../claims/Yin_C_G0345_v264.md#labels), without needing any broader claim about power fields.
Hence all reciprocal roots remain distinct under each allowed common power and none becomes \(\pm1\).

At the fixed measure ceiling one, representatives of different inverse pairs are independent since their equal positive heights force equal absolute exponents in any two-term power relation.
Within a block their joint absolute degree is at most \(\min(d^2,2db)\).
The product exponent in [AD99, Theorem 1.6](../literature/AD99/Yin_U001.md#ad99-u001) is \(2(3(3!)^2-2)=212\), giving the stated block count by [v264](../../claims/Yin_C_G0345_v264.md#block).
The reviewed [primitive alternatives](../../claims/Yin_C_G0345_v268.md#statement) and [classical exclusion](../../claims/Yin_C_G0345_v269.md#statement) apply at this same uncompressed degree and leave natural alternating or symmetric actions on the minimal blocks.
In [v270](../../claims/Yin_C_G0345_v270.md#partition) the block kernel projects normally with index at most \(u!<b!/2\), so its commutator projects onto each \(A_b\).
Linked diagonal factors would give a block of equal point stabilizers of size between two and \(u\), contrary to the same size bound.
Thus these factors act independently.

In [v274](../../claims/Yin_C_G0345_v274.md#cycles) a fourth power of a lift of a supported three-cycle fixes outside roots and has sign product one on its triple.
A nonconstant sign in the kernel on inverse pairs within a block gives a double flip by a commutator, and conjugation supplies all local even flips, allowing pure cycles.
Otherwise the supported lifts are unique since kernel signs are constant per block.
The square of the product of the supported lifts of \((1\,2\,i)\) and \((1\,2\,l)\) for distinct \(i,l\ge3\) has support at most four and is trivial, forcing agreement of the signs on \(1\to2\).
This gives the transported canonical halves.
In either case a coset of the supported product supplies a complete layer because entrywise automorphisms and common powering commute with slot permutations and inversions.
I use only the transport of coefficient data in [C904 v107](../../claims/Yin_C_G0904_v107.md#intersection).
A finite normal extension containing the roots and their square roots suffices.
Neither the tower intersection nor a bound on the degree of that extension enters.

### Local coordinates and signs (lines 15–24, 35–43 and 60–85)

In an oriented half, \(e_a(y^{-1})=e_{b-a}(y)/e_b(y)\).
Padding with \(e_0\) to degree \(t\) makes the scalar \(e_b^{-t}\) common to every reversed monomial.
A two-element reversal orbit gives sum and difference columns of determinant \(\pm2\), and a fixed monomial contributes only to the positive part.
For \(t>0\) proportionality to the reversed monomial vector would already imply proportionality of the coefficient vectors, by the coordinates \(e_0^t,e_0^{t-1}e_a\) and \(e_b\ne0\).
That would identify disjoint halves.
Thus both sign parts are nonzero.

For a signed block choose \(\rho_\ell^2=x_\ell\).
By [v4, evaluation](../../claims/Yin_C_G0930_v4.md#evaluation),
\[
 U_i=\prod_{\ell\in B_i}(\rho_\ell+\rho_\ell^{-1}),\qquad
 V_i=\prod_{\ell\in B_i}(\rho_\ell-\rho_\ell^{-1}).
\]
They are nonzero and square to \(F_i(-1)\) and \((-1)^bF_i(1)\), respectively.
The paired coefficients through index \(b-2\) come from [v4, invariants](../../claims/Yin_C_G0930_v4.md#invariants) with the alternating coefficient signs and the leading one.
Reciprocity leaves two middle unknowns.
In \(F_i(1)\) and \((-1)^bF_i(-1)\) their coefficient rows are \((2,1),(-2,1)\), of determinant four, as required by [v7](../../claims/Yin_C_G0930_v7.md#coordinates).
These identities hold also at \(|m|=1\), without using the escape argument.

I checked [v8 (1)](../../claims/Yin_C_G0930_v8.md#signed) in both directions before evaluation.
For \(t=2q>0\) the residual factors after extracting squares of \(U,V\) are \(1,UV\), leaving at most \(q,q-1\) paired factors.
For \(t=2q+1\) they are \(U,V\), leaving at most \(q\) paired factors in either part.
This follows by expanding \(S_\pm=(U\pm V)/2\) and using spin degree congruent to \(t\) modulo two.
The leading one pads each list, so its tensor powers are nonzero and the indicated columns span even with repetitions.
Conversely \(4^q\) clears the two endpoint substitutions throughout each width for both signs together.
Each cleared coefficient uses total absolute coefficient weight \(O(b)\), so fixed \(K\) gives log length and log column sum \(O_K(\log(3b))\) per block.
At \(t=0\) there is just the positive constant in either model.

Inversion of a transported square root fixes its sum and negates its difference with its inverse.
Changing root lifts multiplies \(U,V\) by the same sign, hence all columns of the width by a common sign.
The same reasoning starts with \(\rho_\ell^m\) for either sign of \(m\).
Thus the automorphism realizing a given permutation carries each selected line to the indicated line, up to scalar on its vector.
Applying its inverse gives equivalence in both directions, so \(P\) acts on each separate set of line classes even when the partitions differ.

With source bits \(\delta\), composition satisfies
\(\delta_p(\sigma\tau)=\delta_p(\tau)+\delta_{\pi_\tau(p)}(\sigma)\) modulo two.
Right composition therefore fills a translate of \(D\) above each \(\pi\).
After removing common row scalars, averaging against a character of \(D\) kills precisely the other characters by cancellation.
This splits the equations over \(F\) without dividing integral columns by \(|D|\).
Since \(D^\perp\subseteq\langle\mathbf1\rangle\), a nonempty class has one mask or two complements, the latter possible only at full support.
This includes \(u=1\).
For a pair, solving the two-term equation for \(X\) gives the sign \(-(-1)^{(e+(1-e))\cdot\delta}\) in (1), independent of the lift.
The row scalars cancel, including the homogenizing unit and the common clearing factor.
No section of the group projection is required.

### Interpolation, cosets and consistency (lines 45–96)

For \(l\) distinct lines write the representative matrix, after reordering columns, as \((T,W)\) with \(T\) an invertible \(l\times l\) minor.
The proposed change is
\[
 Q=\begin{pmatrix}
 \operatorname{adj}T&-\operatorname{adj}(T)W\\
 0&(\det T)I
 \end{pmatrix},
 \qquad (T,W)Q=(\det T)(I,0).
\]
It is integral and invertible over \(F\).
A row proportional by \(c_i\ne0\) to a representative therefore gives \(\alpha_i=c_i\det T\ne0\).
This is integral by evaluation, even when \(c_i\) is nonintegral.
The calculation includes \(l=1\) and an empty \(W\).
Repeated lines cause no further rank requirement.
A dependence among distinct representatives would persist under every column map and prevent their isolation as nonzero multiples of different coordinate rows.

In each tensor, any coordinate with a vanishing local factor is free.
For one mask each row on the rest has exactly one nonzero entry, forcing the occupied variables to zero and leaving the others free.
For two masks the two coordinate sets remain disjoint even if their label partitions coincide.
For the first tuple \(\tau\) at the identity, the tuple at \(\pi\) is \(\pi\tau\), with the slot and its list fixed and the label acted on.
Thus \(\pi\tau=\pi'\tau\) exactly when \(\pi^{-1}\pi'\in A\), and similarly for \(B\).
The vertices are left cosets \(\pi A,\pi B\).
All \(\pi\in P\) occur, with edge ratio the relative sign above times the product of second over first \(\alpha\)'s.
One must retain parallel edges, including when \(A=B\).

Moving between incident edges amounts to right multiplication by an element of \(A\) or \(B\).
Conversely each such multiplication is an allowed move, so the component indices are exactly \(\pi_0J\), \(J=\langle A,B\rangle\).
All edge factors are nonzero.
A zero propagates throughout the component, and one nonzero initial value determines every other value by products of the factors or their inverses.
A nonzero assignment exists precisely if each closed walk has multiplier one, including walks of length two on parallel edges.
This proves the zero or one dimension assertion over \(F\).
For a consistent component normalization to \(X(\pi_0A)=1\) is legitimate.
A sign obstruction can kill a component even if its image modulo torsion is consistent.

### Right averages and the constants in (2)–(3) (lines 98–155)

For this actual solution pass to \(V=(F^\times/\mu(F))\otimes_{\mathbb Z}\mathbb Q\).
The sign disappears and the label at slot \(p\) is \(\pi_0(g(p))\), giving the stated \(L\).
Since \(x(ga)=x(g)\) and \(y(gb')=y(g)\) for \(a\in A,b'\in B\),
\[
 (2I-P_A-P_B)x=(I-P_B)x=(I-P_B)(x-y)=(I-P_B)L.
\]
On \(J\) each right average is idempotent and self-adjoint by inversion of the averaging elements.
For a scalar function \(f\) the quadratic form is \(\|(I-P_A)f\|_2^2+\|(I-P_B)f\|_2^2\).
It vanishes exactly for functions fixed by both right actions, hence by all of \(J\), which are the constants.
This needs no commutativity and applies coordinatewise on the finite rational span of the values being compared.

For fixed \(i\),
\[
 (P_A\Phi_i z)(g)=\frac{1}{|A|}\sum_{a\in A}z_{a^{-1}g^{-1}(i)}
                 =(\bar A z)_{g^{-1}(i)}.
\]
The orbit fibers have equal size, giving the uniform average, and the same identity holds for \(B\).
Also \((\Phi_i e_p)(g)=\mathbf1_{g(p)=i}\).
These two identities give precisely the right side of (2) from the sum in lines 146–150.

The label averages are symmetric stochastic projections.
With \(w_{il}=\bar A_{il}+\bar B_{il}\), expansion gives \(z^{\mathsf T}Hz=\sum_{i<l}w_{il}(z_i-z_l)^2\) without an extra factor of two.
A positive off-diagonal entry joins two labels in one \(A\)- or \(B\)-orbit and is at least \(1/u\).
Products of these moves give exactly the \(J\)-orbits.
Thus the kernel here consists of constants on each orbit separately.
The vector \(f_p=(I-\bar B)e_p\) is orthogonal to that kernel and has squared norm \(1-1/|Bp|\le1\).
The orbit-sum constraints select a unique solution, rational since the constrained system is rational.

On each label orbit the zero sum bounds the absolute value of every entry by the range there.
A simple path from a minimum to a maximum has at most \(u-1\) edges.
Weighted Cauchy–Schwarz bounds the squared range by \(u(u-1)z^{\mathsf T}Hz\), with zero range on a singleton.
Consequently
\[
 \|z_p\|_2^2\le u^3 z_p^{\mathsf T}Hz_p
 =u^3 z_p^{\mathsf T}f_p\le u^3\|z_p\|_2.
\]
This gives \(\|z_p\|_\infty\le u^3\), also for a zero solution.
In particular no transitivity of \(J\) on labels is needed.

The constructed solution of (2) differs from \(x\) by one constant on \(J\).
Since \(x(1)=0\), the coefficient for \([\gamma_{p,\pi_0(i)}]\) after normalization is
\(z_p(g^{-1}(i))-z_p(i)\), bounded by \(2u^3\) in absolute value.
For \(y\) subtract \(\mathbf1_{g(p)=i}\), giving \(H_*=2u^3+1\).
These are coefficients indexed by pairs even if the classes have relations.
Neither linear independence of those classes nor lifting a solution of (2) back to (1) is assumed.

### Clearing and uniform height (lines 45–58 and 157–184)

Reindexing by \(\pi_0(i)\) still uses just the \(u^2\) indexed ratios.
For a nonzero component coordinate \(w\) let \(n>0\) clear the denominators of its coefficients \(q_{p,i}\).
The quotient by roots of unity is torsion-free since \(z^a\) torsion for \(a>0\) implies \(z\) torsion.
Its map to the rationalization is injective, as localization kills only classes killed by a nonzero integer.
Hence with exactly the proposed \(C\),
\[
 (Cw)^n=\xi\prod_{p,i}
 a_{p,i}^{\,n(H_*+q_{p,i})}b_{p,i}^{\,n(H_*-q_{p,i})},
 \qquad \xi\in\mu(F).
\]
All exponents are integers in \([0,2nH_*]\).
This proves nonnegative valuations of \(Cw\) and gives the displayed archimedean estimate after dividing by \(n\), since every conjugate of \(\xi\) has modulus one.
The integer \(n\) may vary with the coordinate.
The multiplier and the bound hold simultaneously on the component.
Zero extension preserves both.

Here is my check of the order of the maximum and the mean.
At each embedding let \(T_\iota\) be the maximum of one and the moduli of all old local entries in the presentations, including clearing.
In [v5, heights](../../claims/Yin_C_G0930_v5.md#heights) the divided derivative rows of order \(a\) at a circle maximum cost at most \(\sqrt{n+k}\binom{n+k-1}{a}\), with \(n=b\) or \(2b\).
The determinant retains the square root of the discriminant until averaging, when its mean log is nonnegative by integrality and distinctness.
For \(k=\lceil n/\sqrt b\rceil\), \((n+k)/k\le\sqrt b+1\) and \(k-1\le2\sqrt b\).
The mean block log maximum is therefore \(O(\sqrt b(\log(3b)+\mathbb E_\iota m_{\ell B,\iota}))\).
Coefficients are bounded by that circle maximum in modulus and spin products by its square root.
Summing nonnegative log bounds over at most \(2u\) old choices per position, using total mean measure at most \(\mu\) per layer, gives
\(\mathbb E_\iota\log T_\iota\ll_K u^2\sqrt b\log(3b)=d^{1/2+o(1)}\).
This uses the local calculation in [v6](../../claims/Yin_C_G0930_v6.md#heights), so it needs no lower bound for other tensor factors.

The entries of \(Q\) and the nonzero evaluations are bounded by \(l!T_\iota^l\) by cofactor expansion.
Thus a common log bound is \(L_\iota=\log(u!)+u\log T_\iota\).
The simultaneous log bound on the cleared column is at most \(4H_*u^2 L_\iota\).
Tensor changes contribute at most \(uL_\iota\) more, with log length and the original presentation cost \(O_K(u\log(3b))\) for the matrix products.
These losses preserve \(d^{1/2+o(1)}\) since \(u^{O(1)}=d^{o(1)}\).
Free coordinates obey the same bound.
No product over vertices or choice of a different scale at each embedding is involved.

### Return to the quotient (lines 27–28 and 181–184)

Let \(R\) denote the common integral presentation matrix before the square column changes.
The reverse polynomial identities show full row rank, so \(R\big(\ker_F(A_{\mathbf t}R)\big)=\ker_F A_{\mathbf t}\).
Indeed every \(z\in\ker_F A_{\mathbf t}\) has a preimage \(w\) under \(R\), and \(A_{\mathbf t}Rw=A_{\mathbf t}z=0\).
Conversely \(A_{\mathbf t}Rw=0\) gives \(Rw\in\ker_F A_{\mathbf t}\).
The block diagonal tensor changes are invertible over \(F\).
Mapping the component and free columns forward through these changes and \(R\) therefore gives an integral spanning family over \(F\) in the original invariant coordinates.
There is no claim of an integral basis or of the same height after expanding the entire box into monomials.

I checked the [v6 small-column implication](../../claims/Yin_C_G0930_v6.md#mixed) for these columns.
Each product in the common integral basis of [v4](../../claims/Yin_C_G0930_v4.md#basis) has a unique leading chamber monomial of coefficient one and respects the centered parity in the signed case.
The paired substitution is triangular with diagonal one, and centering scales actual rows by units.
Interpolation on distinct tuples gives independence of the unrestricted basis evaluations, and odd signed slack permits a nonzero spin factor.
For every width \(h+1\le K\), paired-letter cancellation applies since \(b>(h+1)^2\), with each even inversion mask fixed.
Thus the block matrices of [v5 (3)](../../claims/Yin_C_G0930_v5.md#factor) have full column rank at every cost prefix.
Their tensor products isolate each copy within each layer over \(F\).
Intersection with integral columns in the unimodular basis preserves the simultaneous old equations.
The resulting field dimensions are
\[
 k_{\mathbf t}=\dim_F B_{\mathbf t}(\ker_F A_{\mathbf t}),
 \qquad r=\sum_{\mathbf t} n_{\mathbf t}k_{\mathbf t}.
\]

For each \(k=k_{\mathbf t}>0\) choose \(k\) columns from the spanning family with independent images and \(k\) actual powered rows giving an invertible evaluation before taking places.
With invariant length \(L\), the log determinant costs the sum of the \(k\) row and \(k\) column heights plus at most \(k\log L+(k/2)\log k\), by extracting their separate maxima and applying Hadamard.
The column heights use \(\mathbb E_\iota\log\max(1,\|\iota z\|_\infty)\) with conjugate embeddings counted separately.
Each preselected powered row costs \(o(d)\) uniformly by the same finite circle estimate with \(k_B=\lceil\tau n_B\rceil\).
After division by \(d\) the bound is
\(O_K((u\log(3b)+M\mu)/(\tau d)+\tau\log(2e/\tau))\)
for fixed \(0<\tau<1\) and sufficiently large \(d\).
Take the upper limit first and then let \(\tau\) decrease to zero.
There is no maximum over a growing powered list inside this mean.
Since \(k\le L\), the determinant charge is \(k\,o(d)\).

At a finite place localizing the saturated kernel commutes with solving the old equations by clearing denominators outside the prime.
Local diagonalization survives finite extension, and the weights with \(\nu_v(p)=1\) give \(w_v\nu_v=f_v\operatorname{ord}_v/[F:\mathbb Q]\) for residue degree \(f_v\).
Thus the product formula gives exactly the normalized charge on each nonzero integral determinant.
For [v5 (6)](../../claims/Yin_C_G0930_v5.md#pivots) the raw evaluation at width \(a=h+1\) factors integrally through the cost prefix, so its maximal-minor ideal lies inside the prefix ideal.
At \(h=0\) the pivot is a unit.
At \(h>0\) the pure even rows give [v1 (4)–(6)](../../claims/Yin_C_G0930_v1.md#minor) with deficit fraction at most
\((b+1)^{a-1}\exp(-b^{3/5}/(2a))\)
and mean log entry maximum at most \(2h\sum_{i\in B}h_{\rm abs}(y_{\ell i})\) even allowing inversions.
The deficit absorbs \(b\log a\), and the ratio of prefix rank to the exact cost count tends to one by v4.
Nonnegative pivot valuations therefore give the exact-cost bound.

In [v6, assembly](../../claims/Yin_C_G0930_v6.md#assembly) the powered triangular row operations precede row selection.
A later tuple has a zero against an earlier column tuple at their first differing block.
Each invariant determinant occurs \(n_{\mathbf t}\) times and each selected layer's block pivot of cost \(h_B\) occurs \(n_{\mathbf t}/n_{B,h_B}\) times.
The exact-cost bound cancels the latter denominator.
Since the sum of the powered representative heights is \(|m|\mu/2\), the total pivot cost is \(O_K(r(u\log(3b)+M\mu))=r\,o(d)\).
By multilinearity the constructed determinant belongs to the localized ideal, so its valuation bounds the ideal valuation from above even over two.
This proves the claimed consequence without a lower bound on \(r\) beyond positivity or any powered line rank assumption.
For \(m=1\) the gain is zero.
For \(m=-1\) no escape or distinctness between the two orbits is required.

### The selected path and the remaining problem (lines 186–233)

Put \(n=2^s\).
The reflected construction lists the two disjoint prefix classes once each and joins them at the same suffix.
On a directed step only the changing slot contributes a difference, \(e_a-2e_{1-a}\), with basis vectors in all other slots.
Permuting slots and swapping bits independently gives every directed cube edge from one such row.
The path uses just \(n-1\) of the \(sn\) directed edges.
Including the reverse of an edge would force both endpoint values to vanish, since the two equations have determinant \(-3\) in endpoint order.
The full orbit would therefore have zero kernel.

In path order the first \(n-1\) columns form a triangular minor with diagonal one.
The old rank is \(n-1\), and solving \(c_i=2c_{i+1}\) gives the primitive column with entries \(2^{n-1-i}\).
Since the last entry is one, \(ac\) is integral exactly when its scalar \(a\) is integral.
Even over a number field every nonzero such column has mean log sup norm at least \((n-1)\log 2\), by the nonnegative mean log modulus of that scalar.
If a proper set \(S\) of slots admitted a nonzero annihilator of the restricted factors, tensoring it with the whole omitted column space would inject a space of dimension \(2^{s-|S|}\ge2\) into this one-dimensional kernel.
This includes the empty set.
Hence every proper projection has full span.

The new row evaluates to \(2^{n-1}\) on the generator.
The gain is one, the ideal is exactly \((2^{n-1})\), and the normalized log content is \((n-1)\log 2\).
The chosen ceiling gives \(n\le d<n+2s\), so \(s=O(\log d)\) and the content is asymptotic to \(d\log 2\).
This is a scale comparison only.
The four raw local directions lie in dimension two, while each swap eigenspace is one-dimensional and every listed factor has both projections nonzero.
The selected equations lack closure under the swaps, so one cannot split them using the full orbit's characters.
The extra row is stipulated separately, with no strict-record powering construction.
The example refutes sufficiency of the alphabet and proper projections alone.

For signed \(K=2\), the supported masks are \(\mathbb F_2^S\) extended by zero.
Restriction to \(D\) has kernel \(D^\perp\cap\mathbb F_2^S\), so a nonempty class has \(2^{\dim(D^\perp\cap\mathbb F_2^S)}\) terms.
More than two are possible in the model exactly when this dimension is at least two, for example \(D=0,\ |S|\ge2\).
No realization by strict records is asserted.
Factoring out the common lift scalar and \(\prod_{p\in S}U_{\pi(p)}\) leaves the single lift's signs times the indicated products of \(V_i/U_i\).
In \(V_i/U_i\) each factor indexed by \(\ell\in B_i\) is \((\rho_\ell-\rho_\ell^{-1})/(\rho_\ell+\rho_\ell^{-1})=(x_\ell-1)/(x_\ell+1)\), also with \(\rho_\ell^m,x_\ell^m\) throughout.
No denominator vanishes.
The proof gives neither a general bound for these longer relations nor a conclusion for dependent distinct lines.
It leaves the first positive support problem in that range and the [unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract) open.

### Evidence, source completeness and limits

I matched the SHA-256 digests of the mathematical prefixes of C930 v1, v4, v5, v7 and v8 through lines 237, 227, 247, 175 and 205 with [R1696](Yin_R_G1696_v1.md#finding), [R1699](Yin_R_G1699_v1.md#finding), [R1700](Yin_R_G1700_v1.md#finding), [R1716](Yin_R_G1716_v1.md#finding) and [R1717](Yin_R_G1717_v1.md#finding), respectively.
The current v6 through line 250 matches the digest recorded by R1717.
Reversing only the clarifications at lines 78 and 236–237 in memory reproduced the digest in [R1715](Yin_R_G1715_v1.md#finding).
Its intended qualifications are explicit in the current text, namely absence of a nonzero determinant at zero gain and count one at zero basis cost.
I used this coverage at the checked interfaces only.
In particular the signed presentation is verified separately here, without assuming any whole-v8 assessment.
I compared the upstream scope with [R562 v264](Yin_R_G0562_v264.md#finding), [v268](Yin_R_G0562_v268.md#finding), [v269](Yin_R_G0562_v269.md#finding), [v270](Yin_R_G0562_v270.md#finding) and [v274](Yin_R_G0562_v274.md#finding), and the record and coefficient interfaces with [v1725](Yin_R_G0562_v1725.md#finding) and [v1756](Yin_R_G0562_v1756.md#finding).

I found the source identifications sufficient at the actual uses.
I checked [Diaconis and Stroock, Proposition 1 and proof, pp. 37–38](https://www2.stat.duke.edu/~scs/Courses/Stat376/Papers/ConvergeRates/DiaconisStroock91.pdf#page=3) for the weighted path and Cauchy–Schwarz method.
On each nonsingleton label orbit \((\bar A+\bar B)/2\) is irreducible and reversible for uniform measure, with \(H\) twice its normalized Laplacian.
The constants here follow from the direct range estimate.
I checked [Mütze, survey version 2, §3.1, p. 11](https://tmuetze.de/papers/survey.pdf#page=11) for exactly the empty-word and prefix-reversal recursion.
Neither attribution supplies an unproved estimate.

For the adjugate step I used the cofactor and determinant-cleared relation identified in R1717, [DLMF (1.3.3)–(1.3.5)](https://dlmf.nist.gov/1.3.i) and [Stacks, Lemma 10.15.6](https://stacks.math.columbia.edu/tag/080R), over the ring of integers.
The rationalization uses only the [torsion-free hull convention](../literature/DGB16/Yin_U001.md#pure-essential-hull).
I accept Smy71 and AD99 at the statement and application depth of the cited units and R1696, with [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) and [Xia24](../literature/Xia24/Yin_U001.md#almost) for conventions.
I retain R1699's limits on comparison formulas and use the local integral basis proof.
I used the identifications in R1696 for determinant bounds, R1700 for local diagonalization, minor expansion and confluence, and R1715 for sign averaging.
This review does not re-audit the underlying classification or external proofs, certify individual prescribed minors, cover later revisions or constitute proof-assistant verification or a completion review for [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C930 v10 statement](../../claims/Yin_C_G0930_v10.md#statement) | Both full orbits, either action, arbitrary induced block group, even parity inclusion, all separate old line hypotheses, every invariant stratum, integral heights and positive-rank consequence. |
| [Finding](#finding) | [Interpolation and cosets](../../claims/Yin_C_G0930_v10.md#lines) | Projective transport, representative minors, height maxima, character splitting, free variables, both stabilizers and the exact ratio in (1). |
| [Finding](#finding) | [Stabilizers](../../claims/Yin_C_G0930_v10.md#stabilizers) | Components, parallel edges, consistency over the field, normalization, torsion quotient, right averages, intertwining and (2)–(3). |
| [Finding](#finding) | [Label paths](../../claims/Yin_C_G0930_v10.md#paths) | Energy, orbits, rational solvability, singleton and zero cases, path length, coefficient bounds and restoration of the additive values. |
| [Finding](#finding) | [Clearing](../../claims/Yin_C_G0930_v10.md#integral) | Common multiplier, coordinate denominators, finite and infinite places, tensor height, spanning and return to the saturated quotient. |
| [Finding](#finding) | [Selected path](../../claims/Yin_C_G0930_v10.md#path) | Reflected list, signed orbit, tensor factors, full proper projections, primitive kernel, ranks, exact ideal, scaling and scope. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0930_v10.md#limits) | Dependence obstruction, supported character classes, signs, endpoint ratios, common powers and remaining problem. |
| [Finding](#finding) | [C930 v6 estimate](../../claims/Yin_C_G0930_v6.md#statement) | Alternative (2) in the weighted estimate for all positive gains. |
| [Finding](#finding) | [Full orbits](../../claims/Yin_C_G0930_v6.md#data) | Actual record sequence, growth, power range, field, full matrices and normalization. |
| [Finding](#finding) | [Strata](../../claims/Yin_C_G0930_v6.md#strata) | Unused widths, invariant matrices, old kernels, copy counts and field image ranks. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_G0930_v6.md#heights) | Old local and simultaneous maxima, powered row bound and order of limits. |
| [Finding](#finding) | [Presentation rule](../../claims/Yin_C_G0930_v6.md#presentation) | Common integral maps, field surjectivity, sizes and valuation direction. |
| [Finding](#finding) | [Characters](../../claims/Yin_C_G0930_v6.md#characters) | Source-bit law, both sign spaces, nonvanishing, scalars and field splitting. |
| [Finding](#finding) | [Small columns](../../claims/Yin_C_G0930_v6.md#mixed) | Isolation of copies and determinant estimate for a spanning kernel image. |
| [Finding](#finding) | [Assembly](../../claims/Yin_C_G0930_v6.md#assembly) | Triangular selection, local ideal inclusion, multiplicities and total pivot cost. |
| [Finding](#finding) | [C930 v7 setup](../../claims/Yin_C_G0930_v7.md#statement) | Paired polynomial and tensor definitions, rank tests for comparison only. |
| [Finding](#finding) | [Endpoints](../../claims/Yin_C_G0930_v7.md#coordinates) | Two spin products, signs, middle coefficients and clearing four, independently valid also at unit absolute power. |
| [Finding](#finding) | [C930 v8 scope](../../claims/Yin_C_G0930_v8.md#statement) | Comparison of ranges only, including the separate signed binary case. |
| [Finding](#finding) | [Signed presentation](../../claims/Yin_C_G0930_v8.md#signed) | Formula (1) at every width, both substitutions, signs, clearing, dimensions and column sums. |
| [Finding](#finding) | [C904 v107](../../claims/Yin_C_G0904_v107.md#intersection) | Transport of paired block and canonical half coefficients only. |
| [Finding](#finding) | [C930 v5 layers](../../claims/Yin_C_G0930_v5.md#layers) | Complete supported layers for the actual two orbits. |
| [Finding](#finding) | [Quotient](../../claims/Yin_C_G0930_v5.md#quotient) | Saturation, arbitrary old rank, localization and extension. |
| [Finding](#finding) | [Layer factorization](../../claims/Yin_C_G0930_v5.md#factor) | Invariant lengths, full column rank and separation of the copies. |
| [Finding](#finding) | [Circle estimate](../../claims/Yin_C_G0930_v5.md#heights) | Discriminant mean, coefficient and spin bounds, both smoothing choices. |
| [Finding](#finding) | [Prefix pivots](../../claims/Yin_C_G0930_v5.md#pivots) | Exact-cost estimate (6), prefix ideal direction and zero cost. |
| [Finding](#finding) | [Triangular minor](../../claims/Yin_C_G0930_v5.md#assembly) | Local row operations, tensor order and pivot repetitions as used by v6. |
| [Finding](#finding) | [C930 v4 ranks](../../claims/Yin_C_G0930_v4.md#statement) | Cumulative rank and exact cost counts through fixed width in both models. |
| [Finding](#finding) | [Integral basis](../../claims/Yin_C_G0930_v4.md#basis) | Triangularity, centered parity, cost filtration and integral inverse. |
| [Finding](#finding) | [Spin evaluation](../../claims/Yin_C_G0930_v4.md#evaluation) | Coherent lifts, nonvanishing, interpolation and rank. |
| [Finding](#finding) | [Even restriction](../../claims/Yin_C_G0930_v4.md#restriction) | Fixed inversion masks and characteristic-zero span. |
| [Finding](#finding) | [Paired coefficients](../../claims/Yin_C_G0930_v4.md#invariants) | Triangular substitution through index \(b-2\). |
| [Finding](#finding) | [C930 v1 data](../../claims/Yin_C_G0930_v1.md#data) | Actual reciprocal units, representatives, width and measure. |
| [Finding](#finding) | [Places](../../claims/Yin_C_G0930_v1.md#places) | Prime weights, embeddings and field extension. |
| [Finding](#finding) | [Actions](../../claims/Yin_C_G0930_v1.md#action) | Supported permutations and orientations within blocks. |
| [Finding](#finding) | [Parity](../../claims/Yin_C_G0930_v1.md#parity) | Even span and fixed clearing at every prefix width. |
| [Finding](#finding) | [Block minor](../../claims/Yin_C_G0930_v1.md#minor) | Finite (4)–(6) applied to a single block with all pure even rows. |
| [Finding](#finding) | [C901 v163](../../claims/Yin_C_G0901_v163.md#rows) | Strict first attainment, irreducible unit reduction and reciprocity. |
| [Finding](#finding) | [C904 v82](../../claims/Yin_C_G0904_v82.md#records) | Absence of torsion quotients at the original degree. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Class product, height scaling and pair independence. |
| [Finding](#finding) | [Block size](../../claims/Yin_C_G0345_v264.md#block) | Two-label degree and exponent 212. |
| [Finding](#finding) | [C345 v268](../../claims/Yin_C_G0345_v268.md#statement) | Reviewed primitive alternatives on minimal blocks at a fixed ceiling. |
| [Finding](#finding) | [C345 v269](../../claims/Yin_C_G0345_v269.md#statement) | Reviewed exclusion of the classical alternative at this same scope. |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#partition) | Independent supported factors on the inverse pairs. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#cycles) | Local even inversions or canonical halves and their transport. |
| [Finding](#finding) | [C345 v73](../../claims/Yin_C_G0345_v73.md#determinant) | Divided derivatives and confluence before averaging the discriminant. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Reciprocity under the strict multiplicative threshold. |
| [Finding](#finding) | [AD99](../literature/AD99/Yin_U001.md#ad99-u001) | Theorem 1.6 for two independent representatives. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Unit height and total logarithmic measure. |
| [Finding](#finding) | [Xia24](../literature/Xia24/Yin_U001.md#almost) | Normalized absolute values only. |
| [Finding](#finding) | [DGB16](../literature/DGB16/Yin_U001.md#pure-essential-hull) | Torsion-free rationalization convention only. |
