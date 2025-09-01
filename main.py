from flask import Flask
import random
num=random.randint(0,9)
print(num)
app = Flask(__name__)
@app.route("/")
def main():
    return ("<h1>Guess a number between 0 and 9</h1>"
            "<img src='https://media0.giphy.com/media/v1.Y2lkPTc5MGI3NjExMHV4eWRlOTZwd2o1cGw3N2x0MWN5aWJuempheWNxdmpmNGhrb3ZkOSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/3o7TKRVBGOSdSODGJa/giphy.gif'/>")
@app.route("/<int:guess>")
def higher_lower(guess):
    if guess<num:
        return (f"<h1 style='color:red'>Too low,try again!</h1>"
                f"<img src='https://media4.giphy.com/media/v1.Y2lkPTc5MGI3NjExcTF0bzNtOXVjcDRnb2c4bzY3Zms0N24yOXFhMm5objVuZW44ZDR5MCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/CoND5j6Bn1QZUgm1xX/giphy.gif'>")
    elif guess>num:
        return (f"<h1 style='color:red'>Too high,try again!</h1>"
                f"<img src='https://media4.giphy.com/media/v1.Y2lkPTc5MGI3NjExcTF0bzNtOXVjcDRnb2c4bzY3Zms0N24yOXFhMm5objVuZW44ZDR5MCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/CoND5j6Bn1QZUgm1xX/giphy.gif'>")
    elif guess==num:
        return (f"<h1 style='color:green'>You found me!</h1>"
                f"<img src='https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExNno1NnhlNnVycTFhY21oNms0cm9icmZnenl3bW13bWFqNjRqam1oMSZlcD12MV9naWZzX3NlYXJjaCZjdD1n/ToMjGpyO2OVfPLpoxu8/giphy.gif'>")
    else:
        return "<p>Please give the correct number</p>"
if __name__=="__main__":
    app.run(debug=True)