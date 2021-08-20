import os
import subprocess
from shutil import copyfile, rmtree
import argparse


def create_docs(source_path, package_name, save_path):
    
    # Copy readme
    readme_path = os.path.join(source_path, "README.md")
    if os.path.isfile(readme_path):
        print("Copying README")
        copyfile(readme_path, os.path.join(save_path, "home.md"))
    
    # Remove old package dir and create new
    package_save_path = os.path.join(save_path, "package")
    if os.path.isdir(package_save_path):
        rmtree(package_save_path)
    os.mkdir(package_save_path)
    
    # Create package docs
    create_package_docs(os.path.join(source_path, package_name), package_save_path)

    
def create_package_docs(dir_path, save_path):    

    for filename in os.listdir(dir_path):
        sub_path = os.path.join(dir_path, filename)

        if os.path.isdir(sub_path):
            if not (filename.startswith(".") or filename.startswith("_")):
                sub_paths = create_package_docs(sub_path, os.path.join(save_path, filename))
                                
        elif filename.endswith(".py"): 
            if not os.path.isdir(save_path):
                os.mkdir(save_path)

            command =f"pydoc-markdown -I {dir_path} -m {filename[:-3]} --render-toc > {save_path}/{filename[:-3]}.md" 
            print(command)
            subprocess.run(command, shell=True)

    
def main():
    
    # Create parser
    parser = argparse.ArgumentParser(description="Generate markdown nested docs using pydoc-markdown.")

    # Add arguments
    parser.add_argument("--source-path", 
                        "-s", 
                        help = "Path to the directory containing the package", 
                       )
    parser.add_argument("--package-name", 
                        "-p", 
                        help = "Name of the package", 
                       )
    parser.add_argument("--save-path", 
                        "-S", 
                        help = "Path to the directory where to save the generated files", 
                       )

    # Parse arguments
    args = vars(parser.parse_args())

    source_path = args["source_path"]
    package_name = args["package_name"]
    save_path = args["save_path"]

    create_docs(source_path, package_name, save_path)    
    
    
if __name__ == '__main__':
    main()
