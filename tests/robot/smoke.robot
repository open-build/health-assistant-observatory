*** Settings ***
Library    Browser
Suite Setup    Open Observatory
Suite Teardown    Close Browser

*** Variables ***
${BASE_URL}    %{BASE_URL=http://localhost:8000}

*** Keywords ***
Open Observatory
    New Browser    chromium    headless=true
    New Page    ${BASE_URL}
    Wait For Elements State    [data-testid="app-root"]    visible

*** Test Cases ***
Synthetic Report Loads
    Get Text    [data-testid="report"]    contains    77 observations
    Get Title    ==    Health Assistant Observatory

Filter Updates Via HTMX
    Select Options By    select[name="system"]    value    cardiovascular
    Click    [data-testid="apply-filters"]
    Get Text    [data-testid="report"]    contains    28 observations
    Get Text    [data-testid="report"]    not contains    Sleep duration

Participant Notes Load
    Click    [data-testid="primary-action"]
    Wait For Elements State    [data-testid="panel"]    visible
    Get Text    [data-testid="panel"]    contains    Fictional training check-in

Empty Report Is Explicit
    Go To    ${BASE_URL}
    Fill Text    input[name="start"]    2030-01-01
    Click    [data-testid="apply-filters"]
    Wait For Elements State    [data-testid="empty-state"]    visible
