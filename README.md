# Qwen Image local benchmark

Um guia em português para entender as versões quantizadas e comparar imagens locais.

Rodada ilustrativa de **10 arquivos × 3 cenas**, seed **42**. **30/30 imagens disponíveis**. Rodada concluída.

As dez variantes derivam do Qwen Image 2512. Não são dez modelos base independentes.

## Comece aqui

- [O que significa a sopa de letras](docs/GLOSSARIO.md)
- [Como baixar e testar uma variante](docs/COMO_TESTAR.md)
- [Protocolo e limitações](docs/METODOLOGIA.md)
- [Reteste de desempenho: medianas](results/RETESTE_DESEMPENHO.md)
- [Medições da rodada original: CSV](results/runs.csv) e [JSON](results/runs.json)

## Comparação visual

Parâmetros de geração: 1024 × 1024, batch 1, 50 steps, CFG 4, Euler/simple, shift 3.1. Sem Lightning. Os arquivos de encoder e VAE são compartilhados. O Nunchaku usa outro runtime e offload validado. As condições de memória e cache estão registradas.

### A Retrato casual de uma jovem adulta

**Prompt usado**

> A candid, unretouched smartphone photograph of a 24-year-old East Asian woman with short, slightly messy black bob hair, standing inside a modest university dormitory room. She is wearing a simple white off-shoulder cotton blouse, looking directly into the camera with a subtle, natural, slightly asymmetric smile. Behind her are a wooden desk, a metal bunk bed with casually arranged bedding, books and ordinary personal belongings. Soft natural daylight enters from a nearby window. Realistic skin pores, faint blemishes, subtle freckles, fine facial hair, natural under-eye texture, individual hair strands, imperfect hair placement, realistic facial asymmetry, authentic human expression, physically plausible lighting, natural skin tones, ordinary smartphone camera photography. No beauty filter, no professional retouching, no cinematic grading. The photograph should feel like a genuine everyday snapshot rather than an AI-generated portrait.

![Comparativo prompt A](results/panels/prompt-A.jpg)

| Variante | Tempo da rodada original (s) | VRAM pico GiB | RAM processo GiB | Texto pré codificado | Imagem |
|---|---:|---:|---:|---|---|
| Nunchaku Speed FP4 | 78.7 | 13.35 | 17.01 | Não | [Abrir](results/images/nunchaku_qwen_image_2512_ultimate_speed_fp4_A_42.jpg) |
| Nunchaku Balance FP4 | 84.4 | 14.13 | 18.50 | Não | [Abrir](results/images/nunchaku_qwen_image_2512_balance_fp4_A_42.jpg) |
| Nunchaku Best Quality FP4 | 92.3 | 14.45 | 18.60 | Não | [Abrir](results/images/nunchaku_qwen_image_2512_best_quality_fp4_A_42.jpg) |
| Hippotes NVFP4 v2 | 85.3 | 14.28 | 5.91 | Não | [Abrir](results/images/qwen-image-2512-nvfp4-v2_A_42.jpg) |
| ByteShape Q3_K_S 3.04 bpw | 336.3 | 11.87 | 9.84 | Não | [Abrir](results/images/Qwen-Image-2512-Q3_K_S-3.04bpw_A_42.jpg) |
| ByteShape Q4_K_S 3.98 bpw | 373.9 | 11.68 | 11.70 | Não | [Abrir](results/images/Qwen-Image-2512-Q4_K_S-3.98bpw_A_42.jpg) |
| ByteShape Q4_K_M 4.45 bpw | 362.9 | 11.73 | 13.16 | Não | [Abrir](results/images/Qwen-Image-2512-Q4_K_M-4.45bpw_A_42.jpg) |
| ByteShape Q5_K_S 5.10 bpw | 357.1 | 12.95 | 14.46 | Não | [Abrir](results/images/Qwen-Image-2512-Q5_K_S-5.10bpw_A_42.jpg) |
| Unsloth Q4_K_M | 313.1 | 12.88 | 15.01 | Não | [Abrir](results/images/qwen-image-2512-Q4_K_M_A_42.jpg) |
| Unsloth Q5_K_M | 367.0 | 12.82 | 19.44 | Não | [Abrir](results/images/qwen-image-2512-Q5_K_M_A_42.jpg) |

### B Retrato de um homem de 65 anos

**Prompt usado**

> An unretouched close-up photograph of a 65-year-old Brazilian man sitting near a window in an ordinary home, natural facial wrinkles, visible skin pores, gray beard stubble, realistic age spots, textured skin, slightly tired eyes, subtle expression, natural afternoon daylight, documentary photography, no beauty filter.

![Comparativo prompt B](results/panels/prompt-B.jpg)

| Variante | Tempo da rodada original (s) | VRAM pico GiB | RAM processo GiB | Texto pré codificado | Imagem |
|---|---:|---:|---:|---|---|
| Nunchaku Speed FP4 | 101.8 | 13.19 | 13.33 | Sim | [Abrir](results/images/nunchaku_qwen_image_2512_ultimate_speed_fp4_B_42.jpg) |
| Nunchaku Balance FP4 | 98.5 | 13.19 | 13.86 | Sim | [Abrir](results/images/nunchaku_qwen_image_2512_balance_fp4_B_42.jpg) |
| Nunchaku Best Quality FP4 | 109.8 | 13.51 | 15.51 | Sim | [Abrir](results/images/nunchaku_qwen_image_2512_best_quality_fp4_B_42.jpg) |
| Hippotes NVFP4 v2 | 94.2 | 14.26 | 5.87 | Não | [Abrir](results/images/qwen-image-2512-nvfp4-v2_B_42.jpg) |
| ByteShape Q3_K_S 3.04 bpw | 327.3 | 8.22 | 7.71 | Sim | [Abrir](results/images/Qwen-Image-2512-Q3_K_S-3.04bpw_B_42.jpg) |
| ByteShape Q4_K_S 3.98 bpw | 356.8 | 10.57 | 10.45 | Sim | [Abrir](results/images/Qwen-Image-2512-Q4_K_S-3.98bpw_B_42.jpg) |
| ByteShape Q4_K_M 4.45 bpw | 358.3 | 11.69 | 11.35 | Sim | [Abrir](results/images/Qwen-Image-2512-Q4_K_M-4.45bpw_B_42.jpg) |
| ByteShape Q5_K_S 5.10 bpw | 352.6 | 13.01 | 12.63 | Sim | [Abrir](results/images/Qwen-Image-2512-Q5_K_S-5.10bpw_B_42.jpg) |
| Unsloth Q4_K_M | 308.7 | 12.91 | 13.52 | Sim | [Abrir](results/images/qwen-image-2512-Q4_K_M_B_42.jpg) |
| Unsloth Q5_K_M | 363.9 | 12.94 | 17.62 | Sim | [Abrir](results/images/qwen-image-2512-Q5_K_M_B_42.jpg) |

### E Placa com texto em português

**Prompt usado**

> A realistic photograph of a contemporary Brazilian medical clinic reception desk, natural daylight, realistic materials, a professional sign on the wall displaying the exact Portuguese text "CENTRO DE PESQUISA CLÍNICA", smaller text reading "ATENDIMENTO E INOVAÇÃO", accurate spelling, readable typography, realistic architectural photography.

![Comparativo prompt E](results/panels/prompt-E.jpg)

| Variante | Tempo da rodada original (s) | VRAM pico GiB | RAM processo GiB | Texto pré codificado | Imagem |
|---|---:|---:|---:|---|---|
| Nunchaku Speed FP4 | 83.2 | 12.10 | 13.19 | Sim | [Abrir](results/images/nunchaku_qwen_image_2512_ultimate_speed_fp4_E_42.jpg) |
| Nunchaku Balance FP4 | 87.5 | 13.19 | 14.02 | Sim | [Abrir](results/images/nunchaku_qwen_image_2512_balance_fp4_E_42.jpg) |
| Nunchaku Best Quality FP4 | 97.5 | 14.54 | 15.75 | Sim | [Abrir](results/images/nunchaku_qwen_image_2512_best_quality_fp4_E_42.jpg) |
| Hippotes NVFP4 v2 | 89.4 | 14.20 | 4.57 | Não | [Abrir](results/images/qwen-image-2512-nvfp4-v2_E_42.jpg) |
| ByteShape Q3_K_S 3.04 bpw | 313.9 | 9.01 | 6.45 | Sim | [Abrir](results/images/Qwen-Image-2512-Q3_K_S-3.04bpw_E_42.jpg) |
| ByteShape Q4_K_S 3.98 bpw | 347.5 | 10.51 | 10.01 | Sim | [Abrir](results/images/Qwen-Image-2512-Q4_K_S-3.98bpw_E_42.jpg) |
| ByteShape Q4_K_M 4.45 bpw | 349.8 | 11.63 | 9.38 | Sim | [Abrir](results/images/Qwen-Image-2512-Q4_K_M-4.45bpw_E_42.jpg) |
| ByteShape Q5_K_S 5.10 bpw | 344.2 | 13.04 | 12.89 | Sim | [Abrir](results/images/Qwen-Image-2512-Q5_K_S-5.10bpw_E_42.jpg) |
| Unsloth Q4_K_M | 301.4 | 12.97 | 13.70 | Sim | [Abrir](results/images/qwen-image-2512-Q4_K_M_E_42.jpg) |
| Unsloth Q5_K_M | 357.7 | 12.94 | 16.63 | Sim | [Abrir](results/images/qwen-image-2512-Q5_K_M_E_42.jpg) |

## Como interpretar

Uma seed por cena demonstra resultados e não estabelece um ranking universal. Mesma seed não garante o mesmo resultado numérico entre backends. Tempos com e sem codificação do texto não são diretamente equivalentes. Resultados reutilizados foram coletados antes dos novos. Os valores incluem condições de cache diferentes e não devem ser tratados como teste isolado do formato numérico.

Os tempos nas três tabelas de comparação visual são da **rodada original**, por imagem. Eles não são as medianas do reteste de desempenho apresentado separadamente abaixo.

A VRAM é o uso global amostrado da GPU. RAM se refere ao processo de inferência. Arquivos menores não garantem menor tempo. Não há notas automáticas de qualidade apresentadas como avaliação humana.

As imagens públicas são cópias JPEG dos PNGs locais, sem aprimoramento por IA e sem metadados do computador. Os hashes dos PNGs de origem e dos JPEGs estão no JSON.

## Reteste de desempenho

Foi realizado um reteste separado no prompt A (retrato da jovem adulta), com três execuções por configuração após aquecimento e sem outra carga relevante detectada na GPU. As medianas observadas foram:

| Configuração | Mediana |
|---|---:|
| Nunchaku Ultimate Speed FP4 | 1 min 20 s |
| Hippotes NVFP4 v2 | 1 min 26 s |
| ByteShape Q4_K_S | 5 min 44 s |
| ByteShape Q4_K_M | 5 min 47 s |

Esses resultados comparam as configurações completas executadas no SERAFIM, não formatos numéricos em abstrato. As amostras individuais das três execuções ainda não estão publicadas. O protocolo, as limitações e a separação em relação à rodada original estão descritos em [RETESTE_DESEMPENHO.md](results/RETESTE_DESEMPENHO.md).

## Ambiente observado

SERAFIM, Windows 11 Pro, Ryzen 7 9700X, RTX 5060 Ti 16 GB, RAM 32 GB. ComfyUI 0.47.2. Backend nativo PyTorch 2.12.1+cu130, Nunchaku PyTorch 2.11.0+cu130 e Nunchaku 1.2.1. Não são requisitos universais para outras máquinas.

## Licenças

Scripts próprios deste projeto sob MIT. Pesos não são redistribuídos. Consulte a licença de cada repositório de modelo e de cada backend. O patch Nunchaku é aplicado sobre código de terceiros e deve acompanhar a licença do projeto de origem.
