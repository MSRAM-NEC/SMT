import sys
import subprocess
import os

# Get the path to the current python interpreter
python_executable = sys.executable

# Define the paths to the scripts for each module
scripts_path = {
    "module1_api": os.path.join("module_1_data_collection", "scripts", "api_collector.py"),
    "module1_rss": os.path.join("module_1_data_collection", "scripts", "rss_parser.py"),
    "module1_scraper": os.path.join("module_1_data_collection", "scripts", "web_scraper.py"),
    "module2_cleaner": os.path.join("module_2_data_preprocessing", "scripts", "cleaner.py"),
    "module3_topic_model": os.path.join("module_3_topic_modeling", "scripts", "train_lda.py"),
    "module4_sentiment": os.path.join("module_4_insight_extraction", "scripts", "sentiment_analyzer.py"),
    "module4_summarizer": os.path.join("module_4_insight_extraction", "scripts", "summarizer.py"),
    # Add paths for future module scripts here
}

def run_script(script_path):
    """Executes a given python script using the same interpreter and checks for errors."""
    if not os.path.exists(script_path):
        print(f"Error: Script not found at {script_path}")
        return False # Indicate failure
    
    print(f"\n----- Running Script: {script_path} -----")
    try:
        subprocess.run([python_executable, script_path], check=True, text=True)
        print(f"----- Finished Script: {script_path} -----")
        return True # Indicate success
    except FileNotFoundError:
        print(f"Error: Could not find the script at '{script_path}'.")
        return False
    except subprocess.CalledProcessError as e:
        print(f"Error occurred while running {script_path}.")
        print(f"Return code: {e.returncode}")
        return False
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return False

def main():
    """Main function to orchestrate the entire project pipeline."""
    print("===================================================")
    print("===   STARTING 'FROM HEADLINES TO INSIGHTS' PIPELINE   ===")
    print("===================================================")

    # === MODULE 1: DATA COLLECTION ===
    print("\n[MODULE 1] ==> Starting Data Collection...")
    m1_success = all([
        run_script(scripts_path["module1_api"]),
        run_script(scripts_path["module1_rss"]),
        run_script(scripts_path["module1_scraper"])
    ])
    if not m1_success:
        print("\n[PIPELINE HALTED] ==> Errors occurred during Module 1. Aborting.")
        return
    print("\n[MODULE 1] ==> Data Collection Finished.")
    
    # === MODULE 2: DATA PREPROCESSING ===
    print("\n[MODULE 2] ==> Starting Data Preprocessing...")
    m2_success = run_script(scripts_path["module2_cleaner"])
    if not m2_success:
        print("\n[PIPELINE HALTED] ==> Errors occurred during Module 2. Aborting.")
        return
    print("\n[MODULE 2] ==> Data Preprocessing Finished.")

    # === MODULE 3: TOPIC MODELING ===
    print("\n[MODULE 3] ==> Starting Topic Modeling...")
    m3_success = run_script(scripts_path["module3_topic_model"])
    if not m3_success:
        print("\n[PIPELINE HALTED] ==> Errors occurred during Module 3. Aborting.")
        return
    print("\n[MODULE 3] ==> Topic Modeling Finished.")

    # === MODULE 4: INSIGHT EXTRACTION ===
    print("\n[MODULE 4] ==> Starting Insight Extraction...")
    m4_success = all([
        run_script(scripts_path["module4_sentiment"]),
        run_script(scripts_path["module4_summarizer"])
    ])
    if not m4_success:
        print("\n[PIPELINE HALTED] ==> Errors occurred during Module 4. Aborting.")
        return
    print("\n[MODULE 4] ==> Insight Extraction Finished.")


    # ... and so on for the other modules.

    print("\n===================================================")
    print("===   PIPELINE EXECUTION COMPLETE   ===")
    print("===================================================")

if __name__ == "__main__":
    main()