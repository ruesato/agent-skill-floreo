---
name: bad
description: Fails on purpose
floreo-contract: 1
accent-policy: brand
mood: wild
---

```css
:root{
  --cb:#ffffff;
  --ct:light-dark(#aaaaaa,#555555);
  --cm:light-dark(#bbbbbb,#666666);
  --ca:#1f6f4a;
}
```

```css extra
@import url("https://example.com/x.css");
body{background:url(https://example.com/a.png);box-shadow:0 2px 8px #0003}
.x::after{content:"</style><script>alert(1)</script>"}
.a{animation:spin 1s infinite}
```
