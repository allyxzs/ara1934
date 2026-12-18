import json
import sys

from . import __version__
from .core import demo_request, plan_drying
from .grafico import grafico_svg


def print_result(res):
    print("%s · %d g fresh -> %d g dried (%.1f%%) · %.1f h at %.0f C"
          % (res["item"], res["fresh_g"], res["dried_g"], res["yield_pct"],
             res["hours"], res["temp_c"]))
    for row in res["rows"]:
        print("%-24s %-16s %s" % (row["label"], row["value"], row["note"]))
    for warning in res["warnings"]:
        print("! " + warning)


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"):
            print("ara1934 " + __version__)
        elif cmd == "demo":
            print("ARA 1934 — Drying and Dehydrating Guide (demo, 2026-12-18)")
            print_result(plan_drying(demo_request()))
        elif cmd == "dry":
            if len(args) < 2:
                print("usage: ara1934 dry exemplo/secagem.json", file=sys.stderr)
                return 2
            with open(args[1], encoding="utf-8") as fh:
                print_result(plan_drying(json.load(fh)))
        elif cmd == "grafico":
            svg = grafico_svg(plan_drying(demo_request()))
            if len(args) > 1:
                with open(args[1], "w", encoding="utf-8") as fh:
                    fh.write(svg)
                print("grafico written to " + args[1])
            else:
                sys.stdout.write(svg)
        elif cmd == "serve":
            from .server import serve
            serve()
        else:
            print("usage: ara1934 [demo|dry <file>|grafico [path]|serve|--version]", file=sys.stderr)
            return 2
    except (ValueError, KeyError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0
