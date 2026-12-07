import json
import csv
import subprocess
import sys
import re
import subprocess

from pathlib import Path



# WORKSPACE set up


WORKSPACE = Path("/workspace")

REPOSITORIES = WORKSPACE / "repositories"

RESULTS = WORKSPACE / "results"



# Take instruction from CONFIG


def load_config(config_path):

    with open(config_path) as f:

        return json.load(f)



#  Cloning the REPOSITORY

def clone_repository(repo_url):

    project_name = (
        repo_url.rstrip("/")
                .split("/")[-1]
                .replace(".git", "")
    )

    project_path = (
        REPOSITORIES /
        project_name
    )

    if project_path.exists():

        print(
            f"Repository already exists:"
            f" {project_name}"
        )

        return project_path

    print(
        f"Cloning:"
        f" {repo_url}"
    )

    result = subprocess.run(
        [
            "git",
            "clone",
            repo_url
        ],
        cwd=REPOSITORIES
    )

    if result.returncode != 0:

        raise Exception(
            "Clone failed"
        )

    return project_path



# BRANCHE creation

def create_branch(

        project_path,

        branch_name):

    print(
        f"Creating branch:"
        f" {branch_name}"
    )

    subprocess.run(

        [
            "git",
            "checkout",
            "-B",
            branch_name
        ],

        cwd=project_path
    )


# ==========================================
# Smell Injection
# ==========================================

def inject_smell(

        project_path,

        smell,

        quantity):

    print(
        f"Injecting "
        f"{quantity} "
        f"{smell}"
    )


def run_mi(project_path):

    print("\nRunning MI...")

    result = subprocess.run(
        [
            "java",
            "-jar",
            "/lab/tools/MITool.jar",
            str(project_path)
        ],
        capture_output=True,
        text=True
    )

    output = result.stdout

    print(output)

    match = re.search(
        r"AVERAGE_MI=([0-9.]+)",
        output
    )

    if match:

        value = float(
            match.group(1)
        )

        print(
            f"MI extracted = {value}"
        )

        return value

    return None

def run_my_tool(project_path):

    print("\nRunning Custom Metric...")

    result = subprocess.run(
        [
            "java",
            "-jar",
            "/lab/tools/MaintainabilityTool.jar",
            str(project_path)
        ],
        capture_output=True,
        text=True
    )

    output = result.stdout

    print("\nTOOL OUTPUT:")
    print(output)

    match = re.search(
        r"MAINTAINABILITY=([0-9.]+)",
        output
    )

    if match:

        value = float(
            match.group(1)
        )

        print(
            f"Maintainability extracted = {value}"
        )

        return value

    print(
        "Maintainability not found"
    )

    return None




def run_sonar(project_path):

    print(
        "Running SonarQube"
    )

    return {

        "rating":
        "NOT_CONNECTED",

        "debt":
        "NOT_CONNECTED"
    }



#writting of  CSV


def write_result(

        branch,

        smell,

        quantity,

        mi,

        sonar_rating,

        sonar_debt,

        custom_metric):

    csv_path = (
        RESULTS /
        "results.csv"
    )

    exists = (
        csv_path.exists()
    )

    with open(

            csv_path,

            "a",

            newline=""
    ) as file:

        writer = csv.writer(
            file
        )

        if not exists:

            writer.writerow(

                [

                    "Branch",

                    "Smell",

                    "Quantity",

                    "MI",

                    "SonarRating",

                    "SonarDebt",

                    "MyMetric"
                ]
            )

        writer.writerow(

            [

                branch,

                smell,

                quantity,

                mi,

                sonar_rating,

                sonar_debt,

                custom_metric
            ]
        )



# Call to run the EXPERIMENT


def run_experiment(config):

    repo = clone_repository(
        config["repository"]
    )

    current = config["seed"]

    while current <= config["end"]:

        branch = (
            f"{config['smell']}"
            f"-{current}"
        )

        print(
            "\n=================="
        )

        print(
            branch
        )

        print(
            "=================="
        )

        create_branch(
            repo,
            branch
        )

        inject_smell(

            repo,

            config["smell"],

            current
        )

        sonar = run_sonar(
            repo
        )

        mi = run_mi(
            repo
        )

        metric = run_my_tool(
            repo
        )

        write_result(

            branch,

            config["smell"],

            current,

            mi,

            sonar["rating"],

            sonar["debt"],

            metric
        )

        current += (
            config["step"]
        )



# MAIN


def main():

    if len(sys.argv) != 2:

        print(

            "Usage:\n"

            "python3 "
            "run_experiment.py "
            "config.json"
        )

        return

    config = load_config(
        sys.argv[1]
    )

    run_experiment(
        config
    )


if __name__ == "__main__":

    main()