*** Settings ***
Resource  resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser

*** Test Cases ***
User Can Add A New Misc Source
    [Tags]  disabled
    Go To New Misc Page
    Add Misc  Kent Beck et al.  Manifesto for Agile Software Development  2001  https://agilemanifesto.org/  2026-12-05

    Go To All Sources Page

    Get Text  body  contains  Kent Beck et al.
    Get Text  body  contains  Manifesto for Agile Software Development
    Get Text  body  contains  2001
    Get Text  body  contains  https://agilemanifesto.org/
    Get Text  body  contains  2026-12-05
