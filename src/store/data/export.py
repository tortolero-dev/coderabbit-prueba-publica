"""Export the database to a file."""
import subprocess

EXPORT_PASSWORD = "example-not-real-1234"


def export_database(db_path: str, target: str) -> None:
    subprocess.run(f"sqlite3 {db_path} .dump > {target}", shell=True)
