*** Settings ***
Resource  resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser

*** Test Cases ***
Book BibTeX Formatting Is Correct
    Add Book  BibTeX Test Author  BibTeX Book Formatting Check  2026  Test Publisher
    Go To All Sources Page
    Click  xpath=(//p[contains(., "BibTeX Book Formatting Check")]/following-sibling::a)[1]
    Get Text  id=bibtex  contains  @book{book
    Get Text  id=bibtex  contains  author    = "BibTeX Test Author"
    Get Text  id=bibtex  contains  title     = "BibTeX Book Formatting Check"
    Get Text  id=bibtex  contains  year      = 2026,
    Get Text  id=bibtex  contains  publisher = "Test Publisher"

Article BibTeX Formatting Is Correct
    Add Article  BibTeX Test Author  BibTeX Formatting Check  Test Journal  2026  7  10-20
    Go To All Sources Page
    Click  xpath=(//p[contains(., "BibTeX Formatting Check")]/following-sibling::a)[1]
    Get Text  id=bibtex  contains  @article{article
    Get Text  id=bibtex  contains  author    = "BibTeX Test Author"
    Get Text  id=bibtex  contains  title     = "BibTeX Formatting Check"
    Get Text  id=bibtex  contains  journal   = "Test Journal"
    Get Text  id=bibtex  contains  year      = 2026,
    Get Text  id=bibtex  contains  volume    = "7",
    Get Text  id=bibtex  contains  pages     = "10-20",

Inproceedings BibTeX Formatting Is Correct
    Add Inproceedings  BibTeX Test Author  BibTeX Inproceedings Formatting Check  2026  Test Conference
    Go To All Sources Page
    Click  xpath=(//p[contains(., "BibTeX Inproceedings Formatting Check")]/following-sibling::a)[1]
    Get Text  id=bibtex  contains  @inproceedings{inproceedings
    Get Text  id=bibtex  contains  author    = "BibTeX Test Author"
    Get Text  id=bibtex  contains  title     = "BibTeX Inproceedings Formatting Check"
    Get Text  id=bibtex  contains  year      = 2026,
    Get Text  id=bibtex  contains  booktitle = "Test Conference"

Misc BibTeX Formatting is Correct
    Add Misc  Kent Beck and others  Manifesto for Agile Software Development  2001  https://agilemanifesto.org/  2026-12-05
    Go To All Sources Page
    Click  xpath=(//p[contains(., "Manifesto for Agile Software Development")]/following-sibling::a)[1]
    Get Text  id=bibtex  contains  @misc{misc
    Get Text  id=bibtex  contains  author    = "Kent Beck and others"
    Get Text  id=bibtex  contains  title     = "Manifesto for Agile Software Development"
    Get Text  id=bibtex  contains  year      = 2001,
    Get Text  id=bibtex  contains  url       = "https://agilemanifesto.org/"
    Get Text  id=bibtex  contains  urldate   = "2026-12-05"
  