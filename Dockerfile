FROM python:3.12-slim

ENV STUDENT_SURNAME="Топчій"

WORKDIR /topchii

COPY . /topchii

CMD ["/bin/bash"]