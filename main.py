import os

ENTRY = (
    'My camera '
    'saw you '
    'eat them '
    'at 11:47. '
    'I kept '
    'footage, '
    'not snacks.'
)


def main():
    out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, 'entry.txt')
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == '__main__':
    main()
