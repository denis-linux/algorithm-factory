#!/usr/bin/env python3
"""BRIDGE: a local, rule-based communication worksheet, not a mind reader."""


def collect(label):
    print('\n' + label + ':')
    return {key: input(prompt).strip() for key, prompt in [('observation','Что произошло (без обвинений)? '), ('feeling','Что ты чувствуешь? '), ('need','Что тебе важно? '), ('request','О чём ты хочешь попросить? ')]}


def translate(p):
    return f"Когда происходит: {p['observation']}, я чувствую: {p['feeling']}. Мне важно: {p['need']}. Моя просьба: {p['request']}. Как ты это видишь?"


def main():
    print('BRIDGE — добровольный диалог. Ctrl+C для выхода. Данные не сохраняются.')
    try:
        while True:
            for label in ('Участник A', 'Участник B'):
                p = collect(label)
                print('\nПредлагаемая формулировка:', translate(p))
                print('Проверь, верно ли она передаёт твой смысл. Другой участник вправе не согласиться.')
            print('\nОбсудите одну взаимно приемлемую просьбу. Не нужно соглашаться любой ценой.')
            if input('Оба хотят продолжить? [да/нет] ').strip().lower() != 'да':
                break
    except (KeyboardInterrupt, EOFError):
        print('\nДиалог завершён.')


if __name__ == '__main__':
    main()
