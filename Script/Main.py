# -*- coding: utf-8 -*-

import os
import sys
import subprocess
from pathlib import Path

# ============================================================
# AOP-Smart-Finder Main Controller
# Main.py is located in the Script directory.
# ============================================================

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT_DIR = SCRIPT_DIR.parent
FILE_DIR = ROOT_DIR / "File"
PROMPT_DIR = SCRIPT_DIR / "File"


# ============================================================
# 1. Display and select Excel files in the project root
# ============================================================

def show_available_files(files: list[Path]):
    print("Please ensure your WoS-exported Excel files are in the project root.")

    if not files:
        print("  No .xls or .xlsx files found in the project root.")
    else:
        for index, file in enumerate(files, start=1):
            print(f"  [{index}] {file.name}")

    print("=" * 60)


# ============================================================
# 2. Select and validate the input Excel file by number
# ============================================================

def select_input_file() -> Path:
    # Only scan Excel files directly inside the project root.
    # The merge folder and all other subdirectories are intentionally excluded.
    excel_files = sorted(
        [
            file for file in ROOT_DIR.iterdir()
            if file.is_file()
               and file.suffix.lower() in {".xls", ".xlsx"}
               and not file.name.startswith("~$")
        ],
        key=lambda file: file.name.casefold(),
    )

    show_available_files(excel_files)

    if not excel_files:
        raise FileNotFoundError(
            f"No .xls or .xlsx files were found in the project root: {ROOT_DIR}"
        )

    while True:
        choice = input(
            f"\nPlease enter the file number to process (1-{len(excel_files)}): "
        ).strip()

        if not choice.isdigit():
            print("[WARNING] Please enter a valid number from the list.")
            continue

        file_index = int(choice)

        if not 1 <= file_index <= len(excel_files):
            print(f"[WARNING] Number out of range. Please enter 1-{len(excel_files)}.")
            continue

        input_file = excel_files[file_index - 1].resolve()
        return input_file


# ============================================================
# 3. Create a per-input workspace
# Keep the original layout: <project root>/<input file stem>/
# ============================================================

def create_workspace(input_file: Path) -> Path:
    work_dir = ROOT_DIR / input_file.stem

    # Avoid accidentally placing generated files inside project folders.
    reserved_names = {"File", "Script", "merge"}
    if work_dir.name.lower() in {name.lower() for name in reserved_names}:
        raise ValueError(
            f'"{work_dir.name}" is a reserved project folder name. '
            "Please rename the input Excel file."
        )

    work_dir.mkdir(parents=True, exist_ok=True)
    return work_dir.resolve()


# ============================================================
# 4. Prepare environment variables for all child scripts
# ============================================================

def build_child_environment(input_file: Path, work_dir: Path) -> dict:
    env = os.environ.copy()

    env["PYTHONIOENCODING"] = "utf-8"
    env["ASF_PROJECT_ROOT"] = str(ROOT_DIR.resolve())
    env["ASF_FILE_DIR"] = str(FILE_DIR.resolve())
    env["ASF_PROMPT_DIR"] = str(PROMPT_DIR.resolve())
    env["ASF_INPUT_FILE"] = str(input_file.resolve())
    env["ASF_WORK_DIR"] = str(work_dir.resolve())

    # Keep these two legacy variables for compatibility with existing scripts.
    env["INPUT_WORD"] = input_file.stem
    env["INPUT_FILE"] = str(input_file.resolve())

    return env


# ============================================================
# 5. Execute a Python script from the Script directory
# ============================================================

def run_script(script_name: str, env: dict):
    script_path = SCRIPT_DIR / script_name

    if not script_path.is_file():
        raise FileNotFoundError(f"Script not found: {script_path}")

    subprocess.run(
        [sys.executable, str(script_path)],
        cwd=str(ROOT_DIR),
        env=env,
        check=True,
    )


# ============================================================
# 6. Check / initialize the AOP-Smart knowledge base
# ============================================================

def check_aop_database(env: dict):
    aop_json = FILE_DIR / "AOP-Smart.json"
    aop_xml = FILE_DIR / "aop-wiki.xml"
    index_txt = FILE_DIR / "Index.txt"

    # XML_analysis.py creates/refreshes both AOP-Smart.json and Index.txt.
    if aop_json.is_file() and index_txt.is_file():
        return

    if not aop_xml.is_file():
        missing = []
        if not aop_json.is_file():
            missing.append("AOP-Smart.json")
        if not index_txt.is_file():
            missing.append("Index.txt")
        raise FileNotFoundError(
            "Missing knowledge-base file(s): " + ", ".join(missing)
            + ". The source file ./File/aop-wiki.xml is also unavailable."
        )

    print("[INFO] Knowledge-base output is missing or incomplete.")
    print("[INFO] Running XML_analysis.py to generate AOP-Smart.json and Index.txt ...")
    run_script("XML_analysis.py", env)

    if not aop_json.is_file() or not index_txt.is_file():
        raise FileNotFoundError(
            "XML_analysis.py finished, but AOP-Smart.json or Index.txt was not generated."
        )


# ============================================================
# 7. Main execution pipeline
# ============================================================

def main() -> int:
    try:
        # Step 1: Select and validate the input file.
        input_file = select_input_file()

        # Step 2: Create the task-specific working folder.
        work_dir = create_workspace(input_file)

        # Step 3: Pass the selected paths to every subprocess.
        child_env = build_child_environment(input_file, work_dir)

        # Step 4: Check the knowledge base; build it when necessary.
        check_aop_database(child_env)

        # Step 5: WoS Excel -> wos_articles.json.
        run_script("WOS_manage.py", child_env)

        # Step 6: Literature screening, KE retrieval and event-relation extraction.
        run_script("AOP-Smart-Finder.py", child_env)

        # Step 7: Aggregate and visualize the extracted relationships.
        run_script("visual.py", child_env)
        print()
        print("[SUCCESS] All tasks completed!")
        print(f"[INFO] Results directory: {work_dir}")
        print("The AOP_network.xlsx in the Results directory can be directly imported into Cytoscape for analysis.")
        return 0

    except subprocess.CalledProcessError as exc:
        print("[ERROR] A subprocess execution failed.")
        print(f"[ERROR] Script return code: {exc.returncode}")
        print("[ERROR] The pipeline was stopped; later scripts were not executed.")
        print("=" * 60)
        return exc.returncode if exc.returncode else 1

    except (FileNotFoundError, ValueError, OSError) as exc:
        print(f"[ERROR] {exc}")
        print("=" * 60)
        return 1

    except KeyboardInterrupt:
        print("\n\n[INFO] Process interrupted by user.")
        return 130


if __name__ == "__main__":
    sys.exit(main())
