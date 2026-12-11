"""Write public/i18n.js (EN/TR language runtime + Turkish dictionary). Run before vite build."""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "i18n"))
from dicts import MAG, MAG_META  # noqa: E402

runtime = (HERE / "i18n" / "runtime.js").read_text(encoding="utf-8")
config = {"dict": MAG, "meta": MAG_META, "base": "https://magneticsurgeryturkiye.com", "framer": False}
out = HERE.parent / "public" / "i18n.js"
out.write_text(runtime.replace("__CONFIG__", json.dumps(config, ensure_ascii=False)), encoding="utf-8")
print("wrote", out)
