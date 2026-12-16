# Reteste de desempenho

Este documento registra uma medição separada do benchmark visual de 10 variantes × 3 cenas. O objetivo foi comparar o tempo observado em quatro configurações no mesmo computador, usando o retrato da jovem adulta (prompt A).

## Condições informadas

- Hardware: SERAFIM, Ryzen 7 9700X, NVIDIA RTX 5060 Ti 16 GB e 32 GB de RAM.
- Cena: prompt A, retrato de uma jovem adulta.
- Repetições: três execuções por configuração, após aquecimento.
- Carga concorrente: não foi detectada outra carga relevante na GPU durante as medições.
- Estatística publicada: mediana do tempo, arredondada ao segundo.

## Resultados

| Configuração testada | Mediana |
|---|---:|
| Nunchaku Ultimate Speed FP4 | 1 min 20 s |
| Hippotes NVFP4 v2 | 1 min 26 s |
| ByteShape Q4_K_S | 5 min 44 s |
| ByteShape Q4_K_M | 5 min 47 s |

## Como interpretar

Estes números descrevem as configurações completas executadas neste computador. Não isolam o efeito de GGUF, NVFP4, FP4 ou de qualquer outro formato numérico. Backend, implementação, workflow, carregamento, offload e gerenciamento de memória também influenciam o tempo.

Este reteste é independente da rodada original documentada em [runs.csv](runs.csv) e [runs.json](runs.json). Os tempos individuais por imagem dessas tabelas pertencem à rodada original e não devem ser misturados com as medianas acima.

As três medições individuais de cada configuração não foram incluídas neste resumo. Portanto, este documento publica as medianas informadas, mas não permite avaliar dispersão, amplitude ou variabilidade entre execuções. Não foram inferidos valores individuais a partir das medianas.

Os resultados não constituem um ranking universal nem uma previsão de desempenho para outras máquinas. Para comparações mais amplas, seria necessário publicar as amostras individuais, repetir o protocolo em outros prompts e seeds e documentar integralmente os marcos usados para cronometrar cada etapa.
