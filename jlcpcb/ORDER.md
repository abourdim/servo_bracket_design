# Ordering the brackets from JLCPCB (JLC3DP)

Quote page: https://jlc3dp.com/3d-printing-quote (same account as JLCPCB)

| File | Part | Size | Price each, 2026-12-19 |
|---|---|---|---|
| `SG90_cradle.step` | Cradle | 45 x 16.7 x 14 mm | $1.16 (EUR 1.09) |
| `SG90_Ustrap.step` | U-strap | 44 x 13.9 x 8 mm | $1.05 (EUR 0.98) |

Shipping estimate when signed in: EUR 1.40 (Global Standard Direct Line, 10-12 business days).

## Settings

| Field | Value |
|---|---|
| 3D Technology | MJF (Nylon) |
| Material | PA12-HP Nylon |
| Color | Black |
| Surface finish | Dyeing, dyed black |
| Thread | No |
| Product desc | Connectors, Brackets, fasteners > Plastic Bracket (HS 392690) |
| Build time | Standard, 3 days |

Nylon rather than the default 9600 resin ($0.32 each): the strap clamps by flexing and the cradle takes self-tapping
screws, and the resin is more brittle.

## Fit at the JLC3DP tolerance (+-0.3 mm)

- U-strap: inside height 11.4 mm, still grips an 11.8 mm SG90 at the loose end (0.1 mm left) and takes a 12.2 mm MG90S.
- Cradle window 23.3 x 12.7 mm: at the tight end 0.2 mm is left around a 22.8 x 12.2 mm MG90S.
- Measure your servo before ordering: clones vary.
- Neither part has been printed or test-fitted yet, so order one of each first.

After changing a design, rebuild it and copy the STEP files here again:

```bash
cp cad/SG90_bracket.step jlcpcb/SG90_cradle.step && cp cad/SG90_Ubracket.step jlcpcb/SG90_Ustrap.step
```
