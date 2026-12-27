"""Arrange this project in millimetres. The studio supplies the Blender primitives."""
PART = ROOT / "parts" / "oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth"


def arrange(**kwargs):
    bench(330,pad=False)
    cache=ROOT/"build/showcase"
    for name in ("rear","front","phone","power","volume_up","volume_down"):
        shade="glass" if name=="phone" else "teal" if name=="front" else "black"
        mesh(cache/(name+".stl"),shade,(0,0,1.84 if name=="phone" else 0))
    for x in (-67.5,67.5):
        for y in (-45,45):
            hardware("cs12",(x,y,12),shade="black")
            hardware("nut3",(x,y,0))
    for i in range(46):
        h=2+28*abs(math.sin(i*.63)*math.cos(i*.17))
        box("Audio meter","teal" if i<31 else "wire",(-52+i*2.3,0,10.25),(1.4,h,.13))
    box("Playback","white",(0,-24,10.25),(100,1,.15))
    disc("Position","white",(-15,-24,10.4),2.3,.5)
    camera(306,(0,0,5),(.48,-1.32,1.46))
