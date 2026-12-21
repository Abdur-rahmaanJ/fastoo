import os

import click


def trymkdir(path, verbose=False):
    """
    Creates dir at destination

    Parameters
    ----------
    path : str
        path with folder already in

    Returns
    -------
    None
    """
    try:
        os.mkdir(path)
        if verbose:
            print(f"[x] Successfully created dir {path}")
    except Exception as e:
        print(f"[ ] unable to make directory. {e}")


def trymkfile(path, content, verbose=False):
    """
    Creates file

    Parameters
    ----------
    path : str
        path to create file with filename included
    content : str
        file content

    Returns
    -------
    None
    """
    try:
        with open(path, "w+") as f:
            f.write(content)
        if verbose:
            click.echo(f"[x] file {path} created with content: ")
            click.echo(content)
    except Exception as e:
        click.echo(f"[ ] {e}")


def get_folders(path):
    dirs = [d for d in os.listdir(path) if os.path.isdir(os.path.join(path, d))]
    return dirs


def path_exists(path):
    return os.path.exists(path)
