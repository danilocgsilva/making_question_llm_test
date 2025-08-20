from transformers import pipeline
from src.PipelineResponse import PipelineResponse

# pergunta = 'What are the payment options available?'
# contexto = 'In our e-commerce, you can make payments using credit card, debit card, Apple Pay, or through bank transfers.'

def get_ia_response(question, contexto):
    QA_Modelo = pipeline("question-answering", model="deepset/roberta-base-squad2")
    return QA_Modelo(question, contexto)

def build_ia_response(question, contexto) -> PipelineResponse:
    response = get_ia_response(question, contexto)
    pipeline_response = PipelineResponse()
    
    pipeline_response.score = response['score']
    pipeline_response.start = response['start']
    pipeline_response.end = response['end']
    pipeline_response.answer = response['answer']
    
    return pipeline_response


