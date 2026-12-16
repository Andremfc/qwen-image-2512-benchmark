"""Baixa uma variante e verifica SHA 256. Não baixa o acervo inteiro por padrão."""
import argparse
import hashlib
import json
from pathlib import Path
from urllib.parse import quote
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    value = hashlib.sha256()
    with path.open('rb') as source:
        for chunk in iter(lambda: source.read(8*1024*1024), b''):
            value.update(chunk)
    return value.hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--list', action='store_true')
    parser.add_argument('--model', help='Nome exato do arquivo em models.json')
    parser.add_argument('--include-components', action='store_true')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    manifest = json.loads((ROOT / 'models.json').read_text())
    if args.list:
        for item in manifest:
            print(Path(item['filename']).name, round(item['bytes']/10**9, 2), 'GB', item['repo'])
        return
    if not args.model or not args.output:
        parser.error('Informe --model e --output ou use --list')
    selected = [item for item in manifest if Path(item['filename']).name == args.model]
    if len(selected) != 1:
        parser.error('Arquivo não encontrado ou ambíguo')
    if args.include_components:
        selected += [item for item in manifest if item['folder'] in ['text_encoders', 'vae']]
    for item in selected:
        target = args.output / item['folder'] / Path(item['filename']).name
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists():
            if target.stat().st_size == item['bytes'] and digest(target) == item['sha256']:
                print('Já verificado', target.name)
                continue
            raise RuntimeError('Arquivo existente com hash diferente; preserve e confira antes de continuar: ' + str(target))
        temporary = target.with_suffix(target.suffix + '.download')
        if temporary.exists():
            raise RuntimeError('Download anterior incompleto. Preserve ou remova o .download antes de tentar novamente.')
        url = f"https://huggingface.co/{item['repo']}/resolve/{item['revision']}/{quote(item['filename'], safe='/')}"
        print('Baixando', target.name, flush=True)
        with urlopen(url, timeout=120) as response, temporary.open('xb') as output:
            for chunk in iter(lambda: response.read(8*1024*1024), b''):
                output.write(chunk)
        if temporary.stat().st_size != item['bytes'] or digest(temporary) != item['sha256']:
            raise RuntimeError('Falha na verificação de tamanho ou SHA 256')
        temporary.replace(target)
        print('Verificado', target.name, flush=True)


if __name__ == '__main__':
    main()
