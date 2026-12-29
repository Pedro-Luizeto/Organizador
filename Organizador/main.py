from datetime import datetime
from pathlib import Path
import shutil


def main():
	base_dir = Path(__file__).resolve().parent
	source_dir = base_dir / "organizador"
	log_path = base_dir / "registro.log"

	if not source_dir.is_dir():
		print(f"Pasta não encontrada: {source_dir}")
		return

	total = 0
	extensions = set()

	for file_path in list(source_dir.iterdir()):
		if not file_path.is_file():
			continue

		extension = file_path.suffix.lower()
		folder_name = extension[1:] if extension else "sem_extensao"
		destination_dir = source_dir / folder_name
		destination_dir.mkdir(exist_ok=True)
		destination = destination_dir / file_path.name


		if destination.exists():
			index = 1
			while True:
				candidate = destination_dir / f"{file_path.stem}_{index}{file_path.suffix}"
				if not candidate.exists():
					destination = candidate
					break
				index += 1

		shutil.move(str(file_path), str(destination))
		timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
		with log_path.open("a", encoding="utf-8") as log_file:
			log_file.write(f"{timestamp} | {file_path.name} | {destination}\n")

		total += 1
		extensions.add(extension or "(sem extensão)")

	print(f"Arquivos organizados: {total}")
	print("Extensões encontradas: " + (", ".join(sorted(extensions)) if extensions else "nenhuma"))


if __name__ == "__main__":
	main()
