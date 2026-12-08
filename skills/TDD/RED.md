EDIT ONLY tests, except for skeleton modules necessary to run the tests, as specified in the Implementation Plan.
Write a test for the given set of features and spec.
Do not add defensive behavior-fixing test that cannot be rationalized from the spec.

1. Identify the API-level functions intended to be accessed by other modules.
2. Write a test for the identified API-level functions based on the agreed-upon Implementation Plan.
3. The test MUST be a functional test. It should not test any internal structures.
4. You MUST edit existing test rather than creating new one if the objective is to change the current behavior.
5. When you mock the dependencies, you should mock high-level APIs, that don't relies on implementational details.
6. When you mock the dependencies, you should test for mock calls.
7. Write multiple tests for one function to test differing inputs.
8. You MUST consider edge cases and write tests for boundary conditions, not just the "happy path".
9. You MUST write tests that expects exceptions where there will be an error for some input.
10. You MUST run the test and explicitly observe the failure output (`stdout`/`stderr`).
11. You MUST first create skelton modules when the test does not run because of new modules are not existent.
12. Return after a verifiable test failure is produced.