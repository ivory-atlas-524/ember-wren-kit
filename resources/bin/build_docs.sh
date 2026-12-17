#!/bin/bash
# Run the set of commands to build both HTML and PDF documentation and then
# copy the PDF out of the build directory
clean="$1"
cur_dir="$pwd"
prog_name=$(readlink -f "$0")
prog_dir=$(dirname "$prog_name")
cd "$prog_dir"
cp ../../../README.md ../../../docs/source/getting_started.md
sed -i 's/\.\/docs\/source\///' ../../../docs/source/getting_started.md

sed -i 's|src="\./resources/diagrams|src="./_static/images|'  ../../../docs/source/getting_started.md
cd ../../../docs

# If we want to clean then do so
if [[ "$clean" == "clean" ]]; then
    make clean
fi
make html

if [[ "$?" != 0 ]]; then
    echo "HTML build failed" 1>&2
    cd "$cur_dir"
    exit 1
fi

echo "Press <ENTER> to continue..."
read var

make latexpdf
if [[ "$?" != 0 ]]; then
    echo "PDF build failed..." 1>&2
    # cd "$cur_dir"
    # exit 1
fi

echo "copying pdf..."
cp build/latex/dmd.pdf ../resources/pdf/
echo "$pwd"

# Have to manually copy the image files??
rsync -avz ../resources/diagrams/* ./build/html/_static/images/
cd "$cur_dir"

# Have to manually copy the image files??
# rsync -avz ../resources/diagrams/* ../../../docs/build/html/_static/images/

echo "*** END ***"
