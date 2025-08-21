FROM python:3.9-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -r requirements.txt
ENTRYPOINT [ "python" ]
CMD ["subtask1_multi_threading.py"]

