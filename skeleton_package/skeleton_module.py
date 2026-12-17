"""A module illustrating a command line endpoint and python API access to the
 same function

Notes
-----
You can flesh out the module level docstring if you want. It will appear in
the API documentation.
"""
# Importing the version number (in __init__.py) and the package name
from skeleton_package import __version__, __name__ as pkg_name
from simple_progress import progress
import argparse
import sys
# import pprint as pp


# Move a load of these to constants
# The prefix for verbose messages and the location to write the messages
MSG_PREFIX = '[info]'
"""This is prefixed onto verbose massages (you do not have to use though). This
is also how you docstring a constant so sphinx will include in the docs
(`str`)
"""
MSG_OUT = sys.stderr
"""The location of verbose messages
"""


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def _main():
    """The main entry point for the script.

    Notes
    -----
    I make this private so it does not show up in the API docs. Private
    functions in python are not enforced (as in java for example) but the
    convention is that anything prefixed with an _ should be considered
    "private" and should not be called by API users.
    """
    # Initialise and parse the command line arguments
    parser = init_cmd_args()
    args = parse_cmd_args(parser)

    # Start a msg output, this will respect the verbosity and will output to
    # STDERR
    m = progress.Msg(prefix='', verbose=args.verbose, file=MSG_OUT)
    m.msg("= Stupid cmd-line program ({0} v{1}) =".format(
        pkg_name, __version__))
    m.prefix = MSG_PREFIX
    m.msg_atts(args)
    run_stupid_function(
        args.multiply_this, args.by_these, verbose=args.verbose
    )


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def run_stupid_function(arg1, arg2, verbose=False):
    """The API entry point for running the command line program.

    This means that anyone wanting to run the program from their python code
    can call this function instead of _main(). This is also handy for calling
    with ``pytest``.

    Parameters
    ----------
    arg1 : `str`
        A string. This string will be multiplied by the length of the list
    arg2 : `list`
        A list. The list length will be used to multiply the string
    vervose : `bool`, optional, default: `False`
        Tell the user what I am doing
    """
    m = progress.Msg(prefix=MSG_PREFIX, verbose=verbose, file=MSG_OUT)
    m.msg("running program...")
    print("The result is: {0}".format(docstring_illustration(arg1, arg2)))


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def init_cmd_args():
    """Initialise the command line arguments and return the parser.

    Returns
    -------
    args : :obj:`argparse.ArgumentParser`
        The argparse parser object with arguments added
    """
    parser = argparse.ArgumentParser(
        description="This is a stupid command line script to multiply the "
        "string 'multiply_this' by the length of the number of arguments to "
        "'--by-these'."
    )

    parser.add_argument('multiply_this',
                        type=str,
                        help="A value (treated as a string) to multiply")
    parser.add_argument('-b', '--by-these',
                        type=str,
                        default=["A"],
                        nargs="+",  # 1 or more arguments
                        help="An optional list of space separated args. "
                        "'multiply_this' will be replicated by the number of"
                        " arguments to '--by-these'")
    parser.add_argument('-v', '--verbose',  action="store_true",
                        help="give more output")

    return parser


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def parse_cmd_args(parser):
    """Parse the command line arguments.

    Parameters
    ----------
    parser : :obj:`argparse.ArgumentParser`
        The argparse parser object with arguments added.

    Returns
    -------
    args : :obj:`argparse.Namespace`
        The argparse namespace object containing the arguments
    """
    args = parser.parse_args()

    # TODO: You can perform checks on the arguments here if you want
    return args


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def docstring_illustration(arg1, arg2):
    """An example numpy docstring to illustrate the sections. The format is a
    numpy docstring. Any text or links should follow
    `reStructuredText <https://thomas-cokelaer.info/tutorials/sphinx/rest_syntax.html>`_
    (reST) format.

    Parameters
    ----------
    arg1 : `str`
        A string. This string will be multiplied by the length of the list
    arg2 : `list`
        A list. The list length will be used to multiply the string

    Returns
    -------
    string_by_list : `str`
        Te ``arg1`` argument that .

    Raises
    ------
    IndexError
        If the list or string has no length.

    Notes
    -----
    This function is stupid.

    Examples
    --------
    A simple test:

    >>> docstring_illustration("hello", ['A', 'B'])
    >>> 'hellohello'
    """
    if len(arg1) == 0 or len(arg2) == 0:
        raise IndexError("arguments must have some length")
    return arg1 * len(arg2)


# @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
if __name__ == '__main__':
    _main()
