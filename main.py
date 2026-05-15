import click

def get_error_failures(contents: list, search_text=''):
    return [
        content 
        for content in contents
        if 'error' in content.lower()
        or 'fail' in content.lower()
        or (search_text and search_text in content.lower())
    ]


@click.command()
@click.argument('log_filename')
@click.option('--search_text', '-s', 'additional_search', help='Additional text to search for')
def main(log_filename, additional_search):
    print(additional_search)
    with open(log_filename, 'r') as f:
        errors = get_error_failures(f.readlines(), additional_search)
    for err in errors:
        print(err)
        



if __name__ == "__main__":
    main()
