# === Stage 45: Подкоманды изменения ===
# Project: RadioLogbook
def add_edit_parser(subparsers):
    parser = subparsers.add_parser("edit", help="Modify an existing QSO entry")
    parser.add_argument("id", type=int, help="QSO identifier to edit")
    parser.add_argument("--date", help="New date (YYYY-MM-DD)")
    parser.add_argument("--band", choices=["160", "80", "40", "20", "15", "10"], help="New band")
    parser.add_argument("--call", help="New call sign")
    parser.add_argument("--mode", help="New mode (e.g. SSB, CW, FT8)")
    parser.add_argument("--report", help="New signal report (e.g. 59)")
    parser.add_argument("--note", help="New note")
    parser.add_argument("--comment", help="Edit the comment of the QSO")
    parser.set_defaults(handler=handle_edit)


def add_delete_parser(subparsers):
    parser = subparsers.add_parser("delete", help="Remove a QSO entry")
    parser.add_argument("id", type=int, help="QSO identifier to delete")
    parser.set_defaults(handler=handle_delete)


def add_report_parser(subparsers):
    parser = subparsers.add_parser("report", help="Show signal reports for a call sign")
    parser.add_argument("call", help="Call sign to report on")
    parser.set_defaults(handler=handle_report)


def handle_edit(args, store):
    qso = store.find(args.id)
    if not qso:
        print(f"No QSO with id {args.id}")
        return
    if args.date:
        qso.date = args.date
    if args.band:
        qso.band = args.band
    if args.call:
        qso.call = args.call
    if args.mode:
        qso.mode = args.mode
    if args.report:
        qso.report = args.report
    if args.note:
        qso.note = args.note
    if args.comment:
        qso.comment = args.comment
    store.save(args.id)
    print(f"QSO {args.id} updated")


def handle_delete(args, store):
    if not store.find(args.id):
        print(f"No QSO with id {args.id}")
        return
    store.remove(args.id)
    print(f"QSO {args.id} deleted")


def handle_report(args, store):
    for qso in store.all():
        if qso.call == args.call:
            print(f"{qso.band} {qso.mode} {qso.report} {qso.date}")
