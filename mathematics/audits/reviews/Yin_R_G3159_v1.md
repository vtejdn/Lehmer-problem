---
author: Yin
---
# Packet intersection and the price of the same insertion in C928 v27

## Finding

I found no mathematical gap in [C928 v27](../../claims/Yin_C_G0928_v27.md#statement) at its stated scope.
At all but at most \(N_0(f,s,2L_0/(s\rho))\) targets, the intersection and the combined decoder error image for the actual sections each have dimension at least \(rb^n/4\) for every sufficiently large prime and every common mask tuple.
The insertion estimate assumes the stated price properties including (9).
The simultaneous construction also assumes the three transport inputs of v14.
With \(f=O(1/\mu)\) it gives one target per fixed price satisfying (1) and \(H(X_{i,m})-mH(U_{i-1})\le w(\Phi(7\mu/\log6)+\mu)\) for every \(1\le m\le m_*\).
This finding concerns the intermediate argument only and makes no Claim or Task decision.

At 2027-01-01T04:20 UTC I completed this review for Sheng Yin as an isolated Codex reviewer in a fresh context with no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0928_v27.md` with SHA-256 `D38196E446D59550051AF3141D65B89134E2309DC85EFFA78A9C5F9D86A9C7C7`.
I first read the candidate and the mathematical bodies of its necessary project inputs with assessments withheld and formed my findings without prior reviews, proposer discussion or defenses.
I then compared the selected decisions, the relevant findings, the source records and the specified local originals.
The mathematical bodies through the last nonblank line with one final newline reproduce the input digests of [R1674](Yin_R_G1674_v1.md#finding), [R1679](Yin_R_G1679_v1.md#finding), [R1683](Yin_R_G1683_v1.md#finding) and [R1684](Yin_R_G1684_v1.md#finding) for v4, v12, v13 and v14 respectively.
For v2 I reproduced the [R1672](Yin_R_G1672_v1.md#finding) digest by also omitting the two definition labels identified in its assessment history.
I checked the inferences below directly.

### Arithmetic and the test inputs

The Haar probability convention and the centered Jensen formula give the total natural logarithm after removing zero roots, whose monomial has modulus one on the circle.
A boundary zero of multiplicity \(h\) gives a locally integrable \(h\log|\theta-\theta_0|+O(1)\) and zero Jensen correction.
The interior corrections cancel precisely the negative root logarithms in the constant term, leaving the leading coefficient contribution and the exterior root sum with multiplicities.

The universal coefficient map for powering by \(\ell\) agrees modulo \(\ell\) with entrywise Frobenius by expansion in the roots, including the coefficient signs.
The binomial expansion improves agreement modulo \(\ell^a\) to agreement modulo \(\ell^{a+1}\) for \(a\ge1\), also at two.
Starting with the first congruence and iterating \(H_j-1\) times proves the trace divisibility by taking the negatives of the next-to-leading coefficients.
The positive representative gives the upper bound \(2H_j\) on the valuation even at zero residue.
On the integral branch the constant term of the monic reciprocal polynomial is one, so each root is a unit with residue degree at most \(d\).
Its order in the residue field divides \(L_d\).
The geometric quotient for the extra \(b_j\) powers reduces to \(b_j\), a unit at both arithmetic primes.
The torsion exclusion permits division and proves (4) even for colliding powers.

I checked the degree-ten expansion and obtained the successive signs \(-,+,-,+,-,-,+\) at the seven ordered points of v2, including \(f(73/36)=3275389/60466176\).
These give four interior trace roots and one exterior trace root below \(73/36\).
Modulo two the quintic has no root and has remainder \(x\) modulo the unique irreducible quadratic, so it is irreducible.
An interior embedding makes the quadratic discriminant negative, giving an irreducible degree-ten lift.
The exterior root has \(2+\mu^2\le2\cosh\mu<73/36\), as required.

On the monic reciprocal rational branch with least coefficient denominator \(\ell^h\), the maximum coefficient norm at \(\ell\) is multiplicative by reduction of normalized factors over a splitting field.
Thus the complete powered list contains an entry of denominator \(\ell^{hs' H_i}\) for the corresponding scale, with no other denominator prime.
Here \(s'\) is six at an unselected prime and seven or eight at the corresponding selected prime.
An extreme column takes the full \(t\)-th power of that entry.
The earlier stack and the infinite distinguished insertion have norm at least one.
The two possible subtractions cost at most \(2tH_i\log6\) in total even when the exceptional prime is selected, since keeping a negative trace valuation only increases the sum.
The lower coefficient \(6\log2-2\log6=\log(16/9)\) is positive and primitive clearing adds \(h\log\ell\) to the original root sum.
For cyclotomic padding each prime-to-residue-characteristic part of a torsion order survives reduction by the geometric sum test.
The two surviving parts together force the order to divide the recomputed \(L_d\).
The vanishing resultant leaves identical columns in each integral \(V_{j\ell}\), hence rank one also after symmetric powering, including padding that changes the reciprocity sign.

### Packet coverage and translation

The integral ghost recursion gives disjoint-slot addition without carries, homogeneous addition and bihomogeneous multiplication before reduction.
The slot shift under multiplication by \(p\) gives the integer map modulo \(p^s\).
The step recursion for the normal factor separates complementary slots after subtracting known products.
Each product has the sum of the steps in its Carnot degree.
Setting the left factor to the identity leaves the input monomial, and every term involving a left off-diagonal slot has strictly smaller remaining Carnot degree.
Pairing the selected dual functionals against the same monomials therefore gives a unitriangular principal submatrix even when the span of the tests is not invariant.
Their maximum Carnot degree is \(saqP_p\), within the ambient cutoff.
This proves the dimension \(b\), the common projection isomorphism and the target dimension \(rb^n\) away from the finite set of bad probe reductions.

There are \(W_0=s(s+1)(s+2)/6\) slots.
The cube estimates give the ratio at least \(((a-\tau)/(a+W_0/q))^{W_0}\).
Since \(W_0/q\le\tau\), the lower bound is at least \(1-2W_0\tau/a=1-\beta/4\).
The mean number of exterior indices is at most \(\beta n/4\), so the fraction with more than \(\beta n/2\) is at most one half.
This argument includes nonintegral thresholds and \(\beta n<1\).

The central translation changes only the full step-\(s\) entry.
A slot of level \(l\) of an integer linear combination of free Witt vectors is homogeneous of weight \(p^l\) whenever nonzero, including negative coefficients.
After fixing the mask, a weight in the free slots therefore costs at least \(s\) times that weight in the Carnot budget.
Extraction in the independent normal increment preserves the upper degree bound \(nL_0qP_p/s\).
At \(z_j+\Xi\), associativity puts the extra central increment immediately before the normal variable, still in normal form.
In each channel the combined weight of a term producing \(\Delta^{I_u}\) and increment weight \(v_u\) bounds the original coefficient index by \(|I_u|_{\rm sm}+v_u\).
A further escape from an interior index costs strictly more than \(\tau qP_p\).
The budget \(\rho nqP_p\) thus permits at most \(\beta n/2\) further escapes.
The bound holds term by term when the same formal variables occur in all channels.
No finite-field identity on values is used to infer a polynomial jet.

### The quotient and the scalar bound

The chosen \(r\)-dimensional spaces lie in direct sum by the tensor packet basis.
Their kernels under \(Q_i\) also lie in direct sum inside the intersection.
If each lost at least \(r/2\), their total loss would reach \(rb^n/4\).
Failure of (1) therefore gives a tuple with rank strictly above \(r/2\).
In (6) the quotient kills each coefficient of the entire prefix of differences, including \(j=i\), with the same mask tuple at every label.
Relations among the images of different summands cannot invalidate this implication.

In the column convention the power of \(e_1\otimes e_2-e_2\otimes e_1\) has entry \((-1)^h\binom th\) at \((h,t-h)\).
Applying the matrix in both factors multiplies the tensor by the \(t\)-th power of the determinant.
For \(p>t\) every antidiagonal coefficient survives.
Write \(B=G_0(z_i)\), whose rank \(d_B>r/2\) follows from invertibility of \(\rho_t(V_{i0})\).
The \(d_B\)-dimensional image of \(\Omega_tB^{\mathsf T}\) loses at most \(r-d_B\) dimensions under \(B\), giving rank at least \(2d_B-r>0\) for the product.
An off-diagonal entry is allowed, which matters for odd \(t\).
The terms above the weight cutoff form an ideal in the increment ring, so multiplying the jet matrices and transposing preserves the congruence.
For the same entry in the two products, (6) gives \(R_{j0}^t h\equiv(u_{j2}^2R_{j2})^t g\), hence \(g-\xi_jh\equiv0\) with \(\xi_j=(R_{j0}/(u_{j2}^2R_{j2}))^t\).
The square comes from the two-dimensional determinant.
The valuation of \(\xi_j\) at two equals a fixed constant minus \(2te_{j2}\), strictly decreasing since \(H_{j+1}>2H_j\).
All fixed denominators, determinants and nonzero ratio differences survive at sufficiently large certificate primes.

I checked the scalar argument of v12 with \(T_i=nq\), \(A=2L_0/s\) and \(\rho T_i\ge2\).
The two scalar entries have degree at most \(AT_iP_p\), and the chosen \(h\) is nonzero at the target.
This use needs no bound on the number of quotient rows as \(p\) varies.
In the last-slot projection the sign in \(D_x=\partial_x-x^{p-1}\partial_Y\) gives \(D_x^p=\partial_Y\) since \(-(p-1)!=1\) in the field.
For \(b_0=\deg_Y F<p\) a premature dependence would give a stable span containing \(b_0+1\) distinct derivative degrees.
The translation determinant is consequently nonzero and independent of \(Y\).
For degree and index factors \(a',\delta\), the columns \(j\le\delta/4\) each retain at least \(\delta P_p/4\) when \(b_0/p\le\delta/2\).
The determinant costs at most \(32\max(1,a'/\delta)^2\) in the new ratio, using \(b_0+1\le2a'\) when some columns are omitted.
Shortening \(l\) vectors costs at most \(l(P_p-1)\) in extraction weight before taking the Frobenius root.
The exponent \(\lceil2l/\delta\rceil\) thus costs at most a doubling in the ratio.
At length one \(\lceil lp/\delta\rceil\) gives a nonzero equation of degree at most \(la'/\delta+a'/p\).

On the triangular cover, monic reduction never increases total degree.
The finite coefficient minor from a rational simple branch excludes proper factors of smaller total degree after all large reductions.
The translated Jacobian has invertible constant term on each selected fibre.
Solving successively for Witt differences preserves minimum weight \(p^j\) in level \(j\), including the Frobenius power of that Jacobian.
With the notation of v12, the multiplication determinant cancels all basis degree differences.
Clearing by \(\Delta^{\lfloor M\rfloor}\) gives component norm degree at most \(e(2DL+1)\lfloor M\rfloor\) and index at least the labelled branch order since all other branches are regular.
This degree is below \(pP_p\) for the fixed data at large primes.
Vanishing derivatives through \(P_p\) then force each characteristic coefficient to be independent of level \(j\) by descent through powers up to \(p^{s-j}\) in that slot.
The rational branch forces an algebraic constant to lie in the base field.
When \(g/h\) is nonconstant, a nonzero cross derivative of order at most \(P_p\) retains index greater than \((\rho T_i-1)P_p\) at earlier labels without dividing by \(h\) there.
For a constant quotient, \(h\) itself has the required order.
The derivative allowance \(2(d+2DL+1)P_p\) and \(\rho T_i\ge2\) give exactly the ratio bound in v12 (8).
A full column minor of the fixed rational evaluation matrix would persist modulo all large primes, so the exceptional equation descends to characteristic zero.
Grouping by multiplicity and derivative factor gives at most \(B_*^2\) groups per component.
A generic line through each simple point avoids multiple roots and the old discriminant by coprimality after inverting the line parameter, with the simple origin checked separately.
This preserves all simple fibres for the next projection.
The bound \(D(1+B_*)\) in dimension one and the at most \(D\) classes at each step give v12 (9).

Repeated labels cannot both succeed when the later target requires distinct ratios.
The recursion allows different unbounded sets of primes and fresh polynomial pairs for each target.
Thus it bounds even the targets admitting a bad mask at arbitrarily large primes, with the tuple and the extracted entry chosen anew each time.
Taking the maximum of the remaining finitely many thresholds proves the asserted uniformity.

### Decoder errors and specialization

The map \(J_i\) is an isomorphism by the packet projection and the injective probe.
On the intersection its value is the difference of the two error values, proving (7) for their combined image and hence for the sum of ranks.
The inverse sections cover exactly the packets.
Allowing the identity on the exceptional channels and adding all the difference columns covers exactly \(\mathcal W_i\).
The target uses just the empty exceptional set and the difference test uses only a prefix, both included in (8.6).
The lower bound concerns these combined errors before the operations of §12.
It gives no comparable bound for an individual difference or the final contracted tensor.

For the perturbation assertion the same simplex estimates give \(\dim V/b\le((L_0+W_0/q)/a)^{W_0}\).
Tensoring a change in one factor multiplies its distance by the product of the other dimensions.
Projection modulo the changed sum bounds each directed loss by the sum of the individual losses.
At fixed list size and channel count this changes each of the three ranks by \(o(rb^n)\).
A kernel of the changed target map can cost at most its dimension in (7).
Uniform perturbation over varying masks would require the stated small distances along those choices.

### The two-place estimate

Every transport matrix has a unit entry at each finite prime after primitive scaling, possibly in a different position at each prime.
The masks copy each product entry once.
Disjoint probe blocks give finite norm one for the earlier stack and the distinguished block.
Each alternative has an extreme entry \(u_{i\ell}^t\) and this scalar divides every entry.
Disjoint position tags now give (8) exactly, including the Euclidean factor \(\sqrt m\) and \(m=1\).
In particular \(D_{i,m}\ge0\), \(A_\ell>0\) and \(Y_\ell\) has unit norm at \(\ell\).
Keeping just words with one specified new block and earlier blocks elsewhere is one restriction at \(M\), so \(H(Y_\ell)\le mH(U_i)\).

For a common power \(k\), \(c=\lceil k\theta\rceil\) lies between one and \(k\).
The omitted words have at least \(c\) errors, giving residual log norm at most \(-k\theta A_\ell\) with no finite-place counting loss.
The retained sum is nonzero by strict approximation to a unit.
For a fixed set of \(j<c\) copies of \(X\), selecting \(h\) further positions for \(-Y_\ell\) gives the sign \((-1)^h\) and multiplicity \(\binom{k-j}{h}\) through \(h=c-1-j\).
Collecting first permits scalar invariance on the resulting coefficient, with a zero coefficient discarded.
For \(u=j/k<\theta\) the binomial cost is at most \(k(1-u)\Phi(u)\), including \(j=0\).
The derivative \(-\log u/(1-u)^2\) is positive and \(\Phi\) is continuous at zero.
Under strict failure of (2) at its first inequality, choose \(\theta>x\) with both normalized gaps above \(\Phi(\theta)\).
The decay per copy in the exponential sum is at least \((1-\theta)(\min g_\ell-\Phi(\theta))>0\).
The prefactor \(k+1\) absorbs at most half that rate eventually, leaving the stated positive price saving after multiplication by \(w\).
Both primes use the same powers, and \(\theta(A_2+A_3)>D_{i,m}\) contradicts (9).
This proves (2) only in the specified range \(x<1\).

### Modified transports and one target

The choices of \(L_-,L_+\) give initial leakage at most \(e^{-\lambda B}\) and subsequent expansion and inverse leakage at most \(e^{-(\kappa+1)B}\) each.
The translated central side loses at most \(e^{-(10s-3)\mathcal H_j/k_0}\le e^{-(\kappa+1)B}/2\).
The combined loss for the second expansion, permutation and inverse is at most \(e^{-\kappa B}/2\) for \(B\ge\log5\).
For \(q\ge2/\sigma\) the bounds \(\sigma q/2\le\nu\le\sigma q\) give \(L_0\sigma^{-2}\le K\le3L_0\sigma^{-2}\).
Thus \(K^n\ge N\), while \(L_+\ge64s(\kappa+1)B\) makes \(M_+>2K\) possible.

I checked the Hermite shift using truncated polynomial residues.
For \(p>2K\) all nodes are distinct and the product vanishing at every other old node is a unit at every shifted node.
Each single-node block is invertible.
Reserving \(\lceil L_0q/\nu\rceil\) nodes leaves the triangular independent sample columns of v14 (5).
Returning from aperture \(a+\sigma\) costs at most \(K\nu(b_\sigma-b)\) on each side.
The leakage from reserved nodes, enlarged packets and wraparound is bounded by \(2\sigma+8W_0\sigma/a+6L_0e^{4\kappa B-L_+}\), eventually at most \(e^{-\kappa B}/2\).
The common first discrepancy still factors through its original quotient, and the second has the separate rank bound of v14 (10).
The two estimates concern the transport into the sections.

At the formal specialization \(\omega=0\), the \(K\) old masks selected by different shifted nodes are distinct in the cyclic first coordinate.
Each label retains independent rows by the invertible node blocks, and the distinct words give disjoint input supports across labels.
Multiplying a full row minor for each of the \(m_+^n\) mask tuples gives degree at most \(m_+^n nN(D'/m_+)^n=nN(D')^n\).
One positive integer through \(1+nN(D')^n\) avoids all zeros.
The minors and the invertible transports then survive simultaneously outside finitely many primes, also after primitive normalization.

The common denominator \((K!)^{2\nu}\) and the coefficient sums of the cardinal polynomial and its truncated inverse give the row height bound \(10K\nu\log(2+2K)\le C_Hq\).
The initial and two subsequent expansion costs give \(C_{\rm tot}q\mathcal H_j/k_0\) using \(L_j\le10r_0\mathcal H_j/k_0\).
The weight adds at most \(\log(1+nN(D')^n)\).
The product formula bounds the primitive log maximum by this total and the Euclidean conversion adds at most \(\log D'\).
After summing and dividing by \(tH_j\), the expansion, Hermite shift and combined weighting and norm conversion cost at most \(\mu/4,\mu/4,\mu/8\) respectively by \(t\ge\gamma nq\) and the chosen lower bounds.
The last allowance is possible since the path lengths and their finite product are polynomially bounded in \(q\) after fixing the list.

The powered coefficient one-norm is at most \(2^d e^{s_\ell H_j\mu}\).
Each symmetric column has one-norm bounded by the \(t\)-th power of the maximum original column sum.
Using \(\log(t+1)\le t\log2\), the worst prime rate is at most \(8/6+2\log3+0.01<3.6\).
This permits \(4k_0+1\) signed digits per entry plus the common base, since the base is at least \(e^{H_j/k_0}\) and at most \(e^{2\mathcal H_j/k_0}\).
The earlier stack rate stays below four since \(3.6+0.01+5/32+\log(4N)/(2tH_{i-1})<4\).
The spacing bounds the combined cost of all earlier factors by \(\mu/4\) in units of \(tH_i\).
The coefficient overhead and tag cost at most \(\mu/8\).
Adding to \(6\mu+5\mu/8\) gives \(7\mu\), strictly below \(\log6\) even at \(\mu=1/6\).
This verifies both the sign and the bound on \(x\).

The constants before \(k_0\) are independent of the list and \(\mu\), so the least allowed integer gives \(f=1+12(4k_0+1)=O(1/\mu)\).
The finite maximum \(N_*\) precedes \(n\), and the factor \(e^{900nB}\) dominates the linear cost \(L\) along the allowed multiples.
The schedule can then meet all lower bounds before \(q,t\) and the certificate prime are chosen.
Deleting masks and projecting one difference onto the distinguished rows recovers the \(LM\) and \(MT\) wires of sizes \((D')^n\) and \(r\).
Conversely one map at \(M\) produces all blocks using the copied input and the two \(MT\) indices.
Compared with \(P_0\), the cost increases by at most \(|AL|n\log m_-+|MT|(n\log m_++\log3)\le wL\), since the width dominates the diameter even for a segment.
The nonnegative increments telescope, so after removing at most \(N_*\) indices one increment costs at most \(wL/(N-1-N_*)\).
Multiplying by any \(m\le m_*\) costs at most \(w\mu\) by (10).
Monotonicity and the expansion \(\Phi(x)=O(x\log(1/x))\) at zero give (3) and its stated asymptotic for that one target.

### Source completeness and limits

I checked the cited passages in the local originals and found adequate identification for the uses made here.
Den09 v1 supplies the integral normalization.
The root formula is a deduction using Hay59 (1.2) with the boundary argument.
McM02 supplies the polynomial in the first row of Table 6.
I used no classification theorem or identification with a degree-normalized height.

In Ope26l of 11 December 2026 I checked the normal and dual coordinates, the elementary line argument, the stated box expansion and its supporting interpolation estimates, the decoder, the stack and the subsequent test.
The source sections on p. 40 are at \(\iota(y_{ju})m_u=m_u\iota(y_{ju})\).
The three inputs of v14 match Lemmas 6.2, 7.2 and 7.1 at the indicated scales.
I retain their explicit conditional role.
Definition 8.1 by itself permits abstract sections.
The obstruction here uses the coefficient spaces and does not establish a lower bound for a different choice of sections.

For the earlier price, I checked Ope26k of 9 December 2026, Theorem A.1 (1)–(3), against Ope26l Theorem 9.1 and checked the argument of Lemma 9.2 conditional on that theorem.
In the lemma a fixed small scale absorbs the excess norm of each price-saving summand, with bounded folding cost at fixed sites.
Dividing by the power and summing the expected bounds contradicts the product inequality for a negative weighted residual sum.
Over \(\mathbb Q(\mathrm i)\) the places above each rational place have total weight one.
Taking zero as the subtracted tensor at infinity leaves the sum per copy \(D_{i,m}-a_2-a_3\) for the application here.
The finite places outside the selected set are integral.
This establishes the implication for that common functional subject to its existence.

The three 30 December 2026 PDF hashes match the local edition records for commit `a2bbc6fd79ca59f967fa6599169d1e688ca75185`.
I used the originals for the statements.
In Paper I admissibility includes the whole-array test \(0<\|R_hD\|_2<2^{h-1}\) and factor \(4h\) for \(h\ge2\).
Theorem 2.2 applies as a premise to the extension of that price at the fixed placement over \(\mathbb Q\).
The log norms of \(X\) vanish at every finite place and its height is its log norm at infinity, giving (9).
The planar Gaussian width equals half the perimeter by the variation of the projection around the hull, with a segment traversed twice.

For the separate deduction from Theorem 3.1 the scale and laws precede the limit in \(k\).
Strict approximation gives \(\ell_\ell(Z_{\ell,k})=0\).
The ordinary sum bound on the residual and integral folding at the local price give
\[
 P_\lambda(X)\le H(X)+\max\{-\delta,-\lambda a_\ell+w\log(2)/k\}+w\log(2)/k .
\]
Taking \(0<\lambda<\delta/\max(a_2,a_3)\) forces a deficit at least \(\lambda a_\ell\) on the support in the limit.
Nonnegativity elsewhere and (3.2) imply (9).
These are separate conditional uses of the source statements.
I did not audit the existence proofs or assume independence of their constructions.

Paper I Proposition 8.6 gives **generic** joint surjectivity on a marked level for disjoint regular conditions within the width budget.
I read the reference to surjectivity in v27 in that sense only.
In VII.A the section quotient reverses the dual inclusion.
The individual containment estimate needs additional lower arrays of controlled total rank to imply exhaustion at a receiving prime.
The graph and folded comparisons retain their harmonic colength tests, order margins and fixed inventory.

In VII.B the contact flag uses the dual lattice, interpolation inclusion and a bound on limiting positive rank mass.
The dual jets add, so the primal column has an intersection of kernels.
For each matched test, exactness gives the kernel \(K_e^X\otimes Y+X\otimes K_e^Y\) on the common input.
Equality of the two cuts uses good split primes, common returns with zero residual displacement and sufficient width for both in the regular lag limit at fixed measuring prime.
The fixed-prime comparison needs the exact action, linear approximation and integral interval data.
The varying-prime comparison needs the separated system, a distinct fixed split prime for ordinary tests and the uniform margins.
In (65.1) the regular speed limit is inside the lag limit, with the measuring-prime limit outermost, at each earlier speed.
I checked these statements at their application interfaces only.

For two maps into one space the sum of their ranks minus the rank of their concatenation is the intersection dimension.
The same subtraction works up to \(o(1)\) after normalization by \(rb^n\) when all three comparisons use the same target, units and limit order.
There is no realization of those maps with the required old arrows supplied here, and rank agreement alone gives no integral lift.
The obstruction excludes vanishing relative combined decoder errors at the indicated targets.
I treated the S12 calibration and the S17 reconsideration condition in v27 as motivation only.
The price result is an upper estimate, and neither estimate resolves the unrestricted total Mahler measure question.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v27 simultaneous estimates](../../claims/Yin_C_G0928_v27.md#statement) | I checked (1)–(3), the fixed data, mask and price quantifiers and all conditional hypotheses. |
| [Finding](#finding) | [v27 question](../../claims/Yin_C_G0928_v27.md#origin) | I checked which earlier obstruction and insertion the comparison concerns. |
| [Finding](#finding) | [v27 arithmetic](../../claims/Yin_C_G0928_v27.md#data) | I checked the full powered lists, integral traces, valuations, labels and rank after reduction. |
| [Finding](#finding) | [v27 packet images](../../claims/Yin_C_G0928_v27.md#packets) | I checked the dual coordinates, projection and both spaces in (5), including the target differences. |
| [Finding](#finding) | [v27 coverage](../../claims/Yin_C_G0928_v27.md#interior) | I checked the simplex constants, tuple count, free degree and translated coefficient budget. |
| [Finding](#finding) | [v27 quotient](../../claims/Yin_C_G0928_v27.md#quotient) | I checked the strict rank threshold, (6), the scalar pair and uniformity over masks. |
| [Finding](#finding) | [v27 decoder errors](../../claims/Yin_C_G0928_v27.md#errors) | I checked (7), the section parametrizations and the distance estimate with its injectivity condition. |
| [Finding](#finding) | [v27 insertion](../../claims/Yin_C_G0928_v27.md#insertion) | I checked the four sites, disjoint tags, restriction and exact norms in (8). |
| [Finding](#finding) | [v27 price assumptions](../../claims/Yin_C_G0928_v27.md#price) | I checked (9) and the three conditional ways of obtaining it. |
| [Finding](#finding) | [v27 powers](../../claims/Yin_C_G0928_v27.md#powers) | I checked the truncation, collected coefficients, entropy cost and simultaneous saving. |
| [Finding](#finding) | [v27 parameters](../../claims/Yin_C_G0928_v27.md#choices) | I checked the order of choices, digit count, matrix costs and constants in (10)–(11). |
| [Finding](#finding) | [v27 one target](../../claims/Yin_C_G0928_v27.md#target) | I checked both wire comparisons in (12), deletion of exceptional targets and the estimate for every length. |
| [Finding](#finding) | [v27 section comparison](../../claims/Yin_C_G0928_v27.md#sections) | I checked the three ranks, the direction of the maps and the source restrictions on specialization. |
| [Finding](#finding) | [v27 scope](../../claims/Yin_C_G0928_v27.md#limits) | I checked the example, denominator reversal, padding and limits on recovery. |
| [Finding](#finding) | [v2 probe scope](../../claims/Yin_C_G0928_v2.md#statement) | I checked the monic reciprocal convention on the rational branch. |
| [Finding](#finding) | [v2 probe schedule](../../claims/Yin_C_G0928_v2.md#parameters) | I checked the degree factors, allowable multipliers and lower bounds in (3). |
| [Finding](#finding) | [v2 probe matrices](../../claims/Yin_C_G0928_v2.md#probes) | I checked the denominator entry, residue branches and unnormalized symmetric columns in (4). |
| [Finding](#finding) | [v2 position map](../../claims/Yin_C_G0928_v2.md#tensors) | I checked the tag placement and extraction used with the modified transports. |
| [Finding](#finding) | [v2 trace valuations](../../claims/Yin_C_G0928_v2.md#height) | I checked (7)–(8), extreme entries and both selected primes. |
| [Finding](#finding) | [v2 coefficient costs](../../claims/Yin_C_G0928_v2.md#archimedean) | I checked (10) at power one and at the chosen symmetric power. |
| [Finding](#finding) | [v2 rational control](../../claims/Yin_C_G0928_v2.md#denominator) | I checked the complete-list norm and single counting of the exceptional prime. |
| [Finding](#finding) | [v2 orders](../../claims/Yin_C_G0928_v2.md#torsion) | I checked residue exponents, geometric sums and the rank drop. |
| [Finding](#finding) | [v2 degree ten](../../claims/Yin_C_G0928_v2.md#example) | I checked the trace substitution, signs, irreducibility and measure interval. |
| [Finding](#finding) | [v2 digits](../../claims/Yin_C_G0928_v2.md#order) | I checked the twelve underlying entries, base and padding before the power choice. |
| [Finding](#finding) | [v4 Witt laws](../../claims/Yin_C_G0928_v4.md#witt) | I checked the ghost recursion, integer map, complementary slots and both gradings. |
| [Finding](#finding) | [v4 formal jets](../../claims/Yin_C_G0928_v4.md#derivatives) | I checked the index convention and composition and product rules. |
| [Finding](#finding) | [v4 projection input](../../claims/Yin_C_G0928_v4.md#projection) | I checked the pointwise implication used in the scalar descent. |
| [Finding](#finding) | [v4 last slot](../../claims/Yin_C_G0928_v4.md#columns) | I checked the derivative sign, first dependence and column count. |
| [Finding](#finding) | [v4 shortening](../../claims/Yin_C_G0928_v4.md#shortening) | I checked Frobenius extraction and the ratio after reducing the length. |
| [Finding](#finding) | [v4 rational functions](../../claims/Yin_C_G0928_v4.md#span) | I checked the vanishing derivative test on reduced quotients. |
| [Finding](#finding) | [v12 separate targets](../../claims/Yin_C_G0928_v12.md#statement) | I checked all hypotheses of (1) for the two scalar entries. |
| [Finding](#finding) | [v12 base equation](../../claims/Yin_C_G0928_v12.md#projection) | I checked (2), its constants and the allowed prime threshold. |
| [Finding](#finding) | [v12 simple fibres](../../claims/Yin_C_G0928_v12.md#cover) | I checked monicity, basis degrees and the separating linear form. |
| [Finding](#finding) | [v12 large reductions](../../claims/Yin_C_G0928_v12.md#stable) | I checked persistence of the simple-branch coefficient minor. |
| [Finding](#finding) | [v12 component](../../claims/Yin_C_G0928_v12.md#field) | I checked the field degree and inverse Jacobian bound. |
| [Finding](#finding) | [v12 lifted jets](../../claims/Yin_C_G0928_v12.md#lift) | I checked uniqueness and the minimum weights of Witt differences. |
| [Finding](#finding) | [v12 derivative cost](../../claims/Yin_C_G0928_v12.md#derivatives) | I checked (5)–(6) on each retained branch. |
| [Finding](#finding) | [v12 component norm](../../claims/Yin_C_G0928_v12.md#norm) | I checked the degree, branch index and constancy criterion (7). |
| [Finding](#finding) | [v12 one scalar target](../../claims/Yin_C_G0928_v12.md#one-target) | I checked the two alternatives, the ratio in (8) and the rational evaluation minor. |
| [Finding](#finding) | [v12 dimension descent](../../claims/Yin_C_G0928_v12.md#next-cover) | I checked grouping and preservation of all simple fibres. |
| [Finding](#finding) | [v12 uniform count](../../claims/Yin_C_G0928_v12.md#recursion) | I checked (9) at the empty initial cover and the use of separate prime sets. |
| [Finding](#finding) | [v13 alternating tensor](../../claims/Yin_C_G0928_v13.md#invariant) | I checked (4) with two factors and its transpose convention. |
| [Finding](#finding) | [v13 ratio separation](../../claims/Yin_C_G0928_v13.md#arithmetic) | I checked (6) and the squared scalar in the determinant. |
| [Finding](#finding) | [v13 earlier decoder](../../claims/Yin_C_G0928_v13.md#packets) | I checked the comparison with the exact recovery test on the actual sections. |
| [Finding](#finding) | [v14 transport scope](../../claims/Yin_C_G0928_v14.md#statement) | I checked the separation of row independence, transport bounds and decoder requirements. |
| [Finding](#finding) | [v14 transport assumptions](../../claims/Yin_C_G0928_v14.md#inputs) | I checked the exact packet, line and expansion hypotheses. |
| [Finding](#finding) | [v14 discrepancy](../../claims/Yin_C_G0928_v14.md#discrepancy) | I checked the common projection and composition formula (3). |
| [Finding](#finding) | [v14 row height](../../claims/Yin_C_G0928_v14.md#transport-height) | I checked the norms and product estimate before clearing denominators. |
| [Finding](#finding) | [v14 boxes](../../claims/Yin_C_G0928_v14.md#expansion) | I checked both directions of the assumed expansion and path dependence. |
| [Finding](#finding) | [v14 transport parameters](../../claims/Yin_C_G0928_v14.md#choices) | I checked the scales and the fixed constants preceding the digit and list sizes. |
| [Finding](#finding) | [v14 initial maps](../../claims/Yin_C_G0928_v14.md#initial) | I checked (4), the common first map and the central permutation cost. |
| [Finding](#finding) | [v14 Hermite shift](../../claims/Yin_C_G0928_v14.md#nodes) | I checked the invertible blocks, dimension loss and height constants (5)–(6). |
| [Finding](#finding) | [v14 mask ordering](../../claims/Yin_C_G0928_v14.md#modification) | I checked (7), the cyclic reindexing and common fibres. |
| [Finding](#finding) | [v14 row selection](../../claims/Yin_C_G0928_v14.md#independence) | I checked the formal specialization, degree of the product of minors and common integer (8). |
| [Finding](#finding) | [v14 two discrepancies](../../claims/Yin_C_G0928_v14.md#errors) | I checked (9)–(10), including the shared kernel and the separate rank bound. |
| [Finding](#finding) | [v14 normalized cost](../../claims/Yin_C_G0928_v14.md#height) | I checked the bound before (12), polynomial size and primitive scaling. |
| [Finding](#finding) | [v14 masked tensor](../../claims/Yin_C_G0928_v14.md#placement) | I checked (13)–(14) and the Euclidean conversion per channel. |
| [Finding](#finding) | [v14 block placement](../../claims/Yin_C_G0928_v14.md#slices) | I checked the earlier stack, padding and one-site extraction from the enlarged stack. |
| [Finding](#finding) | [v14 signed sum](../../claims/Yin_C_G0928_v14.md#lehmer) | I checked (15) and the earlier stack rate used in (11) of v27. |
| [Finding](#finding) | [v14 input controls](../../claims/Yin_C_G0928_v14.md#controls) | I checked both the prime-power denominator and cyclotomic cases. |
| [Finding](#finding) | [Individual objective](../../tasks/Yin_T_G0001_v1.md#contract) | I compared the metric and unrestricted scope only. |
| [Finding](#finding) | [Common objective](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the total measure convention and the scope left outside this result. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | I checked (3) at the exponent used in the trace congruence. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | I checked the contraction at both primes with arbitrary multiplicities. |
| [Finding](#finding) | [C901 v315](../../claims/Yin_C_G0901_v315.md#slopes) | I checked only the Gauss maximum identity used in the denominator control. |
| [Finding](#finding) | [C910 v8](../../claims/Yin_C_G0910_v8.md#finite-primes) | I checked the bound on the residue degree of an individual unit. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and logarithm convention against v1, pp. 1–2. |
| [Finding](#finding) | [Den09 deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the leading coefficient, multiplicities and unit-circle terms. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula and the boundary argument underlying the deduction. |
| [Finding](#finding) | [McM02 U002](../literature/McM02/Yin_U002.md#small-canonical-spectrum) | I checked the identification of Table 6, row one only. |
| [Finding](#finding) | [Ope26k U001](../literature/Ope26k/Yin_U001.md#ope26k-u001) | I checked the stated global and local prices and the recorded scope of the comparison. |
| [Finding](#finding) | [Ope26l U001](../literature/Ope26l/Yin_U001.md#ope26l-u001) | I checked the conditional proof scope for Lemma 9.2 under Theorem 9.1. |
| [Finding](#finding) | [Paper I price locator](../literature/Ope26af/readme.md#price) | I compared the definition and the simultaneous height premise to the original. |
| [Finding](#finding) | [Paper I local locator](../literature/Ope26af/readme.md#local) | I checked the stated local laws and generic interpolation qualification. |
| [Finding](#finding) | [VII.A locator](../literature/Ope26ag/readme.md#sections) | I compared the ordinary section and local test descriptions with the fixed edition. |
| [Finding](#finding) | [VII.B locator](../literature/Ope26ah/readme.md#specialization) | I compared the two orders and joint kernel description with the fixed edition. |
| [Finding](#finding) | [Den09 p. 1](../../literature/pdf/Den09.pdf#page=1) | I checked the definition of the logarithmic integral in §1. |
| [Finding](#finding) | [Hay59 PDF p. 8](../../literature/pdf/Hay59--tifr17.pdf#page=8) | I checked (1.2) and the treatment of boundary zeros on printed pp. 3–4. |
| [Finding](#finding) | [McM02 PDF p. 30](../../literature/pdf/McM02.pdf#page=30) | I checked the coefficients of the polynomial on printed p. 180. |
| [Finding](#finding) | [Ope26k p. 6](../../literature/pdf/Ope26k.pdf#page=6) | I checked the premises from Theorem A.1 (1)–(3). |
| [Finding](#finding) | [Ope26l p. 28](../../literature/pdf/Ope26l.pdf#page=28) | I checked §§6.1–6.3 for normal slots, left translation and the dual spaces. |
| [Finding](#finding) | [Ope26l p. 29](../../literature/pdf/Ope26l.pdf#page=29) | I checked the interfaces of Lemmas 6.2, 7.1 and 7.2 and the interpolation arguments through p. 37. |
| [Finding](#finding) | [Ope26l p. 30](../../literature/pdf/Ope26l.pdf#page=30) | I checked the dimension estimate and the two simplex bounds. |
| [Finding](#finding) | [Ope26l p. 38](../../literature/pdf/Ope26l.pdf#page=38) | I checked (8.4)–(8.6) for the actual test domains and the full set of labels. |
| [Finding](#finding) | [Ope26l p. 40](../../literature/pdf/Ope26l.pdf#page=40) | I checked the order of the translated output masks and the sections in §8.2. |
| [Finding](#finding) | [Ope26l p. 42](../../literature/pdf/Ope26l.pdf#page=42) | I checked the common functional, weights and direct sum rule on pp. 41–42. |
| [Finding](#finding) | [Ope26l p. 43](../../literature/pdf/Ope26l.pdf#page=43) | I checked Lemma 9.2 with the specified finite places and zero subtraction at infinity. |
| [Finding](#finding) | [Ope26l p. 51](../../literature/pdf/Ope26l.pdf#page=51) | I checked the wire construction and the extraction in §11 on pp. 50–52. |
| [Finding](#finding) | [Ope26l p. 53](../../literature/pdf/Ope26l.pdf#page=53) | I checked where the test uses the decoder and later contractions on pp. 53–57. |
| [Finding](#finding) | [Ope26af p. 14](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=14) | I checked Definition 2.1, the Euclidean width and the array norms on pp. 13–14. |
| [Finding](#finding) | [Ope26af p. 15](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=15) | I checked (2.3)–(2.4) as a premise at two places over the rationals. |
| [Finding](#finding) | [Ope26af p. 25](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=25) | I checked the support, direct sums and expected deficits in (3.1)–(3.2). |
| [Finding](#finding) | [Ope26af p. 151](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=151) | I checked the generic joint evaluation and disjointness assumptions of Proposition 8.6. |
| [Finding](#finding) | [Ope26ag p. 3](../../literature/pdf/Ope26ag--atc-2026-12-30.pdf#page=3) | I checked Theorem 1.1 and the receiving-prime restriction on pp. 3–4. |
| [Finding](#finding) | [Ope26ag p. 131](../../literature/pdf/Ope26ag--atc-2026-12-30.pdf#page=131) | I checked Proposition 12.5 with the two graph comparisons on pp. 121–122. |
| [Finding](#finding) | [Ope26ag p. 328](../../literature/pdf/Ope26ag--atc-2026-12-30.pdf#page=328) | I checked the ranges and the lower array requirement in Theorem 36.2. |
| [Finding](#finding) | [Ope26ag p. 342](../../literature/pdf/Ope26ag--atc-2026-12-30.pdf#page=342) | I checked both folded counts and the strict margins in Proposition 37.3. |
| [Finding](#finding) | [Ope26ah p. 2](../../literature/pdf/Ope26ah--atc-2026-12-30.pdf#page=2) | I checked the two orders in Theorem 1.1 on pp. 2–3. |
| [Finding](#finding) | [Ope26ah p. 21](../../literature/pdf/Ope26ah--atc-2026-12-30.pdf#page=21) | I checked the hypotheses for the dual flag in Lemma 4.1 on pp. 21–22. |
| [Finding](#finding) | [Ope26ah p. 335](../../literature/pdf/Ope26ah--atc-2026-12-30.pdf#page=335) | I checked the primal kernel (45.1) and the width and lag conditions of Proposition 45.1 on pp. 335–336. |
| [Finding](#finding) | [Ope26ah p. 474](../../literature/pdf/Ope26ah--atc-2026-12-30.pdf#page=474) | I checked the specified quivers, projected equations and order of limits in (65.1). |
