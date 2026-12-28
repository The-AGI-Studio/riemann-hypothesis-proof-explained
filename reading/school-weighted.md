# Why mixing the errors still works

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

[The first estimate](school-pairs.md) bounded the total of many squares. Now we must multiply errors by certain numbers, add the results and **then** square the answer. The order matters.

Suppose two errors are $`3`$ and $`-3`$. Their squares add to 18. Give them weights 1 and $`-1`$. We get $`3-(-3)=6`$, whose square is 36. A claim that every mixture has smaller squared size than the original list would fail immediately.

Our weights obey two special rules. We will derive the required size control from those rules. There is also a second issue. If a list has a small average, one entry might still be large. We need to know why the particular entry we care about cannot hide in the average.

## A filter you can check with two numbers

Take a list $`(a,b)`$. Swap the entries and subtract the swapped list from the original. Divide by 2. The resulting list is

```math
\left({a-b\over2},{b-a\over2}\right).
```

Try it on $`(7,3)`$. The result is $`(2,-2)`$. Apply the filter again. We get $`((2+2)/2,(-2-2)/2)=(2,-2)`$. The filter keeps the part that is already a difference. The part it removed was $`(5,5)`$. The two parts are perpendicular, since $`2\cdot5+(-2)\cdot5=0`$. Their squared lengths are 8 and 50, adding to $`58=7^2+3^2`$.

For general a and b the removed part is $`((a+b)/2,(a+b)/2)`$. Its dot product with the kept part is zero because the kept coordinates are opposites. Thus the filter never increases squared length. Its weights are $`1/2,-1/2`$. We permit negative weights.

Doing a job twice with the same result as doing it once is called **idempotence**. This rule alone would not be enough. The map $`(a,b)\mapsto(a+2b,0)`$ also has this property, but sends $`(0,1)`$ to $`(2,0)`$. Its squared size grows from 1 to 4. We need to establish perpendicularity.

## The group of moves

The moves on the first, free clock form a group K. A group allows combining moves, has an identity move 1 that does nothing, and gives an inverse for each move. Composition is associative, so the parentheses in a triple product can move without changing the answer. The order of the moves themselves can matter.

The full group G includes both clocks. Write $`\phi(t)`$ for the move that does t on the free clock and leaves the other clock alone. Then $`\phi(t)\phi(v)=\phi(tv)`$. For every allowed position s in $`\Omega`$, the position $`s\phi(t)`$ is still allowed. Its fixed clock has not changed. Repeating with $`t^{-1}`$ undoes the change. So this operation rearranges every position in our list exactly once.

Let F be any list of tables, one for each allowed position. Define a rule $`R_t`$ by taking the table at the new position.

```math
(R_t F)(s)=F(s\phi(t)).
```

For illustration, if we number three positions 0, 1, 2 and t adds one modulo 3, the list $`(5,8,2)`$ becomes $`(8,2,5)`$. Its squared size stays $`25+64+4=93`$.

In the actual group,

```math
(R_t(R_v F))(s)=(R_v F)(s\phi(t))
 =F(s\phi(t)\phi(v))=F(s\phi(tv)).
```

Thus $`R_tR_v=R_{tv}`$. This checks the order even when the moves do not commute.

## Why the real filter is perpendicular

The proof supplies coefficients $`c_t`$, one for each free move. Write

```math
A=\sum_{t\in K}c_t R_t .
```

This says to make each rearranged list, multiply by its coefficient and add. The source gives these two rules for the coefficient list, called a central idempotent.

1. For each w the sum of the products $`c_t c_v`$ over all ordered pairs of moves with $`tv=w`$ equals $`c_w`$. Thus in $`A^2`$ we can collect terms with $`R_tR_v=R_w`$. The resulting coefficient is $`c_w`$, so $`A^2=A`$.
2. Relabelling each t by $`v t v^{-1}`$ leaves its coefficient unchanged. Consequently $`R_v A R_{v^{-1}}=A`$, by relabelling the sum. Multiply on the right by $`R_v`$. This gives $`R_v A=A R_v`$ for each v.

Use the [inner product and star rules](school-independent.md). An inner product here adds over every entry of every table. Moving a rearrangement from the first list in an inner product to the second undoes the rearrangement. Indeed, after renaming $`s\phi(t)`$ as w, the old s becomes $`w\phi(t^{-1})`$. Moving a coefficient from the first list to the second conjugates it. Thus the rule on the other side, called the adjoint, is

```math
A^*=\sum_t\overline{c_t} R_{t^{-1}} .
```

The second coefficient rule says A commutes with every rearrangement, including each inverse in this formula. Distributing multiplication over the sum gives $`AA^*=A^*A`$.

For any list x we now have

```math
\|Ax\|^2=\langle x,A^*Ax\rangle
 =\langle x,AA^*x\rangle=\|A^*x\|^2.
```

Take $`x=F-AF`$, the removed part. Applying A gives $`AF-A^2 F=0`$, using the first rule. The equality of squared lengths implies $`A^*x=0`$ as well. Therefore

```math
\langle AF,x\rangle=\langle F,A^*x\rangle=0.
```

The kept and removed parts really are perpendicular. Pythagoras now gives $`\|F\|^2=\|AF\|^2+\|x\|^2\ge\|AF\|^2`$. This proves the filter cannot increase the sum of the squares. We did not need to assume that the coefficients are positive or add to one.

## Why our one reading is repeated

We have bounded the entire list after filtering. The particular table we need is its reading at the identity,

```math
Y=\sum_{t\in K}c_t E_{\phi(t)} .
```

If this were the only copy, we could have a large reading surrounded by zeros. Here the symmetry creates exactly the repetitions that we need for the bound. We require at least one for each special move h in H. We count positions, so the tables at two of them may happen to agree.

First, three facts about the actual maps come from the construction.

* $`P_s=P^*U_sP`$. The move $`U_s`$ preserves inner products, so its adjoint is its inverse $`U_{s^{-1}}`$.
* On H the model tables $`B_h`$ preserve inner products, multiply according to the group rule and include the identity table. Off H the model is zero. Therefore $`B_s^*=B_{s^{-1}}`$ for every s. Indeed on H this is the inverse rule, and outside H both sides are zero because taking inverses cannot enter H from outside.
* For every s and special h, $`P_{sh}=P_s B_h`$. This is called right covariance. The source proves it by tracking what a special move does to the columns of the actual amplitude table. [The earlier amplitude argument](b-amplitude-identity-defect.md) gives that calculation. This is a substantive input about the functions.

Taking the adjoint reverses multiplication order. To see why, move A and then B across an inner product. The result is $`\langle ABx,y\rangle=\langle Bx,A^*y\rangle=\langle x,B^*A^*y\rangle`$. Hence $`P_s^*=P^*U_{s^{-1}}P=P_{s^{-1}}`$. For any h in H, the inverse of hs is $`s^{-1}h^{-1}`$, because multiplying these two expressions cancels first s and then h. Apply right covariance to that inverse and take adjoints:

```math
P_{hs}=(P_{s^{-1}h^{-1}})^*
       =(P_{s^{-1}}B_{h^{-1}})^*=B_hP_s .
```

For the model the same formula $`B_{hs}=B_h B_s`$ follows by the group rule on H. Outside H both sides vanish. Otherwise $`hs`$ in H would imply $`s=h^{-1}(hs)`$ in H as well. Subtract the two equations to get

```math
E_{hs}=B_h E_s .
```

Now use the actual list $`F(s)=E_s`$. Every $`h\phi(t)`$ in the following sum is allowed because the fixed clock has the position of h. Substitute the last equation, then distribute the common factor.

```math
(AF)(h)=\sum_t c_tE_{h\phi(t)}
         =\sum_t c_t B_hE_{\phi(t)}=B_hY.
```

Each column of Y keeps its length when $`B_h`$ acts. Adding the squares of the column lengths gives $`\|(AF)(h)\|^2=\|Y\|^2`$ for **every** h.

## Finish the second estimate

Write the comparisons in this order.

1. Add the equal squares over the $`|H|`$ special positions. This gives $`|H|\|Y\|^2`$.
2. Add all the other allowed positions. Squares cannot be negative, so the total can only increase.
3. Our filter calculation bounds that total by the total before filtering.
4. The first lesson bounds the unfiltered total by $`|H|u\lambda`$.

Together these say

```math
|H|\|Y\|^2
 \le\sum_{s\in\Omega}\|(AF)(s)\|^2
 \le\sum_{s\in\Omega}\|E_s\|^2
 \le |H|u\lambda .
```

The group contains at least the identity, so $`|H|>0`$. Divide both sides by exactly that number. Our second answer is

```math
\boxed{\|Y\|^2\le u\lambda\le u/b^{12}}.
```

We divided by the number of guaranteed repetitions. Dividing by the number of all allowed positions could give a false result.

For a check, let the free clock have four positions 0, 1, 2 and 3, with special positions 0 and 2. Use errors $`(3,0,-3,0)`$. Moving two positions negates the list. Weight the unchanged list by $`1/2`$ and the list shifted two places by $`-1/2`$, with the other weights zero. This leaves the list unchanged, just as the earlier difference filter keeps opposite entries. Its squared total is 18. The identity reading has square 9. The guaranteed two repetitions give $`18/2=9`$, exactly right. Dividing by all four positions would give $`18/4=4.5`$, which is too small. This example checks the counting step only.

## Return to page 38

At the identity $`P_1=P^*P`$ and $`B_1`$ is the identity table. Right covariance gives $`E_h=(P^*P-B_1)B_h`$. The right multiplication preserves squared size as shown on [page 38](school-defect.md). Thus the first estimate also gives $`\|P^*P-B_1\|^2\le u\lambda`$. The second estimate supplies the missing bound on the weighted table called V on that page. Pairing it with the identity of squared size u bounds the absolute trace by $`\sqrt u\sqrt{u/b^{12}}=u/b^6`$.

These arguments supply the two deductions from earlier results. The model trace still uses the separate theorem on averaged characters. The overlap of all moves in the counting argument is another estimate. The [mathematical proof](two-errors-20261228.md) and [register of prerequisites](two-errors-map-20261228.md) show which facts have yet to be explained from first principles.
