from app.app import create_app

print("run")
app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
