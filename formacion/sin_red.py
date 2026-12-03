"""Ejecuta la ampliación con conexiones y subprocesos Python bloqueados."""
import sys


def bloquear(evento, argumentos):
    if evento.startswith("socket.") or evento in {
        "subprocess.Popen", "os.system", "os.spawn", "os.exec", "os.startfile",
    }:
        raise PermissionError("Red y subprocesos deshabilitados para entrenamiento")


if __name__ == "__main__":
    sys.addaudithook(bloquear)
    if "--final" in sys.argv:
        sys.argv.remove("--final")
        from .ajuste_final import main
    else:
        from .ampliar import main

    main()
