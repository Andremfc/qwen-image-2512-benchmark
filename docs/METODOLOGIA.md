# Uma comparação ilustrativa em uma máquina

Dez arquivos derivados de Qwen Image 2512, três prompts A B E e seed 42. Resolução 1024 × 1024, batch 1, 50 steps, CFG 4, Euler/simple, shift 3.1, sem LoRA. Os prompts completos estão em prompts.json. A pede uma jovem adulta em quarto universitário, B um homem de 65 anos e E duas frases exatas numa recepção de clínica.

Doze imagens válidas anteriores foram reaproveitadas. A rodada final completa as dezoito combinações ausentes. O JSON identifica reuso, datas, parâmetros, arquivo exato, revisão dos pesos e hashes das imagens. Reuso economiza processamento, mas as datas e condições de carga não são iguais.

Cada nova imagem inicia em um servidor dedicado novo. Para reduzir o pico de RAM atual, o mesmo encoder é executado em processo separado antes do transformer. O conditioning é salvo em safetensors, preservando os tensores e dtypes, e carregado durante a geração. A preparação tem tempo e hash próprios. Isso não modifica o prompt nem troca o encoder. Entretanto, o total dessas novas gerações exclui a codificação do texto, ao contrário de algumas medições anteriores. Não usar essa diferença de tempo como prova de ganho do formato.

Os workflows públicos reconstituem o pipeline visual completo com CLIPTextEncode padrão e KSampler. São JSONs da API, enviados pelo cliente scripts/generate.py, e não arquivos da interface gráfica para arrastar na tela. Reproduzem os parâmetros visuais, mas não a estratégia de cache nem toda a telemetria local. O helper de serialização está incluído como referência e exige sua configuração no ComfyUI para reproduzir a estratégia de memória.

Nunchaku usa PyTorch 2.11.0+cu130, Nunchaku 1.2.1 e plugin b600f879a777fdef1466c362e850f7e8c31bf89a. O backend nativo usa PyTorch 2.12.1+cu130, ComfyUI 0.47.2 e Comfy Kitchen 0.2.42. GGUF usa ComfyUI GGUF 6ea2651e7df66d7585f6ffee804b20e92fb38b8a. Speed e Balance mantêm 60 blocos na GPU, Best 55, offload ativo e pin desativado. A cópia isolada Nunchaku recebe o patch de construção meta para evitar duplicação temporária de pesos. Esses detalhes limitam comparações que tentem atribuir tudo à quantização.

O tempo total contém carga, transferências, inferência e observação. O tempo do sampler também inclui carga tardia. Não há separação completa de inferência pura. VRAM é uso global da GPU, amostrado por nvidia-smi. RAM é RSS do processo. Energia é a integral amostral da potência da GPU, sem abranger o PC inteiro. Limites locais de interrupção: 85 °C ou três amostras abaixo de 1,5 GiB de RAM disponível. Não são limites universais do fabricante.

Uma seed por cena não mede variância nem sustenta um ranking universal. Não há referência BF16 nesta rodada. Texturas ou defeitos podem vir do modelo base, prompt, amostragem, quantização ou backend. Notas subjetivas automatizadas não são apresentadas como validação humana. Avalie também rostos, mãos, objetos do fundo e texto, e registre quando não perceber diferença.

Os JPEGs públicos são derivados dos PNGs originais, sem aprimoramento por IA. A conversão remove metadados privados e facilita o acesso no GitHub. Hashes dos dois arquivos preservam a proveniência. Os pesos não são incluídos no repositório.


## Reteste de desempenho (separado da rodada original)

Um reteste posterior foi realizado no prompt A (retrato da jovem adulta), com três execuções por configuração após aquecimento e sem outra carga relevante detectada na GPU. As medianas reportadas foram: Nunchaku Ultimate Speed FP4, 80 s; Hippotes NVFP4 v2, 86 s; ByteShape Q4_K_S, 344 s; e ByteShape Q4_K_M, 347 s.

Esses números são apresentados separadamente porque não fazem parte das 30 medições da rodada visual registradas em runs.csv e runs.json. Não substituem nem corrigem retroativamente os tempos individuais daquela rodada. O reteste compara configurações completas no SERAFIM, não o desempenho intrínseco de formatos de arquivo ou representações numéricas.

As amostras individuais das três execuções não foram incluídas no repositório. Assim, são publicados somente os valores medianos informados, sem inferir tempos individuais, dispersão ou intervalo de variação. O resumo está em [RETESTE_DESEMPENHO.md](../results/RETESTE_DESEMPENHO.md).
