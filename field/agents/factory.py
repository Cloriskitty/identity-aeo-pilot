from temporalio.worker import Worker

def make_worker(client, queue, workflow_cls):
    return Worker(client, task_queue=queue, workflows=[workflow_cls])
