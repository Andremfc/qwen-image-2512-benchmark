"""Serializa conditioning sem pickle, sem alterar valores ou parâmetros do encoder."""
import json
from pathlib import Path

import torch
from safetensors import safe_open
from safetensors.torch import save_file

ROOT = Path(__file__).resolve().parent
CACHE = ROOT / 'runtime/conditioning-cache'


def cache_path(name):
    if Path(name).name != name or not name.endswith('.safetensors'):
        raise ValueError('Nome de cache inválido')
    CACHE.mkdir(exist_ok=True)
    return CACHE / name


class SaveConditioning:
    @classmethod
    def INPUT_TYPES(cls):
        return {'required': {'positive': ('CONDITIONING',), 'negative': ('CONDITIONING',), 'filename': ('STRING',)}}
    RETURN_TYPES = ('STRING',)
    FUNCTION = 'save'
    OUTPUT_NODE = True
    CATEGORY = 'benchmark'

    def save(self, positive, negative, filename):
        tensors = {}
        def pack(value):
            if isinstance(value, torch.Tensor):
                key = 'tensor_' + str(len(tensors))
                tensors[key] = value.detach().cpu().contiguous().clone()
                return {'tensor_reference': key}
            if isinstance(value, tuple):
                return {'tuple_values': [pack(item) for item in value]}
            if isinstance(value, list):
                return [pack(item) for item in value]
            if isinstance(value, dict):
                return {key: pack(item) for key, item in value.items()}
            if value is None or isinstance(value, (str, int, float, bool)):
                return value
            raise TypeError('Tipo de conditioning não serializável: ' + str(type(value)))
        schema = pack([positive, negative])
        save_file(tensors, str(cache_path(filename)), metadata={'schema': json.dumps(schema), 'torch_version': str(torch.__version__)})
        return (filename,)


class LoadConditioning:
    @classmethod
    def INPUT_TYPES(cls):
        return {'required': {'filename': ('STRING',)}}
    RETURN_TYPES = ('CONDITIONING', 'CONDITIONING')
    FUNCTION = 'load'
    CATEGORY = 'benchmark'

    def load(self, filename):
        with safe_open(str(cache_path(filename)), framework='pt', device='cpu') as source:
            def unpack(value):
                if isinstance(value, dict) and set(value) == {'tensor_reference'}:
                    return source.get_tensor(value['tensor_reference'])
                if isinstance(value, dict) and set(value) == {'tuple_values'}:
                    return tuple(unpack(item) for item in value['tuple_values'])
                if isinstance(value, list):
                    return [unpack(item) for item in value]
                if isinstance(value, dict):
                    return {key: unpack(item) for key, item in value.items()}
                return value
            positive, negative = unpack(json.loads(source.metadata()['schema']))
        return positive, negative
