from flask import Flask, render_template, request
import subprocess
import json

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    image_name = None
    results = None

    if request.method == "POST":

        image_name = request.form.get("image")

        command = [
            "trivy",
            "image",
            "--format",
            "json",
            image_name
        ]

        process = subprocess.run(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8"
        )

        if process.returncode != 0:

            results = {
                "error": process.stderr
            }

        else:

            try:

                output = process.stdout.strip()

                scan_data = json.loads(output)

                critical = 0
                high = 0
                medium = 0
                low = 0

                for result in scan_data.get("Results", []):

                    vulnerabilities = result.get("Vulnerabilities", [])

                    if vulnerabilities:

                        for vuln in vulnerabilities:

                            severity = vuln.get("Severity")

                            if severity == "CRITICAL":
                                critical += 1

                            elif severity == "HIGH":
                                high += 1

                            elif severity == "MEDIUM":
                                medium += 1

                            elif severity == "LOW":
                                low += 1

                # Security Score
                score = 100

                score -= critical * 10
                score -= high * 5
                score -= medium * 2
                score -= low * 1

                if score < 0:
                    score = 0

                # Risk Level
                if critical > 0:

                    risk = "HIGH RISK"

                elif high > 20:

                    risk = "MEDIUM RISK"

                else:

                    risk = "LOW RISK"

                # AI Summary
                if critical > 0:

                    summary = (
                        "This Docker image contains critical vulnerabilities "
                        "that may allow severe security compromise. "
                        "Deployment is not recommended without patching."
                    )

                elif high > 0:

                    summary = (
                        "This image contains multiple high severity vulnerabilities "
                        "related to outdated packages and dependencies."
                    )

                else:

                    summary = (
                        "This image currently appears relatively secure "
                        "with low vulnerability exposure."
                    )

                # Recommendation
                recommendation = (
                    "Consider using slim/minimal base images and "
                    "regularly updating packages and dependencies."
                )

                results = {
                    "critical": critical,
                    "high": high,
                    "medium": medium,
                    "low": low,
                    "score": score,
                    "risk": risk,
                    "summary": summary,
                    "recommendation": recommendation
                }

            except Exception as e:

                results = {
                    "error": str(e)
                }

    return render_template(
        "index.html",
        image_name=image_name,
        results=results
    )

if __name__ == "__main__":

    app.run(debug=True)