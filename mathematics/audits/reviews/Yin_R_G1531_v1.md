---
author: Yin
---

# Independent review of the late coefficient comparison at order four

<a id="finding"></a>
## Whole-proof finding

At 2026-12-12T21:11 UTC I found the [fixed G0345 v914 candidate](../../claims/Yin_C_G0345_v914.md) mathematically valid and recommend acceptance at its stated scope.
I reviewed lines 1–220, SHA-256 `3A38B6FBB50343616C839CB0B0A5B114738B1ACF404AC3C2EFAA1562BA557910`.
I found no blocking mathematical or source gap and made no adoption decision.

**Under the stationary hypotheses there cannot be even an infinite subsequence with all four logarithmic measures zero.**
More generally, on any putative stationary sequence the transformed germ cannot satisfy (6) with the specified \(D,\varphi,\rho\).
For positive measures the implication from that norm bound to a contradiction is proved.
The hypotheses on the measures alone do not supply the norm bound in this argument.

I was a separate Codex reviewer for Yin, outside development and repair, with the fixed input and the review instructions, without proposer discussion, defenses or prior verdicts on v914.
I formed my findings from the candidate, the underlying mathematical arguments and my calculations before consulting project review conclusions.
I then compared the relevant scopes of [R1505](Yin_R_G1505_v1.md#finding), [R1508](Yin_R_G1508_v1.md#finding), [R1510](Yin_R_G1510_v1.md#finding), [R1513](Yin_R_G1513_v1.md#finding) and [R1529](Yin_R_G1529_v1.md#finding).
I take the development credit as attribution in the supplied materials.
I used the following inputs for the prefix and computation checks.

| Input | SHA-256 |
| --- | --- |
| [G0345 v913, lines 1–453](../../claims/Yin_C_G0345_v913.md#statement) | `7C3EA1C1133AC9818CCF2B9C29A7B2B722674B6AFB3741793E6CE96E2650B519` |
| [J0203 initial specification](../../computations/programs/Yin_J_G0203/readme.md) | `B467455704E4C7EEF5AC9969F80CF8854DF2283F985B3477878BAEB00C22F1DD` |
| [Stationary program](../../computations/programs/Yin_J_G0203/stationary.py) | `9087ACC42A5DB7159A0AA2529C71AE0131EB35A18D1876AF5341280AF091A828` |
| [Late program](../../computations/programs/Yin_J_G0203/late.py) | `89B85D8AAD0BF4908809D2670BB0EBB3B9D636DEF4499541FB0D308F9A7AC30B` |

### The input from v913

The hypotheses agree exactly, including the first nonconstant term of \(H\), arbitrary degrees, common factors and the maximum of the four total means.
We have \(J\to\infty\) since \(b\ge1\), and \(k/J\to1\), \(k/(4b)\to\infty\).
The sign \(u\) is given, whereas the eventual unit size of \(c\) needs proof.
The other required prefix output is equality of the original coefficients through \(\lfloor MJ\rfloor\) for each fixed \(M>0\).

I checked the argument for this output and use R1529's independent coverage of the same v913 and stationary program at the hashes above.
It supplies no late matrix estimate.
At 2026-12-12T21:16 UTC I verified that the [v913 assessment](../../claims/Yin_C_G0345_v913.md#decision-stationary-theta) selects R1529 and that the first 453 lines still give the recorded hash after the assessment was appended.
The v909 and v911 proof texts through lines 272 and 377 match the hashes in R1510 and R1513.
I checked the following points in passing from those inputs to v913.

* In the [radial estimates](../../claims/Yin_C_G0345_v906.md#area) one removes common zeros, uses three forms with every pair linearly independent, and adds back the common zero costs.
  Four rotations suffice.
  The rectangle loss is \(O(\mu L^2)\), and exhaustion of regular arcs excludes constant puncture limits at \(b/J\to0\).
  The [stationary law](../../claims/Yin_C_G0345_v909.md#law) gives the centered lift bound \(e^{-\Re w}\) and uniform boundedness of \(Y\) sufficiently far right.
  In [the prefix recovery](../../claims/Yin_C_G0345_v909.md#prefix), subtraction precedes multiplication by the divided denominator, leaving only its constant term against the first untested coefficient.
  The scaled replacement error is \(O(s^{-1/2})\) after taking the input limit at fixed large \(s\).
  Bessel's inequality at one fixed \(s\) bounds the count of distinct occupied indices of order at most \(M\), since each contributes at least \(e^{-2Ms}\).
  Integrality then permits successive stabilization on each enlarged fixed range.
* For (5) of v913 the next index past \((R_*+2)J\) leaves a strictly faster remainder after the finite higher orders are separated.
  The shifted delay bound and rectangle averages recover the amplitudes even when distinct original indices have the same normalized order.
  As \(x\to1\), normality and omission force every limiting centered cover to be constant at a puncture.
  Uniform vanishing of the amplitudes therefore holds on the fixed extraction line.
  Conditioning on \(x\) retains exactly fixed integral displacements in units of \(4b\), by the original circle characters.
  Thus each group's Laurent polynomial vanishes at one and division by \(1-x\) preserves integrality.
  Before division the squared norm is even, since each squared integer has the same parity as the integer and each group's coefficients sum to zero.
  Below four a nonzero such sum must be a binomial of essential supremum two.
* For the arc calculation the Schwarzian in \(t\) is \(1/32+1/(8s^2)\).
  The reflected arc has distinct cusp ends, so the positive coordinate is proportional to \(U(p)/U(1-p)\).
  Its logarithmic derivative is \(b_0/(sU(p)U(1-p))\), giving (7) and the minus sign on the logarithmic derivative term in \(a\).
  The two integral bounds restrict \(P=C/(1-x)\) to at most three unit terms and force a same-sign adjacent pair for a triple.
  I checked the conditional roots at \(i\), the same-group tests at \(-1\) and on the stated angles for each displacement, and the sixth-root projection.
  In the last case the radius is below \(0.035\) at real part \(-3/2\), with imaginary part in \((3.7808,3.7810)\), separated from the odd multiples of \(\sqrt3/2\).
  This leaves \(C=c\eta_k(1-x)\) with \(c=\pm1\), including the exact first index.
* A first discrepancy on a fixed range survives in squared norm at its first normalized order \(\lambda>1\).
  Its lift response has modulus \(|E_\lambda|/\mathcal L\) at delay \(\lambda-1\).
  A first nonintegral delay still has only this linear response after earlier integral changes, and the [two-frequency test](../../claims/Yin_C_G0345_v911.md#disk) works with any strictly higher cutoff.
  At integral order \(j\), each common Schur step used before the difference preserves at least unit delay before division and multiplies the response by \((1-|\sigma_i|^2)^{-1}\).
  Seven divisions suffice for all \(j\ge8\), since the remaining difference has norm at most two and delay \(j-8\), possibly zero.
  Near the puncture \(2\mathcal L<0.8\) suffices directly.
  The cubic squared mean is at most \(148627/40000<4\), forcing a binomial for a nonzero discrepancy.
  A displacement \(m\ge2\) gives modulus two at \(t=\pi/m\), exceeding the restricted bound \(1.92\).
  In (15) the positive shift and \(b_3\le1.59-1/1.59<1\) rule out conditional mean zero and every nonconstant signed power, leaving \(\Delta=-1\) in v913's notation.
  For the fourth coefficient \(\omega^{-3}=-1\) at \(2\pi/3\), so the projected value is an Eisenstein integer.
  The disk misses zero by more than \(0.0108\) and lies inside the open unit disk.
  The point evaluations use continuity on regular arcs after projection.
  This exhausts every finite \(\lambda\), with the cutoff allowed to depend on \(M\).

### Independent checks of the prefix constants

I inspected both native programs and ran each with Python 3.13.15 and `-B` from the repository root as in [J0203](../../computations/programs/Yin_J_G0203/readme.md#scope).
The stationary run reproduced all seven maxima and both restricted maxima.
I also checked the Schwarzian chain rule directly on the proposed composed series through powers four and one of the Schwarzian respectively, at the nineteen rational nodes \(r=j/10\), \(-9\le j\le9\).
With constant zero, derivative one and second derivative zero, the next coefficient is determined by the third derivative at each step.
The displayed inner and proposed output series have degree in \(r\) at most \(d-1\) in order \(d\ge1\), so the Schwarzian coefficients in order \(d\) have degree at most \(d+2\).
The same bound holds on the substituted right side of (10) with the chain rule.
This verifies the identities by interpolation.

I confirmed the qualification in R1529 about the [stationary interpolation explanation](../../computations/programs/Yin_J_G0203/readme.md#disks) at the initial README revision recorded above.
Composition of two copies of \(rq\) gives \(r^2q\), so zero constant alone does not preserve the claimed degree bound.
Here an inner power of exponent \(i\) at order \(d\) costs at most \(d-i\) in degree and the outer coefficient costs at most \(i\).
Both actual substitutions satisfy the required bound.
At 2026-12-12T21:15 UTC I checked the revised README at SHA-256 `F30417A656F577E5685E119C0A4A21D01AAC83097C44483F5B7BDB52599E1CF0`.
Replacing its lines 111–115 in memory with the original sentence recovered the earlier hash.
The revision states precisely the required bounds, resolving this wording issue with both programs and the late specification unchanged.

For a separate interval check I used outward integer rounding in units of \(2^{-90}\), \(u_j=\binom{4j}{2j}\binom{2j}{j}/64^j\), the inhomogeneous equation for \(E\), and degree 38 with tails \((1,80,5)2^{-38}\) for \(U,U',E\).
The native tails \((1,56,5)2^{-26}\) follow by summing \(1,j,5\) against the respective powers at \(1/2\).
After scaling into \([1,2]\) I used odd logarithm powers through 59, bounding the tail by \(2\cdot3^{-61}/(61(1-1/9))\).
The positive beta integral gives log convexity, so endpoint bounds for \(\ell,U'/U\) cover each cell.
With 2044 cells of width \(1/4096\) from \(1/1024\) to \(1/2\), direct series division gave positive Schur divisors and the following upper bounds rounded up to thousandths in the order of (14), then the restricted cubic bounds.
\[
  1.787,\ 2.123,\ 1.166,\ 1.365,\ 1.185,\ 1.598,\ 1.800,
  \qquad 1.400,\ 1.903 .
\]
I verified the small-\(p\) endpoint bound, the half-angle table and the two integral sums, which are below \(3.711864\) and \(5.758023\).
At the sixth root I obtained \(1.7495188<\mathcal L<1.7495189\) and \(0.0347616<\mathcal L-3/\mathcal L<0.0347617\).
At the third root I verified the stated \(\ell,a\) bounds and obtained center in \((0.3283741,0.3283742)\) and radius in \((0.3175012,0.3175013)\).

### Finiteness and location of the disagreement

For \(X=v^4\) the terms of \(\Theta(\zeta v;-\zeta^2v^2T)\) at \(2j\) and \(1-2j\) have signs \((-1)^j\) and \(-(-1)^j\), with root factors \(1,\zeta\).
Their \(v\)-exponents are \(4j^2\) and \(1+4j(j-1)\).
This gives exactly \(A_0-\zeta vB_0\).
The product factors converge locally with summable deviations from one.
For \(0<|v|<1,\ 0<|T|<1\), the base modulus is less than \(|v|\), so no factor vanishes.
The product for \(A_0\) is likewise nonzero, and the same comparison on \(|v|=1\) requires \(v^4\ne1\) for simultaneous omission.
At \(T=0\) the two rows equal one, and at \(v=0\) they are \(1,1-T\).
Inversion permutes the four roots, proving omission throughout the bidisk.
Specializing \(v=-uz^b,\ T=-cz^k\) gives the required model once the signs have been fixed on a subsequence.

Writing \(a_j,b_j\) for the specialized row exponents, I get \(a_j=2(k+2b)j^2-kj\) and \(b_j=a_j-4bj\).
For \(j>0\) the pair is \(b_j<a_j\), followed by \(a_{-j}<b_{-j}\).
The two gaps are \(a_{-j}-a_j=2jk\) and \(b_{j+1}-b_{-j}=(2j+1)k\), the latter also holding at zero.
All row coefficients at these positions are units since \(\alpha=\pm1\).
In a polynomial relation \(P B_0=Q A_0\) cancel any common power of \(z\), leaving both constants nonzero.
For sufficiently large \(j\) earlier pairs cannot reach \(b_j\), and the unique contribution at \(b_j\) is the corresponding unit times \(P(0)\).
This contradicts rationality for each individual specialization, even when \(b,k\) have a common divisor.

Since \(F=vH\) is rational, the order \(N=b+\operatorname{ord}_0(H-H_0)\) is finite.
Both denominators have constant one, so \(\Delta\) is a nonzero integer.
For each fixed \(M\), v913 gives \(N\ge b+\lfloor MJ\rfloor+1\) eventually.
This proves \(N/J\to\infty\) without any rate or growing-cutoff assumption.

### The covering, the model and the early block

I checked [v905 through (4)](../../claims/Yin_C_G0345_v905.md#cover) at \(q=1/4\) as allowed by [v907](../../claims/Yin_C_G0345_v907.md#statement).
The target includes infinity.
The root coordinates at zero and infinity and the logarithmic cusp at one give Schwarzian double coefficients \(15/32,15/32,1/2\) in their respective local coordinates.
The two Gauss solutions give \(x^{1/4}H_+(x)/H_-(x)\) with the same Schwarzian.
The zero value and rotation symmetry reduce the Möbius ambiguity to a scalar.
The unnormalized integrals have the same leading divergence at one.
The normalization \(\phi(1^-)=1\) thus gives the local formula
\[
 R=\frac{\Gamma(5/4)\Gamma(1/4)}{\Gamma(3/4)^2},
 \qquad \phi(z)=\frac{z}{R}\frac{H_+(z^4)}{H_-(z^4)} .
\]
Both beta parameters \(1/2\pm1/4\) are positive.
Neither the large-order estimate of v905 nor the interior-ratio transfer conclusion of v907 applies here.
Since \(F,F_0\) vanish to order \(b>0\), \(F^m-F_0^m\) has order at least \(N+(m-1)b\).
Only the linear term contributes in (2).

The bidisk is simply connected and locally path connected, so the omitted-value map has a unique based lift, holomorphic by local inverse charts.
Its restriction to \(v=0\) is constant in the discrete fiber over zero.
Schwarz in each \(v\)-slice gives modulus at most \(|v|\), and holomorphic division by \(v\) includes the axis by the Taylor series.
The normalized cover commutes with the four rotations by uniqueness, so rotating \(v\) rotates the lift.
The quotient's Taylor powers in \(v\) are multiples of four, giving a bounded holomorphic function of \(X,T\) on the entire bidisk.
The inverse formula gives (3) as a germ with real coefficients.
The global bound comes from the lift, requiring no continuation of a chosen hypergeometric quotient through a cut.

Parseval on smaller tori followed by increasing radii gives \(\sum_{p,l}|[X^pT^l]\mathcal F|^2\le1\).
The single function here is independent of \(b,k\).
For differences \(a,d\in[-21,21]\), \(p=a+(d-l)k/h\) is negative for \(l>d\) eventually.
At \(l=d\) the term requires \(a,d\ge0\), and the factor multiplying its coefficient is \(-u\alpha^d=-u\alpha^{j+j'}\).
There are at most 21 smaller nonnegative \(l\), each with \(p\to\infty\) whenever integral.
Square summability makes their contributions vanish, including when one difference is negative or \(h\) divides \(k\).
This gives (4) in norm in fixed dimension.

### Transformed germs and the corner test

Eventually \(k>21h\) makes the 484 indices distinct, and \(\max I=21(h+k)=O(J)\).
Thus \(N>2b+2\max I\) eventually, separating both lists of 968 indices in (5) within \([0,N]\).
Only coefficients through \(N\) occur.
For the model the transformed function has supremum norm at most one, so multiplication followed by orthogonal compression is contractive by the circle norm on increasing radii.

Schwarz gives \(0<\rho\le1\) and \(1-\rho^N\le N(1-\rho)=o(1)\).
The exact first difference after both transformations is \(D(0)\rho^N\Delta/R\), with modulus at least \(1/R-o(1)\) even for unbounded \(|\Delta|\).
For the model, multiplication by \(D-1\) costs at most \(\|D-1\|_2\le\sqrt{2(1-\Re D(0))}\).
For composition, the harmonic extension of a polynomial's squared boundary modulus majorizes its squared modulus, and composing the extension with \(\varphi\) preserves harmonicity and its value at zero.
Averaging proves the contraction for polynomials, and bounded point evaluation identifies its extension by density with composition on \(H^2\).
The squared distance of row \(j\) from the identity row is at most
\[
 (1-\rho^j)^2+1-\rho^{2j}=2(1-\rho^j)\le2j(1-\rho).
\]
This tends uniformly to zero for the needed nonnegative early indices \(j=O(J)\).
Negative indices remain zero.
The actual germ shares all those early entries, regardless of its continuation.

With row and column labels \(r,t\in I\), the four coefficient indices are
\[
 b+r-t,\qquad 2b+r+t-N,\qquad N-r-t,\qquad b+t-r .
\]
The second is negative, the fourth transposes the first even for complex coefficients, and only \(r=t=0\) in the third can see the difference.
For fixed real \(p\), \(p_{00}=1\), put \(y=A_*p\).
Pairing the image of \((p,\beta y)\) against \((\bar\beta y,p)\) gives \(p^tB_i p+2\beta y^tA_i p\).
Here \(y\) is real and the error on replacing \(y^tA_i p\) by \(\|y\|^2\) is uniform for unit \(\beta\).
Choose the phase separately for each matrix, arbitrarily if the scalar vanishes.
The product of the test norms is \(\|p\|^2+\|y\|^2\).
Thus (6) for the actual matrix and contractivity for the model give
\[
 |p^tB_i p|+2\|y\|^2\le (1+o(1))(\|p\|^2+\|y\|^2)+o(1).
\]
Consequently each corner form has modulus at most \(\|p\|^2-\|y\|^2+o(1)\).
Their difference sees the full discrepancy because \(p_{00}=1\).
The triangle inequality and then \(p\mapsto D_\alpha p\), preserving \(p_{00}\) and the norm, give exactly (9).
There is no assumed convergence of the late blocks.

### The native late program and independent finite comparison

The log-gamma expansion after duplication is valid at shifts of modulus at most \(1/2\).
At order four the first term is \(\log 2\) and the multiplier of \(\zeta(j)\) for odd \(j\ge3\) is \(2(2^{-j}-2\cdot4^{-j})/j\).
It is positive.
The integral after 100 terms bounds the zeta tail by \(100^{1-j}/(j-1)\).
Since \(\zeta(j)\le3/2\), the omitted odd terms from 19 cost at most \(2^{-19}(4/3)\).
For \(t=(x-1)/(x+1)\) the tail after power 27 in \(\log x\) lies between zero and \(2t^{29}/(29(1-t^2))\) at all three tested arguments.
I independently summed these rational bounds, obtaining
\[
 \log(2.1884)<0.783170684<0.783185431<\log R
 <0.783191100<0.783216377<\log(2.1885).
\]
Using odd powers through 29 for the gamma sum, 200 zeta terms and logarithms through power 41 also gave \(2.18843<R<2.18845\).

In the native computation the theta product needs only \(j=0,\ldots,5\) since the next least \(T\)-degree is 25.
Reciprocal powers beyond the retained \(T\)-degree vanish, as do terms outside either side of the square.
The bilateral check covers exactly the surviving indices \(-3,\ldots,3\).
For \(h_m^\pm=[x^m]H_\pm\) the beta integral gives
\[
 h_m^\pm=\frac{\binom{2m}{m}}{4^m}
       \prod_{l=0}^{m-1}\frac{4l+2\pm1}{4l+4\pm1}.
\]
This gives both the native ratio and the product check.
The minus series is a unit and \((XH_0^4)^{22}=0\) in the truncated ring, so the division, substitution and cleared check compute \(J_*=R\mathcal F\) there exactly.
Reversing both axes before and after convolution changes each coefficient difference to its negative, implementing the real transpose.
Python integer floor division in the update gives \(\lfloor y+1/2\rfloor\) also for negative entries.
Missing sparse entries are zero, and each reset follows the entire simultaneous update.

I separately formed the two bilateral polynomials \(A_0,B_0\) and cleared the theta denominator before any series division.
Writing
\[
 W_\pm=\sum_{m=0}^{21} h_m^\pm X^m B_0^{4m}A_0^{84-4m},
\]
I solved \((A_0W_-)J_*=B_0W_+\) in lexicographic order after clearing rational denominators.
Before clearing rational denominators the divisor has constant one.
All 484 coefficients agreed with the native result, including 64 zeros.
The coefficients at \(X,T,XT\) are \(2/15,-1,1/3\), respectively.
I formed the rounded matrix by the actual componentwise row and column differences, used separate row and column sums for the two multiplications, and rounded using quotient and remainder with ties upward.
With \(R_0=43769/20000\), the matrix scale \(10^6\), vector scale \(10^4\) and reset at \((0,0)\), all 80 iterates agreed entrywise with the native ones.
The resulting vector has 475 nonzero entries and
\[
 \|P\|^2=273284461,\qquad
 \|M_*P\|^2=251049408032082551198.
\]

I evaluated the unrounded product by integer convolution with one common coefficient denominator and divided its squared norm by the square of that denominator.
For \(U=4377/2000\) and \(d=(\|P\|^2-\|J_*P\|^2/U^2)/10^8\), exact rational arithmetic gave
\[
 \left\lfloor10^6\|J_*P\|^2\right\rfloor=1202355937895886,
 \qquad
 \lfloor10^{12}d\rfloor=222461810310 .
\]
This reproduces the reported \(10^9\) floor \(222461810\).
Since \(R<U\), for the fixed real vector \(p=P/10^4\) with \(p_{00}=1\) we get
\[
 2(\|p\|^2-\|Mp\|^2)\le2d<0.444923620622
 <0.446<0.456<2000/4377<1/R.
\]
In particular \(456\cdot4377=1995912<2000000\).
The rounded matrix constructs the vector only.
This strict contradiction to (9) relies on neither iterative convergence nor a floating-point tolerance.

### Zero measures, sources and limits

For each \(P_\zeta=A+\zeta B\), \(P_\zeta(0)=1\) and
\[
 m(P_\zeta)=\sum_{P_\zeta(a)=0,\ |a|<1}\log(1/|a|)
\]
with multiplicity, by [Den09 §1](../literature/Den09/Yin_U001.md#mahler-measure) and [Hay59 Part I §1.2 (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001).
I checked the centered formula and boundary treatment on printed pp. 3–4 of the latter edition.
Boundary zeros cost zero.
Simultaneous zero means exclude every interior common zero and every interior hit of \(\zeta^{-1}\) by \(F\), since \(P_\zeta=A(1-\zeta F)\) wherever \(A\ne0\).
At an interior zero of \(A\), \(B\ne0\) and the pole is a regular target value on the sphere.
Thus the disk lift of \(F\) exists and agrees with \(g\) at the origin as a germ.
Taking \(D=1,\ \varphi(z)=z\) gives (6) by compression and contradicts the finite test.
An infinite simultaneous-zero subsequence retains every hypothesis and gives the same contradiction.
A positive mean may include common-factor cost, so it need not imply a target hit after cancellation.
If a target is hit, the based germ cannot give a global disk lift through that point.
The conditional test imposes no smallness of \(N\) times a zero cost.

I found the following source support adequate at statement and applicability depth.

* I checked [Hatcher §1.3, Propositions 1.33–1.34, pp. 61–62](../../literature/pdf/Hat02--author-electronic.pdf#page=70) directly.
  The disk and bidisk have trivial fundamental group and satisfy both connectivity conditions.
  I used R1505's source locators for McMullen Theorems 2.1, 2.27 and 4.39 on uniformization, Schwarz and the punctured sphere, and the gamma and beta identities in NIST DLMF 5.5.1, 5.5.5, 5.7.3, 5.8.2 and 5.12.1.
  The order-four use was checked above and is also covered by R1508.
  R1510 and R1513 identify the applicable character basis, Bessel and Parseval statements in Wal18 and Keh25, applied here on smaller circles and successively in the two variables.
* I checked [Shapiro, Notes on the Dynamics of Linear Operators, §6.9, p. 42](https://users.math.msu.edu/users/shapiro/Pubvit/Downloads/LinDynamics/lindynamics.pdf#page=42) directly for Littlewood's subordination theorem.
  Its holomorphic disk self-map fixes zero, with no injectivity requirement.
  The candidate also proves the norm estimate locally.
* I checked [DLMF 17.8.1](https://dlmf.nist.gov/17.8#E1) and [17.2.4–6](https://dlmf.nist.gov/17.2#E4) for the bilateral product with nonzero argument and base of modulus strictly between zero and one.
  I checked [15.10.1](https://dlmf.nist.gov/15.10#E1) and [15.8.10](https://dlmf.nist.gov/15.8#E10) at \(a=1/4,b=3/4,c=1\), the latter with \(m=0,z=1-p\), and [Li and Sugawa, arXiv:1902.02000v1, §2, pp. 2–3](https://arxiv.org/pdf/1902.02000#page=3) for the disk recursion at interior parameters.
  I used the remaining unchanged source inspections in R1529 for the prefix argument.

I did not re-audit the original source proofs or perform proof-assistant verification.
The [order-four comparison example](../../claims/Yin_C_G0345_v912.md#examples) checks by multiplication and rotation and has \(H=-V(z^4)/U(z^4)=1-z^4+\cdots\), hence \(b/J=1/5\).
The review covers no other limiting ratio, construction of (6) for the general positive-measure case, later proof version or completion of the [unrestricted Task](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [G0345 v914](../../claims/Yin_C_G0345_v914.md) | Entire fixed candidate at the stated hash, all statements, proofs, numerical bounds and limits. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v914.md#statement) | Stationary hypotheses, simultaneous zeros, arbitrary degrees and common factors, and scope of the norm obstruction. |
| [Finding](#finding) | [Disagreement](../../claims/Yin_C_G0345_v914.md#disagreement) | Signs, theta specialization, exponents, both gaps, nonrationality, integrality and every assertion in (1). |
| [Finding](#finding) | [Lift](../../claims/Yin_C_G0345_v914.md#lift) | (2)–(4), local response, global model lift, descent, real coefficients and coincident frequencies in the compression limit. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0345_v914.md#compression) | (5)–(7), indices, multiplier and self-map hypotheses, norm bounds and row convergence. |
| [Finding](#finding) | [Matrix](../../claims/Yin_C_G0345_v914.md#matrix) | (8)–(9), complex phase test, transpose, unique corner, signed conjugation, vector construction and strict rational contradiction. |
| [Finding](#finding) | [Zero measures](../../claims/Yin_C_G0345_v914.md#zero) | Jensen, poles, actual disk lift, subsequences and limits for positive measures. |
| [Finding](#finding) | [v913 hypotheses and conclusion](../../claims/Yin_C_G0345_v913.md#statement) | Agreement of hypotheses, eventual unit and fixed-range quantifiers in (1)–(2). |
| [Finding](#finding) | [v913 theta](../../claims/Yin_C_G0345_v913.md#theta) | Both rows, integer quotient, products, omission in independent variables and specializations including the axes. |
| [Finding](#finding) | [v913 phases](../../claims/Yin_C_G0345_v913.md#phases) | Cutoff, recovery, vanishing, integer division by groups and thresholds used for (2). |
| [Finding](#finding) | [v913 arc](../../claims/Yin_C_G0345_v913.md#arc) | Normalization, expansion, monotonicity and probability bounds at four. |
| [Finding](#finding) | [v913 first amplitudes](../../claims/Yin_C_G0345_v913.md#first) | Original indices, conditional phases and lattice exclusions fixing (9). |
| [Finding](#finding) | [v913 inverse series](../../claims/Yin_C_G0345_v913.md#series) | Centering, model contraction and identities (10)–(11). |
| [Finding](#finding) | [v913 comparison](../../claims/Yin_C_G0345_v913.md#comparison) | Nonintegral and integral discrepancies, delay and Schur bounds through all fixed orders. |
| [Finding](#finding) | [v913 cubic](../../claims/Yin_C_G0345_v913.md#cubic) | Exceptional cubic and projected fourth disk closing the fixed-range premise. |
| [Finding](#finding) | [v913 limits](../../claims/Yin_C_G0345_v913.md#limits) | Dependence on the fixed cutoff and remaining late possibility. |
| [Finding](#finding) | [v905 parameters](../../claims/Yin_C_G0345_v905.md#test) | Target including infinity and gamma ratio only. |
| [Finding](#finding) | [v905 covering](../../claims/Yin_C_G0345_v905.md#cover) | Through (4) and the convergent odd log series at order four. |
| [Finding](#finding) | [v905 delay](../../claims/Yin_C_G0345_v905.md#decay) | (6) on shifted and full half-planes for the prefix comparison. |
| [Finding](#finding) | [v905 centered maps](../../claims/Yin_C_G0345_v905.md#stationary) | Local normality and fixed-radius bounds in the stationary law. |
| [Finding](#finding) | [v907 extension](../../claims/Yin_C_G0345_v907.md#statement) | Validity of the covering and delay inputs at four, excluding the interior-ratio conclusion. |
| [Finding](#finding) | [v909 law](../../claims/Yin_C_G0345_v909.md#law) | Stationary lift and bounded shifted charts for v913 only. |
| [Finding](#finding) | [v909 prefixes](../../claims/Yin_C_G0345_v909.md#prefix) | Integer recovery and finite support on each enlarged fixed range only. |
| [Finding](#finding) | [v911 disk](../../claims/Yin_C_G0345_v911.md#disk) | General centered response, two frequencies and angular derivative at four. |
| [Finding](#finding) | [v911 projection](../../claims/Yin_C_G0345_v911.md#projection) | Conditional Laurent projection and extension on regular arcs. |
| [Finding](#finding) | [J0203 entrance](../../computations/programs/Yin_J_G0203/readme.md) | Inspected specification, inputs, commands, division of roles and finite scope. |
| [Finding](#finding) | [J0203 scope](../../computations/programs/Yin_J_G0203/readme.md#scope) | Separation of the two finite tests and the required analytic reductions. |
| [Finding](#finding) | [J0203 enclosures](../../computations/programs/Yin_J_G0203/readme.md#enclosures) | Coefficients, tails, directed real operations and arc quantities. |
| [Finding](#finding) | [J0203 integrals](../../computations/programs/Yin_J_G0203/readme.md#integrals) | Small arc, endpoint estimates and both probability sums. |
| [Finding](#finding) | [J0203 special angles](../../computations/programs/Yin_J_G0203/readme.md#special) | Sixth-root and third-root comparisons, including the fourth disk. |
| [Finding](#finding) | [J0203 stationary checks](../../computations/programs/Yin_J_G0203/stationary.py) | Source, run, series and independent interval verification for the v913 premise. |
| [Finding](#finding) | [J0203 disks](../../computations/programs/Yin_J_G0203/readme.md#disks) | Actual substitutions and interpolation qualification, bounds and divisors. |
| [Finding](#finding) | [J0203 late comparison](../../computations/programs/Yin_J_G0203/readme.md#late) | All radius bounds, series, indices, scales, iterations, transpose and unrounded estimate. |
| [Finding](#finding) | [J0203 native late program](../../computations/programs/Yin_J_G0203/late.py) | Entire source at the stated hash, rerun, independent rational reconstruction and comparisons. |
| [Finding](#finding) | [J0203 results](../../computations/programs/Yin_J_G0203/readme.md#results) | Stationary maxima, both late norms, defect floor, strict inequalities and limits. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total natural logarithmic measure on probability arclength. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen identity at radius one, interior multiplicity and zero boundary weight. |
| [Finding](#finding) | [v912 example](../../claims/Yin_C_G0345_v912.md#examples) | Order-four comparison and ratio only. |
