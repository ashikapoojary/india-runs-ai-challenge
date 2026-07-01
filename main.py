from docx import Document
import json
import os
import csv

print("AI Candidate Ranking Project Started")

# Get the folder where main.py is located
folder = os.path.dirname(__file__)

# Read the job description
job_file = os.path.join(folder, "job_description.docx")
doc = Document(job_file)
job_description = "\n".join([p.text for p in doc.paragraphs])

print("\n===== JOB DESCRIPTION =====")
print(job_description)

# Read candidates.jsonl
candidate_file = os.path.join(folder, "candidates.jsonl")

candidates = []

with open(candidate_file, "r", encoding="utf-8") as f:
    for line in f:
        candidates.append(json.loads(line))

print("\n===== CANDIDATE DATA =====")
print("Total candidates:", len(candidates))
print("First candidate ID:", candidates[0]["candidate_id"])

print("\n===== SCORING FIRST 5 CANDIDATES =====")

for candidate in candidates[:5]:
    score = 0
    signals = candidate["redrob_signals"]

    if signals["github_activity_score"] >= 20:
        score += 20
    if signals["profile_views_received_30d"] >= 20:
        score += 20
    if signals["recruiter_response_rate"] >= 0.5:
        score += 20
    if signals["verified_email"]:
        score += 20
    if signals["verified_phone"]:
        score += 20

    print(candidate["candidate_id"], "Score:", score)

# Generate scores
results = []

for candidate in candidates:
    score = 0
    signals = candidate["redrob_signals"]

    if signals["github_activity_score"] >= 20:
        score += 20
    if signals["profile_views_received_30d"] >= 20:
        score += 20
    if signals["recruiter_response_rate"] >= 0.5:
        score += 20
    if signals["verified_email"]:
        score += 20
    if signals["verified_phone"]:
        score += 20

    results.append({
        "candidate_id": candidate["candidate_id"],
        "score": float(score)
    })

# Sort by score (highest first), then candidate_id
results.sort(key=lambda x: (-x["score"], x["candidate_id"]))

# Keep only top 100
results = results[:100]

# Write submission.csv
output_file = os.path.join(folder, "submission.csv")

with open(output_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow(["candidate_id", "rank", "score", "reasoning"])

    rank = 1
    for row in results:
        writer.writerow([
            row["candidate_id"],
            rank,
            row["score"],
            "Ranked based on Redrob signals."
        ])
        rank += 1

print("Submission file created successfully!")