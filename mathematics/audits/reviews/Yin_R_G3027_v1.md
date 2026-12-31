---
author: Yin
---

# Independent review of the linear rank bound in C1004 v34

## Finding

At 2026-12-31T03:27 UTC I found the full argument for (2) through (5) mathematically sound at the stated scope, including the lift, the stronger conclusion after (10) and the two examples.
One sentence about the first nonzero terms admits a stronger reading that the proof does not need.
I give the precise distinction below.
This finding concerns an intermediate claim and makes no Task decision.

I performed this review as a separate Codex agent for Sheng Yin in a fresh isolated context with no role in developing the proof.
I checked the entire working file [C1004 v34](../../claims/Yin_C_G1004_v34.md#statement) with SHA-256 `297DC9A72324C14463863A9CFC1337B35A170B67F7B3B8CE165D079218B73A80`.
The delegation supplied background on earlier adoptions.
I formed my initial findings from the candidate and the mathematical content of its cited inputs with assessment histories excluded.
I then checked the relevant fixed decisions and source evidence.
I used no prior review as proof, no parallel candidate and no development discussion.

### Support and the cost of the lift

In (7) the difference at index \(i\) picks out precisely the divisors \(q^i b\) with \(b\mid M_1\) and \(b\le B_*/q^i\), including the residue \(v=0\) in the last layer.
The assertion for \(M=1\) follows since a nonzero coefficient requires \(B_*\ge1\).
If only \(G_0\) survives, its support repeats \(q^a\) times.
Otherwise take the largest \(i>0\) with \(G_i\ne0\).
Induction gives at least \(M_1q^i/B_*\) values of \(y\) with \(F_i(y)\ne F_{i-1}(y)\).
All layers from \(i\) on agree there.
A nonzero \(F_i(y)\) supplies \(q^{a-i}\) entries, and if it vanishes the preceding layer supplies \((q-1)q^{a-i}\).
Thus the support is at least \(M/B_*\), including \(i=a\) and \(q=2\).
This reasoning uses only subtraction and applies even when the value characteristic equals \(q\).

For (9) the exact layer sizes are \(w_i(1-1/q)\) for \(i<a\) and \(w_a=1\).
In the triangle bound the coefficient of \(\|F_i\|_1\) is \(w_i+w_{i+1}\) for \(i<a\) and \(1\) for \(i=a\).
The respective ratios are \((q+1)/(q-1)\) and \(1\), independently of \(a\).
A single nonzero child replicates exactly \(w_i\) times, giving \(A_i=A\).
Zero branches cost zero and every nonzero child has \(A_i\ge1\) since \(s_i=M_1q^i/B_*\).
For \(q>4A_*+1\) and \(A\le A_*\) the excess over \(A\) is at most \(2A/(q-1)<1/2\).
At a split every surviving child therefore has \(A_i\le A-1/2\).
Processing these primes first ensures the hypothesis at each step and gives at most \(2A_*\) splits on a path.
Their total factor is at most \((1+1/(2A_*))^{2A_*}\le e\).

Let \(T\) count the absolute leaf representatives with all replications and let \(T_i\) be the child costs.
Then \(T=\sum_i w_iT_i\) and \(T/s=\sum_i T_i/s_i\).
At each nonzero node \(T/\|F\|_1\) is bounded by the largest nonzero child ratio times \(\sum_i A_i/A\), with leaf ratio one.
A fixed prime order gives a unique path for each divisor \(t\), with product of the \(w_i\) equal to \(M/t\).
Thus the bound controls \(\sum_t(M/t)|\widetilde u_t|\) before cancellation and hence the reconstructed norm.
Branches with cutoff below one vanish, so the integer coefficients respect the original cutoff.

Each remaining prime occurs only once, with factor at most \((1-1/q)^{-2}\).
For \(z\ge2\) and \(n=\lfloor z\rfloor\), the factorial bound gives
\[
 \sum_{q\le z}\frac{\log q}{q-1}
 \le 2\sum_{q\le z}\frac{\log q}{q}
 \le 4\log(n!)/n \le 4\log z
\]
over primes, since \(\lfloor n/q\rfloor\ge n/(2q)\).
Geometric summation makes the left side the mean of \(\log m\) under the indicated harmonic weights.
At least half the weight lies at \(m\le(2z)^8\), giving total weight at most \(2(1+8\log(2z))\).
Squaring this bound at \(z=4A_*+1\) proves the stated logarithmic loss.

### Period grouping and recovery

Each order \(m\mid M\) occurs at exactly \(\varphi(m)\) frequencies, so \(\|U\|_1=d_0\).
In the inverse sum, \(j=(M/t)b\) runs through one order class as \(b\) runs through the units modulo \(t\), including \(j=0\bmod M\) for \(t=1\).
The common value is \(Y_{M/t}\) by gcd invariance, and the negative Fourier sign just permutes the primitive exponents.
Orthogonality gives the factor \(M\) in (11).
Inclusion and exclusion on the full grids gives \(c_t(x)=\sum_{b\mid(t,x)} b\mu(t/b)\).
Reduction uses only this integer identity and \(p\nmid M\).
The remaining \(t\) satisfy \(M/t\ge L+1\), so every allowed \(b\mid t\) has \(M/b\ge L+1\).
This gives \(s=L+1\), \(A_*\le d_0/(L+1)\), and a zero Fourier sum for every lift on the observed interval.
If \(L\ge M\) the lift is zero, which also handles empty support.

Each surviving entry of \(U-\widetilde F\) costs at least \(p\) in absolute value and gives one distinct base.
Writing \(C_0\) for a common constant in both lift bounds, one may take \(C_2=C_0+1/\log^2 2\).
The replicated cost divided by \(L+1\) bounds \(\sum_t|\widetilde u_t|\), so \(C_5\ge2C_0\) suffices for the strict bound \(p/2\) in the centered case.
The centered lift vanishes wherever \(U\) vanishes and has norm at most \(d_0\), yielding \(2d_0/p\).
For \(M=H_0>L\) in the example, \(U\) equals one except for \(1-p\) at zero.
For \(p>2\) the centered lift is identically one and the residual observation is the constant \(-p\).

### Normalization and the prime

The determinant for \(s\) distinct nonzero bases on \(s\) consecutive indices is a nonzero product of starting powers and pairwise differences.
Thus some \(V_j\ne0\) occurs by \(r\).
This suffices for the sentence about an index through \(r\) after (13).
The minimum defining \(a\) ranges over all positive indices with \(V_j\ne0\).
Vandermonde alone would not ensure that a minimizer occurs by \(r\).
For example, on the \(p\) bases \(2,\ldots,p+1\) prescribe the first \(p\) values to be \(0,\ldots,0,1\) and clear the rational coefficient denominators.
All weights are nonzero by uniqueness on the first \(p-1\) indices for any smaller support.
The recurrence gives \(V_{p+1}=(2+\cdots+(p+1))V_p\ne0\), so the minimum valuation is zero and first occurs after \(r=p\).
This tests only the inference from uniqueness.

Every nonzero observation has index divisible by \(h=p^a\).
Invariance under rotation by \(\zeta_h\) forces complete equal-weight orbits by uniqueness.
Each orbit has size \(h\) and distinct orbits have distinct \(h\)-th powers, so \(h\mid r\) and division by \(h\) leaves integer weights.
A global minimizer supplies a nonzero \(V'_j\) with \(p\nmid j\), with no upper bound on this witness needed.

For \(p\nmid l\), the order \(pl\) contributes \((p\mathbf1_{p\mid j}-1)c_l(j)\).
Orders \(p^i l\) with \(i\ge2\) contribute zero off multiples and \(p c_{p^{i-1}l}(j/p)\) on multiples.
This proves (14) including its minus sign.
At each of the first \(a\) divisions the sequence vanishes off multiples of \(p\), so stripping the powers of \(p\) kills the first sum throughout the current interval.
Successive floors give \(N'=\lfloor N/h\rfloor\) and the weights are \(a_{hm}\).
The totient ratio is at least \(h(1-1/p)\), also for \(h=1\).
Under (13), \(N/h\ge64p^Kr'\), hence \(N'\ge N/(2h)\), \(D'\le2D/h\le4xN'\) and \(p^Kr'\le N'/32\).

### The selected layer and local divisibility

For each \(p^i l\) with \(i\ge1\) the two adjacent charges together cost at most \((p^i+p^{i-1})\varphi(l)\), at most three times the degree cost of a nonzero integer weight.
The endpoint charges only decrease.
Averaging gives \(p^k L_k\le12xN'/K\le3N'/50<N'/16\).
For \(p\nmid j\) the two changing prime-power indicators at \(k,k+1\) give \(+p^k,-p^k\), respectively.
The mask \(1-\zeta_p^j\) kills the other indices and at most doubles the number of bases.
The count \(4r'+2L_k\le N'/(4p^k)\) is integral on the left and fits the available floor.
Uniqueness separates the torsion and nontorsion sums and gives (16).

At a prime above \(p\), rotation preserves the valuation and powering preserves its sign.
Thus the masked identity separates the two valuation parts even after collisions.
For \(W\) all collected coefficients are integers and all bases lie in \(\mathcal O\).
Projection onto a class \(A\) modulo roots of unity retains exactly \(W_A(j)-\sum_{C^p=A}W_C(pj)\) inside the mask.
Its coefficients are constant on full \(p\)-orbits by uniqueness.
Each orbit contributes zero off multiples of \(p\) and \(p\) times an integral local value on multiples.
A cycle of length \(b\) would make \(\lambda^{p^b-1}\) torsion.
Induction from the sources therefore gives \(W_A(j)\in p\mathcal O\) for every positive \(j\), including all predecessor evaluations at \(pj\).
In the residue field Frobenius fixes the integer coefficients and is injective.
Consequently \(\overline{W_j}=\overline{Y^+_j}^{\,p^{k-1}}=0\) forces \(Y^+_j\in\mathfrak m\), also for \(k=1\) or an empty collected sum.

For each negative valuation base \(\beta\), \(1/\beta\in\mathfrak m\).
The shift polynomial has constant term one and every higher coefficient in \(\mathfrak m\).
The observed integers minus \(Y^+\) put \(Y^-\) in \(\mathcal O\) through \(N'\), so the forward shifts give values in \(\mathfrak m\) through \(N'-s\) for \(s\) negative bases.
The empty part is zero.
Since \(s\le r'\) and \(\mathfrak m\cap\mathbb Z=p\mathbb Z\), this proves (17) even at a ramified prime.

### Constants in the contradiction

Stripping powers of \(p\) gives the divisibility of \(Y\) through \(L=N'-r'\), and \(\varphi(pl)=(p-1)\varphi(l)\) gives \(d_0\le D'\).
With \(L\ge N'/2\) we have \(d_0/L\le8x\) and \(\log(2+8x)\le4\log(2x)\).
Thus (10) gives at most \(64 C_2N'/C_3\) bases, at most \(N'/16\) if \(C_3\ge1024C_2\).
The final mask has at most \(2r'+N'/8\le3N'/16\le L\) bases.
Separation now forces \(V'_j=0\) for every positive \(j\) prime to \(p\), contradicting the global witness.

The binomial bounds in v32 give \(c_1 t\le\vartheta(t)\le c_2 t\) above an absolute threshold.
The upper bound follows by dyadic summation and the higher powers cost at most \(\sqrt t\log t\) in the lower bound.
Take \(C_3\ge1\) large enough that \(C_3\log^2 2\) reaches the threshold and choose \(C_4>\max(1,c_2/c_1)C_3\).
The difference of the endpoint sums is positive for every \(x\ge1\).
Since \(K\le201x\) and \(\log p\le(3+\log C_4/\log2)\log(2x)\), failure of (13) gives (2) with \(C=6+201(3+\log C_4/\log2)\).
This is uniform in the period, the integer weights and the field.
When \(D=0\), uniqueness already gives \(r>N\).

### Rational application and limits

The nonzero constant terms make division valid in the formal series ring over \(\mathbb C\).
The operator \(-z\,d/dz\) preserves the congruence order and a root \(y\) contributes \(z/(y-z)\) after logarithmic differentiation with this sign.
Consequently \(\sum_y w_y y^{-j}=0\) through \(N\).
Cyclotomic irreducibility makes the weights constant on each primitive class and inversion permutes that class.
Moving its contribution gives precisely \(a_m=-w_\zeta\).
The remaining distinct bases are nonzero algebraic nontorsion numbers with nonzero integer weights after deletion of zeros.
For \(D\le HN\), (2) gives the lower bound \(\eta_H N\) in (3), where \(\eta_H=\exp(-C(1+H)\log(2(1+H)))\).

If all nontorsion differences vanish, any nontorsion root of \(B\) would also occur in \(A\), violating coprimality.
The nontorsion multiplicities in \(A\) therefore equal those in \(Q\).
Write \(A=\alpha Q A_0\) and \(B=\beta B_0\).
The indicated products are primitive over \(\mathbb Z\), so their rational scalar factors are integers.
The constant coefficients of monic cyclotomic factors have modulus one, giving \(|\alpha|=|c|\,|\beta|\).
Joint content one forces \(|\beta|=1\).
The full root formula gives \(m(A)=\log|c|+m(Q)=m(P)\) and \(m(B)=0\), including empty products.
For (5) take \(c_\delta=\min(1/2,\delta\eta_{2/\delta}/2)\).
Then \(D\le d+\deg A+\deg B\le2d\le2N/\delta\), and the number of possible nontorsion weights is at most \(c_\delta d<\eta_{2/\delta}N\).
This also gives the primitive purely cyclotomic case.

In the last example the product error is \(2z^{2s}\), the torsion degree is \(s\), and the two simple root sets of moduli \(2^{-1/s}\) and \(3^{-1/s}\) give \(2s\) distinct nontorsion weights.
The proof uses integer coefficients for the local reduction.
It leaves arbitrary complex weights open and supplies no small denominator for a general irreducible nontorsion input, which already has \(d\) distinct roots.

### Source scope

I checked the cited sections against the selected decisions in C1004 v22, v31 and v32.
The prime-power calculation is linear in the weights, and the graph argument uses only the nontorsion classes.
The older rank bounds and the conditional estimate in v32 play no role in the deduction.
I used the local source records for BGH21 v5, pp. 2–4, for the valuation convention, Bel17, pp. 3 and 6–7, for cyclotomic factorization and irreducibility, Hun74, Lemma III.6.11, pp. 162–163, for content, and Den09 v1, Section 1, for the total measure.
The local ring at a prime over \(p\) suffices regardless of valuation scaling.
The height qualification in Den09 concerns a different normalization.
I checked the cited statements and their applicability through those records without reauditing the original publications.

The upper bound for the Euler product in the lift is a classical Mertens estimate.
The calculation above verifies it directly.
I found no specific source locator for that estimate in the cited sections.
Its bibliographic attribution remains for the main agent to check within the source rules.
There is no unresolved mathematical reliance on the product theorem.

### Confirmation of the two revisions

At 2026-12-31T03:30 UTC I checked the revised C1004 v34 with full SHA-256 `E2DA628243F9E20D755528ECC7645C773C67677B344AF83AF63011DE4F592BD3`.
Reversing exactly the two supplied replacements once each in memory reproduced the original full SHA-256 `297DC9A72324C14463863A9CFC1337B35A170B67F7B3B8CE165D079218B73A80`.
The [revised normalization](../../claims/Yin_C_G1004_v34.md#prime) now separates the existence of a nonzero value among the first \(r\) terms from the minimum over all positive indices with nonzero values.
This resolves the wording concern because the final contradiction applies at every positive index prime to \(p\).

I checked the [new comparison in the lift](../../claims/Yin_C_G1004_v34.md#lift) against the [For23 source note](../literature/For23/readme.md#primes) and the rendered Spring 2023 lecture notes, §1.7.1, pp. 5–6.
Writing \(X\) for Ford's argument, the display on p. 6 gives \(X\prod_{q\le\sqrt X}(1-1/q)\sim 2e^{-\gamma}X/\log X\) over primes.
Setting \(X=x^2\) and dividing by \(X\) gives \(\prod_{q\le x}(1-1/q)\sim e^{-\gamma}/\log x\).
The factors are positive, so taking the reciprocal and squaring gives an upper bound of order \(\log^2(2x)\) for \(x\ge2\) after enlarging the constant on a bounded interval.
At \(x=4A_*+1\) this gives the stated \(O(\log^2(2+A_*))\) bound.
This comparison resolves the attribution question.
The direct proof remains complete on its own and the independent finding above applies to the revised digest at the same scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1004 v34 rank and rational conclusions](../../claims/Yin_C_G1004_v34.md#statement) | I checked all hypotheses, the uniformity of (2) and the alternatives and implications in (3) through (5). |
| [Finding](#finding) | [C1004 v34 context](../../claims/Yin_C_G1004_v34.md#origin) | I distinguished the stated motivation and method credits from mathematical premises. |
| [Finding](#finding) | [C1004 v34 support](../../claims/Yin_C_G1004_v34.md#spaces) | I checked the layer differences and the minimum support induction in both coefficient groups. |
| [Finding](#finding) | [C1004 v34 integer lift](../../claims/Yin_C_G1004_v34.md#lift) | I checked every branch ratio, the prime product and the absolute cost before cancellation. |
| [Finding](#finding) | [C1004 v34 periodic recovery](../../claims/Yin_C_G1004_v34.md#visible) | I checked inverse grouping, the cutoff, both frequency bounds and the centered example. |
| [Finding](#finding) | [C1004 v34 prime normalization](../../claims/Yin_C_G1004_v34.md#prime) | I checked existence, the global minimum, orbit collapse and (12) through (15). |
| [Finding](#finding) | [C1004 v34 local argument](../../claims/Yin_C_G1004_v34.md#divisibility) | I checked the layer budget, masked separation, class induction, Frobenius and negative valuations. |
| [Finding](#finding) | [C1004 v34 contradiction](../../claims/Yin_C_G1004_v34.md#conclusion) | I checked divisibility after stripping powers, the rank budget and extension to every coprime index. |
| [Finding](#finding) | [C1004 v34 polynomial deduction](../../claims/Yin_C_G1004_v34.md#rational) | I checked the signs, contents, leading coefficient and a sufficient choice of the constant in (5). |
| [Finding](#finding) | [C1004 v34 boundary](../../claims/Yin_C_G1004_v34.md#limits) | I checked the linear example and the limits on coefficient and root assumptions. |
| [Finding](#finding) | [C1004 v22 Ramanujan sums](../../claims/Yin_C_G1004_v22.md#sums) | I checked the divisor formula, coprime invariance and prime-power values. |
| [Finding](#finding) | [C1004 v31 additive support](../../claims/Yin_C_G1004_v31.md#support) | I checked the specialization to divisibility indicators, including residue values. |
| [Finding](#finding) | [C1004 v31 uniqueness](../../claims/Yin_C_G1004_v31.md#rank) | I checked the determinant on consecutive indices and the gcd classes for Fourier inversion. |
| [Finding](#finding) | [C1004 v31 signed derivative](../../claims/Yin_C_G1004_v31.md#integral) | I checked the prefix identity with the multiplicities of all three polynomials. |
| [Finding](#finding) | [C1004 v31 period example](../../claims/Yin_C_G1004_v31.md#limits) | I checked the polynomial congruence and distinct roots used in the example. |
| [Finding](#finding) | [C1004 v32 earlier layer method](../../claims/Yin_C_G1004_v32.md#statement) | I checked the scope of the comparison and the distinction between nonnegative and signed weights. |
| [Finding](#finding) | [C1004 v32 prime interval](../../claims/Yin_C_G1004_v32.md#growth) | I checked the elementary binomial estimates needed for the two endpoints of (12). |
| [Finding](#finding) | [C1004 v32 adjacent valuations](../../claims/Yin_C_G1004_v32.md#layers) | I checked both changing indicators and the extension to signed coefficients. |
| [Finding](#finding) | [C1004 v32 class projection](../../claims/Yin_C_G1004_v32.md#orbits) | I checked acyclicity and stability of each class under rotation in the masked identity. |
| [Finding](#finding) | [BGH21 prime ideal valuation](../literature/BGH21/Yin_U001.md#normalization) | I checked the local sign convention and the residue characteristic used in (17). |
| [Finding](#finding) | [Bel17 cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the integral monic factors and irreducibility over the rationals for every order. |
| [Finding](#finding) | [Hun74 content lemma](../literature/Hun74/readme.md#primitive-products) | I checked primitivity of the extracted products over the integers. |
| [Finding](#finding) | [Den09 total measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, leading coefficient, multiplicities and unit-circle roots in (4). |
