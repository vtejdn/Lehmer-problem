---
author: Yin
---

# Independent review of the length and block size bounds for repeated branches

## Finding

At 2026-12-31T10:15 UTC I completed an isolated independent review for Sheng Yin of the entire working [C1015 v5](../../claims/Yin_C_G1015_v5.md#statement) with SHA-256 `FD5146F67012E4F7768AA61A07E6495EACEB4E68B9F516BF5B1D949F99CF30C0`.
I find both implications (2) and (3), the uniform consequence and the application to both families correct under the stated hypotheses.
I found no unresolved mathematical or source dependency within that scope.

I reviewed in a fresh agent context and took no part in developing the argument.
The assignment supplied the objective, coordination facts, earlier adoption identifiers and the requested checks.
I formed my initial findings from the candidate, the relevant mathematical bodies with assessment histories withheld and the primary statement of Yu99.
I then compared the fixed input decisions and the relevant parts of R3090, R3094 and R1818 with the cited arguments and checked the source evidence.
No earlier verdict on this candidate or author defense entered the review.

### Counts and the scalar identity

Each port regains one edge, and distinct endpoints, disjoint interiors and the opposite color classes give a simple bipartite graph with degrees $r$, including $sk$ at each terminal.
Connectivity follows through the nonempty matchings and the connected blocks.
For opposite bits the sequence of counts begins and ends at $k,0$ in one order.
The sum of the absolute changes is at least $k$, and a nonconstant block makes the crossing cost strictly greater by (1).
Constant blocks attain $k$ precisely with a single switch, including the two terminal gaps.
Equal bits admit only one assignment of cost zero.
This proves the minimum $r$ and the residues $1,j+u_0+1$ for every $k$, with either, both or neither end block present.

Toggling the left class negates the sign and changes the exponent to $m-r-(c-r\epsilon)$.
At one, weights disappear and the two orientations of each type contribute equally.
The separating product has factor $t^{ks-r}=1$, giving exactly $-2q^{m-r}(A_\ell^s-B_\ell^s)$.
This uses only $t=q^{-1}$ and works at odd and even $r$ for every reduced $a/b$ in the statement.
Since $n_B\ge2$, (5) has positive right side even after losing $v_2(2)$, so the unit $A_\ell$ forces $B_\ell$ to be a unit as well.

### Restricted matrices and separation

The incoming mask accounts for each joining edge once and the exit column accounts for the matching to $v$.
This gives (6) with $t^kB_j$ as the unnormalized opposite entry.
Complementing a subset and both masks preserves the cost.
In either sign space one can fill the two coordinates of each pair by $z,\pm z$ before applying the matrix and then read the representative coordinate.
This uses no inverse of two, even though the signs coincide after reduction at two.
Zero cost in a present block forces both masks and the block to be constant with the same bit.
The restricted matrix is therefore $P_1$ modulo valuation $e$, and the endpoint row and column reduce to the first coordinate also for absent ends.

Monicity forces integral roots locally and the reduced factor at one is simple.
Evaluating the characteristic polynomial at one leaves only $1-\xi_\pm$ with possible positive valuation in its factorization, giving valuation at least $e$ for that difference.
The derivative is a unit.
The commuting adjugate has image in the eigenline and trace equal to the derivative, so the normalized rank-one map is idempotent and reduces to $P_1$ modulo valuation $e$.
Thus $c_\pm$ are units and the residual matrix has entries of valuation at least $e$ and zero product with the projection in both orders.
Its $j$th power gives (7) without any assumption on the other eigenvalues.
For $k=1$ the adjugate and projection are both one and the residual matrix vanishes.

Expanding the consecutive determinant gives $2t^k(B_{j+1}A_j-B_jA_{j+1})$ with the parenthesis congruent to one modulo $p^e$.
The blocks, prime and spectral coefficients stay fixed as the auxiliary $j$ grows.
Taking $ej>ek+v_p(2)$ makes the determinant error strictly smaller in absolute value than the determinant, proving (8) by unit cancellation.
The valuation is at least two for $p=2$ and at least one for odd $p$, strictly above $1/(p-1)$ in both cases.
In the binomial expansion the last term has valuation $p v(y)>1+v(y)$ and the middle terms also exceed $1+v(y)$.
Prime-to-$p$ powers preserve the valuation by the geometric sum, so $\eta$ has infinite order.

### The chosen place and the multiplicative expression

Factoring $x^s-1$ with $x=B_\ell/A_\ell$ gives a factor meeting the average in (9), with $\rho=x$ available in the zero case.
Even for $p\mid s$ the lower bound $r\ell e-1$ exceeds $v_p(s)\le\log_2 r$ and is at least $e\ell$.
For each of the three generators the starting error valuation $d$ exceeds the derivative valuation $w$, which is zero for the two eigenvalues and $v_p(s)$ for $\rho$.
Integral coefficients keep the derivative valuation equal to $w$ at that approximation and bound the Taylor remainder below in valuation by $2d$.
The next rational iterate therefore has excess at least $2(d-w)$ unless it is already exact.
Field operations preserve arbitrary rational approximation, since sufficiently good approximants to a nonzero denominator have its valuation.
Every integral element then has the same residue as a rational integral at $p$.
This proves residue degree one for the joint subfield at this place.

Adjoining $\zeta_3$ at two or $i$ at an odd prime costs at most two in degree and residue degree by the degree sum over primes.
The normalized valuation restricts unchanged because the relative ramification factor multiplies both the ideal order and the order of $p$.
The field used in Yu99 thus has $D_K\le 2sl^2$ and $p^f\le b^2$ even as the data vary.
The ambient splitting field is used only to choose the roots and place.

Expanding $(1-\rho t^k)a_+-(1+\rho t^k)a_-$ gives $2t^k(B_\ell-\rho A_\ell)$.
Both multipliers reduce to one.
The valuation of this expression is at least $e\ell$ by (9), and the substitutions in (7) preserve that lower bound.
Division by the unit $(1+\rho t^k)c_-\xi_-^\ell$ gives (11) in $K$, allowing an exactly vanishing difference.

### Height and precision

The internal edge count is $rn_D/2-k$, and adding the incoming matching gives the claimed exponent bound.
The exit costs at most another $k$, so $D_*=a^{2H}$ clears the entries including the last matrix times its column.
The assignment and mask counts cost $O(h+k)$ in log size on top of $2H\log b$.
Every conjugate of $D_*\xi_\pm$ is an eigenvalue of the same integral matrix and is bounded by the maximum absolute row sum.
Integrality handles all finite places before division by $D_*$, giving $h_0(\xi_\pm)\ll H\log(2b)$.

Each adjugate term with the two exterior factors uses at most $l+1$ denominators, and differentiation of the determinant costs at most a factor $l$ in coefficient length.
After the common scaling, the logarithm of the number of products is $O(l\log(2l))$.
Bounding the polynomial lengths before evaluation and then using the degree times the height of $\xi_\pm$ costs $O(lH\log(2b))$ for each quotient.
The unit checks exclude zero denominators and zero $c_\pm$.
Since $h_0(\rho)=0$ and $h_0(t)=\log b$, the two factors $1\pm\rho t^k$ each cost at most $\log 2+k\log b$ in height.
Together these estimates give (12) with an absolute exponential factor since $k\le r$ and $l=2^{k-1}$.

If $\eta^\ell\omega=1$, inversion and powers give $\ell h_0(\eta)=h_0(\omega)$.
For degree one a nonzero rational of infinite order has height at least $\log 2$.
For actual degree $d\ge2$, Vou96 gives $h_0(\eta)>2/(d\log^3(3d))$ with the leading coefficient included.
Replacing $d$ by $D_K$ weakens the bound and costs at most an absolute exponential in $r$, yielding the stated equality case of (2).

For a nonzero difference I checked the displayed consequence on printed page 337 of Yu99, including the rendered formula, and the definitions and hypotheses on pages 337–339.
With two local units, exponents $\ell,1$ and $B_*=\max(3,\ell)$, the coefficient before the two height factors and $\log B_*$ is
\[
 19(20\sqrt{3}\,D_K)^6 e_{\mathfrak p}
 \frac{p^f}{(f\log p)^2}\log(2\exp(5)D_K).
\]
Here $e_{\mathfrak p}$ is the absolute ramification index in $K$ and cancels in $v=\operatorname{ord}_{\mathfrak p}/e_{\mathfrak p}$.
The field satisfies (1.2) and the displayed consequence uses $\max(h_0,\log p)$ for each input.
It allows multiplicative dependence and requires no improvement under (1.11).
Since $f\log p\ge\log 2$ and $\log B_*\ll\log(2\ell)$ even at length one, (10) and (12) bound the normalized order by the right side of (2) up to enlarging $C$.
The lower bound $e\ell\ge\ell$ gives (2).

### Coefficients and the application

For full integrality the graph before the exceptional edge meets C1015 v1 (3), with $u,v$ opposite, nonadjacent and of minimum separating cut $r\ge4$.
Here $\lambda q^r=1$ exactly.
At the minimum of the terminal weight sum and the nonterminal weights, positivity permits only singletons and possibly the terminal pair.
If present, that pair contributes $q^{2r}$ of strictly least valuation at every $p\mid b$, even in a tie.
It is excluded, and the nonterminal singleton count must be positive and divisible by $b^r$ since each terminal singleton contributes $-1$.
This verifies precisely the $n-2$ conclusion of v1 (4) for arbitrary weights.

Consequently $B'=b^r/(sh)\le\ell$.
For $B'\ge2$ the derivative of $x/\log(2x)$ is positive throughout the comparison interval.
Using $\log(2B')\le(r+1)\log(2b)$ gives $h^3\ge b^{r-2}/(C^rs(r+1)\log^3(2b))$ before absorbing polynomial factors.
For $B'<2$ the direct lower bound $b^r/(2s)$ suffices.
Once $b^{1/12}\ge C$, (3) implies $h\ge b^{r/12}/\log(2b)$.
For a fixed power $A$ the log derivative of $b^{r/12}/r^A$ is $(\log b)/12-A/r$, positive uniformly for $r\ge4$ at large $b$.

For the deleted matching, removing at most $m_0$ crossing edges gives the lower bound in the application for every $1\le k\le r$.
Equality down to the port difference would force $r=m_0=4$ and two selected vertices on each side, all four incident to removed crossing edges.
Both port counts would be two, ruling out equality.
Thus (1) holds, including at the smallest degree and at full width.
The v3 families have $h=2r$ regardless of their weights, with one chain for $s=1$ and independent crossing choices for $s=2$.

### Counterexample checks and source scope

As a finite check I enumerated all subsets in a single deleted-matching block for $r=4,5,6$ and each divisor $k$ of $r$.
I used lengths one through sixteen without end blocks and $(a,b)$ in $\{(1,2),(1,3),(2,3),(3,4),(5,6)\}$.
I summed the counts by incoming and outgoing masks, clearing $a^{r^2}$ per block and $a^k$ at exit, and checked the length one sums directly.
All 720 cases satisfied the two residues in (4), and all 810 consecutive comparisons at denominator primes gave determinant valuation $ek+v_p(2)$.
None met (5) at all denominator primes, including the 240 cases with $n-2\ge b^r$.
These checks supply no uniform estimate.

I accept the established external inputs at statement and convention scope.
I also read Corollary 2 in the cited author edition of Vou96 and used the cited source records for the remaining standard field, valuation and height facts.
I did not audit the original external proofs.
The use of C933 v4 is confined to the place formulas and extension rules.
The finite precision construction in C1015 v3 supplies the application context.
The estimates concern the specified repeated branches and $\lambda=q^{-r}$.
They leave unrestricted changes of block, other exceptional parameters and the common Mahler measure problem open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1015_v5.md#origin) | I checked the distinction between prescribed precision and full integrality on the same graph. |
| [Finding](#finding) | [C1015 v5](../../claims/Yin_C_G1015_v5.md#statement) | I checked the entire statement, both implications, all block and parameter hypotheses and the uniform consequence. |
| [Finding](#finding) | [Boundary assignments](../../claims/Yin_C_G1015_v5.md#cuts) | I checked the minimum cuts, both orientations, the scalar identity and the loss at two. |
| [Finding](#finding) | [Transfer restrictions](../../claims/Yin_C_G1015_v5.md#transfer) | I checked the matchings, both complement signs, the endpoint vectors and width one. |
| [Finding](#finding) | [Local separation](../../claims/Yin_C_G1015_v5.md#local) | I checked the two simple roots, projections, errors, determinant identity and infinite order. |
| [Finding](#finding) | [Residue field](../../claims/Yin_C_G1015_v5.md#field) | I checked the choice of root of unity, simultaneous rational approximation, degree and residue degree. |
| [Finding](#finding) | [Product](../../claims/Yin_C_G1015_v5.md#form) | I checked the signed combination, unit division and possible exact equality in (11). |
| [Finding](#finding) | [Heights](../../claims/Yin_C_G1015_v5.md#heights) | I checked denominators, conjugate bounds, determinant lengths and uniform dependence on the data. |
| [Finding](#finding) | [Precision](../../claims/Yin_C_G1015_v5.md#precision) | I checked the two height arguments, the full coefficient condition and the passage to (3). |
| [Finding](#finding) | [Application](../../claims/Yin_C_G1015_v5.md#application) | I checked the strict port inequality at all widths and the scope of the two exclusions. |
| [Finding](#finding) | [C1015 v1](../../claims/Yin_C_G1015_v1.md#statement) | I matched (1), (3) and (4) with the original graph and the selected exceptional parameter. |
| [Finding](#finding) | [Largest cut](../../claims/Yin_C_G1015_v1.md#largest) | I checked the valuation requirement, which the selected parameter satisfies with equality. |
| [Finding](#finding) | [First weights](../../claims/Yin_C_G1015_v1.md#weights) | I checked the pair and singleton cases of (8) and the precise size bound for arbitrary weights. |
| [Finding](#finding) | [C1015 v3](../../claims/Yin_C_G1015_v3.md#statement) | I checked which families and finite precision conclusions are compared. |
| [Finding](#finding) | [Change of subsets](../../claims/Yin_C_G1015_v3.md#cuts) | I checked the complement identity for the more general reduced fraction used here. |
| [Finding](#finding) | [Two branch families](../../claims/Yin_C_G1015_v3.md#branches) | I checked the port lists, orientations, chain and crossing examples. |
| [Finding](#finding) | [Constructed words](../../claims/Yin_C_G1015_v3.md#lengths) | I checked that the construction varies weights and length on the same underlying block type. |
| [Finding](#finding) | [C933 v4](../../claims/Yin_C_G0933_v4.md#weights) | I checked only the field extension, degree sum and place formulas for absolute height. |
| [Finding](#finding) | [Degree sum](../literature/The26b/Yin_U001.md#the26b-u001) | I checked Tag 09E8 for the separable extension used in the residue degree estimate. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked the ideal order, norm and conversion to a valuation taking value one on the rational prime. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the finite splitting field input for the product of the rational polynomials. |
| [Finding](#finding) | [Yu99 conventions](../literature/Yu99/Yin_U001.md#prime-ideal-valuation-and-height-conventions) | I checked the local unit convention, ideal order and absolute logarithmic height. |
| [Finding](#finding) | [Yu99 estimate](../literature/Yu99/Yin_U001.md#fixed-input-logarithmic-bound) | I checked the explicit varying factors of the introductory consequence with two inputs. |
| [Finding](#finding) | [Yu99, printed p. 337](../../literature/pdf/Yu99.pdf#page=1) | I read the original displayed estimate and field alternatives and checked the powers of degree and ramification. |
| [Finding](#finding) | [Yu99, printed p. 338](../../literature/pdf/Yu99.pdf#page=2) | I checked (1.5), (1.8), (1.9) and the premise of Theorem 1. |
| [Finding](#finding) | [Yu99, printed p. 339](../../literature/pdf/Yu99.pdf#page=3) | I checked that (1.11) concerns the optional improvement. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 for the actual degree and infinite order in the exact equality case. |
| [Finding](#finding) | [Vou96 author edition](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | I checked the hypotheses and positive lower bound in Section 1, Corollary 2, using the height defined on page 1. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the leading coefficient, field independence and division by the minimal polynomial degree. |
| [Finding](#finding) | [Common edge test](../../strategies/Yin_S_G0079.md#test) | I compared the simultaneous coefficient requirement and arbitrary positive weights at this test only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the scope distinction from the unrestricted total measure question only. |
| [Finding](#finding) | [R3090](Yin_R_G3090_v1.md#finding) | After my initial findings I compared the prior coverage of v1 (4) and the possible weight ties. |
| [Finding](#finding) | [R3094](Yin_R_G3094_v1.md#finding) | I compared the prior coverage of the v3 branches, scalar orientations and prescribed lengths. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | I compared the prior coverage of the extension and height conventions of C933 v4. |
