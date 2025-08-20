#!/bin/bash

docker exec -it ia_hugginface_respondendo_perguntas_api flask --app /app/app.py run --host 0.0.0.0 --debug
