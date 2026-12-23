# Proyecto 03 · Registro de Usuarios: solución de referencia

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Cómo usar esta página

Intenta hacer el ejercicio de la [lección](../../../practical-projects/03-user-registration/README.es.md) antes de seguir leyendo. Esta es una buena solución, no la única: compara el resultado y los motivos, no cada palabra.

El código de abajo usa el módulo del proyecto sin cambiarlo, así que ejecútalo desde una copia de este repositorio. En tu proyecto, puedes añadir las mismas funciones al módulo y escribir las comprobaciones como pruebas.

## Solución

Archivo: [registration_extensions.py](registration_extensions.py).

```python
from pathlib import Path
import sys

PROJECT = Path(__file__).resolve().parents[3] / "practical-projects" / "03-user-registration"
sys.path.insert(0, str(PROJECT))

from dataclasses import dataclass
import json
import os
import tempfile
from typing import Protocol

from user_registration import DuplicateUserError, User, UserRegistry, UserStatus


@dataclass(frozen=True)
class AuditEvent:
    sequence: int
    name: str
    user_id: int


class AuditedRegistry:
    """Record what happened. The User snapshot does not know about events."""

    def __init__(self, registry: UserRegistry) -> None:
        self._registry = registry
        self._events: list[AuditEvent] = []

    @property
    def events(self) -> tuple[AuditEvent, ...]:
        return tuple(self._events)

    def _record(self, name: str, user: User) -> User:
        self._events.append(AuditEvent(len(self._events) + 1, name, user.user_id))
        return user

    def register(self, full_name: str, username: str, email: str) -> User:
        return self._record("user_registered", self._registry.register(full_name, username, email))

    def change_username(self, user_id: int, username: str) -> User:
        before = self._registry.get_by_id(user_id)
        after = self._registry.change_username(user_id, username)
        return after if after == before else self._record("username_changed", after)

    def suspend(self, user_id: int) -> User:
        return self._record("user_suspended", self._registry.suspend(user_id))

    def reactivate(self, user_id: int) -> User:
        return self._record("user_reactivated", self._registry.reactivate(user_id))

    def deactivate(self, user_id: int) -> User:
        return self._record("user_deactivated", self._registry.deactivate(user_id))


@dataclass(frozen=True)
class UsernamePolicy:
    """Check only the form of a username. It does not know the other users."""

    minimum: int = 3
    maximum: int = 30
    separators: str = "._-"
    allow_numeric_first: bool = True

    def __post_init__(self) -> None:
        if not 1 <= self.minimum <= self.maximum:
            raise ValueError("the length range is invalid")

    def normalize(self, value: str) -> str:
        username = value.strip().casefold()
        if not self.minimum <= len(username) <= self.maximum:
            raise ValueError(f"username needs {self.minimum} to {self.maximum} characters")
        letters = username.translate({ord(character): None for character in self.separators})
        if not (letters.isascii() and letters.isalnum()):
            raise ValueError("username has a character that is not allowed")
        if username[0] in self.separators:
            raise ValueError("username cannot start with a separator")
        if username[0].isdigit() and not self.allow_numeric_first:
            raise ValueError("username cannot start with a digit")
        return username


class UserRepository(Protocol):
    def load(self) -> list[User]: ...

    def save(self, users: tuple[User, ...]) -> None: ...


class JsonUserRepository:
    def __init__(self, path: Path) -> None:
        self._path = path

    def load(self) -> list[User]:
        if not self._path.exists():
            return []
        records = json.loads(self._path.read_text(encoding="utf-8"))
        # User checks every rule again, so the adapter has none.
        return [User(**{**record, "status": UserStatus(record["status"])}) for record in records]

    def save(self, users: tuple[User, ...]) -> None:
        records = [
            {
                "user_id": user.user_id,
                "full_name": user.full_name,
                "username": user.username,
                "email": user.email,
                "status": user.status.value,
            }
            for user in users
        ]
        temporary = self._path.with_suffix(".tmp")
        temporary.write_text(json.dumps(records, ensure_ascii=False), encoding="utf-8")
        os.replace(temporary, self._path)


registry = UserRegistry()
audited = AuditedRegistry(registry)
user = audited.register("Mina Lee", "mina", "mina@example.com")
audited.change_username(user.user_id, "mina.lee")
audited.change_username(user.user_id, "MINA.LEE")
audited.suspend(user.user_id)
audited.reactivate(user.user_id)
try:
    audited.register("Other Person", "mina.lee", "other@example.com")
except DuplicateUserError as error:
    print("Rejected:", error)
for event in audited.events:
    print(event.sequence, event.name, event.user_id)

policy = UsernamePolicy(minimum=4, maximum=12, separators="-", allow_numeric_first=False)
for text in (" Study-Fan ", "abc", "study_fan", "1study", "-study"):
    try:
        print(repr(text), "accepted as", policy.normalize(text))
    except ValueError as error:
        print(repr(text), "rejected:", error)

with tempfile.TemporaryDirectory() as folder:
    repository: UserRepository = JsonUserRepository(Path(folder) / "users.json")
    print("Before the first save:", repository.load())
    repository.save(registry.users)
    restored = UserRegistry(repository.load())
    print("Same users after a reload:", restored.users == registry.users)
    print("Next identifier:", restored.register("Noah Kim", "noah", "noah@example.com").user_id)
```

### Salida

```text
Rejected: username 'mina.lee' is already registered
1 user_registered 1
2 username_changed 1
3 user_suspended 1
4 user_reactivated 1
' Study-Fan ' accepted as study-fan
'abc' rejected: username needs 4 to 12 characters
'study_fan' rejected: username has a character that is not allowed
'1study' rejected: username cannot start with a digit
'-study' rejected: username cannot start with a separator
Before the first save: []
Same users after a reload: True
Next identifier: 2
```

## Las decisiones

- **Eventos:** un evento se registra solo después de que la operación funciona. El registro rechazado y el nombre de usuario que no cambió no crean ninguno. El evento tiene el identificador y no el correo, porque un log dura más que una cuenta.
- **Política:** responde "¿esta forma está permitida?", y el registro responde "¿está libre?". Aquí la política solo puede ser más estricta que el proyecto, porque `User` todavía aplica sus propias reglas. Para permitir más, entrega la política al registro y saca de `User` la comprobación de la forma.
- **Persistencia:** el adaptador solo convierte. Un archivo modificado con un correo inválido falla cuando se crea `User`. `os.replace()` cambia el archivo en un solo paso, así que un fallo durante la escritura conserva el anterior.
- El registro sigue funcionando sin ningún archivo, como muestra la primera parte del programa.
