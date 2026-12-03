*** Settings ***
Resource  resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser

*** Test Cases ***
User Can Add A New Inproceedings
    Go To New Inproceedings Page
    Add Inproceedings  Vihavainen, Arto and Paksula, Matti and Luukkainen, Matti  Extreme Apprenticeship Method in Teaching Programming for Beginners.  2011  SIGCSE '11: Proceedings of the 42nd SIGCSE technical symposium on Computer science education
