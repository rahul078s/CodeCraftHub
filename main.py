from app import app, ensure_data_file_exists


if __name__ == "__main__":
    ensure_data_file_exists()
    app.run(debug=True)
