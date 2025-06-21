import os
from datasets import load_dataset, DownloadConfig

hf_token = os.environ.get("HF_TOKEN")

def get_file_path_by_task_id(task_id: str) -> str:
    # Carica solo lo split richiesto, non tutto all'avvio
    ds = load_dataset(
        "gaia-benchmark/GAIA",
        name="2023_all",    # oppure altri split
        split="validation",
        download_config=DownloadConfig(resume_download=False),
        cache_dir="~/.cache/hf_gaia",
        token=hf_token      # <-- usa il token dal secret!
    )
    # Filtra la riga per task_id
    filtered = ds.filter(lambda x: x["task_id"] == task_id)
    if len(filtered) == 0:
        return ""
    file_path = filtered[0].get("file_path", "")
    # Scarica effettivamente il file solo ora se necessario (es: con .download_and_prepare() o usando file_path)
    # Se serve restituire il path locale, qui serve implementare il download (se il file_path è solo url o id)
    return file_path