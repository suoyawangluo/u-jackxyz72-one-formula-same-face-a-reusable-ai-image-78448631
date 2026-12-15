import os

TEXT = """Paste FACE+STYLE+LIGHT verbatim, same seed/reference; edit {slots}.
FACE Mara Voss,34: long oval, high cheekbones, narrow chin; wide-set amber eyes, low straight brows; straight nose; small mouth, fuller lower lip; mole under L eye, scar R brow tail; copper hair, widow's peak; freckled nose, olive skin.
STYLE+LIGHT: dry-brush gouache, paper grain; palette teal/ochre/rust/cream only; 3200K key upper-left 45°, shadow right, teal rim right, catchlight 10 o'clock, soft contrast; no photoreal/3D/anime/neon.
TEMPLATE [FACE][STYLE+LIGHT]{SCENE=studio}{POSE=3/4,chin level}{WARDROBE=rust coat}{CAMERA=50mm waist-up} --no new face/age/hair/text. New person: FACE only.
SCENES Mara: rain market, umbrella; night train, teal scarf; desert noon, cream shirt—same mole/scar/freckles/hairline, palette, key, rim.
CHECK pass/fail: amber wide-set eyes+catchlight? mole L/scar R/widow's peak? nose-mouth ratio, 5-finger hands? key upper-left/shadow right/teal rim? palette/grain, no gloss? Fail: rerun.
"""
assert 1 <= len(TEXT) <= 1000, len(TEXT)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT))
