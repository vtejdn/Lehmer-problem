---
author: Yin
---

# Independent review of the length and block size bounds in C1015 v5

## Finding

I found no mathematical gap in (2), (3) or their application to the two families of C1015 v3.
The scalar hypothesis bounds the length.
Full integrality also forces the lower bound on the size of the blocks.

I performed this review at 2026-12-31T10:14 UTC as a separate agent for Sheng Yin in a fresh context.
I had no role in developing the proof.
I checked the entire working version of [C1015 v5](../../claims/Yin_C_G1015_v5.md#statement) with SHA-256 `FD5146F67012E4F7768AA61A07E6495EACEB4E68B9F516BF5B1D949F99CF30C0`.
The delegation supplied the objective, earlier adoption metadata, the fixed candidate and the checks requested.
I formed my initial findings from the mathematical texts with the assessment histories excluded, then checked the relevant input decisions and source evidence.
I used no earlier review verdict, development discussion or author defense.

### Cuts and transfer

Each port gains one edge, and each terminal has degree \(sk=r\).
The ordered matchings between disjoint blocks and the distinct terminal neighbors preserve simplicity and the bipartition.
The positive number of joins and connectedness of each block give connectedness of \(G\).
Along a branch the sum of absolute changes in the numbers of selected ports is at least the absolute change between the two terminal counts.
A nonconstant block makes the crossing count strictly greater than this lower bound by (1).
For opposite bits a minimum therefore consists of a single switch between constant blocks or at a terminal, with \(j+u_0+1\) possible positions.
For equal bits only constant membership has zero cost.
After removing \(t^k\) in the opposite case, every other term in either sum has valuation at least \(e=v_p(b)\), giving (4).

Flipping the left class reverses every edge crossing and the separation indicator.
It changes the sign and leaves the common factor \(q^{m-r}\) times \(t^{c-r\epsilon}\) in the new variables.
Global complementation pairs the orientations, and \(t^{-r}=(t^{-k})^s\) distributes the normalization over the branches.
This yields \(-2q^{m-r}(A_\ell^s-B_\ell^s)\) at one independently of the vertex weights.
Writing \(\delta=v_p(2)\), I obtain the lower bound \((m-r)e-\delta\) in (5).
It is positive since \(n_B\ge2\) gives \(m-r\ge sr\ell\).
Thus \(A_\ell\equiv1\bmod p^e\) forces \(B_\ell\) to be a unit as well.

The row mask supplies the preceding output and the column mask fixes the new output, so each matching is charged once, including the exit through \(y_i\).
Complementing the two masks and the block assignment preserves each exponent.
A zero exponent requires a constant block with matching incoming bits.
The matrix therefore reduces modulo \(p^e\) to the projection on the two constant masks.
Extending representative coordinates by equal or opposite values intertwines each restricted matrix with the full one by an integral map.
Both end vectors reduce to the first coordinate in their respective row and column roles, including when either end block is absent.
This proves (6) separately on each space without dividing by two, even at the dyadic prime and for \(l=2^{k-1}=1\).

### Local estimates

In the common splitting field, monicity and integral coefficients rule out roots of negative valuation by the unique least term.
Reduction of the factored characteristic polynomial gives exactly one simple root above \(1\) for each sign.
All other roots have positive valuation, so evaluation at \(1\) gives \(v(\xi_\pm-1)\ge e\), and \(\chi_\pm'(\xi_\pm)\) is a unit.
The adjugate has image in the simple eigenspace and trace \(\chi_\pm'(\xi_\pm)\).
Dividing gives a commuting rank one projection of trace one, reducing to \(P_1\) modulo valuation \(e\), also for a scalar matrix.
Consequently \(c_\pm\equiv1\) and \(N_\pm=M_\pm-\xi_\pm E_\pm\) has entry valuations at least \(e\).
Since \(N_\pm E_\pm=E_\pm N_\pm=0\), the entire error in (7) is \(x_\pm^{\mathsf T}N_\pm^j y_\pm\).
Every summand has valuation at least \(ej\), independently of the number of summands.

The difference \(B_{j+1}A_j-B_j A_{j+1}\) reduces to \(1\) by (4).
The determinant of the consecutive boundary values in the stated order has valuation \(ek+\delta\).
Inserting (7) changes it by terms of valuation at least \(ej\), since all the other factors are integral.
The blocks are fixed for every auxiliary \(j\), so \(ej>ek+\delta\) is available even when \(\ell=1\).
Removing the unit \(c_+c_-(\xi_+\xi_-)^j\) and dividing by \(\xi_-\) gives (8).
For odd \(p\) this valuation is at least one, and for \(p=2\) it is at least two.
In both cases it exceeds \(1/(p-1)\), so a \(p\)-th power increases the valuation of the difference from one by exactly one by the binomial expansion.
A power prime to \(p\) preserves it by the geometric sum.
It follows that no positive power of \(\eta\) equals one.

### The field and the precision in (11)

For \(x=B_\ell/A_\ell\), factoring \(x^s-1\) and averaging the valuations gives a root \(\rho\) with \(v(x-\rho)\ge r\ell e-1\), allowing infinite valuation if \(x=\rho\).
This lower bound is at least \(e\ell\) and strictly greater than \(v_p(s)\) since \(s\le r\) and \(\log_2 r<r-1\) for \(r\ge4\).
The derivative valuations at the three chosen roots are \(0,0,v_p(s)\).
For a rational approximation with error valuation \(d>w\), where \(w\) is the corresponding derivative valuation, the derivative at the approximation still has valuation \(w\).
The integral Taylor remainder has valuation at least \(2d\), giving a rational Newton iterate of error valuation at least \(2d-w\).
Starting at \(1,1,x\) works even for \(p\mid s\).
Exact roots need no iteration.
Sums, products and inversion at a nonzero limit preserve rational approximability for this same prime.
Every integral element of the generated field therefore has a rational representative modulo the maximal ideal, giving residue field \(\mathbb F_p\).
Adjoining \(\zeta_3\) for \(p=2\) or \(i\) for odd \(p\) costs at most two in degree and residue degree by the relative degree sum.
Thus \(D_K\le 2sl^2\) and \(p^f\le p^2\le b^2\).
The degree of the auxiliary splitting field never enters the estimate.

The expression \(2t^k(B_\ell-\rho A_\ell)\) has valuation at least \(ek+\delta+e\ell\).
Each multiplier \(1\pm\rho t^k\) is a unit, so replacing both boundary values by their leading terms costs errors of valuation at least \(e\ell\).
Division by the unit \((1+\rho t^k)c_-\xi_-^\ell\) yields (11) with the full \(e\ell\).
This argument includes the possibility that the resulting difference vanishes.

### Heights and comparison

I used absolute logarithmic height with the leading coefficient included and both complex embeddings counted.
The place formulas give inversion invariance by the product formula, the exact power rule and subadditivity for products.
For an integer polynomial of degree \(d\), each place contributes at most \(d\) times the local height of the argument plus the log of the coefficient length at infinity.
This proves the evaluation estimate with one global log length term.

A block has \(rn_D/2-k\) internal edges, so including its incoming matching gives exponent at most \(rn_D/2\).
The exit adds at most \(k\), and \(2H=2rh\) covers every entry even with the last block and exit combined.
After clearing by \(D_*=a^{2H}\), each signed term has magnitude at most \(b^{2H}\).
Counting block assignments, the exit mask and the two signs gives at most \(2^{h+k+3}\) terms.
Thus the cleared entries have log size \(O(H\log(2b))\).
The conjugates of the integral eigenvalue \(D_*\xi_\pm\) are bounded by \(l\) times the maximum cleared matrix entry in absolute value.
Division by \(D_*\) still gives \(h_0(\xi_\pm)\ll H\log(2b)\).

An adjugate minor uses \(l-1\) entries and the external row and column add two.
The common scaling \(D_*^{l+1}\) also clears the differentiated determinant.
Expanding before evaluation costs at most \(O(l\log(2l))\) in log length for the permutations, coordinate choices and differentiation, in addition to \(O(lH\log(2b))\) for the products.
Both evaluated polynomials are nonzero by the unit checks.
Their quotient has height \(O(lH\log(2b))\) since \(\log(2l)\le r\log 2\).
Each factor \(1\pm\rho t^k\) costs at most \(\log 2+k\log b\) because \(h_0(\rho)=0\) and \(\gcd(a,b)=1\).
This gives (12), with \(lr\) absorbed into an absolute exponential in \(r\).

If \(\eta^\ell\omega=1\), the exact relation is \(\ell h_0(\eta)=h_0(\omega)\).
For \(d=[\mathbb Q(\eta):\mathbb Q]\ge2\), Voutier gives \(h_0(\eta)>2/(d\log^3(3d))\), also for nonintegral \(\eta\).
For \(d=1\) a nonzero nontorsion rational has height at least \(\log 2\).
Using \(d\le D_K\le 2sl^2\) in this bound proves \(\ell\le C_3^r h\log(2b)\), sufficient for (2).

Otherwise both entries are local units in the field satisfying Yu's (1.2).
The displayed bound on printed page 337 applies with \(n=2\), exponents \(\ell,1\) and \(B_*=\max(3,\ell)\), including multiplicatively dependent entries.
Writing \(e_{\mathfrak p}\) for the ramification index in \(K\), the coefficient contains \(D_K^6 e_{\mathfrak p}\).
Passing from the ideal order to \(v\) cancels \(e_{\mathfrak p}\), leaving the factor \(e=v_p(b)\) in the lower bound (11).
The remaining field and prime factors are bounded by a constant times \(D_K^6\log(2D_K)b^2\) since \(f\log p\ge\log 2\).
Each height maximum including the floor \(\log p\) is at most \(C_5^r h\log(2b)\) for an absolute \(C_5\).
Since \(s,k\le r\), every fixed power of \(D_K\) and \(\log(2D_K)\) is bounded by an absolute exponential in \(r\).
Now \(\log B_*\ll\log(2\ell)\) even at \(\ell=1\), and comparison with \(e\ell\) proves (2) uniformly.

### Full integrality and the earlier families

The graph has no terminal edge.
At the lesser of the terminal weight sum and the smallest nonterminal weight, positivity permits only singletons and possibly the terminal pair.
Each terminal singleton contributes \(-1\).
If the pair occurs, its term \(q^{2r}\) has uniquely lowest valuation at every \(p\mid b\), even in a tie with nonterminal weights.
Full integrality therefore excludes the pair and forces the positive number of nonterminal singletons at that weight to be divisible by \(b^r\).
This checks the use of C1015 v1 and gives \(b^r\le n-2\le s\ell h\).

For \(B'=b^r/(sh)\ge2\), monotonicity of \(x/\log(2x)\) on \([2,\infty)\) bounds \(B'/\log(2B')\) by \(\ell/\log(2\ell)\).
Using \(\log(2B')\le(r+1)\log(2b)\) gives \(b^{r-2}\le C^r s(r+1)h^3\log^3(2b)\).
Taking cube roots and absorbing \(s(r+1)\) gives (3).
For \(B'<2\) the direct estimate \(h>b^r/(2s)\) suffices.
Since \(r-2\ge r/2\), for large \(b\) the lower bound dominates \(b^{r/12}/\log(2b)\).
For any fixed \(A>0\), the logarithmic derivative of \(b^{r/12}/r^A\) is \((\log b)/12-A/r>0\) uniformly on \(r\ge4\) for sufficiently large \(b\).
The minimum at four still diverges after division by \(\log(2b)\).

For a deleted matching the smaller side of the cut loses at most \(m_0\) crossings.
Equality in the lower bound \((r-1)m_0-m_0^2/2\ge m_0\) requires \(r=m_0=4\).
Equality in the remaining comparisons would force two selected vertices in each color and four deleted crossing edges, hence all vertices are ports and the imbalance is zero.
Thus (1) holds, including \(k=1\) and \(k=r\).
The earlier even degree families have \(s=1,2\), no end blocks and \(h=2r\).
Their prefixes give nested cuts for one branch and crossing cuts for two.
Arbitrary positive reweighting preserves the exclusion of full integrality as \(b\to\infty\).
Realizing any fixed number of congruence layers in a graph of varying length remains consistent with this result.

### Source coverage and limits

I found the source identifications and hypothesis matches sufficient for these uses.
I checked the displayed consequence, field condition, height, exponent bound and scope of Theorem 1 in the published Yu99, pages 337–339, and the normalization and Corollary 2 in Voutier's author manuscript, pages 1 and 4.
I accept these results and the cited splitting field, valuation, degree and height formulas at statement scope.
I did not audit the original external proofs.
The use of C933 v4 is confined to field extensions, ideal norms and height formulas.
The earlier finite precision construction identifies the graphs for the application and supplies no required precision estimate in this proof.
This finding covers the stated repeated branches with \(\lambda=q^{-r}\).
It gives no general conclusion for arbitrary successive blocks or other exceptional parameters and supplies no verdict on the common Mahler measure problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope of C1015 v5](../../claims/Yin_C_G1015_v5.md#origin) | I checked how finite prescribed precision motivates the length comparison. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1015_v5.md#statement) | I checked the block hypotheses, arbitrary weights, both implications and their uniform quantifiers. |
| [Finding](#finding) | [Boundary assignments](../../claims/Yin_C_G1015_v5.md#cuts) | I checked the extremal counts, (4), the sign, the factor two and (5). |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G1015_v5.md#transfer) | I checked the matching convention, both ends and the integral restrictions in (6). |
| [Finding](#finding) | [Eigenvalues](../../claims/Yin_C_G1015_v5.md#local) | I checked the projections, error in (7), determinant, (8) and nontorsion at every prime divisor. |
| [Finding](#finding) | [Residue field](../../claims/Yin_C_G1015_v5.md#field) | I checked (9), rational approximation and both degree bounds in (10). |
| [Finding](#finding) | [Multiplicative expression](../../claims/Yin_C_G1015_v5.md#form) | I checked the units, signs and error order in (11), including exact vanishing. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_G1015_v5.md#heights) | I checked the denominators, coefficient lengths, eigenvalue heights and dependence on the mask count in (12). |
| [Finding](#finding) | [Precision](../../claims/Yin_C_G1015_v5.md#precision) | I checked both logarithmic estimates, the coefficient obstruction and the uniform passage to (3). |
| [Finding](#finding) | [Application](../../claims/Yin_C_G1015_v5.md#application) | I checked strictness for deleted matchings and both earlier families. |
| [Finding](#finding) | [C1015 v1 statement](../../claims/Yin_C_G1015_v1.md#statement) | I matched the definition, graph assumptions and size bound in (4). |
| [Finding](#finding) | [C1015 v1 coefficient](../../claims/Yin_C_G1015_v1.md#weights) | I verified the first weight argument for the specified exceptional parameter. |
| [Finding](#finding) | [C1015 v3 statement](../../claims/Yin_C_G1015_v3.md#statement) | I checked the parameter range and the meaning of prescribed finite precision. |
| [Finding](#finding) | [C1015 v3 change of sets](../../claims/Yin_C_G1015_v3.md#cuts) | I verified the color flip for all admissible rational weights. |
| [Finding](#finding) | [C1015 v3 branches](../../claims/Yin_C_G1015_v3.md#branches) | I matched the port graphs and the nested and crossing prefixes. |
| [Finding](#finding) | [C1015 v3 lengths](../../claims/Yin_C_G1015_v3.md#lengths) | I identified the block words and weight choices to which the exclusion applies. |
| [Finding](#finding) | [C933 v4 place formulas](../../claims/Yin_C_G0933_v4.md#weights) | I checked restriction of valuations, relative degree sums and normalized heights. |
| [Finding](#finding) | [BGH21 normalization](../literature/BGH21/Yin_U001.md#normalization) | I checked the ideal order, ramification divisor and prime norm. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked finite splitting for the product over the rationals, allowing repeated factors. |
| [Finding](#finding) | [The26b degree formula](../literature/The26b/Yin_U001.md#the26b-u001) | I checked Tag 09E8 as used through C933 v4 for the relative residue degree. |
| [Finding](#finding) | [Yu99 conventions](../literature/Yu99/Yin_U001.md#prime-ideal-valuation-and-height-conventions) | I checked the normalized order and the absolute height. |
| [Finding](#finding) | [Yu99 bound](../literature/Yu99/Yin_U001.md#fixed-input-logarithmic-bound) | I checked both prime cases, local units, nonvanishing and the full coefficient with two inputs. |
| [Finding](#finding) | [Yu99 page 337](../../literature/pdf/Yu99.pdf#page=1) | I verified the introductory consequence and (1.2) on the published page. |
| [Finding](#finding) | [Yu99 page 338](../../literature/pdf/Yu99.pdf#page=2) | I verified the height definition, (1.8) and (1.9). |
| [Finding](#finding) | [Yu99 page 339](../../literature/pdf/Yu99.pdf#page=3) | I checked that (1.11) concerns the optional improvement. |
| [Finding](#finding) | [Vou96 height bound](../literature/Vou96/Yin_U001.md#height) | I checked the individual degree and positive bound in Corollary 2. |
| [Finding](#finding) | [Vou96 normalization](../../literature/pdf/Vou96--arxiv-v1.pdf#page=1) | I checked the leading coefficient and division by the degree. |
| [Finding](#finding) | [Vou96 Corollary 2](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | I verified the nonzero nontorsion hypothesis and the cubic logarithm. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I matched the place formula with the primitive minimal polynomial height. |
| [Finding](#finding) | [S79 test](../../strategies/Yin_S_G0079.md#test) | I identified the common edge parameter test as context. |
| [Finding](#finding) | [Individual resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited continuation as context only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the restricted conclusion with the unrestricted question about total measure. |
