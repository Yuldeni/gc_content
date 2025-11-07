# Fase 2 — Diseño del programa
Paradigma: Procedural

## Estructura general
Funciones principales:
- parse_arguments()
- read_fasta()
- validate_sequence()
- calculate_gc()
- analyze_sequences()
- display_results()
- write_output()
- main()

## Argumentos CLI
- input_fasta (obligatorio)
- --output (opcional)

## Flujo lógico
1. Leer argumentos CLI.
2. Leer y validar FASTA.
3. Calcular GC individual y global.
4. Mostrar resultados.
5. Guardar archivo si se especifica.
