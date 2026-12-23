# Ejecutar tu primer programa: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../getting-started/03-run-your-first-program/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

## Solución

Archivo: [first_program.py](first_program.py).

```python
print("Hello! I changed this message.")
```

### Salida

```text
Hello! I changed this message.
```

## Cómo comprobar cada elemento

- **Creado y guardado:** el nombre termina en `.py`, y no en `.py.txt`. El punto junto al nombre del archivo en la pestaña de VS Code desaparece después de guardar.
- **Localizado:** el comando que lista la carpeta (`dir` en PowerShell, `ls` en macOS y Linux) muestra el archivo. Si no, usa `cd` para entrar en su carpeta.
- **Ejecutado:** la terminal muestra solo el texto, sin las comillas y sin `print`.
- **Modificado:** aparece el mensaje nuevo. Si aparece el antiguo, no guardaste el archivo o ejecutaste otra copia.
