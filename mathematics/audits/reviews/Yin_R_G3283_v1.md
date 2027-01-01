---
author: Yin
---

# Three tests for completing a prescribed Taylor tail in C1025 v6

## Finding

I found no mathematical gap in (2), (5), (6)–(8) or the supporting comparisons and qualifications of [C1025 v6](../../claims/Yin_C_G1025_v6.md#statement).
This finding covers the entire intermediate proof and makes no Task assessment.
The rounding obstruction concerns one lift and one basis.
The obstruction for all algebraic integer lifts uses the different unit in (8).

At 2027-01-01T11:08 UTC I completed this review as a separately delegated Codex agent for Sheng Yin, the human record author.
I worked in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed target, review questions, mathematical objective, operating limits and startup facts.
I checked the entire working file `mathematics/claims/Yin_C_G1025_v6.md` at SHA-256 `806121B3A7F774FB191C96441CEB23F1C8B0AFE7234C34D137384D919C2E1348`.
The digest covers the candidate bytes alone.
I formed my initial findings from the candidate and the relevant mathematical bodies of its dependencies with assessment histories withheld.
I then checked the applicable input decisions, earlier findings and local source evidence.
I received no development dialogue or author defense.

### Lengths, heights and determinants

The inverse of $X$ modulo $P$ is integral because $P(0)=1$.
After reduction to $R_0$, the coefficients of $J_0$ in $Y=R_0+PJ_0$ change just the first $\ell-d+1=2u+1=L-d$ Taylor positions, bijectively and integrally.
The first fixed position is $\ell-d+1$ when counting from zero.
For $Y=X^s+PJ$ the uncorrected entries are $p_{j-s}$, with zeros for $j<s$.
In the centered prescription it is the added list that has reflection symmetry.

At one embedding the positive boundary norm of $(P,Y)$ has continuous logarithm by the prescribed nonvanishing.
The exponential of the analytic Poisson integral of that logarithm has value $e^{h_2}$ at zero and modulus tending uniformly to that norm on concentric circles.
Cauchy–Schwarz on those circles and integration of the squared Taylor moduli with weights $r^{2j}$ give the contraction as $r$ increases to one.
Truncation preserves it and formal multiplication gives $L_N(P/O)[I_N\ \ A_N]$ exactly.
The squared modulus of the triangular determinant is $e^{-2Nh_2}$, so $\det(I+A_NA_N^*)\le e^{2Nh_2}$.
This proves the upper estimate for the actual real coefficients without an arithmetic hypothesis.

For the lower estimate in C904 v343 the number of full shift columns is $N-d-\ell=\ell$.
The last $\ell$ denominator rows and last $d$ numerator rows vanish on these columns.
On the remaining columns reversing both orders gives cancelling signs and the monic quotient basis leaves multiplication by $Y$ modulo $P$.
Its determinant is the product of the prescribed values, including for a short numerator.
Keeping these rows in the Gram expansion retains the squared modulus of that product times the full shift Gram determinant.
Each squared orthogonalization distance is at least $e^{2h_2}$ by the integral with a monic multiplier of nonnegative logarithmic measure.
The resultant has modulus one for both prescribed residues here.
The finite coefficient maxima of the integral pair are one by monicity, and the mean counts each complex embedding with equal weight.
Thus $h\le h_2\le h+\frac12\log 2$ gives (9) with $N/\ell=2+d/\ell$.
A rational lift with denominators could have additional finite costs.

### The real lift for every eligible polynomial

At $\gamma=r\omega$ the two averages in the numerator of $K_\gamma$ take exactly the denominator values.
On the circle their product is a squared modulus, and the product in the denominator is at least one by Cauchy–Schwarz.
These facts allow repeated directions and place every $K_\gamma$ in $[0,1]$ there.
The product defining $1-V$ vanishes at each node, while conjugation and inversion separately permute its factors.
The Laurent radius is at most $db(M-1)\le (1/10+o(1))d^5<s$.
Consequently $X^sV$ is a real polynomial of degree at most $2s$ with the right residue by simplicity.
Reversal at degree $2s$ cancels the reciprocal factor $P$ and gives the claimed symmetry at nominal degree $2u$.
Integrating $V^2\le\sum_\gamma K_\gamma$ against probability arclength bounds the squared coefficient norm by $d/M$.

Outside the arcs every geometric average has modulus at most $1/2$ and every linear factor has modulus at least $2/M$.
The latter estimate uses the distance to the nonnegative ray, which is one beyond angle $\pi/2$.
The logarithm of the ratio bound is at most $\log d+(3-10\log 4)d\log d\le-d\log d$ eventually.
On the union of mass $\delta\le 2d/M$, the integral of each $\log^+(1/|X-\gamma|)$ is at most the centered integral of $\log(\pi/|\theta|)$, equal to $\delta(1+\log(1/\delta))$.
This bound increases with $\delta$ up to one.
Together with $|Y_{\mathbb R}|\le1$ it gives $O(d^2\log M/M)=O((\log d)^2/d)$ for the exceptional contribution.
All constants are uniform even when arcs overlap or nodes approach the circle.

### The fixed polynomial and the symmetric representative

Expanding $t^5f(t+t^{-1})$ gives the nine nonzero coefficients of (3) and $P_0(1)=-1$, $P_0(-1)=1$.
The reduction of $f$ takes value one at both elements of the binary field and has remainder $x$ modulo its unique irreducible quadratic.
This excludes every proper factorization of a quintic there, and monicity and Gauss's lemma give irreducibility over the rationals.
I recomputed all ten entries of the isolation table by exact integer evaluation of $10^{15}f(m/1000)$ at the stated endpoints.
They agree, with successive sign pairs $(-,+),(+,-),(-,+),(+,-),(-,+)$.
The negative images of $x_5^2-4$ at four real embeddings force a quadratic extension of the degree-five field.
This proves the degree ten and the four neutral inverse pairs, and the monotonicity of $t+t^{-1}$ for $t>1$ gives $11/10<\alpha<2$.

For a proper degree-$j$ monic factor of $t^p-\alpha$ the product of its roots has $p$th power $\alpha^j$ with no sign.
Coprimality of $j,p$ would give a $p$th root of $\alpha$ in $K=\mathbb Q(\alpha)$.
Its monic integral minimal polynomial would have degree at most ten and coefficient sum at most $3^{10}$ since every conjugate has modulus at most two.
The resulting finite list of roots permits at most one exponent per root by absolute values.
Thus adjoining a $p$th root gives degree $10p$ over the rationals for all sufficiently large primes.
Subdivision of the circle into $p$ equal arcs preserves the logarithmic mean $\log\alpha$ under substitution.

The sign $H(-1)=-1$ makes the singularity of $B$ at $-1$ removable.
Its residues are $b_r$, with no polynomial part, and $B(1/t)=tB(t)$ gives (10).
The finite exterior expansion starts with $-1/r$ and leaves $(t/r)^{n+1}/(t-r)$, including the circle poles.
The interior expansion starts with $t^{-1}$ and leaves $(r/t)^n/(t-r)$.
Multiplying by $t^{-5}P_0$ shifts the degree-nine quotients to $[n-4,n+5]$ and $[-n-5,-n+4]$ respectively.
Inversion interchanges the intervals, and $|r^{-n-1}|\le1$ in the exterior sum and $|r^n|\le1$ in the interior sum keep all coefficients bounded.
Since $s=p(n+5)$, the two groups after translation lie in $[0,9p]$ and $[2s-9p,2s]$ on the $p$-spaced positions.
This verifies the sparse real representative and the bounded $h_2$ estimate separately from the lift in (2).

### The rounding choices and their limits

The prescribed blocks occupy the ends of a list of length $a+L+b$, distinct from the matrix size $N$.
For $a=b=d+1$ they leave exactly the middle indices $a$ through $a+L-1$ and satisfy $a+b\le L/d^2$ eventually.
At threshold $d^2>2\sqrt2\,e^2d$ the test in C986 v25 applies to $P$ itself since $\deg P<L$ and $\|P\|_2=3$.
Thus $PC$ divides $P$ and $C=1$.
Monic division identifies the fitting shifts of $P$ with the standard integral basis in quotient length $2pn+1$, each shift having norm three.
Subtracting the reference solution leaves middle quotient $-X^{pn}G_n(X^p)$, so only indices $p(n+j)$ for $-n\le j\le n$ can change.
Negation interchanges floor and ceiling, and adding $X^s$ recovers precisely the numerators in (5).
The bounded individual coefficients and $\|P\|_1=9$ give the claimed $O(n+1)$ coefficient sum for every rounding.
The uncorrected monomial has modulus one on the circle and hence bounded normalized cost.

For fixed $i$ we eventually have $j=n-i\ge1$.
At index $-j$ the interior term is $b_{\alpha^{-1}}\alpha^{-(j-1)}$ and each reflected exterior term is $-b_r r^{-j-1}$.
The two real contributions decay.
Conjugate pairing leaves exactly the phases $\beta_a^{-n-1}\beta_a^i$ with the minus sign and factor two in (12).
Compactness permits one limiting vector $w$ for every fixed index.

Sending $\beta_a$ to $\alpha$ in the splitting field sends its omitted inverse to $\alpha^{-1}$ and every other chosen root to the circle.
A root of unity remains of modulus one, so taking moduli gives $\alpha^{m_a}=1$ and forces $m_a=0$ in any torsion relation.
For every positive step $h$ the nonconstant character ratios raised to $h$ therefore differ from one.
The finite geometric averages vanish in the limit on every such progression, even after deleting a finite prefix.
A missed open box would bound the product of the four kernels by $\delta^m$ for some $\delta<1$, whereas its mean tends to $(4^{-m}\binom{2m}{m})^4\ge(2m+1)^{-4}$.
Taking large fixed $m$ proves density, and multiplication by any limiting phases preserves the full range $[-A,A]$.

Differentiation at $\beta_1$ gives the factor $|\beta_1-\bar\beta_1|=\sqrt{4-x_1^2}$ times the four root differences.
I verified $4000000-1886^2=443004<666^2$ and $114000<338^2$.
The five upper numerators in the derivative estimate multiply to $3986268960845268< (41/10)10^{15}$.
Thus the first pair alone gives $A>20000/13858>1$.

### Bounded presentations and eventual periodicity

For both applications of C904 v284 the input height is that of the given pair, with a single coefficient choice for all embeddings.
For a fixed ceiling $H_0$ the bounds $m_0=N(H_0)$ of that result and $B_0=m_0(H_0+1)$ depend only on the ceiling.
To check uniformity, the one-variable analytic division gives two series of squared norms at most one each, so their averaged mass is at most two.
The translate argument captures disjoint sets of mass greater than $\epsilon$ at each enlargement, hence uses at most $\lceil2/\epsilon\rceil$ enlargements independently of field degree.
For rank $q$ the first independent rows are selected over the original field.
Analytic division scales their maximal minors by $e^{-qL_\sigma}$ at embedding $\sigma$, since earlier rows are already spanned and $L_\sigma$ is the local logarithmic mean.
The product formula and finite determinant bound give a mean log modulus at least $-qH_0$ for a fixed nonzero divided minor.
At full column rank at least a quarter of the retained rows have mean square at most $\epsilon=e^{-16(H_0+2)}$.
The row bound then gives at most $q(\frac18\log\epsilon+\frac12\log 2)<-qH_0$, a contradiction.
The signed minors of a column basis and one further column give the relation over the same field.
The column norm bounds after division and the finite maxima control their joint projective height.
This argument imposes no degree bound on the pair.

A bounded subsequence of normalized rounding costs would bound $h$ by (9).
Dividing (4) by $P$ gives $X^{pn}\widehat G(X^p)=X^s/P-Y/P$ almost everywhere.
The positive part of the logarithm of the modulus of this difference integrates to at most $\log 2+I(1/P_0)+h-\mu$ by the triangle inequality and substitution.
The fixed logarithmic singularities are integrable.
This bounds the height of $(Z_n,1)$ for $Z_n=t^n\widehat G$.
For $Z_n\ne0$, shifting both parts of $Z_nV_n=U_n$ to make $V_n$ have order zero keeps $U_n$ polynomial.
Primitive joint clearing over $\mathbb Q$ turns the projective height bound into a coefficient bound, and $(0,1)$ works for $Z_n=0$.

The three lists now take values in fixed finite sets.
On a diagonal subsequence each coefficient stabilizes, and a limit with more than the allowed number of nonzero entries in either short list would already exceed the bound at a finite stage.
Thus $V(0)\ne0$ and $ZV=U$ coefficientwise with $U,V$ polynomials.
Beyond $\deg U$ the last $\deg V$ entries determine the next one.
Finitely many states give eventual periodicity, with a zero tail for a constant denominator or zero numerator.
Each limiting rounding error has modulus at most one, including at a limiting integer.
On a tail of one period class this traps (12) in a closed interval of length two, contradicting density since $2A>2$.
Every failure of the minimum in (5) to diverge would supply such a bounded subsequence, irrespective of dependence between rounding choices.

### The unit, phases and real interpolation

Here $v_0=x_5-2\in(0.026,0.027)$, $\alpha v_0<1$ and $2-x_a>1$ at every neutral pair.
A putative relation $v_0^m=\alpha^j$ with $m>0$ fails in modulus at a neutral conjugate.
Hence the fractional parts of $k\log_\alpha v_0$ are dense in every tail by the one-circle character argument.
The expression in (6) is $\alpha$ to this fractional part, including for negative logarithms.
The target lies strictly inside $(1,\alpha)$ since $11^{11}>2\cdot10^{11}$.
This gives a sequence of positive integers tending to infinity.

Both $t$ and $t-1$ are units by the constant and evaluation identities of $P_0$.
The product of $t^{-2k-1}(t-1)^{2k}$ over the ten roots has modulus one and occurs to the $p$th power for $P$.
At a root over $\beta_1$ its modulus is $(2-x_1)^k>1$, excluding either sign of every monomial, including negative exponents.
The low block $-(X^p-1)^{2k}$ has degree $2kp<a$ and absolute coefficient sum $4^k$.
Moving it to the other side and dividing by $X^{(2k+1)p}$ gives $Y\equiv S_k(t)$ with the required sign.
The high block starts at $a+L$ and has length $d+1$.
Since $k\le\log p$, these two lengths sum to $O(p\log p)\le L/d^2$ eventually.
The two fixed integral multiplication matrices bound the reduced coefficient sum by $\exp(O(k))=d^{O(1)}$.
Substitution gives degree at most $9p<d$, so monic division gives uniqueness.

Each $E_r$ equals one at its own node and zero at the other nine, and the extra power is one at its own neutral node.
Pairing gives real coefficients and $p(9+k^4)\le\ell$ eventually.
The two real values are bounded by $\alpha(\alpha v_0)^k$ and the other eight by $4^k$.
Each power has absolute coefficient sum one.
For angular distance at least $20k^{-3/2}$ the squared cosine bound gives the power at most $e^{-200k/\pi^2}$, which absorbs $4^k$.
The eight linear factors there give $|P_0|\gg k^{-12}$ since the two real roots stay a fixed distance away.
The exceptional arcs have mass $O(k^{-3/2})$, giving $O(k^{-1/2})$ for the numerator logarithm and $O(k^{-3/2}\log k)$ for the reciprocal denominator logarithm.
Substitution preserves this integral, so $0\le h_2-\mu=o(1)$ and the same compression proves (7).

### Descent with the prescribed values

Take any sequence satisfying (6) and any primes $p\ge e^k$.
If the first infimum stayed bounded on a subsequence, choosing a lift with height less than the infimum plus one there would give a uniform ceiling.
Their fields and degrees may vary without bound.
The presentation $YV=PU$ forces $P\mid V$ by evaluation at all simple roots.
The largest $r$ with $P^r\mid V$ is the minimum order at these roots even over a splitting field.
For $m'$ nonzero terms the powers from zero through $m'-1$ of $X\,d/dX$ at a nonzero root give the invertible power matrix of the distinct exponents times a nonsingular diagonal.
Thus $1\le r<m_0$.

The identity $PU-S_kV=(Y-S_k)V$ gives divisibility by $P^{r+1}$ with the stated sign.
Clearing Laurent powers is reversible modulo every power of $P$.
At fixed supports these two divisibilities are rational linear constraints on the concatenated vector, keeping coincident exponents in different polynomials as separate coordinates.
The excluded condition $P^{r+1}\mid V$ is also a rational subspace.
Extension preserves height since the relative local degrees sum to the extension degree above each prime and each complex embedding repeats that many times.
For conjugate rank $b$ the maximal minors have projective height at most $bB_0+\log(b!)$ by local determinant expansion.
Pivot normalization is unique in the invariant span, so its rows are rational and their entries are signed minor ratios or zeros.
Primitive clearing gives logarithmic coefficient sum at most $\log m+bB_0+\log(b!)$ for $b\le m\le m_0$.
All rows satisfy both divisibilities and at least one avoids the excluded subspace, since otherwise their span would contain only excluded vectors.
Only (14) is needed after selecting that row.

### Large gaps and the two infima

The Laurent ring is free over $\mathbb Q[t,t^{-1}]$ with basis $1,X,\ldots,X^{p-1}$ for $t=X^p$.
The three conditions in (14) therefore allow us to choose a component with exact denominator order $r$ and the numerator congruence in (15).
Indeed $P_0^r\mid P_0U_j$ first, and cancellation gives $U_j/P_0^{r-1}\equiv S_k(V_j/P_0^r)$ modulo $P_0$.
Irreducibility over the rationals makes the denominator value at $\alpha$ nonzero, and the unit forces exact numerator order $r-1$.

The component index may change with $p$.
The bounds permit passage to a subsequence fixing $r$, both term counts and both ordered lists of nonzero integer coefficients.
Each of the finitely many successive exponent differences can be fixed or made to tend to infinity on a common subsequence.
Within each resulting group the shifted polynomial $D_i$ is fixed, including for a single isolated term.
After division by the shift power of the last group with $D_i(\alpha)\ne0$, all earlier groups tend to zero in value and later groups contribute zero exactly.
This works for one group and for arbitrarily slow divergence of the gaps.
Hence vanishing of the sum forces every group to vanish at $\alpha$.
Dividing each fixed group by $P_0$ preserves its shift and the separation, so the argument iterates through all required divisions, including zero divisions for $r-1=0$.
At the two final nonzero evaluations the ratio is $c\alpha^{m_k}(1+o(1))$ for fixed nonzero $c\in K$ and an integer difference of shifts $m_k$.

The multiplier $\alpha^{k+1-\lfloor k\log_\alpha v_0\rfloor}$ cancels $\alpha^{-k-1}$ and gives exactly the sequence in (6).
A finite positive limit bounds the combined integral exponent in both directions, so a constant subsequence would put $2^{1/11}$ in $K$.
Its multiplication determinant $a\in\mathbb Q$ would satisfy $11\operatorname{ord}_2(a)=10$, which is impossible.
This proves divergence with no degree cutoff for $T$.
The second infimum in (8) is at least the first by (9) applied only to the degree-limited lifts.

### Extent of the conclusion and source evidence

For every admissible monomial lift the prescribed values persist over every embedding, and all roots are nontorsion by irreducibility and positive measure.
The whole simple pole class in C904 v309 is therefore $P_1=P$, with exponent one.
The order selection in that argument uses complete realized classes and the height ceiling $A=Q_{2\ell+d}/\ell$.
Its absolute bound $\mu\gg(1+A)^3e^{-36A}$ excludes every bounded subsequence along $\mu\to0^+$, even with varying lengths, shifts and fields.
The real estimate (2) tends to zero after determinant normalization along such inputs.
The record criterion asks for an infinite subsequence on each shrinking record sequence, allowing a sequence-dependent cost bound.
The substitutions in (5) and (8) keep $\mu=\log\alpha$ fixed and taking the $p$th power drops degree from $10p$ to ten.
These examples supply no bounded integral construction on shrinking strict records.

I found adequate local source evidence for the uses below.
Den09 supplies the normalized logarithmic integral, and Hay59 (1.2) after removing powers at zero gives the root sum with the leading coefficient, multiplicities and integrable boundary zeros.
The malformed general display recorded in the Hay59 inspection does not enter this calculation.
I used the full circle at the top of Sha23 p. 97 and only the polynomial coefficients in the first row of McM02 Table 6.
I checked the cited content, resultant and splitting-field conventions at the recorded statement scopes.
I did not re-audit the original external proofs or the entire upstream chain.

For the five C904 versions, C986 v25 and C1025 v3 and v4 the mathematical bodies through the last prose newline match the corresponding review digests below.
I checked the conjugation argument of C345 v674 directly.
The C147 v199 and v203 bodies match the later digests in R2221, which differ from the original review digests.
I checked the needed analytic and translate arguments in the present bodies.
I used the reviewed shift and complete order-class estimates at the precise scopes in C904 v309.
The separate bounded length factor theorem used for C904 v309 (3) is unnecessary here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1025_v6.md#origin) | I checked the two-block comparison and the fixed-polynomial motivation. |
| [Finding](#finding) | [Three tests](../../claims/Yin_C_G1025_v6.md#statement) | I checked all hypotheses, simultaneous choices, lengths and conclusions (1)–(8). |
| [Finding](#finding) | [Costs](../../claims/Yin_C_G1025_v6.md#costs) | I checked the exact tail, the one-embedding bound and both directions of (9). |
| [Finding](#finding) | [Real lift](../../claims/Yin_C_G1025_v6.md#peaks) | I checked the node values, symmetry, support, norm and both integral regions. |
| [Finding](#finding) | [Roots](../../claims/Yin_C_G1025_v6.md#roots) | I verified the table, both irreducibility arguments and the fixed measure. |
| [Finding](#finding) | [Symmetric lift](../../claims/Yin_C_G1025_v6.md#symmetry) | I verified the residues, signs, truncations, two support intervals and costs. |
| [Finding](#finding) | [Rounding basis](../../claims/Yin_C_G1025_v6.md#cell) | I checked both blocks, the divisor, the coordinates and all allowed choices. |
| [Finding](#finding) | [Phases](../../claims/Yin_C_G1025_v6.md#oscillation) | I checked (12), density on every progression and the strict amplitude bound. |
| [Finding](#finding) | [Periodicity](../../claims/Yin_C_G1025_v6.md#periodicity) | I checked the bounded rational lists, limiting recurrence and uniform contradiction. |
| [Finding](#finding) | [Unit](../../claims/Yin_C_G1025_v6.md#unit) | I checked (6), the unit and resultant, the signed block and the reduced cost. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G1025_v6.md#interpolation) | I checked the degree, real and neutral values and all estimates for (7). |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G1025_v6.md#descent) | I checked (13)–(14), the rank bound and the simultaneous rational constraints. |
| [Finding](#finding) | [Separated groups](../../claims/Yin_C_G1025_v6.md#patterns) | I checked (15), iterated division, the exponent limit and both infima. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1025_v6.md#limits) | I checked the full monomial quantifiers and the restrictions of both examples. |
| [Finding](#finding) | [C904 v343 comparison](../../claims/Yin_C_G0904_v343.md#statement) | I used (1)–(4), the centered prescription (7) and the uniform bound (8). |
| [Finding](#finding) | [C904 v343 graph](../../claims/Yin_C_G0904_v343.md#graph) | I checked the triangular determinant and the squared minors. |
| [Finding](#finding) | [C904 v343 upper bound](../../claims/Yin_C_G0904_v343.md#upper) | I used the initial section for complex coefficients with constant term one in the denominator. |
| [Finding](#finding) | [C904 v343 resultant](../../claims/Yin_C_G0904_v343.md#complement) | I checked the complementary rows, reversal signs and full shift distances. |
| [Finding](#finding) | [C904 v343 tail](../../claims/Yin_C_G0904_v343.md#tail) | I used the integral bijection through index $\ell-d$. |
| [Finding](#finding) | [C904 v343 centering](../../claims/Yin_C_G0904_v343.md#shift) | I checked the Laurent shift and symmetry of the added coefficients. |
| [Finding](#finding) | [C904 v343 record test](../../claims/Yin_C_G0904_v343.md#records) | I checked the full orbit and the sequence and subsequence quantifiers. |
| [Finding](#finding) | [C904 v338 compression](../../claims/Yin_C_G0904_v338.md#compression) | I used the analytic exponential and contraction at scale one. |
| [Finding](#finding) | [C904 v313 places](../../claims/Yin_C_G0904_v313.md#places) | I checked (7), finite maxima and the weights under field extension. |
| [Finding](#finding) | [C904 v284 presentations](../../claims/Yin_C_G0904_v284.md#statement) | I applied (1)–(2) over the rationals and over varying fields. |
| [Finding](#finding) | [C904 v284 minors](../../claims/Yin_C_G0904_v284.md#rows) | I checked the two height bounds on the first independent rows. |
| [Finding](#finding) | [C904 v284 shifts](../../claims/Yin_C_G0904_v284.md#translates) | I checked the common mass, rank contradiction and signed relation. |
| [Finding](#finding) | [C904 v309 heights](../../claims/Yin_C_G0904_v309.md#statement) | I checked the normalization of joint projective height. |
| [Finding](#finding) | [C904 v309 rational rows](../../claims/Yin_C_G0904_v309.md#descent) | I applied (5)–(6) to one joint vector of coefficients. |
| [Finding](#finding) | [C904 v309 pole order](../../claims/Yin_C_G0904_v309.md#orders) | I checked the invariant pole hypothesis of (7). |
| [Finding](#finding) | [C904 v309 common shifts](../../claims/Yin_C_G0904_v309.md#box) | I checked the dependence on the height ceiling in one variable. |
| [Finding](#finding) | [C904 v309 minima](../../claims/Yin_C_G0904_v309.md#minima) | I checked that the two minima recover the common pole orders. |
| [Finding](#finding) | [C904 v309 selection](../../claims/Yin_C_G0904_v309.md#shortening) | I checked (10) at cofactor one and the absolute bound for complete classes. |
| [Finding](#finding) | [C345 v674 independence](../../claims/Yin_C_G0345_v674.md#discrepancy) | I used only conjugation with one representative per pair. |
| [Finding](#finding) | [C986 v25 divisor](../../claims/Yin_C_G0986_v25.md#statement) | I checked the threshold and length for the short multiple $P$. |
| [Finding](#finding) | [C986 v25 selection](../../claims/Yin_C_G0986_v25.md#selection) | I checked why the cofactor one rules out any added factor. |
| [Finding](#finding) | [C1025 v3 division](../../claims/Yin_C_G1025_v3.md#division) | I checked the two unit pivots and disjoint forced quotient blocks. |
| [Finding](#finding) | [C1025 v4 blocks](../../claims/Yin_C_G1025_v4.md#statement) | I matched both prescriptions to the original length conditions. |
| [Finding](#finding) | [C1025 v4 growth](../../claims/Yin_C_G1025_v4.md#growth) | I checked the common leading slope in (4). |
| [Finding](#finding) | [C1025 v4 volume](../../claims/Yin_C_G1025_v4.md#quotient) | I checked cancellation of the two measure terms in (6). |
| [Finding](#finding) | [C1025 v4 correction](../../claims/Yin_C_G1025_v4.md#correction) | I checked the zero correction for trivial cofactor. |
| [Finding](#finding) | [C1025 v4 basis](../../claims/Yin_C_G1025_v4.md#basis) | I checked the allowed norm and the rounding coordinates. |
| [Finding](#finding) | [C147 v199 analytic input](../../claims/Yin_C_G0147_v199.md#separation) | I checked the common denominator used for the row estimates. |
| [Finding](#finding) | [C147 v203 translate input](../../claims/Yin_C_G0147_v203.md#shifts) | I checked disjoint mass capture and the terminal box size. |
| [Finding](#finding) | [C147 v310 exterior sum](../../claims/Yin_C_G0147_v310.md#shifts) | I checked (2) for the retained rows in the gap argument. |
| [Finding](#finding) | [C147 v303 order classes](../../claims/Yin_C_G0147_v303.md#statement) | I matched (2) to weights on realized complete classes. |
| [Finding](#finding) | [C147 v303 lower bound](../../claims/Yin_C_G0147_v303.md#iteration) | I checked the scope of the final selection estimate. |
| [Finding](#finding) | [L470 v1](../../ledger/Yin_L_G0470_v1.md#real) | I checked the fixed-polynomial real approximation as motivation only. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logs and Haar probability in arXiv 0905.0604v1, Section 1. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction for a Laurent polynomial after removal of its monomial. |
| [Finding](#finding) | [Hay59 (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the centered formula and boundary treatment on TIFR pp. 3–4. |
| [Finding](#finding) | [McM02 Table 6](../literature/McM02/Yin_U002.md#small-canonical-spectrum) | I matched all coefficients to row one on published p. 180. |
| [Finding](#finding) | [JT26 Section 2](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic product convention in arXiv 2610.33631v1. |
| [Finding](#finding) | [Sha23 p. 97](../literature/Sha23/readme.md#fourier-scope) | I used full-circle orthogonality at the top of the page. |
| [Finding](#finding) | [Hun74 Lemma III.6.11](../literature/Hun74/readme.md#primitive-products) | I checked primitive products over the integers on pp. 162–163. |
| [Finding](#finding) | [Mil22 orbit](../literature/Mil22/readme.md#finite-splitting-field) | I checked Theorem 3.10 and Remark 3.14 in the 2022 edition for the conjugates and fixed field. |
| [Finding](#finding) | [R2961 v1](Yin_R_G2961_v1.md#finding) | I checked coverage of the two determinant bounds, tail and record test. |
| [Finding](#finding) | [R2946 v1](Yin_R_G2946_v1.md#finding) | I checked coverage of the radial contraction. |
| [Finding](#finding) | [R2875 v1](Yin_R_G2875_v1.md#finding) | I checked coverage of place weights and extension. |
| [Finding](#finding) | [R2221 v1](Yin_R_G2221_v1.md#finding) | I checked coverage of the joint bounds and the later input digests. |
| [Finding](#finding) | [R2861 v1](Yin_R_G2861_v1.md#finding) | I checked coverage of rational rows and the separate whole-orbit estimate. |
| [Finding](#finding) | [R562 v811](Yin_R_G0562_v811.md#finding) | I checked coverage of the omitted inverse argument. |
| [Finding](#finding) | [R2743 v1](Yin_R_G2743_v1.md#finding) | I checked coverage of the initial cofactor restriction. |
| [Finding](#finding) | [R3274 v1](Yin_R_G3274_v1.md#finding) | I checked coverage of the volume quotient and trivial cofactor case. |
| [Finding](#finding) | [R3275 v1](Yin_R_G3275_v1.md#finding) | I checked coverage of the correction and integral basis in the same interval. |
| [Finding](#finding) | [R3268 v1](Yin_R_G3268_v1.md#finding) | I checked coverage of nominal reversal and feasibility. |
| [Finding](#finding) | [R3269 v1](Yin_R_G3269_v1.md#finding) | I checked the two end recursions and the limit of the separate example. |
| [Finding](#finding) | [R2544 v1](Yin_R_G2544_v1.md#finding) | I checked coverage of the lower bound for complete selections. |
| [Finding](#finding) | [R2554 v1](Yin_R_G2554_v1.md#finding) | I checked coverage of the exterior estimate for arbitrary retained indices. |
