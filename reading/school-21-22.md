# How a volume can put a ceiling on an error

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

[Reading order](school-reader.md) · Steps 21 and 22 · [Next, back to counting primes](school-23.md)

Suppose I tell you a rectangle has area at least 15 and both sides are at most 3. You can catch me. Multiplying the two longest sides I allow gives 9. There is no rectangle satisfying all three conditions.

Now suppose I tell you that **one** rectangle has area at least 15 and **another** has sides at most 3. There is no contradiction. The rectangles could be 5 by 3 and 2 by 2.

This is the hard bookkeeping in the middle of the proof. An unusually large error in a prime count would make a particular collection of objects too short to enclose enough volume. We need both estimates to concern *that very collection*. We need enough objects. And we need to know how much we paid to make their coordinates behave like whole numbers.

We will do the arithmetic, including all five size checks in the old inventory row C18. We will mark the points where it takes a deeper theorem to say that the objects exist or behave as required. A worked rectangle cannot supply those theorems.

## 1. What “short” and “independent” mean

An arrow $`(3,4)`$ takes you three squares right and four up. Its length is $`\sqrt{3^2+4^2}=5`$. Its **squared length** is 25. We often use the square to avoid taking roots.

Arrows $`(1,0)`$ and $`(2,0)`$ let you move only along one line. Whatever numbers $`a,b`$ you choose, their combination is $`(a+2b,0)`$. But $`(1,0)`$ and $`(0,1)`$ let you reach any $`(a,b)`$. The set of points you can reach by multiplying and adding is called the **span**. A list is independent when the only combination giving zero uses all zero coefficients. For the second pair this follows because $`(a,b)=(0,0)`$ forces both numbers to vanish.

A **basis** is an independent list reaching everything in the space. Its length as a list is the **dimension**. The plane has two dimensions. In a space with many coordinates the same tests work. In this proof the objects can be functions. Add their values point by point, or multiply every value by the same number, and they act like arrows.

A **linear map** respects those operations. If $`P`$ is linear, $`P(3v+2w)=3P(v)+2P(w)`$. This does not mean that $`P`$ preserves lengths. Even the map $`v\mapsto 5v`$ preserves the span of a line but multiplies squared lengths by 25. That distinction matters below.

## 2. What replaces area

Take $`v=(2,0)`$ and $`w=(1,3)`$. Base times perpendicular height is $`2\cdot3=6`$. The second arrow slants, so using its full length would give $`2\sqrt{10}`$, a little too much.

To compute the **dot product**, multiply corresponding coordinates and add. Here the product of $`v`$ with itself is 4, with $`w`$ is 2, and of $`w`$ with itself is 10. Put them in a square.

```math
\begin{pmatrix}4&2\\2&10\end{pmatrix}.
```

This is a Gram matrix. The determinant of a two-by-two square is the product on the main diagonal minus the other diagonal product. Here $`4\cdot10-2\cdot2=36`$, the square of 6. Why? For a horizontal arrow $`(a,0)`$ and a second arrow $`(b,c)`$, the calculation is

```math
a^2(b^2+c^2)-(ab)^2=a^2c^2.
```

The part along the first arrow cancels. To add a third direction, keep only the part sticking out of the plane already reached. Repeat. Each perpendicular part is at most as long as its original arrow, by Pythagoras. Hence squared volume is at most the product of squared lengths. This is the geometry of **Hadamard’s inequality**. For complex coordinates one conjugates the entries on one side of the dot product so that each squared length is real and nonnegative. The general identity between the Gram determinant and that product of perpendicular squares is an input from linear algebra. [The source for this use](milestone-02-abc-comparison-map.md).

## 3. Why a denominator costs twice

Consider a grid made of points with whole-number coordinates. Start with $`y=(1/2,0)`$ and complete the plane with $`z=(0,3)`$. Area is $`3/2`$, squared area $`9/4`$. Multiplying the first arrow by 2 clears the denominator. The cleared area is 3, squared area 9. The squared area has gone up by a factor of **four**.

The natural logarithm turns multiplication into addition. Write $`\log`$ for it. Scaling an arrow by 2 adds $`\log 2`$ to the logarithm of its length, but $`2\log 2`$ to that of its squared length. On the first arrow alone the initial log squared length is $`\log(1/4)=-2\log 2`$. One charge leaves $`-\log 2`$. Two leave zero, exactly the log squared length after clearing.

A **lattice** here plays the role of the grid. The actual proof tests integrality prime by prime. In the elementary example $`1/12`$, the denominator is $`2^2\cdot3`$. The local costs $`2\log 2`$ and $`\log 3`$ add to $`\log 12`$. For a family of arrows a matrix can change several arrows at once. Its determinant measures the volume factor. The proof bounds how many factors of each prime that determinant needs. It must use a single clearing matrix at the given prime place for all the allowed changes called twists. Separate cheap clearings for different twists would not give this promise.

Throughout this lesson **index cost** means the upper allowance for that sum of logarithms. **Covolume bound** means an upper bound on the log of a *squared* volume after the specified lift. Changing either convention halfway would change the calculation.

## 4. The letters we actually need

All later choices belong to one fixed set of data $`D`$. This means the same cutoffs, primes, weights, vector spaces, maps and measuring rules. In a worked exercise we may use smaller numbers. They are not examples of the entire construction.

| Symbol | Meaning here |
|---|---|
| $`U,S,T`$ | Full starting space, its restricted part and the destination |
| $`u,s,d`$ | Numbers of independent directions in those spaces, respectively |
| $`n`$ | Number of short independent arrows actually kept in $`T`$ |
| $`x,x_1,b`$ | The original cutoff, a much larger cutoff, and a much larger scale again |
| $`L,a,f,m,N`$ | $`\log b`$, $`xb`$, number of infinite places, number of lifts, and a large prime level |
| $`H,R`$ | A nonnegative main amount and the signed remainder $`m\,\mathrm{rem}`$ |
| $`E,F`$ | $`faL^3`$ and $`faL^4`$, so $`F=LE`$ |
| $`I`$ | $`10\log(1+2b^2)E`$, the eventual index allowance per target dimension |

The $`d`$ in this lesson is a **dimension**. In the prime-counting lesson the letter $`d`$ returns to its earlier use for an auxiliary prime. They need not be equal. We aim to prove $`R\le faL^5`$. This is an upper bound only. For example, $`-100\le3`$ is true although $`|-100|\le3`$ is false.

## 5. Step 21 first asks what a nearly complete family must cost

Suppose we already have $`n`$ independent arrows $`y`$ in a destination of dimension $`d`$, with $`n\ge(1-4/b^2)d`$. Let the log squared-volume allowance be $`c`$, and the index allowance be $`\Delta`$. These are two different measurements on the same arrows.

We need $`n'=d-n`$ extra directions. Ignore movement we can already make with $`y`$. For example, when $`y`$ reaches the horizontal axis, $`(4,3)`$ and $`(0,3)`$ give the same new vertical movement. Mathematicians call this ignoring of old directions passing to the **quotient**. Choose a basis of the new directions from the supplied auxiliary arrows and take the original representatives $`z`$. If a combination of $`y,z`$ vanishes, ignoring the old directions forces every coefficient of $`z`$ to vanish. Independence of $`y`$ forces the rest to vanish. There are now $`n+n'=d`$ independent arrows.

**What the earlier work must supply.** The lift must preserve independence. One regular family of twists must work at all the required places. The auxiliary arrows must span and must simultaneously obey their length and denominator bounds. The product formula for heights must apply. The [Step 21 source chapter](milestone-02-long-forms.md) and [its map](milestone-02-long-forms-map.md) identify the suppliers. Here is how their numbers combine.

A height bound keeps track of both ordinary sizes and prime denominators. It can be negative in the family convention used here. On nonzero rational numbers the model behind the product formula is easy to see. In $`12/5`$, the ordinary log size is $`2\log2+\log3-\log5`$. Accounting for the same prime factors with opposite signs cancels it exactly. The number-field and varying-family version used here requires the separate twisted-lattice theorem.

Call the squared volume of the completed lifted basis $`G_1`$ before a twist and $`G_\xi`$ after it. Write $`Z(1),Z(\xi)`$ for the corresponding factors by which the lift multiplies squared volume. The original basis is the same, so $`G_1/G_\xi=Z(1)/Z(\xi)`$. The scalar $`\gamma`$ used to make the added arrows integral is nonzero. Insert and undo its contribution:

```math
G_1=(|\gamma|^{2n'}G_\xi)(|\gamma|^{-2})^{n'}\,Z(1)/Z(\xi).
```

The first two powers cancel. The point of writing them separately is that the three factors have different known bounds.

1. The paired sides of the cleared Gram matrix cost at most $`2\Delta`$.
2. Undoing the scalar costs at most $`n'b`$. The bound per added arrow comes from $`2m^2tx_1\le b`$ in the [completion estimate](milestone-02-long-forms.md), with $`t`$ the auxiliary rank parameter.
3. The inverse ratio from all $`m`$ lifts has allowance at most $`d(b+F-H)`$. Each single-lift bound is $`d(F/m-kH_{\rm dir})`$. Adding $`m`$ copies gives $`d(F-mkH_{\rm dir})=d(F-H)`$. The chain scalar adds at most $`db`$.
4. At the ordinary complex measurements the original arrows cost at most $`c`$. Each added arrow costs at most $`2x_1^2b^2`$. The perpendicular-length argument lets us add their costs.

Independence and injectivity give $`G_1\ne0`$. The product-formula result says the combined allowances of this nonzero constant cannot have negative sum. Thus

```math
0\le c+2\Delta+n'(2x_1^2b^2+b)+d(b+F-H).
```

Since $`n'\le4d/b^2`$, the third term is at most

```math
(4d/b^2)(2x_1^2b^2+b)=d(8x_1^2+4/b)\le9dx_1^2\le db .
```

Indeed $`x_1\ge2`$ and $`b\ge x_1^{10^6}`$ give $`4/b\le x_1^2`$ and $`9x_1^2\le b`$. Also $`F=fxbL^4\ge b`$. Replace the two copies of $`db`$ by at most $`2dF`$. The resulting right side is at most $`c+2\Delta+3dF-dH`$. Because it bounds a nonnegative number from above, it too is nonnegative. Add $`dH-3dF`$ to both sides:

```math
\boxed{d(H-3F)\le c+2\Delta}.
```

This is Theorem C in the notation of Step 22. We still have to produce the family on which to use it.

## 6. Finding enough directions

The starting maps $`Q_g`$ are indexed by a finite list of allowed moves $`g`$. An earlier estimate makes the sum of squared matrix entries at least $`(1-\eta)u`$ for $`u>0,\eta<1`$. This is positive, so some output is nonzero. Since it belongs to $`T`$, $`d>0`$. Without this check later division could be illegal.

Suppose our arrows already span a subspace $`W`$ with $`\alpha d`$ dimensions. The number of missing dimensions is $`j=d-\alpha d`$. Let $`\epsilon=1/(8b^2)`$.

**Input from B.** For some move $`g`$, the space of starting arrows that land inside $`W`$ has dimension at most $`(1+\alpha+3\epsilon)u/2`$. This is a strong conclusion of the [second-moment argument](b-near-isometry-second-moment.md). It is not automatic for arbitrary maps.

Ignore the old directions. The starting arrows that land inside $`W`$ now become zero. Extend a basis of those arrows to a basis of the source. The remaining basis arrows map to independent new directions, since any combination landing inside $`W`$ would already be in the discarded space. Thus the gain is at least

```math
u-(1+\alpha+3\epsilon)u/2=(u/2)(1-\alpha-3\epsilon)
 =(u/2)(j/d-3\epsilon).
```

While $`j>16\epsilon d`$, we have $`3\epsilon<3j/(16d)`$. Subtraction leaves at least $`13j/(16d)`$. Multiplying by $`u/2`$ gives $`13uj/(32d)`$. Since $`13\cdot5=65>64=2\cdot32`$, this is at least $`2uj/(5d)`$.

Set $`r=2u/(5d)`$. Initially $`j=d`$ and $`16\epsilon=2/b^2<1`$, so the first gain is at least $`rd`$ and at most $`d`$. Hence $`0<r\le1`$. Every needed step leaves at most $`(1-r)j`$. Imagine a rule removing at least a quarter of what is missing. From 64 missing you would have at most 48, then 36, then 27. You multiply by three quarters each time.

In general $`1-r\le e^{-r}`$, from the tangent bound $`e^t\ge1+t`$. After $`k`$ steps, unless we have already stopped, we have at most $`de^{-kr}`$ missing. For this to be at most $`16\epsilon d`$ it suffices that $`kr\ge\log(1/(16\epsilon))`$. Divide by $`r>0`$ and round up. Then $`kr\le\log(b^2/2)+1`$, because rounding adds at most one step and $`r\le1`$.

Write $`\Sigma`$ for the moves we actually used. Using $`u=5rd/2`$, the number of moves times the source dimension is bounded by

```math
|\Sigma|u\le ku=(5d/2)kr
 \le(5d/2)(1+\log(b^2/2))\le5d\log(1+2b^2).
```

Both 1 and $`\log(b^2/2)`$ are at most $`\log(1+2b^2)`$ here. The full source reaches at least $`(1-2/b^2)d`$ dimensions.

## 7. What we lose by restricting the starting arrows

An earlier restriction theorem gives $`u-s\le fu/(N-1)`$. The scales give $`f\le b`$ and $`N-1\ge b^9`$, so $`u-s\le u/b^8`$. Each map can lose at most $`u-s`$ independent directions, since only that many starting basis arrows were discarded. Across all moves the loss is at most

```math
|\Sigma|(u-s)\le5d\log(1+2b^2)/b^8\le15dL/b^8\le2d/b^2.
```

For $`b\ge3`$, $`1+2b^2\le3b^2\le b^3`$. Taking logs gives $`3L`$ as an upper bound. Also $`2b^6=2e^{6L}\ge36L^2\ge15L`$, using the quadratic term of the exponential series for nonnegative input and $`L\ge128`$.

Two losses of at most $`2d/b^2`$ each leave at least $`(1-4/b^2)d`$ dimensions. The normalized maps $`P_g`$ differ on $`S`$ from $`Q_g`$ by a common nonzero scalar. Multiplying the inputs or outputs by its reciprocal recovers the same image space. For the lengths and denominators we use estimates for the normalized maps themselves.

## 8. The five C18 checks, with the shortcuts expanded

The [inventory, row 18 and its calculation below the table](milestone-02-size-consumer-inventory-20261201.md) groups five different inequalities. Here are the assumptions actually used. The [field construction](milestone-02-field-places-levels.md) supplies $`x\ge2`$, $`L\ge128`$, $`L^{100}\le x`$, $`x^{10^6}\le x_1`$, $`x_1^{10^6}\le b`$, and $`m\le2\sqrt{x}`$. The [level window](milestone-02-filling-sizes.md) gives $`N\ge b^{101}`$ and $`\log N\le30mL`$. We use $`1\le f\le b`$ from the field-size bounds. For the upper bound, the [tower estimate](milestone-02-product-span-sizes.md) bounds $`f`$ by $`x^{12}`$, and already $`b\ge x^{10^{12}}`$.

The numbers are enormous, but none has to be evaluated. If $`t\ge2`$, increasing a whole-number exponent by one at least doubles $`t`$ raised to that power. That observation is enough for most of the comparisons.

### Check 1. Rounding the prime exponents

The ceiling $`\lceil x_1\rceil`$ rounds upward. Since $`x_1\ge2`$, it is at most $`x_1+1\le2x_1`$. We want

```math
\lceil x_1\rceil x_1+\log N\le b.
```

Give the two terms half the allowance each.

* First, $`2x_1^2\le b/2`$. Multiply both sides by two. It suffices that $`4x_1^2\le x_1^{10^6}`$, and $`x_1^{10^6-2}\ge2^2=4`$.
* Next, $`L\le x`$ since $`1\le L\le L^{100}\le x`$. Thus $`\log N\le30mL\le60\sqrt{x}L\le60x^2`$. We need $`120x^2\le b`$. Already $`b\ge x^9`$, and $`x^7\ge128\ge120`$.

Add the two half allowances. Where did this odd-looking sum come from? Rounding a real exponent down loses less than 1. For base $`p`$ one lost power costs at most $`\log p`$ on the log scale. There are at most $`\lceil x_1\rceil`$ positive integers below $`x_1`$, and each relevant prime has $`\log p\le p\le x_1`$. The extra level prime costs at most $`\log N`$. Counting a duplicate twice would only increase the upper estimate.

### Check 2. Shortness survives normalization

The [formal calculation of A(a)](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L241-L285) starts with lifts of an already short spanning set. Call the weighted sum of local gains $`G_*`$. The underlying lift estimate and the projection add up to

```math
x^{99}+E+(H-R+2G_*+E).
```

The [normalizing factor](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L109-L148) satisfies $`\log c_B\le-G_*+E+b`$. The preceding rounding estimate supplied the $`b`$. Scaling **squared** length adds $`2\log c_B`$. Add its upper bound and collect terms:

```math
\begin{aligned}
 &x^{99}+E+H-R+2G_*+E-2G_*+2E+2b\\
 &=H-R+x^{99}+4E+2b .
\end{aligned}
```

Here the $`+2G_*`$ and $`-2G_*`$ cancel exactly. To reach $`H-R+F`$ we need $`x^{99}+4E+2b\le F`$.

Since $`x^{99}\le b\le fa`$, the left side is at most $`fa(3+4L^3)`$. Now $`L^4-4L^3=L^3(L-4)\ge3`$ for $`L\ge128`$. Hence $`3+4L^3\le L^4`$. Multiply by $`fa>0`$ to finish.

This verifies the arithmetic after the spanning theorem, the lift-size estimate, the local error bound and the normalized projection estimate have been supplied. It does not derive those four inputs.

### Check 3. At least half the starting dimensions survive

As $`b\ge3`$, $`N-1\ge b^{101}-1\ge b^9`$. Therefore

```math
f/(N-1)\le b/b^9=1/b^8\le1/2.
```

Thus $`u-s\le u/2`$. Add $`s`$ and subtract $`u/2`$ to obtain $`u/2\le s`$, or $`u\le2s`$.

### Check 4. At least half the destination dimensions survive

Since $`b\ge3`$, $`b^2\ge9\ge8`$ and $`4/b^2\le4/8=1/2`$. Our bound $`n\ge(1-4/b^2)d`$ will therefore imply $`n\ge d/2`$. This is a statement about the destination. The previous half bound concerned the source.

### Check 5. The final errors fit

We will arrive at $`8faL^4+40\log(1+2b^2)E`$. Use $`E=faL^3`$ and the previously proved $`\log(1+2b^2)\le3L`$:

```math
\begin{aligned}
 8faL^4+40\log(1+2b^2)E
 &\le8faL^4+40(3L)faL^3\\
 &=(8+120)faL^4\\
 &=128faL^4\\
 &\le LfaL^4=faL^5 .
\end{aligned}
```

The last comparison uses $`128\le L`$. A smaller lower bound on $`L`$ would require checking that step again.

## 9. Picking the actual arrows

Call $`H-R+F`$ by the shorter name $`\beta`$. Theorem A(a) supplies starting arrows integral at every prime place which span $`S`$. Every such chosen starting arrow $`\phi`$ satisfies

```math
\|\Theta_1P_g\phi\|_\sigma^2\le e^\beta
```

for **every** allowed $`g`$ and **every** conjugate measurement $`\sigma`$. Here $`\Theta_1`$ is the lift with no twist. A conjugate measurement applies an allowed change of the number coordinates before measuring. One familiar example of such a change is complex conjugation. The theorem demands the whole specified set, not just that one example.

Take the images of the short starting arrows for each selected move. Because the map is linear, these images span exactly what the maps reached on all of $`S`$. Select an image, then another outside the span so far, and continue until no image is outside. Every selection adds one independent direction. The destination has only $`d`$, so the process terminates. Keep a record $`y_i=P_{g_i}\phi_i`$ for every choice.

Why insist on the original arrows? Two unit arrows $`(1,0),(0,1)`$ span the plane. Replacing the first by $`(100,0)`$ leaves the plane unchanged and breaks the unit-length promise. Our choice retains every original promise. It gives

```math
(1-4/b^2)d\le n\le d .
```

For every conjugate measurement, squared volume is at most the product of the squared lengths, hence at most $`(e^\beta)^n=e^{n\beta}`$. We can use $`c=n\beta`$ in Step 21.

For integrality, the [local estimate](a-local-integrality-index.md) for a single move costs at most $`uE`$, hence at most $`2sE`$ by check 3. Group the selected arrows by their recorded moves. The clearing matrices fit side by side in separate diagonal blocks. Multiplying determinants adds their logarithms. A group with fewer arrows can still be charged the whole allowance for its move. The total therefore satisfies

```math
\Delta\le|\Sigma|(2sE)\le(5d\log(1+2b^2))\,2E=dI .
```

The crucial input is that the local matrices work simultaneously for the permitted twists with the stated prime allowances. We have used the local integrality result, not proved it by partitioning a list.

## 10. The comparison, one operation at a time

Step 21 applies with the **same** $`D,y,n`$, $`c=n\beta`$ and index upper allowance $`dI`$. Substituting gives

```math
d(H-3F)\le n(H-R+F)+2dI .
```

Open both brackets:

```math
dH-3dF\le nH-nR+nF+2dI.
```

Add $`nR`$ to both sides and subtract $`dH-3dF`$:

```math
nR\le n(H+F)-dH+3dF+2dI .
```

We know $`H\ge0,F>0`$, so $`n(H+F)\le d(H+F)`$. Use this upper bound only on that part:

```math
nR\le dH+dF-dH+3dF+2dI=4dF+2dI .
```

Do not replace $`n\beta`$ by $`d\beta`$ earlier. If $`\beta=-2,n=3,d=5`$, it would assert $`-6\le-10`$, which is false.

Check 4 gave $`n\ge d/2>0`$. Divide by $`n`$. Since $`4F+2I\ge0`$ and $`d/n\le2`$, we get

```math
R\le(d/n)(4F+2I)\le8F+4I
   =8faL^4+40\log(1+2b^2)E\le faL^5.
```

That last step is check 5. No absolute value was put around $`R`$.

## 11. A test that can actually fail

Use the chapter’s small exercise $`d=100,n=96,H=20,F=2,I=3`$. These test the comparison equation only. The lower side is $`100(20-6)=1400`$. The upper side is $`96(22-R)+600=2712-96R`$. Therefore $`1400\le2712-96R`$ means $`96R\le1312`$, or $`R\le41/3`$.

* At $`R=13`$, the upper side is $`96\cdot9+600=1464`$. It passes.
* At $`R=14`$, the upper side is $`96\cdot8+600=1368`$. It fails.
* The looser bound $`nR\le4dF+2dI`$ gives $`1344\le1400`$ at 14. It passes. Why can that happen? Replacing $`n(H+F)`$ by $`d(H+F)`$ added $`(100-96)22=88`$. The failure was only 32. We lost information in a valid direction.

**Try this.** Could a family for the length bound and a different family for the index bound be combined? Could you change the normalization after taking a basis? Could you infer $`R\ge-faL^5`$? All three answers are no. Look back at the two rectangles, the scaled arrow and the last inequality.

[Original Step 22](milestone-02-abc-comparison.md) · [Source map](milestone-02-abc-comparison-map.md) · [Formal comparison](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean#L87-L156) · [Next lesson](school-23.md)
