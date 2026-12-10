FROM python:3.14-alpine
WORKDIR /app

COPY ./src /app/src/
COPY render.yaml /app/render.yaml
COPY laucher.py /app/laucher.py
COPY requirements.txt /app/requirements.txt
COPY app.py /app/app.py
RUN pip uninstall -y discord discord.py py-cord python-dotenv
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

ENTRYPOINT ["python", "laucher.py"]