"""Reproduz um workflow visual via API local do ComfyUI."""
import argparse
import json
import time
import uuid
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import Request, urlopen


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--workflow', type=Path, required=True)
    parser.add_argument('--server', default='http://127.0.0.1:8188')
    args = parser.parse_args()
    if urlparse(args.server).hostname not in ['127.0.0.1', 'localhost', '::1']:
        parser.error('Este cliente aceita somente um servidor local')
    def api(route, payload=None):
        data = json.dumps(payload).encode() if payload is not None else None
        with urlopen(Request(args.server.rstrip('/') + route, data=data, headers={'Content-Type': 'application/json'}), timeout=30) as response:
            return json.load(response)
    queue = api('/queue')
    if queue['queue_running'] or queue['queue_pending']:
        raise RuntimeError('O servidor está ocupado; aguarde a fila atual terminar')
    workflow = json.loads(args.workflow.read_text(encoding='utf-8'))
    started = time.monotonic()
    prompt_id = api('/prompt', {'prompt': workflow, 'client_id': str(uuid.uuid4())})['prompt_id']
    output = Path('local-results')
    output.mkdir(exist_ok=True)
    for _ in range(3600):
        history = api('/history/' + prompt_id)
        if prompt_id in history:
            result = {'prompt_id': prompt_id, 'total_seconds': time.monotonic()-started, 'workflow_file': args.workflow.name, 'history': history[prompt_id]}
            (output / (prompt_id + '.json')).write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding='utf-8')
            print(result['history']['status']['status_str'], round(result['total_seconds'], 2), 'segundos')
            if result['history']['status']['status_str'] != 'success':
                raise RuntimeError('Falha no workflow; consulte local-results e o log do ComfyUI')
            print('Imagens em', result['history'].get('outputs', {}))
            return
        time.sleep(1)
    raise RuntimeError('Tempo de espera excedido. O cliente não interrompe automaticamente a sua instância.')


if __name__ == '__main__':
    main()
