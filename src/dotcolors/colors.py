import json
import pathlib

class ColorReg:
	def __init__(self):
		script_dir = pathlib.Path(__file__).resolve().parent
		file_path = script_dir / "colors.json"
		
		with open(file_path, "r", encoding="utf-8") as f:
			self._color_dict = json.load(f)
	
	def __getattr__(self, name):
		formatted_name = name.lower().replace("_", "").replace(" ", "").replace("-", "")
		
		if formatted_name.startswith("#"):
			matches = [k for k, v in self._color_dict.items() if v == formatted_name]
			
			if matches:
				return matches[0]
			
			raise AttributeError(f"'ColorReg' object has no color with hex '{name}'")
		
		formatted_name = formatted_name.replace("gray", "grey")
		
		if formatted_name in self._color_dict:
			return self._color_dict[formatted_name]
		
		raise AttributeError(f"'ColorReg' object has no attribute '{name}'")
	
	def __getitem__(self, name):
		return self.__getattr__(name)
	
	def __dir__(self):
		return list(super().__dir__()) + list(self._color_dict.keys())

colors = ColorReg()
