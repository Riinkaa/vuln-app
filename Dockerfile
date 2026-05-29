# Menggunakan image dasar Python yang ringan
FROM python:3.9-slim

# Menentukan direktori kerja di dalam container
WORKDIR /app

# Menyalin seluruh kode ke dalam container
COPY . .

# Menginstal dependensi
RUN pip install flask

# Mengekspos port 5000 (port yang digunakan Flask)
EXPOSE 5000

# Perintah untuk menjalankan aplikasi
CMD ["python", "app.py"]