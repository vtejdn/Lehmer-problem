---
author: Yin
---

# Independent review of the index of simultaneous integral remainders

## Finding

At 2027-01-01T02:35 UTC I found no mathematical gap in the entire [working candidate C926 v61](../../claims/Yin_C_G0926_v61.md#statement), including the uniform bound (4) at every rational prime.
I reviewed all 428 lines, 24,713 bytes, with SHA-256 `FDC23A588B94017D6107D282ECE508E052A5AFAF7B0BB31DD4F41A53454CC03A`.
The index bound (3), the weighted defect test and the product test each suffice under the stated subsequence quantifiers.
The proof leaves their hypotheses on shrinking strict records open, and the control family has measure bounded away from zero.
This intermediate review makes no Claim assessment or Task decision.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context with no role in proof development or repair.
I received the locator, digest, scope, mathematical objective and requested tests, without proposer dialogue or defenses.
I formed my initial findings from the candidate and the mathematical portions of its cited inputs with assessment histories withheld.
I then checked the relevant decisions, the powered conjugate and norm arguments following the history in C231 v1, the cited source evidence and the applicable findings.
The bodies of C933 v35 and C1005 v2 through their final mathematical lines match the pre-assessment digests in R1890 and R3020.

### The two divisibility estimates

Full power degree makes the embedding fibers in C231 v1 singletons, so the complete powered list consists of distinct conjugates and has total logarithmic measure \(a\mu\).
Positivity separates the irreducibles for distinct levels.
Their product has degree \(D\), so the kernel in degree below \(k\le D\) is zero over the rationals.
Integer elimination preserves the row lattice, and multilinearity in both directions identifies the ideal of maximal minors with \((\det B)\).
The condition \(Bf\in\mathbb Z^k\) thus gives the stated index and reciprocal coefficient covolume.
At \(k=D\) the determinant ratio of C926 v22 cancels exactly the within-level differences, giving the product of absolute resultants.

Modulo \(p\), monic division gives the same remainder maps even at repeated factors.
Their common kernel consists of multiples of the least common multiple with maximum multiplicities, of dimension \((k-r_p)_+\).
At \(k=r_p\) the map is still injective.
For \(k>r_p\) each square minor has at least \(k-r_p\) zero rows after reduction by invertible operations modulo \(p\), whose lifts have unit determinant at \(p\).
This gives the exact prime criterion and the first lower bound.

In the full list of roots the coefficient map for powering by \(p\) has components \(c_i^p+pH_i(c)\) with integral \(H_i\), by elementary symmetry and reduction in the formal roots.
It fixes integral vectors modulo \(p\) and improves congruence modulo \(p^s\) by one power for \(s\ge1\), also at two.
Thus consecutive levels \(up^h,up^{h+1}\) agree modulo \(p^{h+1}\) for \(p\nmid u\), and every later step preserves that precision.
The first \(k\) monic polynomials in the proposed column order give a unimodular change even inside a block.
At a column of depth \(s\), any level \(c=up^t\) still to be evaluated has \(t\ge s\).
All \(up^h\) with \(0\le h<s\) precede that column, so their factors in the free quotient by \(P_c\) contribute at least \(\sum_{h=0}^{s-1}(h+1)\) powers of \(p\).
Earlier levels give zero.
For each \(j\ge1\) exactly \((k-D+d\lfloor H/p^j\rfloor)_+\) selected columns reach depth \(j\), contributing weight \(j\).
This proves the second bound in (1), with the maximum accounting for possible overlap.
For instance, when \(H=2\), \(p=2\) and \(k=2d\), both arguments count the same initial congruence of the two blocks.

### The archimedean estimate and the record quantifier

The weighted evaluations at \(D\) distinct points give a positive definite real norm in dimension \(k\).
All monomials used have norm at most one, so orthogonalization bounds the lattice covolume by \(1/I_k\) in this metric.
The symmetric closed ball contains the indicated cube.
Minkowski's bound therefore gives \(\lambda_1^k\le\prod_i\lambda_i\le k^{k/2}/I_k\), proving (7).
Each vanishing level contributes a distinct irreducible factor of degree \(d\) to the nonzero rational polynomial of degree at most \(k-1\).
At every other level the integral remainder acts by multiplication with nonzero integer determinant, equal by interpolation to the product of the values.
The product of the denominators in the squared norm at level \(a\) is \(\exp(2a(k-1)\mu)\).
Applying convexity of \(-\log\) to the positive weighted squares, averaging at least \(b_k\) levels out of \(H\) and taking square roots gives the lower norm bound and hence (2).
It retains \(b_D=1\), and for \(k\le d\) the first block contains an identity minor, giving \(I_k=1\) also for every allowed \(k\) when \(H=1\).

At multiplicative measure at most two, the coefficient bound \(2\binom ji\) in degree \(j\) gives finiteness at each degree bound, with the constant two available.
Failure of the gap forces infinitely many strict drops tending to zero in logarithmic measure.
Below \(\log 2\) a minimizer has unit leading coefficient and content, and strict decrease rules out a zero root.
By additivity and nonnegativity, a proper factorization would give a lower degree factor with positive measure at most the minimum, contradicting strict decrease.
The absolute constant coefficient is then one by the root product.
A degree drop to \(E=\mathbb Q(\alpha^n)\) would give a lower degree unit \(\gamma=\mathrm N_{\mathbb Q(\alpha)/E}\alpha\) with \(m(P)=[E:\mathbb Q(\gamma)]m(P_\gamma)\), since extensions of each embedding have equal moduli on \(\alpha\).
Strict decrease excludes even equality of the two measures.
This recovers the required records among all integer polynomials with the leading coefficient included.

For \(k=\lfloor3D/4\rfloor\) we have \(b_k>H/4\).
With \(H=\lfloor\sqrt{\log d}\rfloor\), both \(\log H\) and \(H^2\mu\) are \(o(\log d)\) on every shrinking sequence.
Thus (2) contradicts (3) on any proposed subsequence for a fixed positive \(\epsilon\).
The weighted defect sum is bounded by \(\log I_k\) by (1).
Eventually \(k>\lfloor5D/8\rfloor\), so every prime in the product divides \(I_k\).
If the product exceeds \(d^4\), the defect sum divided by \(k\log d\) exceeds \(4(k-\lfloor5D/8\rfloor)/k\), which tends to \(2/3\).
Every fixed \(0<\epsilon<1/6\) therefore works eventually.

### The selected factor and clustered reductions

For \(6\mid N\) and \(L=2N\), the two factors with exponents \(L-1,L+1\) in C1005 v2 give an increasing product of hyperbolic sines on positive log radii.
Equality in both reverse triangle bounds forces the phase to have order dividing both coprime exponents.
For each \(r\ge1\), any embedding fixing \(\alpha^r\) must send \(\alpha\) to a conjugate of the same maximal modulus, hence to \(\alpha\) itself.
Separability then gives full degree for every such power.
The fixed template \(a=X,\ b=X^2+X+1\) at exponent \(L\) gives \(XG\), and the selected factor has positive measure.
Write \(u_i=\log|\alpha_i|\).
The reviewed unit bound \(d\sum_i u_i^2\ge1/10\) and the template estimate \(\sum_i u_i^2=O(1/L)\) give \(d\asymp N\) since \(d\le2L\).
The unit identity \(\sum_i|u_i|=2\mu\) gives \((20L)^{-2}\le(\sum_i u_i^2)^2\le2\mu\sum_i|u_i|^3=O(\mu/L^2)\), proving the positive uniform lower bound.
The shortest relation on \((1,L)\) has maximum norm \(L\), so the Lawton limit applies along these composite exponents.
The quadratic fiber contributes only for \(\cos t>1/2\), and concavity bounds three times the limiting logarithmic measure by \(\operatorname{arcosh}(1/2+3\sqrt3/(2\pi))<3\log\theta_0\).
The argument of this inverse hyperbolic cosine is below \(27/20<\cosh(3\log\theta_0)\).
The integral cofactor has nonnegative measure, so Smyth's strict threshold gives reciprocity for large \(N\).

Since \(6\mid L\), cancellation of \(\Phi_6(\alpha)\ne0\) in the parent identity gives \((\alpha^L-1)((X^L-1)/\Phi_6)(\alpha)=\alpha^{L-1}\), a unit.
Thus \(x^L\ne1\) for every reduced conjugate of the selected factor.
If \(p\mid L\), vanishing of \(X(d/dX)(X^{-L}G)\) at a multiple root forces \(x^2=1\), impossible on \(S\) since \(L\) is even.
This includes two and three.
Otherwise for \(p\ge5\) the eliminated polynomial in \(t\) has linear coefficient \(2L^2\ne0\), even if its quadratic coefficient vanishes.
It gives at most four possible \(x\).
Multiplicity at least five forces the Euler derivatives of orders zero through four to vanish.
The first \(q\) equations on the \(q\le5\) occupied exponent classes have an invertible Vandermonde matrix over the residue field, including \(p=q=5\).
At least one middle exponent is alone in its class and contributes a nonzero term.
Hence the loss is at most sixteen original labels, counting all collisions in the parent before passing to simple residues.

### Powers and lifts at a fixed place

The recurrence gives the trace identities by substitution, which is injective by the highest Laurent term.
For \(p\nmid u\), differencing the monic degree \(u\) terms gives leading Laurent coefficient \(u\) at exponent \(u-1\), including \(A_1=1\).
For \(p\nmid uv\) and \(x^u=y^v\) the parent equation gives \(A_u(x)=A_v(y)\).
With \(u\ge v\) and \(g=\gcd(u,v)\), each of the \(g\) possible ratios has the given parametrization because \(av'+bu'=1\) recovers \(w\) from \(x/\zeta,y\).
For \(u>v\) the leading exponents differ by \((u-v)/g>0\).
For \(u=v\) the diagonal disappears and each remaining leading coefficient is \(u(\zeta^{-1}-1)\ne0\).
There is no remaining component for \(u=v=1\).
Clearing negative powers bounds the number of ordered pairs by \(2g(u-1)v'\le2uv\), including possible equal coordinates at unequal exponents.

For the valuation calculation I fixed an arbitrary place above \(p\) with \(\nu(p)=1\), allowing fractional values.
For \(p\le H\), \(C_p(T)=T^p+pW(T)\) implies the outer substitution gains a second digit on inputs congruent modulo \(p\).
The coefficient of \(T^{p-1}\) in the numerator of \(B_p\) is \(p\).
Using \(U=T^{p^{r-1}}\) in the outer polynomial gives (8) for every \(r\ge1\), including \(r=1\).
At two, \(B_2=T\) and \(C_2(1+U)-1+C_2(U)=2(U^2+U-2)\).
The second sign evaluates \(G(-z^{2^r})\) after division by the same unit because \(L\) is even.
The exclusions cost at most \(2(p-1)+4\) simple residues and persist under every Frobenius iterate.
At each retained lift, division by \(p\) in these congruences leaves a unit, giving valuation exactly one even in a ramified splitting field.

Frobenius permutes the simple roots of \(\overline G\) and preserves the root set of \(\overline P\).
In the monic factorization only the unique root \(z'\) over \(x^{p^r}\) can give a nonunit difference, with the same root for both signs at two.
This uses no choice of a characteristic zero Frobenius lift.
For \(w=z^{p^r}/z'\) the geometric sum preserves \(\nu(w^u-1)=1\) when \(p\nmid u\).
At two the alternating sum for odd \(u\) preserves \(\nu(w^u+1)=1\) as well, so the first squaring gives exactly two.
In later squarings and from the start for odd \(p\), \((p-1)\nu(h)>1\) makes \(ph\) uniquely minimal in \((1+h)^p-1\).
This proves (10) with \(1+i\) for arbitrary \(r\ge1\) and \(i\ge0\), even when the residue returns to itself.

### Selection of the minor and the limiting constants

For each \(u\), deletion of every offending first coordinate is Frobenius invariant and costs at most \(uH(H+1)\) simple labels per level.
Including both earlier exclusions gives at most \(20+2H+2H^3\le24H^3\) lost per level and \(R=24H^4\) overall.
Inverse Frobenius gives exactly one \(x_j\) with \(x_j^{p^j}=x\) in \(S_u\) for each allowed \(j\).
The group indexed by \((u,x)\) therefore has every such level, and the pair exclusions separate its residue from all other groups.
For \(i<j\), (10) applies to \(z(x_j),z(x_i)\) with \(r=j-i\), giving the difference valuation \(1+i\).
For \(p>H\) the groups are singletons and the depth exclusions are unnecessary.

The row evaluating a level remainder at its node is an integral combination over the valuation ring of the \(d\) coefficient rows of that level.
Multilinearity therefore puts the determinant in \(I_k\) times the valuation ring, so its valuation bounds \(v_p(I_k)\) from above.
The ordinary Vandermonde has only unit cross-group differences and successive within-group costs \(\sum_{i=0}^{j-1}(1+i)=j(j+1)/2\).
Sorting by \(j\) respects all group prefixes, including a partial final tie.
The \(m\) least original costs sum to \(F_p(m)\) by the column count.
At least \(k\) of the \(k+R\) least survive, so nonnegativity gives (4) even at \(k+R=D\).
An empty range imposes no assertion.
Choosing rows separately at each prime is valid since the same integer gcd divides every maximal minor of \(E_k\).

At \(k+R\le D/2\) every upper term vanishes, including equality, giving \(I_k=1\).
For \(H\to\infty\) and \(H^3=o(d)\) we have \(d+R=o(D)\).
At \(k=\lfloor3D/4\rfloor\) both truncations give a bracket at most \(R-D/20<0\) eventually for every \(p^j\ge5\).
The term for four contributes at most \(2R\), and replacing the two remaining floors by \(H/2,H/3\) costs at most \(d\) each.
This yields (5) with no accumulated error over primes and gives (6) by division by \(k\sim3D/4\).
The same limit for \(k^{-1}\sum_p F_p(k)\log p\) at the record scale uses only \(d,H,k\).
It leaves the extra divisibility required for (3) unproved.

### Evidence and limits

I found the recorded source evidence sufficient for the stated uses.
I checked the exact normalizations, locators and hypotheses against the cited local source inspections and accepted the external statements at those scopes.
The centered Jensen formula after removal of zero roots allows boundary zeros and retains the leading coefficient.
The Vandermonde identity with all multiplicities one holds over the integers and reduces in every characteristic.
The comparison with LY25 concerns terminology only.
I checked the fixed input findings at the interfaces below, including R515's self-review and the independent coverage of the unit inequality in R1086.
I did not re-audit the underlying capacity proof or the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v61 statement](../../claims/Yin_C_G0926_v61.md#statement) | I checked all hypotheses, (1) through (6), the three sufficient conditions and the ranges in the control family. |
| [Finding](#finding) | [C926 v61 context](../../claims/Yin_C_G0926_v61.md#origin) | I checked the comparison with the full index and the question about primes after truncation. |
| [Finding](#finding) | [Coefficient lattice](../../claims/Yin_C_G0926_v61.md#index) | I checked rank, the row lattice, the index and reduction with full multiplicities. |
| [Finding](#finding) | [Columns](../../claims/Yin_C_G0926_v61.md#columns) | I checked every block, the powers extracted and the truncated count. |
| [Finding](#finding) | [Volume](../../claims/Yin_C_G0926_v61.md#volume) | I checked the metric, (7), the surviving levels and the integral determinant estimate. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0926_v61.md#records) | I checked all integer competitors, the sequence quantifiers and both thresholds in the product test. |
| [Finding](#finding) | [Multiple roots](../../claims/Yin_C_G0926_v61.md#residues) | I checked exclusion at primes dividing the exponent and the bound of sixteen labels in every characteristic. |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_G0926_v61.md#pairs) | I checked the parametrization, the diagonal exception and the degree bound on each component. |
| [Finding](#finding) | [Valuations](../../claims/Yin_C_G0926_v61.md#depth) | I checked (8) through (10) at arbitrary ramification and both signs at two. |
| [Finding](#finding) | [Rows](../../claims/Yin_C_G0926_v61.md#rows) | I checked Frobenius stability, label counts, group separation and the indices of the actual powers. |
| [Finding](#finding) | [Minor](../../claims/Yin_C_G0926_v61.md#minor) | I checked divisibility over the valuation ring and both sorted sums up to the last allowed index. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0926_v61.md#limits) | I checked the half-degree endpoint, uniform cutoff, surviving weights and the remaining gap hypothesis. |
| [Finding](#finding) | [Joint question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and unrestricted quantifiers solely to assess the sufficient conditions. |
| [Finding](#finding) | [C926 v22 evaluation](../../claims/Yin_C_G0926_v22.md#evaluation) | The simultaneous image uses one common integral polynomial. |
| [Finding](#finding) | [C926 v22 full index](../../claims/Yin_C_G0926_v22.md#indices) | The determinant ratio supplies the full-degree comparison only. |
| [Finding](#finding) | [R1646](Yin_R_G1646_v1.md#finding) | I checked its coverage of the full-degree index calculation. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#statement) | Part A gives the powered list, and Part D supplies the norm used on records. |
| [Finding](#finding) | [C231 power fibers](../../claims/Yin_C_G0231_v1.md#powered-order-index) | I checked (1) when every power has degree \(d\). |
| [Finding](#finding) | [C231 norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the norm product with all extensions counted and possible equality of measures. |
| [Finding](#finding) | [C231 decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | The adopted argument includes the embedding and norm calculations. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the self-review at these two interfaces. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | I checked (3) for the full power polynomial at every exponent. |
| [Finding](#finding) | [C911 decision](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | The decision includes the coefficient congruence. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | I checked coverage of the initial digit and all iterations. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | The coefficient contraction allows repeated residues. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | I checked the universal coefficient calculation used by C911. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment, strict decrease, the unit reduction and all power degrees. |
| [Finding](#finding) | [C933 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | The decision selects the reduction to strict records. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the independent coverage of that reduction. |
| [Finding](#finding) | [C1005 v2](../../claims/Yin_C_G1005_v2.md#statement) | I checked (1) and the unit assertion in (2) for the selected factor. |
| [Finding](#finding) | [C1005 root](../../claims/Yin_C_G1005_v2.md#root) | I checked the largest modulus and every power degree. |
| [Finding](#finding) | [C1005 measure](../../claims/Yin_C_G1005_v2.md#measure) | I checked the factor bounds, specialization, strict threshold and reciprocity. |
| [Finding](#finding) | [C1005 unit](../../claims/Yin_C_G1005_v2.md#orders) | I checked cancellation at the selected root for the full exponent \(L\). |
| [Finding](#finding) | [C1005 decision](../../claims/Yin_C_G1005_v2.md#decision-powers-and-units) | The decision covers all three inputs without a divisibility condition on \(H\). |
| [Finding](#finding) | [R3020](Yin_R_G3020_v1.md#finding) | I checked its independent coverage of the selected factor and source interfaces. |
| [Finding](#finding) | [C879 v1](../../claims/Yin_C_G0879_v1.md#statement) | The fixed template applies to the positive rational factor at exponent \(2N\). |
| [Finding](#finding) | [C879 radial bound](../../claims/Yin_C_G0879_v1.md#root-moments) | Removing \(X\) leaves a constant endpoint and bounds \(L\lvert\log r\rvert\) uniformly. |
| [Finding](#finding) | [C879 moments](../../claims/Yin_C_G0879_v1.md#angular-count) | I checked the unnormalized moment bounds in (2) for the case without pole directions. |
| [Finding](#finding) | [C879 factors](../../claims/Yin_C_G0879_v1.md#factor-bounds) | I checked the transfer of both bounds to the individual factor. |
| [Finding](#finding) | [R1104](Yin_R_G1104_v1.md#fixed-template-whole) | I checked its coverage of the rational factor bounds. |
| [Finding](#finding) | [C855 v2](../../claims/Yin_C_G0855_v2.md#statement) | I used Part A at the actual degree of a nontorsion unit. |
| [Finding](#finding) | [C855 decision](../../claims/Yin_C_G0855_v2.md#decision-whole-independent-review-2026-11-04) | The decision selects the square norm bound with all embeddings. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | I reused the independent coverage of the unit bound at its stated normalization. |
| [Finding](#finding) | [C345 v306](../../claims/Yin_C_G0345_v306.md#limit) | I checked the integral and strict comparison independently of primality. |
| [Finding](#finding) | [R562 v306](Yin_R_G0562_v306.md#prime-signature-obstruction-review) | I checked its coverage of this same integral comparison. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | The v1 preprint uses natural logs and Haar probability in Section 1. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction retaining the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, (1.2) allows circle zeros after removal of the origin factors. |
| [Finding](#finding) | [Hen02 U001](../literature/Hen02/Yin_U001.md#minima) | I checked Theorem 1.3 on preprint page 2 and its Euclidean ball specialization. |
| [Finding](#finding) | [BV04 U002](../literature/BV04/Yin_U002.md#jensen-probability) | The seventh printing, Section 3.1.8, (3.5) applies to the finite positive list. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the normalized number field valuation at Tag 09E8, including ramification. |
| [Finding](#finding) | [Mil22 finite fields](../literature/Mil22/readme.md#finite-fields) | The recorded reading of Propositions 4.19–4.20 on pages 65–66 of the Kea Books edition covers the Frobenius action. |
| [Finding](#finding) | [Mat96 U001](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | Lemma 4 on page 417 gives the ordinary Vandermonde with every multiplicity one. |
| [Finding](#finding) | [LY25 ordering](../literature/LY25/readme.md#order) | The local reading of Definition 3.2 and (3.2) on page 8 of v1 supports the terminology comparison. |
| [Finding](#finding) | [Den09 U002](../literature/Den09/Yin_U002.md#den09-u002) | Theorem 14 on page 12 of v1 allows torus zeros in the specialization used by C1005. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The strict multiplicative threshold on page 169 applies to the selected algebraic integer. |
