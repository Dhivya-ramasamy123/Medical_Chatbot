from flask import Flask,render_template,request,session,redirect,url_for
from app.components.retriever import create_qa_chain
from dotenv import load_dotenv
import os
from markupsafe import Markup
load_dotenv()

HF_TOKEN=os.environ.get("HF_TOKEN")
app=Flask(__name__)
app.secret_key=os.urandom(24)

def nl2br(value):
    return Markup(value.replace("\n"," "))
app.jinja_env.filters['nl2br']=nl2br

@app.route("/",methods=["POST","GET"])
def index():
    if "messages" not in session:
        session["messages"]=[]
    
    if request.method == "POST":
        user_input=request.form.get("prompt")
        if user_input:
            messages=session["messages"]
            messages.append({"role":"user","content":user_input})
            session['messages']=messages
            try:
                qa_chain=create_qa_chain()
                if qa_chain is None:
                    raise Exception ("QA chain is not defined llm or vectorstore issue")
                response=qa_chain.invoke({"query":user_input})
                result=response.get("result","No response")
                messages.append({"role":"assistant","content":result})
                session["messages"]=messages
            except Exception as e:
                error_message=F"ERROR  : {str(e)}"
                return render_template("index.html",messages=session["messages"],error=error_message)
        return redirect(url_for("index"))
    return render_template("index.html",messages=session.get("messages",[]))

@app.route("/clear")
def clear():
    session.pop("messages" , None)
    return redirect(url_for("index"))

if __name__=="__main__":
    # app.run(debug=True , use_reloader = False,port=5000)
    PORT = 5000

     

    print(f"Server starting on http://127.0.0.1:{PORT}")
    app.run(
        debug=True,
        use_reloader=False,
        host="127.0.0.1",
        port=PORT
    )
        


