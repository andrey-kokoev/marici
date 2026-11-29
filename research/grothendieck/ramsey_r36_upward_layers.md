# The upward layers of the 17-label filling

`a+` means that the new pair `ra` is positive. Each line is a demand; all lines in a layer must hold. Each layer eliminates one more cell.

## Layer 0 — new pair cells

```text
a? b? c? d? e? f? g? h? i? j? k? l? m? n? o? p? q?
```

## Layer 1 — initial demands

```text
e- or f-
d- or g-
b- or h-
e- or h-
c- or i-
d- or i-
a- or j-
f- or j-
h- or j-
i- or j-
c- or k-
f- or k-
g- or k-
h- or k-
b- or l-
f- or l-
g- or l-
i- or l-
c- or m-
e- or m-
g- or m-
j- or m-
b- or n-
d- or n-
f- or n-
m- or n-
a- or o-
e- or o-
g- or o-
i- or o-
n- or o-
a- or p-
c- or p-
d- or p-
h- or p-
l- or p-
a- or q-
b- or q-
d- or q-
e- or q-
k- or q-
a+ or b+ or c+ or d+ or e+
a+ or b+ or c+ or d+ or f+
a+ or b+ or c+ or e+ or g+
a+ or b+ or c+ or f+ or g+
a+ or c+ or d+ or f+ or h+
a+ or c+ or f+ or g+ or h+
a+ or b+ or e+ or g+ or i+
a+ or b+ or f+ or g+ or i+
a+ or f+ or g+ or h+ or i+
b+ or c+ or d+ or e+ or j+
b+ or c+ or e+ or g+ or j+
a+ or b+ or d+ or e+ or k+
a+ or b+ or e+ or i+ or k+
b+ or d+ or e+ or j+ or k+
a+ or c+ or d+ or e+ or l+
a+ or c+ or d+ or h+ or l+
c+ or d+ or e+ or j+ or l+
a+ or d+ or e+ or k+ or l+
d+ or e+ or j+ or k+ or l+
a+ or b+ or d+ or f+ or m+
a+ or d+ or f+ or h+ or m+
a+ or b+ or f+ or i+ or m+
a+ or f+ or h+ or i+ or m+
a+ or b+ or d+ or k+ or m+
a+ or b+ or i+ or k+ or m+
a+ or d+ or h+ or l+ or m+
a+ or d+ or k+ or l+ or m+
a+ or c+ or e+ or g+ or n+
a+ or c+ or g+ or h+ or n+
a+ or e+ or g+ or i+ or n+
a+ or g+ or h+ or i+ or n+
c+ or e+ or g+ or j+ or n+
a+ or e+ or i+ or k+ or n+
a+ or c+ or e+ or l+ or n+
a+ or c+ or h+ or l+ or n+
c+ or e+ or j+ or l+ or n+
a+ or e+ or k+ or l+ or n+
e+ or j+ or k+ or l+ or n+
b+ or c+ or d+ or f+ or o+
c+ or d+ or f+ or h+ or o+
b+ or c+ or d+ or j+ or o+
b+ or d+ or j+ or k+ or o+
c+ or d+ or h+ or l+ or o+
c+ or d+ or j+ or l+ or o+
d+ or j+ or k+ or l+ or o+
b+ or d+ or f+ or m+ or o+
d+ or f+ or h+ or m+ or o+
b+ or d+ or k+ or m+ or o+
d+ or h+ or l+ or m+ or o+
d+ or k+ or l+ or m+ or o+
b+ or e+ or g+ or i+ or p+
b+ or f+ or g+ or i+ or p+
b+ or e+ or g+ or j+ or p+
b+ or e+ or i+ or k+ or p+
b+ or e+ or j+ or k+ or p+
b+ or f+ or i+ or m+ or p+
b+ or i+ or k+ or m+ or p+
e+ or g+ or i+ or n+ or p+
e+ or g+ or j+ or n+ or p+
e+ or i+ or k+ or n+ or p+
e+ or j+ or k+ or n+ or p+
b+ or j+ or k+ or o+ or p+
b+ or f+ or m+ or o+ or p+
b+ or k+ or m+ or o+ or p+
c+ or f+ or g+ or h+ or q+
f+ or g+ or h+ or i+ or q+
f+ or h+ or i+ or m+ or q+
c+ or g+ or h+ or n+ or q+
g+ or h+ or i+ or n+ or q+
c+ or g+ or j+ or n+ or q+
c+ or h+ or l+ or n+ or q+
c+ or j+ or l+ or n+ or q+
c+ or f+ or h+ or o+ or q+
c+ or h+ or l+ or o+ or q+
c+ or j+ or l+ or o+ or q+
f+ or h+ or m+ or o+ or q+
h+ or l+ or m+ or o+ or q+
f+ or g+ or i+ or p+ or q+
f+ or i+ or m+ or p+ or q+
g+ or i+ or n+ or p+ or q+
g+ or j+ or n+ or p+ or q+
f+ or m+ or o+ or p+ or q+
```

## Layer 2 — after eliminating a

```text
e- or f-
d- or g-
b- or h-
e- or h-
c- or i-
d- or i-
f- or j-
h- or j-
i- or j-
c- or k-
f- or k-
g- or k-
h- or k-
b- or l-
f- or l-
g- or l-
i- or l-
c- or m-
e- or m-
g- or m-
j- or m-
b- or n-
d- or n-
f- or n-
m- or n-
e- or o-
g- or o-
i- or o-
n- or o-
c- or p-
d- or p-
h- or p-
l- or p-
b- or q-
d- or q-
e- or q-
k- or q-
b+ or c+ or d+ or e+ or j-
b+ or c+ or d+ or e+ or o-
b+ or c+ or d+ or e+ or p-
b+ or c+ or d+ or e+ or q-
b+ or c+ or d+ or f+ or j-
b+ or c+ or d+ or f+ or o-
b+ or c+ or d+ or f+ or p-
b+ or c+ or d+ or f+ or q-
b+ or c+ or e+ or g+ or j-
b+ or c+ or e+ or g+ or o-
b+ or c+ or e+ or g+ or p-
b+ or c+ or e+ or g+ or q-
b+ or c+ or f+ or g+ or j-
b+ or c+ or f+ or g+ or o-
b+ or c+ or f+ or g+ or p-
b+ or c+ or f+ or g+ or q-
c+ or d+ or f+ or h+ or j-
c+ or d+ or f+ or h+ or o-
c+ or d+ or f+ or h+ or p-
c+ or d+ or f+ or h+ or q-
c+ or f+ or g+ or h+ or j-
c+ or f+ or g+ or h+ or o-
c+ or f+ or g+ or h+ or p-
c+ or f+ or g+ or h+ or q-
b+ or e+ or g+ or i+ or j-
b+ or e+ or g+ or i+ or o-
b+ or e+ or g+ or i+ or p-
b+ or e+ or g+ or i+ or q-
b+ or f+ or g+ or i+ or j-
b+ or f+ or g+ or i+ or o-
b+ or f+ or g+ or i+ or p-
b+ or f+ or g+ or i+ or q-
f+ or g+ or h+ or i+ or j-
f+ or g+ or h+ or i+ or o-
f+ or g+ or h+ or i+ or p-
f+ or g+ or h+ or i+ or q-
b+ or c+ or d+ or e+ or j+
b+ or c+ or e+ or g+ or j+
b+ or d+ or e+ or j- or k+
b+ or d+ or e+ or k+ or o-
b+ or d+ or e+ or k+ or p-
b+ or d+ or e+ or k+ or q-
b+ or e+ or i+ or j- or k+
b+ or e+ or i+ or k+ or o-
b+ or e+ or i+ or k+ or p-
b+ or e+ or i+ or k+ or q-
b+ or d+ or e+ or j+ or k+
c+ or d+ or e+ or j- or l+
c+ or d+ or e+ or l+ or o-
c+ or d+ or e+ or l+ or p-
c+ or d+ or e+ or l+ or q-
c+ or d+ or h+ or j- or l+
c+ or d+ or h+ or l+ or o-
c+ or d+ or h+ or l+ or p-
c+ or d+ or h+ or l+ or q-
c+ or d+ or e+ or j+ or l+
d+ or e+ or j- or k+ or l+
d+ or e+ or k+ or l+ or o-
d+ or e+ or k+ or l+ or p-
d+ or e+ or k+ or l+ or q-
d+ or e+ or j+ or k+ or l+
b+ or d+ or f+ or j- or m+
b+ or d+ or f+ or m+ or o-
b+ or d+ or f+ or m+ or p-
b+ or d+ or f+ or m+ or q-
d+ or f+ or h+ or j- or m+
d+ or f+ or h+ or m+ or o-
d+ or f+ or h+ or m+ or p-
d+ or f+ or h+ or m+ or q-
b+ or f+ or i+ or j- or m+
b+ or f+ or i+ or m+ or o-
b+ or f+ or i+ or m+ or p-
b+ or f+ or i+ or m+ or q-
f+ or h+ or i+ or j- or m+
f+ or h+ or i+ or m+ or o-
f+ or h+ or i+ or m+ or p-
f+ or h+ or i+ or m+ or q-
b+ or d+ or j- or k+ or m+
b+ or d+ or k+ or m+ or o-
b+ or d+ or k+ or m+ or p-
b+ or d+ or k+ or m+ or q-
b+ or i+ or j- or k+ or m+
b+ or i+ or k+ or m+ or o-
b+ or i+ or k+ or m+ or p-
b+ or i+ or k+ or m+ or q-
d+ or h+ or j- or l+ or m+
d+ or h+ or l+ or m+ or o-
d+ or h+ or l+ or m+ or p-
d+ or h+ or l+ or m+ or q-
d+ or j- or k+ or l+ or m+
d+ or k+ or l+ or m+ or o-
d+ or k+ or l+ or m+ or p-
d+ or k+ or l+ or m+ or q-
c+ or e+ or g+ or j- or n+
c+ or e+ or g+ or n+ or o-
c+ or e+ or g+ or n+ or p-
c+ or e+ or g+ or n+ or q-
c+ or g+ or h+ or j- or n+
c+ or g+ or h+ or n+ or o-
c+ or g+ or h+ or n+ or p-
c+ or g+ or h+ or n+ or q-
e+ or g+ or i+ or j- or n+
e+ or g+ or i+ or n+ or o-
e+ or g+ or i+ or n+ or p-
e+ or g+ or i+ or n+ or q-
g+ or h+ or i+ or j- or n+
g+ or h+ or i+ or n+ or o-
g+ or h+ or i+ or n+ or p-
g+ or h+ or i+ or n+ or q-
c+ or e+ or g+ or j+ or n+
e+ or i+ or j- or k+ or n+
e+ or i+ or k+ or n+ or o-
e+ or i+ or k+ or n+ or p-
e+ or i+ or k+ or n+ or q-
c+ or e+ or j- or l+ or n+
c+ or e+ or l+ or n+ or o-
c+ or e+ or l+ or n+ or p-
c+ or e+ or l+ or n+ or q-
c+ or h+ or j- or l+ or n+
c+ or h+ or l+ or n+ or o-
c+ or h+ or l+ or n+ or p-
c+ or h+ or l+ or n+ or q-
c+ or e+ or j+ or l+ or n+
e+ or j- or k+ or l+ or n+
e+ or k+ or l+ or n+ or o-
e+ or k+ or l+ or n+ or p-
e+ or k+ or l+ or n+ or q-
e+ or j+ or k+ or l+ or n+
b+ or c+ or d+ or f+ or o+
c+ or d+ or f+ or h+ or o+
b+ or c+ or d+ or j+ or o+
b+ or d+ or j+ or k+ or o+
c+ or d+ or h+ or l+ or o+
c+ or d+ or j+ or l+ or o+
d+ or j+ or k+ or l+ or o+
b+ or d+ or f+ or m+ or o+
d+ or f+ or h+ or m+ or o+
b+ or d+ or k+ or m+ or o+
d+ or h+ or l+ or m+ or o+
d+ or k+ or l+ or m+ or o+
b+ or e+ or g+ or i+ or p+
b+ or f+ or g+ or i+ or p+
b+ or e+ or g+ or j+ or p+
b+ or e+ or i+ or k+ or p+
b+ or e+ or j+ or k+ or p+
b+ or f+ or i+ or m+ or p+
b+ or i+ or k+ or m+ or p+
e+ or g+ or i+ or n+ or p+
e+ or g+ or j+ or n+ or p+
e+ or i+ or k+ or n+ or p+
e+ or j+ or k+ or n+ or p+
b+ or j+ or k+ or o+ or p+
b+ or f+ or m+ or o+ or p+
b+ or k+ or m+ or o+ or p+
c+ or f+ or g+ or h+ or q+
f+ or g+ or h+ or i+ or q+
f+ or h+ or i+ or m+ or q+
c+ or g+ or h+ or n+ or q+
g+ or h+ or i+ or n+ or q+
c+ or g+ or j+ or n+ or q+
c+ or h+ or l+ or n+ or q+
c+ or j+ or l+ or n+ or q+
c+ or f+ or h+ or o+ or q+
c+ or h+ or l+ or o+ or q+
c+ or j+ or l+ or o+ or q+
f+ or h+ or m+ or o+ or q+
h+ or l+ or m+ or o+ or q+
f+ or g+ or i+ or p+ or q+
f+ or i+ or m+ or p+ or q+
g+ or i+ or n+ or p+ or q+
g+ or j+ or n+ or p+ or q+
f+ or m+ or o+ or p+ or q+
```

## Layer 3 — after eliminating b

```text
e- or f-
d- or g-
e- or h-
c- or i-
d- or i-
f- or j-
h- or j-
i- or j-
c- or k-
f- or k-
g- or k-
h- or k-
f- or l-
g- or l-
i- or l-
c- or m-
e- or m-
g- or m-
j- or m-
d- or n-
f- or n-
m- or n-
e- or o-
g- or o-
i- or o-
n- or o-
c- or p-
d- or p-
h- or p-
l- or p-
d- or q-
e- or q-
k- or q-
c+ or d+ or e+ or j- or l-
c+ or d+ or e+ or j- or n-
c+ or d+ or e+ or h- or o-
c+ or d+ or e+ or l- or o-
c+ or d+ or e+ or n- or p-
c+ or d+ or e+ or q-
c+ or d+ or f+ or j- or l-
c+ or d+ or f+ or j- or n-
c+ or d+ or f+ or h- or o-
c+ or d+ or f+ or l- or o-
c+ or d+ or f+ or n- or p-
c+ or d+ or f+ or q-
c+ or e+ or g+ or j- or l-
c+ or e+ or g+ or j- or n-
c+ or e+ or g+ or h- or o-
c+ or e+ or g+ or l- or o-
c+ or e+ or g+ or n- or p-
c+ or e+ or g+ or q-
c+ or f+ or g+ or j- or l-
c+ or f+ or g+ or j- or n-
c+ or f+ or g+ or h- or o-
c+ or f+ or g+ or l- or o-
c+ or f+ or g+ or n- or p-
c+ or f+ or g+ or q-
c+ or d+ or f+ or h+ or j-
c+ or d+ or f+ or h+ or o-
c+ or d+ or f+ or h+ or p-
c+ or f+ or g+ or h+ or j-
c+ or f+ or g+ or h+ or o-
c+ or f+ or g+ or h+ or p-
e+ or g+ or i+ or j- or l-
e+ or g+ or i+ or j- or n-
e+ or g+ or h- or i+ or o-
e+ or g+ or i+ or l- or o-
e+ or g+ or i+ or n- or p-
e+ or g+ or i+ or q-
f+ or g+ or i+ or j- or l-
f+ or g+ or i+ or j- or n-
f+ or g+ or h- or i+ or o-
f+ or g+ or i+ or l- or o-
f+ or g+ or i+ or n- or p-
f+ or g+ or i+ or q-
f+ or g+ or h+ or i+ or j-
f+ or g+ or h+ or i+ or o-
f+ or g+ or h+ or i+ or p-
c+ or d+ or e+ or h- or j+
c+ or d+ or e+ or j+ or l-
c+ or d+ or e+ or j+ or n-
c+ or e+ or g+ or h- or j+
c+ or e+ or g+ or j+ or l-
c+ or e+ or g+ or j+ or n-
d+ or e+ or j- or k+ or l-
d+ or e+ or j- or k+ or n-
d+ or e+ or h- or k+ or o-
d+ or e+ or k+ or l- or o-
d+ or e+ or k+ or n- or p-
d+ or e+ or k+ or q-
e+ or i+ or j- or k+ or l-
e+ or i+ or j- or k+ or n-
e+ or h- or i+ or k+ or o-
e+ or i+ or k+ or l- or o-
e+ or i+ or k+ or n- or p-
e+ or i+ or k+ or q-
d+ or e+ or h- or j+ or k+
d+ or e+ or j+ or k+ or l-
d+ or e+ or j+ or k+ or n-
c+ or d+ or e+ or j- or l+
c+ or d+ or e+ or l+ or o-
c+ or d+ or e+ or l+ or p-
c+ or d+ or h+ or j- or l+
c+ or d+ or h+ or l+ or o-
c+ or d+ or h+ or l+ or p-
c+ or d+ or h+ or l+ or q-
c+ or d+ or e+ or j+ or l+
d+ or e+ or j- or k+ or l+
d+ or e+ or k+ or l+ or o-
d+ or e+ or k+ or l+ or p-
d+ or e+ or j+ or k+ or l+
d+ or f+ or j- or l- or m+
d+ or f+ or j- or m+ or n-
d+ or f+ or h- or m+ or o-
d+ or f+ or l- or m+ or o-
d+ or f+ or m+ or n- or p-
d+ or f+ or m+ or q-
d+ or f+ or h+ or j- or m+
d+ or f+ or h+ or m+ or o-
d+ or f+ or h+ or m+ or p-
f+ or i+ or j- or l- or m+
f+ or i+ or j- or m+ or n-
f+ or h- or i+ or m+ or o-
f+ or i+ or l- or m+ or o-
f+ or i+ or m+ or n- or p-
f+ or i+ or m+ or q-
f+ or h+ or i+ or j- or m+
f+ or h+ or i+ or m+ or o-
f+ or h+ or i+ or m+ or p-
d+ or j- or k+ or l- or m+
d+ or j- or k+ or m+ or n-
d+ or h- or k+ or m+ or o-
d+ or k+ or l- or m+ or o-
d+ or k+ or m+ or n- or p-
d+ or k+ or m+ or q-
i+ or j- or k+ or l- or m+
i+ or j- or k+ or m+ or n-
h- or i+ or k+ or m+ or o-
i+ or k+ or l- or m+ or o-
i+ or k+ or m+ or n- or p-
i+ or k+ or m+ or q-
d+ or h+ or j- or l+ or m+
d+ or h+ or l+ or m+ or o-
d+ or h+ or l+ or m+ or p-
d+ or h+ or l+ or m+ or q-
d+ or j- or k+ or l+ or m+
d+ or k+ or l+ or m+ or o-
d+ or k+ or l+ or m+ or p-
c+ or e+ or g+ or j- or n+
c+ or e+ or g+ or n+ or o-
c+ or e+ or g+ or n+ or p-
c+ or g+ or h+ or j- or n+
c+ or g+ or h+ or n+ or o-
c+ or g+ or h+ or n+ or p-
c+ or g+ or h+ or n+ or q-
e+ or g+ or i+ or j- or n+
e+ or g+ or i+ or n+ or o-
e+ or g+ or i+ or n+ or p-
g+ or h+ or i+ or j- or n+
g+ or h+ or i+ or n+ or o-
g+ or h+ or i+ or n+ or p-
g+ or h+ or i+ or n+ or q-
c+ or e+ or g+ or j+ or n+
e+ or i+ or j- or k+ or n+
e+ or i+ or k+ or n+ or o-
e+ or i+ or k+ or n+ or p-
c+ or e+ or j- or l+ or n+
c+ or e+ or l+ or n+ or o-
c+ or e+ or l+ or n+ or p-
c+ or e+ or l+ or n+ or q-
c+ or h+ or j- or l+ or n+
c+ or h+ or l+ or n+ or o-
c+ or h+ or l+ or n+ or p-
c+ or h+ or l+ or n+ or q-
c+ or e+ or j+ or l+ or n+
e+ or j- or k+ or l+ or n+
e+ or k+ or l+ or n+ or o-
e+ or k+ or l+ or n+ or p-
e+ or k+ or l+ or n+ or q-
e+ or j+ or k+ or l+ or n+
c+ or d+ or f+ or h- or o+
c+ or d+ or f+ or l- or o+
c+ or d+ or f+ or n- or o+
c+ or d+ or f+ or h+ or o+
c+ or d+ or h- or j+ or o+
c+ or d+ or j+ or l- or o+
c+ or d+ or j+ or n- or o+
c+ or d+ or j+ or o+ or q-
d+ or h- or j+ or k+ or o+
d+ or j+ or k+ or l- or o+
d+ or j+ or k+ or n- or o+
d+ or j+ or k+ or o+ or q-
c+ or d+ or h+ or l+ or o+
c+ or d+ or j+ or l+ or o+
d+ or j+ or k+ or l+ or o+
d+ or f+ or h- or m+ or o+
d+ or f+ or l- or m+ or o+
d+ or f+ or m+ or n- or o+
d+ or f+ or h+ or m+ or o+
d+ or h- or k+ or m+ or o+
d+ or k+ or l- or m+ or o+
d+ or k+ or m+ or n- or o+
d+ or h+ or l+ or m+ or o+
d+ or k+ or l+ or m+ or o+
e+ or g+ or h- or i+ or p+
e+ or g+ or i+ or l- or p+
e+ or g+ or i+ or n- or p+
f+ or g+ or h- or i+ or p+
f+ or g+ or i+ or l- or p+
f+ or g+ or i+ or n- or p+
e+ or g+ or h- or j+ or p+
e+ or g+ or j+ or l- or p+
e+ or g+ or j+ or n- or p+
e+ or g+ or j+ or p+ or q-
e+ or h- or i+ or k+ or p+
e+ or i+ or k+ or l- or p+
e+ or i+ or k+ or n- or p+
e+ or h- or j+ or k+ or p+
e+ or j+ or k+ or l- or p+
e+ or j+ or k+ or n- or p+
e+ or j+ or k+ or p+ or q-
f+ or h- or i+ or m+ or p+
f+ or i+ or l- or m+ or p+
f+ or i+ or m+ or n- or p+
h- or i+ or k+ or m+ or p+
i+ or k+ or l- or m+ or p+
i+ or k+ or m+ or n- or p+
e+ or g+ or i+ or n+ or p+
e+ or g+ or j+ or n+ or p+
e+ or i+ or k+ or n+ or p+
e+ or j+ or k+ or n+ or p+
h- or j+ or k+ or o+ or p+
j+ or k+ or l- or o+ or p+
j+ or k+ or n- or o+ or p+
j+ or k+ or o+ or p+ or q-
f+ or h- or m+ or o+ or p+
f+ or l- or m+ or o+ or p+
f+ or m+ or n- or o+ or p+
f+ or m+ or o+ or p+ or q-
h- or k+ or m+ or o+ or p+
k+ or l- or m+ or o+ or p+
k+ or m+ or n- or o+ or p+
k+ or m+ or o+ or p+ or q-
c+ or f+ or g+ or h+ or q+
f+ or g+ or h+ or i+ or q+
f+ or h+ or i+ or m+ or q+
c+ or g+ or h+ or n+ or q+
g+ or h+ or i+ or n+ or q+
c+ or g+ or j+ or n+ or q+
c+ or h+ or l+ or n+ or q+
c+ or j+ or l+ or n+ or q+
c+ or f+ or h+ or o+ or q+
c+ or h+ or l+ or o+ or q+
c+ or j+ or l+ or o+ or q+
f+ or h+ or m+ or o+ or q+
h+ or l+ or m+ or o+ or q+
f+ or g+ or i+ or p+ or q+
f+ or i+ or m+ or p+ or q+
g+ or i+ or n+ or p+ or q+
g+ or j+ or n+ or p+ or q+
f+ or m+ or o+ or p+ or q+
```

## Layer 4 — after eliminating c

```text
e- or f-
d- or g-
e- or h-
d- or i-
f- or j-
h- or j-
i- or j-
f- or k-
g- or k-
h- or k-
f- or l-
g- or l-
i- or l-
e- or m-
g- or m-
j- or m-
d- or n-
f- or n-
m- or n-
e- or o-
g- or o-
i- or o-
n- or o-
d- or p-
h- or p-
l- or p-
d- or q-
e- or q-
k- or q-
d+ or e+ or j- or k- or l-
d+ or e+ or j- or k- or n-
d+ or e+ or k- or l- or o-
d+ or e+ or h- or m- or o-
d+ or e+ or l- or m- or o-
d+ or e+ or n- or p-
d+ or e+ or i- or q-
d+ or e+ or m- or q-
d+ or e+ or p- or q-
d+ or f+ or j- or k- or l-
d+ or f+ or j- or k- or n-
d+ or f+ or k- or l- or o-
d+ or f+ or h- or m- or o-
d+ or f+ or l- or m- or o-
d+ or f+ or n- or p-
d+ or f+ or i- or q-
d+ or f+ or m- or q-
d+ or f+ or p- or q-
e+ or g+ or j- or k- or l-
e+ or g+ or j- or k- or n-
e+ or g+ or k- or l- or o-
e+ or g+ or h- or m- or o-
e+ or g+ or l- or m- or o-
e+ or g+ or n- or p-
e+ or g+ or i- or q-
e+ or g+ or m- or q-
e+ or g+ or p- or q-
f+ or g+ or j- or k- or l-
f+ or g+ or j- or k- or n-
f+ or g+ or k- or l- or o-
f+ or g+ or h- or m- or o-
f+ or g+ or l- or m- or o-
f+ or g+ or n- or p-
f+ or g+ or i- or q-
f+ or g+ or m- or q-
f+ or g+ or p- or q-
d+ or f+ or h+ or j- or k-
d+ or f+ or h+ or k- or o-
d+ or f+ or h+ or m- or o-
d+ or f+ or h+ or p-
f+ or g+ or h+ or j- or k-
f+ or g+ or h+ or k- or o-
f+ or g+ or h+ or m- or o-
f+ or g+ or h+ or p-
e+ or g+ or i+ or j- or l-
e+ or g+ or i+ or j- or n-
e+ or g+ or h- or i+ or o-
e+ or g+ or i+ or l- or o-
e+ or g+ or i+ or q-
f+ or g+ or i+ or j- or l-
f+ or g+ or i+ or j- or n-
f+ or g+ or h- or i+ or o-
f+ or g+ or i+ or l- or o-
f+ or g+ or i+ or q-
f+ or g+ or h+ or i+ or j-
f+ or g+ or h+ or i+ or o-
d+ or e+ or h- or i- or j+
d+ or e+ or j+ or k- or l-
d+ or e+ or h- or j+ or m-
d+ or e+ or j+ or l- or m-
d+ or e+ or i- or j+ or n-
d+ or e+ or j+ or k- or n-
e+ or g+ or h- or i- or j+
e+ or g+ or j+ or k- or l-
e+ or g+ or h- or j+ or m-
e+ or g+ or j+ or l- or m-
e+ or g+ or i- or j+ or n-
e+ or g+ or j+ or k- or n-
d+ or e+ or j- or k+ or l-
d+ or e+ or j- or k+ or n-
d+ or e+ or h- or k+ or o-
d+ or e+ or k+ or l- or o-
d+ or e+ or k+ or q-
e+ or i+ or j- or k+ or l-
e+ or i+ or j- or k+ or n-
e+ or h- or i+ or k+ or o-
e+ or i+ or k+ or l- or o-
e+ or i+ or k+ or n- or p-
e+ or i+ or k+ or q-
d+ or e+ or h- or j+ or k+
d+ or e+ or j+ or k+ or l-
d+ or e+ or j+ or k+ or n-
d+ or e+ or j- or k- or l+
d+ or e+ or k- or l+ or o-
d+ or e+ or l+ or m- or o-
d+ or e+ or l+ or p-
d+ or h+ or j- or k- or l+
d+ or h+ or k- or l+ or o-
d+ or h+ or l+ or m- or o-
d+ or h+ or l+ or p-
d+ or h+ or i- or l+ or q-
d+ or h+ or l+ or m- or q-
d+ or e+ or i- or j+ or l+
d+ or e+ or j+ or k- or l+
d+ or e+ or j+ or l+ or m-
d+ or e+ or j- or k+ or l+
d+ or e+ or k+ or l+ or o-
d+ or e+ or j+ or k+ or l+
d+ or f+ or j- or l- or m+
d+ or f+ or j- or m+ or n-
d+ or f+ or h- or m+ or o-
d+ or f+ or l- or m+ or o-
d+ or f+ or m+ or q-
d+ or f+ or h+ or j- or m+
d+ or f+ or h+ or m+ or o-
f+ or i+ or j- or l- or m+
f+ or i+ or j- or m+ or n-
f+ or h- or i+ or m+ or o-
f+ or i+ or l- or m+ or o-
f+ or i+ or m+ or n- or p-
f+ or i+ or m+ or q-
f+ or h+ or i+ or j- or m+
f+ or h+ or i+ or m+ or o-
f+ or h+ or i+ or m+ or p-
d+ or j- or k+ or l- or m+
d+ or j- or k+ or m+ or n-
d+ or h- or k+ or m+ or o-
d+ or k+ or l- or m+ or o-
d+ or k+ or m+ or n- or p-
d+ or k+ or m+ or q-
i+ or j- or k+ or l- or m+
i+ or j- or k+ or m+ or n-
h- or i+ or k+ or m+ or o-
i+ or k+ or l- or m+ or o-
i+ or k+ or m+ or n- or p-
i+ or k+ or m+ or q-
d+ or h+ or j- or l+ or m+
d+ or h+ or l+ or m+ or o-
d+ or h+ or l+ or m+ or q-
d+ or j- or k+ or l+ or m+
d+ or k+ or l+ or m+ or o-
d+ or k+ or l+ or m+ or p-
e+ or g+ or j- or k- or n+
e+ or g+ or k- or n+ or o-
e+ or g+ or m- or n+ or o-
e+ or g+ or n+ or p-
g+ or h+ or j- or k- or n+
g+ or h+ or k- or n+ or o-
g+ or h+ or m- or n+ or o-
g+ or h+ or n+ or p-
g+ or h+ or i- or n+ or q-
g+ or h+ or m- or n+ or q-
e+ or g+ or i+ or j- or n+
e+ or g+ or i+ or n+ or o-
g+ or h+ or i+ or j- or n+
g+ or h+ or i+ or n+ or o-
g+ or h+ or i+ or n+ or q-
e+ or g+ or i- or j+ or n+
e+ or g+ or j+ or k- or n+
e+ or g+ or j+ or m- or n+
e+ or i+ or j- or k+ or n+
e+ or i+ or k+ or n+ or o-
e+ or i+ or k+ or n+ or p-
e+ or j- or k- or l+ or n+
e+ or k- or l+ or n+ or o-
e+ or l+ or m- or n+ or o-
e+ or l+ or n+ or p-
e+ or i- or l+ or n+ or q-
e+ or l+ or m- or n+ or q-
h+ or j- or k- or l+ or n+
h+ or k- or l+ or n+ or o-
h+ or l+ or m- or n+ or o-
h+ or l+ or n+ or p-
h+ or i- or l+ or n+ or q-
h+ or l+ or m- or n+ or q-
e+ or i- or j+ or l+ or n+
e+ or j+ or k- or l+ or n+
e+ or j+ or l+ or m- or n+
e+ or j- or k+ or l+ or n+
e+ or k+ or l+ or n+ or o-
e+ or k+ or l+ or n+ or q-
e+ or j+ or k+ or l+ or n+
d+ or f+ or h- or i- or o+
d+ or f+ or k- or l- or o+
d+ or f+ or h- or m- or o+
d+ or f+ or l- or m- or o+
d+ or f+ or i- or n- or o+
d+ or f+ or k- or n- or o+
d+ or f+ or h+ or i- or o+
d+ or f+ or h+ or k- or o+
d+ or f+ or h+ or m- or o+
d+ or h- or i- or j+ or o+
d+ or j+ or k- or l- or o+
d+ or h- or j+ or m- or o+
d+ or j+ or l- or m- or o+
d+ or i- or j+ or n- or o+
d+ or j+ or k- or n- or o+
d+ or j+ or n- or o+ or p-
d+ or i- or j+ or o+ or q-
d+ or j+ or m- or o+ or q-
d+ or j+ or o+ or p- or q-
d+ or h- or j+ or k+ or o+
d+ or j+ or k+ or l- or o+
d+ or j+ or k+ or n- or o+
d+ or j+ or k+ or o+ or q-
d+ or h+ or i- or l+ or o+
d+ or h+ or k- or l+ or o+
d+ or h+ or l+ or m- or o+
d+ or i- or j+ or l+ or o+
d+ or j+ or k- or l+ or o+
d+ or j+ or l+ or m- or o+
d+ or j+ or l+ or o+ or p-
d+ or j+ or k+ or l+ or o+
d+ or f+ or h- or m+ or o+
d+ or f+ or l- or m+ or o+
d+ or f+ or m+ or n- or o+
d+ or f+ or h+ or m+ or o+
d+ or h- or k+ or m+ or o+
d+ or k+ or l- or m+ or o+
d+ or k+ or m+ or n- or o+
d+ or h+ or l+ or m+ or o+
d+ or k+ or l+ or m+ or o+
e+ or g+ or h- or i+ or p+
e+ or g+ or i+ or l- or p+
e+ or g+ or i+ or n- or p+
f+ or g+ or h- or i+ or p+
f+ or g+ or i+ or l- or p+
f+ or g+ or i+ or n- or p+
e+ or g+ or h- or j+ or p+
e+ or g+ or j+ or l- or p+
e+ or g+ or j+ or n- or p+
e+ or g+ or j+ or p+ or q-
e+ or h- or i+ or k+ or p+
e+ or i+ or k+ or l- or p+
e+ or i+ or k+ or n- or p+
e+ or h- or j+ or k+ or p+
e+ or j+ or k+ or l- or p+
e+ or j+ or k+ or n- or p+
e+ or j+ or k+ or p+ or q-
f+ or h- or i+ or m+ or p+
f+ or i+ or l- or m+ or p+
f+ or i+ or m+ or n- or p+
h- or i+ or k+ or m+ or p+
i+ or k+ or l- or m+ or p+
i+ or k+ or m+ or n- or p+
e+ or g+ or i+ or n+ or p+
e+ or g+ or j+ or n+ or p+
e+ or i+ or k+ or n+ or p+
e+ or j+ or k+ or n+ or p+
h- or j+ or k+ or o+ or p+
j+ or k+ or l- or o+ or p+
j+ or k+ or n- or o+ or p+
j+ or k+ or o+ or p+ or q-
f+ or h- or m+ or o+ or p+
f+ or l- or m+ or o+ or p+
f+ or m+ or n- or o+ or p+
f+ or m+ or o+ or p+ or q-
h- or k+ or m+ or o+ or p+
k+ or l- or m+ or o+ or p+
k+ or m+ or n- or o+ or p+
k+ or m+ or o+ or p+ or q-
f+ or g+ or h+ or i- or q+
f+ or g+ or h+ or k- or q+
f+ or g+ or h+ or m- or q+
f+ or g+ or h+ or i+ or q+
f+ or h+ or i+ or m+ or q+
g+ or h+ or i- or n+ or q+
g+ or h+ or k- or n+ or q+
g+ or h+ or m- or n+ or q+
g+ or h+ or i+ or n+ or q+
g+ or i- or j+ or n+ or q+
g+ or j+ or k- or n+ or q+
g+ or j+ or m- or n+ or q+
g+ or j+ or n+ or p- or q+
h+ or i- or l+ or n+ or q+
h+ or k- or l+ or n+ or q+
h+ or l+ or m- or n+ or q+
i- or j+ or l+ or n+ or q+
j+ or k- or l+ or n+ or q+
j+ or l+ or m- or n+ or q+
j+ or l+ or n+ or p- or q+
f+ or h+ or i- or o+ or q+
f+ or h+ or k- or o+ or q+
f+ or h+ or m- or o+ or q+
f+ or h+ or o+ or p- or q+
h+ or i- or l+ or o+ or q+
h+ or k- or l+ or o+ or q+
h+ or l+ or m- or o+ or q+
h+ or l+ or o+ or p- or q+
i- or j+ or l+ or o+ or q+
j+ or k- or l+ or o+ or q+
j+ or l+ or m- or o+ or q+
j+ or l+ or o+ or p- or q+
f+ or h+ or m+ or o+ or q+
h+ or l+ or m+ or o+ or q+
f+ or g+ or i+ or p+ or q+
f+ or i+ or m+ or p+ or q+
g+ or i+ or n+ or p+ or q+
g+ or j+ or n+ or p+ or q+
f+ or m+ or o+ or p+ or q+
```

## Layer 5 — after eliminating d

```text
e- or f-
e- or h-
f- or j-
h- or j-
i- or j-
f- or k-
g- or k-
h- or k-
f- or l-
g- or l-
i- or l-
e- or m-
g- or m-
j- or m-
f- or n-
m- or n-
e- or o-
g- or o-
i- or o-
n- or o-
h- or p-
l- or p-
e- or q-
k- or q-
e+ or j- or k- or n-
e+ or n- or p-
e+ or i- or q-
e+ or m- or q-
e+ or p- or q-
f+ or j- or k- or n-
f+ or n- or p-
f+ or i- or q-
f+ or m- or q-
f+ or p- or q-
e+ or g+ or j- or k- or l-
e+ or g+ or k- or l- or o-
e+ or g+ or h- or m- or o-
e+ or g+ or l- or m- or o-
f+ or g+ or j- or k- or l-
f+ or g+ or k- or l- or o-
f+ or g+ or h- or m- or o-
f+ or g+ or l- or m- or o-
f+ or h+ or p-
f+ or g+ or h+ or j- or k-
f+ or g+ or h+ or k- or o-
f+ or g+ or h+ or m- or o-
e+ or g+ or i+ or j- or l-
e+ or g+ or i+ or j- or n-
e+ or g+ or h- or i+ or o-
e+ or g+ or i+ or l- or o-
e+ or g+ or i+ or q-
f+ or g+ or i+ or j- or l-
f+ or g+ or i+ or j- or n-
f+ or g+ or h- or i+ or o-
f+ or g+ or i+ or l- or o-
f+ or g+ or i+ or q-
f+ or g+ or h+ or i+ or j-
f+ or g+ or h+ or i+ or o-
e+ or h- or i- or j+
e+ or i- or j+ or n-
e+ or j+ or k- or n-
e+ or g+ or j+ or k- or l-
e+ or g+ or h- or j+ or m-
e+ or g+ or j+ or l- or m-
e+ or j- or k+ or n-
e+ or k+ or q-
e+ or i+ or j- or k+ or l-
e+ or h- or i+ or k+ or o-
e+ or i+ or k+ or l- or o-
e+ or g- or h- or j+ or k+
e+ or j+ or k+ or n-
e+ or l+ or p-
h+ or j- or k- or l+ or n-
h+ or l+ or p-
h+ or i- or l+ or q-
h+ or l+ or m- or q-
e+ or i- or j+ or l+
e+ or g- or j- or k+ or l+
e+ or g- or j+ or k+ or l+
f+ or j- or m+ or n-
f+ or m+ or q-
f+ or g- or h+ or j- or m+
f+ or i+ or j- or l- or m+
f+ or h- or i+ or m+ or o-
f+ or i+ or l- or m+ or o-
f+ or h+ or i+ or j- or m+
f+ or h+ or i+ or m+ or o-
j- or k+ or m+ or n-
k+ or m+ or n- or p-
k+ or m+ or q-
i+ or j- or k+ or l- or m+
h- or i+ or k+ or m+ or o-
i+ or k+ or l- or m+ or o-
g- or h+ or j- or l+ or m+
h+ or j- or l+ or m+ or n-
h+ or l+ or m+ or q-
g- or j- or k+ or l+ or m+
k+ or l+ or m+ or p-
e+ or g+ or j- or k- or n+
e+ or g+ or k- or n+ or o-
e+ or g+ or m- or n+ or o-
e+ or g+ or n+ or p-
g+ or h+ or j- or k- or n+
g+ or h+ or k- or n+ or o-
g+ or h+ or m- or n+ or o-
g+ or h+ or n+ or p-
g+ or h+ or i- or n+ or q-
g+ or h+ or m- or n+ or q-
e+ or g+ or i+ or j- or n+
e+ or g+ or i+ or n+ or o-
g+ or h+ or i+ or j- or n+
g+ or h+ or i+ or n+ or o-
g+ or h+ or i+ or n+ or q-
e+ or g+ or i- or j+ or n+
e+ or g+ or j+ or k- or n+
e+ or g+ or j+ or m- or n+
e+ or i+ or j- or k+ or n+
e+ or i+ or k+ or n+ or o-
e+ or i+ or k+ or n+ or p-
e+ or j- or k- or l+ or n+
e+ or k- or l+ or n+ or o-
e+ or l+ or m- or n+ or o-
h+ or j- or k- or l+ or n+
h+ or k- or l+ or n+ or o-
h+ or l+ or m- or n+ or o-
e+ or j+ or k- or l+ or n+
e+ or j+ or l+ or m- or n+
e+ or j- or k+ or l+ or n+
e+ or k+ or l+ or n+ or o-
e+ or j+ or k+ or l+ or n+
f+ or h- or i- or o+
f+ or i- or n- or o+
f+ or k- or n- or o+
f+ or h+ or i- or o+
h- or i- or j+ or o+
i- or j+ or n- or o+
j+ or k- or n- or o+
j+ or n- or o+ or p-
i- or j+ or o+ or q-
j+ or m- or o+ or q-
j+ or o+ or p- or q-
g- or h- or j+ or k+ or o+
j+ or k+ or n- or o+
j+ or k+ or o+ or q-
h+ or i- or l+ or o+
h+ or k- or l+ or n- or o+
i- or j+ or l+ or o+
j+ or l+ or o+ or p-
g- or j+ or k+ or l+ or o+
f+ or g- or h- or m+ or o+
f+ or m+ or n- or o+
f+ or g- or h+ or m+ or o+
g- or h- or k+ or m+ or o+
h- or i- or k+ or m+ or o+
k+ or m+ or n- or o+
g- or h+ or l+ or m+ or o+
h+ or l+ or m+ or n- or o+
g- or k+ or l+ or m+ or o+
i- or k+ or l+ or m+ or o+
e+ or g+ or h- or i+ or p+
e+ or g+ or i+ or l- or p+
e+ or g+ or i+ or n- or p+
f+ or g+ or h- or i+ or p+
f+ or g+ or i+ or l- or p+
f+ or g+ or i+ or n- or p+
e+ or g+ or h- or j+ or p+
e+ or g+ or j+ or l- or p+
e+ or g+ or j+ or n- or p+
e+ or g+ or j+ or p+ or q-
e+ or h- or i+ or k+ or p+
e+ or i+ or k+ or l- or p+
e+ or i+ or k+ or n- or p+
e+ or h- or j+ or k+ or p+
e+ or j+ or k+ or l- or p+
f+ or h- or i+ or m+ or p+
f+ or i+ or l- or m+ or p+
f+ or i+ or m+ or n- or p+
h- or i+ or k+ or m+ or p+
i+ or k+ or l- or m+ or p+
i+ or k+ or m+ or n- or p+
e+ or g+ or i+ or n+ or p+
e+ or g+ or j+ or n+ or p+
e+ or i+ or k+ or n+ or p+
e+ or j+ or k+ or n+ or p+
h- or j+ or k+ or o+ or p+
j+ or k+ or l- or o+ or p+
f+ or h- or m+ or o+ or p+
f+ or l- or m+ or o+ or p+
h- or k+ or m+ or o+ or p+
k+ or l- or m+ or o+ or p+
f+ or g+ or h+ or i- or q+
f+ or g+ or h+ or k- or q+
f+ or g+ or h+ or m- or q+
f+ or g+ or h+ or i+ or q+
f+ or h+ or i+ or m+ or q+
g+ or h+ or i- or n+ or q+
g+ or h+ or k- or n+ or q+
g+ or h+ or m- or n+ or q+
g+ or h+ or i+ or n+ or q+
g+ or i- or j+ or n+ or q+
g+ or j+ or k- or n+ or q+
g+ or j+ or m- or n+ or q+
g+ or j+ or n+ or p- or q+
h+ or i- or l+ or n+ or q+
h+ or k- or l+ or n+ or q+
h+ or l+ or m- or n+ or q+
i- or j+ or l+ or n+ or q+
j+ or k- or l+ or n+ or q+
j+ or l+ or m- or n+ or q+
j+ or l+ or n+ or p- or q+
f+ or h+ or k- or o+ or q+
f+ or h+ or m- or o+ or q+
h+ or k- or l+ or o+ or q+
h+ or l+ or m- or o+ or q+
j+ or k- or l+ or o+ or q+
j+ or l+ or m- or o+ or q+
f+ or h+ or m+ or o+ or q+
h+ or l+ or m+ or o+ or q+
f+ or g+ or i+ or p+ or q+
f+ or i+ or m+ or p+ or q+
g+ or i+ or n+ or p+ or q+
g+ or j+ or n+ or p+ or q+
f+ or m+ or o+ or p+ or q+
```

## Layer 6 — after eliminating e

```text
f- or j-
h- or j-
i- or j-
f- or k-
g- or k-
h- or k-
f- or l-
g- or l-
i- or l-
g- or m-
j- or m-
f- or n-
m- or n-
g- or o-
i- or o-
n- or o-
h- or p-
l- or p-
i- or q-
k- or q-
m- or q-
p- or q-
f+ or j- or k- or n-
f+ or n- or p-
g+ or k- or l- or o-
g+ or h- or m- or o-
g+ or l- or m- or o-
f+ or g+ or j- or k- or l-
f+ or h+ or p-
f+ or g+ or h+ or j- or k-
f+ or g+ or h+ or k- or o-
f+ or g+ or h+ or m- or o-
g+ or h- or i+ or o-
g+ or i+ or l- or o-
g+ or i+ or q-
f+ or g+ or i+ or j- or l-
f+ or g+ or i+ or j- or n-
f+ or g+ or h+ or i+ or j-
f+ or g+ or h+ or i+ or o-
h- or i- or j+
g+ or h- or j+ or m-
g+ or j+ or l- or m-
k+ or q-
h- or i+ or k+ or o-
i+ or k+ or l- or o-
g- or h- or j+ or k+
h- or j+ or k+ or n-
f- or l+ or p-
l+ or m- or p-
l+ or o- or p-
h+ or j- or k- or l+ or n-
h+ or l+ or p-
f- or i- or j+ or l+
i- or j+ or l+ or m-
f- or g- or j+ or k+ or l+
f+ or j- or m+ or n-
f+ or m+ or q-
f+ or g- or h+ or j- or m+
f+ or i+ or j- or l- or m+
f+ or h- or i+ or m+ or o-
f+ or i+ or l- or m+ or o-
f+ or h+ or i+ or j- or m+
f+ or h+ or i+ or m+ or o-
j- or k+ or m+ or n-
k+ or m+ or n- or p-
i+ or j- or k+ or l- or m+
g- or h+ or j- or l+ or m+
h+ or j- or l+ or m+ or n-
h+ or l+ or m+ or q-
g- or j- or k+ or l+ or m+
k+ or l+ or m+ or p-
g+ or k- or n+ or o-
g+ or m- or n+ or o-
f- or g+ or n+ or p-
g+ or m- or n+ or p-
g+ or n+ or o- or p-
g+ or h+ or j- or k- or n+
g+ or h+ or n+ or p-
g+ or i+ or n+ or o-
g+ or h+ or i+ or j- or n+
f- or g+ or i- or j+ or n+
g+ or j+ or m- or n+
i+ or k+ or n+ or o-
f- or i+ or k+ or n+ or p-
i+ or k+ or m- or n+ or p-
k- or l+ or n+ or o-
l+ or m- or n+ or o-
h+ or j- or k- or l+ or n+
j+ or l+ or m- or n+
k+ or l+ or n+ or o-
f- or j+ or k+ or l+ or n+
h- or j+ or k+ or l+ or n+
f+ or h- or i- or o+
f+ or i- or n- or o+
f+ or k- or n- or o+
f+ or h+ or i- or o+
i- or j+ or n- or o+
j+ or k- or n- or o+
j+ or n- or o+ or p-
j+ or k+ or n- or o+
h+ or i- or l+ or o+
h+ or k- or l+ or n- or o+
i- or j+ or l+ or o+
j+ or l+ or o+ or p-
g- or j+ or k+ or l+ or o+
f+ or g- or h- or m+ or o+
f+ or m+ or n- or o+
f+ or g- or h+ or m+ or o+
g- or h- or k+ or m+ or o+
h- or i- or k+ or m+ or o+
k+ or m+ or n- or o+
g- or h+ or l+ or m+ or o+
h+ or l+ or m+ or n- or o+
g- or k+ or l+ or m+ or o+
i- or k+ or l+ or m+ or o+
g+ or h- or i+ or p+
g+ or i+ or l- or m- or p+
f+ or g+ or i+ or l- or p+
f+ or g+ or i+ or n- or p+
g+ or h- or j+ or p+
g+ or j+ or l- or o- or p+
g+ or j+ or p+ or q-
h- or i+ or k+ or p+
i+ or k+ or l- or m- or p+
h- or j+ or k+ or p+
j+ or k+ or l- or m- or p+
j+ or k+ or l- or o- or p+
f+ or h- or i+ or m+ or p+
f+ or i+ or l- or m+ or p+
f+ or i+ or m+ or n- or p+
i+ or k+ or l- or m+ or p+
i+ or k+ or m+ or n- or p+
f- or g+ or i+ or n+ or p+
g+ or i+ or m- or n+ or p+
f- or g+ or j+ or n+ or p+
g+ or j+ or n+ or o- or p+
f- or i+ or k+ or n+ or p+
i+ or k+ or m- or n+ or p+
f- or j+ or k+ or n+ or p+
j+ or k+ or m- or n+ or p+
j+ or k+ or n+ or o- or p+
j+ or k+ or l- or o+ or p+
f+ or h- or m+ or o+ or p+
f+ or l- or m+ or o+ or p+
h- or k+ or m+ or o+ or p+
k+ or l- or m+ or o+ or p+
f+ or g+ or h+ or i- or q+
f+ or g+ or h+ or k- or q+
f+ or g+ or h+ or m- or q+
f+ or g+ or h+ or i+ or q+
f+ or h+ or i+ or m+ or q+
g+ or h+ or i- or n+ or q+
g+ or h+ or k- or n+ or q+
g+ or h+ or m- or n+ or q+
g+ or h+ or i+ or n+ or q+
g+ or i- or j+ or n+ or q+
g+ or j+ or k- or n+ or q+
g+ or j+ or n+ or p- or q+
h+ or i- or l+ or n+ or q+
h+ or k- or l+ or n+ or q+
h+ or l+ or m- or n+ or q+
i- or j+ or l+ or n+ or q+
j+ or k- or l+ or n+ or q+
j+ or l+ or n+ or p- or q+
f+ or h+ or k- or o+ or q+
f+ or h+ or m- or o+ or q+
h+ or k- or l+ or o+ or q+
h+ or l+ or m- or o+ or q+
j+ or k- or l+ or o+ or q+
j+ or l+ or m- or o+ or q+
f+ or h+ or m+ or o+ or q+
h+ or l+ or m+ or o+ or q+
f+ or g+ or i+ or p+ or q+
f+ or i+ or m+ or p+ or q+
g+ or i+ or n+ or p+ or q+
g+ or j+ or n+ or p+ or q+
f+ or m+ or o+ or p+ or q+
```

## Layer 7 — after eliminating f

```text
h- or j-
i- or j-
g- or k-
h- or k-
g- or l-
i- or l-
g- or m-
j- or m-
j- or k- or n-
m- or n-
g- or o-
i- or o-
n- or o-
h- or p-
l- or p-
n- or p-
i- or q-
k- or q-
m- or q-
p- or q-
g+ or j- or k- or l-
g+ or k- or l- or o-
g+ or h- or m- or o-
g+ or l- or m- or o-
h+ or j- or p-
h+ or k- or p-
g+ or h+ or j- or k-
g+ or h+ or k- or o-
g+ or i+ or j- or l-
g+ or i+ or j- or n-
g+ or h- or i+ or o-
g+ or i+ or l- or o-
g+ or i+ or q-
g+ or h+ or i+ or j-
h- or i- or j+
g+ or h- or j+ or m-
g+ or j+ or l- or m-
k+ or q-
h- or i+ or k+ or o-
i+ or k+ or l- or o-
g- or h- or j+ or k+
h- or j+ or k+ or n-
l+ or m- or p-
l+ or o- or p-
h+ or l+ or p-
i- or j+ or l+ or m-
j- or m+ or n-
j- or m+ or q-
l- or m+ or q-
m+ or n- or q-
g- or h+ or j- or m+
i+ or j- or l- or m+
i+ or l- or m+ or o-
h+ or i+ or j- or m+
h+ or i+ or k- or m+ or o-
h+ or l+ or m+ or q-
g- or j- or k+ or l+ or m+
k+ or l+ or m+ or p-
g+ or k- or n+ or o-
g+ or m- or n+ or o-
g+ or m- or n+ or p-
g+ or n+ or o- or p-
g+ or h+ or n+ or p-
g+ or i+ or n+ or o-
g+ or j+ or m- or n+
i+ or k+ or n+ or o-
i+ or k+ or m- or n+ or p-
h+ or i+ or k+ or n+ or p-
k- or l+ or n+ or o-
l+ or m- or n+ or o-
h+ or j- or k- or l+ or n+
j+ or l+ or m- or n+
k+ or l+ or n+ or o-
h- or j+ or k+ or l+ or n+
i- or n- or o+
k- or n- or o+
h+ or i- or k- or o+
j+ or k+ or n- or o+
h+ or i- or l+ or o+
i- or j+ or l+ or o+
j+ or l+ or o+ or p-
g- or j+ or k+ or l+ or o+
m+ or n- or o+
g- or h- or k+ or m+ or o+
h- or i- or k+ or m+ or o+
g- or h+ or l+ or m+ or o+
g- or k+ or l+ or m+ or o+
i- or k+ or l+ or m+ or o+
g+ or h+ or i- or j+ or n+ or o+
g+ or h- or i+ or p+
g+ or i+ or l- or p+
g+ or i+ or n- or p+
g+ or h- or j+ or p+
g+ or j+ or l- or o- or p+
g+ or j+ or p+ or q-
h- or i+ or k+ or p+
i+ or k+ or l- or m- or p+
h- or j+ or k+ or p+
j+ or k+ or l- or m- or p+
j+ or k+ or l- or o- or p+
i+ or l- or m+ or p+
i+ or m+ or n- or p+
g+ or i+ or m- or n+ or p+
g+ or j+ or n+ or o- or p+
i+ or k+ or m- or n+ or p+
j+ or k+ or m- or n+ or p+
j+ or k+ or n+ or o- or p+
j+ or k+ or l- or o+ or p+
l- or m+ or o+ or p+
h- or k+ or m+ or o+ or p+
h+ or i- or j+ or k+ or n+ or o+ or p+
g- or h+ or i+ or k+ or m+ or n+ or o+ or p+
g- or h+ or j+ or k+ or m+ or n+ or o+ or p+
g+ or h+ or k- or q+
g+ or h+ or l- or m- or q+
g+ or h+ or i- or n- or q+
g+ or h+ or i+ or l- or q+
g+ or h+ or i+ or n- or q+
g+ or h+ or i- or j+ or l+ or q+
h+ or i+ or k- or m+ or q+
h+ or i+ or l- or m+ or q+
h+ or i+ or m+ or n- or q+
g- or h+ or i+ or j+ or k+ or l+ or m+ or q+
g+ or h+ or i- or n+ or q+
g+ or h+ or m- or n+ or q+
g+ or h+ or i+ or n+ or q+
g+ or i- or j+ or n+ or q+
g+ or j+ or k- or n+ or q+
g+ or j+ or n+ or p- or q+
h+ or i- or l+ or n+ or q+
h+ or k- or l+ or n+ or q+
h+ or l+ or m- or n+ or q+
i- or j+ or l+ or n+ or q+
j+ or k- or l+ or n+ or q+
j+ or l+ or n+ or p- or q+
h+ or i+ or j+ or k+ or l+ or m+ or n+ or q+
h+ or k- or o+ or q+
h+ or l- or m- or o+ or q+
h+ or l+ or m- or o+ or q+
j+ or k- or l+ or o+ or q+
j+ or l+ or m- or o+ or q+
h+ or j- or m+ or o+ or q+
h+ or l- or m+ or o+ or q+
h+ or l+ or m+ or o+ or q+
g+ or i+ or j- or p+ or q+
g+ or i+ or k- or p+ or q+
i+ or j- or m+ or p+ or q+
i+ or k- or m+ or p+ or q+
g- or i+ or j+ or k+ or l+ or m+ or p+ or q+
g+ or i+ or n+ or p+ or q+
g+ or j+ or n+ or p+ or q+
i+ or k+ or m+ or n+ or p+ or q+
j- or m+ or o+ or p+ or q+
k- or m+ or o+ or p+ or q+
j+ or k+ or m+ or n+ or o+ or p+ or q+
```

## Layer 8 — after eliminating g

```text
h- or j-
i- or j-
h- or k-
i- or l-
j- or k- or l-
j- or m-
j- or k- or n-
m- or n-
i- or o-
k- or l- or o-
h- or m- or o-
l- or m- or o-
n- or o-
h- or p-
l- or p-
n- or p-
i- or q-
k- or q-
m- or q-
p- or q-
h+ or j- or k-
h+ or k- or o-
h+ or j- or p-
h+ or k- or p-
i+ or j- or l-
h- or i+ or o-
i+ or l- or o-
i+ or l- or q-
i+ or o- or q-
h+ or i+ or j- or o-
h- or i- or j+
h- or j+ or m-
j+ or l- or m-
k+ or q-
h- or j+ or k+ or n-
l+ or m- or p-
l+ or o- or p-
h+ or l+ or p-
i- or j+ or l+ or m-
j- or m+ or n-
j- or m+ or q-
l- or m+ or q-
m+ or n- or q-
h+ or i+ or j- or m+
h+ or l+ or m+ or q-
k+ or l+ or m+ or p-
k- or n+ or o-
m- or n+ or o-
m- or n+ or p-
n+ or o- or p-
i+ or n+ or o-
j+ or m- or n+
h+ or i+ or k+ or n+ or p-
k+ or l+ or n+ or o-
h- or j+ or k+ or l+ or n+
i- or n- or o+
k- or n- or o+
h+ or i- or k- or o+
j+ or k+ or n- or o+
h+ or i- or l+ or o+
i- or j+ or l+ or o+
j+ or l+ or o+ or p-
m+ or n- or o+
h- or i- or k+ or m+ or o+
i- or k+ or l+ or m+ or o+
i+ or l- or p+
h- or i+ or m- or p+
i+ or k- or n- or p+
h- or j+ or l- or p+
h- or j+ or o- or p+
j+ or l- or o- or p+
j+ or l- or p+ or q-
j+ or o- or p+ or q-
h- or i+ or k+ or p+
h- or j+ or k+ or p+
i+ or m+ or n- or p+
i+ or m- or n+ or p+
j+ or n+ or o- or p+
j+ or k+ or l- or o+ or p+
l- or m+ or o+ or p+
h- or k+ or m+ or o+ or p+
h+ or i- or j+ or k+ or n+ or o+ or p+
h+ or k- or q+
h+ or l- or m- or q+
h+ or i+ or l- or q+
h+ or i+ or m+ or n- or q+
h+ or m- or n+ or q+
j+ or k- or n+ or q+
h+ or i- or l+ or n+ or q+
i- or j+ or l+ or n+ or q+
j+ or l+ or n+ or p- or q+
h+ or i+ or j+ or k+ or l+ or m+ or n+ or q+
h+ or l+ or m- or o+ or q+
j+ or k- or l+ or o+ or q+
j+ or l+ or m- or o+ or q+
h+ or j- or m+ or o+ or q+
h+ or l- or m+ or o+ or q+
h+ or l+ or m+ or o+ or q+
h+ or i+ or j+ or k+ or l+ or n+ or o+ or q+
i+ or k- or p+ or q+
i+ or j- or o- or p+ or q+
i+ or j- or m+ or p+ or q+
j+ or l- or n+ or p+ or q+
i+ or k+ or m+ or n+ or p+ or q+
j- or m+ or o+ or p+ or q+
k- or m+ or o+ or p+ or q+
j+ or k+ or l+ or n+ or o+ or p+ or q+
j+ or k+ or m+ or n+ or o+ or p+ or q+
```

## Layer 9 — after eliminating h

```text
i- or j-
j- or k-
i- or l-
j- or m-
m- or n-
i- or o-
k- or o-
l- or m- or o-
n- or o-
j- or p-
k- or p-
l- or p-
n- or p-
i- or q-
k- or q-
m- or q-
p- or q-
i+ or j- or l-
i+ or j- or o-
i+ or l- or o-
i+ or l- or q-
i+ or o- or q-
j+ or l- or m-
k+ or q-
l+ or p-
i- or j+ or l+ or m-
j- or m+ or n-
j- or m+ or q-
l- or m+ or q-
m+ or n- or q-
i+ or j- or m+
m- or n+ or o-
m- or n+ or p-
n+ or o- or p-
i+ or n+ or o-
j+ or m- or n+
i+ or k+ or n+ or p-
k+ or l+ or n+ or o-
i- or k- or o+
i- or n- or o+
k- or n- or o+
j+ or k+ or n- or o+
i- or j+ or l+ or o+
m+ or n- or o+
i- or k+ or l+ or m+ or o+
i+ or l- or p+
i+ or k- or n- or p+
j+ or l- or o- or p+
j+ or l- or p+ or q-
j+ or o- or p+ or q-
i+ or m+ or n- or p+
i+ or m- or n+ or p+
j+ or n+ or o- or p+
j+ or k+ or l- or o+ or p+
l- or m+ or o+ or p+
i- or j+ or k+ or n+ or o+ or p+
k- or q+
i+ or j+ or k+ or l- or n- or q+
i+ or j+ or k+ or m+ or n- or q+
i- or j+ or l+ or n+ or q+
i+ or j+ or k+ or l+ or m+ or n+ or q+
j+ or l+ or m- or o+ or q+
j- or m+ or o+ or q+
i+ or j+ or k+ or l+ or n+ or o+ or q+
j+ or k+ or l+ or m+ or n+ or o+ or q+
j+ or l- or n+ or p+ or q+
i+ or k+ or m+ or n+ or p+ or q+
i+ or l+ or m- or o+ or p+ or q+
k+ or l+ or m+ or o+ or p+ or q+
j+ or k+ or l+ or n+ or o+ or p+ or q+
j+ or k+ or m+ or n+ or o+ or p+ or q+
```

## Layer 10 — after eliminating i

```text
j- or k-
j- or l-
j- or m-
m- or n-
j- or o-
k- or o-
l- or o-
n- or o-
j- or p-
k- or p-
l- or p-
n- or p-
k- or q-
l- or q-
m- or q-
o- or q-
p- or q-
j+ or l- or m-
k+ or q-
l+ or p-
j- or m+
m+ or n- or q-
n+ or o-
m- or n+ or p-
j+ or m- or n+
k- or n- or o+
j+ or k+ or n- or o+
m+ or n- or o+
l- or p+
k- or m- or n+ or o+ or p+
k- or q+
j+ or k+ or l- or n- or q+
j+ or k+ or l+ or m+ or n+ or q+
j+ or l+ or m- or o+ or q+
j+ or k+ or l+ or n+ or o+ or q+
k+ or l+ or m+ or o+ or p+ or q+
j+ or k+ or m+ or n+ or o+ or p+ or q+
```

## Layer 11 — after eliminating j

```text
l- or m-
m- or n-
k- or o-
l- or o-
n- or o-
k- or p-
l- or p-
n- or p-
k- or q-
l- or q-
m- or q-
o- or q-
p- or q-
k+ or q-
l+ or p-
m+ or n- or q-
m- or n+
n+ or o-
k- or n- or o+
k+ or l- or n- or o+
m+ or n- or o+
l- or p+
k- or q+
k+ or l- or n- or q+
k+ or l+ or m+ or n+ or q+
l+ or m- or o+ or q+
k+ or l+ or m+ or o+ or p+ or q+
k+ or m+ or n+ or o+ or p+ or q+
```

## Layer 12 — after eliminating k

```text
l- or m-
m- or n-
l- or o-
n- or o-
l- or p-
n- or p-
q-
l+ or p-
m- or n+
n+ or o-
l- or n- or o+
m+ or n- or o+
l- or p+
l- or n- or q+
l+ or m+ or n+ or q+
l+ or m- or o+ or q+
l+ or m+ or o+ or p+ or q+
m+ or n+ or o+ or p+ or q+
```

## Layer 13 — after eliminating l

```text
m- or n-
n- or o-
p-
q-
m- or n+
n+ or o-
m+ or n- or o+
m- or o+ or q+
m+ or n+ or p+ or q+
m+ or o+ or p+ or q+
```

## Layer 14 — after eliminating m

```text
n- or o-
p-
q-
n+ or o-
n- or o+
n+ or p+ or q+
o+ or p+ or q+
```

## Layer 15 — after eliminating n

```text
o-
p-
q-
o+ or p+ or q+
```

## Layer 16 — after eliminating o

```text
p-
q-
p+ or q+
```

## Layer 17 — after eliminating p

```text
q-
q+
```

## Layer 18 — after eliminating q

```text
FALSE
```
