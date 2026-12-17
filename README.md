# Getting Started with skeleton-package

## The skeleton-package
This provides a template python package with all the various attributes implemented. You will need to change some names and references in various files. This is documented in `./docs/source/skeleton_package_overview.rst`. You will want to delete this paragraph for your own package but keep and modify everything below. You can install the skeleton-package with:

```
# From the root of skeleton-package
python -m pip install .
```

__version__: `0.1.0a0`

The skeleton-package package is a toolkit to......

There is [online](https://cfinan.gitlab.io/skeleton-package/index.html) documentation for skeleton-package.

## Installation instructions
At present, skeleton-package is undergoing development and no packages exist yet on PyPy or in Conda. Therefore it is recommended that it is installed in either of the two ways listed below. First, clone this repository and then `cd` to the root of the repository.

```
git clone git@gitlab.com:cfinan/skeleton-package.git
cd skeleton-package
```

### Packages not in Pypi
TBC...

### Installation using conda dependencies
A conda environment is provided in a `yaml` file in the directory `./resources/conda/env`. A new conda environment called `skeleton_package` can be built using the command:

```
# From the root of the skeleton-package repository
conda env create --file ./resources/conda/env/py39/conda_create.yml
```

To add to an existing environment use:
```
# From the root of the skeleton-package repository
conda env update --file ./resources/conda/env/py39/conda_update.yml
```

There are also Conda environments for Python v3.7, v3.8 and and v3.10. Then to install skeleton_package you can either do:
```
python -m pip install .
```

Or for an editable (developer) install run the command below from the root of the skeleton-package repository. The difference with this is that you can just to a `git pull` to update skeleton_package, or switch branches without re-installing:
```
python -m pip install -e .
```

### Installation not using any conda dependencies
If you are not using conda in any way then install the dependencies via `pip` and install skeleton_package as an editable install also via pip:

Install dependencies:
```
python -m pip install --upgrade -r requirements.txt
```

Then to install skeleton_package you can either do:
```
python -m pip install .
```

Or for an editable (developer) install run the command below from the root of the skeleton-package repository. The difference with this is that you can just to a `git pull` to update skeleton_package, or switch branches without re-installing:
```
python -m pip install -e .
```

## Next steps...
After installation you will may to run the tests. If you have cloned the repository you can run the command below from the root of the repository:

1. Run the tests using ``pytest ./tests``

## Command endpoints
TBC...

