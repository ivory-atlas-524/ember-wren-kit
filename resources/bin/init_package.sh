#!/bin/bash
set -e

# Re-brand a skeleton package for a new package name
name="$1"
import_name="$2"
root_dir="$3"/

# Alter setup.py
sed -i "s/skeleton_package/${import_name}/;s/Skeleton/${name}/" "${root_dir}"/setup.py
sed -i 's/"skeleton-cmd-line = skeleton_package\.skeleton_module:main"//' "${root_dir}"/setup.py

# bump2version config file
sed -i "s/<python_package>/${import_name}/" "${root_dir}"/.bumpversion.cfg

# The project README
sed -i "s/## The skeleton-package.*__version__/__version__/g" "${root_dir}"/README.md
sed -i "s/skeleton-package/${name}/g" "${root_dir}"/README.md


sed -i "s/skeleton_package/${import_name}/g" "${root_dir}"skeleton_package/example_data/examples.py


sed -i "s/python_package/${import_name}/" "${root_dir}"/resources/conda_env/conda_create.yml
sed -i "s/skeleton-package/${name}/" "${root_dir}"/resources/build/build_docs.sh
sed -i "s/skeleton-package/${name}/" "${root_dir}"/resources/build/README.md
sed -i "s/skeleton_package/${import_name}/" "${root_dir}"/resources/build/README.md


sed -i "s/skeleton-package/${name}/" "${root_dir}"/docs/source/conf.py
sed -i "s/skeleton-package/${name}/" "${root_dir}"/docs/source/index.rst
sed -i "s/skeleton_package_overview//" "${root_dir}"/docs/source/index.rst
sed -i "s/skeleton_package/${import_name}/" "${root_dir}"./docs/source/scripts.rst
mv "${root_dir}"/skeleton_package "${root_dir}"/"$import_name"
rm "${root_dir}"/docs/source/skeleton_package_overview.rst
