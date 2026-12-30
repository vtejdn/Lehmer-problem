---
author: Yin
---

# Independent review of denominator heights for quadratic interpolation on a trace block

## Finding

At 2026-12-30T13:22 UTC I found **no mathematical gap** in the full statement and argument of [C904 v320](../../claims/Yin_C_G0904_v320.md#statement), including (2)–(4) at their respective scopes.
I reviewed the entire working file `mathematics/claims/Yin_C_G0904_v320.md` with SHA-256 `11F39229C10E2011073EF86B6EE5ED78AB006C407DBC3FF5BDCB2E51FBF46383`.
Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed candidate, review questions, Task context and startup facts.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited Claims with assessment histories and selectors withheld.
I then checked the relevant decisions, earlier findings and local source evidence at the interfaces used below.
I used no development dialogue or author defenses.
This intermediate review makes no Task assessment.

### Records, norms and the two evaluations

The strict drop uses the total natural logarithmic measure over all nonzero integer competitors through the specified degree.
On the stated tail the inverse pairs are distinct and the stabilizer of a node preserves its block.
Thus $E\subseteq\mathbb Q(t_i)$ with relative degree $b$, so $t_i+a$ avoids both branch values for every allowed $a$.
Both branches are units and $d_i\ne0$.
The conjugate blocks occur equally often and partition the roots after substitution of $t$.
Their nonnegative measures sum to $\mu$, giving $\bar m(D)=\mu/u$ and the separate bound $\sum_i R(\sigma t_i)\le\mu$ at every embedding.

Recovering coefficients in descending degree after $T\mapsto t$ preserves the finite maximum in both directions.
Local scaling and multiplication of nonzero reductions give its multiplicativity.
With both complex embeddings counted and integer orders weighted by the log residue field size, the scalar product formula cancels the leading coefficient in (5).
A rational solution of $Z(w-Z)=1$ over any coefficient field would have constant denominator in lowest terms and then both polynomial factors would be units.
Their sum has degree one, a contradiction valid also in characteristic two.
After scaling by a coefficient of modulus $p_v$, either the reduced second entry vanishes and the first has nonzero square, or this argument applies to the quotient.
Consequently $\|F\|_v=\|C\|_v=p_v^2$ even for fractional coefficients and common factors.
The same reasoning in characteristic zero and the distinct node equations justify the nonzero factorization $F=DC$ and (6).

In $qq^\ast$ the highest exponent is the difference of the extreme exponents of $q$, with a unique nonzero product at that exponent.
This gives width $b+e$ even with cancellations in $A-YB$.
At the inverse of a chosen branch the value is $d_iB(t_i)\ne0$.
Each remaining factor pairs with its image under inversion to give $-\beta(T-v_\beta)$.
This counts repeated and shared roots, two copies for a reciprocal pair and one trace factor per copy at either ramification point.
The identity $y^{-1}-\beta=(1-y\beta)/y$ gives the full offset in (8).

For each linear factor the pointwise bound $1+|\alpha|$ and mean logarithm $\log^+|\alpha|$ give $\int\log^-|X-\alpha|\,d\nu\le\log 2$.
This proves (9), including boundary zeros.
Solving the two linear equations costs at most the factor $2(1+|y|)/|y-y^{-1}|$.
The two factors of $\Delta(t)$ in (9) control the singularity of this inverse, and $|y|\le3+|a|$ controls the forward map.
Since twice the log maximum of the two evaluations is $\log|F(t)|+|\ell_q|$, averaging and adding $L_f$ yields (10).

### Uniform losses and branch changes

Inversion changes the sign of $p_\beta$, so its absolute value permits the exterior root.
The product of the distances in (11) gives that identity with $m_\beta\le2$.
For $|t-v_\beta|\ge1$ the quotient $|\beta|/|t-v_\beta|$ is at most $4+|a|$.
Otherwise $|\beta|\le4+|a|$ and (9) controls the remaining negative logarithm.
This proves (12) with no dependence on the height of the extra root.
Averaging $\log^+|\sigma a|$ costs exactly $h(a)$ by integrality, uniformly over the coefficient field.

The two excluded disks remove a total length of at most $1/2$ from $[-1,1]$, where the trace density is bounded below.
On the remainder $|1-y^{-2}|\ge1/16$, while the triangle inequality gives $|1-y^{-2}|\le2m_\beta$.
For a node the exterior moduli are comparable to $1+|a|$ since each is at least one and differs from the modulus of its shifted trace by at most one.
Thus the error in (13) is bounded by an absolute constant.
The phase calculation in C904 v314 uses the original block and bounds the sum of squared moments weighted by $1/j^2$ uniformly by $o(1)$.
Its interval enlargement argument applies to every fixed arc independently of the shift.
The trace error from replacing each radius by one is uniformly $o(1)$.
A fixed finite mesh therefore supplies a positive fraction near each allowed $t$, and a fixed interval on the opposite side supplies a positive fraction far away.
Choosing the near radius after the absolute error in (13) separates the two groups in absolute value by at least one.
All exceptional zeros in these logarithms have measure zero.

Within each indicated coset the shift, choice of $y$ and exponent offset are fixed.
For a sum $Z$ of independently and uniformly signed real weights with variance $V$, symmetry gives $\mathbb E|c+Z|\ge\mathbb E|Z|$ for each fixed real $c$.
Hölder gives $V\le(\mathbb E|Z|)^{2/3}(\mathbb E Z^4)^{1/3}$ and expansion gives $\mathbb E Z^4\le3V^2$, hence the lower bound $\sqrt{V/3}$ including $V=0$.
For unequal classes a nonconstant relation would give a weight-two relation by a three-cycle and then equality of all classes by transitivity.
Even when the full product is a square, prescribing $b-1$ signs leaves precisely the parity constraint.
Disjoint double flips across the two groups therefore give independent signs in each translate, with equal lift counts and variance $\gg b$.

For equal classes the coherent choices are unique up to inversion and every even permutation lifts with positive character.
Parity correction within a part makes the transported minority uniform on the $s$-subsets, also after fixing a majority in a tie.
An ordered sample of $2s$ labels and an independent fair choice from each pair give this same law.
Conditional on the ordered sample, each mixed pair contributes an independent signed difference of modulus at least one.
If $m_1$ counts mixed pairs then $\mathbb E m_1\ge2c_1^2s$, so $\mathbb E\sqrt{m_1}\ge\mathbb E m_1/\sqrt s$ suffices for $s>0$.
Nonnegativity covers $s=0$.
Integration on the set of uniform positive mass and restoration of the $e$ terms with (12) prove (2).

### The Wronskian and moment recovery

The derivative terms of $q^\ast\partial_Y q-q\partial_Yq^\ast$ give $d_Y^2(BA'-AB')$, and the explicit powers of $Y$ give $-wAB+2B^2$.
The Euler logarithmic derivative of the quotient has finite limit $2j+b+e$ at infinity, giving $\deg W\le b+e$ even when the limit vanishes.
At the chosen branch the product rule gives $W(t_i)=d_i F'(t_i)$.
At the inverse branch the sign of $\partial_Y T$ and the sign of the surviving term both reverse.
At a shared root both sides vanish, and $e<b$ leaves some nonzero value since $D$ is squarefree.
At either original root $z$ the Euler derivative of $F(t)$ is $(z-z^{-1})F'(t_i)$ with $z\ne\pm1$.

For $U=2A-wB$, the node value is $d_iB(t_i)\ne0$.
Using $BU'-UB'=2(BA'-AB')-B^2$ and $\Delta'=2w$ gives exactly $4F(t)$ and $4\dot t W(t)$ in the exponent-two comparison of C904 v315.
Their factors of four cancel and $m(\dot t)=0$.
Clearing both entries by one positive integer increases both sides of that comparison by twice its logarithm.
The two changes between $(A,B)$ and $(U,B)$ cost $O(1+h(a))$ on average, as does the positive logarithm of $\Delta$.
Bounding $\bar m(U)$ by the new joint archimedean height and using $v_0=\max(2,\deg U,k)\le b+1$ gives (17) with one $L_f$.

The residue of $W/D$ at $t_i$ is $d_i C(t_i)$, including zero residues, and its polynomial part contributes no negative powers.
The monic triangular basis therefore gives exactly $Vc=h$ from (18).
For a kernel polynomial $G$, the two identities tested against $T^mG^\sigma$ and $T^mG$ are valid through degree $e+1$ for $m=0,1$.
After subtraction only the two changed labels remain.
The two-by-two determinant is nonzero since the nodes are distinct and both weights are nonzero.
Thus $G(t_l)G^\sigma(t_l)=0$ at each changed label.
In the unequal case a double flip fixing the nodes gives $G^\sigma(t_i)=\sigma(G(t_i))$, forcing a zero at each prescribed node.
For equal classes a transposition across parts can be accompanied by a disjoint transposition inside one part since $b\ge6$.
Its positive lift forces $G(t_i)\sigma(G(t_{j'}))=0$ for every opposite pair.
If both parts contained a nonzero value this would fail, so an entire part vanishes.
The smaller part has size $s>e$ in this use, proving full rank.

Write $w_0=\deg W$.
For the coefficient of $T^{-n-1}$ the offsets from the top of $W$ and the start of $1/D$ sum to $w_0-b+n+1$.
A negative sum gives zero, and otherwise only offsets up to $2e+2$ occur for $n\le e+1$.
The coefficient bounds follow from $|z|\le2e^{R(z)}$ for roots of $W$ and $|t_i|<3$ in the geometric series.
Together with the $3^l$ bound for the basis coefficients this proves (19) even for a constant $W$ or missing degrees.

In each minor repeated node indices give equal determinant rows.
The surviving terms use distinct nodes, so the exponential cost is at most $\exp((2e+1)\sum_i R(t_i))\le\exp(2e+1)$ per embedding.
The number of terms is at most $b^p p!$ for size $p$, and the remaining weight cost is at most $(C_1(1+|a|))^p$.
Expanding a replaced column uses one moment and a minor of size $e$, including the empty minor for $e=0$.
I used the same nonzero maximal minor $\delta$ at every embedding.
Its entries are algebraic integers, so the product formula gives $\mathbb E_\sigma\log|\sigma\delta|\ge0$.
Replacing column $j'$ gives determinant $\delta c_{j'}$ by linearity, so this controls the division after averaging even when $\delta$ reduces to zero at some primes.
The basis functions have modulus at most two on the circle, giving (20) with the common scale preserved.

### Finite excess and the denominator bound

Fix a prime and a node still unused at the end of the matching.
It was available at every earlier choice.
For each integral occurrence $z$, ultrametricity therefore bounds the distance from this node to the assigned node by its distance to $z$.
For a nonintegral occurrence the normalized distance is one.
If a shared root finds its own node already used, that node stays excluded from the final tests.
Otherwise its zero distance forces its selection.
Repeated roots always use different nodes.
Multiplying over the assigned subset and inserting the remaining factors of modulus at most one gives $|C(t_i)|_v/p_v^2\ge|D'(t_i)|_v$ for each survivor, also with an empty matching.

Differentiation at $A(t_i)=\lambda_i B(t_i)$ gives $F'(t_i)=B(t_i)(d_i(A'(t_i)-\lambda_i B'(t_i))-\lambda_i B(t_i))$.
The bracket has modulus at most $p_v$ by integrality of the nodes, units and integer derivative multipliers.
Thus $|D'(t_i)|_v^2\le\|B\|_v/p_v$.
Inserting the omitted derivatives can only decrease the product, yielding (21) with $b-e$ survivors and the factor two.
The triangular basis change preserves the Vandermonde determinant, whose square is the discriminant.
Its absolute value at infinity is at most $b!\,2^b\exp(b-1)$ by the block bound.
The product formula and $b-e\ge b/2$ now give (22) even though the assignment can vary with the prime.
In (17) the difference $\bar m(F)-\bar m(W)$ is at most $\mu/u$ plus the error in (20).
Combining this with (22) and (2) gives (3) after absorbing $\mu/(2u)$.
For bounded $h(a)$ and $e=o(\sqrt b/\log(2b))$ the error is $o(\sqrt b)$ in the unequal case.
For equal classes with $s\le e$ the error already dominates the square root term if the cofactor is omitted.

### The selected comparison and coherent choices

For $r>k+1$ common scaling makes $A,F,C$ monic and $2r=b+e$.
The extremes of $q$ are $-r,r$, so its offset is zero and $v_0=r$.
The leading coefficient of $W$ at degree $r+k+1$ is $(r-k)\operatorname{lc}(B)-\operatorname{lc}(B)=(r-k-1)\operatorname{lc}(B)$, also for constant $B$.
Its mean log modulus cancels the leading coefficient contribution of $B$ in (17) and saves $\log(r-k-1)$.
Monicity gives $2L_f=\mathcal R(C)-\mathcal R_\infty(C)$, producing exactly the half sum in (23).
The two logarithmic terms combine to $\log(3r/(r-k-1))$, differing from the stated loss by an absolute constant.

In the basis $1,Y$, multiplication by $Y$ sends $(a_1,b_1)$ to $(-b_1,a_1+wb_1)$ and multiplication by its inverse sends it to $(wa_1+b_1,-a_1)$.
This proves the integral degree bounds for $q_0$ by induction.
The lowest power alone gives $\deg A_0=m_0$, and the highest alone gives $\deg B_0=m_0$ for odd $b$.
For even $b$ the coefficient at degree $m_0-1$ of $B_0$ may cancel, and $\deg B_0\le m_0-1$ suffices.
At every inverse branch the value survives, hence $B_0(t_i)\ne0$.
The norm is $D$ times the unit $\prod_i(-\lambda_i)$.
The offset for $q_0$ is zero or $\log|y|$, so the identical node terms and (12) give (24) with the full subtraction $\mathcal R(C)/2$.

Both new pairs have finite maxima one.
The archimedean triangle inequality gives $H_1\le2H_0+h(a)+O(1)$ and the row $F_0(t)$ alone gives $H_1\ge\mu/u\ge0$.
The only nonzero finite poles of $B_0(t)^2/F_0(t)$ are the $2b$ original roots of this block, all simple because $1-z^{-2}\ne0$ and the numerator survives.
C904 v310 (2) applies with exactly $b$ inverse pairs, arbitrary coefficient field and the stated strict selection.
Either alternative gives $\log(2+b)\ll\exp(12H_1)$ since $b\le d/2$.
Taking logarithms yields the coefficient $1/24$ for $H_0$.
Combining (23) and (24) cancels $\mathcal R(C)/2$ and leaves $\mathcal R_\infty(C)/2$ on the left of (4).
For fixed proportional degree separation the logarithmic loss stays bounded on the tail, giving the asserted divergence when $e=0$ and $h(a)$ is bounded.
A root of unity plus its inverse has all conjugates of modulus at most two and is integral.

For $s=0$ the node field square condition makes the character trivial, and a nontrivial character allows simultaneous inversion.
Neither supplies a change at just two labels.
At $r=k+1$ the stated extreme coefficient cancels.
The argument leaves the denominator height for comparable degrees in the coherent case open and supplies no bounded joint height construction on shrinking records.

### Source evidence and scope

I found the recorded source evidence sufficient for the uses here.
Den09, arXiv 0905.0604v1, Section 1, pp. 1–2 supplies the total measure convention.
The normalized height of a record root is $\mu/d$, avoiding the normalization issue recorded for that edition.
Hay59, electronic edition, Part I, Section 1.2, (1.2) applies after removing monomial factors and includes boundary zeros.
Sch18, Section 4.4.2, Lemma 77, p. 85 identifies the comparison proved locally for $|Z|$ with positive fourth moment.
Mat96, Russian original, p. 417, Lemma 4 gives the determinant at multiplicity one with no factorial cost.

The mathematical texts of C904 v310, v313, v314 and v315 through their last prose newlines match the hashes in R2866, R2875, R2878 and R2879 respectively.
I used those findings and selected decisions at the interfaces below.
C904 v316 supplies a height definition and matching precedent only.
The finite argument here treats every occurrence directly.
I did not re-audit the original publications or the complete upstream proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0904_v320.md#statement) | I checked the record tail, arbitrary integral shifts, coefficient fields, multiplicities and the separate hypotheses and conclusions of (2)–(4). |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0904_v320.md#origin) | I checked how a polynomial denominator changes the norm problem and which part of the earlier matching is reused. |
| [Finding](#finding) | [Local norms](../../claims/Yin_C_G0904_v320.md#norm) | I checked (5)–(6), the block average and nonvanishing after reduction at every prime. |
| [Finding](#finding) | [Two evaluations](../../claims/Yin_C_G0904_v320.md#sheets) | I checked the Laurent width, inverse values, ramification, multiplicities and logarithmic identities (7)–(10). |
| [Finding](#finding) | [Shift estimates](../../claims/Yin_C_G0904_v320.md#shift) | I checked (11)–(13) for complex unbounded shifts, arbitrary extra roots and the two uniform node counts. |
| [Finding](#finding) | [Branch averages](../../claims/Yin_C_G0904_v320.md#signs) | I checked the subgroup and subset averages, fourth moments, ties and the restoration cost proving (2). |
| [Finding](#finding) | [Wronskian](../../claims/Yin_C_G0904_v320.md#derivative) | I checked both coordinates of (14)–(16), nonvanishing, denominator clearing and the height comparison (17). |
| [Finding](#finding) | [Moment recovery](../../claims/Yin_C_G0904_v320.md#rank) | I checked (18), the two polynomial tests, positive lifts and full column rank under each stated alternative. |
| [Finding](#finding) | [Coefficient and minor estimates](../../claims/Yin_C_G0904_v320.md#minors) | I checked missing degrees, distinct indices, the empty minor and division by one integral determinant in (19)–(20). |
| [Finding](#finding) | [Finite primes](../../claims/Yin_C_G0904_v320.md#finite) | I checked nearest unused nodes in arbitrary root order, repetitions, shared roots, the discriminant estimate (21)–(22) and the deduction of (3). |
| [Finding](#finding) | [Smaller denominator degree](../../claims/Yin_C_G0904_v320.md#lower) | I checked the endpoint coefficient, constant denominators, monic scaling and all finite terms in (23). |
| [Finding](#finding) | [Selected comparison](../../claims/Yin_C_G0904_v320.md#poles) | I checked both parities in the canonical construction, (24), every surviving pole and the coefficient in (4). |
| [Finding](#finding) | [Coherent assignments](../../claims/Yin_C_G0904_v320.md#limits) | I checked both character cases and the loss of the coefficient at the boundary degree. |
| [Finding](#finding) | [C904 v310 statement](../../claims/Yin_C_G0904_v310.md#statement) | I checked the strict selection, arbitrary field, actual inverse pair count and uniform height parameter in (1)–(2). |
| [Finding](#finding) | [C904 v310 conclusion](../../claims/Yin_C_G0904_v310.md#conclusion) | I checked the comparison with the smaller degree cutoff and the consequence of either alternative for the pair count. |
| [Finding](#finding) | [C904 v313 statement](../../claims/Yin_C_G0904_v313.md#statement) | I checked the height of the given pair in (1), including both complex embeddings. |
| [Finding](#finding) | [C904 v313 places](../../claims/Yin_C_G0904_v313.md#places) | I checked the finite valuation weights, extension invariance, scalar cancellation and multiplicative coefficient norms. |
| [Finding](#finding) | [C904 v314 statement](../../claims/Yin_C_G0904_v314.md#statement) | I checked the shrinking records, block sizes, alternating action and common integral shift. |
| [Finding](#finding) | [C904 v314 fields](../../claims/Yin_C_G0904_v314.md#fields) | I checked the stabilizers, node degree, nonzero discriminants and unit branches. |
| [Finding](#finding) | [C904 v314 classes](../../claims/Yin_C_G0904_v314.md#classes) | I checked the relation space and the sign changes over the block splitting field. |
| [Finding](#finding) | [C904 v314 ratios](../../claims/Yin_C_G0904_v314.md#ratios) | I checked uniqueness up to inversion, (11), the node field criterion and positive lifts of even permutations. |
| [Finding](#finding) | [C904 v314 choices](../../claims/Yin_C_G0904_v314.md#choices) | I checked transitivity on minority placements including a tie. |
| [Finding](#finding) | [C904 v314 height](../../claims/Yin_C_G0904_v314.md#height) | I checked the conjugate block factorization and its mean total measure. |
| [Finding](#finding) | [C904 v314 real](../../claims/Yin_C_G0904_v314.md#real) | I checked the uniform arc estimate for the original phases separately from the conclusions specific to shift one. |
| [Finding](#finding) | [C904 v315 statement](../../claims/Yin_C_G0904_v315.md#statement) | I checked (1) for exponent two, a nonzero difference and Wronskian and the actual Laurent support. |
| [Finding](#finding) | [C904 v315 comparison](../../claims/Yin_C_G0904_v315.md#comparison) | I checked the signed integral comparison and its logarithmic loss before undoing common scaling. |
| [Finding](#finding) | [C904 v316 statement](../../claims/Yin_C_G0904_v316.md#statement) | I checked the trace height in (1) and the convention for ordinary height. |
| [Finding](#finding) | [C904 v316 matching](../../claims/Yin_C_G0904_v316.md#matching) | I checked the distinct-node precedent and distinguished its distinct-root sum from the new argument with multiplicities. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the normalized circle integral and total root formula including the leading coefficient. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula and its treatment of zeros on the circle. |
| [Finding](#finding) | [Sch18](../literature/Sch18/readme.md#edition) | I checked the hypotheses and powers in Lemma 77 for the absolute signed sum. |
| [Finding](#finding) | [Mat96](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I checked Lemma 4 for distinct points of multiplicity one after the triangular change of columns. |
| [Finding](#finding) | [R2866](Yin_R_G2866_v1.md#finding) | I checked coverage of the selected bound for actual poles with unrestricted coefficient field and variable height. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I checked coverage of product and extension formulas including fractional coefficients. |
| [Finding](#finding) | [R2878](Yin_R_G2878_v1.md#finding) | I checked coverage of the block action, sign lifts, height average and uniform angular estimate. |
| [Finding](#finding) | [R2879](Yin_R_G2879_v1.md#finding) | I checked coverage of the derivative inequality for a nonzero Wronskian without an endpoint separation hypothesis. |
