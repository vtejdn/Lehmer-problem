---
author: Yin
---

# Independent review of rational returns, two rows of powers and the remaining measure

## Finding

I found no mathematical gap in (1), (2) or (3) of [C345 v1012](../../claims/Yin_C_G0345_v1012.md#statement) at the input and source scopes below.
The first two assertions allow degree loss at powers and arbitrary rational coefficients.
The third uses strict records and removes exactly one copy of the selected factor.

I completed this intermediate review for Sheng Yin (Yin) at 2026-12-27T21:31 UTC as a delegated Codex reviewer in a fresh isolated context.
I had no role in proof development or repair.
I checked the entire 8,810-byte working file `mathematics/claims/Yin_C_G0345_v1012.md` at SHA-256 `EBBF13F222B8FF9D6E7FDF1D3C8A3E37E04FDFA5BA55C980283EA81B823E11EE`.
I received the fixed input, original question and requested checks without proposer dialogue or defenses.
I formed my first findings from the candidate and the relevant mathematical bodies with assessment histories and selectors withheld.
I then compared the selected decisions, earlier findings, bindings and local source evidence with the uses below.

### The return and the two changes of degree

The full pullback is nonzero since a nonconstant rational function is transcendental over the constants.
At a pole the surviving term is the leading coefficient of $P_b$ times $U(\alpha^a)^{d_b}$, which is nonzero by coprimality.
Away from poles evaluation tests exactly membership in the conjugate orbit, and removal of positive content preserves this test.
Primitivity of $P_a$ gives integral divisibility by Gauss's lemma.
This argument covers nonmonic minima, including cases outside the eventual unit range.
In general $m(P_i)=d_i i h(\alpha)$, so only the degree of the actual power enters.

Let $N$ bound the degrees on a hypothetical sequence contradicting (1), and write $D$ for the least power degree over the abelian closure $\mathcal A$.
By C944 v6, eventually $D>2N$.
The two extreme coefficients and Smyth's threshold give a reciprocal unit on this tail.
In C345 v1005 the torsion classes have common size $f$ and distinct class products have height $fh(\alpha)$ and degree $d_1/f$, preserving $\mu$.
The alternating action on a block of inverse pairs can move any different label while fixing the label of $\alpha$, since the block size tends to infinity.
The stabilizer acts solvably on the roots over the fixed label by the class swap, cyclotomic action and translations.
Taking derived subgroups of the preimage kills that action while still surjecting onto the chosen perfect alternating group.
Moving the image label would move the image power while fixing $\alpha$, contradicting rationality of the map.

Thus after possibly inverting the map we have $R_1(\alpha^a)=(\sigma\alpha)^b=\zeta\alpha^b$.
Inversion preserves actual conjugacy, so $\xi=\sigma\alpha/\alpha$ is torsion and applying the same $\sigma$ gives
$$
 R_1(\xi^a Z)=(\sigma\xi)^b R_1(Z).
$$
Indeed the cross product has degree at most $2N$ over $\mathcal A$ and vanishes at $\alpha^a$.
A monomial would have rational unit coefficient and force $b$ to be a multiple of $a$.
A nonzero finite zero or pole therefore gives $r=\operatorname{ord}(\xi^a)\le\deg R_1$ by its orbit.
Iteration gives $\zeta^r=1$, and expansion in the residue classes modulo $r$ gives $R_1(Z)^r=S(Z^r)$ over $\mathbb Q$.
Both operations multiply reduced degree by $r$, so $\deg S=\deg R_1$ and $S(\alpha^{ra})=\alpha^{rb}$.

### The graph and the size of its field

Conjugating to the inverse and using the degree test at $\alpha^{ra}$ gives $S(Z)S(1/Z)=1$.
Removing $Z^s$ for $s=\operatorname{ord}_0 S$ cancels a factor from one row and leaves finite nonzero values at both ends.
After orientation and extraction of the common exponent divisor $c_0$ the two rows have equal positive degree $n\le N$.
I fix $n$ on a subsequence and denote the normalized pair by $U,V$.
With $a_1=ra c_0$, $b_1=r|b-sa|$, $g=\gcd(a_1,b_1)$, $q=a_1/g$, $j=b_1/g$ and $\beta=\alpha^g$, we have $a_1\nmid b_1$ and initially $j/q\le 1+N$.
The graph gives $x=\beta^j=U(y)/V(y)$ at $y=\beta^q$, so Bézout gives $K=\mathbb Q(\beta)=\mathbb Q(y)$.

The two rows are disjoint, have span $W=na_1+b_1$ and have exponent gcd $g$ by the constant terms and the extraction of $c_0$.
A second dependence gives $(AV-BU)(y)=0$ in degree at most $2n<D$.
Coprimality and the degree bounds force $(A,B)$ proportional to $(U,V)$.
This excludes every proper zero subsum and also the differentiated relation, whose constant coefficient vanishes and whose top coefficient survives.
Hence $D_0\ne0$.
Joint primitivity identifies the projective coefficient height with $L$.

At the original $\alpha$, C944 v6 and v7 apply with at most $2N+2$ terms and rational ratios.
They give $L\gg\log D$ and $nq+j=o(D^{1+\epsilon})$ for each fixed $\epsilon>0$.
For $t$ occupied positions the embedding minors give $L\le(t-1)Wh(\alpha)+\log((t-1)!)$.
At each successive gap $m$ the upper sum divided by its first power is a nonzero algebraic integer.
Bounding it by the opposite sum at expanding embeddings gives $mh(\alpha)\le L+\log t$ by its norm.
Thus $L\asymp Wh(\alpha)\asymp qh(\beta)$.
The original degree $d_1$ enters Dimitrov's house bound at $\alpha$.
The top coefficient has modulus at least one and the last gap is at least $\min(a_1,b_1)$, giving
$$
 \min(1,j/q)\ll d_1(L+\log t)/a_1\ll d_1h(\alpha)=\mu.
$$
This proves $j<q$ eventually and $h(x)=o(L)$.

For the minimizing compression $z=\alpha^\ell$ the cyclic extension over $\mathcal A(z)$ has degree $\ell$.
The power equation and extension of scalars force the same relative degree over $\mathbb Q(z)$.
C944 v6 gives $m(P_z)=\mu$ and $d_z\ll D(\log D)^4$.
Each occupied residue class modulo $\ell$ would vanish separately, so $\ell\mid g$ and $K\subseteq\mathbb Q(z)$.
Every positive power of $\beta$ has rational degree at least $D$.
With $d=[K:\mathbb Q]$ we have $D\le d\le d_z$ and $d\le nq+j$, giving $q=d^{1+o(1)}$ and $\log d=O(L)$.
The discriminant tower and Hadamard on the integral powers of $z$ yield
$$
 \delta_K\le\log d_z+2(d_z-1)h(z)\le\log q+o(L).
$$
Here $\log(d_z/d)=O(\log\log D)$ and $d/q\le n+1$ eventually.

### The upper bound with prescribed primes

In C944 v12 put $G(T)=F(T^j,T^q)$ and $N_G=nq+j$.
The disjoint rows make $G$ primitive.
The chain rule gives $TG'=D(T^j,T^q)$ with the Euler derivative notation of v12.
All conjugates $\gamma$ of $\beta$ are simple roots.
Since $D_0$ is integral and $(J,B)=1$, subtracting $\log B$ removes the full denominator contribution at $p\mid B$.
The remaining local terms in (2) of v12 have weights from all $d$ embeddings of $K$, even if the scaled inverse generates a smaller field.

I checked $VD=\Phi+(qYV'+jV)F$ with $\Phi=qY(U'V-UV')-jUV$.
The degree is $2n$ with end coefficients $-jU_nV_n$ and $-jU_0V_0$.
Only roots $\psi$ with $U(\psi)V(\psi)\ne0$ give torus critical points $(\xi,\psi)$.
In the notation of v12 choose $jb_2-qb_1=1$ with $0\le b_1<j$ and $1\le b_2\le q$.
At $r=(\xi,\psi)$ the inverse characters are $T_r=\xi^{b_2}\psi^{-b_1}$ and $S_r=\xi^{-q}\psi^j$, and the transverse coefficient is $W_r=U(\psi)/q$.
For the normalized map $R=U/V$, the derivative of $(1+Z)^{-j}R(\psi(1+Z)^q)$ has order $m_r$ when $\psi$ has multiplicity $m_r$ in $\Phi$.
Integration and multiplication by the denominator give fibre order $j_r=m_r+1\le2n+1$ and the coefficient in (7) of v12.

Write $\Lambda=1+\log q+L$.
The critical fields have total degree at most $2n$ over orbit representatives.
The root bound, evaluation in bounded degree and the power basis estimate with its finite fractional ideal term give heights and logarithmic root discriminants $O_n(\Lambda)$ for the data in the cutoffs.
Including both extreme coefficients of the primitive minima of the nonzero entries controls positive and negative valuations.
The construction $J=J_*^{4n+1}$, $B=JM^{8n(n+10)}+1$ therefore gives coprime scales with $J_0\mid J$ and $\log(JB)=O(L)$ whenever $\log J_0=O(L)$.
The archimedean cutoff $M$ is independent of $J_0$.

At a finite contributing embedding write $k=v_p(J_*)$ and $s=v_p(\gamma G'(\gamma))>(4n+1)k$.
Factoring $\Phi$ gives depth at least $(s-k)/(2n)>2k$ in the second coordinate, even when the denominator reduces to zero.
The graph and the bounds on nonzero evaluations exclude a zero or pole and lose at most $k$ in the first coordinate.
Both characters then have contact depth greater than $k$ with their values at $(\gamma^j,\gamma^q)$.
For $S_r=1$ removing the zero of order $j_r$ leaves a constant term of valuation at most $k$, precluding a distinct root at that depth.
For $S_r\ne1$ the integral transverse expansion gives $v_p(G(T_r))=v_p(W_r)+v_p(S_r-1)$ because $0\le v_p(W_r)\le k$.

Order one of $S_r-1$ in the critical field forces $k=0$, so $p\nmid J$, the critical completion is unramified and $p>2n+1$.
Lifting the factor reducing to $Z^{j_r}$ gives constant term of order one and displacement of valuation $1/j_r$.
Unramified base change gives the same index $j_r$ in the completion generated by $\gamma$.
The derivative valuation is $(j_r-1)/j_r$, so at most $j_r f$ embeddings over a prime of residue degree $f$ cost at most its tame discriminant contribution.
For order $a\ge2$ the translated polynomial has Gauss norm one.
The sum of positive root valuations equals the valuation of its constant term, and distinct assigned embeddings give distinct displacements.
Together with (16), the bound in (15) then costs at most $4n v_p(S_r-1)$ per embedded critical point.
Summing over its $ef$ embeddings converts $a/e$ to $af$, with $a\le2(a-1)$.
This leaves the higher orders in (10), including the contributions above $J$.

At infinity $\Phi-D_\gamma V$ has leading modulus at least one and constant modulus at least $1/2$ for a contributing derivative of modulus $\varepsilon$.
This bounds both coordinates and their inverses by $M$.
Factoring and using the graph excludes poles and gives character errors at most $M^{n+7}\varepsilon^{1/(2n)}<M^{-3n-33}$.
The transverse linear term yields $|G(T_r)|\ge|S_r-1|/(4M)$ when $S_r\ne1$.
At value one the center after division by $Z^{j_r}$ has modulus at least $1/M$.
The identity $T_r^{N_G}=\xi\psi^n S_r^{-(b_1+nb_2)}$ gives $|T_r|^{N_G}\le2M^{n+1}$.
On the circle of radius $N_G^{-2}$ the possible division costs at most $N_G^{2(2n+1)}$, so the maximum of the resulting polynomial is at most $M^{5n+5}$.
The cutoff absorbs the loss $2n(n+9)\log M$ in (22).
Jensen therefore charges each distinct displacement once, at total cost bounded by the complex excess times $2n$ plus $O_n(\log M)$.

For $S_r\ne1$, the nonunit prime support comes from the two coordinates, so $\rho_{M_r}(S_r)=O_n(\Lambda)$ while $h(S_r)=O_n(q\Lambda)$.
In ND26 Theorem 2.1 the factor $P^{C_*}$ multiplies the discriminant term too.
Taking $\kappa=1/(32^{18}+1)$ and $P=\max(4,\lceil q^\kappa\rceil)$ gives (12) of v12.
After division by $d$ the error is $O_n(\Lambda q^{1-\kappa}/d)=o(L)$ since $\Lambda=O(L)$ and $q^{1-\kappa}/d=d^{-\kappa+o(1)}$.
This remains valid for unbounded $L/\log d$ and leaves exactly $\delta_K-\delta_{p\mid J}(K)$ in the upper bound.

### The lower bound at the same scales

I used formal degree $n$ in both arguments throughout C944 v13.
Over the generic $X$ the graph is irreducible and separable, and $qYR'-jR$ is nonzero at zero.
Thus $A=\operatorname{Res}_Y(F,YF_Y)$ and $Q=\operatorname{Res}_Y(F,D)$ are nonzero.
The determinant has bounded size and $\log q=O(L)$, hence $\log C_Q=O(L)$.
This establishes the prescribed divisor before either integer scale is chosen.

At residue degree above the threshold in C944 v10 the valuation of the resultant ratio is the sum of the valuations of $q-j/(YR'/R)$ over the $n$ roots.
I checked the nearest zero or pole calculation and the reduced monomial case.
The latter uses a nonzero signed exponent $e$ with $|e|\le n$.
Beyond the factorial loss it uniquely maximizes $v_p(qe-j)$, and reciprocity at unit radius converts the scalar to a sign up to the allowed loss at $p=2$.
At nonunit radius the additional loss is bounded by the endpoint valuations.
The current residue degree argument works by lifting independent residues and reducing a putative normalized dependence.

C944 v9 applies since $x,y$ are units, $\deg_{\mathbb Q}x\to\infty$, $h(x)=o(L)$ and $h(y)=O(L)$.
The tests $Y,Y^{-1}$ give total endpoint log content $o(L)$.
The zero and pole list is Galois stable with bounded degree and height $O_n(1+L)$ for its entries.
Here $p\mid q$ gives the list $Y-c$ over those roots $c$ of $UV$.
The remaining lists test $XY^{-e}$ against the signs.
The scaling argument for the clipped averages separates coefficient embeddings even for intersecting fields, and inclusion and exclusion over sublists counts a maximum only once.
There are at most $2n+1$ parts and the combined logarithmic budget is bounded by $\log(q\prod_{1\le|e|\le n}|qe-j|)=O(L)$.
Thus the summed error stays $o(L)$.

The tested sum equals $n/d$ times the sum over actual embeddings up to this error.
The positive exponents $n_p=q$ or $|qe_p-j|$ have clipping levels $m_p=v_p(n_p)$ and $n_p h(\beta)=O(L)$.
Inversion of a unit preserves its distance to each sign.
C901 v626 applies once to all positive levels with boundedly many centers per prime and the least degree bound for every power, including the common power used to count torsion quotients.
Since primes outside $\mathcal P$ have nonpositive content difference, this gives
$$
 \log C_Q-\log C_A\le n\delta_{\mathcal P}(K)+o(L).
$$

For $G_*=\operatorname{Res}_Y(F,BZD-J)$ the top and constant coefficients in $Z$ are $B^nQ$ and $(-J)^n F_n^n$ up to common sign.
At the only possible common base zero $X=U_n/V_n$ the first polynomial drops degree and stays nonzero.
The coefficient of $Y^n$ in $D$ there is $-jU_n\ne0$, and $-J$ prevents a common finite root over the generic $Z$.
Thus there is no common factor in $X$.
Conjugate image multiplicities make $G_*$ a scalar times $G_1^a$ with $G_1$ irreducible and $a\deg_Z G_1=n$.
The value $z_*=J/(BD_0)$ has height $O(L)$ by bounded degrees and the scale hypotheses.
C944 v9 applies to $G_1(x,z_*)=0$ even if its degree in $Z$ is smaller than $n$.
Finite Gauss norms and bounded degree norm comparison at infinity restore $h_{\rm pr}(G_*)=n h(z_*)+o(L)$.

For $p\nmid B$ the top coefficient bounds the content valuation by $v_p(C_Q)$.
For $p\mid B$ the constant coefficient bounds it by $n v_p(F_n)$ since $p\nmid J$.
Consequently $n(h(z_*)-\log B)\ge\log\|Q\|_\infty-\log C_Q-o(L)$.
In C944 v11 a common regular disk controls the logarithmic derivatives of the inverse branches by a constant depending only on $n$, giving $\log\|Q\|_\infty\ge n\log q+\log\|A\|_\infty-O_n(1)$ as $j/q\to0$.
The three marked points and ramification impose at least $2n+1$ zeros on the variation of degree at most $2n$, including the chart at infinity.
The nonsingular system and its bounded degree elimination control $L$ by $C_n(1+h_{\rm pr}(A))$ with the primitive height.
Combining these estimates and dividing by $n$ gives
$$
 h(z_*)-\log B+\delta_{\mathcal P}(K)
 \ge \log q+h_{\rm pr}(A)/n-o(L)\ge\log q+c_nL
$$
eventually, with $c_n>0$ depending only on $n$.

Now prescribe $J_0=C_Q$ in v12 with $h_R=L$.
Every prime of $\mathcal P$ divides the resulting $J$, so adding $\delta_{\mathcal P}(K)$ to the upper bound leaves at most $\delta_K+o(L)\le\log q+o(L)$.
The lower bound holds for this very sequence of coprime integers, regardless of the extra primes of $J$.
The contradiction proves (1) for every fixed initial degree cap.

### Two rows and the original cost

For fixed $N$ a failure of a common positive cutoff in (2) supplies a sequence with $\mu\to0$.
In $A(\alpha^a)=\alpha^b B(\alpha^a)$ simultaneous vanishing would force both polynomials to be zero since $d_a>N$ eventually.
Neither value can vanish alone.
Since $d_b>N\ge1$ the quotient is nonconstant, and cancellation and joint primitive normalization preserve its value and leave degree at most $N$.
This contradicts (1).
The rows have distinct residues modulo $a$ and each row has distinct exponents.
A common integer translation multiplies by a nonzero scalar at $\alpha$.
Thus the exclusion applies separately to every indicated irreducible factor, with no sparsity assumption on that factor.

For (3) I returned to the original map and exponents.
If $E=\mathbb Q(\alpha^i)$ were proper in $K_1=\mathbb Q(\alpha)$, all extensions of a given embedding of $E$ would give equal moduli of $\alpha$.
For the unit $\gamma=N_{K_1/E}\alpha$ this gives $m(P_\gamma)=\mu/[E:\mathbb Q(\gamma)]>0$ at smaller degree, contradicting strict decrease.
Thus $d_i=d=d_1$ here and $0<Y=bh(\alpha)<X=ah(\alpha)$.
The original primitive pullback has $m(T)/d=X+b_{\rm out}$ by additivity, even with repeated factors.

I checked C345 v1009 (1) with $(q,j)=(a,b)$ and normalizing degree $d_j=d$.
Bounded phase-weighted length would bound term count and projective height over $\mathcal A$, contrary to C944 v6.
In the bounded $X$ range the minimum in v1009 (4) therefore diverges.
A failure of the relative charge with $X\to\infty$ would give $b_{\rm out}=o(X)$, precisely the range of the forward reduction in v1007.
Its four nonzero coefficients at $0,K,N,N+K$ with $0<K<N$ give the contradiction at the original root by C901 v620.
These two ranges justify the divergence used here.

In C345 v1010 only (A) and the record facts are needed.
I checked that orientation by inversion preserves the full pullback by reciprocity and leaves the cost and degree unchanged.
The rectangle argument uses the actual rank at most $d$ and $k-1<\deg R$ prevents identically zero substitution.
Under failure of (A) along a sequence with unbounded violation factor, $k=\lfloor\sqrt{\min(\deg R,d)B/X}\rfloor$ with $B=1+X+b_{\rm out}+Y$ and $r=\lfloor2d/k\rfloor$ gives $k+r=o(d)$, $rk\le2d$ and $rB=o(dX)$.
The initial Jensen bound forces order $J\ge2d$ before the normalized differentiation.
Each denominator $V\pm\mathrm i U$ has initial modulus at least one, and one choice per source root controls its normalized value.
The common logarithmic derivative bound costs at most $D_s^k$ for total order at most $k$.
Summing the positive parts over at most two signs gives coefficient $2(r+k)/d$ on $H(s)$ in the nearest row estimate, in addition to the length and logarithmic derivative errors.
At fixed input the iterated remainder is bounded by $2^{-v}H(0)$ and vanishes before taking the sequence limit.
At $s=1/J$ the lower bound $dX-3/2$ contradicts the upper $o(dX)$.
The threshold for the later infimum comparison in v1010 is unnecessary for (A).

Failure of (3) gives a subsequence with $b_{\rm out}=O(1+X)$.
The divergence of $b_{\rm out}$ forces $X\to\infty$.
Dividing (A) by $X$ now gives $1\ll 1/\min(\deg R,d)+\log(2d)/(dX)=o(1)$ by (1) and $d\to\infty$.
This proves the claimed uniformity without transporting any cost through the graph normalization.

### Evidence and limits

I compared each mathematical body ending with a single newline to its earlier working digest.
C345 v1011 matches R2385, C944 v12 matches R2386, C944 v13 matches R2387, C944 v6 matches R2359 and C345 v1010 matches R2382.
For v1009 I reproduced the R2373 digest in memory by restoring a line break and twelve spaces in the length definition.
The coefficient and exponent conditions are unchanged.
I checked the current residue dimension argument of C944 v10 directly and the correction identified in R2387 after the earlier citation objection in R2381.
I used the earlier arithmetic, geometric, group and analytic results at their inspected interfaces.
I checked the essential arguments in v1011 and v12–v13 and their combination here independently.
I did not repeat every transitive proof or check illustrative examples as separate claims.

I found the source attribution adequate for these uses.
Den09 v1 §1 supplies the integral convention and Smy08 v2 (1)–(5) gives the product and degree normalization.
The disputed height sentence in Den09 and the minimal-polynomial resultant issue in Smy08 play no role.
I used Dim19 v1 Theorem 1 at the statement depth recorded under Smy08, Smy71 at the multiplicative threshold and AD07 Theorem 1.3 with its fixed quadratic auxiliary base.
I used Hun74 Lemma III.6.11 for primitive products over $\mathbb Z$ and $\mathbb Q[X]$.
For the local arguments I used the recorded Hensel and unramified base change evidence, Conrad's different formula and the centered Jensen formula.

The upper span estimate uses C933 v53 (2) on a bounded number of units in varying fields with $d_E^u(1+\delta_E)=o(H)$.
The Ope26u Jacobian input at `0a7d702ba75db81ba09de7600adeefcd637588c1` has statement and applicability evidence.
The reported challenge comparison covers the final higher abc theorem and supplies no separate challenge comparison for that declaration.
The lower bound for the span and coefficient height uses the varying-field estimates of C944 v2 and v5 and the geometric constructions of v4.
I used Nguyen-Dang, Hexagon 2612.05226v1, Theorem 2.1 on p. 6 with the exponent on p. 10 at the scope of ND26 U001 and R2337.
The independent covering estimate there suffices without the stronger attribution on p. 7.
The two Ser26 Witt declarations at `6b1a33c1a32933e35fb9584b09ac00f74f4eea16` lie outside the direct challenge targets.
Reliance extends to the mathematical transcription, release and export correspondence, and the reported external build and kernel checks as qualified in R2334.
The reference traversal supplies no type check.
I used local inspection records without reopening the external originals or performing formal verification.

The argument gives no effective $\kappa_N$ and supplies no short rows or return of controlled cost for arbitrary shrinking records.
Field equality gives a rational presentation without the needed measure bound.
Additivity confirms that the proposed bound on $m(T)$ in the final paragraph would contradict (3).
This finding makes no Claim adoption or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v1012 origin](../../claims/Yin_C_G0345_v1012.md#origin) | I checked why the earlier cost estimate by itself left bounded degrees with varying coefficients untreated. |
| [Finding](#finding) | [C345 v1012 statement](../../claims/Yin_C_G0345_v1012.md#statement) | I checked the return equivalence, all quantifiers of (1)–(3), the Laurent consequence and the single deletion. |
| [Finding](#finding) | [C345 v1012 graph](../../claims/Yin_C_G0345_v1012.md#graph) | I checked pole exclusion, the bounded subsequence, the normalized graph and all estimates in (4). |
| [Finding](#finding) | [C345 v1012 comparison](../../claims/Yin_C_G0345_v1012.md#comparison) | I checked the two formal degrees, the prescribed divisor, the same coprime scales and the discriminant cancellation. |
| [Finding](#finding) | [C345 v1012 rows](../../claims/Yin_C_G0345_v1012.md#rows) | I checked degenerate dependences, cancellation, the uniform cutoff for fixed row length and translation. |
| [Finding](#finding) | [C345 v1012 cost](../../claims/Yin_C_G0345_v1012.md#cost) | I checked the return to the original variables, equality of all power degrees and both asymptotic contradictions. |
| [Finding](#finding) | [C345 v1012 scope](../../claims/Yin_C_G0345_v1012.md#scope) | I checked the source qualifications and the missing construction for arbitrary shrinking records. |
| [Finding](#finding) | [C345 v919 pullback](../../claims/Yin_C_G0345_v919.md#pullback) | I compared the monic definition with the evaluation argument for general primitive minima. |
| [Finding](#finding) | [C345 v1011 statement](../../claims/Yin_C_G0345_v1011.md#statement) | I checked the hypotheses and simultaneous outputs of (1)–(3) for bounded degrees. |
| [Finding](#finding) | [C345 v1011 rotation](../../claims/Yin_C_G0345_v1011.md#rotation) | I checked actual conjugacy, the two applications of the automorphism and descent without degree inflation. |
| [Finding](#finding) | [C345 v1011 rows](../../claims/Yin_C_G0345_v1011.md#rows) | I checked both orientations, endpoint orders, extraction of exponents and recovery of the power field. |
| [Finding](#finding) | [C345 v1011 minimal](../../claims/Yin_C_G0345_v1011.md#minimal) | I checked the width, exponent gcd, unique dependence, simplicity and both height comparisons. |
| [Finding](#finding) | [C345 v1011 scales](../../claims/Yin_C_G0345_v1011.md#scales) | I checked the exterior embedding at the original degree and the last gap in either order. |
| [Finding](#finding) | [C345 v1011 field](../../claims/Yin_C_G0345_v1011.md#field) | I checked containment after compression, least power degrees and the root discriminant estimate. |
| [Finding](#finding) | [C345 v1011 limits](../../claims/Yin_C_G0345_v1011.md#limits) | I checked the fixed term cap and the lack of any cost invariance requirement. |
| [Finding](#finding) | [C345 v1005 statement](../../claims/Yin_C_G0345_v1005.md#statement) | I checked the image formula with unrestricted exponents and possible degree loss. |
| [Finding](#finding) | [C345 v1005 labels](../../claims/Yin_C_G0345_v1005.md#labels) | I checked the solvable action on a label and the perfect subgroup moving a different label. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | I checked the class product degree and measure. |
| [Finding](#finding) | [C345 v270 statement](../../claims/Yin_C_G0345_v270.md#statement) | I used the independent alternating actions at bounded measure and growing compressed degree. |
| [Finding](#finding) | [C944 v6 statement](../../claims/Yin_C_G0944_v6.md#statement) | I checked the lower bound for the jointly primitive coefficients at fixed term count. |
| [Finding](#finding) | [C944 v6 compression](../../claims/Yin_C_G0944_v6.md#compression) | I checked divergence of the least relative degree and the field and measure of the compressed power. |
| [Finding](#finding) | [C345 v775 compression](../../claims/Yin_C_G0345_v775.md#compression) | I checked the cyclic extension and equality of its degree with the rational relative degree. |
| [Finding](#finding) | [C944 v6 plane](../../claims/Yin_C_G0944_v6.md#plane) | I checked the two uses of the same relative degree at the primitive and original widths. |
| [Finding](#finding) | [C944 v2 statement](../../claims/Yin_C_G0944_v2.md#statement) | I checked the moving-field hypotheses for the degree recovery in v6. |
| [Finding](#finding) | [C944 v4 statement](../../claims/Yin_C_G0944_v4.md#statement) | I checked the coefficient-independent width estimate used in v6. |
| [Finding](#finding) | [C944 v5 statement](../../claims/Yin_C_G0944_v5.md#statement) | I checked the hypotheses for the relative discriminant estimate used in v6. |
| [Finding](#finding) | [C944 v7 statement](../../claims/Yin_C_G0944_v7.md#statement) | I checked the primitive span bound for each fixed positive exponent of the error. |
| [Finding](#finding) | [C944 v7 units](../../claims/Yin_C_G0944_v7.md#units) | I checked the degree and discriminant condition in the unit specialization of the fixed sum bound. |
| [Finding](#finding) | [C933 v53 statement](../../claims/Yin_C_G0933_v53.md#statement) | I checked the no-subsum hypothesis of (2) and the vanishing finite weights for units. |
| [Finding](#finding) | [C901 v622 compression](../../claims/Yin_C_G0901_v622.md#compression) | I checked the minor and norm arguments extended in v1011 to bounded term count. |
| [Finding](#finding) | [C901 v622 field](../../claims/Yin_C_G0901_v622.md#field) | I checked the tower and embedding determinant estimates on the actual subfield. |
| [Finding](#finding) | [C944 v12 statement](../../claims/Yin_C_G0944_v12.md#statement) | I checked all graph hypotheses and the quantifier over prescribed divisors in (1). |
| [Finding](#finding) | [C944 v12 sums](../../claims/Yin_C_G0944_v12.md#sums) | I checked the primitive specialization, simple conjugates and the local height identity. |
| [Finding](#finding) | [C944 v12 graph](../../claims/Yin_C_G0944_v12.md#graph) | I checked the critical polynomial, its endpoints and the exclusion of zeros and poles. |
| [Finding](#finding) | [C944 v12 characters](../../claims/Yin_C_G0944_v12.md#characters) | I checked the inverse characters and both transverse and longitudinal Taylor coefficients. |
| [Finding](#finding) | [C944 v12 fields](../../claims/Yin_C_G0944_v12.md#fields) | I checked height bounds and the sum of degrees over distinct orbits. |
| [Finding](#finding) | [C944 v1 fields](../../claims/Yin_C_G0944_v1.md#fields) | I checked the fractional ideal contribution for a possibly nonintegral power basis. |
| [Finding](#finding) | [C944 v12 excess](../../claims/Yin_C_G0944_v12.md#excess) | I checked the prime support, variable parameter and summation of the asymmetric estimate. |
| [Finding](#finding) | [C944 v12 cutoffs](../../claims/Yin_C_G0944_v12.md#cutoffs) | I checked the valuations controlled by the list, prescribed divisibility, coprimality and sizes. |
| [Finding](#finding) | [C944 v12 finite](../../claims/Yin_C_G0944_v12.md#finite) | I checked both coordinate depths, the case of critical value one and linear dominance. |
| [Finding](#finding) | [C944 v12 tame](../../claims/Yin_C_G0944_v12.md#tame) | I checked the lifted factor, local degree, derivative and exclusion of all primes dividing the numerator scale. |
| [Finding](#finding) | [C944 v12 groups](../../claims/Yin_C_G0944_v12.md#groups) | I checked the translated Gauss norm and the conversion from valuations to excess orders. |
| [Finding](#finding) | [C944 v12 complex](../../claims/Yin_C_G0944_v12.md#complex) | I checked reciprocal modulus bounds and the small character displacements. |
| [Finding](#finding) | [C944 v12 jensen](../../claims/Yin_C_G0944_v12.md#jensen) | I checked both center values, circle maximum, distinct roots and cutoff loss. |
| [Finding](#finding) | [C944 v12 total](../../claims/Yin_C_G0944_v12.md#total) | I checked the single discriminant charge and the uniform error after division by the degree. |
| [Finding](#finding) | [C944 v12 scope](../../claims/Yin_C_G0944_v12.md#scope) | I checked the use of the field generated by the unit and the fixed degree restriction. |
| [Finding](#finding) | [C944 v13 statement](../../claims/Yin_C_G0944_v13.md#statement) | I checked both inequalities and the uniformity of the positive coefficient of the height. |
| [Finding](#finding) | [C944 v13 test](../../claims/Yin_C_G0944_v13.md#test) | I checked nonvanishing, the determinant size, center lists and logarithmic budgets. |
| [Finding](#finding) | [C944 v13 transfer](../../claims/Yin_C_G0944_v13.md#transfer) | I checked the factor of the map degree, sign inversion and one combined discriminant estimate. |
| [Finding](#finding) | [C944 v13 equation](../../claims/Yin_C_G0944_v13.md#equation) | I checked the exceptional fibre, conjugate multiplicities and the scaled height with degree loss. |
| [Finding](#finding) | [C944 v13 cost](../../claims/Yin_C_G0944_v13.md#cost) | I checked both content estimates and the use of full and primitive norms. |
| [Finding](#finding) | [C944 v13 limits](../../claims/Yin_C_G0944_v13.md#limits) | I checked the required prime set and the restriction on the degree. |
| [Finding](#finding) | [C944 v8 statement](../../claims/Yin_C_G0944_v8.md#statement) | I checked the coefficient height normalization and the one-base-variable upper bound. |
| [Finding](#finding) | [C944 v9 statement](../../claims/Yin_C_G0944_v9.md#statement) | I checked (1) at the inverse equation and (2) for the bounded Galois-stable lists. |
| [Finding](#finding) | [C944 v9 strips](../../claims/Yin_C_G0944_v9.md#strips) | I checked the two nonzero strips and the order of the fixed box limits. |
| [Finding](#finding) | [C944 v9 scaling](../../claims/Yin_C_G0944_v9.md#scaling) | I checked the scaled averages and selection of subsets of primes. |
| [Finding](#finding) | [C944 v9 several](../../claims/Yin_C_G0944_v9.md#several) | I checked the cancellation loss and the use of minima for the maximum. |
| [Finding](#finding) | [C944 v9 ends](../../claims/Yin_C_G0944_v9.md#ends) | I checked both endpoint contents with the full clipping level. |
| [Finding](#finding) | [C944 v10 statement](../../claims/Yin_C_G0944_v10.md#statement) | I checked the two lists, the degree threshold and the local error terms. |
| [Finding](#finding) | [C944 v10 coordinate](../../claims/Yin_C_G0944_v10.md#coordinate) | I checked the current residue degree argument and the choice of the nearest center. |
| [Finding](#finding) | [C944 v10 orientation](../../claims/Yin_C_G0944_v10.md#orientation) | I checked the sign loss and the contribution from nonunit radii. |
| [Finding](#finding) | [C901 v626 statement](../../claims/Yin_C_G0901_v626.md#statement) | I checked (2) for one exponent per prime with boundedly many centers and a common height budget. |
| [Finding](#finding) | [C901 v626 average](../../claims/Yin_C_G0901_v626.md#average) | I checked the embedding weights and normalization by the degree of the actual field. |
| [Finding](#finding) | [C944 v11 statement](../../claims/Yin_C_G0944_v11.md#statement) | I checked the distinct uses of the primitive height and full coefficient norms. |
| [Finding](#finding) | [C944 v11 values](../../claims/Yin_C_G0944_v11.md#values) | I checked the leading coefficient power throughout specialization. |
| [Finding](#finding) | [C944 v11 tangent](../../claims/Yin_C_G0944_v11.md#tangent) | I checked the three marked points and ramification count at infinity. |
| [Finding](#finding) | [C944 v11 elimination](../../claims/Yin_C_G0944_v11.md#elimination) | I checked the rational coordinate bound and joint primitivity. |
| [Finding](#finding) | [C944 v11 comparison](../../claims/Yin_C_G0944_v11.md#comparison) | I checked uniformity of the determinant bound as the exponent ratio tends to zero. |
| [Finding](#finding) | [C345 v1009 statement](../../claims/Yin_C_G0345_v1009.md#statement) | I checked the uniform divergence in (1) with the lower power degree in the denominator. |
| [Finding](#finding) | [C345 v1009 relative](../../claims/Yin_C_G0345_v1009.md#relative) | I checked the bounded subsequence and the four-term reduction on the original root. |
| [Finding](#finding) | [C345 v1006 phase](../../claims/Yin_C_G0345_v1006.md#phase) | I checked the phase-weighted length and the unrestricted map degree in the bounded range. |
| [Finding](#finding) | [C345 v1007 statement](../../claims/Yin_C_G0345_v1007.md#statement) | I checked the forward hypotheses and the distinct exponents of its cleared equation. |
| [Finding](#finding) | [C901 v620 statement](../../claims/Yin_C_G0901_v620.md#statement) | I checked the scope of the four-term gap at the primitive factor. |
| [Finding](#finding) | [C345 v1010 statement](../../claims/Yin_C_G0345_v1010.md#statement) | I checked the strict record definition, the single-copy convention and the unrestricted estimate (A). |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the norm obstruction to losing degree even in the equality case. |
| [Finding](#finding) | [C345 v1010 images](../../claims/Yin_C_G0345_v1010.md#images) | I checked inversion, the root field and the formula for the measure of each power. |
| [Finding](#finding) | [C345 v1010 rectangle](../../claims/Yin_C_G0345_v1010.md#rectangle) | I checked the rank and the short relation from the complementary minors. |
| [Finding](#finding) | [C345 v1010 interior](../../claims/Yin_C_G0345_v1010.md#interior) | I checked the use of the initial estimate and the closest good index. |
| [Finding](#finding) | [C345 v1010 contact](../../claims/Yin_C_G0345_v1010.md#contact) | I checked the degree obstruction to identically zero substitution and the lower bound on the order. |
| [Finding](#finding) | [C345 v1010 derivatives](../../claims/Yin_C_G0345_v1010.md#derivatives) | I checked the annular integral and the common majorant at all required orders. |
| [Finding](#finding) | [C345 v1010 charts](../../claims/Yin_C_G0345_v1010.md#charts) | I checked the two denominators, leading Taylor coefficient and total derivative cost. |
| [Finding](#finding) | [C345 v1010 iteration](../../claims/Yin_C_G0345_v1010.md#iteration) | I checked absorption and the limit in the radius iteration at each fixed input. |
| [Finding](#finding) | [C345 v1003 first](../../claims/Yin_C_G0345_v1003.md#first) | I checked that the initial values and content are bounded before any size restriction. |
| [Finding](#finding) | [C345 v1003 rows](../../claims/Yin_C_G0345_v1003.md#rows) | I checked the use of (12) in the initial interior estimate. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked the content lemma used for divisibility and the irreducible equation. |
| [Finding](#finding) | [Den09 U001 mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability, scalar contribution and multiplicities. |
| [Finding](#finding) | [Smy08 U001 smy08 height normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the product formula for the measure and the degree divisor for height. |
| [Finding](#finding) | [Smy08 U001 smy08 house](../literature/Smy08/Yin_U001.md#smy08-house) | I used the recorded Dim19 v1 statement for a noncyclotomic monic irreducible of degree greater than one. |
| [Finding](#finding) | [Smy71 U001 smy71 statement and conventions](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the threshold giving reciprocal conjugacy. |
| [Finding](#finding) | [AD07 U001 rational base](../literature/AD07/Yin_U001.md#rational-base) | I checked the abelian specialization and its absolute constant. |
| [Finding](#finding) | [Ope26u U001 jacobian](../literature/Ope26u/Yin_U001.md#jacobian) | I checked the stated varying-field condition for the arithmetic Jacobian input. |
| [Finding](#finding) | [Ope26u U001 jacobian evidence](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | I checked the extent of the challenge comparison and statement evidence. |
| [Finding](#finding) | [ND26 independent](../literature/ND26/readme.md#independent) | I checked the recorded scope of the inspections of the factorization argument. |
| [Finding](#finding) | [ND26 U001 nd26 u001](../literature/ND26/Yin_U001.md#nd26-u001) | I checked Theorem 2.1, the absolute exponent and the two prime sums. |
| [Finding](#finding) | [ND26 U001 witt](../literature/ND26/Yin_U001.md#witt) | I checked the role of the two tests and their order of choice. |
| [Finding](#finding) | [ND26 U001 conclusion](../literature/ND26/Yin_U001.md#conclusion) | I checked the parameter ranges and the dependence on the Witt input. |
| [Finding](#finding) | [ND26 U002 nd26 u002 base change](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I checked the Hensel and unramified base change statements used for a single embedding. |
| [Finding](#finding) | [ND26 U002 nd26 u002 different](../literature/ND26/Yin_U002.md#nd26-u002-different) | I checked the primewise tame formula and the independent source used for it. |
| [Finding](#finding) | [ND26 U003 nd26 u003 discriminant use](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | I checked the tower normalization for the subfield comparison. |
| [Finding](#finding) | [Con26g U001 con26g u001](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked the discriminant valuation and residue degree factor. |
| [Finding](#finding) | [Hay59 U001 hay59 u001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked centered Jensen with zeros on the circle. |
| [Finding](#finding) | [Ser26 U001 verification](../literature/Ser26/Yin_U001.md#verification) | I checked the evidence for the two intermediate declarations and the limits of the export traversal. |
| [Finding](#finding) | [R2334 v1 finding](Yin_R_G2334_v1.md#finding) | I checked the fixed review scope for the two Witt steps on pp. 8–9. |
| [Finding](#finding) | [R2334 v1 evidence for the external theorems](Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | I checked the reported build, challenge targets, declaration correspondence and trust assumptions. |
| [Finding](#finding) | [R2337 v1 finding](Yin_R_G2337_v1.md#finding) | I checked the fixed assessment of the asymmetric estimate and its covering argument. |
| [Finding](#finding) | [R2337 v1 uniformity and evidence limits](Yin_R_G2337_v1.md#uniformity-and-evidence-limits) | I checked uniformity of (2.1) and the precise reliance on the two-step input. |
| [Finding](#finding) | [R1994 v1 finding](Yin_R_G1994_v1.md#finding) | I checked the scope of the fixed sum finding with its Jacobian assumption. |
| [Finding](#finding) | [R2359 v1 finding](Yin_R_G2359_v1.md#finding) | I checked the reviewed compression and coefficient estimates and the separate geometric and arithmetic inputs. |
| [Finding](#finding) | [R2365 v1 finding](Yin_R_G2365_v1.md#finding) | I checked the fixed span estimate for each positive error exponent. |
| [Finding](#finding) | [R2381 v1](Yin_R_G2381_v1.md#finding) | I checked the earlier residue degree citation objection against the current proof in C944 v10. |
| [Finding](#finding) | [R2385 v1 finding](Yin_R_G2385_v1.md#finding) | I compared the binding and digest for the phase and graph normalization. |
| [Finding](#finding) | [R2386 v1 finding](Yin_R_G2386_v1.md#finding) | I compared the binding and digest for the prescribed-prime upper bound. |
| [Finding](#finding) | [R2387 v1 finding](Yin_R_G2387_v1.md#finding) | I compared the binding and digest for the lower bound, including the current residue degree justification. |
| [Finding](#finding) | [R2373 v1 finding](Yin_R_G2373_v1.md#finding) | I compared the reviewed cost argument and the documented spacing change. |
| [Finding](#finding) | [R2382 v1 finding](Yin_R_G2382_v1.md#finding) | I compared the binding and digest for the record estimate (A). |
