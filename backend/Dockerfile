FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
# Use a mirror for faster install if needed, but standard is fine
# RUN pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Ensure start.sh is executable
RUN chmod +x start.sh

EXPOSE 8000

CMD ["./start.sh"]
