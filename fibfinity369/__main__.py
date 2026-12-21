import argparse
from pathlib import Path
from . import __version__, evidence, scalar
def main():
    parser=argparse.ArgumentParser(prog="python -m fibfinity369")
    parser.add_argument("--version",action="version",version=__version__)
    sub=parser.add_subparsers(dest="command",required=True)
    sub.add_parser("validate").add_argument("claim",type=Path)
    sub.add_parser("scalar-report")
    line=sub.add_parser("fib")
    line.add_argument("n",type=int)
    args=parser.parse_args()
    try:
        if args.command=="scalar-report": result=scalar.report()
        elif args.command=="fib": result={"index":args.n,"state":[str(i) for i in scalar.state(args.n)],"authority":"none"}
        else: result=evidence.read(args.claim)
    except (OSError,ValueError) as exc:
        print(evidence.canonical({"error":str(exc),"authority":"none"}).decode())
        return 2
    print(evidence.canonical(result).decode())
    return 0
if __name__=="__main__": raise SystemExit(main())
