---
author: Yin
---

# Amortized simulation and the diagonal contradiction on a spectral line

<a id="ope26i-u004"></a>
## Scope and conclusion

For Yin, I checked the natural-language argument in Sections 15–16 of the [24 November 2026 preprint](readme.md), from [Theorem 15.1 on p. 74](../../../literature/pdf/Ope26i.pdf#page=74) through the contradiction on [p. 84](../../../literature/pdf/Ope26i.pdf#page=84), for largest spectral flat dimension \(k=1\).
This was a coordinated source inspection on 30 December 2026 UTC.
I compared the formulas with the rendered pages, checked the parameter order, traced the counting of assignments and recomputed the estimates below.
Given the earlier results specified here, I found no gap in the contradiction obtained by assuming that a finite field \(\mathbb F\) has largest spectral flat dimension one.
Thus if a spectral line exists, a flat of dimension at least two must also exist and gives a spectral plane by restriction.
The general argument for larger \(k\), existence of the initial line, transfer between fields, subsequent price identifications, other editions and companion code are outside this inspection.

Throughout, assume the largest spectral flat dimension over \(\mathbb F\) is one and use binary logarithms.
I used the price rules of [Section 2.2 and (2.3)](../../../literature/pdf/Ope26i.pdf#page=8) and the network conventions, gap and substitution lemma of [Section 8](../../../literature/pdf/Ope26i.pdf#page=30).
The two inputs to the simulation are [Theorem 10.1](../../../literature/pdf/Ope26i.pdf#page=47) for exposed tagged permutations and [Proposition 14.1](../../../literature/pdf/Ope26i.pdf#page=71) for exact compilation.
The trace distribution also uses Proposition 11.2, Theorem 12.1, Theorem 13.1 and Lemma 13.3 in the [compression argument](Yin_U003.md#ope26i-u003).
I checked their hypotheses and the estimates needed here, taking those earlier theorems as inputs.

<a id="tick"></a>
## Pricing copies with shared catalyst wires

A tick is a bit network over \(\mathbb F\) with at most three ports per tensor and with open data bits called pins.
Size counts tensors and wires with multiplicity, including each open end.
Contraction sums over internal bits the product of local entries.
An approximant \(X\) to \(f\) with \(B\) catalyst pairs has gap \(D\) if
\[
H(X-f\otimes I_X)\le 2B-D
\]
on every ordered unit frame of every spectral line over \(\mathbb F\), with data at zero and the through identity \(I_X\) joining the pairs at \(-1,1\).
A pointwise bound fixes the indicated pins first.
All separate assignments to all copies must satisfy the bound for the same network and pairing.
An exposed bound permits subsequent local contractions of the data.
Prices add on products, local contractions cannot increase price, nonzero local factors cost zero and \(H(0)=-\infty\).

For [Lemma 15.2](../../../literature/pdf/Ope26i.pdf#page=75), put \(g\) cells at \(3,6,\ldots,3g\) on a spectral line and use \(E\) rails with endpoints at \(-R,R\), \(R\ge8g\).
These rails provide all intercell connections and their endpoints are the only outputs.
At a cell \(x\) each rail has ports at \(x-1,x+1\).
Assign the catalyst pairs of one local approximant to distinct passages, contract its exposed data locally with the remaining passages and fix any pointwise pins.
Two price units pay either for a catalyst identity there or for bringing both ports to the local contraction at \(x\).
The end links have lengths \(R+2\) and \(R-3g-1\).
Adding the \(g-1\) interior links of length one and the \(2g\) passage allowance gives exactly \(2R\) per rail.
There is no transverse displacement.

Subtracting the exact product from the substituted product leaves a nonempty set of error cells in each multilinear term.
The translated frame at each such cell saves \(D\) on its assigned pairs by (8.1), giving a price bound \(2RE-iD\) with \(i\) error cells.
The same estimate applies with the subtraction reversed because a sign is a local scalar.
There are at most \(2^\ell\binom gi\) terms with \(i\) errors for at most \(2^\ell\) settings independent of the output indices.
All terms have the same external spaces, even if the rails serving as catalysts vary with the setting.
The binary diagonal price on the two foci is \(2R\), so (2.3) bounds the difference price by
\[
2RE+2R\ell+2R\log_2\bigl((1+2^{-D/(2R)})^g-1\bigr)
\ \le\ 2RE-D+2R(\ell+g).
\]
The last bound uses \(i\ge1\) and at most \(2^{\ell+g}\) terms.
Trivial output slots can be adjoined if \(E=0\).

In [Lemma 15.3](../../../literature/pdf/Ope26i.pdf#page=76) the data are fixed separately and the \(B\) pairs are spliced through all \(g\) copies, leaving \(E=B\) pairs.
Take \(V=2^w\), \(B\le V^{1+o(1)}\), \(g=V^{o(1)}\), \(D=V^{1-o(1)}\) and \(\ell=0\).
On a line with isometry \(\iota\), multiply prices and distances by \(R\) and use \(u\mapsto\iota(u/R)\).
The foci now coincide with the desired original unit sites.
Here \(R=8g\) suffices since \(2Rg=o(D)\).
Dividing the estimate by \(R\) gives gap at least \(D/(2R)=V^{1-o(1)}\), uniformly in the pins and line.
Only the universal frame condition and rescaling of the entire space enter this step.

## Uniform iteration of Theorem 15.1

For each sufficiently large fixed integer \(A\), the theorem gives an integer \(A'>A\) and the following bounds for all sufficiently large integers \(w\).
For every tick of size at most \(V\) with at most \(V/w^{A'}\) pins, there is a positive integer \(q\) such that the product of \(q\) copies has a trivalent pointwise approximation of size at most \(qV/w^A\).
An upper bound \(Q=V^{o(1)}\) on \(q\) and a lower bound \(D_*=V^{1-o(1)}\) on the gap hold uniformly in the tick.

On [pp. 76–77](../../../literature/pdf/Ope26i.pdf#page=76) take the saving \(0<a<1\) of Proposition 14.1 and set
\[
r=a/4,\quad b=a/2,\quad L=\lceil A/b\rceil,\quad A'=\lceil bL+4\rceil,\quad
h=w-\lceil A'\log_2 w\rceil,\quad N=2^h .
\]
Then \(h\sim w\) and \(V/(2w^{A'})\le N\le V/w^{A'}\).
After \(i\) rounds, \(G_i\) represents \(q_i\le V^{o(1)}\) ticks with size per tick at most \(V/w^{bi}\) and at most \(2V/w^{A'}\) open bits per tick including catalysts.
The gap \(D_i\) is at least \(V^{1-o(1)}\) pointwise in the separate pins.
Initially \(q_0=1\) and the error vanishes, so any finite \(D_0\) is available.
Normalization by equality leaves and subdivision preserves the tensor and changes size by at most a constant factor.
With \(m\) the larger of \(N\) and the normalized size, \(m\le N^2\) eventually, so Proposition 14.1 applies with \(J=2\).
Proposition 11.2 supplies the required ports.

For \(e\) open bits the exact compiler produces \(G_i^{\otimes d}\) at cost \(S=O(d(m/h^a+e\,\mathrm{polylog}\,h))\), with \(\log_2 d=O((\log h)^2)\).
The number \(t\) of calls to \(\mathrm{Tag}(h,h)\) satisfies \(3Nht\le2S\) since all incident wires are charged.
Thus \(d,t\le V^{o(1)}\).
Theorem 10.1 replaces each call at cost \(O(Nh^{1+r})\) with exposed gap at least \(N2^{-C\sqrt h}\).
At fixed original pins, Lemma 8.2 first gives gap at least \(D_i-2d\) for the product of \(d\) copies of \(G_i\).
The exact compiler preserves that tensor, including the old catalyst ends.
Applying the lemma to its calls gives gap at least
\[
\min\{D_i-2d,N2^{-C\sqrt h}\}-2t .
\]
The old catalyst ends can be moved from the data site at one unit each in terms involving a new error, exactly their through budget.
The tag gap has logarithm at least \(w-O(\log w+\sqrt w)\), so the loss \(2d+2t\le V^{o(1)}\) leaves gap at least \(V^{1-o(1)}\).
All internal tag data may be contracted because the tag bound is exposed.

Replacing the calls multiplies the size bound by \(O(h^r)\).
Dividing by \(dq_i\), using \(m=O(q_iV/w^{bi}+N)\) and \(e/q_i\le 2V/w^{A'}\), gives
\[
O\left(\frac{V}{w^{bi+a-r}}+\frac{V\,\mathrm{polylog}\,w}{w^{A'-r}}\right)
\le \frac{V}{w^{b(i+1)}}.
\]
The \(N\) contribution fits the second term and the exponents have slack since \(a-r>b\) and \(A'-r>bL\).
There are at most \(V\) open catalyst ends per tick by the size bound.
Splicing \(g=\lceil w^{A'}\rceil\) copies divides this count per tick by \(g\), preserves the original pins and does not increase size per tick.
Lemma 15.3 applies since the total size is at most \(V^{1+o(1)}\).
This gives \(q_{i+1}=gdq_i\) and restores the open-bit bound.
All bounds are uniform through the fixed \(L\) rounds, with \(bL\ge A\).

<a id="weighted-ram"></a>
## The universal tick and the two external tensors

The [weighted RAM on pp. 78–79](../../../literature/pdf/Ope26i.pdf#page=78) uses \(64w\)-bit words and addresses, fixed instructions with uniformly constructible polynomial-size bit circuits, zero initial memory except for input and advice, and one pair of input bits per initialized word.
It counts loading, fetching and decoding, allows one bit guess per step and sums accepting terminal weights in \(\mathbb F\).
Invalid instructions and timeout reject.
All times are bounds on one path.
Fresh memory for a simulated machine can use a binary trie on visited addresses at polynomial cost in \(w\) per operation.

The three overhead exponents below can be fixed from the machine, evaluator and compressor before choosing the saving exponent \(A>c_0+c_1+c_2\).
Use a dyadic time cap \(m\asymp V/w^{c_0}\) for the universal tick.
The trace construction below costs \(O(m)w^{O(1)}\) gates and wires for any pin length \(P\le m\), so a fixed sufficiently large \(c_0\) gives size at most \(V\).
Using \(Q,D_*\) from Theorem 15.1 with \(D_*\le V\), choose
\[
P=\left\lfloor D_* /(Q2^{\sqrt w})\right\rfloor .
\]
Then \(P=V^{1-o(1)}\), \(Pw^c=o(V)\) for every fixed \(c\), and \(QP=o(D_*)\).
Thus \(P\le m\) and \(P\le V/w^{A'}\) before the particular replication count \(q\) is known.

Exposing the \(qP\) pins of the approximant costs at most \(2qP\) in gap by summing the conditional errors with their local indicators, since the star from zero to the unit endpoints costs two.
This leaves gap at least \(D=D_*/2\).
Pad to \(B=\lceil qV/w^A\rceil\) catalyst pairs with independent through identities, adding equal price to the error and the budget.
The padded network \(X\) has size \(O(B)\).
The fixed field, bounded arities and \(O(w)\)-bit wire identifiers give a description fitting \(Bw^2\) bits.

Now choose a new grid length \(g\) with \(T=gq\) tick slots and \(E=2B\) exterior pairs on the single line.
The choices on p. 79 are feasible in order, for instance
\[
g=\lceil 2^{\sqrt w}(1+B/P)\rceil,\quad
R=\lceil 2^{\sqrt w}(8g+Eg^2/D)\rceil,\quad
\ell=\lfloor 2^{-\sqrt w}\min(P,D/R)\rfloor .
\]
Both \(g,R\) are \(V^{o(1)}\), \(Bw^c/g=o(P)\) for every fixed \(c\), \(Eg^2/R=o(D)\), \(Rg=o(D)\), \(\ell=V^{1-o(1)}\), \(\ell=o(P)\) and \(R\ell=o(D)\).
The programs do not use \(R\) directly.
Programs can receive the chosen integer lengths and caps in \(O(w)\) bits each without computing the asymptotic bounds.

For each \(w^2\)-bit controller code \(a\), sum over \(\ell\)-bit selectors.
The deterministic controller has \(gB\) steps and receives \(a\), the lengths, the selector and the description of \(X\), independently of the external indices.
Illegal settings, invalid executions, timeouts and explicit rejections contribute zero in both sums.
A rail may be touched once, giving its two sides to two distinct pins of a single tick with no pin reuse.
Other pins receive constants.
Each cell has at least \(B\) untouched passages, the first \(B\) in label order supplying its catalyst pairs.
The exact tensor \(Z(a)\) uses \(q\) ticks and through identities per cell, while \(\widehat Z(a)\) substitutes \(X\) for the ticks and those \(B\) identities.
Other untouched passages transmit by equality.
Lemma 15.2 now yields [the strict inequality (16.1)](../../../literature/pdf/Ope26i.pdf#page=79) for every \(a\),
\[
H(Z(a)-\widehat Z(a))\le 2RE-D+2R(\ell+g)<2RE=H(I),
\]
where \(I\) transmits all exterior pairs unchanged.

A fixed weighted evaluator for one entry of \(\widehat Z(a)\) guesses the selector, simulates and checks the capped controller, guesses each internal wire bit once and multiplies local entries.
The sum over paths therefore counts exactly the contraction, including any unconstrained closed wire.
Direct addressing checks pin uses and scanning rails in label order identifies the catalyst passages.
There are \(g\) copies of size \(O(B)\), \(gE=2gB\) passages and \(TP=gqP=o(gB)\) pins since \(qP/B\le Pw^A/V\).
A dyadic cap \(U\asymp gBw^{c_1}\) covers this work and simulation overhead for fixed sufficiently large \(c_1\).
Input and advice, including the program, \(a\), the description of \(X\) and \(2E\) external bits, have length \(O(E+Bw^2)=o(U)\), and \(\log_2 U\sim w\).
The \(64w\)-bit address space fits the \(V^{1+o(1)}\) words needed along a path, including the trie for simulated addresses.

## Keeping paired inputs together in Lemma 16.1

For a capped weighted computation of time \(U\) with at most \(U\) input and advice bits \(u\) in consecutive pairs and a possible final singleton, [pp. 80–82](../../../literature/pdf/Ope26i.pdf#page=80) give, for any integer \(s\ge1\) with \(s=o(w)\), the exact value
\[
\sum_h\ \sum_{t\in\{0,1\}^{L(h)}}\ \prod_j f_{h,j}(u|_{J_{h,j}},t).
\]
Here \(h\) is an admitted history of \(s\) compression blocks, \(t\) lists the bits on the final arcs, and \(j\) indexes final positions.
The sets \(J_{h,j}\) partition the input positions without splitting a pair.

### Trace and routing

Use \(\Theta(U)\) rows rounded to a power of two, with each input pair initialized in its own row in consecutive order.
Each instruction uses boundedly many microsteps with at most one probe each.
Sort initialization and probe records by address and time with initialization first.
At each new address, the initial value is the given word or zero.
Adjacent records then enforce each read by propagating the last written value, and the time-ordered rows check the transitions including instruction fetches.
For each machine path this fixes the guessed reads inductively in time.
Canonical unused fields, disabled guesses and the halted continuation fix all remaining padding uniquely.
The last row supplies the terminal weight.
Consequently each accepting path has exactly one trace completion, even when different guesses lead to the same later state.
The paper gives this memory check directly, with reference [5] on p. 80 serving as background.

In the [Batcher bitonic network](../Bat68/readme.md#edition) a comparison layer pairs row numbers differing by one fixed bit, from halving a dyadic block at each merge step.
There are \(O(w^2)\) layers, and consecutive rows \(i,i+1\) have XOR difference \(2^{1+\nu_2(i+1)}-1\).
Thus a polynomial list of offsets and polynomial work per row suffice for gates, partners and slot identifiers, including copies of bits.
I checked this use of the sorting construction without inspecting the proofs of [3] or [5] here.

Group \(S=2^{\lfloor w/2\rfloor}\) consecutive rows in each bucket and use the high row bits as a lane.
There are \(\log_2(U/S)+O(1)\sim w/2\) lane coordinates.
The base vertices are cyclic cursor positions, with arcs to the next position that preserve the lane or flip its current coordinate.
The arcs have distinct base endpoints for large \(w\) and can be repeated to the fixed dyadic in- and out-degree \(d_0\) of Theorem 13.1.
Place the bucket at cursor zero and send each inter-bucket message through one cursor cycle, flipping the coordinates specified by its offset.
For each offset the successive partial XOR translations permute the lanes.
Thus the offset, exchange type, low source row bits and message bit distinguish simultaneous transfers, with the original lane recoverable at a relay.
Pinning unused slots and imposing equality at occupied relays gives unique routings of the original bits.
The initial position count and maximum width satisfy \(P_0\le(U/S)w^{O(1)}\) and \(W_0\le Sw^{O(1)}\).
At each position the widths are computable from ranges in polynomial time in \(w\), whereas evaluating a bucket or relay on a path costs \(Sw^{O(1)}\).

### Wire lengths, descriptors and work

The fixed compressor consumes \(sb_0=o(w)\) lane coordinates, available for large \(w\).
With mass \(1/(d_0P_0)\) per arc the square root of the initial quadratic energy is at most \(d_0P_0W_0\).
By [(13.2)](../../../literature/pdf/Ope26i.pdf#page=63),
\[
L(h)\le 2^{-s}(d_0P_0W_0+O(P_0))\le 2^{-s}Uw^{O(1)} .
\]
Each final arc uses the same slice of \(t\) at both ends.
Once these bits are fixed, (13.1) sends every whole old vertex to one new position and leaves only local sums, giving the product in Lemma 16.1.
Following the initial buckets to their destinations gives at most \(P_0\) input intervals overall and keeps both bits of each pair together.

In the [scans of Lemma 13.3](../../../literature/pdf/Ope26i.pdf#page=68) take \(n=U\), so \(P_0\le n\), \(W_0\le n^{O(1)}\) and \(s=O(\log n)\).
Read the canonical history in place of each nondeterministic choice, rejecting inadmissible indices and noncanonical padding.
The numerical widths determine the choices of field lengths and slices, and binary arithmetic with fixed rational coefficients and the prescribed tie rule determines the layout.
The descriptors, history and interval lists require \(P_0w^{O(1)}=V^{1/2+o(1)}\) bits and deterministic time, independent of \(u,t\).
This and the number of final factors are at most \(V^{0.6}\) eventually.

The work bound requires a more precise estimate than a general polynomial in the maximum demand width \(M_0\) for one motif.
In [the construction on p. 60](../../../literature/pdf/Ope26i.pdf#page=60) there are \(O(1+M_0)\) selectors of fixed size on each of a bounded number of fields.
Maintain a running offset and total for each field, compare the selector copies, check the totals and multiply entries of the fixed finite tables in order.
This costs \((1+M_0)w^{O(1)}\) per map on given strings, including padding checks.

At block boundaries the energy recurrence on p. 68 has coefficient \(1/4\) and additive term \(O(P_0^2)\).
Within each block [(13.3)](../../../literature/pdf/Ope26i.pdf#page=65) and [(13.4)](../../../literature/pdf/Ope26i.pdf#page=67) have fixed coefficients and the number of substeps is bounded by a constant.
The square root of energy therefore bounds the total active width by \(Uw^{O(1)}\) at every substep.
The same order suffices for local fields and the sum of \(1+M_0\) over maps.
Indeed, each demand uses pieces of boundedly many incoming fields with bounded multiplicity, including the two families of port ties, and (12.2) bounds each supply width by \(O(1+M_0)\).
There are \(O(P_0)\) positions and map occurrences per substep.

At position \(j\) a weighted routine guesses each local summed field once and multiplies the entries in its tree, using indexed access to \(t\) and the descriptors.
Charge \(W_j\) for this work, including indexing, field copies and scratch memory.
The initial bucket costs sum to at most \(P_0Sw^{O(1)}\), and each old object has a unique final destination.
Summing the preceding bounds over \(O(s)\) substeps thus gives integer path charges \(\sum_j W_j\le Uw^{c_2}\) with \(c_2\) independent of \(A\).
By Theorem 13.1 one tree has at most \(C^s\) constituent objects and each field has width at most \(C^s(W_0+1)\) for fixed \(C\).
Thus each charge and each input count is at most \(V^{1/2+o(1)}\le V^{0.6}\).
The controller can add the numerical charges from the descriptors before the inputs arrive, without enumerating the bits of each field.

## Scheduling and the diagonal identity

On [pp. 82–83](../../../literature/pdf/Ope26i.pdf#page=82) one has
\[
\frac{Uw^{c_2}}{Tm}=O(w^{c_0+c_1+c_2-A})=o(1).
\]
Reserve a fixed-length public field for \(s\) before specifying its value.
Since \(\log_2(U/\ell)=o(w)\), one can take \(s=o(w)\) larger than \(\log_2(U/\ell)\) by a sufficiently large multiple of \(\log_2 w\) to ensure \(L(h)=o(\ell)\) uniformly.
The history has length at most \(V^{0.6}=o(\ell)\).
A branch bit and unique checked padding allow exactly one selector for the identity and one for each admitted \((h,t)\).
The selector guessed by the evaluator is internal to its own trace.

Align the evaluator input so that each external pair occupies one of the preserved pairs, padding between fields when needed.
For each factor track its charge, its number of external pairs and its number of remaining input bits.
Group zeros separately in each coordinate and use intervals \([b^i,b^{i+1})\) for positive loads with \(b=21/20\).
Each coordinate is at most \(V^{0.6}\), giving \(O(w^3)\) groups.
Round-robin allocation over \(T\) ticks changes each group count from its mean by at most one.
Within a positive class the largest and smallest loads differ by a factor at most \(b\).
Hence a coordinate with mean \(M\) has every tick load between \(M/b-O(V^{0.6}w^3)\) and \(bM+O(V^{0.6}w^3)\).
The interval comparisons use exact integer arithmetic with \(O(w)\)-bit operands, and computing the allocation on the descriptors takes at most \(V^{0.8}\) steps.

The single line carries \(2B\) pairs and the mean per tick is \(2B/(gq)=V^{1-o(1)}\).
It dominates the additive error, so the \(q\) ticks at one cell touch \(O(B/g)\) pairs and leave at least \(B\) untouched.
Each pair is touched at the unique tick assigned its factor, with the two exterior bits kept together by Lemma 16.1.
The assigned bits per tick total \(O((E+Bw^2)/T+V^{0.6}w^3)=o(P)\) by the choice of \(g\).
The shared selector, program, tick index and parameters also fit since \(\ell+O(w^2)=o(P)\).
The controller supplies constants for all other inputs and pads the unused pins.

Describing one touch per pair and the pin settings costs at most \(V^{0.8}+(TP+E+B)w^{O(1)}=o(gB)\), since \(g\) dominates every fixed power of \(w\) and \(Pw^c=o(V)\) for every fixed \(c\).
Each tick regenerates the allocation from its selector and lengths and locates its own inputs using interval offsets.
Setup costs \(V^{0.8}+Pw^{O(1)}=o(m)\) and its charged evaluations cost at most \(bUw^{c_2}/T+O(V^{0.6}w^3)=o(m)\).

Choose \(a\) to encode this controller last.
The universal tick and \(X\) are already fixed, and the evaluator simulates any controller up to the cap, then contracts the listed \(X\) tensors.
Its trace layout uses only the interpreter and public lengths.
The controller constructs the numerical descriptors of that layout and copies the required program and advice bits, including pieces of its own input \(a\), into the assigned slots.
The evaluator and tick routines are fixed programs once the field and compressor are fixed, so the padded \(w^2\)-bit code fields suffice for large \(w\).
The controller never has to run the weighted evaluator to select the wiring.

At fixed exterior indices, equality on the two sides of each unique touch forces every intervening bit with multiplicity one.
Sequential weighted evaluations multiply by distributivity, so the tick product gives the \((h,t)\) summand.
Summing these selectors gives exactly the chosen entry of \(\widehat Z(a)\).
The one remaining accepted selector touches no rail and makes every tick return one, yielding the corresponding entry of \(I\).
Thus \(Z(a)-\widehat Z(a)=I\) over \(\mathbb F\), including characteristic two.
Its price is \(2RE\), contradicting (16.1).
