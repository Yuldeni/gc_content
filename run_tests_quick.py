"""Quick test runner that calls the test functions directly (no pytest required).

This is intended only for quick validation in environments without pytest.
"""
import importlib
import sys
import traceback


def run():
    sys.path.insert(0, "./src")
    try:
        tests = importlib.import_module("tests.test_gc")
    except Exception:
        # try absolute import style
        try:
            tests = importlib.import_module("gc_content.tests.test_gc")
        except Exception:
            print("No pude importar el módulo de tests. Asegúrate de ejecutar desde el directorio gc_content.")
            raise

    funcs = [getattr(tests, n) for n in dir(tests) if n.startswith("test_")]
    failed = 0
    for f in funcs:
        try:
            print(f"Ejecutando {f.__name__}...", end=" ")
            f()
            print("OK")
        except Exception:
            failed += 1
            print("FAILED")
            traceback.print_exc()

    if failed:
        print(f"\n{failed} prueba(s) fallaron")
        sys.exit(1)
    else:
        print("\nTodas las pruebas pasaron")


if __name__ == "__main__":
    run()
