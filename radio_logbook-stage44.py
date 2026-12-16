# === Stage 44: Подкоманды argparse ===
# Project: RadioLogbook
import argparse

def build_parser():
    parser = argparse.ArgumentParser(
        prog="radiologbook",
        description="Радиолюбительский журнал: связи, позывные, диапазоны и подтверждения."
    )
    subparsers = parser.add_subparsers(dest="command", help="Доступные команды")
    subparsers.required = True

    add_parser = subparsers.add_parser("add", help="Добавить новую связь")
    add_parser.add_argument("call", help="Позывной корреспондента")
    add_parser.add_argument("--date", default=datetime.date.today().isoformat(), help="Дата связи (по умолчанию: сегодня)")
    add_parser.add_argument("--band", help="Диапазон связи")
    add_parser.add_argument("--report", help="Рапорт Q-кодов")

    list_parser = subparsers.add_parser("list", help="Список всех связей")

    show_parser = subparsers.add_parser("show", help="Показать детали одной связи")
    show_parser.add_argument("call", help="Позывной для отображения")

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "add":
        link = Link(args.call, args.date, args.band, args.report)
        return add_link(link)

    if args.command == "list":
        return list_links()

    if args.command == "show":
        return show_link(args.call)

    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
