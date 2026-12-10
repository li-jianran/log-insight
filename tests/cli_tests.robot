*** Settings ***
Library    Process
Library    OperatingSystem
Library    Collections

*** Variables ***
${LOG}    sample_data/app.log
${REQ}    sample_data/requirement.txt
${OUT}    ${TEMPDIR}/generated.robot

*** Keywords ***
Run Cli
    [Arguments]    @{args}
    ${py}=    Evaluate    sys.executable    sys
    ${result}=    Run Process    ${py}    -m    src.cli    @{args}    cwd=${EXECDIR}
    RETURN    ${result}

*** Test Cases ***
Analyze Counts Only WARN And ERROR Lines
    ${r}=    Run Cli    analyze    ${LOG}    --mock
    Should Be Equal As Integers    ${r.rc}    0
    ${data}=    Evaluate    json.loads($r.stdout)    json
    Should Be Equal As Integers    ${data}[issue_count]    3

Analyze Result Has Required Keys
    ${r}=    Run Cli    analyze    ${LOG}    --mock
    ${data}=    Evaluate    json.loads($r.stdout)    json
    FOR    ${key}    IN    summary    probable_root_cause    suggested_checks    severity
        Dictionary Should Contain Key    ${data}[analysis]    ${key}
    END

Analyze Missing File Fails With Error
    ${r}=    Run Cli    analyze    no_such.log    --mock
    Should Not Be Equal As Integers    ${r.rc}    0
    Should Contain    ${r.stderr}    error

Gen Writes Valid Robot File
    Remove File    ${OUT}
    ${r}=    Run Cli    gen    ${REQ}    --mock    --out    ${OUT}
    Should Be Equal As Integers    ${r.rc}    0
    File Should Exist    ${OUT}
    ${content}=    Get File    ${OUT}
    Should Contain    ${content}    *** Test Cases ***

Analyze Reports Error When LLM Returns Invalid JSON
    Set Environment Variable    LOG_INSIGHT_FAKE_OUTPUT    this is not json
    ${r}=    Run Cli    analyze    ${LOG}
    Should Be Equal As Integers    ${r.rc}    2
    Should Contain    ${r.stderr}    valid JSON
    [Teardown]    Remove Environment Variable    LOG_INSIGHT_FAKE_OUTPUT
