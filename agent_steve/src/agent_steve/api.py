
from dotenv import load_dotenv
load_dotenv()

from flask import Flask, jsonify, request

from agent_steve.crew import AgentSteve
from crewai.crews.crew_output import CrewOutput
from crewai.types.streaming import CrewStreamingOutput

app = Flask(__name__)

def _crew_output(result: CrewOutput | CrewStreamingOutput) -> CrewOutput:
    return result if isinstance(result, CrewOutput) else result.result


@app.route('/run', methods=['POST'])
def run():
    data = request.json
    result = AgentSteve().crew().kickoff(inputs=data or {})
    return jsonify({"reply" : _crew_output(result).raw})

if __name__ == '__main__':
    app.run(port=6000,threaded=True)