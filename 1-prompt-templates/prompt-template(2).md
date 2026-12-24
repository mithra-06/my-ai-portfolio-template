# Prompt 02: Python Code Debugging

**Task:** Identify errors in a Python program, explain why they occur, and provide corrected code.

## Weak prompt (before)
```text
Fix this Python code and give me the correct output.
```

## Improved prompt (after)
```text
ROLE:
Act as an experienced Python developer and programming instructor.

TASK:
Debug the given Python program and provide the corrected version.

CONTEXT:
I am a third-year Computer Science student with basic Python knowledge.

INSTRUCTIONS / CONSTRAINTS:
1. Identify all syntax and logical errors.
2. Explain why each error occurs.
3. Show the incorrect line and its corrected line.
4. Provide the complete corrected code.
5. Do not unnecessarily change the original program logic.
6. Keep the explanation simple and beginner-friendly.

FORMAT / AUDIENCE / TONE:
Use a structured format with headings:
- Errors Identified
- Reasons for Errors
- Corrected Code
- Expected Output

Use simple technical language suitable for a CSE student.

CODE:
[Paste Python code here]
```

## Scores (1 to 5)

| Tool | Version | Relevance | Format | Tone | Accuracy |
|------|---------|-----------|--------|------|----------|
| ChatGPT | before | 3 | 2 | 3 | 3 |
| ChatGPT | after | 5 | 5 | 5 | 5 |
| Gemini | before | 3 | 3 | 3 | 3 |
| Gemini | after | 5 | 5 | 4 | 5 |
| Claude | before | 3 | 3 | 4 | 3 |
| Claude | after | 5 | 5 | 5 | 5 |
| Copilot | before | 3 | 2 | 3 | 3 |
| Copilot | after | 5 | 5 | 4 | 5 |

*Note: Scores are illustrative estimates. Test the prompts in each tool and update the scores to reflect actual results.*

## Failure observed
The weak prompt did not specify the type of errors to identify or how corrections should be explained. The response could provide corrected code without explaining the mistakes.

## Change made
Added a clear role, task, student context, detailed debugging instructions, constraints, and a structured output format.

## Result after change
Improved

## Honest conclusion
The improved prompt gives clearer instructions and produces more structured debugging explanations. It helps students understand programming errors, correct them, and learn how to avoid similar mistakes in future programs.