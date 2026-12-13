from app import create_app, db

app = create_app()

@app.route("/test-db")
def test_db():
    try:
        db.session.execute(db.text("SELECT 1"))

        return {
            "status": "success",
            "message": "Database connection is working!"
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }, 500

if __name__ == "__main__":
    app.run(debug=True)