from src.PipelineResponse import PipelineResponse

class ModelView:
    def __init__(self):
        self._context = ""
        self._question = ""
        self._pipeline_response = None

    @property
    def context(self):
        return self._context
    
    @context.setter
    def context(self, value):
        self._context = value

    @property
    def question(self):
        return self._question
    
    @question.setter
    def question(self, value):
        self._question = value

    @property
    def should_render(self):
        return bool(self._context and self._question)
    
    @property
    def pipeline_response(self):
        return self._pipeline_response
    
    @pipeline_response.setter
    def pipeline_response(self, value) -> PipelineResponse:
        if value is not None and not isinstance(value, PipelineResponse):
            raise ValueError("Pipeline response must be an instance of PipelineResponse.")
        self._pipeline_response = value

    @property
    def score(self):
        return self._pipeline_response.score
    
    @property
    def start(self):
        return self._pipeline_response.start
    
    @property
    def end(self):
        return self._pipeline_response.end
    
    @property
    def answer(self):
        return self._pipeline_response.answer
    