*** Settings ***
Resource  resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser

*** Test Cases ***
Filter Sources By Title
    Add Book  Filter Title Book Author  Filter Title Book  2026  Test Publisher
    Add Article  Another Author  Filter Title Article  Test Journal  2026  1  10-20
    Add Inproceedings  Filter Title Team  Filter Title Inproceedings  2026  Test Conference
    Add Misc  Other Writer  Filter Title Misc  2026  https://example.com  2026-12-09

    Filter By Title  Filter Title

    Get Text  body  contains  Filter Title Book
    Get Text  body  contains  Filter Title Article
    Get Text  body  contains  Filter Title Inproceedings
    Get Text  body  contains  Filter Title Misc

Unknown Title Shows No Matching Sources
    Add Book  Known Author  Unique Known Title  2026  Test Publisher

    Filter By Title  Unknown Title

    ${body}=  Get Text  body
    Should Not Contain  ${body}  Unique Known Title

Clearing Title Filter Restores Sources
    Add Book  Restore Title Author One  Restore Filter Title One  2026  First Publisher
    Add Book  Restore Title Author Two  Restore Filter Title Two  2026  Second Publisher

    Filter By Title  Restore Filter Title One
    Get Text  body  contains  Restore Filter Title One

    Clear Author Filter

    Get Text  body  contains  Restore Filter Title One
    Get Text  body  contains  Restore Filter Title Two
