# Sandbox image for this problem's checker. Read it in ten seconds.
# Base pinned by digest so the environment is fixed by this commit.
FROM python:3.12-slim@sha256:57cd7c3a7a273101a6485ba99423ee568157882804b1124b4dd04266317710de
WORKDIR /task
COPY check.py /task/check.py
USER 65534:65534
ENTRYPOINT ["python3", "/task/check.py"]
