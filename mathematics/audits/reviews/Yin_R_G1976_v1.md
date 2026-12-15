---
author: Yin
---

# Circle conjugates, bounded periods and the two-term numerator for the plastic seed

<a id="finding"></a>
## Independent finding on C917 v230

At 2026-12-15T21:10 UTC I found [Theorem 1](../../claims/Yin_C_G0917_v230.md#statement), the [period implication](../../claims/Yin_C_G0917_v230.md#periods), [Theorem 2](../../claims/Yin_C_G0917_v230.md#two-term) and the [period-five example](../../claims/Yin_C_G0917_v230.md#shorter) supported at their stated scopes.
I checked the entire argument, including the upper bound for periodic lifts in v229 at the scope needed here.
Only the common period conclusion uses that bound.
The divergence of \(A_h\) in (7) concerns each fixed linear range beginning at \(d\).
The exclusion for all \(h\ge d\) assumes a simultaneous bound on the correction cost.

Sheng Yin is the human author of this record.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, development summary or author defense.
Before inspecting v230 I verified SHA-256 `1463948D9F86255D81B4C40FEA91F20C1756B638611A75FD256F9A8A0B27602F`.
The finding covers those 28,822 working-file bytes before any assessment append.
I read the assignment, applicable local rules, Task scope and arithmetic observation requirement, then the candidate, its necessary mathematical inputs and source evidence.
I treated v229 as a candidate and formed my first findings before consulting project assessments or earlier review conclusions.
I then compared the decisions, review arguments and bindings with the uses below and checked further source passages.
The pre-assessment prefixes of v225, v227 and v229 match the digests in R1940, R1969 and R1975 respectively.
In particular the first 33,308 bytes of v229 still have the original SHA-256 `5CECFF6BFCA48EDEA4820766B60FFAFEF51A4FE45BADDBAF03FCC65E893528E8` after its decision append.
R1975 is a separate review of v229.
I found no project erratum file or relevant outstanding objection.

### The unit calculation and the zero slope

For \(b\ne0\) the extreme coefficients after clearing negative powers are \(1,-w\) for positive \(b\) and \(w,-1\) for negative \(b\), in descending order.
Their absolute norms are one, so the product over the coefficient embeddings makes both \(\xi\) and its inverse integral.
I obtain \(-zF(z)+(1-z)G(z)=1\) at \(z=\xi^a\).
The equation makes the two values associates by a unit, so this identity makes both units.
With no circle conjugate every embedding admits the choice \(r>1\).
Inversion reverses the modulus ratio and preserves \(H\) and each \(U\pm c\).
Multiplying over all embeddings, including both members of each complex pair, therefore gives \(\prod H=1\) and \(\prod(U\pm c)\ge1\) since \(z\ne\pm1\).

The two squared moduli have difference
\[
 |G(x)|^2-|F(x)|^2=(r^4-r^2)(c^2-1)+(r^5-r)c=r^3(r-r^{-1})D.
\]
Their sum divided by \(r^3\) gives \(2U^3+cU^2-(3+c^2)U-2c^3+4c\), and subtracting the squared normalized difference from \(B^2\) gives \(4H^2\).
For \(c\le1,\ L\ge1\) one has \(|D|\le UL\).
The derivative in \(U\) of \(B-(U^2-2)L\) is \(3U^2-1-c^2>0\).
Its lower endpoint values at \(2\) for \(c\ge-1\) and at \(1-c\) for \(c<-1\) are \(2(1+c)(3-c^2)\) and \(2c(2-c)(1+c)\), respectively.
The first endpoint is excluded and the second value is strictly positive.
Thus \(B>(U^2-2)L>0\), and subtracting the bound for \((U^2-4)D^2\) leaves \(4H^2>4L^2\).

For \(\beta<0\), \(D<0\) implies \(c<1\).
At \(\beta\le-2\), \(H\le-D/U\le L\) would contradict (6) wherever \(L\ge1\), forcing \(\prod L<1\).
For \(-2<\beta<0\), \(H>-D/U=L+(1-L^2)/U>L\) where \(L<1\), and (6) covers the rest, contradicting \(\prod H=1\le\prod L\).
For \(0<\beta<1\), \(c>0\) gives \(L>2\), and either (6) or \(H>D=cL-1\) for \(c>1\) forces \(\prod H>1\).
At \(\beta\ge1\) the expression \(2H(r^{\beta-1}-r^{1-\beta})\) gives \(UD\ge B\), including equality at one.
For \(U\ge1+c\), \(B-UD\) increases from \(2c(4+2c-c^2)>0\).
Thus \(\prod(U-c)<1\), the last contradiction.

For \(b=0\) the coefficient embedding taking \(w\) to \(e^{2\pi i/m}\) extends to the given root.
Order two leaves only \(-1\) as a nonzero root in the variable \(z\).
Otherwise the Cayley substitution gives exactly \(-p^3+Tp^2+7p+T\), with \(T=0\) at order one and \(0<T\le\sqrt3\) at orders at least three.
The signs at \(-\infty,-1,1,+\infty\) are \(+,-,+,-\).
The three real roots map injectively to the circle and exhaust the cubic since \(1+w_0\ne0\).
Taking the \(a\)-th root preserves modulus one.
Every Laurent nonunit factor has a nonzero root, and restriction of the embedding gives the assertion about its coefficients.
For the rational norm product one applies the same argument to the conjugate of \(w\) at the chosen zero.
No primitive exponent pair was required in these steps.

### Determinants and the period bound

The exponent change has determinant one for \(au+bv=1\).
Diagonalization over \(\mathbb C(Z)\) gives the stated integral Laurent determinant.
The component substitution has scalar \(\zeta^u\rho^{-b}\) and twist \(\epsilon\zeta^{-u}\rho^b\).
A circle conjugate of \(\rho\gamma\) gives one of \(\gamma\) by extending the embedding to include the torsion multipliers.
In characteristic \(p\) the multiplication matrix is invertible over \(\overline{\mathbb F}_p(Z)\) precisely for coprimality with \(J^t-1\).
A common factor would give a common root even if \(p\mid t\).
At such a root the least exponents \(b,0\) differ for \(b\ne0\), and at zero slope the coefficient \(-\lambda^{u-v}\) at \(Z^a\) survives even for \(p=2\).
A circle pole of any positive integral order precludes \(L^1\).
Finite inversion leaves the rational coordinates pole-free there, which excludes each nonunit irreducible of a reduced denominator by the determinant test.
Clearing a minimal scalar denominator divisible by \(p\) would leave a nonzero vector killed modulo \(p\).
This verifies integral division for every \(t\), and both exceptional sets are empty.

The discriminant, unit constant, absence of rational roots and root product give the required Pisot seed.
The sign parameter in C901 v166 is \(-\epsilon\).
Strict Rouché comparison with the reciprocal term scaled by a factor below one gives \(N+2\) interior roots.
Any strictly exterior roots at the limiting factor one persist with multiplicities on small exterior disks.
The sign change bracketing the simple real root of \(F\) gives exactly one such root \(\alpha\to\theta\).
Reversal and the unit constants put \(\alpha,\alpha^{-1}\) together in one irreducible factor, with all other factors cyclotomic by Kronecker.
The three order classes checked below give a fixed finite set of torsion zeros and simplicity on a tail.
Hence \(d=N+O(1)\), eventually at least four, \(P_N^*=P_N\), \(P_N(0)=1\) and \(m(P_N)=\log\alpha\).

### The upper bound for periodic lifts in v229

For fixed \(V\) and sign, failure with empty exceptional set gives lifts with \(\pi(f_i)\nmid i!\) at arbitrarily large delays \(N_i\).
If \(\pi(f_i)\mid C\) on an infinite subsequence for a fixed positive integer \(C\), then \(C\mid i!\) eventually, a contradiction.
The Fourier norm is unchanged at a multiple of a real period by character orthogonality.
Reciprocity makes \(A(S^{-1},S^{-N_i})f_i\) integral and translation invariance bounds its norm by \(2\ell(F)V\).
Sanders applies with budget enlarged to at least one, producing boundedly many signed cosets on the actual finite cyclic group, including the possibility of none.

For the smallest remaining modulus \(q\), the lcm \(m_i\) of its group divides the real period and \(m_i/q\) is bounded by the product of the bounded reduced ratios.
For every outside modulus \(q'\), minimality forces \(q'/\gcd(q',q)\to\infty\) after extraction.
The outside average is bounded by \(\gcd(q',m_i)/q'\le(m_i/q)\gcd(q',q)/q'\).
Splitting the group therefore costs boundedly many terms and averaging over translates by \(m_i\) leaves outside error \(o(1)\) uniformly.
Bounded \(m_i\) allow removal by a difference.
For growing \(m_i\), diagonal stabilization of countably many relations and finitely many offset pairs gives the stated classes.
Projection of the relation lattice onto the second coordinate is injective.
A nonzero lattice thus has generator \(t(-b,a)\), with \(m_i\mid t(aN_i-b)\) eventually.
Keeping \(t\) accounts for nonsaturated relations.

Averaging at a class center retains the \(m_i\)-grid with phases and cannot increase the norm.
The test \(X^{-r}Y^{-s}\) on the inverse frequencies gives \(\zeta^{r+sN_i}\), matching the coefficient selected by Haar integration.
The generator relation places the grid on the required subgroup on a tail.
This gives (11) of v229 for each fixed polynomial, then for continuous tests by uniform approximation.
For the cutoff there, \(|QA|\le1\) and \(QB=\chi|B|/|A|\).
In rank zero a nonzero value of \(B\) on the graph would persist on a strip of positive base length and give logarithmic divergence in the transverse angle.
Vanishing on the graph gives the rational identity in \(X\).
The linear polynomial in \(Y\) is primitive over \(\mathbb Z[X]\) by v230 (3), so Gauss's lemma after clearing monomials gives integral division.
In rank one each component has positive mass \(1/t\), so any uncancelled circle pole likewise contradicts the cutoff bounds.
Zero numerators cause no difficulty.
The determinant argument then gives integral division in the quotient ring.

The shift \(S^{-r-sN_i}\) moves the indicator center forward by \(r+sN_i\), and every lattice relation acts trivially on these indicators.
Subtraction removes the entire group at all translates including intersections, costs at most the fixed quotient lengths in norm and preserves the class modulo one.
Differences introduce no new moduli, so the number of stages is bounded.
One fixed further step kills the remaining kernel since its frequencies are among the roots of the finite list of \(W_N\).

In the period lemma of v227, an integral second difference gives a constant first difference modulo one.
Subtracting the representative of each multiple of that slope from the corresponding difference gives an integral function of uniformly bounded Fourier norm.
Its mean is the negative representative.
Sanders puts the resulting subgroup modulo one inside the image of a compact countable set of bounded sums of signed reciprocal indices and zeros.
An omitted open arc bounds the order by the mesh of the subgroup.
A common multiple therefore kills the top difference modulo one in the induction on the difference order.
Restrictions to each progression combine phased coefficients without increasing the norm.
For \(k\) steps their binomial product divides the \(k\)-th power of the binomial at their lcm, including repetitions.
Applying the lemma to the original lift gives a fixed multiple of this lcm, with period one for an empty product.
Here all steps are bounded on the extracted subsequence, giving the required contradiction.
Taking the lcm of the two sign constants and the larger threshold proves the simultaneous assertion for every sufficiently large \(N\).

### The correction on the closed disk

Clearing \(d\) successive rational trace values suffices bilaterally because both end coefficients are one.
The recurrence permutes states modulo the denominator \(D_0\).
Poisson probabilities in the open disk and point masses on its boundary preserve nonnegative moments and contract variation.
For the resulting measure \(\eta\), the input to C147 v190 is \(D_0s_{n+1}\) and \(z\,d\eta\) starting at zero.
This uses precisely the given positive indices.

The bounded geometric kernels tend to zero off the diagonal, which is null for the product variation of the atomless part.
Its moments thus have vanishing mean square.
Finite approximation of the atomic moments and compactness give almost periods of bounded gaps in the residue period lattice.
Translates of each bilateral index then meet the good nonnegative indices at every tolerance.
Closedness of the integers gives the bilateral congruence using only the atoms.
Accuracy strictly below \(1/D_0\) forces an exact period because the atomic moments now lie in \(D_0^{-1}\mathbb Z\).
Fourier uniqueness gives finite torsion support, and undoing the shift preserves its variation.
The lift is real by the congruence and has Fourier norm at most \(V\).
The recurrence gives integrality of \(P_N(S)f\), and the opposite classes have identical periods.
This includes empty support, \(c=0\) and \(V=0\), without any bound on the trace weights.

### The limiting pairs and the fixed relation

The weights are nonzero and conjugate because \(P_N\) is irreducible, simple and free of zero and torsion roots.
A failure of (7) gives a bounded subsequence of \(A_h\) with fixed sign and fixed \(W\), including when \(C_1=1\).
At a circle zero substituting \(x^N=\epsilon G(x)/F(x)\) in the derivative gives (8).
Both logarithmic derivatives are uniformly bounded there and \(\min_{\mathbb T}|F|>0\), so \(|T_N'|\asymp N\).
Since \(M=4h+1\), one has \(|x^M-x|\le4|x^h-1|\) at the neutral roots.
Using \(T_N'=WP_N'\), the summand in (9) before normalization is at most \(|W(x)|+4|T_N'(x)||w_x|\), which gives the required bound independently of \(h,N\) on this subsequence.

The first possible change of coefficient is \(N\) positions below the leading term for either sign.
Newton's identities therefore compare the parent with \(X^NF\) for \(1\le j<N\), including the repeated zeros of the latter.
Removing \(W,\alpha,\alpha^{-1}\) leaves only \(\theta^j-\alpha^j\) besides bounded terms.
Simplicity gives \(|\alpha-\theta|=O(\alpha^{-N})\).
For \(j\le N/2+L_0\) the resulting error is \(O_{L_0}(N(\max(\alpha,\theta)^{1/2}/\alpha)^N)=o(1)\) since the base tends to \(\theta^{-1/2}<1\).
Conjugation supplies negative frequencies.
Thus (10) holds on the whole required range, and the zero frequency has normalized mass \((d-2)/N\to1\).

The ratios \(M/N\) have a subsequential limit in \([4,4C_1]\).
At a rational limit \(l/k\) in lowest terms the integer residual can be fixed or made divergent in absolute value on a further subsequence.
For fixed \(i,j\), the nearest integers \(q_N\) take finitely many values and the remainder has modulus at most \(N/2\), including ties.
If \(j\lambda\) is nonintegral this remainder escapes in modulus.
For nonzero \(j\) with \(j\lambda\) integral it is eventually \((j/k)(kM-lN)\).
In every escaping case one first fixes uniform Laurent approximations to \(x^iR(x)^{q_N}\).
All shifted frequencies are eventually nonzero and in (10) for a fixed \(L_0\).
Their averages tend to zero and the bounded masses allow the approximation error to tend to zero afterwards.
For \(kM=lN+s,\ j=km\), the exact function \(x^{i+ms}R(x)^{ml}\) is continuous and (10) gives its arclength average.
The \(j=0\) test works in both alternatives.
These moments give precisely the product law or the equally weighted fibers in (11).
Product Fejér convolution gives uniform approximation of continuous tests by unit mass and vanishing mass outside each neighborhood of the identity.

The truncated test is continuous for each fixed \(\delta>0\) and its bound from (9) is uniform in \(\delta\).
On an arc avoiding the finitely many zeros of \((X-1)W\), the product law gives logarithmic divergence as \(\delta\downarrow0\).
For the other law, write \(z=x^sR(x)^l\).
Where \(z\ne1\), the logarithmic derivative of \(Y^k-z\) at one gives \(k^{-1}\sum_{y^k=z}(1-y)^{-1}=(1-z)^{-1}\).
The mean of the absolute values is therefore at least \(|F(x)|^l/|E(x)|\).
On each compact subarc avoiding the zeros of \(E\), \(|1-y|\ge|1-z|/k\) allows removal of the cutoff there.
The resulting uniform integral bound on those arcs excludes even a simple pole of \((X-1)WF^l/E\) by approaching any candidate pole from one side.
This argument never passes a singular test directly through weak convergence.

At a root of \(F\) the second term of \(E\) is nonzero by (3), proving nonvanishing and coprimality in the Laurent ring.
For any nonzero root \(\gamma\) of \(E\), neither \(F\) nor \(G\) vanishes there.
Taking \(\rho^l=\gamma\) gives \(\rho^{-s}F(\rho^l)/G(\rho^l)=\epsilon\omega\) with \(\omega^l=1\).
Theorem 1 applies with \(a=l,\ b=-s\), also for \(s=0\).
Taking the \(l\)-th power of a circle conjugate gives a circle conjugate of \(\gamma\).
Rationality and separability force cancellation of the full multiplicity of each irreducible factor, giving (12).
At a common zero of \(E,W\) the two equations yield \(\eta^{s+lN}=\eta^{kM}=1\).
Squarefreeness thus leaves at most the number of such torsion roots plus one for the width, allowing an extra copy at one.

### Counting the possible orders

The exponents \(2,2+n/2,1+n/2\) are coprime to \(n\) in the indicated three classes, including orders one and two.
The resulting cleared equations have degrees at most \(12,12,6\).
The linear term on only one side for \(j=2\), and the constant or linear mismatch for \(j=1\), exclude identities.
Only the sign and parity vary, so the union of possible torsion roots is finite.
The derivative bound at all circle roots gives eventual simplicity.
In the odd case the cleared polynomial takes values \(\epsilon-1\) at \(-1\) and \(1+\epsilon\) at zero.
One extraneous root for either sign reduces the odd count to eleven.
At most twelve more have order twice an odd integer.

For \(s\ne0\) the width is \(3l+|s|\).
At \(s=0\) the coefficients of \(X\) and \(X^{3l-1}\) are nonzero and come solely from \(F^l\) and \((\epsilon G)^l\), respectively, giving width at least \(3l-2\).
Since \(l\ge4k\) and \(M\) is odd, the contradictions are as follows.

| Denominator | Upper bound from (12) | Lower bound |
| --- | --- | --- |
| \(k=1\) | \(1+11=12\) | At least \(13\), since \(s=0\) forces \(l\) odd and at least five. |
| \(k=2\) | \(1+11+12=24\) | At least \(25\), since coprimality forces \(l\ge9\). |
| \(k\ge3\) | \(1+30=31\) | At least \(34\) from \(l\ge12\). |

This exhausts the possible subsequences and proves (7) uniformly for both signs.

### The simultaneous budgets and the example below the degree

For v227 (2) take \(a=w_\alpha\ne0\), use \(M\) as its grid order and choose one \(B\ge1\) bounding \(U_0,V_0\) and both tails of \(\log\alpha\).
The full conjugate weight sum is exactly \(A_h\).
I checked the height estimate used in its linear bound.
The atomic lift gives an integral Taylor germ with simple nontorsion poles exactly at the inverse conjugates, total variation at most \(2B\) including the correction and interior pole cost at most \(B\).
The reflected transform estimate of C147 v201 applies on radii avoiding the poles.
Its analytic pair has energy at most two and denominator constant bounded below in terms of \(B\).
The first surviving integer coefficient therefore gives the separation needed for the bounded-length relation of C147 v199, before any normalization.

In v227 (7) the fixed reduced Laurent quotient has no cancellations at nontorsion zeros on a tail.
A common zero on a proper intersection would force a bounded nonzero relation among the exponents.
The finitely many block patterns and the gcd bound in each factor's own width leave all but a vanishing fraction of its roots nontorsion for every noncyclotomic factor.
Thus those widths are \(O(d)\).
I checked the use of C147 v219 through its division (6).
The largest remaining exponent gives the stated grid projection with multiplicities, and simplicity at the marked circle pole supplies the nonzero differential.
The argument uses only finitely many character exclusions at a time.
The earlier binomials remain in the second denominator, whose relevant Laurent coefficients lie in a fixed finite-dimensional space across the marked zero.
The bound on the sum of absolute normalized torsion residues controls the combined coefficient after grid averaging.
Compactness on the closed box and the transverse reciprocal-distance divergence give the division, with no bound on the residue degree.
Taking the constant term in the fast variables is legitimate because every nonempty selection of their oriented exponents is positive in the eventual order.
The initial block is integral by Taylor multiplication, and equality of principal parts at the marked pole extends by rationality to all conjugates.
I used R1969 for the extension of this argument in v227, including the rank-one case.

The normalized residue at \(\alpha^{-1}\) is \(-w_\alpha\).
The identity \(P_N'(\alpha)=-\alpha^{d-2}P_N'(\alpha^{-1})\) then gives v227 (12).
The signed binomial description of the torsion divisor of \(P_NC_0\) uses boundedly many exponents at most \(\deg(P_NC_0)=O_B(d)\).
Thus \(h_{\rm abs}(P_N'(\alpha)w_\alpha)\) is bounded by the length and degree estimates and \(d h_{\rm abs}(\alpha)=\log\alpha\).
The opposite height inequality gives
\[
 (2h+1)\log\alpha/d\le h_{\rm abs}(P_N'(\alpha)w_\alpha)+2\log2 .
\]
The bounded-support gap in v227 applies to the actual integral cyclotomic multiple with unchanged positive total logarithm.
Here also \(\log\alpha\to\log\theta>0\).
Hence \(h\le C'(B)d\) and (7) excludes \(h\ge d\) at these simultaneous budgets.
The fixed-polynomial threshold in v225 is never used uniformly.

The interpolation nodes of \(P_N(X)(X^M-1)\) are distinct.
Division by this monic polynomial gives an integral remainder.
Reading its top possible coefficient by interpolation gives v225 (10) with grid coefficient \(\zeta(H_h(\zeta)/P_N(\zeta)+Q(\zeta))/M\).
Its absolute sum is exactly the grid cost.
Reduction of \(Q\) realizes all integer differences by the permutation \(n\mapsto -n-1\bmod M\).
The Fourier norm dominates each coordinate, so only finitely many differences can match or improve the cost at zero.
This justifies use of a minimizer to pass from \(B_h\) to an actual disk correction.

For \(N=20j+7,\ \epsilon=1\), one has \(M=20j+5,\ h=5j+1\) and \(h/d\to1/4\).
The identity \(X^2F-G=X^5-1\) gives (13) and \(X^5-1\mid W_N\).
At neutral roots it cancels the small denominator exactly, leaving \(-H_h x^2F V_N/T_N'=O(1/N)\) at each of \(O(N)\) roots.
At \(\alpha^{-1}\) the differentiated delayed term tends to zero since the argument stays strictly inside the disk.
The limiting derivative \(-G'(\theta^{-1})\) is nonzero.
Reciprocity then controls the exterior reciprocal derivative, and the two geometric ratios decay as asserted.
This gives \(A_h=O(1)\).

The integral choice \(Q=-H_hV_N\) cancels the grid values at every node outside the fifth roots.
At the fifth roots \(1/P_N=W_N'/T_N'=O(1/N)\).
The five remaining values are bounded and the primitive ones are eventually nonzero since \(V_N\) ranges over a finite set and squarefreeness excludes a zero there.
This gives \(B_h=O(1/M)\) and a lift of supremum norm \(O(1/M)\) with least real period five.
On a tail all differences of lift values have modulus less than one, so every integral difference is zero.
The unit constant of the product recurrence propagates the congruence backwards, giving \(\pi(t)=5\).

### Source completeness and scope

I found the source identifications and applicability sufficient at the scopes below.
I checked Bell pp. 6–7, Hungerford III.6.11–14 and V.3.8, Mas12 Problem 7(a), Sanders pp. 1–2 and the product kernel in Tao10 directly.
I used the cited inspections for the other established inputs, including Hungerford III.3.9 and III.3.11 over the rational function field in characteristic \(p\).
I accept the external statements at their specified hypotheses without a new full audit of their proofs.
Hironaka identifies the construction, and only qualitative approximation is needed from the product kernel calculation.
The Wiener attribution identified in R1940 is present in C147 v190 and the bibliography.
The normalization attribution in C147 v201 follows the short relation used here.
I used prior findings only for the corresponding unchanged arguments, with the original relationship retained.
This mathematical review makes no proof-assistant verification, adoption or Task completion decision.

The proof uses the full integral recurrence, the exact cofactor and the entire neutral orbit.
The rank-deficient observation warning of C910 v16 gives no bound by itself.
The exact negation of v225 (13) requires, for every finite \(K\ge0\), a strict record \(P\) in its stated class for which every \(h\ge\deg P\) with \(A_h\le1\) has \(B_h>K\).
No such record property is proved for these families.
Even that negation would defeat only the proposed estimate.
The positive limit \(\log\theta\) leaves both alternatives for unrestricted integer polynomials open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0917_v230.md#statement) | All nonzero roots, both factor assertions, arbitrary exponents and twists in (1), primitive pairs and every cyclic order in (2), both tests and integral division. |
| [Finding](#finding) | [Period consequence](../../claims/Yin_C_G0917_v230.md#periods) | Seed factorization, exact Fourier normalization, both signs, all sufficiently large delays, all budgets, lifts and traces including zero, conditional use of v229 (3). |
| [Finding](#finding) | [Two units](../../claims/Yin_C_G0917_v230.md#proof) | Laurent extremes for both signs of the slope, (3), units, inversion, all embeddings, both norm products and the expansions in (4)–(5). |
| [Finding](#finding) | [Norm comparison](../../claims/Yin_C_G0917_v230.md#inequality) | Domain, absolute bound on \(D\), endpoint values, strict inequalities and squaring in (6). |
| [Finding](#finding) | [Exponent ranges](../../claims/Yin_C_G0917_v230.md#slopes) | All four cases, the endpoints \(-2,1\), the strict product contradictions and the sign of \(D\). |
| [Finding](#finding) | [Zero slope](../../claims/Yin_C_G0917_v230.md#zero) | Cyclotomic embedding and extension, orders one and two, Cayley polynomial, signs, all roots and both Laurent factor conclusions. |
| [Finding](#finding) | [Cyclic determinant](../../claims/Yin_C_G0917_v230.md#determinant) | Inverse coordinates, character components, torsion multiplier, all characteristics including repeated roots, rational poles and scalar denominators. |
| [Finding](#finding) | [Period argument](../../claims/Yin_C_G0917_v230.md#application) | Seed hypotheses, signs, root and cofactor estimates, empty lcm, simultaneous constants and positive-index disk correction through bilateral integrality. |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0917_v230.md#two-term) | All weights and both costs, nonvanishing, full quantifiers of (7), arbitrary disk and grid exclusions, and distinction from the fixed-input period. |
| [Finding](#finding) | [Neutral orbit](../../claims/Yin_C_G0917_v230.md#neutral) | Subsequence choices, derivative (8), (9), normalized masses, moving frequencies in (10), both limits in (11), continuous truncation and product divergence. |
| [Finding](#finding) | [Fixed relation](../../claims/Yin_C_G0917_v230.md#relation) | All signed residuals, compact arcs, absolute integral, conjugates, coprimality, full multiplicities in (12) and orders dividing \(kM\). |
| [Finding](#finding) | [Order count](../../claims/Yin_C_G0917_v230.md#orders) | Three conjugations, parity refinement, extreme coefficients, all denominator cases, uniform divergence and the implication using v227 and v225. |
| [Finding](#finding) | [Period five](../../claims/Yin_C_G0917_v230.md#shorter) | Progression, identity (13), both real roots, all neutral and grid estimates, nonvanishing, both period notions and negative indices. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0917_v230.md#origin) | Attribution of the argument, candidate dependence, arithmetic information, strict-record qualification and remaining alternatives. |
| [Finding](#finding) | [C917 v229 conventions](../../claims/Yin_C_G0917_v229.md#statement) | Fixed Pisot hypotheses, delay, reciprocal factor, shift, lift and norm for the plastic seed. |
| [Finding](#finding) | [Two tests](../../claims/Yin_C_G0917_v229.md#tests) | Choice of generators, cyclic determinant and both alternatives for each rational slope at every \(t\). |
| [Finding](#finding) | [Upper bound](../../claims/Yin_C_G0917_v229.md#bounds) | Only (3) for periodic lifts, fixed finite subset and constant, threshold and empty least common multiple. |
| [Finding](#finding) | [Seed verification](../../claims/Yin_C_G0917_v229.md#inputs) | Exterior count, reciprocal factor, finite torsion list, circle derivative and measure at this cubic. |
| [Finding](#finding) | [Cyclic quotient](../../claims/Yin_C_G0917_v229.md#algebra) | Both determinant tests, change of complementary generator and integral division of pole-free quotients. |
| [Finding](#finding) | [Subsequences](../../claims/Yin_C_G0917_v229.md#patterns) | Factorial contradiction, integral defect, signed classes, bounded ratios, diagonal selection and relations (8)–(10). |
| [Finding](#finding) | [Averaging](../../claims/Yin_C_G0917_v229.md#projection) | Translated grid, outside fractions, signs, lattice containment, character pairing and bound (11). |
| [Finding](#finding) | [Limiting division](../../claims/Yin_C_G0917_v229.md#division) | Continuous tests, cutoffs, graph and component singularities, rational identity and primitive division. |
| [Finding](#finding) | [Upper-bound conclusion](../../claims/Yin_C_G0917_v229.md#removal) | Subtraction at every translate, termination, kernel, product of differences and lcm contradiction for lifts. |
| [Finding](#finding) | [Later v229 selection](../../claims/Yin_C_G0917_v229.md#decision-slopes-of-periods) | Comparison of the appended selection with the fixed upper-bound input and R1975 after first findings. |
| [Finding](#finding) | [C917 v225 selection](../../claims/Yin_C_G0917_v225.md#decision-bounded-period-of-lifts) | Fixed argument sections selected with R1940. |
| [Finding](#finding) | [Fixed polynomial](../../claims/Yin_C_G0917_v225.md#statement) | Mixed spectrum, Fourier transform and period modulo one. |
| [Finding](#finding) | [Signed classes](../../claims/Yin_C_G0917_v225.md#periods) | Sanders on the actual finite group, repeated signs, divisors and indicator norm. |
| [Finding](#finding) | [Grouping](../../claims/Yin_C_G0917_v225.md#groups) | Minimal modulus, ratios to the gcd, splitting and fractions of translates, without using the fixed-input inverse. |
| [Finding](#finding) | [Integral subtraction](../../claims/Yin_C_G0917_v225.md#subtraction) | Shift signs, simultaneous translates and bounded Fourier cost only. |
| [Finding](#finding) | [Disk measure](../../claims/Yin_C_G0917_v225.md#disk) | Rational moments in (6), bilateral recurrence, Poisson sweep, shifted atomic reduction and norm before using the fixed-polynomial bound. |
| [Finding](#finding) | [Grid formula](../../claims/Yin_C_G0917_v225.md#construction) | Weights, minimum, integral remainders, the factor \(\zeta/M\), all integer differences and correction cost in (9)–(11). |
| [Finding](#finding) | [Two-term choice](../../claims/Yin_C_G0917_v225.md#returns) | Numerator and grid at the same positive integer index. |
| [Finding](#finding) | [Fixed threshold](../../claims/Yin_C_G0917_v225.md#full-period) | Dependence of the eventual full period on the polynomial, for comparison only. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0917_v225.md#criterion) | Class of records and simultaneous quantifiers in (13) only. |
| [Finding](#finding) | [Negation](../../claims/Yin_C_G0917_v225.md#limits) | Order of quantifiers and limitation of a failure of (13). |
| [Finding](#finding) | [Source scope](../../claims/Yin_C_G0917_v225.md#sources) | Fourier and interpolation attributions, atomic inputs and fixed-polynomial limitation. |
| [Finding](#finding) | [C917 v227 selection](../../claims/Yin_C_G0917_v227.md#decision-growth-of-periods) | Fixed choice of the period lemma and linear index consequence with R1969. |
| [Finding](#finding) | [Period and height hypotheses](../../claims/Yin_C_G0917_v227.md#statement) | Mixed minimal polynomial, both variations, total logarithm, positive indices in (2), and the precise two-term specialization. |
| [Finding](#finding) | [Period lemma](../../claims/Yin_C_G0917_v227.md#periodic) | Signed means, arc argument, induction on progressions, products with repetitions, empty product and lcm divisibility. |
| [Finding](#finding) | [Torsion height](../../claims/Yin_C_G0917_v227.md#torsion) | Signed binomial description with exponents bounded by the degree and (5) at a nontorsion argument. |
| [Finding](#finding) | [Principal parts](../../claims/Yin_C_G0917_v227.md#compression) | Integral short denominator in (7), scale separation, division modulo the marked factor and extraction of the integral initial block. |
| [Finding](#finding) | [Height of the weight](../../claims/Yin_C_G0917_v227.md#trace) | Atomic lift, integer germ, variation, simple poles, bounded presentation, reciprocal derivative and (12) through the height estimate. |
| [Finding](#finding) | [Linear bound](../../claims/Yin_C_G0917_v227.md#two-term) | Nonzero quotient, height lower bound, gap for the cyclotomic multiple and \(h\le C'(B)d\) with arbitrary disk correction. |
| [Finding](#finding) | [C901 v166 selection](../../claims/Yin_C_G0901_v166.md#decision-primitive-plastic-salem-boyd-factors) | Root argument and R0562 v1226 only. |
| [Finding](#finding) | [Plastic families](../../claims/Yin_C_G0901_v166.md#statement) | Both delay families with the opposite sign convention, without dilation or atom conclusions. |
| [Finding](#finding) | [Root argument](../../claims/Yin_C_G0901_v166.md#roots) | Strict exterior count, inverse, Salem factor, convergence and coprimality. |
| [Finding](#finding) | [L462 v24](../../ledger/Yin_L_G0462_v24.md#all-delays) | Both signs, three conjugations, finite list, simplicity and torsion degree at most thirty, before the resultant estimate. |
| [Finding](#finding) | [C147 v140 selection](../../claims/Yin_C_G0147_v140.md#decision-averaged-salem-transfer) | Comparison argument and R1394 only. |
| [Finding](#finding) | [Original trace scope](../../claims/Yin_C_G0147_v140.md#statement) | Original plus sign and selected delays for comparison. |
| [Finding](#finding) | [Initial coefficients](../../claims/Yin_C_G0147_v140.md#comparison) | Newton identity for \(j<N\) only, rechecked for each sign and every delay here. |
| [Finding](#finding) | [C934 v7 selection](../../claims/Yin_C_G0934_v7.md#decision-finite-quadratic-minima) | Kernel calculation in the argument selected with R1939. |
| [Finding](#finding) | [Product kernels](../../claims/Yin_C_G0934_v7.md#energy) | Mass, concentration and uniform continuity on a fixed torus, extended to complex tests. |
| [Finding](#finding) | [C147 v186 selection](../../claims/Yin_C_G0147_v186.md#decision-explicit-pisot-return-gaps) | Disk calculation with R1453 only. |
| [Finding](#finding) | [Disk sweep](../../claims/Yin_C_G0147_v186.md#torsion) | Boundary masses, interior probabilities, nonnegative moments and contraction of variation. |
| [Finding](#finding) | [C147 v190 selection](../../claims/Yin_C_G0147_v190.md#decision-torsion-corrections-for-divided-traces) | General atomic lemma and R1464 only. |
| [Finding](#finding) | [Moment convention](../../claims/Yin_C_G0147_v190.md#support) | Nonnegative powers beginning at zero, without the separate prime hypotheses. |
| [Finding](#finding) | [Atomic reduction](../../claims/Yin_C_G0147_v190.md#atomic) | General modulus, mean square, almost periods, bilateral congruence, finite torsion support and Wiener attribution. |
| [Finding](#finding) | [C147 v201 selection](../../claims/Yin_C_G0147_v201.md#decision-total-expansion) | Selection with R1477 and location of the normalization credit. |
| [Finding](#finding) | [Integral germ](../../claims/Yin_C_G0147_v201.md#moments) | Combined variation, nonzero distinct expanding frequencies and integrality starting at zero. |
| [Finding](#finding) | [Radial logarithm](../../claims/Yin_C_G0147_v201.md#transform) | Reflection at radii avoiding poles, positive measures, square-root estimate and bounded pole contribution. |
| [Finding](#finding) | [Short presentation](../../claims/Yin_C_G0147_v201.md#poles) | Analytic pair, diagonal extraction, energy and separation through the bounded relation, before reduced denominator normalization. |
| [Finding](#finding) | [C147 v199 selection](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Choice of the separation and collision argument only. |
| [Finding](#finding) | [First coefficient](../../claims/Yin_C_G0147_v199.md#separation) | Separation condition transferred to the real analytic pair of v201. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v199.md#entropy) | Second and fourth moments, two entropy bounds and order of choices. |
| [Finding](#finding) | [Common shifts](../../claims/Yin_C_G0147_v199.md#supports) | Cardinality bound, decreasing thresholds and low-energy band. |
| [Finding](#finding) | [Short relation](../../claims/Yin_C_G0147_v199.md#collision) | Joint entropy deficit, restoration error below separation and nonzero integer pair of bounded lengths. |
| [Finding](#finding) | [C147 v217 selection](../../claims/Yin_C_G0147_v217.md#decision-short-quotient-residues) | Underlying fixed presentation and nontorsion intersection argument only. |
| [Finding](#finding) | [Laurent presentation](../../claims/Yin_C_G0147_v217.md#limit) | Eventual exact relations, free quotient, geometric coprimality and width. |
| [Finding](#finding) | [Patterns](../../claims/Yin_C_G0147_v217.md#point) | Fixed coefficient blocks and the homogeneous nondegeneracy condition only. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G0147_v217.md#nontorsion) | Gcd estimate relative to each width, multiplicities and exclusion of common nontorsion zeros. |
| [Finding](#finding) | [C345 v236 selection](../../claims/Yin_C_G0345_v236.md#decision-sparse-reciprocal-templates-reviewed) | Source of the bounded-character input and R0562 v236 only. |
| [Finding](#finding) | [Bounded character](../../claims/Yin_C_G0345_v236.md#source) | BMZ07 Theorem 4.1 on geometric components of codimension at least two with trivial twists. |
| [Finding](#finding) | [C147 v219 selection](../../claims/Yin_C_G0147_v219.md#decision-one-circle-pole) | Original hypotheses and division argument selected with R1964. |
| [Finding](#finding) | [Earlier pole hypotheses](../../claims/Yin_C_G0147_v219.md#statement) | Simple poles, normalized residues and the distinction from the bounded residue-degree theorem. |
| [Finding](#finding) | [Factors](../../claims/Yin_C_G0147_v219.md#setup) | Noncollision, nontorsion zero count, persistence and (3), without an escape assumption here. |
| [Finding](#finding) | [Exponent scales](../../claims/Yin_C_G0147_v219.md#scales) | Saturated subgroup, ordered extrema, full second denominator and successive divisions (6). |
| [Finding](#finding) | [Grid projection](../../claims/Yin_C_G0147_v219.md#grid) | Greatest remaining exponent, stabilized phases, multiplicities, projection of each component and differential. |
| [Finding](#finding) | [Regular zero](../../claims/Yin_C_G0147_v219.md#regular) | Nonzero remainder, exclusions on fibers, simple marked zero and local real phase. |
| [Finding](#finding) | [Laurent coefficients](../../claims/Yin_C_G0147_v219.md#principal) | Repeated factors, continuous finite-dimensional space across the zero and variation estimate (9). |
| [Finding](#finding) | [Transverse integral](../../claims/Yin_C_G0147_v219.md#integral) | Compactness, fixed cutoffs, nonnegative limit, divergent integral and finite repetition. |
| [Finding](#finding) | [Earlier trace application](../../claims/Yin_C_G0147_v219.md#traces) | The presentation step only, before imposing a residue-degree bound. |
| [Finding](#finding) | [Earlier proof scope](../../claims/Yin_C_G0147_v219.md#origin) | Retention of the earlier denominators and location of the approximation input. |
| [Finding](#finding) | [C934 v14 selection](../../claims/Yin_C_G0934_v14.md#decision-mixed-grids) | Lattice and convergence input to v219 only. |
| [Finding](#finding) | [Lattice coordinates](../../claims/Yin_C_G0934_v14.md#limits) | Diagonalization, finite generators, exact versus modular relations and character averages. |
| [Finding](#finding) | [C147 v126 selection](../../claims/Yin_C_G0147_v126.md#decision-cyclotomic-free-sparse-corrections) | Choice of torsion argument with R1379 only. |
| [Finding](#finding) | [Signed factors](../../claims/Yin_C_G0147_v126.md#torsion) | Bordered minors, minimal blocks, intersections, derivative layers and signed rotated binomials with multiplicities. |
| [Finding](#finding) | [C262 v2 selection](../../claims/Yin_C_G0262_v2.md#decision-complete-retained-adoption) | Original self-review of the rational block bound. |
| [Finding](#finding) | [Minimal relation](../../claims/Yin_C_G0262_v2.md#statement) | First assertion with rational coefficients, repetitions and signs only. |
| [Finding](#finding) | [Relative order](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | Cyclotomic degrees at prime powers, squarefree grouping and the prime two. |
| [Finding](#finding) | [C345 v204 selection](../../claims/Yin_C_G0345_v204.md#decision-cyclotomic-resultants-reviewed) | Minimal block calculation in the argument selected with R0562 v204. |
| [Finding](#finding) | [Mann attribution](../../claims/Yin_C_G0345_v204.md#orders) | Rational block order and secondary attribution through Evertse only. |
| [Finding](#finding) | [C933 v4 selection](../../claims/Yin_C_G0933_v4.md#decision-common-powers-of-conjugates) | Elementary height rules preceding the external inequality. |
| [Finding](#finding) | [Place conventions](../../claims/Yin_C_G0933_v4.md#weights) | Complex multiplicities, finite weights, inversion, products and powers only. |
| [Finding](#finding) | [C917 v228 selection](../../claims/Yin_C_G0917_v228.md#decision-many-periods) | Earlier construction identified with R1971 for comparison. |
| [Finding](#finding) | [Growing periods](../../claims/Yin_C_G0917_v228.md#statement) | Both variation bounds and a positive limiting logarithm for motivation only. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Rank qualification with R1668 only. |
| [Finding](#finding) | [Arithmetic observation](../../claims/Yin_C_G0910_v16.md#statement) | Integral reciprocal center and denominator warning for comparison. |
| [Finding](#finding) | [Rational rank](../../claims/Yin_C_G0910_v16.md#observations) | Aggregate rank below half the degree in the perturbation space. |
| [Finding](#finding) | [Compressed data](../../claims/Yin_C_G0910_v16.md#filters) | Limits of tests built from partial power sums and evaluations only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the active assignment. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and unrestricted alternatives, without completion review. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain and total logarithmic measure for scope only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | December 15 arithmetic observation and distinction between two-term costs and arbitrary lifts. |
| [Finding](#finding) | [Period question](../../strategies/Yin_S_G0004.md#periodic-lifts) | December 15 fixed-seed tests for context only. |
| [Finding](#finding) | [Cyclotomic irreducibility](../literature/Bel17/Yin_U001.md#bel17-u001) | Bell, pp. 6–7, primitive conjugates, integrality and rational degrees. |
| [Finding](#finding) | [Polynomial Bézout identity](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | III.3.9 and III.3.11 over a field, including use with a nonreduced quotient. |
| [Finding](#finding) | [Salem convention](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Degree, unique positive exterior root, inverse and neutral conjugates. |
| [Finding](#finding) | [Total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading coefficient, multiplicities, log measure, absolute height and the irreducible case of Kronecker. |
| [Finding](#finding) | [Salem–Boyd convention](../literature/Hir06/readme.md#reciprocal-sequence-method-attribution) | Published pp. 497 and 504, §3.1 (4), reversal and both signs. |
| [Finding](#finding) | [Construction background](../literature/Hir06/Yin_U001.md#hir06-u001) | Classical exterior-root comparison, for attribution only. |
| [Finding](#finding) | [Rouché comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 with strict inequality on the unit circle and small exterior circles. |
| [Finding](#finding) | [Sanders edition](../literature/San20/readme.md#arxiv-v5) | Preprint v5 and location of Theorem 1.1. |
| [Finding](#finding) | [Fourier norm](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Probability on the finite cyclic group and absolute sum on its dual. |
| [Finding](#finding) | [Signed cosets](../literature/San20/Yin_U001.md#san20-u001) | Theorem 1.1 for the integral defect and for the differences in the period lemma. |
| [Finding](#finding) | [Newton identities](../literature/Mas12/readme.md#newton-identity-selected-attribution) | Problem 7(a), general elementary symmetric coefficients before the finite-field application. |
| [Finding](#finding) | [Interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 3.3.1–2 for distinct complex nodes in v225 (10). |
| [Finding](#finding) | [Fejér weights](../literature/Sil12/Yin_U001.md#sil12-u001) | Section 6 triangular weights only. |
| [Finding](#finding) | [Torus notes](../literature/Tao10/readme.md#edition) | March 2010 HTML edition and formula transcriptions. |
| [Finding](#finding) | [Poisson formula](../literature/ABR01/readme.md#selected-poisson-attribution) | Unit mass, positivity and reproduction of harmonic polynomials in the disk. |
| [Finding](#finding) | [Integration text](../literature/Tao11/readme.md#edition) | Preliminary edition and page mapping. |
| [Finding](#finding) | [Product integrals](../literature/Tao11/Yin_U001.md#fubini) | Tonelli for nonnegative angular integrands and finite product variation. |
| [Finding](#finding) | [Finite patterns](../literature/Eve99/Yin_U001.md#eve99-u001) | Homogeneous nondegenerate blocks up to common torsion scalar, (2.1). |
| [Finding](#finding) | [Fixed support](../literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2 for the nonzero integer multiple with bounded support and positive total log measure. |
| [Finding](#finding) | [Bell original](../../literature/pdf/Bel17--author-2017.pdf#page=6) | Pages 6–7, Theorem 7 and subsequent irreducibility and field statements. |
| [Finding](#finding) | [Gauss's lemma](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–14, pp. 162–164, content, primitive products and polynomial unique factorization before localization. |
| [Finding](#finding) | [Embedding extension](../../literature/pdf/Hun74.pdf#page=286) | V.3.8, pp. 260–261, extending the root-field isomorphism to a splitting field and restricting. |
| [Finding](#finding) | [Newton formula](../../literature/pdf/Mas12.pdf#page=2) | Page 2, Problem 7(a), identity for every index up to the number of variables. |
| [Finding](#finding) | [Sanders transform](../../literature/pdf/San20--arxiv-v5.pdf#page=1) | Section 1, normalization and indicator norm. |
| [Finding](#finding) | [Sanders theorem](../../literature/pdf/San20--arxiv-v5.pdf#page=2) | Theorem 1.1, integer coefficients and uniform bound at fixed norm, statement only. |
| [Finding](#finding) | [Product convolution](../../literature/pdf/Tao10/equidistribution-20100328.html#weyl-equi) | Proof of Proposition 9, convolution, kernel formula and mass only, with no quantitative rate. |
| [Finding](#finding) | [Bibliographic keys](../../literature/references.bib) | Registration of the cited works, including Man65 and CEF19. |
| [Finding](#finding) | [R1975](Yin_R_G1975_v1.md#finding) | Independent v229 review compared after first findings for the seed, tests, (3), removal and lift only. |
| [Finding](#finding) | [R1969](Yin_R_G1969_v1.md#finding) | Independent v227 review of the period lemma, principal parts including rank one, height estimate and linear index bound. |
| [Finding](#finding) | [R1940](Yin_R_G1940_v1.md#finding) | Independent v225 review of the cyclic convention, grouping, atomic reduction, grid correction, fixed threshold and record criterion. |
| [Finding](#finding) | [Wiener attribution](Yin_R_G1940_v1.md#wiener-source) | Cuny, Eisner and Farkas, v6, Theorem 1.1, p. 1, atomless one-sided mean square only. |
| [Finding](#finding) | [R0562 v1226](Yin_R_G0562_v1226.md#finding) | Independent C901 v166 review of the plastic root count, both signs and convergence. |
| [Finding](#finding) | [R1114 v23](Yin_R_G1114_v23.md#return-exponent-review) | Independent review of the all-delay root and torsion argument of L462 v24 through the degree bound. |
| [Finding](#finding) | [R1394](Yin_R_G1394_v1.md#finding) | Independent initial-coefficient check in C147 v140, without transferring its delay selection. |
| [Finding](#finding) | [R1939](Yin_R_G1939_v1.md#finding) | Independent check of finite product convolution in C934 v7. |
| [Finding](#finding) | [R1453](Yin_R_G1453_v1.md#finding) | Independent disk sweep in C147 v186. |
| [Finding](#finding) | [R1464](Yin_R_G1464_v1.md#finding) | Independent bilateral atomic reduction in C147 v190. |
| [Finding](#finding) | [R1477](Yin_R_G1477_v1.md#finding) | Independent transform and meromorphic checks in C147 v201 up to the short relation and the separate attribution note. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Corresponding independent rounding and shift arguments only, without assuming a matching digest for the current v199. |
| [Finding](#finding) | [R1938](Yin_R_G1938_v1.md#finding) | Matching full C147 v199 digest and independent coverage of the separation and relation steps. |
| [Finding](#finding) | [R1962](Yin_R_G1962_v1.md#finding) | Independent C147 v217 review of the Laurent presentation, torsion counts and proper intersections. |
| [Finding](#finding) | [R0562 v236](Yin_R_G0562_v236.md#finding) | Independent BMZ07 source and untwisted hypothesis check in C345 v236. |
| [Finding](#finding) | [R1964](Yin_R_G1964_v1.md#finding) | Independent C147 v219 review of projection, avoidance and division within its original hypotheses. |
| [Finding](#finding) | [R1950](Yin_R_G1950_v1.md#finding) | Independent check of lattice coordinates and character convergence in C934 v14. |
| [Finding](#finding) | [R1379](Yin_R_G1379_v1.md#finding) | Independent torsion-divisor argument for C147 v126. |
| [Finding](#finding) | [R0532](Yin_R_G0532_v1.md#current-complete-unit-root-block-finding) | Constructor self-review of the rational block bound in C262 v2. |
| [Finding](#finding) | [R0562 v204](Yin_R_G0562_v204.md#cyclotomic-resultants) | Independent rational block calculation in C345 v204. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Independent height conventions in C933 v4 only. |
| [Finding](#finding) | [R1971](Yin_R_G1971_v1.md#finding) | Independent C917 v228 statement coverage for the motivating example only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent C910 v16 rank and test scope for comparison only. |
