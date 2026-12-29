---
author: Yin
---

# Independent review of the reduction to the first \(d\) shifts

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T19:23 UTC I found the full statement and argument of [C986 v18](../../claims/Yin_C_G0986_v18.md#statement) valid at SHA-256 0FB169DE1573A2736EF44A9925D6195AB02771819421E849A6CFC47493A2447E.
I worked as an isolated agent for Yin with no role in developing the proof.
I formed and reported my first findings from the supplied text before consulting the cited inputs, their assessments or earlier reviews.
I received no development discussion, author defense or prior verdict.

Along each sequence in the statement, for fixed \(A\) and each permitted list and length, the new list works for every target admitting at least one representation satisfying both (1) and (2).
It can depend on the prescribed primes, whose sizes are unrestricted.
For \(L>N+1\) the proof uses the additional bound (2) on intermediate coefficients to obtain (6).
The applications verify it for the particular representations they construct.

### Controlling the endpoint and the correction

The two unit end coefficients give unique integral continuation from the first \(d\) entries.
Reciprocity cancels all coefficients from degree \(d\) on in the numerator.
For \(t>0\), the part of the convolution at \(n=N+t-1\) from \(p<t\) is exactly the entry at \(N\) of \(\sum_{p<t,i}x_{p,i}T^{t-1-p}u_i=w_t\).
The other nonzero terms use only indices from \(0\) to \(N-1\).
If \(n\ge L-1\), the full coefficient is the entry \(N+t-L\) of \(y\), with index between \(0\) and \(N-1\).
The remaining range is precisely the one covered by (2), empty even at \(L=N+1\).
The known coefficient costs at most \(\max(U,d^A)\), and the sum to subtract costs at most \(mLd^A U\), proving (6) including the zero initial state.

The length assumptions give \(N=d^{1+o(1)}\) and \(\rho_N=o(1)\) in v7, so the extension formula gives \(\|\ell\|^2=e^{2\rho_N}-1=o(1)\).
At index one the covering radius in the entry norm is bounded by \(R=d^{3/4+o(1)}\).
Rounding at scale \(U/2\) costs at most \(R\) per entry and at most \(2\sqrt N R/U\le d^{-1/2}\) in Euclidean norm after rescaling.
The projected endpoint and each normalized residual therefore lie in the unit ball of \(V\).
Here the shift with a zero last entry is a contraction, and projecting its output back to \(V\) leaves exactly the term \(p\,\ell(v)\) to restore.
After \(h\) approximations the operator error has norm at most \(2\epsilon^h\).
Since \(L\epsilon^h\le d^{-2}\), the bound in (7) holds through step \(L\).

Each rounded response in (8) remains integral and differs from applying \(B\) by a sum of \(h\) columns with coefficients of modulus at most \(1/2\).
Every propagated error has Euclidean norm at most \(h\sqrt N U\) by (7), giving the asserted bound on \(Z_{i,k}(s)\) and hence polynomial bounds for the rounded coordinates.
All choices here precede the choice of target.

### Reconstruction and size of the list

At time \(t\) the age of an input from \(\tau<t\) is \(t-1-\tau\).
It contributes to the correction exactly while that age is less than \(s_\tau\).
Thus the sign in \(b_t=x_t+Jr_t\) restores the subtracted correction by \(EJ=C_1\) at every step.
For \(t<t_0\) all earlier ages are below \(s_\tau\), since the discarded remainder is at most \(d-1\).
Consequently the unrounded sum is \(Dw_t\) by linearity, even for signed digits.
Its entry norm is at most \(4mLd^A\), and rounding changes each entry by at most \(LMKd/2\).
With \(M=m+2A+4\) this gives \(\|b_t\|_\infty=O_A(d^{3A})<d^K\) eventually, sufficient for the next exact signed expansion.
The estimate uses the signed sum before rounding and bounds the rounding errors individually.

From \(t_0\) on, no new input feeds a subsequent correction.
Each \(r_t\) then sums only polynomially many bounded digit multiples of previously fixed \(q\)'s.
This covers \(L\le d\), when every input is direct.
The last ordinary shifts have exponents between zero and \(d-1\) in both cases, with zero allowed when the age at the target is exactly a multiple of \(d\).
There are \(\lceil L/d\rceil\) sampled ages per initial word and digit position.
Collecting at most \(LM(K+1)\) contributions preserves polynomial height, and \(MK=O_A(m)\).

After \(j\) divisions with lattice rounding the remaining norm is at most \(d^{-j}\|v\|_\infty+R/(1-1/d)\).
For the sampled words a fixed \(j=O_A(1)\) suffices, and each remainder has norm at most \(dR=o(U)\).
The integer multipliers are powers through \(d^j\).
These decompositions work simultaneously because the sampled words were fixed independently of \(y\).

If \(P(1)\) is even, forbidding zero in each residue field for the prescribed primes and 2 uses at most \(d^{1.05}\) primes eventually.
The signed determinant has degree \(d\) and positive maximum modulus, so v10 gives a word \(z_0\) satisfying (4).
Its odd determinant forces \(Q_{z_0}(1)\) odd by the factor \(z+1\) modulo 2.
Subtracting this same word where needed leaves norm at most \(2U\) in the parity subgroup.
For odd \(P(1)\) the whole lattice is available.
Since \(2\Lambda\subseteq\Lambda_0\), rounding \(v/d\) in that subgroup gives norms at most \(2U/d+2R\) and \(2dR\) for the quotient and remainder.
Both are \(o(U/\log d)\), so each nonzero part admits the pair in v10 for the original prime set.
Zero parts may be omitted.
The uniform logarithmic loss \(o(d)\) gives (4) after taking roots, and at most four words per decomposition plus one common word preserve the list bound.

### Short multiples and the relation criterion

Taking \(t=N\) in v16 gives at most ten nonzero words on one list with integral generation and real coefficients of size \(O(\sqrt N\log d)\).
In the underlying block argument \(N\epsilon^2\) and \(\sqrt N\epsilon\) both tend to zero for the error parameter of v13.
The sampled indices at fixed telescoping step remain distinct even with one block, and doubling before the pair replacement respects the upper endpoint \(U/\log d\).
Thus the single list supplies both hypotheses of the rounding argument for every \(y\in\mathcal B\).

For a relation of degree at most \(a\), coefficients from \(a\) on in \(\mathcal U_a\) vanish by continuation.
For \(a\le N\) all earlier coefficients use entries inside the original window, including at \(a=N\).
A shift by \(j\) in a representation of length \(L\) gives the nonnegative padding exponent \(L-1-j-a\) in (10), taking the actual degree for each nonzero relation.
The real representation padded from length \(N\) needs only coefficients below \(N-1\) before the shift by \(L-N\).

Eventually \(N\ge2d-1\).
In v16 the elimination modulo \(P\) uses at most \(d\) translates for each adjacent pair and the scalar basis uses \(L-d\) per component.
For \(e=s-d>0\), the bound \(2e\le L-d\) admits each product from reduction modulo a quotient of degree \(e\).
A constant quotient suffices when \(e=0\).
Thus the number of rounding errors is independent of the family size, and each multiplier has modulus at most \(1/2\).
Under (5) all unshifted degrees are at most \(N\), so (10) gives (2) with one fixed exponent depending only on \(C\).
The length is at most \(2N\).
For \(s>N\) the identity \(\mathcal U_{s_j}(Pf_j e_i)=f_j^\# Q_{u_i}\) follows from reciprocity, also when the quotient has zero constant term.
Condition (11) controls exactly the missing indices for every selected initial word.
With \(s\le d^C\) the length is \(O(N+s)\), giving the asserted larger list.

For the forward implication of the relation criterion, v16 at length \(d\) gives generation and integral kernel generators of degree at most \(d\).
Clearing denominators gives the rational assertion, and the original representations also serve over the reals.
Conversely there are only finitely many distinct integral columns under the degree and height bounds for each \(d\).
At \(t=r=N\) the determinant reduction in v16 puts each shifted column separately below \((m+1)N=L\) in degree.
Rounding in a basis uses at most \(mL\) terms, so the same padding bound applies to each of them.
For polylogarithmic \(m\), both \(L\) and the coefficient bounds are polynomial in \(d\), while \(m\lceil L/d\rceil\) is polylogarithmic since \(N/d\le(\log d)^2\).
The recovered list may change, and the arithmetic refinement still applies.

### Products with the numerator

For length \(d\) the columns in (7) of v16 have component coefficient length at most \(R_0\).
Their maximal minors generate \((P)\) by the cyclic presentation there, so cancellation of \(P\) gives the unit ideal for the nonzero quotients.
For each such column \(r\), \(\mathcal U_d(r)\) vanishes from degree \(d\) on and its remaining coefficients have modulus at most \(mR_0 U\).
The cofactor length bound follows by expanding over \((m-1)!\) permutations, including the empty determinant at \(m=1\).
Reversing cofactors at degree \((m-1)d\) preserves their coefficient lengths, and \(\mathcal U_{md}(G e_i)=z^{md-\deg G}g^\#Q_{u_i}\).
The \(m\) cofactor products therefore give the bound \(mJ_0U\).

For a shift by \(j\) the removed prefix consists exactly of indices \(0,\ldots,j-1\) and is empty at \(j=0\).
Multiplication of the Laurent identity by \(G^\#\) costs at most \(mdB_0\,mJ_0U\) for the shifted products.
Each prefix has coefficient length at most \(dU\), so the remaining cost is at most \(mdB_0\,dU J_0\).
This gives (12) for every nonzero minor and every target without a bound on \(m\).
The factorial and the power \(R_0^m\) remain in the estimate.

### Source evidence and limits

The selected decisions for C986 v2, v7, v10, v13 and v16 cover the cited inputs.
Their mathematical texts before assessment match the SHA-256 digests in the respective independent reviews below.
I found no unresolved premise or source issue in the stated uses.
I relied on the earlier source checks for the Gaussian covering estimate and the sampling and product estimates for prescribed sums.
The ideal calculation in v16 is proved there directly, with the Fitting ideal attribution checked in R2734.
I did not repeat the complete earlier reviews, reread the external publications or audit their proofs.
The argument leaves (5) open for arbitrary shrinking records, and this review covers only the intermediate Claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Length reduction](../../claims/Yin_C_G0986_v18.md#statement) | All sequence hypotheses, quantifiers, (1)–(5), common list, bounds and optional prime restrictions. |
| [Finding](#finding) | [Endpoint](../../claims/Yin_C_G0986_v18.md#entry) | Convolution indices, both coefficient ranges and (6). |
| [Finding](#finding) | [Correction](../../claims/Yin_C_G0986_v18.md#feedback) | Projection, successive residuals and (7) up to \(L\). |
| [Finding](#finding) | [Digit responses](../../claims/Yin_C_G0986_v18.md#words) | Integrality, rounding, all ages in (8) and the number of sampled words. |
| [Finding](#finding) | [Reconstruction](../../claims/Yin_C_G0986_v18.md#assembly) | Both time ranges, induction in (9), signed digits, final exponents and collection of terms. |
| [Finding](#finding) | [Entry bound](../../claims/Yin_C_G0986_v18.md#bounded) | Division, both parity cases, zero parts, uniform determinant loss and the prime budget. |
| [Finding](#finding) | [Short multiples](../../claims/Yin_C_G0986_v18.md#multiples) | Equations (10) and (11), all rounding terms and both degree ranges. |
| [Finding](#finding) | [Relation criterion](../../claims/Yin_C_G0986_v18.md#columns) | Both implications, change of lists, polylogarithmic size and arithmetic refinement. |
| [Finding](#finding) | [Necessary bound](../../claims/Yin_C_G0986_v18.md#converse) | Unit ideal, cofactor reversal, Laurent prefixes and all bounds in (12). |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_G0986_v1.md#count) | Integral continuation in both directions and free initial entries. |
| [Finding](#finding) | [Extension](../../claims/Yin_C_G0986_v2.md#growth) | Next-entry norm from the volume ratio and decreasing increments. |
| [Finding](#finding) | [Setting](../../claims/Yin_C_G0986_v7.md#setting) | Lattice, shift, numerator, determinant and estimates (2)–(3). |
| [Finding](#finding) | [Translated masses](../../claims/Yin_C_G0986_v7.md#gaussian) | Isotropic instance of (4) at index one used in covering. |
| [Finding](#finding) | [Covering](../../claims/Yin_C_G0986_v7.md#covering) | Equation (6) in entry norm on the full lattice. |
| [Finding](#finding) | [Prime test](../../claims/Yin_C_G0986_v7.md#primes) | Multiplication by the numerator modulo \(P\), including repeated factors. |
| [Finding](#finding) | [Sampling assumptions](../../claims/Yin_C_G0986_v9.md#statement) | Length regime (1), numerator and residue conventions inherited by v10. |
| [Finding](#finding) | [Prime budget](../../claims/Yin_C_G0986_v10.md#statement) | Arbitrary prime sizes, length assumptions, cube and determinant maximum. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0986_v10.md#sampling) | Full cube with the signed determinant and possible extra prime 2 in (1). |
| [Finding](#finding) | [Prescribed sums](../../claims/Yin_C_G0986_v10.md#pairs) | Parity subgroup, size interval, uniform (2) and integral generation by shifts. |
| [Finding](#finding) | [Product](../../claims/Yin_C_G0986_v10.md#product) | Uniform loss for the translated product in the pair argument. |
| [Finding](#finding) | [Right inverse](../../claims/Yin_C_G0986_v13.md#statement) | Common real coefficient bound and permissible entry scales. |
| [Finding](#finding) | [Boundary approximation](../../claims/Yin_C_G0986_v13.md#boundary) | Successive normalized residuals and the distinction between the two shifts. |
| [Finding](#finding) | [Block sampling](../../claims/Yin_C_G0986_v13.md#blocks) | Distinct indices and operator bounds used for the single block in v16. |
| [Finding](#finding) | [Splitting](../../claims/Yin_C_G0986_v13.md#pairs) | Omission of zero words, doubling and halving the coefficients. |
| [Finding](#finding) | [Earlier criterion](../../claims/Yin_C_G0986_v16.md#statement) | Representation conventions, length and height, arithmetic conditions and comparison of shift ranges. |
| [Finding](#finding) | [Scalar rounding](../../claims/Yin_C_G0986_v16.md#multiples) | Finite hypotheses of (3), length, degrees, numbers and heights of the individual shifted relations. |
| [Finding](#finding) | [Variable blocks](../../claims/Yin_C_G0986_v16.md#blocks) | Equation (5) at \(t=N\), ten nonzero words at most, simultaneous real representations and integral generation. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_G0986_v16.md#relations) | Surjectivity, generation by (7) and the bounds (6) at length \(d\). |
| [Finding](#finding) | [Maximal minors](../../claims/Yin_C_G0986_v16.md#minors) | Cyclic presentation, ideal equality and (8) for all nonzero minors. |
| [Finding](#finding) | [Matrix rounding](../../claims/Yin_C_G0986_v16.md#matrix) | Rational and real kernels, individual degree bounds, basis size and (10) at \(t=r=N\). |
| [Finding](#finding) | [R2720](Yin_R_G2720_v1.md#finding) | Prior independent coverage of the extension formula in v2. |
| [Finding](#finding) | [R2725](Yin_R_G2725_v1.md#finding) | Prior coverage of the Gaussian, covering and prime inputs in v7. |
| [Finding](#finding) | [R2728](Yin_R_G2728_v1.md#finding) | Prior coverage of sampling, determinant products and prescribed sums in v10. |
| [Finding](#finding) | [R2731](Yin_R_G2731_v1.md#finding) | Prior coverage of boundary approximations and the block inverse in v13. |
| [Finding](#finding) | [R2734](Yin_R_G2734_v1.md#finding) | Prior coverage of both rounding arguments, relations, minors and attribution in v16. |
