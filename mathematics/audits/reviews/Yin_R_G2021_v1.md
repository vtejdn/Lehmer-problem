---
author: Yin
---

# Independent review of dyadic lifts on an exact support at two powers

<a id="finding"></a>
## Whole-proof finding for C933 v75

At 2026-12-16T01:42 UTC I found the full [C933 v75 argument](../../claims/Yin_C_G0933_v75.md#statement) mathematically supported for Theorems 1 and 2, the finite estimates, the intervening claims and the conditional test through (28).
There is one qualification to the informal interpretation at line 805.
The smaller component explains the onset of the loss in (6).
Both components can contribute at leading order beyond the second threshold.
No proof step requires the stronger reading.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, proposer discussion or defense.
I received the fixed path and digest, Task and allocation context, questions to test and locations of three local source editions.
Before inspecting the claim I verified working-file SHA-256 `95222EFA53D2C92ED4764E5FD6A4CB887038F78B3430D6BF9728688F845F004A`, covering 48,743 bytes on lines 1–831 before any assessment append.
I read the applicable rules and Task materials, then the candidate, its necessary mathematical inputs and the relevant source passages.
I treated mentions of prior checks in those materials as locators.
I formed my first findings before opening prior project findings, then compared the applicable decisions, review relationships, bindings and source qualifications.
There was no local `mathematics/erratum.md` or relevant pending objection.
This is a mathematical review without proof-assistant verification, adoption or a Task completion finding.

### The two orders and the kernel

The fourth power has full degree, so both intermediate field inclusions are equalities.
The powered lists retain all \(d\) conjugates, and their maximum moduli are distinct powers of a number greater than one.
This gives distinct minimal polynomials, total logarithmic measures \(i\mu\) and squarefree products of degree \(2d\).
Monic division after rational divisibility identifies the two simultaneous images with \(R,S\).
The unit constant terms give integral inverses.
Squaring takes the roots of \(F\) bijectively to those of \(G\), excluding opposite roots of \(F\).
In particular \(c_i\ne0\), since \(c_i=0\) would force \(F_e(\beta_i^2)=0\) and thus \(F(-\beta_i)=0\).

The absolute Vandermonde of the joint list divided by those of the two individual lists is the absolute cross-resultant.
This gives both separate indices in (8) and the two factorizations of \([O_1\oplus O_2:S]\).
On the same ordered embeddings the basis change from \(x\) to \(x^2\) gives \(I^2=|\operatorname{disc}G|/|\operatorname{disc}F|\).
The row bound for \(G\) costs \(d\log(2d)+(2d-1)2m\) in the logarithm of its absolute Vandermonde.
The absolute Vandermonde for \(F\) is at least \(e^\lambda\), proving (9).

Grouping powers gives \(R=S+xS\), so multiplication by \(x\) maps \(S\) onto \(R/S\) after projection, with kernel \(\mathfrak f\).
The identity \(xc=-F_e(t)\) gives \(cR\subseteq S\), hence \(cR\subseteq\mathfrak f\).
Conversely the odd part of \(XV(X^2)-U(X^2)\) after division by \(F\) gives \(w=c(J(t)-xK_0(t))\).
Thus the conductor is \(cR\), and \([R:cR]=I^2\) gives \(b_1+b_2=2\log I\) by the two multiplication determinants.
Injectivity of multiplication by \(c\) gives the unique parameter in \((-xc\xi,c\xi)\), with both blocks of degree less than \(d\) by monic division in (3).
The prescribed sections give precisely the coefficients \(-a_j\) on \(D\) and signs exactly on \(C\) outside it, with no count of representations.

For \(q=2^k\), write the error of representatives of a residue kernel pair as \(q(u+xv)\) with \(u,v\in S\).
Subtracting \(q(u,v)\) gives an integral kernel pair.
If both integral components are divisible by \(q\) in \(S\), division preserves the kernel relation by torsion-freeness of \(R\).
This identifies \(\Gamma_k\) with \(R/qR\) via the parameter, giving \(2^{2dk}\) pairs, including one at \(k=0\).
It proves the equal-depth comparison even at primes dividing \(I\).
It does not assert that every local sign solution comes from an exact sign solution.

### Unequal precision and the counts in a label

The remainder at \(P_2\) is exactly the block \(A_2\).
A multiple of \(P_2\) has zero remainder even after reduction by \(F\).
Since \(q_1\mid q_2\), the two coefficient congruences cut out precisely \(J=q_2R+q_1P_2(x)R\), of index \(e^T\).
For the difference of two parameters with equal second evaluation, \(A_2(\beta_2)=0\) forces the entire remainder to vanish by its degree.
Projecting to \(O_2\) first gives log indices \(t_2,t_1+\lambda\) in the image and the remaining fiber.
Projecting to \(O_1\) first gives the ideal \(q_1(2^{l-k}O_1+P_2(\beta_1)O_1)\) of log index \(t_1+\delta\).
The remaining log index is \(t_2+\lambda-\delta\) by the total log index \(T+\lambda\) in the direct sum.
Here \(0\le\delta\le\lambda\) since the sum ideal contains \(P_2(\beta_1)O_1\).
The remaining intersection is an ideal because each coordinate projection of \(R\) is onto its order.
Multiplication by \(c_i\) adds \(b_i\) to the corresponding cost in either order.
This checks both alternatives in (13), including \(k=0\) and \(k=l\).

For a nonzero difference in an ideal, the principal ideal it generates has index its absolute norm and lies in the given ideal.
The geometric mean of the scaled absolute values at all \(d\) embeddings bounds their root mean square from below, with both complex embeddings counted.
In real dimension \(d\) the ratio of the enlarged ball volume to that of a ball of half the separation gives exactly the bound \(f_a\).
This argument also works for translates and nonmaximal orders.
In the full-word count a fixed first evaluation forces differences at the other into the ideal of index \(e^\lambda\).
For the good odd residual the common mean cancels, leaving radius eight around \(-z_o\), and the even residual is then determined.
These give \(\mathcal L,\mathcal B\) with the factors 8 and 16.

For arbitrary signs Cauchy–Schwarz gives radius \(\sqrt N\) and the upper bounds \(e^{J_i}\) for the two counts.
The image of \(cR\) in coordinate \(i\) is \(c_iO_i\subseteq B_i\), and \(cJ\) projects into \(q_iB_i\).
The reduction map used for (20) has domain and target of order \(e^T\), and image of index \(e^\kappa\).
Its kernel therefore has order \(e^\kappa\), or \(e^{T-t_i+\kappa_i}\) for the single-coordinate map.
The bounds for \(\kappa,\kappa_i\) follow from \([B_1\oplus B_2:\mathfrak f]=e^{\lambda'}I\) and \([O_i:c_iO_i]=e^{b_i}\), respectively.
The four counts in (14) follow, including for local pairs at equal depth by lifting and using only the attainable odd residue.
Thus counting only projected residues without allowing for the kernels could lose labels.

### Translation and conditioning on a return

The estimate in v68 (1) applies to monic products, with cost per eligible position, at measures \(m\) and \(2m\) in the finite range.
I checked the underlying v66 determinant and Gaussian inputs.
The two integral kernel bases have equal Gram determinant, and orthogonalizing the last shift gives the squared monic minimum.
Shifting a multiplier shows the minima are nonincreasing.
Reflection bounds them below by the squared multiplicative measure, and the Taylor row bounds give logarithmic cumulative excess at fixed polynomial.
Thus the leverage tends to \(1-e^{-2m(Q)}<1/2\) for \(Q=F,G\).
The omission mixture has mass one by completing the square.
Keeping the central Gaussian on the tails in v68 bounds the residual weight by \(r((j+4)/6)^2\) on the \(j\)-th interval.
The Gaussian decay absorbs this polynomial and gives the prefactor in v68 (10).
The nonnegative mixtures permit Tonelli, and averaging the absolute bit amplitude uses \(r=\rho/2\) at retention \(\rho\).
For disjoint repetitions, requiring each copy's maximizing value forces a single total value.
Independence gives the product lower bound on that mass before the comparison with the integral.
Taking the repetition limit at each fixed input removes the initial cost before any change of polynomial, retention or mask.

The translation increment is the entropy of the half-mixture minus the common entropy of its two inputs.
The convex function in v68 (12) dominates half the squared normalized difference, including the endpoints, giving \(\operatorname{TV}^2\le2\Delta\).
A common convolution averages these differences with the mixture weights and cannot increase the increment.
The product of the two C281 support bounds follows from the real and complex cell separation by the nonzero integer norm.
It gives \(f(\rho)\le2d\log(4n)+(n-1)m\) without independence of the evaluations.
The derivative of the finite mask average is the sum of expected increments with one position omitted at a time.
Nesting the masks makes the derivative nonincreasing, so the secant on \([\rho/2,\rho]\) bounds it from above, with v68 (1) supplying the lower bound at the left endpoint.
All \(n\) shifted slots fit at both ends of the permitted middle interval, and \(x\) is invertible.
Conditioning on omission of the other \(g-1\) positions costs at most \((1-\rho)^{1-g}\) for the nonnegative increment.
Enlargement to \(A\), the factor two for variation and the triangle inequality with total length \(L\) give (18) from (11).
For \(L=0\) the translation is zero, including the empty prescription.

Each of the four squared norms about the mean has expectation \(1/4\).
Markov and a union bound give a bad-word probability at most \(4/64\), so the good sublaws after translation overlap in mass at least \(1-1/4-2/16\).
Squaring the common minimum masses and summing over at most \(e^{\mathcal L}\) values gives (19) by independence and Cauchy–Schwarz.

Before conditioning, each difference digit is zero with probability \(1/2\) and each sign has probability \(1/4\), independently between positions.
Given the support, the two sign sums are independent and their largest atoms equal the binary maxima by injective doubling in \(S\).
Intersecting with goodness only removes mass.
For \(p\) independent masks of density \(1-2^{-1/p}\) their union has law \(\pi\).
The maximum on the union is bounded by every constituent maximum by convolution.
Multiplying and averaging uses independence of the masks, without requiring disjointness.
Applying v68 (1) to \(G\) in the two sections whose eligible sizes total \(N-g\) gives (21) for all integral \(p\ge1\).

At each support and label the mass before normalization on \(\mathcal G\) is at most \(\pi(C)e^{\mathcal B}M_eM_o\).
Division by (19) and then by the reference mass \(\pi(C)e^{-T}\) gives the density bound used in (22).
Summing over at most \(e^{H_{\rm cap}}\) labels leaves the factor \(e^{(p-1)T+H_{\rm cap}}\) multiplying \(e^{pD_p}\) after (21).
The density integrates to one, so subtracting one from its second moment gives the stated squared deviation.
Hölder on the attainable set gives \(1\le (Z^*_{k,l})^{p-1}\exp((p-1)T+H_{\rm cap}+pD_p)\).
Since \(Z^*_{k,l}=e^{-T}\mathbb E_\pi H^*_{k,l}\), this proves the lower bound in (15), and \(H_{\rm cap}\le T\) gives (16).
At \(p=1\) taking the maximum before summing gives the upper guessing bound.
For the unrestricted return the denominator only increases and the odd radius becomes \(\sqrt N\).
A probability distribution on at most \(e^{H_{\rm cap}}\) labels has maximum at least \(e^{-H_{\rm cap}}\), which proves the other side of (22a) after averaging under the actual conditional support law.
Neither conditional law is assumed to preserve \(\pi\).

### Uniform estimates and correlation

Voutier's bound gives \(1/\mu=O(\log^3(3d))\), hence \(d\to\infty\), \(d\mu\to\infty\) and \(\mathcal E=o(N\mu^B)\) for every fixed \(B>0\).
For \(\rho=mL_0\le1/2\) the two terms in parentheses in (11), multiplied by \(4/\rho\), are \(O(\log^4(3d)/d)\) and \(4C_0e^{-c_0L_0/2}/L_0\).
Since \(L_0\le\log d\), these admit a common exponential bound in \(L_0\).
The remaining factors cost at most \(e^{6aL_0}\) from omissions and \(e^{12aL_0}\) from \(L^2\), so a fixed sufficiently small \(a>0\) suffices for all allowed prescriptions.
The lower bound on \(\log d\) of order \(\mu^{-1/3}\) also includes the smaller range in the test.

The available endpoint powers give (23) with exponents \(N-1,N-2\), respectively.
From (8)–(10) the index logarithms used in (13)–(14) are \(O(d\log(4N))\).
At \(h\) each argument of \(f_8,f_{16}\) in (13) is eventually nonnegative since \(t_i\le N\mu/2\).
The sum \(\mathcal L+\mathcal B\) then costs at most
\[
 (2N-3)m+2d\log N-T-2\lambda-2\log I+2d\log(9\cdot17).
\]
Dropping \(-3m\) and bounding \(2m(N-g)\epsilon_p\) by \(2Nm\epsilon_p\) in \(T+D_p\) gives (17).
At arbitrary depths, the positive parts in \(\mathcal B\) contribute at most \((N\mu-t_1)_++(2N\mu-t_2)_++O(d\log(4N))\).
Since \(mg\le3a\), this gives \(D_2\le-W+O(\mathcal E)\) with \(b=c_0(1-2^{-1/2})/6\).
The minimum of the four cap bounds chooses independently between \(t_i\) and \(iN\mu\) up to \(O(d\log(4N))\).
Thus (15) at \(p=2\) gives (5) with no depth-dependent remainder.
The two \(p=1\) errors are no larger in order, giving the asserted guessing rate.
Subtraction gives (6) and the normalized lower bounds up to \(h_1\) and at \((h_1,h_2)\).

At \((h_1,h_2)\) rounding loses at most \(2d\log2\).
The probability of attaining half the expectation is at least the expectation divided by twice the deterministic cap \(e^{3N\mu}\), hence at least \(\exp(-O(\mathcal E))\).
Reduction to the two coordinatewise minima loses at most \(d\log2\) times \((h_1-k)_++(h_2-l)_+\) in the logarithm.
The same integral pairs witness the resulting lower bounds at every requested depth, without a union over depths.
This event is for each prescription separately.
The exceptional pairs with one zero component number at most \(2\exp(2N\mu+O(d\log(4N)))\), negligible at the optimal depths.

Multiplication by \(-x\) permutes \(\mathfrak f/q\mathfrak f\), and the joint reduction identifies it with \(\Gamma_k\) even if an individual projection has a kernel.
Independence of the two support sections under \(\pi\) gives (23a).
The single-section count from (20) applies also to the even section since the largest exponent of \(\beta_i\) there is \(N-2\).
Together with \(Z_k\le\bar p_s\) this gives both logarithmic means in (23b).
The residual fraction is \(\bar p_e\bar p_o/Z_k\).
For \(\Delta_k/\mathcal E\to\infty\) the covariance is positive and asymptotic to \(Z_k\), in particular at \(h_2\) where \(\Delta_k=N\mu+O(d)\).
Bounding each variance by its mean gives the stated correlation coefficient bound, without a uniform positive constant.

### Carry, affine ranks and coverage at small depths

Frobenius on the full lists gives the same reduced minimum \(p_0\) at all three powers, including repeated residue factors.
Thus \(\overline F(X)=p_0(X^2)\), so \(c\in2R\) and each \(b_i\ge d\log2\).
Separating even and odd powers gives two independent polynomial coordinates modulo \(p_0\).
Each section maps from reduction modulo \(p_0^2\) onto one such coordinate with kernel \(V\) of dimension \(d\).
This gives (24) without a separability assumption modulo two.

For representatives of a compatible parent the next digits must cancel the two coordinates of the same negative carry.
The residue restrictions are separate after fixing this carry, and the signs occupy disjoint positions, so the child set is exactly \(T_e\times T_o\).
Changing representatives translates the digit sets with the corresponding change of carry.
The total mass of the parents before normalizing is \(2^{2dk}Z_k\).
Each has \(2^{2d}\) unrestricted lifts, giving the ratio in (25).
The affine spans can overcount the attained digits, so their sizes give only the upper bound.
An empty next-digit set contributes zero, and vanishing of \(Z_k\) precludes every later match.
Telescoping through \(h_1\) gives (25a) with the displayed direction and a positive denominator eventually.

At most \(g\) blocks per section are punctured.
Each intact block consists of a full power basis multiplied by a unit.
Conditional on everything outside the two reserved bases, retention inside gives two independent uniform parities after any prescribed shifts.
Each support has just one parity pair.
Among the \(2^{4d}\) possible pairs, \(2^{2d}\) are compatible by (24), so the compatibility probability is \(2^{-2d}\) and normalization gives \(Z_1=2^{-4d}\).
Since this probability is constant on the outside data, conditioning on compatibility leaves their joint law unchanged.
Changing signs subtracts twice a subset sum.
Full coverage of \(S/2^{k-1}S\) in each section therefore attains all \(2^{2d(k-1)}\) lifts of a compatible pair.
Indeed \(Z_k/Z_1\) is the conditional mean of \(H_k(C)/2^{2d(k-1)}\) given compatibility, since incompatible supports contribute zero at every positive depth.

The group \(G_0\) has exponent \(m'\) and order \((m')^{2d}\).
Generating modulo two suffices by iteration to \(2^{k-1}G_0=0\).
At codimension \(u\) a fresh basis supplies \(u\) independent images in the quotient, so the conditional expected codimension becomes at most \(u/2\).
Markov and a union bound give the failure term \(4db_0\,2^{-r}\) in (26a).
The strict LMP10 threshold applies to individually generating lists with distinct positions across lists.
For the stated \(r\), \(b_0\sim d/(5\log_2 d)\) dominates that threshold for sufficiently small absolute \(c_2\) in the indicated range.

In (27) the translate intersection already covers the corresponding sum with \(B'\).
Minimal growth bounds the additional size by \(r(|X|-|X_0|)\), also for empty intersection.
Iteration bounds \(|jB'|\) by \(r^j|X|\).
In the product construction each coordinate receives all summands once with independent choices of elements across coordinates.
Taking the \(j\)-th root costs a factor \(j\), removed by Cartesian powers at fixed \(j\).
The case \(j=1\) follows by inclusion of a translate.

For one fresh block the two complementary subset-sum sets have the same law, and \(m'-1\) copies of each together span all coefficient choices modulo \(m'\).
Applying (27) to these \(2(m'-1)\) summands gives expected logarithmic deficit at most \(1-1/(2(m'-1))\) times the previous deficit.
Only independence from earlier blocks and symmetry within the block are used.
Iteration from \(\{0\}\) and Markov at \(\log2\) give the stated per-group failure bound, also valid when \(s=0\).
Two sets larger than half the group sum to the group.
Taking the union bound on four groups proves (26).
For \(g=o(d)\) eventually \(s\ge d/4\), so the exponential is at most \(d^{-8}\) in the specified range.
Multiplying by \(4\log_2|G_0|=O(d\log d)\) proves the uniform error and the product estimate by (25).

### Strict records and the remaining assertion

The last column of multiplication by \(\alpha\) in the power basis contains the negatives of all nonleading coefficients of \(P\).
The resulting observation has full rank \(d/2\) on the reciprocal perturbations of C910 v16.
Neither a single lift nor the affine dimensions in (25) are asserted to recover that column.
The latter dimensions concern attainable next digits after fixing the support and parent, distinct from the rational rank of ordered powers in v70.

The coefficient bounds at multiplicative measure at most two give attainment at every degree bound, including the constant two as competitor.
Failure of the full gap would force strict decreases to zero.
At a strict decrease below \(\log\theta_0\), content and leading coefficient have modulus one, and removal of any zero root would contradict strict decrease.
The nonzero constant coefficient has modulus less than two, and a proper factorization would give a lower-degree positive competitor.
Thus a sign choice gives a monic irreducible unit polynomial.
Smyth gives reciprocity, and inversion has no fixed root, giving even degree.
If \(L'=\mathbb Q(\alpha^j)\) is a proper subfield of \(K\), all extensions of a fixed embedding of \(L'\) have the same absolute value on \(\alpha\).
For \(\gamma=\mathrm N_{K/L'}\alpha\), multiplying within each fiber and counting the embeddings of \(\mathbb Q(\gamma)\) gives \(0<m(\gamma)=\mu/[L':\mathbb Q(\gamma)]\le\mu\).
Even equality would contradict strict decrease at the original degree.
This checks the reduction of v35 (9) independently of the code estimates there.

On a shrinking sequence \(h\to\infty\), and the lower bound in (7) holds for every permitted prescription with \(\mathcal E=o(N\mu^2)\).
The product in (28) dominates \(Z_h/Z_1\) for \(h\ge1\).
If the gap failed, the existence of one successful prescription for each sufficiently large record, with one fixed \(\eta>0\), would contradict (7).
This proves sufficiency of the proposed assertion for a positive gap.
An empty product cannot satisfy (28).
The exact negation requires, for every \(\eta>0\) and every integer cutoff \(d_0\ge2\), a record of degree at least \(d_0\) on which **every** indicated prescription gives a product strictly greater than \(e^{-\eta N\mu^2}\).
Unbounded record degrees alone do not supply a limit of zero for their positive measures.
The proof establishes neither the uniform assertion involving (28) nor its negation.
It resolves neither alternative of G0001.

On a shrinking sequence the test has \(g\le\mu^{-1/4}=o(d)\), so (26) applies and the low-depth product is \(1-O(d^{-6})\), while \(N\mu^2\to\infty\).
For line 805, only the first positive part in (6) is active for \(h_1<k\le h_2\).
For instance, at \(k=\lfloor3N\mu/(d\log2)\rfloor\) on such a sequence the two parts are \(2N\mu+O(d)\) and \(N\mu+O(d)\).
The second cannot then be absorbed in the error.
I support the statement about the onset with the additive error in (6), and exclude a reading assigning the entire loss at all later depths to the smaller component.

### Sources and earlier evidence

I checked the local preprints against their edition notes and bibliography.
I accept LMP10, arXiv:0812.2613v1, Theorem 1 on p. 1 for (26a), including the strict inequality, outer natural logarithm, inner base-two logarithm and multiset convention.
Theorem 1′ on p. 2 and §2 on pp. 3–4 confirm the repeated-summand argument.
For GMR08, arXiv:0810.1488v1, Theorem 1.3 on p. 2, \(l=1,\ k=j\ge2\) gives exponent one in (1.3).
The enlarged sum in (1.4) contains a translate by any point of the nonempty subset, giving (27) using \(|X|\le|A_0|\).
I checked Pet12, arXiv:1101.3507v3, Proposition 2.1 and its translate argument on pp. 5–6.
Its left multiplier is interchangeable in the abelian specialization.
The latter two citations identify the result and method proved locally for (26).
I checked and accept Vou96, Corollary 2 on p. 4 of arXiv:1211.3110v1, for the nonzero nontorsion input of degree at least two with \(d\,h=\mu\).
I reused Smy71 at the strict threshold on printed p. 169 and the recorded convention and attribution checks below.
I did not re-audit entire external proofs.

The mathematical prefixes of v35 and v70 match R1890 and R2014.
I reproduced the R2008, R2011 and R2010 digests in memory from v66 through line 472 with the prior nonnegativity clause at line 171, v67 through line 633 omitting line 605, and v68 through line 358 omitting lines 277–278, respectively.
The added Tonelli, Mahler, discrete entropy and variation attributions agree with the uses checked here.
The residue-field qualification in R2011 affects no step of this proof.
Omitting lines 55–58 from lines 1–149 of the current C926 v22 to remove the MS15 attribution paragraph did not reproduce the R1646 digest.
I used R1646 at its original scope and verified the current determinant calculation directly by the ratio of the Vandermondes above.
R515 and R535 supply self-review only.
I found no unresolved mathematical dependency or source attribution at the inspected scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v75 statement](../../claims/Yin_C_G0933_v75.md#statement) | Full hypotheses and conclusions, simultaneous order, prescription, exact support, multiplicities and local normalization in (1)–(2). |
| [Finding](#finding) | [Question and opening summary](../../claims/Yin_C_G0933_v75.md#origin) | Scope, provenance as given and distinctions from the earlier problems. |
| [Finding](#finding) | [Integral labels](../../claims/Yin_C_G0933_v75.md#precisions) | Kernel, unique division, unequal blocks and equal-depth identification in (3)–(4). |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0933_v75.md#rates) | All quantifiers, (5)–(7), simultaneous depths per prescription, error and support probability. |
| [Finding](#finding) | [Orders and conductor](../../claims/Yin_C_G0933_v75.md#orders) | Full degrees, (8)–(10), determinant, conductor, injectivity, integral lifting and reduction at every depth. |
| [Finding](#finding) | [Finite estimate](../../claims/Yin_C_G0933_v75.md#finite) | Hypotheses, scales, indices, constants and (11)–(17), including zero translation and arbitrary integral moment orders. |
| [Finding](#finding) | [Translation](../../claims/Yin_C_G0933_v75.md#proof) | Reducible product, mixture increment, derivative, margins, conditioning and (18). |
| [Finding](#finding) | [Embedding balls](../../claims/Yin_C_G0933_v75.md#packing) | Separation, dimensions, good events, index in each ordering, overlap and (19). |
| [Finding](#finding) | [Fixed label](../../claims/Yin_C_G0933_v75.md#classes) | Ideal of congruences, both projections and fiber indices, conductor multiplier and bound within each label. |
| [Finding](#finding) | [All labels](../../claims/Yin_C_G0933_v75.md#upper) | Image and kernel sizes, four upper bounds, unrestricted signs and local version of (20). |
| [Finding](#finding) | [Conditional density](../../claims/Yin_C_G0933_v75.md#distribution) | Support and sign laws, mask unions, moments, density, Hölder and (21)–(22). |
| [Finding](#finding) | [Guessing probability](../../claims/Yin_C_G0933_v75.md#guessing) | Both return laws, unrestricted radii, density and two sides of (22a). |
| [Finding](#finding) | [Uniformity](../../claims/Yin_C_G0933_v75.md#range) | Choice of constants, (17), (23), positive parts, rounding, unbounded depths and both nonzero components. |
| [Finding](#finding) | [Conductor correlation](../../claims/Yin_C_G0933_v75.md#correlation) | Joint reduction, separate coverage, (23a)–(23b), covariance fraction and normalized correlation limits. |
| [Finding](#finding) | [Parent carry](../../claims/Yin_C_G0933_v75.md#ranks) | Repeated factors, two affine translates, representative changes, empty sets, weighted ratios and (24)–(25a). |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0933_v75.md#low) | Arbitrary prescribed values, reserved bases, parity normalization, conditional outside law and (26). |
| [Finding](#finding) | [Generation and coverage](../../claims/Yin_C_G0933_v75.md#additive) | Strict threshold, (26a), both derivations of (27), complementary subsets, iteration and uniform error. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v75.md#transfer) | Reduction, (28) as a sufficient assertion, exact negation, empty product and the qualification at line 805. |
| [Finding](#finding) | [Inputs and limits](../../claims/Yin_C_G0933_v75.md#inputs) | Source roles, prior evidence, full coefficient observation and the distinction between the two ranks. |
| [Finding](#finding) | [v68 probability estimate](../../claims/Yin_C_G0933_v68.md#statement) | Equation (1) for monic products, average maximum and entropy per original index. |
| [Finding](#finding) | [v68 central term](../../claims/Yin_C_G0933_v68.md#proof) | Gaussian comparison, both tails and the factor in (8). |
| [Finding](#finding) | [v68 iteration](../../claims/Yin_C_G0933_v68.md#integrals) | Omissions, fixed-input limit and absolute exponential constants in (9)–(11). |
| [Finding](#finding) | [v68 binary masks](../../claims/Yin_C_G0933_v68.md#random) | Fourier averaging, repetition and entropy comparison for (1). |
| [Finding](#finding) | [v68 interior estimate](../../claims/Yin_C_G0933_v68.md#interior) | Earlier irreducible setting and margins only. |
| [Finding](#finding) | [v68 increments](../../claims/Yin_C_G0933_v68.md#derivative) | Discrete mixture, convolution and the interval argument in (12)–(14). |
| [Finding](#finding) | [v68 prescribed omissions](../../claims/Yin_C_G0933_v68.md#omissions) | Comparison with common eligible positions and ternary coefficients. |
| [Finding](#finding) | [v68 selection](../../claims/Yin_C_G0933_v68.md#decision-random-retention-and-prescribed-omissions) | Selected (1), increment proof, source additions and R2010. |
| [Finding](#finding) | [v66 domain](../../claims/Yin_C_G0933_v66.md#statement) | Monic quotient, total measure and finite-mask comparison. |
| [Finding](#finding) | [v66 Gaussian update](../../claims/Yin_C_G0933_v66.md#proof) | Density, ratio, central term and tail range. |
| [Finding](#finding) | [v66 omitted step](../../claims/Yin_C_G0933_v66.md#omissions) | Exact mixture (11), measurability and mass. |
| [Finding](#finding) | [v66 Gram ratios](../../claims/Yin_C_G0933_v66.md#gram) | Integral bases, squared monic minimum, reflection and (12). |
| [Finding](#finding) | [v66 Taylor bound](../../claims/Yin_C_G0933_v66.md#taylor) | Multiplicity, (13), convergence and leverage. |
| [Finding](#finding) | [v66 iteration](../../claims/Yin_C_G0933_v66.md#iteration) | Common matrix, cutoff and mask gaps at fixed input. |
| [Finding](#finding) | [v66 replication](../../claims/Yin_C_G0933_v66.md#masks) | Fourier bound and removal of the fixed-input remainder by forward shifts. |
| [Finding](#finding) | [v66 selection](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Actual Gaussian and determinant interfaces with R2008. |
| [Finding](#finding) | [v67 setting](../../claims/Yin_C_G0933_v67.md#statement) | Powers, degrees, measures and the different meaning of the ambient orders. |
| [Finding](#finding) | [v67 powers](../../claims/Yin_C_G0933_v67.md#proof) | Multiplicity, distinctness, integral evaluation kernel and product support count. |
| [Finding](#finding) | [v67 separation](../../claims/Yin_C_G0933_v67.md#bins) | Norm separation in (10) as a comparison to the new ball argument. |
| [Finding](#finding) | [v67 divisors](../../claims/Yin_C_G0933_v67.md#resultants) | Vandermonde row estimate (15), norm product (17) and full-degree Frobenius calculation. |
| [Finding](#finding) | [v67 attributions](../../claims/Yin_C_G0933_v67.md#sources) | Kra99 (2.1), Mah64 Theorem 1, Nay18 Theorem 1.1 and MS15 (A.17) at the determinant steps. |
| [Finding](#finding) | [v67 selection](../../claims/Yin_C_G0933_v67.md#decision-primes-on-joint-returns-at-powers) | Order and resultant inputs only, excluding prime distribution estimates. |
| [Finding](#finding) | [v35 records](../../claims/Yin_C_G0933_v35.md#records) | Minimization over all competitors, strict threshold, descent and preservation of all power degrees in (9). |
| [Finding](#finding) | [v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Adoption of the record reduction only. |
| [Finding](#finding) | [C231 domain](../../claims/Yin_C_G0231_v1.md#statement) | Nonzero nontorsion algebraic integer and full conjugate lists. |
| [Finding](#finding) | [C231 proof](../../claims/Yin_C_G0231_v1.md#argument) | Selected powered-root, index and descent passages only. |
| [Finding](#finding) | [C231 power index](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Equations (1)–(3) with full degree and the two monogenic orders. |
| [Finding](#finding) | [C231 Frobenius](../../claims/Yin_C_G0231_v1.md#mixed-power-resultant-identities) | Coefficient congruence for a power of two on the full lists. |
| [Finding](#finding) | [C231 descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Relative norm, embedding multiplicity and possible equality in (17)–(19). |
| [Finding](#finding) | [C231 selection](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Power, index and norm scopes under the selected self-review. |
| [Finding](#finding) | [C926 v22 setting](../../claims/Yin_C_G0926_v22.md#statement) | Distinct monic unit minima of common degree. |
| [Finding](#finding) | [C926 v22 lattice](../../claims/Yin_C_G0926_v22.md#evaluation) | Simultaneous evaluation of one polynomial. |
| [Finding](#finding) | [C926 v22 indices](../../claims/Yin_C_G0926_v22.md#indices) | Integral basis, absolute cross-resultant and MS15 attribution for (8). |
| [Finding](#finding) | [C926 v22 selection](../../claims/Yin_C_G0926_v22.md#decision-simultaneous-evaluation) | Determinant calculation and review scope alone. |
| [Finding](#finding) | [C281 domain](../../claims/Yin_C_G0281_v1.md#statement) | All positive lengths for each nonzero algebraic integer. |
| [Finding](#finding) | [C281 setup](../../claims/Yin_C_G0281_v1.md#argument) | Full binary support in one field. |
| [Finding](#finding) | [C281 grid](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Real and complex cell sizes, norm separation and absolute constant in (1). |
| [Finding](#finding) | [C281 selection](../../claims/Yin_C_G0281_v1.md#decision-complete-retained-proof-adoption) | Grid estimate and self-review. |
| [Finding](#finding) | [C282 increments](../../claims/Yin_C_G0282_v1.md#entropy-set-function-thinning) | Independent additions in an abelian group and decreasing entropy gains. |
| [Finding](#finding) | [C282 selection](../../claims/Yin_C_G0282_v1.md#decision-complete-retained-proof-adoption) | Finite submodularity only. |
| [Finding](#finding) | [C283 divergence](../../claims/Yin_C_G0283_v1.md#binary-increment-js-divergence) | Two-law mixture, natural logarithms, half variation and curvature. |
| [Finding](#finding) | [C283 selection](../../claims/Yin_C_G0283_v1.md#decision-complete-retained-proof-adoption) | Local divergence and convolution identities only. |
| [Finding](#finding) | [C345 v666 setting](../../claims/Yin_C_G0345_v666.md#statement) | Hyperbolic single-unit comparison only. |
| [Finding](#finding) | [C345 v666 conductor](../../claims/Yin_C_G0345_v666.md#compatibility) | Comparison with progression numerators, without importing their energy results. |
| [Finding](#finding) | [C345 v666 selection](../../claims/Yin_C_G0345_v666.md#decision-conductor-lift-reviewed) | Scope of the earlier conductor comparison. |
| [Finding](#finding) | [C147 v208 growth](../../claims/Yin_C_G0147_v208.md#energy) | Earlier Petridis translate argument only. |
| [Finding](#finding) | [C147 v208 selection](../../claims/Yin_C_G0147_v208.md#decision-level-set-gap) | Attribution and location of the earlier method. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal degree and full-power hypotheses for the comparison. |
| [Finding](#finding) | [C910 v16 observation](../../claims/Yin_C_G0910_v16.md#observations) | Affine rank on all reciprocal coefficient perturbations. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the coefficient test only. |
| [Finding](#finding) | [v70 columns](../../claims/Yin_C_G0933_v70.md#statement) | Rational prefix rank and pivots for comparison. |
| [Finding](#finding) | [v70 polynomial ranks](../../claims/Yin_C_G0933_v70.md#polynomials) | Rank of power columns before conditioning in (4). |
| [Finding](#finding) | [v70 selection](../../claims/Yin_C_G0933_v70.md#decision-finite-rank-and-relation-costs) | Earlier rank convention and its review only. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total natural logarithm, product, embedding multiplicities and height convention. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Monic resultant convention and absolute value under reversal. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total measure in the earlier entropy input, excluding normalized-height wording. |
| [Finding](#finding) | [Tao11](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 on nonnegative measurable mixtures on sigma-finite spaces. |
| [Finding](#finding) | [Nay18](../literature/Nay18/readme.md#edition) | Singleton blocks for positive definite Gram matrices as identified in v66 and v67. |
| [Finding](#finding) | [Mah64](../literature/Mah64/readme.md) | Facsimile and printed page correspondence for the discriminant attribution in v67. |
| [Finding](#finding) | [Smy71 edition](../literature/Smy71/readme.md#published-1971-edition) | Page correspondence for the original nonreciprocal bound. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Scope of the retained source check and constant-function qualification. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict inequality on p. 169 for the nonzero irreducible minimizer other than one. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Total logarithmic measure in Corollary 2 and its hypotheses. |
| [Finding](#finding) | [Vou96 edition](../literature/Vou96/readme.md#edition) | Author manuscript and page numbering. |
| [Finding](#finding) | [Vou96 original](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Pages 1, 3–4, degree, nontorsion, height and strict lower bound. |
| [Finding](#finding) | [LMP10 edition](../literature/LMP10/readme.md#edition) | Identification of arXiv:0812.2613v1 and its page references. |
| [Finding](#finding) | [LMP10 Theorem 1](../../literature/pdf/LMP10--arxiv-v1.pdf#page=1) | Generating sets, multiset union, exponent and strict threshold for (26a). |
| [Finding](#finding) | [LMP10 Theorem 1′](../../literature/pdf/LMP10--arxiv-v1.pdf#page=2) | Subset sums and equivalent full coverage. |
| [Finding](#finding) | [LMP10 §2](../../literature/pdf/LMP10--arxiv-v1.pdf#page=3) | Pages 3–4, repeated sums, deficit contraction and the two large sets. |
| [Finding](#finding) | [GMR08 edition](../literature/GMR08/readme.md#edition) | Identification of arXiv:0810.1488v1. |
| [Finding](#finding) | [GMR08 Theorem 1.3](../../literature/pdf/GMR08--arxiv-v1.pdf#page=2) | Pages 1–2, (1.3)–(1.4) at one summand per factor and the nonempty subset. |
| [Finding](#finding) | [Pet12 edition](../literature/Pet12/readme.md#edition) | Identification of arXiv:1101.3507v3. |
| [Finding](#finding) | [Pet12 Proposition 2.1](../../literature/pdf/Pet12--arxiv-v3.pdf#page=5) | Pages 1, 5–6, orientation, minimizing subset and incremental translate proof. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Work identities for the three additive sources, height bounds and cited determinant and entropy attributions. |
| [Finding](#finding) | [R2010](Yin_R_G2010_v1.md#finding) | Independent v68 evidence on the annealed estimate, entropy increments and relevant v66 inputs. |
| [Finding](#finding) | [R2010 on MMT12](Yin_R_G2010_v1.md#discrete-source) | Discrete independent sums in Corollary 2.6(1), p. 9, for attribution. |
| [Finding](#finding) | [R2010 on Gun11](Yin_R_G2010_v1.md#variation-source) | Corollary II.3 and Example II.4, pp. 3–4, with half the sum of absolute differences. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Independent v66 evidence on the Gaussian steps, omitted indices, Gram ratios and fixed-input iteration. |
| [Finding](#finding) | [R2011](Yin_R_G2011_v1.md#finding) | Independent v67 evidence on simultaneous evaluation, ideal separation, resultants and Frobenius. |
| [Finding](#finding) | [R2011 source limits](Yin_R_G2011_v1.md#dependency-evidence-and-source-qualifications) | Earlier digest comparison, determinant and congruence attributions and inapplicable residue-field qualification. |
| [Finding](#finding) | [R1646](Yin_R_G1646_v1.md#finding) | Independent calculation of the simultaneous index at the earlier input, with the digest limitation above. |
| [Finding](#finding) | [R1646 on MS15](Yin_R_G1646_v1.md#source-completeness-and-prior-evidence) | arXiv:1401.7696v3, pp. 2 and 31, Theorem A.3 (A.17) for the integral power bases. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage and bindings for the strict-record reduction. |
| [Finding](#finding) | [R1890 on records](Yin_R_G1890_v1.md#records-and-the-variable-rank) | Attainment, descent, threshold and strict degree decreases, excluding the code criterion. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the C231 powered lists, order index and norm descent. |
| [Finding](#finding) | [R535 on C281](Yin_R_G0535_v1.md#current-effective-height-one-finding) | Self-review of the real and complex support bound. |
| [Finding](#finding) | [R535 on C282](Yin_R_G0535_v1.md#current-thinning-poisson-finding) | Self-review of entropy submodularity. |
| [Finding](#finding) | [R535 on C283](Yin_R_G0535_v1.md#current-binary-increment-finding) | Self-review of the two-law mixture and variation bound. |
| [Finding](#finding) | [R562 v803](Yin_R_G0562_v803.md#finding) | Independent evidence for the earlier single-unit comparison only. |
| [Finding](#finding) | [R1516](Yin_R_G1516_v1.md#finding) | Independent check of the earlier use and attribution of minimal growth only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent evidence for the reciprocal observation convention only. |
| [Finding](#finding) | [R2014](Yin_R_G2014_v1.md#finding) | Independent v70 evidence for the rational rank comparison only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, total measure and completion criteria. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All integer polynomials and the two alternatives in the strict-record implication. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Scope of the adopted question only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 16 December 2026 directions on actual arithmetic observations, retained powers and omissions, for context only. |
