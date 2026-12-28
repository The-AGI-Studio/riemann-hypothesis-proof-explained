# How can we find enough different forms?

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

We need many forms which pass several tests together. A form here is a special function. The only feature of a function we use on this page is that we can add two functions and multiply by a fixed number, one value at a time. Think of each function as an arrow with many coordinates. We shall count genuinely new directions, then keep *those same arrows* for the length and arithmetic tests.

This is a earlier alternative deduction from two estimates in Levent Alpöge's work with Claude. The estimates themselves still need their deeper proofs in school language. The stronger numerical bounds on this page are our calculation. There is no claim of historical priority or of a Lean check of that calculation.

## A four-seat puzzle

Start with four empty seats in a circle. A ticket covers two neighbouring seats. You may rotate the ticket. Tickets covering seats 1 and 2, then 2 and 3, give only three different seats. Choosing 3 and 4 for the second ticket gives all four. Two tickets can be enough. Counting tickets alone cannot tell you how many seats you reached.

Arrows make the puzzle more interesting. If the arrows already collected are $`(1,0,0)`$ and $`(0,1,0)`$, then $`(3,7,0)`$ adds nothing. It is three times the first plus seven times the second. The arrow $`(3,7,1)`$ adds a direction because every old combination ends in zero. Subtracting the old part leaves $`(0,0,1)`$.

* The **span** consists of all sums of number-times-arrow expressions. A list is **independent** if the only way to get zero is to use zero for every multiplier. In a nontrivial relation, divide by any nonzero multiplier to express one arrow using the others.
* A **basis** is an independent list spanning the space. Its length is the dimension. To see why the count is fixed, start with a spanning list. Insert an independent arrow by replacing one old arrow with nonzero multiplier in its expansion. Solve that expansion for the removed arrow. The list still spans. At each insertion of a new independent arrow at least one still-original multiplier is nonzero, or earlier insertions would span the new arrow. Hence an independent list cannot be longer than a spanning one. Apply this in both directions to two bases.
* A **linear map** preserves addition and multiplication by numbers. It is enough to know the images of a basis. Write them as columns of a rectangular table called a matrix. A product of maps means apply the right one first. For example the two columns $`(1,2),(3,4)`$ send $`(2,1)`$ to $`(2+3,4+4)=(5,8)`$.

## The measuring rules

Coordinates can be complex numbers $`p+iq`$, with $`i^2=-1`$. Put a bar over one to reverse the sign of its imaginary part. Multiplying it by its conjugate gives $`p^2+q^2`$. Sum these squares down an arrow to get its **squared length**. The inner product of two arrows is the sum of each conjugated first coordinate times the matching second coordinate. Perpendicular means that sum is zero. Expanding the square of a sum of perpendicular arrows gives the sum of the squares, because both cross terms vanish.

Take a unit arrow v. The part of x along it is $`v\langle v,x\rangle`$. Subtract that part and take the inner product with v. The answer is zero because $`\langle v,v\rangle=1`$. Repeat for perpendicular unit arrows already chosen. Divide the remainder by its length if it is nonzero. Applying this to a basis produces perpendicular unit axes, an **orthonormal basis**. Starting with a basis of a smaller space and continuing gives axes adapted to that space. Keeping only the coordinates on its axes is the **orthogonal projection** onto it. It deletes some squares, so cannot increase length.

Three ways to check the arithmetic below follow.

1. The star on a matrix means interchange rows with columns and conjugate all entries. Expanding the two sums shows $`\langle Ax,y\rangle=\langle x,A^*y\rangle`$. A unitary change of axes preserves inner products. Thus $`U^*U=I`$, the identity, and reversing the change gives $`UU^*=I`$ too. A projection J keeps the same axes on a second use, so $`J^2=J=J^*`$.
2. Add the diagonal entries of a square matrix to get its trace. The diagonal sum of AB is the sum of $`A_{ij}B_{ji}`$ over every row i and column j. Interchange the order and it is the trace of BA. So we may move the first factor to the end, even with rectangular factors when both products are square. In particular a change of axes leaves trace unchanged since the change and its inverse cancel. In adapted axes a projection has one 1 for each retained axis, zeros elsewhere. Its trace counts them.
3. Write $`\|A\|_2^2`$ for the sum of the squared lengths of its columns, the Hilbert–Schmidt square. The diagonal of $`A^*A`$ lists these squares, so the sum is $`\operatorname{tr}(A^*A)`$. This also explains why changing perpendicular unit axes does not affect the answer. For two tables of the same shape,

```math
|\operatorname{tr}(A^*B)|\le\|A\|_2\|B\|_2 .
```

To prove it, put every entry into one long column. If the first column is zero the result reads zero at both sides. Otherwise divide it by its length and keep only the part of the second column along it. That part has length equal to the left side divided by the first length and cannot exceed the second length. Multiply back.

## What comes from the deeper mathematics?

Use u input axes, with $`u>0`$. Let P be the scaled Poincaré map. Its outputs live in a larger room. The projection E keeps the target T of dimension D. We have a finite group of allowed moves g. Its matrices $`U_g`$ preserve lengths and inner products. Performing h then g gives $`U_g U_h=U_{gh}`$. We can undo each move. Also $`EU_g=U_gE`$. Thus moving an arrow and then keeping the target part agrees with keeping that part first and moving it.

We may use only inputs in a particular space S, called the ramified source. It has dimension s. Use a real scale $`b\ge20`$, write $`L=\log b`$ for its natural logarithm. Here are the three precise numerical imports. The bar over a collection of numbers below means their ordinary average over the moves.

1. At most $`u/b^8`$ input directions are lost, so $`u-s\le u/b^8`$.
2. For **every** input subspace X, if J keeps just X then

```math
\|EPJ\|_2^2\ge\dim X-5u/b^4 .
```

This says almost all the expected squared length survives in total. Taking all input axes gives a positive answer. Thus $`D>0`$.
3. The average squared overlap obeys

```math
D\,\operatorname{avg}_g\|P^*U_gP\|_2^2\le(1+9/b^4)u^2 .
```

Without this test every move could land in the same tiny corner. In the four-seat puzzle take P to insert two coordinates at seats 1 and 2, E to keep all four. The four squared overlaps are 2, 1, 0, 1. Their average is 1, and $`4\cdot1=2^2`$. Allow only the identity move instead. The left side is 8 and the permitted right side is less than 5. The first two tests can still hold.

The second test follows, for instance, from the following two deeper bounds at this scale. If $`\|P^*P-I\|_2^2\le u/b^{12}`$, taking its inner product with J loses at most $`\sqrt u\sqrt u/b^6=u/b^6`$, since $`\|J\|_2^2=\dim X\le u`$. Expanding the trace gives $`\|PJ\|_2^2-\dim X`$. Removing a perpendicular bad part of total squared size at most $`4u/b^4`$ loses at most this much on X. Add the losses and use $`b^{-6}\le b^{-4}`$. For the third test the source bounds D by group size times a positive degree times a positive mass. It bounds the sum of overlaps by $`(1+9/b^4)u^2`$ divided by that same degree and mass. Multiply the bounds and divide by group size. The common positive factors cancel. Deriving those analytic inputs is a separate obligation.

## A way to count the empty directions

For each move put $`A_g=U_gP`$. Average the square tables $`A_g A_g^*`$ entry by entry to form M. Each table equals its own star. For any output projection J, cycling factors gives

```math
\operatorname{tr}(JM)=\operatorname{avg}_g\|JA_g\|_2^2 .
```

Indeed, the square on the right uses $`A_g^*J^*JA_g=A_g^*JA_g`$. With $`J=E`$ the right side is $`\|EP\|_2^2`$ by commutation and preservation of lengths. Therefore $`\operatorname{tr}(EM)\ge(1-5/b^4)u`$.

Multiply the average by itself, just as squaring $`(a+b)/2`$ gives all four ordered products divided by four. Tracing each term and moving the first factor to the end gives

```math
\|M\|_2^2
 =\operatorname{avg}_{g,h}\operatorname{tr}(A_g^* A_h A_h^* A_g)
 =\operatorname{avg}_{g,h}\|P^*U_{g^{-1}h}P\|_2^2
 \le (1+9/b^4)u^2/D .
```

For fixed g, as h runs over the group, undoing g simply reorders the list. That explains the last use of the third test.

If the input were spread evenly over T, the table would be $`uE/D`$. Measure the error from that ideal. The ordinary square rule, the two estimates above and $`\|E\|_2^2=D`$ give

```math
\|M-uE/D\|_2^2
 \le {u^2\over D}\{1+9/b^4-2(1-5/b^4)+1\}
 ={19u^2\over Db^4}.
```

Here 19 comes from $`9+2\cdot5`$.

Suppose W is the span we already have inside T. Write r for the fraction of target directions missing. Let F keep W and Q keep the missing perpendicular part of T. Then $`E=F+Q`$ and $`\|Q\|_2^2=rD`$. Multiply the error table against Q. By the measuring rule its trace in absolute value is at most

```math
\sqrt{rD}\sqrt{19u^2/(Db^4)}=u\sqrt{19r}/b^2 .
```

Since $`QE=Q`$, the ideal share is $`ur`$. So the missing part receives at least $`u(r-\sqrt{19r}/b^2)`$ on average. The entire target receives at most

```math
\sqrt D\,\|M\|_2\le u\sqrt{1+9/b^4}\le u(1+9/(2b^4)).
```

Square the last two nonnegative expressions to check the last inequality. Subtract the lower bound for the missing part. Some move g must satisfy

```math
\|FA_g\|_2^2\le u(1-r+\sqrt{19r}/b^2+9/(2b^4)).
```

Otherwise every term would exceed the bound on its own average.

## Turn length into independent arrows

For this one g, let X consist of inputs whose kept output $`EA_g x`$ already lies in W. On X, $`FA_g x=EA_g x=U_g EPx`$. Choose input axes starting with X. The second numerical test and the fact that dropping the remaining columns removes only nonnegative squares give

```math
\dim X-5u/b^4\le\|FA_g\|_2^2 .
```

This is why the second test had to cover *every* subspace. We learned which X we needed only after choosing g.

Now use the allowed space S. The map $`QA_g`$ on S sends exactly $`S\cap X`$ to zero. Start a basis of S with a basis of this intersection. The remaining images span the output and are independent, because a combination giving zero would put that same combination of remaining inputs in the starting span. There are therefore $`s-\dim(S\cap X)`$ new directions after we ignore W. This is also the increase in dimension on adjoining the kept outputs to W. Subtract the W parts to see both spans agree after adjoining W.

Use $`s\ge u-u/b^8`$ and $`\dim(S\cap X)\le\dim X`$. Our gain is at least

```math
u\left(r-{\sqrt{19r}\over b^2}-{19\over2b^4}-{1\over b^8}\right).
```

If $`r>1/b^2`$, divide the three losses by r. Together they are at most

```math
{\sqrt{19}\over b}+{19\over2b^2}+{1\over b^6}
 \le {4.4\over20}+{10\over400}=0.245<1/4.
```

We used $`4.4^2>19`$ and $`b^{-6}\le b^{-2}/2`$. Thus a move adds at least $`3ur/4`$ directions while the test is running.

## Why only a few moves are needed

Start with nothing, so $`r=1`$. The first gain cannot exceed D. Therefore $`0<z=3u/(4D)\le1`$. A gain of $`3ur/4`$ removes at least zr of the **whole** target from the missing share, leaving at most $`r(1-z)`$. A used move cannot add another direction, so each successful choice is new.

Write $`\exp(t)`$ for the exponential function and log for its inverse. For $`0\le z<1`$ the series $`1+z+z^2/2!+\cdots`$ is at most $`1+z+z^2+\cdots=1/(1-z)`$. Invert to get $`1-z\le\exp(-z)`$. At $`z=1`$ the left side is zero. Repeating the estimate j times leaves at most $`\exp(-jz)`$ unless we have already stopped. Taking j equal to $`2L/z`$ rounded up gives at most $`\exp(-2L)=1/b^2`$. The exponential series, its multiplication rule and its inverse are prerequisites here.

Call the set of chosen moves G, its size k, and the final dimension n. Since rounding up adds at most one,

```math
n\ge(1-b^{-2})D,\qquad
 ku\le(2L/z+1)u={4D\over3}(2L+z)\le {4D\over3}(1+2L).
```

For a count example alone, D equal to 1,200 and b equal to 20 permit at most three missing directions. This example does not meet the later large-log conditions.

The source has a change of coordinates at the input and fixed nonzero multiples in its actual normalized maps. An invertible change carries the allowed subspace along with it. Multiplying a space by a nonzero number preserves the space, since division reverses it. Thus the same moves work for the normalized images of the ramified forms. This says nothing yet about the **lengths** after multiplication. We must prove those separately.

[Next, keep the very same forms](school-inequality.md). [Source and dependency guide](forms-bridge-20261228.md).
