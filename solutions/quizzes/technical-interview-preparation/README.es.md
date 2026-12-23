# Preparación para entrevistas técnicas: respuestas de los cuestionarios

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

Responde a cada pregunta antes de leer la línea de la respuesta. Las preguntas vienen del [banco de cuestionarios](../../../quizzes/README.es.md).

## `instance-initialization-role`

\_\_init\_\_ inicializa una instancia ya creada.

**Respuesta:** verdadero

**Por qué:** \_\_init\_\_ inicializa el estado; \_\_new\_\_ es el mecanismo de creación.

**Lección:** [Clases y objetos](../../../technical-interview-preparation/05-classes-and-objects/README.es.md)

## `classmethod-subclass-factory`

Un classmethod heredado debe crear instancia de la subclase llamadora. ¿Qué debe llamar?

- Base(label)
- self(label)
- cls(label)

**Respuesta:** cls(label)

**Por qué:** cls es la clase enlazada a la llamada; cls(label) respeta la subclase llamadora si su constructor es compatible.

**Lección:** [Atributos, métodos y comportamiento de objetos](../../../technical-interview-preparation/06-attributes-methods-and-object-behavior/README.es.md)

## `composition-replaceable-collaborator`

Un notificador debe usar canales diferentes, incluido un doble en pruebas, todos respetando el contrato send. ¿Qué diseño facilita sustitución directamente?

- Hereda por separado de cada canal concreto.
- Recibe objeto de canal compatible y delega.
- Fija un canal dentro de cada método.

**Respuesta:** Recibe objeto de canal compatible y delega.

**Por qué:** Composición recibe colaborador compatible y delega send; duck typing no exige clase base compartida.

**Lección:** [Herencia, polimorfismo y composición](../../../technical-interview-preparation/07-inheritance-polymorphism-and-composition/README.es.md)

## `deepcopy-preserves-internal-alias`

Dos claves de diccionario refieren a la misma lista ordinaria. Tras deepcopy del diccionario, ¿qué vale para las listas copiadas?

- Cada clave copiada recibe lista distinta.
- Ambas claves aún refieren a la lista original.
- Ambas claves comparten una lista copiada, no la original.

**Respuesta:** Ambas claves comparten una lista copiada, no la original.

**Por qué:** El memo de deepcopy conserva el alias interno: ambas claves copiadas refieren a una lista nueva, separada de la original.

**Lección:** [Identidad de objetos, referencias y copias](../../../technical-interview-preparation/09-object-identity-references-and-copying/README.es.md)

## `reachable-cache-retention`

Una caché global alcanzable crece continuamente; gc.collect() no reduce entradas retenidas. ¿Cuál primera corrección es más adecuada?

- Fuerza recolección tras cada acceso.
- Desactiva toda recolección cíclica.
- Limita retención y mide crecimiento de asignaciones.
- Supón RSS estable como prueba de ausencia de retención.

**Respuesta:** Limita retención y mide crecimiento de asignaciones.

**Por qué:** Los objetos alcanzables no son basura. Define expulsión/presupuesto de recursos, elimina referencias innecesarias y mide asignaciones; recolección no garantiza menor RSS.

**Lección:** [Gestión de memoria en Python](../../../technical-interview-preparation/10-python-memory-management/README.es.md)

## `exhausted-generator-next`

¿Qué excepción lanza la última llamada next()?

```python
stream = (x for x in [7])
next(stream)
next(stream)
```

- IndexError
- StopIteration
- ValueError
- TypeError

**Respuesta:** StopIteration

**Por qué:** El generador se agota tras el primer valor; next() señala agotamiento con StopIteration.

**Lección:** [Iteradores, generadores y comprensiones](../../../technical-interview-preparation/11-iterators-generators-and-comprehensions/README.es.md)

## `closure-late-binding-snapshot`

Completa la lista de parámetros de la lambda para que cada función capture su entero inmutable al crearse. Introduce solo el texto faltante, sin espacios.

```python
functions = []
for i in range(3):
    functions.append(lambda ____: i)
assert [f() for f in functions] == [0, 1, 2]
```

**Respuesta:** `i=i`

**Por qué:** Un argumento predeterminado i=i evalúa el entero actual al crear la lambda, en lugar de buscar luego el enlace final.

**Lección:** [Cierres y decoradores](../../../technical-interview-preparation/12-closures-and-decorators/README.es.md)

## `context-exit-false-propagation`

Tras entrada exitosa, devolver False desde \_\_exit\_\_ suprime automáticamente una excepción del cuerpo with.

**Respuesta:** falso

**Por qué:** False o None deja propagar la excepción del cuerpo, siempre que exit no lance otra.

**Lección:** [Gestores de contexto](../../../technical-interview-preparation/13-context-managers/README.es.md)

## `gil-compound-invariant`

En CPython 3.13 convencional, varios hilos actualizan contador compartido mediante lectura-modificación-escritura. ¿Qué enfoque conserva el invariante elegido?

- Confía solo en GIL.
- Protege solo la lectura.
- Mantén lock compartido durante la actualización completa.

**Respuesta:** Mantén lock compartido durante la actualización completa.

**Por qué:** Todas las actualizaciones cooperantes deben mantener el mismo lock durante la operación compuesta. GIL no garantiza atomicidad de aplicación.

**Lección:** [Concurrencia, paralelismo y GIL](../../../technical-interview-preparation/14-concurrency-parallelism-and-the-gil/README.es.md)

## `http-get-retrieval`

¿Qué método HTTP expresa recuperar representación de recurso sin solicitar cambio de estado?

- POST
- PUT
- DELETE
- GET

**Respuesta:** GET

**Por qué:** GET se destina a recuperación y es seguro e idempotente.

**Lección:** [HTTP, REST y fundamentos de backend](../../../technical-interview-preparation/16-http-rest-and-backend-fundamentals/README.es.md)

## `authentication-not-object-authorization`

Un login verificado por sí solo autoriza leer toda nota protegida de otro usuario.

**Respuesta:** falso

**Por qué:** Autenticación establece identidad; autorización a nivel de objeto también comprueba acceso a esa nota específica.

**Lección:** [Contratos de API, autenticación y autorización](../../../technical-interview-preparation/17-api-contracts-authentication-and-authorization/README.es.md)

## `sql-check-null-constraint`

Una columna SQL obligatoria minutes debe tener valor positivo y no puede ser NULL. ¿Qué restricciones expresan ambas reglas?

- CHECK (minutes > 0)
- NOT NULL
- NOT NULL CHECK (minutes > 0)
- UNIQUE

**Respuesta:** NOT NULL CHECK (minutes > 0)

**Por qué:** CHECK(minutes > 0) comprueba el predicado positivo pero no excluye NULL por sí solo; añade NOT NULL.

**Lección:** [Bases de datos relacionales y SQL](../../../technical-interview-preparation/18-relational-databases-and-sql/README.es.md)

## `left-join-zero-child-count`

Cuenta tareas completadas por grupo, incluidos grupos sin tareas completadas. ¿Qué diseño de consulta conserva esos grupos?

- LEFT JOIN, filtro en WHERE, COUNT(tasks.id).
- LEFT JOIN, filtro en ON, COUNT(\*).
- INNER JOIN, filtro en ON, COUNT(tasks.id).
- LEFT JOIN, filtro en ON, COUNT(tasks.id).

**Respuesta:** LEFT JOIN, filtro en ON, COUNT(tasks.id).

**Por qué:** LEFT JOIN con tasks.done = 1 en ON conserva grupos sin coincidencia; COUNT(tasks.id) ignora filas extendidas con NULL y GROUP BY por identidad separa nombres.

**Lección:** [Joins, agregaciones y relaciones de datos](../../../technical-interview-preparation/19-joins-aggregations-and-data-relationships/README.es.md)

## `transaction-failed-credit-rollback`

En la transferencia didáctica, el débito condicional tuvo éxito pero la cuenta destino no existe. Con la transacción dedicada documentada, ¿qué debe ocurrir?

- Confirma solo el débito.
- Revierte el débito e informa fallo.
- Ignora cuenta ausente e informa éxito.

**Respuesta:** Revierte el débito e informa fallo.

**Por qué:** Lanza fallo y revierte el débito no confirmado; la transferencia es atómica bajo su contrato de transacción.

**Lección:** [Transacciones, índices y seguridad en SQL](../../../technical-interview-preparation/20-transactions-indexes-and-sql-safety/README.es.md)
