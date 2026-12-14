---
name: spec-sheet
description: Spec sheet: warm drafting paper, olive-black ink, hairline structure, mono labels, numbered sections, ruled fact lists and one aqua accent
floreo-contract: 1
accent-policy: brand
---

```css
:root{
  --f-h:system-ui,-apple-system,'Segoe UI','Helvetica Neue',sans-serif;
  --cb:light-dark(#f3efe4,#1b1c15);
  --cs:light-dark(#faf7ee,#23241c);
  --cs2:light-dark(#e9e4d4,#1f2018);
  --cbr:light-dark(#b9b39e,#4a4c3b);
  --ct:light-dark(#25281d,#ece8da);
  --cm:light-dark(#3f4232,#cfcbb9);
  --cq:light-dark(#555847,#a9a692);
  --ca:#1a8f88;
  --con:#0b1412;
  --cab:light-dark(#d9ece8,#17302e);
  --cw-bg:light-dark(#efe1c6,#3a2f18);
  --cg-bg:light-dark(#dde6d6,#1f2d1c);
  --cr-bg:light-dark(#efd9d2,#3c2420);
  --cc:light-dark(#25281d,#121310);
  --code-edge:light-dark(transparent,#4a4c3b);
  --r:0px;
  --w-pg:820px;
  --w-h:600;
  --t-h1:clamp(1.9rem,1.5rem + 1.6vw,2.4rem);
  --t-h2:1.25rem;
  --body-lh:1.65;
}
```

```css extra
/* Numbered sections, like the clauses of a spec. */
main{counter-reset:spec}
.sc>h2{counter-increment:spec;display:flex;align-items:baseline;gap:.9rem;letter-spacing:.01em}
.sc>h2::before{content:counter(spec,decimal-leading-zero);font-family:var(--f-m);font-size:.75rem;font-weight:400;letter-spacing:.08em;color:var(--cat);flex:none;min-width:1.6rem}
/* Drafting-sheet header: a heavy rule with a tick row under it. */
.hd{border-bottom:0;padding-bottom:1.75rem;position:relative}
.hd::after{content:"";position:absolute;left:0;right:0;bottom:0;height:9px;border-top:2px solid var(--ct);background:repeating-linear-gradient(90deg,var(--ct) 0 1px,transparent 1px 10px) 0 0/100% 9px no-repeat;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.ey{display:inline-block;border:1px solid var(--cbr);padding:.15rem .5rem;margin-bottom:1rem}
.sub{font-family:var(--f-m);font-size:.9rem;color:var(--cq)}
/* Ruled fact list: label column, hairline between rows. */
.kv{align-items:stretch;grid-template-columns:minmax(7rem,13rem) minmax(0,1fr);gap:0 1.25rem;max-width:none;border-top:1px solid var(--ct)}
.kv dt{padding:.55rem 0;border-bottom:1px dotted var(--cbr);text-transform:uppercase;letter-spacing:.06em;font-size:.75rem}
.sc .kv dd{margin:0;padding:.55rem 0;border-bottom:1px dotted var(--cbr)}
@media(max-width:640px){.kv{grid-template-columns:minmax(0,1fr)}.kv dt{border-bottom:0;padding-bottom:0}}
/* Tables ruled top and bottom only. */
.tbl{border-top:2px solid var(--ct);border-bottom:1px solid var(--ct)}
.tbl td{border-bottom:1px dotted var(--cbr)}
/* Callouts as boxed notes. */
.note,.warn,.tip{border:1px solid var(--cbr)}
.fn{border-top:2px solid var(--ct)}
```
