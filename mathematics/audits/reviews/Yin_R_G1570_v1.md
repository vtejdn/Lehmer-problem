---
author: Yin
---

# Independent whole-proof review of the dyadic grid and circle distances in C917 v47

<a id="finding"></a>
## Whole-proof finding

At 2026-12-12T23:58 UTC I found no mathematical gap or unresolved necessary input in [C917 v47](../../claims/Yin_C_G0917_v47.md#statement) and recommend adoption at its stated scope.
I checked lines 1–291, 17,981 bytes, SHA-256 `6FD6D3212BE6C98D07C1D330EB4CB05CADF2F30A0649F501D0DAD2282B2C1139`.
The exact arithmetic distance is the even one.
The additive estimate holds separately for each of the three pairs, with the smaller distance bounded and with (1) retained also for varying inputs.

Sheng Yin is the human record author.
I am a separate Codex reviewer with no participation in developing or repairing the proof.
I received the fixed candidate, review instructions and dependency pointers without proposer discussion or defense.
The candidate identifies the earlier parity observation.
I formed my findings from the proof and its mathematical inputs, including both arithmetic directions in v42, before opening R1565 or consulting other prior findings.
This is a mathematical review without proof-assistant verification, adoption or Task completion.

### Arithmetic and parity, lines 10–34 and 69–84

Write \(a=2^t\), \(t\ge2\), and \(r=n/4\).
Irreducibility and positive measure exclude torsion roots, so the sampled \(F_j,X,Y,T\) are defined and nonzero.
The full powered multisets give integral coefficients, and inversion permutes each multiset with product one.
Thus \(F_j(z^{-1})=z^{-d}F_j(z)\), \(T(z^{-1})=T(z)\) and \(T(-z)=1/T(z)\).
In particular \(x=T(\zeta)\) is in \(K^\times\) and \(\tau x=x^{-1}\).

The translate \((1+Z)^n+1\) reduces to \(Z^n\) modulo two with constant term two.
It is Eisenstein, giving degree \(n\), total ramification, residue field \(\mathbb F_2\) and \(v_2(1-\zeta)=1/n\).
All odd powers of \(\zeta\) are conjugates, with inverse pairs giving the \(n/2\) real embeddings of \(K\).
For odd \(j\), both \(1\pm\zeta^j\) have norm two, are supported at the same prime and have valuation \(1/n\).
Conjugation fixes their quotient times \(i\), hence \(w_j\) is a real unit.
The relations \(w_{-j}=-w_j,\ w_{j+n}=-w_j^{-1}\) and the images \(\pm i\) of \(i\) give Galois stability of \(W_n\).
The action \(s\) of five satisfies \(s^r=\tau\), since successive squaring gives \(v_2(5^{2^h}-1)=h+2\) and so \(5^r\equiv1+n\bmod 2n\).
Here \(\tau\) fixes \(i\) and sends \(w_j\) to \(-w_j^{-1}\).

I checked the extraction in the specified subgroup.
On \(W_n/W_n^2\), \(N=s-1\) satisfies \(N^r[w_1]=[-1]\ne0\) by characteristic two and reality, with \(N[-1]=0\).
Applying \(N^{r-j}\) at the least occupied index \(j\) shows that the iterates through \(r\) are independent, exhaust the generator bound \(r+1\) and put \([-1]\) in every nonzero invariant subspace.
The kernel of reduction to local unit square classes modulo four is invariant by uniqueness of the prime.
A local square root \(c\) of \(-1\) modulo four would make \((c\pm i)/2\) integral by their sum \(c\) and product \((c^2+1)/4\).
Conjugation fixes the residue field, yet the roots differ by the unit \(i\).
Thus the kernel vanishes and a unit in \(W_n\) congruent to one modulo four is a square there.
If \(b^2\equiv1\bmod 2^{k+1}\) for \(k>1\), the valuations of \(b\pm1\) sum to at least \(k+1\) and their minimum is at most one.
Choosing the sign of \(b\) inside \(W_n\) gives depth at least \(k\), including the trivial cases \(b=\pm1\).
Induction yields v42 (4).

For the full-power congruence, \(F_{2j}(z^2)=F_j(z)F_j(-z)\) sends coefficient \(f_h\) to \((-1)^hf_h^2\) plus twice an integral polynomial in the coefficients.
This fixes residues modulo two and gains one digit from any positive congruence depth.
Comparing \(F_1,F_2\) and iterating \(t\) more times gives \(F_a-F_{2a}=2aU\).
The bracket in \(X-Y=2a(U(-z)F_{2a}(z)-U(z)F_{2a}(-z))\) vanishes modulo two.
Since \(Y(0)=1\), translation by one retains an odd coefficient.
Its first such index \(h\) gives the unique minimum valuation \(h/n\le2d/n<1\) at \(\zeta-1\).
Hence \(v_2(x-1)\ge t+2-2d/n>t+1\), without assuming \(Y(\zeta)\) is a unit.

For admissible \(y\), \(x/y\in W_n\) has depth at least \(t+1\) from one, so \(x/y=\gamma^a\) with \(\gamma=\pm\prod w_j^{-c_j}\).
For odd \(j,l\), the two factors \(\zeta^j-\zeta^l,1-\zeta^{j+l}\) have valuations at least \(2/n\), including zero factors.
They offset the denominator valuation \(4/n\) in the difference of the values of \(u/(1-u)^2\) in v42.
Consequently \((w_j/w_l)^2\equiv1\bmod4\).
The identity \(w_1^2+1=-4\zeta/(1-\zeta)^2\) gives \(v_2(w_1^2+1)=2-2/n>1\), whence \(v_2(w_1^2-1)=1\) and \(v_2(w_1^4-1)=3-2/n\).
For an even sum only signs, ratios and powers of \(w_1^2\) are needed, including negative powers.
Their squares are one modulo four and \(t-1\) further squarings reach depth \(t+1\).
For an odd sum, \(\gamma/w_1\) has even sum.
Starting at the fourth power, each further squaring of \(w_1\) gains exactly one since the sum with one has valuation one.
In
\[
 \gamma^a-1=(w_1^a-1)+w_1^a((\gamma/w_1)^a-1)
\]
the first valuation is \(t+1-2/n\) and the second is at least \(t+1\), excluding cancellation.
Thus precisely the even lists give admissible \(y=x/\gamma^a\).
For every such realization \(a^{-1}\log|\sigma y|=f(z)+\sum c_j L_j(z)\) with the plus sign.
Each real embedding occurs twice on the uniform grid, so the costs agree exactly in both directions.
This proves (2) and leaves \(G=\mathcal G_n\) unrestricted.

### Inverse rows and sampling, lines 18–28 and 86–165

For any extra lower cutoff, start a block of \(4d+1\) successive powers of two so far out that \(2^{4d}e^{-n^{1/4}}<1\).
A failure at \(n\) gives \(|1-\rho^{2^h n}|\le2^h|1+\rho^n|<1\) for \(1\le h\le4d\), hence \(|1+\rho^{2^h n}|>1\).
The \(4d\) factors cannot exclude the whole block.
All subsequent estimates use the same grid for every factor.

A grid monomial has mean zero unless its exponent is \(kn\), when the mean is \((-1)^k\).
This gives orthogonality and squared norm two on \(I_n\).
Inversion and negation have four-point orbits, leaving \(n/4\) coordinates for the indicated symmetries.
The circle normalization is identical.
Taking real parts in the radial logarithm series gives \(L_j=\sum_{l\ {\rm odd}} E_{lj}/l\) with quadratic convergence on the circle and ordinary convergence by alternating periods on the grid.
The \(T_l\) are commuting signed permutations.
On a joint orthonormal eigenbasis their characters satisfy \(\chi(-1)=1,\ \chi(1+n)=-1\).
The conductor must be \(2n\) since any proper divisor divides \(n\), and \(1+n=5^r\bmod 2n\) with \(r\) even rules out quadratic characters.
Thus the eigenvalues \(L(1,\chi)\) give \(\|\mathcal A^{-1}\|\ll\log(2n)\) by the checked CDPR16 bound below.

For \(B=B_0\) the alternating residue tails have squared row norm at most \(2(\sum_{k>B}k^{-2}+B/n^2)\), since each input column occurs for at most two odd residues below \(n\).
In \(\mathcal K_0\mathcal A_0\) with both factors cut at \(B\), divisor summation through \(B\) leaves the identity.
Products \(B<m\le B^2\) occupy distinct columns in each row by \(2B^2<n\) and odd invertibility.
Their coefficients are at most \(\tau_0(m)/m\ll m^{-3/4}\) in modulus, using \(h+1\le p^{h/4}\) for \(p\ge16\) and finite primewise suprema for smaller primes.
The squared row error is \(O(B^{-1/2})\).
The omitted part of \(\mathcal K_0\mathcal A\) costs \(O((1+\log B)B^{-1/2})\) in row norm.
Right multiplication of the error by \(\mathcal A^{-1}\) gives v43 (4) uniformly in the row.

In the Gram matrix for the selected output rows, matching input columns requires \(mu\equiv\pm lv\bmod n\).
Two matches give \(ml'\equiv\pm m'l\bmod n\) after canceling the unit \(u\).
Positivity and \(2B^2<n\) force equality.
Each reduced \(m/l=p/q\) determines at most one \(v\in I_n\) for fixed \(u\) and contributes at most \(\sum_{k\ge1} k^{-2}/(pq)\) in modulus.
The sum of \(1/(pq)\) in one row is at most \(1+(1+\log s)^2\) by splitting at \(pq=s\).
Taking the square root of the Gram bound and adding the Euclidean sum of row errors proves (6) even for rows near \(n/2\).
Ordinary equality gives the same ratio estimate on the circle.
The multiplier at divisor \(m\) in either inverse composition is \(m^{-1}\sum_{l\mid m}\mu_{\rm M}(l)\), so a finite prefix through the last selected row suffices.

Reflection contributes \(\log^+|\gamma|\) plus a logarithm with coefficient \(-\rho^j/(2j)\) at frequency \(j\).
The two constant sums agree, conjugation gives reality and negation removes even modes.
Summing the \(4d\) contributions and dividing by \(a\) gives the bound on \(b_j\).
For \(w=\rho z\) at angle distance \(\theta>0\), geometric partial sums cost at most \(2/|1-w|\ll1/\theta\).
Partial summation beyond \(D\), splitting first at \(\lceil1/\theta\rceil\) when \(\theta<1/D\), gives the two tails in v47.
After removing one nearest point per factor, the remaining angle of rank \(h\) is at least \(\pi h/n\), even for a tie.
With \(M=n/D\), the sums of \((1+\log(M/h))^2\) for \(h\le M\) and \((M/h)^2\) for \(h>M\) are each \(O(M)\) by integration.
At the removed point \(n|1-w|\ge |1-w^n|=|1+\rho^n|\), so the logarithm and partial sum together cost \(O(n^{1/4}+\log n)\), even at angle zero.
Division by \(\sqrt n\) gives \(O(n^{-1/4})\).
Summing the individual norm errors and dividing by \(\sqrt2\) for coefficients proves (8) throughout \(1\le D<n/2\), independently of the cutoff in v43's operator theorem.

### Uniform constants, high indices and tails, lines 124–221

Put \(Q=H^2\log^2(2+H)\ge1\) and \(W=C_0(2d)\) as in v47.
It suffices in addition to the v43 grid hypotheses to impose \(n\ge W^{200}R^{C_1Q}\).
The choices below are absolute.
Both input norms in coefficients are \(O(d/a)\) by (8).
Applying a single inverse row to the difference between corrected and input vectors gives \(O(d+H)\) for every coefficient.
Above \(W^6\) the uncorrected inverse coordinate on the circle is bounded by \(2d\tau_0(j)/(aj)\le4d/(a\sqrt j)\).
On the grid, discarding the remainder after \(W^4\) and replacing the inverse row on the retained data costs
\[
 O\big(d(W^{-2}+n^{-1/4}+n^{-1/16}\log(2n))\big).
\]
Since \(B_0 W^4<n/2\), a retained \(k\) can contribute only for \(lk=j\), each term costing at most \(2d/(aj)\).
The sum is at most \(2dW^4/(aj)\).
Using \(n^{-1/16}\log(2n)\ll n^{-1/32}\le W^{-25/4}\), a sufficiently large fixed \(C_0\) makes both inverse bounds at most \(1/2\).

On an occupied high row the inverse coordinate of the corrected vector is \(c_j\) plus the uncorrected inverse coordinate.
Its modulus is at least \(|c_j|-1/2\ge |c_j|/2\) by integrality.
For \(s>0\), (6) and cost at most \(2H\) give, with an absolute \(A\ge1\),
\[
 \sqrt s\le\|c|_S\|_2\le AH\big(\log(2s)+\sqrt{s}\,n^{-1/32}\big).
\]
Since \(H\le 2^Q\), choosing \(C_1\ge32(1+\log_2(2A))\) absorbs the last term into half the left side.
Then \(\log(2s)\le2s^{1/4}\) gives \(s\le(4AH)^4\).
Substitution gives \(\sqrt s\le\|c|_S\|_2\le2AH\log(2(4AH)^4)\), hence \(s+\|c|_S\|_1\le KQ\) for an absolute \(K\) by Cauchy–Schwarz.
This also covers \(s=0\).
The circle estimate has no error term to absorb.
As \(s+2\le2^{s+1}\), the right side of (10) is at most \(W^{64}R^{4s+11}\).
Increasing \(C_1\) to at least \(4K+11\) gives strict (10).
Taking \(C\ge C_1+200\log_2 C_0\) in (3) suffices since \(R\ge2\).
The constants are independent of \(P,d,a,\mu,H,R,n\), the labels and their lifted residues.
In particular low multiplicities enter only the truncation error and do not count as separate vertices in (10).

Rounding \(R\) down costs at most a factor \(\sqrt2\) in the error.
The low column frequencies are at most \(W^{30}R\le D=W^{32}R<n/2\).
Cutting a column at \(B<n/2\) costs squared norm \(2\sum_{l>B,\ l\ {\rm odd}}l^{-2}\) in the circle or rational space.
On the grid odd powering permutes the samples.
For index one, each alternating progression starts at \(k\) if \(k>B\), otherwise at \(k+n\), for odd \(1\le k<n\).
Pairing the two possible residues and using the basis norm gives squared error at most \(4(\sum_{k>B}k^{-2}+B/n^2)\).
Thus the low and high column errors are respectively \(O(W^{-6}(d+H)R^{-1/2})\) and \(O(KQR^{-1/2})\).
The input error is \(O(dW^{-16}R^{-1/2}+dn^{-1/4})\), also \(O(QR^{-1/2})\) by the imposed sizes.
This proves (9) separately at each end of either transport, using original coefficient magnitudes and cutoffs before merging, even if a moved label becomes small or restored tails overlap.

### Components, signs and parity, lines 208–268

Keep the entire low vector fixed at vertex one, including zero coordinates through \(D\).
A path from the specified root has at most \(s\) edges, with a factor up to \(D\) possible only at the low root.
Thus each rational label has odd numerator and denominator at most \(DR^s\), and each allowed harmonic has both at most \(DR^{s+1}\), since the low root itself has label one.
Two cross products have sum at most \(2D^2R^{2s+2}<n\).
Congruence up to sign modulo \(n\) between these harmonics forces actual equality, which in turn gives identical residues modulo \(2n\).
This checks all pairs, including harmonics at one vertex, alternative witnesses for an edge and edges closing cycles.

Starting on the grid, a tree match \(lj_u\equiv\pm mj_v\bmod n\) lifts modulo \(2n\) with an optional \(n\) added.
Inverting odd \(m\) and multiplying by odd \(l\) both preserve the class of \(n\) modulo \(2n\).
Consequently \(j_v\equiv\pm j_*x_v+\epsilon_v n\) with one bit per vertex and zero bit at the root.
The orientation sign disappears under \(E_{-k}=E_k\), while translation gives \((-1)^{\epsilon_v}\) for every odd harmonic of the vertex.
Canceling the odd root \(j_*\) in comparisons and using the cross products proves that precisely the matched terms combine, with their full relative signs.
In particular no extra cycle sign survives.
Process the low component first.
In each other component a common positive odd dilation avoids the earlier finite frequency sets, since each pair forbids at most one value.
It preserves internal equalities and inequalities.
This includes isolated vertices and the case of no high vertices.
Each frequency class therefore contributes twice the square of the same signed sum on both sides.

After restoring the tails, v46 (2) applies with the full \(f\) in the odd integer subspace.
For reduced odd fractions \(u/b,v/e\) let \(k(i,j)=\gcd(i,j)^2/(ij)\).
Matching harmonics gives inner product \(\kappa k(ue,vb)=\kappa k(u,v)k(b,e)\), where \(\kappa=2\sum_{l\ {\rm odd}}l^{-2}\).
The factorization follows prime by prime by splitting the valuation of each reduced fraction into its positive and negative parts.
Only harmonics divisible by \(b\) project to integer coordinates, giving \(V_u/b\).
Sharing independent mean-\(1/p\) signs at each prime level across denominators yields \(\mathbb E Z_b=1/b\) and \(\mathbb E Z_b Z_e=k(b,e)\) by cancellation at common levels.
This matches both the mixed terms with \(f\) and all column pairs in the squared norm.
Some realization has squared norm at most its expectation and hence norm at most the transported norm.
All sign changes and mergers of equal numerators preserve the sum modulo two.

Starting on the circle, the tree labels are the exact ratios to the original integer root label.
The low component uses multiplier one.
Any common odd multiplier on another component preserves internal matches modulo \(2n\) and creates no new ones modulo \(n\), by canceling it and the root before the cross product test.
Against placed components each pair forbids at most two residues modulo \(n\), because the frequency being multiplied is odd.
There are at most \(2(D+sR)^2\le2D^2(s+1)^2<n/2\) exclusions by (10).
One of the \(n/2\) odd residues therefore works at each step.
Use one lift for the whole component.
Reduction to \(I_n\) is unique up to orientation modulo \(n\), with no odd boundary class at zero or \(n/2\).
The translation bit modulo \(2n\) again gives exactly one coefficient sign for all odd harmonics.
This preserves the truncated norm and parity in the reverse direction, regardless of the original integer labels' sizes.
No rounding of a rational column is needed in this direction.

### Infima, growing grids and determinant, lines 36–67 and 270–291

All classes are nonempty by the zero list or a single unit coefficient at index one.
On the smaller side a minimizing sequence eventually has cost at most \(2H\).
The two truncation errors add, the middle comparison never increases cost and the opposite infimum is bounded by the resulting costs.
This proves (3) without attainment, for either ordering and each parity separately.
For fixed \(P,a\), finite circle costs allow fixed \(H\), then arbitrary fixed \(R\) as \(n\) grows through (1), proving (4).
For varying inputs one cannot simply insert fixed \(R\) into the displayed hypothesis of (3) at the endpoint \(n=(2d)^{256}\).
Instead \(n/(2d)^{200}\ge n^{7/32}\to\infty\), so with one bounded \(H\) the internal condition \(n\ge W^{200}R^{C_1Q}\) holds eventually for each fixed \(R\).
The original grid hypotheses of v43 still hold.
Letting \(R\) grow after taking the upper limit proves vanishing difference even if the smaller side switches.

Splitting the signed odd binomial powers gives allowed constant-one products, including empty products.
With \(M_*=\max|\beta|>1\), a zero from a base of modulus \(M_*^{2a}\) of \(F_{2a}(z)\) cannot be a zero of a cyclotomic factor or \(F_a(z)\).
A matching base of \(F_{2a}(-z)\) would force a collision at \(4a\), excluded by degree preservation.
Thus the difference is nonzero for every allowed pair.
For \(u=\log|A^aX|,\ v=\log|B^aY|\), both means are \(3a\mu\) since \(m(F_j)=j\mu\) and cyclotomic factors have zero mean logarithm.
Circle zeros are integrable logarithmic singularities, and any initial monomial of the difference has zero log modulus on the circle.
For the products obtained from the list, \(u-v=a(f+\sum_j c_jL_j)\) almost everywhere.
Integrating the majorant \(\log2+(u+v+|u-v|)/2\) and using \(\|u-v\|_1\le\|u-v\|_2\) on probability arclength gives the factor \(a/2\) times the corrected quadratic norm.
Taking infima and dividing by \(a\) proves (5) with the unrestricted limit.
For the single grid use \(D\le D_0\le G_0+O(QR^{-1/2})\) and (2) when \(\mathcal R_n\le H\).
The displayed error tends to zero for bounded \(H\) as \(R\) grows.
This supplies no uniform bound on the smaller distance from a signed norm or finite valuations alone.
It neither establishes a bounded correction on shrinking inputs nor resolves [G0001](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth) or its [common contract](../../tasks/Yin_T_G0002_v1.md#contract).

### Source sufficiency and limits of reliance

I found the source identifications adequate at the uses above.
I checked the statement of [CDPR16, author version of 25 February 2016, Theorem 2.6 (1), p. 6](https://web.eecs.umich.edu/~cpeikert/pubs/logunit.pdf#page=6) and accept its unconditional lower bound for nonquadratic characters of conductor \(2n>1\).
This supplies the single logarithm in (6).
The weaker elementary alternative in v43 alone would introduce a larger logarithmic factor in that row estimate.
I checked the dyadic field statements against Milne, *Algebraic Number Theory*, v3.08, [Proposition 3.53](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=68) and [Proposition 6.2](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=98).
For [MP10, Theorem 1.1(ii), printed p. 184](../../literature/pdf/MP10.pdf#page=2) I checked the integral companion matrix specialization at prime two and exponent \(t+1\), reversing the characteristic coefficients with multiplicities.
The coefficient proof above also establishes this use directly.
I used the recorded Con26d monic criterion, Den09 total measure convention and Hay59 centered formula (1.2) at their indicated scopes.
The gcd kernel is computed directly, with LR17b supplying the harmonic matching comparison only.
I did not re-audit the original external proofs.

After the direct checks I compared [R1565](Yin_R_G1565_v1.md#finding) for the arithmetic and parity observation, [R1566](Yin_R_G1566_v1.md#finding) for the grid estimates, [R1569](Yin_R_G1569_v1.md#finding) for the odd signs and [R562 v1941](Yin_R_G0562_v1941.md#finding) for the elementary Gram argument.
R1565 identifies an earlier byte image.
I checked the actual v42 text through line 210, SHA-256 `8B205341869238CFDE7C99199D4DFF6BCD15ACBD6C54810D18F9248FB7E334F7` for that prefix including the final newline.
Its nonvanishing qualification is consistent with the sufficient hypothesis used here.
The v43 proof through line 331 reproduces R1566's digest on omission of the definition label line, and the v46 prefix through line 176 matches R1569's digest directly.
I checked the current v32 boundary calculation separately and compared [R1551](Yin_R_G1551_v1.md#finding) at that interface.
No earlier verdict supplies the new arbitrary-row estimate, graph transport or varying-input conclusion.
The older determinant lower bound, v43's full prefix operator estimate and v46's strict excess and rotation results are unnecessary for v47.
This finding covers only the fixed candidate and the indicated uses of its inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v47 statement](../../claims/Yin_C_G0917_v47.md#statement) | All assumptions, grid selection, distances, (1)–(5), all three pairs, absolute constants, varying inputs and single-grid bound. |
| [Finding](#finding) | [v47 parity](../../claims/Yin_C_G0917_v47.md#parity) | Both directions of exact admissibility, valuation deficit and equality of costs. |
| [Finding](#finding) | [v47 rows](../../claims/Yin_C_G0917_v47.md#rows) | Full (6), arbitrary output rows, signs, ratio uniqueness and finite circle inverses. |
| [Finding](#finding) | [v47 support](../../claims/Yin_C_G0917_v47.md#support) | (7)–(8), all cutoffs, uncorrected inverse coordinates, absorption, empty support and both coefficient bounds. |
| [Finding](#finding) | [v47 truncation](../../claims/Yin_C_G0917_v47.md#finite) | All three column spaces, grid residues, rounding, low frequencies and uniform (9) before and after transport. |
| [Finding](#finding) | [v47 components](../../claims/Yin_C_G0917_v47.md#components) | (10), all coincidences and signs, trees, cycles, isolated and disconnected components, both placements and parity-preserving rounding. |
| [Finding](#finding) | [v47 conclusion](../../claims/Yin_C_G0917_v47.md#conclusion) | Infima in both orders, fixed and varying grids, determinant nonvanishing, exact constants, single-grid substitution and limits. |
| [Finding](#finding) | [v42 definitions](../../claims/Yin_C_G0917_v42.md#statement) | Integral input, products, reciprocal identities, specified coset, local and sampled norms in (1)–(2). |
| [Finding](#finding) | [v42 field](../../claims/Yin_C_G0917_v42.md#field) | Dyadic place, embeddings, cyclic action, real units and signs used in v47 and v43. |
| [Finding](#finding) | [v42 powers](../../claims/Yin_C_G0917_v42.md#powers) | All of (4), square-class module, reduction kernel and signed induction. |
| [Finding](#finding) | [v42 congruence](../../claims/Yin_C_G0917_v42.md#congruence) | Integral full-power iteration, extra digit and denominator loss at the chosen grid. |
| [Finding](#finding) | [v42 comparison](../../claims/Yin_C_G0917_v42.md#comparison) | Exact forward realization and the converse for every even list, including negative exponents. |
| [Finding](#finding) | [v43 setup](../../claims/Yin_C_G0917_v43.md#statement) | Arithmetic hypotheses, full powered products, reflected bases and grid conditions. |
| [Finding](#finding) | [v43 operator](../../claims/Yin_C_G0917_v43.md#operator) | Normalizations, odd logarithm expansions, signed permutations and finite inverses. |
| [Finding](#finding) | [v43 inverse](../../claims/Yin_C_G0917_v43.md#inverse) | Character hypotheses, external lower bound, invertibility and uniform row error (4). |
| [Finding](#finding) | [v43 sampling](../../claims/Yin_C_G0917_v43.md#sampling) | Simultaneous selection above any cutoff and (6) with variable truncation. |
| [Finding](#finding) | [v43 joined proof](../../claims/Yin_C_G0917_v43.md#joined) | Signed products, surviving maximal base, means and log maximum inequality only. |
| [Finding](#finding) | [v46 distances](../../claims/Yin_C_G0917_v46.md#statement) | Odd integer and rational spaces, finite lists, parity and (1)–(2). |
| [Finding](#finding) | [v46 signs](../../claims/Yin_C_G0917_v46.md#signs) | Odd Gram identity, projection, shared sign moments and realization with no increase of norm. |
| [Finding](#finding) | [C904 v227](../../claims/Yin_C_G0904_v227.md#integer) | Elementary restricted Gram row sum on odd indices only. |
| [Finding](#finding) | [v32 coordinates](../../claims/Yin_C_G0917_v32.md#coordinates) | Reflected factors, real boundary coefficients and quadratic convergence only. |
| [Finding](#finding) | [v25 congruence](../../claims/Yin_C_G0917_v25.md#mixed) | (16) for two and full powers at exponent \(a\). |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Coefficient contraction in (3) at two. |
| [Finding](#finding) | [C345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | MP10 statement and specialization to the full companion matrix only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure with probability arclength and multiplicities. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic criterion at two for the translated polynomial. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula, boundary zeros and removal of an initial monomial. |
| [Finding](#finding) | [LR17b](../literature/LR17b/Yin_U001.md#lr17b-u001) | Harmonic matching for the gcd kernel only. |
