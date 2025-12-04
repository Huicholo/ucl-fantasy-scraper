from pathlib import Path
import logging




def setup_logging(log_path: str='logs/app.log') -> None:
Path(log_path).parent.mkdir(parents=True, exist_ok=True)
logging.basicConfig(filename=log_path, level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')




def ensure_data_dirs(cfg: dict) -> None:
for p in cfg.get('data_paths', {}).values():
Path(p).mkdir(parents=True, exist_ok=True)