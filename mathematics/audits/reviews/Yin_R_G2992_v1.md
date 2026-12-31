---
author: Yin
---

# Sparse approximations to late power sums in C1006 v3

## Finding

At 2026-12-31T00:39 UTC I found **no mathematical gap** in the stated intermediate implications (1)–(6), the recovery estimates through (14), or the two finite tests.
I reviewed the entire working [C1006 v3](../../claims/Yin_C_G1006_v3.md#statement) with SHA-256 `218E2BE1FCC2BC4D2288A15B42E2BCC61FDB176BAFC7D52CACF444978E787BEF`.
This finding covers those bytes and the input interfaces below.
It gives no Task verdict.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in proof development.
The assignment supplied the fixed candidate, review questions, objective and coordination context.
I formed my initial findings from the candidate and the cited mathematical bodies with assessment histories and selectors withheld.
I then checked the relevant fixed decisions, passages of their selected reviews and local source evidence.
I used no development dialogue, author defense or prior verdict on this candidate.

### Records and the first difference

The total natural logarithm includes the leading coefficient.
For a nonzero parameter $x$ the contribution of $1-xz$ is $\log|x|+\log^+|1/x|=\log^+|x|$.
A zero parameter contributes zero and leaves all positive sums unchanged.
Bounded degree and bounded measure bound the integral coefficients, so a sequence with $\mu\to0^+$ has $d\to\infty$.
On a strict record below $\log 2$, a zero root or a positive measure proper factor would contradict the strict decrease.
The two end coefficients are units by the root formula, and Smy71 gives reciprocity eventually.
Inversion has no fixed points by irreducibility and positive measure.

For $K=\mathbb Q(\alpha)$ and $E=\mathbb Q(\alpha^n)$, all extensions of a fixed embedding of $E$ have the same modulus on $\alpha$.
Adding their positive logarithmic parts gives the positive logarithmic part for the image of $\eta=\mathrm N_{K/E}\alpha$.
Its minimal polynomial therefore has measure $\mu/[E:\mathbb Q(\eta)]>0$, impossible in lower degree.
Thus powering by $h$ gives the full set of distinct conjugates of $\alpha^h$, and powering again uses the same conclusion for $hn$.
The resulting $X$ is monic integral, irreducible and reciprocal with $X(0)=1$, $m(X)=h\mu$ and $p_j(X)=p_{hj}(P)$.
The application requires $h\mu\to0$ and allows $h$ to vary.
It requires no record property of $X$ after powering.

For the recovered comparator $B$, including $1$, coprimality follows from $\deg B<d$ and the irreducibility of $X$.
In C993 v2 the reduced degree is $d$, the coefficient field can be $\mathbb Q$, and every finite coefficient maximum equals one.
The archimedean cost is $m(B)$.
The Gram matrix has exactly $d$ columns in length $2d$.
I checked the specialization behind (7) with $N=q=\operatorname{ord}_0(X-B)\in[1,d]$.
The Taylor energy below $q$ is zero, the resultant has nonnegative logarithm, and the distinct interior depths are bounded by $m(X)+m(B)$.
In C933 v192 the empty families and unit auxiliaries give $\mathcal I_d(L_X)\gg G_X$, and doubling the denominator retains at least half the bound.
The pair estimate permits $n=2d\ge d+\deg B$, also for constant $B$.
This gives $qG_X/d\ll1+m(B)$ on the tail, and C933 v186 gives $G_X\gg m(X)^{-1/3}$.
Consequently $q=o(d)$.

With $c=[z^q](X-B)\ne0$, the first term of $W=\theta(X-B)B-(X-B)\theta B$ is $qc z^q$.
The sign in $-W/(XB)$ gives $\Delta_q=-qc$.
The polynomial $z^{-q}W$ has nonzero center value and unchanged boundary modulus.
Jensen gives $\log|\Delta_q|\le m(W)$ even with circle zeros.
For $T=W/(XB)$ the rational function being differentiated has degree $d$ in lowest terms.
The four signed groups in C1007 v1 contain at most $2d$ finite zeros and poles in total.
The positive real part argument bounds a group of size $a$ at level $u$ by $4a/u$, including boundary points by bounded convergence for the auxiliary fraction.
The constant terms cost at most $2d$, so integration of the tail at $u=d e^t$ gives $\int\log^+|T/d|\,d\nu=O(1)$.
All singularities in the logarithms are integrable since $W,X,B$ are nonzero polynomials.
It follows that $m(W)\le m(X)+m(B)+\log d+O(1)$ and $0<|\Delta_q|/q=|c|\ll d/q$.

### Prime powers and coverage

The quotient $X/B$ has integral series coefficients and constant one.
At degree $k$ a factor $(1-z^k)^{e_k}$ changes the new coefficient by $-e_k$ and preserves the earlier coefficients.
Taking the negative Euler logarithmic derivative gives $\Delta_j=\sum_{k\mid j}k e_k$.
Writing $q=p^a u$ with $p\nmid u$, the new divisors at $pq$ are exactly $p^{a+1}v$ for $v\mid u$.
Hence $\Delta_{pq}-\Delta_q$ is divisible by $p^{a+1}$, also when $p\mid q$.
Where (3) holds, recovery makes $p^{a+1}\mid\Delta_{pq}$, giving $p\mid c$ after cancellation.
Distinct primes multiply into $|c|$, with empty product one.
Two eligible primes would contribute at least $\delta^2(d/q)^2$, eventually larger than the upper bound.

For each positive integer sequence $a=o(d)$, $x=M/a\to\infty$.
Ked07 at modulus one gives $\pi(3x)-\pi(x)=\int_x^{3x}du/\log u+O(x/\log^2x)$.
The error is $O(1/\log x)$ relative to the main term, so a fixed positive lower proportion supplies two primes eventually.
The open left endpoint in this subtraction only weakens the lower bound.
Taking $a=q$ proves the full interval exclusion and the stated coverage versions, also along a putative subsequence of successes.
The coverage hypothesis concerns the observed multiples and the specified congruence at the tested index.
A spacing of $2s+2$ permits deleting every multiple of any $a\ge2s+2$, even with a vanishing fraction of omissions when $a$ grows.

### Fixed precision and the quotient estimate

The hypotheses of C1006 v2 (1)–(2) hold for every fixed $\rho<v_0<v_1<1$.
I checked the omitted-index argument through the matching step.
Each block of $4s+2$ positions contains $2s+1$ consecutive observations, since a hole in the first $2s+1$ leaves the following $2s+1$ free.
The first relation of order $k\le s$ has coefficient length $e^{O(\Lambda)}$ by the minor expansion.
After trimming $a$ initial zeros, $a+k\le s$ and the start is at most $M+3s+1$.
Every later hole uses $k$ preceding observations inside the retained interval, since the first $s+1$ positions are observed and holes are at least $2s+2$ apart.
The node recurrence propagates the initial residual with loss $e^{O(\Lambda)}$, and the last relation coefficient clears all filled denominators.
The resulting integral residual has modulus below one.
The initial and final integer squares fit the observed blocks and their start indices differ by at least $M$ eventually.
The primitive determinant gives integral continuation, and backward extraction costs at most $v_0^{-M}e^{O(\Lambda)}$.
Thus $\rho<v_0$ restores the earlier observations too, since the discarded nodes cost at most $s v_1^M$ there.
The zero relation order gives the zero sequence.
For $s=0$ the errors alone force zero observations.

This supplies (8) with $t\le s=o(d)$ and $p_j(B)=S_j$ on $J$.
For $t>0$, $M/t$ dominates $\log(2M)$, so $2t^2e^{-c_0 M/t}=o(1)$.
For $t=0$ all nodes have modulus below one and both measures vanish.
Thus $m(B)=o(1)$ for either case.

For a genuine sublist, $\sigma\le m(F)$ and deleting the selected occurrences leaves a polynomial $A$ even if conjugate pairs are split.
Zero padding contributes no selected factor.
The hypotheses for C1004 v5 (5) hold with multiplicity one, unit endpoints and degree $d$.
The discriminant bound on the reflected moments at radius $1-1/d$ costs $O(d\log d)$ in the weighted square sum.
Cauchy–Schwarz costs a further factor $\sqrt{\log d}$ after the square root, giving $\log\|P\|_\infty\ll\sqrt d\log(2d)$ independently of the differential equation in that Claim.

Reality of $Q$ gives $|P|\le2|Q|$ on the circle, so $V=\log 2+L_F-L_P$ is nonnegative almost everywhere for both choices.
Its mean is $\log 2+m(F)-\mu=O(1)$.
At $u=1-d^{-1/2}$ the Poisson kernel has maximum $O(\sqrt d)$, giving the required upper bound on the mean of $L_F$ at each center of modulus $u$.
For $w=x/\max(1,|x|)^2$ the factor contributes $\log^+|x|+\log|1-uwz|$ to that mean.
For $|w|=1$ the radial logarithm series converges in boundary $L^2$ by square summability of $1/j$, which justifies this average.
The removed factors contribute at least $t\log(1-u)$.
The squared modulus identity in the candidate then costs at most $-(d-t)\log u/2=O(\sqrt d)$ in passing back to $L_A$, proving (9).

### Resultant and uniformity

Each irreducible factor of $B$ can be made monic integral because the leading coefficient is a sign.
Its multiplicative measure is at most $e^{m(B)}$ and zero is excluded by the constant term.
Smy71 applies uniformly below its fixed threshold except for the root one, whose factor reverses with sign $-1$.
Thus $R_tB=\pm B$ with repetitions.
At every root $\beta$ of $B$ the two coefficient errors for $B_v$ and $R_t B_v$ cost at most $e^{-E}\max(1,|\beta|)^t$ each.
Reversal at length $d-t$ preserves the circle supremum even for complex $A$, since inversion permutes the circle.
The maximum modulus bound inside and its reversal outside give the factor $\max(1,|\beta|)^{d-t}$.
The summand identity uses both products with these lengths, and the choice $F=P$ needs just the first.
The integer resultant is nonzero since $t<d$ and $P$ is irreducible.
Its product counts all $t$ occurrences, and the unit leading coefficient leaves exactly $d\,m(B)$ as the total radial cost in (10).

At fixed precision $\log 2+\log\|A\|_\infty=o(d)$, $d\,m(B)=o(d)$ and $E\ge c_0\delta d$.
Even $t=1$ is impossible eventually, and the same comparison holds uniformly for all $t\ge1$.
Thus $B=1$ and the observed integers vanish.
Choosing each fixed $v_1>\rho$ below one in turn gives the limsup in (2).
For the unpadded $P$ every modulus is at least $e^{-\mu}\to1$, forcing eventual emptiness.
The claim for a real summand allows small and zero parameters.

### The weak bound and the accurate run

For (5), $r=\lceil40\Lambda\rceil=o(M)$, $s<r$ eventually and $\Lambda\ge\log(2M)$.
The empty list gives $S_j=0$ on $I$ and $B=1$ directly.
In every nonzero determinant term the chosen node columns use distinct occurrences since equal nonzero nodes give proportional columns and zero nodes give zero columns.
Their growth costs at most $e^{3M\sigma}$ in total, and each error column costs at most $\sqrt{b/r}\,e^{-2}\le e^{-2}$.
For $b\le r$ the logarithm in (12) is bounded by
\[
  3M\sigma+\log(s+1)+\tfrac52s\log(2M)-2(b-s)_+
       \le 7\Lambda-2(b-s)_+ .
\]
This is negative at $b=r$.
The rectangular matrix has $2M-r+2$ rows, the last entry occurs at $3M$, and all maximal minors vanish.
Trimming its rational relation to positions $a,\ldots,a+k$ gives agreement on $[M+a,3M-r+1+a+k]$.
This lies in $I$ and contains $[M+r,3M-r]$ even for $k=0$, when the extension is zero.

The minimal bilateral recurrence has $b\le k<r$ and nonzero constant term.
For $b>0$, any dependence in $H_l$ would give $b$ consecutive zeros of a combination of the first $b$ shifts.
Propagation in both directions contradicts minimality.
The accurate run may start at either allowed extreme.
It contains $H_n$ through $n+2b-2$, and the whole run is inside the agreement interval.
If $b>s$, a necessary error column improves (12) by the factor $e^2\sqrt r e^{-CZ}$.
Since $\log r=O(\Lambda)$ and $Z\ge\Lambda$, the nonzero integer determinant would have modulus below one for sufficiently large fixed $C$.
Thus $b\le s$.

### Integer shifts and the separating circle

For $l=M+r$, the last required index of the later square is $2M+r+2b-2\le3M-r$ eventually, already for $b<r$.
The matrix relation $H_{l+M}=H_lT^M$ shifts columns in the asserted direction.
Triangularization counts all characteristic roots with multiplicity even if some powers coincide.
Every mixed determinant uses the same rows and columns taken from the two allowed blocks.
Summing at most $2^b$ bounds from (12) gives $\log\|D_M\|_1=O(\Lambda)$ even with just $b<r$.

For primitive $a_0 f$ the multiplication determinant modulo $W^M-X$ is the powered polynomial up to sign over characteristic zero.
At every prime the reduced multiplier is nonzero and has only roots algebraic over the constant field.
None satisfies $W^M=X$ for transcendental $X$, so multiplication remains invertible over the rational function field even in characteristic dividing $M$.
This gives primitivity, hence $a_0^M\mid\det H_l$.
The root formula includes $M\log a_0$ and gives $M m(a_0f)\le m(D_M)\le O(\Lambda)$.
First $a_0=1$, then $|f(0)|=1$ by integrality and nonvanishing.
A block of $b$ consecutive integers propagates integrally both ways.
The balanced logarithmic masses give (13) with an absolute constant $L$.
For $b=0$ the minimal polynomial is one and the sequence vanishes.
The weak bound alone supports this argument through (13) with $b<r$.

Choose $D$, then $H\ge\max(2D,2L+2)$ and finally $C$ as in the candidate.
With $x=HZ/M=o(1)$ the radial interval has length $e^{-x}-e^{-2x}\ge x/2$ eventually.
The excluded intervals have total length at most $s/(2(s+1))$ times this length.
The distance from every node on the chosen circle is at least $x/(8(s+1))$, and each root of $f$ lies outside by at least $e^{-x/2}-e^{-x}\ge x/4$.
Since $b\le s$, the logarithmic loss from $1/(fG)$ is $O((b+s)\log(2M))=O(\Lambda)$.

The recurrence cancels every negative power in $fL_n$ at infinity.
The numerator of the difference over $fG$ uses only the first $b+s$ errors, ending at most at $n+2r-1$.
Multiplication costs at most $(b+s)\|f\|_1\|G\|_1=e^{O(\Lambda)}$ for $s\ge1$.
Inside the chosen circle $L_j$ is regular.
The term $z^{n-j}L_j$ cannot contribute in degree $n-j-1$, so $L_n$ contributes $-U_j$ there.
The exterior fractions contribute $-y_i^j$ and the interior fractions have only negative powers.
Extraction costs at most $v^{1-n}\le e^{6HZ}$ since $n\le3M$.
This gives (14) through $t+b\le2s<n$, with $U_0=t$ by integrality.
The choice of $C$ absorbs this loss and the absolute $O(\Lambda)$ term uniformly for $Z\ge\Lambda$.

### Multiplicities, relative error and both ends

Differentiating the formal exponential gives $jw_j=-\sum_{i=1}^jU_iw_{j-i}$, and $(j-1)!$ clears all earlier denominators.
Through degree $t+b$ the logarithm of $W/B_v$ has length at most $2s e^{-(4D+40)Z}$.
Exponentiation and multiplication by $B_v$ cost at most twice this bound times $2^t e^\sigma$ eventually.
The resulting $e^{-(3D+20)Z}$ bound beats $1/(t+b)!$ since $\log((t+b)!)\le2Z$.
Thus the next $b$ coefficients after degree $t$ vanish exactly.
The coefficient of degree $t$ survives because $v^t\ge e^{-2HZt/M}=e^{-o(Z)}$.

Clearing $B$ and $R_bf$ gives a numerator of degree at most $t+b$ vanishing through that degree.
The rational identity follows, including the zero sequence case.
A parameter $x\ne0$ of multiplicity $m_x$ gives a pole at $1/x$ with nonzero residue $-m_x/x$.
Consequently $R_tB$ divides $f^t$ over the rationals for $t>0$, allowing every multiplicity.
Both factors are monic, so the content formula over $\mathbb Z$ makes them integral, with constant terms dividing $f(0)^t$.
At $t=0$ the comparator is one.

In the monic interpolation a root of modulus at least four would require $2^{-t}\le e^{-(3D+20)Z}$.
For smaller moduli the factor $4^t$ is absorbed since $t=o(Z)$.
This places each root within $e^{-DZ/t}$ of a selected node when $t>0$.
Small circles around the distinct roots at each interpolation parameter avoid the other components and admit strict Rouché comparison for nearby parameters.
All counts with multiplicity exhaust the degree, so each component retains its count, also for touching disks.
A chain of at most $t$ disks gives diameter at most $2t e^{-DZ/t}$.
The Lipschitz bound for $\log^+$ on moduli gives error at most $2t^2e^{-DZ/t}\le M^{-4}$ by $Z/t\ge\log(2M)$ and $D\ge10$.
Discarded nodes contribute zero, which also handles $t=0$.

To check the endpoints I used the coefficient norm modulo $z^{3M+1}$.
There are at most $(3M+1)^t$ exponent vectors, each costing at most $e^{3M\sigma}$, so $\|1/B_v\|_1\le e^{5\Lambda}$ in this ring.
The relative error $(B-B_v)/B_v$ has zero constant term and norm at most $e^{-(3D+15)Z}$.
Its logarithmic correction costs at most twice that, and the Euler derivative costs at most $3M$.
Thus on all of $I$, including $M$ and $3M$, the integer difference has bound
\[
   |p_j(B)-S_j|\le 6M e^{-(3D+15)Z}+s e^{-HZ}+e^{-2}/\sqrt r<1
\]
eventually.
This proves (11) without extending the initial agreement past its justified interval by recurrence alone.

At $Z=\Lambda$ the comparator yields (3)–(4) and the full interval exclusion.
For genuine sublists at $Z=\Lambda+\sqrt d\log(2d)$, (9) gives $\log 2+\log\|A\|_\infty\le C_\delta Z$ and $d\,m(B)\le Z/\delta+o(1)$.
Here $M\asymp d$ with the specified $\delta$, so this $Z$ is still $o(M)$.
Choosing $D\ge\max(10,K)$ strictly above $C_\delta+1/\delta+1$ makes the upper bound in (10) negative for every $t\ge1$.
Thus $B=1$ and every modulus is at most $v\le e^{-KZ/M}$, proving (6).
This bound tends to one and gives no fixed separation from the unit circle.

### Exact degree-ten control

I obtained $L(1)=-1$ and $16^{10}L(19/16)=330753263801$ by integer evaluation.
The unique exterior root in MRW08 is therefore positive with $1<\tau<19/16$.
Theorem 1 excludes a smaller positive measure through degree ten.
I also checked the equality obstruction in the review of C904 v5.
Putting $w=z+z^{-1}$ gives
\[
  z^{-5}L(z)=w^5+w^4-5w^3-5w^2+4w+3 .
\]
Modulo two this quintic has no root and has remainder $w$ modulo $w^2+w+1$, so it is irreducible.
Thus five divides the degree of $\tau$ since $\tau+\tau^{-1}$ has degree five.
An equal measure below degree ten would give an irreducible positive measure factor attaining the same value by minimality.
It is monic up to sign, and Smy71 forces reciprocal degree $2h\le8$ since $19/16$ lies below the cubic threshold.
Its exterior product up to sign equals $\tau$ by conjugate pairing.
The splitting field degree divides $2^h h!$ by the action on inverse pairs, contradicting divisibility by five.
This checks strictness separately from the numerical ceiling.

The single disk factor $G=1-\tau z$ gives $g=-\tau$ and $(G-gR_1G)/(1-g^2)=1$ in C980 v2.
The remaining circle factor $C_0$ is real reciprocal of degree eight with constant one.
The minimum is attained by $Q_0=C_0(1-\lambda z)$ with $\lambda=\cosh(\log\tau)$.
Adding its reversal gives $C_0(1-2\lambda z+z^2)=L$.
The function $(x+x^{-1})/2$ increases for $x>1$ and takes the value $617/608$ at $19/16$.
I found $6\cdot608^9-5\cdot617^9=3327132162521140061935283>0$.
Hence every $\lambda^j$ for $3\le j\le9$ lies between one and $6/5$ and rounds to one.

Exact coefficient recursion from $L\sum_{j\ge1}p_j(L)z^j=-\theta L$ gives $(-1,1,2,1,4,4,6,1,2)$ through index nine.
In particular $p_9(L)=2$.
For the separate comparator $1+z$, the sums are $(-1)^j$, the coefficient difference starts at $q=3$ with $c=-1$, and $\Delta_3=\Delta_9=3$.
Thus $\Delta_9$ vanishes modulo three and fails modulo nine, exactly the distinction at $p=q=3$.

### Evidence and limits

I found the local source evidence sufficient for the uses identified below.
I accepted the cited established statements at the recorded editions and checked their hypotheses and conventions against the proof.
I did not re-audit the original source proofs or rerun the MRW08 enumeration.
Ked07 supplies an asymptotic with no effective threshold here.
Mas12 identifies the finite coefficient identity, and formal differentiation supplies the extension used here.
JT26 supplies the resultant convention.

I checked the cited Claim decisions and the relevant prior review passages after my initial mathematical checks.
I used the established Gram and comparison estimates at their stated scopes without a new full-chain audit of their antecedents.
The earlier digest in R2968 matches the pre-assessment body of C1004 v2 with the former entry bound in the row-sum sentence.
The current factor $b$ in that row sum agrees with the cofactor check in R2968 and R2972.
I checked the primitive powering and formal factorization directly, and neither uses that estimate.

The common objective ranges over all nonzero integer polynomials with no degree or coefficient bound.
Small measure of a real summand controls $\sigma$ and leaves simultaneous approximation unproved.
The weak bound alone leaves the required multiplicities unresolved.
The powered comparison concerns $p_{hj}(P)$ and assumes no compatibility of powering with a summand decomposition.
These exclusions and the finite example supply neither a uniform gap nor a construction of arbitrarily small positive measures.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1006 v3 statement](../../claims/Yin_C_G1006_v3.md#statement) | I checked the total measure, tails, list budget, both error hypotheses and all conclusions (1)–(6). |
| [Finding](#finding) | [Uses of recovery](../../claims/Yin_C_G1006_v3.md#origin) | I distinguished the two mathematical uses of the same recovery input. |
| [Finding](#finding) | [First difference](../../claims/Yin_C_G1006_v3.md#comparison) | I checked powering, the finite and archimedean costs, (7), the sign and the derivative estimate. |
| [Finding](#finding) | [Prime multiples](../../claims/Yin_C_G1006_v3.md#primes) | I checked the full prime power, distinct prime product, coverage quantifier and omissions. |
| [Finding](#finding) | [Fixed precision](../../claims/Yin_C_G1006_v3.md#fixed) | I checked (8) for all permitted lists and omitted indices. |
| [Finding](#finding) | [Quotient](../../claims/Yin_C_G1006_v3.md#sublist) | I checked multiplicity, reflection, Poisson averaging and the uniform bound (9). |
| [Finding](#finding) | [Resultant](../../claims/Yin_C_G1006_v3.md#resultant) | I checked reversal, root evaluation, the integer lower bound in (10) and the limiting radii. |
| [Finding](#finding) | [Weak errors](../../claims/Yin_C_G1006_v3.md#rank) | I checked (12), rational extension, the two trimmed endpoints and the accurate square. |
| [Finding](#finding) | [Separated squares](../../claims/Yin_C_G1006_v3.md#shift) | I checked all mixed columns, primitive powering, integrality and the range of (13). |
| [Finding](#finding) | [Moving circle](../../claims/Yin_C_G1006_v3.md#backward) | I checked both radial separations, the numerator window and the extraction loss in (14). |
| [Finding](#finding) | [Integral recovery](../../claims/Yin_C_G1006_v3.md#integer) | I checked the factorial cutoff, rational identity, matching, relative error, (11) and both choices of precision. |
| [Finding](#finding) | [Finite controls](../../claims/Yin_C_G1006_v3.md#example) | I checked strictness, the minimizing summand, exact rounding and both congruence moduli. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1006_v3.md#limits) | I checked the remaining approximation, coverage, powering and weak recurrence restrictions. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the conclusions with the unrestricted question for scope only. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the minimum over all lower degrees, reciprocity and the relative norm argument. |
| [Finding](#finding) | [C933 v178 powers](../../claims/Yin_C_G0933_v178.md#inputs) | I checked distinct images, field equality and the measure after varying powers. |
| [Finding](#finding) | [C993 v2 (1) and (3)](../../claims/Yin_C_G0993_v2.md#statement) | I checked the Gram normalization and the first difference bound for an integral comparator. |
| [Finding](#finding) | [C993 v2 finite places](../../claims/Yin_C_G0993_v2.md#resultant) | I checked coprimality, zero finite height and the signed resultant term over the rationals. |
| [Finding](#finding) | [C993 v2 Taylor energy](../../claims/Yin_C_G0993_v2.md#transfer) | I checked the comparison at the first differing index with zero lower Taylor energy. |
| [Finding](#finding) | [C933 v186 (1)](../../claims/Yin_C_G0933_v186.md#statement) | I checked the hypotheses and lower Gram scale used through C993 v2. |
| [Finding](#finding) | [C933 v192 (2)](../../claims/Yin_C_G0933_v192.md#statement) | I checked the empty families and unit auxiliaries in the lower bound used through C993 v2. |
| [Finding](#finding) | [C933 v192 (7)](../../claims/Yin_C_G0933_v192.md#pair) | I checked the degree requirement and energy comparison for the coprime pair. |
| [Finding](#finding) | [C933 v192 (9)](../../claims/Yin_C_G0933_v192.md#taylor) | I checked the cutoff, distinct interior depths and resultant sign in the comparison. |
| [Finding](#finding) | [C1007 v1 conventions](../../claims/Yin_C_G1007_v1.md#statement) | I checked the rational degree and the normalized positive logarithmic integral. |
| [Finding](#finding) | [C1007 v1 (2)](../../claims/Yin_C_G1007_v1.md#derivative) | I checked the boundary tail and its integration at the degree scale. |
| [Finding](#finding) | [C1004 v2 (5)](../../claims/Yin_C_G1004_v2.md#classes) | I checked integral formal factorization and the change to the negative logarithmic derivative. |
| [Finding](#finding) | [C1004 v2 powering](../../claims/Yin_C_G1004_v2.md#shift) | I checked the multiplication determinant at every prime for the primitive polynomial. |
| [Finding](#finding) | [C1006 v2 (1)–(2)](../../claims/Yin_C_G1006_v2.md#statement) | I checked the precise recovery hypotheses, radii, observations and measure error. |
| [Finding](#finding) | [C1006 v2 minors](../../claims/Yin_C_G1006_v2.md#minors) | I checked the observed block and expansion into individual node columns and errors. |
| [Finding](#finding) | [C1006 v2 omissions](../../claims/Yin_C_G1006_v2.md#holes) | I checked propagation, the common denominator and extension through missing positions. |
| [Finding](#finding) | [C1006 v2 (9)–(10)](../../claims/Yin_C_G1006_v2.md#powers) | I checked bilateral minimality and the measure cost of the powered roots. |
| [Finding](#finding) | [C1006 v2 Laurent identity](../../claims/Yin_C_G1006_v2.md#circle) | I checked the shift direction, signs, extraction index and earlier observations. |
| [Finding](#finding) | [C1006 v2 multiplicities](../../claims/Yin_C_G1006_v2.md#multiplicity) | I checked coefficient vanishing, the rational identity and monic divisibility. |
| [Finding](#finding) | [C1006 v2 matching](../../claims/Yin_C_G1006_v2.md#matching) | I checked interpolation, component counts and the Lipschitz estimate with multiplicity. |
| [Finding](#finding) | [C1004 v5 (5)](../../claims/Yin_C_G1004_v5.md#statement) | I checked that the circle estimate uses only the polynomial hypotheses. |
| [Finding](#finding) | [C1004 v5 circle bound](../../claims/Yin_C_G1004_v5.md#moments) | I checked the single squarefree layer, reflected distances and the discriminant estimate. |
| [Finding](#finding) | [C933 v177 Poisson mean](../../claims/Yin_C_G0933_v177.md#upper) | I checked the linear factor expansion including roots on the circle. |
| [Finding](#finding) | [C904 v5 degree ten](../../claims/Yin_C_G0904_v5.md#finite) | I checked the record used for the finite control. |
| [Finding](#finding) | [C904 v5 evaluation](../../claims/Yin_C_G0904_v5.md#record) | I checked the exact polynomial and both endpoint values. |
| [Finding](#finding) | [C980 v2 minimum](../../claims/Yin_C_G0980_v2.md#minimum) | I checked the real reciprocal input and the multiplicative normalization. |
| [Finding](#finding) | [C980 v2 (2)–(3)](../../claims/Yin_C_G0980_v2.md#bound) | I checked the stable factor transform and the lower bound for the minimum. |
| [Finding](#finding) | [C980 v2 (4)](../../claims/Yin_C_G0980_v2.md#equality) | I checked the disk factor, sign and reversal in the minimizing summand. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked arXiv v1, Section 1, for normalized arclength, natural logarithms, the leading term and boundary zeros. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR centered formula (1.2) with the nonzero center value after removing the initial monomial. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked Spring 2007, Theorem 4, page 3, at modulus one with error exponent two. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 and the exceptions zero and one. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the Section 2 convention in arXiv v1 for the leading factor and repeated roots. |
| [Finding](#finding) | [Mas12](../literature/Mas12/readme.md#newton-identity-selected-attribution) | I checked the attribution of the finite Newton identity in Problem 7(a), page 2. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 on primitive products over the integers and its monic factor consequence. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked Corollary 7.44 on page 83 for strict comparison on small circles with multiplicities. |
| [Finding](#finding) | [MRW08](../literature/MRW08/Yin_U001.md#degree) | I checked the November 2007 manuscript evidence for the unique exterior root and the strict inequalities in Theorem 1 on pages 2–3. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the finding on strict decrease and degree preservation in C933 v35. |
| [Finding](#finding) | [R2303](Yin_R_G2303_v1.md#finding) | I compared the field and power normalization in C933 v178. |
| [Finding](#finding) | [R2835](Yin_R_G2835_v1.md#finding) | I compared the first difference argument in C993 v2, including constant comparators. |
| [Finding](#finding) | [R2309](Yin_R_G2309_v1.md#finding) | I compared the determinant length and growth in C933 v186. |
| [Finding](#finding) | [R2323](Yin_R_G2323_v1.md#finding) | I compared the pair and Taylor estimates in C933 v192 at the signed resultant term. |
| [Finding](#finding) | [R2983](Yin_R_G2983_v1.md#finding) | I compared the four groups and boundary estimate in C1007 v1. |
| [Finding](#finding) | [R2968](Yin_R_G2968_v1.md#finding) | I compared the primitive determinant, coefficient recursion and historical row bound in C1004 v2. |
| [Finding](#finding) | [R2984](Yin_R_G2984_v1.md#finding) | I compared the review of C1006 v2 through its interval recovery and matching argument. |
| [Finding](#finding) | [R2972](Yin_R_G2972_v1.md#finding) | I compared the layer estimate in C1004 v5 and the check of the earlier row sum. |
| [Finding](#finding) | [R2302](Yin_R_G2302_v1.md#finding) | I compared the boundary logarithm and Poisson extension in C933 v177. |
| [Finding](#finding) | [R562 v1291](Yin_R_G0562_v1291.md#finding) | I checked the lower-degree equality obstruction used for C904 v5. |
| [Finding](#finding) | [R2683](Yin_R_G2683_v1.md#finding) | I compared the equality construction and the sign in C980 v2. |
