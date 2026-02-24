# from flask import Flask, render_template_string, request
# import subprocess
# import sys
# import os

# app = Flask(__name__)

# # --------------------------------------------------
# # SIMPLE TEST UI
# # --------------------------------------------------
# HTML = """
# <!DOCTYPE html>
# <html>
# <head>
#     <title>Model Test App</title>
#     <style>
#         body {
#             font-family: Arial;
#             text-align: center;
#             margin-top: 100px;
#         }
#         button {
#             padding: 15px 30px;
#             margin: 20px;
#             font-size: 18px;
#             cursor: pointer;
#         }
#     </style>
# </head>
# <body>
#     <h1>🎵 Model Testing App</h1>

#     <form method="post">
#         <button name="action" value="face">Test Face Model</button>
#         <button name="action" value="text">Test Text Model</button>
#     </form>

#     <p>{{ message }}</p>
# </body>
# </html>
# """

# # --------------------------------------------------
# # ROUTE
# # --------------------------------------------------
# @app.route("/", methods=["GET", "POST"])
# def home():
#     message = ""

#     if request.method == "POST":
#         action = request.form["action"]

#         BASE_DIR = os.path.dirname(os.path.abspath(__file__))

#         if action == "face":
#             message = "Starting Face Model..."
#             face_path = os.path.join(BASE_DIR, "face_emotions", "face_model.py")
#             subprocess.Popen([sys.executable, face_path])

#         elif action == "text":
#             message = "Starting Text Model..."
#             text_path = os.path.join(BASE_DIR, "text_emotions", "text_model.py")
#             subprocess.Popen([sys.executable, text_path])

#     return render_template_string(HTML, message=message)


# # --------------------------------------------------
# # RUN APP
# # --------------------------------------------------
# if __name__ == "__main__":
#     app.run(debug=True)

# from flask import Flask, render_template_string, request
# import subprocess
# import sys
# import os

# app = Flask(__name__)

# # --------------------------------------------------
# # MODERN UI TEMPLATE
# # --------------------------------------------------
# HTML = """
# <!DOCTYPE html>
# <html>
# <head>
#     <title>Emotion Beats</title>

#     <!-- Tailwind CDN -->
#     <script src="https://cdn.tailwindcss.com"></script>

#     <style>
#         body {
#             transition: background 0.6s ease-in-out;
#         }

#         .fade-in {
#             animation: fadeIn 0.6s ease-in-out;
#         }

#         @keyframes fadeIn {
#             from { opacity: 0; transform: translateY(20px); }
#             to { opacity: 1; transform: translateY(0); }
#         }

#         .glow {
#             box-shadow: 0 0 25px rgba(255,255,255,0.3);
#         }
#     </style>
# </head>

# <body id="body"
# class="min-h-screen flex items-center justify-center bg-gradient-to-br from-gray-900 to-black text-white">

# <div class="w-full max-w-4xl p-6 text-center">

#     <h1 class="text-4xl font-bold mb-8">🎧 Emotion Beats</h1>

#     <form method="post" class="flex flex-col md:flex-row justify-center gap-6 mb-10">
#         <button name="action" value="face"
#             class="px-6 py-3 bg-white text-black rounded-2xl font-semibold hover:scale-105 transition glow">
#             📸 Scan Face
#         </button>

#         <button name="action" value="text"
#             class="px-6 py-3 bg-white text-black rounded-2xl font-semibold hover:scale-105 transition glow">
#             💬 Analyze Text
#         </button>
#     </form>

#     {% if message %}
#         <div class="fade-in">
#             <h2 class="text-2xl mb-4">{{ message }}</h2>

#             <div class="bg-white/10 backdrop-blur-xl rounded-2xl p-6">
#                 <p class="text-lg">
#                     Detected Emotion:
#                     <span class="font-bold capitalize">{{ emotion }}</span>
#                 </p>

#                 <div class="w-full bg-gray-700 rounded-full h-4 mt-4">
#                     <div class="bg-green-400 h-4 rounded-full transition-all duration-700"
#                         style="width: {{ confidence }}%">
#                     </div>
#                 </div>

#                 <p class="mt-2">{{ confidence }}% Confidence</p>
#             </div>
#         </div>
#     {% endif %}
# </div>

# <script>
#     const emotion = "{{ emotion }}";
#     const body = document.getElementById("body");

#     if (emotion === "happy") {
#         body.className = "min-h-screen flex items-center justify-center bg-gradient-to-br from-yellow-400 via-orange-400 to-pink-500 text-white";
#     }
#     else if (emotion === "sad") {
#         body.className = "min-h-screen flex items-center justify-center bg-gradient-to-br from-blue-500 via-indigo-500 to-purple-600 text-white";
#     }
#     else if (emotion === "angry") {
#         body.className = "min-h-screen flex items-center justify-center bg-gradient-to-br from-red-700 to-black text-white";
#     }
#     else if (emotion === "calm") {
#         body.className = "min-h-screen flex items-center justify-center bg-gradient-to-br from-teal-400 via-cyan-400 to-blue-400 text-white";
#     }
# </script>

# </body>
# </html>
# """

# # --------------------------------------------------
# # ROUTE
# # --------------------------------------------------
# @app.route("/", methods=["GET", "POST"])
# def home():
#     message = ""
#     emotion = ""
#     confidence = 0

#     if request.method == "POST":
#         action = request.form["action"]
#         BASE_DIR = os.path.dirname(os.path.abspath(__file__))

#         if action == "face":
#             message = "Starting Face Model..."
#             face_path = os.path.join(BASE_DIR, "face_emotions", "face_model.py")
#             subprocess.Popen([sys.executable, face_path])

#             # Temporary test values (replace with real model output later)
#             emotion = "happy"
#             confidence = 87
#             message = "AI detected your facial emotion!"

#         elif action == "text":
#             message = "Starting Text Model..."
#             text_path = os.path.join(BASE_DIR, "text_emotions", "text_model.py")
#             subprocess.Popen([sys.executable, text_path])

#             emotion = "sad"
#             confidence = 78
#             message = "AI analyzed your text emotion!"

#     return render_template_string(
#         HTML,
#         message=message,
#         emotion=emotion,
#         confidence=confidence
#     )

# # --------------------------------------------------
# # RUN APP
# # --------------------------------------------------
# if __name__ == "__main__":
#     app.run(debug=True)
