import pandas as pd
from pathlib import Path
from typing import Dict


def load_cleaned_country_data(data_dir: str | Path = "data") -> Dict[str, pd.DataFrame]:
	data_path = Path(data_dir)
	candidates = {
		"Benin": data_path / "benin_clean.csv",
		"Sierra Leone": data_path / "sierra_leone_clean.csv",
		"Togo": data_path / "togo_clean.csv",
	}
	loaded: Dict[str, pd.DataFrame] = {}
	for country, path in candidates.items():
		if path.exists():
			try:
				df = pd.read_csv(path, parse_dates=["Timestamp"])
				df["Country"] = country
				loaded[country] = df
			except Exception:
				# Skip unreadable files
				continue
	return loaded


