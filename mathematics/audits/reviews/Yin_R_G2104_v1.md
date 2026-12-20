---
author: Yin
---

# Independent review of the optimal confluent determinant certificates in C147 v280

## Finding

At 2026-12-20T22:52 UTC I found both theorems of [C147 v280](../../claims/Yin_C_G0147_v280.md#statement) mathematically supported in full at the stated scope.
I found no proof gap or unresolved source obligation affecting this argument.
The sharp constants concern the supremum in (2) after the specified arithmetic information has been discarded.
They give no assertion of attainment by algebraic units or resolution of the unrestricted gap in positive total logarithmic Mahler measure.

I reviewed for Sheng Yin as a separate Codex agent in a fresh isolated context, outside development and repair.
I inspected the entire 312-line working file before any decision append, with SHA-256 `15E5BE58EB929E41E761523D4B68A9E5F4F597F969BC802ED325C49A63F322D3`.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed my initial mathematical findings from the candidate and the necessary proof bodies before reading earlier assessments and findings.
I then compared the relevant source evidence, decisions, review relationships and bindings.
I checked the upper bound and the separation argument used from v279 directly, without consulting any concurrent assessment of that version.
The v279 mathematical text through line 293, including its final line ending, had SHA-256 `85A2429DE76D10E980F2CAF6EB565C4D675107526C3C17C2B607DB79FC6BDE16`.
This is a key-step review and makes no adoption or completion decision.

### Finite inequality

The full degree assumption makes every list simple and complete, so its monic polynomial has total logarithmic measure \(n\mu\).
If \(\mu=0\), all the powered polynomials have coefficients bounded by the degree-\(d\) binomial coefficients, which would place the distinct powers of the nontorsion unit among finitely many roots.
Thus \(\mu>0\), and distinct measures separate the irreducible polynomials even for exponents sharing prime factors.
In C231 the integral power-coordinate matrix has determinant equal to the ratio of the two Vandermonde determinants.
Its nonzero square multiplies the original absolute polynomial discriminant at each exponent.

C230 (2) applies to general distinct nodes with arbitrary positive multiplicities summing to \(N\).
The within-node Vandermonde factors cancel in the lowest Taylor coefficient with the divided derivatives used here.
Squaring the absolute value gives exponent \(m_n^2\) on each discriminant and \(2m_nm_k\) on each absolute resultant.
Symmetry in the roots of the monic integral polynomials gives integrality, and separation gives nonvanishing.
For a pair \(n,np^j\), put \(i=v_p(n)\) and start v252 at \(\alpha^{n/p^i}\).
This is a nontorsion unit whose whole \(p\)-power tower has degree \(d\), and the two levels in (7) are \(i,i+j\).
In that proof residue Frobenius preserves the multiset of depths above corresponding residues even at ramified primes, and raising to \(p\) increases depth.
For a residue of multiplicity \(b\), the iterated bound satisfies \(bH_i(b)=\min_{0\le h\le i}(p^h+b(i-h))\ge i+1\).
The matched root products therefore give valuation at least \(d(i+1)\), including at two and at \(i=0\).
Each increasing pair has at most one such prime and power, so separate resultant factors give the lower bound \(q(\log d-\delta)+2E_e(m)\) after taking the logarithm of the squared determinant and dividing by \(d\), for either \(e\).

For a block of size \(k\), extracting the powers of the node leaves the row Vandermonde divided by \(\prod_{j<k}j!\).
The first and last \(k\) rows give the extreme exponents \(0,k(N-k)\).
Summing squared minors and projecting off earlier blocks gives the asserted Gram bound with \(A_{N,k}>0\).
After division by \(d\), the measure term is \(2\mu\sum_n nm_n(N-m_n)/d=2\mu V\).
Since \(m_n\le s\), the bound \(V\ge(1-1/d)sH>0\) holds even on one index.
Taking the positive part is legitimate, and increasing the actual deficit to \(\log d\) can only decrease the certificate since the absolute discriminant is at least one.
No lower restriction on the actual deficit enters this finite comparison.

### Reduction and integer optimization

Every used block has \(k\le N/2\).
The separated row intervals lie in the grid and give \(h^k\) minors with squared value at least \(h^{k(k-1)}\) at one, as the factors \(j-i\) cancel the factorials.
Thus \(A_{N,k}\ge (N/(4k))^{k^2}\).
The column estimate exceeds \(k^2\log(N/k)\) on the logarithmic scale by at most \(k\log k+2\sum_{j=1}^{k-1}j(1+\log(k/j))=O(k^2)\).
This verifies (3) and (5) with absolute errors, including \(k=1\).
On \(t\) occupied indices the two terms in the entropy identity are each at most \(\tfrac12\log t\) by Cauchy–Schwarz and concavity.
Consequently \(t=O(Z)\) costs \(o(M)\) per unit of \(q\) in the construction, while the upper estimate needs no support bound.
For \(0<\lambda<\mathrm e^{-1}\), testing \(B_{d,\delta,e}(m)>\lambda\) removes the positive part at a strictly positive threshold and yields precisely \(M\Phi>\delta\).

Fix finite \(B\) and \(R>0\) in (6).
Since \(\beta^2 Z=L\) and \(\log Z\sim L/g\), the count \(\beta^2\pi(zZ)/g\) tends to \(z\) for each fixed \(z>0\).
Monotonicity and continuity of the limit give uniform convergence on \([0,R]\), including zero.
The lower bound for \(p_k/Z\) follows by evaluating the count at that atom.
Writing a weight as a sum of level indicators counts its square with coefficients \(2i-1\).
Summing the prime rank bound on the shortest initial segments gives a lower bound \(\tfrac12\sum_i l_i^2-o(1)X\) for the scaled first moment.
Multiplication by \(\beta^2/M\) gives the linear term at most \(2uX+o(1)uX\) and the subtracted cost at least \(g^2X\sum_i l_i^2-o(1)X^2\).
As \(X\) is bounded and \(Y\ge X\), the divided error stays uniformly small even when the denominator tends to zero, using \(2u\sqrt{gX}\le u^2+gX\).
The quotient in (6) vanishes without prime weights and is nonpositive when only the base weight vanishes.

For \(X>0\) the maximum over \(u\) is attained at \(X/K\) in the test inequality, and the next quadratic has maximum \(1/(4Kg^2P_2)\).
This gives exactly (7).
Sorting decreases \(A_1\) strictly at any inversion without changing \(P_2\).
On a minimizing face with \(j\) positive entries the common derivative is \(3P_2A_1\) by taking its weighted average.
Summing the resulting affine weights and their odd-index moments yields \(9A_1^2-12jA_1+4j^2-1=0\).
The smaller root makes the last weight zero, leaving \(A_1=(2j+1)/3\) and \(P_2=2(2j+1)/(3j(j+1))\), also for \(j=1\).
Their product is \(\tfrac29(4+1/(j(j+1)))\), strictly decreasing up to \(j=B\).
The ordered optimizer (8) thus gives \(27K_B^3=2/(P_2A_1)=D_B\).

The equality choices of \(u,X\) are positive and finite for each fixed finite \(B\).
Taking \(R>l_1\), nested initial prime segments realize the lengths asymptotically with integer weights, and rounding the base changes \(u\) by at most \(\beta/2\).
Endpoint atoms have mass at most \(\beta^2\), and \(\log p/L\) is bounded there and tends to \(1/g\) uniformly away from zero in the scaled variable.
The mass near zero tends to zero with the interval length, giving the required logarithmic and first moment limits.
The extra base cost is \(2\lambda m_1(m_1+\sum_p m_p+\sum_p pm_p)=O(L/\beta^2)\) against \(Mq\gg L/\beta^3\).
Thus the examples work already for \(e=0\), with \(m_1>0\) and primes alone elsewhere.
Taking fixed finite caps successively large gives the unrestricted lower limit.

### The v279 upper bound at the required parameters

Write \(t=\lambda'=(1-1/d)\lambda\) and use primes on \(L,\beta,M,Z\) for the parameters computed at \(t\).
Since \(t\in[\lambda/2,\lambda)\), we have \(M'/M=(1-1/d)^{-1/3}(1-\log(1-1/d)/L)\to1\) jointly.
The cost \(2tsH\le2\lambda V\) is exactly the ordered sum at \(r=0\) before normalizing \(a_n=m_n/\sqrt q\).
With the diagonal logarithms omitted and \(E_1\) retained, the normalized score of v279 times \(M'/M\), plus \(O(1/M)\), majorizes \(\Phi\) for both \(e\).
Here \(t\) is a free real parameter tending to zero, independent of the unit in Theorem 2.
The prime optimum of v277 at zero has \(K(0)^3=1/12=K_\infty^3\).
Its score allows all nonnegative finite prime weights relative to a base of one.
In its limiting equation at zero dispersion the slope is \(-g\), the support endpoint has cube \(4/9\), and the area gives \(K(0)\).
This checks the normalization of the real upper bound.

For the separation argument take a fixed positive threshold below both \(K_1\) and half the minimum of the continuous positive \(K(r)\).
Lower scores need no further estimate.
Writing \(C=\sum a_n\ge1\), the incoming sum at \(n\) is \(O((\log n)^2)\) for \(n\ge2\) by summing the prime divisors with their powers.
Beyond \((\beta')^{-6}=t^{-2}\) the row cost at least \(tnCa_n\) absorbs the positive contribution uniformly.
Below that cutoff the primes \(p\le(\beta')^{-1/2}=t^{-1/6}\) contribute \(O((\beta')^{-1/2}(L')^2)=o(M')\) by Cauchy–Schwarz for each \(p^k\).
The remaining valuations at the larger endpoint are at most twelve, so the positive sum is \(O(L'C)\) apart from that error.
The threshold forces \(C\gg1/\beta'\), allowing deletion above \(Y_*=RZ'\) using only those large rows for fixed sufficiently large \(R\) independent of \(J\).
These estimates do not require a diagonal gain.

For smaller endpoints exceeding \(J\), the weighted Cauchy–Schwarz bound in v279 (5) uses \(\sum_{p^k\le x}\log p\ll x\) and \(\sum a_n^2=1\).
It gives \(O(\sqrt{Y_*\log Y_*}\,\eta_J)=O(M'\eta_J)\) with constant independent of \(J\).
For the first \(J\) endpoints the proper powers cost \(O_J(Y_*^{1/4}(\log Y_*)^{3/2})=o_J(M')\).
Now \(p>t^{-1/6}>J\) eventually, so the remaining sets are disjoint by unique factorization and \(v_p(l)=0\).
Dropping costs except those between larger endpoints within a group preserves an upper bound, including both orders and the diagonal within each retained cost.

For \(a_l>0\), put \(b_p=a_{lp}/a_l\) when \(p>t^{-1/6}\) and \(lp\le Y_*\), and put \(b_p=0\) otherwise.
The contribution divided by \(M'\) is exactly
\[
 q_l\,l^{-1/3}(1-\log l/L')\,\mathcal S_{lt,0}(b),
\]
where \(q_l\) is the group's squared mass.
Indeed \(B_0(lp,lp')=l(p+p')\) and \(q_l=a_l^2(1+\sum_p b_p^2)\).
For fixed \(J\), every \(lt\) lies in the range of v277 eventually and its supremum bound is uniform over these finitely many \(l\) and all ratios, however small \(a_l\) is.
A zero base contributes at most zero.
For \(l\ge2\), \(27(2^{-1/3}K_\infty)^3=9/8<2=D_1\).
At \(l=1\) homogeneity permits use of the original integers in (6) before multiplication by \(q_1\), preserving the cap, and an empty group contributes zero.
The group masses sum to at most one.
Taking the upper limit for fixed \(J\) and then letting \(J\) grow proves the required finite-cap upper bound and also yields the unrestricted one using v277 throughout.

### Limit and source scope

For \(\lambda=a(\log\delta/\delta)^3\), \(L=3\log\delta-3\log\log\delta-\log a\), so \(M K_B/\delta\to(D_B/a)^{1/3}\).
Strict comparisons on either side give (2) without assuming a maximizer or coupling \(d\) to \(\delta\).
The finite-cap limits and nesting between an arbitrarily large fixed cap and infinity give uniformity over all varying caps, also for the prime-supported lower examples.
The two values of \(e\) share these bounds.
Substitution of \(\log d\) for the deficit therefore gives the asserted degree scale.

I found the source identifications adequate at the uses below.
I checked Kedlaya's Theorem 4 on the retained page with modulus and residue one and error exponent two, accepting the statement for \(\pi\) and \(\psi\) without auditing its proof.
The recorded local algebra inputs to v252 are used at their stated scope without a new foundational proof audit.
The mathematical bodies of v252, v268 and v277 through their last line endings match the pre-assessment hashes in R2072, R2092 and R2101, respectively.
The findings on C230 and C231 in R0515 are self-reviews, and I checked the relevant identities directly.

In C232 v1, (13)–(14) give the earlier expression for \(e=0\) with \(\log D=\delta\).
The objection in R0515 concerns the word “sharp” for a separate energy inequality.
Neither that optimality nor a ceiling from C232 enters this proof.
Smyth and Voutier report the asymptotic degree-scale coefficients \(2-\varepsilon\) and \(9/4-\varepsilon\) for Cantor–Straus and Louboutin respectively in the bound for multiplicative measure minus one.
Taking \(\log(1+x)\sim x\) preserves the leading coefficients.
These reports supply historical context only and establish no optimality claim for these certificates.
I did not audit the original Cantor–Straus and Louboutin proofs or assess historical priority.
The degree-drop issue in Smyth's resultant discussion is excluded by the hypotheses here.
I have made no whole-proof finding on v279 and no full-chain review of either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v280 provenance](../../claims/Yin_C_G0147_v280.md#origin) | The stated historical comparisons, antecedent expression and scope of reliance. |
| [Finding](#finding) | [v280 statement](../../claims/Yin_C_G0147_v280.md#statement) | All definitions, domains, quantifiers and conclusions of Theorems 1 and 2, including (1)–(2). |
| [Finding](#finding) | [v280 determinant](../../claims/Yin_C_G0147_v280.md#proof) | Separation, discriminants, resultants, exact block estimate, positivity and uniform (3). |
| [Finding](#finding) | [v280 parameter](../../claims/Yin_C_G0147_v280.md#parameter) | Strict test, (4)–(5), entropy bound and the change to the smaller penalty. |
| [Finding](#finding) | [v280 layers](../../claims/Yin_C_G0147_v280.md#layers) | Uniform integer bound (6), nested prime sets, rounding and the omitted cost. |
| [Finding](#finding) | [v280 optimization](../../claims/Yin_C_G0147_v280.md#optimization) | The two scalar maxima, simplex faces, (7)–(8), equality choices and unrestricted lower limit. |
| [Finding](#finding) | [v280 composites](../../claims/Yin_C_G0147_v280.md#composites) | Both upper bounds, including the fixed threshold, disjoint groups, integer cap and order of limits. |
| [Finding](#finding) | [v280 limit](../../claims/Yin_C_G0147_v280.md#limit) | Strict inversion of the score, uniformity in both indices and the arithmetic limitations. |
| [Finding](#finding) | [C230 statement](../../claims/Yin_C_G0230_v1.md#statement) | Arbitrary distinct nodes and the scope of the finite determinant. |
| [Finding](#finding) | [C230 determinant](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | Taylor coefficient proof of (2) for arbitrary multiplicities. |
| [Finding](#finding) | [C230 block](../../claims/Yin_C_G0230_v1.md#exact-confluent-block-cost) | Minors, Gram determinant and projection in (9), without using the Hahn product as an asymptotic input. |
| [Finding](#finding) | [C231 statement](../../claims/Yin_C_G0231_v1.md#statement) | Part A on full powered lists when every power preserves degree. |
| [Finding](#finding) | [C231 index](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Embedding fibers and the integral determinant in (1)–(3) for the two monogenic orders. |
| [Finding](#finding) | [v252 hypotheses](../../claims/Yin_C_G0147_v252.md#statement) | Nontorsion unit, full prime tower, valuation normalization, depths and positive total measure. |
| [Finding](#finding) | [v252 resultant](../../claims/Yin_C_G0147_v252.md#proof) | Depth iteration and (6)–(7) for the two levels starting from the prime-to-\(p\) part of the exponent. |
| [Finding](#finding) | [v279 score](../../claims/Yin_C_G0147_v279.md#statement) | Theorem 1 upper bound at zero dispersion with diagonal logarithms removed, also with the valuation bonus. |
| [Finding](#finding) | [v279 cutoff](../../claims/Yin_C_G0147_v279.md#proof) | Threshold, large rows and small prime powers at the rescaled free parameter. |
| [Finding](#finding) | [v279 groups](../../claims/Yin_C_G0147_v279.md#parents) | Equation (5), proper powers, mass and cost separation leading to (6), before estimating the first group. |
| [Finding](#finding) | [v277 constant](../../claims/Yin_C_G0147_v277.md#statement) | Definition and continuity of the positive coefficient, particularly its value at zero. |
| [Finding](#finding) | [v277 score](../../claims/Yin_C_G0147_v277.md#score) | Theorem 2, (2)–(3) over every finite nonnegative prime vector at the group parameter. |
| [Finding](#finding) | [v277 intervals](../../claims/Yin_C_G0147_v277.md#proof) | Prime counts, bounded scaled logarithms on atoms, moment convergence and support reduction. |
| [Finding](#finding) | [v277 variation](../../claims/Yin_C_G0147_v277.md#variation) | Normalization and limit equation (7)–(9) at zero dispersion. |
| [Finding](#finding) | [v277 solution](../../claims/Yin_C_G0147_v277.md#profile) | Linear profile, support endpoint and area at zero dispersion. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Modulus-one count and von Mangoldt sum at statement depth, with no numerical threshold. |
| [Finding](#finding) | [Ked07 page](../../literature/pdf/Ked07.pdf#page=3) | Spring 2007 lecture, definitions and Theorem 4 checked directly. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, total logarithmic root formula with circle roots allowed. |
| [Finding](#finding) | [Mat96](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | Russian original pp. 416–417, divided derivatives and Lemma 4 via the source record, without source asymptotics. |
| [Finding](#finding) | [Smy08 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Preprint v2, Section 9, polynomial discriminant convention only. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Preprint v1, Section 2 convention for the full monic root product in absolute value. |
| [Finding](#finding) | [Bui15](../literature/Bui15/Yin_U001.md#bui15-u001) | Recorded unramified coefficient ring and prime-to-\(p\) representatives on p. 246, including odd order at two. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | Recorded Stacks Tags 09EC and 09ED for lifting residue Frobenius even at ramified primes. |
| [Finding](#finding) | [R2072](Yin_R_G2072_v1.md#finding) | Independent evidence for the depth proof through v252 (7) and its local inputs. |
| [Finding](#finding) | [R2101](Yin_R_G2101_v1.md#finding) | Independent evidence for the v277 prime interval limits and the unrestricted prime optimization used at zero dispersion. |
| [Finding](#finding) | [R0515 determinant](Yin_R_G0515_v1.md#current-finite-confluent-finding) | Self-review of the C230 Taylor and Gram formulas. |
| [Finding](#finding) | [R0515 index](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the C231 list and index identities. |
| [Finding](#finding) | [C232 v1](../../claims/Yin_C_G0232_v1.md#multilevel-exact-block-ceiling) | Part II (12)–(14) as the prior expression only. |
| [Finding](#finding) | [R0515 precision](Yin_R_G0515_v1.md#initial-ceiling-sharpness-finding) | Self-review concerning unsupported optimality of the earlier energy bound, for context only. |
| [Finding](#finding) | [v268 history](../../claims/Yin_C_G0147_v268.md#origin) | Historical attribution of the determinant method and the coefficient \(9/4\). |
| [Finding](#finding) | [R2092](Yin_R_G2092_v1.md#finding) | Independent historical identification in v268, limited to the reported precedents. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-u001) | Preprint v2, Section 4.2, historical lower bounds only. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Measure one for a nonzero irreducible monic polynomial and the total logarithm. |
| [Finding](#finding) | [Smy08 guard](../literature/Smy08/Yin_U001.md#smy08-resultant-multiplicity) | Why the unguarded minimal-polynomial resultant is unnecessary here. |
| [Finding](#finding) | [Smyth p. 322](../../literature/pdf/Smy08.pdf#page=1) | Product convention and Kronecker attribution at irreducible scope. |
| [Finding](#finding) | [Smyth p. 326](../../literature/pdf/Smy08.pdf#page=5) | Section 4.2 after (11), both asymptotic coefficients and their degree scale. |
| [Finding](#finding) | [Voutier p. 2](../../literature/pdf/Vou96--arxiv-v1.pdf#page=2) | Author version, determinant method and both historical coefficients. |
| [Finding](#finding) | [Voutier p. 16](../../literature/pdf/Vou96--arxiv-v1.pdf#page=16) | References [5] and [10] identify the works and the Cantor–Straus correction. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Local CS82 and Lou83 entries compared with the Voutier references for attribution only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Full target and distinction between key-step and completion review. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the resumed individual Task only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted nonzero integer polynomials and total measure, used to delimit the result. |
