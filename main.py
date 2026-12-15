"""Reusable AI image formula: Nara Kirana's face, Portra style and 5600K light, locked."""

import os

ENTRY = """PASTE FACE+STYLE VERBATIM;change only[slots];new face=swap FACE.
FACE=Nara Kirana,29,Indonesian,long-oval1.32:1,square jaw,warm-tan pores,nose freckles,almond dark-brown eyes(0.46 gap),straight brows(left nick),straight nose/wide nostrils,full lower lip,chin cleft,3mm mole8mm below-left mouth,centre-part collarbone black hair,widow's peak,silver right-temple streak.
STYLE/LIGHT=Portra400 teal/amber/cream#2F5D5A/#D9A441/#F2E6CF,grain,no filter;5600K key left45deg,3:1,catchlight10,amber rim right,ambient ignored.
TEMPLATE=[FACE]+[STYLE]+[POSE=3/4 chin-level]+[WARDROBE=rust shirt]+[CAMERA=85mm f/2.8]+[SCENE=tram,Jakarta];seed,ref0.85.NEG=other woman,age/eye drift,plastic skin,extra mole/fingers,text.
SCENES:1 Nara(mole+streak),default scene.2 Same Nara,ferry night,navy coat,key left5600K.3 Same Nara,library ladder,cream blouse,close-up.
CHECK pass/fail:mole/streak/nick?eye-gap/jaw same?key-left3:1,catchlight10?palette hexes only?pores+grain,5fingers,no text?Fail:reroll,fix failed slot."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
