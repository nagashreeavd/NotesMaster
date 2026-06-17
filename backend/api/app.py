import os
from flask import Flask, request, render_template
from flask_restful import Resource, Api
from flask_cors import CORS
from generate_audio import generate_audio
from summarization_model import call_summarization_model
from transcribe import transcribe_lecture

app = Flask(__name__)
CORS(app)
api = Api(app)

class Index(Resource):
    def get(self):
        return render_template('index.html')

class LinkSummary(Resource):
    def post(self):
        try:
            youtube_link = request.json.get('link')
            print(f">>> Got link: {youtube_link}", flush=True)
            audio_data = generate_audio(youtube_link)
            print(f">>> Audio: {audio_data}", flush=True)
            transcribed_text = transcribe_lecture(audio_data)
            print(f">>> Transcript: {transcribed_text[:80]}", flush=True)
            summary = call_summarization_model(transcribed_text)
            print(f">>> Done!", flush=True)
            return {'summary': summary}
        except Exception as e:
            import traceback
            err = traceback.format_exc()
            print(f">>> ERROR:\n{err}", flush=True)
            return {'error': str(e), 'traceback': err}, 500
    def get(self):
        return {'msg': "Welcome to YouTube Summary Page"}

class RecordSummary(Resource):
    def post(self):
        try:
            transcribed_text = request.json.get('finalTranscript')
            summary = call_summarization_model(transcribed_text)
            return {'summary': summary}
        except Exception as e:
            import traceback
            err = traceback.format_exc()
            print(f">>> ERROR:\n{err}", flush=True)
            return {'error': str(e), 'traceback': err}, 500
    def get(self):
        return {'msg': "Welcome to Live Audio Summary Page"}

api.add_resource(Index, '/')
api.add_resource(LinkSummary, '/api/link-summary')
api.add_resource(RecordSummary, '/api/record-summary')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 8080)), debug=True)
