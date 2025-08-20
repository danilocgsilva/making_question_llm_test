from src.ModelView import ModelView
from src.PipelineResponse import PipelineResponse
from src.ia import build_ia_response

def message(request) -> ModelView: 

    model_view = ModelView()

    if request.method == 'POST':

        context = request.form.get('context', '')
        question = request.form.get('question', '')

        model_view.context = context
        model_view.question = question
        # model_view.pipeline_response = fake_pipeline_response()
        model_view.pipeline_response = build_ia_response(question, context)

    return model_view

def fake_pipeline_response() -> PipelineResponse:
    response = PipelineResponse()
    response.score = 0.95
    response.start = 0
    response.end = 10
    response.answer = "This is a fake answer."
    return response