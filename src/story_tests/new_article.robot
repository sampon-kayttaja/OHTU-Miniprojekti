*** Settings ***
Resource  resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser

*** Test Cases ***
User Can Add A New Article
    Go To New Article Page
    Add Article  Albert Einstein  Zur Elektrodynamik bewegter Körper  Annalen der Physik  1905  322  891–921
