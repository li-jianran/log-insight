import argparse
import json
import sys

from . import log_analyzer, testcase_gen


def main(argv=None):
    parser = argparse.ArgumentParser(prog="log-insight")
    sub = parser.add_subparsers(dest="command", required=True)

    a = sub.add_parser("analyze", help="analyse a log file")
    a.add_argument("logfile")
    a.add_argument("--mock", action="store_true", help="skip the real LLM call")

    g = sub.add_parser("gen", help="generate test cases from a requirement file")
    g.add_argument("requirement")
    g.add_argument("--out", help="write a .robot file here")
    g.add_argument("--mock", action="store_true")

    args = parser.parse_args(argv)
    try:
        if args.command == "analyze":
            print(json.dumps(log_analyzer.analyze(args.logfile, args.mock), ensure_ascii=False, indent=2))
        else:
            cases = testcase_gen.generate(args.requirement, args.mock)
            if args.out:
                with open(args.out, "w", encoding="utf-8") as f:
                    f.write(testcase_gen.to_robot(cases))
            print(json.dumps(cases, ensure_ascii=False, indent=2))
    except FileNotFoundError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    except json.JSONDecodeError:
        print("error: LLM did not return valid JSON", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
