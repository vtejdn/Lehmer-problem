---
author: Yin
---

# Independent review of polynomial rules preserving the closed unit disk

## Finding

At 2027-01-01T09:04 UTC I completed an isolated independent review for Sheng Yin of the entire working [C904 v347](../../claims/Yin_C_G0904_v347.md#statement).
The SHA-256 of the complete file was `FC706AA3D142F9C5CABE6411347A63ED4B595A60E4EE8950B2DDA9627FB768DC`.
I was the reviewing agent in a fresh context and took no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then checked the relevant input decisions, earlier findings and source evidence at the interfaces used below.
I received no proposer discussion or defense.

I find the classification, the estimate for arbitrary denominators and the stated consequences proved under their respective hypotheses.
For a monic rule of degree \(1\le h\le2g\) preserving the closed disk on \(K_g\), a single integral output at a lattice point and \(D\le10^{-6}g\) force a constant rule or the signed power rule of degree \(2g\).
The estimate \(m(H_c)\le b\,m(P_c)\) uses only the disk condition and the coefficient degree bound on the monic polynomial rule.
The examples establish the order of the denominator obstruction for nonconstancy.
This finding concerns the intermediate claim only.

### The two references and the support estimate

The independent inverse pairs cover the entire trace box, including repeated endpoints.
The leading Laurent vector of \(c^\alpha\) has entries \(\sum_{j\ge i}\alpha_j\) and leading coefficient a sign.
Successive differences recover \(\alpha\), so the substitution stays injective modulo every prime.
Subtracting the leading symmetric term in the trace variables preserves the separate degree bound and terminates in a finite box.

Both reversed polynomials have constant term one even when an output root vanishes.
The integral inverse series of \(A_0\) gives \(DB_q\) integral coefficientwise at every order, including orders above \(h\).
The formal factor logarithms give (3), with \([z^j]\log B=B_j\) at the first difference.
The constant reference can have roots outside the disk.
Its only Fourier mode is zero, so \(p_q(H)\) alone controls all the needed nonzero modes with norm at most \(h\).
For the signed power reference the difference has norm at most \(2h\).

At order \(q\) the nonlinear logarithm terms involve earlier indices whose support bounds sum to at most \(\lfloor q/j\rfloor\).
A violation therefore gives a maximal mode of \(W_q\) of support \(s\ge2\) and modulus at least \(q/D\).
Orthogonality counts equal squared moduli at \(2^s\binom gs\) distinct indices, so the count is at most \(16g^2D^2\).
The small denominator range is empty for \(g<10^6\).
Otherwise the decreasing successive ratio puts the minimum for \(5\le s\le g\) at an endpoint, and both \(32(g/5)^5\) and \(2^g\) exceed \(16g^4\).

In the signed product integral each density has mass one and is nonnegative.
A surviving monomial uses precisely the coordinates with a cosine choice, and every sign label must occur an odd number of times.
Maximal support forces each label to occur once.
Even when all frequencies coincide there are \((g)_s\) injections of the labels, since swapping equal frequencies exchanges separately indexed terms of the density expansion.
For each injection the \(2^s\) sign choices of the exponents have the same coefficient and cancel the factors \(1/2\).
This gives (6) with no multiplicity divisor.
For \(2\le s\le4\) it would imply \(4gD\ge(g)_s/s^s\ge g^2/64>4gD\).
Thus (5) holds and the same support bound passes to the logarithm and \(W_q\).

### The exponential series and the integral shift

At order \(rj\) a term producing the specified \(r\) nonzero exponents needs a union of size at least \(r\), while the sum of support sizes is at most \(\sum_i\lfloor q_i/j\rfloor\le r\).
Equality excludes overlaps, extra coordinates, cancellations and positive indices with empty support.
Each block of size \(s\) has index \(sj\) and coefficient \(L_s\).
Dividing ordered block lists by the exponential factorial counts each set partition once, which gives (7) through order \(g\).
A nonzero \(L_r\) gives a maximal mode with coefficient \(-rjL_r\).
For \(r\le g/2\), (6), \((g)_r\ge(g/2)^r\) and \(4r^r/r!\le4^r\) give (8).
The last comparison starts at equality and the successive ratio on the left is \((1+1/r)^r<4\).

For a nearest integer \(k\), allowing either choice in a tie, multiplication by \(\exp(-kt)\) gives the binomial transform \(N_r=\sum_{i=0}^r\binom ri(-k)^{r-i}M_i\).
Thus \(DN_r\) is integral through order \(g\), including the term from \(M_0=1\).
In the truncated formal logarithm only the linear coefficient changes, to \(\beta=L_1-k\).
For example the shifted third coefficient in factorial normalization is \(\beta^3+3\beta L_2+L_3\).
For nonzero \(\beta\) one has \(1/D\le|\beta|\le1/2\), excluding \(D=1\).
The least \(n\) with \(D|\beta|^n<1/2\) and \(R=2+\lfloor\log D\rfloor\) are both between \(2\) and \(3+\log_2 g<g/2\).

For \(n\ge3\), minimality gives \(n^2/(g|\beta|^2)\le2\delta n^2|\beta|^{n-3}\le18\delta\) with \(\delta=10^{-6}\).
After dividing by the singleton contribution in absolute value, relaxing disjointness allows every collection of distinct larger subsets.
Their product bound gives (10) with \(x=8n/(g|\beta|)\) and \(gx^2\le1152\delta\), so \(x<1/2\) and the exponent is at most \(gx^2/(2(1-x))\le1152\delta\).
The relative error is below \(1/2\), forcing \(0<D|N_n|<3/4\).

For \(n=2\), vanishing of the earlier \(N_i\) for \(2\le i<r\) leaves the logarithm of \(1+\beta t\) plus \(N_rt^r/r!\) through order \(r\).
This gives exactly the sign and factorial in (11).
For \(2\le r\le R\) the bound for \(D|L_r|\) starts at \(64D/g\) and decreases by the ratio \(8r/g<1\).
Also \(D|\beta|^2<1/2\) and every further factor \(i|\beta|\) is at most \((1+\log D)/\sqrt{2D}\le\sqrt{2/e}<1\).
Consequently \(D|N_r|<1\) forces successive vanishing through \(R\).
At that order (8) gives \(1\le(D|\beta|)^R\le8D(8D/g)^{R-1}<8(8e\delta)^{R-1}<1\).
This proves integrality at every positive frequency, leaving just the rational constant in (12).

### Rigidity at the degree bound

For a varying rule the first comparison gives \(B_j=[z^j](A-A_0)\ne0\) with \(B_j(c_*)=0\), so its one-variable part \(f\) varies.
After centering, the alternating mean at the \(2\ell\)-th roots selects exactly the two top modes and equals \(2b_\ell\), including for \(\ell=1\).
Thus the oscillation is at least four.
Equality forces a common extreme in every signed summand and identifies the centered polynomial with \(b_\ell C_\ell\) at \(\ell+1\) distinct traces, hence identically.

Independent real traces give oscillation \(gj\operatorname{osc} f\) for \(p_j(H)\), bounded by \(2h\le4g\).
This forces \(j=1\), \(h=2g\) and equality, with the full symmetric range eliminating the additive constant.
The resulting first sum is that of the signed power product, whose quadratic factors give integral symmetric coefficients.
At the tuple of traces all equal to two, the real parts saturate the disk bound with the same sign, so every root equals \(\epsilon\).
Any new first difference with that product has \(j\ge2\) and again vanishes at this tuple.
Its power sum difference has oscillation at least \(4gj\) and at most \(8g\).
Equality at \(j=2\) would give full range \([-4g,4g]\) and absolute value \(4g\) there because every positive Chebyshev order takes value two at two.
Agreement there excludes this difference.
The polynomial identity extends to all complex inputs, and the signed powers multiply each positive root logarithm by \(\ell\) with multiplicity.
A constant rule has measure zero by the disk hypothesis.

### Total measure and strict records

Each trace coefficient is separately affine in the roots \(y_i\), so multiplication by \(\prod_i u_i^b\) clears every negative exponent.
For fixed other parameters the regularized circle averages of \(\tfrac12\log(|G|^2+\varepsilon^2)\) for this polynomial family \(G\) satisfy the submean inequality by integration.
They decrease to \(m(G)\) by monotone convergence after subtraction from a common local upper bound.
The regularization allows degree loss and value \(-\infty\) at zero specializations.
Successive disk maxima give \(m(G)\le0\) from the boundary value zero.
With \(0<|u_i|\le1\), removing the scalar costs \(-b\sum_i\log|u_i|=b\,m(P_c)\), also for \(b=0\).

At each degree bound the coefficient box at multiplicative measure at most two is finite and contains the constant two.
Failure of a gap would yield infinitely many strict decreases to zero.
Below \(\log 2\) a minimizer at a decrease is monic up to sign and has unit constant term after excluding a removable zero.
A proper factorization would give a smaller degree positive competitor.
Below the strict Smyth threshold the irreducible minimizer is reciprocal, with no fixed point of inversion, and grouping opposite powers gives integral trace coordinates.
If \(L=\mathbb Q(\alpha^n)\) were proper in \(K=\mathbb Q(\alpha)\), all extensions of a given embedding of \(L\) would give the same modulus on \(\alpha\).
For \(\gamma=\mathrm N_{K/L}\alpha\) this gives \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\) by grouping root logarithms.
The lower degree unit \(\gamma\) would have positive measure at most the record, which strict decrease forbids even at equality.
Changing the sign preserves the field of a power, so the specialized product in (1) is the minimal polynomial by monicity and degree.

For \(h<2g\) every monic integral irreducible factor of positive measure costs strictly more than \(\mu\), including each repeated copy.
The remaining monic rational factor has nonnegative measure.
Additivity and (2) give \(r\mu<m(H_{c_*})\le b\mu\) for \(r\ge1\) at any denominator, so \(r\ge b\ge1\) is impossible.
In particular the affine case permits no such factor.
For coefficients integer-valued on the full lattice, iterated forward differences give integral binomial coordinates and \(\prod_i\alpha_i!\) divides \(b!\) for \(\sum_i\alpha_i\le b\).
For an individual rational output, any content greater than one after least clearing would divide \(d_0\) and reduce that denominator.
The primitive polynomial therefore has total measure \(m(H_{c_*})+\log d_0\) with clearing cost \(\log d_0\), at least \(\log 2\) when \(d_0>1\).

### Examples and scope

In (15) the residue \((-c_1)^p-(-c_1)\) is a nonzero polynomial that vanishes on the prime field.
This proves both least denominator \(p=2g+1\) and lattice integrality.
The bound \(4g/p<2\) keeps the quadratic roots on the circle, and \(p\ge5\) gives \(2<2g\).
For both displayed inputs the sums of orders one and \(p\) vanish by rotation since \(g\) divides neither order.
The second input has \(g\) exterior roots of modulus \(((3+\sqrt5)/2)^{1/g}\), yielding the stated fixed total measure.
An integral quadratic of this form with positive measure has \(|U|\ge3\), giving the same lower threshold.
For the normalized derivative, repeated roots and the intervals between distinct roots account for all derivative roots by Rolle's theorem.
The lift at \(Y^g\) is integral, and at \(Y^g+Y^{g-1}\) its second coefficient \((g-1)/g\) forces least denominator \(g\) and primitive measure \(\log g\).

The product of the powered quadratics has separate trace degree at most \(n\), attained by the coefficient just below the leading one.
Symmetric elimination and the sum of real top squares give \(\deg A_n=2n\).
The two endpoint coefficients and the squared binomial sum give \(2\le A_n\le\binom{4g}{2g}\) on \(K_g\).
Reflecting exterior roots at the real input \(c_*\) preserves the boundary modulus and gives leading modulus \(e^{n\mu}\), so orthogonality gives \(A_n(c_*)\ge e^{2n\mu}\).
The perturbation tends uniformly to zero at the finitely many alternating nodes and preserves monicity, giving one root in each of the \(k\) intervals, including for \(k=1\).
At \(c_*\) the multiplier is one.
In the quartic control odd powers permute the primitive eighth roots, so \(A_n=2\) there and \(0<6/A_n(c_*)<1\) eventually along odd orders.
The affine weights follow by expanding each trace factor, sum to one even for complex traces and have the required interval interpretation for real parameters in \([0,1]\).

The comparisons with C904 v30, L501 and C1010 v6 and v9 use their stated scopes only.
In particular the minimum in C1010 v9 concerns integral reciprocal lifts with pairwise distinct signed powers at every positive order for \(g\ge4\).
The prescribed target construction assumes the target in advance.
The affine test leaves open how to force a monic integral factor of positive measure on shrinking records.
The argument supplies neither a uniform gap for all integer polynomials nor a sequence of positive measures tending to zero.

### Source evidence

I found the source evidence adequate for these uses.
I accepted complex factorization from the recorded Sha23 statements and the probability normalization from Den09.
After removal of the monomial at zero, Hay59 (1.2) applies with nonzero center value and gives the interior corrections to \(\log|F(0)|\) for the reduced polynomial.
Boundary zeros are logarithmically integrable and contribute zero correction, and a constant retains its leading logarithm.
This yields the total root sum without degree normalization.
I accepted the recorded Smy71 theorem for the record reduction since the roots are algebraic integers different from zero and one and the multiplicative measure is strictly below the cubic threshold on the tail.
I checked the cited local source inspections and the applications here.
I performed no fresh audit of the original external proofs or of the complete proofs of the contextual comparisons.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0904_v347.md#statement) | I checked the disk and specialization hypotheses, both degree bounds, all denominator ranges and the total measures. |
| [Finding](#finding) | [Power sums](../../claims/Yin_C_G0904_v347.md#reference) | I checked both integral references, the first differing coefficient and the restriction of (4) to nonzero modes. |
| [Finding](#finding) | [Support](../../claims/Yin_C_G0904_v347.md#support) | I checked the induction, both orbit endpoints and the signed average with repeated frequencies. |
| [Finding](#finding) | [Series](../../claims/Yin_C_G0904_v347.md#series) | I checked the disjoint partitions, factorials, truncation and the uniform bound in (8). |
| [Finding](#finding) | [Integral shift](../../claims/Yin_C_G0904_v347.md#shift) | I checked the shifted denominators, both cases for the first small power and the coefficients in (12). |
| [Finding](#finding) | [Equality](../../claims/Yin_C_G0904_v347.md#equality) | I checked the centered extremum, the degree equality and the contradiction at the common endpoint. |
| [Finding](#finding) | [Records and factors](../../claims/Yin_C_G0904_v347.md#records) | I checked (2), strict record descent, signed powers, factor multiplicity, integer values and denominator clearing. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G0904_v347.md#examples) | I checked both linear denominators, the two power sum controls and the positive measure thresholds. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0904_v347.md#limits) | I checked the prescribed lift, the failed lattice integrality and the affine interpolation test. |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0904_v347.md#origin) | I checked the distinction between an integral formula and a rule integral at a single input. |
| [Finding](#finding) | [C1010 v2](../../claims/Yin_C_G1010_v2.md#statement) | I checked the trace box, independent phases, multiplicities and the stated threshold comparison. |
| [Finding](#finding) | [C1010 v2 on exponents](../../claims/Yin_C_G1010_v2.md#roots) | I checked injectivity over the rationals and prime fields and integral elimination with separate degree bounds. |
| [Finding](#finding) | [C1010 v2 on orbits](../../claims/Yin_C_G1010_v2.md#orbit) | I checked the count obtained by choosing supports and signs. |
| [Finding](#finding) | [C1010 v3 on coefficients](../../claims/Yin_C_G1010_v3.md#coefficients) | I checked orthogonality in probability measure and the lower bound for modes with known denominator. |
| [Finding](#finding) | [C1010 v3 on signed averages](../../claims/Yin_C_G1010_v3.md#signs) | I checked (7) for maximal support and separately indexed equal frequencies. |
| [Finding](#finding) | [C1010 v2 on powers](../../claims/Yin_C_G1010_v2.md#powers) | I checked the Chebyshev recurrence and the degree and real coefficient estimates in (6). |
| [Finding](#finding) | [C934 v9](../../claims/Yin_C_G0934_v9.md#classification) | I checked the alternating average at the extreme frequencies and its equality case after centering. |
| [Finding](#finding) | [C904 v28 on the maximum principle](../../claims/Yin_C_G0904_v28.md#contraction) | I checked the parameter argument through degree loss and zero specializations. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment, reciprocal unit records and degree preservation for every positive power. |
| [Finding](#finding) | [C1010 v2 on integer values](../../claims/Yin_C_G1010_v2.md#binomial) | I checked the forward differences and the factorial divisor in (9). |
| [Finding](#finding) | [C904 v28 on derivatives](../../claims/Yin_C_G0904_v28.md#statement) | I checked the first normalized derivative and the degree of its lift. |
| [Finding](#finding) | [Sha23](../literature/Sha23/readme.md#polynomials) | I checked the recorded statements of Theorem 6.33 and Corollary 6.34 on page 54 of the May 2023 notes for complex factorization. |
| [Finding](#finding) | [Den09 on normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and probability integral in arXiv v1, §1, pages 1–2. |
| [Finding](#finding) | [Den09 audit on roots](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local derivation including the leading coefficient, zero roots, boundary roots and constants. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the boundary convention in the TIFR electronic edition, Part I, §1.2, pages 3–4. |
| [Finding](#finding) | [Smy71 on reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 for the irreducible minimizers in C933 v35. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded scope on pages 169–175 and the qualification on the coefficient lemma. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the norm and embedding counts in (17)–(19) as used by C933 v35. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#symmetric) | I checked Theorem 5.36 on page 100 as attribution for symmetric elimination in C1010 v2. |
| [Finding](#finding) | [C43 v2](../../claims/Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | I checked the recorded DLMF 18.5.1 normalization used in C1010 v2. |
| [Finding](#finding) | [MV226](../literature/MV226/Yin_U001.md#mv226-graeffe-transform) | I checked the integer coefficient and Landau bounds in version 1.0 at 25cfec7, §2, as comparisons for the real estimates. |
| [Finding](#finding) | [C904 v30](../../claims/Yin_C_G0904_v30.md#statement) | I checked the comparison with integral polynomial coefficients and roots on the circle. |
| [Finding](#finding) | [L501 v1](../../ledger/Yin_L_G0501_v1.md#universal) | I checked the larger output degree range for the comparison with individual factors. |
| [Finding](#finding) | [C1010 v6](../../claims/Yin_C_G1010_v6.md#statement) | I checked the stated threshold quantifiers for the contextual comparison. |
| [Finding](#finding) | [C1010 v9](../../claims/Yin_C_G1010_v9.md#statement) | I checked (1) for the comparison with the distinct signed powers class in dimensions at least four. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked only the scope of the cited continuation. |
| [Finding](#finding) | [Joint question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and unrestricted objective with the intermediate conclusion. |
