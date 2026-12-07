"""The former name of the cogjev package, kept so that existing commands and code keep working.

CogJev was called S1CogBench until 2026-11-30, and its command was `python -m s1cogbench`.
This package holds no benchmark code. `import s1cogbench` gives the cogjev package, and
`from s1cogbench.<module> import ...` gives cogjev.<module>. They are the same module objects,
not second copies, so state such as the smoke call budget and the discovered extension tasks is
shared whichever name loaded it first. `python -m s1cogbench` runs `python -m cogjev` (see
__main__.py). Running a submodule as a script under the old name, for example
`python -m s1cogbench.worker`, is not supported.
"""
import importlib
import importlib.abc
import importlib.util
from pathlib import Path
import sys

import cogjev

OLD, NEW = __name__, cogjev.__name__
MAIN = str(Path(__file__).with_name('__main__.py'))


class _Alias(importlib.abc.MetaPathFinder, importlib.abc.Loader):
    """Finds s1cogbench.<module> and loads it as the existing cogjev.<module> object."""

    def find_spec(self, name, path=None, target=None):
        if name == f'{OLD}.__main__':  # this package's own __main__.py, for python -m s1cogbench
            return importlib.util.spec_from_file_location(name, MAIN)
        if name.startswith(f'{OLD}.'):
            return importlib.util.spec_from_loader(name, self)
        return None

    def create_module(self, spec):
        module = importlib.import_module(NEW + spec.name[len(OLD):])
        spec.loader_state = module.__spec__
        return module

    def exec_module(self, module):
        # The import system has just set __spec__ to the alias spec. Give the module its own back.
        module.__spec__ = module.__spec__.loader_state

    def get_code(self, name):
        # Reached only through python -m s1cogbench.<module>.
        raise ImportError(f'python -m {name} is not supported. Use python -m {NEW}{name[len(OLD):]}.')


sys.meta_path.insert(0, _Alias())
sys.modules[OLD] = cogjev
