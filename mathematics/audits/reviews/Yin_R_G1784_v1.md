---
author: Yin
---
# Independent review of ordinary jets on the special linear group in Yin_C_G0928_v23

<a id="finding"></a>
## Whole-proof finding

**The proof establishes (4) under (1)–(3), including the finite-invariance variant at length two.**
The example at greater lengths disproves the implication to (2) within the degree bound.
It leaves the count with only finite invariance open there.
I found no mathematical gap or unresolved premise and support adoption of this exact argument at the scope below.
The source checks and an outstanding bibliographic item are recorded separately.
This finding makes no Claim or Task decision.

At `2026-12-13T14:11` UTC I reached this finding for Sheng Yin as an independent Codex reviewer outside proof development, with no proposer discussion.
I inspected all 302 lines of the [fixed candidate](../../claims/Yin_C_G0928_v23.md#statement), SHA-256 `D0CBD6B5969C95762E276F11F4FEEB4AC8CA216F188AF358CC4178E1714AF70A`.
I first checked the argument, the actual mathematical inputs and the two cited original passages before consulting prior findings.
I then compared the relevant decisions, the [Ope26l unit](../literature/Ope26l/Yin_U001.md#ope26l-u001) and the coverage in [R1674](Yin_R_G1674_v1.md#finding), [R1671](Yin_R_G1671_v1.md#finding), [R1679](Yin_R_G1679_v1.md#finding) and [R1781](Yin_R_G1781_v1.md#finding).
The first 357, 269, 508 and 290 lines of v4, v11, v12 and v20 respectively reproduce the reviewed hashes.
I also compared the relevant references in [R1682](Yin_R_G1682_v1.md#finding) and [R1783](Yin_R_G1783_v1.md#finding) for the 481-line v19 and 229-line v22 proof texts at their reviewed hashes.
A subsequent heading change on line 223 of v22 and the appended decision leave the inspected action unchanged.
No earlier verdict supplies a missing step.
This is a mathematical proof review without proof-assistant verification.

### Data and scalar conventions

Fix \(n,s\ge2,\ f=n^2,\ C\ge1,\ 0<\rho,\zeta\le1\) and positive integers \(a\le r\) and \(T\) as in (1).
The [v20 data through (1)](../../claims/Yin_C_G0928_v20.md#data) give finite ordered labels with finite nonempty menus of nonzero integral \(r\times a\) matrices.
Each \(D_j\) concatenates the blocks \(S_j-S_{j,l}\) for \(l\ne1\), where \(S_j=S_{j,1}\).
All data including \(Z_j\in SL_n(\mathbb Z)\) and heights precede the primes.
At each prime \(p\) put \(P=p^{s-1}\) and \(K=\overline{\mathbb F}_p\).
The probes and differences reduce in \(\mathbb F_p\), whereas the labels use the integer map into \(W_s(\mathbb F_p)\), preserving determinant one.
The index tests all scalar entries of \(GD_j\) on the prefix including \(i\), with vanishing through weight \(\lfloor\rho TP\rfloor\) in the ambient Witt increments.
The target asks only for rank \(a\) of the product \(G(\widehat Z_i)S_i\).
The number of rows of \(G\) need not be specified.
The same \(G\) serves that prefix at that prime, and the unbounded sets of primes may differ with \(i\).

In [v4](../../claims/Yin_C_G0928_v4.md#witt), \(w_u-\phi(w_{u-1})=p^u X_u\) for \(u\ge1\) and the slotwise power substitution \(\phi\).
Raising a congruence modulo \(p^b\), \(b\ge1\), to the \(p\)-th power gains one power of \(p\).
Thus the earlier ghost terms have the precision needed for integral recursion, with weights \(p^u\) for addition and negation and \(p^u\) in each factor for multiplication.
Ghost identities over the torsion-free polynomial ring give \([x][y]=[xy]\) before reduction.
The ghost difference between \(pX\) and the shifted slotwise powers is \(p^{u+1}X_u\), so induction gives equality of the slots modulo \(p\).
This gives order \(p^s\) for the unit and the integer identification by cardinality.
For a change first supported at \(u>0\), the product ghost divided by \(p^u\) gives the multiplier \(c^{p^u}\) modulo \(p\) for a factor of base \(c\).
Two such changes have zero product through \(u\), and addition of a change at that level is ordinary.
Only this [v12 slot law](../../claims/Yin_C_G0928_v12.md#lift) is needed from the lifting argument.

### Degree on the base

If two lifts have the same base in the group, their quotient on the left has base \(I\).
The Witt determinant of the entrywise representatives has base one, so each new slot of its inverse has coefficient one in the product equation.
Correcting the last column therefore gives a polynomial section over \(\mathbb F_p\).
Composing and reducing modulo \(F=\det X_0-1\) preserves the values on the group.
Division by the monic diagonal leading term terminates without increasing degree, since all replacement terms have degree at most \(n\).
The top form of a nonzero reduced entry has no monomial divisible by that product and hence cannot be a multiple of \(\det X_0\).

The minimum and maximum degrees in any row or column add under products in the polynomial domain.
A factorization of the determinant must therefore partition the rows and columns between the two factors.
Two nonconstant factors would omit a cross entry that occurs in a permutation monomial, even in characteristic two.
This verifies irreducibility.
On the open set where the last diagonal cofactor is nonzero, solving for the last diagonal entry gives rank exactly \(n-1\).
Vanishing of the top form on this set would give zero after that substitution in the fraction field, by clearing denominators and multiplying by the cofactor over the infinite field \(K\).
The determinant is prime and divides no nonzero polynomial in the other variables alone, so it would divide the top form.

Choose a rank-\((n-1)\) matrix \(A\) where that form is nonzero.
Scaling the unused column and row separately makes both factors in the displayed decomposition of \(A\) special linear.
On the lifted curve the diagonal representatives multiply to one, and multiplication by constant matrices and addition preserve the upper bound \(p^u\) on exponents in slot \(u\) by the weight laws.
Thus \(G\) has Laurent exponents at most \(CTP\).
For a reduced entry of degree \(m\), replacing any occurrence of \(tA\) by \(t^{1-n}A'\) lowers the exponent by \(n\).
The coefficient at \(t^m\) is exactly the top form at \(A\), also for a nonzero constant.
Equality on all of \(K^\times\) gives Laurent polynomial equality and proves (5).
No degree bound for the section itself is required.

### From ambient Witt increments to ordinary coefficients

Each rank-one direction has trace zero, so the determinant of its elementary factor is one by column multilinearity over any commutative ring.
The diagonal parts \(E_{bb}-E_{nn}\) span the trace-zero diagonal subspace independently, and the remaining units span the off-diagonal subspace.
Adjoining \(E_{nn}\) gives a basis even if \(p\mid n\).
After left multiplication by \(z_j^{-1}\) this is exactly the differential of the chart.
Solving successively by homogeneous degree gives the inverse over \(\mathbb F_p\), and the last column scaling gives \(F(\Phi_j)=v\) exactly.

At \(v=0\) the chart lifts by Witt ring operations with integer constants.
Subtracting the constant matrix in the Witt ring leaves products with at least one factor \([Y_b]\).
Separate homogeneity in that factor forces ordinary order at least \(p^u\) at level \(u\), and sums preserve this minimum.
An increment monomial thus acquires at least its weight in ordinary order.
Equality with the base description for every geometric \(Y\) is a polynomial identity by infinitude.
This proves (6) without taking ordinary differences of Witt slots.
In chart coordinates the terms containing \(v\) are divisible by \(v\) and the remaining series has order greater than \(\rho TP\).
The inverse preserves this lower bound and sends \(v\) to \(F(z_j+W)\), giving (7) with \(Q_j\) over \(\mathbb F_p\).
Restriction to \(v=0\) proves the converse.

The expansion (8) takes place before passing to the hypersurface.
Writing exponents uniquely as \(I+P\alpha\) bounds the extracted degree by
\[
  \left\lfloor\frac{CTP+n(P-1)}{P}\right\rfloor\le\lfloor CT\rfloor+n .
\]
Translation of \(X_0^I\) gives the displayed binomial coefficients with \(\gamma\le I\) componentwise and diagonal one.
The scalars, \(z_j\) and \(D_j\) are fixed by the \(P\)-th power map.
The same separation works for formal series, since every coefficient in \(\mathbb F_p\) has a unique \(P\)-th root.
Multiplication by \(F^{P-1}\) cannot lower the error order and turns the main factor \(F\) into \(F^P\).
For \(h=\lfloor\rho T/2\rfloor\), every coefficient needed has degree at most
\[
 hP+f(P-1)\le (\rho T/2+\rho T/4)P\le \rho TP.
\]
Comparison at each \(\gamma+P\alpha\), \(|\alpha|\le h\), therefore identifies the coefficients through \(h\) of \(C_{j,\gamma}D_j\) and \(F(z_j+W)Q_{j,\gamma}\).
Injectivity is used on field coefficients, avoiding any injectivity assumption on a truncated ring.
The triangular change is invertible in any order refining the componentwise order.
Substitution of \(W=z_jU(Y)-z_j\) kills \(F(z_j+W)\) and cannot lower the error order, giving all the asserted prefix jets for \(B_I D_j\).

Invertibility supplies a nonzero cofactor \(c\) at \(z_i\).
Along its coordinate \(b\), the determinant equation is exactly \(cW_b\).
Only the constant value of \(g\) contributes at \(W_b^{P-1}\), with scalar \(c^{P-1}=1\) since \(c\in\mathbb F_p^\times\).
On the right the unique contribution is \(C_{i,(P-1)e_b}(0)^{(P)}\).
Its rows are combinations of the stacked \(B_I(z_i)\) rows, and \(g(z_i)=G(\widehat Z_i)\).
Multiplication by \(S_i\) gives rank at least \(a\), hence exactly \(a\) by the column count.

### Rank gains and heights

Put \(d=f-1\), \(N=\lfloor CT\rfloor+n+h\) and \(J=\binom{h+d}{d}\).
The monomials through degree \(N\) that avoid divisibility by the diagonal product span the restrictions over \(\mathbb Q\) and \(\mathbb F_p\) by the same division.
Counting those omitting one specified diagonal variable and then taking the union gives
\[
 \binom{N+d}{d}\le Q\le n\binom{N+d}{d}.
\]
The ambient count \(\binom{N+f}{f}\) exceeds or equals \(Q(N+f)/(nf)\), explaining the growing loss for fixed \(n\) as \(N\) increases.

On any ordered sublist let \(A_i\) stack the difference tests through \(i\) on the \(rQ\) scalar coordinates and \(L_i\) be the output test with \(S_i\).
Subtracting nullities gives the rank gain
\[
 c_i=\operatorname{rank}\begin{pmatrix}A_i\\L_i\end{pmatrix}-\operatorname{rank} A_i
     =\dim L_i(\ker A_i).
\]
At a witnessing prime, multiplication of extracted rows by degree-\(\le h\) polynomials preserves every prefix zero jet and stays within degree \(N\).
Reduction modulo \(F\) leaves their chart evaluations unchanged.
Any element of \(R=\mathbb F_p[Y]/(Y)^{h+1}\) can be written using the \(Y\)-components of the inverse chart, truncated through degree \(h\) in \(W=X_0-z_i\).
This gives a multiplier of the permitted degree.
The determinant of the \(a\) selected output rows has nonzero constant term and is a unit in \(R\) by nilpotence of the maximal ideal.
The adjugate thus gives an inverse over \(R\).
Independent multipliers on those rows realize all of \(R^{1\times a}\), giving \(c_i=aJ\).
Each of the two integer matrices in the rank difference preserves its rank outside finitely many primes by maximal minors, including the zero rank case.
The witnessing primes suffice separately at each counted \(i\).
Coincident labels and omitting earlier uncounted labels cause no loss.

Convolution bounds the coefficient one-norm of a product by the product of those norms.
The maximum row sum of entry norms is therefore submultiplicative.
There are at most two nonzero entries of size one per row of \(N_b\), giving the bound three for each factor.
Each coefficient of a test monomial at \(Z_jU(Y)\) is bounded by \((n3^d e^{2H_j/k})^N\).
Each scalar equation has \(rQ\) entries, each multiplying one such coefficient by one probe entry.
This gives the claimed square root factor with no factor of \(a\) or \(J\).
The testing maps are integral independently of the chosen field multipliers.

Here \(n\le f\le\rho T/4\), so \(h\ge2f\), \(N\le CT+3\rho T/4\le2CT\) and \(N+d\le9CT/4\).
With \(B=\log n+d\log3\), the bounds \(Q\le n2^{N+d}\), \(\log n\le T/4\) and \(\log 2\le1\) give
\[
  \tfrac12\log Q+NB\le (5/4+2B)CT
       \le 4CT(2+B)\le \zeta TH_j/8 .
\]
Also \(\tfrac12\log r\le\zeta TH_j/8\) and \(2NH_j/k\le4CTH_j/k\le\zeta TH_j/8\).
The sum costs at most \(3\zeta TH_j/8\), within the allowance \(\zeta TH_j/2\) in [v20](../../claims/Yin_C_G0928_v20.md#charge).
The size dependence in \(H_1\) has not been charged to the lower bound \(32C/\zeta\) on \(k\).

Keep a nested basis of actual difference rows, adding \(e_j\) at \(j\).
At step \(i\) append \(c_i\) independent output rows only for this step and choose columns giving a nonzero minor.
Replacing all output rows by those for a single alternative adds combinations of the retained differences, including those at \(i\), even after column restriction.
This is the [v11 replacement in (10)](../../claims/Yin_C_G0928_v11.md#determinant).
The nonzero integer determinant is unchanged, so the alternative may minimize the probe norm separately at each place.
At a prime \(q\) the actual integral rows bound the determinant modulus by \((\min_l\|S_{i,l}\|_q)^{c_i}\) by the ultrametric inequality.
At infinity orthogonalizing the rows bounds the modulus by their length product, with log cost at most \((3+\zeta/2)TH_j+\log2\le5TH_j\) per difference.
The nonzero finite menus give finite logarithmic sums.
Prime factorization with \(|q|_q=q^{-1}\) and the upper bound \(-\zeta TH_i\) for the sum of local minima yield
\[
  0\le 5T\sum_{j\le i}e_jH_j-(\zeta/2)TH_i c_i .
\]
The empty minor has value one.
After division by \(TH_i\), doubling gives \(\sum_{i\ge j}H_j/H_i\le2\) for each retained \(j\), and \(\sum e_j\le rQ\) by nesting.
Thus the counted sublist has length at most \(20rQ/(\zeta aJ)\), also for an empty list.
Finally
\[
 \frac QJ\le n\prod_{b=1}^{d}\frac{N+b}{h+b}
 \le n\left(\frac{N+d}{h+1}\right)^d
 \le n(6C/\rho)^d
\]
since \(h+1>\rho T/2\) and \(9/2<6\).
This verifies (4) without the degree restrictions of v11 or the endomorphism assumptions of v20.

### Actions and finite invariance

The [v22 action](../../claims/Yin_C_G0928_v22.md#actions) preserves the whole Witt determinant on square matrices by multiplicativity.
Its spare-column argument requires fewer than \(n\) columns and is unnecessary here.
For \(1\le u<s\), the kernel of truncation through slot \(u-1\) is normal in the full group.
Taking slot \(u\) of the difference from \(I\) is additive on it by the product law above, with kernel the next subgroup.
Once deeper subgroups act trivially, the resulting commuting operators satisfy \((M-I)^p=0\).
A nonzero such difference has a proper nonzero kernel stable under the other operators.
Iterating in decreasing finite dimension gives a nonzero common fixed space even for an infinite family.
Normality makes that space invariant under the full group, so simplicity forces it to be the entire module.
Descending through the filtration and taking direct sums proves the semisimple assertion for the finite-dimensional representations in question.
Both sides of the covariance law then act trivially for a kernel element.
Characteristic-zero semisimplicity by itself gives no reduction principle here.
For instance the regular permutation action of the finite special linear group over \(W_s(\mathbb F_p)\) is semisimple in characteristic zero by averaging projections, yet remains faithful on its nontrivial congruence kernel after reduction.

At \(s=2\) the last-slot ideal is square zero.
Expanding the determinant at \(I\) imposes just \(\operatorname{tr} B=0\), and left multiplication adds \(BX_0^{(p)}\) to the last slots with base unchanged.
The trace equation has \(d\) free coordinates over \(\mathbb F_p\), including when \(p\mid n\).
At fixed geometric \(X\) each difference polynomial in those coordinates has degree at most \(\lfloor CT\rfloor\), since each last slot has weight \(p=P\).
For \(p>CT\), successive univariate root bounds over \(K\) on the full \(\mathbb F_p\)-grid give (2).
Discarding smaller primes respects the target quantifier.
Restricting \(X\) itself to rational points would not justify this step.

At \(s\ge3\), slotwise Frobenius respects the ring operations and fixes the finite multipliers.
On the group \((gX)^{-1}\sigma(gX)=X^{-1}\sigma(X)\) for these \(g\).
The ambient adjugate uses \(n-1\) factors per product, and Frobenius multiplies slot weights by \(p\).
Thus slot one of the product has weight at most \((n-1+p)p\), within \(CTP\) since \(P\ge p^2\) and \(1+(n-1)/p\le CT\) under (1).
For \(w=(0,t,0,\ldots)\) the square-zero matrix unit gives
\[
 (I+wE_{12})^{-1}\sigma(I+wE_{12})=I+(\sigma(w)-w)E_{12}.
\]
The selected slot is \(t^p-t\), zero at the identity and nonzero for \(t\in K\setminus\mathbb F_p\) in the same fibre.
A scalar entry suffices, with zero padding if needed.
At every \(\widehat Z_i\), Frobenius fixes the matrix and the product is \(I\), so this scalar has zero target value and provides no rank-\(a\) certificate.

### Source completeness and limits

I checked the [11 December 2026 Ope26l edition, §§2.1–2.3, pp. 9–12](../../literature/pdf/Ope26l.pdf#page=9), including Theorem 2.1, (2.1)–(2.2), the ghost recursion and (2.3).
The jet convention and the maximum entry norms agree, with place weights one over \(\mathbb Q\).
The source obstruction uses a totally imaginary field, full-rank disjoint blocks for all sufficiently large multiples of a parameter, common certificate places, all-label constraints and an identity jet at the target.
It places \(k\) before the dimension and aspect bounds and supplies no geometric invariance.
The comparison is accurate.
Neither that obstruction nor the [v19 cover extraction](../../claims/Yin_C_G0928_v19.md#powers) supplies a premise of (8).

I checked [Mil22b, corrected 5 October 2021, Proposition 14.3 and Theorem 14.5, pp. 280–281](https://www.jmilne.org/math/Books/iAG2022.pdf#page=291).
The characterization concerns algebraic groups, unipotent representations and embeddings into upper unitriangular groups.
The local filtration proof applies directly to the point group, without assuming its abstract representations are algebraic.
The expression in the example also agrees with the map in [Corollary 17.97, p. 383](https://www.jmilne.org/math/Books/iAG2022.pdf#page=394) after substituting \(g=X^{-1}\).
No surjectivity theorem or connectedness hypothesis is used.

For attribution of steps proved by direct arguments I checked the following additional statements.

- Chicone, Kalton and Papick prove generic determinant irreducibility over an integral domain, hence over \(K\), in [A Converse for the Cayley-Hamilton Theorem, American Mathematical Monthly 92 (1985), Lemma 1, p. 135](https://kaltonmemorial.missouri.edu/assets/docs/amm1985.pdf#page=3).
  The corresponding bibliography entry is absent and remains to be registered outside this review.
- [The26b, Tag 07NM, Lemma 15.40.2(1)](https://stacks.math.columbia.edu/tag/07NM) applies over \(\mathbb F_p\) since the chart entries after centering form a regular system of parameters by the invertible linear part.
- [LS20, arXiv:2007.13155v1, §1, (1), p. 1](https://arxiv.org/pdf/2007.13155#page=1) gives the determinant bound on the positive definite row Gram matrix of each nonempty nonsingular minor, whose determinant is the square of the minor.

The cited comparisons match their uses.
The supplementary attributions above involve no outstanding mathematical input.
I did not audit the external works in full.
The review covers no transport estimate, construction of invariant decoders, later revision or completion of the [individual](../../tasks/Yin_T_G0001_v1.md#contract) or [joint](../../tasks/Yin_T_G0002_v1.md#contract) unrestricted Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v23 Statement](../../claims/Yin_C_G0928_v23.md#statement) | Entire claim (1)–(4), parameter order, number of targets, both invariance assertions and limits. |
| [Finding](#finding) | [v23 Data](../../claims/Yin_C_G0928_v23.md#data) | All scalar fields, integral menus, heights, labels, prime quantifiers, weighted prefix jets, target rank and geometric range of the two identities. |
| [Finding](#finding) | [v23 Degree](../../claims/Yin_C_G0928_v23.md#degree) | Polynomial section, reduction, generic determinant, rank locus, special linear lifts and Laurent proof of (5). |
| [Finding](#finding) | [v23 Chart](../../claims/Yin_C_G0928_v23.md#chart) | Basis in all characteristics, formal inverse, lifted increments and both directions between (6) and (7). |
| [Finding](#finding) | [v23 Extraction](../../claims/Yin_C_G0928_v23.md#extraction) | Equation (8), all exponents and floors, triangular change, Frobenius scalars, error bound, cofactor and rank recovery. |
| [Finding](#finding) | [v23 Ranks and heights](../../claims/Yin_C_G0928_v23.md#ranks) | Monomial and jet dimensions, multiplier images, both ranks under reduction, integral row norms, local determinant costs and all constants in (4). |
| [Finding](#finding) | [v23 Actions](../../claims/Yin_C_G0928_v23.md#actions) | Normal filtration, common fixed space, semisimplicity, covariance, reduction caveat and Milne comparison. |
| [Finding](#finding) | [v23 Finite invariance](../../claims/Yin_C_G0928_v23.md#finite) | Length-two action and interpolation, longer-length scalar counterexample, degree and failure on a geometric fibre. |
| [Finding](#finding) | [v23 Limits](../../claims/Yin_C_G0928_v23.md#limits) | Exact unresolved variant, model and method comparisons, limits for transport and Lehmer. |
| [Finding](#finding) | [v4 Witt operations](../../claims/Yin_C_G0928_v4.md#witt) | Integral ghost laws, slot weights, integer identification, truncation, homogeneity and products of representatives. |
| [Finding](#finding) | [v4 Index](../../claims/Yin_C_G0928_v4.md#derivatives) | Formal Witt translation, strict index inequality and inclusive coefficient cutoff. |
| [Finding](#finding) | [v12 Slot law](../../claims/Yin_C_G0928_v12.md#lift) | First changed slot, scalar action and products of changes used in the section, filtration and length-two formula. |
| [Finding](#finding) | [v20 Probes](../../claims/Yin_C_G0928_v20.md#data) | Definitions and bounds through (1) only, with the integer special linear labels of v23. |
| [Finding](#finding) | [v20 Integral tests](../../claims/Yin_C_G0928_v20.md#charge) | General test on \(rQ\) coordinates, common testing maps, Euclidean allowance, local savings and ordered sum. |
| [Finding](#finding) | [v11 Rank identity](../../claims/Yin_C_G0928_v11.md#ranks) | Gain on the difference kernel and persistence of both ranks for the new integral maps. |
| [Finding](#finding) | [v11 Replacement](../../claims/Yin_C_G0928_v11.md#determinant) | Same minor at all places, (10) and geometric summation with the v23 row bounds. |
| [Finding](#finding) | [v19 Comparison](../../claims/Yin_C_G0928_v19.md#powers) | Motivation from separation of powers only. |
| [Finding](#finding) | [v22 Comparison](../../claims/Yin_C_G0928_v22.md#actions) | Left congruence action and the distinction between spare columns and square determinants only. |
