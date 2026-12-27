---
author: Yin
---

# Ramification in Theorem 3.1 of ND26 and its use over a fixed number field

## Finding

The proof gives simplicity, the height bound and the lower bound for the root discriminant of **each** nontorsion orbit, given Theorem 2.1 with its absolute constants and the inputs identified below.
I found no missing inference in §3 with the closed-disc step supplied by C940 v1.
The application in §7.1 and Lemma 7.4 meets the hypotheses of (4.4), Theorems 4.1 and 6.1 and Lemma 7.2.
The discriminant bound for unrestricted common divisor \(g\) uses the size of the primitive direction.
I found no substantive misreading in the inspected U002.
There are gaps in the cited lecture proofs identified below, with independent support for the exact formulas used here.

I conducted this isolated review as a delegated Codex reviewer for Sheng Yin at `2026-12-27T17:19` UTC.
I had no role in developing the arguments under review.
In a fresh context I formed my findings from the primary mathematics and the mathematical body of C940 before reading U002, the cited inspections or R2336.
I then compared the dependencies and their stated limits with the passages bound below.
I used no development discussion, assessment history or external web access.

The original is Khai-Hoan Nguyen-Dang, *Schinzel's factorization conjecture*, ND26, Hexagon 2612.05226v1, SHA-256 `9712d0fcc9d569c512357e4f819a7bf4f7b240ad8be50bbd30ab02fab02d78c7`.
I checked all of §3 on printed and PDF pp. 11–20 and the use of its conclusions on pp. 38 and 41–42, including the scale assumptions at the two calls on pp. 43–44.
The rolling ND26 Yin U002 inspected in this comparison has SHA-256 `704AD9488E0ADBE1A4AE882161F7A456F0DBEBD4B8672F6E82814CA03758693F`.
This finding concerns the specified source argument and its applications only.

### The fixed orbit and the size of its degree

Fix irreducible \(F=\sum_{j=1}^t c_jX^{b_j}\) over \(\mathbb Q\) of full affine rank \(s\ge2\), using primitive integral coefficients.
Take primitive \(u\in\mathbb Z^s\), \(N=\|u\|_2\) and \(\nu(u)=\min\{\|v\|_\infty\mid 0\ne v\in\mathbb Z^s,\ v\cdot u=0\}\).
For sufficiently large \(\nu(u)\) the \(a_j=b_j\cdot u\) are distinct and their range is comparable to \(N\) by the minimum width of the Newton polytope on the unit sphere.
Here \(N\to\infty\) and the argument imposes no rate on \(\nu(u)\).
Put \(m=\min a_j\), \(P=T^{-m}F(T^u)\), \(D_z=\sum_j z_j X_j\partial_{X_j}\) and \(R=D_uF\).
Fix a nonzero nontorsion root \(\alpha\) of \(P\), set \(\beta=\alpha^u\) and write \(K=\mathbb Q(\alpha)\), \(d=[K:\mathbb Q]\).
All constants through §3 can depend on \(F\).

I checked AAS25 v2, Théorème 1.2 and (1.1) on p. 2, at statement and applicability depth.
For a fixed integral Laurent system, a component of codimension at least two through \(\eta^u\) with \(\eta\) nontorsion gives a nonzero orthogonal integer vector of bounded Euclidean length, hence bounded maximum norm.
The bound is uniform over the finitely many possible codimensions.
For two fixed coprime Laurent polynomials \(P_1,P_2\) over a number field, a common geometric divisor would give a common divisor there by multiplying its normalized distinct conjugates.
The union of the conjugate intersections still has codimension at least two if nonempty.
The product \(\prod_\sigma(\sigma P_1+Z\sigma P_2)\) over all embeddings has rational coefficients.
Its coefficients in \(Z\) cut out this union since a product of polynomials in \(Z\) is zero exactly when a factor is zero.
Clear denominators and omit zero equations.
This also verifies the number-field use on pp. 38 and 41 for arbitrary nonzero directions.

A proper nonempty subsum is coprime to \(F\) since a quotient would have zero width in every direction and multiplication by a Laurent unit preserves term count.
The finite list therefore gives no vanishing subsum at \(\beta\).
Split the exponents at a gap \(\Delta\gg_F N\) and divide the upper sum by its least power of \(\alpha\).
Where \(|\alpha|_v>1\), the lower sum gives a saving \(|\alpha|_v^{-\Delta}\).
Elsewhere the normalized powers have modulus at most one.
The product formula gives \(\Delta h(\alpha)\le\log\sum_j|c_j|\) with the absolute logarithmic height of p. 5.
For the primitive integral minimal polynomial \(H\), multiplicativity of the finite Gauss norm gives finite contribution \(\log|\operatorname{lc}H|\) to \(dh(\alpha)\).
The archimedean contribution completes the logarithmic Mahler measure, so the coefficients are bounded by \(2^d\exp(dh(\alpha))\).
This gives bounded-degree finiteness and, by considering powers, positive height here.
Hence \(d\to\infty\).
Nonintegrality gives \(dh(\alpha)\ge\log 2\).
For an algebraic integer I checked Dob79, Theorem 1 on p. 391, at statement depth.
Its contrapositive with \(\varepsilon=1/2\) gives \(dh(\alpha)>\log(1+x_d/2)\ge x_d/3\) for large \(d\), where \(x_d=(\log\log d/\log d)^3\).
Together with \(d\le\deg P\ll_F N\) this gives \(d\gg_F N/(\log N)^3\).

The conjugate rows \(((\alpha')^{a_j})_j\) span a Galois-stable space over \(\overline{\mathbb Q}\).
Basis entries have bounded height, so the maximal minors of bounded size give bounded projective height and their ratios to any nonzero one are rational.
There are finitely many such spaces.
Codimension at least two would furnish an independent rational relation from a fixed finite list.
A polynomial on this support divisible by \(F\) would be proportional to it since the only translation of its polytope into itself is zero.
The common-zero bound excludes every such independent relation.
Thus \((a_jc_j)_j\) gives \(R(\beta)=\alpha^{m+1}P'(\alpha)\ne0\).

### Critical points and the field-dependent sum

For the reduced rows \(v_i\) of \(u^\perp\cap\mathbb Z^s\), let \(\ell_i=\|v_i\|_2\).
I verified LLL82, Proposition (1.6), including (1.8) on PDF p. 3.
Multiplying (1.7) with equal indices gives the product bound with factor \(2^{k(k-1)/4}\) in rank \(k\), in the Euclidean span of the lattice.
Existence here also follows by minimizing the product of the squared prefix covolumes over integral bases.
This positive integer is unchanged by size reduction, and swapping an adjacent pair violating (1.5) would decrease its one affected factor.
Exterior duality of primitive lattices gives \(\prod_i\ell_i\asymp N\).
The unit rows thus have volume bounded below, which bounds their dual vectors and applies also to subsets by Hadamard's inequality.
Complete the rows unimodularly and add integer multiples of the last inverse column \(u\) to the other inverse columns to obtain (3.2),
\[
 h_i=c'_iu+k_i/\ell_i,\qquad |c'_i|\le1,\qquad
 (v_j/\ell_j)\cdot k_i=\mathbf1_{i=j},\qquad k_i\perp u .
\]
Thus the basis \(u/N,k_1,\ldots,k_{s-1}\) and its inverse are uniformly bounded.
For \(B_0=10(C_*+10)\), the set \(I=\{i:\ell_i\ge(\log N)^{B_0}\}\) is eventually nonempty.
The short rows outside \(I\) have a common integral kernel with basis \(u,h_i\) for \(i\in I\).
Its covolume is at most the product of the short lengths, so reduction gives integral basis vectors \(e_j\) of polylogarithmic length.
At least one \(D_{e_j}F(\beta)\) is nonzero.

On omitting just row \(i\), the coordinates \(X=T^u S^{h_i}\) have character inverses.
Write \(A_i=D_{h_i}F\) and \(\mathcal C_i=\{r=T_r^u S_r^{h_i}\mid F(r)=R(r)=0,\ A_i(r)\ne0\}\) on this torus.
The order \(j_r\) of \(F(r(1+Z)^u)\) lies in \([2,t-1]\) since the matrix of \(\binom{a_j}{k}\) for \(0\le k<t\) is invertible, including negative exponents.
Write \(L_r\) for its first nonzero coefficient.
The transverse derivative makes the formal local equation a unit times \(S-S(T)\), so \(S(T)-S_r\) has order \(j_r\) at \(T_r\).
The graph derivative \(-SR/(T A_i)\) has order \(j_r-1\) in characteristic zero.
Thus the intersection is isolated, even for points first found over \(\mathbb C_\ell\), and these points are algebraic by dimension zero over the field of definition.

For each \(i\in I\) put \(M_i=N/\ell_i\).
The two reduced kernel lengths \(B,C\) have \(BC\asymp M_i\) by the same volume argument.
Saturation gives coordinates \(x,y\) with character inverses.
After clearing monomials the polynomials \(f,p\) for \(F,R\) have bidegrees \(O_F(B),O_F(C)\) and coefficient sums \(O_F(N)\).
Full rank and distinct terms give positive widths of \(f\) in both coordinates.
With \(D_0=\gcd(f,p)\), the Sylvester rank over \(\mathbb Q(x)\) is \(h_0=\deg_y f+\deg_y p-\deg_y D_0\) since the kernel consists of multiples of \((p/D_0,-f/D_0)\) with multiplier of degree below \(\deg_y D_0\).
This includes \(\deg_y p=0\).
Over \(x_0\) with \(k\) distinct critical points, \(D_0\) is nonzero at each by isolation and the quotients cannot both vanish identically on the fibre.
A surviving quotient gives \(k\le h_0\).
After removing \(D_0(x_0,y)\), the image has degree below \(h_0\) and vanishes at those \(k\) second coordinates.
Thus each nonzero minor of size \(h_0\) has order at least \(k\) there by constant row operations.
Its degree is \(O_F(BC)\) and its coefficient sum is at most \(h_0!(O_F(N))^{h_0}\).
This proves (3.3) and counts each projected minimal polynomial with the required power.
Integral divisibility and Jensen give \(\sum_r h(x(r))\ll_F C\log N\) and the reversed bound \(O_F(B\log N)\) for \(y\).
Returning to \(r\) costs factors \(B,C\) respectively.
The coefficients \(c_j b_j\cdot h_i\) and \(c_j\binom{a_j}{j_r}\) have polynomial size in \(N\) on the same fixed support.
This gives the total bound \(O_F(M_i\log N)\) for \(h(A_i(r))\) and \(h(L_r)\).

The quotients have no common component on \(\mathbb P^1\times\mathbb P^1\) after homogenization in their exact bidegrees \(d_1,d_2\), since neither has a boundary divisor at infinity.
For a nonempty intersection \(Z\) the Koszul sequence on p. 14 gives \(H^1(\mathcal I_Z(d_1+d_2))=0\) from \(H^1(\mathcal O(d_j))=H^2(\mathcal O)=0\).
Restriction onto \(Z\), then onto its residue field at the point, is surjective since the latter restriction is on a finite scheme.
Thus \(K_r=\mathbb Q(r)=\mathbb Q(x(r),y(r))\) has a basis of \(D_r=[K_r:\mathbb Q]\) monomials of exponents bounded by \(O_F(B),O_F(C)\).
The squared absolute embedding determinant is at least \((\mathrm N\mathfrak a)^2|\operatorname{Disc}K_r|\) for the fractional ideal generated by the basis, by the index of its integer span.
The finite projective height contribution times \(D_r\) is \(-\log\mathrm N\mathfrak a\), by the minimum order at each prime.
Hadamard now bounds \(\delta_r=D_r^{-1}\log|\operatorname{Disc}K_r|\) by \(\log D_r+O_F(Bh(x(r))+Ch(y(r)))\).
All \(D_r\) conjugates occur individually, so \(D_r\le\#\mathcal C_i\) and summation proves (3.4).

For \(S_r=r^{v_i}\), the total height costs \(O_F(N\log N)\) per \(i\), while the normalized radical costs \(O_F(M_i\log N)\) since each nonunit prime occurs in a coordinate and \(\rho_{K_r}(r_j)\le2h(r_j)\).
For \(S_r\ne1\) the product formula for \(S_r-1\) gives
\[
 D_r\mathcal E_{K_r}(S_r)=
 \sum_{\mathfrak p}(\operatorname{ord}_{\mathfrak p}(S_r-1)-1)_+\log\mathrm N\mathfrak p+
 \sum_{\tau\colon K_r\hookrightarrow\mathbb C}\log^-|\tau(S_r)-1|.
\]
I checked (2.1) for the actual fields \(K_r\) and \(S_r\ne1\) at parameter \(\lceil(\log N)^6\rceil\).
Writing \(l=\log N\), the total per \(i\) is bounded by
\[
 O_F\big(N/l^5+M_i(l^{19}+l^{7C_*}+l^{6C_*+1})\big).
\]
Here the final exponent includes the power multiplying \(\delta_r\) and \(1+\log D_r=O_F(l)\).
Since \(C_*\ge3\), \(M_i\le N/l^{B_0}\) and there are at most \(s-1\) indices, this and \(\sum_{i\in I} M_i\log N\) are \(o(d)\).
This verifies (3.5) simultaneously for every orbit satisfying (3.1).

### Local coefficients and the finite discs

With \(v=-\log|\cdot|_\ell\) and \(v(\ell)=\log\ell\), each prime of index \(e\) and residue degree \(f\) occurs for \(ef\) embeddings with valuation \(\operatorname{ord}_{\mathfrak p}(\cdot)\log\ell/e\).
For a nonzero element of \(K\), summing \(v^+=\max(v,0)\) over all \(d\) embeddings of \(K\) at each rational place and then over the places including infinity gives \(d\) times its height, and summing \(|v|\) gives twice this.
The gcd \(q\) of the \(a_j-a_1\) divides a fixed nonzero maximal minor of the exponent differences by the adjugate identity and primitivity.
All proper subsums have bounded height and all nonzero \(D_{e_j}F(\beta)\) have height \(O_F(\log\log N)\).
The coordinates have heights \(|u_j|h(\alpha)\ll_F1\).
Thus including the coordinate terms and the extra \(v(t!q)\) or \(1+\log(1+\max_j\|e_j\|)\) in (3.6) proves \(\sum_{\alpha,v}E_v(\alpha)\ll_F d\log\log N\).

At every prime the integers \((a_j-a_1)/q\) include zero and have gcd one.
Products of the linear factors in distinct residue classes have unit resultants, so a polynomial of degree below \(t\) over \(\mathbb Z_\ell\) selects one class exactly.
Applying it to \((D_u-a_1)/q\) gives a nonzero proper subsum.
Writing \(E=E_v(\alpha)\), some derivative of order \(1\) through \(t-1\) has valuation at most \(E+(t-1)v(q)\) since \(F(\beta)=0\).
Iterating \((1+Z)\partial_Z\) uses integral combinations of coefficients and gives (3.8).
At infinity the frequencies \(a_j/N\) are bounded and the chosen gap after scaling is bounded below.
Divided differences of the block indicator vanish inside either block in positive order and mixed differences divide by at least the gap.
Applying this bounded polynomial to \(D_u/N\) gives a nonzero subsum of modulus at least \(e^{-E}\).
Since the factorials through order \(t-1\) are bounded in terms of \(F\), this gives a coefficient of \(F(\beta\exp(zu/N))\) of positive order below \(t\) and modulus at least \(e^{-O_F(E)}\) in (3.9).

For \(v(R(\beta))>E\) some \(v(A_i(\beta))\le E\) by the integral expansions of \(e_j\) in \(u,h_i\).
Fix one such \(i\) per pair.
Normalize \(f(Z,Y)=\lambda F(\beta(1+Z)^u(1+Y)^{h_i})\) by the reciprocal of a largest monomial in modulus.
Then \(|v(\lambda)|\ll_F E\), the coefficients are integral and \(a=f_Y(0,0)\) satisfies \(0\le v(a)\ll_F E\).
The equation \(f(a^2w,ay)/a^2=0\) has integral coefficients and linear term \(y\) in the second variable.
Recursion gives integral \(y(w)\) with zero constant, convergent for \(|w|_\ell<1\).
For \(\phi=ay\), the series \(f_Y(a^2w,\phi(w))/a\) has constant one and integral coefficients, hence is a unit there.
One has \(\phi'(0)=-a\lambda R(\beta)\ne0\).
The coefficient from (3.8) costs at most \(v(\lambda)+2(t-1)v(a)\) extra after scaling.
Subtracting the graph equation shows \(f(a^2w,0)\) is divisible by \(\phi\) with integral quotient.
This forces a coefficient of \(\phi\) of positive degree below \(t\) of valuation \(O_F(E)\).
Differentiation costs at most \(v(t!)\le E\), giving \(v([w^j]\phi')\le CE\) for some \(0\le j\le t-2\) and a constant \(C\) depending only on \(F\).

I checked C940 v1, lines 17–217, independently.
Its current file has SHA-256 `FA4C52A5D600BEBDF5BDD0C4AF52D98BEB6AF489C2EDA7C015865151B1795031`.
The first 11,770 bytes include those lines and have SHA-256 `34D0210568990B18452F51D66729E74EFC1789ABDF5AB3934F02B8993E9D665F`, exactly the candidate identified in R2336.
At radius \(e^{-b}\) in the value group with \(b>\Lambda E\), the scaled coefficients of \(g=\phi'\) tend to zero.
For \(|\tau|_\ell=e^{-b}\), divide \(g(\tau X)\) by its coefficient of largest index \(m_b\) among those attaining the Gauss norm.
The truncation is monic integral and the remaining tail \(T\) has norm strictly below one.
On the complete algebra of null coefficient sequences, polynomial division by this truncation extends by density with quotient and remainder operators of norm at most one.
Each monic cancellation preserves the norm bound.
For the quotient operator \(Q\), the map \(q_1\mapsto1-Q(Tq_1)\) contracts the unit ball by a factor at most \(\|T\|<1\).
Its fixed point is within distance \(\|T\|\) of \(1\), hence a unit by the geometric series.
Multiplying the normalized series by that unit gives a monic integral polynomial of degree \(m_b\).
For \(m_b=0\) the normalized series itself has modulus one on the disc.
For positive degree, monic integral approximants over \(\overline{\mathbb Q_\ell}\) split inside the unit disc.
If \(y_n\) is a root of the approximant \(P_n\) and \(y_{n+1}\) a nearest root of \(P_{n+1}\), factorization gives \(|y_{n+1}-y_n|^{m_b}\le |P_{n+1}(y_n)|\le\|P_{n+1}-P_n\|\).
The ultrametric inequality gives a Cauchy sequence, and division by the limiting linear factor permits induction.
Translation on the closed disc preserves the algebra by density and the inverse translation, so the unit leaves all orders unchanged.

Taking the constant term gives
\[
 v(g(0))-\mu_b=\sum_{g(w)=0,\ v(w)\ge b}(v(w)-b),\qquad
 \mu_b=\min_j(v([w^j]g)+jb)\le CE+(t-2)b .
\]
For \(\Lambda>C\) the weights from index \(t-1\) on are strictly larger, so \(m_b\le t-2\), including boundary zeros with their multiplicities.
Decreasing \(b\) through \((\log\ell)\mathbb Q\) to \(\Lambda E\) exhausts \(v(w)>\Lambda E\).
Every finite subset occurs in one disc with the same orders.
Thus the total multiplicity remains at most \(t-2\).
Using \(v(a)\ge0\) and \(|v(\lambda)|\le C_\lambda E\) gives (3.11) in the form
\[
 v(R(\beta))\le(C+C_\lambda+(t-2)\Lambda)E+
 \sum_{\phi'(w)=0,\ v(w)>\Lambda E}v(w).
\]
When \(E=0\), \(\mu_b\to0\) and all radii used remain strictly below one.

### Source of the closed-disc estimate

Che09b v1, Theorems 2.4.4 and 2.5.1, pp. 25–26, state the needed disc formulas for this application, taking inner radius zero and handling constant \(g\) directly.
I confirmed the defects in the cited proofs against Che09b U001 and R2336.
On p. 17 the nearest preceding nonzero coefficient can miss an intervening critical radius.
For \(2+8w+w^2+w^3\) over \(\mathbb C_2\), the comparison gives \(1/8\), while indices zero and two maximize together at \(2^{-1/2}\) below one.
For each fixed \(r<1\), only finitely many indices can maximize at any radius up to \(r\) since the tail is uniformly smaller than the nonzero constant.
On p. 26 the last maximizing index for \(w-\ell\) jumps at \(\ell^{-1}\), where the boundary contribution is zero.
On p. 27 the increment away from a critical radius must include every earlier zero.
For roots \(\ell^3,\ell^2,\ell\), increasing the radius from \(r'=\ell^{-2}\) to \(r\in(r',\ell^{-1})\) gives \(2\log(r/r')\), twice the printed increment.
C940 bypasses these inferences.

I also checked the alternative in U002 against Ber21b, Corollary 1.2 on p. 157.
For \(|\tau|_\ell=e^{-b}\) one can choose algebraic \(\tau\) by approximation, so the normalized coefficients lie in the complete discrete valuation ring of \(\mathbb Q_\ell(\alpha,\tau)\).
Normalization at the **first** maximizing index makes the preceding coefficients lie in its maximal ideal.
For positive index the distinguished polynomial has all roots strictly inside the unit disc and the formal unit has modulus one on that open disc.
At index zero the series itself is a formal unit.
The constant term thus gives the weighted identity, and a slightly larger open disc with \(\Lambda E<b'<b\) gives the closed-disc count bound.
This uses the corollary at statement depth only.

### Ramification and the sum over exceptional contacts

Each counted zero gives \(T_r=\alpha(1+a^2w)\), \(S_r=1+\phi(w)\).
Differentiation gives \(R(r)=0\) and \(S_r f_Y=\lambda A_i(r)\ne0\).
Both increments \(T_r/\alpha-1,S_r-1\) have valuation at least \(v(w)\).
For fixed choices \(T_r\) determines \(w\) and the graph calculation gives multiplicity \(j_r-1\) in \(\phi'\).
When \(S_r\ne1\), the expansion in \(1/S_r-1\) from \(r\) still has integral coefficients after multiplication by \(\lambda\), since both intervening ratios are units.
Its linear coefficient has valuation \(v(a)\).
Choose \(\Lambda>C\) at the outset also larger than the constant in \(v(a)\ll_F E\), so every counted zero has \(v(w)>\Lambda E\ge v(a)\).
Strict dominance gives \(v(F(T_r^u))=v(A_i(r))+v(S_r-1)\) in (3.12).
For \(S_r=1\) the root \(T_r\) has multiplicity \(j_r\) in \(P\), so simplicity excludes every root of \(H\) from that centre.

A good prime of \(K_r\) is unramified, lies over \(\ell>t\), and makes all \(c_j,r_j,A_i(r),L_r\) units.
For \(\operatorname{ord}_{\mathfrak p}(S_r-1)=1\) there, \(T_r\) is a unit since it is a character of \(r\), and (3.12) gives constant term of order one in \(P(T_r(1+Z))\).
Its leading coefficient is a unit and reduction has exact order \(j_r\) at zero by \(L_r\).
Over \(L=(K_r)_{\mathfrak p}\) the monic normalization splits by lifting the coprime factors \(Z^{j_r}\) and its complement.
The complement has unit constant term, so the degree \(j_r\) factor is Eisenstein and contains \(\alpha/T_r-1\).
Its root has valuation \((\log\ell)/j_r\), forcing ramification index and degree \(j_r\) over \(L\).

Coprime monic factors lift over a complete discrete valuation ring by correcting them modulo successive powers of a uniformizer.
For reductions \(A,B\), the correction map \((U,V)\mapsto UB+VA\) with degrees below \(\deg A,\deg B\) is injective by coprimality and bijective onto polynomials of degree below \(\deg A+\deg B\) by dimension.
Completeness gives the lift.
For \(W=\mathbb Q_\ell(\alpha)\), lift a generator of the finite residue extension of \(L/\mathbb Q_\ell\) to an integral element of \(L\).
Its degree is at least the residue degree, already \([L:\mathbb Q_\ell]\) by unramifiedness and the degree formula.
Its minimal polynomial therefore has separable irreducible reduction.
Over the residue field of \(W\) this reduction splits into pairwise coprime irreducibles.
For each corresponding monic factor over \(W\), a root has residue degree at least the degree of the reduced factor, already the full degree of the lift.
Thus \(L(\alpha)/W\) is unramified even when the fields intersect nontrivially.
Multiplying ramification indices in both towers gives \(e(W/\mathbb Q_\ell)=j_r\).

Since \(\ell>j_r\), the leading derivative term of the Eisenstein factor has valuation \((j_r-1)\log\ell/j_r\) and all others have valuation at least \(\log\ell\).
The complementary factor at the root and all scaling factors are units, giving the same valuation for \(R(\beta)\).
The example on pp. 11–12 has translated coefficients \(229/81,-229/27,32/3\) through order two and \(S_r-1=-229/256\), giving exactly this quadratic case.
Count each pair \((\alpha,\ell)\) with any good simple assignment only once.
Above a prime \(\mathfrak P\) of \(K\) of index \(e=j_r\) its contribution over all such embeddings is at most \(ef(e-1)\log\ell/e=(e-1)\log\mathrm N\mathfrak P\).

I verified this prime-by-prime comparison against Con26g, Theorems 4.8 and 4.13.
The index of the integers in the trace dual is the absolute value of the trace determinant, hence the norm of the different.
The wording on p. 11 needs the absolute value around the signed determinant, as U002 observes.
For a prime \(\mathfrak p\) of index \(e\), the trace test on \(\ell\mathfrak p^{-(e-1)}\) modulo \(\ell\) vanishes by nilpotence.
For \(\ell\mathfrak p^{-e}\) the other factors vanish and the \(e\) filtration quotients at \(\mathfrak p\) give \(e\) times the nonzero residue trace.
Thus the different exponent is at least \(e-1\), with equality for \(\ell\nmid e\) regardless of other primes over \(\ell\).
In \(K_r\) the normalized weight of ramified primes is at most \(\delta_r\).
Primes dividing \(t!\prod_j c_j\) cost \(O_F(1)\) per point and the other exclusions cost at most twice the relevant heights.
This bounds the normalized bad-prime sum over \(r\) by \(O_F(M_i\log N)\).

Group the remaining assignments by \(i,r,\ell\).
For each distinct \(\alpha\) the total zero weight is at most \((t-2)v(\alpha/T_r-1)\) in that group.
Remove \(Z^{m'}\) from \(P(T_r(1+Z))\) with \(m'=j_r\) for \(S_r=1\) and zero otherwise.
Translation by one preserves the Gauss norm in both directions.
Factoring the polynomial gives the sum of positive root valuations as
\[
 v([Z^{m'}]P(T_r(1+Z)))-\min_j\{v(c_j)+(a_j-m)v(T_r)\}.
\]
It dominates the sum over distinct assigned roots, so the contact is charged once per group.
Here \(v(S_r)=0\) gives \(N|v(T_r)|\le\sum_j|v(r_j)|\).
After this coordinate cost, the upper bound uses \(v^+(L_r)\) for \(S_r=1\) and \(v^+(A_i(r))+v(S_r-1)\) otherwise.
For \(S_r\ne1\) every remaining positive order \(k=\operatorname{ord}_{\mathfrak p}(S_r-1)\) satisfies \(k\le2(k-1)_++\mathbf1_{\mathfrak p\ {\rm bad}}\).
A subset of the \(ef\) embeddings over this prime costs at most \(k\log\mathrm N\mathfrak p\).
The \(D_r\) distinct conjugates of \(r\) in (3.5) recover exactly the unnormalized excess, and the same accounting works for bad primes and heights.
Consequently these grouped terms are \(o(d)\), even if many roots lie near one point.
Adding the errors in (3.7) and the tame contributions proves (3.10).

### The two complex radii and the product formula

At infinity take \(E=E_\infty(\alpha)\ge1\).
By (3.7), the roots with \(|R(\beta)/N|\ge e^{-C_0 E}\) contribute \(O_F(d\log\log N)\) to (3.13).
If \(|R(\beta)/N|<e^{-C_0 E}\), some \(|D_{k_i}F(\beta)|\ge e^{-C_0 E}\) for large fixed \(C_0\).
Indeed the nonzero derivative in an \(e_j\) direction has modulus at least \(e^{-E}\) and its expansion in \(u/N,k_i\) has coefficients \(O_F(e^E)\).
For \(f(z,w)=F(\beta\exp(zu/N+wk_i))\), bounded frequencies and the coordinate terms of \(E\) bound the first two derivatives and the function by \(M=e^{O_F(E)}\) on the unit bidisc.
Set \(m_0=|f_w(0,0)|\), \(r_0=m_0/(8M)\).
For \(|z|\le r_0^2\), the map \(w\mapsto w-f(z,w)/f_w(0,0)\) has derivative bounded by \(1/4\) on \(|w|\le r_0\) and moves zero by at most \(r_0/8\).
Uniform iteration gives a holomorphic graph with \(|f_w|\ge m_0/2\), \(|\phi'|\le2M/m_0\) and \(|\phi(z)|\le e^{C_1E}|z|\) on a disc of radius \(e^{-C_1 E}\).

Factoring \(f(z,0)\) as \(-\phi(z)\int_0^1 f_w(z,s\phi(z))\,ds\) and bounding the first \(t\) Taylor coefficients of the integral by Cauchy transfers (3.9) to a coefficient of \(\phi'\) of index at most \(t-2\) and modulus at least \(e^{-C_2 E}\).
At \(\varrho=e^{-L}\) the largest scaled modulus through that index range is at least \(e^{-C_2 E}\varrho^{t-2}\).
Cauchy on half the graph radius bounds the normalized tail on \(|Z|\le2\) by \(O_F(e^{O_F(E)}\varrho)\) for \(L\ge C_3 E\) sufficiently large.
The maximum over radii in \([1,2]\) of the minimum circle modulus is positive and continuous on the compact family of truncations with largest coefficient modulus one.
Rouché gives at most \(t-2\) zeros within the chosen circle and Jensen gives (3.14) using \(\phi'(0)=-R(\beta)/(Nf_w(0,0))\).
The boundary modulus of the derivative is bounded below by a fixed positive multiple of \(e^{-C_2 E}\varrho^{t-2}\).
Shrinking the Jensen sum to radius \(\varrho\) costs at most \((t-2)\log 2\), giving
\[
 \log^-|R(\beta)/N|\le C_4(E+L)+
 \sum_{\phi'(z)=0,\ |z|<e^{-L}}\log(e^{-L}/|z|).
\]
At a counted zero \(R(r)=0\), \(A_i(r)=f_w/\ell_i\ne0\) and (3.2) gives \(S_r=\exp(\ell_i w)\), \(T_r=\alpha\exp(z/N-c'_i\ell_i w)\).

At \(L_0=(C_3+C_1+1)E+10\log\log N\), a nonempty sum requires \(|z|,|w|\le(\log N)^{-10}\).
For fixed \(i,r\) the exponential periodicity gives \(O(1+\ell_i(\log N)^{-10})\) choices of \(w\).
For each choice any such \(z\) must satisfy \(q_0(z)=F(r\exp(-zu/N-wk_i))=0\) since the argument of \(F\) equals \(\beta\).
The exponential sum is nonzero by distinct frequencies.
Normalize the largest derivative modulus at zero through order \(t-1\) to one, possible by Vandermonde.
The equation \(\prod_j(\partial_z+a_j/N)q_0=0\) has a bounded companion matrix and bounds the normalized function uniformly on \(|z|\le4\), even for nearly equal frequencies.
Cauchy gives a point in the closed unit disc where the function has modulus at least \(1/(t-1)!\).
Jensen there at radius three counts \(O_F(1)\) zeros in the unit disc, using a limiting radius if needed.
Each \(i,r,w,z\) determines \(\beta\), then \(\alpha\) by primitivity.
Thus at most \(O_F(\sum_{i\in I} M_i(1+\ell_i(\log N)^{-10}))=O_F(N(\log N)^{-10})\) roots need the second radius.
Their total extra cost of \(\log N\) per root is \(o(d)\).

At \(L=C_5(E+\log N)\), put \(\xi=\ell_i w\).
The quantities \(|\xi|,\ |S_r-1|,\ |T_r/\alpha-1|\) are \(O_F(Ne^{O_F(E)}|z|)\le e^{-L/2}\).
For \(S_r\ne1\), expanding \(F(r\exp(-\xi h_i))\) about \(r\) gives linear term \(-\xi A_i(r)\).
The error relative to this term is \(O_F(N^3e^{O_F(E)}|\xi|)\) since \(\|h_i\|\ll_F N\) and \(|A_i(r)|\gg_F e^{-C_0 E}/N\).
One fixed \(C_5\) makes that ratio at most \(1/4\) and ensures \(N^3e^{O_F(E)}\le e^L\) with the needed constants.
Since \(|S_r-1|\le(1+o(1))|\xi|\), we obtain (3.16), \(|F(T_r^u)|\ge|A_i(r)||S_r-1|/2\).
For \(S_r=1\) simplicity excludes the centre again.
In both cases
\[
 0<|\alpha/T_r-1|<N^{-3},\qquad
 \log(e^{-L}/|z|)\le\log(N^{-2}/|\alpha/T_r-1|).
\]
In each \(i,r\) group each \(\alpha\) occurs with total multiplicity at most \(t-2\).
Distinct roots give distinct zeros for Jensen on \(|Z|=N^{-2}\) applied to \(F(T_r^u(1+Z)^u)/Z^{m'}\).
The perturbations cost bounded factors since \(N|Z|=N^{-1}\) and \(N|S_r-1|=o(1)\), and division costs at most \(2t\log N\).
The boundary log supremum is bounded above by \(O_F(\log N+\sum_j\lvert\log|r_j|\rvert)\).
The centre costs at most \(\log^-|L_r|\) for \(S_r=1\) and \(\log 2+\log^-|A_i(r)|+\log^-|S_r-1|\) otherwise.
The embedding sums in (3.4) and the archimedean part of (3.5) give \(o(d)\) over all groups.
Thus (3.7) gives (3.13).
The product formula applied to the nonzero \(R(\beta)\) yields
\[
 d\log N-O_F(d\log\log N)
 \le\sum_{\alpha'}\log|R((\alpha')^u)|
 =\sum_{\alpha',\,v\ {\rm finite}}v(R((\alpha')^u))
 \le\log|\operatorname{Disc}K|+O_F(d\log\log N)
\]
by bounding the signed finite sum by (3.10).
Division by this orbit's \(d\) proves the stated logarithmic root discriminant estimate.

### Change of field and scale

In §7 let \(K\) now be a fixed number field, \(F\) fixed irreducible of full affine rank \(n\ge2\) over \(K\), \(a=ga_*\) with \(g>0\), \(a_*\) primitive and \(N_*=\|a_*\|_\infty\).
Assume \(\nu(a)=\nu(a_*)\to\infty\).
Normalized geometric factors of \(F\) form a single orbit without repetitions over \(K\) by irreducibility in characteristic zero.
Extending embeddings of \(K\) gives one rational orbit after removing repetitions from their product.
Its primitive squarefree representative \(R_0\) is rationally irreducible, divisible by \(F\) over \(K\) and full rank by width additivity.
For any nontorsion root \(\alpha\) of \(F_a\), apply Theorem 3.1 to this fixed \(R_0\) at \(\alpha^g\) in direction \(a_*\).
Divisibility and \(g\alpha^{g-1}\ne0\) give simplicity for \(F_a\), while \(h(\alpha^g)=gh(\alpha)\) gives \(h(\alpha)\ll_{K,F}1/(gN_*)\).
Euclidean and maximum norms differ by at most a factor \(\sqrt n\).

Write \(L=K(\alpha)\), \(d=[L:K]\), \(H\) the irreducible polynomial over \(K\), and \(\operatorname{rd}(E)=|\operatorname{Disc}E|^{1/[E:\mathbb Q]}\).
The quantity \(D_K(H)\) sums \(\log(\|H\|_v^{2d-2}/|\operatorname{disc} H|_v)\) at finite places with weights \([K_v:\mathbb Q_v]/[K:\mathbb Q]\) and the coefficient Gauss norm.
At a finite place a primitive integral scaling \(H_v\) has discriminant modulus \(|\operatorname{disc} H|_v/\|H\|_v^{2d-2}\).
For (4.4) the truncations on p. 22 are integral in every component by using the polynomial expression inside the unit disc and the inverse expression outside.
With \(1\) their determinant in the power basis is \(\operatorname{lc}(H_v)^{d-1}\), giving trace discriminant \(\operatorname{disc}H_v\) divisible by the maximal order discriminant.
This works for \(H(0)\ne0\) without integrality of \(\alpha\).
The tower formula gives \(\operatorname{rd}(L)\ge\operatorname{rd}(\mathbb Q(\alpha^g))\) since the relative discriminant norm is at least one.
Applying the formula also over \(K\) gives
\[
 D_K(H)\ge\frac{\log\mathrm N_{K/\mathbb Q}\mathfrak d_{L/K}}{[K:\mathbb Q]}
 =d\big(\log\operatorname{rd}(L)-\log\operatorname{rd}(K)\big)
 \ge d\log N_*-O_{K,F}(d\log\log N_*).
\]
This checks the full factor \(d\) in (7.1) even for a proper subfield \(\mathbb Q(\alpha^g)\subsetneq L\).
For \(g\le(\log N_*)^4\) replacing \(N_*\) by \(N=\|a\|_\infty=gN_*\) costs at most \(4d\log\log N_*\).

### Application in Lemma 7.4

Take \(a=Vw\) with saturated column lattice of rank \(s\ge2\), \(\|V\|_\infty\le N_*^{o(1)}\), \(\nu(w)\ge N_*^\rho\) for fixed \(\rho>0\) and \(G=F_V^\circ\) irreducible under every full-rank lattice containing \(w\).
In the small \(g\) range, \(\nu(V)\ge\nu(a)\) gives full rank of \(G\) by Lemma 7.2.
Its support differences are \(N^{o(1)}\) by coordinate widths.
A rational left inverse from a nonzero maximal minor has size \(N^{o(1)}\), giving \(\|w\|_\infty=N^{1+o(1)}\) together with the bound on \(V\).
Since \(N=N_*^{1+o(1)}\), the relation bound gives \(\nu(w)\ge N^{\rho/2}\) eventually.
Theorem 6.1 allows this varying \(G\) and gives one \(w=r+Bc\) for every \(q\le N^\delta\) simultaneously, with \(\rho'=\min(\rho/4,1/(8s))\), \(0<\gamma<\rho'/(100(C_s+1))\), \(\delta=\gamma/(4s)\).

Use \(J=F(x^{Vr}y^{Vc})\) and the primitive part \(J_0\) in \(y\) of \(G(x^r y^c)\), clearing monomials.
Laurent divisibility gives polynomial divisibility by coprimality with \(xy\).
No factor specializes identically to zero because the exponents on the line are distinct.
Discarded torsion factors specialize to units or torsion factors.
A nonzero nontorsion root of the discarded content would force each \(Vc\)-weight class of \(F\) to vanish separately on the line at that root.
There are at least two classes by full rank and \(Vc\ne0\), so the fixed finite subsum exclusion applies.
Thus \(J_0(T,T^B)^\circ=F_a^\circ\) up to units.
For \(a_q=B\bmod q\) in the prescribed range, (6.2) gives irreducibility of \(G(x^{r+a_qc}z^{qc})\) in \(K(x)[z^{\pm1}]\).
There \(J_0(x,x^{a_q}z^q)\) differs from this polynomial by a unit since the content and monomials become units.
Each coefficient of \(y^j\) acquires the Laurent unit \(x^{a_qj}\) at power \(z^{qj}\), preserving primitivity, so Gauss gives (4.2).

Put \(L_x=\max(1,\deg_x J)\) and \(N_0=B\deg_y J_0\).
Distinctness on the line keeps \(h_1(J)\) bounded.
By (6.1), \(B\) lies between \(N^{1-\gamma+o(1)}\) and \(N^{1+o(1)}\), and \(\|Vr\|_\infty\ll BN^{-2\delta+o(1)}\) gives \(L_x\le BN^{-\delta}=o(N)\).
The extreme \(y\)-terms give \(B\deg_y J\le\operatorname{width}(F_a)+L_x\).
Conversely Lemma 7.2 gives \(N\ll_F\operatorname{width}(F_a^\circ)\le N_0+L_x\).
Thus \(N_0\asymp_F N\) and \(1\le\deg_y J_0\le\deg_y J\).
For \(\sigma=\delta/2\) one has \(L_x\le BN_0^{-\sigma}\) and \(N_0^{\sigma/1000}\le N^\delta\) eventually.
A splitting yields a squarefree irreducible \(H\) over \(K\), coprime to \(T\), dividing \(J_0(T,T^B)\) with nontorsion roots and \(1\le d\le(N_0+L_x)/2\).
Since \(\log N_0=\log N+O_F(1)=\log N_*+O_F(\log\log N_*)\), equation (7.1) gives \(D_K(H)\ge(1-o(1))d\log N_0\).
Theorem 4.1 would force \(d\sim N_0\), a contradiction.

For arbitrary \(g\), saturation gives integral \(w_*=w/g\).
Every lattice containing \(tw_*\) for \(t\mid g\) contains \(w\).
Both relation lengths and the primitive size persist for the corresponding directions.
If the conclusion failed for some \(t\mid g\) up to \((\log N_*)^4\) infinitely often, selecting one such divisor at each failure would contradict the small-divisor proof for that sequence.
Power substitution preserves torsion removal, so \(f(T^t)\) is irreducible for these \(t\), with \(f=F_{a_*}^\circ\) normalized with nonzero constant term.
For a root \(\alpha\) of \(f\), the tower law reduces the question to \(T^g-\alpha\) over \(K(\alpha)\).
I checked the alternatives in Cap01 I–II and JP18, Theorems 2.1–2.2, and the direct argument in U005.
For prime exponent \(p\) a proper factor of degree \(0<j<p\) gives a product of roots with \(p\)-th power \(\alpha^j\), making \(\alpha\) a \(p\)-th power by Bézout.
For \(g=rp\) with odd prime \(p\), in the absence of the two obstructions induction gives irreducibility of \(X^r-\alpha\).
If a root were a \(p\)-th power in the field it generates, its norm \((-1)^{r+1}\alpha\) would also be a \(p\)-th power in the base field, so removing the sign would give the excluded \(p\)-th power representation of \(\alpha\).
For powers of two, if \(s_0^2=\alpha\) defines a quadratic extension, a square \(s_0=(x+ys_0)^2\) forces \(2xy=1\) and \(\alpha=-4x^4\).
With \(4\mid g\) and the exceptional obstruction excluded, both \(s_0\) and its conjugate \(-s_0\) must therefore be nonsquares.
This excludes \(s_0=-4z^4\) since it would make \(-s_0=(2z^2)^2\).
Induction over the quadratic field then gives degree \(g/2\) there and degree \(g\) over the base.

The case \(4\mid g,\ \alpha=-4z^4\) contradicts the test at four via \(T^2\pm2zT+2z^2\).
For \(\beta^\ell=\alpha\) in \(K(\alpha)\) with prime \(\ell\mid g\), the primitive height bound and \([K(\alpha):\mathbb Q]\ll_{K,F}N_*\) give \([\mathbb Q(\beta):\mathbb Q]h(\beta)\ll_{K,F}1/\ell\).
The nontorsion lower bounds used in (3.1), including bounded degrees, force \(\ell\ll_{K,F}(\log N_*)^3\), within the tested range eventually.
At the rank-one call on p. 43 the primitive size is comparable to the covolume \(M\), independently of the multiplier.
At the replacement line on pp. 43–44, (7.2)–(7.4) and the displayed bounds \(M^{\tau-o(1)}\le N_*'\le M^{O(1)}\) give the required relation growth and small \(V\).
Compatibility comes from containment of the original multiple in the first case and the stated congruence test in the second.
Neither call requires arithmetic constants uniform in the varying restriction \(G\).

### Evidence limits

U002 accurately separates the fixed-field argument from the varying critical fields and identifies both independent ways to justify (3.11).
I checked the substitution of Theorem 2.1 and compared its field dependence with ND26 U001, including the recorded scope of the two-step Witt input.
That evidence uses a transcription and reported external verification.
I did not reprove §2, inspect formal code or repeat kernel checks.
I checked the local comparison (4.4) and the hypotheses and uses of the remaining auxiliary statements, leaving the proofs of Theorems 4.1 and 6.1, the torsion estimates and the rest of the descent outside this finding.
U005 supplies a comparison of these interfaces conditional on its cited inputs.
For the Stacks Project I read the local copy of Tag 09E8 and checked the needed lifting and base change directly above.
The other online tags, the specific attributions to the appendix of Sch00, Serre III Proposition 13 and Lang VI Theorem 9.1, and any separate errata remain unverified here.
The identified alternate passages and calculations suffice for the mathematical uses examined.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [ND26 U002](../literature/ND26/Yin_U002.md#nd26-u002) | I compared the inspected revision, scope, source limits and stated conclusions for §3 and its §7 use. |
| [Finding](#finding) | [U002 Statement](../literature/ND26/Yin_U002.md#nd26-u002-statement) | Theorem 3.1, the height convention and the excess with prime first powers removed. |
| [Finding](#finding) | [U002 Orbit](../literature/ND26/Yin_U002.md#nd26-u002-simple) | The fixed systems, the block estimate, (3.1) and the finite set of rational row spaces. |
| [Finding](#finding) | [U002 Curves](../literature/ND26/Yin_U002.md#nd26-u002-curves) | The lattice bases in (3.2), the critical graph and the order of its derivative. |
| [Finding](#finding) | [U002 Heights](../literature/ND26/Yin_U002.md#nd26-u002-heights) | The projection multiplicities, residue basis and discriminant estimates in (3.3)–(3.4). |
| [Finding](#finding) | [U002 Excess](../literature/ND26/Yin_U002.md#nd26-u002-excess) | The uniform use of (2.1) for the actual point fields in (3.5). |
| [Finding](#finding) | [U002 Coefficients](../literature/ND26/Yin_U002.md#nd26-u002-local) | The local sums and the two interpolation arguments in (3.6)–(3.9). |
| [Finding](#finding) | [U002 Finite discs](../literature/ND26/Yin_U002.md#nd26-u002-finite) | The transverse derivative, the hypotheses of (3.11) and the assignment through (3.12). |
| [Finding](#finding) | [U002 Contacts](../literature/ND26/Yin_U002.md#nd26-u002-tame) | The good primes, tame contribution, central roots and remaining grouped costs in (3.10). |
| [Finding](#finding) | [U002 Complex inequality](../literature/ND26/Yin_U002.md#nd26-u002-infinity) | The contraction, coefficient lower bound and zero counts in (3.14)–(3.15). |
| [Finding](#finding) | [U002 Complex sums](../literature/ND26/Yin_U002.md#nd26-u002-discs) | The two radii, (3.16), (3.13) and the product formula for one orbit. |
| [Finding](#finding) | [U002 Field change](../literature/ND26/Yin_U002.md#nd26-u002-scaling) | The rational polynomial, relative discriminant, degree and logarithmic scales in (7.1). |
| [Finding](#finding) | [U002 Lemma 7.4](../literature/ND26/Yin_U002.md#nd26-u002-use) | The plane, content, cover range, degree comparison and simultaneous divisors of the gcd. |
| [Finding](#finding) | [U002 References](../literature/ND26/Yin_U002.md#nd26-u002-inputs) | The cited inputs and limits of the source inspection. |
| [Finding](#finding) | [U002 Fixed systems](../literature/ND26/Yin_U002.md#nd26-u002-common-zeros) | The reduction to AAS25 over number fields. |
| [Finding](#finding) | [U002 Supplement](../literature/ND26/Yin_U002.md#nd26-u002-local-sources) | The scope of the supplementary support for the local estimates. |
| [Finding](#finding) | [U002 Degree](../literature/ND26/Yin_U002.md#nd26-u002-degree) | The logarithmic conversion of Dob79 in both applications. |
| [Finding](#finding) | [U002 Reduction and analysis](../literature/ND26/Yin_U002.md#nd26-u002-reduction) | The LLL inequalities and the objections to Che09b. |
| [Finding](#finding) | [U002 Preparation](../literature/ND26/Yin_U002.md#nd26-u002-preparation) | The first maximizing index and the enlargement of the open disc. |
| [Finding](#finding) | [U002 Different](../literature/ND26/Yin_U002.md#nd26-u002-different) | The trace test, its normalization and both uses at individual primes. |
| [Finding](#finding) | [U002 Base change](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | The hypotheses of monic lifting, the unramified compositum and the local degree. |
| [Finding](#finding) | [U002 Other inputs](../literature/ND26/Yin_U002.md#nd26-u002-interfaces) | The §7 interfaces and alternative evidence for the binomial criterion. |
| [Finding](#finding) | [ND26 edition](../literature/ND26/readme.md#edition) | The local Hexagon v1 identifier and pagination. |
| [Finding](#finding) | [ND26 Identification](../../literature/pdf/ND26--hexagon-v1.pdf#page=1) | Title and authorship on p. 1 and matrix, torsion and relation conventions on p. 2. |
| [Finding](#finding) | [ND26 Absolute heights](../../literature/pdf/ND26--hexagon-v1.pdf#page=5) | Definitions on p. 5, (2.1) on p. 6 and the exponent chosen in the proof on p. 10. |
| [Finding](#finding) | [ND26 Theorem 3.1](../../literature/pdf/ND26--hexagon-v1.pdf#page=11) | Statement, example, simplicity and degree on pp. 11–12. |
| [Finding](#finding) | [ND26 Critical loci](../../literature/pdf/ND26--hexagon-v1.pdf#page=12) | Sections 3.2–3.3 on pp. 12–15 through (3.5), including the residue-field estimate. |
| [Finding](#finding) | [ND26 Local bounds](../../literature/pdf/ND26--hexagon-v1.pdf#page=15) | Section 3.4 and the finite implicit equation through (3.11) on pp. 15–16. |
| [Finding](#finding) | [ND26 Local ramification](../../literature/pdf/ND26--hexagon-v1.pdf#page=17) | The assignment across pp. 16–17 and (3.12), simple and remaining contacts on pp. 17–18. |
| [Finding](#finding) | [ND26 Complex places](../../literature/pdf/ND26--hexagon-v1.pdf#page=18) | Section 3.6 and the conclusion on pp. 18–20 through the end of Theorem 3.1. |
| [Finding](#finding) | [ND26 Discriminant comparison](../../literature/pdf/ND26--hexagon-v1.pdf#page=21) | Definitions and (4.1)–(4.3) at statement depth on p. 21 and the truncation argument for (4.4) on p. 22. |
| [Finding](#finding) | [ND26 Theorem 6.1](../../literature/pdf/ND26--hexagon-v1.pdf#page=37) | Hypotheses, parameters and simultaneous conclusions (6.1)–(6.2) only. |
| [Finding](#finding) | [ND26 Section 7.1](../../literature/pdf/ND26--hexagon-v1.pdf#page=38) | The fixed-field setup, the rational orbit and (7.1) on p. 38. |
| [Finding](#finding) | [ND26 Lemma 7.2](../../literature/pdf/ND26--hexagon-v1.pdf#page=40) | Full rank and width after torsion removal as used in Lemma 7.4. |
| [Finding](#finding) | [ND26 Section 7.4](../../literature/pdf/ND26--hexagon-v1.pdf#page=41) | Both parts of Lemma 7.4 on pp. 41–42. |
| [Finding](#finding) | [ND26 Calls to Lemma 7.4](../../literature/pdf/ND26--hexagon-v1.pdf#page=43) | The sizes, relation lengths and lattice hypotheses at the two calls on pp. 43–44 only. |
| [Finding](#finding) | [ND26 Source numbers](../../literature/pdf/ND26--hexagon-v1.pdf#page=45) | Entries 2, 13, 16, 31, 33, 48 and 52 on pp. 45–47. |
| [Finding](#finding) | [C940 statement](../../claims/Yin_C_G0940_v1.md#statement) | The closed-disc formula and the hypotheses of (2)–(3). |
| [Finding](#finding) | [C940 gauss](../../claims/Yin_C_G0940_v1.md#gauss) | Scaling, completeness, orders under translation and a last maximizing index of zero. |
| [Finding](#finding) | [C940 division](../../claims/Yin_C_G0940_v1.md#division) | Division with both operators bounded on the completed algebra. |
| [Finding](#finding) | [C940 contraction](../../claims/Yin_C_G0940_v1.md#contraction) | The fixed point, invertibility and identity (4). |
| [Finding](#finding) | [C940 roots](../../claims/Yin_C_G0940_v1.md#roots) | Splitting by approximation, multiplicities and the constant term. |
| [Finding](#finding) | [C940 application](../../claims/Yin_C_G0940_v1.md#application) | The limit in (5), the constants in (3) and zero local error. |
| [Finding](#finding) | [R2336](Yin_R_G2336_v1.md#finding) | I compared the candidate digest, mathematical checks, source objections and bindings for the closed-disc step only. |
| [Finding](#finding) | [ND26 U001](../literature/ND26/Yin_U001.md#nd26-u001) | Normalization and uniform statement of Theorem 2.1. |
| [Finding](#finding) | [Witt input](../literature/ND26/Yin_U001.md#witt) | The recorded two-step hypothesis used for Lemma 2.3. |
| [Finding](#finding) | [Range](../literature/ND26/Yin_U001.md#conclusion) | The stated parameter dependence and proof limits for (2.1). |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#chain) | The order of choosing the Witt point, valuation sets and subsequent tests. |
| [Finding](#finding) | [Verification limits](../literature/Ser26/Yin_U001.md#verification) | Reported export and kernel evidence and the limits of the transcription only. |
| [Finding](#finding) | [ND26 U005 arithmetic](../literature/ND26/Yin_U005.md#nd26-u005-arithmetic) | Fixed-field reduction, explicit conjugate equations and both discriminant towers. |
| [Finding](#finding) | [ND26 U005 torsion](../literature/ND26/Yin_U005.md#nd26-u005-torsion) | The rank and width conclusions of Lemma 7.2 only. |
| [Finding](#finding) | [ND26 U005 covers](../literature/ND26/Yin_U005.md#nd26-u005-covers) | The application hypotheses and simultaneous output of Theorem 6.1. |
| [Finding](#finding) | [ND26 U005 plane](../literature/ND26/Yin_U005.md#nd26-u005-plane) | The content, cover irreducibility over the Laurent ring and scale in (4.3). |
| [Finding](#finding) | [ND26 U005 powers](../literature/ND26/Yin_U005.md#nd26-u005-powers) | Uniformity over divisors and the composition equivalence. |
| [Finding](#finding) | [ND26 U005 capelli](../literature/ND26/Yin_U005.md#nd26-u005-capelli) | The characteristic-zero induction and its application to arbitrary common divisors. |
| [Finding](#finding) | [ND26 U005 dependencies](../literature/ND26/Yin_U005.md#nd26-u005-dependencies) | The conditional status of (4.4) and Theorems 4.1 and 6.1 in the §7 check. |
| [Finding](#finding) | [AAS25 U001](../literature/AAS25/Yin_U001.md#aas25-u001) | The fixed-system reading of Théorème 1.2. |
| [Finding](#finding) | [AAS25 descent](../literature/AAS25/Yin_U001.md#number-field) | Geometric coprimality and descent to integral equations. |
| [Finding](#finding) | [LLL82 U001](../literature/LLL82/Yin_U001.md#reduction) | Reduction hypotheses and the diagonal cases of (1.7). |
| [Finding](#finding) | [LLL82 basis](../literature/LLL82/Yin_U001.md#complexity) | The existence of a reduced basis of the same lattice in its span. |
| [Finding](#finding) | [Che09b U001](../literature/Che09b/Yin_U001.md#che09b-u001) | The extremal indices and disc formulas. |
| [Finding](#finding) | [Che09b increment](../literature/Che09b/Yin_U001.md#increment) | The endpoint and the earlier zeros on pp. 26–27. |
| [Finding](#finding) | [Che09b isolation](../literature/Che09b/Yin_U001.md#isolation) | The intermediate radius and finite tail argument for p. 17. |
| [Finding](#finding) | [Che09b alternatives](../literature/Che09b/Yin_U001.md#replacement) | The stated scope of division and preparation. |
| [Finding](#finding) | [Con26g U001](../literature/Con26g/Yin_U001.md#con26g-u001) | The absolute norm of the different and the individual prime exponents. |
| [Finding](#finding) | [JP18 U001](../literature/JP18/Yin_U001.md#jp18-u001) | The two criteria over number fields and the extent of the quoted statements. |
| [Finding](#finding) | [AAS25 v2](../../literature/pdf/AAS25--arxiv-v2.pdf#page=2) | Théorème 1.2 and (1.1) for fixed systems on p. 2. |
| [Finding](#finding) | [Dob79](../../literature/pdf/Dob79--published.pdf#page=1) | The measure and Theorem 1 on p. 391 and the following remark on p. 392, PDF pp. 1–2. |
| [Finding](#finding) | [LLL82](../../literature/pdf/LLL82.pdf#page=2) | Conditions (1.4)–(1.5) and Proposition (1.6), especially (1.8), PDF pp. 2–3. |
| [Finding](#finding) | [Che09b indices](../../literature/pdf/Che09b.pdf#page=17) | Extremal indices and the step in Proposition 2.3.1 on p. 17. |
| [Finding](#finding) | [Che09b disc formulas](../../literature/pdf/Che09b.pdf#page=25) | Theorems 2.4.4 and 2.5.1 and the disputed induction on pp. 25–27. |
| [Finding](#finding) | [Ber21b](../../literature/pdf/Ber21b.pdf#page=3) | The definition on p. 156 and Corollary 1.2 on p. 157, PDF pp. 2–3. |
| [Finding](#finding) | [Con26g dual](../../literature/pdf/Con26g--author.pdf#page=4) | Definitions 3.2 and 4.1 and Theorem 3.10 on pp. 4, 8 and 9. |
| [Finding](#finding) | [Con26g different](../../literature/pdf/Con26g--author.pdf#page=11) | Theorem 4.8, Lemma 4.12, Theorem 4.13 and (4.8)–(4.9) on pp. 11–14, with (4.12) on p. 18. |
| [Finding](#finding) | [Cap01](../../literature/pdf/Cap01.pdf#page=2) | Criteria I and II on pp. 602–603, PDF pp. 2–3. |
| [Finding](#finding) | [JP18](../../literature/pdf/JP18--published.pdf#page=2) | The first equivalence of Theorem 2.1, Theorem 2.2 and Remark 2.3 on p. 48, PDF p. 2. |
| [Finding](#finding) | [The26b Tag 09E8](../../literature/pdf/The26b/09E8-20261023.html#09E8) | The degree formula for a finite separable extension over a complete discrete valuation ring. |
