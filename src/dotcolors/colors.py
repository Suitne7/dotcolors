import json
import pathlib

class ColorReg:
	def __init__(self):
		script_dir = pathlib.Path(__file__).resolve().parent
		file_path = script_dir / "colors.json"

		with open(file_path, "r", encoding="utf-8") as f:
			self._color_dict = json.load(f)

	def __getattr__(self, name):
		formatted_name = name.lower().replace("_", "").replace(" ", "")
		
		if formatted_name in self._color_dict:
			return self._color_dict[formatted_name]
		
		raise AttributeError(f"'ColorReg' object has no attribute '{name}'")

colors = ColorReg()
