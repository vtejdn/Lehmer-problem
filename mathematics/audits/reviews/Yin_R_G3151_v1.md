---
author: Yin
---

# Independent review of monic equations and the cost of correcting power traces in C1021 v5

## Finding

At 2027-01-01T03:40 UTC I independently reviewed the entire mathematical body of the working copy of [Yin_C_G1021_v5](../../claims/Yin_C_G1021_v5.md#statement) for Sheng Yin.
The SHA-256 of the entire file was `825C327E2908D499363EC43D325F22C37D9B63A5C851BE23887D20DF3BD27F22`.
I worked in a separate context and took no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld, without proposer dialogue, defenses or prior verdicts.
I then checked the relevant fixed decisions, selected review passages and local source inspections at the uses bound below.

I find the stated intermediate implications supported, with one local indexing error in the description of the Fourier matrix after (13).
The truncation already specified in the construction gives the required determinant estimate.
I found no unresolved mathematical dependency at the inspected scope.
This review makes no Claim adoption or Task decision.

### Heights, moving rows and a fixed relation

For $y\ne0$ the denominator exponent at $\mathfrak q$ is $\max(0,-\operatorname{ord}_{\mathfrak q}y)$, and $y=0$ has denominator ideal $\mathcal O_L$.
The principal ideal norm gives (8) by summing signed orders times $\log N\mathfrak q$ and taking the product over all complex embeddings.
For a nonzero argument the logarithm of the local absolute value at a prime over $\ell$ is $ef$ times the logarithm normalized by $|\ell|_\ell=\ell^{-1}$.
The relative weights sum to the extension degree above each prime, and the same number of extensions occurs at each complex embedding.
These counts preserve $b$ and $h$, including the primitive leading coefficient in the total measure and both members of every complex pair.
For a unit the signed mean vanishes, giving the factor two in the absolute logarithm estimate.

Right multiplication by any chosen row automorphism permutes a finite Galois group, so even rows selected for a large nonzero minor have the required individual laws under the common additional automorphism.
On an event of probability $\delta_i\to0$, the integral of each vertical positive logarithm is at most $\delta_i\log M+\mathbb E\log(1+d_i)$.
Every absolute base logarithm has integral tending to zero on the whole space.
These bounds control all Laurent powers and the positive log of a fixed determinant on the union of the exceptional row events.
On its complement the enlarged norms on $K'$ give (9) by expansion, including a zero norm by taking the enlargement to zero last.
Thus the argument tolerates escaping rows even when proximity to the smaller $K'$ holds only in probability.
The bounded annuli and disk in v3 give (2) there by subsequential compactness and bounded distance.

Each determinant term uses at most $J$ vertical powers per row, so the ultrametric bound (10) also holds for integral combinations of minors.
Summing over finite primes and dividing by the field degree costs at most $Jn b(y_i)$.
When rank drops, a fixed maximal sublist and an extra column can be chosen on a subsequence, with rank zero giving immediate vanishing.
Uniqueness under permutation of all conjugates makes the dependence coefficients rational.
For a minor quotient $u/v$ with $v\ne0$, subtracting the logs of $v$ at all places costs zero by (8).
The remaining archimedean log maximum has bounded mean by expansion, and the finite log maximum has normalized sum bounded above by (10), also for $u=0$.
Bounded rational height bounds both coprime integers, so the dependence stabilizes on a further subsequence.

The margin $C_Hq$ accommodates every shift in $H^u$, and translation invariance of lexicographic order gives the claimed last term even for a nonmonomial leading coefficient.
The unit triangular change acts with the same complex coefficients on every row set.
The boundary fraction is $O(q^{-2})$ and the mean of $\lfloor j/t\rfloor$ is $q/(2t)+O(1)$.
Thus the log norm sum is at most $-cnq$ for some $c>0$, dominating the factorial cost $O(n\log q)$.
Fixing this box before taking the tuple limit makes (10) negligible.
The resulting fixed relation is nonzero by monomial independence.
Base escape excludes a factor of vertical degree zero on an infinite subsequence.
Gauss's lemma applies over the rational Laurent unique factorization domain, and clearing a coprime combination over $\mathbb Q(Z)$ would give a forbidden nonzero base relation.
Hence independence modulo the chosen $F$ implies eventual full rank for each fixed integral list on every further extraction.

### Leading coefficient and denominator of the determinant

Removing the initial monomial permits centered Jensen at a nonzero constant term, with integrable boundary zeros.
Reversal supplies the second extreme coefficient bound.
Induction makes the exceptional slices null, and the bounded positive logarithm minus the extreme coefficient logarithm bounds the slice integral of the negative part.
Tonelli on the two nonnegative parts therefore gives integrability and the iterated last coefficient bound, including $m(a)\ge0$.

Each downward degree step widens the boxes by $T_0$, covering the shifts of $P_j$ and the displacements of size at most $2T_0/3$ in (11).
The triangular basis change is unimodular.
Coordinate extrema add in a product because the corresponding extreme coefficient rings are domains.
This forces the top multiplier support into $J_j$ and permits descending subtraction within the same boxes.
Primitivity keeps $F$ nonzero modulo every prime even if its top degree drops there.
Multiplication by its reduction is injective on the distinct multiplier monomials, so the maximal minors of $R$ have gcd one.

At the top of each block, subtracting earlier translates gives $aU$ with last coefficient of $U$ equal to one.
Orthogonality and the log mean bound give $\|aU\|_2\ge\exp(m(a)+m(U))\ge\exp m(a)$.
The product of these distances and the expansion of the Gram determinant give the specified minor in each block.
The selected blocks are triangular together, and each coordinate width lost from $I_j$ is fixed by $a$, yielding the error in (12).

A relation on the complementary basis elements would vanish on the invertible block of $R$, forcing its multiplier vector to be zero.
This supplies the nonzero $\Delta$ at each fixed $q$ by the rank result.
With $ER=0$, normalization gives the stacked blocks $I_n,B$ and the horizontal blocks $-B,I_s$.
Expansion along identity entries gives complementary minors with common ratio $\pm\Delta/D_R$.
The gcd identity therefore expresses $\Delta/D_R$ itself as an integral combination of minors of $E$.
Its denominator costs at most $s(q-1)b(y_i)$ even at primes dividing $D_R$.
After the tuple limit, dividing by $n$ leaves errors $O((\log q)/q+(\log m)/m)$ since $s=O(m^p)$ and $m$ grows polynomially in $q$.
This proves $m(a)=0$ without a rate assumption on $b$.

### Regular and exceptional fibers

All row points satisfy the rational equation, so compactness away from the base coordinate hyperplanes permits intersection of $K'$ with its zero set while retaining convergence in probability.
Separability and a cleared combination of $F,F_Y$ give a dense full measure regular locus.
A missing simple root has a separating disk whose product with a small base neighborhood misses $K'$.
The positive minimum modulus on its boundary dominates the coefficient perturbation, keeping exactly one root inside.
Factoring in $Y$ evaluates the contour integral of $YF_Y/F$ divided by $2\pi i$ at that root, and uniform boundary separation permits smooth differentiation.
The supported quotient consequently vanishes on $K'$ and has top coefficient $\phi$, also for $r=1$ or an empty local fiber.
Integration by parts of order $N>p+A$ gives a tail $O(m^{p-N})$, and convolution with the product of the normalized squared geometric sums recovers the continuous function by concentration at the identity.
This proves (13).

In [the replacement step](../../claims/Yin_C_G1021_v5.md#branches) at line 364, row $\alpha$ and column $\beta$ of the replaced block have entry $\mathbf 1_{\{\|\alpha-\beta\|_\infty\le m\}}\,\widehat\phi(\alpha-\beta)$.
The cutoff in the definition of $B_m$ forces this indicator, which is missing in the sentence describing the entries.
For $m$ divisible by $L_0$, the indices $m e_1$ and $-m e_1$ both occur and their difference has norm $2m$.
The corresponding entry is zero regardless of the Fourier coefficient at that difference.
The diagonal remains $\widehat\phi(0)$ and the absolute off-diagonal row sum can only decrease.
The largest component of an eigenvector therefore gives the stated lower bound on each eigenvalue modulus for the actual matrix.
This is a local indexing slip with no change to the construction or the proof estimate.

The doubled box accommodates every translate, and $s/n\to1/(r(2L_0)^p)>0$ with $L_0$ fixed.
The same transformation multiplies every conjugate determinant by one fixed scalar at each $m$.
The loss $n(r-1)b(y_i)$ disappears at fixed $m$, leaving a lower bound $-C_1 n$ for fixed $C_1>0$ against an upper bound $(pn-As)\log m+O_A(n)$.
Choosing $Ac>p+1$ before increasing $m$ excludes every missing regular root.

Symmetric coefficients give $|a_j|\le C_{r,M}|a|$ on the regular locus and hence everywhere by continuity.
If $a$ has positive width, both nonnegative differences between a section mean and the two extreme log moduli have integral zero by integrality and $m(a)=0$.
Almost every section then has a nonzero circle root by the two root formulas.
The bounds force a common zero of all coefficients there, contradicting a cleared one-variable Laurent Bézout identity over the remaining fraction field, also for $p=1$.
The surviving monomial has coefficient $\pm1$, so division gives a monic integral equation of constant degree.
At a collision, arbitrarily small disks with root-free boundaries retain the positive count with multiplicity at nearby regular bases.
Closedness gives membership of every limiting root in each admissible $K'$.

For an open ambient neighborhood $U$ violating (5), a subsequence has probability of $U$ tending to zero.
Points outside $U$ approaching $K$ have cluster points in $K\setminus U$ by compactness, which gives a nonempty admissible compact set missing that root.
The argument on every further subsequence rules this out and shrinking neighborhoods yield actual convergent conjugates.
At a finite prime with $|y_i|_{\mathfrak q}>1$ the monic term strictly dominates because the specialized coefficients are integral.
Applying the whole extraction to any infinite set of nonintegral indices proves eventual integrality on the original sequence.

### Monic tests and the three specializations

Complex conjugation permutes the simultaneous embeddings, so the two excesses for $G$ and $G^*$ tend to zero in mean on the same probability spaces.
When the lower coefficients grow off the torus, (14) still follows by separating $|w|\ge\max(1,2\sum_{j<t}|g_j(z)|)$ from its complement and bounding Laurent terms by absolute base logarithms.
Thus rows with vanishing combined cost have convergent subsequences with limits in the intersection defining $K$.
Choosing rows below or at the mean proves nonemptiness, and a positive distance forces a positive cost by the same compactness argument.
Splitting at distance $\epsilon$ and using (14) on the exceptional event gives (2).
No interior of a fiber is required.
For example, the complex linear test $G=Y-\mathrm i\rho$ gives two tangent disks meeting at zero, and $G=Y-\mathrm i a$ with real $a>\rho$ gives disjoint disks and hence impossible hypotheses.

The average of $G$ and $G^*$ is real and remains monic of degree $t$.
For $G=Y-A(Z)$ with real Laurent coefficients it equals the original test.
In $W_k$ each nonleading choice costs at least one degree, giving the displacement bound $D_0(k-l)$ at level $l$.
Adding the real rounding differences times $W_k$ preserves all higher levels and keeps displacements within $D_0(j-l)$ by addition.
Only $(2D_0(j-k)+1)^p$ coefficients of size at most $1/2$ can enter that correction.
The summable weights $\rho^{\lfloor k/t\rfloor}$ give the polynomial norm bound (3), including $P_0=1$.
This argument uses a fixed monic test and fixed $\rho<1$.

An integral Laurent center permits an exact linear equation, so the exclusion hypothesis of (15) matters.
Failure of (15) for successive finite prefixes and $c=\eta=1/i$ gives both vanishing nonnegative costs and eventual avoidance of each rational base equation.
The resulting sequence would yield a monic equation with all fibers in the prescribed sublevel set, contradicting that exclusion.
In one variable the excluded nontorsion units form a finite set of positive heights, since height zero forces all conjugate moduli to equal one and the bounded integral power polynomials have finitely many roots in total.
Shrinking $\eta$ removes this set.
For the three tests the endpoint centers are respectively $(0,1)$, $(1,0)$ and $(0,-1)$.
At $\mathrm i$ and $-\mathrm i$ the relevant centers agree, and multiplying the two monic specializations gives a monic polynomial in $\mathbb Z[Y]$.
Every conjugate of a specialized root lies above one of the conjugate base units, so the all-roots inclusion places it within $\rho$ of the same integer.
The difference from that integer is integral and its norm has modulus below one, hence is zero.
Each fiber polynomial is the corresponding pure power, including multiplicities.
Reduction preserves inverse base powers and identifies the two base units modulo $2$ or $1-\mathrm i$.
The reduced constant terms differ even for even $r$.
Taking the minima of the three positive pairs proves the simultaneous bound (7).
At $\rho=1$ the stated positive radical units have heights decreasing as $1/n$ and $y=0$ costs at most twice that height for $X^2-X$.

### Strict records, the trace dual and the example

At fixed degree the coefficient bounds at total measure at most $\log 2$ give attainment including the constant competitor two.
Failure of a uniform gap would force infinitely many strict drops.
Below $\log 2$ a minimizer at a drop has unit leading and constant coefficients up to sign, since zero roots can be removed and the root formula bounds both extreme coefficients.
An integer factor of smaller degree and positive measure would contradict strictness by additivity.
After sign normalization the irreducible minimizer below Smyth's strict threshold is reciprocal with constant term one, and positive measure excludes torsion and fixed points of inversion.
Consequently $h(z^k)=k\mu/d$ in the original field, uniformly below $\eta_\rho$ eventually for every root and $1\le k\le K_d$ when $K_d\mu/d\to0$.
The bounded-error fraction follows by dividing the mean lower bound for integral $y$ by the maximum positive summand $\log(B_0/(2\rho))$.

The difference $t_k^2-t_{2k}$ is twice the unordered pair sum, which is integral by symmetry and integrality of the roots.
Since $t_k^2\equiv t_k\pmod 2$, the difference $t_{2k}-t_k$ is even.
Inverse pairing gives exactly the undivided difference in the two $T$ sums.
The shifted moments have their own prescribed parities, making every $f_j$ integral for the chosen representatives.
The polynomial part defining $B$ has degree below $d$, and division of the discarded negative powers by the monic $P$ starts at order $X^{-d-1}$.
The partial fractions recover the first $d$ coefficients as $\operatorname{Tr}(yz^j)=f_j$, giving $\operatorname{Tr}(Ez^j)=e_j$.
Distinct roots give an invertible Vandermonde matrix, proving uniqueness in $L$ and integral pairing with the entire order $\mathbb Z[z]$.

In $\mathcal O_L$ the denominator exponent is $\operatorname{ord}_{\mathfrak q}P'(z)-\min\{\operatorname{ord}_{\mathfrak q}B(z),\operatorname{ord}_{\mathfrak q}P'(z)\}$.
For $B(z)=0$ it vanishes at every prime.
Multiplication of the derivative values over the roots gives the absolute polynomial discriminant after taking absolute values, even for a proper suborder.
This yields (17) by multiplication of (7) by $d$ with the same representatives and the same embeddings.
An $o(d)$ excess sum therefore leaves a denominator norm at least $\exp((c_\rho-o(1))d)$.

In the control family translation by one gives Eisenstein at two since $P(1)=-2$ and the reduction is a pure power.
The two reverse triangle equalities at the smallest modulus require $z^{g-1}$ and $z^{g+1}$ to have zero argument, giving a unique extremal root by coprimality and reciprocity.
Transitivity then precludes collisions under positive powering.
In C147 v179 the damped circle factorization selects frequencies $g l$, and the derivative split at $(g l)^{-1/2}$ near the two nondegenerate critical points bounds the surviving coefficients by $O((g l)^{-1/2})$.
The resulting bound $O(g^{-3/2}\sum_{l\ge1}l^{-3/2})$ on the log measure difference suffices for convergence to $\log 2$.
Modulo two the companion matrix is triangularizable with diagonal one, so every power trace is even since $d=2g$.
Zero representatives at $k=1$ give $y=(z^2-z)/2$ uniquely and $E=0$.
The numerator generates an ideal of norm two because $z$ is a unit and $|P(1)|=2$.
The quotient has characteristic two, so the common ideal with $(2)$ is the numerator ideal and the denominator norm is $2^d/2$.
This family has positive limiting total measure.
The inequalities supply no simultaneous upper bounds on the two costs for shrinking records and settle neither alternative of the unrestricted problem.

### Source scope

I found the local source evidence sufficient for the uses below and accepted the identified statements at their recorded scope.
I checked the interfaces and the project deductions without rereading the original books or papers or independently auditing their full proofs.
The degree factor in the height, the quotient qualification in Sut21e, the centered formula in Hay59 and the use of nonnegative parts in Tao11 address the relevant source qualifications.
The earlier project findings served to check scope after my own examination of the arguments.
I used no strategy or Task decision as mathematical evidence.

### Scope note on line 364

At 2027-01-01T03:43 UTC I checked only the clarification after (13) in C1021 v5 with SHA-256 `4066B8EB7569B1DF3FC0B95A65950E1FCE117EB5373F485DE5AE6385577B1966`.
Restoring the original sentence in memory reproduced the exact SHA-256 recorded above.
The clarified entries are zero for $\|\alpha-\beta\|_\infty>m$, as required by the truncation of $B_m$.
The diagonal is unchanged and the absolute off-diagonal row sums can only decrease, so the proof and its estimates are preserved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Trace question](../../claims/Yin_C_G1021_v5.md#origin) | I checked the parity motivation and the scope of the comparison with v3. |
| [Finding](#finding) | [C1021 v5](../../claims/Yin_C_G1021_v5.md#statement) | I checked the simultaneous embedding law, (1)–(7), the subsequence and original sequence quantifiers, and the record and example assertions. |
| [Finding](#finding) | [Finite and infinite places](../../claims/Yin_C_G1021_v5.md#places) | I checked (8), field extension and the single automorphism acting on all rows. |
| [Finding](#finding) | [Exceptional rows](../../claims/Yin_C_G1021_v5.md#rows) | I checked (9)–(10), logarithmic tails, moving minors and rational height finiteness. |
| [Finding](#finding) | [Fixed factor](../../claims/Yin_C_G1021_v5.md#factor) | I checked the triangular columns, limit order, escape, primitive division and eventual rank. |
| [Finding](#finding) | [Leading coefficient](../../claims/Yin_C_G1021_v5.md#index) | I checked the logarithm integrals, (11)–(12), modular independence, volumes and the cost of the complementary quotient. |
| [Finding](#finding) | [Regular roots](../../claims/Yin_C_G1021_v5.md#branches) | I checked the local contour, (13), the omitted cutoff in the matrix entries and the determinant estimate with the actual truncation. |
| [Finding](#finding) | [Exceptional fibers](../../claims/Yin_C_G1021_v5.md#monic) | I checked monicity, repeated roots, positive lower proportions and eventual integrality. |
| [Finding](#finding) | [Monic tests](../../claims/Yin_C_G1021_v5.md#rounding) | I checked (14), conjugate tests, compactness, escaping rows and the support and norm bounds at every rounded degree. |
| [Finding](#finding) | [Specializations](../../claims/Yin_C_G1021_v5.md#fibers) | I checked (15), the three pairs of centers, reduction at two, uniform constants and the endpoint example. |
| [Finding](#finding) | [Trace interpolation](../../claims/Yin_C_G1021_v5.md#traces) | I checked the allowed power window, parity, uniqueness, the trace dual, ideal cancellation and (16)–(17). |
| [Finding](#finding) | [Reciprocal example](../../claims/Yin_C_G1021_v5.md#control) | I checked the zero moments of the error and the exact denominator norm. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1021_v5.md#limits) | I checked the integral center test and the distinction between the two costs and total measure. |
| [Finding](#finding) | [C1021 v3](../../claims/Yin_C_G1021_v3.md#statement) | I compared the bounded integral hypotheses and the simultaneous limit set with (1)–(5). |
| [Finding](#finding) | [Bounded rows](../../claims/Yin_C_G1021_v3.md#conjugates) | I checked the passage from bounded conjugates to (2) and the scope of the original rank argument. |
| [Finding](#finding) | [Column replacement](../../claims/Yin_C_G1021_v3.md#relation) | I checked the lexicographic change and the quotient rank mechanism reused in v5. |
| [Finding](#finding) | [Coefficient matrix](../../claims/Yin_C_G1021_v3.md#index) | I checked the boxes, primitive maximal minors and the ratio whose finite cost changes in v5. |
| [Finding](#finding) | [Fourier test](../../claims/Yin_C_G1021_v3.md#branches) | I checked the truncation and the positive density of the shifted columns. |
| [Finding](#finding) | [Leading monomial](../../claims/Yin_C_G1021_v3.md#monic) | I checked the section argument and extension to exceptional roots. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked the ideal norm and the negative valuation parts in (16). |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked relative local weights and field invariance of the scalar product formula. |
| [Finding](#finding) | [C1020 v4](../../claims/Yin_C_G1020_v4.md#motion) | I checked the contour formula for a separated simple root. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, strict drops, irreducibility, units and eventual reciprocity for total measure. |
| [Finding](#finding) | [C147 v193](../../claims/Yin_C_G0147_v193.md#support) | I matched the companion trace convention at the prime two and exponent one. |
| [Finding](#finding) | [Trace series](../../claims/Yin_C_G0147_v193.md#generating) | I checked the integral divided difference used at positive indices. |
| [Finding](#finding) | [C147 v179](../../claims/Yin_C_G0147_v179.md#concentration) | I matched the family, degree and measure limit at the parameter $g$. |
| [Finding](#finding) | [Reciprocal units](../../claims/Yin_C_G0147_v179.md#family) | I checked the translation criterion and preservation of degree at every positive power. |
| [Finding](#finding) | [Measure limit](../../claims/Yin_C_G0147_v179.md#measure) | I checked the damped formula (3) and uniform summability needed for convergence. |
| [Finding](#finding) | [C948 v6](../../claims/Yin_C_G0948_v6.md#statement) | I checked the identity of the comparison family only. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive leading coefficient, division by degree and the height zero criterion for units. |
| [Finding](#finding) | [BGH21 v5](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer ideal order, norm and local weights in Section 2, page 4. |
| [Finding](#finding) | [Sut21d](../literature/Sut21d/readme.md#edition) | I used Corollary 3.13 for factorization of nonzero fractional ideals. |
| [Finding](#finding) | [Sut21e](../literature/Sut21e/readme.md#edition) | I checked Theorem 5.35 for the sum of the products of relative ramification indices and residue degrees. |
| [Finding](#finding) | [Quotient qualification](../literature/Sut21e/readme.md#quotient) | The degree formula suffices without a scalar action by arbitrary lifts on the higher quotient. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the characteristic zero splitting field, fixed field and conjugate orbit statements. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the content identity in III.6.11 for primitive division in the Laurent setting. |
| [Finding](#finding) | [Eisenstein criterion](../literature/Hun74/readme.md#eisenstein) | I checked III.6.15 for the translated control polynomial. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention. |
| [Finding](#finding) | [One-variable deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the derivation of the root sum with the leading coefficient and multiplicities. |
| [Finding](#finding) | [Height qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked the degree factor required to convert total log measure to absolute height. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the centered formula (1.2) with the boundary zero convention after monomial removal. |
| [Finding](#finding) | [Tao11](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 supplies both orders for the two nonnegative logarithmic parts. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the strict boundary inequality and multiplicity convention of Corollary 7.44. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded scope of the published proof and the excluded constant endpoint. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 for the monic irreducible record. |
| [Finding](#finding) | [Smy71 use](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the qualification about the coefficient lemma at the record interface. |
| [Finding](#finding) | [R3143](Yin_R_G3143_v1.md#finding) | I checked the earlier v3 finding on the Fourier cutoff and exceptional roots. |
| [Finding](#finding) | [R3144](Yin_R_G3144_v1.md#finding) | I checked the earlier v3 finding on the truncated row sums and section equalities. |
| [Finding](#finding) | [R2203](Yin_R_G2203_v1.md#finding) | I checked the valuation weights at the C904 v275 norm identity. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I checked the change of field at the C904 v313 height interface. |
| [Finding](#finding) | [R3132](Yin_R_G3132_v1.md#finding) | I checked the scope of the simple-root integral in C1020 v4. |
| [Finding](#finding) | [R3136](Yin_R_G3136_v1.md#finding) | I checked the scope of local continuation on regular arcs in C1020 v4. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the strict record reduction and reciprocal threshold in C933 v35. |
| [Finding](#finding) | [R1467](Yin_R_G1467_v1.md#finding) | I checked integrality from the trace series in C147 v193. |
| [Finding](#finding) | [R1436](Yin_R_G1436_v1.md#finding) | I checked the fixed family and convergence estimate in C147 v179. |
| [Finding](#finding) | [R2425](Yin_R_G2425_v1.md#finding) | I checked the family identification in C948 v6. |
