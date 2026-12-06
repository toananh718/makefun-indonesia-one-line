from pathlib import Path

LINE = "Indonesia: sunrise over volcanoes, lunch from a street cart that changes your life, and beaches so clear you will check your flight home twice before leaving."

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(LINE, encoding="utf-8")
print(LINE)
