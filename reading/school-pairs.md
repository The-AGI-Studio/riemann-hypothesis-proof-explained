# How small is the total error?

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

[Page 38](school-defect.md) needed two facts. First, if we measure a whole collection of errors, square their sizes and add, why is the answer small? Second, if we mix some of those errors with carefully chosen weights before measuring, why is that answer small too?

This lesson proves the first implication from earlier results. [The next lesson](school-weighted.md) proves the second. Whenever the proof needs a fact about the actual functions that we have yet to teach, the text says what the fact is and where it enters. You can check all the arithmetic below without accepting that the deeper facts have already been explained.

## An error you can measure at the kitchen table

Suppose two scales weigh the same three objects. They read 6, 10, 8 and 5, 12, 6. Subtract in the same order. The differences are $`1,-2,2`$. Add them and you get 1. That number hides how much the scales disagreed. Instead square the differences and add.

```math
1^2+(-2)^2+2^2=1+4+4=9 .
```

We call 9 the squared error. The length of this error list is its square root, 3. Signs no longer hide errors from each other.

In our problem each reading is a rectangular table of numbers, a matrix. Put its columns end to end to get one list. The **squared size** of a table A, written $`\|A\|^2`$, is the sum of the squared sizes of its entries. For a complex entry $`a+ib`$ use $`a^2+b^2`$. Stacking tables also gives one long list. Thus the squared size of the stack is the sum of the squared sizes of its tables.

Each move s gives two readings, the actual table $`P_s`$ and a model table $`B_s`$. The model keeps the terms coming from a special mathematical symmetry called the Bessel subgroup. Write $`E_s=P_s-B_s`$ for what remains. Our first target is

```math
\sum_{s\in\Omega}\|E_s\|^2\le {|H|u\over b^{12}} .
```

Here H is the finite group of special moves, $`|H|`$ is how many it contains, u counts the input directions and $`b\ge1000`$ is a scale fixed earlier. We call $`|H|u`$ the reference size I. The region $`\Omega`$ is defined next. The 12 is a target from the proof. We will keep enough detail to see how much room there is.

## Which moves should we count?

A move has two parts, one for each of two prime numbers. To picture this imagine a pair of clock faces. On the first clock we may turn the hand freely. On the other clock the hand must be in a position that occurs in some special move. A pair of positions is allowed when it passes that one test. These pairs form $`\Omega`$. Each special move belongs to it by using itself for the test. We can turn the free clock again without leaving the allowed region.

For example let both clocks have positions 0, 1 and 2. Suppose the special moves are $`(0,0),(1,0),(2,0)`$. Freeing the first clock permits exactly those three pairs. If we included $`(0,1)`$, it would fail the second-clock test. Actual moves can be matrices that must be multiplied in the correct order. Only the two-part structure of the picture is being used.

Here is the first connection to the real functions. A block of the actual table is a sum of contributions divided by a fixed positive number $`\nu`$, pronounced nu. The model uses the same rule on only the special contributions. Subtracting leaves precisely the complementary terms. Some entries are conjugated, which changes the sign of the imaginary part but preserves squared size. Dividing by $`\nu`$ divides squared size by $`\nu^2`$. For instance, a reading of 12 divided by 3 contributes $`144/9=16`$.

Inside our region, the terms left over can be reduced to a collection called T. Two imported results explain why. Some unwanted terms cancel in groups because their symmetry factors disagree. Other unwanted terms would require a nontrivial scalar multiple of a special move. At the fixed prime both special moves fix the first reference arrow. A scalar turning that arrow into itself must read as 1 there. A theorem about the chosen level forces such a scalar to be 1 everywhere. Thus the second kind cannot occur. The classification of the terms and that last theorem are deeper inputs.

## What is a meeting worth?

The fixed reference arrow lies in both the starting frame and its moved copy. A frame here is a list of reference arrows. The existence of one shared nonzero arrow gives what the proof calls a meeting.

There are f chosen places over the fixed prime p and a conjugate partner for each. A place is a way of reading the underlying numbers locally. The arithmetic construction supplies a meeting at each of these $`2f`$ places. Each contributes a factor p to the meeting product. Multiplying, we get at least $`z=p^{2f}`$. Let the other prime be q and put $`M=pq`$. Their sizes ensure $`q\le bp`$. Multiply by p to get $`M\le bp^2`$. Divide by b and raise to the positive power f.

```math
z=p^{2f}\ge(M/b)^f .
```

We shall need this gain for only one type of pair.

## Why we cannot throw away cross terms

For a few pages let k denote the source rank, a count of independent axes in an auxiliary construction. Let $`m=kf`$ for this calculation only. In the earlier volume argument m counted lifts. Set $`\tau=b^{m/4}`$, so $`\tau^4=b^m`$. It is convenient to use powers of this one number.

The infinite sum is easier to estimate after replacing the function by a version with a cutoff. We will charge for undoing that change later. For any one block of the cut table, a theorem about its terms gives

```math
\text{size of block before division}\le\nu(w_1+w_2+\cdots)
```

with nonnegative sizes $`w_a`$ for the contributing representatives. Representatives are the selected terms used to count a group of related contributions. The estimate includes that grouping.

Divide by $`\nu`$ and square. For two terms the answer is bounded by

```math
(w_1+w_2)^2=w_1^2+w_1w_2+w_2w_1+w_2^2.
```

At $`w_1=w_2=1`$ this gives 4. Counting just the two individual squares gives 2 and loses half the answer. For any list we must count **every ordered pair**, including a term paired with itself. With nonnegative terms an infinite sum means the least upper bound of all finite subtotals. Every finite collection of pairs fits inside the square of some finite list of terms. This justifies the same counting rule for the infinite sum.

We add over blocks. Keep both class labels attached, one for each side of the block. With those labels fixed, the first representative already determines its move s by reduction. Thus the same ordered pair with the same labels cannot reappear at a different move. We do not multiply by the number of moves again.

## How mathematics prices a pair

This is the densest step. Here is the entire rule we borrow, in parts. The [source register](two-errors-map-20261228.md) locates the proofs and identifies what still needs a lesson.

* Every representative has a positive number G called its gauge and a nonnegative allowance D determined by its cell. A cell is a group of terms of the same rank type. The size satisfies $`w^2\le\tau^4D/(n_p G^k)`$. The number $`n_p>0`$ is a common counting factor. It will cancel.
* Each pair has a positive discriminant $`\Delta\ge1`$, a number measuring the arithmetic size of its common lattice. For this pair the gauge product satisfies $`G_1G_2\ge(\Delta v)^2`$. The gain v depends on the case below. The theorem giving this inequality is an arithmetic input.
* Each term has a link, a linear space attached to the term. For each pair, let l be k minus the dimension of the common link. Thus $`0\le l\le k`$. For fixed l, a lattice counting theorem says that adding $`1/\Delta^k`$ for all eligible pairs and class labels gives at most $`n_p\tau^{l+2}`$. This count already includes both class labels. One needs the theorem only for l that actually occur. All our pairs satisfy its additional size cutoff by a separate bound.

Take D large enough for both terms of a pair. Multiply the two size bounds. The product of their denominators contains $`(G_1G_2)^k`$, at least $`(\Delta v)^{2k}`$. Since everything we divide by is positive, this gives

```math
(w_1w_2)^2\le{\tau^8D^2\over n_p^2(\Delta v)^{2k}}.
```

Take the nonnegative square root. Multiply the top and bottom by $`\tau^{l+2}`$.

```math
w_1w_2\le{\tau^4D\over n_p(\Delta v)^k}
 ={\tau^{l+6}D/v^k\over n_p\tau^{l+2}}\cdot{1\over\Delta^k}.
```

This exact arrangement leaves the factor from the counting theorem at the bottom. We now need one ceiling for the expression on top.

## Three cases cover every pair

Call the main allowance J. The original estimates give $`J\le(M/b^6)^m I`$ and every cell allowance is at most J. We are about to use the geometric facts about links and gains. The algebra after each fact is ours to check.

**Case 1. Equal links, lower cells.** The two terms are both lower when the links agree and one is lower. The common link then uses all k directions, so $`l=0`$. Use $`v=1`$ and $`D=I/\tau^{16}`$. Substitute to obtain

```math
\tau^{l+6}D/v^k=\tau^6 I/\tau^{16}=I/\tau^{10}.
```

**Case 2. Equal links, top cells.** Here $`l\le1`$ and the gain is the meeting product lower bound $`v=z`$. Use $`D=J`$. Since $`fk=m`$, the inequality $`z\ge(M/b)^f`$ gives $`z^k\ge(M/b)^m`$. Hence

```math
{\tau^{l+6}J\over z^k}
 \le\tau^7\,{(M/b^6)^m I\over(M/b)^m}
 =\tau^7 b^{-5m}I
 ={I\over\tau^{13}} .
```

The factors M cancel. The last equality uses $`b^{5m}=(\tau^4)^5=\tau^{20}`$, so the net denominator is $`\tau^{20-7}`$.

**Case 3. Different links.** Let h count how many directions a link loses in intersecting the other link. Here $`h\ge1`$. The rank estimate gives $`l\le h+1`$ and the gain is $`v=(M/2)^{hf}`$. Take $`D=J`$. Raising v to k gives $`(M/2)^{hm}`$. Therefore

```math
{\tau^{l+6}J\over v^k}\le\tau^7\left(\tau(2/M)^m\right)^h J.
```

Write $`X=\tau(2/M)^m`$. We have $`M\ge b^{19}\ge2b`$ and $`\tau\le\tau^4=b^m`$. Thus $`0<X\le(2b/M)^m\le1`$. When a number between 0 and 1 is multiplied by itself, the result cannot increase. So $`X^h\le X`$. It follows that

```math
\tau^7 X^h J
 \le\tau^8(2/M)^m(M/b^6)^m I
 =\tau^8(2/b^6)^m I
 \le\tau^8 b^{-5m}I
 ={I\over\tau^{12}}.
```

The second inequality uses $`2\le b`$. The final exponent is $`20-8=12`$.

## Counting once instead of three times

The three ceilings were $`I/\tau^{10}`$, $`I/\tau^{13}`$ and $`I/\tau^{12}`$. Since $`\tau\ge1`$, every pair satisfies the first ceiling. For one fixed l add the pair inequality over all three kinds **together**. The counting theorem gives

```math
\sum_{\text{pairs at }l}w_1w_2
 \le {I/\tau^{10}\over n_p\tau^{l+2}}\,
 \underbrace{\sum_{\text{pairs at }l}{1\over\Delta^k}}_{\le n_p\tau^{l+2}}
 \le {I\over\tau^{10}} .
```

There are at most $`k+1`$ possible values of l because we include both 0 and k. Thus the total normalized squared size C of the cut list satisfies

```math
C\le(k+1)I/\tau^{10}.
```

The saving comes from one common estimate for the entire collection of pairs. We kept every cross term.

## Paying for the cutoff

One more theorem bounds the difference between the full and cut functions. It controls the sum of the lengths of the difference blocks in one row at one move by $`\nu/(2b^{k^3 f})`$ before division by $`\nu`$. The analytic proof bounds the integral of a difference by the integral of its absolute size, then adds the tails. The actual estimate on those tails remains a lesson we owe.

Since lengths are nonnegative, the sum of their squares is at most the square of their sum. The extra cross terms in that square are nonnegative. Divide by $`\nu^2`$. This leaves at most $`1/(4b^{2k^3 f})`$ per row and move. The number of input class labels is at most u, because every class gives at least one axis. It is therefore at most $`I=|H|u`$. To count moves we can even use the whole group G.

The matrices have r rows and r columns. If there are p choices at each of the $`r^2`$ entries, there are $`p^{r^2}`$ tables. Requiring an inverse can only reduce that count. At each of the two primes there are f places in the group product. Hence $`|G|\le M^{r^2f}\le b^{23r^2f}`$ by $`M\le b^{23}`$. The rank assumptions give $`r\le2k`$ and $`k\ge2000`$. Therefore

```math
2k^3-23r^2\ge2k^3-92k^2=k^2(2k-92)\ge3k .
```

In the last step $`2k-92\ge3`$ and $`k^2\ge k`$. The total squared size Q of the change is at most

```math
Q\le {I\,b^{23r^2 f}\over4b^{2k^3 f}}
 \le {I\over4b^{3kf}}={I\over4\tau^{12}} .
```

## Put the two lists back together

There is one last trap. The full list equals the cut list plus the change. The squared sizes need not add. Take 3 and 4 pointing in the same direction. The combined length is 7. Its square is 49, larger than $`9+16=25`$. Instead add the bounds for **lengths** first. For any two lists, expansion of the square bounds the cross term by twice the product of lengths, using [the inner product estimate](school-independent.md). This gives the square of the sum of the lengths.

Consequently the full squared error U satisfies

```math
\sqrt U\le\sqrt C+\sqrt Q
 \le{\sqrt I\over\tau^5}
       \left(\sqrt{k+1}+{1\over2\tau}\right).
```

Squaring gives $`U\le I\lambda`$, where

```math
\lambda={1\over\tau^{10}}\left(\sqrt{k+1}+{1\over2\tau}\right)^2 .
```

To compare this with the target, use $`b\ge1000>4^4`$ and $`f\ge1`$. Thus $`\tau=b^{kf/4}\ge4^k`$. For $`k=1`$, $`4^k=2(k+1)`$. If $`4^k\ge2(k+1)`$, multiplying by 4 gives at least $`8(k+1)\ge2(k+2)`$. The inequality follows at every positive integer k.

In particular $`\sqrt{k+1}/\tau\le(k+1)/\tau\le1/2`$ and $`1/(4\tau^2)\le1/4`$. Expand the bracket squared. It is at most $`k+1+1/2+1/4\le k+2\le\tau^2`$. Hence

```math
U\le I/\tau^8=I/b^{2kf}\le I/b^{12},
```

since $`2kf\ge12`$. This proves the first bound from the listed inputs. [Now mix the errors before measuring them](school-weighted.md).
