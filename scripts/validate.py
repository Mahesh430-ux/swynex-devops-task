import csv
import sys
import os
import re

REQUIRED_FIELDS = [
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version"
]

ALLOWED_STAGES = {
    "received",
    "processing",
    "shipped",
    "complete"
}

ALLOWED_STATUSES = {
    "pending",
    "open",
    "closed"
}


def validate_csv(input_file, output_file):

    errors = []

    # Check whether input exists
    if not os.path.exists(input_file):
        print("ERROR: Input file does not exist.")
        return False

    # Check whether input is empty
    if os.path.getsize(input_file) == 0:
        print("ERROR: Input file is empty.")
        return False

    try:
        with open(input_file, "r", newline="") as file:

            reader = csv.DictReader(file)

            # Check CSV headers
            if reader.fieldnames != REQUIRED_FIELDS:
                print("ERROR: Invalid CSV headers.")
                print("Expected:", REQUIRED_FIELDS)
                print("Observed:", reader.fieldnames)
                return False

            records = list(reader)

            if not records:
                print("ERROR: CSV contains no records.")
                return False

            seen_ids = set()

            for row_number, row in enumerate(records, start=2):

                # Check missing values
                for field in REQUIRED_FIELDS:
                    if not row[field] or not row[field].strip():
                        errors.append(
                            f"Row {row_number}: Missing {field}"
                        )

                # Check unique run_id
                run_id = row["run_id"]

                if run_id in seen_ids:
                    errors.append(
                        f"Row {row_number}: Duplicate run_id"
                    )

                seen_ids.add(run_id)

                # Check stage
                if row["stage"] not in ALLOWED_STAGES:
                    errors.append(
                        f"Row {row_number}: Invalid stage"
                    )

                # Check status
                if row["status"] not in ALLOWED_STATUSES:
                    errors.append(
                        f"Row {row_number}: Invalid status"
                    )

                # Check duration
                try:
                    duration = int(row["duration_seconds"])

                    if duration <= 0:
                        errors.append(
                            f"Row {row_number}: Duration must be positive"
                        )

                except ValueError:
                    errors.append(
                        f"Row {row_number}: Duration must be an integer"
                    )

                # Check version format
                if not re.fullmatch(
                    r"Version [1-5]",
                    row["version"]
                ):
                    errors.append(
                        f"Row {row_number}: Invalid version"
                    )

            if errors:
                print("VALIDATION FAILED")

                for error in errors:
                    print("-", error)

                return False

            # Save validated output
            with open(output_file, "w", newline="") as output:
                writer = csv.DictWriter(
                    output,
                    fieldnames=REQUIRED_FIELDS
                )

                writer.writeheader()
                writer.writerows(records)

            print("VALIDATION SUCCESSFUL")
            print("Total records:", len(records))
            print("Output created:", output_file)

            return True

    except (OSError, csv.Error) as error:
        print("ERROR:", error)
        return False


if __name__ == "__main__":

    if len(sys.argv) != 3:
        print(
            "Usage: python3 scripts/validate.py "
            "<input.csv> <output.csv>"
        )
        sys.exit(2)

    success = validate_csv(sys.argv[1], sys.argv[2])

    sys.exit(0 if success else 1)
