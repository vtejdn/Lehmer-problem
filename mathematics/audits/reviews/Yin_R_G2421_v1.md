---
author: Yin
---

# Independent review of lower powers recovered from one fixed input

## Finding

I found no mathematical gap in (1)–(6) or the full prime power conclusion of [C345 v1016](../../claims/Yin_C_G0345_v1016.md#statement) within the input scopes below.
The distribution holds for every nonzero algebraic input, and the examples attain both bounds for each fixed pair $q,h$.
The two applications give necessary bounds on separate targets of hypothetical shrinking strict records.
They force neither detection at a prescribed target nor a contradiction on an arbitrary sequence.
This review makes no Claim or Task decision.

I completed this review at 2026-12-27T23:26 UTC as a delegated Codex reviewer for Sheng Yin (Yin), the human record author.
I worked in a fresh isolated context and took no part in proof development or repair.
I checked the entire 12,345-byte working file `mathematics/claims/Yin_C_G0345_v1016.md` at SHA-256 `5F23199F99B1933D636E13C4D6FD401C2666D2F288931FEAAE840F4101662D4B`.
I received the fixed input, original question and requested scope without proposer discussion or defenses.
I formed my initial findings from the candidate and the mathematical passages of its inputs with assessment histories withheld.
I then checked the relevant decisions, earlier findings and local source evidence.

### Maps and signed relations

A map exists precisely when $\alpha^j\in\mathbb Q(x)$, since the power basis then supplies a polynomial.
Missing maps give $n_j=+\infty$ and contribute to neither set in (1).
Every finite minimum is attained by well ordering, including degree zero for a rational target.
For a minimizing map the adjusted degree divided by $q$ is at most $n_j+j/q$, strictly below $D/h$ whenever $n_j\le D/h-1$.
This also covers $D=1$ and negative cutoffs, when the lower set is empty.

For a signed list with sum $qb$, every factor in $F$ is defined and nonzero at $x$, and $x^{-b}\alpha^{qb}=1$ for either sign of $b$.
In $F^q$ the monomial equals the product of the signed corrections $Z^{-\epsilon_i j_i}$.
A reduced pair stays coprime under powers, inversion swaps its entries and cancellation in a product can only lower the degree.
Thus $\deg F\le\sum_i e_{j_i}<rD/h\le D$, even with repetitions and $r=h$.
The numerator minus denominator vanishes at $x$ and hence identically.
Taking orders gives $\sum_i\epsilon_i\operatorname{ord}_0 R_{j_i}=b$, proving (4) in $\mathbb Z$.

Two choices at one index with opposite signs give $b=0$ and identical witnesses.
The adjusted function for $Z/R_j$ at $q-j$ is the reciprocal of the original one, so uniqueness gives $u_{q-j}=-u_j$.
Each $u_j$ reduces to $j$, excluding zero and collisions between distinct indices.
A self-opposite index would force $u_j=0$, excluding $q/2$ even for $q=2$.

### Counting, equality and sharpness

With $k=\lfloor h/2\rfloor$, equal residues of two sums in $kS$ give an instance of (4) of length at most $2k$ after deleting zeros.
Two empty sums agree directly.
The increasing chain in each addition supplies at least $2s$ new elements, so $|kS|\ge 2ks+1$.
For odd $h$ the extra $s$ sums have pairwise distinct residues by translation.
A collision with $kS$ would lift using at most $k+1+k=h$ terms and contradict strict increase beyond its maximum.
Thus $hs\le q-1$ for both parities, including $h=2,3$ and $s=0$.

For $D\ge4$ a dependence in (3) gives $A(x)=\alpha^j B(x)$ with degrees at most $t<D$.
A zero evaluation on either side would force both polynomials to vanish identically.
Hence $n_j\le t\le D/4-1$, even for $t=0$.
The complement has size at least $q-1-2\lfloor(q-1)/4\rfloor\ge\lceil(q-1)/2\rceil$ regardless of field equality.

Under $hs=q-1$, $s>0$ and $h\ge4$, the count for the applicable parity forces $|kS|=2ks+1$.
Since $k\ge2$, any excess for $S+S$ would survive every subsequent addition.
After translation the two extreme copies of $T$ meet only at $B$ and exhaust $T+T$.
If $t<B$ in $T$ and $t+a>B$, then $t+a-B$ would belong to $T$ strictly between zero and $a$.
Thus adding $a$ from every starting point below $B$ stays in $T$ until reaching $B$.
Starting at zero gives all multiples through $B$, and every other starting point is congruent to $B$ modulo $a$.
Symmetry centers the progression, and coverage of all residues by multiples of $a$ forces $\gcd(a,q)=1$.
For $2\le i\le s$ the signed triple gives a monomial exponent $-(j_{i-1}+j_1-j_i)/q$.
Summing these exponents gives $-(ij_1-j_i)/q$, including zero for the initial witness.
The opposite witness is $Z/R_{j_i}$.
This determination concerns the witnesses satisfying the strict adjusted bound.

For $D=qb-1$, Gauss's lemma makes a rational factorization of the monic $Z^D-2$ a product of monic integral factors after normalization.
Modulo two both positive degree factors would be powers of $Z$, forcing four to divide the constant term.
The identity $x^b=2\alpha$ gives equality of the two fields.
The displayed maps take values $\alpha^i$ and $x/\alpha^i$, with degrees $bi$ and $bi-1$.
The inequality $b(q-hi)\ge h+2$ implies $hbi\le D-h$, and $2i<q$ separates the two ranges.
They saturate both bounds, also when the floor is zero, with unbounded $D$ as $b$ increases.
The roots of $Z^D-2$ all have modulus $2^{1/D}$, giving total measure $\log 2$.

### The cost at a conjugate target

Bounded degree and measure at most $\log 2$ bound each coefficient by twice the corresponding binomial coefficient, so shrinking positive records force $d\to\infty$.
A zero root or a proper factorization would give a lower degree positive competitor of measure at most $\mu$.
For any root $\alpha$ and any $s\ge1$, let $L=\mathbb Q(\alpha^s)$ and $\gamma=\mathrm N_{\mathbb Q(\alpha)/L}\alpha$.
All extensions of each embedding of $L$ agree in modulus on $\alpha$.
The root formula for these algebraic integers gives $\mu=[L:\mathbb Q(\gamma)]m(P_\gamma)$ for the minimal polynomial of $\gamma$.
A proper subfield would again contradict strict decrease, even at equality of measures.
Thus $D=d$ for every $q$, and the prescribed maps exist with irrational targets for sufficiently small $\mu$.

For a map to any conjugate of $\alpha^j$, evaluation kills $V^d P_j(U/V)$ and division by positive content preserves that zero.
Monic division gives $P_q\mid T$ for the primitive part $T$.
Conversely a pole would leave $U(x)^d\ne0$, so divisibility gives exactly the return condition of C345 v1010.
The quotient deletes one copy and keeps any further multiplicity.
The minimum in that comparison is for the prescribed value $\alpha^j$, and its cost infimum ranges over all returns.

For every $q\ge2$, $j\in E_q$ and $d\ge8$, (1) gives $n_j>d/4-1\ge d/8$.
At $q\mu\ge C_0\log(2d)$, including equality, the lower comparison with absolute $c>0$ yields
$$
 \frac{m(T/P_q)}d\ge b_{q,j}^*
 \ge c(1+n_j q\mu/d)-1\ge c q\mu/8-1.
$$
Since $q\mu$ diverges uniformly in this range, the last expression is at least $c q\mu/16$ for all sufficiently large $d$.
This proves (5) with no attainment assumption on the infimum and no coupling of the maps across targets.

### Translated columns and products

Fix a shrinking sequence with $q\mu=O(\log d)$ and integers $l\to\infty$, $l=o(d)$.
For fixed $A>1$, $n=\lceil Al\rceil\le\lfloor d/4\rfloor-1$ eventually.
For every $j\in E_q$, the $K=2(n+1)$ exponents in $S_n=\{iq,iq+j:0\le i\le n\}$ are distinct and their powers are independent by restriction of (3).
This replaces the sole use of the length condition $n\Omega\le cL_*$ in obtaining the rank needed for the translated columns.
The determinant proof starts at that rank and uses the original monic irreducible $P$.

The power basis coordinates have rational rank $K$, preserved by the invertible Vandermonde matrix of all embeddings.
Fix one nonzero integral minor $D_0$ of order $K$ for this target before choosing primes or tests.
The norm over the splitting field is a nonzero rational integer.
Averaging over its Galois group makes each selected row visit every conjugate equally often.
Factoring the absolute norm and bounding the original row norms by $\sqrt K\max(1,|\alpha_i|)^{nq+j}$ gives
$$
 K^{-1}\sum_p(\log p)\mathbb E_\sigma v_p(\sigma D_0)
 \le H=\tfrac12\log K+(nq+j)\mu/d .
$$

At each prime fix the test independently and use its highest exponent $j_0$ with unit coefficient.
The $n-l+1$ translates by $iq$ for $0\le i\le n-l$ stay in $S_n$ and have distinct pivots $iq+j_0$.
Replacing those columns simultaneously is triangular after reduction with invertible diagonal, also when $j_0=0$ or higher coefficients reduce to zero.
Thus the determinant valuation is unchanged.
The fraction of untouched columns is $\tau=1/2+l/(2(n+1))$.
If a fraction $u$ of the selected rows have test valuation at least $t$, each determinant term pairs at least $K(u-\tau)_+$ such rows with replaced columns.
Integrating the count to a finite cutoff bounds each term's valuation below by integrality of all monomial factors.
The ultrametric inequality passes the bound to the determinant.
The expected fraction $u$ equals the fraction $f_p(t)$ over all roots by transitivity.
Convexity, averaging with the test fixed and increasing the cutoffs and finite sets of primes give
$$
 \sum_p(\log p)\int_0^\infty(f_p(t)-\tau)_+\,dt\le H,
$$
where $v_p(p)=1$.

A maximizing nonzero residue test has an integral lift on the same support with a unit coefficient.
Multiplication by this lift modulo $P$ has reduced nullity $d\Delta_p$ by the polynomial gcd, including multiplicities.
For reduced rank $r$, invertible row operations over $\mathbb Z_p$ give $d-r$ rows divisible by $p$.
Every minor of order $a$ is divisible by $p^{(a-r)_+}$, a property preserved by the integral inverse operations.
Dividing the exterior power by this factor gives an integral matrix, so any product of $a$ indexed eigenvalues has valuation at least $(a-r)_+$.
Taking the $a$ evaluations of depth below one gives a capped sum at least $d-a+(a-r)_+\ge d-r$, also for $a=0$.
Hence $\int_0^1 f_p(t)\,dt\ge\Delta_p$ and convexity bounds $\sum_p(\log p)(\Delta_p-\tau)_+$ by $H$.

For $l\le\sqrt d$, $l\log d/d\le\log d/\sqrt d$, and otherwise $(l\log d)/(d\log l)\le2l/d$.
Thus $(nq+j)\mu/d=o(\log l)$ uniformly in $j$, and $\log K=\log l+O_A(1)$.
For fixed $1/2<\delta\le1$ take $A>1/(2\delta-1)$.
Then $\delta-\tau$ has positive limit, giving a finite prime product eventually and
$$
 \limsup\ \sup_{j\in E_q}
 \frac{\sum_{\Delta_p\ge\delta}\log p}{\log l}
 \le \frac{1}{2\delta-1-1/A}.
$$
For each $p^b$ exactly dividing an admissible $Q$, writing the integral test as $PF+p^bG$ gives depth at least $b$ at every root.
Its unit coefficient permits the same substitution, so $(1-\tau)\log Q\le H$, including $Q=1$.
This gives the analogous upper limit $1/(1-1/A)$ uniformly over the allowed moduli.
Taking $A$ arbitrarily large after these limits proves (6) and the exponent one for prime powers.
Each product concerns a single target, and the error for (6) allows dependence on the fixed $\delta$.

### Source evidence and review scope

I found the local source evidence sufficient for the uses above.
Hun74, Lemma III.6.11 and Theorem III.6.15, printed pages 162–165, apply over $\mathbb Z$ at two.
Den09 v1 §1 and Smy08 v2, pages 322–323, give the probability integral, root product and division by degree for height.
Che26c, Hexagon 2612.04014v1, Lemma 6.1 and §6.2 through (6.4), pages 14–15, supply the capped comparison and the original determinant method.
I checked the changes for simultaneous primes and arbitrary depths directly.

I matched the first 39,219 bytes of C345 v1010 and the first 11,077 bytes of C948 v5 against the respective SHA-256 digests in R2382 and R2418.
Each prefix ends immediately before the assessment history.
I used the accepted comparison in C345 v1010 at its reviewed scope and checked the application here.
R2418 covers the earlier length range, and the argument above verifies the extension here.
For (5) the Ope26u arithmetic Jacobian input retains statement and applicability evidence, with the external challenge comparison concerning the final theorem.
The Ser26 Witt inputs retain the reported external kernel checks and the assumed correspondence of the source and solution export.
I did not reopen external originals, reprove the full cost comparison, rerun external checks or perform formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0345_v1016.md#origin) | I checked the change from two inputs to one fixed input. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v1016.md#statement) | I checked the two degree thresholds, all algebraic inputs, the equality hypothesis and (3). |
| [Finding](#finding) | [Signed lifting](../../claims/Yin_C_G0345_v1016.md#lift) | I checked cancellation, the strict degree bound, (4), uniqueness and opposite classes. |
| [Finding](#finding) | [Counting](../../claims/Yin_C_G0345_v1016.md#count) | I checked the two parities, the floor in (1) and the complement used in (3). |
| [Finding](#finding) | [Equality and examples](../../claims/Yin_C_G0345_v1016.md#equality) | I checked the progression, the step modulo $q$, the witness formula and simultaneous sharpness. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0345_v1016.md#records) | I checked (5), (6) and the prime power bound with their separate quantifiers. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0345_v1016.md#limits) | I checked the scope of the targets and what remains unknown for shrinking records. |
| [Finding](#finding) | [C345 v1010 composition](../../claims/Yin_C_G0345_v1010.md#composition) | I checked the common target in the introductory comparison only. |
| [Finding](#finding) | [C345 v1010 statement](../../claims/Yin_C_G0345_v1010.md#statement) | I checked the return definition, the normalization of (2) and the threshold and extrema in (4). |
| [Finding](#finding) | [C345 v1010 images](../../claims/Yin_C_G0345_v1010.md#images) | I checked the common field, availability of maps and correspondence with divisibility. |
| [Finding](#finding) | [C345 v1010 comparison](../../claims/Yin_C_G0345_v1010.md#minimum) | I checked the use of the lower estimate for the infimum over all returns. |
| [Finding](#finding) | [C345 v1010 scope](../../claims/Yin_C_G0345_v1010.md#limits) | I checked the single deleted copy and the inherited source qualifications. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked bounded degree finiteness and the norm descent for every power. |
| [Finding](#finding) | [C948 v5 statement](../../claims/Yin_C_G0948_v5.md#statement) | I checked the supports, the two kinds of tests and the original length hypotheses. |
| [Finding](#finding) | [C948 v5 translates](../../claims/Yin_C_G0948_v5.md#shifts) | I checked the proof of (2) with the longer columns independent by (3) here. |
| [Finding](#finding) | [C948 v5 products](../../claims/Yin_C_G0948_v5.md#product) | I checked the two limiting arguments with fixed enlargement first. |
| [Finding](#finding) | [C948 v2 determinant](../../claims/Yin_C_G0948_v2.md#determinant) | I checked rank, the integral minor and the average over the splitting field. |
| [Finding](#finding) | [C948 v2 substitution](../../claims/Yin_C_G0948_v2.md#local) | I checked the reduced pivot and the valuation bound for a single set of translates. |
| [Finding](#finding) | [Hun74 Gauss lemma](../literature/Hun74/readme.md#primitive-products) | I checked primitive multiplication over the integers and passage to monic factors. |
| [Finding](#finding) | [Hun74 Eisenstein criterion](../literature/Hun74/readme.md#eisenstein) | I checked the criterion over the integers at the prime two. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked total measure with natural logarithms and the root formula. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked division by $d$ in the conjugate average. |
| [Finding](#finding) | [Che26c U001 multiplicity](../literature/Che26c/Yin_U001.md#multiplicity) | I checked the capped valuation sum with repeated residue factors. |
| [Finding](#finding) | [Che26c U001 columns](../literature/Che26c/Yin_U001.md#columns) | I checked the original determinant method and its scope at one prime. |
| [Finding](#finding) | [C345 v1010 decision](../../claims/Yin_C_G0345_v1010.md#decision-degree-and-cost-of-returns) | I checked the selection of (4) and its evidence. |
| [Finding](#finding) | [R2382](Yin_R_G2382_v1.md#finding) | I checked the reviewed revision, comparison, uniform cutoff and evidence limits. |
| [Finding](#finding) | [C948 v5 decision](../../claims/Yin_C_G0948_v5.md#decision-two-growing-rows) | I checked which proof and original length range were adopted. |
| [Finding](#finding) | [R2418](Yin_R_G2418_v1.md#finding) | I checked the reviewed revision and the scope of the determinant and product arguments. |
| [Finding](#finding) | [C345 v1009 limits](../../claims/Yin_C_G0345_v1009.md#limits) | I checked the inherited scope of the cost bound used in (5). |
| [Finding](#finding) | [Ope26u U001](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | I checked the recorded depth of evidence for the arithmetic Jacobian input. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#verification) | I checked the stated reliance on external checks and source correspondence for the Witt inputs. |
