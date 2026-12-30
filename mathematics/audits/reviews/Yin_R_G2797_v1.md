---
author: Yin
---

# Independent review of equality among disjoint signed sums of powers

<a id="finding"></a>
## The rate with distinct labels and the size of the target set

At 2026-12-30T00:32 UTC I found the full statement and argument of [C990 v1](../../claims/Yin_C_G0990_v1.md#statement) valid at SHA-256 `2BFDD9EA6D8AE9429440F2C6EE5DBE0E53D4907C748E84D609E162DED9BCF685`.
I worked as an isolated Codex reviewer for Sheng Yin and took no part in developing or repairing the proof.
I formed and reported my initial findings from the fixed candidate and the relevant mathematical passages before consulting earlier assessments, reviews, source evidence or the cited question in the strategy.
I received no development dialogue or author defense.
The origin links identify the question about prescribed lengths and the broader objective.
I did not verify the personal history of the proposal.
This intermediate result neither asserts existence of shrinking records nor establishes the lower bound with positive signs alone.

### Critical moment and simultaneous equality

Along the stated sequence, strict decrease of the degree minimum rules out a zero root and any factor of lower degree with positive measure at most \(\mu\).
Since \(\mu<\log 2\) eventually, the leading and constant coefficients have absolute value one, and additivity of logarithmic measure now forces irreducibility.
Smyth's threshold gives reciprocity on this tail.
The monic irreducible polynomial identifies the order additively with the integer power basis, so character orthogonality imposes the actual equations between the sums.

At each fixed polynomial, concatenation of two zero residues gives another zero residue by multiplying the second by the appropriate power of \(X\).
This makes \(\log Z_n(\mu)\) superadditive after undoing the factor \(e^{-n\mu}\) from the probability normalization.
Consequently \(0\le \log Z_n(\mu)\le n p_P(\mu)=o(a)\) for every choice of \(n\), using the accepted theorem of C933 v136.
The fixed-input limits in its proof require no common length threshold along the sequence.
Each cosine has nonnegative Fourier coefficients, so the constant coefficient of \(G_n^j\) is nonnegative for every integer \(j\ge0\).
Absolute convergence at each finite \(n\) gives \(\int e^{\mu |G_n|}\le 2Z_n(\mu)\).
Maximizing \(b\log y-ay\) on \(0<y\le1\) gives \(-aF(b/a)\), proving (4) also for real exponents and at the transition \(b/a\to1\).

For fixed \(r\ge2\) and fixed positive limiting ratios, the equation for \(s\) has exactly one solution above \(\min_i\lambda_i\).
On the torus of tuples summing to zero, deleting any coordinate leaves product Haar probability by translation and inversion of one free coordinate.
The products omitting index \(j\) have weights \(1-p_j\) summing to one, and their total weight at coordinate \(i\) is \(p_i>0\).
Thus Hölder gives the claimed cost from (4) with \(b=L_i/p_i\), even if some omission weights vanish.
When the stated balance inequality holds, all \(\lambda_i\le \sum_j\lambda_j/(r-1)\), so substitution gives the claimed \(s\), cost and common interval fraction, including equality at the boundary.

### The signed sum over injections

For a fixed label assignment the signed sum over its stabilizing permutations vanishes if two slots agree, by pairing permutations using a transposition of those slots.
Assignments with pairwise distinct labels contribute just the identity term.
Choosing the cycle through a designated slot gives \((|T|-1)!\) cycles with sign \((-1)^{|T|-1}\) and leaves the independent permutation sum on the complement, as in (6).

After division by \(\prod_{b\in H} n\max(\delta,|u_b|)\), the singleton coefficient has modulus at most one.
For cycles of size \(j+1\) the total absolute coefficient is bounded by \(\delta^{-1}(K/(n\delta))^j\).
Using the inductive bound \((1+\rho)^{|H|-1}\) on all smaller quotients gives the upper estimate.
For the lower estimate every singleton mean is at least \(\delta\).
Starting at \(R(\varnothing)=1\), the inductive ratio bound on smaller sets gives a factor at most \(2/(n\delta)\) for each of the \(j\) further deletions relative to the singleton complement.
Summing the larger cycles therefore costs at most the fraction \(\rho\) of the positive singleton contribution.
Since \(\rho=O_\delta(K/n)\to0\), this proves positivity and the ratio bound for every choice of the next slot.
The two products \((1\pm\rho)^K\) have logarithms of order \(O_\delta(K^2/n)\), uniformly over all the functions.

### Sign and volume of the lower estimate

The signs average to cosines for each fixed injection and the original label law supplies exactly \(n^{-K}\).
Here \(K=O(a)\), \(K/n=O(\mu)\) and \(K^2/n=o(a)\).
Where all means have modulus at least \(\delta\), reversing the functions in each group of negative mean multiplies the product by \((-1)^{L_i}=1\) for each such group.
The complementary region has absolute integral at most \(\exp((\min_i\lambda_i)\log(\delta)a+o(a))\), since a whole group falls below the threshold and Haar mass is one.
The chosen fixed \(\delta\) makes the coefficient of \(a\) strictly smaller than \(-C\).

Every \(m_i\) is comparable to \(n\), and \(d\log(2n)=o(a)\) ensures \(m_i\ge d\) eventually.
For \(m=m_i\) the first \(d\) columns of \(V\) are the identity, so the radius \(1/4\) ellipsoid projects injectively.
Evaluation at the distinct roots and the product of the squared row lengths give
\[
 |\operatorname{disc}P|\det(VV^{\mathsf T})\le m^d e^{2(m-1)\mu}.
\]
The nonzero integer discriminant and the inscribed cube of side \(1/(2\sqrt d)\) in the transformed ball bound the negative log volume above by \(m\mu+O(d\log(2n))\).
The shortest prefix lies in every other prefix, so the negative sum of the free representatives has phase vector before multiplication by \(2\pi\) of norm at most \((r-1)/4\) on that prefix.
The total cosine defect is bounded in terms of \(r\), giving all \(u_i=\theta_i+O_r(1/n)\) after rounding.

Every positive omission weight is supported at the minimum \(\theta_i=\min(1,s)\), including when all fractions are one.
Consequently the free coordinates cost \(\sum_i p_i\theta_i\) in units of \(a\).
The means contribute \(\sum_i\lambda_i\log\theta_i\) in the same units, and \(p_i F(\lambda_i/p_i)=p_i\theta_i-\lambda_i\log\theta_i\) in both branches.
The positive region therefore supplies \(\exp(-Ca-o(a))\) despite the exceptional region.
Event inclusion and the upper estimate give all three limits in (1).
Since \(K/n\to0\), the log probability of distinct labels has magnitude \(O(K^2/n)=o(a)\), which verifies the conditional rate.

### Equal lengths

Orthogonality and the supremum bound on \(D_B\) give \(\|D_B\|_{t'}\le b^{1/t}\) for \(1<t\le2\).
Fourier inversion, Hölder and (4) with moment exponent \(Lt\) prove (7) with an error independent of the target set and its size.
Taking the largest \(j\) masses bounds \(q_j\) by their mean, and independence gives the sum of their \(r\)-th powers as an upper bound for any \(j\) targets.
The exponent \(r(1/t-1)>-1\) at each fixed \(1<t<t_0\) gives the displayed \(H(t)\) uniformly up to the allowed cardinality.
At \(t_0\) the power of the cardinality disappears and \(H(t_0)=-C\).
The identity \(F(u)-uF'(u)=\min(1,u)\) holds also at \(u=1\), so \(H'(t_0^-)=r\eta/t_0^2>0\), including \(r=2\).
A fixed \(t\) just below \(t_0\) makes the loss positive and dependent only on \(r,\lambda,\eta\).
This proves (2) for every fixed \(0<\eta<\theta\) and every indicated set, with the empty case immediate.

In the shorter interval each embedding radius \(R=L\max(1,|\sigma\alpha|)^m\) needs at most \(4R+2\le8R\) cells per real coordinate.
The cell width \(1/2\) bounds the difference of two values in one cell by \(1/2\) at real places and by \(1/\sqrt2\) at complex places.
Their difference has integral norm, forcing equality.
Counting each complex place twice gives the stated upper bound with \(d\log(8L)=o(a)\).
All outcomes restricted by \(W\) use this set.
Any subsequence with a fixed deficit in its logarithmic size would contradict (1) by (2), proving (3).
Applying (2) to the singleton zero also verifies the exclusion claim.

### Sources and limits

I found the recorded sources sufficient for these uses.
I checked the selected proved decisions and matched the mathematical bodies before assessment history, with LF line endings, to the digests in the reviews listed below.
I used Smy08, arXiv:math/0701397v2, Section 1 for the total natural logarithm without degree division and Smy71, printed p. 169 for the strict multiplicative threshold on a nonzero algebraic integer other than one.
I used the retained source inspections without reopening the originals or auditing their proofs.
I relied on the accepted critical pressure result at its reviewed scope and did not repeat the underlying recovery arguments.
The shorter intervals in C987 v5 and the character sums in v6 are comparisons only.
I did not audit the other conclusions of those Claims or assess completion of Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0990_v1.md#origin) | Question, comparison with shorter intervals and possible signs of the integrand. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0990_v1.md#statement) | Every indicated sequence and choice of fixed ratios, (1)–(3), conditioning, balance and exclusion of zero. |
| [Finding](#finding) | [Upper bound](../../claims/Yin_C_G0990_v1.md#upper) | Critical moment (4), power basis, Haar law and all omission weights. |
| [Finding](#finding) | [Injections](../../claims/Yin_C_G0990_v1.md#injections) | Arbitrary slot functions into \([-1,1]\), signed cycle recurrence (6) and both uniform estimates (5). |
| [Finding](#finding) | [Lower bound](../../claims/Yin_C_G0990_v1.md#lower) | Signs, exceptional integral, unequal prefixes, volume, rounding and the cost identity. |
| [Finding](#finding) | [Common values](../../claims/Yin_C_G0990_v1.md#targets) | Equal lengths, uniform estimate (7), derivative, cardinality and open limits. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the origin only. |
| [Finding](#finding) | [Original objective](../../tasks/Yin_T_G0002_v1.md#contract) | Scope and total measure convention only. |
| [Finding](#finding) | [Disjoint representations](../../strategies/Yin_S_G0067.md#disjoint) | The signed question at fixed lengths as stated on 30 December 2026. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Degree minimum, strict decrease, irreducibility and reciprocity on the shrinking tail. |
| [Finding](#finding) | [Record application](../../claims/Yin_C_G0987_v1.md#records) | Power columns, length hypotheses and ellipsoid measure for every chosen prefix. |
| [Finding](#finding) | [Total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Natural logarithms and conjugate multiplicities. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict threshold used for the record reduction. |
| [Finding](#finding) | [Critical pressure](../../claims/Yin_C_G0933_v136.md#statement) | Arbitrary monic inputs including neutral roots, finite lengths at the critical intensity. |
| [Finding](#finding) | [Pressure limits](../../claims/Yin_C_G0933_v136.md#limits) | Order of the two limits at a fixed polynomial. |
| [Finding](#finding) | [Length supremum](../../claims/Yin_C_G0933_v90.md#elementary) | Concatenation and exponential normalization alone. |
| [Finding](#finding) | [Finite volume](../../claims/Yin_C_G0986_v2.md#growth) | Upper estimate in (1) for the Gram determinant at each prefix. |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | Equation (2) at all distinct roots. |
| [Finding](#finding) | [Embedding cells](../../claims/Yin_C_G0933_v88.md#cells) | Cell size, multiplicity and separation applied to signed sums. |
| [Finding](#finding) | [Norm separation](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Underlying integer norm argument in real and complex coordinates. |
| [Finding](#finding) | [Shorter intervals](../../claims/Yin_C_G0987_v5.md#even) | Even powers and shorter intervals in (4) for comparison. |
| [Finding](#finding) | [Fourier comparison](../../claims/Yin_C_G0987_v6.md#fourier) | Supremum and second moment of a target sum in (6). |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Coverage of C933 v35 on strict records. |
| [Finding](#finding) | [R2035](Yin_R_G2035_v1.md#finding) | Coverage of the row support bound in C933 v88. |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | Elementary normalization in C933 v90 only. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | C933 v136, pressure identity, unrestricted hypotheses and fixed-input limits. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | C933 v136, finite-length implication and order of limits. |
| [Finding](#finding) | [R2720](Yin_R_G2720_v1.md#finding) | Coverage of the upper volume estimate in C986 v2. |
| [Finding](#finding) | [R2748](Yin_R_G2748_v1.md#finding) | C987 v1, record specialization and uniform determinant estimate. |
| [Finding](#finding) | [R2766](Yin_R_G2766_v1.md#finding) | Scope of the even-length comparison in C987 v5. |
| [Finding](#finding) | [R2768](Yin_R_G2768_v1.md#finding) | Scope of the character-sum comparison in C987 v6. |
