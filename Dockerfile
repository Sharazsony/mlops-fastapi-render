# Dockerfile - builds the container Render will run
FROM python:3.13-slim

# Run as a normal (non-root) user, good practice
RUN useradd -m -u 1000 user
USER user
ENV PATH="/home/user/.local/bin:$PATH"

WORKDIR /app

# Install libraries first (faster rebuilds)
COPY --chown=user requirements.txt .
RUN pip install --no-cache-dir --upgrade -r requirements.txt

# Copy the app code and the model
COPY --chown=user . .

# Render gives the port in the PORT variable (default 10000)
ENV PORT=10000
EXPOSE 10000

CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port ${PORT}"]
