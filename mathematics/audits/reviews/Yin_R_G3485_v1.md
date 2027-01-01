---
author: Yin
---

# Independent review of the denominator obstruction at a circle root

## Finding

I found no mathematical gap in either assertion of [C1039 v13](../../claims/Yin_C_G1039_v13.md#statement) or in the stated infimum conclusion.
I reviewed the entire working candidate for Sheng Yin at 2027-01-01T22:37 UTC.
Its full file SHA-256 was `740055B2D2A28F58B6997DABCDD392800E5C764EA3D128D2BDBCFFBF61E85363`.
I was the isolated reviewing agent and took no part in developing the proof.
The assignment identified v10 as adopted.
I formed my initial findings from v13 and the cited mathematical statements with assessment sections withheld.
I then checked the relevant input selections, local source evidence and the common question for scope.
I used no previous proof review, proposer discussion or defense to establish the conclusion.

### Filtering and separated coefficients

The smallest moment index in (3) is \(N-L-d\ge1\).
In the stated range every negative offset therefore uses only the zero prefix, and the offsets zero and one give \(1\) and \(D_1+c\).
Reciprocity gives \(D=P\), and every original node \(x\) disappears through \(D(1/x)=0\).
A torsion root would force all conjugates to be torsion and the logarithmic measure of the monic polynomial to vanish.
Under the hypotheses on the left of (2), the remaining coefficients \(p_y y^N D(z_y)\) have absolute sum at most \(A\).
Their Fourier signs give exactly (4), since the coefficient of \(z^{-j}\) in the test pairs with \(h_j\).
On a gap all terms outside \(0\le j\le K\) in the tested range vanish.
Each \(Bh_j\) is integral by convolution with the integer coefficients of \(D\).

The translated kernels of order \(L+1\) have vanishing combined negative coefficients and give \(\|U\|_1\le A\).
Since \(U(0)=1\), only finitely many radii need to be avoided.
For each admissible radius the reflected polynomial has no zeros on the closed disk and has the original boundary modulus.
Its analytic square root and the product of that root with the removed ratios have product \(U(rz)\).
Both squared coefficient norms equal \(\|U(r\,\cdot)\|_1\) by absolute convergence and boundary orthogonality.
For each selected \(j\), the two convolution parts use the restricted interval \([j/2,j]\) on the first and second factors respectively.
Within each factor these intervals are disjoint, including their endpoints, by strict doubling.
Cauchy–Schwarz and the factor two for squaring a sum give the bound \(4\|U(r\,\cdot)\|_1^2\) for the square sum.
Polynomial convergence as \(r\uparrow1\) and the taper of at least one half give \(b/(4B^2)\le4A^2\).

### Both possibilities for a gap

Monic division over the rationals shows that \(D\mid H_K\) over the complex numbers is equivalent to \(D\mid BH_K\) over the integers.
In this case \(H_K=DF\) has \(F_0=1\) and \(F_1=c\) since \(K\ge1\).
For \(|c|<2\) the only nonpositive powers in the test have coefficients \(t\) at \(-1\) and \(1-t^2\) at zero.
Their pairing is \(1-t^2+ct=W(c)\) and discarding high positive powers leaves it unchanged.
Uniform convergence gives a fixed positive margin over \(V_0\) after rescaling.
The signed inverse monomial gives \(|c|\) for \(|c|\ge2\), including both endpoints.

All roots of \(D\) are simple and nonzero.
The vanishing factors of \(J_m\) thus allow Laurent division by \(D\), with lowest exponent at least \(-dm\) and highest at most \(dm-d\).
The circle factors lie in \([0,1]\) and have mean deficit \(1/m\).
The other factors differ from one uniformly by exponentially small quantities, which gives both product estimates by telescoping.
The coefficient bound \(\|F\|_\infty\le(K+1)\|F\|_1\) limits the mass on the removed arcs to half even with overlaps.
Off those arcs simplicity gives \(|D|\gg_P(K+1)^{-1}\) by comparison with distance to the nearest circle root.
There \(|H_K|\le A(K+1)\), so \(\|F\|_1\ll(K+1)^2\) and \(\|F\|_\infty\ll(K+1)^3\).
The test \(T=T_0J_m/D\) satisfies \(\|DT\|_\infty\le1+O(1/m)\) and loses at most \(O((K+1)^3/m)\) in the pairing.
Taking the prescribed sufficiently large multiple of \((K+1)^3\) for \(m\) contradicts (4) whenever the test fits, proving (6) even for growing divisible truncations.

When division fails, irreducibility forces \(BH_K\) to be nonzero at every root.
Its multiplication determinant on the monic quotient is the product of those values by evaluation at the distinct roots, hence has absolute value at least one.
For a circle root \(\lambda\), splitting the dyadic sum at \(m|z-\lambda|=1\) bounds \(|DT|\) uniformly by two geometric sums, with value zero at the root.
The coefficient at \(-j\) in each kernel is \((1-j/m)\lambda^j\) for \(0\le j\le K<m\).
Since \(\sum_{m>K,\ m\ {\rm dyadic}}1/m\le2/K\), the total taper error is at most \(A(K+1)\).
This gives (7) at each of the \(s\) circle roots.
For \(b>0\) the determinant bound becomes \(1\le C B^d(K+1)^d e^{KM} b^{-s}\), since the exterior factors contribute \(e^{KM}\).
Counting the dyadic powers gives \(\log(R/K)\le(b+1)\log 2\), which yields (8).
If \(b=0\), the first power of two above \(K\) exceeds \(R\) and is at most \(2K\), so \(R<2K\).
Both alternatives imply (9) with constants depending only on \(P,c,V_0\).

### Passing from gaps to the whole window

The initial \(k=1\) needs no nonvanishing hypothesis.
Each replacement selects a nonzero index strictly above \(2k\) and at most \(L/2\), so (5) counts all replacements.
The empty gap \(R=K\) is allowed.
With \(x=\max(B,k)\), the next index in (9) is bounded by \(\exp\exp(3C_1 x)\).
A fixed multiple of \(x\ge1\) costs only a bounded number of exponential iterations.
At termination \(L\le2\lfloor L/2\rfloor+1\) gives the same bounded increase in iterated logarithm from the last gap, or \(L<4k+2\) suffices directly.
Adding the initial \(\log^* B\le B\) and absorbing \(L<4\) proves (2).
Since \(c\ne0\), a fixed ceiling strictly between one and \(W(c)\) applies eventually when \(V\to1\).
Taking \(B\) to be the least common denominator of each rational window gives \(B\ge\sqrt{\log^*L/C(P,c,V_0)}\) eventually.

### Construction above the threshold

For \(0<|c|\le2\) both moduli equal \(|1+tz|^2\) and have integral \(1+t^2\).
At \(c=\pm2\) cancellation gives the continuous quotient \(z^{-2}\).
For \(|c|>2\), the chosen real root satisfies \(|G|=|t||F|\) and \(\int|F|=(1+t^2)/|t|=|c|\).
Thus \(|q|\le1\) throughout.
Poisson averaging multiplies each boundary frequency by \(r^{|l|}\) for \(r<1\), preserving nonnegativity, and the boundary case is the Fejér kernel itself.
The mean over \(y\) of the parentheses is one.
The coefficient at \(y^1\) is \(F\), and the constant coefficient is \((1-1/m)Fq+G/m=G\).
The triangle inequality gives the claimed mean bound with strict slack for large fixed \(m\).

Conjugation symmetry gives real Fourier coefficients for each continuous coefficient function of \(z\).
Uniform approximation of finitely many functions and rational rounding preserve the slack.
The entire \(y^1\) coefficient is already rational, and the \(y^0\) coefficient keeps its constant one and only nonpositive powers of \(z\).
This fixes a single denominator before \(N\) is chosen.
Averaging \(z^{u+Nv-j}\) on the grid gives exactly zero or one, so the same denominator clears every moment.
For \(0\le j\le N+1\), the absolute exponent is at most \(\deg_{z,\pm}J+N(\deg_{y,\pm}J+1)+1<M_N\) eventually.
Equality \(u+Nv=j\) then forces \(v\in\{0,1\}\), and the retained powers give exactly (1).

For any fixed nonconstant monomial, infinitely many congruences to zero would give a subsequence with a fixed integer quotient \(a\) and \(v=a\theta\).
Irrationality forces \(a=v=0\) and hence \(u=0\), a contradiction.
The square root approximation in v13 is uniform for each positive regularization parameter and its removal costs at most \(\sqrt\varepsilon\).
The grid variation therefore tends to the strictly admissible torus mean.
All original weights can be zero and the grid size is linear in \(N\) with choices depending only on \(c,V_1\).

### Source evidence and limits

I accept the normalized root formula used from C1036 v9 on the recorded Den09 and Hay59 evidence.
Den09 supplies the Haar probability convention and its audit derives the root sum from centered Jensen in Hay59, Part I, (1.2), pages 3–4.
Here \(P(0)=1\), circle zeros have integrable logarithms and the leading coefficient contributes \(\log 1=0\).
I checked the Fejér normalization and continuous approximation against the local account of Tao09, Exercise 26, dated 6 April 2009.
The exercise supplies the statement.
The geometric sum gives kernel mass \(O_\eta(1/m)\) outside any fixed arc of radius \(\eta>0\) about one, so unit mass and uniform continuity suffice for the approximation used here.
I used the local source records without separately auditing the original publications.
The finite analytic square sum suggests Paley's lacunary inequality as an attribution to check beyond the cited material.
I verified the finite estimate directly and leave that bibliographic identification unverified.

The two strict bounds identify the infimum because \(V\ge|a_0|=1\).
Attainment at \(W(c)\) remains unspecified.
C1039 v10 supplies context about rationality at all powers for rational interior points and the denominator of a single next moment.
The lower bound here concerns a common denominator over a growing window for fixed \(P,c,V_0\).
It yields no uniform bound for that single moment as \(P\) varies.
This finding covers only the intermediate Claim and makes no Task determination.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1039_v13.md#statement) | I checked the fixed parameters, window, two strict variation regimes and infimum. |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G1039_v13.md#origin) | I checked the mathematical distinction between rational moments and a common denominator. |
| [Finding](#finding) | [Filtered sequence](../../claims/Yin_C_G1039_v13.md#sequence) | I checked the index range, cancellation, integrality and Laurent pairing. |
| [Finding](#finding) | [Separated terms](../../claims/Yin_C_G1039_v13.md#sparse) | I checked the analytic factorization, convolution bound and constant in (5). |
| [Finding](#finding) | [Divisible truncations](../../claims/Yin_C_G1039_v13.md#divisible) | I checked the uniform test, Laurent division, arc estimate and contradiction in (6). |
| [Finding](#finding) | [Other truncations](../../claims/Yin_C_G1039_v13.md#resultant) | I checked the dyadic pairings, integer determinant, exterior product and bounds (7) through (9). |
| [Finding](#finding) | [Length](../../claims/Yin_C_G1039_v13.md#length) | I checked the gap iteration, terminal cases and uniform cost in iterated logarithms. |
| [Finding](#finding) | [Threshold](../../claims/Yin_C_G1039_v13.md#threshold) | I checked the torus construction, rational coefficients, all grid moments and convergence of variation. |
| [Finding](#finding) | [C1036 v9](../../claims/Yin_C_G1036_v9.md#statement) | I used only the one-variable formula for total logarithmic measure. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and probability Haar convention. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the audit's deduction with the leading coefficient and boundary roots. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen hypotheses and the zero correction at circle roots. |
| [Finding](#finding) | [Tao09](../literature/Tao09/readme.md#fejer) | I checked the kernel order, mass and uniform approximation of continuous functions on the circle. |
| [Finding](#finding) | [C1039 v10](../../claims/Yin_C_G1039_v10.md#statement) | I compared the adopted rational realization and single-moment condition for context only. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the full polynomial quantifiers and measure convention solely to delimit this review. |
