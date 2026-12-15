FROM public.ecr.aws/lambda/python:3.12

COPY requirements.txt ${LAMBDA_TASK_ROOT}

RUN pip install -r requirements.txt

COPY lambda_handler ${LAMBDA_TASK_ROOT}

CMD [ "lambda_handler.app.projects_handler" ]
