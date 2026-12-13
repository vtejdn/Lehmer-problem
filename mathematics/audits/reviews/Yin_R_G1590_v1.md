---
author: Yin
---

# Independent whole-proof review of disjoint polygons at simultaneous dyadic powers

<a id="finding"></a>
## Independent finding

**I recommend acceptance of [C0917 v61](../../claims/Yin_C_G0917_v61.md#statement) for (2), (3), the additional estimates (13), the conditional limit assertions (14)–(15) and the two divergence criteria.**
I found no unresolved mathematical premise at this scope.
In particular, positive angular coverage and the iterated lower limit both hold without a tightness hypothesis.
The conclusion concerns a fixed finite set of powers under (1).
It supplies neither an upper bound realizing (1) nor a contradiction for all shrinking families under the [common Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract) adopted by [G0001](../../tasks/Yin_T_G0001_v1.md#contract).
This review makes no adoption or Task decision.

I reached this finding at 2026-12-13T01:13 UTC as a separate Codex reviewer for Yin, the human record author.
I took no part in proof development or repair and received no proposer discussion, defense or earlier verdict on v61.
I formed my findings from the fixed text and the mathematical inputs before consulting the prior project findings and comparing their bindings.
I inspected v51 for the specific inputs and comparisons identified below and checked the changed arguments independently.
The [reviewed file](../../claims/Yin_C_G0917_v61.md) has 28,908 bytes, lines 1–451, SHA-256 `8A7BB561E0EE31B25E6EC3212C06BF3676B6260A4E8A4FE240F112E2D5C00B93`.

**Locator qualification.**
In the specified input the explicit anchor on line 444 and the heading on line 445 both give `#scope` in the repository parser.
A declared target using this fragment was ambiguous in that input.
The whole-file binding covers lines 444–451, including both divergence implications.
All ten other explicit anchors below are unique in the reviewed file.
The additional [closing locator](../../claims/Yin_C_G0917_v61.md#scope) identifies the same passage after the heading on line 445 was disambiguated.
Restoring only `## Scope` there in memory and taking lines 1–451 reproduces the specified digest.
The appended assessment lies outside the reviewed input.

### Powers, transition and witnesses (lines 10–124)

A collision under a positive power is exactly a root-of-unity quotient of two distinct conjugates.
There is an exterior conjugate since an integral unit with every modulus at most one has only finitely many full power polynomials by the coefficient bounds, forcing torsion as in [Kronecker's criterion, Smy08, p. 322](../literature/Smy08/Yin_U001.md#smy08-height-normalization).
Write \(H_P>1\) for the house.
At \(b=b_q=qa\), a base of modulus \(H_P^{2b}\) in \(F_{2b}(z)\) cannot cancel against the smaller power or a correction, and an opposite base at the same power would give a collision at \(4b\).
Thus the quotient has a nontorsion divisor and the difference is a nonzero integer polynomial of nonnegative logarithmic measure.
The choice within one of each finite infimum gives one \(C_0\) for all levels, with no bound on correction degrees or compatibility across levels.

By [C0911 (3)](../../claims/Yin_C_G0911_v1.md#digits) at two, reversing the full power polynomials gives \(F_b/F_{2b}\in1+2bz\mathbb Z[[z]]\).
The binomial multiplier \(2^m\prod_{\ell=0}^{m-1}(1-\ell b)/m!\) is integral at two and root recursion divides by a unit at odd primes.
If \(G_b\) is the resulting integral root, the rotated root is \((A/B)G_b(-z)/G_b(z)\).
Successive binomial removal determines integral exponents uniquely, and finite support would contradict the surviving divisor.
These are the uses of [v22](../../claims/Yin_C_G0917_v22.md#power) and [v25](../../claims/Yin_C_G0917_v25.md#dyadic).

The positive occurrences are \(Z_\beta^q,-W_\beta^q\) and the negatives are \(-Z_\beta^q,W_\beta^q\).
The two upper depths are \(qv_\beta\) and the two lower depths \(qv_\beta/2\).
Consequently there are \(4k\) occurrences with total depth \(3q\sum_\beta v_\beta=6qa\mu=m(X_q)+m(Y_q)\le M_0\), counting all multiplicities.
In particular \(Lv_\beta\le2M_0/3\).
For the first crossing of a fixed \(0<u<(\log 2)/(96Q)\) on a shrinking sequence, eventually \(u\le a\mu<2u\), so \(6Qa\mu<12Qu<(\log 2)/8\) and \(u\le qa\mu<2Qu<(\log 2)/48\).

Use [v29 (A)](../../claims/Yin_C_G0917_v29.md#bounds) with its constant-one product of boundary modulus \(e^{M_S}\le e^{M_0}\).
Its deletion bound \(k_0\) precedes the choice of rank.
At rank \(k_0+1\) at least one depth is \(\ge\log b/(10N_q)\), whence \(D_q/q=N_q/\log b\ge1/(10M_0)>1\) and \(N_q\to\infty\).
At fixed rank \(T>k_0\), \(n_{q,T}-N_q<C_T J_T\) since the prefix of mass at most \(k_0\) cannot contain \(k_0+1\) occupied indices.
Here \(J_T\le\min(4k,10M_0 n_{q,T}/\log b)\), giving \(n_{q,T}\le2N_q\) eventually and (4).
Thresholds may depend on \(T\), and the finite set of \(q\)'s permits a common threshold at each fixed \(T\).
The minimum \(D\) and its least minimizer \(h\) are chosen at each input.
No divergence of \(D\) or \(k\) is needed.

Put \(N=N_q\) and \(m=\lfloor N/\sqrt{\log b}\rfloor\).
In [v28 (3), (6)](../../claims/Yin_C_G0917_v28.md#reflection) the count through \(N\) is fixed, so the exponent mass there is bounded and the logarithmic coefficients minus the reflected exterior sum have one bounded real even interpolation through \(2N\).
Subtracting harmonic columns strictly below \(N\) leaves zero below \(N\) and precisely the exponents on \([N,N+m)\) since \(N+m\le2N\) eventually.
The omitted shallow terms cost at most \(2M_0 b^{\alpha(1+m/N)-1}=o(1)\) for each fixed \(0<\alpha<1\).
The logarithmic derivative with the minus sign in [v41 (8)](../../claims/Yin_C_G0917_v41.md#witness) has multiplier \(n/N\), which becomes \(1+j/N\) after shifting.
The smooth cutoff times the positive part has bounded kernel integral by two differences, and each boundary logarithmic derivative has absolute integral one before scaling.
Conjugation preserves signs and depths.
Thus the original real pair has the asserted agreement, bounded numerator norm, at most \(\min(4k,M_0D_q/(q\alpha))\) factors, denominator modulus at zero at least \(e^{-M_0}\) and pole mass at most \(M_0\).

For the angular function, columns through \(N\) minus the interpolation give the exterior coefficients through \(N\).
At cutoff \(1/2\) the shallow subtraction costs at most \(2M_0/\sqrt b\).
In [v34 (3)–(5)](../../claims/Yin_C_G0917_v34.md#meromorphic) the product \(B_q\mathcal W_q\) is holomorphic past the closed disk with bounded boundary integral.
The resulting positive measure has bounded mass, so the disjoint-arc covering argument gives the stated weak estimate.
In \(-bNw^{N-1}\mathcal W_q(w)f(w)\) each retained logarithmic derivative contributes residue \(\epsilon_l f(w_l)\), and the interpolation term is regular off zero.
This proves (5) with the net boundary index, including repeated occurrences.
Neither the global powering hypothesis of v34 nor the unrotated exclusion of v41 is available or needed.
The discussions of [limiting symmetry](../../claims/Yin_C_G0917_v26.md#doublings) and [the former stopping rule](../../claims/Yin_C_G0917_v51.md#iteration) are comparisons only.

### Components, all lifted contours and integer counts (lines 126–249)

Fix \(\varepsilon,B,A\) before choosing a sufficiently small fixed \(\lambda\).
Alternatively, for any one sequence \(\lambda\to0\) with \(\lambda\log a\to\infty\), the same partition and choices work eventually for each fixed triple, with an onset depending on the triple.
I use the dependence on \(B,Q,M_0,C_0\) allowed at line 230 also for the local counts and lengths.
In particular the aperture enters the arc lengths at lines 183–199.

All radii range over nondegenerate intervals.
For each new circle, coincidence or tangency with an earlier one or passage through an earlier intersection excludes only finitely many radii, also for concentric disks.
The resulting boundaries consist of finitely many piecewise smooth loops.
At an exposed crossing only two arcs continue the boundary of the union.
A different component inside a hole has index zero for the oriented boundary of the first component.
The representative disk lies in the punctured unit disk by \(Lv_C\le2M_0/3\), so the inverse branches exist on a disk containing each reached closure once the diameter estimate holds.

For each \(j,t,q\) the tested angle is a translation of the integer multiple \(q2^j x\).
The bad lengths sum to \(O_Q(1/A)\) since \(\sum_j(2/3)^j=3\).
At a center satisfying (7), the local logarithm on the projected neighborhood changes base depths by at most \(2c_0v\).
Nearby base angles lie within \(O_{Q,B}(v)\) of the \(L\) tested translates at level one.
Every such center has depth \(>v/2\), hence \(D_1v'>1/2\) by (7) and \(D_1\ge D\).
Its unnegated occurrence contributes that depth to the maximal-function measure.
There are \(O_{Q,B}(A_j)\) such centers, with occurrences counted even when angles coincide.

For intersecting disks, \(|v-v'|\le 2e^{2M_0/3}a^{-2\lambda}(v+v')\).
Their depths and their \(r\)'s are therefore comparable uniformly, also on the last link of a first exit.
A simple chain before that exit uses at most the local count, with total displacement \(O(A_j Lv r(v))\).
Since \(A_jr(v)\le A a^{-2\lambda}(3/8)^j\), a first exit is impossible and adding the disk radii still gives the stated diameter.
Summing circumferences bounds the total boundary length including holes.
The estimate is \(o(a^{-\lambda}Lv)\) uniformly in \(j\).
It gives containment for any representative and, by comparing the same local root branch before rotation, (6) in both orders of the centers.

Write \(n=L/q\), always even.
Each branch of \(w^n=Y\) has derivative of modulus \(|w|/(n|Y|)=O(1/n)\).
Thus each lifted boundary has length \(O(A_j qv r(v))\) and depth \(qv+O(A_j qv r(v))\).
All centers in the component are retained at level \(q\), since \(D_qv'\ge Dv'>1/2\).
Conversely a level point within a sufficiently small fixed multiple of \(qv\) of the lift has base depth \(v'\) close enough to \(v\) that \(Dv'>1/2\).
This also holds throughout the lifted interior.
Both signs project to the same \(Y'\) because \(n\) is even.
If \(Y'\) is inside, its own disk joins this component.
At a boundary point \(Y\), no open disk contains \(Y\), including disks of other components.
Hence
\[
  n|w-w_l|\ \ge\ |w^n-w_l^n|\ \ge\ Lv'r(v')\ \gg\ Lv r(v).
\]
This proves separation on each boundary and accounts for the complete interior list without requiring separation of the centers from one another.

If the current base center at step \(j\) has direction \(\theta\) in turns, the lift directions are \(q\theta+qt/L+O(qv)\) modulo one.
Thus all \(n\) branches have a tested angle at distance \(O_{Q,B}(qv)\), including the half-turn from \(t\mapsto t+n/2\).
Summing the Poisson kernel bound with scale \(qv\) on doubled arcs about that angle controls both quantities at lines 216–218 by \(O(A_j)\).
The \(O(A_j)\) near factors have modulus \(\gg r(v)\) by separation and the denominator bound at line 223.
For the remaining factors the modulus is bounded away from zero, so the sum of negative logarithms is bounded by a constant times the sum of the defects \(1-|D_l(w)|^2\) in v34 notation.
This proves (8).

For \(y=qN_qv\), the factor \(|w|^{N_q-1}\) costs at most \(O(1)\exp(-y+O(A_jr(v)y))\) since \(qv\) is bounded.
Length, (5) and (8) give (9), even retaining a spare factor \(r(v)\).
With \(s_0=Dv\ge(1+\varepsilon/2)2^j\), we have \(y\ge s_0\log b\) and
\[
 \log b-y\le-\frac{\varepsilon y}{2+\varepsilon},\qquad
 \frac{A_j\log(2/r(v))}{y}
 \le\frac{A(3/2)^j(\log 2+2\lambda\log a+2\log(1+s_0))}{s_0\log b}.
\]
The decrease of \(\log(1+s_0)/s_0\) gives the bound at lines 242–245.
The fixed small choice or the vanishing choice makes the two positive errors together at most \(\varepsilon y/(4+2\varepsilon)\) eventually, uniformly over steps and lifts.
Since \(A_j\le Ay/\log a\) and \(y\ge\log a\), the remaining polynomial factor times the decaying exponential tends uniformly to zero.
Each integer count vanishes.

### Sector counts and paths (lines 251–288)

On branch \(t\bmod n\) the unnegated upper and lower contributions have opposite signs and sum to \(\sum_{j\equiv t\bmod n}d_j\).
The negated ones give minus the sum for \(t+n/2\bmod n\).
Each sum uses all \(q\) sectors with their actual multiplicities.
This proves (10).
Invariance under addition of \(n\) makes the two sums \(q d_t\) and \(q d_{t+n/2}\).
Starting with \(n=L\) and halving down through \(n=2\) gives constant surplus, including \(Q=1\).

For positive surplus exactly \(d_C\) marks per sector leave equality of the two remaining counts.
For nonpositive surplus the upper count already fits the lower one.
Each upper label occurs only once as upper, and (6) with sector zero as reference gives disjoint polygons at the stated tolerance.
The fixed injections followed by \(W_\beta\mapsto Z_\beta\) are injective on continuing labels.
In one sector, a local logarithm gives depth and angular errors at most \(e_jv\) with \(e_j\ll A a^{-2\lambda}(3/8)^j\).
Squaring doubles depth and at most doubles angular error, so \(c_{j+1}\le(c_j+e_j)/(1-e_j)\).
The product of \(1-e_j\) is \(1-O(Aa^{-2\lambda})\), sufficient for both inequalities of (7) from \(c_0\le B\) and \(Dv_{\rm start}\ge1+\varepsilon\), where \(c_0\) here denotes the initial angular ratio.
Growth forces termination by \(v_\beta\le2a\mu\).
An endpoint may recur at different lengths, but at most once for each length.
Summing \(2^{-pj}\) gives (11), including factors \(2\) and \(4/3\).
The relative error is uniform, so a moving lower cutoff loses at most a factor two and \(\sum_{j>J}2^{-j}=2^{-J}\) gives the claimed tail.

### Coverage and bounded multiplicity without tightness (lines 290–355)

The negation of (12) supplies arbitrarily late failures for each triple \((1/j,j,1/j)\).
On the increasing diagonal subsequence the suprema tend to zero for every fixed \(\varepsilon,B\) by inclusion, and we may fix \(h\) by finiteness.
Use \(D'=D/h=N_h/\log b_h\) and the horizon \(m\) at \(q=h\).
A rectangle hit at scale \(R\) requires a point of depth \(w\in[v_-/R,v_+/R]\) within \(T/(2\pi R)\) turns, allowing every period.
For an upper point use \(x\) or \(x+1/2\) and \(w=hv_\beta\).
For either lower sign use \(2x\) and \(2w=hv_\beta\).
Squaring doubles the allowed error as well.
Take \(B\ge\max(1,T/(2\pi v_-))\).
Multiplication by \(h\) maps the base arcs onto the required arcs of radii \(Bhv_\beta\), with image length at most \(h\) times the original union length, also across the seam.
Translations and the preimage under doubling preserve length.

The two base depth intervals start at \(v_-/(hR)\) and \(2v_-/(hR)\) with fixed ratio \(v_+/v_-\).
For \(1\le R=o(D')\) on any subsequence, \(D\) times each lower endpoint tends to infinity.
For \(R=D'\) and \(v_->1\) both products are at least \(v_->1\).
A bounded number of dyadic intervals starting at these endpoints thus obey a fixed positive margin.
Their vanishing angular coverage gives vanishing pole probability, without estimating any tail mass.
At \(R=D'\) on a rectangle with \(v_+<1\), the permitted replacement cutoff \(v_+<\alpha<1\) excludes every retained point and leaves \(K_h,m,N_h\) unchanged.

These are precisely [v39 (2)–(3)](../../claims/Yin_C_G0917_v39.md#statement) and the extra critical-scale premise of [v40 (4)](../../claims/Yin_C_G0917_v40.md#statement).
At cutoff \(1/2\) the denominator degree is \(O(D')\), the pole mass is strictly below the required threshold, \(K_h(0)\ne0\), \(m/D'\to\infty\) and \(m/N_h\to0\).
The smaller-scale condition is vacuous on bounded subsequences of \(D'\), which v40 permits.
Its bound \(L_*\) precedes every fixed multiple \(C\).
Choose the integer \(T'>k_0+L_*\) first and then \(C\) strictly larger than the constant in (4) at that rank.
The \(T'-k_0\) occupied entries including the one at \(N_h\) are strictly inside the test range, contradicting the bound by integrality.
This proves (12) on the original sequence.

Now fix \(\varepsilon,B,c_1\) from (12), then \(A\) to lose at most \(c_1/2\).
Since each starting arc has length at most \(2Bv_\beta\), the surviving starts in that band have depth sum at least \(c_1/(4B)\).
Choose \(J\) fixed using \(\sum v_\beta\le M_0/(3Q)\) and the tail of (11), leaving at least \(c_1/(8B)\) by step \(J\).
The estimates apply with a small fixed \(\lambda\) for those parameters or the prescribed vanishing sequence.
Each reached terminal component has positive surplus, \(O(A_J)\) centers, the lifted bounds (8), and representative depth in \([t/2,2^{J+2}t]\) with \(Dv_C\ge1+\varepsilon/3\).
Indeed the endpoint depth is \(2^j(1+o(1))\) times the starting depth and all depths in its component differ by relative \(o(1)\).
The distinct endpoints retain at least \(1/(2+o(1))\) of the shortened starting weight.

Including all marks and then choosing a representative interval of ratio at most \(3/2\) loses at most a fixed factor.
There are boundedly many intervals and uniform relative errors, so a common \([s,2s]\) contains every selected mark and the marked weight is \((1+o(1))\sum_C Ld_Cv_C\).
This gives (13).
Each marked direction is within \(O(s)\) of a tested level-one angle by the terminal witness and the corresponding sector shift.
If several radius-\(v_\beta\) arcs meet, all their centers are within \(4s\) of one another and within \(O(s)\) of one such tested angle.
Each contributes at least \(s\) to its maximal-function measure since \(D_1v_\beta\ge1/2\).
Hence the overlap is bounded, using the whole circle if necessary.
As \(v_\beta\le M_0/(3Q)<1/2\), the sum of arc lengths is twice the marked weight.
Bounded overlap gives the other positive lower bound in (2), and we may take the smaller constant for both.
The band can vary with the input, while \(\delta=\lambda>0\) is fixed for (2).

### The two uses of the marked set (lines 357–424)

Keep \(h\) fixed after extraction, write \(u=hv_\beta\), \(R=\min(D',k)\), and now use the vanishing \(\lambda\) of line 360.
The mass of \(\eta_i^\dagger\) is at most \(M_0/3\) and its mass on \([0,t]\) is at most \(k(t/k)=t\).
Continuous cutoffs at zero and the tightness bound at infinity remove both endpoint atoms for any prescribed weak limit.
Extract \(\rho=\lim R/D'\) and \(\tau=\lim R/k\) in \([0,1]\) while preserving that limit.
The marks need not contain all near-antipodal labels of v51.
The following two verifications replace that inclusion.

1. The exceptional set at level \(h\) is the image of \(\mathcal G_A^c\) under multiplication by \(h\), with length at most \(h|\mathcal G_A^c|\).
   The three tests at \(x,x+1/2,2x\) cost \(O_Q(1/A)\) in total.
   For an admissible observing angle \(y\), the nearest preimage to \(\theta_\beta\) is at distance \(\|y-h\theta_\beta\|/h\).
   Thus all four signs give starts as in the coverage calculation, with \(N_h u=Dv_\beta\log b_h\).
   At any \(1\le R'=o(R)\) the threshold holds eventually even with \(\varepsilon=1\).
   Outside discarded angles the union bound uses only starts with \(u\ge v_-/R'\) and costs at most a fixed multiple of their summed \(u\)'s.
   By (11) this is bounded by a constant times the marked mass at \(ku\ge kv_-/(2R')\), tending to zero since \(k/R'\to\infty\).
   Let \(A\to\infty\) after the upper limit.
   This proves \(\mathcal P(R)\) on every required subsequence.
2. On a compact test rectangle with \(v_->\rho=\lim R/D'\), fix a margin with \(v_->(1+\varepsilon)R/D'\) eventually.
   Every required negative lift then comes from a permitted start by the same angle calculation.
   The set of starts is defined by existence of a witness, hence is fixed when integrating over all observing angles.
   The partition, matching and marks remain the same for every fixed test and every fixed \(A\), even though the onset can change.
   This is where a vanishing exponent allows the subsequent limit in \(A\).

### Denominator, moments and sign multiplicity

In [v51's construction](../../claims/Yin_C_G0917_v51.md#denominator) substitute \(b_h,N_h,D',R\) for its power, order, transition scale and working scale.
Here \(R\ge1,\ m/R\to\infty,\ m/N_h\to0\) and the original cutoff-\(1/2\) denominator has \(O(R)\) factors.
Only (2) of v40 is used for the short presentation under \(\mathcal P(R)\).
The uniform length permits a diagonal agreement horizon \(l_i\le m\) with \(l_i/R\to\infty\).
Discarding terms of divergent normalized exponent and shortening to the first discarded order preserves this limit and both nonzero constants.
Stabilizing all integral comparisons gives the ordered free abelian group with eventually order-preserving evaluations on each fixed finite set.
Reduction over the integral Laurent ring preserves the agreement since the common factor specializes with nonzero constant.
Now [v39 (6)](../../claims/Yin_C_G0917_v39.md#zero-face) gives a zero face dividing a product of binomials and initial scalar \(\pm1\), hence face measure zero.

The original analytic pair, with its degree bound, meets [v37](../../claims/Yin_C_G0917_v37.md#statement) since \(l_i/R,N_h/R\to\infty\) and the weighted Taylor agreement survives reduction.
This gives \(m(Q')\le M_0\) and \(\int|P'/Q'|\le H\) for the original uniform numerator bound \(H\).
For \(0<v_-\le v_+<\rho\) the alternative cutoff \(\alpha>v_+/\rho\) below one excludes the entire rectangle.
If \(Q'\) were constant, the integer-frequency inequality in [v40's length estimate](../../claims/Yin_C_G0917_v40.md#length) bounds numerator length by \(2(1+H)e^{26H}\).
Equation (4) at one larger fixed rank beyond that bound plus \(k_0\) contradicts agreement through \(l_i-1\).
Thus \(Q'\) is nonconstant.
The small measure gives reciprocity up to sign by [v36 (3)](../../claims/Yin_C_G0917_v36.md#reciprocity).
Almost-sure whole-plane coprimality and integrability exclude imaginary-axis zeros by integrating the quotient along bounded imaginary intervals.
A zero-width factor would divide the zero face and create a nonintegrable circle pole in a primitive coordinate.
Consequently the last weight \(w\) is positive.

In [v51 (10)–(11)](../../claims/Yin_C_G0917_v51.md#moments) the logarithmic square bound on compact real intervals permits averaging the plane zero-count identity, including through zero.
The factor is \(2\pi\) per unit order for an imaginary test of integral one.
Reciprocity gives \(U(-v)=wv+U(v)\) and the zero-face limit gives \(U(+\infty)=0\).
The axis and open-strip exclusions give no atom at zero and no mass in \((0,\rho)\).
The slopes give \(b_0=w/2\), and integrating the positive tail gives \(\int v\,d\omega=m(Q')\) and \(\int v^2\,d\omega=2\int_0^\infty U\).
A positive-depth zero persists under specialization by disk comparison and convergence of phase laws, even for bounded \(R\).
The two unit end coefficients make the off-circle root a nontorsion algebraic unit.
[C0855 v2 (SC17)–(SC20)](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) applies at its own degree with all embeddings, giving the squared floor \(1/10\), preserved on enlarging both factors to the entire specialization.
For \(d_i=\deg Q'_i\) and \(f_i(v)=m(Q'_i(e^{-v/R}z))\), Jensen contributes \(R\log^2|p|/2\) per inside root upon integration.
Reciprocity thus gives
\[
  1/10\le4(d_i/R)\int_0^\infty f_i,\qquad d_i/R\longrightarrow w.
\]
Truncation gives \(\limsup f_i\le U\).
For the reverse Fatou step the fixed zero-face cofactor and Hölder give uniformly bounded negative \(p\)-moments for \(0<p<1/(1+m_0)\) with \(m_0\) binomials, including the unit face.
The remaining weights are bounded away from zero, giving the integrable majorant \(O(e^{-cpv})\) for some \(c>0\).
It follows that \(1/10\le4w\int_0^\infty U=4b_0\int v^2\,d\omega\).

For [the local order bound](../../claims/Yin_C_G0917_v51.md#multiplicity), put \(t_i=N_h/R\) and \(\rho_i=\log b_h/t_i=R/D'\).
On a small disk around a limiting pole \(s_0\) strictly above \(\rho\), take \(v_->\rho\) and \(v_+-2v_-+\rho<0\).
Choose its radius below \(\pi/2\) and exclude other zeros of the limiting denominator and the nontrivial analytic limit of the Blaschke products.
Rouché on the boundary and on smaller concentric circles fixes the total number of signed lifts before cancellation and forces them all to approach \(s_0\).
Under \(z=\exp(\mathrm i\theta-s/R)\), the derivative contributes \(-zD_l'/D_l=R\partial_s\log D_l\).
Thus the coefficient of the signed logarithmic derivatives is \(e^{t_i s-\mathrm iN_h\theta}/(b_h t_i)\).
The uniform boundary bound gives signed power sums \(O_n(\Delta_i)\) with \(\Delta_i=t_i e^{-t_i(v_--\rho_i)}\to0\).
The count difference vanishes by integrality, and Newton's identities through the common count \(m_1\) give coefficient differences \(O(\Delta_i)\).
Linearizing the log derivative of the positive over negative polynomial ratio costs \(O(t_i e^{t_i(\rho_i+v_+-2v_-)})=o(1)\).
For a polynomial \(f\), the finite inverse of \(1+\partial_s/t_i\) applied to \(C_i^-f\) tends to \((s-s_0)^{m_1}f\).
Integration by parts clears the negative polynomial, so the limiting quotient paired with this last test has zero contour integral.
An order \(d>m_1\) would give a nonzero residue for \(f=(s-s_0)^{d-m_1-1}\).
This justifies charging only the negative lifts strictly above the line.

### Averaging, constants and the final quantifiers

In [the truncated comparison](../../claims/Yin_C_G0917_v51.md#probability), clearing the Taylor agreement gives expected residual \(O(e^{-v l_i/R}+R/N_h)\) at depth \(v>0\).
Disk averaging gives convergence to zero in probability uniformly on the fixed rectangle.
Excluding denominator modulus below \(\xi\) at \(s=1\) costs at most \(M_0/\log(1/\xi)\) by Jensen.
The remaining bounded Blaschke functions have locally convergent subsequences with nonzero limit at one.
For any limiting phase with weighted zero count above a chosen threshold and the coprimality property, disjoint disks can be chosen with the sum of their test minima times orders still above that threshold.
The local calculation and the second marked-set verification force enough negative lifts on every such extraction.
Shrinking phase neighborhoods would contradict this if no neighborhood had an eventual bound.
The open-set lower limit for the original phase laws, followed by \(\xi\downarrow0\) and integration of tail probabilities up to \(B_0\), leaves error \(O_Q(B_0/A)\).
This controls discarded probabilities without requiring uniform integrability of their counts.

For a point of argument \(\alpha\) in radians all imaginary coordinates are \(R(\theta-\alpha+2\pi n)\), \(n\in\mathbb Z\).
Integrating the sum of an imaginary test of integral one against \(d\theta/(2\pi)\) gives \(1/(2\pi R)\) by tiling the real line.
The plane factor cancels \(2\pi\).
The negatives \(-Z_\beta^h,W_\beta^h\) give exactly \(R^{-1}g(Ru_\beta)\) per start with \(g(v)=\phi(v)+\phi(v/2)\).
There is no factor \(h\) from the earlier preimage test.
For step \(j\) a nonzero test or its perturbation requires \(u_{\rm end}\gg_g2^j/R\).
Hence there are \(O_g(2^{-j}R)\) possible endpoints by total depth.
Injection and (11) give a vanishing normalized error for each fixed \(j\) by uniform continuity, with a summable \(O_g(2^{-j})\) bound for the original contributions.

Put \(\tau_i=R/k\to\tau\).
The comparison sum over marks is the integral of \(g(2^{-j}\tau_i x)/(\tau_i x)\) against \(\eta_i^\dagger\).
For \(\tau>0\) the tests converge uniformly on the compactification at each fixed \(j\).
For \(\tau=0\) their supports escape to infinity with bounded suprema, so tightness gives zero.
Sum using the geometric tail, then send \(A\to\infty\) before \(B_0\to\infty\).
The first moments of the dilated measures are summable, giving local finiteness and (15) on Borel sets strictly above \(\rho\).

If \(\tau=0\), positive mass could only be at \(\rho\), impossible at zero and otherwise giving product \(m(Q')^2\le M_0^2<1/40\).
For \(\tau>0\), [v37 (6)–(7)](../../claims/Yin_C_G0917_v37.md#transfer) with tests increasing to one on the positive axis charges all poles by the \(4k\) original occurrences, so \(b_0\le4/\tau\).
At \(\rho>0\) both \(b_0\rho\) and \(\rho\omega(\{\rho\})\) are at most \(m(Q')\), and the line contributes zero for \(\rho=0\).
Above it the squared dilation weights sum to \((1+1/4)/(1-1/4)=5/3\).
Since \(\int v^2\,d\sigma=\tau\int x\,d\eta^\dagger\), this proves (14) with \(20/3\), permitting an infinite first moment.

The application at line 424 starts at [v56's projection](../../claims/Yin_C_G0917_v56.md#projection) with the denominator and Borel zero formula just checked and (15) in place of its original input.
Weighting by \(v\) and projecting \(\log_2 v\bmod1\) gives the translated bound with factor \(2+1=3\).
A varying simple branch supplies a positive interval density above \(\rho\) by the coordinate derivative bound and symmetry.
Otherwise a constant real part gives an atom, and reflection yields \(\log|b_H|=c w_H\) for each factor.
Singleton comparison above the line and one possible transition value give v56 (15) for the marked limit.
The same extreme-coefficient argument gives a reciprocal unit without neutral conjugates.
Baker independence applies to the actual positive algebraic moduli through their logarithms.
The extra transition class gives \(M_0>1/\sqrt{128(s+1)}\) under the class hypothesis.
After compression the omission argument gives \(r_{\eta^\dagger}+1\ge d/4-O((\log(3d))^{212})\).
As \(M_0\downarrow0\), bounded-degree coefficient finiteness forces \(d\to\infty\) uniformly.
Voutier gives \(\log d>A_*\log\log d>A_*\) eventually for \(A_*=(4M_0)^{-1/3}\), hence \(\log d>A_*\log A_*\).
This gives v56 (17) for each \(0<\theta<1/(3\sqrt[3]{4})\) with the smallness threshold depending only on \(\theta\).
These are conditional alternatives for the prescribed limit, without any assertion of tightness for arbitrary inputs.

Finally \(S_L(a^{-\delta})\) increases as \(\delta\) decreases.
If (3) failed, a strict intermediate \(c'\) would admit arbitrarily late violations for every chosen \(\lambda_j\downarrow0\), so increasing indices can also enforce \(\lambda_j\log a_{i_j}\ge j\).
On a fixed-\(h\) extraction the actual marks form an admissible union and
\[
  \int x\,d\eta_i^\dagger
       = h^2 k_i\sum_{\beta\in E_i^\dagger} v_\beta^2
       \le Q^2 k_i S_L(a_i^{-\lambda_j})<Q^2c'
       \qquad(i=i_j).
\]
Division by the tail threshold gives tightness on this extraction.
Bounded masses give a weakly convergent subsequence on the compactification, by normalization if their limiting mass is positive.
Testing with \(\min(x,T)\) and then increasing \(T\) gives a limit moment at most \(Q^2c'\).
Equation (14) forces \(c'\ge 3(1/40-M_0^2)/(20Q^2)\), a contradiction.
This uses no fixed-exponent lower bound in (3).
A bounded-cost subsequence would contradict either the strict iterated upper-limit condition by (3) or vanishing coverage for every fixed exponent by (2).
This verifies lines 447–451 with \(Q\) fixed before the limits.

### Source completeness and limits of reliance

I found adequate identification and support for the substantive inputs used here.
I accept the established results at the recorded statement and application scopes.
I checked the local arguments and the relevant source records, without a new audit of external proofs, every ancestor of the fixed project lemmas or any proof-assistant formalization.

* [Den09](../literature/Den09/Yin_U001.md#mahler-measure) and [Hay59, Part I, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) give the probability and centered Jensen conventions, including boundary zeros.
  The fixed-rank and interpolation evidence in [R1548](Yin_R_G1548_v1.md#finding), [R1553](Yin_R_G1553_v1.md#finding) and [R1563](Yin_R_G1563_v1.md#finding) concerns the original signed occurrences.
  The boundary derivative attribution [GMR18, §7](../literature/GMR18/Yin_U001.md#gmr18-u001) is present in v29.
* For [Poisson reproduction](../literature/ABR01/readme.md#selected-poisson-attribution) the product is continuous and holomorphic on the closed disk and its neighborhood.
  [R1557](Yin_R_G1557_v1.md#finding) distinguishes the local retained counts from the global power hypothesis and the circle covering proof from its Euclidean attribution.
  For signed residues I use Sha23, Corollary 7.26, p. 73, as inspected in [R1572](Yin_R_G1572_v1.md#sources-and-limits-of-reliance), summing the oriented simple contours.
  For disk stability I use [Sha23, Corollary 7.44](../literature/Sha23/Yin_U001.md#rouche-disk) with strict boundary domination, and for coefficient differences the [Newton recurrence](../literature/Mas12/readme.md#newton-identity-selected-attribution) over \(\mathbb C\).
* [JKS24, Theorem 1.1(i)](../literature/JKS24/Yin_U001.md#jks24-u001) applies to distinct specialized integer exponents with nonzero integer coefficients.
  The normalized period gives the constant \(1/26\).
  [Smy71, p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) applies below the plastic number, with \(z-1\) handled separately for reciprocity up to sign.
  [PR04b, §2, (1)](../literature/PR04b/readme.md#ronkin) identifies the mean only.
  The zero formula is proved in v37 and extended through zero in v51.
  [Wal18, Proposition 7.2.4](../literature/Wal18/Yin_U001.md#wal18-u001) applies to probabilities on the compact metric space \([0,\infty]\).
* I rely on [R1086](Yin_R_G1086_v1.md#raw-p2-whole) for the unchanged capacity and descent inputs behind the unit floor and [R1580](Yin_R_G1580_v1.md#finding) for the unchanged factor and arithmetic arguments of v56, including [Baker's theorem at the inspected statement scope](Yin_R_G1580_v1.md#algebraic-ratios-and-the-strict-class-bound) and [Vou96](../literature/Vou96/Yin_U001.md#height) in total logarithmic measure.
  The earlier findings below cover their own versions and scopes only.
  In particular no earlier matching or exceptional-set conclusion supplies the simultaneous argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0917 v61 statement](../../claims/Yin_C_G0917_v61.md#statement) | Entire fixed statement, integral inputs, power and cost quantifiers, (1)–(3), first crossing and limits. |
| [Finding](#finding) | [Polygons](../../claims/Yin_C_G0917_v61.md#polygons) | Reference label, ordering, tolerance, disjoint unions, maximum, normalized arcs and both conclusions. |
| [Finding](#finding) | [Orders and functions](../../claims/Yin_C_G0917_v61.md#orders) | Every level, signs, depths, fixed ranks, minimum and tie, both interpolations, (4) and weighted residues (5). |
| [Finding](#finding) | [Components](../../claims/Yin_C_G0917_v61.md#components) | Cutoff, generic radii, branches, (6), surplus, disjoint marks and fixed sector injections. |
| [Finding](#finding) | [Contours](../../claims/Yin_C_G0917_v61.md#contours) | Every tested angle and lift, holes, first exit, separation, Poisson control, (7)–(9), both choices of exponent and all onsets. |
| [Finding](#finding) | [Sectors](../../claims/Yin_C_G0917_v61.md#sectors) | Multiplicities in (10), dyadic induction, iteration, termination, injection, both powers and tails in (11). |
| [Finding](#finding) | [Coverage](../../claims/Yin_C_G0917_v61.md#coverage) | Full proof of (12) without tightness, including the diagonal, all pole scales, adjustable cutoff and uniform coefficient contradiction. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0917_v61.md#selection) | Order of choices, terminal weights, one band, (13), all marks, angular overlap, (2) and the vanishing choice. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0917_v61.md#transfer) | Every prescribed tight limit, both replacements of the old exceptional sets, denominator, orders, all lifts, (14)–(15) and line 424. |
| [Finding](#finding) | [Square sum](../../claims/Yin_C_G0917_v61.md#square) | Diagonal choice, compactness, moment direction, factor Q squared, exact iterated lower limit (3). |
| [Finding](#finding) | [Whole fixed v61](../../claims/Yin_C_G0917_v61.md) | Entire argument at the specified hash including the final Scope passage, lines 444–451, both divergence tests and restrictions. |
| [Finding](#finding) | [Closing passage](../../claims/Yin_C_G0917_v61.md#scope) | Disambiguated locator for the same lines 444–451 already bound above, with unchanged implications and limits. |
| [Finding](#finding) | [C0917 v22](../../claims/Yin_C_G0917_v22.md#euler) | Integral Euler recursion and powers. |
| [Finding](#finding) | [v25](../../claims/Yin_C_G0917_v25.md#dyadic) | Integral root and surviving upper divisor in (14) only. |
| [Finding](#finding) | [v26](../../claims/Yin_C_G0917_v26.md#test) | Poisson modulations (8) at the two cutoff horizons. |
| [Finding](#finding) | [v28](../../claims/Yin_C_G0917_v28.md#reflection) | Occupancy at one fixed rank, (3) and reflected interpolation (6). |
| [Finding](#finding) | [v29](../../claims/Yin_C_G0917_v29.md#bounds) | First bound of (A), uniform deletion and count at each fixed rank. |
| [Finding](#finding) | [v29 ranks](../../claims/Yin_C_G0917_v29.md#ranks) | (18) with the full count cap at each level. |
| [Finding](#finding) | [v34 residues](../../claims/Yin_C_G0917_v34.md#meromorphic) | (3)–(4) before global powering, interpolation, sign and weighted extension. |
| [Finding](#finding) | [v34 estimates](../../claims/Yin_C_G0917_v34.md#contour) | (5), (7)–(8), denominator defects and retained counts. |
| [Finding](#finding) | [v36](../../claims/Yin_C_G0917_v36.md#statement) | Ordered group and one-line exclusion as used in v40. |
| [Finding](#finding) | [v36 coprimality](../../claims/Yin_C_G0917_v36.md#coprime) | Simultaneous restriction result for reduced pairs and simple branches. |
| [Finding](#finding) | [v36 reciprocity](../../claims/Yin_C_G0917_v36.md#reciprocity) | Strict measure threshold and specialization. |
| [Finding](#finding) | [v36 factors](../../claims/Yin_C_G0917_v36.md#factors) | Positive widths via integrability. |
| [Finding](#finding) | [v37](../../claims/Yin_C_G0917_v37.md#statement) | All three interfaces at the two working scales including alternative witnesses. |
| [Finding](#finding) | [v37 comparison](../../claims/Yin_C_G0917_v37.md#proof) | Phase convergence, residual, Jensen loss, full counts after cancellation, periods, logarithmic means and boundary integral. |
| [Finding](#finding) | [v39](../../claims/Yin_C_G0917_v39.md#statement) | Subsequence quantifiers in (2)–(3), zero face (6) and finite interval (7) in v40. |
| [Finding](#finding) | [v40](../../claims/Yin_C_G0917_v40.md#statement) | (2) at R and (4) at D divided by h, real pairs, horizon, critical rectangles, mass, degree and independence from the fixed multiple. |
| [Finding](#finding) | [v40 length](../../claims/Yin_C_G0917_v40.md#length) | Integer-frequency bound after cancellation for a constant denominator. |
| [Finding](#finding) | [v41 witness](../../claims/Yin_C_G0917_v41.md#witness) | (7)–(9), original real pair, norms and agreement for every fixed cutoff. |
| [Finding](#finding) | [v41 cutoff](../../claims/Yin_C_G0917_v41.md#exclusion) | Rectangle geometry and change of cutoff below one only. |
| [Finding](#finding) | [v51 input](../../claims/Yin_C_G0917_v51.md#statement) | Full lists and rotated cost at each substituted power. |
| [Finding](#finding) | [v51 scales](../../claims/Yin_C_G0917_v51.md#scales) | (1) with level scale and exterior count cap. |
| [Finding](#finding) | [v51 functions](../../claims/Yin_C_G0917_v51.md#witness) | (2), normalization and distinct angular interpolation. |
| [Finding](#finding) | [v51 denominator](../../claims/Yin_C_G0917_v51.md#denominator) | Construction after proving the smaller-scale condition anew, all properties of the reduced pair. |
| [Finding](#finding) | [v51 orders](../../claims/Yin_C_G0917_v51.md#multiplicity) | Original signed derivatives, linearization and polynomial testing strictly above the transition. |
| [Finding](#finding) | [v51 moments](../../claims/Yin_C_G0917_v51.md#moments) | Borel identity, symmetry, (10)–(11), specialization and integrable majorant. |
| [Finding](#finding) | [v51 probability](../../claims/Yin_C_G0917_v51.md#probability) | Truncated count comparison with the new deterministic starts and angle loss. |
| [Finding](#finding) | [v51 charges](../../claims/Yin_C_G0917_v51.md#charges) | Integration over all periods and dilation test normalization, with endpoint domination verified anew. |
| [Finding](#finding) | [v51 line](../../claims/Yin_C_G0917_v51.md#conclusion) | Zero dilation, unrestricted positive-depth count, transition and second-moment factors through (13) only. |
| [Finding](#finding) | [C0855 v2](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | (SC17)–(SC20) at the actual degree of a nontorsion unit factor. |
| [Finding](#finding) | [C0917 v56](../../claims/Yin_C_G0917_v56.md#projection) | (18)–(19) with the v61 marked limit and strict domination. |
| [Finding](#finding) | [v56 variation](../../claims/Yin_C_G0917_v56.md#variation) | Simple branches and an interval away from the transition. |
| [Finding](#finding) | [v56 constants](../../claims/Yin_C_G0917_v56.md#fixed) | Reflection, atomic support and extreme coefficient for this limit. |
| [Finding](#finding) | [v56 rank](../../claims/Yin_C_G0917_v56.md#rank) | Conditional (16)–(17), extra transition class and small-window restrictions. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure and probability length. |
| [Finding](#finding) | [R1548](Yin_R_G1548_v1.md#finding) | Earlier independent evidence for v29 (A) and the uniform fixed-rank step. |
| [Finding](#finding) | [R1553](Yin_R_G1553_v1.md#finding) | v28 at the fixed-rank reflection interface. |
| [Finding](#finding) | [R1557](Yin_R_G1557_v1.md#finding) | v34 local estimates and retained-list qualification only. |
| [Finding](#finding) | [R1562](Yin_R_G1562_v1.md#finding) | Both conclusions of v40 and the unchanged analytic and localization inputs. |
| [Finding](#finding) | [R1563](Yin_R_G1563_v1.md#finding) | v41 construction and replacement witness. |
| [Finding](#finding) | [R1572](Yin_R_G1572_v1.md#finding) | Earlier independent evidence only for the v51 passages and source scopes specified above. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | Capacity and descent behind the universal unit floor. |
| [Finding](#finding) | [R1580](Yin_R_G1580_v1.md#finding) | Unchanged v56 reasoning from the limiting denominator and comparison onward. |
