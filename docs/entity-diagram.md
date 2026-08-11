# Canonical Entities

## Paper

```
paper_id
board
year
session
subject
grade
file_path
uploaded_at
```

---

## Question

```
question_id
paper_id
page_number
question_number
sub_question
question_text
chapter
topic
difficulty
question_type
```

---

## Prediction

```
prediction_id
question_id
run_id
model_version
predicted_chapter
predicted_topic
predicted_difficulty
confidence
created_at
```

---

## Review

```
review_id
prediction_id
reviewer_id
approved
corrected_chapter
corrected_topic
corrected_difficulty
review_notes
reviewed_at
```

---

## Processing Run

```
run_id
paper_id
engine_version
model_version
started_at
completed_at
status
```

---

## User

```
user_id
name
email
role
```

---

## School

```
school_id
name
district
```