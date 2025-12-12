from llm_quality_lab.pipelines.eval.pipeline import llm_eval_pipeline

if __name__ == "__main__":
    result = llm_eval_pipeline()
    # if the pipeline returned an object with .run(), use the new style
    run_method = getattr(result, "run", None)
    if callable(run_method):
        run_method()