---
author: Yin
---

# Simultaneous height, returns and the arithmetic examples in C926 v51

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T20:53 UTC I found [C926 v51](../../claims/Yin_C_G0926_v51.md#statement) supported in full at its stated scope.
This covers (B), the strict return test, the trace and delay bounds, the implication from (A), the limit (6), and Theorems 2–4 including the uniform estimates and the qualifications on their inputs.
Assertion (A) remains open.
The examples establish neither its negation on strict integer records nor either alternative of the unrestricted Lehmer problem.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, development discussion or author defense.
I received the task constraints, fixed path and expected digest and verified SHA-256 `BCD18F65D25E3C061A23343BA23BE9FF2F6605D55665B86B600E550A7A68F095` before opening the claim.
The input was the entire working file, 796 lines and 48,629 bytes, before any assessment append.
I read the applicable rules and task scope, then the candidate, its necessary mathematical inputs and the relevant source statements.
The candidate itself cites prior reviews.
I formed my first findings from the mathematics before reading prior project verdicts, then checked the applicable decisions, findings, relationships and bindings.
There was no local `mathematics/erratum.md`.
This finding makes no Claim or Task decision.

### The positive map and simultaneous height

Expanding the two squares in (1) cancels the cross terms.
In (7) the resolvent series converges for every strict spectral margin and gives defect \(I\) with first term \(I/\lambda\).
Conversely, strictness and \(G\succ0\) allow \(0<a<\lambda\) dominating the largest eigenvalue of \(G^{-1/2}\Psi(G)G^{-1/2}\).
Iterating the order bounds for the two Hermitian components of an eigenmatrix bounds its full complex orbit by \(O(a^j)\).
Thus (7) tests the whole space, including when the spectral radius is zero.

Applying the test to the adjoint controls the sum of the two squared norms in the same \(G\).
Cauchy–Schwarz gives the bound \(\sqrt{2\lambda}\) for \(C_w\) and vanishing of \(D\) gives \(\sqrt\lambda\) on a subspace of codimension \(r\).
Any \(r+1\) orthonormal right singular vectors with larger singular values would span a space meeting that kernel nontrivially, an impossibility.
If \(k\) eigenvalues have modulus greater than one, triangularization gives their product as an eigenvalue of \(\wedge^k C_w\), with multiplicities counted.
In \(G\)-orthonormal singular bases the exterior norm is the product of the corresponding largest singular values.
The empty product and the inequality \(\log^+(2\lambda)\le\log 2+\log^+\lambda\) give (8) even below \(\lambda=1\).

The rank bounds the degree in \(w\) by multilinearity.
For each \(w\) the monic \(z\)-slice has nonnegative logarithmic mean, so the bounded positive part also bounds the integral of the negative part uniformly.
Tonelli applied to each part justifies both orders.
An identically zero \(w\)-slice requires \(\chi_A(z)=0\), a finite exception.
The estimate at both signs costs at most \(\log2\) per linear factor of each nonzero slice, including degree zero at no cost.
The pair logarithm itself lies above \(\log|\chi_A|\) and is bounded above.
Combining with (8) costs \(3r\log2/2\), and continuity of \(\log^+\) down to zero permits the limit.
The nonzero difference costs at most another \(\log2\).
The equal scalar matrices give equality with \(r=0\) and require the coefficient \(d/2\).

### Return criterion, words and columns

Column stacking gives \(\rho(T)=\rho(M)^2\), settling \(r=0\).
For \(r>0\), the strict test on \(T\) makes \(R\) positive with \(R(I)\succeq I/\lambda\).
The product \(CRJ\) gives the coefficients \(\lambda^{-j-1}\), and (9) is uniquely solvable on the full \(d^2\)-dimensional space.
The resulting map acts on the \(r^2\)-dimensional matrix space.
A solution of \(\lambda X-\Phi(X)=I\) with \(X\succ0\) first gives the strict test on \(T\).
Compression then gives \(Y=C(X)\succ0\) with defect \(C(R(I))\succ0\) by the full rank of \(V\).
Conversely the two positive inverses give \(Y\succeq0\), \(X\succeq I/\lambda\) and \(C(X)=Y\), hence the required defect \(I\).
Neither implication substitutes a nonstrict spectral test.

The diagonal coefficients on \(E_{ij}\) sum to \(|\operatorname{tr}W|^2\).
Ordered choices give the factors \(2^{-k}\) and one respectively, with two mixed terms in (10).
The trace bound uses dimension \(d^2\).
For positive radius the Cesàro mean of the squared peripheral sum tends to the sum of squared multiplicities because the distinct phase ratios have vanishing averages.
The lower moduli contribute \(o(1)\) after normalization.
Thus the trace has the claimed root limsup, which with the upper bound gives the supremum in (3).
At spectral radius zero every power trace vanishes.
Repetition of one word incurs no probability factor in the \(M,D\) expansion.
Moving the last \(V^*\) across the remaining rectangular factor preserves all nonzero eigenvalues and yields precisely \(K_{j_s}\cdots K_{j_1}\).
This gives (4), also when the product has radius zero.
Equality in a lower test by itself excludes only a strict upper threshold.
For the diagonal example \(D^2\) has trace zero and \(\rho(K_0)^2=4\).

The full powered list follows by triangularization even with collisions.
Away from a chain end both actions shift by one in the concatenated positions.
Only end columns can contribute to \(D\), so the rank bound and the vanishing of the interior columns of \(V^*\) hold in every order.
For an end \(k\), \(0\le \sigma(k)+p-d<p\) and the permutation reads exactly the indicated remainder coefficients.
The diagonal of \(AB\) uses \(-c_kB_{d-1,k}\) and, for \(k>0\), \(B_{k-1,k}\).
Among ordinary columns only \(k=d-2\) can contribute, giving \(-c'\).
This checks (10a) for \(d=1\), singletons and \(p\ge d\) as well.
The two unmixed traces count the full lists at exponents \(2,2p\).

### What the record implication uses

The coefficient bounds \(2\binom ji\) at multiplicative measure at most two and the constant two give attainment at every degree bound.
Failure of the unrestricted gap forces infinitely many strict decreases to zero.
Below \(\log\theta<\log2\) the minimizing polynomial has unit content and leading coefficient up to sign, no removable zero root and absolute constant term one.
Additivity rules out a proper factorization by the lower-degree minimum.
Smyth's strict threshold gives reciprocity, hence constant one and even degree since inversion has no fixed points.
For \(L=\mathbb Q(\alpha^n)\subseteq K=\mathbb Q(\alpha)\), all extensions of a given embedding of \(L\) agree on the modulus of \(\alpha\).
For each such embedding \(\tau\), the common modulus gives \(\sum_{\sigma\mid\tau}\log^+|\sigma\alpha|=\log^+|\tau\gamma|\) with \(\gamma=N_{K/L}\alpha\).
Thus \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\).
A proper subfield would give a lower-degree unit with \(0<m(\gamma)\le\mu\), contradicting strict decrease even at equality.

Inversion, product one and even degree give precisely \(F_1=P\) and \(F_p=P_{[p]}\) in C917 v111.
Their measures \(\mu,p\mu\) differ.
At modulus one the prime count in \((x,(1+\eta)x]\) for fixed \(\eta>0\) has main term asymptotic to \(\eta x/\log x\) and smaller error with exponent two in Ked07.
It follows that \(p_0\mu\to u\).
Every window choice tends to infinity and satisfies \((p+1)\mu\le 2u+o(1)<4u=(\log2)/16\) eventually.

I checked the first divergence in v111 at \(j=b=R=p\), \(h=1\), \(\mathcal Q=\mathcal L=\{p\}\), \(A_0=1\), with both corrections one.
The exterior labels have unsigned depth \((p+1)\mu\) and signed depth \((p-1)\mu>0\).
For every negative label the \(p\)-th power of its base occurs with positive sign.
At least one exterior pole survives, so the series of \(nr_n\) has radius below one.
The reflected coefficients are bounded for each fixed input.
For Euler exponents \(f_i\) of \(F_1\), subtraction of the traces at \(pn,n\) and division by \(pn\) gives \(\sum_{l\mid n,\,p\nmid l} f_{pn/l}/l\).
Consequently \(a_i=f_{pi}\) is integral, the quotient exponents are \(pa-D_pa\), and finite support of \(a\) would contradict that pole.

Suppose \(m(F_p-F_1)/p\) stays bounded along a subsequence and let \(N\) be the \(T\)-th occupied index of \(a\).
At most \(2T\) quotient exponents through \(N\) can then be nonzero.
The radial error after division is \(O((1+2T)^2/p)\).
Reflection gives one even interpolant through \(2N\) with a common variation bound eventually for each fixed \(T\).
For \(p>2\) the omitted columns there use only \(i<N\) and cost \(O(p^{-1/2}\sum_{i<N}|a_i|)\).
After earlier columns are removed the constant-one multiplier in v95 (4) leaves coefficient \(a_N\), bounded by a constant times one plus the earlier mass.
Induction therefore bounds the mass at each fixed rank before the omission is treated as negligible.
Now the single-measure estimate in v110 (2) uses one rank-independent bound and reaches \(N\) from \(2N\) once \(\log p\ge2A\) in its notation.
Taking \(T\) above the resulting mass bound and then \(p\) large contradicts integrality.
This is the order of limits required by R1693.

The windows and permutation sets are finite and nonempty.
Choose minimizers in (6) before applying that divergence.
By (B) and \(r\le p\), the difference measure divided by \(p\) is at most half the minimum plus \(3\log2/2+(\log2)/p\).
This proves (6) and rules out even a bounded subsequence with a bound depending on the shrinking sequence.
Taking \(a\log2>C\) gives the algebraic strict threshold, and the reverse implication uses \(C=a\log2\).
The exact negation of (A) requires for every \(C>0\) a record for which **every** window prime and **every** permitted order violate the bound strictly.
This imposes no convergence of those measures to zero.
The original last column includes the negatives of all \(d/2\) free reciprocal coordinates, giving full rational rank and retaining all denominators before compression.
No such recovery is inferred from a trace or the spectral radius.

### Return delays and five factors

In (12), \(i+j\le d-1\) avoids a second reduction and \(d-1-i-j\ge g-p\).
Thus an exceptional \(B\) step forces at least \(L-1\) ordinary steps.
Consecutive exceptional \(A\) steps with only ordinary steps between them are separated by at least \(g\).
Among three exceptional steps in \(L\) positions either one of the first two is a \(B\) or those two are both \(A\), each impossible.
An immediate \(A,B\) pair is allowed.
The path sum is therefore at most \(K^2\) per block even when branches terminate.
On a matrix unit the absolute entry sum after conjugation is the product of two absolute column sums.
Subdivision, averaging and taking roots give \(\rho(\Phi)\le K^{4/L}\), including \(K=1\) and \(L=1\).
The floor estimate gives the second inequality of (11).

Every incident edge contributes its full squared summand to the square in the cost.
The remainder plus these contributions dominates \(\min(1,\delta_x)|r_x|\) by the triangle inequality, before any minimization.
For the comparison in v226 the paired denominators have logarithmic integral cost at most \(S/\sqrt{1+\sqrt2 T+S^2}\le1\) in its notation.
The at most eight normalized simple-pole groups have real part at least \(1/2\) and mean log modulus zero, giving the other \(8\log2\).
The positive chords bound the array on each sublevel.
This verifies the optimized upper estimate used here, so (13) bounds a cost in that estimate without bounding the height below.

In Theorem 2 the ten radii are distinct and \(p\nmid n+i\) for \(1\le i\le5\).
Powering permutes each angular grid and separates the exterior radii by \(p/(n+5)>1/(n+1)\), with the reverse separation inside.
The recurrence for \(2\cosh(pb)\) gives integrality at the specified \(b\).
Summing the degrees and exterior logarithms gives \(10n+30\) and \(5b,5pb\).
The gap \(n+1\) and coefficient sum at most \(5^5\) give the first part of (14).
At the largest positive root, the next radius and the same-circle spacing give \(\min(1,\delta_x)\gg b/n^2\).
The derivative of the vanishing factor is \(O(nb)\), and each of the four other factors has value \(O(b^2/n)\), giving \(|P'(x)|\ll b^9/n^3\).
For \(w=pb\ge a>0\), \(v\le w/2\) leaves both factors after removal of \(e^w\) bounded below in the hyperbolic difference.
Together these estimates give (15) with \(n b^{-8} e^{5pb}\).
At fixed \(b\), \(\log n/p\to\infty\) separates the two upper estimates, and powering by \(N_1\) exhibits collisions.

For the rational variant \(b\sim1/(320t)\), hence \(p_0\sim(\log2)t\).
Every window prime eventually divides \((2t)!\) and has \(pb\) uniformly bounded away from zero.
The bound \(\log((2t)!)\ge t\log t\) gives uniform divergence after division by \(p\).
Only the first factor contributes at distance \(n+1\) below the leading coefficient.
Its reduced denominator forces a logarithmic cost of at least \(2\log(320t)\) on clearing.

### Irreducible integer example

The extreme terms of (16) and symmetry give the degree, constant and reciprocity.
On the circle the modulus is between \(5^5-320\) and \(9^5+320\).
In characteristic five, \(z^n F_n=(z^n-1)^2\) and \(z^n-1=(z-1)^n\).
The value at one is \(-3445\), divisible by five exactly once.
The monic translate is Eisenstein, and (11) with gap \(n\) and bounded coefficient sum gives the first estimate of (17) uniformly for \(7\le p\le n\).
The largest positive zero lies above \(\beta^{1/n}\) by the sign change.
For \(s>7\) the quadratic in \(v\) has derivative \(8v-14s<0\), giving \(|F_n(z)|\ge F_n(R)\).
Equality in the simultaneous triangle bound for \(G\) forces both nonconstant summands to point along the positive real axis.
This excludes all larger radii and every other point of the extreme circle.
Galois transitivity makes all fibers of each power equally large, and the extreme fiber is a singleton.
The powered polynomials are therefore irreducible of full degree, and their different measures give coprimality to the original for exponents greater than one.

For bounded \(w\), odd \(n\) cancels the phase \(-\pi\) in \(e^\xi\).
The binomial expansion has linear term \(w n^{-6/5}\) and uniform error \(O(n^{-12/5})\).
Also \(n^2G(z_n(w))\to-\xi^2\), giving the plus sign of \(5\xi^6\) in (18).
The limiting quintic has five simple roots.
Uniform convergence gives the strict Rouché comparisons on all six boundaries.
The enclosing disk excludes any additional near neighbor, and the separated inner disks supply both bounds on the spacing after scaling by \(e^{\Re\xi/n}n^{-11/5}\).
At a zero the term containing the derivative of the prefactor vanishes because \(F_n^5-5G^3=0\).
The two remaining terms have orders at most \(n^{1-24/5}\) and \(n^{-5}\), giving (19).

Interchanging the two finite root products yields (20) for every nonzero \(x\).
Eventually \(1<|x|^n<8\), independently of the prime, so each preimage satisfies \(1<|y|\le |y|^n<3/2\).
The lower bound \(4^5-5\cdot5^3=399\) applies to all \(p\) factors.
Equation (13) therefore gives \(n^{(19-11)/5}399^p\) up to an absolute positive factor.
With \(n=5^{p^2}\) the old estimate divided by \(p\) diverges whereas (B) divided by \(p\) stays bounded.
The height dominates \(m((P_n)_{[p]})=p\,m(P_n)\), and \(m(P_n)\) stays separated from zero.

### The rational orbit and both uniform tests

For each fixed \(t\), reflected coefficients can be rounded together in the required residue classes with mesh \(4/\ell\) for arbitrarily large odd primes.
The prescribed congruence is reciprocal and respects both extreme coefficients.
The coefficient of order \(j<d\) after translation gains \(\ell^{d-j}\), so the scaled polynomial is integral and monic.
Modulo two it is \(z^d\), and its constant term is \(2\bmod4\) because \(\ell\) is odd.
This proves irreducibility by the monic criterion and the invertible rational substitution.
No power-of-two degree restriction survives this congruence.

The finitely many disjoint simple-root disks have positive boundary minima at each fixed \(t\).
Coefficient convergence gives one root per disk, and conjugation or reciprocal conjugation fixes the corresponding nearby root whenever it fixed the original one.
Thus the angle inequalities and \(|64t\mu-1|<1/t\) can be retained without any uniform disk radius.
At one the real factor has absolute value \(2(\cosh\mu-1)\) and each circle factor has value \(2(1-\cos\theta_j)\), all strictly between zero and one eventually.
Thus \(0<|P(1)|<1\) excludes integrality, so the common denominator is exactly \(\ell\) and clearing costs \(\log\ell\).
The unique exterior root again gives a singleton fiber for each power.
An automorphism sending one chosen representative to the exterior root sends its inverse to the interior root, exhausting the nonneutral images.
Absolute values of a torsion relation therefore force each exponent separately to vanish.

Uniformly \(p\asymp t\) and \(p\le2t\) eventually.
For \(0<a<1/4\), integrating the two logarithmic singularities on \(|s|\le2a\) and the derivative bound \(O(1/|s|)\) elsewhere gives translation cost \(O(a\log(e/a))\), also across the periodic endpoint.
The radial ratios for the two real pairs are at least one, so their log costs sum to \((p+1)\mu\).
The other translations cost \(O(dp\epsilon\log(e/(p\epsilon)))=O(d^{-1/2}\log d)\).
The resulting \(L^1\) bound and the mean of the first logarithm give \(H=O(1)\).

For fixed \(K>0\), \(4h(11\epsilon/10)\to0\) uniformly through \(Kt\).
The endpoint counts cancel and the entire lower-angle group precedes the higher group.
The count equals \(-(d/2-1)\) on an interval of length \(9h\epsilon/5\) and vanishes outside an interval of length \(12h\epsilon/5\).
Thus \(\|U\|_2^2\asymp h\sqrt d/t\) with the stated semicircle probability.
The mod-four quotient calculation in C934 v10 forces even exponents of its factors \(L_{n,a}\).
Expansion over odd divisors gives products of the squared generators, each contributing a square wave, and either orientation is allowed.
This concerns the corrections alone and requires no congruence of the rational seed.

On the improving sublevel the parity saving is at most one, so \(\|W\|_2\le2\|U\|_2+1\).
The sine normalization gives \(\sum |a_n|^2\le\pi^2L^2/8\) with the new \(L\).
In odd-divisor inversion the distinct indices in each tail give error at most \(2L/\sqrt{4(2L)^2}=1/2\).
The truncated dilations preserve the sequence norm separately, giving total norm \(O(L\log(2L))\).
At a nonzero integer coordinate at least half its absolute value remains.
Consequently \(\sum |b_j|\le\sum b_j^2\ll_K\sqrt d\log^2d=o(d)\) independently of the frequencies.
The plateau still has absolute count at least \(d/4\), and the rest of the integrand is nonnegative.
The empty correction gives the matching upper bound in (22).

Division at infinity gives the signed alternating sum in (23).
For \(j>0\), moving a strictly smaller first weak index to the head of the strict list is reversible, even when the weak list begins with repetitions.
Iteration leaves precisely the monomials in (24).
Since \(m+1+j\le3p\ll t\) and \(d=2(2t)!\), there is at least one term and at most \(d^{3p}\).
All lie in a sector of angle \(O(p\epsilon)=o(1)\) about the positive ray with moduli bounded above and away from zero by \(p\mu=O(1)\).
This proves both uniform inequalities for the real signed coefficients.

All chains have even length \(L=d/p\), so every end is odd and \(d-2\) is interior.
In (25), \(B_{d-1,k}\) uses \(m=p-1-j_*\) and \(B_{k-1,k}\) uses \(m=2p-1-j\).
Hence the sign of \(B_{d-1,k}\) is independent of the column.
The quadratics in \(P(-z)\) give the alternating signs and the binomial lower bound since \(d\epsilon^2\to0\).
The last sum therefore has one sign, and since the primes are eventually odd and tend to infinity, \(k=(p-1)L/2-1\) is an end in \([d/3,d/2]\).
Its binomial coefficient is at least \((d/k)^k\ge 2^{d/3}\).
The single exterior root bounds \(|c_{d-2}|\) by \(e^\mu\binom d2\).
All competing terms together are \(e^{o(d)}\) since \(p\log d=o(d)\).
This proves the trace bound for every order.
Taking logarithms in (3) loses only \(\log(\sqrt2 d)=o(d)\), giving (21) with a common \(c>0\).
This obstruction uses the monic rational measure throughout.

### Evidence and source limits

The proof prefixes of C917 v214 and v226, C933 v35 and C934 v10 and v15 match the digests in R1923, R1966, R1890, R1944 and R1954 respectively.
For C917 v111 the current first 283 lines match the growing-prime input identified in R1923.
Line 53 now includes the earlier-mass qualification from R1693.
I checked the application against R1966, including the normalization by \(p\) itself.
The v24 and v26 prefixes match R1543 and R1545, and v110 through line 211 matches the selected text checked in R1693.
The clarification at v110 lines 196–197 concerns the separate-measure branch.
I checked v95 (4) directly with the current endpoint link at line 84 and used R1648 for the same coefficient argument, without assuming byte identity after the locator changes.
R515 supplies self-review only.
I checked the norm calculation directly and compared R1890.
I relied on the earlier findings below at the stated interfaces without re-auditing every underlying proof or importing any later conclusion into an earlier review.

I found adequate source support at these scopes.
The recorded inputs cover total Mahler measure including circle zeros, the strict reciprocal threshold, modulus-one prime counting, monic Eisenstein and disk counts with multiplicity.
The height normalization issue in Den09, the constant-function endpoint in Smy71 and the nonmonic variant excluded in Con26d do not enter.
Tao11, Theorem 1.7.15 supplies both orders for the two nonnegative parts independently of the duplicated display in 1.7.21.
The exterior estimate in (8) is the forward Weyl product inequality, also identified in C934 v9 and R1943, applied in a \(G\)-orthonormal basis.
The local proof covers it directly.

I checked [Bamieh and Filo, arXiv:1806.07473v1](https://arxiv.org/abs/1806.07473), [Theorem 3.2 and (30), p. 8](https://arxiv.org/pdf/1806.07473#page=8), [§IV.B, pp. 9–10](https://arxiv.org/pdf/1806.07473#page=9) and [(50)–(51), p. 12](https://arxiv.org/pdf/1806.07473#page=12).
A repeated centered unit-variance scalar gives the all-ones correlation matrix.
The stable strictly causal realization specified in v51 has zero direct term and response \(\lambda^{-(j+1)/2}K_j\) at time \(j+1\), and multiplying (50) by \(\lambda\) gives (9).
The source concerns mean-square stability under its noise and input hypotheses.
Its [Theorem 2.3(3), p. 6](https://arxiv.org/pdf/1806.07473#page=6) also records the positive inverse series.
The full complex order argument and the equivalence in (2) stand on the local proof.

I checked [Li and MacHenry, Article 13.3.5, §2, pp. 3–4](https://cs.uwaterloo.ca/journals/JIS/VOL16/MacHenry/machenry7.pdf#page=3) and [the display and Theorem 9(2)–(3), p. 6](https://cs.uwaterloo.ca/journals/JIS/VOL16/MacHenry/machenry7.pdf#page=6).
Their row matrix is \(A^{\mathsf T}\) at \(t_i=-c_{d-i}\), with \(t_d=-1\).
Its last row after \(j+1\) powers reads the remainder of \(z^{d+j}\), and column \(d-m\) gives sign \((-1)^m\) and hook \((j+1,1^m)\).
Only the positive-index polynomial identity is at issue.
The two papers identify the earlier results used for attribution.
I did not review their full proofs, make a priority determination, perform proof-assistant verification or conduct a Task completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v51 statement](../../claims/Yin_C_G0926_v51.md#statement) | Full conventions, (1), (B), nonzero difference and all subsequent assertions at the fixed input. |
| [Finding](#finding) | [Returns](../../claims/Yin_C_G0926_v51.md#returns) | Both directions of (2), strict range, full column rank of the factors and the zero-rank case. |
| [Finding](#finding) | [Short words](../../claims/Yin_C_G0926_v51.md#short) | Both trace sums, supremum, two-step bound and ordered products (3)–(4). |
| [Finding](#finding) | [Companion pair](../../claims/Yin_C_G0926_v51.md#companion) | All chain orders, full powers, coincidences, integrality, rank and end coordinates in (5). |
| [Finding](#finding) | [Arithmetic assertion](../../claims/Yin_C_G0926_v51.md#criterion) | Exact record class, window, quantifiers of (A), conditional implication, (6) and subsequence form. |
| [Finding](#finding) | [Height proof](../../claims/Yin_C_G0926_v51.md#proof) | Order criterion (7), adjoint metric, exterior power, (8), determinant slices, integrability and limiting cases. |
| [Finding](#finding) | [Feedback proof](../../claims/Yin_C_G0926_v51.md#feedback) | Positive resolvent, compression, finite evaluation (9), dimensions and both strict implications. |
| [Finding](#finding) | [Word proof](../../claims/Yin_C_G0926_v51.md#words) | Trace identities, (10), peripheral phases, repetition, cyclic rectangular factors, threshold tests and example. |
| [Finding](#finding) | [Coefficient formula](../../claims/Yin_C_G0926_v51.md#coefficients) | Remainders, both diagonal contributions, interior exception, (10a) and unmixed traces. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0926_v51.md#transfer) | Records, growing-prime substitution, minimizing witnesses, strict threshold, scalar sharpness, negation and observed rank. |
| [Finding](#finding) | [Delay](../../claims/Yin_C_G0926_v51.md#delay) | All of (11)–(12), spacings by type, branching, column and matrix norms and uniform floor loss. |
| [Finding](#finding) | [Pairing comparison](../../claims/Yin_C_G0926_v51.md#cost) | Full minimization, incident chords, (13) and direction of the height comparison. |
| [Finding](#finding) | [Five factors](../../claims/Yin_C_G0926_v51.md#calibration) | Theorem 2, both parts of (14), uniform (15), large degrees, rational window, denominator and power collisions. |
| [Finding](#finding) | [Irreducible family](../../claims/Yin_C_G0926_v51.md#irreducible) | Theorem 3, (16)–(17), quantifiers, two upper bounds and lower scale for the height. |
| [Finding](#finding) | [Arithmetic and extreme root](../../claims/Yin_C_G0926_v51.md#integrality) | Measure range, monic translate, gap, unique maximum, power degrees and coprimality. |
| [Finding](#finding) | [Cluster](../../claims/Yin_C_G0926_v51.md#cluster) | Uniform expansions, signs, all disk counts in (18), isolation, spacing and derivative in (19). |
| [Finding](#finding) | [Powered numerator](../../claims/Yin_C_G0926_v51.md#numerator) | All preimages in (20), uniform 399 per factor and exponent of the degree parameter. |
| [Finding](#finding) | [Independent directions](../../claims/Yin_C_G0926_v51.md#directions) | Theorem 4, rational orbit, normalization, window and all quantifiers in (21)–(22). |
| [Finding](#finding) | [Rational construction](../../claims/Yin_C_G0926_v51.md#rational) | Congruence mesh, scaling, simple roots, exact denominator, all powers and multiplicative independence. |
| [Finding](#finding) | [Angular calculation](../../claims/Yin_C_G0926_v51.md#angle) | Translation cost, real pair, plateau, parity, congruent products, inversion with the new cutoff and uniform infimum. |
| [Finding](#finding) | [Mixed trace](../../claims/Yin_C_G0926_v51.md#mixed) | Division and hook signs (23)–(24), chain indices, signs, domination in (25) and spectral lower bound. |
| [Finding](#finding) | [Source account](../../claims/Yin_C_G0926_v51.md#sources) | Source roles, exact comparisons, proof inputs, limits on the examples and outstanding (A). |
| [Finding](#finding) | [C917 v226](../../claims/Yin_C_G0917_v226.md#statement) | Complex pair height and total logarithms. |
| [Finding](#finding) | [Pairing](../../claims/Yin_C_G0917_v226.md#cost) | Equation (1) with arbitrary complex weights and the optimized upper bound (2). |
| [Finding](#finding) | [Pole calculation](../../claims/Yin_C_G0917_v226.md#proof) | Remainders, two-pole integral and constants in (2). |
| [Finding](#finding) | [Record window](../../claims/Yin_C_G0917_v226.md#criterion) | Threshold, primes, full roots and first divergence with no correction. |
| [Finding](#finding) | [Pairing decision](../../claims/Yin_C_G0917_v226.md#decision-local-pairing) | Selected estimate and conditional scope only. |
| [Finding](#finding) | [C917 v214](../../claims/Yin_C_G0917_v214.md#metric) | Extremal singular product and expanding eigenvalues for any complex matrix, including exterior degree zero. |
| [Finding](#finding) | [Simple poles](../../claims/Yin_C_G0917_v214.md#proof) | Positive real part and logarithmic means reused by v226. |
| [Finding](#finding) | [Metric decision](../../claims/Yin_C_G0917_v214.md#decision-corrected-residues) | Selected exterior comparison and kernel argument. |
| [Finding](#finding) | [C917 v83](../../claims/Yin_C_G0917_v83.md#matrix-bounds) | Singular-vector basis computation for the exterior norm. |
| [Finding](#finding) | [Exterior norms](../../claims/Yin_C_G0917_v83.md#matrix-sums) | Decreasing singular values, empty product and maximum volume. |
| [Finding](#finding) | [C917 v83 decision](../../claims/Yin_C_G0917_v83.md#decision-signed-determinants) | Exterior norm identity only. |
| [Finding](#finding) | [C934 v9](../../claims/Yin_C_G0934_v9.md#plane) | Same forward eigenvalue product comparison in complex coordinates. |
| [Finding](#finding) | [Weyl attribution](../../claims/Yin_C_G0934_v9.md#origin) | [BTY14, Theorem 1.1, p. 94](https://ftp.gwdg.de/pub/misc/EMIS/journals/AFA/AFA-tex_v5_n1_a11.pdf#page=1) for the ordered products, through R1943. |
| [Finding](#finding) | [C934 v9 decision](../../claims/Yin_C_G0934_v9.md#decision-integral-plane-rotations) | Selection of the plane calculation for the Weyl attribution. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Definition using every root occurrence, extended in v51 to complex coefficients. |
| [Finding](#finding) | [C911 v1 decision](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Full powered list convention. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Even-degree reciprocal center and degree preservation. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Rank on the rational perturbation space and recovery of denominators at full rank. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of full observation and denominator detection. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), attainment over all competitors, strict drops, reciprocity, units and degree preservation. |
| [Finding](#finding) | [Record decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Only the record reduction in the selected claim. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Norm descent (17)–(19), degrees, embedding multiplicities and equality of measures allowed. |
| [Finding](#finding) | [C231 v1 decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Selection of the direct norm descent and its self-review. |
| [Finding](#finding) | [C917 v111](../../claims/Yin_C_G0917_v111.md#statement) | First divergence of (2) under (1), varying unit minima, growing primes and trivial corrections. |
| [Finding](#finding) | [Product data](../../claims/Yin_C_G0917_v111.md#data) | First part of (5), both prime sets the same singleton and full exponent as denominator. |
| [Finding](#finding) | [Signed list](../../claims/Yin_C_G0917_v111.md#identity) | Euler extraction, signs, depth, power pairing, surviving pole and infinite support. |
| [Finding](#finding) | [Omissions](../../claims/Yin_C_G0917_v111.md#missing) | First bound of (8) through twice the occupied index and its measure cost. |
| [Finding](#finding) | [Radial argument](../../claims/Yin_C_G0917_v111.md#radial) | Actual exponent count, earlier mass, uniform single measure and choice of fixed rank. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G0917_v111.md#prime) | Exponent one, lower index one, normalization by the growing prime. |
| [Finding](#finding) | [Prime decision](../../claims/Yin_C_G0917_v111.md#decision-full-prime-normalization) | Selected divergence and the clarification of line 53. |
| [Finding](#finding) | [C917 v22](../../claims/Yin_C_G0917_v22.md#euler) | Integral Euler exponents by successive removal at constant one. |
| [Finding](#finding) | [C917 v22 decision](../../claims/Yin_C_G0917_v22.md#decision-compatible-changes) | Selection of the integral Euler recursion. |
| [Finding](#finding) | [C917 v24](../../claims/Yin_C_G0917_v24.md#statement) | Integer form of (1) for distinct constant-one polynomials at the occupied endpoint. |
| [Finding](#finding) | [C917 v24 decision](../../claims/Yin_C_G0917_v24.md#decision-radial-gaps) | Selected radial bound at integer inputs. |
| [Finding](#finding) | [C917 v26](../../claims/Yin_C_G0917_v26.md#reflection) | Fourier sign, exterior correction and cost through twice the endpoint in (2)–(4). |
| [Finding](#finding) | [C917 v26 decision](../../claims/Yin_C_G0917_v26.md#decision-concentrated-powers) | Only the general reflection and interpolation estimate. |
| [Finding](#finding) | [C917 v95](../../claims/Yin_C_G0917_v95.md#lists) | Common prime, conjugation, unweighted depth and empty additional list. |
| [Finding](#finding) | [First coefficient](../../claims/Yin_C_G0917_v95.md#cutoff) | Shallow terms, earlier columns, multiplier at zero and (4) at each fixed rank. |
| [Finding](#finding) | [Coefficient decision](../../claims/Yin_C_G0917_v95.md#decision-additional-exterior-list) | Selected argument and scope of locator corrections. |
| [Finding](#finding) | [C917 v110](../../claims/Yin_C_G0917_v110.md#statement) | Conjugation, signs, depth cap and single-measure estimate. |
| [Finding](#finding) | [Power choices](../../claims/Yin_C_G0917_v110.md#powers) | Singleton budget, positive occurrences and uniform constants of (2). |
| [Finding](#finding) | [Single measure](../../claims/Yin_C_G0917_v110.md#single) | Trimmed range at twice the occupied endpoint with the additional list empty. |
| [Finding](#finding) | [Separate measures](../../claims/Yin_C_G0917_v110.md#local) | Location of the later input clarification only. |
| [Finding](#finding) | [Signed-list decision](../../claims/Yin_C_G0917_v110.md#decision-variable-prime-steps) | Selected single-measure implication. |
| [Finding](#finding) | [C917 v118](../../claims/Yin_C_G0917_v118.md#perturbation) | Prime chosen after the degree, translated monic polynomial and power fibers, with the replacement congruence checked in v51. |
| [Finding](#finding) | [Perturbation decision](../../claims/Yin_C_G0917_v118.md#decision-prime-obstruction-one-denominator) | Scope of the earlier rational construction only. |
| [Finding](#finding) | [C345 v52](../../claims/Yin_C_G0345_v52.md#powers) | Transitivity and inverse partner in a torsion relation with one exterior pair. |
| [Finding](#finding) | [Neutral pairs decision](../../claims/Yin_C_G0345_v52.md#decision-power-interlacing-density-reviewed) | Earlier Salem setting only, with the argument checked separately on the rational orbit. |
| [Finding](#finding) | [C934 v15](../../claims/Yin_C_G0934_v15.md#statement) | Real reciprocal pairs and radial projection. |
| [Finding](#finding) | [Angle count](../../claims/Yin_C_G0934_v15.md#angular-cost) | Folded lists, endpoint multiplicities, parity, (1) and admissible corrections. |
| [Finding](#finding) | [Restoring radii](../../claims/Yin_C_G0934_v15.md#proof) | Nonnegative logarithmic increments with integral equal to monic measure. |
| [Finding](#finding) | [Correction problem](../../claims/Yin_C_G0934_v15.md#finite) | Initial comparison with the empty product, without assuming attainment for the rational variant. |
| [Finding](#finding) | [Waves](../../claims/Yin_C_G0934_v15.md#waves) | Both directions of (12) and the normalized sine coefficients. |
| [Finding](#finding) | [Inversion](../../claims/Yin_C_G0934_v15.md#support) | Equation (14), sublevel bound, truncation and integrality with the smaller norm bound. |
| [Finding](#finding) | [Projection decision](../../claims/Yin_C_G0934_v15.md#decision-projected-angles) | Selected projection and correction inputs only, excluding the integral-pencil conclusion for the rational seed. |
| [Finding](#finding) | [C934 v10](../../claims/Yin_C_G0934_v10.md#arithmetic) | General signed cyclotomic quotient, (3) and triangular elimination. |
| [Finding](#finding) | [Precision](../../claims/Yin_C_G0934_v10.md#precision) | Equation (4) at precision two and the odd-divisor expansion into squared generators. |
| [Finding](#finding) | [C934 v10 decision](../../claims/Yin_C_G0934_v10.md#decision-congruent-cyclotomic-corrections) | Selection of the general signed quotient calculation. |
| [Finding](#finding) | [C926 v29](../../claims/Yin_C_G0926_v29.md#statement) | Frobenius conditions on an integral lift for comparison only. |
| [Finding](#finding) | [C926 v44](../../claims/Yin_C_G0926_v44.md#statement) | Common normality hypothesis for comparison only. |
| [Finding](#finding) | [C F0005](../../claims/Yin_C_F0005_v1.md#a-positive-stability-certificate-on-the-full-hermitization) | Positive strict defect as a comparison only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active individual objective. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithm, primitive normalization and original domain. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer domain, positive gap and sequence alternative. |
| [Finding](#finding) | [Joint Task decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Active common objective only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 UTC scope and observation before compression only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#den09-u001) | Inspected preprint v1, §1, pp. 1–2 and limits of the normalization. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Probability Haar measure, natural log, root formula and integrable logarithms with circle zeros. |
| [Finding](#finding) | [Height qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | The erroneous normalized height sentence is unused. |
| [Finding](#finding) | [Tao11](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15, pp. 200–201, for both nonnegative parts on the finite tori. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-u001) | Scope of the published inspection and the coefficient lemma qualification. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on printed p. 169 for the irreducible algebraic integer. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4, p. 3 at modulus one, fixed positive relative intervals without effective thresholds. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1, pp. 3–4, monic integer transforms at five and two. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44, pp. 83–84, strict disk comparisons with multiplicities in both perturbations. |
| [Finding](#finding) | [Source registration](../../literature/references.bib) | BF18, LM13 and BTY14 identities and editions. |
| [Finding](#finding) | [BF18](../../literature/references.bib) | [arXiv v1](https://arxiv.org/abs/1806.07473), pp. 6, 8–10 and 12, positive inverse, repeated scalar, loop criterion and covariance equations, for attribution. |
| [Finding](#finding) | [LM13](../../literature/references.bib) | [Journal PDF](https://cs.uwaterloo.ca/journals/JIS/VOL16/MacHenry/machenry7.pdf#page=6), pp. 3–4 and 6, row convention and signed hook entries at positive indices for attribution. |
| [Finding](#finding) | [Bel17](../../literature/pdf/Bel17--author-2017.pdf#page=2) | Finite inversion, pp. 1–3 through R1753, restricted to odd divisors. |
| [Finding](#finding) | [Keh25](../../literature/pdf/Keh25.pdf#page=54) | Bessel inequality on normalized sine vectors through R1709, Lemmas 5.20 and 5.27, pp. 54–55. |
| [Finding](#finding) | [R1923](Yin_R_G1923_v1.md#finding) | Exterior metric, kernel estimates and identification of the clarified growing-prime input. |
| [Finding](#finding) | [R1966](Yin_R_G1966_v1.md#finding) | Pairing estimate, moving prime and order of limits. |
| [Finding](#finding) | [R1966 specialization](Yin_R_G1966_v1.md#strict-records-and-the-moving-prime) | Exact transfer at exponent one and both corrections one. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent check of the record reduction only. |
| [Finding](#finding) | [R1890 records](Yin_R_G1890_v1.md#records-and-the-variable-rank) | Strict decreases, norm contradiction and equality case. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the embedding formula for the norm. |
| [Finding](#finding) | [R1693](Yin_R_G1693_v1.md#finding) | First divergence with growing prime, fixed-rank qualification and selected v110 input. |
| [Finding](#finding) | [R1926](Yin_R_G1926_v1.md#finding) | Corroborating check of the first divergence in the moving-prime case. |
| [Finding](#finding) | [R1543](Yin_R_G1543_v1.md#finding) | Integer radial estimate in v24 with absolute constants. |
| [Finding](#finding) | [R1545](Yin_R_G1545_v1.md#finding) | Reflection and interpolation through twice the endpoint in v26. |
| [Finding](#finding) | [R1648](Yin_R_G1648_v1.md#finding) | Initial coefficient and rank induction, with the noted endpoint locator correction. |
| [Finding](#finding) | [R1692](Yin_R_G1692_v1.md#finding) | Single-measure argument of v110 and uniformity in the prime. |
| [Finding](#finding) | [R1522](Yin_R_G1522_v1.md#finding) | Constant-one Euler recursion only. |
| [Finding](#finding) | [R1622](Yin_R_G1622_v1.md#finding) | Norm of an exterior power in singular bases. |
| [Finding](#finding) | [R1943](Yin_R_G1943_v1.md#finding) | Weyl product attribution and its exact hypothesis. |
| [Finding](#finding) | [R1946](Yin_R_G1946_v1.md#finding) | Subsequent registration of BTY14 only. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Full root-power convention only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Full rank and genuine coefficient denominators. |
| [Finding](#finding) | [R1707](Yin_R_G1707_v1.md#finding) | Prior perturbation, monic translation and equal power fibers. |
| [Finding](#finding) | [R562 v52](Yin_R_G0562_v52.md#power-interlacing-density) | Neutral representative and inverse partner argument only. |
| [Finding](#finding) | [R1954](Yin_R_G1954_v1.md#finding) | Radial increments, folded counts, mod-four corrections and coefficient estimate. |
| [Finding](#finding) | [R1944](Yin_R_G1944_v1.md#finding) | Signed coordinates and odd-divisor factors at precision two. |
| [Finding](#finding) | [R1709](Yin_R_G1709_v1.md#finding) | Recorded Bessel and Parseval source check only. |
| [Finding](#finding) | [R1753](Yin_R_G1753_v1.md#finding) | Recorded Bell inversion statement only. |
