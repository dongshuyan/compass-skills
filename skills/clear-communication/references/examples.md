# Worked examples

These examples use invented situations. Each edit turns on something the reader needs to know at that point.

## Which record can answer the question?

A visitor asks who made a bowl. The catalogue names its donor, and the maker field is blank.

> The catalogue leaves the bowl’s maker unidentified. It lists Ana Vale as the donor.

Opening with Ana’s name alone would invite the visitor to read a donation credit as a maker credit. The first sentence answers as far as this particular record allows.

## Who needs to act?

A workshop has issued two kinds of passes. Friday is the exchange deadline for blue passes. Green passes already admit their holders.

> Blue-pass holders must exchange their passes by Friday to enter the workshop. Green-pass holders can enter with their current passes.

A blue-pass holder can stop after the first sentence and still act correctly. The second sentence resolves the other group’s case.

## 从一个具体细节引出下一问

读者想知道套色版画为什么要给纸定位。这里先解释颜色怎样落到纸上，再解释定位的作用。

> 这幅版画要把两块版上的颜色印到同一张纸上，定位是为了让两次印出的图形对齐。第一块版印红色花瓣，第二块版印黑色轮廓。
>
> 印黑色轮廓时，怎么找回花瓣的位置？印第一遍前，印工先在台面上标出纸角的位置。换版后，把纸角放回标记处，轮廓就能落在预定的位置。

读到“黑色轮廓”时，读者已经知道花瓣在纸上了，因此有理由关心第二遍怎么对准。若在这里插入油墨配方，即使加上“接下来”，也会打断这个问题。

## What did the check establish?

A librarian has checked the map drawer for a missing chart. The chart was absent there. A second cabinet still awaits inspection.

> I checked the map drawer and found no chart there. The second cabinet still needs checking.

If the inspection has only begun, the opening changes to “I’m checking the map drawer for the chart.” The empty drawer is a finding only after inspection. Neither update settles whether the library holds the chart elsewhere.

## Keep a machine-readable decision usable

A gallery accepts framed prints for an exhibition. A submission record describes a print but leaves framing unspecified. The recipient requests only JSON with `decision` followed by `reason`. The complete response would be the line below, without the surrounding document formatting.

    {"decision":"Eligibility is undetermined","reason":"The record does not say whether the print is framed."}

The decision field can stand alone. Its reason identifies the missing fact without treating a blank entry as a failed requirement.
