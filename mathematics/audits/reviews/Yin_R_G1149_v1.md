---
author: Yin
---

# Relative heights at roots of unity and a totient-weighted interval test

An agent outside proof development independently reviewed the three sections of \(G0911\), physical version 10, on 2026-12-10T10:43 UTC.
The inputs were the fixed proof, its cited mathematical interfaces and the scope of the assignment.
The reviewer received no proof-development discussion or additional author explanation and consulted no prior finding on this version.

<a id="finding"></a>
## Relative height, simultaneous separation at one order and the conditional gap

The local weights give (1) with the factor \(1-b_q/\varphi(q)\) and with a single loss of \(\log2\).
The counting argument gives (2) simultaneously for the retained pairs at each surviving order.
The prescribed-interval upper bound is sufficient for an unrestricted positive gap.

### Absolute height and exceptional reductions

Set \(K=\mathbb Q(\zeta_q)\), \(N=[K:\mathbb Q]=\varphi(q)\), \(x=F_i(\zeta_q)\), \(y=F_l(\zeta_q)\).
Both samples are nonzero since a root whose positive power is torsion must itself be torsion.
For \(x\ne y\) the product formula applied to the common scalar \(y-x\) gives
\[
 h(y/x)=\sum_{v}\frac1N\sum_{\sigma:K\hookrightarrow\overline{\mathbb Q}_v}
 \log\frac{\max(|\sigma x|_v,|\sigma y|_v)}{|\sigma(y-x)|_v}.
\]
For each rational place \(v\) the inner sum is over embeddings fixing \(\mathbb Q\).
At infinity ordinary complex modulus and both embeddings of each nonreal conjugate pair give the usual complex-place weight \(2/N\).
For an allowed order \(q=1\) or \(2\) the field is \(\mathbb Q\) and its real place has weight one.
At a finite prime \(r\), the embeddings over each place have multiplicity \([K_w:\mathbb Q_r]\), with \(|r|_r=r^{-1}\).
Thus these averages give the absolute height independently of enlarging the field.
All ratios in the displayed sum are invariant under common nonzero scaling after any necessary extension.
The archimedean triangle inequality gives a lower bound \(-\log2\) for its whole normalized contribution, and each nonarchimedean term is nonnegative.

Since \(p\nmid q\), reduction maps the \(N\) conjugates of \(\zeta_q\) bijectively to the \(N\) primitive roots of order \(q\) in \(\overline{\mathbb F}_p\).
Indeed \(X^q-1\) is separable there and its \(q\) distinct roots lift uniquely to roots in the unramified extension, preserving order.
The monic full power polynomials have identical reduction throughout the block by telescoping the coefficient congruences.
Exactly \(b_q\) of these embeddings make \(x\) a nonunit, since the reduced \(\Phi_q\) has only simple roots.
Each remaining embedding gives maximum modulus one by integrality and difference modulus at most \(p^{-(j+i+1)}\) by the telescoped congruence.
This proves (1), also when all embeddings are exceptional.
Distinct orders prime to \(p\) have disjoint sets of primitive residue roots, so their total number of exceptional roots is \(\sum b_q\le d\).
This single budget applies to the entire block, even for reducible or repeated-root input.

### Weighted pairs and retained indices

For each pair \(i<l\), the strictly increasing measures \(ap^i m(P)\) and \(ap^l m(P)\) ensure \(F_l-F_i\ne0\).
Monicity cancels its leading term, so each pair can coincide on whole primitive orbits of combined weight at most \(d-1\).
Summing over pairs gives \(\sum_q\varphi(q)c_q\le\binom{s}{2}(d-1)\).
The weight lost to \(c_q>s/4\) is at most \(4\binom{s}{2}(d-1)/s=2(s-1)(d-1)\).
The weight lost to \(b_q>\varphi(q)/2\) is at most \(2d\).
The union therefore costs at most \(2sd\), leaving at least \(W/2\) when \(W\ge4sd\).
An equality class of \(t\) indices accounts for \(\binom{t}{2}\ge t-1\) pairs, so retaining one representative per class loses at most \(s/4\) indices.
At each surviving order the same primitive root works for all retained indices, since polynomial equality on one primitive root holds on all its conjugates.
The retained subset may depend on the order.
Applying (1) to every retained pair and using \(j+i+1\ge j+1\) gives (2).

Writing \(q=hm\) in the divisor sum for \(\varphi(q)\) gives \(\sum_{h\le Y,\ p\nmid h}\mu(h)\sum_{m\le Y/h,\ p\nmid m}m\).
The inner sum is \((1-1/p)(Y/h)^2/2+O_p(Y/h)\), so the summed errors are \(O_p(Y\log(2Y))\).
Extending the convergent main coefficient to all \(h\) costs \(O(Y)\), and its Euler product over primes other than \(p\) is positive.
This supplies \(W\ge4sd\) up to \(C_p\sqrt{sd}\) after enlargement of the constant for bounded \(sd\).
If the gap fails, the cited descent and nonreciprocal threshold allow a reciprocal unit with all powers of full degree and \(0<m(P)<p^{-2J}/J\).
With \(a=p^J\) and \(0\le i\le J\), all means \(p^{J+i}m(P)\) are below \(1/J\), and the full power polynomials are the actual minima.
The same count with \(s=J+1,\ j=J\) gives the stated near-zero conclusion with at least half the chosen totient weight.

### The interval and the low-height orders

Fix \(J\) so that \((J+1)\log p/2-\log2>B\).
For a descended seed \(\alpha\) with \(0<m(\alpha)<(v-u)/p^J\), the exponent
\[
 a=p^J\bigl(\lfloor u/(p^Jm(\alpha))\rfloor+1\bigr)
\]
gives \(u<a\,m(\alpha)<v\), including when the input to the floor is integral.
If the original positive measure was below the minimum of the three stated thresholds, factorization, norm descent and the nonreciprocal lower bound give such a reciprocal seed with all powers of full degree.
Its power \(\alpha^a\) also has those properties, and \(F=P_{[a]}\) is its degree-\(d\) minimum.
For \(F,F_{[p]}\) the equal-value orders have total weight at most \(d-1\), and the orders with more than half of their embeddings exceptional have total weight at most \(2d\).
Outside that union (1) gives a height strictly greater than \(B\) since \(v_p(a)\ge J\).
Thus every low-height order for this \(F\) lies in a set of weight at most \(3d-1\), contradicting the hypothesis of weight greater than \(3d\).
The argument allows the low-height orders to depend on \(F\) and proves the asserted implication without assuming a common list across the interval.
The cited Salem example illustrates that distinct irreducible powers can agree at linearly many sample points.
The availability of enough low-height orders throughout a prescribed positive interval remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Relative height at a sample](../../claims/Yin_C_G0911_v10.md#relative) | Product formula normalization, common scaling, exceptional embeddings and (1). |
| [Finding](#finding) | [Separation at one order](../../claims/Yin_C_G0911_v10.md#single-order) | Totient weights, retained subsets, order cutoff and simultaneous separation of small-measure minima. |
| [Finding](#finding) | [Prescribed-interval test](../../claims/Yin_C_G0911_v10.md#interval-test) | Strict window and upper-bound quantifiers, low-height weight and conditional unrestricted gap. |
| [Finding](#finding) | [Power congruence and descent](../../claims/Yin_C_G0911_v1.md#digits) | Telescoped coefficient depth, reciprocity and preservation of degree for small-measure inputs. |
| [Finding](#finding) | [Positive-interval reduction](../../claims/Yin_C_G0911_v1.md#window) | Fixed multiple placed strictly between the positive measure endpoints. |
| [Finding](#finding) | [Salem-grid collisions](../../claims/Yin_C_G0918_v1.md#collisions) | Illustrative linear number of torsion coincidences, independent of the sufficient interval test. |
