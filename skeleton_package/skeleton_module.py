"""A module illustrating a command line endpoint and python API access to the
 same function

Notes
-----
You can flesh out the module level docstring if you want. It will appear in
the API documentation.
"""
# Importing the version number (in __init__.py) and the package name
from skeleton_package import (
    __version__,
    __name__ as pkg_name,
    log
)
import argparse
import sys
import os
import logging
# import pprint as pp

_SCRIPT_NAME = "stupid cmd-line program"
"""The name of the script (`str`)
"""


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def _main():
    """The main entry point for the script. For API use see
    ``something else``.
    """
    # Initialise and parse the command line arguments
    parser = _init_cmd_args()
    args = _parse_cmd_args(parser)

    logger = log.init_logger(
        _SCRIPT_NAME, verbose=args.verbose
    )
    log.log_prog_name(
        _SCRIPT_NAME, pkg_name, __version__, verbose=args.verbose
    )
    log.log_args(logger, args)

    try:
        run_stupid_function(
            args.multiply_this, args.by_these, verbose=args.verbose
        )
    except (BrokenPipeError, KeyboardInterrupt):
        # Python flushes standard streams on exit; redirect remaining
        # output to devnull to avoid another BrokenPipeError at shutdown
        devnull = os.open(os.devnull, os.O_WRONLY)
        os.dup2(devnull, sys.stdout.fileno())
        log.log_interrupt(logger)
    finally:
        log.log_end(logger)


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def run_stupid_function(arg1, arg2):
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
    # The call to getLogger will return the same logger object if the name is
    # the same
    logger = logging.getLogger(_SCRIPT_NAME)
    logger.info("running program...")
    print("The result is: {0}".format(docstring_illustration(arg1, arg2)))


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def _init_cmd_args():
    """Initialise the command line arguments and return the parser.

    Returns
    -------
    args : `argparse.ArgumentParser`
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
def _parse_cmd_args(parser):
    """Parse the command line arguments.

    Parameters
    ----------
    parser : :obj:`argparse.ArgumentParser`
        The argparse parser object with arguments added.

    Returns
    -------
    args : `argparse.Namespace`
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
