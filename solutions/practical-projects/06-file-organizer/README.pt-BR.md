# Projeto 06 · Organizador de Arquivos: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../practical-projects/06-file-organizer/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

O código abaixo usa o módulo do projeto sem mudá-lo, então execute-o a partir de uma cópia deste repositório. No seu projeto, você pode acrescentar as mesmas funções ao módulo e escrever as conferências como testes.

## Solução

Arquivo: [dry_run.py](dry_run.py).

```python
from pathlib import Path
import sys

PROJECT = Path(__file__).resolve().parents[3] / "practical-projects" / "06-file-organizer"
sys.path.insert(0, str(PROJECT))

from file_organizer import FileCategory, MoveAction, OrganizationPlan


def render_dry_run(plan: OrganizationPlan) -> str:
    """Describe a plan. It reads only the plan, and never the disk."""
    lines = [f"Planned moves: {plan.planned_count}"]
    lines += [f"- {item.source.name} -> {item.category.value}/" for item in plan.actions]
    lines.append(f"Skipped collisions: {plan.skipped_collision_count}")
    lines += [f"- {path.name}" for path in plan.skipped_collisions]
    lines.append(f"Ignored symlinks: {plan.ignored_symlink_count}")
    lines += [f"- {path.name}" for path in plan.ignored_symlinks]
    return "\n".join(lines) + "\n"


# This folder does not exist, which proves that the function does not need it.
root = Path("fictional-folder").absolute()


def move(name: str, category: FileCategory) -> MoveAction:
    return MoveAction(root / name, root / category.value / name, category)


empty = OrganizationPlan(root, (), (), ())
plan = OrganizationPlan(
    source_directory=root,
    actions=(move("notes.txt", FileCategory.DOCUMENTS), move("orders.csv", FileCategory.DATA)),
    skipped_collisions=(root / "photo.png",),
    ignored_symlinks=(root / "shortcut",),
)

print(render_dry_run(plan), end="")
assert render_dry_run(empty) == "Planned moves: 0\nSkipped collisions: 0\nIgnored symlinks: 0\n"
assert render_dry_run(plan) == render_dry_run(plan)
assert not root.exists()
print("Checks passed")
```

### Saída

```text
Planned moves: 2
- notes.txt -> documents/
- orders.csv -> data/
Skipped collisions: 1
- photo.png
Ignored symlinks: 1
- shortcut
Checks passed
```

## Desafios de extensão: o contrato de cada um

- **Sufixos configuráveis:** um sufixo pertence a uma categoria, escrito em minúsculas e com ponto. Um sufixo repetido é um erro. Teste `.tar.gz` antes de `.gz`.
- **Categorias do usuário:** o nome vira uma pasta, então aceite só um nome simples. Rejeite `/`, `..`, nomes reservados e dois nomes que só diferem em maiúsculas.
- **Plano em JSON:** guarde uma versão, caminhos relativos, e o tamanho e a data de modificação de cada origem. Na importação, recrie `OrganizationPlan`, para que as regras sejam aplicadas de novo, e recuse o plano inteiro se uma origem mudou.
- **Diário:** grave a intenção antes de cada movimento e a confirmação depois. Após uma queda, uma intenção sem confirmação é o único arquivo a investigar.
- **Busca recursiva:** não entre nas pastas de categoria nem em links, e decida o que acontece com dois arquivos de mesmo nome em pastas diferentes. Manter o caminho relativo no destino evita a colisão.
- **Duplicados por checksum:** compare o tamanho primeiro e calcule SHA-256 só para tamanhos iguais, em blocos. Informe os duplicados e nunca os apague automaticamente.
- **Ferramenta de recuperação:** liste as entradas que começam com `.fo-stage-` e `.fo-recovery-`, mostre o nome original quando for conhecido e pergunte antes de cada restauração. Nunca grave sobre um arquivo existente.
- **Transações em outro domínio:** em um banco de dados, `COMMIT` publica todas as mudanças de uma vez e `ROLLBACK` as desfaz. Uma pasta não tem essa operação para vários arquivos, então o organizador precisa de plano, conferências e recuperação.

## Por que funciona

- O plano já tem tudo em uma ordem fixa, então o renderizador não precisa decidir nada. Essa é a vantagem de separar o plano da execução.
- O texto mostra só nomes. O caminho completo poderia revelar o nome do usuário do computador.
