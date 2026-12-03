*** Settings ***
Resource  resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser

*** Test Cases ***
User Can List All Added Sources
    Add Book  Khaled Hosseini  Tuhat loistavaa aurinkoa  2007  Otava
    Add Book  Mika Waltari  Sinuhe egyptiläinen  1945  WSOY
    Add Article  Albert Einstein  Zur Elektrodynamik bewegter Körper  Annalen der Physik  1905  322  891–921
    Add Inproceedings  Vihavainen, Arto and Paksula, Matti and Luukkainen, Matti  Extreme Apprenticeship Method in Teaching Programming for Beginners.  2011  SIGCSE '11: Proceedings of the 42nd SIGCSE technical symposium on Computer science education

    Go To All Sources Page

    Get Text  h2  contains  Kaikki lähteet
    Get Text  body  contains  Tuhat loistavaa aurinkoa
    Get Text  body  contains  Sinuhe egyptiläinen
    Get Text  body  contains  Zur Elektrodynamik bewegter Körper
    Get Text  body  contains  Extreme Apprenticeship Method in Teaching Programming for Beginners.
