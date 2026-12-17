#!/bin/bash
# source in some common functions
. common.sh
PROG_NAME="=== init-package ==="
USAGE=$(
cat <<EOF
$PROG_NAME
Initialise an empty repo from the skeleton package and brand it up with the
 correct package/import names. This should be located within the bin directory
 of the skeleton package in order to check the skeleton files are present and
 to orient its self.

The <repo_name> is often the same as the <import_name> but with hyphens instead
 of underscores i..e skeleton-package might be the repo name and skeleton_package
 might be the import name.

USAGE: $0 [flags] <repo_name> <import_name> <repo_root>
EOF
)
. shflags

FLAGS_HELP="$USAGE"

# parse the command-line
FLAGS "$@" || exit $?
eval set -- "${FLAGS_ARGV}"

# Make sure the repo name is set
if [[ -z "$1" ]]; then
    echo "[error] no repo name defined" 2>&1
    exit 1
fi

# Make sure the import name is set
if [[ -z "$2" ]]; then
    echo "[error] no import name defined" 2>&1
    exit 1
fi

# Make sure the repo root directory is set
if [[ -z "$3" ]]; then
  echo "[error] no repo root defined" 2>&1
  exit 1
fi

# exit on error and undef not allowed
set -eu

PROG_PATH=$(readlink -f "$0")
PROG_DIR=$(dirname "$PROG_PATH")
RESOURCE_DIR=$(dirname "$PROG_DIR")
SKEL_ROOT=$(dirname "$RESOURCE_DIR")

#
REPO_ROOT_DIR=$(readlink -f "$3")
echo "$PROG_NAME"
echo "[info] skeleton root: $SKEL_ROOT"
echo "[info] repo root: $REPO_ROOT_DIR"

# Make sure all the expected files and dirs are available
# **** this also sets a load of variables that will be used below ****
check_repo "$SKEL_ROOT"

# # First we copy the README over to the docs and update the paths
# # to it's new location
# # sphinx source and main readme are defined by check_repo
# getting_started="$sphinx_source"/getting_started.md
# cp "$main_readme" "$getting_started"
# sed -i 's/\.\/docs\/source\///' "$getting_started"
# sed -i 's|src="\./resources/images|src="./_static/images|'  "$getting_started"

# ## If we want to clean then do so
# if [[ "$FLAGS_clean" -eq 0 ]]; then
#   echo "[info] cleaning old files"
#   make --directory "$sphinx_docs" clean
# fi

# make --directory "$sphinx_docs" html

# echo "Press <ENTER> to build PDF [CTRL-C to quit]..."
# read var

# make --directory "$sphinx_docs" latexpdf

# echo "[info] copy PDF..."
# cp "$sphinx_build"/latex/*.pdf "$resources_dir"/pdf/

# ## Have to manually copy the image files??
# #rsync -avz ../resources/diagrams/* ./build/html/_static/images/
# #cd "$cur_dir"
# #
# ## Have to manually copy the image files??
# ## rsync -avz ../resources/diagrams/* ../../../docs/build/html/_static/images/

# echo "*** END ***"


# #!/bin/bash
# set -e

# # Re-brand a skeleton package for a new package name
# name="$1"
# import_name="$2"
# root_dir="$3"

# rm "${root_dir}"/resources/README.md

# # Alter setup.py
# sed -i "s/skeleton_package/${import_name}/;s/Skeleton/${name}/" "${root_dir}"/setup.py
# sed -i 's/"skeleton-cmd-line = skeleton_package\.skeleton_module:main"//' "${root_dir}"/setup.py

# # bump2version config file
# sed -i "s/<python_package>/${import_name}/" "${root_dir}"/.bumpversion.cfg

# # The project README
# sed -i "s/## The skeleton-package.*__version__/__version__/g" "${root_dir}"/README.md
# sed -i "s/skeleton-package/${name}/g" "${root_dir}"/README.md


# sed -i "s/skeleton_package/${import_name}/g" "${root_dir}"/skeleton_package/example_data/examples.py


# sed -i "s/python_package/${import_name}/" "${root_dir}"/resources/conda_env/conda_create.yml
# sed -i "s/skeleton-package/${name}/" "${root_dir}"/resources/build/build_docs.sh
# sed -i "s/skeleton-package/${name}/" "${root_dir}"/resources/build/README.md
# sed -i "s/skeleton_package/${import_name}/" "${root_dir}"/resources/build/README.md


# sed -i "s/skeleton-package/${name}/" "${root_dir}"/docs/source/conf.py
# sed -i "s/skeleton-package/${name}/" "${root_dir}"/docs/source/index.rst
# sed -i "s/skeleton_package_overview//" "${root_dir}"/docs/source/index.rst
# sed -i "s/skeleton_package/${import_name}/" "${root_dir}"./docs/source/scripts.rst
# mv "${root_dir}"/skeleton_package "${root_dir}"/"$import_name"
# rm "${root_dir}"/docs/source/skeleton_package_overview.rst
