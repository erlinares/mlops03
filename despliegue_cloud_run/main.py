import os
from google.cloud import aiplatform

def run_pipeline():
    
    project = os.environ.get("PROJECT_ID", "mlops12-469915")
    location = os.environ.get("LOCATION", "us-central1")
    
    pipeline_path = os.environ.get("PIPELINE_PATH")
    model_path = os.environ.get("MODEL_PATH")
    service_account = os.environ.get("SERVICE_ACCOUNT")

    source_x_train_table = os.environ.get("XTRAIN_TABLE")
    features_table = os.environ.get("FEATURES_TABLE")
    predictions_table = os.environ.get("PREDICTIONS_TABLE")

    aiplatform.init(project=project, location=location)

    job = aiplatform.PipelineJob(
        display_name="pipeline de prueba",
        template_path=pipeline_path,
        enable_caching=False,
        project=project,
        location=location,
        parameter_values={
            "project": project,
            "source_x_train_table": source_x_train_table,
            "features_table": features_table,
            "table_id": predictions_table,
            "path_model": model_path
        }
    )

    print('submit pipeline job ...')
    job.submit(service_account=service_account)

if __name__ == "__main__":
    run_pipeline()
