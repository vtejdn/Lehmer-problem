---
author: Yin
---

# Independent review of disjoint equal sums near full occupancy

<a id="finding"></a>
## Probability at the prescribed size

On 2026-12-30T02:11 UTC I found the full argument of [G0990 v10](../../claims/Yin_C_G0990_v10.md#statement) valid at the stated scope, including the asymptotic consequence and both comparisons of rates.
I checked the proposed text with SHA-256 `A2291B94428803FD792339D22E4B17860798DF6CA4C88D8028392C948434D699`.
I was an isolated reviewing agent for Yin and took no part in developing the proof.
I formed and reported my initial findings from the fixed text before consulting the earlier assessments or any review conclusions.
I then checked the cited arguments, their selected status and the source evidence below.
I used no development discussion or prior review as evidence.

### Obtaining a size near the target

For each fixed integer \(r\ge2\) the denominator \((n)_{rj}/(j!)^r\) counts the ordered disjoint tuples, including the unique empty tuple.
The proof of (1) allows repetitions of weights and arbitrary changes of the abelian group.
In the terminal family of \(m\) blocks, the word classes of v2 number at most \((K')^{r-1}\), since the total augmented weight determines the last class sum from the others.
An off-diagonal nonzero entry within a class would give the forbidden collections by balancing incoming and outgoing weights, including their integer cardinality coordinates.
Thus each diagonal restriction of \((I-T)^{\otimes m}\) to one class is an identity of size at most \((r-1)^m\), since \(I-T\) has kernel the constants.
Counting the \(r^m\) words recovers the stated rank bound, also for \(m=0\).

Each of the \(r\) parts has at most \(s\) positions and leaves at least \(s\) positions available for padding.
Padding at each cardinality gives \(K'\le((m+1)K)^r\), whence \(m=O_r(H)\) by \(\log(m+1)=o(m)\) as \(m\to\infty\).
Writing \(y-j=y-b\lfloor y/b\rfloor+bm/r\) gives the strict upper bound \(b+bm/r\) for the deficit.
For each fixed assignment of labels with admissible sizes the permutation law is uniform.
Even though a successful assignment can depend on the ordering, the union bound gives some assignment with probability at least \((r+1)^{-q}\), as needed for (2).
For \(q=0\) the empty assignment works.

### Centering and interpolation

For \(n\ge(r+1)s\) and \(H=o(s)\), the chosen \(b\) tends to infinity and \(bH/k\le\sqrt{H/k}\).
Thus (2) supplies \(j_*\sim k\) in each half with cost \(o(k)\).
With \(u=k/(v-rk)\) the normalized weights of each of the \(r\) labels and of the unused label are \(k/v\) and \(1-rk/v\), respectively.
For \(j\sim k\), \(v-rj\ge k/2\) eventually, so \(\log(v/(v-rj))=O_r(1)\) even for unbounded \(n/s\).
Integrating the logarithm in the falling factorial gives the two displayed terms in v10 with the stated error.
The second term is \(O_r(|j-k|)\) by the mean value theorem near ratio one, proving (4).

In the identity of v9 each ordered tuple has \(r^{v-rj}\) preimages and the advancing entries contribute \((ru)^{rj}e^{\mathrm i jx}\).
The closest phase to zero among \(x/r+2\pi a/r\) modulo \(2\pi\) is attained at \(a=0\) for \(|x|\le\pi\), allowing ties at the endpoints.
Hence the normalized tensor norm gives the first bound of (5) for every \(u>0\).
Using \(uv/(1+ru)^2=k(1-rk/v)\) gives the final bound with \(\gamma_r=1/(r(r+1)\pi^2)\) eventually.
This avoids the restriction \(ru\le1\) in the last estimate of v9.

The inverse integral is real on the real axis, interpolates the coefficients and can be differentiated at every finite order on the bounded integration interval.
The derivative of order \(a\ge1\) has magnitude at most \((D\sqrt{a/k})^a\) with \(D=(2e\gamma_r)^{-1/2}\).
Suppose that \(a=\lfloor\eta k/2\rfloor\) distinct nodes in the window have coefficients at most \(e^{-\xi k}\).
Eventually \(j_*\) lies in the same window and differs from these nodes by (4).
Integer spacing bounds the Lagrange polynomial at \(j_*\) by \(e^{-\xi k}(4\eta k)^{a-1}/(a-1)!\).
The Rolle argument in v9 bounds the remainder by \((2\eta k)^a(D\sqrt{a/k})^a/a!\).
Since \(a-1\ge\eta k/4\) eventually, choosing \(\eta<1/4\) with \(\eta\log(16e)\le\xi\) and \(4eD\sqrt\eta\le1/2\) bounds these by \(e^{-\xi k/2}\) and \(2^{-a}\).
This contradicts (4) for fixed \(\xi,\eta>0\).
Reflection permutes the integer nodes of the window even for odd \(s\).
There are more than \(2a\) such nodes, so some complementary pair avoids both exceptional sets.
Intersecting the componentwise unions with each half recovers both original tuples.
The full weighted count of all assignments is \((1+ru)^n\), so the lost factor is at most \(1+2r\) even for odd \(n\).
Letting \(\xi\) be arbitrarily small proves (3).
Failures of (6) at unbounded \(s/H\) would give a sequence violating (3), so \(A_r\) is uniform.

### Reaching the prescribed size

Uniform two-stage sampling follows from permutation invariance, and conditioning on the first tuple justifies the minimum in (7), also for \(j=0,s\).
Padding by \(j\) of the \(rj\) removed positions preserves the upper bound \(H\), and \(h\) stays fixed.
At each step with \(k>h\), the floor in \(b\) leaves \(k/(16B_rH)\le b\le k/(8B_rH)\).
Thus (2) costs at most \(8c_r B_rH\) in negative log probability and leaves between \(k/2\) and \(5k/8\) to sample.
The uniform geometric decrease bounds the number of steps on every branch, and crossing \(h\) leaves more than \(h/2\).
If no step is needed then \(k=s\), so (8) holds in either case.

At that point \(k\ge8l\), and writing \(k=l\lfloor k/l\rfloor+t\) gives \(c=l+t\) with \(0\le t<l\).
There are at least \((r+1)c\) positions outside the blocks, so padding bounds the number of block sums for every ordering.
Applying (6) there and averaging over permutations gives \(F_{bl}(X)\ge e^{-l}\).
Since \(h\ge k\ge c\), every residual instance meets (6) with size \(c\), and the combined cost is at most \(l+c<6AH\).
Together these bounds give (1) with \(D_r=32A\).
The premise ensures \(h>0\) wherever the logarithm is used.
When \(H=o(s)\) and \(h\ge D_rH\), the bound on \(-\log F_s(V)\) divided by \(s\) tends to zero by \((H/s)(1+\log(s/H))\to0\) and \(h\ge H\).
Fixed positive unused fractions satisfy the required lower bound on \(h\) eventually.

### Sharpness and scope of the inputs

The omitted weight differs from the total by \(r\) times a common sum.
For the basis vectors, reduction modulo \(r\) forces omission of all \(m\) exceptional positions, and \(n-m\ge s\) permits every subset sum.
The uniform omitted set gives probability zero for \(h<m\) and \((h)_m/(n)_m\le(h/n)^m\) otherwise.
For \(1\le m\le s\) and \(D_rH\le h\le s\), \(m\) is comparable to \(H\) and \(\log(1+rs/h)\) to \(1+\log(s/h)\) for fixed \(r\).
In the finite group example, at least \(s\) copies of zero allow every group element as a sum, so there are exactly \(K\) sums.
Equal multiplicities make the \(r\) sums with replacement independent and uniform.
Dividing their equality probability by the probability of distinct draws gives the claimed upper bound since the collision probability is \(O_r(s^2/n)\), even when \(K^{1-r}\) is very small.
The cost in v8 (3) and its use in (7) retain the coefficient \(r-1\) when the additive block error is sublinear.
The unspecified constant in (1) cannot supply that coefficient.

The selected decisions for v2, v8 and v9 all record proved status.
I checked the needed rank, Fourier and interpolation steps directly.
The recorded NIST DLMF 1.2.8 formulas (3.3.1)–(3.3.2) apply to the distinct real nodes here, with the remainder proved locally.
I used the recorded source inspection and did not recheck the original publication.
The sunflower bound enters the earlier nearby-size estimate for \(r\ge3\) through v8, while the rank argument supplies that estimate here for every \(r\ge2\).
I found no unresolved premise or attribution issue for this proof.
I did not audit the sunflower proof, the applications to powers, the development history or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0990_v10.md#origin) | Opening summary, replacement of the earlier nearby-size argument and the two uses of blocks. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0990_v10.md#statement) | All finite parameters, group and weight choices, normalization, uniform constants, (1) and the sequence consequences. |
| [Finding](#finding) | [Blocks](../../claims/Yin_C_G0990_v10.md#blocks) | All allowed real targets, block sizes and subsets, terminal rank, padding and random assignments in (2). |
| [Finding](#finding) | [Density](../../claims/Yin_C_G0990_v10.md#density) | Both halves, uniform errors, arbitrary positive tilt in the norm, interpolation, parity and (3) through (6). |
| [Finding](#finding) | [Extension](../../claims/Yin_C_G0990_v10.md#extension) | Conditional sampling, preservation of both bounds, floors, iteration and (7)–(8). |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0990_v10.md#compression) | Block and residual sizes, padding, averaging, two uses of (6) and final constants. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0990_v10.md#limits) | Congruence, zero slack, both examples, threshold and rate comparisons. |
| [Finding](#finding) | [v2 notation](../../claims/Yin_C_G0990_v2.md#statement) | Ordered nonempty configurations and retention parameter only. |
| [Finding](#finding) | [v2 directed test](../../claims/Yin_C_G0990_v2.md#cycle) | Arbitrary group, cardinality coordinate, balance and rank with retention one. |
| [Finding](#finding) | [v9 origin](../../claims/Yin_C_G0990_v9.md#origin) | Earlier use of the random partition and the two complementary sizes. |
| [Finding](#finding) | [v9 group estimate](../../claims/Yin_C_G0990_v9.md#group) | Comparison of the earlier sparse regime, block input and tilt with (4). |
| [Finding](#finding) | [v9 Fourier estimate](../../claims/Yin_C_G0990_v9.md#cycle) | Identity (6) and the tensor norm before the final restriction on the tilt. |
| [Finding](#finding) | [v9 interpolation](../../claims/Yin_C_G0990_v9.md#interpolation) | Derivative estimate (7), distinct nodes, remainder, reflection and union through the weighted count. |
| [Finding](#finding) | [Lagrange formula](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | Recorded DLMF statement for distinct nodes and applicability of the product basis. |
| [Finding](#finding) | [v8 parameters](../../claims/Yin_C_G0990_v8.md#statement) | Scales and fixed parameters in the rate comparison only. |
| [Finding](#finding) | [v8 blocks](../../claims/Yin_C_G0990_v8.md#blocks) | Role of the sunflower input and the coefficient of the logarithm in (3). |
| [Finding](#finding) | [Sunflower statement](../literature/Ope26ad/Yin_U001.md#ope26ad-u001) | Recorded fixed-petal statement for comparison with the earlier method only. |
| [Finding](#finding) | [v8 first count](../../claims/Yin_C_G0990_v8.md#selection) | How the coefficient and sublinear block cost enter (7) for powers. |
