"""Rebuild the positioned scene geometry in build/showcase."""
import sys
from pathlib import Path
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
part_id = "oobb_part_phone_ios_iphone_11_phone_model_11_width_7_height_12_depth"
folder = root / "parts"/part_id
cache = root/"build/showcase"
cache.mkdir(parents=True,exist_ok=True)
from phone_assembly import records,prepare_scene
part = next(data for path,data in records(filter=part_id) if path==folder)
job,steps,printed,overlaps = prepare_scene(folder=folder,part=part,scratch=cache,output=cache)
