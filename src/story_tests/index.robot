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
