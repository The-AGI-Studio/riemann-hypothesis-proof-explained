# Can every test miss something real?

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

[Back to the common test](school-dependencies.md) · [The specialist argument](c23-separation-20261228.md)

Suppose you have a long row of boxes. You cannot see inside them. A machine tells you the total weight in any group of boxes you select. Could every reading say zero when some box contains something?

If you can weigh one box at a time, the answer is easy. Pick a box containing something. Its weight is positive. One reading has to reveal it.

Our mathematical machine is harder. A reading can combine positive and negative contributions. A total of zero could mean that everything is zero, or that two nonzero contributions cancelled. We need to rule out cancellation **in every available test at once**.

The word *separation* here means that at least one of our tests can tell any given nonzero object apart from zero. This lesson follows the actual argument. It marks each deeper fact we still have to prove elsewhere. The boxes and small numbers illustrate the logic.

## 1. Learn the rules of the readings

Suppose a hidden row is $`(3,-3)`$. Testing with $`(1,1)`$ means matching the entries, multiplying each pair and adding. We get $`3\times1+(-3)\times1=0`$. Testing with $`(1,0)`$ instead gives $`3\times1+(-3)\times0=3`$.

A function is a rule that gives a value at each input. Write y for the hidden function. Saying $`y=0`$ means **all** its values are zero. Our real tests multiply its value by two chosen factors and add up the contributions across a continuous space. Such a sum is called an integral. Its symbol is $`\int`$. The symbol at the end, such as $`dh`$, tells us which input varies and how we measure the pieces. A whole integral can equal zero even if its individual terms do not.

Start by assuming **every permitted reading is zero**. Any finite combination of these readings is still zero. For instance $`5\times0-7\times0=0`$.

**Needed fact 1.** A formula for this particular system of tests turns each of the local readings below into a sum of multiples of our original readings. It works because the permitted tests cover every required class and every basic polynomial in that class. The specialist note lists the size and symmetry conditions. We have not derived that formula here.

Let x be a starting position and h a move. Write $`xh`$ for the new position. Let e mean the move that does nothing. A permitted function K is made by adding fixed multiples of basic test functions viewed from x. The last factor v is a fixed function supplied by the construction. Fact 1 and the zero readings give

```math
\int y(xh)K(h)v(h)\,dh=0.
```

This holds for **every** x and each of its permitted choices of K. The multipliers making K may depend on x. They have to stay fixed while h varies.

## 2. Find a place where the function is large

Assume, in search of a contradiction, that y has at least one nonzero value.

The values can be complex numbers. Draw a complex number $`a+bi`$ as an arrow from the origin to $`(a,b)`$, where $`i^2=-1`$. Its size is $`\sqrt{a^2+b^2}`$ by Pythagoras. Its conjugate $`a-bi`$ reflects the arrow across the horizontal axis and keeps its size. Reflect twice and you return to the original arrow. Write a bar above a number to mean this reflection. Multiplying an arrow by its conjugate gives

```math
(a+bi)(a-bi)=a^2-b^2i^2=a^2+b^2.
```

For example $`3+4i`$ has size 5, and its product with $`3-4i`$ is 25.

Put $`Y=\overline y`$. The symmetry formula we will use applies to Y. When we take its conjugate later, we recover exactly the y in our zero reading.

**Needed fact 2.** The sizes of this particular function are bounded. Let S be their least upper bound, the lowest ceiling above all of them. S is positive since one value is nonzero. Some value must exceed $`S/2`$. Otherwise $`S/2`$ would be a lower ceiling. Choose such a position z. Call it a peak and put $`Z=|Y(z)|`$. Since $`Z>S/2`$, multiplying both sides by 2 gives $`2Z>S`$. Thus every value has size at most $`2Z`$. The function never needs to reach its ceiling.

## 3. Use the same target at all the peaks

Here are the exact estimates the earlier construction must supply.

- There is one target function T, with $`|T(h)|\le C`$ everywhere. Its value at the do-nothing move has size $`L=|T(e)|>0`$.
- A positive scale B is greater than 10. A known allowance $`P(h)`$ is at least 1 and $`P(e)=1`$.
- **Needed fact 3.** At every peak x, we can make a permitted function $`K_x`$ with

```math
|K_x(h)-T(h)|\le\delta P(h),\qquad \delta=\frac{2L}{B^{19}} .
```

There is a reason for the 19. The earlier construction starts with an error proportional to $`1/B^{20}`$. Its next estimate multiplies by B. Cancelling one B gives $`B/B^{20}=1/B^{19}`$. More precisely, the value L is a product of three positive numbers, say $`JUV`$. The error bound is

```math
2U\cdot\frac{V P(h)}{B^{20}}\cdot B J
 =\frac{2JUV}{B^{19}}P(h)
 =\frac{2L}{B^{19}}P(h).
```

The specialist proof identifies J as a squared-size integral, U as another peak size and V as the size of a particular coefficient. Their positivity matters. If L were zero, no contradiction would follow.

The model T stays the same. The way we approximate it is allowed to change. For example, 9.9 and 10.1 both miss 10 by at most 0.1, so the gap between them is at most 0.2. In general, for any two peaks, the distance between their answers is at most the sum of their distances from the common target. This is the triangle inequality.

## 4. Turn a full circle

A number of size one acts like a rotation when we multiply by it. Represent the fraction of a full turn by $`\theta`$ between 0 and 1. The move $`r_\theta`$ makes the prescribed rotation. A symmetry of Y says

```math
Y(zr_\theta)=\chi(\theta)Y(z),\qquad |\chi(\theta)|=1.
```

So $`|Y(zr_\theta)|=1\times Z=Z`$. Each rotated position is another peak. Write $`K_\theta`$ for a permitted approximation there. Let K be the one chosen at z, before turning. Since they approximate the same target,

```math
|K(h)-K_\theta(h)|\le\delta P(h)+\delta P(h)=2\delta P(h).
```

To compare readings, undo the known rotation by dividing by $`\chi(\theta)`$, then take the conjugate. This defines

```math
W_\theta(h)=\overline{Y(zr_\theta h)/\chi(\theta)} .
```

We can divide because a number of size one cannot be zero. Its reciprocal equals its conjugate because their product is 1. We still have $`|W_\theta(h)|\le2Z`$. Reflecting Y recovers y. The removed rotation depends only on the angle. It multiplies the whole zero reading by a constant and leaves it zero. Therefore

```math
\int W_\theta(h) K_\theta(h)v(h)\,dh=0 .
```

## 5. The error we must pay

Can we replace every $`K_\theta`$ by the fixed K for free? Try two angles. At the first, use reading row $`(1,0)`$ and test $`(0,1)`$. At the second, use row $`(0,1)`$ and test $`(1,0)`$. Both readings are zero. Keep the first test for both angles and the readings become 0 and 1. Their average is now $`1/2`$.

So subtract the zero reading at each angle. Suppress the common input h to save space.

```math
\int W_\theta K v
 =\int W_\theta K v-\int W_\theta K_\theta v
 =\int W_\theta(K-K_\theta)v .
```

The size of a sum is at most the sum of the sizes. The integral obeys the same rule. We already bounded the first factor by $`2Z`$ and the difference by $`2\delta P`$. Multiplying gives

```math
\left|\int W_\theta K v\right|\le4Z\delta\int P|v|.
```

**Needed fact 4.** There is a second fixed function u with $`u(e)=v(e)=1`$. Write $`I=\int|u|^2`$. The construction gives $`0<I<\infty`$ and $`\int P|v|\le BI`$. So every one of the fixed-test readings has size at most $`4Z\delta BI`$. Their average has size at most that number too.

## 6. Why a full turn brings back the value at the centre

On a clock face, average the four arrows pointing right, up, left and down. Opposite arrows cancel. Add the same arrow to all four before averaging. The four turning pieces still cancel, and the added arrow survives. This illustrates why averages can extract a fixed part.

**Needed fact 5.** For a particular class of functions A with the right symmetry, the full-turn average of $`A(r_\theta h)/\chi(\theta)`$ is $`u(h)A(e)`$. We need a theorem about complex functions for this. Four clock arrows do not prove it. The theorem also says $`u(r_\theta h)=\chi(\theta)u(h)`$. These facts apply separately to the function $`h\mapsto Y(zh)`$ and to $`A(h)=K(h)v(h)`$. The specialist note checks the symmetry required in both uses.

First use the rule on $`Y(zh)`$. At the do-nothing move the value is $`Y(z)`$. Reflecting the average gives the same answer as averaging the reflections, since reflection only changes the sign of each vertical coordinate. The average of $`W_\theta(h)`$ is therefore $`\overline{Y(z)}\,\overline{u(h)}`$.

Now use the rule on A to prove

```math
\int A(h)\overline{u(h)}\,dh=I A(e).
```

Why? Our way of measuring the moves does not change when every move is turned by a fixed angle. This invariance is built into the measure here. So turning the two factors together leaves the integral the same. At a fixed h, their turned product is

```math
A(r_\theta h)\overline{u(r_\theta h)}
 =A(r_\theta h)\overline{\chi(\theta)}\,\overline{u(h)}
 =\frac{A(r_\theta h)}{\chi(\theta)}\,\overline{u(h)} .
```

Average over the angle. The first part becomes $`u(h)A(e)`$. Multiply by $`\overline{u(h)}`$ to get $`|u(h)|^2 A(e)`$. Adding over h then gives $`I A(e)`$, as promised.

### Are we allowed to change the order of the sums?

Here is the finite idea. In a table with rows $`(2,3)`$ and $`(4,1)`$, adding by rows gives $`5+5=10`$. Adding by columns gives $`6+4=10`$. Dividing either total by two gives the average row total, 5.

For infinite sums, rearranging can be dangerous. We use a theorem called Fubini's theorem. For the continuous functions here it allows the swap if adding the **sizes** over both inputs gives a finite number. Its proof is still a prerequisite. Check its condition first.

1. We know $`|K(h)|\le C+\delta P(h)\le(C+\delta)P(h)`$ because $`P(h)\ge1`$.
2. So $`|W_\theta K v|\le2Z(C+\delta)P|v|`$. The right side has no angle in it. Its integral is at most $`2Z(C+\delta)BI`$, which is finite. Averaging it over one full turn keeps it the same.
3. That justifies taking the angle average of $`W_\theta A`$ first. Its value is $`\overline{Y(z)} A\overline u`$. The sum of its sizes is finite because the size of an average is at most the average of the sizes. Dividing by $`Z>0`$ gives a finite sum of sizes for $`A\overline u`$.
4. Turning both factors in that last product keeps its sum of sizes unchanged at each angle. So its average sum of sizes is finite as well. This justifies the swap used in the second calculation.

Only the single fixed K appears in these swaps. We have never had to average the many different choices of $`K_\theta`$.

## 7. The two answers cannot agree

We can now compute the average reading in two ways. Section 5 bounded its size by $`4Z\delta BI`$. Section 6 gives the following equality.

```math
\overline{Y(z)}\int A\overline u
 =\overline{Y(z)}IA(e)
 =\overline{Y(z)}IK(e).
```

The last equality uses $`A(e)=K(e)v(e)`$ and $`v(e)=1`$. The size is $`ZI|K(e)|`$. Therefore

```math
ZI|K(e)|\le4Z\delta BI .
```

We chose a peak with $`Z>0`$, and the squared-size integral I is positive. Dividing both sides by $`ZI`$ keeps the inequality pointing the same way. We get $`|K(e)|\le4\delta B`$.

At e, K misses T by at most $`\delta P(e)=\delta`$. Add this allowance to the bound for K. Substitute the earlier value of $`\delta`$.

```math
L=|T(e)|\le4\delta B+\delta=(4B+1)\frac{2L}{B^{19}}
 =\frac{8B+2}{B^{19}}L .
```

Can a positive number be at most a fraction of itself when the fraction is smaller than 1?

- Since $`B>10`$, certainly $`2\le B`$, so $`8B+2\le9B`$.
- Since $`B>0`$, $`9B<16B`$.
- The bottom number is $`B^{19}=B\cdot B^{18}`$. Even four of those 18 copies give at least $`2^4=16`$. The other 14 copies are each greater than 1. Thus $`16B\le B^{19}`$.
- So the top is smaller than the bottom. Multiplying the resulting fraction by positive L gives a number strictly below L. We have proved $`L\le\text{something smaller than }L`$, which is impossible.

Our starting assumptions were that y was nonzero and every test missed it. They cannot both be true if the five needed facts hold. **A nonzero y must give a nonzero reading in at least one test.**

## 8. Why this helps with the original question

A separate result says the space contains a nonzero y. Pick it. Pick one test that detects it. Put zero in all other slots. The gluing formula from the previous lesson says the same nonzero reading times a fixed nonzero number equals a product for each twist. No such product can have a zero factor. The proof is now allowed to divide by the relevant factor.

This explains one part of the comparison leading to the prime estimate. We still need the five facts above, the existence of y and the gluing formula. We have used complex numbers, integration and two rules for averaging. The explanations here show where these are used. They are not yet full courses proving those rules from school mathematics.

[Next, how to centre the prime sum](school-centring.md) · [Detailed argument and sources](c23-separation-20261228.md)
