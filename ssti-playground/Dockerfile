FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt \
    && useradd --uid 10001 --create-home workshop
COPY --chown=root:root app.py ./
COPY --chown=root:root templates/ templates/
COPY --chown=root:root static/ static/
USER workshop
EXPOSE 1338
CMD ["flask", "--app", "app", "run", "--host=0.0.0.0", "--port=1338"]
