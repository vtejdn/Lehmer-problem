---
author: Yin
---

# Principal parts and the two height bounds in C1029 v5

## Finding

At 2027-01-01T12:40 UTC I found **no remaining mathematical gap** in [C1029 v5](../../claims/Yin_C_G1029_v5.md#statement), including the entire proof incorporated from v1 with the replacement at its line 303.
Formula (21) gives the regular value for each admissible lift, and its modulus is unbounded on the stated reciprocal inputs.
The pole criteria and the absolute constants in the global estimates survive this correction.
This finding concerns the intermediate claim and makes no Task decision.

Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof or its repair.
I received the fixed inputs, objective and review instructions without development dialogue or author defenses.
For this targeted recheck I first read the qualification in [R3304](Yin_R_G3304_v1.md#the-local-remainder) and the independent coverage of v1 in [R3304](Yin_R_G3304_v1.md#finding) and [R3305](Yin_R_G3305_v1.md#finding).
I checked the revised argument against the mathematical body of v1 and formed my first findings on the repair before consulting further review evidence.
I then checked the cited mathematical and source interfaces below, keeping assessment histories out of the inspection.

The SHA-256 of the entire working file `mathematics/claims/Yin_C_G1029_v5.md` was `4B3BFC88621CDE1A2DFBE045C95CC78441A33B38DC7EE8C2A1BB50EDD052ED87`.
The pre-assessment body of `mathematics/claims/Yin_C_G1029_v1.md` through its final prose newline had SHA-256 `CA354755BB0BB4BD7CDAF809C88ED602AD5377FB95A3E864D74514E005F304B5`.
On rechecking v1 I excluded one additional blank separator before the assessment heading and confirmed the same 36,947 mathematical bytes.
Both earlier findings bind this latter input from its context and statement through the final implication.
I reused their coverage of the unchanged arguments at those bindings and checked each argument and its use in v5.
I excluded the old remainder convention from that reuse.

### Regularity and pole orders

Here $H_\alpha$ denotes the regular part defined in v5.
The kernel denoted by $H_\gamma$ in the lift of v1 has a separate local definition.
Since $n\ge2$ and $P$ has simple nonzero roots, (2) fixes both $A(\alpha)=\alpha^N$ and $A'(\alpha)=N\alpha^{N-1}$.
With $P=(X-\alpha)P_1$, the singular term of $\theta P/P$ comes from $X/(X-\alpha)=1+\alpha/(X-\alpha)$.
Thus (12) gives
$$
H_\alpha(X)=\frac{\theta A}{nA}-\frac mn-1-\frac{XP_1'}{P_1},
\qquad
H_\alpha(\alpha)=g-1-\frac{\alpha P''(\alpha)}{2P'(\alpha)}.
$$
Here $A$ and $P_1$ are units at the point, and the substitution uses $2P_1'(\alpha)=P''(\alpha)$ and $N-m=ng$.

Writing $x=X-\alpha$, I get the exact principal part
$$
G_2=\frac{(n+1)\alpha^2}{x^2}
       +\frac{\alpha-2n\alpha H_\alpha(\alpha)}{x}
       +\text{a function regular at }\alpha .
$$
Indeed $\theta(-\alpha/x)=\alpha^2/x^2+\alpha/x$ and the cross term in $nG_1^2$ supplies the remaining residue.
Multiplying by $B$ makes the double coefficient $(n+1)\alpha^2B(\alpha)$.
When it vanishes, the entire term involving the regular value drops out of the residue of $R$, which becomes $\alpha((n+1)\alpha B'(\alpha)-C(\alpha))$.
Vanishing of this last expression gives regularity, including when both polynomials vanish to higher order.

### The unbounded values occur on admissible inputs

For each sufficiently large odd prime $g$, set $P=X^{2g}-3X^g+1$, $\eta=(3+\sqrt5)/2$ and $\alpha=\eta^{1/g}>1$.
The two sets of $g$ roots have radii $\eta^{1/g}$ and $\eta^{-1/g}$.
Their total logarithmic measure is $\log\eta$, with $1<\eta<8/3<e$ since $5<49/9$ and the exponential series has positive tail after degree three.
A proper monic factor of $X^g-\eta$ over $\mathbb Q(\sqrt5)$ would have degree $0<j<g$ and a nonzero product of roots $y$ in this field with $y^g=\eta^j$.
The relation $aj+bg=1$ makes $z=y^a\eta^b$ a real $g$th root of $\eta$ in the same field.
It is integral by $P(z)=0$ and has norm one because $g$ is odd.
Since $1<z<\eta$, its integral trace would lie strictly between $2$ and $\eta+\eta^{-1}=3$.
This proves degree $g$ over the quadratic field, which is contained in $\mathbb Q(\alpha)$ via $\alpha^g=\eta$, so the degree over $\mathbb Q$ is $2g$.

Here $N-nd>0$ and $N$ is even, so $X^{N/2}+\bar P^n(1+X^{N-nd})$ has both endpoints one, reflection at $N$ and the required residue.
The lift works even if this particular $W$ has repeated roots.
Differentiating $gX^{g-1}(2X^g-3)$ gives $\alpha P''/(2P')=(g-1)/2+g\eta/(2\eta-3)$ at $\alpha$.
Since $2\eta-3=\sqrt5$, (21) is $-1/2-3g/(2\sqrt5)$ for every admissible lift in this family.
The family keeps $\mu$ fixed and proves unboundedness on the general input domain only.

### Quantifiers, lift and radical

The root formula includes $\log|a|$ and multiplicities with no division by degree.
The competitor $2$ gives the ceiling $\log 2$.
For every polynomial at or below this ceiling, expansion of the degree $j$ root product bounds the coefficient at $X^{j-i}$ by $2\binom ji$.
Finiteness at each cap gives the minima, so failure of a gap forces infinitely many strict decreases to zero in increasing degrees.
Below this ceiling the leading coefficient has modulus one, strict decrease excludes a removable zero, and the constant coefficient has modulus one by the same root formula.
Additivity and nonnegativity on integer factors force irreducibility.
After fixing the leading sign, the strict Smy71 threshold applies eventually to the multiplicative measure $e^\mu$ since a root is an algebraic integer distinct from zero and one.
Reciprocity pairs the roots without fixed points at $\pm1$, giving $d=2g$ and constant term one.

Rounding the lower endpoint in (1) up to a power of two lies in the permitted interval, and every permitted choice is even for large $d$.
The prime interval is open since $2N^{12}$ is composite.
The identities $N=2ubM$, $m=N-u/2=n(k-g)$ and $2k>u$ give the support and divisibility margins.

In the lift kernel the denominator is at least one by Cauchy–Schwarz, and evaluation at $\gamma$ gives exactly that denominator in the numerator.
The Laurent coefficient absolute sum is at most one and the circle numerator is a squared modulus.
Inversion and conjugation permute the factors even for repeated directions.
The $u$ complementary factors give radius at most $ub(M-1)<N/2$ and vanishing of $1-U$ to order at least $n$ at each root.
This yields the residue of $A_0$, while the endpoint terms and reflection give symmetry at $2N$ for both $A_0$ and $L^n$.
Division of their difference by $2nP^n$ gives symmetry at $2m$ with zero endpoints.
The corresponding modular difference has the same properties since $W^2\equiv X^N\bmod\bar P^n$ and $p>2n$.
Rounding reflected positions together costs at most $p/2$ per coefficient and the central change preserves both congruences.
The fixed part of (8) is coprime to $X^mP^n$ by its constant term and its residue.
Their ratio has a pole at zero, so its derivative has a nonzero numerator of degree at most $4N-1$.
Each multiple root would determine one excluded parameter among $4N+3$ choices.

For (11) the witness is $L$ modulo $2n$.
The scalar of index $s>0$ equals $2^s\prod_{j=0}^{s-1}(1-jn)/s!$ and has order $s-\sum_{i\ge1}\lfloor s/2^i\rfloor\ge1$ at two.
At every odd prime the constant-one root recursion for $1+2nT$ divides only by the unit $n$.
These checks give integral coefficients directly.
At zero $J_{\ast}(0)=0$ and $L(0)=P(0)=1$, so substitution is coefficientwise finite and division by $P$ preserves integrality.
Reversal gives exponent $2N/n-d=2k-d$ at the other end.
In the completion along $(P)$, $X$ and hence $L$ are units and each positive-index term contains $P^{ns}$, giving convergence and residue $X^k$ modulo $P^n$.
At $\alpha$, the unit $L(\alpha)=\alpha^k$ gives integral numerator coefficients and the binomial series converges on a sufficiently small disk.
Division gives residue $\zeta\alpha^k/P'(\alpha)$ for each $\zeta^n=1$.
Positivity in (2) extends to a right half-plane condition on an annulus by compactness, and the positive root of $X^{-N}A$ equals one at the circle roots of $P$.
At a simple zero $\beta$ of $A$, substitution $X=\beta+s^n$ gives order one for $F$ and orders divisible by $n$ for nonzero coefficients in $\mathbb C(X)$.
Distinct orders modulo $n$ of the first $n$ powers preclude a linear dependence, proving exact degree $n$.

### Uniformity of the integral estimates

For the lift (8), (9) gives $|V-D|\le 2np(4N+2)+2+np(2m+1)$ against $D=2npN^4$.
Since $P_c^n=|P|^n$, $0\le U\le1$ and $U=1$ at the circle zeros of $P$, this proves strict positivity and $Z\ge D/2$ wherever finite on the circle.
Off $E$ the geometric sum and the distance to the nonnegative ray give $H_\gamma\le1/4$ and $|X-\gamma|\ge2/M$.
Distributing $i\le2$ Euler derivatives among $b$ factors leaves at least $b-i$ untouched and costs at most $(bM)^i4^{i-b}$.
For $i>0$ at least one of the $u$ outer factors is differentiated, retaining the saving $4^{-b}$ after extracting $4^i$.
For $i=0$ summing the defects gives $U\le u4^{-b}$.
The logarithmic Euler derivative of $P_c^{-n}$ and its Euler derivative have bounds $uM$ and $uM^2$ since $|\gamma|\le e^\mu\le e$.
Including the square of the first logarithmic derivative gives the product bound $2u(5ubM)^i4^{-b}(M/2)^u$ in (10).
Its exponential factor has logarithm at most $-(10\log4-1)u\log(2M)$, which absorbs the prefactors uniformly.

The mass $\delta$ of the arcs is at most $2u^{-3}$.
For each root the angular majorant $\log(\pi/|s|)$ integrates over mass $\delta$ to at most $\delta(1+\log(1/\delta))$ by centering the arc.
Summation with multiplicity $n$ costs $O(u^{-2}\log u)$ even with overlaps.
Thus the two upper bounds on $Z$ and the common lower bound give $\int\log Z=\log D+O(1)$.
Almost everywhere $|A|=|P|^n Z$ and $|F|=Z^{1/n}>1$, giving both measure identities in (3).
Since $N=O(u^6\log u)$ and $p<2N^{12}$, we have $\log D=O(\log u)$.
The limit follows from $(\log d)/n\le\sqrt\mu$ and $(\log n)/n\to0$.

For $i=1,2$ full-circle orthogonality bounds the norm of $\theta^i J_c$ by $(p/2)\sqrt{2m+1}\,m^i$.
The two endpoint monomials and (10) then give $\|\theta^i Z\|_{L^2(E^c)}\ll npN^{i+1/2}$.
Multiplication by $S_i/(nZ)$ costs at most $2N^{7/2-i}/D$, yielding an absolute square integral bound and hence an absolute positive logarithmic integral bound.
On $E$ the terms $z/(z-\lambda)$ and their Euler derivatives are bounded by $1/\rho$ and $2/\rho^2$ since $|\lambda|\le1+|z-\lambda|$.
Counting $2N+nd$ terms with multiplicity and including $m$ in (12) gives $|nG_1|\ll N/\rho$ and $|nG_2|\ll N^2/\rho^2$.
The angular union bound $\nu\{\rho<v\}\le(2N+d)v$ for $0<v<1$ uses no separation of roots.
Integrating $\min(\delta,(2N+d)e^{-s})$ over $s>0$ gives $\delta(1+\log((2N+d)/\delta))=O(u^{-3}\log u)$.
The term $\delta\log N$ has the same bound.
This completes (3) without using local remainder bounds.
The triangle inequality for $R^\sigma$ and concavity applied to $\tfrac12\log(1+|Q|^2)$ followed by orthogonality give (6) at every embedding for the constructed lift.

### Cancellation, integrality and modular rank

With $a=m+n\theta P/P$, at each zero $\beta$ of $A$ the two double coefficients in $\theta G_1+nG_1^2$ cancel and (12) gives residue $\beta(1+\beta A''(\beta)/A'(\beta)-2a(\beta))/n$ for $G_2$.
The residue for $G_1$ is $\beta/n$.
Since $A$ is squarefree and $P$ is invertible modulo $A$, clearing $P$ in $B\theta^2A+(C-2aB)\theta A$ gives exactly (4) in both directions.
The corrected orders at $P$ show that multiplication by $P^2$ removes every other possible finite pole.
Differentiation of (2) gives $n\mid\theta A$ coefficientwise and $n\mid m$ gives integral $APG_1$.
The differential identity then clears $A^2P^2$ integrally for $G_2$, and the simple pole bound permits monic division by $A$.
Consequently $AY$ has coefficients in the ring generated by those of $B,C$, and (4) allows monic division again for $Y$ over that ring and at each localization.
This polynomial identity survives reduction to $W^2$.
At zero and infinity $Z$ behaves as $X^{-m}$ and $X^m$, respectively.
Hence $\deg Y\le l+2d$ and the two coefficients in (13) are $(m/n)(mB_0-C_0)$ and $(m/n)(mB_l+C_l)$ even with missing terms.
For integral inputs the second factor of a nonzero endpoint has absolute norm at least one, so the endpoint bound on the measure of $Y^\sigma$ gives $H\ge\log(m/n)$.

For squarefree $W$, both $\bar P$ and $\theta W$ are units modulo $W$ by the prescribed residue and the constant terms.
Reduction of (4) modulo $W$ forces $\bar B=Wq$ since $2\bar P(\theta W)^2$ is a unit.
Dividing once by $W$ leaves $2\bar P\theta W(q\theta W+\bar C)=0\bmod W$, giving (14) reversibly.
Both free polynomials have degree at most $t$ at cap $N+t$ and the kernel vanishes below $N$.
At cap $N$ the two free constants give rank $2N$ on $2N+2$ columns.
A maximal minor invertible modulo $p$ gives the same rank over $\mathbb Q$ and lifts every prime-field solution to $\mathbb Z_{(p)}$.
Full column rank at lower caps persists as well.
Clearing denominators prime to $p$ for $(q,r)=(1,0)$ leaves a nonzero multiple of $W$ in the first entry modulo $p$.
Monic division excludes $P\mid B$, so irreducibility gives double poles throughout the orbit for this integer pair.
In (12) the two terms in $2q(\theta W)^2/W$ cancel on substituting (14), and the coefficients of $qa_p\theta W$ add to $-4+1=-3$.
The resulting (15) computes $n\bar Y/\bar P^2$, with Taylor reduction valid at zero by the unit constant coefficients.

### One reduction for both lower bounds

Because $(N-nd)/2>h$, triangular convolution with $\bar P^n$ frees $w_1,\ldots,w_h$ independently of reflection and of the middle coefficient.
The multiplier of $w_j$ in (16) factors as $(2j-m)(q_0(j-m)+r_0)$.
It has at most two exceptional positions since $p>h$ and the constants are not both zero.
For each nonzero constant pair, at least six of the eight coordinates are uniform conditional on earlier choices, also after division by $n$.
At most $2\lfloor\sqrt p\rfloor+1\le3\sqrt p$ residues admit representatives of modulus at most $\sqrt p$.
The union bound costs at most $p^2(3/\sqrt p)^6=3^6/p$.
For (17) a fixed triple costs at most $p^{-h+2}$, and the number of triples is at most $hp^{h/4}<p^{h/3}$ by $3(h+1)\le p$.
The combined failure probability is less than one for sufficiently large $d$.
For each allowed support, normalizing a surviving left constant to one makes solvability descend by linear elimination.
This extends exclusion of (17) to all residue extensions.
For the eight coefficients only injectivity extends by rank, and the small representative test is applied over the prime field.
Changing the middle coefficient preserves the prefix and adds a multiple of $X^{(N-nd)/2}\bar P^n$.
The fixed part and the varying direction are coprime and their ratio has pole order strictly between zero and $p$ at zero, ensuring a nonzero derivative.
At most $2N-1<p$ scalars are excluded.
The choice of this one squarefree $W$ precedes every admissible $A$, field, cap and solution in (7).

At a prime above $p$, division by a coefficient $\lambda$ of least order gives a surviving pair and locally integral $Y_{\ast}=Y/\lambda$, also at ramified primes.
Such a prime exists since $1/p$ is not integral.
If $\bar Y_{\ast}=0$, the rows $q,r,0$ in (15) have total support at most $2(t+1)\le h/16$.
Removing the common initial monomial and truncating through $h$ contradicts (17), proving nonvanishing.
For any Laurent presentation first clear negative powers together, then normalize $(U_0/\lambda,V_0)$ by a second minimum-order coefficient.
The identity $V_{\ast}Y_{\ast}=U_{\ast}P^2$ forces both reduced entries to survive since the residue polynomial ring is a domain.
Regularity of $E_1,E_2$ forces the common initial power of the left multipliers in (18) to divide the right row.
Division and truncation preserve a left constant even if the right row disappears.
Products, reduction and truncation therefore give
$$
h/8<2(t+1)\#V_0+\#U_0\le 2(t+1)(\#V_0+\#U_0),
$$
which proves (19) with common factors allowed.

### Heights of the original presentation and the Taylor vector

For (5) one factors $|P|^2$ out of the archimedean maximum almost everywhere, and monicity gives finite norm one for $P^2$.
Thus $H\ge2\mu$ for the original pair.
The local scalings above are used only for reduction.
Field extension repeats each embedding with the relative degree and multiplies the finite sum by the same factor since the products of relative ramification indices and residue degrees sum to that degree above each prime.

At each embedding the boundary log maximum is integrable even at common zeros.
Reflection of an interior root uses $|1-\bar a z|^2-|z-a|^2=(1-|a|^2)(1-|z|^2)$, exterior factors have harmonic logarithms, and circle factors admit radial logarithmic limits in $L^2$ by square summability of $1/j$.
Thus the Poisson extension majorizes both log moduli for complex coefficients.
The common zero-free denominator in C904 v284 has value $e^{H_\sigma}$ at zero and the divided columns have squared Taylor norm at most one by integration on increasing radii.

In C904 v309 the averaged mass of the two series is at most two.
The shift estimate with $\tau=c e^{-4H}$ supplies a common set $S$ of size $s_0$ with $\log(2s_0)\ll e^{8H}$ by counting its box.
If the columns were independent, the $2s_0$ rows chosen at rank increases before division would retain their determinant up to the factor $e^{-2s_0H_\sigma}$ because each preceding row lies in the span of earlier selected rows.
The finite determinant estimate and product formula give mean log modulus at least $-2s_0H$ after division.
At least $s_0$ indices lie outside $S$, and on any $s_0$ of them the sum of mean squared row norms is at most $C\tau s_0$.
Each remaining mean is at most two.
Concavity and the row determinant bound give at most $-2s_0H+(s_0/2)\log(2Cc)$, a contradiction for fixed $2Cc<1$.
Signed minors therefore supply two nonzero polynomials on $S$ over the original field representing this same quotient.
By (19) and $h\ge N/5$, we get $\log(N/(t+1))\le\log80+C_0 e^{8H}$.
Taking the second logarithm gives the factor $1/8$ in (7) and divergence for $t=o(N)$.

At cap $N$ the two lifted basis columns remain independent on Taylor indices one through eight modulo $p$.
Their rational plane contains every output vector $v$ after scalar extension, with injectivity preserved.
A two-row unit minor puts the coordinates of each primitive integer vector of the plane in $\mathbb Z_{(p)}$.
Primitivity forces a nonzero reduction, so the first test requires maximum modulus greater than $\sqrt p$.
On rows zero through eight the nine shifts of $P^2$ have determinant one, and replacing column $j$ by $Y$ gives $[X^j]R$ by truncated division.
The common analytic division multiplies these determinants by $e^{-9H_\sigma}$ and the divided column norms are at most one.
The finite bound is $\max(1,\|Y\|_{\mathfrak p})^9$ by the ultrametric inequality, giving $h_{\rm coeff}(v)\le9H$ in (20).
In a Galois closure the conjugate span lies in that rational plane, so its rank $r_0$ is one or two.
The rows with prescribed pivot coordinates are unique and hence rational.
Their common pivot denominator drops out by the product formula and the maximal minors cost at most $r_0 h_{\rm coeff}(v)+\log(r_0!)$ by determinant expansion.
A primitive integer representative thus has log maximum at most $18H+\log 2$.
Comparison with $(\log p)/2$ gives $H\ge(\log p)/36-(\log2)/18$ for arbitrary coefficient fields.

### Full pole class and limits of the implication

If $B$ avoids every root of $P$, coprimality persists under every embedding.
All the roots are nontorsion by irreducibility and positive measure, and cancellation leaves precisely these poles of order two away from zero.
For the two rational row spaces in C904 v309, minimum orders agree with those on the generating conjugates because vanishing to each given order is linear.
At the poles the two minima differ by two, and elsewhere the positive part of the denominator minimum minus the numerator minimum vanishes.
The integer rows have logarithmic lengths at most $H_0=\log s_0+\log(s_0!)+2s_0^2H$ by the minor and descent bounds.
Removing the common translation and choosing one box preimage per exponent preserves the specialized lengths and orders at nonzero points.
A positive pole order excludes a zero specialization vector.
The box dimension and log radius are $O(e^{4H})$ and $\log(2+H_0)\ll e^{8H}$, so the parameter in C147 v303 (2) is $Z_{\rm box}\ll e^{12H}$.
Weight one on the realized order-two class selects $P$ with simple roots by complete order vectors.
Cubing the decreasing ratio $\log(2+Z_{\rm box})/Z_{\rm box}$ yields $\mu\gg(1+H)^3 e^{-36H}$.
This use of C904 v309 (7) is independent of its bounded length factor theorem.

For integral pairs the finite term vanishes and the mean of $I(R^\sigma)$ is $H-2\mu$.
Uniform bounds for both scaled coefficient norms at every embedding on the same integral choices in (3)–(4) retaining the full orbit would bound $H$ by (5)–(6).
Such choices along a subsequence of every shrinking record sequence would contradict the last lower bound for $\mu$.
The integer lift at degree $N$ supplies no such upper estimate.
For the selected reductions (7) forces the mean to diverge when $t=o(N)$ since $2\mu\le2$.
The simultaneous choice at other reductions or larger degrees remains open.

### Source evidence and review limits

I found the local source evidence adequate for the uses bound below.
I used Den09 for the normalization and the local deduction from the centered Hay59 formula after removing zero roots, including the boundary argument despite the electronic display issue.
I accepted the strict Smy71 threshold and the Erd32 prime statement at their recorded scopes.
The constant endpoint qualification in the Smy71 coefficient lemma does not affect that threshold.
For Sha23 I used the full circle at the top of page 97 and excluded the conflicting upper limits below (8.1).
I used BGH21 for integer prime orders and absolute norms.

The C858 v4 mathematical body through its final prose newline has SHA-256 `6C6DFF950B699F4F0D7120489FF47B4F51A6298A80AF3944DDCC8C5BAA65FD81`.
R1497 records `E54C14F32758C826D3D8BADD641F0AB7497090F8049CBF8659ADD6268AAA00D1` for its working file.
I claim no byte identity there.
I checked the current witness argument directly and used the recorded inspection of Pomerat and Straub, arXiv:2406.12010v1, Theorem 1.1 and Proposition 1.2, pages 1–2, at statement depth for attribution.
The calculations in both completions and the reflection were checked separately above.

I hashed the mathematical bodies of C904 v284 and v309 and C147 v310 and v303 through their final prose newlines.
The digests match those in R2221, R2861, R2554 and R2544 respectively.
I used the reviewed shift and order estimates at the precise scopes below, including the recorded statement-level Voutier input.
I checked their application here without a fresh audit of the original publications or of every upstream proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Repair scope](../../claims/Yin_C_G1029_v5.md#origin) | I checked which occurrence of the absolute constant convention changes. |
| [Finding](#finding) | [Corrected statement](../../claims/Yin_C_G1029_v5.md#statement) | I checked (1)–(7), the quantifiers on the lifts, and the added assertion (21). |
| [Finding](#finding) | [Regular value](../../claims/Yin_C_G1029_v5.md#calculation) | I checked the derivative fixed by the congruence and both Laurent coefficients. |
| [Finding](#finding) | [Unbounded family](../../claims/Yin_C_G1029_v5.md#family) | I checked irreducibility, measure, existence of a lift and the exact growing value. |
| [Finding](#finding) | [Assembly](../../claims/Yin_C_G1029_v5.md#assembly) | I traced the replacement through each retained estimate and the conditional implication. |
| [Finding](#finding) | [Original context](../../claims/Yin_C_G1029_v1.md#origin) | I checked the role of the prescribed residue in the comparison. |
| [Finding](#finding) | [Original statement](../../claims/Yin_C_G1029_v1.md#statement) | I checked every incorporated hypothesis, conclusion and normalization through (7). |
| [Finding](#finding) | [Integral lift](../../claims/Yin_C_G1029_v1.md#lift) | I checked reflection, rounding, congruences and squarefree specialization for arbitrary allowed squares. |
| [Finding](#finding) | [Circle bounds](../../claims/Yin_C_G1029_v1.md#circle) | I checked (9)–(10), positivity, both measures and the shrinking limit. |
| [Finding](#finding) | [Branches](../../claims/Yin_C_G1029_v1.md#branches) | I checked (11), the two completions, reversal, analytic branches and exact degree. |
| [Finding](#finding) | [Pole calculation](../../claims/Yin_C_G1029_v1.md#poles) | I checked (12)–(13) and (4) with (21) in place of line 303. |
| [Finding](#finding) | [Derivative integrals](../../claims/Yin_C_G1029_v1.md#estimates) | I checked the scaled norms, the exceptional arcs and (6) independently of the regular value. |
| [Finding](#finding) | [Degree threshold](../../claims/Yin_C_G1029_v1.md#degree) | I checked the ranks, the integral lift retaining every pole and (14)–(15). |
| [Finding](#finding) | [Choice of square](../../claims/Yin_C_G1029_v1.md#choice) | I checked (16)–(17), the simultaneous probabilities, field extension and squarefreeness. |
| [Finding](#finding) | [Presentation](../../claims/Yin_C_G1029_v1.md#reduction) | I checked the two local normalizations, nonvanishing, (18)–(19) and the second bound of (7). |
| [Finding](#finding) | [First degree](../../claims/Yin_C_G1029_v1.md#height) | I checked the unit minor, (20), rational descent and the first bound of (7). |
| [Finding](#finding) | [Conditional implication](../../claims/Yin_C_G1029_v1.md#limits) | I checked the common pole class, the sufficient uniformity and the remaining degrees and reductions. |
| [Finding](#finding) | [C933 v213](../../claims/Yin_C_G0933_v213.md#statement) | I checked the numerator condition in the weighted minimum for context only. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9) from unrestricted minima through reciprocity and parity. |
| [Finding](#finding) | [C1025 v6](../../claims/Yin_C_G1025_v6.md#peaks) | I checked the kernel and angular bounds with the new parameters and multiplicities. |
| [Finding](#finding) | [C858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | I checked the current dyadic witness proof and the recorded PS24 statement attribution. |
| [Finding](#finding) | [C904 v309 heights](../../claims/Yin_C_G0904_v309.md#statement) | I checked both height conventions and field extension. |
| [Finding](#finding) | [C904 v309 box](../../claims/Yin_C_G0904_v309.md#box) | I checked the same-field presentation at the original height and the common support bound. |
| [Finding](#finding) | [C904 v309 descent](../../claims/Yin_C_G0904_v309.md#descent) | I checked the pivot minors in (5)–(6) for the conjugate span. |
| [Finding](#finding) | [C904 v309 poles](../../claims/Yin_C_G0904_v309.md#orders) | I checked the invariance and nonempty class required in (7). |
| [Finding](#finding) | [C904 v309 minima](../../claims/Yin_C_G0904_v309.md#minima) | I checked (9) with common factors and varying orders of zeros. |
| [Finding](#finding) | [C904 v309 selection](../../claims/Yin_C_G0904_v309.md#shortening) | I checked the simultaneous box lift and the exponent in the lower bound. |
| [Finding](#finding) | [C904 v284 height](../../claims/Yin_C_G0904_v284.md#statement) | I checked (1) before common division. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked complex analytic division, the nine initial rows and the general rank selection. |
| [Finding](#finding) | [C904 v284 relation](../../claims/Yin_C_G0904_v284.md#translates) | I checked the signed minors and nonvanishing of both entries. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | I checked the projective place weights in (1). |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local degree count in (16), including ramification. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#separation) | I checked reflection and the boundary limit for Poisson majorization. |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#shifts) | I checked (1)–(2) for the averaged mass and every permitted retained row set. |
| [Finding](#finding) | [C147 v303](../../claims/Yin_C_G0147_v303.md#statement) | I checked (2) for the specialized lengths and complete order vectors. |
| [Finding](#finding) | [C147 v303 bound](../../claims/Yin_C_G0147_v303.md#iteration) | I checked the degree ranges in the transfer of the selection bound. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability Haar measure and natural logarithms in Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR electronic edition evidence for Part I, Section 1.2, pages 3–4, (1.2) and boundary zeros. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the proof scope and the coefficient lemma qualification on pages 169–175. |
| [Finding](#finding) | [Erd32](../literature/Erd32/Yin_U001.md#erd32-u001) | I checked the prime statement and endpoints on pages 197–198 at the integer power in (1). |
| [Finding](#finding) | [Sha23](../literature/Sha23/readme.md#fourier-scope) | I checked the recorded full-circle Fourier convention on page 97. |
| [Finding](#finding) | [BGH21 v5](../literature/BGH21/Yin_U001.md#normalization) | I checked integer prime orders and absolute norms in Section 2, page 4. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the conversion between total measure and absolute height in the order input. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the splitting field and fixed field statements in Propositions 2.7 and 3.2 and Theorem 3.10. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked the recorded Theorem and Corollary 2 for the two degree ranges in C147 v303. |
| [Finding](#finding) | [R3304](Yin_R_G3304_v1.md#finding) | I matched the independent coverage to the fixed v1 statement and retained sections. |
| [Finding](#finding) | [R3304 qualification](Yin_R_G3304_v1.md#the-local-remainder) | I checked the precise scope of the old objection and recomputed the example. |
| [Finding](#finding) | [R3304 evidence](Yin_R_G3304_v1.md#sources-and-limits-of-reliance) | I checked the stated limits on source and root-test reuse. |
| [Finding](#finding) | [R3305](Yin_R_G3305_v1.md#finding) | I matched the second independent coverage to the unchanged v1 arguments. |
| [Finding](#finding) | [R3305 evidence](Yin_R_G3305_v1.md#scope-of-the-implication-and-source-evidence) | I checked the limits of the implication and the prior root-test inspection. |
| [Finding](#finding) | [R1497](Yin_R_G1497_v1.md#finding) | I compared the witness calculation and the historical working digest. |
| [Finding](#finding) | [R1497 sources](Yin_R_G1497_v1.md#sources-and-limits-of-reliance) | I used the recorded PS24 v1 statement check for attribution. |
| [Finding](#finding) | [R1835](Yin_R_G1835_v1.md#source-completeness-and-prior-evidence) | I checked the page 97 definition and the conflicting integration limits. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked the reviewed common box, descent and separate quantitative order estimate. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I checked coverage of the complex division and determinant bounds. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | I used the reviewed exterior sum bound for all allowed index sets. |
| [Finding](#finding) | [R2544](Yin_R_G2544_v1.md#finding) | I used the reviewed bound for nonempty selections of complete order classes. |
