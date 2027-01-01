export type Node = [label: string, id: string];
export interface Stage {
  title: string;
  id: string; // halaman utama tahap ini
  groups: { name?: string; nodes: Node[] }[];
}

// Helper: "Label:path" relatif terhadap folder
const n = (dir: string, list: string): Node[] =>
  list.split("|").map((s) => {
    const [label, file] = s.split(":");
    return [label, `${dir}/${file}`];
  });
const one = (title: string, id: string, dir = "", list = "", name?: string): Stage => ({
  title, id, groups: list ? [{ name, nodes: n(dir, list) }] : [],
});

const B = "00Basic", D = "01Data&Algorithm", F = "09Learn-a-Framework";

// Urutan array ini = urutan learning path. Ubah di sini saja.
export const stages: Stage[] = [
  { title: "Dasar Python", id: `${B}/00INTRO`, groups: [
    { nodes: n(B, "Sintaks:01syntax|Variabel:02variable|Operator:03operator|Operator @:04_@|String:05strings|Percabangan:06conditionals|Perulangan:07loop") },
    { nodes: n(B, "List:08list|Tuple:09tuples|Set:10sets|Dictionary:11Dict|Type casting:12Typecasting|Fungsi:13Functions|Exception:14exceptions|Komentar:15comments|Type annotation:16typeannotations") },
  ] },
  { title: "Struktur data & algoritma", id: `${D}/00INTRO`, groups: [
    { nodes: n(D, "Array & linked list:01Arrays_and_Linked-lists|Hash map:02HashMaps|Binary search tree:03Binary-Search-Tree|Rekursi:04Recursion|Sorting:05SortingAlgorithm") },
    { name: "Lanjutan", nodes: n(`${D}/Next`, "Module:01Modules/01Modules|Built-in:01Modules/built-in/built-in|Custom:01Modules/custom/custom|Error handling:02ErrorHandling|Lambda:03Lambdas|Decorator:04Decorators|Iterator:05Iterators|Regex:06RegularExpressions|Variable scope:07VariableScope") },
  ] },
  one("Object oriented programming", "02OOP/OOP", "02OOP", "Class:Classes/Classes|Method:Methods/Methods|Inheritance:Inheritance/Inheritance|Encapsulation:Encapsulation/Encapsulation"),
  one("Package manager", "03PackageManagers/PackageManager", "03PackageManagers/PM", "PyPI:01PyPI|pip:02Pip|Conda:03Conda|uv:04uv|Poetry:05Poetry|PDM:06PDM"),
  one("Common packages", "04CommonPackages/CommonPackages", "04CommonPackages", "pyproject.toml:Configuration/pyproject"),
  one("List comprehension", "05ListComprehensions/ListComprehensions"),
  one("Generator expression", "06GeneratorExpressions/GeneratorExpression"),
  one("Paradigma", "07Paradigms/Paradigms"),
  one("Context manager", "08ContextManager/ContextManager"),
  { title: "Framework", id: `${F}/00INTRO`, groups: [
    { name: "Synchronous", nodes: n(`${F}/Synchronous/Modules`, "Plotly Dash:Plotly-Dash|Pyramid:Pyramid") },
    { name: "Asynchronous", nodes: n(`${F}/Asynchronous/Modules`, "gevent:gevent|aiohttp:aiohttp|Tornado:Tornado|Sanic:Sanic") },
    { name: "Sync + async", nodes: n(`${F}/Asynchronous+Synchronous/Modules`, "FastAPI:FastAPI|Django:Django|Flask:Flask") },
  ] },
  { title: "Concurrency", id: "10Concurrency/00INTRO", groups: [
    { nodes: n("10Concurrency", "Multiprocessing:MultiProcessing|Asynchrony:Asynchrony|GIL:GIL|Threading:Threading") },
    { name: "Environment", nodes: n("10Concurrency/Environments", "Pipenv:Pipenv|virtualenv:virtualenv|pyenv:pyenv") },
  ] },
  one("Static typing", "11StaticTyping/00INTRO", "11StaticTyping/Modules", "typing:typing|mypy:mypy|pyright:pyright|Pyre:pyre|Pydantic:Pydantic"),
  { title: "Code formatting", id: "12CodeFormatting/00INTRO", groups: [
    { nodes: n("12CodeFormatting", "yapf:yapf|Black:black|Ruff:ruff") },
    { name: "Dokumentasi", nodes: n("12CodeFormatting/Documentation", "Sphinx:Sphinx") },
  ] },
  one("File handling", "13FileHandling/FileHandling", "13FileHandling", "glob:glob"),
  one("Testing", "14Testing/Testing", "14Testing", "tox:tox/tox|unittest:unittest-pyUnit/unittest-pyUnit|doctest:doctest/doctest|pytest:pytest/pytest"),
];

export const path: Node[] = stages.flatMap((s) => [
  [s.title, s.id] as Node,
  ...s.groups.flatMap((g) => g.nodes),
]);
