# Spec Delta

## Purpose

Help a reviewer see which parts of a support answer are backed by a reference policy and inspect the passage used to judge each part.

## ADDED Requirements

### Requirement: Check a policy and answer from the command line

The CLI SHALL accept two UTF-8 text files, the reference policy followed by the answer. It SHALL evaluate the answer locally and emit one result per non-empty answer sentence in its original order. Each result SHALL show the sentence, its verdict, and the exact policy passage scored when one was available.

#### Scenario: Check a submitted answer

- **WHEN** the reviewer invokes the CLI with a policy file and a two-sentence answer
- **THEN** the CLI prints two results in answer order with their sentences, verdicts, and any scored passages

#### Scenario: An input file is unreadable

- **WHEN** the policy or answer file cannot be opened or decoded
- **THEN** the CLI identifies the input problem and exits with a nonzero status

### Requirement: Report support for each sentence

The checker SHALL return `supported` when the selected passage clears the verifier's support threshold and `unsupported` otherwise. It SHALL return `unsupported` for a sentence with no passage to score. That verdict means support was unverified in the evidence checked.

#### Scenario: Supported answer

- **WHEN** an answer says unopened items can be returned within 30 days and the policy establishes that rule
- **THEN** the checker returns `supported`

#### Scenario: Unsupported answer

- **WHEN** an answer promises a refund to a different card and the policy permits refunds only to the original payment method
- **THEN** the checker returns `unsupported`

#### Scenario: Mixed answer

- **WHEN** one answer includes the supported return window followed by the unsupported refund promise as a separate sentence
- **THEN** the checker returns `supported` followed by `unsupported`

#### Scenario: No matching passage

- **WHEN** retrieval finds no passage for a sentence
- **THEN** the checker returns `unsupported` without an evidence excerpt

### Requirement: Supply runnable examples

The submission SHALL include original supported, unsupported, and mixed examples, a documented command for running the checker, and an automated test of all three examples with the local verifier.

#### Scenario: Verify the examples

- **WHEN** the reviewer runs the documented test command
- **THEN** the test checks the sentence verdicts for the supported, unsupported, and mixed answers
