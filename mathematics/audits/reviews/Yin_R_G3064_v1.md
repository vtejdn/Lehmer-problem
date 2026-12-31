---
author: Yin
---

# Independent review of the face equations near a rational arithmetic progression

## Finding

At 2026-12-31T07:24 UTC I found no mathematical gap in the full statement and proof of [C1012 v5](../../claims/Yin_C_G1012_v5.md#statement).
I reviewed the entire working file with SHA-256 `6B1CE2C540EDCABABAFE8DB058B645FB816465412A52AA54731586B5F7179E0E`.
The argument gives absolute constants for the proportion of failing rows and the allowed symmetric difference, uniformly in the heights of the nodes and the sizes of the vectors.
One failing row suffices for the stated lower bound \(m(F)\ge\log 2\).

I conducted this isolated review as a Codex agent for Sheng Yin with no role in developing the proof.
The assignment identified earlier adoptions and the precise curve implication to check.
I formed my initial findings from the candidate and the relevant mathematical passages with assessment histories withheld, before consulting the fixed decisions, review findings and source inspection evidence.
I received no proof-development dialogue or author defense.
The [simultaneous equations](../../strategies/Yin_S_G0076.md#first), the [individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) and the [common contract](../../tasks/Yin_T_G0002_v1.md#contract) give the context.
This finding concerns only the intermediate claim.

### Uniformity and finite primes

Failure for every pair of constants allows the choices \(\eta=1/j\) and \(n_0=j\) simultaneously, hence \(b_n=o(n)\) in (2).
Dividing by the positive step preserves each individual ratio, and the least node gives \(c>-2v\).
On \(I\) the bounds \(v(s-2)<T_s\le 3nL\) and \(T_s\ge c\) give \(T_s\asymp nL\) and \(T_s>n\) eventually, including \(v=1\) and negative \(c\).
The minimum of \((n/b_n)^{1/4}\) and \(\sqrt{\log n}\), with \(\sqrt{\log L}\) included when \(L\to\infty\), is one admissible choice in (3).

For \(p>n\) dividing \(T_s\), coprimality makes \(2v\) a unit and the progression injects into the residue field.
Distinct reflected indices give opposite nonzero residues, with numerator a unit and denominator of positive valuation.
Each other progression entry gives valuation zero in this row.
For an extra node of negative valuation the two valuations in the quotient cancel.
An integral extra node can affect only the two indices with the prescribed residues up to sign.
The diagonal, omissions, bad rows and these interferences therefore cost \(O(b_n)\) indices for each reflection separately.
At a remaining row the sole nonzero valuation multiplies the integer determinant to give zero, forcing equality of the lines even when \(p\) divides a nonzero vector coordinate.

### Uniform prime concentration

I checked (4) with the full factor \(v/\varphi(v)\).
For a reduced approximation with \(q\le Q=\lfloor\sqrt M\rfloor\) and error at most \(1/(qQ)\), the variation of the error on a piece of length \(m\le qQ/R\) is at most \(1/R\), independently of the starting index.
For \(q\to\infty\), each prime dividing \(q\) and missing from \(v\) excludes one residue of \(au\) because all prime values exceed \(Q\).
Inclusion and exclusion on the cyclic interval gives density \(\varphi(vq)/(q\varphi(v))\) and error \(O(2^{\omega_0(q)})\), also for a wrapped interval.
Every surviving class gives a reduced progression modulo \(vq\).
An interval of length \(vm\) starting half a unit before the first value of the piece covers the values and starts at a positive argument.
Its length divided by the modulus is \(m/q\ge Q/(3R)\), so for each fixed \(R\) the logarithm is at least \((\log M)/3\) eventually.
Thus the implied constant after summing the pieces can be taken independently of \(R\).
Using \(\varphi(vq)\ge\varphi(v)\varphi(q)\) bounds the count relative to \(vM/(\varphi(v)\log M)\) by \(O(\delta_M+1/R+2^{\omega_0(q)}/\varphi(q))\).
The ratio \(2^{\omega_0(q)}/\varphi(q)\) tends to zero since the largest prime power dividing \(q\) tends to infinity and all remaining factors together are bounded by two.
Letting \(R\) grow after the limit contradicts (4).

For bounded \(q\) and \(M\tau\to\infty\), each residue class meets the arc in \(O(1+M\tau)\) intervals.
With fixed \(\delta>0\), the enlarged length \(2v\delta/\tau\) divided by \(vq\) is at least \(2\delta Q\).
Even at a clipped endpoint the first eligible value leaves room to start just to its left and extend to the right.
The resulting relative count is \(O_q(\delta(1+1/(M\tau)))\), with nonreduced classes empty of primes.
These contradictions apply to any sequence with the minimum of \(\max(q,M|\beta-a/q|)\) tending to infinity.
This proves the uniform form of (5) needed for simultaneous use at many \(k\).

### Moving intervals and the two probability laws

For bounded \(L\) one can fix \(v\) on a subsequence.
The admissible residues modulo fixed \(d\) correspond to distinct reduced classes modulo \(vd\), and their number is \(\varphi(vd)/\varphi(v)\).
Both endpoints are comparable to \(n\), and the main term for fixed positive normalized length \(\ell\) is \(vD\ell/(\varphi(vd)\log n)\).
The two endpoint errors of order \(n/\log^4 n\) are negligible since \(D\gg n/\sqrt{\log n}\).
This also justifies taking \(M=D\) in (4) when the uniform prime law concentrates.

For \(L\to\infty\), the \(m\) indices of a fixed residue in a subinterval give successive \(T_s\) of step \(dv\).
At \(p\nmid dv\) each level counts the expected \(m/p^j\) terms up to a bounded counting error.
The total weighted error from the levels through the largest value is \(O(\pi(n)\log(nL))\).
The ratio of this error to \(D\log L\) is \(O(\omega/\log L+\omega/\log n)=o(1)\).
The omitted geometric tails cost \(O(m\sum_{p\le n}\log p/(nL))\).
Primes dividing \(v\) never occur, and those dividing \(d\) alone cost \(O_d(m+\log(nL))\) by spacing at level \(j>v_p(d)\).

I checked the elementary estimates of [C1003 v4](../../claims/Yin_C_G1003_v4.md#large) by summing the central binomial bound on dyadic intervals and splitting the count at \(\sqrt n\).
The floor errors in the prime expansion of \(\log(n!)\) cost \(O(\pi(n)\log n)\), and the tails cost \(O(\sum_{p\le n}\log p)\).
This gives \(\sum_{p\le n}\log p/(p-1)=\log n+O(1)\).
Below \(\sqrt{\log L}\) this sum is \(O(1+\log\log L)\), and above the cut the terms for divisors of \(v\) sum to \(O(\log v/\sqrt{\log L})\).
Both losses are \(o(\log L)\).
Subtracting the small primes from \(m\log(nL)+O(m)\) proves (6) on each fixed interval and residue, even for arbitrarily slow or fast growth of \(L\).

### Harmonic weights and the limiting phases

The mean squared distance from \(\mathrm e(\alpha s)\) to the unit vector in the direction of its nonzero mean is \(2(1-|\mathbb E\,\mathrm e(\alpha s)|)\).
Consequently a mean of modulus tending to one puts mass \(1-o(1)\) in a shrinking arc.
When \(L\ge n^{1/4}\), each \(W_s=O(\log L)\), so (6) puts \(\gg D\) indices there.
A bounded gap gives a bounded denominator with error \(\tau=O(\delta_n)\).
If \(D\tau\to\infty\), counting integers in the permitted intervals gives \(O((1+D\tau)(1+\delta_n/\tau))=o(D)\), a contradiction.

When \(L\to\infty\) and \(L<n^{1/4}\), the inequality \(T_s<n^2\) makes the prime above \(n\) unique and simple.
The cofactor \(k\le3L\) is coprime to \(v\), and on the corresponding progression \(T_s/k\) has step \(v\) and is coprime to \(v\).
Uniformly, \(M=D/k+O(1)\gg n^{3/4}/\sqrt{\log n}\) and every candidate value is \(\gg n>M^{2/3}\).
Length \(vM\) gives the upper count in (8), and the concentrated weight divided by \(2\log n\) gives its lower count.

For (9), \(k^\sigma\le e\) up to \(3L\) when \(\sigma=1/\log(3L)\).
The ratio of the finite product over primes dividing \(v\) to \(\varphi(v)/v\) is bounded by \(\exp(\sigma\sum_{p\mid v}\log p/(p-1))\le v^\sigma\le e\).
Factoring out \(d_0\) gives the factor \(1/d_0\) whenever \((d_0,v)=1\), and the other sum is empty.
Thus the contribution below threshold (4) is \(O(\epsilon D\log L/\log n)\).
Choosing one small \(\epsilon\) and using the upper bound in (8) leaves harmonic weight \(\gg(\varphi(v)/v)\log L\).
For these \(k\) the translated arc has frequency \(k\alpha\), so division in (5) gives error \(O(1/(kM))=O(1/D)\).
The rationals coincide by separation at scale \(L^{-2}\) since \(L^2=o(D)\).
For their reduced denominator \(d\), summing (9) with \(d_0=d/\gcd(d,q_k)\) over the bounded possible \(q_k\) bounds their harmonic weight by \(O((\varphi(v)/v)(\log L)/d)\).
Comparison forces \(d=O(1)\).

In (7) the common phase removed is \(\mathrm e((\alpha-a/d)(n+D))\).
With \(D(\alpha-a/d)\to b\), convergence on fixed intervals in each residue gives the stated product by uniform approximation.
Its modulus reaches one only for \(b=0\) and a single residue, since \((a,d)=1\).
All residues occur for unbounded \(L\), and for bounded \(L\) there are at least \(\varphi(d)\) choices with both residues present at \(d=2\) when \(v\) is even.
This proves \(D\|g\alpha\|\to0\) along every concentrating subsequence with the specified \(g\).

### From the Fourier estimate to agreement of lines

The support differences are divisible by \(g\).
For \(D\|g\alpha\|\le1/4\) the sine bound gives a squared difference at least \(16(s-t)^2\|g\alpha\|^2/g^2\).
The two outer quarters have positive limiting mass, giving the required second moment of order \(D^2\).
Outside that range a vanishing left side of (10) would contradict the concentration conclusion along a subsequence.
This proves the uniform comparison with every multiplier for a multiple of \(g\) of size at most \(D\).

For fixed \(\theta\), either endpoint in the cutoff support puts both endpoints and the intervening reflection in range because \(D=o(n)\).
The first reflection is injective, so the two exceptional sets together still cost \(O(b_n)\) for each pair of sums.
The other squared differences cost \(O_\theta(n(D/n)^2)\) in total.
Integrating the multiplier comparison against the squared norm of the finite vector Fourier sum transfers this bound, including the exceptional cost, to every allowed short shift.
Each central mismatch costs two by orthonormality.
A monotone decomposition of a long shift stays central between central endpoints, and each step translates the starting indices injectively.
The union bound therefore gives \(O_\theta((n/D)b_n+D)=o(n)\) mismatches uniformly, with a linear cost in the number of steps.
Summing over shifts gives \(o(n^2)\) disagreeing pairs within each class.
The sum of squared label proportions is at most their maximum, so a single label occupies almost the entire central class.
Taking a most frequent label on the full class and then letting \(\theta\) decrease to zero removes the cutoff.

### Parity and the final contradiction

When \(g=2\) and \(c\) is even, any supported sum is odd and joins the classes outside \(o(n)\) exceptions.
For odd \(c\) and odd \(v\), pass to \(c/n\to C\ge0\).
If \(v\ge3\) or \(C\ge1\), the half sums for odd \(s\) have step \(v\) and reduced residue \((c+v)/2\bmod v\).
On the indicated interval the lower endpoint divided by \(n\) tends to \((C+1.1v)/2>1\).
The fixed modulus estimate supplies a prime and the reflection covers a positive fraction of both classes.

For \(v=1\), odd \(c\) and \(C<1\), put \(\delta=(1-C)/20\).
The stated prime satisfies \(2\delta n<n-p<3\delta n\).
For \(\delta n/2<i<\delta n\) one has \(i+p<n\), \(j=p-c-i\ge16\delta n+o(n)>n-p\), \(j<p\) and \(0<c+2i<p\).
Since \(p>n/2\), the class of \(i\) contains just \(i,i+p\) and the opposite class contains just \(j\).
All three maps of \(i\) are injective, and each integral extra node excludes at most two choices.
The interval has positive relative length, leaving a good first row with all three majority labels and no interference.
The difference for \(i+p\) is \(-p\), and the sum for \(j\) is \(p\), with the other factors units.
The determinants are equal by the valuations \(+1,-1\).
The determinant for \(j\) vanishes by equal parity, forcing the line for \(i+p\) to agree across parity.

The \(o(n)\) extra nodes preserve the resulting majority on \(S\).
With \(l\ge1\) exceptional nodes, logarithms of the good majority rows give \(n-o(n)\) distinct positive zeros of \(B\).
At \(x^2=y^2\) the cleared derivative numerator equals \(2d_y y\prod_{z\in E,\ z\ne y}(y^2-z^2)\ne0\).
Its degree in \(x^2\) is at most \(l-1\).
At most \(l\) consecutive zero intervals meet poles, so Rolle's theorem gives more than \(l-1\) distinct positive derivative zeros, including a contradiction when \(l=1\).

### Curve implication and source scope

Two distinct rational lines give the span in [C1012 v1, (2)](../../claims/Yin_C_G1012_v1.md#statement).
For rational nodes the primitive equation is obtained from the relation over \(\mathbb Q\) by clearing denominators and removing content.
In lattice coordinates exposing a vertex, Jensen's formula in the last variable gives the bound for the leading coefficient after integrating over the other variable.
Thus \(\log |c|\le m(F)\) for every vertex coefficient \(c\).
Below \(\log 2\) the two endpoint coefficients of the minimizing edge are therefore signs.
For \(w_i=(a_i,b_i)\) and \(c_i=\gcd(|a_i|,|b_i|)\), cancellation in the primitive direction \((-b_i,a_i)/c_i\) gives the rational face value with exponents \(\det(w_i,w_j)/c_i\).
The edge polynomial and its reversal force that value and its inverse to be integral, giving absolute value one.
Raising to \(c_i\) gives exactly the row tested here.
Only the contrapositive is needed, with no restriction on the covering degree.
The pre-assessment texts of C1012 v1 and C1003 v4 match the SHA-256 values recorded in R3052 and R2966 respectively.

I found the source evidence sufficient for the two prime estimates at statement scope.
I used Montgomery and Vaughan, *The large sieve*, pp. 120–121, Theorem 2 (1.10), with the strict length condition and a reduced class in every application.
I used Kedlaya's spring 2007 Theorem 4, p. 3, with \(A=4\) for the prime count at fixed moduli, including the two parity intervals.
I relied on the local inspections of the stated editions and did not re-audit the original proofs.
The constants are existential.
The conclusion leaves arbitrary sparse rational nodes and the full Lehmer problem open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1012_v5.md#origin) | I checked the scope of the simultaneous row test and the final curve implication. |
| [Finding](#finding) | [C1012 v5 statement](../../claims/Yin_C_G1012_v5.md#statement) | I checked all quantifiers, the symmetric difference, the determinant equation and the measure bound. |
| [Finding](#finding) | [Reflections](../../claims/Yin_C_G1012_v5.md#reflections) | I checked scaling, valuation isolation, interference and the choice in (3). |
| [Finding](#finding) | [Prime concentration](../../claims/Yin_C_G1012_v5.md#phase) | I checked (4) and (5) uniformly in the step, origin, phase and arc center. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G1012_v5.md#weights) | I checked both probability laws, moving endpoints and the prime power losses in (6). |
| [Finding](#finding) | [Dispersion](../../claims/Yin_C_G1012_v5.md#dispersion) | I checked (7)–(9), the common denominator and the limiting residue and interval factors. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G1012_v5.md#transfer) | I checked (10), the cutoff, the Fourier comparison and the linear Hamming bound. |
| [Finding](#finding) | [Parity](../../claims/Yin_C_G1012_v5.md#parity) | I checked all parity cases and both valuations in the three-index class. |
| [Finding](#finding) | [Conclusion](../../claims/Yin_C_G1012_v5.md#finish) | I checked the derivative, pole count, contradiction and final contrapositive. |
| [Finding](#finding) | [C1012 v1 statement](../../claims/Yin_C_G1012_v1.md#statement) | I used only the rational implication (2) with the stated total measure. |
| [Finding](#finding) | [Rational equation](../../claims/Yin_C_G1012_v1.md#equation) | I checked the primitive normalization of the rational curve. |
| [Finding](#finding) | [Face calculation](../../claims/Yin_C_G1012_v1.md#faces) | I checked the primitive direction, unit argument and determinant exponents. |
| [Finding](#finding) | [C1012 v1 decision](../../claims/Yin_C_G1012_v1.md#decision-geometric-nodes) | I confirmed the selected support for the rational implication. |
| [Finding](#finding) | [C1003 v4 large primes](../../claims/Yin_C_G1003_v4.md#large) | I checked only the two elementary dyadic prime estimates. |
| [Finding](#finding) | [C1003 v4 decision](../../claims/Yin_C_G1003_v4.md#decision-growing-exceptional-count) | I confirmed the fixed argument containing the prime estimates. |
| [Finding](#finding) | [C901 v78 faces](../../claims/Yin_C_G0901_v78.md#faces) | I checked the vertex case of the face inequality via the exposing coordinate. |
| [Finding](#finding) | [C901 v78 decision](../../claims/Yin_C_G0901_v78.md#decision-short-relation-rank) | I confirmed the selected face argument used in C1012 v1. |
| [Finding](#finding) | [Montgomery and Vaughan](../literature/MV73/readme.md#edition) | I checked the recorded scope of Theorem 2 (1.10) and the interval convention. |
| [Finding](#finding) | [Siegel–Walfisz](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked the reduced class, absolute error and fixed modulus use of Theorem 4. |
| [Finding](#finding) | [Kedlaya edition](../literature/Ked07/readme.md#edition) | I confirmed the lecture edition and the printed locator for Theorem 4. |
| [Finding](#finding) | [R3052](Yin_R_G3052_v1.md#finding) | I checked coverage of the rational equation and face implication. |
| [Finding](#finding) | [R2966](Yin_R_G2966_v1.md#finding) | I checked coverage of the dyadic bound and prime count. |
| [Finding](#finding) | [R562 v1136](Yin_R_G0562_v1136.md#finding) | I checked coverage of the vertex inequality used in the face calculation. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I identified the continuation as context for this intermediate review. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the distinction between the curve conclusion and the unrestricted objective. |
