from datasets import load_dataset, DownloadConfig

#  ⚠️  GAIA ha uno script Python custom → trust_remote_code=True
ds = load_dataset(
        "gaia-benchmark/GAIA",
        name="2023_all",            # oppure 2023_all, 2023_level2, …
        split="validation",
        trust_remote_code=True,        # esegue GAIA.py e usa il DownloadManager
        download_config=DownloadConfig(
            resume_download=False      # evita path “fantasma”
        ),
        cache_dir="~/.cache/hf_gaia",   # dove vuoi tu
        token=True
)
ds_df = ds.to_pandas()

def get_file_path_by_task_id(task_id : str) -> str:
    row = ds_df[ds_df['task_id'] == '99c9cc74-fdc8-46c6-8f8d-3ce2d3bfeea3'].to_dict() or {}
    return row.get("file_path", "")