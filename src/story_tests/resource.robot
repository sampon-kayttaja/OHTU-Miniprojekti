*** Settings ***
Library  Browser

*** Variables ***
${SERVER}     127.0.0.1:5000
${DELAY}      500ms
${HOME_URL}   http://${SERVER}
${NEW_BOOK_URL}  http://${SERVER}/new_book
${NEW_ARTICLE_URL}  http://${SERVER}/new_article
${NEW_INPROCEEDINGS_URL}  http://${SERVER}/new_inproceedings
${NEW_MISC_URL}  http://${SERVER}/new_misc
${EXPORT_BIBTEX_URL}  http://${SERVER}/bibtex_export
${BROWSER}    chromium
${HEADLESS}   false

*** Keywords ***
Open And Configure Browser
    IF  $HEADLESS == 'true'
        New Browser  browser=${BROWSER}  headless=True
    ELSE
        New Browser  browser=${BROWSER}  headless=False  slowMo=${DELAY}
    END
    New Context
    New Page  about:blank

Go To Home Page
    Go To  ${HOME_URL}

Go To New Book Page
    Go To  ${NEW_BOOK_URL}

Go To New Article Page
    Go To  ${NEW_ARTICLE_URL}

Go To New Inproceedings Page
    Go To  ${NEW_INPROCEEDINGS_URL}

Go To New Misc Page
    Go To  ${NEW_MISC_URL}

Go To Export BibTeX Page
    Go To  ${EXPORT_BIBTEX_URL}

Title Should Be
    [Arguments]  ${expected_title}
    ${actual_title}=  Get Title
    Should Be Equal  ${actual_title}  ${expected_title}

Add Book
    [Arguments]  ${author}  ${title}  ${year}  ${publisher}
    Go To New Book Page
    Fill Text  id=author  ${author}
    Fill Text  id=title  ${title}
    Fill Text  id=year  ${year}
    Fill Text  id=publisher  ${publisher}
    Click  text=Tallenna

Add Article
    [Arguments]  ${author}  ${title}  ${journal}  ${year}  ${volume}  ${pages}
    Go To New Article Page
    Fill Text  id=author  ${author}
    Fill Text  id=title  ${title}
    Fill Text  id=journal  ${journal}
    Fill Text  id=year  ${year}
    Fill Text  id=volume  ${volume}
    Fill Text  id=pages  ${pages}
    Click  text=Tallenna

Add Inproceedings
    [Arguments]  ${author}  ${title}  ${year}  ${booktitle}
    Go To New Inproceedings Page
    Fill Text  id=author  ${author}
    Fill Text  id=title  ${title}
    Fill Text  id=year  ${year}
    Fill Text  id=booktitle  ${booktitle}
    Click  text=Tallenna

Add Misc
    [Arguments]  ${author}  ${title}  ${year}  ${url}  ${urldate}
    Go To New Misc Page
    Fill Text  id=author  ${author}
    Fill Text  id=title  ${title}
    Fill Text  id=year  ${year}
    Fill Text  id=url  ${url}
    Fill Text  id=urldate  ${urldate}
    Click  text=Tallenna

Filter By Author
    [Arguments]  ${author}
    Go To Home Page
    Fill Text  id=author  ${author}
    Fill Text  id=title  ${EMPTY}
    Click  role=button[name="Suodata"]

Filter By Title
    [Arguments]  ${title}
    Go To Home Page
    Fill Text  id=author  ${EMPTY}
    Fill Text  id=title  ${title}
    Click  role=button[name="Suodata"]

Clear Author Filter
    Click  text=Tyhjennä suodatus
