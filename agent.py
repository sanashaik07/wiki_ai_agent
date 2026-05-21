from flask import Flask, request
import wikipedia

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    output = ""

    if request.method == "POST":

        query = request.form["query"]

        try:

            result = wikipedia.summary(query.title(), sentences=5, auto_suggest=True)

            output = f"""

            <div style="
                background:white;
                padding:20px;
                border-radius:10px;
                box-shadow:0px 0px 10px gray;
            ">

                <h2 style="color:darkblue;">
                    WIKI AI Response
                </h2>

                <p>{result}</p>

            </div>

            """

        except Exception as e:

            output = f"""

            <h2 style='color:red;'>
                No result found
            </h2>

            """

    return f"""

    <html>

    <head>

        <title>WIKI AI SEARCH AGENT</title>

    </head>

    <body style="
        background:#eaf0ff;
        font-family:Arial;
        text-align:center;
    ">

        <h1 style="
            color:darkblue;
            margin-top:30px;
        ">

            WIKI AI SEARCH AGENT

        </h1>

        <form method="POST">

            <input type="text"
                   name="query"
                   placeholder="Ask anything..."
                   required
                   style="
                        width:60%;
                        padding:12px;
                        font-size:16px;
                        border-radius:5px;
                   ">

            <button type="submit"
                    style="
                        padding:12px;
                        background:black;
                        color:white;
                        border:none;
                        border-radius:5px;
                        font-size:16px;
                        cursor:pointer;
                    ">

                Search

            </button>

        </form>

        <br><br>

        <div style="
            width:80%;
            margin:auto;
            padding:20px;
        ">

            {output}

        </div>

    </body>

    </html>

    """

if __name__ == "__main__":

    app.run(debug=True)