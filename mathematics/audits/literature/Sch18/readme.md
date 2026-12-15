# Probability and Algorithms

<a id="edition"></a>
## Four-wise independence and the absolute first moment

The [retained course notes](../../../literature/pdf/Sch18.pdf) are the [public Caltech CS150 notes for Fall 2018](https://users.cms.caltech.edu/~schulman/Courses/18cs150/lecs.pdf), 111 PDF pages, with [searchable contents](../../../literature/contents/Sch18.md).
On 15 December 2026 UTC I checked the title, contents, [§4.4.2, Lemma 77, printed p. 85](../../../literature/pdf/Sch18.pdf#page=86) and [reference 11, printed p. 106](../../../literature/pdf/Sch18.pdf#page=107).
For a nonnegative random variable with positive, finite fourth moment the lemma bounds its first moment from below by the second moment to the power \(3/2\) divided by the square root of the fourth moment.
The notes attribute this estimate to [Berger](../Ber97/readme.md#edition).
The [application in C933 v58](../../../claims/Yin_C_G0933_v58.md#many-labels) uses the estimate for an absolute value, proving the comparison and the parity restrictions directly, including the zero case.
