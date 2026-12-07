*** Settings ***
Resource  resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser

*** Test Cases ***
Home Page Loads
    Go To Home Page
    Title Should Be  BibTeX-viitesovellus


CSS Styles Are Applied
    Go To Home Page
    Get Style  body  background-color  ==  rgb(255, 255, 255)
    Get Style  body  max-width  ==  800px
    Get Style  body  text-align  ==  center
    Get Style  header  background-color  ==  rgb(230, 230, 250)
    Get Style  header nav ul  display  ==  flex


All Sources Are Listed On Home Page
    Add Book  Khaled Hosseini  Tuhat loistavaa aurinkoa  2007  Otava
    Add Article  Albert Einstein  Zur Elektrodynamik bewegter Körper  Annalen der Physik  1905  322  891–921
    Add Inproceedings  Vihavainen, Arto and Paksula, Matti and Luukkainen, Matti  Extreme Apprenticeship Method in Teaching Programming for Beginners.  2011  SIGCSE '11: Proceedings of the 42nd SIGCSE technical symposium on Computer science education
    Add Misc  Kent Beck and others  Manifesto for Agile Software Development  2001  https://agilemanifesto.org/  2026-12-05

    Go To Home Page

    Get Text  body  contains  Tuhat loistavaa aurinkoa
    Get Text  body  contains  Sinuhe egyptiläinen
    Get Text  body  contains  Zur Elektrodynamik bewegter Körper
    Get Text  body  contains  Extreme Apprenticeship Method in Teaching Programming for Beginners.
    Get Text  body  contains  Manifesto for Agile Software Development