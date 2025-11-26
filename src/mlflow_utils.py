import mlflow

def init_mlflow(tracking_uri='mlruns'):
    mlflow.set_tracking_uri(tracking_uri)

def log_params_and_metrics(params, metrics):
    for k,v in params.items():
        mlflow.log_param(k,v)
    for k,v in metrics.items():
        mlflow.log_metric(k,v)
