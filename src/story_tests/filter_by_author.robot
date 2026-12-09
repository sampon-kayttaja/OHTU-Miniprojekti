*** Settings ***
Resource  resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser

*** Test Cases ***
Filter Sources By Author
    Add Book  Filter Author One  Author Filter Book  2026  Test Publisher
    Add Article  Another Author  Author Filter Article  Test Journal  2026  1  10-20
    Add Inproceedings  Filter Author Team  Author Filter Inproceedings  2026  Test Conference
    Add Misc  Other Writer  Author Filter Misc  2026  https://example.com  2026-12-09

    Filter By Author  Filter Author

    Get Text  body  contains  Author Filter Book
    Get Text  body  contains  Author Filter Inproceedings
    ${body}=  Get Text  body
    Should Not Contain  ${body}  Author Filter Article
    Should Not Contain  ${body}  Author Filter Misc

Unknown Author Shows No Matching Sources
    Add Book  Known Author  Unknown Author Test Book  2026  Test Publisher

    Filter By Author  Unknown Author

    ${body}=  Get Text  body
    Should Not Contain  ${body}  Unknown Author Test Book

Clearing Author Filter Restores Sources
    Add Book  Restore First Author  Restore Filter First Book  2026  First Publisher
    Add Book  Restore Second Author  Restore Filter Second Book  2026  Second Publisher

    Filter By Author  Restore First
    Get Text  body  contains  Restore Filter First Book

    Clear Author Filter

    Get Text  body  contains  Restore Filter First Book
    Get Text  body  contains  Restore Filter Second Book
