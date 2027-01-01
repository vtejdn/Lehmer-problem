---
author: Yin
---
# Packet intersection and insertion height for the powered probes in C928 v27

## Finding

At 2027-01-01T04:19 UTC I found no mathematical gap in the full argument of [C928 v27](../../claims/Yin_C_G0928_v27.md#statement) under its stated hypotheses.
The packet bound holds for the specified images, the height bound assumes the price axioms including (9), and the simultaneous construction also assumes the three transport inputs of v14.
One source qualification matters in the comparison with sections.
The joint surjectivity in Ope26af, Proposition 8.6 is generic, and its integral map can have an isogeny loss.

Sheng Yin is the record author.
I reviewed the working file as an isolated agent in a fresh context with no role in developing the proof.
Its complete byte sequence had SHA-256 `D38196E446D59550051AF3141D65B89134E2309DC85EFFA78A9C5F9D86A9C7C7` on 2027-01-01.
I received the fixed candidate, the review scope and the human requirements from the responsible main agent.
I first read the mathematical bodies with assessment history and selectors withheld and checked the relevant local source statements.
I formed my findings before consulting the selected input decisions, their review evidence and the literature inspection records.
I used no development dialogue or author defense.
This finding covers the statement, all arguments and comparisons in that revision, with no Task verdict or assessment selection.

### Arithmetic and packet coordinates

The root sum counts multiplicity and uses natural logarithms without degree normalization.
For a general polynomial remove zero roots, apply the centered Jensen formula at radius one and add the interior corrections to the logarithm of the absolute constant term.
Boundary logarithms are integrable and their corrections vanish, leaving the leading term \(\log|\operatorname{lc}F|\) and the exterior root sum.
The leading term vanishes here.

The full powered coefficient lists remain integral even under collisions.
The coefficient map for powering by \(\ell\) agrees with componentwise \(\ell\)-th powering modulo \(\ell\) and improves congruences modulo \(\ell^h\) by one digit for \(h\ge1\).
Iteration on the coefficient below the leading one gives the required trace congruence at \(2,3\), including the zero class represented by \(\ell^{2H_j}\).
Reciprocity and monicity make each root a unit, and its residue degree at two is at most \(d\).
Its \(L_d\)-th power therefore reduces to one.
The geometric sum for \(b_j\) is a unit since \(b_j\) is odd, and absence of torsion makes all resultants nonzero.
Thus the square probe blocks have full rank away from finitely many primes and \(v_2(\xi_j)=t(c_0-c_2-2e_{j2})\) with \(c_\ell=v_2(F_{[s_\ell L_d]}(1))\).
Spacing forces strict decrease, even with repeated labels.

Splitting disjoint Witt slots adds their ghosts without cross terms, so the stepwise solution for the normal representative is unique.
Bihomogeneity of multiplication and additivity of steps give Carnot homogeneity before fixing the mask.
After fixing it, the identity term has coefficient one and every other term lowers Carnot degree in the increment.
The principal pairing on the same small monomials is triangular with diagonal one, since every test fits the cutoff.
This gives the actual inverse sections and the dimension \(rb^n\) in (1).

The unit cubes and \(W_0/q\le\tau\) give the lower ratio \((1-2\tau/a)^{W_0}\ge1-\beta/4\).
The average number of outside factors is at most \(\beta n/4\), so at least half the tuples have at most \(\beta n/2\) such factors, also when \(\beta n<1\).
In the formal variable \(Z\), a central slot costs \(s\) times its small weight, giving degree at most \(nL_0qP_p/s\).
At a label the linear Witt substitution is additive and its level \(l\) is homogeneous of weight \(p^l\) whenever nonzero.
The central increment times \(\Delta\) is already normal.
Extracting \(\Delta^{I_u}\) with increment weight \(v_u\) thus uses only indices of weight at most \(|I_u|_{\rm sm}+v_u\).
Every additional escape costs strictly more than \(\tau qP_p\), so the total budget \(\rho nqP_p\) allows at most \(\beta n/2\) more.
Weights add in each product contributing to the same increment monomial, even with shared variables.
This proves coefficient membership in \(\mathcal G_j\) for the common mask tuple.

### Quotient, scalar jets and decoder errors

The selected \(r\)-dimensional spaces at \(i\) are independent since their packet factors are distinct basis vectors.
Their individual kernels under \(Q_i\) sum directly inside \(\mathcal T_i\cap\mathcal W_i\).
Failure of (1) therefore leaves a tuple with surviving rank strictly above \(r/2\).
Quotienting by the full sum kills each difference coefficient through the cutoff, including those for \(j=i\), giving (6).
Invertibility of \(\rho_t(V_{i0})\) transfers the rank to \(B\).
For \(p>t\) the antidiagonal binomial coefficients are units, so \(\dim\operatorname{im}(\Omega_t B^{\mathsf T})>\dim\ker B\).
This also detects a nonzero entry for odd \(t\), when a diagonal test could vanish.

In the truncated increment ring the two-factor identity multiplies the contractions by \(R_{j0}^t\) and \((u_{j2}^2 R_{j2})^t\), respectively.
The same entry gives \(h(z_i)\ne0\) and \(g-\xi_j h\) of index strictly above the cutoff.
The degree doubles at most.
The scalar theorem applies with \(A=2L_0/s\), \(T_i=nq\), \(\rho T_i\ge2\) and fixed rational prefix ratios distinct from the target ratio at all earlier indices.
In v12 the order loss of at most \(P_p\) leaves at least \(\rho T_iP_p/2\) for the norm and projection step.
Failure of rational descent would give a full column minor of the evaluation matrix surviving every sufficiently large reduction.
The recursion counts targets by dimension with the ratio \(A/\rho\) fixed.
It permits different unbounded prime sets and different polynomial pairs.
The masks, quotient dimensions, tuples and entries can consequently vary with \(p\).
Counting targets that fail for some masks at arbitrarily large primes gives at most \(N_f\), and a finite maximum supplies one threshold for all remaining targets and masks.

The inverse sections and \(S_{i0}\) identify the target with \(B_p\).
For \(v\) in the intersection, subtracting the target error from \(\mathcal D(v)\) gives \(J_i(v)\), so injectivity proves (7).
Adding all difference columns surjects onto \(\mathcal W_i\), and the target columns parametrize \(\mathcal T_i\) isomorphically.
These operations preserve the two error images.
The prefix and unexceptional target already test necessary restrictions of (8.6).
The lower bound concerns combined error before the contractions of §12 and allows no inference about an individual difference column.

At fixed list and channel count, the simplex bounds give \(\dim V=O(b)\).
Replacing one factor at distance \(o(b)\) costs \(o(rb^n)\) after multiplying by the other dimensions.
Projection modulo the new sum bounds the directed loss by the sum of the directed losses, and reversing the roles bounds the other direction.
There are finitely many terms, so the dimension identity for the intersection preserves (1) up to \(o(rb^n)\).
A kernel on the changed target costs its dimension at most in (7).

### Insertion and the price comparison

Primitive integral matrices have maximum norm one at each finite place, and the mask copies retain every product entry once.
Disjoint probe blocks keep the unit of the distinguished block in each difference and the pure entry \(u_{i\ell}^t\) realizes the prime block maximum at \(\ell\).
Position tags at \(M\) make the finite maximum independent of the number of copies and multiply the Euclidean norm by \(\sqrt m\).
This gives (8) even at \(m=1\), with \(D_{i,m}\ge0\), \(A_\ell>0\) and \(Y_\ell\) of norm one at its own prime.
Keeping exactly one \((i,\ell)\) block and only earlier blocks elsewhere, recording its position and padding there is one linear map at \(M\).
It yields \(Y_\ell\) from \(U_i^{\otimes m}\) and gives the second inequality of (2).

I checked the following separate uses of (9).

* In Paper I the price must satisfy the centered residue test on every positive width placement, with the whole array norm strictly between zero and \(2^{h-1}\) and factor \(4h\) for \(h\ge2\).
  Theorem 2.2 for an extension of this admissible price specializes to rational arrays with place set \(\{2,3\}\), unit weights, zero finite log norms of \(X\) and \(h(X)=\ell_\infty(X)\).
  The powers and positive saving are common to both places, while their approximants may differ.
* Using Theorem 3.1 separately requires agreement on the Euclidean apartment, a fixed law and scale, the integral restriction and width rules, and the deficit bounds (3.1)–(3.2).
  Strict approximation gives \(\ell_\ell(Z_{\ell,k})=0\).
  Ordinary addition gives \(H(X^{\otimes k}-Z_{\ell,k})\le kH(X)+w\log2\).
  For \(0<\lambda<\delta/\max_\ell a_\ell\), local domination and integral folding then give \(P_\lambda(X)\le H(X)-\lambda a_\ell+2w\log(2)/k\).
  Passing along the unbounded powers holds pointwise on the support of the same law, of full measure in the countable compact construction.
  The two expected deficits sum to at least \(\lambda(a_2+a_3)\), and discarding the other nonnegative deficits proves (9).
  These deductions carry no assertion of independent existence proofs.
* For the earlier comparison take the single price of Ope26l, Theorem 9.1 over the totally imaginary field \(\mathbb Q(\mathrm i)\).
  In Lemma 9.2 use all infinite places and all places over two and three, since \(X\) is integral elsewhere.
  Subtract zero at infinity and the respective rational approximants at the finite places.
  The weighted residual bounds per copy sum to \(D_{i,m}-a_2-a_3\) since the weights above each rational place sum to one.
  A negative sum would preclude arbitrarily large common powers.
  This implication retains the premise of Ope26k, Theorem A.1(1)–(3), and gives no identification with a prescribed price.

If both normalized gaps exceed \(\Phi(x)\), continuity and \(\Phi'(x)=-\log x/(1-x)^2>0\) on the interior permit one \(\theta>x\) below one with both gaps above \(\Phi(\theta)\), including when \(x=0\).
Discarding words with at least \(c=\lceil k\theta\rceil\) errors leaves residual log norm at most \(-c A_\ell\).
For a fixed set of \(j<c\) copies of \(X\) the other error positions give the alternating sum of \(\binom{k-j}{h}\) through \(h=c-1-j\).
Collecting first removes the multiplicity cost by scalar invariance, with zero coefficients harmless.
The remaining \(\binom{k}{j}\) choices cost at most \(k(1-j/k)\Phi(j/k)\) in logarithms, including zero at \(j=0\).
Since \(j/k<\theta\), the common exponential saving per copy is at least \((1-\theta)(\min_\ell g_\ell-\Phi(\theta))>0\) before the factor \(k+1\).
Half that saving times \(w\) works as a fixed \(\delta\) for all large \(k\).
Then \(\theta(A_2+A_3)>D_{i,m}\) contradicts (9).
Only this auxiliary power tends to infinity for a fixed insertion.

### Simultaneous choices and controls

Fix the packet and expansion constants and \(B\) first, so that \(m_\pm,C_{\rm tot},C_H\) are independent of the list.
The least eligible \(k_0\) including the bound \(5C_{\rm tot}/(\gamma\mu)\) gives \(F_0=1+12(4k_0+1)=O(1/\mu)\).
All \(N_f\) through \(F_0\) are now fixed.
Along multiples of the fixed \(Q^2\), the available count grows like \(e^{1000nB}\) and \(m_*L=O(ne^{100nB})\), giving both parts of (10).
The unbounded admissible multipliers prime to six then meet every initial height and spacing requirement.
At power one the log maximum entry is bounded by \(3.6H_j<4H_j\), so the signed digits fit and the ceiling in the base fits the tuple bound for \(H_1/k_0\ge1\).
This fixes the labels and paths before \(q\).

The three v14 hypotheses cover the actual inverse sections and translated dimensions, the elementary line coefficients through \((h+1)/q\le1/4\), and each fixed path of box expansions with its inverse height and eventual leakage bounds.
Repetition of finitely many lists and \(K\nu=O(q)\) keep \(D'\) polynomial in \(q\) for this list.
Thus the logarithms involving \(D'\) divided by \(q\) tend to zero even with this fixed \(n,N\), and the interval for \(t\) contains an integer.
At the zero specialization in v14, the invertible Hermite blocks and distinct copy words give independent rows in every mask tuple.
The product of the selected minors has degree at most \(nN(D')^n\), so a single nonzero integer weight within the stated bound works throughout.
Primitive scaling preserves these ranks and both discrepancy bounds at all sufficiently large primes.
The common initial kernel and the individual later rank estimates concern the transports alone.

The product formula bounds the primitive log maximum by the former row height, and the Euclidean conversion adds at most \(\log D'\) per channel.
After using \(t\ge\gamma nq\), the three contributions in units of \(tH_j\) are bounded respectively by \(5C_{\rm tot}/(4\gamma k_0)\), \(C_H/(\gamma H_1)\) and \((\log(1+nN(D')^n)+\log D')/(\gamma qH_1)\).
These are at most \(\mu/4,\mu/4,\mu/8\).
The distinguished probe costs \(6\mu\) plus the coefficient allowance since \(\log(t+1)\le t\log2\).
The coefficient and tag overhead together cost at most \(\mu/8\), and the earlier stack costs at most \(4m_*H_{i-1}/H_i\le\mu/4\).
The total is at most \(7\mu\), strictly below \(\log6\) even at \(\mu=1/6\).
This proves (11) and the negative signed sum for the same lifts at every length.

Projection to one block, deletion of mask copies by summation and restriction to the distinguished rows recover the two wires in \(P_0\) by invertibility.
Conversely the input mask wire is matched at \(L\) and one map at \(M\) generates all blocks using the transport input, the output mask wire and the probe row wire.
The extra cost is at most \(w(n\log(m_-m_+)+\log3)\) since \(w\) bounds the diameter, also for collinear sites.
Projecting away blocks makes each increment nonnegative.
Removing at most \(N_*\) indices from \(2,\ldots,N\) leaves one increment at most \(wL/(N-1-N_*)\).
Multiplication by any \(m\le m_*\) costs at most \(w\mu\) on this same index by (10).
Equations (2) and (11) give (3), and the expansion \(\Phi(x)=-x\log x/(1-x)-\log(1-x)\) gives the claimed order.
The target can depend on the price and works for all lengths, all sufficiently large primes and every common tuple of output masks.

I checked the degree-ten expansion and the six signs of the trace polynomial, with \(f(73/36)=3275389/60466176\).
The reduction modulo two has no linear factor and remainder \(x\) modulo the irreducible quadratic, so the quintic is irreducible.
An interior real embedding makes the quadratic discriminant negative, and the exterior root gives \(2+\mu^2\le2\cosh\mu<73/36\).
For the rational branch, multiplicativity of the coefficient maximum over the local splitting field raises the denominator norm to \(\ell^{hs_aH_i}\).
The pure power detects it once at the exceptional prime, also at two or three, against total loss at most \(2tH_i\log6\).
The lower bound is positive since \(6\log2-2\log6=\log(16/9)\), and clearing adds \(h\log\ell\).
After cyclotomic padding the prime-to-two and prime-to-three parts of the torsion order divide the recomputed \(L_d\).
All three determinants vanish and each probe has rank one, so both full target dimension and scalar division fail.
These tests leave products of nontorsion factors unresolved.

### Scope of the section comparison

For maps \(A,B\) into one space the intersection dimension is \(\operatorname{rank}A+\operatorname{rank}B-\operatorname{rank}[A\ B]\).
After division by \(rb^n\), the loss in this expression is bounded by the sum of the three absolute rank errors in the same units.
The \(1/4\) obstruction therefore persists up to \(o(1)\) for one realization on the same target, including common iterated limits when they exist.
Separate ranks alone allow coincident or transverse images of the same dimensions.
A finite decoder obstruction also needs the specified target action with injectivity or a controlled kernel.

I checked the cited statements in the 30 December 2026 Papers I, VII.A and VII.B at revision `a2bbc6fd79ca59f967fa6599169d1e688ca75185`.
Paper I uses a marked level and disjoint regular conditions of total mass at most the width for the generic conclusion above.
VII.A uses balanced lists with ordinary reserves and ranges, harmonic colength tests for the specified states, and folded counts on both parts with strict margins at good sufficiently large measuring primes.
Individual containment at a receiving prime leaves exhaustion dependent on lower arrays with bounded total rank.
VII.B requires the interpolation inclusion and control of positive limiting mass for its contact flag.
For matched tests with a common lift and orders summing to less than the aperture, exactness gives the quotient by each sum of two kernels, and the column takes their intersection.
Equality of the two cuts uses good split primes, identical returning lags with zero residual displacement and both width thresholds in the regular limit at fixed measuring prime.

The fixed split prime procedure uses the exact action, approximation on linear tests and integral inclusion of the interval before the limits.
The separated procedure fixes a different split prime for ordinary tests and needs uniform margins on the short configurations.
Proposition 65.1 concerns a bounded finite quiver with specified old arrows and finite sums of tensor products of paths, at each old speed separately.
Equation (65.1) takes the regular speed limit inside the lag limit and the measuring prime limit outermost.
All three images would have to be represented together in this scope.
No such diagram, entrywise congruence, integral lift or conclusion about the final contracted tensor is obtained here.

The literature checks identify premises and their application ranges.
The existing check of Ope26l, Lemma 9.2 assumes Theorem 9.1, and the Ope26k record leaves the existence construction unaudited.
I made no independent proof assessment of those existence results, the three assumed transport inputs or the arithmetic section theorems.
The estimates supply neither a uniform Mahler gap nor a family approaching zero.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v27 Question](../../claims/Yin_C_G0928_v27.md#origin) | I checked which earlier obstruction and insertion are compared. |
| [Finding](#finding) | [v27 Statement](../../claims/Yin_C_G0928_v27.md#statement) | I checked (1)–(3) with their separate assumptions and quantifiers. |
| [Finding](#finding) | [v27 Data](../../claims/Yin_C_G0928_v27.md#data) | I checked integrality, ranks, (4) and label order. |
| [Finding](#finding) | [v27 Packets](../../claims/Yin_C_G0928_v27.md#packets) | I checked the normal form, sections and both spaces in (5). |
| [Finding](#finding) | [v27 Interior](../../claims/Yin_C_G0928_v27.md#interior) | I checked the tuple count and translation with shared increments. |
| [Finding](#finding) | [v27 Quotient](../../claims/Yin_C_G0928_v27.md#quotient) | I checked (6), the strict rank threshold and the exceptional count. |
| [Finding](#finding) | [v27 Errors](../../claims/Yin_C_G0928_v27.md#errors) | I checked (7), the actual error images and the fixed-list stability bound. |
| [Finding](#finding) | [v27 Insertion](../../claims/Yin_C_G0928_v27.md#insertion) | I checked the restriction, disjoint tags and norms in (8). |
| [Finding](#finding) | [v27 Price](../../claims/Yin_C_G0928_v27.md#price) | I checked (9) separately at each stated source interface. |
| [Finding](#finding) | [v27 Powers](../../claims/Yin_C_G0928_v27.md#powers) | I checked simultaneous approximants, word counts and the saving in (2). |
| [Finding](#finding) | [v27 Choices](../../claims/Yin_C_G0928_v27.md#choices) | I checked (10)–(11) including all row and dimension costs. |
| [Finding](#finding) | [v27 Target](../../claims/Yin_C_G0928_v27.md#target) | I checked the wires in (12) and a single target for every length. |
| [Finding](#finding) | [v27 Sections](../../claims/Yin_C_G0928_v27.md#sections) | I checked joint ranks, the specified diagrams and limit orders. |
| [Finding](#finding) | [v27 Limits](../../claims/Yin_C_G0928_v27.md#limits) | I checked both controls, the example and the limits of recovery. |
| [Finding](#finding) | [v2 Schedule](../../claims/Yin_C_G0928_v2.md#parameters) | The extra spacing preserves (3). |
| [Finding](#finding) | [v2 Probes](../../claims/Yin_C_G0928_v2.md#probes) | I checked the three blocks and the symmetric power convention. |
| [Finding](#finding) | [v2 Residues](../../claims/Yin_C_G0928_v2.md#height) | I checked (8) at both primes including zero residues. |
| [Finding](#finding) | [v2 Size](../../claims/Yin_C_G0928_v2.md#archimedean) | I checked (10) at powers one and \(t\). |
| [Finding](#finding) | [v2 Digits](../../claims/Yin_C_G0928_v2.md#order) | I checked the base and twelve signed expansions. |
| [Finding](#finding) | [v2 Example](../../claims/Yin_C_G0928_v2.md#example) | I checked the expansion, irreducibility and measure interval. |
| [Finding](#finding) | [v2 Denominator](../../claims/Yin_C_G0928_v2.md#denominator) | I checked the exceptional place in (11). |
| [Finding](#finding) | [v2 Torsion](../../claims/Yin_C_G0928_v2.md#torsion) | I checked the order and resultant tests. |
| [Finding](#finding) | [v4 Witt laws](../../claims/Yin_C_G0928_v4.md#witt) | I checked the ghost recursion, integer map and both homogeneities. |
| [Finding](#finding) | [v12 Scalar jets](../../claims/Yin_C_G0928_v12.md#statement) | I checked (1) on prefixes with separate prime sets. |
| [Finding](#finding) | [v12 Order loss](../../claims/Yin_C_G0928_v12.md#one-target) | I checked the index and degree ratio in (8). |
| [Finding](#finding) | [v12 Target count](../../claims/Yin_C_G0928_v12.md#recursion) | I checked the uniform inputs to (9). |
| [Finding](#finding) | [v13 Invariant](../../claims/Yin_C_G0928_v13.md#invariant) | I checked (4) for two factors in the truncated ring. |
| [Finding](#finding) | [v13 Ratios](../../claims/Yin_C_G0928_v13.md#arithmetic) | I checked (6) and strict separation at two. |
| [Finding](#finding) | [v13 Earlier decoder](../../claims/Yin_C_G0928_v13.md#packets) | I checked the actual packet images in the exact comparison. |
| [Finding](#finding) | [v14 Transport scope](../../claims/Yin_C_G0928_v14.md#statement) | I checked the split between row independence and conditional estimates. |
| [Finding](#finding) | [v14 Premises](../../claims/Yin_C_G0928_v14.md#inputs) | I checked the section, line and expansion hypotheses. |
| [Finding](#finding) | [v14 Section error](../../claims/Yin_C_G0928_v14.md#discrepancy) | I checked the ranks in (2) and the splitting in (3). |
| [Finding](#finding) | [v14 Height convention](../../claims/Yin_C_G0928_v14.md#transport-height) | I checked the finite maxima and the infinite row sum. |
| [Finding](#finding) | [v14 Boxes](../../claims/Yin_C_G0928_v14.md#expansion) | I checked both directions on fixed paths. |
| [Finding](#finding) | [v14 Order](../../claims/Yin_C_G0928_v14.md#choices) | I checked the constants fixed before the digit count. |
| [Finding](#finding) | [v14 Initial cost](../../claims/Yin_C_G0928_v14.md#initial) | I checked the common expansion and row cost in (4). |
| [Finding](#finding) | [v14 Nodes](../../claims/Yin_C_G0928_v14.md#nodes) | I checked the invertible blocks and the constant in (6). |
| [Finding](#finding) | [v14 Modification](../../claims/Yin_C_G0928_v14.md#modification) | I checked (7) with common mask maps. |
| [Finding](#finding) | [v14 Rows](../../claims/Yin_C_G0928_v14.md#independence) | I checked simultaneous selection by the degree bound in (8). |
| [Finding](#finding) | [v14 Discrepancies](../../claims/Yin_C_G0928_v14.md#errors) | I checked the common kernel and individual ranks in (10). |
| [Finding](#finding) | [v14 Row height](../../claims/Yin_C_G0928_v14.md#height) | I checked growth in q and primitive normalization before reduction. |
| [Finding](#finding) | [v14 Placement](../../claims/Yin_C_G0928_v14.md#placement) | I checked the copied masks in (13)–(14). |
| [Finding](#finding) | [v14 Tags](../../claims/Yin_C_G0928_v14.md#slices) | I checked padding and single-site extraction. |
| [Finding](#finding) | [v14 Earlier stack](../../claims/Yin_C_G0928_v14.md#lehmer) | I checked (15) and the earlier stack bound. |
| [Finding](#finding) | [v14 Controls](../../claims/Yin_C_G0928_v14.md#controls) | I checked the rational branch and cyclotomic padding. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | I checked (3) for the trace coefficient. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | I checked coefficient contraction also at two. |
| [Finding](#finding) | [Individual context](../../tasks/Yin_T_G0001_v1.md#contract) | I checked the scope of the individual question. |
| [Finding](#finding) | [Common context](../../tasks/Yin_T_G0002_v1.md#contract) | I checked total measure and the unrestricted quantifiers. |
| [Finding](#finding) | [S12 context](../../strategies/Yin_S_G0012.md#calibration-gates) | I identified the denominator, reducibility and degree tests. |
| [Finding](#finding) | [S17 context](../../strategies/Yin_S_G0017.md#target-and-mechanism) | I identified the simultaneous recovery requirement. |
| [Finding](#finding) | [S17 condition](../../strategies/Yin_S_G0017.md#pause-decision) | I compared the signed loss and slot count only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked normalized Haar measure and natural logs. |
| [Finding](#finding) | [Root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local Jensen deduction with the leading term. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the boundary qualification for (1.2). |
| [Finding](#finding) | [McM02](../literature/McM02/Yin_U002.md#small-canonical-spectrum) | I matched only Table 6, row one. |
| [Finding](#finding) | [Ope26k inspection](../literature/Ope26k/Yin_U001.md#ope26k-u001) | I checked the extent of the statement reading of Theorem A.1. |
| [Finding](#finding) | [Ope26l inspection](../literature/Ope26l/Yin_U001.md#ope26l-u001) | I checked the dependence of Lemma 9.2 on Theorem 9.1. |
| [Finding](#finding) | [Paper I price](../literature/Ope26af/readme.md#price) | I matched the admissibility and height statements. |
| [Finding](#finding) | [Paper I laws](../literature/Ope26af/readme.md#local) | I matched the local comparison scope. |
| [Finding](#finding) | [Paper VII.A](../literature/Ope26ag/readme.md#sections) | I checked the stated limits of ordinary sections. |
| [Finding](#finding) | [Paper VII.B](../literature/Ope26ah/readme.md#specialization) | I checked the scope of the specialization comparison. |
| [Finding](#finding) | [Den09 p. 1](../../literature/pdf/Den09.pdf#page=1) | I checked the integral in v1, §1, pp. 1–2. |
| [Finding](#finding) | [Hay59 p. 8](../../literature/pdf/Hay59--tifr17.pdf#page=8) | I checked §1.2, pp. 3–4 including the centered formula. |
| [Finding](#finding) | [Ope26k p. 6](../../literature/pdf/Ope26k.pdf#page=6) | I matched Theorem A.1(1)–(3) with the earlier premise. |
| [Finding](#finding) | [Ope26l p. 28](../../literature/pdf/Ope26l.pdf#page=28) | I checked §§6.1–6.3 for the normal coordinates and masks. |
| [Finding](#finding) | [Ope26l p. 29](../../literature/pdf/Ope26l.pdf#page=29) | I checked the assumed parts of Lemmas 6.2, 7.1 and 7.2 through p. 33. |
| [Finding](#finding) | [Ope26l p. 30](../../literature/pdf/Ope26l.pdf#page=30) | I checked the simplex estimate in Lemma 6.2. |
| [Finding](#finding) | [Ope26l p. 38](../../literature/pdf/Ope26l.pdf#page=38) | I checked Definition 8.1 and both equations in (8.6). |
| [Finding](#finding) | [Ope26l p. 40](../../literature/pdf/Ope26l.pdf#page=40) | I checked the output sections in §8.2. |
| [Finding](#finding) | [Ope26l p. 42](../../literature/pdf/Ope26l.pdf#page=42) | I checked Theorem 9.1 and the normalization on pp. 41–42. |
| [Finding](#finding) | [Ope26l p. 43](../../literature/pdf/Ope26l.pdf#page=43) | I checked the substitution in Lemma 9.2. |
| [Finding](#finding) | [Ope26l p. 51](../../literature/pdf/Ope26l.pdf#page=51) | I checked the stack construction on pp. 50–52. |
| [Finding](#finding) | [Ope26l p. 53](../../literature/pdf/Ope26l.pdf#page=53) | I checked where §12 uses the decoder through p. 57. |
| [Finding](#finding) | [Ope26af p. 14](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=14) | I checked the whole-array test in (2.2). |
| [Finding](#finding) | [Ope26af p. 15](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=15) | I checked the common powers in (2.3)–(2.4). |
| [Finding](#finding) | [Ope26af p. 25](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=25) | I checked the local rules and (3.1)–(3.2). |
| [Finding](#finding) | [Ope26af p. 30](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=30) | I checked the probability support convention only. |
| [Finding](#finding) | [Ope26af p. 151](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=151) | I checked generic surjectivity in Proposition 8.6. |
| [Finding](#finding) | [Ope26ag p. 3](../../literature/pdf/Ope26ag--atc-2026-12-30.pdf#page=3) | I checked Theorem 1.1 and the receiving-prime limit on p. 4. |
| [Finding](#finding) | [Ope26ag p. 131](../../literature/pdf/Ope26ag--atc-2026-12-30.pdf#page=131) | I checked Proposition 12.5 against §12.1, pp. 121–122. |
| [Finding](#finding) | [Ope26ag p. 328](../../literature/pdf/Ope26ag--atc-2026-12-30.pdf#page=328) | I checked reserves and exhaustion in Theorem 36.2. |
| [Finding](#finding) | [Ope26ag p. 342](../../literature/pdf/Ope26ag--atc-2026-12-30.pdf#page=342) | I checked the folded counts and margins in Proposition 37.3. |
| [Finding](#finding) | [Ope26ah p. 2](../../literature/pdf/Ope26ah--atc-2026-12-30.pdf#page=2) | I checked both procedures of Theorem 1.1 on pp. 2–3. |
| [Finding](#finding) | [Ope26ah p. 21](../../literature/pdf/Ope26ah--atc-2026-12-30.pdf#page=21) | I checked both hypotheses of Lemma 4.1 on pp. 21–22. |
| [Finding](#finding) | [Ope26ah p. 335](../../literature/pdf/Ope26ah--atc-2026-12-30.pdf#page=335) | I checked (45.1) and Proposition 45.1 on pp. 335–336. |
| [Finding](#finding) | [Ope26ah p. 474](../../literature/pdf/Ope26ah--atc-2026-12-30.pdf#page=474) | I checked the admissible diagrams and nested limits of (65.1). |
