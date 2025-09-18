import os
import glob

def clear_directory(path, directory_name):
    """
    Safely deletes all files within a given directory.
    It does not delete the directory itself.
    """
    print(f"--- Cleaning {directory_name} ---")
    
    # Check if the directory exists to avoid errors
    if not os.path.exists(path):
        print(f"Directory not found: {path}. Skipping.\n")
        return

    # Use glob to find all files in the directory
    # The '*' pattern matches everything (files, folders, etc.)
    files_to_delete = glob.glob(os.path.join(path, '*'))

    if not files_to_delete:
        print("Directory is already empty.\n")
        return

    deleted_count = 0
    for f in files_to_delete:
        try:
            # IMPORTANT: We only remove files, not subdirectories, as a safety measure.
            if os.path.isfile(f):
                os.remove(f)
                deleted_count += 1
        except Exception as e:
            print(f"  Error deleting file {f}: {e}")
            
    print(f"Successfully deleted {deleted_count} file(s).\n")


def main():
    """
    Main function to run the cleanup process for the entire project.
    """
    print("===================================================")
    print("===   STARTING PROJECT CLEANUP UTILITY   ===")
    print("===================================================")
    
    # Get the absolute path of the directory where the script is located
    project_root = os.path.dirname(os.path.abspath(__file__))

    # Define all directories that need to be cleaned
    directories_to_clean = {
        "Raw Data": os.path.join(project_root, "data", "00_raw"),
        "Processed Data": os.path.join(project_root, "data", "01_processed"),
        "Analyzed Data": os.path.join(project_root, "data", "02_analyzed"),
        "Topic Models": os.path.join(project_root, "module_3_topic_modeling", "models"),
    }
    
    # Loop through the dictionary and clean each directory
    for name, path in directories_to_clean.items():
        clear_directory(path, name)
        
    print("===================================================")
    print("===   PROJECT CLEANUP COMPLETE   ===")
    print("=== Ready to run a fresh pipeline. ===")
    print("===================================================")


if __name__ == "__main__":
    main()