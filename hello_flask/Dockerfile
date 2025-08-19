#Stage 1 Build Stage
FROM python:3.8-slim as Build   
WORKDIR /app

COPY . .

RUN pip install flask redis

# Stage 2 Production Stage

FROM python:3.8-slim 
WORKDIR /app

COPY --from=Build /app /app

RUN pip install flask redis

EXPOSE 5002

CMD ["python", "app.py"]