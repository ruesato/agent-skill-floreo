---
name: bad-art-url
description: Warm paper with a green accent, used as the passing fixture
floreo-contract: 1
accent-policy: brand
---

```css
:root{
  --cb:light-dark(#f6f1e7,#17140f);
  --cs:light-dark(#fffdf8,#201c15);
  --cs2:light-dark(#efe8da,#1b1812);
  --cbr:light-dark(#d9cfbb,#4a4234);
  --ct:light-dark(#1d1a14,#f6f1e7);
  --cm:light-dark(#4d463a,#d8d0bf);
  --cq:light-dark(#6a6252,#a99f8a);
  --ca:#1f6f4a;
  --r:4px;
}
```

```css extra
.hd::before{content:"";display:block;aspect-ratio:5/4;background:var(--ct);-webkit-mask:var(--sketch) center/contain no-repeat;mask:var(--sketch) center/contain no-repeat}
@media print{.hd::before{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
```

```yaml floreo-art
art-contract: 1
medium: pen sketch
layers: [--ct]
slots:
  header: {var: --sketch, budget: 6144, regenerate: allowed}
subjects:
  default: a round tree
mood: see https://example.com/more
```
