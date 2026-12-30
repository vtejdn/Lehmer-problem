---
author: Yin
---

# Independent review of the two frequencies in C1002 v2

## Finding

At 2026-12-30T13:23 UTC I found **no mathematical gap** in the [statement](../../claims/Yin_C_G1002_v2.md#statement) or the complete argument of C1002 v2 at the input scopes below.
I reviewed the working file with SHA-256 `3735D15DFB6147B96678D27E274412B1A12D061C6CB8407CC72D0C3108402755`, including (1)–(16) and the limitations on strict records.
The two exceptional positive frequencies for $V_n$ are exactly $k$ and $k^2$ in the sense of the uniform estimate and the two zero-cost constructions.
For a general fixed $T$ the finite list is only a necessary condition for exceptions.

Sheng Yin is the human author of this review.
I was a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, questions for scrutiny, Task context and startup facts.
I formed my first findings from the candidate and the cited mathematical passages with assessment histories and prior review findings withheld.
I then checked the relevant fixed decisions, earlier findings and local source evidence.
I used no development dialogue or author defenses.
This intermediate review makes no Claim decision or Task judgment.

### The family and the costs

I used $n=k$ in C1002 v1 (8), keeping the new frequency $n$ in C1002 v2 independent of that substitution.
The three positive-sign monomials of the Motzkin form have geometric mean $x^2y^2z^2$, and the correction is at least $(3/2)x^8$.
At $x=0$ we have $t=1$ and $k^2\equiv4\bmod 6$, giving $z=-1$.
This proves positivity on the real trace line.
The unique highest term $z^8$ gives trace degree $g$ and both endpoint coefficients of $P_k$ equal to one.
Doubling the trace index modulo two gives $P_k\equiv(X+1)^d\bmod 2$, and at $X=1$ the value is $256+2\cdot36+6=334$.
The monic translate is Eisenstein at two.
Since $Xx=X^2-X+1$ has log measure zero, integration gives $m(P_k)\ge\log(3/2)$.
The bounds $3,2,2$ for the three coordinates give absolute bounds for the circle mean of $\theta_k$ and for its logarithmic measure.

For the power assertion I checked the valuation with $v(2)=1$.
For each root the translated equation gives $v(\alpha-1)=1/d$ and $(\alpha-1)^d/2$ reduces to $-167$.
The ratio of two shifts therefore reduces to one in characteristic two, so $v(\beta-\alpha)>1/d$ for distinct roots.
A torsion ratio of the roots has no odd part by reduction of the odd geometric sum.
For order $2^a$ the odd powers have equal distance from one, so evaluating $Z^{2^{a-1}}+1$ at one gives $v(\beta-\alpha)=2^{1-a}\ge2/d$.
Then $v(\alpha^2-1)=2/d$ and $v(\alpha\beta-1)\ge2/d$, so distinct traces would differ at order at least $4/d$.
For the trace polynomial $B=t^g+2G$ I obtain $B'(0)=2(48-9)=78$.
At a trace root $T'$ the derivative has order one because $G'(0)$ is odd and $T'$ reduces to zero.
After dividing $B(T'+u)$ by $u$, the intermediate terms at a distinct trace difference $u$ have order greater than one by evenness of the intermediate binomial coefficients.
This forces $v(u)=1/(g-1)<4/d$.
Equal traces of distinct roots give an inverse pair whose torsion ratio would force a circle root.
Hence every positive power still has $d$ distinct conjugates.

At every real embedding the star gives conjugation on the circle, and the positivity of $\sigma q$ and $\theta$ gives $U^\sigma\ge0$ there.
A nonzero Laurent polynomial stays nonzero under each embedding.
Removing its lowest monomial gives a polynomial nonzero at the center, so the centered Jensen formula applies even at boundary zeros.
In (7) the two summands of $W(X,X^n)$ are the squared moduli of $1-X$ and $1-X^n$.
Their sum has mean four for every $n\ge1$, including $n=1$, and the removed factor has logarithmic mean zero.
Since $U_n\ge1$, concavity gives the asserted $\log4$ bound.
At a possible zero of the first square of $V_n$, the second trace is $2\cos(n\pi/3)\ne0$, and $9+4=13$ bounds the sum.
For general $T$ each embedding restricts to an embedding of $F$, and collecting equal exponents can only decrease the coefficient length.
This gives $\Gamma(U)\le\log B_T$ uniformly.

For each nonzero coefficient $v$ the finite logarithms of $v^2/q$ sum to at most $DE$ since $\|A\|_{\mathfrak p}$ dominates $|v|_{\mathfrak p}$.
The product formula gives a lower bound of $-E$ for the mean archimedean logarithm.
Thus the arithmetic mean of $|\sigma v|^2/\sigma q$ over all $D$ embeddings is at least $e^{-E}$.
The constant coefficient after division by $\sigma q$ sums those ratios separately in each row.
Consequently $L\le C B_T e^E$ with absolute $C$, independently of the field degree, number of rows and spans.
At each finite prime, scaling both factors to maximum one gives nonzero reductions with nonzero product over the residue field.
This proves multiplicativity of the Laurent coefficient maximum, so multiplying all rows by $1-X$ preserves $E$.
The count for $W$ applies to the resulting rows.

### The rational lift and the singularities

In an exponent comparison the absolute row sum on the unknowns is at most $2R$, $R+2$ or $4$ according to the sides compared.
The known coordinates differ by at most $20+2R$.
Even the sum of these bounds for an augmented row is at most $C_R$, including $R\le2$ with $C_R=32$.
For rank $s$ the coefficients of each vanishing augmented minor are signed integers of modulus at most $C_R^{s+1}<k$ under (9).
Successive reduction and division by $k$ give three zeros, forcing each column of $D_1$ into the rational column space of $D_0$.
This works for rank zero and the inclusion is automatic for full row rank.
If (9) fails, $\log k\le3L\log C_R$ together with (8) and $d=16k^2$ gives (11).

Solving $D_0J=D_1$ over the rationals leaves $v=w-J\mathbf b$ in the kernel of $D_0$.
At $(u,\psi)=(\mathbf b t_0,t_0)$ the full lift $Ju+v\psi=w t_0$ recovers the original phases, including every distinct term within a row.
There is no integrality requirement on the lifted linear forms, which are evaluated on real parameter space.
Each class of equal original exponents has signed coefficient sum zero before collection, including classes cancelled wholly on one side.
The phases within each class agree for every parameter, and merging classes keeps the sum zero.
The coefficients cancel in $K$, so (10) holds under every embedding with the same lift.
No size or independence assumption on $n$ enters here.

For fixed $\psi$ the signed trace derivatives give the invertible diagonal change with entries $-\epsilon_1\sqrt3,-2\epsilon_2,-2\epsilon_3$.
The degree-six term is $2M$ in those coordinates.
A nonzero multiplier value would be positive by continuity along directions with $M>0$.
Taking the lowest terms of the real and imaginary parts would then express $M$ as a sum of cubic squares.
On $y=0$ the sum would equal $z^6$, forcing every restricted cubic to be independent of $x$ by boundedness at $z=1$ and homogeneity.
The same reasoning on $x=0$ leaves only $x^2y,xy^2,xyz,z^3$.
Only the square of $xyz$ can contribute to the coefficient $-3$ of $x^2y^2z^2$.
This contradiction proves (12) for all signs, embeddings and real $\psi$, also at all integral $2\pi$ translates since the trace derivatives repeat.
For $W$ the value is at least one, proving (4).
Strict positivity on the specified fibre likewise excludes (9) for a fixed $T$.

### Why exactly two frequencies occur for the two squares

In (12) the cosine of the lifted angle for $V$ vanishes for all $\psi$, so $\delta=0$.
Flipping the second or third sign changes this angle by $\pm b\pi$ or $\pm c\pi$, forcing $b,c\in\mathbb Z$.
The derivative of the second trace is $-2\sin\ell$ times the angle increment, and $\sin^2\ell=1$.
After the signed coordinate change the all-positive choice gives (13) with $h=2a/\sqrt3$.
The nonzero $x^2$ term ensures order eight even if the second linear form vanishes.

On $y=0$ the product in (13) is $z^6(x^2+(hx+cz)^2)$.
Setting $z=1$ shows each restricted quartic has degree at most one in $x$, since the leading real squares cannot cancel.
The restriction to $x=0$ gives the same degree bound in $y$.
This removes the six monomials excluded before (14).
Vanishing at every sign vector forces the coefficient sum in each parity class to vanish by orthogonality of sign characters.
The nine remaining monomials split into classes of sizes $3,2,2,2$, giving exactly the five displayed differences.

I checked all twelve rows of (14) by comparing the monomials of $f_i f_j$ and $MQ$ and repeated the comparison with exact integer coefficient arithmetic.
The first five entries give the squared lengths $1+h^2,b^2,c^2,b^2,1+h^2$.
The term $x^4y^4$ gives $2g_{12}+g_{33}=1+h^2+b^2$.
The terms $x^3y^5,x^5y^2z,yz^7,x^2y^5z$ give $g_{23}=hb$, $g_{14}=hc$, $g_{34}=bc$ and $g_{25}=bc$.
Only the products $(xy^3)(-yz^3)$ and $(x^3y)(-xz^3)$ contribute respectively to $xy^4z^3$ and $x^4yz^3$, giving $g_{24}=g_{15}=0$.
For $b\ne0$, the squared norm of $v_3-(c/b)v_4$ is $c^2-2c^2+c^2=0$, so $hb=(c/b)g_{24}=0$.
For $b=0$, $v_2=v_4=0$ gives $hc=0$ and $c^2=1+h^2>0$.
Both branches force $a=h=0$.
Now $v_1,v_5$ are orthonormal, and the squared projection of $v_2$ minus its squared length is
\[
 g_{12}^2+g_{25}^2-b^2
 =\tfrac14(1+b^2-c^2)^2+b^2c^2-b^2
 =\tfrac14(1-b^2-c^2)^2\le0.
\]
Thus $(b,c)$ is a signed coordinate vector and $n=bk+ck^2>0$ leaves exactly $k,k^2$ under (9).

Expanding the squares in (15) gives zero residual for each of $(x^2+y^2)M$ and $(x^2+z^2)M$.
In the first expansion the $z^4$ terms cancel, and in the second the $x^4y^2z^2$ and $x^2y^2z^4$ coefficients are $-2$ and $-3$.
Taking two copies of each row supplies $2V_nM$, and $(x+1)^2+x^2+1=2(x^2+x+1)$ supplies the correction after multiplication by $x^8 V_n$.
The two remaining squares from $z^4$ supply $V_n z^8$.
The trace recurrence gives integral star-fixed rows with $q=1$ and zero finite cost.
The nonzero row $xz^4$ and the multiplier have trace degrees at most $1+4k^2$ and $2k^2$ respectively.
Each shifted degree is at most twice its trace degree and hence less than $d$.
Rational irreducibility excludes a common root with $P_k$ over any extension.

### Removing a fibre and proving finiteness

For $T(\omega,Y)=0$ identically, division after a monomial shift by the monic $\Phi$ stays integral over $\mathcal O_F[Y^{\pm1}]$.
Each coefficient in $Y$ of a linear remainder vanishing at the nonreal $\omega$ must vanish because both of its coefficients in $X$ are real.
Choose a circle value of $Y$ with $T_0(\omega,Y)\ne0$ after removing all powers of $\Phi$.
Since $\Phi(e^{is})$ has a simple zero at $\pi/3$, the vanishing order there is precisely the removed exponent.
Nonnegativity forces the exact multiplicity to be even, say $2j$.
The identity $\Phi^*=X^{-2}\Phi$ gives the stated $T_1=X^{2j}T_0$, integral and nonnegative by continuity.

At both roots of $\Phi$ the order on the circle is at least $2j$, and the positive leading squared moduli give twice the least row order.
The circle parameter has nonzero derivative there, so algebraic divisibility by $\Phi^j$ follows for each shifted row over $K$, even with extra zeros of the specialization.
Each shift cancels against its star and $\|\Phi^j\|_{\mathfrak p}=1$ at every finite place.
Division therefore keeps $E$ and the identity holds in all embeddings.
The nonzero specialization permits a new count and lift for the quotient, with constants controlled by $T,F$ even if support sizes change.

Under (9) the finite nonempty zero set $Z$ forces $\delta=0$ by variation of $\psi$.
For each coordinate the translates in (12) give an orbit of size exactly the reduced denominator of $p_i$, bounded by $\#Z$.
This uses the lifted identity at all real arguments, without assuming periodicity of the lift itself.
For an unbounded sequence take a fixed $Y_0$ in the finite set and a limiting unit direction $p_0$.
The first nonzero homogeneous Taylor term $B$ exists by the nonzero fibre and is nonnegative by scaling.
Its degree is even, and its highest power of the second variable has even exponent $j_1$ and positive coefficient at first coordinate one.
Dividing by $\|p\|_2^{j_1}$ leaves precisely the limit (16), a nonzero positive multiple of a square even for $j_1=0$ or proportional linear forms.
Thus eventually the substituted leading polynomial is nonzero and higher Taylor degrees cannot alter it.

The rescaled products with $M_+$ are sums of squares in a single fixed degree, regardless of the number of rows or the field.
Evaluation vectors span the monomial space because a polynomial zero on all real points is zero.
For an invertible evaluation matrix $A$ the diagonal of $A G_p A^{\mathsf T}$ stays bounded by coefficient convergence.
Positivity of this matrix bounds each off-diagonal entry in modulus by the geometric mean of the corresponding diagonal entries.
Applying $A^{-1}$ and its transpose and passing to a subsequence gives a positive semidefinite Gram matrix for the limit.
On a real hyperplane of any linear factor all the squared forms vanish separately and hence are divisible by that factor.
Cancelling its square and iterating, including repeated factors, would give cubic squares for $M$ after undoing the trace change.
This contradiction bounds $p$, and the denominator bound gives a finite list depending only on the fixed multiplier.
The argument establishes existence of the list without an effective size bound.

### What follows on shrinking strict records

I used the monic strict records of C933 v35 (9), with the minimum taken over all integer competitors through degree $d$.
The coefficient bound $2\binom ji$ at measure at most $\log 2$ ensures finiteness in bounded degree, so $d$ tends to infinity.
Strict decrease excludes removable zero roots, and any proper factorization over the integers into positive degrees would give a lower-degree factor of positive measure at most $\mu$ by additivity.
Below $\log 2$ the endpoint coefficients have modulus one, and Smyth's strict threshold gives reciprocity on the tail.
Positive measure and irreducibility exclude torsion, so the roots occur in distinct inverse pairs and the constant coefficient is one.
If $L=\mathbb Q(\alpha^n)$ were proper in $\mathbb Q(\alpha)$, the extensions of any embedding of $L$ would give equal moduli on $\alpha$.
The relative norm $\gamma$ would therefore have total measure $\mu/[L:\mathbb Q(\gamma)]>0$ in smaller degree, contradicting strict decrease even at equality.

Write $f=[F:\mathbb Q]$.
The product of the $f$ conjugate multipliers has algebraic integer coefficients fixed by the Galois group, hence integer coefficients.
Specialization commutes with the embeddings, so a nonzero specialization gives a nonzero integer Laurent polynomial after taking the product.
The length is at most $B_T^f$ by convolution even when exponents collide.
In C944 v28 (2) take two generators $(1,n)$, translation zero, radius $Rf$ and logarithmic length bound $f\log B_T$.
Any zero of any conjugate at any record root would give a positive lower bound for the measure of its primitive minimal polynomial $P$ depending only on $T,F$.
Every embedding of $K$ restricts to one of the embeddings used in the product, so the exclusion holds simultaneously for all extensions and positive frequencies on the tail.
The substitution of $W$ covers $U_n$ by (7), with absolute constants.
This argument includes records with circle roots.

When there are no circle roots, pairing the opposite exponents gives a monic trace polynomial without zeros on $[-2,2]$ and one sign gives $\theta>0$.
Jensen applied to each shifted row and the product formula for its lowest coefficient bound the embedding average of the mean log of $|A_j^\sigma|^2/\sigma q$ below by $-E$.
The arithmetic and geometric mean inequality across rows and integration give $\log r\le H$.
For $(A_j^2/q,\theta)$ the circle maximum is at most $\theta\max(1,|U^\sigma|)$ and the primitive denominator has finite norm one.
Thus the joint height of the given pair is at most $H$ even before common division.

At each inverse pair, common vanishing of every row at both ends would force order at least two in every product at a simple zero of $qU\theta$.
Counting the $d/2$ inverse pairs across $r$ rows gives a row nonzero at some endpoint of each of at least $d/(2r)$ distinct pairs.
Each such value leaves an actual pole of its squared numerator against $\theta$.
All conjugate denominators have only the orbit of $P$ away from zero and infinity.
For C1002 v1 (7) the proportion in C904 v311 can thus be taken as $\rho=1/(2r)$, with $\log(1/\rho)\le H+\log 2\le e^{4H}$.
Consequently $e^{12H}\le Y\le2e^{12H}$ there, giving $\mu\gg(1+H)^3 e^{-36H}$ and the stated logarithmic inequality.

Under the additional earlier-degree condition of C904 v310 (1), $H\ge(\log d)/2$ already gives $\log d\ll e^{12H}$.
Otherwise $r<\sqrt d$ and the actual pole pair count exceeds $\sqrt d/2$.
The first alternative of C904 v310 (2) then gives $\log d\ll e^{8H}$ and the second gives $\log d\ll e^{12H}$.
Taking logarithms and subtracting the bounded $\mu+\Gamma(U)$ from $H$ gives (6) with coefficient $1/12$.
A simple circle root forces a sign change of the real trace expression, so these height conclusions require the stated exclusion.
The examples in (1) stay above a fixed positive measure and supply no identity of small simultaneous cost on shrinking records.

### Source evidence and limits

I found the source support adequate for the stated uses.
The mathematical texts through the final prose newline of C1002 v1, C962 v1, C933 v35, C944 v28 and C904 v310 and v311 match the respective hashes in R2884, R2491, R1890, R2532, R2866 and R2869.
I used the selected results at these fixed versions and checked their interfaces here.
I relied on the earlier reviewed proofs of the relation and pole estimates without repeating their full upstream arguments.

Den09 supplies the total logarithmic convention and BGH21 the integer ideal orders and absolute norms.
I used Hay59's centered corollary (1.2) with the boundary argument recorded in U001 in view of the display issue there.
AP09 Example 2.1 gives secondary attribution for the form and an earlier multiplier.
The coefficient obstruction and both identities used here were checked locally.

For C944 v28 I retain R2532's evidence limits for Nguyen-Dang, Hexagon 2612.05226v1, Theorem 2.1 and Lemma 5.2 with the dimension dependence of Theorem 5.1.
The two Witt steps rely on the recorded transcription, reported external build and kernel checks and the correspondence of the exported declarations to the pinned source.
The geometric inputs retain the inspection depth of ND26 U004.
I checked the cited local source records without a fresh review of the original works, a formal build or an independent verification of that correspondence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1002_v2.md#origin) | I checked the multiplier question and the distinction between provenance and proof inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1002_v2.md#statement) | I checked (1)–(6), the unrestricted frequencies and fields, the two constructions and the record hypotheses. |
| [Finding](#finding) | [Costs](../../claims/Yin_C_G1002_v2.md#cost) | I checked (7)–(8), boundary zeros, the finite norms and the count over all embeddings. |
| [Finding](#finding) | [Lift](../../claims/Yin_C_G1002_v2.md#lift) | I checked the comparisons, minor bounds, kernel term, recovery and both cases of (9)–(11). |
| [Finding](#finding) | [Signed zeros](../../claims/Yin_C_G1002_v2.md#zeros) | I checked (12) for every sign, translate, embedding and free parameter. |
| [Finding](#finding) | [Quartic squares](../../claims/Yin_C_G1002_v2.md#quartics) | I checked the leading form, parity classes, all entries of (14), degenerate cases and the projection argument. |
| [Finding](#finding) | [Integral rows](../../claims/Yin_C_G1002_v2.md#rows) | I checked both expansions in (15), the additional rows, integrality, cost and coprimality. |
| [Finding](#finding) | [Finite list](../../claims/Yin_C_G1002_v2.md#list) | I checked monic division, multiplicities, denominators, (16), Gram compactness and repeated cancellation. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G1002_v2.md#records) | I checked uniform nonvanishing, the height, the actual pole pairs and both record estimates. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1002_v2.md#limits) | I checked the measure floor, the earlier-degree restriction and the circle-root exclusion. |
| [Finding](#finding) | [C1002 v1](../../claims/Yin_C_G1002_v1.md#statement) | I matched (1), (5)–(8) and the scope of the scalar comparison to the present notation. |
| [Finding](#finding) | [Product formula](../../claims/Yin_C_G1002_v1.md#places) | I checked the sign and normalization in (10) for a squared coefficient divided by the scalar. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G1002_v1.md#family) | I checked the trace recurrence, positivity, monic translation and measure bounds with index k. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G1002_v1.md#powers) | I checked the dyadic separation of traces and exclusion of torsion ratios. |
| [Finding](#finding) | [Cyclotomic division](../../claims/Yin_C_G1002_v1.md#multipliers) | I checked the order and finite norm arguments allowing extra vanishing of the quotient. |
| [Finding](#finding) | [Row estimate](../../claims/Yin_C_G1002_v1.md#rows) | I checked Jensen, the row count, survival and the pole proportion used in (7). |
| [Finding](#finding) | [C962 v1 lift](../../claims/Yin_C_G0962_v1.md#lifting) | I checked the comparison method with the new unknown frequency and the free kernel term. |
| [Finding](#finding) | [Cubic obstruction](../../claims/Yin_C_G0962_v1.md#singularity) | I checked the minimal Taylor order and the negative mixed coefficient of the same sextic. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all integer competitors, reciprocity and the degree of every power. |
| [Finding](#finding) | [C944 v28](../../claims/Yin_C_G0944_v28.md#statement) | I applied (2) to a nonzero norm relation with two generators and fixed radius and length bounds. |
| [Finding](#finding) | [Length condition](../../claims/Yin_C_G0944_v28.md#conclusion) | I checked that the length bound concerns the given integer relation with no restriction on the other factors. |
| [Finding](#finding) | [C904 v310](../../claims/Yin_C_G0904_v310.md#statement) | I checked the joint height, exact selection (1), actual pole pairs and both alternatives of (2). |
| [Finding](#finding) | [Earlier degrees](../../claims/Yin_C_G0904_v310.md#conclusion) | I checked where the strict earlier-degree comparison enters the pole estimate. |
| [Finding](#finding) | [C904 v311](../../claims/Yin_C_G0904_v311.md#statement) | I checked the use of (1)–(2) through C1002 v1 for the sole nontorsion orbit. |
| [Finding](#finding) | [AP09](../literature/AP09/readme.md#edition) | I checked the scope of Example 2.1 on pages 3–4 as secondary attribution. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability arclength, natural logarithms, leading coefficient and multiplicities. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer order and absolute residue field norm used in (3). |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula and boundary integrability for shifted Laurent polynomials. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked the monic scope of Theorem 4.1 for the translate in C1002 v1. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold in the reciprocity step of C933 v35. |
| [Finding](#finding) | [ND26 arithmetic](../literature/ND26/Yin_U001.md#nd26-u001) | I identified the asymmetric estimate underlying the accepted relation bound. |
| [Finding](#finding) | [Arithmetic evidence](../literature/ND26/Yin_U001.md#conclusion) | I checked the recorded acceptance scope of Theorem 2.1. |
| [Finding](#finding) | [Witt evidence](../literature/Ser26/Yin_U001.md#verification) | I checked which reported external checks and correspondence assumptions support the Witt input. |
| [Finding](#finding) | [ND26 dimension dependence](../literature/ND26/Yin_U004.md#nd26-u004-bertini) | I identified the exponent in Theorem 5.1 used through C944 v28. |
| [Finding](#finding) | [ND26 descent](../literature/ND26/Yin_U004.md#nd26-u004-descent) | I checked the recorded role of Lemma 5.2 in the relation estimate. |
| [Finding](#finding) | [Geometric evidence](../literature/ND26/Yin_U004.md#nd26-u004-evidence) | I checked the scope and limits of the retained geometric inspection. |
| [Finding](#finding) | [R2884](Yin_R_G2884_v1.md#finding) | I checked coverage of the family, powers, normalization, division and Laurent row estimates. |
| [Finding](#finding) | [R2491](Yin_R_G2491_v1.md#finding) | I checked coverage of the earlier lift and cubic obstruction. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked coverage of strict records and the relative norm argument. |
| [Finding](#finding) | [R2532](Yin_R_G2532_v1.md#finding) | I checked the uniform length estimate and the arithmetic and geometric reliance limits. |
| [Finding](#finding) | [R2866](Yin_R_G2866_v1.md#finding) | I checked coverage of the earlier-degree condition and the uniform count of actual pole pairs. |
| [Finding](#finding) | [R2869](Yin_R_G2869_v1.md#finding) | I checked coverage of the proportion bound used through C1002 v1. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the result with the unrestricted domain and total logarithmic normalization. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I verified the cited locator solely as context for the assignment. |
| [Finding](#finding) | [Positive trace question](../../strategies/Yin_S_G0048.md#planes) | I verified the context locator only and made no assessment of the strategy. |
