# 🧠 CLI Coding Agent

A command-line AI agent that can **inspect, modify, and execute code** to complete programming tasks — iteratively, using real tools, with feedback from its own actions.

This is not a chatbot.
This is a **tool-using agent with a feedback loop**.

---

## ✨ What This Program Does

This CLI tool accepts a natural-language coding task and autonomously works toward a solution by:

1. Inspecting the project’s file structure
2. Reading file contents
3. Writing or overwriting files
4. Running Python files to verify behavior
5. Repeating the above until the task is complete (or it gives up)

Example task:

```bash
uv run main.py "fix my calculator app, it's not starting correctly"

Example output

- Calling function: get_files_info
- Calling function: get_file_content
- Calling function: write_file
- Calling function: run_python_file
- Calling function: write_file
- Calling function: run_python_file

Final response:
Great! The calculator app now seems to be working correctly.


