# log-insight

A small Python CLI that uses an LLM to (1) summarise problems in application logs and
(2) draft test cases from a requirement and export them as a Robot Framework file.
The CLI itself is tested with Robot Framework.

## Setup
    pip install -r requirements.txt
    export ANTHROPIC_API_KEY=your_key      # only needed for real LLM calls

## Usage
    python -m src.cli analyze sample_data/app.log            # real LLM call
    python -m src.cli analyze sample_data/app.log --mock     # offline
    python -m src.cli gen sample_data/requirement.txt --out generated.robot

## Tests
    robot tests/

## Design notes
- Log filtering is plain code (deterministic, testable); only the explanation goes to the LLM.
- `--mock` makes the tests independent of network and API cost.
- LLM output is parsed as JSON; malformed output is a known risk (see TODO).

## TODO
- Retry / validate when the LLM returns invalid JSON
- Compare prompts and record which gives better test cases
