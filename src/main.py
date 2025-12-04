"""Entry point para correr el pipeline básico:
1. (opcional) obtener players master
2. scrapear últimos N partidos por jugador (Sofascore + FotMob)
3. guardar raw
4. limpiar, merge, analizar
"""
import yaml
from pathlib import Path
from src.utils.helpers import setup_logging, ensure_data_dirs




def main():
cfg = yaml.safe_load(Path('config/params.yaml').read_text())
setup_logging()
ensure_data_dirs(cfg)
# TODO: orquestar llamadas a los módulos
print('Pipeline skeleton — implementar pasos')




if __name__ == '__main__':
main()