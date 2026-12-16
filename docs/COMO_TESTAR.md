# Comece com uma variante

1. Confira sua GPU, RAM, espaço em disco e a compatibilidade do backend. Os resultados deste projeto pertencem a uma RTX 5060 Ti e não são previsão de desempenho para outras máquinas.
2. Instale o ComfyUI seguindo a [documentação oficial](https://docs.comfy.org/installation). O [tutorial Qwen Image 2512](https://docs.comfy.org/tutorials/image/qwen/qwen-image-2512) explica os componentes.
3. Para GGUF, instale [ComfyUI GGUF](https://github.com/city96/ComfyUI-GGUF). Para Nunchaku, siga [ComfyUI Nunchaku](https://github.com/nunchaku-tech/ComfyUI-nunchaku) e escolha uma wheel compatível com Python, PyTorch e CUDA. A instalação testada está descrita em METODOLOGIA.md. NVFP4 requer o caminho compatível do ComfyUI e da GPU.
4. Liste os arquivos disponíveis: `python scripts/download_model.py --list`.
5. Baixe apenas uma variante e os componentes compartilhados, por exemplo: `python scripts/download_model.py --model qwen-image-2512-nvfp4-v2.safetensors --include-components --output CAMINHO_DOS_MODELOS_COMFYUI`.
6. Se já possui encoder e VAE, confira os nomes e hashes em models.json antes de decidir baixar novamente. O script verifica arquivos existentes. Não há necessidade de baixar os dez modelos.
7. Com o servidor ComfyUI local ativo, execute: `python scripts/generate.py --workflow workflows/qwen-image-2512-nvfp4-v2_A.json --server http://127.0.0.1:8188`. Esse comando envia uma imagem para o servidor informado. Escolha uma porta da sua própria instalação e evite concorrer com outra geração.
8. Mantenha os parâmetros e mude o arquivo do modelo. Compare resultados dentro do mesmo prompt e seed. Para uma conclusão mais forte, amplie depois o número de prompts e seeds.

O cliente grava o retorno e o tempo de execução em local-results. As imagens ficam no diretório de saída do seu ComfyUI. Os workflows usam nomes de arquivos exatos e exigem que os plugins correspondentes estejam disponíveis.

O pico de memória pode depender da ordem de carregamento. Os workflows completos do repositório incluem o encoder durante a geração. Em uma máquina com menos RAM livre, eles podem precisar de offload ou da estratégia de conditioning separado descrita na metodologia. O patch Nunchaku desta experiência não é aplicado automaticamente e deve ser revisado na cópia isolada da revisão indicada.

As medições detalhadas publicadas vieram do monitor local do experimento. O cliente simples deste repositório serve à reprodução visual e não replica sozinho toda a instrumentação.
