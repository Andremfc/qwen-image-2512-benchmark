# Lendo os nomes dos arquivos

O nome pode misturar a família do modelo, quem o converteu, a representação numérica, a receita de quantização, o formato do arquivo e a revisão. Esses campos respondem perguntas diferentes.

## Qwen Image 2512

Qwen Image é a família de geração de imagens. 2512 identifica a edição de dezembro de 2025. Os dez arquivos desta comparação derivam dessa edição. Não são dez modelos base treinados de forma independente. [Modelo original da edição](https://huggingface.co/Qwen/Qwen-Image-2512).

## Q4 K M e 4,45 bpw

- **Q** identifica uma quantização.
- **4** indica a família de quantização de aproximadamente quatro bits. Não significa que todos os tensores tenham exatamente quatro bits por peso.
- **K** identifica os métodos de quantização por blocos dessa família, conhecidos como K quants.
- **M** significa Medium na nomenclatura usual e distingue uma receita da variante S, Small. Essas letras não indicam o número de parâmetros do modelo base.
- **4,45 bpw** significa cerca de 4,45 bits por peso em média, conforme informado pelo produtor desse arquivo. A média incorpora a escolha de tipos de tensores e suas escalas. Não é o tamanho do download em GB nem uma nota de qualidade.

A ByteShape usa seleção de tipos por tensor com ShapeLearn. O rótulo Q4_K_M não torna sua distribuição de precisões idêntica à da Unsloth. Compare o arquivo exato, o tamanho, os metadados e os resultados. [Inventário ByteShape](https://huggingface.co/byteshape/Qwen-Image-2512-GGUF) e [implementação e nomenclatura GGML](https://github.com/ggml-org/llama.cpp/tree/master/ggml).

Q3 e Q5 seguem a mesma ideia de família aproximada de bits. S e M distinguem receitas, sem garantir que uma sempre será melhor em toda imagem. O Unsloth também mantém partes importantes em maior precisão. [Distribuição Unsloth](https://huggingface.co/unsloth/Qwen-Image-2512-GGUF).

## Hippotes NVFP4 v2

- **Hippotes** é o perfil que publicou a conversão.
- **NVFP4** é uma representação de quatro bits em ponto flutuante da NVIDIA, com escalas associadas a blocos. Os valores usam o formato E2M1, e blocos de 16 elementos compartilham uma escala FP8 E4M3.
- **v2** é a revisão dessa conversão. O produtor informa calibração revista e preservação de algumas camadas em BF16. Não significa Qwen Image versão 2.

O suporte do hardware e do backend importa. Um arquivo de quatro bits não garante que o mecanismo use operações FP4 nativas. [Formato NVIDIA](https://docs.nvidia.com/deeplearning/transformer-engine/features/low_precision_training/nvfp4/nvfp4.html) e [descrição Hippotes](https://huggingface.co/Hippotes/Qwen-Image-2512-quants).

## Nunchaku Speed Balance e Best Quality

Nunchaku é o mecanismo de inferência associado ao SVDQuant. Os nomes Speed, Balance e Best Quality são rótulos das conversões publicadas pela QuantFunc. Na inspeção local dos três arquivos, os ranks auxiliares eram 32, 128 e 256. Isso muda mais que o tamanho do nome: há diferenças na configuração e no custo da representação. Esses nomes não são o resultado da nossa avaliação visual. [Pesos QuantFunc](https://huggingface.co/QuantFunc/Nunchaku-Qwen-Image-2512) e [Nunchaku](https://github.com/nunchaku-tech/nunchaku).

## GGUF e safetensors

São formatos de armazenamento. GGUF reúne tensores e metadados e aceita diferentes tipos numéricos. Safetensors também armazena tensores e metadados e pode conter pesos BF16, FP8, NVFP4 e outros. A extensão não informa sozinha a qualidade ou a velocidade. [Especificação GGUF](https://github.com/ggml-org/ggml/blob/master/docs/gguf.md) e [safetensors](https://huggingface.co/docs/safetensors/index).

## As outras partes

O **transformer de difusão** constrói a representação da imagem. O **text encoder** transforma o prompt em condicionamento. O **VAE** converte entre a representação latente e os pixels. Eles também ocupam RAM, VRAM e disco. A quantização do arquivo principal não descreve sozinha todo o pipeline. [Componentes e workflow ComfyUI](https://docs.comfy.org/tutorials/image/qwen/qwen-image-2512).

**Seed** controla a inicialização pseudoaleatória. **Steps** são etapas de amostragem, e **CFG** regula a orientação pelo condicionamento. **Offload** move partes do trabalho entre GPU e CPU para administrar memória. Mesma seed ajuda uma comparação, mas não garante pixels idênticos entre implementações.
