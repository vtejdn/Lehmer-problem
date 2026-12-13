---
author: Yin
---

# Common and compatible targets on the same full powers

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-12T20:50 UTC I found the [fixed candidate](../../claims/Yin_C_G0917_v23.md#statement) mathematically sound, including (1)–(23) and the [integer control](../../claims/Yin_C_G0917_v23.md#reducible).
I recommend acceptance at the stated scope with the exact comparison argument identified below.
I found no unresolved mathematical premise.
The rational sequence separates the two cost tests, and the squarefree integer example excludes a uniform common-target bound at its fixed measure on the enlarged class.
Neither supplies a shrinking sequence of primitive integer measures or proves a gap in the [common contract](../../tasks/Yin_T_G0002_v1.md#contract) adopted by [G0001](../../tasks/Yin_T_G0001_v1.md#task-coordination).
This finding makes no adoption or completion decision.

Yin is the record author.
I am a separate Codex reviewer outside proof development.
I received the fixed input and the checking instructions without proposer discussion, defense or a prior verdict on it.
I worked through the argument and the needed dependency proofs before comparing earlier project findings.
The reviewed SHA-256 is `A1DBBFD5FD2A3BF8FE31CA205A0510D9C3998E190159DB23BFE1A4077EFDFB00`.
Line numbers refer to those bytes.
This is a mathematical review without proof-assistant verification.

### Seed and torsion factors (lines 65–175)

The expansion of \(-\log V_*\) follows from the bases \(e^\eta,e^{-\eta}\).
All coefficients of the exponential are positive, so sufficiently long Taylor truncations have the specified degree, preserve the first \(2L\) terms and achieve the relative error on the closed disk.
They are zero-free there.
The reflected term starts at \(2h-l-2>2L\).
At each index \(i\le h\) in (4), the coefficient is \(b_i\) plus an integral linear combination of the \(b_j\) with \(j<i\).
This gives integral inversion also for the middle coefficient.

The real coefficients pair the reflected roots of \(O\) with the conjugates required in the disk factors.
The argument derivative is \(2h-2-l\) plus \(l\) positive Poisson kernels, each of integral one in probability arclength.
Thus the phase winds \(2h-2\) times with no stationary points.
The ratio equals one at \(z=\pm1\), so all \(2h-2\) solutions at value \(-1\) are simple and occur in distinct inverse pairs.
The factor \(V_*\) adds the two off-circle roots and gives the single trace \(2\cosh\eta\).
Only the phase argument of [G0916 v5](../../claims/Yin_C_G0916_v5.md#realization) is needed here.

The squared norm in (5) is bounded by \(8L\eta^2e^{4L\eta}+2/L\) by orthogonality and the tail integral.
Since \(4L\eta\le(3/10)\log\log N\), this tends to zero.
The logarithm of the relative error factor is uniformly \(O(1/N)\) on the branch at one.
On the circle \((1-z)^2=-z|1-z|^2\), giving the displayed positive ratio.
Its log has mean \(\eta\) by the root formula, including the boundary singularity.
The sum of the two logs thus converges to zero in \(L^1\), which controls the real positive part and gives convergence of the exponential in probability.
No bound on \(h\) enters (6).

For fixed \(N,h\), subtracting the prime counts at \(r^2,2r^2\) gives main term asymptotic to \(r^2/(2\varphi(h)\log r)\) and error \(O(r^2/\log^3 r)\) in the logarithmic-integral formula.
This supplies \(Lr\) distinct primes eventually even along multiples of \(h\).
In (7), every \(s(\ell-1)/2\) is divisible by \(h\) and \(n\asymp_L r^3\).
A root satisfies \(z^{s\ell}=1\) and \(z^s\ne1\) since the geometric sum at one is \(\ell\).
Its order contains the unique large prime \(\ell>2L\), excluding every other factor in characteristics zero, \(h\) and three.
The numerator is separable in the first two cases and also at three for any chosen \(s\) prime to three.
There is such an \(s\) for large \(L\).
This gives squarefreeness where claimed, excludes \(\pm1\), and gives at least one simple root modulo three.
A repeated trace root lifts to a repeated root, and differentiation of (7) at the simple root modulo three excludes \(Q'\equiv0\).
Full squarefreeness modulo three is unnecessary.

The numerator terms start past \(h\).
Through \(2L\) there is room for just one positive exponent, giving the coefficient \(r\) at each prescribed index.
Modulo \(h\), grouping the \(r\) equal denominators for each \(s\) makes the first possible positive exponent at least \(hs>h\).
Likewise \((1+z^2)^n\) starts after the constant at degree at least \(2h\).
Triangular inversion proves the assertion about the first \(h\) coefficients of \(Q\).

### Mesh, residue prescription and all roots (lines 176–320)

The fixed trace coefficients are integral by inversion and vanish modulo \(h\) by comparison with the lift of \(x^h\).
The index \(2L+1<h\) leaves the constant free.
The numerator condition at that index is compatible with divisibility by \(h\) because \(h>3\), giving mesh \(3h\,3^{-v_0}\).
For the constant, subtracting the forbidden grid count from the available lower bound leaves at least
\[
             \frac{2(n-1)}{n^2\delta}-(n+1)>0
\]
eventually, since \(\delta\le h n^{-6}\) with \(h\) fixed.
Thus (9) holds with coefficient errors \(O_{N,h,S_*}(n^{-1})\).
Opposite endpoint signs in fixed disjoint neighborhoods force all \(h\) roots of \(B\) to be simple and real and to tend to their respective limits.
The bounded derivative gives compact \(B,Q\) separations \(\gg_{N,h,S_*}n^{-3}\).
For \(Q\) the distinct angle fractions including the endpoints have denominators at most \(4n\), hence gaps at least \(1/(16n^2)\) in turns.
The sine of the half-sum dominates the sine of the half-difference on this range.
This gives trace and endpoint separations \(\gg n^{-4}\), including near both ends.

The top \(h\) coefficients below the leading one of \(BQ\) vanish modulo \(h\) by convolution.
They are untouched in (10).
In the quotient by monic \(Q\) the inverse of \(Q'\) modulo \(h\) lifts modulo \(h^2\) since \((1+hE)(1-hE)=1\bmod h^2\).
Consequently (11) fixes exactly the desired lower coefficients.
The basis starting with \(1\), followed by \(D_i\) for \(i\ge1\), is unimodular.
Simultaneous residues modulo \(h^2\) and three admit representatives of magnitude at most \(3h^2\), giving \(\|W\|_\infty\le3h^2(2n-1)\) on \([-2,2]\).
Monic division gives \(H\equiv Q'\not\equiv0\bmod3\).
Since \(v>v_0\), the cleared product term vanishes modulo three and the leading coefficient is \(3^v\).
Thus the content is one and the denominator is exactly \(3^v\).
Modulo \(h\) the cleared polynomial is \(3^vx^{n+h}\), and its constant is \(3^vh\bmod h^2\).
This is precisely primitive nonmonic Eisenstein.

In (13), multiplying through by \(Q\) gives equality of two polynomials of degree below \(n\) at all \(n\) nodes.
The interpolation from [G0904 v31](../../claims/Yin_C_G0904_v31.md#arithmetic) needs only separability here, with reducible \(Q\) and arbitrary signed weights.
At each interval endpoint every node is at distance at least \(n^{-6}\), giving \(|3^{-v}H/Q|\le n^{-20}n(6nh^2)n^6=6h^2n^{-12}\).
Around a \(Q\) root the loss from the lower bound \(n^{-3}\) for \(|B|\) is \(O_{N,h,S_*}(n^{-6})\).
Around a \(B\) root the uniform derivative lower bound gives \(|B|\gg_{N,h,S_*}n^{-6}\), including at the exterior interval.
Thus the signs agree after multiplying back by \(Q\) at both endpoints of every interval.
The \(n+h\) sign changes exhaust the degree of \(S\), each with multiplicity one, with exactly one trace above two and all others in \((-2,2)\).

For every trace root \(x\), irreducibility of \(S\) gives a real embedding of \(\mathbb Q(x)\) sending \(x\) into \((-2,2)\).
There \(x^2-4<0\), so the inverse quadratic doubles the degree as in [G0910 v5](../../claims/Yin_C_G0910_v5.md#arithmetic).
Distinct trace roots give disjoint pairs, with no quadratic ramification.
The larger exterior lift tends to \(e^\eta\) at fixed \(N\).
Its modulus alone makes its fiber under any positive power a singleton.
Galois transitivity transports that fiber to every root, proving degree preservation simultaneously for all powers.

Integral triangular inversion preserves the exact denominator in the lift.
The perturbation enters no earlier than \(h+1\), and multiplication by the integral constant-one \(C\) adds only integers at \(2L+1\) to the coefficient of denominator \(3^{v_0}\).
Hence the latter survives exactly, separately from the common denominator.
Reciprocity gives \(F_1=P\).
In the log and in the recursive Euler factorization over \(\mathbb Q[[z]]\), the first possible nonlinear contribution has degree \(2L+2\).
The sign is negative for both \(t_m/m\) and \(e_m\) relative to \([z^m]P\) through \(2L+1\), giving (1) and the claimed first fractional exponent.

### The comparison used in both examples

I checked [G0917 v22, lines 58–132](../../claims/Yin_C_G0917_v22.md#comparison) as a proof in its own right, at SHA-256 `E66D3179D3379D8038FD7497ED113C4F96AF57CA0EB4E17165B31D72591017FE`.
This is the substantive estimate needed for adoption.
Its hypotheses permit rational rows and unrelated powers.
The integral minimum hypothesis for v22 (2) is absent from this comparison.
A nonzero rational polynomial can have negative cost, as the constant \(1/3\) shows.
When I checked the v22 argument its file contained no selected assessment.
The finding covers the comparison and its uses here independently of any later decision on the rest of v22.

For \(X=L_1R_2,\ Y=R_1L_2\), the first discrepancy at radius \(e^{-1/g}\) is \(e^{-1}\sigma c\) in each embedding.
In [v5, first inequality of (1)](../../claims/Yin_C_G0917_v5.md#coefficient) zero bases contribute unit factors, so unequal degrees cause no change.
Writing \(M'\) for the scaled sum of measures, reflection gives boundary moduli \(e^{m(T)}\) for the two rational boundary factors of the scaled polynomials \(T\).
The differentiated product terms divided by \(g\) have weights \(1-2i/g\), costing at most \(e^{M'}\) by Cauchy–Schwarz.
The remaining weights \(1-i/g\) for \(0\le i<g\) are the analytic side of convolution by \(|\sum_{a=0}^{g-1}z^a|^2/g\), of mass one.
Positive Fourier coefficients of the log-modulus difference are half the analytic coefficients, including circle roots by square summability of \(1/m\).
Its absolute integral is \(2h_{1/g}-M'\).
This gives \(e^{-1}|\sigma c|e^{-M'}\le1+4h_{1/g}-2M'\).
Constant terms give \(M'\ge0\), and the mean of \(M'\) is at most \(M\) by radial monotonicity.
The arithmetic-geometric mean inequality therefore yields v22 (4) with the absolute norm to the reciprocal field degree.

I checked the following steps of [v20 (5)](../../claims/Yin_C_G0917_v20.md#determinant) for the cleared rows, including the uniformity in determinant order \(J\).

* With area divided by \(4\pi\), the Riesz mass of the log Euclidean norm is the pulled-back area plus the common zero orders.
  Factoring those zeros and differentiating \(\tfrac12\log(1+|f|^2)\) gives the density \(|f'|^2/(\pi(1+|f|^2)^2)\), using the reciprocal chart at poles.
  The three-value inequality counts distinct interior preimages once.
  Boundary length squared is at most \(8\pi^2 r S'(r)\), so integration of \(S'/(S-n)^2\) when \(S(d)>n\) gives the error \(C^2/\log(1+\eta)\) in v20 (7).
  Constant maps have zero area.
* After cancellation, the preimages for each quotient of cross-products are still charged to a row zero or a determinant zero.
  For the two row quotients the sum relation supplies the third target \(-1\), so their Riesz masses on \(4E\) cost \(O(1+n_0(64E))\), counting common zeros as well.
  The Green kernel for the chosen zero-free boundary of radius \(3d<R<4d\) is bounded on the inner quarter disk by \(\log(8d/|z-w|)\), whose integral is at most \(32\pi d^2\) per unit mass.
  Averaging over the inner disk gives a point where the combined logarithmic loss after harmonic normalization is \(O(1+n_0(64E))\).
  Each normalized row has two entries at least half its maximum, so one cross-product with distinct indices has modulus at least \(\|(L_1,L_2)\|_2\|(N_1,N_2)\|_2/8\) in these rows.
  Jensen on the disk of radius \(2d\) about that point has weight at least \(\log(8/5)\) on \(E\) and upper boundary mean \(\log(2\sqrt2)\) for the log norm.
  This saves one determinant count, leaving coefficient two in v20 (9).
* In cylinder coordinates the Jensen weight is \((t-s)_+\) and common zeros cost at most the ordinary zero sums.
  In v20 (10), either the constants agree or \(Y_l(0)=0\), so the center term is at most \(\log|X_l(0)|+\tfrac12\log2\).
  Substitution by \(z^b\) multiplies orders by \(b\) and replaces depth \(s\) by \(s/b\) for the same means and weighted counts, since each nonzero root has \(b\) distinct lifts.
  It preserves the local arguments and makes the contribution at depths at least \(1/2\) at most two per pair by v20 (13) at \(1/4\).
  The choice of \(b\) can depend on the input.
  For \(a=\rho\eta\le1/8\), centers seeing depth \(v\) lie within radius \(av/(1-a)\), with \(t\ge v/(1+a)\) and \(t-3s/4\le(v-s/2)/(1-a)\).
  The inner disk of radius \(\eta v/(1+\eta)\) for \(s\le v\le1/2\) has \(t-3s/4\ge(v-s)/(1+\eta)\).
  These give exactly v20 (15)–(16) with planar area in one period.
  The enlarged disks stay in the injective chart.
  Nonnegative integration charges row zeros to their averaged costs by Jensen.
* The constant for \(t\le16/J\) costs \(O_\eta(1+\log(1/(Js)))\).
  Deeper disks seeing a denominator zero in \(4E\) charge a row zero.
  The common Poisson majorant used on the rest works for complex coefficients after scaling, since reflection increases squared modulus by \((1-|\alpha|^2)(1-|z|^2)\) for an interior root and circle logs have the indicated \(L^2\) limits.
  Schwarz's estimate gives v20 (17) for order at least \(J/2\).
  Nonzero integral constant norms bound the averaged sum of the angular losses by \(W(s)\).
  Integrating \(\min(1,16W(s)/(Jt))\) against \(dt/t\) from \(16/J\) to one costs at most \(1+\log(2+W(s))\).
  Elsewhere the half-radius Poisson ratio is three, leaving exponent \(9/32-\eta>1/4\).
  Cauchy's estimate cancels the disk area scale and gives \(O(e^{-Jt/2})\), integrable uniformly against \(dt/t\) here.
  This keeps the determinant coefficient independent of the large error constant.
* The minors are \(D,D,-D\), so proportional nonzero constant rows have corresponding orders equal after truncation at \(J\).
  At most one coordinate vanishes at zero.
  A coordinate of order at least \(J/2\) in either row thus gives one in both.
  Using a nonvanishing coordinate against it, the remaining entry counts the third target \(1\) or \(-1\), giving coefficient zero on determinant counts.
  An identically zero coordinate leaves only an ordinary radial mean.
  The row maxima then bound every product.
  Otherwise removal of \(z^{r_{ij}}\) with \(r_{ij}<J/2\) leaves equal nonzero constants and difference order \(J-r_{ij}\).
  Jensen on each difference costs at most \(\log2+1/2\) above the corresponding pair mean at half depth, since \([z^J]D\) has nonzero integral norm and \((J-r_{ij})s/2\le1/2\).
  Averaging the three bounds divides the coefficient two by three.
  The disk factors tend to one as \(\eta\downarrow0\), giving a coefficient below \(3/4\) before absorbing \(W(s)/8\), hence below \(6/7\) afterwards.
  At \(s=1/J\) the iterated errors grow only linearly in the iteration index before geometric weighting.
  The remainder tends to zero for each finite tuple since \(W(0)<\infty\).
  Each averaged pair mean is nonnegative, and restoring a monomial only decreases it at this radius.

Removing the common initial monomial from \(U,V\) leaves both cleared rows nonzero at zero.
Their determinant is \(d_1d_2UV(X-Y)\) of order \(J=g+k\) with \(k=\operatorname{ord}_0(UV)\) after removal.
Thus \(h_{1/g}\le h_{1/J}\), and removing \(UV\) from the product means costs at most \(k/J\) by Jensen and the integral norm.
Put \(B_0=\log(d_1d_2)\), \(A_0=\mathcal M_K(U)+\mathcal M_K(V)\), \(T=\sum_i\mathcal M_K(W_i)\).
The six-entry cost is at most \(M+2A_0+T+3B_0\).
Each cleared nonzero form has nonnegative cost, and a zero form costs zero throughout, so \(T\ge-B_0\).
Consequently
\[
  1+M+2A_0+T+3B_0\le 2(1+M+A_0+T+2B_0).
\]
This proves v22 (3) with only additive denominator loss, allowing arbitrary relative shifts and coefficients.
The determinant excludes two identically zero forms.
All norm bounds concern the average over the full set of embeddings.
There is no field-degree loss and the comparison requires no Galois hypothesis on the coefficient field.

### First discrepancies and the two parities (lines 322–386)

Multiplication over all \(j\)-th roots of unity yields (14) with multiplicities.
Clearing each copy by \(3^v\) gives a product with algebraic integer coefficients.
The cyclotomic Galois group permutes the factors, so each coefficient of \(3^{vj}F_j\) is a rational integer.
This also clears the rotation over \(\mathcal O_K\).
Every embedding gives \(m(F_j^\xi)=m(F_j)=j\mu\) by rotation and the full root list.
No minimal denominator of \(F_j\) is assumed.

In \(\log F_i\) the coefficient at \(m\) is \(-t_{im}/m\), hence \(ri\) on the indicated range.
Two positive contributing indices sum to more than \(2L/i\), proving (15).
For \(j<k\le L/2\), both indices \(g_0,g_0+1\) are below \(2g_0\) and satisfy \(kg\le L+2k\le2L\).
The coefficients of \(F_k/F_j\) there are \(r(k-j\mathbf{1}_{jg>L})\) at the respective indices \(g\), with zero contribution from \(F_j\) also when \(jg=L\).
If \(q\mid g_0\), rotation cancels that term and cannot cancel the next.
Multiplication by \(F_jF_j^\xi\) preserves the first surviving coefficient.
Its integer factor is at least \(r\), even for adjacent powers.
The nonzero algebraic integer \(1-\xi^g\) has geometric mean modulus at least one.
This proves (16) uniformly in the order after conjugating rotation and multipliers together.

The comparison has \(M=2(j+k)\mu,\ B_0=(j+k)v\log3\), giving exactly (17).
For \(k\le C_0N\), \(M<8C_0\) and \(2B_0\le4C_0(\log3)r/N\).
Thus \(e^{-M}\ge e^{-8C_0}\), while \(1+M+2B_0=o_{C_0}(r)\) since \(r\ge N^2\).
Against \((1,1)\) the discrepancy has factor \(rj\) in place of the relative coefficient.
For \(\xi=-1\) the chosen index is the first odd index above \(L/j\).
The first nonzero coefficient of \(O_j\) is therefore \(rj\) and \(E_j(0)=1\).
The two signs give \(2E_j(z^2)\) and \(2zO_j(z^2)\) against the constants two and zero respectively.
The zero cost convention, Jensen after removal of a monomial and invariance under \(z^2\) give the asserted inequalities with \(M=2j\mu\).
Both parity bounds hold separately at every stated index.
The general lower bound is for the four costs together, averaged over embeddings.

### Logarithms, multipliers and quantifiers (lines 388–499)

Division in (19) is valid off a finite set.
The middle error tends uniformly to zero for fixed seed.
The factorization of \(x-y\) into the two chord lengths in modulus and Cauchy–Schwarz give a uniform bound for each node integral used in (20), since \(2/3<1\).
Subadditivity gives \(O(n(nh^2 n^{-20})^{1/3})=O(h^{2/3}n^{-16/3})\).
Once both errors meet the selected bounds, \(\int|E|^{1/3}\le N^{-1/3}+N^{-1}\).
This controls both convergence in probability and \(\int\log^+|E|\).
By (6) the difference from \(1+z^{2h}\) tends to zero in probability.
The reference modulus has a fixed law with no atom at zero, so exclusion of its small values justifies taking the log difference in probability.
The positive part bound follows from \(2|A|+|E|\le3\max(1,|A|)\max(1,|E|)\).
The two vanishing \(L^1\) terms and the common integrable negative-log law imply vanishing integral on sets of vanishing probability, without independence.
The signed mean is exactly \(\mu\), since both subtracted polynomials have zero measure.
Hence \(2\int Z^+-\mu=\|Z\|_1=o(1)\), even with nearby zeros and poles.

Powering torsion roots preserves Galois multiplicities, and the reversal gives constant one.
Inverse pairs mapping to one contribute even multiplicity there.
The full product identity gives \(jT_j\) on the logs, where the normalized fiber mean is an \(L^1\) contraction.
With \(e=\gcd(2h,j)\), the image has \(j/e\) values with multiplicity \(e\).
Multiplication of the factors \(1+w^{2h}\) gives \((1-(-1)^{j/e}z^{2h/e})^e\).
Since \(h>2L\) is prime, \(e\le2\) in the cost range, yielding (21).
The sum in (3) has constant two in every embedding.
Division by \(C_j C_j^\xi\) subtracts zero from its mean log and leaves a sum of the quotient and its rotation.
Thus the lower bound is \(\log2\) and the upper bound can be taken as
\[
            \log2+4\|\log|1-z|\|_1+2j\|Z\|_1
\]
in each embedding.
All the multipliers have zero cost.

For every dyadic integer \(j\), the \(j\)-th power map on the \(s\)-th roots of unity has kernel size \(f=\gcd(s,j)\).
On the \(s\)-th roots of \(\omega\) the image consists of all \(s/f\)-th roots of \(\omega^{j/f}\), each \(f\) times, and \(j/f\) is prime to every odd \(\ell\).
This proves (22) with collisions counted.
If \(j\nmid s\), doubling \(j\) leaves the factor unchanged.
If \(j\mid s\), both exponents are multiples of \(j\).
Consequently \(C_j/C_{2j}=D^j\) as stated and the target cross quotient is \((D^\xi/D)^j\).
All denominators invert at zero over \(\mathcal O_K\), so v22 (1) holds without a size restriction on \(j\).
The cost bound for both rows requires \(2j\le L/2\).

All fixed-seed thresholds can be imposed together because \(n\asymp_L r^3\) and \(v=O_{N,h}(\log r)\) while \(r\) runs through unbounded multiples of \(h\).
This allows every finite \(d_*(N)\), \(r\ge N^2\), \(N^2v\le r\), the two error bounds and \(1<N\mu<2\), since \(N\eta=3/2\).
Also \(v\le20\log_3 d+1\).
The choices precede \(C_0\) and the rotations.
Eventually \(L/2\) exceeds every fixed multiple of \(N\), in particular \(4N\), so (3) gives \(o(N)\) at all three powers.

### Residues, local digits and surviving poles (lines 501–545)

For a coprime competitor the nonzero integer determinant of multiplication by \(DS_1\) gives \(\prod_y|S_1(y)|\ge D^{-n}\), even for reducible \(Q\).
In [G0922 v3](../../claims/Yin_C_G0922_v3.md#determinant) the interval \([-2,2]\) has scale one, giving exactly the columns \(1,D_1,\ldots,D_{n-1}\).
Their squared norm product is bounded by \(4^{n-1}n^n\), bounding the squared Vandermonde and hence \(\prod_y|Q'(y)|\).
Taking the \(n\)-th root yields (23).
For \(S\) coprimality follows from irreducibility and larger degree.
The residue bound \(3^{-v}6nh^2\le6h^2n^{-19}\) forces \(D\ge n^{18}/(24h^2)\) for any coprime competitor retaining it.
This addresses only that residue requirement.

From \(F_{2j}(z^2)=F_j(z)F_j(-z)\), the output coefficient at \(i\) is \((-1)^i a_i^2\) plus twice an integral polynomial in the coefficients \(a_k\) of \(F_j\).
In \(\mathbb Z_{(2)}\) it fixes residues modulo two and gains a digit on congruent vectors since the corresponding sums are even.
Starting at the odd part of \(j\) and iterating gives depth \(1+v_2(j)\).
The elements \(2N/3^b\) show why this alone supplies no real lower bound.

Agreement through \(2L\) passes via (14) to agreement through \(\lfloor2L/j\rfloor\) after powering.
Thus the corrected cross quotient agrees with one through \(\lfloor L/j\rfloor\).
For \(2j\le L/2\), putting \(u=L/(2j)\ge2\) gives \(g\le\lfloor u\rfloor+2\le\lfloor2u\rfloor\).
The pole from the single largest base at \(2j\) survives since its rotation differs and every other candidate for cancellation has smaller modulus as a base.
This verifies the change in first discrepancy.
The integral norm step of v22 (5) uses integrality of the first nonconstant coefficient of the formal root after correction.
The initial segment and local congruences give no such global guarantee.
The primitive multiple has logarithmic measure \(v\log3+\mu\).

### Squarefree integer control (lines 547–572)

Distinct primes exceeding four give disjoint simple torsion blocks by the same order argument.
The two simple nontorsion roots contribute exactly the fixed measure in the text.
The reciprocal trace recursion \(t\mapsto t^2-2\) for this pair gives \(3,7,47\).
At \(m\le4\) the numerator exponent \(s\ell\) is too large to contribute and each denominator gives trace \(-s\) precisely when \(s\mid m\).
This gives \(3-r,7-3r,47-7r\), with successive and outer differences \(4-2r,40-4r,44-6r\).
All three magnitudes and all difference magnitudes grow linearly for large \(r\).
The linear coefficient is \(-t_j\), giving the sign \((t_j-t_k)(1-\xi)\) in the determinant.
The comparison with clearing factors one and bounded \(M\) proves the common bound for every pair and rotation.
Against \((1,1)\) at \(-1\) the discrepancy has magnitude \(2|t_j|\), giving both individual parity bounds.
Powered torsion collisions are allowed throughout.
The exact quotient is the full power polynomial of \(P_0\).
Thus twice the maximum of its three absolute log integrals plus \(\log2\) bounds each resulting form cost, and (22) gives compatibility for both adjacent dyadic pairs.
The conclusion excludes a bound independent of degree at fixed measure for these reducible inputs.

### Source completeness and limits of reliance

I found adequate identification and support for the substantive inputs used here.
I accept the following established statements at the indicated scope, without claiming whole-source proof audits.

* [Den09, v1, §1, p. 1](../../literature/pdf/Den09.pdf#page=1) supplies the probability Haar convention.
  [Hay59, TIFR electronic text, Part I, §1.2, (1.2), p. 4](../../literature/pdf/Hay59--tifr17.pdf#page=8) gives the centered Jensen signs and permits boundary roots of weight zero.
  Removing the initial monomial permits its use for the first nonzero coefficient.
  The total log includes the leading scalar and has no polynomial-degree divisor.
  Neither the height identification in Den09 nor the problematic general display in Hay59 is used.
* I checked [Ked07, spring 2007, Theorem 4, p. 3](../../literature/pdf/Ked07.pdf#page=3) for the reduced class \(1\bmod h\) and \(A=3\) at fixed \(h\).
  The estimate supplies no numerical threshold here.
  [Bel17, Lemmas 1–2, p. 3](../../literature/pdf/Bel17--author-2017.pdf#page=3) and [Theorem 7 and following text, pp. 6–7](../../literature/pdf/Bel17--author-2017.pdf#page=6) supply the factorization, integrality and primitive conjugates.
  The characteristic-dependent separability checks are local.
* [Con26d, Appendix A, Theorems A.2 and A.4, pp. 6–8](../../literature/pdf/Con26d--author.pdf#page=6) was checked directly, including the primitive factor reduction and the Eisenstein argument.
  In A.2 a residual integer multiplier with a prime divisor would make the product of two primitive factors zero modulo that prime, which is impossible.
  This extends beyond the [monic inspection](../literature/Con26d/Yin_U001.md#con26d-u001).
  [MP10, Theorem 1.1, p. 184](../../literature/pdf/MP10.pdf#page=2) concerns integral matrices.
  The squaring identity above verifies the needed localization directly.
* I checked Ahlfors [§7, p. 162](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5546-11511_2006_Article_BF02420945.pdf#page=6) and [§21, (B₁), p. 181](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5546-11511_2006_Article_BF02420945.pdf#page=25) together with [Zhang, arXiv:2307.04623v1, Definitions 1.2–1.3 and Theorem A, pp. 2–4](https://arxiv.org/pdf/2307.04623v1#page=2).
  A nonconstant meromorphic map past a closed disk gives an open, orientation-preserving branched map with finite fibers on a slightly larger closed disk and finite spherical boundary length.
  The source area ratio is area with multiplicity divided by \(4\pi\) on the unit sphere, and the count ignores multiplicity and boundary points.
  The triples are \(0,\infty,1\) and \(0,\infty,-1\).
  I use [Lin, Chen and Zhang, arXiv:2305.13526v2, Definition 1.1 and Theorem 1.3, pp. 2–3](https://arxiv.org/pdf/2305.13526v2#page=2) only for the surface and count conventions.
  The extracted area-form display on p. 2 appears to contain an extra divisor \(\pi\).
  Taken literally this would give sphere area four, so the coefficient one above rests on Ahlfors and Zhang's explicit unit-sphere normalization.
  [Cherry and Eremenko, arXiv:math/0607743v2, §3, Theorems 3.1–3.2, pp. 4–5](https://arxiv.org/pdf/math/0607743v2#page=4) use \(2dd^c=\Delta/(2\pi)\) in measure notation.
  The applications have finite Riesz mass on the chosen disks and finite center values for Jensen, with common zeros counted by their orders.

After forming my findings I compared the relevant passages in [R1514](Yin_R_G1514_v1.md#finding), [R1162](Yin_R_G1162_v1.md#finding), [R1503](Yin_R_G1503_v1.md#finding) and [R1473](Yin_R_G1473_v1.md#finding) for the analytic estimates.
I also compared the [seed](Yin_R_G1184_v1.md#finding), [interpolation](Yin_R_G0562_v1650.md#weighted-descent), [quadratic lift](Yin_R_G1237_v1.md#finding), [columns](Yin_R_G1195_v1.md#finding), [power congruence](Yin_R_G1126_v1.md#finding), [digit contraction](Yin_R_G0562_v1967.md#finding) and [Euler recursion](Yin_R_G0562_v1869.md#finding).
The mathematical text of v20 before its assessment, ending in one newline, reproduces the R1514 digest.
I then compared [R1522](Yin_R_G1522_v1.md#finding), which distinguishes its original v22 binding from the revised text it also checked.
My comparison finding above binds the 219-line v22 text I inspected directly.
These comparisons supply no automatic extension of earlier verdicts.
The comparison proof runs from v5 and v20 to v22 and then to v23 without a Lehmer assumption.
I use neither the determinant criterion of v22 nor its integral-unit conclusion for the rational family.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v23.md#statement) | All four assertions, (1)–(3), sequence, degree threshold, rotations, costs and normalization. |
| [Finding](#finding) | [Real seed](../../claims/Yin_C_G0917_v23.md#seed) | (4)–(6), triangular coefficients, root count and boundary convergence. |
| [Finding](#finding) | [Cyclotomic blocks](../../claims/Yin_C_G0917_v23.md#block) | (7)–(8), prime supply, disjointness, separability, derivative and both initial ranges. |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_G0917_v23.md#mesh) | (9), exact fractional coefficient, mesh counts, gaps and endpoints. |
| [Finding](#finding) | [Perturbation](../../claims/Yin_C_G0917_v23.md#perturbation) | (10)–(12), modular inverse, simultaneous residues, bounds, primitivity and Eisenstein. |
| [Finding](#finding) | [Roots and lift](../../claims/Yin_C_G0917_v23.md#roots) | (13), endpoint signs, all roots, degree, fibers, measure, denominators, traces and Euler exponents. |
| [Finding](#finding) | [Common costs](../../claims/Yin_C_G0917_v23.md#costs) | (14)–(17), clearing, first relative coefficients, all rotations, both parity tests and zero forms. |
| [Finding](#finding) | [Logarithmic estimate](../../claims/Yin_C_G0917_v23.md#integral) | (18)–(20), poles, uniform integral bound, convergence in probability and both log tails. |
| [Finding](#finding) | [Varying targets](../../claims/Yin_C_G0917_v23.md#targets) | (21)–(22), fiber multiplicities, embedding bounds, all dyadic quotients and compatibility. |
| [Finding](#finding) | [Parameters](../../claims/Yin_C_G0917_v23.md#limits) | Simultaneous choices and all uniformity and growth assertions. |
| [Finding](#finding) | [Residues and digits](../../claims/Yin_C_G0917_v23.md#residues) | (23), coprimality, discriminant constants, local congruences, corrected quotient and normalization limits. |
| [Finding](#finding) | [Integer control](../../claims/Yin_C_G0917_v23.md#reducible) | All claims at powers one, two and four, including collisions, costs and fixed-measure scope. |
| [Finding](#finding) | [Target convention](../../claims/Yin_C_G0917_v22.md#statement) | Costs and formal condition (1) only, distinguishing the hypotheses of (2). |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0917_v22.md#comparison) | Complete proof of (3)–(4) with field averages, denominators, shifts and possible zero forms. |
| [Finding](#finding) | [Norm step](../../claims/Yin_C_G0917_v22.md#power) | First coefficient of (5) and the need for global integrality in that argument. |
| [Finding](#finding) | [Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Successive coefficient removal extended to rational exponents. |
| [Finding](#finding) | [Common test](../../claims/Yin_C_G0917_v20.md#statement) | Fixed multipliers and cost convention only. |
| [Finding](#finding) | [Triples](../../claims/Yin_C_G0917_v20.md#determinant) | Jensen (4) and comparison (5) for both cleared rows. |
| [Finding](#finding) | [Spherical estimate](../../claims/Yin_C_G0917_v20.md#ahlfors) | (6)–(7), disk hypotheses, normalization and distinct counts. |
| [Finding](#finding) | [Local areas](../../claims/Yin_C_G0917_v20.md#local) | (8)–(9), normalized row losses and saving one determinant count. |
| [Finding](#finding) | [Radial comparison](../../claims/Yin_C_G0917_v20.md#radial) | (10)–(12) in the two order cases needed for (5). |
| [Finding](#finding) | [Center](../../claims/Yin_C_G0917_v20.md#center) | (13)–(14), common atoms and power substitution. |
| [Finding](#finding) | [Averaging](../../claims/Yin_C_G0917_v20.md#averaging) | (15)–(16), both kernel constants and zero costs. |
| [Finding](#finding) | [Deep disks](../../claims/Yin_C_G0917_v20.md#deep) | (17), angular losses, exceptional sets and uniform error. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0917_v20.md#orders) | High, zero and low entries, (18), contraction and recovery of (5). |
| [Finding](#finding) | [Initial coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | First inequality of (1), including the scaled and zero-padded inputs. |
| [Finding](#finding) | [Disk kernel](../../claims/Yin_C_G0345_v904.md#area) | Green representation and integral bound only. |
| [Finding](#finding) | [Majorization](../../claims/Yin_C_G0147_v199.md#separation) | Harmonic denominator on the scaled disk for complex coefficients. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_G0916_v5.md#realization) | Truncation and reciprocal phase construction only. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0904_v31.md#arithmetic) | Evaluation at simple nodes without sign or trace-one requirements. |
| [Finding](#finding) | [Negative discriminant](../../claims/Yin_C_G0910_v5.md#arithmetic) | Nonsquare under a compact real embedding. |
| [Finding](#finding) | [Determinant columns](../../claims/Yin_C_G0922_v3.md#determinant) | Monic columns at scale one and squared norm product. |
| [Finding](#finding) | [Full powers](../../claims/Yin_C_G0911_v1.md#digits) | Coefficient contraction in (3) at two, adapted to the local ring. |
| [Finding](#finding) | [Digit gain](../../claims/Yin_C_G0904_v244.md#digits) | Polynomial coefficient map and reduction in the prime field. |
| [Finding](#finding) | [Euler recursion](../../claims/Yin_C_G0904_v176.md#integrality) | Recursive elimination of successive coefficients only. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm in one variable with probability arclength. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula, first coefficient and boundary zeros. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 for the fixed reduced class with error exponent three. |
| [Finding](#finding) | [Cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | Prime factor identity, integral coefficients and primitive conjugates. |
