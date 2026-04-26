image: python:3.13.3-alpine3.20

stages:
  - style
  - test
  - coverage
  - documentation

before_script:
  - pip install --upgrade pip
  - pip install -r requirements-dev.txt
  - pip install pylint pycodestyle coverage translate transformers

pylint:
  stage: style
  script:
    - pylint --fail-under=6 --ignore-paths="docs/*" --disable=E0401 **/*.py
    - echo "Pylint complete."
  artifacts:
    when: always
    expire_in: 30 days

pycodestyle:
  stage: style
  script:
    - pycodestyle --max-line-length=120 .
    - echo "Pycodestyle complete."
  artifacts:
    when: on_failure
    expire_in: 30 days

coverage:
  stage: coverage
  script:
    - echo "Generating coverage report"
    - coverage run -m unittest discover -s tests
    - coverage report -m
    - coverage html
  artifacts:
    paths:
      - htmlcov/
    expire_in: 30 days
  coverage: '/TOTAL\s+\d+\s+\d+\s+(\d+%)/'

sphinx:
  stage: documentation
  script:
    - apk add --no-cache make
    - pip install sphinx
    - echo "Building documentation with Sphinx..."
    - cd docs
    - make html
  artifacts:
    paths:
      - docs/_build/html
    expire_in: 30 days