# Why the very same arrows pass the two tests

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

[We chose a set of moves](school-independent.md) reaching n independent target directions out of D. We still need arrows whose lifted versions are short and whose denominators can be cleared at small cost. Separate existence proofs would be a mistake. Imagine a list containing only the short arrow $`(1/2,0)`$ and another containing only the integral arrow $`(0,2)`$. Both lists exist. Their intersection is empty.

Use $`L=\log b\ge128`$, $`a=xb`$, positive integers m and f and the abbreviations

```math
e_0=faL^3,\quad F=faL^4=L e_0,\quad H=\text{main amount},\quad R=\text{total signed remainder}.
```

Here F is an error allowance. We no longer need the earlier projection called F. The amount H is nonnegative by a separate result. R may have either sign. We use k for the number of moves, u for the full source dimension and s for the allowed dimension. The arithmetic data will be chosen together in the next lesson.

## Step 2. Getting short arrows into the allowed space

Shortness at the source means a bound at every input of the function and after every permitted way of reading its coefficients. These readings, denoted by $`\sigma`$, preserve addition, multiplication and 1. Smallness in just one reading is insufficient. For instance $`3-2\sqrt2`$ is small while $`3+2\sqrt2`$ exceeds 5. They are two readings of the same algebraic number.

Take the deeper short-basis theorem in this form. With source rank $`k_0`$, level parameters $`q_1,d`$ and $`C=6q_1d(fk_0)^2`$, integral forms of squared size at most $`C^{6(k_0 f+fa)}`$ span the full input space. This requires the free level, condition on the different and weight box count in the [source calculation](short-source-normalization.md). The theorem still needs a school proof.

Eventually $`k_0\le a`$ and $`\log C\le50\log x`$. Indeed $`q_1,f\le x^{12}`$, $`k_0\le3x^5`$ give $`C\le54d x^{46}`$, and fixed $`54d\le x^4`$ eventually. Hence

```math
\log(4^f C^{6(k_0f+fa)})\le f\log4+600fa\log x\le e_0 .
```

Use $`L^3\ge\log4+600\log x`$ and $`a\ge1`$ in the last step. Exponentiate and divide by $`4^f`$. We may start with squared size at most $`\exp(e_0)/4^f`$.

Here is a direct way to impose all the ramification conditions without diagonalizing matrices. There are f commuting moves T, each preserving integrality and the uniform bound, with $`T^h=I`$ for $`h=N-1>0`$. Each required test says

```math
A v=0,\qquad A=I+T+\cdots+T^{h-1}.
```

The difference $`v-Tv`$ passes it. Multiplication by A cancels the middle terms, leaving $`v-T^hv=0`$. Conversely put $`B=\sum_{j=0}^{h-1}(h-1-j)T^j`$. Then

```math
(I-T)B=(h-1)I-T-\cdots-T^{h-1}=hI-A .
```

For $`h=3`$, multiply $`(I-T)(2I+T)`$ to get $`2I-T-T^2`$. Generally the coefficient of $`T^j`$ for $`1\le j<h`$ is $`(h-1-j)-(h-j)=-1`$. The last potential term has coefficient zero.

Apply all f differences. Every output passes every test by commutation. Conversely for v passing all tests, multiply the f identities $`(I-T)B=hI-A`$ and apply to v. The right side gives $`h^f v`$. Move all B factors to the right on the left side and divide by $`h^f`$. This proves v belongs to the image over the complex numbers. We never divide our list of integral generators.

Apply the product of differences to that list. The result spans S since linear maps send spanning lists to spanning lists of their images. Subtraction preserves integrality. For two arrows of length at most t, expand the squared length of their difference and bound the cross term by $`2t^2`$ using the inner product inequality. The result is at most $`4t^2`$. After f differences the factor $`4^f`$ cancels the reserve. The new generators have squared size at most $`\exp(e_0)`$.

## What happens to length under the actual map?

An arrow and one hundred times that arrow span the same line, but the squared length changes by a factor of ten thousand. Call the weighted sum of local gains G and the positive rational normalizing multiplier c. The following bounds are separate inputs on the **same** forms.

1. The untwisted chain of lifts, using the scaled seesaw identity, adds at most $`H-mR+2G+e_0`$ to the exponent bounding squared size. Start at $`e_0`$. The new upper bound is $`H-mR+2G+2e_0`$.
2. Moving and projecting onto the good part adds at most $`x^{99}`$, uniformly over all allowed moves and readings.
3. Multiplying by c multiplies squared size by $`c^2`$. It adds $`2\log c\le -2G+2e_0+2b`$. This cancels $`2G`$ exactly.

The answer is at most $`H-mR+4e_0+x^{99}+2b`$. For $`x\ge2`$, $`b\ge x^{100}`$ gives $`x^{99}\le b`$. Also $`b\le e_0`$. Thus the three costs total at most $`7e_0\le F`$. We have the squared bound $`\exp(H-mR+F)`$ after the untwisted lift. Zero outputs obey it directly. No logarithm of zero is needed.

For each of the k moves apply the normalized map to the generators just found. Keep the move and generator attached to each image. These images span exactly the spaces counted earlier. Keep an image only if it increases the span, continuing until none can. If the span were still smaller than the span of all images, at least one image would lie outside it. Each choice increases dimension by one, so after n choices we have an independent list y of **actual images**. Arbitrary combinations could have destroyed our size bound.

## Step 3. One list, two upper bounds

First make a square table of inner products of the n lifted arrows. Its determinant is their squared volume. To see the product rule, subtract from each arrow the part already reached, in order. This subtracts multiples of earlier columns in the arrow table and the corresponding conjugate multiples of rows in the inner product table. A determinant adds separately in each column and vanishes for identical columns. Adding a multiple of another column therefore adds a multiple of zero. The row argument is the same. After the subtractions the inner product table is diagonal. Only the product of the diagonal survives. Each perpendicular squared length is at most the original squared length. The [earlier area example](school-21-22.md) shows this with two arrows.

At every required reading use its own inner product table. Compatibility of these bounds with the lifted determinant is a lattice input. We get

```math
\text{squared volume}\le\prod_{i=1}^n\exp(H-mR+F)=\exp(C_y),\qquad C_y=n(H-mR+F).
```

This is the covolume bound in the source convention. We do not presume that every complex automorphism preserves ordinary lengths.

Now fix a prime $`\ell`$. Think of a valuation as counting copies of $`\ell`$ upstairs minus copies downstairs. For $`9/10`$ it gives 2 at 3 and $`-1`$ at 2. Having no local denominator means a nonnegative result. The extension of this idea to our coefficient field is an input. Let $`g_\ell`$ be the gain and $`e_\ell\ge0`$ the local error. Use the same errors for every move. The estimate is $`\sum_{\ell\in U}e_\ell\log\ell\le e_0`$ for every finite prime set U.

Set $`h_\ell=\lfloor g_\ell-e_\ell\rfloor`$ and $`c=\prod_\ell\ell^{-h_\ell}`$ over the active primes. Other primes contribute zero to the valuation at $`\ell`$. On the prescribed good local inputs the chain gives valuation at least $`g_\ell-e_\ell`$. Multiplication by c leaves at least $`g_\ell-e_\ell-h_\ell\ge0`$. For example a net gain of 2.7 permits division by $`\ell^2`$, while division by $`\ell^3`$ could leave a deficit of 0.3. Since $`h_\ell\ge g_\ell-e_\ell-1`$, summing against the log of each active prime gives the previous bound on $`\log c`$ once the sum of those prime logs is at most b.

Sort y by its recorded moves. For each group of inputs the deeper local divisibility theorem supplies an integral matrix of combinations putting the group into the good submodule with determinant valuation at most $`u e_\ell`$. The same matrix then works on its images by linearity and the finite transfer result, for every twist allowed at this prime. This is a bound on the **whole group**, regardless of how many arrows it contains.

Use these matrices as square blocks down the diagonal and zero elsewhere. The combined determinant is the product of the block determinants because a term using an entry outside the blocks vanishes. Reordering the arrows changes at most a sign, with valuation zero. This costs at most $`ku e_\ell`$. Multiply by $`\log\ell`$, add over any finite set, and obtain the logarithmic index allowance

```math
\delta=ku e_0 .
```

We retained u from the local estimate before the source replaces it by $`2s`$. Neither estimate for y required choosing it again. The [local argument](a-local-integrality-index.md) identifies what the imported matrix result must prove.

## Step 4. Why the same volume cannot be too small

A twist is one of a family of alternate lifts used to test divisibility. The untwisted lift is labelled 1. We need a single system choosing one permitted twist $`\xi`$ for each prime reading. The following simultaneous inputs come from the [long-form construction](milestone-02-long-forms.md).

* The lifts are injective. There is a supply of auxiliary arrows spanning the target, with a common nonzero correction $`\gamma(\xi)`$ for each twist. After this correction the auxiliary lifts are integral at **every** permitted local reading for that twist.
* Their uncorrected squared lengths for the untwisted lift are at most $`\exp(2x_1^2 b^2)`$ at every complex reading.
* For the chosen system, the families of inverse squared corrections and volume ratios have height allowances b and $`D(b+F-H)`$, respectively. The latter signed term is where H enters the lower bound. Proving it is a major determinant estimate, not a consequence of linear independence.

Complete y to a basis by adjoining one auxiliary arrow outside the current span at a time. This works until we have D because the supply spans. It uses $`n'=D-n`$ additions. Let $`G_\xi`$ be the squared volume of that full basis after lift $`\xi`$, and $`Z(\xi)`$ the factor by which that lift multiplies full squared volume. In unit axes, if V is the square table of basis columns and B is the lift, the Gram table is $`V^*B^*BV`$. The determinant product rule gives $`|\det V|^2\det(B^*B)`$. Thus the original squared volume cancels in the ratio. It is positive, as are the lifted volumes by injectivity. At each reading put $`\gamma=\gamma(\xi)`$. Insert and cancel the same factor to obtain

```math
G_1=(|\gamma|^{2n'}G_\xi)(|\gamma|^{-2})^{n'}\,Z(1)/Z(\xi).
```

Why a cost of **twice** the index? At a prime reading use the index matrix on the first n arrows and the scalar on the added arrows. The conjugated side of the Gram table needs the matrix for the conjugate reading. Both readings have the same prime, and hence permit this same twist. The corrected entries are integral by the lattice pairing theorem. Their determinant is integral because its formula uses sums, products and signs. The two matrix determinants each contribute at most the local index allowance. Consequently the first parenthesis has height at most $`2\delta`$. We have already included the two scalar factors in $`|\gamma|^{2n'}`$.

## What is a height allowance?

For a family with a value at each prime reading, use **one** nonzero multiplier M. Bound $`|\sigma M|`$ by $`\exp(\alpha)`$ at every complex reading. At every reading over $`\ell`$, bound the local size of M times the family value by $`\ell^{v_\ell}`$, with $`v_\ell\ge0`$. The cost is an upper bound on $`\alpha+\sum v_\ell\log\ell`$ for every finite set of primes. Only the first term may be negative. One may use $`M=1`$ for the first parenthesis above. For products multiply the multipliers and add the exponents. Thus our constant family $`G_1`$ has cost at most

```math
B_{\rm fin}=2\delta+n'b+D(b+F-H).
```

At each complex reading, adjoining the extra arrows multiplies the bound on squared volume by at most the product of their squared lengths. Set $`B_{\rm arch}=C_y+2n'x_1^2 b^2`$. We need $`|\sigma G_1|\le\exp(B_{\rm arch})`$. Here is a subtle point. Reading a conjugate may differ from conjugating a reading. As the underlying pairing matrix is rational, the read determinant pairs the lists read with $`\sigma'(z)=\overline{\sigma(\bar z)}`$ and with $`\sigma`$. Both readings are covered.

For two lists A and B of equal length the squared absolute value of their mixed determinant is bounded by the product of their two squared volumes. If A is dependent the mixed determinant is zero. Otherwise choose unit axes starting with the span of A. Only the projected part of B on those axes contributes. In those square coordinates the determinant product rule gives the squared volume of A times that of projected B. Projection cannot increase volume. Indeed each successive perpendicular length is the minimum distance to earlier combinations by Pythagoras. Projecting the earlier minimizing combination gives one candidate of no greater distance. Multiply the inequalities. Thus the mixed square is at most $`\exp(2B_{\rm arch})`$. Taking square roots proves the required bound.

## The product formula in this calculation

For a fraction such as $`12/25=2^2\,3\,5^{-2}`$, the log of its usual size is $`2\log2+\log3-2\log5`$. At the primes we get precisely the opposite terms. The total is zero. Unique prime factorization gives this cancellation for every nonzero rational by the same rule.

The constant family $`1/G_1`$ has height at most $`B_{\rm arch}`$. Use multiplier $`G_1`$, which is nonzero, so every finite cost is zero. Multiply it by the family $`G_1`$. The constant family 1 therefore has height at most $`B_{\rm arch}+B_{\rm fin}`$.

Why must any allowance for 1 be nonnegative? Two advanced facts enter. A multiplier bounded uniformly under all the readings at 2 is algebraic. Its field norm is a nonzero rational number and is a product of j readings at each place, where j is the positive degree of that number field. Its usual log size is at most $`j\alpha`$ and its prime log sizes at most $`jv_\ell\log\ell`$. Take just the primes dividing the numerator or denominator. Their logs together with the ordinary log add to zero by the fraction argument. Divide the upper bound on that zero sum by j. The result proves the assertion. This explains why a single multiplier is essential. The two advanced facts still require proofs.

Consequently

```math
0\le C_y+2\delta+n'(2x_1^2 b^2+b)+D(b+F-H).
```

We have $`n'\le D/b^2`$ from the count. So the extra cost is at most $`D(2x_1^2+1/b)\le Db`$, since $`x_1\ge2`$ and $`b\ge x_1^{10^6}\ge3x_1^2`$. With the other Db already present and $`b\le F`$, rearrange to get

```math
D(H-3F)\le C_y+2\delta .
```

## Step 5. Subtract in the safe order

Substitute $`C_y=n(H-mR+F)`$. Add $`nmR`$ to both sides and subtract $`D(H-3F)`$ from both. This gives

```math
nmR\le n(H+F)-DH+3DF+2\delta\le4DF+2\delta .
```

We enlarged n to D only on the nonnegative quantity $`H+F`$. Replacing n by D on a negative quantity would decrease the right side. For example $`3(-2)=-6`$ and $`4(-2)=-8`$.

The move count, $`F=L e_0`$ and $`L\ge128`$ give

```math
{\delta\over DF}={ku\over DL}\le {4\over3}(2+1/L)\le {257\over96}.
```

Since $`b\ge20`$, $`n/D\ge399/400>0`$. Divide by n, then substitute both bounds on the nonnegative right side.

```math
mR\le {400\over399}\left(4+{514\over96}\right)F
 ={400\cdot449\over399\cdot48}F<10F .
```

Indeed $`179600<191520`$. We have obtained $`mR\le10faL^4`$ under the stated imports. This implies the required $`mR\le faL^5`$ since $`10\le L`$. A large negative R also passes. Nothing here bounds its absolute value.

[Next, make all the choices together](school-datum.md) · [Source guide](forms-bridge-20261228.md)
